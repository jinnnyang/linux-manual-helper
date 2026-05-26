---
title: dsync(1) - Linux man page
source: "https://linux.die.net/man/1/dsync"
---

# dsync(1) - Linux man page

## Name

dsync - Dovecot's mailbox synchronization utility

## Synopsis

**dsync** [ *options* ] **mirror** *location2* **  
dsync** [ *options* ] **backup** *location2*

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CwMraoZUBarb5MO2ytdEP3PaN6QSi1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEBqQI14cShLMCDPqgDAcgDywSqBNYBT9ANzKiCMlgEFHUskmX1KE2sVtYZbAmKc_FBmUP6l3jFk0Yvav83cGrF3DNqNFNicd7ZpRssNpwbfqI8eaK3J619U27ksD0EY3rdgywS3v27GSxrnn2Xj1oYWyQHCD0qYbDPCvTCSl5tEc_24lvhaAuQNSg9GS2HvNi2LZOvHAF_8kprsHsd4bKXkjaq8uR6kKjOFGgrpCKRCuqkUcQq5D9My5PusDjR-AZ28P_yo-cNQftDKLE4tJzRsj2RwG1c8uvbAV3-mNGIyzF13e1msSWE65Cl38AEzviFpfcCiAWP-Z3qJqAGAoAHl7-NzwGoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQKoB8LIsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WKnczOvqsJQDsQmduc4msxixyIAKAYoKWGh0dHBzOi8vd3d3LmFhcGFuZWwuY29tL2luZGV4X3R1aWd1YW5nMnZpZXcuaHRtbD9nYWRfc291cmNlPTUmZ2FkX2NhbXBhaWduaWQ9MTA0MjMzMzYwNzmYCwHICwHgCwGiDAOQAQGqDQJKUMgNAeoNEwj_1NDr6rCUAxVtWS0EHVx7I03wDQKIDgnYEwqIFA7QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAQFP5QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgCIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI9s3Q6-qwlAMVbVktBB1ceyNNEAEYASAAEgJWw_D_BwE&num=1&cid=CAQS0gEABaugfdNJ906opy-yMoNog7NYTV9FXoMYDEpYSpQLvFibSIqH_LzXfgEQStdIzzc0hyCJPaFRGhraemyCcv05o9fvaS2jhCjwgZX2bUumHuoXyq0mZlbEF2QVnqOZpx9gf2fGYLtVF1-8a8SB5vSVOwDN7Pk39xaLRPK1YCJByNAaq1_YAp3KWhbAhjxsol_2qG9M02cRm0TuDRNkPpFk73ufZxXxVisCa3XNXg6B7KMYpfY7Y1lBGoKmIjf4beDjjZmhDtkscfNRtRTqqaEPm9cYAQ&sig=AOD64_0CMZpc1AHI62ZmgIpzDhptNyPQHA&client=ca-pub-5823754184406795&rf=1&nb=2&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMI9s3Q6-qwlAMVbVktBB1ceyNNEAEYASAAEgJWw_D_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskU-quQxbkBuH8gMMWSK4a_J0qSxDN6kL9r98G58ogHArlXKs2biE7T2STMMxVGzFQADGiCK7B8fAJP4wHysWjbb5LqUmNYBQ2_zjPI70UvRd3rqtj3f48jxenN2cn-Yzhv-J5ZrGzumCzuc1-z2tsWojBaQmEJ79N_YiC-2r6sO10ATs0_6Z9yeXAMIZglfTn-Gv4m1-hEH9IZktHP6Tk2ppQCz9Mm0kTe1o6ARoxwdgz5YTIJIK1DkAWlCV0_tnPHeFkHDTgcmG75a1PYO9DQhiaPrlXv-9jtNhnHk634-RydwrJoFxDCyGgNWa64QnQQlT7VEO5KiCk4-RTR9RFjTvY_VV18j5Rq0LRG5BQvddBDL2lE6CM3m0jGoBHvyZWf-InnXZPzFdamDzEQJjLGXn8VY-UDsJ0DyWxPZyLeKOZmvR-YnsxLS5LtEvfocOFEP1QMcDpU7Vhi-8EuZ64EDWrKMDkZ_ewCFzlYORjmdPsmIfVKN6cA2pfkds4UDGGyXhL88awwAlDZRXwJgas8Prn-hcRwaotbCqJrsgWUZSpoxtesN--rs5Rtt2vcD2x0TwnnbNKdRMH3truMpfBhHVANNsidVOBqeCzT5x8bvKhRmO0OQ28GBYovF0E1mz-x-BtVl9vT97iY-HvvJTrNqUcVch4mIFd-0NoKM9mfX0qgD0UTyV81N-A7Mx2m1ML66UcG0frzgcGYFJN8jMAE9bJpz3YrkQa3AfZ0uLxkcWsY9r0zIPX1qel6uGljyjIPOaGd79liHsKDZobVU_LvAMB76gYGx5OOqcS72hwJcPSuYHBwEveqCd0bcCMwX4FrmvQrFk8KGODMAPXSiz5ItfVfRtqcpIjYXEiQxBSgLAa5oDQGTeLiD8Klj0B2BWsKd5X-I6Jg0Wkr7s0qK7AXkzT6SoJU_Ocgb9FtmMqNcFDKIvMM9t51-3MnwPSjK-2iKbd8lzg8Dt5qlyiDq0X__f8knKAA2wTQdMnwYpsVgmfHsdDwfmiegEdA88dfAtuMOeYZVnaNHGT-Ueeg89CRKocoev3AjaFA1iWci3bWlfrHe0eMe01bsq3ryjvNQFvw0Cnz2Yi3m2-uSPEXYc3eGGopT1GEA74BMl-zOJS-mccZ7-44s_r6eS-0uVnHP0VQoh2EIgp-VIJ0UykMTAtKM0xKBue2FDFRWtPauB4VW6McpHrfW3h9-0BOVU0AVxsXKIK8O-se8nEbLlBvDUTzEUTVh5pE0d3soDubZjpfLZc4fZQmfgUZY0SVBVgGfuaEvZCDAr3AV1XpbJgxwm0XhHMJPy90ALfSq_4JMGXRyWyxFY3DK2qP1U4Ery2o9kxHTJ6OHD1fSkhnrNhMY-8bjYhqyCrrpKn8-PLR1-ZcydoylcgWoYedSBR77mkc7rwkVoXBvYk5Bt_TrNN2xZ66gdWBinPZ90_3mWSAN6OHllXgwOi3Hf5sQnIq-l5O2TZ2BMspfov6CcygDmYHmkvOiWpqXX9HAwXkUqCz7Bau8pGcpNAO_xGwRNDXfn9UTSSTifZ_6XTosUHrBfoOetS6aAic5PnLWqE3P5kWZHexIHunNNZORdlfAoBVcdpPAFLtZnGFFqaJiEhKkhA02Tl0IWJvwMgfKeL8HgCkEusLDLVAdI__xVIEHLwMmMuPqUk3uwkzhS58cmW4Z5hymVgNb9LBbsCCZkNMoYkH-TXFv0eV54XbBIKpwFCp2Uun8vTaJwBAMTbRbPmuTzu6lePRJWZUfcGzVrkvU02BNQQo1V1a74XVCU21_xi3A8Gzt8sC4z9gf47MuoYKFLHliHvaWQjr18i6QjD2WEkmy6ohUkebukK9ouWiu9Ewo8i6EkLwV8o5IgaRQ4HxWCncyopfM24m9mfNiGJ_ZQkQSLZpipP1O_nUJ_8PrPVCmmKH3-ZTyaa-HZS1lHCtoJ1omnoFJGgNakDj61bXgmkIOQOAH-z1J1bkU3AR4WLs0SmvAhiEHxCKTQ3yYQsiqj0pnp35Nir1e02zozI5Kg0Q3XGj8SZQUjTyGfV2RaCi1Bw_pXWqnsO5O1OreqIMPW-a24m-g0hhFwC8PZJfziAck6LxXSJznNuqEMmWpUfRcua1QwHpTlz2sCVBkt3aBoRkel972fURISmM7pncg0CFNX4MoDadQ4XEVnAs-CCEE5UmeDkkKLzmUbcpxeKG8hlX0Q1LGI28PsKgEP-3If-gJ7oGfqiIeVQng14grGx2bTjXU5YjLs8q9HprdtmcWytY9GYnzufGflHwxxhPW8ZugLERe41GAy4teVWJSgXQTAT3uCaO2SgD0T1O7KEEooxaQA793NH6tRqn1vbm56kh_TItGusT13zwZI0xgK4d3sd1BI54Pef_FaOSPM1ykNygLnkSLAEWe6Ud98imPZGBCXOYUMoSndNZZfFYEGVNpdRGZzkDlC4Bdylze3g_-Wnm4X67dnaXwVmOu9rC7RJrb2OB2tFltzVq3cSzVxY9Y-Gcxs1hBciAysnB2t064gpOTSfVnHke9QZFsFN2MrIYAJte1QbBaK5aWFpRLOuC_qKDXnKZPmXDg6aPeGOsdndBPKN-F57XKICVnhLewQJBlGrNwybQ3z95P56i0rCI&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS3nxMxWP3IdGUHgrWGgJnLBxSj3d3kdxdnvIK8sa579aeer6ajQKcWpf566-UdLChtI6Oy4fM21jgWDyP44cUE811MCg)

