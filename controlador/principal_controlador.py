from vista.estilos import ESTILO_MENSAJE, ajustar_y_centrar
from vista.principal_vista import VistaPrincipal
from modelo.modelos import ModeloLibros
from rutas import buscar_portada
from controlador.anadir_libro_controlador import ControladorAnadirLibro
from controlador.anadir_usuario_controlador import ControladorAnadirUsuario
from controlador.editar_usuario_controlador import ControladorEditarUsuario
from controlador.detalles_libro_controlador import ControladorDetallesLibro
from controlador.prestar_controlador import ControladorPrestar
from controlador.recibir_libros_controlador import ControladorRecibirLibros
from controlador.ubicaciones_controlador import ControladorUbicaciones
from PyQt6.QtWidgets import QLabel, QVBoxLayout, QWidget, QPushButton, QMessageBox
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt


class ControladorPrincipal:
    # tamano fijo de cada tarjeta de libro (no se deforma al cambiar el tamano de ventana)
    ANCHO_TARJETA = 210
    ALTO_TARJETA = 398
    ESPACIO_MINIMO = 18
    ESPACIO_MAXIMO = 32

    def __init__(self):
        self.vista = VistaPrincipal()
        self.modelo_libros = ModeloLibros()

        self.carrito_libros = []
        self._ventanas_secundarias = []
        self._tarjetas_actuales = []
        self._columnas_actuales = 0
        self.ventana_login = None

        self.vista.boton_buscar.clicked.connect(self.realizar_busqueda)
        self.vista.entrada_busqueda.textChanged.connect(self.realizar_busqueda)
        self.vista.entrada_busqueda.returnPressed.connect(self.realizar_busqueda)
        self.vista.boton_cerrar_sesion.clicked.connect(self.cerrar_sesion)
        self.vista.tamano_cambiado.connect(self.reacomodar_cuadricula)

        self.vista.boton_anadir_libro.clicked.connect(lambda: self.abrir_anadir_libro(None))
        self.vista.boton_anadir_usuario.clicked.connect(self.abrir_anadir_usuario)
        self.vista.boton_editar_usuario.clicked.connect(self.abrir_editar_usuario)
        self.vista.boton_ver_carrito.clicked.connect(self.abrir_carrito)
        self.vista.boton_recibir_libros.clicked.connect(self.abrir_recibir_libros)
        self.vista.boton_ubicaciones.clicked.connect(self.abrir_ubicaciones)

        self.cargar_libros_inicio()

    def _texto_boton_carrito(self):
        return f"Carrito de préstamos ({len(self.carrito_libros)})"

    def cargar_libros_inicio(self):
        # respeta cualquier filtro escrito actualmente en la barra de busqueda
        self.realizar_busqueda()

    def realizar_busqueda(self):
        texto = self.vista.entrada_busqueda.text().strip()
        if texto:
            libros = self.modelo_libros.buscar_libros(texto.upper())
        else:
            libros = self.modelo_libros.obtener_todos_los_libros()
        self.mostrar_libros_en_cuadricula(libros)

    def _ancho_disponible_catalogo(self):
        ancho_viewport = self.vista.area_scroll.viewport().width()
        # reserva ligera para la barra de desplazamiento vertical
        if ancho_viewport > 260:
            return ancho_viewport - 6
        return max(260, self.vista.width() - 56)

    def calcular_columnas(self, ancho_disponible=None):
        """Calcula cuantas columnas caben en el ancho disponible sin alterar el tamano de los libros."""
        if ancho_disponible is None:
            ancho_disponible = self._ancho_disponible_catalogo()
        return max(
            1,
            (ancho_disponible + self.ESPACIO_MINIMO)
            // (self.ANCHO_TARJETA + self.ESPACIO_MINIMO),
        )

    def _crear_tarjeta_libro(self, libro):
        tarjeta = QWidget()
        tarjeta.setFixedSize(self.ANCHO_TARJETA, self.ALTO_TARJETA)
        tarjeta.setObjectName("tarjeta")
        tarjeta.setStyleSheet("""
            QWidget#tarjeta {
                background-color: #2F2F2F;
                border: 1px solid #3a3a3a;
                border-radius: 10px;
            }
            QWidget#tarjeta:hover {
                border: 1px solid #E50914;
            }
            QWidget#tarjeta QLabel {
                background-color: transparent;
            }
        """)
        plantilla_tarjeta = QVBoxLayout()
        plantilla_tarjeta.setContentsMargins(14, 12, 14, 12)
        plantilla_tarjeta.setSpacing(5)

        portada = QLabel("PORTADA")
        portada.setAlignment(Qt.AlignmentFlag.AlignCenter)
        portada.setStyleSheet("background-color: #1a1a1a; color: #555; border-radius: 4px;")
        portada.setFixedSize(175, 230)

        ruta_portada = buscar_portada(libro[2])
        if ruta_portada:
            pixmap = QPixmap(ruta_portada)
            portada.setPixmap(pixmap.scaled(175, 230, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
            portada.setText("")

        titulo = QLabel(f"{libro[1]}")
        titulo.setStyleSheet("font-weight: bold; font-size: 14px;")
        titulo.setWordWrap(True)
        titulo.setFixedHeight(44)
        titulo.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
        titulo.setToolTip(f"{libro[1]} — Código: {libro[2]}")

        disponibles = libro[5]
        totales = libro[4]
        if disponibles > 0:
            estado_stock = QLabel(f"Disponibles: {disponibles} de {totales}")
            estado_stock.setStyleSheet("color: #66bb6a; font-size: 11px; font-weight: bold;")
        else:
            estado_stock = QLabel(f"Agotado (0 de {totales})")
            estado_stock.setStyleSheet("color: #ef5350; font-size: 11px; font-weight: bold;")

        etiquetas = QLabel(f"{libro[8]}") if libro[8] else QLabel("")
        etiquetas.setStyleSheet("color: #aaa; font-size: 10px;")
        etiquetas.setWordWrap(True)
        etiquetas.setFixedHeight(24)
        etiquetas.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)

        boton_ver = QPushButton("Ver detalles")
        boton_ver.setCursor(Qt.CursorShape.PointingHandCursor)
        boton_ver.clicked.connect(lambda checked, l=libro: self.abrir_detalles(l))

        plantilla_tarjeta.addWidget(portada, alignment=Qt.AlignmentFlag.AlignCenter)
        plantilla_tarjeta.addWidget(titulo)
        plantilla_tarjeta.addWidget(estado_stock)
        plantilla_tarjeta.addWidget(etiquetas)
        plantilla_tarjeta.addWidget(boton_ver)
        tarjeta.setLayout(plantilla_tarjeta)
        return tarjeta

    def mostrar_libros_en_cuadricula(self, libros):
        # limpia cualquier tarjeta o etiqueta anterior
        for i in reversed(range(self.vista.cuadricula_libros.count())):
            widget_a_borrar = self.vista.cuadricula_libros.itemAt(i).widget()
            if widget_a_borrar is not None:
                widget_a_borrar.setParent(None)

        self._tarjetas_actuales = []
        self._columnas_actuales = 0

        if not libros:
            self.vista.cuadricula_libros.setContentsMargins(0, 30, 0, 0)
            self.vista.cuadricula_libros.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignHCenter)
            etiqueta_vacia = QLabel("No se encontraron resultados")
            etiqueta_vacia.setStyleSheet("color: #777; font-size: 18px;")
            self.vista.cuadricula_libros.addWidget(etiqueta_vacia, 0, 0)
            return

        self._tarjetas_actuales = [self._crear_tarjeta_libro(libro) for libro in libros]
        self.reacomodar_cuadricula(forzar=True)

    def reacomodar_cuadricula(self, forzar=False):
        """Distribuye las tarjetas de libros en todas las columnas que quepan en el espacio actual."""
        if not self._tarjetas_actuales:
            return

        ancho_disponible = self._ancho_disponible_catalogo()
        columnas = self.calcular_columnas(ancho_disponible)

        # calcula espaciado y margenes simetricos para aprovechar todo el ancho sin deformar tarjetas
        sobrante = max(0, ancho_disponible - columnas * self.ANCHO_TARJETA)
        if columnas > 1:
            espacio_h = min(self.ESPACIO_MAXIMO, max(self.ESPACIO_MINIMO, sobrante // (columnas + 1)))
        else:
            espacio_h = self.ESPACIO_MINIMO

        ancho_ocupado = columnas * self.ANCHO_TARJETA + (columnas - 1) * espacio_h
        margen_x = max(0, (ancho_disponible - ancho_ocupado) // 2)

        self.vista.cuadricula_libros.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
        self.vista.cuadricula_libros.setHorizontalSpacing(espacio_h)
        self.vista.cuadricula_libros.setContentsMargins(margen_x, 6, margen_x, 16)

        if not forzar and columnas == self._columnas_actuales:
            return

        self._columnas_actuales = columnas

        # recoloca las tarjetas existentes en las nuevas filas y columnas sin recrearlas
        for item_idx in reversed(range(self.vista.cuadricula_libros.count())):
            self.vista.cuadricula_libros.takeAt(item_idx)

        for indice, tarjeta in enumerate(self._tarjetas_actuales):
            fila = indice // columnas
            columna = indice % columnas
            self.vista.cuadricula_libros.addWidget(tarjeta, fila, columna)

    def _sincronizar_ventana_prestar(self):
        ventana = getattr(self, "ventana_prestar", None)
        if ventana is not None and hasattr(ventana, "vista") and ventana.vista.isVisible():
            ventana.sincronizar_libros(self.carrito_libros)

    def anadir_al_carrito(self, libro):
        if len(self.carrito_libros) >= 3:
            return False
        for l in self.carrito_libros:
            if l[0] == libro[0]:
                return False
        self.carrito_libros.append(libro)
        self.vista.boton_ver_carrito.setText(self._texto_boton_carrito())
        self._sincronizar_ventana_prestar()
        return True

    def vaciar_carrito(self):
        self.carrito_libros = []
        self.vista.boton_ver_carrito.setText(self._texto_boton_carrito())

    def quitar_del_carrito(self, id_libro, desde_ventana_prestar=False):
        self.carrito_libros = [l for l in self.carrito_libros if l[0] != id_libro]
        self.vista.boton_ver_carrito.setText(self._texto_boton_carrito())
        if not desde_ventana_prestar:
            self._sincronizar_ventana_prestar()

    def actualizar_libro_en_carrito(self, id_libro):
        actualizado = self.modelo_libros.obtener_libro_por_id(id_libro)
        if not actualizado:
            return
        self.carrito_libros = [
            actualizado if l[0] == id_libro else l for l in self.carrito_libros
        ]
        self._sincronizar_ventana_prestar()

    def _mostrar_secundaria(self, nombre_atributo, controlador_hijo):
        anterior = getattr(self, nombre_atributo, None)
        if anterior is not None and hasattr(anterior, "vista"):
            anterior.vista.close()
        setattr(self, nombre_atributo, controlador_hijo)
        self._ventanas_secundarias.append(controlador_hijo)
        v = controlador_hijo.vista
        ajustar_y_centrar(v, v.width(), v.height(), referencia=self.vista)
        v.show()

    def cerrar_ventanas_secundarias(self):
        for ctrl in self._ventanas_secundarias:
            if ctrl is not None and hasattr(ctrl, "vista"):
                ctrl.vista.close()
        self._ventanas_secundarias.clear()

    def cerrar_sesion(self):
        from controlador.login_controlador import ControladorLogin

        self.cerrar_ventanas_secundarias()
        self.vaciar_carrito()

        # se muestra primero el login antes de cerrar la ventana principal
        self.ventana_login = ControladorLogin()
        self.ventana_login.vista.show()

        self.vista.cerrando_sesion = True
        self.vista.close()

    def abrir_carrito(self):
        if not self.carrito_libros:
            caja = QMessageBox(self.vista)
            caja.setWindowTitle("Aviso")
            caja.setText("El carrito está vacío. Añade libros primero.")
            caja.setStyleSheet(ESTILO_MENSAJE)
            caja.exec()
            return
        self._mostrar_secundaria("ventana_prestar", ControladorPrestar(self.carrito_libros, self))

    def abrir_anadir_libro(self, libro_editar=None):
        self._mostrar_secundaria("ventana_anadir", ControladorAnadirLibro(self, libro_editar))

    def abrir_anadir_usuario(self):
        self._mostrar_secundaria("ventana_usuario", ControladorAnadirUsuario())

    def abrir_editar_usuario(self):
        self._mostrar_secundaria("ventana_editar_usuario", ControladorEditarUsuario())

    def abrir_detalles(self, libro):
        self._mostrar_secundaria("ventana_detalles", ControladorDetallesLibro(libro, self))

    def abrir_recibir_libros(self):
        self._mostrar_secundaria("ventana_recibir", ControladorRecibirLibros(self))

    def abrir_ubicaciones(self):
        self._mostrar_secundaria("ventana_ubicaciones", ControladorUbicaciones(self))
