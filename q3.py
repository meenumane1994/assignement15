odd = lambda x: (x%2!=0)


def main():
    n = int(input("How many elements? "))

    my_list = []

    for i in range(n):
        value = int(input("Enter element: "))
        my_list.append(value)

    fdata=list(filter(odd,my_list))   #filter in built fun

    print("filtered data",fdata)


    

if __name__ == "__main__":
    main()

'''
How many elements? 4
Enter element: 1
Enter element: 2
Enter element: 3
Enter element: 4
filtered data [1, 3]'''