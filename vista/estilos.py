"""
estilos.py
==========
Estilos visuales compartidos por todas las ventanas (tema oscuro).

Los colores base del sistema son:
  - fondo ........ #141414
  - campos ....... #2b2b2b
  - acento rojo .. #E50914

Los botones normales son rojos. Para botones secundarios (gris) o de
peligro (rojo oscuro) se usan las funciones marcar_secundario() y
marcar_peligro(), que asignan una propiedad que el estilo reconoce
(asi tambien responden al pasar el mouse).
"""

COLOR_FONDO = "#141414"
COLOR_TARJETA = "#2F2F2F"
COLOR_CAMPO = "#2b2b2b"
COLOR_BORDE = "#444444"
COLOR_ACENTO = "#E50914"
COLOR_ACENTO_HOVER = "#f40612"
COLOR_TEXTO = "#ffffff"
COLOR_TEXTO_SUAVE = "#aaaaaa"

# estilo general de las ventanas
ESTILO_VENTANA = """
    QWidget {
        background-color: #141414;
        color: #ffffff;
        font-family: "Segoe UI", Arial, Helvetica, sans-serif;
        font-size: 14px;
    }

    QLabel {
        background-color: transparent;
        color: #dddddd;
    }

    QLineEdit, QComboBox, QSpinBox {
        background-color: #2b2b2b;
        border: 1px solid #444444;
        border-radius: 6px;
        padding: 8px;
        font-size: 14px;
        color: #ffffff;
        selection-background-color: #E50914;
    }

    QLineEdit:focus, QComboBox:focus, QSpinBox:focus {
        border: 1px solid #E50914;
    }

    QLineEdit:disabled, QComboBox:disabled, QSpinBox:disabled {
        background-color: #1f1f1f;
        color: #777777;
    }

    QComboBox::drop-down {
        border: none;
        width: 26px;
    }

    QComboBox QAbstractItemView {
        background-color: #2b2b2b;
        color: #ffffff;
        border: 1px solid #444444;
        selection-background-color: #E50914;
        outline: 0;
    }

    QPushButton {
        background-color: #E50914;
        color: #ffffff;
        font-weight: bold;
        font-size: 14px;
        border: none;
        border-radius: 6px;
        padding: 9px 16px;
    }

    QPushButton:hover {
        background-color: #f40612;
    }

    QPushButton:pressed {
        background-color: #b20710;
    }

    QPushButton:disabled {
        background-color: #3a3a3a;
        color: #777777;
    }

    QPushButton[variante="secundario"] {
        background-color: #333333;
    }

    QPushButton[variante="secundario"]:hover {
        background-color: #444444;
    }

    QPushButton[variante="secundario"]:pressed {
        background-color: #2a2a2a;
    }

    QPushButton[variante="peligro"] {
        background-color: #7a0000;
    }

    QPushButton[variante="peligro"]:hover {
        background-color: #9b0000;
    }

    QPushButton[variante="peligro"]:pressed {
        background-color: #5c0000;
    }

    QCheckBox {
        padding: 6px;
        spacing: 10px;
    }

    QCheckBox::indicator {
        width: 18px;
        height: 18px;
        background-color: #2b2b2b;
        border: 2px solid #888888;
        border-radius: 4px;
    }

    QCheckBox::indicator:hover {
        border-color: #E50914;
    }

    QCheckBox::indicator:checked {
        background-color: #E50914;
        border-color: #E50914;
    }

    QScrollArea {
        border: none;
    }

    QScrollBar:vertical {
        background: #141414;
        width: 12px;
        margin: 0;
    }

    QScrollBar::handle:vertical {
        background: #333333;
        border-radius: 6px;
        min-height: 30px;
    }

    QScrollBar::handle:vertical:hover {
        background: #555555;
    }

    QScrollBar:horizontal {
        background: #141414;
        height: 12px;
        margin: 0;
    }

    QScrollBar::handle:horizontal {
        background: #333333;
        border-radius: 6px;
        min-width: 30px;
    }

    QScrollBar::handle:horizontal:hover {
        background: #555555;
    }

    QScrollBar::add-line, QScrollBar::sub-line {
        width: 0;
        height: 0;
    }

    QToolTip {
        background-color: #2b2b2b;
        color: #ffffff;
        border: 1px solid #E50914;
    }
"""

