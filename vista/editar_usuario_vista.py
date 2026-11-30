from vista.estilos import (
    ESTILO_FORMULARIO,
    ESTILO_MENSAJE,
    ajustar_y_centrar,
    aplicar_cursor_mano,
    envolver_centrado,
)
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QComboBox, QMessageBox


class VistaEditarUsuario(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Editar Usuario")
        self.setMinimumSize(340, 410)
        self.setStyleSheet(ESTILO_FORMULARIO)

        plantilla = QVBoxLayout()
        plantilla.setContentsMargins(20, 18, 20, 18)
        plantilla.setSpacing(8)

        self.etiqueta_buscar = QLabel("Buscar Usuario")
        self.entrada_buscar = QLineEdit()
        self.entrada_buscar.setPlaceholderText("Nombre, código/CURP o teléfono...")
        self.entrada_buscar.setClearButtonEnabled(True)
        self.combo_usuarios = QComboBox()

        self.etiqueta_nombre = QLabel("Nombre Completo")
        self.entrada_nombre = QLineEdit()
        self.entrada_nombre.setPlaceholderText("Nombre y apellidos (sin números)")

        self.etiqueta_carrera = QLabel("Carrera")
        self.entrada_carrera = QLineEdit()
        self.entrada_carrera.setPlaceholderText("Carrera universitaria")

        self.etiqueta_telefono = QLabel("Teléfono")
        self.entrada_telefono = QLineEdit()
        self.entrada_telefono.setMaxLength(10)
        self.entrada_telefono.setPlaceholderText("10 dígitos numéricos")

        self.boton_guardar = QPushButton("Guardar cambios")

        plantilla.addWidget(self.etiqueta_buscar)
        plantilla.addWidget(self.entrada_buscar)
        plantilla.addWidget(self.combo_usuarios)
        plantilla.addWidget(self.etiqueta_nombre)
        plantilla.addWidget(self.entrada_nombre)
        plantilla.addWidget(self.etiqueta_carrera)
        plantilla.addWidget(self.entrada_carrera)
        plantilla.addWidget(self.etiqueta_telefono)
        plantilla.addWidget(self.entrada_telefono)
        plantilla.addStretch(1)
        plantilla.addWidget(self.boton_guardar)

        self.setLayout(envolver_centrado(plantilla, ancho_maximo=480))
        ajustar_y_centrar(self, 400, 490)
        aplicar_cursor_mano(self)

    def mostrar_mensaje(self, titulo, mensaje):
        caja = QMessageBox(self)
        caja.setWindowTitle(titulo)
        caja.setText(mensaje)
        caja.setStyleSheet(ESTILO_MENSAJE)
        caja.exec()
