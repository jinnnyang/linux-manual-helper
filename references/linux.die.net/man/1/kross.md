---
title: "kross(1): KDE application to run kross scripts - Linux man page"
source: "https://linux.die.net/man/1/kross"
---

# kross(1) - Linux man page

## Name

kross - KDE application to run kross scripts.

## Synopsis

**kross** [--help] [Generic-options] [Qt-options] [KDE-options] [file ...]

## Description

**kross** executes kross scripts written in KDE Javascript, Python, Ruby, Java and Falcon.

## Generic Options

**--author**

: Show author information.

**--help**

Show help about options.
**--help-all**
: Show all options.

**--help-kde**
: Show KDE specific options.

**--help-qt**
: Show Qt specific options.

**--license**
: Show license information.

**-v--version**
: Show version information

## Application Options

**file** ...

: The files with the scripts to run.

## Usage

**kross** *file* runs the script in *file* after loading the interpreter plugin for the script language (detected by filename suffix).

To interpret other languages than KDE Javascript, *kdebindings* must be installed.

## See Also

**[kdeoptions](https://linux.die.net/man/7/kdeoptions)** (7), **[qtoptions](https://linux.die.net/man/7/qtoptions)** (7), **[python](https://linux.die.net/man/1/python)** (1), **[ruby](https://linux.die.net/man/1/ruby)** (1), **[kjs](https://linux.die.net/man/1/kjs)** (1), **java** (1), **falcon** (1)

Look at [http://kross.dipe.org/solution.html](http://kross.dipe.org/solution.html) for more information and tutorials.

## Bugs

There are probably tons of bugs. Use bugs.kde.org: [http://bugs.kde.org](http://bugs.kde.org/) to report them.

## Author

Sebastian Sauer <[mail@dipe.org](mailto:mail@dipe.org)>.