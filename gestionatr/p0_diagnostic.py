# -*- coding: utf-8 -*-
"""Validation and safe reporting for the P0 SOAP diagnostic."""
from __future__ import absolute_import, unicode_literals

import re
import socket

from lxml import etree
import requests
import six
from requests.packages.urllib3 import exceptions as urllib3_errors
from six.moves.urllib.parse import urlsplit

from gestionatr import utils
from gestionatr.defs import TABLA_27
from gestionatr.input.messages.message import XSD_DATA


ATR = '{http://localhost/elegibilidad}'
SOAP_NAMESPACES = (
    '{http://schemas.xmlsoap.org/soap/envelope/}',
    '{http://www.w3.org/2003/05/soap-envelope}',
)
P0_REQUEST = 'MensajeSolicitudInformacionAlRegistroDePS'
P0_ACCEPT = 'MensajeEnvioInformacionPS'
P0_REJECT = 'MensajeRechazoP0'
P0_SCHEMAS = {
    P0_REQUEST: XSD_DATA['P0']['01'],
    P0_ACCEPT: XSD_DATA['P0']['02'][0],
    P0_REJECT: XSD_DATA['P0']['02'][1],
}
P0_REJECTION_DESCRIPTIONS = dict(TABLA_27)
HTTP_ERRORS = {
    401: 'http_authentication', 403: 'http_authorization',
    404: 'http_not_found', 407: 'http_proxy_error',
}
ERROR_MESSAGES = {
    'invalid_request': 'Invalid endpoint, credentials or P0-01 request.',
    'http_authentication': 'HTTP authentication failed. Check the REE code and password.',
    'http_authorization': 'HTTP access was forbidden. Check the permissions on the service.',
    'http_not_found': 'The endpoint was not found. Check the configured service URL.',
    'http_redirect': 'The endpoint returned a redirect. Check the configured service URL.',
    'http_server_error': 'The HTTP server or gateway returned an error.',
    'http_proxy_error': 'The HTTP proxy could not complete the request.',
    'http_error': 'The endpoint returned an unexpected HTTP status.',
    'dns_error': 'The service hostname could not be resolved.',
    'connection_error': 'The connection to the service could not be completed.',
    'connect_timeout': 'The connection to the service timed out.',
    'read_timeout': 'The service response timed out.',
    'tls_error': 'The TLS connection failed. Check the hostname, certificate and trust chain.',
    'soap_fault': 'The service returned a SOAP Fault.',
    'malformed_xml': 'The service did not return well-formed, safe XML.',
    'unexpected_xml': 'The XML is not a SOAP P0-02 response.',
    'invalid_p0': 'The P0-02 response is invalid or does not match the P0-01.',
    'unsupported_response': 'The response exceeded the size limit or used an unsupported encoding.',
    'unexpected_error': 'An unexpected error occurred during the P0 diagnostic.',
}


def valid_endpoint(url):
    try:
        parts = urlsplit(url)
        # Accessing port also validates it on supported Python versions.
        port = parts.port
        return (
            parts.scheme in ('http', 'https') and bool(parts.hostname)
            and (port is None or 0 < port <= 65535)
            and not (parts.username is not None or parts.password is not None or parts.fragment)
            and not any(c.isspace() or c == '\\' or ord(c) < 32 or ord(c) == 127 for c in url)
        )
    except (TypeError, ValueError, AttributeError):
        return False


def parse_xml(data):
    parser = etree.XMLParser(resolve_entities=False, no_network=True, load_dtd=False)
    root = etree.fromstring(data, parser)
    if root.getroottree().docinfo.doctype:
        raise ValueError('DTD in P0 XML')
    return root


def valid_p0(root, message_type):
    if root.tag != ATR + message_type:
        return False
    with open(utils.get_data(P0_SCHEMAS[message_type]), 'rb') as schema_file:
        return etree.XMLSchema(file=schema_file).validate(root)


def p0_header(root):
    return {
        etree.QName(field).localname: field.text
        for field in _children(root.find(ATR + 'Cabecera'))
    }


def result(status, http_status=None, response_type=None, soap_status='unverified',
           rejections=None):
    return {
        'status': status,
        'http_status': http_status,
        'response_type': response_type,
        'soap_status': soap_status,
        'rejections': rejections or [],
        'error_message': ERROR_MESSAGES.get(status),
    }


def _http_error(status):
    if 300 <= status < 400:
        return 'http_redirect'
    if 500 <= status < 600:
        return 'http_server_error'
    return HTTP_ERRORS.get(status, 'http_error')


def _children(node):
    return [child for child in node if isinstance(child.tag, six.string_types)]


def _matches_request(header, request):
    parties = ('CodigoREEEmpresaEmisora', 'CodigoREEEmpresaDestino')
    sent = tuple(request[field] for field in parties)
    received = tuple(header[field] for field in parties)
    # The ERP's P0-02 generator preserves the P0-01 party order.
    return (
        received in (sent, sent[::-1])
        and header['CodigoDelProceso'] == 'P0'
        and header['CodigoDePaso'] == '02'
        and header['CodigoDeSolicitud'] == request['CodigoDeSolicitud']
        and header['CUPS'] == request['CUPS']
    )


