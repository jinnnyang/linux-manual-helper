---
title: "sasl_errdetail(3): detailed - Linux man page"
source: "https://linux.die.net/man/3/sasl_errdetail"
---

# sasl_errdetail(3) - Linux man page

## Name

sasl_errdetail - Retrieve detailed

information about an error

## Synopsis

```
#include <sasl/sasl.h>
const char *sasl_errdetail( sasl_conn_t *conn );
```

## Description

**sasl_errdetail** provides more detailed information about the most recent error to occur, beyond the information contained in the SASL result code.

*conn* the connection context to inquire about.

## Return Value

Returns the string describing the error that occurred, or NULL if no error has occurred, or there was an error retrieving it.

## Conforming to

RFC 2222

## See Also

***[sasl](https://linux.die.net/man/3/sasl)** (3)*

## Referenced By

**[sasl_errstring](https://linux.die.net/man/3/sasl_errstring)** (3)