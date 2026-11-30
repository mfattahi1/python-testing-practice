def read_valid_numbers(filename):
    my_list=[]
    try:
        with open(filename, "r") as file:
            for line in file:
                    line = line.strip()
                    try:
                         if line=="":
                                        continue
                         else:
                            my_list.append(float(line))
                    except ValueError:
                        continue
    except FileNotFoundError:
        return my_list
    return my_list

with open("numbers.txt", "w") as file:
    file.write("10\n25.5\nhello\n-3\n\n40\ninvalid\n")

assert read_valid_numbers("numbers.txt") == [
    10.0, 25.5, -3.0, 40.0
]

assert read_valid_numbers("missing_file.txt") == []

print("All tests passed!")