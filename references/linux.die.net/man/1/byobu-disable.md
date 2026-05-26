---
title: byobu-disable(1) - Linux man page
source: "https://linux.die.net/man/1/byobu-disable"
---

# byobu-disable(1) - Linux man page

## Name

byobu-enable, byobu-disable - wrapper script for enabling/disabling automatic startup of byobu after login into text console

## Synopsis

**byobu-enable**

**byobu-disable**

## Description

**byobu-enable** will do two things: 1) run **[byobu-launcher-install](https://linux.die.net/man/1/byobu-launcher-install)** (1) to configure **[byobu](https://linux.die.net/man/1/byobu)** (1) to launch automatically on login 2) then launch **[byobu](https://linux.die.net/man/1/byobu)** (1)

**byobu-disable** will simply run **[byobu-launcher-uninstall](https://linux.die.net/man/1/byobu-launcher-uninstall)** (1).

## Bugs

None found, yet.

## See Also

**[screen](https://linux.die.net/man/1/screen)** (1), **[byobu-config](https://linux.die.net/man/1/byobu-config)** (1), **[byobu-export](https://linux.die.net/man/1/byobu-export)** (1), **[byobu-status](https://linux.die.net/man/1/byobu-status)** (1), ****[byobu-status-detail](https://linux.die.net/man/1/byobu-status-detail)** (1)**

**[http://launchpad.net/byobu](http://launchpad.net/byobu)**

## Author

This manpage was written by Jan Klepek <jan.klepek at gmail.com> and the utility was written by Dustin Kirkland <[kirkland@ubuntu.com](mailto:kirkland@ubuntu.com)> for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 3 published by the Free Software Foundation.

The complete text of the GNU General Public License can be found in */usr/share/common-licenses/GPL* on Debian/Ubuntu systems, or in */usr/share/doc/fedora-release-*/GPL* on Fedora systems, or on the web at [http://www.gnu.org/licenses/gpl.txt](http://www.gnu.org/licenses/gpl.txt).