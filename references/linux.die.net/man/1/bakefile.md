---
title: "bakefile(1): native makefiles generator - Linux man page"
source: "https://linux.die.net/man/1/bakefile"
---

# bakefile(1) - Linux man page

## Name

bakefile - native makefiles generator

## Synopsis

**bakefile** [ **--version** ] [ **--help** ] **-f** *FORMAT* **-o** *OUTFILE* [ **--eol=[format|dos|unix|mac|native]** ] [ **--wrap-output=[no|** *LENGTH* **]** ] [ **-D** *VAR* = *VALUE* ...] [ **-I** *PATH* ...] [ **-v** ] [ **-q** ] [ **--dry-run** ] [ **--touch** ] [ **--dump** ] *file.bkl*

## Description

**bakefile** creates various types of Makefiles and project files from a single project description called a "Bakefile".

## Command Line Options

**--version**

: Display Bakefile version and exit.

**-h** , **--help**
: Display usage information and exit.

**-f** *FORMAT* , **--format** = *FORMAT*
: Specify output format. Bakefile supports the following formats:

**-o** *OUTFILE* , **--output** = *OUTFILE*
: 
  File to write generated makefile to. For those backends that generate more than one file, this option specifies the name of the main makefile.
  
  This option has special meaning for msvs200xprj formats: by default, both the project files (one for each target) and a solution file, containing all the project files, are generated. However if OUTFILE is a file with .vcproj extension, then only the (necessarily unique) project file will be generated.

**-D** *VAR* = *VALUE*
: Define Bakefile variable. This definition overrides any definition from the ruleset or input makefile. You can use it to customize generated output.

**--eol** = *[format|dos|unix|mac|native]*
: Change the type of line endings used by general files. dos, unix and mac specify the line endings used by respective platforms. native will use line endings of the platform Bakefile is ran on (doing this is usually a bad idea, but it is useful e.g. when checking generated files into RCS system that can't deal with line endings correctly, such as CVS). The default value is format and means that the most appropriate line endings for the output format will be used - Windows makefiles will use DOS line endings, Autoconf makefiles will use Unix ones and so on.

**--wrap-output** = *[no|LENGTH]*
: Change line wrappings behavior. By default, Bakefile wraps generated makefiles so that lines don't exceed 75 characters. Use this option to either change the limit or to disable wrapping entirely by using no as the value.

**-I** *PATH*
: Add path to the list of directories where Bakefile looks for rules and output templates.

**--dry-run**
: Process the bakefile normally, but instead of creating or modifying files, just print which files would be changed without actually modifying them.

**-v** , **--verbose**
: Be verbose.

**-q** , **--quiet**
: Supress all output except for errors.

**--touch**
: Always touch output files, even if their content doesn't change.

**--debug**
: show internal debugging information

**--dump**
: Dump all Bakefile variables and targets to standard output instead of generating output. This is only useful for debugging Bakefile or ill-behaving makefiles.

**--output-deps** = *FILE*
: Output dependency information needed by **bakefile_gen** utility

**--output-changes** = *FILE*
: Store list of changed files to the given file

**--xml-cache** = *FILE*
: specify cache file where **bakefile_gen** stores pre-parsed XML files

## Environment Variables

BAKEFILE_PATHS

: List of directories where ruleset files are looked for (syntax is same as in *PATH* ). Bakefile's data directory is always searched in addition to paths listed in *BAKEFILE_PATHS* , but *BAKEFILE_PATHS* has higher priority.