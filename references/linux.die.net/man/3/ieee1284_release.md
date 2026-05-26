---
title: "ieee1284_release(3): release port - Linux man page"
source: "https://linux.die.net/man/3/ieee1284_release"
---

# ieee1284_release(3) - Linux man page

## Name

ieee1284_release - release a port

## Synopsis

```
#include <ieee1284.h>
```

**void ieee1284_release(struct parport *** *port* **);**

## Description

This function undoes the effect of **[ieee1284_claim](https://linux.die.net/man/3/ieee1284_claim)** (3) by releasing the port for use by other drivers. It is good practice to release the port whenever convenient. If it is never convenient to do so, the **F1284_EXCL** flag should be specified at initialization.

## Author

**Tim Waugh** <[twaugh@redhat.com](mailto:twaugh@redhat.com)>

: Author.

## Copyright

Copyright © 2001-2003 Tim Waugh

## Referenced By

**[libieee1284](https://linux.die.net/man/3/libieee1284)** (3)