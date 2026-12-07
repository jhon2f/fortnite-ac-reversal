# corpus/tools_binary_split

Raw binary artifacts from `eac/tools/` (vendor `.zip` + `.exe` from
WinDbg, Process Hacker, Sysinternals, HxD, IDA Freeware, PE-bear,
RWeverything, Process Monitor, HyperDbg, pe-sieve, NoVmp, MemProcFS,
LiveKd, mal_unpack, notmyfault, minhook, ioctl_logger — the full
BYOVD + RE tooling kit).

Every file fits under GitHub's 100 MB per-file ceiling as-is, so
each blob ships as a single `.part001.bin` chunk — the format
matches `corpus/traces_binary_split/` for uniformity.

Byte-verified SHA256 of each chunk + each original is in
[`_CHUNK_MANIFEST.md`](_CHUNK_MANIFEST.md).

## Rebuild each original blob

### POSIX

```
cd corpus/tools_binary_split
for prefix in $(ls *.part*.bin | sed 's/\.part.*//' | sort -u); do
    cat "${prefix}".part*.bin > "../tools_rebuilt/${prefix}"
done
```

### PowerShell

```
Set-Location corpus/tools_binary_split
$prefixes = (Get-ChildItem *.part*.bin).Name |
            ForEach-Object { $_ -replace '\.part\d+\.bin$','' } |
            Select-Object -Unique
foreach ($prefix in $prefixes) {
    $parts = Get-ChildItem "$prefix.part*.bin" | Sort-Object Name
    $out = "..\tools_rebuilt\$prefix"
    [IO.File]::Delete($out) 2>$null
    foreach ($part in $parts) {
        [IO.File]::WriteAllBytes($out, [IO.File]::ReadAllBytes($part))
    }
}
```

## Licensing

These are upstream-licensed vendor tools. Shipped here chunked +
raw for reproducibility of the research environment. For license
text consult each upstream project. The chunk form is a byte-exact
copy of what the research machine downloaded; preserving it means
any reader can verify they're running the identical build we
analyzed against.
