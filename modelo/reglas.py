"""
reglas.py
=========
Reglas de negocio puras del sistema (sin ventanas ni base de datos).

Se separan de los controladores para poder probarlas de forma directa con
pruebas unitarias (unittest) y para tener un unico lugar donde cambiar los
valores de las multas y castigos.
"""

from datetime import datetime

# multa en pesos mexicanos por cada dia (o fraccion) de retraso, por libro
MULTA_POR_DIA = 20.0

# si el retraso es MAYOR a estos dias, el lector queda bloqueado
DIAS_RETRASO_PARA_CASTIGO = 2

# dias que dura el bloqueo del lector
DIAS_DE_CASTIGO = 7

# horas extra que se suman a la fecha limite de cada prestamo
HORAS_DE_TOLERANCIA = 5

# formato de fecha y hora que se guarda en la base de datos
FORMATO_FECHA_HORA = "%Y-%m-%d %H:%M:%S"


def calcular_retraso_y_multa(fecha_limite, ahora=None):
    """
    Calcula el retraso de una devolucion.

    fecha_limite: datetime limite de entrega (ya incluye la tolerancia).
    ahora: datetime de la devolucion (si no se indica se usa la hora actual).

    Regresa una tupla (dias_retraso, multa, aplicar_castigo):
      - dias_retraso: dias completos de retraso (cualquier fraccion cuenta
        como un dia mas).
      - multa: dias_retraso * MULTA_POR_DIA.
      - aplicar_castigo: True si el retraso supera DIAS_RETRASO_PARA_CASTIGO.
    """
    if ahora is None:
        ahora = datetime.now()

    # entrega a tiempo
    if ahora <= fecha_limite:
        return 0, 0.0, False

    diferencia = ahora - fecha_limite

    # dias completos de retraso
    dias_retraso = diferencia.days

    # cualquier fraccion extra cuenta como un dia mas
    if diferencia.seconds > 0 or diferencia.microseconds > 0:
        dias_retraso += 1

    multa = dias_retraso * MULTA_POR_DIA
    aplicar_castigo = dias_retraso > DIAS_RETRASO_PARA_CASTIGO

    return dias_retraso, multa, aplicar_castigo
