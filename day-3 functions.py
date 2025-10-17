#functions.py;


'''def add(num1,num2,num3,num4):
    total=num1+num2+num3+num4
    return total

x=add(1,2,3,4)
print(x)
y=add(2,3,4,5)
print(y*2)
z=add(3,4,5,6)
print(z*3)'''




'''def calc_list(lst):

    
    sum1=0
    for i in lst:
        sum1+=i

        
    print(sum1)
calc_list([1,2,3,4])'''


lst=[1,2,3,4]
target=7
def search_lst(lst,target):
    for i in lst:
        if i == target:
            print("value is present")
            break
    else:
        print("value is not found")
       
search_lst([1,2,3,4],7)            





 
