#!/usr/bin/env python
# -*- coding: utf-8 -*-
from __future__ import absolute_import, unicode_literals
import copy

from gestionatr.output.messages import sw_a1_38 as a1_38
from gestionatr.output.messages import sw_a1_02 as a1_02
from gestionatr.output.messages import sw_a1_03 as a1_03
from gestionatr.output.messages import sw_a1_04 as a1_04
from gestionatr.output.messages import sw_a1_05 as a1_05
from gestionatr.output.messages import sw_a1_41 as a1_41
from gestionatr.output.messages import sw_a1_42 as a1_42
from gestionatr.output.messages import sw_a1_43 as a1_43
from gestionatr.output.messages import sw_a1_44 as a1_44
from gestionatr.output.messages import sw_a1_46 as a1_46
from gestionatr.output.messages import sw_a1_48 as a1_48
from gestionatr.output.messages import sw_a1_49 as a1_49
from gestionatr.output.messages import sw_a1_51 as a1_51
from gestionatr.output.messages import sw_a20_36 as a20_36
from gestionatr.output.messages import sw_a25_42 as a25_42
from gestionatr.output.messages import sw_a1 as a1
from gestionatr.output.messages import sw_a3 as a3
from gestionatr.output.messages import sw_b1 as b1
from gestionatr.output.messages import sw_b2 as b2
from gestionatr.output.messages import sw_c1 as c1
from gestionatr.output.messages import sw_c2 as c2
from gestionatr.output.messages import sw_d1 as d1
from gestionatr.output.messages import sw_e1 as e1
from gestionatr.output.messages import sw_e2 as e2
from gestionatr.output.messages import sw_f1 as f1
from gestionatr.output.messages import sw_m1 as m1
from gestionatr.output.messages import sw_m2 as m2
from gestionatr.output.messages import sw_p0 as p0
from gestionatr.output.messages import sw_q1 as q1
from gestionatr.output.messages import sw_r1 as r1
from gestionatr.output.messages import sw_t1 as t1
from gestionatr.output.messages import sw_w1 as w1
from . import unittest
from .utils import get_data, assertXmlEqual, get_header, get_cliente, get_contacto, \
    get_medida_resto, get_contacto_medida


def get_puntos_medida(obj_proces):

    # El obj_proces equival a c1,c2,m1...

    # PuntosDeMedida
    puntos_de_medida = obj_proces.PuntosDeMedida()
    # PuntoDeMedida
    punto_de_medida = obj_proces.PuntoDeMedida()
    # Aparatos
    aparatos = obj_proces.Aparatos()
    # Aparato
    aparato = obj_proces.Aparato()

    # ModeloAparato
    modelo_aparato = obj_proces.ModeloAparato()
    modelo_aparato_fields = {
        'tipo_aparato': 'CG',
        'marca_aparato': '132',
        'modelo_marca': '011',
    }
    modelo_aparato.feed(modelo_aparato_fields)

    # DatosAparato
    datos_aparato = obj_proces.DatosAparato()
    datos_aparato_fields = {
        'periodo_fabricacion': '2005',
        'numero_serie': '0000539522',
        'funcion_aparato': 'M',
        'num_integradores': '18',
        'constante_energia': '1.000',
        'constante_maximetro': '1.000',
        'ruedas_enteras': '08',
        'ruedas_decimales': '02',
    }
    datos_aparato.feed(datos_aparato_fields)
    # Medidas
    medidas = obj_proces.Medidas()
    # Medida 1
    medida1 = obj_proces.Medida()
    medida_fields = {
        'tipo_dhedm': '6',
        'periodo': '65',
        'magnitud_medida': 'PM',
        'procedencia': '30',
        'ultima_lectura_firme': '0.00',
        'fecha_lectura_firme': '2003-01-02',
        'anomalia': '01',
        'comentarios': 'Comentario sobre anomalia',
    }
    medida1.feed(medida_fields)
    # Medida 2
    medida2 = obj_proces.Medida()
    medida_fields = {
        'tipo_dhedm': '6',
        'periodo': '66',
        'magnitud_medida': 'PM',
        'procedencia': '30',
        'ultima_lectura_firme': '6.00',
        'fecha_lectura_firme': '2003-01-03',
    }
    medida2.feed(medida_fields)
    medidas_fields = {
        'medida_list': [medida1, medida2],
    }
    medidas.feed(medidas_fields)

    aparato_fields = {
        'modelo_aparato': modelo_aparato,
        'tipo_movimiento': 'CX',
        'tipo_equipo_medida': 'L03',
        'tipo_propiedad_aparato': '1',
        'propietario': 'Desc. Propietario',
        'tipo_dhedm': '6',
        'modo_medida_potencia': '9',
        'lectura_directa': 'N',
        'cod_precinto': '02',
        'datos_aparato': datos_aparato,
        'medidas': medidas
    }

    aparato.feed(aparato_fields)
    aparatos_fields = {
        'aparato_list': [aparato],
    }
    aparatos.feed(aparatos_fields)

    punto_de_medida_fields = {
        'cod_pm': 'ES1234000000000001JN0F',
        'tipo_movimiento': 'A',
        'tipo_pm': '03',
        'cod_pm_principal': 'ES1234000000000002JN0F',
        'modo_lectura': '1',
        'funcion': 'P',
        'direccion_enlace': '39522',
        'direccion_punto_medida': '000000001',
        'num_linea': '12',
        'telefono_telemedida': '987654321',
        'estado_telefono': '1',
        'clave_acceso': '0000000007',
        'tension_pm': '0',
        'fecha_vigor': '2003-01-01',
        'fecha_alta': '2003-01-01',
        'fecha_baja': '2003-02-01',
        'aparatos': aparatos,
        'comentarios': 'Comentarios Varios',
    }
    punto_de_medida.feed(punto_de_medida_fields)

    puntos_de_medida_fields = {
        'punto_de_medida_list': [punto_de_medida],
    }
    puntos_de_medida.feed(puntos_de_medida_fields)

    return puntos_de_medida


def get_autoconsumo(tipus_info='comer', multi=False):
    '''

    :param obj: fitxer c1, c2, a1 ...
    :param tipus_info: depenent de si es un pas que emet comer o distri es pasa la info de generador i combustible
    :return: instancia de classe Autoconsumo
    '''
    # DatosSuministro
    datos_suministro = c1.DatosSuministro()
    datos_suministro_fields = {
        'tipo_cups': '01',
    }
    datos_suministro.feed(datos_suministro_fields)

    # DatosReparto
    datos_reparto = c1.DatosReparto()
    datos_reparto_fields = {
        'fecha_inicio_reparto': '2020-01-31',
        'ind_reparto_horario': 'N',
        'coeficiente_reparto': '0.20',
    }
    datos_reparto.feed(datos_reparto_fields)

    # UTM
    utm = c1.UTM()
    utm_fields = {
        'x': '100',
        'y': '200',
        'huso': '40',
        'banda': 'E',
    }
    utm.feed(utm_fields)

    # IdTitular
    id_titular = c1.IdTitular()
    id_titular_fields = {
        'tipo_identificador': 'NI',
        'identificador': '111111111H',
    }
    id_titular.feed(id_titular_fields)

    # Nombre
    nombre = c1.Nombre()
    nombre_fields = {
        'nombre_de_pila': 'Juan',
        'primer_apellido': 'López',
        'segundo_apellido': 'Sánchez',
    }
    nombre.feed(nombre_fields)

    # Telefono
    telefono = c1.Telefono()
    telefono_fields = {
        'prefijo_pais': '0034',
        'numero': '933834841',
    }
    telefono.feed(telefono_fields)

    # Telefono 2
    telefono2 = c1.Telefono()
    telefono2_fields = {
        'prefijo_pais': '0034',
        'numero': '633834841',
    }
    telefono2.feed(telefono2_fields)

    # Telefono 3
    telefono3 = c1.Telefono()
    telefono3_fields = {
        'prefijo_pais': '0034',
        'numero': '683834841',
    }
    telefono3.feed(telefono3_fields)

    # TitularRepresentanteGen
    titular = c1.TitularRepresentanteGen()
    titular_representante_gen_fields = {
        'id_titular': id_titular,
        'nombre': nombre,
        'telefono': [telefono, telefono2, telefono3],
        'correo_electronico': 'mail_falso@dominio.com',
    }
    titular.feed(titular_representante_gen_fields)

    # DatosInstGen
    datos_1 = c1.DatosInstGen()
    datos_inst_gen_fields = {
        'cil': 'ES1234000000000001JN0F001',
        'tec_generador': 'b11',
        'pot_instalada_gen': '100',
        'tipo_instalacion': '01',
        'esquema_medida': 'B',
        'ssaa': 'S',
        'unico_contrato': 'S',
        'ref_catastro': '1234567890qwertyuidf',
        'utm': utm,
        'titular_representante_gen': titular,
    }
    if tipus_info == 'distri':
        datos_inst_gen_fields.update({
            'tec_generador': 'b12',
            'combustible': 'Diesel'
        })
    datos_1.feed(datos_inst_gen_fields)

    # DatosCAU
    datos_cau = c1.DatosCAU()
    datos_cau_fields = {
        'cau': 'ES1234000000000001JN0FA001',
        'tipo_autoconsumo': '11',
        'tipo_subseccion': '10',
        'colectivo': 'S',
        'datos_inst_gen': [datos_1],
    }
    datos_cau.feed(datos_cau_fields)
    if tipus_info == 'P0':
        datos_cau.feed({
            'datos_reparto': datos_reparto,
        })
    datos_cau.feed(datos_cau_fields)

    # Autoconsumo
    autoconsumo = c1.Autoconsumo()
    autoconsumo_fields = {
        'datos_suministro': datos_suministro,
        'datos_cau': [datos_cau],
    }
    if multi:
        datos_cau2 = copy.deepcopy(datos_cau)
        autoconsumo_fields['datos_cau'].append(datos_cau2)
    autoconsumo.feed(autoconsumo_fields)

    return autoconsumo


class test_C1(unittest.TestCase):

    def setUp(self):
        self.xml_c101_completo = open(get_data("c101.xml"), "rb")
        self.xml_c102_accept = open(get_data("c102_accept.xml"), "rb")
        self.xml_c102_reject = open(get_data("c102_reject.xml"), "rb")
        self.xml_c105 = open(get_data("c105.xml"), "rb")
        self.xml_c106 = open(get_data("c106.xml"), "rb")
        self.xml_c109 = open(get_data("c109.xml"), "rb")
        self.xml_c111 = open(get_data("c111.xml"), "rb")
        self.xml_c112 = open(get_data("c112.xml"), "rb")

        # RegistrosDocumento
        self.registros_documento = c1.RegistrosDocumento()
        # RegistroDoc
        registro_doc1 = c1.RegistroDoc()
        registro_doc_fields1 = {
            'tipo_doc_aportado': '08',
            'direccion_url': 'http://eneracme.com/docs/NIF11111111H.pdf'
        }
        registro_doc1.feed(registro_doc_fields1)

        registro_doc2 = c1.RegistroDoc()
        registro_doc_fields2 = {
            'tipo_doc_aportado': '07',
            'direccion_url': 'http://eneracme.com/docs/NIF11111111H.pdf'
        }
        registro_doc2.feed(registro_doc_fields2)
        registros_documento_fields = {
            'registro_doc_list': [registro_doc1, registro_doc2],
        }
        self.registros_documento.feed(registros_documento_fields)

        self.cliente = get_cliente()

        self.puntos_de_medida = get_puntos_medida(c1)

    def tearDown(self):
        self.xml_c101_completo.close()
        self.xml_c102_accept.close()
        self.xml_c102_reject.close()
        self.xml_c105.close()
        self.xml_c106.close()
        self.xml_c109.close()
        self.xml_c111.close()
        self.xml_c112.close()

    def test_create_pas01(self):
        # MensajeCambiodeComercializadorSinCambios
        mensaje = c1.MensajeCambiodeComercializadorSinCambios()

        # Cabecera
        cabecera = get_header(step='01')

        # CambiodeComercializadorSinCambios
        cambio_comer = c1.CambiodeComercializadorSinCambios()

        # DatosSolicitud
        datos_solicitud = c1.DatosSolicitud()
        datos_solicitud_fields = {
            'ind_activacion': 'L',
            'ind_esencial': '01',
            'fecha_ultimo_movimiento_ind_esencial': '2016-06-06',
            'fecha_prevista_accion': '2016-06-06',
            'contratacion_incondicional_ps': 'S',
            'contratacion_incondicional_bs': 'S',
            'bono_social': '0',
            'traspaso_cartera': 'S',
        }
        datos_solicitud.feed(datos_solicitud_fields)

        # Cliente
        cliente = self.cliente

        # RegistrosDocumento
        registros_documento = self.registros_documento

        cambiode_comercializador_sin_cambios_fields = {
            'datos_solicitud': datos_solicitud,
            'cliente': cliente,
            'registros_documento': registros_documento,
        }
        cambio_comer.feed(
            cambiode_comercializador_sin_cambios_fields)

        mensaje_cambiode_comercializador_sin_cambios_fields = {
            'cabecera': cabecera,
            'cambiode_comercializador_sin_cambios': cambio_comer,
        }
        mensaje.feed(
            mensaje_cambiode_comercializador_sin_cambios_fields)

        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_c101_completo.read())

    def test_create_pas02(self):
        # MensajeAceptacionCambiodeComercializadorSinCambios
        mensaje = c1.MensajeAceptacionCambiodeComercializadorSinCambios()

        # Cabecera
        cabecera = get_header(step='02')

        # AceptacionCambiodeComercializadorSinCambios
        acept_cambio = c1.AceptacionCambiodeComercializadorSinCambios()

        # DatosAceptacion
        datos_aceptacion = c1.DatosAceptacion()
        datos_aceptacion_fields = {
            'fecha_aceptacion': '2016-06-06',
            'actuacion_campo': 'S',
            'fecha_ultima_lectura_firme': '2016-06-01',
            'bono_social': '0',
        }
        datos_aceptacion.feed(datos_aceptacion_fields)

        # Contrato
        contrato = c1.Contrato()

        # CondicionesContractuales
        condiciones_contractuales = c1.CondicionesContractuales()
        potencias_contratadas = c1.PotenciasContratadas()
        potencias_contratadas.feed({'p1': 1000, 'p2': 2000})
        condiciones_contractuales_fields = {
            'tarifa_atr': '018',
            'potencias_contratadas': potencias_contratadas,
        }
        condiciones_contractuales.feed(condiciones_contractuales_fields)

        contrato_fields = {
            'tipo_contrato_atr': '02',
            'condiciones_contractuales': condiciones_contractuales,
            'tipo_activacion_prevista': 'C0',
            'fecha_activacion_prevista': '2016-07-06',
        }
        contrato.feed(contrato_fields)

        aceptacion_cambiode_comercializador_sin_cambios_fields = {
            'datos_aceptacion': datos_aceptacion,
            'contrato': contrato,
        }
        acept_cambio.feed(
            aceptacion_cambiode_comercializador_sin_cambios_fields)

        mensaje_aceptacion_cambiode_comercializador_sin_cambios_fields = {
            'cabecera': cabecera,
            'aceptacion_cambiode_comercializador_sin_cambios': acept_cambio,
        }
        mensaje.feed(
            mensaje_aceptacion_cambiode_comercializador_sin_cambios_fields)

        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_c102_accept.read())

    def test_create_pas02_rej(self):
        # MensajeRechazo
        mensaje_rechazo = c1.MensajeRechazo()

        # Cabecera
        cabecera = get_header(step='02')

        # MensageRechazos
        rechazos = c1.Rechazos()

        # Rechazos
        r1 = c1.Rechazo()
        r1.feed({
            'secuencial': '1',
            'codigo_motivo': '01',
            'comentarios': 'Motiu de rebuig 01: No existe Punto de Suministro asociado al CUPS'
        })
        r2 = c1.Rechazo()
        r2.feed({
            'secuencial': '2',
            'codigo_motivo': '03',
            'comentarios': 'Cuando el CIF-NIF no coincide con el que figura en la base de datos del Distribuidor'
        })

        # RegistrosDocumento
        registros_documento = self.registros_documento

        rechazos_fields = {
            'fecha_rechazo': '2016-07-20',
            'rechazo_list': [r1, r2],
            'registros_documento': registros_documento,
        }
        rechazos.feed(rechazos_fields)

        mensaje_rechazo_fields = {
            'cabecera': cabecera,
            'rechazos': rechazos,
        }
        mensaje_rechazo.feed(mensaje_rechazo_fields)
        mensaje_rechazo.build_tree()
        xml = str(mensaje_rechazo)
        assertXmlEqual(xml, self.xml_c102_reject.read())

    def test_create_pas05(self):
        # MensajeActivacionCambiodeComercializadorSinCambios
        mensaje = c1.MensajeActivacionCambiodeComercializadorSinCambios()

        # Cabecera
        cabecera = get_header(step='05')

        # ActivacionCambiodeComercializadorSinCambios
        act_cambio = c1.ActivacionCambiodeComercializadorSinCambios()

        # DatosActivacion
        datos_activacion = c1.DatosActivacion()
        datos_activacion_fields = {
            'fecha': '2016-08-21',
            'bono_social': '1',
            'ind_esencial': '01',
            'fecha_ultimo_movimiento_ind_esencial': '2016-06-06',
        }
        datos_activacion.feed(datos_activacion_fields)

        # Contrato
        contrato = c1.Contrato()

        # IdContrato
        id_contrato = c1.IdContrato()
        id_contrato_fields = {
            'cod_contrato': '00001',
        }
        id_contrato.feed(id_contrato_fields)

        # CondicionesContractuales
        condiciones_contractuales = c1.CondicionesContractuales()

        # PotenciasContratadas
        potencias_contratadas = c1.PotenciasContratadas()
        potencias_contratadas.feed({'p1': 1000, 'p2': 2000})

        condiciones_contractuales_fields = {
            'tarifa_atr': '018',
            'periodicidad_facturacion': '01',
            'tipode_telegestion': '01',
            'potencias_contratadas': potencias_contratadas,
            'modo_control_potencia': '1',
            'marca_medida_con_perdidas': 'S',
            'tension_del_suministro': '10',
            'vas_trafo': '50',
            'porcentaje_perdidas': '05',
        }
        condiciones_contractuales.feed(condiciones_contractuales_fields)

        autoconsumo = get_autoconsumo(tipus_info='distri', multi=True)

        # UTM contracte
        utm_c = c1.UTM()
        utm_c_fields = {
            'x': '100',
            'y': '200',
            'huso': '40',
            'banda': 'E',
        }
        utm_c.feed(utm_c_fields)

        contrato_fields = {
            'id_contrato': id_contrato,
            'fecha_inicio': '2019-01-01',
            'data_finalitzacio': '2020-01-01',
            'ref_catastro': '1234567890qwertyuiop',
            'ref_catastro_finca': '1234567890qwer',
            'utm': utm_c,
            'autoconsumo': autoconsumo,
            'tipo_contrato_atr': '02',
            'cups_principal': 'ES1234000000000001JN0F',
            'condiciones_contractuales': condiciones_contractuales,
        }
        contrato.feed(contrato_fields)

        # Puntos de Medida
        puntos_de_medida = self.puntos_de_medida

        # RegistroDoc
        doc1 = c1.RegistroDoc()
        registro_doc_fields1 = {
            'tipo_doc_aportado': '07',
            'direccion_url': 'https://www.google.com/',
        }
        doc1.feed(registro_doc_fields1)
        # RegistrosDocumento
        registros = c1.RegistrosDocumento()
        registros_documento_fields = {
            'registro_doc_list': doc1,
        }
        registros.feed(registros_documento_fields)

        activacion_cambiode_comercializador_sin_cambios_fields = {
            'datos_activacion': datos_activacion,
            'contrato': contrato,
            'puntos_de_medida': puntos_de_medida,
            'registros_documento': registros
        }
        act_cambio.feed(
            activacion_cambiode_comercializador_sin_cambios_fields)

        mensaje_activacion_cambiode_comercializador_sin_cambios_fields = {
            'cabecera': cabecera,
            'activacion_cambiode_comercializador_sin_cambios': act_cambio,
        }
        mensaje.feed(mensaje_activacion_cambiode_comercializador_sin_cambios_fields)
        mensaje.build_tree()
        xml = str(mensaje)

        assertXmlEqual(xml, self.xml_c105.read())

    def test_create_pas06(self):
        # MensajeActivacionComercializadorSaliente
        mensaje_activacion_comercializador_saliente = c1.MensajeActivacionComercializadorSaliente()

        # Cabecera
        cabecera = get_header(step='06')

        # NotificacionComercializadoraSaliente
        notificacion_comercializadora_saliente = c1.NotificacionComercializadorSaliente()

        # DatosNotificacion
        datos_notificacion = c1.DatosNotificacion()
        datos_notificacion_fields = {
            'fecha_activacion': '2016-08-21',
            'ind_bono_social': 'S'
        }
        datos_notificacion.feed(datos_notificacion_fields)

        # Contrato
        contrato = c1.Contrato()
        id_contrato = c1.IdContrato()
        id_contrato.feed({'cod_contrato': '00001'})
        contrato.feed({'id_contrato': id_contrato})

        # PuntosDeMedida
        puntos_de_medida = self.puntos_de_medida

        notificacion_comercializadora_saliente_fields = {
            'datos_notificacion': datos_notificacion,
            'contrato': contrato,
            'puntos_de_medida': puntos_de_medida,
        }
        notificacion_comercializadora_saliente.feed(
            notificacion_comercializadora_saliente_fields)

        mensaje_activacion_comercializador_saliente_fields = {
            'cabecera': cabecera,
            'notificacion_comercializador_saliente': notificacion_comercializadora_saliente,
        }
        mensaje_activacion_comercializador_saliente.feed(
            mensaje_activacion_comercializador_saliente_fields)
        mensaje_activacion_comercializador_saliente.build_tree()
        xml = str(mensaje_activacion_comercializador_saliente)
        assertXmlEqual(xml, self.xml_c106.read())

    def test_create_pas09(self):
        # MensajeAceptacionAnulacion
        mensaje_aceptacion_anulacion = c1.MensajeAceptacionAnulacion()

        # Cabecera
        cabecera = get_header(step='09')

        # AceptacionAnulacion
        aceptacion_anulacion = c1.AceptacionAnulacion()
        aceptacion_anulacion_fields = {
            'fecha_aceptacion': '2017-02-02',
        }
        aceptacion_anulacion.feed(aceptacion_anulacion_fields)

        mensaje_aceptacion_anulacion_fields = {
            'cabecera': cabecera,
            'aceptacion_anulacion': aceptacion_anulacion,
        }
        mensaje_aceptacion_anulacion.feed(mensaje_aceptacion_anulacion_fields)
        mensaje_aceptacion_anulacion.build_tree()
        xml = str(mensaje_aceptacion_anulacion)
        assertXmlEqual(xml, self.xml_c109.read())

    def test_create_pas11(self):
        # MensajeAceptacionCambiodeComercializadorSaliente
        mensaje_aceptacion_cambiode_comercializador_saliente = c1.MensajeAceptacionCambiodeComercializadorSaliente()

        # Cabecera
        cabecera = get_header(step='11')

        # AceptacionCambioComercializadorSaliente
        aceptacion_cambio_comercializador_saliente = c1.AceptacionCambioComercializadorSaliente()
        aceptacion_cambio_comercializador_saliente_fields = {
            'fecha_activacion_prevista': '2017-02-02',
            'ind_bono_social': 'N'
        }
        aceptacion_cambio_comercializador_saliente.feed(aceptacion_cambio_comercializador_saliente_fields)

        mensaje_aceptacion_cambiode_comercializador_saliente_fields = {
            'cabecera': cabecera,
            'aceptacion_cambio_comercializador_saliente': aceptacion_cambio_comercializador_saliente,
        }
        mensaje_aceptacion_cambiode_comercializador_saliente.feed(mensaje_aceptacion_cambiode_comercializador_saliente_fields)
        mensaje_aceptacion_cambiode_comercializador_saliente.build_tree()
        xml = str(mensaje_aceptacion_cambiode_comercializador_saliente)
        assertXmlEqual(xml, self.xml_c111.read())

    def test_create_pas12(self):
        # MensajeRechazoCambiodeComercializadorSaliente
        mensaje_rechazo_cambiode_comercializador_saliente = c1.MensajeRechazoCambiodeComercializadorSaliente()

        # Cabecera
        cabecera = get_header(step='12')

        # RechazoCambioComercializadorSaliente
        rechazo_cambio_comercializador_saliente = c1.RechazoCambioComercializadorSaliente()
        rechazo_cambio_comercializador_saliente_fields = {
            'fecha_rechazo': '2017-02-02',
        }
        rechazo_cambio_comercializador_saliente.feed(
            rechazo_cambio_comercializador_saliente_fields)

        mensaje_rechazo_cambiode_comercializador_saliente_fields = {
            'cabecera': cabecera,
            'rechazo_cambio_comercializador_saliente': rechazo_cambio_comercializador_saliente,
        }
        mensaje_rechazo_cambiode_comercializador_saliente.feed(
            mensaje_rechazo_cambiode_comercializador_saliente_fields)
        mensaje_rechazo_cambiode_comercializador_saliente.build_tree()
        xml = str(mensaje_rechazo_cambiode_comercializador_saliente)
        assertXmlEqual(xml, self.xml_c112.read())


class test_C2(unittest.TestCase):

    def setUp(self):
        self.xml_c201_completo = open(get_data("c201.xml"), "rb")
        self.xml_c202_accept = open(get_data("c202_accept.xml"), "rb")
        self.xml_c203 = open(get_data("c203.xml"), "rb")
        self.xml_c205 = open(get_data("c205.xml"), "rb")
        self.xml_c213 = open(get_data("c213.xml"), "rb")

    def tearDown(self):
        self.xml_c201_completo.close()
        self.xml_c202_accept.close()
        self.xml_c203.close()
        self.xml_c205.close()
        self.xml_c213.close()

    def test_create_pas01(self):
        # MensajeCambiodeComercializadorConCambios
        mensage = c2.MensajeCambiodeComercializadorConCambios()

        # Cabecera
        cabecera = get_header(process='C2', step='01', date='2014-04-16T22:13:37', code='201412111009')

        # CambiodeComercializadorConCambios
        cambiode_comercializador_con_cambios = c2.CambiodeComercializadorConCambios()

        # DatosSolicitud
        datos_solicitud = c2.DatosSolicitud()
        datos_solicitud_fields = {
            'tipo_modificacion': 'S',
            'tipo_solicitud_administrativa': 'S',
            'cnae': '2222',
            'ind_esencial': '01',
            'fecha_ultimo_movimiento_ind_esencial': '2016-06-06',
            'ind_activacion': 'L',
            'fecha_prevista_accion': '2016-06-06',
            'contratacion_incondicional_ps': 'S',
            'contratacion_incondicional_bs': 'N',
            'bono_social': '0',
            'solicitud_tension': 'S',
            'tension_solicitada': '02'
        }
        datos_solicitud.feed(datos_solicitud_fields)

        # DatosSuministro
        datos_suministro = c1.DatosSuministro()
        datos_suministro_fields = {
            'tipo_cups': '01',
            'ref_catastro': '1234567890qwertyuiop',
        }
        datos_suministro.feed(datos_suministro_fields)

        # UTM
        utm = c1.UTM()
        utm_fields = {
            'x': '100',
            'y': '200',
            'huso': '40',
            'banda': 'E',
        }
        utm.feed(utm_fields)

        # IdTitular
        id_titular = c1.IdTitular()
        id_titular_fields = {
            'tipo_identificador': 'NI',
            'identificador': '111111111H',
        }
        id_titular.feed(id_titular_fields)

        # Nombre
        nombre = c1.Nombre()
        nombre_fields = {
            'nombre_de_pila': 'Juan',
            'primer_apellido': 'López',
            'segundo_apellido': 'Sánchez',
        }
        nombre.feed(nombre_fields)

        # Telefono
        telefono = c1.Telefono()
        telefono_fields = {
            'prefijo_pais': '0034',
            'numero': '933834841',
        }
        telefono.feed(telefono_fields)

        # Telefono 2
        telefono2 = c1.Telefono()
        telefono2_fields = {
            'prefijo_pais': '0034',
            'numero': '633834841',
        }
        telefono2.feed(telefono2_fields)

        # Telefono 3
        telefono3 = c1.Telefono()
        telefono3_fields = {
            'prefijo_pais': '0034',
            'numero': '683834841',
        }
        telefono3.feed(telefono3_fields)

        # TitularRepresentanteGen
        titular = c1.TitularRepresentanteGen()
        titular_representante_gen_fields = {
            'id_titular': id_titular,
            'nombre': nombre,
            'telefono': [telefono, telefono2, telefono3],
            'correo_electronico': 'mail_falso@dominio.com',
        }
        titular.feed(titular_representante_gen_fields)

        # DatosInstGen
        datos_1 = c2.DatosInstGen()
        datos_inst_gen_fields = {
            'cil': 'ES1234000000000001JN0F001',
            'pot_instalada_gen': '100',
            'tipo_instalacion': '01',
            'esquema_medida': 'B',
            'ssaa': 'S',
            'unico_contrato': 'S',
            'ref_catastro': '1234567890qwertyuidf',
            'utm': utm,
            'titular_representante_gen': titular,
        }
        datos_1.feed(datos_inst_gen_fields)

        # DatosCAU
        datos_cau = c1.DatosCAU()
        datos_cau_fields = {
            'cau': 'ES1234000000000001JN0FA001',
            'tipo_autoconsumo': '11',
            'tipo_subseccion': '10',
            'colectivo': 'S',
            'datos_inst_gen': [datos_1],
        }
        datos_cau.feed(datos_cau_fields)

        # Autoconsumo
        autoconsumo = c1.Autoconsumo()
        autoconsumo_fields = {
            'datos_suministro': datos_suministro,
            'datos_cau': datos_cau,
        }
        autoconsumo.feed(autoconsumo_fields)

        # Contrato
        contrato = c2.Contrato()

        # CondicionesContractuales
        condiciones_contractuales = c2.CondicionesContractuales()

        # PotenciasContratadas
        potencias_contratadas = c2.PotenciasContratadas()
        potencias_contratadas.feed({'p1': 1000, 'p2': 2000})

        condiciones_contractuales_fields = {
            'tarifa_atr': '018',
            'potencias_contratadas': potencias_contratadas,
            'modo_control_potencia': '1',
        }
        condiciones_contractuales.feed(condiciones_contractuales_fields)

        # Contacto
        contacto = get_contacto()

        contrato_fields = {
            'fecha_finalizacion': '2018-01-01',
            'ref_catastro': '1234567890qwertyuiop',
            'ref_catastro_finca': '1234567890qwer',
            'autoconsumo': autoconsumo,
            'tipo_contrato_atr': '02',
            'cups_principal': "ES1234000000000001JN0F",
            'condiciones_contractuales': condiciones_contractuales,
            'periodicidad_facturacion': '01',
            'consumo_anual_estimado': '5000',
            'contacto': contacto,
        }
        contrato.feed(contrato_fields)

        # Cliente
        cliente = get_cliente(dir=True, tipo_dir='F')

        # Medida
        medida = get_medida_resto()

        # DocTecnica
        doc_tecnica = c2.DocTecnica()

        # DatosCie
        datos_cie = c2.DatosCie()

        # CIEPapel
        cie_papel = c2.CIEPapel()
        cie_papel_fields = {
            'codigo_cie': '1234567',
            'potencia_inst_bt': '3500',
            'fecha_emision_cie': '2015-06-04',
            'fecha_caducidad_cie': '',
            'nif_instalador': '12345678Z',
            'tension_suministro_cie': '10',
            'tipo_suministro': 'VI',
        }
        cie_papel.feed(cie_papel_fields)

        datos_cie_fields = {
            'cie_papel': cie_papel,
            'validez_cie': 'ES',
            'potencia_no_interrumpible': '2000',
        }
        datos_cie.feed(datos_cie_fields)

        # DatosAPM
        datos_apm = c2.DatosAPM()
        datos_apm_fields = {
            'codigo_apm': '1111111111',
            'potencia_inst_at': '5000',
            'fecha_emision_apm': '2015-06-04',
            'fecha_caducidad_apm': '2016-06-04',
            'tension_suministro_apm': '20',
            'codigo_instalador': '0550',
        }
        datos_apm.feed(datos_apm_fields)

        doc_tecnica_fields = {
            'datos_cie': datos_cie,
            'datos_apm': datos_apm,
        }
        doc_tecnica.feed(doc_tecnica_fields)

        # RegistroDoc
        doc1 = d1.RegistroDoc()
        registro_doc_fields1 = {
            'tipo_doc_aportado': '07',
            'direccion_url': 'https://www.google.com/',
        }
        doc1.feed(registro_doc_fields1)

        # RegistrosDocumento
        registros = d1.RegistrosDocumento()
        registros_documento_fields = {
            'registro_doc': doc1,
        }
        registros.feed(registros_documento_fields)

        cambiode_comercializador_con_cambios_fields = {
            'datos_solicitud': datos_solicitud,
            'contrato': contrato,
            'cliente': cliente,
            'medida': medida,
            'doc_tecnica': doc_tecnica,
            'comentarios': 'Comentario',
            'registros_documento': registros

        }
        cambiode_comercializador_con_cambios.feed(
            cambiode_comercializador_con_cambios_fields)

        mensaje_fields = {
            'cabecera': cabecera,
            'cambiode_comercializador_con_cambios': cambiode_comercializador_con_cambios,
        }
        mensage.feed(mensaje_fields)
        mensage.build_tree()
        xml = str(mensage)
        assertXmlEqual(xml, self.xml_c201_completo.read())

    def test_create_pas02(self):
        # MensajeAceptacionCambiodeComercializadorConCambios
        mensaje_aceptacion_cambiode_comercializador_con_cambios = c2.MensajeAceptacionCambiodeComercializadorConCambios()

        # Cabecera
        cabecera = get_header(process='C2', step='02')

        # AceptacionCambiodeComercializadorConCambios
        aceptacion_cambiode_comercializador_con_cambios = c2.AceptacionCambiodeComercializadorConCambios()

        # DatosAceptacion
        datos_aceptacion = c2.DatosAceptacion()
        datos_aceptacion_fields = {
            'fecha_aceptacion': '2016-06-06',
            'potencia_actual': '5000',
            'actuacion_campo': 'S',
            'fecha_ultima_lectura_firme': '2016-06-01',
            'bono_social': '1',
        }
        datos_aceptacion.feed(datos_aceptacion_fields)

        # Contrato
        contrato = c2.Contrato()

        # CondicionesContractuales
        condiciones_contractuales = c2.CondicionesContractuales()

        # PotenciasContratadas
        potencias_contratadas = c2.PotenciasContratadas()
        potencias_contratadas.feed({'p1': 1000, 'p2': 2000})

        condiciones_contractuales_fields = {
            'tarifa_atr': '018',
            'potencias_contratadas': potencias_contratadas,
            'modo_control_potencia': '1',
        }
        condiciones_contractuales.feed(condiciones_contractuales_fields)

        contrato_fields = {
            'tipo_contrato_atr': '02',
            'condiciones_contractuales': condiciones_contractuales,
            'tipo_activacion_prevista': 'C0',
            'fecha_activacion_prevista': '2016-07-06',
        }
        contrato.feed(contrato_fields)

        aceptacion_cambiode_comercializador_con_cambios_fields = {
            'datos_aceptacion': datos_aceptacion,
            'contrato': contrato,
        }
        aceptacion_cambiode_comercializador_con_cambios.feed(
            aceptacion_cambiode_comercializador_con_cambios_fields)

        mensaje_aceptacion_cambiode_comercializador_con_cambios_fields = {
            'cabecera': cabecera,
            'aceptacion_cambiode_comercializador_con_cambios': aceptacion_cambiode_comercializador_con_cambios,
        }
        mensaje_aceptacion_cambiode_comercializador_con_cambios.feed(
            mensaje_aceptacion_cambiode_comercializador_con_cambios_fields)
        mensaje_aceptacion_cambiode_comercializador_con_cambios.build_tree()
        xml = str(mensaje_aceptacion_cambiode_comercializador_con_cambios)
        assertXmlEqual(xml, self.xml_c202_accept.read())

    def test_create_pas03(self):
        # MensajeIncidenciasATRDistribuidor
        mensaje = c2.MensajeIncidenciasATRDistribuidor()

        # Cabecera
        cabecera = get_header(process='C2', step='03')

        # IncidenciasATRDistribuidor
        incidencias_atr_distribuidor = c2.IncidenciasATRDistribuidor()
        i1 = c2.Incidencia()
        incidencia_fields = {
            'secuencial': '1',
            'codigo_motivo': '01',
            'comentarios': 'Com 1',
        }
        i1.feed(incidencia_fields)
        i2 = c2.Incidencia()
        incidencia_fields = {
            'secuencial': '2',
            'codigo_motivo': '08',
            'comentarios': 'Com 2',
        }
        i2.feed(incidencia_fields)

        incidencias_atr_distribuidor_fields = {
            'fecha_incidencia': '2016-07-21',
            'fecha_prevista_accion': '2016-07-22',
            'incidencia_list': [i1, i2],
        }
        incidencias_atr_distribuidor.feed(incidencias_atr_distribuidor_fields)

        mensaje_incidencias_atr_distribuidor_fields = {
            'cabecera': cabecera,
            'incidencias_atr_distribuidor': incidencias_atr_distribuidor,
        }
        mensaje.feed(mensaje_incidencias_atr_distribuidor_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_c203.read())

    def test_create_pas05(self):
        # MensajeActivacionCambiodeComercializadorConCambios
        mensaje = c2.MensajeActivacionCambiodeComercializadorConCambios()

        # Cabecera
        cabecera = get_header(process='C2', step='05')

        # ActivacionCambiodeComercializadorSinCambios
        act_cambio = c2.ActivacionCambiodeComercializadorConCambios()

        # DatosActivacion
        datos_activacion = c2.DatosActivacion()
        datos_activacion_fields = {
            'fecha': '2016-08-21',
            'bono_social': '1',
            'ind_esencial': '01',
            'fecha_ultimo_movimiento_ind_esencial': '2016-06-06',
        }
        datos_activacion.feed(datos_activacion_fields)

        # Contrato
        contrato = c2.Contrato()

        # IdContrato
        id_contrato = c2.IdContrato()
        id_contrato_fields = {
            'cod_contrato': '00001',
        }
        id_contrato.feed(id_contrato_fields)

        # CondicionesContractuales
        condiciones_contractuales = c1.CondicionesContractuales()

        # PotenciasContratadas
        potencias_contratadas = c1.PotenciasContratadas()
        potencias_contratadas.feed({'p1': 1000, 'p2': 2000})

        condiciones_contractuales_fields = {
            'tarifa_atr': '018',
            'periodicidad_facturacion': '01',
            'tipode_telegestion': '01',
            'potencias_contratadas': potencias_contratadas,
            'modo_control_potencia': '1',
            'marca_medida_con_perdidas': 'S',
            'tension_del_suministro': '10',
            'vas_trafo': '50',
            'porcentaje_perdidas': '05',
        }
        condiciones_contractuales.feed(condiciones_contractuales_fields)

        # DatosSuministro
        datos_suministro = c2.DatosSuministro()
        datos_suministro_fields = {
            'tipo_cups': '01',
            'ref_catastro': '1234567890qwertyuiop',
        }
        datos_suministro.feed(datos_suministro_fields)

        autoconsumo = get_autoconsumo('distri')

        puntos_de_medida = get_puntos_medida(c2)

        # UTM contracte
        utm_c = c2.UTM()
        utm_c_fields = {
            'x': '100',
            'y': '200',
            'huso': '40',
            'banda': 'E',
        }
        utm_c.feed(utm_c_fields)

        contrato_fields = {
            'id_contrato': id_contrato,
            'condiciones_contractuales': condiciones_contractuales,
            'fecha_finalizacion': '2020-01-01',
            'ref_catastro': '1234567890qwertyuiop',
            'ref_catastro_finca': '1234567890qwer',
            'utm': utm_c,
            'autoconsumo': autoconsumo,
            'tipo_contrato_atr': '02',
            'cups_principal': "ES1234000000000001JN0F"
        }
        contrato.feed(contrato_fields)

        # RegistroDoc
        doc1 = c2.RegistroDoc()
        registro_doc_fields1 = {
            'tipo_doc_aportado': '07',
            'direccion_url': 'https://www.google.com/',
        }
        doc1.feed(registro_doc_fields1)

        # RegistrosDocumento
        registros = c2.RegistrosDocumento()
        registros_documento_fields = {
            'registro_doc_list': doc1,
        }
        registros.feed(registros_documento_fields)

        activacion_cambiode_comercializador_con_cambios_fields = {
            'datos_activacion': datos_activacion,
            'contrato': contrato,
            'puntos_de_medida': puntos_de_medida,
            'registros_documento': registros
        }
        act_cambio.feed(
            activacion_cambiode_comercializador_con_cambios_fields)

        mensaje_activacion_cambiode_comercializador_con_cambios_fields = {
            'cabecera': cabecera,
            'activacion_cambiode_comercializador_con_cambios': act_cambio,
        }
        mensaje.feed(mensaje_activacion_cambiode_comercializador_con_cambios_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_c205.read())

    def test_create_pas13(self):
        # MensajeContestacionIncidencia
        mensaje = c2.MensajeContestacionIncidencia()

        # Cabecera
        cabecera = get_header(process='C2', step='13')

        # Telefono
        telefono = c2.Telefono()
        telefono_fields = {
            'prefijo_pais': '34',
            'numero': '683834841',
        }
        telefono.feed(telefono_fields)

        # Contacto
        contacto = c2.Contacto()
        contacto_fields = {
            'persona_de_contacto': 'Nombre Inventado',
            'telefonos': [telefono],
            'correo_electronico': 'mail_falso@dominio.com',
        }
        contacto.feed(contacto_fields)

        # ContestacionIncidencia
        contestacion_incidencia = c2.ContestacionIncidencia()
        contestacion_incidencia_fields = {
            'contestacion_incidencia': '02',
            'contacto': contacto
        }
        contestacion_incidencia.feed(contestacion_incidencia_fields)

        mensaje_fields = {
            'cabecera': cabecera,
            'contestacion_incidencia': contestacion_incidencia,
        }
        mensaje.feed(mensaje_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_c213.read())


