---
title: "parport(3): representation of parallel port - Linux man page"
source: "https://linux.die.net/man/3/parport"
---

# parport(3) - Linux man page

## Name

parport - representation of a parallel port

## Synopsis

```
#include <ieee1284.h>
```

## Description

A parport structure represents a parallel port.

## Structure Members

The structure has the following members:

: 
  ```
  struct parport {
    /* An artibrary name for the port. */
    const char *name;
  
   /* The base address of the port, if that has any meaning, or zero. */
    unsigned long base_addr;
  
   /* The ECR address of the port, if that has any meaning, or zero. */
    unsigned long hibase_addr;
  
   /* The filename associated with this port,
     * if that has any meaning, or NULL. */
    const char *filename;
  };
  ```

## Author

**Tim Waugh** <[twaugh@redhat.com](mailto:twaugh@redhat.com)>

: Author.

## Copyright

Copyright © 2001-2003 Tim Waugh

## Referenced By

**[libieee1284](https://linux.die.net/man/3/libieee1284)** (3)