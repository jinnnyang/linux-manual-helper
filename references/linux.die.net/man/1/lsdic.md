---
title: "lsdic(1): user dictionary list - Linux man page"
source: "https://linux.die.net/man/1/lsdic"
---

# lsdic(1) - Linux man page

## Name

lsdic - Display the user dictionary list

## Synopsis

**lsdic [{-cs|-cannaserver} *canna-server* ] [-i|-u *user-name* ]**

## Description

lsdic displays the list of the user's dictionaries.

To display the list of another user, specify the user name by -u option. To display the system dictionary list, specify the -i option.

## Options

-cs *canna-server* (or -cannaserver *canna-server* )
: Specifies the name of the server machine that contains the dictionaries to be listed.

-i
: Displays the list of system dictionaries.

-u *user-name*
: Displays the dictionary list of the specified user.

## See Also

***[cpdic](https://linux.die.net/man/1/cpdic)** (1)* , ***[mkdic](https://linux.die.net/man/1/mkdic)** (1)* , ***[mvdic](https://linux.die.net/man/1/mvdic)** (1)* , ***[rmdic](https://linux.die.net/man/1/rmdic)** (1)* ,

## Referenced By

**[catdic](https://linux.die.net/man/1/catdic)** (1)