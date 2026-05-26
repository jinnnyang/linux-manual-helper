---
title: "dpgen_buff(3): Buffer Macro-Generator - Linux man page"
source: "https://linux.die.net/man/3/dpgen_buff"
---

# dpgen_buff(3) - Linux man page

## Name

DPGEN_BUFF - Buffer Macro-Generator

## Synopsis

**#include <genlib.h>**

void GENLIB_MACRO (DPGEN_BUFF, char * *modelname **, long *flags **, long *N **, long *drive **);************

## Description

Generate a *N* bits buffer with an output power of *drive* named *modelname* .

Valid *drive* are : 2, 3 or 4.

### Terminal Names

1. ..
2. i0 : input..
3. q : output..
4. vdd : power.
5. vss : ground.

### Behavior

```
q <= i0
```

## Example

```
GENLIB_MACRO( DPGEN_BUFF
            , "model_buff_32"
            , F_BEHAV|F_PLACE
            , 32
            , 4
            );
GENLIB_LOINS( "model_buff_32"
            , "instance1_buff_32"
            , "i0[31:0]", "q[31:0]"
            , "vdd", "vss", NULL
            );
```

## See Also

***[genlib_macro](https://linux.die.net/man/3/genlib_macro)** (3)* , ***[genlib](https://linux.die.net/man/1/genlib)** (1)*