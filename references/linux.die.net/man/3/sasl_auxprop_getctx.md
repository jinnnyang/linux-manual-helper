---
title: "sasl_auxprop_getctx(3): Acquire - Linux man page"
source: "https://linux.die.net/man/3/sasl_auxprop_getctx"
---

# sasl_auxprop_getctx(3) - Linux man page

## Name

sasl_auxprop_getctx - Acquire

an auxiliary property context

## Synopsis

```
#include <sasl/sasl.h>
int sasl_auxprop_getctx(sasl_conn_t *conn)
```

## Description

**sasl_auxprop_getctx** will return an auxiliary property context for the given sasl_conn_t on which the functions described in ***[sasl_auxprop](https://linux.die.net/man/3/sasl_auxprop)** (3)* can operate.

*conn* the sasl_conn_t for which the request is being made.

## Return Value

Returns a pointer the the context on success. Returns NULL on failure.

## Conforming to

RFC 2222

## See Also

***[sasl](https://linux.die.net/man/3/sasl)** (3)* , ***[sasl_auxprop](https://linux.die.net/man/3/sasl_auxprop)** (3)* , ***[sasl_auxprop_request](https://linux.die.net/man/3/sasl_auxprop_request)** (3)*