class test_A1(unittest.TestCase):

        def setUp(self):
            self.xml_a101 = open(get_data("a101.xml"), "rb")
            self.xml_a102_accept = open(get_data("a102_accept.xml"), "rb")
            self.xml_a102_reject = open(get_data("a102_reject.xml"), "rb")

        def tearDown(self):
            self.xml_a101.close()
            self.xml_a102_accept.close()
            self.xml_a102_reject.close()

        def test_create_pas01(self):
            # InfoRegistroAutoconsA1
            mensaje = a1.A101()

            # Cabecera
            cabecera = a1.CabeceraAutoconsumo()
            cabecera_fields = {
                'codigo_empresa_emisora': '09',
                'codigo_ree_empresa_destino': '4321',
                'codigo_del_proceso': 'A1',
                'codigo_del_paso': '01',
                'codigo_de_solicitud': '201605219497',
                'secuencial_de_solicitud': '00',
                'fecha': '2016-06-08T04:24:09',
            }
            cabecera.feed(cabecera_fields)

            # Autoconsumo
            autoconsumo = a1.Autoconsumo()
            autoconsumo_fields = {
                'cau': 'ES1234000000000001JN0FA001',
                'seccion_registro': '1',
                # 'sub_seccion': 'a0',
                'colectivo': 'S',
            }
            autoconsumo.feed(autoconsumo_fields)

            # DatosSuministro
            suministro_1 = a1.DatosSuministro()
            suministro_fields = {
                'cups': 'ES1234000000000001JN0F',
                'tipo_cups': '01',
                'ref_catastro': '1234567890qwertyuiop',
            }
            suministro_1.feed(suministro_fields)

            suministro_2 = a1.DatosSuministro()
            suministro_fields = {
                'cups': 'ES1234000000000002JN0F',
                'tipo_cups': '01',
                'ref_catastro': '1234567890qwertyuiop',
            }
            suministro_2.feed(suministro_fields)

            suministro_3 = a1.DatosSuministro()
            suministro_fields = {
                'cups': 'ES1234000000000003JN0F',
                'tipo_cups': '01',
                'ref_catastro': '1234567890qwertyuiop',
            }
            suministro_3.feed(suministro_fields)

            # UTM
            utm = a1.UTM()
            utm_fields = {
                'x': '100',
                'y': '200',
                'huso': '40',
                'banda': 'E',
            }
            utm.feed(utm_fields)

            # IdTitular
            id_titular = a1.IdTitular()
            id_titular_fields = {
                'tipo_identificador': 'NI',
                'identificador': '111111111H',
            }
            id_titular.feed(id_titular_fields)

            # Nombre
            nombre = a1.Nombre()
            nombre_fields = {
                'nombre_de_pila': 'Juan',
                'primer_apellido': 'López',
                'segundo_apellido': 'Sánchez',
            }
            nombre.feed(nombre_fields)

            # Telefono
            telefono = a1.Telefono()
            telefono_fields = {
                'prefijo_pais': '0034',
                'numero': '933834841',
            }
            telefono.feed(telefono_fields)

            # Telefono 2
            telefono2 = a1.Telefono()
            telefono2_fields = {
                'prefijo_pais': '0034',
                'numero': '633834841',
            }
            telefono2.feed(telefono2_fields)

            # Telefono 3
            telefono3 = a1.Telefono()
            telefono3_fields = {
                'prefijo_pais': '0034',
                'numero': '683834841',
            }
            telefono3.feed(telefono3_fields)

            # Via
            via = a1.Via()
            via_fields = {
                'tipo_via': 'CL',
                'calle': 'Pau Casals',
                'numero_finca': '18',
                'duplicador_finca': '1',
                'escalera': 'D',
                'piso': '3',
                'puerta': '2',
                'tipo_aclarador_finca': 'BI',
                'aclarador_finca': 'Bar',
            }
            via.feed(via_fields)

            # Direccion
            direccion = a1.Direccion()
            direccion_fields = {
                'pais': 'España',
                'provincia': '17',
                'municipio': '171181',
                'poblacion': '17118000400',
                'cod_postal': '17230',
                'via': via
            }
            direccion.feed(direccion_fields)

            # TitularRepresentanteGen
            titular = a1.TitularRepresentanteGen()
            titular_representante_gen_fields = {
                'id_titular': id_titular,
                'nombre': nombre,
                'telefono': [telefono, telefono2, telefono3],
                'correo_electronico': 'mail_falso@dominio.com',
                'direccion': direccion,
            }
            titular.feed(titular_representante_gen_fields)

            # DatosInstGen
            datos_1 = a1.DatosInstGen()
            datos_inst_gen_fields = {
                'cil': 'ES1234000000000001JN0F001',
                'tec_generador': 'b12',
                'combustible': 'Diesel',
                'pot_instalada_gen': '100',
                'tipo_instalacion': '01',
                'esquema_medida': 'B',
                'ssaa': 'S',
                'ref_catastro': '1234567890qwertyuidf',
                'utm': utm,
                'titular_representante_gen': titular,
            }
            datos_1.feed(datos_inst_gen_fields)

            # utm2 = copy.deepcopy(utm)
            # titular2 = copy.deepcopy(titular)

            datos_2 = a1.DatosInstGen()
            datos_inst_gen_fields = {
                'cil': 'ES1234000000000002JN0F001',
                'tec_generador': 'b11',
                'pot_instalada_gen': '100',
                'tipo_instalacion': '01',
                'esquema_medida': 'B',
                'ssaa': 'S',
                'ref_catastro': '1234567890qwertyuidf',
                # 'utm': utm2,
                # 'titular_representante_gen': titular2,
            }
            datos_2.feed(datos_inst_gen_fields)

            # InfoRegistroAutocons
            info = a1.InfoRegistroAutoconsA1()
            info_registro_autocons_fields = {
                'movimiento': 'A',
                'autoconsumo': autoconsumo,
                'datos_suministro': [suministro_1, suministro_2, suministro_3],
                'datos_inst_gen': [datos_1, datos_2],
                'comentarios': 'Esto es un comentario'
            }
            info.feed(info_registro_autocons_fields)

            a101_fields = {
                'cabecera': cabecera,
                'info_registro_autocons': info,
            }
            mensaje.feed(a101_fields)
            mensaje.build_tree()
            xml = str(mensaje)
            assertXmlEqual(xml, self.xml_a101.read())

        def test_create_pas02_accept(self):
            # Cabecera
            cabecera = a1.CabeceraAutoconsumoRechazo()
            cabecera_fields = {
                'codigo_ree_empresa_emisora': '4321',
                'codigo_empresa_destino': '09',
                'codigo_del_proceso': 'A1',
                'codigo_del_paso': '02',
                'codigo_de_solicitud': '201605219497',
                'secuencial_de_solicitud': '00',
                'fecha': '2016-06-08T04:24:09',
            }
            cabecera.feed(cabecera_fields)

            # Rechazo 1
            rechazo1 = a1.Rechazo()
            rechazo1_fields = {
                'secuencial': '00',
                'codigo_motivo': '01',
                'comentarios': 'TODO: ELIMINAR CUANDO LA CNMC ARREGLE EL XSD',
            }
            rechazo1.feed(rechazo1_fields)

            # Rechazos
            rechazos = a1.Rechazos()
            rechazos_fields = {
                'fecha_rechazo': '2016-06-08',
                'rechazo_list': [rechazo1],
            }
            rechazos.feed(rechazos_fields)

            # ActualizacionRegistroAutoconsumo
            a102 = a1.A102()
            a102_fields = {
                'cau': 'ES1234000000000001JN0FA001',
                'rechazos': rechazos,
                'comentarios': 'Esto es un comentario',

            }
            a102.feed(a102_fields)

            # MensajeActualizacionRegistroAutoconsumo
            mensaje = a1.MensajeA102()
            mensaje_a102_fields = {
                'cabecera': cabecera,
                'a102': a102,
            }
            mensaje.feed(mensaje_a102_fields)

            mensaje.build_tree()
            xml = str(mensaje)
            assertXmlEqual(xml, self.xml_a102_accept.read())

        def test_create_pas02_rej(self):
            # Cabecera
            cabecera = a1.CabeceraAutoconsumoRechazo()
            cabecera_fields = {
                'codigo_ree_empresa_emisora': '4321',
                'codigo_empresa_destino': '09',
                'codigo_del_proceso': 'A1',
                'codigo_del_paso': '02',
                'codigo_de_solicitud': '201605219497',
                'secuencial_de_solicitud': '00',
                'fecha': '2016-06-08T04:24:09',
            }
            cabecera.feed(cabecera_fields)

            # Rechazo 1
            rechazo1 = a1.Rechazo()
            rechazo1_fields = {
                'secuencial': '00',
                'codigo_motivo': '01',
                'comentarios': 'Comentario del rechazo',
            }
            rechazo1.feed(rechazo1_fields)
            # Rechazo 2
            rechazo2 = a1.Rechazo()
            rechazo2_fields = {
                'secuencial': '00',
                'codigo_motivo': 'F1',
                'comentarios': 'Comentario del rechazo',
            }
            rechazo2.feed(rechazo2_fields)
            # Rechazo 3
            rechazo3 = a1.Rechazo()
            rechazo3_fields = {
                'secuencial': '00',
                'codigo_motivo': 'F4',
                'comentarios': 'Comentario del rechazo',
            }
            rechazo3.feed(rechazo3_fields)

            # Rechazos
            rechazos = a1.Rechazos()
            rechazos_fields = {
                'fecha_rechazo': '2016-06-08',
                'rechazo_list': [rechazo1, rechazo2, rechazo3],
            }
            rechazos.feed(rechazos_fields)

            # ActualizacionRegistroAutoconsumo
            a102 = a1.A102()
            a102_fields = {
                'cau': 'ES1234000000000001JN0FA001',
                'rechazos': rechazos,
                'comentarios': 'Esto es un comentario',

            }
            a102.feed(a102_fields)

            # MensajeActualizacionRegistroAutoconsumo
            mensaje = a1.MensajeA102()
            mensaje_a102_fields = {
                'cabecera': cabecera,
                'a102': a102,
            }
            mensaje.feed(mensaje_a102_fields)

            mensaje.build_tree()
            xml = str(mensaje)
            assertXmlEqual(xml, self.xml_a102_reject.read())


class test_A3(unittest.TestCase):
    def setUp(self):
        self.xml_a301 = open(get_data("a301.xml"), "rb")
        self.xml_a301_correos = open(get_data("a301_correos.xml"), "rb")
        self.xml_a305_elec = open(get_data("a305_elec.xml"), "rb")

    def tearDown(self):
        self.xml_a301.close()
        self.xml_a301_correos.close()
        self.xml_a305_elec.close()

    def test_create_pas01(self):
        # MensajeAlta
        mensaje_alta = a3.MensajeAlta()

        # Cabecera
        cabecera = get_header(process='A3', step='01', date='2014-04-16T22:13:37', code='201412111009')

        # Alta
        alta = a3.Alta()

        # DatosSolicitud
        datos_solicitud = a3.DatosSolicitud()
        datos_solicitud_fields = {
            'cnae': '2222',
            'ind_esencial': '01',
            'fecha_ultimo_movimiento_ind_esencial': '2016-06-06',
            'ind_activacion': 'L',
            'fecha_prevista_accion': '2016-06-06',
            'solicitud_tension': 'S',
            'tension_solicitada': '01',
        }
        datos_solicitud.feed(datos_solicitud_fields)


        # Contrato
        contrato = a3.Contrato()

        # CondicionesContractuales
        condiciones_contractuales = a3.CondicionesContractuales()

        # PotenciasContratadas
        potencias_contratadas = a3.PotenciasContratadas()
        potencias_contratadas.feed({'p1': 1000, 'p2': 2000})

        condiciones_contractuales_fields = {
            'tarifa_atr': '018',
            'potencias_contratadas': potencias_contratadas,
            'modo_control_potencia': '1'
        }
        condiciones_contractuales.feed(condiciones_contractuales_fields)

        # Contacto
        contacto = get_contacto(email=False)

        # DatosSuministro
        datos_suministro = c1.DatosSuministro()
        datos_suministro_fields = {
            'tipo_cups': '01',
        }
        datos_suministro.feed(datos_suministro_fields)

        # UTM
        utm = c1.UTM()
        utm_fields = {
            'x': '100',
            'y': '200',
            'huso': '40',
            'banda': 'E',
        }
        utm.feed(utm_fields)

        # IdTitular
        id_titular = c1.IdTitular()
        id_titular_fields = {
            'tipo_identificador': 'NI',
            'identificador': '111111111H',
        }
        id_titular.feed(id_titular_fields)

        # Nombre
        nombre = c1.Nombre()
        nombre_fields = {
            'nombre_de_pila': 'Juan',
            'primer_apellido': 'López',
            'segundo_apellido': 'Sánchez',
        }
        nombre.feed(nombre_fields)

        # Telefono
        telefono = c1.Telefono()
        telefono_fields = {
            'prefijo_pais': '0034',
            'numero': '933834841',
        }
        telefono.feed(telefono_fields)

        # Telefono 2
        telefono2 = c1.Telefono()
        telefono2_fields = {
            'prefijo_pais': '0034',
            'numero': '633834841',
        }
        telefono2.feed(telefono2_fields)

        # Telefono 3
        telefono3 = c1.Telefono()
        telefono3_fields = {
            'prefijo_pais': '0034',
            'numero': '683834841',
        }
        telefono3.feed(telefono3_fields)

        # TitularRepresentanteGen
        titular = c1.TitularRepresentanteGen()
        titular_representante_gen_fields = {
            'id_titular': id_titular,
            'nombre': nombre,
            'telefono': [telefono, telefono2, telefono3],
            'correo_electronico': 'mail_falso@dominio.com',
        }
        titular.feed(titular_representante_gen_fields)

        # DatosInstGen
        datos_1 = c2.DatosInstGen()
        datos_inst_gen_fields = {
            'cil': 'ES1234000000000001JN0F001',
            'pot_instalada_gen': '100',
            'tipo_instalacion': '01',
            'esquema_medida': 'B',
            'ssaa': 'S',
            'unico_contrato': 'S',
            'ref_catastro': '1234567890qwertyuidf',
            'utm': utm,
            'titular_representante_gen': titular,
        }
        datos_1.feed(datos_inst_gen_fields)

        # DatosCAU
        datos_cau = c1.DatosCAU()
        datos_cau_fields = {
            'cau': 'ES1234000000000001JN0FA001',
            'tipo_autoconsumo': '11',
            'tipo_subseccion': '10',
            'colectivo': 'S',
            'datos_inst_gen': [datos_1],
        }
        datos_cau.feed(datos_cau_fields)

        # Autoconsumo
        autoconsumo = c1.Autoconsumo()
        autoconsumo_fields = {
            'datos_suministro': datos_suministro,
            'datos_cau': datos_cau,
        }
        autoconsumo.feed(autoconsumo_fields)

        contrato_fields = {
            'fecha_finalizacion': '2018-01-01',
            'ref_catastro': '1234567890qwertyuiop',
            'ref_catastro_finca': '1234567890qwer',
            'autoconsumo': autoconsumo,
            'tipo_contrato_atr': '02',
            'cups_principal': "ES1234000000000001JN0F",
            'condiciones_contractuales': condiciones_contractuales,
            'consumo_anual_estimado': '5000',
            'contacto': contacto,
        }
        contrato.feed(contrato_fields)

        # Cliente
        cliente = get_cliente(dir=True, tipo_dir='F')

        # Medida
        medida = get_medida_resto()

        # DocTecnica
        doc_tecnica = a3.DocTecnica()

        # DatosCie
        datos_cie = a3.DatosCie()

        # CIEElectronico
        cie_electronico = a3.CIEElectronico()
        cie_electronico_fields = {
            'codigo_cie': '1234567',
            'sello_electronico': '11111',
        }
        cie_electronico.feed(cie_electronico_fields)

        datos_cie_fields = {
            'cie_electronico': cie_electronico,
            'validez_cie': 'ES',
        }
        datos_cie.feed(datos_cie_fields)


        # DatosAPM
        datos_apm = a3.DatosAPM()
        datos_apm_fields = {
            'codigo_apm': '1111111111',
            'potencia_inst_at': '5000',
            'fecha_emision_apm': '2015-06-04',
            'fecha_caducidad_apm': '2016-06-04',
            'tension_suministro_apm': '20',
            'codigo_instalador': '0550',
        }
        datos_apm.feed(datos_apm_fields)

        doc_tecnica_fields = {
            'datos_cie': datos_cie,
            'datos_apm': datos_apm,
        }
        doc_tecnica.feed(doc_tecnica_fields)

        alta_fields = {
            'datos_solicitud': datos_solicitud,
            'contrato': contrato,
            'cliente': cliente,
            'medida': medida,
            'doc_tecnica': doc_tecnica,
            'comentarios': 'Comentario',
        }
        alta.feed(alta_fields)

        mensaje_alta_fields = {
            'cabecera': cabecera,
            'alta': alta,
        }
        mensaje_alta.feed(mensaje_alta_fields)
        mensaje_alta.build_tree()
        xml = str(mensaje_alta)
        assertXmlEqual(xml, self.xml_a301.read())

    def test_create_pas01_correos(self):
        # MensajeAlta
        mensaje_alta = a3.MensajeAlta()

        # Cabecera
        cabecera = get_header(process='A3', step='01', date='2014-04-16T22:13:37', code='201412111009')

        # Alta
        alta = a3.Alta()

        # DatosSolicitud
        datos_solicitud = a3.DatosSolicitud()
        datos_solicitud_fields = {
            'cnae': '2222',
            'ind_activacion': 'L',
            'fecha_prevista_accion': '2016-06-06',
        }
        datos_solicitud.feed(datos_solicitud_fields)


        # Contrato
        contrato = a3.Contrato()

        # CondicionesContractuales
        condiciones_contractuales = a3.CondicionesContractuales()

        # PotenciasContratadas
        potencias_contratadas = a3.PotenciasContratadas()
        potencias_contratadas.feed({'p1': 1000, 'p2': 2000})

        condiciones_contractuales_fields = {
            'tarifa_atr': '018',
            'potencias_contratadas': potencias_contratadas,
            'modo_control_potencia': '1'
        }
        condiciones_contractuales.feed(condiciones_contractuales_fields)

        # Contacto
        contacto = get_contacto(email=False)

        contrato_fields = {
            'fecha_finalizacion': '2018-01-01',
            'ref_catastro': '1234567890qwertyuiop',
            'ref_catastro_finca': '1234567890qwer',
            'tipo_autoconsumo': '00',
            'tipo_contrato_atr': '02',
            'condiciones_contractuales': condiciones_contractuales,
            'consumo_anual_estimado': '5000',
            'contacto': contacto,
        }
        contrato.feed(contrato_fields)

        # Cliente
        cliente = get_cliente(dir="correo", tipo_dir='F')

        # Medida
        medida = get_medida_resto()

        # DocTecnica
        doc_tecnica = a3.DocTecnica()

        # DatosCie
        datos_cie = a3.DatosCie()

        # CIEElectronico
        cie_electronico = a3.CIEElectronico()
        cie_electronico_fields = {
            'codigo_cie': '1234567',
            'sello_electronico': '11111',
        }
        cie_electronico.feed(cie_electronico_fields)

        datos_cie_fields = {
            'cie_electronico': cie_electronico,
            'validez_cie': 'ES',
        }
        datos_cie.feed(datos_cie_fields)


        # DatosAPM
        datos_apm = a3.DatosAPM()
        datos_apm_fields = {
            'codigo_apm': '1111111111',
            'potencia_inst_at': '5000',
            'fecha_emision_apm': '2015-06-04',
            'fecha_caducidad_apm': '2016-06-04',
            'tension_suministro_apm': '20',
            'codigo_instalador': '0550',
        }
        datos_apm.feed(datos_apm_fields)

        doc_tecnica_fields = {
            'datos_cie': datos_cie,
            'datos_apm': datos_apm,
        }
        doc_tecnica.feed(doc_tecnica_fields)

        alta_fields = {
            'datos_solicitud': datos_solicitud,
            'contrato': contrato,
            'cliente': cliente,
            'medida': medida,
            'doc_tecnica': doc_tecnica,
            'comentarios': 'Comentario',
        }
        alta.feed(alta_fields)

        mensaje_alta_fields = {
            'cabecera': cabecera,
            'alta': alta,
        }
        mensaje_alta.feed(mensaje_alta_fields)
        mensaje_alta.build_tree()
        xml = str(mensaje_alta)
        assertXmlEqual(xml, self.xml_a301_correos.read())


    def test_create_pas05(self):
        # MensajeActivacionAlta
        mensaje = a3.MensajeActivacionAlta()

        # Cabecera
        cabecera = get_header(process='A3', step='05', date='2014-04-16T22:13:37', code='201412111009')

        # ActivacionCambiodeComercializadorSinCambios
        act_cambio = a3.ActivacionAlta()

        # DatosActivacion
        datos_activacion = a3.DatosActivacion()
        datos_activacion_fields = {
            'fecha': '2018-05-05',
            'ind_esencial': '01',
            'fecha_ultimo_movimiento_ind_esencial': '2016-06-06',
        }
        datos_activacion.feed(datos_activacion_fields)

        # Contrato
        contrato = a3.Contrato()

        # IdContrato
        id_contrato = a3.IdContrato()
        id_contrato_fields = {
            'cod_contrato': '00001',
        }
        id_contrato.feed(id_contrato_fields)

        # DatosSuministro
        datos_suministro = a3.DatosSuministro()
        datos_suministro_fields = {
            'tipo_cups': '01',
        }
        datos_suministro.feed(datos_suministro_fields)

        # UTM
        utm = a3.UTM()
        utm_fields = {
            'x': '100',
            'y': '200',
            'huso': '40',
            'banda': 'E',
        }
        utm.feed(utm_fields)

        # IdTitular
        id_titular = a3.IdTitular()
        id_titular_fields = {
            'tipo_identificador': 'NI',
            'identificador': '111111111H',
        }
        id_titular.feed(id_titular_fields)

        # Nombre
        nombre = a3.Nombre()
        nombre_fields = {
            'nombre_de_pila': 'Juan',
            'primer_apellido': 'López',
            'segundo_apellido': 'Sánchez',
        }
        nombre.feed(nombre_fields)

        # Telefono
        telefono = a3.Telefono()
        telefono_fields = {
            'prefijo_pais': '0034',
            'numero': '933834841',
        }
        telefono.feed(telefono_fields)

        # Telefono 2
        telefono2 = a3.Telefono()
        telefono2_fields = {
            'prefijo_pais': '0034',
            'numero': '633834841',
        }
        telefono2.feed(telefono2_fields)

        # Telefono 3
        telefono3 = a3.Telefono()
        telefono3_fields = {
            'prefijo_pais': '0034',
            'numero': '683834841',
        }
        telefono3.feed(telefono3_fields)

        # TitularRepresentanteGen
        titular = a3.TitularRepresentanteGen()
        titular_representante_gen_fields = {
            'id_titular': id_titular,
            'nombre': nombre,
            'telefono': [telefono, telefono2, telefono3],
            'correo_electronico': 'mail_falso@dominio.com',
        }
        titular.feed(titular_representante_gen_fields)

        # DatosInstGen
        datos_1 = a3.DatosInstGen()
        datos_inst_gen_fields = {
            'cil': 'ES1234000000000001JN0F001',
            'tec_generador': 'b12',
            'combustible': 'Diesel',
            'pot_instalada_gen': '100',
            'tipo_instalacion': '01',
            'esquema_medida': 'B',
            'ssaa': 'S',
            'unico_contrato': 'S',
            'ref_catastro': '1234567890qwertyuidf',
            'utm': utm,
            'titular_representante_gen': titular,
        }
        datos_1.feed(datos_inst_gen_fields)

        # DatosCAU
        datos_cau = a3.DatosCAU()
        datos_cau_fields = {
            'cau': 'ES1234000000000001JN0FA001',
            'tipo_autoconsumo': '11',
            'tipo_subseccion': '10',
            'colectivo': 'S',
            'datos_inst_gen': [datos_1],
        }
        datos_cau.feed(datos_cau_fields)

        # Autoconsumo
        autoconsumo = a3.Autoconsumo()
        autoconsumo_fields = {
            'datos_suministro': datos_suministro,
            'datos_cau': datos_cau,
        }
        autoconsumo.feed(autoconsumo_fields)

        # CondicionesContractuales
        condiciones_contractuales = a3.CondicionesContractuales()

        # PotenciasContratadas
        potencias_contratadas = a3.PotenciasContratadas()
        potencias_contratadas.feed({'p1': 1000, 'p2': 2000})

        condiciones_contractuales_fields = {
            'tarifa_atr': '018',
            'periodicidad_facturacion': '01',
            'tipode_telegestion': '01',
            'potencias_contratadas': potencias_contratadas,
            'modo_control_potencia': '1',
            'marca_medida_con_perdidas': 'S',
            'tension_del_suministro': '10',
            'vas_trafo': '50',
            'porcentaje_perdidas': '05',
        }
        condiciones_contractuales.feed(condiciones_contractuales_fields)

        # UTM contracte
        utm_c = a3.UTM()
        utm_c_fields = {
            'x': '100',
            'y': '200',
            'huso': '40',
            'banda': 'E',
        }
        utm_c.feed(utm_c_fields)

        contrato_fields = {
            'id_contrato': id_contrato,
            'fecha_finalizacion': '2020-01-01',
            'ref_catastro': '1234567890qwertyuiop',
            'ref_catastro_finca': '1234567890qwer',
            'utm': utm_c,
            'autoconsumo': autoconsumo,
            'tipo_contrato_atr': '02',
            'condiciones_contractuales': condiciones_contractuales,
            'cups_principal': "ES1234000000000001JN0F"
        }
        contrato.feed(contrato_fields)

        # RegistroDoc
        doc1 = a3.RegistroDoc()
        registro_doc_fields1 = {
            'tipo_doc_aportado': '07',
            'direccion_url': 'https://www.google.com/',
        }
        doc1.feed(registro_doc_fields1)
        puntos_de_medida = get_puntos_medida(a3)
        activacion_alta_fields = {
            'datos_activacion': datos_activacion,
            'contrato': contrato,
            'puntos_de_medida': puntos_de_medida
        }
        act_cambio.feed(activacion_alta_fields)

        mensaje_activacion_alta_fields = {
            'cabecera': cabecera,
            'activacion_alta': act_cambio,
        }
        mensaje.feed(mensaje_activacion_alta_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_a305_elec.read())


class test_M1(unittest.TestCase):
    def setUp(self):
        self.xml_m101 = open(get_data("m101.xml"), "rb")
        self.xml_m101r = open(get_data("m101r.xml"), "rb")
        self.xml_m105 = open(get_data("m105.xml"), "rb")

    def tearDown(self):
        self.xml_m101.close()
        self.xml_m101r.close()
        self.xml_m105.close()

    def test_create_pas01(self):
        # MensajeModificacionDeATR
        mensaje_modificacion_de_atr = m1.MensajeModificacionDeATR()

        # Cabecera
        cabecera = get_header(process='M1', step='01', date='2014-04-16T22:13:37', code='201412111009')

        # ModificacionDeATR
        modificacion_de_atr = m1.ModificacionDeATR()

        # DatosSolicitud
        datos_solicitud = m1.DatosSolicitud()
        datos_solicitud_fields = {
            'tipo_modificacion': 'S',
            'tipo_solicitud_administrativa': 'S',
            'periodicidad_facturacion': '01',
            'ind_activacion': 'L',
            'fecha_prevista_accion': '2016-06-06',
            'cnae': '2222',
            'ind_esencial': '01',
            'fecha_ultimo_movimiento_ind_esencial': '2016-06-06',
            'bono_social': '1'
        }
        datos_solicitud.feed(datos_solicitud_fields)

        # Contrato
        contrato = m1.Contrato()

        # CondicionesContractuales
        condiciones_contractuales = m1.CondicionesContractuales()

        # PotenciasContratadas
        potencias_contratadas = a3.PotenciasContratadas()
        potencias_contratadas.feed({'p1': 1000, 'p2': 2000})

        condiciones_contractuales_fields = {
            'tarifa_atr': '018',
            'potencias_contratadas': potencias_contratadas,
            'modo_control_potencia': '1',
        }
        condiciones_contractuales.feed(condiciones_contractuales_fields)


        # Contacto
        contacto = get_contacto(email=False)

        # DatosSuministro
        datos_suministro = c1.DatosSuministro()
        datos_suministro_fields = {
            'tipo_cups': '01',
            'ref_catastro': '1234567890qwertyuiop',
        }
        datos_suministro.feed(datos_suministro_fields)

        # UTM
        utm = c1.UTM()
        utm_fields = {
            'x': '100',
            'y': '200',
            'huso': '40',
            'banda': 'E',
        }
        utm.feed(utm_fields)

        # IdTitular
        id_titular = c1.IdTitular()
        id_titular_fields = {
            'tipo_identificador': 'NI',
            'identificador': '111111111H',
        }
        id_titular.feed(id_titular_fields)

        # Nombre
        nombre = c1.Nombre()
        nombre_fields = {
            'nombre_de_pila': 'Juan',
            'primer_apellido': 'López',
            'segundo_apellido': 'Sánchez',
        }
        nombre.feed(nombre_fields)

        # Telefono
        telefono = c1.Telefono()
        telefono_fields = {
            'prefijo_pais': '0034',
            'numero': '933834841',
        }
        telefono.feed(telefono_fields)

        # Telefono 2
        telefono2 = c1.Telefono()
        telefono2_fields = {
            'prefijo_pais': '0034',
            'numero': '633834841',
        }
        telefono2.feed(telefono2_fields)

        # Telefono 3
        telefono3 = c1.Telefono()
        telefono3_fields = {
            'prefijo_pais': '0034',
            'numero': '683834841',
        }
        telefono3.feed(telefono3_fields)

        # TitularRepresentanteGen
        titular = c1.TitularRepresentanteGen()
        titular_representante_gen_fields = {
            'id_titular': id_titular,
            'nombre': nombre,
            'telefono': [telefono, telefono2, telefono3],
            'correo_electronico': 'mail_falso@dominio.com',
        }
        titular.feed(titular_representante_gen_fields)

        # DatosInstGen
        datos_1 = c2.DatosInstGen()
        datos_inst_gen_fields = {
            'cil': 'ES1234000000000001JN0F001',
            'pot_instalada_gen': '100',
            'tipo_instalacion': '01',
            'esquema_medida': 'B',
            'ssaa': 'S',
            'unico_contrato': 'S',
            'ref_catastro': '1234567890qwertyuidf',
            'utm': utm,
            'titular_representante_gen': titular,
        }
        datos_1.feed(datos_inst_gen_fields)

        # DatosCAU
        datos_cau = c1.DatosCAU()
        datos_cau_fields = {
            'cau': 'ES1234000000000001JN0FA001',
            'tipo_autoconsumo': '11',
            'tipo_subseccion': '10',
            'colectivo': 'S',
            'datos_inst_gen': [datos_1],
        }
        datos_cau.feed(datos_cau_fields)

        # Autoconsumo
        autoconsumo = c1.Autoconsumo()
        autoconsumo_fields = {
            'datos_suministro': datos_suministro,
            'datos_cau': datos_cau,
        }
        autoconsumo.feed(autoconsumo_fields)

        contrato_fields = {
            'fecha_finalizacion': '2018-01-01',
            'ref_catastro': '1234567890qwertyuiop',
            'ref_catastro_finca': '1234567890qwer',
            'autoconsumo': autoconsumo,
            'tipo_contrato_atr': '02',
            'cups_principal': "ES1234000000000001JN0F",
            'condiciones_contractuales': condiciones_contractuales,
            'contacto': contacto,
        }
        contrato.feed(contrato_fields)

        # Cliente
        cliente = get_cliente(dir=False, tipo_dir='S')

        # Medida
        medida = m1.MedidaResto()
        medida_fields = {
            'tipo_equipo_medida': 'L00',
            'cambio_propiedad_elemento_edm': 'S',
            'contacto': get_contacto_medida(email=False),
        }
        medida.feed(medida_fields)

        modificacion_de_atr_fields = {
            'datos_solicitud': datos_solicitud,
            'contrato': contrato,
            'cliente': cliente,
            'medida': medida,
        }
        modificacion_de_atr.feed(modificacion_de_atr_fields)

        mensaje_modificacion_de_atr_fields = {
            'cabecera': cabecera,
            'modificacion_de_atr': modificacion_de_atr,
        }
        mensaje_modificacion_de_atr.feed(mensaje_modificacion_de_atr_fields)
        mensaje_modificacion_de_atr.build_tree()
        xml = str(mensaje_modificacion_de_atr)
        assertXmlEqual(xml, self.xml_m101.read())

    def test_create_pas01_r(self):
        # MensajeModificacionDeATR
        mensaje_modificacion_de_atr = m1.MensajeModificacionDeATR()

        # Cabecera
        cabecera = get_header(process='M1', step='01', date='2014-04-16T22:13:37', code='201412111009')

        # ModificacionDeATR
        modificacion_de_atr = m1.ModificacionDeATR()

        # DatosSolicitud
        datos_solicitud = m1.DatosSolicitud()
        datos_solicitud_fields = {
            'tipo_modificacion': 'S',
            'tipo_solicitud_administrativa': 'R',
            'periodicidad_facturacion': '01',
            'ind_activacion': 'L',
            'fecha_prevista_accion': '2016-06-06',
            'cnae': '2222',
            'bono_social': '1'
        }
        datos_solicitud.feed(datos_solicitud_fields)

        # Contrato
        contrato = m1.Contrato()

        # CondicionesContractuales
        condiciones_contractuales = m1.CondicionesContractuales()

        # PotenciasContratadas
        potencias_contratadas = a3.PotenciasContratadas()
        potencias_contratadas.feed({'p1': 1000, 'p2': 2000})

        # DatosSuministro
        datos_suministro = c1.DatosSuministro()
        datos_suministro_fields = {
            'tipo_cups': '01',
            'ref_catastro': '1234567890qwertyuiop',
        }
        datos_suministro.feed(datos_suministro_fields)

        # UTM
        utm = c1.UTM()
        utm_fields = {
            'x': '100',
            'y': '200',
            'huso': '40',
            'banda': 'E',
        }
        utm.feed(utm_fields)

        # IdTitular
        id_titular = c1.IdTitular()
        id_titular_fields = {
            'tipo_identificador': 'NI',
            'identificador': '111111111H',
        }
        id_titular.feed(id_titular_fields)

        # Nombre
        nombre = c1.Nombre()
        nombre_fields = {
            'nombre_de_pila': 'Juan',
            'primer_apellido': 'López',
            'segundo_apellido': 'Sánchez',
        }
        nombre.feed(nombre_fields)

        # Telefono
        telefono = c1.Telefono()
        telefono_fields = {
            'prefijo_pais': '0034',
            'numero': '933834841',
        }
        telefono.feed(telefono_fields)

        # Telefono 2
        telefono2 = c1.Telefono()
        telefono2_fields = {
            'prefijo_pais': '0034',
            'numero': '633834841',
        }
        telefono2.feed(telefono2_fields)

        # Telefono 3
        telefono3 = c1.Telefono()
        telefono3_fields = {
            'prefijo_pais': '0034',
            'numero': '683834841',
        }
        telefono3.feed(telefono3_fields)

        # TitularRepresentanteGen
        titular = c1.TitularRepresentanteGen()
        titular_representante_gen_fields = {
            'id_titular': id_titular,
            'nombre': nombre,
            'telefono': [telefono, telefono2, telefono3],
            'correo_electronico': 'mail_falso@dominio.com',
        }
        titular.feed(titular_representante_gen_fields)

        # DatosInstGen
        datos_1 = c2.DatosInstGen()
        datos_inst_gen_fields = {
            'cil': 'ES1234000000000001JN0F001',
            'pot_instalada_gen': '100',
            'tipo_instalacion': '01',
            'esquema_medida': 'B',
            'ssaa': 'S',
            'unico_contrato': 'S',
            'ref_catastro': '1234567890qwertyuidf',
            'utm': utm,
            'titular_representante_gen': titular,
        }
        datos_1.feed(datos_inst_gen_fields)

        # DatosCAU
        datos_cau = c1.DatosCAU()
        datos_cau_fields = {
            'cau': 'ES1234000000000001JN0FA001',
            'tipo_autoconsumo': '11',
            'tipo_subseccion': '10',
            'colectivo': 'S',
            'datos_inst_gen': [datos_1],
        }
        datos_cau.feed(datos_cau_fields)

        # Autoconsumo
        autoconsumo = c1.Autoconsumo()
        autoconsumo_fields = {
            'datos_suministro': datos_suministro,
            'datos_cau': datos_cau,
        }
        autoconsumo.feed(autoconsumo_fields)

        condiciones_contractuales_fields = {
            'tarifa_atr': '018',
            'potencias_contratadas': potencias_contratadas,
            'modo_control_potencia': '1',
        }
        condiciones_contractuales.feed(condiciones_contractuales_fields)


        # Contacto
        contacto = get_contacto(email=False)

        contrato_fields = {
            'fecha_finalizacion': '2018-01-01',
            'ref_catastro': '1234567890qwertyuiop',
            'ref_catastro_finca': '1234567890qwer',
            'autoconsumo': autoconsumo,
            'tipo_contrato_atr': '02',
            'condiciones_contractuales': condiciones_contractuales,
            'contacto': contacto,
        }
        contrato.feed(contrato_fields)

        # Cliente
        cliente = get_cliente(dir=False, tipo_dir='S')

        # Medida
        medida = m1.MedidaResto()
        medida_fields = {
            'tipo_equipo_medida': 'L00',
            'cambio_propiedad_elemento_edm': 'S',
            'contacto': get_contacto_medida(email=False),
        }
        medida.feed(medida_fields)

        # RegistroDoc
        doc = m1.RegistroDoc()
        registro_doc_fields = {
            'tipo_doc_aportado': '12',
            'direccion_url': 'http://eneracme.com/docs/NIF11111111H.pdf',
        }
        doc.feed(registro_doc_fields)

        # RegistrosDocumento
        registros = d1.RegistrosDocumento()
        registros_documento_fields = {
            'registro_doc': [doc],
        }
        registros.feed(registros_documento_fields)

        modificacion_de_atr_fields = {
            'datos_solicitud': datos_solicitud,
            'contrato': contrato,
            'cliente': cliente,
            'medida': medida,
            'registros_documento': registros,
        }
        modificacion_de_atr.feed(modificacion_de_atr_fields)

        mensaje_modificacion_de_atr_fields = {
            'cabecera': cabecera,
            'modificacion_de_atr': modificacion_de_atr,
        }
        mensaje_modificacion_de_atr.feed(mensaje_modificacion_de_atr_fields)
        mensaje_modificacion_de_atr.build_tree()

        xml = str(mensaje_modificacion_de_atr)
        assertXmlEqual(xml, self.xml_m101r.read())

    def test_create_pas05(self):
        mensaje = m1.MensajeActivacionModificacionDeATR()

        # Cabecera
        cabecera = get_header(process='M1', step='05')

        # ActivacionModificaciones
        act_cambio = m1.ActivacionModificaciones()

        # DatosActivacion
        datos_activacion = m1.DatosActivacion()
        datos_activacion_fields = {
            'fecha': '2016-08-21',
            'bono_social': '1',
            'ind_esencial': '01',
            'fecha_ultimo_movimiento_ind_esencial': '2016-06-06',
        }
        datos_activacion.feed(datos_activacion_fields)

        # Contrato
        contrato = m1.Contrato()

        # IdContrato
        id_contrato = m1.IdContrato()
        id_contrato_fields = {
            'cod_contrato': '00001',
        }
        id_contrato.feed(id_contrato_fields)

        # DatosSuministro
        datos_suministro = m1.DatosSuministro()
        datos_suministro_fields = {
            'tipo_cups': '01',
            'ref_catastro': '1234567890qwertyuiop',
        }
        datos_suministro.feed(datos_suministro_fields)

        # UTM
        utm = m1.UTM()
        utm_fields = {
            'x': '100',
            'y': '200',
            'huso': '40',
            'banda': 'E',
        }
        utm.feed(utm_fields)

        # IdTitular
        id_titular = m1.IdTitular()
        id_titular_fields = {
            'tipo_identificador': 'NI',
            'identificador': '111111111H',
        }
        id_titular.feed(id_titular_fields)

        # Nombre
        nombre = m1.Nombre()
        nombre_fields = {
            'nombre_de_pila': 'Juan',
            'primer_apellido': 'López',
            'segundo_apellido': 'Sánchez',
        }
        nombre.feed(nombre_fields)

        # Telefono
        telefono = m1.Telefono()
        telefono_fields = {
            'prefijo_pais': '0034',
            'numero': '933834841',
        }
        telefono.feed(telefono_fields)

        # Telefono 2
        telefono2 = m1.Telefono()
        telefono2_fields = {
            'prefijo_pais': '0034',
            'numero': '633834841',
        }
        telefono2.feed(telefono2_fields)

        # Telefono 3
        telefono3 = m1.Telefono()
        telefono3_fields = {
            'prefijo_pais': '0034',
            'numero': '683834841',
        }
        telefono3.feed(telefono3_fields)

        # TitularRepresentanteGen
        titular = m1.TitularRepresentanteGen()
        titular_representante_gen_fields = {
            'id_titular': id_titular,
            'nombre': nombre,
            'telefono': [telefono, telefono2, telefono3],
            'correo_electronico': 'mail_falso@dominio.com',
        }
        titular.feed(titular_representante_gen_fields)

        # DatosInstGen
        datos_1 = m1.DatosInstGen()
        datos_inst_gen_fields = {
            'cil': 'ES1234000000000001JN0F001',
            'tec_generador': 'b12',
            'combustible': 'Diesel',
            'pot_instalada_gen': '100',
            'tipo_instalacion': '01',
            'esquema_medida': 'B',
            'ssaa': 'S',
            'unico_contrato': 'S',
            'ref_catastro': '1234567890qwertyuidf',
            'utm': utm,
            'titular_representante_gen': titular,
        }
        datos_1.feed(datos_inst_gen_fields)

        # DatosCAU
        datos_cau = m1.DatosCAU()
        datos_cau_fields = {
            'cau': 'ES1234000000000001JN0FA001',
            'tipo_autoconsumo': '11',
            'tipo_subseccion': '10',
            'colectivo': 'S',
            'datos_inst_gen': [datos_1],
        }
        datos_cau.feed(datos_cau_fields)

        # Autoconsumo
        autoconsumo = m1.Autoconsumo()
        autoconsumo_fields = {
            'datos_suministro': datos_suministro,
            'datos_cau': datos_cau,
        }
        autoconsumo.feed(autoconsumo_fields)

        # CondicionesContractuales
        condiciones_contractuales = m1.CondicionesContractuales()

        # PotenciasContratadas
        potencias_contratadas = c1.PotenciasContratadas()
        potencias_contratadas.feed({'p1': 1000, 'p2': 2000})

        condiciones_contractuales_fields = {
            'tarifa_atr': '018',
            'periodicidad_facturacion': '01',
            'tipode_telegestion': '01',
            'potencias_contratadas': potencias_contratadas,
            'modo_control_potencia': '1',
            'marca_medida_con_perdidas': 'S',
            'tension_del_suministro': '10',
            'vas_trafo': '50',
            'porcentaje_perdidas': '05',
        }
        condiciones_contractuales.feed(condiciones_contractuales_fields)

        # UTM contracte
        utm_c = c1.UTM()
        utm_c_fields = {
            'x': '100',
            'y': '200',
            'huso': '40',
            'banda': 'E',
        }
        utm_c.feed(utm_c_fields)

        contrato_fields = {
            'id_contrato': id_contrato,
            'fecha_finalizacion': '2020-01-01',
            'ref_catastro': '1234567890qwertyuiop',
            'ref_catastro_finca': '1234567890qwer',
            'utm': utm_c,
            'autoconsumo': autoconsumo,
            'tipo_contrato_atr': '02',
            'condiciones_contractuales': condiciones_contractuales,
            'cups_principal': "ES1234000000000001JN0F"
        }
        contrato.feed(contrato_fields)

        puntos_de_medida = get_puntos_medida(a3)
        activacion_alta_fields = {
            'datos_activacion': datos_activacion,
            'contrato': contrato,
            'puntos_de_medida': puntos_de_medida,
        }
        act_cambio.feed(activacion_alta_fields)

        mensaje_activacion_alta_fields = {
            'cabecera': cabecera,
            'activacion_modificaciones': act_cambio,
        }
        mensaje.feed(mensaje_activacion_alta_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_m105.read())


