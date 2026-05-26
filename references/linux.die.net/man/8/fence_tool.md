---
title: "fence_tool(8): utility for fenced daemon - Linux man page"
source: "https://linux.die.net/man/8/fence_tool"
---

# fence_tool(8) - Linux man page

## Name

fence_tool - a utility for the fenced daemon

## Synopsis

**fence_tool** [COMMAND] [OPTIONS]

## Description

This utility controls and queries the ***[fenced](https://linux.die.net/man/8/fenced)** (8)* daemon with the following commands:

**join**
: join the fence domain.

**leave**
: leave the fence domain.

**dump**
: print the fenced internal debug buffer ont stdout.

**ls**
: display internal fenced state.

The leave command will not be sent to fenced if fence_tool detects that any instances of gfs or dlm are in use.

## Options

**-n**
: Show all node information in ls.

**-t** *seconds*
: Retry cman connection for this many seconds. 0 none, -1 indefinite. Default 0.

**-q** *seconds*
: Delay join up to this many seconds for the cluster to have quorum. 0 none, -1 indefinite. Default 0.

**-m** *seconds*
: Delay join up to this many seconds for all nodes in cluster.conf to be cluster members. 0 none, -1 indefinite. Default 0.

**-w** *seconds*
: Wait up to this many seconds for the result of join or leave. 0 none, -1 indefinite. Default 0.

**-h**
: Print a help message describing available options, then exit.

**-V**
: Print program version information, then exit.

## See Also

***[fenced](https://linux.die.net/man/8/fenced)** (8)*

## Referenced By

**[group_tool](https://linux.die.net/man/8/group_tool)** (8)