# Case 3

A friend copied an address from a video. Their own `ipconfig` says the default gateway is 192.168.1.1.

```
C:\> ping 192.168.0.1
Request timed out.
C:\> ping 192.168.1.1
Reply from 192.168.1.1: bytes=32 time=3ms TTL=64
C:\> ping 8.8.8.8
Reply from 8.8.8.8: bytes=32 time=21ms TTL=117
```

Is anything broken at all? If nothing is, write `none`.
