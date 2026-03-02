""" INSTRUCTION !!!
Welcome to class-functions library!, there is some of important functions.

-mo(sum, c)
-binarySearch(array, key)
-bubbleSort(array, "< or >", array2, array3, array4, array5)
-test()
-hour

"""



from termcolor import colored
import datetime

#mo - Mesos Oros
def mo(sum = None, c = None):

    if sum == None or c == None:
        return print(colored('Error, must have 2 parameters, mo("total", "divisor")', 'red'))

    if type(sum) != int:
        return print(colored(f"Error, {sum} is not integer", "red"))

    if type(c) != int:
        return print(colored(f"Error, {c} is not integer", "red"))

    if c == 0:
        return print(colored(f"Undefined", "red"))

    if sum == 0:
        return 0

    return sum/c


#binarySearch
def binarySearch(array : str, key : str):

    if array == None or key == None:
        return print(colored('Error, must have 2 parameters, binarySearch("list or string with numbers", "key")', 'red'))

    for i in str(array):
        try: 
            int(i)
        except:
            return print(colored(f"Error, list must not have string", "red"))
    for i in str(key):
        try:
            int(i)
        except:
            return print(colored(f"Error, key must not have string", "red"))

    found, first, last = False, 0, len(array)-1
    while first <= last and not found:
        mid = (first+last)/2
        if array[int(mid)] == str(key):
            found = True
        elif array[int(mid)] < str(key):
            first = mid + 1
        else:
            last = mid - 1

    if found:
        return found, int(mid)
    else:
        return False, None


#bubbleSort
def bubbleSort(array = None, symbol : str = None, array2 = None, array3 = None, array4 = None, array5 = None):

    if array == None or symbol == None:
        return print(colored('Error, must call 2 parameters, binarySearch("list or dict", "< or >")', 'red'))

    if not((type(array) == list) or (type(array) == str) or (type(array) == dict)):
        return print(colored(f"Error, first parameter must have list or dict", "red"))

    if not(array2 == None):
        if not((type(array2) == list) or (type(array2) == str) or (type(array2) == dict)):
            return print(colored(f"Error, second array is not list or dict", "red"))
    if not(array3 == None):
        if not((type(array3) == list) or (type(array3) == str) or (type(array3) == dict)):
            return print(colored(f"Error, third array is not list or dict", "red"))
    if not(array4 == None):
        if not((type(array4) == list) or (type(array4) == str) or (type(array4) == dict)):
            return print(colored(f"Error, fourth array is not list or dict", "red"))
    if not(array5 == None):
        if not((type(array5) == list) or (type(array5) == str) or (type(array5) == dict)):
            return print(colored(f"Error, fifth array is not list or dict", "red"))

    if symbol != "<" and symbol != ">":
        return print(colored(f"Error, symbol must have '<' or '>'", "red"))

    for i in range(len(array)-1):
        for j in range(len(array)-1, i, -1):
            x = f"{array[j]} {symbol} {array[j-1]}"
            if eval(x):
                array[j], array[j-1] = array[j-1], array[j]
                try:
                    if array2 is not None:
                        array2[j], array2[j-1] = array2[j-1], array2[j]
                    if array3 is not None:
                        array3[j], array3[j-1] = array3[j-1], array3[j]
                    if array4 is not None:
                        array4[j], array4[j-1] = array4[j-1], array4[j]
                    if array5 is not None:
                        array5[j], array5[j-1] = array5[j-1], array5[j]
                except:
                    pass


#test()
def test(x = None):
    if x == None:
        print("X")
    else:
        print(x)


#hour
def hour():
    return datetime.datetime.now().strftime("%H:%M:%S")