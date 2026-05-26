---
title: "nlily(1): console mode chat client - Linux man page"
source: "https://linux.die.net/man/1/nlily"
---

# nlily(1) - Linux man page

## Name

naim - console mode chat client

## Synopsis

naim  
nicq  
nirc [ *nickname* [ *server* ]]  
nlily

## Description

naim is the original ncurses AIM client. It uses the TOC protocol, and features many commonly-requested features found nowhere else, while still providing an intuitive chat interface.

## Options

If a ' **.naimrc** ' file exists in your home directory, naim executes that and ignores all command line options. Otherwise...

When invoked as ' **naim** ', naim will create a connection of type AIM/TOC and will display some helpful information to the screen (but won't actually try to sign you on).

When invoked as ' **nicq** ', naim will create a connection of type ICQ/TOC and will display some helpful information to the screen (but won't actually try to sign you on).

When invoked as ' **nirc** ', naim will create a connection of type IRC and will attempt to sign you on using the *nickname* and *server* , if provided.

When invoked as ' **nlily** ', naim will create a connection of type Lily/SLCP and will display some helpful information to the screen (but won't actually try to sign you on).

## Additional Connections

Once you have naim started, you can easily create additional connections by using the /newconn command. For example, to visit me on the EFnet IRC network, you might type:  
/newconn EFnet IRC  
/connect naimuser irc.servercentral.net  
/join #naim  
(note that if you start naim as ' **nirc** ' it will run the previous commands automatically)

If you wanted to sign on to AIM more than once, you might type:  
/newconn AIM2 AIM  
/connect othername

If you start naim as ' **naim** ' it will issue ' **/newconn AIM TOC** ' automatically. If you start naim as ' **nicq** ' it will issue ' **/newconn ICQ TOC** ' automatically. If you start naim as ' **nlily** ' it will issue ' **/newconn Lily SLCP** ' automatically. The first argument to /newconn is the connection "name", which can be anything you dream up (it might make sense to use your screen name if you are going to be connecting to the same service more than once), and the second argument is the connection type. AIM and ICQ both use the same connection type (TOC).

By default, the Ins and Del keys will switch between connections. See ' **/help keys** ' for additional information, including how to change your key bindings.

## Settings

Once you have setup naim the way you like it (see ' **/help settings** ' and ' **/help keys** '), use the ' **/save** ' command to have naim create a .naimrc file in your home directory. From then on, naim will always start up configured the way it is currently configured, including all of your current settings ( **/set** ), key bindings ( **/bind** ), and open connections ( **/newconn** ). Feel free to load the generated .naimrc file in a text editor for further tweaking.

## Online Help

Online help is available by typing **/help** at the console.

## Exiting

Use the **/quit** command.

## Author

Daniel Reed <[n@ml.org](mailto:n@ml.org)>, with notable contributions from Ian Gulliver <[ian@penguinhosting.net](mailto:ian@penguinhosting.net)> and Joshua Wise <[joshua@joshuawise.com](mailto:joshua@joshuawise.com)>.

## Updates

The latest version of naim will always be available from ***[http://naim.n.ml.org/](http://naim.n.ml.org/)*** . If you ever use naim, you are strongly encouraged to subscribe to the naim-announce mailing list. This is a low-volume mailing list used exclusively to announce new releases of naim or changes in the AIM service that affects naim users. To subscribe, simply send a blank email to <[naim-announce-subscribe@n.ml.org](mailto:naim-announce-subscribe@n.ml.org)> and reply to the confirmation message you will receive.

## Bug Reports

Before reporting any bugs, please review Simon Tatham (of PuTTY)'s wonderful essay, *How to Report Bugs Effectively* at ***[http://www.chiark.greenend.org.uk/~sgtatham/bugs.html](http://www.chiark.greenend.org.uk/~sgtatham/bugs.html)** .*

To report issues with the front end (things having to do with buddy windows, colors, .naimrc, and anything else "user oriented") contact the naim maintainer, Daniel Reed <[n@ml.org](mailto:n@ml.org)>.

To report issues with the protocol library (problems connecting, error messages while connected, and anything else not a part of the front end) contact the FireTalk maintainer, now also Daniel Reed <[n@ml.org](mailto:n@ml.org)>.

To report issues with the FreeBSD port, contact Ryan T. Dean <[rtdean@cytherianage.net](mailto:rtdean@cytherianage.net)>.

## Feature Requests

If you would like to suggest new features or significant behavior changes, subscribe to the naim-users mailing list and suggest it there. I get a lot of mail every day, and non-bug reports get a fairly low priority. The best way to make sure something you want is implemented is to post it to naim-users whenever I ask for them on the list. To subscribe, send a blank email to <[naim-users-subscribe@n.ml.org](mailto:naim-users-subscribe@n.ml.org)> and reply to the confirmation message you will receive.

## Patches

If you would like to participate to naim's development in a more active role, feel free to submit patches either to myself or to the naim-users mailing list. Patches in context output format are prefered. In order to work on naim, you may wish to extract naim twice, and perform your builds in a third directory, as in:  
*tar -jxvf naim-0.11.8.tar.bz2*  
*mv naim-0.11.8 naim-0.11.8,original*  
*tar -jxvf naim-0.11.8.tar.bz2*  
*mkdir naim-0.11.8-objdir*  
*cd naim-0.11.8-objdir*  
*../naim-0.11.8/configure --prefix=/usr*

Then you may modify the files in ../naim-0.11.8, compile, test, modify again, recompile, test, etc. until your are satisfied, then:  
*cd ..*  
*diff -rcN naim-0.11.8,original naim-0.11.8 > \*  
*naim-0.11.8.feature1.patch*

And submit ' **naim-0.11.8.feature1.patch** '. Do not gzip or otherwise encode patches, so they may be reviewed from within a mail client.

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXHlZ5JwpVI72_pO7ptVBz4P7H4u8ue9gZxv1G-ynktfXWlXtsLkRRacOW8FGI8t6O7NjE1HCd0l2XzKvIWxIwTqebIzFYZxuSHd0XMNoETD8D8KIQuSzH2WJ7RlFzBKd62rn48SvltDwuzG4NPAZZE6VqDrJ3VcPUWCg0aPZNUoOQ8Yw09_03xd-szthOVpP28UnYtJ2g8asw2CJKFiaK30Fr0Oeg1xiP84KZoYINfCQslGxoaiwxemnBJsaqFdPvPBuSiKQ3BK_-SbF_z1X153WlKzfdnQDB_E-d2SO6XY1AyZGHQ7ehNX5rhtER_radUCgW3ihbN38jxNmm4sifkxYpcMpooG0nX2PTHnYFatHIVR_5q0_wsVgewS_7Xen-wP73tDkqfGeYsBj6OIYjb9KMmQdhnapwYI2dahDYpyAcbJGccSO53BOHcfYj9Xbo-ILe0BUuTIV3ayZpAyUVeIwWEZ808n7YEaVfpuRPIfv0_epR3vIoSYoZ91ResxzYP89Le0RhrcBMsUPNAB2o7uQvvKpmzkRQBW2QbtaM6KErAoufPcTnq_kJ3_mc-QNDsSxivgk8RhaYA4vXTf1JEvASziEfJlyea9EesS_vGW76_gXWP8GdDvIymbs1xsbzPtybvHaMXrda6_9cvGyjvaah-6fFkNQiP28Ia9EMhoHarE8-O950uTO0iJlvomkj99XU6T8gXgcImImpxvF0qImB4vs_Ng-gmXG6k421rdDVaSN6T-4IATyQJ3ehg49oHOMIzeNeD1g7XUYcD-3Or2NK0obDElzkiM8P68ggzr_wm3ALSLE3NqjjlBkxpJHeBZIQpR6kIEHcpbeVRw3r_QC3gbjeGGjBfkYJRcthJSEPzRXPjCmeNhKOVPTmB2NsDSiY359YVsaNuSGCUloff6XgfU1TvuF5INVONLrOp_S51TA_aKWK-Wj2EHUn7Hx4mJPaPVAWFGrgTy-IpZd7pa6s_f07yWkJFxPJA5f7nJwVjZDzNBgONXxJDJm8GEF3CxD5Yrxh0yVzjv2a_CIHd0XaxCxcaHdPJ9rquHu8RxWmv7L2Mazum5hBkwFS2cTXzGYGqeVHu4UA5basau_Wt2Lg8gCeOy1zRQRIF9QcWPPNJUH-CZ3wpatg-ZkrANtJZ5wxjR-ZnYH9YKsSUsbZxwF8ZtjqU8iWwwnT0685jK4XDixD58nyDKeucuBEjsjvIDp5NEEGq2TsKezoWC0KRnUsr9bvdyuTo0DR66NGiR4XJK7F9OwHTy7mvCKirQlJyaN98NDc8VkJ1aWAu6SAL1JrsKV5CUb_E6_h4NUs6tVb6rX-VoT4hFZbkzd1pUVxbsvIqsmqyUDnw_5loYejKr-omwgD0ijIkkHYIDCjIz6Qb9CQdXHOA0t5x1QukNqYt6ypMXUp-rEO0mUhmV4wvxbBhwq61bPGZOk23-yFIELpwivGDQRaDWSXn1ikQ1vcQcQUoQo9HD7jVCGZSG1AhkAYGgjMzIHqTsWetLK01z35AGjIu8jHpvP0wpoIzOXfKtflFic88duk9sxEnfGq_NteTU7okyQhpau4Sdt5XGPM39ZpU_vha-ek0xe-0LB_SdSL-JeOpUX3Ey9YwjCYN1rYbFJP_LKE5i71xBYy5GbfXoKq5RLZxa1dBAgVXPXn43QMVTHYpqDXfZMIMOANQ9oXmf7S4-L34-gsnFA6rfdy-RCpa7hIcYcat3WG58n4cq009cdcdfDFK1MDeaIdcTeakt7TEV66zcU9uCJxcJPwK-C2cu4PtsIXcCS8S0PEhUQhLQry7xrECxySkFYBAcfphtyI8EB-Uypw2Ob-Gz5krOggUPnkWkfUwMkxd6yzxBVT64UYPeLgc1fvnnUdBduJYS9yVyfK__Viu1fGUrX8NqaLL-I0q34IyLKd32174L0RSWnnS1EfOoyEkn_16bELRVb6yvDaFVmxMkHtIiApmOSVwDZWWRr2BturU_ZYBtlVhSeduzunu-d1wpyMQSBjc5txJftDAwginY_8eSeEhAABKoN-GFmxK8C9JJJff50xZsg6ieeOwbECTtQnQKkD8iQ-CED5cVcLkpKnNXDnwxM9guXWXc3y3ilIpKxd0HC55nrm3wluz9XmRLgM4w6ejcLHFisrEe6S6RafTGITbA9WDG21215CuJj8R8bRS7YIDGpO5YvtD0-PQQAu87FB_oVYuhoPJJXEgMDZJlMQTfQAIYoSHv0YIsR2ndJbrqkbvITIf3meg1ATdSRoOc_Gsdq0OM38NAerptaN6ilzaVT_bds3uIdNVn_Ow1HqjZLNhpmuQoZi2G3wMYEeBmpYqe4Gd3qe9P0z7tzkKPOvDGySL5Fqjq5dvtTV3JMBEigdd2Z0XfvQPCIwaz8skeefF8XndhZva-T40ryIeeGDNZK2uif_mO5A-oeecyJcE8D9flj6Kor895jfkQIcVKa5JmcLZP4uf&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQIX0a97ngFvDwyCSllqvz-pQLI25GUQe4YUNxgLvF5YdYfZjD4HOfptmdiag8xvQQ0m5yI6rxp8hnS_aDw9TTgOLT-ig)