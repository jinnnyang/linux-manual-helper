---
title: "cgiinit(3): Initializes CGI library - Linux man page"
source: "https://linux.die.net/man/3/cgiinit"
---

# cgiinit(3) - Linux man page

## Name

cgiInit - Initializes CGI library

## Synopsys

```
#include <cgi.h>
s_cgi *cgiInit ();
```

## Description

This routine initializes the CGI routines. Mainly it reads in and decodes CGI data for later processing. If the program is not called via CGI interface the user is prompted to type in CGI variable bindings via stdin - just like CGI.pm does. There is no limit in the number of variable bindings.

If HTTP Cookies are used (through the variable HTTP_COOKIE) this routine will parse them as well and assign them to internal variables. There is no limit in the number of cookies.

To set a cookie you'll have to use the ***[cgisetheader](https://linux.die.net/man/3/cgisetheader)** (3)* routine. Some clients allow 4kB of Cookies while others only allow short ones. Some clients may also allow only 200 Cookies for a certain domain/path pair.

This routine normally is the first or second. Only **cgiDebug** () may be called before. If debugging is enabled this routine produces some additional output.

## Return Value

On success a set of CGI variable bindings is returned that is needed for later processing. If an error occurs NULL is returned.

## Author

This CGI library is written by Martin Schulze <[joey@infodrom.north.de](mailto:joey@infodrom.north.de)>. If you have additions or improvements please get in touch with him.

## See Also

***[cgidebug](https://linux.die.net/man/3/cgidebug)** (3)* , ***[cgisettype](https://linux.die.net/man/3/cgisettype)** (3)* , ***[cgisetheader](https://linux.die.net/man/3/cgisetheader)** (3)* , ***[cgiheader](https://linux.die.net/man/3/cgiheader)** (3)* , ***[cgigetvalue](https://linux.die.net/man/3/cgigetvalue)** (3)* , ***[cgigetvariables](https://linux.die.net/man/3/cgigetvariables)** (3) **[cgigetcookie](https://linux.die.net/man/3/cgigetcookie)** (3)* , ***[cgigetcookies](https://linux.die.net/man/3/cgigetcookies)** (3)* .

## Referenced By

**[cgifree](https://linux.die.net/man/3/cgifree)** (3), **[cgiredirect](https://linux.die.net/man/3/cgiredirect)** (3)