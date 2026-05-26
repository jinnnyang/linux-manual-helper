---
title: jconsole-java-1.7.0-openjdk(1) - Linux man page
source: "https://linux.die.net/man/1/jconsole-java-1.7.0-openjdk"
---

# jconsole-java-1.7.0-openjdk(1) - Linux man page

## Name

jconsole - Java Monitoring and Management Console

## Synopsis

```
jconsole  [  options  ] [ connection ... ]
```

## Parameters

options

: Options, if used, should follow immediately after the command name.

connection = pid | host:port | jmxUrl
: 
  o
  
  *pid* Process ID of a local Java VM. The Java VM must be running with the same user ID as the user ID running jconsole. See *JMX Monitoring and Management* @
: [http://docs.oracle.com/javase/7/docs/technotes/guides/management/agent.html](http://docs.oracle.com/javase/7/docs/technotes/guides/management/agent.html) for details.
: 
  o
  
  *host* : *port* Name of the host system on which the Java VM is running and the port number specified by the system property *com.sun.management.jmxremote.port* when the Java VM was started. See *JMX Monitoring and Management* @
: [http://docs.oracle.com/javase/7/docs/technotes/guides/management/agent.html](http://docs.oracle.com/javase/7/docs/technotes/guides/management/agent.html) for details.
: 
  o
  
  *jmxUrl* Address of the JMX agent to be connected to as described in *JMXServiceURL* @
: [http://docs.oracle.com/javase/7/docs/api/javax/management/remote/JMXServiceURL.html](http://docs.oracle.com/javase/7/docs/api/javax/management/remote/JMXServiceURL.html).

## Description

The **jconsole** command launches a graphical console tool that enables you to monitor and manage Java applications and virtual machines on a local or remote machine.

On Windows, **jconsole** does not associate with a console window. It will, however, display a dialog box with error information if the **jconsole** command fails for some reason.

## Options

-interval=n

: Set the update interval to *n* seconds (default is 4 seconds).

-notile
: Do not tile windows initially (for two or more connections).

-pluginpath plugins
: 
  Specify a list of directories or JAR files which are searched for JConsole plugins. The *plugins* path should contain a provider-configuration file named:
  
  ```
  META-INF/services/com.sun.tools.jconsole.JConsolePlugin
  ```
  
  containing one line for each plugin specifying the fully qualified class name of the class implementing the *com.sun.tools.jconsole.JConsolePlugin* @  
  [http://docs.oracle.com/javase/7/docs/jdk/api/jconsole/spec/com/sun/tools/jconsole/JConsolePlugin.html](http://docs.oracle.com/javase/7/docs/jdk/api/jconsole/spec/com/sun/tools/jconsole/JConsolePlugin.html) class.

-version
: Output version information and exit.

-help
: Output help message and exit.

-J<flag>
: Pass <flag> to the Java virtual machine on which jconsole is run.

## See Also

: 
  o
  
  *Using JConsole* @
: [http://docs.oracle.com/javase/7/docs/technotes/guides/management/jconsole.html](http://docs.oracle.com/javase/7/docs/technotes/guides/management/jconsole.html)
: 
  o
  
  *Monitoring and Management for Java Platform* @
: [http://docs.oracle.com/javase/7/docs/technotes/guides/management/index.html](http://docs.oracle.com/javase/7/docs/technotes/guides/management/index.html)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVqZ1Yi_wuG2kA-x5MIoBG3dsbZItGrolZVi_GGWNxode0JVVUSuodR6V00v34YwoN2iNqWCyQplcldMkznpKsQ98BBQQ37IbJH7UYU1APL89fJFtHr-lElVDm5UgZfA8JRAFFpyVLwYxdGUym557b2qGPTdvwVTiHGarZUWZoTUGsZkA2jRk3uKnV3KWHWJ96g0ySLBNJVF9o4VYJxumxTNf-hbofatZDyBqk8F_WBKidISoJNqQsPmXHBWVFtJYbVwfvQR6qnXt1SXp9HN7OyeFRuyE2YvT5JThl08m4erJEg4XvOxwc14-vZd4FsFQsq7qmOe8F4JaURCBg6OHVQwRdOpeKi5QeCcviTr3rB3ayhi8ppGUmsCxhOgZqgjo5dAj00Lb7I-r7Z9i_Dtb5Wa1QaRq5yot3VDzWR1y2ZjsL3Ll1BxNfZXosx0A8SBWx2D_ZTNcJ-uZXJcQC_sU7kO5DseWyPJVnn3mabie0houovtTxvJqpeAj2FTrEjAY7g3V8Hk5ZWUgyvh3pqHCkE4OvnAem7E8jiyaw9EqBMi1blZX3m0MqURppR5viGQQFyX8cwwoVBhD213tEj_01bm0-Cqe-6Copb9-rse4OqoiGkDDtWXeaK7sfumgvYT-0pC3ie9o1Q-tXKI2HnQxv8Q2N7AOY3LR6mk9CCExIRq-WitkgKVh7MBGXNapYZfvdjzb3HH02eO7do8mrtK0NhR8bv1eT8wYgve58q6SQ_RiyTy1-_1FFmM60n0dif1m5oklKi00mRD0AsSCPs0l-gggjFkcr09t9HvIiODl76MCBRZWsSOa8WK0jQBIhsFDNLGU5WGT5Umstvz9aBFatVwU4iqcpbpdX2YBB0Qtyvm5DTeLuQZDECvu4L3M8EeSPV2t6O3HZH5aau2iIepGC0zq7VzA_d_H1P--qNF3rxvXqzgnK-JByEyjrMr-Vpz0sVPsIxSBjwPqLCd5HYg5Ijo_CKZBLXifgVvNXPmdhKQTHIixWy4teArdUuZ-nfPToeOpuMW3OX7vcoOJ8_4TToYNWEM2Fmr1j6WnX4VFZWhxCIEStrr0o9X97KrLKTdfPzfqxW6uyEtvgY6GFCeIzhtROro9nxQTK8Tytz-HGWyYtXIDPvboZlCN4M3a-vDUE2OPfM2EG2RBMu0vXJaVcJc0vj3Gp3NQ9hQfwGAzp12CaK66uAT_mgszcuf309SRfhis6f9pfUlHVYk_FD9R-zistaPqoXqE4kWQMLO2fNTAb-kZXdkaXyos4jzZCYBfw5Lp1ecJ6Dpk1sHJHWQCvqElxhtfsuo_M7Oku-wC9FfSZP-VDtK2_vCUHlsm13GK3ImjZSTq1RCDuVmOa9n8XQIAcP0izPgPerDhzE9gFO-CyTAT4JRV2TTrDRpRQN8QquvmxreUKlked68wbOK8J7SToLzgCmcmqrMSZB7NFp3TL24K6Cs0nafdoqZcU4ZGZF8W2jIRCZFjlxrdXpjrihgv2-eRn5wzhyLi_phCR37lyXVg-PEXtVMssywqJeuuvuwCnMm36mdMIB0b4pw0IMrpAUcHn6iVDFirLC-OFtN0l1CxNcd6QDmIFwvxtis8O0QQGo5q1a7QByyNLLrZG6Q131taRjcgJnfQtY4pPmEYwJY_EVf6p04PRcI6itUfiy4X3dHSa9KIErGVBPenKg-tsu2lb-PuC3e4GgyxLeVD_vbAHwXVCPnOC92o2SASw65jUtC6oCkqbYtW4ZlHFJ6ZqK3uU4jajRpECM_Qli6NjPqETG668veAPt0QmACkOanHcg8wGZf7MvE-mpD9Y-d0FCs_SVg2TMtRVoIf3G2_20ZBnwGvFfvEdZlBduq7h0ZL3hrn0nMxf2VyhP1noKtY81XNCa6FtL6b4CvqzOPfIsUMdQ4A3nKjfhi6Rpc9Kj8w6sPtPlhZpSd08CaCWgpmeOPezVL2hpK25Jv71esqRTz132otVuTvO88ko-vHB_VwtxbFjZ8ZQFhfxyI2nUPeYSX-nS5Wow-YGJcUsW3qOb6LxIqh9tdgWwPck0K7V_dWeXwRz1CftO7ljTP3pC8ABG5SJm15irgb2PBbOjgBOrJL0POAiKzIDpRIbOvLRl9N8nJH9wa5BjnXzSDMFLJlLXM_tx41oqFT8aVxW8wbZhA4s_CpjqLf-NpHLT-tMAb3s-ZakFTIf3IEhNQttbo7TVMjOHtqb1AsCI-bIuzmgTiORBH-mXfNBjolhKZdZEUSuZIcFbwxMO6idI-5fBmkVnKbqr9JvkIFkFh2_mtwdlB00NIm89gF39hqErXqFBzP-d5VPzWxjHaIGLKw5k_2RnCU02GIrWSMGe2MOUjkXdKdXjeRFbii_Mmkab8HW8gzljz2v-yD_Gr86f_I3QDjqLCMa0zlFkcV593csME5sXEUqUgYybt5UXzlJ_QTePU1CoNUFE2WYTzKKbfl3bU6XNN3E39fUmPpMSaFetswYNrl2DiLWwrYJv33b54i8xGTMdpnfL7MYLI0ziHtEGZ6NJu2T6rbLvJFmM&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQjO1QLk6DlbdMzOAdHXolPlkP2twFVHsia0dAgchhkWukljmmmeSdzHn51cZG9xjCBN5T2TemmlPjBwzF2sfUxlV2ZPg)