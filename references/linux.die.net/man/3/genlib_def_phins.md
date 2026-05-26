---
title: genlib_def_phins(3) - Linux man page
source: "https://linux.die.net/man/3/genlib_def_phins"
---

# genlib_def_phins(3) - Linux man page

## Name

GENLIB_DEF_PHINS - define a new reference instance

## Synopsys

```
#include <genlib.h>
void GENLIB_DEF_PHINS(instancename);
char ∗instancename;
```

## Parameters

*instancename*

Defines the instance called *instancename* as the new "reference instance"

## Description

**DEF_PHINS** define the new "reference instance", used as starting point in the relative placement functions of genlib. It's regarding the **abutment box** of the instance *instancename* that the next instance is going to be placed, if using the appropriate functions. Notice that the more recently placed instance becomes automaticaly the "reference instance", if **DEF_PHINS** isn't called.

## Errors

**"GENLIB_DEF_PHINS impossible : missing GENLIB_DEF_PHFIG"**

: No figure has been yet specified by a call to **DEF_PHFIG** . So it isn't possible to refer to an instance inside it. you must call **DEF_PHFIG** before any other layout action.

**"instance instancename doesn't exist in current figure"**
: The instance *instancename* hasn't currently been placed in the figure, so it's impossible do to any placement from it.

## Example

```
#include <genlib.h>
main()
{
```

**/∗ Create a figure to work on ∗/**

**GENLIB_DEF_PHFIG("cell");**

**/∗ Place an instance ∗/**

**GENLIB_PLACE("model","i1", NOSYM,0L,0L);**

**GENLIB_PLACE("model","i2", NOSYM,120L,40L);**

**GENLIB_DEF_PHINS("i1");**

**GENLIB_PLACE_TOP("model2", "i3", NOSYM);**

**GENLIB_DEF_AB(0, 0, 0, 0);**

**/∗ Save all that on disk ∗/**

**GENLIB_SAVE_PHFIG();**

**}**

## See Also

**[genlib](https://linux.die.net/man/1/genlib)** (1), **[genlib_place](https://linux.die.net/man/3/genlib_place)** (3), **[genlib_place_top](https://linux.die.net/man/3/genlib_place_top)** (3), **[genlib_place_right](https://linux.die.net/man/3/genlib_place_right)** (3), **[genlib_place_left](https://linux.die.net/man/3/genlib_place_left)** (3), **[genlib_place_bottom](https://linux.die.net/man/3/genlib_place_bottom)** (3), **[genlib_sc_place](https://linux.die.net/man/3/genlib_sc_place)** (3), **[genlib_sc_top](https://linux.die.net/man/3/genlib_sc_top)** (3), **[genlib_sc_right](https://linux.die.net/man/3/genlib_sc_right)** (3), **[genlib_sc_left](https://linux.die.net/man/3/genlib_sc_left)** (3), **[genlib_sc_bottom](https://linux.die.net/man/3/genlib_sc_bottom)** (3).