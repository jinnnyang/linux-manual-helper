---
title: ecryptfs-insert-wrapped-passphrase-into-keyring(1) - Linux man page
source: "https://linux.die.net/man/1/ecryptfs-insert-wrapped-passphrase-into-keyring"
---

# ecryptfs-insert-wrapped-passphrase-into-keyring(1) - Linux man page

## Name

ecryptfs-insert-wrapped-passphrase-into-keyring - unwrap a wrapped passphrase from file and insert into the kernel keyring.

## Synopsis

**ecryptfs-insert-wrapped-passphrase-into-keyring [file]**

printf "%s" "wrapping passphrase" | **ecryptfs-insert-wrapped-passphrase-into-keyring [file] -**

## Description

**ecryptfs-insert-wrapped-passphrase-into-keyring** is a utility to manually unwrap a passphrase from a file, and insert the unwrapped passphrase into the kernel keyring.

## See Also

**[ecryptfs](https://linux.die.net/man/7/ecryptfs)** (7), **[keyctl](https://linux.die.net/man/1/keyctl)** (1)

*/usr/share/doc/ecryptfs-utils/ecryptfs-faq.html*
[http://launchpad.net/ecryptfs/](http://launchpad.net/ecryptfs/)

## Author

This manpage was written by Dustin Kirkland <[kirkland@canonical.com](mailto:kirkland@canonical.com)> for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.

On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.