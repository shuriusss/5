import math
import re

class Rational:
    def __init__(self, *args):
        if len(args)==1 and isinstance(args[0], Rational):
            self._n=args[0]._n
            self._d=args[0]._d
            return
        if len(args)==1 and isinstance(args[0], str):
            parts=args[0].strip().split('/')
            if len(parts)==1:
                n=int(parts[0])
                d=1
            elif len(parts)==2:
                n=int(parts[0])
                d=int(parts[1])
            else:
                raise ValueError("Некоректний формат рядка для раціонального числа")
        elif len(args)==2 and isinstance(args[0], int) and isinstance(args[1], int):
            n,d=args[0], args[1]
        elif len(args)==0:
            n,d=0,1
        else:
            raise TypeError("Некоректні типи аргументів для конструктора Rational")
        if d==0:
            raise ZeroDivisionError("Знаменник не може дорівнювати нулю")
        g=math.gcd(n, d)
        self._n=n//g
        self._d=d//g
        if self._d<0:
            self._n=-self._n
            self._d=-self._d
    def _convert_operand(self, other):
        if isinstance(other, Rational):
            return other
        if isinstance(other, int):
            return Rational(other, 1)
        raise TypeError(f"Операція не підтримується для типу {type(other).__name__}")
    def __add__(self, other):
        other=self._convert_operand(other)
        return Rational(self._n*other._d+other._n*self._d, self._d*other._d)
    def __radd__(self, other):
        return self.__add__(other)
    def __sub__(self, other):
        other=self._convert_operand(other)
        return Rational(self._n*other._d-other._n*self._d, self._d*other._d)
    def __rsub__(self, other):
        return Rational(other, 1).__sub__(self)
    def __mul__(self, other):
        other=self._convert_operand(other)
        return Rational(self._n*other._n, self._d*other._d)
    def __rmul__(self, other):
        return self.__mul__(other)
    def __truediv__(self, other):
        other=self._convert_operand(other)
        if other._n==0:
            raise ZeroDivisionError("Ділення на нуль")
        return Rational(self._n*other._d, self._d*other._n)
    def __rtruediv__(self, other):
        return Rational(other, 1).__truediv__(self)
    def __call__(self):
        return self._n/self._d
    def __getitem__(self, key):
        if key=="n":
            return self._n
        elif key=="d":
            return self._d
        else:
            raise KeyError("Ключ повинен бути 'n' (чисельник) або 'd' (знаменник)")
    def __setitem__(self, key, value):
        if not isinstance(value, int):
            raise TypeError("Значення має бути цілим числом")
        if key=="n":
            self.__init__(value, self._d)
        elif key=="d":
            if value==0:
                raise ZeroDivisionError("Знаменник не може бути нулем")
            self.__init__(self._n, value)
        else:
            raise KeyError("Ключ повинен бути 'n' (чисельник) або 'd' (знаменник)")
    def __repr__(self):
        return f"{self._n}/{self._d}" if self._d!=1 else f"{self._n}"

def evaluate_expression(expr_str):
    tokens=re.findall(r'\d+/\d+|\d+|[\+\-\*]', expr_str)
    parsed_tokens=[]
    for token in tokens:
        if token in ('+', '-', '*'):
            parsed_tokens.append(token)
        else:
            parsed_tokens.append(Rational(token))
    if not parsed_tokens:
        raise ValueError("У виразі не знайдено жодного числа або оператора")
    i=0
    while i<len(parsed_tokens):
        if parsed_tokens[i]=='*':
            left=parsed_tokens[i-1]
            right=parsed_tokens[i+1]
            res=left*right
            parsed_tokens[i-1:i+2]=[res]
        else:
            i+=1
    result=parsed_tokens[0]
    i=1
    while i<len(parsed_tokens):
        op=parsed_tokens[i]
        right=parsed_tokens[i+1]
        if op=='+':
            result=result+right
        elif op=='-':
            result=result-right
        i+=2
    return result

def process_file(file_path):
    with open(file_path, 'r') as file:
        content=file.read()
    clean_text = re.sub(r'\\', '', content)
    lines=[line.strip() for line in clean_text.split('\n') if line.strip()]
    unified_expressions=[]
    current_expr=""
    for line in lines:
        current_expr+=" "+line
        if not line.endswith(('+', '-', '*')):
            unified_expressions.append(current_expr.strip())
            current_expr=""
    if current_expr:
        unified_expressions.append(current_expr.strip())
    print(f"Обробка файлу {file_path}")
    for idx, expr in enumerate(unified_expressions, 1):
        res_rational = evaluate_expression(expr)
        print(f"Вираз {idx}:\nЗвичайний дріб: {res_rational}\nДесятковий дріб (викликом круглих дужок): {res_rational():.6f}\nЧисельник ['n']: {res_rational['n']}, знаменник ['d']: {res_rational['d']}")

process_file("input01.txt")