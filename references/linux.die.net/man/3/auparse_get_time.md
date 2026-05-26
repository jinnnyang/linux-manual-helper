---
title: "auparse_get_time(3): event's time - Linux man page"
source: "https://linux.die.net/man/3/auparse_get_time"
---

# auparse_get_time(3) - Linux man page

## Name

auparse_get_time - get event's time

## Synopsis

**#include <auparse.h>**

time_t auparse_get_time(auparse_state_t *au);

## Description

auparse_get_time will access just the time portion of the timestamp data structure for the current event.

## Return Value

Returns 0 if an error occurs; otherwise, the valid time value in time_t format.

## See Also

***[time](https://linux.die.net/man/3/time)** (3)* , ***[auparse_get_timestamp](https://linux.die.net/man/3/auparse_get_timestamp)** (3)* , ***[auparse_get_milli](https://linux.die.net/man/3/auparse_get_milli)** (3)* . ***[auparse_get_serial](https://linux.die.net/man/3/auparse_get_serial)** (3)* . ***[auparse_get_node](https://linux.die.net/man/3/auparse_get_node)** (3)* .

## Author

Steve Grubb