---
title: rdup(8) - Linux man page
source: "https://linux.die.net/man/8/rdup"
---

# rdup(8) - Linux man page

## Name

rdup - generate a file list suitable for making backups

## Synopsis

**rdup** [ *-N* timestamp ] [ *OPTIONS* ] *FILELIST DIRS/FILES* ...

## Description

# 无法访问此网站

**googleads.g.doubleclick.net** 意外终止了连接。

请试试以下办法：

- 检查网络连接
- [检查代理服务器和防火墙](https://linux.die.net/man/8/rdup#buttons)

ERR_CONNECTION_CLOSED  重新加载   详情  请检查您的互联网连接是否正常 请检查所有网线是否都已连好，然后重新启动您可能正在使用的任何路由器、调制解调器或其他网络设备。  在防火墙或防病毒设置部分设为允许 Chrome 访问网络。 如果它已在可访问网络的程序列表中，请尝试将它从该列表中移除，然后重新添加到其中。  如果您使用代理服务器… 依次前往 Chrome 菜单 >“设置”>“系统”>“打开您计算机的代理设置”>“网络和 Internet”>“代理”，然后取消选择“自动检测设置”。   **googleads.g.doubleclick.net** 意外终止了连接。 ![](data:image/png;base64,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) ![](data:image/png;base64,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) **rdup** is a utility inspired by rsync and the plan9 way of doing backups. **rdup** itself does not backup anything. It only prints a list of files that are changed, or all files in case of a null dump. It also handles files that are removed, allowing for correct incremental backups. All paths printed are absolute. See ***[rdup-backups](https://linux.die.net/man/8/rdup-backups)** (8)* for a nice introduction.

The *FILELIST* is a internal list **rdup** writes to, to keep track of which files are in a backup. If you don't want this (i.e. make a full backup), use */dev/null* here. This file is needed to calculate which files are to removed from a backup.

The *DIRS/FILES* can be specified multiple times. These are the directories and files you want to backup.

If the *-N timestamp* option is not given, all paths founds are printed. Only when a *-N timestamp* file is given, times can be compared and an incremental output can be generated.

**rdup** prints a filelist to standard output. Subsequent programs in a pipe line can be used to actually implement to backup scheme. If FILELIST is empty or non existant all files in DIR are dumped. This is the same as a null dump. After a run a new FILELIST is written. No warning is given when FILELIST is an existing file, it just gets overwritten by **rdup** . New runs will print out only those files that have actually changed or are removed since the last run, thereby making incremental backups possible.

Files are checked for changes by comparing the m_time (modification time), if this time is NEWER than the m_time of FILELIST the pathname is printed to standard output. When files are removed they are also printed to standard output, but they are prefixed with a '-'. See **FORMAT** below. The default format **rdup** uses is: "%p%T %b %m %u %g %l %s %n\n"

Note, that **rdup** also supports hashing of files, this makes it possible to check the local hash with the hash of the backed up file.

All errors are written to standard error. If the directory or file does not exist, they are skipped and a warning is emitted.

The general idea is to be very unix like and create a bunch of simple programs which each do a their specific thing very well. With **rdup** and a small shell script (50 lines) one can implement encrypted and compressed backups.

## Backup Policy

As **rdup** doesn't backup anything, the backup policy; what you backup, how you backup, how often and how you restore; is all left to the scripts. See the Section **UTILITIES** for a run down on what **rdup** 's backup policy is.

## Options

**-F format**
: Specify a printf-style format to use. See **FORMAT** below.

**-N timestamp**
: use the m_time of file **timestamp** as the timestamp to decide what to include in the incremental backup list. If **timestamp** does not exist of full dump is performed. **rdup** will create/touch **timestamp** after it has printed the file list. This means if something goes wrong, you still have the original timestamp.

**-E file**
: 
  The file named 'file' contains a list of extended POSIX regular expressions, one per line, that **rdup** will use to *exclude* names. A '#' at the start of the line can be used to signal a comment. Empty lines are discarded. The *-0* option also affects the format of this file.
  
  If a directory is excluded, **rdup** won't descend in that directory, so all files in that directory are also excluded.
  
  The directories leading up to the directory to be backed up cannot be excluded. If you use a command line like:
  
  > rdup /dev/null /home/miekg/bin

> The directories '/home', '/home/miekg', '/home/miekg/bin' are always printed.
> 
> If you want to exclude the file '/home/miekg/blaat' you need to add the following regular expression: '/home/miekg/blaat'.
> 
> If you want to exclude all .mozilla/cache directories of all users you can use '/home/.*/.mozilla/cache/.*'. This doesn't exclude the directory itself.
> 
> Note that **rdup** does not print directories with a trailing slash.

**-V**
: Print rdup's version.

**-h**
: Give an overview of the options.

**-n**
: Don't honor .nobackup files. Normally if such files are found the directory is not printed to standard output, now it is.

**-a**
: 
  Read the uid and gid information from the file's extended user attributes: 'r_uid' and 'r_gid'. This option only works if **rdup** was built with xattr support. Currently this is supported and tested on Linux and Solaris 10.
  
  This option is usefull when restoring a remote backup. Normally these backups are transferred by a non-root user. This user will not be able to correctly set all uid/gid information. As a workaround rdup's utilities will set the extended attributes for the file to store the original uid/gid. With this option **rdup** will re-insert these original uid/gid in its output.

**-c**
: 
  Print the files' contents to standard output. This sets the FORMAT string to: "%p%T %b %u %g %l %s\n%n%C";
  
  Note this creates a race condition: if a file changes in size after rdup has crawled it and before it has been sent to the remote server, the backup will fail. **rdup** will check for file size changes, but this doesn't remove the race condition.
  
  This option is used when streaming your backup to a remote machine. Note that the remote machine must have **rdup** installed.

**-r**
: Only print removed files; entries that start with a '-'. This option unsets -m.

**-m**
: Only print modified/new files; entries that start with a '+'. This option unsets -r.

**-l**
: Local backups, do not check for file size changes.

**-v**
: Be more verbose. When used once, processed .nobackup files will be printed to standard error. When used twice each path will also be printed to standard error. This is usefull in case of a remote backup ( *-c* ) where the normal output is not seen.

**-s size**
: Only output files smaller then **size** bytes. This can be used to limit the amount of data to be transferred when doing a remote backup. This option *only* applies to files and symbolic links, *not* to directories.

**-0**
: Delimit **filelist** with NULL's instead of a newline. Use '\0' in the **format** string to change **rdup** 's output.

**-x**
: Stay on the local filesystem.

## Backups

With:

> rm -f timestamp && rdup -N timestamp LIST DIR

All full-dump filelist is printed to standard output. And with:

> rdup -N timestamp LIST DIR

An incremental dump filelist is printed. The file *timestamp* is used to save the exact time of rdup's run. The file *LIST* is used to calculate the correct incremental dump list, this is needed for files that are removed, or have a different type.

## Format

The default format **rdup** uses is: "%p%T %b %u %g %l %s %n\n"

The following escape sequences are understood by **rdup** :

'p': '+' if file is new/modified, '-' if removed  
'b': permission bits from ***[lstat](https://linux.die.net/man/2/lstat)** (2)*  
'm;: the file mode bits, st_mode from ***[lstat](https://linux.die.net/man/2/lstat)** (2)*  
'u': uid  
'g': gid  
'l': path name length  
's': file size (zero if directory)  
'n': path  
't': time of modification (seconds from epoch)  
'H': the SHA1 hash of the file, all "0" for directories and  
symlinks  
'T': file type: -, l or d (normail file, symlink or directory)  
'C': the content of the file/link (none for directories)

To delimit the outout of **rdup** with NULLs you can use '\0' in the format string.

## Filelist

**rdup** write the FILELIST in the following format:

> MODE PATH_SIZE PATH

Where MODE is the st_mode from ***[stat](https://linux.die.net/man/2/stat)** (2)* , PATH_SIZE is the length of PATH. Where PATH is the path of the file. A typical example is:

> 33216 8 bin/rdup

## Output Format

The default output generated by **rdup** is formatted like:

> +|-TYPE BITS UID GID PATH_SIZE FILE_SIZE PATH

Where:

**o +|-**
: plus or minus, indicating whether PATH should added or removed.

the type of the see %T in **FORMAT** .
**o BITS**
: the permission of the file, this is a subset of the st_mode from ***[lstat](https://linux.die.net/man/2/lstat)** (2)* .

**o UID**
: the numerical user id of PATH. Note that if the first character of the line is '-' (i.e. remove) the UID will be zero.

**o GID**
: the numerical group id of PATH. Note that if the first character of the line is '-' (i.e. remove) the GID will be zero.

**o PATH_SIZE**
: the size of PATH. Normally this is not needed, but when PATH contains spaces this can come in handy.

**o FILE_SIZE**
: the size of file pointed to by PATH. Note that if the first character of the line is '-' (.ie. remove) the SIZE will be zero. For directories this size will always be zero.

**o PATH**
: the pathname

A typical example look like this: +- 755 1000 1000 8 11288 bin/rdup

This example tells us, that it should be backed up, it has a user id and group id of 1000, the length of the path is 8 bytes, the size of the file it 11288 and it has "bin/rdup" as a path.

Directories are always printed, as the modification time of directories is not compared.

## OUTPUT FORMAT WITH -c

The output generated by **rdup -c** is formatted like:

> +|-TYPE BITS UID GID PATH_SIZE FILE_SIZE\n  
> PATH FILE_CONTENTS

This makes it possible possible for a remote shell script to receive the actual file and make a backup.

All field are identical as described in **OUTPUT FORMAT** , but there is one extra field and the following cavaets.

**o FILE_CONTENTS**
: The entire file is concatenated to standard output.

### Cavaets

The output when using the -c is changed as follows, for:

**o directories:**
: 
  the FILE_SIZE is zero and no content is printed. Thus:
  
  > +d 755 1000 1000 11 0\n  
  > **/home/miekg**

**o regular files:**
: 
  the FILE_SIZE is used as-is and the entire file contents is printed to standard output. Thus:
  
  > +- 644 1000 1000 32 6\n  
  > **/home/miekg/svn/rdup/trunk/aaa/a** *hello*

Where **aaa/a** is a regular file containing the word 'hello\n'

**o symbolic links:**
: 
  the FILE_SIZE is set to the size of the target name and instead of printing the file contents the target name is printed. Thus:
  
  > +l 777 1000 1000 34 1\n  
  > **/home/miekg/svn/rdup/trunk/aaa/def** *b*

Where **aaa/def** is a symbolic link that points to 'b'

## Utilities

Various perl scripts are included with rdup. Linked together these script actually implement the backup scheme.

The more important scripts are:

**rdup-mirror**
: the main backup script that implements a mirroring backup. It also used for remote backups (with the -c switch).

**rdup-snap**
: Create a (hard link) snapshot. Hard links saves space so you can keep a very long record of previous backups. This is wrapper around 'rdup-snap' and 'rdup'. Also supports the -c switch.

**rdup-gzip**
: acts as a compression filter.

**rdup-crypt**
: acts as a encryption filter.

**rdup-dump**
: a wrapper script around 'rdup-mirror' and 'rdup' that creates a backup.

**rdup-snapshot**
: a wrapper script around 'rdup-snap' and 'rdup' that creates a hardlinked backup.

**rdup-restore**
: a wrapper scripts around 'rdup', 'rdup-mirror' to ease restoring.

## Examples

### Backups

**rdup-dump** is a wrapper which implements these (and more) pipelines:

### full dump of /home

rdup /tmp/HOMELIST ~ | rdup-mirror -b /vol/backup

### full gzipped dump of /home

rdup -c /tmp/HOMELIST ~ | rdup-gzip | rdup-mirror

-

c -b /vol/backup

### full remote dump of /home

rdup -c /tmp/HOMELIST ~ | ssh -C

miekg@example.com rdup-mirror -c -b /vol/backup

The *-C* compresses the stream.

### full encrypted remote dump of /home

rdup -c /tmp/HOMELIST ~ | rdup-crypt KEYFILE | ssh miekg@example.com rdup-mirror -c -b /vol/backup

### full encrypted, gzipped remote dump of /home

rdup -c /tmp/HOMELIST ~ | rdup-crypt KEYFILE | rdup-gzip | ssh miekg@example.com rdup-mirror -c -b /vol/backup

### Restores

**rdup-restore** is a wrapper which implements these (and more) pipelines:

### restore of /home to /tmp/restore

rdup /dev/null /vol/backup/HOST/200604/home | rdup-mirror

-

r -b /tmp/restore

## Usefull External Tools

As **rdup** only prints names it depends on external tools and scripts to make it really usefull. Luckily there are lots of those:

**o cstream**
: a tool the implement bandwidth shaping (for remote backups).

**o dirsplit**
: split a directory into DVD sized volumes for easy burning.

## Exit Codes

**rdup** return a zero exit code on success, otherwise 1 is returned.

## Files

**rdup** uses '/etc/rdup' as directory where the timestamp and filelist files are put, but this is completely overrideable by the user.

## Author

Written by Miek Gieben.

## Reporting Bugs

Report bugs to <[miek@miek.nl](mailto:miek@miek.nl)>.

## Bugs

See the -c flag for explanation about a small race condition when doing remote dumps.

Hard links are handled as normal files.

## See Also

***[rdup-mirror](https://linux.die.net/man/8/rdup-mirror)** (8)* , ***[rdup-dump](https://linux.die.net/man/8/rdup-dump)** (8)* , ***[rdup-snap](https://linux.die.net/man/8/rdup-snap)** (8)* and ***[rdup-restore](https://linux.die.net/man/8/rdup-restore)** (8)* . See ***[rdup-backups](https://linux.die.net/man/8/rdup-backups)** (8)* for an introduction into creating backups. See ***[regex](https://linux.die.net/man/7/regex)** (7)* for an intro to regular expressions.

## Copyright

Copyright © 2005-2007 Miek Gieben. This is free software. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.

Licensed under the GPL. See the file LICENSE in the source distribution of rdup.

## Referenced By

**[rdup-cp](https://linux.die.net/man/8/rdup-cp)** (8), **[rdup-simple](https://linux.die.net/man/8/rdup-simple)** (8), **[rdup-snapshot](https://linux.die.net/man/8/rdup-snapshot)** (8)