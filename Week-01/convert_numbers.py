values = ["10", "hello", "25", "-5", "3.5", "0"]
def convert_numbers(values):
    my_list=[]
    for number in values:
        try:
            my_list.append(int(number))
        except ValueError:
            continue
    return my_list

    

assert convert_numbers(["10", "hello", "25", "-5", "3.5", "0"]) == [10, 25, -5, 0]

assert convert_numbers(["abc", "xyz"]) == []

assert convert_numbers([]) == []

assert convert_numbers(["100", "200", "300"]) == [100, 200, 300]

print("All tests passed!")