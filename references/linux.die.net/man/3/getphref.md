---
title: "getphref(3): physical reference - Linux man page"
source: "https://linux.die.net/man/3/getphref"
---

# getphref(3) - Linux man page

## Name

getphref - retrieve a physical reference

## Synopsys

```
#include "mph.h"
phref_list ∗getphref(ptfig, refname)
phfig_list ∗ptfig;
char ∗refname;
```

## Parameters

*ptfig*

Pointer to the figure in which the reference should be seeked

*refname*

Name of the reference

## Description

**getphref** looks in the list of references of the physical model pointed to by *ptfig* for a reference identified by its *refname* .

## Return Value

**getphref** returns a pointer to the reference that matches the *refname* .

## Error

**"∗∗∗ mbk error ∗∗∗ illegal getphref reference** *refname* **doesn't exist in figure** *ptfig->NAME* **"**

: No reference is called *refname* in the figure.

## Example

```
#include "mph.h"
phref_list ∗exist(figname, refname)
char ∗figname, ∗refname;
{
   return getphref(getphfig(figname), refname);
}
```

## See Also

**mbk** (1), **[phfig](https://linux.die.net/man/3/phfig)** (3), **[phref](https://linux.die.net/man/3/phref)** (3), **[addphref](https://linux.die.net/man/3/addphref)** (3), **[delphref](https://linux.die.net/man/3/delphref)** (3).