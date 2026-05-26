---
title: ecryptfs-rewrap-passphrase(1) - Linux man page
source: "https://linux.die.net/man/1/ecryptfs-rewrap-passphrase"
---

# ecryptfs-rewrap-passphrase(1) - Linux man page

## Name

ecryptfs-rewrap-passphrase - unwrap an eCryptfs wrapped passphrase, rewrap it with a new passphrase, and write it back to file.

## Synopsis

**ecryptfs-rewrap-passphrase [file]**

printf "%s\n%s" "old wrapping passphrase" "new wrapping passphrase" | **ecryptfs-rewrap-passphrase [file] -**

## Description

**ecryptfs-rewrap-passphrase** is a utility to change the wrapping passphrase on a wrapped passphrase file.

## See Also

**[ecryptfs](https://linux.die.net/man/7/ecryptfs)** (7), **[ecryptfs-unwrap-passphrase](https://linux.die.net/man/1/ecryptfs-unwrap-passphrase)** (1), **[ecryptfs-wrap-passphrase](https://linux.die.net/man/1/ecryptfs-wrap-passphrase)** (1)

*/usr/share/doc/ecryptfs-utils/ecryptfs-faq.html*
[http://launchpad.net/ecryptfs/](http://launchpad.net/ecryptfs/)

## Author

This manpage was written by Dustin Kirkland <[kirkland@canonical.com](mailto:kirkland@canonical.com)> for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.

On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.

## Referenced By

**[ecryptfs-setup-private](https://linux.die.net/man/1/ecryptfs-setup-private)** (1), **[mount.ecryptfs_private](https://linux.die.net/man/1/mount.ecryptfs_private)** (1)