---
title: supybot-plugin-doc(1) - Linux man page
source: "https://linux.die.net/man/1/supybot-plugin-doc"
---

# supybot-plugin-doc(1) - Linux man page

## Name

supybot-plugin-doc - Generates the documentation for a Supybot plugin

## Synopsis

**supybot-plugin-doc** [ *options* ]

## Description

**supybot-plugin-doc** is used to generate documentation (StructuredText or reStructuredText format) for a ***[supybot](https://linux.die.net/man/1/supybot)** (1)* plugin.

## Options

**--version**
: Show version of program.

**-h** , **--help**
: Show summary of options.

**-c** , **--clean**
: Clean the various data/conf/log directories after generating the docs.

**-o** , **--output-dir=** *OUTPUTDIR*
: Specifies the directory in which to write the documentation for the plugin.

**-f** , **--format=** *FORMAT*
: Specifies which output format to use. Choices are 'rst' or 'stx'.

**--plugins-dir=** *PLUGINSDIRS*
: Looks in the given directory for plugins and generates documentation for all of them.

## See Also

***[python](https://linux.die.net/man/1/python)** (1)* , ***[supybot](https://linux.die.net/man/1/supybot)** (1)* , ***[supybot-test](https://linux.die.net/man/1/supybot-test)** (1)* , ***[supybot-botchk](https://linux.die.net/man/1/supybot-botchk)** (1)* , ***[supybot-wizard](https://linux.die.net/man/1/supybot-wizard)** (1)* , ***[supybot-adduser](https://linux.die.net/man/1/supybot-adduser)** (1)* , ***[supybot-plugin-create](https://linux.die.net/man/1/supybot-plugin-create)** (1)*

## Author

This manual page was originally written by James Vega <jamessan at supybot dot com>. Permission is granted to copy, distribute and/or modify this document under the terms of the Supybot license, a BSD-style license.