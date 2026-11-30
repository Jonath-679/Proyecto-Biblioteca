from PyQt6.QtCore import Qt
from vista.estilos import (
    ESTILO_MENSAJE,
    ESTILO_VENTANA,
    ajustar_y_centrar,
    aplicar_cursor_mano,
    envolver_centrado,
    marcar_secundario,
)
from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QComboBox,
    QScrollArea,
    QMessageBox,
)


class VistaPrestar(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Prestar Libros a Usuario")
        self.setMinimumSize(400, 400)
        self.setStyleSheet(ESTILO_VENTANA)

        self.plantilla = QVBoxLayout()
        self.plantilla.setContentsMargins(20, 20, 20, 20)
        self.plantilla.setSpacing(10)

        self.etiqueta_buscar = QLabel("Buscar Usuario (nombre, código/CURP o teléfono)")
        self.entrada_buscar = QLineEdit()
        self.entrada_buscar.setPlaceholderText("Escribe para filtrar lectores...")
        self.entrada_buscar.setClearButtonEnabled(True)

        self.boton_buscar = QPushButton("Buscar usuario")
        marcar_secundario(self.boton_buscar)

        self.combo_usuarios = QComboBox()

        self.plantilla.addWidget(self.etiqueta_buscar)
        self.plantilla.addWidget(self.entrada_buscar)
        self.plantilla.addWidget(self.boton_buscar)
        self.plantilla.addWidget(self.combo_usuarios)

        self.etiqueta_libros = QLabel("Libros a Prestar (máx. 30 días por libro):")
        self.etiqueta_libros.setStyleSheet("color: #aaa; font-weight: bold; margin-top: 8px;")
        self.plantilla.addWidget(self.etiqueta_libros)

        self.area_scroll = QScrollArea()
        self.area_scroll.setWidgetResizable(True)
        self.widget_libros = QWidget()
        self.contenedor_libros = QVBoxLayout(self.widget_libros)
        self.contenedor_libros.setContentsMargins(0, 4, 0, 4)
        self.contenedor_libros.setSpacing(8)
        self.contenedor_libros.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.area_scroll.setWidget(self.widget_libros)
        self.plantilla.addWidget(self.area_scroll, stretch=1)

        self.boton_confirmar = QPushButton("Confirmar préstamo")
        self.boton_vaciar = QPushButton("Vaciar carrito")
        marcar_secundario(self.boton_vaciar)

        self.plantilla.addWidget(self.boton_confirmar)
        self.plantilla.addWidget(self.boton_vaciar)

        self.setLayout(envolver_centrado(self.plantilla, ancho_maximo=680))
        ajustar_y_centrar(self, 500, 520)
        aplicar_cursor_mano(self)

    def mostrar_mensaje(self, titulo, mensaje):
        caja = QMessageBox(self)
        caja.setWindowTitle(titulo)
        caja.setText(mensaje)
        caja.setStyleSheet(ESTILO_MENSAJE)
        caja.exec()
