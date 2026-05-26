---
title: "kdesvn(1): Subversion client for KDE - Linux man page"
source: "https://linux.die.net/man/1/kdesvn"
---

# kdesvn(1) - Linux man page

## Name

kdesvn - A Subversion client for KDE (standalone application)

## Synopsis

kdesvn [Qt-options] [KDE-options] [options] exec <command> [URL]

## Description

A Subversion client for KDE (standalone application)

## Options

**Arguments:**

**exec**

<command> Execute subversion command ("exec help" for more information, opens KDE Help Center)

**URL**

Path to local working copy or a repository.

**Options:**

**-r startrev**
: [:endrev] Execute single subversion command on specific revision(-range)

**-R**

Ask for revision when executing single command

**-f**

Force operation
**-o <file>**
: Save output of subversion command (eg "cat") into file <file>

**-l <number>**
: Limit log output to <number>

**Generic options:**

**--help**

Show help about options
**--help-qt**
: Show Qt specific options

**--help-kde**
: Show KDE specific options

**--help-all**
: Show all options

**--author**
: Show author information

**-v, --version**
: Show version information

**--license**
: Show license information

**--**

End of options

**KDE options:**

**--caption <caption>**
: Use 'caption' as name in the titlebar

**--icon <icon>**
: Use 'icon' as the application icon

**--config <filename>**
: Use alternative configuration file

**--nocrashhandler**
: Disable crash handler, to get core dumps

**--waitforwm**
: Waits for a WM_NET compatible windowmanager

**--style <style>**
: sets the application GUI style

**--geometry <geometry>**
: sets the client geometry of the main widget - see man X for the argument format

**Qt options:**

**--display <displayname>**
: Use the X-server display 'displayname'

**--session <sessionId>**
: Restore the application for the given 'sessionId'

**--cmap**

Causes the application to install a private color map on an 8-bit display
**--ncols <count>**
: Limits the number of colors allocated in the color cube on an 8-bit display, if the application is using the QApplication::ManyColor color specification

**--nograb**
: tells Qt to never grab the mouse or the keyboard

**--dograb**
: running under a debugger can cause an implicit -nograb, use -dograb to override

**--sync**

switches to synchronous mode for debugging
**--fn, --font <fontname>**
: defines the application font

**--bg, --background <color>**
: sets the default background color and an application palette (light and dark shades are calculated)

**--fg, --foreground <color>**
: sets the default foreground color

**--btn, --button <color>**
: sets the default button color

**--name <name>**
: sets the application name

**--title <title>**
: sets the application title (caption)

**--visual TrueColor**
: forces the application to use a TrueColor visual on an 8-bit display

**--inputstyle <inputstyle>**
: sets XIM (X Input Method) input style. Possible values are onthespot, overthespot, offthespot and root

**--im <XIM server>**
: set XIM server

**--noxim**
: disable XIM

**--reverse**
: mirrors the whole layout of widgets

**--stylesheet**
: <file.qss> applies the Qt stylesheet to the application widgets

## Example

kdesvn file:///path/to/local/working/copy  
kdesvn http://remote/svn/project/trunk

## See Also

Full user documentation is available through the KDE Help Center. You can also enter the URL **help:/kdesvn/** directly into konqueror or you can run **'khelpcenter help:/kdesvn/'** from the command-line.

## Authors

```
Rajko Albrecht <ral@alwins-world.de>
```

## Referenced By

**[kdesvnaskpass](https://linux.die.net/man/1/kdesvnaskpass)** (1)