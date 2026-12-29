odd = lambda x: (x%3==0 or x%5==0)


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
Enter element: 5
Enter element: 9
Enter element: 10
Enter element: 4
filtered data [5, 9, 10]'''