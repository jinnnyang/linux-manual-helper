---
title: papi_flips(3) - Linux man page
source: "https://linux.die.net/man/3/papi_flips"
---

# papi_flips(3) - Linux man page

## Name

```
PAPI_flips - PAPI High level: Simplified call to get Mflips/s, real and
processor time
  PAPI_flops - PAPI High level: Simplified call to get Mflops/s, real and
processor time
```

## Synopsis

**C Interface**

```
#include <papi.h>int PAPI_flips (float *rtime, float *ptime, long_long *flpins,
float *mflips);int PAPI_flops (float *rtime, float *ptime, long_long *flpops,
float *mflops);
```

**Fortran Interface**

```
#include "fpapi.h"PAPIF_flips(C_FLOAT real_time, C_FLOAT proc_time, C_LONG_LONG flpins, C_FLOAT mflips, C_INT check)PAPIF_flops(C_FLOAT real_time, C_FLOAT proc_time, C_LONG_LONG flpops, C_FLOAT mflops, C_INT check)
```

## Description

The first call to **PAPI_flips() "or" PAPI_flops()** will initialize the PAPI High Level interface, set up the counters to monitor PAPI_FP_INS or PAPI_FP_OPS and PAPI_TOT_CYC events and start the counters. Subsequent calls will read the counters and return total real time, total process time, total floating point instructions or operations since the start of the measurement and the Mflip/s or Mflop/s rate since latest call to **PAPI_flips() "or" PAPI_flops().** A call to **PAPI_stop_counters() "** will stop the counters from running and then calls such as **PAPI_start_counters() "** can safely be used.

## Arguments

**rtime* -- total realtime since the first PAPI_flops() call

**ptime* -- total process time since the first PAPI_flops() call

**flpins,* flpops -- total floating point instructions or operations since the first call

**mflips,* *mflops -- Mflip/s or Mflop/s achieved since

the previous call

## Return Values

On success, this function returns **PAPI_OK.** On error, a non-zero error code is returned.

## Errors

In addition to the possible errors returned by the various PAPI  
low level calls, the following errors could also be returned:

**PAPI_EINVAL**
: The counters were already started by something other than: **PAPI_flips() "or" PAPI_flops().**

**PAPI_ENOEVNT**
: The floating point operations,floating point instruction or total cycles event does not exist.

**PAPI_ENOMEM**
: Insufficient memory to complete the operation.

## Notes

Mflip/s, or millions of floating point instructions per second, is defined in this context as the number of instructions issued to the floating point unit per second. It is usually calculated directly from a counter measurement and may be different from platform to platform. Mflop/s, or millions of floating point operations per second, is intended to represent the number of floating point arithmetic operations per second. Attempts are made to massage the counter values to produce the theoreticallly expected value by, for instance, doubling FMA counts or subtracting floating point loads and stores if necessary. *CAVEAT*

EMPTOR

```
PAPI_flops()andPAPI_flips() may be called by:ttthe user application program

tPAPI_flops() contains calls to:ttPAPI_perror()tPAPI_library_init()tPAPI_get_hardware_info()tPAPI_create_eventset()tPAPI_add_event()tPAPI_start()tPAPI_get_real_usec()tPAPI_accum()tPAPI_shutdown()
```

## Bugs

These functions have no known bugs.

## See Also

***PAPI_stop_counters (3)*** , ***PAPI_ipc (3)*** , ***PAPI_set_opt (3)***