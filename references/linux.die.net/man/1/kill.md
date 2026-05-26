---
title: "kill(1): terminate process - Linux man page"
source: "https://linux.die.net/man/1/kill"
---

# kill(1) - Linux man page

## Name

kill - terminate a process

## Synopsis

**kill** [ **-s** *signal* | **-p** ] [ **--** ] *pid* ... **  
kill -l** [ *signal* ]

## Description

The command **kill** sends the specified signal to the specified process or process group. If no signal is specified, the TERM signal is sent. The TERM signal will kill processes which do not catch this signal. For other processes, it may be necessary to use the KILL (9) signal, since this signal cannot be caught.

Most modern shells have a builtin kill function, with a usage rather similar to that of the command described here. The '-a' and '-p' options, and the possibility to specify pids by command name is a local extension.

If sig is 0, then no signal is sent, but error checking is still performed.

## Options

*pid* ...

Specify the list of processes that **kill** should signal. Each *pid* can be one of five things:
: 
  *n*
  
  where *n* is larger than 0. The process with pid *n* will be signaled.
  
  **0**
  
  All processes in the current process group are signaled.
  
  **-1**
  
  All processes with pid larger than 1 will be signaled.
  
  **-** *n*
  
  where *n* is larger than 1. All processes in process group *n* are signaled. When an argument of the form '-n' is given, and it is meant to denote a process group, either the signal must be specified first, or the argument must be preceded by a '--' option, otherwise it will be taken as the signal to send.
: *commandname*

All processes invoked using that name will be signaled.

**-s** *signal*
: Specify the signal to send. The signal may be given as a signal name or number.

**-l**

Print a list of signal names. These are found in *[/usr/include/linux/signal.h](https://linux.die.net/include/linux/signal.h)*

**-a**

Do not restrict the commandname-to-pid conversion to processes with the same uid as the present process.

**-p**

Specify that **kill** should only print the process id (pid) of the named processes, and not send any signals.

## See Also

**[bash](https://linux.die.net/man/1/bash)** (1), **[tcsh](https://linux.die.net/man/1/tcsh)** (1), **[kill](https://linux.die.net/man/2/kill)** (2), **[sigvec](https://linux.die.net/man/2/sigvec)** (2), **[signal](https://linux.die.net/man/7/signal)** (7)

## Author

Taken from BSD 4.4. The ability to translate process names to process ids was added by Salvatore Valente <[svalente@mit.edu](mailto:svalente@mit.edu)>.

## Availability

The kill command is part of the util-linux-ng package and is available from [ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/](ftp://ftp.kernel.org/pub/linux/utils/util-linux-ng/).

## Referenced By

**[3proxy](https://linux.die.net/man/8/3proxy)** (8), **[darkstat](https://linux.die.net/man/8/darkstat)** (8), **[forktest](https://linux.die.net/man/6/forktest)** (6), **[fuser](https://linux.die.net/man/1/fuser)** (1), **[hboot](https://linux.die.net/man/1/hboot)** (1), **[killall](https://linux.die.net/man/1/killall)** (1), **[lamhalt](https://linux.die.net/man/1/lamhalt)** (1), **[lamwipe](https://linux.die.net/man/1/lamwipe)** (1), **[ldattach](https://linux.die.net/man/8/ldattach)** (8), **[lp5250d](https://linux.die.net/man/1/lp5250d)** (1), **[lsof](https://linux.die.net/man/8/lsof)** (8), **[miau](https://linux.die.net/man/1/miau)** (1), **[nxtvepg](https://linux.die.net/man/1/nxtvepg)** (1), **[pgrep](https://linux.die.net/man/1/pgrep)** (1), **[pmsignal](https://linux.die.net/man/1/pmsignal)** (1), **[sge_checkpoint](https://linux.die.net/man/5/sge_checkpoint)** (5), **[sge_conf](https://linux.die.net/man/5/sge_conf)** (5), **[sge_queue_conf](https://linux.die.net/man/5/sge_queue_conf)** (5), **[sigaction](https://linux.die.net/man/2/sigaction)** (2), **[signal](https://linux.die.net/man/2/signal)** (2), **[skill](https://linux.die.net/man/1/skill)** (1), **[tcpdump](https://linux.die.net/man/8/tcpdump)** (8), **[tgif](https://linux.die.net/man/1/tgif)** (1), **[thttpd](https://linux.die.net/man/8/thttpd)** (8), **[timeout](https://linux.die.net/man/1/timeout)** (1), **[uucico](https://linux.die.net/man/8/uucico)** (8)