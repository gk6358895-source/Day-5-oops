class summation:
    def sum(self, *args):
        total = 0
        for i in args:
            total += i
        return total

summation_instance = summation()
print("sum of the numbers is:",summation_instance.sum(1,2,3,4,5))
