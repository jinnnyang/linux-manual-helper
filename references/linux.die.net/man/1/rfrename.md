---
title: "rfrename(1): rename remote file - Linux man page"
source: "https://linux.die.net/man/1/rfrename"
---

# rfrename(1) - Linux man page

## Name

rfrename - rename remote file

## Synopsis

**rfrename** *filename1 filename2*

## Description

**rfrename** provides an interface to the **shift** remote file I/O daemon (rfiod) for renaming a remote file. The *filename* argument is either a remote file name of the form:

: *hostname* **:** *path*

or a local file name (not containing the :/ character combination).

## See Also

****[rename](https://linux.die.net/man/2/rename)** (2), **rfiod** (1)**

## Notes

**rfrename** can only be used to rename files on the same remote system. It cannot be used to move files from one host to another. Use the **( **[rfcp](https://linux.die.net/man/1/rfcp)** (1))** program for copying files between different remote hosts.

## Author

**LCG Grid Deployment** Team