class test_M2(unittest.TestCase):
    def setUp(self):
        self.xml_m202_reject = open(get_data("m202_reject.xml"), "rb")
        self.xml_m205 = open(get_data("m205.xml"), "rb")

    def tearDown(self):
        self.xml_m202_reject.close()
        self.xml_m205.close()

    def test_create_pas02_rej(self):
        # MensajeRechazo
        mensaje_rechazo = m2.MensajeRechazoModificacionDeATRUnidir()

        # Cabecera
        cabecera = get_header(process='M2', step='02')

        # MensageRechazos
        rechazos = m2.Rechazos()

        # Rechazos
        r1 = m2.Rechazo()
        r1.feed({
            'secuencial': '1',
            'codigo_motivo': '01',
            'comentarios': 'Motiu de rebuig 01: No existe Punto de Suministro asociado al CUPS'
        })
        r2 = m2.Rechazo()
        r2.feed({
            'secuencial': '2',
            'codigo_motivo': '03',
            'comentarios': 'Cuando el CIF-NIF no coincide con el que figura en la base de datos del Distribuidor'
        })

        # RegistrosDocumento
        registros_documento = c1.RegistrosDocumento()
        # RegistroDoc
        registro_doc1 = c1.RegistroDoc()
        registro_doc_fields1 = {
            'tipo_doc_aportado': '08',
            'direccion_url': 'http://eneracme.com/docs/NIF11111111H.pdf'
        }
        registro_doc1.feed(registro_doc_fields1)

        registro_doc2 = c1.RegistroDoc()
        registro_doc_fields2 = {
            'tipo_doc_aportado': '07',
            'direccion_url': 'http://eneracme.com/docs/NIF11111111H.pdf'
        }
        registro_doc2.feed(registro_doc_fields2)
        registros_documento_fields = {
            'registro_doc_list': [registro_doc1, registro_doc2],
        }
        registros_documento.feed(registros_documento_fields)

        # Datos CAU
        datos_cau = c1.DatosCAU()
        datos_cau_fields = {
            'cau': 'ES1234000000000001JN0FA001',
        }
        datos_cau.feed(datos_cau_fields)

        rechazos_fields = {
            'fecha_rechazo': '2016-07-20',
            'rechazo_list': [r1, r2],
            'registros_documento': registros_documento,
            'datos_cau': datos_cau
        }
        rechazos.feed(rechazos_fields)

        mensaje_rechazo_fields = {
            'cabecera': cabecera,
            'rechazos': rechazos,
        }
        mensaje_rechazo.feed(mensaje_rechazo_fields)
        mensaje_rechazo.build_tree()
        xml = str(mensaje_rechazo)
        assertXmlEqual(xml, self.xml_m202_reject.read())

    def test_create_pas05(self):
        mensaje = m2.MensajeActivacionModificacionDeATRUnidir()

        # Cabecera
        cabecera = get_header(process='M2', step='05')

        # ActivacionModificaciones
        act_cambio = m2.ActivacionModificaciones()
        motivo_activacion_1 = m2.MotivoActivacionUnidireccional()
        motivo_activacion_1.feed({'motivo': '01'})
        motivo_activacion_2 = m2.MotivoActivacionUnidireccional()
        motivo_activacion_2.feed({'motivo': '02'})
        motivo_activacion_list = [motivo_activacion_1, motivo_activacion_2]

        # DatosActivacion
        datos_activacion = m2.DatosActivacion()
        datos_activacion_fields = {
            'motivo_activacion_list': motivo_activacion_list,
            'fecha': '2016-06-06',
            'bono_social': '1',
            'ind_esencial': '00',
            'fecha_ultimo_movimiento_ind_esencial': '1900-01-01',
        }
        datos_activacion.feed(datos_activacion_fields)

        # Contrato
        contrato = m2.Contrato()

        # IdContrato
        id_contrato = m2.IdContrato()
        id_contrato_fields = {
            'cod_contrato': '00001',
        }
        id_contrato.feed(id_contrato_fields)

        autoconsumo = get_autoconsumo('distri')

        # UTM contracte
        utm_c = c1.UTM()
        utm_c_fields = {
            'x': '100',
            'y': '200',
            'huso': '40',
            'banda': 'E',
        }
        utm_c.feed(utm_c_fields)

        contrato_fields = {
            'id_contrato': id_contrato,
            'fecha_finalizacion': '2016-05-05',
            'ref_catastro': '1234567890qwertyuiop',
            'ref_catastro_finca': '1234567890qwer',
            'utm': utm_c,
            'autoconsumo': autoconsumo,
        }
        contrato.feed(contrato_fields)

        puntos_de_medida = get_puntos_medida(m2)
        activacion_alta_fields = {
            'datos_activacion': datos_activacion,
            'contrato': contrato,
            'puntos_de_medida': puntos_de_medida,
        }
        act_cambio.feed(activacion_alta_fields)

        mensaje_activacion_alta_fields = {
            'cabecera': cabecera,
            'activacion_modificaciones': act_cambio,
        }
        mensaje.feed(mensaje_activacion_alta_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_m205.read())


class test_D1(unittest.TestCase):

    def setUp(self):
        self.xml_d101 = open(get_data("d101.xml"), "rb")
        self.xml_d101_motiu_13 = open(get_data("d101_motiu_13.xml"), "rb")
        self.xml_d101_motiu_13_14 = open(get_data("d101_motiu_13_14.xml"), "rb")
        self.xml_d102_reject = open(get_data("d102_reject.xml"), "rb")
        self.xml_d110 = open(get_data("d110.xml"), "rb")

    def tearDown(self):
        self.xml_d101.close()
        self.xml_d101_motiu_13.close()
        self.xml_d101_motiu_13_14.close()
        self.xml_d102_reject.close()
        self.xml_d110.close()

    def test_create_pas01(self):
        # MensajeNotificacionCambiosATRDesdeDistribuidor
        mensaje = d1.MensajeNotificacionCambiosATRDesdeDistribuidor()

        # Cabecera
        cabecera = d1.Cabecera()
        cabecera_fields = {
            'codigo_ree_empresa_emisora': '1234',
            'codigo_ree_empresa_destino': '4321',
            'codigo_del_proceso': 'D1',
            'codigo_del_paso': '01',
            'codigo_de_solicitud': '201605219497',
            'secuencial_de_solicitud': '00',
            'fecha': '2016-06-08T04:24:09',
            'cups': 'ES0116000000011531LK0F',
        }
        cabecera.feed(cabecera_fields)

        # DatosSuministro
        datos_suministro = c1.DatosSuministro()
        datos_suministro_fields = {
            'tipo_cups': '01',
            'ref_catastro': '1234567890qwertyuiop',
        }
        datos_suministro.feed(datos_suministro_fields)

        # UTM
        utm = c1.UTM()
        utm_fields = {
            'x': '100',
            'y': '200',
            'huso': '40',
            'banda': 'E',
        }
        utm.feed(utm_fields)

        # IdTitular
        id_titular = c1.IdTitular()
        id_titular_fields = {
            'tipo_identificador': 'NI',
            'identificador': '111111111H',
        }
        id_titular.feed(id_titular_fields)

        # Nombre
        nombre = c1.Nombre()
        nombre_fields = {
            'nombre_de_pila': 'Juan',
            'primer_apellido': 'López',
            'segundo_apellido': 'Sánchez',
        }
        nombre.feed(nombre_fields)

        # Telefono
        telefono = c1.Telefono()
        telefono_fields = {
            'prefijo_pais': '0034',
            'numero': '933834841',
        }
        telefono.feed(telefono_fields)

        # Telefono 2
        telefono2 = c1.Telefono()
        telefono2_fields = {
            'prefijo_pais': '0034',
            'numero': '633834841',
        }
        telefono2.feed(telefono2_fields)

        # Telefono 3
        telefono3 = c1.Telefono()
        telefono3_fields = {
            'prefijo_pais': '0034',
            'numero': '683834841',
        }
        telefono3.feed(telefono3_fields)

        # TitularRepresentanteGen
        titular = c1.TitularRepresentanteGen()
        titular_representante_gen_fields = {
            'id_titular': id_titular,
            'nombre': nombre,
            'telefono': [telefono, telefono2, telefono3],
            'correo_electronico': 'mail_falso@dominio.com',
        }
        titular.feed(titular_representante_gen_fields)

        # DatosInstGen
        datos_1 = c1.DatosInstGen()
        datos_inst_gen_fields = {
            'cil': 'ES1234000000000001JN0F001',
            'tec_generador': 'b12',
            'combustible': 'Diesel',
            'pot_instalada_gen': '100',
            'tipo_instalacion': '01',
            'esquema_medida': 'B',
            'ssaa': 'S',
            'unico_contrato': 'S',
            'ref_catastro': '1234567890qwertyuidf',
            'utm': utm,
            'titular_representante_gen': titular,
        }
        datos_1.feed(datos_inst_gen_fields)

        utm2 = copy.deepcopy(utm)
        titular2 = copy.deepcopy(titular)

        datos_2 = c1.DatosInstGen()
        datos_inst_gen_fields = {
            'cil': 'ES1234000000000001JN0F002',
            'tec_generador': 'b11',
            'pot_instalada_gen': '100',
            'tipo_instalacion': '01',
            'esquema_medida': 'B',
            'ssaa': 'S',
            'unico_contrato': 'S',
            'ref_catastro': '1234567890qwertyuidf',
            'utm': utm2,
            'titular_representante_gen': titular2,
        }
        datos_2.feed(datos_inst_gen_fields)

        # DatosCAU
        datos_cau = c1.DatosCAU()
        datos_cau_fields = {
            'cau': 'ES1234000000000001JN0FA001',
            'tipo_autoconsumo': '11',
            'tipo_subseccion': '10',
            'colectivo': 'S',
            'datos_inst_gen': [datos_1, datos_2],
        }
        datos_cau.feed(datos_cau_fields)

        # Autoconsumo
        autoconsumo = c1.Autoconsumo()
        autoconsumo_fields = {
            'datos_suministro': datos_suministro,
            'datos_cau': datos_cau,
        }
        autoconsumo.feed(autoconsumo_fields)
        # InfoRegistroAutocons
        info = d1.InfoRegistroAutocons()
        info_registro_autocons_fields = {
            'movimiento': 'A',
            'autoconsumo': autoconsumo,
        }
        info.feed(info_registro_autocons_fields)

        # RegistroDoc
        doc1 = d1.RegistroDoc()
        registro_doc_fields1 = {
            'tipo_doc_aportado': '07',
            'direccion_url': 'https://www.google.com/',
        }
        doc1.feed(registro_doc_fields1)

        # RegistrosDocumento
        registros = d1.RegistrosDocumento()
        registros_documento_fields = {
            'registro_doc': doc1,
        }
        registros.feed(registros_documento_fields)

        # NotificacionCambiosATRDesdeDistribuidor
        notificacion = d1.NotificacionCambiosATRDesdeDistribuidor()
        notificacion_cambios_atr_desde_distribuidor_fields = {
            'motivo_cambio_atr_desde_distribuidora': '01',
            'fecha_prevista_aplicacion_cambio_atr': '2016-06-09',
            'fecha_maxima_rechazo': '2016-06-09',
            'periodicidad_facturacion': '01',
            'ind_esencial': '01',
            'fecha_ultimo_movimiento_ind_esencial': '2016-06-06',
            'ref_catastro': '1234567890qwertyuiop',
            'ref_catastro_finca': '1234567890qwer',
            'info_registro_autocons': info,
            'registros_documento': registros,
        }
        notificacion.feed(notificacion_cambios_atr_desde_distribuidor_fields)

        mensaje_notificacion_cambios_atr_desde_distribuidor_fields = {
            'cabecera': cabecera,
            'notificacion_cambios_atr_desde_distribuidor': notificacion,
        }
        mensaje.feed(mensaje_notificacion_cambios_atr_desde_distribuidor_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_d101.read())

    def test_create_pas01_motiu_13(self):
        # MensajeNotificacionCambiosATRDesdeDistribuidor
        mensaje = d1.MensajeNotificacionCambiosATRDesdeDistribuidor()

        # Cabecera
        cabecera = d1.Cabecera()
        cabecera_fields = {
            'codigo_ree_empresa_emisora': '1234',
            'codigo_ree_empresa_destino': '4321',
            'codigo_del_proceso': 'D1',
            'codigo_del_paso': '01',
            'codigo_de_solicitud': '201605219497',
            'secuencial_de_solicitud': '00',
            'fecha': '2016-06-08T04:24:09',
            'cups': 'ES0116000000011531LK0F',
        }
        cabecera.feed(cabecera_fields)

        # InfoRegistroAutocons
        info_list = []
        info = d1.InfoRetardoActivAutocons()
        info_retardo_activ_autocons_fields = {
            'codigo_fiscal_factura': '12345678',
            'fecha_inicio_conteo_activ_autocons': '2022-01-01',
            'fecha_desde': '2022-01-01',
            'fecha_hasta': '2022-01-01',
            'dias_retardo_activ_autocons': 15,
            'valor_energia_anual_calculada': 100,
            'valor_energia_horaria_calculada': 200,
            'pot_instalada_gen': 6,
        }
        info.feed(info_retardo_activ_autocons_fields)
        info_list.append(info)
        # NotificacionCambiosATRDesdeDistribuidor
        notificacion = d1.NotificacionCambiosATRDesdeDistribuidor()
        notificacion_cambios_atr_desde_distribuidor_fields = {
            'motivo_cambio_atr_desde_distribuidora': '13',
            'info_retardo_activ_autocons_list': info_list,
        }
        notificacion.feed(notificacion_cambios_atr_desde_distribuidor_fields)

        mensaje_notificacion_cambios_atr_desde_distribuidor_fields = {
            'cabecera': cabecera,
            'notificacion_cambios_atr_desde_distribuidor': notificacion,
        }
        mensaje.feed(mensaje_notificacion_cambios_atr_desde_distribuidor_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_d101_motiu_13.read())

    def test_create_pas01_motiu_13_14(self):
        # MensajeNotificacionCambiosATRDesdeDistribuidor
        mensaje = d1.MensajeNotificacionCambiosATRDesdeDistribuidor()

        # Cabecera
        cabecera = d1.Cabecera()
        cabecera_fields = {
            'codigo_ree_empresa_emisora': '1234',
            'codigo_ree_empresa_destino': '4321',
            'codigo_del_proceso': 'D1',
            'codigo_del_paso': '01',
            'codigo_de_solicitud': '201605219497',
            'secuencial_de_solicitud': '00',
            'fecha': '2016-06-08T04:24:09',
            'cups': 'ES0116000000011531LK0F',
        }
        cabecera.feed(cabecera_fields)

        # InfoRegistroAutocons
        info_list0 = []
        info0 = d1.InfoRetardoActivAutocons()
        info_retardo_activ_autocons_fields0 = {
            'codigo_fiscal_factura': '12345678',
            'fecha_inicio_conteo_activ_autocons': '2022-01-01',
            'fecha_desde': '2022-01-01',
            'fecha_hasta': '2022-01-01',
            'dias_retardo_activ_autocons': 15,
            'valor_energia_anual_calculada': 100,
            'valor_energia_horaria_calculada': 200,
            'pot_instalada_gen': 6,
        }
        info0.feed(info_retardo_activ_autocons_fields0)
        info_list0.append(info0)
        # NotificacionCambiosATRDesdeDistribuidor
        notificacion0 = d1.NotificacionCambiosATRDesdeDistribuidor()
        notificacion_cambios_atr_desde_distribuidor_fields0 = {
            'motivo_cambio_atr_desde_distribuidora': '13',
            'info_retardo_activ_autocons_list': info_list0,
        }
        notificacion0.feed(notificacion_cambios_atr_desde_distribuidor_fields0)

        # InfoRegistroAutocons
        info_list1 = []
        info10 = d1.InfoRetardoActivAutocons()
        info_retardo_activ_autocons_fields10 = {
            'codigo_fiscal_factura': '12345678',
            'fecha_inicio_conteo_activ_autocons': '2022-01-01',
            'fecha_desde': '2022-01-01',
            'fecha_hasta': '2022-01-01',
            'dias_retardo_activ_autocons': 15,
            'valor_energia_anual_calculada': 100,
            'valor_energia_horaria_calculada': 200,
            'pot_instalada_gen': 6,
        }
        info10.feed(info_retardo_activ_autocons_fields10)
        info_list1.append(info10)

        info11 = d1.InfoRetardoActivAutocons()
        info_retardo_activ_autocons_fields11 = {
            'codigo_fiscal_factura': '12345679',
            'fecha_inicio_conteo_activ_autocons': '2022-01-02',
            'fecha_desde': '2022-01-02',
            'fecha_hasta': '2022-01-02',
            'dias_retardo_activ_autocons': 16,
            'valor_energia_anual_calculada': 101,
            'valor_energia_horaria_calculada': 201,
            'pot_instalada_gen': 6,
        }
        info11.feed(info_retardo_activ_autocons_fields11)
        info_list1.append(info11)

        # NotificacionCambiosATRDesdeDistribuidor
        notificacion1 = d1.NotificacionCambiosATRDesdeDistribuidor()
        notificacion_cambios_atr_desde_distribuidor_fields1 = {
            'motivo_cambio_atr_desde_distribuidora': '14',
            'info_retardo_activ_autocons_list': info_list1,
        }
        notificacion1.feed(notificacion_cambios_atr_desde_distribuidor_fields1)

        mensaje_notificacion_cambios_atr_desde_distribuidor_fields = {
            'cabecera': cabecera,
            'notificacion_cambios_atr_desde_distribuidor': [notificacion0, notificacion1],
        }
        mensaje.feed(mensaje_notificacion_cambios_atr_desde_distribuidor_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_d101_motiu_13_14.read())

    def test_create_pas02_rej(self):
        # Cabecera
        cabecera = d1.Cabecera()
        cabecera_fields = {
            'codigo_ree_empresa_emisora': '1234',
            'codigo_ree_empresa_destino': '4321',
            'codigo_del_proceso': 'D1',
            'codigo_del_paso': '02',
            'codigo_de_solicitud': '201607211259',
            'secuencial_de_solicitud': '01',
            'fecha': '2016-07-21T12:59:47',
            'cups': 'ES1234000000000001JN0F',
        }
        cabecera.feed(cabecera_fields)

        # Rechazos
        rechazo = d1.Rechazo()
        rechazo_fields = {
            'secuencial': '1',
            'codigo_motivo': 'F1',
            'comentarios': 'Motiu de rebuig F1'
        }
        rechazo.feed(rechazo_fields)

        # RegistroDoc
        doc1 = d1.RegistroDoc()
        registro_doc_fields1 = {
            'tipo_doc_aportado': '08',
            'direccion_url': 'http://eneracme.com/docs/NIF11111111H.pdf',
        }
        doc1.feed(registro_doc_fields1)

        # RegistroDoc
        doc2 = d1.RegistroDoc()
        registro_doc_fields2 = {
            'tipo_doc_aportado': '07',
            'direccion_url': 'http://eneracme.com/docs/NIF11111111H.pdf',
        }
        doc2.feed(registro_doc_fields2)

        # RegistrosDocumento
        registros = d1.RegistrosDocumento()
        registros_documento_fields = {
            'registro_doc': [doc1, doc2],
        }
        registros.feed(registros_documento_fields)

        # Rechazos
        rechazos = d1.Rechazos()
        rechazos_fields = {
            'fecha_rechazo': '2016-07-20',
            'rechazo': rechazo,
            'registros_documento': registros,
        }
        rechazos.feed(rechazos_fields)

        # MensajeRechazo
        mensaje_rechazo = d1.MensajeRechazo()
        mensaje_rechazo_fields = {
            'cabecera': cabecera,
            'rechazos': rechazos,
        }
        mensaje_rechazo.feed(mensaje_rechazo_fields)

        mensaje_rechazo.build_tree()
        xml = str(mensaje_rechazo)
        assertXmlEqual(xml, self.xml_d102_reject.read())

    def test_create_pas10(self):
        # Cabecera
        cabecera = d1.Cabecera()
        cabecera_fields = {
            'codigo_ree_empresa_emisora': '1234',
            'codigo_ree_empresa_destino': '4321',
            'codigo_del_proceso': 'D1',
            'codigo_del_paso': '10',
            'codigo_de_solicitud': '201605219497',
            'secuencial_de_solicitud': '00',
            'fecha': '2016-06-08T04:24:09',
            'cups': 'ES0116000000011531LK0F',
        }
        cabecera.feed(cabecera_fields)

        datos_anulacion = d1.DatosAnulacion()
        datos_anulacion.feed({'fecha_anulacion': "2016-06-10"})
        node_anulacio = d1.AnulacionNotificacionCambiosATRDesdeDistribuidor()
        node_anulacio.feed({'datos_anulacion': datos_anulacion})

        # MensajeRechazo
        mensaje_anulacion_d1 = d1.MensajeAnulacionD1()
        mensaje_rechazo_fields = {
            'cabecera': cabecera,
            'anulacion_notificacion_cambios_atr_desde_distribuidor': node_anulacio,
        }
        mensaje_anulacion_d1.feed(mensaje_rechazo_fields)

        mensaje_anulacion_d1.build_tree()
        xml = str(mensaje_anulacion_d1)
        assertXmlEqual(xml, self.xml_d110.read())


class test_P0(unittest.TestCase):

    def setUp(self):
        self.xml_p001 = open(get_data("p001.xml"), "rb")
        self.xml_p002_accept = open(get_data("p002_accept.xml"), "rb")
        self.xml_p002_accept_min = open(get_data("p002_accept_min.xml"), "rb")
        self.xml_p002_reject = open(get_data("p002_reject.xml"), "rb")

    def tearDown(self):
        self.xml_p001.close()
        self.xml_p002_accept.close()
        self.xml_p002_reject.close()
        self.xml_p002_accept_min.close()

    def test_create_pas01(self):
        # MensajeSolicitudInformacionAlRegistroDePS
        mensaje = p0.MensajeSolicitudInformacionAlRegistroDePS()

        # Cabecera
        cabecera = p0.Cabecera()
        cabecera_fields = {
            'codigo_ree_empresa_emisora': '1234',
            'codigo_ree_empresa_destino': '4321',
            'codigo_del_proceso': 'P0',
            'codigo_del_paso': '01',
            'codigo_de_solicitud': '201412111009',
            'secuencial_de_solicitud': '01',
            'fecha': '2014-04-16T22:13:37',
            'cups': 'ES1234000000000001JN0F',
        }
        cabecera.feed(cabecera_fields)

        # ValidacionCliente
        validacion_cliente = p0.ValidacionCliente()
        validacion_cliente_fields = {
            'tipo_identificador': 'NI',
            'identificador': '11111111H',
        }
        validacion_cliente.feed(validacion_cliente_fields)

        mensaje_solicitud_informacion_al_registro_de_ps_fields = {
            'cabecera': cabecera,
            'validacion_cliente': validacion_cliente,
        }
        mensaje.feed(mensaje_solicitud_informacion_al_registro_de_ps_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_p001.read())

    def test_create_pas02_accept(self):
        # Cabecera
        cabecera = p0.Cabecera()
        cabecera_fields = {
            'codigo_ree_empresa_emisora': '1234',
            'codigo_ree_empresa_destino': '4321',
            'codigo_del_proceso': 'P0',
            'codigo_del_paso': '02',
            'codigo_de_solicitud': '201607211259',
            'secuencial_de_solicitud': '01',
            'fecha': '2016-07-21T12:59:47',
            'cups': 'ES1234000000000001JN0F',
        }
        cabecera.feed(cabecera_fields)

        # EstadoContratable
        estado_contratable = p0.EstadoContratable()
        estado_contratable_fields = {
            'contratable': 'N',
            'motivo': '03',
            'potencia_max_sin_expediente': 3600
        }
        estado_contratable.feed(estado_contratable_fields)

        # SolicitudEnCurso
        solicitud_en_curso = p0.SolicitudEnCurso()
        solicitud_en_curso_fields = {
            'tipo_solicitud_en_curso': 'C100',
            'paso_cambio_comercializador_en_curso': '02',
        }
        solicitud_en_curso.feed(solicitud_en_curso_fields)

        # PotenciasContratadas
        potencias_contratadas = p0.PotenciasContratadas()
        potencias_contratadas_fields = {
            'p1': 6000,
        }
        potencias_contratadas.feed(potencias_contratadas_fields)

        # CondicionesContractuales
        condiciones_contractuales = p0.CondicionesContractuales()
        condiciones_contractuales_fields = {
            'tarifa_atr': '018',
            'potencias_contratadas': potencias_contratadas,
            'modo_control_potencia': '1',
            'ind_potencia_temporal': 'N',
        }
        condiciones_contractuales.feed(condiciones_contractuales_fields)

        autoconsumo = get_autoconsumo('P0')

        # UTM contracte
        utm_c = c1.UTM()
        utm_c_fields = {
            'x': '100',
            'y': '200',
            'huso': '40',
            'banda': 'E',
        }
        utm_c.feed(utm_c_fields)

        # Esencialidad
        esencialidad = p0.Esencialidad()
        esencialidad_fields = {
            'ind_esencial_no_vigente': 'N',
            'ind_esencial': '00',
            'fecha_ultimo_movimiento_ind_esencial': '2016-05-05',
        }
        esencialidad.feed(esencialidad_fields)

        # Contrato
        contrato = p0.Contrato()
        contrato_fields = {
            'tipo_contrato_atr': '03',
            'cups_principal': 'ES1234000000000001JN0F',
            'fecha_inicio': '2020-01-31',
            'fecha_finalizacion': '2020-03-31',
            'ref_catastro': '1234567890qwertyuiop',
            'ref_catastro_finca': '1234567890qwer',
            'utm': utm_c,
            'autoconsumo': autoconsumo,
            'fecha_ultimo_movimiento_tipo_autocons': '2020-01-01',
            'ind_bono_social': 'N',
            'esencialidad': esencialidad,
            'fecha_ultimo_movimiento_ind_esencial': '2016-05-05',
            'vivienda_habitual': 'S',
            'cnae': '9820',
            'condiciones_contractuales': condiciones_contractuales,
            'modo_facturacion_potencia': '9',
            'no_interrumpible': 'S',
            'potencia_no_interrumpible': '6000',
            'vas_trafo': '50',
            'periodicidad_facturacion': '01',
            'tipo_de_telegestion': '01',
            'icp_activado_telegestion': 'S',
            'peaje_directo': 'S',
            'deposito_garantia': 'N',
        }
        contrato.feed(contrato_fields)

        # DerechosReconocidos
        derechos_reconocidos = p0.DerechosReconocidos()
        derechos_reconocidos_fields = {
            'derecho_acceso': '5000',
            'derechos_extension': '5000',
            'fecha_limite_derechos_extension': '1900-01-01'
        }
        derechos_reconocidos.feed(derechos_reconocidos_fields)

        # CaracteristicasPM
        caracteristicas_pm = p0.CaracteristicasPM()
        caracteristicas_pm_fields = {
            'tipo_pm': '05',
            'tension_pm': '220',
            'relacion_transformacion_intensidad': '20/1000'
        }
        caracteristicas_pm.feed(caracteristicas_pm_fields)

        # Historia
        historia = p0.Historia()
        historia_fields = {
            'fecha_ultimo_movimiento_contratacion': '1900-01-01',
            'fecha_cambio_comercializador': '1900-01-01',
            'fecha_ultima_lectura': '2020-01-01',
            'fecha_ultima_verificacion': '1900-01-01',
            'resultado_ultima_lectura': 'S'
        }
        historia.feed(historia_fields)

        # Equipo1
        equipo1 = p0.Equipo()
        equipo1_fields = {
            'tipo_aparato': 'TT',
            'tipo_equipo': 'L09',
            'tipo_propiedad': '1',
            'codigo_fases_equipo_medida': 'T',
            'tipo_dh_edm': '2',
            'relacion_transformacion_intensidad': '10/100'
        }
        equipo1.feed(equipo1_fields)

        # Equipo2
        equipo2 = p0.Equipo()
        equipo2_fields = {
            'tipo_aparato': 'CG',
            'tipo_equipo': 'L09',
            'tipo_propiedad': '1',
            'codigo_fases_equipo_medida': 'T',
            'tipo_dh_edm': '2',
            'relacion_transformacion_intensidad': '10/100'
        }
        equipo2.feed(equipo2_fields)

        # CIEPapel
        cie_papel = p0.CIEPapel()
        cie_papel_fields = {
            'codigo_cie': '12345678901234567890123456789012345',
            'fecha_emision_cie': '2020-03-01',
            'fecha_caducidad_cie': '2021-03-01',
            'tension_suministro_cie': '02',
            'tipo_suministro': 'IT'
        }
        cie_papel.feed(cie_papel_fields)

        # DatosCie
        datos_cie = p0.DatosCie()
        datos_cie_fields = {
            'potencia_inst_bt': "2000",
            'cie_papel': cie_papel,
            'validez_cie': 'AU'
        }
        datos_cie.feed(datos_cie_fields)

        # DatosAPM
        datos_apm = p0.DatosAPM()
        datos_apm_fields = {
            'codigo_apm': '12345678901234567890123456789012345',
            'potencia_inst_at': '60000',
            'fecha_emision_apm': '2020-01-01',
            'fecha_caducidad_apm': '2021-01-01',
        }
        datos_apm.feed(datos_apm_fields)

        # DocTecnica
        doc_tecnica = p0.DocTecnica()
        doc_tecnica_fields = {
            'cie_disponible': "S",
            'datos_cie': datos_cie,
            'datos_apm': datos_apm,
        }
        doc_tecnica.feed(doc_tecnica_fields)

        # ExpedienteAnomaliaFraude
        expediente_anomalia_fraude = p0.ExpedienteAnomaliaFraude()
        expediente_anomalia_fraude_fields = {
            'expediente_abierto': 'S',
            'codigo_motivo_expediente': 'A002',
        }
        expediente_anomalia_fraude.feed(expediente_anomalia_fraude_fields)

        # ExpedienteAcometida
        expediente_acometida = p0.ExpedienteAcometida()
        expediente_acometida_fields = {
            'expediente_abierto': 'S',
            'codigo_motivo_expediente': '02',
        }
        expediente_acometida.feed(expediente_acometida_fields)

        # Cliente
        cliente_fields = get_cliente(dir=False, tipo_dir='F',
                                     get_only_fields=True)

        telefono1 = c2.Telefono()
        telefono_fields = {
            'prefijo_pais': '0034',
            'numero': '633834841',
        }
        telefono1.feed(telefono_fields)
        telefonos = [telefono1]
        via = c2.Via()
        via.feed({
            'tipo_via': 'PZ',
            'calle': 'MELA MUTERMILCH',
            'numero_finca': '2',
            'duplicador_finca': 'n/a',
            'escalera': '001',
            'piso': '001',
            'puerta': '001',
            'tipo_aclarador_finca': 'BI',
            'aclarador_finca': 'Bloque de Pisos',
        })
        # Direccion
        direccion = c2.Direccion(name="DireccionSuministro")
        direccion_fields = {
            'pais': 'España',
            'provincia': '17',
            'municipio': '17079',
            'poblacion': '17079000501',
            'via': via,
            'cod_postal': '17001',
        }
        direccion.feed(direccion_fields)
        cliente = p0.Cliente()

        cliente_fields['direccion_suministro'] = direccion
        cliente_fields['telefonos'] = telefonos
        cliente_fields['correo_electronico'] = "a@mail.com"
        cliente.feed(cliente_fields)
        puntos_de_medida = p0.PuntosDeMedida()
        punto_medida = p0.PuntoDeMedida()
        punto_medida_fields = {
            "direccion_enlace": "39522",
            "telefono_telemedida": "987654321",
            "clave_acceso": "1234"
        }
        punto_medida.feed(punto_medida_fields)
        puntos_de_medida.feed({'puntos_de_medida_list': [punto_medida]})

        # EnvioInformacionPS
        envio_informacion_ps = p0.EnvioInformacionPS()
        envio_informacion_ps_fields = {
            'resultado_validacion_cliente': 'S',
            'suspension_suministro_impago': 'N',
            'en_vigor': 'S',
            'estado_contratable': estado_contratable,
            'solicitud_en_curso': solicitud_en_curso,
            'tipo_solicitud_en_curso': 'C100',
            'contrato': contrato,
            'potencia_maxima_autorizada': '10000',
            'tension_del_suministro': '02',
            'derechos_reconocidos': derechos_reconocidos,
            'caracteristicas_pm': caracteristicas_pm,
            'historia': historia,
            'cliente': cliente,
            'equipo_list': [equipo1, equipo2],
            'doc_tecnica': doc_tecnica,
            'expediente_anomalia_fraude': expediente_anomalia_fraude,
            'expediente_acometida': expediente_acometida,
            'puntos_de_medida': puntos_de_medida
        }
        envio_informacion_ps.feed(envio_informacion_ps_fields)

        # MensajeAceptacionCambiodeComercializadorSinCambios
        mensaje = p0.MensajeEnvioInformacionPS()
        mensaje_envio_informacion_ps_fields = {
            'cabecera': cabecera,
            'envio_informacion_ps': envio_informacion_ps,
        }
        mensaje.feed(mensaje_envio_informacion_ps_fields)

        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_p002_accept.read())

    def test_create_pas02_rej(self):
        # Cabecera
        cabecera = p0.Cabecera()
        cabecera_fields = {
            'codigo_ree_empresa_emisora': '1234',
            'codigo_ree_empresa_destino': '4321',
            'codigo_del_proceso': 'P0',
            'codigo_del_paso': '02',
            'codigo_de_solicitud': '201607211259',
            'secuencial_de_solicitud': '01',
            'fecha': '2016-07-21T12:59:47',
            'cups': 'ES1234000000000001JN0F',
        }
        cabecera.feed(cabecera_fields)

        # Rechazos
        rechazo = p0.Rechazo()
        rechazo_fields = {
            'secuencial': '1',
            'codigo_motivo': '01',
            'comentarios': 'No existe Punto de Suministro asociado al CUPS'
        }
        rechazo.feed(rechazo_fields)

        # RechazosPeticion
        rechazos_peticion = p0.RechazosPeticion()
        rechazos_peticion_fields = {
            'fecha_rechazo': '2016-07-20',
            'rechazo': rechazo,
        }
        rechazos_peticion.feed(rechazos_peticion_fields)

        # MensajeRechazo
        mensaje_rechazo = p0.MensajeRechazo()
        mensaje_rechazo_fields = {
            'cabecera': cabecera,
            'rechazos_peticion': rechazos_peticion,
        }
        mensaje_rechazo.feed(mensaje_rechazo_fields)

        mensaje_rechazo.build_tree()
        xml = str(mensaje_rechazo)
        assertXmlEqual(xml, self.xml_p002_reject.read())


