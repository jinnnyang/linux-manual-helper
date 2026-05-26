---
title: getmail_maildir(1) - Linux man page
source: "https://linux.die.net/man/1/getmail_maildir"
---

# getmail_maildir(1) - Linux man page

## Name

getmail_maildir - read a message from stdin and deliver to a named maildir

## Synopsis

**getmail_maildir** [ *OPTION* ] *PATH*

## Description

Deliver a mail message from standard input, to the maildir named PATH. PATH must start with a dot or a slash and end with a slash.

**getmail_maildir** uses the SENDER environment variable to construct a **Return-Path:** header field and the contents of the RECIPIENT environment variable to construct a **Delivered-To:** header field at the top of the message.

**--verbose, -v**
: print a status message on success

## Author

Written by Charles Cazabon.

## Reporting Bugs

Report bugs to <[charlesc-getmail-bugs@pyropus.ca](mailto:charlesc-getmail-bugs@pyropus.ca)>.

## Copyright

Copyright © 1998-2009 Charles Cazabon  
This is free software; see the file COPYING for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.

## See Also

The full documentation for **getmail_maildir** is maintained in HTML and plaintext formats. See the included files for details.