---
title: "chrony.conf(5): chronyd config file - Linux man page"
source: "https://linux.die.net/man/5/chrony.conf"
---

# chrony.conf(5) - Linux man page

## Name

chrony.conf - chronyd configuration file

## Synopsis

**/etc/chrony.conf**

## Description

*chrony* is a pair of programs for maintaining the accuracy of computer clocks. *chronyd* is a background daemon program that can be started at boot time.

Assuming that you have found some servers, you need to set up a configuration file to run *chrony* . The (compiled-in) default location for this file is **/etc/chrony.conf** . Assuming that your ntp servers are called 'a.b.c' and 'd.e.f', your **chrony.conf**

file could contain as a minimum

server a.b.c  
server d.e.f  
server g.h.i

However, you will probably want to include some of the other directives described in detail in the documentation supplied with the distribution ( *chrony.txt* and *chrony.texi* ). The following directives will be particularly useful : 'driftfile', 'commandkey', 'keyfile'. The smallest useful configuration

file would look something like

server a.b.c  
server d.e.f  
server g.h.i  
keyfile /etc/chrony.keys  
commandkey 1  
driftfile /etc/chrony.drift

## See Also

*****[chrony](https://linux.die.net/man/1/chrony)** (1)*** **,** *****[chronyc](https://linux.die.net/man/1/chronyc)** (1)*** **,** *****[chronyd](https://linux.die.net/man/8/chronyd)** (8)***

[http://chrony.tuxfamily.org/](http://chrony.tuxfamily.org/)

## Author

Richard Curnow <[rc@rc0.org.uk](mailto:rc@rc0.org.uk)>

This man-page was written by Jan Schaumann <[jschauma@netmeister.org](mailto:jschauma@netmeister.org)> as part of "The Missing Man Pages Project". Please see [http://www.netmeister.org/misc/m2p2/index.html](http://www.netmeister.org/misc/m2p2/index.html) for details.

The complete chrony documentation is supplied in texinfo format.