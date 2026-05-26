---
title: rearj(1) - Linux man page
source: "https://linux.die.net/man/1/rearj"
---

# rearj(1) - Linux man page

## Name

rearj - Converts other archive formats to .arj files

## Synopsis

**rearj** [ *options* ] < *! **listfile** (s)* | ***filespec** (s)* | ***wildname** (s)* >

## Description

The **rearj** command can repackage other archive formats to arj.

## Options

**-+**
: Ignore REARJ_SW variable.

**-a** *[suffix]*
: Convert archives within archives ("*" for all formats).

**-b** *command*
: Execute command before extracting files.

**-c** *command*
: Execute command on extracted files before counting them.

**-d**
: Delete original archives.

**-e**
: No error switch.

**-f**
: Convert diskette archives.

**-g**
: Skip creation of output archive.

**-i** *[name]*
: Check integrity of *rearj* program.

**-j**
: Skip if output archive size is larger than the original.

**-k**
: Skip archive timestamping.

**-l** *[name]*
: Write append log file (default name is *rearj.log* ).

**-m** *[date]*
: Select archives before date in *YYMMDDHHMMSS* format.

**-n** *[date]*
: Select archives on or after date in *YYMMDDHHMMSS* format.

**-o**
: Allow overwrite of existing target archive.

**-p**
: Ignore long filenames under Windows 95.

**-q**
: Query for each archive to convert.

**-r**
: Recurse through subdirectories.

**-s**
: Skip verify of file count and total size.

**-t** *suffix*
: Create suffix type archives.

**-u** *[bak]*
: Allow update of archive with backup (default is *BAK* ).

**-v**
: Execute configured command on extracted files.

**-w** *dir*
: Assign work directory.

**-x** *[!]file*
: Exclude by filename, wildname, or listfile.

**-y** *[text]*
: Delete output archive and write text to log (testing mode).

**-z**
: Simulate operation.

## Environment

**REARJ_SW** If set, its value will be used as command line options.

## Exit Status

1. Success.
2. File not found.
3. File is not a configured archive type.
4. Target archive already exists.
5. Not enough disk space.
6. User skipped or user did not select update option.
7. UNPACK command error.
8. PACK command error.
9. Target cannot support directories.
10. Wrong file count.
11. Wrong total size.
12. Internal archive REARJ error.
13. Rename archive error.
14. Invoked -v command error (found a virus?).
15. Output archive is larger.

## Example

**rearj * -r -d**
: Convert all archives to **ARJ** format, searching all subdirectories, deleting original archives.

## See Also

***[arj](https://linux.die.net/man/1/arj)** (1)* .

## Author

This manual page was written by Ola Lundqvist <[opal@debian.org](mailto:opal@debian.org)> in pod format, then converted by Guillem Jover <[guillem@debian.org](mailto:guillem@debian.org)> to nroff format.

## Referenced By

**[unarj](https://linux.die.net/man/1/unarj)** (1)