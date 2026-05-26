---
title: mlmmj-sub(1) - Linux man page
source: "https://linux.die.net/man/1/mlmmj-sub"
---

# mlmmj-sub(1) - Linux man page

## Name

mlmmj-sub - subscribe address to a mailinglist run by mlmmj

## Synopsis

**mlmmj-sub** *-L /path/to/list -a [john@doe.org](mailto:john@doe.org)* [ *-c* | *-C* ] [ *-d* | *-n* ] [ *-h* ] [ *-U* ] [ *-V* ]

**-a** : Email address to subscribe
**-c** : Send welcome mail
**-d** : Subscribe to digest version of the list
**-C** : Request mail confirmation
**-h** : This help
**-L** : Full path to list directory
**-m** : Subscriber moderation string
**-n** : Subscribe to nomail version of the list
**-s** : Don't send a mail to the subscriber if already subscribed
**-U** : Don't switch to the user id of the listdir owner
**-V** : Print version

## Description

This utility is used to subscribe people to the specified mailinglist. It will write the email address in a file with the name of the beginning letter of the email address getting subscribed in the <listdir>/subscribers.d/ directory.

Unless the **-U** switch is used it will switch its user id to the user id owning the list directory. This is done to make sure that new files created are having correct permissions.

The nomail version of the list is a list version where people are subscribed like usual, but they won't recieve any postings to the list. This is useful for people who read the mailinglist through a news gateway, but want to be able to post to the list.

Normally a mail is sent to the subscriber if the address is already subscribed to the list. If the **-s** switch is used such a mail will not be sent.

When neither **-c** nor **-C** are specified, subscription silently happens.

## See Also

***[mlmmj-unsub](https://linux.die.net/man/1/mlmmj-unsub)** (1)* , ***[setuid](https://linux.die.net/man/2/setuid)** (2)*

## Authors

This manual page was written by the following persons:

S�ren Boll Overgaard <[boll@debian.org](mailto:boll@debian.org)> (based on html2man output)
Mads Martin J�rgensen <[mmj@mmj.dk](mailto:mmj@mmj.dk)>