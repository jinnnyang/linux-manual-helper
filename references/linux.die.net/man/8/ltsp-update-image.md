---
title: ltsp-update-image(8) - Linux man page
source: "https://linux.die.net/man/8/ltsp-update-image"
---

# ltsp-update-image(8) - Linux man page

## Name

ltsp-update-image - Generate an NBD image from an LTSP chroot

## Synopsis

**ltsp-update-image** [OPTION] [CHROOT...]

## Description

**ltsp-update-image** generates a compressed squashfs image from an LTSP chroot and exports it with ***nbd-server** (1)* . CHROOT can be a full path or a subdirectory of the /opt/ltsp base directory, and it defaults to the host architecture if unset.

## Options

**-b --base=**
: The LTSP base directory. Defaults to "/opt/ltsp".

**-c --cleanup**
: Temporarily remove user accounts, logs, caches etc from the chroot before exporting the image. The chroot arch is required to be compatible with the server arch.

**-e --exclude=**
: List of dirs/files to exclude from the image. This is in addition to /etc/ltsp/ltsp-update-image.excludes.

**-f --config-nbd**
: Generate appropriate nbd-server configuration files. It's automatically set if NFS isn't used or if other LTSP generated nbd-server configuration files already exist.

**-h --help**
: The application help page.

**-m --no-compress**
: Don't compress the generated image.

**-n --no-backup**
: Don't backup chroot.img to chroot.img.old.

**-r --revert**
: Swap chroot.img with chroot.img.old and update kernels.

## See Also

***[ltsp-build-client](https://linux.die.net/man/8/ltsp-build-client)** (8)* , ***[ltsp-update-kernels](https://linux.die.net/man/8/ltsp-update-kernels)** (8)* , ***[ltsp-update-sshkeys](https://linux.die.net/man/8/ltsp-update-sshkeys)** (8)* , ***mksquashfs** (1)* , ***nbd-server** (1)* .

## Availability

**ltsp-update-image** is part of **ltsp** package and the latest versions are available in source form from [https://launchpad.net/ltsp](https://launchpad.net/ltsp).

## Man Page Author

Copyright 2012 Alkis Georgopoulos <[alkisg@gmail.com](mailto:alkisg@gmail.com)>, distributed under the terms of the GNU General Public License version 2 or any later version.

## Referenced By

**[nbdrootd](https://linux.die.net/man/8/nbdrootd)** (8)