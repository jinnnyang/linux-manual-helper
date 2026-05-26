---
title: "an_getversion(3): Antinat library version - Linux man page"
source: "https://linux.die.net/man/3/an_getversion"
---

# an_getversion(3) - Linux man page

## Name

an_getversion - retrieve Antinat library version

## Synopsis

**#include <antinat.h>**

**unsigned int an_getversion();**

## Description

The ***an_getversion** (3)* function is used to identify the version of the library in use. This can be used to determine if a given function is available. It can be compared to the AN_VERSION constant to determine if the version of the library is older than the version for which your application was compiled.

## Return Value

This call returns the client library version number.

## Errors

There is no error return.

## See Also

***antinat** (3)*

## Author

Malcolm Smith <[malxau@users.sourceforge.net](mailto:malxau@users.sourceforge.net)>