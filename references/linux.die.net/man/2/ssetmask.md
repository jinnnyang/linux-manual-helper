---
title: "ssetmask(2): change of signal mask - Linux man page"
source: "https://linux.die.net/man/2/ssetmask"
---

# ssetmask(2) - Linux man page

## Name

sgetmask, ssetmask - manipulation of signal mask (obsolete)

## Synopsis

**long sgetmask(void);**

**long ssetmask(long** *newmask* **);**

*Note* : There are no glibc wrappers for these system calls; see NOTES.

## Description

These system calls are obsolete. *Do not use them* ; use ***[sigprocmask](https://linux.die.net/man/2/sigprocmask)** (2)* instead.

**sgetmask** () returns the signal mask of the calling process.

**ssetmask** () sets the signal mask of the calling process to the value given in *newmask* . The previous signal mask is returned.

The signal masks dealt with by these two system calls are plain bit masks (unlike the *sigset_t* used by ***[sigprocmask](https://linux.die.net/man/2/sigprocmask)** (2)* ); use ***[sigmask](https://linux.die.net/man/3/sigmask)** (3)* to create and inspect these masks.

## Return Value

**sgetmask** () always successfully returns the signal mask. **ssetmask** () always succeeds, and returns the previous signal mask.

## Errors

These system calls always succeed.

## Conforming to

These system calls are Linux-specific.

## Notes

Glibc does not provide wrappers for these obsolete system calls; in the unlikely event that you want to call them, use ***[syscall](https://linux.die.net/man/2/syscall)** (2)* .

These system calls are unaware of signal numbers greater than 31 (i.e., real-time signals).

It is not possible to block **SIGSTOP** or **SIGKILL** .

## See Also

***[sigprocmask](https://linux.die.net/man/2/sigprocmask)** (2)* , ***[signal](https://linux.die.net/man/7/signal)** (7)*