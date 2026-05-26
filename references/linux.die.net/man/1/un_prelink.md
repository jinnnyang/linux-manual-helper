---
title: un_prelink.plug(1) - Linux man page
source: "https://linux.die.net/man/1/un_prelink.plug"
---

# un_prelink.plug(1) - Linux man page

## Name

un_prelink.plug - a plugin for rpmrebuild, to revert prelink

## Synopsis

rpmrebuild --include un_prelink.plug < *packagename* >

## Description

use this plugin to revert prelink.

prelink is a program which modifies ELF shared libraries and ELF dynam- ically linked binaries, so that the time which dynamic linker needs for their relocation at startup significantly decreases and also due to fewer relocations the run-time memory consumption decreases too.

## Options

**-h, --help**
: output help information plugins option and exit.

**-v, --version**
: print plugin version and exit

## Files

**un_prelink.sh**
: contains the code for change-files

**un_prelink.plug**
**un_prelink.plug.1**
: 
  is this man page

## Environment

## Examples

rpmrebuild --include un_prelink.plug apache

to build apache package with not prelinked binaries

## Authors

Eric Gerbier <[gerbier@users.sourceforge.net](mailto:gerbier@users.sourceforge.net)>, based on code from Han Holl

See <URL:[http://rpmrebuild.sourceforge.net/](http://rpmrebuild.sourceforge.net/)>.

## Notes

## Copyright

rpmrebuild is copyright (C) 2011 by Eric Gerbier.

this program is distributed under GNU General Public License
: It is provided "as is", without any express or implied warranties. See the file COPYING for details.

## See Also

***[rpm](https://linux.die.net/man/8/rpm)** (8)* , ***[rpmbuild](https://linux.die.net/man/8/rpmbuild)** (8)* , ***[rpmrebuild_plugins](https://linux.die.net/man/1/rpmrebuild_plugins)** (1)*  
***[compat_digest.plug](https://linux.die.net/man/1/compat_digest.plug)** (1)* , ***[demo.plug](https://linux.die.net/man/1/demo.plug)** (1)* , ***[demofiles.plug](https://linux.die.net/man/1/demofiles.plug)** (1)* , ***[nodoc.plug](https://linux.die.net/man/1/nodoc.plug)** (1)* , ***[uniq.plug](https://linux.die.net/man/1/uniq.plug)** (1)* , ***[file2pacdep.plug](https://linux.die.net/man/1/file2pacdep.plug)** (1) **[set_tag.plug](https://linux.die.net/man/1/set_tag.plug)** (1) **un_prelink.plug** (1)*  
man -k rrp for plugins specific manpages