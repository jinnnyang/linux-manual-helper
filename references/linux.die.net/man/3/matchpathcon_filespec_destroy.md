---
title: matchpathcon_filespec_destroy(3) - Linux man page
source: "https://linux.die.net/man/3/matchpathcon_filespec_destroy"
---

# matchpathcon_filespec_destroy(3) - Linux man page

## Name

matchpathcon_checkmatches, matchpathcon_filespec_add, matchpathcon_filespec_destroy, matchpathcon_filespec_eval - check and report whether any specification index has no matches with any inode. Maintenance and statistics on inode associations.

## Synopsis

**#include <selinux/selinux.h>**

**void matchpathcon_checkmatches(char *** *str* **);**

**int matchpathcon_filespec_add(ino_t** *ino* **, int** *specind* **, const char *** *file* **);**

**void matchpathcon_filespec_destroy(void);**

**void matchpathcon_filespec_eval(void);**

## Description

**matchpathcon_checkmatches** checks whether any specification has no matches and reports them. The *str* argument is used as a prefix for any warning messages.

**matchpathcon_filespec_add** maintains an association between an inode *ino* and a specification index *specind,* and checks whether a conflicting specification is already associated with the same inode (e.g. due to multiple hard links). If so, then it uses the latter of the two specifications based on their order in the *file* context configuration. Returns the specification index used or -1 on error.

**matchpathcon_filespec_destroy** destroys any inode associations that have been added, e.g. to restart for a new filesystem.

**matchpathcon_filespec_eval** displays statistics on the hash table usage for the inode associations.

## Return Value

Returns zero on success or -1 otherwise.

## See Also

***[selinux](https://linux.die.net/man/8/selinux)** (8)* , ***[matchpathcon](https://linux.die.net/man/3/matchpathcon)** (3)* , ***[matchpathcon_index](https://linux.die.net/man/3/matchpathcon_index)** (3)* , ***[freecon](https://linux.die.net/man/3/freecon)** (3)* , ***[setfilecon](https://linux.die.net/man/3/setfilecon)** (3)* , ***[setfscreatecon](https://linux.die.net/man/3/setfscreatecon)** (3)*