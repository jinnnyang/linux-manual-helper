---
title: avahi-publish-service(1) - Linux man page
source: "https://linux.die.net/man/1/avahi-publish-service"
---

# avahi-publish-service(1) - Linux man page

## Name

avahi-publish-service - Register an mDNS/DNS-SD service or host name or address mapping using the Avahi daemon

## Synopsis

**avahi-publish -s [ *options **] *name ***service-type ***port **[ *TXT data **...]*****************

avahi-publish-service [ *options **] *name ***service-type ***port **[ *TXT data **...]***************

avahi-publish -a [ *options **] *host name ***address*******

avahi-publish-address [ *options **] *host name ***address*******

## Description

Register an mDNS/DNS-SD service or host name/address mapping using the Avahi daemon.

## Options

When calling in service registration mode, specify a DNS-SD service name (e.g. "Lennart's Files"), a service type (e.g. _http._tcp) and an IP port number for the service, optionally followed by any number of TXT record strings on the command line. When calling in address/host name registration mode specify a fully qualified host name and an address (IPv4 or IPv6).

**-s | --service**
: Register a service. avahi-publish-service is equivalent to avahi-publish -s.

**-a | --address**
: Register an address/host name mapping. avahi-publish-address is equivalent to avahi-publish -a.

**-v | --verbose**
: Enable verbose mode.

**-H | --host=** *HOSTNAME*
: Specify a host name for this service, in case it doesn't reside on the local host. This host name needs to be fully qualified and resolvable using mDNS or unicast DNS.

**-d | --domain=** *DOMAIN*
: Publish the service in the specified domain. If omitted the Avahi daemon will publish it in its default domain (usually .local).

**--subtype=** *SUBTYPE*
: Register the service with an additional subtype in addition to the main type. DNS-SD subtypes have the form _anon._sub._ftp._tcp, where _anon is the identifier of the subtype and _ftp._tcp is the main type. You may pass this option multiple times to register the service with multiple subtypes.

**-f | --no-fail**
: Don't fail if the daemon is not found running. Instead, wait until it appears. If it disconnects, try to reconnect.

**-h | --help**
: Show help

**-V | --version**
: Show version information.

## Authors

