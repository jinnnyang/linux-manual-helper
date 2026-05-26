---
title: fence_manual(8) - Linux man page
source: "https://linux.die.net/man/8/fence_manual"
---

# fence_manual(8) - Linux man page

## Name

fence_manual - program run by fenced as a part of manual I/O

Fencing

## Synopsis

fence_manual [ *OPTION* ]...

## Description

fence_manual is run by fenced. It creates a fifo and waits for its counter-part ***[fence_ack_manual](https://linux.die.net/man/8/fence_ack_manual)** (8)* to acknowledge that a failed node has been reset. ***[fence_ack_manual](https://linux.die.net/man/8/fence_ack_manual)** (8)* should only be run after the operator has reset the faulty node. While waiting for the manual acknowledgement, fence_manual also watches for the faulty node to rejoin the cluster; if it does, it's taken as an acknowledgement and completes.

Note: fence_manual is provided for use during testing and evaluation only. Sites should not use fence_manual as the primary fencing method on a production cluster.

## Options

**-h**
: Print out a help message describing available options, then exit.

**-q**
: quiet mode, no output.

**-n** *nodename*
: The node name (usually hostname) of the machine that needs to be reset or disconnected from shared storage.

**-V**
: Print out a version message, then exit.

## Stdin Parameters

*agent = < param >*
: This option is used by ***[fence_node](https://linux.die.net/man/8/fence_node)** (8)* and is ignored by fence_manual.

*nodename = < param >*
: The node name (usually hostname) of the machine that needs to be reset or disconnected from storage.

*ipaddr = < param >*
: IP address or hostname of the machine that needs to be reset or disconnected from storage. (Deprecated; use nodename instead.)

## See Also

***[fence](https://linux.die.net/man/8/fence)** (8)* , ***[fence_node](https://linux.die.net/man/8/fence_node)** (8)* , ***[fence_ack_manual](https://linux.die.net/man/8/fence_ack_manual)** (8)*