# -*- coding: utf-8 -*-
from __future__ import absolute_import, unicode_literals

import base64
import socket

from lxml import etree
import requests
import six
from requests.packages.urllib3.exceptions import ReadTimeoutError

from gestionatr import cli
from gestionatr.exceptions import P0FaultError
from . import unittest
from .utils import get_data


SOAP = 'http://schemas.xmlsoap.org/soap/envelope/'
ATR = 'http://localhost/elegibilidad'
NS = {'soap': SOAP, 'atr': ATR}
PARAMS = {
    'emisora': '1234', 'destino': '4321', 'cups': 'ES4321000000000001AJ0F',
}
URL = 'https://p0.example.test/service'
PASSWORD = 'diagnostic-password'


def fixture(name):
    with open(get_data(name + '.xml'), 'rb') as xml:
        return etree.fromstring(xml.read())


def envelope(content):
    root = etree.Element('{%s}Envelope' % SOAP, nsmap=NS)
    body = etree.SubElement(root, '{%s}Body' % SOAP)
    body.append(content)
    return etree.tostring(root)


def fault(code):
    node = etree.Element('{%s}Fault' % SOAP)
    etree.SubElement(node, 'faultcode').text = 'soap:' + code
    etree.SubElement(node, 'faultstring').text = PASSWORD
    return envelope(node)


def p0_reply(request, name, reverse=False, change=None, second_reason=False,
             wrapper_tag='return'):
    sent = etree.fromstring(request.encode('utf-8') if isinstance(request, six.text_type) else request)
    request_header = sent.find('.//atr:Cabecera', NS)
    payload = fixture(name)
    header = payload.find('atr:Cabecera', NS)
    for tag in ('CodigoDeSolicitud', 'CUPS', 'CodigoREEEmpresaEmisora',
                'CodigoREEEmpresaDestino'):
        header.find('atr:' + tag, NS).text = request_header.find('atr:' + tag, NS).text
    if reverse:
        sender = header.find('atr:CodigoREEEmpresaEmisora', NS)
        recipient = header.find('atr:CodigoREEEmpresaDestino', NS)
        sender.text, recipient.text = recipient.text, sender.text
    if change:
        change(payload, header)
    if second_reason:
        rejection = payload.find('.//atr:RechazosPeticion', NS)
        reason = etree.SubElement(rejection, '{%s}Rechazo' % ATR)
        etree.SubElement(reason, '{%s}Secuencial' % ATR).text = '2'
        etree.SubElement(reason, '{%s}CodigoMotivo' % ATR).text = 'E5'
        etree.SubElement(reason, '{%s}Comentarios' % ATR).text = PASSWORD
    wrapper = etree.Element('{%s}syncResponse' % ATR)
    etree.SubElement(wrapper, wrapper_tag).append(payload)
    return envelope(wrapper)


class Response(object):
    def __init__(self, status, content):
        self.status_code = status
        self.content = content
        self.headers = {}
        self.closed = False

    def iter_content(self, chunk_size):
        if isinstance(self.content, Exception):
            raise self.content
        yield self.content

    def close(self):
        self.closed = True


