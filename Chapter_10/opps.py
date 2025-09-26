# Solving a problem by creating a object is one of the most useful and popular approch in 
# programming is called as object oreinted programming

# class is a blueprint to create an object
class Employee():
    name="vinay"
    language="cpp"
    salary=2300000
    worktype="offline" # class attribute


vinay=Employee()
print(vinay.name,vinay.language) 
# memory is allocated after object installtion
first=Employee()
first.name="Raju" #object attribute
print(first.name,first.salary,first.language)

# Here is name is the object  attribute and salary and language are class attribute

# Object na instant attribut ni priority vadhu hoi