from django.shortcuts import render
def calcul(request):
    result=request.POST.get("result","")
    if request.method=='POST':
        
        button=request.POST.get("button")
        if button=="C":
            result=""
       
        elif button=="=":
            result=str(eval(result))
    
        elif button=="x":
            result=result[:-1]
        else:
            
            result=result+button
           
    return render(request,'calcu.html',{'result':result})







    #     a=int(request.POST.get('num1'))
    #     operator=request.POST.get('operator')
    #     b=int(request.POST.get('num2'))
    #     if operator=='+':
    #         result=a+b
    #     elif operator=='-':
    #         result=a-b
    #     elif operator=='*':
    #         result=a*b
    #     elif operator=='/':
    #         if  b!=0:
    #             result=a/b
    #         else:
    #             print("Division by Zero not possible")
    #     else:
    #         print("Please choose valid operator")
    # return render(request,'calcu.html',{'result':result})