class TestP0Client(unittest.TestCase):
    def setUp(self):
        post = cli.requests.post
        self.addCleanup(setattr, cli.requests, 'post', post)
        cli.requests.post = self.post
        self.calls = []
        self.responses = []

    def post(self, url, **kwargs):
        self.calls.append((url, kwargs))
        value = self.responses.pop(0)
        if isinstance(value, Exception):
            raise value
        status, content = value
        if callable(content):
            content = content(kwargs['data'])
        return Response(status, content)

    def diagnose(self):
        return cli.request_p0_diagnostic(URL, PARAMS['emisora'], PASSWORD, params=PARAMS)

    def test_legacy_returns_p0_xml_and_keeps_transport_defaults(self):
        self.responses = [(200, lambda x: p0_reply(x, 'p002_reject'))]
        result = cli.request_p0(URL, PARAMS['emisora'], PASSWORD, params=dict(PARAMS))
        self.assertEqual(etree.QName(etree.fromstring(result)).localname, 'MensajeRechazoP0')
        self.assertFalse(self.calls[0][1]['verify'])
        self.assertNotIn('allow_redirects', self.calls[0][1])
        self.assertEqual(self.calls[0][1]['timeout'], cli.EXTERNAL_REQUESTS_TIMEOUT)
        self.responses = [(500, fault('Server'))] * 3
        with self.assertRaises(P0FaultError):
            cli.request_p0(URL, PARAMS['emisora'], PASSWORD, params=dict(PARAMS))

    def test_diagnostic_builds_and_sends_a_valid_request(self):
        self.responses = [(200, lambda x: p0_reply(x, 'p002_accept_min'))]
        result = self.diagnose()
        self.assertEqual(result['status'], 'success')
        self.assertEqual(result['response_type'], 'MensajeEnvioInformacionPS')
        self.assertEqual(result['soap_status'], 'valid')
        self.assertEqual(result['attempts'], 1)
        self.assertGreaterEqual(result['elapsed_ms'], 0)
        url, call = self.calls[0]
        self.assertEqual(url, URL)
        self.assertEqual(call['auth'], (PARAMS['emisora'], PASSWORD))
        self.assertTrue(call['verify'])
        self.assertFalse(call['allow_redirects'])
        root = etree.fromstring(call['data'])
        header = root.find('.//atr:Cabecera', NS)
        self.assertEqual(header.findtext('atr:CodigoREEEmpresaEmisora', namespaces=NS), '1234')
        self.assertEqual(header.findtext('atr:CodigoREEEmpresaDestino', namespaces=NS), '4321')
        self.assertEqual(header.findtext('atr:CodigoDePaso', namespaces=NS), '01')
        self.assertEqual(header.findtext('atr:CUPS', namespaces=NS), PARAMS['cups'])
        self.assertNotIn('solicitud', PARAMS)

    def test_diagnostic_accepts_qualified_paso02_wrapper(self):
        for fixture_name, expected_status in (
                ('p002_accept_min', 'success'),
                ('p002_reject', 'functional_rejection')):
            self.responses = [(200, lambda x: p0_reply(
                x, fixture_name, wrapper_tag='{%s}Paso02' % ATR
            ))]
            result = self.diagnose()
            self.assertEqual(result['status'], expected_status)
            self.assertEqual(result['http_status'], 200)
            self.assertEqual(result['soap_status'], 'valid')
            self.assertEqual(result['attempts'], 1)

    def test_reversed_header_and_multiple_rejections(self):
        self.responses = [(200, lambda x: p0_reply(
            x, 'p002_reject', reverse=True, second_reason=True
        ))]
        result = self.diagnose()
        self.assertEqual(result['status'], 'functional_rejection')
        self.assertEqual([r['code'] for r in result['rejections']], ['01', 'E5'])
        self.assertEqual(result['rejections'][0]['description'],
                         'No existe Punto de Suministro asociado al CUPS')
        self.assertTrue(result['rejections'][1]['description'])
        self.assertNotIn(PASSWORD, repr(result))

    def test_rejects_mismatched_response_headers(self):
        for tag, value in (
                ('CodigoDelProceso', 'C1'), ('CodigoDePaso', '01'),
                ('CodigoREEEmpresaEmisora', '0000'), ('CodigoREEEmpresaDestino', '0000'),
                ('CodigoDeSolicitud', '0' * 12), ('CUPS', 'ES4321000000000002AA0F')):
            def change(payload, header):
                header.find('atr:' + tag, NS).text = value
            self.responses = [(200, lambda x: p0_reply(x, 'p002_accept_min', change=change))]
            result = self.diagnose()
            self.assertEqual(result['status'], 'invalid_p0', tag)
            self.assertEqual(result['attempts'], 1)

    def test_http_errors_do_not_retry_or_parse_body(self):
        for status, expected in (
                (302, 'http_redirect'), (401, 'http_authentication'),
                (403, 'http_authorization'), (404, 'http_not_found'),
                (407, 'http_proxy_error'), (502, 'http_server_error'),
                (503, 'http_server_error')):
            self.responses = [(status, PASSWORD.encode('ascii'))]
            result = self.diagnose()
            self.assertEqual(result['status'], expected)
            self.assertEqual(result['http_status'], status)
            self.assertEqual(result['attempts'], 1)
            self.assertNotIn(PASSWORD, repr(result))

    def test_transport_errors_are_classified_and_sanitized(self):
        encoded = base64.b64encode(('1234:' + PASSWORD).encode('ascii')).decode('ascii')
        sensitive = '%s Authorization: Basic %s' % (PASSWORD, encoded)
        for error, expected in (
                (requests.exceptions.ConnectionError(socket.gaierror(-2, sensitive)), 'dns_error'),
                (requests.exceptions.ConnectionError(sensitive), 'connection_error'),
                (requests.exceptions.ConnectTimeout(sensitive), 'connect_timeout'),
                (requests.exceptions.ReadTimeout(sensitive), 'read_timeout'),
                (requests.exceptions.SSLError(sensitive), 'tls_error'),
                (RuntimeError(sensitive), 'unexpected_error')):
            self.responses = [error]
            result = self.diagnose()
            self.assertEqual(result['status'], expected)
            self.assertEqual(result['attempts'], 1)
            self.assertIsNone(result['http_status'])
            self.assertNotIn(PASSWORD, repr(result))
            self.assertNotIn(encoded, repr(result))

    def test_timeout_reading_body_keeps_http_status(self):
        self.responses = [(200, requests.exceptions.ConnectionError(
            ReadTimeoutError(None, None, PASSWORD)
        ))]
        result = self.diagnose()
        self.assertEqual(result['status'], 'read_timeout')
        self.assertEqual(result['http_status'], 200)

    def test_xml_and_soap_failures(self):
        for status, body, expected in (
                (200, b'<broken>', 'malformed_xml'),
                (200, b'<!DOCTYPE xml [<!ENTITY x "sensitive">]><xml>&x;</xml>', 'malformed_xml'),
                (200, envelope(etree.Element('somethingElse')), 'unexpected_xml'),
                (200, b'<html/>', 'unexpected_xml'),
                (500, fault('Server'), 'soap_fault')):
            self.responses = [(status, body)]
            result = self.diagnose()
            self.assertEqual(result['status'], expected)
            self.assertEqual(result['attempts'], 1)
            self.assertNotIn(PASSWORD, repr(result))

    def test_schema_invalid_positive_does_not_count_as_success(self):
        def change(payload, header):
            payload.remove(payload.find('atr:EnvioInformacionPS', NS))
        self.responses = [(200, lambda x: p0_reply(x, 'p002_accept_min', change=change))]
        self.assertEqual(self.diagnose()['status'], 'invalid_p0')

    def test_compatibility_fallback_keeps_the_first_failure(self):
        self.responses = [
            (500, fault('VersionMismatch')), (415, b''),
            (200, lambda x: p0_reply(x, 'p002_accept_min')),
        ]
        result = self.diagnose()
        self.assertEqual(result['status'], 'success')
        self.assertEqual(result['attempts'], 3)
        self.assertEqual([a['status'] for a in result['attempt_results']],
                         ['soap_fault', 'http_error', 'success'])
        self.assertNotEqual(self.calls[0][1]['data'], self.calls[1][1]['data'])
        self.assertTrue(self.calls[2][1]['headers']['SOAPAction'])

    def test_invalid_configuration_never_sends_credentials(self):
        result = cli.request_p0_diagnostic(
            'https://login:password@example.test', '1234', PASSWORD, params=PARAMS
        )
        self.assertEqual(result['status'], 'invalid_request')
        self.assertEqual(result['attempts'], 0)
        self.assertFalse(self.calls)

    def test_expired_budget_prevents_another_attempt(self):
        clock = cli._clock
        self.addCleanup(setattr, cli, '_clock', clock)
        ticks = iter([0, 0, 0, cli.P0_DIAGNOSTIC_BUDGET, cli.P0_DIAGNOSTIC_BUDGET])
        cli._clock = lambda: next(ticks)
        self.responses = [(500, fault('VersionMismatch'))]
        result = self.diagnose()
        self.assertEqual(result['status'], 'soap_fault')
        self.assertEqual(result['attempts'], 1)
        self.assertEqual(result['elapsed_ms'], cli.P0_DIAGNOSTIC_BUDGET * 1000)
