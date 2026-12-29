from functools import reduce


maximum = lambda x, y: x if x > y else y


def main():
    n = int(input("How many elements? "))

    my_list = []

    for i in range(n):
        value = int(input("Enter element: "))
        my_list.append(value)

        
    rdata=reduce(maximum,my_list)
    print("maximum of reduced data",rdata)

  


    

if __name__ == "__main__":
    main()

'''
How many elements? 3
Enter element: 1
Enter element: 2
Enter element: 3
maximum of reduced data 3'''