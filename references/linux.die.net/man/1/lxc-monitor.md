---
title: "lxc-monitor(1): monitor container state - Linux man page"
source: "https://linux.die.net/man/1/lxc-monitor"
---

# lxc-monitor(1) - Linux man page

## Name

lxc-monitor - monitor the container state

## Synopsis

**lxc-monitor** *-n name* .SH "DESCRIPTION"

**lxc-monitor** monitors the state of the specified containers. The *name* can be a regular expression, conforming with posix2, so it is possible to monitor all the containers, several of them or just one.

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

## Bugs

Only one **lxc-monitor** can run at a time. Other invocations will fail with the following error:

lxc-monitor: bind : Address already in use

## Examples

**lxc-monitor -n foo**

: will monitor the different states for container foo.

**lxc-monitor -n 'foo|bar'**
: will monitor the different states for container foo and bar.

**lxc-monitor -n '[f|b].*'**
: will monitor the different states for container with the name beginning with letter 'f' or 'b'.

**lxc-monitor -n '.*'**
: will monitor the different states for all containers.

## Diagnostic

**The container was not found**

: The specified container was not created before with the **lxc-create** command.

## See Also

**[regex](https://linux.die.net/man/7/regex)** (7),

## See Also

**lxc** (1), **[lxc-create](https://linux.die.net/man/1/lxc-create)** (1), **[lxc-destroy](https://linux.die.net/man/1/lxc-destroy)** (1), **[lxc-start](https://linux.die.net/man/1/lxc-start)** (1), **[lxc-stop](https://linux.die.net/man/1/lxc-stop)** (1), **[lxc-execute](https://linux.die.net/man/1/lxc-execute)** (1), **[lxc-kill](https://linux.die.net/man/1/lxc-kill)** (1), **[lxc-console](https://linux.die.net/man/1/lxc-console)** (1), **lxc-monitor** (1), **[lxc-wait](https://linux.die.net/man/1/lxc-wait)** (1), **[lxc-cgroup](https://linux.die.net/man/1/lxc-cgroup)** (1), **[lxc-ls](https://linux.die.net/man/1/lxc-ls)** (1), **[lxc-ps](https://linux.die.net/man/1/lxc-ps)** (1), **lxc-info** (1), **[lxc-freeze](https://linux.die.net/man/1/lxc-freeze)** (1), **[lxc-unfreeze](https://linux.die.net/man/1/lxc-unfreeze)** (1), **[lxc-attach](https://linux.die.net/man/1/lxc-attach)** (1), **[lxc.conf](https://linux.die.net/man/5/lxc.conf)** (5)

## Author

Daniel Lezcano <[daniel.lezcano@free.fr](mailto:daniel.lezcano@free.fr)>

## Referenced By

**[lxc](https://linux.die.net/man/7/lxc)** (7), **[lxc-checkpoint](https://linux.die.net/man/1/lxc-checkpoint)** (1), **[lxc-restart](https://linux.die.net/man/1/lxc-restart)** (1)