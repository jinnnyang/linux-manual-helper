---
title: git-tag(1) - Linux man page
source: "https://linux.die.net/man/1/git-tag"
---

# git-tag(1) - Linux man page

## Name

git-tag - Create, list, delete or verify a tag object signed with GPG

## Synopsis

```
git tag  [-a | -s | -u <key-id>] [-f] [-m <msg> | -F <file>]
        <tagname> [<commit> | <object>]
 git tag  -d <tagname>...
 git tag  [-n[<num>]] -l [--contains <commit>] [<pattern>]
 git tag  -v <tagname>...
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&![](https://pagead2.googlesyndication.com/pagead/gen_204?id=xbid&dbm_b=AKAmf-DoK0asMsA3I8ItjnKYXqhHbV05HMYq1cFfmFFLB8i-7jV6UuMwOVBeglBBiasyBSdgC6w5Gbzc_sUIQk_XoHP5UpNGpcE7lfSdRdcpviFq77uMZQM)[![](https://s0.2mdn.net/dot.gif)](https://adclick.g.doubleclick.net/pcs/click?xai=AKAOjstl38km5BRgA8uyghm_ZQ7zm09bNE07ALb0ZFp4Pc8WvwOTWtP_6CV0b88Huxv1ePbRiycbnkejLTxdR119W5TcizKG3mA5lyv9MsatiOV7NxNsKLIy4VF-AEl9jIaSaPESqclCkVz9zZzX1rQDWeE0fuVR49xq1f9n99J9pMZtkn4uSfs3DTqkr8U7NwbBn6bzDetR6PV1DUECMTLflD8rk_zdIRJIfS0bAk5yaEhBVN3BiBf1GgOk_a45fQSX3aWSajDVTADYEd5gOHw5PxD5YtYUTaFoCdpuZTPoL_PVlKMMg70IMXpxG0hy--tPtJ_fzNRyFi2HE3t4VTc66fRrCLGruRYJQuy_US7ag40qNQvC_oxligq3Gspt_M4N08p1P-J0TmFccvr69etVf-xdJP-XrO8kbcauAFyCvwWC06X1QorWWx6D7x8jWxKNrue9KJi9kX2uN2yfnCCjPdHRotAFQxra8CrY0inm7w5dYJm8hH6AOnOQdhrfpcz51sq5jj6TFh9svuXCIVQhcnd6IUv6j7w9K2soCayy52YWkFJ3T3qUZP2xZRHOV0fco3cIiKtIwZ_AXh610htbFanCmT7NnN7NBeGabH-2R4Y_qPhkgvQyz6_ZOpnQV_MZ7xFqrQvmrXmOIaJem7xRwvgcDFAB89foKop2OkuFjS-1aUed4IGhRxSj2YZbMGOSFs8sLeZXzAEh8vf7egUEXnuOu_eg0SeJbkEi3cEQhU9zxvw1hRwJoa4qViUDCCFb45pVAv1oztww1gZGbq9KfAxQd1WP8Luj2eiyUf_vuBM7yulH_Dj52XhdpGna3W0VqPxgjR9kHnrLADc8sccO-mcyBNonzE94eu-XKlf4LwLKbncGiEx5fpZ4ahltsEsMmWDA9dO_vyyt4FFGEXRlcqkaKox1tzKgXbCiXKEGuqjs3B9KigDpFe0QlgO28dcSuOHhhf4-5fyQA0aISgrPKXt5NtzILWGF8c5iHHx8irncoX2z0NTTN_W2okfw8SpLkKX_HHs4zUD7jjyfe425i-a-5szAtHaeFx2i37aK_aV9zEHNExCQDTJJznE5brHIn4i5jgZBYaPmsueDQg9w97_zQV-cobk_71AjoTIQRUzh2nmpMCmceZnA5EPnSSPSft0hYjIKsPo7KweZZaxyhe4lSkvxcbTl3xqo2VCcx-TWEXkEtiUIb5dL2ZHwRYCfHTySnq64bNhDbNSuCI40fp_HDBBhq4z0SpvpaWAIcQL7YKHJMzuWRuPil07BjRE0NwUlgdoLnz1ABr2YkWrNrWUcCnS2c84eS8YPj4PPIjBCCT_aOnNTmj52PV8ZkivsAgAPiEzT8HyPxQB_cAE-eDhSprXjwyrtCdJFRWpYDIeKyuskh2oTG-CFHzDOck6J7qzHZYkUVRDj8KyoARbd7saG922XmKXOGAbRK4eaCe7cfygZ5VP9YgtwSXLdAt313DzNZyFPgSfjOp28iKQNGNBweh5zujIJ260sgmEauaVrLOtfZh3VHH2Hr7bRmzGHrN2Sixw_X0FA33UyBG-YppyDcm0ASPiRL7TGFzT_cJ1llnCJiAU59340GXo7h61ir9fCxAMwri-8KRddiJlTMY3u5QGiTLHX4f94swPIIcSOP1ZNhPZSiN7ambx7aBUZKcS2nVggtm9KFD0xCOWSNEKyDJwVvmwSQXFO-uuejYJe6TTcxm37Q92JgNKhagSyYOa0qYhT4WzD0gYAuHE8BHcnfeeIEKy1OWzT62VI_ad2uvZ63vDyDoimUXrNIkEpyz5NkvgUJEX6hoJDSoGUvHdRwaFmHTxihirCBQQci9Q2_AOVCxWfjpDVFPdHYPW8z97Hl0Gu_J7dx2fKv7e1&sai=AMfl-YQJR_vlNuG3Ug7t8sdSIoTbXu69ojlczyRhXwYIxsfKjFkoQd-6dcyMDCqHpfLsfoxYlWPFv-bH8ggZQp9wqr2rekvZDfar51Wy6I44IJc7rQS6BrpgDUAMMXNqHd3tSbqaOasWLsioZA5Nuv4Cx5NiYmZZ4GyU_A5IegtD2L8_0Wcx4NDn1k1PbsImBRn86zK9JfoKlWrDP7dbQAc7g6zcAIqk5zx1Hi9AN8NT47v8ioQDM5NQsVB1fBX_QjFPxRYI5NSYgHpeyTKzVAa7GASVXKQ0QgZ-cQZb5A19SQ9B4of-zoQ3t_p0i1x34NQLhLWL1jLY_2ZGWDOCAoUasi19xHo_cp6WSvhuUZxy3yFDzAyhrcLEJ0VJiVRsC11pIEeV-Jmw0HblMBsnbe6e8hX3Y2WjWaMUKrXJfLWv6F9YuzAXol7r0eCUHd-RTxIcoT4edOlV0tNIhsns1BGgVasneIHdXzfNd0-36jBIrPkWmhUMDEcUJNkxYyQt-MkTycMqINfp8HMdc7QJ5o2mrDn6IbH7Cz3i8a-ZhuUI7xiqz2o98icaj3Xpl-jYQV8fZCHDlVExAK5Snjsfp2V5etZcWb7DOe1hOc2oJnfbopyBCEFgfuuy2DP25p4741qU5DBb6zb1xAABdvXY3jjOmQuPEiPhWGSci46k_MnuSyMKrJAUEgIxBv3C9A9aO6txLMkbfKB8bcHMHQJww-BpZ2zIEGEkK7hHWcauEXekgJxEnSNeAmipHQpdzWLJ4KVQP_UeNmsRn3T8dk1q1nGd49wj1zhG1DVQjH8xpqnz5VEL8hwJsf8&sig=Cg0ArKJSzCPaT5lv0mxhEAE&fbs_aeid=%5Bgw_fbsaeid%5D&urlfix=1&rm_eid=%5Brm_exit_id%5D&adurl=)![]()[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWU51CuarDoNbWsMbDF7Cb3ymh3_e-jF9r2yt_rrrKq_ohqrcjWO03ouqbOCvn_Lx5Xav_MPgqRyaUMeObHQGps7mG1QGCPBugD6MrVwXj_fSqmCqlWjBMV8uEtIMi2JujBYnF7owfAo_ZuAvtptH70agHYEn88nq2HWwsGn3uaNdEiK80vMHuY4V7dSaZWsGv5kK4ZLT_LOqX9Xavlj10lTm9Q0hv55HDnolpPUb1oG5uP-yPfaN4IUJYQucM9PZbRYGkUge66ta_Wh2H9egrkfJehEjX2SZH5L5Grc-MnFATRTlGZ23lLElwqrlKDONOdYBrp5EvakTp2UVcW7s82iDYJRDqofabmS-eKgtqZJy8o1JfU9gwaGj8QiRJ7YaopBJr9EQkYGJUkwTrRZSi8IvVAiJBUPqjEEHnJpDpPwpakcrRT2AMnUsXEeunxkSL0lk519DX-dfZek2yMNzMcjtaCYKA9FtalwQsmBILtMNfhTSTWq52hRKcb-i1uGHcmy8AgNtJRIvIqKE2ugTAJSfm6gmLyWRkjR23GkOBJPe2f7XEODYebNtA2DAdjKLL7R67BjBEOoRJSHS_pOqiJXq3vFiXasyrFyzzKWJAgujx3uOO6F05dM-Wmhd1fbbYZqbZ5aJg9-0Wgo2E2wodZJLt8C5Ao5LRXVpqsQ3LQswX1gnDFhruT16PmYIgTBd_0YJA2LvmpdZA6JJza-6KTNnLUa0c_iPuGke-72QkjLZ1M1jY4s92TT9qz-l34dWayTggQZ8I5bo2C8eQQtXq4ANIDfnnsqwRtGSJTGApvLuXuXg3zGWHLfy7vLVZtt_5vIGMHPWVCVyJynWDBddhyMiGUZ6IDiZ3roMYgfbTwkSsJVB7v4bjRJpnIt0YqsmuZo_qLLIC0ArGUyYbtX9mw2yhq8x4EmZzjyfpChrUaQGr2XORc3DwdmHH3M9nBsZV62PZoS74UfFBunsAVnfujNpLkkM5KQQfgR5lZNgjZjkneOFb5c4Lwc8_YtXC4SBjPTn_HZolQcMNiQJk94Tw8cT452BZAJ4iEa0MBaW6dKFA7hG0-Q_xKQPoeaiRabLHNUa8Ic9OBhYz9efxTlbB4eAmvJeccaoN4kArxaFpvIhFud-Y5DHmB3EH2IF8bikhVuWjQUo3L6YQ9m9I-b5MSmk2peCIHN8O72h1rNG5OUAVS0mnUb_174SzmND6q6cfdQbIr3h6GrbPDWFfUr9owdZC6SYo9njmc_HzRZFGRq6ltsjTzPcy4Dowpr4BsEpjJOzjDnINnCavcuYUJA85zx5zdNPUPFEt-3QtB-bYHloDdpjSdTgaUyhIl8Co3OhCYDemJxN90Xgu_Ey83rfqaQGQxWFfqMrVbfqob_Ij6deGKhRvzfOSJPIWC-LEyT5BtdaUu2HObz7QfW6qsuE3iA-7BCcgWgPksYkqTd-4JpRCO5mp-Ctu2EAsKBTI1G3XFCV3QYRr80iuEIslITEVFZAf1BcwwZrFsenmaCwzH-vQpv0PDDfHWJmmf3tHTfG3ClGBpS9mgckXSGfrRUb2q8ze3TB1FalGbJFaqHiILQLOtrTVaVFF3QJJTQokkJykKmqyci_drJ0hQWbMua3dOcITKSIx91Oejeos0jooAslyDRjv_G_dw4ezlgL6izwjHiQ1ca7PZjtFkykgJ981xLdIa1z9xcTErHutr6ipqlQHqmCLBvrElQ0PIrCb3sAF3H8suKVJAOMyvfK8IWvc9FiwZt6ZkLL_vGTqyM1ew7C0EBYxZOahS2wr29D-Bknzcca4_ZHMCFGd7CaLmrmJjNfBgtnpMhEQwvqu5FgyrHFET78V1ZmZTzuigDRoINX5CU_9loLMPwGrn87JFDyFQozdK5sTs4N3M8m3f-MYMDx1JBAdSAHrADbUaX0MwrguIjT_8xtG3-fdHps6VHcmW1iATGOMH9XxFqUuRbhqPdbAtmJouAcJPS9ZA2GzPtU5FAYS1CJp0sdqF4Bifht_nen8NsezqigqmYP-oJkrqtgisyEv6-pq_EQt4xB9bBEbu-JE335fSshRS7S7PcZSfNqAKPZ_Jnxbvzdu0Ralzg487fqTJkGX_x6Lpc9GmMN3wRbQUvOFuoq6l6M7MxaukRLmFevt9-g7tw2GN1h_Bik7gFJ-StyvoT_3Z5jAkZW5VdgY0aqUHrLkyNKF9utfqGZXAd5IDAcJrIh-O3gLIc0tau1q3mRfX0zH6T1lPztSiTcz-g-pjQ-xZesdurUoERlS2ssI7TVwXa1KpH0crORdTJeLxB9gmuZYbSSZ8_fm_DKMrUBCdMOLetnhd6dkHc1Z3VslTE19dreDSXrWk&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTA-nZ-XLSVgmEUD8_gDi65L0cixma_yTOHi2UR14dwb0e8ly-SW6eVw8dAn05LHZkSSk7eOU40E0mmXOIGXAg-X5iRCw)

Adds a tag reference in .git/refs/tags/.

Unless -f is given, the tag must not yet exist in .git/refs/tags/ directory.

If one of -a, -s, or -u <key-id> is passed, the command creates a *tag* object, and requires the tag message. Unless -m <msg> or -F <file> is given, an editor is started for the user to type in the tag message.

If -m <msg> or -F <file> is given and -a, -s, and -u <key-id> are absent, -a is implied.

Otherwise just the SHA1 object name of the commit object is written (i.e. a lightweight tag).

A GnuPG signed tag object will be created when -s or -u <key-id> is used. When -u <key-id> is not used, the committer identity for the current user is used to find the GnuPG key for signing.

## Options

-a

: Make an unsigned, annotated tag object

-s
: Make a GPG-signed tag, using the default e-mail address's key

-u <key-id>
: Make a GPG-signed tag, using the given key

-f, --force
: Replace an existing tag with the given name (instead of failing)

-d
: Delete existing tags with the given names.

-v
: Verify the gpg signature of the given tag names.

-n<num>
: <num> specifies how many lines from the annotation, if any, are printed when using -l. The default is not to print any annotation lines. If no number is given to -n, only the first line is printed. If the tag is not annotated, the commit message is displayed instead.

-l <pattern>
: List tags with names that match the given pattern (or all if no pattern is given). Typing "git tag" without arguments, also lists all tags.

--contains <commit>
: Only list tags which contain the specified commit.

-m <msg>
: Use the given tag message (instead of prompting). If multiple -m options are given, their values are concatenated as separate paragraphs. Implies -a if none of -a, -s, or -u <key-id> is given.

-F <file>
: Take the tag message from the given file. Use *-* to read the message from the standard input. Implies -a if none of -a, -s, or -u <key-id> is given.

<tagname>
: The name of the tag to create, delete, or describe. The new tag name must pass all checks defined by **[git-check-ref-format](https://linux.die.net/man/1/git-check-ref-format)** (1). Some of these checks may restrict the characters allowed in a tag name.

## Configuration

By default, *git tag* in sign-with-default mode (-s) will use your committer identity (of the form "Your Name < **your@email.address** [1] >") to find a key. If you want to use a different default key, you can specify it in the repository configuration as follows:

: 
  ```
  [user]
      signingkey = <gpg-key-id>
  ```

## Discussion

**On Re-tagging**

What should you do when you tag a wrong commit and you would want to re-tag?

If you never pushed anything out, just re-tag it. Use "-f" to replace the old one. And you're done.

But if you have pushed things out (or others could just read your repository directly), then others will have already seen the old tag. In that case you can do one of two things:
: 1. The sane thing. Just admit you screwed up, and use a different name. Others have already seen one tag-name, and if you keep the same name, you may be in the situation that two people both have "version X", but they actually have *different* "X"'s. So just call it "X.1" and be done with it.
: 2. The insane thing. You really want to call the new version "X" too, *even though* others have already seen the old one. So just use *git tag -f* again, as if you hadn't already published the old one.

However, Git does **not** (and it should not) change tags behind users back. So if somebody already got the old tag, doing a *git pull* on your tree shouldn't just make them overwrite the old one.

If somebody got a release tag from you, you cannot just change the tag for them by updating your own one. This is a big security issue, in that people MUST be able to trust their tag-names. If you really want to do the insane thing, you need to just fess up to it, and tell people that you messed up. You can do that by making a very public announcement saying:
: 
  ```
  Ok, I messed up, and I pushed out an earlier version tagged as X. I
  then fixed something, and retagged the *fixed* tree as X again.
  
  If you got the wrong tag, and want the new one, please delete
  the old one and fetch the new one by doing:
  
         git tag -d X
          git fetch origin tag X
  
  to get my updated tag.
  
  You can test which tag you have by doing
  
         git rev-parse X
  
  which should return 0123456789abcdef.. if you have the new version.
  
  Sorry for inconvenience.
  ```

Does this seem a bit complicated? It **should** be. There is no way that it would be correct to just "fix" it behind peoples backs. People need to know that their tags might have been changed.

**On Automatic following**

If you are following somebody else's tree, you are most likely using tracking branches (refs/heads/origin in traditional layout, or refs/remotes/origin/master in the separate-remote layout). You usually want the tags from the other end.

On the other hand, if you are fetching because you would want a one-shot merge from somebody else, you typically do not want to get tags from there. This happens more often for people near the toplevel but not limited to them. Mere mortals when pulling from each other do not necessarily want to automatically get private anchor point tags from the other person.

You would notice "please pull" messages on the mailing list says repo URL and branch name alone. This is designed to be easily cut&pasted to a *git fetch* command line:
: 
  ```
  Linus, please pull from
  
         git://git..../proj.git master
  
  to get the following updates...
  ```

becomes:
: 
  ```
  $ git pull git://git..../proj.git master
  ```

In such a case, you do not want to automatically follow other's tags.

One important aspect of git is it is distributed, and being distributed largely means there is no inherent "upstream" or "downstream" in the system. On the face of it, the above example might seem to indicate that the tag namespace is owned by upper echelon of people and tags only flow downwards, but that is not the case. It only shows that the usage pattern determines who are interested in whose tags.

A one-shot pull is a sign that a commit history is now crossing the boundary between one circle of people (e.g. "people who are primarily interested in the networking part of the kernel") who may have their own set of tags (e.g. "this is the third release candidate from the networking group to be proposed for general consumption with 2.6.21 release") to another circle of people (e.g. "people who integrate various subsystem improvements"). The latter are usually not interested in the detailed tags used internally in the former group (that is what "internal" means). That is why it is desirable not to follow tags automatically in this case.

It may well be that among networking people, they may want to exchange the tags internal to their group, but in that workflow they are most likely tracking with each other's progress by having tracking branches. Again, the heuristic to automatically follow such tags is a good thing.

**On Backdating Tags**

If you have imported some changes from another VCS and would like to add tags for major releases of your work, it is useful to be able to specify the date to embed inside of the tag object. The data in the tag object affects, for example, the ordering of tags in the gitweb interface.

To set the date used in future tag objects, set the environment variable GIT_COMMITTER_DATE to one or more of the date and time. The date and time can be specified in a number of ways; the most common is "YYYY-MM-DD HH:MM".

An example follows.
: 
  ```
  $ GIT_COMMITTER_DATE="2006-10-02 10:31" git tag -s v1.0.1
  ```

## See Also

**[git-check-ref-format](https://linux.die.net/man/1/git-check-ref-format)** (1).

## Author

Written by Linus Torvalds < **[torvalds@osdl.org](mailto:torvalds@osdl.org)** [2] >, Junio C Hamano < **[gitster@pobox.com](mailto:gitster@pobox.com)** [3] > and Chris Wright < **[chrisw@osdl.org](mailto:chrisw@osdl.org)** [4] >.

## Documentation

Documentation by David Greaves, Junio C Hamano and the git-list < **[git@vger.kernel.org](mailto:git@vger.kernel.org)** [5] >.

## Git

Part of the **[git](https://linux.die.net/man/1/git)** (1) suite

## Notes

1.

your@email.address
: mailto:your@email.address

2.

[torvalds@osdl.org](mailto:torvalds@osdl.org)
: [mailto:torvalds@osdl.org](mailto:torvalds@osdl.org)

3.

[gitster@pobox.com](mailto:gitster@pobox.com)
: [mailto:gitster@pobox.com](mailto:gitster@pobox.com)

4.

[chrisw@osdl.org](mailto:chrisw@osdl.org)
: [mailto:chrisw@osdl.org](mailto:chrisw@osdl.org)

5.

[git@vger.kernel.org](mailto:git@vger.kernel.org)
: [mailto:git@vger.kernel.org](mailto:git@vger.kernel.org)

## Referenced By

**[git-config](https://linux.die.net/man/1/git-config)** (1), **[git-describe](https://linux.die.net/man/1/git-describe)** (1), **[git-replace](https://linux.die.net/man/1/git-replace)** (1), **[git-var](https://linux.die.net/man/1/git-var)** (1), **[gittutorial](https://linux.die.net/man/7/gittutorial)** (7), **[gittutorial-2](https://linux.die.net/man/7/gittutorial-2)** (7)