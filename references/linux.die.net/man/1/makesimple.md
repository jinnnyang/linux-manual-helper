---
title: makesimple(1) - Linux man page
source: "https://linux.die.net/man/1/makesimple"
---

# makesimple(1) - Linux man page

## Name

makesimple - De-sugar GNU makefiles to its simplest form using the GmakeDB parser

## Synopsis

```
$ makesimple -f myGNUmakefile.mk > simplest.mk
```

## Description

The makesimple script is a makefile simplifier. It converts a full-fledged GNU makefile to a highly de-sugared basic makefile which is almost a call-path tree dump.

## Svn Repository

For the very latest version of this script, check out the source from

<[http://svn.openfoundry.org/makefileparser/branches/gmake-db/script](http://svn.openfoundry.org/makefileparser/branches/gmake-db/script)>.

There is anonymous access to all.

## Author

Agent Zhang, "<[agentzh@yahoo.cn](mailto:agentzh@yahoo.cn)>"

## Copyright And License

Copyright © 2005-2008 by Agent Zhang (agentzh).

This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.

## See Also

Makefile::Parser::GmakeDB, Makefile::AST, Makefile::AST::Evaluator.