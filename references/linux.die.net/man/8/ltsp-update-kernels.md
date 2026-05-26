---
title: ltsp-update-kernels(8) - Linux man page
source: "https://linux.die.net/man/8/ltsp-update-kernels"
---

# ltsp-update-kernels(8) - Linux man page

## Name

ltsp-update-kernels - Copy LTSP chroot kernels to TFTP directories.

## Synopsis

**ltsp-update-kernels** [OPTION] [CHROOT...]

## Description

**ltsp-update-kernels** copies the boot/ directory from LTSP chroots to the TFTP directories in order to make them available to PXE clients. Copying kernels from inside NBD images is also supported. CHROOT can be a full path or a subdirectory of the /opt/ltsp base directory, and if it's unset, all available chroots are processed.

## Options

**-b --base=**
: The LTSP base directory. Defaults to "/opt/ltsp".

**-h --help**
: The application help page.

## See Also

***[ltsp-build-client](https://linux.die.net/man/8/ltsp-build-client)** (8)* , ***[ltsp-update-image](https://linux.die.net/man/8/ltsp-update-image)** (8)* , ***[ltsp-update-sshkeys](https://linux.die.net/man/8/ltsp-update-sshkeys)** (8)* .

## Availability

**ltsp-update-kernels** is part of **ltsp** package and the latest versions are available in source form from [https://launchpad.net/ltsp](https://launchpad.net/ltsp).

## Man Page Author

Copyright 2012 Alkis Georgopoulos <[alkisg@gmail.com](mailto:alkisg@gmail.com)>, distributed under the terms of the GNU General Public License version 2 or any later version.