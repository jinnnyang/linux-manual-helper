---
title: ethers(5) - Linux man page
source: "https://linux.die.net/man/5/ethers"
---

# ethers(5) - Linux man page

## Name

ethers - Ethernet address to IP number database

## Description

**/etc/ethers** contains 48 bit Ethernet addresses and their corresponding IP numbers, one line for each IP number:

: *Ethernet-address IP-number*

The two items are separated by any number of SPACE and/or TAB char acters. A **#** at the beginning of a line starts a comment which extends to the end of the line. The *Ethernet-address* is written as *x* : *x* : *x* : *x* : *x* : *x* , where *x* is a hexadecimal number between **0** and **ff** which represents one byte of the address, which is in network byte order (big-endian). The *IP-number* may be a hostname which can be resolved by DNS or a dot separated number.

## Examples

08:00:20:00:61:CA pal

## Files

/etc/ethers

## Referenced By

**[arp2ethers](https://linux.die.net/man/8/arp2ethers)** (8), **[ether-wake](https://linux.die.net/man/8/ether-wake)** (8), **[ether_hostton](https://linux.die.net/man/3/ether_hostton)** (3), **[rarpd](https://linux.die.net/man/8/rarpd)** (8)