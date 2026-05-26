---
title: unset_tag.plug(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/unset_tag.plug"
---

# unset_tag.plug(1) - Linux man page

## Name

unset_tag.plug - a plugin for rpmrebuild, to comment a tag key in spec file

## Synopsis

rpmrebuild --change-spec-preamble="unset_tag.sh *-t tagkey "* < *packagename* >  
or  
TAG_ID=tagkey  
rpmrebuild --include unset_tag.plug < *packagename* >

## Description

this plugin allow to comment a tag key in spec file

## Options

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJXSrdWAroqY1WQWo67vRyI&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTFW0qh6xnkXkdr-k4C2NaRsltJrNhhiuHOdWzt7uVVVsPiNFktXzPbwALXwWxr8VzUjA-B33F1dw49-IwFhoeO4Kqzuw)

**-h, --help**
: output help information plugins option and exit.

**-v, --version**
: print plugin version and exit

**-t, --tag** tagkey
: comment the tagkey line

## Files

**unset_tag.sh**
: contains the code for change-spec-preamble

**unset_tag.plug**
**unset_tag.plug.1**
: is this man page

## Environment

TAG_ID : name of the spec tag to comment

## Examples

**rpmrebuild --change-spec-preamble="unset_tag.sh -t BuildArch" apache**  
you can do the same with the following syntax  
TAG_ID=BuildArch rpmrebuild --include unset_tag.plug apache

to comment the BuildArch tag for the package apache

## Authors

Eric Gerbier <[gerbier@users.sourceforge.net](mailto:gerbier@users.sourceforge.net)>

See <URL:[http://rpmrebuild.sourceforge.net/](http://rpmrebuild.sourceforge.net/)>.

## Notes

a very simple but real plugin

## Copyright

rpmrebuild is copyright (C) 2011 by Eric Gerbier.  
this program is distributed under GNU General Public License  
It is provided "as is", without any express or implied warranties. See the file COPYING for details.

## See Also

***[rpm](https://linux.die.net/man/8/rpm)** (8)* , ***[rpmbuild](https://linux.die.net/man/8/rpmbuild)** (8)* , ***[rpmrebuild_plugins](https://linux.die.net/man/1/rpmrebuild_plugins)** (1)*  
***[compat_digest.plug](https://linux.die.net/man/1/compat_digest.plug)** (1)* , ***[demo.plug](https://linux.die.net/man/1/demo.plug)** (1)* , ***[demofiles.plug](https://linux.die.net/man/1/demofiles.plug)** (1)* , ***[nodoc.plug](https://linux.die.net/man/1/nodoc.plug)** (1)* , ***[uniq.plug](https://linux.die.net/man/1/uniq.plug)** (1)* , ***[file2pacdep.plug](https://linux.die.net/man/1/file2pacdep.plug)** (1) **[set_tag.plug](https://linux.die.net/man/1/set_tag.plug)** (1) **unset_tag.plug** (1)*  
man -k rrp for plugins specific manpages