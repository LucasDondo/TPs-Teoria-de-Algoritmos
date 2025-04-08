import unittest, os
from tp1 import encontrar_sospechoso, get_timestamps


class TestEncontrarSospechoso(unittest.TestCase):
    def test_1_es_inicio(self):
        self.assertEqual(encontrar_sospechoso([(2, 1)], [1]), True)

    def test_1_es_fin(self):
        self.assertEqual(encontrar_sospechoso([(2, 1)], [3]), True)

    def test_1_no_es_antes(self):
        self.assertEqual(encontrar_sospechoso([(2, 1)], [0]), False)

    def test_1_no_es_despues(self):
        self.assertEqual(encontrar_sospechoso([(2, 1)], [4]), False)


def gen_test(timestamps_with_errors, timestamps, expected_result):
    def test(self):
        actual_result = encontrar_sospechoso(timestamps_with_errors, timestamps)
        self.assertEqual(actual_result, expected_result)

    return test


def add_tests_for_files():
    folder_name = "sets/in"
    for filename in os.listdir(folder_name):
        test_name = f"test_{filename}".replace("-", "_").replace(".txt", "")
        timestamps_with_errors, timestamps = get_timestamps(f"{folder_name}/{filename}")
        expected_result = "no" not in filename

        test = gen_test(timestamps_with_errors, timestamps, expected_result)
        setattr(TestEncontrarSospechoso, test_name, test)


if __name__ == "__main__":
    add_tests_for_files()
    unittest.main()
