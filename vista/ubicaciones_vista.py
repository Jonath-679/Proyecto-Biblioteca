from PyQt6.QtCore import Qt
from vista.estilos import (
    ESTILO_MENSAJE,
    ESTILO_VENTANA,
    ajustar_y_centrar,
    aplicar_cursor_mano,
    marcar_peligro,
    marcar_secundario,
)
from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QComboBox,
    QGridLayout,
    QScrollArea,
    QSizePolicy,
    QMessageBox,
)


class VistaUbicaciones(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gestionar Mapa de Ubicaciones")
        self.setMinimumSize(620, 400)
        self.setStyleSheet(ESTILO_VENTANA)

        self.plantilla = QVBoxLayout()
        self.plantilla.setContentsMargins(20, 20, 20, 20)
        self.plantilla.setSpacing(14)

        self.controles = QHBoxLayout()
        self.controles.setSpacing(8)

        self.etiqueta_estante = QLabel("Estante actual:")
        self.combo_estante = QComboBox()
        self.combo_estante.setMinimumWidth(65)

        self.boton_nueva_separacion = QPushButton("Añadir separación")
        self.boton_eliminar_separacion = QPushButton("Borrar última separación")
        self.boton_nuevo_estante = QPushButton("Crear nuevo estante")
        self.boton_eliminar_estante = QPushButton("Borrar estante")

        marcar_secundario(self.boton_nueva_separacion)
        marcar_secundario(self.boton_eliminar_separacion)
        marcar_secundario(self.boton_nuevo_estante)
        marcar_peligro(self.boton_eliminar_estante)

        for boton in (
            self.boton_nueva_separacion,
            self.boton_eliminar_separacion,
            self.boton_nuevo_estante,
            self.boton_eliminar_estante,
        ):
            boton.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)

        self.controles.addWidget(self.etiqueta_estante)
        self.controles.addWidget(self.combo_estante)
        self.controles.addWidget(self.boton_nueva_separacion)
        self.controles.addWidget(self.boton_eliminar_separacion)
        self.controles.addWidget(self.boton_nuevo_estante)
        self.controles.addWidget(self.boton_eliminar_estante)

        self.plantilla.addLayout(self.controles)

        self.area_scroll = QScrollArea()
        self.area_scroll.setWidgetResizable(True)

        self.contenedor_mapa = QWidget()
        self.cuadricula_mapa = QGridLayout()
        self.cuadricula_mapa.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignHCenter)
        self.cuadricula_mapa.setHorizontalSpacing(48)
        self.cuadricula_mapa.setVerticalSpacing(10)

        self.contenedor_mapa.setLayout(self.cuadricula_mapa)
        self.area_scroll.setWidget(self.contenedor_mapa)
        self.plantilla.addWidget(self.area_scroll, stretch=1)

        self.setLayout(self.plantilla)
        ajustar_y_centrar(self, 780, 600)
        aplicar_cursor_mano(self)

    def mostrar_mensaje(self, titulo, mensaje):
        caja = QMessageBox(self)
        caja.setWindowTitle(titulo)
        caja.setText(mensaje)
        caja.setStyleSheet(ESTILO_MENSAJE)
        caja.exec()
