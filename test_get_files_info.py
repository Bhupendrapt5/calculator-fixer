
from functions.get_files_info import get_files_info


def test_current_directory():
    print(get_files_info("calculator", "."))

def test_parent_directory():
    print(get_files_info("calculator", "../"))

def test_absolute_outside_directory():
    print(get_files_info("calculator", "/bin"))

def test_file_instead_of_directory():
    print(get_files_info("calculator", "main.py"))


if __name__ == "__main__":
    test_current_directory()
    test_parent_directory()
    test_absolute_outside_directory()
    test_file_instead_of_directory()