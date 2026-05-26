---
title: "dpgen_shift(3): Shifter Macro-Generator - Linux man page"
source: "https://linux.die.net/man/3/dpgen_shift"
---

# dpgen_shift(3) - Linux man page

## Name

DPGEN_SHIFT - Shifter Macro-Generator

## Synopsis

**#include <genlib.h>**

void GENLIB_MACRO (DPGEN_SHIFT, char * *modelname **, long *flags **, long *N **);*********

## Description

Generate a *N* bits shifter with name *modelname* .

How it works :

- if the op[0] signal is set to '1' performs a right shift, performs a left shift otherwise.
- if the op[1] signal is set to '1' performs an arithmetic shift (only meaningful in case of a right shift).
- shamt : specifies the shift amount. The width of this signal ( *Y* ) is computed from the operator's width : Y = ceil( **log2** (N)) - 1.

### Terminal Names

1. ..
2. op : select the kind of shift (input, 2 bit)..
3. shamt : the shift amount (input, *Y* bits)..
4. i : value to shift (input, *N* bits)..
5. o : output ( *N* bits)..
6. vdd : power.
7. vss : ground.

## Example

```
GENLIB_MACRO(DPGEN_SHIFT, "model_shift_32",
                          F_BEHAV|F_PLACE,
                          32);
GENLIB_LOINS("model_shift_32",
             "instance1_shift_32",
             "op[1:0]",
             "shamt[4:0]",
             "x[31:0]",
             "y[31:0]",
             "vdd", "vss", NULL);
```

## See Also

***[genlib_macro](https://linux.die.net/man/3/genlib_macro)** (3)* , ***[genlib](https://linux.die.net/man/1/genlib)** (1)*