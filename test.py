class A:

    def func(self):
        print("this is class A function")


class B(A):
    
    def func(self):
        return print("this is class B function")
    

class C(A, B):
    pass


c = C()
c.func()

