---
title: "sasl_getconfpath_t(3): SASL - Linux man page"
source: "https://linux.die.net/man/3/sasl_getconfpath_t"
---

# sasl_getconfpath_t(3) - Linux man page

## Name

sasl_getconfpath_t - The SASL

callback to indicate location of the config files

## Synopsis

```
#include <sasl.h>
int sasl_getconfpath_t(void *context,                 char ** path);
```

## Description

**sasl_getconfpath_t** is used if the application wishes to use a different location for the SASL configuration files. If this callback is not used SASL will either use the location in the environment variable SASL_CONF_PATH (provided we are not SUID or SGID) or /etc/sasl2 by default.

## Return Value

SASL callback functions should return SASL return codes. See sasl.h for a complete list. SASL_OK indicates success.

## Conforming to

RFC 2222

## See Also

***[sasl](https://linux.die.net/man/3/sasl)** (3)* , ***[sasl_callbacks](https://linux.die.net/man/3/sasl_callbacks)** (3)* , ***[sasl_errors](https://linux.die.net/man/3/sasl_errors)** (3)*