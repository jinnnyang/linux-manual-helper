---
title: "ecryptfsd(8): user-space eCryptfs daemon - Linux man page"
source: "https://linux.die.net/man/8/ecryptfsd"
---

# ecryptfsd(8) - Linux man page

## Name

ecryptfsd - user-space eCryptfs daemon.

## Description

**ecryptfsd** is a userspace daemon that runs as the user performing file operations under the eCryptfs mount point. It services public key requests from the eCryptfs kernel module; these requests are sent via netlink on file open events. ecryptfsd only needs to be run when a mount is done with a public key module.

The daemon can be started simply by running *ecryptfsd* . ecryptfsd will register itself with the kernel as the daemon that should service all eCryptfs filesystem requests done under the context of the user who runs the daemon.

## See Also

**[ecryptfs](https://linux.die.net/man/7/ecryptfs)** (7), **[ecryptfs-manager](https://linux.die.net/man/8/ecryptfs-manager)** (8), **[mount.ecryptfs](https://linux.die.net/man/8/mount.ecryptfs)** (8)

*/usr/share/doc/ecryptfs-utils/ecryptfs-faq.html*
[http://launchpad.net/ecryptfs/](http://launchpad.net/ecryptfs/)

## Author

This manpage was written by William Lima <[wlima.amadeus@gmail.com](mailto:wlima.amadeus@gmail.com)> for the Ubuntu system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.

On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.