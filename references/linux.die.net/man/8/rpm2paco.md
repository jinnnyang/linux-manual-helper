---
title: rpm2paco(8) - Linux man page
source: "https://linux.die.net/man/8/rpm2paco"
---

# rpm2paco(8) - Linux man page

## Name

rpm2paco - create paco logs from a local RPM database

## Synopsis

**rpm2paco** [OPTIONS] <packages>

## Description

**rpm2paco** is a shell script that create ****[paco](https://linux.die.net/man/8/paco)** (8)** logs from ****[rpm](https://linux.die.net/man/8/rpm)** (8)** ones. The newly created logs are placed into the paco log directory automatically.

Is not mandatory to add the version suffix to the input packages, since rpm adds it automatically.

## Options

**-a, --all**

: Read the whole rpm database of the system, and create a paco log for each logged package. Warning: for more than a few packages, this may take a long time.

**-q, --quiet**
: Be quiet, except for errors.

**-f, --force**
: Force overwrite of any already logged package. By default they are skipped.

**-j, --sync-version**
: Remove obsolete versions of the packages from the paco database. For instance, if foo-1.0 is beeing imported, and foo-2.4 is logged by paco but not by rpm, remove foo-2.4 from the paco database.

**-s, --strip-release**
: Remove the release suffix from the name of the package (e.g. 'foo-1.0.2-2.1' --> 'foo-1.0.2').

**-h, --help**
: Print a usage message and exit.

**-v, --version**
: Print version information and exit.

## Web Site

[http://paco.sourceforge.net](http://paco.sourceforge.net/)

## Copyright

Copyright © 2004-2009 David Rosal <[davidrr@sourceforge.net](mailto:davidrr@sourceforge.net)>  
This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.

## See Also

**[paco](https://linux.die.net/man/8/paco)** (8), **[pacorc](https://linux.die.net/man/5/pacorc)** (5), **[superpaco](https://linux.die.net/man/8/superpaco)** (8), **[pacoball](https://linux.die.net/man/8/pacoball)** (8)