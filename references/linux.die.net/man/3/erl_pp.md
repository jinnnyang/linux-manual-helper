---
title: "erl_pp(3): Erlang Pretty Printer - Linux man page"
source: "https://linux.die.net/man/3/erl_pp"
---

# erl_pp(3) - Linux man page

## Name

erl_pp - The Erlang Pretty Printer

## Description

The functions in this module are used to generate aesthetically attractive representations of abstract forms, which are suitable for printing. All functions return (possibly deep) lists of characters and generate an error if the form is wrong.

All functions can have an optional argument which specifies a hook that is called if an attempt is made to print an unknown form.

## Data Types

```
hook_function() = none

                | fun((Expr :: erl_parse:abstract_expr(),

                       CurrentIndentation :: integer(),

                       CurrentPrecedence :: integer() >= 0,

                       HookFunction :: hook_function()) ->

                          io_lib:chars())
```

> The optional argument ***HookFunction*** , shown in the functions described below, defines a function which is called when an unknown form occurs where there should be a valid expression.
> 
> If *HookFunction* is equal to *none* there is no hook function.
> 
> The called hook function should return a (possibly deep) list of characters. ***expr/4*** is useful in a hook.
> 
> If *CurrentIndentation* is negative, there will be no line breaks and only a space is used as a separator.

## Exports

```
form(Form) -> io_lib:chars()

form(Form, HookFunction) -> io_lib:chars()
```

> Types:
> : 
>   Form = **erl_parse:abstract_form()**  
>   HookFunction = **hook_function()**

> Pretty prints a *Form* which is an abstract form of a type which is returned by ***erl_parse:parse_form/1*** .

```
attribute(Attribute) -> io_lib:chars()

attribute(Attribute, HookFunction) -> io_lib:chars()
```

> Types:
> : 
>   Attribute = **erl_parse:abstract_form()**  
>   HookFunction = **hook_function()**

> The same as *form* , but only for the attribute *Attribute* .

```
function(Function) -> io_lib:chars()

function(Function, HookFunction) -> io_lib:chars()
```

> Types:
> : 
>   Function = **erl_parse:abstract_form()**  
>   HookFunction = **hook_function()**

> The same as *form* , but only for the function *Function* .

```
guard(Guard) -> io_lib:chars()

guard(Guard, HookFunction) -> io_lib:chars()
```

> Types:
> : 
>   Guard = [ **erl_parse:abstract_expr()** ]  
>   HookFunction = **hook_function()**

> The same as *form* , but only for the guard test *Guard* .

```
exprs(Expressions) -> io_lib:chars()

exprs(Expressions, HookFunction) -> io_lib:chars()

exprs(Expressions, Indent, HookFunction) -> io_lib:chars()
```

> Types:
> : 
>   Expressions = [ **erl_parse:abstract_expr()** ]  
>   Indent = integer()  
>   HookFunction = **hook_function()**

> The same as *form* , but only for the sequence of expressions in *Expressions* .

```
expr(Expression) -> io_lib:chars()

expr(Expression, HookFunction) -> io_lib:chars()

expr(Expression, Indent, HookFunction) -> io_lib:chars()

expr(Expression, Indent, Precedence, HookFunction) ->
        io_lib:chars()
```

> Types:
> : 
>   Expression = **erl_parse:abstract_expr()**  
>   Indent = integer()  
>   Precedence = integer() >= 0  
>   HookFunction = **hook_function()**

> This function prints one expression. It is useful for implementing hooks (see below).

## Bugs

It should be possible to have hook functions for unknown forms at places other than expressions.

## See Also

*****[io](https://linux.die.net/man/3/io)** (3)*** , *****[erl_parse](https://linux.die.net/man/3/erl_parse)** (3)*** , *****[erl_eval](https://linux.die.net/man/3/erl_eval)** (3)***