---
title: "cgigetvalue(3): Return value of CGI variable - Linux man page"
source: "https://linux.die.net/man/3/cgigetvalue"
---

# cgigetvalue(3) - Linux man page

## Name

cgiGetValue - Return the value of a CGI variable

## Synopsys

```
#include <cgi.h>
char *cgiGetValue (s_cgi *parms, const char *name);
```

## Description

This routine returns a pointer to the value of a cgi variable. Encoded characters (%nn) are already decoded. One must not free the pointer.

If **multiple** fields are used (i.e. a variable that may contain several values) the value returned contains all these values concatenated together with a newline character as separator.

## Return Value

On success a pointer to a string is returned. If the variable wasn't transmitted through CGI or was empty NULL is returned.

## Author

This CGI library is written by Martin Schulze <[joey@infodrom.north.de](mailto:joey@infodrom.north.de)>. If you have additions or improvements please get in touch with him.

## See Also

***[cgigetvariables](https://linux.die.net/man/3/cgigetvariables)** (3)* , ***[cgigetcookie](https://linux.die.net/man/3/cgigetcookie)** (3)* , ***[cgigetcookies](https://linux.die.net/man/3/cgigetcookies)** (3)* , ***[cgidebug](https://linux.die.net/man/3/cgidebug)** (3)* , ***[cgiheader](https://linux.die.net/man/3/cgiheader)** (3)* , ***[cgiinit](https://linux.die.net/man/3/cgiinit)** (3)* .

## Referenced By

**[cgi](https://linux.die.net/man/5/cgi)** (5), **[cgifree](https://linux.die.net/man/3/cgifree)** (3)