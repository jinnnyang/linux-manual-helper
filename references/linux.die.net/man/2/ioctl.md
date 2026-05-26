---
title: "ioctl(2): control device - Linux man page"
source: "https://linux.die.net/man/2/ioctl"
---

# ioctl(2) - Linux man page

## Name

ioctl - control device

## Synopsis

**#include <[sys/ioctl.h](https://linux.die.net/include/sys/ioctl.h)>**

**int ioctl(int** *d* **, int** *request* **, ...);**

## Description

The **ioctl** () function manipulates the underlying device parameters of special files. In particular, many operating characteristics of character special files (e.g., terminals) may be controlled with **ioctl** () requests. The argument *d* must be an open file descriptor.

The second argument is a device-dependent request code. The third argument is an untyped pointer to memory. It's traditionally **char *** *argp* (from the days before **void *** was valid C), and will be so named for this discussion.

An **ioctl** () *request* has encoded in it whether the argument is an *in* parameter or *out* parameter, and the size of the argument *argp* in bytes. Macros and defines used in specifying an **ioctl** () *request* are located in the file *<[sys/ioctl.h](https://linux.die.net/include/sys/ioctl.h)>* .

## Return Value

Usually, on success zero is returned. A few **ioctl** () requests use the return value as an output parameter and return a nonnegative value on success. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EBADF**
: *d* is not a valid descriptor.

**EFAULT**
: *argp* references an inaccessible memory area.

**EINVAL**
: *Request* or *argp* is not valid.

**ENOTTY**
: *d* is not associated with a character special device.

**ENOTTY**
: The specified request does not apply to the kind of object that the descriptor *d* references.

## Conforming to

No single standard. Arguments, returns, and semantics of **ioctl** () vary according to the device driver in question (the call is used as a catch-all for operations that don't cleanly fit the UNIX stream I/O model). See ***[ioctl_list](https://linux.die.net/man/2/ioctl_list)** (2)* for a list of many of the known **ioctl** () calls. The **ioctl** () function call appeared in Version 7 AT&T UNIX.

## Notes

In order to use this call, one needs an open file descriptor. Often the ***[open](https://linux.die.net/man/2/open)** (2)* call has unwanted side effects, that can be avoided under Linux by giving it the **O_NONBLOCK** flag.

## See Also

***[execve](https://linux.die.net/man/2/execve)** (2)* , ***[fcntl](https://linux.die.net/man/2/fcntl)** (2)* , ***[ioctl_list](https://linux.die.net/man/2/ioctl_list)** (2)* , ***[open](https://linux.die.net/man/2/open)** (2)* , ***[sd](https://linux.die.net/man/4/sd)** (4)* , ***[tty](https://linux.die.net/man/4/tty)** (4)*

## Referenced By

**[apple2](https://linux.die.net/man/1/apple2)** (1), **[apple2](https://linux.die.net/man/6/apple2)** (6), **[arp](https://linux.die.net/man/7/arp)** (7), **[capabilities](https://linux.die.net/man/7/capabilities)** (7), **[console_ioctl](https://linux.die.net/man/4/console_ioctl)** (4), **[cstream](https://linux.die.net/man/1/cstream)** (1), **[dsp56k](https://linux.die.net/man/4/dsp56k)** (4), **[errno](https://linux.die.net/man/3/errno)** (3), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_ioctl](https://linux.die.net/man/3/explain_ioctl)** (3), **[explain_ioctl_or_die](https://linux.die.net/man/3/explain_ioctl_or_die)** (3), **[explain_lca2010](https://linux.die.net/man/1/explain_lca2010)** (1), **[fd](https://linux.die.net/man/4/fd)** (4), **[forkpty](https://linux.die.net/man/3/forkpty)** (3), **[haveged](https://linux.die.net/man/8/haveged)** (8), **[hwstamp_ctl](https://linux.die.net/man/8/hwstamp_ctl)** (8), **[if_nameindex](https://linux.die.net/man/3/if_nameindex)** (3), **[if_nametoindex](https://linux.die.net/man/3/if_nametoindex)** (3), **[ksh93](https://linux.die.net/man/1/ksh93)** (1), **[lp](https://linux.die.net/man/4/lp)** (4), **[mgettydefs](https://linux.die.net/man/4/mgettydefs)** (4), **[ntfsclone](https://linux.die.net/man/8/ntfsclone)** (8), **[perf_event_open](https://linux.die.net/man/2/perf_event_open)** (2), **[perlfunc](https://linux.die.net/man/1/perlfunc)** (1), **[phosphor](https://linux.die.net/man/1/phosphor)** (1), **[phosphor](https://linux.die.net/man/6/phosphor)** (6), **[pl](https://linux.die.net/man/1/pl)** (1), **[pty](https://linux.die.net/man/7/pty)** (7), **[random](https://linux.die.net/man/4/random)** (4), **[read](https://linux.die.net/man/2/read)** (2), **[rmt](https://linux.die.net/man/8/rmt)** (8), **[rtc](https://linux.die.net/man/4/rtc)** (4), **[sane-pint](https://linux.die.net/man/5/sane-pint)** (5), **[scrub](https://linux.die.net/man/1/scrub)** (1), **[select_tut](https://linux.die.net/man/2/select_tut)** (2), **[setsockopt](https://linux.die.net/man/2/setsockopt)** (2), **[signal](https://linux.die.net/man/7/signal)** (7), **[socket](https://linux.die.net/man/2/socket)** (2), **[socket](https://linux.die.net/man/7/socket)** (7), **[st](https://linux.die.net/man/4/st)** (4), **[tcgetsid](https://linux.die.net/man/3/tcgetsid)** (3), **[tcp](https://linux.die.net/man/7/tcp)** (7), **[termio](https://linux.die.net/man/7/termio)** (7), **[tty_ioctl](https://linux.die.net/man/4/tty_ioctl)** (4), **[udp](https://linux.die.net/man/7/udp)** (7), **[unix](https://linux.die.net/man/7/unix)** (7), **[vche](https://linux.die.net/man/1/vche)** (1), **[vcsa](https://linux.die.net/man/4/vcsa)** (4), **[write](https://linux.die.net/man/2/write)** (2)