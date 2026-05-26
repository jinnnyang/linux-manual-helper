---
title: seahorse-daemon(1) - Linux man page
source: "https://linux.die.net/man/1/seahorse-daemon"
---

# seahorse-daemon(1) - Linux man page

## Name

seahorse-daemon - seahorse pass phrase caching agent

## Synopsis

**seahorse-daemon** [ *OPTION* ... ]

## Description

Seahorse is a GNOME application for managing encryption keys.

This is the daemon program which provides services to other parts of Seahorse, and shares your keys over the network if so desired.

## Options

### Help options

**-?, --help**
: Show summary of all options and exit.

**--usage**
: Display brief usage message and exit.

### Application options

**-d, --no-daemonize**
: Do not daemonize seahorse-daemon.

### Additional options

In addition, the usual GTK+ and GNOME command line options apply. See the output of --help for details.

## Version

This man page describes **seahorse-daemon** version 0.9.x.

## Bugs

If you find a bug, please report it at [http://bugzilla.gnome.org/enter_bug.cgi?product=seahorse](http://bugzilla.gnome.org/enter_bug.cgi?product=seahorse).

## Authors

Jacob Perkins <[jap1@users.sourceforge.net](mailto:jap1@users.sourceforge.net)>

Jose Carlos Garcia Sogo <[jsogo@users.sourceforge.net](mailto:jsogo@users.sourceforge.net)>

Jean Schurger <[jk24@users.sourceforge.net](mailto:jk24@users.sourceforge.net)>

Stef Walter <[stef@memberwebs.com](mailto:stef@memberwebs.com)>

Adam Schreiber <[sadam@clemson.edu](mailto:sadam@clemson.edu)>

This man page was originally written by Michael Mende <[debian@menole.net](mailto:debian@menole.net)> for the Debian system.

## Copyright

Copyright © 2001, 2002 Jose Carlos Garcia Sogo  
Copyright © 2002, 2003 Jacob Perkins  
Copyright © 2004, 2006 Stef Walter, Adam Schreiber

## License

You are free to distribute this software under the terms of the GNU General Public License.  
Documentation and help files are covered by GFDL license.

## See Also

*****[seahorse-tool](https://linux.die.net/man/1/seahorse-tool)** (1)*** , *****[seahorse-agent](https://linux.die.net/man/1/seahorse-agent)** (1)*** ,