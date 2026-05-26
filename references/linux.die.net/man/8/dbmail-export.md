---
title: dbmail-export(8) - Linux man page
source: "https://linux.die.net/man/8/dbmail-export"
---

# dbmail-export(8) - Linux man page

## Name

dbmail-export - export a mailbox from the DBMail mailsystem to mbox format.

## Synopsis

dbmail-export [-dr] [-u user] [-m mailbox] [-s imap search] [-o outfile|-b basedir] [-f configFile]

## Description

The dbmail-export program allows you to export a DBMail mailbox to an mbox formatted mailbox.

## Options

-u user

: specify the owner of the mailbox you want to export, using wildcards ? and * to match one or none, or one or more characters in the username, respectively.

-m mailbox
: specify the mailbox you want to export.

-o outfile
: specify the file into which the exported mail will be saved.

-b basedir
: specify the base directory into which the exported mailboxes will be saved.

-s search
: use an IMAP SEARCH string to select messages (default: 1:*) for example, to export all messages received in May, use: "1:* SINCE 1-May-2007 BEFORE 1-Jun-2007"

-d
: flag exported messages as \\Deleted (use dbmail-util to expunge).

-r
: export mailboxes recursively (default: true unless -m option also specified).

## Common Options

-f configfile

: Specify an alternate config file. The utilities are currently hardcoded to use /etc/dbmail.conf for their configs, and will halt if the config file cannot be found. Use the -f configfile option to specify your system's preferred config file location. Debian is patched to have /etc/dbmail/dbmail.conf as the default.

-q
: Quietly skip interactive prompts and helpful status messages which would otherwise be printed to stdout. Use two -q's to silence errors which would otherwise be printed to stderr.

-v
: Operate verbosely. Some of the utilities in the DBMail suite can take two -v's for extra verbosity. Those which don't understand this convention won't complain about having the extra -v and will simply operate at their normal verbosity.

-V
: Show the version and copyright, then exit.

-h
: Show a brief summary of options, then exit.

## Examples

To export and delete all messages belonging to user *Joe* in mailbox *Inbox* more than 30 days old, try this command:

: 
  ```
  dbmail-export -u joe -m inbox -o joesinbox.mbox -d -s "1:* BEFORE 'date '+%e-%b-%Y' -d '30 days ago''"
  ```

