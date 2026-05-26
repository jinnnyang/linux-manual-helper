---
title: "auparse_get_num_records(3): number of records - Linux man page"
source: "https://linux.die.net/man/3/auparse_get_num_records"
---

# auparse_get_num_records(3) - Linux man page

## Name

auparse_get_num_records - get the number of records

## Synopsis

**#include <auparse.h>**

unsigned int auparse_get_num_records(auparse_state_t *au);

## Description

auparse_get_num_records gets the number of records in the current event.

## Return Value

Returns 0 if an error occurs; otherwise, the number of records.

## See Also

***[auparse_next_record](https://linux.die.net/man/3/auparse_next_record)** (3)* .

## Author

Steve Grubb

## Referenced By

**[auparse_goto_record_num](https://linux.die.net/man/3/auparse_goto_record_num)** (3)