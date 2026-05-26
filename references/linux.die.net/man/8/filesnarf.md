---
title: "filesnarf(8): sniff files from NFS traffic - Linux man page"
source: "https://linux.die.net/man/8/filesnarf"
---

# filesnarf(8) - Linux man page

## Name

filesnarf - sniff files from NFS traffic

## Synopsis

**filesnarf** [ **-i** *interface* | **-p** *pcapfile* ] [[ **-v** ] *pattern [expression* ]]

## Description

**filesnarf** saves files sniffed from NFS traffic in the current working directory.

## Options

**-i** *interface*

: Specify the interface to listen on.

**-p** *pcapfile*
: Process packets from the specified PCAP capture file instead of the network.

**-v**

"Versus" mode. Invert the sense of matching, to select non-matching files.
*pattern*
: Specify regular expression for filename matching.

*expression*
: Specify a **[tcpdump](https://linux.die.net/man/8/tcpdump)** (8) filter expression to select traffic to sniff.

## See Also

**[dsniff](https://linux.die.net/man/8/dsniff)** (8), **[nfsd](https://linux.die.net/man/8/nfsd)** (8)

## Author

```
Dug Song <dugsong@monkey.org>
```