---
title: "cgigetcookie(3): Return cookie - Linux man page"
source: "https://linux.die.net/man/3/cgigetcookie"
---

# cgigetcookie(3) - Linux man page

## Name

cgiGetCookie - Return a cookie

## Synopsys

```
#include <cgi.h>
s_cookie *cgiGetCookie (s_cgi *parms, const char *name);
```

## Description

This routine returns a pointer to a s_cookie struct that contains all values for the cookie as referenced by *name* .

The s_cookie structure is defined as follows:

```
typedef struct cookie_s {
        char    *version,
            *name,
            *value,
            *path,
            *domain;
    } s_cookie;
```

You must NOT free this structure since it is only a pointer to internal data.

To set a cookie in your program you'll need to manually add additional header lines. Please take a look at *cgitest.c* . Basically, you'll need to add the following code:

```
cgiSetHeader ("Set-Cookie", "Version=1; name=value; Path=/");
cgiHeader();
```

Please read the included file *cookies.txt* as well.

## Return Value

On success a pointer to a s_cookie structure is returned. If no cookie was set or no cookie with a given name exists NULL is returned.

## Author

This CGI library is written by Martin Schulze <[joey@infodrom.north.de](mailto:joey@infodrom.north.de)>. If you have additions or improvements please get in touch with him.

## See Also

***[cgigetvalue](https://linux.die.net/man/3/cgigetvalue)** (3)* , ***[cgigetvariables](https://linux.die.net/man/3/cgigetvariables)** (3)* , ***[cgigetcookies](https://linux.die.net/man/3/cgigetcookies)** (3)* , ***[cgidebug](https://linux.die.net/man/3/cgidebug)** (3)* , ***[cgiheader](https://linux.die.net/man/3/cgiheader)** (3)* , ***[cgiinit](https://linux.die.net/man/3/cgiinit)** (3)* .

## Referenced By

**[cgifree](https://linux.die.net/man/3/cgifree)** (3), **[cgisetheader](https://linux.die.net/man/3/cgisetheader)** (3)