class test_Q1(unittest.TestCase):

    def setUp(self):
        self.xml_q101 = open(get_data("q101.xml"), "rb")

    def tearDown(self):
        self.xml_q101.close()

    def test_create_pas01(self):
        # MensajeSaldoLecturasFacturacion
        mensaje = q1.MensajeSaldoLecturasFacturacion()

        # Cabecera
        cabecera = get_header(process='Q1', step='01', date='2014-04-16T22:13:37', code='201412111009')
        expediente = f1.Expediente()
        expediente.feed({'numero_expediente': "123123132", 'codigo_solicitud': "333222111"})

        cabecera_fields = {
            'recibo': 'N',
            'codigo_fiscal_factura': "123456798",
            'factura_dispuesta_al_pago': 'S',
            'tipo_factura': "N",
            'motivo_facturacion': "01",
            'codigo_factura_rectificada_anulada': "33333",
            'expediente': expediente
        }
        cabecera.feed(cabecera_fields)
        # Medidas
        medidas = f1.Medidas()

        # ModeloAparato 1
        ma1 = f1.ModeloAparato()

        # Integrador 1
        i1 = f1.Integrador()

        # LecturaDesde
        lectura_desde = f1.LecturaDesde()
        lectura_desde_fields = {
            'fecha': '2014-04-18',
            'procedencia': '20',
            'lectura': 500.0,
        }
        lectura_desde.feed(lectura_desde_fields)

        # LecturaHasta
        lectura_hasta = f1.LecturaHasta()
        lectura_hasta_fields = {
            'fecha': '2014-05-18',
            'procedencia': '20',
            'lectura': 1500.0,
        }
        lectura_hasta.feed(lectura_hasta_fields)

        integrador_fields = {
            'magnitud': 'R2',
            'codigo_periodo': '20',
            'constante_multiplicadora': 1.0,
            'numero_ruedas_enteras': 10,
            'numero_ruedas_decimales': 20,
            'consumo_calculado': 5000,
            'lectura_desde': lectura_desde,
            'lectura_hasta': lectura_hasta,
        }
        i1.feed(integrador_fields)

        modelo_aparato_fields = {
            'tipo_aparato': 'CG',
            'marca_aparato': '135',
            'numero_serie': '012',
            'tipo_dhedm': '2',
            'integrador': [i1],
        }
        ma1.feed(modelo_aparato_fields)

        # ModeloAparato 2
        ma2 = f1.ModeloAparato()
        # Integrador 1
        i1 = f1.Integrador()

        # LecturaDesde
        lectura_desde = f1.LecturaDesde()
        lectura_desde_fields = {
            'fecha': '2014-04-18',
            'procedencia': '30',
            'lectura': 500.0,
        }
        lectura_desde.feed(lectura_desde_fields)

        # LecturaHasta
        lectura_hasta = f1.LecturaHasta()
        lectura_hasta_fields = {
            'fecha': '2014-05-18',
            'procedencia': '30',
            'lectura': 1500.0,
        }
        lectura_hasta.feed(lectura_hasta_fields)

        integrador_fields = {
            'magnitud': 'R3',
            'codigo_periodo': '30',
            'constante_multiplicadora': 1.0,
            'numero_ruedas_enteras': 10,
            'numero_ruedas_decimales': 20,
            'consumo_calculado': 5000,
            'lectura_desde': lectura_desde,
            'lectura_hasta': lectura_hasta,
        }
        i1.feed(integrador_fields)

        # Integrador 2
        i2 = f1.Integrador()

        # LecturaDesde
        lectura_desde = f1.LecturaDesde()
        lectura_desde_fields = {
            'fecha': '2014-04-18',
            'procedencia': '30',
            'lectura': 500.0,
        }
        lectura_desde.feed(lectura_desde_fields)

        # LecturaHasta
        lectura_hasta = f1.LecturaHasta()
        lectura_hasta_fields = {
            'fecha': '2014-05-18',
            'procedencia': '40',
            'lectura': 1500.0,
        }
        lectura_hasta.feed(lectura_hasta_fields)

        # Ajuste
        ajuste = f1.Ajuste()
        ajuste_fields = {
            'codigo_motivo_ajuste': '01',
            'ajuste_por_integrador': 1500.0,
            'comentarios': 'Comentario Ajuste',
        }
        ajuste.feed(ajuste_fields)

        # MotivoEstimacion
        evidencias1 = f1.Evidencias()
        evidencias1.feed({
            'evidencias_distribuidor': 'https://hibirihibiri.evidencia1.com',
        })

        evidencias2 = f1.Evidencias()
        evidencias2.feed({
            'evidencias_distribuidor': 'https://hibirihibiri.evidencia2.com',
        })

        evidencias = [evidencias1, evidencias2]

        motivo_estimacion = f1.MotivoEstimacion()
        motivo_estimacion_fields = {
            'motivo_de_estimacion': '08',
            'comentarios': 'Ojo! Avispas!!',
            'evidencias': evidencias,
            'fecha_intento_lectura': '2014-05-17T22:13:37',
        }
        motivo_estimacion.feed(motivo_estimacion_fields)

        integrador_fields = {
            'magnitud': 'R3',
            'codigo_periodo': '30',
            'constante_multiplicadora': 1.0,
            'numero_ruedas_enteras': 10,
            'numero_ruedas_decimales': 20,
            'consumo_calculado': 5000,
            'lectura_desde': lectura_desde,
            'lectura_hasta': lectura_hasta,
            'ajuste': ajuste,
            'motivo_estimacion': motivo_estimacion,
            'fecha_hora_maximetro': '2014-05-18T22:13:37',
        }
        i2.feed(integrador_fields)

        modelo_aparato_fields = {
            'tipo_aparato': 'CG',
            'marca_aparato': '136',
            'numero_serie': '012',
            'tipo_dhedm': '3',
            'integrador': [i1, i2],
        }
        ma2.feed(modelo_aparato_fields)

        medidas_fields = {
            'cod_pm': '1112223334445556667779',
            'modelo_aparato': [ma1, ma2],
        }
        medidas.feed(medidas_fields)
        energia_neta_gen = f1.EnergiaNetaGen()
        termino_energia_neta_gen = f1.TerminoEnergiaNetaGen()
        periodo1 = f1.PeriodoEnergiaNetaGen()
        periodo1.feed({
            'valor_energia_neta_gen': 1.00,
        })
        periodo2 = f1.PeriodoEnergiaNetaGen()
        periodo2.feed({
            'valor_energia_neta_gen': 2.00,
        })
        periodo3 = f1.PeriodoEnergiaNetaGen()
        periodo3.feed({
            'valor_energia_neta_gen': 3.00,
        })
        termino_energia_neta_gen.feed({
            'fecha_desde': '2016-04-04',
            'fecha_hasta': '2016-05-05',
            'periodos': [periodo1, periodo2, periodo3]
        })
        energia_neta_gen.feed({'termino_energia_neta_gen': termino_energia_neta_gen})

        energia_autoconsumida = f1.EnergiaAutoconsumida()
        termino_energia_autoconsumida = f1.TerminoEnergiaAutoconsumida()
        periodo1 = f1.PeriodoEnergiaAutoconsumida()
        periodo1.feed({
            'valor_energia_autoconsumida': 11.00,
        })
        periodo2 = f1.PeriodoEnergiaAutoconsumida()
        periodo2.feed({
            'valor_energia_autoconsumida': 12.00,
        })
        periodo3 = f1.PeriodoEnergiaAutoconsumida()
        periodo3.feed({
            'valor_energia_autoconsumida': 13.00,
        })
        termino_energia_autoconsumida.feed({
            'fecha_desde': '2016-04-04',
            'fecha_hasta': '2016-05-05',
            'periodos': [periodo1, periodo2, periodo3]
        })
        energia_autoconsumida.feed({
            'termino_energia_autoconsumida': termino_energia_autoconsumida,
        })

        energia_excedentaria = f1.EnergiaExcedentaria()
        termino_energia_excedentaria = f1.TerminoEnergiaExcedentaria()
        periodo1 = f1.PeriodoEnergiaExcedentaria()
        periodo1.feed({
            'valor_energia_excedentaria': 21.00,
        })
        periodo2 = f1.PeriodoEnergiaExcedentaria()
        periodo2.feed({
            'valor_energia_excedentaria': 22.00
        })
        periodo3 = f1.PeriodoEnergiaExcedentaria()
        periodo3.feed({
            'valor_energia_excedentaria': 23.00,
        })
        termino_energia_excedentaria.feed({
            'fecha_desde': '2016-04-04',
            'fecha_hasta': '2016-05-05',
            'periodos': [periodo1, periodo2, periodo3]
        })
        energia_excedentaria.feed({
            'termino_energia_excedentaria': termino_energia_excedentaria,
        })
        energia_neta_gen_inst = copy.deepcopy(energia_neta_gen)
        inst_gen_autoconsumo = f1.InstalacionGenAutoconsumo()
        inst_gen_autoconsumo_fields = {
            'cil': 'ES1234000000000001JN0F001',
            'tipo_instalacion': '01',
            'energia_neta_gen': energia_neta_gen_inst,
        }
        inst_gen_autoconsumo.feed(inst_gen_autoconsumo_fields)
        datos_cau = f1.DatosCAU()
        datos_cau_fields = {
            'cau': 'ES1234000000000001JN0FA001',
            'tipo_autoconsumo': '11',
            'tipo_subseccion': '10',
            'colectivo': 'S',
            'esquema_medida': 'B',
            'instalacion_gen_autoconsumo_list': [inst_gen_autoconsumo],
        }
        datos_cau.feed(datos_cau_fields)

        autoconsumo = f1.Autoconsumo()
        autoconsumo_fields = {
            'energia_neta_gen': energia_neta_gen,
            'energia_autoconsumida': energia_autoconsumida,
            'energia_excedentaria': energia_excedentaria,
            'datos_cau_list': [datos_cau]
        }
        autoconsumo.feed(autoconsumo_fields)
        # Datos
        datos = q1.Datos()

        # Periodo CCH
        periodo_cch = q1.PeriodoCCH()
        periodo_cch_fields = {
            'fecha_desde_cch': '2016-04-04',
            'fecha_hasta_cch': '2016-05-05'
        }
        periodo_cch.feed(periodo_cch_fields)

        # Periodo
        periodo = q1.Periodo()
        periodo_fields = {
            'fecha_desde_factura': '2016-04-04',
            'fecha_hasta_factura': '2016-05-05',
            'numero_dias': 30
        }
        periodo.feed(periodo_fields)

        datos_fields = {
            'tipo_cups': '01',
            'marca_medida_con_perdidas': 'N',
            'vas_trafo': 0,
            'porcentaje_perdidas': 0,
            'indicativo_curva_carga': '01',
            'periodo_cch': periodo_cch,
            'periodo': periodo,
            'tipo_pm': '05',
        }
        datos.feed(datos_fields)

        # Energia activa
        energia_activa = q1.EnergiaActiva()

        # Periodo energia activa 1
        periodo_energia1 = f1.PeriodoEnergiaActiva()
        periodo_energia1_fields = {
            'valor_energia_activa': 100.0
        }
        periodo_energia1.feed(periodo_energia1_fields)

        # Periodo energia activa 2
        periodo_energia2 = f1.PeriodoEnergiaActiva()
        periodo_energia2_fields = {
            'valor_energia_activa': 200.0
        }
        periodo_energia2.feed(periodo_energia2_fields)

        # Periodo energia activa 3
        periodo_energia3 = f1.PeriodoEnergiaActiva()
        periodo_energia3_fields = {
            'valor_energia_activa': 300.0
        }
        periodo_energia3.feed(periodo_energia3_fields)

        # Termino energia activa
        termino = f1.TerminoEnergiaActiva()
        termino_fields = {
            'fecha_desde': '2016-04-04',
            'fecha_hasta': '2016-05-05',
            'periodos': [periodo_energia1, periodo_energia2, periodo_energia3]
        }
        termino.feed(termino_fields)

        energia_activa_fields = {
            'termino_energia_activa': termino
        }
        energia_activa.feed(energia_activa_fields)

        periodo_max = f1.PeriodoInfoAlConsumidor()
        periodo_max.feed({'potencia_max_demandada_anio_movil': 3115})
        periodo_max2 = f1.PeriodoInfoAlConsumidor()
        periodo_max2.feed({'potencia_max_demandada_anio_movil': 4045})
        periodos_maximetros = [periodo_max, periodo_max2]
        informacion_al_consumidor = f1.InformacionAlConsumidor()
        informacion_al_consumidor.feed(
            {
                'fecha_inicio_anio_movil': '2021-01-31',
                'periodos': periodos_maximetros,
                'valor_energia_media_cp': 61083.25
            }
        )

        # JustificacionRectificacion
        justificacion_rectificacion = f1.JustificacionRectificacion()
        justificacion_rectificacion_fields = {
            'motivo_rectificacion_facturacion': '01',
            'motivo_de_estimacion': '08',
            'comentarios': 'Métete tú ahí con esas avispas, listo',
        }
        justificacion_rectificacion.feed(justificacion_rectificacion_fields)

        # InteresesPorRectificacion
        facturas_rectificadas1 = f1.FacturasRectificadas()
        facturas_rectificadas1.feed({
            'numero_factura_rectificada': '987654',
        })

        facturas_rectificadas2 = f1.FacturasRectificadas()
        facturas_rectificadas2.feed({
            'numero_factura_rectificada': '654321',
        })

        intereses_por_rectificacion = f1.InteresesPorRectificacion()
        intereses_por_rectificacion_fields = {
            'facturas_rectificadas': [facturas_rectificadas1, facturas_rectificadas2],
            'concepto_informado': '93',
            'magnitud_integrador': 'AE',
            'codigo_periodo': '92',
            'fecha_desde': '2014-03-18',
            'fecha_hasta': '2014-04-18',
            'unidades_concepto': 27,
        }
        intereses_por_rectificacion.feed(intereses_por_rectificacion_fields)

        # ProrrateoRegularizacion
        prorrateo_regularizacion = f1.ProrrateoRegularizacion()
        prorrateo_regularizacion_fields = {
            'importe_prorrateado': 12.5,
            'numero_prorrateos': 4,
        }
        prorrateo_regularizacion.feed(prorrateo_regularizacion_fields)

        mensaje_saldo_lecturas_facturacion_fields = {
            'cabecera': cabecera,
            'datos': datos,
            'energia_activa': energia_activa,
            'autoconsumo': autoconsumo,
            'medidas': medidas,
            'informacion_consumidor': informacion_al_consumidor,
            'justificacion_rectificacion': justificacion_rectificacion,
            'intereses_por_rectificacion': intereses_por_rectificacion,
            'prorrateo_regularizacion': prorrateo_regularizacion,
        }
        mensaje.feed(mensaje_saldo_lecturas_facturacion_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_q101.read())


class test_W1(unittest.TestCase):

    def setUp(self):
        self.xml_w101 = open(get_data("w101.xml"), "rb")
        self.xml_w102_accept = open(get_data("w102_accept.xml"), "rb")
        self.xml_w102_reject = open(get_data("w102_reject.xml"), "rb")

    def tearDown(self):
        self.xml_w101.close()
        self.xml_w102_accept.close()
        self.xml_w102_reject.close()

    def test_create_pas01(self):
        # MensajeSolicitudAportacionLectura
        mensaje_aportacion_lectura = w1.MensajeSolicitudAportacionLectura()

        # Cabecera
        cabecera = get_header(process='W1', step='01',  date='2014-04-16T22:13:37', code='201412111009')

        # DatosSolicitudAportacionLectura
        datos_solicitud = w1.DatosSolicitudAportacionLectura()
        datos_solicitud_aportacion_lectura_fields = {
            'fecha_lectura': '2015-02-18',
            'tipo_dhedm': '2',
        }
        datos_solicitud.feed(datos_solicitud_aportacion_lectura_fields)

        # LecturaAportada
        la1 = w1.LecturaAportada()
        lectura_aportada_fields = {
            'integrador': 'AE',
            'tipo_codigo_periodo_dh': '21',
            'lectura_propuesta': '0000001162.00',
        }
        la1.feed(lectura_aportada_fields)

        la2 = w1.LecturaAportada()
        lectura_aportada_fields = {
            'integrador': 'AE',
            'tipo_codigo_periodo_dh': '22',
            'lectura_propuesta': '0000003106.00',
        }
        la2.feed(lectura_aportada_fields)

        mensaje_aportacion_lectura_fields = {
            'cabecera': cabecera,
            'datos_solicitud_aportacion_lectura': datos_solicitud,
            'lectura_aportada_list': [la1, la2],
        }
        mensaje_aportacion_lectura.feed(mensaje_aportacion_lectura_fields)
        mensaje_aportacion_lectura.build_tree()
        xml = str(mensaje_aportacion_lectura)
        assertXmlEqual(xml, self.xml_w101.read())

    def test_create_pas02(self):
        # AceptacionAportacionLectura
        mensaje = w1.AceptacionAportacionLectura()

        # Cabecera
        cabecera = get_header(process='W1', step='02',
                              date='2014-04-16T22:13:37', code='201412111009')
        # DatosAceptacionLectura
        datos_aceptacion_lectura = w1.DatosAceptacionLectura()
        datos_aceptacion_lectura_fields = {
            'fecha_aceptacion': '2016-06-06',
        }
        datos_aceptacion_lectura.feed(datos_aceptacion_lectura_fields)

        aceptacion_aportacion_lectura_fields = {
            'cabecera': cabecera,
            'datos_aceptacion_lectura': datos_aceptacion_lectura,
        }
        mensaje.feed(aceptacion_aportacion_lectura_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_w102_accept.read())

    def test_create_pas02_rej(self):
        # MensajeRechazo
        mensaje_rechazo = w1.MensajeRechazo()

        # Cabecera
        cabecera = get_header(process='W1', step='02')

        # Rechazos
        rechazos = w1.Rechazos()

        # Rechazo
        r1 = w1.Rechazo()
        rechazo_fields = {
            'secuencial': '1',
            'codigo_motivo': '01',
            'comentarios': 'Motiu de rebuig 01: No existe Punto de Suministro asociado al CUPS',
        }
        r1.feed(rechazo_fields)

        # RegistrosDocumento
        registros_documento = w1.RegistrosDocumento()

        # RegistroDoc
        rd1 = w1.RegistroDoc()
        registro_doc_fields = {
            'tipo_doc_aportado': '08',
            'direccion_url': 'http://eneracme.com/docs/NIF11111111H.pdf',
        }
        rd1.feed(registro_doc_fields)

        registros_documento_fields = {
            'registro_doc_list': [rd1],
        }
        registros_documento.feed(registros_documento_fields)

        rechazos_fields = {
            'fecha_rechazo': '2016-07-20',
            'rechazo_list': [r1],
            'registros_documento': registros_documento,
        }
        rechazos.feed(rechazos_fields)

        mensaje_rechazo_fields = {
            'cabecera': cabecera,
            'rechazos': rechazos,
        }
        mensaje_rechazo.feed(mensaje_rechazo_fields)
        mensaje_rechazo.build_tree()
        xml = str(mensaje_rechazo)
        assertXmlEqual(xml, self.xml_w102_reject.read())


class test_B1(unittest.TestCase):

    def setUp(self):
        self.xml_b101 = open(get_data("b101.xml"), "rb")
        self.xml_b102_accept = open(get_data("b102_accept.xml"), "rb")
        self.xml_b104_accept = open(get_data("b104_accept.xml"), "rb")
        self.xml_b105 = open(get_data("b105.xml"), "rb")
        self.xml_b116 = open(get_data("b116.xml"), "rb")

    def tearDown(self):
        self.xml_b101.close()
        self.xml_b102_accept.close()
        self.xml_b104_accept.close()
        self.xml_b105.close()
        self.xml_b116.close()

    def test_create_pas01(self):
        # MensajeBajaSuspension
        mensaje_baja_suspension = b1.MensajeBajaSuspension()

        # Cabecera
        cabecera = d1.Cabecera()
        cabecera_fields = {
            'codigo_ree_empresa_emisora': '1234',
            'codigo_ree_empresa_destino': '4321',
            'codigo_del_proceso': 'B1',
            'codigo_del_paso': '01',
            'codigo_de_solicitud': '201605219497',
            'secuencial_de_solicitud': '00',
            'fecha': '2016-06-08T04:24:09',
            'cups': 'ES0116000000011531LK0F',
        }
        cabecera.feed(cabecera_fields)

        # BajaSuspension
        baja_suspension = b1.BajaSuspension()

        # DatosSolicitud
        datos_solicitud = b1.DatosSolicitud()
        datos_solicitud_fields = {
            'ind_activacion': 'L',
            'motivo': '03',
        }
        datos_solicitud.feed(datos_solicitud_fields)

        # Cliente
        cliente = get_cliente()

        baja_suspension_fields = {
            'datos_solicitud': datos_solicitud,
            'cliente': cliente,
            'iban': '444555666',
        }
        baja_suspension.feed(baja_suspension_fields)

        mensaje_baja_suspension_fields = {
            'cabecera': cabecera,
            'baja_suspension': baja_suspension,
        }
        mensaje_baja_suspension.feed(mensaje_baja_suspension_fields)
        mensaje_baja_suspension.build_tree()
        xml = str(mensaje_baja_suspension)
        assertXmlEqual(xml, self.xml_b101.read())

    def test_create_pas02(self):
        # MensajeAceptacionBajaSuspension
        mensaje_aceptacion_baja_suspension = b1.MensajeAceptacionBajaSuspension()

        # Cabecera
        cabecera = get_header(process='B1', step='02')

        # AceptacionBajaSuspension
        aceptacion_baja_suspension = b1.AceptacionBajaSuspension()

        # DatosAceptacion
        datos_aceptacion = b1.DatosAceptacion()
        datos_aceptacion_fields = {
            'fecha_aceptacion': '2016-06-06',
            'actuacion_campo': 'S',
            'fecha_ultima_lectura_firme': '2016-06-01',
            'tipo_activacion_prevista': 'B1',
            'fecha_activacion_prevista': '2016-06-08',
        }
        datos_aceptacion.feed(datos_aceptacion_fields)

        aceptacion_baja_suspension_fields = {
            'datos_aceptacion': datos_aceptacion,
        }
        aceptacion_baja_suspension.feed(aceptacion_baja_suspension_fields)

        mensaje_aceptacion_baja_suspension_fields = {
            'cabecera': cabecera,
            'aceptacion_baja_suspension': aceptacion_baja_suspension,
        }
        mensaje_aceptacion_baja_suspension.feed(mensaje_aceptacion_baja_suspension_fields)
        mensaje_aceptacion_baja_suspension.build_tree()
        xml = str(mensaje_aceptacion_baja_suspension)
        assertXmlEqual(xml, self.xml_b102_accept.read())

    def test_create_pas04(self):
        # MensajeAceptacionAnulacionBaja
        mensaje = b1.MensajeAceptacionAnulacionBaja()

        # Cabecera
        cabecera = get_header(process='B1', step='04')

        # AceptacionAnulacion
        aceptacion_anulacion = b1.AceptacionAnulacion()
        aceptacion_anulacion_fields = {
            'fecha_aceptacion': '2017-02-02',
            'hora_aceptacion': '20:05:10',
        }
        aceptacion_anulacion.feed(aceptacion_anulacion_fields)

        mensaje_aceptacion_anulacion_baja_fields = {
            'cabecera': cabecera,
            'aceptacion_anulacion': aceptacion_anulacion,
        }
        mensaje.feed(mensaje_aceptacion_anulacion_baja_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_b104_accept.read())

    def test_create_pas05(self):
        # MensajeActivacionBajaSuspension
        mensaje = b1.MensajeActivacionBajaSuspension()

        # Cabecera
        cabecera = get_header(process='B1', step='05')

        # ActivacionBaja
        activacion_baja = b1.ActivacionBaja()

        # DatosActivacionBaja
        datos_activacion_baja = b1.DatosActivacionBaja()
        datos_activacion_baja_fields = {
            'fecha_activacion': '2016-08-21',
        }
        datos_activacion_baja.feed(datos_activacion_baja_fields)

        # Contrato
        contrato = b1.Contrato()

        # IdContrato
        id_contrato = b1.IdContrato()
        id_contrato.feed({'cod_contrato': '00001'})
        contrato.feed({'id_contrato': id_contrato})

        # PuntosDeMedida
        puntos_de_medida = c1.PuntosDeMedida()
        # PuntoDeMedida
        punto_de_medida = c1.PuntoDeMedida()
        # Aparatos
        aparatos = c1.Aparatos()
        # Aparato
        aparato = c1.Aparato()

        # ModeloAparato
        modelo_aparato = c1.ModeloAparato()
        modelo_aparato_fields = {
            'tipo_aparato': 'CG',
            'marca_aparato': '132',
            'modelo_marca': '011',
        }
        modelo_aparato.feed(modelo_aparato_fields)

        # DatosAparato
        datos_aparato = c1.DatosAparato()
        datos_aparato_fields = {
            'periodo_fabricacion': '2005',
            'numero_serie': '0000539522',
            'funcion_aparato': 'M',
            'num_integradores': '18',
            'constante_energia': '1.000',
            'constante_maximetro': '1.000',
            'ruedas_enteras': '08',
            'ruedas_decimales': '02',
        }
        datos_aparato.feed(datos_aparato_fields)

        # Medidas
        medidas = c1.Medidas()
        # Medida 1
        medida1 = c1.Medida()
        medida_fields = {
            'tipo_dhedm': '6',
            'periodo': '65',
            'magnitud_medida': 'PM',
            'procedencia': '30',
            'ultima_lectura_firme': '6.00',
            'fecha_lectura_firme': '2003-01-02',
            'anomalia': '01',
            'comentarios': 'Comentario sobre anomalia',
        }
        medida1.feed(medida_fields)
        # Medida 2
        medida2 = c1.Medida()
        medida_fields = {
            'tipo_dhedm': '6',
            'periodo': '66',
            'magnitud_medida': 'PM',
            'procedencia': '30',
            'ultima_lectura_firme': '6.00',
            'fecha_lectura_firme': '2003-01-03',
        }
        medida2.feed(medida_fields)
        medidas_fields = {
            'medida_list': [medida1, medida2],
        }
        medidas.feed(medidas_fields)

        aparato_fields = {
            'modelo_aparato': modelo_aparato,
            'tipo_movimiento': 'CX',
            'tipo_equipo_medida': 'L03',
            'tipo_propiedad_aparato': '1',
            'propietario': 'Desc. Propietario',
            'tipo_dhedm': '6',
            'modo_medida_potencia': '9',
            'lectura_directa': 'N',
            'cod_precinto': '02',
            'datos_aparato': datos_aparato,
            'medidas': medidas,
        }
        aparato.feed(aparato_fields)
        aparatos_fields = {
            'aparato_list': [aparato],
        }
        aparatos.feed(aparatos_fields)

        punto_de_medida_fields = {
            'cod_pm': 'ES1234000000000001JN0F',
            'tipo_movimiento': 'A',
            'tipo_pm': '03',
            'cod_pm_principal': 'ES1234000000000002JN0F',
            'modo_lectura': '1',
            'funcion': 'P',
            'direccion_enlace': '39522',
            'direccion_punto_medida': '000000001',
            'num_linea': '12',
            'telefono_telemedida': '987654321',
            'estado_telefono': '1',
            'clave_acceso': '0000000007',
            'tension_pm': '0',
            'fecha_vigor': '2003-01-01',
            'fecha_alta': '2003-01-01',
            'fecha_baja': '2003-02-01',
            'aparatos': aparatos,
            'comentarios': 'Comentarios Varios',
        }
        punto_de_medida.feed(punto_de_medida_fields)

        puntos_de_medida_fields = {
            'punto_de_medida_list': [punto_de_medida],
        }
        puntos_de_medida.feed(puntos_de_medida_fields)

        activacion_baja_fields = {
            'datos_activacion_baja': datos_activacion_baja,
            'contrato': contrato,
            'puntos_de_medida': puntos_de_medida,
        }
        activacion_baja.feed(activacion_baja_fields)

        mensaje_activacion_baja_suspension_fields = {
            'cabecera': cabecera,
            'activacion_baja': activacion_baja,
        }
        mensaje.feed(mensaje_activacion_baja_suspension_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_b105.read())

    def test_create_pas16(self):
        mensaje = b1.MensajeContestacionIncidencia()

        # Cabecera
        cabecera = get_header(process='B1', step='16')

        # Telefono
        telefono = b1.Telefono()
        telefono_fields = {
            'prefijo_pais': '34',
            'numero': '683834841',
        }
        telefono.feed(telefono_fields)

        # Contacto
        contacto = b1.Contacto()
        contacto_fields = {
            'persona_de_contacto': 'Nombre Inventado',
            'telefonos': [telefono],
            'correo_electronico': 'mail_falso@dominio.com',
        }
        contacto.feed(contacto_fields)

        # ContestacionIncidencia
        contestacion_incidencia = b1.ContestacionIncidencia()
        contestacion_incidencia_fields = {
            'contestacion_incidencia': '02',
            'contacto': contacto
        }
        contestacion_incidencia.feed(contestacion_incidencia_fields)

        mensaje_fields = {
            'cabecera': cabecera,
            'contestacion_incidencia': contestacion_incidencia,
        }
        mensaje.feed(mensaje_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_b116.read())


class test_B2(unittest.TestCase):

    def setUp(self):
        self.xml_b205 = open(get_data("b205.xml"), "rb")

    def tearDown(self):
        self.xml_b205.close()

    def test_create_pas05(self):
        # MensajeActivacionBajaUnidireccional
        mensaje = b2.MensajeActivacionBajaUnidireccional()

        # Cabecera
        cabecera = get_header(process='B2', step='05')

        # ActivacionBaja
        activacion_baja = b2.ActivacionBaja()

        # DatosActivacionBaja
        datos_activacion_baja = b2.DatosActivacionBaja()
        datos_activacion_baja_fields = {
            'motivo': '02',
            'fecha_activacion': '2016-08-21',
        }
        datos_activacion_baja.feed(datos_activacion_baja_fields)

        # Contrato
        contrato = b2.Contrato()

        # IdContrato
        id_contrato = b2.IdContrato()
        id_contrato.feed({'cod_contrato': '00001'})
        contrato.feed({'id_contrato': id_contrato})

        # PuntosDeMedida
        puntos_de_medida = b2.PuntosDeMedida()
        # PuntoDeMedida
        punto_de_medida = b2.PuntoDeMedida()
        # Aparatos
        aparatos = b2.Aparatos()
        # Aparato
        aparato = b2.Aparato()

        # ModeloAparato
        modelo_aparato = b2.ModeloAparato()
        modelo_aparato_fields = {
            'tipo_aparato': 'CG',
            'marca_aparato': '132',
            'modelo_marca': '011',
        }
        modelo_aparato.feed(modelo_aparato_fields)

        # DatosAparato
        datos_aparato = b2.DatosAparato()
        datos_aparato_fields = {
            'periodo_fabricacion': '2005',
            'numero_serie': '0000539522',
            'funcion_aparato': 'M',
            'num_integradores': '18',
            'constante_energia': '1.000',
            'constante_maximetro': '1.000',
            'ruedas_enteras': '08',
            'ruedas_decimales': '02',
        }
        datos_aparato.feed(datos_aparato_fields)

        # Medidas
        medidas = b2.Medidas()
        # Medida 1
        medida1 = c1.Medida()
        medida_fields = {
            'tipo_dhedm': '6',
            'periodo': '65',
            'magnitud_medida': 'PM',
            'procedencia': '30',
            'ultima_lectura_firme': '6.00',
            'fecha_lectura_firme': '2003-01-02',
            'anomalia': '01',
            'comentarios': 'Comentario sobre anomalia',
        }
        medida1.feed(medida_fields)
        # Medida 2
        medida2 = c1.Medida()
        medida_fields = {
            'tipo_dhedm': '6',
            'periodo': '66',
            'magnitud_medida': 'PM',
            'procedencia': '30',
            'ultima_lectura_firme': '6.00',
            'fecha_lectura_firme': '2003-01-03',
        }
        medida2.feed(medida_fields)
        medidas_fields = {
            'medida_list': [medida1, medida2],
        }
        medidas.feed(medidas_fields)

        aparato_fields = {
            'modelo_aparato': modelo_aparato,
            'tipo_movimiento': 'CX',
            'tipo_equipo_medida': 'L03',
            'tipo_propiedad_aparato': '1',
            'propietario': 'Desc. Propietario',
            'tipo_dhedm': '6',
            'modo_medida_potencia': '9',
            'lectura_directa': 'N',
            'cod_precinto': '02',
            'datos_aparato': datos_aparato,
            'medidas': medidas,
        }
        aparato.feed(aparato_fields)
        aparatos_fields = {
            'aparato_list': [aparato],
        }
        aparatos.feed(aparatos_fields)

        punto_de_medida_fields = {
            'cod_pm': 'ES1234000000000001JN0F',
            'tipo_movimiento': 'A',
            'tipo_pm': '03',
            'cod_pm_principal': 'ES1234000000000002JN0F',
            'modo_lectura': '1',
            'funcion': 'P',
            'direccion_enlace': '39522',
            'direccion_punto_medida': '000000001',
            'num_linea': '12',
            'telefono_telemedida': '987654321',
            'estado_telefono': '1',
            'clave_acceso': '0000000007',
            'tension_pm': '0',
            'fecha_vigor': '2003-01-01',
            'fecha_alta': '2003-01-01',
            'fecha_baja': '2003-02-01',
            'aparatos': aparatos,
            'comentarios': 'Comentarios Varios',
        }
        punto_de_medida.feed(punto_de_medida_fields)

        puntos_de_medida_fields = {
            'punto_de_medida_list': [punto_de_medida],
        }
        puntos_de_medida.feed(puntos_de_medida_fields)

        activacion_baja_fields = {
            'datos_activacion_baja': datos_activacion_baja,
            'contrato': contrato,
            'puntos_de_medida': puntos_de_medida,
        }
        activacion_baja.feed(activacion_baja_fields)

        mensaje_activacion_baja_suspension_fields = {
            'cabecera': cabecera,
            'activacion_baja': activacion_baja,
        }
        mensaje.feed(mensaje_activacion_baja_suspension_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_b205.read())


