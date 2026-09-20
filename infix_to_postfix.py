class infix_to_postfix:
    def infix_to_postfix(self, expression):
        self.stack = []
        self.output = []

        expression = self.tokenization(expression)
        for token in expression:
            if self.is_operand(token):
                self.output.append(token)
            elif token == '(':
                self.stack.append(token)
            elif token == ')':
                while self.stack and self.stack[-1] != '(':
                    self.output.append(self.stack.pop())
                self.stack.pop()
            else:
                if token == '^':
                    while self.stack and self.stack[-1] != '(' and self.precedence(self.stack[-1]) > self.precedence(token):
                        self.output.append(self.stack.pop())
                else:
                    while self.stack and self.stack[-1] != '(' and self.precedence(self.stack[-1]) >= self.precedence(token):
                        self.output.append(self.stack.pop())
                self.stack.append(token)
        while self.stack:
            self.output.append(self.stack.pop())
        return ' '.join(self.output)
    def is_operand(self, token):
        return token.replace('.', '', 1).isdigit()
    def tokenization(self, expression):
        tokens = []
        num = ''
        for ch in expression.replace(' ', ''):
            if ch.isdigit() or ch == '.':
                num += ch
            else:
                if num:
                    tokens.append(num)
                    num = ''
                tokens.append(ch)
        if num:
            tokens.append(num)
        return tokens
    def precedence(self,op):
        if op in ('+','-'):
            return 1
        elif op in ('*', '/'):
            return 2
        elif op == '^':
            return 3
        return 0
if __name__ == "__main__":
    expression = "3.5+5*(2^3-40.11)^(2+1*2.0)-8.5"
    converter = infix_to_postfix()
    result = converter.infix_to_postfix(expression)
    print(result)