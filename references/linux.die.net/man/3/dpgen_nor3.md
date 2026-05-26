---
title: "dpgen_nor3(3): NOR3 Macro-Generator - Linux man page"
source: "https://linux.die.net/man/3/dpgen_nor3"
---

# dpgen_nor3(3) - Linux man page

## Name

DPGEN_NOR3 - NOR3 Macro-Generator

## Synopsis

**#include <genlib.h>**

void GENLIB_MACRO (DPGEN_NOR3, char * *modelname **, long *flags **, long *N **, long *drive **);************

## Description

Generate a *N* bits three inputs NOR with an output power of *drive* named *modelname* .

Valid *drive* are : 1 or 4.

### Terminal Names

1. ..
2. i2 : input..
3. i1 : input..
4. i0 : input..
5. nq : output..
6. vdd : power.
7. vss : ground.

### Behavior

```
nq <= not(i0 or i1 or i2)
```

## Example

```
GENLIB_MACRO(DPGEN_NOR3, "model_nor3_32"
                       , F_BEHAV|F_PLACE
                       , 32
                       , 1
                       );
GENLIB_LOINS( "model_nor3_32"
            , "instance1_nor3_32"
            , "i2[31:0]"
            , "i1[31:0]"
            , "i0[31:0]"
            , "nq[31:0]"
            , "vdd", "vss", NULL
            );
```

## See Also

***[genlib_macro](https://linux.die.net/man/3/genlib_macro)** (3)* , ***[genlib](https://linux.die.net/man/1/genlib)** (1)*