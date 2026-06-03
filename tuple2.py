def palind(r):
    e = len(r)-1
    s = 0
    while(s<e):
        if(r[s]!=r[e]):
            return False
        s=s+1
        e=e-1
    return True

r = ("abc", 5, "abc", 9, "abc", 7, "abc") 
if palind(r):
    print("This is a palindrome")
else:
    print("Emordnilap")     