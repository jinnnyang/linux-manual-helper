---
title: comment_myspace(1) - Linux man page
source: "https://linux.die.net/man/1/comment_myspace"
---

# comment_myspace(1) - Linux man page

## Name

comment_myspace - Leave a comment for your Myspace friends

## Version

Version 0.03

## Synopsis

```
usage: comment_myspace ( -m message | -f filename ) [-y] [-d] [-i] [-r]
    [-n max_count] [-u username -p password] [-c cache_file]
    [friendID ...]
```

Simple script to leave a comment for each of our friends using the WWW::Myspace::Comment Perl module. By default, it will leave a maximum of 50 comments (see the -n option below), then exit displaying a message containing the result code returned from the post_comments method ( DONE , COUNTER , or CAPTCHA ). "perldoc WWW::Myspace::Comment" for more info.

-m message
: Post "message" to the friends' page (beware shell escapes!)

-f filename
: 
  Read the account, password, and message from filename. The file must contain the username on the first line, the password on the second line, and the message starting on the third line, like this:
  
  ```
  joe@somewhere.com
  ILike2havelongpasswords
  Just stopping by to say hi!
  
  - Joe
  ```
  
  The above will set username to "[joe@somewhere.com](mailto:joe@somewhere.com)", the password to "ILike2havelongpasswords", and the message to:
  
  ```
  Just stopping by to say hi!
  
  - Joe
  ```
  
  All characters are safe when passing comments this way, and you can also pass HTML in the message. Note that myspace does allow users to strip HTML from comments, so make sure your stripped message is still readable.

-y

Yes mode: Don't ask for confirmation, just do it. (careful!!!) This is for cron jobs, but normally you should use the confirmation to make sure the shell hasn't munged your message and that the friend count and exclusion count look ok before you go send stuff you didn't want to people you didn't want to...

-d

Inserts a random delay before running. Do this is you're running the script from crontab to make it look more like a human.

-i

Ignore Duplicates. If the -i flag is passed, comment_myspace will not check the profile page for duplciate comments, it will just post.

-r

Reset the exclusions file. comment_myspace remembers who it has commented before and won't comment them again. Using the -r flag resets this list (maybe I should call it -f for "forget?" :) Use this if you want to post a new comment to people and you don't care if you've commented them before. Note that unless you use the -i flag also, comment_myspace will still skip profiles on which it sees your profile link already.
The reset is done -before- commenting begins.
-n max_count
: Only post max_count comments. This defaults to 50 in WWW::Myspace::Comment as of this writing. Setting a value here will pass it to the WWW::Myspace::Comment object. This is mostly useful for posting fewer than 50 comments at a time, since Myspace won't let you post more than that without giving you a CAPTCHA .

-u username
: Use "username" as the username when logging in

