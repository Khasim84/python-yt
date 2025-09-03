maths=int(input('enter the marks'))
phy=int(input('enter the marks'))
chem=int(input('enter the marks'))
total=((maths+phy+chem)/300)*100
print(total)
if(total>=40 and phy>=33 and maths>=33 and chem>=33):
    print("pass")
else:
    print("fail")  
#every subject must consists atleastb 33%
