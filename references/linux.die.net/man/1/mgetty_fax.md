---
title: mgetty_fax(1) - Linux man page
source: "https://linux.die.net/man/1/mgetty_fax"
---

# mgetty_fax(1) - Linux man page

## Name

fax - fax sending and receiving with mgetty+sendfax

## Synopsis

**faxspool** [options] phone-number file

**faxrm** job-id

**faxq** [options]

**faxrunq** [options]

**faxrunqd** [options]

**sendfax** [options] phone-number file

**mgetty** [options] tty

**pbm2g3** [options] [pbm-file]

**g32pbm** [options] [pbm-file]

**g3cat** [options] [ **g3-file** (s)]

## Description

This manpage very briefly describes every program from the mgetty+sendfax fax/modem software suite. For details, see the manpages for each program.

*faxspool* is used to queue jobs for later transmission by fax. *faxspool* accepts different input formats, converts them into the proper format required by *sendfax* and places the jobs into the outgoing spool directory.

*faxq* displays the current FAX work queue.

*faxrm* removes one or more jobs from the current fax work queue. You have to specify the job id (returned by faxq) on the command line.

*faxrunq* processes all the faxes in the fax work queue, and sends them one-by-one. If transmission isn't possible, the job will be retried later. While meant to be run from *cron, faxrunq* can as well be started from the shell (but you must have access to the fax queue and the modems, which means you must be 'root' or 'fax')

*faxrunqd* is a replacement for *faxrunq* to be used in environments that send a high number of faxes per day, or need more flexibility.

*sendfax* is the backend used by faxrunq for actually sending the fax. It is not meant to be ever called directly, but can be used in own applications.

*faxq-helper* is a helper program that is used by *faxspool, faxq* and *faxrm* to access the fax spool directory (which is not world-writeable since mgetty version 1.1.29).

*mgetty* is the part of the program suite that handles incoming calls. Data calls are handled as *getty* does it (login, shell), while fax calls are handled internally. The received faxes are stored in /var/spool/fax/incoming. See the **[mgetty](https://linux.die.net/man/8/mgetty)** (8) manpage for details. *mgetty* can not be called directly, it must be called by /etc/init.

*pbm2g3* is used to convert portable bitmaps to G3 fax data (for sendfax). Do not use the pbmtog3 program from the pbmplus or netpbm toolkit, it will create broken G3 data.

*g32pbm* is used to convert received faxes (which are stored in G3 format) to portable bitmap format. PBM can be converted to other formats with the named pbmplus toolkit.

*g3cat* is used to concat multiple G3 files, as *cat* does with text files.

## Files

**/var/spool/fax/outgoing/**

: outgoing fax spool directory

**/var/spool/fax/incoming/**
: incoming faxes

**/usr/lib64/mgetty+sendfax/**
: The cover page program, faxq-helper, and a few font files live here.

**/etc/mgetty+sendfax/**
: most configuration files for mgetty and sendfax live here.

**/usr/sbin**
: mgetty, sendfax and faxrunqd live here

**/usr/bin**
: all the other programs

**/etc/mgetty+sendfax/faxaliases**
: global fax alias file

**$HOME/.faxnrs**
: private fax alias file

**/etc/mgetty+sendfax/fax.allow**
: list of allowed users

**/etc/mgetty+sendfax/fax.deny**
: list of denied users

**/etc/mgetty+sendfax/faxheader**
: fax page header

**/usr/lib64/mgetty+sendfax/make.coverpg**
: program to create fax cover page (see **[coverpg](https://linux.die.net/man/1/coverpg)** (1)).

**/etc/mgetty+sendfax/login.config**
: login configuration file for mgetty.

**/etc/mgetty+sendfax/dialin.config**
: caller ID setup file for mgetty (optional).

**/etc/mgetty+sendfax/mgetty.config**
: runtime configuration file for mgetty (not implemented yet).

**/etc/mgetty+sendfax/sendfax.config**
: runtime configuration file for sendfax (optional).

## Bugs

Look into the responding man pages.

## See Also

**[faxspool](https://linux.die.net/man/1/faxspool)** (1), **[faxq](https://linux.die.net/man/1/faxq)** (1), **[faxrunq](https://linux.die.net/man/1/faxrunq)** (1), **[faxrunqd](https://linux.die.net/man/8/faxrunqd)** (8), **[sendfax](https://linux.die.net/man/8/sendfax)** (8), **[faxrm](https://linux.die.net/man/1/faxrm)** (1), **[mgetty](https://linux.die.net/man/8/mgetty)** (8), **[pbm2g3](https://linux.die.net/man/1/pbm2g3)** (1), **[g32pbm](https://linux.die.net/man/1/g32pbm)** (1), **[g3cat](https://linux.die.net/man/1/g3cat)** (1), **[faxqueue](https://linux.die.net/man/5/faxqueue)** (5), **[mgettydefs](https://linux.die.net/man/4/mgettydefs)** (4), **[coverpg](https://linux.die.net/man/1/coverpg)** (1)

mgetty.info

## Author

The *mgetty+sendfax* program suite is Copyright © 1993-2002 by Gert Doering, <[gert@greenie.muc.de](mailto:gert@greenie.muc.de)>. Parts of the programs kindly donated by Chris Lewis, Paul Sutcliffe, Klaus Weidner, and numerous others.