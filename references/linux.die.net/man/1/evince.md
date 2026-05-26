---
title: "evince(1): GNOME document viewer - Linux man page"
source: "https://linux.die.net/man/1/evince"
---

# evince(1) - Linux man page

## Name

**evince** - GNOME document viewer

The Evince Document Viewer application

for GNOME desktop environment

## Syntax

**evince** [--help] [--usage] [--page-label=<label>] [--quit] [ **filename** (s)...]

## Description

**evince**

Evince is a document viewer capable of displaying multiple and single page document formats like PDF and Postscript. For more general information about Evince please visit our website at [http://www.gnome.org/projects/evince/](http://www.gnome.org/projects/evince/)

## Options

**--help**
: Prints the command line options.

**--page-label=label**
: You can pass a page label or page number here, this page will be selected in the document if it exists.

****filename** (s)...**
: Specifies the file to open when Evince starts. If this is not specified, Evince will open a blank window. Multiple files can be loaded if they are separated by spaces. Evince also supports handling of remote files. For example, you can pass the location on the web or load a file from a FTP server, like "[ftp://adobe.com/sample.pdf](ftp://adobe.com/sample.pdf)".

## Bugs

If you find a bug, please report it at [http://bugzilla.gnome.org/enter_bug.cgi?product=evince](http://bugzilla.gnome.org/enter_bug.cgi?product=evince).

## Referenced By

**[groffer](https://linux.die.net/man/1/groffer)** (1)