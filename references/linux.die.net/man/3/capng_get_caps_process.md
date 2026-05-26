---
title: capng_get_caps_process(3) - Linux man page
source: "https://linux.die.net/man/3/capng_get_caps_process"
---

# capng_get_caps_process(3) - Linux man page

## Name

capng_get_caps_process - get the capabilities from a process

## Synopsis

**#include <cap-ng.h>**

int capng_get_caps_process(void);

## Description

capng_get_caps_process will get the capabilities and bounding set of the pid stored inside libcap-ng's state table. The default is the pid of the running process. This can be changed by using the capng_setpid function.

## Return Value

This returns 0 on success and -1 on failure.

## Notes

If you are doing multi-threaded programming, calling this function will only get capabilities on the calling thread. If you want to get overall capabilities for a multi-threaded process, you can only do that before creating any threads. Afterwards, threads may be able to independantly set capabilities.

## See Also

***[capng_setpid](https://linux.die.net/man/3/capng_setpid)** (3)* , ***[capabilities](https://linux.die.net/man/7/capabilities)** (7)*

## Author

Steve Grubb

## Referenced By

**[capng_have_capabilities](https://linux.die.net/man/3/capng_have_capabilities)** (3), **[capng_have_capability](https://linux.die.net/man/3/capng_have_capability)** (3)