---
title: "perf-probe(1): Define new dynamic tracepoints - Linux man page"
source: "https://linux.die.net/man/1/perf-probe"
---

# perf-probe(1) - Linux man page

## Name

perf-probe - Define new dynamic tracepoints

## Synopsis

```
perf probe  [options] --add= PROBE  [...]
or
 perf probe  [options] PROBE
or
 perf probe  [options] --del= [GROUP:]EVENT  [...]
or
 perf probe  --list
or
 perf probe  [options] --line= LINE
 or
 perf probe  [options] --vars= PROBEPOINT
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/3204214269030233115)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=CXewureUBaoeqLsiOjeYPn5PQuQeoyt2ChwGk8fWXyRUKEAEgh4n1AWCJi8SE9BOgAeyz8sAByAECqAMByAPJBKoE3wFP0CPDPZlTZZkoLvyCtmxNTBZuQdFAGmBmgL6yi7oec_J2jPdk-Oy4kr6HM8ZzxNHboS3zKWvrRmAY5ceE2bxl3FrKNg1e7svU7wG2Z6UADJ89R18H0KOrznbHoDoi2lEQ53_BlzSxe39Wne1l87MwrpFojNXv9AJir3U0gVwfzyrhhLXIuLWPWWLZPyenQ9o1RmJmKTMlUcGaBFLvujEaOB1IgbEeddkIlDT1FOuYveUbofbwViUyhmogqGiymKgeQJM35b-cu4OOyGhVxD4_sbJoH05f3o7KaOhMNYYywAT85OaW2QWIBYSOz9ZXoAYCgAf8y42_AqgHp8yxAqgH4tixAqgHpr4bqAfMzrECqAfz0RuoB5bYG6gHqpuxAqgHjs4bqAeT2BuoB_DgG6gH7paxAqgH_p6xAqgHr76xAqgH1ckbqAfZtrECqAeaBqgH_56xAqgH35-xAqgH-MKxAqgH-8KxAtgHAdIIMQiAYRABGJ8DMgiKgoCAgICACDoPgECAwICAgICogAKog4AQSL39wTpY_p_6lrexlAOxCVcpzJWdtOaIgAoBmAsByAsBogwDkAEBqg0CSlDIDQHqDRMIgrn6lrexlAMVSEfDBh2fCTR38A0CiA4J2BML0BUBmBYByhYCCgD4FgGAFwGyFxAYASoKMTg2Mjc3OTY0MlAGuhcCOAGqGBcJAAAAABAL80ASCjE4NjI3Nzk2NDIYAbIYCRICi08YAiIBANAYAegYAcIZAggB&ae=1&gclid=EAIaIQobChMIx7T6lrexlAMVSEfDBh2fCTR3EAEYASAAEgLZTvD_BwE&num=1&cid=CAQSiAIABaugfaH59QM0zfHhiKJiGH34mdia6X8ojLLkB2qFN84ehUAM7-qHZ7QpDiD-ZQBF_gvbCaNymhG0c9Ys1u9otWKBP5xTBlLzasf0R-LOPTKnLhQmjE2jN6tYR0XPUikhnqHuY3SRadXKHnebEddLdKelNlSwAO07pNnGSoUjQzxmOxAco2aoaV0AVV-ZgCpb6OSR0K8qRUOkTUOVXpRiy-JkEIShEAzvQXiODAZ8-HnCErX_Vt66BGecfxXnMGdMFJMuRJbIkjqHaqnUxmkJyHXFPKONRV1ATwjYO4keHSJ3QStqfjT5vaTlpSYGJal269JbzS2UReqYPs8WkNRoV7jov7Fc1nkYAQ&sig=AOD64_1Ebs5BCZSANQkxNrBAeivpXgVXiA&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/default-261/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D195737268860%26utm_campaign%3D23535535876%26utm_content%3D803330621970%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(simple_workouts)_tm1(beginners)_tm2(workout)%26utm_adname%3DGAbestabv4AVGcb1v2AVGci1v1_v1_cYM_dST_pic_MM_tm1(beginners)_tm2(workout)_len_p(google)_aMs_gM_300x250_22-07-25%26gad_source%3D5%26gad_campaignid%3D23535535876%26gclid%3DEAIaIQobChMIx7T6lrexlAMVSEfDBh2fCTR3EAEYASAAEgLZTvD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskW-jpisUISoqW6XCfaSvE2Tt5GrSlAwSRlrnPxQcl4-JFgUqQ9sLdawVKmNqhM3muuhREVhXJU2xl5QuPI93V47nO2yVKLQ0ybRNyfhTYBZeEfP0JYfufDfh1wrM0wPEuRHxeZXFopG49z_Rvd4RAdggDfZpWbx7owoRg-R30yXvPkvX1recjsJmnxOGZr6uqLcINhwWH2b6soO97ffmV81AWsBvDbVcsQZFKUxPjCGbkk74djT7juRqvWU3gQggQJmidVL8VGQ0ZuK_0JDJFTAigZ4JBktLETkAMqXyF64EYW-IuhCM4G5KjnYY8_bYXpg7NuUZLgBGOtG1yTe5P4y66ZgsNRZGNHIX4sX2REbF5d_80VKObDYS1Uq8J8HsHiV0uHe04LJd__D5aGU65OqPloaDJ_fP-TO-cQSU59dDHFkkDdFR2bcZ9N6prw0ItCJTI66vfFyr5JApprs-lTLeTCyhiKDGdXyvO8JKPqE_SYddOBDnep956_9vOoYFGHPlBbSdCEDL3155ezk4_w9bG2aDhqj2PwdYNwiS18F9B_q8cNIxKXBU746i_kI55iCkE1lDy_5bpn_EAE_iuHYZB5jojhkSzSsXfGz687ONRZOpAlexL7yMLVQLxMh1C7lfEvRUF7j7jST7_ZFMjU6peRbCc_zwORA2z7Pr8nbxDL8dp0elbRyWvfowyARh_dDCdWDqTMpFUGdeEHJnPC2SX_k_P7RVSUscUhqkf1N0lq4jFNdmUteb9tZDbStM1ISm0BW18RfDwUOxbrGhhJiLDzbNVRNosce3ANZOXGZWEwYMS77iiQN4OVQ1QUSHs0aNJVC4z1pm72hqhquGXkaqL-lHVUHphqSvbCG9An7EPwEdGdv56cLZzOZ4yDZTY384LNllHg2YdeEf6xlrK9-kzLvpfyfN-60-NFlsvD88dDA0PRSb40SZRRD-d6_p5P-U7jkQFEx_xFsvljbbOuLQ1ZM8IE6PwZ0hszrXAn7iNh2kVVD2FQ0FOiBd5A94yBghH6sRDG910hUPhIlrXmeJq3VuS5LphiPBx3nVgl6ODgQdylEM2j3eROGSQE4Ahcr5g0gMBk90cNEzOW2Cus7wDfHlMMYRClxn7-4D9JM3DwnafbJoNyTqLaAcK-b6Ht5Kr8_rVofUq18RxCt-L6ldAoMujEalGv21moWO03f1pX_uWTFy5_4amwkmCIriN3vVcAnAa40SmyNdxW_Ll9IImdmlzxlQwMV5FZ_wK7oqzLgZkVK60Wd3SowOa-vB1cVVbeKLkp7sGA6-9VvKjVmlUxE8mLAqbs5Zi2D-XpanZbl8vfPmISyBwGSt3o1kyXDiqsmU0ZxN9I4R0a6DdqPWZRegpjiMo2Fj25J6wGba9sD_2cgsCp1SsT5QzW-sOw5Fv09KZElVf83fi95d698K2kk-E7XWce4-5SXonZhhaAS6VflE3L7ujsrW4yh0x4nwuURR8d7fAxkj-wzC3_-ljGMcOHfKkq0Xh62zlbIu3J3mf-u_wfH4K3B1rs9RbzZGlchbPy9REjtg-mSn-fSn7qZ37-Diy7vCU2U7orK8TMZGcngm4T2ftxPUUmg_Xmz4Jl5WX_-QwF3LAG_2krd7edLUJ2gy_XajCg6wYBhrBdC6mZbdkfO27R4vyPpWOZu14Qwz4nl684K-qk4vCPcrMR1XISgz6hLuGoRDjK8YkF3PWtm3ylUSF6K3Rd8G4KAwc6LJph-Pu06iV0_0O3CSseD0U9bftHvsZSajIZJVrtAwqt5svh7qnx1TPkfUaZoOrJOJnytzC1CVr9c_j5U7Wv2bbjOFpmJpa5_xxZvvJ4G5HhHzJ_uRZFbFoOLbQBZhE8cCoXSGWyepg_GU2MZOukRGgSMncYU9mFiuhDv8TN5US5R6PD8CqusOk7IVkSuBe8yf99h6E-E9vDXT5u0iFnS4hoDtJkvVZXZFjqZC2bMR2TjdLnnfaCknChAlXkYQWHydAiTHHeGa1ngfKHbGfkxn0YB1ntxA1IsGCn0o5wLE9lf-6cbWaLPqxQVd73wigdlPRBQpLTmWNv2he4vCNB_DOfYJMfVgddOoQ3_E3ziTdAdHKxZgyh2TLheKjLpGL5gEam_LJY0INyKzpOXOuP4cqTcygsUJLvD_0R4_w92MAw8ba98UBB-b6KFTtrZY2Vni4jW9EG5kXy_QxsOOCvkNk-przLd0s66KNMpWFIIdkSRhTF7kHaQclKO9KIIn48rYbhaGWYRekJXNH0YWei_Bo3SHXoKJZSf9KDZ7WDNwVqnOw-_C0FynTIl-X5zHBRTWQ8nsx9iWKvYL5S5zBcUMnr3IDhY1uFCWS2L2C5IKu5RKS_Ve4YMD9AqvRFqV9TgJ7u2LvC8KFxhOoIoPJAEzvswfV3t2cpwwCbXdFroyCgmEz9xhrPkkqBrrrG73S9_sYrIU8UTA_WP6L9qKLYt244d02jm7CziXj8mQ_7-vXIoqELsVlOjxNm0-T3uFntv_eDvmGSaINr_6g6eN7QSHkaqwOQeEQNS33aeSrTPVFcs27VM_HDtyspvsl0kOvoOOkKDE-vR52gCIJDfHb_DxFh4k_0iF-WeqTN3akxn8q-MjoRMc7tAsXXfMIJ2dRbYIgBmXVbJnPnu13cquOXgO3biclcD5v1HoeqW_A5TLAb-SxMjMLsyDGE2Zj4oy-QXZ7E0NLJ0GUyBmjvZCoQEStglnIIMdWTH21p6ez5vs9l1-Ig3jtmlEYylCRHw4jlfEfHNB_KU5cGnqUNQ_ewpXejjCvkZDsP65eXv_oI57WgtrPuQzGwH9bC6Lr8A0eEZrluPiIdbXLco0G_PcSMSTzU&opi=122715837)

This command defines dynamic tracepoint events, by symbol and registers without debuginfo, or by C expressions (C line numbers, C function names, and C local variables) with debuginfo.

## Options

-k, --vmlinux=PATH

: Specify vmlinux path which has debuginfo (Dwarf binary).

-m, --module=MODNAME|PATH
: Specify module name in which perf-probe searches probe points or lines. If a path of module file is passed, perf-probe treat it as an offline module (this means you can add a probe on a module which has not been loaded yet).

-s, --source=PATH
: Specify path to kernel source.

-v, --verbose
: Be more verbose (show parsed arguments, etc).

-a, --add=
: Define a probe event (see PROBE SYNTAX for detail).

-d, --del=
: Delete probe events. This accepts glob wildcards( *** , *?* ) and character classes(e.g. [a-z], [!A-Z]).

-l, --list
: List up current probe events.

-L, --line=
: Show source code lines which can be probed. This needs an argument which specifies a range of the source code. (see LINE SYNTAX for detail)

-V, --vars=
: Show available local variables at given probe point. The argument syntax is same as PROBE SYNTAX, but NO ARGs.

--externs
: (Only for --vars) Show external defined variables in addition to local variables.

-F, --funcs
: Show available functions in given module or kernel. With -x/--exec, can also list functions in a user space executable / shared library.

--filter=FILTER
: (Only for --vars and --funcs) Set filter. FILTER is a combination of glob pattern, see FILTER PATTERN for detail. Default FILTER is "! *k???tab_* & !* crc_*" for --vars, and "!_*" for --funcs. If several filters are specified, only the last filter is used.

-f, --force
: Forcibly add events with existing name.

-n, --dry-run
: Dry run. With this option, --add and --del doesn't execute actual adding and removal operations.

--max-probes
: Set the maximum number of probe points for an event. Default is 128.

-x, --exec=PATH
: Specify path to the executable or shared library file for user space tracing. Can also be used with --funcs option. (this feature is unsupported in RHEL6)

In absence of -m/-x options, perf probe checks if the first argument after the options is an absolute path name. If its an absolute path, perf probe uses it as a target module/target user space binary to probe.

## Probe Syntax

Probe points are defined by following syntax.

: 
  ```
  1) Define event based on function name
   [EVENT=]FUNC[@SRC][:RLN|+OFFS|%return|;PTN] [ARG ...]
  ```
: 
  ```
  2) Define event based on source file with line number
   [EVENT=]SRC:ALN [ARG ...]
  ```
: 
  ```
  3) Define event based on source file with lazy pattern
   [EVENT=]SRC;PTN [ARG ...]
  ```

*EVENT* specifies the name of new event, if omitted, it will be set the name of the probed function. Currently, event group name is set as *probe* . *FUNC* specifies a probed function name, and it may have one of the following options; *+OFFS* is the offset from function entry address in bytes, *:RLN* is the relative-line number from function entry line, and *%return* means that it probes function return. And *;PTN* means lazy matching pattern (see LAZY MATCHING). Note that *;PTN* must be the end of the probe point definition. In addition, *@SRC* specifies a source file which has that function. It is also possible to specify a probe point by the source line number or lazy matching by using *SRC:ALN* or *SRC;PTN* syntax, where *SRC* is the source file path, *:ALN* is the line number and *;PTN* is the lazy matching pattern. *ARG* specifies the arguments of this probe point, (see PROBE ARGUMENT).

## Probe Argument

Each probe argument follows below syntax.

: 
  ```
  [NAME=]LOCALVAR|$retval|%REG|@SYMBOL[:TYPE]
  ```

*NAME* specifies the name of this argument (optional). You can use the name of local variable, local data structure member (e.g. var→field, var.field2), local array with fixed index (e.g. array[1], var→array[0], var→pointer[2]), or kprobe-tracer argument format (e.g. $retval, %ax, etc). Note that the name of this argument will be set as the last member name if you specify a local data structure member (e.g. field2 for *var→field1.field2* .) *TYPE* casts the type of this argument (optional). If omitted, perf probe automatically set the type based on debuginfo. You can specify *string* type only for the local variable or structure member which is an array of or a pointer to *char* or *unsigned char* type.

## Line Syntax

Line range is described by following syntax.

: 
  ```
  "FUNC[@SRC][:RLN[+NUM|-RLN2]]|SRC[:ALN[+NUM|-ALN2]]"
  ```

FUNC specifies the function name of showing lines. *RLN* is the start line number from function entry line, and *RLN2* is the end line number. As same as probe syntax, *SRC* means the source file path, *ALN* is start line number, and *ALN2* is end line number in the file. It is also possible to specify how many lines to show by using *NUM* . Moreover, *FUNC@SRC* combination is good for searching a specific function when several functions share same name. So, "source.c:100-120" shows lines between 100th to l20th in source.c file. And "func:10+20" shows 20 lines from 10th line of func function.

## Lazy Matching

```
The lazy line matching is similar to glob matching but ignoring spaces in both of pattern and target. So this accepts wildcards('*', '?') and character classes(e.g. [a-z], [!A-Z]).
```

e.g. *a=** can matches *a=b* , *a = b* , *a == b* and so on.

This provides some sort of flexibility and robustness to probe point definitions against minor code changes. For example, actual 10th line of schedule() can be moved easily by modifying schedule(), but the same line matching *rq=cpu_rq** may still exist in the function.)

## Filter Pattern

```
The filter pattern is a glob matching  pattern (s) to filter variables.
In addition, you can use "!" for specifying filter-out rule. You also can give several rules combined with "&" or "|", and fold those rules as one rule by using "(" ")".
```

e.g. With --filter "foo* | bar*", perf probe -V shows variables which start with "foo" or "bar". With --filter "!foo* & *bar", perf probe -V shows variables which don't start with "foo" and end with "bar", like "fizzbar". But "foobar" is filtered out.

## Examples

Display which lines in schedule() can be probed:

: 
  ```
  ./perf probe --line schedule
  ```

Add a probe on schedule() function 12th line with recording cpu local variable:
: 
  ```
  ./perf probe schedule:12 cpu
  or
  ./perf probe --add='schedule:12 cpu'
  ```
: 
  ```
  this will add one or more probes which has the name start with "schedule".
  ```
: 
  ```
  Add probes on lines in schedule() function which calls update_rq_clock().
  ```
: 
  ```
  ./perf probe 'schedule;update_rq_clock*'
  or
  ./perf probe --add='schedule;update_rq_clock*'
  ```

Delete all probes on schedule().
: 
  ```
  ./perf probe --del='schedule*'
  ```

Add probes at zfree() function on /bin/zsh
: 
  ```
  ./perf probe -x /bin/zsh zfree or ./perf probe /bin/zsh zfree
  ```

Add probes at malloc() function on libc
: 
  ```
  ./perf probe -x /lib/libc.so.6 malloc or ./perf probe /lib/libc.so.6 malloc
  ```

## See Also

**perf-trace** (1), **[perf-record](https://linux.die.net/man/1/perf-record)** (1)