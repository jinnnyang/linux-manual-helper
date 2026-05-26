---
title: "tspi_tpm_pcrread(3): read value in PCR register - Linux man page"
source: "https://linux.die.net/man/3/tspi_tpm_pcrread"
---

# tspi_tpm_pcrread(3) - Linux man page

TCG Software Stack Developer's Reference

## Name

Tspi_TPM_PcrRead - read the value in a PCR register

## Synopsis

```
#include <tss/platform.h>
#include <tss/tcpa_defines.h>
#include <tss/tcpa_typedef.h>
#include <tss/tcpa_struct.h>
#include <tss/tss_typedef.h>
#include <tss/tss_structs.h>
#include <tss/tspi.h>

TSS_RESULT Tspi_TPM_PcrRead(TSS_HTPM   hTPM  ,              UINT32   ulPcrIndex  ,
                            UINT32*    pulPcrValueLength  , BYTE**   prgbPcrValue  );
```

## Description

**Tspi_TPM_PcrRead** reads a PCR register to find the current values.

## Parameters

**hTPM**

The *hTPM* parameter is used to specify the handle of the TPM object. The command to get the TPM to test itself will be sent here.

**ulPcrIndex**

The *ulPcrIndex* parameter is the index of the PCR to read.

**pulPcrValueLength**

The *pulPcrValueLength* parameter receives the length in bytes of the *prgbPcrValue* parameter.

**prgbPcrValue**

The *prgbPcrValue* parameter receives a pointer to the memory block containing the PCR data.

## Return Codes

**Tspi_TPM_PcrRead** returns TSS_SUCCESS on success, otherwise one of the following values is returned:

TSS_E_INVALID_HANDLE
: *hTPM* is not a valid handle.

TSS_E_INTERNAL_ERROR
: An internal SW error has been detected.

TSS_E_BAD_PARAMETER
: One or more parameters is bad.

## Conforming To

**Tspi_TPM_PcrRead** conforms to the Trusted Computing Group Software Specification version 1.1 Golden

## See Also

**[tspi_tpm_pcrextend](https://linux.die.net/man/3/tspi_tpm_pcrextend)** (3).