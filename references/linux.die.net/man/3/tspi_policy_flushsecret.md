---
title: "tspi_policy_flushsecret(3): flush cached secret - Linux man page"
source: "https://linux.die.net/man/3/tspi_policy_flushsecret"
---

# tspi_policy_flushsecret(3) - Linux man page

TCG Software Stack Developers Reference

## Name

Tspi_Policy_FlushSecret - flush a cached secret

## Synopsis

```
#include <tss/platform.h>
#include <tss/tcpa_defines.h>
#include <tss/tcpa_typedef.h>
#include <tss/tcpa_struct.h>
#include <tss/tss_typedef.h>
#include <tss/tss_structs.h>
#include <tss/tspi.h>

TSS_RESULT Tspi_Policy_FlushSecret(TSS_HPOLICY   hPolicy  );
```

## Description

**Tspi_Policy_FlushSecret** tells the TSS to flush a secret that it had cached for a user.

## Parameters

**hPolicy**

The *hPolicy* parameter is the handle of the policy object to be flushed.

## Return Codes

**Tspi_Policy_FlushSecret** returns TSS_SUCCESS on success, otherwise one of the following values is returned:

TSS_E_INVALID_HANDLE
: *hPolicy* is not a valid handle.

TSS_E_INTERNAL_ERROR
: An internal SW error has been detected.

## Conforming To

**Tspi_Policy_FlushSecret** conforms to the Trusted Computing Group Software Specification version 1.1 Golden

## See Also

**[tspi_policy_setsecret](https://linux.die.net/man/3/tspi_policy_setsecret)** (3), **[tspi_policy_assigntoobject](https://linux.die.net/man/3/tspi_policy_assigntoobject)** (3).