def main():
    number = even_number()
    liftoff(number)

def even_number():
    while True:
        n = int(input("enter the starting of the count down: "))
        if n%2 == 0:
            return n

def liftoff(n):
    while n>0:
        print(F"{n}!")
        n -= 1
    print("LIFTOFF")

main()