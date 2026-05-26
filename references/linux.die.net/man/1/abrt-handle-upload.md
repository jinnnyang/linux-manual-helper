---
title: abrt-handle-upload(1) - Linux man page
source: "https://linux.die.net/man/1/abrt-handle-upload"
---

# abrt-handle-upload(1) - Linux man page

## Name

abrt-handle-upload - Unpacks and moves problem data.

## Synopsis

*abrt-handle-upload* ABRT_DIR UPLOAD_DIR FILENAME

## Description

The tool unpacks FILENAME located in UPLOAD_DIR and moves the problem data found in it to ABRT_DIR. It supports unpacking tarballs compressed by gzip, bzip2 or xz. It's called by abrtd when a new file is noticed in the upload directory configured by the *WatchCrashdumpArchiveDir* option.

## Authors

• ABRT team

## See Also

**[abrt.conf](https://linux.die.net/man/5/abrt.conf)** (5)