---
title: papi_num_cmp_hwctrs(3) - Linux man page
source: "https://linux.die.net/man/3/papi_num_cmp_hwctrs"
---

# papi_num_cmp_hwctrs(3) - Linux man page

## Name

PAPI_num_hwctrs - return the number of hardware counters on the cpu  
PAPI_num_cmp_hwctrs - return the number of hardware counters for the specified component

## Synopsis

**C Interface**

```
#include <papi.h>int PAPI_num_hwctrs();int PAPI_num_cmp_hwctrs(int cidx);
```

**Fortran Interface**

```
#include "fpapi.h"PAPIF_num_hwctrs(C_INT num)
```

## Description

**PAPI_num_hwctrs()** returns the number of physical hardware counters present in the cpu. This is included to preserve backward compatability.

**PAPI_num_cmp_hwctrs()** returns the number of counters present in the specified component. By convention, component 0 is always the cpu. This count does not include any special purpose registers or other performance hardware. ***[papi_library_init](https://linux.die.net/man/3/papi_library_init)** (3)* must be called in order for this function to return anything greater than 0.

## Arguments

*cidx* -- An integer identifier for a component. By convention, component 0 is always the cpu component.

## Return Values

On success, this function returns a value greater than zero.

A zero result usually means the library has not been initialized.

## Examples

```
/* Query the cpu component for the number of counters. */
printf("%d hardware counters found.0,  PAPI_num_cmp_hwctrs (0));
```

## Bugs

None.

## See Also

***PAPI_init_library** (3)* , ***[papi](https://linux.die.net/man/3/papi)** (3)* , ***PAPI_F** (3)*