---
title: "mlmmj-unsub(1): manual page for mlmmj-unsub - Linux man page"
source: "https://linux.die.net/man/1/mlmmj-unsub"
---

# mlmmj-unsub(1) - Linux man page

## Name

mlmmj-unsub - manual page for mlmmj-unsub

## Synopsis

**mlmmj-sub** *-L /path/to/list -a [john@doe.org](mailto:john@doe.org)* [ *-c* | *-C* ] [ *-h* ] [ *-d* | *-n* ] [ *-V* ]

**-a** : Email address to unsubscribe
**-c** : Send goodbye mail
**-C** : Request mail confirmation
**-d** : Unsubscribe from the digest version of the list
**-h** : This help
**-L** : Full path to list directory
**-n** : Unsubscribe from the nomail version of the list
**-s** : Don't send a mail to the address if not subscribed
**-U** : Don't switch to the user id of the listdir owner
**-V** : Print version

## Description

This utility is used to unsubscribe people from the specified mailinglist. It will remove the specified email address from every file in the <listdir>/subscribers.d/ directory.

Unless the **-U** switch is used it will switch its user id to the user id owning the list directory. This is done to make sure that new files created are having correct permissions.

Normally a mail is sent to the person being unsubscribed if the address is not subscribed to the list. If the **-s** switch is used such a mail will not be sent.

When neither **-c** nor **-C** are specified, unsubscription silently happens.

## See Also

***[mlmmj-sub](https://linux.die.net/man/1/mlmmj-sub)** (1)*

## Authors

This manual page was written by the following persons:

S�ren Boll Overgaard <[boll@debian.org](mailto:boll@debian.org)> (based on html2man output)
Mads Martin J�rgensen <[mmj@mmj.dk](mailto:mmj@mmj.dk)>