---
title: build-jar-repository(1) - Linux man page
source: "https://linux.die.net/man/1/build-jar-repository"
---

# build-jar-repository(1) - Linux man page

## Name

build-jar-repository - create a symbolic link to a JAR

## Synopsis

**build-jar-repository** [ *OPTION* ]... *DIRECTORY* ... *JAR*

## Description

Build a JAR repository in the named directory by copying files or creating symbolic links

## Options

If no option is specified the default action will be to create symbolic links

**-c** , **--copy**
: copy files

**-h** , **--hard**
: create hard links

**-p** , **--preserve-naming**
: 
  try to preserve the names of the original JAR files (in case of a nested hit the slashes in the path will still be replaced by underscores)
  
  using this option makes any future automated repository rebuild impossible, and implies **-c** unless specified otherwise

**-s** , **--soft** , **--symbolic**
: create symbolic links (default)

**--help**
: display help text

## Examples

build-jar-repository . jndi
: will create a symbolic link to the JNDI JAR in the current working directory

build-jar-repository -h /tmp oro
: will create a hard link to the ORO JAR in /tmp

## Author

Written by Nicholas Mailhot and David Walluck

## Reporting Bugs

Report bugs using JPackage Bugzilla ([http://www.jpackage.org/bugzilla/](http://www.jpackage.org/bugzilla/))