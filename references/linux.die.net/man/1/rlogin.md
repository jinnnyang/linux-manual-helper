---
title: "rlogin(1): remote login - Linux man page"
source: "https://linux.die.net/man/1/rlogin"
---

# rlogin(1) - Linux man page

## Name

**rlogin** - remote login

## Synopsis

*rlogin* [ **-8EKLdx** ] [ **-e** *char* ] [ **-l** *username* ] *host*

## Description

**Rlogin** starts a terminal session on a remote host *host* .

The standard Berkeley *rhosts* authorization mechanism is used. The options are as follows:

```
-8 '      The  -8  option allows an eight-bit input data path at all times;otherwise parity bits are stripped except when the remote side'sstop and start characters are other than ^S/^Q .
```

**-E** ' The **-E** option stops any character from being recognized as an escape character. When used with the **-8** option, this provides a completely transparent connection.

**-L** ' The **-L** option allows the rlogin session to be run in ''litout'' (see **[tty](https://linux.die.net/man/4/tty)** (4)) mode.

**-d** ' The **-d** option turns on socket debugging (see **[setsockopt](https://linux.die.net/man/2/setsockopt)** (2)) on the TCP sockets used for communication with the remote host.

**-e** ' The **-e** option allows user specification of the escape character, which is ''~'' by default. This specification may be as a literal character, or as an octal value in the form \nnn.

A line of the form ''<escape char>.'' disconnects from the remote host. Similarly, the line ''<escape char>^Z'' will suspend the **rlogin** session, and ''<escape char><delayed-suspend char>'' suspends the send portion of the rlogin, but allows output from the remote system. By default, the tilde (''~'') character is the escape character, and normally control-Y (''^Y'') is the delayed-suspend character.

All echoing takes place at the remote site, so that (except for delays) the **rlogin** is transparent. Flow control via ^S/^Q and flushing of input and output on interrupts are handled properly.

## Environment

The following environment variable is utilized by **rlogin** :

```
TERM
```

Determines the user's terminal type.

## See Also

**[rsh](https://linux.die.net/man/1/rsh)** (1),

## History

The **rlogin** command appeared in 4.2BSD.

## Bugs

**Rlogin** will be replaced by **[telnet](https://linux.die.net/man/1/telnet)** (1) in the near future.

More of the environment should be propagated.

Linux NetKit (0.17) August 15, 1999 Linux NetKit (0.17)

## Referenced By

**[forward](https://linux.die.net/man/1/forward)** (1), **[gsisshd](https://linux.die.net/man/8/gsisshd)** (8), **[klogind](https://linux.die.net/man/8/klogind)** (8), **[login.krb5](https://linux.die.net/man/8/login.krb5)** (8), **[mirrordir](https://linux.die.net/man/1/mirrordir)** (1), **[passwd](https://linux.die.net/man/5/passwd)** (5), **[pty](https://linux.die.net/man/7/pty)** (7), **[qodem](https://linux.die.net/man/1/qodem)** (1), **[rcmd](https://linux.die.net/man/3/rcmd)** (3), **[rcp](https://linux.die.net/man/1/rcp)** (1), **[rlogind](https://linux.die.net/man/8/rlogind)** (8), **[secure-mcserv](https://linux.die.net/man/1/secure-mcserv)** (1), **[sshd](https://linux.die.net/man/8/sshd)** (8), **[submit](https://linux.die.net/man/1/submit)** (1), **[tty_ioctl](https://linux.die.net/man/4/tty_ioctl)** (4)