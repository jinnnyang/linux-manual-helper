---
title: cgidebug(3) - Linux man page
source: "https://linux.die.net/man/3/cgidebug"
---

# cgidebug(3) - Linux man page

## Name

cgiDebug - Set the debug level for CGI programming

## Synopsys

```
#include <cgi.h>
void cgiDebug (int level, int where);
```

## Description

This routine controls debugging for the cgi library. At the moment only level 0 (default, no debugging) and 1 (debugging enabled) are supported. The second argument *where* specifies if debug output should be written to stdout using *HTML (1)* or to stderr as plain text (0, default).

This shoud be the first one called from the CGI library.

## Return Value

**cgiDebug** () does not return a value.

## Author

This CGi library is written by Martin Schulze <[joey@infodrom.north.de](mailto:joey@infodrom.north.de)>. If you have additions or improvements please get in touch with him.

## See Also

***[cgiinit](https://linux.die.net/man/3/cgiinit)** (3)* , ***[cgiheader](https://linux.die.net/man/3/cgiheader)** (3)* , ***[cgigetvalue](https://linux.die.net/man/3/cgigetvalue)** (3)* .

## Referenced By

**[cgi](https://linux.die.net/man/5/cgi)** (5), **[cgifree](https://linux.die.net/man/3/cgifree)** (3), **[cgigetcookie](https://linux.die.net/man/3/cgigetcookie)** (3), **[cgigetcookies](https://linux.die.net/man/3/cgigetcookies)** (3), **[cgigetvariables](https://linux.die.net/man/3/cgigetvariables)** (3)