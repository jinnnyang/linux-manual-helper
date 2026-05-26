---
title: tspi_tpm_killmaintenancefeature(3) - Linux man page
source: "https://linux.die.net/man/3/tspi_tpm_killmaintenancefeature"
---

# tspi_tpm_killmaintenancefeature(3) - Linux man page

TCG Software Stack Developer's Reference

## Name

Tspi_TPM_KillMaintenanceFeature - Disables the ability to create a maintenance archive

## Synopsis

```
#include <tss/platform.h>
#include <tss/tcpa_defines.h>
#include <tss/tcpa_typedef.h>
#include <tss/tcpa_struct.h>
#include <tss/tss_typedef.h>
#include <tss/tss_structs.h>
#include <tss/tspi.h>

TSS_RESULT Tspi_TPM_KillMaintenanceFeature(TSS_HTPM   hTPM  );
```

## Description

**Tspi_TPM_KillMaintenanceFeature** disables the functionality of creating a maintenance archive. **This feature is not yet implemented** .

## Parameters

**hTPM**

The *hTPM* parameter is used to specify the handle of the TPM object.

## Return Codes

**Tspi_TPM_KillMaintenanceFeature** returns TSS_SUCCESS on success, otherwise one of the following values is returned:

TSS_E_INVALID_HANDLE
: *hTPM* is not a valid handle.

TSS_E_INTERNAL_ERROR
: An internal SW error has been detected.

TSS_E_NOTIMPL
: The function is not implemented.

## Conforming To

**Tspi_TPM_KillMaintenanceFeature** conforms to the Trusted Computing Group Software Specification version 1.1 Golden

## See Also

**[tspi_tpm_createmaintenancearchive](https://linux.die.net/man/3/tspi_tpm_createmaintenancearchive)** (3), **[tspi_tpm_loadmaintenancepubkey](https://linux.die.net/man/3/tspi_tpm_loadmaintenancepubkey)** (3), **[tspi_tpm_checkmaintenancepubkey](https://linux.die.net/man/3/tspi_tpm_checkmaintenancepubkey)** (3).