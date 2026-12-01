# -*- encoding: utf-8 -*-
from __future__ import absolute_import, unicode_literals
import six
import sys
import click
import re
import time
from xml.sax.saxutils import escape
from suds.cache import NoCache
from suds.client import Client
from suds.transport.https import HttpAuthenticated
from six.moves import urllib
import requests
from requests.packages.urllib3.util import Timeout
import base64
from lxml import etree

from gestionatr.input.messages import message
from gestionatr.input.messages import message_gas
from gestionatr.input.messages.message import except_f1
from gestionatr.output.messages.sw_p0 import ENVELOP_BY_DISTR
from gestionatr.output.messages.sw_a5_29 import ENVELOP_GAS_BY_DISTR
from gestionatr.exceptions import *

from gestionatr import __version__
from gestionatr import p0_diagnostic


VERSION_TEXT = u'ATR library version (gestionatr) : {0}'.format(__version__)


P0_TEMPLATE = """
        <MensajeSolicitudInformacionAlRegistroDePS xmlns="http://localhost/elegibilidad">
          <Cabecera>
            <CodigoREEEmpresaEmisora>{emisora}</CodigoREEEmpresaEmisora>
            <CodigoREEEmpresaDestino>{destino}</CodigoREEEmpresaDestino>
            <CodigoDelProceso>P0</CodigoDelProceso>
            <CodigoDePaso>01</CodigoDePaso>
            <CodigoDeSolicitud>{solicitud}</CodigoDeSolicitud>
            <SecuencialDeSolicitud>01</SecuencialDeSolicitud>
            <FechaSolicitud>{fecha_solicitud}</FechaSolicitud>
            <CUPS>{cups}</CUPS>
          </Cabecera>
        </MensajeSolicitudInformacionAlRegistroDePS>
"""

A29_TEMPLATE = """
<sctdapplication xmlns="http://localhost/sctd/A529">
    <cabecera>
        <codenvio>GML</codenvio>
        <empresaemisora>{emisora}</empresaemisora>
        <empresadestino>{destino}</empresadestino>
        <fechacomunicacion>{fecha_solicitud}</fechacomunicacion>
        <horacomunicacion>{hora_solicitud}</horacomunicacion>
        <codproceso>29</codproceso>
        <tipomensaje>A5</tipomensaje>
    </cabecera>
    <a529>
        <fechacreacion>{fecha_solicitud}</fechacreacion>
        <horacreacion>{hora_solicitud}</horacreacion>
        <cups>{cups}</cups>
        <historicoconsumo>N</historicoconsumo>
    </a529>
</sctdapplication>
"""

# This timeout in seconds will be used on requesting A5-29 and P0
# It means 4 seconds to stablish connectiona and 8 seconds to read data
EXTERNAL_REQUESTS_TIMEOUT = (4, 8)
P0_DIAGNOSTIC_BUDGET = 16
_clock = getattr(time, 'monotonic', time.time)


def get_gestionatr_version(ctx, param, value):
    if not value or ctx.resilient_parsing:
        return
    click.echo(VERSION_TEXT)
    ctx.exit()


@click.group()
@click.option("--version", "-v", is_flag=True, callback=get_gestionatr_version,
              expose_value=False, is_eager=True, help="ATR library version")
def atr():
    pass


@atr.command(name='test')
@click.option("--filename", "-f", help="path to XML filename", required=True)
@click.option("--sector", "-s", help="e (power) or g (gas)", default="e")
def test(filename, sector):
    with open(filename, 'rb') as xml_file:
        try:
            data = xml_file.read()
            if sector == 'e':
                m = message.Message(data)
            elif sector == 'g':
                m = message_gas.MessageGas(data)
            m.parse_xml()
            sys.stdout.write('Correct File\n')
        except except_f1 as e:
            error_txt = six.text_type(e.value).encode(errors='ignore')
            sys.stdout.write(
                'WARNING: Invalid File: {0}\n'.format(error_txt)
            )
        except Exception as e:
            error_txt = six.text_type(e).encode(errors='ignore')
            sys.stdout.write(
                'WARNING: Invalid File: {0}\n'.format(error_txt)
            )
        finally:
            sys.stdout.flush()


