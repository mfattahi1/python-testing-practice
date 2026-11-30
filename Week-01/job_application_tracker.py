import json

def add_application(applications, company, role):
    
    applications.append({"company": company, "role": role, "status":"Applied"})

    
def update_status(applications, company, new_status):
    for application in range(len(applications)):
        if applications[application]["company"]== company:
            applications[application]["status"] = new_status
            return True
    return False

def filter_applications(applications, status):
    filtered_list=[]
    for application in applications:
        if application["status"] == status:
            filtered_list.append(application)
    return filtered_list

def save_applications(applications, filename):
    with open(filename, "w") as file:
            json.dump(applications, file, indent=4)

def load_applications(filename):
    with open(filename, "r") as file:
        loaded_list= json.load(file)
        return loaded_list 
def main():
    try:
        applications = load_applications("applications.json")
    except FileNotFoundError:
        applications = []

    while True:
        print("JOB APPLICATION TRACKER\n 1. Add application\n 2. Update status\n 3. View applications\n 4. Save and exit\n choose an option:")
        input_data= input("Choose an option: ")
        if input_data =="4":
            print("Leaving the menu!")
            save_applications(applications, "applications.json")
            break
        elif input_data=="1":
            company_name = input("Enter the company's name: ")
            job_title = input("Enter the job's name: ")
            add_application(applications, company_name, job_title)
            print("Application added!")
        elif input_data=="2":
            company_name = input("Enter the company's name: ")
            new_status= input("Enter the new status: ")
            if update_status(applications, company_name, new_status):
                print("Status updated!")
            else:
                print("Company not found!")
        elif input_data == "3":
            for application in applications:
                print(f"Company: {application['company']} | Role: {application['role']} | Status: {application['status']}")
        else:
            print("Invalid option. Please choose 1,2,3, or 4.")
if __name__ == "__main__":
    main()