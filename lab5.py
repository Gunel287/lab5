#tapsiriq1
'''def funksiya():
    cem=0
    while True:
        n=int(input())
        if n==-1:
            break
        if n>0:
            cem+=n
    if cem%2==0:
        print("cutdur")
    else:
        print("tekdir")
funksiya()'''
#tapsiriq2
'''def qismet(a,b):
    x=a/b
    if x%2==0:
        return True
    else:
        return False
while True:
 a,b=map(int,input().split())
 print(qismet(a,b))'''
#tapsiriq3
'''def funks(n,k):
    if k**2==n:
        return True
    else:
        return False
while True:
    n,k=map(int,input().split())
    print(funks(n,k))'''
#tapsiriq4
'''def pro_hetero(n,p):
    if p==n*(n+1):
        return "pronicdir"
    else:
        return "heteromecicdir"
while True:
    n,p=map(int,input().split())
    print(pro_hetero(n,p))'''
#tapsiriq5
'''def uzunluq(n):
    say=0
    while n>0:
        x=n%10
        n=n//10
        say+=1
    return say
while True:
    n=int(input())
    print(uzunluq(n))'''
#tapiriq6
'''def uzunluq(n):
    say=0
    while n>0:
        n=n//10
        say+=1
    return say
def disarium(n):
   cem=0
   copy=n
   a=uzunluq(n)
   while n>0:
       reqem=n%10
       cem+=reqem**a
       a-=1
       n//=10
   if cem==copy:
        return "disarium ededdir"
   else:
        return "disarium eded deyil"
while True:
    n=int(input())
    print(disarium(n))'''
#tapsiriq7
'''def curzon(n):
    if (2**n+1)%(2*n+1)==0:
        return"curzondur"
    else:
        return"curzon deyil"
while True:
    n=int(input())
    print(curzon(n))'''
#tapsiriq8
'''def faktorial(n):
    hasil=1
    for i in range(2,n+1):
        hasil*=i
    return hasil
def kempner(x):
  a=faktorial(n)
  if a%x==0:
      return "kempnerdir"
  else:
      n+=1
while True:
    n=int(input())
    x=int(input())
    print(kempner(x))?????'''
#tapsiriq9
'''def sade(x):
    say=0
    for i in range(1,x+1):
        if x%i==0:
            say+=1
    if say==2:
    sade(x)
def moran(n):
  cem=0
  while n>0:
      copy=n
      x=n%10
      cem+=x
      n//=10
      a=copy/cem
      if type(a)==int and a==sade(a):
          return "morandir"
      else:
          return"deyil"
while True:
    n=int(input())
    print(moran(n))'''
#tapsiriq10,11
'''def uzunluq(n):
   say=0
   copy=n
   import math
   while n>0:
        x=n%10
        n//=10
        say+=1
   cem=math.sqrt((copy%10)+copy//(10**(say-1)))
   if cem>3:
         return True
   else:
        return False
while True:
    n=int(input())
    print(uzunluq(n))'''
#tapsiriq12
'''def qarsiliqli_sade(a,b):
    mini=a
    if b<mini:
        mini=b
    if a==0 or b==0:
        return 1
    while a%mini!=0 or b%mini!=0:
        mini-=1
    if mini==1:
        return True
    else:
        return False
    
while True:
    a,b=map(int,input().split())
    print(qarsiliqli_sade(a,b))'''
#tapsiriq13
'''def sade(n):
 say=0
 for i in range(2,n):
     if n%i==0:
         return False
     else:
        return True
      
def hipersade(n):
    while n>0:
        if sade(n)==False:
            return False
        else:
         n//=10
    return True
        
while True:
    n=int(input())
    print(sade(n))'''
#tapsiriq16
'''def sadelesdirme(m,n):
    mini=m
    if n<mini:
        mini=n
    if n==0:
        return False
    while m%mini!=0 or n%mini!=0:
        mini-=1
    return f"{m//mini}/{n//mini}"
while True:
    m,n=map(int,input().split())
    print(sadelesdirme(m,n))'''
#tapsiriq17
'''def say(n):
    say=0
    while n>0:
        x=n%10
        say+=1
        n//=10
    return say
def ters(n):
    cem=0
    a=say(n)
    while n>0:
        x=n%10
        cem+=x*(10**(a-1))
        n//=10
        a-=1
    return cem
while True:
    n=int(input())'''
    print(ters(n))
