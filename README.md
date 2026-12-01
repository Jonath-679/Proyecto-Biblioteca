# Documentación Técnica, Plan de Pruebas y Manual de Usuario
## Sistema de Gestión de Biblioteca Universitaria

---

### Portada del Proyecto

| Campo | Detalle |
| :--- | :--- |
| **Institución** | Centro Universitario de los Valles |
| **Asignatura** | Ingeniería de Software |
| **Docente** | Luis Alberto Luquin Pérez |
| **Nombre del Sistema** | Sistema de Gestión de Biblioteca Universitaria |
| **Equipo de Desarrollo** | Equipo 4 |
| **Fecha** | 30 de noviembre de 2026 |

#### Integrantes del Equipo

| Nombre Completo | Código de Estudiante |
| :--- | :---: |
| Jonathan Rafael Arreola Ramírez | `220409428` |
| Ramiro Miguel Beas Flores | `224063224` |
| Leonardo Yhael Barragán Manuel | `224063275` |
| José Luis Soto Ramos | `218405768` |

#### Ficha Técnica del Sistema

| Atributo | Especificación |
| :--- | :--- |
| **Tipo de Aplicación** | Aplicación de escritorio multiplataforma (principalmente Windows 10/11, compatible con Linux y macOS) |
| **Lenguaje e Interfaz Gráfica** | Python 3 (3.9+) y PyQt6 |
| **Base de Datos** | SQLite 3 (archivo local, sin servidor externo) |
| **Arquitectura** | Modelo–Vista–Controlador (MVC) |
| **Metodología de Desarrollo** | Iterativa e Incremental (organizada en 3 semanas) |
| **Framework de Pruebas** | `unittest` (incluido en Python) |
| **Forma de Distribución** | Carpeta portable (`iniciar.bat` / `iniciar.sh`) o ejecutable `.exe` (PyInstaller) |

---

## Tabla de Contenido

