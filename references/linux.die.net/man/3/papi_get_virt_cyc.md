---
title: papi_get_virt_cyc(3) - Linux man page
source: "https://linux.die.net/man/3/papi_get_virt_cyc"
---

# papi_get_virt_cyc(3) - Linux man page

## Name

PAPI_get_virt_cyc - get virtual time counter value in clock cycles

PAPI_get_virt_usec - get virtual time counter values in microseconds

## Synopsis

**C Interface**

```
#include <papi.h>long_long PAPI_get_virt_cyc(void);long_long PAPI_get_virt_usec(void);
```

**Fortran Interface**

```
#include "fpapi.h"PAPIF_get_virt_usec(C_LONG_LONG time)PAPIF_get_virt_cyc(C_LONG_LONG virt_cyc)
```

## Description

Both of these functions return the total number of virtual units from some arbitrary starting point. Virtual units accrue every time the process is running in user-mode on behalf of the process. Like the real time counters, these are guaranteed to exist on every platform PAPI supports. However on some platforms, the resolution can be as bad as 1/Hz as defined by the operating system.

## Errors

The functions returns **PAPI_ECNFLCT** if there is no master event set. This will happen if the library has not been initialized, or for threaded applications, if there has been no thread id function defined by the **PAPI_thread_init** function.

For threaded applications, if there has not yet been any thread specific master event created for the current thread, and if the allocation of such an event set fails, the call will return **PAPI_ENOMEM** or **PAPI_ESYS** .

## Example

```
s = PAPI_get_virt_cyc();
your_slow_code();
e = PAPI_get_virt_cyc();
printf("Process has run for cycles: %lld\n",e-s);
```

## Bugs

These functions have no known bugs.

## See Also

***[papi_library_init](https://linux.die.net/man/3/papi_library_init)** (3)* , ***[papi_get_real_usec](https://linux.die.net/man/3/papi_get_real_usec)** (3)* , ***[papi_get_real_cyc](https://linux.die.net/man/3/papi_get_real_cyc)** (3)* , ***[papi](https://linux.die.net/man/3/papi)** (3)* , ***[papif](https://linux.die.net/man/3/papif)** (3)*