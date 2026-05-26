---
title: cacertdir_rehash(8) - Linux man page
source: "https://linux.die.net/man/8/cacertdir_rehash"
---

# cacertdir_rehash(8) - Linux man page

## Name

cacertdir_rehash - simple script to create or update hash links to certificate files in a directory

## Synopsis

**cacertdir_rehash** <directory>

## Description

**cacertdir_rehash** is a simple shell script that is called by **authconfig** and **authconfig-gtk** . It uses **openssl** command line utility to create hash symbolic links of certificate files in the specified directory.

## Notes

The script is internal to **authconfig** and its functionality and command line options might be changed in future.

## Return Codes

**cacertdir_rehash** returns 0 on success, non-zero on error.

## See Also

**[authconfig](https://linux.die.net/man/8/authconfig)** (8), **[authconfig-gtk](https://linux.die.net/man/8/authconfig-gtk)** (8), **[openssl](https://linux.die.net/man/1/openssl)** (1)

## Authors

```
Tomas Mraz <tmraz@redhat.com>
```