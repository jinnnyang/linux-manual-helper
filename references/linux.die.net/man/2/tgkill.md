---
title: "tgkill(2): send signal to thread - Linux man page"
source: "https://linux.die.net/man/2/tgkill"
---

# tgkill(2) - Linux man page

## Name

tkill, tgkill - send a signal to a thread

## Synopsis

```
int tkill(int tid, int sig);
int tgkill(int tgid, int tid, int sig);
```

*Note* : There are no glibc wrappers for these system calls; see NOTES.

## Description

**tgkill** () sends the signal *sig* to the thread with the thread ID *tid* in the thread group *tgid* . (By contrast, ***[kill](https://linux.die.net/man/2/kill)** (2)* can only be used to send a signal to a process (i.e., thread group) as a whole, and the signal will be delivered to an arbitrary thread within that process.)

**tkill** () is an obsolete predecessor to **tgkill** (). It only allows the target thread ID to be specified, which may result in the wrong thread being signaled if a thread terminates and its thread ID is recycled. Avoid using this system call.

If *tgid* is specified as -1, **tgkill** () is equivalent to **tkill** ().

These are the raw system call interfaces, meant for internal thread library use.

## Return Value

On success, zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EINVAL**
: An invalid thread ID, thread group ID, or signal was specified.

**EPERM**
: Permission denied. For the required permissions, see ***[kill](https://linux.die.net/man/2/kill)** (2)* .

**ESRCH**
: No process with the specified thread ID (and thread group ID) exists.

## Versions

**tkill** () is supported since Linux 2.4.19 / 2.5.4. **tgkill** () was added in Linux 2.5.75.

## Conforming to

**tkill** () and **tgkill** () are Linux-specific and should not be used in programs that are intended to be portable.

## Notes

See the description of **CLONE_THREAD** in ***[clone](https://linux.die.net/man/2/clone)** (2)* for an explanation of thread groups.

Glibc does not provide wrappers for these system calls; call them using ***[syscall](https://linux.die.net/man/2/syscall)** (2)* .

## See Also

***[clone](https://linux.die.net/man/2/clone)** (2)* , ***[gettid](https://linux.die.net/man/2/gettid)** (2)* , ***[kill](https://linux.die.net/man/2/kill)** (2)* , ***[rt_sigqueueinfo](https://linux.die.net/man/2/rt_sigqueueinfo)** (2)*

## Referenced By

**[ptrace](https://linux.die.net/man/2/ptrace)** (2), **[raise](https://linux.die.net/man/3/raise)** (3), **[sigaction](https://linux.die.net/man/2/sigaction)** (2), **[signal](https://linux.die.net/man/7/signal)** (7)