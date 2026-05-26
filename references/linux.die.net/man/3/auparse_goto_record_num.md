---
title: auparse_goto_record_num(3) - Linux man page
source: "https://linux.die.net/man/3/auparse_goto_record_num"
---

# auparse_goto_record_num(3) - Linux man page

## Name

auparse_goto_record_num - move record cursor to specific record

## Synopsis

**#include <auparse.h>**

int auparse_goto_record_num(auparse_state_t *au, unsigned int num);

## Description

auparse_goto_record_num will move the internal library cursors to point to a specific physical record number. Records within the same event are numbered starting from 0. This is generally not needed but there are some cases where one may want precise control over the exact record being looked at.

## Return Value

Returns 0 on error or 1 for success.

## See Also

***[auparse_get_num_records](https://linux.die.net/man/3/auparse_get_num_records)** (3)* , ***[auparse_next_record](https://linux.die.net/man/3/auparse_next_record)** (3)* .

## Author

Steve Grubb