---
title: nerr_error_traceback(3) - Linux man page
source: "https://linux.die.net/man/3/nerr_error_traceback"
---

# nerr_error_traceback(3) - Linux man page

## Name

nerr_error_traceback

## Synopsis

```
#include <util/neo_err.h>

void nerr_error_traceback (NEOERR *err, STRING *str);
```

## Arguments

err - error  
str - string to which the data is appended

## Description

returns the full

traceback of the error chain

## See Also

***nerr_error_traceback** (3)* , ***[nerr_pass](https://linux.die.net/man/3/nerr_pass)** (3)* , ***[nerr_error_string](https://linux.die.net/man/3/nerr_error_string)** (3)* , ***defined** (3)* , ***[nerr_pass_ctx](https://linux.die.net/man/3/nerr_pass_ctx)** (3)* , ***nerr_passf** (3)* , ***[nerr_init](https://linux.die.net/man/3/nerr_init)** (3)* , ***[nerr_match](https://linux.die.net/man/3/nerr_match)** (3)* , ***[nerr_log_error](https://linux.die.net/man/3/nerr_log_error)** (3)* , ***[nerr_ignore](https://linux.die.net/man/3/nerr_ignore)** (3)* , ***[nerr_register](https://linux.die.net/man/3/nerr_register)** (3)* , **nerr_handle**

## Referenced By

**[nerr_handle](https://linux.die.net/man/3/nerr_handle)** (3), **[nerr_raise](https://linux.die.net/man/3/nerr_raise)** (3)