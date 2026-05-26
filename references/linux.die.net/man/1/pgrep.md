---
title: pgrep(1) - Linux man page
source: "https://linux.die.net/man/1/pgrep"
---

# pgrep(1) - Linux man page

## Name

pgrep, pkill - look up or signal processes based on name and other

attributes

## Synopsis

pgrep [-flvx] [-d *delimiter* ] [-n|-o] [-P *ppid* ,...] [-g *pgrp* ,...]  
[-s *sid* ,...] [-u *euid* ,...] [-U *uid* ,...] [-G *gid* ,...]

[-t *term* ,...] [ *pattern* ]

pkill [- *signal* ] [-fvx] [-n|-o] [-P *ppid* ,...] [-g *pgrp* ,...]  
[-s *sid* ,...] [-u *euid* ,...] [-U *uid* ,...] [-G *gid* ,...]

[-t *term* ,...] [ *pattern* ]

## Description

**pgrep** looks through the currently running processes and lists the process IDs which matches the selection criteria to stdout. All the criteria have to match. For example,

pgrep -u root sshd

will only list the processes called **sshd** AND owned by **root** . On the other hand,

pgrep -u

root,daemon

will list the processes owned by **root** OR **daemon** .

**pkill** will send the specified signal (by default **SIGTERM** ) to each process instead of listing them on stdout.

## Options

-d *delimiter*
: Sets the string used to delimit each process ID in the output (by default a newline). ( **pgrep** only.)

-f
: The *pattern* is normally only matched against the process name. When -f is set, the full command line is used.

-g *pgrp* ,...
: Only match processes in the process group IDs listed. Process group 0 is translated into **pgrep** 's or **pkill** 's own process group.

-G *gid* ,...
: Only match processes whose real group ID is listed. Either the numerical or symbolical value may be used.

-l
: List the process name as well as the process ID. ( **pgrep** only.)

-n
: Select only the newest (most recently started) of the matching processes.

-o
: Select only the oldest (least recently started) of the matching processes.

-P *ppid* ,...
: Only match processes whose parent process ID is listed.

-s *sid* ,...
: Only match processes whose process session ID is listed. Session ID 0 is translated into **pgrep** 's or **pkill** 's own session ID.

-t *term* ,...
: Only match processes whose controlling terminal is listed. The terminal name should be specified without the "/dev/" prefix.

-u *euid* ,...
: Only match processes whose effective user ID is listed. Either the numerical or symbolical value may be used.

-U *uid* ,...
: Only match processes whose real user ID is listed. Either the numerical or symbolical value may be used.

-v
: Negates the matching.

-x
: Only match processes whose name (or command line if -f is specified) **exactly** match the *pattern* .

- *signal*
: Defines the signal to send to each matched process. Either the numeric or the symbolic signal name can be used. ( **pkill** only.)

## Operands

*pattern*
: Specifies an Extended Regular Expression for matching against the process names or command lines.

## Examples

Example 1: Find the process ID of the **named** daemon:

unix$ pgrep

-

u root named

Example 2: Make **syslog** reread its configuration file:

unix$

pkill -HUP syslogd

Example 3: Give detailed information on all **xterm** processes:

unix$ ps -fp $(pgrep -d, -x xterm)

Example 4: Make all **netscape** processes run nicer:

unix$ renice +4 'pgrep netscape'

## Exit Status

1. One or more processes matched the criteria.
2. No processes matched.
3. Syntax error in the command line.
4. Fatal error: out of memory etc.

## Notes

The process name used for matching is limited to the 15 characters present in the output of /proc/ *pid* /stat. Use the -f option to match against the complete command line, /proc/ *pid* /cmdline.

The running **pgrep** or **pkill** process will never report itself as a match.

## Bugs

The options -n and -o and -v can not be combined. Let me know if you need to do this.

Defunct processes are reported.

## See Also

