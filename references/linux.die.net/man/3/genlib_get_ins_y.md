---
title: "genlib_get_ins_y(3): y coordinate of instance - Linux man page"
source: "https://linux.die.net/man/3/genlib_get_ins_y"
---

# genlib_get_ins_y(3) - Linux man page

## Name

GENLIB_GET_INS_Y - retrieve the y coordinate of an instance

## Synopsys

```
long GENLIB_GET_INS_Y(insname)
char ∗insname;
```

## Parameter

*insname*

Name of the instance which y coordinate is to be given back

## Description

**GET_INS_Y** looks for the instance called *insname* in the current figure. Then it computes its absolute coordinates in the figure, and gives back its y coordinate.

## Return Value

The function returns a long int beeing the y position of the instance in the current figure

## Errors

**"GENLIB_GET_INS_Y impossible : missing GENLIB_DEF_PHFIG"**

: No figure has been yet specified by a call to **DEF_PHFIG** . So it isn't possible to place a connector inside it. you must call **DEF_PHFIG** before any other layout action.

**"illegal getphins : instance called** *insname* **does not exist"**
: No instance called *insname* exists in the current figure.

## Example

```
#include <genlib.h>
main()
{
long x, y;
```

**/∗ Create a figure to work on ∗/**

**GENLIB_DEF_PHFIG("cell");**

**GENLIB_PLACE("gaci0_b", "r1", NOSYM, 23L, 54L);**

**GENLIB_PLACE_TOP("gaci0_b", "r2", SYM_Y);**

**GENLIB_PLACE_RIGHT("gaci0_b", "r3", SYM_Y);**

**/∗ Get a connector ∗/**

**x = GENLIB_GET_INS_X("r3");**

**y = GENLIB_GET_INS_Y("r3");**

**.**

**.**

**/∗ Save that on disk ∗/**

**GENLIB_SAVE_PHFIG();**

**}**

## See Also

**[genlib](https://linux.die.net/man/1/genlib)** (1), **[genlib_def_phfig](https://linux.die.net/man/3/genlib_def_phfig)** (3), **[genlib_save_phfig](https://linux.die.net/man/3/genlib_save_phfig)** (3), **[phins](https://linux.die.net/man/3/phins)** (3), **[genlib_get_ins_x](https://linux.die.net/man/3/genlib_get_ins_x)** (3), **[genlib_get_con_x](https://linux.die.net/man/3/genlib_get_con_x)** (3), **[genlib_get_con_y](https://linux.die.net/man/3/genlib_get_con_y)** (3). **[genlib_get_ref_x](https://linux.die.net/man/3/genlib_get_ref_x)** (3), **[genlib_get_ref_y](https://linux.die.net/man/3/genlib_get_ref_y)** (3).