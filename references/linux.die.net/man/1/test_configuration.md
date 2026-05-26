---
title: test_configuration.pl(1) - Linux man page
source: "https://linux.die.net/man/1/test_configuration.pl"
---

# test_configuration.pl(1) - Linux man page

## Name

test_configuration.pl - Load your configuration to verify Nagios::Object is compatible with it. -c: path to your main configuration file -l: "relaxed" mode - allow unrecognized attributes on objects, default is strict

## Usage

perl test_configuration.pl -c /etc/opt/nagios/nagios.cfg perl test_configuration.pl -l -c /etc/opt/nagios/nagios.cfg