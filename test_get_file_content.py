from functions.get_file_content import get_file_content


def test_lorem_text_file():
    result = get_file_content("calculator", "lorem.txt")
    print(f"lorem.txt length: {len(result)}")
    print(f"lorem.txt truncated: {'truncated' in result}")

def test_current_directory_file():
    print(get_file_content("calculator", "main.py"), "main.py")

def test_absolute_outside_directory_file():
    print(get_file_content("calculator", "/bin/cat"), "/bin/cat")

def test_sub_directory_file():
    print(get_file_content("calculator", "pkg/calculator.py"), "pkg/calculator.py")

def test_non_existent_file():
    print(get_file_content("calculator", "pkg/does_not_exist.py"), "pkg/does_not_exist.py")
    

if __name__ == "__main__":
    test_lorem_text_file()
    test_current_directory_file()
    test_sub_directory_file()
    test_absolute_outside_directory_file()
    test_non_existent_file()