def request_atr_29(url, user, password, xml_str=None, params=None):
    import random
    import re
    from datetime import datetime
    if xml_str is None and params is None:
        raise ValueError("XML or params must be passed to request_A5")
    if xml_str is None and params:
        codi_receptor = params['destino']
        params['fecha_solicitud'] = datetime.now().strftime('%Y-%m-%d')
        params['hora_solicitud'] = datetime.now().strftime('%H:%M:%S')
        params['solicitud'] = 10**11 + int((random.random() * 10**11))
        xml_str = re.sub(r'\s+<', '<', A29_TEMPLATE)
        xml_str = re.sub(r'\s+$', '', xml_str)
        xml_str = re.sub(r'\n', '', xml_str).format(**params)
    else:
        codi_receptor = xml_str.split("<empresadestino>")[1].split("</empresadestino>")[0]

    base64string = base64.encodestring(str('%s:%s' % (user, password))).replace('\n', '')
    headers = {
        "Authorization": "Basic %s" % base64string,
        "content-type": 'text/xml; charset=utf-8',
    }

    # Clean XML
    xml_str = xml_str.strip()
    xml_str = re.sub(r'<\?.*\?>', '', xml_str)
    xml_str = xml_str.replace("""<sctdapplication xmlns="http://localhost/sctd/A529">""", "")
    xml_str = xml_str.replace("""</sctdapplication>""", "")
    xml_str = xml_str.replace("<", "<a529:")
    xml_str = xml_str.replace("<a529:/", "</a529:")

    # Fem sempre 2 intents: amb el que esta definit per aquella distri i si va malament amb una plantilla base que
    # sol funcionar en la majoria. Aixi si una distri no la tenim documentada es fa el intent amb les 2 plantilles
    # principals que tenim. La "altres" i la "reintent"

    distri_envelop = ENVELOP_GAS_BY_DISTR.get(codi_receptor, ENVELOP_GAS_BY_DISTR.get("altres"))
    error = None
    for envelop in [distri_envelop]:
        xml_str_to_use = xml_str
        soap_content = envelop['template'].format(xml_str=xml_str_to_use)

        # Send request
        h = headers.copy()
        h.update(envelop['extra_headers'])
        res = requests.post(
            url, data=soap_content, headers=h, auth=(user, password), verify=False,
            timeout=EXTERNAL_REQUESTS_TIMEOUT
        )
        res = res.content
        try:
            def find_child(element, child_name):
                res = None
                if child_name in element.tag:
                    return element
                for child in element:
                    res = find_child(child, child_name)
                    if res is not None:
                        break
                return res

            res = re.sub(r'\<[^: \n>/]+:', '<', res)
            res = re.sub(r'\</[^: \n>/]+:', '</', res)
            res = re.sub(r'<\?.*\?>', '', res)
            res = re.sub(r'<cabecera.*?>', '<cabecera>', res)
            res = res.replace("<consultaCupsResponse>", """<sctdapplication>""")
            res = res.replace("</consultaCupsResponse>", """</sctdapplication>""", 1)
            aux = etree.fromstring(res)
            aux_res = find_child(aux, "sctdapplication")

            res = etree.tostring(aux_res)
            return res
        except A529FaultError as A529efe:
            if not error:
                error = A529efe
        except Exception as e:
            if not error:
                error = e

    if error:
        if isinstance(error, A529FaultError):
            raise error
        else:
            print(error)

    return res


