---
title: sortlosig(3) - Linux man page
source: "https://linux.die.net/man/3/sortlosig"
---

# sortlosig(3) - Linux man page

## Name

sortlosig - sort the logical signals of a figure by name

## Synopsys

```
#include "mlo.h"
void sortlosig(signals)
losig_list ∗∗signals;
```

## Parameters

*∗∗signals*

Pointer to the head of the list of signals that is to be sorted

## Description

**sortlosig** sorts the list of signals pointed to by *signals* . The signals are sorted by names, but since names are not the signals identifier, the **[getsigname](https://linux.die.net/man/3/getsigname)** (3) routine is called to retrieve a signal name.  
The standart **[qsort](https://linux.die.net/man/3/qsort)** (3) function library is called for sorting. Therefore, a table the number of signal wide is created, requiring a lot of memory with big circuits. Also, even if **[qsort](https://linux.die.net/man/3/qsort)** (3) runs in n log n time, **[getsigname](https://linux.die.net/man/3/getsigname)** (3) is called twice, and the natural comparison function once, and this is quite time consuming with big circuits. It is recommended to use this function only if needed.

## Example

```
#include "mlo.h"
void savesorted(figname)
char ∗figname;
{
lofig_list ∗figure = getlosig(figname, 'A');
  sortlocon(&figure->LOCON);
  sortlosig(&figure->LOSIG);
  savelofig(figure);
}
```

## See Also

**mbk** (1), **[losig](https://linux.die.net/man/3/losig)** (3), **[addlosig](https://linux.die.net/man/3/addlosig)** (3), **[dellosig](https://linux.die.net/man/3/dellosig)** (3), **[getsigname](https://linux.die.net/man/3/getsigname)** (3), **[sortlocon](https://linux.die.net/man/3/sortlocon)** (3), **[qsort](https://linux.die.net/man/3/qsort)** (3).