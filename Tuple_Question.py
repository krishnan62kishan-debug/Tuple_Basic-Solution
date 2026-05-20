#Write a program to create a tuple and print all the element

t = (11,22,33,44,55,66,77)
print(t)


#Write  a program to find the length of the tuple

t = (11,22,33,44,55,66,77)
l = len(t)
print("the length of the tuple=", l)


#Write a program to find the maximum and minimum element in a tuple

t = (11,22,33,44,55,66,77)
mx = max(t)
mn = min(t)
print("the Highest element of the tuple=",mx)
print("the Lowest element of the tuple=", mn)

#Write a prgram to convert tuple into list

t = (11,22,33,44,55,66,77)
l = list(t)

print("Tuple:", t)
print("list ", l)

#Write a prgram to check if an element exists in a tuple

t = (11,22,33,44,55,66,77)
n = int(input("Enter element;"))
for x in t:
    if x == n:
        print(" Number exist")
        break
else:
    print(" Number not exist")


#Write a program to count occurance of an element in a tuple

t = (11,22,33,44,55,66,66,77)
n = int(input("Enter element:"))
c = t.count(n)
print("Element occured ",c)


