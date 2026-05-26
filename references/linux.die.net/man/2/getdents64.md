---
title: "getdents64(2): directory entries - Linux man page"
source: "https://linux.die.net/man/2/getdents64"
---

# getdents64(2) - Linux man page

## Name

getdents - get directory entries

## Synopsis

```
int getdents(unsigned int   fd  , struct linux_dirent *  dirp  ,
             unsigned int   count  );
```

*Note* : There is no glibc wrapper for this system call; see NOTES.

## Description

This is not the function you are interested in. Look at **[readdir](https://linux.die.net/man/3/readdir)** (3) for the POSIX conforming C library interface. This page documents the bare kernel system call interface.

The system call **getdents** () reads several *linux_dirent* structures from the directory referred to by the open file descriptor *fd* into the buffer pointed to by *dirp* . The argument *count* specifies the size of that buffer.

The *linux_dirent* structure is declared as follows:

: 
  ```
  struct linux_dirent {
      unsigned long  d_ino;     /* Inode number */
      unsigned long  d_off;     /* Offset to next  linux_dirent  */
      unsigned short d_reclen;  /* Length of this  linux_dirent  */
      char           d_name[];  /* Filename (null-terminated) */
                          /* length is actually (d_reclen - 2 -
                             offsetof(struct linux_dirent, d_name) */
      /*
      char           pad;       // Zero padding byte
      char           d_type;    // File type (only since Linux 2.6.4;
                                // offset is (d_reclen - 1))
      */
  
  }
  ```

*d_ino* is an inode number. *d_off* is the distance from the start of the directory to the start of the next *linux_dirent* . *d_reclen* is the size of this entire *linux_dirent* . *d_name* is a null-terminated filename.

*d_type* is a byte at the end of the structure that indicates the file type. It contains one of the following values (defined in *<[dirent.h](https://linux.die.net/include/dirent.h)>* ):
**DT_BLK**

This is a block device.

**DT_CHR**

This is a character device.

**DT_DIR**

This is a directory.

**DT_FIFO**

This is a named pipe (FIFO).

**DT_LNK**

This is a symbolic link.

**DT_REG**

This is a regular file.

**DT_SOCK**

This is a UNIX domain socket.

**DT_UNKNOWN**

The file type is unknown.
The *d_type* field is implemented since Linux 2.6.4. It occupies a space that was previously a zero-filled padding byte in the *linux_dirent* structure. Thus, on kernels before 2.6.3, attempting to access this field always provides the value 0 ( **DT_UNKNOWN** ).

Currently, only some file systems (among them: Btrfs, ext2, ext3, and ext4) have full support for returning the file type in *d_type* . All applications must properly handle a return of **DT_UNKNOWN** .

## Return Value

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[](https://googleads.g.doubleclick.net/aclk?sa=l&ai=Cssn27MIBaozkB5iW_tMPiLvp0A-i1oauhgHbquTe_BDAjbcBEAEgh4n1AWCJi8SE9BOgAdHA8rACyAEBqQJPWewD_b-DPqgDAcgDywSqBNMBT9D3ubnq7MCxv_BUTGpe_DbEMRgBkTizNSI5OoUCfEHXXaASJcgXkCI41r66wIeioC9hxrwJ1wlgX4IGgnmfT1rYLshVU55Xcc4BKLLuizf4e_gsEoMjt-HtzVTy86KO_5Hb2ywYdNrlSKRxrizu0yeUD5VSB_TzMsmGIvGCPJCtOb4sOoNQJ1pIMxyC2-IHiSN6hBSKI3ab6bt0SuPg6xn_jFiLEOH-dR77uGyL0A2loiHN_Oa6fpIRUeOoP1W0cLfG_T8uBzz-zQM15EKOYIEmo8AEzviFpfcCiAWP-Z3qJqAGAoAHl7-NzwGoB6fMsQKoB-LYsQKoB6a-G6gHzM6xAqgH89EbqAeW2BuoB6qbsQKoB47OG6gHk9gbqAfw4BuoB-6WsQKoB_6esQKoB6--sQKoB9XJG6gH2baxAqgHmgaoB_-esQKoB9-fsQKoB_jCsQKoB_vCsQKoB8LIsQLYBwHSCDEIgGEQARifAzIIioKAgICAgAg6D4BAgMCAgICAqIACqIOAEEi9_cE6WM-HmoSWsZQDsQmduc4msxixyIAKAYoKWGh0dHBzOi8vd3d3LmFhcGFuZWwuY29tL2luZGV4X3R1aWd1YW5nMnZpZXcuaHRtbD9nYWRfc291cmNlPTUmZ2FkX2NhbXBhaWduaWQ9MTA0MjMzMzYwNzmYCwHICwHgCwGiDAOQAQGqDQJKUMgNAeoNEwjDj56ElrGUAxUYi38EHYhdGvrwDQKIDgnYEwqIFA7QFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAQFP5QBIKMTg2Mjc3OTY0MhgBshgJEgLwWRgCIgEA0BgBwhkCCAE&ae=1&gclid=EAIaIQobChMIjIqehJaxlAMVGIt_BB2IXRr6EAEYASAAEgIsYPD_BwE&num=1&cid=CAQS0QEABaugfd6M6NZazwG8GxeAg-Z7IcgV1JRFY3fYstFgjUIB967HJ9pQKUtNTe6BUGnDwrRJ6yHiJlcj1Fp_2dNej7XpvNAiFGK6mg-c29VHW83sasRgArW_gd-YnqJQrYR8dscSHuJ9mNUBtyPQOJr33oOuFaAhV-l6KMvePMZVU-eeFiD7EpI5Z7Q1SoPfh8ggc3gnFXma0cRDW4o9YaXYkeiNDfB2vXpGs0Pr1PuXTwQNqGabPM8j3em9w_8s9Po4YnCzS_g6zyn2PtzJWk-dHRgB&sig=AOD64_3VtffUstl5EJhr3PAZdtAXoawMGw&client=ca-pub-5823754184406795&rf=1&nb=2&adurl=https://www.aapanel.com/index-sub-view.html%3Fhttps://www.aapanel.com/index_tuiguang2view.html%26gad_source%3D5%26gad_campaignid%3D10423336079%26gclid%3DEAIaIQobChMIjIqehJaxlAMVGIt_BB2IXRr6EAEYASAAEgIsYPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskUPz_l-9z5IlPpZI68a2A_isPKKfBODVmTHsXSQuncthJ6KjssW9CTbnoqGTY2pf-tWSV8T1k-MjAW2BZCZlmeswsHiUr36pKEd0KFQpvSBkAPaEwW_2KjkDlO5e3BICOgclrPe1joUxC6sPgGugKX27fxp29nulIILK8rxW_s2Xi_uhjYF1ZOUetwtBVPQ9IJxlEIuPrVghQ9nqxC84m9gLGjtZEHksLAtc09G4cOuZtdKCl0WacV7EUKKYWYQb9_7hg45ObIhg5NaUICujzbH9BSUKGOSW-fRmReYqXc66FrjjvHIG4Uen9MW_MoJC5YxQEPZZpCS4XHbBD9Yw1saefLcsrUFkfVhX2jsuaUjPxjQ9n8Ux1bwFdZHO25cw2STDzlFh8C21L0_e-8aEqvjUVMN3k5ijMtUUsq8K0HeWFbyurn3mSMpS48hdTMThl7DRBRTZBLYvTL-SVZdhGbQ3jfJmFW8ZiSbLFQJoZHXKS3ljP1X3kSdKLjt0Fu-Zisz0z9UA4dNgZPos6c5gkl1YwW53d0u3vtze4yKTe1OstvW-Bw_MYxIPXYvEKvfpdNnz2MkYfkvQxRXMlbfRYzgJ2FgV-6olYas9vevKZz1v4ARYyQdHaWDbvq4jHFhSzDWC3xEAm0D5YaCOx3aAZflIS7HkA378IKVx9-jsrZJViCeoB-hxwNJtRvCagddJDLAqQbLM4UL8stkkg6ZIQsjMAQioKM4hh-Ofig1RVQCETzTBdv3oXpJZBEakZfpddyrYGhqNzg0SHDN5Y280dgXiYPipHgFiQy4R-URu6yLxsN_tIiMHlAK_nPAVISm8XDbh7IM4hTqmo6Y6bJaPUkn2nce8Gzvb5iL4RBdYz-dAiScuqd9S-VhVhbdO6iRnCU58gARk5eRGSUXjKYogXnYVItnAt0dfJtCk6cJMKA_gi0kniYXpLEUK_SMXDDkALwQA8Z2_I973mJEekluE5hk4RjHoVD1HOZngEKTTWUGpa-JZUyM3vCyHjuCUlow_OL-IVX1P03hml1P5UgFlkYAD1VADhG0FkVvpteh41nwAQcz6S5-hAC0MaSqtJWySXDpo6FdIPo894fnrFez-6dzGF-A8VGQ4wwtycUaNxBUo04dlHWZWeUpkfuZxNmfGk0BMCuR5Q0p6bu1fyEm9sgewsfmEFITDrjA-gV75n3wkTzwJUoVDOiXTCMftFe0rakmh2oRXkhlVuFXUGaSPmM08RGU6TuVv3NE1S1RLY3AoXHQ4s_x3C8o1R6l2TSbgdIcqXqXMDmKG_P45AjOKqa1Hu04iKk2f_E5OJOX_AccjZBRe4qTo4SLF1NwC8OLlDeFD0FYBe6IYy2R0_KBVnMO7aSM34VndV3Vq4_Cl71EQ1KNwXOdwZL6oMTEId_QW4MybYZX5RV9AyVtH7jurutD1wFgYjBlswdIHo8-rtQNtqp2L8i2317wvEJBMJVvv65X6p82d9NCNKwFHZOkQAqfpV9RyFrKYzELu_WwDuaS_cWbCWWm_BqYxHefPWxp0UenKtt8jZ_NHLIAI1eTD64gKMiUwdynlIIJQjfRXf7tjMBL72vc2jJLAFWFcLks2JFSewaJsYhEP8HPNFOhjW_Z3wbLI7U4RVqQa8dfvogQagg1xEBRKPV6BAmjSFSUNq4LAHA61QW8ckiGWe9uFHUMgy7XgCzGyfJAF3DhouBR4M8jjfG6qic3HV5mFrf13BkIYbLQsR-3cP3jql-FDftkj2xzYl3ZE9U8-F57_AnOLMRp4_pawg71f_3_SjLc9jkGXyrk4rhEjXK2KUg3unjmKRsb6MfoaECyJvKMTFJ1DrmFdOfi1BFpIerL-6J4bBnRp393VfjTlRP_VYzk-usHUdMxILPgUz01bD5BcV3cWdyVGo2-p3A5m24kN6VJ2L2UGbUYHhbnfq1qAq41hWvTPaQspQwBppZ9Owx256MmL-PF2cG6t52y9vMnor-OjAd77xO9R4XU34ZiDYOWIdzcWA5_3tO1UeaulJWtgYo5nhIbEUR1Z37b7D6-06q6Yi1HTmDrmfLvaCFMvtHNu8f6nyBXICco8FHeC0fpWEEMnu4LqvaCPXq7kQ1uAOSfolzgcEaRowa0sbCOFxV8WF-rxHWYf5QB-v6OQrsDOH3D5Rracp3YkZ6p_JE7MdR1t2c4QbvkUno22NEmUEPUsvu_oQ1EO6yAfhA8E_TtJv-C37cILZdmWa2XQ_3IMxMoCYz59oJUS21aTaQJddQfOrjC0G8iqz4lbpsNj9xKdNGHQuP9o2FYHFRKimB8QivAZhEl9_p77kxZGxnKtvTQrkg9NnqXUYCcmOMKdjYN5q8MP7C51bF2SDRD94mTjTfzczBJQuSJEyWbXVxVzE8bHJb9nzLg4PW36Ghql0PbBWDtLnTU9L2u65VzP2L5KpFBmS2E27bHs-nlTVff2PvTobaZkEXQAVjJGfcBu__Ra59ZWzbumKEkNG1YoRQU9CZ5rUyarp32hTX1FmmERM52TZrTnBk1Bzj1AGYYKTiPwuLcTvT9oxjHitKmIabhactoxLzZSFBqx_BA9eWhxcAPHxWH4JmMoZorqz3knYaR0gb12Zf7VxMN&opi=122715837)

On success, the number of bytes read is returned. On end of directory, 0 is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EBADF**

Invalid file descriptor *fd* .

**EFAULT**

Argument points outside the calling process's address space.

**EINVAL**

Result buffer is too small.

**ENOENT**

No such directory.
**ENOTDIR**
: File descriptor does not refer to a directory.

## Conforming To

SVr4.

## Notes

Glibc does not provide a wrapper for this system call; call it using **[syscall](https://linux.die.net/man/2/syscall)** (2). You will need to define the *linux_dirent* structure yourself. However, you probably want to use **[readdir](https://linux.die.net/man/3/readdir)** (3) instead.

This call supersedes **[readdir](https://linux.die.net/man/2/readdir)** (2).

The original Linux **getdents** () system call did not handle large file systems and large file offsets. Consequently, Linux 2.4 added **getdents64** (), with wider types for the *d_ino* and *d_off* fields employed in the *linux_dirent* structure.

## Example

The program below demonstrates the use of **getdents** (). The following output shows an example of what we see when running this program on an ext2 directory:

: 
  ```
  $  ./a.out /testfs/
   --------------- nread=120 ---------------
  i-node#  file type  d_reclen  d_off   d_name
         2  directory    16         12  .
         2  directory    16         24  ..
        11  directory    24         44  lost+found
        12  regular      16         56  a
    228929  directory    16         68  sub
     16353  directory    16         80  sub2
    130817  directory    16       4096  sub3
  ```

**Program source**

```
#define _GNU_SOURCE
#include <dirent.h>     /* Defines DT_* constants */
#include <fcntl.h>
#include <stdio.h>
#include <unistd.h>
#include <stdlib.h>
#include <sys/stat.h>
#include <sys/syscall.h>

#define handle_error(msg) \
        do { perror(msg); exit(EXIT_FAILURE); } while (0)

struct linux_dirent {
    long           d_ino;
    off_t          d_off;
    unsigned short d_reclen;
    char           d_name[];
};

#define BUF_SIZE 1024

int
main(int argc, char *argv[])
{
    int fd, nread;
    char buf[BUF_SIZE];
    struct linux_dirent *d;
    int bpos;
    char d_type;

   fd = open(argc > 1 ? argv[1] : ".", O_RDONLY | O_DIRECTORY);
    if (fd == -1)
        handle_error("open");

   for ( ; ; ) {
        nread = syscall(SYS_getdents, fd, buf, BUF_SIZE);
        if (nread == -1)
            handle_error("getdents");

       if (nread == 0)
            break;

       printf("--------------- nread=%d ---------------\n", nread);
        printf("i-node#  file type  d_reclen  d_off   d_name\n");
        for (bpos = 0; bpos < nread;) {
            d = (struct linux_dirent *) (buf + bpos);
            printf("%8ld  ", d->d_ino);
            d_type = *(buf + bpos + d->d_reclen - 1);
            printf("%-10s ", (d_type == DT_REG) ?  "regular" :
                             (d_type == DT_DIR) ?  "directory" :
                             (d_type == DT_FIFO) ? "FIFO" :
                             (d_type == DT_SOCK) ? "socket" :
                             (d_type == DT_LNK) ?  "symlink" :
                             (d_type == DT_BLK) ?  "block dev" :
                             (d_type == DT_CHR) ?  "char dev" : "???");
            printf("%4d %10lld  %s\n", d->d_reclen,
                    (long long) d->d_off, d->d_name);
            bpos += d->d_reclen;
        }
    }

   exit(EXIT_SUCCESS);
}
```

## See Also

**[readdir](https://linux.die.net/man/2/readdir)** (2), **[readdir](https://linux.die.net/man/3/readdir)** (3)

## Referenced By

**[syscalls](https://linux.die.net/man/2/syscalls)** (2)