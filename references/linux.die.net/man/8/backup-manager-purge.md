---
title: backup-manager-purge(8) - Linux man pagetemu
source: "https://linux.die.net/man/8/backup-manager-purge"
---

# backup-manager-purge(8) - Linux man page

## Name

backup-manager-purge - backup-manager's wrapper for outdating files

## Synopsis

backup-manager-purge [ TTL ] <options>

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEOfA7Udeqe-Uib9h-_j-mhs&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

**backup-manager-purge** is the only authorized entity that can say if an archive should be purged or not. Any tasks used by backup-manager may have to know if an archive is deprecated (eg: the purging phase of an upload method). This tool is here to fulfill that need.

Given a *time to live ( TTL )* and a list of archives, **backup-manager-purge** will return another list of archives, corresponding to the ones that are outdated by the TTL .

## Required Args

**--ttl=** *time-to-live*

: Specify the time to live (in days) for the archives. Any archive that is older than *ttl* days will be outdated.

## Optional Args

**--files-from=** file

: A file containing a list of archives to parse, one archive per line. If this option is not used, STDIN will be used for catching the files to parse.

## Return

**backup-manager-purge** will return the list of outdated files on STDOUT , one file per line.

## Error Codes

If an error occurs, it will print the error message on stderr and will exit with an error code greater than 0.

Here are the possible error codes:

bad command line (wrong arguments) : 10
internal error (should be reported as a bug) : 20

## See Also

**[backup-manager](https://linux.die.net/man/8/backup-manager)** (8) **[backup-manager-upload](https://linux.die.net/man/8/backup-manager-upload)** (8)

## Authors

Concept and design by Alexis Sukrieh and Jan Metzger.

## Pod Errors

Hey! **The above document had some coding errors, which are explained below:**

Around line 56:
: '=item' outside of any '=over'