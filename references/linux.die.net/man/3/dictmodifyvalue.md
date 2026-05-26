---
title: "dictmodifyvalue(3): create/modify item - Linux man page"
source: "https://linux.die.net/man/3/dictmodifyvalue"
---

# dictmodifyvalue(3) - Linux man page

## Name

dictModifyValue - create/modify an item.

## Synopsis

```
#include <util/dict.h>

NEOERR *dictModifyValue(dictCtx dict, const char *id, dictNewValueCB new_cb,

                     dictUpdateValueCB update, void *rock);
```

## Arguments

dict - dictionary to add pair to.  
id - identifier of value  
new - function to call to create new value (may be NULL)  
update - function to call to modify value (if NULL, the old  
value is freed, and <new> is used)  
rock - context to pass to <new> or <update>.

## Description

Finds <id>'s value and calls <update>. If <id> is not in <dict>, calls <new> to obtain a new value.

MT-Level: Safe if <dict> thread-safe.

## Return Value

None.

## See Also

***[dictdestroy](https://linux.die.net/man/3/dictdestroy)** (3)* , ***[dictcleanup](https://linux.die.net/man/3/dictcleanup)** (3)* , ***[dictreleaselock](https://linux.die.net/man/3/dictreleaselock)** (3)* , ***[dictremove](https://linux.die.net/man/3/dictremove)** (3)* , ***[dictnext](https://linux.die.net/man/3/dictnext)** (3)* , ***[dictcreate](https://linux.die.net/man/3/dictcreate)** (3)* , ***[dictsetvalue](https://linux.die.net/man/3/dictsetvalue)** (3)* , ***dictModifyValue** (3)* , **dictSearch**

## Referenced By

**[dictsearch](https://linux.die.net/man/3/dictsearch)** (3)