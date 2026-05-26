---
title: tpmtoken_objects(1) - Linux man page
source: "https://linux.die.net/man/1/tpmtoken_objects"
---

# tpmtoken_objects(1) - Linux man page

TPM Management - tpmtoken_objects

## Name

tpmtoken_objects - display the objects in the user's TPM PKCS#11 data store

## Synopsis

**tpmtoken_objects** [ OPTION ]

## Description

**tpmtoken_objects** displays information about the PKCS#11 objects that are in the user's data store.

**-h** , **--help**
: Display command usage info.

**-v** , **--version**
: Display command version info.

**-l** , **--log** [none|error|info|debug]
: Set logging level.

**-k** , **--token** STRING
: Use STRING to identify the label of the PKCS#11 token to be used

**-p** , **--public**
: Display only public objects

**-x** , **--extended**
: Display additional information about an object not displayed by default

## See Also

**[tpmtoken_init](https://linux.die.net/man/1/tpmtoken_init)** (1), **[tpmtoken_setpasswd](https://linux.die.net/man/1/tpmtoken_setpasswd)** (1), **[tpmtoken_import](https://linux.die.net/man/1/tpmtoken_import)** (1), **[tpmtoken_protect](https://linux.die.net/man/1/tpmtoken_protect)** (1)

## Reporting Bugs

Report bugs to <[trousers-users@lists.sourceforge.net](mailto:trousers-users@lists.sourceforge.net)>