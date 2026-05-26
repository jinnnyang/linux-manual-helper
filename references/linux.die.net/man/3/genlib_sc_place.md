---
title: genlib_sc_place(3) - Linux man page
source: "https://linux.die.net/man/3/genlib_sc_place"
---

# genlib_sc_place(3) - Linux man page

## Name

GENLIB_SC_PLACE - place an instance in the current figure at absolute coordinates

## Synopsys

```
#include <genlib.h>
void GENLIB_SC_PLACE(insname, symetry, x, y)
char ∗insname;
char symetry;
long x,y;
```

## Parameters

*insname*

Name to be given to the instance on the model

*symetry*

Geometrical operation to be performed on the instance before beeing placed

*x, y*

Coordinates of the lower left corner of the abutment box of the model in the current figure

## Description

*SC_PLACE* add an instance in the current cell. The bottom left corner of the instance is placed, after beeing symetrized and/or rotated, at *(x, y)* coordinates. The placement takes place only if the netlist is up to day, because the model of the instance is seeked there, in order to ensure consistency. The placed instance becomes the new "reference instance", used in the relative placement functions.  
The *symetry* argument can take eight legal values :

**NOSYM**

no geometrical operation is performed

**SYM_Y**

Y becomes -Y, that means toward X axe symetry

**SYM_X**

X becomes -X, that means toward Y axe symetry

**SYMXY**

X becomes -X, Y becomes -Y

**ROT_P**

a positive 90 degrees rotation take place

**ROT_M**

a negative 90 degrees rotation take place

**SY_RP**

Y becomes -Y, and then a positive 90 degrees rotation take place

**SY_RM**

Y becomes -Y, and then a negative 90 degrees rotation take place

## Errors

**"GENLIB_SC_PLACE impossible : missing GENLIB_DEF_PHFIG"**

: No figure has been yet specified by a call to **DEF_PHFIG** . So it isn't possible to place an instance inside it. you must call **DEF_PHFIG** before any other layout action.

**"GENLIB_SC_PLACE impossible : missing GENLIB_DEF_LOFIG"**
: The current netlist figure is not define, so **SC_PLACE** doesn't know where to pick up the model. A **DEF_LOFIG** or a **DEF_PHSC** is to be performed to avoid this error.

**"GENLIB_SC_PLACE impossible : no logical instance insname"**
: The instance *insname* does not exist in the netlist representation of the cell. It may lead us to believe that there is a consistency problem between the two representation of this cell.

**"illegal addphins : transformation is x in insname"**
: The *symetry* parameter is not one of the define given, but has the integer value **x** .

## Example

```
#include <genlib.h>
main()
{
```

**/∗ Create a figure to work on ∗/**

**GENLIB_DEF_PHSC("cell");**

**/∗ Place two instances ∗/**

**GENLIB_SC_PLACE("ins1", NOSYM, 0L, 0L);**

**GENLIB_SC_PLACE("ins2", NOSYM, 80L, 100L);**

**/∗ Save all that on disk ∗/**

**GENLIB_SAVE_PHSC();**

**}**

## See Also

**[genlib](https://linux.die.net/man/1/genlib)** (1), **[genlib_def_phsc](https://linux.die.net/man/3/genlib_def_phsc)** (3), **[genlib_save_phsc](https://linux.die.net/man/3/genlib_save_phsc)** (3), **[genlib_sc_top](https://linux.die.net/man/3/genlib_sc_top)** (3), **[genlib_sc_bottom](https://linux.die.net/man/3/genlib_sc_bottom)** (3), **[genlib_sc_left](https://linux.die.net/man/3/genlib_sc_left)** (3), **[genlib_sc_right](https://linux.die.net/man/3/genlib_sc_right)** (3), **[genlib_def_phins](https://linux.die.net/man/3/genlib_def_phins)** (3), **[genlib_flatten_phfig](https://linux.die.net/man/3/genlib_flatten_phfig)** (3), **[genlib_flatten_all_phins](https://linux.die.net/man/3/genlib_flatten_all_phins)** (3), **[genlib_loins](https://linux.die.net/man/3/genlib_loins)** (3).