---
title: sigreturn(2) - Linux man page
source: "https://linux.die.net/man/2/sigreturn"
---

# sigreturn(2) - Linux man page

## Name

sigreturn - return from signal handler and cleanup stack frame

## Synopsis

**int sigreturn(unsigned long** *__unused* **);**

## Description

When the Linux kernel creates the stack frame for a signal handler, a call to **sigreturn** () is inserted into the stack frame so that upon return from the signal handler, **sigreturn** () will be called.

This **sigreturn** () call undoes everything that was done--changing the process's signal mask, switching stacks (see ***[sigaltstack](https://linux.die.net/man/2/sigaltstack)** (2)* )--in order to invoke the signal handler: it restores the process's signal mask, switches stacks, and restores the process's context (registers, processor flags), so that the process directly resumes execution at the point where it was interrupted by the signal.

## Return Value

**sigreturn** () never returns.

## Files

/usr/src/linux/arch/i386/kernel/signal.c  
/usr/src/linux/arch/alpha/kernel/entry.S

## Conforming to

**sigreturn** () is specific to Linux and should not be used in programs intended to be portable.

## Notes

The **sigreturn** () call is used by the kernel to implement signal handlers. It should **never** be called directly. Better yet, the specific use of the *__unused* argument varies depending on the architecture.

## See Also

***[kill](https://linux.die.net/man/2/kill)** (2)* , ***[sigaltstack](https://linux.die.net/man/2/sigaltstack)** (2)* , ***[signal](https://linux.die.net/man/2/signal)** (2)* , ***[signal](https://linux.die.net/man/7/signal)** (7)*

## Referenced By

**[prctl](https://linux.die.net/man/2/prctl)** (2)