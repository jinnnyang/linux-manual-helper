---
title: "dpgen_nand2(3): NAND2 Macro-Generator - Linux man page"
source: "https://linux.die.net/man/3/dpgen_nand2"
---

# dpgen_nand2(3) - Linux man page

## Name

DPGEN_NAND2 - NAND2 Macro-Generator

## Synopsis

**#include <genlib.h>**

void GENLIB_MACRO (DPGEN_NAND2, char * *modelname **, long *flags **, long *N **, long *drive **);************

## Description

Generate a *N* bits two inputs NAND with an output power of *drive* named *modelname* .

Valid *drive* are : 1 or 4.

### Terminal Names

1. ..
2. i1 : input..
3. i0 : input..
4. nq : output..
5. vdd : power.
6. vss : ground.

### Behavior

```
nq <= not(i0 and i1)
```

## Example

```
GENLIB_MACRO(DPGEN_NAND2, "model_nand2_32"
                       , F_BEHAV|F_PLACE
                       , 32
                       , 1
                       );
GENLIB_LOINS( "model_nand2_32"
            , "instance1_nand2_32"
            , "i1[31:0]"
            , "i0[31:0]"
            , "nq[31:0]"
            , "vdd", "vss", NULL
            );
```

## See Also

***[genlib_macro](https://linux.die.net/man/3/genlib_macro)** (3)* , ***[genlib](https://linux.die.net/man/1/genlib)** (1)*