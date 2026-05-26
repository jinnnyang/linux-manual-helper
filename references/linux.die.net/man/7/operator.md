---
title: operator(7) - Linux man page
source: "https://linux.die.net/man/7/operator"
---

# operator(7) - Linux man page

## Name

operator - C operator precedence and order of evaluation

## Description

This manual page lists C operators and their precedence in evaluation.

```
Operator                             Associativity() [] -> .
             left to right
! ~ ++ -- + - (type) * & sizeof      right to left
* / %                                left to right
+ -                                  left to right
<< >>                                left to right
< <= > >=                            left to right
== !=                                left to right
&                                    left to right
^                                    left to right
|                                    left to right
&&                                   left to right
||                                   left to right
?:                                   right to left
= += -= *= /= %= <<= >>= &= ^= |=    right to left
,                                    left to right
```