---
title: "addht(3): create hash table - Linux man page"
source: "https://linux.die.net/man/3/addht"
---

# addht(3) - Linux man page

## Name

addht - create an hash table

## Synopsys

```
#include "mut.h"
ht ∗addht(len)
unsigned int len;
```

## Parameter

*len*

Number of entries in the hash table

## Description

**addht()** creates a new hash table in memory. *len* is an estimate of the maximum number of entries that the table will contain. This number may be automatically adjusted when using access functions by a dynamic reallocation, in order to warranty fast access time.

## Example

```
#include "mut.h"
ht ∗sigHtable(ptfig) /∗ h table suitable for signals ∗/
lofig_list ∗ptfig;
{
losig_list ∗ptsig = ptfig->LOSIG;
unsigned int i = 0;
```

**while (ptsig) {**

**i++;**

**ptsig = ptsig->NEXT;**

**}**

**return **addht** (i);**

**}**

## Error

**"∗∗∗ mbk error ∗∗∗ illegal addht :** *len* **is '0'"**

: The hash table size cannot be zero, guess why!

## See Also

**mbk** (1), **[delht](https://linux.die.net/man/3/delht)** (3), **[addhtitem](https://linux.die.net/man/3/addhtitem)** (3), **[gethtitem](https://linux.die.net/man/3/gethtitem)** (3), **[sethtitem](https://linux.die.net/man/3/sethtitem)** (3), **[delhtitem](https://linux.die.net/man/3/delhtitem)** (3), **[viewht](https://linux.die.net/man/3/viewht)** (3).