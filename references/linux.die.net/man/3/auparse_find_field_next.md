---
title: auparse_find_field_next(3) - Linux man page
source: "https://linux.die.net/man/3/auparse_find_field_next"
---

# auparse_find_field_next(3) - Linux man page

## Name

auparse_find_field_next - find next occurrance of field name

## Synopsis

**#include <auparse.h>**

const char *auparse_find_field_next(auparse_state_t *au);

## Description

auparse_find_field_next finds the next occurrance of the previously stored field name. It will scan until it reaches the last record of the current event.

## Return Value

Returns NULL field not found. If an error occurs errno will be set. Otherwise, it returns a pointer to the text value associated with the field.

## See Also

***[auparse_first_record](https://linux.die.net/man/3/auparse_first_record)** (3)* , ***[auparse_next_event](https://linux.die.net/man/3/auparse_next_event)** (3)* , ***[auparse_find_field](https://linux.die.net/man/3/auparse_find_field)** (3)* .

## Author

Steve Grubb