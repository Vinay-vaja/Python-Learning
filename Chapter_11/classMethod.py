# The concept of classMathod in python
class emplyee:
    a=1

    @classmethod
    def show(cls):
        print(f"The attribute of a is {cls.a}")


e=emplyee()
e.a=44 # not affect and print 1
e.show()
