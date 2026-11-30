from vista.estilos import (
    ESTILO_FORMULARIO,
    ESTILO_MENSAJE,
    ajustar_y_centrar,
    aplicar_cursor_mano,
    envolver_centrado,
)
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QComboBox, QPushButton, QMessageBox


class VistaAnadirUsuario(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Añadir Nuevo Usuario")
        self.setMinimumSize(330, 390)
        self.setStyleSheet(ESTILO_FORMULARIO)

        plantilla = QVBoxLayout()
        plantilla.setContentsMargins(20, 18, 20, 18)
        plantilla.setSpacing(8)

        self.etiqueta_tipo = QLabel("Tipo de Registro")
        self.combo_tipo = QComboBox()
        self.combo_tipo.addItems(["escuela", "publico general"])

        self.etiqueta_identificacion = QLabel("Código de Estudiante")
        self.entrada_identificacion = QLineEdit()
        self.entrada_identificacion.setPlaceholderText("Ej. 220409428")

        self.etiqueta_nombre = QLabel("Nombre Completo")
        self.entrada_nombre = QLineEdit()
        self.entrada_nombre.setPlaceholderText("Nombre y apellidos (sin números)")

        self.etiqueta_carrera = QLabel("Carrera")
        self.entrada_carrera = QLineEdit()
        self.entrada_carrera.setPlaceholderText("Ej. Ingeniería en Computación")

        self.etiqueta_telefono = QLabel("Teléfono")
        self.entrada_telefono = QLineEdit()
        self.entrada_telefono.setMaxLength(10)
        self.entrada_telefono.setPlaceholderText("10 dígitos numéricos")

        self.boton_guardar = QPushButton("Guardar usuario")

        plantilla.addWidget(self.etiqueta_tipo)
        plantilla.addWidget(self.combo_tipo)
        plantilla.addWidget(self.etiqueta_identificacion)
        plantilla.addWidget(self.entrada_identificacion)
        plantilla.addWidget(self.etiqueta_nombre)
        plantilla.addWidget(self.entrada_nombre)
        plantilla.addWidget(self.etiqueta_carrera)
        plantilla.addWidget(self.entrada_carrera)
        plantilla.addWidget(self.etiqueta_telefono)
        plantilla.addWidget(self.entrada_telefono)
        plantilla.addStretch(1)
        plantilla.addWidget(self.boton_guardar)

        self.setLayout(envolver_centrado(plantilla, ancho_maximo=480))
        ajustar_y_centrar(self, 390, 460)
        aplicar_cursor_mano(self)

    def mostrar_mensaje(self, titulo, mensaje):
        caja = QMessageBox(self)
        caja.setWindowTitle(titulo)
        caja.setText(mensaje)
        caja.setStyleSheet(ESTILO_MENSAJE)
        caja.exec()
