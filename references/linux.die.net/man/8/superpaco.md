---
title: superpaco(8) - Linux man page
source: "https://linux.die.net/man/8/superpaco"
---

# superpaco(8) - Linux man page

## Name

superpaco - Debian, RPM or Slackware package installation support for **[paco](https://linux.die.net/man/8/paco)** (8).

## Synopsis

**superpaco** [OPTIONS] <packages>

## Description

**superpaco** performs the installation of Debian, RPM or Slackware binary packages, without requiring the use of ****dpkg** (8)** , ****[rpm](https://linux.die.net/man/8/rpm)** (8)** or ****pkgtool** (8)** . The installations are logged by paco (but see option **-n** below),

To install RPM packages, ****[cpio](https://linux.die.net/man/1/cpio)** (1)** and ( ****rpm2cpio** (1)** or **rpmunpack** ) are required.

## Options

**-h, --help**

: Display a brief usage message and exit.

**-v, --version**
: Display version information and exit.

**-q, --quiet**
: Be silent, except for errors.

**-n, --no-paco**
: Do not use paco to log the installation.

**--root** = *PATH*
: When installing the files, use PATH as the root directory.

**-s, --strip-release**
: Remove the release suffix from the name of the package (e.g. 'foo-1.0.2-2.1' --> 'foo-1.0.2').

## Web Site

[http://paco.sourceforge.net](http://paco.sourceforge.net/)

## Copyright

Copyright © 2004-2009 David Rosal <[davidrr@sourceforge.net](mailto:davidrr@sourceforge.net)>  
This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.

## See Also

**[paco](https://linux.die.net/man/8/paco)** (8), **[pacorc](https://linux.die.net/man/5/pacorc)** (5), **[pacoball](https://linux.die.net/man/8/pacoball)** (8), **[rpm2paco](https://linux.die.net/man/8/rpm2paco)** (8)