**dsync** is Dovecot's mailbox synchronization utility. It can be used for several different use cases: Two-way synchronization of mailboxes in different servers (via **[ssh](https://linux.die.net/man/1/ssh)** (1)), creating backups of mails to a remote server, and convert mailboxes from/to different mailbox formats.

The syncing is done as perfectly as possible: an IMAP or a POP3 client shouldn't be able to notice any differences between the two mailboxes. Two-way syncing means that it's safe to do any kind of modifications in both sides, and **dsync** will merge the changes without losing any changes done on either side. This is possible because **dsync** can access Dovecot's index logs that keep track of changes. It's of course possible to have conflicts during merging, these are resolved in a safe way. See the **dsync** design document for more information.

**dsync** uses the same configuration files as the rest of Dovecot (via doveconf binary). The entire configuration can be changed by giving -c parameter to another configuration file, or using -o parameter to override specific settings. When executing a remote **dsync** program it works the same way: it uses its own local configuration.

**dsync** can be run completely standalone. It doesn't require any Dovecot server processes to be running, except when using -u parameter to do a userdb lookup from auth process.

**dsync** can currently sync only one user at a time. If you want to **dsync** all users, you'll need to get a list of all users and execute **dsync** separately for each one.

Any errors are written to stderr.

## Options

**dsync** recognizes the following command line options:

