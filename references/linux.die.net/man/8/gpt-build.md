---
title: gpt-build(8) - Linux man page
source: "https://linux.die.net/man/8/gpt-build"
---

# gpt-build(8) - Linux man page

## Name

**gpt-build** - Builds and installs GPT source packages and bundles.

## Synopsis

**gpt-build** [options] [macros] [source packages] flavors ...

```
Options:
   -verbose                          Print copious output
   -help                             Print usage
   -man                              Print man page.
   -version                          Print GPT version.
   -installdir=path_to_installation  Override $GLOBUS_LOCATION
   -builddir=path_to_build directory Directory to unpack tarfiles
   -logdir=log_file_directory        Directory for package logs
   -srcdir=source_directory          Directory containing a source package
   -static                           Build static executables
   -force                            Force rebuilds
   -update                           Rebuild if newer
   -disable-version-checking         Ignore versions in package dependencies.
   -std-flavors                      Build all std flavors.
   -all-flavors                      Build all of the flavors
   -coresrc                          Override installed globus_core pkg
   -nosrc                            Only install the flavors
   [macro=value]                     Macro definitions
   [list of flavors to build]        Flavors that define the build options
   [list of source packages]         Tarfiles of source bundles or packages
```

## Description

**gpt-build** Builds and installs software from source distributions. The script reads the build instructions for each source distribution from a package metadata file called pkg_data_src.gpt. If no instructions are found the script uses the default instructions described in *Grid::GPT::PkgMngmt::Build* .

Multiple packages can be built by passing in multiple *-srcdir* arguments or multiple source packages and or bundles. For now these have to be passed in in dependent order ie. if package foo needs package fee's headers to build then fee should come first.

gpt-build does not create binary packages as globus-build does. This is done by a seperate script called *gpt-pkg* .

## Flavors

Build flavors are character string labels that represent a set of compiler and linker options defined during the building of the globus_core package. Packages can be built with any installed flavor. globus_core can only be built with pre-defined flavors. globus_core needs to be built by hand (i.e. ./configure|make|make install) to install a custom build flavor.

## Files In Pgm Packages

Installed files such as executables that are found in pgm and pgm_static packages will overwrite one another when multiple flavors of the same package are built. Thus only the files from the last flavor built will be present after a gpt-build run. To preserve multiple flavors of these files, they are automatically copied into flavored subdirectories. For example, the program $GLOBUS_LOCATION/bin/foo will be copied into the location $GLOBUS_LOCATION/bin/gcc32/shared if it was built with dynamically with the gcc32 flavor. These files are retrieved by *gpt-pkg* .

## Options

**-srcdir**

Specifies the where the source directory is. This is used by developers to build out of a repository..
**-installdir**
: Specifies the where the install directory is. This directory will be where the targets are installed before being archived. Note that this directory needs contain the installation targets of all of the packages which satisfy build dependencies in addition to the installation targets of the package being built. Because of this, installation targets are not removed after the package is archived. Because different flavors of program packages conflict with each other, the last flavor built is the flavor of the installed files. For each flavor, gpt-build makes a copy of each installed file in a program package and puts the copy in a flavored subdirectory.

**-builddir**
: Specifies the where the source tar files should be untarred and the code is built.

**-force**

Tells **gpt-build** to rebuild a package even if it is already installed. The default behavior is to skip any packages that have been built before.

**-update**

Tells **gpt-build** to build even if an older version is installed.
**-verbose**
: Prints out all of the build messages.

**-std-flavors**
: Build the globus_core package with all of the flavor choices marked as standard in the flavor configuration file. All of the other packages will be built with all of the flavors sucessfully installed by globus_core.

**-all-flavors**
: Build the globus_core package with all of the flavor choices marked as standard in the flavor configuration file. All of the other packages will be built with all of the flavors sucessfully installed by globus_core.

**-nosrc**

Just install the listed flavors. Don't build any source code.
**-coresrc**
: Use this version of globus_core source rather than the one found in ${datadir}/globus/gpt/globus_core-src.tar.gz

**-flavor-cfg=FILE**
: Use the flavor configurations found in FILE . The default configuration file is ${datadir}/globus/gpt/globus_flavor_labels.conf

**-logdir=DIRECTORY**
: Store package logs of build messages in DIRECTORY . This option also sets -verbose. The default directory is ./logs.

**-help**

Print a brief help message and exits.

**-man**

Prints the manual page and exits.
**-version**
: Prints the version of GPT and exits.

## Macros

Build macros are perl routines and variables that are used by gpt-build while building packages. These macros are embedded in the build instructions part of the package's metadata file. Some of these macros can be set from the command line using the following format:

```
<NAME>_GPTMACRO='new value'
```

Note that even though this feature seems extremely flexible, it has not been thoroughly tested mainly because the authors have not been able to figure out what people will want to do with these macros. Further details are found in the **Grid::GPT::PkgMngmt::BuildMacros** manpage.

## See Also

**[gpt-pkg](https://linux.die.net/man/8/gpt-pkg)** (8) **[gpt-bundle](https://linux.die.net/man/8/gpt-bundle)** (8) **[gpt-install](https://linux.die.net/man/8/gpt-install)** (8) **BuildMacros** (3)

## Author

Michael Bletzinger <mbletzin.ncsa.uiuc.edu> and Eric Blau <blau.mcs.anl.gov>