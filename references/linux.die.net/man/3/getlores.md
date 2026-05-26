---
title: "getlores(3): logical resistor - Linux man page"
source: "https://linux.die.net/man/3/getlores"
---

# getlores(3) - Linux man page

## Name

getlores - retrieve a logical resistor

## Synopsys

```
#include "mlo.h"

lores_list ∗getlores(ptfig,name)
lofig_list ∗ptfig ;
const char ∗name ;
```

## Parameters

*ptfig*

Pointer to the figure in which the resistor should be seeked

*name*

Instance name of the resistor

## Description

**getlores** looks in the list of resistors of the logical model pointed to by *ptfig* for a resistor identified by its instance *name* .

## Return Value

**getlores** returns a pointer to the given resistor.

## Errors

**"∗∗∗ mbk error ∗∗∗ getlores impossible : resistor** *name* **doesn't exist in figure** *ptfig -> NAME* **"**

: No resistor matches the name.

## Example

```
#include "mlo.h"

lores_list ∗exist(char ∗figname,char ∗resname)
{
  return getlores(getlofig(figname,'A'),resname) ;
}
```

## See Also

**mbk** (1), **[lofig](https://linux.die.net/man/3/lofig)** (3), **[lores](https://linux.die.net/man/3/lores)** (3), **[addlores](https://linux.die.net/man/3/addlores)** (3), **[dellores](https://linux.die.net/man/3/dellores)** (3).

## Referenced By

**[setlores](https://linux.die.net/man/3/setlores)** (3)