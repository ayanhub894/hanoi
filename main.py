def Hanoi(a,b,c,n): 
    if n == 1: 
        print("Move disk 1 from rod",a,"to rod",c) 
        return
    Hanoi(a,c,b,n-1) 
    print("Move disk",n,"from rod",a,"to rod",c) 
    Hanoi(b,a,c,n-1) 
number = int(input("Enter the number of disks: ")) 
Hanoi('A', 'B', 'C', number)