---
title: "javaws-itweb(1): Java Web Start client - Linux man page"
source: "https://linux.die.net/man/1/javaws-itweb"
---

# javaws-itweb(1) - Linux man page

## Name

javaws - a Java Web Start client

## Synopsys

**javaws** [-run-options] jnlp-file  
**javaws** [-control-option]

## Description

**javaws** is an implementation of a JNLP client. It uses a JNLP (Java Network Launch Protocol) file to securely run a remote Java application or a Java applet. This implementation of **javaws** is from the IcedTea project and is based on the NetX project.

A JNLP file is an xml file that describes how to securely run a remote Java application or a Java applet.

## Options

When specifying options, the name of the jnlp file must be the last argument to **javaws** - all the options must preceede it.

The jnlp-file can either be a url or a local path.

**Control Options**

By default **javaws** will launch the jnlp file specified on the command line. The control options can be used to change this behaviour.

-about
: Shows a sample application that can be used to test the basic functionality of this implementation.

-viewer
: Shows the trusted certificate viewer. This allows a user to list, examine, remove or export trusted certificates. Note that this only reflects the certificates trusted by **javaws** and not any other certificates or programs.

**Run Options**

In the default mode, the following run-options can be used:

-basedir dir
: Directory where the cache and certificates to be used are stored.

-arg arg
: Adds an application argument before launching.

-param name=value
: Adds an applet parameter before launching.

-property name=value
: Sets a system property before launching.

-update seconds
: Update check if seconds since last checked.

-license
: Display the GPL license and exit.

-verbose
: Enable verbose output. Very useful in debugging.

-nosecurity
: Disables the secure runtime environment.

-noupdate
: Disables checking for updates.

-headless
: Disables download window, other UIs.

-strict
: Enables strict checking of JNLP file format. Any deviations from the JNLP DTD will cause **javaws** to abort.

-umask=value
: Sets the umask for files created by an application.

-Xnofork
: Do not create another JVM, even if the JNLP file asks for running in a separate JVM. This is useful for debugging.

-Jjava-option
: This passes along java-option to the java binary that is running javaws. For example, to make javaws run with a max heap size of 80m, use -J-Xmx80m.

-help
: Print a help message and exit.

## Files

~/.icedtea/deployment.properties specifies the settings used

by javaws

## Bugs

