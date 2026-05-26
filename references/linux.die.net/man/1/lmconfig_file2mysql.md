---
title: lmconfig_file2mysql(1) - Linux man page
source: "https://linux.die.net/man/1/lmconfig_file2mysql"
---

# lmconfig_file2mysql(1) - Linux man page

## Name

lmConfig_File2MySQL - Perl utility to convert Lemonldap::NG configuration file into MySQL SQL file.

## Synopsis

```
lmConf_File2MySQL <options> /path/to/lmConf-1
```

## Description

Use this software to convert Lemonldap::NG configuration file into SQL instructions.

**Options**

* -c : add "create table" instruction
* -t : name of the table (lmConfig by default)

## See Also

Lemonldap::NG::Manager

## Author

Xavier Guimard, <[x.guimard@free.fr](mailto:x.guimard@free.fr)>

## Copyright And License

Copyright © 2007 by Xavier Guimard

This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.