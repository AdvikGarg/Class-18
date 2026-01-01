try:
    n1,n2=eval(input('Enter two numbers seperated by comma: '))
    result=n1/n2
    print('Result is :', result)

except ZeroDivisionError:
    print('Div by 0 is not allowed')
except ValueError as ex:
    print('Enter a number ',ex)
except SyntaxError:
    print('Put comma b/w two inputs')
except:
    print('Wrong input') 
else:
    print('No exceptions')
finally:
    print('I will run the code no matter what!')               

        