There arent any known bugs. If you come across one, please file it at [http://icedtea.classpath.org/bugzilla/](http://icedtea.classpath.org/bugzilla/)

Please run javaws in verbose mode and include that output along with the jnlp file when filing out the bug report.

## Author

Originally written by Jon. A. Maxwell.  
Currently maintained by the IcedTea contributors.

## See Also

***java** (1)*  
[http://icedtea.classpath.org/](http://icedtea.classpath.org/)  
[http://jnlp.sourceforge.net/netx/](http://jnlp.sourceforge.net/netx/) [](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskWNohF4QpCnTzJhljHudvNQN1zHKmsl9wGa6No3brHz6bAyI07z305e9q-JWzm4mF1GuUnC8N1rk2epTvzG0m-wk9KBLkiKDXHO7Za9Fwtiesb9xAJNDVWbTShUqCcy7XRZboT_k_13YaXWbzBDlAVGx48JO4B0nIff4_A2gcHuhZuDoHH1XeLg1ub5LWl1inObdfNX5ajM09kN2pr0PWWN5dL9F7xFM0KnqJmxk9DOVcXusMng6ivHN8KD17TJFzoKiXvdifi69HbGpNZail1ljPy_JVascVSpo19jn44rTEnMQLuzJJlOgBkSTdtqBEtArpLXWnobjLcumLTWOGWwgxqQvbJbIInXNXG9HQUwFZ7aUch4FULLKiNIuzAg1XM1jPWZoI2vGaIm3rtr54eoTFpUapeaGdWHPgq2TFReSF__R7X41Rq77k4FsC52cCugC6LECyMPndDVXGnFDOzYCid9wSM3xQ0vrAGgGeuB3his3SnpkAE_vRiUG7pt0Uaq3w8RQcrC9CKWHlkOocyqLgvtEO6xO9BaC8gU1AVvXbNhOaWsp71FPVe1NG5z9FKh8PeQ7z5PU7RDT1gQgAIYAdF4V1NMcO98KCcd2Jj2Pcdcy5hGZUR_WAc7dbCKqZYcRFWPSp-7fcyeT8RcyI3_G1d2wPz6VTZOq5kkbRcqrRDiUg5hXveIpIFdW3jMJUakU947MZ5U1IfVJmhtMGrz4z-cPEPk4Mb-dEOF1nNPAgmBcAc-gAmLVDVjx3L6wIJRNRk23y50Qtm_OiXeMwWs-vrwixvtuGTuLAb-K27QpXRzk_lIb_ODRyBLpKeNEPQQIerPU5K4461GFHHrvSpc6BItpj2Ii5s7Sfos3GDB4s_EwtRsGFh3Fv0BVZkbf_UjGm4IHvQ-QapCkjJdRoO4JSrNgRzgutIth_GNcfTuLVcc3Wi3P1baeIYxTvOEOl8Cv8eCP9gzWCPZbDqQn3bFyO7GLr7O8g41aJdv5yBxoPngbgu5pUF-CGdF3ovY8HDbHK-1kNrAvZ3w78qdi7Wsl4bV35fXWlf50OSF4531is5e5w5OmZwc6oLgj05QWYKVRyR6CacX5Xlmqd2OpKQP23eGmJby_PsjzN3TdpHL4m3fbOuryJq9LSRmjiR4HOPRsiTucXIJQvv134smxiLSb6iq3DFtCSHOlUg6nsUzu783u4-rHuAz0stnZaoNuBleuypy8qMzlnGdLdiwlMpuo5RYFQfcYX18iYaGuk6VpnjUadDDSHPURKr2zQIohkXb4NowKPP_UJnWx9E5xG62rouE2LmlZv8pEetYNZXd7zysSFEIUoyIWyIQ3eCk0m2k8BQ0fnk90J-HB17UrP87AY6t6_BrbgySY-o2_422T3tN0cAirBnbdosKod6xQlYkcsFE24q7bAH3JshyoIqwegZVZNZ2HaE4e7cz8rqwM_9bh2FHdVKJlFtPWdA9VJnCHOyb1TiTviTYCfPorF2iEM4iiHE8TNKoKOZDIu1hhJKZ5TGbK2czYeki2mDImJApujih1FHiWzLx7Za0zjDhQ2Yx3kTbLVZR1-G3SIsb7lpyVfTKZBoCJ79ZBKh8-gAKWSuHxP-D5jzI5pkOGMw97f91BxgvvJ3ZbwvPU_W-tNx8U0ieD-x17eEUsNws1a7w49sJVJgb8SxLSGMRboxsfoNyUeNrYbIDcylQuQguwza8wV4n05YqpsebTv8yX-bGeYVtXYMn7PImMIKZC5FIUnvBo4gt7_Uj308fq-2hyc8OvQg-t8tL5jM2YUoL28hWzptkHbRoiTqWSAb45f9fc89vojSWnGfKxKXa5VsWZzoWf2PeJI7aIdrtqmUX4T7to0anPLvtzS8xmWH-M6IiG-QW52yoPz9E5o3zq7zJptzwLMjlarc4WYYGawTtRH9mEWsN7a7qsQ_ThJ1ImvpXxoc2NOZbqlBcXM_iVz82hmEVK8hydqU8JR6UYhjhTIRzMwD3mVRkaH7t5jwNvMwMuhXAkgWY19Fap6JbLV0LY1AyGhjjyIlSDlSb38yMeD8-W_S0z7S7PsIVR3R4JHB-iYaGI-I5UX7SWdC6Mi6c1B7zMnDTPA3MIcD_edpzprfAfOcEVCEoEiRFInxz3pJDv1xu1W-hShgxc_c1gMFoRNVsGoD0IQr9DQno1I2BPYm-YeHYy5wcOkdt9A9cqhsVl_CJ5H7VDrbECFx2Plwkwh57m_IaTubnTKWArn3cDW72gVFV2CKuLnlz01nSx6azabAyS87WcJHq68A9XCO2HeoavtrychA1_0UOYa_sXFkbhEII5VK9CJCVEVapzoGlqXQLExP-kPP0gXIW7MduwGUnxBb8PjCLpQtDexRAFtbGBeOufkCmgKe825GcEylPFUvzmZeEX7sZn1TR9Dd8Op9ejkZaOVhmi3_uf4SuH2fHK2rMswHTTfDdFP0JrdoxRnlzb9pohQO5dupEpJ6YnX7k7rzNtK8SAzPAiXSn6GkKBA&opi=122715837)Learn moreReplayLearn more