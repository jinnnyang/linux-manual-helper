---
title: "capng_fill(3): fill chosen capabilities set - Linux man page"
source: "https://linux.die.net/man/3/capng_fill"
---

# capng_fill(3) - Linux man page

## Name

capng_fill - fill chosen capabilities set

## Synopsis

**#include <cap-ng.h>**

void capng_fill(capng_select_t set);

## Description

capng_fill sets all bits to a 1 in the selected posix capabilities set. The options are CAPNG_SELECT_CAPS for the traditional capabilities, CAPNG_SELECT_BOUNDS for the bounding set, or CAPNG_SELECT_BOTH if filling both is desired.

## Return Value

None.

## See Also

***[capabilities](https://linux.die.net/man/7/capabilities)** (7)*

## Author

Steve Grubb