---
title: "gconf-editor(1): editor for GConf config system - Linux man page"
source: "https://linux.die.net/man/1/gconf-editor"
---

# gconf-editor(1) - Linux man page

## Name

gconf-editor - an editor for the GConf configuration system

## Synopsis

**gconf-editor**

## Description

**GConf-Editor** is a tool used for editing the GConf configuration database. It might be useful when the proper configuration utility for some software provides no way of changing some option.

## Usage

The main window consists of a tree showing the GConf configuration database hierarchy, a list of the keys available, and documentation for the selected key.

Key values can be changed by either changing them directly in the list, or right clicking on them and selecting *Edit key* . Changes take immediate effect in running programs. New keys can be added by right clicking in the list and selecting *New key* .

Bookmarks may be set for quick lookup of a key later.

## Notes

This tool allows you to directly edit your configuration database. This is not the recommended way of setting desktop preferences. Use this tool at your own risk.

## Author

Anders Carlsson <[andersca@gnu.org](mailto:andersca@gnu.org)>.  
This manual page was written by G[:o]ran Weinholt for the Debian project, but may be used by others.

## Reporting Bugs

Please report bugs at [http://bugzilla.gnome.org/](http://bugzilla.gnome.org/).

## See Also

***gconfd-2** (1)* , ***[gconftool-2](https://linux.die.net/man/1/gconftool-2)** (1)* .

[http://www.gnome.org/projects/gconf/](http://www.gnome.org/projects/gconf/)

## Referenced By

**[gnome-mount](https://linux.die.net/man/1/gnome-mount)** (1)