---
title: pbdistrocheck(1) - Linux man page
source: "https://linux.die.net/man/1/pbdistrocheck"
---

# pbdistrocheck(1) - Linux man page

## Name

pb, aka project-builder.org - builds packages for your projects

## Description

pb helps you build various packages directly from your project sources. pbdistrocheck is a command from the pb project providing the same type of services as lsb_release, but extended.

## Synopsis

pbdistrocheck [-d][-v] [distro-ver-arch]

## Options

**-v|--verbose**

: Print a brief help message and exits.

**-d|--description**
: generate a short format user friendly (by default, generate a longer format, comma separated allowing parsing)

## Arguments

arguments are optional. If none given, analyzes the underlying operating system If one is given, it should have the format osname-version-architecture, and in that case pbdistrocheck will provide all the information related to that OS needed by pb.

## Web Sites

The main Web site of the project is available at <[http://www.project-builder.org/](http://www.project-builder.org/)>. Bug reports should be filled using the trac instance of the project at <[http://trac.project-builder.org/](http://trac.project-builder.org/)>.

## User Mailing List

Cf: <[http://www.mondorescue.org/sympa/info/pb-announce](http://www.mondorescue.org/sympa/info/pb-announce)> for announces and <[http://www.mondorescue.org/sympa/info/pb-devel](http://www.mondorescue.org/sympa/info/pb-devel)> for the development of the pb project.

## Configuration Files

Uses the main /etc/pb/pb.conf (or /usr/local/etc/pb/pb.conf if installed from files) configuration file to give its answers.

## Authors

The Project-Builder.org team <[http://trac.project-builder.org/](http://trac.project-builder.org/)> lead by Bruno Cornec <[mailto:bruno@project-builder.org](mailto:bruno@project-builder.org)>.

## Copyright

Project-Builder.org is distributed under the GPL v2.0 license described in the file "COPYING" included with the distribution.