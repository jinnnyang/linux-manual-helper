---
title: hivexregedit(1) - Linux man page
source: "https://linux.die.net/man/1/hivexregedit"
---

# hivexregedit(1) - Linux man page

## Name

hivexregedit - Merge and export Registry changes from regedit-format files.

## Synopsis

```
hivexregedit --merge [--prefix prefix] [--encoding enc] \
        hivefile [regfile]

hivexregedit --export [--prefix prefix] hivefile key > regfile
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=COqUTWbIBatyGCYyYjeYP44ffwQGi1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEBqQI14cShLMCDPqgDAcgDywSqBN8BT9CeyeZd0evq1Squ98-54fN2RyxaRdG9MPGF8olE4MTTZcsjhJMzfSc2Rg6zSWOxcQEEI4gD8xYFY4S2gWWVA_0g8VW8qYp1Gio3ap9ctmLHuYp3hp-44YGbHY0IQTOUTABCxWoHFQBV9yncEn5iBUxxA7rpVViYM5abR4JEX1Xzvp8lkXGYPMB8ryHq1-y0YB0VzT_74y9MeFFcgeqXEmLsRMp8hb8BoUUNtisbIBAC8rbumNSojhd2wlnIjmeisGjvKwMMOtX3m2FXLGpmsfo_0njPet5BVyYH9Ri6lsAEzviFpfcCiAWP-Z3qJqAGAoAHl7-NzwGoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQKoB8LIsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WOn9gZ2GsZQDsQmduc4msxixyIAKAYoKWGh0dHBzOi8vd3d3LmFhcGFuZWwuY29tL2luZGV4X3R1aWd1YW5nMnZpZXcuaHRtbD9nYWRfc291cmNlPTUmZ2FkX2NhbXBhaWduaWQ9MTA0MjMzMzYwNzmYCwHICwHgCwGiDAOQAQGqDQJKUMgNAeoNEwiUnIOdhrGUAxUMTMMGHePDNxjwDQKIDgnYEwqIFA7QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAQFP5QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgCIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMInJeDnYaxlAMVDEzDBh3jwzcYEAEYASAAEgJgivD_BwE&num=1&cid=CAQS0QEABaugfXmXybkjZZaSigvJfQwZOIia2SoRShqM8gW2U1Mz4_w7RQdOzaQx4deWgaSQVw09HjdnD96Ec3pAZk004hc6LV0b4hBxkU_jmYZZz8isVCr4rrVfx4NnmkHGJMrXBWxGoARZlBTZIoQH183JVmdGEVUzRO3hGuc13iTBdJKvZdjHdTfkmWHJyTYUd4LHg-oPcvlEQ42niKNpXkyO5i3nlg3gi6_3mHSU6VPj83lHdUmCGcFhALKl5k7oNTcIWQ-qIkyRSvpOYOgb3CgYaRgB&sig=AOD64_1s2zYSsLIcvmA1uONgZMxqSTxX0w&client=ca-pub-5823754184406795&rf=1&nb=2&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMInJeDnYaxlAMVDEzDBh3jwzcYEAEYASAAEgJgivD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVWZXD0seDLbVlGLxithzal5kNWwxPMDT5yyqa-rwZImnzEzpDvvtySXIJ7OdNXcWsvJCvxS_soqsQw_vKCRkP4JF9V4qwYyzNtNk9P5RuEZ6RKOTT67oGHhyRiw1kx4gWXtL8gwnqwxecph63qUxSYdZ2Jccx5p2ShDSuLkAin6R8NqFegxMhMNer1ihmH-JqA1Ax0q1xBxZbVRaYcoy7zEiBECZiVxo13ixhgg5MqQ8c1-QJkILS-OREhyuhN9TCXpGpBuoq3JVAZ8lxqs4W8qcrKN2MjezFRB3mJRS_f_bJzrHjoYNFHYCqfrVAFugAW5lkUHg1C4ZCUoWQkm4EcTZ7aWCMqfKTa_LEFyV1WNMc8rW6qkxbZBpqXG9qr6y46bg-js3FrZJrijaSJBf714tyFHOBn4_m9WfoBPqPTLh_PQHkKDq-OedOOPA-y03NMOXETkhgsImQ9oprorotpFayiLVKoHBxE44yxzj4zjCi0S3MnzFldmhn1TNTCPZZK9bM-4aPB7JL05mohM_uz0QpfgRPVwy_6JMwiL1Ly9YxQ2xU7jrt0UC_nPEh8y_ZDuoIxaXD9NxC1_IphZzMptBgq-lK6eNIFGYn2FvK_PbbYZOklZEZkuwDSKFVZHsxb3you24o9Vq3o7vmozDJZhkzfpMU2KQfFo7Eg_uLQOdq1QXJmXUTtdnRw4ZrqHBFkKnI_46OZ5lloXWxzcYHK04Rm6gP2XIjx86H-6MtuXst7jsTUsjFhEK8jAHct3IgpI5rsXspcF6b4yKbQvKqu32jLngMFVIAdfccvVSuiogAmY8JP9Y4oZaxeyov8xSb_tfrFiFd9sBQISQfcDR9UCCu8lC33m5bwSp54EjqO8ZelaVwANgzVJPAPVaoJin0GQ3ByW1Q4N7Tgx79utFx9YC1M-4lZJTPLAZ9Qcf6UP1QXnXrOxjuNWoFJIpE2pN16rXaT8jX8ACsnFecx9m7Qvt_n-zbpg1ew3jJosaWlX5yUgRDjwJ7zwRYWoZey3XfinxhwvvlI-hQH3q_smONtgCBhhb8b15yFbKPh1dqJLBnkxrpMf9VhCWBwVutBmx73fDjmC4jzoxoQyAhG0taj-9KMK2j6FQFMaLWuhMQXKc3r_KDb_fXdutfZZtAPPxMwxpEeRnoMzvnfMVLq3dIeMT0F9waFXkxbnZB8sb_m21vhaXLTi7Z6EvkMJ5vDtAmxf8TjI_r1lImN-DU9vdMMxjbTqlQkEic3n0KlG_E5gjsFXjiRc6O9lf375RJ6usKDbVoHo5UJwQhgdzJDbo8nfMz0m-o9dR6zzIAs-aWAO4sozim2-a3VDrX8g_MGXYRvmzBNRsd4TlNclCpcFujAnoVO67lUZOsjYV7JUB-ZmkA5YZ3BKy3YEL3wvY-dsfUMStlmoS64PSlvIeY5tL-0iKdNpUpRXqYLnc1i15QJhNfdwAxT8CLECFNbQreY-pL60bG1JhL3xxGW4_oup_Z5DnG5a7HDqTki4OeqglwrryYWzq9kNUdd0oHpWziggXgK79o6k4dWeOf7l2F98qicxi46eGLoyF-NZKsLaNTkLNjC9wmaG-7I_YTsiHipF2G2pXwpLtFF55bHTCR76C8cUgBOKl4Jf3dE9suX5wdPWGoWg3Sdb0Hm_GB_TaiTlr5x6XYffwUbm4E1hkTa8Rp2G9ZVl0Q_LF3irgCDQkXS4FInv-wPuw4dD4HXDuuB6FMD91bOGE_3-t630QN4Wh6jMy44fr0V2UDH2qqo6G4M6DjbMvOj7UHMw3DFIhmJrhRXGvgqx6yjIsi2tkiDcZlhVbKTOPazQmEZOzsVRPZLjvkw_IwFCE38itJihnQP2kY3P_0063iPUJ-IINyEiif9k4iKCZB5ny7rXpUkb5kbKyemV_CkwAJbqaWAk0614gHmv04mfyUvDGwjTTQkZrDZ0ZYmnsMzVJ82wJjGyuJqdSqG2yUwcHBS0WhqjMpZJmhmPc-P9tdRUfgos6riM0i2klHIvSMO9zSzltGzZ6-gYu5DChbrcjbYxfjWjfaoc0WXxxiwEa2APLnlUYiImB8zuKHq3gtwMilS4gyoiC9NWT10TPOgTdDe2Ok6k1YnV8DtE74uBRWl4pBw5oSCQRv2eACNrEAeMsFvtzI3Ozg9y4CEgejPnIeWGdfnLksgB3-ejcSJPQUMh0JnlQuk-vcbR4nOPhZjOxt2uB-T4Kgx1o7YIwBl2Z4ITmCCOwqS7kvoexbLKdJnPgIRzzTqOcz54BJR3Mxm77aD-jIB_Li883VEYxaEeNy0JeKOjfW4xlsHOQFKy3l_dUtkSVNWuWcWC5a6Q0STuQaKAM29Ba6RAc_NHvXnKkf8SU6ssr799ArRZOLiXqGbv5MPqn0U44WdRaKHckK5IQy6V3Jd99lbssSn0uwV6CyY1ylDV2HpyEMP-e1XYUDSOQtS0j0bVKipGYLBl9u5k_LwspIA4okckeJ4qW5OZnGY14wsMXJUn1jF00W0T7zvSFSQ_NbsLz3EI_C8o9InyYDe_iRReqcTcetlzUTfRXN-h-sJ7z1Z8DDRgWwPGJkR9rtbaqtIxjLNFJaGDxTKil7M79qvPyE9Sg4bqTs2MWMyLQ727m20jpu4fzB4UA&opi=122715837)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQtBLMfvV-ZOEPBgkqljvvx6_zuVFKCcH3lb08Q3_EaEEUnm11DCv3FmNVuYoMbxRFvxfQS7LkskFFQN9IR-Sr2QKPv1Q)

Please note hivexregedit is a low-level tool for manipulating hive files directly. To merge or export registry changes to Windows virtual machines it's better to use **[virt-win-reg](https://linux.die.net/man/1/virt-win-reg)** (1).

Given a local binary ("hive") file, there are two modes. "--merge" imports (merges) changes from a regedit-format file into the hive. It is similar to using the "/s" switch in Windows regedit.exe.

"--export" exports a Registry key (recursively) into the regedit format.

**ENCODING**

"hivexregedit" expects that regedit files have already been re-encoded in the local encoding. Usually on Linux hosts, this means UTF-8 with Unix-style line endings. Since Windows regedit files are often in UTF-16LE with Windows-style line endings, you may need to re-encode the whole file before or after processing.

To re-encode a file from Windows format to Linux (before processing it with the "--merge" option), you would do something like this:

```
iconv -f utf-16le -t utf-8 < win.reg | dos2unix > linux.reg
```

To go in the opposite direction, after using "--export" and before sending the file to a Windows user, do something like this:

```
unix2dos linux.reg | iconv -f utf-8 -t utf-16le > win.reg
```

For more information about encoding, see *Win::Hivex::Regedit* (3).

If you are unsure about the current encoding, use the **[file](https://linux.die.net/man/1/file)** (1) command. Recent versions of Windows regedit.exe produce a UTF-16LE file with Windows-style ( CRLF ) line endings, like this:

```
$ file software.reg
software.reg: Little-endian UTF-16 Unicode text, with very long lines,
with CRLF line terminators
```

This file would need conversion before you could "--merge" it.

**SHELL QUOTING**

Be careful when passing parameters containing "\" (backslash) in the shell. Usually you will have to use 'single quotes' or double backslashes (but not both) to protect them from the shell.

**CurrentControlSet etc.**

Registry keys like "CurrentControlSet" don't really exist in the Windows Registry at the level of the hive file, and therefore you cannot modify these.

"CurrentControlSet" is usually an alias for "ControlSet001". In some circumstances it might refer to another control set. The way to find out is to look at the "HKLM\SYSTEM\Select" key:

```
$ hivexregedit --export SYSTEM '\Select'
[\Select]
"Current"=dword:00000001
"Default"=dword:00000001
"Failed"=dword:00000000
"LastKnownGood"=dword:00000002
```

"Current" is the one which Windows will choose when it boots.

Similarly, other "Current..." keys in the path may need to be replaced.

## Example

```
$ virt-cat WindowsGuest /Windows/System32/config/software > software.hive
$ hivexregedit --export \
    --prefix 'HKEY_LOCAL_MACHINE\SOFTWARE' \
    software.hive '\Microsoft' > ms-keys.reg

