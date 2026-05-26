---
title: "sasl_client_init(3): SASL client - Linux man page"
source: "https://linux.die.net/man/3/sasl_client_init"
---

# sasl_client_init(3) - Linux man page

## Name

sasl_client_init - SASL client

authentication initialization

## Synopsis

```
#include <sasl/sasl.h>
int sasl_client_init(const  sasl_callback_t *callbacks);
```

## Description

**sasl_client_init()** initializes SASL. It must be called before any calls to sasl_client_start. This call initializes all SASL client drivers (e.g. authentication mechanisms). These are usually found in the /usr/lib/sasl2 directory but the directory may be overridden with the SASL_PATH environment variable.

*callbacks* specifies the base callbacks for all client connections. See the sasl_callbacks man page for more information

## Return Value

sasl_client_init returns an integer which corresponds to one of the following codes. SASL_OK is the only one that indicates success. All others indicate errors and should either be handled or the authentication session should be quit.

## Errors

**SASL_OK**
: Success

**SASL_BADVERS**
: Mechanism version mismatch

**SASL_BADPARAM**
: Error in config file

**SASL_NOMEM**
: Not enough memory to complete operation

## Conforming to

RFC 2222

## See Also

***[sasl](https://linux.die.net/man/3/sasl)** (3)* , ***[sasl_callbacks](https://linux.die.net/man/3/sasl_callbacks)** (3)* , ***[sasl_client_new](https://linux.die.net/man/3/sasl_client_new)** (3)* , ***[sasl_client_start](https://linux.die.net/man/3/sasl_client_start)** (3)* , ***[sasl_client_step](https://linux.die.net/man/3/sasl_client_step)** (3)*

## Referenced By

**[sasl_done](https://linux.die.net/man/3/sasl_done)** (3), **[sasl_global_listmech](https://linux.die.net/man/3/sasl_global_listmech)** (3)