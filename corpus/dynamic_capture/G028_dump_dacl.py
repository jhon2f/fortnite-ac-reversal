# G028 — Dump security descriptor on \Device\EasyAntiCheat_EOS while the EAC
# kernel driver is live.
#
# Opens the device with the minimum rights needed to read its security info
# (READ_CONTROL for DACL/OWNER/GROUP; falls back to 0-access since on Windows
# a 0-access open to a device whose DACL grants READ_CONTROL to Everyone will
# still succeed for the query call), then:
#   1. GetKernelObjectSecurity(OWNER|GROUP|DACL|LABEL)
#   2. Converts to SDDL via ConvertSecurityDescriptorToStringSecurityDescriptorW
#   3. Parses the SDDL and resolves every SID in it via LookupAccountSidW
#   4. Emits both a raw dump and a human-readable JSON report
#
# Read-only. Issues no IOCTLs, performs no writes, mutates no state. Driver
# only gets an IRP_MJ_CREATE + IRP_MJ_CLOSE on the device object, which is
# indistinguishable from what ProcessExplorer / WinObj / Sysinternals-Handle
# do when they enumerate device DACLs.
#
# Run elevated. Game (or EAC launcher) must be running so the driver object
# exists. The wrapper (G028_wait_and_capture.ps1) handles both.
#
# Output:
#   <out>\G028_dacl_<yyyymmdd_HHMMSS>.json   structured report
#   <out>\G028_dacl_<yyyymmdd_HHMMSS>.txt    plain-text summary
#   <out>\G028_dacl_<yyyymmdd_HHMMSS>.bin    raw self-relative SD bytes
#
# Target: Windows 11 x64, CPython 3.x. Pure ctypes — no third-party deps.

import ctypes
import ctypes.wintypes as w
import datetime
import json
import os
import re
import sys

# ---- Win32 bindings ----------------------------------------------------------

k32 = ctypes.WinDLL("kernel32", use_last_error=True)
adv = ctypes.WinDLL("advapi32", use_last_error=True)

INVALID_HANDLE_VALUE = ctypes.c_void_p(-1).value

GENERIC_READ       = 0x80000000
READ_CONTROL       = 0x00020000
ACCESS_SYSTEM_SEC  = 0x01000000
OPEN_EXISTING      = 3
FILE_SHARE_RW      = 0x3  # READ|WRITE

OWNER_SECURITY_INFORMATION = 0x1
GROUP_SECURITY_INFORMATION = 0x2
DACL_SECURITY_INFORMATION  = 0x4
SACL_SECURITY_INFORMATION  = 0x8
LABEL_SECURITY_INFORMATION = 0x10

SDDL_REVISION_1 = 1

k32.CreateFileW.restype  = w.HANDLE
k32.CreateFileW.argtypes = [w.LPCWSTR, w.DWORD, w.DWORD, ctypes.c_void_p,
                            w.DWORD, w.DWORD, w.HANDLE]
k32.CloseHandle.restype  = w.BOOL
k32.CloseHandle.argtypes = [w.HANDLE]
k32.LocalFree.restype    = w.HANDLE
k32.LocalFree.argtypes   = [w.HANDLE]
k32.FormatMessageW.restype = w.DWORD
k32.FormatMessageW.argtypes = [w.DWORD, ctypes.c_void_p, w.DWORD, w.DWORD,
                               w.LPWSTR, w.DWORD, ctypes.c_void_p]

adv.GetKernelObjectSecurity.restype  = w.BOOL
adv.GetKernelObjectSecurity.argtypes = [w.HANDLE, w.DWORD, ctypes.c_void_p,
                                        w.DWORD, ctypes.POINTER(w.DWORD)]
adv.ConvertSecurityDescriptorToStringSecurityDescriptorW.restype = w.BOOL
adv.ConvertSecurityDescriptorToStringSecurityDescriptorW.argtypes = [
    ctypes.c_void_p, w.DWORD, w.DWORD, ctypes.POINTER(w.LPWSTR),
    ctypes.POINTER(w.ULONG),
]
adv.ConvertStringSidToSidW.restype  = w.BOOL
adv.ConvertStringSidToSidW.argtypes = [w.LPCWSTR, ctypes.POINTER(ctypes.c_void_p)]
adv.LookupAccountSidW.restype  = w.BOOL
adv.LookupAccountSidW.argtypes = [w.LPCWSTR, ctypes.c_void_p, w.LPWSTR,
                                  ctypes.POINTER(w.DWORD), w.LPWSTR,
                                  ctypes.POINTER(w.DWORD), ctypes.POINTER(w.DWORD)]
