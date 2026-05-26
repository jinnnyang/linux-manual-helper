---
title: "sasl_getpath_t(3): SASL callback - Linux man page"
source: "https://linux.die.net/man/3/sasl_getpath_t"
---

# sasl_getpath_t(3) - Linux man page

## Name

sasl_getpath_t - The SASL callback

to indicate location of the mechanism drivers

## Synopsis

```
#include <sasl/sasl.h>
int sasl_getpath_t(void *context,                 char ** path);
```

## Description

**sasl_getpath_t** is used if the application wishes to use a different location for the SASL mechanism drivers (the shared library files). If this callback is not used SASL will either use the location in the environment variable SASL_PATH or /usr/lib/sasl2 by default.

## Return Value

SASL callback functions should return SASL return codes. See sasl.h for a complete list. SASL_OK indicates success.

## Conforming to

RFC 2222

## See Also

***[sasl](https://linux.die.net/man/3/sasl)** (3)* , ***[sasl_callbacks](https://linux.die.net/man/3/sasl_callbacks)** (3)* , ***[sasl_errors](https://linux.die.net/man/3/sasl_errors)** (3)*