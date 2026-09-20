def postfix(exp):
    stack=[] #stack 배열생성후
    for ch in exp:
        if ch not in "+-/*":   #피연산자가 입력되면
            stack.append(int(ch))  #스택에 정수형으로 저장'''
        else:
            op1=stack.pop()  #피연산자 1
            op2=stack.pop()  #피연산자 2
            if ch == '+':
                stack.append(op1+op2)
            elif ch == '-':
                stack.append(op1-op2)
            elif ch == '*':
                stack.append(op1*op2)
            elif ch == '/':
                stack.append(op1//op2) #결과값을 몫(정수)으로

    return stack.pop()

number = input("후위 표기식을 입력하세요 : ")
result = postfix(number)
print("계산 결과 :", result)