---
title: "viewlosig(3): elements of losig_list - Linux man page"
source: "https://linux.die.net/man/3/viewlosig"
---

# viewlosig(3) - Linux man page

## Name

viewlosig - display elements of a **losig_list**

## Synopsys

```
#include "mlo.h"
void viewlosig(ptsig)
losig_list ∗ptsig;
```

## Parameter

*ptsig*

Pointer to the **losig** to be scaned

## Description

**viewlosig** scans all the primary elements of the **losig_list** loaded in ram, and displays a textual output of the data strcuture contents.  
Its use is mostly for debugging purposes, and educational ones, since the output is quite verbose, even if very easy to understand.

## Example

```
#include <stdio.h>
#include "mlo.h"
void view_sig(ptfig)
lofig_list ∗ptfig;
{
losig_list ∗sig;
```

**for (sig = ptfig->LOSIG; sig; sig = sig->NEXT)**

**viewlosig(sig);**

**}**

## See Also

**mbk** (1), **[losig](https://linux.die.net/man/3/losig)** (3), **[viewlo](https://linux.die.net/man/3/viewlo)** (3), **[viewlofig](https://linux.die.net/man/3/viewlofig)** (3), **[viewlotrs](https://linux.die.net/man/3/viewlotrs)** (3), **viewlosig** (3), **[viewloinscon](https://linux.die.net/man/3/viewloinscon)** (3), **viewlofigcon** (3).

## Referenced By

**[viewlocap](https://linux.die.net/man/3/viewlocap)** (3), **[viewloins](https://linux.die.net/man/3/viewloins)** (3), **[viewlores](https://linux.die.net/man/3/viewlores)** (3), **[viewloself](https://linux.die.net/man/3/viewloself)** (3)