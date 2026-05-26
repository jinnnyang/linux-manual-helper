---
title: unregister-common-lisp-source(8) - Linux man page
source: "https://linux.die.net/man/8/unregister-common-lisp-source"
---

# unregister-common-lisp-source(8) - Linux man page

## Name

(un)register-common-lisp-{implementation|source) - internal clc commands

## Synopsis

**register-common-lisp-implementation** *implementation*

**unregister-common-lisp-implementation** *implementation*

**register-common-lisp-source** *source-package*

**unregister-common-lisp-source** *source-package*

**clc-update-customized-images** *source-package*

## Description

These are internal *common lisp controller* commands. Common lisp source and implementation packages use them to register themselves to the *common lisp controller* or to cause regeneration of implementation images if they were selected to be present in such.

## Bugs

Bug reports should be sent to the debian BTS, preferably with reportbug.

## See Also

The Common Lisp in Debian Manual at

: **[http://cl-debian.alioth.debian.org/clid/clid.html/](http://cl-debian.alioth.debian.org/clid/clid.html/)**

## Author

Peter Van Eynde ([pvaneynd@debian.org](mailto:pvaneynd@debian.org)), Kevin M. Rosenberg ([kmr@debian.org](mailto:kmr@debian.org)) and René van Bevern ([rvb@progn.org](mailto:rvb@progn.org)) 2001-2006

## Referenced By

**[common-lisp-controller](https://linux.die.net/man/3/common-lisp-controller)** (3)