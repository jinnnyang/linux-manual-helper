---
title: gnome-options(7) - Linux man page
source: "https://linux.die.net/man/7/gnome-options"
---

# gnome-options(7) - Linux man page

## Name

gnome-options - Standard Command Line Options for GNOME 2 Programs

## Synopsis

*program* [ *standard options* ] [ *specific options* ] *arguments*

## Description

This manual page describes the command line options, which are common to all Gnome applications.

## Options

### Help options

**-?** , **--help**
: Show the applications help message.

**--usage**
: Display a brief usage message.

**--version**
: Show the applications's version information.

### Bonobo Activation support

**--oaf-ior-fd** = *FD*
: File descriptor to print IOR on

**--oaf-activate-iid** = *IID*
: IID to activate

**--oaf-private**
: Prevent registering of server with OAF

### GNOME library options

**--disable-sound**
: Disable sound server usage

**--enable-sound**
: Enable sound server usage

**--espeaker** = *HOSTNAME* :PORT
: *Host* : *port* on which the **esd** sound server to use is running. This is useful if you simultaneously run programs on several machines.

### GNOME GUI options

**--disable-crash-dialog**
: Disable the crash dialog, which is normally shown when the application segfaults.

### Session management options

**--sm-client-id** = *ID*
: Specify session management ID. Only used by the session manager itself while restarting the application.

**--sm-config-prefix** = *PREFIX*
: Specify prefix of saved configuration.

**--sm-disable**
: Disable connection to session manager.

### Other options

**--load-modules** = *MODULE1* ,MODULE2,...
: Dynamic modules to load

## See Also

For most GNOME programs there will be additional command line options, which are specific to the program. These will be explained in the *Application* options section of the *--help* output and in the application's online help.

## Author

This manual page was written by Jochen Voss <[voss@debian.org](mailto:voss@debian.org)>. A first version was generated with the help of the *help2man* program. The program's output was manually edited later.

## Referenced By

**[bluefish](https://linux.die.net/man/1/bluefish)** (1), **[glines](https://linux.die.net/man/6/glines)** (6), **[gnect](https://linux.die.net/man/6/gnect)** (6), **[gnibbles](https://linux.die.net/man/6/gnibbles)** (6), **[gnobots2](https://linux.die.net/man/6/gnobots2)** (6), **[gnome-panel](https://linux.die.net/man/1/gnome-panel)** (1), **[gnome-screenshot](https://linux.die.net/man/1/gnome-screenshot)** (1), **[gnometris](https://linux.die.net/man/6/gnometris)** (6), **[gnomine](https://linux.die.net/man/6/gnomine)** (6), **[gnotravex](https://linux.die.net/man/6/gnotravex)** (6), **[gnotski](https://linux.die.net/man/6/gnotski)** (6), **[gtali](https://linux.die.net/man/6/gtali)** (6), **[iagno](https://linux.die.net/man/6/iagno)** (6), **[mahjongg](https://linux.die.net/man/6/mahjongg)** (6), **[same-gnome](https://linux.die.net/man/6/same-gnome)** (6)