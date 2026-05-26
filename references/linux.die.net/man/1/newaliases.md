---
title: newaliases.ssmtp(1) - Linux man page
source: "https://linux.die.net/man/1/newaliases.ssmtp"
---

# newaliases.ssmtp(1) - Linux man page

## Name

newaliases - update /etc/aliases database

## Synopsis

**newaliases**

## Description

This is a link to the ssmtp binary. It invokes **/usr/sbin/sendmail** with the **-bi** option. It is provided for compatibility with the sendmail program.

In this case it does absolutely nothing since sSMTP does not support /etc/aliases and is just there to avoid programs returning error messages.

## Author

This manual page was written by Christoph Lameter <[clameter@debian.org](mailto:clameter@debian.org)>, for the Debian GNU/Linux system. Minor fixes by Matt Ryan <[mryan@debian.org](mailto:mryan@debian.org)>