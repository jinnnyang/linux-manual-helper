---
title: pq2-redistribute(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/pq2-redistribute"
---

# pq2-redistribute(1) - Linux man page

## Name

pq2-redistribute - Execute the file movements as determined by pq2-ana-dist

## Synopsis

**pq2-redistribute** [-b backend] -f filemv

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESELwU1TXaE0PancEmft2p2k4&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRZJrBVgyD10cCbbSBHQ--aOJr58caBtF2apyC2JYarUpRm8B7lwZ9hFtXmlAErpAjC3GlJDEuRzPRqVuSDBKTziZQT-g) This manual page documents briefly the **pq2-redistribute** program.

**pq2-redistribute** is a script executing the file movements as determined by ***[pq2-ana-dist](https://linux.die.net/man/1/pq2-ana-dist)** (1)* using the specified backend. Currently only the XROOTD backend is supported (tag 'xrd'; default).

More details about the input file can be found in the man page ***[pq2-ana-dist](https://linux.die.net/man/1/pq2-ana-dist)** (1)* .

## Options

**-h** , **--help**
: Display help information.

**--dryrun**
: Only show the action that should be done (don't execute them).

**-b** < *backend* >
: Tag identifying the backend to be used. Currently only 'xrd' (for XROOTD) is supported.

**-f** < *filemv* >
: File with the file movement directives produced by pq2-ana-dist .

**-r** < *redirurl* >, **--redir** =< *redirurl* >
: URL of the redirector from where the files should be copied and deleted.

**-t** < *dir* >, **--tmpdir** =< *dir* >
: Directory for temporary files; default is /tmp/<username>. Thsi is used to store temporary copies of the files during transfers.

## Environment Variables

See ***setup-pq2** (1)* .

## See Also

***[pq2](https://linux.die.net/man/1/pq2)** (1)* , ***[pq2-ls](https://linux.die.net/man/1/pq2-ls)** (1)* , ***[pq2-ls-files](https://linux.die.net/man/1/pq2-ls-files)** (1)* , ***[pq2-ls-files-server](https://linux.die.net/man/1/pq2-ls-files-server)** (1)* , ***[pq2-info-server](https://linux.die.net/man/1/pq2-info-server)** (1)* , ***[pq2-ana-dist](https://linux.die.net/man/1/pq2-ana-dist)** (1)* , ***[pq2-put](https://linux.die.net/man/1/pq2-put)** (1)* , ***[pq2-verify](https://linux.die.net/man/1/pq2-verify)** (1)* , ***[pq2-rm](https://linux.die.net/man/1/pq2-rm)** (1)* , ***[pq2-cache](https://linux.die.net/man/1/pq2-cache)** (1)*

For more information on the **ROOT** system, please refer to [http://root.cern.ch](http://root.cern.ch/)

## Original Authors

Gerardo Ganis for the ROOT team.

## Copyright

This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2.1 of the License, or (at your option) any later version.

This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.

You should have received a copy of the GNU Lesser General Public License along with this library; if not, write to the Free Software Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301 USA

## Author

This manual page was originally written by Gerardo Ganis <[gerardo.ganis@cern.ch](mailto:gerardo.ganis@cern.ch)>, for ROOT version 5.