---
title: "module_info(1): find informations about modules - Linux man page"
source: "https://linux.die.net/man/1/module_info"
---

# module_info(1) - Linux man page

## Name

module_info - find informations about modules

## Synopsis

```
module_info [B<-a>] [B<-s>] [B<-p>] [B<-m>] MODULE|FILE...
```

## Description

List information about the arguments (either module names in the form "Module::Name" or paths in the form "Foo/Bar.pm" or "foo/bar.pl").

By default only shows module name, version, directory, absolute path and a flag indicating if it is a core module. Additional informations can be requested through command line switches.

**-s**

Show subroutines created by the module.

**-p**

Show packages created by the module.

**-m**

Show modules "use()"d by the module.

**-a**

Equivalent to "-s -p -m".

## Author

Mattia Barbon <[mbarbon@cpan.org](mailto:mbarbon@cpan.org)>

## See Also

Module::Info