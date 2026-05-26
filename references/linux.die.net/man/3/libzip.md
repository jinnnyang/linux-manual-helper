---
title: libzip(3) - Linux man page
source: "https://linux.die.net/man/3/libzip"
---

# libzip(3) - Linux man page

## Name

libzip - library for manipulating zip archives

## Library

libzip (-lzip)

## Synopsis

#include <zip.h>

## Description

**libzip** is a library for reading, creating, and modifying zip archives.

Below there are two sections listing functions: one for how to read from zip archives and one for how to create/modify them.

## Reading Zip Archives

### open archive

***[zip_open](https://linux.die.net/man/3/zip_open)** (3)*

### find files

***[zip_name_locate](https://linux.die.net/man/3/zip_name_locate)** (3)*

### read files

***[zip_fopen](https://linux.die.net/man/3/zip_fopen)** (3) **[zip_fopen_index](https://linux.die.net/man/3/zip_fopen_index)** (3) **[zip_fread](https://linux.die.net/man/3/zip_fread)** (3) **[zip_fclose](https://linux.die.net/man/3/zip_fclose)** (3)*

### close archive

***[zip_close](https://linux.die.net/man/3/zip_close)** (3)*

### miscellaneous

***[zip_stat](https://linux.die.net/man/3/zip_stat)** (3) **[zip_get_archive_comment](https://linux.die.net/man/3/zip_get_archive_comment)** (3) **[zip_get_archive_flag](https://linux.die.net/man/3/zip_get_archive_flag)** (3) **[zip_get_file_comment](https://linux.die.net/man/3/zip_get_file_comment)** (3) **[zip_get_name](https://linux.die.net/man/3/zip_get_name)** (3) **[zip_get_num_files](https://linux.die.net/man/3/zip_get_num_files)** (3)*

## Creating/Modifying Zip Archives

### create/open archive

***[zip_open](https://linux.die.net/man/3/zip_open)** (3)*

### add/change files and directories

***[zip_add](https://linux.die.net/man/3/zip_add)** (3) **[zip_add_dir](https://linux.die.net/man/3/zip_add_dir)** (3) **[zip_replace](https://linux.die.net/man/3/zip_replace)** (3) **[zip_set_file_comment](https://linux.die.net/man/3/zip_set_file_comment)** (3) **[zip_source_buffer](https://linux.die.net/man/3/zip_source_buffer)** (3) **[zip_source_file](https://linux.die.net/man/3/zip_source_file)** (3) **[zip_source_filep](https://linux.die.net/man/3/zip_source_filep)** (3) **[zip_source_function](https://linux.die.net/man/3/zip_source_function)** (3) **[zip_source_zip](https://linux.die.net/man/3/zip_source_zip)** (3) **[zip_source_free](https://linux.die.net/man/3/zip_source_free)** (3)*

### rename files

***[zip_rename](https://linux.die.net/man/3/zip_rename)** (3)*

### delete files

***[zip_delete](https://linux.die.net/man/3/zip_delete)** (3)*

### revert changes

***[zip_unchange](https://linux.die.net/man/3/zip_unchange)** (3) **[zip_unchange_all](https://linux.die.net/man/3/zip_unchange_all)** (3) **[zip_unchange_archive](https://linux.die.net/man/3/zip_unchange_archive)** (3)*

### close archive

***[zip_close](https://linux.die.net/man/3/zip_close)** (3)*

### miscellaneous

***[zip_set_archive_comment](https://linux.die.net/man/3/zip_set_archive_comment)** (3) **[zip_set_archive_flag](https://linux.die.net/man/3/zip_set_archive_flag)** (3)*

## Error Handling

***[zip_error_to_str](https://linux.die.net/man/3/zip_error_to_str)** (3) **[zip_strerror](https://linux.die.net/man/3/zip_strerror)** (3) **[zip_file_strerror](https://linux.die.net/man/3/zip_file_strerror)** (3) **[zip_error_get](https://linux.die.net/man/3/zip_error_get)** (3) **[zip_error_get_sys_type](https://linux.die.net/man/3/zip_error_get_sys_type)** (3) **[zip_errors](https://linux.die.net/man/3/zip_errors)** (3)*

## Authors

Dieter Baron <[dillo@giga.or.at](mailto:dillo@giga.or.at)> and Thomas Klausner <[tk@giga.or.at](mailto:tk@giga.or.at)>

## Referenced By

**[zip_error_clear](https://linux.die.net/man/3/zip_error_clear)** (3), **[zip_file_error_get](https://linux.die.net/man/3/zip_file_error_get)** (3), **[zip_stat_init](https://linux.die.net/man/3/zip_stat_init)** (3), **[zipcmp](https://linux.die.net/man/1/zipcmp)** (1), **[zipmerge](https://linux.die.net/man/1/zipmerge)** (1), **[ziptorrent](https://linux.die.net/man/1/ziptorrent)** (1)