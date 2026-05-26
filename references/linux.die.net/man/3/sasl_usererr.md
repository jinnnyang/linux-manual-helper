---
title: sasl_usererr(3) - Linux man page
source: "https://linux.die.net/man/3/sasl_usererr"
---

# sasl_usererr(3) - Linux man page

## Name

sasl_usererr - Translate server error code to user

error code

## Synopsis

```
#include <sasl.h>
int sasl_usererr(int saslerr );
```

## Description

**sasl_usererr** translates server error code to user error code. Currently only maps SASL_NOUSER to SASL_BADAUTH.

## Return Value

Returns user error code.

## Conforming to

RFC 2222

## See Also

**other** sasl **stuff**