---
title: setlores(3) - Linux man page
source: "https://linux.die.net/man/3/setlores"
---

# setlores(3) - Linux man page

## Name

setlores - set the resistance value of a logical resistor

## Synopsys

```
#include "mlo.h"

void setlores(ptfig,name,newresi)
lofig_list ∗ptfig ;
const char ∗name ;
double newresi ;
```

## Parameters

*ptfig*

Pointer to the figure in which the resistor should be seeked

*name*

Instance name of the resistor

*newresi*

New resistance value

## Description

**setlores** looks in the list of resistors of the logical model pointed to by *ptfig* for a resistor identified by its instance *name* and set the RESI field to the newresi value.

## Return Value

None

## Errors

**"∗∗∗ mbk error ∗∗∗ setlores impossible : resistor** *name* **doesn't exist in figure** *ptfig -> NAME* **"**

: No resistor matches the name.

## Example

```
#include "mlo.h"

void set_lores_value(char ∗figname,char ∗resname,double newresi)
{
  setlores(getlofig(figname,'A'),resname,newresi) ;
}
```

## See Also

**mbk** (1), **[lofig](https://linux.die.net/man/3/lofig)** (3), **[lores](https://linux.die.net/man/3/lores)** (3), **[addlores](https://linux.die.net/man/3/addlores)** (3), **[getlores](https://linux.die.net/man/3/getlores)** (3), **[dellores](https://linux.die.net/man/3/dellores)** (3).