class test_E1(unittest.TestCase):

    def setUp(self):
        self.xml_e101 = open(get_data("e101.xml"), "rb")
        self.xml_e102_accept = open(get_data("e102_accept.xml"), "rb")
        self.xml_e102_reject = open(get_data("e102_reject.xml"), "rb")
        self.xml_e103 = open(get_data("e103.xml"), "rb")
        self.xml_e104 = open(get_data("e104.xml"), "rb")
        self.xml_e105 = open(get_data("e105.xml"), "rb")
        self.xml_e106 = open(get_data("e106.xml"), "rb")
        self.xml_e112 = open(get_data("e112.xml"), "rb")
        self.xml_e113 = open(get_data("e113.xml"), "rb")

        # PuntosDeMedida
        self.puntos_de_medida = e1.PuntosDeMedida()

        # PuntoDeMedida
        punto_de_medida = e1.PuntoDeMedida()

        # Aparatos
        aparatos = e1.Aparatos()

        # Aparato
        aparato = e1.Aparato()

        # ModeloAparato
        modelo_aparato = e1.ModeloAparato()
        modelo_aparato_fields = {
            'tipo_aparato': 'CG',
            'marca_aparato': '132',
            'modelo_marca': '011',
        }
        modelo_aparato.feed(modelo_aparato_fields)

        # DatosAparato
        datos_aparato = e1.DatosAparato()
        datos_aparato_fields = {
            'periodo_fabricacion': '2005',
            'numero_serie': '0000539522',
            'funcion_aparato': 'M',
            'num_integradores': '18',
            'constante_energia': '1.000',
            'constante_maximetro': '1.000',
            'ruedas_enteras': '08',
            'ruedas_decimales': '02',
        }
        datos_aparato.feed(datos_aparato_fields)

        # Medidas
        medidas = e1.Medidas()

        # Medida 1
        medida1 = e1.Medida()
        medida_fields = {
            'tipo_dhedm': '6',
            'periodo': '65',
            'magnitud_medida': 'PM',
            'procedencia': '30',
            'ultima_lectura_firme': '0.00',
            'fecha_lectura_firme': '2003-01-02',
            'anomalia': '01',
            'comentarios': 'Comentario sobre anomalia',
        }
        medida1.feed(medida_fields)

        # Medida 2
        medida2 = e1.Medida()
        medida_fields = {
            'tipo_dhedm': '6',
            'periodo': '66',
            'magnitud_medida': 'PM',
            'procedencia': '30',
            'ultima_lectura_firme': '6.00',
            'fecha_lectura_firme': '2003-01-03',
        }
        medida2.feed(medida_fields)

        medidas_fields = {
            'medida_list': [medida1, medida2],
        }
        medidas.feed(medidas_fields)

        aparato_fields = {
            'modelo_aparato': modelo_aparato,
            'tipo_movimiento': 'CX',
            'tipo_equipo_medida': 'L03',
            'tipo_propiedad_aparato': '1',
            'propietario': 'Desc. Propietario',
            'tipo_dhedm': '6',
            'modo_medida_potencia': '9',
            'lectura_directa': 'N',
            'cod_precinto': '02',
            'datos_aparato': datos_aparato,
            'medidas': medidas
        }

        aparato.feed(aparato_fields)
        aparatos_fields = {
            'aparato_list': [aparato],
        }
        aparatos.feed(aparatos_fields)

        punto_de_medida_fields = {
            'cod_pm': 'ES1234000000000001JN0F',
            'tipo_movimiento': 'A',
            'tipo_pm': '03',
            'cod_pm_principal': 'ES1234000000000002JN0F',
            'modo_lectura': '1',
            'funcion': 'P',
            'direccion_enlace': '39522',
            'direccion_punto_medida': '000000001',
            'num_linea': '12',
            'telefono_telemedida': '987654321',
            'estado_telefono': '1',
            'clave_acceso': '0000000007',
            'tension_pm': '0',
            'fecha_vigor': '2003-01-01',
            'fecha_alta': '2003-01-01',
            'fecha_baja': '2003-02-01',
            'aparatos': aparatos,
            'comentarios': 'Comentarios Varios',
        }
        punto_de_medida.feed(punto_de_medida_fields)

        puntos_de_medida_fields = {
            'punto_de_medida_list': [punto_de_medida],
        }
        self.puntos_de_medida.feed(puntos_de_medida_fields)

    def tearDown(self):
        self.xml_e101.close()
        self.xml_e102_accept.close()
        self.xml_e102_reject.close()
        self.xml_e103.close()
        self.xml_e104.close()
        self.xml_e105.close()
        self.xml_e106.close()
        self.xml_e112.close()
        self.xml_e113.close()

    def test_create_pas01(self):
        # MensajeSolicitudDesistimiento
        mensaje = e1.MensajeSolicitudDesistimiento()

        # Cabecera
        cabecera = get_header(process='E1', step='01')

        # IdCliente
        id_cliente = e1.IdCliente()
        id_cliente_fields = {
            'tipo_identificador': 'NI',
            'identificador': '11111111H',
            'tipo_persona': 'F',
        }
        id_cliente.feed(id_cliente_fields)

        # RegistrosDocumento
        registros_documento = r1.RegistrosDocumento()
        # RegistroDoc
        rd1 = w1.RegistroDoc()
        registro_doc_fields = {
            'tipo_doc_aportado': '08',
            'direccion_url': 'http://eneracme.com/docs/NIF11111111H.pdf',
        }
        rd1.feed(registro_doc_fields)
        rd2 = w1.RegistroDoc()
        registro_doc_fields = {
            'tipo_doc_aportado': '07',
            'direccion_url': 'http://eneracme.com/docs/NIF11111111H.pdf',
        }
        rd2.feed(registro_doc_fields)
        registros_documento_fields = {
            'registro_doc_list': [rd1, rd2],
        }
        registros_documento.feed(registros_documento_fields)

        # SolicitudDesistimiento
        solicitud_desistimiento = e1.SolicitudDesistimiento()
        solicitud_desistimiento_fields = {
            'codigo_de_solicitud_ref': '201605219400',
            'tipo_de_solicitud': '01',
            'ind_esencial': '01',
            'fecha_ultimo_movimiento_ind_esencial': '2016-06-06',
            'id_cliente': id_cliente,
            'registros_documento': registros_documento,
        }
        solicitud_desistimiento.feed(solicitud_desistimiento_fields)

        mensaje_fields = {
            'cabecera': cabecera,
            'solicitud_desistimiento': solicitud_desistimiento,
        }
        mensaje.feed(mensaje_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_e101.read())

    def test_create_pas02_accept(self):
        # MensajeAceptacionDesistimiento
        mensaje = e1.MensajeAceptacionDesistimiento()

        # Cabecera
        cabecera = get_header(process='E1', step='02')

        # AceptacionDesistimiento
        aceptacion_desistimiento = e1.AceptacionDesistimiento()
        aceptacion_desistimiento_fields = {
            'fecha_aceptacion': '2020-05-01',
            'ind_anulable': 'S',
            'actuacion_campo': 'S',
            'fecha_activacion_prevista': '2020-05-06',
        }
        aceptacion_desistimiento.feed(aceptacion_desistimiento_fields)

        mensaje_fields = {
            'cabecera': cabecera,
            'aceptacion_desistimiento': aceptacion_desistimiento,
        }
        mensaje.feed(mensaje_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_e102_accept.read())

    def test_create_pas02_reject(self):
        # MensajeRechazo
        mensaje_rechazo = e1.MensajeRechazo()

        # Cabecera
        cabecera = get_header(process='E1', step='02')

        # Rechazos
        rechazos = e1.Rechazos()

        # Rechazo 1
        reb1 = e1.Rechazo()
        rechazo1_fields = {
            'secuencial': '1',
            'codigo_motivo': '01',
            'comentarios': 'Motiu de rebuig 01: No existe Punto de Suministro asociado al CUPS',
        }
        reb1.feed(rechazo1_fields)

        # Rechazo 2
        reb2 = e1.Rechazo()
        rechazo2_fields = {
            'secuencial': '2',
            'codigo_motivo': '03',
            'comentarios': 'Cuando el CIF-NIF no coincide con el que figura en la base de datos del Distribuidor',
        }
        reb2.feed(rechazo2_fields)

        # RegistrosDocumento
        registros_documento = e1.RegistrosDocumento()

        # RegistroDoc 1
        rd1 = e1.RegistroDoc()
        registro_doc_fields = {
            'tipo_doc_aportado': '08',
            'direccion_url': 'http://eneracme.com/docs/NIF11111111H.pdf',
        }
        rd1.feed(registro_doc_fields)

        # RegistroDoc 2
        rd2 = e1.RegistroDoc()
        registro_doc2_fields = {
            'tipo_doc_aportado': '07',
            'direccion_url': 'http://eneracme.com/docs/NIF11111111H.pdf',
        }
        rd2.feed(registro_doc2_fields)

        registros_documento_fields = {
            'registro_doc_list': [rd1, rd2],
        }
        registros_documento.feed(registros_documento_fields)

        rechazos_fields = {
            'fecha_rechazo': '2016-07-20',
            'rechazo_list': [reb1, reb2],
            'registros_documento': registros_documento,
        }
        rechazos.feed(rechazos_fields)

        mensaje_rechazo_fields = {
            'cabecera': cabecera,
            'rechazos': rechazos,
        }
        mensaje_rechazo.feed(mensaje_rechazo_fields)
        mensaje_rechazo.build_tree()
        xml = str(mensaje_rechazo)
        assertXmlEqual(xml, self.xml_e102_reject.read())

    def test_create_pas03(self):
        # MensajeIncidenciasATRDistribuidor
        mensaje = e1.MensajeIncidenciasATRDistribuidor()

        # Cabecera
        cabecera = get_header(process='E1', step='03')

        # IncidenciasATRDistribuidor
        incidencias_atr_distribuidor = e1.IncidenciasATRDistribuidor()

        # Incidencias 1
        i1 = e1.Incidencia()
        incidencia_fields = {
            'secuencial': '1',
            'codigo_motivo': '01',
            'comentarios': 'Com 1',
        }
        i1.feed(incidencia_fields)

        # Incidencias 2
        i2 = e1.Incidencia()
        incidencia_fields = {
            'secuencial': '2',
            'codigo_motivo': '08',
            'comentarios': 'Com 2',
        }
        i2.feed(incidencia_fields)

        incidencias_atr_distribuidor_fields = {
            'fecha_incidencia': '2016-07-21',
            'fecha_prevista_accion': '2016-07-22',
            'incidencia_list': [i1, i2],
        }
        incidencias_atr_distribuidor.feed(incidencias_atr_distribuidor_fields)

        mensaje_incidencias_atr_distribuidor_fields = {
            'cabecera': cabecera,
            'incidencias_atr_distribuidor': incidencias_atr_distribuidor,
        }
        mensaje.feed(mensaje_incidencias_atr_distribuidor_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_e103.read())

    def test_create_pas04(self):
        # MensajeRechazo
        mensaje_rechazo = e1.MensajeRechazo()

        # Cabecera
        cabecera = get_header(process='E1', step='04')

        # Rechazos
        rechazos = e1.Rechazos()

        # Rechazo 1
        reb1 = e1.Rechazo()
        rechazo1_fields = {
            'secuencial': '1',
            'codigo_motivo': '01',
            'comentarios': 'Motiu de rebuig 01: No existe Punto de Suministro asociado al CUPS',
        }
        reb1.feed(rechazo1_fields)

        # Rechazo 2
        reb2 = e1.Rechazo()
        rechazo2_fields = {
            'secuencial': '2',
            'codigo_motivo': '03',
            'comentarios': 'Cuando el CIF-NIF no coincide con el que figura en la base de datos del Distribuidor',
        }
        reb2.feed(rechazo2_fields)

        # RegistrosDocumento
        registros_documento = e1.RegistrosDocumento()

        # RegistroDoc 1
        rd1 = e1.RegistroDoc()
        registro_doc_fields = {
            'tipo_doc_aportado': '08',
            'direccion_url': 'http://eneracme.com/docs/NIF11111111H.pdf',
        }
        rd1.feed(registro_doc_fields)

        # RegistroDoc 2
        rd2 = e1.RegistroDoc()
        registro_doc2_fields = {
            'tipo_doc_aportado': '07',
            'direccion_url': 'http://eneracme.com/docs/NIF11111111H.pdf',
        }
        rd2.feed(registro_doc2_fields)

        registros_documento_fields = {
            'registro_doc_list': [rd1, rd2],
        }
        registros_documento.feed(registros_documento_fields)

        rechazos_fields = {
            'fecha_rechazo': '2016-07-20',
            'rechazo_list': [reb1, reb2],
            'registros_documento': registros_documento,
        }
        rechazos.feed(rechazos_fields)

        mensaje_rechazo_fields = {
            'cabecera': cabecera,
            'rechazos': rechazos,
        }
        mensaje_rechazo.feed(mensaje_rechazo_fields)
        mensaje_rechazo.build_tree()
        xml = str(mensaje_rechazo)
        assertXmlEqual(xml, self.xml_e104.read())

    def test_create_pas05(self):
        # MensajeActivacionDesistimiento
        mensaje = e1.MensajeActivacionDesistimiento()

        # Cabecera
        cabecera = get_header(process='E1', step='05')

        # DatosNotificacion
        datos_notificacion = e1.DatosNotificacion()
        datos_notificacion_fields = {
            'fecha_activacion': '2016-08-21',
            'resultado_activacion': '01',
            'ind_anulable': 'S',
        }
        datos_notificacion.feed(datos_notificacion_fields)

        # Contrato
        contrato = e1.Contrato()
        id_contrato = e1.IdContrato()
        id_contrato.feed({'cod_contrato': '00001'})
        contrato.feed({'id_contrato': id_contrato})

        # PuntosDeMedida
        puntos_de_medida = self.puntos_de_medida

        # ActivacionDesistimiento
        activacion_desistimiento = e1.ActivacionDesistimiento()
        activacion_desistimiento_fields = {
            'datos_notificacion': datos_notificacion,
            'contrato': contrato,
            'puntos_de_medida': puntos_de_medida,
        }
        activacion_desistimiento.feed(activacion_desistimiento_fields)

        mensaje_fields = {
            'cabecera': cabecera,
            'activacion_desistimiento': activacion_desistimiento,
        }
        mensaje.feed(mensaje_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_e105.read())

    def test_create_pas06(self):
        # MensajeNotificacionActivacionPorDesistimiento
        mensaje = e1.MensajeNotificacionActivacionPorDesistimiento()

        # Cabecera
        cabecera = get_header(process='E1', step='06')

        # DatosActivacion
        datos_activacion = e1.DatosActivacion()
        datos_activacion_fields = {
            'fecha': '2016-08-21',
            'en_servicio': 'S',
            'ind_anulable': 'S',
            'ind_esencial': '01',
            'fecha_ultimo_movimiento_ind_esencial': '2016-06-06',
        }
        datos_activacion.feed(datos_activacion_fields)

        # IdContrato
        id_contrato = e1.IdContrato()
        id_contrato_fields = {
            'cod_contrato': '00001',
        }
        id_contrato.feed(id_contrato_fields)

        # PotenciasContratadas
        potencias_contratadas = e1.PotenciasContratadas()
        potencias_contratadas.feed({'p1': 1000, 'p2': 2000})

        # CondicionesContractuales
        condiciones_contractuales = e1.CondicionesContractuales()
        condiciones_contractuales_fields = {
            'tarifa_atr': '018',
            'periodicidad_facturacion': '01',
            'tipode_telegestion': '01',
            'potencias_contratadas': potencias_contratadas,
            'modo_control_potencia': '1',
            'marca_medida_con_perdidas': 'S',
            'tension_del_suministro': '10',
            'vas_trafo': '50',
            'porcentaje_perdidas': '05',
        }
        condiciones_contractuales.feed(condiciones_contractuales_fields)
        autoconsumo = get_autoconsumo('distri')

        # UTM contracte
        utm_c = c1.UTM()
        utm_c_fields = {
            'x': '100',
            'y': '200',
            'huso': '40',
            'banda': 'E',
        }
        utm_c.feed(utm_c_fields)

        # Contrato
        contrato = e1.Contrato()
        contrato_fields = {
            'id_contrato': id_contrato,
            'ref_catastro': '1234567890qwertyuiop',
            'ref_catastro_finca': '1234567890qwer',
            'utm': utm_c,
            'autoconsumo': autoconsumo,
            'tipo_contrato_atr': '02',
            'cups_principal': 'ES1234000000000001JN0F',
            'condiciones_contractuales': condiciones_contractuales,
        }
        contrato.feed(contrato_fields)

        # PuntosDeMedida
        puntos_de_medida = self.puntos_de_medida

        # RegistroDoc
        doc1 = c1.RegistroDoc()
        registro_doc_fields1 = {
            'tipo_doc_aportado': '07',
            'direccion_url': 'https://www.google.com/',
        }
        doc1.feed(registro_doc_fields1)
        # RegistrosDocumento
        registros = c1.RegistrosDocumento()
        registros_documento_fields = {
            'registro_doc_list': doc1,
        }
        registros.feed(registros_documento_fields)

        # ActivacionDesistimiento
        notificacion_activacion_desistimiento = e1.NotificacionActivacionPorDesistimiento()
        notificacion_activacion_desistimiento_fields = {
            'datos_activacion': datos_activacion,
            'contrato': contrato,
            'puntos_de_medida': puntos_de_medida,
            'registros_documento': registros
        }
        notificacion_activacion_desistimiento.feed(notificacion_activacion_desistimiento_fields)

        mensaje_fields = {
            'cabecera': cabecera,
            'notificacion_activacion_desistimiento': notificacion_activacion_desistimiento,
        }
        mensaje.feed(mensaje_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_e106.read())

    def test_create_pas12(self):
        # MensajeRechazoDesistimiento
        mensaje = e1.MensajeRechazoDesistimiento()

        # Cabecera
        cabecera = get_header(process='E1', step='12')

        # RechazoDesistimiento
        rechazo_desistimiento = e1.RechazoDesistimiento()
        rechazo_desistimiento_fields = {
            'fecha_rechazo': '2020-05-01',
        }
        rechazo_desistimiento.feed(rechazo_desistimiento_fields)

        mensaje_fields = {
            'cabecera': cabecera,
            'rechazo_desistimiento': rechazo_desistimiento,
        }
        mensaje.feed(mensaje_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_e112.read())

    def test_create_pas13(self):
        # MensajeContestacionIncidencia
        mensaje = e1.MensajeContestacionIncidencia()

        # Cabecera
        cabecera = get_header(process='E1', step='13')

        # Telefono
        telefono = e1.Telefono()
        telefono_fields = {
            'prefijo_pais': '34',
            'numero': '683834841',
        }
        telefono.feed(telefono_fields)

        # Contacto
        contacto = e1.Contacto()
        contacto_fields = {
            'persona_de_contacto': 'Nombre Inventado',
            'telefonos': [telefono],
            'correo_electronico': 'mail_falso@dominio.com',
        }
        contacto.feed(contacto_fields)

        # ContestacionIncidencia
        contestacion_incidencia = e1.ContestacionIncidencia()
        contestacion_incidencia_fields = {
            'contestacion_incidencia': '02',
            'contacto': contacto
        }
        contestacion_incidencia.feed(contestacion_incidencia_fields)

        mensaje_fields = {
            'cabecera': cabecera,
            'contestacion_incidencia': contestacion_incidencia,
        }
        mensaje.feed(mensaje_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_e113.read())


class test_E2(unittest.TestCase):

    def setUp(self):
        self.xml_e201 = open(get_data("e201.xml"), "rb")
        self.xml_e202_accept = open(get_data("e202_accept.xml"), "rb")
        self.xml_e205 = open(get_data("e205.xml"), "rb")
        self.xml_e206 = open(get_data("e206.xml"), "rb")
        self.xml_e209_accept = open(get_data("e209_accept.xml"), "rb")
        self.xml_e212 = open(get_data("e212.xml"), "rb")
        self.xml_e213 = open(get_data("e213.xml"), "rb")
        self.xml_e214 = open(get_data("e214.xml"), "rb")

        # PuntosDeMedida
        self.puntos_de_medida = e1.PuntosDeMedida()

        # PuntoDeMedida
        punto_de_medida = e1.PuntoDeMedida()

        # Aparatos
        aparatos = e1.Aparatos()

        # Aparato
        aparato = e1.Aparato()

        # ModeloAparato
        modelo_aparato = e1.ModeloAparato()
        modelo_aparato_fields = {
            'tipo_aparato': 'CG',
            'marca_aparato': '132',
            'modelo_marca': '011',
        }
        modelo_aparato.feed(modelo_aparato_fields)

        # DatosAparato
        datos_aparato = e1.DatosAparato()
        datos_aparato_fields = {
            'periodo_fabricacion': '2005',
            'numero_serie': '0000539522',
            'funcion_aparato': 'M',
            'num_integradores': '18',
            'constante_energia': '1.000',
            'constante_maximetro': '1.000',
            'ruedas_enteras': '08',
            'ruedas_decimales': '02',
        }
        datos_aparato.feed(datos_aparato_fields)

        # Medidas
        medidas = e1.Medidas()

        # Medida 1
        medida1 = e1.Medida()
        medida_fields = {
            'tipo_dhedm': '6',
            'periodo': '65',
            'magnitud_medida': 'PM',
            'procedencia': '30',
            'ultima_lectura_firme': '0.00',
            'fecha_lectura_firme': '2003-01-02',
            'anomalia': '01',
            'comentarios': 'Comentario sobre anomalia',
        }
        medida1.feed(medida_fields)

        # Medida 2
        medida2 = e1.Medida()
        medida_fields = {
            'tipo_dhedm': '6',
            'periodo': '66',
            'magnitud_medida': 'PM',
            'procedencia': '30',
            'ultima_lectura_firme': '6.00',
            'fecha_lectura_firme': '2003-01-03',
        }
        medida2.feed(medida_fields)

        medidas_fields = {
            'medida_list': [medida1, medida2],
        }
        medidas.feed(medidas_fields)

        aparato_fields = {
            'modelo_aparato': modelo_aparato,
            'tipo_movimiento': 'CX',
            'tipo_equipo_medida': 'L03',
            'tipo_propiedad_aparato': '1',
            'propietario': 'Desc. Propietario',
            'tipo_dhedm': '6',
            'modo_medida_potencia': '9',
            'lectura_directa': 'N',
            'cod_precinto': '02',
            'datos_aparato': datos_aparato,
            'medidas': medidas
        }

        aparato.feed(aparato_fields)
        aparatos_fields = {
            'aparato_list': [aparato],
        }
        aparatos.feed(aparatos_fields)

        punto_de_medida_fields = {
            'cod_pm': 'ES1234000000000001JN0F',
            'tipo_movimiento': 'A',
            'tipo_pm': '03',
            'cod_pm_principal': 'ES1234000000000002JN0F',
            'modo_lectura': '1',
            'funcion': 'P',
            'direccion_enlace': '39522',
            'direccion_punto_medida': '000000001',
            'num_linea': '12',
            'telefono_telemedida': '987654321',
            'estado_telefono': '1',
            'clave_acceso': '0000000007',
            'tension_pm': '0',
            'fecha_vigor': '2003-01-01',
            'fecha_alta': '2003-01-01',
            'fecha_baja': '2003-02-01',
            'aparatos': aparatos,
            'comentarios': 'Comentarios Varios',
        }
        punto_de_medida.feed(punto_de_medida_fields)

        puntos_de_medida_fields = {
            'punto_de_medida_list': [punto_de_medida],
        }
        self.puntos_de_medida.feed(puntos_de_medida_fields)

    def tearDown(self):
        self.xml_e201.close()
        self.xml_e205.close()
        self.xml_e206.close()
        self.xml_e209_accept.close()
        self.xml_e212.close()
        self.xml_e213.close()
        self.xml_e214.close()

    def test_create_pas01(self):
        # MensajeSolicitudReposicion
        mensaje = e2.MensajeSolicitudReposicion()

        # Cabecera
        cabecera = get_header(process='E2', step='01')

        # IdCliente
        id_cliente = e2.IdCliente()
        id_cliente_fields = {
            'tipo_identificador': 'NI',
            'identificador': '11111111H',
            'tipo_persona': 'F',
        }
        id_cliente.feed(id_cliente_fields)

        # RegistrosDocumento
        registros_documento = r1.RegistrosDocumento()
        # RegistroDoc
        rd1 = w1.RegistroDoc()
        registro_doc_fields = {
            'tipo_doc_aportado': '08',
            'direccion_url': 'http://eneracme.com/docs/NIF11111111H.pdf',
        }
        rd1.feed(registro_doc_fields)
        rd2 = w1.RegistroDoc()
        registro_doc_fields = {
            'tipo_doc_aportado': '07',
            'direccion_url': 'http://eneracme.com/docs/NIF11111111H.pdf',
        }
        rd2.feed(registro_doc_fields)
        registros_documento_fields = {
            'registro_doc_list': [rd1, rd2],
        }
        registros_documento.feed(registros_documento_fields)

        # SolicitudReposicion
        solicitud_reposicion = e2.SolicitudReposicion()
        solicitud_reposicion_fields = {
            'codigo_de_solicitud_ref': '201605219400',
            'tipo_de_reposicion': '01',
            'ind_esencial': '01',
            'fecha_ultimo_movimiento_ind_esencial': '2016-06-06',
            'id_cliente': id_cliente,
            'registros_documento': registros_documento,
        }
        solicitud_reposicion.feed(solicitud_reposicion_fields)

        mensaje_fields = {
            'cabecera': cabecera,
            'solicitud_reposicion': solicitud_reposicion,
        }
        mensaje.feed(mensaje_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_e201.read())

    def test_create_pas02_accept(self):
        # MensajeAceptacionReposicion
        mensaje = e2.MensajeAceptacionReposicion()

        # Cabecera
        cabecera = get_header(process='E2', step='02')

        # AceptacionReposicion
        aceptacion_reposicion = e2.AceptacionReposicion()
        aceptacion_reposicion_fields = {
            'fecha_aceptacion': '2020-05-01',
            'actuacion_campo': 'S',
            'fecha_activacion_prevista': '2020-05-06',
        }
        aceptacion_reposicion.feed(aceptacion_reposicion_fields)

        mensaje_fields = {
            'cabecera': cabecera,
            'aceptacion_reposicion': aceptacion_reposicion,
        }
        mensaje.feed(mensaje_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_e202_accept.read())

    def test_create_pas05(self):
        # MensajeNotificacionActivacionReposicion
        mensaje = e2.MensajeActivacionReposicion()

        # Cabecera
        cabecera = get_header(process='E2', step='05')

        # DatosActivacion
        datos_notificacion = e2.DatosNotificacion()
        datos_notificacion_fields = {
            'fecha_activacion': '2016-08-21',
            'resultado_activacion': '01',
            'codigo_sol_corte': '33222111',
            'ind_esencial': '01',
            'fecha_ultimo_movimiento_ind_esencial': '2016-06-06',

        }
        datos_notificacion.feed(datos_notificacion_fields)

        # IdContrato
        id_contrato = e2.IdContrato()
        id_contrato_fields = {
            'cod_contrato': '00001',
        }
        id_contrato.feed(id_contrato_fields)

        # PotenciasContratadas
        potencias_contratadas = e2.PotenciasContratadas()
        potencias_contratadas.feed({'p1': 1000, 'p2': 2000})

        # CondicionesContractuales
        condiciones_contractuales = e2.CondicionesContractuales()
        condiciones_contractuales_fields = {
            'tarifa_atr': '018',
            'periodicidad_facturacion': '01',
            'tipode_telegestion': '01',
            'potencias_contratadas': potencias_contratadas,
            'modo_control_potencia': '1',
            'marca_medida_con_perdidas': 'S',
            'tension_del_suministro': '10',
            'vas_trafo': '50',
            'porcentaje_perdidas': '05',
        }
        condiciones_contractuales.feed(condiciones_contractuales_fields)
        autoconsumo = get_autoconsumo('distri')

        # UTM contracte
        utm_c = c1.UTM()
        utm_c_fields = {
            'x': '100',
            'y': '200',
            'huso': '40',
            'banda': 'E',
        }
        utm_c.feed(utm_c_fields)

        # Contrato
        contrato = e2.Contrato()
        contrato_fields = {
            'id_contrato': id_contrato,
            'ref_catastro': '1234567890qwertyuiop',
            'ref_catastro_finca': '1234567890qwer',
            'utm': utm_c,
            'autoconsumo': autoconsumo,
            'tipo_contrato_atr': '01',
            'cups_principal': 'ES1234000000000001JN0F',
            'condiciones_contractuales': condiciones_contractuales,
        }
        contrato.feed(contrato_fields)

        # PuntosDeMedida
        puntos_de_medida = self.puntos_de_medida
        self.puntos_de_medida.punto_de_medida_list[0].feed({"comentarios": "Comentario sobre Punto Medida"})

        # RegistroDoc
        doc1 = c1.RegistroDoc()
        registro_doc_fields1 = {
            'tipo_doc_aportado': '07',
            'direccion_url': 'https://www.google.com/',
        }
        doc1.feed(registro_doc_fields1)
        # RegistrosDocumento
        registros = c1.RegistrosDocumento()
        registros_documento_fields = {
            'registro_doc_list': doc1,
        }
        registros.feed(registros_documento_fields)

        # IdCliente
        id_cliente = e2.IdCliente()
        id_cliente_fields = {
            'tipo_identificador': 'NI',
            'identificador': 'B36385870',
            'tipo_persona': 'J',
        }
        id_cliente.feed(id_cliente_fields)

        # ActivacionReposicion
        activacion_reposicion = e2.ActivacionReposicion()
        activacion_reposicion_fields = {
            'datos_notificacion': datos_notificacion,
            'contrato': contrato,
            'puntos_de_medida': puntos_de_medida,
            'id_cliente': id_cliente,
            'registros_documento': registros,
            'comentarios': 'Comentarios Varios'
        }
        activacion_reposicion.feed(activacion_reposicion_fields)

        mensaje_fields = {
            'cabecera': cabecera,
            'activacion_reposicion': activacion_reposicion,
        }
        mensaje.feed(mensaje_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_e205.read())

    def test_create_pas06(self):
        # MensajeActivacionReposicion
        mensaje = e2.MensajeNotificacionActivacionPorReposicion()

        # Cabecera
        cabecera = get_header(process='E2', step='06')

        # DatosNotificacion
        datos_activacion = e2.DatosActivacion()
        datos_activacion_fields = {
            'fecha': '2016-08-21',
            'resultado_activacion': '01',
            'en_servicio': 'S',
        }
        datos_activacion.feed(datos_activacion_fields)

        # Contrato
        contrato = e2.Contrato()
        id_contrato = e2.IdContrato()
        id_contrato.feed({'cod_contrato': '00001'})
        contrato.feed({'id_contrato': id_contrato})

        # PuntosDeMedida
        puntos_de_medida = self.puntos_de_medida
        self.puntos_de_medida.punto_de_medida_list[0].feed({"comentarios": "Comentarios Varios"})

        # ActivacionReposicion
        notificacion_activacion_reposicion = e2.NotificacionActivacionPorReposicion()
        notificacion_activacion_reposicion_fields = {
            'datos_activacion': datos_activacion,
            'contrato': contrato,
            'puntos_de_medida': puntos_de_medida,
        }
        notificacion_activacion_reposicion.feed(notificacion_activacion_reposicion_fields)

        mensaje_fields = {
            'cabecera': cabecera,
            'notificacion_activacion_reposicion': notificacion_activacion_reposicion,
        }
        mensaje.feed(mensaje_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_e206.read())

    def test_create_pas09_accept(self):
        # MensajeActivacionReposicion
        mensaje = e2.MensajeAceptacionAnulacion()

        # Cabecera
        cabecera = get_header(process='E2', step='09')

        # DatosNotificacion
        datos_activacion = e2.DatosActivacion()
        datos_activacion_fields = {
            'fecha': '2016-08-21',
            'resultado_activacion': '01',
            'en_servicio': 'S',
        }
        datos_activacion.feed(datos_activacion_fields)

        # Contrato
        contrato = e2.Contrato()
        id_contrato = e2.IdContrato()
        id_contrato.feed({'cod_contrato': '00001'})
        contrato.feed({'id_contrato': id_contrato})

        # PuntosDeMedida
        puntos_de_medida = self.puntos_de_medida
        self.puntos_de_medida.punto_de_medida_list[0].feed({"comentarios": "Comentarios Varios"})

        # ActivacionReposicion
        aceptacion_anulacion = e2.AceptacionAnulacion()
        aceptacion_anulacion_fields = {
            'fecha_aceptacion': "2020-05-01",
        }
        aceptacion_anulacion.feed(aceptacion_anulacion_fields)

        mensaje_fields = {
            'cabecera': cabecera,
            'aceptacion_anulacion': aceptacion_anulacion,
        }
        mensaje.feed(mensaje_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_e209_accept.read())

    def test_create_pas12(self):
        # MensajeRechazoReposicion
        mensaje = e2.MensajeRechazoReposicion()

        # Cabecera
        cabecera = get_header(process='E2', step='12')

        # RechazoReposicion
        rechazo_reposicion = e2.RechazoReposicion()
        rechazo_reposicion_fields = {
            'fecha_rechazo': '2020-05-01',
        }
        rechazo_reposicion.feed(rechazo_reposicion_fields)

        mensaje_fields = {
            'cabecera': cabecera,
            'rechazo_reposicion': rechazo_reposicion,
        }
        mensaje.feed(mensaje_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_e212.read())

    def test_create_pas13(self):
        # MensajeContestacionIncidencia
        mensaje = e1.MensajeContestacionIncidencia()

        # Cabecera
        cabecera = get_header(process='E2', step='13')

        # Telefono
        telefono = e2.Telefono()
        telefono_fields = {
            'prefijo_pais': '34',
            'numero': '683834841',
        }
        telefono.feed(telefono_fields)

        # Contacto
        contacto = e2.Contacto()
        contacto_fields = {
            'persona_de_contacto': 'Nombre Inventado',
            'telefonos': [telefono],
            'correo_electronico': 'mail_falso@dominio.com',
        }
        contacto.feed(contacto_fields)

        # ContestacionIncidencia
        contestacion_incidencia = e2.ContestacionIncidencia()
        contestacion_incidencia_fields = {
            'contestacion_incidencia': '02',
            'contacto': contacto
        }
        contestacion_incidencia.feed(contestacion_incidencia_fields)

        mensaje_fields = {
            'cabecera': cabecera,
            'contestacion_incidencia': contestacion_incidencia,
        }
        mensaje.feed(mensaje_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_e213.read())

    def test_create_pas14(self):
        # MensajeContestacionIncidencia
        mensaje = e2.MensajeConsultaSolicitudReposicion()

        # Cabecera
        cabecera = get_header(process='E2', step='14')

        # Telefono
        telefono = e2.Telefono()
        telefono_fields = {
            'prefijo_pais': '34',
            'numero': '683834841',
        }
        telefono.feed(telefono_fields)

        # Contacto
        contacto = e2.Contacto()
        contacto_fields = {
            'persona_de_contacto': 'Nombre Inventado',
            'telefonos': [telefono],
            'correo_electronico': 'mail_falso@dominio.com',
        }
        contacto.feed(contacto_fields)
        contacto2 = e2.Contacto()
        contacto2_fields = {
            'persona_de_contacto': 'Nombre Inventado',
            'telefonos': [telefono],
            'correo_electronico': 'mail_falso@dominio.com',
        }
        contacto2.feed(contacto2_fields)

        # ContestacionIncidencia
        contestacion_incidencia = e2.ContestacionIncidencia()
        contestacion_incidencia_fields = {
            'contestacion_incidencia': '02',
            'contacto': contacto
        }
        contestacion_incidencia.feed(contestacion_incidencia_fields)

        # SolicitudReposicion
        solicitud_reposicion = e2.SolicitudReposicionConsulta()
        solicitud_reposicion_fields = {
            'codigo_de_solicitud_ref': '201605219400',
            'tipo_de_reposicion': '01',
            'fecha_prevista_accion': '2016-05-05',
            'actuacion_campo': 'N',
        }
        solicitud_reposicion.feed(solicitud_reposicion_fields)

        # DireccionPS
        direccion_ps = t1.DireccionPS()
        direccion_ps_fields = {
                'pais': u'España',
                'provincia': '17',
                'municipio': '17079',
                'poblacion': '17079000501',
                'tipo_via': 'PZ',
                'cod_postal': '17001',
                'calle': 'MELA MUTERMILCH',
                'numero_finca': '2',
                'duplicador_finca': 'n/a',
                'escalera': '001',
                'piso': '001',
                'puerta': '001',
                'tipo_aclarador_finca': 'BI',
                'aclarador_finca': 'Bloque de Pisos',
        }
        direccion_ps.feed(direccion_ps_fields)

        # RegistrosDocumento
        registros_documento = t1.RegistrosDocumento()
        # RegistroDoc
        rd1 = t1.RegistroDoc()
        registro_doc_fields = {
            'tipo_doc_aportado': '08',
            'direccion_url': 'http://eneracme.com/docs/NIF11111111H.pdf',
        }
        rd1.feed(registro_doc_fields)
        rd2 = t1.RegistroDoc()
        registro_doc_fields = {
            'tipo_doc_aportado': '07',
            'direccion_url': 'http://eneracme.com/docs/NIF11111111H.pdf',
        }
        rd2.feed(registro_doc_fields)
        registros_documento_fields = {
            'registro_doc_list': [rd1, rd2],
        }
        registros_documento.feed(registros_documento_fields)

        mensaje_fields = {
            'cabecera': cabecera,
            'solicitud_reposicion': solicitud_reposicion,
            'direccion_ps': direccion_ps,
            'registros_documentos': registros_documento,
        }
        mensaje.feed(mensaje_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_e214.read())


