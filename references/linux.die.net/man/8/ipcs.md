---
title: "ipcs(8): provide info on ipc facilities - Linux man page"
source: "https://linux.die.net/man/8/ipcs"
---

# ipcs(8) - Linux man page

## Name

ipcs - provide information on ipc facilities

## Synopsis

**ipcs [ -asmq ] [ -tclup ]**  
**ipcs [ -smq ] -i** *id*  
**ipcs -h**

## Description

**ipcs** provides information on the ipc facilities for which the calling process has read access.

The **-i** option allows a specific resource *id* to be specified. Only information on this *id* will be printed.

Resources may be specified as follows:

**-m**
: shared memory segments

**-q**
: message queues

**-s**
: semaphore arrays

**-a**
: all (this is the default)

The output format may be specified as follows:

**-t**
: time

**-p**
: pid

**-c**
: creator

**-l**
: limits

**-u**
: summary

## See Also

***[ipcrm](https://linux.die.net/man/8/ipcrm)** (8)*

## Author

krishna balasubramanian ([balasub@cis.ohio-state.edu](mailto:balasub@cis.ohio-state.edu))

## Referenced By

**[cdrdao](https://linux.die.net/man/1/cdrdao)** (1)