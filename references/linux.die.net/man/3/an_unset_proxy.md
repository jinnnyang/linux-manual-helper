---
title: an_unset_proxy(3) - Linux man page
source: "https://linux.die.net/man/3/an_unset_proxy"
---

# an_unset_proxy(3) - Linux man page

## Name

an_unset_proxy - set a proxy capable socket to not use a proxy

## Synopsis

**#include <antinat.h>**

**int an_unset_proxy(ANCONN** *s* **);**

## Description

The ***an_unset_proxy** (3)* function is used to remove any proxy server specification. Given that the default value for a newly created socket is derived from the *AN_PROXY* environment variable, this function should be used if you are certain that a proxy should not be used on a socket. If a proxy should be used on the socket, call either the ***[an_set_proxy](https://linux.die.net/man/3/an_set_proxy)** (3)* or ***[an_set_proxy_url](https://linux.die.net/man/3/an_set_proxy_url)** (3)* function.

*s* is a socket previously created with ***[an_new_connection](https://linux.die.net/man/3/an_new_connection)** (3)* .

## Return Value

This call returns **AN_ERROR_SUCCESS** to indicate successful completion.

## Errors

**AN_ERROR_INVALIDARG**
: The socket handle is invalid.

## See Also

***[an_new_connection](https://linux.die.net/man/3/an_new_connection)** (3)* , ***[an_set_proxy](https://linux.die.net/man/3/an_set_proxy)** (3)* , ***[an_set_proxy_url](https://linux.die.net/man/3/an_set_proxy_url)** (3)*

## Author

Malcolm Smith <[malxau@users.sourceforge.net](mailto:malxau@users.sourceforge.net)>