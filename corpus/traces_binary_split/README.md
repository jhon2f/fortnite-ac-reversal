# corpus/traces_binary_split

Raw binary trace blobs from `eac/traces/` (ETW `.etl`, Process
Monitor `.pml`, kernel `.dmp`, packet-capture `.pcapng`/`.cab`),
split into ≤95 MB chunks because GitHub's per-file hard limit is
100 MB.

Byte-verified SHA256 of each chunk + each original is in
[`_CHUNK_MANIFEST.md`](_CHUNK_MANIFEST.md).

## Rebuild each original blob

### POSIX (bash/git-bash)

```
cd corpus/traces_binary_split
for prefix in $(ls *.part*.bin | sed 's/\.part.*//' | sort -u); do
    cat "${prefix}".part*.bin > "../traces_rebuilt/${prefix}"
done
```

### PowerShell

```
Set-Location corpus/traces_binary_split
$prefixes = (Get-ChildItem *.part*.bin).Name |
            ForEach-Object { $_ -replace '\.part\d+\.bin$','' } |
            Select-Object -Unique
foreach ($prefix in $prefixes) {
    $parts = Get-ChildItem "$prefix.part*.bin" | Sort-Object Name
    $out = "..\traces_rebuilt\$prefix"
    [IO.File]::Delete($out) 2>$null
    foreach ($part in $parts) {
        [IO.File]::WriteAllBytes($out, [IO.File]::ReadAllBytes($part))
    }
}
```

## Verify

```
sha256sum -c <(awk -F'`' '/^\| `.*` \| `[0-9a-f]{64}` \|/{print $4,"",$2}' _CHUNK_MANIFEST.md)
```

Or compare the rebuilt-file SHA256 to the "Original SHA256" column
in `_CHUNK_MANIFEST.md`.

## PII warning

These are raw forensic captures. Even though they are shipped
chunked, the content inside each chunk still carries:

- COMPUTERNAME, environment blocks, loaded-module paths
- Network addresses, TLS session metadata, SNI hostnames
- Per-process command lines, SIDs, token privileges

`corpus/traces/` holds text extracts that were OPSEC-scrubbed in
place. These raw binary chunks are **not** scrubbed — there is no
safe byte-level scrub of ETL/PML/DMP without destroying the trace's
analytic value. Treat the reassembled blobs as sensitive.
