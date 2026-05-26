---
title: git-stash(1) - Linux man page
source: "https://linux.die.net/man/1/git-stash"
---

# git-stash(1) - Linux man page

## Name

git-stash - Stash the changes in a dirty working directory away

## Synopsis

```
git stash  list [<options>]
 git stash  show [<stash>]
 git stash  drop [-q|--quiet] [<stash>]
 git stash  ( pop | apply ) [--index] [-q|--quiet] [<stash>]
 git stash  branch <branchname> [<stash>]
 git stash  [save [--patch] [-k|--[no-]keep-index] [-q|--quiet] [<message>]]
 git stash  clear
 git stash  create
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[Now Withdraw  
Without Waiting](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CuzwFSakBarfKKMf70PEP876-6AWSs-f6hgHo27LC7BWI1Yim1TIQASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTgAU_Q-sBscIK_SK8UiNMXuR9rCPC45Swod3EcE8xfXuQerJh7xNCwIepiTmpRAR80yjb4d7vISmzM8qyO-zDOeHYrHGoaxhbsw-ZWQUOAbrpwapuzFcyWamP8o3yu1QfTZyacNGlDQRxVzrSMxMUEk3Tze4NMpH1qMxCgA6gmBv-SrpeZMKRz47HNmbHMlXvH3gsQTxP19Zr1GDWtbvZ5D_JMwexBwr46Sm3rTU2wEteOwObBigHED3dFOBaWFynMfo6TajeVRCfcLpM36ojn8H-pY9HllLbeX5lgYfno496swATc36OJ1QWIBcKhg5JXgAf2uZKVA6gHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYy5f-yv2wlAOxCVZ0Dz651jongAoBmAsByAsBqg0CSlDIDQHqDRMIzpqBy_2wlAMVxz00CB1znw9d8A0CiA4JsA7Hj4DzGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAACAW-ZAEgoxODYyNzc5NjQyGAGyGAkSAu9OGAEiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI95KBy_2wlAMVxz00CB1znw9dEAEYASAAEgLXR_D_BwE&num=1&cid=CAQS9QEABaugfU3_Mh76z6L2F-GRBQMvMDhTxxBkX6p30xkgczr8kF0RqrF7O8foq5FIvokRkUzuK_ufXPiBOPI8cEWYuVEvRHok8DChqQ_xoTFLN0BDi1jRdD61hfoQ1Q0jhZCs566XQ68ZgWBRedL5gy-tnhIrouf0thmW0ZqvPAlGqOhikxLgrDZZhlyK57XooDIv2NJs6hoLobvP40KfwZQF8SXr2gpzEnd8H_jv0ohbwlrTVzCJEEJmFWc9cat1fzEGdF7Pnj6Rg_y4ORCiMX-bTaYbJ9HK-xqUxNGeNXL1cdfw9UF1c5Az38J27wgMGZxHurDdDxgB&sig=AOD64_0Baln0DfAvjTO9aY_2oISqjlMDbw&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMI95KBy_2wlAMVxz00CB1znw9dEAEYASAAEgLXR_D_BwE)[Try our 40% off challenge. End of day  
drawdown, use a trade copier, & no  
activation fee.](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CuzwFSakBarfKKMf70PEP876-6AWSs-f6hgHo27LC7BWI1Yim1TIQASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTgAU_Q-sBscIK_SK8UiNMXuR9rCPC45Swod3EcE8xfXuQerJh7xNCwIepiTmpRAR80yjb4d7vISmzM8qyO-zDOeHYrHGoaxhbsw-ZWQUOAbrpwapuzFcyWamP8o3yu1QfTZyacNGlDQRxVzrSMxMUEk3Tze4NMpH1qMxCgA6gmBv-SrpeZMKRz47HNmbHMlXvH3gsQTxP19Zr1GDWtbvZ5D_JMwexBwr46Sm3rTU2wEteOwObBigHED3dFOBaWFynMfo6TajeVRCfcLpM36ojn8H-pY9HllLbeX5lgYfno496swATc36OJ1QWIBcKhg5JXgAf2uZKVA6gHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYy5f-yv2wlAOxCVZ0Dz651jongAoBmAsByAsBqg0CSlDIDQHqDRMIzpqBy_2wlAMVxz00CB1znw9d8A0CiA4JsA7Hj4DzGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAACAW-ZAEgoxODYyNzc5NjQyGAGyGAkSAu9OGAEiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI95KBy_2wlAMVxz00CB1znw9dEAEYASAAEgLXR_D_BwE&num=1&cid=CAQS9QEABaugfU3_Mh76z6L2F-GRBQMvMDhTxxBkX6p30xkgczr8kF0RqrF7O8foq5FIvokRkUzuK_ufXPiBOPI8cEWYuVEvRHok8DChqQ_xoTFLN0BDi1jRdD61hfoQ1Q0jhZCs566XQ68ZgWBRedL5gy-tnhIrouf0thmW0ZqvPAlGqOhikxLgrDZZhlyK57XooDIv2NJs6hoLobvP40KfwZQF8SXr2gpzEnd8H_jv0ohbwlrTVzCJEEJmFWc9cat1fzEGdF7Pnj6Rg_y4ORCiMX-bTaYbJ9HK-xqUxNGeNXL1cdfw9UF1c5Az38J27wgMGZxHurDdDxgB&sig=AOD64_0Baln0DfAvjTO9aY_2oISqjlMDbw&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMI95KBy_2wlAMVxz00CB1znw9dEAEYASAAEgLXR_D_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CuzwFSakBarfKKMf70PEP876-6AWSs-f6hgHo27LC7BWI1Yim1TIQASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTgAU_Q-sBscIK_SK8UiNMXuR9rCPC45Swod3EcE8xfXuQerJh7xNCwIepiTmpRAR80yjb4d7vISmzM8qyO-zDOeHYrHGoaxhbsw-ZWQUOAbrpwapuzFcyWamP8o3yu1QfTZyacNGlDQRxVzrSMxMUEk3Tze4NMpH1qMxCgA6gmBv-SrpeZMKRz47HNmbHMlXvH3gsQTxP19Zr1GDWtbvZ5D_JMwexBwr46Sm3rTU2wEteOwObBigHED3dFOBaWFynMfo6TajeVRCfcLpM36ojn8H-pY9HllLbeX5lgYfno496swATc36OJ1QWIBcKhg5JXgAf2uZKVA6gHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYy5f-yv2wlAOxCVZ0Dz651jongAoBmAsByAsBqg0CSlDIDQHqDRMIzpqBy_2wlAMVxz00CB1znw9d8A0CiA4JsA7Hj4DzGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAACAW-ZAEgoxODYyNzc5NjQyGAGyGAkSAu9OGAEiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI95KBy_2wlAMVxz00CB1znw9dEAEYASAAEgLXR_D_BwE&num=1&cid=CAQS9QEABaugfU3_Mh76z6L2F-GRBQMvMDhTxxBkX6p30xkgczr8kF0RqrF7O8foq5FIvokRkUzuK_ufXPiBOPI8cEWYuVEvRHok8DChqQ_xoTFLN0BDi1jRdD61hfoQ1Q0jhZCs566XQ68ZgWBRedL5gy-tnhIrouf0thmW0ZqvPAlGqOhikxLgrDZZhlyK57XooDIv2NJs6hoLobvP40KfwZQF8SXr2gpzEnd8H_jv0ohbwlrTVzCJEEJmFWc9cat1fzEGdF7Pnj6Rg_y4ORCiMX-bTaYbJ9HK-xqUxNGeNXL1cdfw9UF1c5Az38J27wgMGZxHurDdDxgB&sig=AOD64_0Baln0DfAvjTO9aY_2oISqjlMDbw&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMI95KBy_2wlAMVxz00CB1znw9dEAEYASAAEgLXR_D_BwE)[Take Profit Trader](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CuzwFSakBarfKKMf70PEP876-6AWSs-f6hgHo27LC7BWI1Yim1TIQASCHifUBYImLxIT0E6AB9oHCtSjIAQGoAwHIA8sEqgTgAU_Q-sBscIK_SK8UiNMXuR9rCPC45Swod3EcE8xfXuQerJh7xNCwIepiTmpRAR80yjb4d7vISmzM8qyO-zDOeHYrHGoaxhbsw-ZWQUOAbrpwapuzFcyWamP8o3yu1QfTZyacNGlDQRxVzrSMxMUEk3Tze4NMpH1qMxCgA6gmBv-SrpeZMKRz47HNmbHMlXvH3gsQTxP19Zr1GDWtbvZ5D_JMwexBwr46Sm3rTU2wEteOwObBigHED3dFOBaWFynMfo6TajeVRCfcLpM36ojn8H-pY9HllLbeX5lgYfno496swATc36OJ1QWIBcKhg5JXgAf2uZKVA6gHp8yxAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpYy5f-yv2wlAOxCVZ0Dz651jongAoBmAsByAsBqg0CSlDIDQHqDRMIzpqBy_2wlAMVxz00CB1znw9d8A0CiA4JsA7Hj4DzGNgTC9AVAcoWAgoA-BYBgBcBshcQGAEqCjE4NjI3Nzk2NDJQBroXAjgBqhgXCQAAAACAW-ZAEgoxODYyNzc5NjQyGAGyGAkSAu9OGAEiAQDQGAHoGAHCGQIIAQ&ae=1&gclid=EAIaIQobChMI95KBy_2wlAMVxz00CB1znw9dEAEYASAAEgLXR_D_BwE&num=1&cid=CAQS9QEABaugfU3_Mh76z6L2F-GRBQMvMDhTxxBkX6p30xkgczr8kF0RqrF7O8foq5FIvokRkUzuK_ufXPiBOPI8cEWYuVEvRHok8DChqQ_xoTFLN0BDi1jRdD61hfoQ1Q0jhZCs566XQ68ZgWBRedL5gy-tnhIrouf0thmW0ZqvPAlGqOhikxLgrDZZhlyK57XooDIv2NJs6hoLobvP40KfwZQF8SXr2gpzEnd8H_jv0ohbwlrTVzCJEEJmFWc9cat1fzEGdF7Pnj6Rg_y4ORCiMX-bTaYbJ9HK-xqUxNGeNXL1cdfw9UF1c5Az38J27wgMGZxHurDdDxgB&sig=AOD64_0Baln0DfAvjTO9aY_2oISqjlMDbw&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMI95KBy_2wlAMVxz00CB1znw9dEAEYASAAEgLXR_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWXzbjhH3SDJsCm4nlsa4CnbYnaH1UE0n1QzgNjYhHgD7Vv750fGLLyMgsBjWQ6w3R3NagtDnu0WaELPTP0jHTGle8XniOetMwYejWrrpHHtz1GYEYtE3VotmyMoRxY59xBC-mUc9DdudYbfzvW-HsAJVAwK8A22bBELWIS6tamknL6DaP3blMX-_QhpU_SbdfAsXJEV9W-TEFxakAk2ML-ICFVWpFpPYLpE4pfEG74B8z_mENvjwvC5MmML_ZY7Squ6ZY1zNO1GYbHrTM4ddXieYp-ODDLR0OCXjIovp_5LGrSoCucMvZElTMwTKVGVui53ZjSOA-dbvsDQephWL8ijkYuRvPCs3DUVk7FPkW_qJSDs6RuRKdNdGuVMC2a_ethgtFtel-XZaiVy8FHcOiKwobKsi2PdycECvRBtz8emY0V1ZULwNRAQowcettK3Rytybb0-IchAyS-nHL1z5sdTSbOUFpnbERPGc8oB_teIe18YM9kwoJAJXNRhEJYQTsmmaNgfyF4XawJSZpVk41WYdsPsqL2k5XROGC5GVBHk5ETSWFdZ-MPUyHb7OMkewXDgYzfJmGBaIoj_CU2mAsh2jdT8PDqYoYQ_k1fCteS43QmaYvTPmOGfxXD3Bb_spMLAumPdsDAIT0v3hS5VWuurGJmTlW86XWN9kixL4LutBECK28VEMOkNFYBVJNuEZ2veZ-osLE6y379X979h9aKWKTw5uqiioFFmSs6fy8f6WlNq43EKbkJKMKaxlq0AqIEhkO0jwYQYTSRvfZTMk5GXSbG20JL4AXDXvgUtYkWE2rDcHoEFVNPY18RyZOWa5bvtjwgD7vmKax4SDD7dir1kU9Flh6ppAOK5HyKtY6PSfpqdfCGCa2fmG2DSirr55Ech4iacPw4K2JfetrIMlHLqW9k2Tqbcmgz6AprcaDoexOx64DdJH5CHtexEAXfUbrNUb6_2rQqGCyD4xtvQdBAoYSMyC_S6IxZ27uD3lddxLKgxMGejA98ZObcFYJHSze90RHZ3JfsRKjcQ9iIxUZNqOhn0UGj8Tks4y5fNk94Pyn15wmI0xrl6J0aineJcy4x7IwKhIp8Q5atrDaKzTMI_VE73WNluWv5rWspMXtLVvW3OXD2HteG0_kQxbL97Ru6CKYMA4rE7CDQ_F_0_2N584q7sbXHRA4NMeCjuNvnIMDuBPcgg10l4IV8eTksVvYC0mTtecSu7vwQW4CyX3BkgIUhawjjG-LJ8PAlZugY780bmytxNyhF3uZxMsntKVja5KesohK9VDodvLxRyXSajqHq40OY5_0RYOgSuypDrYLoci5OqVsPRaM6-IYrtI_LtwtBPmPQyUxkHs8vQ6gQfhT8MsWwL4yMEDHQZLqedW8z_OXWPnac88CfRFh-iKOrddroe7xW2pEAN3u4OIUW--iByS2xcUj65SR5Eny9qAoMH0GPD9HbFkqCufDzixItx__F231dUBEGD5HnXEZsiMpXiFrs6VYvuI79GDPSYGGEgws6eHPDI7BBm4kQVOh7fZKNdc-4mQkaG0QQFUjJb0JnVW982dfwceGV2iaFhv6vd1XIRaDqy3OY88jbfseXFQT60oGE2wexR6hHU93MbLfDpF6MwdixEZkFM9mU8Y8rVBDnnxO8iBaZFxhD_8QajXniznWj5U4AZ2dqdcStKj0n0VSfEAF7EndJ3pykCV4JVsq_TlkZcr9O42smWQOWs68z7MwqLaMMXwdF8RVYRAjFVQ5Kkp4ZKBwHzjHefhohtQCUvIMFDytY95uEdPozdI33JxeEnXbSFxylE4mUoTedbFTWL8pdM7Uyx1vuHt6JHTaDbSqw5wCRO5wn42TGF_TEkjpc720yyZjHCLmXJnbVL4ZZvwAkxgcHgtRm3x2JCXpNKKGsqg1BSF4DgybU_NDW4tEvqdwFTkQYhhthML9-BQim8di4G6pHlBiRB4xVG5WyBc2dmUeBWxTEed7FGD9S9EkpfSJ5S241ptKQo1_6gAC52ss-bG1Sz5hXalut5ed-BIkTn7RW09XXhOH0O1sn5HIk52sLSmH0gt_nsnUwf579XP3CIsnx0TZ86SGXfOnAFIHVrT6HpOiM_BoaO6dAH1JVVsJC-By2cZyKddHcfZuTGptHlvNHEPDkBunzYXsQ--OiMgCka8606JE8mWEC0WkZVwJBY8Ahbshy1X7NlElgiwlE6qF7CrbuOPDt7Lo3RlZcb3hGNO15_GkJmS1QZPm14c0-iqZOYTfpJ6-3EkldbLHhqr3SO5sFbU1e0mIBXpvV-4w3GSmrN-KRvNvc1g056zDgny64xEY0Q12PCp_GxnUzDjI-HbPbILQRSSzitoTTwZhXK4LaA-cftjcSEWNVUslfOnCO8l7J0aRWj5zvMvR7vgVg75bgpgTFFy6VeMWat6zX9e4S7dt4PDUOp6EeutnwvMHAx39P3nLcF-8AKxMq84vIGRKzt_yGHvP1vmB1nlzB1HLEgCPu-UkHMGsi6L4ad4xPCxRp1X8&opi=122715837)

Use git stash when you want to record the current state of the working directory and the index, but want to go back to a clean working directory. The command saves your local modifications away and reverts the working directory to match the HEAD commit.

The modifications stashed away by this command can be listed with git stash list, inspected with git stash show, and restored (potentially on top of a different commit) with git stash apply. Calling git stash without any arguments is equivalent to git stash save. A stash is by default listed as "WIP on *branchname* ...", but you can give a more descriptive message on the command line when you create one.

The latest stash you created is stored in refs/stash; older stashes are found in the reflog of this reference and can be named using the usual reflog syntax (e.g. stash@{0} is the most recently created stash, stash@{1} is the one before it, stash@{2.hours.ago} is also possible).

## Options

save [--patch] [--[no-]keep-index] [-q|--quiet] [<message>]

: 
  Save your local modifications to a new *stash* , and run git reset --hard to revert them. The <message> part is optional and gives the description along with the stashed state. For quickly making a snapshot, you can omit *both* "save" and <message>, but giving only <message> does not trigger this action to prevent a misspelled subcommand from making an unwanted stash.
  
  If the --keep-index option is used, all changes already added to the index are left intact.
  
  With --patch, you can interactively select hunks from in the diff between HEAD and the working tree to be stashed. The stash entry is constructed such that its index state is the same as the index state of your repository, and its worktree contains only the changes you selected interactively. The selected changes are then rolled back from your worktree.
  
  The --patch option implies --keep-index. You can use --no-keep-index to override this.

list [<options>]
: List the stashes that you currently have. Each *stash* is listed with its name (e.g. stash@{0} is the latest stash, stash@{1} is the one before, etc.), the name of the branch that was current when the stash was made, and a short description of the commit the stash was based on.
: 
  ```
  stash@{0}: WIP on submit: 6ebd0e2... Update git-stash documentation
  stash@{1}: On master: 9cc0589... Add git-stash
  ```
: The command takes options applicable to the *git log* command to control what is shown and how. See **[git-log](https://linux.die.net/man/1/git-log)** (1).

show [<stash>]
: Show the changes recorded in the stash as a diff between the stashed state and its original parent. When no <stash> is given, shows the latest one. By default, the command shows the diffstat, but it will accept any format known to *git diff* (e.g., git stash show -p stash@{1} to view the second most recent stash in patch form).

pop [--index] [-q|--quiet] [<stash>]
: 
  Remove a single stashed state from the stash list and apply it on top of the current working tree state, i.e., do the inverse operation of git stash save. The working directory must match the index.
  
  Applying the state can fail with conflicts; in this case, it is not removed from the stash list. You need to resolve the conflicts by hand and call git stash drop manually afterwards.
  
  If the --index option is used, then tries to reinstate not only the working tree's changes, but also the index's ones. However, this can fail, when you have conflicts (which are stored in the index, where you therefore can no longer apply the changes as they were originally).
  
  When no <stash> is given, stash@{0} is assumed.

apply [--index] [-q|--quiet] [<stash>]
: Like pop, but do not remove the state from the stash list.

branch <branchname> [<stash>]
: 
  Creates and checks out a new branch named <branchname> starting from the commit at which the <stash> was originally created, applies the changes recorded in <stash> to the new working tree and index, then drops the <stash> if that completes successfully. When no <stash> is given, applies the latest one.
  
  This is useful if the branch on which you ran git stash save has changed enough that git stash apply fails due to conflicts. Since the stash is applied on top of the commit that was HEAD at the time git stash was run, it restores the originally stashed state with no conflicts.

clear
: Remove all the stashed states. Note that those states will then be subject to pruning, and may be impossible to recover (see *Examples* below for a possible strategy).

drop [-q|--quiet] [<stash>]
: Remove a single stashed state from the stash list. When no <stash> is given, it removes the latest one. i.e. stash@{0}

create
: Create a stash (which is a regular commit object) and return its object name, without storing it anywhere in the ref namespace.

## Discussion

A stash is represented as a commit whose tree records the state of the working directory, and its first parent is the commit at HEAD when the stash was created. The tree of the second parent records the state of the index when the stash is made, and it is made a child of the HEAD commit. The ancestry graph looks like this:

: 
  ```
  .----W
        /    /
  -----H----I
  ```

where H is the HEAD commit, I is a commit that records the state of the index, and W is a commit that records the state of the working tree.

## Examples

Pulling into a dirty tree

: 
  When you are in the middle of something, you learn that there are upstream changes that are possibly relevant to what you are doing. When your local changes do not conflict with the changes in the upstream, a simple git pull will let you move forward.
  
  However, there are cases in which your local changes do conflict with the upstream changes, and git pull refuses to overwrite your changes. In such a case, you can stash your changes away, perform a pull, and then unstash, like this:
: 
  ```
  $ git pull
   ...
  file foobar not up to date, cannot merge.
  $ git stash
  $ git pull
  $ git stash pop
  ```

Interrupted workflow
: When you are in the middle of something, your boss comes in and demands that you fix something immediately. Traditionally, you would make a commit to a temporary branch to store your changes away, and return to your original branch to make the emergency fix, like this:
: 
  ```
  # ... hack hack hack ...
  $ git checkout -b my_wip
  $ git commit -a -m "WIP"
  $ git checkout master
  $ edit emergency fix
  $ git commit -a -m "Fix in a hurry"
  $ git checkout my_wip
  $ git reset --soft HEAD^
  # ... continue hacking ...
  ```
: You can use *git stash* to simplify the above, like this:
: 
  ```
  # ... hack hack hack ...
  $ git stash
  $ edit emergency fix
  $ git commit -a -m "Fix in a hurry"
  $ git stash pop
  # ... continue hacking ...
  ```

Testing partial commits
: You can use git stash save --keep-index when you want to make two or more commits out of the changes in the work tree, and you want to test each change before committing:
: 
  ```
  # ... hack hack hack ...
  $ git add --patch foo            # add just first part to the index
  $ git stash save --keep-index    # save all other changes to the stash
  $ edit/build/test first part
  $ git commit -m 'First part'     # commit fully tested change
  $ git stash pop                  # prepare to work on all other changes
  # ... repeat above five steps until one commit remains ...
  $ edit/build/test remaining parts
  $ git commit foo -m 'Remaining parts'
  ```

Recovering stashes that were cleared/dropped erroneously
: If you mistakenly drop or clear stashes, they cannot be recovered through the normal safety mechanisms. However, you can try the following incantation to get a list of stashes that are still in your repository, but not reachable any more:
: 
  ```
  git fsck --unreachable |
  grep commit | cut -d\  -f3 |
  xargs git log --merges --no-walk --grep=WIP
  ```

## See Also

**[git-checkout](https://linux.die.net/man/1/git-checkout)** (1), **[git-commit](https://linux.die.net/man/1/git-commit)** (1), **[git-reflog](https://linux.die.net/man/1/git-reflog)** (1), **[git-reset](https://linux.die.net/man/1/git-reset)** (1)

## Author

Written by Nanako Shiraishi < **[nanako3@bluebottle.com](mailto:nanako3@bluebottle.com)** [1] >

## Git

Part of the **[git](https://linux.die.net/man/1/git)** (1) suite

## Notes

1.

[nanako3@bluebottle.com](mailto:nanako3@bluebottle.com)
: [mailto:nanako3@bluebottle.com](mailto:nanako3@bluebottle.com)

## Referenced By

**[git-merge](https://linux.die.net/man/1/git-merge)** (1), **[gitworkflows](https://linux.die.net/man/7/gitworkflows)** (7)