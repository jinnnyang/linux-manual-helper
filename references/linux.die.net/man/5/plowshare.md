---
title: "plowshare.conf(5): config file for Plowshare - Linux man page"
source: "https://linux.die.net/man/5/plowshare.conf"
---

# plowshare.conf(5) - Linux man page

## Name

plowshare.conf - Configuration file for Plowshare

## Description

**Plowshare** (plowdown, plowup, plowdel, plowlist or plowprobe) uses a configuration file called *plowshare.conf* for its initial setup. This configuration file is searched for in the following places when plowshare is started:

> ```
> ~/.config/plowshare/plowshare.conf/etc/plowshare.conf
> ```

*plowshare.conf* file uses an INI-style format. It is composed of six sections which may be present in any order. Each section may contain lines of the form:

> ```
> [General]    token = value    ...
> [Plowdown]    token = value    ...
> [Plowup]    token = value    ...
> [Plowdel]    token = value    ...
> [Plowlist]    token = value    ...
> [Plowprobe]    token = value    ...
> # this is a comment
> ```

Notes:

- .
- Sections are unordered.
- .
- Blank lines or lines beginning with a hash character ('#') are treated as comments and ignored.
- .
- Whitespace before and after a *token* or *value* is ignored (although a *value* can contain whitespace within).
- .
- Double quoting *value* is optional.

Valid tokens are always lowercase. Names are long-option command-line arguments of plowshare. For example: *temp-directory* for plowdown. For modules options, tokens are prepended by module name and a slash character. For example: *hotfile/auth* (short-option are also possible here).

For values, no backslash interpretation is made. "\t" is a regular string with two characters, it is not a tab character.

Options in general section prevail over Plow* section. Options given on the command line prevail over configuration file options.

## Example

```
###
### Plowshare configuration file
###
[General]
interface = eth1
rapidshare/a = matt:4deadbeef
hotfile/a = "matt:4 dead beef "
[Plowdown]
deathbycaptcha=matt:blablabla
timeout=3600
[Plowup]
max-retries=2
printf=Download URL: %u%nDelete   URL: %d
mirrorcreator/auth-free = foo:bar
mirrorcreator/mediafire = yes
[Plowlist]
verbose = 3
```

## Authors

Plowshare was initially written by Arnau Sanchez. See the AUTHORS file for a list of some of the many other contributors.

Plowshare is (C) 2010-2013 The Plowshare Team

## See Also

***[plowdown](https://linux.die.net/man/1/plowdown)** (1)* , ***[plowup](https://linux.die.net/man/1/plowup)** (1)* , ***[plowdel](https://linux.die.net/man/1/plowdel)** (1)* , ***[plowlist](https://linux.die.net/man/1/plowlist)** (1)* , ***[plowprobe](https://linux.die.net/man/1/plowprobe)** (1)* .