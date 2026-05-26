---
title: "jcmd-java-1.7.0-openjdk(1): Diagnostic Command - Linux man page"
source: "https://linux.die.net/man/1/jcmd-java-1.7.0-openjdk"
---

# jcmd-java-1.7.0-openjdk(1) - Linux man page

## Name

jcmd - Diagnostic Command

**jcmd** is a utility to send diagnostic command requests to a running Java Virtual Machine.

## Synopsis

```
jcmd  [ option ]
     jcmd  < pid  |  main class > PerfCounter.print
     jcmd  < pid  |  main class >  command  [ arguments ]
     jcmd  < pid  |  main class > -f  file
```

## Description

**jcmd** is a utility to send diagnostic command requests to a Java Virtual Machine supporting this feature.

Used without arguments or with the -l option, jcmd prints the list of running Java processes with their process id, their main class and their command line arguments.

When a process id is specified on the command line, jcmd sends the diagnostic command request to the process with this id.

When a main class is specified on the command line, jcmd sends the diagnostic command request to all Java processes for which the command line argument is a substring of the Java process' main class.

With the PerfCounter.print argument, jcmd prints the performance counters available on the targeted Java process(es).

With the -f option, jcmd sends to the targeted Java process(es) the diagnostic commands stored in the file *file* .

## Options

Options are mutually exclusive. Options, if used, should follow immediately after the command name.

: 
  -l
  
  Prints the list of running Java processes with their process id, their main class and their command line arguments.
  
  -h
  
  Prints a help message.

-help
: Prints a help message.

## Parameters

pid

: Identifies the process that receives the diagnostic command requests. The process must be a Java process. To get a list of Java processes running on a machine, use **jps** (1) or **jcmd** (1).

main class
: Main class of the process that receives the diagnostic command requests. When matching processes, any process whose main class name contains the specified string as a substring will be matched. If several running Java processes share this main class, the diagnostic command request is sent to all these processes. To get a list of Java processes running on a machine, use **jps** (1) or **jcmd** (1).

command [arguments]
: Invoke the diagnostic command called *command* on the targeted Java process(es). The list of available diagnostic commands for a given process can be obtained by invoking the **help** command on this process. Each diagnostic command has its own set of *arguments* , which can be obtained by invoking the the command name followed by **help** .

PerfCounter.print
: Print the performance counters available on the targeted Java process(es). The list of performance counters may vary with the Java process.

-f file
: Read commands from *file* and invoke them on the targeted Java process(es). In *file* , each command must be written on a single line. Lines starting with # are ignored. Processing of *file* ends when all lines have been invoked or when a line containing the **stop** keyword is read.

## See Also

: 
  o
  
  **jps** (1)

