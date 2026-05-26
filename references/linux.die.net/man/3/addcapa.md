---
title: "addcapa(3): add capacitance to signal - Linux man page"
source: "https://linux.die.net/man/3/addcapa"
---

# addcapa(3) - Linux man page

## Name

addcapa - add a capacitance to a signal

## Synopsys

```
#include "mlo.h"
void addcapa(ptsig, ctot)
losig_list ∗ptsig;
float ctot;
```

## Parameters

*ptfig*

Pointer to the signal in which the capacitance should be added

*ctot*

Total capacitance

## Description

**addcapa** add the *capa* value to *ptsig->CAPA* .

## Example

```
#include "mlo.h"
void more_capa(pt, i, c)
lofig_list ∗pt;
long i;
float c;
{
```

**addcapa(getlosig(pt, i), c);**

**}**

## See Also

**mbk** (1), **[losig](https://linux.die.net/man/3/losig)** (3).