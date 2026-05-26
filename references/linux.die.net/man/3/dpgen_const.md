---
title: "dpgen_const(3): Constant Macro-Generator - Linux man page"
source: "https://linux.die.net/man/3/dpgen_const"
---

# dpgen_const(3) - Linux man page

## Name

DPGEN_CONST - Constant Macro-Generator

## Synopsis

**#include <genlib.h>**

void GENLIB_MACRO (DPGEN_CONST, char * *modelname **, long *flags **, long *N **, char * *constVal0 **);************

## Description

Generate a *N* bits constant named *modelname* .

### Terminal Names

1. ..
2. q : the constant (output, *N* bit)..
3. vdd : power.
4. vss : ground.

### Behavior

```
q <= constVal;
```

## Example

```
GENLIB_MACRO(DPGEN_CONST, "model_const_0xFFFF0000"
                       , F_BEHAV|F_PLACE
                       , 4
                       , "0xFFFF0000"  /* A string! */
                       );
GENLIB_LOINS( "model_const_0xFFFF0000"
            , "instance1_const_0xFFFF0000"
            , "q[31:0]"
            , "vdd", "vss", NULL
            );
```

## See Also

***[genlib_macro](https://linux.die.net/man/3/genlib_macro)** (3)* , ***[genlib](https://linux.die.net/man/1/genlib)** (1)*