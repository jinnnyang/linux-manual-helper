---
title: mdconvert(1) - Linux man page
source: "https://linux.die.net/man/1/mdconvert"
---

# mdconvert(1) - Linux man page

## Name

mdconvert - Maildir mailbox UID storage scheme converter

## Synopsis

**mdconvert** [ *options* ...] *mailbox* ...

## Description

**mdconvert** converts Maildir mailboxes between the two UID storage schemes supported by **mbsync** . See **mbsync** 's manual page for details on these schemes.

## Options

**-a** , **--alt**
: Convert to the **alternative** (Berkeley DB based) UID storage scheme.

**-n** , **--native**
: Convert to the **native** (file name based) UID storage scheme. This is the default.

**-h** , **--help**
: Displays a summary of command line options.

**-v** , **--version**
: Displays version information.

## See Also

***[mbsync](https://linux.die.net/man/1/mbsync)** (1)*

## Author

Written and maintained by Oswald Buddenhagen <[ossi@users.sf.net](mailto:ossi@users.sf.net)>.

## Referenced By

**[isync](https://linux.die.net/man/1/isync)** (1)