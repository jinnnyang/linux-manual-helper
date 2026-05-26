---
title: "cpdic(1): User Dictionary Copy Tool - Linux man page"
source: "https://linux.die.net/man/1/cpdic"
---

# cpdic(1) - Linux man page

## Name

cpdic - User Dictionary Copy Tool

## Synopsis

**cpdic [{-cs|-cannaserver} *canna-server* ] [-i|-u *user-name* ] *from-dic to-dic***

## Description

cpdic copies user dictionary *from-dic* to *to-dic* to rewrite dictionary directory file -- dics.dir -- .

If the user dictionary directory does not exist, cpdic creates it and creates dics.dir under it.

If the -i option is specified, the system dictionary will be copied. If the -u option is specified, another user dictionary will be copied.

## Options

-cs *canna-server* (or -cannaserver *canna-server* )

Specifies the name of the server machine that contains a dictionary to be copied.

-i
: Copies the system dictionary.

-u *user-name*
: Copies the dictionary of the specified user.

## See Also

***[lsdic](https://linux.die.net/man/1/lsdic)** (1)* , ***[mkdic](https://linux.die.net/man/1/mkdic)** (1)* , ***[mvdic](https://linux.die.net/man/1/mvdic)** (1)* , ***[rmdic](https://linux.die.net/man/1/rmdic)** (1)*