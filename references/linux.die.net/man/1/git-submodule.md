---
title: git-submodule(1) - Linux man page
source: "https://linux.die.net/man/1/git-submodule"
---

# git-submodule(1) - Linux man page

## Name

git-submodule - Initialize, update or inspect submodules

## Synopsis

```
git submodule  [--quiet] add [-b branch]
              [--reference <repository>] [--] <repository> [<path>]
 git submodule  [--quiet] status [--cached] [--recursive] [--] [<path>...]
 git submodule  [--quiet] init [--] [<path>...]
 git submodule  [--quiet] update [--init] [-N|--no-fetch] [--rebase]
              [--reference <repository>] [--merge] [--recursive] [--] [<path>...]
 git submodule  [--quiet] summary [--cached|--files] [--summary-limit <n>] [commit] [--] [<path>...]
 git submodule  [--quiet] foreach [--recursive] <command>
 git submodule  [--quiet] sync [--] [<path>...]
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4719595567788508527)](https://www.googleadservices.com/pagead/aclk?sa=L&ai=CAQpgT6kBatGiL4eH0PEP0568YIqWp_aGAazB84yjFbGM-qDnCBABIIeJ9QFgiYvEhPQToAHss_LAAcgBAqgDAcgDyQSqBOABT9ANIwoA941gDwCdkC9S_xDOhFFXQW5uNWFwsU-Vg3PnRElOIVDNAo04EgzyhhsCrBgmv9OMOYYpIWp5oA3cHTmZsqKUBT92NzwjQ__Hs6DIee7v2JYP6e005ODCax4VQP632Wg4YkYakIhnPkEw_EbW9GQ6UyrTScq3U-7SOf1ObOMYZ0jKJo1XilGLN0-3X_7DkilOhKI5GbZbU3NFHaK0GyUoaKREACFZHwPhrVA4x_yZlXvJejT6rON2b21WhdpfSraBa1ZgGSZqY91px9vOF3fUQaFRAURbkX9fcqHABPzz5pbZBYgF9KL90VegBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOljAk_LN_bCUA7EJVqm4zBkGu5iACgGYCwHICwGiDAOQAQGqDQJKUMgNAeoNEwjhi_bN_bCUAxWHAzQIHVMPDwzwDQKIDgnYEwvQFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAQGPRQBIKMTg2Mjc3OTY0MhgBshgJEgKqUxgCIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIkYb2zf2wlAMVhwM0CB1TDw8MEAEYASAAEgJDivD_BwE&num=1&cid=CAQS0gEABaugfSVaQkfK0ccZDAcsAVVc8lVkTr9Q6x8ijlyznrplfmTOSLdTrCA7kbFVxO589mvG_XMFskdwXC1lRFVk_pSxsY-qzMhAFlINx_UKCpxofpqZrTNPWJCRMysKBbjQYVN3r5lZvPbkfiKeHsK88VISqOhCkSm8jy4RQdDX7cyJGDnWH5gZmmgdN2f40lm7oj9vl_4W5kImN_Tl5xbE_jvhMPrUB74O3AjqQIjMHICYm_U4Fuc9EjLT6g38qD5eooJoukMPlx860ZxafUTUhAMYAQ&sig=AOD64_0RVpovESdw9DHg1NV3DXTW7ypQ1Q&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D195737270780%26utm_campaign%3D23525806452%26utm_content%3D805209125162%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martarts)_tm1(martarts)_tm2(taichi)%26utm_adname%3DTaiChiQ5CLV2_v10_cYM_dYM_pic_MM_tm1(martarts)_tm2(taichi)_len_p(google)_aS_gM_300x250_29-12-25%26gad_source%3D5%26gad_campaignid%3D23525806452%26gclid%3DEAIaIQobChMIkYb2zf2wlAMVhwM0CB1TDw8MEAEYASAAEgJDivD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUuyCoqv96DF1snzMmECc55p2PWYTDDx6ILrTtTzNme1S9CJyxnsWVaeGI4WnqamXOQIFJ-4V6GsMui1EhEPmBylnUJM_mn9NsBzzMnCjcpzsWPaYFhyy-uA2BVx1ev6r5xdG3XB6tR-eS4subPzYP80q271QPAypN12JwR3nFOSY5_hQbUIauo-W3kRn5xJccZXMU_V1ayh2lpmFEzth17BXM93NUWpP_blRJ2EPDeRBG5GQwcMGq25iX_CMziCwlichh2ykgt4XrkN2xXgexXamQC_A3A5pzpytSYLyttSGcsPZ1nkX_FSgjwFBWzBf0t8oLH2oMXhvWbmbKK-Bs3TgBAR-BTYApBN3-KuPVdvgTYdwT_8-qWPqP6Y1CmvkvhqmTQSwRiXEB3SoQ_svR0q5PjgUEUwbKitDFdGVfFmPPKuSaHDQFDSkn0y5udOVAyeYsmbC0bsU9FQ7GPUMeESicKAoZdOad2E3fbphYX6ieYx7Vf0gQf_ejBlCVzUKpCkowXNLfdixzFeD0lax2vuSAIDFyRE9TD-J3SQIkfe1qOuVGzZkywxX_eL-dA3j_GuTVTet43Hj5jMcoekOGq1ckdNjmObVGCZcNnivGClvX29gn7eEnpPBmP43QaJHymhGtWlzuvS1XQfBuEklhJkZxBif4-TL3_KwaI0unWJfQJAiGNJPdoKJA0z3LR9dz3Vzi_l6v-xZWLFyiifyrQGbApIODjHtUAvCe7Z6lnZ-OcDT54t57jly86oOBrN8ZuOEfr7OqgHWzzZSdOPFQlqHHrxnb09xMWn_p92wiQDAaAKTLIwy02_J_Oz7M2WFdIt7mhMsr8V5d4o0nNWVkIupUiN555NMk_oaJ5qvNSB6yHnbH1qEnxY-ntOr0PjNZFcEkC1nKUYLqpmPmybuRvSnSm4iumDipvoo06_gHVE89t3rMWaAD5pj-QynssvNG9w2t5jBI4Wk2r0irkmSrcumz0NjQU2G08mP5Ryv4wtzYkrrGKfaEBYBqois8Zf9hWOUeyDXr_8fVdCADoiDJLgPMBXFOgn7I7XkrtSf6MMnl0pi1MKrVK9jma7QjSRLF6OpXAqhfty-_8eQ8PyHbyZpwI1U5f3nAKeV-_3dzwrvgwYb_C3Z8MrJfNPolEzyF937JtCK1FbkFZnr6XIDPC9Jp8ZhfiZFkEnAlss2ohHiZIuO4O4hznSab1iU4YvvW6mexCKgD0Yn42F0gpeq0uz55saq0PccACe2RwNHXRnAaKaxlClbHDxTdpzZLRtaOqlLl7d_MAZULQE0lGolYik1wxPdsKp5NRm5lQNDSFbHHcfttBMfAQmgVXefX9Vt_QUZyfelrtWKFcv0YmrAZDRtZOZrxWmUUkOlUC8-gFXWJZZIOi5ezT1BSdrOMkbxc5SRNfbS4bIkat_wJFdP4ZkPQDYDRAlQ854gEX3svC3iKoGPbnYfGvvPrcdUPRTJ52M47XUKMmxtvV7fXDSYmdxTmdHc2REw1ri6e5OuAxH2X-BJkOvabrlkco6MAj6hdN-EUhZ-wEnQGtt5Q39IWOxIMQPJb_pWVXYDj3UH5Oh_FzD4sk4O7S_jypUOB65t9hE4dmJSbDdP9LPXF66vNxkCXvQF37QZsQ8wWNtsP_2m9pAFoSbUkcHVb2PpaEQc9R1mEqFJR9JCvGmceoA3fkQ-1y_8y2tItpCgmF0z6h2CSv8dq4OWzgCMIz1kqJfVHSJEiLL69PpjY84bRO2nHvkc0K_k4-U41zGA151l3zYZH-JmmIt-Ry4NeT4ZuQ92H8tw6fJ9llQ0p-6vak2XbTy-HXXHXW2aOqQJW6dT7jwjMikJg8evQemY4dx5nS0cNrdQiviaewDm0S4-zs8yY0DrXOzKaGzB7lgByIppEXHAwJCo4eSmG0BdF4f_D5mC6jLZBeYnEM58K6XH2JYn45256ZWgJjym6wpbo3V6XQ2jKc5YXiksUGMdBOsI2LOL3E56ZXE5feBCCcagNmiON92FoR6k-iIWIxPROqOjlyI5d5prBq7GM0sXi4t42QGagsPCn3Z2PvQD-6yL_9j1mbzylQcETdWAtDi3zFKKhutGI6vLAoXBN1vvtENVCULaBI83OlJ0CVUGASFJD6qV6pPcSxFVjtTS8Dq1GTVjL4_T8Y4vgtHerAVMFW9_y66vOqYMSSPczeXnoP5q9_PuVHggE4jBlJGIDVCNPTfwDZ7zcsyTLMzpYnOneIEtc5bGTMChnbayPfbTYCGk-59cmlh030RCAEztgnE-gqd_ScxY7cGT5-9ZiEOAbk7BHiMMHeh_bhgM5cIVnALubkcUXWD5BPipr_dI7Xfo3NKJP7uHgCVAUuVozDl1gOs2ndEB1xF2C5mbC-O8kIRjXoq4MhYfvx86jxNM0&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQtPnlaMqlpDWr7cKV0ENwnppKgLtMqvoplSy6AUqf7Uiik0OL6b8hOtePP32Hh0gi4NvyLRbi63QAMM82KVBC65DM5rg)

Submodules allow foreign repositories to be embedded within a dedicated subdirectory of the source tree, always pointed at a particular commit.

They are not to be confused with remotes, which are meant mainly for branches of the same project; submodules are meant for different projects you would like to make part of your source tree, while the history of the two projects still stays completely independent and you cannot modify the contents of the submodule from within the main project. If you want to merge the project histories and want to treat the aggregated whole as a single project from then on, you may want to add a remote for the other project and use the *subtree* merge strategy, instead of treating the other project as a submodule. Directories that come from both projects can be cloned and checked out as a whole if you choose to go that route.

Submodules are composed from a so-called gitlink tree entry in the main repository that refers to a particular commit object within the inner repository that is completely separate. A record in the .gitmodules file at the root of the source tree assigns a logical name to the submodule and describes the default URL the submodule shall be cloned from. The logical name can be used for overriding this URL within your local repository configuration (see *submodule init* ).

This command will manage the tree entries and contents of the gitmodules file for you, as well as inspect the status of your submodules and update them. When adding a new submodule to the tree, the *add* subcommand is to be used. However, when pulling a tree containing submodules, these will not be checked out by default; the *init* and *update* subcommands will maintain submodules checked out and at appropriate revision in your working tree. You can briefly inspect the up-to-date status of your submodules using the *status* subcommand and get a detailed overview of the difference between the index and checkouts using the *summary* subcommand.

## Commands

add

: 
  Add the given repository as a submodule at the given path to the changeset to be committed next to the current project: the current project is termed the "superproject".
  
  This requires at least one argument: <repository>. The optional argument <path> is the relative location for the cloned submodule to exist in the superproject. If <path> is not given, the "humanish" part of the source repository is used ("repo" for "/path/to/repo.git" and "foo" for "host.xz:foo/.git").
  
  <repository> is the URL of the new submodule's origin repository. This may be either an absolute URL, or (if it begins with ./ or ../), the location relative to the superproject's origin repository.
  
  <path> is the relative location for the cloned submodule to exist in the superproject. If <path> does not exist, then the submodule is created by cloning from the named URL. If <path> does exist and is already a valid git repository, then this is added to the changeset without cloning. This second form is provided to ease creating a new submodule from scratch, and presumes the user will later push the submodule to the given URL.
  
  In either case, the given URL is recorded into .gitmodules for use by subsequent users cloning the superproject. If the URL is given relative to the superproject's repository, the presumption is the superproject and submodule repositories will be kept together in the same relative location, and only the superproject's URL needs to be provided: git-submodule will correctly locate the submodule using the relative URL in .gitmodules.

status
: 
  Show the status of the submodules. This will print the SHA-1 of the currently checked out commit for each submodule, along with the submodule path and the output of *git describe* for the SHA-1. Each SHA-1 will be prefixed with - if the submodule is not initialized and + if the currently checked out submodule commit does not match the SHA-1 found in the index of the containing repository. This command is the default command for *git submodule* .
  
  If *--recursive* is specified, this command will recurse into nested submodules, and show their status as well.

init
: Initialize the submodules, i.e. register each submodule name and url found in .gitmodules into .git/config. The key used in .git/config is submodule.$name.url. This command does not alter existing information in .git/config. You can then customize the submodule clone URLs in .git/config for your local setup and proceed to git submodule update; you can also just use git submodule update --init without the explicit *init* step if you do not intend to customize any submodule locations.

update
: 
  Update the registered submodules, i.e. clone missing submodules and checkout the commit specified in the index of the containing repository. This will make the submodules HEAD be detached unless *--rebase* or *--merge* is specified or the key submodule.$name.update is set to rebase or merge.
  
  If the submodule is not yet initialized, and you just want to use the setting as stored in .gitmodules, you can automatically initialize the submodule with the --init option.
  
  If *--recursive* is specified, this command will recurse into the registered submodules, and update any nested submodules within.

summary
: Show commit summary between the given commit (defaults to HEAD) and working tree/index. For a submodule in question, a series of commits in the submodule between the given super project commit and the index or working tree (switched by --cached) are shown. If the option --files is given, show the series of commits in the submodule between the index of the super project and the working tree of the submodule (this option doesn't allow to use the --cached option or to provide an explicit commit).

foreach
: 
  Evaluates an arbitrary shell command in each checked out submodule. The command has access to the variables $name, $path and $sha1: $name is the name of the relevant submodule section in .gitmodules, $path is the name of the submodule directory relative to the superproject, and $sha1 is the commit as recorded in the superproject. Any submodules defined in the superproject but not checked out are ignored by this command. Unless given --quiet, foreach prints the name of each submodule before evaluating the command. If --recursive is given, submodules are traversed recursively (i.e. the given shell command is evaluated in nested submodules as well). A non-zero return from the command in any submodule causes the processing to terminate. This can be overridden by adding *|| :* to the end of the command.
  
  As an example, git submodule foreach 'echo $path 'git rev-parse HEAD'' will show the path and currently checked out commit for each submodule.

sync
: 
  Synchronizes submodules' remote URL configuration setting to the value specified in .gitmodules. This is useful when submodule URLs change upstream and you need to update your local repositories accordingly.
  
  "git submodule sync" synchronizes all submodules while "git submodule sync - A" synchronizes submodule "A" only.

## Options

-q, --quiet

: Only print error messages.

-b, --branch
: Branch of repository to add as submodule.

--cached
: This option is only valid for status and summary commands. These commands typically use the commit found in the submodule HEAD, but with this option, the commit stored in the index is used instead.

--files
: This option is only valid for the summary command. This command compares the commit in the index with that in the submodule HEAD when this option is used.

-n, --summary-limit
: This option is only valid for the summary command. Limit the summary size (number of commits shown in total). Giving 0 will disable the summary; a negative number means unlimited (the default). This limit only applies to modified submodules. The size is always limited to 1 for added/deleted/typechanged submodules.

-N, --no-fetch
: This option is only valid for the update command. Don't fetch new objects from the remote site.

--merge
: This option is only valid for the update command. Merge the commit recorded in the superproject into the current branch of the submodule. If this option is given, the submodule's HEAD will not be detached. If a merge failure prevents this process, you will have to resolve the resulting conflicts within the submodule with the usual conflict resolution tools. If the key submodule.$name.update is set to merge, this option is implicit.

--rebase
: This option is only valid for the update command. Rebase the current branch onto the commit recorded in the superproject. If this option is given, the submodule's HEAD will not be detached. If a merge failure prevents this process, you will have to resolve these failures with **[git-rebase](https://linux.die.net/man/1/git-rebase)** (1). If the key submodule.$name.update is set to rebase, this option is implicit.

--reference <repository>
: 
  This option is only valid for add and update commands. These commands sometimes need to clone a remote repository. In this case, this option will be passed to the **[git-clone](https://linux.die.net/man/1/git-clone)** (1) command.
  
  **NOTE** : Do **not** use this option unless you have read the note for **[git-clone](https://linux.die.net/man/1/git-clone)** (1)'s --reference and --shared options carefully.

--recursive
: This option is only valid for foreach, update and status commands. Traverse submodules recursively. The operation is performed not only in the submodules of the current repo, but also in any nested submodules inside those submodules (and so on).

<path>...
: Paths to **submodule** (s). When specified this will restrict the command to only operate on the submodules found at the specified paths. (This argument is required with add).

## Files

When initializing submodules, a .gitmodules file in the top-level directory of the containing repository is used to find the url of each submodule. This file should be formatted in the same way as $GIT_DIR/config. The key to each submodule url is "submodule.$name.url". See **[gitmodules](https://linux.die.net/man/5/gitmodules)** (5) for details.

## Author

Written by Lars Hjemli < **[hjemli@gmail.com](mailto:hjemli@gmail.com)** [1] >

## Git

Part of the **[git](https://linux.die.net/man/1/git)** (1) suite

## Notes

1.

[hjemli@gmail.com](mailto:hjemli@gmail.com)
: [mailto:hjemli@gmail.com](mailto:hjemli@gmail.com)

## Referenced By

**[git-diff](https://linux.die.net/man/1/git-diff)** (1), **[git-diff-files](https://linux.die.net/man/1/git-diff-files)** (1), **[git-diff-index](https://linux.die.net/man/1/git-diff-index)** (1), **[git-diff-tree](https://linux.die.net/man/1/git-diff-tree)** (1), **[git-log](https://linux.die.net/man/1/git-log)** (1), **[git-status](https://linux.die.net/man/1/git-status)** (1)