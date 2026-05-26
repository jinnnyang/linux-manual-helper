---
title: "clock(3): determine processor time - Linux man page"
source: "https://linux.die.net/man/3/clock"
---

# clock(3) - Linux man page

## Name

clock - determine processor time

## Synopsis

```
#include <time.h>
clock_t clock(void);
```

## Description

The **clock** () function returns an approximation of processor time used by the program.

## Return Value

The value returned is the CPU time used so far as a *clock_t* ; to get the number of seconds used, divide by **CLOCKS_PER_SEC** . If the processor time used is not available or its value cannot be represented, the function returns the value *(clock_t) -1* .

## Conforming to

C89, C99, POSIX.1-2001. POSIX requires that **CLOCKS_PER_SEC** equals 1000000 independent of the actual resolution.

## Notes

The C standard allows for arbitrary values at the start of the program; subtract the value returned from a call to **clock** () at the start of the program to get maximum portability.

Note that the time can wrap around. On a 32-bit system where **CLOCKS_PER_SEC** equals 1000000 this function will return the same value approximately every 72 minutes.

On several other implementations, the value returned by **clock** () also includes the times of any children whose status has been collected via ***[wait](https://linux.die.net/man/2/wait)** (2)* (or another wait-type call). Linux does not include the times of waited-for children in the value returned by **clock** (). The ***[times](https://linux.die.net/man/2/times)** (2)* function, which explicitly returns (separate) information about the caller and its children, may be preferable.

## See Also

***[clock_gettime](https://linux.die.net/man/2/clock_gettime)** (2)* , ***[getrusage](https://linux.die.net/man/2/getrusage)** (2)* , ***[times](https://linux.die.net/man/2/times)** (2)*

## Referenced By

**[localtime](https://linux.die.net/man/3/localtime)** (3), **[time](https://linux.die.net/man/7/time)** (7)