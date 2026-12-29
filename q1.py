squares = lambda x: x **2 


def main():
    n = int(input("How many elements? "))

    my_list = []

    for i in range(n):
        value = int(input("Enter element: "))
        my_list.append(value)

    


    mdata=list(map(squares,my_list))
    print("mapped data",mdata)


if __name__ == "__main__":
    main()

'''
How many elements? 3
Enter element: 2
Enter element: 3
Enter element: 4
mapped data [4, 9, 16]'''