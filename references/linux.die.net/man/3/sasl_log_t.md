---
title: "sasl_log_t(3): SASL logging - Linux man page"
source: "https://linux.die.net/man/3/sasl_log_t"
---

# sasl_log_t(3) - Linux man page

## Name

sasl_log_t - The SASL logging

callback

## Synopsis

```
#include <sasl/sasl.h>
int sasl_log_t(void *context,             int level,             const char * message);
```

## Description

**sasl_log_t** is used to log warning/error messages from the SASL library. If not specified syslog will be used.

## Return Value

SASL callback functions should return SASL return codes. See sasl.h for a complete list. SASL_OK indicates success.

## Conforming to

RFC 2222

## See Also

***[sasl](https://linux.die.net/man/3/sasl)** (3)* , ***[sasl_callbacks](https://linux.die.net/man/3/sasl_callbacks)** (3)* , ***[sasl_errors](https://linux.die.net/man/3/sasl_errors)** (3)*