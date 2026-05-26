---
title: gnunet-download-manager(1) - Linux man page
source: "https://linux.die.net/man/1/gnunet-download-manager"
---

# gnunet-download-manager(1) - Linux man page

## Name

gnunet-download-manager - manage downloads across sessions

## Synopsis

**gnunet-download-manager** [ *options* ]

## Description

**gnunet-download-manager** is a script that can be used to track download sessions. It makes the process of resuming downloads after a system reboot easier. A typical use is to define an alias (depending on your shell)

of the form

$ alias gnunet-download='gnunet-download-manager.scm download'

Other commands for the download manager include resume (resumes all downloads), status (show status of pending downloads), killall (abort all downloads), settings (for configuration) and help (print help text).

gnunet-download-manager is a scheme script and is only installed if guile was found by configure.

## Bugs

Report bugs by using mantis <[https://gnunet.org/mantis/](https://gnunet.org/mantis/)> or by sending electronic mail to <[gnunet-developers@gnu.org](mailto:gnunet-developers@gnu.org)>

## See Also

***[gnunet-download](https://linux.die.net/man/1/gnunet-download)** (1)*