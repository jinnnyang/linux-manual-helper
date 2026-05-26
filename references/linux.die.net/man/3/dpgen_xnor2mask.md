---
title: dpgen_xnor2mask(3) - Linux man page
source: "https://linux.die.net/man/3/dpgen_xnor2mask"
---

# dpgen_xnor2mask(3) - Linux man page

## Name

DPGEN_XNOR2MASK - Programmable Mask Macro-Generator

## Synopsis

**#include <genlib.h>**

void GENLIB_MACRO (DPGEN_XNOR2MASK, char * *modelname **, long *flags **, long *N **, char * *constVal **);************

## Description

Generate a *N* bits conditionnal XNOR mask named *modelname* .

How it works :

- if the cmd signal is set to '0', the mask is NOT applied, so the whole operator behave like an inverter.
- if the cmd signal is set to '1', the mask IS applied, the output is the **complemented** result of the input value **XORed** with the mask (suplied by *constVal* ).

The constant *constVal* is given to the macro-generator call, therefore the value cannot be changed afterward : it's hard wired in the operator.

A common error is to give a real C constant for the *constVal* argument. Be aware that it is a character string.

### Terminal Names

1. ..
2. cmd : mask control (1 bit)..
3. i0 : input ( *N* bits)..
4. q : output ( *N* bits)..
5. vdd : power.
6. vss : ground.

### Behavior

```
nq <= WITH cmd SELECT not(i0)                 WHEN '0',
                      not(i0 xor X"0000FFFF") WHEN '1';
```

## Example

```
GENLIB_MACRO(DPGEN_XNOR2MASK, "model_xnor2mask_0000FFFF_32"
                            , F_BEHAV|F_PLACE
                            , 32
                            , "0x0000FFFF" /* A string! */
                            );
GENLIB_LOINS( "model_xnor2mask_0000FFFF_32"
            , "instance1_xnor2mask_32"
            , "cmd"
            , "i0[31:0]"
            ,  "q[31:0]"
            , "vdd", "vss", NULL
            );
```

## See Also

***[genlib_macro](https://linux.die.net/man/3/genlib_macro)** (3)* , ***[genlib](https://linux.die.net/man/1/genlib)** (1)*