import unittest, os
from tp1 import es_la_rata
from parser import get_datasets
from custom_sets_generator import custom_sets_generator


class TestEncontrarSospechoso(unittest.TestCase):
    def test_1_es_inicio(self):
        self.assertEqual(es_la_rata([(2, 1)], [1], False), True)

    def test_1_es_fin(self):
        self.assertEqual(es_la_rata([(2, 1)], [3], False), True)

    def test_1_no_es_antes(self):
        self.assertEqual(es_la_rata([(2, 1)], [0], False), False)

    def test_1_no_es_despues(self):
        self.assertEqual(es_la_rata([(2, 1)], [4], False), False)


def add_test(test_name, timestamps_with_errors, timestamps, expected_result):
    def test(self):
        actual_result = es_la_rata(timestamps_with_errors, timestamps, False)
        self.assertEqual(actual_result, expected_result)

    setattr(TestEncontrarSospechoso, test_name, test)


def add_tests_for_files():
    folder_name = "sets/in"
    for filename in os.listdir(folder_name):
        test_name = f"test_{filename}".replace("-", "_").replace(".txt", "")
        timeframes, timestamps = get_datasets(f"{folder_name}/{filename}")
        expected_result = "no" not in filename

        add_test(test_name, timeframes, timestamps, expected_result)


def add_test_custom(n, is_the_rat, much_overlap):
    timeframes, timestamps = custom_sets_generator(n, is_the_rat, much_overlap)

    test_name = f"test_{n}_"
    if is_the_rat:
        test_name += f"es_"
    else:
        test_name += f"no_es_"
    if much_overlap:
        test_name += f"con_mucho_solapamiento"
    else:
        test_name += f"con_bajo_solapamiento"

    add_test(test_name, timeframes, timestamps, is_the_rat)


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