class test_T1(unittest.TestCase):

    def setUp(self):
        self.xml_t101 = open(get_data("t101.xml"), "rb")
        self.xml_t102_accept = open(get_data("t102_accept.xml"), "rb")
        self.xml_t102_reject = open(get_data("t102_reject.xml"), "rb")
        self.xml_t105 = open(get_data("t105.xml"), "rb")
        self.xml_t106 = open(get_data("t106.xml"), "rb")
        self.xml_t110 = open(get_data("t110.xml"), "rb")

        # PuntosDeMedida
        self.puntos_de_medida = t1.PuntosDeMedida()

        # PuntoDeMedida
        punto_de_medida = t1.PuntoDeMedida()

        # Aparatos
        aparatos = t1.Aparatos()

        # Aparato
        aparato = t1.Aparato()

        # ModeloAparato
        modelo_aparato = t1.ModeloAparato()
        modelo_aparato_fields = {
            'tipo_aparato': 'CG',
            'marca_aparato': '132',
            'modelo_marca': '011',
        }
        modelo_aparato.feed(modelo_aparato_fields)

        # DatosAparato
        datos_aparato = t1.DatosAparato()
        datos_aparato_fields = {
            'periodo_fabricacion': '2005',
            'numero_serie': '0000539522',
            'funcion_aparato': 'M',
            'num_integradores': '18',
            'constante_energia': '1.000',
            'constante_maximetro': '1.000',
            'ruedas_enteras': '08',
            'ruedas_decimales': '02',
        }
        datos_aparato.feed(datos_aparato_fields)

        # Medidas
        medidas = t1.Medidas()

        # Medida 1
        medida1 = t1.Medida()
        medida_fields = {
            'tipo_dhedm': '6',
            'periodo': '65',
            'magnitud_medida': 'PM',
            'procedencia': '30',
            'ultima_lectura_firme': '0.00',
            'fecha_lectura_firme': '2003-01-02',
            'anomalia': '01',
            'comentarios': 'Comentario sobre anomalia',
        }
        medida1.feed(medida_fields)

        # Medida 2
        medida2 = t1.Medida()
        medida_fields = {
            'tipo_dhedm': '6',
            'periodo': '66',
            'magnitud_medida': 'PM',
            'procedencia': '30',
            'ultima_lectura_firme': '6.00',
            'fecha_lectura_firme': '2003-01-03',
        }
        medida2.feed(medida_fields)

        medidas_fields = {
            'medida_list': [medida1, medida2],
        }
        medidas.feed(medidas_fields)

        aparato_fields = {
            'modelo_aparato': modelo_aparato,
            'tipo_movimiento': 'CX',
            'tipo_equipo_medida': 'L03',
            'tipo_propiedad_aparato': '1',
            'propietario': 'Desc. Propietario',
            'tipo_dhedm': '6',
            'modo_medida_potencia': '9',
            'lectura_directa': 'N',
            'cod_precinto': '02',
            'datos_aparato': datos_aparato,
            'medidas': medidas
        }

        aparato.feed(aparato_fields)
        aparatos_fields = {
            'aparato_list': [aparato],
        }
        aparatos.feed(aparatos_fields)

        punto_de_medida_fields = {
            'cod_pm': 'ES1234000000000001JN0F',
            'tipo_movimiento': 'A',
            'tipo_pm': '03',
            'cod_pm_principal': 'ES1234000000000002JN0F',
            'modo_lectura': '1',
            'funcion': 'P',
            'direccion_enlace': '39522',
            'direccion_punto_medida': '000000001',
            'num_linea': '12',
            'telefono_telemedida': '987654321',
            'estado_telefono': '1',
            'clave_acceso': '0000000007',
            'tension_pm': '0',
            'fecha_vigor': '2003-01-01',
            'fecha_alta': '2003-01-01',
            'fecha_baja': '2003-02-01',
            'aparatos': aparatos,
            'comentarios': 'Comentarios Varios',
        }
        punto_de_medida.feed(punto_de_medida_fields)

        puntos_de_medida_fields = {
            'punto_de_medida_list': [punto_de_medida],
        }
        self.puntos_de_medida.feed(puntos_de_medida_fields)

    def tearDown(self):
        self.xml_t101.close()
        self.xml_t102_accept.close()
        self.xml_t102_reject.close()
        self.xml_t105.close()
        self.xml_t106.close()
        self.xml_t110.close()

    def test_create_pas01(self):
        # MensajeSolicitudTraspasoCOR
        mensaje = t1.MensajeSolicitudTraspasoCOR()

        # Cabecera
        cabecera = get_header(process='T1', step='01')

        # DatosSolicitud
        datos_solicitud = t1.DatosSolicitud()
        datos_solicitud_fields = {
            'motivo_traspaso': '03',
            'fecha_prevista_accion': '2020-05-01',
            'cnae': '9820',
            'ind_esencial': '01',
            'fecha_ultimo_movimiento_ind_esencial': '2016-06-06',
            'susp_baja_impago_en_curso': 'S',
        }
        datos_solicitud.feed(datos_solicitud_fields)
        autoconsumo = get_autoconsumo()

        # Contrato
        contrato = t1.ContratoT101()

        # CondicionesContractuales
        condiciones_contractuales = t1.CondicionesContractuales()

        # PotenciasContratadas
        potencias_contratadas = t1.PotenciasContratadas()
        potencias_contratadas.feed({'p1': 1000, 'p2': 2000})

        condiciones_contractuales_fields = {
            'tarifa_atr': '018',
            'potencias_contratadas': potencias_contratadas,
            'modo_control_potencia': '1',
        }
        condiciones_contractuales.feed(condiciones_contractuales_fields)

        # Contacto
        contacto = get_contacto()

        contrato_fields = {
            'fecha_finalizacion': '2018-01-01',
            'ref_catastro': '1234567890qwertyuiop',
            'ref_catastro_finca': '1234567890qwer',
            'autoconsumo': autoconsumo,
            'tipo_contrato_atr': '02',
            'cups_principal': 'ES1234000000000001JN0F',
            'condiciones_contractuales': condiciones_contractuales,
            'periodicidad_facturacion': '01',
            'consumo_anual_estimado': '5000',
            'contacto': contacto,
        }
        contrato.feed(contrato_fields)

        # Cliente
        cliente = get_cliente(dir=True, tipo_dir='F')

        # DireccionPS
        direccion_ps = t1.DireccionPS()
        direccion_ps_fields = {
                'pais': u'España',
                'provincia': '17',
                'municipio': '17079',
                'cod_postal': '17003',
                'calle': 'Nom carrer',
                'numero_finca': '3',
                'escalera': '1',
                'piso': 1,
                'puerta': 1,
        }
        direccion_ps.feed(direccion_ps_fields)

        # RegistrosDocumento
        registros_documento = t1.RegistrosDocumento()
        # RegistroDoc
        rd1 = t1.RegistroDoc()
        registro_doc_fields = {
            'tipo_doc_aportado': '08',
            'direccion_url': 'http://eneracme.com/docs/NIF11111111H.pdf',
        }
        rd1.feed(registro_doc_fields)
        rd2 = t1.RegistroDoc()
        registro_doc_fields = {
            'tipo_doc_aportado': '07',
            'direccion_url': 'http://eneracme.com/docs/NIF11111111H.pdf',
        }
        rd2.feed(registro_doc_fields)
        registros_documento_fields = {
            'registro_doc_list': [rd1, rd2],
        }
        registros_documento.feed(registros_documento_fields)

        # SolicitudTraspasoCOR
        solicitud_traspaso_cor = t1.SolicitudTraspasoCOR()
        solicitud_traspaso_cor_fields = {
            'datos_solicitud': datos_solicitud,
            'contrato': contrato,
            'cliente': cliente,
            'direccion_ps': direccion_ps,
            'registros_documento': registros_documento,
        }
        solicitud_traspaso_cor.feed(solicitud_traspaso_cor_fields)

        mensaje_fields = {
            'cabecera': cabecera,
            'solicitud_traspaso_cor': solicitud_traspaso_cor,
        }
        mensaje.feed(mensaje_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_t101.read())

    def test_create_pas02_accept(self):
        # MensajeAceptacionDesistimiento
        mensaje = t1.MensajeAceptacionTraspasoCOR()

        # Cabecera
        cabecera = get_header(process='T1', step='02')

        # DatosAceptacion
        datos_aceptacion = t1.DatosAceptacion()
        datos_aceptacion_fields = {
            'fecha_aceptacion': '2016-06-06',
        }
        datos_aceptacion.feed(datos_aceptacion_fields)

        # AceptacionTraspasoCOR
        aceptacion_traspaso_cor = t1.AceptacionTraspasoCOR()
        aceptacion_traspaso_cor_fields = {
            'datos_aceptacion': datos_aceptacion,
        }
        aceptacion_traspaso_cor.feed(aceptacion_traspaso_cor_fields)

        mensaje_fields = {
            'cabecera': cabecera,
            'aceptacion_traspaso_cor': aceptacion_traspaso_cor,
        }
        mensaje.feed(mensaje_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_t102_accept.read())

    def test_create_pas02_reject(self):
        # MensajeRechazo
        mensaje_rechazo = t1.MensajeRechazoTraspasoCOR()

        # Cabecera
        cabecera = get_header(process='T1', step='02')

        # Rechazos
        rechazos = t1.Rechazos()

        # Rechazo 1
        reb1 = t1.Rechazo()
        rechazo1_fields = {
            'secuencial': '1',
            'codigo_motivo': '08',
            'comentarios': 'Fecha de finalización del Contrato sin informar o no válida',
        }
        reb1.feed(rechazo1_fields)

        # Rechazo 2
        reb2 = t1.Rechazo()
        rechazo2_fields = {
            'secuencial': '2',
            'codigo_motivo': 'E4',
            'comentarios': 'Impago Previo',
        }
        reb2.feed(rechazo2_fields)

        # RegistrosDocumento
        registros_documento = t1.RegistrosDocumento()

        # RegistroDoc 1
        rd1 = t1.RegistroDoc()
        registro_doc_fields = {
            'tipo_doc_aportado': '08',
            'direccion_url': 'http://eneracme.com/docs/NIF11111111H.pdf',
        }
        rd1.feed(registro_doc_fields)

        # RegistroDoc 2
        rd2 = t1.RegistroDoc()
        registro_doc2_fields = {
            'tipo_doc_aportado': '07',
            'direccion_url': 'http://eneracme.com/docs/NIF11111111H.pdf',
        }
        rd2.feed(registro_doc2_fields)

        registros_documento_fields = {
            'registro_doc_list': [rd1, rd2],
        }
        registros_documento.feed(registros_documento_fields)

        rechazos_fields = {
            'fecha_rechazo': '2016-07-20',
            'rechazo_list': [reb1, reb2],
            'registros_documento': registros_documento,
        }
        rechazos.feed(rechazos_fields)

        mensaje_rechazo_fields = {
            'cabecera': cabecera,
            'rechazos': rechazos,
        }
        mensaje_rechazo.feed(mensaje_rechazo_fields)
        mensaje_rechazo.build_tree()
        xml = str(mensaje_rechazo)
        assertXmlEqual(xml, self.xml_t102_reject.read())

    def test_create_pas05(self):
        # MensajeActivacionTraspasoCOR
        mensaje = t1.MensajeActivacionTraspasoCOR()

        # Cabecera
        cabecera = get_header(process='T1', step='05')

        # DatosActivacion
        datos_activacion = t1.DatosActivacion()
        datos_activacion_fields = {
            'fecha_activacion': '2016-08-21',
            'en_servicio': 'S',
            'ind_esencial': '01',
            'fecha_ultimo_movimiento_ind_esencial': '2016-06-06',
        }
        datos_activacion.feed(datos_activacion_fields)

        # IdContrato
        id_contrato = t1.IdContrato()
        id_contrato_fields = {
            'cod_contrato': '00001',
        }
        id_contrato.feed(id_contrato_fields)

        # PotenciasContratadas
        potencias_contratadas = t1.PotenciasContratadas()
        potencias_contratadas.feed({'p1': 1000, 'p2': 2000})

        # CondicionesContractuales
        condiciones_contractuales = t1.CondicionesContractuales()
        condiciones_contractuales_fields = {
            'tarifa_atr': '018',
            'periodicidad_facturacion': '01',
            'tipode_telegestion': '01',
            'potencias_contratadas': potencias_contratadas,
            'modo_control_potencia': '1',
            'marca_medida_con_perdidas': 'S',
            'tension_del_suministro': '10',
            'vas_trafo': '50',
            'porcentaje_perdidas': '05',
        }
        condiciones_contractuales.feed(condiciones_contractuales_fields)
        autoconsumo = get_autoconsumo()

        # UTM contracte
        utm_c = c1.UTM()
        utm_c_fields = {
            'x': '100',
            'y': '200',
            'huso': '40',
            'banda': 'E',
        }
        utm_c.feed(utm_c_fields)

        # Contrato
        contrato = t1.Contrato()
        contrato_fields = {
            'id_contrato': id_contrato,
            'ref_catastro': '1234567890qwertyuiop',
            'ref_catastro_finca': '1234567890qwer',
            'utm': utm_c,
            'autoconsumo': autoconsumo,
            'tipo_contrato_atr': '02',
            'cups_principal': 'ES1234000000000001JN0F',
            'condiciones_contractuales': condiciones_contractuales,
        }
        contrato.feed(contrato_fields)

        # PuntosDeMedida
        puntos_de_medida = self.puntos_de_medida

        # ActivacionDesistimiento
        activacion_traspaso_cor = t1.ActivacionTraspasoCOR()
        activacion_traspaso_cor_fields = {
            'datos_activacion': datos_activacion,
            'contrato': contrato,
            'puntos_de_medida': puntos_de_medida,
        }
        activacion_traspaso_cor.feed(activacion_traspaso_cor_fields)

        mensaje_fields = {
            'cabecera': cabecera,
            'activacion_traspaso_cor': activacion_traspaso_cor,
        }
        mensaje.feed(mensaje_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_t105.read())

    def test_create_pas06(self):
        # MensajeActivacionTraspasoCORSaliente
        mensaje = t1.MensajeActivacionTraspasoCORSaliente()

        # Cabecera
        cabecera = get_header(process='T1', step='06')

        # DatosNotificacion
        datos_notificacion = t1.DatosNotificacion()
        datos_notificacion_fields = {
            'fecha_activacion': '2016-08-21'
        }
        datos_notificacion.feed(datos_notificacion_fields)

        # Contrato
        contrato = t1.Contrato()
        id_contrato = t1.IdContrato()
        id_contrato.feed({'cod_contrato': '00001'})
        contrato.feed({'id_contrato': id_contrato})

        # PuntosDeMedida
        puntos_de_medida = self.puntos_de_medida

        # NotificacionComercializadorSaliente
        notificacion_comercializador_saliente = t1.NotificacionComercializadorSalienteT1()
        notificacion_comercializador_saliente_fields = {
            'datos_notificacion': datos_notificacion,
            'contrato': contrato,
            'puntos_de_medida': puntos_de_medida,
        }
        notificacion_comercializador_saliente.feed(notificacion_comercializador_saliente_fields)

        mensaje_fields = {
            'cabecera': cabecera,
            'notificacion_comercializador_saliente_t1': notificacion_comercializador_saliente,
        }
        mensaje.feed(mensaje_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_t106.read())

    def test_create_pas10(self):
        # MensajeAceptacionAnulacion
        mensaje = t1.MensajeAceptacionAnulacion()

        # Cabecera
        cabecera = get_header(process='T1', step='10')

        # AceptacionAnulacion
        aceptacion_anulacion = t1.AceptacionAnulacion()
        aceptacion_anulacion_fields = {
            'fecha_aceptacion': '2016-06-06',
        }
        aceptacion_anulacion.feed(aceptacion_anulacion_fields)

        mensaje_fields = {
            'cabecera': cabecera,
            'aceptacion_anulacion': aceptacion_anulacion,
        }
        mensaje.feed(mensaje_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_t110.read())


class test_R1(unittest.TestCase):

    def setUp(self):
        self.xml_r101 = open(get_data("r101.xml"), "rb")
        self.xml_r102_accept = open(get_data("r102_accept.xml"), "rb")
        self.xml_r103 = open(get_data("r103.xml"), "rb")
        self.xml_r103_intervenciones = open(get_data("r103_intervenciones.xml"), "rb")
        self.xml_r104 = open(get_data("r104.xml"), "rb")
        self.xml_r105 = open(get_data("r105.xml"), "rb")
        self.xml_r108 = open(get_data("r108.xml"), "rb")
        self.xml_r109 = open(get_data("r109.xml"), "rb")
        self.xml_r109_rej = open(get_data("r109_rej.xml"), "rb")

    def tearDown(self):
        self.xml_r101.close()
        self.xml_r102_accept.close()
        self.xml_r103.close()
        self.xml_r103_intervenciones.close()
        self.xml_r104.close()
        self.xml_r105.close()
        self.xml_r108.close()
        self.xml_r109.close()
        self.xml_r109_rej.close()

    def test_create_pas01(self):
        # MensajeReclamacionPeticion
        mensaje_reclamacion_peticion = r1.MensajeReclamacionPeticion()

        # CabeceraReclamacion
        cabecera_reclamacion = r1.CabeceraReclamacion()
        cabecera_reclamacion_fields = {
            'codigo_ree_empresa_emisora': '0321',
            'codigo_ree_empresa_destino': '0123',
            'codigo_del_proceso': 'R1',
            'codigo_del_paso': '01',
            'codigo_de_solicitud': '201650008314',
            'secuencial_de_solicitud': '01',
            'fecha': '2016-01-22T10:09:41',
            'cups': 'ES1234000000000001JN0F',
        }
        cabecera_reclamacion.feed(cabecera_reclamacion_fields)

        # SolicitudReclamacion
        solicitud_reclamacion = r1.SolicitudReclamacion()

        # DatosSolicitud
        datos_solicitud = r1.DatosSolicitud()
        datos_solicitud_fields = {
            'tipo': '02',
            'subtipo': '003',
            'referencia_origen': '01',
            'fecha_limite': '2016-02-22',
            'prioritario': 'S',
        }
        datos_solicitud.feed(datos_solicitud_fields)

        # VariablesDetalleReclamacion
        variables_detalle_reclamacion = r1.VariablesDetalleReclamacion()

        # VariableDetalleReclamacion
        vdr1 = r1.VariableDetalleReclamacion()

        # LecturasAportadas
        lecturas_aportadas = r1.LecturasAportadas()

        # LecturaAportada
        la1 = r1.LecturaAportada()
        lectura_aportada_fields = {
            'integrador': 'AE',
            'codigo_periodo_dh': '21',
            'lectura_propuesta': '0000001162.00',
        }
        la1.feed(lectura_aportada_fields)

        la2 = r1.LecturaAportada()
        lectura_aportada_fields = {
            'integrador': 'AE',
            'codigo_periodo_dh': '22',
            'lectura_propuesta': '0000003106.00',
        }
        la2.feed(lectura_aportada_fields)

        lecturas_aportadas_fields = {
            'lectura_aportada_list': [la1, la2],
        }
        lecturas_aportadas.feed(lecturas_aportadas_fields)

        # Contacto
        contacto = r1.Contacto()

        # Telefono
        telefono1 = r1.Telefono()
        telefono_fields = {
            'prefijo_pais': '34',
            'numero': '666777888',
        }
        telefono1.feed(telefono_fields)
        telefono2 = r1.Telefono()
        telefono_fields = {
            'prefijo_pais': '34',
            'numero': '55512345',
        }
        telefono2.feed(telefono_fields)
        telefonos = [telefono1, telefono2]

        contacto_fields = {
            'persona_de_contacto': 'Perico Palotes Largos',
            'telefonos': telefonos,
            'correo_electronico': 'perico@acme.com',
        }
        contacto.feed(contacto_fields)

        # UbicacionIncidencia
        ubicacion_incidencia = r1.UbicacionIncidencia()
        ubicacion_incidencia_fields = {
            'des_ubicacion_incidencia': 'Destino',
            'provincia': '17',
            'municipio': '17079',
            'poblacion': '17079000501',
            'cod_postal': '17001',
        }
        ubicacion_incidencia.feed(ubicacion_incidencia_fields)

        disconformidad_autoconsumo = r1.DisconformidadAutoconsumo()
        disconformidad_autoconsumo.feed({
            'tipo_disconformidad_1': '01',
            'tipo_disconformidad_2': '03'
        })

        variable_detalle_reclamacion_fields = {
            'num_expediente_acometida': '11111',
            'num_expediente_fraude': '22222',
            'fecha_incidente': '2016-02-10',
            'num_factura_atr': '243615',
            'tipo_concepto_facturado': '01',
            'fecha_lectura': '2016-01-20',
            'tipo_dhedm': '1',
            'cau': 'ES1234000000000001JN0FA001',
            'lecturas_aportadas': lecturas_aportadas,
            'disconformidad_autoconsumo': disconformidad_autoconsumo,
            'codigo_incidencia': '01',
            'codigo_solicitud': '33333',
            'parametro_contratacion': '01',
            'concepto_disconformidad': '100',
            'tipo_de_atencion_incorrecta': '05',
            'motivo_consulta': '01',
            'iban': '4444222211113333',
            'contacto': contacto,
            'codigo_solicitud_reclamacion': '11111',
            'fecha_desde': '2017-02-05',
            'fecha_hasta': '2017-04-05',
            'importe_reclamado': '5000',
            'ubicacion_incidencia': ubicacion_incidencia,
        }
        vdr1.feed(variable_detalle_reclamacion_fields)

        # VariableDetalleReclamacion 2
        vdr2 = r1.VariableDetalleReclamacion()
        variable_detalle_reclamacion_fields = {
            'num_expediente_acometida': '22222',
        }
        vdr2.feed(variable_detalle_reclamacion_fields)

        variables_detalle_reclamacion_fields = {
            'variable_detalle_reclamacion_list': [vdr1, vdr2],
        }
        variables_detalle_reclamacion.feed(variables_detalle_reclamacion_fields)

        # Cliente
        cliente = get_cliente(dir=True, tipo_dir='F')

        # Reclamante
        reclamante = r1.Reclamante()

        # IdReclamante
        id_reclamante = r1.IdReclamante()
        id_reclamante_fields = {
            'tipo_identificador': 'NI',
            'identificador': 'B36385870',
            'tipo_persona': 'J',
        }
        id_reclamante.feed(id_reclamante_fields)

        # Nombre
        nombre = r1.Nombre()
        nombre_fields = {
            'nombre_de_pila': '',
            'primer_apellido': '',
            'segundo_apellido': '',
            'razon_social': u'ACC Y COMP DE COCINA MILLAN Y MUÑOZ',
        }
        nombre.feed(nombre_fields)

        # Telefono
        telefono1 = r1.Telefono()
        telefono_fields = {
            'prefijo_pais': '34',
            'numero': '666777888',
        }
        telefono1.feed(telefono_fields)
        telefono2 = r1.Telefono()
        telefono_fields = {
            'prefijo_pais': '34',
            'numero': '666777999',
        }
        telefono2.feed(telefono_fields)
        telefono3 = r1.Telefono()
        telefono_fields = {
            'prefijo_pais': '34',
            'numero': '666777555',
        }
        telefono3.feed(telefono_fields)
        telefonos = [telefono1, telefono2, telefono3]

        reclamante_fields = {
            'id_reclamante': id_reclamante,
            'nombre': nombre,
            'telefonos': telefonos,
            'correo_electronico': 'email@host',
        }
        reclamante.feed(reclamante_fields)

        solicitud_reclamacion_fields = {
            'datos_solicitud': datos_solicitud,
            'variables_detalle_reclamacion': variables_detalle_reclamacion,
            'cliente': cliente,
            'tipo_reclamante': '01',
            'reclamante': reclamante,
            'comentarios': 'no calcula sus consumos desea revisio y facturas',
        }
        solicitud_reclamacion.feed(solicitud_reclamacion_fields)

        mensaje_reclamacion_peticion_fields = {
            'cabecera_reclamacion': cabecera_reclamacion,
            'solicitud_reclamacion': solicitud_reclamacion,
        }
        mensaje_reclamacion_peticion.feed(mensaje_reclamacion_peticion_fields)
        mensaje_reclamacion_peticion.build_tree()
        xml = str(mensaje_reclamacion_peticion)
        assertXmlEqual(xml, self.xml_r101.read())

    def test_create_pas02(self):
        # MensajeAceptacionReclamacion
        mensaje_aceptacion_reclamacion = r1.MensajeAceptacionReclamacion()

        # CabeceraReclamacion
        cabecera_reclamacion = r1.CabeceraReclamacion()
        cabecera_reclamacion_fields = {
            'codigo_del_proceso': 'R1',
            'codigo_del_paso': '02',
            'codigo_de_solicitud': '201607211259',
            'secuencial_de_solicitud': '01',
            'cups': 'ES1234000000000001JN0F',
            'codigo_ree_empresa_emisora': '1234',
            'codigo_ree_empresa_destino': '4321',
            'fecha': '2016-07-21T12:59:47',
        }
        cabecera_reclamacion.feed(cabecera_reclamacion_fields)

        # AceptacionReclamacion
        aceptacion_reclamacion = r1.AceptacionReclamacion()

        # DatosAceptacion
        datos_aceptacion = r1.DatosAceptacion()
        datos_aceptacion_fields = {
            'fecha_aceptacion': '2016-06-06',
            'codigo_reclamacion_distribuidora': '1234',
        }
        datos_aceptacion.feed(datos_aceptacion_fields)

        aceptacion_reclamacion_fields = {
            'datos_aceptacion': datos_aceptacion,
        }
        aceptacion_reclamacion.feed(aceptacion_reclamacion_fields)

        mensaje_aceptacion_reclamacion_fields = {
            'cabecera_reclamacion': cabecera_reclamacion,
            'aceptacion_reclamacion': aceptacion_reclamacion,
        }
        mensaje_aceptacion_reclamacion.feed(
            mensaje_aceptacion_reclamacion_fields)
        mensaje_aceptacion_reclamacion.build_tree()
        xml = str(mensaje_aceptacion_reclamacion)
        assertXmlEqual(xml, self.xml_r102_accept.read())

    def test_create_pas03(self):
        # MensajePeticionInformacionAdicionalReclamacion
        mensaje_peticion_informacion_adicional_reclamacion = r1.MensajePeticionInformacionAdicionalReclamacion()

        # CabeceraReclamacion
        cabecera_reclamacion = r1.CabeceraReclamacion()
        cabecera_reclamacion_fields = {
            'codigo_ree_empresa_emisora': '1234',
            'codigo_ree_empresa_destino': '4321',
            'codigo_del_proceso': 'R1',
            'codigo_del_paso': '03',
            'codigo_de_solicitud': '201412111009',
            'secuencial_de_solicitud': '01',
            'fecha': '2016-06-10T08:50:43',
            'cups': 'ES1234000000000001JN0F',
        }
        cabecera_reclamacion.feed(cabecera_reclamacion_fields)

        # InformacionAdicional
        informacion_adicional = r1.InformacionAdicional()

        # DatosInformacion
        datos_informacion = r1.DatosInformacion()
        datos_informacion_fields = {
            'num_expediente_acometida': '1111122222',
            'tipo_comunicacion': '01',
            'codigo_reclamacion_distribuidora': '12345678',
        }
        datos_informacion.feed(datos_informacion_fields)

        # InformacionIntermedia
        informacion_intermedia = r1.InformacionIntermedia()

        informacion_intermedia_fields = {
            'desc_informacion_intermedia': 'Descripcion de la informacion intermedia aportada.',
        }
        informacion_intermedia.feed(informacion_intermedia_fields)

        # Retipificacion
        retipificacion = r1.Retipificacion()
        retipificacion_fields = {
            'tipo': '02',
            'subtipo': '003',
            'desc_retipificacion': 'descripcio de la retipificacio.',
        }
        retipificacion.feed(retipificacion_fields)

        # SolicitudesInformacionAdicional
        solicitudes_informacion_adicional = r1.SolicitudesInformacionAdicional()

        # SolicitudInformacionAdicional 1
        sia1 = r1.SolicitudInformacionAdicional()
        solicitud_informacion_adicional_fields = {
            'tipo_informacion_adicional': '01',
            'desc_peticion_informacion': 'Descripcion de la peticion.',
            'fecha_limite_envio': '2016-07-10',
        }
        sia1.feed(solicitud_informacion_adicional_fields)

        # SolicitudInformacionAdicional 2
        sia2 = r1.SolicitudInformacionAdicional()
        solicitud_informacion_adicional_fields = {
            'tipo_informacion_adicional': '02',
            'desc_peticion_informacion': 'Descripcion de la peticion.',
            'fecha_limite_envio': '2016-07-10',
        }
        sia2.feed(solicitud_informacion_adicional_fields)

        # SolicitudInformacionAdicionalParaRetipificacion
        siar = r1.SolicitudInformacionAdicionalParaRetipificacion()
        solicitud_informacion_adicional_para_retipificacion_fields = {
            'tipo': '03',
            'subtipo': '003',
            'fecha_limite_envio': '2016-08-10',
        }
        siar.feed(solicitud_informacion_adicional_para_retipificacion_fields)

        solicitudes_informacion_adicional_fields = {
            'solicitud_informacion_adicional_list': [sia1, sia2],
            'solicitud_informacion_adicional_para_retipificacion': siar
        }
        solicitudes_informacion_adicional.feed(solicitudes_informacion_adicional_fields)
        parametres = r1.ParametrosComunicacion()
        tlfn = r1.TelefonoTelemedida()
        tlfn.feed({
            'num_telefono': '999888444333',
            'velocidad_comunicacion': '20',
            'bit_datos': '1',
            'paridad': '0',
            'bit_stop': '1',
        })
        parametres.feed({
            'cod_pm': '1234567890123456789012',
            'cod_pm_principal': '1234567890123456789012',
            'funcion': 'P',
            'direccion_enlace': 'a1b2c3d4e5',
            'num_linea': '2',
            'clave_lectura': '25',
            'telefono': tlfn
        })
        informacion_adicional_fields = {
            'datos_informacion': datos_informacion,
            'informacion_intermedia': informacion_intermedia,
            'retipificacion': retipificacion,
            'solicitudes_informacion_adicional': solicitudes_informacion_adicional,
            'comentarios': 'R1 03.',
            'parametros_comunicacion': parametres
        }
        informacion_adicional.feed(informacion_adicional_fields)

        mensaje_peticion_informacion_adicional_reclamacion_fields = {
            'cabecera_reclamacion': cabecera_reclamacion,
            'informacion_adicional': informacion_adicional,
        }
        mensaje_peticion_informacion_adicional_reclamacion.feed(mensaje_peticion_informacion_adicional_reclamacion_fields)
        mensaje_peticion_informacion_adicional_reclamacion.build_tree()
        xml = str(mensaje_peticion_informacion_adicional_reclamacion)
        assertXmlEqual(xml, self.xml_r103.read())

    def test_create_pas03_intervenciones(self):
        # MensajePeticionInformacionAdicionalReclamacion
        mensaje = r1.MensajePeticionInformacionAdicionalReclamacion()

        # CabeceraReclamacion
        cabecera_reclamacion = r1.CabeceraReclamacion()
        cabecera_reclamacion_fields = {
            'codigo_ree_empresa_emisora': '1234',
            'codigo_ree_empresa_destino': '4321',
            'codigo_del_proceso': 'R1',
            'codigo_del_paso': '03',
            'codigo_de_solicitud': '201412111009',
            'secuencial_de_solicitud': '01',
            'fecha': '2016-06-10T08:50:43',
            'cups': 'ES1234000000000001JN0F',
        }
        cabecera_reclamacion.feed(cabecera_reclamacion_fields)

        # InformacionAdicional
        informacion_adicional = r1.InformacionAdicional()

        # DatosInformacion
        datos_informacion = r1.DatosInformacion()
        datos_informacion_fields = {
            'num_expediente_acometida': '1111122222',
            'tipo_comunicacion': '01',
            'codigo_reclamacion_distribuidora': '12345678',
        }
        datos_informacion.feed(datos_informacion_fields)

        # InformacionIntermedia
        informacion_intermedia = r1.InformacionIntermedia()

        # Intervenciones
        intervenciones = r1.Intervenciones()

        # Intervencion
        i1 = r1.Intervencion()
        intervencion_fields = {
            'tipo_intervencion': '01',
            'fecha': '2016-06-10',
            'hora_desde': '08:00:00',
            'hora_hasta': '09:00:00',
            'numero_visita': '10',
            'resultado': '001',
            'detalle_resultado': 'Descripcion de los resultados obtenidos.',
        }
        i1.feed(intervencion_fields)

        i2 = r1.Intervencion()
        intervencion_fields = {
            'tipo_intervencion': '02',
            'fecha': '2016-06-10',
            'hora_desde': '08:00:00',
            'hora_hasta': '09:00:00',
            'numero_visita': '10',
            'resultado': '001',
            'detalle_resultado': 'Descripcion de los resultados obtenidos.',
        }
        i2.feed(intervencion_fields)

        intervenciones_fields = {
            'intervencion_list': [i1, i2],
        }
        intervenciones.feed(intervenciones_fields)

        informacion_intermedia_fields = {
            'intervenciones': intervenciones,
        }
        informacion_intermedia.feed(informacion_intermedia_fields)

        informacion_adicional_fields = {
            'datos_informacion': datos_informacion,
            'informacion_intermedia': informacion_intermedia,
            'comentarios': "R1 03 with 'Intervenciones'.",
        }
        informacion_adicional.feed(informacion_adicional_fields)

        mensaje_peticion_informacion_adicional_reclamacion_fields = {
            'cabecera_reclamacion': cabecera_reclamacion,
            'informacion_adicional': informacion_adicional,
        }
        mensaje.feed(mensaje_peticion_informacion_adicional_reclamacion_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_r103_intervenciones.read())

    def test_create_pas04(self):
        # MensajeEnvioInformacionReclamacion
        mensaje = r1.MensajeEnvioInformacionReclamacion()

        # CabeceraReclamacion
        cabecera_reclamacion = r1.CabeceraReclamacion()
        cabecera_reclamacion_fields = {
            'codigo_ree_empresa_emisora': '1234',
            'codigo_ree_empresa_destino': '4321',
            'codigo_del_proceso': 'R1',
            'codigo_del_paso': '04',
            'codigo_de_solicitud': '201650008314',
            'secuencial_de_solicitud': '01',
            'fecha': '2016-01-22T10:09:41',
            'cups': 'ES1234000000000001JN0F',
        }
        cabecera_reclamacion.feed(cabecera_reclamacion_fields)

        # EnvioInformacionReclamacion
        envio_informacion_reclamacion = r1.EnvioInformacionReclamacion()

        # DatosEnvioInformacion
        datos_envio_informacion = r1.DatosEnvioInformacion()
        datos_envio_informacion_fields = {
            'num_expediente_acometida': '0123456789ABCD',
            'fecha_informacion': '2016-01-20',
        }
        datos_envio_informacion.feed(datos_envio_informacion_fields)

        # VariablesAportacionInformacion
        variables_aportacion_informacion = r1.VariablesAportacionInformacion()

        # VariableAportacionInformacion
        vai1 = r1.VariableAportacionInformacion()
        variable_aportacion_informacion_fields = {
            'tipo_informacion': '01',
            'desc_peticion_informacion': 'Informacio per fer testos.',
            'variable': '01',
            'valor': '125',
        }
        vai1.feed(variable_aportacion_informacion_fields)

        vai2 = r1.VariableAportacionInformacion()
        variable_aportacion_informacion_fields = {
            'tipo_informacion': '02',
        }
        vai2.feed(variable_aportacion_informacion_fields)

        variables_aportacion_informacion_fields = {
            'variable_aportacion_informacion_list': [vai1, vai2],
        }
        variables_aportacion_informacion.feed(variables_aportacion_informacion_fields)

        # VariablesAportacionInformacionParaRetipificacion
        variables_retipificacion = r1.VariablesAportacionInformacionParaRetipificacion()

        vair1 = r1.VariableAportacionInformacionParaRetipificacion()

        # LecturasAportadas
        lecturas_aportadas = r1.LecturasAportadas()

        # LecturaAportada
        la1 = r1.LecturaAportada()
        lectura_aportada_fields = {
            'integrador': 'AE',
            'codigo_periodo_dh': '21',
            'lectura_propuesta': '0000001162.00',
        }
        la1.feed(lectura_aportada_fields)

        la2 = r1.LecturaAportada()
        lectura_aportada_fields = {
            'integrador': 'AE',
            'codigo_periodo_dh': '22',
            'lectura_propuesta': '0000003106.00',
        }
        la2.feed(lectura_aportada_fields)

        lecturas_aportadas_fields = {
            'lectura_aportada_list': [la1, la2],
        }
        lecturas_aportadas.feed(lecturas_aportadas_fields)

        # Contacto
        contacto = r1.Contacto()

        # Telefono
        telefono1 = r1.Telefono()
        telefono_fields = {
            'prefijo_pais': '34',
            'numero': '666777888',
        }
        telefono1.feed(telefono_fields)
        telefono2 = r1.Telefono()
        telefono_fields = {
            'prefijo_pais': '34',
            'numero': '55512345',
        }
        telefono2.feed(telefono_fields)
        telefonos = [telefono1, telefono2]

        contacto_fields = {
            'persona_de_contacto': 'Perico Palotes Largos',
            'telefonos': telefonos,
            'correo_electronico': 'perico@acme.com',
        }
        contacto.feed(contacto_fields)

        # UbicacionIncidencia
        ubicacion_incidencia = r1.UbicacionIncidencia()
        ubicacion_incidencia_fields = {
            'des_ubicacion_incidencia': 'Destino',
            'provincia': '17',
            'municipio': '17079',
            'poblacion': '17079000501',
            'cod_postal': '17001',
        }
        ubicacion_incidencia.feed(ubicacion_incidencia_fields)

        disconformidad_autoconsumo = r1.DisconformidadAutoconsumo()
        disconformidad_autoconsumo.feed({
            'tipo_disconformidad_1': '01',
            'tipo_disconformidad_2': '03'
        })

        vair_fields = {
            'num_expediente_acometida': '11111',
            'num_expediente_fraude': '22222',
            'fecha_incidente': '2016-02-10',
            'num_factura_atr': '243615',
            'tipo_concepto_facturado': '01',
            'fecha_lectura': '2016-01-20',
            'tipo_dhedm': '1',
            'cau': 'ES1234000000000001JN0FA001',
            'lecturas_aportadas': lecturas_aportadas,
            'disconformidad_autoconsumo': disconformidad_autoconsumo,
            'codigo_incidencia': '01',
            'codigo_solicitud': '33333',
            'parametro_contratacion': '01',
            'concepto_disconformidad': '100',
            'tipo_de_atencion_incorrecta': '05',
            'iban': '4444222211113333',
            'contacto': contacto,
            'codigo_solicitud_reclamacion': '11111',
            'fecha_desde': '2017-02-05',
            'fecha_hasta': '2017-04-05',
            'importe_reclamado': '5000',
            'ubicacion_incidencia': ubicacion_incidencia,
        }
        vair1.feed(vair_fields)

        variables_retipificacion_fields = {
            'variable_aportacion_informacion_para_retipificacion_list': [vair1],
        }
        variables_retipificacion.feed(variables_retipificacion_fields)

        # Cliente
        cliente = get_cliente(dir=True, tipo_dir='F')

        # RegistrosDocumento
        registros_documento = r1.RegistrosDocumento()
        # RegistroDoc
        rd1 = w1.RegistroDoc()
        registro_doc_fields = {
            'tipo_doc_aportado': '01',
            'direccion_url': 'http://eneracme.com/docs/CIE0100001.pdf',
        }
        rd1.feed(registro_doc_fields)
        rd2 = w1.RegistroDoc()
        registro_doc_fields = {
            'tipo_doc_aportado': '06',
            'direccion_url': 'http://eneracme.com/docs/INV201509161234.pdf',
        }
        rd2.feed(registro_doc_fields)
        rd3 = w1.RegistroDoc()
        registro_doc_fields = {
            'tipo_doc_aportado': '08',
            'direccion_url': 'http://eneracme.com/docs/NIF11111111H.pdf',
        }
        rd3.feed(registro_doc_fields)

        registros_documento_fields = {
            'registro_doc_list': [rd1, rd2, rd3],
        }
        registros_documento.feed(registros_documento_fields)

        envio_informacion_reclamacion_fields = {
            'datos_envio_informacion': datos_envio_informacion,
            'variables_aportacion_informacion': variables_aportacion_informacion,
            'variables_aportacion_informacion_para_retipificacion': variables_retipificacion,
            'cliente': cliente,
            'comentarios': 'R104 test with VariablesAportacionInformacion.',
            'registros_documento': registros_documento,
        }
        envio_informacion_reclamacion.feed(envio_informacion_reclamacion_fields)

        mensaje_envio_informacion_reclamacion_fields = {
            'cabecera_reclamacion': cabecera_reclamacion,
            'envio_informacion_reclamacion': envio_informacion_reclamacion,
        }
        mensaje.feed(mensaje_envio_informacion_reclamacion_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_r104.read())


    def test_create_pas05(self):
        # MensajeCierreReclamacion
        mensaje_cierre_reclamacion = r1.MensajeCierreReclamacion()

        # CabeceraReclamacion
        cabecera_reclamacion = r1.CabeceraReclamacion()
        cabecera_reclamacion_fields = {
            'codigo_ree_empresa_emisora': '1234',
            'codigo_ree_empresa_destino': '4321',
            'codigo_del_proceso': 'R1',
            'codigo_del_paso': '05',
            'codigo_de_solicitud': '201604111738',
            'secuencial_de_solicitud': '01',
            'fecha': '2014-04-16T22:13:37',
            'cups': 'ES1234000000000001JN0F',
        }
        cabecera_reclamacion.feed(cabecera_reclamacion_fields)

        # CierreReclamacion
        cierre_reclamacion = r1.CierreReclamacion()

        # DatosCierre
        datos_cierre = r1.DatosCierre()
        datos_cierre_fields = {
            'num_expediente_acometida': '11111',
            'fecha': '2016-04-12',
            'hora': '16:02:25',
            'tipo': '03',
            'subtipo': '013',
            'codigo_reclamacion_distribuidora': '3291970',
            'resultado_reclamacion': '02',
            'detalle_resultado': '0010101',
            'observaciones': 'Observaciones generales',
            'indemnizacion_abonada': '0.0',
            'num_expediente_anomalia_fraude': '22222',
            'fecha_movimiento': '2016-04-12',
        }
        datos_cierre.feed(datos_cierre_fields)
        parametres = r1.ParametrosComunicacion()
        tlfn = r1.IP()
        tlfn.feed({
            'direccion_ip': '0.0.0.0',
            'puerto_enlace': '8080',
        })
        parametres.feed({
            'cod_pm': '1234567890123456789012',
            'cod_pm_principal': '1234567890123456789012',
            'funcion': 'P',
            'direccion_enlace': 'a1b2c3d4e5',
            'num_linea': '2',
            'clave_lectura': '25',
            'ip': tlfn
        })
        cierre_reclamacion_fields = {
            'datos_cierre': datos_cierre,
            'cod_contrato': '383922379',
            'comentarios': 'Comentarios generales',
            'parametros_comunicacion': parametres
        }
        cierre_reclamacion.feed(cierre_reclamacion_fields)

        mensaje_cierre_reclamacion_fields = {
            'cabecera_reclamacion': cabecera_reclamacion,
            'cierre_reclamacion': cierre_reclamacion,
        }
        mensaje_cierre_reclamacion.feed(mensaje_cierre_reclamacion_fields)
        mensaje_cierre_reclamacion.build_tree()
        xml = str(mensaje_cierre_reclamacion)
        assertXmlEqual(xml, self.xml_r105.read())

    def test_create_pas08(self):
        # MensajeAnulacionSolicitudReclamacion
        mensaje_anulacion_solicitud_reclamacion = r1.MensajeAnulacionSolicitudReclamacion()

        # Cabecera
        cabecera_reclamacion = r1.CabeceraReclamacion()
        cabecera_reclamacion_fields = {
            'codigo_ree_empresa_emisora': '1234',
            'codigo_ree_empresa_destino': '4321',
            'codigo_del_proceso': 'R1',
            'codigo_del_paso': '08',
            'codigo_de_solicitud': '201607211259',
            'secuencial_de_solicitud': '01',
            'fecha': '2016-07-21T12:59:47',
            'cups': 'ES1234000000000001JN0F',
        }
        cabecera_reclamacion.feed(cabecera_reclamacion_fields)

        mensaje_anulacion_solicitud_reclamacion_fields = {
            'cabecera_reclamacion': cabecera_reclamacion,
        }
        mensaje_anulacion_solicitud_reclamacion.feed(mensaje_anulacion_solicitud_reclamacion_fields)
        mensaje_anulacion_solicitud_reclamacion.build_tree()
        xml = str(mensaje_anulacion_solicitud_reclamacion)
        assertXmlEqual(xml, self.xml_r108.read())

    def test_create_pas09(self):
        # MensajeAceptacionAnulacion
        mensaje_aceptacion_anulacion = r1.MensajeAceptacionAnulacionReclamacion()

        # Cabecera
        cabecera = r1.CabeceraReclamacion()
        cabecera_reclamacion_fields = {
            'codigo_ree_empresa_emisora': '1234',
            'codigo_ree_empresa_destino': '4321',
            'codigo_del_proceso': 'R1',
            'codigo_del_paso': '09',
            'codigo_de_solicitud': '201607211259',
            'secuencial_de_solicitud': '01',
            'fecha': '2016-07-21T12:59:47',
            'cups': 'ES1234000000000001JN0F',
        }
        cabecera.feed(cabecera_reclamacion_fields)

        # AceptacionAnulacion
        aceptacion_anulacion = r1.AceptacionAnulacion()
        aceptacion_anulacion_fields = {
            'fecha_aceptacion': '2017-02-03',
        }
        aceptacion_anulacion.feed(aceptacion_anulacion_fields)

        mensaje_aceptacion_anulacion_fields = {
            'cabecera': cabecera,
            'aceptacion_anulacion': aceptacion_anulacion,
        }
        mensaje_aceptacion_anulacion.feed(mensaje_aceptacion_anulacion_fields)
        mensaje_aceptacion_anulacion.build_tree()
        xml = str(mensaje_aceptacion_anulacion)
        assertXmlEqual(xml, self.xml_r109.read())

    def test_create_pas09_rej(self):
        # Cabecera
        cabecera = r1.CabeceraReclamacion()
        cabecera_reclamacion_fields = {
            'codigo_ree_empresa_emisora': '1234',
            'codigo_ree_empresa_destino': '4321',
            'codigo_del_proceso': 'R1',
            'codigo_del_paso': '09',
            'codigo_de_solicitud': '201607211259',
            'secuencial_de_solicitud': '01',
            'fecha': '2016-07-21T12:59:47',
            'cups': 'ES1234000000000001JN0F',
        }
        cabecera.feed(cabecera_reclamacion_fields)

        # Rechazos
        rechazo = r1.Rechazo()
        rechazo_fields = {
            'secuencial': '1',
            'codigo_motivo': 'F1',
            'comentarios': 'Motiu de rebuig F1'
        }
        rechazo.feed(rechazo_fields)

        # RegistroDoc
        doc1 = r1.RegistroDoc()
        registro_doc_fields1 = {
            'tipo_doc_aportado': '08',
            'direccion_url': 'http://eneracme.com/docs/NIF11111111H.pdf',
        }
        doc1.feed(registro_doc_fields1)

        # RegistroDoc
        doc2 = r1.RegistroDoc()
        registro_doc_fields2 = {
            'tipo_doc_aportado': '07',
            'direccion_url': 'http://eneracme.com/docs/NIF11111111H.pdf',
        }
        doc2.feed(registro_doc_fields2)

        # RegistrosDocumento
        registros = r1.RegistrosDocumento()
        registros_documento_fields = {
            'registro_doc_list': [doc1, doc2],
        }
        registros.feed(registros_documento_fields)

        # Rechazos
        rechazos = r1.Rechazos()
        rechazos_fields = {
            'fecha_rechazo': '2016-07-20',
            'rechazo_list': [rechazo],
            'registros_documento': registros,
        }
        rechazos.feed(rechazos_fields)

        # MensajeRechazo
        mensaje_rechazo = r1.MensajeRechazoReclamacion()
        mensaje_rechazo_fields = {
            'cabecera_reclamacion': cabecera,
            'rechazos': rechazos,
        }
        mensaje_rechazo.feed(mensaje_rechazo_fields)

        mensaje_rechazo.build_tree()
        xml = str(mensaje_rechazo)
        assertXmlEqual(xml, self.xml_r109_rej.read())


