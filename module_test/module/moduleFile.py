# print("I like to be a module.")

# print(__name__)

__counter = 0
# if __name__ == "__main__":
#     print("I am the main file now!")
# else :
#     print("I am a module now.")

# def printnumber():
#     for count in range(1,11):
#         print(count)

# if __name__ == "__main__":
#     printnumber()

def suml(list):
    global __counter
    sum = 0
    for elem in list:
        sum += elem
    return sum

def prodl(list):
    global __counter
    sum = 1
    for elem in list:
        sum *= elem
    return sum

if __name__ == "__main__":
    my_list = [i+1 for i in range(5)]
    #my_list.append(2)
    print("This is the list, I am testing with:", my_list)
    print("Sum of all elements is:",suml(my_list))

    if suml(my_list) == 15:
        print("Sum test case passed ")
    else :
        print("The sum test case have been failed x")
    print("Product of all elemnets is:",prodl(my_list))

    if prodl(my_list) == 120:
        print("Product test case passed",prodl(my_list))
    else :
        print("The product test case heve been failed x")