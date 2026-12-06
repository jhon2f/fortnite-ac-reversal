# svc.exe - CryptAPI hash call clusters

Total CryptAPI direct call sites: 18

## Cluster 1 (4 calls)

- `0x461dea`: CryptAcquireContextW
- `0x461dfd`: CryptGenRandom
- `0x461e0c`: CryptReleaseContext
- `0x461e1b`: CryptReleaseContext

## Cluster 2 (7 calls)

- `0x465267`: CryptAcquireContextW
- `0x46527f`: CryptCreateHash
- `0x465294`: CryptHashData
- `0x4652ad`: CryptGetHashParam
- `0x4652ca`: CryptGetHashParam
- `0x4652d8`: CryptDestroyHash
- `0x4652e8`: CryptReleaseContext

## Cluster 3 (7 calls)

- `0x465573`: CryptAcquireContextW
- `0x46558c`: CryptCreateHash
- `0x4655b1`: CryptHashData
- `0x4655dc`: CryptGetHashParam
- `0x4655f6`: CryptGetHashParam
- `0x465604`: CryptDestroyHash
- `0x465614`: CryptReleaseContext

