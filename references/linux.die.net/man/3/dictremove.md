---
title: "dictremove(3): remove item from dictionary - Linux man page"
source: "https://linux.die.net/man/3/dictremove"
---

# dictremove(3) - Linux man page

## Name

dictRemove - remove item from dictionary.

## Synopsis

```
#include <util/dict.h>

BOOL dictRemove(dictCtx dict, const char *id);
```

## Arguments

dict - dictionary to search in.  
id - identifier of item to remove.

## Description

Removes item identified by <id> from <dict>.

MT-Level: Safe if <dict> thread-safe.

## Return Value

None.

## See Also

***[dictdestroy](https://linux.die.net/man/3/dictdestroy)** (3)* , ***[dictcleanup](https://linux.die.net/man/3/dictcleanup)** (3)* , ***[dictreleaselock](https://linux.die.net/man/3/dictreleaselock)** (3)* , ***dictRemove** (3)* , ***[dictnext](https://linux.die.net/man/3/dictnext)** (3)* , ***[dictcreate](https://linux.die.net/man/3/dictcreate)** (3)* , ***[dictsetvalue](https://linux.die.net/man/3/dictsetvalue)** (3)* , ***[dictmodifyvalue](https://linux.die.net/man/3/dictmodifyvalue)** (3)* , **dictSearch**

## Referenced By

**[dictsearch](https://linux.die.net/man/3/dictsearch)** (3)