1. [Introducción y Justificación](#1-introducción-y-justificación)
   - 1.1 [Antecedentes y Planteamiento del Problema](#11-antecedentes-y-planteamiento-del-problema)
   - 1.2 [Justificación del Proyecto](#12-justificación-del-proyecto)
   - 1.3 [Objetivos](#13-objetivos)
   - 1.4 [Alcance del Sistema](#14-alcance-del-sistema)
2. [Metodología de Desarrollo y Cronograma](#2-metodología-de-desarrollo-y-cronograma)
   - 2.1 [Metodología Utilizada](#21-metodología-utilizada)
   - 2.2 [Cronograma del Proyecto (Diagrama de Gantt — 3 Semanas)](#22-cronograma-del-proyecto-diagrama-de-gantt--3-semanas)
   - 2.3 [Resumen de Hitos Semanales](#23-resumen-de-hitos-semanales)
3. [Especificación de Requisitos y Reglas de Negocio](#3-especificación-de-requisitos-y-reglas-de-negocio)
   - 3.1 [Requisitos Funcionales](#31-requisitos-funcionales)
   - 3.2 [Requisitos No Funcionales](#32-requisitos-no-funcionales)
   - 3.3 [Reglas de Negocio](#33-reglas-de-negocio)
4. [Arquitectura del Sistema y Modelado UML](#4-arquitectura-del-sistema-y-modelado-uml)
   - 4.1 [Patrón Modelo–Vista–Controlador (MVC)](#41-patrón-modelovistacontrolador-mvc)
   - 4.2 [Diagramas UML de Clases](#42-diagramas-uml-de-clases)
   - 4.3 [Diagrama de Entidades (Entidad–Relación) y Diccionario de Datos](#43-diagrama-de-entidades-entidadrelación-y-diccionario-de-datos)
   - 4.4 [Diagramas UML de Secuencia de Procesos](#44-diagramas-uml-de-secuencia-de-procesos)
   - 4.5 [Diagramas UML de Actividad](#45-diagramas-uml-de-actividad)
5. [Proceso de Implementación y Herramientas Utilizadas](#5-proceso-de-implementación-y-herramientas-utilizadas)
   - 5.1 [Herramientas y Tecnologías Utilizadas](#51-herramientas-y-tecnologías-utilizadas)
   - 5.2 [Descripción del Proceso de Implementación](#52-descripción-del-proceso-de-implementación)
   - 5.3 [Estructura de Directorios y Módulos](#53-estructura-de-directorios-y-módulos)
   - 5.4 [Diseño de Portabilidad (`rutas.py`)](#54-diseño-de-portabilidad-rutaspy)
   - 5.5 [Revisión Interna y Correcciones Aplicadas Durante el Desarrollo](#55-revisión-interna-y-correcciones-aplicadas-durante-el-desarrollo)
6. [Plan de Pruebas Unitarias, Trazabilidad y Resultados](#6-plan-de-pruebas-unitarias-trazabilidad-y-resultados)
   - 6.1 [Estrategia de Pruebas con `unittest`](#61-estrategia-de-pruebas-con-unittest)
   - 6.2 [Diseño de Pruebas Unitarias de Caja Blanca](#62-diseño-de-pruebas-unitarias-de-caja-blanca)
   - 6.3 [Diseño de Pruebas Unitarias de Caja Negra](#63-diseño-de-pruebas-unitarias-de-caja-negra)
   - 6.4 [Matriz de Trazabilidad (Requerimiento <-> Caso de Prueba)](#64-matriz-de-trazabilidad-requerimiento---caso-de-prueba)
   - 6.5 [Resultados Obtenidos — Matriz de Cumplimiento (Cumplimiento <-> Resultado)](#65-resultados-obtenidos--matriz-de-cumplimiento-cumplimiento---resultado)
7. [Manual de Usuario (Operación del Sistema)](#7-manual-de-usuario-operación-del-sistema)
   - 7.1 [Inicio y Cierre de Sesión](#71-inicio-y-cierre-de-sesión)
   - 7.2 [Pantalla Principal y Búsqueda Inteligente](#72-pantalla-principal-y-búsqueda-inteligente)
   - 7.3 [Gestión de Libros y Portadas](#73-gestión-de-libros-y-portadas)
   - 7.4 [Registro y Edición de Lectores](#74-registro-y-edición-de-lectores)
   - 7.5 [Registro de Préstamos (Carrito)](#75-registro-de-préstamos-carrito)
   - 7.6 [Recepción de Devoluciones, Multas y Sanciones](#76-recepción-de-devoluciones-multas-y-sanciones)
   - 7.7 [Administración del Mapa de Ubicaciones](#77-administración-del-mapa-de-ubicaciones)
8. [Guía de Instalación, Portabilidad y Despliegue](#8-guía-de-instalación-portabilidad-y-despliegue)
   - 8.1 [Requisitos del Sistema](#81-requisitos-del-sistema)
   - 8.2 [Portabilidad Copiando la Carpeta (Con Python)](#82-portabilidad-copiando-la-carpeta-con-python)
   - 8.3 [Generación de Ejecutable Independiente (Sin Python)](#83-generación-de-ejecutable-independiente-sin-python)
   - 8.4 [Respaldo y Migración de Información](#84-respaldo-y-migración-de-información)
   - 8.5 [Solución de Problemas Frecuentes](#85-solución-de-problemas-frecuentes)
9. [Conclusiones y Trabajo Futuro](#9-conclusiones-y-trabajo-futuro)

---

## 1. Introducción y Justificación

### 1.1 Antecedentes y Planteamiento del Problema

Las bibliotecas universitarias son un apoyo central para el estudio y la investigación. Sin embargo, en muchos departamentos o planteles con recursos limitados, el control de libros, el registro de lectores y el seguimiento de préstamos todavía se llevan en libretas o en hojas de cálculo separadas. Esta forma de trabajo provoca varios problemas cotidianos:

- **Falta de control sobre existencias reales:** cuesta trabajo saber con certeza cuántos ejemplares siguen en estantería y cuántos están prestados.
- **Dificultad para localizar libros:** cuando un ejemplar se cambia de estante o nivel y no se actualiza su ubicación, la atención en mostrador se vuelve lenta.
- **Errores en vencimientos, multas y sanciones:** calcular a mano los días de retraso, el cobro correspondiente y los bloqueos temporales suele generar inconsistencias.
- **Dependencia de infraestructura costosa:** muchos sistemas comerciales o web requieren servidores propios, bases de datos externas y soporte técnico para instalarse o moverse a otra computadora.

### 1.2 Justificación del Proyecto

Crear el **Sistema de Gestión de Biblioteca Universitaria** como una aplicación de escritorio ligera y portable atiende directamente el trabajo diario del mostrador sin necesidad de servidores ni licencias de pago. Usando **Python 3**, **PyQt6** y **SQLite 3**, el sistema aporta cuatro ventajas prácticas:

1. **Interfaz cómoda y clara:** diseño en tema oscuro con buen contraste para facilitar su uso durante jornadas largas en mostrador.
2. **Base de datos local y segura:** toda la información se guarda en un solo archivo (`biblioteca.db`) sin depender de conexión a internet ni de servidores externos.
3. **Portabilidad sencilla:** se puede trasladar el programa completo junto con sus libros, portadas y registros a otra computadora con Windows o Linux solo copiando su carpeta, o generando una versión ejecutable `.exe`.
4. **Fácil mantenimiento y verificación:** al estar organizado en capas bajo el patrón MVC, es sencillo hacer mejoras y comprobar su funcionamiento mediante pruebas unitarias con `unittest`.

### 1.3 Objetivos

#### Objetivo General
Desarrollar una aplicación de escritorio confiable, sencilla de usar y portable que automatice el inventario de libros, su ubicación física en estantes, el registro de lectores y el proceso completo de préstamos y devoluciones de una biblioteca universitaria.

#### Objetivos Específicos
1. Centralizar el catálogo de libros con todos sus datos (título, código único, autor, páginas, copias totales y disponibles, ubicación física, etiquetas temáticas y portada).
2. Integrar un buscador en tiempo real por título, código o etiqueta que además sugiera libros relacionados con temas similares.
3. Administrar el padrón de lectores separando a estudiantes (`escuela`: código de estudiante y carrera) del público externo (`publico general`: CURP), evitando registros duplicados.
4. Gestionar los préstamos mediante un carrito de hasta 3 libros con plazos individuales (de 1 a 30 días), verificando que haya copias disponibles y que el lector no esté bloqueado.
5. Automatizar la recepción de devoluciones, el conteo de días de retraso (con 5 horas de tolerancia), el cálculo de multas y la aplicación de bloqueos temporales cuando el atraso supera los 2 días.
6. Ofrecer un mapa visual de estantes, lados y separaciones que permita reubicar libros en grupo cuando se modifica la estantería.
7. Asegurar la portabilidad y calidad del sistema mediante rutas relativas, creación automática de la base de datos, lanzadores para Windows/Linux y una suite de pruebas unitarias con `unittest`.

### 1.4 Alcance del Sistema

**Qué incluye esta versión:**
- Inicio de sesión para el personal bibliotecario.
- Alta, consulta, edición y eliminación protegida de libros, junto con etiquetas y portadas (`.png`, `.jpg`, `.jpeg`).
- Registro, búsqueda y edición de lectores (estudiantes y público general).
- Mapa configurable de estantes (`A`–`Z`), lados (`1` y `2`) y separaciones numéricas, con opción para mover libros en bloque.
- Préstamos con carrito (máximo 3 libros por operación, de 1 a 30 días por libro).
- Devoluciones totales o parciales con cálculo automático de multas (\$20.00 MXN por día de retraso) y bloqueo por 7 días si el retraso pasa de 2 días.
- Sonido de confirmación al prestar o devolver y ventana de aviso con detalle del error si ocurre un fallo inesperado.
- Funcionamiento portable en Windows y Linux (y compatible con macOS), generación opcional de `.exe` y suite automatizada de pruebas unitarias en `unittest` (caja blanca y caja negra).

**Qué queda fuera de esta versión (se contempla como trabajo futuro en la Sección 9):**
- Uso simultáneo desde varias computadoras en red (arquitectura cliente-servidor).
- Impresión de tickets físicos o exportación de reportes a PDF/Excel.
- Portal web público para que los estudiantes consulten el catálogo en línea.

---

## 2. Metodología de Desarrollo y Cronograma

### 2.1 Metodología Utilizada

El proyecto se desarrolló con una **Metodología Iterativa e Incremental**, organizada en **3 ciclos semanales** (una entrega funcional al final de cada semana). Se eligió este enfoque porque se adapta muy bien a un plazo de 3 semanas y al patrón MVC del sistema:

- **Avances visibles cada semana:** en lugar de esperar hasta el final para ver el programa funcionando, cada semana cierra con módulos completos y probables.
- **Trabajo ordenado por módulos:** al separar vistas, controladores y base de datos, es posible agregar nuevas funciones (por ejemplo, préstamos o ubicaciones) sin descompaginar lo que ya estaba hecho.
- **Corrección temprana de fallos:** al revisar el avance al final de cada semana se detectan errores de lógica o validación a tiempo.
- **Facilidad para pulir al final:** deja la última semana libre para corregir detalles visuales, afinar la portabilidad, diseñar las pruebas unitarias y cerrar la documentación.

#### Ciclo de Trabajo por Semana

```mermaid
flowchart LR
    A["1. Análisis y Diseño<br/>(Requisitos, BD y UML)"] --> B["2. Programación<br/>(Modelo, Vista y Controlador)"]
    B --> C["3. Integración y Revisión<br/>(Validación funcional y pruebas)"]
    C --> D["4. Cierre del Hito<br/>(Ajustes y entregable semanal)"]
    D -.->|"Siguiente Semana"| A
```

1. **Análisis y Diseño:** definición o ajuste de requisitos (`RF`/`RNF`), reglas de negocio y diagramas UML del bloque a construir.
2. **Programación:** desarrollo de las tablas/consultas en SQLite, pantallas en PyQt6 y lógica de control en VS Code usando Git para guardar avances.
3. **Integración y Revisión:** pruebas de los flujos completos, validaciones de formularios y verificación en Windows y Linux.
4. **Cierre del Hito:** revisión del entregable de la semana y lista de mejoras para el siguiente ciclo.

---

### 2.2 Cronograma del Proyecto (Diagrama de Gantt — 3 Semanas)

El desarrollo se planificó en **3 semanas (21 días en total)** con **1 hito principal por semana**.

> **Nota sobre el eje del diagrama:** en el diagrama Gantt se muestran los días de forma relativa (`Día 01` a `Día 21`), correspondientes a Semana 1 (días 1–7), Semana 2 (días 8–14) y Semana 3 (días 15–21).

```mermaid
gantt
    title Cronograma de Desarrollo - Sistema de Biblioteca Universitaria (3 Semanas)
    dateFormat YYYY-MM-DD
    axisFormat Día %d

    section Semana 1 - Núcleo y Catálogo
    Análisis de requisitos RF/RNF y reglas de negocio      :s1_1, 2026-01-01, 2d
    Diseño MVC, BD (7 tablas) y entorno de trabajo         :s1_2, 2026-01-02, 2d
    Base de datos inicial, rutas.py y módulo de Login      :s1_3, 2026-01-03, 2d
    Catálogo principal, búsqueda y gestión de libros       :s1_4, 2026-01-05, 3d
    Hito 1 - Núcleo, BD, Acceso y Catálogo Operativo       :milestone, h1, 2026-01-07, 0d

    section Semana 2 - Operación Bibliotecaria
    Módulo de Lectores (alta, edición y validaciones)      :s2_1, 2026-01-08, 2d
    Carrito de préstamos, existencias y control castigos   :s2_2, 2026-01-10, 2d
    Recepción de devoluciones, multas y bloqueos (7 días)  :s2_3, 2026-01-12, 2d
    Mapa de ubicaciones (estantes A-Z y reubicación)       :s2_4, 2026-01-12, 3d
    Hito 2 - Módulos Operativos Completos Integrados       :milestone, h2, 2026-01-14, 0d

    section Semana 3 - Calidad, Pruebas y Entrega
    Revisión general del código y corrección de errores    :s3_1, 2026-01-15, 2d
    Scripts portables (bat/sh) y generador de .exe         :s3_2, 2026-01-17, 1d
    Diseño y desarrollo de pruebas unittest (CB y CN)      :s3_3, 2026-01-17, 2d
    Ajustes visuales menores y pruebas Windows/Linux       :s3_4, 2026-01-19, 2d
    Documentación técnica, UML, matrices y manual          :s3_5, 2026-01-19, 3d
    Hito 3 - Versión 1.0 Verificada y Documentada          :milestone, h3, 2026-01-21, 0d
```

#### Vista Tabular del Cronograma (Gantt por Semana)

| Actividad | Semana 1 (Días 1–7) | Semana 2 (Días 8–14) | Semana 3 (Días 15–21) | Resultado / Entregable |
| :--- | :---: | :---: | :---: | :--- |
| Análisis de requisitos (`RF`/`RNF`) y reglas de negocio | `██░░░░░` | `░░░░░░░` | `░░░░░░░` | Lista de requisitos y reglas |
| Diseño MVC, BD (`7 tablas`) y configuración del entorno | `░██░░░░` | `░░░░░░░` | `░░░░░░░` | Estructura base y repositorio |
| Base de datos inicial, rutas portables y módulo de Login | `░░██░░░` | `░░░░░░░` | `░░░░░░░` | `rutas.py`, `conexion.py` y acceso |
| Catálogo principal, búsqueda y gestión de libros/portadas | `░░░░███` | `░░░░░░░` | `░░░░░░░` | **Hito 1 (Fin Semana 1)** |
| Registro y edición de lectores (`escuela` y `publico general`) | `░░░░░░░` | `██░░░░░` | `░░░░░░░` | Padrón de lectores con validaciones |
| Carrito de préstamos (máx. 3), existencias y castigos | `░░░░░░░` | `░░██░░░` | `░░░░░░░` | Módulo de préstamos seguro |
| Recepción de devoluciones, cálculo de multas y bloqueos | `░░░░░░░` | `░░░░██░` | `░░░░░░░` | Módulo de devoluciones |
| Mapa de ubicaciones (`A`–`Z`) y reubicación masiva | `░░░░░░░` | `░░░░███` | `░░░░░░░` | **Hito 2 (Fin Semana 2)** |
| Revisión general del código y corrección de errores | `░░░░░░░` | `░░░░░░░` | `██░░░░░` | Bitácora de 14 correcciones |
| Scripts portables (`iniciar.bat`, `iniciar.sh`, `construir_exe.bat`) | `░░░░░░░` | `░░░░░░░` | `░░█░░░░` | Arranque portable y `.exe` |
| Diseño y desarrollo de pruebas `unittest` (CB y CN) | `░░░░░░░` | `░░░░░░░` | `░░██░░░` | Suite `tests/` y trazabilidad |
| Ajustes visuales menores y pruebas en Windows y Linux | `░░░░░░░` | `░░░░░░░` | `░░░░██░` | Validación multiplataforma |
| Documentación final (UML, matrices y manual de usuario) | `░░░░░░░` | `░░░░░░░` | `░░░░███` | **Hito 3 (Fin Semana 3)** |

### 2.3 Resumen de Hitos Semanales

| Hito | Semana | Nombre del Hito | Qué queda listo al cerrar la semana |
| :---: | :---: | :--- | :--- |
| **H1** | Semana 1 | **Núcleo, Base de Datos y Catálogo** | La base de datos se crea sola con sus datos iniciales, funciona el inicio de sesión, se muestra la cuadrícula de libros, busca por título/código/`#etiqueta` y permite gestionar libros y portadas. |
| **H2** | Semana 2 | **Operación Bibliotecaria Completa** | Quedan integrados los módulos de lectores, carrito de préstamos (validando copias y castigos), devoluciones con multas y el mapa visual de estantes. |
| **H3** | Semana 3 | **Estabilización, Pruebas y Entrega** | Código revisado y portable en Windows/Linux, lanzadores listos, suite de pruebas `unittest` (caja blanca y negra) ejecutada con 100 % de aprobación y documentación completa. |

---

## 3. Especificación de Requisitos y Reglas de Negocio

### 3.1 Requisitos Funcionales

| ID | Módulo | Descripción | Prioridad |
| :--- | :--- | :--- | :---: |
| **RF-01** | Autenticación | El sistema debe validar usuario y contraseña en la tabla `Usuarios_Admin` antes de abrir el panel principal (con clic o tecla `Enter`) y permitir cerrar sesión para volver de forma segura al acceso. | Alta |
| **RF-02** | Catálogo | El sistema debe mostrar todos los libros registrados en una cuadrícula visual adaptativa (ajustando las columnas al ancho disponible sin deformar las tarjetas) con portada, título, disponibilidad, etiquetas y acceso a detalles. | Alta |
| **RF-03** | Búsqueda | El sistema debe filtrar libros en tiempo real por título, código o `#etiqueta`, mostrando primero las coincidencias directas y después libros similares que compartan etiquetas. | Alta |
| **RF-04** | Libros | El sistema debe permitir registrar nuevos libros con código único (sin caracteres prohibidos para nombres de archivo), asignar etiquetas existentes o nuevas y adjuntar portada (`.png`, `.jpg`, `.jpeg`). | Alta |
| **RF-05** | Libros | El sistema debe permitir editar los datos de un libro (sin cambiar su código), cambiar o borrar su portada y eliminarlo solo cuando no tenga ejemplares prestados. | Alta |
| **RF-06** | Lectores | El sistema debe registrar lectores de tipo `escuela` (código de estudiante y carrera) o `publico general` (CURP), validando nombre sin números, teléfono exacto de 10 dígitos y sin identificaciones duplicadas. | Alta |
| **RF-07** | Lectores | El sistema debe permitir buscar lectores por nombre, identificación o teléfono y actualizar sus datos. | Media |
| **RF-08** | Carrito / Préstamos | El sistema debe permitir agregar hasta 3 libros distintos al carrito de préstamos, evitar libros repetidos en la misma lista, quitar ejemplares uno por uno o vaciar el carrito completo. | Alta |
| **RF-09** | Préstamos | El sistema debe permitir asignar de 1 a 30 días por cada libro del carrito, impedir préstamos a lectores con bloqueo vigente y descontar de forma segura las existencias en la base de datos. | Alta |
| **RF-10** | Devoluciones | El sistema debe mostrar únicamente a los lectores que tienen libros sin devolver y permitir registrar entregas parciales o totales. | Alta |
| **RF-11** | Multas y Castigos | Al devolver un libro fuera de tiempo, el sistema debe calcular los días de retraso (respetando 5 horas de tolerancia), la multa a pagar y, si excede 2 días, aplicar un bloqueo de 7 días al lector. | Alta |
| **RF-12** | Ubicaciones | El sistema debe mostrar cada estante dividido en Lado 1 (Izquierdo) y Lado 2 (Derecho), permitiendo crear o eliminar estantes (`A`–`Z`) y separaciones, con opción de reubicar en grupo los libros afectados. | Media |

### 3.2 Requisitos No Funcionales

| ID | Categoría | Descripción |
| :--- | :--- | :--- |
| **RNF-01** | Portabilidad | El programa no debe depender de rutas fijas de una computadora; al copiar la carpeta completa a otro equipo deben seguir funcionando la base de datos, las portadas y los sonidos. |
| **RNF-02** | Creación automática de BD | Si el archivo `biblioteca.db` no existe al arrancar, el sistema debe crear automáticamente las 7 tablas y los datos iniciales necesarios (`admin`, estantes `A`–`B` y 5 etiquetas). |
| **RNF-03** | Integridad de Datos | Todas las operaciones sobre la base de datos deben usar consultas parametrizadas y transacciones seguras (confirmar cambios al terminar, revertir todo si ocurre un error y cerrar siempre la conexión). |
| **RNF-04** | Usabilidad | Interfaz adaptativa y consistente en tema oscuro (`#141414` / `#2b2b2b` / acento rojo `#E50914`), que acomoda columnas y formularios a cualquier tamaño de ventana con mensajes claros ante errores de validación. |
| **RNF-05** | Manejo de Errores | El sistema debe capturar fallos inesperados mediante un manejador global (`sys.excepthook`) y mostrar una ventana con el detalle del error en lugar de cerrarse sin aviso. |
| **RNF-06** | Compatibilidad | Debe ejecutarse con Python 3.9+ y PyQt6 principalmente en Windows 10/11, así como en Linux y macOS, tanto desde carpeta portable (con entorno virtual `.venv`) como en versión ejecutable `.exe`. |
| **RNF-07** | Rendimiento | Las búsquedas y actualizaciones sobre la base de datos local SQLite deben responder de manera ágil y fluida durante el trabajo normal en mostrador, sin congelar la interfaz. |

### 3.3 Reglas de Negocio

| ID | Regla | Descripción |
| :--- | :--- | :--- |
| **RN-01** | Normalización de texto | Los campos clave (títulos, códigos, autores, nombres de lectores, identificaciones, carreras y etiquetas) se guardan en **MAYÚSCULAS** y sin espacios extra al inicio ni al final. |
| **RN-02** | Código único y seguro | Cada libro tiene un `codigo` único que también da nombre a su portada (`recursos/imagenes/<CODIGO>.<ext>`). No se permiten los símbolos `/ \ : * ? " < > \|`. |
| **RN-03** | Identificación única de lector | No se pueden registrar dos lectores con el mismo código de estudiante o CURP. |
| **RN-04** | Límite del carrito | En un mismo préstamo se pueden llevar máximo **3 libros diferentes**, sin repetir el mismo título en la lista. |
| **RN-05** | Plazo y tolerancia | Cada libro se presta de **1 a 30 días**, y el sistema suma automáticamente **5 horas de tolerancia** a la fecha y hora límite. |
| **RN-06** | Retraso y multa | Si la entrega pasa de la fecha y hora límite, cualquier fracción extra cuenta como día completo (`dias_retraso = dias + 1 si hay segundos extra`). La multa es de **\$20.00 MXN por día por libro**. |
| **RN-07** | Regla de castigo | Si el retraso es mayor a **2 días** (`dias_retraso > 2`), el lector queda bloqueado por **7 días naturales** (`hoy + 7 días`). Mientras esa fecha siga vigente, no puede pedir más libros. |
| **RN-08** | Consistencia del inventario | Al editar un libro, las copias disponibles se recalculan como `total - prestados` y no se deja poner un total menor a los prestados. Al devolver, las copias disponibles nunca pasan del total. Un libro con copias prestadas no se puede eliminar. Al devolver el último libro de un préstamo, el préstamo pasa a estado `FINALIZADO`. |
| **RN-09** | Integridad de ubicaciones | Al borrar un estante se pide confirmación indicando cuántos libros se quedan sin ubicación asignada. Al borrar la última separación con libros, se permite moverlos a otra ubicación o dejarlos sin lugar asignado. |

---

## 4. Arquitectura del Sistema y Modelado UML

### 4.1 Patrón Modelo–Vista–Controlador (MVC)

El programa divide sus responsabilidades en tres capas principales, apoyadas por dos módulos de infraestructura (`rutas.py` y `database/conexion.py`):

```mermaid
flowchart TD
    Main["main.py (Arranque, aviso de errores, conectar BD)"] --> DBInit["database/conexion.py"]
    Main --> CtrlLogin["controlador/login_controlador.py"]

    subgraph Vista ["Capa Vista (Interfaz PyQt6 - vista/)"]
        VLogin["VistaLogin"]
        VMain["VistaPrincipal"]
        VMod["7 Vistas Secundarias (Libros, Lectores, Préstamos, Devoluciones, Ubicaciones)"]
    end

    subgraph Controlador ["Capa Controlador (Eventos y Reglas - controlador/)"]
        CtrlLogin
        CtrlMain["ControladorPrincipal"]
        CtrlMod["7 Controladores Secundarios"]
    end

    subgraph Modelo ["Capa Modelo (Consultas SQLite - modelo/modelos.py)"]
        Modulos["abrir_conexion() + 6 Clases Modelo"]
    end

    subgraph Infraestructura ["Infraestructura Portable"]
        Rutas["rutas.py (detecta Python o .exe)"]
        SQLite[("biblioteca.db (SQLite 3)")]
        Assets["recursos/ (portadas y sonido)"]
    end

    CtrlLogin --> VLogin
    CtrlLogin --> CtrlMain
    CtrlMain --> VMain
    CtrlMain --> CtrlMod
    CtrlMod --> VMod

    Controlador --> Modelo
    Controlador --> Rutas
    Modelo --> Rutas
    DBInit --> Rutas
    Modelo --> SQLite
    DBInit --> SQLite
    Rutas --> Assets
```

- **Vista (`vista/`):** construye las ventanas (`QWidget`), botones, campos de texto, estilos visuales y cuadros de mensaje. No tiene consultas SQL ni reglas del negocio.
- **Controlador (`controlador/`):** responde a las acciones del usuario (clics, escritura en buscadores, tecla `Enter`), valida los datos ingresados, maneja el carrito y llama al Modelo.
- **Modelo (`modelo/modelos.py`):** ejecuta todas las consultas SQL parametrizadas contra SQLite usando `abrir_conexion()`, protegiendo la base de datos contra errores o bloqueos.

---

### 4.2 Diagramas UML de Clases

Para que resulten fáciles de leer, el modelado de clases se presenta en dos diagramas: primero la **Capa Modelo e Infraestructura** (con los métodos reales de acceso a datos) y después la **Capa Controlador y Vista** (mostrando qué vista y qué modelos utiliza cada controlador).

#### 4.2.1 Diagrama de Clases — Capa Modelo e Infraestructura

```mermaid
classDiagram
    class InfraestructuraRutas {
        <<módulo: rutas.py>>
        +str CARPETA_BASE
        +str RUTA_DB
        +str RUTA_RECURSOS
        +str RUTA_IMAGENES
        +str RUTA_SONIDO_EXITO
        +list~str~ EXTENSIONES_PORTADA
        +buscar_portada(codigo_libro) str|None
        +borrar_portadas(codigo_libro) bool
        +guardar_portada(ruta_origen, codigo_libro) str
    }

    class ConexionBD {
        <<módulo: database/conexion.py>>
        +str ruta_db
        +conectar() None
    }

    class GestorConexion {
        <<módulo: modelo/modelos.py>>
        +str ruta_db
        +abrir_conexion() ContextManager~Connection~
    }

    class ModeloLogin {
        +verificar_usuario(usuario, contrasena) tuple|None
    }

    class ModeloEtiquetas {
        +obtener_etiquetas() list~str~
        +anadir_etiqueta(nombre) None
    }

    class ModeloLibros {
        +obtener_todos_los_libros() list~tuple~
        +buscar_libros(texto_busqueda) list~tuple~
        +anadir_libro(titulo, codigo, id_ubicacion, cantidad, paginas, creador, etiquetas) None
        +contar_prestados(id_libro) int
        +obtener_libro_por_id(id_libro) tuple|None
        +actualizar_libro(id_libro, titulo, codigo, id_ubicacion, cantidad, paginas, creador, etiquetas) None
        +eliminar_libro(id_libro) bool
        +obtener_libros_por_ubicaciones(ids_ubicaciones) list~tuple~
        +mover_libros_masivo(ids_ubicaciones_viejas, id_nueva_ubicacion) None
    }

    class ModeloUbicaciones {
        +obtener_ubicaciones() list~tuple~
        +obtener_ubicacion_por_id(id_ubicacion) tuple|None
        +anadir_ubicacion(estante, lado, separacion) None
        +contar_libros_estante(estante) int
        +eliminar_estante(estante) None
        +eliminar_ultima_separacion(estante) None
        +obtener_ids_separacion(estante, separacion) list~int~
    }

    class ModeloLectores {
        +anadir_lector(tipo_registro, identificacion, nombre_completo, carrera_o_extra, telefono) None
        +existe_identificacion(identificacion, excluir_id) bool
        +obtener_castigo(id_lector) str|None
        +buscar_lectores(texto) list~tuple~
        +buscar_lectores_con_prestamos(texto) list~tuple~
        +actualizar_lector(id_lector, nombre, carrera, telefono) None
    }

    class ModeloPrestamos {
        +registrar_prestamo(id_lector, lista_libros_dias) None
        +obtener_prestamos_activos(id_lector) list~tuple~
        +devolver_libro(id_detalle, id_libro, multa, dias_retraso, id_lector, aplicar_castigo) None
    }

    class ReglasNegocio {
        <<módulo: modelo/reglas.py>>
        +float MULTA_POR_DIA
        +int DIAS_RETRASO_PARA_CASTIGO
        +int DIAS_DE_CASTIGO
        +int HORAS_DE_TOLERANCIA
        +calcular_retraso_y_multa(fecha_limite, ahora) tuple
    }

    ConexionBD ..> InfraestructuraRutas : usa RUTA_DB
    GestorConexion ..> InfraestructuraRutas : usa RUTA_DB
    ModeloLogin ..> GestorConexion : usa
    ModeloEtiquetas ..> GestorConexion : usa
    ModeloLibros ..> GestorConexion : usa
    ModeloUbicaciones ..> GestorConexion : usa
    ModeloLectores ..> GestorConexion : usa
    ModeloPrestamos ..> GestorConexion : usa
    ModeloPrestamos ..> ReglasNegocio : usa constantes
```

#### 4.2.2 Diagrama de Clases — Capa Controlador y Capa Vista (MVC)

```mermaid
classDiagram
    class QWidget {
        <<PyQt6.QtWidgets>>
    }

    class VistaLogin
    class VistaPrincipal {
        +closeEvent(event)
    }
    class VistaAnadirLibro
    class VistaDetallesLibro
    class VistaAnadirUsuario
    class VistaEditarUsuario
    class VistaPrestar
    class VistaRecibirLibros
    class VistaUbicaciones

    QWidget <|-- VistaLogin
    QWidget <|-- VistaPrincipal
    QWidget <|-- VistaAnadirLibro
    QWidget <|-- VistaDetallesLibro
    QWidget <|-- VistaAnadirUsuario
    QWidget <|-- VistaEditarUsuario
    QWidget <|-- VistaPrestar
    QWidget <|-- VistaRecibirLibros
    QWidget <|-- VistaUbicaciones

    class ControladorLogin {
        +VistaLogin vista
        +ModeloLogin modelo
        +ControladorPrincipal controlador_principal
        +verificar_ingreso()
    }

    class ControladorPrincipal {
        +VistaPrincipal vista
        +ModeloLibros modelo_libros
        +list carrito_libros
        +cargar_libros_inicio()
        +realizar_busqueda()
        +mostrar_libros_en_cuadricula(libros)
        +reacomodar_cuadricula(forzar)
        +anadir_al_carrito(libro) bool
        +quitar_del_carrito(id_libro)
        +vaciar_carrito()
        +abrir_carrito()
        +abrir_detalles(libro)
        +cerrar_sesion()
    }

    class ControladorAnadirLibro {
        +VistaAnadirLibro vista
        +ModeloLibros modelo_libros
        +ModeloUbicaciones modelo_ubicaciones
        +ModeloEtiquetas modelo_etiquetas
        +list lista_etiquetas_libro
        +llenar_datos_edicion()
        +crear_nueva_etiqueta()
        +guardar_libro()
    }

    class ControladorDetallesLibro {
        +VistaDetallesLibro vista
        +ModeloLibros modelo_libros
        +ModeloUbicaciones modelo_ubicaciones
        +refrescar_libro() bool
        +cambiar_portada()
        +borrar_portada()
        +anadir_a_lista()
        +prestar_directo()
        +eliminar_libro_sistema()
    }

    class ControladorAnadirUsuario {
        +VistaAnadirUsuario vista
        +ModeloLectores modelo_lectores
        +cambiar_tipo_formulario()
        +guardar_usuario()
    }

    class ControladorEditarUsuario {
        +VistaEditarUsuario vista
        +ModeloLectores modelo_lectores
        +buscar_usuario()
        +cargar_datos_usuario()
        +guardar_cambios()
    }

    class ControladorPrestar {
        +VistaPrestar vista
        +ModeloLectores modelo_lectores
        +ModeloPrestamos modelo_prestamos
        +list spinboxes_dias
        +quitar_libro(id_libro, fila, spin)
        +vaciar_carrito()
        +confirmar_prestamo()
    }

    class ControladorRecibirLibros {
        +VistaRecibirLibros vista
        +ModeloLectores modelo_lectores
        +ModeloPrestamos modelo_prestamos
        +list checkboxes_libros
        +buscar_usuario()
        +cargar_libros_usuario()
        +procesar_devolucion()
    }

    class ControladorUbicaciones {
        +VistaUbicaciones vista
        +ModeloUbicaciones modelo_ubicaciones
        +ModeloLibros modelo_libros
        +list ubicaciones
        +list estantes
        +dibujar_mapa()
        +agregar_separacion()
        +eliminar_separacion()
        +crear_estante()
        +eliminar_estante()
    }

    ControladorLogin *-- VistaLogin
    ControladorLogin --> ControladorPrincipal : abre al autenticar
    ControladorPrincipal *-- VistaPrincipal
    ControladorPrincipal --> ControladorAnadirLibro : abre
    ControladorPrincipal --> ControladorDetallesLibro : abre
    ControladorPrincipal --> ControladorAnadirUsuario : abre
    ControladorPrincipal --> ControladorEditarUsuario : abre
    ControladorPrincipal --> ControladorPrestar : abre
    ControladorPrincipal --> ControladorRecibirLibros : abre
    ControladorPrincipal --> ControladorUbicaciones : abre

    ControladorAnadirLibro *-- VistaAnadirLibro
    ControladorDetallesLibro *-- VistaDetallesLibro
    ControladorAnadirUsuario *-- VistaAnadirUsuario
    ControladorEditarUsuario *-- VistaEditarUsuario
    ControladorPrestar *-- VistaPrestar
    ControladorRecibirLibros *-- VistaRecibirLibros
    ControladorUbicaciones *-- VistaUbicaciones
```

---

### 4.3 Diagrama de Entidades (Entidad–Relación) y Diccionario de Datos

#### 4.3.1 Diagrama Entidad–Relación (`biblioteca.db`)

```mermaid
erDiagram
    Usuarios_Admin {
        INTEGER id_admin PK
        TEXT usuario
        TEXT contrasena
        TEXT rol
    }

    Lectores {
        INTEGER id_lector PK
        TEXT tipo_registro
        TEXT identificacion
        TEXT nombre_completo
        TEXT carrera_o_extra
        TEXT telefono
        DATE estado_castigo
    }

    Ubicaciones {
        INTEGER id_ubicacion PK
        TEXT estante
        TEXT lado
        TEXT separacion
    }

    Libros {
        INTEGER id_libro PK
        TEXT titulo
        TEXT codigo UK
        INTEGER id_ubicacion FK
        INTEGER cantidad_total
        INTEGER cantidad_disponible
        INTEGER paginas
        TEXT creador
        TEXT etiquetas
    }

    Prestamos {
        INTEGER id_prestamo PK
        INTEGER id_lector FK
        DATETIME fecha_hora_salida
        TEXT estado
    }

    Detalle_Prestamos {
        INTEGER id_detalle PK
        INTEGER id_prestamo FK
        INTEGER id_libro FK
        INTEGER dias_prestamo
        DATETIME fecha_hora_limite
        BOOLEAN devuelto
        DATETIME fecha_hora_devolucion
        REAL multa_pesos
        INTEGER dias_retraso
    }

    Etiquetas {
        INTEGER id_etiqueta PK
        TEXT nombre_etiqueta UK
    }

    Ubicaciones ||--o{ Libros : "almacena"
    Lectores ||--o{ Prestamos : "solicita"
    Prestamos ||--|{ Detalle_Prestamos : "contiene"
    Libros ||--o{ Detalle_Prestamos : "se_presta_en"
```

#### 4.3.2 Diccionario de Datos

##### Tabla `Usuarios_Admin`
Guarda los usuarios autorizados para entrar al sistema.

| Columna | Tipo | Restricción | Descripción |
| :--- | :--- | :--- | :--- |
| `id_admin` | `INTEGER` | `PRIMARY KEY AUTOINCREMENT` | Identificador único del administrador. |
| `usuario` | `TEXT` | — | Nombre de usuario para iniciar sesión. |
| `contrasena` | `TEXT` | — | Contraseña de acceso. |
| `rol` | `TEXT` | — | Rol del operador (por defecto `bibliotecario`). |

##### Tabla `Lectores`
Padrón de personas registradas que pueden solicitar libros.

| Columna | Tipo | Restricción | Descripción |
| :--- | :--- | :--- | :--- |
| `id_lector` | `INTEGER` | `PRIMARY KEY AUTOINCREMENT` | Identificador interno del lector. |
| `tipo_registro` | `TEXT` | — | Tipo de lector: `escuela` o `publico general`. |
| `identificacion` | `TEXT` | — | Código de estudiante o CURP (se valida que no se repita al registrar). |
| `nombre_completo` | `TEXT` | — | Nombre completo en mayúsculas, sin números. |
| `carrera_o_extra` | `TEXT` | — | Carrera universitaria (en `escuela`) o vacío (en `publico general`). |
| `telefono` | `TEXT` | — | Teléfono de 10 dígitos numéricos. |
| `estado_castigo` | `DATE` | `NULL` permitido | Fecha (`YYYY-MM-DD`) hasta la cual el lector tiene bloqueados los préstamos. |

##### Tabla `Ubicaciones`
Espacios físicos dentro de la biblioteca.

| Columna | Tipo | Restricción | Descripción |
| :--- | :--- | :--- | :--- |
| `id_ubicacion` | `INTEGER` | `PRIMARY KEY AUTOINCREMENT` | Identificador único de la ubicación. |
| `estante` | `TEXT` | — | Letra del estante (`A`–`Z`). |
| `lado` | `TEXT` | — | Lado del estante: `1` (Izquierdo) o `2` (Derecho). |
| `separacion` | `TEXT` | — | Número de nivel o separación (`1`, `2`, `3`, ...). |

##### Tabla `Libros`
Inventario principal de títulos de la biblioteca.

| Columna | Tipo | Restricción | Descripción |
| :--- | :--- | :--- | :--- |
| `id_libro` | `INTEGER` | `PRIMARY KEY AUTOINCREMENT` | Identificador interno del libro. |
| `titulo` | `TEXT` | — | Título en mayúsculas. |
| `codigo` | `TEXT` | `UNIQUE` | Código único de inventario; también nombra el archivo de portada. |
| `id_ubicacion` | `INTEGER` | `FK -> Ubicaciones(id_ubicacion)` | Ubicación física (`NULL` si aún no tiene lugar asignado). |
| `cantidad_total` | `INTEGER` | — | Total de ejemplares que tiene la biblioteca. |
| `cantidad_disponible` | `INTEGER` | — | Ejemplares disponibles actualmente para préstamo. |
| `paginas` | `INTEGER` | — | Número de páginas (0 a 10,000). |
| `creador` | `TEXT` | — | Autor o creador de la obra. |
| `etiquetas` | `TEXT` | — | Etiquetas separadas por espacio (ej. `#CIENCIA #FICCION`). |

##### Tabla `Prestamos`
Registro general de cada préstamo realizado a un lector.

| Columna | Tipo | Restricción | Descripción |
| :--- | :--- | :--- | :--- |
| `id_prestamo` | `INTEGER` | `PRIMARY KEY AUTOINCREMENT` | Folio único del préstamo. |
| `id_lector` | `INTEGER` | `FK -> Lectores(id_lector)` | Lector que solicitó los libros. |
| `fecha_hora_salida` | `DATETIME` | — | Fecha y hora en que salió el préstamo (`YYYY-MM-DD HH:MM:SS`). |
| `estado` | `TEXT` | — | `ACTIVO` mientras falten libros por devolver; `FINALIZADO` cuando se entregan todos. |

##### Tabla `Detalle_Prestamos`
Detalle individual por cada libro prestado, incluyendo devolución y multa.

| Columna | Tipo | Restricción | Descripción |
| :--- | :--- | :--- | :--- |
| `id_detalle` | `INTEGER` | `PRIMARY KEY AUTOINCREMENT` | Identificador único del renglón. |
| `id_prestamo` | `INTEGER` | `FK -> Prestamos(id_prestamo)` | Préstamo al que pertenece. |
| `id_libro` | `INTEGER` | `FK -> Libros(id_libro)` | Libro prestado. |
| `dias_prestamo` | `INTEGER` | — | Días autorizados (1–30). |
| `fecha_hora_limite` | `DATETIME` | — | Fecha y hora límite de entrega (días solicitados + 5 h de tolerancia). |
| `devuelto` | `BOOLEAN` | — | `0` (pendiente) o `1` (devuelto). |
| `fecha_hora_devolucion` | `DATETIME` | `NULL` mientras activo | Fecha y hora en que se entregó el libro. |
| `multa_pesos` | `REAL` | — | Multa calculada en pesos (`dias_retraso * 20.0`). |
| `dias_retraso` | `INTEGER` | — | Días completos de demora (redondeo hacia arriba). |

##### Tabla `Etiquetas`
Catálogo de etiquetas disponibles para clasificar y recomendar libros.

| Columna | Tipo | Restricción | Descripción |
| :--- | :--- | :--- | :--- |
| `id_etiqueta` | `INTEGER` | `PRIMARY KEY AUTOINCREMENT` | Identificador único de la etiqueta. |
| `nombre_etiqueta` | `TEXT` | `UNIQUE` | Nombre en formato `#ETIQUETA` (sin espacios). |

#### 4.3.3 Creación Automática y Datos Iniciales

Cada vez que arranca `main.py`, el sistema ejecuta `database.conexion.conectar()`, que crea las 7 tablas si todavía no existen y, si están vacías, carga los datos mínimos para empezar a trabajar:

1. **Administrador inicial:** usuario `admin`, contraseña `1234`, rol `bibliotecario`.
2. **Ubicaciones iniciales:** 20 espacios para los estantes `A` y `B`, lados `1` y `2`, separaciones `1` a `5` (`A1-1` a `B2-5`).
3. **Etiquetas iniciales:** `#TERROR`, `#DIVERSION`, `#CIENCIA`, `#FICCION`, `#ROMANCE`.

---

### 4.4 Diagramas UML de Secuencia de Procesos

A continuación se representan los **4 procesos principales del sistema** (acceso, gestión de libros, ciclo préstamo/devolución y reubicación de estantes):

#### 4.4.1 Secuencia 1 — Inicio de Sesión y Carga del Catálogo (`RF-01`, `RF-02`)

```mermaid
sequenceDiagram
    actor Bibliotecario
    participant Main as main.py
    participant DBInit as database/conexion.py
    participant Login as ControladorLogin
    participant MLogin as ModeloLogin
    participant Principal as ControladorPrincipal
    participant MLibros as ModeloLibros
    participant DB as biblioteca.db

    Main->>DBInit: conectar()
    DBInit->>DB: crea tablas si no existen + datos iniciales
    Main->>Login: abre VistaLogin
    Bibliotecario->>Login: escribe usuario/contraseña y pulsa Ingresar o Enter
    alt Campos vacíos
        Login-->>Bibliotecario: Alerta "llena todos los campos"
    else Campos completos
        Login->>MLogin: verificar_usuario(usuario, contrasena)
        MLogin->>DB: SELECT * FROM Usuarios_Admin WHERE usuario=? AND contrasena=?
        alt Credenciales válidas
            MLogin-->>Login: datos del administrador
            Login->>Principal: abre ControladorPrincipal y cierra Login
            Principal->>MLibros: obtener_todos_los_libros()
            MLibros->>DB: SELECT * FROM Libros
            MLibros-->>Principal: lista de libros
            Principal-->>Bibliotecario: muestra cuadrícula adaptativa con portadas
        else Credenciales incorrectas
            MLogin-->>Login: None
            Login-->>Bibliotecario: Alerta "usuario o contrasena incorrectos"
        end
    end
```

#### 4.4.2 Secuencia 2 — Alta / Edición de Libro con Portada y Etiquetas (`RF-04`, `RF-05`)

```mermaid
sequenceDiagram
    actor Bibliotecario
    participant Form as ControladorAnadirLibro
    participant MEt as ModeloEtiquetas
    participant MLib as ModeloLibros
    participant Rutas as rutas.py
    participant DB as biblioteca.db
    participant Principal as ControladorPrincipal

    Bibliotecario->>Form: llena título, código, ubicación, cantidad, páginas y autor
    opt Crea nueva etiqueta
        Bibliotecario->>Form: escribe etiqueta y pulsa "crear nueva"
        Form->>MEt: anadir_etiqueta("#ETIQUETA")
        MEt->>DB: INSERT OR IGNORE INTO Etiquetas
    end
    Bibliotecario->>Form: pulsa "guardar libro en sistema" / "guardar cambios"
    Form->>Form: valida campos obligatorios y caracteres prohibidos en código
    alt Modo creación
        Form->>MLib: anadir_libro(...)
        MLib->>DB: INSERT INTO Libros (...)
    else Modo edición
        Form->>MLib: actualizar_libro(id_libro, ...)
        MLib->>DB: contar_prestados(id_libro)
        alt cantidad < prestados
            MLib-->>Form: error (ValueError)
            Form-->>Bibliotecario: Alerta de inventario inválido
        else cantidad >= prestados
            MLib->>DB: UPDATE Libros SET ..., cantidad_disponible = cantidad - prestados
        end
    end
    opt Imagen de portada seleccionada
        Form->>Rutas: guardar_portada(ruta_imagen, codigo)
        Rutas->>Rutas: borra portada previa y guarda <CODIGO>.<ext>
    end
    Form->>Principal: cargar_libros_inicio()
    Form-->>Bibliotecario: Alerta "guardado con exito"
```

#### 4.4.3 Secuencia 3 — Ciclo de Préstamo (Carrito) y Devolución con Multas (`RF-08` a `RF-11`)

```mermaid
sequenceDiagram
    actor Bibliotecario
    participant Principal as ControladorPrincipal
    participant Prestar as ControladorPrestar
    participant Recibir as ControladorRecibirLibros
    participant Modelo as ModeloLectores / ModeloPrestamos
    participant DB as biblioteca.db

    Bibliotecario->>Principal: agrega 1 a 3 libros al carrito y abre Carrito
    Principal->>Prestar: abre ventana con los libros seleccionados
    Bibliotecario->>Prestar: elige lector, asigna días (1-30) y confirma
    Prestar->>Modelo: obtener_castigo(id_lector)
    Modelo->>DB: SELECT estado_castigo FROM Lectores
    alt Lector bloqueado (fecha >= hoy)
        Prestar-->>Bibliotecario: Alerta "usuario bloqueado" (cancela préstamo)
    else Sin bloqueo vigente
        Prestar->>Modelo: registrar_prestamo(id_lector, lista_libros_dias)
        Modelo->>DB: Transacción: verifica existencias > 0, INSERT Prestamos/Detalle (+5h), UPDATE Libros (-1)
        alt Existencias suficientes
            Modelo-->>Prestar: Confirmación (Commit)
            Prestar-->>Bibliotecario: Sonido éxito + aviso + vacía carrito + actualiza catálogo
        else Libro borrado o sin copias
            Modelo-->>Prestar: Revierte todo (Rollback) + error
            Prestar-->>Bibliotecario: Alerta de falta de existencias
        end
    end

    Note over Bibliotecario,DB: Días después: recepción de ejemplares

    Bibliotecario->>Recibir: busca lector con adeudo y marca los libros devueltos
    Recibir->>Recibir: calcula días de retraso, multa (20 MXN/día) y castigo (> 2 días)
    Recibir->>Modelo: devolver_libro(...)
    Modelo->>DB: UPDATE Detalle (devuelto=1), Libros (+1), Prestamos (FINALIZADO), Lectores (castigo)
    Recibir-->>Bibliotecario: Sonido éxito + resumen de devolución, multa y posible bloqueo
```

#### 4.4.4 Secuencia 4 — Eliminación de Separación con Reubicación Masiva (`RF-12`)

```mermaid
sequenceDiagram
    actor Bibliotecario
    participant CtrlUbi as ControladorUbicaciones
    participant MUbi as ModeloUbicaciones
    participant MLib as ModeloLibros
    participant DB as biblioteca.db

    Bibliotecario->>CtrlUbi: pulsa "borrar ultima separacion" en el estante actual
    CtrlUbi->>MUbi: obtener_ids_separacion(estante, max_sep)
    MUbi->>DB: SELECT id_ubicacion FROM Ubicaciones
    CtrlUbi->>MLib: obtener_libros_por_ubicaciones(ids_viejas)
    MLib->>DB: SELECT * FROM Libros WHERE id_ubicacion IN (...)
    alt Hay libros en esa fila
        CtrlUbi-->>Bibliotecario: abre diálogo para elegir nueva ubicación o dejarlos sin lugar
        alt Elige "mover y borrar fila"
            CtrlUbi->>MLib: mover_libros_masivo(ids_viejas, id_destino)
            MLib->>DB: UPDATE Libros SET id_ubicacion = id_destino
        else Elige "ignorar y borrar"
            CtrlUbi->>MLib: mover_libros_masivo(ids_viejas, None)
            MLib->>DB: UPDATE Libros SET id_ubicacion = NULL
        end
        CtrlUbi->>MUbi: eliminar_ultima_separacion(estante)
        MUbi->>DB: DELETE FROM Ubicaciones WHERE estante=? AND separacion=max_sep
    else Fila vacía
        CtrlUbi->>MUbi: eliminar_ultima_separacion(estante)
        MUbi->>DB: DELETE FROM Ubicaciones
    end
    CtrlUbi-->>Bibliotecario: recarga y vuelve a dibujar el mapa del estante
```

---

### 4.5 Diagramas UML de Actividad

#### 4.5.1 Actividad 1 — Búsqueda Inteligente con Recomendaciones (`RF-03`)

```mermaid
flowchart TD
    Inicio(("Inicio")) --> Escribir["Bibliotecario escribe texto en la barra de búsqueda"]
    Escribir --> Vacio{"¿Texto vacío?"}
    Vacio -- "Sí" --> Todos["Consultar todos los libros en BD"]
    Todos --> Render["Mostrar cuadrícula adaptativa de libros"]
    Vacio -- "No" --> Upper["Pasar texto a MAYÚSCULAS y buscar coincidencias directas (título, código, etiquetas)"]
    Upper --> HayDir{"¿Hubo coincidencias directas?"}
    HayDir -- "No" --> SinRes["Mostrar 'no se encontraron resultados'"]
    SinRes --> Fin((("Fin")))
    HayDir -- "Sí" --> Extraer["Obtener las etiquetas de los libros encontrados"]
    Extraer --> HayTags{"¿Tienen etiquetas?"}
    HayTags -- "No" --> SoloDir["Dejar solo las coincidencias directas"]
    SoloDir --> Render
    HayTags -- "Sí" --> Similares["Buscar otros libros que compartan alguna de esas etiquetas"]
    Similares --> Combinar["Unir lista: directos primero + similares después"]
    Combinar --> Render
    Render --> Fin
```

#### 4.5.2 Actividad 2 — Validación y Registro de Préstamo (`RF-08`, `RF-09`)

```mermaid
flowchart TD
    Inicio(("Inicio")) --> SelLibro["Abrir detalles de un libro en el catálogo"]
    SelLibro --> Refrescar["Consultar copias disponibles actuales en BD"]
    Refrescar --> HayCopias{"¿Hay copias disponibles?"}
    HayCopias -- "No" --> ErrStock1["Avisar que no hay copias disponibles"]
    ErrStock1 --> Fin((("Fin")))
    HayCopias -- "Sí" --> Cupo{"¿Carrito < 3 y libro no repetido?"}
    Cupo -- "No" --> ErrCupo["Avisar que ya está en la lista o el carrito está lleno"]
    ErrCupo --> Fin
    Cupo -- "Sí" --> Agregar["Agregar libro al carrito y actualizar contador"]
    Agregar --> AbrirCarrito["Abrir ventana de Carrito de Préstamos"]
    AbrirCarrito --> Config["Elegir lector y plazo (1–30 días) por cada libro"]
    Config --> ValLector{"¿Lector válido seleccionado?"}
    ValLector -- "No" --> ErrLector["Pedir que seleccione un usuario válido"]
    ErrLector --> Config
    ValLector -- "Sí" --> CheckCastigo{"¿El lector tiene bloqueo vigente?"}
    CheckCastigo -- "Sí" --> Bloqueo["Mostrar alerta con la fecha fin del castigo y cancelar"]
    Bloqueo --> Fin
    CheckCastigo -- "No" --> Tx["Iniciar transacción en BD y crear folio de préstamo"]
    Tx --> LoopStock{"¿Todos los libros siguen teniendo stock?"}
    LoopStock -- "No" --> Rollback["Revertir cambios (Rollback) y avisar error"]
    Rollback --> Fin
    LoopStock -- "Sí" --> Commit["Guardar detalle (+5h tolerancia), descontar stock y confirmar"]
    Commit --> Exito["Reproducir sonido, vaciar carrito y actualizar catálogo"]
    Exito --> Fin
```

#### 4.5.3 Actividad 3 — Recepción de Devolución, Multa y Castigo (`RF-10`, `RF-11`)

```mermaid
flowchart TD
    Inicio(("Inicio")) --> AbrirRec["Abrir ventana 'Recibir Libros'"]
    AbrirRec --> ElegirLector["Buscar y elegir lector con libros pendientes"]
    ElegirLector --> Marcar["Marcar casillas de los libros entregados"]
    Marcar --> HaySel{"¿Marcó al menos un libro?"}
    HaySel -- "No" --> AvisoSel["Avisar que debe seleccionar al menos un libro"]
    AvisoSel --> Marcar
    HaySel -- "Sí" --> Iterar["Revisar siguiente libro marcado y comparar hora actual vs fecha límite"]
    Iterar --> Retraso{"¿Se entregó después de la fecha límite?"}
    Retraso -- "No" --> SinMulta["0 días de retraso, multa $0.00, sin castigo"]
    Retraso -- "Sí" --> CalcDias["Calcular diferencia en días entre hora actual y límite"]
    CalcDias --> Frac{"¿Hay horas/minutos/segundos extra?"}
    Frac -- "Sí" --> SumaDia["Sumar 1 día adicional"]
    Frac -- "No" --> CalcMulta["Calcular multa: días de retraso x 20 MXN"]
    SumaDia --> CalcMulta
    CalcMulta --> CheckCast{"¿Retraso mayor a 2 días?"}
    CheckCast -- "Sí" --> CastSi["Activar bloqueo de 7 días para el lector"]
    CheckCast -- "No" --> CastNo["Sin bloqueo de lector"]
    SinMulta --> GuardarBD["Guardar devolución en BD y sumar copia al inventario"]
    CastSi --> GuardarBD
    CastNo --> GuardarBD
    GuardarBD --> Mas{"¿Faltan libros marcados por procesar?"}
    Mas -- "Sí" --> Iterar
    Mas -- "No" --> Resumen["Reproducir sonido, mostrar resumen (libros, multa, castigo) y actualizar catálogo"]
    Resumen --> Fin((("Fin")))
```

---

## 5. Proceso de Implementación y Herramientas Utilizadas

### 5.1 Herramientas y Tecnologías Utilizadas

| Categoría | Herramienta / Tecnología | Para qué se utilizó |
| :--- | :--- | :--- |
| **Editor de Código** | **Visual Studio Code (VS Code)** | Escritura y depuración del código Python, uso de terminal integrada y edición de la documentación. |
| **Sistemas Operativos** | **Windows 10 / 11** (principal) y **Linux** | Windows para desarrollo diario, pruebas de interfaz y creación del `.exe`; Linux para comprobar la portabilidad y los scripts de arranque. |
| **Lenguaje** | **Python 3** (3.9+) | Desarrollo de toda la lógica del sistema, interfaz gráfica y pruebas unitarias. |
| **Interfaz Gráfica** | **PyQt6** (`QtWidgets`, `QtGui`, `QtCore`, `QtMultimedia`) | Creación de ventanas, cuadrículas, estilos visuales oscuros, alertas y reproducción del audio de confirmación. |
| **Base de Datos** | **SQLite 3** (`sqlite3`) | Almacenamiento relacional local dentro del archivo `biblioteca.db`. |
| **Pruebas Unitarias** | **`unittest`** (incluido en Python) | Diseño y ejecución de pruebas de caja blanca y caja negra sin instalar herramientas extra. |
| **Control de Versiones** | **Git y GitHub** | Control de cambios y respaldo del código fuente. |
| **Distribución y Empaquetado** | **PyInstaller**, **`iniciar.bat`**, **`iniciar.sh`**, **`construir_exe.bat`** | Lanzadores automáticos con entorno virtual `.venv` y creación de ejecutable Windows `.exe`. |
| **Documentación y Diagramas** | **Markdown y Mermaid** | Redacción de la documentación técnica, diagramas UML, cronograma Gantt y matrices de prueba. |

### 5.2 Descripción del Proceso de Implementación

El sistema se construyó de abajo hacia arriba (primero datos y rutas, luego ventanas y al final controladores) para evitar enredos entre módulos:

1. **Rutas portables y creación de la base de datos (`rutas.py` y `database/conexion.py`):**
   - Se centralizaron todas las rutas del proyecto en `rutas.py`, calculándolas a partir de la carpeta donde está el programa (detectando automáticamente si corre con Python o como ejecutable `.exe`).
   - Se programaron las funciones de portadas (`buscar_portada`, `guardar_portada`, `borrar_portadas`) convirtiendo siempre las extensiones a minúsculas para evitar problemas al pasar el proyecto entre Windows y Linux.
   - En `database/conexion.py` se creó `conectar()`, que crea las 7 tablas y los datos iniciales solo cuando faltan, por lo que puede ejecutarse en cada arranque sin duplicar información.

2. **Capa de acceso a datos y reglas (`modelo/modelos.py` y `modelo/reglas.py`):**
   - Se creó el manejador `abrir_conexion()`, que abre SQLite, guarda cambios si todo sale bien, revierte todo si hay un error y cierra siempre la conexión para evitar bloqueos.
   - Se implementaron las 6 clases de modelo (`ModeloLogin`, `ModeloEtiquetas`, `ModeloLibros`, `ModeloUbicaciones`, `ModeloLectores`, `ModeloPrestamos`) usando consultas parametrizadas (`?`) para proteger la base de datos.
   - Se separó la regla de cálculo de retraso, multa y castigo en `modelo/reglas.py` (`calcular_retraso_y_multa`) para mantener un solo punto de verdad y probarla directamente con `unittest`.
   - En préstamos y devoluciones se aseguró que los cambios de inventario ocurran completos o no ocurran (por ejemplo, si el segundo libro del carrito ya no tiene copias, se cancela todo el préstamo sin descontar el primero).

3. **Capa de vistas y tema visual (`vista/estilos.py` y `vista/*_vista.py`):**
   - Se centralizó el tema oscuro compartido en `vista/estilos.py` (`ESTILO_VENTANA`, `ESTILO_FORMULARIO`, `ESTILO_MENSAJE`, `marcar_secundario` y `marcar_peligro`) y se aplicó a las 9 ventanas (`#141414` de fondo, `#2F2F2F` en tarjetas, `#2b2b2b` en campos de texto con borde de enfoque `#E50914`, botones principales rojos, secundarios grises y destructivos en rojo oscuro).
   - Al cerrar la ventana principal (`VistaPrincipal`), el evento `closeEvent` cierra automáticamente cualquier ventana secundaria abierta.

4. **Capa de controladores (`controlador/`):**
   - Se conectaron los botones y campos de las 9 vistas con sus respectivas validaciones (teléfono de 10 dígitos, nombre sin números, código de libro sin caracteres prohibidos, límite de 3 libros en el carrito y bloqueo por castigo vigente).
   - Se agregó la reproducción de `exito.wav` comprobando primero si el archivo existe para evitar avisos innecesarios.

5. **Arranque general y lanzadores (`main.py`, `iniciar.bat`, `iniciar.sh`, `construir_exe.bat`):**
   - `main.py` registra la ventana global de errores (`sys.excepthook`), llama a `conectar()` para garantizar la base de datos y abre la pantalla de acceso.
   - Los lanzadores `iniciar.bat` (Windows) e `iniciar.sh` (Linux/macOS) verifican que haya Python 3.9+, crean un entorno virtual `.venv` si hace falta instalar `PyQt6` (evitando conflictos con el Python del sistema) y abren el programa.

### 5.3 Estructura de Directorios y Módulos

| Archivo / Carpeta | Responsabilidad Principal |
| :--- | :--- |
| `main.py` | Punto de entrada. Activa la ventana de errores inesperados, asegura la BD con `conectar()` y abre el Login. |
| `rutas.py` | Calcula las rutas portables del proyecto y administra el guardado, búsqueda y borrado de portadas. |
| `database/conexion.py` | Crea las 7 tablas SQLite y carga los datos iniciales (`admin`, estantes `A`/`B` y 5 etiquetas). |
| `modelo/modelos.py` | Contiene `abrir_conexion()` y las 6 clases de consultas a la base de datos. |
| `modelo/reglas.py` | Reglas puras del negocio: constantes y función `calcular_retraso_y_multa()`. |
| `vista/estilos.py` | Tema oscuro QSS centralizado y funciones para variantes de botones (`marcar_secundario`, `marcar_peligro`). |
| `controlador/login_controlador.py` + `vista/login_vista.py` | Inicio de sesión del bibliotecario (con clic o tecla `Enter`). |
| `controlador/principal_controlador.py` + `vista/principal_vista.py` | Ventana principal, buscador en tiempo real, cuadrícula de libros, carrito en memoria y menú superior. |
| `controlador/anadir_libro_controlador.py` + `vista/anadir_libro_vista.py` | Formulario de alta y edición de libros, etiquetas y selección de portada. |
| `controlador/detalles_libro_controlador.py` + `vista/detalles_libro_vista.py` | Ficha del libro, cambio/borrado de portada, envío al carrito, préstamo directo y eliminación protegida. |
| `controlador/anadir_usuario_controlador.py` + `vista/anadir_usuario_vista.py` | Registro de nuevos lectores (`escuela` y `publico general`) con validaciones. |
| `controlador/editar_usuario_controlador.py` + `vista/editar_usuario_vista.py` | Búsqueda y edición de datos de lectores existentes. |
| `controlador/prestar_controlador.py` + `vista/prestar_vista.py` | Selección de lector, plazos de 1–30 días, quitar/vaciar carrito, verificación de castigo y confirmación del préstamo. |
| `controlador/recibir_libros_controlador.py` + `vista/recibir_libros_vista.py` | Listado de lectores con adeudo, selección de libros entregados, cálculo de multas/castigos y actualización de inventario. |
| `controlador/ubicaciones_controlador.py` + `vista/ubicaciones_vista.py` | Mapa visual de estantes (`A`–`Z`, Lados 1 y 2), alta/baja de filas y estantes, y asistente de reubicación masiva. |
| `tests/` (`utilidades.py`, `test_caja_blanca.py`, `test_caja_negra.py`) | Suite de pruebas unitarias con `unittest` (14 casos de caja blanca y 14 de caja negra sobre BD temporal aislada). |
| `recursos/imagenes/` y `recursos/sonidos/` | Imágenes de portada `<CODIGO>.<ext>` y archivo de audio `exito.wav`. |
| `iniciar.bat` / `iniciar.sh` | Lanzadores automáticos para Windows y Linux/macOS con soporte para `.venv`. |
| `construir_exe.bat` | Generador del ejecutable independiente `dist\Biblioteca\Biblioteca.exe` con PyInstaller. |
| `requirements.txt` | Dependencias del proyecto (`PyQt6>=6.5`). |

### 5.4 Diseño de Portabilidad (`rutas.py`)

Para que copiar la carpeta del programa a otra computadora nunca rompa las rutas de archivos, `rutas.py` calcula la carpeta base (`CARPETA_BASE`) según cómo se ejecute el sistema:

- **Ejecutando con Python:** toma la carpeta donde está guardado `rutas.py`.
- **Ejecutando como `.exe` (PyInstaller):** detecta el modo empaquetado (`sys.frozen`) y toma la carpeta donde vive `Biblioteca.exe`, manteniendo `biblioteca.db` y `recursos/` accesibles junto al programa.

Además, al guardar una portada se borra cualquier imagen anterior del mismo código con otra extensión (por ejemplo, si antes era `.jpg` y ahora se sube `.png`), evitando archivos duplicados.

### 5.5 Revisión Interna y Correcciones Aplicadas Durante el Desarrollo

Antes de cerrar la entrega y la suite formal de pruebas unitarias (`unittest`), se realizó una revisión interna completa del código en la que se detectaron y corrigieron **14 puntos** de funcionamiento, integridad, adaptabilidad y portabilidad:

| # | Módulo(s) | Problema Encontrado | Corrección Aplicada |
| :---: | :--- | :--- | :--- |
| **1** | Arranque y BD (`main.py`, `conexion.py`) | Si la carpeta se copiaba sin `biblioteca.db`, el programa fallaba al iniciar porque no creaba las tablas. | Se llamó a `conectar()` al arrancar `main.py` para generar tablas y datos iniciales automáticamente. |
| **2** | Rutas (`rutas.py` y controladores) | Las rutas a la base de datos, portadas y sonidos estaban repetidas en varios archivos y no funcionaban en `.exe`. | Se centralizaron todas las rutas y funciones de portadas en `rutas.py`. |
| **3** | Base de datos (`modelo/modelos.py`) | Cuando ocurría un error (como código de libro repetido), la conexión quedaba abierta y bloqueaba las siguientes operaciones. | Se implementó `abrir_conexion()` para revertir cambios ante errores y cerrar siempre la conexión. |
| **4** | Préstamos (`prestar_controlador.py`) | Los castigos por retraso se guardaban en la BD, pero no se revisaban al momento de prestar otra vez. | Se agregó `obtener_castigo()` para bloquear nuevos préstamos mientras el castigo siga vigente. |
| **5** | Edición de libros (`modelos.py`, `anadir_libro_controlador.py`) | Al editar un libro, las copias disponibles se reiniciaban al total, perdiendo el conteo de las copias prestadas. | Ahora se recalcula `disponibles = total - prestados` y se impide bajar el total por debajo de las copias prestadas. |
| **6** | Eliminación de libros (`detalles_libro_controlador.py`) | Se podía borrar un libro con préstamos activos y aparecía una alerta falsa si el libro no tenía portada. | Se bloqueó el borrado cuando hay copias prestadas, se quita del carrito si estaba ahí y se borra la portada sin avisos extra. |
| **7** | Préstamos y devoluciones (`modelo/modelos.py`) | Al prestar no se reconfirmaba el stock real ni se revertía si fallaba un libro del carrito; al devolver no se cerraba el préstamo como `FINALIZADO`. | Se validó el stock dentro de la misma transacción, se limitó el incremento al total de copias y se cerró el folio al devolver el último libro. |
| **8** | Carrito (`prestar_vista.py`, `prestar_controlador.py`) | Una vez agregados libros al carrito no había opción para quitar uno solo ni vaciar la lista. | Se agregaron el botón **Quitar** en cada libro y el botón **Vaciar carrito**. |
| **9** | Ficha de detalles (`detalles_libro_controlador.py`) | Mostraba datos guardados en memoria que podían quedar viejos y abría el carrito lleno sin avisar. | Se recargan los datos reales desde la BD antes de editar o prestar y se muestra aviso cuando el carrito ya tiene 3 libros. |
| **10** | Ubicaciones (`ubicaciones_controlador.py`, `modelos.py`) | Borrar un estante no pedía confirmación, dejaba libros apuntando a lugares borrados y permitía crear estantes más allá de la letra `Z`. | Se agregó confirmación con conteo de libros afectados, limpieza de ubicación (`NULL`), tope `A`–`Z` y bloqueo de *Mover* si no hay destinos. |
| **11** | Validaciones de formularios | Permitía registrar lectores con identificación repetida, textos con solo espacios, etiquetas con espacios y códigos con símbolos inválidos. | Se validó unicidad de identificación, limpieza con `.strip()`, formato de etiquetas y bloqueo de símbolos reservados en códigos. |
| **12** | Devoluciones (`recibir_libros_controlador.py`) | Aparecían deudores de libros ya eliminados y las multas se mostraban con un solo decimal (`$40.0`). | Se filtraron solo libros existentes con `JOIN Libros` y se formateó el monto a dos decimales (`$40.00`). |
| **13** | Usabilidad y lanzadores (`login`, audio, `iniciar.bat`/`iniciar.sh`) | No dejaba iniciar sesión con `Enter`, avisaba errores si faltaba el audio y los scripts fallaban en Linux modernos o rutas de red. | Se conectó la tecla `Enter`, se comprobó la existencia de `exito.wav` y se mejoraron `iniciar.bat`, `iniciar.sh` y `construir_exe.bat` con soporte `.venv` y validación de Python 3.9+. |
| **14** | Interfaz adaptativa, sesión y sincronización entre ventanas | La cuadrícula era fija de 4 columnas, no había botón para cerrar sesión y editar/borrar libros o mover ubicaciones podía dejar datos viejos en ventanas abiertas. | Cuadrícula responsiva por ancho real sin deformar tarjetas, formularios adaptables con scroll, botón *Cerrar sesión*, coincidencia exacta de etiquetas y sincronización en vivo entre catálogo, detalles, ubicaciones y carrito. |

---

## 6. Plan de Pruebas Unitarias, Trazabilidad y Resultados

### 6.1 Estrategia de Pruebas con `unittest`

Para comprobar que el sistema cumple sus requisitos de forma confiable, las pruebas unitarias se dividen en dos enfoques complementarios usando **`unittest`** (incluido de forma nativa en Python):

- **Pruebas de Caja Blanca:** revisan cómo funciona el código *por dentro*. Comprueban condiciones (`if/else`), manejo de errores, transacciones de base de datos y cálculos internos.
- **Pruebas de Caja Negra:** revisan cómo se comporta el sistema *desde fuera*, como lo usaría el bibliotecario. Solo importa qué datos entran y qué resultado visible produce cada función según los requisitos (`RF` y `RNF`), probando valores normales y valores límite.

**Condiciones de ejecución de la suite:**
- **Base de datos temporal aislada (`tests/utilidades.py`):** cada prueba crea en `setUp()` una carpeta temporal (`tempfile.TemporaryDirectory`) con su propia base de datos SQLite y carpeta de imágenes, borrando todo en `tearDown()`. Así nunca se modifican los datos reales de `biblioteca.db`.
- **Función pura para `CB-10` (`modelo/reglas.py`):** el cálculo de retraso, multa y castigo está separado en `calcular_retraso_y_multa(fecha_limite, ahora)` y es utilizado por `ControladorRecibirLibros.procesar_devolucion()`, lo que permite probar todos los casos de retraso directamente sin abrir ventanas.
- **Archivos de la suite:** `tests/test_caja_blanca.py` y `tests/test_caja_negra.py`, ejecutables en Windows y Linux con:
  ```bash
  python -m unittest discover -s tests -v
  ```

---

### 6.2 Diseño de Pruebas Unitarias de Caja Blanca

| ID | Unidad / Método Evaluado | Camino Interno / Condición Probada | Escenario de Prueba | Resultado Esperado |
| :--- | :--- | :--- | :--- | :--- |
| **CB-01** | `modelo.modelos.abrir_conexion()` | Bloques `try / except / finally` | 1) Inserción válida; 2) Inserción con código duplicado (`IntegrityError`); 3) Nueva inserción inmediata. | 1) Guarda los cambios (`commit`); 2) Revierte (`rollback`) y lanza `IntegrityError`; 3) La BD queda libre y acepta la siguiente escritura. |
| **CB-02** | `database.conexion.conectar()` | Validaciones `if not cursor.fetchone()` al cargar datos iniciales | Ejecutar `conectar()` dos veces seguidas en una BD vacía. | Crea las 7 tablas y exactamente 1 `admin`, 20 ubicaciones y 5 etiquetas sin duplicar registros en la segunda ejecución. |
| **CB-03** | `ModeloLibros.buscar_libros()` | Ramas: sin directos (`not directos`), libro sin etiquetas y búsqueda `NOT IN` + `OR` | 1) Texto inexistente; 2) Libro sin etiquetas; 3) Libro con `#CIENCIA` habiendo otro con la misma etiqueta. | 1) Retorna `[]`; 2) Retorna solo el directo; 3) Retorna primero el directo y luego el similar sin repetir el libro directo. |
| **CB-04** | `ModeloLibros.actualizar_libro()` | Condición `if cantidad < prestados` y cálculo `disponibles = cantidad - prestados` | Libro con total `3` y `2` copias prestadas: 1) Intentar cambiar total a `1`; 2) Cambiar total a `5`. | 1) Lanza `ValueError` sin alterar la BD; 2) Guarda total `5` y recalcula `3` disponibles. |
| **CB-05** | `ModeloLibros.eliminar_libro()` | Condición `if self.contar_prestados(id_libro) > 0` | 1) Eliminar libro con 1 préstamo activo; 2) Devolver el préstamo y volver a eliminar. | 1) Retorna `False` y conserva el libro; 2) Retorna `True` y el libro ya no existe en la BD. |
| **CB-06** | `ModeloLectores.existe_identificacion()` | Ramas `excluir_id is None` vs. `excluir_id != None` | Con un lector registrado (`id=1`, `identificacion='220409428'`), consultar con `None`, `1` y `2`. | Retorna `True` con `None`, `False` al excluirse a sí mismo (`1`) y `True` con otro ID (`2`). |
| **CB-07** | `ModeloLectores.obtener_castigo()` | 3 ramas: valor `NULL`, fecha vencida (`< hoy`) y fecha vigente (`>= hoy`) | Probar lector sin castigo, con castigo vencido (ayer) y con castigo activo (dentro de 5 días). | Retorna `None` en los dos primeros casos y la fecha `YYYY-MM-DD` en el tercero. |
| **CB-08** | `ModeloPrestamos.registrar_prestamo()` | Validaciones de existencia (`fila is None`), stock (`<= 0`), rollback y `+5 horas` | 1) Carrito con libro A (stock 1) y libro B (stock 0); 2) Carrito con libro inexistente; 3) Préstamo válido de 5 días. | 1) Lanza `ValueError` y revierte todo (libro A conserva stock 1); 2) Lanza `ValueError`; 3) Crea préstamo `ACTIVO`, resta stock y fija límite `salida + 5 días + 5 horas`. |
| **CB-09** | `ModeloPrestamos.devolver_libro()` | Tope `MIN(cantidad_total, cantidad_disponible + 1)`, cambio a `FINALIZADO` y `if aplicar_castigo` | Préstamo con 2 libros: 1) Devolver el primero sin castigo; 2) Devolver el segundo con castigo activo. | 1) El folio sigue `ACTIVO` y sin castigo; 2) El folio pasa a `FINALIZADO`, el stock no rebasa el total y guarda castigo `hoy + 7 días`. |
| **CB-10** | `modelo.reglas.calcular_retraso_y_multa()` | Ramas `ahora > limite`, fracción de día (`seconds > 0`) y `dias_retraso > 2` | Probar entrega `-1 h` (a tiempo), `+10 seg`, `+2 días exactos` y `+2 días 1 seg`. | A tiempo: `0 días / $0.00 / sin castigo`; `+10 seg`: `1 día / $20.00 / sin castigo`; `+2d 0s`: `2 días / $40.00 / sin castigo`; `+2d 1s`: `3 días / $60.00 / con castigo`. |
| **CB-11** | `ModeloUbicaciones.eliminar_estante()` y `eliminar_ultima_separacion()` | Limpieza previa `id_ubicacion = NULL` y orden numérico `CAST(separacion AS INTEGER)` | Estante `A` con separaciones `1..10` y 2 libros asignados: 1) Borrar última separación; 2) Borrar estante completo. | 1) Borra la separación `10` (y no la `'9'`); 2) Deja los 2 libros con `id_ubicacion = NULL` y borra todo el estante `A`. |
| **CB-12** | `rutas.guardar_portada()` y `borrar_portadas()` | Extensión en mayúsculas, extensión no válida, reemplazo y `samefile` | 1) Guardar `.JPG`; 2) Reemplazar por `.png`; 3) Guardar `.webp`; 4) Guardar el mismo archivo ya existente. | 1) Crea `<COD>.jpg`; 2) Borra `.jpg` y guarda `.png`; 3) Normaliza a `.png`; 4) Retorna la ruta sin borrar ni fallar. |
| **CB-13** | Lógica del carrito (`ControladorPrincipal`: `anadir_al_carrito`, `quitar_del_carrito`, `vaciar_carrito`) | Condiciones `len >= 3` y libro ya presente en `carrito_libros` | Agregar 3 libros distintos, intentar agregar un libro repetido, intentar agregar un 4.º libro, quitar 1 y vaciar. | Los 3 primeros retornan `True`; el repetido y el 4.º retornan `False`; al quitar/vaciar se actualiza la lista correctamente. |
| **CB-14** | `main.manejador_errores()` | Formateo de traza de excepción y disparo de alerta global (`sys.excepthook`) | Invocar `manejador_errores` simulando una excepción (`RuntimeError`) con `QMessageBox` sustituido en prueba (`mock`). | Construye el mensaje técnico completo con `traceback` y muestra la alerta sin terminar el proceso de forma silenciosa. |

---

### 6.3 Diseño de Pruebas Unitarias de Caja Negra

| ID | Funcionalidad Probada | Técnica Aplicada | Datos / Acciones de Entrada | Comportamiento Esperado |
| :--- | :--- | :--- | :--- | :--- |
| **CN-01** | Inicio de sesión (`RF-01`) | Clases válidas e inválidas | Probar con `("admin", "1234")`, contraseña incorrecta, usuario inexistente y campos vacíos. | Solo concede el acceso con `admin` / `1234`; en los demás casos rechaza el ingreso. |
| **CN-02** | Consulta de catálogo (`RF-02`) | Prueba funcional base | Registrar 3 libros y consultar la lista general del catálogo. | Muestra los 3 libros registrados con sus datos completos (título, código, ubicación, copias, autor y etiquetas). |
| **CN-03** | Búsqueda y sugerencias (`RF-03`) | Clases de equivalencia | Buscar por parte del título, por código, por `#etiqueta` y por un texto que no coincida con ningún libro. | Presenta primero las coincidencias exactas y luego libros relacionados por etiqueta; devuelve vacío si no hay coincidencias. |
| **CN-04** | Alta de libros (`RF-04`) | Entradas válidas e inválidas | Registrar un libro válido; luego intentar registrar otro con el mismo código y otro con símbolos prohibidos (`LIB/01`, `A:B`). | Guarda el libro válido y rechaza tanto el código repetido como los códigos con caracteres no permitidos. |
| **CN-05** | Edición de libro con préstamos activos (`RF-05`) | Valores límite en cantidad total | En un libro con 2 copias prestadas, cambiar el total a `2` (mínimo válido), a `4` (válido) y a `1` (inválido). | Acepta `2` (0 disponibles) y `4` (2 disponibles); rechaza `1` avisando que no puede haber menos copias que las prestadas. |
| **CN-06** | Eliminación de libro (`RF-05`) | Tabla de decisión | Intentar borrar un libro que tiene una copia prestada y borrar otro que tiene todas sus copias en estantería. | Bloquea el borrado del libro prestado y elimina sin problema el libro libre junto con su portada. |
| **CN-07** | Alta de lectores (`RF-06`) | Valores límite (teléfono de 9, 10 y 11 dígitos) | Registrar un estudiante y un lector de público general válidos; luego probar teléfono de 9 y 11 dígitos, teléfono con letras, nombre con números y código/CURP repetido. | Solo guarda lectores con nombre sin números, teléfono exacto de 10 dígitos numéricos e identificación única. |
| **CN-08** | Búsqueda y edición de lectores (`RF-07`) | Clases de equivalencia | Buscar a un lector por nombre, identificación y teléfono; modificar su nombre, carrera y teléfono. | Encuentra al lector por cualquiera de los 3 datos y guarda los cambios solicitados. |
| **CN-09** | Carrito de préstamos (`RF-08`) | Valores límite (`0`, `1`, `3`, `4` libros) | Intentar abrir el carrito vacío; agregar 1, 2 y 3 libros; intentar agregar un libro repetido y un 4.º libro; quitar un libro y vaciar todo. | No permite prestar con carrito vacío, acepta hasta 3 libros distintos, rechaza repetidos y el 4.º libro, y permite quitar o vaciar. |
| **CN-10** | Préstamo y bloqueo por castigo (`RF-09`) | Valores límite de plazo (`1` y `30` días) | Prestar libros por 1 día y por 30 días a un lector sin sanciones; intentar prestar a un lector que tiene bloqueo activo. | Registra el préstamo y descuenta copias al lector habilitado; impide el préstamo al lector bloqueado sin tocar el inventario. |
| **CN-11** | Devolución parcial y total (`RF-10`) | Prueba de flujo funcional | Con un lector que debe 2 libros y otro que no debe ninguno: consultar deudores, devolver 1 libro y después el segundo. | Solo aparece el lector con adeudo; al entregar 1 libro sigue con 1 pendiente; al entregar el 2.º sale de la lista y el préstamo queda cerrado. |
| **CN-12** | Multas y castigos por retraso (`RF-11`) | Valores límite de atraso (`0`, `1`, `2`, `3` días) | Devolver libros a tiempo, con 1 día de retraso, con 2 días y con 3 días de retraso. | Calcula multas de `$0.00`, `$20.00`, `$40.00` (sin bloqueo) y `$60.00` (activando bloqueo de 7 días al superar 2 días de retraso). |
| **CN-13** | Estantes y reubicación masiva (`RF-12`) | Valores límite (`A`–`Z`) y tabla de decisión | Crear nuevos estantes, agregar y borrar separaciones moviendo libros a otra ubicación o dejándolos sin ubicación, y probar el tope en el estante `Z`. | Reubica los libros según la opción elegida, borra la separación o estante correctamente e impide crear estantes después de la `Z`. |
| **CN-14** | Portabilidad en equipo limpio (`RNF-01`, `RNF-02`, `RNF-03`, `RNF-06`, `RNF-07`) | Prueba en carpeta aislada | Copiar la ejecución a una carpeta temporal vacía (sin BD previa) y completar un ciclo entero (libro + portada + lector + préstamo + devolución). | Crea la base de datos y las carpetas de portadas de forma relativa dentro de esa ubicación y completa todo el flujo con respuesta ágil y sin errores. |

---

### 6.4 Matriz de Trazabilidad (`Requerimiento <-> Caso de Prueba`)

| Requerimiento | Resumen | Casos de Caja Blanca | Casos de Caja Negra | Módulo(s) Relacionado(s) |
| :---: | :--- | :---: | :---: | :--- |
| **RF-01** | Inicio de sesión del administrador | `CB-02` | `CN-01` | `ModeloLogin`, `ControladorLogin` |
| **RF-02** | Catálogo visual en cuadrícula | `CB-02` | `CN-02` | `ModeloLibros`, `ControladorPrincipal` |
| **RF-03** | Búsqueda en tiempo real y recomendaciones | `CB-03` | `CN-03` | `ModeloLibros`, `ControladorPrincipal` |
| **RF-04** | Alta de libros, etiquetas y portadas | `CB-01`, `CB-12` | `CN-04` | `ModeloLibros`, `ModeloEtiquetas`, `rutas.py`, `ControladorAnadirLibro` |
| **RF-05** | Edición y eliminación protegida de libros | `CB-04`, `CB-05`, `CB-12` | `CN-05`, `CN-06` | `ModeloLibros`, `ControladorDetallesLibro`, `ControladorAnadirLibro` |
| **RF-06** | Registro y validación de lectores | `CB-06` | `CN-07` | `ModeloLectores`, `ControladorAnadirUsuario` |
| **RF-07** | Búsqueda y edición de lectores | `CB-06` | `CN-08` | `ModeloLectores`, `ControladorEditarUsuario` |
| **RF-08** | Carrito de préstamos (máx. 3, quitar y vaciar) | `CB-13` | `CN-09` | `ControladorPrincipal`, `ControladorPrestar` |
| **RF-09** | Registro seguro de préstamos y bloqueo por castigo | `CB-07`, `CB-08` | `CN-10` | `ModeloLectores`, `ModeloPrestamos`, `ControladorPrestar` |
| **RF-10** | Devoluciones parciales y totales | `CB-09` | `CN-11` | `ModeloLectores`, `ModeloPrestamos`, `ControladorRecibirLibros` |
| **RF-11** | Cálculo de retraso, multas y castigo de 7 días | `CB-07`, `CB-09`, `CB-10` | `CN-12` | `modelo/reglas.py`, `ModeloPrestamos`, `ControladorRecibirLibros` |
| **RF-12** | Mapa de estantes (`A`–`Z`) y reubicación masiva | `CB-11` | `CN-13` | `ModeloUbicaciones`, `ModeloLibros`, `ControladorUbicaciones` |
| **RNF-01** | Portabilidad sin rutas fijas | `CB-12` | `CN-14` | `rutas.py` |
| **RNF-02** | Creación automática de BD y datos iniciales | `CB-02` | `CN-14` | `database/conexion.py`, `main.py` |
| **RNF-03** | Transacciones seguras (`commit`, `rollback`, cierre) | `CB-01`, `CB-08`, `CB-09` | `CN-14` | `modelo/modelos.py` (`abrir_conexion`) |
| **RNF-04** | Usabilidad, tema oscuro y alertas de validación | — *(validación visual/UI)* | `CN-01`, `CN-04`, `CN-07`, `CN-09` | `vista/*.py`, `controlador/*.py` |
| **RNF-05** | Manejo global de errores inesperados | `CB-14` | — *(fallo interno)* | `main.py` (`manejador_errores`) |
| **RNF-06** | Compatibilidad Windows / Linux y Python 3.9+ | `CB-12` | `CN-14` | `rutas.py`, `iniciar.bat`, `iniciar.sh`, `construir_exe.bat` |
| **RNF-07** | Respuesta ágil sobre SQLite local | `CB-03` | `CN-02`, `CN-03`, `CN-14` | `modelo/modelos.py` |

---

### 6.5 Resultados Obtenidos — Matriz de Cumplimiento (`Cumplimiento <-> Resultado`)

La suite automatizada se ejecutó desde el entorno virtual del proyecto mediante el comando `python3 -m unittest discover -s tests -v`. Los **28 casos de prueba diseñados** (`14` de caja blanca en `tests/test_caja_blanca.py` y `14` de caja negra en `tests/test_caja_negra.py`, desglosados en **39 subpruebas** que evalúan tanto la capa de datos como los controladores e interfaz en modo `offscreen`) finalizaron sin errores ni fallos sobre bases de datos SQLite temporales aisladas.

#### Resumen de Ejecución

| Indicador | Valor |
| :--- | :---: |
| **Total de casos diseñados** | `28` (`14` Caja Blanca + `14` Caja Negra — `39` subpruebas ejecutadas) |
| **Casos aprobados (`Cumple`)** | `28 / 28` (`39 / 39` subpruebas en `OK`) |
| **Casos fallidos (`No cumple`)** | `0` |
| **Casos pendientes** | `0` |
| **Porcentaje de cumplimiento** | `100 %` |
| **Tiempo total de ejecución** | `1.232 s` |
| **Entorno y fecha de ejecución** | `Python 3 (.venv), PyQt6 y SQLite 3 en VS Code (Windows / Linux) — 30/11/2026` |

#### Evidencia de Ejecución en Terminal (`unittest`)

![Ejecución exitosa de las pruebas unitarias con unittest](docs/unittest.png)
*Figura 1: Evidencia de ejecución en terminal integrada de VS Code mostrando las 39 subpruebas aprobadas (`OK` en `1.232 s`).*

#### Matriz de Cumplimiento vs. Resultado

| ID Caso | Tipo | Req. Asociado | Resultado Esperado | Resultado Obtenido | Cumplimiento | Observaciones |
| :---: | :---: | :---: | :--- | :--- | :---: | :--- |
| **CB-01** | Caja Blanca | `RF-04`, `RNF-03` | Confirma en éxito y revierte en error sin bloquear SQLite | Guardó el registro válido (`commit`), revirtió el bloque completo ante `IntegrityError` y liberó la conexión inmediatamente | Cumple | `test_CB01` en `0.01 s`; sin bloqueos `database is locked`. |
| **CB-02** | Caja Blanca | `RF-01`, `RNF-02` | Crea 7 tablas y datos iniciales sin duplicarlos al repetir | Se crearon exactamente las 7 tablas, 1 usuario `admin`, 20 ubicaciones y 5 etiquetas tras múltiples llamadas a `conectar()` | Cumple | Comprobada no duplicación de datos semilla. |
| **CB-03** | Caja Blanca | `RF-03`, `RNF-07` | Cubre búsqueda vacía, sin etiquetas y recomendaciones sin repetir | Retornó `[]` sin coincidencias, solo el libro directo cuando no hay etiquetas y similares exactos sin confundir `#CIENCIA` con `#CIENCIA_FICCION` | Cumple | Coincidencia exacta de etiquetas con `ESCAPE '\'`. |
| **CB-04** | Caja Blanca | `RF-05` | Recalcula disponibles y rechaza total menor a prestados | Con 2 copias prestadas rechazó `total=1` con `ValueError` y actualizó `total=5` dejando `3` disponibles | Cumple | Conserva íntegro el conteo de préstamos activos. |
| **CB-05** | Caja Blanca | `RF-05` | Impide borrar libro prestado y borra el libro libre | Retornó `False` mientras existía 1 copia prestada y `True` tras registrar su devolución, eliminando el libro de BD | Cumple | Evita préstamos huérfanos en `Detalle_Prestamos`. |
| **CB-06** | Caja Blanca | `RF-06`, `RF-07` | Valida identificación duplicada con y sin exclusión de ID propio | Retornó `True` en alta duplicada, `False` al excluir el propio `id_lector` y `True` al comparar contra otro lector | Cumple | Permite editar al lector sin colisionar consigo mismo. |
| **CB-07** | Caja Blanca | `RF-09`, `RF-11` | Distingue sin castigo, castigo vencido y castigo vigente | Retornó `None` para `NULL` y fechas pasadas, y devolvió la fecha `YYYY-MM-DD` para sanciones que vencen hoy o después | Cumple | Probadas las 3 ramas temporales y lector inexistente. |
| **CB-08** | Caja Blanca | `RF-09`, `RNF-03` | Préstamo seguro con reversión ante falta de stock y `+5 h` de tolerancia | Ante un segundo libro agotado o lista vacía hizo `rollback` total sin descontar el primero; en préstamo válido fijó `salida + 5d 5h` | Cumple | Atomicidad verificada en `Prestamos` y `Libros`. |
| **CB-09** | Caja Blanca | `RF-10`, `RF-11`, `RNF-03` | Acota copias al total, cierra préstamo como `FINALIZADO` y guarda castigo | Mantuvo `ACTIVO` tras entrega parcial, cambió a `FINALIZADO` al entregar el último libro, acotó stock al total y fijó bloqueo de 7 días | Cumple | Nunca excede `cantidad_total` ni acorta castigos previos. |
| **CB-10** | Caja Blanca | `RF-11` | Calcula días con redondeo hacia arriba, multa de \$20/día y castigo `> 2` días | `0 días / $0.00` a tiempo, `1 día / $20.00` con `+10 s`, `2 días / $40.00` sin castigo y `3 días / $60.00` con castigo en `+2d 1s` | Cumple | 7 subcasos límite evaluados en `calcular_retraso_y_multa`. |
| **CB-11** | Caja Blanca | `RF-12` | Limpia ubicación de libros al borrar estante y borra última separación numérica | En estante con filas `1..10` eliminó la separación `10` (orden numérico) y al borrar el estante dejó los libros con `id_ubicacion = NULL` | Cumple | Evita error de orden alfabético (`'9'` vs `'10'`). |
| **CB-12** | Caja Blanca | `RF-04`, `RNF-01`, `RNF-06` | Normaliza extensión de portada, borra versión previa y maneja mismo archivo | Convirtió `.JPG` a `.jpg`, reemplazó por `.png` borrando la previa, normalizó `.webp` a `.png` y conservó archivo en `samefile` | Cumple | Compatible con sistemas sensibles a mayúsculas (Linux). |
| **CB-13** | Caja Blanca | `RF-08` | Controla tope de 3 libros, evita repetidos y actualiza carrito al quitar/vaciar | Aceptó 3 libros distintos, rechazó repetido y 4.º libro, y actualizó lista y texto del botón al quitar y vaciar | Cumple | Probado sobre `ControladorPrincipal` en modo `offscreen`. |
| **CB-14** | Caja Blanca | `RNF-05` | Captura excepción inesperada y genera aviso con detalle del error | Interceptó `RuntimeError` simulado, formateó la traza completa con `traceback` y desplegó el cuadro crítico | Cumple | Validado mediante `mock` de `QMessageBox`. |
| **CN-01** | Caja Negra | `RF-01`, `RNF-04` | Permite entrar solo con credenciales válidas y cerrar sesión | Aceptó `admin` / `1234` (con botón e `Enter`), rechazó vacíos/claves erróneas y cerró sesión regresando al Login sin cerrar la app | Cumple | 2 subpruebas (`CN01_a` modelo y `CN01_b` interfaz). |
| **CN-02** | Caja Negra | `RF-02`, `RNF-07` | Muestra todos los libros en cuadrícula adaptativa sin deformar tarjetas | Listó todos los libros con metadatos completos y ajustó columnas dinámicamente (`760 px` vs `1920 px`) manteniendo tarjetas de `210x398 px` | Cumple | 2 subpruebas (`CN02_a` datos y `CN02_b` adaptabilidad UI). |
| **CN-03** | Caja Negra | `RF-03`, `RNF-07` | Filtra por título, código y `#etiqueta` mostrando sugerencias | Devolvió coincidencias directas seguidas de similares, `[]` en texto inexistente y consulta fluida (`< 0.05 s`) con 1,000 libros | Cumple | Respuesta inmediata verificada con catálogo de prueba masivo. |
| **CN-04** | Caja Negra | `RF-04`, `RNF-04` | Registra libros válidos y rechaza código repetido o con símbolos prohibidos | Guardó el libro normalizado en mayúsculas y mostró alertas claras ante código repetido, campos vacíos o símbolos `/ : * " \|` | Cumple | 2 subpruebas (`CN04_a` modelo y `CN04_b` formulario). |
| **CN-05** | Caja Negra | `RF-05` | Permite editar respetando copias prestadas y bloquea totales inválidos | Con 2 prestados aceptó totales `2` y `4`, rechazó `1` con alerta, mantuvo código bloqueado y limpió etiquetas con botón *Limpiar* | Cumple | 2 subpruebas (`CN05_a` límites y `CN05_b` ventana edición). |
| **CN-06** | Caja Negra | `RF-05` | Bloquea borrado de libro prestado y elimina libro libre con portada | Impidió borrar el ejemplar prestado conservando su portada; borró el ejemplar libre junto con su archivo `.png` y lo quitó del carrito | Cumple | 2 subpruebas (`CN06_a` modelo y `CN06_b` ficha detalles). |
| **CN-07** | Caja Negra | `RF-06`, `RNF-04` | Valida tipo de lector, nombre sin números, teléfono de 10 dígitos y unicidad | Registró alumno y público general válidos; rechazó teléfono de 9 dígitos o con letras, nombre con números, alumno sin carrera y duplicados | Cumple | Probados 6 subcasos inválidos + tope `maxLength(10)`. |
| **CN-08** | Caja Negra | `RF-07` | Encuentra lectores por nombre/ID/teléfono y guarda sus cambios | Localizó al lector por los 3 criterios, validó formato/carrera antes de guardar y persistió los cambios en mayúsculas | Cumple | 2 subpruebas (`CN08_a` búsqueda y `CN08_b` edición UI). |
| **CN-09** | Caja Negra | `RF-08`, `RNF-04` | Respeta límite de 3 libros en carrito, sin duplicados, quitar y vaciar | Bloqueó abrir carrito vacío, admitió hasta 3 títulos, sincronizó filas ante borrado externo, quitó individualmente y vació el carrito | Cumple | Verificado límite de `SpinBox` (`1` a `30` días). |
| **CN-10** | Caja Negra | `RF-09` | Presta entre 1 y 30 días y bloquea a lectores castigados | Registró préstamos límite de `1` y `30` días descontando inventario, e impidió el préstamo al lector con bloqueo vigente | Cumple | 2 subpruebas (`CN10_a` plazos y `CN10_b` bloqueo UI). |
| **CN-11** | Caja Negra | `RF-10` | Lista solo lectores con adeudo y cierra folio al completar entregas | Mostró únicamente al lector deudor, procesó devolución parcial manteniendo 1 pendiente y pasó a `FINALIZADO` al devolver el segundo | Cumple | 2 subpruebas (`CN11_a` modelo y `CN11_b` ventana recibir). |
| **CN-12** | Caja Negra | `RF-11` | Calcula multas (\$0, \$20, \$40, \$60+) y bloquea 7 días al superar 2 días | Generó montos exactos de `$0.00`, `$20.00`, `$40.00` (sin castigo) y `$60.00` con bloqueo de 7 días para 3 días de atraso en BD y pantalla | Cumple | 2 subpruebas (`CN12_a` persistencia y `CN12_b` resumen UI). |
| **CN-13** | Caja Negra | `RF-12` | Crea/borra estantes (`A`–`Z`) y separaciones reubicando libros | Creó estantes `A`–`Z` deteniéndose en `Z`, movió libros a otra ubicación o `NULL` al borrar fila y desasignó libros al borrar estante | Cumple | 3 subpruebas (`CN13_a`, `CN13_b` y `CN13_c`). |
| **CN-14** | Caja Negra | `RNF-01`, `RNF-02`, `RNF-03`, `RNF-06`, `RNF-07` | Completa ciclo portable en carpeta temporal sin BD previa | En un subproceso aislado sin `biblioteca.db` autogeneró la BD, guardó portada relativa y completó libro + lector + préstamo + devolución | Cumple | Confirma portabilidad real 100 % relativa (`~0.1 s`). |

---

## 7. Manual de Usuario (Operación del Sistema)

### 7.1 Inicio y Cierre de Sesión
1. Abra el programa haciendo doble clic en **`iniciar.bat`** en Windows (o ejecutando `./iniciar.sh` / `bash iniciar.sh` en Linux/macOS, o **`Biblioteca.exe`** si usa la versión compilada).
2. En la ventana **Acceso al Sistema**, escriba el usuario y contraseña (por defecto: usuario `admin`, contraseña `1234`).
3. Haga clic en **Ingresar** o presione `Enter`.
4. Cuando termine su turno, pulse **Cerrar sesión** en la esquina superior derecha del panel principal para cerrar cualquier ventana abierta y regresar de forma segura a la pantalla de acceso.

![Ventana de Acceso al Sistema](docs/login.png)
*Figura 2: Pantalla de Acceso al Sistema con formulario centrado en tema oscuro.*

### 7.2 Pantalla Principal y Búsqueda Inteligente
Al entrar se abre la ventana maximizada **BIBLIOTECA ADMINISTRADOR** con tres zonas:
- **Barra superior:** buscador en tiempo real (con botón `✕` para limpiar el filtro), botón **Buscar** y botón **Carrito de préstamos (N)**.
  - Puede escribir parte del título, el código del libro o una etiqueta (por ejemplo `#CIENCIA`).
  - Primero aparecen las coincidencias directas y después libros similares que comparten etiquetas.
- **Barra de herramientas:** accesos a *Añadir libro*, *Añadir usuario*, *Editar usuario*, *Recibir libros* y *Gestionar ubicaciones*.
- **Catálogo en cuadrícula:** tarjetas con portada, título, indicador de copias disponibles (*Disponibles* / *Agotado*), etiquetas y botón **Ver detalles**.

![Pantalla Principal y Catálogo Adaptativo](docs/menu_principal.png)
*Figura 3: Panel principal maximizado mostrando el catálogo adaptativo con portadas, existencias disponibles y controles de sesión.*

### 7.3 Gestión de Libros y Portadas
- **Añadir un libro nuevo:**
  1. Haga clic en **Añadir libro**.
  2. Llene título, código único (sin símbolos como `/` o `:`), ubicación, cantidad total, páginas y autor/creador.
  3. Si desea agregar portada, pulse **Seleccionar imagen** y elija un archivo `.png`, `.jpg` o `.jpeg`.
  4. Agregue etiquetas existentes con **Agregar**, cree una nueva escribiendo el nombre y pulsando **Crear nueva** (o `Enter`), o use **Limpiar** si desea quitar las etiquetas seleccionadas.
  5. Pulse **Guardar libro en sistema**.
- **Ver detalles, editar o eliminar:**
  1. En cualquier tarjeta del catálogo, pulse **Ver detalles**.
  2. Desde ahí puede **Cambiar portada**, **Borrar portada**, **Editar datos / Cambiar lugar**, **Añadir a lista de préstamo**, **Prestar a usuario** o **Eliminar libro del sistema**.
  3. *Nota:* Si el libro tiene ejemplares prestados sin devolver, el sistema no permitirá eliminarlo ni bajar la cantidad total por debajo de las copias prestadas.

![Formulario Añadir Nuevo Libro](docs/agregar_libro.png)
*Figura 4: Ventana de alta de libros con selección de ubicación, carga de portada y administración de etiquetas.*

### 7.4 Registro y Edición de Lectores
- **Registrar nuevo lector:**
  1. Haga clic en **Añadir usuario**.
  2. Elija el tipo de registro:
     - `escuela`: pide código de estudiante y carrera.
     - `publico general`: pide CURP y oculta el campo de carrera.
  3. Escriba el nombre completo (sin números) y un teléfono de exactamente **10 dígitos**.
  4. Pulse **Guardar usuario**. Si esa identificación ya existe, el sistema mostrará un aviso.
- **Editar lector existente:**
  1. Haga clic en **Editar usuario**.
  2. Busque al lector por nombre, identificación o teléfono y selecciónelo en la lista.
  3. Modifique los datos necesarios y pulse **Guardar cambios**.

![Formulario Añadir Nuevo Usuario](docs/agregar_usuario.png)
*Figura 5: Formulario adaptativo para el registro de estudiantes y público general.*

### 7.5 Registro de Préstamos (Carrito)
1. En la ficha de detalles de cada libro, pulse **Añadir a lista de préstamo** (máximo 3 libros) o **Prestar a usuario** para abrir el carrito directamente.
2. En la ventana **Prestar Libros a Usuario**:
   - Busque y elija al lector.
   - Ajuste el plazo de cada libro (`Días: 1` a `30`).
   - Si necesita corregir la selección, use **Quitar** junto a un libro o **Vaciar carrito**.
3. Pulse **Confirmar préstamo**.
   - Si el lector está castigado, el programa avisa hasta qué fecha dura el bloqueo y cancela el préstamo.
   - Si todo está correcto, suena el audio de confirmación, el carrito se vacía y las copias disponibles se actualizan al momento.

### 7.6 Recepción de Devoluciones, Multas y Sanciones
1. Haga clic en **Recibir libros** en la pantalla principal.
2. Busque y seleccione al lector (solo salen lectores con libros pendientes).
3. Marque la casilla junto a cada libro que está devolviendo. Cada uno muestra su fecha y hora límite en español.
4. Pulse **Confirmar devolución seleccionada**.
5. Aparecerá un **Resumen de Devolución** con:
   - Cantidad de libros devueltos.
   - Multa total a cobrar (si hubo retraso: \$20.00 MXN por día o fracción por cada libro).
   - Aviso de bloqueo por 7 días si algún libro superó los 2 días de retraso.

![Ventana Recibir Libros Prestados](docs/recibir_libros.png)
*Figura 6: Recepción de devoluciones filtrando lectores con préstamos pendientes y mostrando la fecha límite de entrega.*

### 7.7 Administración del Mapa de Ubicaciones
1. Haga clic en **Gestionar ubicaciones**.
2. Elija un estante en **Estante actual** para ver sus espacios en `Lado 1 (Izquierdo)` y `Lado 2 (Derecho)` (por ejemplo `A1-1`, `A2-1`).
3. Opciones disponibles:
   - **Añadir separación:** agrega un nuevo nivel en ambos lados del estante actual.
   - **Borrar última separación:** elimina el nivel más alto; si hay libros asignados ahí, abre una ventana para moverlos a otra ubicación o dejarlos sin lugar asignado.
   - **Crear nuevo estante:** agrega la siguiente letra de estante (`A` hasta `Z`) con su primera separación.
   - **Borrar estante:** pide confirmación indicando cuántos libros se quedarán sin ubicación y elimina el estante completo.

![Ventana Gestionar Mapa de Ubicaciones](docs/gestionar_ubicaciones.png)
*Figura 7: Mapa visual del Estante A organizado en Lado 1 (Izquierdo) y Lado 2 (Derecho).*

---

## 8. Guía de Instalación, Portabilidad y Despliegue

### 8.1 Requisitos del Sistema

| Componente | Requisito Mínimo |
| :--- | :--- |
| **Sistema Operativo** | Windows 10/11 (principal), Linux o macOS |
| **Procesador y Memoria** | Cualquier equipo x64/ARM64 moderno, 512 MB de RAM libres |
| **Espacio en Disco** | ~100 MB (incluyendo entorno PyQt6 y portadas) |
| **Software (Modo Carpeta)** | Python 3.9 o superior (con `pip` y `venv`) |
| **Software (Modo `.exe`)** | Ninguno (no necesita Python instalado) |

### 8.2 Portabilidad Copiando la Carpeta (Con Python)

1. **Copie la carpeta completa** `proyecto_biblioteca` a una memoria USB o a otra computadora.
   - *Si quiere conservar sus datos:* mantenga `biblioteca.db` y `recursos/imagenes/`.
   - *Si quiere empezar en limpio:* puede borrar u omitir `biblioteca.db` y el programa la creará sola al abrirse.
2. En **Windows**, asegúrese de tener Python 3.9+ instalado (marcando **"Add python.exe to PATH"**) y haga **doble clic en `iniciar.bat`**:
   - Busca primero un entorno virtual local (`.venv` / `venv`) o una instalación válida de Python 3.9+.
   - La primera vez crea `.venv` automáticamente e instala `PyQt6` desde `requirements.txt`.
   - Inicia el programa.
3. En **Linux o macOS**, abra una terminal dentro de la carpeta y ejecute:
   ```bash
   ./iniciar.sh
   # o también:
   bash iniciar.sh
   ```
   - Si `PyQt6` no está instalado, el script crea un entorno virtual `.venv` automáticamente para evitar conflictos con el Python del sistema.

### 8.3 Generación de Ejecutable Independiente (Sin Python)

Si la computadora del mostrador **no tiene Python ni acceso a internet**:

1. En un equipo Windows con Python y conexión a internet, ejecute **`construir_exe.bat`**.
2. El script compilará el proyecto con PyInstaller y copiará `biblioteca.db` y `recursos/` dentro de **`dist\Biblioteca\`**.
3. Copie la carpeta **`dist\Biblioteca\`** completa al equipo destino y abra **`Biblioteca.exe`**.

> **Importante:** No separe `Biblioteca.exe` de sus carpetas (`_internal/`, `recursos/`) ni de `biblioteca.db`; todo debe permanecer junto.

### 8.4 Respaldo y Migración de Información

Toda la información viva del sistema se guarda únicamente en dos lugares:
- **`biblioteca.db`**: libros, lectores, préstamos, devoluciones, multas, ubicaciones, etiquetas y administradores.
- **`recursos/imagenes/`**: archivos de portada de los libros.

Para hacer un respaldo, solo cierre el programa y copie ambos elementos a una memoria externa o a la nube.

### 8.5 Solución de Problemas Frecuentes

| Problema | Causa Probable | Cómo Resolverlo |
| :--- | :--- | :--- |
| `iniciar.bat` dice que no encontró Python 3.9+ | Python no está instalado, es una versión anterior o no se agregó al `PATH` | Instale Python 3.9+ desde [python.org](https://www.python.org/downloads/) marcando *"Add python.exe to PATH"* y vuelva a abrir `iniciar.bat`. |
| Error `externally-managed-environment` al instalar en Linux | Falta el paquete para crear entornos virtuales (`python3-venv`) | Instale `python3-venv` (ej. `sudo apt install python3-venv`) o instale `PyQt6` desde el gestor de paquetes de su distribución. |
| No se escucha sonido al prestar o devolver | Falta `recursos/sonidos/exito.wav` o el equipo está silenciado | Revise el volumen y confirme que exista `exito.wav`. El programa sigue funcionando normal aunque no haya audio. |
| Un libro no muestra su portada | La imagen no se copió o su nombre no coincide con el código | Revise en `recursos/imagenes/` que el archivo se llame `<CODIGO>.png`, `.jpg` o `.jpeg`, o vuélvalo a cargar desde *Ver detalles*. |

---

## 9. Conclusiones y Trabajo Futuro

### Conclusiones

El **Sistema de Gestión de Biblioteca Universitaria** desarrollado por el **Equipo 4** ofrece una herramienta práctica, sencilla de trasladar y lista para usarse en el trabajo diario de una biblioteca académica. En un solo programa reúne el catálogo visual con portadas, la búsqueda inteligente por etiquetas, el registro de estudiantes y público general, el mapa de estantes, el carrito de préstamos y el cálculo automático de multas y castigos.

Trabajar con una **metodología iterativa e incremental en 3 semanas** y organizar el código con el patrón **MVC** permitió construir el sistema paso a paso, aplicar 14 mejoras clave de integridad, adaptabilidad y experiencia de usuario, y comprobar su calidad de forma objetiva. Los **28 casos de prueba unitarios en `unittest` (14 de caja blanca y 14 de caja negra, ejecutados a través de 39 subpruebas automatizadas en `1.232 s`)** alcanzaron un **100 % de cumplimiento**, confirmando que el sistema satisface la totalidad de los requisitos funcionales y no funcionales planteados.

### Trabajo Futuro

Para versiones posteriores del sistema se proponen las siguientes mejoras:

1. **Mayor seguridad en contraseñas:** guardar las contraseñas de `Usuarios_Admin` cifradas con hash seguro (`hashlib.scrypt` o `bcrypt`) y añadir una ventana para administrar varios bibliotecarios y cambiar contraseñas.
2. **Reportes y estadísticas:** exportar a CSV o PDF el inventario completo, préstamos vencidos, multas cobradas y libros más solicitados por carrera.
3. **Historial por lector y por libro:** agregar una pantalla para consultar todos los préstamos pasados y multas pagadas de un lector o ejemplar.
4. **Respaldo con un clic:** incluir un botón de *"Exportar respaldo (.zip)"* que empaquete automáticamente `biblioteca.db` y `recursos/imagenes/` con fecha.
5. **Lectura con escáner de código de barras:** aprovechar los campos de código de libro y código de estudiante para capturarlos directamente con un lector USB en mostrador.
