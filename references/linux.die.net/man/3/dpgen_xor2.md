---
title: "dpgen_xor2(3): XOR2 Macro-Generator - Linux man page"
source: "https://linux.die.net/man/3/dpgen_xor2"
---

# dpgen_xor2(3) - Linux man page

## Name

DPGEN_XOR2 - XOR2 Macro-Generator

## Synopsis

**#include <genlib.h>**

void GENLIB_MACRO (DPGEN_XOR2, char * *modelname **, long *flags **, long *N **, long *drive **);************

## Description

Generate a *N* bits two inputs exclusive OR with an output power of *drive* named *modelname* .

Valid *drive* are : 1 or 4.

### Terminal Names

1. ..
2. i1 : input..
3. i0 : input..
4. q : output..
5. vdd : power.
6. vss : ground.

### Behavior

```
q <= i0 xor i1
```

## Example

```
GENLIB_MACRO(DPGEN_XOR2, "model_xor2_32"
                       , F_BEHAV|F_PLACE
                       , 32
                       , 2
                       );
GENLIB_LOINS( "model_xor2_32"
            , "instance1_xor2_32"
            , "i1[31:0]"
            , "i0[31:0]"
            ,  "q[31:0]"
            , "vdd", "vss", NULL
            );
```

## See Also

***[genlib_macro](https://linux.die.net/man/3/genlib_macro)** (3)* , ***[genlib](https://linux.die.net/man/1/genlib)** (1)*