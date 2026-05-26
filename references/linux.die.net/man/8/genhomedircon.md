---
title: genhomedircon(8) - Linux man page
source: "https://linux.die.net/man/8/genhomedircon"
---

# genhomedircon(8) - Linux man page

## Name

genhomedircon - generate SELinux file context configuration entries for user home directories

## Synopsis

**genhomedircon** is a script that executes semodule to rebuild policy and create the labels for HOMEDIRS based on home directories returned by the getpw calls.

This functionality is enabled via the usepasswd flag in /etc/selinux/semanage.conf.

## Author

This manual page was written by *Dan* Walsh <[dwalsh@redhat.com](mailto:dwalsh@redhat.com)>