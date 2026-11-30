"""
utilidades.py
=============
Herramientas comunes para la suite de pruebas (unittest).

Cada prueba trabaja con una base de datos y una carpeta de imagenes
TEMPORALES, asi nunca se modifica la biblioteca.db real del proyecto.

Las pruebas que necesitan ventanas (PyQt6) usan la plataforma "offscreen"
de Qt (no abren ventanas visibles) y se omiten solas si PyQt6 no esta
instalado.
"""

import os
import sqlite3
import sys
import tempfile
import unittest
from datetime import datetime, timedelta
from unittest.mock import MagicMock

# carpeta raiz del proyecto (un nivel arriba de tests/)
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if RAIZ not in sys.path:
    sys.path.insert(0, RAIZ)

# Qt sin ventanas visibles (debe definirse antes de crear QApplication)
os.environ["QT_QPA_PLATFORM"] = "offscreen"

import rutas
import database.conexion as conexion
import modelo.modelos as modelos

try:
    from PyQt6.QtWidgets import QApplication
    HAY_PYQT = True
except ImportError:  # pragma: no cover
    QApplication = None
    HAY_PYQT = False

# decorador para omitir pruebas que necesitan PyQt6
requiere_pyqt = unittest.skipUnless(HAY_PYQT, "PyQt6 no esta instalado")

FORMATO = "%Y-%m-%d %H:%M:%S"


_app = None


def obtener_app():
    """Regresa la QApplication unica de las pruebas (la crea si no existe)."""
    global _app
    if QApplication.instance() is None:
        # se guarda la referencia para que Python no la destruya
        _app = QApplication([])
    return QApplication.instance()


def silenciar_vista(controlador):
    """
    Sustituye vista.mostrar_mensaje por un mock para que las pruebas no
    abran cuadros de dialogo. Regresa el mock para revisar sus llamadas.
    """
    mensajes = MagicMock()
    controlador.vista.mostrar_mensaje = mensajes
    return mensajes


def texto_de_mensajes(mensajes):
    """Junta en minusculas y sin tildes todo lo que se mostro en los avisos."""
    import unicodedata
    partes = []
    for llamada in mensajes.call_args_list:
        partes.extend(str(argumento) for argumento in llamada.args)
    unido = " | ".join(partes)
    sin_tildes = "".join(
        c for c in unicodedata.normalize("NFD", unido)
        if unicodedata.category(c) != "Mn"
    )
    return sin_tildes.lower()


class BaseDatosTemporal(unittest.TestCase):
    """
    Clase base: crea una base de datos SQLite nueva (con los datos iniciales)
    y una carpeta de imagenes vacia para cada prueba, y las borra al terminar.
    """

    def setUp(self):
        self._temporal = tempfile.TemporaryDirectory()
        self.carpeta = self._temporal.name
        self.ruta_db = os.path.join(self.carpeta, "biblioteca_prueba.db")
        self.ruta_imagenes = os.path.join(self.carpeta, "imagenes")

        # se guardan los valores reales para restaurarlos al final
        self._originales = (
            conexion.ruta_db,
            modelos.ruta_db,
            rutas.RUTA_DB,
            rutas.RUTA_IMAGENES,
        )

        # se redirige todo a la carpeta temporal
        conexion.ruta_db = self.ruta_db
        modelos.ruta_db = self.ruta_db
        rutas.RUTA_DB = self.ruta_db
        rutas.RUTA_IMAGENES = self.ruta_imagenes

        conexion.conectar()

        self.modelo_libros = modelos.ModeloLibros()
        self.modelo_lectores = modelos.ModeloLectores()
        self.modelo_prestamos = modelos.ModeloPrestamos()
        self.modelo_ubicaciones = modelos.ModeloUbicaciones()
        self.modelo_etiquetas = modelos.ModeloEtiquetas()

    def tearDown(self):
        (
            conexion.ruta_db,
            modelos.ruta_db,
            rutas.RUTA_DB,
            rutas.RUTA_IMAGENES,
        ) = self._originales
        self._temporal.cleanup()

    # ---------- acceso directo a la base temporal ----------

    def consultar(self, sql, parametros=()):
        """Ejecuta un SELECT y regresa todas las filas."""
        con = sqlite3.connect(self.ruta_db)
        try:
            return con.execute(sql, parametros).fetchall()
        finally:
            con.close()

    def consultar_uno(self, sql, parametros=()):
        """Ejecuta un SELECT y regresa la primera fila (o None)."""
        filas = self.consultar(sql, parametros)
        return filas[0] if filas else None

    def ejecutar(self, sql, parametros=()):
        """Ejecuta un INSERT / UPDATE / DELETE directo en la base temporal."""
        con = sqlite3.connect(self.ruta_db)
        try:
            con.execute(sql, parametros)
            con.commit()
        finally:
            con.close()

    # ---------- datos de ejemplo ----------

    def crear_libro(self, codigo, titulo=None, cantidad=1, etiquetas="", id_ubicacion=1):
        """Da de alta un libro y regresa su id_libro."""
        self.modelo_libros.anadir_libro(
            titulo or f"LIBRO {codigo}", codigo, id_ubicacion, cantidad, 100, "AUTOR PRUEBA", etiquetas
        )
        return self.consultar_uno("SELECT id_libro FROM Libros WHERE codigo = ?", (codigo,))[0]

    def crear_lector(self, identificacion, nombre="LECTOR PRUEBA", tipo="escuela",
                     carrera="INGENIERIA", telefono="3312345678"):
        """Da de alta un lector y regresa su id_lector."""
        self.modelo_lectores.anadir_lector(tipo, identificacion, nombre, carrera, telefono)
        return self.consultar_uno(
            "SELECT id_lector FROM Lectores WHERE identificacion = ?", (identificacion,)
        )[0]

    def prestar(self, id_lector, ids_libros, dias=5):
        """Registra un prestamo con los libros indicados."""
        self.modelo_prestamos.registrar_prestamo(id_lector, [(i, dias) for i in ids_libros])

    def obtener_libro(self, id_libro):
        return self.modelo_libros.obtener_libro_por_id(id_libro)

    def ajustar_limite(self, id_detalle, fecha_limite):
        """Cambia la fecha limite de un prestamo (para simular retrasos)."""
        self.ejecutar(
            "UPDATE Detalle_Prestamos SET fecha_hora_limite = ? WHERE id_detalle = ?",
            (fecha_limite.strftime(FORMATO), id_detalle),
        )


def hoy_mas(dias):
    """Fecha (YYYY-MM-DD) de hoy sumando los dias indicados."""
    return (datetime.now() + timedelta(days=dias)).strftime("%Y-%m-%d")
