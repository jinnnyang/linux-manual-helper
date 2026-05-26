---
title: "delht(3): removes hash table - Linux man page"
source: "https://linux.die.net/man/3/delht"
---

# delht(3) - Linux man page

## Name

delht - removes an hash table

## Synopsys

```
#include "mut.h"
void delht(table)
ht ∗table;
```

## Parameter

*table*

Hash table pointer

## Description

**delht()** removes the hash table pointed to by *table* from memory.

## Example

```
#include "mut.h"
 checksigname (p)
lofig_list ∗p;
{
ht ∗h;
int i;
char ∗amatla;
```

**for (i = 0, ptsig = p->LOSIG; ptsig; i++, ptsig = ptsig->NEXT);**

**h = **addht** (i);**

**for (ptcon = p->LOCON; ptcon; ptcon = ptcon->NEXT)**

**addhtitem(h, ptcon->NAME, 0);**

**for (ptsig = p->LOSIG; ptsig; ptsig = ptsig->NEXT) {**

**if (ptsig->TYPE == INTERNAL) {**

**amatla = getsigname(ptsig);**

**if (!sethtitem(h, amatla, 0)) {**

**printf("N %s;\n", amatla);**

**}**

**}**

**}**

****delht** (h);**

**}**

## See Also

**mbk** (1), **[addht](https://linux.die.net/man/3/addht)** (3), **[addhtitem](https://linux.die.net/man/3/addhtitem)** (3), **[gethtitem](https://linux.die.net/man/3/gethtitem)** (3), **[delhtitem](https://linux.die.net/man/3/delhtitem)** (3), **[viewht](https://linux.die.net/man/3/viewht)** (3).

## Referenced By

**[sethtitem](https://linux.die.net/man/3/sethtitem)** (3)