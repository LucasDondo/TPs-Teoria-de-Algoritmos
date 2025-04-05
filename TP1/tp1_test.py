import unittest, os
from parseo import leer_archivo
from get_timestamps import get_timestamps

from tp1 import encontrar_sospechoso


def testear_archivos(archivos):
    for archivo in archivos:
        timestraps, sospechosos = leer_archivo(archivo)
        salida = encontrar_sospechoso(timestraps, sospechosos)[1]
        with open(archivo.replace("in", "out"), "r") as file:
            salida_esperada = file.read()
        if salida == salida_esperada:
            print(f"\033[1mTest {archivo} exitoso\033[0m")
        else:
            print(f"\033[1mTest {archivo} fallido\033[0m")
            salida_esperada_lines = salida_esperada.splitlines()
            salida_lines = salida.splitlines()
            max_lines = max(len(salida_esperada_lines), len(salida_lines))
            print(f"{'Salida esperada':<30} {'Salida obtenida':<30}")
            print("-" * 60)
            for i in range(max_lines):
                linea_esperada = (
                    salida_esperada_lines[i] if i < len(salida_esperada_lines) else ""
                )
                linea_obtenida = salida_lines[i] if i < len(salida_lines) else ""
                if linea_esperada != linea_obtenida:
                    print(
                        f"\033[91m{linea_esperada:<30}\033[0m \033[92m{linea_obtenida:<30}\033[0m"
                    )  # Red for expected, green for obtained
                else:
                    print(f"{linea_esperada:<30} {linea_obtenida:<30}")


class TestEncontrarSospechoso(unittest.TestCase):
    pass


# Genero un test para cada archivo.
def gen_test(filename, expected_result):
    def test(self):
        timestamps_with_errors, timestamps = get_timestamps(filename)
        actual_result = encontrar_sospechoso(timestamps_with_errors, timestamps)[0]
        self.assertEqual(actual_result, expected_result)

    return test


def add_tests():
    folder_name = "sets/in"
    for filename in os.listdir(folder_name):
        expected_result = "no" not in filename
        test_name = f"test_{filename}".replace("-", "_").replace(".txt", "")
        test = gen_test(f"{folder_name}/{filename}", expected_result)
        setattr(TestEncontrarSospechoso, test_name, test)


if __name__ == "__main__":
    add_tests()
    unittest.main()
