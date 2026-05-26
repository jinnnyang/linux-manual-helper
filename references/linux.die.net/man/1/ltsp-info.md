---
title: ltsp-info(1) - Linux man page
source: "https://linux.die.net/man/1/ltsp-info"
---

# ltsp-info(1) - Linux man page

## Name

ltsp-info -- display troubleshooting information about ltsp server and chroots

## Synopsis

**ltsp-info**

## Description

**ltsp-info** will display information useful to troubleshooting issues on an LTSP server. Information should include server distro and release, versions of LTSP related packages installed on the server, LTSP chroots and their package versions, LTSP image files and ***[lts.conf](https://linux.die.net/man/5/lts.conf)** (5)* .

## Options

**--verbose**
: Display more information, such as including the contents of detected files.

**--no-server-info**
: Do not display server information.

## Example

ltsp-info

## See Also

***[lts.conf](https://linux.die.net/man/5/lts.conf)** (5)*

## Availability

**ltsp-info** is part of **ltsp** package and the latest versions are available in source form from [https://launchpad.net/products/ltsp](https://launchpad.net/products/ltsp) (link to URL [https://launchpad.net/products/ltsp](https://launchpad.net/products/ltsp)) .

## Author

Copyright 2006-2010 Vagrant Cascadian <[vagrant@freegeek.org](mailto:vagrant@freegeek.org)>, distributed under the terms of the GNU General Public License version 2 or any later version.