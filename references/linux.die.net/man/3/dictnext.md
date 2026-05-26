---
title: dictnext(3) - Linux man page
source: "https://linux.die.net/man/3/dictnext"
---

# dictnext(3) - Linux man page

## Name

dictNext - search for next value in dictionary.

## Synopsis

```
#include <util/dict.h>

void *dictNext(dictCtx dict, char **id, void **plock);
```

## Arguments

dict - dictionary to iterate over.  
id - pointer to identifier of last item found, or  
pointer to NULL to retrieve first.  
plock - place for value lock (or NULL).

## Description

Can be used to iterate through values in the dictionary. The order is the order of the hash of the ids, which isn't usefully externally. Will return the value if found, or NULL if not. If <plock> is non-NULL, then the lock returned in <plock> will be associated with the returned value. Until this lock is passed to dictReleaseLock(), the value will not be passed to the dictCleanupFunc callback (see dictCleanup()).

MT-Level: Safe if <dict> thread-safe.

## Return Value

plock - set to value lock.  
id - pointer to id of found value

## See Also

***[dictdestroy](https://linux.die.net/man/3/dictdestroy)** (3)* , ***[dictcleanup](https://linux.die.net/man/3/dictcleanup)** (3)* , ***[dictreleaselock](https://linux.die.net/man/3/dictreleaselock)** (3)* , ***[dictremove](https://linux.die.net/man/3/dictremove)** (3)* , ***dictNext** (3)* , ***[dictcreate](https://linux.die.net/man/3/dictcreate)** (3)* , ***[dictsetvalue](https://linux.die.net/man/3/dictsetvalue)** (3)* , ***[dictmodifyvalue](https://linux.die.net/man/3/dictmodifyvalue)** (3)* , **dictSearch**

## Referenced By

**[dictsearch](https://linux.die.net/man/3/dictsearch)** (3)