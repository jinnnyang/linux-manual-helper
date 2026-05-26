---
title: play_fli(3) - Linux man page
source: "https://linux.die.net/man/3/play_fli"
---

# play_fli(3) - Linux man page

## Name

play_fli - Plays a FLI or FLC animation from disk. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int play_fli(const char *filename, BITMAP *bmp, int loop, int (*callback)());**

## Description

Plays an Autodesk Animator FLI or FLC animation file on the specified BITMAP, reading the data from disk as it is required. If 'loop' is not zero, the player will cycle when it reaches the end of the file, otherwise it will play through the animation once and then return. Read the beginning of chapter "FLIC routines" for a description of the callback parameter. Example:

```
/* Let users skip looped animations. */
int check_escape_key(void)
{
   if (key[KEY_ESC])
      return 1;
   else
      return 0;
}
...
   int ret = play_fli("animlogo.fli", screen, 1,
                       check_escape_key);
   if (ret == FLI_ERROR)
      abort_on_error("Error playing intro!");
```

## Return Value

The FLI player returns FLI_OK if it reached the end of the file, FLI_ERROR if something went wrong, and the value returned by the callback function if that was what stopped it.

## See Also

***[play_memory_fli](https://linux.die.net/man/3/play_memory_fli)** (3)* , ***[install_timer](https://linux.die.net/man/3/install_timer)** (3)* , ***[fli_frame](https://linux.die.net/man/3/fli_frame)** (3)* [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskX4G3Yl5OptzGbHLjNbfx4GLeheiSugzNMspILyHwKxHBhvd5-eCVG2NP0YTEkOQ4DkAkVD9bTHF7Et9eONrLOLRkBoq3eixLqW85b4IZtVv8KIS17y_1gyejA3ABQ2QsZw2ILAdjbPinSe8fsKuy2Xur02EMa7N51Rf0J2mbUoCVMJ7S5KBE08YNqm-qaMFmdWjdsksQG8hr5q93qeBwNdZ6a6kNx1Vt1N8Cw-iUY8CW7lvkwpTya42aNWhnW6W6IPL4WQuBJVRmMnc5P1QgKgZHoJReVAz_wG23uh_eJlwY2Ld9AtgpAh-OLssmHaYop7p78udSoXO1eGGjyMPTVq_-H_XLcMDPlTiyASgim1CN78pXDiFRt3ystIFrm80DUvKUU84XauLErB2fyWQm2Ka3ARBI4wEeaXtiHQLeeY95rDdpIhCKJYf-eNbbs0cx31CA0re65i6JBYh-dRdtNFTQCk-y9f555wez7WJZ7Wj14JLfvcXrUUOQAh0xhC6BWwjyM6siwhF7DU1-2uGEMl1_lVX8hfhLD_zJGb9wzOrWuxJ467i_ISsE7eK86fl_MyPJSkjDl1mwhb2bxJBjnEgNV00xLTdDmQGA87OQYj7SViMgeOskCGpsUWd0mat0SZC216tqxWFhAbI5X60hpbw2MUJoTIKIsQlQYcMvxmFu1JnNNFTL5t-OYaNar2vmQR4bTQSRF1W4jmrE4qBlVofv3ftBvBZ-pvvmAvWcLUeLITpeWJSXdUawOgekRgrAUpgE0fm9Jk5FctGGMAL7Njy_uaBhiOj7IxS8JrnNc8G5KhD5gtL86h18nfI5AZ8ywxErIm6U7S0vSyPaJuHM3NUuayEuG1oDy3309QGA6KSQ5yHnp0HBnvvk4PFmZO6pM1FskuLUZlq-37VbkkFaMxYS_1TZ-keShVkxpcdPCSYomukeGk8jIAJZ6yePFlBqSOm75go5pyDgoybqzMrT6yhNqN0q5PauE0o_2LdEBAhr_m4ds-9j-VYuZ_2Py6ENdIdpOgfYrFkdYapiRqLaIQGlErlCMsil9uZfXVJlXHka0wGGkYn4OpETqMDx_EW8CKSz7szuiNrUWkWz25WmqbrC6s6wzwF68A454WxQBMz7kugmzzE1f2OS0xSd6ipox97qw3sqaoaBwH0xfzYBwKVe0hT6bQd8oXrH9jzy-lzNdajB8T-yBcUs-1urgXqLdso8bI5XiKjR5Xc_RLRdAUurvQwzArjrGJR2sc70iZAIhhqXbJzSgdXqV5AW6KvxtVQI9kVESKJm4wcn9nnRs5Pg_YOmY9cw6UE8iq-iBvKQ-DtEeO6Tm--6zsaU24KEUDtUpKlm4-zY_HBKB9KbFqhqjgWrzgpA4b8W6ubcpwqaBql6-vblyOgCt3aX8BK-eSwHk2I7yFgQ_BHnDGCEFSqjtvI90Rnb6o2PUhfHmM8YbWW86MW3BWIPXmOqtnea1eb-CBCbEJheBSF2hS7G6mGmgoIcXWbDwcaxJQK8VBmUM0Tk4bKUJ_Mjq8BaMSVWPTVSlri8wkl1pMID_vsL2P3EakZCabQ-2jlEuO3ohAO4qNaZHbWlnVIi2jO_V7nV2o5BZJ-D8_xiKdJzwvDyHTcNu8xWV2Ig5EpAI_cnJyqau7AczX9IUltQY27uYJQiRcoGajItKL5LlmOhA-pQjZDBZ-Zf-NWtiEsQ51Cht2bynx7hXithm4IV50ijogwiNApWDdY4ZFRLwbEwkrVDAmwX8b9QNddjhvakR4M47jUXh9rLoO3qaJ3lJSC_Fi3W5QQ6reMUMutELq8GnxdmBYjswQiIkUeObCVk2lrvFIlo5qwksbz047IxECx0HE07XB0VtwNmWAktYqatbql4akSW3CaUqKwB2BDHzPcuDm0ErgL-x7rSfhAp69JNser3_sAyTd7b3l7Y9-VeiZaXckB42TIL4WG0EpscevOizH2kZtIcnng1uVRXlQXr1qvPR7491aApIVdSvZJMRBPO1f98qLKVPGoDR4fmrhW3R-T88WBs0LC613x626WY_-plpthtPsKtMKEGSbaFVmCCjv_WPkgcoWCgSTmTOJdne5vgbjVW-JgYOhMqid-w1fVzHjzqWAcNbxqxdO8IyRnhMlWo7TlWds5YLAyWo3VHWIxQP40XzB54gha6vv7xKO_KsWA_qW_2AeN_-WZbUHWRpzZpgtDKam1syAgmMoDBjzpaKPD-cS0rgM9fdYmu7ZOlZv-n5SxMtVSoY9crvZ1NUngY_4P2pmSgfolLFLj6vUaCouC4NuTX5B5ae8tF74Z_ClnK-bLefCTKbVrWZtiFUW15PWMcN6wKMMKL7KIW-RaxsB_dfq3TzCBJI736eZnx2J57sKOj3ytteGA3MGIDPpWMMhoBFKjRdVbdkSucjC2gboi-igujA7EBNixaTePFh8mDG4Ew9boLeqLSjNCVFOM_3m7UmOSzsUJaK-iqM9Hdz_OvQfNASgNJ52e6f51FpTtsxZEw7yMVjt8hgKlRMp&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQc1aj8OHzZI-MtwdqzdC9kmV1ROOCD8qxqm4qMBExgkAgV1HKn-gfwMeOR0p7qTKpSbbaLUcjjz6NO4Jo7KIrAm844Pw)