class test_F1(unittest.TestCase):

    def setUp(self):
        self.xml_f101_factura_atr = open(get_data("f101_factura_atr.xml"), "rb")
        self.xml_f101_factura_atr_autoconsumo_20td = open(
            get_data("f101_factura_atr_autoconsum_20td.xml"), "rb")
        self.xml_f101_factura_atr_autoconsumo_output = open(
            get_data("f101_factura_atr_autoconsumo_output.xml"), "rb")
        self.xml_f101_factura_otros = open(
            get_data("f101_factura_otros.xml"), "rb"
        )
        self.xml_f101_factura_atr_direccion_suministro = open(
            get_data("f101_factura_atr_direccion_suministro.xml"), "rb"
        )
        self.xml_f101_factura_atr_medidas_baja = open(
            get_data("f101_factura_atr_medidas_baja.xml"), "rb"
        )

        direccion_suministro = f1.DireccionSuministro()

        direccion_suministro.feed(
            {
                'pais': u'España',
                'provincia': '17',
                'municipio': '17079',
                'poblacion': None,
                'tipo_via': None,
                'cod_postal': '17003',
                'calle': 'Nom carrer',
                'numero_finca': '3',
                'duplicador_finca': None,
                'escalera': '1',
                'piso': 1,
                'puerta': 1,
                'tipo_aclarador_finca': None,
                'alcarador_finca': None,
            }
        )

        self.direccion_suministro_bad_lengths = f1.DireccionSuministro()

        self.direccion_suministro_bad_lengths.feed(
            {
                'pais': u'España',
                'provincia': '17',
                'municipio': '17079',
                'poblacion': None,
                'tipo_via': None,
                'cod_postal': '17003',
                'calle': u'Virgen Serenísima del Santo Socorro',
                'numero_finca': '1234567890',
                'duplicador_finca': '1',
                'escalera': '1234567890',
                'piso': '1234567890',
                'puerta': '12 4567890',
                'tipo_aclarador_finca': False,
                'alcarador_finca': None,
            }
        )

        datos_generales_factura_atr = f1.DatosGeneralesFacturaATR()

        cliente = f1.Cliente()

        cliente.feed(
            {
                'tipo_identificador': 'NI',
                'identificador': '70876712G',
                'tipo_persona': 'F',
            }
        )

        datos_generales_factura_for_atr = f1.DatosGeneralesFactura()

        datos_generales_factura_for_atr.feed(
            {
                'codigo_fiscal_factura': 'F0001',
                'factura_dispuesta_al_pago': 'S',
                'tipo_factura': 'N',
                'motivo_facturacion': '01',
                'codigo_factura_rectificada_anulada': None,
                'expediente': None,
                'fecha_factura': '2017-05-01',
                'identificador_emisora': 'B11254455',
                'comentarios': '. ',
                'importe_total_factura': 100,
                'saldo_factura': 100,
                'tipo_moneda': '02',
            }
        )

        datos_generales_factura_for_otros = f1.DatosGeneralesFactura()

        datos_generales_factura_for_otros.feed(
            {
                'recibo': 'N',
                'codigo_fiscal_factura': 'F0001',
                'tipo_factura': 'N',
                'motivo_facturacion': '01',
                'codigo_factura_rectificada_anulada': None,
                'expediente': None,
                'fecha_factura': '2017-05-01',
                'identificador_emisora': 'B11254455',
                'comentarios': '. ',
                'importe_total_factura': 21.84,
                'saldo_factura': 21.84,
                'tipo_moneda': '02',
            }
        )

        periodo = f1.Periodo()

        periodo.feed(
            {
                'fecha_desde_factura': '2017-03-31',
                'fecha_hasta_factura': '2017-04-30',
                'numero_dias': 30,
            }
        )

        atr_data = f1.DatosFacturaATR()

        atr_data.feed(
            {
                'fecha_boe': '2016-01-01',
                'tarifa_atr_fact': '001', 'tipo_autoconsumo': '00', 'tipo_cups': '01', 'duracion_inf_anio': 'N',
                'modo_control_potencia': 1,
                'marca_medida_con_perdidas': 'N',
                'vas_trafo': None,
                'porcentaje_perdidas': None,
                'indicativo_curva_carga': '02',
                'periodo_cch': None,
                'periodo': periodo,
                'tipo_pm': '01'
            }
        )

        self.atr_data_lb = f1.DatosFacturaATR()

        self.atr_data_lb.feed(
            {
                'fecha_boe': '2016-01-01',
                'tarifa_atr_fact': '001', 'tipo_autoconsumo': '00', 'tipo_cups': '01', 'duracion_inf_anio': 'N',
                'modo_control_potencia': 1,
                'marca_medida_con_perdidas': 'S',
                'vas_trafo': 50000.0,
                'porcentaje_perdidas': 4.00,
                'indicativo_curva_carga': '02',
                'periodo_cch': None,
                'periodo': periodo,
                'tipo_pm': '01'
            }
        )

        datos_generales_factura_atr.feed(
            {
                'direccion_suministro': direccion_suministro,
                'cliente': cliente,
                'cod_contrato': '111111',
                'datos_generales_factura': datos_generales_factura_for_atr,
                'datos_factura_atr': atr_data,
            }
        )

        periodo_pot = f1.PeriodoPotencia()

        periodo_pot.feed(
            {
                'potencia_contratada': 1000,
                'potencia_max_demandada': 1000,
                'potencia_a_facturar': 1000,
                'precio_potencia': 0.05,
                'recargo_inf_anio': 0
            }
        )

        periodos_potencia = [periodo_pot]

        term_potencia = f1.TerminoPotencia()

        term_potencia.feed(
            {
                'fecha_desde': '2017-03-31',
                'fecha_hasta': '2017-04-30',
                'periodos': periodos_potencia,
            }
        )

        terminos_potencia = [term_potencia]

        power = f1.Potencia()

        power.feed(
            {
                'termino_potencia': terminos_potencia,
                'penalizacion_no_icp': 'N',
                'importe_total_termino_potencia': 50,
            }
        )

        periodo_act = f1.PeriodoEnergiaActiva()

        periodo_act.feed(
            {
                'valor_energia_activa': 300,
                'precio_energia': 0.044027,
            }
        )

        periodos_activa = [periodo_act]

        term_activa = f1.TerminoEnergiaActiva()

        term_activa.feed(
            {
                'fecha_desde': '2017-03-31',
                'fecha_hasta': '2017-04-30',
                'periodos': periodos_activa,
            }
        )

        terminos_activa = [term_activa]

        energia_activa = f1.EnergiaActiva()

        energia_activa.feed(
            {
                'termino_energia_activa': terminos_activa,
                'importe_total_energia_activa': 13.21,
            }
        )

        impuesto_electrico = f1.ImpuestoElectrico()

        impuesto_electrico.feed(
            {
                'base_imponible': 0,
                'porcentaje': 0,
                'importe': 0,
            }
        )

        iva_atr = f1.IVA()

        iva_atr.feed(
            {
                'base_imponible': 63.21,
                'porcentaje': 21,
                'importe': 13.27,
            }
        )

        lectura_desde = f1.LecturaDesde()

        lectura_desde.feed(
            {
                'fecha': '2017-03-31',
                'procedencia': '30',
                'lectura': 100,
            }
        )

        lectura_hasta = f1.LecturaHasta()

        lectura_hasta.feed(
            {
                'fecha': '2017-04-30',
                'procedencia': '30',
                'lectura': 400,
            }
        )

        ivas_atr = [iva_atr]

        self.integrador = f1.Integrador()

        self.integrador.feed(
            {
                'magnitud': 'AE',
                'codigo_periodo': '10',
                'constante_multiplicadora': 1.0,
                'numero_ruedas_enteras': 5,
                'numero_ruedas_decimales': 0,
                'consumo_calculado': 300,
                'lectura_desde': lectura_desde,
                'lectura_hasta': lectura_hasta,
                'ajuste': None,
                'motivo_estimacion': None,
                'fecha_hora_maximetro': None,
            }
        )

        integradores = [self.integrador]

        self.aparato = f1.ModeloAparato()

        self.aparato.feed(
            {
                'tipo_aparato': 'CC',
                'marca_aparato': 199,
                'numero_serie': 'C99999',
                'tipo_dhedm': 1,
                'integrador': integradores
            }
        )

        self.aparatos = [self.aparato]

        self.medidas = f1.Medidas()

        self.medidas.feed(
            {
                'cod_pm': 'ES1234000000000001JN0F',
                'modelo_aparato': self.aparatos
            }
        )

        periodo_max = f1.PeriodoInfoAlConsumidor()

        periodo_max.feed(
            {
                'potencia_max_demandada_anio_movil': 3000
            }
        )

        periodos_maximetros = [periodo_max]

        informacion_al_consumidor = f1.InformacionAlConsumidor()
        informacion_al_consumidor.feed(
            {
                'fecha_inicio_anio_movil': '2017-03-31',
                'periodos': periodos_maximetros,
                'valor_energia_media_cp': 61083.25
            }
        )

        self.factura_atr = f1.FacturaATR()

        self.factura_atr.feed(
            {
                'datos_generales_factura_atr': datos_generales_factura_atr,
                'potencia': power,
                'exceso_potencia': None,
                'energia_activa': energia_activa,
                'energia_reactiva': None,
                'impuesto_electrico': impuesto_electrico,
                'alquileres': None,
                'importe_intereses': None,
                'concepto_repercutible': None,
                'iva': ivas_atr,
                'iva_reducido': None,
                'medidas': self.medidas,
                'informacion_al_consumidor': informacion_al_consumidor,
            }
        )

        datos_gen_otras_facturas = f1.DatosGeneralesOtrasFacturas()

        datos_gen_otras_facturas.feed(
            {
                'direccion_suministro': direccion_suministro,
                'cliente': cliente,
                'cod_contrato': '111111',
                'datos_generales_factura': datos_generales_factura_for_otros,
                'fecha_boe': '2016-01-01',
            }
        )

        concepto_repercutible_enganche = f1.ConceptoRepercutible()

        concepto_repercutible_enganche.feed(
            {
                'concepto_repercutible': '04',
                'codigo_de_solicitud': '10004',
                'tipo_impositivo_concepto_repercutible': 1,
                'fecha_operacion': '2016-09-01',
                'unidades_concepto_repercutible': 1.0,
                'precio_unidad_concepto_repercutible': 9.04476,
                'importe_total_concepto_repercutible': 9.04,
                'comentarios': 'Cuota de enganche / Act. en equipos BT',
            }
        )

        concepto_repercutible_verificacion = f1.ConceptoRepercutible()

        concepto_repercutible_verificacion.feed(
            {
                'concepto_repercutible': '05',
                'codigo_de_solicitud': '10005',
                'tipo_impositivo_concepto_repercutible': 1,
                'fecha_operacion': '2016-09-01',
                'unidades_concepto_repercutible': 1.0,
                'precio_unidad_concepto_repercutible': 8.011716,
                'importe_total_concepto_repercutible': 8.01,
                'comentarios': u'Cuota de verificación BT',
            }
        )

        concepto_repercutible_demora = f1.ConceptoRepercutible()

        concepto_repercutible_demora.feed(
            {
                'concepto_repercutible': '11',
                'tipo_impositivo_concepto_repercutible': 1,
                'fecha_desde': '2016-09-01',
                'fecha_hasta': '2016-10-01',
                'unidades_concepto_repercutible': 1.0,
                'precio_unidad_concepto_repercutible': 1.0,
                'importe_total_concepto_repercutible': 1.0,
                'comentarios': 'Intereses de demora',
            }
        )

        conceptos_repercutibles = [
            concepto_repercutible_enganche, concepto_repercutible_verificacion,
            concepto_repercutible_demora
        ]

        iva_otros = f1.IVA()

        iva_otros.feed(
            {
                'base_imponible': 18.05,
                'porcentaje': 21,
                'importe': 3.79,
            }
        )

        ivas_otros = [iva_otros]

        self.factura_otros = f1.OtrasFacturas()
        self.factura_otros.feed(
            {
                'datos_generales_otras_facturas': datos_gen_otras_facturas,
                'concepto_repercutible': conceptos_repercutibles,
                'iva': ivas_otros,
                'iva_reducido': None,
            }
        )

    def tearDown(self):
        self.xml_f101_factura_atr.close()
        self.xml_f101_factura_atr_autoconsumo_output.close()
        self.xml_f101_factura_otros.close()
        self.xml_f101_factura_atr_direccion_suministro.close()
        self.xml_f101_factura_atr_medidas_baja.close()

    def with_factura_atr(self):
        cabecera = get_header(process='F1', step='01')

        facturacion = f1.Facturacion()

        facturas = f1.Facturas()

        registo_fin = f1.RegistroFin()
        registo_fin.feed(
            {
                'importe_total': 76.48,
                'saldo_total_facturacion': 76.48,
                'total_recibos': 1,
                'tipo_moneda': '02',
                'fecha_valor': '2017-05-01',
                'fecha_limite_pago': '2017-06-01',
                'iban': 'ES7712341234161234567890',
                'id_remesa': '0',
            }
        )

        facturas.feed(
            {
                'factura_atr': self.factura_atr,
                'registro_fin': registo_fin
            }
        )

        facturacion.feed(
            {
                'cabecera': cabecera,
                'facturas': facturas,
            }
        )

        return facturacion

    def with_factura_atr_autoconsumo(self):
        cabecera = get_header(process='F1', step='01')

        facturacion = f1.Facturacion()

        facturas = f1.Facturas()

        registo_fin = f1.RegistroFin()
        registo_fin.feed(
            {
                'importe_total': 76.48,
                'saldo_total_facturacion': 76.48,
                'total_recibos': 1,
                'tipo_moneda': '02',
                'fecha_valor': '2017-05-01',
                'fecha_limite_pago': '2017-06-01',
                'iban': 'ES7712341234161234567890',
                'id_remesa': '0',
            }
        )

        energia_neta_gen = f1.EnergiaNetaGen()
        termino_energia_neta_gen = f1.TerminoEnergiaNetaGen()
        periodo1 = f1.PeriodoEnergiaNetaGen()
        periodo1.feed({
            'valor_energia_neta_gen': 1.00,
        })
        periodo2 = f1.PeriodoEnergiaNetaGen()
        periodo2.feed({
            'valor_energia_neta_gen': 2.00,
        })
        periodo3 = f1.PeriodoEnergiaNetaGen()
        periodo3.feed({
            'valor_energia_neta_gen': 3.00,
        })
        termino_energia_neta_gen.feed({
            'fecha_desde': '2021-12-31',
            'fecha_hasta': '2022-01-31',
            'periodos': [periodo1, periodo2, periodo3]
        })
        energia_neta_gen.feed({'termino_energia_neta_gen': termino_energia_neta_gen})

        energia_autoconsumida = f1.EnergiaAutoconsumida()
        termino_energia_autoconsumida = f1.TerminoEnergiaAutoconsumida()
        periodo1 = f1.PeriodoEnergiaAutoconsumida()
        periodo1.feed({
            'valor_energia_autoconsumida': 11.00,
            'pago_tda': 0,
            'importe_energia_autoconsumida': 1.00,
        })
        periodo2 = f1.PeriodoEnergiaAutoconsumida()
        periodo2.feed({
            'valor_energia_autoconsumida': 12.00,
            'pago_tda': 0,
            'importe_energia_autoconsumida': 2.00,
        })
        periodo3 = f1.PeriodoEnergiaAutoconsumida()
        periodo3.feed({
            'valor_energia_autoconsumida': 13.00,
            'pago_tda': 0,
            'importe_energia_autoconsumida': 3.00,
        })
        termino_energia_autoconsumida.feed({
            'fecha_desde': '2021-12-31',
            'fecha_hasta': '2022-01-31',
            'periodos': [periodo1, periodo2, periodo3]
        })
        energia_autoconsumida.feed({
            'termino_energia_autoconsumida': termino_energia_autoconsumida,
            'importe_total_energia_activa_autoconsumida': 33.00
        })

        energia_excedentaria = f1.EnergiaExcedentaria()
        termino_energia_excedentaria = f1.TerminoEnergiaExcedentaria()
        periodo1 = f1.PeriodoEnergiaExcedentaria()
        periodo1.feed({
            'valor_energia_excedentaria': 134.19,
        })
        periodo2 = f1.PeriodoEnergiaExcedentaria()
        periodo2.feed({
            'valor_energia_excedentaria': 73.15,
        })
        periodo3 = f1.PeriodoEnergiaExcedentaria()
        periodo3.feed({
            'valor_energia_excedentaria': 116.76,
        })
        termino_energia_excedentaria.feed({
            'fecha_desde': '2021-12-31',
            'fecha_hasta': '2022-01-31',
            'periodos': [periodo1, periodo2, periodo3]
        })
        energia_excedentaria.feed({
            'termino_energia_excedentaria': termino_energia_excedentaria,
            'valor_total_energia_excedentaria': 0,
        })
        energia_neta_gen_inst = copy.deepcopy(energia_neta_gen)
        inst_gen_autoconsumo = f1.InstalacionGenAutoconsumo()
        inst_gen_autoconsumo_fields = {
            'cil': 'ES1234000000000001JN0F001',
            'tipo_instalacion': '01',
            'exento_cargos': 'S',
            'energia_neta_gen': energia_neta_gen_inst,
        }
        inst_gen_autoconsumo.feed(inst_gen_autoconsumo_fields)
        datos_cau = f1.DatosCAU()
        datos_cau_fields = {
            'cau': 'ES1234000000000001JN0FA001',
            'colectivo': 'S',
            'tipo_autoconsumo': '12',
            'tipo_subseccion': '10',
            'esquema_medida': 'B',
            'instalacion_gen_autoconsumo_list': [inst_gen_autoconsumo],
        }
        datos_cau.feed(datos_cau_fields)

        factura_atr = copy.deepcopy(self.factura_atr)

        autoconsumo = f1.Autoconsumo()
        autoconsumo_fields = {
            'energia_neta_gen': energia_neta_gen,
            'energia_autoconsumida': energia_autoconsumida,
            'energia_excedentaria': energia_excedentaria,
            'datos_cau_list': [datos_cau]
        }
        autoconsumo.feed(autoconsumo_fields)

        justificacion_rectificacion = f1.JustificacionRectificacion()
        justificacion_rectificacion_fields = {
            'motivo_rectificacion_facturacion': '01',
            'motivo_de_estimacion': '08',
            'comentarios': 'Métete tú ahí con esas avispas, listo',
        }
        justificacion_rectificacion.feed(justificacion_rectificacion_fields)

        facturas_rectificadas1 = f1.FacturasRectificadas()
        facturas_rectificadas1.feed({
            'numero_factura_rectificada': '987654',
        })

        facturas_rectificadas2 = f1.FacturasRectificadas()
        facturas_rectificadas2.feed({
            'numero_factura_rectificada': '654321',
        })

        intereses_por_rectificacion = f1.InteresesPorRectificacion()
        intereses_por_rectificacion_fields = {
            'facturas_rectificadas': [facturas_rectificadas1, facturas_rectificadas2],
            'concepto_informado': '93',
            'magnitud_integrador': 'AE',
            'codigo_periodo': '92',
            'fecha_desde': '2014-03-18',
            'fecha_hasta': '2014-04-18',
            'unidades_concepto': 27,
        }
        intereses_por_rectificacion.feed(intereses_por_rectificacion_fields)

        prorrateo_regularizacion = f1.ProrrateoRegularizacion()
        prorrateo_regularizacion_fields = {
            'importe_prorrateado': 12.5,
            'numero_prorrateos': 4,
        }
        prorrateo_regularizacion.feed(prorrateo_regularizacion_fields)

        evidencias1 = f1.Evidencias()
        evidencias1.feed({
            'evidencias_distribuidor': 'https://hibirihibiri.evidencia1.com',
        })

        evidencias2 = f1.Evidencias()
        evidencias2.feed({
            'evidencias_distribuidor': 'https://hibirihibiri.evidencia2.com',
        })

        evidencias = [evidencias1, evidencias2]

        motivo_estimacion = f1.MotivoEstimacion()
        motivo_estimacion_fields = {
            'motivo_de_estimacion': '08',
            'comentarios': 'Ojo! Avispas!!',
            'evidencias': evidencias,
            'fecha_intento_lectura': '2014-05-17T22:13:37',
        }
        motivo_estimacion.feed(motivo_estimacion_fields)

        integrador = copy.deepcopy(self.integrador)
        integrador.feed({
            'motivo_estimacion': motivo_estimacion
        })

        aparato = copy.deepcopy(self.aparato)
        aparato.feed({
                'integrador': [integrador],
        })

        medidas = copy.deepcopy(self.medidas)
        medidas.feed({
                'modelo_aparato':[aparato],
        })

        factura_atr.feed({
            'autoconsumo': autoconsumo,
            'justificacion_rectificacion': justificacion_rectificacion,
            'intereses_por_rectificacion': intereses_por_rectificacion,
            'prorrateo_regularizacion': prorrateo_regularizacion,
            'medidas': medidas,
        })

        facturas.feed(
            {
                'factura_atr': factura_atr,
                'registro_fin': registo_fin
            }
        )

        facturacion.feed(
            {
                'cabecera': cabecera,
                'facturas': facturas,
            }
        )

        return facturacion

    def with_factura_otros(self):
        cabecera = get_header(process='F1', step='01')

        facturacion = f1.Facturacion()

        facturas = f1.Facturas()

        registo_fin = f1.RegistroFin()
        registo_fin.feed(
            {
                'importe_total': 21.84,
                'saldo_total_facturacion': 21.84,
                'total_recibos': 1,
                'tipo_moneda': '02',
                'fecha_valor': '2016-11-01',
                'fecha_limite_pago': '2016-11-21',
                'iban': 'ES7712341234161234567890',
                'id_remesa': '0',
            }
        )

        facturas.feed(
            {
                'otras_facturas': self.factura_otros,
                'registro_fin': registo_fin
            }
        )

        facturacion.feed(
            {
                'cabecera': cabecera,
                'facturas': facturas,
            }
        )

        return facturacion

    def test_create_pas01_atr_invoice(self):
        mensaje = self.with_factura_atr()

        mensaje.build_tree()

        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_f101_factura_atr.read())

    def test_create_pas01_atr_invoice_autoconsumo(self):
        mensaje = self.with_factura_atr_autoconsumo()

        mensaje.build_tree()

        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_f101_factura_atr_autoconsumo_output.read())

    def test_create_pas01_atr_invoice_direccion_suministro(self):
        mensaje = self.with_factura_atr()

        mensaje.facturas.factura_atr.datos_generales_factura_atr.direccion_suministro = self.direccion_suministro_bad_lengths

        mensaje.build_tree()

        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_f101_factura_atr_direccion_suministro.read())

    def test_create_pas01_atr_invoice_medidas_baja(self):
        mensaje = self.with_factura_atr()

        mensaje.facturas.factura_atr.datos_generales_factura_atr.datos_factura_atr = self.atr_data_lb

        mensaje.build_tree()

        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_f101_factura_atr_medidas_baja.read())

    def test_create_pas01_other_invoice(self):
        mensaje = self.with_factura_otros()

        mensaje.build_tree()

        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_f101_factura_otros.read())


class test_A1_41(unittest.TestCase):

    def setUp(self):
        self.xml_a141 = open(get_data("a141.xml"), "rb")

    def tearDown(self):
        self.xml_a141.close()

    def test_create_a141(self):
        # MensajeA141
        mensaje_a141 = a1_41.MensajeA141()

        # Heading
        heading = a1_41.Heading()
        heading_fields = {
            'dispatchingcode': 'GML',
            'dispatchingcompany': '1234',
            'destinycompany': '4321',
            'communicationsdate': '2018-05-01',
            'communicationshour': '12:00:00',
            'processcode': '41',
            'messagetype': 'A1'
        }
        heading.feed(heading_fields)

        # A141
        a141 = a1_41.A141()

        # RegistrosDocumento
        registros_documento = a1_41.Registerdoclist()
        rd1 = a1_41.Registerdoc()
        registro_doc_fields = {
            'date': '2018-05-02',
            'doctype': 'CC',
            'url': 'http://www.gasalmatalas.com',
            'extrainfo': '404 page not found'
        }
        rd1.feed(registro_doc_fields)
        rd2 = a1_41.Registerdoc()
        registro_doc_fields = {
            'date': '2018-05-03',
            'doctype': '01',
            'url': 'http://www.gasalmatalas.com',
            'extrainfo': '404 page not found'
        }
        rd2.feed(registro_doc_fields)
        registros_documento.feed({
            'registerdoc_list': [rd1, rd2],
        })

        a141_fields = {
            'comreferencenum': '000123456789',
            'reqdate': '2018-05-01',
            'reqhour': '13:00:00',
            'nationality': 'ES',
            'documenttype': '01',
            'documentnum': '11111111H',
            'cups': 'ES1234000000000001JN',
            'modeffectdate': '05',
            'reqtransferdate': '2018-06-01',
            'updatereason': '01',
            'surrogacy': 'S',
            'newnationality': 'AF',
            'newdocumenttype': '03',
            'newdocumentnum': '00000000T',
            'newfirstname': 'Gas',
            'newfamilyname1': 'Al',
            'newfamilyname2': 'Matalas',
            'newtitulartype': 'F',
            'newregularaddress': 'S',
            'newtelephone1': '999888777',
            'newtelephone2': '666555444',
            'newemail': 'gasalmatalas@atr',
            'newlanguage': '02',
            'newprovinceowner': '17',
            'newcityowner': '17001',
            'newzipcodeowner': '17002',
            'newstreettypeowner': 'ACCE',
            'newstreetowner': 'Carrer inventat',
            'newstreetnumberowner': '1',
            'newportal': '2',
            'newstaircase': '3',
            'newfloor': '4',
            'newdoor': '5',
            'newreqqd': '987654321.1234567',
            'disconnectedserviceaccepted': 'N',
            'extrainfo': 'comentarios extras',
            'registerdoclist': registros_documento,
        }
        a141.feed(a141_fields)

        mensaje_a141_fields = {
            'heading': heading,
            'a141': a141,
        }
        mensaje_a141.feed(mensaje_a141_fields)
        mensaje_a141.build_tree()
        xml = str(mensaje_a141)
        assertXmlEqual(xml, self.xml_a141.read())


class test_A1_02(unittest.TestCase):

    def setUp(self):
        self.xml_a102 = open(get_data("a102.xml"), "rb")

    def tearDown(self):
        self.xml_a102.close()

    def test_create_a102(self):
        # MensajeA102
        mensaje_a102 = a1_02.MensajeA102()

        # Heading
        heading = a1_02.Heading()
        heading_fields = {
            'dispatchingcode': 'GML',
            'dispatchingcompany': '1234',
            'destinycompany': '4321',
            'communicationsdate': '2018-05-01',
            'communicationshour': '12:00:00',
            'processcode': '02',
            'messagetype': 'A1'
        }
        heading.feed(heading_fields)

        # A102
        a102 = a1_02.A102()
        a102_fields = {
            'comreferencenum': '000123456789',
            'reqdate': '2018-05-01',
            'reqhour': '13:00:00',
            'titulartype': 'F',
            'nationality': 'ES',
            'documenttype': '01',
            'documentnum': '11111111H',
            'cups': 'ES1234000000000001JN',
            'modeffectdate': '05',
            'reqtransferdate': '2018-06-01',
            'disconnectedserviceaccepted': 'N',
            'extrainfo': 'comentarios extras',
            'reqqd': 654321.1234,
            'reqestimatedqa': 987654,
        }
        a102.feed(a102_fields)
        mensaje_a102_fields = {
            'heading': heading,
            'a102': a102,
        }
        mensaje_a102.feed(mensaje_a102_fields)
        mensaje_a102.build_tree()
        xml = str(mensaje_a102)
        assertXmlEqual(xml, self.xml_a102.read())


class test_A1_05(unittest.TestCase):

    def setUp(self):
        self.xml_a105 = open(get_data("a105.xml"), "rb")

    def tearDown(self):
        self.xml_a105.close()

    def test_create_a105(self):
        # MensajeA105
        mensaje_a105 = a1_05.MensajeA105()

        # Heading
        heading = a1_05.Heading()
        heading_fields = {
            'dispatchingcode': 'GML',
            'dispatchingcompany': '1234',
            'destinycompany': '4321',
            'communicationsdate': '2018-05-01',
            'communicationshour': '12:00:00',
            'processcode': '05',
            'messagetype': 'A1'
        }
        heading.feed(heading_fields)

        # A141
        a105 = a1_05.A105()

        # RegistrosDocumento
        registros_documento = a1_05.Registerdoclist()
        rd1 = a1_05.Registerdoc()
        registro_doc_fields = {
            'date': '2018-05-02',
            'doctype': 'CC',
            'url': 'http://www.gasalmatalas.com',
            'extrainfo': '404 page not found'
        }
        rd1.feed(registro_doc_fields)
        rd2 = a1_05.Registerdoc()
        registro_doc_fields = {
            'date': '2018-05-03',
            'doctype': '01',
            'url': 'http://www.gasalmatalas.com',
            'extrainfo': '404 page not found'
        }
        rd2.feed(registro_doc_fields)
        registros_documento.feed({
            'registerdoc_list': [rd1, rd2],
        })

        a105_fields = {
            'comreferencenum': '000123456789',
            'reqdate': '2018-05-01',
            'reqhour': '13:00:00',
            'nationality': 'ES',
            'documenttype': '01',
            'documentnum': '11111111H',
            'cups': 'ES1234000000000001JN',
            'modeffectdate': '05',
            'reqtransferdate': '2018-06-01',
            'updatereason': '01',
            'surrogacy': 'S',
            'newnationality': 'AF',
            'newdocumenttype': '03',
            'newdocumentnum': '00000000T',
            'newfirstname': 'Gas',
            'newfamilyname1': 'Al',
            'newfamilyname2': 'Matalas',
            'newtitulartype': 'F',
            'titularautonomo': 'S',
            'newregularaddress': 'S',
            'newtelephone': '999888777',
            'newfax': '111222333',
            'newemail': 'gasalmatalas@atr',
            'newcaecode': '9988',
            'newprovinceowner': '17',
            'newcityowner': '17001',
            'newzipcodeowner': '17002',
            'newstreettypeowner': 'ACCE',
            'newstreetowner': 'Carrer inventat',
            'newstreetnumberowner': '1',
            'newportalowner': '2',
            'newstaircaseowner': '3',
            'newfloorowner': '4',
            'newdoorowner': '5',
            'newreqqd': '987654321.1234567',
            'newtolltype': 'R1',
            'extrainfo': 'comentarios extras',
            'registerdoclist': registros_documento,
            'newreqestimatedqa': '111111111',
            'newfactmethod': '1',
            'gasstationtype': '00',
        }
        a105.feed(a105_fields)

        mensaje_a105_fields = {
            'heading': heading,
            'a105': a105,
        }
        mensaje_a105.feed(mensaje_a105_fields)
        mensaje_a105.build_tree()
        xml = str(mensaje_a105)
        assertXmlEqual(xml, self.xml_a105.read())


class test_A1_44(unittest.TestCase):

    def setUp(self):
        self.xml_a144 = open(get_data("a144.xml"), "rb")

    def tearDown(self):
        self.xml_a144.close()

    def test_create_a144(self):
        # MensajeA144
        mensaje_a144 = a1_44.MensajeA144()

        # Heading
        heading = a1_44.Heading()
        heading_fields = {
            'dispatchingcode': 'GML',
            'dispatchingcompany': '1234',
            'destinycompany': '4321',
            'communicationsdate': '2018-05-01',
            'communicationshour': '12:00:00',
            'processcode': '44',
            'messagetype': 'A1'
        }
        heading.feed(heading_fields)

        # A144
        a144 = a1_44.A144()

        # RegistrosDocumento
        registros_documento = a1_05.Registerdoclist()
        rd1 = a1_44.Registerdoc()
        registro_doc_fields = {
            'date': '2018-05-02',
            'doctype': 'CC',
            'url': 'http://www.gasalmatalas.com',
            'extrainfo': '404 page not found'
        }
        rd1.feed(registro_doc_fields)
        rd2 = a1_05.Registerdoc()
        registro_doc_fields = {
            'date': '2018-05-03',
            'doctype': '01',
            'url': 'http://www.gasalmatalas.com',
            'extrainfo': '404 page not found'
        }
        rd2.feed(registro_doc_fields)
        registros_documento.feed({
            'registerdoc_list': [rd1, rd2],
        })

        a144_fields = {
            'comreferencenum': '000123456789',
            'sourcetype': '01',
            'firstname': 'Gas',
            'lastname': 'Al',
            'secondname': 'Matalas',
            'cups': 'ES1234000000000001JN',
            'operationtype': 'A10001',
            'description': 'Desc',
            'operationnum': '111111',
            'prefixtel1': '34',
            'telephone1': '987654321',
            'prefixtel2': '33',
            'telephone2': '123456789',
            'reqdate': '2018-05-01',
            'reqhour': '13:00:00',
            'readingdate': '2018-06-01',
            'readingvalue': '25',
            'extrainfo': 'comentarios extras',
            'registerdoclist': registros_documento,
        }
        a144.feed(a144_fields)
        mensaje_a144_fields = {
            'heading': heading,
            'a1': a144,
        }
        mensaje_a144.feed(mensaje_a144_fields)
        mensaje_a144.build_tree()
        xml = str(mensaje_a144)
        assertXmlEqual(xml, self.xml_a144.read())


