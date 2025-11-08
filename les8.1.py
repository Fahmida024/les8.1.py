#LIFO stacking'
#scan the whole expression
#if operand (a,b,c,25,8) is in the expression, skip it. Else put opening brackits in the stack
#if you found a closing brackit, which is matching the same symbol as the last opening brackit in the stack, pop the bracking out
#at the end of the expression you check if the stack is empty, if it is empty, say brackits are balanced.


openinglist=['[','{','(']
closinglist=[']','}',')']


class Stack:
    def __init__(self):
        self.list=[]
        self.size=5

    def push(self,item):
        if len(self.list)<=4:
            self.list.append(item)
        else:
            print('Stack is full')

    def pop(self):
        if len(self.list)==0:
            print('The stack is empty')
        else:
            return self.list.pop()
           
 
        

    def top(self):
        if len(self.list)>0:
            print(self.list[-1])
        else:
            print('List is empty')

    def isfull(self):
        if len(self.list)==5:
            print('Stack is full')
        else:
            print('Stack is not full')
        
    def isempty(self):
        if len(self.list)==0:
            print('Stack is empty')
            return True
        else:
            print('Stack is not empty')
            return False
    
    def display(self):
        print(self.list)

checker=Stack()
text='2+5*[(4+6)*8]'
for i in text:
    if i in openinglist:
        checker.push(i)
        checker.display()
    elif i in closinglist:
        closeindex=closinglist.index(i)
        checking=checker.pop()
        openingindex=openinglist.index(checking)
        print(openingindex)
        checker.display()
        if openingindex==closeindex:
            pass
        else:
            print('Inbalanced')
            break
else:
    if checker.isempty()==True:
        print('Balanced')



        
