---
title: "vgseer(1): Viewglob shell overseer - Linux man page"
source: "https://linux.die.net/man/1/vgseer"
---

# vgseer(1) - Linux man page

## Name

vgseer - Viewglob shell overseer.

## Synopsis

**vgseer** [ *options* ]

## Description

*vgseer* creates a Viewglob-supervised interactive shell and opens up an Internet-domain socket connection to a listening **[vgd](https://linux.die.net/man/1/vgd)** (1) process. It maintains a snapshot of the relevant parts of its local filesystem and tracks the user's command line and other information, which is communicated to vgd.

In basic usage, you can run vgseer with no arguments and it will connect to a local vgd on the default port. If that's all you want to do, though, you may as well just use the **[viewglob](https://linux.die.net/man/1/viewglob)** (1) wrapper script.

If you've connected to a remote machine with telnet or ssh and would like Viewglob tracking for that shell+terminal, you can do so by calling vgseer and passing it the host/port of your local vgd. Obviously this requires vgseer to be installed on the remote machine. NB: the communication with vgd is done over a separate socket. If you want this information encrypted, you'll need to setup additional ssh tunneling for it.

*vgseer* is compatible with any recent version of **[bash](https://linux.die.net/man/1/bash)** (1) or **[zsh](https://linux.die.net/man/1/zsh)** (1) and doesn't assume any particular shell configuration.

## Options

This program follows the usual GNU command line syntax, with long options starting with two dashes. A summary is included below.

**-h, --host=<name>**
: Connect to a vgd process on the given host. The default is localhost.

**-p, --port=<number>**
: Connect to a vgd process through the given port. The default is 16108 (1-GLOB).

**-c, --shell-mode=<name>**
: Shell to be used. *name* can be "bash" or "zsh" (default is bash).

**-t, --shell-star=<on/off>**
: Show or hide the asterisk character which is usually at the beginning of a vgseer shell prompt.

**-e, --executable=<path>**
: Use the given executable as the shell instead of its first reference in the path. Note that if this isn't a version of the shell chosen with --shell-mode, you won't get very far.

**-H, --help**
: Show summary of options.

**-V, --version**
: Show the version of the program.

## Files

*~/.viewglob/vgseer.conf*

: 
  If present, this file specifies a default configuration for vgseer. The file syntax is:
  
  < *long_option_name* > [ < *whitespace* > < *value* > ]
  
  The '#' character can be used for comments.
  
  So, to always use zsh, disable the asterisk at the prompt, and always connect to a vgd on a host named juniper, the file should contain:
: 
  shell-mode
  
  zsh
  
  shell-star
  
  off
  
  host
  
  juniper
: Configuration file options can be overridden on the command line.

## Authors

Stephen Bach <[sjbach@users.sourceforge.net](mailto:sjbach@users.sourceforge.net)>

## See Also

**[viewglob](https://linux.die.net/man/1/viewglob)** (1), **[vgd](https://linux.die.net/man/1/vgd)** (1), **[bash](https://linux.die.net/man/1/bash)** (1), **[zsh](https://linux.die.net/man/1/zsh)** (1).