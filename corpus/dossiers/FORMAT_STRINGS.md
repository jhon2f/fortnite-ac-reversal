# EAC Every Format-String Template

Generated: 2026-11-23 14:29:34

Byte-grep every PE for printf-style strings with ≥2 format specifiers.  Each reveals a log/error/template line.

| binary | unique fmt strings |
|---|---:|
| driver | 11 |
| bdll | 5 |
| adll | 14 |
| eossdk | 1723 |
| launcher | 213 |
| svc | 114 |

## driver — 11 format strings

- `[UTF-16] %016llx-%016llx`
- `[UTF-16] %02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x`
- `[UTF-16] %02x:%02x:%02x:%02x:%02x:%02x`
- `[UTF-16] %s\SOFTWARE\Microsoft\SystemCertificates\%s\Certificates\`
- `[UTF-16] %u.%u.%u.%u`
- `chttp://www.microsoft.com/pkiops/crl/Microsoft%20Windows%20Third%20Party%20Component%20CA%202014.crl0`
- `ehttp://www.microsoft.com/pkiops/certs/Microsoft%20Windows%20Third%20Party%20Component%20CA%202014.crt0`
- `multiarray%s %d->%d : {`
- `newlz chunk type %d = %s [%d->%d]`
- `newlzf chunk type %d = %s [%d->%d]`
- `newlzhc chunk type %d = %s [%d->%d]`

## bdll — 5 format strings

- `%d.%d.%d.%d`
- `%u.%u %s (Build %u.%u)`
- `CONNECT %s:%d HTTP/1.1`
- `[UTF-16] %04d-%02d-%02d`
- `[UTF-16] %04u-%02u-%02u %02u:%02u:%02u`

## adll — 14 format strings

- `%04d-%02d-%02dT%02d:%02d:%02d.%03dZ`
- `%s (%d) : %s`
- `%u.%u %s (Build %u.%u)`
- `%u.%u %s (Build )`
- `CONNECT %s:%d HTTP/1.1`
- `ProductId: %i (%s)`
- `Windows Version: %i.%i (Build %i)`
- `[UTF-16] %s %i (%s)`
- `[UTF-16] %s/?error_id=%i&source=client`
- `erha%d.%d.%d.%d`
- `multiarray%s %d->%d : {`
- `newlz chunk type %d = %s [%d->%d]`
- `newlzf chunk type %d = %s [%d->%d]`
- `newlzhc chunk type %d = %s [%d->%d]`

## eossdk — 1723 format strings (large; see raw PE)

## launcher — 213 format strings (large; see raw PE)

## svc — 114 format strings (large; see raw PE)

