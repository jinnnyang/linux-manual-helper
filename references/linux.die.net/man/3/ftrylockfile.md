---
title: "ftrylockfile(3): lock FILE for stdio - Linux man page"
source: "https://linux.die.net/man/3/ftrylockfile"
---

# ftrylockfile(3) - Linux man page

## Name

flockfile, ftrylockfile, funlockfile - lock FILE for stdio

## Synopsis

```
#include <stdio.h>

void flockfile(FILE *  filehandle  );
int ftrylockfile(FILE *  filehandle  );
void funlockfile(FILE *  filehandle  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

All functions shown above:
: _POSIX_C_SOURCE >= 1 || _XOPEN_SOURCE || _BSD_SOURCE || _SVID_SOURCE || _POSIX_SOURCE

## Description

The stdio functions are thread-safe. This is achieved by assigning to each *FILE* object a lockcount and (if the lockcount is nonzero) an owning thread. For each library call, these functions wait until the *FILE* object is no longer locked by a different thread, then lock it, do the requested I/O, and unlock the object again.

(Note: this locking has nothing to do with the file locking done by functions like **[flock](https://linux.die.net/man/2/flock)** (2) and **[lockf](https://linux.die.net/man/3/lockf)** (3).)

All this is invisible to the C-programmer, but there may be two reasons to wish for more detailed control. On the one hand, maybe a series of I/O actions by one thread belongs together, and should not be interrupted by the I/O of some other thread. On the other hand, maybe the locking overhead should be avoided for greater efficiency.

To this end, a thread can explicitly lock the *FILE* object, then do its series of I/O actions, then unlock. This prevents other threads from coming in between. If the reason for doing this was to achieve greater efficiency, one does the I/O with the nonlocking versions of the stdio functions: with **[getc_unlocked](https://linux.die.net/man/3/getc_unlocked)** (3) and **[putc_unlocked](https://linux.die.net/man/3/putc_unlocked)** (3) instead of **[getc](https://linux.die.net/man/3/getc)** (3) and **[putc](https://linux.die.net/man/3/putc)** (3).

The **flockfile** () function waits for **filehandle* to be no longer locked by a different thread, then makes the current thread owner of **filehandle* , and increments the lockcount.

The **funlockfile** () function decrements the lock count.

The **ftrylockfile** () function is a nonblocking version of **flockfile** (). It does nothing in case some other thread owns **filehandle* , and it obtains ownership and increments the lockcount otherwise.

## Return Value

The **ftrylockfile** () function returns zero for success (the lock was obtained), and nonzero for failure.

## Errors

None.

## Conforming To

POSIX.1-2001.

## Availability

These functions are available when **_POSIX_THREAD_SAFE_FUNCTIONS** is defined. They are in libc since libc 5.1.1 and in glibc since glibc 2.0.

## See Also

**[unlocked_stdio](https://linux.die.net/man/3/unlocked_stdio)** (3)