---
title: "message_group(1): Send message to myspace group - Linux man page"
source: "https://linux.die.net/man/1/message_group"
---

# message_group(1) - Linux man page

## Name

message_group - Send a message to a myspace group

## Version

Version 0.7

## Synopsis

```
message_group config_file
```

Where config_file is a YAML file containing account and message info. Note that this should be readable only by you (i.e. chmod 600 config_file).

This script is a command-line front end for the WWW::Myspace::Message module that lets you message all the members of a specific MySpace group. This is handy if, say, your band sounds like another band and you want to send a message to the members of that group saying that they might like your music because they like that band.

```
Sample config file:

---
account: myaccount@myspace.com
password: mypassword
subject: Hi there!
cache_file: /path/to/mycache
message: |
  This is a message.
  It is, and must be, indented by two spaces.

  - Me
group: 1255555

# You can also do this to specify multiple groups (notice the indent again):
group:
  - 1255555
  - 1244444
  - 1345553
```

This script will read the config file and start messaging. If it hits the max_count value or a CAPTCHA response, it will sleep for 24 hours, then continue. If the script is stopped or interrupted, re-run it using the same config file and it will pick up where it left off. The script invokes the send_all method in WWW::Myspace::Message. Use perldoc WWW::Myspace::Message to read the docs on that module.

Note: To run this as a cron job, set delay_time to 0 in the config file. This will make it exit instead of pausing when it hits max_count or CAPTCHA . This is good because it'll re-read the friends list on the next run, so it'll pick up any changes.

```
delay_time: 0
```

Be careful when specifying multiple groups. The script will read all the friends from all the groups each time it's run. Since you're only going to message about 300 per day, that can be a big waste of resources. Try to do one group at a time.

## Bugs

