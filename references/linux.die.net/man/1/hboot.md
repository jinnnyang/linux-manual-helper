---
title: "hboot(1): Start LAM on local node - Linux man page"
source: "https://linux.die.net/man/1/hboot"
---

# hboot(1) - Linux man page

## Name

hboot - Start LAM on the local node.

## Syntax

hboot [-dhstvNV] [-c <conf>] [-I <inet_topo>] [-R <rtr_topo>]

## Options

**-d**

Turn on debugging. This implies -v.

**-h**

Print the command help menu.

**-s**

Close stdio of child processes.

**-t**

Terminate ( **[tkill](https://linux.die.net/man/1/tkill)** (1)) any previous LAM session before starting.

**-v**

Be verbose.

**-N**

Go through the motions but do not actually take any action.

**-V**

Format and print the process schema.

**-c <conf>**

Use <conf> as the process schema.

**-I <inet_topo>**

Set the $inet_topo variable in the process schema.

**-R <rtr_topo>**

Set the $rtr_topo variable in the process schema.

## Description

Most MPI users will probably not need to use the *hboot* command; see **[lamboot](https://linux.die.net/man/1/lamboot)** (1).

The *hboot* tool can be understood as a generic utility that starts multiple processes on the local node, based on information in a process schema. It is not restricted to starting LAM. It is part of the startup sequence preformed by **[lamboot](https://linux.die.net/man/1/lamboot)** (1).

A process schema is a description of the processes which constitute the operating system on a given node. Naturally, the process schema used by *hboot* should be the one that describes LAM on a node. The grammar of the process schema is described in **[conf](https://linux.die.net/man/5/conf)** (5).

When starting LAM on a remote machine using **[rsh](https://linux.die.net/man/1/rsh)** (1), the open file descriptors of the processes started by *hboot* must be closed in order for **[rsh](https://linux.die.net/man/1/rsh)** (1) to exit. This is done by using the *-s* option. The *-t* option can be used to force a **[tkill](https://linux.die.net/man/1/tkill)** (1) on the machine before attempting to start LAM. This feature is used by **[lamboot](https://linux.die.net/man/1/lamboot)** (1) to handle the case where a user might start a machine a second time without using **[lamwipe](https://linux.die.net/man/1/lamwipe)** (1) to terminate the previous LAM session.

The *-I* and *-R* options set their respective variables to the given values. The $inet_topo variable is typically used by the LAM Internet datalinks that communicate with other nodes. The $rtr_topo variable is passed to the LAM router that handles network and topology information. The variables can also be set in the process schema file (see **[conf](https://linux.die.net/man/5/conf)** (5)) but their values are overridden by the command line options.

When LAM is started, the kernel records all processes that attach to it, including all the processes in the process schema. It is the job of **[tkill](https://linux.die.net/man/1/tkill)** (1) to use this information to remove these processes from the node.

## Examples

hboot -v

: Start LAM on the local node with the default process schema. Report about every step as it is done.

hboot -c myconfig
: Boot the local node with the custom process schema, *myconfig* .

## Files

laminstalldir/etc/lam-conf.lamd

default node process schema, where "laminstalldir" is the directory where LAM/MPI was installed

laminstalldir/etc/lam7.1.2helpfile

Default location for help file for diagnostic messages that *hboot* may generate.

/tmp/lam-$USER@<hostname>

kill file for the LAM session on machine <hostname>, where $USER is the userid.

## Diagnostics

Using **[ps](https://linux.die.net/man/1/ps)** (1) after *hboot* will display, among others, the LAM processes that have been started. They may be killed one by one with **[kill](https://linux.die.net/man/1/kill)** (1), or all at once by killing the LAM kernel process with a HUP signal. The preferred method is to use the LAM tool **[tkill](https://linux.die.net/man/1/tkill)** (1) which should kill them all at once, and also remove the kill file. New users should make liberal use of **[ps](https://linux.die.net/man/1/ps)** (1) to gain confidence that the system is working properly. In a disaster, **[ps](https://linux.die.net/man/1/ps)** (1) and **[kill](https://linux.die.net/man/1/kill)** (1) are your only hope of recovery.

## See Also

**[lamboot](https://linux.die.net/man/1/lamboot)** (1), **[tkill](https://linux.die.net/man/1/tkill)** (1), **[conf](https://linux.die.net/man/5/conf)** (5), **[lam-helpfile](https://linux.die.net/man/5/lam-helpfile)** (5)

## Referenced By

**[lamgrow](https://linux.die.net/man/1/lamgrow)** (1), **[lamrestart](https://linux.die.net/man/1/lamrestart)** (1), **[procschema](https://linux.die.net/man/5/procschema)** (5)