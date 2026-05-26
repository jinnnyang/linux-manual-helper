---
title: capng_capability_to_name(3) - Linux man page
source: "https://linux.die.net/man/3/capng_capability_to_name"
---

# capng_capability_to_name(3) - Linux man page

## Name

capng_capability_to_name - convert capability integer to text

## Synopsis

**#include <cap-ng.h>**

const char *capng_capability_to_name(unsigned int capability);

## Description

capng_capabilityi_to_name will take the integer being passed and look it up to see what its text string representation would be. The integer being input must be in the valid range defined in linux/capabiliy.h. The string that is output is the same as the define text from linux/capabiliy.h with the CAP_ prefix removed and lower case. This is useful for taking integer representation and converting it to something more user friendly for display.

## Return Value

This returns a NULL pointer on failure and the correct string otherwise.

## See Also

***[capng_name_to_capability](https://linux.die.net/man/3/capng_name_to_capability)** (3)* , ***[capabilities](https://linux.die.net/man/7/capabilities)** (7)*

## Author

Steve Grubb