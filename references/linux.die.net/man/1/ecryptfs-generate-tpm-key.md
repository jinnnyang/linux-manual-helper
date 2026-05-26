---
title: ecryptfs-generate-tpm-key(1) - Linux man page
source: "https://linux.die.net/man/1/ecryptfs-generate-tpm-key"
---

# ecryptfs-generate-tpm-key(1) - Linux man page

## Name

ecryptfs-generate-tpm-key - generate an eCryptfs key for TPM hardware.

## Synopsis

**ecryptfs-generate-tpm-key -p PCR** [-p PCR]...

## Description

**ecryptfs-generate-tpm-key** is a utility to generate a sealing (storage) key bound to a specified set of PCRs values in the current TPM's PCR's.

## Example

ecryptfs-generate-tpm-key -p 0 -p 2 -p 3

## See Also

**[ecryptfs](https://linux.die.net/man/7/ecryptfs)** (7)

*/usr/share/doc/ecryptfs-utils/ecryptfs-faq.html*
[http://launchpad.net/ecryptfs/](http://launchpad.net/ecryptfs/)

## Author

This manpage was written by Dustin Kirkland <[kirkland@canonical.com](mailto:kirkland@canonical.com)> for Ubuntu systems (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.

On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.