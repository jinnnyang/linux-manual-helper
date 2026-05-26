---
title: plmake(1) - Linux man page
source: "https://linux.die.net/man/1/plmake"
---

# plmake(1) - Linux man page

## Name

plmake - Experimental "make" utility based on Makefile::Parser

## Version

This document describes plmake 0.14 released on March 10, 2007.

## Synopsis

```
$ plmake
$ plmake test
$ plmake -f Makefile all
```

## Description

This utility mainly serves as a quick check for what does and what does not work in Makefile::Parser. Please don't use it in production.

## Limitations

There are quite a lot of limitations in the underlying Makefile::Parser:

• Directives are not supported.

• Double colon rules don't work

• Multi-target rules are not supported.

• .PHONY is not supported.

## Author

Agent Zhang <[agentzh@gmail.com](mailto:agentzh@gmail.com)>

## Copyright

Copyright © 2007 by Agent Zhang. All rights reserved.

This program is free-software; you can redistribute it and/or modify it under the same terms as Perl itself.

## See Also

Makefile::Parser, gvmake, pmake.