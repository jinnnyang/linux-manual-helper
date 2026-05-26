---
title: rebuild-jar-repository(1) - Linux man page
source: "https://linux.die.net/man/1/rebuild-jar-repository"
---

# rebuild-jar-repository(1) - Linux man page

## Name

rebuild-jar-repository - rebuild a JAR repository based on the current JVM

## Synopsis

**rebuild-jar-repository** [ *OPTION* ]... *DIRECTORY*

## Description

Rebuild a jar repository (built by **build-jar-repository** ) based on the current JVM settings

## Options

If no option is specified the default action will be to rebuild with symbolic links

**-c** , **--copy**
: copy files

**-h** , **--hard**
: create hard links

**-s** , **--soft** , **--symbolic**
: create symbolic links (default)

## Examples

rebuild-jar-repository .
: Will update all links created by **build-jar-repository** in the current working directory. Updated links will be symbolic links.

rebuild-jar-repository -h /tmp
: Will update all links created by **build-jar-repository** in the /tmp. Updated links will be hard links.

## Author

Written by the JPackage Project

## Reporting Bugs

Report bugs using JPackage Bugzilla ([http://www.jpackage.org/bugzilla/](http://www.jpackage.org/bugzilla/))