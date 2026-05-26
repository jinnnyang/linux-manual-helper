---
title: "an_new_connection(3): create socket handle - Linux man page"
source: "https://linux.die.net/man/3/an_new_connection"
---

# an_new_connection(3) - Linux man page

## Name

an_new_connection - create a socket handle

## Synopsis

**#include <antinat.h>**

**ANCONN an_new_connection();**

## Description

The ***an_new_connection** (3)* function is used to create a new connection handle, performing any allocation and initialisation necessary. Any successfully created connection must be cleaned up when it is no longer required with the ***[an_destroy](https://linux.die.net/man/3/an_destroy)** (3)* function. After the connection handle has been created, it should be initialised with whatever proxy settings are required, then connected or bound as required. After the connection has been closed, the connection handle can be reused, and will remember all of the proxy setting information associated with it.

A freshly created connection handle will be created with default proxy information. By default, the handle will not be associated with any proxy server, and will not contain any credentials, and will be a blocking connection. However, if the *AN_PROXY* environment variable is declared, it can contain a url specifying the proxy server that should be used. In addition, the *AN_USER* and *AN_PASS* variables can specify the username and password respectively, if the specified proxy server requires authentication. By default, any available authentication scheme can be used.

## Return Value

This call returns a valid connection handle, or NULL if a connection handle could not be created.

## Errors

If an error occurs, the return value will be NULL. This is most likely an out of memory condition.

## See Also

***[an_destroy](https://linux.die.net/man/3/an_destroy)** (3)* , ***[an_set_credentials](https://linux.die.net/man/3/an_set_credentials)** (3)* , ***[an_set_proxy_url](https://linux.die.net/man/3/an_set_proxy_url)** (3)*

## Author

Malcolm Smith <[malxau@users.sourceforge.net](mailto:malxau@users.sourceforge.net)>

## Referenced By

**[an_accept](https://linux.die.net/man/3/an_accept)** (3), **[an_bind_tohostname](https://linux.die.net/man/3/an_bind_tohostname)** (3), **[an_bind_tosockaddr](https://linux.die.net/man/3/an_bind_tosockaddr)** (3), **[an_clear_authschemes](https://linux.die.net/man/3/an_clear_authschemes)** (3), **[an_close](https://linux.die.net/man/3/an_close)** (3), **[an_connect_tohostname](https://linux.die.net/man/3/an_connect_tohostname)** (3), **[an_connect_tosockaddr](https://linux.die.net/man/3/an_connect_tosockaddr)** (3), **[an_fd_clr](https://linux.die.net/man/3/an_fd_clr)** (3), **[an_fd_isset](https://linux.die.net/man/3/an_fd_isset)** (3), **[an_fd_set](https://linux.die.net/man/3/an_fd_set)** (3), **[an_getpeername](https://linux.die.net/man/3/an_getpeername)** (3), **[an_getsockname](https://linux.die.net/man/3/an_getsockname)** (3), **[an_listen](https://linux.die.net/man/3/an_listen)** (3), **[an_recv](https://linux.die.net/man/3/an_recv)** (3), **[an_send](https://linux.die.net/man/3/an_send)** (3), **[an_set_authscheme](https://linux.die.net/man/3/an_set_authscheme)** (3), **[an_set_blocking](https://linux.die.net/man/3/an_set_blocking)** (3), **[an_set_proxy](https://linux.die.net/man/3/an_set_proxy)** (3), **[an_unset_proxy](https://linux.die.net/man/3/an_unset_proxy)** (3)