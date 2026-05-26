---
title: libval_shim(3) - Linux man page
source: "https://linux.die.net/man/3/libval_shim"
---

# libval_shim(3) - Linux man page

## Name

```
The Validator Shim Library
```

## Description

The validator shim library ( *libval_shim.so* ) is a shared library designed to be dynamically loaded using the ' LD_PRELOAD ' mechanism ( ***[ld.so](https://linux.die.net/man/8/ld.so)** (8)* ) supported on linux and various other unix-like platforms. The shim library implements wrappers for a number of DNS related functions and in turn calls equivalent DNSSEC-aware validating functions from ***[libval](https://linux.die.net/man/3/libval)** (3)* , mapping the results to return codes recognized by the original functions. In this way a wide variety of applications can be made DNSSEC aware without code changes and recompilation.

The method of mapping return codes assumes that any 'untrusted' or failure result from the ***[libval](https://linux.die.net/man/3/libval)** (3)* function is reflected as a failure to the original calling function.

*Usage:*

To load the library set LD_PRELOAD variable within the environment of the the target application prior to execution:

*Validation Policy:*

The validator shim library will create a policy context and cache it for all subsequent ***[libval](https://linux.die.net/man/3/libval)** (3)* calls. A *NULL* policy label will be passed to create the context. The policy is chosen according to rules defined for ***[libval](https://linux.die.net/man/3/libval)** (3)* .

See ***dnsval.conf** (1)* for information on policy labels and definition.

*Logging:*

Logging for the ***[libval](https://linux.die.net/man/3/libval)** (3)* functions may be enabled in the shim library by setting an environment variable.

See ***[dt-validate](https://linux.die.net/man/1/dt-validate)** (1)* for specifics.

## Notes

**setuid/setgid programs**

setuid and setgid root programs (e.g., ***[ping](https://linux.die.net/man/8/ping)** (8)* ) do not honor the LD_PRELOAD setting. These application may still use the LD_PRELOAD mechanism when run directly from a root shell.

## Copyright

Copyright 2004-2012 SPARTA , Inc. All rights reserved. See the COPYING file included with the dnssec-tools package for details.

## Authors

G. S. Marzot

## See Also

***[libsres](https://linux.die.net/man/3/libsres)** (3)* , ***[libval](https://linux.die.net/man/3/libval)** (3)* , ***dnsval.conf** (1)* , ***[gethostbyname](https://linux.die.net/man/3/gethostbyname)** (3)*

***[gethostbyaddr](https://linux.die.net/man/3/gethostbyaddr)** (3)* , ***[getnameinfo](https://linux.die.net/man/3/getnameinfo)** (3)* , ***[getaddrinfo](https://linux.die.net/man/3/getaddrinfo)** (3)* , ***[res_query](https://linux.die.net/man/3/res_query)** (3)*