---
title: yum-complete-transaction(8) - Linux man page
source: "https://linux.die.net/man/8/yum-complete-transaction"
---

# yum-complete-transaction(8) - Linux man page

## Name

yum-complete-transaction

## Synopsis

**yum-complete-transaction** [options]

## General Options

**-h, --help**
: Help; display a help message and then quit.

**--cleanup-only**
: Only clean up only transaction journal files and exit.

## Description

**yum-complete-transaction** is a program which finds incomplete or aborted yum transactions on a system and attempts to complete them. It looks at the transaction-all* and transaction-done* files which can normally be found in /var/lib/yum if a yum transaction aborted in the middle of execution.

If it finds more than one unfinished transaction it will attempt to complete the most recent one first. You can run it more than once to clean up all unfinished transactions.

## Files

As yum-complete-transaction uses YUM libraries for retrieving all the information, it relies on YUM configuration for its default values like which repositories to use. Consult YUM documentation for details:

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