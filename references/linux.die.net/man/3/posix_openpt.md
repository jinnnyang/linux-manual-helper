---
title: "posix_openpt(3): open pseudoterminal device - Linux man page"
source: "https://linux.die.net/man/3/posix_openpt"
---

# posix_openpt(3) - Linux man page

## Name

posix_openpt - open a pseudoterminal device

## Synopsis

```
#include <stdlib.h>
#include <fcntl.h>

int posix_openpt(int   flags  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**posix_openpt** (): _XOPEN_SOURCE >= 600

## Description

The **posix_openpt** () function opens an unused pseudoterminal master device, returning a file descriptor that can be used to refer to that device.

The *flags* argument is a bit mask that ORs together zero or more of the following flags:

**O_RDWR**

Open the device for both reading and writing. It is usual to specify this flag.
**O_NOCTTY**
: Do not make this device the controlling terminal for the process.

## Return Value

On success, **posix_openpt** () returns a nonnegative file descriptor which is the lowest numbered unused descriptor. On failure, -1 is returned, and *errno* is set to indicate the error.

## Errors

See **[open](https://linux.die.net/man/2/open)** (2).

## Versions

Glibc support for **posix_openpt** () has been provided since version 2.2.1.

## Conforming To

**posix_openpt** () is part of the UNIX 98 pseudoterminal support (see **[pts](https://linux.die.net/man/4/pts)** (4)). This function is specified in POSIX.1-2001.

## Notes

The **posix_openpt** () function is a recent invention in POSIX. Some UNIX implementations that support System V (aka UNIX 98) pseudoterminals don't have this function, but it is easy to implement:

: 
  ```
  int
  posix_openpt(int flags)
  {
      return open("/dev/ptmx", flags);
  }
  ```

Calling **posix_openpt** () creates a pathname for the corresponding pseudoterminal slave device. The pathname of the slave device can be obtained using **[ptsname](https://linux.die.net/man/3/ptsname)** (3). The slave device pathname exists only as long as the master device is open.

## See Also

**[open](https://linux.die.net/man/2/open)** (2), **[getpt](https://linux.die.net/man/3/getpt)** (3), **[grantpt](https://linux.die.net/man/3/grantpt)** (3), **[ptsname](https://linux.die.net/man/3/ptsname)** (3), **[unlockpt](https://linux.die.net/man/3/unlockpt)** (3), **[pts](https://linux.die.net/man/4/pts)** (4), **[pty](https://linux.die.net/man/7/pty)** (7)