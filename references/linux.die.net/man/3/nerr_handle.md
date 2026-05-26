---
title: nerr_handle(3) - Linux man page
source: "https://linux.die.net/man/3/nerr_handle"
---

# nerr_handle(3) - Linux man page

## Name

nerr_handle

## Synopsis

```
#include <util/neo_err.h>

int nerr_handle (NEOERR **err, NERR_TYPE type);
```

## Arguments

err - pointer to a pointer NEOERR  
type - the NEOERR type, as registered with nerr_register

## Description

nerr_handle is a convenience function. It is the equivalent of nerr_match, but it will also deallocate the error chain on a match.

## See Also

***[nerr_error_traceback](https://linux.die.net/man/3/nerr_error_traceback)** (3)* , ***[nerr_pass](https://linux.die.net/man/3/nerr_pass)** (3)* , ***[nerr_error_string](https://linux.die.net/man/3/nerr_error_string)** (3)* , ***defined** (3)* , ***[nerr_pass_ctx](https://linux.die.net/man/3/nerr_pass_ctx)** (3)* , ***nerr_passf** (3)* , ***[nerr_init](https://linux.die.net/man/3/nerr_init)** (3)* , ***[nerr_match](https://linux.die.net/man/3/nerr_match)** (3)* , ***[nerr_log_error](https://linux.die.net/man/3/nerr_log_error)** (3)* , ***[nerr_ignore](https://linux.die.net/man/3/nerr_ignore)** (3)* , ***[nerr_register](https://linux.die.net/man/3/nerr_register)** (3)* , **nerr_handle**

## Referenced By

**[nerr_raise](https://linux.die.net/man/3/nerr_raise)** (3)