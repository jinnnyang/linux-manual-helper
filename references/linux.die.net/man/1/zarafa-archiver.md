---
title: zarafa-archiver(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/zarafa-archiver"
---

# zarafa-archiver(1) - Linux man page

## Name

zarafa-archiver - Manages zarafa archives and performs the archive operation.

## Synopsis

**zarafa-archiver** [ *OPTION* ...]

## Description

This tool is used to attach or detach archives to a users store. An archive is defined as a special non-active store or a folder inside such a store.

On top of managing archives, this tool is used to perform the actual archive operation. Using the *-u* option, the archiver can be instructed to archive a single store or all stores.

## Actions

zarafa-archiver needs an action command with the appropriate options. Valid actions are:

**-l** , **--list**

: List archives for the specified user. The *-u* option is required.

**-L** , **--list-archiveusers**
: List users that have an archive attached.

**-A** , **--archive**
: Perform an archive run. If a *-u* option is provided, only the store of one user will be archived. Otherwise all stores are archived. Optionally the *--local-only* option can be set to only archive stores that exist on the server to which zarafa-archiver is connected (usualy the local server).

**-C** , **--cleanup**
: Perform an archive cleanup run. If a *-u* option is provided, only the archives of one user will be cleaned. Otherwise all stores are cleaned. Optionally the *--local-only* option can be set to only cleanup archives of users that have their primary store on the server to which zarafa-archiver is connected (usualy the local server).

**-a** *archive* , **--attach-to** *archive*
: Attach an archive to the store of the user specified with the *-u* option. If no additional options are specified, a folder will be created in the archive store, which will act as the root of the archive for the user. The foldername will be set to the username of the user. This behavior can be changed by providing the *--archive-folder* or *--no-folder* option.

**-d** *archive* , **--detach-from** *archive*
: Detach an archive from the store of the user specified with the *-u* option. zarafa-archiver will automatically determine which folder to detach. However if a user has two archives in one archive store, zarafa-archiver won't be able to tell which one needs to be detached. In this case the folder needs to be specified with the *--archive-folder* option.

**-D** *archiveno* , **--detach** *archiveno*
: Detach an archive from the store of the user specified with the *-u* option. The archive to detach is indicated by archiveno and can be obtained by running **zarafa-archiver -u** *username* **-l**

**--auto-attach**
: When no user is specified with -u, all users will have their archives attached or detached based on the LDAP/ADS settings. If a user is specified only that user's store will be processed. This option can be combined with *-A* to force an auto-attach run regardless of the *enable_auto_attach* configuration option.

## Options

The options used by actions are as follows:

**-u** *username*

: Use this parameter to specify a user on which store to perform the provided action.

**--local-only**
: If this option is passed when an archive run is started, only stores that exist on the server to which zarafa-archiver is connected will be archived.

**--archive-folder** *foldername*
: Use this option to force zarafa-archiver to create the archive folder with a different name than the username of the user for whom to attach an archive.

**--archive-server** *serverpath*
: Use this option to specify the path to the archive server. This is usefull when using the archiver in a non-multiserver setup.

**--no-folder**
: Use this option to force zarafa-archiver to create the root of the archive in the root of the archive store (IPM subtree). This way only one user store can be attached to an archive.

**-w**
: 
  By default zarafa-archiver makes an archive read-only for the user. By passing this option, the user will get read/write permissions in the attached archive.
  
  This will override the *auto_attach_writable* configuration options when auto attaching archives.

**--writable** *yes|no*
: 
  Explicitly enable or disable write permissions when (auto) attaching archives.
  
  This will override the *auto_attach_writable* configuration options when auto attaching archives.

**-c** *file*
: 
  Select an alternate config file to be used by zarafa-archiver.
  
  Default: */etc/zarafa/archiver.cfg*

## Examples

For attaching an archive:

**zarafa-archiver -u** *username* **--attach-to** *archive*

For attaching an archive with a custom archive name:

**zarafa-archiver -u** *username* **--attach-to** *archive* **--archive-name** *archivename*

For attaching an archive without an archive folder:

**zarafa-archiver -u** *username* **--attach-to** *archive* **--no-folder**

For detaching an archive:

**zarafa-archiver -u** *username* **--detach-from** *archive*

For starting an archive run:

**zarafa-archiver -A**

For starting an archive run for one user:

**zarafa-archiver -u** *username* **-A**

## Author

Written by Zarafa.

## See Also

**[zarafa-server](https://linux.die.net/man/1/zarafa-server)** (1) **[zarafa-archiver.cfg](https://linux.die.net/man/5/zarafa-archiver.cfg)** (5)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESECej43y06-FjQ4124UvBFWg&pixel=true) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQLzwL8dKciJiwDWIenM5T5OsvyK6JuBZTXy8qbluYUvKQU82pXvLab3ehA2esDTcu0Kwp6q30DQQ0bBMlf6FoH70Z9VQ)