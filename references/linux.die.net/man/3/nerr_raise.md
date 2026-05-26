---
title: nerr_raise(3) - Linux man page
source: "https://linux.die.net/man/3/nerr_raise"
---

# nerr_raise(3) - Linux man page

## Name

nerr_raise

## Synopsis

```
#include <util/neo_err.h>

nerr_raise()
```

## Arguments

using the macro, the function name, file, and lineno are  
automagically recorded for you. You just provide the  
error (from those listed above) and the printf-style  
reason. THIS IS A PRINTF STYLE FUNCTION, DO NOT PASS  
UNKNOWN STRING DATA AS THE FORMAT STRING.

## Description

Use this method to create an error "exception" for return up the call chain

## See Also

***[nerr_error_traceback](https://linux.die.net/man/3/nerr_error_traceback)** (3)* , ***[nerr_pass](https://linux.die.net/man/3/nerr_pass)** (3)* , ***nerr_passf** (3)* , ***nerr_raise_errnof** (3)* , ***[nerr_log_error](https://linux.die.net/man/3/nerr_log_error)** (3)* , ***[nerr_pass_ctx](https://linux.die.net/man/3/nerr_pass_ctx)** (3)* , ***nerr_raisef** (3)* , ***[nerr_init](https://linux.die.net/man/3/nerr_init)** (3)* , ***[nerr_match](https://linux.die.net/man/3/nerr_match)** (3)* , ***[nerr_error_string](https://linux.die.net/man/3/nerr_error_string)** (3)* , ***[nerr_ignore](https://linux.die.net/man/3/nerr_ignore)** (3)* , ***[nerr_register](https://linux.die.net/man/3/nerr_register)** (3)* , ***nerr_raise** (3)* , ***[nerr_handle](https://linux.die.net/man/3/nerr_handle)** (3)* , **nerr_pass_ctxf**