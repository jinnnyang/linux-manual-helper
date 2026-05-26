---
title: "dpgen_nbuse(3): Tristate Macro-Generator - Linux man page"
source: "https://linux.die.net/man/3/dpgen_nbuse"
---

# dpgen_nbuse(3) - Linux man page

## Name

DPGEN_NBUSE - Tristate Macro-Generator

## Synopsis

**#include <genlib.h>**

void GENLIB_MACRO (DPGEN_NBUSE, char * *modelname **, long *flags **, long *N **);*********

## Description

Generate a *N* bits two inputs tristate with a complemented output named *modelname* .

### Terminal Names

1. ..
2. cmd : select (1 bit)..
3. i0 : input ( *N* bits)..
4. nq : output ( *N* bits)..
5. vdd : power.
6. vss : ground.

### Behavior

```
nts:BLOCK(cmd = '1') BEGIN
    nq <= GUARDED not(i0);
END
```

## Example

```
GENLIB_MACRO(DPGEN_NBUSE, "model_nbuse_32"
                        , F_BEHAV|F_PLACE
                        , 32
                        );
GENLIB_LOINS( "model_nbuse_32"
            , "instance1_nbuse_32"
            , "cmd"
            , "i0[31:0]"
            , "nq[31:0]"
            , "vdd", "vss", NULL
            );
```

## See Also

***[genlib_macro](https://linux.die.net/man/3/genlib_macro)** (3)* , ***[genlib](https://linux.die.net/man/1/genlib)** (1)*