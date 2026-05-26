---
title: "rpspawn(2): Spawn LAM process onto remote node - Linux man page"
source: "https://linux.die.net/man/2/rpspawn"
---

# rpspawn(2) - Linux man page

## Name

rpspawn - Spawn a LAM process onto a remote node.

## Synopsis

#include <preq.h>

int rpspawn(int src_node, int dest_node, int sflags, int svalue,
: char **argv, int *pid, int *idx);

## Arguments

src_node
: source node where selected process are running

dest_node
: destination node where new process will be spawned

sflags
: method by which the existing process is selected - See ***[rpstate](https://linux.die.net/man/2/rpstate)** (2)* .

svalue
: selection matching value, if required, otherwise ignored

argv
: null-terminated array of strings to be passed as command-line arguments to the new process

pid
: new process ID (output)

idx
: new process index (output)

## Description

When a process is spawned, the program is copied and rerun as a new process.

If *argv* is the null pointer, the program arguments of the original process are used.

One and only one process is spawned by *rpspawn()* . If multiple processes are selected, only one process is chosen.

## Errors

ENOPDESCRIPTORS
: The remote process descriptor table is full.

ENOFLDESCRIPTORS
: The table of strorage blocks (kept by the flat daemon) is full.

ENOTPROCESS
: No matching process exists.

EINVAL
: The selection method is invalid.

## See Also

***[rpcreate](https://linux.die.net/man/2/rpcreate)** (2)* , ***[rploadgo](https://linux.die.net/man/2/rploadgo)** (2)*

## Referenced By

**[lpdetach](https://linux.die.net/man/2/lpdetach)** (2)