---
title: mergerepo(1) - Linux man page
source: "https://linux.die.net/man/1/mergerepo"
---

# mergerepo(1) - Linux man page

## Name

mergerepo - Merge multiple repositories together

## Synopsis

**mergerepo** --repo repo1 --repo repo2

## Description

**mergerepo** is a program that allows you merge multiple repositories into a single repository while referring to the remote location for all packages.

## Options

**-r --repo** <url>
: Url to a repository to be merged.

**-o --outputdir <directory>**
: Path where merged repository metadata should be written to. If not specified repository metadata will be written to 'pwd'/merged_repo/.

**-d --database**
: Generate sqlite databases of the merged repository metadata.

**-a --archlist**
: Specify a comma-separated list of architectures to use. Defaults to ALL.

**--nogroups**
: Do not merge/include groups metadata in the repository.

**--noupdateinfo**
: Do not merge/include updateinfo metadata in the repository.

## Examples

$ **mergerepo** --repo=[http://myurl.org/repo1](http://myurl.org/repo1) --repo=[http://myurl.org/repo2](http://myurl.org/repo2) -d -o /tmp/mymergedrepo

## See Also

*createrepo (8)*

## Authors

```
Seth Vidal <skvidal@fedoraproject.org>
```

## Bugs

Any bugs which are found should be emailed to the mailing list: [rpm-metadata@lists.baseurl.org](mailto:rpm-metadata@lists.baseurl.org) or filed as tickets at: [http://createrepo.baseurl.org/](http://createrepo.baseurl.org/)