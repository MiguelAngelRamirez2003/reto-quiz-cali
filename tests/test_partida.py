"""Pruebas automaticas de la logica (sin abrir ventanas).

Ejecutar desde la carpeta del proyecto:
    python -m unittest discover -v
"""
import unittest

from src.almacenamiento import cargar_preguntas
from src.modelos import AliasInvalido, Partida, Pregunta, validar_alias

CORRECTA = 1  # en las preguntas de prueba la opcion correcta es la posicion 1


def preguntas_de_prueba(cantidad=10):
    return [Pregunta(i, f"Pregunta {i}", ("a", "b", "c", "d"), CORRECTA)
            for i in range(cantidad)]


def nueva_partida():
    return Partida("Luna", preguntas_de_prueba())


def jugar_todo(partida, correctas):
    """Responde bien las primeras `correctas` preguntas y mal el resto."""
    for i in range(partida.total):
        partida.responder(CORRECTA if i < correctas else 0)
        partida.siguiente()


class PruebasObligatorias(unittest.TestCase):
    def test_u1_respuesta_correcta_suma_10(self):
        partida = nueva_partida()
        partida.responder(CORRECTA)
        self.assertEqual(partida.aciertos, 1)
        self.assertEqual(partida.puntaje, 10)

    def test_u2_respuesta_incorrecta_no_suma(self):
        partida = nueva_partida()
        partida.responder(0)
        self.assertEqual(partida.aciertos, 0)
        self.assertEqual(partida.puntaje, 0)

    def test_u3_misma_respuesta_dos_veces_cuenta_una(self):
        partida = nueva_partida()
        partida.responder(CORRECTA)
        partida.responder(CORRECTA)
        self.assertEqual(partida.aciertos, 1)
        self.assertEqual(partida.puntaje, 10)


class PruebasAdicionales(unittest.TestCase):
    def test_siete_aciertos_tres_errores(self):
        partida = nueva_partida()
        jugar_todo(partida, 7)
        self.assertTrue(partida.terminada)
        self.assertEqual((partida.aciertos, partida.errores, partida.puntaje), (7, 3, 70))

    def test_todo_incorrecto_da_cero(self):
        partida = nueva_partida()
        jugar_todo(partida, 0)
        self.assertEqual((partida.aciertos, partida.errores, partida.puntaje), (0, 10, 0))

    def test_todo_correcto_da_cien(self):
        partida = nueva_partida()
        jugar_todo(partida, 10)
        self.assertEqual(partida.puntaje, 100)

    def test_no_avanza_sin_responder(self):
        with self.assertRaises(RuntimeError):
            nueva_partida().siguiente()

    def test_cambiar_respuesta_tras_confirmar_no_afecta(self):
        partida = nueva_partida()
        partida.responder(0)        # error
        partida.responder(CORRECTA)  # intento de cambio: se ignora
        self.assertEqual(partida.puntaje, 0)

    def test_opcion_fuera_de_rango_se_rechaza(self):
        partida = nueva_partida()
        with self.assertRaises(ValueError):
            partida.responder(7)
        self.assertEqual(partida.errores, 0)

    def test_partidas_nuevas_son_independientes(self):
        preguntas = preguntas_de_prueba()
        a = Partida("Ana", preguntas)
        a.responder(CORRECTA)
        self.assertEqual(Partida("Ana", preguntas).puntaje, 0)

    def test_resumen_coincide_con_la_partida(self):
        partida = nueva_partida()
        jugar_todo(partida, 7)
        self.assertEqual(partida.resumen(),
                         {"alias": "Luna", "aciertos": 7, "errores": 3, "puntaje": 70})


class PruebasAlias(unittest.TestCase):
    def test_alias_valido_y_recortado(self):
        self.assertEqual(validar_alias("  Luna  "), "Luna")

    def test_alias_invalido(self):
        for malo in ("", "   ", "a", "x" * 21):
            with self.subTest(alias=malo):
                with self.assertRaises(AliasInvalido):
                    validar_alias(malo)

    def test_partida_rechaza_alias_invalido(self):
        with self.assertRaises(AliasInvalido):
            Partida("   ", preguntas_de_prueba())


class PruebasBanco(unittest.TestCase):
    def test_banco_real_se_carga_y_es_valido(self):
        preguntas = cargar_preguntas()
        self.assertGreaterEqual(len(preguntas), 10)
        for p in preguntas:
            self.assertEqual(len(p.opciones), 4)

    def test_partida_selecciona_10_preguntas_sin_repetir(self):
        preguntas = cargar_preguntas()
        partida = Partida("Miguel", preguntas)

        ids_seleccionados = [p.id for p in partida.preguntas]
        ids_banco = {p.id for p in preguntas}

        self.assertEqual(len(partida.preguntas), 10)
        self.assertEqual(len(set(ids_seleccionados)), 10)
        self.assertTrue(set(ids_seleccionados).issubset(ids_banco))


if __name__ == "__main__":
    unittest.main()
