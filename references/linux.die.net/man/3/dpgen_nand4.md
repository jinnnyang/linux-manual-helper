---
title: "dpgen_nand4(3): NAND4 Macro-Generator - Linux man page"
source: "https://linux.die.net/man/3/dpgen_nand4"
---

# dpgen_nand4(3) - Linux man page

## Name

DPGEN_NAND4 - NAND4 Macro-Generator

## Synopsis

**#include <genlib.h>**

void GENLIB_MACRO (DPGEN_NAND4, char * *modelname **, long *flags **, long *N **, long *drive **);************

## Description

Generate a *N* bits four inputs NAND with an output power of *drive* named *modelname* .

Valid *drive* are : 1 or 4.

### Terminal Names

1. ..
2. i3 : input..
3. i2 : input..
4. i1 : input..
5. i0 : input..
6. nq : output..
7. vdd : power.
8. vss : ground.

### Behavior

```
nq <= not(i0 and i1 and i2 and i3)
```

## Example

```
GENLIB_MACRO(DPGEN_NAND4, "model_nand4_32"
                        , F_BEHAV|F_PLACE
                        , 32
                        , 1
                        );
GENLIB_LOINS( "model_nand4_32"
            , "instance1_nand4_32"
            , "i3[31:0]"
            , "i2[31:0]"
            , "i1[31:0]"
            , "i0[31:0]"
            , "nq[31:0]"
            , "vdd", "vss", NULL
            );
```

## See Also

***[genlib_macro](https://linux.die.net/man/3/genlib_macro)** (3)* , ***[genlib](https://linux.die.net/man/1/genlib)** (1)*