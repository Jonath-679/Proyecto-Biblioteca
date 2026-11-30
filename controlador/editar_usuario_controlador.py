from vista.editar_usuario_vista import VistaEditarUsuario
from modelo.modelos import ModeloLectores


class ControladorEditarUsuario:
    def __init__(self):
        self.vista = VistaEditarUsuario()
        self.modelo_lectores = ModeloLectores()

        self.vista.entrada_buscar.textChanged.connect(self.buscar_usuario)
        self.vista.combo_usuarios.currentIndexChanged.connect(self.cargar_datos_usuario)
        self.vista.boton_guardar.clicked.connect(self.guardar_cambios)

        self.buscar_usuario()

    def buscar_usuario(self):
        texto = self.vista.entrada_buscar.text().strip().upper()
        usuarios = self.modelo_lectores.buscar_lectores(texto)
        self.vista.combo_usuarios.blockSignals(True)
        self.vista.combo_usuarios.clear()
        for u in usuarios:
            self.vista.combo_usuarios.addItem(f"{u[3]} - {u[2]}", u)
        self.vista.combo_usuarios.blockSignals(False)
        self.cargar_datos_usuario()

    def cargar_datos_usuario(self):
        usuario = self.vista.combo_usuarios.currentData()
        if usuario:
            self.vista.entrada_nombre.setText(usuario[3] or "")
            self.vista.entrada_telefono.setText(usuario[5] or "")
            if usuario[1] == "escuela":
                self.vista.etiqueta_carrera.show()
                self.vista.entrada_carrera.show()
                self.vista.entrada_carrera.setText(usuario[4] or "")
            else:
                self.vista.etiqueta_carrera.hide()
                self.vista.entrada_carrera.hide()
                self.vista.entrada_carrera.clear()
        else:
            self.vista.entrada_nombre.clear()
            self.vista.entrada_carrera.clear()
            self.vista.entrada_telefono.clear()

    def guardar_cambios(self):
        usuario = self.vista.combo_usuarios.currentData()
        if not usuario:
            return

        nombre = self.vista.entrada_nombre.text().strip().upper()
        carrera = self.vista.entrada_carrera.text().strip().upper() if usuario[1] == "escuela" else ""
        telefono = self.vista.entrada_telefono.text().strip()

        if not nombre or not telefono:
            self.vista.mostrar_mensaje("Error", "Llena los datos principales")
            return

        # los estudiantes (tipo "escuela") deben conservar su carrera
        if usuario[1] == "escuela" and not carrera:
            self.vista.mostrar_mensaje("Error", "Los estudiantes deben indicar su carrera")
            return

        if any(letra.isdigit() for letra in nombre):
            self.vista.mostrar_mensaje("Error", "El nombre no puede contener números")
            return

        if len(telefono) != 10 or not telefono.isdigit():
            self.vista.mostrar_mensaje("Error", "El teléfono debe tener exactamente 10 números")
            return

        try:
            self.modelo_lectores.actualizar_lector(usuario[0], nombre, carrera, telefono)
            self.vista.mostrar_mensaje("Éxito", "Actualizado con éxito")
            self.buscar_usuario()
        except Exception:
            self.vista.mostrar_mensaje("Error", "Hubo un problema al actualizar")
