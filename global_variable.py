count=0
def increement():
    global count
    count += 1
    print(f"Count inside function:{count}")
increement()
increement()
print(f"Count outside the function:{count}")


