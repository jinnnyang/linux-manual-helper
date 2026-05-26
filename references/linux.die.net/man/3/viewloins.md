---
title: "viewloins(3): elements of loins_list - Linux man page"
source: "https://linux.die.net/man/3/viewloins"
---

# viewloins(3) - Linux man page

## Name

viewloins - display elements of a **loins_list**

## Synopsys

```
#include "mlo.h"
void viewloins(pt)
loins_list ∗pt;
```

## Parameter

*pt*

Pointer to the **loins** to be scaned

## Description

**viewloins** scans all the primary elements of the **loins_list** pointed to by *pt* , and displays a textual output of the data strcuture contents. The *LOCON* field is scaned, and its contents displayed.  
Its use is mostly for debugging purposes, and educational ones, since the output is quite verbose, even if very easy to understand.

## Example

```
#include <stdio.h>
#include "mlo.h"
void view_ins(ptfig)
lofig_list ∗ptfig;
{
loins_list ∗ins;
```

**for (ins = ptfig->LOINS; ins; ins = ins->NEXT)**

**viewloins(ins);**

**}**

## See Also

**mbk** (1), **[loins](https://linux.die.net/man/3/loins)** (3), **[viewlo](https://linux.die.net/man/3/viewlo)** (3), **[viewlofig](https://linux.die.net/man/3/viewlofig)** (3), **[viewlotrs](https://linux.die.net/man/3/viewlotrs)** (3), **[viewlosig](https://linux.die.net/man/3/viewlosig)** (3), **[viewloinscon](https://linux.die.net/man/3/viewloinscon)** (3), **[viewloinscon](https://linux.die.net/man/3/viewloinscon)** (3).