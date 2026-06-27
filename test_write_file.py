from functions.write_file_content import write_file_content

def write_lorem():
    print(write_file_content("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))

def write_morelorem():
    print(write_file_content("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))

def write_not_allowed():
    print(write_file_content("calculator", "/tmp/temp.txt", "this should not be allowed"))

if __name__ == "__main__":
    write_lorem()
    write_morelorem()
    write_not_allowed()