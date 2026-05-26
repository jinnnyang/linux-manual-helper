---
title: "cgifreelist(3): Frees memory used by list - Linux man page"
source: "https://linux.die.net/man/3/cgifreelist"
---

# cgifreelist(3) - Linux man page

## Name

cgiFreeList - Frees memory used by a list

## Synopsys

```
#include <cgi.h>
void cgiFreeList (char **list);
```

## Description

A zero terminated list of characters is returned by the routines ***[cgigetvariables](https://linux.die.net/man/3/cgigetvariables)** (3)* and ***[cgigetcookies](https://linux.die.net/man/3/cgigetcookies)** (3)* . This routine frees memory allocated by these routines.

## Author

This CGI library is written by Martin Schulze <[joey@infodrom.north.de](mailto:joey@infodrom.north.de)>. If you have additions or improvements please get in touch with him.

## See Also

***[cgigetvariables](https://linux.die.net/man/3/cgigetvariables)** (3)* , ***[cgigetcookies](https://linux.die.net/man/3/cgigetcookies)** (3)* .