def classify_response(response, request, deadline, now):
    """Return a safe result and whether another SOAP binding may help."""
    status = response.status_code
    success_http = 200 <= status < 300
    retry_http = status in (400, 415)
    inspect_soap = success_http or retry_http or status == 500
    if not inspect_soap:
        return result(_http_error(status), status), False

    def failure(reason, soap_status='unverified'):
        if not success_http:
            return result(_http_error(status), status), retry_http
        return result(reason, status, soap_status=soap_status), False

    if response.headers.get('Content-Encoding', 'identity').lower() != 'identity':
        return failure('unsupported_response')
    chunks = []
    length = 0
    for chunk in response.iter_content(chunk_size=8192):
        if now() >= deadline:
            return result('read_timeout', status), False
        length += len(chunk)
        if length > 1024 * 1024:
            return failure('unsupported_response')
        chunks.append(chunk)
    try:
        root = parse_xml(b''.join(chunks))
    except (etree.XMLSyntaxError, ValueError):
        return failure('malformed_xml', 'invalid')

    soap = next((ns for ns in SOAP_NAMESPACES if root.tag == ns + 'Envelope'), None)
    if soap is None:
        return failure('unexpected_xml', 'invalid')
    children = _children(root)
    if [node.tag for node in children] not in (
            [soap + 'Body'], [soap + 'Header', soap + 'Body']):
        return failure('unexpected_xml', 'invalid')
    body = _children(children[-1])
    if len(body) != 1:
        return failure('unexpected_xml', 'invalid')
    payload = body[0]
    if payload.tag == soap + 'Fault':
        code = payload.findtext('faultcode') or payload.findtext(soap + 'Code/' + soap + 'Value') or ''
        retry = code.rsplit(':', 1)[-1].split('.', 1)[0] in ('VersionMismatch', 'MustUnderstand', 'Client', 'Sender')
        return result('soap_fault', status, 'Fault', 'fault'), retry
    if not success_http:
        return result(_http_error(status), status), retry_http

    if payload.tag == ATR + 'syncResponse':
        wrapper = _children(payload)
        if len(wrapper) != 1 or wrapper[0].tag not in ('return', ATR + 'return', ATR + 'Paso02'):
            return failure('unexpected_xml', 'valid')
        messages = _children(wrapper[0])
        if len(messages) != 1:
            return failure('unexpected_xml', 'valid')
        payload = messages[0]
    if payload.tag not in (ATR + P0_ACCEPT, ATR + P0_REJECT):
        return failure('unexpected_xml', 'valid')
    message_type = etree.QName(payload).localname
    if not valid_p0(payload, message_type) or not _matches_request(p0_header(payload), request):
        return result('invalid_p0', status, message_type, 'valid'), False
    if message_type == P0_ACCEPT:
        return result('success', status, message_type, 'valid'), False

    reasons = payload.findall(ATR + 'RechazosPeticion/' + ATR + 'Rechazo')
    # Free-text comments may contain credentials, identifiers or customer data.
    codes = [reason.findtext(ATR + 'CodigoMotivo') for reason in reasons]
    rejections = [
        {'code': code, 'description': P0_REJECTION_DESCRIPTIONS.get(code)} for code in codes
    ]
    return result('functional_rejection', status, message_type, 'valid', rejections), False


def transport_error(exception):
    errors = requests.exceptions
    if isinstance(exception, errors.ConnectTimeout):
        return 'connect_timeout'
    if isinstance(exception, errors.SSLError):
        return 'tls_error'
    if isinstance(exception, errors.ProxyError):
        return 'http_proxy_error'
    if isinstance(exception, (errors.Timeout, socket.timeout)):
        return 'read_timeout'
    if isinstance(exception, (errors.InvalidURL, errors.InvalidSchema, errors.InvalidHeader)):
        return 'invalid_request'
    if not isinstance(exception, (errors.ConnectionError, socket.error)):
        return 'unexpected_error'

    seen = set()
    pending = [exception]
    while pending:
        cause = pending.pop()
        if id(cause) in seen:
            continue
        seen.add(id(cause))
        if isinstance(cause, (errors.ReadTimeout, urllib3_errors.ReadTimeoutError)):
            return 'read_timeout'
        if isinstance(cause, socket.gaierror):
            return 'dns_error'
        if isinstance(cause, urllib3_errors.NewConnectionError) and cause.args:
            # urllib3 1.x on Python 2 discards the original socket exception.
            message = cause.args[0]
            if isinstance(message, six.string_types) and re.search(
                    r'name or service not known|name resolution|nodename nor servname',
                    message, re.IGNORECASE):
                return 'dns_error'
        pending.extend(arg for arg in cause.args if isinstance(arg, BaseException))
        for attr in ('reason', '__cause__', '__context__'):
            nested = getattr(cause, attr, None)
            if isinstance(nested, BaseException):
                pending.append(nested)
    return 'connection_error'
