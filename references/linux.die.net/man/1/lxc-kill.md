---
title: lxc-kill(1) - Linux man page
source: "https://linux.die.net/man/1/lxc-kill"
---

# lxc-kill(1) - Linux man page

## Name

lxc-kill - Send a signal to the process 1 of the container.

## Synopsis

**lxc-kill --name=** *NAME SIGNUM*

## Description

**lxc-kill** send the *SIGNUM* signal to the first process of the container.

The *SIGNUM* is a numeric value, the signal name is not supported.

If this command is used on an application container ran by lxc-execute, the lxc-init will receive the signal and will forward it to the process 2 which is the command specified in the command line. See lxc-execute (1). Obviously the SIGKILL and SIGSTOP signals are not able to be forwarded, (as per the **[signal](https://linux.die.net/man/7/signal)** (7) man page).

## Common Options

These options are common to most of lxc commands.

**-?, -h, --help**
: Print a longer usage message than normal.

**--usage**
: Give the usage message

**-q, --quiet**
: mute on

**-o, --logfile=** *FILE*
: Output to an alternate log *FILE* . The default is no log.

**-l, --logpriority=** *LEVEL*
: 
  Set log priority to *LEVEL* . The default log priority is ERROR. Possible values are : FATAL, CRIT, WARN, ERROR, NOTICE, INFO, DEBUG.
  
  Note that this option is setting the priority of the events log in the alternate log file. It do not have effect on the ERROR events log on stderr.

**-n, --name=** *NAME*
: Use container identifier *NAME* . The container identifier format is an alphanumeric string.

## Examples

To send the signal 26 to the process pi1 running in container 123 :

```
lxc-execute -n 123 -- pi1 -d 500000
lxc-kill --name=123 26
```

## See Also

**lxc** (1), **[lxc-create](https://linux.die.net/man/1/lxc-create)** (1), **[lxc-destroy](https://linux.die.net/man/1/lxc-destroy)** (1), **[lxc-start](https://linux.die.net/man/1/lxc-start)** (1), **[lxc-stop](https://linux.die.net/man/1/lxc-stop)** (1), **[lxc-execute](https://linux.die.net/man/1/lxc-execute)** (1), **lxc-kill** (1), **[lxc-console](https://linux.die.net/man/1/lxc-console)** (1), **[lxc-monitor](https://linux.die.net/man/1/lxc-monitor)** (1), **[lxc-wait](https://linux.die.net/man/1/lxc-wait)** (1), **[lxc-cgroup](https://linux.die.net/man/1/lxc-cgroup)** (1), **[lxc-ls](https://linux.die.net/man/1/lxc-ls)** (1), **[lxc-ps](https://linux.die.net/man/1/lxc-ps)** (1), **lxc-info** (1), **[lxc-freeze](https://linux.die.net/man/1/lxc-freeze)** (1), **[lxc-unfreeze](https://linux.die.net/man/1/lxc-unfreeze)** (1), **[lxc-attach](https://linux.die.net/man/1/lxc-attach)** (1), **[lxc.conf](https://linux.die.net/man/5/lxc.conf)** (5)

## Author

Daniel Lezcano <[daniel.lezcano@free.fr](mailto:daniel.lezcano@free.fr)>

## Referenced By

**[lxc](https://linux.die.net/man/7/lxc)** (7), **[lxc-checkpoint](https://linux.die.net/man/1/lxc-checkpoint)** (1), **[lxc-restart](https://linux.die.net/man/1/lxc-restart)** (1)