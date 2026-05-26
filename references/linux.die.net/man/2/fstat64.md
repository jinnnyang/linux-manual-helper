---
title: "fstat64(2): file status - Linux man page"
source: "https://linux.die.net/man/2/fstat64"
---

# fstat64(2) - Linux man page

## Name

stat, fstat, lstat - get file status

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&[![](https://tpc.googlesyndication.com/daca_images/simgad/4719595567788508527)](https://googleads.g.doubleclick.net/aclk?sa=l&ai=C9KH0McIBaqy5C8nF0PEP_teLuQeKlqf2hgGswfOMoxWxjPqg5wgQASCHifUBYImLxIT0E6AB7LPywAHIAQKoAwHIA8kEqgTZAU_QK3CEirFUqykCSL9lvIGAX7HWVfu_zYgNbYiJDCoUnFJDO5VO14irq-pvu63GTX502TycB2bYzpmGAxqEzbDfyk9oxKnHfD-84rMxlJzt_YbA-keuA1l7nRsmf8hf-_blBaODYFk4VJG8Jw66W1ODRV32DBfBoeC7rQGHGTo0CTep8Bc9x4ysU7Pcq59vj27uHJW2_-5xqnaX6TpCQhcqurp8Mt87sFKe2zCCWxsL9VyGYQyVBgmARdR8CMlyQ2DcttosWrpeJI0mtMCps3FYxVxMOEw0dBPABPzz5pbZBYgF9KL90VegBgKAB_zLjb8CqAenzLECqAfi2LECqAemvhuoB8zOsQKoB_PRG6gHltgbqAeqm7ECqAeOzhuoB5PYG6gH8OAbqAfulrECqAf-nrECqAevvrECqAfVyRuoB9m2sQKoB5oGqAf_nrECqAffn7ECqAf4wrECqAf7wrEC2AcB0ggxCIBhEAEYnwMyCIqCgICAgIAIOg-AQIDAgICAgKiAAqiDgBBIvf3BOli6pYirlbGUA7EJVqm4zBkGu5iACgGYCwHICwGiDAOQAQGqDQJKUMgNAeoNEwjonYyrlbGUAxXJIjQIHf7rInfwDQKIDgnYEwvQFQGYFgHKFgIKAPgWAYAXAbIXEBgBKgoxODYyNzc5NjQyUAa6FwI4AaoYFwkAAAAAsNfxQBIKMTg2Mjc3OTY0MhgBshgJEgKqUxgCIgEA0BgB6BgBwhkCCAE&ae=1&gclid=EAIaIQobChMI7JWMq5WxlAMVySI0CB3-6yJ3EAEYASAAEgJHzPD_BwE&num=1&cid=CAQS5AEABaugfawO__3tLNC3f2gTLpDvzrHHkFMeERygUuLmh2MqaO2MqT4Y0K9isnc0tXMhQ4jRsAjH1kQ6DNejOnotvf3uXn1Gyuc5ldNMRGvzWaU9t8-EVWzGOXkX2jsyRK3GLhE2xNhAJr9R-g_uoHSTZFTTMe_YQlNMLHxOgR6tVvoZI5gjc1O3MIYYyG9wl4mwHQSKLR9Q_ppokE38KK3BVec763LfxytJJAFa11VSS7zUpvif65_hhkQHQtVZjdn7VEY5jI5DiHWLoWuveo-tYIJheu6706RxdIoal-PIv64x3kwYAQ&sig=AOD64_0YTa0pOXN5fANPBEZ1t1W4bY0c2Q&client=ca-pub-5823754184406795&rf=2&nb=2&adurl=https://madmuscles.com/funnel/taichi-v163-unsx/step-one%3Futm_source%3Dgoogle_display%26utm_medium%3D195737270780%26utm_campaign%3D23525806452%26utm_content%3D805209125162%26utm_term%3D%26camp_name%3D%26asn%3D%26utm_target%3Dv(martarts)_tm1(martarts)_tm2(taichi)%26utm_adname%3DTaiChiQ5CLV2_v10_cYM_dYM_pic_MM_tm1(martarts)_tm2(taichi)_len_p(google)_aS_gM_300x250_29-12-25%26gad_source%3D5%26gad_campaignid%3D23525806452%26gclid%3DEAIaIQobChMI7JWMq5WxlAMVySI0CB3-6yJ3EAEYASAAEgJHzPD_BwE)[](https://adssettings.google.com/whythisad?source=display&reasons=AZwrskVrGQMJxBxEajhktS4RKMfxbd3YR-5bciQQbRrZyiGhOkflD3G5Mdgcdrotj2MGsG3RYsB5oFPl5c8VAjiufA2bqyPFJoki3N4a2QwfXWcQGxOQMQXb_OMZh253nQj6NGn2jcFMvpfak3v4b7OQ0uIMpZX2GxwIy2wADH35uSHHpz6bp0_bFejtfAfYMsG2RW1mr1ieww0eACm5dC6BOGoHlC69hSyIEtacd9bocJM7_H0JGPInpvT9TBjI7jf1aXQ77HrZ8aoW-UIlUxTuhMh_6XNP-8SNt3gh2kjrLgFLmiyvhxWbUtni1kVLvVM8olR3XdhGCtwsYGqSAIiXCx7uT8td0gz8lVvsdMtGIPmCG4m9citG7fKnAXi8FOtxYyiDqort8ylAuPkcnMj80dE0AJ94M5ZpfISfZiXldtyu1sJvflxBn3O_QGYQZvB3YVcsxlvE-LQizwlJKv8wYcFpZnRteMmc-9RUNw3nd0arADU1SCFaWJJAr4zQSHNgTt17-xNFT77ogT2CtpJs0fZX7BeJKm00tPCNaKPJWfqYTGPlaaJcxgzgfA0FUZ5TVRrSSIEEeujI7vT8VVzVfpTkClCMTfhYesa6hyoXd2q-VR5JIFfMmvbyA5yEFhT6TRwP5tMfi70b13d3KuADMRMEcXRrekUGSfmmK3RfphvgOwrCxke8rqyv1pRYX0Z9nwn3JP4xAbRjOP49DUDgb5BH-McMbOwq0r_k_88cJ076zL5jxIvqqwOY8XIBR0j5gCBA4ytfSTfvjXaf4FNnUNQzTz3TkC9T8Y7TGidbbvllGIRL0XZvJ7_8ylcN1d_kZk6yv-iN_KrnOY7fkFQcvtg5k2SErFmdTuGdb9-UP4rejMYvjPmulDhNyMnNdZ2p7fiqKXfKg7bNSvR4ucP2Mmzi9nSAvVw_FBd14sUNDyCPjKUJkGsNPEJvIN1GsEBUtPo5V1jLKz7BhazAy0SFMgC97yaT0OM2w4b5HbePKDZR2hA-VQQpM6ZWcZj5-P2oXtn6lvJHK4GcctjrHH1OieRlh8KI6w2lnxcdqRVKNcMUAocg3mSClNj5GCVaTO8WWVcfXf29ifdhiXOkzVBNgby1zZLSxyv7EKE14BckwouSlIcgmXJOfZwjwvc1tdFhx9u9dzlASXIBpymnnS8loIYSe9XZJ1aSke1QVzyjyfLlESY7T6H7mCrTKoQTEXArk--YFoKNpAkUav85GdADv7i3xSYs_WuZvia5ljka5u5nyNdfNEG5bOk01gJ5mQNO_dmQNmxK33bR-7uSqvoHSPdvJ1cN1ApFJuIt8sjsUaOZftiI5gTB1UDU2CCBuVTZccRjOv91ClKxXmOgvLy07r1noRuZQQbz_4Lg3FKIxRS2F-wDfhwCTwuoofJYa5zUQd6d8eW1mhXIK4JiZB8YxTvajUd-6nwq-u-xlWX8EOA8QMIm_sswXAjQTvLDS9QiOUyotjQLbrJmyxfLNVOV4TIuw6HvdWfoQ5cv58D-lzQFY32-gL00O7JpDYbaP3HGvizmFq_-vD89xwqPOHhUe4RPONHZTIzQkucuGq_i_X_z8jbGMymHkxu03czPUy4W3wLHY57Qc26XuC_zFUwvM46MqtvXovhG65APqgP_tM1jLNnTpNDTxhTWRjqGjlY4ldRQiT1h8BsQvYS8saUUHlrHQqyjXk4WzEgBzJkj3rqJ9ik0RndveGeaFP70Dmmd9SQhhQbRqM4agILoP1mounENSUmrSZW9AbnHXMphW3HpY3km-phQyeNA3nrpusKEr1-3mtkGEQLir2MLtWCBHEqidlqZeqHszxE-XO3IS8GBusqC450q5yaaSZqXXqZw_uPSBZqvoQGXWpzCjGeXw7fXEwDhpDB6gMdCHCRS_gfHQ6bWeEXvbyYJGvOqgHfcml3vZqSU5jrIsHBCx5SUqE5h0rfIcYRWhfAKJSt6bzYPTWPrnAkLH57XF_v1G9bix4VHjMalH70UkgplziJQd2yW9sKourzDVmaw3SzcUBvu7047Ltel3hjBRmnSf0JjgGR8PRzVE558ZXPn0bE1q8Nwa3VFokohMMNFfJcsy5o52mYYu1z1zZA0KxUxR0jdRT9pvJTJbxpYsWaMr9nSDYBVOSDZfhDMRJ3QH5fhFNXrdK8SMsk0gkOYBdhnviXhW7EiwsyHomLTV2_UXwtw93JBQPqKSxOJgwx_15GupfoKLNyb8RnkUesFtIIdKTNjq4KPgq_QWm89lb81o0PqzQT_fufcqisUV15Oa5kqFY7JRxwl6Jb2WA5MjdDaoFi2RVsSrO-ccpznK9e0EGjqycXI6w42zO6UGWlT8qLYCGZhaI0Pgb5dUyvRNe7PXlkCM8PYMx51SNgkvC8zWEUslZBRNfRy2XFZCSb4B4R5BRUZ7I4gOdQlNYsOGPn0Smbn6kAL3YBGoBhSLUCBDm2TdQS-08k9s2LerIMkXMedaL8rxab30_AU1kPGcgg9lN0ojuiDTgugOkmGHmXZsuXNTfJJb9v3j2mBBD0HWsqgG8tCJ18odgZhRSm7g7rW1bx1WPz2oH5GKm9igUhwp9NTsMp9Bwf87NfWr_DB5cNMalqVObIuDk9NmMz2i7Kja-k1L2KNKiqeTrllITdniidxUB9fTAmf7zdLwODIEXUQHTmozcGnINrxcrgRI8VH9b5jQHq6gydoum6PV8xN_d3omJd-5OarKEPyrTibzmVpZWqoypWp43Eu50W2&opi=122715837)

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>  
#include <[sys/stat.h](https://linux.die.net/include/sys/stat.h)>  
#include <[unistd.h](https://linux.die.net/include/unistd.h)>**

**int stat(const char *** *path* **, struct stat *** *buf* **);  
int fstat(int** *fd* **, struct stat *** *buf* **);  
int lstat(const char *** *path* **, struct stat *** *buf* **);**

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**lstat** ():
: _BSD_SOURCE || _XOPEN_SOURCE >= 500 || _XOPEN_SOURCE && _XOPEN_SOURCE_EXTENDED  
  || /* Since glibc 2.10: */ _POSIX_C_SOURCE >= 200112L

## Description

These functions return information about a file. No permissions are required on the file itself, but-in the case of **stat** () and **lstat** () - execute (search) permission is required on all of the directories in *path* that lead to the file.

**stat** () stats the file pointed to by *path* and fills in *buf* .

**lstat** () is identical to **stat** (), except that if *path* is a symbolic link, then the link itself is stat-ed, not the file that it refers to.

**fstat** () is identical to **stat** (), except that the file to be stat-ed is specified by the file descriptor *fd* .

All of these system calls return a *stat* structure, which contains the following fields:

: 
  ```
  struct stat {
      dev_t     st_dev;     /* ID of device containing file */
      ino_t     st_ino;     /* inode number */
      mode_t    st_mode;    /* protection */
      nlink_t   st_nlink;   /* number of hard links */
      uid_t     st_uid;     /* user ID of owner */
      gid_t     st_gid;     /* group ID of owner */
      dev_t     st_rdev;    /* device ID (if special file) */
      off_t     st_size;    /* total size, in bytes */
      blksize_t st_blksize; /* blocksize for file system I/O */
      blkcnt_t  st_blocks;  /* number of 512B blocks allocated */
      time_t    st_atime;   /* time of last access */
      time_t    st_mtime;   /* time of last modification */
      time_t    st_ctime;   /* time of last status change */
  };
  ```

The *st_dev* field describes the device on which this file resides. (The **[major](https://linux.die.net/man/3/major)** (3) and **[minor](https://linux.die.net/man/3/minor)** (3) macros may be useful to decompose the device ID in this field.)

The *st_rdev* field describes the device that this file (inode) represents.

The *st_size* field gives the size of the file (if it is a regular file or a symbolic link) in bytes. The size of a symbolic link is the length of the pathname it contains, without a terminating null byte.

The *st_blocks* field indicates the number of blocks allocated to the file, 512-byte units. (This may be smaller than *st_size* /512 when the file has holes.)

The *st_blksize* field gives the "preferred" blocksize for efficient file system I/O. (Writing to a file in smaller chunks may cause an inefficient read-modify-rewrite.)

Not all of the Linux file systems implement all of the time fields. Some file system types allow mounting in such a way that file and/or directory accesses do not cause an update of the *st_atime* field. (See *noatime* , *nodiratime* , and *relatime* in **[mount](https://linux.die.net/man/8/mount)** (8), and related information in **[mount](https://linux.die.net/man/2/mount)** (2).) In addition, *st_atime* is not updated if a file is opened with the **O_NOATIME** ; see **[open](https://linux.die.net/man/2/open)** (2).

The field *st_atime* is changed by file accesses, for example, by **[execve](https://linux.die.net/man/2/execve)** (2), **[mknod](https://linux.die.net/man/2/mknod)** (2), **[pipe](https://linux.die.net/man/2/pipe)** (2), **[utime](https://linux.die.net/man/2/utime)** (2) and **[read](https://linux.die.net/man/2/read)** (2) (of more than zero bytes). Other routines, like **[mmap](https://linux.die.net/man/2/mmap)** (2), may or may not update *st_atime* .

The field *st_mtime* is changed by file modifications, for example, by **[mknod](https://linux.die.net/man/2/mknod)** (2), **[truncate](https://linux.die.net/man/2/truncate)** (2), **[utime](https://linux.die.net/man/2/utime)** (2) and **[write](https://linux.die.net/man/2/write)** (2) (of more than zero bytes). Moreover, *st_mtime* of a directory is changed by the creation or deletion of files in that directory. The *st_mtime* field is *not* changed for changes in owner, group, hard link count, or mode.

The field *st_ctime* is changed by writing or by setting inode information (i.e., owner, group, link count, mode, etc.).

The following POSIX macros are defined to check the file type using the *st_mode* field:
: 
  **S_ISREG** (m)
  
  is it a regular file?
  
  **S_ISDIR** (m)
  
  directory?
  
  **S_ISCHR** (m)
  
  character device?
  
  **S_ISBLK** (m)
  
  block device?
  
  **S_ISFIFO** (m)
  
  FIFO (named pipe)?
  
  **S_ISLNK** (m)
  
  symbolic link? (Not in POSIX.1-1996.)
  
  **S_ISSOCK** (m)
  
  socket? (Not in POSIX.1-1996.)

The following flags are defined for the *st_mode* field:
The set-group-ID bit ( **S_ISGID** ) has several special uses. For a directory it indicates that BSD semantics is to be used for that directory: files created there inherit their group ID from the directory, not from the effective group ID of the creating process, and directories created there will also get the **S_ISGID** bit set. For a file that does not have the group execution bit ( **S_IXGRP** ) set, the set-group-ID bit indicates mandatory file/record locking.

The sticky bit ( **S_ISVTX** ) on a directory means that a file in that directory can be renamed or deleted only by the owner of the file, by the owner of the directory, and by a privileged process.

## Return Value

On success, zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EACCES**

Search permission is denied for one of the directories in the path prefix of *path* . (See also **[path_resolution](https://linux.die.net/man/7/path_resolution)** (7).)

**EBADF**

*fd* is bad.

**EFAULT**

Bad address.

**ELOOP**

Too many symbolic links encountered while traversing the path.
**ENAMETOOLONG**
: *path* is too long.

**ENOENT**

A component of *path* does not exist, or *path* is an empty string.

**ENOMEM**

Out of memory (i.e., kernel memory).
**ENOTDIR**
: A component of the path prefix of *path* is not a directory.

**EOVERFLOW**
: *path* or *fd* refers to a file whose size, inode number, or number of blocks cannot be represented in, respectively, the types *off_t* , *ino_t* , or *blkcnt_t* . This error can occur when, for example, an application compiled on a 32-bit platform without *-D_FILE_OFFSET_BITS=64* calls **stat** () on a file whose size exceeds *(1<<31)-1* bytes.

## Conforming To

These system calls conform to SVr4, 4.3BSD, POSIX.1-2001.

According to POSIX.1-2001, **lstat** () on a symbolic link need return valid information only in the *st_size* field and the file-type component of the *st_mode* field of the *stat* structure. POSIX.-2008 tightens the specification, requiring **lstat** () to return valid information in all fields except the permission bits in *st_mode* .

Use of the *st_blocks* and *st_blksize* fields may be less portable. (They were introduced in BSD. The interpretation differs between systems, and possibly on a single system when NFS mounts are involved.) If you need to obtain the definition of the *blkcnt_t* or *blksize_t* types from *<[sys/stat.h](https://linux.die.net/include/sys/stat.h)>* , then define **_XOPEN_SOURCE** with the value 500 or greater (before including *any* header files).

POSIX.1-1990 did not describe the **S_IFMT** , **S_IFSOCK** , **S_IFLNK** , **S_IFREG** , **S_IFBLK** , **S_IFDIR** , **S_IFCHR** , **S_IFIFO** , **S_ISVTX** constants, but instead demanded the use of the macros **S_ISDIR** (), etc. The **S_IF*** constants are present in POSIX.1-2001 and later.

The **S_ISLNK** () and **S_ISSOCK** () macros are not in POSIX.1-1996, but both are present in POSIX.1-2001; the former is from SVID 4, the latter from SUSv2.

UNIX V7 (and later systems) had **S_IREAD** , **S_IWRITE** , **S_IEXEC** , where POSIX prescribes the synonyms **S_IRUSR** , **S_IWUSR** , **S_IXUSR** .

**Other systems**

Values that have been (or are) in use on various systems:
A sticky command appeared in Version 32V AT&T UNIX.

## Notes

Since kernel 2.5.48, the *stat* structure supports nanosecond resolution for the three file timestamp fields. Glibc exposes the nanosecond component of each field using names of the form *st_atim.tv_nsec* if the **_BSD_SOURCE** or **_SVID_SOURCE** feature test macro is defined. These fields are specified in POSIX.1-2008, and, starting with version 2.12, glibc also exposes these field names if **_POSIX_C_SOURCE** is defined with the value 200809L or greater, or **_XOPEN_SOURCE** is defined with the value 700 or greater. If none of the aforementioned macros are defined, then the nanosecond values are exposed with names of the form *st_atimensec* . On file systems that do not support subsecond timestamps, the nanosecond fields are returned with the value 0.

On Linux, **lstat** () will generally not trigger automounter action, whereas **stat** () will (but see **[fstatat](https://linux.die.net/man/2/fstatat)** (2)).

For most files under the */proc* directory, **stat** () does not return the file size in the *st_size* field; instead the field is returned with the value 0.

**Underlying kernel interface**

Over time, increases in the size of the *stat* structure have led to three successive versions of **stat** (): *sys_stat* () (slot *__NR_oldstat* ), *sys_newstat* () (slot *__NR_stat* ), and *sys_stat64()* (new in kernel 2.4; slot *__NR_stat64* ). The glibc **stat** () wrapper function hides these details from applications, invoking the most recent version of the system call provided by the kernel, and repacking the returned information if required for old binaries. Similar remarks apply for **fstat** () and **lstat** ().

## Example

The following program calls **stat** () and displays selected fields in the returned *stat* structure.

```
#include <sys/types.h>
#include <sys/stat.h>
#include <time.h>
#include <stdio.h>
#include <stdlib.h>

int
main(int argc, char *argv[])
{
    struct stat sb;

   if (argc != 2) {
        fprintf(stderr, "Usage: %s <pathname>\n", argv[0]);
        exit(EXIT_FAILURE);
    }

   if (stat(argv[1], &sb) == -1) {
        perror("stat");
        exit(EXIT_FAILURE);
    }

   printf("File type:                ");

   switch (sb.st_mode & S_IFMT) {
    case S_IFBLK:  printf("block device\n");            break;
    case S_IFCHR:  printf("character device\n");        break;
    case S_IFDIR:  printf("directory\n");               break;
    case S_IFIFO:  printf("FIFO/pipe\n");               break;
    case S_IFLNK:  printf("symlink\n");                 break;
    case S_IFREG:  printf("regular file\n");            break;
    case S_IFSOCK: printf("socket\n");                  break;
    default:       printf("unknown?\n");                break;
    }

   printf("I-node number:            %ld\n", (long) sb.st_ino);

   printf("Mode:                     %lo (octal)\n",
            (unsigned long) sb.st_mode);

   printf("Link count:               %ld\n", (long) sb.st_nlink);
    printf("Ownership:                UID=%ld   GID=%ld\n",
            (long) sb.st_uid, (long) sb.st_gid);

   printf("Preferred I/O block size: %ld bytes\n",
            (long) sb.st_blksize);
    printf("File size:                %lld bytes\n",
            (long long) sb.st_size);
    printf("Blocks allocated:         %lld\n",
            (long long) sb.st_blocks);

   printf("Last status change:       %s", ctime(&sb.st_ctime));
    printf("Last file access:         %s", ctime(&sb.st_atime));
    printf("Last file modification:   %s", ctime(&sb.st_mtime));

   exit(EXIT_SUCCESS);
}
```

## See Also

**[access](https://linux.die.net/man/2/access)** (2), **[chmod](https://linux.die.net/man/2/chmod)** (2), **[chown](https://linux.die.net/man/2/chown)** (2), **[fstatat](https://linux.die.net/man/2/fstatat)** (2), **[readlink](https://linux.die.net/man/2/readlink)** (2), **[utime](https://linux.die.net/man/2/utime)** (2), **[capabilities](https://linux.die.net/man/7/capabilities)** (7), **[symlink](https://linux.die.net/man/7/symlink)** (7)