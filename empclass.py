class Employee:
    def __init__(self, emp_id, name, age, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.age = age
        self.department = department
        self.salary = salary

    def display(self):
        print(f"{self.emp_id:<10}{self.name:<15}{self.age:<5}{self.department:<15}{self.salary:<10}")


class EmployeeManagementSystem:
    def __init__(self):
        self.employees = {
            101: Employee(101, "Satya", 27, "HR", 50000),
            102: Employee(102, "Rina", 30, "Finance", 60000)
        }

    def add_employee(self):
        try:
            emp_id = int(input("Enter employee ID: "))
            if emp_id in self.employees:
                print("❌ Employee already exists")
                return
            name = input("Enter employee name: ")
            age = int(input("Enter employee age: "))
            department = input("Enter employee department: ")
            salary = int(input("Enter employee salary: "))
            self.employees[emp_id] = Employee(emp_id, name, age, department, salary)
            print("✅ Employee added successfully!")
        except ValueError:
            print("❌ Invalid input.")

    def view_employees(self):
        if not self.employees:
            print("No employees available.")
            return
        print("\n--- Employee List ---")
        print(f"{'ID':<10}{'Name':<15}{'Age':<5}{'Department':<15}{'Salary':<10}")
        print("-" * 55)
        for emp in self.employees.values():
            emp.display()

    def search_employee(self):
        try:
            emp_id = int(input("Enter Employee ID to search: "))
            emp = self.employees.get(emp_id)
            if emp:
                print("\n--- Employee Found ---")
                print(f"{'ID':<10}{'Name':<15}{'Age':<5}{'Department':<15}{'Salary':<10}")
                print("-" * 55)
                emp.display()
            else:
                print("❌ Employee not found.")
        except ValueError:
            print("❌ Invalid ID input.")

    def run(self):
        while True:
            print("\n====== Employee Management System ======")
            print("1. Add Employee")
            print("2. View All Employees")
            print("3. Search for Employee")
            print("4. Exit")
            choice = input("Enter choice (1-4): ")

            if choice == '1':
                self.add_employee()
            elif choice == '2':
                self.view_employees()
            elif choice == '3':
                self.search_employee()
            elif choice == '4':
                print("👋 Thank you for using EMS.")
                break
            else:
                print("❌ Invalid choice. Try again.")


# Create and run the system
ems = EmployeeManagementSystem()
ems.run()
