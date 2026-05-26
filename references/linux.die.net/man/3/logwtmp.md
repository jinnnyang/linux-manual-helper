---
title: "logwtmp(3): append entry to wtmp file - Linux man page"
source: "https://linux.die.net/man/3/logwtmp"
---

# logwtmp(3) - Linux man page

## Name

updwtmp, logwtmp - append an entry to the wtmp file

## Synopsis

```
#include <utmp.h>
void updwtmp(const char *wtmp_file, const struct utmp *ut);
void logwtmp(const char *line, const char *name", const char *" host );
```

## Description

**updwtmp** () appends the utmp structure *ut* to the wtmp file.

**logwtmp** () constructs a utmp structure using *line* , *name* , *host* , current time and current process ID. Then it calls **updwtmp** () to append the structure to the wtmp file.

## Files

*/var/log/wtmp*
: database of past user logins

## Conforming to

Not in POSIX.1-2001. Present on Solaris, NetBSD, and perhaps other systems.

## Availability

Both functions are available under glibc2, but not under libc5. However, **logwtmp** () used to occur in the old libbsd. These days, the **logwtmp** () function is included in libutil. (Hence you'll need to add *-lutil* to your compiler command line to get it.)

## Notes

For consistency with the other "utmpx" functions (see ***[getutxent](https://linux.die.net/man/3/getutxent)** (3)* ), glibc provides (since version 2.1):

```
#include <utmpx.h>
void updwtmpx (const char *wtmpx_file, const struct utmpx *utx);
```

This function performs the same task as **updwtmp** (), but differs in that it takes a *utmpx* structure as its last argument.

## See Also

***[getutxent](https://linux.die.net/man/3/getutxent)** (3)* , ***[wtmp](https://linux.die.net/man/5/wtmp)** (5)*

## Referenced By

**[utmp](https://linux.die.net/man/5/utmp)** (5)