---
title: byobu-select-backend(1) - Linux man page
source: "https://linux.die.net/man/1/byobu-select-backend"
---

# byobu-select-backend(1) - Linux man page

## Name

byobu-select-backend - select your default Byobu backend window manager

## Synopsis

**byobu-select-backend** [screen|tmux]

## Description

**byobu-select-backend** is an application that lists the available Byobu backends and allows you to select your default.

You can select one of either **[screen](https://linux.die.net/man/1/screen)** (1) or **[tmux](https://linux.die.net/man/1/tmux)** (1) on the command line, or giving no command line parameters, the utility will run interactively.

This utility will only affect which backend is used by default when simply running, **[byobu](https://linux.die.net/man/1/byobu)** (1). Note that at any time, you can force the backend of a particular session by running the helpers, **[byobu-screen](https://linux.die.net/man/1/byobu-screen)** (1) or **[byobu-tmux](https://linux.die.net/man/1/byobu-tmux)** (1).

## Files

*~/.byobu/backend*

## See Also

**[byobu](https://linux.die.net/man/1/byobu)** (1), **[byobu-screen](https://linux.die.net/man/1/byobu-screen)** (1), **[byobu-tmux](https://linux.die.net/man/1/byobu-tmux)** (1), **[screen](https://linux.die.net/man/1/screen)** (1), **[tmux](https://linux.die.net/man/1/tmux)** (1)

[http://launchpad.net/byobu](http://launchpad.net/byobu)

## Author

This manpage and the utility were written by Dustin Kirkland <[kirkland@ubuntu.com](mailto:kirkland@ubuntu.com)> for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document and the utility under the terms of the GNU General Public License, Version 3 published by the Free Software Foundation.

The complete text of the GNU General Public License can be found in */usr/share/common-licenses/GPL* on Debian/Ubuntu systems, or in */usr/share/doc/fedora-release-*/GPL* on Fedora systems, or on the web at [http://www.gnu.org/licenses/gpl.txt](http://www.gnu.org/licenses/gpl.txt).