---
title: "an_destroy(3): destroy socket handle - Linux man page"
source: "https://linux.die.net/man/3/an_destroy"
---

# an_destroy(3) - Linux man page

## Name

an_destroy - destroy a socket handle

## Synopsis

**#include <antinat.h>**

**int an_destroy(ANCONN** *s* **);**

## Description

The ***an_destroy** (3)* function is used fully clean up a connection handle when it has been finished with it. Any open connection should firstly be called with a call to ***[an_close](https://linux.die.net/man/3/an_close)** (3)* . Until ***an_destroy** (3)* is called, the closed handle can be reused for new connections; afterwards, all memory associated with the handle is discarded, and the handle will not be valid with any later call.

*s* is a socket previously created with ***[an_new_connection](https://linux.die.net/man/3/an_new_connection)** (3)* .

## Return Value

This call returns **AN_ERROR_SUCCESS** to indicate successful completion.

## Errors

**AN_ERROR_INVALIDARG**
: The connection supplied is not a valid connection.

## See Also

***[an_close](https://linux.die.net/man/3/an_close)** (3)* , ***[an_new_connection](https://linux.die.net/man/3/an_new_connection)** (3)*

## Author

Malcolm Smith <[malxau@users.sourceforge.net](mailto:malxau@users.sourceforge.net)>