-p password
: Use this password to log in (must be provided if -u is used

friendID
: Post to this (or these) friendIDs only

-c cache_file
: Use "cache_file" as the file to store/read the list of friends we've commented. As comments are left, the status of the post will be written to this file. If you don't provide this, the default cache_file will be used. See WWW::Myspace::Comment for details.

## Examples

```
Post to only two friends (will prompt for username
and password):
comment -m 'Merry Christmas\!\!\!' 370234 275034

Post "Happy New Year!!!" to all our friends (will prompt for username
and password):
comment -m 'Happy New Year\!\!\!'

Post to all Joe's friends using "joe@somewhere.com"'s account:
comment -m 'Just saying hi' -u joe@somewhere.com -p FooBar92
```

## Known Issues / To Do

CAPTCHA: MySpace.com allows 53 or 55 posts before requiring a CATCHA response, then allows 3 before requiring it agian. Not sure what the timeout is on this (12 hours?).

Note that the evolving point of leaving comments is to make sure that we're linked to from as many pages as possible, and mentioned on as many pages as possible. We want to appear to "be everywhere". Since we can only post to about 50 pages a day, we maximize our exposure by checking each page we're going to post on to see if we're already there and skipping it if we are.

To Do:

```
- Provide a CGI interface so band members can coordinate and type in the
  CAPTCHA code. Interface would act as a relay: for each person we'd
  auto-post to, display the filled in comment form and have them customize
  it and/or fill in the captcha code. Could run in semi-automatic mode
  where it'd only display the page for them if it got a code request.
```

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskW5c8PmOiN3mKWLZ6BTlnpv1MBQgrppghJlgTPvtt62IGr0vjG4ooJvaF0XJA8Z1sfxNjSNI5JfZgN9NpBcROO7t4asbnz7rt1o4pL3PXexjrWUPDr7sZXoD2zwXujElHAQWg_hCH6F2-1K8zsCxANjrzQaJ94oBznUgOupRQFr48S0yL1SYzTWKwpxsUj7MHlvx7ocaVsKUQsyThanueUnTA7_aomqVbkFRzBeehSt0EFK2QecgoMm-ZGQDvnibjtb1WrGCEy0UlfYfP5ynd7zo5JtGndWbC9VrsbFeCZcfTbp5i_HfIWSx-ZZr4Dt0qHeTIji1eUZZ4R4XPbSRexhtcB3acqv2T8grYgGK8WYq6sWuFQWw3feFy8Kg7DyR7h3DTjZsL2PkYDNTkrzhy50FCojFv6q2887KG6fJ1VM41-qy__Tds1KErTxO-cBEWQALYaiUPAZ_-CUg9X3wCnPBjWehXv0ZKgS4qEv5Tm75l3ChSyQq74TrmbAJO49xceT5MADC2IXGGMSzViwohTtZv_te6_z2JA2LQuZfoZsNkpOZ28an2Kv9NwmnuZIu6vZUGPNdHjUEqC9EZfJvIp5yDJcF7XIAlhT66BoweWekj54NmmBA--MuBFgwUeVAhCl8jlh23r_MP882LOLpWAjt-CCjVUtdy38IRM8mB5-ZLZju-uV2kXx0cwcbsABk6TvhWPgfuBFxBjjhUDPuka4eC0f4LEafBkEapbVxEek3VufJKd32A1iB_pcT6Ak5K9FuGuuYl33Zwy53AdsNX7MTVmis-iitkYBhI2i37wqK09SepUcNcJ3Y_gNZK22ieRaISOtH8h1NkQzjSCEfv60dsR9hKVV3ezpzVs0a1QcQt7Us_U6gBlL4F01ywhSae-qV8C480RO-x6iw_vzgdhNouRgC_I5mMF3QrATQbIqw-7woGT25t1m5gol5RERE7Un0MDAwgDdprSFifQinHV3IfuSPaunQ-ZohEXbla-Jz1EFf2TwNEKUAhlChgRGiDzLl1dQ442jIUG_YH1SEmTV_SIJ3XgUCPema66-eOwlEI8H7WSgEBJfiPMK12K4vCDSAWanVUSzT2gDV2Z_g-Z5RDgthxPvQ_FhAE0IBVMNr-Ze0_BZHw5dRtmCfp7JHssdqXAbilmgKJ51oINsnSmB9Oz49pVo4xa2Wppb_mLkx6_kuZ6ZI4r79W6o9YW5xAMhDQwQHO-wbp2b_1OYTwIQJpg1Y7Qed3e1nmpAuopc5GgekT8Ju-yOjRS7JDjs5NiQIXcli_PhuJ6eOQCKUuPz8owCldHFc87-3Prhh1yJfhPm-tdCOUIz6chBLVGoD723fnO_YTMHEV6gCzD-x-jfsl6r2Ts1TU5KJLgu5MZ1xDwauZx9wAFrhMjTpLq2BvmZ1FgA8nUSZyxIo0DJCYbRPR3dPIIkmGxuLws6KKALXiOAK3CUOTyEKtyGPPBkHLqw2kdL5gkFSq7uOtE_DP0FaeLnPuteidbi2kGWPbrNgbC8X_cySIb6pEx8rdwt80PT-J74BWEZoHYIrPBP9N8eVy1lOaevztBzkEUtwPkWRRKJFvAqq6OFHV3WGjYW7G0HcMZ5pGf1b1gKS1xoSFWzcCyHvWU9h3pAQqmMwN_7VOAGL0CmPcNeEdhF4fU_ZDamabDFC5NCGSMY-4UAhE329Fc4x6ezNHzngdYnj830gv0W7MT1eDrrZ1Wj--1lniJORys4T4WxMalWsOjylYGnPmo5gj7_dL507asUqbw2U2KObVqL53GlrxlDWnfbWXJJJ3yo5NLs4aH8v9hHdI6zwU4ovBhRaXpEHqYhLrpMwxBe4bfzapsQ-o3d5HKd4xM0creOEBDianoIKQtiOJgCkXiHjnG_VYuJ5ooLXm8CfOn9AXz15oj9kDL5KOcV1oW-DL5MaTwJPi9TfWgH47LtnHPz6rwDaPfqV19Y7kbjM1mf62j0i0-BBle1CRS4lFRFtpbA3QRAyvqS5yb1B8oE_Q9bu2OIjWxUS_cgHG54TesI9aop6qfgvCa2a4TxOuvE1dndUvQYi97t8nZq1m2gEYwJX62BdtloVfq7V_4My2MXkgyamwPgr1GuGvC5_khIrrZQf7ovm7DuLYAa5fyDuoR6-mxPURpWzIApowV1Kno9gZLsajZIBCTDjOEySbz1F6QMf6v6hsB11rOTfzxO8JV7hMqhtKOyGiGZhlrWAQ-7VaCWOweApIPf1Lfv5mHzLWuMVTSgeyRe8JxzkVnqI7bGtq7sZSPAA-RcHGF63v9d138H64UcXoR-daERP4UE4bkelpXcy_qHwAJ4ZOIHQSccE1bnEnrk2F26SMSMUAOmg17s9cBPnNxB9XAZr-iU8Rncd5Iw2o30jNWT5H0DCuKBVlQce2EanTVwGjx27pA1mpaiGQa8fQmn7nLQ-022cjIgagA4dEhmcPCzb9PbOICzNIZyg8SGpozWnwX_x-tGZEDZqaqDRSEcf068IAVyY_qPTbAGrHtR_dpUN0AxYpZfJqJ_hKpgThn3SQ&opi=122715837)Learn moreReplayLearn more