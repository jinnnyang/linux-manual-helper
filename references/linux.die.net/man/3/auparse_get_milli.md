---
title: auparse_get_milli(3) - Linux man page
source: "https://linux.die.net/man/3/auparse_get_milli"
---

# auparse_get_milli(3) - Linux man page

## Name

auparse_get_milli - get the millisecond value of the event

## Synopsis

**#include <auparse.h>**

unsigned int auparse_get_milli(auparse_state_t *au);

## Description

auparse_get_milli gets the millisecond value of the current event.

## Return Value

Returns 0 if an error occurs; otherwise, the value of the millisecond portion of the timestamp.

## See Also

***[auparse_get_timestamp](https://linux.die.net/man/3/auparse_get_timestamp)** (3)* , ***[auparse_get_time](https://linux.die.net/man/3/auparse_get_time)** (3)* . ***auparse_get_milli** (3)* . ***[auparse_get_node](https://linux.die.net/man/3/auparse_get_node)** (3)* .

## Author

Steve Grubb

## Referenced By

**[auparse_get_serial](https://linux.die.net/man/3/auparse_get_serial)** (3)