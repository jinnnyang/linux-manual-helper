---
title: papif(3) - Linux man page
source: "https://linux.die.net/man/3/papif"
---

# papif(3) - Linux man page

## Name

PAPIF - Performance Application Programming Interface (Fortran)

## Synopsis

```
#include "fpapi.h"call PAPIF_function_name(arg1,arg2,...,check")
```

## Description

**Fortran Calling Interface** The PAPI library comes with a specific Fortran library interface. The Fortran interface covers the complete library with a few minor exceptions. Functions returning C pointers to structures, such as *****[papi_get_opt](https://linux.die.net/man/3/papi_get_opt)** (3)*** and *****[papi_get_executable_info](https://linux.die.net/man/3/papi_get_executable_info)** (3)*** , are either not implemented in the Fortran interface, or implemented with different calling semantics.

Semantics for specific functions in the Fortran interface are documented on the equivalent C man page. For example, the semantics and functionality of **PAPIF_accum** are covered in the *****[papi_accum](https://linux.die.net/man/3/papi_accum)** (3)*** man page.

For most architectures the following relation holds between the pseudo-types listed and Fortran variable types.

|                |                              |                                                                                                                                                                           |
|----------------|------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Pseuodo-type   | Fortran type                 | Description                                                                                                                                                               |
| C_INT          | INTEGER                      | Default Integer type                                                                                                                                                      |
| C_FLOAT        | REAL                         | Default Real type                                                                                                                                                         |
| C_LONG_LONG    | INTEGER*8                    | Extended size integer                                                                                                                                                     |
| C_STRING       | CHARACTER*(PAPI_MAX_STR_LEN) | Fortran string                                                                                                                                                            |
| C_INT FUNCTION | EXTERNAL INTEGER FUNCTION    | Fortran function returning integer result                                                                                                                                 |
| C_INT(*)       | Array of corresponding type  | C_TYPE(*) refers to an array of the corresponding Fortan type. The length of the array needed is context dependent. It may be e.g. PAPI_MAX_HWCTRS or PAPIF_num_counters. |
| C_FLOAT(*)     |                              |                                                                                                                                                                           |
| C_LONG_LONG(*) |                              |                                                                                                                                                                           |

Array arguments must be of sufficent size to hold the input/output from/to the subroutine for predictable behavior. The array length is indicated either by the accompanying argument or by internal PAPI definitions. For details on this see the corresponding C routine.

Subroutines accepting **C_STRING** as an argument are on most implementations capable of reading the character string length as provided by Fortran. In these implementations the string is truncated or space padded as necessary. For other implementations the length of the character array is assumed to be of sufficient size. No character string longer than **PAPI_MAX_STR_LEN** is returned by the PAPIF interface.

## Return Values

The return code of the corresponding C routine is returned in the argument **check** in the Fortran interface.

## See Also

The PAPI Interface:  
*****[papi](https://linux.die.net/man/3/papi)** (3)***

## Referenced By

**[papi_encode_events](https://linux.die.net/man/3/papi_encode_events)** (3), **[papi_enum_event](https://linux.die.net/man/3/papi_enum_event)** (3), **[papi_get_event_info](https://linux.die.net/man/3/papi_get_event_info)** (3), **[papi_get_real_cyc](https://linux.die.net/man/3/papi_get_real_cyc)** (3), **[papi_get_virt_usec](https://linux.die.net/man/3/papi_get_virt_usec)** (3), **[papi_num_counters](https://linux.die.net/man/3/papi_num_counters)** (3), **[papi_num_events](https://linux.die.net/man/3/papi_num_events)** (3), **[papi_read](https://linux.die.net/man/3/papi_read)** (3), **[papi_read_counters](https://linux.die.net/man/3/papi_read_counters)** (3), **[papi_reset](https://linux.die.net/man/3/papi_reset)** (3), **[papi_set_event_info](https://linux.die.net/man/3/papi_set_event_info)** (3), **[papi_start_counters](https://linux.die.net/man/3/papi_start_counters)** (3), **[papi_stop](https://linux.die.net/man/3/papi_stop)** (3), **[papi_write](https://linux.die.net/man/3/papi_write)** (3)