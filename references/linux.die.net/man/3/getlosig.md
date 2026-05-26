---
title: "getlosig(3): logical signal - Linux man page"
source: "https://linux.die.net/man/3/getlosig"
---

# getlosig(3) - Linux man page

## Name

getlosig - retrieve a logical signal

## Synopsys

```
#include "mlo.h"
losig_list ∗getlosig(ptfig, index)
lofig_list ∗ptfig;
long index;
```

## Parameters

*ptfig*

Pointer to the figure in which the signal should be seeked

*index*

Index of the signal

## Description

**getlosig** looks in the list of signals of the logical model pointed to by *ptfig* for a signal identified by its *index* . This signal is unique, since the *index* is the signal identifier.

## Return Value

**getlosig** returns a pointer to the signal that matches the *index* .

## Errors

**"∗∗∗ mbk error ∗∗∗ illegal getlosig signal** *index* **doesn't exist in figure** *ptfig->NAME* **"**

: No signal has *index* as *INDEX* in the figure.

## Example

```
#include "mlo.h"
losig_list ∗get_sig_by_name(figname, index)
char ∗figname;
long index;
{
   return getlosig(getlofig(figname), index);
}
```

## See Also

**mbk** (1), **[lofig](https://linux.die.net/man/3/lofig)** (3), **[losig](https://linux.die.net/man/3/losig)** (3), **[addlosig](https://linux.die.net/man/3/addlosig)** (3), **[dellosig](https://linux.die.net/man/3/dellosig)** (3).