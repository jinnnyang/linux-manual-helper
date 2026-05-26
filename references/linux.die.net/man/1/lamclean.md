---
title: "lamclean(1): Attempt to clean entire LAM system - Linux man page"
source: "https://linux.die.net/man/1/lamclean"
---

# lamclean(1) - Linux man page

## Name

lamclean - Attempt to clean entire LAM system.

## Syntax

lamclean [-hv]

## Options

**-h**
: Print the command help menu.

**-v**
: Be verbose.

## Description

The *lamclean* command attempts to remove all user processes and messages from all nodes. It also de-allocates all user allocated resources and cancels all user process registrations. This happens by invoking many different remote services which have previously been invoked individually by several other commands. These commands should still be used when partial selective removal of user presence is desired. Otherwise, *lamclean* is a quick and convenient way of starting over after a bad application run without rebooting the system.

*lamclean* takes the following actions on the following system processes on all nodes:

kenyad
: The LAM SIGUDIE signal (terminate) is sent to all user processes. See ***[doom](https://linux.die.net/man/1/doom)** (1)* .

bufferd
: The entire daemon is reset to its initial state after booting. See ***[sweep](https://linux.die.net/man/1/sweep)** (1)* .

filed
: All user file descriptors are closed. See ***[fctl](https://linux.die.net/man/1/fctl)** (1)* .

traced
: All traces are removed. See ***[lamtrace](https://linux.die.net/man/1/lamtrace)** (1)* .

*lamclean* will not succeed if any of the nodes are unreachable due to catastrophic failure or maximum buffer overflow with link jamming. If *lamclean* does not return, use ***[lamwipe](https://linux.die.net/man/1/lamwipe)** (1)* and ***[lamboot](https://linux.die.net/man/1/lamboot)** (1)* to restart the multicomputer.

## See Also

***[lamboot](https://linux.die.net/man/1/lamboot)** (1)* , ***[lamwipe](https://linux.die.net/man/1/lamwipe)** (1)* , ***[sweep](https://linux.die.net/man/1/sweep)** (1)* , ***[doom](https://linux.die.net/man/1/doom)** (1)* , ***[fctl](https://linux.die.net/man/1/fctl)** (1)* , ***[lamtrace](https://linux.die.net/man/1/lamtrace)** (1)*

## Referenced By

**[bfctl](https://linux.die.net/man/1/bfctl)** (1), **[lam](https://linux.die.net/man/7/lam)** (7), **[libmpi](https://linux.die.net/man/7/libmpi)** (7), **[mpi](https://linux.die.net/man/7/mpi)** (7)