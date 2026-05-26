---
title: "auparse_find_field(3): search for field name - Linux man page"
source: "https://linux.die.net/man/3/auparse_find_field"
---

# auparse_find_field(3) - Linux man page

## Name

auparse_find_field - search for field name

## Synopsis

**#include <auparse.h>**

const char *auparse_find_field(auparse_state_t *au, const char *name);

## Description

auparse_find_field will scan all records in an event to find the first occurance of the field name passed to it. Searching begins from the cursor's current position. The field name is stored for subsequent searching.

## Return Value

Returns NULL field not found. If an error occurs errno will be set. Otherwise, it returns a pointer to the text value associated with the field.

## See Also

***[auparse_first_record](https://linux.die.net/man/3/auparse_first_record)** (3)* , ***[auparse_find_field_next](https://linux.die.net/man/3/auparse_find_field_next)** (3)* .

## Author

Steve Grubb