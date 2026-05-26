---
title: yum-changelog.conf(5) - Linux man page
source: "https://linux.die.net/man/5/yum-changelog.conf"
---

# yum-changelog.conf(5) - Linux man page

## Name

*****yum-changelog.conf** (5)***

## Synopsis

*****yum-changelog.conf** (5)*** is the configuration file for *****[yum-changelog](https://linux.die.net/man/1/yum-changelog)** (1)*** Yum plugin for viewing package changelogs before/after updating. By default, this plugin will show the changelogs before the updates.

## Files

*/etc/yum/pluginconf.d/changelog.conf*

## File Format

*****yum-changelog.conf** (5)*** utilizes configuration options in the form of

OPTION=VALUE

## Option

when
: This option reflects when *****[yum-changelog](https://linux.die.net/man/1/yum-changelog)** (1)*** will allow changelog viewing during yum updates.

## Value

pre
: To make *****yum-changelog** (5)*** show the changelog **before** the yum updates

post
: To make *****yum-changelog** (5)*** show the changelog **after** the yum updates.

## Option

always
: This option reflects specifies if the changelog should always be shown.

## Value

true
: The changelog is always displayed.

false
: A command line option is required for the changelog to be displayed.

## Option

updateinfo
: This option specifies that the "changelog" from the repo. updateinfo should be shown.

## Value

true
: The updateinfo is displayed.

false
: The updateinfo is never displayed.

## Option

updateinfo_always
: This option reflects specifies if the "changelog" from the repo. should always be shown (note that if updateinfo is false then this option has no meaning).

## Value

true
: The updateinfo is always displayed.

false
: A command line option is required for the updateinfo to be displayed.

## Author

> Chitlesh Goorah <[chitlesh@fedoraproject.org](mailto:chitlesh@fedoraproject.org)>

## See Also

*****[yum-changelog](https://linux.die.net/man/1/yum-changelog)** (1)***