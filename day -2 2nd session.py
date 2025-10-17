#for loop and accumulator;

lst=[3,5,2,1,5]
sum=1
for i in lst:
    sum *= i
print(sum)
    
#range


for i in range(19,0,-1):#(strat,stop,step)
    print(i)


#while loop


i=21  #intilization
while i>0:#condition
    print(i)
    i-=2#updation
    
lst=[3,5,4,2,7]
for i in lst:
    if i%2==0:
        continue 
    else:
        print(i)
    
