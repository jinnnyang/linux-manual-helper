---
title: javah-java-1.7.0-openjdk(1) - Linux man page
source: "https://linux.die.net/man/1/javah-java-1.7.0-openjdk"
---

# javah-java-1.7.0-openjdk(1) - Linux man page

## Name

javah - C Header and Stub File Generator

**javah** produces C header files and C source files from a Java class. These files provide the connective glue that allow your Java and C code to interact.

## Synopsis

```
javah [ options ] fully-qualified-classname. . .
```

## Description

**javah** generates C header and source files that are needed to implement native methods. The generated header and source files are used by C programs to reference an object's instance variables from native source code. The .h file contains a struct definition whose layout parallels the layout of the corresponding class. The fields in the struct correspond to instance variables in the class.

The name of the header file and the structure declared within it are derived from the name of the class. If the class passed to **javah** is inside a package, the package name is prepended to both the header file name and the structure name. Underscores (_) are used as name delimiters.

By default **javah** creates a header file for each class listed on the command line and puts the files in the current directory. Use the *-stubs* option to create source files. Use the *-o* option to concatenate the results for all listed classes into a single file.

The new native method interface, Java Native Interface (JNI), does not require header information or stub files. **javah** can still be used to generate native method function proptotypes needed for JNI-style native methods. **javah** produces JNI-style output by default, and places the result in the .h file.

## Options

-o outputfile

: Concatenates the resulting header or source files for all the classes listed on the command line into *outputfile* . Only one of **-o** or **-d** may be used.

-d directory
: Sets the directory where **javah** saves the header files or the stub files. Only one of **-d** or **-o** may be used.

-stubs
: Causes **javah** to generate C declarations from the Java object file.

-verbose
: Indicates verbose output and causes **javah** to print a message to stdout concerning the status of the generated files.

-help
: Print help message for **javah** usage.

-version
: Print out **javah** version information.

-jni
: Causes **javah** to create an output file containing JNI-style native method function prototypes. This is the default output, so use of **-jni** is optional.

