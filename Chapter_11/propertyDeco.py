class Employee:
    def __init__(self, name, salary):
        self._name = name
        self._salary = salary  # private attribute (conventionally) //constructor


    # Getter for name
    @property
    def name(self):
        return self._name

    # Getter for salary
    @property
    def salary(self):
        return self._salary

    # Setter for salary (with validation) 
    @salary.setter
    def salary(self, value):
        if value < 0:
            raise ValueError("Salary cannot be negative")
        self._salary = value

    # Computed property: annual salary
    @property
    def annual_salary(self):
        return self._salary * 12

    # Deleter for salary
    @salary.deleter
    def salary(self):
        print("Deleting salary...")
        del self._salary


# ✅ Usage
emp = Employee("Vinay", 50000)
                          # in short for accessing using property it is used
print(emp.name)           # Access name using property
print(emp.salary)         # Access salary using property
print(emp.annual_salary)  # Computed attribute using property

emp.salary = 55000        # Update salary using setter
print(emp.salary)

del emp.salary            # Delete salary using deleter


# for learn and read
    