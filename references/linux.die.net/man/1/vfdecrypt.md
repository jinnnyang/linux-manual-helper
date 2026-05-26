---
title: vfdecrypt(1) - Linux man page
source: "https://linux.die.net/man/1/vfdecrypt"
---

# vfdecrypt(1) - Linux man page

## Name

vfdecrypt - decrypt encrypted filevault disk images

## Synopsis

**vfdecrypt** -i in-file -p password -o out-file

## Description

vile fault decrypts encrypted Mac OS X disk image files. It supports both version 1 and 2 of the non-documented proprietary format.

## Options

**-i**
: Path to the input file. Usually an encrypted disk image. It's also kosher to redirect from STDIN.

**-e**
: Try to extract key from input file.

**-k**
: The alphanumeric key you wish to use to decrypt the disk file.

**-p**
: The password you wish to use to decrypt the disk file.

**-o**
: The output file. It's also kosher to redirect to STDOUT.

## See Also

***vfcrack** (1)*

## Bugs

Feel free to report them or to submit patches.

## Authors

Ralf-Philipp Weinmann <[ralf@coderpunks.org](mailto:ralf@coderpunks.org)>

David Hulton <[dhulton@openciphers.org](mailto:dhulton@openciphers.org)>
Jacob Appelbaum <[jacob@appelbaum.net](mailto:jacob@appelbaum.net)>