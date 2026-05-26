---
title: genlib_get_con_y(3) - Linux man page
source: "https://linux.die.net/man/3/genlib_get_con_y"
---

# genlib_get_con_y(3) - Linux man page

## Name

GENLIB_GET_CON_Y - retrieve the x coordinate of an instance connector

## Synopsys

```
long GENLIB_GET_CON_Y(insname, conname, index)
char ∗insname, ∗conname;
long index;
```

## Parameters

*insname*

Name of the instance in the which the connector is to be searched for

*conname*

Name of the connector

*index*

Connector index

## Description

**GET_CON_Y** looks for the connector, *conname* , in the instance called *insname* . Then it computes its absolute coordinates in the figure, and gives back the y coordinate.

## Return Value

The function returns a long int beeing the y position of the connector in the current figure

## Errors

**"GENLIB_GET_CON_Y impossible : missing GENLIB_DEF_PHFIG"**

: No figure has been yet specified by a call to **DEF_PHFIG** . So it isn't possible to place a connector inside it. you must call **DEF_PHFIG** before any other layout action.

**"illegal getphins : instance called** *insname* **does not exist"**
: No instance called *insname* exists in the current figure.

**"illegal getphcon : connectors** *conname* **, index** *index* **does not exist"**
: No connector called *conname* exists in the model of the instance *insname* .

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

**/∗ Get a connector ∗/**

**y = GENLIB_GET_CON_Y("r1", "a", 1);**

**.**

**.**

**GENLIB_PHVIA(x, y, CONT_VIA);**

**/∗ Save that on disk ∗/**

**GENLIB_SAVE_PHFIG();**

**}**

## See Also

**[genlib](https://linux.die.net/man/1/genlib)** (1), **[genlib_def_phfig](https://linux.die.net/man/3/genlib_def_phfig)** (3), **[genlib_save_phfig](https://linux.die.net/man/3/genlib_save_phfig)** (3), **[genlib_phcon](https://linux.die.net/man/3/genlib_phcon)** (3), **[genlib_phseg](https://linux.die.net/man/3/genlib_phseg)** (3), **[genlib_copy_up_con](https://linux.die.net/man/3/genlib_copy_up_con)** (3), **[genlib_copy_up_all_con](https://linux.die.net/man/3/genlib_copy_up_all_con)** (3), **[genlib_get_con_x](https://linux.die.net/man/3/genlib_get_con_x)** (3), **[genlib_get_ref_x](https://linux.die.net/man/3/genlib_get_ref_x)** (3), **[genlib_get_ref_y](https://linux.die.net/man/3/genlib_get_ref_y)** (3).

## Referenced By

**[genlib_get_ins_x](https://linux.die.net/man/3/genlib_get_ins_x)** (3), **[genlib_get_ins_y](https://linux.die.net/man/3/genlib_get_ins_y)** (3)