---
title: genlib_get_ref_y(3) - Linux man page
source: "https://linux.die.net/man/3/genlib_get_ref_y"
---

# genlib_get_ref_y(3) - Linux man page

## Name

GENLIB_GET_REF_Y - retrieve the y coordinate of an instance reference

## Synopsys

```
long GENLIB_GET_REF_Y(insname, refname)
char ∗insname, ∗refname;
```

## Parameters

*insname*

Name of the instance in the which the reference is to be searched for

*refname*

Name of the reference

## Description

**GET_REF_Y** looks for the reference, *refname* , in the instance called *insname* . Then it computes its absolute coordinates in the figure, and gives back the y coordinate.

## Return Value

The function returns a long int beeing the y position of the reference in the current figure

## Errors

**"GENLIB_GET_REF_Y impossible : missing GENLIB_DEF_PHFIG"**

: No figure has been yet specified by a call to **DEF_PHFIG** . So it isn't possible to place a reference inside it. you must call **DEF_PHFIG** before any other layout action.

**"illegal getphins : instance called** *insname* **does not exist"**
: No instance called *insname* exists in the current figure.

**"illegal getphref : references called** *refname* **does not exist"**
: No reference called *refname* exists in the model of the instance *insname* .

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

**/∗ Get a reference ∗/**

**y = GENLIB_GET_REF_Y("r1", "a_0");**

**.**

**.**

**GENLIB_PHVIA(x, y, CONT_VIA);**

**/∗ Save that on disk ∗/**

**GENLIB_SAVE_PHFIG();**

**}**

## See Also

**[genlib](https://linux.die.net/man/1/genlib)** (1), **[genlib_def_phfig](https://linux.die.net/man/3/genlib_def_phfig)** (3), **[genlib_save_phfig](https://linux.die.net/man/3/genlib_save_phfig)** (3), **[genlib_phref](https://linux.die.net/man/3/genlib_phref)** (3), **[genlib_phseg](https://linux.die.net/man/3/genlib_phseg)** (3), **[genlib_copy_up_ref](https://linux.die.net/man/3/genlib_copy_up_ref)** (3), **[genlib_copy_up_all_ref](https://linux.die.net/man/3/genlib_copy_up_all_ref)** (3), **[genlib_get_con_x](https://linux.die.net/man/3/genlib_get_con_x)** (3), **[genlib_get_con_y](https://linux.die.net/man/3/genlib_get_con_y)** (3), **[genlib_get_ref_x](https://linux.die.net/man/3/genlib_get_ref_x)** (3).

## Referenced By

**[genlib_get_ins_x](https://linux.die.net/man/3/genlib_get_ins_x)** (3), **[genlib_get_ins_y](https://linux.die.net/man/3/genlib_get_ins_y)** (3)