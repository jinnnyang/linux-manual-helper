---
title: "sasl_verifyfile_t(3): SASL - Linux man page"
source: "https://linux.die.net/man/3/sasl_verifyfile_t"
---

# sasl_verifyfile_t(3) - Linux man page

## Name

sasl_verifyfile_t - The SASL

file verification

## Synopsis

```
#include <sasl/sasl.h>
typedef enum {    SASL_VRFY_PLUGIN, /* a DLL/shared library plugin */
    SASL_VRFY_CONF,   /* a configuration file */
    SASL_VRFY_PASSWD, /* a password storage file */
    SASL_VRFY_OTHER   /* some other file type */
} sasl_verify_type_tint sasl_verifyfile_t(void *context,                const char
*file,                      sasl_verify_type_t type)
```

## Description

**sasl_verifyfile_t** is used to check whether a given file is okay for use by the SASL library. this is intended to allow applications to sanity check the environment to ensure that plugins or the config file cannot be written to, etc.

*context*

context from the callback record

*file* full path of the file to verify

*type* type of the file.

## Return Value

SASL callback functions should return SASL return codes. See sasl.h for a complete list. SASL_OK indicates success.

## See Also

***[sasl](https://linux.die.net/man/3/sasl)** (3)* , ***[sasl_callbacks](https://linux.die.net/man/3/sasl_callbacks)** (3)*