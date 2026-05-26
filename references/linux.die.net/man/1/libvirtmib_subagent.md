---
title: libvirtmib_subagent(1) - Linux man page
source: "https://linux.die.net/man/1/libvirtmib_subagent"
---

# libvirtmib_subagent(1) - Linux man page

## Name

libvirtMib_subagent - SNMP subagent for libvirt

## Synopsis

**libvirtMib_subagent** [ *OPTIONS* ] [ *LISTENING ADDRESSES* ]

## Description

The **libvirtMib_subagent** provides SNMP functionality for libvirt. Therefore it is now possible to gather and set domain status over SNMP from one place. This allows to create views of entire platforms end to end.

It communicates with SNMP agent over AgentX protocol ( RFC 2741) and extends agent's set of infomation provided. Therefore, we need a running SNMP agent. This behaviour can be avoided using *-M* option.

The **libvirtMib_subagent** understands these *OPTIONS* :

**-f**

Don't fork. Run in foreground.
**-D** [ *token* [, *...* ]]
: Turn on debugging output for the given TOKEN (s). Without any tokens specified, it defaults to printing all the tokens (which is equivalent to the keyword '"ALL"'). You might want to try ALL for extremely verbose output. **Note** : You can't put a space between the **-D** and the *token* s.

**-H**

Display a list of configuration file directives understood by the agent and then exit.

**-M**

Run as a normal SNMP Agent instead of an AgentX sub-agent.
**-x** *ADDRESS*
: Connect to master agent at ADDRESS (default "/var/agentx/master"). The address can either be a Unix domain socket path, or the address of a network interface. The format is the same as the format of listening addresses described below.

**-L**

Do not open a log file; print all messages to stderr.
The last optional *LISTENING ADDRESSES* specify on which addresses should subagent running in normal SNMP Agent mode listen for incoming requests. See **snmpd** for further information.

## Bugs

Report any bugs discovered to the libvirt community via the mailing list "[http://libvirt.org/contact.html](http://libvirt.org/contact.html)" or bug tracker "[http://libvirt.org/bugs.html](http://libvirt.org/bugs.html)". Alternatively report bugs to your software distributor / vendor.

## Authors

Please refer to the AUTHORS file distributed with libvirt.

## Copyright

Copyright © 2011 Red Hat, Inc., and the authors listed in the libvirt-snmp AUTHORS file.

## License

libvirt-snmp is distributed under the terms of the GNU GPL v3. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE

## SEE ALSO snmpd, <[http://www.libvirt.org](http://www.libvirt.org)>