import unittest, os
from tp1 import encontrar_sospechoso, get_timestamps
from gen_custom_sets import gen_custom_sets


class TestEncontrarSospechoso(unittest.TestCase):
    def test_1_es_inicio(self):
        self.assertEqual(encontrar_sospechoso([(2, 1)], [1]), True)

    def test_1_es_fin(self):
        self.assertEqual(encontrar_sospechoso([(2, 1)], [3]), True)

    def test_1_no_es_antes(self):
        self.assertEqual(encontrar_sospechoso([(2, 1)], [0]), False)

    def test_1_no_es_despues(self):
        self.assertEqual(encontrar_sospechoso([(2, 1)], [4]), False)


def add_test(test_name, timestamps_with_errors, timestamps, expected_result):
    def test(self):
        actual_result = encontrar_sospechoso(timestamps_with_errors, timestamps)
        self.assertEqual(actual_result, expected_result)

    setattr(TestEncontrarSospechoso, test_name, test)


def add_tests_for_files():
    folder_name = "sets/in"
    for filename in os.listdir(folder_name):
        test_name = f"test_{filename}".replace("-", "_").replace(".txt", "")
        timestamps_with_errors, timestamps = get_timestamps(f"{folder_name}/{filename}")
        expected_result = "no" not in filename

        add_test(test_name, timestamps_with_errors, timestamps, expected_result)


def add_test_custom(n, is_the_rat, much_overlap):
    timestamps_with_errors, timestamps = gen_custom_sets(n, is_the_rat, much_overlap)

    test_name = f"test_{n}_"
    if is_the_rat:
        test_name += f"es_"
    else:
        test_name += f"no_es_"
    if much_overlap:
        test_name += f"con_mucho_solapamiento"
    else:
        test_name += f"con_bajo_solapamiento"

    add_test(test_name, timestamps_with_errors, timestamps, is_the_rat)


def add_tests_for_custom_sets():
    for n in [250, 1000, 6000, 8000]:
        add_test_custom(n, True, False)
        add_test_custom(n, False, False)
        add_test_custom(n, True, True)
        add_test_custom(n, False, True)


if __name__ == "__main__":
    add_tests_for_files()
    add_tests_for_custom_sets()
    unittest.main()