**jps** (1)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskX1IsD8GPy_7ZpfRiteYvXDrOIbdPI2JIFvVH7gf1-RnorsYZ6gW4gLcZqeRFQd-STPaTR5qkbiNgfOVyXYL32f8UjyucoUzot4BUrx3uLAegg2L3p_cvrmL5VpejkQcwoXRucrpcyifrVH88xA0zSKpVFp0MhRvm0vAS71JbhnTZ800iSWG7TRh5Y0AfDA1kp68R6UQMu_2c3VaKgTC7kP36LhtHlADxwZRw0uk3btLvbMziYtCrdZSHzJMlJ37b7Pw1YBwYf4ybDSSKbYepNlolSCj8zLQYZQWo5Fo5H7UAx3mMh6DMThVBS8CXyI5Cd2ys9jb3JaEmbbZAjf-ME2qae-MbuPA0EFZDc2M4citfSr4ovmHFN9gpoFtY9vYXF26QecVOWQptUbgERDlmWcRPoTRlEqF9HJz6zNxQF3US2VUi5Xwsf55Q6_VvM_VRe_XUcdFW62UJyNsd96M6WxbHwV0NkEOe-EaUGe-IQJjVONIBYNusYVIl5yCNkDgH-_gcQoUVssodYPHoEq3fW2gNGbGoyUwze4G7B71MrKDmyK0isT1Qg3sN5D0-ZS3EirqJaajpMFuHq-q5myTBsycJe0Ckc5YixJCbYXByiD6Gynr1O0FxQemqaJPSxPDQNnUUtZ72agTay3SleYzbXBtCu3X0DMsaITpX-_SDqGzJLwEYwm1YviGELg4Q_ild-TA69YUS2VIcxC3U4boTsf4p_oTfWaA1iuVoCtRe2BU6uvsp9TG5XFCumstYGa879oOjIQcVIEQ-oFoWBpu3PIKkC-1DFnF8hCzx7cG1zhtjPgVmJmNq10E_i6cAOjATiuIvZFyJ_55KyEnvW9s-OUFt42DshIeSRlEvU1Jb44NP7dxTJ2nEtyByOlg0496Veh2vqXuY5boXmzS7T3CocSqwvkVIcqyBUr49ASG3vUxpwHEuPSJohGgvTWzUFOhyzWUNcGeQHMtoqEetWc8bGxj1Qz6C65TEYaRB1VMue2ZxU3-PmxT_gnD-1r_TUVhaxnVq1LqGqfFMyROHazGaDLZAmwvuqVo4TFI7EC7RFjYnQtfOisoI_Ww_sCkKNnSmTk3JEFoa2wyobewJzYffE_m_PJsFu5lF4ajOxlpV1a0PR29f6hnl6jZKpvs9yw27OjK4Qg_XRAx21EY7vnun1exUbIprOnFLVnQiZDm8J-isvSHWxvcZqsiG_ypjbvB-V-yn-lRWFX9aekh9EKDGHuwnzbt-xoAbSslfItLicqOs3EmFLn_gXN0myW6bSnGBdwq2wv_cUggc5VXtKTdQo7Yki2wUoeJzmxMh1pgryoUAOVr7JkEYzjkU8liJ1cwqPjVbAVXAcV76J3qRDNbqIM_iU7fEItr85JrdgQlzYMhDwvoHYPxCVdN-R9vEUDSxeSU6ikVVLjvynK2O6HanbKBcUhowawUHLoL6wJytKqidivG99tk0oBsthLpCsHusLK6xmemSaqfBST1nZdMpg5zqLm4VBVuPNrJEyr9nOyJFoMjVgOLElO8X_eWUKFJHJWNaMfP2nkennUcK4Plamgg0xgTQ8y7bM8gsrt9_HxPWn6LbWHw1l2mxdVJv02Vn-xig8CsR6PH7bhxO9TdB0l9eeHoC2L_pUiWgc3BtuAYpbA-Dw6-R7iSWWNSHzbSINIrJYQJaqQWJDxYHS4usVYGCvFHcZqZFXO9A51SHBsU05BYH_f_WFL7P0BTBE3-AXG_DRK2NyvpdY8BJz0HkosVRzyubon3CSU065ngJ1wSdD0avdV6uBY8nw9AYmTe7vp7xVVhMS17IVdm3gqaA3sxSSq---linluRbn_S62BFLXXtfxKk9xnxfo8uU_W42XUGIYgQifbD_IdKtUJH-zmCcoIn3psZBYy2kfn77mKhSmmayKFNjeEqhgw3b2wj5OFB_QEwvW2eMEspr8LttoQPisxH-ZKaOYPT1sfYeCMNuxo0Fuf4PZnl9eUqI3Q_YI5HTdMOKuvmsAyx7Z9--dGfbqsLzhvECKL41hX56YInwvfi1TonJDgtpWGUJiVc-rBDqLq0wme3X-1bZcNKz3blD15ZYWgBxVTWXhb-hkMpMPefspYAVMHwn_98eu4b-nRDDLm-9VZH3689ZPV7SszPirawOCQN54XaXC94iCiQR02E6Czl5Il_Povz0UnAkWANTRGtUj9rWFjdWXnTX574FAjV1Tk2Yb_xHgaIubU_0zlrbThEzl2wY1xEbwOFsVMJDBc930PUKJZVPBE85VzhIEUy73IJk-cooKSFGHZzUIdv6ws1z0g3F40VAZIZ-COiCiN-euBZRLowUOADjm964Uu-yjGAE7duBWzvfIYTHTum6NfaBi_O1cBDc41E5CB8ks8jplSlyrYJ7obx0X0uz-HxwVtWf6lX8KDmHWmyuiAnV6djMPf5BM3bzm-uzfAcS7P_G6r2YGFU4wUl2KNCi2apz2-_dFRJk7GwsE07E1-M_tBv5kFUzM_dMLYUThpMHikfbR37BDS&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTrTRzklaC_KFp55gxG351c_oL42Bbykz0oLN84DCgdhqfq_2lvcfIJ8Z7_8nlGjYyNCE0AT-kRSnTMwcRuyKtTbaS5gQ)