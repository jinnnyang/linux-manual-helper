---
title: "summain(1): gather file checksums/metadata - Linux man pagetemu"
source: "https://linux.die.net/man/1/summain"
---

# summain(1) - Linux man page

## Name

summain - gather file checksums and metadata

## Synopsis

**summain** [ **-c** = *CHECKSUM* ] [ **--checksum** = *CHECKSUM* ] [ **--config** = *FILE* ] [ **--dump-config** ] [ **--dump-memory-profile** = *METHOD* ] [ **--dump-setting-names** ] [ **--exclude** = *FIELD* ] [ **--generate-manpage** = *TEMPLATE* ] [ **-h** ] [ **--help** ] [ **--list-config-files** ] [ **--log** = *FILE* ] [ **--log-keep** = *N* ] [ **--log-level** = *LEVEL* ] [ **--log-max** = *SIZE* ] [ **--log-mode** = *MODE* ] [ **-m** ] [ **--mangle-paths** ] [ **--memory-dump-interval** = *SECONDS* ] [ **--no-default-configs** ] [ **--no-mangle-paths** ] [ **--no-relative-paths** ] [ **--output** = *FILE* ] [ **-f** = *OUTPUT-FORMAT* ] [ **--output-format** = *OUTPUT-FORMAT* ] [ **-r** ] [ **--relative-paths** ] [ **--secret** = *SECRET* ] [ **--version** ] [ *FILE* ]...

## Description

**summain** gathers metadata about files, and computes their checksums. It is intended to create a *manifest* of the files. The manifest can be used to see if something has changed: a new manifest can be created and compared with the old one with **[diff](https://linux.die.net/man/1/diff)** (1).

The manifest looks like this:

: 
  ```
  Name: foo/bar/foobar
  SHA1: 1234123413241324
  Mtime: 2010-01-01 02:08:00.127651 +0000
  Mode: 1755
  ```

The filename is URL-encoded to ensure it is purely ASCII. Mode is in octal.

Only some inode fields are included. It does not make sense to compare, for example, the access time, so that is not included.

Time stamps are given using microsecond precision, for the benefit of those filesystems that can support precise timestamps. (Should be nanosecond, but Python return timestamps as floating point, and nanosecond precision is too much for the floating point type.)

The inode and device number fields will not be reported accurately. Instead, they are normalized so that manifests are useful after the files have been restored from backups. Accurate numbers would mean everything seems to have changed. Normalized means that there will be no differences. The numbers are reported so that hard links can be checked.

Directories named on the command line will be recursed automatically.

## Options

**-c** , **--checksum** = *CHECKSUM*

: which checksums to compute: MD5, SHA1, SHA224, SHA256, SHA384, SHA512; use once per checksum type (default is SHA1)

**--config** = *FILE*
: add FILE to config files

**--dump-config**
: write out the entire current configuration

**--dump-memory-profile** = *METHOD*
: make memory profiling dumps using METHOD, which is one of: none, simple, meliae, or heapy (default: simple)

**--dump-setting-names**
: write out all names of settings and quit

**--exclude** = *FIELD*
: do not output or compute FIELD

**--generate-manpage** = *TEMPLATE*
: fill in manual page TEMPLATE

**-h** , **--help**
: show this help message and exit

**--list-config-files**
: list all possible config files

**--log** = *FILE*
: write log entries to FILE (default is to not write log files at all); use "syslog" to log to system log, or "none" to disable logging

**--log-keep** = *N*
: keep last N logs (10)

**--log-level** = *LEVEL*
: log at LEVEL, one of debug, info, warning, error, critical, fatal (default: debug)

**--log-max** = *SIZE*
: rotate logs larger than SIZE, zero for never (default: 0)

**--log-mode** = *MODE*
: set permissions of new log files to MODE (octal; default 0600)

**-m** , **--mangle-paths**
: mangle (obfuscate) paths

**--memory-dump-interval** = *SECONDS*
: make memory profiling dumps at least SECONDS apart

**--no-default-configs**
: clear list of configuration files to read

**--no-mangle-paths**
**--no-relative-paths**
**--output** = *FILE*
: write output to FILE, instead of standard output

**-f** , **--output-format** = *OUTPUT-FORMAT*
: choose output format (rfc822, csv, json)

**-r** , **--relative-paths**
: print paths relative to arguments

**--secret** = *SECRET*
: use SECRET to make mangled paths unguessable

**--version**
: show program's version number and exit

## Referenced By

**[seivots-summary](https://linux.die.net/man/1/seivots-summary)** (1) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEC9cZxwDS4frsMeUy7RN31w&pixel=true) ![https://img.kwcdn.com/product/open/04f1e29ce2064f15827e87a22be0574c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/04f1e29ce2064f15827e87a22be0574c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/ca66420c-10ac-4a1b-9817-b621a9af084b.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/ca66420c-10ac-4a1b-9817-b621a9af084b.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSmDkAoo9pmsU4SUSoX2tLtOfZ4SFO5aVrKKnWKysixjFoOLWML5aAbGdiN019iEk96ktcfzvXFxpIwM5qw0rbqildqig)