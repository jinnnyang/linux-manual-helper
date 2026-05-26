---
title: byobu-launcher-install(1) - Linux man page
source: "https://linux.die.net/man/1/byobu-launcher-install"
---

# byobu-launcher-install(1) - Linux man page

## Name

byobu-launcher-install - Byobu Launcher installation utility

## Synopsis

byobu-launcher-install [-n|--no-logout]

## Description

**byobu-launcher-install** (1) is a simple utilty that will add a line to your *$HOME/.profile* file which launches **[byobu](https://linux.die.net/man/1/byobu)** (1) any time you login through **[ssh](https://linux.die.net/man/1/ssh)** (1) or on a **[console](https://linux.die.net/man/4/console)** (4).

By default, when users detach from the **[byobu](https://linux.die.net/man/1/byobu)** (1) session they will also logout. Users can change this behavior by adding the [-n|--no-logout] option when they run **byobu-launcher-install** (1).

You can disable this behavior entirely at any time with the ****[byobu-launcher-uninstall](https://linux.die.net/man/1/byobu-launcher-uninstall)** (1) utility.**

## See Also

**[screen](https://linux.die.net/man/1/screen)** (1), **[byobu](https://linux.die.net/man/1/byobu)** (1), **[ssh](https://linux.die.net/man/1/ssh)** (1), **[console](https://linux.die.net/man/4/console)** (4), **[byobu-launcher-uninstall](https://linux.die.net/man/1/byobu-launcher-uninstall)** (1)

[http://launchpad.net/byobu](http://launchpad.net/byobu)

## Author

This manpage and the utility were written by Dustin Kirkland <[kirkland@ubuntu.com](mailto:kirkland@ubuntu.com)> for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document and the utility under the terms of the GNU General Public License, Version 3 published by the Free Software Foundation.

The complete text of the GNU General Public License can be found in */usr/share/common-licenses/GPL* on Debian/Ubuntu systems, or in */usr/share/doc/fedora-release-*/GPL* on Fedora systems, or on the web at [http://www.gnu.org/licenses/gpl.txt](http://www.gnu.org/licenses/gpl.txt).

## Referenced By

**[byobu-enable](https://linux.die.net/man/1/byobu-enable)** (1)