import os
from vista.estilos import marcar_secundario
from vista.prestar_vista import VistaPrestar
from modelo.modelos import ModeloLectores, ModeloPrestamos
from rutas import RUTA_SONIDO_EXITO
from PyQt6.QtWidgets import QHBoxLayout, QLabel, QSpinBox, QWidget, QPushButton
from PyQt6.QtMultimedia import QSoundEffect
from PyQt6.QtCore import Qt, QUrl


# clase que controla la ventana de prestamos
class ControladorPrestar:

    # inicia vista modelos y datos
    def __init__(self, libros_a_prestar, controlador_principal):
        self.vista = VistaPrestar()
        self.libros_a_prestar = libros_a_prestar
        self.controlador_principal = controlador_principal
        self.modelo_lectores = ModeloLectores()
        self.modelo_prestamos = ModeloPrestamos()

        # lista para guardar spinbox de dias
        self.spinboxes_dias = []

        # crea sonido de exito
        self.sonido_exito = QSoundEffect()

        # carga sonido (ruta portable) solo si el archivo existe
        if os.path.exists(RUTA_SONIDO_EXITO):
            self.sonido_exito.setSource(QUrl.fromLocalFile(RUTA_SONIDO_EXITO))

        # conecta botones y eventos
        self.vista.boton_buscar.clicked.connect(self.buscar_usuario)
        self.vista.entrada_buscar.textChanged.connect(self.buscar_usuario)
        self.vista.boton_confirmar.clicked.connect(self.confirmar_prestamo)
        self.vista.boton_vaciar.clicked.connect(self.vaciar_carrito)

        # carga libros y usuarios
        self.cargar_libros_ui()
        self.buscar_usuario()

    # carga libros en la interfaz
    def cargar_libros_ui(self):

        # recorre libros seleccionados
        for libro in self.libros_a_prestar:

            # contenedor de la fila (permite quitarla despues)
            contenedor_fila = QWidget()

            # crea fila horizontal
            fila = QHBoxLayout(contenedor_fila)
            fila.setContentsMargins(0, 0, 0, 0)
            fila.setSpacing(8)

            # crea etiqueta con nombre del libro
            etiqueta = QLabel(f"{libro[1]}")
            etiqueta.setWordWrap(True)

            # crea selector de dias
            spinbox = QSpinBox()
            spinbox.setMinimum(1)
            spinbox.setMaximum(30)
            spinbox.setPrefix("Días: ")

            # guarda id del libro
            spinbox.setProperty("id_libro", libro[0])

            # boton para quitar este libro del carrito
            boton_quitar = QPushButton("Quitar")
            boton_quitar.setCursor(Qt.CursorShape.PointingHandCursor)
            marcar_secundario(boton_quitar)
            boton_quitar.clicked.connect(
                lambda checked, id_l=libro[0], c=contenedor_fila, s=spinbox: self.quitar_libro(id_l, c, s)
            )

            # agrega elementos a la fila
            fila.addWidget(etiqueta, stretch=1)
            fila.addWidget(spinbox)
            fila.addWidget(boton_quitar)

            # agrega fila al contenedor
            self.vista.contenedor_libros.addWidget(contenedor_fila)

            # guarda spinbox en la lista
            self.spinboxes_dias.append(spinbox)

    # quita un libro del carrito desde esta ventana
    def quitar_libro(self, id_libro, contenedor_fila, spinbox):
        self.controlador_principal.quitar_del_carrito(id_libro, desde_ventana_prestar=True)
        if spinbox in self.spinboxes_dias:
            self.spinboxes_dias.remove(spinbox)
        contenedor_fila.setParent(None)

        # si ya no quedan libros se cierra la ventana
        if not self.spinboxes_dias:
            self.vista.close()

    # actualiza las filas si un libro del carrito se edito o elimino desde otra ventana
    def sincronizar_libros(self, nuevos_libros):
        dias_previos = {
            spin.property("id_libro"): spin.value() for spin in self.spinboxes_dias
        }
        for i in reversed(range(self.vista.contenedor_libros.count())):
            w = self.vista.contenedor_libros.itemAt(i).widget()
            if w is not None:
                w.setParent(None)
        self.spinboxes_dias.clear()
        self.libros_a_prestar = list(nuevos_libros)

        if not self.libros_a_prestar:
            self.vista.close()
            return

        self.cargar_libros_ui()
        for spin in self.spinboxes_dias:
            id_l = spin.property("id_libro")
            if id_l in dias_previos:
                spin.setValue(dias_previos[id_l])

    # vacia el carrito completo y cierra la ventana
    def vaciar_carrito(self):
        self.controlador_principal.vaciar_carrito()
        self.vista.close()

    # busca usuarios en la base de datos
    def buscar_usuario(self):
        texto = self.vista.entrada_buscar.text().strip().upper()
        usuarios = self.modelo_lectores.buscar_lectores(texto)

        self.vista.combo_usuarios.blockSignals(True)
        self.vista.combo_usuarios.clear()

        if usuarios:
            for u in usuarios:
                self.vista.combo_usuarios.addItem(f"{u[3]} - {u[2]}", u[0])
        else:
            self.vista.combo_usuarios.addItem("No se encontraron usuarios", None)

        self.vista.combo_usuarios.blockSignals(False)

    # confirma el prestamo de libros
    def confirmar_prestamo(self):
        id_lector = self.vista.combo_usuarios.currentData()

        if not id_lector:
            self.vista.mostrar_mensaje("Error", "Selecciona un usuario válido primero")
            return

        # verifica que el usuario no este castigado
        castigo = self.modelo_lectores.obtener_castigo(id_lector)
        if castigo:
            self.vista.mostrar_mensaje(
                "Usuario Bloqueado",
                f"Este usuario está castigado hasta el {castigo} por entregar con retraso, no puede pedir libros."
            )
            return

        lista_prestamo = []
        for spin in self.spinboxes_dias:
            id_libro = spin.property("id_libro")
            dias = spin.value()
            lista_prestamo.append((id_libro, dias))

        try:
            self.modelo_prestamos.registrar_prestamo(id_lector, lista_prestamo)
        except ValueError as e:
            self.vista.mostrar_mensaje("Error", f"No se pudo registrar el préstamo: {e}")
            return
        except Exception:
            self.vista.mostrar_mensaje("Error", "Hubo un error al registrar el préstamo")
            return

        self.sonido_exito.play()
        self.vista.mostrar_mensaje("Éxito", "Préstamo registrado. El tiempo comenzó a correr.")
        self.controlador_principal.vaciar_carrito()
        self.controlador_principal.cargar_libros_inicio()
        self.vista.close()
