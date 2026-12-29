day 1 ouput

naveenkalaiselvam@macbookair devops-capstone % grep "ERROR" day01-linux-triage/app.log | awk '{print $4, $5}' | sort | uniq -c

   1 path=/api/v1/auth status=500
   2 path=/api/v1/checkout status=503
naveenkalaiselvam@macbookair devops-capstone % sed -n 's/.*latency_ms=\([0-9]*\).*/\1/p' day01-linux-triage/app.log | sort -nr | head -n 1

3012

naveenkalaiselvam@macbookair devops-capstone % uptime && free -h && df -h /

 1:36  up 4 days, 14:24, 2 users, load averages: 1.55 1.84 2.02
zsh: command not found: free
naveenkalaiselvam@macbookair devops-capstone % df -h
Filesystem                                                   Size    Used   Avail Capacity iused ifree %iused  Mounted on
/dev/disk3s1s1                                              460Gi    12Gi   247Gi     5%    458k  2.6G    0%   /
devfs                                                       201Ki   201Ki     0Bi   100%     696     0  100%   /dev
/dev/disk3s6                                                460Gi   3.0Gi   247Gi     2%       3  2.6G    0%   /System/Volumes/VM
/dev/disk3s2                                                460Gi   8.6Gi   247Gi     4%    1.6k  2.6G    0%   /System/Volumes/Preboot
/dev/disk3s4                                                460Gi    13Mi   247Gi     1%     115  2.6G    0%   /System/Volumes/Update
/dev/disk1s2                                                500Mi   6.0Mi   483Mi     2%       3  4.9M    0%   /System/Volumes/xarts
/dev/disk1s1                                                500Mi   5.7Mi   483Mi     2%      35  4.9M    0%   /System/Volumes/iSCPreboot
/dev/disk1s3                                                500Mi   472Ki   483Mi     1%      40  4.9M    0%   /System/Volumes/Hardware
/dev/disk3s5                                                460Gi   188Gi   247Gi    44%    1.3M  2.6G    0%   /System/Volumes/Data
map auto_home                                                 0Bi     0Bi     0Bi   100%       0     0     -   /System/Volumes/Data/home
/Users/naveenkalaiselvam/Downloads/Visual Studio Code.app   460Gi   188Gi   249Gi    43%    1.3M  2.6G    0%   /private/var/folders/_x/yzj2ymc14lq05qg9n3xrp35h0000gn/T/AppTranslocation/F2DBE14C-EC8B-41FA-AC5C-0987505ACF28
naveenkalaiselvam@macbookair devops-capstone % top -l 1 -s 0 | grep PhysMem

PhysMem: 7518M used (1205M wired, 3108M compressor), 115M unused.
