---
title: ausearch_next_event(3) - Linux man page
source: "https://linux.die.net/man/3/ausearch_next_event"
---

# ausearch_next_event(3) - Linux man page

## Name

ausearch_next_event - find the next event that meets search criteria

## Synopsis

**#include <auparse.h>**

int ausearch_next_event(auparse_state_t *au);

## Description

ausearch_next_event will scan the input source and evaluate whether any record in an event contains the data being searched for. Evaluation is done at the record level.

## Return Value

Returns -1 if an error occurs, 0 if no matches, and 1 for success.

## See Also

***[ausearch_add_item](https://linux.die.net/man/3/ausearch_add_item)** (3)* , ***[ausearch_add_regex](https://linux.die.net/man/3/ausearch_add_regex)** (3)* , ***[ausearch_set_stop](https://linux.die.net/man/3/ausearch_set_stop)** (3)* .

## Author

Steve Grubb

## Referenced By

**[ausearch_add_expression](https://linux.die.net/man/3/ausearch_add_expression)** (3), **[ausearch_add_interpreted_item](https://linux.die.net/man/3/ausearch_add_interpreted_item)** (3), **[ausearch_add_timestamp_item](https://linux.die.net/man/3/ausearch_add_timestamp_item)** (3)