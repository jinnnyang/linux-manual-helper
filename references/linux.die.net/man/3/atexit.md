---
title: atexit(3) - Linux man page
source: "https://linux.die.net/man/3/atexit"
---

# atexit(3) - Linux man page

## Name

atexit - register a function to be called at normal process termination

## Synopsis

```
#include <stdlib.h>
int atexit(void (*function)(void));
```

## Description

The **atexit** () function registers the given *function* to be called at normal process termination, either via ***[exit](https://linux.die.net/man/3/exit)** (3)* or via return from the program's *main* (). Functions so registered are called in the reverse order of their registration; no arguments are passed.

The same function may be registered multiple times: it is called once for each registration.

POSIX.1-2001 requires that an implementation allow at least **ATEXIT_MAX** (32) such functions to be registered. The actual limit supported by an implementation can be obtained using ***[sysconf](https://linux.die.net/man/3/sysconf)** (3)* .

When a child process is created via ***[fork](https://linux.die.net/man/2/fork)** (2)* , it inherits copies of its parent's registrations. Upon a successful call to one of the ***[exec](https://linux.die.net/man/3/exec)** (3)* functions, all registrations are removed.

## Return Value

The **atexit** () function returns the value 0 if successful; otherwise it returns a nonzero value.

## Conforming to

SVr4, 4.3BSD, C89, C99, POSIX.1-2001.

## Notes

Functions registered using **atexit** () (and ***[on_exit](https://linux.die.net/man/3/on_exit)** (3)* ) are not called if a process terminates abnormally because of the delivery of a signal.

If one of the functions registered functions calls **[_exit](https://linux.die.net/man/2/_exit)** (2), then any remaining functions are not invoked, and the other process termination steps performed by ***[exit](https://linux.die.net/man/3/exit)** (3)* are not performed.

POSIX.1-2001 says that the result of calling ***[exit](https://linux.die.net/man/3/exit)** (3)* more than once (i.e., calling ***[exit](https://linux.die.net/man/3/exit)** (3)* within a function registered using **atexit** ()) is undefined. On some systems (but not Linux), this can result in an infinite recursion; portable programs should not invoke ***[exit](https://linux.die.net/man/3/exit)** (3)* inside a function registered using **atexit** ().

The **atexit** () and ***[on_exit](https://linux.die.net/man/3/on_exit)** (3)* functions register functions on the same list: at normal process termination, the registered functions are invoked in reverse order of their registration by these two functions.

POSIX.1-2001 says that the result is undefined if ***[longjmp](https://linux.die.net/man/3/longjmp)** (3)* is used to terminate execution of one of the functions registered **atexit** ().

### Linux notes

Since glibc 2.2.3, **atexit** () (and ***[on_exit](https://linux.die.net/man/3/on_exit)** (3)* ) can be used within a shared library to establish functions that are called when the shared library is unloaded.

## Example

```
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
void
bye(void)
{
    printf("That was all, folks\n");
}
int
main(void)
{
    long a;
    int i;
    a = sysconf(_SC_ATEXIT_MAX);
    printf("ATEXIT_MAX = %ld\n", a);
    i = atexit(bye);
    if (i != 0) {
        fprintf(stderr, "cannot set exit function\n");
        exit(EXIT_FAILURE);
    }
    exit(EXIT_SUCCESS);
}
```

## See Also

**[_exit](https://linux.die.net/man/2/_exit)** (2), ***[exit](https://linux.die.net/man/3/exit)** (3)* , ***[on_exit](https://linux.die.net/man/3/on_exit)** (3)*

## Referenced By

**[dlopen](https://linux.die.net/man/3/dlopen)** (3), **[execve](https://linux.die.net/man/2/execve)** (2), **[exit](https://linux.die.net/man/2/exit)** (2), **[explain_exit](https://linux.die.net/man/3/explain_exit)** (3), **[guestfs](https://linux.die.net/man/3/guestfs)** (3), **[jemalloc](https://linux.die.net/man/3/jemalloc)** (3), **[kexit](https://linux.die.net/man/2/kexit)** (2), **[pmopenlog](https://linux.die.net/man/3/pmopenlog)** (3), **[pthread_exit](https://linux.die.net/man/3/pthread_exit)** (3)