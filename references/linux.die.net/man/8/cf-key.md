---
title: "cf-key(8): cfengine's key generator - Linux man page"
source: "https://linux.die.net/man/8/cf-key"
---

# cf-key(8) - Linux man page

## Name

cf-key - cfengine's key generator

## SYNOPSIS:

cf-key [options]

## DESCRIPTION:

The cfengine's generator makes key pairs for remote authentication.

**cfengine** is a self-healing configuration and change management based system. You can think of.B cfengine as a very high level language, much higher level than Perl or shell. Asingle statement is called a promise, and compliance can result in many hundreds of filesbeing created, or the permissions of many hundreds offiles being set. The idea of .B cfengine is to create a one or more sets of configuration files which willclassify and describe the setup of every host in a network.

## COMMAND LINE OPTIONS:

--help, -h

: Print the help message

--debug, -d
: Enable debugging output

--verbose, -v
: Output verbose information about the behaviour of the agent

--version, -V
: Output the version of the software

--output-file, -f
: Specify an alternative output file than the default (localhost)

--show-hosts, -s
: Show lastseen hostnames and IP addresses

--remove-keys, -r
: Remove keys for specified hostname/IP

## Author

Mark Burgess and CFEngine AS

## Information

Bug reports: [http://bug.cfengine.com](http://bug.cfengine.com/), .pp Community help: [http://forum.cfengine.com](http://forum.cfengine.com/) Community info: [http://www.cfengine.com/pages/community](http://www.cfengine.com/pages/community) Support services: [http://www.cfengine.com](http://www.cfengine.com/) This software is Copyright © 2008-2012 CFEngine AS.