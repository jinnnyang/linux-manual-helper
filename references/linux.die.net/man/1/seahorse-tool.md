---
title: seahorse-tool(1) - Linux man page
source: "https://linux.die.net/man/1/seahorse-tool"
---

# seahorse-tool(1) - Linux man page

## Name

seahorse-tool - PGP/GnuPG file encryption for the GNOME Desktop

## Synopsis

**seahorse-tool** [ *OPTION* ... ]

## Description

Seahorse is a GNOME application for managing encryption keys. **seahorse-tool** allows you to encrypt, decrypt or sign files. It is integrated into the nautilus right-click menu, but can also be used from the command line.

## Options

### Help options

**-?, --help**
: Show summary of all options and exit.

**--usage**
: Display brief usage message and exit.

### Application options

**-i** *FILE* , **--import** *FILE*
: Import keys from the FILE.

**-e** *FILE* , **--encrypt** *FILE*
: Encrypt FILE.

**-s** *FILE* , **--sign** *FILE*
: Sign FILE with default key.

**-d** *FILE* , **--decrypt** *FILE*
: Decrypt encrypted FILE.

**-v** *FILE* , **--verify *FILE***
: Verify signature FILE.

**-T, --uri-list**
: Read list of URIs on standard in.

**--version**
: Show version information and exit.

### Additional options

In addition, the usual GTK+ and GNOME command line options apply. See the output of --help for details.

## Version

This man page describes **seahorse** version 0.9.

## Bugs

If you find a bug, please report it at [http://bugzilla.gnome.org/enter_bug.cgi?product=seahorse](http://bugzilla.gnome.org/enter_bug.cgi?product=seahorse).

## Authors

Jacob Perkins <[jap1@users.sourceforge.net](mailto:jap1@users.sourceforge.net)>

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

*****[seahorse-daemon](https://linux.die.net/man/1/seahorse-daemon)** (1)*** ,

## Referenced By

**[seahorse-agent](https://linux.die.net/man/1/seahorse-agent)** (1)