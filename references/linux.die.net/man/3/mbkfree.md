---
title: "mbkfree(3): mbk memory allocator - Linux man page"
source: "https://linux.die.net/man/3/mbkfree"
---

# mbkfree(3) - Linux man page

## Name

mbkfree - mbk memory allocator

## Synopsys

```
#include "mut.h"
void  mbkfree (p)
void ∗p;
```

## Parameter

*p*

Pointer to be given back to the system

## Description

**mbkfree** frees a pointer. It is now a day just an encapsulation of the system **free** function, but may evolve to a special allocator in the future. Its use is strongly encouraged.

## Example

```
#include "mut.h"
#include "mlo.h"
void free_con(pt)
lofig_list ∗pt;
{
locon_list ∗c = pt->LOCON, ∗next;
```

**while (c) {**

**next = c->NEXT;**

**mbkfree((void ∗)c);**

**c = next;**

**}**

**pt->LOCON = NULL;**

**}**

## See Also

**mbk** (1), **[mbkalloc](https://linux.die.net/man/3/mbkalloc)** (3).

## Referenced By

**[mbkrealloc](https://linux.die.net/man/3/mbkrealloc)** (3)