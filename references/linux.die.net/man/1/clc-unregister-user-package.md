---
title: clc-unregister-user-package(1) - Linux man page
source: "https://linux.die.net/man/1/clc-unregister-user-package"
---

# clc-unregister-user-package(1) - Linux man page

## Name

clc-(un)register-user-package - registers a user asdf system

## Synopsis

**clc-register-user-package** *package-file*

**clc-unregister-user-package** *package-file*

## Description

Registers a user defined system into the *common lisp controller* system. This means that any Common Lisp implementation will know how to find the system.

The system file itself will be symlinked from the *~/.clc/systems* directory and the system will be recorded in the *~/.clc/user-packages.db* file.

No removal of old fasl files during upgrades of Common Lisp Implementations will be done, nor will the fasls of different implementations will be separated by *clc* , it is expected that the users who require this will create a full Debian package or create a symlink in */usr/share/common-lisp/systems/* to the system file.

## Bugs

Bug reports should be sent to the Debian BTS, preferably with reportbug.

## Author

Peter Van Eynde ([pvaneynd@debian.org](mailto:pvaneynd@debian.org)) and Kevin M. Rosenberg ([kmr@debian.org](mailto:kmr@debian.org)) 2001-2008.

## Referenced By

**[common-lisp-controller](https://linux.die.net/man/3/common-lisp-controller)** (3)