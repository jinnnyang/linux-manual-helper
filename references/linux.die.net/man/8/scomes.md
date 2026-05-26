---
title: "scomes(8): tool for watching system resources - Linux man page"
source: "https://linux.die.net/man/8/scomes"
---

# scomes(8) - Linux man page

## Name

scomes - tool for watching system resources

## Synopsis

**scomes** -c "binary [binary arguments ...]" [timer]

## Description

**scomes** is a simple systemtap script for watching activity of one process. Syscalls count, userspace and kernelspace ticks, read and written bytes, transitted and received bytes and polling syscalls are measured.

binary
: Binary file to be executed. This process will be watched.

timer
: Setting this option causes the script to print out statistic every N seconds. If not provided, the statistics are printed only when watched process terminates.

## See Also

***[tuned](https://linux.die.net/man/8/tuned)** (8) **[diskdevstat](https://linux.die.net/man/8/diskdevstat)** (8) **[netdevstat](https://linux.die.net/man/8/netdevstat)** (8) **[varnetload](https://linux.die.net/man/8/varnetload)** (8) **[stap](https://linux.die.net/man/1/stap)** (1)*

## Author

Written by Jan Hutar <[jhutar@redhat.com](mailto:jhutar@redhat.com)>.

## Reporting Bugs

Report bugs to <[pknirsch@redhat.com](mailto:pknirsch@redhat.com)>.