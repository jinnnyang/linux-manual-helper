---
title: 0desktop(1) - Linux man page
source: "https://linux.die.net/man/1/0desktop"
---

# 0desktop(1) - Linux man page

## Name

0desktop -- add programs to the desktop environment

## Synopsis

**0destkop** [ **URI** ]

**0destkop --manage**

## Description

0desktop can be used to create launchers for Zero Install applications in desktop environments supporting the freedesktop.org menu specification (e.g. GNOME and KDE).

If the URI of a Zero Install application is given, this application is added. Without a URI, a dialog box is displayed prompting the user to specify what to add. On success, a launcher is added to the user's menu which, when invoked, runs the application using the command "0launch URI".

## Files

~/.local/share/applications
: Default directory in which the .desktop file for the new launcher is created.

## License

Copyright © 2010 Thomas Leonard.

You may redistribute copies of this program under the terms of the GNU Lesser General Public License.

## Bugs

Please report bugs to the developer mailing list:

[http://0install.net/support.html](http://0install.net/support.html)

## Author

Zero Install was created by Thomas Leonard.

## See Also

**[0alias](https://linux.die.net/man/1/0alias)** (1), **[0launch](https://linux.die.net/man/1/0launch)** (1)

The Zero Install web-site:

***[http://0install.net](http://0install.net/)***