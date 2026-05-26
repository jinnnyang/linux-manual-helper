---
title: sedispatch(8) - Linux man page
source: "https://linux.die.net/man/8/sedispatch"
---

# sedispatch(8) - Linux man page

## Name

sedispatch - setroubleshoot audit dispatcher for SELinux Messages

## Synopsis

**sedispatch**

## Description

This manual page describes the **sedispatch** program.

sedispatch is audit dispatcher. It scans audit messages for SELinux AVC messages, formats them into a dbus message and sends it to setroubleshootd

## Author

This man page was written by Dan Walsh <[dwalsh@redhat.com](mailto:dwalsh@redhat.com)>.

## See Also

***[audispd](https://linux.die.net/man/8/audispd)** (8)* , ***[auditd](https://linux.die.net/man/8/auditd)** (8)* ,