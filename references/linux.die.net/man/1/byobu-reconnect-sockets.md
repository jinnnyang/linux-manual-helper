---
title: byobu-reconnect-sockets(1) - Linux man page
source: "https://linux.die.net/man/1/byobu-reconnect-sockets"
---

# byobu-reconnect-sockets(1) - Linux man page

## Name

byobu-reconnect-sockets - Sourcable script that updates GPG_AGENT_INFO and DBUS_SESSION_BUS_ADDRESS in the environment

## Description

**byobu-reconnect-sockets** is a sourcable bit of shell code that will update the GPG_AGENT_INFO and DBUS_SESSION_BUS_ADDRESS environment variables in the current shell, such that you may restablish connection to **[gpg-agent](https://linux.die.net/man/1/gpg-agent)** (1) and ****[dbus-daemon](https://linux.die.net/man/1/dbus-daemon)** (1)** .

This is often useful when reattaching to a detached Byobu session.

[http://launchpad.net/byobu](http://launchpad.net/byobu)

## Author

This manpage and the utility were written by Dustin Kirkland <[kirkland@ubuntu.com](mailto:kirkland@ubuntu.com)> for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document and the utility under the terms of the GNU General Public License, Version 3 published by the Free Software Foundation.

The complete text of the GNU General Public License can be found in */usr/share/common-licenses/GPL* on Debian/Ubuntu systems, or in */usr/share/doc/fedora-release-*/GPL* on Fedora systems, or on the web at [http://www.gnu.org/licenses/gpl.txt](http://www.gnu.org/licenses/gpl.txt).