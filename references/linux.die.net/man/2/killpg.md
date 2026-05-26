---
title: "killpg(2): send signal to process group - Linux man page"
source: "https://linux.die.net/man/2/killpg"
---

# killpg(2) - Linux man page

## Name

killpg - send signal to a process group

## Synopsis

**#include <[signal.h](https://linux.die.net/include/signal.h)>**

**int killpg(int** *pgrp* **, int** *sig* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**killpg** ():
: _BSD_SOURCE || _XOPEN_SOURCE >= 500 || _XOPEN_SOURCE && _XOPEN_SOURCE_EXTENDED

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/3204214269030233115)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CwHzGX8YBaumQNu_n_tMPjv3daKjK3YKHAaTx9ZfJFQoQASCHifUBYImLxIT0E6AB7LPywAHIAQKoAwHIA8kEqgTSAU_QDf3RB1l4Hm1RZ69hQwwjLf08rNPnycGoT0IOCAp_Q1r-LcDDdnmx6yw7J2Ft6X3VTGKyOhFKoX2FuZDgad3fRQIVncGfF7ebJqtIeV3V7aW2HdPSSnjakgS0VjS603T0emMJ7lRVGcUxiBfKYptVvjdwaQgeWgqdH-GJic2QpGZOGuBX1gJE4AuBuikUraobrzbgDJpezBzEq1oC9UNy79nnHVBnh5fKk8CZUi0qwXTuv382KElLi8olZF5d6qKobuyflQEyo9JgfO0KacQsXsAE_OTmltkFiAWEjs_WV6AGAoAH_MuNvwKoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WIvIzqmZsZQDsQlXKcyVnbTmiIAKAZgLAcgLAaIMA5ABAaoNAkpQyA0B6g0TCMzE0qmZsZQDFe-zfwQdjn4XDfANAogOCdgTC9AVAZgWAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAAAwwflAEgoxODYyNzc5NjQyGAGyGAkSAotPGAIiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMIqbzSqZmxlAMV77N_BB2OfhcNEAEYASAAEgI0U_D_BwE&num=1&cid=CAQS0gEABaugfc3Ewk37olNn0R1VqCoBPdmCJHJpkAUefQ_PYagu0HnD6RTyRcR4FHftShz9GSYJ50MA2Ou2G3duKqklQDlMUBO0NZNyMSOx9nKgRgVDE4xFtg5gPta0xrQN36iqLvCI1Hcw9cHMsFSE96zAixeUXTAB_QV1PdLNn5kvij7YILxNTrD2I7m0233J7vZ5iv0aJ5E9AFFuTHwfLyUCo63yoq27SsX1o6yFE04zgKpOqBC_BsdnavmsJzyMgTrYs_opNiJ2VriIGK93Cx1R_FAYAQ&sig=AOD64_0RiHugjoKGDL5y4kbaik0-8hfvcg&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/default-261/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D195737268860%26utm_campaign%3D23535535876%26utm_content%3D803330621970%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(simple_workouts)_tm1(beginners)_tm2(workout)%26utm_adname%3DGAbestabv4AVGcb1v2AVGci1v1_v1_cYM_dST_pic_MM_tm1(beginners)_tm2(workout)_len_p(google)_aMs_gM_300x250_22-07-25%26gad_source%3D5%26gad_campaignid%3D23535535876%26gclid%3DEAIaIQobChMIqbzSqZmxlAMV77N_BB2OfhcNEAEYASAAEgI0U_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskX9a91N0SgxLtIuNISpVRSBOsv-Lg785ZFeMhUVUq66_T2ZGscB9Wu02cKB-GRpHZAZgunucfyxsoGc6em-3fUqyD_oX9XJLPVOxi6A2ZIM7qEuqtUJzOnkqIebC7BHbHmiSKR14x8Or1RRgcigbKhtU6tqNrAjBp5CjEqjpz87LhtZ8XBZenCBdwyuVwMfpgmXThknKWvE9DkrTcKN6HY-wlnovyO4inS3Jja-_KAw6l_4XRTfNBl5Sb_azGkZbdP93WsqIm1n7eDpbTXCeH0fDYxSfVmasQ_YHBIC9j7jrJbqjEmktwfvd55u6nGuQ_V1ONN76rPIeR28Y_Qxy68RbVM1JkX9zgDrUc028LnULQjCjUobwVnw9Lw6XkenjWO1tnrQHS-hlad3M9QPJK8pbCWdgtuVZGEk4sgDe3QuvODJil2MS0WW59wm6u5LFROMTyXBQfKrh0pn3tRMkNHvaTqeSbbV5QTqf3bbv8u4wpLUvt85geRvbBuBrWG8ICtxaq2v_o-Al-wGQsqsic0iY4X0wOtFwCr5kD1aGgyuE3ZHCOMYhX75OUNZZd6Fkp-RIJjgTpLqwb7SXR9knve9vS02yLmBAjcCQO3zDOEULVWLMJ3i7QpC4EJWq_0JyNZr2q4akxxtCVPLwfCvakMYp7X8LrREWVJkpaMZjsOYSnqVyWT3WS_2p09GaHhcnlkUMcIH1P-y7i0tTh9DCqdsieFIFUrkilJH2-hzn05fikihVMhc9mJBxdkUxnFwQwHzyifdfAcEgsGWyTWVeVNcjIBlir7vrZF2aIukpGdsGss0Sy3mgz6miygmJYWKeml3vscNSV5gVxRzEtP7mYAFyvY5j818Z8c6u2F8sahu6eji7XK0nqndofTfdNRJsjSN1bPGeFyAAS6peRkE6t9Wo_OLOFsTPdsRg7q8tLSK_xRq6H6xV3hI3K2cfe2Z3q5RFQCQom7yuUTFRE_EW5_s7M3x02CJBM6JpVkcyZK9Z1kWk2rSgMGJDZxD-VqEqVMJCNl-rWzWzL9DfVhzX8UrE9Yp6SYXgFzBHFYUJZ_25gfWFIYWRbWKHpUSZm3ReQnmuMUmfz4mjdk0kp7xOe8tr2kjxSzJj1GcgPq1Cz4Kph9YICyB3aRL4TmQkwL-frPiaxBJLNDtTZhs6Vm8L6upl9T38yENtKBzd7x4-3OlMfEk-t59p5Bdk4n4OF8fetLZ6YRG4KFQUIGRBw_NH6gIpWd7yl0u7o0TdJRLoKHIi3Xjg0LwE4fCQRbzhqy68-N7_UgM9-347RTUlLDNXKfNImXj5lzTOJFcC_4DEJvFIaBnw9o7Vdu5jvuTYPnJVS5Wy4FabGLVsNt3WFJsWzMsZdGDkZ_8pRIwj3_uASwkZQnhlwFVoZv_tHfEdLCqFyiDzqwvazIeEE9dAmuWNoN5bwhas6zfgzEAZ1es_Rf4qXmmcSWXpvRuGBHI3YC1SzlC2KOSSvOSaU2DcQLRKrcrEBT_WXo0OrPpPuEN2VTUHgVI3CikaunJmqMysS0Ez5h6kHV6ikGt2uN_0fNstPYMlIZ67bI8kDyYMk93HXMySSxiidodtHn54hBybdtedqTKXDlkmv9VSCfe8aIX_3syBGS0W1Wc6yzX3ZZPjs0AbxjFGxvB69B-BA25odcX3kgP9rW-_eNnWT-QCU4oYarJ96ReP_WF5rhBo9D2ptkdKzA-rASWLz_gIr18okpEHkCp6LUvPcu4kMiNNpTNye-xhuD9o-KftckGcGYYeHiwLw4TU-gwTEHAMzEnQJqPEmVwFfff_QhUPA_rbgUTWe1ffIoJjf9S53K9ku7tQhWkphlq_IX3332pUAm79u2Hg__ft47N1B155lB6-wo6BGfr_RsPX4nqGokmHEv46NYOWv9xEGVBKZRLsYVR6cDv9qKMBuRnWjMBhJDv4CPhhBGHfDjY8Dj5A12px38pmy7ACu4Ggxr6yWq4TZFLd2LHtPcm2sNeMxYauTA0G8vxDGxNWQYQwkrvdYZs_SrS_8NyzmN3Zs2FwDeJ2gCqEHS_lbeZeezFiguCwNDFw-odfDCEwztFHrtW19_Aktq2R1y98-KjNZeziFZtIMzplWG1D7OJy1PaSuMtnxicOPkQx-cOW9z4XRec2eWok8a8XZORLPpleBCryxr5Mec8yeyUQ8-3KRIRHr5Rl6A3ntwxzxmv0RortzrEQn6xOqQAR3GSURKYp8PHJsNTKfe0Idkj_P15d0nXTk9IbF16DznD7oPX1l8SE465xLaOcjS4FBAYyvmepylWIgOc-TqpMq1heksYm7Ghjf4IFPh6BjmExRiFsDTPZuaLwywd_vD7xOBuptF0JPmPdvqn8A&opi=122715837)

