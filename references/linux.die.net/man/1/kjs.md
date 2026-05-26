---
title: "kjs(1): KDE ECMAScript compatible interpreter - Linux man page"
source: "https://linux.die.net/man/1/kjs"
---

# kjs(1) - Linux man page

## Name

kjs - KDE ECMAScript compatible interpreter

## Synopsis

**kjs** [ **--help** | **-help** | **-h** ] [ **-e** *statement* ] [ *script* ]

## Description

**kjs** is KDE ECMAScript/JavaScript engine.

## Application Options

**--help** , **-help** , **-h**

: Show **kjscmd** usage.

**-e** *statement*
: Executes the statement and exits. For example:
: **kjs** -e "print('hello world')"

*script*

Executes the statements included in file *script* .

## Usage

**kjs** *file* , as many other interpreters, when called without parameters uses a line editor to enter statements, showing the prompt

```
JS>
```

To exit the line editor type **quit()** or press **Ctrl+D** .

## See Also

**kjs** (1)

## Bugs

There are probably tons of bugs. Use bugs.kde.org: [http://bugs.kde.org](http://bugs.kde.org/) to report them.

## Author

Harri Porten <[porten@kde.org](mailto:porten@kde.org)>.

## Referenced By

**[kjscmd](https://linux.die.net/man/1/kjscmd)** (1), **[kross](https://linux.die.net/man/1/kross)** (1)