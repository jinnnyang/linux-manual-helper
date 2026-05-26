---
title: "dpkg-genchanges(1): make Debian .changes files - Linux man page"
source: "https://linux.die.net/man/1/dpkg-genchanges"
---

# dpkg-genchanges(1) - Linux man page

## Name

dpkg-genchanges - generate Debian .changes files

## Synopsis

**dpkg-genchanges** [ *options* ]

## Description

**dpkg-genchanges** reads information from an unpacked and built Debian source tree and from the files it has generated and generates a Debian upload control file ( **.changes** file).

## Options

**-b** , **-B** , **-A**
: Specifies that a binary-only build is taking place (no source files are to be included). There's no distinction between **-b** , **-B** and **-A** , the produced **.changes** file will include whatever files were created by the **binary-*** **target** (s) of the package being built.

**-S**
: Specifies that only the source should be uploaded (no binary packages will be included).

The **-s** *x* options control whether the original source archive is included in the upload if any source is being generated (i.e. **-b** or **-B** haven't been used).

**-si**
: By default, or if specified, the original source will be included only if the upstream version number (the version without epoch and without Debian revision) differs from the upstream version number of the previous changelog entry.

**-sa**
: Forces the inclusion of the original source.

**-sd**
: Forces the exclusion of the original source and includes only the diff.

**-v** *version*
: Causes changelog information from all versions strictly later than *version* to be used.

**-C** *changesdescription*
: Read the description of the changes from the file *changesdescription* rather than using the information from the source tree's changelog file.

**-m** *maintaineraddress*
: Use *maintaineraddress* as the name and email address of the maintainer for this package, rather than using the information from the source tree's control file.

**-e** *maintaineraddress*
: Use *maintaineraddress* as the name and email address of the maintainer for this upload, rather than using the information from the source tree's changelog.

**-V** *name* **=** *value*
: Set an output substitution variable. See ***[deb-substvars](https://linux.die.net/man/5/deb-substvars)** (5)* for a discussion of output substitution.

**-T** *substvarsfile*
: Read substitution variables in *substvarsfile* ; the default is **debian/substvars** . No variable substitution is done on any of the fields that are output, however the special variable *Format* will override the field of the same name.

**-D** *field* **=** *value*
: Override or add an output control file field.

**-U** *field*
: Remove an output control file field.

**-c** *controlfile*
: Specifies the main source control file to read information from. The default is **debian/control** .

**-l** *changelogfile*
: Specifies the change log file to read information from. The default is **debian/changelog** .

**-f** *fileslistfile*
: Read the list of files to be uploaded here, rather than using **debian/files** .

**-F** *changelogformat*
: Specifies the format of the changelog. By default the format is read from a special line near the bottom of the changelog or failing that defaults to the debian standard format.

**-u** *uploadfilesdir*
: Look for the files to be uploaded in *uploadfilesdir* rather than **..** ( **dpkg-genchanges** needs to find these files so that it can include their sizes and checksums in the **.changes** file).

**-q**
: Usually **dpkg-genchanges** will produce informative messages on standard error, for example about how many of the package's source files are being uploaded. **-q** suppresses these messages.

**-h** , **--help**
: Show the usage message and exit.

**--version**
: Show the version and exit.

## Files

**debian/files**
: The list of generated files which are part of the upload being prepared. **dpkg-genchanges** reads the data here when producing a **.changes** file.

## Authors

Copyright © 1995-1996 Ian Jackson  
Copyright © 2000 Wichert Akkerman

This is free software; see the GNU General Public Licence version 2 or later for copying conditions. There is NO WARRANTY.

## Referenced By

**[dpkg-buildpackage](https://linux.die.net/man/1/dpkg-buildpackage)** (1)