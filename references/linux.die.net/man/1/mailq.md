---
title: "mailq.ssmtp(1): contents of mail queue - Linux man page"
source: "https://linux.die.net/man/1/mailq.ssmtp"
---

# mailq.ssmtp(1) - Linux man page

## Name

mailq - show contents of the mail queue

## Synopsis

**mailq**

## Description

This is a link to the ssmtp binary. It invokes **/usr/sbin/sendmail** with the **-q** option. It is provided for compatibility with the sendmail program.

In this case it does absolutely nothing since sSMTP does not support mail queues and is just there to avoid programs returning error messages.

## Author

This manual page was written by Matt Ryan <[mryan@debian.org](mailto:mryan@debian.org)> for the Debian GNU/Linux system.