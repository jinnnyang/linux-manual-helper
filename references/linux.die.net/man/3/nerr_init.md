---
title: nerr_init(3) - Linux man page
source: "https://linux.die.net/man/3/nerr_init"
---

# nerr_init(3) - Linux man page

## Name

nerr_init

## Synopsis

```
#include <util/neo_err.h>

NEOERR *nerr_init (void);
```

## Arguments

None

## Description

initialize the NEOERR system. Can be called more than once. Is not thread safe. This registers all of the built in error types as defined at the top of this file. If you don't call this, all exceptions will be returned as UnknownError.

## See Also

***[nerr_error_traceback](https://linux.die.net/man/3/nerr_error_traceback)** (3)* , ***[nerr_pass](https://linux.die.net/man/3/nerr_pass)** (3)* , ***[nerr_error_string](https://linux.die.net/man/3/nerr_error_string)** (3)* , ***defined** (3)* , ***[nerr_pass_ctx](https://linux.die.net/man/3/nerr_pass_ctx)** (3)* , ***nerr_passf** (3)* , ***nerr_init** (3)* , ***[nerr_match](https://linux.die.net/man/3/nerr_match)** (3)* , ***[nerr_log_error](https://linux.die.net/man/3/nerr_log_error)** (3)* , ***[nerr_ignore](https://linux.die.net/man/3/nerr_ignore)** (3)* , ***[nerr_register](https://linux.die.net/man/3/nerr_register)** (3)* , **nerr_handle**

## Referenced By

**[nerr_handle](https://linux.die.net/man/3/nerr_handle)** (3), **[nerr_raise](https://linux.die.net/man/3/nerr_raise)** (3)