Please report any bugs or feature requests, or send any patches, to "bug-www-myspace at rt.cpan.org", or through the web interface at <[http://rt.cpan.org/NoAuth/ReportBug.html?Queue=WWW-Myspace](http://rt.cpan.org/NoAuth/ReportBug.html?Queue=WWW-Myspace)>. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.

IF YOU USE A MAIL SERVICE (or program) WITH JUNK MAIL FILTERING , especially HOTMAIL or YAHOO , add the bug reporting email address above to your address book so that you can receive status updates.

Bug reports are nice, patches are nicer.

## Support

You can find documentation for this module with the perldoc command.

```
perldoc message_group
```

You can also look for information at:

• AnnoCPAN: Annotated CPAN documentation
<[http://annocpan.org/dist/WWW-Myspace](http://annocpan.org/dist/WWW-Myspace)>
• CPAN Ratings
<[http://cpanratings.perl.org/d/WWW-Myspace](http://cpanratings.perl.org/d/WWW-Myspace)>
• RT: CPAN 's request tracker
<[http://rt.cpan.org/NoAuth/Bugs.html?Dist=WWW-Myspace](http://rt.cpan.org/NoAuth/Bugs.html?Dist=WWW-Myspace)>
• Search CPAN
<[http://search.cpan.org/dist/WWW-Myspace](http://search.cpan.org/dist/WWW-Myspace)>

## COPYRIGHT & LICENSE

Copyright 2005-2006 Grant Grueninger, all rights reserved.

This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVwllvWRFF1iS_DclZaChA4axdYxUHyw_OBYnMWSAzOL4l_Uyy0ewgmdEfxk8OkwK1V-zGNLkocqGe4LKdJeWeQKqzWEcIR_RbEKea-k31GZUaznu94T9nMeMwpVY6FfdwW6TozMZrr2hT2qftj__-1JFEM-MOeOj5AGPpg9qHfwklvrhslITYhiok-whFIZ-qAUv5R7DepQ1hjXyvrO68ebgPuV4OHh1GtzMBNKAeIrBfd-WMDJ93uLJL5-1YU4k5-rVOq4eSorvDyrgU9SjI1sFPuTghvEkjmAANgREHElEpUdfrAUXz9IXTDFOzYzN7jySRYYFV6dRi5AaLwYsU9WWIAnaNMVa4bwTleyiqdEG193on9SzzVlZ6KyI4-VAUkHWlrp-Z6KVhSP0kpE6eayuN2MgII3-jLzsw9AcIyCOzXWT6GMrSuIUjCsMu21KOgGdU00XpBwFcJq5BPpDXRyECp3rHugviRxvtoxhWp4J804MdLWresbfZFH22CQnZrW2W4yOhbea06sHg1u23x0wQHU4ypTOcY6yjEEWFYiiZ2w0wWIlY3TuE2CPdRSKxh3pDStKZPgpChPKDG6MbTpbLwwpLvJl4rxAKg9LAMkitdqCVzKlrs7VKdV8zFDBg5UlHb7hZv36A0OLKGIevAhRRRWIWbcEX2BFz-9NBpE3kNuQO7PV2JG0ABNHmHpqSzuEr1ha9EidWX0VMrkuUuzAmzcHtLWEN3ud-1hwKweytHpgnvr0lhDHfiTpGEj0lqtKEQl7MRmWygsRTdw9sl-s0wNRbRhfPf6DsrOlPOyJl_G8HQFNVOGhol9pamVX2OVZ46CyqijmiOSmuye62LB8qGiW4obeWrSBmpr84Zu9F2Are38l32p4B7rxT_lrnks_8UoKpLNx_jhE7CQWStZveuE0Hw7ReL6qFPyOQKbsYgdvPvn4G11jh1239rwyl3yBnrm0JT3qx42MWWgKaP8EeXo8aoeChoGYrFIXqgLUmEh95lFKV8JE57E_RiMxXjreTAXVG29fS0jokglcrUGfBFZQqoJRv093w3pHUfY-ANTiA_rDGvjKnjLJTzxTF0bdEA-Iv1vDdEwMiQh-JsOM6e_JIEBeVB1UOBRZ7dSAceaXz-nDTbDSyu-ljDqEfUAez26IQaU6L_G8trOxJilCs3BRR9BMVCU6mas-j9XTshjYju2tw2BelCwrr7uPIDe1eX6hrq-K41aSFTBk6i6E4LCTMzg1iZZnREriO_8-F6uNlR5Zv_MFHMLrU56qcdBN2i2VKRroL1C7RGEkMTGytL8Nnl2E-oPkcQRSx6EoH-95TeDfrPIQ_LMRkvJ9wa9l_eawqovJdpCRmw88_c2shuSz4HMnRvuI3nuReYsMXqR0g4nknTGeQuiLOb20KOjynw2QzAcsQ-YphS0Ko1XbjWqeKaH238QD-i1KhgOJoF4jle76I1Lg1F87U0sXRw8HTk_fSOOjIUQ5PbisR_q4wL1S910UOPPktbMH1IQ81MdEJnb8XBY6GaYuQLsY4quIpLSHVuG1z9BaDZD6bHm-VZyA-uQaekjOb-ZidD83SsYO_AAvW_7lfGEePOCtxiq4J6WF8ImopNmIPkQ2iPIfCjcriZQPess-czMQSpOLpOTjC2KVnd3VkUF-id08kBXHR-7E6L2u3I7zLcDacdMm5BMGl9Hhnp6aXfy8D0jtTcbLNj4Eb26PoxLHXf7DCAT9YA4WwGOmH9SQbr36SukmJeEMttkYe1k-7c7OTLSamSFB7UAJQjX96PtAGbIkcW9AjGFAKwulJ22T25kYDPl4Q1qgk7uU4hqUa0E52h5rdqMmV8TxC9X7n_uCI_YYMva941LVN8HMGkr39Ylhns0ZyZl4EYyOGok7DSwsy482eD4rsOyfY_l_uQU3Atn2zn06at5_KK-0KsYSZEZQmh-bNj0GtE4LwBVlDhLVWC2cTJuev-rWaye63SWQeUR9jC3nPF5iCPiHqjT6fCDkCnbk7O_6E6rpb3bkPudJuB4pVF_d-Q5VI2qDJedhGYsnnTdlbyEjhDQSn6rO0hSmCluS4aqM0mjF59UfvRkHC0xvbDalh90xuQ_IL_acOA-IZN7Z7uvq37syM99Br2rIjqI8mqgwEqgMQg_nDk3Qncg6lqeBSZX-xrH4p8Shvvlb5JtKV6V3rCD-FEmJHjwthYdALvjaqouH1hwtdIjTTjgQ2zLNVARE3BgnoWw3cEudCpIiz51zFx9HA4qAV4sg3C0zQ43SFMJvq_nHstrKMNFPMOeQnyJVvsEMtx57Lo1XdC26VB7__eLavWEd1V4KCM2zORP3VuwqnC-rcAUOkpbEIgt7RAC_VEETiDUoAcPBThVEdOsXdFL5XPJQJgH1Fi2xyMFWN1wzHn3CgRVUc-IydOFbnAA1aPDMUyEvNi3uZeRJLKoF4R-mkOilegkANnqmpGrC0RvO2E6zycFohg3qTMWreCL32zmcIfpDMlfYdM9LPyoRiVvKHK5_wmnFNjdr_vIqf48Uo_IhmXAUHvc1VVLv9iAKLaXy9ItgkcS3JIRmflPFOSgjRCi1dPpC8AP6qZswDyqUB7lBKFX-mV1RTLg95Xg1xuZ_KsVRq_B7-Z1AT0kwWRbCq-ekpaS9d9KgLDVIj2-Wvgs3N70LfalZR0Pm8ScRV_gcKIKrUqm4YeFGDO_yxk_tl2zUpIWpSj9Hx7vhxsdy9L5sLhq4gyeWS3vYihSvzBxPQtdiOGW8Twp9tjXr5CvPv_Jhc_yPI8vlgbD52JHFcDLmvV9LJ6A9G-xzbEMpRyppeCsAxC4NRod0V2Q58YiE1h851mVEgnBgc4UqiR-c_7_q0KZU0wua8QryDIPRYsAqgKqpLWP1w2gOPofS7CyscH08BAJc7CXQ&opi=122715837)Learn moreReplayLearn more