def _p0_xml(xml_str, params):
    import random
    from datetime import datetime
    if xml_str is None and params is None:
        raise ValueError("XML or params must be passed to request_p0")
    if xml_str is None and params:
        params['fecha_solicitud'] = datetime.now().strftime('%Y-%m-%dT%H:%M:%S')
        params['solicitud'] = 10**11 + int((random.random() * 10**11))
        xml_str = re.sub(r'\s+<', '<', P0_TEMPLATE)
        xml_str = re.sub(r'\s+$', '', xml_str)
        xml_str = re.sub(r'\n', '', xml_str).format(**params)
    return xml_str


def _p0_envelopes(xml_str, receiver):
    # Try the distributor-specific binding before the two known alternatives.
    for key in (receiver if receiver in ENVELOP_BY_DISTR else 'altres',
                'reintent', 'reintent_2'):
        envelop = ENVELOP_BY_DISTR[key]
        yield envelop['template'].format(xml_str=xml_str), envelop['extra_headers']


def _post_p0(url, user, password, envelope, headers, **options):
    request_headers = {'content-type': 'text/xml; charset=utf-8'}
    request_headers.update(headers)
    return requests.post(
        url, data=envelope, headers=request_headers, auth=(user, password), **options
    )


def request_p0(url, user, password, xml_str=None, params=None):
    receiver = params['destino'] if xml_str is None and params else None
    xml_str = _p0_xml(xml_str, params)
    if isinstance(xml_str, six.binary_type):
        xml_str = xml_str.decode('utf-8')
    if receiver is None:
        receiver = xml_str.split("<CodigoREEEmpresaDestino>")[1].split("</CodigoREEEmpresaDestino>")[0]
    xml_str = xml_str.strip()
    xml_str = xml_str.replace("'utf-8'", "'UTF-8'")
    xml_str = xml_str.replace("<?xml version='1.0' encoding='UTF-8'?>", "")
    error = None
    for envelope, headers in _p0_envelopes(xml_str, receiver):
        res = _post_p0(
            url, user, password, envelope, headers, verify=False,
            timeout=EXTERNAL_REQUESTS_TIMEOUT
        )
        res = res.content
        try:
            def find_child(element, child_name):
                res = None
                if child_name in element.tag:
                    return element
                for child in element:
                    res = find_child(child, child_name)
                    if res is not None:
                        break
                return res

            aux = etree.fromstring(res)
            aux_res = find_child(aux, "MensajeEnvioInformacionPS")
            if aux_res is None:
                aux_res = find_child(aux, "MensajeRechazoP0")
            if aux_res is None:
                aux_res = find_child(aux, "faultstring")
                if aux_res is not None:
                    error_mssg = {
                        'request': res,
                        'response': etree.tostring(aux_res)
                    }
                    raise P0FaultError(error_mssg)

            res = etree.tostring(aux_res)
            return res
        except P0FaultError as p0efe:
            if not error:
                error = p0efe
        except Exception as e:
            if not error:
                error = e

    if error:
        if isinstance(error, P0FaultError):
            raise error
        else:
            print(error)

    return res


