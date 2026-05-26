---
title: titorc(5) - Linux man page
source: "https://linux.die.net/man/5/titorc"
---

# titorc(5) - Linux man page

## Name

titorc - A user specific settings file for 'tito'.

## Synopsis

None

## Description

User preferences can optionally be stored:

~/.titorc

## Options

KOJI_OPTIONS

: Specify strings of options, which is passed to koji on commandline when you execute --koji-release. For example:

RPMBUILD_BASEDIR
: Specifies a base directory for temp files, tarballs, and RPMs. If defined, and if the directory exists, tito will automatically create subdirectories as needed for **[rpmbuild](https://linux.die.net/man/8/rpmbuild)** (8). Can be overridden on the fly with -o. The default output directory is /tmp/tito.

HIDE_EMAIL
: If set to something other than 0, your email address will not be used in changelog entries. I.e. instead of
: • Tue Feb 11 2011 Miroslav Suchy <[msuchy@redhat.com](mailto:msuchy@redhat.com)> 0.3.0-2 You will get:
: • Tue Feb 11 2011 Miroslav Suchy 0.3.0-2

## Example

KOJI_OPTIONS=-c ~/.koji/spacewalkproject.org-config build --nowait

: 
  ```
  # Default Location to write temp files, tarballs and rpms to:
  RPMBUILD_BASEDIR = "/tmp/tito"
  ```

## See Also

**[tito](https://linux.die.net/man/8/tito)** (8)

## Authors

Devan Goodwin <[dgoodwin@rm-rf.ca](mailto:dgoodwin@rm-rf.ca)>

James Bowes <[jbowes@repl.ca](mailto:jbowes@repl.ca)>

Jan Pazdziora

Jesus M Rodriguez <[jesusr@redhat.com](mailto:jesusr@redhat.com)>

Pall Sigurdsson <[palli@opensource.is](mailto:palli@opensource.is)>

Miroslav Suchý <[msuchy@redhat.com](mailto:msuchy@redhat.com)>

## Referenced By

**[tito.props](https://linux.die.net/man/5/tito.props)** (5)