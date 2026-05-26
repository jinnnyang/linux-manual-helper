---
title: nfs4_getfacl(1) - Linux man page
source: "https://linux.die.net/man/1/nfs4_getfacl"
---

# nfs4_getfacl(1) - Linux man page

## Name

nfs4_getfacl - get NFSv4 file/directory access control lists

## Synopsis

**nfs4_getfacl [-H]** *file*

## Description

**nfs4_getfacl** will display the NFSv4 Access Control List (ACL) for *file* (a file or directory), provided *file* is on a mounted NFSv4 filesystem which supports ACLs.

If the **-H** / **--more-help** flag is specified, **nfs4_getfacl** will print some information about NFSv4 ACLs and the fields used in ACEs.

The output format for an NFSv4 file ACL, e.g., is:

> ```
> A::OWNER@:rwatTnNcCy
> A::alice@nfsdomain.org:rxtncy
> A::bob@nfsdomain.org:rwadtTnNcCy
> A:g:GROUP@:rtncy
> D:g:GROUP@:waxTC
> A::EVERYONE@:rtncy
> D::EVERYONE@:waxTC
> ```

In the example output above, the user '[alice@nfsdomain.org](mailto:alice@nfsdomain.org)' has the equivalent of "read" and "execute" permissions, '[bob@nfsdomain.org](mailto:bob@nfsdomain.org)' has "read" and "write", and both 'GROUP@' and 'EVERYONE@' have "read".

Refer to the ***[nfs4_acl](https://linux.die.net/man/5/nfs4_acl)** (5)* manpage for detailed information about NFSv4 ACL terminology and syntax.

## Authors

**nfs4_getfacl** was written by people at CITI, the Center for Information Technology Integration ([http://www.citi.umich.edu](http://www.citi.umich.edu/)). This manpage was written by David Richter.

## Contact

Please send bug reports, feature requests, and comments to < *[nfsv4@linux-nfs.org](mailto:nfsv4@linux-nfs.org)* >.

## See Also

***[nfs4_setfacl](https://linux.die.net/man/1/nfs4_setfacl)** (1)* , ***[nfs4_acl](https://linux.die.net/man/5/nfs4_acl)** (5)* , *RFC3530* (NFSv4.0), NFSv4.1 Minor Version Draft.