adv.GetSecurityDescriptorControl.restype  = w.BOOL
adv.GetSecurityDescriptorControl.argtypes = [ctypes.c_void_p,
                                             ctypes.POINTER(ctypes.c_uint16),
                                             ctypes.POINTER(w.DWORD)]

# ---- helpers -----------------------------------------------------------------

def win_err(code=None):
    if code is None:
        code = ctypes.get_last_error()
    buf = ctypes.create_unicode_buffer(512)
    FORMAT_MESSAGE_FROM_SYSTEM = 0x1000
    FORMAT_MESSAGE_IGNORE_INSERTS = 0x200
    n = k32.FormatMessageW(
        FORMAT_MESSAGE_FROM_SYSTEM | FORMAT_MESSAGE_IGNORE_INSERTS,
        None, code, 0, buf, len(buf), None,
    )
    msg = buf.value.strip() if n else ""
    return f"err={code} ({msg})" if msg else f"err={code}"


# Well-known SIDs we expect in the EAC driver DACL. Expands when the resolver
# can't reach a DC / local DB (e.g., service SIDs that are not registered).
WELL_KNOWN = {
    "S-1-1-0":        ("Everyone", "WellKnownGroup"),
    "S-1-5-7":        ("NT AUTHORITY\\ANONYMOUS LOGON", "User"),
    "S-1-5-11":       ("NT AUTHORITY\\Authenticated Users", "WellKnownGroup"),
    "S-1-5-18":       ("NT AUTHORITY\\SYSTEM", "User"),
    "S-1-5-19":       ("NT AUTHORITY\\LOCAL SERVICE", "User"),
    "S-1-5-20":       ("NT AUTHORITY\\NETWORK SERVICE", "User"),
    "S-1-5-32-544":   ("BUILTIN\\Administrators", "Alias"),
    "S-1-5-32-545":   ("BUILTIN\\Users", "Alias"),
    "S-1-5-32-547":   ("BUILTIN\\Power Users", "Alias"),
    "S-1-5-32-559":   ("BUILTIN\\Performance Log Users", "Alias"),
    "S-1-5-33":       ("NT AUTHORITY\\WRITE RESTRICTED", "WellKnownGroup"),
    "S-1-5-80-0":     ("NT SERVICE\\ALL SERVICES", "WellKnownGroup"),
    "S-1-5-83-0":     ("NT VIRTUAL MACHINE\\Virtual Machines", "WellKnownGroup"),
    # Mandatory label levels (ML:...)
    "S-1-16-0":       ("Untrusted Mandatory Level", "Label"),
    "S-1-16-4096":    ("Low Mandatory Level", "Label"),
    "S-1-16-8192":    ("Medium Mandatory Level", "Label"),
    "S-1-16-8448":    ("Medium Plus Mandatory Level", "Label"),
    "S-1-16-12288":   ("High Mandatory Level", "Label"),
    "S-1-16-16384":   ("System Mandatory Level", "Label"),
    "S-1-16-20480":   ("Protected Process Mandatory Level", "Label"),
    "S-1-16-28672":   ("Secure Process Mandatory Level", "Label"),
}

# SDDL short-form aliases we expect — maps the two-letter token to the SID
# the SDDL language resolves it to, so we can annotate the parsed ACE table.
# Source: MS-DTYP §2.4.2.4 (Security Descriptor Definition Language) and
# sddl.h in the Windows SDK.
SDDL_SID_ALIASES = {
    "AN": "S-1-5-7",    "AO": "S-1-5-32-548", "AU": "S-1-5-11",
    "BA": "S-1-5-32-544","BG": "S-1-5-32-546","BO": "S-1-5-32-551",
    "BU": "S-1-5-32-545","CA": None,          "CG": "S-1-3-1",
    "CO": "S-1-3-0",    "DA": None,           "DC": None,
    "DD": None,         "DG": None,           "DU": None,
    "EA": None,         "ED": "S-1-5-9",     "IU": "S-1-5-4",
    "LA": None,         "LG": None,           "LS": "S-1-5-19",
    "NO": "S-1-5-32-556","NS": "S-1-5-20",   "NU": "S-1-5-2",
    "PA": None,         "PO": "S-1-5-32-550","PS": "S-1-5-10",
    "PU": "S-1-5-32-547","RC": "S-1-5-12",   "RD": "S-1-5-32-555",
    "RE": "S-1-5-32-552","RO": None,         "RS": None,
    "RU": "S-1-5-32-554","SA": None,         "SI": "S-1-16-16384",
    "SO": "S-1-5-32-549","SU": "S-1-5-6",    "SY": "S-1-5-18",
    "WD": "S-1-1-0",    "LW": "S-1-16-4096","ME": "S-1-16-8192",
    "MP": "S-1-16-8448","HI": "S-1-16-12288","SI_": "S-1-16-16384",
    "AC": "S-1-15-2-1",
}