class test_A1_03(unittest.TestCase):

    def setUp(self):
        self.xml_a103 = open(get_data("a103.xml"), "rb")

    def tearDown(self):
        self.xml_a103.close()

    def test_create_a103(self):
        # MensajeA103
        mensaje_a103 = a1_03.MensajeA103()

        # Heading
        heading = a1_03.Heading()
        heading_fields = {
            'dispatchingcode': 'GML',
            'dispatchingcompany': '1234',
            'destinycompany': '4321',
            'communicationsdate': '2018-05-01',
            'communicationshour': '12:00:00',
            'processcode': '03',
            'messagetype': 'A1'
        }
        heading.feed(heading_fields)

        # A103
        a103 = a1_03.A103()

        a103_fields = {
            'comreferencenum': '000123456789',
            'comreferencenumanul': '1234',
            'titulartype': 'F',
            'nationality': 'ES',
            'documenttype': '01',
            'documentnum': 'ES11111111H',
            'annulmentreason': '002',
            'cups': 'ES1234000000000001JN',
            'reqdate': '2018-05-01',
            'reqhour': '13:00:00',
            'extrainfo': 'comentarios extras',
        }
        a103.feed(a103_fields)
        mensaje_a103_fields = {
            'heading': heading,
            'a103': a103,
        }
        mensaje_a103.feed(mensaje_a103_fields)
        mensaje_a103.build_tree()
        xml = str(mensaje_a103)
        assertXmlEqual(xml, self.xml_a103.read())


class test_A1_04(unittest.TestCase):

    def setUp(self):
        self.xml_a104 = open(get_data("a104.xml"), "rb")

    def tearDown(self):
        self.xml_a104.close()

    def test_create_a104(self):
        # MensajeA104
        mensaje_a104 = a1_04.MensajeA104()

        # Heading
        heading = a1_04.Heading()
        heading_fields = {
            'dispatchingcode': 'GML',
            'dispatchingcompany': '4321',
            'destinycompany': '1234',
            'communicationsdate': '2018-05-01',
            'communicationshour': '12:00:00',
            'processcode': '04',
            'messagetype': 'A1'
        }
        heading.feed(heading_fields)

        # A104
        a104 = a1_04.A104()

        a104_fields = {
            'comreferencenum': '000123456789',
            'reqdate': '2018-05-01',
            'reqhour': '12:00:00',
            'titulartype': 'F',
            'nationality': 'ES',
            'documenttype': '07',
            'documentnum': '11111111H',
            'cups': 'ES1234000000000001JN',
            'cancelreason': '04',
            'modeffectdate': '03',
            'reqcanceldate': '2018-03-08',
            'contactphonenumber': '555123456',
            'extrainfo': (
                'Información adicional con la ubicación '
                'del tesoro de Mary Read'
            )
        }

        a104.feed(a104_fields)

        mensaje_a104_fields = {
            'heading': heading,
            'a104': a104,
        }
        mensaje_a104.feed(mensaje_a104_fields)
        mensaje_a104.build_tree()
        xml = str(mensaje_a104)
        assertXmlEqual(xml, self.xml_a104.read())


class test_A1_48(unittest.TestCase):

    def setUp(self):
        self.xml_a148 = open(get_data("a148.xml"), "rb")
        self.xml_a2648 = open(get_data("a2648.xml"), "rb")

    def tearDown(self):
        self.xml_a148.close()
        self.xml_a2648.close()

    def test_create_a148(self):
        # A148
        mensaje = a1_48.MensajeA148()
        heading = a1_48.Heading()
        heading_fields = {
            'dispatchingcode': 'GML',
            'dispatchingcompany': '1234',
            'destinycompany': '4321',
            'communicationsdate': '2018-05-01',
            'communicationshour': '12:00:00',
            'processcode': '48',
            'messagetype': 'A1'
        }
        heading.feed(heading_fields)
        a148 = a1_48.A148()

        # claimer
        claimer = a1_48.claimer()

        # claimerid
        claimerid = a1_48.claimerid()
        claimerid_fields = {
            'claimerdocumenttype': '01',
            'claimerdocumentnum': 'ES00000000T',
        }
        claimerid.feed(claimerid_fields)


        # claimername
        claimername = a1_48.claimername()
        claimername_fields = {
            'claimerfirstname': 'gas',
            'claimerlastname': 'al',
            'claimersecondname': 'matalas',
        }
        claimername.feed(claimername_fields)


        # claimertelephone
        claimertelephone = a1_48.claimertelephone()
        claimertelephone_fields = {
            'claimerprefixtel1': '34',
            'claimertelephone1': '999888777',
        }
        claimertelephone.feed(claimertelephone_fields)

        claimer_fields = {
            'claimerid': claimerid,
            'claimername': claimername,
            'claimertelephone': claimertelephone,
            'claimeremail': 'gas@matalas',
        }
        claimer.feed(claimer_fields)

        # claimreference
        claimreference = a1_48.claimreference()
        # contact
        contact = a1_48.contact()
        # contacttelephone
        contacttelephone = a1_48.contacttelephone()
        contacttelephone_fields = {
            'telephoneprefix': '+34',
            'telephonenumber': '666555444',
        }
        contacttelephone.feed(contacttelephone_fields)
        contact_fields = {
            'contactname': 'mortdegana',
            'contacttelephone': contacttelephone,
            'contactemail': 'matalas@gas',
        }
        contact.feed(contact_fields)
        # incidentperiod
        incidentperiod = a1_48.incidentperiod()
        incidentperiod_fields = {
            'datefrom': '2018-09-21',
            'dateto': '2018-09-21',
        }
        incidentperiod.feed(incidentperiod_fields)
        # incidentlocation
        incidentlocation = a1_48.incidentlocation()
        incidentlocation_fields = {
            'incidentlocationdesc': 'calle pequeña',
            'incidentlocationprovince': '01',
            'incidentlocationcity': '000001',
            'incidentlocationcitysubdivision': '17079000503',
            'incidentlocationzipcode': '17888',
        }
        incidentlocation.feed(incidentlocation_fields)
        # reading
        reading = a1_48.reading()
        reading_fields = {
            'readingdate': '2018-09-21',
            'readingvalue': '4.89',
        }
        reading.feed(reading_fields)
        # incident
        incident = a1_48.incident()
        incident_fields = {
            'incidentdate': '2018-09-21',
        }
        incident.feed(incident_fields)
        # client
        client = a1_48.client()
        # document
        document = a1_48.document()
        document_fields = {
            'documenttype': '01',
            'documentnum': 'ES11111111T',
        }
        document.feed(document_fields)
        # name
        name = a1_48.cname()
        name_fields = {
            'firstname': 'nom',
            'familyname1': 'cognom',
            'familyname2': 'cognom 2',
        }
        name.feed(name_fields)
        # telephone
        telephone = a1_48.telephone()
        telephone_fields = {
            'telephoneprefix': '34',
            'telephonenumber': '999111222',
        }
        telephone.feed(telephone_fields)
        # clientAddress
        clientAddress = a1_48.clientAddress()
        clientAddress_fields = {
            'province': '01',
            'city': '000001',
            'zipcode': '16001',
            'streettype': 'ACCE',
            'street': 'inventat',
            'streetnumber': '4_ce',
            'portal': '5_TE2',
            'staircase': '5_mIh',
            'floor': '5_e6A',
            'door': '5_40T',
        }
        clientAddress.feed(clientAddress_fields)
        client_fields = {
            'document': document,
            'titulartype': 'F',
            'cname': name,
            'telephone': telephone,
            'email': 'a@a',
            'clientAddress': clientAddress,
        }
        client.feed(client_fields)
        claimreference_fields = {
            'wrongattentiontype': '01',
            'comreferencenum': '0000001',
            'targetclaimcomreferencenum': '9999998',
            'conceptcontract': '01',
            'conceptfacturation': '02',
            'contact': contact,
            'nnssexpedient': '45666666',
            'fraudrecordnum': '888888888',
            'incidentperiod': incidentperiod,
            'invoicenumber': 'F5555',
            'incidentlocation': incidentlocation,
            'reading': reading,
            'incident': incident,
            'client': client,
            'claimedcompensation': '520176666.24',
            'iban': 'ES0000000000000000000000000000000',
        }
        claimreference.feed(claimreference_fields)
        claimreferencelist = a1_48.claimreferencelist()
        claimreference_fields = {
            'claimreference_list': [claimreference],
        }
        claimreferencelist.feed(claimreference_fields)

        # Registerdoclist
        rd1 = a1_44.Registerdoc()
        registro_doc_fields = {
            'date': '2018-05-02',
            'doctype': 'CC',
            'url': 'http://www.gasalmatalas.com',
            'extrainfo': '404 page not found'
        }
        rd1.feed(registro_doc_fields)
        rd2 = a1_05.Registerdoc()
        registro_doc_fields = {
            'date': '2018-05-03',
            'doctype': '01',
            'url': 'http://www.gasalmatalas.com',
            'extrainfo': 'Comments'
        }
        rd2.feed(registro_doc_fields)
        registerdoclist = a1_48.Registerdoclist()
        registerdoclist_fields = {
            'registerdoclist': [rd1, rd2],
        }
        registerdoclist.feed(registerdoclist_fields)

        a148_fields = {
            'reqdate': '2018-05-01',
            'reqhour': '13:00:00',
            'comreferencenum': '000123456789',
            'claimertype': '01',
            'claimer': claimer,
            'claimtype': '01',
            'claimsubtype': '001',
            'originreference': 'AB999888',
            'claimreferencelist': claimreferencelist,
            'cups': 'ES1234000000000001JN',
            'legallimitdate': '2018-09-21',
            'priority': '1',
            'extrainfo': 'comentarios extra',
            'registerdoclist': registerdoclist,
        }
        a148.feed(a148_fields)
        mensaje_a148_fields = {
            'heading': heading,
            'a1': a148,
        }
        mensaje.feed(mensaje_a148_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_a148.read())

    def test_create_a2648(self):
        # A2648
        mensaje = a1_48.MensajeA2648()
        heading = a1_48.Heading()
        heading_fields = {
            'dispatchingcode': 'GML',
            'dispatchingcompany': '1234',
            'destinycompany': '4321',
            'communicationsdate': '2018-05-01',
            'communicationshour': '12:00:00',
            'processcode': '48',
            'messagetype': 'A26'
        }
        heading.feed(heading_fields)

        # A2648
        a2648 = a1_48.A2648()

        # claimreference
        claimreference = a1_48.claimreference()
        # contact
        contact = a1_48.contact()
        # contacttelephone
        contacttelephone = a1_48.contacttelephone()
        contacttelephone_fields = {
            'telephoneprefix': '+34',
            'telephonenumber': '666555444',
        }
        contacttelephone.feed(contacttelephone_fields)
        contact_fields = {
            'contactname': 'mortdegana',
            'contacttelephone': contacttelephone,
            'contactemail': 'matalas@gas',
        }
        contact.feed(contact_fields)
        # incidentperiod
        incidentperiod = a1_48.incidentperiod()
        incidentperiod_fields = {
            'datefrom': '2018-09-21',
            'dateto': '2018-09-21',
        }
        incidentperiod.feed(incidentperiod_fields)
        # incidentlocation
        incidentlocation = a1_48.incidentlocation()
        incidentlocation_fields = {
            'incidentlocationdesc': 'calle pequeña',
            'incidentlocationprovince': '01',
            'incidentlocationcity': '000001',
            'incidentlocationcitysubdivision': '17079000503',
            'incidentlocationzipcode': '17888',
        }
        incidentlocation.feed(incidentlocation_fields)
        # reading
        reading = a1_48.reading()
        reading_fields = {
            'readingdate': '2018-09-21',
            'readingvalue': '4.89',
        }
        reading.feed(reading_fields)
        # incident
        incident = a1_48.incident()
        incident_fields = {
            'incidentdate': '2018-09-21',
        }
        incident.feed(incident_fields)
        # client
        client = a1_48.client()
        # document
        document = a1_48.document()
        document_fields = {
            'documenttype': '01',
            'documentnum': 'ES11111111T',
        }
        document.feed(document_fields)
        # name
        name = a1_48.cname()
        name_fields = {
            'firstname': 'nom',
            'familyname1': 'cognom',
            'familyname2': 'cognom 2',
        }
        name.feed(name_fields)
        # telephone
        telephone = a1_48.telephone()
        telephone_fields = {
            'telephoneprefix': '34',
            'telephonenumber': '999111222',
        }
        telephone.feed(telephone_fields)
        # clientAddress
        clientAddress = a1_48.clientAddress()
        clientAddress_fields = {
            'province': '01',
            'city': '000001',
            'zipcode': '16001',
            'streettype': 'ACCE',
            'street': 'inventat',
            'streetnumber': '4_ce',
            'portal': '5_TE2',
            'staircase': '5_mIh',
            'floor': '5_e6A',
            'door': '5_40T',
        }
        clientAddress.feed(clientAddress_fields)
        client_fields = {
            'document': document,
            'titulartype': 'F',
            'cname': name,
            'telephone': telephone,
            'email': 'a@a',
            'clientAddress': clientAddress,
        }
        client.feed(client_fields)
        claimreference_fields = {
            'wrongattentiontype': '01',
            'comreferencenum': '0000001',
            'targetclaimcomreferencenum': '9999998',
            'conceptcontract': '01',
            'conceptfacturation': '02',
            'contact': contact,
            'nnssexpedient': '45666666',
            'fraudrecordnum': '888888888',
            'incidentperiod': incidentperiod,
            'invoicenumber': 'F5555',
            'incidentlocation': incidentlocation,
            'reading': reading,
            'incident': incident,
            'client': client,
            'claimedcompensation': '520176666.24',
            'iban': 'ES0000000000000000000000000000000',
        }
        claimreference.feed(claimreference_fields)
        claimreferencelist = a1_48.claimreferencelist()
        claimreference_fields = {
            'claimreference_list': [claimreference],
        }
        claimreferencelist.feed(claimreference_fields)

        # Registerdoclist
        rd1 = a1_44.Registerdoc()
        registro_doc_fields = {
            'date': '2018-05-02',
            'doctype': 'CC',
            'url': 'http://www.gasalmatalas.com',
            'extrainfo': '404 page not found'
        }
        rd1.feed(registro_doc_fields)
        rd2 = a1_05.Registerdoc()
        registro_doc_fields = {
            'date': '2018-05-03',
            'doctype': '01',
            'url': 'http://www.gasalmatalas.com',
            'extrainfo': 'Comments'
        }
        rd2.feed(registro_doc_fields)
        registerdoclist = a1_48.Registerdoclist()
        registerdoclist_fields = {
            'registerdoclist': [rd1, rd2],
        }
        registerdoclist.feed(registerdoclist_fields)

        # variableinf
        variableinf_list = []
        variableinf = a1_48.variableinf()
        variableinf_fields = {
            'moreinformationtype': '01',
            'description': 'desc',
            'variabletype': '01',
            'variablevalue': 'val',
        }
        variableinf.feed(variableinf_fields)
        variableinf_list.append(variableinf)

        variableinflist = a1_48.variableinflist()
        variableinflist.feed({'variableinf_list': variableinf_list})

        a2648_fields = {
            'reqdate': '2018-05-01',
            'reqhour': '13:00:00',
            'comreferencenum': '000123456789',
            'claimtype': '01',
            'claimsubtype': '001',
            'originreference': 'AB999888',
            'claimreferencelist': claimreferencelist,
            'cups': 'ES1234000000000001JN',
            'legallimitdate': '2018-09-21',
            'priority': '1',
            'extrainfo': 'comentarios extra',
            'registerdoclist': registerdoclist,
            'reqcode': '7777',
            'sequential': '01',
            'informationdate': '2018-09-24',
            'informationtype': '01',
            'variableinflist': variableinflist,
        }
        a2648.feed(a2648_fields)
        mensaje.feed({
            'heading': heading,
            'a26': a2648,
        })
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_a2648.read())


class test_A1_46(unittest.TestCase):

    def setUp(self):
        self.xml_a146 = open(get_data("a146.xml"), "rb")

    def tearDown(self):
        self.xml_a146.close()

    def test_create_a146(self):
        # A146
        mensaje = a1_46.MensajeA146()
        heading = a1_46.Heading()
        heading_fields = {
            'dispatchingcode': 'GML',
            'dispatchingcompany': '1234',
            'destinycompany': '4321',
            'communicationsdate': '2018-05-01',
            'communicationshour': '12:00:00',
            'processcode': '46',
            'messagetype': 'A1'
        }
        heading.feed(heading_fields)
        a146 = a1_46.A146()

        # Registerdoclist
        rd1 = a1_44.Registerdoc()
        registro_doc_fields = {
            'date': '2018-05-02',
            'doctype': 'CC',
            'url': 'http://www.gasalmatalas.com',
            'extrainfo': '404 page not found'
        }
        rd1.feed(registro_doc_fields)
        rd2 = a1_05.Registerdoc()
        registro_doc_fields = {
            'date': '2018-05-03',
            'doctype': '01',
            'url': 'http://www.gasalmatalas.com',
            'extrainfo': 'Comments'
        }
        rd2.feed(registro_doc_fields)
        registerdoclist = a1_46.Registerdoclist()
        registerdoclist_fields = {
            'registerdoclist': [rd1, rd2],
        }
        registerdoclist.feed(registerdoclist_fields)

        a146_fields = {
            'reqdate': '2018-05-01',
            'reqhour': '13:00:00',
            'comreferencenum': '000123456789',
            'comreferencenumdes': '999123456789',
            'annulmentreason': '102',
            'claimtype': '01',
            'claimsubtype': '001',
            'cups': 'ES1234000000000001JN',
            'operationtype': 'A20002',
            'extrainfo': 'comentarios extra',
            'registerdoclist': registerdoclist,
        }
        a146.feed(a146_fields)
        mensaje_a146_fields = {
            'heading': heading,
            'a146': a146,
        }
        mensaje.feed(mensaje_a146_fields)
        mensaje.build_tree()
        xml = str(mensaje)
        assertXmlEqual(xml, self.xml_a146.read())


class test_A1_38(unittest.TestCase):

    def setUp(self):
        self.xml_a138 = open(get_data("a138.xml"), "rb")
        self.xml_a2638 = open(get_data("a2638.xml"), "rb")

    def tearDown(self):
        self.xml_a138.close()
        self.xml_a2638.close()

    def test_create_a138(self):
        # Mensajea138
        mensaje_a138 = a1_38.MensajeA138()

        # Heading
        heading = a1_38.Heading()
        heading_fields = {
            'dispatchingcode': 'GML',
            'dispatchingcompany': '1234',
            'destinycompany': '4321',
            'communicationsdate': '2018-05-01',
            'communicationshour': '12:00:00',
            'processcode': '38',
            'messagetype': 'A1'
        }
        heading.feed(heading_fields)

        # a138
        a138 = a1_38.A138()

        # RegistrosDocumento
        registros_documento = a1_38.Registerdoclist()
        rd1 = a1_38.Registerdoc()
        registro_doc_fields = {
            'date': '2018-05-02',
            'doctype': 'CC',
            'url': 'http://www.gasalmatalas.com',
            'extrainfo': '404 page not found'
        }
        rd1.feed(registro_doc_fields)
        rd2 = a1_38.Registerdoc()
        registro_doc_fields = {
            'date': '2018-05-03',
            'doctype': '01',
            'url': 'http://www.gasalmatalas.com',
            'extrainfo': '404 page not found'
        }
        rd2.feed(registro_doc_fields)
        registros_documento.feed({
            'registerdoc_list': [rd1, rd2],
        })

        # ProductosDocumento
        productos_documento = a1_38.ProductList()
        p1 = a1_38.Product()
        producto_fields = {
            'producttype': '03',
            'producttolltype': 'R1',
            'productqd': 23.6,
            'productqa': 12345,
        }
        p1.feed(producto_fields)
        p2 = a1_42.Product()
        producto2_fields = {
            'producttype': '02',
            'producttolltype': 'R2',
            'productqd': 23.5,
            'productqa': 1234,
        }
        p2.feed(producto2_fields)

        productos_documento.feed({
            'product_list': [p1, p2],
        })

        a138_fields = {
            'comreferencenum': "12345",
            'reqdate': "2020-03-01",
            'reqhour': "08:00:00",
            'titulartype': "F",
            'nationality': "ES",
            'documenttype': "01",
            'documentnum': "11111111H",
            'firstname': "Gas",
            'familyname1': "Al",
            'familyname2': "Matalas",
            'telephone1': "999888777",
            'telephone2': "666555444",
            'fax': "111444555",
            'email': "gasalmatalas@atr",
            'language': "02",
            'province': "17",
            'city': "17001",
            'zipcode': "17002",
            'streettype': "ACCE",
            'street': "Carrer inventat",
            'streetnumber': "1",
            'portal': "2",
            'staircase': "3",
            'floor': "4",
            'door': "5",
            'regularaddress': "S",
            'provinceowner': "16",
            'cityowner': "17000",
            'zipcodeowner': "17001",
            'streettypeowner': "ACCE",
            'streetowner': "Carrer inventat 2",
            'streetnumberowner': "12",
            'portalowner': "22",
            'staircaseowner': "32",
            'floorowner': "42",
            'doorowner': "52",
            'cups': "ES1234000000000001JN",
            'reqqd': "10",
            'reqqh': "20",
            'reqestimatedqa': "30",
            'reqoutgoingpressure': "40",
            'gasusetype': "01",
            'tolltype': "R1",
            'counterproperty': "01",
            'aptransind': "S",
            'aptransnumber': "9999",
            'reig': "98",
            'designpower': "97",
            'iricertificatedate': "2020-01-01",
            'terminstexist': "S",
            'modeffectdate': "05",
            'reqactivationdate': "2020-02-01",
            'extrainfo': "EXTRA EXTRA! EL GAS NO TE SENTIT!",
            'productlist': productos_documento,
            'registerdoclist': registros_documento,
            'telemetering': 'N',
            'factmethod': '2',
            'gasstationtype': '00',
        }
        a138.feed(a138_fields)

        mensaje_a138_fields = {
            'heading': heading,
            'a138': a138,
        }
        mensaje_a138.feed(mensaje_a138_fields)
        mensaje_a138.build_tree()
        xml = str(mensaje_a138)
        assertXmlEqual(xml, self.xml_a138.read())

    def test_create_a2638(self):
        mensaje_a2638 = a1_38.MensajeA2638()

        heading = a1_38.Heading()
        heading_fields = {
            'dispatchingcode': 'GML',
            'dispatchingcompany': '1234',
            'destinycompany': '4321',
            'communicationsdate': '2018-05-01',
            'communicationshour': '12:00:00',
            'processcode': '38',
            'messagetype': 'A26'
        }
        heading.feed(heading_fields)

        contact = a1_38.contact()
        contact_fields = {
            'contactname': 'mortdegana',
            'contacttelephone1': '+34666555444',
            'contacttelephone2': '+34666555444',
            'contacttelephone3': '+34666555444',
            'contactemail': 'matalas@gas',
        }
        contact.feed(contact_fields)

        a2638 = a1_38.A2638()
        a2638_fields = {
            'reqcode': '7777',
            'cups': 'ES1234000000000001JN',
            'comreferencenum': '000123456789',
            'stateincidence': '01',
            'contact': contact,
            'extrainfo': 'comentarios extra',
        }
        a2638.feed(a2638_fields)

        mensaje_a2638_fields = {
            'heading': heading,
            'a2638': a2638,
        }
        mensaje_a2638.feed(mensaje_a2638_fields)
        mensaje_a2638.build_tree()
        xml = str(mensaje_a2638)

        assertXmlEqual(xml, self.xml_a2638.read())


class test_A1_49(unittest.TestCase):

    def setUp(self):
        self.xml_a149 = open(get_data("a149.xml"), "rb")

    def tearDown(self):
        self.xml_a149.close()

    def test_create_a149(self):
        # Mensajea149
        mensaje_a149 = a1_49.MensajeA149()

        # Heading
        heading = a1_49.Heading()
        heading_fields = {
            'dispatchingcode': 'GML',
            'dispatchingcompany': '1234',
            'destinycompany': '4321',
            'communicationsdate': '2018-05-01',
            'communicationshour': '12:00:00',
            'processcode': '49',
            'messagetype': 'A1'
        }
        heading.feed(heading_fields)

        # a149
        a149 = a1_49.A149()

        a149_fields = {
            'comreferencenum': '12345',
            'reqdate': "2020-03-01",
            'reqhour': "08:00:00",
            'cups': "ES1234000000000001JN",
            'comreferencenumdes': '123456789012',
            'tipodesistimiento': '01',
            'documenttype': '01',
            'documentnum': '11111111H',
            'titulartype': 'F',
            'extrainfo': 'EXTRA EXTRA! EL GAS NO TE SENTIT!'
        }
        a149.feed(a149_fields)

        mensaje_a149_fields = {
            'heading': heading,
            'a149': a149,
        }
        mensaje_a149.feed(mensaje_a149_fields)
        mensaje_a149.build_tree()
        xml = str(mensaje_a149)
        assertXmlEqual(xml, self.xml_a149.read())


class test_A20_36(unittest.TestCase):

    def setUp(self):
        self.xml_a2036 = open(get_data("a2036.xml"), "rb")

    def tearDown(self):
        self.xml_a2036.close()

    def test_create_a2036(self):
        # Mensajea2036
        mensaje_a2036 = a20_36.MensajeA2036()

        # Heading
        heading = a20_36.Heading()
        heading_fields = {
            'dispatchingcode': 'GML',
            'dispatchingcompany': '1234',
            'destinycompany': '4321',
            'communicationsdate': '2018-05-01',
            'communicationshour': '12:00:00',
            'processcode': '36',
            'messagetype': 'A20'
        }
        heading.feed(heading_fields)

        # a20
        a20 = a20_36.A20()

        a20_fields = {
            'reqdate': "2020-03-01",
            'reqhour': "08:00:00",
            'cups': "ES1234000000000001JN",
            'province': "17",
            'city': "17001",
            'zipcode': "17001",
            'streettype': "ACCE",
            'street': "Carrer inventat",
            'streetnumber': "1",
            'portal': "2",
            'staircase': "3",
            'floor': "4",
            'door': "5"
        }
        a20.feed(a20_fields)

        mensaje_a2036_fields = {
            'heading': heading,
            'a20': a20,
        }
        mensaje_a2036.feed(mensaje_a2036_fields)
        mensaje_a2036.build_tree()
        xml = str(mensaje_a2036)
        assertXmlEqual(xml, self.xml_a2036.read())


class test_A1_42(unittest.TestCase):

    def setUp(self):
        self.xml_a142 = open(get_data("a142.xml"), "rb")

    def tearDown(self):
        self.xml_a142.close()

    def test_create_a142(self):
        # MensajeA142
        mensaje_a142 = a1_42.MensajeA142()

        # Heading
        heading = a1_42.Heading()
        heading_fields = {
            'dispatchingcode': 'GML',
            'dispatchingcompany': '1234',
            'destinycompany': '4321',
            'communicationsdate': '2018-05-01',
            'communicationshour': '12:00:00',
            'processcode': '42',
            'messagetype': 'A1'
        }
        heading.feed(heading_fields)

        # A141
        a142 = a1_42.A142()

        # ProductosDocumento
        productos_documento = a1_42.ProductList()
        p1 = a1_42.Product()
        producto_fields = {
            'reqtype': '02',
            'productcode': '01010101323',
            'producttype': '03',
            'producttolltype': 'R1',
            'productqd': 123123.1,
            'productqa': 6263,
        }
        p1.feed(producto_fields)
        p2 = a1_42.Product()
        producto2_fields = {
            'reqtype': '03',
            'productcode': '51010101323',
            'producttype': '02',
            'producttolltype': 'R2',
            'productqd': 5555.1,
            'productqa': 2222,
        }
        p2.feed(producto2_fields)

        productos_documento.feed({
            'product_list': [p1, p2],
        })

        # RegistrosDocumento
        registros_documento = a1_42.Registerdoclist()
        rd1 = a1_42.Registerdoc()
        registro_doc_fields = {
            'date': '2018-05-02',
            'doctype': 'CC',
            'url': 'http://www.gasalmatalas.com',
            'extrainfo': '404 page not found'
        }
        rd1.feed(registro_doc_fields)
        rd2 = a1_42.Registerdoc()
        registro_doc_fields = {
            'date': '2018-05-03',
            'doctype': '01',
            'url': 'http://www.gasalmatalas.com',
            'extrainfo': '404 page not found'
        }
        rd2.feed(registro_doc_fields)
        registros_documento.feed({
            'registerdoc_list': [rd1, rd2],
        })

        cl = a1_42.Newclient()
        cl.feed({
            'newnationality': 'ES',
            'newdocumenttype': '01',
            'newdocumentnum': '4321',
            'newfirstname': 'Mi',
            'newfamilyname1': 'Pana',
            'newfamilyname2': 'Miguel',
            'newtitulartype': 'F',
            'newtelephone1': '123123123',
            'newtelephone2': '321321321',
            'newtelephone3': '231231231',
            'newemail': 'test@test.test',
            'newlanguage': '01',
        })

        st = a1_42.Street()
        st.feed({
            'streettype': 'C',
            'street_name': 'nou',
            'streetnumber': '3',
            'portal': '2',
            'staircase': '1',
            'floor': '1',
            'door': '2',
        })

        stps = a1_42.Street()
        stps.feed({
            'streettype': 'C',
            'street_name': 'nou',
            'streetnumber': '3',
            'portal': '2',
            'staircase': '1',
            'floor': '1',
            'door': '2',
        })

        adps = a1_42.AddressPS()
        adps.feed({
            'province': '17',
            'city': '0792',
            'zipcode': '17003',
            'street': stps,
        })

        ad = a1_42.Address()
        ad.feed({
            'province': '17',
            'city': '0792',
            'zipcode': '17003',
            'street': st,
        })

        no = a1_42.Newowner()
        no.feed({
            'newclient': cl,
            'newregularaddress': 'S',
            'typefiscaladdress': 'S',
            'addressPS': adps,
            'address': ad,
        })

        a142_fields = {
            'comreferencenum': '000123456789',
            'reqdate': '2018-05-01',
            'reqhour': '13:00:00',
            'titulartype': 'F',
            'nationality': 'ES',
            'documenttype': '01',
            'documentnum': '11111111H',
            'cups': 'ES1234000000000001JN',
            'modeffectdate': '05',
            'reqtransferdate': '2018-06-01',
            'updatereason': '01',
            'surrogacy': 'S',
            'newowner': no,
            'disconnectedserviceaccepted': 'N',
            'extrainfo': 'comentarios extras',
            'productlist': productos_documento,
            'registerdoclist': registros_documento,
        }
        a142.feed(a142_fields)

        mensaje_a142_fields = {
            'heading': heading,
            'a142': a142,
        }
        mensaje_a142.feed(mensaje_a142_fields)
        mensaje_a142.build_tree()
        xml = str(mensaje_a142)
        expected = self.xml_a142.read()
        assertXmlEqual(xml, expected)


class test_A25_42(unittest.TestCase):

    def setUp(self):
        self.xml_a2542 = open(get_data("a2542.xml"), "rb")

    def tearDown(self):
        self.xml_a2542.close()

    def test_create_a2542(self):
        # MensajeA2542
        mensaje_a2542 = a25_42.MensajeA2542()

        # Heading
        heading = a25_42.Heading()
        heading_fields = {
            'dispatchingcode': 'GML',
            'dispatchingcompany': '1234',
            'destinycompany': '4321',
            'communicationsdate': '2018-05-01',
            'communicationshour': '12:00:00',
            'processcode': '42',
            'messagetype': 'A25'
        }
        heading.feed(heading_fields)

        # A2541
        a2542 = a25_42.A2542()

        # DefectList
        defects = a25_42.Defectlist()
        d1 = a25_42.Defect()
        d1.feed({
            'code':'001',
            'description': 'Desc1',
        })
        d2 = a25_42.Defect()
        d2.feed({
            'code': '002',
            'description': 'Desc2',
        })
        defects.feed({
            'defectlist': [d1,d2],
        })

        a2542_fields = {
            'reqcode': '10_p62j9fh',
            'cups': '20alzDPKUDB5HhZDhn5X',
            'visitdate': '2020-03-13',
            'visithour': '14:26:35',
            'comreferencenum': '123456789',
            'informationtype': '002',
            'informationtypedesc': '0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001',
            'interventiondate': '2020-03-13',
            'interventionhourfrom': '14:26:35',
            'interventionhourto': '14:26:35',
            'visitnumber': '228',
            'operationnum': '40_tQzwG5OT6YTye1UiYVtoV3r9VymR5B',
            'extrainfo': '400_C9BEFQSmU4c7fJcqlXEYL79KyKwcZ9',
            'defectlist': defects,
        }
        a2542.feed(a2542_fields)

        mensaje_a2542_fields = {
            'heading': heading,
            'a2542': a2542,
        }
        mensaje_a2542.feed(mensaje_a2542_fields)
        mensaje_a2542.build_tree()
        xml = str(mensaje_a2542)
        assertXmlEqual(xml, self.xml_a2542.read())


class test_A1_43(unittest.TestCase):

    def setUp(self):
        self.xml_a143 = open(get_data("a143.xml"), "rb")

    def tearDown(self):
        self.xml_a143.close()

    def test_create_a143(self):
        # MensajeA142
        mensaje_a143 = a1_43.MensajeA143()

        # Heading
        heading = a1_43.Heading()
        heading_fields = {
            'dispatchingcode': 'GML',
            'dispatchingcompany': '1234',
            'destinycompany': '4321',
            'communicationsdate': '2018-05-01',
            'communicationshour': '12:00:00',
            'processcode': '43',
            'messagetype': 'A1'
        }
        heading.feed(heading_fields)

        # A143
        a143 = a1_43.A143()

        # ProductosDocumento
        productos_documento = a1_43.ProductList()
        p1 = a1_43.Product()
        producto_fields = {
            'reqtype': '02',
            'productcode': '01010101323',
            'producttype': '03',
            'producttolltype': 'R1',
            'productqd': 123123.1,
            'productqa': 6263,
        }
        p1.feed(producto_fields)
        p2 = a1_42.Product()
        producto2_fields = {
            'reqtype': '03',
            'productcode': '51010101323',
            'producttype': '02',
            'producttolltype': 'R2',
            'productqd': 5555.1,
            'productqa': 2222,
        }
        p2.feed(producto2_fields)

        productos_documento.feed({
            'product_list': [p1, p2],
        })

        # RegistrosDocumento
        registros_documento = a1_42.Registerdoclist()
        rd1 = a1_42.Registerdoc()
        registro_doc_fields = {
            'date': '2018-05-02',
            'doctype': 'CC',
            'url': 'http://www.gasalmatalas.com',
            'extrainfo': '404 page not found'
        }
        rd1.feed(registro_doc_fields)
        rd2 = a1_42.Registerdoc()
        registro_doc_fields = {
            'date': '2018-05-03',
            'doctype': '01',
            'url': 'http://www.gasalmatalas.com',
            'extrainfo': '404 page not found'
        }
        rd2.feed(registro_doc_fields)
        registros_documento.feed({
            'registerdoc_list': [rd1, rd2],
        })

        a143_fields = {
            'comreferencenum': '000123456789',
            'reqdate': '2018-05-01',
            'reqhour': '13:00:00',
            'titulartype': 'F',
            'nationality': 'ES',
            'documenttype': '01',
            'documentnum': '11111111H',
            'cups': 'ES1234000000000001JN',
            'modeffectdate': '05',
            'reqtransferdate': '2018-06-01',
            'productlist': productos_documento,
            'extrainfo': 'comentarios extras',
            'registerdoclist': registros_documento,
        }
        a143.feed(a143_fields)

        mensaje_a143_fields = {
            'heading': heading,
            'a143': a143,
        }
        mensaje_a143.feed(mensaje_a143_fields)
        mensaje_a143.build_tree()
        xml = str(mensaje_a143)
        assertXmlEqual(xml, self.xml_a143.read())

class test_A1_51(unittest.TestCase):

    def setUp(self):
        self.xml_a151 = open(get_data("a151.xml"), "rb")
        self.xml_a2651 = open(get_data("a2651.xml"), "rb")
        self.xml_a2951 = open(get_data("a2951.xml"), "rb")

    def tearDown(self):
        self.xml_a151.close()
        self.xml_a2651.close()
        self.xml_a2951.close()

    def test_create_a151(self):
        mensaje_a151 = a1_51.MensajeA151()

        heading = a1_51.Heading()
        heading_fields = {
            'dispatchingcode': 'GML',
            'dispatchingcompany': '1234',
            'destinycompany': '4321',
            'communicationsdate': '2018-05-01',
            'communicationshour': '12:00:00',
            'processcode': '51',
            'messagetype': 'A1'
        }
        heading.feed(heading_fields)

        a151 = a1_51.A151()
        a151_fields = {
            'comreferencenum': '000123456789',
            'reqdate': '2018-05-01',
            'reqhour': '13:00:00',
            'cups': 'ES1234000000000001JN',
            'solicitudreferencia': '123456',
            'tiporeposicion': '01',
            'documenttype': '01',
            'documentnum': 'ES11111111H',
            'titulartype': 'F',
            'extrainfo': 'comentarios extras'
        }
        a151.feed(a151_fields)

        mensaje_a151_fields = {
            'heading': heading,
            'a151': a151,
        }
        mensaje_a151.feed(mensaje_a151_fields)
        mensaje_a151.build_tree()
        xml = str(mensaje_a151)

        assertXmlEqual(xml, self.xml_a151.read())

    def test_create_a2951(self):
        mensaje_a2951 = a1_51.MensajeA2951()

        heading = a1_51.Heading()
        heading_fields = {
            'dispatchingcode': 'GML',
            'dispatchingcompany': '1234',
            'destinycompany': '4321',
            'communicationsdate': '2018-05-01',
            'communicationshour': '12:00:00',
            'processcode': '51',
            'messagetype': 'A29'
        }
        heading.feed(heading_fields)

        a2951 = a1_51.A2951()
        a2951_fields = {
            'reqcode': '0123456789',
            'reqdate': '2018-05-01',
            'reqhour': '12:00:00',
            'responsedate': '2018-05-01',
            'responsehour': '13:00:00',
            'cups': 'ES1234000000000001JN',
            'result': '01',
            'resultreason': 'R32',
            'extrainfo': 'Coments'
        }
        a2951.feed(a2951_fields)

        mensaje_a2951_fields = {
            'heading': heading,
            'a2951': a2951,
        }
        mensaje_a2951.feed(mensaje_a2951_fields)
        mensaje_a2951.build_tree()
        xml = str(mensaje_a2951)

        assertXmlEqual(xml, self.xml_a2951.read())

    def test_create_a2651(self):
        mensaje_a2651 = a1_51.MensajeA2651()

        heading = a1_51.Heading()
        heading_fields = {
            'dispatchingcode': 'GML',
            'dispatchingcompany': '1234',
            'destinycompany': '4321',
            'communicationsdate': '2018-05-01',
            'communicationshour': '12:00:00',
            'processcode': '51',
            'messagetype': 'A26'
        }
        heading.feed(heading_fields)

        contact = a1_51.contact()
        contact_fields = {
            'contactname': 'mortdegana',
            'contacttelephone1': '+34666555444',
            'contacttelephone2': '+34666555444',
            'contacttelephone3': '+34666555444',
            'contactemail': 'matalas@gas',
        }
        contact.feed(contact_fields)

        a2651 = a1_51.A2651()
        a2651_fields = {
            'reqcode': '7777',
            'cups': 'ES1234000000000001JN',
            'comreferencenum': '000123456789',
            'stateincidence': '01',
            'contact': contact,
            'extrainfo': 'comentarios extra',
        }
        a2651.feed(a2651_fields)

        mensaje_a2651_fields = {
            'heading': heading,
            'a2651': a2651,
        }
        mensaje_a2651.feed(mensaje_a2651_fields)
        mensaje_a2651.build_tree()
        xml = str(mensaje_a2651)

        assertXmlEqual(xml, self.xml_a2651.read())