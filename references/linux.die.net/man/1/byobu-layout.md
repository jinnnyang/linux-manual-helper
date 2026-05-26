---
title: "byobu-layout(1): Save/restore byobu-tmux laouts - Linux man page"
source: "https://linux.die.net/man/1/byobu-layout"
---

# byobu-layout(1) - Linux man page

## Name

byobu-layout - Save and restore byobu-tmux laouts

## Usage

byobu-layout [save|restore] [name]

## Description

**byobu-layout** will save and restore **[byobu-tmux](https://linux.die.net/man/1/byobu-tmux)** (1) split window layouts.

If 'name' is blank, it operates interactively.

Note that this only works with Byobu when backed by **[tmux](https://linux.die.net/man/1/tmux)** (1), and not **[screen](https://linux.die.net/man/1/screen)** (1).

## See Also

**[byobu](https://linux.die.net/man/1/byobu)** (1), **[tmux](https://linux.die.net/man/1/tmux)** (1)

[http://launchpad.net/byobu](http://launchpad.net/byobu)

## Author

This manpage and the utility were written by Dustin Kirkland <[kirkland@ubuntu.com](mailto:kirkland@ubuntu.com)> for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document and the utility under the terms of the GNU General Public License, Version 3 published by the Free Software Foundation.

The complete text of the GNU General Public License can be found in */usr/share/common-licenses/GPL* on Debian/Ubuntu systems, or in */usr/share/doc/fedora-release-*/GPL* on Fedora systems, or on the web at [http://www.gnu.org/licenses/gpl.txt](http://www.gnu.org/licenses/gpl.txt).