---
title: papi_get_event_info(3) - Linux man page
source: "https://linux.die.net/man/3/papi_get_event_info"
---

# papi_get_event_info(3) - Linux man page

## Name

PAPI_get_event_info - get the event's name and description info

## Synopsis

**C Interface**

```
#include <papi.h>int PAPI_get_event_info(int EventCode, PAPI_event_info_t
*info);
```

**Fortran Interface**

```
#include "fpapi.h"PAPIF_get_event_info(C_INT EventCode, C_STRING symbol,tC_STRING long_descr, C_STRING short_descr, C_INT count,tC_STRING event_note, C_INT flags,, C_INT check)
```

## Description

In C, this function fills the event information into a structure. In Fortran, some fields of the structure are returned explicitly. This function works with existing PAPI preset and native event codes.

## Arguments

The following arguments are implicit in the structure returned by the C function, or explicitly returned by Fortran.

*EventCode* -- event code(preset or native)

*info* -- structure with the event information

*symbol* -- whether the preset is part of the API

*long_descr* -- detail description about the event

*short_descr* -- short description about the event

*event_note* -- notes about the event

## Return Values

On success, the C function returns PAPI_OK, and the Fortran function returns **PAPI_OK.** On error, a non-zero error code is returned by the function.

## Errors

**PAPI_EINVAL**
: One or more of the arguments is invalid.

**PAPI_ENOTPRESET**
: The PAPI preset mask was set, but the hardware event specified is not a valid PAPI preset.

**PAPI_ENOEVNT**
: The PAPI preset is not available on the underlying hardware.

## Example

```
/*Find the event code for PAPI_TOT_INS and its info*/
PAPI_event_name_to_code("PAPI_TOT_INS",&EventCode)
if (PAPI_get_event_info(EventCode, &info) == PAPI_OK)
   handle_error (1);
```

## Bugs

This function has no known bugs.

## See Also

***[papi](https://linux.die.net/man/3/papi)** (3)* , ***[papif](https://linux.die.net/man/3/papif)** (3)* , ***[papi_set_event_info](https://linux.die.net/man/3/papi_set_event_info)** (3)* **,** ***[papi_event_name_to_code](https://linux.die.net/man/3/papi_event_name_to_code)** (3)*

## Referenced By

**[papi_encode_events](https://linux.die.net/man/3/papi_encode_events)** (3), **[papi_enum_event](https://linux.die.net/man/3/papi_enum_event)** (3), **[papi_native](https://linux.die.net/man/3/papi_native)** (3), **[papi_presets](https://linux.die.net/man/3/papi_presets)** (3)