---
title: "auparse_get_node(3): event's machine node name - Linux man page"
source: "https://linux.die.net/man/3/auparse_get_node"
---

# auparse_get_node(3) - Linux man page

## Name

auparse_get_node - get the event's machine node name

## Synopsis

**#include <auparse.h>**

const char *auparse_get_node(auparse_state_t *au);

## Description

auparse_get_node gets the machine's node name if it exists in the audit event from the current event's timestamp data structure. Not all records have node names since its an admin configurable option.

## Return Value

Returns a copy of the node name or NULL if it does not exist or there was an error. The caller must free the string.

## See Also

***[auparse_get_timestamp](https://linux.die.net/man/3/auparse_get_timestamp)** (3)* , ***[auparse_get_time](https://linux.die.net/man/3/auparse_get_time)** (3)* , ***[auparse_get_milli](https://linux.die.net/man/3/auparse_get_milli)** (3)* . ***[auparse_get_serial](https://linux.die.net/man/3/auparse_get_serial)** (3)* .

## Author

Steve Grubb