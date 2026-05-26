---
title: frysk-gtk-query-immodules-2.0(1) - Linux man page
source: "https://linux.die.net/man/1/frysk-gtk-query-immodules-2.0"
---

# frysk-gtk-query-immodules-2.0(1) - Linux man page

## Name

gtk-query-immodules-2.0 - Input method module registration utility

## Synopsis

```
gtk-query-immodules-2.0  [module...]
```

## Description

**gtk-query-immodules-2.0** collects information about loadable input method modules for GTK+ and writes it to *stdout* .

If called without arguments, it looks for modules in the GTK+ input method module path.

If called with arguments, it looks for the specified modules. The arguments may be absolute or relative paths.

## Environment

The environment variable **GTK_PATH** can be used to prepend directories to the input method module path.

## Bugs

None known yet.