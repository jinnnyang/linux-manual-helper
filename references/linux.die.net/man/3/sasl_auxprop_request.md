---
title: "sasl_auxprop_request(3): Request - Linux man page"
source: "https://linux.die.net/man/3/sasl_auxprop_request"
---

# sasl_auxprop_request(3) - Linux man page

## Name

sasl_auxprop_request - Request

Auxiliary Properties from SASL

## Synopsis

```
#include <sasl/sasl.h>
int sasl_auxprop_request(sasl_conn_t *conn,                       const char **
propnames)
```

## Description

**sasl_auxprop_request** will request that the SASL library obtain properties from any auxiliary property plugins that might be installed (such as the user's home directory from an LDAP server for example). Such lookup occurs just after username canonicalization is complete. Therefore, the request should be made before the call to ***[sasl_server_start](https://linux.die.net/man/3/sasl_server_start)** (3)* , but after the call to ***[sasl_server_new](https://linux.die.net/man/3/sasl_server_new)** (3)* .

*conn* the sasl_conn_t for which the request is being made.

*propnames* a NULL-terminated array of property names to request. Note that this array must persist until a call to sasl_dispose on the sasl_conn_t.

## Return Value

Returns SASL_OK on success. See ***[sasl_errors](https://linux.die.net/man/3/sasl_errors)** (3)* for meanings of other return codes.

## Conforming to

RFC 2222

## See Also

***[sasl](https://linux.die.net/man/3/sasl)** (3)* , ***[sasl_errors](https://linux.die.net/man/3/sasl_errors)** (3)* , ***[sasl_auxprop](https://linux.die.net/man/3/sasl_auxprop)** (3)* , ***[sasl_auxprop_getctx](https://linux.die.net/man/3/sasl_auxprop_getctx)** (3)* , ***[sasl_server_new](https://linux.die.net/man/3/sasl_server_new)** (3)* , ***[sasl_server_start](https://linux.die.net/man/3/sasl_server_start)** (3)*