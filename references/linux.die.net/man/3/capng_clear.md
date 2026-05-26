---
title: "capng_clear(3): clear chosen capabilities set - Linux man page"
source: "https://linux.die.net/man/3/capng_clear"
---

# capng_clear(3) - Linux man page

## Name

capng_clear - clear chosen capabilities set

## Synopsis

**#include <cap-ng.h>**

void capng_clear(capng_select_t set);

## Description

capng_clear sets to 0 all bits in the selected posix capabilities set. The options are CAPNG_SELECT_CAPS for the traditional capabilities, CAPNG_SELECT_BOUNDS for the bounding set, or CAPNG_SELECT_BOTH if clearing both is desired.

## Return Value

None.

## See Also

***[capabilities](https://linux.die.net/man/7/capabilities)** (7)*

## Author

Steve Grubb