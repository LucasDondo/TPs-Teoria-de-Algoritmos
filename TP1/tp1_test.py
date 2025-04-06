import unittest, os
from get_timestamps import get_timestamps
from tp1 import encontrar_sospechoso


class TestEncontrarSospechoso(unittest.TestCase):
    pass


# Genero un test para cada archivo.
def gen_test(filename, expected_result):
    def test(self):
        timestamps_with_errors, timestamps = get_timestamps(filename)
        actual_result = encontrar_sospechoso(timestamps_with_errors, timestamps)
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
