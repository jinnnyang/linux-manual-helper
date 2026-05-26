---
title: debuginfo-install(1) - Linux man page
source: "https://linux.die.net/man/1/debuginfo-install"
---

# debuginfo-install(1) - Linux man page

## Name

debuginfo-install

## Synopsis

**debuginfo-install** package

## Description

**debuginfo-install** is a program which installs the RPMs needed to debug the specified package. The package argument can be a wildcard, but will only match installed packages. **debuginfo-install** will then enable any debuginfo repositories, and install the relevant debuginfo rpm.

## Examples

Download and install all the RPMs needed to debug the kernel RPM:
: **debuginfo-install** kernel

## Warning Messages

Could not find debuginfo for:
: You may sometimes see warning messages about certain packages not being found if you run debuginfo-install for a wildcard or glob. Debuginfo packages are not necessary for "noarch" RPMs; these will generate a warning message. Additionally, On 64-bit systems, no multilib debuginfo packages are published, so if you have 32-bit packages installed, these will also generate warning messages.

## Files

As debuginfo-install uses YUM libraries for retrieving all the information, it relies on YUM configuration for its default values like which repositories to use. Consult YUM documentation for details:

```
/etc/yum.conf
/etc/yum/repos.d/
/var/cache/yum/
```

## See Also

```
yum.conf (5)http://yum-utils.baseurl.org/
http://yum.baseurl.org/
```

## Authors

```
See the Authors file included with this program.
```

## Bugs

There are of course no bugs, but should you find any, you should first consult the FAQ section on [http://yum.baseurl.org/wiki/Faq](http://yum.baseurl.org/wiki/Faq) and if unsuccessful in finding a resolution contact the mailing list: [yum-devel@lists.baseurl.org](mailto:yum-devel@lists.baseurl.org). To file a bug use [http://bugzilla.redhat.com](http://bugzilla.redhat.com/) for Fedora/RHEL/Centos related bugs and [http://yum.baseurl.org/report](http://yum.baseurl.org/report) for all other bugs.