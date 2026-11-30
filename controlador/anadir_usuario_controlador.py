from vista.anadir_usuario_vista import VistaAnadirUsuario
from modelo.modelos import ModeloLectores


class ControladorAnadirUsuario:
    def __init__(self):
        self.vista = VistaAnadirUsuario()
        self.modelo_lectores = ModeloLectores()

        self.vista.combo_tipo.currentIndexChanged.connect(self.cambiar_tipo_formulario)
        self.vista.boton_guardar.clicked.connect(self.guardar_usuario)

    def cambiar_tipo_formulario(self):
        tipo = self.vista.combo_tipo.currentText()
        if tipo == "escuela":
            self.vista.etiqueta_identificacion.setText("Código de Estudiante")
            self.vista.entrada_identificacion.setPlaceholderText("Ej. 220409428")
            self.vista.etiqueta_carrera.setText("Carrera")
            self.vista.entrada_carrera.show()
            self.vista.etiqueta_carrera.show()
        else:
            self.vista.etiqueta_identificacion.setText("CURP")
            self.vista.entrada_identificacion.setPlaceholderText("CURP a 18 caracteres")
            self.vista.etiqueta_carrera.hide()
            self.vista.entrada_carrera.hide()
            self.vista.entrada_carrera.clear()

    def guardar_usuario(self):
        tipo = self.vista.combo_tipo.currentText()
        identificacion = self.vista.entrada_identificacion.text().strip().upper()
        nombre = self.vista.entrada_nombre.text().strip().upper()
        carrera = self.vista.entrada_carrera.text().strip().upper()
        telefono = self.vista.entrada_telefono.text().strip()

        if not identificacion or not nombre or not telefono:
            self.vista.mostrar_mensaje("Error", "Llena los datos principales")
            return

        # los estudiantes deben indicar su carrera
        if tipo == "escuela" and not carrera:
            self.vista.mostrar_mensaje("Error", "Los estudiantes deben indicar su carrera")
            return

        if any(letra.isdigit() for letra in nombre):
            self.vista.mostrar_mensaje("Error", "El nombre no puede contener números")
            return

        if len(telefono) != 10 or not telefono.isdigit():
            self.vista.mostrar_mensaje("Error", "El teléfono debe tener exactamente 10 números")
            return

        # evita lectores duplicados con el mismo codigo / curp
        if self.modelo_lectores.existe_identificacion(identificacion):
            self.vista.mostrar_mensaje("Error", f"Ya existe un usuario registrado con {identificacion}")
            return

        try:
            self.modelo_lectores.anadir_lector(tipo, identificacion, nombre, carrera, telefono)
            self.vista.mostrar_mensaje("Éxito", "Guardado con éxito")

            self.vista.entrada_identificacion.clear()
            self.vista.entrada_nombre.clear()
            self.vista.entrada_carrera.clear()
            self.vista.entrada_telefono.clear()
        except Exception:
            self.vista.mostrar_mensaje("Error", "Hubo un problema al guardar al usuario")
