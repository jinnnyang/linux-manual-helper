---
title: tspi_tpm_gettestresult(3) - Linux man page
source: "https://linux.die.net/man/3/tspi_tpm_gettestresult"
---

# tspi_tpm_gettestresult(3) - Linux man page

## Name

Tspi_TPM_GetTestResult- get manufacturer specific information regarding the results of a self test.

## Synopsis

```
#include <tss/platform.h>
#include <tss/tcpa_defines.h>
#include <tss/tcpa_typedef.h>
#include <tss/tcpa_struct.h>
#include <tss/tss_typedef.h>
#include <tss/tss_structs.h>
#include <tss/tspi.h>

TSS_RESULT Tspi_TPM_GetTestResult(TSS_HTPM   hTPM  , UINT32*   pulTestResultLength  , BYTE**   prgbTestResult  );
```

## Description

**Tspi_TPM_GetTestResult** is provided by a manufacturer of a TPM to provide manufacturer specific self test results.

## Parameters

**hTPM**

Handle of the TPM object

**pulTestREsultLength**

Receives the length (in bytes) of the prgbTestResult parameter

**prgbTestResult**

Pointer to the memory block containing the TPM manufacturer specific information.

## Return Codes

**Tspi_TPM_GetTestResult** returns TSS_SUCCESS on success, otherwise one of the following values are returned:

TSS_E_INVALID_HANDLE
: **hTPM** is not a valid handle to the TPM object.

TSS_E_INTERNAL_ERROR
: An error occurred internal to the TSS.

## Conforming To

**Tspi_TPM_GetTestResult** conforms to the Trusted Computing Group Software Specification version 1.1 Golden

## See Also

**[tspi_tpm_selftestfull](https://linux.die.net/man/3/tspi_tpm_selftestfull)** (3).