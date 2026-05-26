---
title: "modifyrepo(1): Modify repomd repository - Linux man page"
source: "https://linux.die.net/man/1/modifyrepo"
---

# modifyrepo(1) - Linux man page

## Name

modifyrepo - Modify a repomd (xml-rpm-metadata) repository

## Synopsis

**modifyrepo** [options] <input metadata> <output repodata>

## Description

**modifyrepo** is a program that allows you to insert arbitrary metadata into a repomd (xml-based rpm metadata) repository.

## Examples

$ **modifyrepo** --mdtype=newmd metadata.xml /repository/repodata  
Wrote: /repository/repodata/metadata.xml.gz type = newmd  
location = repodata/metadata.xml.gz  
checksum = 1d7ee93db2964e7f85e07ec19b3204591da1050c  
timestamp = 1196716296.0  
open-checksum = 824d936dc7dfff029379797b311af0cc66af4115

Wrote: /repository/repodata/repomd.xml

## See Also

*createrepo (8)*

## Authors

```
Luke Macken <lmacken@redhat.com>
Seth Vidal <skvidal@fedoraproject.org>
```

## Bugs

Any bugs which are found should be emailed to the mailing list: [rpm-metadata@lists.baseurl.org](mailto:rpm-metadata@lists.baseurl.org)