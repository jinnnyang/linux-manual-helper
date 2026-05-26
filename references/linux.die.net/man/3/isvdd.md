---
title: isvdd(3) - Linux man page
source: "https://linux.die.net/man/3/isvdd"
---

# isvdd(3) - Linux man page

## Name

isvdd -tells if a name contains the pattern defined by the user

## Synopsys

```
#include "mut.h"
char*  isvdd (s)
char ∗s;
```

## Parameter

*s*

Pointer to the string to be check as power high

## Description

**isvdd** searches an occurence of the string defined by the **[mbk_vdd](https://linux.die.net/man/1/mbk_vdd)** (1) environment variable in the string *s* . If this string is not set by the user, its default value is "vdd".

## Return Value

**isvdd** return **NULL** the pattern is not present If the pattern is found, a value different from **NULL** is returned.

## Example

```
#include "mut.h"
#include "mlo.h"
 find_a_vdd (f)
lofig_list *f;
{
locon_list *c;
losig_list *s;
```

**/* first check connectors */**

**for (c = f->LOCON; c; c = c->NEXT) {**

**if (isvdd(c->NAME))**

**return c->SIG;**

**if (isvdd(getsigname(c->SIG)))**

**return c->SIG;**

**}**

**/* then check internal signals */**

**for (s = f->LOSIG; s; s = s->NEXT)**

**if (s->TYPE == INTERNAL)**

**if (isvdd( **getsigname** (s)))**

**return s;**

**return NULL;**

**}**

## See Also

**mbk** (1), **[mbkenv](https://linux.die.net/man/3/mbkenv)** (3), **[instr](https://linux.die.net/man/3/instr)** (3), **[isvss](https://linux.die.net/man/3/isvss)** (3), **[mbk_vdd](https://linux.die.net/man/1/mbk_vdd)** (1), **[mbk_vss](https://linux.die.net/man/1/mbk_vss)** (1).

## Referenced By

**[isck](https://linux.die.net/man/3/isck)** (3), **[mbk_ck](https://linux.die.net/man/1/mbk_ck)** (1)