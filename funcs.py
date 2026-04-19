"""This file contains the interpreter, some of the error handling, and also the predefined functions."""
from arrays import Array,Series
class Function:
  def __init__(self,name,code):
    self.name = name
    self.code = code
  def __repr__(self):
    if not self.code: return "(empty func)"
    if len(self.code)<15: return f"({self.code}, {len(self.code)} chars)"
    return f"({self.code[:15]}..., {len(self.code)} chars)"
  def __call__(self, *args, **kwargs):
    self.parse_and_run(*args, **kwargs)
  def parse_and_run(self,funcs:dict,stack:list|None=None,secondary:list|None=None,variables:dict|None=None):
    i=0
    m=self.code
    stack = stack or []
    variables = variables or {}
    secondary = secondary or []
    while i<len(m):
      if m[i] in "0123456789.":
        bs=10
        if m[i]=="0" and i+1<len(m):
          match m[i+1]:
            case "x":bs=16
            case "o":bs=8
            case "b":bs=2
            case ".":i-=1
            case _:
              stack.append(0)
              i+=1
              continue
          i+=2
        l=""
        while i<len(m) and m[i] in "0123456789.":
          l+=m[i]
          i+=1
        if "." in l:
          stack.append(float(l))
          continue
        stack.append(int(l,bs))
        continue
      if m[i]=="[":
        l=""
        i+=1
        while m[i]!="]":
          l+=m[i]
          i+=1
          if i>=len(m): raise SyntaxError(f"in function {self.name}: [ opened but never closed")
        stack.append(Array([Function(f"{self.name}:list[{n}]@{i}",elem).parse_and_run(funcs,variables=variables)[-1] for n,elem in enumerate(l.split(","))]))
        i+=1
        continue
      if m[i]=="(":
        l=""
        i+=1
        while m[i]!=")":
          l+=m[i]
          i+=1
          if i>=len(m): raise SyntaxError(f"in function {self.name}: ( opened but never closed")
        stack.append(Function(f"{self.name}:anon@{i}",l))
        i+=1
        continue
      if m[i]==":":
        l=""
        i+=1
        if m[i]==":":
          stack.append(Function)
          i+=1
          continue
        while m[i] not in ("!"," "):
          l+=m[i]
          i+=1
          if i>=len(m): raise SyntaxError(f"in function {self.name}: function reference should end with ! or space")
        if m[i]=="!": funcs[l](funcs,stack,secondary,variables)
        else: stack.append(funcs[l])
        i+=1
        continue
      if m[i]=="{":
        l=""
        i+=1
        while m[i]!="}":
          l+=m[i]
          i+=1
          if i>=len(m): raise SyntaxError(f"in function {self.name}:"" { opened but never closed")
        stack.append(Series({Function(f"{self.name}:dict_key[{n}]@{i}",(sp:=elem.split())[0]).parse_and_run(funcs,variables=variables):
                                Function(f"{self.name}:dict_val[{n}]@{i}",sp[1]).parse_and_run(funcs,variables=variables)
                                for n,elem in enumerate(l.split(","))}))
        i+=1
        continue
      if m[i]=="'":
        l=""
        i+=1
        while m[i]!="'":
          if m[i]=="\\":
            match m[i+1]:
              case "n": l+="\n"
              case "t": l+="\t"
              case "r": l+="\r"
              case "'": l+="'"
              case '"': l+='"'
            i+=2
          l+=m[i]
          i+=1
          if i>=len(m): raise SyntaxError(f"in function {self.name}: \' opened but never closed")
        stack.append(l)
        i+=1
        continue
      if m[i]=="\\":
        l=""
        i+=1
        while m[i] not in ("!"," "):
          l+=m[i]
          i+=1
          if i>=len(m): raise SyntaxError(f"in function {self.name}: variable reference should end with ! or space")
        if m[i]=="!": variables[l].parse_and_run(funcs,stack,secondary,variables)
        else: stack.append(variables[l])
        i+=1
        continue
      if m[i]=="|":
        l=""
        i+=1
        while m[i]!=" ":
          l+=m[i]
          i+=1
          if i>=len(m): raise SyntaxError(f"in function {self.name}: variable assignment should end with space")
        variables[l]=stack.pop()
        i+=1
        continue
      
      try:
        process_funcs(m[i],stack,secondary,variables,funcs)
      except Exception as e:
        e.add_note(f"(Occured in function '{self.name}' while parsing instruction '{m[i]}'. Stack contents: {stack}/{secondary}\nVariables: {variables}\nCode: {self.code})")
        raise e
      i+=1
    # if secondary: print(f"Warning: in function {self.name}: secondary stack still contains {len(secondary)} elements")
    return stack
  
