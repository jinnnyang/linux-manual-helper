---
title: reporter-upload(1) - Linux man page
source: "https://linux.die.net/man/1/reporter-upload"
---

# reporter-upload(1) - Linux man page

## Name

reporter-upload - Uploads compressed tarball of problem directory.

## Synopsis

*reporter-upload* [-c CONFFILE]... [ -d DIR ] [ -u URL ]

## Description

The tool is used to create a compressed tarball of the problem directory and upload it to a URL. Supported protocols include FTP, FTPS, HTTP, HTTPS, SCP, SFTP, TFTP and FILE.

**Configuration file**

Configuration file contains entries in a format "Option = Value".

The options are:

*URL*
: The URL where tarball should be uploaded.

**Integration with ABRT events**

*reporter-upload* can be used as a reporter, to allow users to upload compressed tarballs of dump directiories to a configured URL. This usage can be configured in /etc/libreport/report_event.conf:
: 
  ```
  EVENT=report_Upload reporter-upload
  ```

It can be also used on the *post-create* event to upload it automatically.
: 
  ```
  EVENT=post-create reporter-upload
  ```

## Options

-d DIR

: Path to problem directory.

-c CONFFILE
: Path to configration file. When used in ABRT event system, the file contains site-wide configuration. Users can change the values via environment variables.

-u URL
: The URL where tarball should be uploaded. URL should have form protocol://[user[:pass]@]host/dir/[file.tar.gz] where protocol can be **http** (s), ftp, scp, or file. File protocol can't have user and host parts: **file.tar.gz** [1] . If URL ends with a slash, the archive name will be generated and appended to URL; otherwise, URL will be used as full file name.

## Environment Variables

Environment variables take precedence over values provided in the configuration file.

*Upload_URL*

: The URL where should be the tarball uploaded.

## Authors

• ABRT team

## Notes

1.

file.tar.gz
: file:///dir/