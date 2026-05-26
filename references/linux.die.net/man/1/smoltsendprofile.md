---
title: smoltsendprofile(1) - Linux man page
source: "https://linux.die.net/man/1/smoltsendprofile"
---

# smoltsendprofile(1) - Linux man page

## Name

smoltSendProfie - Submit Smolt hardware profile to server

## Synopsis

**smoltSendProfile** [options]

## Description

**smoltSendProfile** program submits the hardware profile of the current machine to the Smoon server. Smolt is a cross-desktop hardware reporting tool for GNU/Linux based systems.

## Options

-p, --printOnly
: Display information only; do not send

-a, --autoSend
: Don't prompt to send; just send

-r, --retry
: Continue to send until success

-c, --checkin
: Automated check-in, suitable for cron-jobs

-S, --scanOnly
: Only scan this machine for known hardware errata; do not send profile

--submitOnly
: Do not scan this machine for known hardware errata; only submit profile

-b, --bodhi
: Submit this profile to Bodhi as well, for Fedora Developmnent

-n, --newPublicUUID
: Request a new public UUID

-s *SMOON_URL* , --server= *SMOON_URL*
: Specify the URL of the server

-u *USERAGENT* , --useragent= *USERAGENT* , --user_agent= *USERAGENT*
: Specify HTTP user agent (default "smolt/0.97")

-t *TIMEOUT* , --timeout= *TIMEOUT*
: Specify HTTP timeout in seconds (default 60.0 seconds)

--uuidFile= *UUIDFILE*
: Specify which UUID to use; useful for debugging and testing

--username= *USERNAME*
: Fedora Account System registration username

--password= *PASSWORD*
: Fedora Account System registration password (will prompt if not specified)

-d, --debug
: Enable debug information

--version
: Show program's version number and exit

-h, --help
: Show this help message and exit

## See Also

***[smoltdeleteprofile](https://linux.die.net/man/1/smoltdeleteprofile)** (1)* , ***[smoltgui](https://linux.die.net/man/1/smoltgui)** (1)* .

## Author

**smoltSendProfile** was written by Mike McGrath <[mmcgrath@redhat.com](mailto:mmcgrath@redhat.com)> and others.

This manual page was written by Chris Lamb <[chris@chris-lamb.co.uk](mailto:chris@chris-lamb.co.uk)>, for the Debian project (but may be used by others).