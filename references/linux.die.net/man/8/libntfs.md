---
title: libntfs(8) - Linux man page
source: "https://linux.die.net/man/8/libntfs"
---

# libntfs(8) - Linux man page

## Name

libntfs - library for accessing and managing NTFS volumes

## Overview

**libntfs** is GPL licensed library for accessing and managing NTFS volumes. It is used by **ntfsprogs** and some other projects.

## Accessing Encrypted Files

Programs that uses **libntfs** can transparently access encrypted files on NTFS volumes if **libntfs** was compiled with **--enable-crypto** option (it depends on **libgcrypt** , **GNU TLS** and **libconfig** ) and user wrote configuration file. Configuration file should be placed in **/etc/libntfs/config** or **$(HOME)/.libntfs/config** and contain list of .PFX key files (see ntfsprogs-<version>/libntfs/config in ntfsprogs source tarball for sample configuration file). Key files can be created/exported using **cipher** tool under windows.

## Authors

**libntfs** was written by Anton Altaparmakov, Richard Russon, Szabolcs Szakacsits, Yuval Fledel and Yura Pakhuchiy.

## Availability

The **ntfsprogs** can be downloaded from:  
[http://www.linux-ntfs.org/content/view/19/37](http://www.linux-ntfs.org/content/view/19/37)

These manual pages can be viewed online at:  
http://man.linux-ntfs.org/

## See Also

**[ntfsprogs](https://linux.die.net/man/8/ntfsprogs)** (8), **[libntfs-gnomevfs](https://linux.die.net/man/8/libntfs-gnomevfs)** (8)

## Referenced By

**[ntfscat](https://linux.die.net/man/8/ntfscat)** (8)