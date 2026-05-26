---
title: auparse_node_compare(3) - Linux man page
source: "https://linux.die.net/man/3/auparse_node_compare"
---

# auparse_node_compare(3) - Linux man page

## Name

auparse_node_compare - compares node name values

## Synopsis

**#include <auparse.h>**

int auparse_node_compare(au_event_t *e1, au_event_t *e2);

## Description

auparse_node_compare compares the node name values of 2 events.

## Return Value

Returns -1, 0, or 1 respectively depending on whether e2 is less than, equal to, or greater than e1. Since this is a string compare, it probably only matter that they are equal or not equal.

## See Also

***[auparse_get_timestamp](https://linux.die.net/man/3/auparse_get_timestamp)** (3)* .

## Author

Steve Grubb