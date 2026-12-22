from functions.get_file_content import get_file_content

file_tests = [
    ["calculator", "lorem.txt"],
    ["calculator","main.py"],
    ["calculator", "pkg/calculator.py"],
    ["calculator", "/bin/cat"],
    ["calculator", "pkg/does_not_exist.py"]
]
for test in file_tests:
    # print(f"dir: {test[0]}, file: {test[1]}")
    result = get_file_content(test[0], test[1])
    print(result)
    print(f"lorem.txt length: {len(result)}")
    print(f"lorem.txt truncated: {'truncated' in result}")
