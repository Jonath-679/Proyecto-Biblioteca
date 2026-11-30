from vista.estilos import ESTILO_MENSAJE, aplicar_cursor_mano, marcar_peligro
from vista.ubicaciones_vista import VistaUbicaciones
from modelo.modelos import ModeloUbicaciones, ModeloLibros
from PyQt6.QtWidgets import QPushButton, QLabel, QDialog, QVBoxLayout, QComboBox, QMessageBox
from PyQt6.QtCore import Qt


class ControladorUbicaciones:
    def __init__(self, controlador_principal=None):
        self.vista = VistaUbicaciones()
        self.controlador_principal = controlador_principal
        self.modelo_ubicaciones = ModeloUbicaciones()
        self.modelo_libros = ModeloLibros()

        self.ubicaciones = []
        self.estantes = []

        self.vista.combo_estante.currentIndexChanged.connect(self.dibujar_mapa)
        self.vista.boton_nueva_separacion.clicked.connect(self.agregar_separacion)
        self.vista.boton_eliminar_separacion.clicked.connect(self.eliminar_separacion)
        self.vista.boton_nuevo_estante.clicked.connect(self.crear_estante)
        self.vista.boton_eliminar_estante.clicked.connect(self.eliminar_estante)

        self.cargar_datos()

    def cargar_datos(self, estante_mantener=None):
        if not estante_mantener:
            estante_mantener = self.vista.combo_estante.currentText()

        self.ubicaciones = self.modelo_ubicaciones.obtener_ubicaciones()
        estantes_set = set()
        for ubi in self.ubicaciones:
            estantes_set.add(ubi[1])

        self.estantes = sorted(list(estantes_set))

        self.vista.combo_estante.blockSignals(True)
        self.vista.combo_estante.clear()
        self.vista.combo_estante.addItems(self.estantes)

        if estante_mantener in self.estantes:
            self.vista.combo_estante.setCurrentText(estante_mantener)

        self.vista.combo_estante.blockSignals(False)

        if self.estantes:
            self.dibujar_mapa()
        else:
            for i in reversed(range(self.vista.cuadricula_mapa.count())):
                widget = self.vista.cuadricula_mapa.itemAt(i).widget()
                if widget:
                    widget.setParent(None)

    def dibujar_mapa(self):
        for i in reversed(range(self.vista.cuadricula_mapa.count())):
            widget = self.vista.cuadricula_mapa.itemAt(i).widget()
            if widget:
                widget.setParent(None)

        estante_actual = self.vista.combo_estante.currentText()
        if not estante_actual:
            return

        eti_lado1 = QLabel("Lado 1 (Izquierdo)")
        eti_lado1.setStyleSheet("font-weight: bold; color: #cccccc;")
        eti_lado1.setAlignment(Qt.AlignmentFlag.AlignCenter)
        eti_lado2 = QLabel("Lado 2 (Derecho)")
        eti_lado2.setStyleSheet("font-weight: bold; color: #cccccc;")
        eti_lado2.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.vista.cuadricula_mapa.addWidget(eti_lado1, 0, 0)
        self.vista.cuadricula_mapa.addWidget(eti_lado2, 0, 1)

        ubis_estante = [u for u in self.ubicaciones if u[1] == estante_actual]

        for ubi in ubis_estante:
            lado = int(ubi[2])
            separacion = int(ubi[3])

            texto_boton = f"{estante_actual}{lado}-{separacion}"
            boton = QPushButton(texto_boton)
            boton.setFixedSize(160, 56)
            boton.setCursor(Qt.CursorShape.PointingHandCursor)
            boton.setToolTip(f"Estante {estante_actual}, Lado {lado}, Separación {separacion}")
            boton.setStyleSheet("""
                QPushButton {
                    background-color: #1f2d36;
                    color: #d0e8f2;
                    font-weight: bold;
                    border-radius: 6px;
                    border: 2px solid #3d6a80;
                }
                QPushButton:hover {
                    background-color: #2a3f4d;
                    border: 2px solid #E50914;
                }
            """)

            columna_grid = 0 if lado == 1 else 1
            self.vista.cuadricula_mapa.addWidget(boton, separacion, columna_grid)

    def agregar_separacion(self):
        estante_actual = self.vista.combo_estante.currentText()
        if not estante_actual:
            return

        ubis_estante = [u for u in self.ubicaciones if u[1] == estante_actual]
        separaciones = [int(u[3]) for u in ubis_estante]

        nueva_sep = 1
        if separaciones:
            nueva_sep = max(separaciones) + 1

        self.modelo_ubicaciones.anadir_ubicacion(estante_actual, '1', nueva_sep)
        self.modelo_ubicaciones.anadir_ubicacion(estante_actual, '2', nueva_sep)

        self.cargar_datos(estante_actual)

    def eliminar_separacion(self):
        estante_actual = self.vista.combo_estante.currentText()
        if not estante_actual:
            return

        ubis_estante = [u for u in self.ubicaciones if u[1] == estante_actual]
        if not ubis_estante:
            return

        separaciones = [int(u[3]) for u in ubis_estante]
        max_sep = max(separaciones)

        ids_viejas = self.modelo_ubicaciones.obtener_ids_separacion(estante_actual, max_sep)
        libros_afectados = self.modelo_libros.obtener_libros_por_ubicaciones(ids_viejas)

        if libros_afectados:
            dialogo = QDialog(self.vista)
            dialogo.setWindowTitle("Libros Detectados")
            dialogo.setStyleSheet(self.vista.styleSheet())
            layout = QVBoxLayout()
            layout.setContentsMargins(20, 18, 20, 18)
            layout.setSpacing(10)
            layout.addWidget(QLabel(f"Hay {len(libros_afectados)} libro(s) en esta fila. ¿A dónde los movemos?"))

            combo = QComboBox()
            todas = self.modelo_ubicaciones.obtener_ubicaciones()
            for u in todas:
                if u[0] not in ids_viejas:
                    combo.addItem(f"Estante {u[1]} Lado {u[2]} Sep {u[3]}", u[0])
            layout.addWidget(combo)

            btn_mover = QPushButton("Mover y borrar fila")
            btn_ignorar = QPushButton("Ignorar y borrar (quedarán sin ubicación)")
            marcar_peligro(btn_ignorar)

            if combo.count() == 0:
                combo.addItem("No hay otras ubicaciones disponibles", None)
                btn_mover.setEnabled(False)

            def mover():
                destino = combo.currentData()
                if destino is None:
                    return
                self.modelo_libros.mover_libros_masivo(ids_viejas, destino)
                self.modelo_ubicaciones.eliminar_ultima_separacion(estante_actual)
                dialogo.accept()
                self.cargar_datos(estante_actual)
                if self.controlador_principal is not None:
                    self.controlador_principal.cargar_libros_inicio()
                self.vista.mostrar_mensaje("Éxito", "Fila borrada y libros reubicados")

            def ignorar():
                self.modelo_libros.mover_libros_masivo(ids_viejas, None)
                self.modelo_ubicaciones.eliminar_ultima_separacion(estante_actual)
                dialogo.accept()
                self.cargar_datos(estante_actual)
                if self.controlador_principal is not None:
                    self.controlador_principal.cargar_libros_inicio()
                self.vista.mostrar_mensaje("Éxito", "Fila borrada. Los libros quedaron sin ubicación")

            btn_mover.clicked.connect(mover)
            btn_ignorar.clicked.connect(ignorar)
            layout.addWidget(btn_mover)
            layout.addWidget(btn_ignorar)
            dialogo.setLayout(layout)
            aplicar_cursor_mano(dialogo)
            dialogo.exec()
        else:
            self.modelo_ubicaciones.eliminar_ultima_separacion(estante_actual)
            self.cargar_datos(estante_actual)

    def crear_estante(self):
        if not self.estantes:
            nuevo_nombre = "A"
        else:
            ultimo_estante = self.estantes[-1]
            # los estantes se nombran con letras A-Z
            if ultimo_estante >= "Z":
                self.vista.mostrar_mensaje("Aviso", "Ya se llegó al estante Z, no se pueden crear más")
                return
            nuevo_nombre = chr(ord(ultimo_estante) + 1)

        self.modelo_ubicaciones.anadir_ubicacion(nuevo_nombre, '1', 1)
        self.modelo_ubicaciones.anadir_ubicacion(nuevo_nombre, '2', 1)
        self.cargar_datos(nuevo_nombre)

    def eliminar_estante(self):
        estante_actual = self.vista.combo_estante.currentText()
        if not estante_actual:
            return

        # pide confirmacion (antes se borraba sin preguntar)
        libros = self.modelo_ubicaciones.contar_libros_estante(estante_actual)
        texto = f"¿Seguro que quieres borrar el estante {estante_actual}?"
        if libros:
            texto += f"\n\n{libros} libro(s) quedarán sin ubicación asignada."

        caja = QMessageBox(self.vista)
        caja.setWindowTitle("Confirmar")
        caja.setText(texto)
        caja.setStandardButtons(QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        caja.setStyleSheet(ESTILO_MENSAJE)
        if caja.exec() != int(QMessageBox.StandardButton.Yes):
            return

        self.modelo_ubicaciones.eliminar_estante(estante_actual)
        if self.controlador_principal is not None:
            self.controlador_principal.cargar_libros_inicio()
        self.vista.mostrar_mensaje("Éxito", f"Se eliminó el estante {estante_actual} con todos sus espacios")
        self.cargar_datos()
