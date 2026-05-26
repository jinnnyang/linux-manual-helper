---
title: make2build(1) - Linux man page
source: "https://linux.die.net/man/1/make2build"
---

# make2build(1) - Linux man page

## Name

make2build - frontend to Module::Build::Convert

## Synopsis

```
make2build         # In the root directory of an
                   # ExtUtils::MakeMaker based distribution

Usage: make2build [switches] [path-to-distribution]
  -c           process code (within the arguments list)
  -d           debug the parsing process
  -e           execute Makefile.PL
  -h           help screen
  -l length    indentation length
  -n           native ordering of build arguments
  -p           PPI parse mode
  -rc          create RC-file in homedir
  - v (v)        verbosity level
  -V           version
```

## Author

Steven Schubiger <[schubiger@cpan.org](mailto:schubiger@cpan.org)>

## License

This program is free software; you may redistribute it and/or modify it under the same terms as Perl itself.

See <[http://www.perl.com/perl/misc/Artistic.html](http://www.perl.com/perl/misc/Artistic.html)>