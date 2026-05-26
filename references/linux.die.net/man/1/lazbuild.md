---
title: lazbuild(1) - Linux man page
source: "https://linux.die.net/man/1/lazbuild"
---

# lazbuild(1) - Linux man page

## Name

lazbuild - The Lazarus project and package build program.

## Synopsis

**lazbuild** *[options] filename...*

## Description

**lazbuild** builds a Lazarus project or package. It compiles projects (.lpi) and packages (.lpk). It checks and automatically compiles required packages.

## Usage

**lazbuild** is a command-line tool that builds Lazarus projects and packages. It checks recursively all dependencies and compiles needed packages first. It uses the **Free Pascal compiler (fpc)** to compile.

## Options

**-h, --help**
: Displays a short help message.

**-B, --build-all**
: build all files of project/package. Has the same effect as option **-B** of ***[fpc](https://linux.die.net/man/1/fpc)** (1)* .

**-r, --recursive**
: apply build flags (-B) to dependencies too.

**-d, --skip-dependencies**
: do not compile dependencies

**--build-ide=<options>**
: Compile the IDE (i.e. the lazarus executable). The list of installation packages is read from the config directory. The <options> can be empty.

**-v, --version**
: show version and exit

**--pcp=<path>, --primary-config-path=<path>**
: primary config directory, where Lazarus stores its config files. Default is /home/mazen/.lazarus

**--scp=<path>, --secondary-config-path=<path>**
: secondary config directory, where Lazarus searches for config template files. Default is /etc/lazarus

**--os=<operating-system>, --operating-system=<operating-system>**
: override the project operating system. e.g. win32 or linux.

**--ws=<widgetset>, --widgetset=<widgetset>**
: override the project widgetset. e.g. gtk, gtk2, qt, win32 or carbon.

**--cpu=<cpu>**
: override the project cpu. e.g. i386, x86_64, powerpc, powerpc_64 etc.

**--compiler=<ppcXXX>**
: override the default compiler. e.g. ppc386, ppcx64, ppcppc etc.

**--language=<lang>**
: Override language. For example --language=de. For possible values see files in the lazarus languages directory.

## .lpi and .lpk files

The .lpi and .lpk files are best created and edited with the Lazarus IDE. The files are in xml. There is no reason to edit them manually, except for very rare cases like renaming hundreds of files.

## See Also

***[lazarus-ide](https://linux.die.net/man/1/lazarus-ide)** (1)*
: ***[startlazarus](https://linux.die.net/man/1/startlazarus)** (1) **[fpc](https://linux.die.net/man/1/fpc)** (1) **[ld](https://linux.die.net/man/1/ld)** (1) **[fpcmake](https://linux.die.net/man/1/fpcmake)** (1) **[make](https://linux.die.net/man/1/make)** (1)*

## Websites

***[http://www.lazarus.freepascal.org](http://www.lazarus.freepascal.org/)***

## Referenced By

**[lazres](https://linux.die.net/man/1/lazres)** (1), **[lrstolfm](https://linux.die.net/man/1/lrstolfm)** (1), **[svn2revisioninc](https://linux.die.net/man/1/svn2revisioninc)** (1), **[updatepofiles](https://linux.die.net/man/1/updatepofiles)** (1)