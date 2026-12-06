// G020_hook_resolver_frida.js
// Hook payload for Frida. Loaded by G020_hook_resolver_frida.py.
//
// Behaviour
//   * Finds the eac_usermode_*.dll module in the target process.
//   * Resolves the resolver at <stub_base> + 0x1659 (RVA fixed across all
//     observed stub builds -- SHA256 052C169C...).
//   * Installs Interceptor.attach with onEnter/onLeave.
//     onEnter : captures rcx (handle arg), return address (caller RIP),
//               and locates which module that RIP falls inside -- that is
//               the "caller module" the whitelist decision keys off of.
//     onLeave : captures the returned PID.
//   * Also attaches to all 8 hook trampoline bodies (addresses sent by the
//     Python side via rpc) so each (ntdll API, allow/deny) outcome can be
//     correlated with the preceding resolver call on the same thread.
//
// Output
//   send({...}) -- streamed back to the Python host, which appends JSONL
//   rows to .\captures\eac_resolver_hits_<pid>.jsonl.

'use strict';

// ---- state -----------------------------------------------------------------

const STUB_NAME_PATTERN = /eac_usermode_\d+\.dll/i;
const RESOLVER_RVA     = 0x1659;    // 0x180001659 - ImageBase 0x180000000
const DISPATCHER_RVA   = 0x2902;    // 0x180002902 -- IOCTL wrapper (per CLAUDE_NOTES turn 11)

// Per-thread linkage so onLeave + trampoline hits can reference the enclosing resolver call.
const pending = {};   // tid -> { tsEnter, callerRip, callerModule, callerSym, handle }

// ---- helpers ---------------------------------------------------------------

function findStubModule() {
    const mods = Process.enumerateModules();
    for (const m of mods) {
        if (STUB_NAME_PATTERN.test(m.name)) {
            return m;
        }
    }
    return null;
}

function moduleOfAddr(addr) {
    try {
        const m = Process.findModuleByAddress(addr);
        if (m) {
            return {
                name: m.name,
                base: m.base.toString(),
                rva : addr.sub(m.base).toInt32()
            };
        }
    } catch (_) {}
    return { name: '<unknown>', base: '0', rva: 0 };
}

function symbolOfAddr(addr) {
    try {
        const sym = DebugSymbol.fromAddress(addr);
        if (sym && sym.name) {
            return sym.toString();
        }
    } catch (_) {}
    return '';
}

// ---- entry point -----------------------------------------------------------

function main() {
    const stub = findStubModule();
    if (!stub) {
        send({ kind: 'error', msg: 'eac_usermode_*.dll not loaded in this process' });
        return;
    }

    const resolverAddr   = stub.base.add(RESOLVER_RVA);
    const dispatcherAddr = stub.base.add(DISPATCHER_RVA);

    send({
        kind      : 'module',
        pid       : Process.id,
        name      : stub.name,
        base      : stub.base.toString(),
        size      : stub.size,
        resolver  : resolverAddr.toString(),
        dispatcher: dispatcherAddr.toString(),
        path      : stub.path
    });

    // ---- resolver hook ----------------------------------------------------
    Interceptor.attach(resolverAddr, {
        onEnter(args) {
            const retAddr = this.returnAddress;
            const modInfo = moduleOfAddr(retAddr);
            const sym     = symbolOfAddr(retAddr);
            pending[this.threadId] = {
                tsEnter      : Date.now(),
                callerRip    : retAddr.toString(),
                callerModule : modInfo.name,
                callerBase   : modInfo.base,
                callerRva    : modInfo.rva,
                callerSym    : sym,
                handle       : args[0].toString()
            };
        },
        onLeave(retval) {
            const p = pending[this.threadId];
            if (!p) return;
            const row = {
                kind         : 'resolver',
                tid          : this.threadId,
                tsEnter      : p.tsEnter,
                tsLeave      : Date.now(),
                callerRip    : p.callerRip,
                callerModule : p.callerModule,
                callerBase   : p.callerBase,
                callerRva    : p.callerRva,
                callerSym    : p.callerSym,
                handleArg    : p.handle,
                returnedPid  : retval.toInt32()
            };
            send(row);
            delete pending[this.threadId];
        }
    });

    // ---- trampoline hooks (8 total) ---------------------------------------
    // Python side scans the stub's .pdata for the 8 trampoline-body function
    // starts and passes them in via rpc (see installTrampolineHooks).
    rpc.exports.installTrampolineHooks = function (trampolineRvas, apiNames) {
        for (let i = 0; i < trampolineRvas.length; i++) {
            const rva  = trampolineRvas[i];
            const api  = apiNames[i] || ('fn_' + rva.toString(16));
            const addr = stub.base.add(rva);
            try {
                Interceptor.attach(addr, {
                    onEnter(args) {
                        this._api  = api;
                        this._rva  = rva;
                        this._ts   = Date.now();
                        this._ret  = this.returnAddress;
                        const info = moduleOfAddr(this._ret);
                        this._mod  = info.name;
                        this._base = info.base;
                        this._modRva = info.rva;
                    },
                    onLeave(retval) {
                        send({
                            kind         : 'trampoline',
                            api          : this._api,
                            stubRva      : this._rva,
                            tid          : this.threadId,
                            tsEnter      : this._ts,
                            tsLeave      : Date.now(),
                            callerRip    : this._ret.toString(),
                            callerModule : this._mod,
                            callerBase   : this._base,
                            callerRva    : this._modRva,
                            // retval is NTSTATUS for Nt* calls. >=0 = STATUS_SUCCESS family.
                            ntstatus     : retval.toInt32()
                        });
                    }
                });
                send({ kind: 'installed', api: api, rva: rva, addr: addr.toString() });
            } catch (e) {
                send({ kind: 'install-error', api: api, rva: rva, error: e.message });
            }
        }
        return trampolineRvas.length;
    };

    send({ kind: 'ready' });
}

main();