# SDDL short-form aliases for ACE rights — expand the GA/GW/… letter runs.
SDDL_RIGHTS = {
    # Generic
    "GA": ("GENERIC_ALL",         0x10000000),
    "GR": ("GENERIC_READ",        0x80000000),
    "GW": ("GENERIC_WRITE",       0x40000000),
    "GX": ("GENERIC_EXECUTE",     0x20000000),
    # Standard
    "RC": ("READ_CONTROL",        0x00020000),
    "SD": ("DELETE",              0x00010000),
    "WD": ("WRITE_DAC",           0x00040000),
    "WO": ("WRITE_OWNER",         0x00080000),
    # File / Object
    "RP": ("READ_PROPERTY",       0x00000010),
    "WP": ("WRITE_PROPERTY",      0x00000020),
    "CC": ("CREATE_CHILD",        0x00000001),
    "DC": ("DELETE_CHILD",        0x00000002),
    "LC": ("LIST_CHILDREN",       0x00000004),
    "SW": ("SELF_WRITE",          0x00000008),
    "LO": ("LIST_OBJECT",         0x00000080),
    "DT": ("DELETE_TREE",         0x00000040),
    "CR": ("CONTROL_ACCESS",      0x00000100),
    # File-specific (same bits as directory-service when the object is a file)
    "FA": ("FILE_ALL_ACCESS",     0x001F01FF),
    "FR": ("FILE_GENERIC_READ",   0x00120089),
    "FW": ("FILE_GENERIC_WRITE",  0x00120116),
    "FX": ("FILE_GENERIC_EXECUTE",0x001200A0),
    # Key (registry)
    "KA": ("KEY_ALL_ACCESS",      0x000F003F),
    "KR": ("KEY_READ",            0x00020019),
    "KW": ("KEY_WRITE",           0x00020006),
    "KX": ("KEY_EXECUTE",         0x00020019),
    # Mandatory label
    "NR": ("NO_READ_UP",          0x00000002),
    "NW": ("NO_WRITE_UP",         0x00000001),
    "NX": ("NO_EXECUTE_UP",       0x00000004),
}

ACE_TYPES = {
    "A":  "ACCESS_ALLOWED",
    "D":  "ACCESS_DENIED",
    "OA": "ACCESS_ALLOWED_OBJECT",
    "OD": "ACCESS_DENIED_OBJECT",
    "AU": "SYSTEM_AUDIT",
    "AL": "SYSTEM_ALARM",
    "OU": "SYSTEM_AUDIT_OBJECT",
    "OL": "SYSTEM_ALARM_OBJECT",
    "ML": "SYSTEM_MANDATORY_LABEL",
    "XA": "ACCESS_ALLOWED_CALLBACK",
    "XD": "ACCESS_DENIED_CALLBACK",
    "ZA": "SYSTEM_AUDIT_CALLBACK",
    "SP": "SYSTEM_SCOPED_POLICY_ID",
}

ACE_FLAGS = {
    "CI": "CONTAINER_INHERIT",
    "OI": "OBJECT_INHERIT",
    "NP": "NO_PROPAGATE_INHERIT",
    "IO": "INHERIT_ONLY",
    "ID": "INHERITED",
    "SA": "SUCCESSFUL_ACCESS",
    "FA": "FAILED_ACCESS",
    "CR": "CRITICAL",
    "TP": "TRUST_PROTECTED_FILTER",
}

