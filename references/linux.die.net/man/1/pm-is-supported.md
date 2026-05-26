---
title: pm-is-supported(1) - Linux man page
source: "https://linux.die.net/man/1/pm-is-supported"
---

# pm-is-supported(1) - Linux man page

## Name

pm-is-supported - Test whether suspend or hibernate is supported.

## Synopsis

**pm-is-supported** [{ **--suspend** | **--hibernate** | **--suspend-hybrid** }]

## Description

This manual page documents briefly the **pm-is-supported** command.

The intended purpose of **pm-is-supported** is to find out which power management modes are supported by the system. **[hald](https://linux.die.net/man/8/hald)** (8) will call it to do just that.

## Options

**--suspend**

: Is suspend supported? Suspend is a state where most devices are shutdown, except for RAM. This state still draws power.

**--hibernate**
: Is hibernate supported? During hibernate the state of the system is saved to disk, the system is fully powered off.

**--suspend-hybrid**
: Is hybrid-suspend supported? Hybrid-suspend is the process where first the state of the system is saved to disk -- just like with hibernate -- but instead of poweroff, the system goes in suspend state, which means it can wakeup quicker than for normal hibernation. The advantage over suspend is that you can resume even if you run out of power. s2both is a hybrid-suspend implementation.

## Return Value

The result of the test for a certain powermanagement state is defined by the following exit codes.

: 
  ## See Also
  
  **[hald](https://linux.die.net/man/8/hald)** (8), **[pm-suspend](https://linux.die.net/man/8/pm-suspend)** (8), **s2both** (8)

## Author

**Tim Dijkstra** <[tim@famdijkstra.org](mailto:tim@famdijkstra.org)>

: Manpage author.

## Copyright

Copyright © 2007 Tim Dijkstra

This manual page was originally written for the Debian(TM) system, and has been adopted by the pm-utils project.

Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or (at your option) any later version published by the Free Software Foundation.

## Referenced By

**[pm-hibernate](https://linux.die.net/man/8/pm-hibernate)** (8)