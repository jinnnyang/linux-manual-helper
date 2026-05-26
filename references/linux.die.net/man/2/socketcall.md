---
title: "socketcall(2): socket system calls - Linux man page"
source: "https://linux.die.net/man/2/socketcall"
---

# socketcall(2) - Linux man page

## Name

socketcall - socket system calls

## Synopsis

**int socketcall(int** *call* **, unsigned long *** *args* **);**

## Description

**socketcall** () is a common kernel entry point for the socket system calls. *call* determines which socket function to invoke. *args* points to a block containing the actual arguments, which are passed through to the appropriate call.

User programs should call the appropriate functions by their usual names. Only standard library implementors and kernel hackers need to know about **socketcall** ().

## Conforming to

This call is specific to Linux, and should not be used in programs intended to be portable.

## Notes

On a some architectures--for example, x86-64 and ARM--there is no **socketcall** () system call; instead ***[socket](https://linux.die.net/man/2/socket)** (2)* , ***[accept](https://linux.die.net/man/2/accept)** (2)* , ***[bind](https://linux.die.net/man/2/bind)** (2)* , and so on really are implemented as separate system calls.

## See Also

***[accept](https://linux.die.net/man/2/accept)** (2)* , ***[bind](https://linux.die.net/man/2/bind)** (2)* , ***[connect](https://linux.die.net/man/2/connect)** (2)* , ***[getpeername](https://linux.die.net/man/2/getpeername)** (2)* , ***[getsockname](https://linux.die.net/man/2/getsockname)** (2)* , ***[getsockopt](https://linux.die.net/man/2/getsockopt)** (2)* , ***[listen](https://linux.die.net/man/2/listen)** (2)* , ***[recv](https://linux.die.net/man/2/recv)** (2)* , ***[recvfrom](https://linux.die.net/man/2/recvfrom)** (2)* , ***[recvmsg](https://linux.die.net/man/2/recvmsg)** (2)* , ***[send](https://linux.die.net/man/2/send)** (2)* , ***[sendmsg](https://linux.die.net/man/2/sendmsg)** (2)* , ***[sendto](https://linux.die.net/man/2/sendto)** (2)* , ***[setsockopt](https://linux.die.net/man/2/setsockopt)** (2)* , ***[shutdown](https://linux.die.net/man/2/shutdown)** (2)* , ***[socket](https://linux.die.net/man/2/socket)** (2)* , ***[socketpair](https://linux.die.net/man/2/socketpair)** (2)*

## Referenced By

**[syscalls](https://linux.die.net/man/2/syscalls)** (2)