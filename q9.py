from functools import reduce


product= lambda x, y: (x*y)


def main():
    n = int(input("How many elements? "))

    my_list = []

    for i in range(n):
        value = int(input("Enter element: "))
        my_list.append(value)

        
    rdata=reduce(product,my_list)
    print("product of reduced data",rdata)

  


    

if __name__ == "__main__":
    main()

'''
How many elements? 4
Enter element: 4
Enter element: 4
Enter element: 3
Enter element: 2
product of reduced data 96'''