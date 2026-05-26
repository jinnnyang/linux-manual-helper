---
title: sge_sgepasswd(5) - Linux man page
source: "https://linux.die.net/man/5/sge_sgepasswd"
---

# sge_sgepasswd(5) - Linux man page

## Name

sgepasswd - Sun Grid Engine password file format

## Description

*sgepasswd* contains a list of user names and their corresponding encrypted windows passwords. If available, the password file will be used by **[sge_shepherd](https://linux.die.net/man/8/sge_shepherd)** (8) and **[sge_execd](https://linux.die.net/man/8/sge_execd)** (8). To change the contend of this file please use the **[sgepasswd](https://linux.die.net/man/1/sgepasswd)** (1) command. It is not advised to change that file manually.

## See Also

**[sge_intro](https://linux.die.net/man/1/sge_intro)** (1), **[sgepasswd](https://linux.die.net/man/1/sgepasswd)** (1), *Sun Grid Engine Installation and Administration Guide*

## Copyright

See **[sge_intro](https://linux.die.net/man/1/sge_intro)** (1) for a full statement of rights and permissions.