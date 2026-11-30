from PyQt6.QtCore import Qt
from vista.estilos import (
    ESTILO_FORMULARIO,
    ESTILO_MENSAJE,
    ajustar_y_centrar,
    aplicar_cursor_mano,
    envolver_centrado,
    marcar_secundario,
)
from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QComboBox,
    QSpinBox,
    QPushButton,
    QScrollArea,
    QMessageBox,
)


class VistaAnadirLibro(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Añadir Nuevo Libro")
        self.setMinimumSize(360, 440)
        self.setStyleSheet(ESTILO_FORMULARIO)

        # formulario dentro de un area con scroll para adaptarse a pantallas bajas
        campos = QVBoxLayout()
        campos.setContentsMargins(4, 4, 8, 4)
        campos.setSpacing(7)

        self.etiqueta_titulo = QLabel("Título del Libro")
        self.entrada_titulo = QLineEdit()
        self.entrada_titulo.setPlaceholderText("Ej. Cien años de soledad")

        self.etiqueta_codigo = QLabel("Código Único")
        self.entrada_codigo = QLineEdit()
        self.entrada_codigo.setPlaceholderText("Ej. LIB-001 (sin símbolos / : * ?)")

        self.etiqueta_ubicacion = QLabel("Ubicación en Estantería")
        self.combo_ubicacion = QComboBox()

        self.etiqueta_cantidad = QLabel("Cantidad Total de Ejemplares")
        self.entrada_cantidad = QSpinBox()
        self.entrada_cantidad.setMinimum(1)
        self.entrada_cantidad.setMaximum(10000)

        self.etiqueta_paginas = QLabel("Número de Páginas")
        self.entrada_paginas = QSpinBox()
        self.entrada_paginas.setMaximum(10000)

        self.etiqueta_creador = QLabel("Autor o Creador")
        self.entrada_creador = QLineEdit()
        self.entrada_creador.setPlaceholderText("Ej. Gabriel García Márquez")

        self.etiqueta_portada = QLabel("--- Portada del Libro ---")
        fila_portada = QHBoxLayout()
        self.boton_seleccionar_portada = QPushButton("Seleccionar imagen")
        self.boton_eliminar_portada = QPushButton("Quitar imagen")
        marcar_secundario(self.boton_eliminar_portada)
        fila_portada.addWidget(self.boton_seleccionar_portada)
        fila_portada.addWidget(self.boton_eliminar_portada)
        self.etiqueta_ruta_portada = QLabel("Ninguna imagen seleccionada")
        self.etiqueta_ruta_portada.setWordWrap(True)

        self.etiqueta_seccion_tags = QLabel("--- Gestión de Etiquetas ---")
        fila_existentes = QHBoxLayout()
        self.combo_etiquetas = QComboBox()
        self.boton_anadir_existente = QPushButton("Agregar")
        marcar_secundario(self.boton_anadir_existente)
        fila_existentes.addWidget(self.combo_etiquetas, stretch=1)
        fila_existentes.addWidget(self.boton_anadir_existente)

        fila_nuevas = QHBoxLayout()
        self.entrada_nueva_etiqueta = QLineEdit()
        self.entrada_nueva_etiqueta.setPlaceholderText("Ej. #MAGIA")
        self.boton_crear_nueva = QPushButton("Crear nueva")
        marcar_secundario(self.boton_crear_nueva)
        fila_nuevas.addWidget(self.entrada_nueva_etiqueta, stretch=1)
        fila_nuevas.addWidget(self.boton_crear_nueva)

        fila_resumen_tags = QHBoxLayout()
        self.etiquetas_seleccionadas = QLabel("Etiquetas para este libro: ninguna")
        self.etiquetas_seleccionadas.setWordWrap(True)
        self.boton_limpiar_etiquetas = QPushButton("Limpiar")
        self.boton_limpiar_etiquetas.setToolTip("Quitar todas las etiquetas asignadas a este libro")
        marcar_secundario(self.boton_limpiar_etiquetas)
        fila_resumen_tags.addWidget(self.etiquetas_seleccionadas, stretch=1)
        fila_resumen_tags.addWidget(self.boton_limpiar_etiquetas)

        campos.addWidget(self.etiqueta_titulo)
        campos.addWidget(self.entrada_titulo)
        campos.addWidget(self.etiqueta_codigo)
        campos.addWidget(self.entrada_codigo)
        campos.addWidget(self.etiqueta_ubicacion)
        campos.addWidget(self.combo_ubicacion)
        campos.addWidget(self.etiqueta_cantidad)
        campos.addWidget(self.entrada_cantidad)
        campos.addWidget(self.etiqueta_paginas)
        campos.addWidget(self.entrada_paginas)
        campos.addWidget(self.etiqueta_creador)
        campos.addWidget(self.entrada_creador)
        campos.addWidget(self.etiqueta_portada)
        campos.addLayout(fila_portada)
        campos.addWidget(self.etiqueta_ruta_portada)
        campos.addWidget(self.etiqueta_seccion_tags)
        campos.addLayout(fila_existentes)
        campos.addLayout(fila_nuevas)
        campos.addLayout(fila_resumen_tags)
        campos.addStretch(1)

        widget_campos = QWidget()
        widget_campos.setLayout(campos)

        self.area_scroll = QScrollArea()
        self.area_scroll.setWidgetResizable(True)
        self.area_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.area_scroll.setWidget(widget_campos)

        self.boton_guardar = QPushButton("Guardar libro en sistema")

        plantilla = QVBoxLayout()
        plantilla.setContentsMargins(18, 16, 18, 16)
        plantilla.setSpacing(10)
        plantilla.addWidget(self.area_scroll, stretch=1)
        plantilla.addWidget(self.boton_guardar)

        self.setLayout(envolver_centrado(plantilla, ancho_maximo=520))
        ajustar_y_centrar(self, 430, 690)
        aplicar_cursor_mano(self)

    def mostrar_mensaje(self, titulo, mensaje):
        caja = QMessageBox(self)
        caja.setWindowTitle(titulo)
        caja.setText(mensaje)
        caja.setStyleSheet(ESTILO_MENSAJE)
        caja.exec()
