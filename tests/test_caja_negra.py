"""
test_caja_negra.py
==================
Pruebas unitarias de CAJA NEGRA (CN-01 a CN-14).

Revisan el comportamiento visible del sistema segun los requisitos
(RF y RNF): que entra, que sale y que avisos se muestran, usando valores
normales y valores limite. No dependen de como esta escrito el codigo.

Ejecutar desde la carpeta del proyecto con:
    python -m unittest discover -s tests -v
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import textwrap
import time
import unittest
from datetime import datetime, timedelta
from unittest.mock import MagicMock, patch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from utilidades import (  # noqa: E402
    BaseDatosTemporal, FORMATO, RAIZ, hoy_mas, requiere_pyqt, obtener_app,
    silenciar_vista, texto_de_mensajes,
)

import rutas  # noqa: E402
from modelo.modelos import ModeloLogin  # noqa: E402
from modelo.reglas import calcular_retraso_y_multa  # noqa: E402


class PruebasCajaNegra(BaseDatosTemporal):

    # ------------------------------------------------------------------
    # ayudas para las pruebas con pantallas (PyQt6 sin ventanas visibles)
    # ------------------------------------------------------------------
    def crear_principal(self):
        obtener_app()
        from controlador.principal_controlador import ControladorPrincipal
        return ControladorPrincipal()

    def alta_de_libro_por_pantalla(self, codigo, titulo="LIBRO NUEVO", creador="AUTOR"):
        """Llena el formulario 'anadir libro' y pulsa guardar."""
        obtener_app()
        from controlador.anadir_libro_controlador import ControladorAnadirLibro
        controlador = ControladorAnadirLibro(MagicMock())
        mensajes = silenciar_vista(controlador)
        controlador.vista.entrada_titulo.setText(titulo)
        controlador.vista.entrada_codigo.setText(codigo)
        controlador.vista.entrada_creador.setText(creador)
        controlador.guardar_libro()
        return controlador, mensajes

    def alta_de_lector_por_pantalla(self, tipo, identificacion, nombre, carrera, telefono):
        """Llena el formulario 'anadir usuario' y pulsa guardar."""
        obtener_app()
        from controlador.anadir_usuario_controlador import ControladorAnadirUsuario
        controlador = ControladorAnadirUsuario()
        mensajes = silenciar_vista(controlador)
        controlador.vista.combo_tipo.setCurrentText(tipo)
        controlador.vista.entrada_identificacion.setText(identificacion)
        controlador.vista.entrada_nombre.setText(nombre)
        controlador.vista.entrada_carrera.setText(carrera)
        controlador.vista.entrada_telefono.setText(telefono)
        controlador.guardar_usuario()
        return controlador, mensajes

    def total_lectores(self):
        return self.consultar_uno("SELECT COUNT(*) FROM Lectores")[0]

    # ------------------------------------------------------------------
    # CN-01  Inicio de sesion (RF-01)
    # ------------------------------------------------------------------
    def test_CN01_a_credenciales_en_el_modelo(self):
        """CN-01 login: solo admin / 1234 es aceptado"""
        modelo = ModeloLogin()
        self.assertIsNotNone(modelo.verificar_usuario("admin", "1234"))
        self.assertEqual(modelo.verificar_usuario("admin", "1234")[1], "admin")
        self.assertIsNone(modelo.verificar_usuario("admin", "equivocada"))
        self.assertIsNone(modelo.verificar_usuario("noexiste", "1234"))
        self.assertIsNone(modelo.verificar_usuario("", ""))

    @requiere_pyqt
    def test_CN01_b_pantalla_de_login(self):
        """CN-01 login: la pantalla avisa en campos vacios y claves malas"""
        obtener_app()
        from controlador.login_controlador import ControladorLogin
        login = ControladorLogin()
        mensajes = silenciar_vista(login)

        # campos vacios
        login.verificar_ingreso()
        self.assertIn("llena todos los campos", texto_de_mensajes(mensajes))
        self.assertIsNone(login.controlador_principal)

        # contrasena incorrecta
        mensajes.reset_mock()
        login.vista.entrada_usuario.setText("admin")
        login.vista.entrada_contrasena.setText("mal")
        login.verificar_ingreso()
        self.assertIn("incorrectos", texto_de_mensajes(mensajes))
        self.assertIsNone(login.controlador_principal)

        # datos correctos (tambien funciona con la tecla Enter)
        login.vista.entrada_contrasena.setText("1234")
        login.vista.entrada_contrasena.returnPressed.emit()
        self.assertIsNotNone(login.controlador_principal)

        # cerrar sesion vuelve a abrir la ventana de login sin cerrar la aplicacion
        principal = login.controlador_principal
        principal.abrir_ubicaciones()
        principal.vista.boton_cerrar_sesion.click()
        self.assertIsNotNone(principal.ventana_login)
        self.assertTrue(principal.vista.cerrando_sesion)
        self.assertEqual(principal._ventanas_secundarias, [])

    # ------------------------------------------------------------------
    # CN-02  Catalogo (RF-02, RNF-07)
    # ------------------------------------------------------------------
    def test_CN02_a_listado_del_catalogo(self):
        """CN-02 catalogo: se listan los 3 libros con sus datos"""
        self.crear_libro("CAT-1", "LIBRO UNO", cantidad=2, etiquetas="#CIENCIA")
        self.crear_libro("CAT-2", "LIBRO DOS")
        self.crear_libro("CAT-3", "LIBRO TRES")

        libros = self.modelo_libros.obtener_todos_los_libros()
        self.assertEqual(len(libros), 3)
        primero = libros[0]
        # (id, titulo, codigo, ubicacion, total, disponibles, paginas, autor, etiquetas)
        self.assertEqual(primero[1:3], ("LIBRO UNO", "CAT-1"))
        self.assertEqual((primero[4], primero[5]), (2, 2))
        self.assertEqual(primero[7], "AUTOR PRUEBA")
        self.assertEqual(primero[8], "#CIENCIA")

    @requiere_pyqt
    def test_CN02_b_cuadricula_de_la_pantalla_principal(self):
        """CN-02 catalogo: la cuadricula se adapta al ancho sin deformar las tarjetas"""
        for i in range(1, 10):
            self.crear_libro(f"CAT-{i}")
        principal = self.crear_principal()
        self.assertEqual(principal.vista.cuadricula_libros.count(), 9)

        # al cambiar el ancho de la ventana cambian las columnas, pero no el tamano del libro
        principal.vista.show()
        principal.vista.resize(760, 600)
        obtener_app().processEvents()
        cols_compacto = principal._columnas_actuales

        principal.vista.resize(1920, 1080)
        obtener_app().processEvents()
        cols_amplio = principal._columnas_actuales

        self.assertGreater(cols_amplio, cols_compacto)
        for tarjeta in principal._tarjetas_actuales:
            self.assertEqual(
                (tarjeta.width(), tarjeta.height()),
                (principal.ANCHO_TARJETA, principal.ALTO_TARJETA),
            )

    # ------------------------------------------------------------------
    # CN-03  Busqueda y recomendaciones (RF-03, RNF-07)
    # ------------------------------------------------------------------
    def test_CN03_busqueda_y_sugerencias(self):
        """CN-03 busqueda: titulo, codigo, #etiqueta y texto inexistente"""
        self.crear_libro("FIS-01", "FISICA BASICA", etiquetas="#CIENCIA")
        self.crear_libro("QUI-01", "QUIMICA", etiquetas="#CIENCIA")
        self.crear_libro("DRA-01", "DRACULA", etiquetas="#TERROR")

        # por parte del titulo: primero el directo, despues el sugerido
        titulos = [l[1] for l in self.modelo_libros.buscar_libros("FISICA")]
        self.assertEqual(titulos, ["FISICA BASICA", "QUIMICA"])

        # por codigo exacto: solo ese libro (no hay mas con #TERROR)
        titulos = [l[1] for l in self.modelo_libros.buscar_libros("DRA-01")]
        self.assertEqual(titulos, ["DRACULA"])

        # por etiqueta
        titulos = sorted(l[1] for l in self.modelo_libros.buscar_libros("#CIENCIA"))
        self.assertEqual(titulos, ["FISICA BASICA", "QUIMICA"])

        # texto que no existe
        self.assertEqual(self.modelo_libros.buscar_libros("XYZ_INEXISTENTE"), [])

        # RNF-07: con 1000 libros la busqueda sigue siendo agil
        import sqlite3
        con = sqlite3.connect(self.ruta_db)
        con.executemany(
            "INSERT INTO Libros (titulo, codigo, cantidad_total, cantidad_disponible, etiquetas) VALUES (?, ?, 1, 1, ?)",
            [(f"TITULO {i}", f"MASIVO-{i}", "#CIENCIA" if i % 2 else "#ROMANCE") for i in range(1000)],
        )
        con.commit()
        con.close()
        inicio = time.time()
        resultado = self.modelo_libros.buscar_libros("TITULO 99")
        self.assertGreater(len(resultado), 0)
        self.assertLess(time.time() - inicio, 1.0)

    # ------------------------------------------------------------------
    # CN-04  Alta de libros (RF-04)
    # ------------------------------------------------------------------
    def test_CN04_a_codigo_repetido_en_el_modelo(self):
        """CN-04 alta de libros: el modelo rechaza codigos repetidos"""
        import sqlite3
        self.crear_libro("REP-1")
        with self.assertRaises(sqlite3.IntegrityError):
            self.crear_libro("REP-1")
        self.assertEqual(self.consultar_uno("SELECT COUNT(*) FROM Libros")[0], 1)

    @requiere_pyqt
    def test_CN04_b_formulario_de_alta(self):
        """CN-04 alta de libros: valido, repetido y con simbolos prohibidos"""
        # libro valido
        _, mensajes = self.alta_de_libro_por_pantalla("NUE-01", "mi libro")
        self.assertIn("guardado con exito", texto_de_mensajes(mensajes))
        guardado = self.consultar_uno("SELECT titulo, codigo FROM Libros WHERE codigo = 'NUE-01'")
        self.assertEqual(guardado, ("MI LIBRO", "NUE-01"), "debe guardarse en mayusculas")

        # codigo repetido
        _, mensajes = self.alta_de_libro_por_pantalla("NUE-01", "otro libro")
        self.assertIn("ya existe un libro", texto_de_mensajes(mensajes))

        # simbolos prohibidos en el codigo
        for codigo in ("LIB/01", "A:B", "X*Y", 'C"D', "P|Q"):
            with self.subTest(codigo=codigo):
                _, mensajes = self.alta_de_libro_por_pantalla(codigo)
                self.assertIn("caracteres especiales", texto_de_mensajes(mensajes))

        # faltan datos obligatorios
        _, mensajes = self.alta_de_libro_por_pantalla("VAC-01", titulo="")
        self.assertIn("llena los datos", texto_de_mensajes(mensajes))

        self.assertEqual(self.consultar_uno("SELECT COUNT(*) FROM Libros")[0], 1)

    # ------------------------------------------------------------------
    # CN-05  Edicion de libros con copias prestadas (RF-05)
    # ------------------------------------------------------------------
    def test_CN05_a_limites_de_cantidad_en_el_modelo(self):
        """CN-05 edicion: total 2 y 4 permitidos, total 1 rechazado"""
        id_libro = self.crear_libro("ED-01", cantidad=4)
        id_lector = self.crear_lector("5001")
        self.prestar(id_lector, [id_libro])
        self.prestar(id_lector, [id_libro])  # 2 copias prestadas

        def editar(cantidad):
            libro = self.obtener_libro(id_libro)
            self.modelo_libros.actualizar_libro(id_libro, libro[1], libro[2], libro[3], cantidad, libro[6], libro[7], libro[8])
            return self.obtener_libro(id_libro)

        self.assertEqual(editar(2)[4:6], (2, 0))   # limite valido
        self.assertEqual(editar(4)[4:6], (4, 2))   # valido
        with self.assertRaises(ValueError):
            editar(1)                              # limite invalido
        self.assertEqual(self.obtener_libro(id_libro)[4:6], (4, 2))

    @requiere_pyqt
    def test_CN05_b_pantalla_de_edicion(self):
        """CN-05 edicion: la pantalla avisa si el total es menor a los prestados"""
        obtener_app()
        from controlador.anadir_libro_controlador import ControladorAnadirLibro
        id_libro = self.crear_libro("ED-02", cantidad=3)
        id_lector = self.crear_lector("5002")
        self.prestar(id_lector, [id_libro])
        self.prestar(id_lector, [id_libro])

        controlador = ControladorAnadirLibro(MagicMock(), self.obtener_libro(id_libro))
        mensajes = silenciar_vista(controlador)
        controlador.vista.entrada_cantidad.setValue(1)
        controlador.guardar_libro()
        self.assertIn("copias prestadas", texto_de_mensajes(mensajes))
        self.assertEqual(self.obtener_libro(id_libro)[4], 3)

        # el codigo no se puede cambiar al editar y se pueden limpiar las etiquetas
        self.assertFalse(controlador.vista.entrada_codigo.isEnabled())
        controlador.agregar_etiqueta_existente()
        self.assertGreater(len(controlador.lista_etiquetas_libro), 0)
        controlador.vista.boton_limpiar_etiquetas.click()
        self.assertEqual(controlador.lista_etiquetas_libro, [])

    # ------------------------------------------------------------------
    # CN-06  Eliminacion de libros (RF-05)
    # ------------------------------------------------------------------
    def test_CN06_a_eliminacion_en_el_modelo(self):
        """CN-06 eliminar: no se borra el prestado, si el libre"""
        prestado = self.crear_libro("EL-01")
        libre = self.crear_libro("EL-02")
        self.prestar(self.crear_lector("6001"), [prestado])

        self.assertFalse(self.modelo_libros.eliminar_libro(prestado))
        self.assertTrue(self.modelo_libros.eliminar_libro(libre))
        self.assertIsNotNone(self.obtener_libro(prestado))
        self.assertIsNone(self.obtener_libro(libre))

    @requiere_pyqt
    def test_CN06_b_pantalla_de_detalles(self):
        """CN-06 eliminar: desde la ficha se borra el libro libre y su portada"""
        obtener_app()
        import controlador.detalles_libro_controlador as modulo
        from PyQt6.QtGui import QImage

        prestado = self.crear_libro("EL-03")
        libre = self.crear_libro("EL-04")
        self.prestar(self.crear_lector("6002"), [prestado])

        # portada real para el libro libre
        os.makedirs(os.path.join(self.carpeta, "origen"))
        imagen = os.path.join(self.carpeta, "origen", "portada.png")
        QImage(8, 8, QImage.Format.Format_RGB32).save(imagen, "PNG")
        rutas.guardar_portada(imagen, "EL-04")
        rutas.guardar_portada(imagen, "EL-03")

        principal = MagicMock()
        with patch.object(modulo, "QMessageBox") as caja_falsa:
            caja_falsa.return_value.exec.return_value = 1  # el usuario pulsa "si"

            ficha = modulo.ControladorDetallesLibro(self.obtener_libro(prestado), principal)
            ficha.eliminar_libro_sistema()
            self.assertIsNotNone(self.obtener_libro(prestado), "no debe borrarse un libro prestado")
            self.assertIsNotNone(rutas.buscar_portada("EL-03"))

            ficha = modulo.ControladorDetallesLibro(self.obtener_libro(libre), principal)
            ficha.eliminar_libro_sistema()
            self.assertIsNone(self.obtener_libro(libre))
            self.assertIsNone(rutas.buscar_portada("EL-04"))
            principal.quitar_del_carrito.assert_called_with(libre)

    # ------------------------------------------------------------------
    # CN-07  Alta de lectores (RF-06)
    # ------------------------------------------------------------------
    @requiere_pyqt
    def test_CN07_registro_de_lectores(self):
        """CN-07 lectores: validaciones de tipo, nombre, telefono y unicidad"""
        # estudiante valido
        _, mensajes = self.alta_de_lector_por_pantalla("escuela", "220409428", "jonathan arreola", "ingenieria", "3312345678")
        self.assertIn("guardado con exito", texto_de_mensajes(mensajes))
        self.assertEqual(
            self.consultar_uno("SELECT tipo_registro, nombre_completo, carrera_o_extra FROM Lectores"),
            ("escuela", "JONATHAN ARREOLA", "INGENIERIA"),
        )

        # publico general valido (no pide carrera)
        _, mensajes = self.alta_de_lector_por_pantalla("publico general", "AAAA000000HJCRRN01", "ana lopez", "", "3398765432")
        self.assertIn("guardado con exito", texto_de_mensajes(mensajes))
        self.assertEqual(self.total_lectores(), 2)

        invalidos = {
            "telefono de 9 digitos": ("escuela", "A1", "NOMBRE", "ING", "331234567", "10 numeros"),
            "telefono con letras": ("escuela", "A2", "NOMBRE", "ING", "33123abcde", "10 numeros"),
            "nombre con numeros": ("escuela", "A3", "JUAN2", "ING", "3312345678", "numeros"),
            "estudiante sin carrera": ("escuela", "A4", "NOMBRE", "", "3312345678", "carrera"),
            "identificacion repetida": ("escuela", "220409428", "OTRO", "ING", "3312345678", "ya existe"),
            "sin nombre": ("escuela", "A5", "", "ING", "3312345678", "llena"),
        }
        for descripcion, (tipo, ident, nombre, carrera, telefono, texto) in invalidos.items():
            with self.subTest(descripcion):
                _, mensajes = self.alta_de_lector_por_pantalla(tipo, ident, nombre, carrera, telefono)
                self.assertIn(texto, texto_de_mensajes(mensajes))
        self.assertEqual(self.total_lectores(), 2, "ningun registro invalido debe guardarse")

        # con 11 digitos, la caja de texto solo deja escribir los primeros 10
        controlador, _ = self.alta_de_lector_por_pantalla("escuela", "A6", "NOMBRE", "ING", "33123456789")
        self.assertEqual(controlador.vista.entrada_telefono.maxLength(), 10)
        self.assertEqual(self.consultar_uno("SELECT telefono FROM Lectores WHERE identificacion = 'A6'")[0], "3312345678")

    # ------------------------------------------------------------------
    # CN-08  Busqueda y edicion de lectores (RF-07)
    # ------------------------------------------------------------------
    def test_CN08_a_busqueda_y_actualizacion_en_el_modelo(self):
        """CN-08 lectores: se busca por nombre, identificacion y telefono"""
        id_maria = self.crear_lector("7001", "MARIA GOMEZ", telefono="3311111111")
        self.crear_lector("7002", "PEDRO RAMIREZ", telefono="3322222222")

        for texto in ("GOMEZ", "7001", "3311111111"):
            with self.subTest(texto=texto):
                encontrados = self.modelo_lectores.buscar_lectores(texto)
                self.assertEqual([l[0] for l in encontrados], [id_maria])

        self.modelo_lectores.actualizar_lector(id_maria, "MARIA LOPEZ", "MEDICINA", "3399999999")
        self.assertEqual(
            self.consultar_uno("SELECT nombre_completo, carrera_o_extra, telefono FROM Lectores WHERE id_lector = ?", (id_maria,)),
            ("MARIA LOPEZ", "MEDICINA", "3399999999"),
        )

    @requiere_pyqt
    def test_CN08_b_pantalla_de_edicion(self):
        """CN-08 lectores: la pantalla busca, valida y guarda cambios"""
        obtener_app()
        from controlador.editar_usuario_controlador import ControladorEditarUsuario
        id_maria = self.crear_lector("7003", "MARIA GOMEZ", telefono="3311111111")
        self.crear_lector("7004", "PEDRO RAMIREZ", telefono="3322222222")

        controlador = ControladorEditarUsuario()
        mensajes = silenciar_vista(controlador)
        controlador.vista.entrada_buscar.setText("gomez")
        self.assertEqual(controlador.vista.combo_usuarios.count(), 1)
        self.assertEqual(controlador.vista.entrada_nombre.text(), "MARIA GOMEZ")

        # datos invalidos: no se guarda
        controlador.vista.entrada_telefono.setText("123")
        controlador.guardar_cambios()
        self.assertIn("10 numeros", texto_de_mensajes(mensajes))
        controlador.vista.entrada_telefono.setText("3311111111")
        controlador.vista.entrada_carrera.setText("")
        controlador.guardar_cambios()
        self.assertIn("carrera", texto_de_mensajes(mensajes))

        # datos validos: se guardan en mayusculas
        controlador.vista.entrada_nombre.setText("maria lopez")
        controlador.vista.entrada_carrera.setText("medicina")
        controlador.vista.entrada_telefono.setText("3399999999")
        controlador.guardar_cambios()
        self.assertEqual(
            self.consultar_uno("SELECT nombre_completo, carrera_o_extra, telefono FROM Lectores WHERE id_lector = ?", (id_maria,)),
            ("MARIA LOPEZ", "MEDICINA", "3399999999"),
        )

    # ------------------------------------------------------------------
    # CN-09  Carrito de prestamos (RF-08)
    # ------------------------------------------------------------------
    @requiere_pyqt
    def test_CN09_carrito_de_prestamos(self):
        """CN-09 carrito: vacio, hasta 3, repetido, cuarto, quitar y vaciar"""
        import controlador.principal_controlador as modulo
        for i in range(1, 5):
            self.crear_libro(f"CAR-{i}", cantidad=2)
        libros = self.modelo_libros.obtener_todos_los_libros()
        principal = self.crear_principal()

        # carrito vacio: avisa y no abre la ventana de prestamo
        with patch.object(modulo, "QMessageBox") as caja_falsa:
            principal.abrir_carrito()
            caja_falsa.return_value.exec.assert_called_once()
        self.assertFalse(hasattr(principal, "ventana_prestar"))

        # 1, 2 y 3 libros distintos
        for libro in libros[:3]:
            self.assertTrue(principal.anadir_al_carrito(libro))
        # repetido y cuarto libro
        self.assertFalse(principal.anadir_al_carrito(libros[0]))
        self.assertFalse(principal.anadir_al_carrito(libros[3]))
        self.assertEqual(len(principal.carrito_libros), 3)

        # abrir la ventana de prestamo y quitar un libro desde ahi
        principal.abrir_carrito()
        prestar = principal.ventana_prestar
        self.assertEqual(len(prestar.spinboxes_dias), 3)
        spin = prestar.spinboxes_dias[0]
        prestar.quitar_libro(spin.property("id_libro"), spin.parentWidget(), spin)
        self.assertEqual(len(principal.carrito_libros), 2)
        self.assertEqual(len(prestar.spinboxes_dias), 2)

        # si un libro del carrito se borra desde fuera, la ventana de prestamo se sincroniza
        prestar.vista.show()
        obtener_app().processEvents()
        id_restante_1 = prestar.spinboxes_dias[0].property("id_libro")
        principal.quitar_del_carrito(id_restante_1)
        self.assertEqual(len(prestar.spinboxes_dias), 1)

        # plazo limitado de 1 a 30 dias
        self.assertEqual((prestar.spinboxes_dias[0].minimum(), prestar.spinboxes_dias[0].maximum()), (1, 30))

        # vaciar el carrito completo
        prestar.vaciar_carrito()
        self.assertEqual(principal.carrito_libros, [])
        self.assertEqual(principal.vista.boton_ver_carrito.text(), "Carrito de préstamos (0)")

    # ------------------------------------------------------------------
    # CN-10  Prestamos y bloqueo por castigo (RF-09)
    # ------------------------------------------------------------------
    def test_CN10_a_plazos_de_1_y_30_dias(self):
        """CN-10 prestamo: plazos limite de 1 y 30 dias"""
        libro_1 = self.crear_libro("PRE-1", cantidad=2)
        libro_30 = self.crear_libro("PRE-30", cantidad=2)
        id_lector = self.crear_lector("8001")

        self.modelo_prestamos.registrar_prestamo(id_lector, [(libro_1, 1), (libro_30, 30)])

        self.assertEqual(self.obtener_libro(libro_1)[5], 1)
        self.assertEqual(self.obtener_libro(libro_30)[5], 1)
        salida = datetime.strptime(self.consultar_uno("SELECT fecha_hora_salida FROM Prestamos")[0], FORMATO)
        for id_libro, dias in ((libro_1, 1), (libro_30, 30)):
            fila = self.consultar_uno(
                "SELECT dias_prestamo, fecha_hora_limite FROM Detalle_Prestamos WHERE id_libro = ?", (id_libro,)
            )
            self.assertEqual(fila[0], dias)
            diferencia = datetime.strptime(fila[1], FORMATO) - salida
            self.assertLessEqual(abs(diferencia - timedelta(days=dias, hours=5)), timedelta(seconds=2))

    @requiere_pyqt
    def test_CN10_b_lector_castigado_no_puede_pedir_libros(self):
        """CN-10 prestamo: se bloquea al lector castigado y se presta al libre"""
        obtener_app()
        from controlador.prestar_controlador import ControladorPrestar
        id_libro = self.crear_libro("PRE-2", cantidad=2)
        castigado = self.crear_lector("8002", "LECTOR CASTIGADO")
        libre = self.crear_lector("8003", "LECTOR LIBRE")
        self.ejecutar("UPDATE Lectores SET estado_castigo = ? WHERE id_lector = ?", (hoy_mas(3), castigado))

        principal = MagicMock()
        prestar = ControladorPrestar([self.obtener_libro(id_libro)], principal)
        mensajes = silenciar_vista(prestar)

        # lector castigado: no se presta y el inventario no cambia
        prestar.vista.combo_usuarios.setCurrentIndex(prestar.vista.combo_usuarios.findData(castigado))
        prestar.confirmar_prestamo()
        self.assertIn("usuario bloqueado", texto_de_mensajes(mensajes))
        self.assertIn(hoy_mas(3), texto_de_mensajes(mensajes))
        self.assertEqual(self.consultar_uno("SELECT COUNT(*) FROM Prestamos")[0], 0)
        self.assertEqual(self.obtener_libro(id_libro)[5], 2)

        # lector sin castigo: se presta
        mensajes.reset_mock()
        prestar.vista.combo_usuarios.setCurrentIndex(prestar.vista.combo_usuarios.findData(libre))
        prestar.confirmar_prestamo()
        self.assertIn("prestamo registrado", texto_de_mensajes(mensajes))
        self.assertEqual(self.consultar_uno("SELECT COUNT(*) FROM Prestamos")[0], 1)
        self.assertEqual(self.obtener_libro(id_libro)[5], 1)
        principal.vaciar_carrito.assert_called_once()

    # ------------------------------------------------------------------
    # CN-11  Deudores y devolucion parcial / total (RF-10)
    # ------------------------------------------------------------------
    def test_CN11_a_deudores_y_devoluciones_en_el_modelo(self):
        """CN-11 devolucion: solo aparece quien debe y se cierra el folio"""
        libro_1 = self.crear_libro("DEV-1")
        libro_2 = self.crear_libro("DEV-2")
        lector_a = self.crear_lector("9001", "LECTOR A")
        self.crear_lector("9002", "LECTOR B")  # no debe nada
        self.modelo_prestamos.registrar_prestamo(lector_a, [(libro_1, 3), (libro_2, 3)])

        deudores = self.modelo_lectores.buscar_lectores_con_prestamos("")
        self.assertEqual([d[0] for d in deudores], [lector_a])

        # se devuelve el primer libro: sigue debiendo uno
        pendientes = self.modelo_prestamos.obtener_prestamos_activos(lector_a)
        self.modelo_prestamos.devolver_libro(pendientes[0][0], pendientes[0][1], 0.0, 0, lector_a, False)
        self.assertEqual(len(self.modelo_prestamos.obtener_prestamos_activos(lector_a)), 1)
        self.assertEqual(len(self.modelo_lectores.buscar_lectores_con_prestamos("")), 1)
        self.assertEqual(self.consultar_uno("SELECT estado FROM Prestamos")[0], "ACTIVO")

        # se devuelve el segundo: ya no es deudor y el folio se finaliza
        pendientes = self.modelo_prestamos.obtener_prestamos_activos(lector_a)
        self.modelo_prestamos.devolver_libro(pendientes[0][0], pendientes[0][1], 0.0, 0, lector_a, False)
        self.assertEqual(self.modelo_lectores.buscar_lectores_con_prestamos(""), [])
        self.assertEqual(self.consultar_uno("SELECT estado FROM Prestamos")[0], "FINALIZADO")

    @requiere_pyqt
    def test_CN11_b_pantalla_de_recibir_libros(self):
        """CN-11 devolucion: la pantalla devuelve solo los libros marcados"""
        obtener_app()
        from controlador.recibir_libros_controlador import ControladorRecibirLibros
        libro_1 = self.crear_libro("DEV-3")
        libro_2 = self.crear_libro("DEV-4")
        lector = self.crear_lector("9003", "LECTOR C")
        self.crear_lector("9004", "LECTOR D")
        self.modelo_prestamos.registrar_prestamo(lector, [(libro_1, 3), (libro_2, 3)])

        principal = MagicMock()
        recibir = ControladorRecibirLibros(principal)
        mensajes = silenciar_vista(recibir)

        # solo aparece el lector con adeudo
        self.assertEqual(recibir.vista.combo_usuarios.count(), 1)
        self.assertEqual(recibir.vista.combo_usuarios.currentData(), lector)
        self.assertEqual(len(recibir.checkboxes_libros), 2)

        # sin marcar nada: avisa
        recibir.procesar_devolucion()
        self.assertIn("palomita", texto_de_mensajes(mensajes))

        # se marca solo uno
        recibir.checkboxes_libros[0].setChecked(True)
        recibir.procesar_devolucion()
        self.assertIn("1 libro", texto_de_mensajes(mensajes))
        self.assertEqual(len(self.modelo_prestamos.obtener_prestamos_activos(lector)), 1)
        principal.cargar_libros_inicio.assert_called_once()

    # ------------------------------------------------------------------
    # CN-12  Multas y sanciones (RF-11)
    # ------------------------------------------------------------------
    # dias de retraso -> (multa, hay castigo, desfase de la fecha limite respecto a "ahora")
    CASOS_DE_RETRASO = {
        0: (0.0, False, timedelta(hours=1)),                   # todavia dentro del plazo
        1: (20.0, False, timedelta(hours=-12)),                # medio dia tarde = 1 dia
        2: (40.0, False, timedelta(days=-1, hours=-12)),
        3: (60.0, True, timedelta(days=-2, hours=-12)),        # mas de 2 dias: castigo
    }

    def test_CN12_a_multas_en_el_modelo(self):
        """CN-12 multas: $0, $20, $40 y $60 con bloqueo de 7 dias"""
        for dias, (multa, castigo, desfase) in self.CASOS_DE_RETRASO.items():
            with self.subTest(dias_de_retraso=dias):
                id_libro = self.crear_libro(f"MUL-{dias}")
                id_lector = self.crear_lector(f"MUL-L{dias}")
                self.prestar(id_lector, [id_libro])
                id_detalle = self.modelo_prestamos.obtener_prestamos_activos(id_lector)[0][0]
                limite = datetime.now() + desfase
                self.ajustar_limite(id_detalle, limite)

                dias_calc, multa_calc, castigo_calc = calcular_retraso_y_multa(limite, datetime.now())
                self.assertEqual((dias_calc, multa_calc, castigo_calc), (dias, multa, castigo))

                self.modelo_prestamos.devolver_libro(id_detalle, id_libro, multa_calc, dias_calc, id_lector, castigo_calc)
                guardado = self.consultar_uno(
                    "SELECT multa_pesos, dias_retraso FROM Detalle_Prestamos WHERE id_detalle = ?", (id_detalle,)
                )
                self.assertEqual(guardado, (multa, dias))
                bloqueo = self.modelo_lectores.obtener_castigo(id_lector)
                self.assertEqual(bloqueo, hoy_mas(7) if castigo else None)

    @requiere_pyqt
    def test_CN12_b_resumen_en_pantalla(self):
        """CN-12 multas: el resumen de la pantalla muestra multa y bloqueo"""
        obtener_app()
        from controlador.recibir_libros_controlador import ControladorRecibirLibros
        for dias, (multa, castigo, desfase) in self.CASOS_DE_RETRASO.items():
            with self.subTest(dias_de_retraso=dias):
                id_libro = self.crear_libro(f"RES-{dias}")
                id_lector = self.crear_lector(f"RES-L{dias}")
                self.prestar(id_lector, [id_libro])
                id_detalle = self.modelo_prestamos.obtener_prestamos_activos(id_lector)[0][0]
                self.ajustar_limite(id_detalle, datetime.now() + desfase)

                recibir = ControladorRecibirLibros(MagicMock())
                mensajes = silenciar_vista(recibir)
                recibir.vista.combo_usuarios.setCurrentIndex(recibir.vista.combo_usuarios.findData(id_lector))
                recibir.cargar_libros_usuario()
                recibir.checkboxes_libros[0].setChecked(True)
                recibir.procesar_devolucion()

                texto = texto_de_mensajes(mensajes)
                if multa:
                    self.assertIn(f"${multa:.2f}", texto)
                else:
                    self.assertNotIn("multa", texto)
                self.assertEqual("bloqueado" in texto, castigo)

    # ------------------------------------------------------------------
    # CN-13  Estantes y reubicacion masiva (RF-12)
    # ------------------------------------------------------------------
    @staticmethod
    def dialogo_que_pulsa(texto_del_boton):
        """Crea un QDialog que al abrirse pulsa solo el boton indicado."""
        from PyQt6.QtWidgets import QDialog, QPushButton

        class DialogoAutomatico(QDialog):
            def exec(self):
                for boton in self.findChildren(QPushButton):
                    if boton.text().lower().startswith(texto_del_boton.lower()):
                        boton.click()
                        break
                return 0

        return DialogoAutomatico

    def ids_de_separacion(self, estante, separacion):
        return self.modelo_ubicaciones.obtener_ids_separacion(estante, separacion)

    @requiere_pyqt
    def test_CN13_a_estantes_hasta_la_z(self):
        """CN-13 estantes: se crean de la A a la Z y se detiene en la Z"""
        obtener_app()
        from controlador.ubicaciones_controlador import ControladorUbicaciones
        ubicaciones = ControladorUbicaciones()
        mensajes = silenciar_vista(ubicaciones)

        for _ in range(24):  # ya existen A y B; faltan C..Z
            ubicaciones.crear_estante()
        self.assertEqual(ubicaciones.estantes[0], "A")
        self.assertEqual(ubicaciones.estantes[-1], "Z")
        self.assertEqual(len(ubicaciones.estantes), 26)

        # no se puede crear un estante despues de la Z
        ubicaciones.crear_estante()
        self.assertEqual(len(ubicaciones.estantes), 26)
        self.assertIn("estante z", texto_de_mensajes(mensajes))

    @requiere_pyqt
    def test_CN13_b_reubicacion_al_borrar_una_separacion(self):
        """CN-13 separaciones: mover libros, dejarlos sin lugar o fila vacia"""
        obtener_app()
        import controlador.ubicaciones_controlador as modulo
        ubicaciones = modulo.ControladorUbicaciones()
        silenciar_vista(ubicaciones)
        ubicaciones.vista.combo_estante.setCurrentText("A")

        # --- opcion "mover y borrar fila" ---
        ubicaciones.agregar_separacion()  # el estante A tiene ahora la separacion 6
        ids_fila = self.ids_de_separacion("A", 6)
        self.assertEqual(len(ids_fila), 2)
        libro_1 = self.crear_libro("UB-1", id_ubicacion=ids_fila[0])
        libro_2 = self.crear_libro("UB-2", id_ubicacion=ids_fila[1])

        with patch.object(modulo, "QDialog", self.dialogo_que_pulsa("mover y borrar")):
            ubicaciones.eliminar_separacion()
        self.assertEqual(self.ids_de_separacion("A", 6), [], "la fila 6 debe desaparecer")
        destino_1 = self.obtener_libro(libro_1)[3]
        destino_2 = self.obtener_libro(libro_2)[3]
        self.assertIsNotNone(destino_1)
        self.assertEqual(destino_1, destino_2)
        self.assertNotIn(destino_1, ids_fila)

        # --- opcion "ignorar y borrar" ---
        ubicaciones.agregar_separacion()
        ids_fila = self.ids_de_separacion("A", 6)
        self.ejecutar("UPDATE Libros SET id_ubicacion = ? WHERE id_libro = ?", (ids_fila[0], libro_1))
        with patch.object(modulo, "QDialog", self.dialogo_que_pulsa("ignorar y borrar")):
            ubicaciones.eliminar_separacion()
        self.assertEqual(self.ids_de_separacion("A", 6), [])
        self.assertIsNone(self.obtener_libro(libro_1)[3])

        # --- fila vacia: se borra directo, sin preguntar ---
        ubicaciones.agregar_separacion()
        ubicaciones.eliminar_separacion()
        self.assertEqual(self.ids_de_separacion("A", 6), [])

    @requiere_pyqt
    def test_CN13_c_borrar_estante(self):
        """CN-13 estantes: borrar un estante deja sus libros sin ubicacion"""
        obtener_app()
        import controlador.ubicaciones_controlador as modulo
        id_libro = self.crear_libro("UB-3", id_ubicacion=self.ids_de_separacion("B", 1)[0])
        ubicaciones = modulo.ControladorUbicaciones()
        silenciar_vista(ubicaciones)
        ubicaciones.vista.combo_estante.setCurrentText("B")

        # el usuario cancela: no pasa nada
        with patch.object(modulo, "QMessageBox") as caja_falsa:
            caja_falsa.return_value.exec.return_value = 0
            ubicaciones.eliminar_estante()
        self.assertIn("B", ubicaciones.estantes)

        # el usuario confirma
        with patch.object(modulo, "QMessageBox") as caja_falsa:
            caja_falsa.return_value.exec.return_value = 1
            ubicaciones.eliminar_estante()
        self.assertNotIn("B", ubicaciones.estantes)
        self.assertIsNone(self.obtener_libro(id_libro)[3])

    # ------------------------------------------------------------------
    # CN-14  Portabilidad en una carpeta limpia (RNF-01, 02, 03, 06, 07)
    # ------------------------------------------------------------------
    def test_CN14_ciclo_completo_en_carpeta_aislada(self):
        """CN-14 portabilidad: todo funciona en una carpeta nueva sin biblioteca.db"""
        with tempfile.TemporaryDirectory() as destino:
            # se copia solo el codigo (sin biblioteca.db ni imagenes)
            shutil.copy(os.path.join(RAIZ, "rutas.py"), destino)
            for carpeta in ("database", "modelo"):
                shutil.copytree(
                    os.path.join(RAIZ, carpeta), os.path.join(destino, carpeta),
                    ignore=shutil.ignore_patterns("__pycache__"),
                )
            self.assertFalse(os.path.exists(os.path.join(destino, "biblioteca.db")))

            guion = textwrap.dedent("""
                import json, os, time
                inicio = time.time()
                import rutas
                from database.conexion import conectar
                from modelo.modelos import ModeloLibros, ModeloLectores, ModeloPrestamos

                conectar()
                libros, lectores, prestamos = ModeloLibros(), ModeloLectores(), ModeloPrestamos()

                libros.anadir_libro("LIBRO PORTABLE", "PORT-1", 1, 2, 100, "AUTOR", "#CIENCIA")
                id_libro = libros.obtener_todos_los_libros()[0][0]

                os.makedirs("origen")
                with open(os.path.join("origen", "cover.JPG"), "wb") as f:
                    f.write(b"imagen")
                portada = rutas.guardar_portada(os.path.join("origen", "cover.JPG"), "PORT-1")

                lectores.anadir_lector("escuela", "123", "LECTOR", "INGENIERIA", "3312345678")
                id_lector = lectores.buscar_lectores("123")[0][0]
                prestamos.registrar_prestamo(id_lector, [(id_libro, 3)])
                pendiente = prestamos.obtener_prestamos_activos(id_lector)[0]
                prestamos.devolver_libro(pendiente[0], id_libro, 0.0, 0, id_lector, False)

                print(json.dumps({
                    "base": rutas.CARPETA_BASE,
                    "db": rutas.RUTA_DB,
                    "portada": portada,
                    "disponibles": libros.obtener_libro_por_id(id_libro)[5],
                    "pendientes": len(prestamos.obtener_prestamos_activos(id_lector)),
                    "segundos": time.time() - inicio,
                }))
            """)

            entorno = {k: v for k, v in os.environ.items() if k != "PYTHONPATH"}
            resultado = subprocess.run(
                [sys.executable, "-c", guion], cwd=destino, env=entorno,
                capture_output=True, text=True, timeout=120,
            )
            self.assertEqual(resultado.returncode, 0, resultado.stderr)
            datos = json.loads(resultado.stdout.strip().splitlines()[-1])

            carpeta = os.path.realpath(destino)
            # todo quedo DENTRO de la carpeta copiada (rutas relativas)
            self.assertEqual(os.path.realpath(datos["base"]), carpeta)
            self.assertTrue(os.path.realpath(datos["db"]).startswith(carpeta))
            self.assertTrue(os.path.exists(os.path.join(destino, "biblioteca.db")))
            self.assertTrue(os.path.realpath(datos["portada"]).startswith(carpeta))
            self.assertTrue(os.path.exists(os.path.join(destino, "recursos", "imagenes", "PORT-1.jpg")))
            # el ciclo completo funciono
            self.assertEqual(datos["disponibles"], 2)
            self.assertEqual(datos["pendientes"], 0)
            # RNF-07: respuesta agil
            self.assertLess(datos["segundos"], 10.0)


if __name__ == "__main__":
    unittest.main()
