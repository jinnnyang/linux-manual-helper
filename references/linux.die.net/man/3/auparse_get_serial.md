---
title: "auparse_get_serial(3): event's serial number - Linux man page"
source: "https://linux.die.net/man/3/auparse_get_serial"
---

# auparse_get_serial(3) - Linux man page

## Name

auparse_get_serial - get the event's serial number

## Synopsis

**#include <auparse.h>**

unsigned long auparse_get_serial(auparse_state_t *au);

## Description

auparse_get_serial gets the serial number value from the current event's timestamp data structure.

## Return Value

Returns 0 if an error occurs; otherwise, the serial number for the event.

## See Also

***[auparse_get_timestamp](https://linux.die.net/man/3/auparse_get_timestamp)** (3)* , ***[auparse_get_time](https://linux.die.net/man/3/auparse_get_time)** (3)* , ***[auparse_get_milli](https://linux.die.net/man/3/auparse_get_milli)** (3)* . ***[auparse_get_node](https://linux.die.net/man/3/auparse_get_node)** (3)* .

## Author

Steve Grubb