# igual que el general, pero con etiquetas pequenas para formularios
ESTILO_FORMULARIO = ESTILO_VENTANA + """
    QLabel {
        font-size: 12px;
        font-weight: bold;
        color: #aaaaaa;
    }
"""

# estilo de las ventanas emergentes de aviso, error o confirmacion
ESTILO_MENSAJE = """
    QMessageBox {
        background-color: #2b2b2b;
    }

    QLabel {
        color: #ffffff;
        font-size: 14px;
        background-color: transparent;
    }

    QPushButton {
        background-color: #E50914;
        color: #ffffff;
        font-weight: bold;
        border: none;
        border-radius: 6px;
        padding: 8px 18px;
        min-width: 70px;
    }

    QPushButton:hover {
        background-color: #f40612;
    }
"""


def _marcar(boton, variante):
    """Asigna una variante visual a un boton y refresca su estilo."""
    boton.setProperty("variante", variante)
    # vuelve a aplicar el estilo para que reconozca la propiedad
    boton.style().unpolish(boton)
    boton.style().polish(boton)


def marcar_secundario(boton):
    """Boton gris para acciones secundarias."""
    _marcar(boton, "secundario")


def marcar_peligro(boton):
    """Boton rojo oscuro para acciones destructivas."""
    _marcar(boton, "peligro")


def aplicar_cursor_mano(ventana):
    """Aplica cursor de mano a todos los botones de una ventana."""
    from PyQt6.QtCore import Qt
    from PyQt6.QtWidgets import QPushButton
    for boton in ventana.findChildren(QPushButton):
        boton.setCursor(Qt.CursorShape.PointingHandCursor)


def envolver_centrado(layout_interno, ancho_maximo=520, centrar_vertical=False):
    """
    Envuelve un layout en un contenedor con ancho maximo centrado para que,
    al agrandar o maximizar una ventana de formulario, los campos conserven
    proporciones agradables en lugar de estirarse de extremo a extremo.
    """
    from PyQt6.QtCore import Qt
    from PyQt6.QtWidgets import QHBoxLayout, QVBoxLayout, QWidget

    contenedor = QWidget()
    contenedor.setMaximumWidth(ancho_maximo)
    contenedor.setLayout(layout_interno)

    fila = QHBoxLayout()
    fila.setContentsMargins(0, 0, 0, 0)
    fila.setSpacing(0)
    fila.addStretch(1)
    fila.addWidget(contenedor, stretch=1000)
    fila.addStretch(1)

    raiz = QVBoxLayout()
    raiz.setContentsMargins(0, 0, 0, 0)
    if centrar_vertical:
        raiz.addStretch(1)
        raiz.addLayout(fila)
        raiz.addStretch(1)
    else:
        raiz.addLayout(fila, stretch=1)
    return raiz


def ajustar_y_centrar(ventana, ancho_ideal, alto_ideal, referencia=None):
    """
    Ajusta el tamano inicial de la ventana respetando el espacio real del
    monitor (para que nunca se salga en pantallas pequenas) y la centra.
    """
    from PyQt6.QtGui import QGuiApplication

    pantalla = ventana.screen() or QGuiApplication.primaryScreen()
    if pantalla is not None:
        disponible = pantalla.availableGeometry()
        ancho = min(ancho_ideal, max(320, disponible.width() - 40))
        alto = min(alto_ideal, max(300, disponible.height() - 50))
        ventana.resize(ancho, alto)

        if referencia is not None and referencia.isVisible():
            centro = referencia.frameGeometry().center()
        else:
            centro = disponible.center()

        x = max(disponible.left() + 10, min(centro.x() - ancho // 2, disponible.right() - ancho - 10))
        y = max(disponible.top() + 10, min(centro.y() - alto // 2, disponible.bottom() - alto - 10))
        ventana.move(x, y)
    else:
        ventana.resize(ancho_ideal, alto_ideal)
