"""This is the entrypoint to run a program, and also the module that breaks a file down into a runnable program."""
from funcs import Function
import os
from external_handling import external_library
funcs: dict[str,Function] = {}
variables = {}
Wall = True


def parse_file(file: str):
  if file[-5:]!=".pear":
    return external_library(file)
  funcs: dict[str,Function] = {}
  variables = {}
  with open(file,"r") as f:
    name=""
    line=1
    while True:
      s = f.read(1)
      if not s: break
      if not s.strip():
        if s=="\n":line+=1
        continue
      if s=="#":
        while not f.read(1)=="\n":pass
        line+=1
        continue
      if s=="\\":
        s = f.read(1)
        code=""
        while not s==" ":
          if not s: raise SyntaxError(f"line {line}: Expected variable name, got EOF")
          if s=="\n": raise SyntaxError(f"line {line}: Expected variable name, got EOL")
          name+=s
          s = f.read(1)
        s = f.read(1)
        while s and not s=="\n":
          code+=s
          s = f.read(1)
        if Wall and name in variables.keys(): print(f"Warning: line {line}: The existing '{name}' variable is overridden.")
        st=Function(f"var:{line}",code).parse_and_run(funcs,variables=variables)
        if not st: raise ValueError(f"line {line}: variable '{name}': declaration must finish with non-empty stack")
        variables[name]=st[-1]
        line+=1
        name=""
        continue
      if s=="!":
        s = f.read(1)
        while not s=="\n":
          name+=s
          s = f.read(1)
        
        fu,v = parse_file(name)
        n=os.path.basename(name).split(".",maxsplit=1)[0]
        funcs.update({f"{n}.{k}":v for k,v in fu.items()})
        variables.update({f"{n}.{k}":v for k,v in v.items()})
        line+=1
        name=""
        continue
      while not s==":":
        if not s: raise SyntaxError(f"line {line}: Expected function name, got EOF (in function {name})")
        if s=="\n":
          if name.strip():
            raise SyntaxError(f"line {line}: Expected function name, got EOL (in function {name})")
          name=""
          break
        name+=s
        s = f.read(1)
      if Wall and name in funcs.keys(): print(f"Warning: line {line}: The existing '{name}' function is overridden.")
      codeline = ""
      skip = False
      while True:
        if not skip: s = f.read(1)
        skip=False
        if not s:
          if codeline: funcs[name]=Function(name,codeline)
          break
        if s=="\n":
          line+=1
          s = f.read(1)
          if s == "\n":
            skip=True
            continue
          if s in (" ","\t"):
            if codeline and codeline[-1]!=" ":codeline+=" "
            continue
          funcs[name]=Function(name,codeline)
          name=""
          f.seek(f.tell()-1)
          break
        if s in (" ","\t"): 
          if codeline and codeline[-1]!=" ": codeline+=" "
        else: codeline+=s
  return funcs,variables

if __name__=="__main__":
  import sys
  p = "main.pear"
  if len(sys.argv)>1:p=sys.argv[-1]
  funcs,variables = parse_file(p)
  # print(funcs,variables)
  if "main" not in funcs.keys(): raise NameError("No entry point for program. This is likely a library file.")
  funcs["main"].parse_and_run(funcs,variables=variables)