def process_funcs(f,stack:list,secondary:list,variables:dict,funcs:dict):
  match f:
    case "/":stack[-2]/=stack[-1];stack.pop()
    case "+":stack[-2]+=stack[-1];stack.pop()
    case "-":stack[-2]-=stack[-1];stack.pop()
    case "*":stack[-2]*=stack[-1];stack.pop()
    case "^":stack[-2]**=stack[-1];stack.pop()
    case "%":stack[-2]%=stack[-1];stack.pop()
    case "~":stack[-2]^=stack[-1];stack.pop()
    case "|":stack[-2]|=stack[-1];stack.pop()
    case "&":stack[-2]&=stack[-1];stack.pop()
    case "<":stack[-2]=stack[-2]<stack[-1];stack.pop()
    case "=":stack[-2]=stack[-2]==stack[-1];stack.pop()
    case ">":stack[-2]=stack[-2]>stack[-1];stack.pop()
    case "`":stack[-1]*=-1
    case "D":stack.append(stack[-1])
    case "s":secondary.append(stack.pop())
    case "a":stack.append(secondary.pop())
    case "c":stack.append(secondary[-1])
    case "g":stack[-1]=stack[-2][stack.pop()]
    case ".":stack[-2].append(stack.pop())
    case "P":print(stack,secondary)
    case "S":stack[-2],stack[-1]=stack[-1],stack[-2]
    case "f":
      func=stack.pop()
      cond=stack.pop()
      if isinstance(cond,(int,float)):
        for i in range(int(cond)):
          func.parse_and_run(funcs,stack,secondary,variables)
      elif isinstance(cond,Array):
        for i in cond:
          func.parse_and_run(funcs,stack,secondary,variables)
      else:
        cond.parse_and_run(funcs,stack,secondary,variables)
        while stack.pop():
          func.parse_and_run(funcs,stack,secondary,variables)
          cond.parse_and_run(funcs,stack,secondary,variables)
    case "F":
      func=stack.pop()
      cond=stack.pop()
      if isinstance(cond,(int,float)):
        for i in range(int(cond)):
          stack.append(i)
          func.parse_and_run(funcs,stack,secondary,variables)
      elif isinstance(cond,Array):
        for i in cond:
          stack.append(i)
          func.parse_and_run(funcs,stack,secondary,variables)
      else:
        cond.parse_and_run(funcs,stack,secondary,variables)
        while stack[-1]:
          func.parse_and_run(funcs,stack,secondary,variables)
          cond.parse_and_run(funcs,stack,secondary,variables)
    case "$":stack.append(str)
    case "#":stack.append(float)
    case "l":stack.append(Array)
    case "!":
      func=stack.pop()
      if isinstance(func,type):
        stack[-1]=func(stack[-1])
      else:
        func(funcs,stack,secondary,variables)
    case "?":
      cond=stack.pop()
      func=stack.pop()
      if isinstance(cond,Function):
        cond.parse_and_run(funcs,stack,secondary,variables)
      if stack.pop():
        func.parse_and_run(funcs,stack,secondary,variables)
    case "I":
      cond=stack.pop()
      func2=stack.pop()
      func1=stack.pop()
      if isinstance(cond,Function):
        cond.parse_and_run(funcs,stack,secondary,variables)
      if stack.pop():
        func1.parse_and_run(funcs,stack,secondary,variables)
      else:
        func2.parse_and_run(funcs,stack,secondary,variables)
    case "o":print(stack.pop())
    case "i":stack.append(input())
    case "r":
      func=stack.pop()
      l=stack.pop()
      stack.append(l[0])
      for i in range(1,len(l)):
        stack.append(l[i])
        func.parse_and_run(funcs,stack,secondary,variables)
    case "e":exec(stack.pop())
    case "E":stack[-1]=eval(stack[-1])
    case "n":stack[-1]=[stack[-1]]
    case "L":stack[-1]=len(stack[-1])
    case ";":stack.pop()
    case "U":stack[-2].extend(stack.pop())
    case "R":stack[-1]=round_arr(stack[-1])

def round_arr(r):
  if isinstance(r,int): return r
  if isinstance(r,float): return round(r)
  if isinstance(r,(list,Array)): return Array([round_arr(v) for v in r])
  if isinstance(r,(dict,Series)): return Series({k:round_arr(v) for k,v in r.items()})
  raise NotImplementedError(f"No rounding function for value {r} of type {type(r)}")