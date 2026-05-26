---
title: matchpathcon(8) - Linux man page
source: "https://linux.die.net/man/8/matchpathcon"
---

# matchpathcon(8) - Linux man page

## Name

matchpathcon - get the default SELinux security context for the specified path from the file contexts configuration.

## Synopsis

**matchpathcon [-V] [-N] [-n] [-f file_contexts_file ] [-p prefix ] filepath...**

## Description

**matchpathcon** queries the system policy and outputs the default security context associated with the filepath.

Note: Identical paths can have different security contexts, depending on the file type. (regular file, directory, link file, char file ...)

**matchpathcon** will also take the file type into consideration in determining the default security context if the file exists. If the file does not exist, no file type matching will occur.

## Options

**-n** Do not display path.

**-N** Do not use translations.

**-f file_context_file** Use alternate file_context file

**-**

**p prefix** Use prefix to speed translations

**-V** Verify file context on disk

matches defaults

## Author

This manual page was written by Dan Walsh <[dwalsh@redhat.com](mailto:dwalsh@redhat.com)>.

## See Also

***[selinux](https://linux.die.net/man/8/selinux)** (8)* , ***[matchpathcon](https://linux.die.net/man/3/matchpathcon)** (3)* ,