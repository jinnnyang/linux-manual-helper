---
title: "free(1): amount of free/used memory in system - Linux man page"
source: "https://linux.die.net/man/1/free"
---

# free(1) - Linux man page

## Name

free - Display amount of free and used memory in the system

## Synopsis

**free** [ **-b** | **-k** | **-m** ] [ **-o** ] [ **-s** *delay* ] [ **-t** ] [ **-l** ] [ **-V** ]

## Description

**free** displays the total amount of free and used physical and swap memory in the system, as well as the buffers used by the kernel. The shared memory column should be ignored; it is obsolete.

### Options

The **-b** switch displays the amount of memory in bytes; the **-k** switch (set by default) displays it in kilobytes; the **-m** switch displays it in megabytes.

The **-t** switch displays a line containing the totals.

The **-o** switch disables the display of a "buffer adjusted" line. If the -o option is not specified, **free** subtracts buffer memory from the used memory and adds it to the free memory reported.

The **-s** switch activates continuous polling *delay* seconds apart. You may actually specify any floating point number for *delay* , ***[usleep](https://linux.die.net/man/3/usleep)** (3)* is used for microsecond resolution delay times.

The **-l** switch shows detailed low and high memory statistics.

The **-V** switch displays version information.

## Files

*/proc/meminfo* -- memory information

## See Also

***[ps](https://linux.die.net/man/1/ps)** (1)* , ***[slabtop](https://linux.die.net/man/1/slabtop)** (1)* , ***[vmstat](https://linux.die.net/man/8/vmstat)** (8)* , *****[top](https://linux.die.net/man/1/top)** (1)***

## Authors

Written by Brian Edmonds.

Send bug reports to <[albert@users.sf.net](mailto:albert@users.sf.net)>

## Referenced By

**[dstat](https://linux.die.net/man/1/dstat)** (1), **[htop](https://linux.die.net/man/1/htop)** (1), **[proc](https://linux.die.net/man/5/proc)** (5), **[procinfo](https://linux.die.net/man/8/procinfo)** (8), **[smem](https://linux.die.net/man/8/smem)** (8), **[w](https://linux.die.net/man/1/w)** (1)