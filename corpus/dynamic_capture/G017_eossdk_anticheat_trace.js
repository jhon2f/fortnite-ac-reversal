// G017_eossdk_anticheat_trace.js
// Frida agent: hooks every EOS_AntiCheat* export in EOSSDK-Win64-Shipping.dll
// and streams onEnter arg captures to the controller for file logging.
//
// Target process  : FortniteClient-Win64-Shipping.exe (or _EAC_EOS variant)
// Target module   : EOSSDK-Win64-Shipping.dll
// Call conv       : Windows x64 — RCX, RDX, R8, R9, then [rsp+0x28], [rsp+0x30], ...
// Enumeration rule: export name begins with "EOS_AntiCheat"
//                   (covers EOS_AntiCheatClient_*, EOS_AntiCheatServer_*,
//                    EOS_AntiCheatCommon_*, plus the two Platform Get*Interface
//                    accessors that bootstrap the handle).
//
// Logging contract (every call):
//   { ts, tid, api, callN, args:[ {reg, raw, as_u32, as_u64, deref64} x6 ],
//     bt (first-call-only) }
//
// Volume-control: every call for the first FIRST_N invocations of a given
// API, then sample 1-in-SAMPLE_EVERY afterwards. Keeps the .jsonl bounded
// while still catching rare call sites.

'use strict';

const MODULE_NAME    = 'EOSSDK-Win64-Shipping.dll';
const NAME_PREFIX    = 'EOS_AntiCheat';          // catches Client/Server/Common
const PLATFORM_EXTRA = [                         // bootstrap accessors
    'EOS_Platform_GetAntiCheatClientInterface',
    'EOS_Platform_GetAntiCheatServerInterface',
];
const FIRST_N        = 10;    // dump every call for the first N per API
const SAMPLE_EVERY   = 100;   // after that, 1-in-N
const DEREF_BYTES    = 128;   // bytes to pull from each arg-as-pointer
const BACKTRACE_LIMIT = 16;

// --- helpers ---------------------------------------------------------------

function safe_read_bytes(addr, n) {
    try {
        if (addr.isNull()) return null;
        // Range.readable not available on all Frida builds; wrap in try.
        const bytes = Memory.readByteArray(addr, n);
        if (!bytes) return null;
        // Convert ArrayBuffer -> hex string
        const view = new Uint8Array(bytes);
        let hex = '';
        for (let i = 0; i < view.length; i++) {
            hex += (view[i] < 16 ? '0' : '') + view[i].toString(16);
        }
        return hex;
    } catch (_) { return null; }
}

function safe_read_u32(addr) {
    try { return addr.isNull() ? null : addr.readU32(); } catch (_) { return null; }
}

function safe_read_u64_str(addr) {
    try { return addr.isNull() ? null : addr.readU64().toString(); } catch (_) { return null; }
}

function snap_arg(ctx, idx) {
    // Windows x64 integer arg order: RCX, RDX, R8, R9, then stack.
    // Register names in Frida CpuContext are lowercase.
    let raw;
    switch (idx) {
        case 0: raw = ctx.rcx; break;
        case 1: raw = ctx.rdx; break;
        case 2: raw = ctx.r8;  break;
        case 3: raw = ctx.r9;  break;
        case 4: raw = ctx.rsp.add(0x28).readPointer(); break;
        case 5: raw = ctx.rsp.add(0x30).readPointer(); break;
        default: raw = ctx.rsp.add(0x28 + 8 * (idx - 4)).readPointer(); break;
    }
    const entry = {
        reg:      ['rcx','rdx','r8','r9','[rsp+0x28]','[rsp+0x30]'][idx] || `[rsp+0x${(0x28+8*(idx-4)).toString(16)}]`,
        raw:      raw.toString(),
        as_u32:   null,
        as_u64:   null,
        deref64:  null,
    };
    // Interpret as inline immediate (ApiVersion is the first field of every
    // EOS_*_Options struct — first qword slot contains an int32 ApiVersion
    // followed by 4 pad bytes, but when the caller passes the struct by
    // pointer `raw` is the address, not the version. We still capture both
    // readings so the analyst can decide.)
    entry.as_u32  = safe_read_u32(raw);
    entry.as_u64  = safe_read_u64_str(raw);
    entry.deref64 = safe_read_bytes(raw, DEREF_BYTES);
    return entry;
}

// --- hook installation ----------------------------------------------------

const mod = Process.getModuleByName(MODULE_NAME);
if (!mod) {
    send({evt:'fatal', msg:`module not loaded yet: ${MODULE_NAME}`});
    throw new Error(`module not loaded: ${MODULE_NAME}`);
}

const exports = mod.enumerateExports();
const targets = [];
for (const e of exports) {
    if (e.type !== 'function') continue;
    if (e.name.indexOf(NAME_PREFIX) === 0 || PLATFORM_EXTRA.indexOf(e.name) !== -1) {
        targets.push(e);
    }
}
send({evt:'enum', module:MODULE_NAME, base:mod.base.toString(), size:mod.size,
      targets_total:targets.length, targets:targets.map(e => e.name)});

const call_counters = {};  // api -> int

for (const e of targets) {
    const api  = e.name;
    const addr = e.address;
    call_counters[api] = 0;
    try {
        Interceptor.attach(addr, {
            onEnter(args) {
                const n = ++call_counters[api];
                const should_log = (n <= FIRST_N) || (n % SAMPLE_EVERY === 0);
                if (!should_log) return;
                // Snap 6 args. Many EOS_AntiCheat APIs take 2 (handle,
                // options) or 3 (handle, options, callback) — upper slots
                // just capture register residue, which is still useful for
                // detecting unused registers.
                const snapped = [];
                for (let i = 0; i < 6; i++) {
                    try { snapped.push(snap_arg(this.context, i)); }
                    catch (_) { snapped.push({reg:`arg${i}`, raw:'?', as_u32:null, as_u64:null, deref64:null}); }
                }
                const msg = {
                    evt:    'call',
                    ts:     Date.now(),
                    tid:    this.threadId,
                    api:    api,
                    addr:   addr.toString(),
                    callN:  n,
                    args:   snapped,
                };
                if (n === 1) {
                    // One-shot backtrace — reveals which Fortnite caller
                    // actually hits this API. Resolved at symbol-level for
                    // modules we can name.
                    try {
                        msg.bt = Thread.backtrace(this.context, Backtracer.ACCURATE)
                            .slice(0, BACKTRACE_LIMIT)
                            .map(a => {
                                const sym = DebugSymbol.fromAddress(a);
                                return {addr:a.toString(), name:sym ? sym.toString() : '?'};
                            });
                    } catch (_) { msg.bt = []; }
                }
                send(msg);
            }
        });
    } catch (err) {
        send({evt:'hook_fail', api:api, err:String(err)});
    }
}

send({evt:'ready', hooks_installed:targets.length});
