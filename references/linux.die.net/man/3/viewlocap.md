---
title: "viewlocap(3): elements of locap_list - Linux man page"
source: "https://linux.die.net/man/3/viewlocap"
---

# viewlocap(3) - Linux man page

## Name

viewlocap - display elements of a **locap_list**

## Synopsys

```
#include "mlo.h"

void viewlocap(ptcap)
locap_list ∗ptcap ;
```

## Parameter

*ptcap*

Pointer to the **locap** to be scaned

## Description

**viewlocap** scans all the primary elements of the **locap_list** loaded in ram, and displays a textual output of the data strcuture contents.  
Its use is mostly for debugging purposes, and educational ones, since the output is quite verbose, even if very easy to understand.

## Example

```
#include <stdio.h>
#include "mlo.h"

void view_cap(lofig_list ∗ptfig)
{
  locap_list ∗cap = NULL ;

 for(cap = ptfig -> LOCAP ; cap != NULL ; cap = cap -> NEXT)
```

**{**

**viewlocap(cap) ;**

**}**

**}**

## See Also

**mbk** (1), **[locap](https://linux.die.net/man/3/locap)** (3), **[viewlo](https://linux.die.net/man/3/viewlo)** (3), **[viewlofig](https://linux.die.net/man/3/viewlofig)** (3), **viewlocap** (3), **[viewlosig](https://linux.die.net/man/3/viewlosig)** (3), **[viewloinscon](https://linux.die.net/man/3/viewloinscon)** (3), **viewlofigcon** (3).