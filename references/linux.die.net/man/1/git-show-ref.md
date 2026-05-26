---
title: "git-show-ref(1): references in local repository - Linux man page"
source: "https://linux.die.net/man/1/git-show-ref"
---

# git-show-ref(1) - Linux man page

## Name

git-show-ref - List references in a local repository

## Synopsis

```
git show-ref  [-q|--quiet] [--verify] [--head] [-d|--dereference]
             [-s|--hash[=<n>]] [--abbrev[=<n>]] [--tags]
             [--heads] [--] [<pattern>...]
 git show-ref  --exclude-existing[=<pattern>] < ref-list
```

## Description

Displays references available in a local repository along with the associated commit IDs. Results can be filtered using a pattern and tags can be dereferenced into object IDs. Additionally, it can be used to test whether a particular ref exists.

The --exclude-existing form is a filter that does the inverse, it shows the refs from stdin that don't exist in the local repository.

Use of this utility is encouraged in favor of directly accessing files under the .git directory.

## Options

--head

: Show the HEAD reference.

--tags, --heads
: Limit to only "refs/heads" and "refs/tags", respectively. These options are not mutually exclusive; when given both, references stored in "refs/heads" and "refs/tags" are displayed.

-d, --dereference
: Dereference tags into object IDs as well. They will be shown with "^{}" appended.

-s, --hash[=<n>]
: Only show the SHA1 hash, not the reference name. When combined with --dereference the dereferenced tag will still be shown after the SHA1.

--verify
: Enable stricter reference checking by requiring an exact ref path. Aside from returning an error code of 1, it will also print an error message if *--quiet* was not specified.

--abbrev[=<n>]
: Abbreviate the object name. When using --hash, you do not have to say --hash --abbrev; --hash=n would do.

-q, --quiet
: Do not print any results to stdout. When combined with *--verify* this can be used to silently check if a reference exists.

--exclude-existing[=<pattern>]
: Make *git show-ref* act as a filter that reads refs from stdin of the form "(?:<anything>\s)?<refname>(?:\{})?$" and performs the following actions on each: (1) strip "^{}" at the end of line if any; (2) ignore if pattern is provided and does not head-match refname; (3) warn if refname is not a well-formed refname and skip; (4) ignore if refname is a ref that exists in the local repository; (5) otherwise output the line.

<pattern>...
: Show references matching one or more patterns.

## Output

The output is in the format: *<SHA-1 ID> <space> <reference name>* .

: 
  ```
  $ git show-ref --head --dereference
  832e76a9899f560a90ffd62ae2ce83bbeff58f54 HEAD
  832e76a9899f560a90ffd62ae2ce83bbeff58f54 refs/heads/master
  832e76a9899f560a90ffd62ae2ce83bbeff58f54 refs/heads/origin
  3521017556c5de4159da4615a39fa4d5d2c279b5 refs/tags/v0.99.9c
  6ddc0964034342519a87fe013781abf31c6db6ad refs/tags/v0.99.9c^{}
  055e4ae3ae6eb344cbabf2a5256a49ea66040131 refs/tags/v1.0rc4
  423325a2d24638ddcc82ce47be5e40be550f4507 refs/tags/v1.0rc4^{}
  ...
  ```

When using --hash (and not --dereference) the output format is: *<SHA-1 ID>*
: 
  ```
  $ git show-ref --heads --hash
  2e3ba0114a1f52b47df29743d6915d056be13278
  185008ae97960c8d551adcd9e23565194651b5d1
  03adf42c988195b50e1a1935ba5fcbc39b2b029b
  ...
  ```

## Example

To show all references called "master", whether tags or heads or anything else, and regardless of how deep in the reference naming hierarchy they are, use:

: 
  ```
  git show-ref master
  ```

This will show "refs/heads/master" but also "refs/remote/other-repo/master", if such references exists.

When using the *--verify* flag, the command requires an exact path:
: 
  ```
  git show-ref --verify refs/heads/master
  ```

