---
title: "rsh(1): remote shell - Linux man page"
source: "https://linux.die.net/man/1/rsh"
---

# rsh(1) - Linux man page

## Name

**rsh** - remote shell

## Synopsis

**rsh** [ **-Kdnx** ] [ **-l** *username* ] *host* [command]

## Description

**Rsh** executes *command* on *host* .

**Rsh** copies its standard input to the remote command, the standard output of the remote command to its standard output, and the standard error of the remote command to its standard error. Interrupt, quit and terminate signals are propagated to the remote command; **rsh** normally terminates when the remote command does. The options are as follows:

```
-d '      The  -d  option turns on socket debugging (using  setsockopt (2))on the TCP sockets used for communication with the remote host.
```

**-l** ' By default, the remote username is the same as the local username. The **-l** option allows the remote name to be specified.

**-n** ' The **-n** option redirects input from the special device */dev/null* (see the *BUGS* section of this manual page).

If no *command* is specified, you will be logged in on the remote host using **[rlogin](https://linux.die.net/man/1/rlogin)** (1).

Shell metacharacters which are not quoted are interpreted on local machine, while quoted metacharacters are interpreted on the remote machine. For example, the command

rsh otherhost cat remotefile >> localfile

appends the remote file *remotefile* to the local file *localfile* , while

rsh otherhost cat remotefile ">>" other_remotefile

appends *remotefile* to *other_remotefile* .

## Files

```
/etc/hosts
```

: 
  ## See Also

**[rlogin](https://linux.die.net/man/1/rlogin)** (1),

## History

The **rsh** command appeared in 4.2BSD.

## Bugs

If you are using **[csh](https://linux.die.net/man/1/csh)** (1) and put a **rsh** in the background without redirecting its input away from the terminal, it will block even if no reads are posted by the remote command. If no input is desired you should redirect the input of **rsh** to */dev/null* using the **-n** option.

You cannot run an interactive command (like **rogue** (6) or **[vi](https://linux.die.net/man/1/vi)** (1)) using **rsh** ; use **[rlogin](https://linux.die.net/man/1/rlogin)** (1) instead.

Stop signals stop the local **rsh** process only; this is arguably wrong, but currently hard to fix for reasons too complicated to explain here.

Linux NetKit (0.17) August 15, 1999 Linux NetKit (0.17)

## Referenced By

**[buffer](https://linux.die.net/man/1/buffer)** (1), **[cdda2wav](https://linux.die.net/man/1/cdda2wav)** (1), **[cdrecord](https://linux.die.net/man/1/cdrecord)** (1), **[gsisshd](https://linux.die.net/man/8/gsisshd)** (8), **[hboot](https://linux.die.net/man/1/hboot)** (1), **[icedax](https://linux.die.net/man/1/icedax)** (1), **[inndstart](https://linux.die.net/man/8/inndstart)** (8), **[isoinfo](https://linux.die.net/man/1/isoinfo)** (1), **[isoinfo](https://linux.die.net/man/8/isoinfo)** (8), **[kshd](https://linux.die.net/man/8/kshd)** (8), **[lamexec](https://linux.die.net/man/1/lamexec)** (1), **[loadgo](https://linux.die.net/man/1/loadgo)** (1), **[mkxauth](https://linux.die.net/man/1/mkxauth)** (1), **[module](https://linux.die.net/man/1/module)** (1), **[passwd](https://linux.die.net/man/5/passwd)** (5), **[pdcp](https://linux.die.net/man/1/pdcp)** (1), **[pdsh](https://linux.die.net/man/1/pdsh)** (1), **[qodem](https://linux.die.net/man/1/qodem)** (1), **[rcmd](https://linux.die.net/man/3/rcmd)** (3), **[rcp](https://linux.die.net/man/1/rcp)** (1), **[rdist](https://linux.die.net/man/8/rdist)** (8), **[readcd](https://linux.die.net/man/1/readcd)** (1), **[readom](https://linux.die.net/man/1/readom)** (1), **[recon](https://linux.die.net/man/1/recon)** (1), **[rexec](https://linux.die.net/man/1/rexec)** (1), **[router.db](https://linux.die.net/man/5/router.db)** (5), **[rshd](https://linux.die.net/man/8/rshd)** (8), **[rstart](https://linux.die.net/man/1/rstart)** (1), **[rstartd](https://linux.die.net/man/1/rstartd)** (1), **[sge_conf](https://linux.die.net/man/5/sge_conf)** (5), **[sge_queue_conf](https://linux.die.net/man/5/sge_queue_conf)** (5), **[shmux](https://linux.die.net/man/1/shmux)** (1), **[sshd](https://linux.die.net/man/8/sshd)** (8), **[star](https://linux.die.net/man/1/star)** (1), **[submit](https://linux.die.net/man/1/submit)** (1), **[tentakel](https://linux.die.net/man/1/tentakel)** (1), **[v4rcp](https://linux.die.net/man/1/v4rcp)** (1), **[wodim](https://linux.die.net/man/1/wodim)** (1)