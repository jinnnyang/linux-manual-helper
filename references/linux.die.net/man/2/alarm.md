---
title: alarm(2) - Linux man page
source: "https://linux.die.net/man/2/alarm"
---

# alarm(2) - Linux man page

## Name

alarm - set an alarm clock for delivery of a signal

## Synopsis

```
#include <unistd.h>
unsigned int alarm(unsigned int seconds);
```

## Description

**alarm** () arranges for a **SIGALRM** signal to be delivered to the calling process in *seconds* seconds.

If *seconds* is zero, no new **alarm** () is scheduled.

In any event any previously set **alarm** () is canceled.

## Return Value

**alarm** () returns the number of seconds remaining until any previously scheduled alarm was due to be delivered, or zero if there was no previously scheduled alarm.

## Conforming to

SVr4, POSIX.1-2001, 4.3BSD.

## Notes

**alarm** () and ***[setitimer](https://linux.die.net/man/2/setitimer)** (2)* share the same timer; calls to one will interfere with use of the other.

***[sleep](https://linux.die.net/man/3/sleep)** (3)* may be implemented using **SIGALRM** ; mixing calls to **alarm** () and ***[sleep](https://linux.die.net/man/3/sleep)** (3)* is a bad idea.

Scheduling delays can, as ever, cause the execution of the process to be delayed by an arbitrary amount of time.

## See Also

***[gettimeofday](https://linux.die.net/man/2/gettimeofday)** (2)* , ***[pause](https://linux.die.net/man/2/pause)** (2)* , ***[select](https://linux.die.net/man/2/select)** (2)* , ***[setitimer](https://linux.die.net/man/2/setitimer)** (2)* , ***[sigaction](https://linux.die.net/man/2/sigaction)** (2)* , ***[signal](https://linux.die.net/man/2/signal)** (2)* , ***[sleep](https://linux.die.net/man/3/sleep)** (3)* , ***[time](https://linux.die.net/man/7/time)** (7)*

## Referenced By

**[fork](https://linux.die.net/man/2/fork)** (2), **[getitimer](https://linux.die.net/man/2/getitimer)** (2), **[objcmdwrite](https://linux.die.net/man/3/objcmdwrite)** (3), **[snmp_alarm](https://linux.die.net/man/3/snmp_alarm)** (3), **[tload](https://linux.die.net/man/1/tload)** (1), **[ualarm](https://linux.die.net/man/3/ualarm)** (3), **[usleep](https://linux.die.net/man/3/usleep)** (3)