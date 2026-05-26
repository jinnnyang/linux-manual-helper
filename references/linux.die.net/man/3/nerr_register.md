---
title: nerr_register(3) - Linux man page
source: "https://linux.die.net/man/3/nerr_register"
---

# nerr_register(3) - Linux man page

## Name

nerr_register

## Synopsis

```
#include <util/neo_err.h>

NEOERR *nerr_register (NERR_TYPE *err, const char *name);
```

## Arguments

err - pointer to a NERR_TYPE  
name - pretty name for the error type

## Description

register an error type. This will assign a numeric value to the type, and keep track of the "pretty name" for it.

## See Also

***[nerr_error_traceback](https://linux.die.net/man/3/nerr_error_traceback)** (3)* , ***[nerr_pass](https://linux.die.net/man/3/nerr_pass)** (3)* , ***[nerr_error_string](https://linux.die.net/man/3/nerr_error_string)** (3)* , ***defined** (3)* , ***[nerr_pass_ctx](https://linux.die.net/man/3/nerr_pass_ctx)** (3)* , ***nerr_passf** (3)* , ***[nerr_init](https://linux.die.net/man/3/nerr_init)** (3)* , ***[nerr_match](https://linux.die.net/man/3/nerr_match)** (3)* , ***[nerr_log_error](https://linux.die.net/man/3/nerr_log_error)** (3)* , ***[nerr_ignore](https://linux.die.net/man/3/nerr_ignore)** (3)* , ***nerr_register** (3)* , **nerr_handle**

## Referenced By

**[nerr_handle](https://linux.die.net/man/3/nerr_handle)** (3), **[nerr_raise](https://linux.die.net/man/3/nerr_raise)** (3)