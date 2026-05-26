---
title: "sasl_idle(3): Perform precalculations - Linux man page"
source: "https://linux.die.net/man/3/sasl_idle"
---

# sasl_idle(3) - Linux man page

## Name

sasl_idle - Perform precalculations

during an idle period

## Synopsis

```
#include <sasl/sasl.h>
int sasl_idle( sasl_conn_t *conn)
```

## Description

**sasl_idle** may be called during an idle period to allow the SASL library or any mechanisms to perform any necessary precalculation.

*conn* may be NULL to do precalculation prior to a connection taking place.

## Return Value

Returns 1 if action was taken, 0 if no action was taken.

## Conforming to

RFC 2222

## See Also

***[sasl](https://linux.die.net/man/3/sasl)** (3)*