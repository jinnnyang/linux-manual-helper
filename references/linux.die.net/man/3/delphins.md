---
title: "delphins(3): delete physical instance - Linux man page"
source: "https://linux.die.net/man/3/delphins"
---

# delphins(3) - Linux man page

## Name

delphins - delete a physical instance

## Synopsys

```
#include "mph.h"
int delphins(ptfig, insname)
phfig_list ∗ptfig;
char ∗insname;
```

## Parameters

*ptfig*

Pointer to the figure in which the instance should be deleted

*insname*

Name of the instance to be deleted.

## Description

**delphins** delete the instance called *insname* in the figure pointed to by *ptfig* . This instance is warrantied to be unique, because its name is an identifier at the given hierarchical level. The list consistency is maintainded, and the space freed.

## Return Value

**delphins** returns **1** if the instance has been deleted, **0** if no such instance exists in the list.

## Example

```
#include "mph.h"
char ∗was_existing(ptfig, insname)
phfig_list ∗ptfig;
char ∗insname;
{
   return delphins(ptfig, insname) ? "you just killed it!"
```

**: "wasn't here anyway";**

**}**

## See Also

**mbk** (1), **[phfig](https://linux.die.net/man/3/phfig)** (3), **[phins](https://linux.die.net/man/3/phins)** (3), **[addphins](https://linux.die.net/man/3/addphins)** (3), **[getphins](https://linux.die.net/man/3/getphins)** (3).