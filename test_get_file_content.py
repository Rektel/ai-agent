from functions.get_file_content import get_file_content
def main():
    print("Result for existing file 'calculator/main.py':")
    print(get_file_content("calculator", "main.py"))
    print()

    print("Result for existing file 'pkg/calculator.py':")
    print(get_file_content("calculator", "pkg/calculator.py"))
    print()

    print("Result for file '/bin/cat':")
    print(get_file_content("calculator", "/bin/cat"))
    print()

    print("Result for file 'pkg/does_not_exist.py':")
    print(get_file_content("calculator", "pkg/does_not_exist.py"))


if __name__ == "__main__":
    main()