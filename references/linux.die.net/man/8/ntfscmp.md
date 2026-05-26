---
title: ntfscmp(8) - Linux man page
source: "https://linux.die.net/man/8/ntfscmp"
---

# ntfscmp(8) - Linux man page

## Name

ntfscmp - compare two NTFS filesystems and tell the differences

## Synopsis

**ntfscmp** [ *OPTIONS* ] *DEVICE1 DEVICE2*

## Description

The **ntfscmp** program makes a comparison between two NTFS filesystems from all aspects and reports all variances it finds. The filesystems can be on block devices or images files. Ntfscmp can be used for volume verification however its primary purpose was to be an efficient development tool, used to quickly locate, identify and check the correctness of the metadata changes made to NTFS.

If one is interested only in the NTFS metadata changes then it could be useful to compare the metadata images created by using the --metadata option of **[ntfsclone](https://linux.die.net/man/8/ntfsclone)** (8) to eliminate the usually uninteresting timestamp changes.

The terse output of **ntfscmp** is intentional because the provided information is enough in each case to determine the exact differences. This can be achieved, for instance, if one compares the verbose outputs of **[ntfsinfo](https://linux.die.net/man/8/ntfsinfo)** (8) for each reported inodes by the **[diff](https://linux.die.net/man/1/diff)** (1) utility.

## Options

Below is a summary of the options that **ntfscmp** accepts.

**-P** , **--no-progress-bar**
: Don't show progress bars.

**-v** , **--verbose**
: More informational output.

**-h** , **--help**
: Display help and exit.

## Exit Codes

The exit code is 0 on success, non-zero otherwise.

## Known Issues

No problem is known. If you would find otherwise then please send your report to the development team: [ntfs-3g-devel@lists.sf.net](mailto:ntfs-3g-devel@lists.sf.net)

## Author

**ntfscmp** was written by Szabolcs Szakacsits. It was ported to ntfs-3g by Erik Larsson.

## Availability

**ntfscmp** is part of the **ntfs-3g** package and is available from:  
[http://www.tuxera.com/community/](http://www.tuxera.com/community/)

The manual pages are available online at:  
http://man.linux-ntfs.org/

## See Also

**[ntfsinfo](https://linux.die.net/man/8/ntfsinfo)** (8), **[ntfscat](https://linux.die.net/man/8/ntfscat)** (8), **[diff](https://linux.die.net/man/1/diff)** (1), **[ntfsclone](https://linux.die.net/man/8/ntfsclone)** (8), **[ntfsprogs](https://linux.die.net/man/8/ntfsprogs)** (8)