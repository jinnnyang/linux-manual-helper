---
title: an_clear_authschemes(3) - Linux man page
source: "https://linux.die.net/man/3/an_clear_authschemes"
---

# an_clear_authschemes(3) - Linux man page

## Name

an_clear_authschemes - reset all supported authentication schemes on connection

## Synopsis

**#include <antinat.h>**

**int an_clear_authschemes(ANCONN** *s* **);**

## Description

The ***an_clear_authschemes** (3)* function is used reset all supported authentication schemes on a connection. The default is to accept any supported authentication scheme when connecting to a proxy; using this function on a connection before connecting resets this to support no authentication schemes unless explicitly supported by calling the ***[an_set_authscheme](https://linux.die.net/man/3/an_set_authscheme)** (3)* function.

*s* is a socket previously created with ***[an_new_connection](https://linux.die.net/man/3/an_new_connection)** (3)* , prior to connecting or binding.

## Return Value

This call returns **AN_ERROR_SUCCESS** to indicate successful completion.

## Errors

**AN_ERROR_INVALIDARG**
: The supplied connection is not a valid connection.

## See Also

***[an_new_connection](https://linux.die.net/man/3/an_new_connection)** (3)* , ***[an_set_authscheme](https://linux.die.net/man/3/an_set_authscheme)** (3)* , ***[an_set_credentials](https://linux.die.net/man/3/an_set_credentials)** (3)*

## Author

Malcolm Smith <[malxau@users.sourceforge.net](mailto:malxau@users.sourceforge.net)>