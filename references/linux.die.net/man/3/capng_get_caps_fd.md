---
title: capng_get_caps_fd(3) - Linux man page
source: "https://linux.die.net/man/3/capng_get_caps_fd"
---

# capng_get_caps_fd(3) - Linux man page

## Name

capng_get_caps_fd -

## Synopsis

**#include <cap-ng.h>**

int capng_get_caps_fd(int fd);

## Description

This function will read the file based capabilities stored in extended attributes of the file that the descriptor was opened against. The bounding set is not included in file based capabilities operations. Note that this function will only work if compiled on a kernel that supports file based capabilities such as 2.6.26 and later. If the "magic" bit is set, then all effect capability bits are set. Otherwise the bits are cleared.

## Return Value

This returns 0 on success and -1 on failure.

## See Also

***[capng_set_caps_fd](https://linux.die.net/man/3/capng_set_caps_fd)** (3)* , ***[capabilities](https://linux.die.net/man/7/capabilities)** (7)*

## Author

Steve Grubb

## Referenced By

**[capng_have_capabilities](https://linux.die.net/man/3/capng_have_capabilities)** (3), **[capng_have_capability](https://linux.die.net/man/3/capng_have_capability)** (3)