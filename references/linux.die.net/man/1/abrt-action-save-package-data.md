---
title: abrt-action-save-package-data(1) - Linux man page
source: "https://linux.die.net/man/1/abrt-action-save-package-data"
---

# abrt-action-save-package-data(1) - Linux man page

## Name

abrt-action-save-package-data - Query package database and save package and component name.

## Synopsis

*abrt-action-save-package-data* [-v] [-c CONFFILE] -d DIR

## Description

The tool reads problem directory DIR. It analyzes contents of *analyzer* , *executable* , cmdline' and *remote* elements, checks database of installed packages, and creates new elements *package* and *component* .

This data is usually necessary if the problem will be reported to a bug tracking database.

**Integration with ABRT events**

This tool can be used as an ABRT reporter. Example fragment for /etc/libreport/report_event.conf:
: 
  ```
  # Determine in which package/component the crash happened (if not yet done):
  EVENT=post-create component=
          abrt-action-save-package-data
  ```

## Options

-v, --verbose

: Be verbose

-c CONFFILE
: Path to configuration file.

-d DIR
: Path to problem directory.

## See Also

**abrt_event.conf** (5), **[abrt-action-save-package-data.conf](https://linux.die.net/man/5/abrt-action-save-package-data.conf)** (5)

## Authors

• ABRT team