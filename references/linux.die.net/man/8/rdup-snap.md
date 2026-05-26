---
title: rdup-snap(8) - Linux man page
source: "https://linux.die.net/man/8/rdup-snap"
---

# rdup-snap(8) - Linux man page

## Name

rdup-snap - create backup in a hard link directory

## Synopsis

**rdup-snap** [ *OPTIONS* ]

## Description

**rdup-snap** copies the files it gets from standard input to the directory specified with the -b option. This script *implements* the backup policy. It works on a directory that is hard linked or on an empty directory. When the directory is empty a full dump is performed.

If a file (i.e. hard link) already exists in the backup directory it will be removed. The end result will be that you will be left with a complete mirror of your directory structure at the time of the backup. Due to the use of hard links the amount of disk space used for the backup is minimized.

Note, to create a hard linked backup directory use the script *rdup-snapshot* which will create it for you. See ***[rdup-snapshot](https://linux.die.net/man/8/rdup-snapshot)** (8)* for more information. This only works with GNU cp and GNU date.

Also note that there are no restore utilities, this is because you can copy the backup to another location with the standard unix commands.

## Options

**-a**
: Write the uid and gid information to the file's extended user attributes: 'r_uid' and 'r_gid'. This option only works if **attr** is available on the system. This currently works for Linux and Solaris 10.

**-b backupdir**
: Store the backup in *backupdir* . This argument is mandatory.

**-c**
: Used in conjunction with **rdup** 's -c. This will allow **rdup-snap** to be used for remote backups.

**-v**
: Echo the files processed to standard error.

**-h**
: Short help message.

**-V**
: Show the version.

## See Also

***[rdup](https://linux.die.net/man/8/rdup)** (8)* , ***[cp](https://linux.die.net/man/1/cp)** (1)* , ***[date](https://linux.die.net/man/1/date)** (1)* and ***[rdup-snapshot](https://linux.die.net/man/8/rdup-snapshot)** (8)* .

## Referenced By

**[rdup-backups](https://linux.die.net/man/8/rdup-backups)** (8)