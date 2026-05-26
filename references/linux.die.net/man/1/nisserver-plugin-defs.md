---
title: nisserver-plugin-defs(1) - Linux man page
source: "https://linux.die.net/man/1/nisserver-plugin-defs"
---

# nisserver-plugin-defs(1) - Linux man page

## Name

nisserver-plugin-defs - print default settings for the NIS server plugin

## Synopsis

nisserver-plugin-defs [-d *domain* ] [-m *map* ] [-s *suffix* ]

## Description

The *nisserver-plugin-defs* command produces example configuration entries containing the default settings which the NIS server plugin will use for all maps for which it has built-in defaults, or if a particular map name is specified, for one map.

## Arguments

-d DOMAIN
: By default, *nisserver-plugin-defs* uses a placeholder for the NIS domain name when it prints example configuration entries. This option allows a particular domain name to be specified.

-m MAP
: By default, *nisserver-plugin-defs* prints example configuration entries for all of the maps for which it has built-in defaults. This option can be used to examine the defaults associated with a particular map name.

-m SUFFIX
: By default, *nisserver-plugin-defs* uses a placeholder for the base DN under which it expects to find entries which are relevant for the map. This option allows a particular search base to be specified.

## Bugs

Probably, but let's hope not. If you find any, please file them in the bug database at [http://slapi-nis.fedorahosted.org/](http://slapi-nis.fedorahosted.org/).

## Author

Nalin Dahyabhai <[nalin@redhat.com](mailto:nalin@redhat.com)>