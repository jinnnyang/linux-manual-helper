---
title: insch(3) - Linux man page
source: "https://linux.die.net/man/3/insch"
---

# insch(3) - Linux man page

## Name

**insch** , **winsch** , **mvinsch** , **mvwinsch** - insert a character before cursor in a **curses** window

## Synopsis

**#include <curses.h>**

**int insch(chtype ch);  
int winsch(WINDOW *win, chtype ch);  
int mvinsch(int y, int x, chtype ch);  
int mvwinsch(WINDOW *win, int y, int x, chtype ch);**

## Description

These routines insert the character *ch* before the character under the cursor. All characters to the right of the cursor are moved one space to the right, with the possibility of the rightmost character on the line being lost. The insertion operation does not change the cursor position.

## Return Value

All routines that return an integer return **ERR** upon failure and OK (SVr4 specifies only "an integer value other than **ERR** ") upon successful completion, unless otherwise noted in the preceding routine descriptions.

## Notes

These routines do not necessarily imply use of a hardware insert character feature.

Note that **insch** , **mvinsch** , and **mvwinsch** may be macros.

## Portability

These functions are described in the XSI Curses standard, Issue 4.

## See Also

**curses** (3X).

Comparable functions in the wide-character (ncursesw) library are described in **curs_ins_wch** (3X).

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXKZudP6zifNHjamrjpHNOkPb1iT8Uure3sIbxnygOv5heZuFDOv5ES3y-lQC32OWbJKWq2CVWSZKyK2B4AV9NVDhuHlbJ2I8dY_Xs1kqKP-9Q1wqex3KtAzP7U-n_u0SnBGuoUvtXzkQx2pd3WrBOZN38025aoePZbuaSzO1JE7jhdHDbVI8rEkfCNooPTkG4Hx063JgsdsyUYGcLo45uPV0gmVMKiRXzO0yMX8g0ZsXDwvNlUSBJvC2TOc40c2LKlPBylln-_LOWClAk8qZH6jnZbsIXHzRi3EAXblXlsYX4vsjGQzP3Z5jvZTrNRqLMOqBkVM0ybBbYNGWQO1YOlLaH5LK2eLNoUYIhInzRdHrqcCQCLfDOB_-NMXLw8_B_KDPGwUeZ8bYbW32pXPaU5RnSouSuoigsY6AJoZ_3N8QI-oYzxsNeo4Kx3ZGiHfbriGvxxWTF0Gk_w8amR7FvUyhDMDro88Qh2LNbLLesZsagMZd7FCOiqdKhXzNs2et3zY_BIuHUEkqYrWwqYhPcCcZCPzv9CKU8Ns_CfrJoTFa19F1NmjzfCnzeBPrrgwt9-JDcHPXmCd6O9V299bc6XxFO4Q9ZwWiP2K75Oqtp_X9KaLlTaoA8z6ziOxTWHN8SeYvS7gP3q9DO0Rr3v4T8IgTLGwh7-ayJqbfZBZGgmHZv44MNuLZ4frO9iIa-maBF7h5iXIKqFM_ektHmKTDaZ7ZHa_koo-pXpMPAAWGulCgqiCiN7dE-4_yZ_9Uy5MQHhZD58Kg0PlOGc8K5woqWPs7TkqOJqti2lrNyt8Q-QSFhhNBOkCKFR8Bn4Robfslfy-NUInJDu-wSX5jg5KXT_FHLhUIfM3YrPgW5qcJ1iGAQ-Mvp9_FoU9FXTSmkVCImH9z85SfaHq2S-Bq4KWZgWrPfOHgeyT_AuN6vuMpZai_XRchK5Ekcdkz_FNPBCAMdlG8urkTEoBwEunqDnqPxWWOt_3PoPNYhdhSQRU2mq_Qh3peVjPZFX3FR9S4K7Udjx7Lb9toIjFdDyOlXOhQE_NyXYPxMjclWIVWv4cCam3RuqlSJawD4-66KK9KoxSwj65kH6jKemsOoBBmK3Pt4Vb3DEIeV8zYHtK8vXemhsKk8pUZNzzP2xNy1or74YEgY-6rceOJjo5h8ti_g6Ei44HzR9YX0DPQq8MAmn0eIw-kVXu8VzecztGafuFWC2SPoFWKTpvpqKGTrn-PFcWULaR2-7vr5FDQFR45PPtksztrVp8oCMYDz75ZiOIVWC4R5gfFEIosEEnarbyU_Qwx8B2l2xpuJCat7dR8EatQRiXkk-r4ulovCDDQiJ24jZc4nZW2OaAgOZMIYYGENfL27-s_WZtPVhNLKg0-aPt0QVF6Tmp-A4hLE7cG-Yw_MZ64SP9g2_cJLlPbXdU6NL3497GZ6bZ9yGgxzZNN8aWUGjID-paWdUifpuaCx0-pgTWmPo77YU8XIc6x9RRaC8MmREvQ4yLe4GUgyUDpguC3172CWAvxDyhUA97Olz2nSZF0vQ1I-0yMBMmksPpquocZx8Ty4NAtcvuZflph5_6Lkb8Lvt-UjXEUZD245Ef805SW0gCffWQgFBZG0-VZQr8wba29kmw4u6rTPjCKV02dN4iCsg_vXDdVAvuqKLK8msq4raO8hzhfiMyfHBAvwGUeZ_CRJSF0vedsRfVE3IIeDmnmm2R4JCea6s-F2OSCBT5BXHOGDG6K1bYGb85pXnRi7zXSbzYpWAu_9nBElx0qZjnSMRtvNV1xA_hSZRLhxLnH88ishgrtxDmLeOU8m_xq0ZeyTbZs1JIWWnyQoUVGGsHCVIeqD5OIj6DuaUSBc_oQgKYXh_MytXQT0ezFts63qcLelr0Fr5lMSbe1G2PQrTO_7_OteNYLk-_LLRMq_E8UwI7zypsSX9FwkCkWpeS89qnTZgKQNgY5EQBj8ghNZ0Jgrx6mF6MnIMQ0BhiEQEx5sjgKyW0XMvcf2V6soOeSno0WDBLbGHjvV28uj1VSfHA4bekKbr6CGlqmt8r9wyL8OKyOYs4-n5VMmChHEjzgNT6dF4aNZDOAS0Hfop7CScJsXQtVHT-tBnIPLprRoZMQbVFjl9xDEyT0h2fqT3hQuApQlIbTmtrh0W0xntECZJGDlWg6egIAMkRmuQsVlSPmcShf8rLRLduDRnWTLYKYNoqUNTWk88Iuei5fOdCTAAt3Xy37ffkpXb49hVWMG7s3Ez9bdQFwSkGA4CNEvX9UnX5yUrKc6XX5quhKYN90Xu0lfXTJESDefinxtTg3HLthnbZnpuOgZu4bnA9jVyCIgVs1NSKLuFopafUbIBZwTM1mv8A2hinRXf8Mj-hweuuRN_hbXIwabxSs8Ar4m_sWTrJE_uEHBdMUqhXvbcosNjUbCK1SfExKO3Ds_Su9f6dv-bva68gSDy-PyV1dbP192TUJ8ptan5RtXpqaymrFhI4I84bDpovnzSX6EEoDALi4toz-fpqLjKo8aDQwKh8jzTSRvDhf-EXEGbMmnZO80s1H9U3NE78q2mFZLFAx4dSEcCXph2mIRpIRNjthVU&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaT9CQMU9BNCz_NAHzg2noND-LXVmwVy_ZDeMgCmuAoQL7m_V3V54v92mpkNA5F6OduuVe8odxCez6ILJPttoO5b9Vb41g)