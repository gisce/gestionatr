# gestionatr
[![Tests](https://github.com/gisce/gestionatr/actions/workflows/python-app.yml/badge.svg)](https://github.com/gisce/gestionatr/actions/workflows/python-app.yml)

Libreria para la generación y carga de ficheros de gestion ATR según define
la CNMC para Electricidad

## P0 SOAP diagnostic

`gestionatr.cli.request_p0_diagnostic(url, user, password, xml_str=None,
params=None, verify=True)` sends a P0-01 using the same SOAP bindings and
HTTP Basic authentication as `request_p0`. Supply a P0-01 XML document or
`params` with `emisora`, `destino` and `cups`. TLS uses certificate
verification by default. `verify` also accepts a CA bundle path.

### Result fields

- `status`, the result of the last attempt.
- `http_status`, the HTTP status code when available.
- `response_type`, one of `MensajeEnvioInformacionPS`, `MensajeRechazoP0`,
  `Fault` or `None`.
- `soap_status`, one of `valid`, `fault`, `invalid` or `unverified`.
- `rejections`, the list of ATR `code` and `description` pairs from a
  validated rejection. Descriptions come from the rejection catalogue.
- `error_message`, a fixed message for technical errors.
- `attempts`, `elapsed_ms` and `attempt_results`. The latter contains the
  same per-attempt status, HTTP, SOAP and rejection metadata in order.

| Status | Meaning |
| --- | --- |
| `success` | Valid P0-02 acceptance correlated with the P0-01 |
| `functional_rejection` | Valid correlated P0-02 rejection |
| `invalid_request` | Invalid endpoint, credentials or P0-01 |
| `http_authentication`, `http_authorization`, `http_not_found` | HTTP 401, 403 or 404 |
| `http_redirect`, `http_server_error`, `http_proxy_error`, `http_error` | Other HTTP or proxy failure |
| `dns_error`, `connection_error`, `connect_timeout`, `read_timeout`, `tls_error` | Transport failure |
| `soap_fault`, `malformed_xml`, `unexpected_xml`, `invalid_p0` | SOAP, XML or P0 validation failure |
| `unsupported_response`, `unexpected_error` | Response size or encoding limit, or an unexpected failure |

The diagnostic validates the P0-02 against its schema and correlates the
process, step, request code, CUPS and REE parties. Party order may follow
the request (as in GISCE ERP) or be reversed. Rejection comments and the
rest of the response body are omitted because they can contain sensitive
information.

The client uses up to three bindings within a 16-second retry budget,
with finite connection and read timeouts. It tries another binding on
HTTP 400/415 or a SOAP client or protocol fault. Redirects are disabled.
The legacy `request_p0` API continues to return XML.
