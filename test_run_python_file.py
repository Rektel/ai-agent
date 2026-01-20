from functions.run_python_file import run_python_file

def main():
    print("Running 'calculator/main.py':")
    print(run_python_file("calculator", "main.py"))
    
    print("\nRunning 'calculator/main.py' with expression '3 + 5':")
    print(run_python_file("calculator", "main.py", ["3 + 5"]))

    print("\nRunning 'calculator/tests.py':")
    print(run_python_file("calculator", "tests.py"))

    print("\nRunning '../main.py':")
    print(run_python_file("calculator", "../main.py"))

    print("\nRunning nonexistent file 'nonexistent.py':")
    print(run_python_file("calculator", "nonexistent.py"))

    print("\nRunning file with error 'lorem.txt':")
    print(run_python_file("calculator", "lorem.txt"))

if __name__ == "__main__":
    main()