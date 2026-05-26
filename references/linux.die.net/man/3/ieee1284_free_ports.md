---
title: ieee1284_free_ports(3) - Linux man page
source: "https://linux.die.net/man/3/ieee1284_free_ports"
---

# ieee1284_free_ports(3) - Linux man page

## Name

ieee1284_free_ports - safely deallocate a port list

## Synopsis

```
#include <ieee1284.h>
```

**void ieee1284_free_ports(struct parport_list *** *list* **);**

## Description

When the port list will no longer be used, the program should call **ieee1284_free_ports** giving it a pointer to the parport_list structure that holds the list of ports returned by **[ieee1284_find_ports](https://linux.die.net/man/3/ieee1284_find_ports)** (3). The ports are reference counted with the **ieee1284_open** and **ieee1284_close** functions, and so the port list may be freed even if it contains pointers to ports that are still open.

## Author

**Tim Waugh** <[twaugh@redhat.com](mailto:twaugh@redhat.com)>

: Author.

## Copyright

Copyright © 2001-2003 Tim Waugh

## Referenced By

**[libieee1284](https://linux.die.net/man/3/libieee1284)** (3)