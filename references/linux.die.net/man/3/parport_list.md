---
title: "parport_list(3): collection of parallel ports - Linux man page"
source: "https://linux.die.net/man/3/parport_list"
---

# parport_list(3) - Linux man page

## Name

parport_list - a collection of parallel ports

## Synopsis

```
#include <ieee1284.h>
```

## Description

A parport_list structure is just a vector of parport structures.

## Structure Members

The structure has the following members:

: 
  ```
  struct parport_list {
    /* Number of elements in the vector. */
    int portc;
  
   /* The ports. */
    struct parport **portv;
  };
  ```

## Author

**Tim Waugh** <[twaugh@redhat.com](mailto:twaugh@redhat.com)>

: Author.

## Copyright

Copyright © 2001-2003 Tim Waugh

## Referenced By

**[libieee1284](https://linux.die.net/man/3/libieee1284)** (3)