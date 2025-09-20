class MyList:
    def __init__(self,lst):
        self.lst = lst 

    def my_func(self):
        b=self.lst[0][2]+sum(self.lst[1][1:])
        return b

my_list = MyList([[1,2,5],[6,8,10]])
print(my_list.my_func())