**-c** *config-file*
: read configuration from the given *config-file* . By default */etc/dovecot/dovecot.conf* will be used. **-C** *alt_char* Specifies an alternative mailbox name character. If source and destination mailbox formats are different, it's possible that on one side there exists a mailbox name that isn't valid for the other side. These invalid mailbox names are fixed by replacing such invalid characters with the given *alt_char* . The default is ' **_** '.

**-D**

Activates debug messages and makes **dsync** more verbose.

**-f**

Makes **dsync** run in "full sync" mode rather than "fast sync" mode. In fast sync mode **dsync** might skip syncing a mailbox, if both locations had modified it equally many times (i.e. highest-modseqs were equal), but with different changes.
**-m** *mailbox*
: Specifies the *mailbox* that should be synchronized or from which mails should be converted. The default is to synchronize all respectively convert from all mailboxes.

**-o** *setting* **=** *value*
: Overrides the configuration *setting* from */etc/dovecot/dovecot.conf* and from the userdb with the given *value* . In order to override multiple settings to **-o** option may be specified multiple times.

**-R**

Reverse backup direction, so mails in *location2* are backed up to default mail location.
**-u** *user*
: Specifies that the userdb lookup for the given *user* should be done and used to set up the environment (uid, gid, home, etc.). By default the system user's current environment will be used.

**-v**

Makes **dsync** more verbose.

## Arguments

*location2*

