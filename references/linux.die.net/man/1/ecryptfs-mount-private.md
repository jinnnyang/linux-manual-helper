---
title: ecryptfs-mount-private(1) - Linux man page
source: "https://linux.die.net/man/1/ecryptfs-mount-private"
---

# ecryptfs-mount-private(1) - Linux man page

## Name

ecryptfs-mount-private - interactive eCryptfs private mount wrapper script.

## Synopsis

**ecryptfs-mount-private**

## Description

**ecryptfs-mount-private** is a wrapper script for the **mount.ecryptfs_private** utility that will interactively prompt for the user's login password, if necessary. You need to be a member of **ecryptfs group to use this.**

## Files

*~/.Private* - underlying directory containing encrypted data

*~/Private* - mountpoint containing decrypted data (when mounted)

*~/.ecryptfs/Private.sig* - file containing signature of mountpoint passphrase

*~/.ecryptfs/wrapped-passphrase* - file containing the wrapped passphrase

*~/.ecryptfs/wrapping-independent* - this file exists if the wrapping passphrase is independent from login passphrase

## See Also

**[mount.ecryptfs_private](https://linux.die.net/man/1/mount.ecryptfs_private)** (1), **[ecryptfs-umount-private](https://linux.die.net/man/1/ecryptfs-umount-private)** (1)

*/usr/share/doc/ecryptfs-utils/ecryptfs-faq.html*
[http://launchpad.net/ecryptfs/](http://launchpad.net/ecryptfs/)

## Author

This manpage and the **ecryptfs-mount-private** utility was written by Dustin Kirkland <[kirkland@canonical.com](mailto:kirkland@canonical.com)> for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.

On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.