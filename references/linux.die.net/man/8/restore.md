---
title: restore(8) - Linux man page
source: "https://linux.die.net/man/8/restore"
---

# restore(8) - Linux man page

## Name

restore - restore files or file systems from backups made with dump

## Synopsis

# 无法访问此网站

**googleads.g.doubleclick.net** 意外终止了连接。

请试试以下办法：

- 检查网络连接
- [检查代理服务器和防火墙](https://linux.die.net/man/8/restore#buttons)

ERR_CONNECTION_CLOSED  重新加载   详情  请检查您的互联网连接是否正常 请检查所有网线是否都已连好，然后重新启动您可能正在使用的任何路由器、调制解调器或其他网络设备。  在防火墙或防病毒设置部分设为允许 Chrome 访问网络。 如果它已在可访问网络的程序列表中，请尝试将它从该列表中移除，然后重新添加到其中。  如果您使用代理服务器… 依次前往 Chrome 菜单 >“设置”>“系统”>“打开您计算机的代理设置”>“网络和 Internet”>“代理”，然后取消选择“自动检测设置”。   **googleads.g.doubleclick.net** 意外终止了连接。 ![](data:image/png;base64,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) ![](data:image/png;base64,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) **restore -C** [ **-cdHklMvVy** ] [ **-b *blocksize*** ] [ **-D *filesystem*** ] [ **-f *file*** ] [ **-F *script*** ] [ **-L *limit*** ] [ **-s *fileno*** ] [ **-T *directory*** ]

**restore -i** [ **-acdhHklmMNouvVy** ] [ **-A *file*** ] [ **-b *blocksize*** ] [ **-f *file*** ] [ **-F *script*** ] [ **-Q *file*** ] [ **-s *fileno*** ] [ **-T *directory*** ]

**restore -P** *file* [ **-acdhHklmMNuvVy** ] [ **-b *blocksize*** ] [ **-f *file*** ] [ **-F *script*** ] [ **-s *fileno*** ] [ **-T *directory*** ] [ **-X *filelist*** ] [ *file ...* ]

**restore -R** [ **-cdHklMNuvVy** ] [ **-b *blocksize*** ] [ **-f *file*** ] [ **-F *script*** ] [ **-s *fileno*** ] [ **-T *directory*** ]

**restore -r** [ **-cdHklMNuvVy** ] [ **-b *blocksize*** ] [ **-f *file*** ] [ **-F *script*** ] [ **-s *fileno*** ] [ **-T *directory*** ]

**restore -t** [ **-cdhHklMNuvVy** ] [ **-A *file*** ] [ **-b *blocksize*** ] [ **-f *file*** ] [ **-F *script*** ] [ **-Q *file*** ] [ **-s *fileno*** ] [ **-T *directory*** ] [ **-X *filelist*** ] [ *file ...* ]

**restore -x** [ **-adchHklmMNouvVy** ] [ **-A *file*** ] [ **-b *blocksize*** ] [ **-f *file*** ] [ **-F *script*** ] [ **-Q *file*** ] [ **-s *fileno*** ] [ **-T *directory*** ] [ **-X *filelist*** ] [ *file ...* ]

## Description

The **restore** command performs the inverse function of ***[dump](https://linux.die.net/man/8/dump)** (8)* . A full backup of a file system may be restored and subsequent incremental backups layered on top of it. Single files and directory subtrees may be restored from full or partial backups. **Restore** works across a network; to do this see the **-f** flag described below. Other arguments to the command are file or directory names specifying the files that are to be restored. Unless the **-h** flag is specified (see below), the appearance of a directory name refers to the files and (recursively) subdirectories of that directory.

Exactly one of the following flags is required:

**-C**
: This mode allows comparison of files from a dump. **Restore** reads the backup and compares its contents with files present on the disk. It first changes its working directory to the root of the filesystem that was dumped and compares the tape with the files in its new current directory. See also the **-L** flag described below.

**-i**
: This mode allows interactive restoration of files from a dump. After reading in the directory information from the dump, **restore** provides a shell like interface that allows the user to move around the directory tree selecting files to be extracted. The available commands are given below; for those commands that require an argument, the default is the current directory.

**add [ *arg* ]**
: The current directory or specified argument is added to the list of files to be extracted. If a directory is specified, then it and all its descendents are added to the extraction list (unless the **-h** flag is specified on the command line). Files that are on the extraction list are prepended with a '*' when they are listed by **ls** .

**cd** *arg*
: Change the current working directory to the specified argument.

**delete [ *arg* ]**
: The current directory or specified argument is deleted from the list of files to be extracted. If a directory is specified, then it and all its descendents are deleted from the extraction list (unless the **-h** flag is specified on the command line). The most expedient way to extract most of the files from a directory is to add the directory to the extraction list and then delete those files that are not needed.

**extract**
: All files on the extraction list are extracted from the dump. **Restore** will ask which volume the user wishes to mount. The fastest way to extract a f ew files is to start with the last volume and work towards the first volume.

**help**
: List a summary of the available commands.

**ls [ *arg* ]**
: List the current or specified directory. Entries that are directories are appended with a '/'. Entries that have been marked for extraction are prepended with a '*'. If the verbose flag is set, the inode number of each entry is also listed.

**pwd**
: Print the full pathname of the current working directory.

**quit**
: **Restore** immediately exits, even if the extraction list is not empty.

**setmodes**
: All directories that have been added to the extraction list have their owner, modes, and times set; nothing is extracted from the dump. This is useful for cleaning up after a **restore** has been prematurely aborted.

**verbose**
: The sense of the **-v** flag is toggled. When set, the verbose flag causes the **ls** command to list the inode numbers of all entries. It also causes **restore** to print out information about each file as it is extracted.

**-P** *file*
: **Restore** creates a new Quick File Access file *file* from an existing dump file without restoring its contents.

**-R**
: **Restore** requests a particular tape of a multi-volume set on which to restart a full restore (see the **-r** flag below). This is useful if the restore has been interrupted.

**-r**
: Restore (rebuild) a file system. The target file system should be made pristine with ***[mke2fs](https://linux.die.net/man/8/mke2fs)** (8)* , mounted, and the user **cd** 'd into the pristine file system before starting the restoration of the initial level 0 backup. If the level 0 restores successfully, the **-r** flag may be used to restore any necessary incremental backups on top of the level 0. The **-r** flag precludes an interactive file extraction and can be detrimental to one's health (not to mention the disk) if not used carefully. An example:

**mke2fs /dev/sda1**
**mount /dev/sda1 /mnt**
**cd /mnt**
**restore rf /dev/st0**
Note that
: **restore** leaves a file *restoresymtable* in the root directory to pass information between incremental restore passes. This file should be removed when the last incremental has been restored.

**Restore** ,
: in conjunction with ***[mke2fs](https://linux.die.net/man/8/mke2fs)** (8)* and ***[dump](https://linux.die.net/man/8/dump)** (8)* , may be used to modify file system parameters such as size or block size.

**-t**
: The names of the specified files are listed if they occur on the backup. If no file argument is given, the root directory is listed, which results in the entire content of the backup being listed, unless the **-h** flag has been specified. Note that the **-t** flag replaces the function of the old ***dumpdir** (8)* program. See also the **-X** option below.

**-x**
: The named files are read from the given media. If a named file matches a directory whose contents are on the backup and the **-h** flag is not specified, the directory is recursively extracted. The owner, modification time, and mode are restored (if possible). If no file argument is given, the root directory is extracted, which results in the entire content of the backup being extracted, unless the **-h** flag has been specified. See also the **-X** option below.

## Options

The following additional options may be specified:

**-a**
: In **-i** or **-x** mode, **restore** does ask the user for the volume number on which the files to be extracted are supposed to be (in order to minimise the time by reading only the interesting volumes). The **-a** option disables this behaviour and reads all the volumes starting with 1. This option is useful when the operator does not know on which volume the files to be extracted are and/or when he prefers the longer unattended mode rather than the shorter interactive mode.

**-A** *archive_file*
: Read the table of contents from *archive_file* instead of the media. This option can be used in combination with the **-t** , **-i** , or **-x** options, making it possible to check whether files are on the media without having to mount the media.

**-b** *blocksize*
: The number of kilobytes per dump record. If the **-b** option is not specified, **restore** tries to determine the media block size dynamically.

**-c**
: Normally, **restore** will try to determine dynamically whether the dump was made from an old (pre-4.4) or new format file system. The **-c** flag disables this check, and only allows reading a dump in the old format.

**-d**
: The **-d** (debug) flag causes **restore** to print debug information.

**-D** *filesystem*
: The **-D** flag allows the user to specify the filesystem name when using **restore** with the **-C** option to check the backup.

**-f** *file*
: Read the backup from *file* ; *file* may be a special device file like */dev/st0* (a tape drive), */dev/sda1* (a disk drive), an ordinary file, or *-* (the standard input). If the name of the file is of the form *host:file* or *user@host:file* , **restore** reads from the named file on the remote host using ***[rmt](https://linux.die.net/man/8/rmt)** (8)* .

**-F** *script*
: Run script at the beginning of each tape. The device name and the current volume number are passed on the command line. The script must return 0 if **restore** should continue without asking the user to change the tape, 1 if **restore** should continue but ask the user to change the tape. Any other exit code will cause **restore** to abort. For security reasons, **restore** reverts back to the real user ID and the real group ID before running the script.

**-h**
: Extract the actual directory, rather than the files that it references. This prevents hierarchical restoration of complete subtrees from the dump.

**-H** *hash_size*
: Use a hashtable having the specified number of entries for storing the directories entries instead of a linked list. This hashtable will considerably speed up inode lookups (visible especially in interactive mode when adding/removing files from the restore list), but at the price of much more memory usage. The default value is 1, meaning no hashtable is used.

**-k**
: Use Kerberos authentication when contacting the remote tape server. (Only available if this options was enabled when **restore** was compiled.)

**-l**
: When doing remote restores, assume the remote file is a regular file (instead of a tape device). If you're restoring a remote compressed file, you will need to specify this option or **restore** will fail to access it correctly.

**-L** *limit*
: The **-L** flag allows the user to specify a maximal number of miscompares when using **restore** with the **-C** option to check the backup. If this limit is reached, **restore** will abort with an error message. A value of 0 (the default value) disables the check.

**-m**
: Extract by inode numbers rather than by file name. This is useful if only a few files are being extracted, and one wants to avoid regenerating the complete pathname to the file.

**-M**
: Enables the multi-volume feature (for reading dumps made using the **-M** option of dump). The name specified with **-f** is treated as a prefix and **restore** tries to read in sequence from *<prefix>001,* <prefix>002 etc.

**-N**
: The **-N** flag causes **restore** to perform a full execution as requested by one of **-i** , **-R** , **-r** , **t** or **x** command without actually writing any file on disk.

**-o**
: The **-o** flag causes **restore** to automatically restore the current directory permissions without asking the operator whether to do so in one of **-i** or **-x** modes.

**-Q** *file*
: Use the file *file* in order to read tape position as stored using the dump Quick File Access mode, in one of **-i** , **-x** or **-t** mode.

It is recommended to set up the st driver to return logical tape positions
: rather than physical before calling **dump/restore** with parameter **-Q** . Since not all tape devices support physical tape positions those tape devices return an error during **dump/restore** when the st driver is set to the default physical setting. Please see the ***[st](https://linux.die.net/man/4/st)** (4)* man page, option **MTSETDRVBUFFER** , or the *****[mt](https://linux.die.net/man/1/mt)** (1)*** man page, on how to set the driver to return logical tape positions.

Before calling
: **restore** with parameter **-Q** , always make sure the st driver is set to return the same type of tape position used during the call to **dump** . Otherwise **restore** may be confused.

This option can be used when restoring from local or remote tapes (see above)
: or from local or remote files.

**-s** *fileno*
: Read from the specified *fileno* on a multi-file tape. File numbering starts at 1.

**-T** *directory*
: The **-T** flag allows the user to specify a directory to use for the storage of temporary files. The default value is */tmp* . This flag is most useful when restoring files after having booted from a floppy. There might be little or no space on the floppy filesystem, but another source of space might exist.

**-u**
: When creating certain types of files, **restore** may generate a warning diagnostic if they already exist in the target directory. To prevent this, the **-u** (unlink) flag causes **restore** to remove old entries before attempting to create new ones.

**-v**
: Normally **restore** does its work silently. The **-v** (verbose) flag causes it to type the name of each file it treats preceded by its file type.

**-V**
: Enables reading multi-volume non-tape mediums like CDROMs.

**-X** *filelist*
: Read list of files to be listed or extracted from the text file *filelist* in addition to those specified on the command line. This can be used in conjunction with the **-t** or **-x** commands. The file *filelist* should contain file names separated by newlines. *filelist* may be an ordinary file or *-* (the standard input).

**-y**
: Do not ask the user whether to abort the restore in the event of an error. Always try to skip over the bad **block** (s) and continue.

(The 4.3BSD option syntax is implemented for backward compatibility but is not documented here.)

## Diagnostics

Complains if it gets a read error. If **y** has been specified, or the user responds **y** , **restore** will attempt to continue the restore.

If a backup was made using more than one tape volume, **restore** will notify the user when it is time to mount the next volume. If the **-x** or **-i** flag has been specified, **restore** will also ask which volume the user wishes to mount. The fastest way to extract a few files is to start with the last volume, and work towards the first volume.

There are numerous consistency checks that can be listed by **restore** . Most checks are self-explanatory or can 'never happen'. Common errors are given below:

*Converting* to new file system format
: A dump tape created from the old file system has been loaded. It is automatically converted to the new file system format.

*<filename>:* not found on tape
: The specified file name was listed in the tape directory, but was not found on the tape. This is caused by tape read errors while looking for the file, and from using a dump tape created on an active file system.

*expected* next file <inumber>, got <inumber>
: A file that was not listed in the directory showed up. This can occur when using a dump created on an active file system.

*Incremental* dump too low
: When doing an incremental restore, a dump that was written before the previous incremental dump, or that has too low an incremental level has been loaded.

*Incremental* dump too high
: When doing an incremental restore, a dump that does not begin its coverage where the previous incremental dump left off, or that has too high an incremental level has been loaded.

*Tape* read error while restoring <filename>
*Tape* read error while skipping over inode <inumber>
*Tape* read error while trying to resynchronize
: A tape (or other media) read error has occurred. If a file name is specified, its contents are probably partially wrong. If an inode is being skipped or the tape is trying to resynchronize, no extracted files have been corrupted, though files may not be found on the tape.

*resync* restore, skipped <num> blocks
: After a dump read error, **restore** may have to resynchronize itself. This message lists the number of blocks that were skipped over.

## Exit Status

**Restore** exits with zero status on success. Tape errors are indicated with an exit code of 1.

When doing a comparison of files from a dump, an exit code of 2 indicates that some files were modified or deleted since the dump was made.

## Environment

If the following environment variable exists it will be utilized by **restore** :

**TAPE**
: If no **-f** option was specified, **restore** will use the device specified via **TAPE** as the dump device. **TAPE** may be of the form *tapename* , *host:tapename* or *user@host:tapename* .

**TMPDIR**
: The directory given in **TMPDIR** will be used instead of */tmp* to store temporary files.

**RMT**
: The environment variable **RMT** will be used to determine the pathname of the remote ***[rmt](https://linux.die.net/man/8/rmt)** (8)* program.

**RSH**
: **Restore** uses the contents of this variable to determine the name of the remote shell command to use when doing a network restore (rsh, ssh etc.). If this variable is not set, ***[rcmd](https://linux.die.net/man/3/rcmd)** (3)* will be used, but only root will be able to do a network restore.

## Files

*/dev/st0*
: the default tape drive

*/tmp/rstdir**
: file containing directories on the tape

*/tmp/rstmode**
: 
  owner, mode, and time stamps for directories *.*
  
  - information passed between incremental restores
  
  ## See Also
  
  ***[dump](https://linux.die.net/man/8/dump)** (8)* , ***[mount](https://linux.die.net/man/8/mount)** (8)* , ***[mke2fs](https://linux.die.net/man/8/mke2fs)** (8)* , ***[rmt](https://linux.die.net/man/8/rmt)** (8)*
  
  ## Bugs
  
  **Restore** can get confused when doing incremental restores from dumps that were made on active file systems.
  
  A level 0 dump must be done after a full restore. Because **restore** runs in user code, it has no control over inode allocation; thus a full dump must be done to get a new set of directories reflecting the new inode numbering, even though the content of the files is unchanged.
  
  The temporary files */tmp/rstdir** and */tmp/rstmode** are generated with a unique name based on the date of the dump and the process ID (see ***[mktemp](https://linux.die.net/man/3/mktemp)** (3)* **),** except when **-r** or **-R** is used. Because **-R** allows you to restart a **-r** operation that may have been interrupted, the temporary files should be the same across different processes. In all other cases, the files are unique because it is possible to have two different dumps started at the same time, and separate operations shouldn't conflict with each other.
  
  To do a network restore, you have to run **restore** as root or use a remote shell replacement (see **RSH** variable). This is due to the previous security history of **dump** and **restore** . ( **restore** is written to be setuid root, but we are not certain all bugs are gone from the code - run setuid at your own risk.)
  
  At the end of restores in **-i** or **-x** modes (unless **-o** option is in use), **restore** will ask the operator whether to set the permissions on the current directory. If the operator confirms this action, the permissions on the directory from where **restore** was launched will be replaced by the permissions on the dumped root inode. Although this behaviour is not really a bug, it has proven itself to be confusing for many users, so it is recommended to answer 'no', unless you're performing a full restore and you do want to restore the permissions on '/'.
  
  It should be underlined that because it runs in user code, **restore** , when run with the **-C** option, sees the files as the kernel presents them, whereas **dump** sees all the files on a given filesystem. In particular, this can cause some confusion when comparing a dumped filesystem a part of which is hidden by a filesystem mounted on top of it.
  
  ## Author
  
  The **dump/restore** backup suite was ported to Linux's Second Extended File System by Remy Card <[card@Linux.EU.Org](mailto:card@linux.eu.org)>. He maintained the initial versions of **dump** (up and including 0.4b4, released in January 1997).
  
  Starting with 0.4b5, the new maintainer is Stelian Pop <[stelian@popies.net](mailto:stelian@popies.net)>.
  
  ## Availability
  
  The **dump/restore** backup suite is available from <[http://dump.sourceforge.net](http://dump.sourceforge.net)>
  
  ## History
  
  The **restore** command appeared in 4.2BSD.
  
  ## Referenced By
  
  **[amfetchdump](https://linux.die.net/man/8/amfetchdump)** (8), **[amrestore](https://linux.die.net/man/8/amrestore)** (8)