**killpg** () sends the signal *sig* to the process group *pgrp* . See **[signal](https://linux.die.net/man/7/signal)** (7) for a list of signals.

If *pgrp* is 0, **killpg** () sends the signal to the calling process's process group. (POSIX says: If *pgrp* is less than or equal to 1, the behavior is undefined.)

For a process to have permission to send a signal it must either be privileged (under Linux: have the **CAP_KILL** capability), or the real or effective user ID of the sending process must equal the real or saved set-user-ID of the target process. In the case of **SIGCONT** it suffices when the sending and receiving processes belong to the same session.

## Return Value

On success, zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EINVAL**

*Sig* is not a valid signal number.

**EPERM**

The process does not have permission to send the signal to any of the target processes.

**ESRCH**

No process can be found in the process group specified by *pgrp* .

**ESRCH**

The process group was given as 0 but the sending process does not have a process group.

## Conforming To

SVr4, 4.4BSD (the **killpg** () function call first appeared in 4BSD), POSIX.1-2001.

## Notes

There are various differences between the permission checking in BSD-type systems and System V-type systems. See the POSIX rationale for **kill** (). A difference not mentioned by POSIX concerns the return value **EPERM** : BSD documents that no signal is sent and **EPERM** returned when the permission check failed for at least one target process, while POSIX documents **EPERM** only when the permission check failed for all target processes.

On Linux, **killpg** () is implemented as a library function that makes the call *kill(-pgrp, sig)* .

## See Also

**[getpgrp](https://linux.die.net/man/2/getpgrp)** (2), **[kill](https://linux.die.net/man/2/kill)** (2), **[signal](https://linux.die.net/man/2/signal)** (2), **[capabilities](https://linux.die.net/man/7/capabilities)** (7), **[credentials](https://linux.die.net/man/7/credentials)** (7)

## Referenced By

**[csh](https://linux.die.net/man/1/csh)** (1), **[sigaction](https://linux.die.net/man/2/sigaction)** (2)