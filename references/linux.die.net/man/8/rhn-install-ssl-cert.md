---
title: rhn-install-ssl-cert.pl(8) - Linux man page
source: "https://linux.die.net/man/8/rhn-install-ssl-cert.pl"
---

# rhn-install-ssl-cert.pl(8) - Linux man page

## Name

rhn-install-ssl-cert.pl - utility to install latest certificate mentioned in DIR/latest.txt This tool is used internally by spacewalk-setup. You should not call it directly.

**SYNOPSIS**

**rhn-install-ssl-cert.pl --dir=DIR** [ **--help** ]

## Options

**--dir=DIR**

: Specify directory where is you CA certificates. Usually /root/ssl-build/.

**--help**
: Display reference to this man page.

## See Also

**spacewalk-setup** (1), **rhn-ssl-tool** (1)

## Pod Errors

Hey! **The above document had some coding errors, which are explained below:**

Around line 22:
: You forgot a '=back' before '=head1'