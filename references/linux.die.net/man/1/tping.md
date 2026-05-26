---
title: "tping(1): Send echo messages to LAM nodes - Linux man page"
source: "https://linux.die.net/man/1/tping"
---

# tping(1) - Linux man page

## Name

tping - Send echo messages to LAM nodes.

## Syntax

tping [-hv] [-c <count>] [-d <delay>] [-l <length>] <nodes>

## Options

**-h**

Print the command help menu.

**-v**

Turn OFF verbose mode.

**-c <count>**

Send <count> messages.

**-d <delay>**

Delay <delay> seconds between each message.

**-l <length>**

Each message is <length> bytes long.

## Description

The *tping* command sends messages to, and collects replies from, a list of nodes, via the LAM echo server. It is similar to the UNIX **[ping](https://linux.die.net/man/8/ping)** (8) command, and is used as a quick diagnosis of the LAM network.

Unless options are specified, *tping* sends a 1 byte message an infinite number of times, displaying the roundtrip time of each message as it completes, with a delay of 1 second between roundtrips. After the loop is broken (with keyboard interrupt, eg: ^C), *tping* prints statistics about all roundtrip messages.

## Examples

tping h

: Echo messages to the local node.

tping -v n7 -l 1000 -c 10
: Echo 1000 byte messages to node 7. Stay silent while working. Stop after 10 roundtrips and report statistics.

## Bugs

There is no built-in timeout and *tping* will wait forever to receive an echo. If no echo is received, due to a dead link or node, *tping* hangs. Stop the process with a keyboard suspend signal (eg: ^Z) and terminate LAM with **[lamhalt](https://linux.die.net/man/1/lamhalt)** (1) or **[lamwipe](https://linux.die.net/man/1/lamwipe)** (1) (although the use of **[lamwipe](https://linux.die.net/man/1/lamwipe)** (1) is deprecated).

## See Also

**[lamhalt](https://linux.die.net/man/1/lamhalt)** (1), **[lamwipe](https://linux.die.net/man/1/lamwipe)** (1)

## Referenced By

**[lam](https://linux.die.net/man/7/lam)** (7), **[lam-helpfile](https://linux.die.net/man/5/lam-helpfile)** (5), **[libmpi](https://linux.die.net/man/7/libmpi)** (7), **[mpi](https://linux.die.net/man/7/mpi)** (7), **[recho](https://linux.die.net/man/2/recho)** (2)