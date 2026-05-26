---
title: ecryptfs-umount-private(1) - Linux man page
source: "https://linux.die.net/man/1/ecryptfs-umount-private"
---

# ecryptfs-umount-private(1) - Linux man page

## Name

ecryptfs-umount-private - eCryptfs private unmount wrapper script.

## Synopsis

**ecryptfs-umount-private**

## Description

**ecryptfs-umount-private** is a wrapper script for the **umount.ecryptfs_private** utility.

It will unmount the user's private directory and clear any associated keys from the user's kernel keyring.

## See Also

**[ecryptfs-mount-private](https://linux.die.net/man/1/ecryptfs-mount-private)** (1), **[umount.ecryptfs_private](https://linux.die.net/man/1/umount.ecryptfs_private)** (1)

*/usr/share/doc/ecryptfs-utils/ecryptfs-faq.html*
[http://launchpad.net/ecryptfs/](http://launchpad.net/ecryptfs/)

## Author

This manpage and the **ecryptfs-umount-private** utility was written by Dustin Kirkland <[kirkland@canonical.com](mailto:kirkland@canonical.com)> for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.

On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.

## Referenced By

**[ecryptfs-rewrite-file](https://linux.die.net/man/1/ecryptfs-rewrite-file)** (1)