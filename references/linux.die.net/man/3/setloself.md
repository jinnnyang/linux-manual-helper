---
title: setloself(3) - Linux man page
source: "https://linux.die.net/man/3/setloself"
---

# setloself(3) - Linux man page

## Name

setloself - set the inductance value of a logical inductor

## Synopsys

```
#include "mlo.h"

void setloself(ptfig,name,newself)
lofig_list ∗ptfig ;
const char ∗name ;
double newself ;
```

## Parameters

*ptfig*

Pointer to the figure in which the inductor should be seeked

*name*

Instance name of the inductor

*newself*

New inductance value

## Description

**setloself** looks in the list of inductors of the logical model pointed to by *ptfig* for a inductor identified by its instance *name* and set the SELF field to the newself value.

## Return Value

None

## Errors

**"∗∗∗ mbk error ∗∗∗ setloself impossible : inductor** *name* **doesn't exist in figure** *ptfig -> NAME* **"**

: No inductor matches the name.

## Example

```
#include "mlo.h"

void set_loself_value(char ∗figname,char ∗selfname,double newself)
{
  setloself(getlofig(figname,'A'),selfname,newself) ;
}
```

## See Also

**mbk** (1), **[lofig](https://linux.die.net/man/3/lofig)** (3), **[loself](https://linux.die.net/man/3/loself)** (3), **[addloself](https://linux.die.net/man/3/addloself)** (3), **[getloself](https://linux.die.net/man/3/getloself)** (3), **[delloself](https://linux.die.net/man/3/delloself)** (3).