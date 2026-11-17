numbers = [4, 2, 4, 3, 2, 7, 3]
def first_unique_number(numbers):
    
    our_numbers={}

    for i in numbers:
        if i not in our_numbers:
            
            our_numbers[i]=1
        else:
            our_numbers[i] +=1
    for number in our_numbers:
        if our_numbers[number]==1:
            return number


    
    return None


assert first_unique_number([4, 2, 4, 3, 2, 7, 3]) == 7

assert first_unique_number([5, 3, 5, 8, 3, 9]) == 8

assert first_unique_number([1, 1, 2, 2]) is None

assert first_unique_number([]) is None

assert first_unique_number([0, -1, 0, 3]) == -1

print("All tests passed!")