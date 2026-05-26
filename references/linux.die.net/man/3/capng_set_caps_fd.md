---
title: capng_set_caps_fd(3) - Linux man page
source: "https://linux.die.net/man/3/capng_set_caps_fd"
---

# capng_set_caps_fd(3) - Linux man page

## Name

capng_set_caps_fd -

## Synopsis

**#include <cap-ng.h>**

int capng_set_caps_fd(int fd);

## Description

This function will write the file based capabilities to the extended attributes of the file that the descriptor was opened against. The bounding set is not included in file based capabilities operations. Note that this function will only work if compiled on a kernel that supports file based capabilities such as 2.6.2 6 and later.

## Return Value

This returns 0 on success and -1 on failure.

## See Also

***[capng_get_caps_fd](https://linux.die.net/man/3/capng_get_caps_fd)** (3)* , ***[capabilities](https://linux.die.net/man/7/capabilities)** (7)*

## Author

Steve Grubb