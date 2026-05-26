---
title: yum-utils(1) - Linux man page
source: "https://linux.die.net/man/1/yum-utils"
---

# yum-utils(1) - Linux man page

## Name

yum-utils - tools for manipulating repositories and extended package management

## Synopsis

```
debuginfo-install  - install debuginfo packages and their dependencies
 package-cleanup  - manage package cleanup, duplicates, orphaned packages and outstanding dependency problems
 repo-graph  - outputs a full package dependency list in dot format
 repo-rss  - generates an RSS feed from one or more repositories
 repoclosure  - reads metadata of repositories, checks dependencies and displays list of unresolved dependencies
 repodiff  - takes two or more repositories, returns a list of added, removed or changed packages
 repomanage  - manages a directory of rpm packages, returns a list of newest or oldest packages in a directory
 repoquery  - query yum repositories and get additional information on the them
 reposync  - synchronize a remote yum repository to a local directory using yum to retrieve packages
 repotrack  - track packages and its dependencies and downloads them
 yum-builddep  - installs missing dependencies to build a specified package
 yum-complete-transaction  - finds incomplete or aborted yum transactions and attempts to complete them
 yum-installed  - print a compact package list making use of comps groups
 yumdownloader  - downloads packages from yum repositories including source RPMs
```

## Description

**yum-utils** is a collection of tools and programs for managing yum repositories, installing debug packages, source packages, extended information from repositories and administration.

## Notes

See respective tools for additional help for commands without a manual page

## See Also

**[package-cleanup](https://linux.die.net/man/1/package-cleanup)** (1), **[repo-rss](https://linux.die.net/man/1/repo-rss)** (1), **[repoquery](https://linux.die.net/man/1/repoquery)** (1), **[reposync](https://linux.die.net/man/1/reposync)** (1), **[yum-builddep](https://linux.die.net/man/1/yum-builddep)** (1), **[yum-complete-transaction](https://linux.die.net/man/8/yum-complete-transaction)** (8), **[yumdownloader](https://linux.die.net/man/1/yumdownloader)** (1)

## Author

Shawn Starr <[shawn.starr@rogers.com](mailto:shawn.starr@rogers.com)>

## Referenced By

**[yum-aliases](https://linux.die.net/man/1/yum-aliases)** (1)