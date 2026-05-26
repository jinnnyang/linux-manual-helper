---
title: "dpgen_sff(3): Static Flip-Flop Macro-Generator - Linux man page"
source: "https://linux.die.net/man/3/dpgen_sff"
---

# dpgen_sff(3) - Linux man page

## Name

DPGEN_SFF - Static Flip-Flop Macro-Generator

## Synopsis

**#include <genlib.h>**

void GENLIB_MACRO (DPGEN_SFF, char * *modelname **, long *flags **, long *N **);*********

## Description

Generate a *N* bits static flip-flop named *modelname* . The two latches of this flip-flop are static, i.e. each one is made of two interters looped togethers.

How it works :

- wen when set to '1' enables the writing of the flip-flop.

### Terminal Names

1. ..
2. wen : write enable (1 bit)..
3. ck : clock signal (1 bit)..
4. i0 : data input ( *N* bits)..
5. q : output ( *N* bits)..
6. vdd : power.
7. vss : ground.

## Example

```
GENLIB_MACRO(DPGEN_SFF, "model_sff_32"
                      , F_BEHAV|F_PLACE
                      , 32
                      );
GENLIB_LOINS( "model_sff_32"
            , "instance1_sff_32"
            , "wen"
            , "ck"
            , "i0[31:0]"
            ,  "q[31:0]"
            , "vdd", "vss", NULL
            );
```

## See Also

***[genlib_macro](https://linux.die.net/man/3/genlib_macro)** (3)* , ***[genlib](https://linux.die.net/man/1/genlib)** (1)*