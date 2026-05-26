---
title: "showmount(8): mount info for NFS server - Linux man page"
source: "https://linux.die.net/man/8/showmount"
---

# showmount(8) - Linux man page

## Name

showmount - show mount information for an NFS server

## Synopsis

**showmount [ -adehv ] [ --all ] [ --directories ] [ --exports ] [ --help ] [ --version ] [ host ]**

## Description

**showmount** queries the mount daemon on a remote host for information about the state of the NFS server on that machine. With no options **showmount** lists the set of clients who are mounting from that host. The output from **showmount** is designed to appear as though it were processed through ''sort -u''.

## Options

**-a** or **--all**
: List both the client hostname or IP address and mounted directory in host:dir format. This info should not be considered reliable. See the notes on rmtab in ***[rpc.mountd](https://linux.die.net/man/8/rpc.mountd)** (8)* .

**-d** or **--directories**
: List only the directories mounted by some client.

**-e** or **--exports**
: Show the NFS server's export list.

**-h** or **--help**
: Provide a short help summary.

**-v** or **--version**
: Report the current version number of the program.

**--no-headers**
: Suppress the descriptive headings from the output.

## See Also

***[rpc.mountd](https://linux.die.net/man/8/rpc.mountd)** (8)* , ***[rpc.nfsd](https://linux.die.net/man/8/rpc.nfsd)** (8)*

## Bugs

The completeness and accuracy of the information that **showmount** displays varies according to the NFS server's implementation.

Because **showmount** sorts and uniqs the output, it is impossible to determine from the output whether a client is mounting the same directory more than once.

## Author

Rick Sladkey <[jrs@world.std.com](mailto:jrs@world.std.com)>

## Referenced By

**[exports](https://linux.die.net/man/5/exports)** (5), **[fixmount](https://linux.die.net/man/8/fixmount)** (8), **[mountd](https://linux.die.net/man/8/mountd)** (8), **[showmount_selinux](https://linux.die.net/man/8/showmount_selinux)** (8)