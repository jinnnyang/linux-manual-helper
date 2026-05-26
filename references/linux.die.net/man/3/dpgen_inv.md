---
title: "dpgen_inv(3): Inverter Macro-Generator - Linux man page"
source: "https://linux.die.net/man/3/dpgen_inv"
---

# dpgen_inv(3) - Linux man page

## Name

DPGEN_INV - Inverter Macro-Generator

## Synopsis

**#include <genlib.h>**

void GENLIB_MACRO (DPGEN_INV, char * *modelname **, long *flags **, long *N **, long *drive **);************

## Description

Generate a *N* bits inverter with an output power of *drive* named *modelname* .

Valid *drive* are : 1, 2, 3 or 4.

### Terminal Names

1. ..
2. i0 : input..
3. nq : output..
4. vdd : power.
5. vss : ground.

### Behavior

```
nq <= not(i0)
```

## Example

```
GENLIB_MACRO(DPGEN_INV, "model_inv_32"
                      , F_BEHAV|F_PLACE
                      , 32
                      , 1
                      );
GENLIB_LOINS( "model_inv_32"
            , "instance1_inv_32"
            , "i0[31:0]"
            , "nq[31:0]"
            , "vdd", "vss", NULL
            );
```

## See Also

***[genlib_macro](https://linux.die.net/man/3/genlib_macro)** (3)* , ***[genlib](https://linux.die.net/man/1/genlib)** (1)*