from vista.estilos import (
    ESTILO_VENTANA,
    ajustar_y_centrar,
    aplicar_cursor_mano,
    envolver_centrado,
    marcar_peligro,
    marcar_secundario,
)
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QScrollArea
from PyQt6.QtCore import Qt


class VistaDetallesLibro(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Detalles del Libro")
        self.setMinimumSize(350, 460)
        self.setStyleSheet(ESTILO_VENTANA)

        ficha = QVBoxLayout()
        ficha.setContentsMargins(4, 4, 8, 4)
        ficha.setSpacing(8)

        self.etiqueta_portada = QLabel("PORTADA")
        self.etiqueta_portada.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.etiqueta_portada.setStyleSheet("background-color: #1a1a1a; color: #555; border-radius: 6px;")
        self.etiqueta_portada.setFixedSize(175, 230)

        fila_botones_portada = QHBoxLayout()
        self.boton_cambiar_portada = QPushButton("Cambiar portada")
        marcar_secundario(self.boton_cambiar_portada)
        self.boton_borrar_portada = QPushButton("Borrar portada")
        marcar_secundario(self.boton_borrar_portada)
        fila_botones_portada.addWidget(self.boton_cambiar_portada)
        fila_botones_portada.addWidget(self.boton_borrar_portada)

        self.etiqueta_titulo = QLabel()
        self.etiqueta_titulo.setStyleSheet("font-size: 18px; font-weight: bold; color: white;")
        self.etiqueta_codigo = QLabel()
        self.etiqueta_ubicacion = QLabel()
        self.etiqueta_disponible = QLabel()
        self.etiqueta_paginas = QLabel()
        self.etiqueta_creador = QLabel()
        self.etiqueta_etiquetas = QLabel()

        for etiqueta in (
            self.etiqueta_titulo,
            self.etiqueta_codigo,
            self.etiqueta_ubicacion,
            self.etiqueta_creador,
            self.etiqueta_etiquetas,
        ):
            etiqueta.setWordWrap(True)

        ficha.addWidget(self.etiqueta_portada, alignment=Qt.AlignmentFlag.AlignCenter)
        ficha.addLayout(fila_botones_portada)
        ficha.addWidget(self.etiqueta_titulo)
        ficha.addWidget(self.etiqueta_codigo)
        ficha.addWidget(self.etiqueta_creador)
        ficha.addWidget(self.etiqueta_ubicacion)
        ficha.addWidget(self.etiqueta_disponible)
        ficha.addWidget(self.etiqueta_paginas)
        ficha.addWidget(self.etiqueta_etiquetas)
        ficha.addStretch(1)

        widget_ficha = QWidget()
        widget_ficha.setLayout(ficha)

        self.area_scroll = QScrollArea()
        self.area_scroll.setWidgetResizable(True)
        self.area_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.area_scroll.setWidget(widget_ficha)

        self.boton_editar = QPushButton("Editar datos / Cambiar lugar")
        marcar_secundario(self.boton_editar)
        self.boton_anadir_carrito = QPushButton("Añadir a lista de préstamo")
        self.boton_prestar = QPushButton("Prestar a usuario")
        self.boton_eliminar = QPushButton("Eliminar libro del sistema")
        marcar_peligro(self.boton_eliminar)

        plantilla = QVBoxLayout()
        plantilla.setContentsMargins(18, 16, 18, 16)
        plantilla.setSpacing(8)
        plantilla.addWidget(self.area_scroll, stretch=1)
        plantilla.addWidget(self.boton_editar)
        plantilla.addWidget(self.boton_anadir_carrito)
        plantilla.addWidget(self.boton_prestar)
        plantilla.addWidget(self.boton_eliminar)

        self.setLayout(envolver_centrado(plantilla, ancho_maximo=480))
        ajustar_y_centrar(self, 410, 640)
        aplicar_cursor_mano(self)
