---
title: "try-from(8): test program for tcp_wrapper - Linux man page"
source: "https://linux.die.net/man/8/try-from"
---

# try-from(8) - Linux man page

## Name

try-from - test program for the tcp_wrapper

## Synopsis

**try-from**

## Description

The **try-from** command can be called via a remote shell command to find out if the hostname and address are properly recognized by the **tcp_wrapper** library, if username lookup works, and (SysV only) if the TLI on top of IP heuristics work. Diagnostics are reported through ***[syslog](https://linux.die.net/man/3/syslog)** (3)* and redirected to stderr.

Example:

rsh host /some/where/try-from

## See Also

***[hosts_access](https://linux.die.net/man/5/hosts_access)** (5)* , ***[hosts_options](https://linux.die.net/man/5/hosts_options)** (5)* , ***[tcpd](https://linux.die.net/man/8/tcpd)** (8)*

## Author

Wietse Venema, Eindhoven University of Technology, The Netherlands.