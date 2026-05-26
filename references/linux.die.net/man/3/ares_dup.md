---
title: "ares_dup(3): Duplicate resolver channel - Linux man page"
source: "https://linux.die.net/man/3/ares_dup"
---

# ares_dup(3) - Linux man page

## Name

ares_dup - Duplicate a resolver channel

## Synopsis

```
#include <ares.h>int ares_dup(ares_channel *dest, ares_channel source)
```

## Description

The *****ares_dup** (3)*** function duplicates an existing communications channel for name service lookups. If it returns successfully, *****ares_dup** (3)*** will set the variable pointed to by *dest* to a handle used to identify the name service channel. The caller should invoke ***[ares_destroy](https://linux.die.net/man/3/ares_destroy)** (3)* on the handle when the channel is no longer needed.

The **ares_dup_options** function also initializes a name service channel, with additional options set exactly as the *source* channel has them configured.

## See Also

*****[ares_destroy](https://linux.die.net/man/3/ares_destroy)** (3)*** **,** *****[ares_init](https://linux.die.net/man/3/ares_init)** (3)*** **,** *****[ares_library_init](https://linux.die.net/man/3/ares_library_init)** (3)***

## Availability

***ares_dup** (3)* was added in c-ares 1.6.0

## Author

Daniel Stenberg

## Referenced By

**[ares_save_options](https://linux.die.net/man/3/ares_save_options)** (3)