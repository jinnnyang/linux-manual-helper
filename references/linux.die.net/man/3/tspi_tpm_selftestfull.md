---
title: tspi_tpm_selftestfull(3) - Linux man page
source: "https://linux.die.net/man/3/tspi_tpm_selftestfull"
---

# tspi_tpm_selftestfull(3) - Linux man page

TCG Software Stack Developer's Reference

## Name

Tspi_TPM_SelfTestFull - perform a self-test of each internal TPM function

## Synopsis

```
#include <tss/platform.h>
#include <tss/tcpa_defines.h>
#include <tss/tcpa_typedef.h>
#include <tss/tcpa_struct.h>
#include <tss/tss_typedef.h>
#include <tss/tss_structs.h>
#include <tss/tspi.h>

TSS_RESULT Tspi_TPM_SelfTestFull(TSS_HTPM   hTPM  );
```

## Description

**Tspi_TPM_SelfTestFull** assures that the TPM is functioning as designed. For FIPS certification, crypto modules are required to test themselves before they are used, and this command is used to fulfill that requirement. This command can also be used to check the TPM whenever such a check is desired. **This command is not currently implemented** .

## Parameters

**hTPM**

The *hTPM* parameter is used to specify the handle of the TPM object on which the self-tests will be run.

## Return Codes

**Tspi_TPM_GetStatus** returns TSS_SUCCESS on success, otherwise one of the following values is returned:

TSS_E_INVALID_HANDLE
: *hTPM* is not a valid handle.

TSS_E_INTERNAL_ERROR
: An internal SW error has been detected.

## Conforming To

**Tspi_TPM_SelfTestFull** conforms to the Trusted Computing Group Software Specification version 1.1 Golden

## See Also

**[tspi_tpm_certifyselftest](https://linux.die.net/man/3/tspi_tpm_certifyselftest)** (3), **Tspi_TPM_GetTestResults** (3).

## Referenced By

**[tspi_tpm_gettestresult](https://linux.die.net/man/3/tspi_tpm_gettestresult)** (3)