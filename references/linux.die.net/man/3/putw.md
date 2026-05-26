---
title: "putw(3): input/output of words - Linux man page"
source: "https://linux.die.net/man/3/putw"
---

# putw(3) - Linux man page

## Name

getw, putw - input and output of words (ints)

## Synopsis

```
#include <stdio.h>

int getw(FILE *  stream  );

int putw(int   w  , FILE *  stream  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**getw** (), **putw** ():
: Since glibc 2.3.3:
: _SVID_SOURCE || _BSD_SOURCE ||  
  (_XOPEN_SOURCE && !(_POSIX_C_SOURCE >= 200112L || _XOPEN_SOURCE >= 600))
: Before glibc 2.3.3:
: _SVID_SOURCE || _BSD_SOURCE || _XOPEN_SOURCE

## Description

**getw** () reads a word (that is, an *int* ) from *stream* . It's provided for compatibility with SVr4. We recommend you use **[fread](https://linux.die.net/man/3/fread)** (3) instead.

**putw** () writes the word *w* (that is, an *int* ) to *stream* . It is provided for compatibility with SVr4, but we recommend you use **[fwrite](https://linux.die.net/man/3/fwrite)** (3) instead.

## Return Value

Normally, **getw** () returns the word read, and **putw** () returns 0. On error, they return **EOF** .

## Conforming To

SVr4, SUSv2. Not present in POSIX.1-2001.

## Bugs

The value returned on error is also a legitimate data value. **[ferror](https://linux.die.net/man/3/ferror)** (3) can be used to distinguish between the two cases.

## See Also

**[ferror](https://linux.die.net/man/3/ferror)** (3), **[fread](https://linux.die.net/man/3/fread)** (3), **[fwrite](https://linux.die.net/man/3/fwrite)** (3), **[getc](https://linux.die.net/man/3/getc)** (3), **[putc](https://linux.die.net/man/3/putc)** (3)

## Referenced By

**[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_putw](https://linux.die.net/man/3/explain_putw)** (3), **[explain_putw_or_die](https://linux.die.net/man/3/explain_putw_or_die)** (3) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUSLshPrEIfnt66HlTdU8lxnIxLKgbCcFAbvTDKXT2ukuN6HCSG4v5KtoDUJqLnvwMbxd46ehrdFXGz0IbxtHJeHZak76vFY-rLMMJH1zLNvEcqw6wIfSnUj921rfMnzHnsCwGyHF7SRpxvvaWjuUdZpf9DOEdkQGHV7Va9pZTgXxF9iNJVKhSEcfsH62FHPRC1rpo8R-NEH-HyGy0Sg9yME4m8i7DVhhYdxrNFI6uN8Gip8UhiqkF_VPcT8Ev3B6FWu6Bi45FRhAn4_ZHAVFBVUWXNPxMpdZHAyxP0CyQhl-QWk2oXADbiCeiJAkuwMofFccoj14ZfTjytM4qwWFBGea2oK-ktXyqACLa-WAQV5hFR_nw7vbKgzmLo5jD7Ohc98D_BN8iVXZUfjYfLfPDMSBD8_Wi0EIpweNsR0rhrVFDIxG1Wa1j7pNyY5lF1kmuEy4ZhjeYWxSNXYM8w40XxTIYIY0vgiWsba0OZda9Lfa5XNEgcuvfMW7IiMbcms5HTeHdJMXacM3ol9QTy3moKe1MvoXqhFCkRe2Z2SnhfCyIOx1C72irp0h6xRexbiWcLqebKpTchev5_HvjZWbO_zWuXyI1S4d0ky_JbJYsPOHNX5UsuTKzvNVDbYy8oC1Jgvk-usfUi-k6_SeWJeBOWDPhhQ7n0Qn_3zrHqitxlejEo-lkjTFlY5yN76dK2TbJZhEiAPAHz5uGWJjaYjRKbSXxrOAlR7mP-lUTthW-Gw9oWlc7l4ewaeuJMah5a_Yl-1VLx8omU-l5HePSyHO_wPnvmBK1OBmPgyB8kjmSRA8c6A_vtDHCiO0ITnc2GWSiL_Z_aKC95pEarq6diZ2oXtxe5bFbL-1lAfLtqlxNp290hB8J-FrHc2sU4VXS7YfHsGN4NhX7-C-FAF45eRX4ZlTGPW4DPWgIGOFRdSMfS9ok-wxOlFUW3OfbFhnhGUpKdAObBhqnHh4tR9ZK2KxxGI3Q3TV_mBuaDFJcce6hiyQj4Gu-rJB3s_Lpdwi0NlZgP7oY-XpVSytTDXumyS1vIYnRWgAOFdVb0jHD3gP2GvpK75389RBTerwM20Pq1sylDR7z4jqMKIGdW5wfpbRJcT1nRNENz7UAkYwgF_baCLHHG2tfgjj1_xvkZpx_9mBsyAGZADdR5E30FfqTWDiS1HkGvk1kIbMTW2QvYlXO_WRnvuo0uerXvlsPWqV2w3bcowCDzb1esMvN4TI6-rKQQ3GBVJW7g_zfTuetNb-C1M1jGknHrFrGRK2jUA9e6Y2Nxtpu6ZWqHNV5BrWgHLsify7RPkbCBy1rnTtRw2aiOLx3bsh0nPvwgXBK1ZoMo7M0b7ZRpnYlT6BvtncUMnHpIkwqTM4Ytay3_A2lP5irAggieOqxBKVHN1BFav1PpsHHU-9RtyzYV9GatXrtxl2l9jjxXlQFK50szQyA0LfxZCK-AHRzYV0OPT2Fq8HX62QX9TLILgRJDiJKo3YAzs4vFUs2JJbOfl3lCprGQRiRZ8iMIoW--cEWxKJvdgzhP_qf60saejdxjLhA5PF2tycdy3WWBPC_KtfILLZ41cErqLjjqWk-hG86OCsso76J4OTuIgYqMUN96BQu8DJkI--Xeg6taMcT0PS5pnsKKUZdOGV5zy_apHIirWLy9LjCrdVZAJlohvr-yRRVSjU9Y08OlNnJtsma2-CFSXFvCYAE-H_vuLyTqu4ex1A0HAcruK0-jFJS1uCKcmhoGMpAIZsphb0ha1QXLDnrW3ay9Nqih2SOibC7dlfldHWOd-B-JqaPmLv6YRX9PlXsSL2ROw34Elk0x0YmTaaTtIz8W6j8OvWdOLhKDD_fmPw3h7LFv4Hyx2DiPNHY2vqKFIpl0TZT8TSkYGtj69_jixT0S-KQWdzumdLWadL0fNPUhudMzmMj0RKEMc1ndy-qUQhYGNbrG9-AivLQJBpz_i8pndhS1G5GDpzIcC84ZdzbKOAJtW09SJyd0BWWB9sFmCn4DQ7is2kgnZhn3cDKF3yj7UzMbZNtgDQ4ZHU6_m0non36hBjkV-4i7guKduKD0C9Yowa_4uTm6LxK-4WNCDZ5T1USkZBZD_bz_F1Wy8YjX3P8T3w3tlhzpztyyJYAaaOkbijf9oiS2qjjhufgXgsmBCaD5UItFKrFWIARBOBa3kGuuZLpO1TFoGXbIzng3CgVE2GeHiwOyhzdjxso59do3yoRlXNFl3DT5wdLnrzyuLcKLILDA2F3Fvk6EfJzLaNaN_tmoKDrjqntu3NqvQlLNwjHX1mnUx76hUx1QslJuGeeYbm9ppxtsEAvf0kpfMuOUuguufdvdzO2Cz0YtpGb4yiauIywK3tyahGPKzVyAvDEzLTJyq1Ev1OVa8vxpbhe2zPayEbEf_ZNYsiLLU41C2Yod5krZJ1J_pUfDoOuhE_B-oZMZ4fopy-fzZmXreWMFsCr4Dq1EVTqRYEzBJgdOTCZmA7SopylpBo8ubvFhHL9A6wSYIHOq4OIiU-VBE8vZS9Iv8RmwJVQEtw&opi=122715837)Learn moreReplayLearn more