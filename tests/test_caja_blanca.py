"""
test_caja_blanca.py
===================
Pruebas unitarias de CAJA BLANCA (CB-01 a CB-14).

Revisan la logica interna del codigo: ramas if/else, transacciones
(commit / rollback), excepciones y calculos exactos.

Ejecutar desde la carpeta del proyecto con:
    python -m unittest discover -s tests -v
"""

import os
import sqlite3
import sys
import unittest
from datetime import datetime, timedelta
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from utilidades import (  # noqa: E402
    BaseDatosTemporal, FORMATO, hoy_mas, requiere_pyqt, obtener_app
)

import rutas  # noqa: E402
from modelo.modelos import abrir_conexion  # noqa: E402
from modelo.reglas import calcular_retraso_y_multa  # noqa: E402


class PruebasCajaBlanca(BaseDatosTemporal):

    # ------------------------------------------------------------------
    # CB-01  abrir_conexion(): commit, rollback y cierre
    # ------------------------------------------------------------------
    def test_CB01_abrir_conexion_commit_rollback_y_cierre(self):
        """CB-01 abrir_conexion(): guarda, revierte ante error y cierra"""
        insertar = "INSERT INTO Libros (titulo, codigo, cantidad_total, cantidad_disponible) VALUES (?, ?, 1, 1)"

        # 1) insercion valida: se guarda (commit)
        with abrir_conexion() as con:
            con.execute(insertar, ("LIBRO UNO", "C1"))
        self.assertEqual(self.consultar_uno("SELECT COUNT(*) FROM Libros WHERE codigo = 'C1'")[0], 1)

        # 2) codigo duplicado: lanza IntegrityError y revierte TODO el bloque
        with self.assertRaises(sqlite3.IntegrityError):
            with abrir_conexion() as con:
                con.execute(insertar, ("LIBRO DOS", "C2"))
                con.execute(insertar, ("LIBRO REPETIDO", "C1"))
        self.assertEqual(
            self.consultar_uno("SELECT COUNT(*) FROM Libros WHERE codigo = 'C2'")[0], 0,
            "el rollback debe deshacer tambien C2",
        )

        # 3) la base queda libre: una nueva escritura inmediata funciona
        with abrir_conexion() as con:
            con.execute(insertar, ("LIBRO TRES", "C3"))
        self.assertEqual(self.consultar_uno("SELECT COUNT(*) FROM Libros")[0], 2)

        # la conexion siempre se cierra al salir del bloque
        with abrir_conexion() as con:
            pass
        with self.assertRaises(sqlite3.ProgrammingError):
            con.execute("SELECT 1")

    # ------------------------------------------------------------------
    # CB-02  conectar(): tablas y datos iniciales sin duplicar
    # ------------------------------------------------------------------
    def test_CB02_conectar_crea_tablas_y_datos_sin_duplicar(self):
        """CB-02 conectar(): crea 7 tablas y datos iniciales una sola vez"""
        import database.conexion as conexion

        # setUp ya la ejecuto una vez; se repite dos veces mas
        conexion.conectar()
        conexion.conectar()

        tablas = self.consultar(
            "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'"
        )
        self.assertEqual(
            sorted(t[0] for t in tablas),
            sorted(["Usuarios_Admin", "Lectores", "Ubicaciones", "Libros",
                    "Prestamos", "Detalle_Prestamos", "Etiquetas"]),
        )
        self.assertEqual(self.consultar_uno("SELECT COUNT(*) FROM Usuarios_Admin WHERE usuario='admin'")[0], 1)
        self.assertEqual(self.consultar_uno("SELECT COUNT(*) FROM Usuarios_Admin")[0], 1)
        self.assertEqual(self.consultar_uno("SELECT COUNT(*) FROM Ubicaciones")[0], 20)
        self.assertEqual(self.consultar_uno("SELECT COUNT(*) FROM Etiquetas")[0], 5)

    # ------------------------------------------------------------------
    # CB-03  buscar_libros(): ramas de busqueda y recomendaciones
    # ------------------------------------------------------------------
    def test_CB03_buscar_libros_ramas(self):
        """CB-03 buscar_libros(): sin resultados, sin etiquetas y con similares"""
        self.crear_libro("ALG-01", "ALGEBRA", etiquetas="")
        self.crear_libro("FIS-01", "FISICA", etiquetas="#CIENCIA")
        self.crear_libro("QUI-01", "QUIMICA", etiquetas="#CIENCIA")
        self.crear_libro("CF-01", "DUNE", etiquetas="#CIENCIA_FICCION")
        self.crear_libro("NOV-01", "NOVELA", etiquetas="#ROMANCE")

        # 1) texto sin coincidencias
        self.assertEqual(self.modelo_libros.buscar_libros("INEXISTENTE"), [])

        # 2) libro directo sin etiquetas: no hay similares
        resultado = self.modelo_libros.buscar_libros("ALGEBRA")
        self.assertEqual([libro[1] for libro in resultado], ["ALGEBRA"])

        # 3) libro directo con etiqueta: primero el directo, luego el similar exacto
        #    (sin confundir #CIENCIA con #CIENCIA_FICCION)
        resultado = self.modelo_libros.buscar_libros("FISICA")
        self.assertEqual([libro[1] for libro in resultado], ["FISICA", "QUIMICA"])
        ids = [libro[0] for libro in resultado]
        self.assertEqual(len(ids), len(set(ids)), "no debe repetir libros")

    # ------------------------------------------------------------------
    # CB-04  actualizar_libro(): total vs prestados
    # ------------------------------------------------------------------
    def test_CB04_actualizar_libro_recalcula_disponibles(self):
        """CB-04 actualizar_libro(): rechaza total menor a prestados"""
        id_libro = self.crear_libro("L-04", cantidad=3)
        id_lector = self.crear_lector("1001")
        self.prestar(id_lector, [id_libro])
        self.prestar(id_lector, [id_libro])  # 2 copias prestadas, 1 disponible

        libro = self.obtener_libro(id_libro)
        self.assertEqual((libro[4], libro[5]), (3, 1))

        # 1) total menor a las prestadas: error y sin cambios en la BD
        with self.assertRaises(ValueError):
            self.modelo_libros.actualizar_libro(id_libro, libro[1], libro[2], libro[3], 1, libro[6], libro[7], libro[8])
        libro = self.obtener_libro(id_libro)
        self.assertEqual((libro[4], libro[5]), (3, 1))

        # 2) total mayor: se recalculan los disponibles (5 - 2 = 3)
        self.modelo_libros.actualizar_libro(id_libro, libro[1], libro[2], libro[3], 5, libro[6], libro[7], libro[8])
        libro = self.obtener_libro(id_libro)
        self.assertEqual((libro[4], libro[5]), (5, 3))

    # ------------------------------------------------------------------
    # CB-05  eliminar_libro(): con y sin prestamos activos
    # ------------------------------------------------------------------
    def test_CB05_eliminar_libro_con_y_sin_prestamos(self):
        """CB-05 eliminar_libro(): bloquea si hay copias prestadas"""
        id_libro = self.crear_libro("L-05")
        id_lector = self.crear_lector("1002")
        self.prestar(id_lector, [id_libro])

        # 1) con prestamo activo: no se borra
        self.assertFalse(self.modelo_libros.eliminar_libro(id_libro))
        self.assertIsNotNone(self.obtener_libro(id_libro))

        # 2) se devuelve el libro y ahora si se puede borrar
        id_detalle = self.modelo_prestamos.obtener_prestamos_activos(id_lector)[0][0]
        self.modelo_prestamos.devolver_libro(id_detalle, id_libro, 0.0, 0, id_lector, False)
        self.assertTrue(self.modelo_libros.eliminar_libro(id_libro))
        self.assertIsNone(self.obtener_libro(id_libro))

    # ------------------------------------------------------------------
    # CB-06  existe_identificacion(): con y sin excluir_id
    # ------------------------------------------------------------------
    def test_CB06_existe_identificacion(self):
        """CB-06 existe_identificacion(): ramas con y sin excluir_id"""
        id_lector = self.crear_lector("220409428")
        otro_id = id_lector + 1

        self.assertTrue(self.modelo_lectores.existe_identificacion("220409428"))
        self.assertFalse(self.modelo_lectores.existe_identificacion("220409428", excluir_id=id_lector))
        self.assertTrue(self.modelo_lectores.existe_identificacion("220409428", excluir_id=otro_id))
        self.assertFalse(self.modelo_lectores.existe_identificacion("NO-EXISTE"))

    # ------------------------------------------------------------------
    # CB-07  obtener_castigo(): NULL, vencido y vigente
    # ------------------------------------------------------------------
    def test_CB07_obtener_castigo(self):
        """CB-07 obtener_castigo(): sin castigo, vencido y vigente"""
        sin_castigo = self.crear_lector("2001")
        vencido = self.crear_lector("2002")
        vigente = self.crear_lector("2003")
        vence_hoy = self.crear_lector("2004")
        for id_lector, fecha in ((vencido, hoy_mas(-1)), (vigente, hoy_mas(5)), (vence_hoy, hoy_mas(0))):
            self.ejecutar("UPDATE Lectores SET estado_castigo = ? WHERE id_lector = ?", (fecha, id_lector))

        self.assertIsNone(self.modelo_lectores.obtener_castigo(sin_castigo))
        self.assertIsNone(self.modelo_lectores.obtener_castigo(vencido))
        self.assertEqual(self.modelo_lectores.obtener_castigo(vigente), hoy_mas(5))
        self.assertEqual(self.modelo_lectores.obtener_castigo(vence_hoy), hoy_mas(0))
        self.assertIsNone(self.modelo_lectores.obtener_castigo(9999))

    # ------------------------------------------------------------------
    # CB-08  registrar_prestamo(): atomicidad y tolerancia de 5 horas
    # ------------------------------------------------------------------
    def test_CB08_registrar_prestamo_atomico(self):
        """CB-08 registrar_prestamo(): rollback total y +5 horas de tolerancia"""
        libro_a = self.crear_libro("A-08", cantidad=1)
        libro_b = self.crear_libro("B-08", cantidad=1)
        self.ejecutar("UPDATE Libros SET cantidad_disponible = 0 WHERE id_libro = ?", (libro_b,))
        id_lector = self.crear_lector("3001")

        # 1) libro A con stock + libro B sin stock: no se guarda nada
        with self.assertRaises(ValueError):
            self.modelo_prestamos.registrar_prestamo(id_lector, [(libro_a, 3), (libro_b, 3)])
        self.assertEqual(self.obtener_libro(libro_a)[5], 1, "el libro A debe conservar su stock")
        self.assertEqual(self.consultar_uno("SELECT COUNT(*) FROM Prestamos")[0], 0)
        self.assertEqual(self.consultar_uno("SELECT COUNT(*) FROM Detalle_Prestamos")[0], 0)

        # 2) libro inexistente o lista vacia
        with self.assertRaises(ValueError):
            self.modelo_prestamos.registrar_prestamo(id_lector, [(9999, 3)])
        with self.assertRaises(ValueError):
            self.modelo_prestamos.registrar_prestamo(id_lector, [])
        self.assertEqual(self.consultar_uno("SELECT COUNT(*) FROM Prestamos")[0], 0)

        # 3) prestamo valido de 5 dias
        self.modelo_prestamos.registrar_prestamo(id_lector, [(libro_a, 5)])
        prestamo = self.consultar_uno("SELECT estado, fecha_hora_salida FROM Prestamos")
        self.assertEqual(prestamo[0], "ACTIVO")
        self.assertEqual(self.obtener_libro(libro_a)[5], 0)

        limite = self.consultar_uno("SELECT fecha_hora_limite, dias_prestamo FROM Detalle_Prestamos")
        salida = datetime.strptime(prestamo[1], FORMATO)
        diferencia = datetime.strptime(limite[0], FORMATO) - salida
        esperado = timedelta(days=5, hours=5)
        self.assertLessEqual(abs(diferencia - esperado), timedelta(seconds=2))
        self.assertEqual(limite[1], 5)

    # ------------------------------------------------------------------
    # CB-09  devolver_libro(): tope, FINALIZADO y castigo
    # ------------------------------------------------------------------
    def test_CB09_devolver_libro(self):
        """CB-09 devolver_libro(): tope de copias, FINALIZADO y castigo"""
        libro_a = self.crear_libro("A-09", cantidad=1)
        libro_b = self.crear_libro("B-09", cantidad=1)
        id_lector = self.crear_lector("4001")
        self.modelo_prestamos.registrar_prestamo(id_lector, [(libro_a, 3), (libro_b, 3)])
        detalles = {fila[1]: fila[0] for fila in self.modelo_prestamos.obtener_prestamos_activos(id_lector)}

        # se simula un inventario inconsistente para probar el tope MIN(total, disponible + 1)
        self.ejecutar("UPDATE Libros SET cantidad_disponible = cantidad_total WHERE id_libro = ?", (libro_a,))

        # 1) se devuelve el primero, sin castigo
        self.modelo_prestamos.devolver_libro(detalles[libro_a], libro_a, 0.0, 0, id_lector, False)
        self.assertEqual(self.consultar_uno("SELECT estado FROM Prestamos")[0], "ACTIVO")
        self.assertIsNone(self.consultar_uno("SELECT estado_castigo FROM Lectores WHERE id_lector = ?", (id_lector,))[0])
        libro = self.obtener_libro(libro_a)
        self.assertLessEqual(libro[5], libro[4], "disponibles nunca pasa del total")

        # 2) se devuelve el segundo con castigo: el prestamo se finaliza
        self.modelo_prestamos.devolver_libro(detalles[libro_b], libro_b, 60.0, 3, id_lector, True)
        self.assertEqual(self.consultar_uno("SELECT estado FROM Prestamos")[0], "FINALIZADO")
        self.assertEqual(
            self.consultar_uno("SELECT estado_castigo FROM Lectores WHERE id_lector = ?", (id_lector,))[0],
            hoy_mas(7),
        )
        detalle = self.consultar_uno(
            "SELECT devuelto, multa_pesos, dias_retraso FROM Detalle_Prestamos WHERE id_detalle = ?",
            (detalles[libro_b],),
        )
        self.assertEqual(detalle, (1, 60.0, 3))

    # ------------------------------------------------------------------
    # CB-10  calcular_retraso_y_multa(): ramas del calculo
    # ------------------------------------------------------------------
    def test_CB10_calcular_retraso_y_multa(self):
        """CB-10 calcular_retraso_y_multa(): dias, multa y castigo"""
        limite = datetime(2026, 1, 10, 12, 0, 0)
        casos = [
            (timedelta(hours=-1), (0, 0.0, False)),          # a tiempo
            (timedelta(0), (0, 0.0, False)),                 # justo en el limite
            (timedelta(seconds=10), (1, 20.0, False)),       # fraccion = 1 dia
            (timedelta(days=1), (1, 20.0, False)),           # 1 dia exacto
            (timedelta(days=2), (2, 40.0, False)),           # 2 dias exactos: sin castigo
            (timedelta(days=2, seconds=1), (3, 60.0, True)), # mas de 2 dias: castigo
            (timedelta(days=10), (10, 200.0, True)),
        ]
        for desfase, esperado in casos:
            with self.subTest(desfase=desfase):
                self.assertEqual(calcular_retraso_y_multa(limite, limite + desfase), esperado)

        # sin indicar "ahora" usa la hora actual
        dias, multa, castigo = calcular_retraso_y_multa(datetime.now() - timedelta(days=5))
        self.assertGreaterEqual(dias, 5)
        self.assertTrue(castigo)

    # ------------------------------------------------------------------
    # CB-11  ubicaciones: ultima separacion numerica y borrado de estante
    # ------------------------------------------------------------------
    def test_CB11_eliminar_separacion_y_estante(self):
        """CB-11 ubicaciones: orden numerico y libros sin ubicacion"""
        for separacion in range(6, 11):  # el estante A pasa de 1..5 a 1..10
            self.modelo_ubicaciones.anadir_ubicacion("A", "1", separacion)
            self.modelo_ubicaciones.anadir_ubicacion("A", "2", separacion)

        ids_a = [u[0] for u in self.modelo_ubicaciones.obtener_ubicaciones() if u[1] == "A"]
        self.crear_libro("U-1", id_ubicacion=ids_a[0])
        self.crear_libro("U-2", id_ubicacion=ids_a[1])

        # 1) se borra la separacion 10 (no la '9', que seria el maximo alfabetico)
        self.modelo_ubicaciones.eliminar_ultima_separacion("A")
        separaciones = {u[3] for u in self.modelo_ubicaciones.obtener_ubicaciones() if u[1] == "A"}
        self.assertNotIn("10", separaciones)
        self.assertIn("9", separaciones)

        # 2) se borra el estante: los libros quedan sin ubicacion
        self.assertEqual(self.modelo_ubicaciones.contar_libros_estante("A"), 2)
        self.modelo_ubicaciones.eliminar_estante("A")
        self.assertEqual(self.consultar_uno("SELECT COUNT(*) FROM Ubicaciones WHERE estante = 'A'")[0], 0)
        self.assertEqual(self.consultar_uno("SELECT COUNT(*) FROM Libros WHERE id_ubicacion IS NULL")[0], 2)

    # ------------------------------------------------------------------
    # CB-12  rutas: guardar_portada() y borrar_portadas()
    # ------------------------------------------------------------------
    def test_CB12_guardar_y_borrar_portadas(self):
        """CB-12 rutas: extension normalizada, reemplazo y mismo archivo"""
        origen = os.path.join(self.carpeta, "origen")
        os.makedirs(origen)

        def imagen(nombre):
            ruta = os.path.join(origen, nombre)
            with open(ruta, "wb") as archivo:
                archivo.write(b"imagen de prueba")
            return ruta

        # 1) extension en mayusculas: se guarda en minusculas
        destino = rutas.guardar_portada(imagen("foto.JPG"), "COD")
        self.assertEqual(os.path.basename(destino), "COD.jpg")
        self.assertTrue(os.path.exists(destino))

        # 2) se reemplaza por un .png: desaparece el .jpg anterior
        destino = rutas.guardar_portada(imagen("otra.png"), "COD")
        self.assertEqual(os.path.basename(destino), "COD.png")
        self.assertFalse(os.path.exists(os.path.join(rutas.RUTA_IMAGENES, "COD.jpg")))
        self.assertEqual(rutas.buscar_portada("COD"), destino)

        # 3) extension no valida: se normaliza a .png
        destino = rutas.guardar_portada(imagen("rara.webp"), "COD2")
        self.assertEqual(os.path.basename(destino), "COD2.png")

        # 4) usar como origen la misma portada ya guardada no la borra ni falla
        self.assertEqual(rutas.guardar_portada(destino, "COD2"), destino)
        self.assertTrue(os.path.exists(destino))

        # borrado: True si habia portada, False si ya no hay
        self.assertTrue(rutas.borrar_portadas("COD2"))
        self.assertFalse(rutas.borrar_portadas("COD2"))
        self.assertIsNone(rutas.buscar_portada("COD2"))

    # ------------------------------------------------------------------
    # CB-13  carrito en ControladorPrincipal
    # ------------------------------------------------------------------
    @requiere_pyqt
    def test_CB13_logica_del_carrito(self):
        """CB-13 carrito: maximo 3, sin repetidos, quitar y vaciar"""
        obtener_app()
        from controlador.principal_controlador import ControladorPrincipal
        principal = ControladorPrincipal()

        libro1, libro2, libro3, libro4 = (1, "A"), (2, "B"), (3, "C"), (4, "D")

        # repetido con carrito de 1 solo libro
        self.assertTrue(principal.anadir_al_carrito(libro1))
        self.assertFalse(principal.anadir_al_carrito(libro1))
        self.assertEqual(len(principal.carrito_libros), 1)

        # llenado hasta 3 y rechazo del cuarto
        self.assertTrue(principal.anadir_al_carrito(libro2))
        self.assertTrue(principal.anadir_al_carrito(libro3))
        self.assertFalse(principal.anadir_al_carrito(libro4))
        self.assertEqual(len(principal.carrito_libros), 3)
        self.assertEqual(principal.vista.boton_ver_carrito.text(), "Carrito de préstamos (3)")

        # quitar uno
        principal.quitar_del_carrito(2)
        self.assertEqual([l[0] for l in principal.carrito_libros], [1, 3])
        self.assertEqual(principal.vista.boton_ver_carrito.text(), "Carrito de préstamos (2)")

        # vaciar
        principal.vaciar_carrito()
        self.assertEqual(principal.carrito_libros, [])
        self.assertEqual(principal.vista.boton_ver_carrito.text(), "Carrito de préstamos (0)")

    # ------------------------------------------------------------------
    # CB-14  main.manejador_errores()
    # ------------------------------------------------------------------
    @requiere_pyqt
    def test_CB14_manejador_global_de_errores(self):
        """CB-14 manejador_errores(): arma el detalle y muestra el aviso"""
        obtener_app()
        import main

        with patch.object(main, "QMessageBox") as caja_falsa:
            try:
                raise RuntimeError("fallo de prueba")
            except RuntimeError:
                main.manejador_errores(*sys.exc_info())

        caja = caja_falsa.return_value
        caja.setDetailedText.assert_called_once()
        detalle = caja.setDetailedText.call_args.args[0]
        self.assertIn("Traceback", detalle)
        self.assertIn("RuntimeError: fallo de prueba", detalle)
        caja.exec.assert_called_once()


if __name__ == "__main__":
    unittest.main()
