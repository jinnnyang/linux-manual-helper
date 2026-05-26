---
title: rhn-deploy-ca-cert.pl(8) - Linux man page
source: "https://linux.die.net/man/8/rhn-deploy-ca-cert.pl"
---

# rhn-deploy-ca-cert.pl(8) - Linux man page

## Name

rhn-deploy-ca-cert.pl - utility to move CA certificates to Spacewalk public folder. This tool is used internally by spacewalk-setup. You should not call it directly.

**SYNOPSIS**

**rhn-deploy-ca-cert.pl --source-dir=DIR --targer-dir=DIR** [ **--help** ]

## Options

**--source-dir=DIR**

: Specify directory where is you CA certificates. Usually /root/ssl-build/.

**--target-dir=DIR**
: Destination directory. Usually /var/www/html/pub.

**--help**
: Display reference to this man page.

## See Also

**spacewalk-setup** (1), **rhn-ssl-tool** (1)

## Pod Errors

Hey! **The above document had some coding errors, which are explained below:**

Around line 27:
: You forgot a '=back' before '=head1'