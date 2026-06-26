
from functions.get_files_info import get_files_info


def test_current_directory():
    print("Result for current directory:\n",get_files_info("calculator", "."))


def test_absolute_outside_directory():
    print("Result for '/bin' directory:\n",get_files_info("calculator", "/bin"))

def test_sub_directory():
    print("Result for 'pkg' directory:\n",get_files_info("calculator", "pkg"))

def test_parent_directory():
    print("Result for '../' directory:\n",get_files_info("calculator", "../"))


if __name__ == "__main__":
    test_current_directory()
    test_sub_directory()
    test_absolute_outside_directory()
    test_parent_directory()