---
title: "dpgen_rom4(3): 4 words ROM Macro-Generator - Linux man page"
source: "https://linux.die.net/man/3/dpgen_rom4"
---

# dpgen_rom4(3) - Linux man page

## Name

DPGEN_ROM4 - 4 words ROM Macro-Generator

## Synopsis

**#include <genlib.h>**

void GENLIB_MACRO (DPGEN_ROM4, char * *modelname **, long *flags **, long *N **, char * *constVal0 **, char * *constVal1 **, char * *constVal2 **, char * *constVal3 **);*********************

## Description

Generate a *N* bits 2 words optimized ROM named *modelname* .

### Terminal Names

1. ..
2. sel1 : upper bit of the address (input, 1 bits)..
3. sel0 : lower bit of the address (input, 1 bits)..
4. q : the selected word (output, *N* bit)..
5. vdd : power.
6. vss : ground.

### Behavior

```
q <= WITH sel1 & sel0 SELECT contsVal0  WHEN B"00",
                             contsVal1  WHEN B"01",
                             contsVal2  WHEN B"10",
                             constVal3  WHEN B"11";
```

## Example

```
GENLIB_MACRO(DPGEN_ROM4, "model_rom4_set1_16"
                       , F_BEHAV|F_PLACE
                       , 4
                       , "0xFF00"  /* A string! */
                       , "0xCCCC"  /* A string! */
                       , "0xF0F0"  /* A string! */
                       , "0xAAAA"  /* A string! */
                       );
GENLIB_LOINS( "model_rom4_set1_16"
            , "instance1_rom4_set1_16"
            , "sel1"
            , "sel0"
            , "q[31:0]"
            , "vdd", "vss", NULL
            );
```

## See Also

***[genlib_macro](https://linux.die.net/man/3/genlib_macro)** (3)* , ***[genlib](https://linux.die.net/man/1/genlib)** (1)*