will only match the exact branch called "master".

If nothing matches, *git show-ref* will return an error code of 1, and in the case of verification, it will show an error message.

For scripting, you can ask it to be quiet with the "--quiet" flag, which allows you to do things like
: 
  ```
  git show-ref --quiet --verify -- "refs/heads/$headname" ||
          echo "$headname is not a valid branch"
  ```

to check whether a particular branch exists or not (notice how we don't actually want to show any results, and we want to use the full refname for it in order to not trigger the problem with ambiguous partial matches).

To show only tags, or only proper branch heads, use "--tags" and/or "--heads" respectively (using both means that it shows tags and heads, but not other random references under the refs/ subdirectory).

To do automatic tag object dereferencing, use the "-d" or "--dereference" flag, so you can do
: 
  ```
  git show-ref --tags --dereference
  ```

to get a listing of all tags together with what they dereference.

## See Also

**[git-ls-remote](https://linux.die.net/man/1/git-ls-remote)** (1)

## Authors

Written by Linus Torvalds < **[torvalds@osdl.org](mailto:torvalds@osdl.org)** [1] >. Man page by Jonas Fonseca < **[fonseca@diku.dk](mailto:fonseca@diku.dk)** [2] >.

## Git

Part of the **[git](https://linux.die.net/man/1/git)** (1) suite

## Notes

1.

[torvalds@osdl.org](mailto:torvalds@osdl.org)
: [mailto:torvalds@osdl.org](mailto:torvalds@osdl.org)

2.

[fonseca@diku.dk](mailto:fonseca@diku.dk)
: [mailto:fonseca@diku.dk](mailto:fonseca@diku.dk)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[Now Withdraw Without Waiting](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CGsOLQqkBauP3PKrW0PEPlqGtMJKz5_qGAejbssLsFYjViKbVMhABIIeJ9QFgiYvEhPQToAH2gcK1KMgBAagDAcgDywSqBOMBT9AFCOwupY6Je2808A1mRiYWDvN1RmRC0l6cx4ZM2MjFRTHa_hau4b7weImgTlFSLX9f7jRD6awaaOxgUZHjTwJHKAm2nn8Iu8ky1HpH-Z6BbFBfWc-taM-kDjeXIj1AX3rINWVbxCbZvmCYUxFdcMkphaATv1hLDYMO26sgM_wZ7btPl9XhldjZthpmjUZQDPHi1AYrYRoHO3Q9vMXIEnZ5Kxe1eM09PDNV9ZuPoPigJwrLEAgQMrj-baJezQNyUHF8TcvxWFC5-fveR5Yl646m-RrowhK71HBHssYwGQzozp3ABNzfo4nVBYgFwqGDkleAB_a5kpUDqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlitsefH_bCUA7EJVnQPPrnWOieACgGYCwHICwGiDAwqCgoIjt-xApXisQKqDQJKUMgNAeoNEwiwp-rH_bCUAxUqKzQIHZZQCwbwDQKIDgmwDsePgPMY2BML0BUByhYCCgD4FgGAFwGyFxAYASoKOTI0NjQ0NTY0NFAGuhcCOAGqGBcJAAAAACAY8UASCjkyNDY0NDU2NDQYAbIYCRIC704YASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMI46Dqx_2wlAMVKis0CB2WUAsGEAEYASAAEgJV3vD_BwE&num=1&cid=CAQS5QEABaugfa-OKVyWC4g0ZVz-4VVFupnvvi__rimZLlYaSpbJA_TkEyCuQxo2JMDdaW14TsqtMz_I6v2Yz_dVBdbRHm-zqGTxLssYYgy5_CttlzkRz-sowrI6Yp8Lai-HfYErZlxa5liVmx7NvRFx6pbDA8PQr-EV5vGaO5WcgGzBAUi2CKNq7HNqRjjja0h7Jd5m0QPgEvI8SPlADMVF61Lf9HvecaQ4hEZl5AfB_0Um4-skffcy5FRrCb2eN3uD2_NY3QKr9piOQ6qdhBCqoQzga-XSPQ0ekSDRkNqmtyF-rCr7O0TPGAE&sig=AOD64_1jRGF-weEGCVsfzYFplj9S8Zp3bA&client=ca-pub-5823754184406795&rf=1&nb=0&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMI46Dqx_2wlAMVKis0CB2WUAsGEAEYASAAEgJV3vD_BwE)[5 reasons why people like trading futures with us.](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CGsOLQqkBauP3PKrW0PEPlqGtMJKz5_qGAejbssLsFYjViKbVMhABIIeJ9QFgiYvEhPQToAH2gcK1KMgBAagDAcgDywSqBOMBT9AFCOwupY6Je2808A1mRiYWDvN1RmRC0l6cx4ZM2MjFRTHa_hau4b7weImgTlFSLX9f7jRD6awaaOxgUZHjTwJHKAm2nn8Iu8ky1HpH-Z6BbFBfWc-taM-kDjeXIj1AX3rINWVbxCbZvmCYUxFdcMkphaATv1hLDYMO26sgM_wZ7btPl9XhldjZthpmjUZQDPHi1AYrYRoHO3Q9vMXIEnZ5Kxe1eM09PDNV9ZuPoPigJwrLEAgQMrj-baJezQNyUHF8TcvxWFC5-fveR5Yl646m-RrowhK71HBHssYwGQzozp3ABNzfo4nVBYgFwqGDkleAB_a5kpUDqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlitsefH_bCUA7EJVnQPPrnWOieACgGYCwHICwGiDAwqCgoIjt-xApXisQKqDQJKUMgNAeoNEwiwp-rH_bCUAxUqKzQIHZZQCwbwDQKIDgmwDsePgPMY2BML0BUByhYCCgD4FgGAFwGyFxAYASoKOTI0NjQ0NTY0NFAGuhcCOAGqGBcJAAAAACAY8UASCjkyNDY0NDU2NDQYAbIYCRIC704YASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMI46Dqx_2wlAMVKis0CB2WUAsGEAEYASAAEgJV3vD_BwE&num=1&cid=CAQS5QEABaugfa-OKVyWC4g0ZVz-4VVFupnvvi__rimZLlYaSpbJA_TkEyCuQxo2JMDdaW14TsqtMz_I6v2Yz_dVBdbRHm-zqGTxLssYYgy5_CttlzkRz-sowrI6Yp8Lai-HfYErZlxa5liVmx7NvRFx6pbDA8PQr-EV5vGaO5WcgGzBAUi2CKNq7HNqRjjja0h7Jd5m0QPgEvI8SPlADMVF61Lf9HvecaQ4hEZl5AfB_0Um4-skffcy5FRrCb2eN3uD2_NY3QKr9piOQ6qdhBCqoQzga-XSPQ0ekSDRkNqmtyF-rCr7O0TPGAE&sig=AOD64_1jRGF-weEGCVsfzYFplj9S8Zp3bA&client=ca-pub-5823754184406795&rf=1&nb=7&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMI46Dqx_2wlAMVKis0CB2WUAsGEAEYASAAEgJV3vD_BwE)[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CGsOLQqkBauP3PKrW0PEPlqGtMJKz5_qGAejbssLsFYjViKbVMhABIIeJ9QFgiYvEhPQToAH2gcK1KMgBAagDAcgDywSqBOMBT9AFCOwupY6Je2808A1mRiYWDvN1RmRC0l6cx4ZM2MjFRTHa_hau4b7weImgTlFSLX9f7jRD6awaaOxgUZHjTwJHKAm2nn8Iu8ky1HpH-Z6BbFBfWc-taM-kDjeXIj1AX3rINWVbxCbZvmCYUxFdcMkphaATv1hLDYMO26sgM_wZ7btPl9XhldjZthpmjUZQDPHi1AYrYRoHO3Q9vMXIEnZ5Kxe1eM09PDNV9ZuPoPigJwrLEAgQMrj-baJezQNyUHF8TcvxWFC5-fveR5Yl646m-RrowhK71HBHssYwGQzozp3ABNzfo4nVBYgFwqGDkleAB_a5kpUDqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlitsefH_bCUA7EJVnQPPrnWOieACgGYCwHICwGiDAwqCgoIjt-xApXisQKqDQJKUMgNAeoNEwiwp-rH_bCUAxUqKzQIHZZQCwbwDQKIDgmwDsePgPMY2BML0BUByhYCCgD4FgGAFwGyFxAYASoKOTI0NjQ0NTY0NFAGuhcCOAGqGBcJAAAAACAY8UASCjkyNDY0NDU2NDQYAbIYCRIC704YASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMI46Dqx_2wlAMVKis0CB2WUAsGEAEYASAAEgJV3vD_BwE&num=1&cid=CAQS5QEABaugfa-OKVyWC4g0ZVz-4VVFupnvvi__rimZLlYaSpbJA_TkEyCuQxo2JMDdaW14TsqtMz_I6v2Yz_dVBdbRHm-zqGTxLssYYgy5_CttlzkRz-sowrI6Yp8Lai-HfYErZlxa5liVmx7NvRFx6pbDA8PQr-EV5vGaO5WcgGzBAUi2CKNq7HNqRjjja0h7Jd5m0QPgEvI8SPlADMVF61Lf9HvecaQ4hEZl5AfB_0Um4-skffcy5FRrCb2eN3uD2_NY3QKr9piOQ6qdhBCqoQzga-XSPQ0ekSDRkNqmtyF-rCr7O0TPGAE&sig=AOD64_1jRGF-weEGCVsfzYFplj9S8Zp3bA&client=ca-pub-5823754184406795&rf=1&nb=8&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMI46Dqx_2wlAMVKis0CB2WUAsGEAEYASAAEgJV3vD_BwE)[Take Profit Trader](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CGsOLQqkBauP3PKrW0PEPlqGtMJKz5_qGAejbssLsFYjViKbVMhABIIeJ9QFgiYvEhPQToAH2gcK1KMgBAagDAcgDywSqBOMBT9AFCOwupY6Je2808A1mRiYWDvN1RmRC0l6cx4ZM2MjFRTHa_hau4b7weImgTlFSLX9f7jRD6awaaOxgUZHjTwJHKAm2nn8Iu8ky1HpH-Z6BbFBfWc-taM-kDjeXIj1AX3rINWVbxCbZvmCYUxFdcMkphaATv1hLDYMO26sgM_wZ7btPl9XhldjZthpmjUZQDPHi1AYrYRoHO3Q9vMXIEnZ5Kxe1eM09PDNV9ZuPoPigJwrLEAgQMrj-baJezQNyUHF8TcvxWFC5-fveR5Yl646m-RrowhK71HBHssYwGQzozp3ABNzfo4nVBYgFwqGDkleAB_a5kpUDqAenzLECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOlitsefH_bCUA7EJVnQPPrnWOieACgGYCwHICwGiDAwqCgoIjt-xApXisQKqDQJKUMgNAeoNEwiwp-rH_bCUAxUqKzQIHZZQCwbwDQKIDgmwDsePgPMY2BML0BUByhYCCgD4FgGAFwGyFxAYASoKOTI0NjQ0NTY0NFAGuhcCOAGqGBcJAAAAACAY8UASCjkyNDY0NDU2NDQYAbIYCRIC704YASIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMI46Dqx_2wlAMVKis0CB2WUAsGEAEYASAAEgJV3vD_BwE&num=1&cid=CAQS5QEABaugfa-OKVyWC4g0ZVz-4VVFupnvvi__rimZLlYaSpbJA_TkEyCuQxo2JMDdaW14TsqtMz_I6v2Yz_dVBdbRHm-zqGTxLssYYgy5_CttlzkRz-sowrI6Yp8Lai-HfYErZlxa5liVmx7NvRFx6pbDA8PQr-EV5vGaO5WcgGzBAUi2CKNq7HNqRjjja0h7Jd5m0QPgEvI8SPlADMVF61Lf9HvecaQ4hEZl5AfB_0Um4-skffcy5FRrCb2eN3uD2_NY3QKr9piOQ6qdhBCqoQzga-XSPQ0ekSDRkNqmtyF-rCr7O0TPGAE&sig=AOD64_1jRGF-weEGCVsfzYFplj9S8Zp3bA&client=ca-pub-5823754184406795&rf=1&nb=1&adurl=https://try.takeprofittrader.com/funded-trader-TPT-7-reasons-nf40-4-0725%3Fgc_id%3D23400954925%26h_ad_id%3D%26gad_source%3D5%26gad_campaignid%3D23391686850%26gclid%3DEAIaIQobChMI46Dqx_2wlAMVKis0CB2WUAsGEAEYASAAEgJV3vD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVNW3vYuz1dOHlWzjWxO7uuKRly75bGfhqtt8O5CDgo0aIfhF5cNaQFh4MKowBYeARv6DBKe76f0FW7RzUSDhGiDxxS6LuxXt5Z3QHIrjbXjMjTpehxJZeCF-lyKntkrFCQY4NXb-QWeDIyINDY38gbRLv_n9lnpe4nPb_VpMGblUnTGjVCOV0wjYy6IVZ_H3Jf_w6IB9xA0fOoDmIED0e3pBiXnWG9slujey6RB6TAxWqh4a8IA2bxlm26_01KSGMHYi9JPxaWzCQ4jBhG_udnkFOSvmdXvwaQWNuR7QgzesNVTpvDxsmil5JcxQRyjtMuvsq6PdYPeA4TLsyN95xoxu0K8RIT3TRiffRO_2taqN3rrp4kITF3RgF6cafIu6GGmYqp4REmESanvu1tTOZpu18wp-2pJDOInWpxAFEABTgZA3WGEJVP3sZDS07ots-4K5sR9GdlQpqABzgSZaR-mWI2qgj0SJgFG-nY7_71y4glESVibIEtqA7zXw4IVgG24RjduaOGEnDZaNDXSAhVx9e80SiW2FjM2tF3xS6IKoyLNSdPTkllBwC7OEs6Uv_YI-p1uhSvsaWjQEyfy2CVvCu8BAXK0uVGxNMf-ewDUG2h770djeuAZtP9wQNd1QCBi4YC8Wd1NsjthEckxdvkcz0GeZP8nRNS25GU4xm_gq-Ep0ZtI4lBl3Cx8LXw8DLDTVdVInKcNGpOopbwSk6T1OEgqHo1o9_uV1RSwH-FhfED1bZlvefu3ThBPXF0gXUxrVNehpEeEhABzJJx83uZC5c6y6MyQ1lJkrN6rI_7M_4KdaG0npZIVsIxNLvTWjp8j3uSifbQODhg6iYdz-ace56N9oqvaLyNBVB63LIFOyLYOVz27DHB6RcESZVmvxdk1MLxPtCUhWHakjYbDk7RVagADERBR42rmzRq5B2V9FoxAAWkyla0tX2KJlu5yJJWFhCKM4b1qBKB63rbTjG_P45IXaiRnYocVOFDuzD7SVKOadtsHhi2lV20AvWpxGriv4vheVJem7iuc0izJ1_Vjf5MGsaeCDcClsOAn6tTncPMveDsTRvIC2t8yV8KTYl7djSTOOprV27ao3dgxWVZWo8TTkuxAFSMf_dZAdN1MOeQkJ_71HsQjc0M3dLzjZvFyNmZ4C4_ZHw_n7hMeI5R4tSkqS1KAbZDZ-5kBUmE9G8nZhlQ71Chaez5Ggvif16amwtou9TKKVOWzeEsowWszNfdPRtsPv-XktvV9FVZJ4xRxBicg6VwNzMHj1lPba0XM5ba0oICuCz6OWtQ9qBQT4qpcHbOSZFNYlIBVq_livjAVZNQdvifl9FozNSQFvr7QTZWX_-q9VBXAUCIIPaXusFLMTt2CacyvRphKbmeN25Rcb1UcD-_0S_Lp__6FNGY-ur_DHF3DwuhliBF_sSvKc7oxAMTCTFU26L4zzjxWGykLlU35NUSGrBNMgnKLI_pPpjwrAD1nKhh1sNUMQ18O5OfY2gmv5eLUvPeM32AAFmRJC-I25VJkgFVlwILj1Gqu7Ilme_9Q1i09zy5PttdreFYBKdZxULpAvXyT7nK49HvJLw162C-yePCwossWLm3onOn4j_q15CHX51nmLaFn5NtpzAp8ohrxve0aDAaxEaTQ0D06i_EKke378Dobngv22KjhNCO9vFEK2ejQEgLHNwi-JklZ2WbAz66V-geArSUCl4KCDBStqoJ20xqWQzrzwbEJbbE2zwT2IsPQigKcokOlQ3ukKKVbtkEq9bS3WbNKbloZMQ69le2qr72v7u_AOWGPl0aZC_X6zAM7ZBdBLayvhdDTqSXs2l-0QBhiQSvcRyXjrPNHu3cHi1K4UM-QAHrP5D0eluGX38xUjDHUCs9FbCcN4udaUvBwm_S5bRk2goMl0_QK_-eOkzYtaLaMFN3uQMocjJ5jOHxhM8BfGk8etQtGVJuZM0iR49V57nb5k8qkwqbqcYpi0PNY-TY2xzsGlNoxXcnxuHDxMVuP355_OcoxoTQ3C9FV_22GwI9_3ub7Xmo16qEjLS8eO66yMOvFhjfUPmeBOclEeVeZJWg2AZv9zPm1KG2Fcd_zFPswAJ2sHi0LhREPMZ2KGNGB0C99V0Hy4-R_Ty9rJBiL19uYN4WIc8X9wB94f8F0X-PvnXhwq-_2JqXo3jTQWDvl32rahaYMDs5oEM8LyVHM8oUZG3zzzSsxMiW7T-UblStcSUXiLyLpxCN70veAVHeGwv4hBlgozIbxeO7lj5P30JL0scnnfZfwoEVAtzv9GrUBVP9-D46OXjqeRMp55f4WrzVYsgSdy0rVsg_kPywrkEd4svJRRBUtOicCSzseYUA20KsHBegjX__-3wb__bTeIoOIWelwKuqAoV9Ow97URPQSbaf5R6PTWuh0vziRNLBs3Uhv8h2oyQN3Lz7KI4MUu1fTsezsuQLC9-I2sVtx5WWLCaoMmYt6VppNnkDPXX53SAxlk9s79PKu5ApcaldkokuBKDjHJFJcidwK8tu2TyEY5QAcRBm7Lo2e0_6ujEBBJZ2Qm7pGr74odPt8EvhZcRTODMuqozHyrblhkqUpc3hNSDJY14iSz1CaRzk_Fx9fAu-cnrHJ_1bIsKSgf6VhVENwDkC-qPZOHI27430J-zLytpUECh0WVmZ4gOBm1h9SQ4KqIAoc942B0bnxyj3lIHFm0bh7X-hEqfwCAYSrXTaPhQznfKBeZ18soh4K2_AHfVMuSY-QSNZ0MD3fg2hUuRNPnmcKtQykudNn89Fg8PUCIP9ZMhVI612rLrSc0XWkUgPMt3OAzYEEDRoHpm11aX1VdlFMVkcvFk1ZtWdpw&opi=122715837)