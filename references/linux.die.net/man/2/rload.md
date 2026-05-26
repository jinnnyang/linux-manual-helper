---
title: "rload(2): Load file onto LAM remote node - Linux man page"
source: "https://linux.die.net/man/2/rload"
---

# rload(2) - Linux man page

## Name

rload - Load a file onto a LAM remote node.

## Synopsis

int rload(int src_node, int dest_node, int tag, char *filename);

## Arguments

src_node
: source node for file

dest_node
: where file will be temporarily stored

tag
: an arbitrary integer that will refer to file on the destination node

filename
: full or partial pathname of file

## Description

The transfer is done by the load daemon on the source node using the flat daemon on the destination node. See ***[rflat](https://linux.die.net/man/2/rflat)** (2)* .

After returning from *rload()* the tag can be converted to a local address on the destination node using ***[rget](https://linux.die.net/man/2/rget)** (2)* .

## Errors

ENOFLDESCRIPTORS
: The table of storage blocks (kept by the flat daemon) is full.

## See Also

***[rflat](https://linux.die.net/man/2/rflat)** (2)* , ***[rpgo](https://linux.die.net/man/2/rpgo)** (2)*

## Referenced By

**[rploadgo](https://linux.die.net/man/2/rploadgo)** (2)