---
title: auparse_timestamp_compare(3) - Linux man page
source: "https://linux.die.net/man/3/auparse_timestamp_compare"
---

# auparse_timestamp_compare(3) - Linux man page

## Name

auparse_timestamp_compare - compares timestamp values

## Synopsis

**#include <auparse.h>**

int auparse_timestamp_compare(au_event_t *e1, au_event_t *e2);

## Description

auparse_timestamp_compare compares the values of 2 timestamps.

## Return Value

Returns -1, 0, or 1 respectively depending on whether e2 is less than, equal to, or greater than e1.

## See Also

***[auparse_get_timestamp](https://linux.die.net/man/3/auparse_get_timestamp)** (3)* .

## Author

Steve Grubb