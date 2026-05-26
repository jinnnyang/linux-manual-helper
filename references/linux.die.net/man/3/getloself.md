---
title: "getloself(3): logical inductor - Linux man page"
source: "https://linux.die.net/man/3/getloself"
---

# getloself(3) - Linux man page

## Name

getloself - retrieve a logical inductor

## Synopsys

```
#include "mlo.h"

loself_list ∗getloself(ptfig,name)
lofig_list ∗ptfig ;
const char ∗name ;
```

## Parameters

*ptfig*

Pointer to the figure in which the inductor should be seeked

*name*

Instance name of the inductor

## Description

**getloself** looks in the list of inductors of the logical model pointed to by *ptfig* for a inductor identified by its instance *name* .

## Return Value

**getloself** returns a pointer to the given inductor.

## Errors

**"∗∗∗ mbk error ∗∗∗ getloself impossible : inductor** *name* **doesn't exist in figure** *ptfig -> NAME* **"**

: No inductor matches the name.

## Example

```
#include "mlo.h"

loself_list ∗exist(char ∗figname,char ∗selfname)
{
  return getloself(getlofig(figname,'A'),selfname) ;
}
```

## See Also

**mbk** (1), **[lofig](https://linux.die.net/man/3/lofig)** (3), **[loself](https://linux.die.net/man/3/loself)** (3), **[addloself](https://linux.die.net/man/3/addloself)** (3), **[delloself](https://linux.die.net/man/3/delloself)** (3).

## Referenced By

**[setloself](https://linux.die.net/man/3/setloself)** (3)