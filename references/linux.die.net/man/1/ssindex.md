---
title: ssindex(1) - Linux man page
source: "https://linux.die.net/man/1/ssindex"
---

# ssindex(1) - Linux man page

## Name

ssindex - generate index data for spreadsheet files

## Synopsis

**ssindex** [ *OPTIONS* ] [ *FILES* ]

## Description

This manual page briefly documents the **ssindex** command.

**ssindex** is a command line utility to generate index data for various spreadsheet file formats. It is primarily used by the **Beagle** indexing sub-system and search aggregator.

## Options

This program follows the usual GNU command line syntax, with single letter options starting with a single dash ('-') and longer options starting with two dashes ('--').

**Main options**

**-E, --import-encoding=** *ENCODING*
: Specify an encoding for imported content

**-i, --index**
: Index the given files

**-m, --list-mime-types**
: List the MIME types which ssindex is able to read

**Help options**

**-v, --version**
: Display ssindex's version

**-?, --help**
: Display the supported options

**--usage**
: Display a brief usage message

**Path options**

**-L, --lib-dir=** *STRING*
: Set the root library directory

**-D, --data-dir=** *STRING*
: Adjust the root data directory

## License

**ssindex** is licensed under the terms of the General Public License (GPL), version 2. For information on this license look at the source code that came with the software or see the GNU project page.

## Copyright

The copyright on **ssindex** and the **gnumeric** software and source code is held by the individual authors as is documented in the source code.

## Author

**ssindex** 's primary author is Jody Goldberg <[jody@gnome.org](mailto:jody@gnome.org)>; **ssindex** builds on the **gnumeric** codebase.

The initial version of this manpage was written by J.H.M. Dassen (Ray) <[jdassen@debian.org](mailto:jdassen@debian.org)>.

## See Also

**beagled** (1), **[gnumeric](https://linux.die.net/man/1/gnumeric)** (1), **[ssconvert](https://linux.die.net/man/1/ssconvert)** (1), **[ssgrep](https://linux.die.net/man/1/ssgrep)** (1)

The Gnumeric Homepage.

The GNOME project page.