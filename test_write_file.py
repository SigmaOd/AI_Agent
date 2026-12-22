from functions.write_file import write_file

file_tests = [
    ["calculator", "lorem.txt", "wait, this isn't lorem ipsum"],
    ["calculator","pkg/morelorem.txt", "lorem ipsum dolor sit amet"],
    ["calculator", "/tmp/temp.txt", "this should not be allowed"]
]
for test in file_tests:
    # print(f"dir: {test[0]}, file: {test[1]}")
    result = write_file(test[0], test[1], test[2])
    print(result)
    # print(f"lorem.txt length: {len(result)}")
    # print(f"lorem.txt truncated: {'truncated' in result}")
