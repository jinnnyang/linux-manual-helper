---
title: use-devel-checklib(1) - Linux man page
source: "https://linux.die.net/man/1/use-devel-checklib"
---

# use-devel-checklib(1) - Linux man page

## Name

use-devel-checklib - a script to package Devel::CheckLib with your code.

## Description

This script, when run in the directory in which your shiny new module lives, will bundle Devel::CheckLib in the "inc" directory, and update your Makefile.PL (or Build.PL) appropriately. If neither exists, it will create a Makefile.PL.

## Synopsis

```
use-devel-checklib list of libraries
```

## WARNINGS, BUGS and FEEDBACK

This script has not been thoroughly tested. You should check by hand that it has done what you expected after running it.

If you use Module::Build::Compat to write a Makefile.PL, then you will need to re-run this script whenever you have generated a new Makefile.PL.

I welcome feedback about my code, including constructive criticism. Bug reports should be made using <[http://rt.cpan.org/](http://rt.cpan.org/)> or by email.

## See Also

Devel::CheckLib

## Author

David Cantrell < *[david@cantrell.org.uk](mailto:david@cantrell.org.uk)* >

## COPYRIGHT and LICENCE

Copyright 2007 David Cantrell

This software is free-as-in-speech software, and may be used, distributed, and modified under the same conditions as perl itself.

## Conspiracy

This module is also free-as-in-mason software.