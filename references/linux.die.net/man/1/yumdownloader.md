---
title: yumdownloader(1) - Linux man page
source: "https://linux.die.net/man/1/yumdownloader"
---

# yumdownloader(1) - Linux man page

## Name

yumdownloader

## Synopsis

**yumdownloader** [options] package1 [package2...]

## Description

**yumdownloader** is a program for downloading RPMs from Yum repositories.

## General Options

**-h, --help**
: Help; display a help message and then quit.

**--destdir DIR**
: Specify a destination directory for the download. Defaults to the current directory.

**--urls**
: Instead of downloading RPMs, list the URLs that would be downloaded.

**--resolve**
: When downloading RPMs, resolve dependencies and also download the required packages.

**--source**
: Instead of downloading the binary RPMs, download the source RPMs.

**--archlist=ARCH1[,ARCH2...]**
: Limit the query to packages of given **architecture** (s). Valid values are all architectures known to rpm/yum such as 'i386' and 'src' for source RPMS. Note that repoquery will now change yum's "arch" to the first value in the archlist. So "--archlist=i386,i686" will change yum's canonical arch to i386, but allow packages of i386 and i686.

## Additional Options

Yumdownloader inherits all other options from yum. See the ***[yum](https://linux.die.net/man/8/yum)** (8)* man page for more information

## Examples

Download the kernel RPM to /var/tmp:
: **yumdownloader --destdir /var/tmp kernel**

List the URL for the kernel and kernel-smp RPMs:
: **yumdownloader --urls kernel kernel-smp**

## Files

As yumdownloader uses YUM libraries for retrieving all the information, it relies on YUM configuration for its default values like which repositories to use. Consult YUM documentation for details:

```
/etc/yum.conf
/etc/yum/repos.d/
/var/cache/yum/
```

## See Also

```
yum.conf (5)http://yum.baseurl.org/
```

## Authors

```
See the Authors file included with this program.
```

## Bugs

There are of course no bugs, but should you find any, you should first consult the FAQ section on [http://yum.baseurl.org/wiki/Faq](http://yum.baseurl.org/wiki/Faq) and if unsuccessful in finding a resolution contact the mailing list: [yum-devel@lists.baseurl.org](mailto:yum-devel@lists.baseurl.org). To file a bug use [http://bugzilla.redhat.com](http://bugzilla.redhat.com/) for Fedora/RHEL/Centos related bugs and [http://yum.baseurl.org/report](http://yum.baseurl.org/report) for all other bugs.

## Referenced By

**[yum-utils](https://linux.die.net/man/1/yum-utils)** (1)