SD_CONTROL_FLAGS = [
    (0x0001, "OWNER_DEFAULTED"),
    (0x0002, "GROUP_DEFAULTED"),
    (0x0004, "DACL_PRESENT"),
    (0x0008, "DACL_DEFAULTED"),
    (0x0010, "SACL_PRESENT"),
    (0x0020, "SACL_DEFAULTED"),
    (0x0100, "DACL_AUTO_INHERIT_REQ"),
    (0x0200, "SACL_AUTO_INHERIT_REQ"),
    (0x0400, "DACL_AUTO_INHERITED"),
    (0x0800, "SACL_AUTO_INHERITED"),
    (0x1000, "DACL_PROTECTED"),
    (0x2000, "SACL_PROTECTED"),
    (0x4000, "RM_CONTROL_VALID"),
    (0x8000, "SELF_RELATIVE"),
]


def expand_sddl_rights(token: str):
    """Walk a run of 2-char SDDL rights letters, return [(name, mask), ...]."""
    out = []
    i = 0
    # Numeric mask form (e.g., 0x1F01FF) comes through as "0x…"; keep as-is.
    if token.startswith("0x") or token.startswith("0X"):
        try:
            v = int(token, 16)
        except ValueError:
            return [("RAW_" + token, 0)]
        return [(f"MASK_0x{v:X}", v)]
    while i < len(token):
        key = token[i:i + 2]
        if key in SDDL_RIGHTS:
            out.append(SDDL_RIGHTS[key])
            i += 2
        else:
            out.append(("UNKNOWN_" + key, 0))
            i += 2
    return out


def resolve_sddl_token_to_sid(tok: str) -> str:
    """Return the full S-1-... string for a SDDL ACE SID field."""
    if tok.startswith("S-"):
        return tok
    return SDDL_SID_ALIASES.get(tok) or tok


def lookup_sid(sid_str: str):
    """LookupAccountSidW on a textual SID. Returns (domain\\name, use) or None."""
    if sid_str in WELL_KNOWN:
        return WELL_KNOWN[sid_str]
    psid = ctypes.c_void_p()
    if not adv.ConvertStringSidToSidW(sid_str, ctypes.byref(psid)):
        return None
    try:
        name_cch = w.DWORD(256)
        dom_cch  = w.DWORD(256)
        name_buf = ctypes.create_unicode_buffer(256)
        dom_buf  = ctypes.create_unicode_buffer(256)
        use = w.DWORD(0)
        ok = adv.LookupAccountSidW(None, psid, name_buf, ctypes.byref(name_cch),
                                   dom_buf, ctypes.byref(dom_cch), ctypes.byref(use))
        if not ok:
            return None
        full = f"{dom_buf.value}\\{name_buf.value}" if dom_buf.value else name_buf.value
        use_map = {1: "User", 2: "Group", 3: "Domain", 4: "Alias",
                   5: "WellKnownGroup", 6: "DeletedAccount", 7: "Invalid",
                   8: "Unknown", 9: "Computer", 10: "Label"}
        return (full, use_map.get(use.value, f"Use_{use.value}"))
    finally:
        k32.LocalFree(psid)


# SDDL grammar for one ACE: (type;flags;rights;object_guid;inherit_guid;sid)
ACE_RE = re.compile(r"\(([^)]*)\)")


