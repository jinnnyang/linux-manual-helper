---
title: ecryptfs-wrap-passphrase(1) - Linux man page
source: "https://linux.die.net/man/1/ecryptfs-wrap-passphrase"
---

# ecryptfs-wrap-passphrase(1) - Linux man page

## Name

ecryptfs-wrap-passphrase - wrap an eCryptfs mount passphrase.

## Synopsis

**ecryptfs-unwrap-passphrase [file]**

printf "%s\n%s" "passphrase to wrap" "wrapping passphrase" | **ecryptfs-wrap-passphrase [file] -**

## Description

**ecryptfs-wrap-passphrase** is a utility to wrap an eCryptfs mount passphrase, using a specified wrapping passphrase, and write the encrypted output to file.

## See Also

**[ecryptfs](https://linux.die.net/man/7/ecryptfs)** (7), **[ecryptfs-rewrap-passphrase](https://linux.die.net/man/1/ecryptfs-rewrap-passphrase)** (1), **[ecryptfs-unwrap-passphrase](https://linux.die.net/man/1/ecryptfs-unwrap-passphrase)** (1)

*/usr/share/doc/ecryptfs-utils/ecryptfs-faq.html*
[http://launchpad.net/ecryptfs/](http://launchpad.net/ecryptfs/)

## Author

This manpage was written by Dustin Kirkland <[kirkland@canonical.com](mailto:kirkland@canonical.com)> for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.

On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.