# PEAR
Stack-based array-oriented (esoteric?) language inspired by APL and Uiua. Only uses the ASCII characters!

## Concepts
The interpreter (a stack machine) has two spaces for variables and two stacks.

Values can be moved from primary to secondary stack and vice versa, but values can only be operated with on the primary stack.

The two spaces for variables are the function space (read-only, or constant space) and the variable (read-write) space. The former only holds functions, while the latter can hold any value.

Names can include any characters, except for spaces, colons and exclamation marks.

Arrays can be operated with like in similar languages - `[1,2] 1 +` is `[2,3]`.

Execution order is left to right, which means using RPN for expressions. `1 2 3 * +` is 1+2*3.

## Why
I don't know...

Actual answer: I wanted a really character compact language that doesn't need Unicode. Accidently creating a monstrocity in the process, but oh well.

## Commands
For the list of commands, check notes.txt. ^ denotes commands that should be available in all implementations, if I am ever to rewrite this with anything other than Python.