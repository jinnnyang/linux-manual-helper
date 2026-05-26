---
title: "sasl_dispose(3): Dispose of - Linux man page"
source: "https://linux.die.net/man/3/sasl_dispose"
---

# sasl_dispose(3) - Linux man page

## Name

sasl_dispose - Dispose of a

SASL connection object

## Synopsis

```
#include <sasl/sasl.h>
void sasl_dispose(sasl_conn_t **pconn );
```

## Description

**sasl_dispose** is called when a SASL connection object is no longer needed. Note that this is usually when the protocol session is done NOT when the authentication is done since a security layer may have been negotiated.

## Return Value

No return values

## Conforming to

RFC 2222

## See Also

***[sasl](https://linux.die.net/man/3/sasl)** (3)* , ***[sasl_server_new](https://linux.die.net/man/3/sasl_server_new)** (3)* , ***[sasl_client_new](https://linux.die.net/man/3/sasl_client_new)** (3)*