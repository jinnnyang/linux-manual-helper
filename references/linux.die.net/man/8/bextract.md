---
title: "bextract(8): Bacula's 'Extract from tape' - Linux man page"
source: "https://linux.die.net/man/8/bextract"
---

# bextract(8) - Linux man page

## Name

bextract - Bacula's 'Extract from tape'

## Synopsis

**bextract** [ *options* ] *bacula-archive-device-name output-directory*

## Description

This manual page documents briefly the **bextract** command.

## Options

A summary of options is included below.

**-?**

Show version and usage of program.
**-b** *bootstrap*
: Specify a bootstrap file.

**-c** *config*
: Specify configuration file.

**-d** *nn*

Set debug level to *nn* .

**-dt**

Print timestamp in debug output.
**-e** *file*
: Specify exclude list.

**-i** *file*
: Specify include list.

**-p**

Proceed inspite of I/O errors.

**-v**

Set verbose mode.
**-V** *volume-name*
: Specify volume names.

## See Also

**bls** (1), **bextract** (1).

## Author

This manual page was written by Jose Luis Tallon <[jltallon@adv-solutions.net](mailto:jltallon@adv-solutions.net)>.

## Referenced By

**[bls](https://linux.die.net/man/8/bls)** (8), **[bscan](https://linux.die.net/man/8/bscan)** (8)