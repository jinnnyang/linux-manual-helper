---
title: "tspi_tpm_getstatus(3): query TPM's status - Linux man page"
source: "https://linux.die.net/man/3/tspi_tpm_getstatus"
---

# tspi_tpm_getstatus(3) - Linux man page

TCG Software Stack Developer's Reference

## Name

Tspi_TPM_GetStatus - query the TPM's status

## Synopsis

```
#include <tss/platform.h>
#include <tss/tcpa_defines.h>
#include <tss/tcpa_typedef.h>
#include <tss/tcpa_struct.h>
#include <tss/tss_typedef.h>
#include <tss/tss_structs.h>
#include <tss/tspi.h>

TSS_RESULT Tspi_TPM_GetStatus(TSS_HTPM   hTPM  , TSS_FLAG   statusFlag  , BOOL*   pfTpmState  );
```

## Description

**Tspi_TPM_GetStatus** queries the status of the TPM, returning a specific status based on the flags specified. **This command is not currently implemented** .

## Parameters

**hTPM**

The *hTPM* parameter is used to specify the handle of the TPM object.

**statusFlag**

The *statusFlag* parameter is the status to be retrieved.

**fTpmState**

The *pfTpmState* parameter is a pointer to the value of the status queried.

## Return Codes

**Tspi_TPM_GetStatus** returns TSS_SUCCESS on success, otherwise one of the following values is returned:

TSS_E_INVALID_HANDLE
: *hTPM* is not a valid handle.

TSS_E_INTERNAL_ERROR
: An internal SW error has been detected.

TSS_E_BAD_PARAMETER
: One or more parameters is bad.

## Conforming To

**Tspi_TPM_GetStatus** conforms to the Trusted Computing Group Software Specification version 1.1 Golden

## See Also

**[tspi_tpm_setstatus](https://linux.die.net/man/3/tspi_tpm_setstatus)** (3), **[tspi_tpm_getcapability](https://linux.die.net/man/3/tspi_tpm_getcapability)** (3).