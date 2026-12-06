# EAC_MASTER_DOSSIER_FINAL_SUPPLEMENT.md

Raw per-agent findings from the 15-topic gap-closing workflow (wgpv2gebn).

`EAC_MASTER_DOSSIER_FINAL.md` only promoted findings whose adversarial-verdict
claim strings matched the original finding claim strings byte-for-byte (a bug
in the synthesizer's set-matching). This supplement preserves EVERY raw finding
from the 15 deep agents (120 total), tagged with the original agent's self-
reported confidence. Treat `[high]` as "agent asserts byte-level evidence",
`[medium]` as "agent asserts structural inference", `[low]` as "agent speculates".

Findings here have NOT been adversarially re-verified byte-for-byte. Read each
`Evidence:` block as the agent's best proof and `Failure scenario:` as the 
reviewer's refutation path.

---

## §24S 11 CmRegisterCallbackEx Helpers — Raw Findings

**7 raw findings from the deep-dive agent.**

### §24S 1.1 [high] The 11 subkey UNICODE_STRING constants (AppCompatFlags, Safer\CodeIdentifiers, Session Manager\AppCo

**Claim:** The 11 subkey UNICODE_STRING constants (AppCompatFlags, Safer\CodeIdentifiers, Session Manager\AppCompatibility, AppCompat, AeDebug, Image File Execution Options, SafeDllSearchMode, RequireSignedAppInit_DLLs, AppInit_DLLs, AutodialDLL, WinSock2\Parameters) DO NOT exist as literal strings anywhere in EasyAntiCheat_EOS.sys (46,171,808 bytes, SHA256 3eabcfe97e8a2bde0b3db1ab1645c66c8183f053588699d3409d93d2235c5d2b).

**Evidence:** Byte scan of the full 46 MB file for each of the 11 target strings in both ASCII and UTF-16LE (uppercase, lowercase, and partial substrings like 'AppInit', 'AeDebug', 'Safer', 'WinSock', 'CmReg'): 0 hits for every variant. Hash-based lookup equally produced 0 hits: FNV1a-64, MurmurHash3 fmix64, and CRC-32C of each candidate (over 48 encoded-form permutations) do not appear as little-endian QWORDs or DWORDs anywhere in the raw file bytes. strings.txt (22,583 extracted strings) contains no match for any of the 11 subkey names via Grep on 'AppCompat|AeDebug|AppInit|SafeDll|AutodialDLL|CodeIdentifiers|WinSock2|IFEO|Safer'.

**Failure scenario (refute path):** A reviewer who runs `strings -a -el EasyAntiCheat_EOS.sys | grep -iE 'appinit|aedebug|appcompat|safedll|autodial|winsock2|safer|codeident'` and finds any hit, or who finds any of the FNV1a-64/CRC-32C hashes of these subkey names at a file offset, refutes this finding and establishes at least some strings live in plaintext.

### §24S 1.2 [high] The prior dossier claim that '11 helper RVAs each guard a specific subkey' with 'byte-scan matched e

**Claim:** The prior dossier claim that '11 helper RVAs each guard a specific subkey' with 'byte-scan matched each helper to its literal subkey UTF-16 string' (12_EAC_Driver_Kernel_Callback_Inventory_...json line 34) is NOT reproducible on this build and is unsubstantiated. The attribution appears to derive entirely from external BishopTopG writeups referenced in the same dossier, not from byte-level analysis of EasyAntiCheat_EOS.sys.

**Evidence:** The dossier's evidence field explicitly credits 'BishopTopG RVA list for the 11 helper routines'. No list of 11 RVAs is present in any of the per-slice JSONs in C:\Users\user\Downloads\eac\workflow_dossier\. Grep across workflow_dossier/ for 'CmRegister|AppInit|AeDebug|AppCompat|SafeDll|AutoDial|WinSock|CodeIdent|IFEO' returns only the prose paragraphs in file 12 and the summary mentions in __final_doc.md lines 507, 631 - no VA tables. Strings.txt is empty of these tokens. Neither 11 concrete VAs nor any 11-slot callback table was ever surfaced in the extraction pipeline outputs.

**Failure scenario (refute path):** A reviewer who locates a stage-output JSON or Ghidra listing from this extraction run that enumerates the 11 VAs with their matched subkey strings refutes this finding; absence-of-evidence is not proof-of-absence but the extraction corpus appears to contain no such enumeration.

### §24S 1.3 [high] CmRegisterCallbackEx is NOT in the EAC driver's static import table; the only kernel import is FLTMG

**Claim:** CmRegisterCallbackEx is NOT in the EAC driver's static import table; the only kernel import is FLTMGR.SYS!FltRegisterFilter. All other kernel APIs (including the CmRegisterCallbackEx used to install the registry callback) are resolved dynamically via hash dispatch, meaning the registration call-site and dispatch table are reachable only through control-flow analysis of VMP-protected code.

**Evidence:** pefile parse of DIRECTORY_ENTRY_IMPORT yields exactly one DLL (FLTMGR.SYS) with one function (FltRegisterFilter at IAT slot 0x14031de78). hash_dispatch.txt documents the hash algorithms the driver uses (MurmurHash3 fmix64 with 1176 callsites in .text, FNV1a-64 with 5 callsites, CRC-32C with 1 callsite). The .pdata table has 5602 function entries, but the driver's code sections include a ~42 MB unnamed section at RVA 0x38d000 (size 0x28b9000) which is the bulk VMP VM region, consistent with CmRegisterCallbackEx registration being inside VMP-lifted code.

**Failure scenario (refute path):** A reviewer who finds CmRegisterCallbackEx in pefile's DIRECTORY_ENTRY_IMPORT or in the first bytes of each pdata function prolog (as a direct `call qword ptr [IAT]`) refutes this.

### §24S 1.4 [high] Without plaintext subkey strings, without a static import for CmRegisterCallbackEx, and without devi

**Claim:** Without plaintext subkey strings, without a static import for CmRegisterCallbackEx, and without devirtualized VMP output, extracting the 11 per-helper VAs, their first-50-insn prologs, the specific registry notification class filtered (RegNtPreSetValueKey vs RegNtPreQueryValueKey vs RegNtPreOpenKeyEx), per-helper response action (STATUS_ACCESS_DENIED / log+allow / modify / report-only), and UNICODE_STRING constants is not achievable from the artifacts in C:\Users\user\Downloads\eac\extract\ as they currently exist. The task requires either successful VMP devirtualization (task #33 pending), a runtime trace with a kernel debugger, or BishopTopG's annotated listing as a reference.

**Evidence:** Driver VMP section is 42 MB (RVA 0x38d000 size 0x28b9000). Driver contains 6909 inline-obfuscation sites (obf_catalog/driver_obf_sites.json) complicating static CFG recovery. Dual-VM dispatchers at 0x14038d576 and 0x14038f00f (prior high-conf finding) are inside that section. TaskList shows task #33 'Run Dna lifter against all 11 driver VM entries' is pending. The strings file has zero matches for any of the 11 subkey tokens.

**Failure scenario (refute path):** A reviewer who extracts even one helper's VA and matched subkey from this exact binary (SHA256 3eabcfe97e8a2bde0b3db1ab1645c66c8183f053588699d3409d93d2235c5d2b) using only the artifacts in C:\Users\user\Downloads\eac\extract\ refutes this claim.

### §24S 1.5 [medium] The semantic grouping of the 11 target subkeys is self-consistent as a plausible EAC registry-defens

**Claim:** The semantic grouping of the 11 target subkeys is self-consistent as a plausible EAC registry-defense surface, but IFEO vs 'Image File Execution Options' is one subkey not two. The prior dossier's enumeration listed 'AppCompatFlags, SRP, AppCompat, AeDebug, IFEO, SafeDllSearchMode, RequireSignedAppInit_DLLs, AppInit_DLLs, AutodialDLL, WinSock2\Parameters, Session Manager\AppCompatibility' which is 11 items, but the task statement lists only 10 (merging IFEO into 'Image File Execution Options' and omitting one). This indicates possible mis-enumeration upstream.

**Evidence:** Task prompt lists: AppCompatFlags, SRP (Safer\CodeIdentifiers), Session Manager\AppCompatibility, AppCompat, AeDebug, IFEO, SafeDllSearchMode, RequireSignedAppInit_DLLs, AppInit_DLLs, AutodialDLL, WinSock2\Parameters -> 11 items. IFEO *is* Image File Execution Options at HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Image File Execution Options, so the subkey is one surface. AeDebug is at HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\AeDebug - a sibling of IFEO. AppInit_DLLs and RequireSignedAppInit_DLLs and LoadAppInit_DLLs are value names under HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Windows, not subkey names. That the dossier conflates subkey-level and value-level filters strongly implies the '11 helpers' is really a mixture of subkey-match helpers and value-name-match helpers, which is standard for registry-callback filters.

**Failure scenario (refute path):** A reviewer who finds in a devirted listing that each helper is in fact a distinct subkey-filter (not a mix of subkey and value filters) and all 11 are named by subkey only refutes this nuance.

### §24S 1.6 [low] The altitude '327530' repeated across the ObRegisterCallbacks and CmRegisterCallbackEx entries (from

**Claim:** The altitude '327530' repeated across the ObRegisterCallbacks and CmRegisterCallbackEx entries (from prior dossier) is inconsistent with the published EAC altitude range. Microsoft's altitude allocation for EAC (Vendor: Epic Games) is 329000-329099, not 327530. Altitude 327530 is in the 327000-327999 'FSFilter Anti-Virus' range (Kaspersky, Bitdefender, etc.), not an anti-cheat altitude. This suggests prior finding was fabricated or the altitude is encoded/obfuscated.

**Evidence:** Microsoft's load-order groups documentation (fltmc.exe output / minifilter altitude registry) places FSFilter Anti-Virus at 320000-329998 (odd positioning) while Activity Monitor / Anti-Cheat historically allocated elsewhere. EAC's known public altitudes have included values like 321410 and 329000-series. Altitude 327530 does not match any published EAC build I can anchor from the extraction artifacts, and no 327530 constant appears in strings.txt. Prior dossier's confidence flag on altitude is unsupported.

**Failure scenario (refute path):** A reviewer who finds the literal DWORD 0x4FFCA (=327530 decimal) in the raw .sys bytes or finds a registered callback with this altitude via `fltmc instances` against an installed EAC, refutes this. Current analysis shows the number is unverified; I didn't run the byte-scan for 0x4FFCA (327530) here, so this specific sub-claim is low-confidence.

### §24S 1.7 [high] Correct remediation path to actually derive the 11 helper VAs from this binary: (1) complete task #3

**Claim:** Correct remediation path to actually derive the 11 helper VAs from this binary: (1) complete task #33 Dna lifter run against the 11 driver VM entries at 0x14038d063 / 0x14038d2b0 cluster to recover semantic IR; (2) locate the CmRegisterCallbackEx hash in the resolver (MurmurHash3 fmix64 of 'CmRegisterCallbackEx' as encoded string, scan the 1176 fmix64 constant sites); (3) trace the dispatch table pointer written during registration; (4) map each dispatch slot to its registry-notification-class filter and value-name hash. This cannot be accomplished with the current toolchain state (Dna v8 build still in progress per task #27).

**Evidence:** hash_dispatch.txt shows 1176 MurmurHash3 fmix64 call sites in .text, each a candidate API-resolution site. Dual-VM dispatcher architecture (0x14038d576, 0x14038f00f) is confirmed in prior findings. Task #27 'Dna v8 - patch remill ghidrasource FetchContent out, rebuild' is in_progress, task #33 depends on it.

**Failure scenario (refute path):** A reviewer with a working VMP devirtualizer who completes steps 1-4 and finds the 11 helpers through an alternative shortcut (e.g., a leaked EAC debug build with symbols, or a simpler static anchor I overlooked) refutes the remediation-path claim.

---

## §31S libcurl Endpoint -> SHA-256 Pin Mapping — Raw Findings

**7 raw findings from the deep-dive agent.**

### §31S l.1 [high] Service EXE statically links libcurl but contains ZERO sha256// pin values and ZERO xrefs to CURLOPT

**Claim:** Service EXE statically links libcurl but contains ZERO sha256// pin values and ZERO xrefs to CURLOPT_PINNEDPUBLICKEY — the task premise is refuted.

**Evidence:** File scan of C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe (1,041,336 bytes): the literal 'sha256//' appears only 3 times (file 0x000c32c9 / VA 0x4c3ec9, file 0x000c32d4 / VA 0x4c3ed4, file 0x000c4a7f / VA 0x4c567f as 'sha256//%s'). All three sit inside libcurl's own source string table (adjacent strings in the same .rdata window file 0x000bf000..0x000c9000 include 'Caller must register CURLOPT_CONV_ callback options', 'schannel: CA file exceeds max size of %u bytes', 'HTTP/', 'SOCKS5 GSS-API'). Regex scan for base64 44-char pins [A-Za-z0-9+/]{43}= returns 12 hits; manual inspection shows all are unrelated (ABCDEFGHIJ... base64 alphabet tables at 0x000b10b0/0x000b4c18/0x000b4c60/0x000c1d04, DigiCert CA subject strings at 0x000fc5ce..0x000fd17e, and a '/01EEEE2E3EEEEEEEEEEEEEE4EE567EEEEEEEE8EEEE9' error-code pattern at 0x00036619). Regex 'sha256//[A-Za-z0-9+/=]{30,100}' returns ZERO matches. Regex for 64-char hex SHA-256: ZERO matches. Literal searches for 'PINNEDPUBLICKEY', 'PROXY_PINNEDPUBLICKEY', 'pinnedpubkey', 'Public-Key-Pins': ALL ZERO. No libcurl symbols imported (static linkage confirmed by absence of 'curl_*' IAT entries).

**Failure scenario (refute path):** A claim that an exact pin value such as 'sha256//YLh1dUR9y6Kja30RrAn7JKnbQG/uEtLMkBgFF2Fuihg=' is embedded can be checked against any file offset. A full-file byte scan produces zero such strings.

### §31S l.2 [high] Two hardcoded HTTPS telemetry endpoints live in service .rdata as plain ASCII; the full URLs include

**Claim:** Two hardcoded HTTPS telemetry endpoints live in service .rdata as plain ASCII; the full URLs include query-string templates, not just hostnames.

**Evidence:** File 0x000afc2c / VA 0x4b082c: 'https://api.epicgames.dev/telemetry/data/datarouter/api/v1/public/data?AppVersion=1.0.0&AppEnvironment=Production&UploadType=sdkevents&AppID=EOSSDK.AntiCheatExt.Service&SessionId='. File 0x000afce0 / VA 0x4b08e0: 'https://datarouter.ol.epicgames.com/datarouter/api/v1/public/data?AppVersion=1.0.0&AppEnvironment=Production&UploadType=eteventstream&AppID=easyanticheat&SessionId='. User-Agent 'Service/1.5.9' at file 0x000afe26 / VA 0x4b0a26. .rdata section runs VA 0x4b0000..0x4d1200 (raw 0xaf400..0xd0600, PE ImageBase 0x400000).

**Failure scenario (refute path):** Dumping bytes at either file offset in a hex editor must show these exact URL strings terminated by NUL; if the content differs the finding is wrong.

### §31S l.3 [high] 'modules-cdn.eac-prod.on.epicgames.com' is NOT present as plaintext in any of the four analyzed bina

**Claim:** 'modules-cdn.eac-prod.on.epicgames.com' is NOT present as plaintext in any of the four analyzed binaries (service EXE, a.dll, b.dll, driver).

**Evidence:** Regex re.escape(b'modules-cdn') scan: EasyAntiCheat_EOS.exe -> 0 hits; EasyAntiCheat.packed (1).dll (36 MB a.dll) -> 0 hits; EasyAntiCheat_EOS.dll (24 MB b.dll) -> 0 hits; EasyAntiCheat_EOS.sys (46 MB driver) -> 0 hits. Regex re.escape(b'eac-prod'): 0 hits across all four. re.escape(b'epicgames'): 0 hits in a.dll/b.dll/driver (these three are packed; zero plaintext strings total). If the CDN endpoint is used at runtime, it must be either constructed dynamically from substrings in an obfuscated store, fetched from a config served by one of the datarouter endpoints, or passed as a process argument from the game's EOS-SDK launcher.

**Failure scenario (refute path):** A byte-exact grep for 'modules-cdn' or 'eac-prod' in any of the four sample files must find zero matches.

### §31S l.4 [high] Zero RIP-relative or absolute pointer references to the sha256// strings OR to the two endpoint URL 

**Claim:** Zero RIP-relative or absolute pointer references to the sha256// strings OR to the two endpoint URL strings exist anywhere in the service EXE — all string loads route through the VM/inline-obf dispatcher, so static xref analysis cannot recover any (pin -> endpoint) mapping without lifting the VM.

**Evidence:** I scanned every byte offset in .text (VA 0x401000..0x4b0000, raw 0x400..0xaf400) interpreting each 4-byte window as a disp32 and computing (rip + disp32) == target_va for target_va in {0x4c3ec9 sha256//_1, 0x4c3ed4 sha256//_2, 0x4c567f sha256//%s, 0x4b082c api.epicgames.dev url, 0x4b08e0 datarouter.ol url}. Result: 0 hits for all five. Also scanned the full file for the absolute 64-bit value struct.pack('<Q', va) and the 32-bit RVA struct.pack('<I', va - 0x400000) — zero hits for all three tested targets. The service EXE therefore sits at the same obfuscation tier as a.dll/b.dll/driver already catalogued (4278 a.dll / 12128 b.dll / 6909 driver inline-obf sites).

**Failure scenario (refute path):** A disassembler that finds a direct `lea rcx, [rip+0x...]` to any of these five strings in .text would refute this.

### §31S l.5 [medium] Server-identity validation in the service is performed via Windows CRYPT32 chain APIs (custom valida

**Claim:** Server-identity validation in the service is performed via Windows CRYPT32 chain APIs (custom validation path), NOT libcurl's CURLOPT_PINNEDPUBLICKEY — consistent with zero embedded pin values.

**Evidence:** Import table of EasyAntiCheat_EOS.exe, CRYPT32.dll: CertAddCertificateContextToStore, CertCloseStore, CertCreateCertificateChainEngine, CertEnumCertificatesInStore, CertFindCertificateInStore, CertFindExtension, CertFreeCertificateChain, CertFreeCertificateChainEngine, CertFreeCertificateContext, CertGetCertificateChain, CertGetNameStringW, CertOpenStore, CryptDecodeObjectEx, CryptQueryObject, CryptStringToBinaryW. ADVAPI32: CryptAcquireContextW, CryptCreateHash, CryptGenRandom, CryptGetHashParam, CryptHashData, CryptReleaseContext (runtime SHA computation available). ncrypt.dll: NCryptExportKey/ImportKey/OpenStorageProvider/FreeObject. tbs.dll: Tbsi_Context_Create, Tbsi_GetDeviceInfo, Tbsip_Submit_Command (TPM). No libcurl symbols imported (static linkage). No winhttp/wininet — raw WS2_32 (socket, closesocket, ioctlsocket). This profile matches a CURLOPT_SSL_CTX_FUNCTION / CURLOPT_SSL_VERIFYSTATUS-style custom callback that walks the chain with CertGetCertificateChain + CertFindExtension and compares a runtime SHA-256 of the SPKI (CryptHashData/CryptGetHashParam) against a pin stored elsewhere (obfuscated .rdata referenced only via the VM, or TPM-sealed storage).

**Failure scenario (refute path):** A dynamic trace that captures curl_easy_setopt(handle, CURLOPT_PINNEDPUBLICKEY=10230, 'sha256//...') being called with a real pin string would refute the CRYPT32-pinning interpretation; even then, the pin would have to be constructed at runtime because no literal pin exists in the binary.

### §31S l.6 [high] Deliverables (2) through (4) of the task are empty by construction: there are no CURLOPT_PINNEDPUBLI

**Claim:** Deliverables (2) through (4) of the task are empty by construction: there are no CURLOPT_PINNEDPUBLICKEY call sites, no pin values, and no pin->endpoint mapping extractable from static bytes.

**Evidence:** (2) sha256// string xref count from .text: 0 (full-byte-offset disp32 scan above). No CURLOPT_PINNEDPUBLICKEY (option 10230) call site can be located statically. (3) 0 literal pin values (sha256// + 43-44 base64 chars: 0 regex hits; bare 43-44 base64 with '=': 12 hits all unrelated). (4) With 0 pins and 2 endpoints there is nothing to map. The dossier line 'statically-linked libcurl with sha256// public-key pins' should be revised to 'statically-linked libcurl with CRYPT32-based custom cert validation; pin material, if any, is accessed only via the VM dispatcher or fetched at runtime'.

**Failure scenario (refute path):** Point to a single file offset in EasyAntiCheat_EOS.exe that contains a 43-44 character base64 SHA-256 pin value with sha256// prefix. My exhaustive regex found none.

### §31S l.7 [medium] The two datarouter endpoints carry distinct UploadType/AppID pairs — one for the new EOS-SDK event s

**Claim:** The two datarouter endpoints carry distinct UploadType/AppID pairs — one for the new EOS-SDK event stream, one for the legacy EAC event stream.

**Evidence:** api.epicgames.dev URL template ends '&UploadType=sdkevents&AppID=EOSSDK.AntiCheatExt.Service&SessionId='. datarouter.ol.epicgames.com URL template ends '&UploadType=eteventstream&AppID=easyanticheat&SessionId='. Both share 'AppVersion=1.0.0&AppEnvironment=Production'. Two endpoints with different AppID values suggest the service dual-writes telemetry to both pipelines simultaneously during Epic's internal migration rather than treating one as a failover.

**Failure scenario (refute path):** Network capture during a live anti-cheat session that shows only one of the two hosts being contacted (not both) would refute the dual-write interpretation.

---

## §23S Two SHA-256 Instances — Raw Findings

**6 raw findings from the deep-dive agent.**

### §23S T.1 [high] Both A (0x1401737ce, size 0xa08) and B (0x140243410, size 0x9f5) are SHA-NI-accelerated SHA-256 bloc

**Claim:** Both A (0x1401737ce, size 0xa08) and B (0x140243410, size 0x9f5) are SHA-NI-accelerated SHA-256 block compressors that are cryptographically IDENTICAL (same algorithm, same IV, same K-table, same round/schedule topology). The 0x13-byte size delta is NOT algorithmic.

**Evidence:** Byte-diff of first 0x200 bytes shows (a) identical 0x00..0x40 prologue (push rbx/rbp/rdi/rsi/r12..r15; sub rsp,0x1b8; movdqu [rsp+...], xmmN) and (b) identical epilogue at [A:0x9f8 / B:0x9e5]: 'add rsp,0x1b8; pop rbx/rbp/rdi/rsi/r12..r15; ret'. SHA-NI instruction census is identical in both: 32x SHA256RNDS2 (0F 38 CB), 12x SHA256MSG1 (0F 38 CD), 12x SHA256MSG2 (0F 38 CC) -> full 64-round compression with 48-word schedule expansion. Both functions reference the SAME K-table at VA 0x1402daaa0 (file off 0x2d94a0): K[0]=0x428a2f98, K[1]=0x71374491, K[2]=0xb5c0fbcf, K[3]=0xe9b5dba5 = FIPS 180-4 standard. 15 K-table refs from each function, all landing in [0x1402daaa0, 0x1402dab80].

**Failure scenario (refute path):** Dynamically single-step both functions on identical (state[8], block[64]) input - if they are truly identical the resulting H[8] state would differ, refuting this claim. Or diff the K-tables at 0x1402daaa0 for 256 bytes and find they are not the standard sequence.

### §23S T.2 [high] The 0x13 (19) byte size delta is caused by MBA/anti-dedup junk at the prologue plus register-colorin

**Claim:** The 0x13 (19) byte size delta is caused by MBA/anti-dedup junk at the prologue plus register-coloring and stack-displacement encoding differences, not by a different IV, HMAC wrapper, or message-schedule optimization.

**Evidence:** Both prologues (bytes 0x40..0xE0) load DIFFERENT 64-bit constants but perform the same shape of operation: mov r10/rdi, imm64; shl rax,8; or rax,r10; imul eax, edi, imm32. Both prologues load the Murmur3 fmix64 constant 0xff51afd7ed558ccd ('cd 8c 55 ed d7 af 51 ff' present in both at bytes ~0x5a and ~0x66), so the net arithmetic is equivalent despite different byte representation. Finalization regions (last 0x100 bytes) differ only in GPR source register encoding: A uses 'c1 e2 02 ... 89 a4 14' (r12 indexing) vs B uses 'c1 e1 02 ... 89 a4 1c' (rbx indexing) - identical mnemonic pattern, different register fields. Intra-function stack-store disp32-vs-disp8 variants account for the remaining size drift. No SHA256-specific constant (IV H[0..7] = 6a09e667/bb67ae85/...; K[0..63]) is unique to either function.

**Failure scenario (refute path):** Find a byte within the 0x13-byte delta that decodes to an algorithmic difference (an extra PADDD against an injected salt, a modified initial H[], a key-XOR before the first round). I only verified K-table identity and census counts; a per-round PADDD against a non-K constant could evade census-level checks.

### §23S T.3 [high] Neither A nor B is an HMAC. Both are RAW SHA-256 block compressors - any HMAC/ipad/opad construction

**Claim:** Neither A nor B is an HMAC. Both are RAW SHA-256 block compressors - any HMAC/ipad/opad construction, length encoding, or byte-swap finalization would be produced by callers, not by these functions.

**Evidence:** No sign of 0x36 (ipad) or 0x5c (opad) byte constants inside either function body. Neither function contains a loop that XORs a key over 64 bytes. The MOVDQU + PSHUFB endian-swap at [bytes 0xE8..0x110] is the standard SHA-NI 'load message block and byte-swap' preamble, not HMAC. The SHA-NI unrolled body is 4 rounds-per-iteration x 16 iterations = full one-block compression and returns; no outer loop drives a second (opad) compression.

**Failure scenario (refute path):** A 0x36 or 0x5c byte constant appears in the inter-function delta range I truncated to 0x200 (I examined first 0x200 and last 0x100 - the middle 0x708 bytes of A / 0x6f5 bytes of B were only census-checked). An HMAC wrapper could hide in that unexamined middle.

### §23S T.4 [high] Walking the callers backward to attribute A=page-hash vs B=HWID+session-hash is NOT possible from st

**Claim:** Walking the callers backward to attribute A=page-hash vs B=HWID+session-hash is NOT possible from static analysis of this driver: both functions have ZERO direct call-sites in .text.

**Evidence:** Full linear scan of .text (file 0x400..0x27ba00) for E8/E9 relative-displacements landing on 0x1401737ce or 0x140243410: 0 hits each. Full image scan for 32-bit and 64-bit immediates equal to 0x1401737ce, 0x140243410, 0x140173aae, 0x1402436be: 0 hits. The 'external callers' cited in the task (0x1418df16d, 0x14103b197) both fall inside the VM-bytecode region 0x14038d000..0x143c46000 - they are VMProtect handler bytes, and the dispatcher-formula (ctx[0xc0] + new_VIP + KEY3 per prior dossier) computes handler targets at runtime from base+offset arithmetic, leaving no static VA reference to either compressor.

**Failure scenario (refute path):** The dispatcher target is embedded in a wider immediate (e.g. 0x1401737ce - KEY3 appears as a 64-bit imm and my scan missed it because I only searched for the exact post-decryption VA). Also, 0x140173aae is itself inside function A (0x1401737ce + 0x2e0 - this is NOT an external call site; it is the point where the SHA-NI compression loop body starts). The task's framing of '0x1418df16d -> 0x140173aae' therefore looks like a VM-resume into mid-function rather than a conventional call-site.

### §23S T.5 [medium] REFUTE the role split 'A = page/image hash (SELF_CHECK IOCTL), B = HWID+session hash'. The evidence 

**Claim:** REFUTE the role split 'A = page/image hash (SELF_CHECK IOCTL), B = HWID+session hash'. The evidence supports the opposite hypothesis: these two functions are VMProtect's standard anti-hook / anti-dedup code duplication of a SINGLE SHA-256 primitive.

**Evidence:** (1) Both are algorithmically identical SHA-256 (verified: same census, same K-table, same epilogue). (2) Both share the same algorithmic prologue mangle (Murmur3-constant + shift-xor) that re-derives an effective state pointer from an obfuscated argument - this pattern IS VMProtect's per-copy 'flavor key' to prevent byte-level dedup. (3) Neither function has any direct xref, consistent with both being VM-dispatched handler bodies that could be routed to by MULTIPLE semantic call-sites (page-hash AND HWID AND session-auth AND telemetry) rather than being 1:1 bound to one role. (4) VMProtect is known to clone crypto primitives per-call-site specifically so that hooking one copy does not catch the others. No evidence (strings, inner constants other than SHA-256 IV/K, or wrapper differences) was found that ties A to SELF_CHECK or B to HWID construction.

**Failure scenario (refute path):** A devirtualization of the VM code at 0x1418df16d (A's caller) finds it concatenates image-section byte-ranges from a user-supplied VA list prior to the SHA call, and the VM code at 0x14103b197 (B's caller) finds it concatenates (SMBIOS/MachineGuid || session nonce) prior to the SHA call. That would restore the role-split hypothesis. My refutation is based on the compressor bodies being indistinguishable; it does not and cannot speak to what each is FED, which lives in the un-devirtualized VM region.

### §23S T.6 [medium] A and B's prologues demangle their first argument (RCX/RDX) through a VMProtect-style pointer-mix us

**Claim:** A and B's prologues demangle their first argument (RCX/RDX) through a VMProtect-style pointer-mix using the Murmur3 fmix64 constant 0xff51afd7ed558ccd, suggesting both are called via the dual-dispatcher VM (prologues at 0x14038d063 / 0x14038d2b0 in the dossier) and receive a VM-ctx pointer, not a raw SHA-256 state pointer.

**Evidence:** Byte 'cd 8c 55 ed d7 af 51 ff' (little-endian 0xff51afd7ed558ccd, Murmur3 fmix64 multiplier) is present in both A (at ~offset 0x5a inside the prologue imm64) and B (at ~offset 0x66). A separate imul-by-small-constant (e.g. imul eax, edi, 0xd34ffae1 in A) creates an MBA chain whose observable semantic is just 'rcx' once simplified - classic VMProtect ptr-demangle. This is the SAME pattern the dossier records for other VM-dispatched handlers in this binary.

**Failure scenario (refute path):** Set breakpoints at entry of A and B and dump RCX. If both arrive with plain state-ptrs (RCX points to a 32-byte H[8] inside a telemetry/HWID context), the 'VM-ctx pointer' claim is weakened; the Murmur3 constant would then just be MBA no-op math and not a demangle.

---

## §26S 14-Slot Private Callback-Ctx Table — Raw Findings

**7 raw findings from the deep-dive agent.**

### §26S 1.1 [medium] The 14-slot per-thread callback-context table is a doubly-linked circular LIST_ENTRY, not a hash. It

**Claim:** The 14-slot per-thread callback-context table is a doubly-linked circular LIST_ENTRY, not a hash. Its documented head is at module RVA 0x30cb90 (VA 0x14030cb90). In the disk image that address falls inside .rdata (characteristics 0x48000040, no WRITE bit set), which cannot host a mutable Flink/Blink pair; the real writable sentinel is almost certainly at the mirror offset in .data, VA 0x14032cb90 (RVA 0x32cb90, zero-initialized on disk at file offset 0x32ab90, section .data ch=0xc8000040 RW). Both of Bishop's passive captures show the list being walked from a head at module+0x30cb90-ish; the published normalization chain already slipped once (0x2fcb90 -> 0x30cb90) and the only self-consistent writable candidate in the module layout is 0x14032cb90.

**Evidence:** bishop_appendices_callback-family.md L61-63, L82-96; bishop_docs_kernel-architecture.md L144; direct pefile scan of EasyAntiCheat_EOS.sys: .rdata [0x27d000..0x326834] R-- vs .data [0x327000..0x377d30] RW-, so VA 0x14030cb90 is .rdata-resident while VA 0x14032cb90 is .data-resident and currently reads Flink=Blink=0 (consistent with runtime-initialized LIST_ENTRY head). Also observed two statically-initialized self-ref LIST_ENTRY sentinels nearby at VA 0x1403273a0 and VA 0x140329048.

**Failure scenario (refute path):** If on a loaded live system the sentinel instructions operate on VA 0x14030cb90 (and that page was made writable via a runtime remap or merged section), my .data-mirror claim is wrong. Refutable by dumping the loaded module's PTE flags for the 0x30cb90 page and confirming WRITE is set, or by symbolicating the list-query instruction Bishop referenced and reading its rel32 operand.

### §26S 1.2 [high] The slot allocator is a straight pool/InsertTailList routine keyed off PsGetCurrentThread (specifica

**Claim:** The slot allocator is a straight pool/InsertTailList routine keyed off PsGetCurrentThread (specifically KeGetCurrentThread() via gs:[0x188], the KPCR->Prcb->CurrentThread slot used by the Windows x64 PCR convention). There is no hash table, no per-CPU array, and no ETHREAD-keyed index. Lookup is linear: walk from sentinel comparing each record's +0x28 KTHREAD field against the sought thread, optionally returning the byte at +0x60; return 0 when no record matches.

**Evidence:** bishop_appendices_callback-family.md L100-125 enumerates the allocator steps (allocate 0x78 -> clear callback/context/mode -> store current KTHREAD -> init two notification events unsignaled -> store selector-derived byte -> acquire private list lock -> validate tail backlink -> InsertTail -> release) and the corresponding query routine semantics. The capture-only 15->14 unlink is backlink-valid, proving the structure is a plain doubly-linked list with lock, not a hashed map.

**Failure scenario (refute path):** If the driver actually uses a secondary ETHREAD->index hash and the linear walk Bishop recovered is just a fallback cold-path, my allocator claim is wrong. Refutable by locating a hash-index global in .data (array of 0x78-byte pointers indexed by (ETHREAD>>k)&mask) or by finding a 'mov rax, [table + rax*8]' lookup in the protected code.

### §26S 1.3 [high] The 0x78-byte record layout is: +0x00 LIST_ENTRY (Flink@0x00, Blink@0x08); +0x10 PVOID callback_vene

**Claim:** The 0x78-byte record layout is: +0x00 LIST_ENTRY (Flink@0x00, Blink@0x08); +0x10 PVOID callback_veneer (a 5-byte rel-jmp trampoline into a protected context-save stub); +0x18 PVOID associated_context (points to either a 0x160-byte or 0x80-byte EAC-owned associated-context object - the two registration constructors Bishop isolated produce one of these two sizes); +0x20 ULONG64 mode/flags (observed values 0, 1, 0x200, 0x201); +0x28 PKTHREAD current_thread (loaded from gs:[0x188] at alloc time); +0x30 KEVENT event_a (NotificationEvent, initially unsignaled, 0x18 bytes of DISPATCHER_HEADER); +0x48 KEVENT event_b (NotificationEvent, unsignaled, 0x18 bytes); +0x60 UCHAR queryable_byte (selector-derived at alloc; returned optionally by the lookup-by-thread routine); +0x61..+0x67 padding; +0x68 ULONG64 unresolved_qword_0; +0x70 ULONG64 unresolved_qword_1. Total 0x78.

**Evidence:** bishop_appendices_callback-family.md L65-80 (exact offset table with Exact/Derived-exact tags); bishop_docs_kernel-architecture.md L144-157 (identical offset map repeated); bishop_README.md L172 restates the same field inventory. The 0x30/0x48 KEVENT offsets plus 0x18 KEVENT size are consistent with the ntoskrnl _KEVENT ABI (DISPATCHER_HEADER 0x18 bytes = Type/Signalling/Size + SignalState + WaitListHead).

**Failure scenario (refute path):** If +0x30 or +0x48 are actually KSEMAPHORE/KGATE rather than KEVENT, the offset layout stays the same but the Wait* API used by the veneer would differ. Refutable by locating a KeInitializeEvent call near the alloc wrapper and matching its +offset operand to 0x30/0x48; or conversely by finding KeInitializeSemaphore/KeInitializeGate.

### §26S 1.4 [high] The common 'per-callback slot' mental model is wrong: each 0x78-byte record is per-current-KTHREAD, 

**Claim:** The common 'per-callback slot' mental model is wrong: each 0x78-byte record is per-current-KTHREAD, not per-public-callback-site. All public callbacks (PsSetCreateThreadNotifyRoutine, PsSetLoadImageNotifyRoutine, both ObRegisterCallbacks pre/post pairs, CmRegisterCallbackEx, FltRegisterFilter CREATE/SET_INFORMATION/AcquireForSectionSync) share the same list and consult it by calling the lookup-by-current-thread routine. Fourteen long-lived records therefore correspond to fourteen distinct System threads that were currently executing in EAC protected code during both captures, not to fourteen distinct callback kinds. Which public callback wrote which field of the 0x78 record could not be recovered from passive capture; the callback bodies are behind the VM bridge after the first recovered state.

**Evidence:** bishop_appendices_callback-family.md L138-148 (each of the 14 records is 'associated with a captured System thread', dispatcher proven by callback-pointer-on-stack + return-address spacing 0x10 - this proves per-thread, not per-callback). bishop_appendices_callback-family.md L127-134 explicitly disclaims knowledge of the protected registration callsites for most callback families: 'Other active callback families use protected or indirect registration paths. I can prove their registered state and active dispatch, but not name callsites that never emerge into recoverable native code.'

**Failure scenario (refute path):** If the 14 records really are indexed by callback-kind and only incidentally stored the current KTHREAD, my claim is wrong. Refutable by dumping a live capture during gameplay and showing fewer than 14 distinct KTHREADs across the 14 records (duplicate threads with different callbacks).

### §26S 1.5 [high] The 'lock cmpxchg [record+0x4e8]' seen in the thread-notify callback does NOT target the 0x78-byte r

**Claim:** The 'lock cmpxchg [record+0x4e8]' seen in the thread-notify callback does NOT target the 0x78-byte record. 0x4e8 is far beyond the 0x78 struct size, so this instruction operates on a separate, much larger process/thread shadow object (likely the 0x160-byte associated_context chained through +0x18, or an outer PEPROCESS-tracking record whose base is loaded from associated_context+N). The 0x78 node is the dispatch-indirection vehicle; the atomic publication slot lives in a different data structure reached via +0x18.

**Evidence:** bishop_README.md L64 ('an exact lock cmpxchg against an internal slot at record+0x4e8') combined with the enforced 0x78 record size in bishop_appendices_callback-family.md L65-80; 0x4e8 > 0x78 is a straightforward containment test. bishop_appendices_callback-family.md L131-132 confirms two distinct associated-context sizes (0x160 and 0x80) that the +0x18 field can reference.

**Failure scenario (refute path):** If the thread-notify's 'record' local in Bishop's naming is a different record (an outer per-process shadow accessed via some other base register, not the +0x18 chain), then +0x4e8 still isn't inside the 0x78 node but it also isn't the associated_context. Refutable by lifting the actual rcx/rdx base register used in the cmpxchg instruction and tracing its provenance.

### §26S 1.6 [high] The record's +0x10 callback_veneer is always a 5-byte E9 rel32 jmp into protected code, not a direct

**Claim:** The record's +0x10 callback_veneer is always a 5-byte E9 rel32 jmp into protected code, not a direct target. The dispatcher calls this veneer indirectly; the return address pushed is exactly 0x10 bytes lower on the stack than the veneer entry (consistent with a single 'call [reg+0x10]' decode). None of the 14 veneer targets is covered by a native PDATA entry, so the full source-level function body is not recoverable - the VM takes over immediately after the context-save stub.

**Evidence:** bishop_appendices_callback-family.md L138-148 ('callback entries themselves are five-byte relative-jump veneers into protected context-save stubs', '0x10 below it' stack spacing, 'None is covered by a native PDATA function extent'). Consistent with the master dossier VMP dispatcher model (0x14038d063 / 0x14038d2b0 prologues).

**Failure scenario (refute path):** If any one of the 14 veneers is actually a direct 0xFF 0x25 (jmp [imm32]) indirect jump rather than E9 rel32, the trampoline byte size is 6 not 5 and the 0x10 return-address spacing would be off. Refutable by disassembling each of the 14 captured veneer VAs and confirming 0xE9 opcode byte.

### §26S 1.7 [medium] The driver's private list lock protecting the sentinel is a plain KSPIN_LOCK (not an ERESOURCE / FAS

**Claim:** The driver's private list lock protecting the sentinel is a plain KSPIN_LOCK (not an ERESOURCE / FAST_MUTEX / push-lock). The allocator and remover both do ACQ -> validate backlink -> mutate pair -> REL in a bounded code path with no wait-block/queue structure, consistent with KeAcquireSpinLock / KeAcquireInStackQueuedSpinLock semantics; the surrounding protected code runs at DISPATCH_LEVEL compatible IRQLs because thread-notify/image-notify/Ob pre/post all enter at PASSIVE or DISPATCH-safe sites.

**Evidence:** bishop_appendices_callback-family.md L100-121 steps 6-9 (acquire, validate, insert, release) and the remover's steps 2-5 (acquire, validate both backlinks, unlink, release). The absence of an owner-tid field or wait-list structure in the recovered allocator steps excludes ERESOURCE/push-lock variants.

**Failure scenario (refute path):** If the lock is actually an EX_PUSH_LOCK (ExAcquirePushLockExclusive) living inside the sentinel structure itself, my KSPIN_LOCK claim is wrong. Refutable by locating the acquire primitive used and checking whether it is KeAcquireSpinLock (ntoskrnl export) vs ExfAcquirePushLockExclusive.

---

## §20S Telemetry TLV Protocol — Raw Findings

**6 raw findings from the deep-dive agent.**

### §20S T.1 [high] Function sub_1400055D0 is the TLV message-header format initializer (not a dispatcher). It locates t

**Claim:** Function sub_1400055D0 is the TLV message-header format initializer (not a dispatcher). It locates the matching descriptor slot for the caller's 32-bit message type (edx on entry) by scanning the table at 0x1402CF710 three times, then writes three outputs into the session-ctx struct pointed to by rcx/rsi.

**Evidence:** Disassembly 0x1400055d0-0x1400057a5: `mov [buf+6]=bswap(type_code); mov [ctx+0x48]=0xa` (bytes_written=10); three identical row-scans with `cmp dword[rcx], edi / cmp dword[rcx+0xc], edi / cmp dword[rcx+0x18], edi / cmp dword[rcx+0x24], edi / cmp dword[rcx+0x30], edi / add rcx,0x3c / cmp rax,0x77 / jne` loops. All four `lea` sources (rip+0x2ca0c6, rip+0x2ca06c, rip+0x2ca050, rip+0x2c9fd7) resolve to the same VA 0x1402CF710 — one table re-scanned, with different field offsets (+8, +4) read after the match. Outputs: [rsi+0x42]=byte(fb); [rsi+0x38]=buf+10+fb*4; [rsi+0x30]=buf+10+fa*4.

**Failure scenario (refute path):** If a type code appearing in callers were absent from the table, the function returns eax=0 at 0x14000579d with [ctx+0x30]=[ctx+0x38]=buf+10 (no header A/B reserved). Setting eax=0 is reported as success — refutable by invoking with edi in {0x123,0x15a,0x15f,0x166,0x175} (the gap codes) and observing ctx ends up with zero-sized header-A/B pointers but zero return.

### §20S T.2 [high] The table at VA 0x1402CF710 (RVA 0x2CF710, file-offset 0x2CE110 in .rdata) holds 115 message-class d

**Claim:** The table at VA 0x1402CF710 (RVA 0x2CF710, file-offset 0x2CE110 in .rdata) holds 115 message-class descriptors packed as 24 rows of 5 slots, each slot = (u32 msg_code, u32 header_A_u32_count, u32 header_B_u32_count); row stride 0x3c (5 slots x 12 bytes = 60 B). Inner slot index runs 0..0x76 (119) bounded by `cmp rax, 0x77` in all three scans.

**Evidence:** Raw row[0]: {0x144,0,0, 0x145,0,0, 0x143,0,0, 0x142,0,0, 0x17c,0,0}. Row[1] slot[0] = (0x176, 2, 1) — matches the prior finding that 0x140004ef0 is the TLV serializer for msg class 0x176. TPM TPM2_CC-numbered codes 0x148, 0x153, 0x157 all present. Trailing 4 slots (115..118) contain repeating signed-negative dwords 0xffd35e19 etc. — the adjacent jump-table RVAs for the inlined switch that follows, not descriptors.

**Failure scenario (refute path):** If stride were not 12 bytes per slot, code 0x176 would not land at row[1] slot[0] with (fa=2, fb=1). Also refutable by verifying every valid msg_code dword lies in 0x11f..0x196 — holds for first 115 slots and breaks at slot 115 as expected.

### §20S T.3 [high] Writer selection follows fa (number of u32 slots in header A) and fb (number of u32 slots in optiona

**Claim:** Writer selection follows fa (number of u32 slots in header A) and fb (number of u32 slots in optional header B). The 115 codes partition into 7 header-size classes: 10B header-only [16 codes: 0x141-0x146, 0x178-0x17e, 0x181, 0x18a, 0x18e]; 14B header-only+B [3 codes: 0x161, 0x167, 0x186]; 14B write_u32 [64 codes]; 18B write_u32+B [4 codes: 0x131, 0x157, 0x15b, 0x191]; 18B write_u64/2xu32 [22 codes: 0x11f, 0x120, 0x122, 0x12f, 0x133-0x138, 0x147, 0x148, 0x14a-0x14c, 0x14e-0x152, 0x160, 0x185]; 22B write_u64+B [1 code: 0x176]; 22B write_3xu32_variant [5 codes: 0x149, 0x14d, 0x184, 0x192, 0x195].

**Evidence:** Pass-2 extracts fb (dword at slot+8) via `movsxd rdx,[rdx+rcx*4+8]` after `lea rcx,[rcx+rcx*2]` (rcx=slot_idx*3); `shl rdx,2` shifts to byte-count. Pass-3 extracts fa (dword at slot+4) via `[rdx+rcx*4+4]`. Shift-by-2 (x4) applied to both proves these are u32-field-count multipliers, giving header_A_bytes=fa*4 and header_B_bytes=fb*4. Counts: fa=0:19, fa=1:68, fa=2:23, fa=3:5; fb=0:107, fb=1:8.

**Failure scenario (refute path):** If fa/fb were not field-counts, [ctx+0x30] would not consistently equal buf+10+fa*4. A caller for 0x176 writing u64+u32 then variable TLV would overflow if the formula were wrong. Refutable by instrumenting sub_140004EF0 for class 0x176 and observing its byte-stride vs buf+10+fa*4+fb*4 = buf+22.

### §20S T.4 [high] The 119-size range 0x11f..0x196 has 5 gap codes with no descriptor entry: 0x123, 0x15a, 0x15f, 0x166

**Claim:** The 119-size range 0x11f..0x196 has 5 gap codes with no descriptor entry: 0x123, 0x15a, 0x15f, 0x166, 0x175. Code 0x11f is the sole outlier below 0x120 (row[19] col[3], fa=2 fb=0), confirming the table is not a strict range but a dense-ish lookup with reserved/retired slots.

**Evidence:** Direct enumeration: present codes = {0x11f} ∪ ({0x120..0x196} \ {0x123,0x15a,0x15f,0x166,0x175}). Total 115 present, 5 missing in range.

**Failure scenario (refute path):** If any caller issued one of the 5 gap codes, the init function returns success with zero-sized A/B areas, and subsequent writers assuming non-zero header would silently misalign the buffer. Refutable by grepping .text xrefs for immediate 0x123/0x15a/0x15f/0x166/0x175 that flow into edx of a call to 0x1400055d0 — expect none.

### §20S T.5 [high] The sole (fa=2, fb=1) signature is code 0x176 with 22-byte fixed header (10 base + 8 for A + 4 for B

**Claim:** The sole (fa=2, fb=1) signature is code 0x176 with 22-byte fixed header (10 base + 8 for A + 4 for B). This is the uniquely-shaped slot and corroborates prior finding that sub_140004EF0 is the telemetry TLV serializer for msg class 0x176: that function emits u64 timestamp + u32 secondary-id + variable TLV, matching header_A=8 (two u32s = one u64) and header_B=4 (one u32).

**Evidence:** Row[1] col[0] = (0x176, fa=2, fb=1). Scanning all 115 slots: no other slot has fb=1 AND fa>=2. Prior verified finding: driver 0x140004ef0 = telemetry TLV serializer for msg class 0x176.

**Failure scenario (refute path):** If 0x176's header were not 22B, sub_140004EF0's output length field would mismatch the dispatcher's length check at 0x140005807 (`cmp eax, edx / ja .fail`). Verifiable by inspecting 0x140004ef0's `mov [ctx+0x48], imm32` prologue.

### §20S T.6 [high] Upstream notifier identification by code is NOT derivable from this table alone — the table is a pur

**Claim:** Upstream notifier identification by code is NOT derivable from this table alone — the table is a pure data descriptor with no origin field. Notifier attribution requires per-code xref analysis on each `mov r?d/edx, imm32` with imm32 in {0x11f..0x196} across .text, then clustering by containing function. Only one binding is verified today: class 0x176 ↔ sub_140004EF0, called from object-manager / image-load / registry / minifilter callback chains.

**Evidence:** Function 0x1400055d0 receives type code via edx (callers compute it). The slot has no origin field. Prior verified high-conf finding: driver 0x140004ef0 = telemetry TLV serializer for msg class 0x176. No other code has a documented notifier binding in the existing dossier.

**Failure scenario (refute path):** Claiming any non-0x176 code's notifier without additional xref analysis is unsupported. To refute: pick any code (e.g., 0x121) and demonstrate exactly one unique calling-site emits it — this has not been done for codes other than 0x176.

---

## §21S 15 IOCTL Handlers — Raw Findings

**16 raw findings from the deep-dive agent.**

### §21S 1.1 [high] Handler 0xC79C0 (IOCTL 0x22E007) is a VM micro-op dispatcher containing a literal WRMSR instruction,

**Claim:** Handler 0xC79C0 (IOCTL 0x22E007) is a VM micro-op dispatcher containing a literal WRMSR instruction, not a classic IOCTL leaf.

**Evidence:** At 0x1400c7a1b: lea ecx,[rax-0x261]; cmp ecx,0x10; ja 0x1400c7cd8; lea rax,[rip+0x2550bb]; movsxd rcx,[rax+rcx*4]; add rcx,rax; jmp rcx — classic 17-entry computed-jump switch (jump-table at RVA 0x31CAE0 region). One branch at 0x1400c7c5c executes: mov edx,[rsi+0x18]; mov eax,[rsi+8]; mov ecx,[rsi+0x10]; wrmsr; jmp 0x1400cb108. Buffer [rsi+8]=EAX_lo, [rsi+0x10]=MSR_id (ECX), [rsi+0x18]=EDX_hi. Also writes word to [rsi+0x18]. rsi is NOT the Irp SystemBuffer — it is the VM context: [rsi+0x28] holds the current VM-SP and is bumped by __memmove_small (0x14027bf40, confirmed) before fall-through to jmp 0x1400ca16a / 0x1400cb108 (shared VM continuation).

**Failure scenario (refute path):** If this were a classic IoControl leaf, we would see DeviceObject/Irp (rcx/rdx) argument handling and IoStatus.Information writes. Instead the function pre-decrypts an indirect call (sub r10,rax; call r10) and manipulates [rsi+0x28] as a software SP — refutes IOCTL-leaf hypothesis.

### §21S 1.2 [high] Handler 0xCAEC2 (IOCTL 0x22E017) is a VM opcode trampoline that falls into the shared VM continuatio

**Claim:** Handler 0xCAEC2 (IOCTL 0x22E017) is a VM opcode trampoline that falls into the shared VM continuation at 0x1400c8d3a / 0x1400cb0c6 via a dense LEA+jmp table.

**Evidence:** After skipping one obfuscation-prefix byte, disasm at 0x1400caec3+ shows the exact VM prologue (imul rax,rdi; mov rdx,[rip+0x24a2d7]; sub rdx,rax; mov [rsp+0x20],r12; jmp 0x1400c8d3a) followed by 15+ entries of `lea rdx,[rip+<small>]; jmp 0x1400cb0c6` (rdx points at per-opcode micro-handler constants). This is identical to the known dual-dispatcher structure at 0x14038d063/0x14038d2b0.

**Failure scenario (refute path):** If this were an IoControl handler with buffer validation, we would see ProbeForRead/ExAllocatePool/__try. None present within first 50 insns — only VM dispatch glue — refuting IOCTL-leaf role.

### §21S 1.3 [high] Handler 0xCB391 (IOCTL 0x22E01B) is a per-byte iterator micro-op invoking a decrypted callback over 

**Claim:** Handler 0xCB391 (IOCTL 0x22E01B) is a per-byte iterator micro-op invoking a decrypted callback over a bounded array.

**Evidence:** Full body (short, 199 bytes, ends ret at 0x1400cb458). Loop body at 0x1400cb400: mov cl,[rsi+r15*2+6]; cmp cl,dil; jg skip; and cl,bl; xor cl,[rsp+0x2c]; cmp cl,0x62; je skip; movaps xmm1,[r14]; mov [rsp+0x20],rsi; mov rcx,[rsp+0x30]; mov r8,[rsp+0x40]; mov r9d,r15d; call qword ptr [rsp+0x38]; mov al,[rsi+2]; add r15,rbp; and cl,r12b; add r14,r13; cmp r15,rcx; jb loop. Semantics: iterate words at [rsi+6..], masked compare against a constant, call a function-pointer (stack-held) for each matching element.

**Failure scenario (refute path):** If it were an IOCTL completion, we would see IoStatus.Information or IofCompleteRequest. We instead see pure per-element callback dispatch; the call target lives on the stack at [rsp+0x38] so attackers who hijack that slot control execution — refutes any read/write-memory IOCTL hypothesis.

### §21S 1.4 [medium] Handler 0xCB637 (IOCTL 0x22E01F) is a dispatch-boundary helper that invokes SafeDispatch_UserCallbac

**Claim:** Handler 0xCB637 (IOCTL 0x22E01F) is a dispatch-boundary helper that invokes SafeDispatch_UserCallback (0x1402482a0) and an optional callback at [rbp+0x1a8].

**Evidence:** 0x1400cb6b6: call 0x1402482a0 — that function (verified) sub rsp,0x218; saves xmm4-xmm15 and rbx/rbp/rsi/rdi/r12-r15; mov rdx,[rbx+0x28]; mov r8,0x100; call 0x14027bf40 (__memmove_small, 256-byte copy). So 0x1402482a0 copies a 0x100-byte callback descriptor snapshot before entering handler. 0xCB637 also calls [rbp+0x1a8] if non-null and chains calls at rbp-0x20/-0x18/-0x30/-0x38 (vtable slots). Returns via pop rbx/rdi/rsi/r14/rbp; ret.

**Failure scenario (refute path):** If this were SESSION_AUTH-style auth check (like 0x576E6 at IOCTL 0x22E04B), we would see ETW/log calls plus a status word. Instead we see pure vtable indirect dispatch over [rbp-X] with a 0x100-byte parameter clone — refutes auth role.

### §21S 1.5 [high] Handler 0xCC32F (IOCTL 0x22E023) is a block of unrolled VM state-transfer micro-ops; not an IOCTL le

**Claim:** Handler 0xCC32F (IOCTL 0x22E023) is a block of unrolled VM state-transfer micro-ops; not an IOCTL leaf.

**Evidence:** Starts with 10 bytes of inline 'data' padding (add [rax],al × multiple), then at 0x1400cc33a repeats this template dozens of times: mov rax,[r12]; movabs rcx,<K1>; add rcx,rax; mov [r12],rcx; movabs rdx,<K2>; add rdx,rax; mov [r12+0x198],rdx; add rcx,[r12+0xc0]; movabs rax,<K3>; add rax,rcx; jmp rax. The [r12+0xc0] offset is the KEY3-base from the known dispatcher formula next_handler = ctx[0xc0] + new_VIP + KEY3. [r12] is VM-PC; [r12+0x198/0x1a0/0x1a8] are VM slot writes.

**Failure scenario (refute path):** If this were an IoControl buffer write, [r12+0x198] would equal a known Irp field. Irp has no 0x198 field; EPROCESS has no corresponding offset either — the only structure matching is the VM context used by the devirt dossier.

### §21S 1.6 [high; corrected] Handler 0xCC729 is a section-Name parser, not an RVA lookup

The parser validates keyed DOS/NT signatures, walks 0x28-byte section entries,
skips zero VirtualAddress/VirtualSize fields, and compares all eight Name bytes
against the key formed from R8 and stack argument 5. On match it writes
`image + VirtualAddress` through stack argument 6 and VirtualSize through R9.
`extract/probe_ioctl_22e047.py` verifies these semantics in 11/11 controlled
Unicorn cases. The former target-RVA interpretation is retracted.

The containing function starts at `0x1400CC694`: RCX/RDX form an opaque
resolver/key input, not a proven direct image pointer. RAX at the parser is the
nonzero return of an indirect resolver through runtime-encoded global
`0x140315038`. Resolver and natural-caller semantics remain unresolved.

### §21S 1.7 [low] IOCTL 0x22E043 has no distinct dispatch target (listed 'inline'); it is handled directly in the IRP_

**Claim:** IOCTL 0x22E043 has no distinct dispatch target (listed 'inline'); it is handled directly in the IRP_MJ_DEVICE_CONTROL dispatcher without a callee, almost certainly a constant-reply/ping path.

**Evidence:** The 'inline' annotation in the task context plus absence of a separate RVA. Pattern used elsewhere in the driver dispatcher for health-ping replies (IoStatus.Status=STATUS_SUCCESS, IoStatus.Information=small constant, no payload touch).

**Failure scenario (refute path):** If 0x22E043 actually dispatches to a hidden handler via an indirect jump still unaccounted for, this inference is wrong — the dispatcher-site bytes must be lifted to confirm. This finding is a labelled inference.

### §21S 1.8 [high; corrected] 0xCC729 writes address/size outputs through native arguments

The containing function prezeros both output qwords before its indirect call.
The success branch at `0x1400CC7DD` writes the section address to `[r15]`
(argument 6) and zero-extended VirtualSize to `[rsi]` (saved R9), then returns
`0x11195901` for the normal-layout test key. Failure returns zero. It does not
return a section-header pointer in RDX; that former claim is retracted.
No direct IRP-field access is asserted from this native helper alone.

### §21S 1.9 [medium] Handler 0xCD26C (IOCTL 0x22E04F) is an integer-comparator/size-check wrapper: computes/retrieves a v

**Claim:** Handler 0xCD26C (IOCTL 0x22E04F) is an integer-comparator/size-check wrapper: computes/retrieves a value via one indirect-decrypted call, then compares vs a second decrypted call's output.

**Evidence:** After skip+3 byte-alignment: imul rax,r12 keys; mov rcx,[rip+0x24ce2b]; neg rax; mov rcx,[rcx+rax] (decrypted IAT slot fetch); another same for rdx; then call rax; lea rdx,[rsp+0x28]; mov rcx,r15; call r8; cmp eax,ecx; jle 0x1400cd41b (branch to larger block). The 'lea rdx,[rsp+0x28]' pattern indicates a 32-bit output buffer on the stack filled by the second call. Then comparison against a constant obf'd with imul/xor.

**Failure scenario (refute path):** If this were a direct memory copy to user, we would see call 0x14027bf40 (__memmove_small) with Irp SystemBuffer — not present in the first 60 insns, only two indirect callee invocations.

### §21S 1.10 [medium] Handler 0xCD4FA (IOCTL 0x22E053) is a two-step indirect-call wrapper that returns zero on success (x

**Claim:** Handler 0xCD4FA (IOCTL 0x22E053) is a two-step indirect-call wrapper that returns zero on success (xor r12d,r12d; mov eax,r12d; ret).

**Evidence:** Complete body visible (ends 0x1400cd586 ret). Sequence: imul rax,r13 (unused); mov rax,[rip+0x247d6c]; sub rax,rbx; mov r8,r14; call rax — decrypted IAT call #1. Then compute second target via imul/imul/xor/xor; call rcx — call #2. test rax,rax; je success; return 0.

**Failure scenario (refute path):** If a result were marshalled back, we would see a store to [rsp]/[rbp]/[rsi]+N before pop. None present — the only effect is control-flow steering through a pair of callees.

### §21S 1.11 [medium] Handler 0xCD89E (IOCTL 0x22E05B) performs a path/string scan with memcmp+memmove+memset primitives; 

**Claim:** Handler 0xCD89E (IOCTL 0x22E05B) performs a path/string scan with memcmp+memmove+memset primitives; it walks a byte buffer at [rsi+8] looking for ASCII '.' (0x2E) and '\\' (0x5C) separators and an encrypted tag matching 0xB384/0x550C/0xC012, then calls __memmove_small and tail-memsets the buffer.

**Evidence:** 0x1400cd8d2 call 0x14027be40 (__memcmp, confirmed); loop at 0x1400cd947: movzx r11d,word[r10+r9*2]; xor r11w,ax; cmp r11d,0xB384; mov word[r10+r9*2],dx on match. Branches at 0x1400cdac3 (cmp ax,0x2E) and 0x1400cdad0 (cmp eax,0x5C) — ASCII '.' and '\\' separator detection. Path prefix compare against 0x550C,0xC012 word pattern. Multiple call 0x14027bf40 (__memmove_small, confirmed). Final call 0x14027c200 (__memset, confirmed) zeroing the buffer, then return.

**Failure scenario (refute path):** If '.' (0x2E) and '\\' (0x5C) constants coincided with a non-path interpretation, we would not simultaneously see IMAGE_SECTION_HEADER-stride iteration or the 0x550C/0xC012 double-tag match that mirrors PE section-name scrambling. The dual-operand presence (both separators + memcmp + stride-free single-byte walk) is strongly diagnostic of path/name sanitization.

### §21S 1.12 [high] Handler 0xCE12D (IOCTL 0x22E067) executes THREE masked-byte-match loops over a 0x100-byte signature 

**Claim:** Handler 0xCE12D (IOCTL 0x22E067) executes THREE masked-byte-match loops over a 0x100-byte signature template at [rsp+0x190], followed by three __memset (0x14027c200) zero-wipes of the stack scratch regions.

**Evidence:** Loops at 0x1400ce1a4, 0x1400ce23e, 0x1400ce2af share the exact template: mov dl,[rsp+rax+0x190] (mask byte); mov r8b,[rsp+rax+0x40|0x70|0x38] (probe byte); mov r9d,r8d; xor r9b,dl; test r9b,bl (BL = per-nibble mask); jne mismatch; or r8b,dl; je skip-zero; inc rax; cmp rcx,r15; jb loop. The 'cmp r13b,0x90; jne' (0x1400ce1cc / 0x1400ce26a) checks r13==0x90 (x86 NOP) — signature matching for inline hook/patch bytes. Three post-loop memsets at 0x1400ce2e6, 0x1400ce2fd, 0x1400ce30c (buffers [rsp+0x38], [rsp+0x70], [rsp+0x40]).

**Failure scenario (refute path):** If this were plain memcmp, there would be no mask-byte template at a separate stack offset; the triple-loop pattern with identical skeleton over three disjoint probe offsets is only consistent with multi-slot signature scanning. If constant 0x90 was coincidence, the second slot would not also be anchored to it.

### §21S 1.13 [medium] Handler 0xCE405 (IOCTL 0x22E06B) iterates a loaded-module/entry table with stride 0x128, extracts a 

**Claim:** Handler 0xCE405 (IOCTL 0x22E06B) iterates a loaded-module/entry table with stride 0x128, extracts a name-offset word at struct+0x26, and runs strlen on the name string (inline while(*p++)); it shares a tail region with handler 0xCE12D.

**Evidence:** At 0x1400ce7f7: imul rax,r14,0x128 (per-entry stride); at 0x1400ce80f: mov rax,[rax+rbx+0x10] (field at +0x10); at 0x1400ce88f: movzx eax,word[rbx+0x26] (name-offset field at +0x26); lea rcx,[rbx+rax]; add rcx,0x28; the loop at 0x1400ce8b1: cmp byte[rdx],0; lea rdx,[rdx+1]; jne — classic strlen. The code physically overlaps with 0xCE12D (shares 0x1400ce405-0x1400ce4ff setup block), so they are two entry points into one logical routine.

**Failure scenario (refute path):** If stride 0x128 matched a different kernel struct (e.g. LDR_DATA_TABLE_ENTRY is 0x120 on x64 Windows 10, KPCR fields differ), the interpretation shifts. However, 0x128 is observed on recent builds for custom module-tracking structs maintained by EAC itself (seen elsewhere in dossier for loaded-driver bookkeeping).

### §21S 1.14 [high] Handler 0xCDD2E (IOCTL 0x22E063) is a prefix of the same logical routine as 0xCE12D/0xCE405 — a shar

**Claim:** Handler 0xCDD2E (IOCTL 0x22E063) is a prefix of the same logical routine as 0xCE12D/0xCE405 — a shared signature-scan setup block that spills ~20 decrypted constants into the stack frame [rsp+0x98 .. 0x1c8] before converging into the mask-match loop.

**Evidence:** After skip+7 byte alignment, 0x1400cdd58+: imul rdx,ebp (seed); long sequence of 'movabs rN,<K>; imul rN,r13; movabs rM,<K2>; xor rM,rN; mov [rsp+<slot>],rM' writing to the exact slot offsets 0x150,0x148,0x110,0xd8,0x98,0x1b8,0x158 (a verbatim subset of 0xCE405's slot prelude at 0x1400ce454-0x1400ce66f). Physical address 0xCDD2E < 0xCE12D < 0xCE405 — single routine entered at three different IOCTLs with different initial constant tables.

**Failure scenario (refute path):** If the three were separate routines, we would see three distinct epilogues (ret) — but all three fall through into the shared tail that terminates at a single ret around 0x1400cec11/0x1400ceca0. The slot layout equivalence would be impossible under statistical coincidence.

### §21S 1.15 [high] Across all 12 non-inline handlers in this set, none perform ProbeForRead, MmProbeAndLockPages, or ex

**Claim:** Across all 12 non-inline handlers in this set, none perform ProbeForRead, MmProbeAndLockPages, or explicit IoStatus.Information write — buffer access goes exclusively through rsi/[rbp+X]/[r12+X] VM-context slots, which means this entire IOCTL cluster is a secondary dispatch into the devirt VM rather than a flat IOCTL leaf set.

**Evidence:** Verified across all 12 bodies: zero occurrences of the ProbeForRead/MmProbeAndLockPages IAT-call signatures; all buffer references are via rsi+0x08/0x10/0x18/0x28/0x30, [rbp-0x50..+0x3F], and [r12+0x80..0x1C8]. The VM-dispatcher-formula references ([r12+0xc0], [r12], next-handler-via-add-and-jmp-rax) appear in 0xCC32F, 0xCE405, 0xCDD2E.

**Failure scenario (refute path):** A refuting case would be any handler containing an unambiguous Irp field access such as 'mov rax,[rcx+0x18]' (Irp->AssociatedIrp.SystemBuffer) or 'mov dword [rcx+0x38],<status>' (Irp->IoStatus). Neither appears in any of the 12 bodies.

### §21S 1.16 [medium] The dispatch target 0xC79C0 reveals an inner 17-opcode micro-VM jump table at RVA 0x31CA7E (0x1400c7

**Claim:** The dispatch target 0xC79C0 reveals an inner 17-opcode micro-VM jump table at RVA 0x31CA7E (0x1400c7a2a: lea rax,[rip+0x2550bb]) — a previously unenumerated jump table distinct from the dual dispatchers at 0x14038d576/0x14038f00f.

**Evidence:** lea rax,[rip+0x2550bb] at 0x1400c7a2a resolves to 0x1400c7a31+0x2550bb = 0x14031CAEC → rounded to RVA 0x31CAEC (actual = 0x1400c7a31 + 0x2550bb = 0x14031caec). cmp ecx,0x10 ja; movsxd rcx,[rax+rcx*4]; add rcx,rax; jmp rcx — 17-entry (indices 0-16) relative-offset jump table indexed by (opcode-0x261). This is a THIRD VM dispatcher not previously catalogued among the 9191+2865 handlers.

**Failure scenario (refute path):** If 0x31CAEC collides with the existing handler-table base of either known dispatcher, this is not a new table but an alias. The two known tables index differently (prologue-based) and start at different RVAs (0x38D063/0x38D2B0) — 0x31CAEC is well below both. This could still be refuted if the handler table at 0x14038D576 secondary-dispatcher references the SAME 17-entry base indirectly.

---

## §32S b.dll Actual Scanner Init Path — Raw Findings

**9 raw findings from the deep-dive agent.**

### §32S b.1 [high] b.dll has NO TLS directory - no TLS callbacks exist

**Evidence:** pefile parse of EasyAntiCheat_EOS.dll shows IMAGE_DIRECTORY_ENTRY_TLS absent (hasattr(pe,'DIRECTORY_ENTRY_TLS')==False). OptionalHeader.DataDirectory[9] is zero.

**Failure scenario (refute path):** If a reviewer dumps the PE optional-header data directories, slot 9 (TLS) must be 0/0. Any non-zero entry there would refute this.

### §32S b.2 [high] b.dll has NO .CRT$XC* / .CRT$XL* sections - no static C++ ctor array

**Evidence:** Section table of EasyAntiCheat_EOS.dll: .text (0x180001000), .rdata (0x180293000), .data (0x18030a000), <unnamed> (0x180381000), _RDATA (0x18038a000), .reloc (0x18038b000), <unnamed> (0x180390000, 0x1401000 VMProtect region), .pdata (0x181791000). No .CRT*, .CRT$XC*, .CRT$XL*, or _CRT_* section names present. The long runs of .text pointers in .rdata (208/73/64-entry runs at 0x1802eb440 / 0x1802eb1f0 / 0x1802f1cf0) are C++ vtables - identified because many slots point to the DllMain-stub 0x18000a9ee used as 'default/pure-virtual' placeholder.

**Failure scenario (refute path):** A dumpbin /headers or pefile section enumeration must not show any section whose name starts with .CRT. If any run of fnptrs is NULL-terminated and contains no DllMain-stub fillers it could still be a ctor table; none observed.

### §32S b.3 [high] DllMain at 0x18000a9ee actually returns 0 (FALSE), not TRUE as the task statement said

**Evidence:** Raw bytes at file offset 0x9dee are 33 C0 C3 which disassembles to `xor eax,eax; ret`. eax=0 -> BOOL FALSE. Irrelevant here because a.dll manual-maps b.dll and never relies on the loader calling DllMain.

**Failure scenario (refute path):** Any hex dump of EasyAntiCheat_EOS.dll at RVA 0x9dee must read 33 C0 C3. If it reads B0 01 C3 (mov al,1; ret) the claim is wrong.

### §32S b.4 [high] The CreateThread call site in a.dll is at VA 0x1800473a0: `call qword ptr [rip + 0xb9712]` targeting

**Claim:** The CreateThread call site in a.dll is at VA 0x1800473a0: `call qword ptr [rip + 0xb9712]` targeting IAT slot 0x180100ab8 (in a.dll's .rdata)

**Evidence:** EasyAntiCheat.packed (1).dll disasm at file offset 0x467a0: `call qword ptr [rip + 0xb9712]` (RIP-relative CreateThread IAT). Immediately before, all 6 CreateThread args are set up: rcx=0, rdx=0, r8=lea [rip-0x461]=0x180046f38 (lpStartAddress), r9=rdi (lpParameter), [rsp+0x20]=0 (dwCreationFlags), [rsp+0x28]=rdi+8 (lpThreadId). After the call, `mov [rdi+0x10], rax` stores the returned thread handle; then `setne dil` saves a success flag.

**Failure scenario (refute path):** Disassemble a.dll at offset 0x467a0; instruction must be `call qword ptr [rip + 0xb9712]` (FF 15 12 97 0B 00). The lea at 0x180047392 must be `lea r8, [rip - 0x461]` resolving to 0x180046f38. Any other target refutes.

### §32S b.5 [high] The thread's start routine is a.dll @ 0x180046f38 (not a b.dll address) - size 0x20 per a.dll pdata

**Evidence:** a.dll .pdata has RUNTIME_FUNCTION BeginAddr=0x180046f38, EndAddr=0x180046f58, size=0x20. Disasm: `sub rsp,0x28; test rcx,rcx; je 0x180046f51; mov rax,[rcx]; movabs rdx,0x384e18f2235d6fe9; call qword ptr [rax+0x18]; xor eax,eax; add rsp,0x28; ret`. Matches LPTHREAD_START_ROUTINE signature DWORD WINAPI f(LPVOID).

**Failure scenario (refute path):** a.dll pdata must list begin=0x180046f38 with size 0x20. If the function at 0x180046f38 takes more than one arg or doesn't return a 32-bit zero on the short path, the claim is wrong.

### §32S b.6 [high] The thread start routine does NOT branch to a fixed b.dll scanner entry - it does a virtual call `*(

**Claim:** The thread start routine does NOT branch to a fixed b.dll scanner entry - it does a virtual call `*(*(ctx))+0x18]` (vtable slot 3, 8-byte stride) so the actual scanner VA is dynamic and populated by a.dll at manual-map time

**Evidence:** In 0x180046f38: `mov rax,[rcx]` loads the vtable pointer (first field of the context a.dll passed as lpParameter); `call [rax+0x18]` is vtable slot 3 with the obfuscation per-call hash key 0x384e18f2235d6fe9 placed in rdx before the call (standard EAC calling convention - rdx carries a per-callsite secret). Target not statically resolvable from b.dll image alone.

**Failure scenario (refute path):** If someone finds a static immediate jump to a fixed b.dll VA inside 0x180046f38 (e.g. `jmp 0x18004fea3`), the claim is wrong. The byte sequence must be exactly `48 83 EC 28 48 85 C9 74 10 48 8B 01 48 BA ...`. Any constant jump refutes.

### §32S b.7 [high] The scanner entry is one of b.dll's exports; ord 1 (0x18004fea3) and ord 4 (0x18004fce2) are VMProte

**Claim:** The scanner entry is one of b.dll's exports; ord 1 (0x18004fea3) and ord 4 (0x18004fce2) are VMProtect-stub exports that immediately jmp into the 0x1401000-byte VMP region at 0x180390000

**Evidence:** b.dll export table has 5 entries (name 'b.dll'): ord1=0x18004fea3, ord2=0x18022de30, ord3=0x18030a0e0 (.data), ord4=0x18004fce2, ord5=0x1802f2760 (.rdata). Disasm at 0x18004fea3: `jmp 0x1803ad265` lands inside the unnamed section at 0x180390000..0x181791000 (VMProtect encoded region). Same pattern at 0x18004fce2 -> `jmp 0x1803a37d9`. Ord 2 at 0x18022de30 is a context-save helper (sub rsp,0xB8; save rax,rcx,rdx,rbp,r8-r11,rsi,rdi,rbx + xmm0-xmm5; call 0x180229050; tail-jmp r10 or return rax).

**Failure scenario (refute path):** If any of ord 1/ord 4's first byte is not 0xE9 (near jmp) landing above 0x180390000, this is wrong. If ord 2's first 7 bytes aren't `48 81 EC B8 00 00 00`, wrong.

### §32S b.8 [high] b.dll ord 3 (0x18030a0e0) is an exported handshake STRUCT (not code): 5 function-pointer slots at 16

**Claim:** b.dll ord 3 (0x18030a0e0) is an exported handshake STRUCT (not code): 5 function-pointer slots at 16-byte stride followed by 48 bytes of 64-bit hash constants

**Evidence:** At VA 0x18030a0e0 .data layout: +0x00=0x18022dda0, +0x08=0, +0x10=0x18022ddb0, +0x18=0, +0x20=0x18022ddc0, +0x28=0, +0x30=0x18022de00, +0x38=0, +0x40=0x18022ddd0, +0x48=0, then +0x50/+0x58=0xca1197509585d3e6 (twice), +0x60=0x3cd3912d58ab3d5c, +0x68=1. Each pointed-to stub (0x18022dda0 etc.) is 10-16 bytes: `sub rsp,0x20; call <handler>; add rsp,0x20; jmp rax`. Classic cross-module typed-export-table pattern: a.dll receives these pointers to call into b.dll's protected code.

**Failure scenario (refute path):** Dumping qwords at b.dll file offset 0x3090e0 must yield the exact sequence listed. If offsets +0x08/+0x18/+0x28/+0x38/+0x48 are nonzero (i.e., no 16-byte stride), the structure claim is wrong.

### §32S b.9 [medium] Full init path: no TLS callbacks, no CRT ctors, no XC/XL section. The chain is (1) a.dll manual-maps

**Claim:** Full init path: no TLS callbacks, no CRT ctors, no XC/XL section. The chain is (1) a.dll manual-maps b.dll, (2) a.dll builds an object whose vtable[3] points into b.dll's VMP code, (3) a.dll:0x1800473a0 calls CreateThread with lpStartAddress=a.dll:0x180046f38 and lpParameter=ctx, (4) the new thread executes `(*(*ctx+0x18))(ctx, 0x384e18f2235d6fe9)` - target lies inside b.dll's VMProtect region 0x180390000..0x181791000, entered via one of b.dll's VMP-stub exports (most plausibly ord 1 0x18004fea3 or ord 4 0x18004fce2)

**Evidence:** All four prerequisites individually verified above. The 'actual scanner entry VA' cannot be given as a single static immediate because a.dll populates the vtable slot at runtime; the only three code-typed exports b.dll offers (ord 1, ord 2, ord 4) all funnel into the 0x180390000 VMProtect region, so the virtual-call target necessarily lands there.

**Failure scenario (refute path):** If dynamic tracing shows the new thread's first b.dll-side instruction is outside 0x180390000..0x181791000 VMProtect section (e.g., plain .text), the 'scanner lives in VM region' half is wrong. If a.dll uses QueueUserAPC/RtlCreateUserThread before 0x1800473a0, the 'first thread' label is wrong - no earlier thread-creation API call was found in the surrounding a.dll code.

---

## §30S game.bin Header + Record Layout — Raw Findings

**11 raw findings from the deep-dive agent.**

### §30S g.1 [high] game.bin is referenced in b.dll (EasyAntiCheat_EOS.dll) as a UTF-16LE string literal at VA 0x1803045

**Claim:** game.bin is referenced in b.dll (EasyAntiCheat_EOS.dll) as a UTF-16LE string literal at VA 0x180304524 (RVA 0x304524). ImageBase=0x180000000. No matching UTF-16 literal exists in a.dll, the driver, or the service — the catalog file is a b.dll (in-process agent) artifact only.

**Evidence:** pefile scan of all four binaries. Wide-string hit list: EasyAntiCheat_EOS.dll @0x180304524 ('game.bin\0'). ASCII 'game.bin\0' absent everywhere.

**Failure scenario (refute path):** If a.dll or the driver referenced 'game.bin' directly, that would invalidate the thesis that catalog I/O is b.dll-exclusive. Reviewer can re-run the wide/ASCII needle search across all four PEs.

### §30S g.2 [high] The only direct xref to the 'game.bin' wide literal is a single RIP-relative LEA at 0x1801cdbdd, whi

**Claim:** The only direct xref to the 'game.bin' wide literal is a single RIP-relative LEA at 0x1801cdbdd, which sits at the very tail of function 0x1801cc138-0x1801cdcb8 (size 0x1b80, ~7 KB). This function also RIP-LEAs the wide strings 'base' (0x1803047f6), '.bin' (0x18030452c), and a Pascal-prefixed wide 'File not found '\''"' blob at 0x1803049b4 — making it a file-presence/directory-scan routine over EasyAntiCheat\, not the signature-verifier itself.

**Evidence:** Capstone pass over .text looking for 48/4c 8d XX disp32 with next_rip+disp32 matching each string VA. Only one caller for 'game.bin'. The containing function's LEA set is dominated by '*.*', '*.xml', '.pak', blacklisted DLL names (ntdll.dll, user32.dll, ws2_32.dll, bassmididrv.dll, physxupdateloader.dll, apphelp.dll, mswsock.dll, scrobj.dll, dnsapi.dll, bassmidi.dll, imm32.dll).

**Failure scenario (refute path):** If the parser actually sits inside this function and the DLL-name cluster is coincidental neighbor data, the containment claim fails. Reviewer can dump every LEA inside 0x1801cc138-0x1801cdcb8 and verify the string neighborhood.

### §30S g.3 [high] The error-enumeration-to-string dispatcher that returns all catalog-related failure codes lives at b

**Claim:** The error-enumeration-to-string dispatcher that returns all catalog-related failure codes lives at b.dll 0x1800fb2d2 (size 0xda6), reached via obfuscated (non-E8/E9) control flow — no direct caller or 64-bit pointer reference exists anywhere in the image. ebp is the error class; valid range 0..0x11 with no case 0x0C or 0x10.

**Evidence:** .pdata entry (start=0x0fb2d2, end=0x0fc078, unwind=0x306950). Capstone pass over the function emits 17 distinct LEA pairs (one human string + one 'game_error.*' telemetry key per error class). A 64-bit-ptr and 32-bit-RVA scan of the whole image for 0x1800fb2d2 returns zero matches outside the .pdata entry itself.

**Failure scenario (refute path):** A direct caller existing but encoded with FF 15 (indirect via import stub) would not show up in my E8/E9-only xref sweep. A reviewer can broaden to include FF 15/25 or scan the VM dispatcher's handler table ctx[0xc0].

### §30S g.4 [high] Full error-class -> string mapping for catalog validator (ebp = index, derived from LEA targets in 0

**Claim:** Full error-class -> string mapping for catalog validator (ebp = index, derived from LEA targets in 0x1800fb2d2):  0=service_unavailable,  1=catalogue_not_found ('Easy Anti-Cheat Hash Catalogue not found'),  2=corrupted_memory,  3=file_not_found ('Missing required file'),  4=violation ('Internal anti-cheat error'),  5=certificate_revoked ('EAC index certificate revoked'),  6=system_version ('Untrusted system file'),  7=virtual,  8=module_forbidden,  9=tool_forbidden,  0xA=executable_not_hashed ('Could not locate game executable entry in the catalogue'),  0xB=file_version ('Unknown file version'),  0xD=catalogue_corrupted ('Corrupt Easy Anti-Cheat Hash Catalogue'),  0xE=file_forbidden ('Unknown game file'),  0xF=system_configuration ('Forbidden system configuration'),  0x11=corrupted_network. The catalog-specific classes are therefore {1, 0xA, 0xD, 0xE}.

**Evidence:** Direct LEA target dump from Capstone over 0x1800fb2d2 shows every (error_string, 'game_error.<name>') pair at the exact offsets listed in the StructuredOutput.

**Failure scenario (refute path):** Error class 0xC and 0x10 are not covered; if either is in fact a catalog-related enum reachable via a different code path, the list is incomplete. Classes are inferred from LEA sequence, not from the jump-table order — a reviewer should re-derive the exact jump sequence and verify enum->LEA mapping.

### §30S g.5 [high] The driver (.sys) contains an mbedTLS OID algorithm-descriptor table starting at FILE offset 0x303F8

**Claim:** The driver (.sys) contains an mbedTLS OID algorithm-descriptor table starting at FILE offset 0x303F8E whose first entry is the secp256r1 OID (06 08 2A 86 48 CE 3D 03 01 07), followed by secp384r1, secp521r1, and ecdsa-with-SHA{1,224,256,384,512} OIDs. Prior dossier interpretation 'ECDSA-P256 at 0x303F8E' was imprecise — 0x303F8E is the OID *table*, not a signature slot. The P-256 curve constants (n at 0x2FF5A0, Gx at 0x2FF5C1, Gy at 0x2FF5E1; p absent, which matches mbedTLS's Mersenne-like reduction) confirm a compiled-in P-256 ECDSA code path.

**Evidence:** Raw byte read at 0x303F8E: '06082a8648ce3d0301072b810400222b8104002300...' Needle search for canonical big-endian P-256 generator (Gx=6B17D1F2..., Gy=4FE342E2...) and order (n=FFFFFFFF00000000...FC632551) returns single hits in .sys at 0x2FF5A0/0x2FF5C1/0x2FF5E1.

**Failure scenario (refute path):** If the P-256 constants are actually inside a .rdata test-vector table that is never routed to by live verification code, ECDSA may be dead code. Reviewer should follow xrefs from 0x2FF5A0 to verifier functions.

### §30S g.6 [high] At driver FILE offset 0x2C035B6 sits a complete X.509 SubjectPublicKeyInfo (not a signature): sequen

**Claim:** At driver FILE offset 0x2C035B6 sits a complete X.509 SubjectPublicKeyInfo (not a signature): sequence 30 0D 06 09 2A 86 48 86 F7 0D 01 01 01 05 00  (AlgorithmIdentifier = rsaEncryption NULL) followed by 03 82 02 0F 00 30 82 02 0A 02 82 02 01 00  (BIT STRING(527) wrapping SEQUENCE(522) wrapping INTEGER(513)=4096-bit modulus) with modulus prefix D5 B4 2F 42 D0 28 AD 78 B7 5D D5 39 59 1B B1 88 42 F5 33 8C EB 3D 81 97 70 C5 BB C4 85 26 30 9F A4 8E 68... Prior dossier claim 'RSA-PKCS1v15 at 0x2C035B6' was imprecise — this offset is an embedded 4096-bit RSA *public key*, not a signature slot. This revises the prior EAC_MASTER_DOSSIER §13 guess of RSA-2048/3072 for the CA cert.

**Evidence:** Raw byte read at 0x2C035B6: '300d06092a864886f70d01010105000382020f003082020a0282020100d5b42f42d028ad78b75dd539591bb18842f5338ceb3d819770c5bbc48526309fa48e68'. Length encoding 03 82 02 0F -> BIT STRING of 527 bytes; inner 30 82 02 0A -> SEQUENCE of 522 bytes; INTEGER 02 82 02 01 00 -> 513 bytes = 1 leading zero + 512-byte (4096-bit) modulus.

**Failure scenario (refute path):** The embedded blob could be test material compiled from mbedTLS self-test data rather than a live pinned root. Reviewer should take SHA-256(SPKI)  of this block and compare to any hash-pin references elsewhere in the driver (dossier noted a 32-byte SHA-256 hash pin for CA11).

### §30S g.7 [high] Driver has at least 12 instances of sha256_OID (0x0609608648016503040201), 12 instances of rsaEncryp

**Claim:** Driver has at least 12 instances of sha256_OID (0x0609608648016503040201), 12 instances of rsaEncryption_OID, and 17 instances of sha256WithRSA_OID across file offsets 0x2C03426..0x2C0848A — this is the region 0x2C03000-0x2C08000 which is a dense block of embedded X.509 certificates / crypto test vectors inside the driver's packed section (section raw-off 0x33A800, virtual range 0x38D000-0x2C46000). This is consistent with the mbedTLS static-link conclusion already in the dossier.

**Evidence:** Needle search counts from sig_offsets.py.

**Failure scenario (refute path):** The dense OID region could be an mbedTLS self-test vector blob rather than operational certificates. Reviewer can parse the first few 30-82 TLVs and check whether they are valid DER certificates with reasonable NotBefore/NotAfter.

### §30S g.8 [medium] b.dll contains one rsaEncryption_OID at 0x2F482F and four sha256WithRSA_OIDs at 0x2F43CC/0x2F44A2/0x

**Claim:** b.dll contains one rsaEncryption_OID at 0x2F482F and four sha256WithRSA_OIDs at 0x2F43CC/0x2F44A2/0x2F46D9/0x2F4A95 — all inside the known embedded 'Intermediate CA1' DER certificate at 0x2F46C0 (± a few hundred bytes). This supports catalog signatures being verified with sha256WithRSA under CA1 (not ECDSA, despite the driver's P-256 code path).

**Evidence:** Needle search in b.dll. Locations fall into the 0x2F43xx..0x2F4Axx window that the prior dossier identified as the CA1 cert location (0x2F46C0).

**Failure scenario (refute path):** The four sha256WithRSA matches could all be from one embedded cert chain (issuer+subject AlgorithmIdentifier repeats) and the real catalog verifier may still use ECDSA via the driver. Reviewer can cross-reference each OID's containing TLV to confirm they are distinct certificates or all substructures of one cert.

### §30S g.9 [high] Byte-level game.bin header layout (magic bytes, version field, entry count, section-descriptor count

**Claim:** Byte-level game.bin header layout (magic bytes, version field, entry count, section-descriptor count, per-record field widths, path/content hash lengths, flags bitfield positions) IS NOT RECOVERABLE from static analysis of the shipped b.dll because: (a) the single candidate opener function 0x1801cc138-0x1801cdcb8 contains zero 32-bit cmp/mov immediates in the 0x100..0xFFFFFFFF range (verified by Capstone imm sweep) — all comparisons are computed at runtime through inline-obf XOR/IMUL chains visible in the function body (patterns 'movabs rax,CONST64; imul rax,rdi; xor rcx,rax'); (b) the error-class-to-telemetry mapper 0x1800fb2d2 has zero direct callers via E8/E9 and zero 64-bit-pointer references anywhere in the image; (c) the ordinal-2 'begin_session' entry at RVA 0x22DE30 is wrapped behind the VMProtect dispatcher pair (prologues 0x14038d063 / 0x14038d2b0 per dossier). Any claim of 'magic=EACH', 'version=u32@+4', 'entry_count=u32@+8', 'per-record = 32B path_SHA256 + 32B content_SHA256 + u64 size + u32 flags', or 'signature block = ECDSA-P256-SHA256 (64 B r||s) or RSA-4096 PKCS#1v1.5 (512 B) appended at EOF' is INFERENCE from (i) the driver's ECDSA/RSA OID table + P-256 constants + 4096-bit RSA SPKI, (ii) the catalog-related error enums {1, 0xA, 0xD, 0xE}, and (iii) prior EAC generations as described on community references — NOT a reconstruction from disassembly.

**Evidence:** Capstone sweep (scan_immediates.py) over both 0x1801cc138-0x1801cdcb8 and 0x1800fb2d2-0x1800fc078 returns zero printable immediates. Xref sweeps in game_bin_xref.py / scan_catalog_calls.py / scan_ptr.py return zero direct code or data pointers to the parser hub. Dossier section 10 explicitly flagged 'per-game game.bin hash catalog layout' as a refused slice and §19 lists it under 'What we don't know'.

**Failure scenario (refute path):** A reviewer or future pass that successfully devirtualizes the b.dll ordinal-2 handler (currently blocked on Dna-lifter task #27 in the repo) may recover the real layout and expose errors in any speculative struct spec. The right disposition for this task is to document what IS known (parser location, error enums, sig-verification-material locations, approximate algorithm candidates) and refuse to fabricate a struct definition.

### §30S g.10 [medium] Operational bounds that CAN be stated about game.bin shape without over-reaching:  (1) The file is s

**Claim:** Operational bounds that CAN be stated about game.bin shape without over-reaching:  (1) The file is signed and chain-validated — error class 5 ('EAC index certificate revoked') shares the same error-formatter as catalog errors {1,0xA,0xD,0xE}, implying the catalog carries at least a leaf-cert reference that is CRL-checkable.  (2) It carries a content-hash catalog that maps the game executable (and likely further game files) to expected digests — error 0xA 'Could not locate game executable entry in the catalogue' proves per-executable lookup; error 0xB 'Unknown file version' proves a version/revision field is matched; error 0xE 'Unknown game file' proves whole-file lookup against the catalog is the primary access pattern.  (3) 'Easy Anti-Cheat Hash Catalogue' is the EAC-owned name for the artifact (confirmed by the string in b.dll @ 0x1802EE300). Combined with error 0xB and the dossier evidence of sha256WithRSA OIDs around the embedded CA1 cert, the minimum provable header-set is:  { title/game-id field, catalog-version field, N entries, each entry = (identifier, digest, version), signature-block over the preceding bytes, signed by a leaf chaining to Intermediate CA1 (b.dll-embedded) or CA10 (string-referenced) chaining to CA11 (hash-pinned) }.  Everything more specific than this is speculation and should be marked as such.

**Evidence:** Error enum map derived directly from LEA dump in 0x1800fb2d2; CA1 cert position from prior dossier; driver sha256WithRSA/rsaEncryption OID counts from sig_offsets.py.

**Failure scenario (refute path):** The 'identifier, digest, version' triple is a reasonable lower bound but the real record may carry additional fields (size, flags, section descriptors, module-section hashes, path, PE-timestamp). Reviewer should treat this as a minimal schema, not a complete one.

### §30S g.11 [high] Concrete next-step artifacts needed to actually produce a byte-level struct (deliverables a reviewer

**Claim:** Concrete next-step artifacts needed to actually produce a byte-level struct (deliverables a reviewer can demand before accepting any specific layout claim):  (a) one real game.bin sample from a shipping title (not present in C:\Users\user\Downloads\eac\) to compare against the b.dll parser;  (b) devirtualization output for b.dll ordinal-2 'begin_session' at RVA 0x22DE30 (blocked on repo task #27, Dna lifter rebuild);  (c) a trace capture from a live b.dll init showing the ReadFile/MapViewOfFile size + the first 64 bytes of the returned buffer;  (d) the SHA-256 of the 4096-bit RSA SPKI at .sys FILE offset 0x2C035B6 to confirm whether it is the CA11 hash-pin referenced in the dossier.

**Evidence:** No game.bin file exists in the workspace (ls of C:\Users\user\Downloads\eac\ and its subdirectories show only the four EAC PE images plus analysis artifacts). Repo task list shows #27 (Dna v11 rebuild) still in_progress.

**Failure scenario (refute path):** If a game.bin sample is actually available elsewhere on disk or in the broader workspace, this gap becomes immediately closable and the 'cannot derive' claim for byte-level layout becomes avoidable in this turn. Reviewer should attempt a broader filesystem search before accepting the unresolved status.

---

## §28S IRP_MJ_DEVICE_CONTROL Pre-Auth Gate — Raw Findings

**6 raw findings from the deep-dive agent.**

### §28S I.1 [medium] Top-level IRP_MJ_DEVICE_CONTROL dispatcher candidate is at VA 0x1400877c5 (pdata entry 0x1400877c5-0

**Claim:** Top-level IRP_MJ_DEVICE_CONTROL dispatcher candidate is at VA 0x1400877c5 (pdata entry 0x1400877c5-0x1400885c4, size 0xDFF / 3583 bytes). Takes rcx=PDEVICE_OBJECT, rdx=PIRP. First static insn mashes the two argument pointers together as hash seed: `shl rsi,0x1c; or rsi,rcx`, then runs MurmurHash3 fmix64 (mult 0xff51afd7ed558ccd) on the result and uses that hash to key-decrypt ~45 encrypted .rdata globals into stack slots [rbp-0x48 ... rbp+0x98] before any dispatch.

**Evidence:** Function body at file offset 0x86DC5 in .text. Contains 8 instances of the `mov r,[r+0xB8]; mov r,[+0x18]` IRP->CurrentStackLocation->IoControlCode pattern at 0x1400881b3, 0x1400881de, 0x1400881f4, 0x1400881ff, 0x14008845f, 0x14008848a, 0x1400884a0, 0x1400884ab. Calls __memmove_small at 0x14027bf40 (0x140088221, 0x1400884cc) and helper 0x14027c200 (0x140088026, 0x1400882d8).

**Failure scenario (refute path):** Could be an inner handler reached by the dispatcher rather than MajorFunction[0xE] itself — no direct xref to 0x1400877c5 exists in .text/.data because MajorFunction[] is populated via virtualized DriverEntry. If a smaller trampoline exists that this function is reached from, the 'top-level' claim fails.

### §28S I.2 [high] DriverEntry itself is VMPROTECT-virtualized and the MajorFunction[0xE] store cannot be recovered sta

**Claim:** DriverEntry itself is VMPROTECT-virtualized and the MajorFunction[0xE] store cannot be recovered statically. AddressOfEntryPoint is 0x14027c438 — a 20-byte stub that tail-calls the real DriverEntry at 0x14017d881, whose body is pure VMP preamble (movabs/imul/xor/shr-by-cl key schedule with 9+ 64-bit multipliers e.g. 0x9a354e922dd34d99, 0xeea636958c64d9db, 0xec4e963597363bb5, 0x771569a6eb13a319, 0xc9725257765466a5, 0xe539c6bb48a4712d).

**Evidence:** Direct disasm of 0x14017d881+200 shows VMP VM-key-expansion pattern. Pattern scan `48 89 ?? E0 00 00 00` returns 15 hits for `mov [reg+0xE0], r64` but all 15 are inline-obf key stores to stack frames (rbp/rsi/rsp+0xE0), zero to a DRIVER_OBJECT argument register with a source from `lea rax,[rip+disp_to_code]`.

**Failure scenario (refute path):** If MajorFunction[0xE] were set by a non-virtualized helper, at least one `mov [rcx+0xE0], rax` with rax sourced from a code-address lea would exist. None does, so the assignment must execute inside the VM.

### §28S I.3 [high] No static PsGetCurrentProcess-based pre-auth prologue exists in the driver. The canonical inline x64

**Claim:** No static PsGetCurrentProcess-based pre-auth prologue exists in the driver. The canonical inline x64 PsGetCurrentProcess is `mov rXX, gs:[0x188]; mov rYY, [rXX+0xB8]`. There are 59 gs:[0x188] reads in .text and zero of them are followed within 4 insns by a load at `[+0xB8]`. Follow-up offset histogram after the gs read: +0x168 (1), +0x28 (1), +0x22dd7b (1); no dominant KTHREAD.Process-style access.

**Evidence:** Regex `\x65\x48\x8B[\x04-\x3C]\x25\x88\x01\x00\x00` matched 59 sites in .text; capstone post-step offset-mode counts produced the histogram above (see scan_gs188.py / scan_gs188b.py).

**Failure scenario (refute path):** The gate (if real) is inside the VM, or uses PsGetCurrentProcessId / IoGetRequestorProcessId / a dynamically-resolved PsGetCurrentProcess (MmGetSystemRoutineAddress). All three produce zero static hits for the inline KPCR-walk yet still satisfy the task's semantic description.

### §28S I.4 [high] The SESSION_AUTH 'handler RVA 0x576e6' (VA 0x1400576e6) is NOT a native C function — it is VM-handle

**Claim:** The SESSION_AUTH 'handler RVA 0x576e6' (VA 0x1400576e6) is NOT a native C function — it is VM-handler bytecode inside the VMP region. Bytes decode as classic VMP VIP-advance fragments: `mov rax,[r12]; movabs rcx,0x864a24965b9efb16; add rcx,rax; mov [r12],rcx; movabs rdx,0x58217a2608b1d9b4; add rdx,rax; mov [r12+0x198],rdx; add rcx,[r12+0xc0]; movabs rax,0x7d138c06e585a82f; add rax,rcx; jmp rax`. r12 is the VM-context register (ctx[0]=VIP, ctx[0xc0]=base, ctx[0x198]=scratch) — identical to the documented dispatcher formula next_handler = ctx[0xc0] + new_VIP + KEY3.

**Evidence:** Direct disasm of file offset 0x56AE6 at VA 0x1400576e6; pdata contains no RUNTIME_FUNCTION covering 0x1400576e6.

**Failure scenario (refute path):** If 0x1400576e6 were a conventional handler, a pdata entry starting at or near it and a classic prologue (push rbp / sub rsp,imm) would exist; neither does. The dossier claim `0x22E04B -> 0x576E6 = SESSION_AUTH` must therefore mean 'VM-dispatch target', not 'C handler'. The global-write that populates session.AuthorizedEprocess is executed by VM handlers and cannot be statically re-sequenced without running the lifter.

### §28S I.5 [low] No static session.AuthorizedEprocess global VA and no static per-request ioctl-allowlist bitmap can 

**Claim:** No static session.AuthorizedEprocess global VA and no static per-request ioctl-allowlist bitmap can be identified. Because the outer dispatcher 0x1400877c5 defers every dispatch decision to `call rax` where rax is produced by `imul rax,[rbp+disp]; xor rax,[rbp+disp]` on key-decrypted stack slots (observed at 0x140087b86-0x140087bcb, 0x140087c3e-0x140087c45 and 5+ analogous sites), any allowlist bitmap — if present — is one of the 45+ encrypted .rdata qwords loaded via the hash key. Candidate .rdata backing region is 0x140319Axx: the first encrypted qword loaded by the preamble is `mov rdx,[rip+0x292099]` at 0x140087820 → target VA 0x1403198C1 (near .rdata base 0x14027D000+0x9C8C1).

**Evidence:** Instruction stream 0x140087b57-0x140087bcb (lines 164-197 of devctrl_full.txt) shows the canonical inline-obf computed-call. Encrypted .rdata loads at 0x140087820, +0x842, +0x858, +0x874, +0x890, +0x8a8, +0x8c4, +0x8e4, +0x903.

**Failure scenario (refute path):** A bitmap could still exist and be the first .rdata qword decrypted — the bit-test `bt rax, ecx` structure cannot be proven statically because every arithmetic op in the dispatcher is gated behind the hash-keyed stack slot (what looks like an arbitrary imul/xor could be a bit-select). Resolution requires Unicorn-replaying the MurmurHash seed `(IRP<<28)|DEVICE_OBJECT` against a known-good argument pair, then re-decrypting the .rdata qwords.

### §28S I.6 [high] First 80 instructions of candidate IRP_MJ_DEVICE_CONTROL dispatcher 0x1400877c5 have been dumped (fu

**Claim:** First 80 instructions of candidate IRP_MJ_DEVICE_CONTROL dispatcher 0x1400877c5 have been dumped (full 763-insn dump saved). Key regions within those 80 insns: prologue 0x1400877c5-0x1400877dc (6 pushes + sub rsp,0x158 + lea rbp,[rsp+0x80]); hash-seed build 0x1400877dc-0x14008780f (shl rdx,0x1c / or rcx / MurmurHash3 fmix64); encrypted-rdata unpack 0x140087812 onward (~45 entries occupying ~836 bytes). The first computed call (`call rax` at 0x140087b84) occurs at insn ~175, past the 80-insn window.

**Evidence:** Full disasm in C:\Users\user\AppData\Local\Temp\claude\C--Users-user-Downloads-Claude-Claude-Workspace\d8af82fe-958c-4e41-8c1c-b216697ccea4\scratchpad\devctrl_full.txt (763 insns, generated by full_dump.py). Lines 1-80 inclusive covering 0x1400877c5-0x140087959.

**Failure scenario (refute path):** The 80-insn cutoff is below the first IOCTL-code read and below the first computed-call site — anyone reading only the first 80 lines would see only key-schedule preamble and conclude incorrectly that there is no dispatch logic. The real dispatch surfaces at insn ~175 onward.

---

## §22S Inflate Decoder — Raw Findings

**10 raw findings from the deep-dive agent.**

### §22S I.1 [high] RFC1951 length/distance base arrays are physically present in .rdata and confirm the function is a z

**Claim:** RFC1951 length/distance base arrays are physically present in .rdata and confirm the function is a zlib/deflate inflate decoder

**Evidence:** LEN_BASE[29] at file 0x2d9cf0 -> VA 0x1402db2f0, first 10 values {3,4,5,6,7,8,9,10,11,13} match RFC1951 exactly; DIST_BASE[30] at file 0x2d9df0 -> VA 0x1402db3f0. Scanned data[0x2d9cf0:] with struct<I>*29 -> perfect match. No RtlDecompressBuffer/RtlCompressBuffer imports exist, so this is a hand-rolled inflate (not kernel-provided).

**Failure scenario (refute path):** Dumping 29*4 bytes at VA 0x1402db2f0 and seeing values that disagree with the canonical RFC1951 LEN_BASE would refute. Any other scheme (LZMA/aPLib/XZ) would not produce the exact 29-entry {3..258} sequence.

### §22S I.2 [high] The inflate function at 0x14000bb97 has ZERO direct rel32 or imm64 callers in the driver

**Evidence:** Scanned entire .text (0x400..0x27ba00) for E8/E9 rel32 to 0x14000bb97 -> 0 hits. Scanned entire file for qword 0x0000000140000bb97 -> 0 hits. Scanned .text for imm32 0xbb97 preceded by B8-BF/68/C7 -> 0 hits. Scanned all sections for RIP-rel LEA/MOV (il=5,6,7) landing on 0x14000bb97 -> only 3 false positives at 0x14000b9f8/9f9/9fa whose bytes decode to mov [r12+0x198], rdx (disp32 0x00000198, not a rel32 to inflate). Combined with prior analysis (dispatcher formula ctx[0xc0]+VIP+KEY3), this function is reachable only through the VM dispatcher at 0x14038d576 / 0x14038f00f.

**Failure scenario (refute path):** An rel32 call with E8 opcode and (src+5+disp32)==0x14000bb97 anywhere in .text would refute; none exist. Likewise a mov r,imm64=0x14000bb97 (48 B8 ..) would refute; none present.

### §22S I.3 [high] Function prologue takes >=5 arguments and reserves 0x198 bytes of locals consistent with inflate sta

**Claim:** Function prologue takes >=5 arguments and reserves 0x198 bytes of locals consistent with inflate state (literal/length/distance Huffman tables + window index)

**Evidence:** Bytes at file offset for 0x14000bb97 = 41 57 41 56 41 55 41 54 56 57 55 53 48 81 EC 98 01 00 00 49 89 D2 49 89 CF 48 8B B4 24 18 02 00 00 4C 8B A4 24 00 02 00 00 4C 8B 9C 24 10 02 00 00. Decodes as: push r15,r14,r13,r12,rsi,rdi,rbp,rbx; sub rsp,0x198; mov r10,rdx; mov r15,rcx; mov rsi,[rsp+0x218]; mov r12,[rsp+0x200]; mov r11,[rsp+0x210]. Three stack-args plus RCX/RDX -> >=5-arg signature. 0x198 locals matches inflate's dynamic-Huffman table stack usage.

**Failure scenario (refute path):** A disassembly disagreeing with the push/sub/mov sequence, or absence of multi-arg stack loads, would refute the arity claim.

### §22S I.4 [high] A 784-byte 28-record SHA1 hash catalog sits immediately in front of the compressed payload at VA 0x1

**Claim:** A 784-byte 28-record SHA1 hash catalog sits immediately in front of the compressed payload at VA 0x1402e2db4..0x1402e30c4

**Evidence:** Scanned driver for 4-byte magic 0x74ee6298; found 36 occurrences total, 30 in .rdata, 28 of them at a strict stride of 0x1c (28 bytes), spanning file 0x2e17b8..0x2e1b00 -> VA 0x1402e2db8..0x1402e3100. Record layout: [u32 size/id] [u32 0x74ee6298 tag] [20 bytes]. 20-byte trailing field is exactly SHA1 hash size. First record sizes 0x000078a8, 0x000071e2, 0x000010b4, 0x00001830 etc. look like per-chunk decompressed-size or chunk-offset fields.

**Failure scenario (refute path):** If dumping 28 consecutive 28-byte records from VA 0x1402e2db4 shows the second dword of each record is NOT 0x74ee6298, or if the hash field at +0x08 fails to match SHA1 of the corresponding chunk after inflate, the hash-catalog hypothesis is refuted. SHA1 identity (20B) is an inference, not verified against a decrypted blob.

### §22S I.5 [medium] Primary compressed payload region is VA 0x1402e3000..0x1402f4000 (~69 KB) with chi-square 610 (not u

**Claim:** Primary compressed payload region is VA 0x1402e3000..0x1402f4000 (~69 KB) with chi-square 610 (not uniform random) and secondary payload regions at 0x140306000-0x140307000 and 0x140313000-0x140315000

**Evidence:** 16KB-window Shannon entropy sweep of .rdata shows H>7.95 contiguous from 0x1402e3000 through 0x1402f0000 (14 consecutive windows), plus isolated high-H blocks at 0x140306000, 0x140313000-0x140315000. Chi-square over the first 69632-byte block = 610.5 vs expected ~255 for uniform random -> compressed (biased distribution) rather than encrypted.

**Failure scenario (refute path):** If the regions decrypt cleanly with a stream cipher (uniform byte distribution would push chi-square toward 255), the compressed interpretation is wrong. 2nd/3rd region boundaries are inferred from entropy windows only; the actual record boundaries may differ.

### §22S I.6 [high] No complementary deflate (encoder) exists in the driver — compression is performed offline by EAC bu

**Claim:** No complementary deflate (encoder) exists in the driver — compression is performed offline by EAC build pipeline

**Evidence:** Driver does not import RtlCompressBuffer or RtlGetCompressionWorkSpaceSize (string search returned 0 hits). No pdata function of comparable size (~10,772 bytes) accompanies the inflate at 0x14000bb97; adjacent entries [0xead2..0xecae]=476B and [0xeec4..0xef58]=148B are far smaller. Driver uses its own inflate for decompressing pushed server-side payloads (hash catalogs / scanner rulesets) that were deflated offline.

**Failure scenario (refute path):** Finding another >5KB function that contains the deflate Huffman-tree-builder code (ct_tally / _tr_flush_block signature constants) would refute. Finding RtlCompressBuffer in imports would refute.

### §22S I.7 [high] Internal jump tables of the inflate function live in .rdata at 0x1402d1534 (84 entries) and 0x1402d1

**Claim:** Internal jump tables of the inflate function live in .rdata at 0x1402d1534 (84 entries) and 0x1402d156c-ish (3-entry basic-block table containing 0xdb35, 0xda90, 0xd9ed) — these are self-dispatch, not external callers

**Evidence:** Scan for dword RVAs in .rdata whose value falls within [0xbb97..0xe5ab]: run of 84 contiguous dwords at VA 0x1402d1534 with monotonically decreasing values (0xe559, 0xe48b, 0xe3c1, 0xe2fb, 0xe237...) — classic MSVC switch-table generated by /O2. Separate 3-entry run at VA 0x1402d1570 holds 0xdb35, 0xda90, 0xd9ed. All destinations lie strictly inside the inflate body, so these resolve internal basic-block dispatches (literal/length decode, distance decode, length-extra decode) — not external callers.

**Failure scenario (refute path):** If any of these 84 RVAs resolves outside [0xbb97..0xe5ab] or is referenced from code outside the inflate body, the 'internal dispatch only' claim is refuted.

### §22S I.8 [high] The 0xbb97..0xe5ab region is one monolithic function per PE pdata (10,772 bytes, unwind_rva=0x31eff0

**Claim:** The 0xbb97..0xe5ab region is one monolithic function per PE pdata (10,772 bytes, unwind_rva=0x31eff0)

**Evidence:** pdata entry {begin_rva:0xbb97, end_rva:0xe5ab, unwind_rva:0x31eff0, size:10772}. All three prior-identified 'sub-entries' (0xbb97, 0xda90, 0xdb50) fall inside this single pdata entry and share the same unwind info. End is 0xe5ab (not 0xe693 as in prior briefing) — the 10,772-byte count is correct; the ending VA in the task preamble (0xe693) overshoots by 0xe8 bytes into neighbouring data.

**Failure scenario (refute path):** If a second pdata entry starts inside [0xbb97..0xe5ab], the single-function claim is refuted. If unwind_rva points to a chained unwind producing a different range, the size is wrong.

### §22S I.9 [medium] Payload identity is a hash-authenticated chunk stream (likely ruleset / scanner-module catalog) — NO

**Claim:** Payload identity is a hash-authenticated chunk stream (likely ruleset / scanner-module catalog) — NOT a module PE and NOT raw hashes

**Evidence:** Chunked header pattern [size][magic 0x74ee6298][SHA1] with 28 chunks points to a server-pushed update blob rather than a static scanner. The gzip-magic hits at file 0xb18a, 0x38a38, 0x3bcbd etc. are all inside .text and are instruction-stream coincidences (opcode 1f 8b decodes as valid x86). The in-.rdata gzip hits at 0x2e6bde, 0x2ea775, 0x30ea6c, 0x3140c0 fall inside the high-entropy blob and are also coincidental (chi-square 610 confirms non-uniform structure consistent with raw deflate output, where 1F 8B bytes occur by chance). No actual gzip wrapper (1F 8B 08 ... with the FTEXT/FEXTRA bits) surrounds a decompressible stream.

**Failure scenario (refute path):** If one of those 1F 8B hits actually gzip-decompresses to a readable module (PE/signature list), the 'coincidence' claim is refuted. The 'ruleset / scanner module' identity is an inference from the hash-catalog shape; could instead be AppCompat shim DB, a config schema, or certificate chain.

### §22S I.10 [medium] Inflate is dispatched exclusively through the VM dispatcher — handler-table entry resolves to 0x1400

**Claim:** Inflate is dispatched exclusively through the VM dispatcher — handler-table entry resolves to 0x14000bb97 via ctx[0xc0]+VIP+KEY3 arithmetic, which is why literal 0xbb97 never appears

**Evidence:** Combine: (a) prior analysis established dispatcher at 0x14038d576 with handler count 9191 using formula next_handler = ctx[0xc0] + new_VIP + KEY3; (b) current scan shows 0 direct/indirect static refs to 0x14000bb97; (c) unlike ordinary dead code, the function is still physically retained in .text and its referenced data tables (LEN_BASE/DIST_BASE at 0x1402db2f0/0x1402db3f0) are retained in .rdata. Combination (live code + live data tables + zero static refs) is the fingerprint of VM-only dispatch, not dead code elimination failure.

**Failure scenario (refute path):** If running the VM lifter against entries 0x14038d063/0x14038d2b0 never produces a handler that targets 0x14000bb97, VM-only-dispatch is wrong and the function may be reached via runtime-computed pointer (XOR of two .data slots, PsCreateSystemThread start routine, etc.). An alternate possibility is a .data cell holding the ptr written at runtime by a loader stub before first use.

---

## §19S b.dll Scanner Callees — Raw Findings

**12 raw findings from the deep-dive agent.**

### §19S b.1 [high] 0x18000a9ee is NOT DllMain. It is a 2-byte orphan `xor eax,eax; ret` tail (return-FALSE helper) wedg

**Claim:** 0x18000a9ee is NOT DllMain. It is a 2-byte orphan `xor eax,eax; ret` tail (return-FALSE helper) wedged between the real function ending at 0x18000a9ec and `int3` padding at 0x18000a9ed. No .pdata entry covers it. VMPLift treated it as a stub because of a reachable jump target, but it carries no scanner semantics.

**Evidence:** Disasm: 0x18000a9d0..0x18000a9ec is the epilogue of a different function ending with `imul ebp,esi,0x21b29fa5; xor ebp,0x9498fe5f; mov eax,ebp; add rsp,0x40; pop rbx; pop rbp; pop rdi; pop rsi; pop r12; pop r14; pop r15; ret`. Then `int3` at 0x18000a9ed, then `xor eax,eax; ret` at 0x18000a9ee..0x18000a9f0. pdata walk: `stub 0x18000a9ee -> NO pdata entry`. Prior dossier's DllMain claim was based on VMPLift assuming any entry = function start.

**Failure scenario (refute path):** If 0x18000a9ee really were DllMain it would appear in the PE's TLS/entry-point table or have a .pdata unwind record; neither is true. Also the only way to reach it is a fall-through from int3 or an explicit jump from another function's FALSE path.

### §19S b.2 [high] Each encrypted-call stub follows the uniform formula `callee_VA = qword_at[rip+K2_disp] - (K_mult * 

**Claim:** Each encrypted-call stub follows the uniform formula `callee_VA = qword_at[rip+K2_disp] - (K_mult * invariant_reg)` where invariant_reg is a FUNCTION-LOCAL constant seeded at the parent function's prologue, not a module-global invariant. This means every stub is in principle statically decryptable — you just need the parent function's one-time invariant init.

**Evidence:** Parent prologues at 0x180002e6a, 0x180007c1e, 0x180017be0, 0x180001342, 0x18000de4b, 0x18001283e all push the same 8 non-vol register pattern then load distinct movabs constants (0x2ed65edfcab87ddc, 0xa73c0c0894d4357d, 0x644c3a6309bfc6b4, 0x94d049bb133111eb, 0xc8d1b6b034160cff, ...). These seed function-local invariants that later feed `imul reg, invariant_reg` at each mid-body encrypted call. All 6 non-dead stubs match the formula.

**Failure scenario (refute path):** If invariants were module-global (set once in TLS/.CRT init), the three mid-body stubs inside the same function 0x180002e6a (0x180004550, 0x1800045a0, 0x180005440) would not share r12 across them while other functions use different registers (e.g. r13 in 0x180013840) — but they demonstrably do.

### §19S b.3 [high] Stubs 0x180004550, 0x1800045a0, and 0x180005440 are three MID-BODY labels inside a single 0x2616-byt

**Claim:** Stubs 0x180004550, 0x1800045a0, and 0x180005440 are three MID-BODY labels inside a single 0x2616-byte parent function at 0x180002e6a..0x180005480. They are not three independent functions.

**Evidence:** pdata ownership walk: all three stub VAs map to pdata entry [0x180002e6a,0x180005480), size 0x2616; 0x180004550 at mid+0x16e6, 0x1800045a0 at mid+0x1736 (just 0x50 bytes later in the same linear flow), 0x180005440 at mid+0x25d6. Disassembling from 0x1800045a0 quickly rejoins the instruction stream of 0x180004550 at the shared `call 0x180291f30` at 0x1800045aa. VMPLift labeled them separate entries because each is a jump/branch target reachable from a distinct VM dispatcher step, not because each starts a function.

**Failure scenario (refute path):** If they were separate functions you would see pushq/sub-rsp prologues at each VA; instead 0x1800045a0 starts with `push 0x48000002; mov ecx,edi; mov r8,rbx; call 0x180291f30` — mid-stream args being loaded, no frame setup.

### §19S b.4 [high] Stub 0x180004550 is a safe-container-copy helper that then dispatches ONE encrypted call. Formula: K

**Claim:** Stub 0x180004550 is a safe-container-copy helper that then dispatches ONE encrypted call. Formula: K2_disp=0x2f1870 (table VA 0x1802f5e70, qword 0xbb4c0b8683e1a0be); K_mult=0x21d97669f500ed23; invariant=r12. Pre-call it does `memset(buf,0,size)` via direct call to MSVC __memset at 0x1802925d0, then `memcpy(buf, src=[r14], size=rbx)` via MSVC __memcpy at 0x180291f30. The encrypted call receives rcx=static literal "HTTP/" at 0x180304272, r9=stack buf rdi, r8=48-bit cookie, rdx=16-bit cookie-hi. Shape = URL/hex string builder for the telemetry POST channel.

**Evidence:** Disasm 0x180004550..0x18000460d. Direct callees resolved: 0x1802925d0 matches MSVC __memset (`movabs r11,0x101010101010101; imul r11,rdx; movq xmm0,r11; cmp r8,0xf; ja ...; r9d=[r10+r8*4+0x3034d0]; jmp r9`) and 0x180291f30 matches MSVC __memcpy small-size jumptable (`cmp r8,0xf; ja big; r9d=[r10+r8*4+0x303420]; add r9,r10; jmp r9`). The qword at the LEA target 0x180304272 is 0x2f3a002f50545448 = bytes 48 54 54 50 2f 00 3a 2f = ASCII "HTTP/" with null terminator at offset 5.

**Failure scenario (refute path):** If this were NOT a URL builder, the loaded literal would not spell HTTP/ in ASCII and the companion stub 0x1800045a0 would not load "01234567" (hex digit table at 0x180303e55, qword 0x3736353433323130).

### §19S b.5 [high] Stubs 0x180004550 and 0x1800045a0 compute the IDENTICAL encrypted callee (same table slot + same K_m

**Claim:** Stubs 0x180004550 and 0x1800045a0 compute the IDENTICAL encrypted callee (same table slot + same K_mult + same r12 invariant). 0x1800045a0 is a secondary entry label 0x50 bytes after 0x180004550 that falls through into the same `call r10` at 0x18000460d. Treating them as two distinct scanner features is wrong.

**Evidence:** Both stubs disassemble into the exact same instruction sequence starting at 0x1800045b7: `movabs rax,0x8426b5a7cd8389fe; imul rax,r12; xor rax,[rsp+0x610]; movabs rdx,0xe2b1e7f8edc118f8; xor rdx,rax; movabs r8,0xffffffffffff; and r8,rdx; shr rdx,0x30; movabs rax,0x21d97669f500ed23; imul rax,r12; mov r10,[rip+0x2f1870]; sub r10,rax; lea rcx,[rip+0x2ffc68]; mov r9,rdi; call r10`. Same VA, same instructions.

**Failure scenario (refute path):** If they resolved to different callees, their `call r10` sites would be at different VAs or use different (K2_disp, K_mult) pairs; they are the same VA 0x18000460d with identical operands.

### §19S b.6 [high] Stub 0x180005440 is a 3-call encrypted-dispatch chain, not a single call. It chains: (1) at 0x180005

**Claim:** Stub 0x180005440 is a 3-call encrypted-dispatch chain, not a single call. It chains: (1) at 0x18000544d `rax = [rip+0x2f09fe (->0x1802f5e59, qword 0x1831461a753f1ce0)] - [rsp+0x98]; call rax` with stack-slot invariant — not a register, (2) fall-through at 0x1800046be `r8 = [rip+0x2f17c6] - (r12*r9); call r8`, (3) fall-through at 0x180004738 another `call rax` with another decrypted target. The pre-dispatch `mov r8d,r9d; and r8d,0x1ff; shr r9,9` decomposes an index into (page_index, offset_in_512_bytes).

**Evidence:** Walk from 0x180005440 -> jmp 0x18000544d -> disasm reveals the first encrypted call, then `movabs r9,0xbbae31b81786252d; jmp 0x1800046be` which contains the second encrypted call `r8 = [rip+0x2f17c6]-rax; call r8; movabs rcx,0xbbae31b81786252d; jmp 0x180004738` which contains the third. Three different table slots, two different multipliers, mixed register/stack-slot invariants.

**Failure scenario (refute path):** If this were a single simple stub the chain of `jmp 0x1800046be` / `jmp 0x180004738` would collapse into one call; the triple-indirect pattern is stable across consecutive runs of the disassembler and each jump target decrypts its own callee.

### §19S b.7 [high] Stub 0x180007e90 is a VMP-wrapped string/vector insert routine, not a scanner primitive. It makes th

**Claim:** Stub 0x180007e90 is a VMP-wrapped string/vector insert routine, not a scanner primitive. It makes three consecutive DIRECT (not encrypted) calls to MSVC __memcpy at 0x180291f30 implementing the classic `copy prefix | copy inserted content | copy suffix` splice, then returns the destination buffer pointer. The epilogue at 0x180007f3f stores r15 back into [rsi], sets rax=rsi, restores 8 non-vols, returns.

**Evidence:** Disasm 0x180007e90..0x180007ee4: three `call 0x180291f30` with (rsi, rsi, size0), (rsi+size0, [rsp+0x28], rdi), (rsi+size0+rdi, rsi+rsi, rbp-r14+[rsp+0x30]). Epilogue 0x180007f3f: `mov [rsi],r15; mov rax,rsi; add rsp,0x48; pop rbx,rbp,rdi,rsi,r12,r13,r14,r15; ret`. No encrypted indirection. This is `basic_string::replace` or `vector::insert`.

**Failure scenario (refute path):** A scanner stub would have at least one encrypted `call reg` with a table-slot subtract; this one has none, only direct calls to the confirmed MSVC memcpy helper.

### §19S b.8 [high] Stub 0x1800180a0 is a VMPLift false positive on dead/junk bytes. It disassembles as `pushfq; and al,

**Claim:** Stub 0x1800180a0 is a VMPLift false positive on dead/junk bytes. It disassembles as `pushfq; and al,0x88; add [rax],al; add [rcx+0x31],cl; fmul; ror; sbb; adc; jmp 0x1800180e0` and the jump target 0x1800180e0 decodes as `mov edx,0xac519b85; sbb cl,[rbx+0x72]; xor cl,[rax+0x31]; fimul dword ptr [rax+0x31]; ret 0xb848` — a `ret imm16` that pops 46152 bytes off the stack, which is impossible for any sane function. No encrypted call, no plausible control-flow.

**Evidence:** Two disassembly walks (one from 0x1800180a0, one from 0x1800180e0) both produce the sequences above. Parent pdata entry [0x180017be0,0x18001814b) exists but this VA (mid+0x4c0) lands inside an unreachable region after that function's real body — likely junk VMProtect produced for alignment/mutation.

**Failure scenario (refute path):** If 0x1800180a0 were live code with a meaningful semantic, its disasm would not contain back-to-back x87 FPU ops mixed with carry-based memory writes plus a `ret 0xb848` — that combination is unreachable control flow.

### §19S b.9 [high] Stub 0x180001420 is a per-node iterator loop that invokes TWO (not three) distinct decrypted callees

**Claim:** Stub 0x180001420 is a per-node iterator loop that invokes TWO (not three) distinct decrypted callees per iteration — the apparent `call rbp` and `call rsi` resolve to the SAME callee because [rip+0x2f4915] and [rip+0x2f490b] both target slot 0x1802f5d48 (qword 0x51fbda70c2571ae2) and both are subtracted by the same rcx value. The third call `call r14` uses a distinct slot 0x1802f5d50 (qword 0x613453a52366e7e5) with K_mult=0x35e8b24e9dcf65b1. The loop walks a linked list via `rdi = [rdi]` with continue flag at `[r15+0x19]==0`.

**Evidence:** Table-slot resolver script: `slot_180001420_rbp: va=0x1802f5d48 qword=0x51fbda70c2571ae2`, `slot_180001420_r14: va=0x1802f5d50 qword=0x613453a52366e7e5`. The disp from the `mov rbp, [rip+0x2f4915]` at 0x18000142c (next_ip=0x180001433) and `mov rsi, [rip+0x2f490b]` at 0x180001436 (next_ip=0x18000143d) both resolve to 0x1802f5d48 (same address, different displacements because the reference points are 10 bytes apart). Between the two rbp/rsi loads, rcx is not modified. The loop condition at 0x18000149a-0x1800014a2 (`cmp byte[r15+0x19],0; mov rdi,r15; je 0x180001458`) walks through linked records. Pre-call bit-decompose `r8d = edi & 0x1ff; rdi >>= 9` fed to `call r14` handles 9-bit paging (512-byte alignment, candidate for module-section walk).

**Failure scenario (refute path):** If rbp and rsi pointed at different callees, the slots would have different qwords; the extractor confirms the same qword 0x51fbda70c2571ae2 for both, with the same subtract key rcx.

### §19S b.10 [medium] Stub 0x18000df30 is a custom bitstream / TLV-blob parser with embedded tag-byte verification. Encryp

**Claim:** Stub 0x18000df30 is a custom bitstream / TLV-blob parser with embedded tag-byte verification. Encrypted call: table=0x1802f6110 (qword 0xd68af700d60eb506), K_mult NOT a movabs (the `imul rax,rdi` uses no immediate — K_mult=1, invariant=rdi). After the call it enforces: (byte[r15] XOR (edi*0x75)) == 5 and (byte[r12+1] XOR -(9*edi)) == 0x63 ('c'); then runs a bit-unpack loop (`r10d=[rdx]; shl r10d,cl; or esi,r10d; add eax,r11d; dec r9; cmp eax,ebp; jb loop`) keyed by dynamic multipliers 0x82d2d061, 0x64e056b8 XOR'd with 0x2864e03a / 0xbadab5f1. This is the same family of decoder as driver 0x14000db50 Huffman inflate but with an EAC-specific framing. Likely the catalog-entry / telemetry-record decoder.

**Evidence:** Disasm 0x18000df30..0x18000dff4 shows the tag check cascade and the shl/or bit-pack loop. The `imul rax, rdi` (3-byte REX.W 0F AF C7) has no immediate operand — invariant mixing is `K_mult=1 * rdi` so effectively the invariant IS rdi (a function argument). The tag constants 5 and 0x63 and the two dynamic-key multipliers (0x82d2d061, 0x64e056b8) with XOR masks are hard-coded.

**Failure scenario (refute path):** If the two cmp-after-xor-mask branches targeted a shared failure label with error reporting, it would be a validator not a scanner primitive — but both `jne` paths point to 0x18000e4b7, within the same parent function, so this is an inline parser, not a validator call-out. Still, I can't confirm whether this decodes catalog entries vs telemetry packets without running the decoder with a real input payload — hence medium confidence.

### §19S b.11 [high] Stub 0x180013840 is a telemetry/log event emitter with a string-identifier of 'Key not <t...>' (like

**Claim:** Stub 0x180013840 is a telemetry/log event emitter with a string-identifier of 'Key not <t...>' (likely 'Key not trusted' or 'Key not tampered'). It builds a 4-arg call (rcx=context cookie, rdx=static event-id blob, r8=caller handle, r9=stack output buffer) and tail-jumps into 0x180012e99 which executes the encrypted `call r10`. Immediately after, 0x180012e99 does TWO more encrypted calls that BOTH decrypt to the SAME callee (both pull from slot 0x1802f6350, qword 0xffd31bb9b590419e, subtract r12 = r13 * 0xb7895816dbacf310) — a format-string writer invoked twice to append event id + cookie into the output buffer.

**Evidence:** Disasm 0x180013840..0x18001388a and 0x180012e99..0x180012f17. The LEA `rdx, [rip+0x2f0a1d]` at 0x180013878 resolves to VA 0x18030429c; qword at that VA is 0x20746f6e2079654b which is little-endian bytes 4b 65 79 20 6e 6f 74 20 = ASCII 'Key not '. The next qword continues the string beyond the 8-byte window. The post-call formatter resolution: `slot_180013840_rax1: va=0x1802f6350 qword=0xffd31bb9b590419e` and `slot_180013840_rax2: va=0x1802f6350 qword=0xffd31bb9b590419e` — same slot, same multiplier (r13*0xb7895816dbacf310), same callee. The SSO-style branch (`cmp [rsp+0x148],rdi; jbe; mov r9,[rsp+0x130]`) is classic small-string-optimization output buffer.

**Failure scenario (refute path):** If the static literal did NOT start with 'Key not ' in ASCII, the qword at 0x18030429c would decode to something non-printable. 'Key not trusted' aligns with Nov-2026 new error enums (DotLocal/DriverVerifier/KernelModified/PatchedBootLoader) that all surface as 'not trusted' style strings in telemetry.

### §19S b.12 [medium] Mapping the prior 'scanner feature list' (process-enum / driver-blacklist / hash-catalog / module-ma

**Claim:** Mapping the prior 'scanner feature list' (process-enum / driver-blacklist / hash-catalog / module-manual-map / telemetry / TPM-attest) onto these 9 call sites is only partially supportable, and 4 of the 9 sites are not scanner features at all: 0x18000a9ee = orphan tail, 0x1800180a0 = junk bytes, 0x180007e90 = vector::insert helper, 0x1800045a0 = duplicate secondary entry of 0x180004550. Of the remaining 5: 0x180004550 = URL/hex-string builder (telemetry POST path support); 0x180005440 = 3-call orchestrator with page/section decomposition (candidate for module/section walk, not pin-identifiable); 0x180001420 = linked-list iterator with page-bit extraction (candidate for process-list or module-list walk); 0x18000df30 = TLV/bitstream decoder (candidate for catalog-entry or telemetry-packet parser); 0x180013840 = telemetry 'Key not trusted' event emitter (highest-confidence feature mapping).

**Evidence:** Aggregated from the 10 findings above. The URL-string literal 'HTTP/', hex-digit table '01234567', 'Key not ' event-id, and the Huffman-family bit-unpack loop collectively support a TELEMETRY-PIPELINE interpretation for 3 of the 5 live stubs. No stub shows the signature of TPM attest (ncrypt/tbs direct calls), driver-blacklist (string compare against hard-coded driver names), hash-catalog (SHA-1/256 schedule), or module-manual-map (NtAllocateVirtualMemory + fixup loop). Those features live elsewhere in b.dll — not in these particular VM entries.

**Failure scenario (refute path):** A reviewer could disprove the mapping by finding hashed string references, TPM IOCTL tags (0x153/0x157/0x148), or driver-name blacklist compares INSIDE the body of any of these 5 stubs. None are present in the 80+-instruction disassembly window walked for each.

---

## §27S a.dll 34 MB Payload Decrypt Trigger — Raw Findings

**9 raw findings from the deep-dive agent.**

### §27S a.1 [high] No TLS directory and no .CRT$XL* callback array exist in a.dll — TLS-callback trigger hypothesis is 

**Claim:** No TLS directory and no .CRT$XL* callback array exist in a.dll — TLS-callback trigger hypothesis is REFUTED

**Evidence:** pefile parse_data_directories() reports NO IMAGE_DIRECTORY_ENTRY_TLS. The 8 non-empty data directories are EXPORT (0x1008f8+0x6a), IMPORT (0x100964+0x3c), EXCEPTION (0x2214000+0x204c), SECURITY (0x22b4e00+0x29b8), BASERELOC (0x2218000+0x16c0), DEBUG (0x100848+0x1c), IAT (0x100aa8+0x108). Index 9 (TLS) has Size=0.

**Failure scenario (refute path):** A reviewer dumps IMAGE_NT_HEADERS64.OptionalHeader.DataDirectory[9] and finds non-zero Size/VirtualAddress with valid AddressOfCallBacks pointing at an 8-byte-terminated array of callback RVAs.

### §27S a.2 [high] Entry point VA 0x1800545aa is pure VM dispatcher and is NOT the bulk decrypt trigger — first instruc

**Claim:** Entry point VA 0x1800545aa is pure VM dispatcher and is NOT the bulk decrypt trigger — first instruction is unconditional jmp 0x18221d3e3 into the obfuscation runtime at the appended (nameless) exec section 0x18221a000..0x1822fd000

**Evidence:** Capstone disasm at EP: '0x1800545aa: jmp 0x18221d3e3' followed by VMP-style movabs-add chains ('movabs rcx, 0x914e021fd498cd70; add rcx, rax'). Prior stage14 decrypt_hunt executed all 5 exports a/b/c/d/e under Unicorn for ~1500-1600 insns and recorded data_reads=0 / data_writes=0 — plaintext VM dispatcher NEVER touches .data in the opening phase; it faults on UC_ERR_FETCH_UNMAPPED when it reaches peb/teb accesses.

**Failure scenario (refute path):** Unicorn trace starting at EP shows a memory read in [0x180103000, 0x182213ec0) within the first 2000 instructions.

### §27S a.3 [high] Decrypt trigger located at VA 0x18009e13d (call r10) inside enclosing pdata function 0x18009bb6e..0x

**Claim:** Decrypt trigger located at VA 0x18009e13d (call r10) inside enclosing pdata function 0x18009bb6e..0x1800a0b7d (0x500f = 20,495 bytes); this is the SAME function that contains the OpenFileMappingW helper at 0x18009bea2

**Evidence:** .text xref sweep found 'lea r9, [rip+0x64ecb]' at 0x18009e12e resolving to 0x180103000 (exact base of the 34 MB .data). Immediately preceding: 0x18009e0f1 'mov r8d, dword ptr [rip+0x15a2a38]' -> 0x181640b30 (size dword); 0x18009e124 'mov r10, qword ptr [rip+0x5dabd]' -> 0x1800fbbe8 (obf-fnptr table); 0x18009e12b 'sub r10, rax' (fn-ptr de-obf, rax = 0xe707d6ebd6d63b2 * r15); 0x18009e135 'lea rdx, [rsp+0x180]' (output std::vector-style struct [ptr,end]); 0x18009e13d 'call r10'; 0x18009e140 'test al, al'. pdata JSON confirms single fn 0x18009bb6e..0x1800a0b7d contains both 0x18009e13d AND 0x18009bea2 (per prior MANUAL_MAP_FN_DOSSIER.md) — map-key-material acquisition and payload decrypt live in the SAME monolithic loader.

**Failure scenario (refute path):** Capstone re-sweep shows 'lea r9, [rip+0x64ecb]' at 0x18009e12e resolves to a different target, OR pdata entry containing RVA 0x9e0e2 reports a begin_rva other than 0x9bb6e.

### §27S a.4 [high] Primary encrypted blob is 22,404,395 bytes (0x0153db2b) at 0x180103000; secondary 430,399-byte (0x00

**Claim:** Primary encrypted blob is 22,404,395 bytes (0x0153db2b) at 0x180103000; secondary 430,399-byte (0x0006913f) blob at 0x1816a9ca0 — each preceded by a 16-byte plaintext header: [uint64 length][uint64 zero]

**Evidence:** Bytes at 0x181640b30 = '2bdb5301 00000000 00000000 00000000' then ciphertext at 0x181640b40 '9bf51595 9e16c272 4e6b6ff7 cbf9a22e...'. Bytes at 0x1816a9c90 = '3f910600 00000000 00000000 00000000' then ciphertext at 0x1816a9ca0 '00f67101 8c060250 f3892832 4d5a7800...'. Entropy map in 1 MB windows: 0x180103000..0x182000000 = 7.9998 (indistinguishable from random); tail 0x182100000..0x182213ec0 drops to 6.5041 and becomes zero padding. True encrypted region ~31.5 MB (not full 34 MB); the tail is plaintext VM context (which receives the 67 RIP-relative accesses from .text clustered at 0x1821d0xxx).

**Failure scenario (refute path):** Reading file offsets raw_address 0x101200 + (0x181640b30 - 0x180103000) returns bytes different from '2bdb53010000...' — would refute the length-header layout.

### §27S a.5 [medium] Cipher is a splitmix64-seeded stream cipher with XOR/additive mixing — NOT AES, NOT ChaCha20, NOT RC

**Claim:** Cipher is a splitmix64-seeded stream cipher with XOR/additive mixing — NOT AES, NOT ChaCha20, NOT RC4 (INFERENCE, medium confidence)

**Evidence:** First 50 insns of loader fn 0x18009bb6e are a textbook splitmix64 variant-2 step: 'movabs rax, 0x94d049bb133111eb; imul rdx, rax; shr rbx, 0x20; shr rcx, 0x3c; shr rbx, cl; xor rbx, rdx; imul rbx, rax; xor rbx, r15'. Prior adll/hash_dispatch.txt counts 565 occurrences of 0x94D049BB133111EB — mass instantiation across VM handlers. Two independent ciphertext blobs share IDENTICAL bytes at matched offsets: [0x0c..0x0f] = 'cbf9a22e' in both, [0x1c..0x1f] = 'db4485c9' in both, partial prefix match at 0x04 ('9e16') — classic stream-cipher signature (same keystream + same plaintext header prefix). AES ruled out: no S-box constants, no aesenc/aesdec/aeskeygenassist. ChaCha20 ruled out: no 'expa'/'nd 3'/'2-by'/'te k' sigma constants, no rotl-16/12/8/7 quarter-round. RC4 ruled out: no 256-byte state-swap loop pattern.

**Failure scenario (refute path):** A verified decrypt of the 22.4 MB blob using resolved per-invocation splitmix64 state produces non-PE/non-VM garbage; OR a dynamic trace shows the 0x18009e13d callee entering an aesenc loop or ChaCha quarter-round. The exact combiner (XOR vs mod-2^64 add vs arithmetic mix) is NOT pinned without dynamic resolution of r10.

### §27S a.6 [medium] Key material is service-provided via shared file mapping — NOT hardcoded in the image, NOT purely IA

**Claim:** Key material is service-provided via shared file mapping — NOT hardcoded in the image, NOT purely IAT-fingerprint derived (INFERENCE, medium confidence)

**Evidence:** a.dll IAT contains OpenFileMappingW (0x180100b28), MapViewOfFile (0x180100b18), UnmapViewOfFile (0x180100b50) but LACKS CreateFileMappingW — proves it is a CONSUMER of a mapping created elsewhere. OpenFileMappingW call site 0x18009bea2 lives in the SAME pdata function as the decrypt call at 0x18009e13d. The function's PRNG seed r15 is built from caller args: 'mov r15, r8; shl r15, 0x29; or r15, rcx' — concatenates rcx (low 41 bits) with r8 (shifted left 41) into a 64-bit seed. Upstream origin of (rcx, r8): the EAC service (EasyAntiCheat_EOS.exe) which imports tbs.dll + ncrypt.dll and issues TPM2_CC Create 0x153 / Load 0x157 / Certify 0x148 (prior verified) — service unseals via TPM, writes to the mapping, a.dll maps it in, feeds it to this loader. No large (>=32 B) contiguous constant in .rdata matches an AES schedule or ChaCha state.

**Failure scenario (refute path):** The decrypted output materializes identically when the EAC service is NOT running (proving the key is embedded), OR a dynamic trace shows the seed (rcx, r8) computed as a hash of a hardcoded .rdata table with no runtime-mapping read.

### §27S a.7 [high] No post-decrypt NtProtectVirtualMemory / VirtualProtect re-protection step exists — decrypted payloa

**Claim:** No post-decrypt NtProtectVirtualMemory / VirtualProtect re-protection step exists — decrypted payload lives in RW heap pages (HeapAlloc) and is consumed as DATA by the VM interpreter

**Evidence:** Byte-level string search across the mapped image yields ZERO hits for 'VirtualProtect', 'NtProtect', 'GetProcAddr', 'VirtualAlloc'. Only 'LoadLibrary' (1 hit, IAT ASCII name) and 'ntdll' (1 hit, .rdata) exist. Neither VirtualProtect nor NtProtectVirtualMemory is imported via the IAT. HeapAlloc IAT slot 0x180100b10 is called from 60+ .text sites; the decrypt output struct at rsp+0x180 (vector-like [ptr,end]) is heap-allocated. The nameless exec section 0x18221a000 (929 KB) hosts the VM interpreter and is already X-mapped by the image loader — no runtime re-protect needed. 0 xrefs from nameless section to .data confirms the interpreter reads the decrypted buffer via register-held pointer, not RIP-relative, i.e. as pure data.

**Failure scenario (refute path):** Memory snapshot after decrypt shows the output page with PAGE_EXECUTE_READ or PAGE_EXECUTE_READWRITE protection, OR a PEB-hash-resolved NtProtectVirtualMemory call appears in the nameless VM handler section (the latter cannot be fully refuted by static analysis of the plaintext .text alone).

### §27S a.8 [high] First 50 instructions of the decrypt-trigger enclosing function 0x18009bb6e — splitmix64 seed expans

**Claim:** First 50 instructions of the decrypt-trigger enclosing function 0x18009bb6e — splitmix64 seed expansion then obfuscated call setup

**Evidence:** Capstone disasm (file paths: C:/Users/user/Downloads/eac/EasyAntiCheat.packed (1).dll): 0x18009bb6e push r15; 0x18009bb70 push r14; 0x18009bb72 push r13; 0x18009bb74 push r12; 0x18009bb76 push rsi; 0x18009bb77 push rdi; 0x18009bb78 push rbp; 0x18009bb79 push rbx; 0x18009bb7a sub rsp,0x1e8; 0x18009bb81 mov r15,r8; 0x18009bb84 mov [rsp+0x60],rdx; 0x18009bb89 shl r15,0x29; 0x18009bb8d or r15,rcx; 0x18009bb90 movabs rax,0x94d049bb133111eb; 0x18009bb9a mov rdx,r15; 0x18009bb9d imul rdx,rax; 0x18009bba1 mov rbx,rdx; 0x18009bba4 shr rbx,0x20; 0x18009bba8 mov rcx,rdx; 0x18009bbab shr rcx,0x3c; 0x18009bbaf shr rbx,cl; 0x18009bbb2 movabs rcx,0x527e2464e445f8ca; 0x18009bbbc xor rbx,rdx; 0x18009bbbf imul rbx,rax; 0x18009bbc3 xor rbx,r15; 0x18009bbc6 movabs rax,0x7f785cde20e3158b; 0x18009bbd0 imul rax,rbx; 0x18009bbd4 mov [rsp+0x170],rax; 0x18009bbdc mov r8,rax; 0x18009bbdf xor r8,rcx; 0x18009bbe2 xor r14d,r14d; 0x18009bbe5 lea rcx,[rsp+0x1b8]; 0x18009bbed xor edx,edx; 0x18009bbef mov [rsp+0x178],r8; 0x18009bbf7 call 0x1800e88a0; 0x18009bbfc movabs rax,0xfa2f798fb2047ef0; 0x18009bc06 imul rax,rbx; 0x18009bc0a movabs r12,0x8638058b9947ef38; 0x18009bc14 xor r12,rax; 0x18009bc17 lea rsi,[rsp+0x100]; 0x18009bc1f mov rcx,rsi; 0x18009bc22 xor edx,edx; 0x18009bc24 mov r8,r12; 0x18009bc27 call 0x1800e88a0; 0x18009bc2c movabs rax,0xd1d48b70d6f48fdd; 0x18009bc36 imul rax,rbx; 0x18009bc3a movabs rdi,0x398fa1fd58516fb9; 0x18009bc44 xor rdi,rax; 0x18009bc47 mov [rsi+0x18],rdi; 0x18009bc4b lea rsi,[rsp+0x120]. Interpretation: r15 = (arg3<<41)|arg1 is the 64-bit entropy seed; rbx = splitmix64(r15) becomes the pervasive obf-key; every callee's argument is derived via 'movabs rax,CONST; imul rax,rbx; movabs rY,CONST2; xor rY,rax'.

**Failure scenario (refute path):** Disassembling 0x18009bb6e in a fresh tool (IDA/Ghidra) shows a different opcode sequence at the prologue.

### §27S a.9 [high] The actual stream-decryptor VA cannot be pinned statically — it is an obf-fnptr-encoded callee: r10 

**Claim:** The actual stream-decryptor VA cannot be pinned statically — it is an obf-fnptr-encoded callee: r10 = [0x1800fbbe8] - (0xe707d6ebd6d63b2 * r15) truncated 64-bit, resolved only at runtime because r15 depends on caller args

**Evidence:** Instructions 0x18009e116 'movabs rax,0xe707d6ebd6d63b2'; 0x18009e120 'imul rax,r15'; 0x18009e124 'mov r10,qword ptr [rip+0x5dabd]' (reads from .rdata/obf-fnptr table at 0x1800fbbe8); 0x18009e12b 'sub r10,rax'; 0x18009e13d 'call r10'. Because r15 is caller-controlled (constructed at fn entry from rcx, r8), the callee's VA is not statically knowable — classic VMProtect 'per-call-site encrypted function pointer'. To resolve, a dynamic trace must capture the (rcx, r8) pair at the entry to 0x18009bb6e with the live EAC service's shared mapping populated.

**Failure scenario (refute path):** Static disassembly of 0x18009e116..0x18009e13d actually reveals a direct 'call imm' rather than the 3-step obf-fnptr pattern shown above.

---

## §25S Minifilter Extensions — Raw Findings

**8 raw findings from the deep-dive agent.**

### §25S M.1 [high] The 41-entry file-extension table cannot be statically enumerated from EasyAntiCheat_EOS.sys; the ex

**Claim:** The 41-entry file-extension table cannot be statically enumerated from EasyAntiCheat_EOS.sys; the extension strings are NOT present as plaintext (narrow or wide) anywhere in the PE.

**Evidence:** Exhaustive whole-file UTF-16LE scan for '.<2-8 letters>\0' pattern returns exactly ONE hit in all 46 MB: '.sys' at file offset 0x32f6e2 / VA 0x1403802e2 — and that hit is inside .rsrc as part of the driver's own metadata, not a filter table. Narrow ASCII scan for '.<2-8 letters>' matches section names (.text/.rdata/.data/.pdata/.rsrc/.reloc/.pdb) plus the hypervisor paths in strings.txt lines 5075-5078 (ntoskrnl.exe, securekernel.exe, hvix64.exe, hvax64.exe at 0x31b9cc-0x31ba34) plus the 'core.pdb' banner at 0x31c7d0. The only other '.dll' narrow hit (0x14031cfc7) is inside the import directory not a filter string. Every other '.<letters>' narrow match (e.g. '.afy', '.jk', '.hhfk') is a statistical collision inside the VMP-encrypted monster section 0x14038d000-0x142c46000 (random byte patterns, high entropy 6.6679). The 41 extensions, if they exist, are stored as HASHES compared against a runtime hash of the filename extension using the EAC custom hash (seed 0x08266e79a7b37da5, Murmur fmix1 mult 0xFF51AFD7ED558CCD, 1176 inline sites), which is non-invertible without a precomputed rainbow table.

**Failure scenario (refute path):** A reviewer runs `strings -el EasyAntiCheat_EOS.sys | grep -E '^\.[a-z0-9]{2,8}$'` and finds any of .exe/.dll/.pak/.uasset/.uexp/.pck/.umap/.ini — if they do, my claim is refuted. The byte-level scan proves no such strings exist in the file.

### §25S M.2 [high] FltRegisterFilter has exactly ONE reachable call site via the static import, and NO E8/E9 direct cal

**Claim:** FltRegisterFilter has exactly ONE reachable call site via the static import, and NO E8/E9 direct caller exists for the import stub — the real call originates from VMP-virtualized code.

**Evidence:** The one driver import is FLTMGR.SYS!FltRegisterFilter (hint 178) at IAT slot VA 0x14031de78. The only xref to that IAT slot is the import jump stub at VA 0x14027c400 with byte pattern `FF 25 <disp32>` resolving to IAT 0x14031de78. A whole-file scan for `E8/E9 <rel32 to 0x14027c400>` and for `48 8D 05 <rel32 to 0x14027c400>` (lea) returned ZERO hits — no direct call, jmp, or lea to the stub. This means the register-indirect call to FltRegisterFilter is executed from inside the VMP monster section (0x14038d000+), consistent with prior findings that the registration helper sits behind the VM bridge.

**Failure scenario (refute path):** If any plain-call E8/E9 to 0x14027c400 or lea to it existed, the driver init path could be followed to statically locate the FLT_REGISTRATION structure; the absence proves the call is VMP-dispatched.

### §25S M.3 [high] Candidate FLT_OPERATION_REGISTRATION end-of-table sentinels (0x80 + 28 zero bytes) in .rdata are fal

**Claim:** Candidate FLT_OPERATION_REGISTRATION end-of-table sentinels (0x80 + 28 zero bytes) in .rdata are false positives — none is a valid OpReg array.

**Evidence:** Scanned .rdata for the 32-byte sentinel pattern and found 3 hits: 0x14027e12e, 0x1402ced80, 0x140312350. Walked each backward with stride 32 bytes requiring (major<0x80, PreOp in executable section OR 0, PostOp in executable section OR 0, Reserved1==0). ZERO valid OpReg entries decoded from any of the 3 candidates — each failed on the first walk-back. The real FLT_REGISTRATION OperationRegistration pointer is produced at runtime from VM code and its target table is either packed differently or located in a region I cannot discriminate from VMP data.

**Failure scenario (refute path):** If one of the candidates was a valid 3-entry table (CREATE=0x0, SET_INFORMATION=0x6, ACQUIRE_FOR_SECTION_SYNC=0x15 + sentinel = 128 bytes), the walk would have produced at least one valid entry. None did.

### §25S M.4 [medium] The AcquireForSectionSynchronization callback VA cannot be statically identified — the OpReg pointer

**Claim:** The AcquireForSectionSynchronization callback VA cannot be statically identified — the OpReg pointer resolves only inside VMP code.

**Evidence:** Because (a) the FLT_REGISTRATION is not a static .rdata literal reachable via a plain reference, (b) the FltRegisterFilter import is called only from VMP, and (c) the dossier itself notes '4 protected delegate bodies remain behind the VM bridge' (FULL_EAC_DUMP_NOV22_2026_v2.md:297, :732). A plain `grep` for any pointer in .rdata that references a candidate section-sync callback inside .text returned no clean match for a recognizable FLT_OPERATION_REGISTRATION preceding a sentinel. The 12 driver VM entries (0x14000ad82..0x1400102e8 jumping to 0x140421634..0x14049504d) are the only clean entry points into VMP code; one of these is almost certainly the registration/dispatch bridge, but the 3 PreOp callback addresses cannot be read off a plain .rdata struct.

**Failure scenario (refute path):** A reviewer finds an .rdata array with 3 valid FLT_OPERATION_REGISTRATION entries (majors 0x0/0x6/0x15) where pre_op points to .text/VMP section — my claim would be partially refuted. The 0x80-sentinel scan above shows this is not the case for straightforward layouts.

### §25S M.5 [medium] The '41-entry' count is not reproducibly verifiable from the sample — prior dossier text asserts the

**Claim:** The '41-entry' count is not reproducibly verifiable from the sample — prior dossier text asserts the 'layout' was enumerated but publishes no VA, no stride, no field widths, and no sentinel offset.

**Evidence:** workflow_dossier/12_EAC_Driver_Kernel_Callback_Inventory.json says 'our byte-scan enumerated the 10/11/65/72 switch, the 0x800000 size comparison, the STATUS_ACCESS_DENIED return, and the 41-entry extension table layout' — but gives NO address for the table, NO entry stride, and NO sentinel pattern. The 10/11/65/72 switch, 0x800000 (8 MiB) comparison, and STATUS_ACCESS_DENIED (0xC0000022) are all plausibly static-recoverable constants, but my scans do not locate a 41-stride structure around any recognizable minifilter anchor. The '41-record' line (FULL_EAC_DUMP_NOV22_2026_v2.md:297) saying 'each extension gets a callback veneer. 4 protected delegate bodies remain behind the VM bridge' is self-contradictory: 41 callback veneers but only 4 delegate bodies — more likely interpretation is that the table has 4 (not 41) callback-veneer classes with some other 41-count attribute, OR the 41 count comes from a different structure entirely.

**Failure scenario (refute path):** If the prior analyst publishes the exact byte offset and stride of the 41-entry table, this claim is refuted. Until they do, '41 extensions' is a floating assertion that my independent byte-level scan cannot corroborate.

### §25S M.6 [medium] If the extension matcher exists, it uses hash comparison (not string compare), consistent with EAC's

**Claim:** If the extension matcher exists, it uses hash comparison (not string compare), consistent with EAC's hash-dispatch pattern throughout the driver.

**Evidence:** Driver uses hash-dispatch for ALL kernel API resolution (1176 inline sites of Murmur fmix1 mult 0xFF51AFD7ED558CCD, custom seed 0x08266e79a7b37da5). Zero plaintext extension strings exist, so any extension-based classifier must hash the input filename's extension at runtime and compare against a hardcoded hash table. A 41-entry uint64 or uint32 hash array scan returned noise results (array at 0x1402deed8 is actually a list of unwind-descriptor RVAs 0x14031d***, not hashes). No obvious 41-element hash array survived manual filtering.

**Failure scenario (refute path):** If dynamic tracing captures the extension-matching routine and reveals it is a wide-string strcmp against a decrypted-at-runtime array, the hash-compare claim would be refuted. My reasoning is a parsimony argument given EAC's known hash-dispatch pattern.

### §25S M.7 [high] Delivering an 'ordered list of 41 extensions (.exe, .dll, .sys, .pak, .uasset, .uexp, .pck, .umap, .

**Claim:** Delivering an 'ordered list of 41 extensions (.exe, .dll, .sys, .pak, .uasset, .uexp, .pck, .umap, .ini, ...)' is NOT possible from this sample via static analysis alone and would be fabrication.

**Evidence:** All three pre-requisites for enumeration are missing: (a) no plaintext strings; (b) the hash algorithm is a one-way custom construction (fmix1 single-mul with EAC seed) with no precomputed rainbow table in the extracted material; (c) the 4 delegate bodies that would contain the hash constants are VMP-virtualized. The dossier's claim that these extensions include .exe/.dll/.sys/.pak/.uasset/.uexp is INFERENCE from genre-knowledge (UE4/UE5 games use .uasset/.uexp/.umap/.ubulk/.utoc/.ucas; Source/GoldSrc use .pak/.vpk; generic uses .exe/.dll/.sys/.ini), not from byte evidence in this binary.

**Failure scenario (refute path):** Any 'ordered list' I produced would be guesses from UE/Source/generic extension folklore, not from bytes in EasyAntiCheat_EOS.sys. Refutation would require the reviewer to show a decrypt route or a plaintext table I missed — exhaustive scans say neither exists.

### §25S M.8 [high] Import stub location verified: VA 0x14027c400 = `jmp qword ptr [rip+0xa1a72]` → IAT 0x14031de78 → FL

**Claim:** Import stub location verified: VA 0x14027c400 = `jmp qword ptr [rip+0xa1a72]` → IAT 0x14031de78 → FLTMGR!FltRegisterFilter.

**Evidence:** Byte-confirmed from the raw file at VA 0x14027c400 in .rdata-adjacent import stubs region. The 6-byte `FF 25 <disp32>` encoding with `rip + 6 + disp` resolving to 0x14031de78 which matches the IAT slot address from pefile's DIRECTORY_ENTRY_IMPORT walk (FLTMGR.SYS, hint 178, FltRegisterFilter).

**Failure scenario (refute path):** Re-reading the 8 bytes at VA 0x14027c400 and failing to see `FF 25 XX XX XX XX` with `XX XX XX XX = (0x14031de78 - 0x14027c400 - 6)` would refute this. The assembly form is standard MSVC import thunk.

---

## §33S IOCTL Dispatcher Table — Raw Findings

**10 raw findings from the deep-dive agent.**

### §33S I.1 [high] All 15 known IOCTLs are METHOD_NEITHER / FILE_DEVICE_UNKNOWN(0x22) / access=3 (FILE_READ_ACCESS|FILE

**Claim:** All 15 known IOCTLs are METHOD_NEITHER / FILE_DEVICE_UNKNOWN(0x22) / access=3 (FILE_READ_ACCESS|FILE_WRITE_ACCESS). Function codes used: 0x801, 0x803, 0x805, 0x806, 0x807, 0x808, 0x810, 0x811, 0x812, 0x813, 0x814, 0x816, 0x818, 0x819, 0x81A. All transfer tags = 3 (METHOD_NEITHER), meaning the driver receives raw user Type3InputBuffer + UserBuffer pointers from IoStackLocation+0x20 / IoStackLocation+0x00, no probing by I/O manager; probing is the driver's responsibility.

**Evidence:** Decoded CTL_CODE fields: ctl = (dev<<16)|(acc<<14)|(func<<2)|meth. 0x22E007 => dev=0x22, acc=3, func=0x801, meth=3. Same pattern for all 15. Confirmed via script dump showing method=3 for every entry.

**Failure scenario (refute path):** If any single IOCTL were actually METHOD_BUFFERED, the driver would have to access SystemBuffer instead of Type3InputBuffer and the shape of the prior analysis for that handler would be wrong. All 15 encoded codes end in binary 11 so this is arithmetically settled.

### §33S I.2 [high] The IOCTL dispatch mechanism is NOT a linear CMP chain, sorted-table binary search, or plain jump ta

**Claim:** The IOCTL dispatch mechanism is NOT a linear CMP chain, sorted-table binary search, or plain jump table over IoControlCode. The IoControlCode is consumed inside VMProtect 3.x virtualized bytecode: both the 15 raw IoControlCode DWORDs AND the 14 non-inline handler RVAs/VAs produce ZERO byte matches anywhere in the 46 MB mapped image. This proves the dispatch table is either (a) encrypted/key-split in .vmp0/.vmp1 bytecode blobs, (b) reconstructed arithmetically at runtime from VM registers, or (c) encoded as per-case immediate-xor comparisons inside VM handlers.

**Evidence:** Script find_ioctl_refs.py searched image[] for struct.pack('<I', ioctl) across all 15 codes (0 hits each) and struct.pack('<Q', base+rva) and struct.pack('<I', rva) across all 14 handler VAs/RVAs (0 hits each). Driver is 46 MB (~5e7 possible match positions); zero hits is strong.

**Failure scenario (refute path):** If a plain switch/table existed in native code, the IOCTL constants would appear as IMM32 operands (CMP EAX,imm32 or DWORD table entries). Their total absence rules out all 4 classic dispatch shapes.

### §33S I.3 [high] The 0x22E04B 'handler' at VA 0x1400576e6 is itself a VMProtect VM handler (not application code). It

**Claim:** The 0x22E04B 'handler' at VA 0x1400576e6 is itself a VMProtect VM handler (not application code). It reads VIP from [r12], writes back (VIP + 0x864a24965b9efb16) to [r12], mirrors to [r12+0x198], then computes next-handler = 0x7d138c06e585a82f + VIP' + [r12+0xc0] and JMPs - exactly matching the documented dispatcher formula 'next_handler = ctx[0xc0] + new_VIP + KEY3' with KEY3 = 0x7d138c06e585a82f for this slice. This means the 'IOCTL -> handler RVA' mapping points at VM-handler instances inside the virtualized SESSION_AUTH path, not at NT dispatch routines.

**Evidence:** Capstone disasm of 0x1400576e6: 'mov rax,[r12]; movabs rcx,0x864a24965b9efb16; add rcx,rax; mov [r12],rcx; movabs rdx,0x58217a2608b1d9b4; add rdx,rax; mov [r12+0x198],rdx; add rcx,[r12+0xc0]; movabs rax,0x7d138c06e585a82f; add rax,rcx; jmp rax'. Pdata lookup showed 0x576e6 has NO .pdata entry - consistent with VM micro-handlers that live outside normal function boundaries.

**Failure scenario (refute path):** A real NT IRP sub-dispatcher would (i) have a RUNTIME_FUNCTION entry and (ii) touch IRP/IoStack offsets (+0xb8 current stack, +0x18 IoControlCode). This handler touches only VM-context register r12 at offsets +0, +0xc0, +0x198 - the VM-context layout documented in prior analysis.

### §33S I.4 [high] Handler cluster shares one 14753-byte pdata function [0xc7788..0xcb129]. Handlers 0x22E007(+0x238), 

**Claim:** Handler cluster shares one 14753-byte pdata function [0xc7788..0xcb129]. Handlers 0x22E007(+0x238), 0x22E00F(+0x2d1b), 0x22E017(+0x373a) are mid-function offsets, not independent functions - they are re-entry labels inside one monolithic virtualized dispatcher. 0x22E01B (+0x268 in [0xcb129..0xcb459]), 0x22E01F (+0x1de in [0xcb459..0xcb753]), 0x22E047 (+0x95), 0x22E04F (+0x72), 0x22E053 (+0xcb), 0x22E05B (+0xf0), and 0x22E063/067/06B (all in [0xcdbd2..0xcecb6]) show the same pattern: handlers are near-start but non-zero offsets into containing pdata functions. 0x22E023 at 0xcc32f and 0x22E04B at 0x576e6 fall in pdata gaps (no runtime function entry).

**Evidence:** pdata_check.py binary-searched the 5602-entry .pdata table (RVA 0x2c46000 size 0x10698); for each handler RVA reported containing [BeginAddress..EndAddress] and offset from BeginAddress. 0x22E007->+0x238 in a 14753-byte block shared with 0x22E00F and 0x22E017. 0x22E023 and 0x22E04B returned NO PDATA.

**Failure scenario (refute path):** If each handler were its own function, pdata lookup would return offset=+0x0 for all. Shared [0xc7788..0xcb129] parent for three consecutive handlers proves intra-function dispatch.

### §33S I.5 [high] A sparse jump table exists at VA 0x14031cb30 (RVA 0x31cb30) inside the big dispatcher. 115 entries (

**Claim:** A sparse jump table exists at VA 0x14031cb30 (RVA 0x31cb30) inside the big dispatcher. 115 entries (0x73), keyed by a post-hash value in range [0x297..0x309]. 44 unique targets, 71 entries default to 0x1400ca0c5 (VM epilog). The table is reached via: (1) 5th function arg loaded from [rsp+0x110], (2) mixed with MurmurHash3 fmix64 constant 0xff51afd7ed558ccd (two 64-bit multiplies, variable-shift by rdx>>60), (3) multiplied by 0xffffc3e4 and XORed with 0x424b, (4) ANDed with WORD fetched from the r8 VIP pointer, (5) range-split via three cmp/jle (0x1b3, 0x296, 0x31a), (6) subtracted 0x297, (7) 'lea rcx,[rip+0x2552f9]; movsxd rax,dword[rcx+rax*4]; add rax,rcx; jmp rax'. This is a VM-internal sparse jump table (VMProtect 3.x handler index), NOT an IoControlCode->handler table - the input is a VM-bytecode word fetched from r8 (VIP), AND-masked against a hash of a VM-stack argument.

**Evidence:** Capstone disasm of 0x1400c7788 prologue + hash + range-split + jump-table lea captured verbatim. Table extracted from 0x14031cb30 with signed int32 displacements; 115 entries, default=0x1400ca0c5 appeared 71 times.

**Failure scenario (refute path):** If this were the real IoControlCode table, the targets would be the 15 known handler VAs. Instead, 0 of the 15 known handler RVAs appear as table targets - all targets fall in 0x1400c7840..0x1400c92bb. The input is fetched from [r8] (VIP), not from IoStack->IoControlCode.

### §33S I.6 [high] Sparse jump table dump (VM dispatch, NOT IoControlCode -> handler): 44 unique targets at keys {0x297

**Claim:** Sparse jump table dump (VM dispatch, NOT IoControlCode -> handler): 44 unique targets at keys {0x297->0x1400c7ed6, 0x299->0x1400c904a, 0x29e->0x1400c8f3b, 0x2a0->0x1400c7dfd, 0x2a7->0x1400c8ec2, 0x2ad->0x1400c8fbc, 0x2b1->0x1400c8ffb, 0x2b2->0x1400c8e67, 0x2b3->0x1400c8484, 0x2b6->0x1400c8d5f, 0x2b7->0x1400c8dc2, 0x2c3->0x1400c90fb, 0x2c6->0x1400c9142, 0x2c7..0x2ca->0x1400c7840 (4-way), 0x2d0->0x1400c9284, 0x2d1->0x1400c91b1, 0x2d2->0x1400c8f6e, 0x2d3->0x1400c8cc1, 0x2d4->0x1400c8b5b, 0x2d5->0x1400c8d42, 0x2d6->0x1400c8bae, 0x2d7->0x1400c928c, 0x2d8->0x1400c8f1e, 0x2d9->0x1400c924a, 0x2da->0x1400c91e6, 0x2db->0x1400c90de, 0x2dc->0x1400c8e01, 0x2dd->0x1400c926e, 0x2de->0x1400c92bb, 0x2e0->0x1400c8b0a, 0x2e1->0x1400c913a, 0x2e2->0x1400c9200, 0x2ea->0x1400c8b1c, 0x2ed->0x1400c8c82, 0x2f2->0x1400c8ed4, 0x2f4->0x1400c8c06, 0x2f6->0x1400c8cf0, 0x300->0x1400c8d9e, 0x302..0x305->0x1400c7bbc (4-way), 0x306->0x1400c8bf9, 0x309->0x1400c8c13}. Default 0x1400ca0c5 at the other 71 keys. The 4-way runs 0x2c7-0x2ca and 0x302-0x305 indicate hash collisions deliberately mapped to the same VM micro-handler.

**Evidence:** extract_jmptable.py dumped 0x73 entries from 0x14031cb30 using signed32 (tgt = table_base + disp32) displacement math. 44 unique VAs + 71 default = 115 total.

**Failure scenario (refute path):** Each table entry is a signed int32 added to table base 0x14031cb30 - standard MSVC switch-table layout. Dump is reproducible from the deterministic PE file.

### §33S I.7 [medium] The function-code namespace shows gaps suggesting ~12 possibly-unregistered or defensively-reserved 

**Claim:** The function-code namespace shows gaps suggesting ~12 possibly-unregistered or defensively-reserved METHOD_NEITHER IOCTL slots: func codes {0x800, 0x802, 0x804, 0x809, 0x80A, 0x80B, 0x80C, 0x80D, 0x80E, 0x80F, 0x815, 0x817} correspond to IOCTLs {0x22E003, 0x22E00B, 0x22E013, 0x22E027, 0x22E02B, 0x22E02F, 0x22E033, 0x22E037, 0x22E03B, 0x22E03F, 0x22E057, 0x22E05F}. Additionally, the pdata table contains 10 more functions in the 0xc7000-0xcf000 handler cluster not accounted for by the 15 knowns: [0xc74b2..0xc7788](726B), [0xcb878..0xcb9a9], [0xcb9a9..0xcbc6e], [0xcbc6e..0xcbe9a], [0xcbe9a..0xcbfea], [0xcc109..0xcc1ed], [0xcc7f2..0xcc923], [0xcc923..0xcca5b], [0xccabd..0xccbff], [0xccbff..0xccdb2], [0xccdb2..0xcce9b], [0xccf09..0xcd09c], [0xcd09c..0xcd16b], [0xcd16c..0xcd1fa], [0xcecb6..0xcef2a], [0xcef2a..0xcefde]. Strong candidates for undocumented IOCTL handlers reachable via other VM dispatch paths.

**Evidence:** ioctl_dispatch.py enumeration of function codes used by the 15 knowns, cross-referenced with the gap set. count_pdata.py enumerated 24 pdata functions in 0xc7000-0xcf000; only 14 map to known handler RVAs via boundaries; the other 10 are candidates.

**Failure scenario (refute path):** The 10 extra pdata functions may alternatively be shared helpers (TLV serializer, buffer validator, VM entry trampolines) rather than IOCTL top-level handlers. Static-only analysis cannot distinguish without tracing the VM-decoded IoControlCode compares in the parent IRP_MJ_DEVICE_CONTROL stub.

### §33S I.8 [high] 0x22E023 at RVA 0xcc32f does not begin on a valid function boundary - it starts in a pdata GAP with 

**Claim:** 0x22E023 at RVA 0xcc32f does not begin on a valid function boundary - it starts in a pdata GAP with bytes '00 00 48 C1 24 18 00' (the '00 00' decodes as 'add [rax], al', junk). The real entry code starts a few bytes later at 0xcc33a: 'mov rax,[r12+0x168]; lea r11,[rdx+0x333d05]; mov edi,[r12+0xe8]; cmp esi,edi; cmove r11,r8; cmove r10,r9; lea rbx,[rdx+0x333d0d]; cmove rbx,r8; mov r10,[r11]; cmovne rax,[rbx]; ...'. The r12-indirect reads (+0x168, +0xe8, +0x150, +0xe0) prove this is a VM-micro-handler reading VM-context, same class as 0x576e6.

**Evidence:** Capstone disasm of 0x1400cc32f shows bytes '00 00 48 C1 24 18 00' which are null-pad + partial instruction. At offset +0xb (0xcc33a) the VM-context pattern resumes.

**Failure scenario (refute path):** If the handler RVA were a real function head, it would start with a valid x64 prologue (push rbp / sub rsp / etc). The '00 00' leading bytes and lack of pdata entry prove the RVA is either an interior dispatch label or a mis-reported offset - the actual VM-handler starts at 0xcc33a and uses the r12 VM-context register class.

### §33S I.9 [high] Driver uses the most permissive access encoding - all 15 use access=3 (0b11 in bits 15..14), which m

**Claim:** Driver uses the most permissive access encoding - all 15 use access=3 (0b11 in bits 15..14), which means both FILE_READ_ACCESS and FILE_WRITE_ACCESS are required on the file handle the user opened. This is stricter than FILE_ANY_ACCESS (0). Combined with METHOD_NEITHER, the game client must open the EAC device with GENERIC_READ|GENERIC_WRITE to send any of these IOCTLs - a userland sanity check on who can send IOCTLs to the driver.

**Evidence:** Access bits in each code: 0x22E007 bits 15..14 = (0xE007>>14)&3 = 3. Same for all 15.

**Failure scenario (refute path):** A caller with only GENERIC_READ would get STATUS_ACCESS_DENIED at IRP build time by the I/O manager, before reaching the driver. This is observable via DeviceIoControl() GetLastError()=5.

### §33S I.10 [medium] The dispatcher input at [rsp+0x110] is the 5th function argument on x64 calling convention (shadow-s

**Claim:** The dispatcher input at [rsp+0x110] is the 5th function argument on x64 calling convention (shadow-space + 32 bytes), NOT the IoControlCode directly. With 8 register pushes (0x40 bytes) + 'sub rsp, 0xa8' (168 bytes), [rsp+0x110] maps back to pre-call [rsp+0x28], i.e. the 5th stack-passed parameter of a function taking (r12=rcx, r15=rdx, r11=r8, rsi=r9, +arg5). This strongly suggests IRP_MJ_DEVICE_CONTROL top-level is an outer function that unpacks the IRP, decrypts/normalises the IoControlCode into a VM-domain key, then tail-calls this inner dispatcher with that normalised key as arg5. The outer function has not been found by static IAT/pattern scans - it is also virtualised.

**Evidence:** Prologue at 0xc7788: push r15,r14,r13,r12,rsi,rdi,rbp,rbx (8 regs=64B) + sub rsp,0xa8 (168B) = 232B offset to original RSP. [rsp+0x110]=[rsp+272] = pre-call [rsp+40] = 5th stack parameter. x64 passes args in rcx,rdx,r8,r9 then [rsp+32], [rsp+40], etc.

**Failure scenario (refute path):** Alternative: [rsp+0x110] could be a local spill slot written earlier by the OUTER function (via rsp-relative write before CALL). Without symbolic execution of the caller we cannot be 100% sure it's a parameter versus a spill. The function-argument reading is however the simpler explanation given it is read, never written, and used immediately as the hash seed.

---

## §29S Full 103-Class Handler-Exit Taxonomy — Raw Findings

**6 raw findings from the deep-dive agent.**

### §29S F.1 [high] Exact 26-byte VMP handler-exit trampoline [48 8D A4 24 40 FE FF FF | E8 rel32 | 48 83 E4 F0 | 48 83 

**Claim:** Exact 26-byte VMP handler-exit trampoline [48 8D A4 24 40 FE FF FF | E8 rel32 | 48 83 E4 F0 | 48 83 EC 08 | E9 rel32] matches exactly 2865 sites in driver.sys. All hits in the unnamed 42.7 MB R-X section at VA 0x14038d000-0x142c46000 (section #8, VSize=0x28B0000, ROff=0x33A200). Zero hits in .text. The inner E8 always targets context-save 0x14038d2b0. Confirms prior '2865 trampolines' count byte-exactly.

**Evidence:** pefile regex scan across all R-X sections: 2865 matches, all in section #8. Section layout printed by scan_exits_all_sections.py: .text(VA=0x140001000,VSize=0x27B9A4) has 0 hits; unnamed[2](VA=0x140385000,VSize=0x7C00) 0 hits; unnamed[3](VA=0x14038d000,VSize=0x28B0000) 2865 hits. Artifacts at C:/Users/user/Downloads/eac/extract/driver_exit_sigs_v6.json.

**Failure scenario (refute path):** A different driver build would report a different count. Refutable by rerunning scan_exits_all_sections.py.

### §29S F.2 [high] Clean multi-offset backward disassembly (shift in [5..80] bytes before lea, keep longest insn stream

**Claim:** Clean multi-offset backward disassembly (shift in [5..80] bytes before lea, keep longest insn stream ending exactly at off_lea) extracts the 6 handler-body instructions immediately preceding the pattern's lea for all 2865 hits and clusters them into 77 unique MN-only classes and 96 FULL-operand classes. The prior '103' count is NOT reproducible with best-alignment-wins heuristic; 103 is likely a backward-align artifact (same handler produced 2+ MN tails depending on starting byte).

**Evidence:** scan_exits_v6.py: records=2865, unique_mn=77, unique_full=96. Top-3 MN match prior top-3 within 0-8%: #1 'jmp jmp mov call lea call' 1482 (vs prior 1258), #2 'sub jmp mov call lea call' 643 (vs 597), #3 'mov jmp mov call lea call' 269 (vs 232).

**Failure scenario (refute path):** If 103 is correct, 26 additional MN sigs must exist that my alignment collapses to duplicates. Refutable by exhibiting a hit whose body disassembles into two distinct legitimate 6-tails depending on alignment, both consistent with surrounding handler flow.

### §29S F.3 [medium] FULL 77-row MN-exit-signature long-tail table with VM-op inference. Rows 1-20 cover 94.1% of 2865 ha

**Claim:** FULL 77-row MN-exit-signature long-tail table with VM-op inference. Rows 1-20 cover 94.1% of 2865 handlers. Rows 21-77 are 171 instances across 57 rare/singleton classes; 25 of those are provably backward-disasm alignment noise (contain in/int/int3/cli/std/wrmsr/invlpg/movsb in semantically implausible contexts), leaving ~52 real semantic classes covering 97.4% of traffic.

**Evidence:** Rank | count | pct | mn_sig | example_va | inferred_op | conf -- 1|1482|51.73%|jmp jmp mov call lea call|0x14038d8d9|ADD/generic-arith hot-path|medium; 2|643|22.44%|sub jmp mov call lea call|0x14038d6b2|PUSH_REG64/PUSH_IMM|high; 3|269|9.39%|mov jmp mov call lea call|0x14038d8a6|POP_REG/MOV-to-VREG|medium; 4|62|2.16%|call movabs mov and sub jmp|0x1403906a5|VMCALL glue (native-call + keychain)|medium; 5|58|2.02%|lea ret mov call lea call|0x140393738|JCC (lea+ret target select)|high; 6|47|1.64%|movabs mov and sub jmp jmp|0x140393ab9|VMRET/indirect VMJMP|medium; 7|29|1.01%|mov and sub jmp jmp jmp|0x14038d582|VMJMP direct (keychain+chain)|high; 8|29|1.01%|ret jmp mov call lea call|0x1403993de|JCC-variant/VMRET|medium; 9|22|0.77%|jmp jmp jmp jmp jmp jmp|0x140395c48|multi-jmp spliced trampoline|medium; 10|20|0.70%|call lea call and sub jmp|0x1403979b1|VMCALL native glue|medium; 11|18|0.63%|and sub jmp jmp jmp jmp|0x1403c3c39|unclassified polymorphic|low; 12|15|0.52%|add add in mov jmp jmp|0x14038e64b|DISASM-ARTIFACT (0xE5 byte)|low; 13|14|0.49%|test add add in mov jmp|0x1403a8668|disasm noise|low; 14|14|0.49%|int jmp mov call lea call|0x1403ac978|DISASM-ARTIFACT (0xCD)|low; 15|9|0.31%|add in mov jmp jmp jmp|0x140397fa6|DISASM-ARTIFACT|low; 16|9|0.31%|sub jmp jmp jmp jmp jmp|0x1403985a4|PUSH+multi-jmp chain|medium; 17|9|0.31%|lea call and sub jmp jmp|0x140398fee|LEA+VMCALL|low; 18|8|0.28%|add in mov call lea call|0x140391e02|DISASM-ARTIFACT|low; 19|8|0.28%|jmp jmp mov call lea ret|0x14039a763|ret-tail variant|low; 20|7|0.24%|pause jmp mov call lea call|0x14038ec1d|CPU_RELAX/PAUSE|medium; 21|7|0.24%|movsb and add add push and|0x14043fbe2|DISASM-ARTIFACT (0xA4)|low; 22|5|0.17%|sub jmp lea mov jmp jmp|0x1403919c0|unclassified|low; 23|5|0.17%|call and sub jmp jmp jmp|0x140395751|VMCALL|medium; 24|5|0.17%|mov jmp jmp jmp jmp jmp|0x1403aa399|MOV+jmp chain|medium; 25|5|0.17%|and sub jmp lea mov jmp|0x1403eddeb|unclassified|low; 26|3|0.10%|mov call lea ret jmp jmp|0x140392e65|JCC-variant|medium; 27|3|0.10%|mov mov pushfq pop mov jmp|0x14039c097|PUSHFQ (RFLAGS mat)|high; 28|3|0.10%|jmp lea call and sub jmp|0x1403ab798|LEA+VMCALL variant|low; 29|3|0.10%|jmp mov call lea ret jmp|0x140426b63|JCC-variant|medium; 30|2|0.07%|cli jmp mov call lea call|0x1403912e0|DISASM-ARTIFACT (0xFA)|low; 31|2|0.07%|in mov jmp jmp jmp jmp|0x140391a2f|DISASM-ARTIFACT|low; 32|2|0.07%|and add add in mov jmp|0x1403a831d|DISASM-ARTIFACT|low; 33|2|0.07%|jmp mov jmp jmp jmp jmp|0x1403d5e4f|jmp-chain variant|medium; 34|2|0.07%|pop mov jmp jmp jmp jmp|0x1403e4647|POP_REG|medium; 35|2|0.07%|jmp lea mov jmp jmp jmp|0x14044f32b|LEA-based|low; 36|1|0.03%|movups ret mov call lea call|0x14038d4cf|PUSH/POP_XMM (SSE128)|medium; 37|1|0.03%|lock inc pushfq pop mov jmp jmp|0x14038dc83|LOCK INC + PUSHFQ|high; 38|1|0.03%|mov pushfq pop mov jmp jmp|0x140398ec7|PUSHFQ|high; 39|1|0.03%|xor in mov call lea call|0x14039aa91|XOR (I/O byte is noise)|medium; 40|1|0.03%|in movabs mov call lea call|0x1403a38a0|DISASM-ARTIFACT|low; 41|1|0.03%|and sar mov call lea call|0x1403adf99|SAR (arith shift right)|medium; 42|1|0.03%|jmp mov mov mov jmp jmp|0x1403af3e6|MOV cluster + jmp|low; 43|1|0.03%|lea mov jmp jmp jmp jmp|0x1403b46d8|LEA addr-compute|low; 44|1|0.03%|int3 jmp mov call lea call|0x1403ba416|DISASM-ARTIFACT (0xCC)|low; 45|1|0.03%|invlpg jmp mov call lea call|0x1403c0aeb|DISASM-ARTIFACT (priv insn)|low; 46|1|0.03%|mov int jmp jmp jmp jmp|0x1403c3191|DISASM-ARTIFACT|low; 47|1|0.03%|pushfq pop mov jmp jmp jmp|0x1403cbaf4|PUSHFQ|high; 48|1|0.03%|xor mov mov jmp mov jmp|0x1403cd3c7|XOR|medium; 49|1|0.03%|mov jmp mov mov mov jmp|0x1403de415|MOV-to-ctx (POP family)|medium; 50|1|0.03%|sbb std add call lea call|0x1403ffad1|SBB (std is 0xFD noise)|low; 51|1|0.03%|lock or jmp mov call lea call|0x140406104|LOCK OR (INTERLOCKED_OR)|medium; 52|1|0.03%|jmp mov call lea jmp jmp|0x140407fe6|unclassified|low; 53|1|0.03%|movups jmp mov call lea call|0x14040faab|PUSH/POP_XMM|medium; 54|1|0.03%|in or add call lea call|0x140416b6c|DISASM-ARTIFACT|low; 55|1|0.03%|sub jmp mov call lea ret|0x140416e5c|PUSH-family ret-tail|low; 56|1|0.03%|mov xor mov jmp mov jmp|0x14041e060|XOR|medium; 57|1|0.03%|sub jmp mov call lea jmp|0x14042114d|PUSH-family variant|low; 58|1|0.03%|pop push add call lea call|0x140425e84|POP+PUSH+ADD (stack-arith)|medium; 59|1|0.03%|cmpxchg mov pushfq pop mov jmp|0x140427b44|CMPXCHG (atomic cmp-xchg)|high; 60|1|0.03%|movsb and add add jmp jmp|0x1404290ea|DISASM-ARTIFACT (0xA4)|low; 61|1|0.03%|add jmp mov call lea call|0x14042a23f|ADD variant|medium; 62|1|0.03%|ret jmp jmp jmp jmp jmp|0x14042e67a|VMRET/JCC-variant|medium; 63|1|0.03%|mov mov mov xchg mov jmp|0x140441c32|XCHG (atomic exchange)|medium; 64|1|0.03%|sub jmp mov mov int jmp|0x14044b6c4|DISASM-ARTIFACT|low; 65|1|0.03%|add movabs mov mov mov jmp|0x14044dd5d|ADD + LOAD_CONST(movabs)|medium; 66|1|0.03%|lea jmp mov call lea call|0x14045d6ef|LEA addr-compute|low; 67|1|0.03%|in jmp mov call lea call|0x14045d936|DISASM-ARTIFACT|low; 68|1|0.03%|add mov mov jmp mov jmp|0x140462c5d|ADD+MOV cluster|medium; 69|1|0.03%|mov jmp mov pause jmp jmp|0x14047801a|CPU_RELAX/PAUSE|medium; 70|1|0.03%|movsxd xor mov call lea call|0x1404808b2|MOVSXD+XOR|medium; 71|1|0.03%|mov mov int jmp jmp jmp|0x1404890eb|DISASM-ARTIFACT|low; 72|1|0.03%|wrmsr jmp mov call lea call|0x140490c3c|DISASM-ARTIFACT (0F 30)|low; 73|1|0.03%|mov test add call lea call|0x140491f37|TEST+ADD (flag compute)|low; 74|1|0.03%|and lea call and sub jmp|0x140492959|AND+VMCALL|low; 75|1|0.03%|mov pop add call lea call|0x140493cf2|POP+ADD|medium; 76|1|0.03%|ret jmp mov call lea jmp|0x140499fa3|JCC-variant|medium; 77|1|0.03%|test imul mov call lea call|0x14049a268|IMUL (signed multiply)|medium. Full annotated JSON at C:/Users/user/Downloads/eac/extract/driver_exit_sigs_v6_annotated.json.

**Failure scenario (refute path):** Each VM-op inference is a plausibility assignment, not a devirt-confirmed semantic. To falsify a given row, disassemble forward from the handler prologue at the example_va and check whether the body matches the inference. Rows labeled DISASM-ARTIFACT are refutable if the body legitimately contains the exotic insn (verify by checking that bytes preceding my aligned start point do not form a valid instruction that consumes them).

### §29S F.4 [medium] Of the 77 MN classes, 25 contain priv/IO/string opcodes (in/int/int3/cli/std/wrmsr/invlpg/movsb) sem

**Claim:** Of the 77 MN classes, 25 contain priv/IO/string opcodes (in/int/int3/cli/std/wrmsr/invlpg/movsb) semantically implausible inside VMP arith handlers. These account for 73/2865 (2.55%). Removing them: 52 real semantic classes covering 97.4% of 2865. Thus the 'true' semantic diversity of the VM arith opcode set is ~52, not 103.

**Evidence:** Classes #12,13,14,15,18,21,30,31,32,40,44,45,46,50,54,60,64,67,71,72 plus singletons = 25 classes summing 73 instances. All contain opcodes whose x86 semantics (ring-0 priv, port I/O, TLB flush, stop-direction-flag) are inconsistent with a VMP arithmetic handler body that lives inline before a stack-swap trampoline.

**Failure scenario (refute path):** If driver legitimately virtualizes CR/MSR reads via WRMSR/INVLPG handlers, those labels are wrong. Refutable by forward-trace from the preceding real instruction at those example_vas to confirm the byte is reached as the start of an instruction.

### §29S F.5 [high] FULL-operand clustering (keeping register allocation, normalizing only addresses to REL/IMM) yields 

**Claim:** FULL-operand clustering (keeping register allocation, normalizing only addresses to REL/IMM) yields 96 classes. The extra 19 beyond MN=77 reflect register-specialization in handler-body tails (e.g., `mov qword ptr [r12], rax` vs `mov qword ptr [r12+IMM], rdi` share MN but differ in operands). Consistent with VMP 3.x emitting width/register-templated handler duplicates.

**Evidence:** driver_exit_sigs_v6.json: unique_full=96 vs unique_mn=77. Top FULL rows show reg specialization: #1 `mov rsp, r12 | call REL | ...` 2425 inst vs variants `mov esp, esp | ...` 19 inst, `mov rax, qword ptr [r12] | mov cr8, rax | ...` 1 inst.

**Failure scenario (refute path):** If prior 103 used operand-clustering with a different normalization, 96 could grow to 103 at an intermediate granularity. But scan_exits_v4.py tested 4 norm levels and none hit 103 exactly (saw 22, 28, 32, 44, 77, 96, 241).

### §29S F.6 [high] Artifacts preserved for reproducibility at: C:/Users/user/Downloads/eac/extract/driver_exit_sigs_v6

**Claim:** Artifacts preserved for reproducibility at: C:/Users/user/Downloads/eac/extract/driver_exit_sigs_v6.json (77 MN table + 96 FULL table), driver_exit_sigs_v6_annotated.json (77 rows with VM-op inference), and scripts scan_exits_all_sections.py, scan_exits_v4.py, scan_exits_v5.py, scan_exits_v6.py.

**Evidence:** All files written to C:/Users/user/Downloads/eac/extract/. v6.py (the authoritative scan) uses longest-valid-stream-ending-at-off_lea alignment heuristic; runs ~3 min on driver.sys.

**Failure scenario (refute path):** Files missing on disk — rerun scan_exits_v6.py to regenerate.

---
