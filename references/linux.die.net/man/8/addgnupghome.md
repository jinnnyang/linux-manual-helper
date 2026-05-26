---
title: "addgnupghome(8): Create .gnupg home directories - Linux man page"
source: "https://linux.die.net/man/8/addgnupghome"
---

# addgnupghome(8) - Linux man page

## Name

**addgnupghome** - Create .gnupg home directories

## Synopsis

**addgnupghome**

*account_1 account_2* ... *account_n*

## Description

If GnuPG is installed on a system with existing user accounts, it is sometimes required to populate the GnuPG home directory with existing files. Especially a oq *trustlist.txt* cq and a keybox with some initial certificates are often desired. This scripts help to do this by copying all files from oq */etc/skel/.gnupg* cq to the home directories of the accounts given on the command line. It takes care not to overwrite existing GnuPG home directories.

**addgnupghome** is invoked by root as:

> ```
> addgnupghome account1 account2 ... accountn
> ```