---
title: set_tag.plug(1) - Linux man page
source: "https://linux.die.net/man/1/set_tag.plug"
---

# set_tag.plug(1) - Linux man page

## Name

set_tag.plug - a plugin for rpmrebuild, to replace a tag value in spec file

## Synopsis

rpmrebuild --change-spec-preamble="set_tag.sh *-t tag value"* < *packagename* >  
or  
TAG_ID=tag  
TAG_VAL=value  
rpmrebuild --include set_tag.plug < *packagename* >

## Description

this plugin allow to replace a tag value in spec file

## Options

**-h, --help**
: output help information plugins option and exit.

**-v, --version**
: print plugin version and exit

**-t, --tag** yourtag yourvalue
: replace the value of tag yourtag by yourvalue

## Files

**set_tag.sh**
: contains the code for change-spec-preamble

**set_tag.plug**
**set_tag.plug.1**
: is this man page

## Environment

TAG_ID : name of the spec tag to change  
TAG_VAL : new value for the TAG_ID tag

## Examples

**rpmrebuild --change-spec-preamble="set_tag.sh -t Release 2test" apache**

to change the Release tag to "2test" for the package apache  
you can do the same with the following syntax

TAG_ID=Release  
TAG_VAL="2test"

rpmrebuild --include set_tag.plug apache

## Authors

Eric Gerbier <[gerbier@users.sourceforge.net](mailto:gerbier@users.sourceforge.net)>

See <URL:[http://rpmrebuild.sourceforge.net/](http://rpmrebuild.sourceforge.net/)>.

## Notes

a very simple but real plugin

## Copyright

rpmrebuild is copyright (C) 2008 by Eric Gerbier.  
this program is distributed under GNU General Public License  
It is provided "as is", without any express or implied warranties. See the file COPYING for details.

## See Also

***[rpm](https://linux.die.net/man/8/rpm)** (8)* , ***[rpmbuild](https://linux.die.net/man/8/rpmbuild)** (8)* , ***[rpmrebuild_plugins](https://linux.die.net/man/1/rpmrebuild_plugins)** (1)*  
***[compat_digest.plug](https://linux.die.net/man/1/compat_digest.plug)** (1)* , ***[demo.plug](https://linux.die.net/man/1/demo.plug)** (1)* , ***[demofiles.plug](https://linux.die.net/man/1/demofiles.plug)** (1)* , ***[nodoc.plug](https://linux.die.net/man/1/nodoc.plug)** (1)* , ***[uniq.plug](https://linux.die.net/man/1/uniq.plug)** (1)* , ***[file2pacdep.plug](https://linux.die.net/man/1/file2pacdep.plug)** (1) **set_tag.plug** (1) **[unset_tag.plug](https://linux.die.net/man/1/unset_tag.plug)** (1)*  
man -k rrp for plugins specific manpages

## Referenced By

**[un_prelink.plug](https://linux.die.net/man/1/un_prelink.plug)** (1)