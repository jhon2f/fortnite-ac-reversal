# Devirtualized pseudocode — chain driver_1403991aa

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403991aa` |
| seed | `0x9a64f605a804ede6` |
| insns_emulated | `987` |
| expected_insns | `845` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 866 |
| raw mem_writes | 1380 |
| stmts after lifting | 2246 |
| constant-only writes before fold | 1473 |
| constant-only writes after fold  | 1473 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 792 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fee00
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v2949 + v2059)
    t2 = (v5340 * v5342)
    t3 = (v5344 - v5348)
    t4 = (v5342 - v5348)
    t5 = (v5507 - v5505)
    t6 = (v5755 * v5348)
    t7 = (v5776 * v5774)
    t8 = (v5778 + v5757)
    t9 = (v5770 * v5753)
   t10 = (v5794 * v5348)
   t11 = (v5800 + v5796)
   t12 = (v5348 * v5774)
   t13 = (v5802 + v5790)
   t14 = (v5810 + v5790)
   t15 = (v5928 + v5924)
   t16 = (v6422 * v6424)
   t17 = (v6426 - v6430)
   t18 = (v6424 - v6430)
   t19 = (v6934 * v7185)
   t20 = (v7191 >> 0x20)
   t21 = (v7200 >> 0x3c)
   t22 = (v7193 >> (zext<64>(extract<7:0>(v7202)) & 0x3f))
   t23 = (v7209 ^ v7187)
   t24 = (v7218 * v7185)
   t25 = (v7225 ^ v7181)
   t26 = (v7236 * v7229)
   t27 = (v7242 ^ v7238)
   t28 = concat(extract<63:8>(v7244), 0x0)
   t29 = concat(extract<63:8>(v7244), 0x8)
   t30 = extract<63:56>(v2048)
   t31 = extract<55:48>(v2048)
   t32 = extract<47:40>(v2048)
   t33 = extract<39:32>(v2048)
   t34 = extract<31:24>(v2048)
   t35 = extract<23:16>(v2048)
   t36 = extract<15:8>(v2048)
   t37 = extract<63:56>(v2050)
   t38 = extract<55:48>(v2050)
   t39 = extract<47:40>(v2050)
   t40 = extract<39:32>(v2050)
   t41 = extract<31:24>(v2050)
   t42 = extract<23:16>(v2050)
   t43 = extract<15:8>(v2050)
   t44 = extract<63:56>(v2054)
   t45 = extract<55:48>(v2054)
   t46 = extract<47:40>(v2054)
   t47 = extract<39:32>(v2054)
   t48 = extract<31:24>(v2054)
   t49 = extract<23:16>(v2054)
   t50 = extract<15:8>(v2054)
   t51 = extract<63:56>(v2058)
   t52 = extract<55:48>(v2058)
   t53 = extract<47:40>(v2058)
   t54 = extract<39:32>(v2058)
   t55 = extract<31:24>(v2058)
   t56 = extract<23:16>(v2058)
   t57 = extract<15:8>(v2058)
   t58 = extract<63:56>(v2056)
   t59 = extract<55:48>(v2056)
   t60 = extract<47:40>(v2056)
   t61 = extract<39:32>(v2056)
   t62 = extract<31:24>(v2056)
   t63 = extract<23:16>(v2056)
   t64 = extract<15:8>(v2056)
   t65 = extract<63:56>(v2051)
   t66 = extract<55:48>(v2051)
   t67 = extract<47:40>(v2051)
   t68 = extract<39:32>(v2051)
   t69 = extract<31:24>(v2051)
   t70 = extract<23:16>(v2051)
   t71 = extract<15:8>(v2051)
   t72 = extract<63:56>(v2053)
   t73 = extract<55:48>(v2053)
   t74 = extract<47:40>(v2053)
   t75 = extract<39:32>(v2053)
   t76 = extract<31:24>(v2053)
   t77 = extract<23:16>(v2053)
   t78 = extract<15:8>(v2053)
   t79 = extract<63:56>(v2055)
   t80 = extract<55:48>(v2055)
   t81 = extract<47:40>(v2055)
   t82 = extract<39:32>(v2055)
   t83 = extract<31:24>(v2055)
   t84 = extract<23:16>(v2055)
   t85 = extract<15:8>(v2055)
   t86 = extract<63:56>(v2057)
   t87 = extract<55:48>(v2057)
   t88 = extract<47:40>(v2057)
   t89 = extract<39:32>(v2057)
   t90 = extract<31:24>(v2057)
   t91 = extract<23:16>(v2057)
   t92 = extract<15:8>(v2057)
   t93 = extract<63:56>(v2403)
   t94 = extract<55:48>(v2403)
   t95 = extract<47:40>(v2403)
   t96 = extract<39:32>(v2403)
   t97 = extract<31:24>(v2403)
   t98 = extract<23:16>(v2403)
   t99 = extract<15:8>(v2403)
  t100 = extract<63:56>(v2059)
  t101 = extract<55:48>(v2059)
  t102 = extract<47:40>(v2059)
  t103 = extract<39:32>(v2059)
  t104 = extract<31:24>(v2059)
  t105 = extract<23:16>(v2059)
  t106 = extract<15:8>(v2059)
  t107 = extract<63:56>(v2049)
  t108 = extract<55:48>(v2049)
  t109 = extract<47:40>(v2049)
  t110 = extract<39:32>(v2049)
  t111 = extract<31:24>(v2049)
  t112 = extract<23:16>(v2049)
  t113 = extract<15:8>(v2049)
  t114 = extract<63:56>(v2951)
  t115 = extract<55:48>(v2951)
  t116 = extract<47:40>(v2951)
  t117 = extract<39:32>(v2951)
  t118 = extract<31:24>(v2951)
  t119 = extract<23:16>(v2951)
  t120 = extract<15:8>(v2951)
  t121 = extract<63:56>(v3523)
  t122 = extract<55:48>(v3523)
  t123 = extract<47:40>(v3523)
  t124 = extract<39:32>(v3523)
  t125 = extract<31:24>(v3523)
  t126 = extract<23:16>(v3523)
  t127 = extract<15:8>(v3523)
  t128 = extract<63:56>(v3536)
  t129 = extract<55:48>(v3536)
  t130 = extract<47:40>(v3536)
  t131 = extract<39:32>(v3536)
  t132 = extract<31:24>(v3536)
  t133 = extract<23:16>(v3536)
  t134 = extract<15:8>(v3536)
  t135 = extract<63:56>(v3551)
  t136 = extract<55:48>(v3551)
  t137 = extract<47:40>(v3551)
  t138 = extract<39:32>(v3551)
  t139 = extract<31:24>(v3551)
  t140 = extract<23:16>(v3551)
  t141 = extract<15:8>(v3551)
  t142 = extract<63:56>(v3564)
  t143 = extract<55:48>(v3564)
  t144 = extract<47:40>(v3564)
  t145 = extract<39:32>(v3564)
  t146 = extract<31:24>(v3564)
  t147 = extract<23:16>(v3564)
  t148 = extract<15:8>(v3564)
  t149 = extract<63:56>(v3577)
  t150 = extract<55:48>(v3577)
  t151 = extract<47:40>(v3577)
  t152 = extract<39:32>(v3577)
  t153 = extract<31:24>(v3577)
  t154 = extract<23:16>(v3577)
  t155 = extract<15:8>(v3577)
  t156 = extract<63:56>(v3590)
  t157 = extract<55:48>(v3590)
  t158 = extract<47:40>(v3590)
  t159 = extract<39:32>(v3590)
  t160 = extract<31:24>(v3590)
  t161 = extract<23:16>(v3590)
  t162 = extract<15:8>(v3590)
  t163 = extract<63:56>(v3603)
  t164 = extract<55:48>(v3603)
  t165 = extract<47:40>(v3603)
  t166 = extract<39:32>(v3603)
  t167 = extract<31:24>(v3603)
  t168 = extract<23:16>(v3603)
  t169 = extract<15:8>(v3603)
  t170 = extract<63:56>(v3616)
  t171 = extract<55:48>(v3616)
  t172 = extract<47:40>(v3616)
  t173 = extract<39:32>(v3616)
  t174 = extract<31:24>(v3616)
  t175 = extract<23:16>(v3616)
  t176 = extract<15:8>(v3616)
  t177 = extract<63:56>(v3655)
  t178 = extract<55:48>(v3655)
  t179 = extract<47:40>(v3655)
  t180 = extract<39:32>(v3655)
  t181 = extract<31:24>(v3655)
  t182 = extract<23:16>(v3655)
  t183 = extract<15:8>(v3655)
  t184 = extract<63:56>(v5176)
  t185 = extract<55:48>(v5176)
  t186 = extract<47:40>(v5176)
  t187 = extract<39:32>(v5176)
  t188 = extract<31:24>(v5176)
  t189 = extract<23:16>(v5176)
  t190 = extract<15:8>(v5176)
  t191 = extract<63:56>(v5444)
  t192 = extract<55:48>(v5444)
  t193 = extract<47:40>(v5444)
  t194 = extract<39:32>(v5444)
  t195 = extract<31:24>(v5444)
  t196 = extract<23:16>(v5444)
  t197 = extract<15:8>(v5444)
  t198 = extract<63:56>(v5528)
  t199 = extract<55:48>(v5528)
  t200 = extract<47:40>(v5528)
  t201 = extract<39:32>(v5528)
  t202 = extract<31:24>(v5528)
  t203 = extract<23:16>(v5528)
  t204 = extract<15:8>(v5528)
  t205 = extract<63:56>(v5614)
  t206 = extract<55:48>(v5614)
  t207 = extract<47:40>(v5614)
  t208 = extract<39:32>(v5614)
  t209 = extract<31:24>(v5614)
  t210 = extract<23:16>(v5614)
  t211 = extract<15:8>(v5614)
  t212 = extract<63:56>(v5643)
  t213 = extract<55:48>(v5643)
  t214 = extract<47:40>(v5643)
  t215 = extract<39:32>(v5643)
  t216 = extract<31:24>(v5643)
  t217 = extract<23:16>(v5643)
  t218 = extract<15:8>(v5643)
  t219 = extract<63:56>(v5854)
  t220 = extract<55:48>(v5854)
  t221 = extract<47:40>(v5854)
  t222 = extract<39:32>(v5854)
  t223 = extract<31:24>(v5854)
  t224 = extract<23:16>(v5854)
  t225 = extract<15:8>(v5854)
  t226 = extract<63:56>(v5909)
  t227 = extract<55:48>(v5909)
  t228 = extract<47:40>(v5909)
  t229 = extract<39:32>(v5909)
  t230 = extract<31:24>(v5909)
  t231 = extract<23:16>(v5909)
  t232 = extract<15:8>(v5909)
  t233 = extract<63:56>(v5930)
  t234 = extract<55:48>(v5930)
  t235 = extract<47:40>(v5930)
  t236 = extract<39:32>(v5930)
  t237 = extract<31:24>(v5930)
  t238 = extract<23:16>(v5930)
  t239 = extract<15:8>(v5930)
  t240 = extract<63:56>(v5889)
  t241 = extract<55:48>(v5889)
  t242 = extract<47:40>(v5889)
  t243 = extract<39:32>(v5889)
  t244 = extract<31:24>(v5889)
  t245 = extract<23:16>(v5889)
  t246 = extract<15:8>(v5889)
  t247 = extract<63:56>(v6334)
  t248 = extract<55:48>(v6334)
  t249 = extract<47:40>(v6334)
  t250 = extract<39:32>(v6334)
  t251 = extract<31:24>(v6334)
  t252 = extract<23:16>(v6334)
  t253 = extract<15:8>(v6334)
  t254 = extract<63:56>(v6363)
  t255 = extract<55:48>(v6363)
  t256 = extract<47:40>(v6363)
  t257 = extract<39:32>(v6363)
  t258 = extract<31:24>(v6363)
  t259 = extract<23:16>(v6363)
  t260 = extract<15:8>(v6363)
  t261 = extract<63:56>(v6474)
  t262 = extract<55:48>(v6474)
  t263 = extract<47:40>(v6474)
  t264 = extract<39:32>(v6474)
  t265 = extract<31:24>(v6474)
  t266 = extract<23:16>(v6474)
  t267 = extract<15:8>(v6474)
  t268 = extract<63:56>(v6964)
  t269 = extract<55:48>(v6964)
  t270 = extract<47:40>(v6964)
  t271 = extract<39:32>(v6964)
  t272 = extract<31:24>(v6964)
  t273 = extract<23:16>(v6964)
  t274 = extract<15:8>(v6964)
  t275 = extract<63:56>(v6940)
  t276 = extract<55:48>(v6940)
  t277 = extract<47:40>(v6940)
  t278 = extract<39:32>(v6940)
  t279 = extract<31:24>(v6940)
  t280 = extract<23:16>(v6940)
  t281 = extract<15:8>(v6940)
  t282 = extract<63:56>(v6948)
  t283 = extract<55:48>(v6948)
  t284 = extract<47:40>(v6948)
  t285 = extract<39:32>(v6948)
  t286 = extract<31:24>(v6948)
  t287 = extract<23:16>(v6948)
  t288 = extract<15:8>(v6948)
  t289 = extract<63:56>(v6980)
  t290 = extract<55:48>(v6980)
  t291 = extract<47:40>(v6980)
  t292 = extract<39:32>(v6980)
  t293 = extract<31:24>(v6980)
  t294 = extract<23:16>(v6980)
  t295 = extract<15:8>(v6980)
  t296 = extract<63:56>(v6978)
  t297 = extract<55:48>(v6978)
  t298 = extract<47:40>(v6978)
  t299 = extract<39:32>(v6978)
  t300 = extract<31:24>(v6978)
  t301 = extract<23:16>(v6978)
  t302 = extract<15:8>(v6978)
  t303 = (v7244 - 0x40)
  t304 = (v7244 - 0x320)
  t305 = extract<63:56>(v7183)
  t306 = extract<55:48>(v7183)
  t307 = extract<47:40>(v7183)
  t308 = extract<39:32>(v7183)
  t309 = extract<31:24>(v7183)
  t310 = extract<23:16>(v7183)
  t311 = extract<15:8>(v7183)
  t312 = extract<63:56>(v7244)
  t313 = extract<55:48>(v7244)
  t314 = extract<47:40>(v7244)
  t315 = extract<39:32>(v7244)
  t316 = extract<31:24>(v7244)
  t317 = extract<23:16>(v7244)
  t318 = extract<15:8>(v7244)
  t319 = extract<63:56>(v7181)
  t320 = extract<55:48>(v7181)
  t321 = extract<47:40>(v7181)
  t322 = extract<39:32>(v7181)
  t323 = extract<31:24>(v7181)
  t324 = extract<23:16>(v7181)
  t325 = extract<15:8>(v7181)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141dd6c5a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1423b2ae6: mov rbp, rsp
    rbp = v2770;

    // 0x1423b2af0: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1423b2af8: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1423b2b07: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1423b2b2f: mov r11, rsi
    r11 = v2835;

    // 0x1423b2b59: mov rsi, rdi
    rsi = v2882;

    // 0x1423b2b73: add rdx, r8
    rdx = v2914;

    // 0x1423b2b9a: add r9, qword ptr [r12 + 0x158]
    r9 = t1;

    // 0x1423b2bfc: imul rdi, r9
    rdi = v2997;

    // 0x1423b2c14: mov rax, r10
    rax = v3097;

    // 0x1423b2c45: add rsi, r10
    rsi = v3155;

    // 0x1423b2c48: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1423b2c5a: mov r10, rcx
    r10 = v3175;

    // 0x1423b2c5d: mov r13, rcx
    r13 = v3175;

    // 0x1423b2c60: xor r10, rdi
    r10 = v3177;

    // 0x1423b2c67: mov rcx, r10
    rcx = v3190;

    // 0x1423b2c6e: mov r9, r10
    r9 = v3190;

    // 0x1423b2c82: mov rbx, r13
    rbx = v3181;

    // 0x1423b2c85: xor rbx, r11
    rbx = v3219;

    // 0x1423b2c8c: mov rcx, rbx
    rcx = v3230;

    // 0x1423b2c93: mov r14, rbx
    r14 = v3230;

    // 0x1423b2cb5: mov r11, r13
    r11 = v3181;

    // 0x1423b2cb8: xor r11, r10
    r11 = v3281;

    // 0x1423b2cbf: mov rcx, r11
    rcx = v3292;

    // 0x1423b2cc6: mov rdi, r11
    rdi = v3292;

    // 0x1423b2ce4: mov r11, r13
    r11 = v3181;

    // 0x1423b2ce7: xor r11, r10
    r11 = v3339;

    // 0x1423b2cee: mov rcx, r11
    rcx = v3350;

    // 0x1423b2cf5: mov rbx, r11
    rbx = v3350;

    // 0x1423b2d4c: mov r14, r13
    r14 = v3181;

    // 0x1423b2d4f: xor r14, r10
    r14 = v3459;

    // 0x1423b2d56: mov rcx, r14
    rcx = v3470;

    // 0x1423b2d5d: mov r11, r14
    r11 = v3470;

    // 0x1423b2d6e: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1423b2d79: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1423b2d82: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1423b2d93: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1423b2d9f: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1423b2dab: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1423b2dba: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1423b2dc9: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1423b2dd8: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1423b2e02: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1423b2e3b: mov r10, rdx
    r10 = v3716;

    // 0x1423b2e48: mov r8, rax
    r8 = v3549;

    // 0x1423b2e52: mov rcx, r8
    rcx = v3731;

    // 0x1423b2e59: mov r9, r8
    r9 = v3731;

    // 0x1423b2e60: shr r9, cl
    r9 = v3746;

    // 0x1423b2e66: mov r14, r10
    r14 = v3760;

    // 0x1423b2e81: mov r10, rax
    r10 = v3549;

    // 0x1423b2e8b: mov rcx, r10
    rcx = v3802;

    // 0x1423b2e92: mov rdx, r10
    rdx = v3802;

    // 0x1423b2ebd: mov r11, rax
    r11 = v3549;

    // 0x1423b2ec7: mov rcx, r11
    rcx = v3869;

    // 0x1423b2ece: mov r9, r11
    r9 = v3869;

    // 0x1423b2eec: mov r11, rax
    r11 = v3549;

    // 0x1423b2eef: mov r12, rax
    r12 = v3549;

    // 0x1423b2f00: mov rcx, r11
    rcx = v3940;

    // 0x1423b2f07: mov rbx, r11
    rbx = v3940;

    // 0x1423b2f47: mov rax, r8
    rax = v4029;

    // 0x1423b2f4a: mov r10, qword ptr [rbp - 0x10]
    r10 = v2867;

    // 0x1423b2f5f: sub r8, rdi
    r8 = v4053;

    // 0x1423b2f74: mov r11, rcx
    r11 = v4078;

    // 0x1423b2f85: mov r9, r12
    r9 = v3920;

    // 0x1423b2f8f: mov rcx, r9
    rcx = v4109;

    // 0x1423b2f96: mov r10, r9
    r10 = v4109;

    // 0x1423b2faa: add r8, rdi
    r8 = v4012;

    // 0x1423b2fad: sub r10, r8
    r10 = v4149;

    // 0x1423b2fc1: add rax, r8
    rax = v4156;

    // 0x1423b2fc4: mov r11, rax
    r11 = v4186;

    // 0x1423b2fd1: mov rdi, r13
    rdi = v3181;

    // 0x1423b2fd4: xor rdi, rdx
    rdi = v4196;

    // 0x1423b2fdb: mov rcx, rdi
    rcx = v4207;

    // 0x1423b2fe2: mov rax, rdi
    rax = v4207;

    // 0x1423b2ff6: mov r9, r13
    r9 = v3181;

    // 0x1423b2ff9: xor r9, r8
    r9 = v4236;

    // 0x1423b3000: mov rcx, r9
    rcx = v4247;

    // 0x1423b3007: mov r10, r9
    r10 = v4247;

    // 0x1423b3039: mov r8, r13
    r8 = v3181;

    // 0x1423b303c: xor r8, rdi
    r8 = v4314;

    // 0x1423b3043: mov rcx, r8
    rcx = v4325;

    // 0x1423b304a: mov r9, r8
    r9 = v4325;

    // 0x1423b306b: mov r10, qword ptr [rbp - 0x80]
    r10 = v3052;

    // 0x1423b3086: sub r8, r11
    r8 = v4403;

    // 0x1423b3094: mov rbx, r8
    rbx = v4426;

    // 0x1423b30ae: mov r8, r13
    r8 = v3181;

    // 0x1423b30b1: xor r8, rdi
    r8 = v4441;

    // 0x1423b30b8: mov rcx, r8
    rcx = v4463;

    // 0x1423b30bf: mov r9, r8
    r9 = v4463;

    // 0x1423b30ff: mov r8, rsi
    r8 = v4537;

    // 0x1423b310c: mov rsi, r13
    rsi = v3181;

    // 0x1423b310f: xor rsi, rdx
    rsi = v4546;

    // 0x1423b3116: mov rcx, rsi
    rcx = v4557;

    // 0x1423b311d: mov rdi, rsi
    rdi = v4557;

    // 0x1423b3138: mov rax, rdi
    rax = v4597;

    // 0x1423b313b: mov r10, r11
    r10 = v4194;

    // 0x1423b3145: sub rax, r11
    rax = v4615;

    // 0x1423b3148: mov r14, rbx
    r14 = v4430;

    // 0x1423b3152: sub rax, rbx
    rax = v4630;

    // 0x1423b316c: mov rdx, r12
    rdx = v4529;

    // 0x1423b316f: xor rdx, rax
    rdx = v4669;

    // 0x1423b3176: mov rcx, rdx
    rcx = v4680;

    // 0x1423b317d: mov r11, rdx
    r11 = v4680;

    // 0x1423b3191: mov rdi, r12
    rdi = v4529;

    // 0x1423b3194: xor rdi, rsi
    rdi = v4709;

    // 0x1423b319b: mov rcx, rdi
    rcx = v4720;

    // 0x1423b31a2: mov r9, rdi
    r9 = v4720;

    // 0x1423b31ba: mov rcx, rbx
    rcx = v4661;

    // 0x1423b31c8: mov rbx, r8
    rbx = v4544;

    // 0x1423b31d2: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3097;

    // 0x1423b31dd: add r8, r10
    r8 = v4617;

    // 0x1423b31ea: sub r10, r8
    r10 = v4822;

    // 0x1423b31fb: mov r15, rax
    r15 = v4840;

    // 0x1423b3217: mov r9, rcx
    r9 = v4883;

    // 0x1423b322b: mov rdx, r12
    rdx = v4529;

    // 0x1423b322e: xor rdx, rax
    rdx = v4898;

    // 0x1423b3235: mov rcx, rdx
    rcx = v4909;

    // 0x1423b323c: mov rsi, rdx
    rsi = v4909;

    // 0x1423b326f: mov rdx, r12
    rdx = v4529;

    // 0x1423b3272: xor rdx, rax
    rdx = v4972;

    // 0x1423b3279: mov rcx, rdx
    rcx = v4983;

    // 0x1423b3280: mov rsi, rdx
    rsi = v4983;

    // 0x1423b32c0: or r13, rbx
    r13 = v4788;

    // 0x1423b32d1: mov r14, qword ptr [rbp - 0x38]
    r14 = v3022;

    // 0x1423b32d5: or r14, rdx
    r14 = v5114;

    // 0x1423b32d8: mov rax, qword ptr [rbp - 0x18]
    rax = v3564;

    // 0x1423b32dc: sub rax, r12
    rax = v5123;

    // 0x1423b32df: mov r9, r15
    r9 = v4846;

    // 0x1423b32e2: or r9, qword ptr [rbp - 0x10]
    r9 = v4413;

    // 0x1423b32e6: or rdx, qword ptr [rbp - 0xa8]
    rdx = v2835;

    // 0x1423b32ed: or r9, rdx
    r9 = v5142;

    // 0x1423b32f0: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4078;

    // 0x1423b32f4: or rdi, r9
    rdi = v5149;

    // 0x1423b32f7: or rdi, r13
    rdi = v5158;

    // 0x1423b32fa: imul rax, rdi
    rax = v5125;

    // 0x1423b32fe: add rax, r12
    rax = v5172;

    // 0x1423b330f: mov rbx, r12
    rbx = v4529;

    // 0x1423b3312: xor rbx, r15
    rbx = v5195;

    // 0x1423b3319: mov rcx, rbx
    rcx = v5206;

    // 0x1423b3320: mov rax, rbx
    rax = v5206;

    // 0x1423b3346: sub rax, qword ptr [rbp - 0xb8]
    rax = v5252;

    // 0x1423b334d: sub rax, qword ptr [rbp - 0xc8]
    rax = v5270;

    // 0x1423b3354: sub rax, qword ptr [rbp - 0xd0]
    rax = v5278;

    // 0x1423b335b: sub rax, r10
    rax = v5286;

    // 0x1423b336b: add r8, qword ptr [rbp - 0xb0]
    r8 = v3510;

    // 0x1423b3372: add r8, r10
    r8 = v5312;

    // 0x1423b337a: add r8, rbx
    r8 = v5320;

    // 0x1423b3387: mov rax, qword ptr [rbp - 0x30]
    rax = v3523;

    // 0x1423b338b: imul r10, rax
    r10 = t2;

    // 0x1423b338f: mov r12, qword ptr [rbp - 0xf8]
    r12 = v3590;

    // 0x1423b3396: sub r10, r12
    r10 = t3;

    // 0x1423b3399: mov r15, qword ptr [rbp - 0x78]
    r15 = v4035;

    // 0x1423b33a1: sub rax, r12
    rax = t4;

    // 0x1423b33a4: sub rax, r10
    rax = v5364;

    // 0x1423b33a7: add r10, r12
    r10 = v5348;

    // 0x1423b33aa: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4840;

    // 0x1423b33ae: or r14, rbx
    r14 = v5116;

    // 0x1423b33b1: or r14, r13
    r14 = v5390;

    // 0x1423b33b4: or r13, rbx
    r13 = v5388;

    // 0x1423b33b7: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4413;

    // 0x1423b33bb: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4078;

    // 0x1423b33bf: or rcx, rbx
    rcx = v5413;

    // 0x1423b33c2: or rcx, r13
    rcx = v5404;

    // 0x1423b33cd: add rax, r10
    rax = v5380;

    // 0x1423b33e8: mov r11, qword ptr [rbp - 0x88]
    r11 = v2673;

    // 0x1423b33f6: mov r10, qword ptr [rbp - 0x20]
    r10 = v3616;

    // 0x1423b33fa: mov rax, qword ptr [rbp - 0x108]
    rax = v3536;

    // 0x1423b3401: sub rax, r10
    rax = t5;

    // 0x1423b3404: or rcx, r15
    rcx = v5358;

    // 0x1423b340b: add rcx, r10
    rcx = v5505;

    // 0x1423b3412: mov r15, r11
    r15 = v5481;

    // 0x1423b3430: mov rax, qword ptr [rbp - 0xa0]
    rax = v2794;

    // 0x1423b343e: imul r14, r8
    r14 = v5567;

    // 0x1423b3464: mov rax, qword ptr [rbp - 0x18]
    rax = v5176;

    // 0x1423b3479: imul r8, rdi
    r8 = v5627;

    // 0x1423b348a: imul r10, qword ptr [rbp - 0x110]
    r10 = v3577;

    // 0x1423b3499: mov r8, rbx
    r8 = v5413;

    // 0x1423b349c: mov rax, rbx
    rax = v5413;

    // 0x1423b349f: or r8, qword ptr [rbp - 0x68]
    r8 = v4544;

    // 0x1423b34a3: or r8, r9
    r8 = v5149;

    // 0x1423b34b4: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3181;

    // 0x1423b34d5: add rbx, r10
    rbx = v5682;

    // 0x1423b34dc: add rsi, r14
    rsi = v5706;

    // 0x1423b34e3: add r8, rsi
    r8 = v5710;

    // 0x1423b34eb: add r8, rbx
    r8 = v5698;

    // 0x1423b3503: imul r8, r12
    r8 = t6;

    // 0x1423b3507: or rdx, rax
    rdx = v5142;

    // 0x1423b350a: mov r11, rax
    r11 = v5660;

    // 0x1423b350d: imul rdx, r12
    rdx = v5348;

    // 0x1423b351b: mov rcx, rdx
    rcx = v5770;

    // 0x1423b351e: imul rcx, r10
    rcx = t7;

    // 0x1423b3522: add rcx, r8
    rcx = t8;

    // 0x1423b3525: imul rdx, rsi
    rdx = t9;

    // 0x1423b352d: imul rsi, r12
    rsi = t10;

    // 0x1423b353b: add r8, rsi
    r8 = t11;

    // 0x1423b353e: imul r12, r10
    r12 = t12;

    // 0x1423b3542: add r8, rdx
    r8 = t13;

    // 0x1423b3545: add r12, rdx
    r12 = t14;

    // 0x1423b354d: add rcx, r8
    rcx = v5782;

    // 0x1423b3550: sub r12, r8
    r12 = v5822;

    // 0x1423b3557: add r12, rcx
    r12 = v5834;

    // 0x1423b356b: imul rax, rdi
    rax = v5873;

    // 0x1423b357c: imul r14, qword ptr [rbp - 0x118]
    r14 = v3603;

    // 0x1423b358e: imul rax, rdi
    rax = v5893;

    // 0x1423b359f: imul rcx, qword ptr [rbp - 0x20]
    rcx = v3616;

    // 0x1423b35a8: imul rdi, qword ptr [rbp - 0x40]
    rdi = v2951;

    // 0x1423b35b7: add rax, rdi
    rax = t15;

    // 0x1423b35c8: mov rax, qword ptr [rbp - 0x90]
    rax = v3642;

    // 0x1423b35cf: mov rcx, rax
    rcx = v5951;

    // 0x1423b35e0: mov r12, rax
    r12 = v5951;

    // 0x1423b35ea: add rdx, rcx
    rdx = v5955;

    // 0x1423b35ed: mov r9, qword ptr [rbp - 0x98]
    r9 = v3629;

    // 0x1423b35f8: add rsi, rdx
    rsi = v5979;

    // 0x1423b35fb: mov rax, qword ptr [rbp - 0xc0]
    rax = v5094;

    // 0x1423b3610: or r8, r11
    r8 = v6012;

    // 0x1423b3613: mov r13, r8
    r13 = v6019;

    // 0x1423b3624: mov rbx, r8
    rbx = v6028;

    // 0x1423b3635: mov rax, r8
    rax = v6028;

    // 0x1423b363b: mov r11, rax
    r11 = v6044;

    // 0x1423b363e: add rdx, rbx
    rdx = v6036;

    // 0x1423b3645: mov rbx, r13
    rbx = v6059;

    // 0x1423b364c: add rbx, rdx
    rbx = v6051;

    // 0x1423b364f: add r11, qword ptr [rbp - 0x40]
    r11 = v5963;

    // 0x1423b3660: mov rax, r12
    rax = v5961;

    // 0x1423b3674: mov rdi, rax
    rdi = v6103;

    // 0x1423b3677: add rdx, rcx
    rdx = v6097;

    // 0x1423b367e: add rsi, rdx
    rsi = v6110;

    // 0x1423b368f: mov rax, r8
    rax = v6028;

    // 0x1423b3695: mov r8, rax
    r8 = v6138;

    // 0x1423b3698: add rdx, r10
    rdx = v6130;

    // 0x1423b369f: add r13, rdx
    r13 = v6145;

    // 0x1423b36a2: mov rax, qword ptr [rbp - 0x80]
    rax = v3052;

    // 0x1423b36a6: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2807;

    // 0x1423b36af: add rdi, r8
    rdi = v6143;

    // 0x1423b36bd: add r11, rdi
    r11 = v6196;

    // 0x1423b36c3: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x1423b36d8: mov rax, qword ptr [rbp - 0x70]
    rax = v3097;

    // 0x1423b36e3: mov r14, qword ptr [rbp - 0xe0]
    r14 = v4883;

    // 0x1423b36ed: mov rax, rcx
    rax = v6240;

    // 0x1423b36f0: mov r10, qword ptr [rbp - 0x68]
    r10 = v4544;

    // 0x1423b36fa: mov rax, qword ptr [rbp - 0x90]
    rax = v3642;

    // 0x1423b3712: add rdx, r15
    rdx = v6285;

    // 0x1423b3715: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3629;

    // 0x1423b3720: add rcx, rdx
    rcx = v6296;

    // 0x1423b3723: add rax, r8
    rax = v6143;

    // 0x1423b3729: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5909;

    // 0x1423b3735: sub rax, rdi
    rax = v6318;

    // 0x1423b3738: sbb rcx, rsi
    rcx = v6326;

    // 0x1423b373b: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5930;

    // 0x1423b374f: add rax, r11
    rax = v6200;

    // 0x1423b376f: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3655;

    // 0x1423b3776: imul rax, rdx
    rax = t16;

    // 0x1423b377a: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3551;

    // 0x1423b3781: sub rax, rcx
    rax = t17;

    // 0x1423b3784: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4035;

    // 0x1423b378c: sub rdx, rcx
    rdx = t18;

    // 0x1423b378f: add rcx, rax
    rcx = v6430;

    // 0x1423b3792: sub rdx, rax
    rdx = v6446;

    // 0x1423b379a: add rdx, rcx
    rdx = v6454;

    // 0x1423b37af: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3415;

    // 0x1423b37bd: add rax, rcx
    rax = v6495;

    // 0x1423b37cd: mov r9, qword ptr [rbp - 0x10]
    r9 = v4413;

    // 0x1423b37d5: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4597;

    // 0x1423b37df: sub rcx, rdx
    rcx = v6535;

    // 0x1423b37f7: add rcx, rax
    rcx = v6509;

    // 0x1423b37fa: mov r8, qword ptr [rbp - 0x28]
    r8 = v5252;

    // 0x1423b3801: sub r8, rdx
    r8 = v6577;

    // 0x1423b3804: sub r8, rsi
    r8 = v6585;

    // 0x1423b3814: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4840;

    // 0x1423b381c: sub r8, rax
    r8 = v6593;

    // 0x1423b3833: add rcx, rax
    rcx = v6635;

    // 0x1423b3843: mov r11, qword ptr [rbp - 0x48]
    r11 = v5069;

    // 0x1423b384b: add rax, rdx
    rax = v6653;

    // 0x1423b3856: mov r8, qword ptr [rbp - 0x120]
    r8 = v3760;

    // 0x1423b385d: mov rax, r8
    rax = v6686;

    // 0x1423b3878: add rcx, r8
    rcx = v6696;

    // 0x1423b387f: sub r8, rcx
    r8 = v6692;

    // 0x1423b388c: add rdx, r8
    rdx = v6718;

    // 0x1423b3894: sub r8, rdx
    r8 = v6710;

    // 0x1423b38a1: add rsi, r8
    rsi = v6740;

    // 0x1423b38a8: sub r8, rsi
    r8 = v6732;

    // 0x1423b38b5: add rdi, r8
    rdi = v6762;

    // 0x1423b38ca: sub r8, rdi
    r8 = v6754;

    // 0x1423b38cd: add r9, r8
    r9 = v6776;

    // 0x1423b38d4: sub r8, r9
    r8 = v6782;

    // 0x1423b38d7: mov r10, r9
    r10 = v6798;

    // 0x1423b38da: mov r9, r8
    r9 = v6802;

    // 0x1423b38e7: add r8, r9
    r8 = v6814;

    // 0x1423b38ee: add rax, qword ptr [rbp - 0xa0]
    rax = v2794;

    // 0x1423b38f5: add rax, rcx
    rax = v6828;

    // 0x1423b38f8: add rax, rdx
    rax = v6836;

    // 0x1423b38fb: add rax, rsi
    rax = v6844;

    // 0x1423b38fe: add rax, rdi
    rax = v6852;

    // 0x1423b3901: add rax, r10
    rax = v6860;

    // 0x1423b3904: add rax, r8
    rax = v6868;

    // 0x1423b391f: pop rbp
    rbp = v2057;

    // 0x140456822: mov rsp, r12
    rsp = v6216;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5444;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5528;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5595;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v5614;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v5643;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5734;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5854;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v5889;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6334;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6363;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6474;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14008fd80: mov rbx, r8
    rbx = v6934;

    // 0x14008fd83: mov rdi, rcx
    rdi = v6928;

    // 0x14008fd90: imul r8, rax
    r8 = t19;

    // 0x14008fd94: mov r15, r8
    r15 = v7187;

    // 0x14008fd97: shr r15, 0x20
    r15 = t20;

    // 0x14008fd9b: mov rcx, r8
    rcx = v7187;

    // 0x14008fd9e: shr rcx, 0x3c
    rcx = t21;

    // 0x14008fda2: shr r15, cl
    r15 = t22;

    // 0x14008fda5: mov rsi, rdx
    rsi = v6984;

    // 0x14008fda8: xor r15, r8
    r15 = t23;

    // 0x14008fdab: imul r15, rax
    r15 = t24;

    // 0x14008fdaf: xor r15, rbx
    r15 = t25;

    // 0x14008fdbc: imul rax, r15
    rax = t26;

    // 0x14008fdca: xor r8, rax
    r8 = t27;

    // 0x14008fdcd: xor r12d, r12d
    r12 = 0x0;

    // 0x14008fdd0: lea r14, [rsp + 0x30]
    r14 = 0x7fff001feec0;

    // 0x14008fdd5: mov rcx, r14
    rcx = v7258;

    // 0x14027c200: mov rax, rcx
    rax = v7260;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee00;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t28;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t29;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t30;
    *(uint8_t*)0x7fff001fee4e = t31;
    *(uint8_t*)0x7fff001fee4d = t32;
    *(uint8_t*)0x7fff001fee4c = t33;
    *(uint8_t*)0x7fff001fee4b = t34;
    *(uint8_t*)0x7fff001fee4a = t35;
    *(uint8_t*)0x7fff001fee49 = t36;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t37;
    *(uint8_t*)0x7fff001fee76 = t38;
    *(uint8_t*)0x7fff001fee75 = t39;
    *(uint8_t*)0x7fff001fee74 = t40;
    *(uint8_t*)0x7fff001fee73 = t41;
    *(uint8_t*)0x7fff001fee72 = t42;
    *(uint8_t*)0x7fff001fee71 = t43;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t44;
    *(uint8_t*)0x7fff001fee96 = t45;
    *(uint8_t*)0x7fff001fee95 = t46;
    *(uint8_t*)0x7fff001fee94 = t47;
    *(uint8_t*)0x7fff001fee93 = t48;
    *(uint8_t*)0x7fff001fee92 = t49;
    *(uint8_t*)0x7fff001fee91 = t50;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t51;
    *(uint8_t*)0x7fff001feece = t52;
    *(uint8_t*)0x7fff001feecd = t53;
    *(uint8_t*)0x7fff001feecc = t54;
    *(uint8_t*)0x7fff001feecb = t55;
    *(uint8_t*)0x7fff001feeca = t56;
    *(uint8_t*)0x7fff001feec9 = t57;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t58;
    *(uint8_t*)0x7fff001fee26 = t59;
    *(uint8_t*)0x7fff001fee25 = t60;
    *(uint8_t*)0x7fff001fee24 = t61;
    *(uint8_t*)0x7fff001fee23 = t62;
    *(uint8_t*)0x7fff001fee22 = t63;
    *(uint8_t*)0x7fff001fee21 = t64;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t65;
    *(uint8_t*)0x7fff001fef2e = t66;
    *(uint8_t*)0x7fff001fef2d = t67;
    *(uint8_t*)0x7fff001fef2c = t68;
    *(uint8_t*)0x7fff001fef2b = t69;
    *(uint8_t*)0x7fff001fef2a = t70;
    *(uint8_t*)0x7fff001fef29 = t71;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t72;
    *(uint8_t*)0x7fff001fef3e = t73;
    *(uint8_t*)0x7fff001fef3d = t74;
    *(uint8_t*)0x7fff001fef3c = t75;
    *(uint8_t*)0x7fff001fef3b = t76;
    *(uint8_t*)0x7fff001fef3a = t77;
    *(uint8_t*)0x7fff001fef39 = t78;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t79;
    *(uint8_t*)0x7fff001fef46 = t80;
    *(uint8_t*)0x7fff001fef45 = t81;
    *(uint8_t*)0x7fff001fef44 = t82;
    *(uint8_t*)0x7fff001fef43 = t83;
    *(uint8_t*)0x7fff001fef42 = t84;
    *(uint8_t*)0x7fff001fef41 = t85;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t86;
    *(uint8_t*)0x7fff001fef66 = t87;
    *(uint8_t*)0x7fff001fef65 = t88;
    *(uint8_t*)0x7fff001fef64 = t89;
    *(uint8_t*)0x7fff001fef63 = t90;
    *(uint8_t*)0x7fff001fef62 = t91;
    *(uint8_t*)0x7fff001fef61 = t92;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t93;
    *(uint8_t*)0x7fff001fef96 = t94;
    *(uint8_t*)0x7fff001fef95 = t95;
    *(uint8_t*)0x7fff001fef94 = t96;
    *(uint8_t*)0x7fff001fef93 = t97;
    *(uint8_t*)0x7fff001fef92 = t98;
    *(uint8_t*)0x7fff001fef91 = t99;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t100;
    *(uint8_t*)0x7fff001fef9e = t101;
    *(uint8_t*)0x7fff001fef9d = t102;
    *(uint8_t*)0x7fff001fef9c = t103;
    *(uint8_t*)0x7fff001fef9b = t104;
    *(uint8_t*)0x7fff001fef9a = t105;
    *(uint8_t*)0x7fff001fef99 = t106;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t107;
    *(uint8_t*)0x7fff001fefb6 = t108;
    *(uint8_t*)0x7fff001fefb5 = t109;
    *(uint8_t*)0x7fff001fefb4 = t110;
    *(uint8_t*)0x7fff001fefb3 = t111;
    *(uint8_t*)0x7fff001fefb2 = t112;
    *(uint8_t*)0x7fff001fefb1 = t113;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403991c1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141dd6c6b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141dd6c7c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1423b2ae5: push rbp
    *(uint8_t*)0x7fff001fee37 = t86;
    *(uint8_t*)0x7fff001fee36 = t87;
    *(uint8_t*)0x7fff001fee35 = t88;
    *(uint8_t*)0x7fff001fee34 = t89;
    *(uint8_t*)0x7fff001fee33 = t90;
    *(uint8_t*)0x7fff001fee32 = t91;
    *(uint8_t*)0x7fff001fee31 = t92;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1423b2b00: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x1423b2b28: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfc3d3f9734b0bed3;

    // 0x1423b2b32: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2835;

    // 0x1423b2b45: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xfc3d3f9734b0bed4;

    // 0x1423b2b4b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2867;

    // 0x1423b2ba2: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t114;
    *(uint8_t*)0x7fff001fedf6 = t115;
    *(uint8_t*)0x7fff001fedf5 = t116;
    *(uint8_t*)0x7fff001fedf4 = t117;
    *(uint8_t*)0x7fff001fedf3 = t118;
    *(uint8_t*)0x7fff001fedf2 = t119;
    *(uint8_t*)0x7fff001fedf1 = t120;
    *(uint64_t*)0x7fff001fedf0 = v2951;

    // 0x1423b2bd3: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xa31d7a3b215d455d;

    // 0x1423b2bda: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3022;

    // 0x1423b2bea: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xa31d7a3b215d455e;

    // 0x1423b2bf0: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3052;

    // 0x1423b2c0d: cmp r15, r9
    *(bytes<0>*)<sym> = 0x8afd1efe537d20d2;

    // 0x1423b2c17: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3097;

    // 0x1423b2d26: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0x8a;
    *(uint8_t*)0x7fff001fecfe = 0xaa;
    *(uint8_t*)0x7fff001fecfd = 0xd1;
    *(uint8_t*)0x7fff001fecfc = 0x78;
    *(uint8_t*)0x7fff001fecfb = 0x85;
    *(uint8_t*)0x7fff001fecfa = 0xe1;
    *(uint8_t*)0x7fff001fecf9 = 0x25;
    *(uint64_t*)0x7fff001fecf8 = v3415;

    // 0x1423b2d67: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x1423b2d72: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x8b;
    *(uint8_t*)0x7fff001fed86 = 0x38;
    *(uint8_t*)0x7fff001fed85 = 0x6a;
    *(uint8_t*)0x7fff001fed84 = 0xdd;
    *(uint8_t*)0x7fff001fed83 = 0xaa;
    *(uint8_t*)0x7fff001fed82 = 0x63;
    *(uint8_t*)0x7fff001fed81 = 0xb1;
    *(uint64_t*)0x7fff001fed80 = v3510;

    // 0x1423b2d7e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t121;
    *(uint8_t*)0x7fff001fee06 = t122;
    *(uint8_t*)0x7fff001fee05 = t123;
    *(uint8_t*)0x7fff001fee04 = t124;
    *(uint8_t*)0x7fff001fee03 = t125;
    *(uint8_t*)0x7fff001fee02 = t126;
    *(uint8_t*)0x7fff001fee01 = t127;
    *(uint64_t*)0x7fff001fee00 = v3523;

    // 0x1423b2d87: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t128;
    *(uint8_t*)0x7fff001fed2e = t129;
    *(uint8_t*)0x7fff001fed2d = t130;
    *(uint8_t*)0x7fff001fed2c = t131;
    *(uint8_t*)0x7fff001fed2b = t132;
    *(uint8_t*)0x7fff001fed2a = t133;
    *(uint8_t*)0x7fff001fed29 = t134;
    *(uint64_t*)0x7fff001fed28 = v3536;

    // 0x1423b2d98: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t135;
    *(uint8_t*)0x7fff001fed06 = t136;
    *(uint8_t*)0x7fff001fed05 = t137;
    *(uint8_t*)0x7fff001fed04 = t138;
    *(uint8_t*)0x7fff001fed03 = t139;
    *(uint8_t*)0x7fff001fed02 = t140;
    *(uint8_t*)0x7fff001fed01 = t141;
    *(uint64_t*)0x7fff001fed00 = v3551;

    // 0x1423b2da7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t142;
    *(uint8_t*)0x7fff001fee1e = t143;
    *(uint8_t*)0x7fff001fee1d = t144;
    *(uint8_t*)0x7fff001fee1c = t145;
    *(uint8_t*)0x7fff001fee1b = t146;
    *(uint8_t*)0x7fff001fee1a = t147;
    *(uint8_t*)0x7fff001fee19 = t148;
    *(uint64_t*)0x7fff001fee18 = v3564;

    // 0x1423b2db3: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t149;
    *(uint8_t*)0x7fff001fed26 = t150;
    *(uint8_t*)0x7fff001fed25 = t151;
    *(uint8_t*)0x7fff001fed24 = t152;
    *(uint8_t*)0x7fff001fed23 = t153;
    *(uint8_t*)0x7fff001fed22 = t154;
    *(uint8_t*)0x7fff001fed21 = t155;
    *(uint64_t*)0x7fff001fed20 = v3577;

    // 0x1423b2dc2: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t156;
    *(uint8_t*)0x7fff001fed3e = t157;
    *(uint8_t*)0x7fff001fed3d = t158;
    *(uint8_t*)0x7fff001fed3c = t159;
    *(uint8_t*)0x7fff001fed3b = t160;
    *(uint8_t*)0x7fff001fed3a = t161;
    *(uint8_t*)0x7fff001fed39 = t162;
    *(uint64_t*)0x7fff001fed38 = v3590;

    // 0x1423b2dd1: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t163;
    *(uint8_t*)0x7fff001fed1e = t164;
    *(uint8_t*)0x7fff001fed1d = t165;
    *(uint8_t*)0x7fff001fed1c = t166;
    *(uint8_t*)0x7fff001fed1b = t167;
    *(uint8_t*)0x7fff001fed1a = t168;
    *(uint8_t*)0x7fff001fed19 = t169;
    *(uint64_t*)0x7fff001fed18 = v3603;

    // 0x1423b2de0: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t170;
    *(uint8_t*)0x7fff001fee16 = t171;
    *(uint8_t*)0x7fff001fee15 = t172;
    *(uint8_t*)0x7fff001fee14 = t173;
    *(uint8_t*)0x7fff001fee13 = t174;
    *(uint8_t*)0x7fff001fee12 = t175;
    *(uint8_t*)0x7fff001fee11 = t176;
    *(uint64_t*)0x7fff001fee10 = v3616;

    // 0x1423b2dec: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3629;

    // 0x1423b2dfb: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3642;

    // 0x1423b2e0a: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t177;
    *(uint8_t*)0x7fff001fed0e = t178;
    *(uint8_t*)0x7fff001fed0d = t179;
    *(uint8_t*)0x7fff001fed0c = t180;
    *(uint8_t*)0x7fff001fed0b = t181;
    *(uint8_t*)0x7fff001fed0a = t182;
    *(uint8_t*)0x7fff001fed09 = t183;
    *(uint64_t*)0x7fff001fed08 = v3655;

    // 0x1423b2e1b: mov qword ptr [rcx + rdx], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xfd;
    *(uint64_t*)0x7fff001ff008 = v2970;

    // 0x1423b2e35: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9f3c4f4efe2c44de;

    // 0x1423b2e69: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3760;

    // 0x1423b2ef2: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v3549;

    // 0x1423b2f51: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4035;

    // 0x1423b2f77: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4078;

    // 0x1423b3075: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x31;
    *(uint8_t*)0x7fff001fed4e = 0x8b;
    *(uint8_t*)0x7fff001fed4d = 0x8c;
    *(uint8_t*)0x7fff001fed4c = 0x9c;
    *(uint8_t*)0x7fff001fed4b = 0x24;
    *(uint8_t*)0x7fff001fed4a = 0xdc;
    *(uint8_t*)0x7fff001fed49 = 0x9;
    *(uint64_t*)0x7fff001fed48 = v2807;

    // 0x1423b308c: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4413;

    // 0x1423b30a7: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3181;

    // 0x1423b30e0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb0e70558d01ed04;

    // 0x1423b3131: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0xd8;
    *(uint8_t*)0x7fff001fed36 = 0x21;
    *(uint8_t*)0x7fff001fed35 = 0xbe;
    *(uint8_t*)0x7fff001fed34 = 0x8e;
    *(uint8_t*)0x7fff001fed33 = 0x8d;
    *(uint8_t*)0x7fff001fed32 = 0x5f;
    *(uint8_t*)0x7fff001fed31 = 0xc9;
    *(uint64_t*)0x7fff001fed30 = v4597;

    // 0x1423b313e: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4194;

    // 0x1423b314b: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4430;

    // 0x1423b31c1: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4773;

    // 0x1423b31cb: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4544;

    // 0x1423b31fe: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4840;

    // 0x1423b3211: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b321a: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4883;

    // 0x1423b325a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b3261: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1423b32a7: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b32b2: mov dword ptr [rbp - 0x54], ecx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint32_t*)0x7fff001feddc = 0x1;

    // 0x1423b32bc: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5069;

    // 0x1423b32c7: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5094;

    // 0x1423b3301: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t184;
    *(uint8_t*)0x7fff001fee1e = t185;
    *(uint8_t*)0x7fff001fee1d = t186;
    *(uint8_t*)0x7fff001fee1c = t187;
    *(uint8_t*)0x7fff001fee1b = t188;
    *(uint8_t*)0x7fff001fee1a = t189;
    *(uint8_t*)0x7fff001fee19 = t190;
    *(uint64_t*)0x7fff001fee18 = v5176;

    // 0x1423b3342: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5252;

    // 0x1423b33c9: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5422;

    // 0x1423b33e4: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x47;
    *(uint8_t*)0x7fff001fedfe = 0xec;
    *(uint8_t*)0x7fff001fedfd = 0xae;
    *(uint8_t*)0x7fff001fedfc = 0x6;
    *(uint8_t*)0x7fff001fedfb = 0xb8;
    *(uint8_t*)0x7fff001fedfa = 0x64;
    *(uint8_t*)0x7fff001fedf9 = 0xa6;
    *(uint64_t*)0x7fff001fedf8 = v5462;

    // 0x1423b33ef: mov qword ptr [r11], r8
    *(uint64_t*)0x7fff001fee40 = v5462;

    // 0x1423b33f2: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t191;
    *(uint8_t*)0x7fff001fee4e = t192;
    *(uint8_t*)0x7fff001fee4d = t193;
    *(uint8_t*)0x7fff001fee4c = t194;
    *(uint8_t*)0x7fff001fee4b = t195;
    *(uint8_t*)0x7fff001fee4a = t196;
    *(uint8_t*)0x7fff001fee49 = t197;
    *(uint64_t*)0x7fff001fee48 = v5444;

    // 0x1423b340e: mov qword ptr [r11 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t198;
    *(uint8_t*)0x7fff001fee76 = t199;
    *(uint8_t*)0x7fff001fee75 = t200;
    *(uint8_t*)0x7fff001fee74 = t201;
    *(uint8_t*)0x7fff001fee73 = t202;
    *(uint8_t*)0x7fff001fee72 = t203;
    *(uint8_t*)0x7fff001fee71 = t204;
    *(uint64_t*)0x7fff001fee70 = v5528;

    // 0x1423b3460: mov qword ptr [r11 + 0x48], r10
    *(uint64_t*)0x7fff001fee88 = v5595;

    // 0x1423b3468: mov qword ptr [r11 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t205;
    *(uint8_t*)0x7fff001feece = t206;
    *(uint8_t*)0x7fff001feecd = t207;
    *(uint8_t*)0x7fff001feecc = t208;
    *(uint8_t*)0x7fff001feecb = t209;
    *(uint8_t*)0x7fff001feeca = t210;
    *(uint8_t*)0x7fff001feec9 = t211;
    *(uint64_t*)0x7fff001feec8 = v5614;

    // 0x1423b3492: mov qword ptr [r11 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t212;
    *(uint8_t*)0x7fff001fef2e = t213;
    *(uint8_t*)0x7fff001fef2d = t214;
    *(uint8_t*)0x7fff001fef2c = t215;
    *(uint8_t*)0x7fff001fef2b = t216;
    *(uint8_t*)0x7fff001fef2a = t217;
    *(uint8_t*)0x7fff001fef29 = t218;
    *(uint64_t*)0x7fff001fef28 = v5643;

    // 0x1423b34ee: mov qword ptr [r15 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5734;

    // 0x1423b355a: mov qword ptr [r15 + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = t219;
    *(uint8_t*)0x7fff001fef46 = t220;
    *(uint8_t*)0x7fff001fef45 = t221;
    *(uint8_t*)0x7fff001fef44 = t222;
    *(uint8_t*)0x7fff001fef43 = t223;
    *(uint8_t*)0x7fff001fef42 = t224;
    *(uint8_t*)0x7fff001fef41 = t225;
    *(uint64_t*)0x7fff001fef40 = v5854;

    // 0x1423b35a4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t226;
    *(uint8_t*)0x7fff001fee1e = t227;
    *(uint8_t*)0x7fff001fee1d = t228;
    *(uint8_t*)0x7fff001fee1c = t229;
    *(uint8_t*)0x7fff001fee1b = t230;
    *(uint8_t*)0x7fff001fee1a = t231;
    *(uint8_t*)0x7fff001fee19 = t232;
    *(uint64_t*)0x7fff001fee18 = v5909;

    // 0x1423b35ba: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t233;
    *(uint8_t*)0x7fff001fee16 = t234;
    *(uint8_t*)0x7fff001fee15 = t235;
    *(uint8_t*)0x7fff001fee14 = t236;
    *(uint8_t*)0x7fff001fee13 = t237;
    *(uint8_t*)0x7fff001fee12 = t238;
    *(uint8_t*)0x7fff001fee11 = t239;
    *(uint64_t*)0x7fff001fee10 = v5930;

    // 0x1423b35e6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5963;

    // 0x1423b36ca: mov qword ptr [r12 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t240;
    *(uint8_t*)0x7fff001fef66 = t241;
    *(uint8_t*)0x7fff001fef65 = t242;
    *(uint8_t*)0x7fff001fef64 = t243;
    *(uint8_t*)0x7fff001fef63 = t244;
    *(uint8_t*)0x7fff001fef62 = t245;
    *(uint8_t*)0x7fff001fef61 = t246;
    *(uint64_t*)0x7fff001fef60 = v5889;

    // 0x1423b372d: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t247;
    *(uint8_t*)0x7fff001fef96 = t248;
    *(uint8_t*)0x7fff001fef95 = t249;
    *(uint8_t*)0x7fff001fef94 = t250;
    *(uint8_t*)0x7fff001fef93 = t251;
    *(uint8_t*)0x7fff001fef92 = t252;
    *(uint8_t*)0x7fff001fef91 = t253;
    *(uint64_t*)0x7fff001fef90 = v6334;

    // 0x1423b373f: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t254;
    *(uint8_t*)0x7fff001fef9e = t255;
    *(uint8_t*)0x7fff001fef9d = t256;
    *(uint8_t*)0x7fff001fef9c = t257;
    *(uint8_t*)0x7fff001fef9b = t258;
    *(uint8_t*)0x7fff001fef9a = t259;
    *(uint8_t*)0x7fff001fef99 = t260;
    *(uint64_t*)0x7fff001fef98 = v6363;

    // 0x1423b3755: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v6384;

    // 0x1423b375d: mov qword ptr [r12 + 0x168], rcx
    *(uint64_t*)0x7fff001fefa8 = v6392;

    // 0x1423b379d: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t261;
    *(uint8_t*)0x7fff001fefb6 = t262;
    *(uint8_t*)0x7fff001fefb5 = t263;
    *(uint8_t*)0x7fff001fefb4 = t264;
    *(uint8_t*)0x7fff001fefb3 = t265;
    *(uint8_t*)0x7fff001fefb2 = t266;
    *(uint8_t*)0x7fff001fefb1 = t267;
    *(uint64_t*)0x7fff001fefb0 = v6474;

    // 0x1423b384e: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6667;

    // 0x140456825: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x68;
    *(uint64_t*)0x7fff001fee38 = 0x14045682a;

    // 0x140456832: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x68;
    *(uint64_t*)0x7fff001feff8 = 0x140456836;

    // 0x14008fd40: push r15
    *(uint8_t*)0x7fff001feff7 = t268;
    *(uint8_t*)0x7fff001feff6 = t269;
    *(uint8_t*)0x7fff001feff5 = t270;
    *(uint8_t*)0x7fff001feff4 = t271;
    *(uint8_t*)0x7fff001feff3 = t272;
    *(uint8_t*)0x7fff001feff2 = t273;
    *(uint8_t*)0x7fff001feff1 = t274;
    *(uint64_t*)0x7fff001feff0 = v6964;

    // 0x14008fd42: push r14
    *(uint8_t*)0x7fff001fefef = t275;
    *(uint8_t*)0x7fff001fefee = t276;
    *(uint8_t*)0x7fff001fefed = t277;
    *(uint8_t*)0x7fff001fefec = t278;
    *(uint8_t*)0x7fff001fefeb = t279;
    *(uint8_t*)0x7fff001fefea = t280;
    *(uint8_t*)0x7fff001fefe9 = t281;
    *(uint64_t*)0x7fff001fefe8 = v6940;

    // 0x14008fd44: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v6938;

    // 0x14008fd46: push rsi
    *(uint8_t*)0x7fff001fefdf = t282;
    *(uint8_t*)0x7fff001fefde = t283;
    *(uint8_t*)0x7fff001fefdd = t284;
    *(uint8_t*)0x7fff001fefdc = t285;
    *(uint8_t*)0x7fff001fefdb = t286;
    *(uint8_t*)0x7fff001fefda = t287;
    *(uint8_t*)0x7fff001fefd9 = t288;
    *(uint64_t*)0x7fff001fefd8 = v6948;

    // 0x14008fd47: push rdi
    *(uint8_t*)0x7fff001fefd7 = t289;
    *(uint8_t*)0x7fff001fefd6 = t290;
    *(uint8_t*)0x7fff001fefd5 = t291;
    *(uint8_t*)0x7fff001fefd4 = t292;
    *(uint8_t*)0x7fff001fefd3 = t293;
    *(uint8_t*)0x7fff001fefd2 = t294;
    *(uint8_t*)0x7fff001fefd1 = t295;
    *(uint64_t*)0x7fff001fefd0 = v6980;

    // 0x14008fd48: push rbx
    *(uint8_t*)0x7fff001fefcf = t296;
    *(uint8_t*)0x7fff001fefce = t297;
    *(uint8_t*)0x7fff001fefcd = t298;
    *(uint8_t*)0x7fff001fefcc = t299;
    *(uint8_t*)0x7fff001fefcb = t300;
    *(uint8_t*)0x7fff001fefca = t301;
    *(uint8_t*)0x7fff001fefc9 = t302;
    *(uint64_t*)0x7fff001fefc8 = v6978;

    // 0x14008fd50: movdqa xmmword ptr [rsp + 0x120], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14008fd5a: movdqa xmmword ptr [rsp + 0x110], xmm9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14008fd64: movdqa xmmword ptr [rsp + 0x100], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14008fd6e: movdqa xmmword ptr [rsp + 0xf0], xmm7
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14008fd77: movdqa xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14008fdda: call 0x14027c200
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x8;
    *(uint8_t*)0x7fff001fee89 = 0xfd;
    *(uint64_t*)0x7fff001fee88 = 0x14008fddf;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t303;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t304;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee87 = t305;
    *(uint8_t*)0x7fff001fee86 = t306;
    *(uint8_t*)0x7fff001fee85 = t307;
    *(uint8_t*)0x7fff001fee84 = t308;
    *(uint8_t*)0x7fff001fee83 = t309;
    *(uint8_t*)0x7fff001fee82 = t310;
    *(uint8_t*)0x7fff001fee81 = t311;
    *(uint64_t*)0x7fff001fee80 = v7183;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x1;
    *(uint8_t*)0x7fff001fee7b = 0x40;
    *(uint8_t*)0x7fff001fee7a = 0x27;
    *(uint8_t*)0x7fff001fee79 = 0xc3;
    *(uint64_t*)0x7fff001fee78 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee77 = 0x1;
    *(uint8_t*)0x7fff001fee76 = 0x1;
    *(uint8_t*)0x7fff001fee75 = 0x1;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x1;
    *(uint8_t*)0x7fff001fee72 = 0x1;
    *(uint8_t*)0x7fff001fee71 = 0x1;
    *(uint64_t*)0x7fff001fee70 = v7285;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee6f = t312;
    *(uint8_t*)0x7fff001fee6e = t313;
    *(uint8_t*)0x7fff001fee6d = t314;
    *(uint8_t*)0x7fff001fee6c = t315;
    *(uint8_t*)0x7fff001fee6b = t316;
    *(uint8_t*)0x7fff001fee6a = t317;
    *(uint8_t*)0x7fff001fee69 = t318;
    *(uint64_t*)0x7fff001fee68 = v7244;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v7287;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x7f;
    *(uint8_t*)0x7fff001fee5c = 0xff;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x1f;
    *(uint8_t*)0x7fff001fee59 = 0xee;
    *(uint64_t*)0x7fff001fee58 = v7260;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x7f;
    *(uint8_t*)0x7fff001fee54 = 0xff;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x1f;
    *(uint8_t*)0x7fff001fee51 = 0xee;
    *(uint64_t*)0x7fff001fee50 = v7281;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x27;
    *(uint8_t*)0x7fff001fee19 = 0xc3;
    *(uint64_t*)0x7fff001fee18 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee17 = t319;
    *(uint8_t*)0x7fff001fee16 = t320;
    *(uint8_t*)0x7fff001fee15 = t321;
    *(uint8_t*)0x7fff001fee14 = t322;
    *(uint8_t*)0x7fff001fee13 = t323;
    *(uint8_t*)0x7fff001fee12 = t324;
    *(uint8_t*)0x7fff001fee11 = t325;
    *(uint64_t*)0x7fff001fee10 = v7181;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x3;
    *(uint8_t*)0x7fff001fee01 = 0x6;
    *(uint32_t*)0x7fff001fee00 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee07 = 0x2;
    *(uint8_t*)0x7fff001fee06 = 0x10;
    *(uint8_t*)0x7fff001fee05 = 0x8;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee0b = 0x7f;
    *(uint8_t*)0x7fff001fee0a = 0xba;
    *(uint8_t*)0x7fff001fee09 = 0xe3;
    *(uint32_t*)0x7fff001fee08 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee0f = 0xbf;
    *(uint8_t*)0x7fff001fee0e = 0xeb;
    *(uint8_t*)0x7fff001fee0d = 0xfb;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint32_t*)0x7fff001fee0c = 0xbfebfbff;
```
