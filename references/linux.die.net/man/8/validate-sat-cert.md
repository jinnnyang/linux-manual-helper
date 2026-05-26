---
title: validate-sat-cert.pl(8) - Linux man page
source: "https://linux.die.net/man/8/validate-sat-cert.pl"
---

# validate-sat-cert.pl(8) - Linux man page

## Name

validate-sat-cert - utility that checks XML parse sanity and GPG validates an RHN Satellite certificate.

**SYNOPSIS**

**validate-sat-cert** [ **--keyring /path/to/keyring.gpg** ] [ **--quiet** ] [ **--nosig** ] [ **--required-version VERSION** CERTFILE ]

## Options

**--keyring**

: Specify the keyring to use for GPG signature validation.

**--quiet**
: Suppress some messages; meant for scripted operation.

**--nosig**
: GPG signature not checked.

**--required-version**
: VERSION will enforce that the RHN certificate's version matches.

**--help**
: Display reference to this man page. :)

## See Also

**rhn-schema-version** (8), **rmchannel** (8), **satellite-debug** (8), **send-satellite-debug** (8), **[rhnpush](https://linux.die.net/man/8/rhnpush)** (8), **satellite-sync** (8), **db-control** (1) (embedded satellite only), **rhn-ssl-tool** (1), **rhn-charsets** (8), **rhn-satellite-activate** (8)

## Pod Errors

Hey! **The above document had some coding errors, which are explained below:**

Around line 35:
: You forgot a '=back' before '=head1'