-classpath path
: 
  Specifies the path **javah** uses to look up classes. Overrides the default or the CLASSPATH environment variable if it is set. Directories are separated by colons. Thus the general format for *path* is:
  
  ```
  .:<your_path>
  ```
  
  For example:
  
  ```
  .:/home/avh/classes:/usr/local/java/classes
  ```
  
  As a special convenience, a class path element containing a basename of *** is considered equivalent to specifying a list of all the files in the directory with the extension *.jar* or *.JAR* (a java program cannot tell the difference between the two invocations).  
  For example, if directory *foo* contains *a.jar* and *b.JAR* , then the class path element *foo/** is expanded to a *A.jar:b.JAR* , except that the order of jar files is unspecified. All jar files in the specified directory, even hidden ones, are included in the list. A classpath entry consisting simply of *** expands to a list of all the jar files in the current directory. The *CLASSPATH* environment variable, where defined, will be similarly expanded. Any classpath wildcard expansion occurs before the Java virtual machine is started -- no Java program will ever see unexpanded wildcards except by querying the environment. For example; by invoking *System.getenv("CLASSPATH")* .

-bootclasspath path
: Specifies path from which to load bootstrap classes. By default, the bootstrap classes are the classes implementing the core Java 2 platform located in *jre/lib/rt.jar* and several other jar files.

-old
: Specifies that old JDK1.0-style header files should be generated.

-force
: Specifies that output files should always be written.

-Joption
: Pass *option* to the Java virtual machine, where *option* is one of the options described on the reference page for the **java** (1). For example, **-J-Xms48m** sets the startup memory to 48 megabytes.

## Environment Variables

CLASSPATH

: Used to provide the system a path to user-defined classes. Directories are separated by colons, for example,

## See Also

**javac** (1), **java** (1), **jdb** (1), **javap** (1), **javadoc** (1)

[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskW78px2e1MqwlKg-Kjvq1qY-VU-9Jb7XLIWGMPXGDdLsmxTWwjutM-3O60bQutBqFc3fDNbVPcadIvzToKereyLxudZRjvmbO0qjMZgxbfJOZ_hgh8LvOrO9uc71VxTprnHhIwhlRlHjQdMNAQDa4ig8WEgq4wH1tWCl34nYMQToMYIQs_aSmC_IaSv3K9ZhaWcLZYVwpix2-Z3k1Joy2cZ0KZStN6lb31n9as8gDiWp2quSr5cB_2RIO1OGLa7jnH7XDXK_-cba6KIAGg4OlKyd73mZsxb8C3DEQk9SoUIYWpT-mX86sfzNumIB_fr1NCzmnRD6jq7cZbNnQB1HuXWrbpty-zZy0040fEcZzpKwIROpoAldaQIfqCjO4sxjVJrmiwd-0ITqsPxcLM8BaLvFaTSkgPNCbDdzRlHVGuxpYetSX8OcwaWFiD9EKZwaRhPYyZUfWg-MIj2vAT1LXkwtir5a78Y8VHEPQTm2FVjGRlXdnC63zg67mzgF-uR3hI5nUkYBdN0QUFjh04cHrsxpwR1AAgyDzUWNP-0uIZRd0G4gowcnhxmzh6UWCs6Wo_LfDfHoHN9RTlp4_RonBXk2Ziub3cSrlwfZ8_pgyY1mMi7n_3-w1zW0uXgiNu93Wa3Z0RcKTqMZKvRIrksNXdQwpQyN61VE6am0w9oa7F2kqHdQoanJczprw51SbOh1s6Bt4w-mmho9gSwiiWo3QN6Dl3Kj6VLyOJt8zn-7vKvChzP1BgPIkE5BtUcR_avKNuuKAizCCH9_emQUGUVqwgyjYj3fSrC7e8ygsqsLMW55YJkGhgnSuqNZA3QLzQNAlD8O_V9xSxTpKjZugMbQ-W9wbs13K-XY2oxJhWEI6Et2fWPei3LGvgSSkuS9pDKann04Fzie3D8Opjt7uwEVlyEtM5iVfbrzQZfCSguLjXbFwrthEVcfJZdX0AIyQPp3_yviFPI16aK38AFbG6x4y8lXlhCA8ASJ9k20swp5a8NmubX1kQJt_ICMo_T8cE9xiCM_aIv8Ov6UshMfHHsAd3KGmuhuPHVPKWdw7vgbVqxb7fxdgtmnYfSswMatl6u-F6N49rNKJIyiaEBcCtdfc0GQsjS63hJRhngTYzXJ0bGetogISlWLO6HzOxeWgyCpiRZQeFcBuVHSeNomJ8vzhX2Hfbo_gXbeLsfx1C5Ld5DFeXoyboxO_e5tFgNfl-4eE9DRjZiAQmsCth3vJtTAX79ig6a_NWszwa9wXkzJRwpqLOqGTH6j8lsicALcwmh9MtaLOvRZ9luRNZdo4q54TbNRRolepewR7fh1lWbn1LnktazGFpLvsdwmV214GTDLfYDIkoKaaZj03Jx_k5FPb1UVswkooil_0uD9sSkEYVlK-99Set5tMnK2SOfxXcLOiBxWs3KbOVWwP9GwzN254pElgpH-lxaKvwNVHtlI8nToBm9pzqFdpUtN0bRYRMx2ejruvu3A7qRNuMnef-KHBFAvM2-DlUFjGcwTfrSrkqqsx5oYSwKF8Np49-NbZpZYtopHDxv_RsFK8dOllpogaK0CLMFfHokKxuvg2JjTEIfDYCiozDFatMBTVpVsb_4JWAIyDkJMLDMQ1brdSgChWhyb2p-iPfIWAf3LlU3OCYdTSSFzPKmlpLxlcH9SReKhhV9ADR-z7lvyChVgHrh8v6xdCO78u0hvgBBn5qoexsP24CmYXehgd9bbstCzpK0Rv1zhN-tVcqMpfG5LcCnN8J4ZFI_RHml3VzwwpSJpCpNfhNo4t8N07hwBwfYT9GvzRa6p17JOde0AffKdLngclzaRHK3T2KCYFXOKe3riqKNxamCCcqoMh38iv0V6BIFHVcH25gjnN1-Obv5qh1uFNEHttpyib42urR8wNWMcYXVXIVzBUMJEfnIOV40CDRh2f5Jm75YYRscyI6KKww4cg51cqLIHHjqO4DlmcOSOoHAUzYhILxOFqoDd-IfuHDD2I3byq_Yyd2Ts_1AwsuyoPVIubelBBppx0WOA1ciUc--fUQEY8NSTQkMfqMeMa6sTxGsimChcs_qH_hOuZvuuNPqhToKp5YdCCYRpgIQlyh8TTNXMPEOAnr93ASVaRBiH5inc_BvEmRVC3mlBkk2_p4zN18_nIrkFv17A_JhHjOKt8zRq3FH_i-1_W8nm0d86te3bIIbJHrgatp3sD8-QnwFM4VjVJun6WW-4wEskh0IexnVPj_1LSGdNvmnsPFEBHhUdV737vL2L50l7q2VvLe9QZ07zWvDuq-AB7DwhKSt9bItbsL_QxzOmupv4vQmS8Q0xJRhuT99trfZ_1oBFWNuOJve6CZOHSX06AfpXJFwKnFFT8tn7gCEwgGb80K2hL4JAcEL2WMhFBp9pDmlbL3BgGChbOspQdfwlw4l7AAB4O6rufeldUyJgRtXyW3Dnqah8RGb9OPwpopd1SzV0ID9bXUCesCCATYKP6Dex8OVsBWEXy5uNC4LOD-id_vHXhFWZ-NCoMcw59-zyaGvuQbMhQRAdo5fsXYHKL_bSz_Tpy2g-N6v&opi=122715837)Learn moreReplayLearn more![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSOhKGsQPUpSsOy6fDS8TK-yIaNK4DPnKEZkzHIfjhogTkp02iNna1kvcsddGpxOISmZtbaivT270w3SglVpBAQpz8xSA)