def parse_sddl(sddl: str):
    """Decompose a self-relative SDDL string into owner/group/dacl/sacl/label."""
    out = {"sddl": sddl, "owner": None, "group": None,
           "dacl": {"flags": "", "aces": []},
           "sacl": {"flags": "", "aces": []},
           "label": None}
    # Owner: O:<sid>   Group: G:<sid>   DACL: D:<flags>(ACE)(ACE)…
    def section(prefix):
        m = re.search(rf"(?:^|[^A-Za-z]){re.escape(prefix)}:([^OGDSML:]+(?=$|[OGDSML]:))?",
                      sddl)
        if not m:
            m = re.search(rf"(?:^|[^A-Za-z]){re.escape(prefix)}:(.*)$", sddl)
        return m.group(1) if m else None

    # Hand-split — the regex above over-approximates. Walk tokens cleanly.
    sections = {}
    cur = None
    buf = []
    i = 0
    while i < len(sddl):
        if sddl[i] in "OGDSM" and i + 1 < len(sddl) and sddl[i + 1] == ":":
            if cur is not None:
                sections[cur] = "".join(buf)
            cur = sddl[i]
            buf = []
            i += 2
            continue
        buf.append(sddl[i])
        i += 1
    if cur is not None:
        sections[cur] = "".join(buf)

    # Owner / Group — bare SID or SDDL alias.
    if "O" in sections:
        sid = resolve_sddl_token_to_sid(sections["O"].strip())
        out["owner"] = {"sddl": sections["O"].strip(), "sid": sid,
                        "account": lookup_sid(sid)}
    if "G" in sections:
        sid = resolve_sddl_token_to_sid(sections["G"].strip())
        out["group"] = {"sddl": sections["G"].strip(), "sid": sid,
                        "account": lookup_sid(sid)}

    def parse_acl(text, into):
        # DACL/SACL/label: optional flags prefix (P, AR, AI, NO_ACCESS_CONTROL…)
        # then (ace)(ace)…
        first_paren = text.find("(")
        if first_paren == -1:
            into["flags"] = text.strip()
            return
        into["flags"] = text[:first_paren].strip()
        for m in ACE_RE.finditer(text):
            parts = m.group(1).split(";")
            # Pad to 6 fields — SDDL ACE always has exactly 6 semicolon fields.
            while len(parts) < 6:
                parts.append("")
            ace_type, ace_flags, rights, obj_guid, inh_guid, sid_tok = parts[:6]
            sid = resolve_sddl_token_to_sid(sid_tok.strip())
            into["aces"].append({
                "raw":          m.group(0),
                "type":         ACE_TYPES.get(ace_type, ace_type),
                "type_short":   ace_type,
                "flags":        [ACE_FLAGS.get(ace_flags[j:j+2], ace_flags[j:j+2])
                                 for j in range(0, len(ace_flags), 2)
                                 if ace_flags[j:j+2]],
                "flags_short":  ace_flags,
                "rights":       [{"name": n, "mask": hex(m_)}
                                 for n, m_ in expand_sddl_rights(rights)],
                "rights_short": rights,
                "object_guid":  obj_guid or None,
                "inherit_guid": inh_guid or None,
                "sid":          sid,
                "sid_sddl":     sid_tok.strip(),
                "account":      lookup_sid(sid),
            })

    if "D" in sections:
        parse_acl(sections["D"], out["dacl"])
    if "S" in sections:
        parse_acl(sections["S"], out["sacl"])
    if "M" in sections:
        out["label"] = {}
        parse_acl(sections["M"], out["label"])

    return out


# ---- device probing ----------------------------------------------------------

DEVICE_PATHS = [
    r"\\.\EasyAntiCheat_EOS",                    # user-mode symlink
    r"\\?\GLOBALROOT\Device\EasyAntiCheat_EOS",  # direct NT device
]

# Access right combinations to probe, in increasing privilege. 0 covers the
# case where the DACL grants READ_CONTROL to Everyone — a 0-access open plus
# GetKernelObjectSecurity returns the DACL anyway, because the QueryObject
# path checks effective access against the SD's READ_CONTROL bit, not the
# handle access mask. Then we escalate to READ_CONTROL, then READ_CONTROL +
# ACCESS_SYSTEM_SECURITY (needed to retrieve the SACL / mandatory label).
ACCESS_PROBES = [
    (0,                                 "0"),
    (READ_CONTROL,                      "READ_CONTROL"),
    (READ_CONTROL | ACCESS_SYSTEM_SEC,  "READ_CONTROL|ACCESS_SYSTEM_SECURITY"),
]


def dump_one_handle(h, info_flags):
    """GetKernelObjectSecurity(h, info_flags). Grows buffer if short."""
    size = 4096
    while size <= 65536:
        buf = (ctypes.c_ubyte * size)()
        needed = w.DWORD(0)
        ok = adv.GetKernelObjectSecurity(h, info_flags, buf, size,
                                         ctypes.byref(needed))
        if ok:
            return bytes(buf[:needed.value]) if needed.value else bytes(buf)
        err = ctypes.get_last_error()
        if err == 122 and needed.value > size:  # ERROR_INSUFFICIENT_BUFFER
            size = needed.value
            continue
        return (None, err)
    return (None, 122)


