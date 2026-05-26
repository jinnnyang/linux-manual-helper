---
title: "_exit(2): terminate calling process - Linux man page"
source: "https://linux.die.net/man/2/_exit"
---

# _exit(2) - Linux man page

## Name

_exit, _Exit - terminate the calling process

## Synopsis

**#include <[unistd.h](https://linux.die.net/include/unistd.h)>**

**void _exit(int** *status* **);**

**#include <[stdlib.h](https://linux.die.net/include/stdlib.h)>**

**void _Exit(int** *status* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**_Exit** ():
: _XOPEN_SOURCE >= 600 || _ISOC99_SOURCE || _POSIX_C_SOURCE >= 200112L;  
  or *cc -std=c99*

## Description

The function **_exit** () terminates the calling process "immediately". Any open file descriptors belonging to the process are closed; any children of the process are inherited by process 1, *init* , and the process's parent is sent a **SIGCHLD** signal.

The value *status* is returned to the parent process as the process's exit status, and can be collected using one of the **[wait](https://linux.die.net/man/2/wait)** (2) family of calls.

The function **_Exit** () is equivalent to **_exit** ().

## Return Value

These functions do not return.

## Conforming To

SVr4, POSIX.1-2001, 4.3BSD. The function **_Exit** () was introduced by C99.

## Notes

For a discussion on the effects of an exit, the transmission of exit status, zombie processes, signals sent, and so on, see **[exit](https://linux.die.net/man/3/exit)** (3).

The function **_exit** () is like **[exit](https://linux.die.net/man/3/exit)** (3), but does not call any functions registered with **[atexit](https://linux.die.net/man/3/atexit)** (3) or **[on_exit](https://linux.die.net/man/3/on_exit)** (3). Whether it flushes standard I/O buffers and removes temporary files created with **[tmpfile](https://linux.die.net/man/3/tmpfile)** (3) is implementation-dependent. On the other hand, **_exit** () does close open file descriptors, and this may cause an unknown delay, waiting for pending output to finish. If the delay is undesired, it may be useful to call functions like **[tcflush](https://linux.die.net/man/3/tcflush)** (3) before calling **_exit** (). Whether any pending I/O is canceled, and which pending I/O may be canceled upon **_exit** (), is implementation-dependent.

In glibc up to version 2.3, the **_exit** () wrapper function invoked the kernel system call of the same name. Since glibc 2.3, the wrapper function invokes **[exit_group](https://linux.die.net/man/2/exit_group)** (2), in order to terminate all of the threads in a process.

## See Also

**[execve](https://linux.die.net/man/2/execve)** (2), **[exit_group](https://linux.die.net/man/2/exit_group)** (2), **[fork](https://linux.die.net/man/2/fork)** (2), **[kill](https://linux.die.net/man/2/kill)** (2), **[wait](https://linux.die.net/man/2/wait)** (2), **[wait4](https://linux.die.net/man/2/wait4)** (2), **[waitpid](https://linux.die.net/man/2/waitpid)** (2), **[atexit](https://linux.die.net/man/3/atexit)** (3), **[exit](https://linux.die.net/man/3/exit)** (3), **[on_exit](https://linux.die.net/man/3/on_exit)** (3), **[termios](https://linux.die.net/man/3/termios)** (3)

## Referenced By

**[cdecl](https://linux.die.net/man/1/cdecl)** (1), **[clone](https://linux.die.net/man/2/clone)** (2), **[daemon](https://linux.die.net/man/3/daemon)** (3), **[expect](https://linux.die.net/man/1/expect)** (1), **[prctl](https://linux.die.net/man/2/prctl)** (2), **[ptrace](https://linux.die.net/man/2/ptrace)** (2), **[setsid](https://linux.die.net/man/2/setsid)** (2), **[shmat](https://linux.die.net/man/2/shmat)** (2), **[vfork](https://linux.die.net/man/2/vfork)** (2)