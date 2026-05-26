---
title: "if(3): use Perl module if condition holds - Linux man page"
source: "https://linux.die.net/man/3/if"
---

# if(3) - Linux man page

## Name

if - "use" a Perl module if a condition holds

## Synopsis

```
use if CONDITION, MODULE => ARGUMENTS;
```

## Description

The construct

```
use if CONDITION, MODULE => ARGUMENTS;
```

has no effect unless "CONDITION" is true. In this case the effect is the same as of

```
use MODULE ARGUMENTS;
```

Above "=>" provides necessary quoting of "MODULE". If not used (e.g., no ARGUMENTS to give), you'd better quote "MODULE" yourselves.

## Bugs

The current implementation does not allow specification of the required version of the module.

## Author

Ilya Zakharevich <[mailto:perl-module-if@ilyaz.org](mailto:perl-module-if@ilyaz.org)>.