def request_p0_diagnostic(url, user, password, xml_str=None, params=None, verify=True):
    """Return sanitized P0 diagnostic metadata. See README for the result contract."""
    start = _clock()
    deadline = start + P0_DIAGNOSTIC_BUDGET
    attempts = []

    def finish(result):
        return dict(
            result, attempts=len(attempts), attempt_results=attempts,
            elapsed_ms=int(max(0, _clock() - start) * 1000),
        )

    try:
        if not p0_diagnostic.valid_endpoint(url) or not user or not password:
            return finish(p0_diagnostic.result('invalid_request'))
        for credential in (user, password):
            if isinstance(credential, six.text_type):
                credential.encode('latin-1')  # Requests' HTTP Basic encoding.
            elif not isinstance(credential, six.binary_type):
                return finish(p0_diagnostic.result('invalid_request'))
        if (b':' if isinstance(user, six.binary_type) else ':') in user:
            return finish(p0_diagnostic.result('invalid_request'))
        if xml_str is None:
            params = {name: escape(params[name]) for name in ('emisora', 'destino', 'cups')}
        xml = _p0_xml(xml_str, params)
        if isinstance(xml, six.text_type):
            xml = re.sub(r'^\s*<\?xml\s+[^?]*\?>', '', xml).encode('utf-8')
        root = p0_diagnostic.parse_xml(xml.strip())
        if not p0_diagnostic.valid_p0(root, p0_diagnostic.P0_REQUEST):
            return finish(p0_diagnostic.result('invalid_request'))
        request = p0_diagnostic.p0_header(root)
        if request['CodigoDelProceso'] != 'P0' or request['CodigoDePaso'] != '01':
            return finish(p0_diagnostic.result('invalid_request'))
        receiver = request['CodigoREEEmpresaDestino']
        xml = etree.tostring(root, encoding='unicode')
    except (KeyError, TypeError, ValueError, etree.XMLSyntaxError):
        return finish(p0_diagnostic.result('invalid_request'))
    except Exception:
        return finish(p0_diagnostic.result('unexpected_error'))

    result = p0_diagnostic.result('read_timeout')
    for envelope, headers in _p0_envelopes(xml, receiver):
        remaining = deadline - _clock()
        if remaining <= 0:
            break
        http_status = None
        retry = False
        try:
            timeout = Timeout(
                total=remaining, connect=EXTERNAL_REQUESTS_TIMEOUT[0],
                read=EXTERNAL_REQUESTS_TIMEOUT[1],
            )
            headers = dict(headers)
            headers['Accept-Encoding'] = 'identity'
            response = _post_p0(
                url, user, password, envelope.encode('utf-8'), headers, verify=verify, timeout=timeout,
                allow_redirects=False, stream=True,
            )
            try:
                http_status = response.status_code
                result, retry = p0_diagnostic.classify_response(response, request, deadline, _clock)
            finally:
                response.close()
        except Exception as error:
            result = p0_diagnostic.result(p0_diagnostic.transport_error(error), http_status)
            retry = False
        attempts.append(dict(result))
        if not retry:
            break
    return finish(result)


@atr.command(name='p0')
@click.option('-u', '--url', default='http://localhost', help=u'URL del webservice', show_default=True)
@click.option('-s', '--user', default='admin', help=u'User del webservice', show_default=True)
@click.option('-p', '--password', default='admin', help=u'Password del webservice', show_default=True)
@click.option('-f', '--file', help=u'Fitxer P0 pas 01 per enviar', show_default=True)
@click.option('--emisora', help='Código REE empresa emisora')
@click.option('--destino', help='Código REE empresa destino')
@click.option('--cups', help='CUPS')
def sollicitar_p0(url, user, password, file=None, emisora=None, destino=None, cups=None):
    params = None
    from lxml import etree
    if emisora and destino and cups:
        params = {
            'emisora': emisora,
            'destino': destino,
            'cups': cups
        }

    res = request_p0(url, user, password, file, params)
    res = etree.fromstring(res)
    print(etree.tostring(res, pretty_print=True))

@atr.command(name='a529')
@click.option('-u', '--url', default='http://localhost', help=u'URL del webservice', show_default=True)
@click.option('-s', '--user', default='admin', help=u'User del webservice', show_default=True)
@click.option('-p', '--password', default='admin', help=u'Password del webservice', show_default=True)
@click.option('-f', '--file', help=u'Fitxer 29 pas A5 per enviar', show_default=True)
@click.option('--emisora', help='Código REE empresa emisora')
@click.option('--destino', help='Código REE empresa destino')
@click.option('--cups', help='CUPS')
def sollicitar_a529(url, user, password, file=None, emisora=None, destino=None, cups=None):
    params = None
    from lxml import etree
    if emisora and destino and cups:
        params = {
            'emisora': emisora,
            'destino': destino,
            'cups': cups
        }

    res = request_atr_29(url, user, password, file, params)
    res = etree.fromstring(res)
    print(etree.tostring(res, pretty_print=True))
