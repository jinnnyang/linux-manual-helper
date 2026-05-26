---
title: ares_destroy_options(3) - Linux man page
source: "https://linux.die.net/man/3/ares_destroy_options"
---

# ares_destroy_options(3) - Linux man page

## Name

ares_destroy_options - Destroy options initialized with ares_save_options

## Synopsis

```
#include <ares.h>void ares_destroy_options(struct ares_options *options)
```

## Description

The **ares_destroy_options** function destroys the options struct identified by *options* , freeing all memory allocated by ares_save_options.

## See Also

***[ares_save_options](https://linux.die.net/man/3/ares_save_options)** (3)* , ***ares_init_options** (3)*

## Author

Brad House  
Copyright 1998 by the Massachusetts Institute of Technology.