Note the careful bash quoting and backticks calling the GNU **[date](https://linux.die.net/man/1/date)** (1) command. GNU **[date](https://linux.die.net/man/1/date)** (1) has excellent features for retrieving relative dates. If you are using a different shell, you may need different quotes. Descriptions of relative dates are not supported by BSD **[date](https://linux.die.net/man/1/date)** (1).

To export all mailboxes named Spam for all users into individual directories following the pattern SpamDump/<username>/Spam, try this command:
: 
  ```
  dbmail-export -u \* -m Spam -b SpamDump
  ```

Note the backslash to prevent the shell from expanding the *, as we want that * to be passed into DBMail for expansion based on the internal user list.

## Bugs

If you experience inexplicable problems with DBMail, please report the issue to the **DBMail Bug Tracker** [1] .

## License

DBMail and its components are distributed under the terms of the GNU General Public License. Copyrights are held variously by the authors listed below.

## **AUTHOR** (S)

DBMail is a collaborative effort among the core developers listed below and the tremendous help of the testers, patchers and bug hunters listed in the AUTHORS and THANKS files found in the DBMail source distribution.

: 
  ```
  Eelco van Beek      Aaron Stone            Paul J Stevens
  Roel Rozendaal      Open Source Engineer   NFG Net Facilities Group BV
  Ilja Booij          Palo Alto, CA USA      http://www.nfg.nl
  IC&S                http://hydricacid.com
  http://www.ic-s.nl
  ```

## Notes

1.

DBMail Bug Tracker
: [http://dbmail.org/mantis/](http://dbmail.org/mantis/)

## Referenced By

**[dbmail](https://linux.die.net/man/1/dbmail)** (1) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUL2QufBMHgQlqZ4nfW-XUBL_PeMIHOg6AqubT5uGm_43RuEseKLxvkaM8r0tTnUpGKf8n7a6RoLUYZBXAftSlo11TDGj9xc11v3w81AY04N_Fl7MOQLD_lZmDDC9SOqybiNvCiZCNkjv-aNP3Hk7azs4yUyZ8C2br5MsBIrnAvH3Ypr_sYpsHW6syZtcrzRPqcUQ0o6OT4Jlbtvbm2rv6aRARE0KuuTIWeFcIFV8bC0IeySUATUaTbUjgIm7hv5tzf80NHVOl05zkQ-YvLTFHVy7USzQqVapFuHshQmLJlFO6_Da7HSvxIOo7N3J-Y6zBA139zXnJ-TmiKTgkUmLvZCGI3_5tkbky14TZTEqWu9ujcZmsLyhtjgmOfkWNqroyqJvGPV67DfnMxuTDgQ8x4m9J2iV8nFhZaFH8YVD6eWMdjCEUqT-azGRI3FT32OCZnlDFwd1lhBVzXAiRMaRSc3_h0P32ZKvUa2S3vR6KxrSzdvvarRaxAp9UtIWTiGlQ07gthekSBwOd0Z8jooSfZ2aZ8AF9Ne9YNxBQN5I3grDU_B9dixoCKncoosQzL-2riRDydMEXCxP3KkQ4Sel9-RzylWjuA-l49d1Rbid6xHZViLs7emT4R5Q7bJLwRdH9Ic7zTDsIJq-5jFVPUb23NvYtapka__f9G8Ug44q8C3zTeZsVBp4A00arHihkbpemiUWF5M_6K3kq-pin_bbCnE2R9yk4wyTVsTcLmA7sDW2MqWe9gHFEnpodZDylfI_bWBt9oVVULibq-WtGMInnQWotECdE-nq9ZaCNiFbiCmn-MV8lv_40pKCDmReC9dZxjtP8OZ39Ckh6481j7c_-7wM23M8yLrCMLOdYYovX3x1eHJHDHlQLwJZoVQI3jKvtpztKdDElZ0VRTSdqTMmWy_Q83EDG0SWCmAM98XXZ7ERdIIp6b3ZNVYc3VqAsor4U0MKE8tJOs85qC7utGY1pLV7JKYIZURM30Jtu9h3iE-frSVQ4yrSIxi1FOrgUp8SswkJj0eFpggFTwCNiaxppWJyfnGfvm-Pa48LdW5xo8c0EK3ctaYyQACdLcIM6-HARWsdgyANZE9-jSxsIE56ZYJkH4BtyXkDuU6scdoo4wFAa0xMokoIdKNDtjatDHDjMAcoAD6arBj65UmEcKDbedqYNXy8C8zTQcGtWnoDnP_alWcs4CA8AHEyjbKxdkJjnAWfCPoK1SV8LRSflEKcvFMwObtF4m0LvskIv-NnMM8HmhdLjKtZJmeVvl_0WcwtyBK9fJV6EiHvWfa3OCeqt5ED1U9vvDkeVY40_17DZEISPFBb-Bd5ZBD-gy7EEAfUmySJNsyxT8vbj_4Zz7CYLEokXLXUXfeireklNM0zX8IG7CeT-ZMJWNVHe9WHfg9_kgpC-cwNUMAmFKZYqWDZ1sb8Q4vU7ZR4Oty_7NHMuVwzr3meI_nRSzvdPqXKlll8e6_1vMTP5rtCf_AUUamVC4fCP_I427blHgx4xk5o6eMcpnQRUG67zk_QH0v0Oa3C3PAmVCXOvYQ1kej2KlOhNjMmBdMDvNzeE5BfvF5_tBP49kerSQ2AmSNJtdnR9f5bUW5WyJaMxfUVbhTApO68MmjfCrwBIu2XmeN6LuxRzYrYfkgkBAI0rZaVTnWArDyDD5GCLpR0o7HXpSFmZq_oH5U2DpjrOsV7vs949SZuhmu4kMhk4y3UBwlGEWOaItUOMWyWIxijVOKapIGUcjIa2uXIIF_Rlk32SsgEs8oAL2zKAD89Tm54TL94YjMblKniCc_Q1NdTGOyqKk02_vHjiDaIEsbqsOos-z4mEddpkansms7UOEgXovIQnv0zm0qzC_YQkW7id66jJCgW1KQXJRQw1LTef2Q1ty8B25A2g6oQPw-Tnl0E4VqAFnhqr4WTijuTigueHF5yn8QOS7CpBNq4RlNBvLLjHqYNlm3eiYPzTA4KrOmQ7arwXevCYpa0DSqq_buWtz5kWMc52hxFnRLl7xtdcfUKGHp3zuNp57OU1kNFHaZvbEKotX6wYTH1cEvAQd5JaonAMktgrHReIWS-ry18dylIjxgiY37E1p9O12pOrx7VWl1M9DJyQ63nTkhYqp33YkLHUxlh08j1FQQTBGCSq9wTOY3YRcm6SLOclFJ6DP3WEUpQKTUafatmqWrd91Gu1fJULbTLQfRS_eOCEgBReUSoYSchsd2pEuv9KQuwIq9ilcUIGt2H-q2oR-oXzUL4CdFGLLixYs3OQcLp_hsXHNEQm0VFjTNSooSizLOxt5ptX-7kUi3aL9Z_yFuofYfz3uLeB8TK197FjBxgfK5o1Rj9anoi17xWz7OC989e2McAlpDr_6g0SVVO2eTRwe2nRNeZH6_YWJbpuoJ-ib8pTgCEQskJYIFX4CR5UIzRf4E74U6A2H14CP9v9rHEvFe7LxrOlYeAWgf50UBSsz0xNU2TTGnhpHwJQhNtnqxXdi7JBZotvED-4WKBT_Un4izhl0N_ugqbw&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTTjK6QOagmItNMkMHNQYdiloyi-7IADe1Ja3ArwsUxIghEwXBEiY4LA2_APVpVZM0UoKrQFnLljGrtizR6RGyMAEO0bw)