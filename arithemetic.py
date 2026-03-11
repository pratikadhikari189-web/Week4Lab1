def add(a,b):
    return a + b
def mul(x,y):
    return x * y
def sum_and_mul(a,b,c):
    sum_result=add(a,b)
    product_result=mul(sum_result,c)
    return product_result
result=sum_and_mul(4,5,6)
print(result)


