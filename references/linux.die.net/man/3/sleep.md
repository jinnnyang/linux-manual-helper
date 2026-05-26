---
title: "sleep(3): sleep for specified number of seconds - Linux man page"
source: "https://linux.die.net/man/3/sleep"
---

# sleep(3) - Linux man page

## Name

sleep - sleep for the specified number of seconds

## Synopsis

```
#include <unistd.h>
unsigned int sleep(unsigned int seconds);
```

## Description

**sleep** () makes the calling thread sleep until *seconds* seconds have elapsed or a signal arrives which is not ignored.

## Return Value

Zero if the requested time has elapsed, or the number of seconds left to sleep, if the call was interrupted by a signal handler.

## Conforming to

POSIX.1-2001.

## Bugs

**sleep** () may be implemented using **SIGALRM** ; mixing calls to ***[alarm](https://linux.die.net/man/2/alarm)** (2)* and **sleep** () is a bad idea.

Using ***[longjmp](https://linux.die.net/man/3/longjmp)** (3)* from a signal handler or modifying the handling of **SIGALRM** while sleeping will cause undefined results.

## See Also

***[alarm](https://linux.die.net/man/2/alarm)** (2)* , ***[nanosleep](https://linux.die.net/man/2/nanosleep)** (2)* , ***[signal](https://linux.die.net/man/2/signal)** (2)* , ***[signal](https://linux.die.net/man/7/signal)** (7)*

## Referenced By

**[aio](https://linux.die.net/man/7/aio)** (7), **[clock_nanosleep](https://linux.die.net/man/2/clock_nanosleep)** (2), **[getitimer](https://linux.die.net/man/2/getitimer)** (2), **[perlfaq5](https://linux.die.net/man/1/perlfaq5)** (1), **[pth](https://linux.die.net/man/3/pth)** (3), **[sleep](https://linux.die.net/man/1/sleep)** (1), **[time](https://linux.die.net/man/7/time)** (7), **[ualarm](https://linux.die.net/man/3/ualarm)** (3), **[upslog](https://linux.die.net/man/8/upslog)** (8), **[usleep](https://linux.die.net/man/3/usleep)** (3)