#1)
'''lst=[1,2,3,4,5]
target=4
for i in lst:
    if i==target:
        print("target is present in the list")'''
        
#2)
'''x=int(input("enter a number"))
factorial=1
for i in range(1,x+1):
    factorial=factorial*i
print("the factorial of ", x ,"is:",factorial)'''    
        

#3)
'''a=input("enter the palindrome")
if a[::-1]==a:
    print("the given word is palindrome")
else:
    print("the given word is not a palindrome")'''



#4)
'''x="banana"
count=0
for i in x:
    if i=="a":
        count+=1
print(count)'''

#5)
lst=[1,2,3,4,5,6,7,8,9,10]

even=list(filter(lambda x: x%2==0, lst))

square=list(map(lambda x:x**2, even))

sum_square=sum(square)
print(sum_square)




    











































