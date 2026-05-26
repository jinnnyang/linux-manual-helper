---
title: frysk-glib-gettextize(1) - Linux man page
source: "https://linux.die.net/man/1/frysk-glib-gettextize"
---

# frysk-glib-gettextize(1) - Linux man page

## Name

glib-gettextize - gettext internationalization utility

## Synopsis

**glib-gettextize** [option...] [directory]

## Description

**glib-gettextize** helps to prepare a source package for being internationalized through gettext. It is a variant of the **gettextize** that ships with gettext.

**glib-gettextize** differs from **gettextize** in that it doesn't create an *intl/* subdirectory and doesn't modify *po/ChangeLog* (note that newer versions of **gettextize** behave like this when called with the **--no-changelog** option).

**Options**

**--help**

print help and exit
**--version**
: print version information and exit

**-c** , **--copy**
: copy files instead of making symlinks

**-f** , **--force**
: force writing of new files even if old ones exist

## See Also

**[gettextize](https://linux.die.net/man/1/gettextize)** (1)