---
title: "get_nprocs_conf(3): number of processors - Linux man page"
source: "https://linux.die.net/man/3/get_nprocs_conf"
---

# get_nprocs_conf(3) - Linux man page

## Name

get_nprocs, get_nprocs_conf - get number of processors

## Synopsis

**#include <[sys/sysinfo.h](https://linux.die.net/include/sys/sysinfo.h)>**

**int get_nprocs(void);**  
**int get_nprocs_conf(void);**

## Description

The function **get_nprocs_conf** () returns the number of processors configured by the operating system.

The function **get_nprocs** () returns the number of processors currently available in the system. This may be less than the number returned by **get_nprocs_conf** () because processors may be offline (e.g., on hotpluggable systems).

## Return Value

As given in DESCRIPTION.

## Conforming to

These functions are GNU extensions.

## Notes

The current implementation of these functions is rather expensive, since they open and parse files in the */sys* file system each time they are called.

The following ***[sysconf](https://linux.die.net/man/3/sysconf)** (3)* calls make use of the functions documented on this page to return the same information.

```
np = sysconf(_SC_NPROCESSORS_CONF);     /* processors configured */
np = sysconf(_SC_NPROCESSORS_ONLN);     /* processors available */
```

## Example

The following example shows how **get_nprocs** () and **get_nprocs_conf** () can be used.

```
#include <stdio.h>
#include <sys/sysinfo.h>
int
main(int argc, char *argv[])
{
    printf("This system has %d processors configured and "
            "%d processors available.\n",
            get_nprocs_conf(), get_nprocs());
    return 0;
}
```

## Referenced By

**[undocumented](https://linux.die.net/man/3/undocumented)** (3)