$ hivexregedit --merge system.hive \
    --prefix 'HKEY_LOCAL_MACHINE\SYSTEM' additions.reg
```

## Options

**--help**

: Display help.

**--debug**
: Enable debugging in the hivex library. This is useful for diagnosing bugs and also malformed hive files.

**--merge**
: 
  ```
  hivexregedit --merge [--prefix prefix] [--encoding enc] \
          hivefile [regfile]
  ```
  
  Merge "regfile" (a regedit-format text file) into the hive "hivefile". If "regfile" is omitted, then the program reads from standard input. (Also you can give multiple input files).
  
  "--prefix" specifies the Windows Registry prefix. It is almost always necessary to use this when dealing with real hive files.
  
  "--encoding" specifies the encoding for unmarked strings in the input. It defaults to "UTF-16LE" which should work for recent versions of Windows. Another possibility is to use "ASCII".

**--export**
: 
  ```
  hivexregedit --export [--prefix prefix] hivefile key > regfile
  ```
  
  "key" is a path within the hive "hivefile". (The key should not contain any prefix and should be quoted to defend backslashes from the shell). The key is exported, recursively, to standard output in the textual regedit format.
  
  "--prefix" specifies the Windows Registry prefix. It is almost always necessary to use this when dealing with real hive files.

**--prefix** prefix
: 
  Hive files and Windows Registry key names are indirectly related. For example, inside the software hive, all keys are stored relative to "HKEY_LOCAL_MACHINE\SOFTWARE". Thus "HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft" appears in the hive file as "\Microsoft".
  
  The hive format itself does not store this prefix, so you have to supply it based on outside knowledge. ( **[virt-win-reg](https://linux.die.net/man/1/virt-win-reg)** (1), amongst other things, already knows about this).
  
  Usually it is sufficient to pass the parameter "--prefix 'HKEY_LOCAL_MACHINE\SOFTWARE'" or similar when doing merges and exports.

**--encoding** UTF-16LE|ASCII
: 
  When merging (only), you may need to specify the encoding for strings to be used in the hive file. This is explained in detail in " ENCODING STRINGS " in *Win::Hivex::Regedit* (3).
  
  The default is to use UTF-16LE , which should work with recent versions of Windows.

**--unsafe-printable-strings**
: 
  When exporting (only), assume strings are UTF-16LE and print them as strings instead of hex sequences. Remove the final zero codepoint from strings if present.
  
  This is unsafe and does not preserve the fidelity of strings in the original hive for various reasons:
: 
  • Assumes the original encoding is UTF-16LE . ASCII strings and strings in other encodings will be corrupted by this transformation.
  
  • Assumes that everything which has type 1 or 2 is really a string and that everything else is not a string, but the type field in real hives is not reliable.
  
  • Loses information about whether a zero codepoint followed the string in the hive or not.
: 
  This all happens because the hive itself contains no information about how strings are encoded (see " ENCODING STRINGS " in *Win::Hivex::Regedit* (3)).
  
  You should only use this option for quick hacking and debugging of the hive contents, and *never* use it if the output is going to be passed into another program or stored in another hive.

## See Also

**[virt-win-reg](https://linux.die.net/man/1/virt-win-reg)** (1), *Win::Hivex::Regedit* (3), *Win::Hivex* (3), **[hivexsh](https://linux.die.net/man/1/hivexsh)** (1), **[dos2unix](https://linux.die.net/man/1/dos2unix)** (1), **[unix2dos](https://linux.die.net/man/1/unix2dos)** (1), **[iconv](https://linux.die.net/man/1/iconv)** (1), <[http://libguestfs.org/](http://libguestfs.org/)>.

## Author

Richard W.M. Jones <[http://people.redhat.com/~rjones/](http://people.redhat.com/~rjones/)>

## Copyright

Copyright © 2010 Red Hat Inc.

This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.

This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY ; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE . See the GNU General Public License for more details.

You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA .

## Referenced By

**[guestfs](https://linux.die.net/man/3/guestfs)** (3), **[hivex](https://linux.die.net/man/3/hivex)** (3), **[hivexget](https://linux.die.net/man/1/hivexget)** (1), **[hivexml](https://linux.die.net/man/1/hivexml)** (1)