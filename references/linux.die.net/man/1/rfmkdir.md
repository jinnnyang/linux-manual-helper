---
title: "rfmkdir(1): make remote directories - Linux man page"
source: "https://linux.die.net/man/1/rfmkdir"
---

# rfmkdir(1) - Linux man page

## Name

rfmkdir - make remote directories

## Synopsis

**rfmkdir** [ **-m** *mode* ] [ *-p* ] *directory...*

## Description

**rfmkdir** provides an interface to the **shift** remote file I/O daemon (rfiod) for creating remote directories in mode 777 (possibly altered by ****[umask](https://linux.die.net/man/1/umask)** (1)** ). The *directory* argument is either a remote directory name of the form:

: *hostname* **:** *path*

or a local directory name (not containing the :/ character combination). Creation of a directory requires write permission in the parent directory.

## Options

The following options apply to **rfmkdir:**

**-m** *mode*
: This option allows users to specify the mode to be used for the new directories. Choices for modes can be found in ****[chmod](https://linux.die.net/man/1/chmod)** (1)** *.*

**-p**

With this option, **rfmkdir** creates **dirname** by creating all the non-existing parent directories first.

## See Also

****[mkdir](https://linux.die.net/man/1/mkdir)** (1), **[umask](https://linux.die.net/man/1/umask)** (1), **[mkdir](https://linux.die.net/man/2/mkdir)** (2), **rfiod** (1)**

## Author

**LCG Grid Deployment** Team