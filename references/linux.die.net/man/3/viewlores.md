---
title: "viewlores(3): elements of lores_list - Linux man page"
source: "https://linux.die.net/man/3/viewlores"
---

# viewlores(3) - Linux man page

## Name

viewlores - display elements of a **lores_list**

## Synopsys

```
#include "mlo.h"

void viewlores(ptres)
lores_list ∗ptres ;
```

## Parameter

*ptres*

Pointer to the **lores** to be scaned

## Description

**viewlores** scans all the primary elements of the **lores_list** loaded in ram, and displays a textual output of the data strcuture contents.  
Its use is mostly for debugging purposes, and educational ones, since the output is quite verbose, even if very easy to understand.

## Example

```
#include <stdio.h>
#include "mlo.h"

void view_res(lofig_list ∗ptfig)
{
  lores_list ∗res = NULL ;

 for(res = ptfig -> LORES ; res != NULL ; res = res -> NEXT)
```

**{**

**viewlores(res) ;**

**}**

**}**

## See Also

**mbk** (1), **[lores](https://linux.die.net/man/3/lores)** (3), **[viewlo](https://linux.die.net/man/3/viewlo)** (3), **[viewlofig](https://linux.die.net/man/3/viewlofig)** (3), **viewlores** (3), **[viewlosig](https://linux.die.net/man/3/viewlosig)** (3), **[viewloinscon](https://linux.die.net/man/3/viewloinscon)** (3), **viewlofigcon** (3).