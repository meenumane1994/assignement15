from functools import reduce


greater= lambda x: len(x)>5


def main():
    n = int(input("How many elements? "))

    my_list = []

    for i in range(n):
        value = (input("Enter String: "))
        my_list.append(value)

        
    rdata=list(filter(greater,my_list))
    print("greater string",rdata)

  


    

if __name__ == "__main__":
    main()

'''
How many elements? 3
Enter String: meenal
Enter String: tushar
Enter String: mane
greater string ['meenal', 'tushar']'''