from vista.estilos import (
    ESTILO_MENSAJE,
    ESTILO_VENTANA,
    ajustar_y_centrar,
    aplicar_cursor_mano,
    envolver_centrado,
)
from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QMessageBox,
)
from PyQt6.QtCore import Qt


class VistaLogin(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Acceso al Sistema")
        self.setMinimumSize(320, 310)
        self.setStyleSheet(ESTILO_VENTANA)

        plantilla = QVBoxLayout()
        plantilla.setContentsMargins(30, 25, 30, 25)
        plantilla.setSpacing(8)

        self.etiqueta_titulo = QLabel("BIBLIOTECA")
        self.etiqueta_titulo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.etiqueta_titulo.setStyleSheet(
            "color: #E50914; font-size: 26px; font-weight: 900; letter-spacing: 3px; margin-bottom: 4px;"
        )
        self.etiqueta_subtitulo = QLabel("Acceso para el Personal")
        self.etiqueta_subtitulo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.etiqueta_subtitulo.setStyleSheet("color: #aaaaaa; font-size: 12px; margin-bottom: 12px;")
        plantilla.addWidget(self.etiqueta_titulo)
        plantilla.addWidget(self.etiqueta_subtitulo)

        self.etiqueta_usuario = QLabel("Usuario")
        self.entrada_usuario = QLineEdit()
        self.entrada_usuario.setPlaceholderText("Escribe tu usuario")

        self.etiqueta_contrasena = QLabel("Contraseña")
        self.entrada_contrasena = QLineEdit()
        self.entrada_contrasena.setPlaceholderText("Escribe tu contraseña")
        self.entrada_contrasena.setEchoMode(QLineEdit.EchoMode.Password)

        self.boton_ingresar = QPushButton("Ingresar")

        plantilla.addWidget(self.etiqueta_usuario)
        plantilla.addWidget(self.entrada_usuario)
        plantilla.addWidget(self.etiqueta_contrasena)
        plantilla.addWidget(self.entrada_contrasena)
        plantilla.addSpacing(10)
        plantilla.addWidget(self.boton_ingresar)

        self.setLayout(envolver_centrado(plantilla, ancho_maximo=380, centrar_vertical=True))
        ajustar_y_centrar(self, 380, 350)
        aplicar_cursor_mano(self)
        self.entrada_usuario.setFocus()

    def mostrar_mensaje(self, titulo, mensaje):
        caja = QMessageBox(self)
        caja.setWindowTitle(titulo)
        caja.setText(mensaje)
        caja.setStyleSheet(ESTILO_MENSAJE)
        caja.exec()
