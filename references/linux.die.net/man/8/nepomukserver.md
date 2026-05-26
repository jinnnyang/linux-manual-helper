---
title: nepomukserver(8) - Linux man page
source: "https://linux.die.net/man/8/nepomukserver"
---

# nepomukserver(8) - Linux man page

## Name

nepomukserver - KDE daemon - The Nepomuk server application.

## Synopsis

**nepomukserver** [--help] [Generic options] [Qt™-options] [KDE-options]

## Description

**nepomukserver** starts the Nepomuk server which manages all Nepomuk services and provides a DBus API.

It uses **nepomukservicestub** to run all configured Nepomuk services.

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
: Show Qt™ specific options.

**--license**
: Show license information.

**-v --version**
: Show version information

## See Also

**[nepomukservicestub](https://linux.die.net/man/8/nepomukservicestub)** (8)

## Bugs

There are probably tons of bugs. Use bugs.kde.org: [http://bugs.kde.org](http://bugs.kde.org/) to report them.

## Author

Sebastian Trueg <[trueg@kde.org](mailto:trueg@kde.org)>.