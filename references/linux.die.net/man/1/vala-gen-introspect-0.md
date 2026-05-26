---
title: vala-gen-introspect-0.10(1) - Linux man page
source: "https://linux.die.net/man/1/vala-gen-introspect-0.10"
---

# vala-gen-introspect-0.10(1) - Linux man page

## Name

vala-gen-introspect - generate a GI file for GObject and glib based packages

## Synopsis

**vala-gen-introspect** *PKGNAME PKGBASE*

## Description

**vala-gen-introspect** is a utility which generates GI files from GObject and glib based packages. It can be used in combination with **[vapigen](https://linux.die.net/man/1/vapigen)** (1) to generate an API for Vala, and allow it's usage in Vala for compiling to native code. *PKGNAME* is the pkg-config name of the library and *PKGBASE* specifies the base directory for that package.

## Examples

After compilation, the following command generates a GI for pango:

: **vala-gen-introspect pango packages/pango**

## Options

This command currenly takes no command line options.

## See Also

**[vapigen](https://linux.die.net/man/1/vapigen)** (1)

## Author

vala-gen-introspect for Vala was written by Juerg Billeter <[j@bitron.ch](mailto:j@bitron.ch)> and Raffaele Sandrini <[rasa@gmx.ch](mailto:rasa@gmx.ch)>.

This manual page was written by Kumar Appaiah <[akumar@ee.iitm.ac.in](mailto:akumar@ee.iitm.ac.in)>, for the Debian project (but may be used by others).