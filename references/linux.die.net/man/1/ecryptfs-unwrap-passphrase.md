---
title: ecryptfs-unwrap-passphrase(1) - Linux man page
source: "https://linux.die.net/man/1/ecryptfs-unwrap-passphrase"
---

# ecryptfs-unwrap-passphrase(1) - Linux man page

## Name

ecryptfs-unwrap-passphrase - unwrap an eCryptfs mount passphrase from file.

## Synopsis

**ecryptfs-unwrap-passphrase [file]**

printf "%s" "wrapping passphrase" | **ecryptfs-unwrap-passphrase [file] -**

## Description

**ecryptfs-unwrap-passphrase** is a utility to unwrap an eCryptfs mount passphrase from file, using a specified wrapping passphrase, and display the decrypted result on standard out.

## See Also

**[ecryptfs](https://linux.die.net/man/7/ecryptfs)** (7), **[ecryptfs-rewrap-passphrase](https://linux.die.net/man/1/ecryptfs-rewrap-passphrase)** (1), **[ecryptfs-wrap-passphrase](https://linux.die.net/man/1/ecryptfs-wrap-passphrase)** (1)

*/usr/share/doc/ecryptfs-utils/ecryptfs-faq.html*
[http://launchpad.net/ecryptfs/](http://launchpad.net/ecryptfs/)

## Author

This manpage was written by Dustin Kirkland <[kirkland@canonical.com](mailto:kirkland@canonical.com)> for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.

On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.