def sd_to_sddl(sd_bytes, info_flags):
    """Self-relative SD bytes → SDDL string. Returns (sddl, err)."""
    sd_buf = (ctypes.c_ubyte * len(sd_bytes))(*sd_bytes)
    out = w.LPWSTR()
    slen = w.ULONG()
    ok = adv.ConvertSecurityDescriptorToStringSecurityDescriptorW(
        ctypes.cast(sd_buf, ctypes.c_void_p), SDDL_REVISION_1, info_flags,
        ctypes.byref(out), ctypes.byref(slen))
    if not ok:
        return (None, ctypes.get_last_error())
    try:
        return (out.value, 0)
    finally:
        k32.LocalFree(out)


def read_sd_control(sd_bytes):
    sd_buf = (ctypes.c_ubyte * len(sd_bytes))(*sd_bytes)
    ctrl = ctypes.c_uint16(0)
    rev  = w.DWORD(0)
    ok = adv.GetSecurityDescriptorControl(ctypes.cast(sd_buf, ctypes.c_void_p),
                                          ctypes.byref(ctrl), ctypes.byref(rev))
    if not ok:
        return None
    flags = [name for bit, name in SD_CONTROL_FLAGS if ctrl.value & bit]
    return {"revision": rev.value, "control_raw": ctrl.value, "flags": flags}


def probe_device(path):
    """Try every access mask against `path`. Return the richest SD we got."""
    attempts = []
    best = None
    for access, access_label in ACCESS_PROBES:
        h = k32.CreateFileW(path, access, FILE_SHARE_RW, None,
                            OPEN_EXISTING, 0, None)
        if h == INVALID_HANDLE_VALUE or h == 0:
            attempts.append({"access": access_label,
                             "result": "CreateFileW_failed",
                             "winerr": ctypes.get_last_error(),
                             "winerr_text": win_err()})
            continue
        try:
            info = (OWNER_SECURITY_INFORMATION | GROUP_SECURITY_INFORMATION |
                    DACL_SECURITY_INFORMATION | LABEL_SECURITY_INFORMATION)
            if access & ACCESS_SYSTEM_SEC:
                info |= SACL_SECURITY_INFORMATION
            res = dump_one_handle(h, info)
            if isinstance(res, tuple):
                attempts.append({"access": access_label,
                                 "result": "GetKernelObjectSecurity_failed",
                                 "info_flags": hex(info),
                                 "winerr": res[1], "winerr_text": win_err(res[1])})
            else:
                sddl, cerr = sd_to_sddl(res, info)
                rec = {"access": access_label,
                       "result": "ok",
                       "info_flags": hex(info),
                       "sd_bytes_len": len(res),
                       "sd_control": read_sd_control(res),
                       "sddl": sddl,
                       "sddl_convert_err": cerr if not sddl else 0,
                       "sd_bytes_hex": res.hex(),
                       "parsed": parse_sddl(sddl) if sddl else None}
                attempts.append(rec)
                if best is None or (sddl and (not best.get("sddl") or
                                              len(sddl) > len(best.get("sddl", "")))):
                    best = rec
        finally:
            k32.CloseHandle(h)
    return {"path": path, "attempts": attempts, "best": best}


# ---- main --------------------------------------------------------------------

