---
title: "dpgen_nmux2(3): Multiplexer Macro-Generator - Linux man page"
source: "https://linux.die.net/man/3/dpgen_nmux2"
---

# dpgen_nmux2(3) - Linux man page

## Name

DPGEN_NMUX2 - Multiplexer Macro-Generator

## Synopsis

**#include <genlib.h>**

void GENLIB_MACRO (DPGEN_NMUX2, char * *modelname **, long *flags **, long *N **, long *drive **);************

## Description

Generate a *N* bits two inputs multiplexer with a complemented output and a power of *drive* named *modelname* .

Valid *drive* are : 2 or 4.

### Terminal Names

1. ..
2. cmd : select (1 bit)..
3. i1 : input ( *N* bits)..
4. i0 : input ( *N* bits)..
5. nq : output ( *N* bits)..
6. vdd : power.
7. vss : ground.

### Behavior

```
nq <= WITH cmd SELECT not i0 WHEN '0',
                      not i1 WHEN '1';
```

## Example

```
GENLIB_MACRO(DPGEN_NMUX2, "model_nmux2_32"
                        , F_BEHAV|F_PLACE
                        , 32
                        , 2
                        );
GENLIB_LOINS( "model_nmux2_32"
            , "instance1_nmux2_32"
            , "cmd"
            , "i1[31:0]"
            , "i0[31:0]"
            , "nq[31:0]"
            , "vdd", "vss", NULL
            );
```

## See Also

***[genlib_macro](https://linux.die.net/man/3/genlib_macro)** (3)* , ***[genlib](https://linux.die.net/man/1/genlib)** (1)*