---
title: demo.plug(1) - Linux man page
source: "https://linux.die.net/man/1/demo.plug"
---

# demo.plug(1) - Linux man page

## Name

demo.plug - a dummy plugin for rpmrebuild, to show how the plugin work on spec file

## Synopsis

rpmrebuild --include demo.plug < *packagename* >  
or  
rpmrebuild --change-spec-{type}="demo.sh [ *option* ]" < *packagename* >

the first form apply all changes  
the second allow to choose which part to change, and plugin options

## Description

this plugin is to show how the plugin work  
it will just add plugin type name begin of line in spec file. The spec file will not work any more but will show which parts can be modified

## Options

**-h, --help**
: output help information plugins option and exit.

**-v, --version**
: print plugin version and exit

**-n, --null**
: do not add anything : just echo spec file

## Files

**demo.plug**
: is the 'include file' for a quicker use

**demo.sh**
: contains the code for change-spec*

**demo.plug.1**
: is this man page

## Examples

**rpmrebuild --include demo.plug rpm**

will build, apply plugin to spec file, then edit it

## Authors

Eric Gerbier <[gerbier@users.sourceforge.net](mailto:gerbier@users.sourceforge.net)>

See <URL:[http://rpmrebuild.sourceforge.net/](http://rpmrebuild.sourceforge.net/)>.

## Notes

this plugin is given as an example of what can be done

## Copyright

rpmrebuild is copyright (C) 2004 by Eric Gerbier.  
this program is distributed under GNU General Public License  
It is provided "as is", without any express or implied warranties. See the file COPYING for details.

## See Also

***[rpm](https://linux.die.net/man/8/rpm)** (8)* , ***[rpmbuild](https://linux.die.net/man/8/rpmbuild)** (8)* , ***[rpmrebuild_plugins](https://linux.die.net/man/1/rpmrebuild_plugins)** (1)*  
***[compat_digest.plug](https://linux.die.net/man/1/compat_digest.plug)** (1)* , ***demo.plug** (1)* , ***[demofiles.plug](https://linux.die.net/man/1/demofiles.plug)** (1)* , ***[nodoc.plug](https://linux.die.net/man/1/nodoc.plug)** (1)* , ***[uniq.plug](https://linux.die.net/man/1/uniq.plug)** (1)* , ***[file2pacdep.plug](https://linux.die.net/man/1/file2pacdep.plug)** (1) **[set_tag.plug](https://linux.die.net/man/1/set_tag.plug)** (1) **[unset_tag.plug](https://linux.die.net/man/1/unset_tag.plug)** (1)*  
man -k rrp for plugins specific manpages

## Referenced By

**[un_prelink.plug](https://linux.die.net/man/1/un_prelink.plug)** (1)