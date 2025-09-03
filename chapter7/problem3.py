p1='make a lot of money'
p2='buy more'
p3='subscribe now'
p4='click this'
message=input("enter your string")
if(p1 in message or p2 in message or p3 in message or p4 in message):
    print('this comment is a spam')
else:
    print('notb a spam')
