---
title: "rmdic(1): Tool for deleting user dictionary - Linux man page"
source: "https://linux.die.net/man/1/rmdic"
---

# rmdic(1) - Linux man page

## Name

rmdic - Tool for deleting a user dictionary

## Synopsis

**rmdic [{-cs|-cannaserver} *canna-server* ] *dicname1* [ *dicname2* ...]**

## Description

rmdic deletes the specified user dictionary (or dictionaries). Dictionary directory file -- dics.dir -- is rewritten correspondingly to this.

More than one user dictionary may be specified.

The dictionary in use (i.e., the currently mounted dictionary) cannot be deleted.

## Option

-cs *canna-server* (or -cannaserver *canna-server* )
: Specifies the name of the server machine that contains the dictionary to be renamed.

## See Also

***[cpdic](https://linux.die.net/man/1/cpdic)** (1)* , ***[lsdic](https://linux.die.net/man/1/lsdic)** (1)* , ***[mkdic](https://linux.die.net/man/1/mkdic)** (1)* , ***[mvdic](https://linux.die.net/man/1/mvdic)** (1)*