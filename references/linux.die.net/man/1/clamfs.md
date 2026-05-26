---
title: "clamfs(1): anti-virus protected file system - Linux man page"
source: "https://linux.die.net/man/1/clamfs"
---

# clamfs(1) - Linux man page

## Name

clamfs - an anti-virus protected file system

## Synopsis

**clamfs** <configuration.file>

## Description

This manual page documents briefly the ClamFS user-space file system.

**clamfs** is a program that mount anti-virus protected file system into existing directory tree.

### Features

* User-space file system (no kernel patches, recompilation, etc.)
* Configuration stored in XML files
* FUSE (and libfuse) used as file system back-end
* Scan files using ClamAV
* ScanCache (LRU with time-based and out-of-memory expiration) speeds up file access
* Sends mail to administrator when detect virus

### Idea

ClamFS is completely user-space anti-virus solution for Linux. It uses libfuse and Linux kernel module to provide file system. ClamAV is used as anti-virus scanner.

Normally program (or library) uses glibc open() call to obtain file descriptor. Glibc calls kernel VFS to open file regardless of file system used. If file is on ClamFS file system open call from VFS is directed to user-space by FUSE. ClamFS calls libfuse to communicate with FUSE and through it with VFS.

### Internals

ClamFS is spitted into four parts:

* libfuse bindings -- used to communicate with FUSE (and with VFS through it),
* ScanCache -- store (per file) results of anti-virus scanning to speed up future open() requests
* ScanQueue -- queue files for scanning
* clamd / libclamav bindings -- communicate with anti-virus scanner

## Options

This program uses only one command line argument - configuration file name.

## See Also

***fusermount** (1)* , ***[clamd](https://linux.die.net/man/8/clamd)** (8)* , ***[clamdscan](https://linux.die.net/man/1/clamdscan)** (1)* , ***[clamscan](https://linux.die.net/man/1/clamscan)** (1)* , ***[freshclam](https://linux.die.net/man/1/freshclam)** (1)* .  
ClamFS Project Page: [http://clamfs.sourceforge.net/](http://clamfs.sourceforge.net/)

## Author

ClamFS and this manual page was written by Krzysztof Burghardt <[krzysztof@burghardt.pl](mailto:krzysztof@burghardt.pl)> and may be freely distributed under the terms of the GNU General Public License.