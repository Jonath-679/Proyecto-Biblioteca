from vista.estilos import ESTILO_VENTANA, aplicar_cursor_mano, marcar_peligro, marcar_secundario
from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QLineEdit,
    QScrollArea,
    QGridLayout,
    QLabel,
    QSizePolicy,
    QApplication,
)
from PyQt6.QtCore import QEvent, Qt, pyqtSignal


class VistaPrincipal(QWidget):
    # senal emitida cuando cambia el tamano de la ventana para reacomodar columnas
    tamano_cambiado = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Equipo 4 — Sistema de Biblioteca")
        self.setMinimumSize(680, 480)
        self.cerrando_sesion = False
        self.showMaximized()

        self.setStyleSheet(ESTILO_VENTANA)

        plantilla_principal = QVBoxLayout()
        plantilla_principal.setContentsMargins(20, 15, 20, 15)
        plantilla_principal.setSpacing(12)

        # barra de encabezado adaptativa con titulo centrado y boton cerrar sesion a la derecha
        fila_encabezado = QHBoxLayout()
        espaciador_izq = QWidget()
        espaciador_izq.setFixedWidth(130)
        espaciador_izq.setSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)

        self.etiqueta_logo = QLabel("BIBLIOTECA ADMINISTRADOR")
        self.etiqueta_logo.setStyleSheet("color: #E50914; font-size: 26px; font-weight: 900; letter-spacing: 2px;")
        self.etiqueta_logo.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.boton_cerrar_sesion = QPushButton("Cerrar sesión")
        self.boton_cerrar_sesion.setMinimumWidth(125)
        self.boton_cerrar_sesion.setToolTip("Cerrar la sesión actual y volver al acceso")
        marcar_peligro(self.boton_cerrar_sesion)

        fila_encabezado.addWidget(espaciador_izq)
        fila_encabezado.addWidget(self.etiqueta_logo, stretch=1)
        fila_encabezado.addWidget(self.boton_cerrar_sesion)
        plantilla_principal.addLayout(fila_encabezado)

        plantilla_superior = QHBoxLayout()
        plantilla_superior.setSpacing(10)
        self.entrada_busqueda = QLineEdit()
        self.entrada_busqueda.setPlaceholderText("Buscar por título, código o #etiqueta...")
        self.entrada_busqueda.setClearButtonEnabled(True)
        self.boton_buscar = QPushButton("Buscar")
        self.boton_ver_carrito = QPushButton("Carrito de préstamos (0)")
        plantilla_superior.addWidget(self.entrada_busqueda, stretch=1)
        plantilla_superior.addWidget(self.boton_buscar)
        plantilla_superior.addWidget(self.boton_ver_carrito)

        plantilla_botones = QHBoxLayout()
        plantilla_botones.setSpacing(10)
        self.boton_anadir_libro = QPushButton("Añadir libro")
        self.boton_anadir_usuario = QPushButton("Añadir usuario")
        self.boton_editar_usuario = QPushButton("Editar usuario")
        self.boton_recibir_libros = QPushButton("Recibir libros")
        self.boton_ubicaciones = QPushButton("Gestionar ubicaciones")

        for boton in (
            self.boton_anadir_libro,
            self.boton_anadir_usuario,
            self.boton_editar_usuario,
            self.boton_recibir_libros,
            self.boton_ubicaciones,
        ):
            marcar_secundario(boton)
            boton.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)

        plantilla_botones.addWidget(self.boton_anadir_libro)
        plantilla_botones.addWidget(self.boton_anadir_usuario)
        plantilla_botones.addWidget(self.boton_editar_usuario)
        plantilla_botones.addWidget(self.boton_recibir_libros)
        plantilla_botones.addWidget(self.boton_ubicaciones)

        self.area_scroll = QScrollArea()
        self.area_scroll.setWidgetResizable(True)
        self.area_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.area_scroll.viewport().installEventFilter(self)
        self.contenedor_libros = QWidget()
        self.cuadricula_libros = QGridLayout()
        self.cuadricula_libros.setVerticalSpacing(20)
        self.cuadricula_libros.setHorizontalSpacing(18)
        self.cuadricula_libros.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
        self.contenedor_libros.setLayout(self.cuadricula_libros)
        self.area_scroll.setWidget(self.contenedor_libros)

        plantilla_principal.addLayout(plantilla_superior)
        plantilla_principal.addLayout(plantilla_botones)
        plantilla_principal.addWidget(self.area_scroll, stretch=1)

        self.setLayout(plantilla_principal)
        aplicar_cursor_mano(self)

    def eventFilter(self, obj, event):
        if hasattr(self, "area_scroll") and obj is self.area_scroll.viewport():
            if event.type() == QEvent.Type.Resize:
                self.tamano_cambiado.emit()
        return super().eventFilter(obj, event)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.tamano_cambiado.emit()

    def showEvent(self, event):
        super().showEvent(event)
        self.tamano_cambiado.emit()

    def closeEvent(self, event):
        if not self.cerrando_sesion:
            QApplication.quit()
        event.accept()