The Avahi Developers <avahi (at) lists (dot) freedesktop (dot) org>; Avahi is available from ***[http://avahi.org/](http://avahi.org/)***

## See Also

*****[avahi-resolve](https://linux.die.net/man/1/avahi-resolve)** (1)*** , *****[avahi-browse](https://linux.die.net/man/1/avahi-browse)** (1)*** , *****[avahi-daemon](https://linux.die.net/man/8/avahi-daemon)** (8)***

## Comments

This man page was written using *****xml2man** (1)*** by Oliver Kurth. '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[日本独享5M带宽，仅需25元](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C8SOhfn4BaorJEZOG_tMPmKvgkQOepKr8hgGYu4eh8xOm--GOjA4QASCHifUBYJ0BoAHjp8fSA8gBAakCnSooJVu_gz6oAwHIA8sEqgTnAU_QpVWaB2-jLxsnGSRFKB1IQg1XYCgu-v3i1zrUeEUiOrJTkDIWYt9gSg_Ly2a7t9e0eWn-qnwthONstgcNTlnjwJojhbClcXLpkyM8sfg7Lly8RTpOP3QoW0qOuumzS44whIBTLksLy4gX3eGZ5IIGteZmHMGGfsk4kC4brv6I-0sEVfu2YqwQxPscp5AOXlUeiBehZtxxh7LVx9U3MmQ49EMz2dcPvj57RYXRO1rynXmY4vATG8Zw6QS_H1H40t4fIIoZyxohhDOm78O79D76XqLxyvgvOXY3gGNw1NaA8nxS8p_JkcAEmpiopKUFiAXNxJehVIAHhdi4LagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYjYyG49SwlAOxCf5D8Gq4NNoMgAoBmAsByAsBqg0CQ07IDQHqDRMI74eK49SwlAMVE4N_BB2YFTgy8A0CiA4J2BMOiBQL0BUByhYCCgD4FgGAFwGyFxAYASoKOTI0NjQ0NTY0NFAGuhcCOAGqGBcJAAAAAADFvkASCjkyNDY0NDU2NDQYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIioCK49SwlAMVE4N_BB2YFTgyEAEYASAAEgKDB_D_BwE&num=1&cid=CAQS0gEABaugfQGkTOL8WRobqDyy1km-uU54HsJIMQzzSox4lEXb_qMxGGUFruZ1mSFYtqyUboyO9OXjNjNQIa3jC9WiQhBTKlkqQCaHM9Zbgoq2Im3GAIUDUjXE334efYZNkVhbOK_cq9R3-IsPrflCuZwTguwDMy2Jmp_HzGfzOThg5J8lcg4BS579tQers6WAxRpTKZemJ6iKYVHiaburUO5NpYTmM7lh7HkyuDLVpWRfFR5rePoV9FDVn0KwYdIB1f4wvlf161A8So_AE-eBEQJlycoYAQ&sig=AOD64_1GivqURYSYlPnUt5RIN07ZjkrzLw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMIioCK49SwlAMVE4N_BB2YFTgyEAEYASAAEgKDB_D_BwE)[香港、美国、日本、国内云服务器，裸金属，机柜租赁，一站式选择您所需要的产品。](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C8SOhfn4BaorJEZOG_tMPmKvgkQOepKr8hgGYu4eh8xOm--GOjA4QASCHifUBYJ0BoAHjp8fSA8gBAakCnSooJVu_gz6oAwHIA8sEqgTnAU_QpVWaB2-jLxsnGSRFKB1IQg1XYCgu-v3i1zrUeEUiOrJTkDIWYt9gSg_Ly2a7t9e0eWn-qnwthONstgcNTlnjwJojhbClcXLpkyM8sfg7Lly8RTpOP3QoW0qOuumzS44whIBTLksLy4gX3eGZ5IIGteZmHMGGfsk4kC4brv6I-0sEVfu2YqwQxPscp5AOXlUeiBehZtxxh7LVx9U3MmQ49EMz2dcPvj57RYXRO1rynXmY4vATG8Zw6QS_H1H40t4fIIoZyxohhDOm78O79D76XqLxyvgvOXY3gGNw1NaA8nxS8p_JkcAEmpiopKUFiAXNxJehVIAHhdi4LagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYjYyG49SwlAOxCf5D8Gq4NNoMgAoBmAsByAsBqg0CQ07IDQHqDRMI74eK49SwlAMVE4N_BB2YFTgy8A0CiA4J2BMOiBQL0BUByhYCCgD4FgGAFwGyFxAYASoKOTI0NjQ0NTY0NFAGuhcCOAGqGBcJAAAAAADFvkASCjkyNDY0NDU2NDQYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIioCK49SwlAMVE4N_BB2YFTgyEAEYASAAEgKDB_D_BwE&num=1&cid=CAQS0gEABaugfQGkTOL8WRobqDyy1km-uU54HsJIMQzzSox4lEXb_qMxGGUFruZ1mSFYtqyUboyO9OXjNjNQIa3jC9WiQhBTKlkqQCaHM9Zbgoq2Im3GAIUDUjXE334efYZNkVhbOK_cq9R3-IsPrflCuZwTguwDMy2Jmp_HzGfzOThg5J8lcg4BS579tQers6WAxRpTKZemJ6iKYVHiaburUO5NpYTmM7lh7HkyuDLVpWRfFR5rePoV9FDVn0KwYdIB1f4wvlf161A8So_AE-eBEQJlycoYAQ&sig=AOD64_1GivqURYSYlPnUt5RIN07ZjkrzLw&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMIioCK49SwlAMVE4N_BB2YFTgyEAEYASAAEgKDB_D_BwE)[](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C8SOhfn4BaorJEZOG_tMPmKvgkQOepKr8hgGYu4eh8xOm--GOjA4QASCHifUBYJ0BoAHjp8fSA8gBAakCnSooJVu_gz6oAwHIA8sEqgTnAU_QpVWaB2-jLxsnGSRFKB1IQg1XYCgu-v3i1zrUeEUiOrJTkDIWYt9gSg_Ly2a7t9e0eWn-qnwthONstgcNTlnjwJojhbClcXLpkyM8sfg7Lly8RTpOP3QoW0qOuumzS44whIBTLksLy4gX3eGZ5IIGteZmHMGGfsk4kC4brv6I-0sEVfu2YqwQxPscp5AOXlUeiBehZtxxh7LVx9U3MmQ49EMz2dcPvj57RYXRO1rynXmY4vATG8Zw6QS_H1H40t4fIIoZyxohhDOm78O79D76XqLxyvgvOXY3gGNw1NaA8nxS8p_JkcAEmpiopKUFiAXNxJehVIAHhdi4LagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYjYyG49SwlAOxCf5D8Gq4NNoMgAoBmAsByAsBqg0CQ07IDQHqDRMI74eK49SwlAMVE4N_BB2YFTgy8A0CiA4J2BMOiBQL0BUByhYCCgD4FgGAFwGyFxAYASoKOTI0NjQ0NTY0NFAGuhcCOAGqGBcJAAAAAADFvkASCjkyNDY0NDU2NDQYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIioCK49SwlAMVE4N_BB2YFTgyEAEYASAAEgKDB_D_BwE&num=1&cid=CAQS0gEABaugfQGkTOL8WRobqDyy1km-uU54HsJIMQzzSox4lEXb_qMxGGUFruZ1mSFYtqyUboyO9OXjNjNQIa3jC9WiQhBTKlkqQCaHM9Zbgoq2Im3GAIUDUjXE334efYZNkVhbOK_cq9R3-IsPrflCuZwTguwDMy2Jmp_HzGfzOThg5J8lcg4BS579tQers6WAxRpTKZemJ6iKYVHiaburUO5NpYTmM7lh7HkyuDLVpWRfFR5rePoV9FDVn0KwYdIB1f4wvlf161A8So_AE-eBEQJlycoYAQ&sig=AOD64_1GivqURYSYlPnUt5RIN07ZjkrzLw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMIioCK49SwlAMVE4N_BB2YFTgyEAEYASAAEgKDB_D_BwE)[奇异互动](https://www.googleadservices.com/pagead/aclk?sa=L&ai=C8SOhfn4BaorJEZOG_tMPmKvgkQOepKr8hgGYu4eh8xOm--GOjA4QASCHifUBYJ0BoAHjp8fSA8gBAakCnSooJVu_gz6oAwHIA8sEqgTnAU_QpVWaB2-jLxsnGSRFKB1IQg1XYCgu-v3i1zrUeEUiOrJTkDIWYt9gSg_Ly2a7t9e0eWn-qnwthONstgcNTlnjwJojhbClcXLpkyM8sfg7Lly8RTpOP3QoW0qOuumzS44whIBTLksLy4gX3eGZ5IIGteZmHMGGfsk4kC4brv6I-0sEVfu2YqwQxPscp5AOXlUeiBehZtxxh7LVx9U3MmQ49EMz2dcPvj57RYXRO1rynXmY4vATG8Zw6QS_H1H40t4fIIoZyxohhDOm78O79D76XqLxyvgvOXY3gGNw1NaA8nxS8p_JkcAEmpiopKUFiAXNxJehVIAHhdi4LagHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYjYyG49SwlAOxCf5D8Gq4NNoMgAoBmAsByAsBqg0CQ07IDQHqDRMI74eK49SwlAMVE4N_BB2YFTgy8A0CiA4J2BMOiBQL0BUByhYCCgD4FgGAFwGyFxAYASoKOTI0NjQ0NTY0NFAGuhcCOAGqGBcJAAAAAADFvkASCjkyNDY0NDU2NDQYAbIYCRIC8FkYASIBANAYAcIZAggB&ae=1&gclid=EAIaIQobChMIioCK49SwlAMVE4N_BB2YFTgyEAEYASAAEgKDB_D_BwE&num=1&cid=CAQS0gEABaugfQGkTOL8WRobqDyy1km-uU54HsJIMQzzSox4lEXb_qMxGGUFruZ1mSFYtqyUboyO9OXjNjNQIa3jC9WiQhBTKlkqQCaHM9Zbgoq2Im3GAIUDUjXE334efYZNkVhbOK_cq9R3-IsPrflCuZwTguwDMy2Jmp_HzGfzOThg5J8lcg4BS579tQers6WAxRpTKZemJ6iKYVHiaburUO5NpYTmM7lh7HkyuDLVpWRfFR5rePoV9FDVn0KwYdIB1f4wvlf161A8So_AE-eBEQJlycoYAQ&sig=AOD64_1GivqURYSYlPnUt5RIN07ZjkrzLw&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://www.7e.hk/sale/%3Fgad_source%3D5%26gad_campaignid%3D22618169933%26gclid%3DEAIaIQobChMIioCK49SwlAMVE4N_BB2YFTgyEAEYASAAEgKDB_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXoLDVsP5xgJcXDLY3JvUPuNe_QZ7eY3K16O1jPmph39IkG_iHmlEQ1XUfLUZBWn-KAjxXqrRStvH7_nKIUyM1ytNYJF-SAVXXv9aDG6Y8ROYVZUKT-QKlSTy84a3HgnGQSDpGQX02xODv7vJKtnTi5r2_MBZPAWlBytgOVvUKJIVWLi21o9HVI0CLNN4dAPoSYt0wE9OH_WAwH-gtSr0DPYknavtBWiH0a782J6qX-aCnwWf6Kb-y92Auk95_5bxHHSDpP8emOzQv2GXhvgwW8hXID2dVzyKRqoqgSKjKNGsFy1B85aEXX19nO5Zbhp-lylwrNi-LzNn-7F5kYZoGZY8YJcDiq9iYouStmMMTcsr8JOZ48hvuyfQStqS7a1yzFAoXCzzwdHnLnONKjJDUHZEaJ3aqe2h_OTW2bZBeBozzGLO6AZOkziXhsoHMphqVTD0-Rm4dQtgoMby-cN_5irqnukWYat9r78cqGzmuYzzQL3UeVGOt1q0vA3Z97TpyhmfcF03uP_PTCsnCyPKMnLo_1AVbp5cxzqnVfpk9OIE_LnY6SWc4haIEArINwefJFy6dlX46jhTcnrrXyocWODj5QaWry8DpgWRhUdf0tgOB2XWc7EdKk7PZSc82Wum0Qx9rzGLtIio2Bqnzri-ERxXv_tebCt6CRMkFZZ0O4gnF657pKN0DSAbGw4wyyMfFZEL6UKKQlD6dIhqVM05AAe2KXFSKEVQ928IvDRCPVcvqS_F9HUY1qd7gExsgo0JsDtlaC7kRkMXVM-bfcKxd_lvhmAAhxiewP3snwPxk7x1TYoJSBj1fTcUVv5Q5zc-6VmTO1ZLoY8pZgXyJQT0AaYrnQ7FWCmiBsUzZ0YZ-sPm4gb1Qo1fRkxae-tCgfPzj6dAc5qGAqyK9Vb46B8JtjTZhGCS8wTZiiPAGILvizdwkUiVHWAYg632l3us0ZKB9-fH-x7P9Hpz3hf_2d0oqhNa3pj1X9t3cqN5UCOqzRd6RP-0-xWhaONR8d24zYwmY0EmjvBzc-X57A_2DKsryMliw4vvCrSAjMQ1HDCTOQsEra5XX51-xO8p-doVKVZknOMNxEybte1PHWIYfrYhnoCxcHNHY_wnT7YgKk1XCbdIh1jit6LK_a0l6KHUPdqBWanN6ron4YhkB63xOTUAGJeXh5Wp5YD8LlMz_TbNlHj7QRgzxM-1qCJ1YMT0qmqZeXRBCO142xBowZZCMrxn82LVeFPQZrvyJnKsuft7MxwWXU3xJKIuOhkuKhMYZ5PINnUtjZC_5_JCJ7AJeJfzTfSNhcs3Dn_6HzmOLJEyen_P7SfBqrR8WAuLFLwwGJgUMDPphx4SYOVXw3IVK7dIcip5-lI0V-DKoajhWpQ-ntccUx3FYQ01br_81hT6woLATXUnpBovi5qJFVVkrxIsoB_wxytmsg2YgLQe1Ke64E4GfECvgmUcUrPjnQwXH_Rr_47HV8Db5Jic8m-JmxIwGFHFH_9_gA6_xcTpGvbq1DZGVkfHEG33N0U_Ne8kJfUgn5wWG3Eb-dS4uAdUcupSPEee0hDXi9uvyWlrITnaiicet-Ch2Nm2RQ9QNIMqhLqKr-k_CTt8HZzVcuP17GZ-tgVsdafanmN1tLT0AqYSoYOksXJ_Ws1gEOGRwIq11UGxekXsTsfb5hbVK4C7cqc3u7mNBveMybrpKsCpzZyw9k8cMsqzhpat7ySq3tn3thka6Ati0RCHPZRgGXoPtBHvWKILXz8cWBSoFHvPghr_KG3o6c2OsCG0eoipN1OQ-AZvCHqx4TvwzbE3a2kp3jRA9oJoKFcvgFnIZBWL50P30OkU_21ohVfO5kbIoQ-VncI3NgMDZvr4SGmOvHCuzCT0r-Scz4tdLAhEPNZ4S3jfF-oIs7D8Bl-QuNnVDOysqly4g8GbEFA0yd76c-2dndgx5IrZS-JNb8TP8AKZxvTns8FQGf7R3TlprSx88GUKKWjnECTzPgxR_sOtXi30TUdOKqGQCXAoMjhKKO2oCXLmkuMxdpNpAValy_XuIRzFIKFb3_EOn4FsteygsP_HHHyJ1ikciRsUtWTSaUTbVXX0-OKWgST59VziKXi7y0SgAwzlf2p2QT4ovhF7wJeyRkoIp8bHM80TtyaqcemlpLdpAxwvY-3WBsVrnejB-ZHFju-GXdnEQEoRgF3_bAtp17fRBIEKMzymh4efDV_GDZQrh_-8m2UYIm_xSvXrb12lvIQZi78pKReNL67rip8d5HX22PvzePiJkmd34INnbpbHKE7JkiEltg6JFvF0TUWDjt7iakxnQuTGCgsgwmkmYSsXNFgkxor0oZSxVlwNewLcKxWR4Cjn5RL4vxcx2Qmzdm83M138HFRPgc006KNcl8baw2amFfFbaVVV3_Ix4sbmT_ZEZzNZHTzBmYJ0ZT0Nx_wFOt&opi=122715837)