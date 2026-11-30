def salary_report(filename):
    parts=[]
    employees = []
    final_dict={}
    try:
        with open(filename, "r") as file:
            for line in file:
                try:
                    parts=line.strip().split(",")
                    if len(parts)==2:
                        name = parts[0]
                        salary=float(parts[1])
                        employee = {"name": name, "salary": salary}
                        employees.append(employee)
                except ValueError:
                    continue
    except FileNotFoundError:
                    return {
                    "total": 0,
                    "average": 0,
                    "highest_paid": None
            }
    total = 0
    highest_salary = None
    highest_paid = None
    for employee in employees:
       total+= employee["salary"]
       if highest_salary is None or employee["salary"] > highest_salary:
          highest_salary = employee["salary"]
          highest_paid=employee["name"]
    if not employees:
        return {
            "total": 0,
            "average": 0,
            "highest_paid": None
    }
    
    average = total/len(employees)
    print(total)
    print(average)
       
    final_dict = {"total":total, "average": average, "highest_paid": highest_paid}
    return final_dict

with open("salaries.txt", "w") as file:
    file.write(
        "Alice,2500\n"
        "Bob,3200\n"
        "Charlie,invalid\n"
        "David,4100\n"
        "Emma,2800\n"
    )

assert salary_report("salaries.txt") == {
    "total": 12600.0,
    "average": 3150.0,
    "highest_paid": "David"
}

assert salary_report("missing.txt") == {
    "total": 0,
    "average": 0,
    "highest_paid": None
}

print("All tests passed!")