---
title: dpgen_adsb2f(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/dpgen_adsb2f"
---

# dpgen_adsb2f(3) - Linux man page

## Name

DPGEN_ADSB2F - Adder/Substractor Macro-Generator

## Synopsis

**#include <genlib.h>**

void GENLIB_MACRO (DPGEN_ADSB2F, char * *modelname **, long *flags **, long *N **);*********

## Description

Generate a *N* bits adder/substractor named *modelname* .

How it works :

- if the add_sub signal is set to '0' an addition is performed, otherwise it's a substraction.
- Operation can be either signed or unsigned. In unsigned mode c31 is the overflow, in unsigned mode you have to compute overflow by **XORing** c31 and c30.

### Terminal Names

1. ..
2. add_sub : select addition or substraction (input, 1 bit)..
3. c31 : carry out. In unsigned mode, this is the overflow (output, 1 bits)..
4. c30 : used to compute overflow in signed mode : overflow := c31 xor c30 (output, 1 bits)..
5. i1 : first operand (input, *N* bits)..
6. i0 : second operand (input, *N* bits)..
7. q : output ( *N* bits)..
8. vdd : power.
9. vss : ground.

## Example

```
GENLIB_MACRO(DPGEN_ADSB2F, "model_adsb2f_32"
                            , F_BEHAV|F_PLACE
                            , 32
                            );
GENLIB_LOINS( "model_adsb2f_32"
            , "instance1_adsb2f_32"
            , "add_sub"
            , "c32"
            , "c31"
            , "i1[31:0]"
            , "i0[31:0]"
            ,  "q[31:0]"
            , "vdd", "vss", NULL
            );
```

## See Also

***[genlib_macro](https://linux.die.net/man/3/genlib_macro)** (3)* , ***[genlib](https://linux.die.net/man/1/genlib)** (1)*

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGRQjbCUvrBqr9Gcp2q1e3A&pixel=true) ![https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTW2oCsprSIVS4Y1mpBZpg2vx4PSrSF4jjYBGLqEP23ySfPVIvP6TxusUafJlZQGXbyau6RdCEfKjHougxArg3pjm7lvA)