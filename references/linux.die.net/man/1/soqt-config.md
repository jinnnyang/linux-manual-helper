---
title: "soqt-config(1): SoQt Library config - Linux man page"
source: "https://linux.die.net/man/1/soqt-config"
---

# soqt-config(1) - Linux man page

## Name

soqt-config - Display SoQt Library Configuration

## Synopsis

**soqt-config** *OPTION* **[** *OPTION* **... ]**

## Description

**soqt-config** is a script that is used to display what compiler flags and libraries were used when SoQt was built.

## Options

--version
: Return SoQt version string

--help
: Display soqt-config usage information

--cppflags
: Return C pre-processor flags for use when compiling with SoQt

--cxxflags
: Return C++ compiler flags for use when compiling with SoQt

--ldflags
: Return linker flags needed when linking against SoQt

--libs
: Return libraries one must link with when using SoQt

--alternate=<config-name>
: Set SoQt configuration to something other than default (when using multiple SoQt configurations).

## Authors

Steve Robbins <[smr@debian.org](mailto:smr@debian.org)>, and  
Lars J. Aas <[larsa@coin3d.org](mailto:larsa@coin3d.org)>