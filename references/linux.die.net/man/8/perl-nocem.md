---
title: perl-nocem(8) - Linux man page
source: "https://linux.die.net/man/8/perl-nocem"
---

# perl-nocem(8) - Linux man page

## Name

perl-nocem - a NoCeM-on-spool implementation for INN 2.x

## Synopsis

Add to the newsfeeds file an entry like this one:

```
nocem:!*,alt.nocem.misc,news.lists.filter\
    :Tc,Wf,Ap:/usr/local/news/bin/perl-nocem
```

Import new keys with:

```
gpg --keyring=/usr/local/news/etc/pgp/ncmring.gpg --import \
    --allow-non-selfsigned-uid
```

The nocem.ctl config file contains lines like:

```
annihilator-1@erlenstar.demon.co.uk:*
clewis@ferret:mmf,spam
```

## Files

/usr/local/news/etc/nocem.ctl

## Bugs

The Subject header is not checked for the @@NCM string and there is no check for the presence of the References header. The Newsgroups pseudo header is not checked, but this can be done in *local_want_cancel_id()* . The Hierarchies header is ignored.

## Authors

Copyright 2000 by Miquel van Smoorenburg <[miquels@cistron.nl](mailto:miquels@cistron.nl)>.

Copyright 2001 by Marco d'Itri <[md@linux.it](mailto:md@linux.it)>.