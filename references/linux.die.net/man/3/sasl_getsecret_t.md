---
title: "sasl_getsecret_t(3): SASL callback for secrets - Linux man page"
source: "https://linux.die.net/man/3/sasl_getsecret_t"
---

# sasl_getsecret_t(3) - Linux man page

## Name

sasl_getsecret_t - The SASL callback for secrets (passwords)

## Synopsis

```
#include <sasl/sasl.h>
int sasl_getsecret_t(sasl_conn_t *conn,                      void *context,
                  int id,                   sasl_secret_t ** psecret);
```

## Description

**sasl_getsecret_t** is used to retrieve the secret from the application. A sasl_secret_t should be allocated to length sizeof(sasl_secret_t)+<length of secret>. It has two fields *len* which is the length of the secret in bytes and *data* which contains the secret itself (does not need to be null terminated).

## Return Value

SASL callback functions should return SASL return codes. See sasl.h for a complete list. SASL_OK indicates success.

## Conforming to

RFC 2222

## See Also

***[sasl](https://linux.die.net/man/3/sasl)** (3)* , ***[sasl_callbacks](https://linux.die.net/man/3/sasl_callbacks)** (3)* , ***[sasl_errors](https://linux.die.net/man/3/sasl_errors)** (3)*