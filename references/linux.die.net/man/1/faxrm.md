---
title: "faxrm(1): remove fax jobs queued by faxspool - Linux man page"
source: "https://linux.die.net/man/1/faxrm"
---

# faxrm(1) - Linux man page

## Name

faxrm - remove fax jobs queued by **[faxspool](https://linux.die.net/man/1/faxspool)** (1)

## Synopsis

**faxrm** [ **-i** ] [job-ids *...]*

## Description

Remove **job** (s) from the fax queue set up by **[faxspool](https://linux.die.net/man/1/faxspool)** (1).

*faxrm* removes queued fax jobs. Call with a list of job-IDs to remove specific jobs. Call with no job IDs to be asked interactively about all jobs you own (if run by root, all jobs). For job-id, use the strings returned by **[faxq](https://linux.die.net/man/1/faxq)** (1) (e.g. F000015), without the ''/JOB'' extention.

If you are not the owner of the fax job (as per the 'user xyz' statement inside the JOB file), you are not allowed to remove the fax job. Only root is permitted to remove another user's faxes.

If the job is locked (most likely because **[sendfax](https://linux.die.net/man/8/sendfax)** (8) is active sending it), *faxrm* doesn't attempt to remove it. Instead, it prints a warning message on stderr and goes on to the next job.

## Examples

faxrm F000005 F000033

## Options

**-i**

(interactive mode) Tells *faxrm* to ask for confirmation before removing the job (UNIMPLEMENTED).

## Bugs

*faxrm* doesn't return diagnostic exit codes yet.

## See Also

**[faxrunq](https://linux.die.net/man/1/faxrunq)** (1), **faxrunq** (8), **[faxspool](https://linux.die.net/man/1/faxspool)** (1), **[faxq](https://linux.die.net/man/1/faxq)** (1), **[faxqueue](https://linux.die.net/man/5/faxqueue)** (5)

## Author

*faxrm* is Copyright © 1993-2002 by Gert Doering, <[gert@greenie.muc.de](mailto:gert@greenie.muc.de)>.

## Referenced By

**[faxabort](https://linux.die.net/man/8/faxabort)** (8), **[faxalter](https://linux.die.net/man/1/faxalter)** (1), **[faxq-helper](https://linux.die.net/man/8/faxq-helper)** (8), **[faxstat](https://linux.die.net/man/1/faxstat)** (1), **[hfaxd](https://linux.die.net/man/8/hfaxd)** (8), **[hylafax](https://linux.die.net/man/8/hylafax)** (8), **[hylafax-client](https://linux.die.net/man/1/hylafax-client)** (1), **[jobcontrol](https://linux.die.net/man/8/jobcontrol)** (8), **[mgetty_fax](https://linux.die.net/man/1/mgetty_fax)** (1), **[sendfax](https://linux.die.net/man/1/sendfax)** (1), **[sendpage](https://linux.die.net/man/1/sendpage)** (1)