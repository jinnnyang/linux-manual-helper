---
title: "vapigen-0.10(1): make Vala API - Linux man page"
source: "https://linux.die.net/man/1/vapigen-0.10"
---

# vapigen-0.10(1) - Linux man page

## Name

vapigen - generate a Vala API

## Synopsis

**vapigen** *SOURCE PKGBASE* [ *OPTION* ]... [ *FILE* ]...

## Description

**vapigen** is a utility which generates Vala API (VAPI) files from GI files, which may be generated using the **[vala-gen-introspect](https://linux.die.net/man/1/vala-gen-introspect)** (1) utility.

## Examples

After compilation, the following command generates a GI for pango:

: **vala-gen-introspect pango packages/pango**

This can then be converted to a Vala API as follows:
: **vapigen --pkg cairo --vapidir . --library pango packages/pango/pango.gi**

## Options

**-?, --help**

: Show help option

**--vapidir=** *DIRECTORY*
: Look for package bindings in *DIRECTORY* .

**--pkg=** *PACKAGE*
: Include binding for *PACKAGE*

**--library=** *NAME*
: Specify library name as *NAME*

**-d, --directory=** *DIRECTORY*
: Specify output directory as *DIRECTORY*

**--version**
: Display version number and exit.

**-q, --quiet**
: Do not print messages to the console

## See Also

**[vala-gen-introspect](https://linux.die.net/man/1/vala-gen-introspect)** (1)

## Homepage And Bug Report

[http://www.vala-project.org/](http://www.vala-project.org/)

## Author

vapigen for Vala was written by Jürg Billeter <[j@bitron.ch](mailto:j@bitron.ch)> and Raffaele Sandrini <[rasa@gmx.ch](mailto:rasa@gmx.ch)>.

This manual page was written by Kumar Appaiah <[akumar@ee.iitm.ac.in](mailto:akumar@ee.iitm.ac.in)>, for the Debian project (but may be used by others).