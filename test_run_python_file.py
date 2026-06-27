
from functions.run_python_file import run_python_file


def test_main_file():
    print(run_python_file("calculator", "main.py"))


def test_main_file_with_args():
    print(run_python_file("calculator", "main.py", ["3 + 5"]))

def test_tests_file():
    print(run_python_file("calculator", "tests.py"))

def test_parent_main_file():
    print(run_python_file("calculator", "../main.py"))

def test_parent_main_file_with_success():
    print(run_python_file(".", "main.py"))


if __name__ == "__main__":
    test_main_file()
    test_main_file_with_args()
    test_tests_file()
    test_parent_main_file()
    test_parent_main_file_with_success()