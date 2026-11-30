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


class VistaRecibirLibros(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Recibir Libros Prestados")
        self.setMinimumSize(440, 400)
        self.setStyleSheet(ESTILO_VENTANA)

        self.plantilla = QVBoxLayout()
        self.plantilla.setContentsMargins(20, 20, 20, 20)
        self.plantilla.setSpacing(10)

        self.etiqueta_buscar = QLabel("Buscar Usuario con Préstamos (nombre, código/CURP o teléfono)")
        self.entrada_buscar = QLineEdit()
        self.entrada_buscar.setPlaceholderText("Escribe para filtrar lectores con adeudo...")
        self.entrada_buscar.setClearButtonEnabled(True)

        self.boton_buscar = QPushButton("Buscar usuario")
        marcar_secundario(self.boton_buscar)

        self.combo_usuarios = QComboBox()

        self.plantilla.addWidget(self.etiqueta_buscar)
        self.plantilla.addWidget(self.entrada_buscar)
        self.plantilla.addWidget(self.boton_buscar)
        self.plantilla.addWidget(self.combo_usuarios)

        self.etiqueta_libros = QLabel("Libros Prestados (marca los que devuelve):")
        self.etiqueta_libros.setStyleSheet("color: #aaa; font-weight: bold; margin-top: 8px;")
        self.plantilla.addWidget(self.etiqueta_libros)

        self.area_scroll = QScrollArea()
        self.area_scroll.setWidgetResizable(True)
        self.widget_libros = QWidget()
        self.contenedor_libros = QVBoxLayout(self.widget_libros)
        self.contenedor_libros.setContentsMargins(0, 4, 0, 4)
        self.contenedor_libros.setSpacing(6)
        self.contenedor_libros.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.area_scroll.setWidget(self.widget_libros)
        self.plantilla.addWidget(self.area_scroll, stretch=1)

        self.boton_devolver = QPushButton("Confirmar devolución seleccionada")
        self.plantilla.addWidget(self.boton_devolver)

        self.setLayout(envolver_centrado(self.plantilla, ancho_maximo=680))
        ajustar_y_centrar(self, 560, 520)
        aplicar_cursor_mano(self)

    def mostrar_mensaje(self, titulo, mensaje):
        caja = QMessageBox(self)
        caja.setWindowTitle(titulo)
        caja.setText(mensaje)
        caja.setStyleSheet(ESTILO_MENSAJE)
        caja.exec()
