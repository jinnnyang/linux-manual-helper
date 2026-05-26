---
title: yum-changelog(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/yum-changelog"
---

# yum-changelog(1) - Linux man page

## Name

**yum-changelog**

## Synopsis

The **yum-changelog** package

## Description

*****yum-changelog** (1)*** is a Yum plugin for viewing package changelogs before/after updating. yum will invoke *****yum-changelog** (1)*** plugin if the **--changelog** option or the **changelog** command is used with yum.

## Options

--changelog
: Show changelog delta of updated packages

## Commands

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEKf-eJViZl-FTQs1H9Nn0-s&pixel=true) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQOKipIOLaSLwnbhp6c7YEzVMivcmXS3zO1ETcN8wCVgSlocqoAp75IOlM36j06OHXZh2bnXHkGnfm1lF3V0GkCMeti9Q)

changelog
: Show changelog data of packages listed (same format as the list command). The first argument is required and is either "all" for all the changelog entries, a date for the changelog entries since a specified point in time or a number for a given number of changelog entries.

## Files

*/etc/yum/pluginconf.d/changelog.conf*

> The system wide configuration file. See *****[yum-changelog.conf](https://linux.die.net/man/5/yum-changelog.conf)** (5)*** for more information.

## Examples

# yum **changelog** 2008-Jan yum\*  
Listing changelogs since: 2008-01-18

yum-versionlock-1.1.11-1.fc8.noarch installed  
* Wed Jan 30 17:00:00 2008 Tim Lauridsen <[timlau@fedoraproject.org](mailto:timlau@fedoraproject.org)>  
- mark as 1.1.11

changelog stats. 33 pkgs, 12 source pkgs, 1 changelog

# yum update ktechlab **--changelog**  
Loading "changelog" plugin  
Setting up Update Process  
Setting up repositories  
[..]  
Resolving Dependencies  
--> Populating transaction set with selected packages. Please wait.  
---> Package ktechlab.i386 0:0.3-6 set to be updated  
--> Running transaction check

Changes in packages about to be updated:

ktechlab - 0.3-6.i386  
* Wed Nov 22 23:00:00 2006 Chitlesh Goorah - 0.3-6  
- Rebuilt due to new gpsim-devel release

## Bugs

There are of course no bugs, but should you find any, you should first consult the FAQ section on [http://yum.baseurl.org/wiki/Faq](http://yum.baseurl.org/wiki/Faq) and if unsuccessful in finding a resolution contact the mailing list: [yum-devel@lists.baseurl.org](mailto:yum-devel@lists.baseurl.org). To file a bug use [http://bugzilla.redhat.com](http://bugzilla.redhat.com/) for Fedora/RHEL/Centos related bugs and [http://yum.baseurl.org/report](http://yum.baseurl.org/report) for all other bugs.

## Availability

yum-changelog is available via:

```
# yum install yum-changelog
```

## Authors

> Chitlesh Goorah <[chitlesh@fedoraproject.org](mailto:chitlesh@fedoraproject.org)>  
> Panu Matilainen <[pmatilai@laiskiainen.org](mailto:pmatilai@laiskiainen.org)>  
> James Antill <[james@and.org](mailto:james@and.org)>

## See Also

*****yum** (1)***