def main():
    out_dir = sys.argv[1] if len(sys.argv) >= 2 else os.path.dirname(os.path.abspath(__file__))
    os.makedirs(out_dir, exist_ok=True)
    stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    base = os.path.join(out_dir, f"G028_dacl_{stamp}")

    report = {
        "generated_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "host": {
            "computername": os.environ.get("COMPUTERNAME", ""),
            "username":     os.environ.get("USERNAME", ""),
            "pid":          os.getpid(),
        },
        "target_device": r"\Device\EasyAntiCheat_EOS",
        "service_name":  "EasyAntiCheat_EOSSys",
        "probes":        [],
        "summary":       None,
    }

    for p in DEVICE_PATHS:
        print(f"[+] Probing {p}", flush=True)
        probe = probe_device(p)
        report["probes"].append(probe)

    # Pick the first successful probe for the summary.
    summary = None
    for pr in report["probes"]:
        if pr["best"] and pr["best"].get("sddl"):
            summary = {"path": pr["path"],
                       "access_used": pr["best"]["access"],
                       "sddl":        pr["best"]["sddl"],
                       "sd_control":  pr["best"]["sd_control"],
                       "owner":       pr["best"]["parsed"]["owner"],
                       "group":       pr["best"]["parsed"]["group"],
                       "dacl":        pr["best"]["parsed"]["dacl"],
                       "sacl":        pr["best"]["parsed"]["sacl"],
                       "label":       pr["best"]["parsed"]["label"],
                       "sd_bytes_hex": pr["best"]["sd_bytes_hex"]}
            break
    report["summary"] = summary

    with open(base + ".json", "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)

    # Plain-text companion for quick eyeballing.
    lines = []
    lines.append(f"G028 — EAC device security-descriptor dump")
    lines.append(f"generated : {report['generated_at']}")
    lines.append(f"host      : {report['host']['computername']} as {report['host']['username']} (pid {report['host']['pid']})")
    lines.append(f"target    : {report['target_device']}  (service {report['service_name']})")
    lines.append("")
    if summary is None:
        lines.append("NO DACL CAPTURED — every access probe failed. Driver likely not loaded")
        lines.append("or DACL denies READ_CONTROL to the caller. Per-probe detail below.")
        lines.append("")
        for pr in report["probes"]:
            lines.append(f"-- {pr['path']}")
            for a in pr["attempts"]:
                lines.append(f"   access={a['access']:<40} result={a['result']}  "
                             f"{a.get('winerr_text','')}")
    else:
        lines.append(f"PATH      : {summary['path']}")
        lines.append(f"ACCESS    : {summary['access_used']}")
        lines.append(f"SDDL      : {summary['sddl']}")
        lines.append("")
        ctl = summary["sd_control"]
        if ctl:
            lines.append(f"SD control: rev={ctl['revision']} raw=0x{ctl['control_raw']:04X}")
            lines.append(f"           flags: {', '.join(ctl['flags'])}")
        lines.append("")
        if summary["owner"]:
            acc = summary["owner"]["account"]
            lines.append(f"OWNER     : {summary['owner']['sid']}"
                         + (f"  [{acc[0]} / {acc[1]}]" if acc else "  [unresolved]"))
        if summary["group"]:
            acc = summary["group"]["account"]
            lines.append(f"GROUP     : {summary['group']['sid']}"
                         + (f"  [{acc[0]} / {acc[1]}]" if acc else "  [unresolved]"))
        lines.append("")
        lines.append(f"DACL ({summary['dacl']['flags'] or '—'}):")
        for i, ace in enumerate(summary["dacl"]["aces"]):
            acc = ace["account"]
            who = f"{acc[0]} / {acc[1]}" if acc else "unresolved"
            rights = ", ".join(r["name"] for r in ace["rights"])
            lines.append(f"  [{i}] {ace['type']:<22} sid={ace['sid']:<32} [{who}]")
            lines.append(f"       rights: {rights}")
            if ace["flags"]:
                lines.append(f"       flags : {', '.join(ace['flags'])}")
        lines.append("")
        if summary["sacl"]["aces"]:
            lines.append(f"SACL ({summary['sacl']['flags'] or '—'}):")
            for i, ace in enumerate(summary["sacl"]["aces"]):
                acc = ace["account"]
                who = f"{acc[0]} / {acc[1]}" if acc else "unresolved"
                rights = ", ".join(r["name"] for r in ace["rights"])
                lines.append(f"  [{i}] {ace['type']:<22} sid={ace['sid']:<32} [{who}]")
                lines.append(f"       rights: {rights}")
            lines.append("")
        if summary["label"] and summary["label"]["aces"]:
            lines.append("MANDATORY LABEL:")
            for ace in summary["label"]["aces"]:
                acc = ace["account"]
                who = f"{acc[0]} / {acc[1]}" if acc else "unresolved"
                rights = ", ".join(r["name"] for r in ace["rights"])
                lines.append(f"  {ace['type']:<22} sid={ace['sid']:<32} [{who}]")
                lines.append(f"  rights: {rights}")
            lines.append("")

    text = "\n".join(lines)
    with open(base + ".txt", "w", encoding="utf-8") as f:
        f.write(text)
    if summary and summary["sd_bytes_hex"]:
        with open(base + ".bin", "wb") as f:
            f.write(bytes.fromhex(summary["sd_bytes_hex"]))

    print()
    print(text)
    print()
    print(f"[+] wrote {base}.json")
    print(f"[+] wrote {base}.txt")
    if summary and summary["sd_bytes_hex"]:
        print(f"[+] wrote {base}.bin  (raw self-relative SD, {len(summary['sd_bytes_hex']) // 2} bytes)")

    return 0 if summary else 2


if __name__ == "__main__":
    sys.exit(main())
