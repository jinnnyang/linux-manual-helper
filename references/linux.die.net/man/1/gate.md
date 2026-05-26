---
title: gate(1) - Linux man page
source: "https://linux.die.net/man/1/gate"
---

# gate(1) - Linux man page

## Name

gate - generate Ada applications from a GLADE XML file

## Synopsis

**gate** *file*

## Description

*gate* is the static version of the program transforming a file produced by ***glade** (1)* , the Gtk GUI builder, into an Ada program. It will generate a set of Ada files that, when compiled, will recreate the interface you just designed in ***glade** (1)* . The most important file created by Gate is called *callback_* **<project_name>** *.adb* and contains stubs for all the callbacks you declared in Glade.

Note that you can easily go back to Glade any time, modify your interface, and have *gate* regenerate a set of files. All your modifications will be kept in the new files. For that, *gate* creates a directory **.gate** in the current directory. Please do not delete it if you want *gate* to be able to keep your changes from one version to the next. Also note that to be able to keep track of your modifications, gate relies on patch and diff being available on your system. If you don't have a working set of diff/patch, configure will simply replace them by null operations.

## See Also

***[gtkada-config](https://linux.die.net/man/1/gtkada-config)** (1)* , ***dgate** (1)* , ***glade** (1)*

## Copyright for this Man Page

This man page has been written by Samuel Tardieu for the Debian GNU/Linux distribution, from informations given by the GtkAda authors Emmanuel Briot, Joel Brobecker and Arnaud Charlet.

Permission to use, copy, modify, and distribute this documentation for any purpose and without fee is hereby granted, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation.