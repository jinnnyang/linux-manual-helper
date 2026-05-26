---
title: "auparse_next_record(3): move record cursor - Linux man page"
source: "https://linux.die.net/man/3/auparse_next_record"
---

# auparse_next_record(3) - Linux man page

## Name

auparse_next_record - move record cursor

## Synopsis

**#include <auparse.h>**

int auparse_next_record(auparse_state_t *au);

## Description

auparse_next_record will move the internal library cursors to point to the next record of the current event. You should not call this function from a feed interface callback function. Doing so will deadlock the code. In that scenario, you should check the number of records in the current event with auparse_get_num_records and only call this if there are more records.

## Return Value

Returns -1 if an error occurs, 0 if no more records in current event, or 1 for success.

## See Also

***[auparse_next_event](https://linux.die.net/man/3/auparse_next_event)** (3)* , ***[auparse_get_num_records](https://linux.die.net/man/3/auparse_get_num_records)** (3)* .

## Author

Steve Grubb

## Referenced By

**[auparse_first_record](https://linux.die.net/man/3/auparse_first_record)** (3), **[auparse_get_filename](https://linux.die.net/man/3/auparse_get_filename)** (3), **[auparse_get_line_number](https://linux.die.net/man/3/auparse_get_line_number)** (3), **[auparse_get_num_fields](https://linux.die.net/man/3/auparse_get_num_fields)** (3), **[auparse_get_record_text](https://linux.die.net/man/3/auparse_get_record_text)** (3), **[auparse_get_type](https://linux.die.net/man/3/auparse_get_type)** (3), **[auparse_goto_record_num](https://linux.die.net/man/3/auparse_goto_record_num)** (3), **[auparse_next_field](https://linux.die.net/man/3/auparse_next_field)** (3)