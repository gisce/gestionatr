# -*- coding: utf-8 -*-
from __future__ import absolute_import, unicode_literals
from libcomxml.core import XmlModel, XmlField
from gestionatr.output.messages.base import Cabecera, rep_decimal
from gestionatr.output.messages.sw_f1 import (
    PeriodoCCH, Periodo, EnergiaActiva, Expediente, InformacionAlConsumidor, Autoconsumo, Medidas,
    JustificacionRectificacion, InteresesPorRectificacion, ProrrateoRegularizacion)


class MensajeSaldoLecturasFacturacion(XmlModel):

    _sort_order = ('mensaje', 'cabecera', 'datos', 'energia_activa', 'autoconsumo', 'medidas',
                   'informacion_consumidor', 'justificacion_rectificacion',
                   'intereses_por_rectificacion', 'prorrateo_regularizacion')

    def __init__(self):
        self.mensaje = XmlField('MensajeSaldoLecturasFacturacion',
                                attributes={'xmlns': 'http://localhost/elegibilidad'})
        self.cabecera = Cabecera()
        self.datos = Datos()
        self.energia_activa = EnergiaActiva()
        self.autoconsumo = Autoconsumo()
        self.medidas = Medidas()
        self.informacion_consumidor = InformacionAlConsumidor()
        self.justificacion_rectificacion = JustificacionRectificacion()
        self.intereses_por_rectificacion = InteresesPorRectificacion()
        self.prorrateo_regularizacion = ProrrateoRegularizacion()
        super(MensajeSaldoLecturasFacturacion, self).__init__('MensajeSaldoLecturasFacturacion', 'mensaje')


class Cabecera(Cabecera):

    _sort_order = ('cabecera', 'codigo_ree_empresa_emisora', 'codigo_ree_empresa_destino',
                   'codigo_del_proceso', 'codigo_del_paso', 'codigo_de_solicitud',
                   'secuencial_de_solicitud', 'fecha', 'cups', 'recibo', 'codigo_fiscal_factura',
                   'factura_dispuesta_al_pago', 'tipo_factura', 'motivo_facturacion',
                   'codigo_factura_rectificada_anulada', 'expediente')

    def __init__(self):
        super(Cabecera, self).__init__()
        self.recibo = XmlField('Recibo')
        self.codigo_fiscal_factura = XmlField('CodigoFiscalFactura')
        self.factura_dispuesta_al_pago = XmlField('FacturaDispuestaAlPago')
        self.tipo_factura = XmlField('TipoFactura')
        self.motivo_facturacion = XmlField('MotivoFacturacion')
        self.codigo_factura_rectificada_anulada = XmlField('CodigoFacturaRectificadaAnulada')
        self.expediente = Expediente()


class Datos(XmlModel):

    _sort_order = ('datos', 'tipo_cups', 'marca_medida_con_perdidas', 'vas_trafo',
                   'porcentaje_perdidas', 'indicativo_curva_carga', 'periodo_cch',
                   'periodo', 'tipo_pm')

    def __init__(self):
        self.datos = XmlField('Datos')
        self.tipo_cups = XmlField('TipoCUPS')
        self.marca_medida_con_perdidas = XmlField('MarcaMedidaConPerdidas')
        self.vas_trafo = XmlField('VAsTrafo')
        self.porcentaje_perdidas = XmlField('PorcentajePerdidas')
        self.indicativo_curva_carga = XmlField('IndicativoCurvaCarga')
        self.periodo_cch = PeriodoCCH()
        self.periodo = Periodo()
        self.tipo_pm = XmlField('TipoPM')
        super(Datos, self).__init__('Datos', 'datos')
