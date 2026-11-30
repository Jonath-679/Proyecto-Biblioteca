import os
from vista.recibir_libros_vista import VistaRecibirLibros
from modelo.modelos import ModeloLectores, ModeloPrestamos
from rutas import RUTA_SONIDO_EXITO
from PyQt6.QtWidgets import QCheckBox
from PyQt6.QtMultimedia import QSoundEffect
from PyQt6.QtCore import Qt, QUrl
from modelo.reglas import calcular_retraso_y_multa, FORMATO_FECHA_HORA
from datetime import datetime


# clase que controla la devolucion de libros
class ControladorRecibirLibros:

    # inicia vista modelos y datos
    def __init__(self, controlador_principal):
        self.vista = VistaRecibirLibros()
        self.controlador_principal = controlador_principal
        self.modelo_lectores = ModeloLectores()
        self.modelo_prestamos = ModeloPrestamos()

        # lista para guardar checkbox de libros
        self.checkboxes_libros = []

        # crea sonido de exito
        self.sonido_exito = QSoundEffect()

        # carga sonido (ruta portable) solo si el archivo existe
        if os.path.exists(RUTA_SONIDO_EXITO):
            self.sonido_exito.setSource(QUrl.fromLocalFile(RUTA_SONIDO_EXITO))

        # conecta eventos con funciones
        self.vista.boton_buscar.clicked.connect(self.buscar_usuario)
        self.vista.entrada_buscar.textChanged.connect(self.buscar_usuario)
        self.vista.combo_usuarios.currentIndexChanged.connect(self.cargar_libros_usuario)
        self.vista.boton_devolver.clicked.connect(self.procesar_devolucion)

        # carga usuarios al iniciar
        self.buscar_usuario()

    # busca usuarios con prestamos activos
    def buscar_usuario(self):
        texto = self.vista.entrada_buscar.text().strip().upper()
        usuarios = self.modelo_lectores.buscar_lectores_con_prestamos(texto)

        self.vista.combo_usuarios.blockSignals(True)
        self.vista.combo_usuarios.clear()

        if usuarios:
            for u in usuarios:
                self.vista.combo_usuarios.addItem(f"{u[3]} - {u[2]}", u[0])
        else:
            self.vista.combo_usuarios.addItem("Nadie debe libros con ese dato", None)

        self.vista.combo_usuarios.blockSignals(False)
        self.cargar_libros_usuario()

    # carga libros prestados del usuario
    def cargar_libros_usuario(self):
        for i in reversed(range(self.vista.contenedor_libros.count())):
            widget = self.vista.contenedor_libros.itemAt(i).widget()
            if widget:
                widget.setParent(None)

        self.checkboxes_libros.clear()

        id_lector = self.vista.combo_usuarios.currentData()
        if not id_lector:
            return

        prestamos = self.modelo_prestamos.obtener_prestamos_activos(id_lector)

        if prestamos:
            meses = [
                "enero", "febrero", "marzo", "abril", "mayo", "junio",
                "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"
            ]

            for p in prestamos:
                fecha_obj = datetime.strptime(p[3], "%Y-%m-%d %H:%M:%S")
                dia = fecha_obj.day
                mes = meses[fecha_obj.month - 1]
                ano = fecha_obj.year
                sufijo = "am" if fecha_obj.hour < 12 else "pm"
                hora = f"{fecha_obj.strftime('%I:%M')} {sufijo}"

                texto_fecha = f"Límite hasta el {dia} de {mes} de {ano}  --  {hora}"

                check = QCheckBox(f"{p[2]} ({texto_fecha})")
                check.setCursor(Qt.CursorShape.PointingHandCursor)
                check.setProperty("id_detalle", p[0])
                check.setProperty("id_libro", p[1])
                check.setProperty("fecha_limite", p[3])

                self.vista.contenedor_libros.addWidget(check)
                self.checkboxes_libros.append(check)
        else:
            self.vista.mostrar_mensaje(
                "Aviso",
                "Este usuario no tiene libros pendientes por devolver"
            )

    # procesa devolucion de libros
    def procesar_devolucion(self):
        id_lector = self.vista.combo_usuarios.currentData()
        if not id_lector:
            return

        seleccionados = [cb for cb in self.checkboxes_libros if cb.isChecked()]

        if not seleccionados:
            self.vista.mostrar_mensaje(
                "Aviso",
                "Ponle palomita al menos a un libro para devolver"
            )
            return

        total_multa = 0.0
        libros_devueltos = 0
        hubo_castigo = False

        ahora = datetime.now()

        for check in seleccionados:
            id_detalle = check.property("id_detalle")
            id_libro = check.property("id_libro")
            fecha_limite_str = check.property("fecha_limite")

            limite = datetime.strptime(fecha_limite_str, FORMATO_FECHA_HORA)
            dias_retraso, multa, aplicar_castigo = calcular_retraso_y_multa(limite, ahora)

            total_multa += multa
            if aplicar_castigo:
                hubo_castigo = True

            self.modelo_prestamos.devolver_libro(
                id_detalle,
                id_libro,
                multa,
                dias_retraso,
                id_lector,
                aplicar_castigo
            )
            libros_devueltos += 1

        self.sonido_exito.play()

        if libros_devueltos == 1:
            mensaje = "Se devolvió 1 libro con éxito."
        else:
            mensaje = f"Se devolvieron {libros_devueltos} libros con éxito."

        if total_multa > 0:
            mensaje += f"\n\nATENCIÓN: Multa total a pagar de ${total_multa:.2f} pesos."

        if hubo_castigo:
            mensaje += "\n\nEl usuario ha sido bloqueado por 1 semana por exceder 2 días de retraso."

        self.vista.mostrar_mensaje("Resumen de Devolución", mensaje)
        self.controlador_principal.cargar_libros_inicio()
        self.vista.close()
