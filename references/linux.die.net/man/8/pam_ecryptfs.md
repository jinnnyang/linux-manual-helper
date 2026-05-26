---
title: "pam_ecryptfs(8): PAM module for eCryptfs - Linux man page"
source: "https://linux.die.net/man/8/pam_ecryptfs"
---

# pam_ecryptfs(8) - Linux man page

## Name

pam_ecryptfs - PAM module for eCryptfs

## Synopsis

**pam_ecryptfs.so** [unwrap]

## Description

pam_ecryptfs is a PAM module that can use the login password to unwrap an ecryptfs mount passphrase stored in ~/.ecryptfs/wrapped-passphrase, and automatically mount a private cryptographic directory.

## Options

**unwrap**

: Use the login passphrase to unwrap an eCryptfs mount passphrase.

## Module Services Provided

The services **auth** , and **session** are supported.

## Examples

To unwrap a mount passphrase and automatically mount a private directory on login, add the following lines to

*/etc/pam.d/common-auth* :

```
auth    required        pam_ecryptfs.so unwrap
```
*/etc/pam.d/common-session* :
```
session optional        pam_ecryptfs.so unwrap
```

## See Also

**[ecryptfs](https://linux.die.net/man/7/ecryptfs)** (7), **[pam.conf](https://linux.die.net/man/5/pam.conf)** (5), **[pam.d](https://linux.die.net/man/8/pam.d)** (8), **[pam](https://linux.die.net/man/8/pam)** (8)

*/usr/share/doc/ecryptfs-utils/ecryptfs-faq.html*
[http://launchpad.net/ecryptfs/](http://launchpad.net/ecryptfs/)

## Author

This manpage was written by Dustin Kirkland <[kirkland@canonical.com](mailto:kirkland@canonical.com)> for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.

On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.

## Referenced By

**[ecryptfs-setup-private](https://linux.die.net/man/1/ecryptfs-setup-private)** (1), **[mount.ecryptfs_private](https://linux.die.net/man/1/mount.ecryptfs_private)** (1), **[umount.ecryptfs_private](https://linux.die.net/man/1/umount.ecryptfs_private)** (1)