***[ps](https://linux.die.net/man/1/ps)** (1) **[regex](https://linux.die.net/man/7/regex)** (7) **[signal](https://linux.die.net/man/7/signal)** (7) **[killall](https://linux.die.net/man/1/killall)** (1) **[skill](https://linux.die.net/man/1/skill)** (1) **[kill](https://linux.die.net/man/1/kill)** (1) **[kill](https://linux.die.net/man/2/kill)** (2)*

## Standards

**pkill** and **pgrep** were introduced in Sun's Solaris 7. This implementation is fully compatible.

## Author

Kjetil Torgrim Homme <[kjetilho@ifi.uio.no](mailto:kjetilho@ifi.uio.no)>

Albert Cahalan <[albert@users.sf.net](mailto:albert@users.sf.net)> is the current maintainer of the procps package.

Please send bug reports to <[procps-feedback@lists.sf.net](mailto:procps-feedback@lists.sf.net)>

## Referenced By

**[pmap](https://linux.die.net/man/1/pmap)** (1), **[pwdx](https://linux.die.net/man/1/pwdx)** (1), **[x11vnc](https://linux.die.net/man/1/x11vnc)** (1) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskXtqT9w1J4mxXgD3VUMUGcnxGqCj7YJU-2s1wMObSpaqBtqOOZh3ms7q2EF3vQHKwOrMpJBvAl_JLQY8Q16EV9R8RfUqOQcT2dD_3GHzJgOM8sEU3G9KOhgrsu6SUzMM2b20cT7RLipAmazVOWQmNGYEmn2ht-se0Xx1IAkiq1dwYCSx3dysFpHDVJe4NoZwjfW4tjVRP0Ek_PeEzR1LihGPZhfmH8-hxoOIU-q3_dO2PAxSy2TA_wgFcB0yWKFSjjkZVuGQlKDTchw3C1ZqAK1bHjJQ8mG6S4BX7ui9lSJ7mO2nzzhCzuziPpsjq_B92isx_VkL1RUqOiD0W7EqszNZ57oUO7uQ-ceP6R__hD6UlIMqBqlhKUClY__HrJkTLk4Q7ol7xjtJbkyiinEYcoj1I-wJlopgKq-cI3ifrFXQRSMUeWayuCDznP2TA6PYXQa1cWHfXpOF6KTzeObE8JDzPJC_qEaG5mjFCTY2H98vy761OOPuxOR-qTrcVrsIkcOoCulcYK2dMbAYumGAheWhtQMGmBQmRvu3jVGNXZBWcMMHxhzRsdHjQcXRM-igTcIkBPlwBL0DL8m_cckMoa95jtLYDqgemulRFGf-FyPIKbVXQu1Zy3eMlXyzmfeqUZ3UiFYOWv688aMK_uXniwZQLYRVF_9QK3alIFgl8oEOyGS2nJ1SSAzGOb9TxohRmi9ph0KY8fidmodUXjmAeF9kEQ-1lJ1IwWECW_FyW0kPBvBTrl4oYr1FsjZFBwDCcwuU3ChbJUFKHum4EDf53bgNlMQhd-n8-Y33k8ERORHT2XNB_YB5vzSu-l2F3oBPWz30ZoX5AHkaT1bG6TVrjU6I-BumrEvBEa8eAB3SlWEolEsSSQrTHVlsXI_v6oeTRLBy4dLj3JVF483GqCeEaJkr80Z04m-_2q9Cs_-T7rLigtkkb6hL_m_4GjSXfWtaxJQXGYNqjeINj4M_11Ob9Uf0ojMLehaayHLmxAOoM6-qwWGrW-Rf2Y3W0a-zIuFtUWE7vFZE3YhWbh8COpi2kgX8uzFaNWRbcVE4pZtzcpoDXbhqukwoLxZxgt8ab-dTFXPk12PgOW-rwcrfwcaaKyskLH3cRRZCX6tN5wvPDSoUyEUKU8vPQm_oE0EpJ589i-pN4klh_0tJhTl8Mk9aD6x0HewpHQvSOrkSJfXMGat7oMSMete_fRmyNB93l7rdb6RlZwmpDBeNJ3KlrsrIN6me50AaJmXhfMFZHW8rdiFm9XjJaFCGQrKG7LOPe5IWxyVY-1PduckRQRbs8x62DQvqGG_wGzcmvqkfP-baJQEu0VC16X1N_IgYzZ0ppgP-S-Rwwedn2a3u_knvkI8uK0U94NPz4t60-EH9lHFJYt9aa_uru9LREc8Ln-Uz4eaf0kq1fZGOI8uFv9Om3f8WT1p4IiZYdvQ-gdYJ_dsulLT6Qk5DahCxUyFdOSe488_NTm3_Mq5huTOnT0tC-KJCn1sKN9odlYfeKEBOHycobeKv2X2QghQRYsvYkJw5xmNyemAxg9yT6tRQRh77bgvoIN9Z0TRMNA5Z-GatyBKbZfl6mzTTTJuvc5s1UbAIpWvziaui_WZeAZrovuhyY44iKJjgaxqskEfMrmQwJb-TrZ8MtTpYYIIV5CWaiQxvPfrgJcLt7B3-dN63ibLTkl0L6MzG6ddvPuo3pt_xIgoS9V6PWZbOMBJ3GN0NwDisrrI1az1LyaZUGVjQj9z-kqkZBYc9N2EWwIKtCeHcoqC8B7hcajtTEdAVTaO-o4jaR9B6446FnFj5eqUdWcPHqMx6SVyfFIbXJEPxGcM9TUV9MQQhN9Sr_VGaRFNlTq4htbqxQagI0pCYdNNkJAPYyk6WBMO3XhAlaVnvaUnTahn4bk0ugUR76dbdFD8QI6dY9PfxYuSsdJl-e_ptE7utsTCFm6iG3r4qVVBqTWRtikVY8hkGM6RbgzcjT9OFvB3y_eI0vF9F3SoLhaElQko8SiiJJtaBaKWASb9kYaVnPp3vIVyXAGTZf6nGV9tR9GLmXxQERVSKD_sgssCIPEm4j9Wtq1acHDCn2mey-3U2MBHgNMQfJsSs_M7sUMgp_ixaDQN_gr9ycET4EFDPDmZN1A4b6AiFXFDX6MbiVwSzMpR9CpA3Sxb_A7spwXnWfQED1q6Dr69wujerFbB1aXgsSuxa_A94INfwh_x6kcWUzfaDEoOSraYrsRICsUSMoX7dPJitRv7p5FJCKZfvRUMHaqxanEOTy0d88OmU7q21w19AekgNXiYyErNM8j1yPdYWBVtkMTb0RgkoGS6eyJXQ9n3GW8vcxS6bDjz82UYNbc5SlFQVJFyHaWvLjfweJWOmRLpq-HF9v3L0wBaR-xwm3XaRmSUcZh3bpQoQ8eB7qs-zsL5MI4Fm59f40L2LDWTpmBdlEcKNJqn5d4a_h-ACpc8qn075rpPmUXjvSEPuwabuyZV0ijhQVzjRdEokrM9zfNifpKTBkCHXogHOUHSWO8&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSzdba0Jan58uLjd03qPc7pTKBcHI4bC1_XrzEPPSGfVaqfnOjHDSmNcluh1Ij3jlxlPyl4utTQP2DwHVFVp8XUkv813A)