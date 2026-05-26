---
title: "cgisettype(3): Specify result type - Linux man page"
source: "https://linux.die.net/man/3/cgisettype"
---

# cgisettype(3) - Linux man page

## Name

cgiSetType - Specify the result type

## Synopsys

```
#include <cgi.h>
int cgiSetType (char *type);
```

## Description

This routine sets the result type to *type* . This routine may be used optional. Default is "text/html". It will be used by ***[cgiheader](https://linux.die.net/man/3/cgiheader)** (3)* .

## Return Value

On success 1 is returned, otherwise 0.

## Author

This CGI library is written by Martin Schulze <[joey@infodrom.north.de](mailto:joey@infodrom.north.de)>. If you have additions or improvements please get in touch with him.

## See Also

***[cgiheader](https://linux.die.net/man/3/cgiheader)** (3)* , ***[cgisetheader](https://linux.die.net/man/3/cgisetheader)** (3)* , ***[cgiinit](https://linux.die.net/man/3/cgiinit)** (3)* .

## Referenced By

**[cgi](https://linux.die.net/man/5/cgi)** (5), **[cgifree](https://linux.die.net/man/3/cgifree)** (3)