: 
  The first mail location is based on configuration ( *mail_location* or *userdb* settings). It's also possible to override it by giving **-o mail_location=** *mail_location* setting. This parameter defines the other mail location that is used.
  
  If the location is on local filesystem, you can use a regular mail_location, such as maildir:/backup/user/Maildir
  
  If the location is on a remote server, **dsync** can ssh to it by giving *host* or *user@host* as the parameter. If user is specified, it's given as **-u** parameter to **dsync** , not to ssh. The ssh username is always the default.
  
  The final way to specify a location is to give a full command line or a path to a script that executes the **dsync** . For example:
  
  ```
  ssh mailuser@host dsync -u user
  ```

## Commands

**dsync** provides the following commands:

**mirror**

Does a two-way synchronization between two mail locations. Changes in both locations are synchronized to the other one, without losing any changes made by either of them. Any potential UID conflicts are resolved by giving them new UIDs.

**backup**

Backup mails from default mail location to *location2* (or vice versa, if **-R** parameter is given). No changes are ever done to the source location. Any changes done in destination are discarded.

## Exit Status

**dsync** will exit with one of the following values:

**0**

Synchronization was done perfectly.

**2**

Synchronization was done without errors, but some changes couldn't be done, so the mailboxes aren't perfectly synchronized. Running dsync again usually fixes this. Typically this occurs for message modification sequences with newly created mailboxes. It can also occur if one of the mailboxes change during the syncing.
**1, >2**
: Synchronization failed.

## Example

**MIRRORING**

Mirror mailboxes to a remote server. Any errors are written to stderr.
: 
  ```
  dsync -u username mirror username@example.com
  ```

If you need more complex parameters to ssh, you can use e.g.:
: 
  ```
  dsync -u username mirror ssh -i id_dsa.dovecot mailuser@example.com dsync -u username
  ```

**CONVERTING**

Assuming that the *mail_location* setting in */etc/dovecot/conf.d/10-mail.conf* is set to: **mail_location = mdbox:~/mdbox** , a logged in system user may convert her/his mails from its Maildir in her/his home directory to the mdbox mailbox format. The user has to execute the command:
: 
  ```
  dsync mirror maildir:~/Maildir
  ```

If you want to do this without any downtime, you can do the conversion one user at a time. Initially:
: 
  • Configuration uses **mail_location = maildir:~/Maildir**
  
  • Set up the possibility of doing per-user mail location using *userdb* extra fields.

Then for each user:
: 
  1.
  
  Run *dsync mirror* once to do the initial conversion.
  
  2.
  
  Run *dsync mirror* again, because the initial conversion could have taken a while and new changes could have occurred during it. This second time only applies changes, so it should be fast.
  
  3.
  
  Update mail extra field in userdb to **mdbox:~/mdbox** . If you're using auth cache, you need to flush it.
  
  4.
  
  Wait for a few seconds and then kill the user's all existing imap and pop3 sessions (that are still using maildir).
  
  5.
  
  Run *dsync mirror* once more to apply final changes that were possibly done. After this there should be no changes to Maildir, because the user's mail location has been changed and all existing processes using it have been killed.

Once all users have been converted, you can set the default *mail_location* to mdbox and remove the per-user mail locations from *userdb* .

## Reporting Bugs

Report bugs, including *doveconf -n* output, to the Dovecot Mailing List <[dovecot@dovecot.org](mailto:dovecot@dovecot.org)>. Information about reporting bugs is available at: [http://dovecot.org/bugreport.html](http://dovecot.org/bugreport.html)

## See Also

**[doveadm](https://linux.die.net/man/1/doveadm)** (1), **[doveadm-kick](https://linux.die.net/man/1/doveadm-kick)** (1), **[doveconf](https://linux.die.net/man/1/doveconf)** (1), **[dovecot](https://linux.die.net/man/1/dovecot)** (1)

Additional resources:

dsync design
: [http://wiki2.dovecot.org/Design/Dsync](http://wiki2.dovecot.org/Design/Dsync)

## Referenced By

**[dovecot-lda](https://linux.die.net/man/1/dovecot-lda)** (1)