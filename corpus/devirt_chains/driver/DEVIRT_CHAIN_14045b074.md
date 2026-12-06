# Devirtualized pseudocode — chain driver_14045b074

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045b074` |
| seed | `0x14a103565fd1ed02` |
| insns_emulated | `4000` |
| expected_insns | `1222` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xddebbf487d8026c3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1167 |
| raw mem_writes | 6525 |
| stmts after lifting | 7692 |
| constant-only writes before fold | 6890 |
| constant-only writes after fold  | 6890 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 6292 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0xddebbf487d80118b
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xddebbf487d8026c5
```

## CSE common sub-expressions

```
    t1 = (v3038 + v3008)
    t2 = (v6748 * v6750)
    t3 = (v6752 + v6756)
    t4 = (v6786 * v6750)
    t5 = (v6750 - v6792)
    t6 = (v6802 - v6782)
    t7 = (v6810 + v6818)
    t8 = (v6788 + v6756)
    t9 = (v6844 - v6782)
   t10 = (v6852 - v6782)
   t11 = (v6860 + v6782)
   t12 = (v6991 + v6983)
   t13 = (v7026 * v7028)
   t14 = (v7051 * v7049)
   t15 = (v7053 + v7030)
   t16 = (v7045 * v7024)
   t17 = (v7069 * v7028)
   t18 = (v7083 * v7028)
   t19 = (v7085 + v7065)
   t20 = (v7128 * v7049)
   t21 = (v7075 + v7120)
   t22 = (v7130 + v7120)
   t23 = zext<?>(v7335)
   t24 = zext<?>(v7338)
   t25 = zext<?>(v7346)
   t26 = zext<?>(v7357)
   t27 = zext<?>(v7362)
   t28 = zext<?>(v7370)
   t29 = zext<?>(v7379)
   t30 = zext<?>(v7382)
   t31 = zext<?>(v7391)
   t32 = (v7399 >> 0x1a)
   t33 = (v7408 >> 0x19)
   t34 = zext<?>(v7417)
   t35 = concat(0x0, ((v7434 == 1) ? 0x1 : 0x0))
   t36 = concat(0x0, (((~(v7451) & ~(v7455)) == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v7459)
   t38 = zext<?>(v7470)
   t39 = zext<?>(v7475)
   t40 = zext<?>(v7483)
   t41 = zext<?>(v7492)
   t42 = zext<?>(v7501)
   t43 = (v7493 << 0x1a)
   t44 = (v7392 | v7509)
   t45 = (v7523 >> 0x34)
   t46 = (v7532 >> 0x33)
   t47 = zext<?>(v7541)
   t48 = concat(0x0, ((v7558 == 1) ? 0x1 : 0x0))
   t49 = concat(0x0, ((v7578 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v7582)
   t51 = zext<?>(v7590)
   t52 = concat(0x0, (((~(v7607) & ~(v7611)) == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v7615)
   t54 = zext<?>(v7624)
   t55 = concat(0x0, ((v7645 == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v7649)
   t57 = zext<?>(v7657)
   t58 = zext<?>(v7665)
   t59 = zext<?>(v7673)
   t60 = zext<?>(v7682)
   t61 = (v7691 & v7516)
   t62 = zext<?>(v7700)
   t63 = (v7701 << 0x34)
   t64 = (v7693 | v7709)
   t65 = (v7775 - v7716)
   t66 = (v7791 * v7793)
   t67 = (v7807 * v7805)
   t68 = (v7809 + v7795)
   t69 = (v7801 * v7789)
   t70 = (v7825 * v7793)
   t71 = (v7793 * v7805)
   t72 = (v7827 + v7821)
   t73 = (v7831 + v7821)
   t74 = (v8143 * v8145)
   t75 = (v8159 * v8157)
   t76 = (v8161 + v8147)
   t77 = (v8153 * v8141)
   t78 = (v8177 * v8145)
   t79 = (v8145 * v8157)
   t80 = (v8179 + v8173)
   t81 = (v8183 + v8173)
   t82 = (v8237 * v8239)
   t83 = (v8241 - v7716)
   t84 = (v7785 + v7716)
   t85 = (v8275 & v8273)
   t86 = (v8277 + v8277)
   t87 = (v7333 + v8273)
   t88 = (v8292 - v8284)
   t89 = (v8294 & v8304)
   t90 = (v8296 & v8304)
   t91 = (v8320 * v8239)
   t92 = (v8322 - v8265)
   t93 = (v8324 - v8265)
   t94 = (v8340 - v8336)
   t95 = (v8360 >> 0x23)
   t96 = (v7333 >> 0x22)
   t97 = zext<?>(v8376)
   t98 = concat(0x0, (((~(v8393) & ~(v8397)) == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v8401)
  t100 = zext<?>(v8517)
  t101 = zext<?>(v8526)
  t102 = zext<?>(v8535)
  t103 = (v8536 << 0x23)
  t104 = (v8313 - v8265)
  t105 = (v8551 + v8544)
  t106 = (v8559 - v8336)
  t107 = (v8265 + v8575)
  t108 = (v8328 - v8575)
  t109 = extract<63:56>(v2048)
  t110 = extract<55:48>(v2048)
  t111 = extract<47:40>(v2048)
  t112 = extract<39:32>(v2048)
  t113 = extract<31:24>(v2048)
  t114 = extract<23:16>(v2048)
  t115 = extract<15:8>(v2048)
  t116 = extract<63:56>(v2050)
  t117 = extract<55:48>(v2050)
  t118 = extract<47:40>(v2050)
  t119 = extract<39:32>(v2050)
  t120 = extract<31:24>(v2050)
  t121 = extract<23:16>(v2050)
  t122 = extract<15:8>(v2050)
  t123 = extract<63:56>(v2054)
  t124 = extract<55:48>(v2054)
  t125 = extract<47:40>(v2054)
  t126 = extract<39:32>(v2054)
  t127 = extract<31:24>(v2054)
  t128 = extract<23:16>(v2054)
  t129 = extract<15:8>(v2054)
  t130 = extract<63:56>(v2058)
  t131 = extract<55:48>(v2058)
  t132 = extract<47:40>(v2058)
  t133 = extract<39:32>(v2058)
  t134 = extract<31:24>(v2058)
  t135 = extract<23:16>(v2058)
  t136 = extract<15:8>(v2058)
  t137 = extract<63:56>(v2056)
  t138 = extract<55:48>(v2056)
  t139 = extract<47:40>(v2056)
  t140 = extract<39:32>(v2056)
  t141 = extract<31:24>(v2056)
  t142 = extract<23:16>(v2056)
  t143 = extract<15:8>(v2056)
  t144 = extract<63:56>(v2051)
  t145 = extract<55:48>(v2051)
  t146 = extract<47:40>(v2051)
  t147 = extract<39:32>(v2051)
  t148 = extract<31:24>(v2051)
  t149 = extract<23:16>(v2051)
  t150 = extract<15:8>(v2051)
  t151 = extract<63:56>(v2053)
  t152 = extract<55:48>(v2053)
  t153 = extract<47:40>(v2053)
  t154 = extract<39:32>(v2053)
  t155 = extract<31:24>(v2053)
  t156 = extract<23:16>(v2053)
  t157 = extract<15:8>(v2053)
  t158 = extract<63:56>(v2055)
  t159 = extract<55:48>(v2055)
  t160 = extract<47:40>(v2055)
  t161 = extract<39:32>(v2055)
  t162 = extract<31:24>(v2055)
  t163 = extract<23:16>(v2055)
  t164 = extract<15:8>(v2055)
  t165 = extract<63:56>(v2057)
  t166 = extract<55:48>(v2057)
  t167 = extract<47:40>(v2057)
  t168 = extract<39:32>(v2057)
  t169 = extract<31:24>(v2057)
  t170 = extract<23:16>(v2057)
  t171 = extract<15:8>(v2057)
  t172 = extract<63:56>(v2403)
  t173 = extract<55:48>(v2403)
  t174 = extract<47:40>(v2403)
  t175 = extract<39:32>(v2403)
  t176 = extract<31:24>(v2403)
  t177 = extract<23:16>(v2403)
  t178 = extract<15:8>(v2403)
  t179 = extract<63:56>(v2059)
  t180 = extract<55:48>(v2059)
  t181 = extract<47:40>(v2059)
  t182 = extract<39:32>(v2059)
  t183 = extract<31:24>(v2059)
  t184 = extract<23:16>(v2059)
  t185 = extract<15:8>(v2059)
  t186 = extract<63:56>(v2049)
  t187 = extract<55:48>(v2049)
  t188 = extract<47:40>(v2049)
  t189 = extract<39:32>(v2049)
  t190 = extract<31:24>(v2049)
  t191 = extract<23:16>(v2049)
  t192 = extract<15:8>(v2049)
  t193 = extract<63:56>(v3040)
  t194 = extract<55:48>(v3040)
  t195 = extract<47:40>(v3040)
  t196 = extract<39:32>(v3040)
  t197 = extract<31:24>(v3040)
  t198 = extract<23:16>(v3040)
  t199 = extract<15:8>(v3040)
  t200 = extract<63:56>(v3072)
  t201 = extract<55:48>(v3072)
  t202 = extract<47:40>(v3072)
  t203 = extract<39:32>(v3072)
  t204 = extract<31:24>(v3072)
  t205 = extract<23:16>(v3072)
  t206 = extract<15:8>(v3072)
  t207 = extract<63:56>(v3085)
  t208 = extract<55:48>(v3085)
  t209 = extract<47:40>(v3085)
  t210 = extract<39:32>(v3085)
  t211 = extract<31:24>(v3085)
  t212 = extract<23:16>(v3085)
  t213 = extract<15:8>(v3085)
  t214 = extract<63:56>(v3111)
  t215 = extract<55:48>(v3111)
  t216 = extract<47:40>(v3111)
  t217 = extract<39:32>(v3111)
  t218 = extract<31:24>(v3111)
  t219 = extract<23:16>(v3111)
  t220 = extract<15:8>(v3111)
  t221 = extract<63:56>(v3137)
  t222 = extract<55:48>(v3137)
  t223 = extract<47:40>(v3137)
  t224 = extract<39:32>(v3137)
  t225 = extract<31:24>(v3137)
  t226 = extract<23:16>(v3137)
  t227 = extract<15:8>(v3137)
  t228 = extract<63:56>(v3150)
  t229 = extract<55:48>(v3150)
  t230 = extract<47:40>(v3150)
  t231 = extract<39:32>(v3150)
  t232 = extract<31:24>(v3150)
  t233 = extract<23:16>(v3150)
  t234 = extract<15:8>(v3150)
  t235 = extract<63:56>(v3163)
  t236 = extract<55:48>(v3163)
  t237 = extract<47:40>(v3163)
  t238 = extract<39:32>(v3163)
  t239 = extract<31:24>(v3163)
  t240 = extract<23:16>(v3163)
  t241 = extract<15:8>(v3163)
  t242 = extract<63:56>(v7005)
  t243 = extract<55:48>(v7005)
  t244 = extract<47:40>(v7005)
  t245 = extract<39:32>(v7005)
  t246 = extract<31:24>(v7005)
  t247 = extract<23:16>(v7005)
  t248 = extract<15:8>(v7005)
  t249 = extract<63:56>(v7187)
  t250 = extract<55:48>(v7187)
  t251 = extract<47:40>(v7187)
  t252 = extract<39:32>(v7187)
  t253 = extract<31:24>(v7187)
  t254 = extract<23:16>(v7187)
  t255 = extract<15:8>(v7187)
  t256 = extract<31:0>(v7333)
  t257 = (v7335 & 0x1bd717e)
  t258 = (v7338 + v7338)
  t259 = extract<31:0>((v7333 + v7355))
  t260 = (v7357 & 0x3ffffff)
  t261 = -(v7346)
  t262 = extract<31:0>((v7333 + v7371))
  t263 = (v7379 + 0x3bd717e)
  t264 = (v7382 & 0x3ffffff)
  t265 = (extract<31:0>(v7410) & 0x182ecd7)
  t266 = (v7362 - 0x3bd717e)
  t267 = (v7391 - v7362)
  t268 = (extract<31:0>(v7401) + extract<31:0>(v7440))
  t269 = extract<31:0>((v7460 + v7468))
  t270 = (v7470 & 0x3ffffff)
  t271 = (v7470 - v7417)
  t272 = (v7483 - extract<31:0>(v7457))
  t273 = (0x3ffffff & v7492)
  t274 = (extract<31:0>(v7534) & 0x79e)
  t275 = (v7475 - 0xc1766b)
  t276 = (v7459 & 0x3ffffff)
  t277 = (extract<31:0>(v7580) & extract<31:0>(v7440))
  t278 = (v7582 | extract<31:0>(v7564))
  t279 = (v7501 - v7475)
  t280 = (v7417 + extract<31:0>(v7457))
  t281 = -(v7615)
  t282 = (v7624 & 0x3ffffff)
  t283 = (extract<31:0>(v7647) & extract<31:0>(v7457))
  t284 = (v7649 | extract<31:0>(v7613))
  t285 = (v7657 | v7541)
  t286 = (v7590 + extract<31:0>(v7525))
  t287 = (v7673 - v7665)
  t288 = (v7682 + 0xbcf)
  t289 = extract<63:56>(v7877)
  t290 = extract<55:48>(v7877)
  t291 = extract<47:40>(v7877)
  t292 = extract<39:32>(v7877)
  t293 = extract<31:24>(v7877)
  t294 = extract<23:16>(v7877)
  t295 = extract<15:8>(v7877)
  t296 = (extract<31:0>(v8369) & 0xef32b0)
  t297 = (v8313 - v8306)
  t298 = (extract<31:0>(v8399) | v8376)
  t299 = (v8306 - v8273)
  t300 = extract<63:56>(v8432)
  t301 = extract<55:48>(v8432)
  t302 = extract<47:40>(v8432)
  t303 = extract<39:32>(v8432)
  t304 = extract<31:24>(v8432)
  t305 = extract<23:16>(v8432)
  t306 = extract<15:8>(v8432)
  t307 = extract<63:56>(v8445)
  t308 = extract<55:48>(v8445)
  t309 = extract<47:40>(v8445)
  t310 = extract<39:32>(v8445)
  t311 = extract<31:24>(v8445)
  t312 = extract<23:16>(v8445)
  t313 = extract<15:8>(v8445)
  t314 = extract<63:56>(v8257)
  t315 = extract<55:48>(v8257)
  t316 = extract<47:40>(v8257)
  t317 = extract<39:32>(v8257)
  t318 = extract<31:24>(v8257)
  t319 = extract<23:16>(v8257)
  t320 = extract<15:8>(v8257)
  t321 = extract<63:56>(v8482)
  t322 = extract<55:48>(v8482)
  t323 = extract<47:40>(v8482)
  t324 = extract<39:32>(v8482)
  t325 = extract<31:24>(v8482)
  t326 = extract<23:16>(v8482)
  t327 = extract<15:8>(v8482)
  t328 = extract<63:56>(v8229)
  t329 = extract<55:48>(v8229)
  t330 = extract<47:40>(v8229)
  t331 = extract<39:32>(v8229)
  t332 = extract<31:24>(v8229)
  t333 = extract<23:16>(v8229)
  t334 = extract<15:8>(v8229)
  t335 = (extract<31:0>(v8362) + zext<?>(v8411))
  t336 = (v8517 - v8401)
  t337 = (v8526 + 0x10779958)
  t338 = extract<63:56>(v8629)
  t339 = extract<55:48>(v8629)
  t340 = extract<47:40>(v8629)
  t341 = extract<39:32>(v8629)
  t342 = extract<31:24>(v8629)
  t343 = extract<23:16>(v8629)
  t344 = extract<15:8>(v8629)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140012b9d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1418ad12e: mov rbp, rsp
    rbp = v2770;

    // 0x1418ad138: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1418ad140: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1418ad15c: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x1418ad164: mov r10, r12
    r10 = v2673;

    // 0x1418ad16e: mov rdx, rcx
    rdx = v2792;

    // 0x1418ad187: mov r14, rax
    r14 = v2842;

    // 0x1418ad191: mov rax, r8
    rax = v2851;

    // 0x1418ad197: mov r13, rcx
    r13 = v2792;

    // 0x1418ad19a: mov rcx, rax
    rcx = v2855;

    // 0x1418ad1c1: add rcx, rdi
    rcx = v2899;

    // 0x1418ad1d1: mov rdi, rax
    rdi = v2855;

    // 0x1418ad1fc: add rdi, r9
    rdi = v2954;

    // 0x1418ad22e: mov r9, qword ptr [r10 + 0xf8]
    r9 = v2053;

    // 0x1418ad235: add r9, rsi
    r9 = t1;

    // 0x1418ad23c: mov rsi, qword ptr [r10]
    rsi = v2710;

    // 0x1418ad243: mov rsi, qword ptr [r10 + 8]
    rsi = v2048;

    // 0x1418ad24e: mov rsi, qword ptr [r10 + 0x30]
    rsi = v2050;

    // 0x1418ad25e: mov rsi, qword ptr [r10 + 0x88]
    rsi = v2058;

    // 0x1418ad26c: mov rsi, qword ptr [r10 + 0xc0]
    rsi = v2390;

    // 0x1418ad27a: mov rsi, qword ptr [r10 + 0xe8]
    rsi = v2051;

    // 0x1418ad285: mov rsi, qword ptr [r10 + 0x100]
    rsi = v2055;

    // 0x1418ad293: mov rsi, qword ptr [r10 + 0x170]
    rsi = v2049;

    // 0x1418ad2ad: mov rdi, rcx
    rdi = v3182;

    // 0x1418ad2d0: or rdi, r9
    rdi = v3197;

    // 0x1418ad2d3: mov r9, r8
    r9 = v2851;

    // 0x1418ad2e0: add r9, rdi
    r9 = v3244;

    // 0x1418ad2eb: mov rsi, r8
    rsi = v2851;

    // 0x1418ad2ee: sub rsi, rcx
    rsi = v3279;

    // 0x1418ad2f8: add rsi, rcx
    rsi = v3289;

    // 0x1418ad308: mov rdi, rax
    rdi = v2855;

    // 0x1418ad32f: add rdx, r9
    rdx = v3348;

    // 0x1418ad345: mov rsi, qword ptr [rdx + r12]
    rsi = v3176;

    // 0x1418ad350: mov rcx, rsi
    rcx = v3389;

    // 0x1418ad36e: or rsi, rdx
    rsi = v3413;

    // 0x1418ad37f: add r8, rsi
    r8 = v3465;

    // 0x1418ad3cb: imul r10, rsi
    r10 = v3569;

    // 0x1418ad3f3: mov rdi, rsi
    rdi = v3612;

    // 0x1418ad3fd: mov rcx, qword ptr [r8 + r12]
    rcx = v3176;

    // 0x1418ad40f: mov rdx, r12
    rdx = v3659;

    // 0x1418ad44a: add rdx, rsi
    rdx = v3729;

    // 0x1418ad451: sub rdx, rcx
    rdx = v3737;

    // 0x1418ad464: add r10, rcx
    r10 = v3767;

    // 0x1418ad46b: add r10, rax
    r10 = v3775;

    // 0x1418ad473: mov r15, r11
    r15 = v2815;

    // 0x1418ad476: mov rax, r11
    rax = v2815;

    // 0x1418ad47c: mov rcx, r11
    rcx = v2815;

    // 0x1418ad4a2: mov rdi, rdx
    rdi = v3855;

    // 0x1418ad4b0: add rdi, r13
    rdi = v3868;

    // 0x1418ad4ba: mov rbx, rsi
    rbx = v3880;

    // 0x1418ad4c1: add rbx, rdi
    rbx = v3872;

    // 0x1418ad53f: mov rcx, r9
    rcx = v3910;

    // 0x1418ad602: mov rax, qword ptr [rbp - 0x88]
    rax = v3124;

    // 0x1418ad609: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3837;

    // 0x1418ad62a: mov r9, qword ptr [rbp - 0x60]
    r9 = v2794;

    // 0x1418ad634: imul rdx, qword ptr [rbp - 8]
    rdx = v4456;

    // 0x1418ad659: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2813;

    // 0x1418ad661: add rax, rsi
    rax = v4515;

    // 0x1418ad697: imul rcx, rax
    rcx = v4569;

    // 0x1418ad6a2: mov r13, qword ptr [rbp - 0x78]
    r13 = v2815;

    // 0x1418ad6b3: mov r8, rdi
    r8 = v4610;

    // 0x1418ad6b6: xor r8, r10
    r8 = v4612;

    // 0x1418ad6bd: mov rdx, r8
    rdx = v4623;

    // 0x1418ad6c7: mov rax, r9
    rax = v4466;

    // 0x1418ad6d2: mov r9, r8
    r9 = v4623;

    // 0x1418ad6ed: mov rbx, rdi
    rbx = v4610;

    // 0x1418ad6f0: xor rbx, r11
    rbx = v4682;

    // 0x1418ad6f7: mov rdx, rbx
    rdx = v4693;

    // 0x1418ad6fe: mov r8, rbx
    r8 = v4693;

    // 0x1418ad724: mov r11, rdi
    r11 = v4610;

    // 0x1418ad727: xor r11, r10
    r11 = v4748;

    // 0x1418ad72e: mov rdx, r11
    rdx = v4759;

    // 0x1418ad735: mov rbx, r11
    rbx = v4759;

    // 0x1418ad744: shr rbx, cl
    rbx = v4780;

    // 0x1418ad775: xor rdi, r10
    rdi = v4832;

    // 0x1418ad77c: mov rdx, rdi
    rdx = v4841;

    // 0x1418ad783: mov r11, rdi
    r11 = v4841;

    // 0x1418ad7d4: mov r9, rcx
    r9 = v4923;

    // 0x1418ad7d7: mov r10, rcx
    r10 = v4923;

    // 0x1418ad7da: xor r9, rdi
    r9 = v4927;

    // 0x1418ad7e1: mov rsi, r9
    rsi = v4940;

    // 0x1418ad7f0: mov r8, r9
    r8 = v4940;

    // 0x1418ad80e: mov r9, r10
    r9 = v4931;

    // 0x1418ad811: mov r11, r10
    r11 = v4931;

    // 0x1418ad814: xor r9, rdi
    r9 = v5001;

    // 0x1418ad81b: mov rsi, r9
    rsi = v5014;

    // 0x1418ad822: mov r10, r9
    r10 = v5014;

    // 0x1418ad850: mov r10, r11
    r10 = v5005;

    // 0x1418ad853: mov rbx, r11
    rbx = v5005;

    // 0x1418ad856: xor r10, r9
    r10 = v5075;

    // 0x1418ad85d: mov rsi, r10
    rsi = v5088;

    // 0x1418ad864: mov r11, r10
    r11 = v5088;

    // 0x1418ad892: mov r11, rbx
    r11 = v5079;

    // 0x1418ad895: mov r14, rbx
    r14 = v5079;

    // 0x1418ad89f: xor r11, r10
    r11 = v5148;

    // 0x1418ad8a6: mov rsi, r11
    rsi = v5172;

    // 0x1418ad8ad: mov rbx, r11
    rbx = v5172;

    // 0x1418ad8e3: mov r10, r14
    r10 = v5152;

    // 0x1418ad8e6: xor r10, r9
    r10 = v5248;

    // 0x1418ad8ed: mov rsi, r10
    rsi = v5259;

    // 0x1418ad8f4: mov r11, r10
    r11 = v5259;

    // 0x1418ad91d: mov r14, rdx
    r14 = v5327;

    // 0x1418ad92a: mov r8, qword ptr [rbp - 0x48]
    r8 = v3098;

    // 0x1418ad92e: mov r11, r8
    r11 = v5333;

    // 0x1418ad938: mov rsi, r11
    rsi = v5344;

    // 0x1418ad941: mov rdi, rax
    rdi = v4638;

    // 0x1418ad94a: mov r9, r11
    r9 = v5344;

    // 0x1418ad95a: mov r12, r14
    r12 = v5396;

    // 0x1418ad96b: mov r14, r8
    r14 = v5333;

    // 0x1418ad96e: mov rax, r8
    rax = v5333;

    // 0x1418ad978: mov rsi, r14
    rsi = v5429;

    // 0x1418ad97f: mov r8, r14
    r8 = v5429;

    // 0x1418ad9a7: mov r14, rax
    r14 = v5420;

    // 0x1418ad9aa: mov r11, rax
    r11 = v5420;

    // 0x1418ad9b4: mov rsi, r11
    rsi = v5504;

    // 0x1418ad9bb: mov rbx, r11
    rbx = v5504;

    // 0x1418ad9f2: mov r12, qword ptr [rbp - 8]
    r12 = v3537;

    // 0x1418ada07: sub r9, r15
    r9 = v5599;

    // 0x1418ada11: imul r9, rax
    r9 = v5609;

    // 0x1418ada25: mov r11, r14
    r11 = v5493;

    // 0x1418ada28: mov rax, r14
    rax = v5493;

    // 0x1418ada32: mov rsi, r11
    rsi = v5643;

    // 0x1418ada39: mov r14, r11
    r14 = v5643;

    // 0x1418ada4d: mov r10, r12
    r10 = v5579;

    // 0x1418ada72: mov r12, rsi
    r12 = v5719;

    // 0x1418ada83: mov r11, rax
    r11 = v5634;

    // 0x1418ada8d: mov rsi, r11
    rsi = v5750;

    // 0x1418ada94: mov rbx, r11
    rbx = v5750;

    // 0x1418adaab: add r9, r15
    r9 = v5617;

    // 0x1418adac2: add r14, r9
    r14 = v5801;

    // 0x1418adacf: mov r9, r13
    r9 = v4608;

    // 0x1418adad2: mov r8, r13
    r8 = v4608;

    // 0x1418adad5: xor r8, rdi
    r8 = v5839;

    // 0x1418adadc: mov rdx, r8
    rdx = v5852;

    // 0x1418adae3: mov rsi, r8
    rsi = v5852;

    // 0x1418adb06: mov r8, r9
    r8 = v5841;

    // 0x1418adb09: mov r10, r9
    r10 = v5841;

    // 0x1418adb0c: xor r8, rdi
    r8 = v5898;

    // 0x1418adb13: mov rdx, r8
    rdx = v5911;

    // 0x1418adb1a: mov r9, r8
    r9 = v5911;

    // 0x1418adb49: mov r9, r10
    r9 = v5902;

    // 0x1418adb4c: mov r12, r10
    r12 = v5902;

    // 0x1418adb4f: xor r9, r8
    r9 = v5971;

    // 0x1418adb56: mov rdx, r9
    rdx = v5984;

    // 0x1418adb5d: mov r10, r9
    r10 = v5984;

    // 0x1418adb82: mov r15, qword ptr [rbp - 0x60]
    r15 = v2794;

    // 0x1418adb89: mov r11, qword ptr [rbp - 0x38]
    r11 = v3612;

    // 0x1418adbb8: mov r8, r12
    r8 = v5975;

    // 0x1418adbbb: xor r8, rdi
    r8 = v6093;

    // 0x1418adbc2: mov rdx, r8
    rdx = v6104;

    // 0x1418adbc9: mov r10, r8
    r10 = v6104;

    // 0x1418adbf6: mov r10, rdx
    r10 = v6179;

    // 0x1418adc03: mov r8, r12
    r8 = v5975;

    // 0x1418adc06: xor r8, rdi
    r8 = v6183;

    // 0x1418adc0d: mov rdx, r8
    rdx = v6194;

    // 0x1418adc14: mov r11, r8
    r11 = v6194;

    // 0x1418adc28: mov r13, r10
    r13 = v6229;

    // 0x1418adc3c: mov rax, r11
    rax = v6249;

    // 0x1418adc42: sub rax, r9
    rax = v6269;

    // 0x1418adc5c: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3635;

    // 0x1418adc63: mov r8, r11
    r8 = v6297;

    // 0x1418adc66: xor r8, rdi
    r8 = v6295;

    // 0x1418adc6d: mov rdx, r8
    rdx = v6308;

    // 0x1418adc7b: mov r10, r8
    r10 = v6308;

    // 0x1418adc95: mov r15, r11
    r15 = v6297;

    // 0x1418adc98: xor r15, rbx
    r15 = v6365;

    // 0x1418adc9f: mov rdx, r15
    rdx = v6376;

    // 0x1418adca6: mov r8, r15
    r8 = v6376;

    // 0x1418adccb: mov r12, r11
    r12 = v6297;

    // 0x1418adcce: xor r12, r15
    r12 = v6431;

    // 0x1418adcd5: mov rdx, r12
    rdx = v6442;

    // 0x1418adcdc: mov rdi, r12
    rdi = v6442;

    // 0x1418add0a: mov r15, r11
    r15 = v6297;

    // 0x1418add0d: xor r15, r8
    r15 = v6502;

    // 0x1418add14: mov rdx, r15
    rdx = v6513;

    // 0x1418add1b: mov r12, r15
    r12 = v6513;

    // 0x1418add62: mov rax, qword ptr [rbp - 0x10]
    rax = v2813;

    // 0x1418add68: mov rdx, rcx
    rdx = v6617;

    // 0x1418add6b: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2849;

    // 0x1418add72: lea rax, [r14 + r9]
    rax = v5831;

    // 0x1418add76: add rax, rsi
    rax = v6635;

    // 0x1418add8a: mov rbx, rdx
    rbx = v6624;

    // 0x1418add8d: add rax, rcx
    rax = v6637;

    // 0x1418adda1: add r14, r9
    r14 = v6679;

    // 0x1418adda4: add r14, rsi
    r14 = v6687;

    // 0x1418adda7: add r14, rcx
    r14 = v6695;

    // 0x1418addb2: mov r15, rax
    r15 = v6711;

    // 0x1418addc2: add r14, rdx
    r14 = v6721;

    // 0x1418addd3: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3072;

    // 0x1418addda: imul rax, rcx
    rax = t2;

    // 0x1418addde: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3008;

    // 0x1418adde5: add rax, rdi
    rax = t3;

    // 0x1418added: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3040;

    // 0x1418addf1: sub rsi, rax
    rsi = v6770;

    // 0x1418addf4: mov r10, qword ptr [rbp - 0x18]
    r10 = v5581;

    // 0x1418addf8: imul rsi, r10
    rsi = v6772;

    // 0x1418ade06: imul rdx, rcx
    rdx = t4;

    // 0x1418ade0a: mov r8, qword ptr [rbp - 0x28]
    r8 = v2987;

    // 0x1418ade0e: sub rcx, r8
    rcx = t5;

    // 0x1418ade11: sub rcx, rax
    rcx = v6794;

    // 0x1418ade14: sub rcx, rsi
    rcx = t6;

    // 0x1418ade21: add rcx, r9
    rcx = t7;

    // 0x1418ade24: add rdx, rdi
    rdx = t8;

    // 0x1418ade27: add rdi, r11
    rdi = v6756;

    // 0x1418ade2a: sub rdx, rax
    rdx = v6828;

    // 0x1418ade2d: sub rdi, rax
    rdi = v6836;

    // 0x1418ade30: add rax, r8
    rax = v6792;

    // 0x1418ade33: sub rdx, rsi
    rdx = t9;

    // 0x1418ade36: sub rdi, rsi
    rdi = t10;

    // 0x1418ade39: add rax, rsi
    rax = t11;

    // 0x1418ade3c: mov rsi, rcx
    rsi = v6820;

    // 0x1418ade3f: mov r9, qword ptr [rbp - 8]
    r9 = v5719;

    // 0x1418ade47: sub rdx, rsi
    rdx = v6868;

    // 0x1418ade4a: sub rdi, rsi
    rdi = v6876;

    // 0x1418ade4d: sub rcx, rsi
    rcx = v6820;

    // 0x1418ade50: add rax, rsi
    rax = v6884;

    // 0x1418ade53: or r13, qword ptr [rbp - 0x30]
    r13 = v6067;

    // 0x1418ade5b: mov r11, r13
    r11 = v6932;

    // 0x1418ade5e: mov rsi, rdi
    rsi = v6908;

    // 0x1418ade61: sub rsi, rdx
    rsi = v6945;

    // 0x1418ade64: sub rcx, rdx
    rcx = v6916;

    // 0x1418ade67: add rax, rdx
    rax = v6924;

    // 0x1418ade6e: sub rcx, rsi
    rcx = v6955;

    // 0x1418ade71: add rax, rsi
    rax = v6963;

    // 0x1418ade7e: add rdx, rax
    rdx = t12;

    // 0x1418ade85: add rdx, rcx
    rdx = v6993;

    // 0x1418ade9a: mov r8, qword ptr [rbp - 0x68]
    r8 = v3085;

    // 0x1418ade9e: imul rdi, r8
    rdi = t13;

    // 0x1418adea2: mov r13, r9
    r13 = v6894;

    // 0x1418adea5: or r13, r10
    r13 = v6780;

    // 0x1418adea8: mov rcx, r13
    rcx = v7036;

    // 0x1418adeab: imul rcx, r8
    rcx = v7028;

    // 0x1418adeb9: mov rax, rcx
    rax = v7045;

    // 0x1418adebc: imul rax, rdx
    rax = t14;

    // 0x1418adec0: add rax, rdi
    rax = t15;

    // 0x1418adec3: imul rcx, rsi
    rcx = t16;

    // 0x1418adecb: imul rsi, r8
    rsi = t17;

    // 0x1418adecf: add rsi, qword ptr [rbp - 0xc8]
    rsi = v7071;

    // 0x1418adee0: imul rdi, r8
    rdi = t18;

    // 0x1418adee4: add rdi, rcx
    rdi = t19;

    // 0x1418adeef: add rax, rdi
    rax = v7057;

    // 0x1418adef2: sub rcx, rdi
    rcx = v7065;

    // 0x1418adef5: mov rdi, r8
    rdi = v7028;

    // 0x1418adef8: imul rdi, rdx
    rdi = t20;

    // 0x1418adefc: add rsi, rcx
    rsi = t21;

    // 0x1418adeff: add rdi, rcx
    rdi = t22;

    // 0x1418adf0a: add rax, rsi
    rax = v7112;

    // 0x1418adf0d: sub rdi, rsi
    rdi = v7142;

    // 0x1418adf10: mov r14, r15
    r14 = v6717;

    // 0x1418adf17: add rdi, rax
    rdi = v7165;

    // 0x1418adf2c: mov r8, qword ptr [rbp - 0x48]
    r8 = v3098;

    // 0x1418adf34: mov rsi, r13
    rsi = v7036;

    // 0x1418adf37: imul rsi, r8
    rsi = v7210;

    // 0x1418adf45: mov rax, rsi
    rax = v7218;

    // 0x1418adf5d: mov rdx, r8
    rdx = v7210;

    // 0x1418adf72: add rax, rcx
    rax = v7230;

    // 0x1418adf75: sub rdx, rcx
    rdx = v7262;

    // 0x1418adf78: mov rcx, rbx
    rcx = v6659;

    // 0x1418adf7b: or rcx, r15
    rcx = v6717;

    // 0x1418adf86: add rdx, rax
    rdx = v7274;

    // 0x1418adf8d: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3111;

    // 0x1418adf94: mov eax, r15d
    rax = t23;

    // 0x1418adf97: and eax, 0x1bd717e
    rax = t24;

    // 0x1418adf9c: add eax, eax
    rax = t25;

    // 0x1418adfa3: lea edi, [r15 + rcx]
    rdi = t26;

    // 0x1418adfac: and edi, ebx
    rdi = t27;

    // 0x1418adfae: neg eax
    rax = t28;

    // 0x1418adfb0: lea r11d, [r15 + rax]
    r11 = t29;

    // 0x1418adfb4: add r11d, 0x3bd717e
    r11 = t30;

    // 0x1418adfbb: and r11d, ebx
    r11 = t31;

    // 0x1418adfbe: mov r8, r15
    r8 = v7333;

    // 0x1418adfc1: shr r8, 0x1a
    r8 = t32;

    // 0x1418adfc5: mov rsi, r15
    rsi = v7333;

    // 0x1418adfc8: shr rsi, 0x19
    rsi = t33;

    // 0x1418adfcc: and esi, 0x182ecd7
    rsi = t34;

    // 0x1418adfd7: setb r9b
    r9 = t35;

    // 0x1418adfe1: seta r12b
    r12 = t36;

    // 0x1418adfe5: add r8d, r9d
    r8 = t37;

    // 0x1418adfed: lea ecx, [r8 + rax]
    rcx = t38;

    // 0x1418adff1: mov edi, ecx
    rdi = t38;

    // 0x1418adff3: and edi, ebx
    rdi = t39;

    // 0x1418adff5: sub ecx, esi
    rcx = t40;

    // 0x1418adff7: sub ecx, r12d
    rcx = t41;

    // 0x1418adffa: and ebx, ecx
    rbx = t42;

    // 0x1418adffc: shl rcx, 0x1a
    rcx = t43;

    // 0x1418ae000: or r11, rcx
    r11 = t44;

    // 0x1418ae003: mov r10, r15
    r10 = v7333;

    // 0x1418ae006: shr r10, 0x34
    r10 = t45;

    // 0x1418ae00a: mov rdx, r15
    rdx = v7333;

    // 0x1418ae00d: shr rdx, 0x33
    rdx = t46;

    // 0x1418ae011: and edx, 0x79e
    rdx = t47;

    // 0x1418ae01b: setb cl
    rcx = t48;

    // 0x1418ae027: sete al
    rax = t49;

    // 0x1418ae02a: and eax, r9d
    rax = t50;

    // 0x1418ae02d: or eax, ecx
    rax = t51;

    // 0x1418ae033: seta cl
    rcx = t52;

    // 0x1418ae036: add esi, r12d
    rsi = t53;

    // 0x1418ae039: neg esi
    rsi = t54;

    // 0x1418ae043: sete dil
    rdi = t55;

    // 0x1418ae047: and edi, r12d
    rdi = t56;

    // 0x1418ae04a: or edi, ecx
    rdi = t57;

    // 0x1418ae04c: or edi, edx
    rdi = t58;

    // 0x1418ae04e: add eax, r10d
    rax = t59;

    // 0x1418ae051: sub eax, edi
    rax = t60;

    // 0x1418ae05d: and r12, r11
    r12 = t61;

    // 0x1418ae060: add eax, 0xbcf
    rax = t62;

    // 0x1418ae065: shl rax, 0x34
    rax = t63;

    // 0x1418ae069: or r12, rax
    r12 = t64;

    // 0x1418ae06c: mov rax, qword ptr [rbp - 0x30]
    rax = v6067;

    // 0x1418ae077: or rax, r14
    rax = v7181;

    // 0x1418ae07a: or rax, r13
    rax = v7036;

    // 0x1418ae07d: mov r10, qword ptr [rbp - 0x40]
    r10 = v5396;

    // 0x1418ae081: or rax, r10
    rax = v7743;

    // 0x1418ae084: or rax, qword ptr [rbp - 0x38]
    rax = v7752;

    // 0x1418ae088: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6659;

    // 0x1418ae08c: or rax, rbx
    rax = v7759;

    // 0x1418ae08f: mov rcx, r15
    rcx = v7333;

    // 0x1418ae092: sub rcx, r12
    rcx = t65;

    // 0x1418ae095: imul rcx, rax
    rcx = v7777;

    // 0x1418ae0a7: mov r9, qword ptr [rbp - 0x70]
    r9 = v3137;

    // 0x1418ae0ab: imul rsi, r9
    rsi = t66;

    // 0x1418ae0af: mov rdi, r13
    rdi = v7036;

    // 0x1418ae0b2: imul rdi, r9
    rdi = v7793;

    // 0x1418ae0c0: mov rax, rdi
    rax = v7801;

    // 0x1418ae0c3: imul rax, r8
    rax = t67;

    // 0x1418ae0c7: add rax, rsi
    rax = t68;

    // 0x1418ae0ca: imul rdi, rdx
    rdi = t69;

    // 0x1418ae0d8: imul rdx, r9
    rdx = t70;

    // 0x1418ae0dc: imul r9, r8
    r9 = t71;

    // 0x1418ae0e0: add rdx, rdi
    rdx = t72;

    // 0x1418ae0e3: add r9, rdi
    r9 = t73;

    // 0x1418ae0e6: mov r11, qword ptr [rbp - 0x28]
    r11 = v6943;

    // 0x1418ae0ee: add rax, rdx
    rax = v7813;

    // 0x1418ae0f1: sub r9, rdx
    r9 = v7843;

    // 0x1418ae0f9: add r9, rax
    r9 = v7857;

    // 0x1418ae118: mov rsi, rax
    rsi = v7905;

    // 0x1418ae11e: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5079;

    // 0x1418ae125: add r9, rsi
    r9 = v7909;

    // 0x1418ae12c: sub rsi, r9
    rsi = v7909;

    // 0x1418ae12f: add r9, rdx
    r9 = v7898;

    // 0x1418ae132: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4416;

    // 0x1418ae13c: imul r8, qword ptr [rbp - 0x18]
    r8 = v7949;

    // 0x1418ae14b: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2815;

    // 0x1418ae15c: add rdx, rsi
    rdx = v7931;

    // 0x1418ae15f: add rsi, qword ptr [rbp - 0xd8]
    rsi = v7931;

    // 0x1418ae16f: mov rax, rdi
    rax = v7985;

    // 0x1418ae177: sub rdx, rax
    rdx = v8009;

    // 0x1418ae17a: sub rsi, rax
    rsi = v8017;

    // 0x1418ae17d: sub rdi, rax
    rdi = v7985;

    // 0x1418ae180: add r9, rax
    r9 = v8025;

    // 0x1418ae187: sub rsi, rdx
    rsi = v8047;

    // 0x1418ae18a: sub rdi, rdx
    rdi = v8055;

    // 0x1418ae18d: add r9, rdx
    r9 = v8063;

    // 0x1418ae194: sub rdi, rsi
    rdi = v8083;

    // 0x1418ae197: add r9, rsi
    r9 = v8091;

    // 0x1418ae1ab: add rsi, rdi
    rsi = v8121;

    // 0x1418ae1bc: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3150;

    // 0x1418ae1c3: imul rdi, r14
    rdi = t74;

    // 0x1418ae1c7: mov r8, r13
    r8 = v7036;

    // 0x1418ae1ca: imul r8, r14
    r8 = v8145;

    // 0x1418ae1d8: mov rax, r8
    rax = v8153;

    // 0x1418ae1db: imul rax, r9
    rax = t75;

    // 0x1418ae1df: add rax, rdi
    rax = t76;

    // 0x1418ae1e2: imul r8, rdx
    r8 = t77;

    // 0x1418ae1f0: imul rdx, r14
    rdx = t78;

    // 0x1418ae1f4: imul r14, r9
    r14 = t79;

    // 0x1418ae1f8: add rdx, r8
    rdx = t80;

    // 0x1418ae1fb: add r14, r8
    r14 = t81;

    // 0x1418ae202: mov rbx, r11
    rbx = v7851;

    // 0x1418ae205: add rax, rdx
    rax = v8165;

    // 0x1418ae208: sub r14, rdx
    r14 = v8195;

    // 0x1418ae210: add r14, rax
    r14 = v8209;

    // 0x1418ae21d: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3163;

    // 0x1418ae224: imul rdx, r11
    rdx = t82;

    // 0x1418ae228: sub rdx, r12
    rdx = t83;

    // 0x1418ae22f: add rcx, r12
    rcx = t84;

    // 0x1418ae232: add rdx, r12
    rdx = v7716;

    // 0x1418ae23f: mov rdi, r15
    rdi = v7333;

    // 0x1418ae242: and rdi, r9
    rdi = t85;

    // 0x1418ae245: add rdi, rdi
    rdi = t86;

    // 0x1418ae248: lea rax, [r15 + r9]
    rax = t87;

    // 0x1418ae24c: mov r10, rax
    r10 = v8292;

    // 0x1418ae24f: sub rax, rdi
    rax = t88;

    // 0x1418ae25c: and r10, rdi
    r10 = t89;

    // 0x1418ae25f: and rax, rdi
    rax = t90;

    // 0x1418ae26c: mov rdi, r11
    rdi = v8239;

    // 0x1418ae26f: imul r8, r11
    r8 = t91;

    // 0x1418ae273: sub rdi, rdx
    rdi = t92;

    // 0x1418ae276: imul r13, rdi
    r13 = v8328;

    // 0x1418ae27a: sub r8, rdx
    r8 = t93;

    // 0x1418ae27d: sub r8, r13
    r8 = t94;

    // 0x1418ae284: mov r11, r15
    r11 = v7333;

    // 0x1418ae287: shr r11, 0x23
    r11 = t95;

    // 0x1418ae28b: shr r15, 0x22
    r15 = t96;

    // 0x1418ae28f: and r15d, 0xef32b0
    r15 = t97;

    // 0x1418ae29b: seta bl
    rbx = t98;

    // 0x1418ae29e: or ebx, r15d
    rbx = t99;

    // 0x1418ae2a4: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2817;

    // 0x1418ae2ab: mov r9, qword ptr [rbp - 0x50]
    r9 = v6729;

    // 0x1418ae2b3: mov r10, qword ptr [rbp - 0x58]
    r10 = v7005;

    // 0x1418ae2bc: mov r10, qword ptr [rbp - 0x68]
    r10 = v7187;

    // 0x1418ae2c5: mov r10, qword ptr [rbp - 0x48]
    r10 = v7314;

    // 0x1418ae2d6: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7877;

    // 0x1418ae2f2: adc r11d, 0
    r11 = t100;

    // 0x1418ae2f6: sub r11d, ebx
    r11 = t101;

    // 0x1418ae2f9: add r11d, 0x10779958
    r11 = t102;

    // 0x1418ae300: shl r11, 0x23
    r11 = t103;

    // 0x1418ae304: sub rax, rdx
    rax = t104;

    // 0x1418ae307: add rax, r11
    rax = t105;

    // 0x1418ae30a: sub rax, r13
    rax = t106;

    // 0x1418ae30d: lea rcx, [r8 + r13]
    rcx = v8336;

    // 0x1418ae311: sub rax, r8
    rax = v8567;

    // 0x1418ae314: add rdx, rcx
    rdx = t107;

    // 0x1418ae317: sub rdi, rcx
    rdi = t108;

    // 0x1418ae31a: mov r8, qword ptr [rbp - 0x20]
    r8 = v6659;

    // 0x1418ae322: add rdx, rax
    rdx = v8585;

    // 0x1418ae325: sub rdi, rax
    rdi = v8593;

    // 0x1418ae328: mov r10, qword ptr [rbp - 0x90]
    r10 = v7181;

    // 0x1418ae333: add rdi, rdx
    rdi = v8607;

    // 0x1418ae35e: sub rcx, rax
    rcx = v8662;

    // 0x1418ae361: add rax, qword ptr [rbp - 0x80]
    rax = v3059;

    // 0x1418ae376: add rdx, rcx
    rdx = v8682;

    // 0x1418ae38b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5581;

    // 0x1418ae38f: imul rax, rdi
    rax = v8713;

    // 0x1418ae39d: imul rdi, rcx
    rdi = v8721;

    // 0x1418ae3b3: sub rdi, rcx
    rdi = v8723;

    // 0x1418ae3cf: sub rdi, rdx
    rdi = v8741;

    // 0x1418ae3e3: sub rdi, rsi
    rdi = v8771;

    // 0x1418ae3e6: mov r8, rdi
    r8 = v8793;

    // 0x1418ae401: add rax, rcx
    rax = v8817;

    // 0x1418ae404: add rax, rdx
    rax = v8825;

    // 0x1418ae407: add rax, rsi
    rax = v8833;

    // 0x1418ae40a: add rax, rdi
    rax = v8841;

    // 0x1418ae424: pop rbp
    rbp = v2057;

    // 0x1403e0be2: mov rsp, r12
    rsp = v8417;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8432;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8445;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8458;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8257;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8482;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8133;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8229;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8629;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e0bf2: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t109;
    *(uint8_t*)0x7fff001fee4e = t110;
    *(uint8_t*)0x7fff001fee4d = t111;
    *(uint8_t*)0x7fff001fee4c = t112;
    *(uint8_t*)0x7fff001fee4b = t113;
    *(uint8_t*)0x7fff001fee4a = t114;
    *(uint8_t*)0x7fff001fee49 = t115;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t116;
    *(uint8_t*)0x7fff001fee76 = t117;
    *(uint8_t*)0x7fff001fee75 = t118;
    *(uint8_t*)0x7fff001fee74 = t119;
    *(uint8_t*)0x7fff001fee73 = t120;
    *(uint8_t*)0x7fff001fee72 = t121;
    *(uint8_t*)0x7fff001fee71 = t122;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t123;
    *(uint8_t*)0x7fff001fee96 = t124;
    *(uint8_t*)0x7fff001fee95 = t125;
    *(uint8_t*)0x7fff001fee94 = t126;
    *(uint8_t*)0x7fff001fee93 = t127;
    *(uint8_t*)0x7fff001fee92 = t128;
    *(uint8_t*)0x7fff001fee91 = t129;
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
    *(uint8_t*)0x7fff001feecf = t130;
    *(uint8_t*)0x7fff001feece = t131;
    *(uint8_t*)0x7fff001feecd = t132;
    *(uint8_t*)0x7fff001feecc = t133;
    *(uint8_t*)0x7fff001feecb = t134;
    *(uint8_t*)0x7fff001feeca = t135;
    *(uint8_t*)0x7fff001feec9 = t136;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t137;
    *(uint8_t*)0x7fff001fee26 = t138;
    *(uint8_t*)0x7fff001fee25 = t139;
    *(uint8_t*)0x7fff001fee24 = t140;
    *(uint8_t*)0x7fff001fee23 = t141;
    *(uint8_t*)0x7fff001fee22 = t142;
    *(uint8_t*)0x7fff001fee21 = t143;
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
    *(uint8_t*)0x7fff001fef2f = t144;
    *(uint8_t*)0x7fff001fef2e = t145;
    *(uint8_t*)0x7fff001fef2d = t146;
    *(uint8_t*)0x7fff001fef2c = t147;
    *(uint8_t*)0x7fff001fef2b = t148;
    *(uint8_t*)0x7fff001fef2a = t149;
    *(uint8_t*)0x7fff001fef29 = t150;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t151;
    *(uint8_t*)0x7fff001fef3e = t152;
    *(uint8_t*)0x7fff001fef3d = t153;
    *(uint8_t*)0x7fff001fef3c = t154;
    *(uint8_t*)0x7fff001fef3b = t155;
    *(uint8_t*)0x7fff001fef3a = t156;
    *(uint8_t*)0x7fff001fef39 = t157;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t158;
    *(uint8_t*)0x7fff001fef46 = t159;
    *(uint8_t*)0x7fff001fef45 = t160;
    *(uint8_t*)0x7fff001fef44 = t161;
    *(uint8_t*)0x7fff001fef43 = t162;
    *(uint8_t*)0x7fff001fef42 = t163;
    *(uint8_t*)0x7fff001fef41 = t164;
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
    *(uint8_t*)0x7fff001fef67 = t165;
    *(uint8_t*)0x7fff001fef66 = t166;
    *(uint8_t*)0x7fff001fef65 = t167;
    *(uint8_t*)0x7fff001fef64 = t168;
    *(uint8_t*)0x7fff001fef63 = t169;
    *(uint8_t*)0x7fff001fef62 = t170;
    *(uint8_t*)0x7fff001fef61 = t171;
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

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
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

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t172;
    *(uint8_t*)0x7fff001fef96 = t173;
    *(uint8_t*)0x7fff001fef95 = t174;
    *(uint8_t*)0x7fff001fef94 = t175;
    *(uint8_t*)0x7fff001fef93 = t176;
    *(uint8_t*)0x7fff001fef92 = t177;
    *(uint8_t*)0x7fff001fef91 = t178;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t179;
    *(uint8_t*)0x7fff001fef9e = t180;
    *(uint8_t*)0x7fff001fef9d = t181;
    *(uint8_t*)0x7fff001fef9c = t182;
    *(uint8_t*)0x7fff001fef9b = t183;
    *(uint8_t*)0x7fff001fef9a = t184;
    *(uint8_t*)0x7fff001fef99 = t185;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t186;
    *(uint8_t*)0x7fff001fefb6 = t187;
    *(uint8_t*)0x7fff001fefb5 = t188;
    *(uint8_t*)0x7fff001fefb4 = t189;
    *(uint8_t*)0x7fff001fefb3 = t190;
    *(uint8_t*)0x7fff001fefb2 = t191;
    *(uint8_t*)0x7fff001fefb1 = t192;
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
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14045b08b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140012bae: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140012bbf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1418ad12d: push rbp
    *(uint8_t*)0x7fff001fee37 = t165;
    *(uint8_t*)0x7fff001fee36 = t166;
    *(uint8_t*)0x7fff001fee35 = t167;
    *(uint8_t*)0x7fff001fee34 = t168;
    *(uint8_t*)0x7fff001fee33 = t169;
    *(uint8_t*)0x7fff001fee32 = t170;
    *(uint8_t*)0x7fff001fee31 = t171;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1418ad155: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xa5393bbfeb8382bc;

    // 0x1418ad20f: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2987;

    // 0x1418ad220: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0xa5;
    *(uint8_t*)0x7fff001fed7e = 0x88;
    *(uint8_t*)0x7fff001fed7d = 0x17;
    *(uint8_t*)0x7fff001fed7c = 0x34;
    *(uint8_t*)0x7fff001fed7b = 0x6a;
    *(uint8_t*)0x7fff001fed7a = 0x4b;
    *(uint8_t*)0x7fff001fed79 = 0x1f;
    *(uint64_t*)0x7fff001fed78 = v3008;

    // 0x1418ad227: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2817;

    // 0x1418ad238: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t193;
    *(uint8_t*)0x7fff001fedde = t194;
    *(uint8_t*)0x7fff001feddd = t195;
    *(uint8_t*)0x7fff001feddc = t196;
    *(uint8_t*)0x7fff001feddb = t197;
    *(uint8_t*)0x7fff001fedda = t198;
    *(uint8_t*)0x7fff001fedd9 = t199;
    *(uint64_t*)0x7fff001fedd8 = v3040;

    // 0x1418ad23f: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x55;
    *(uint8_t*)0x7fff001fedb6 = 0xb1;
    *(uint8_t*)0x7fff001fedb5 = 0xf2;
    *(uint8_t*)0x7fff001fedb4 = 0xca;
    *(uint8_t*)0x7fff001fedb3 = 0xce;
    *(uint8_t*)0x7fff001fedb2 = 0x1b;
    *(uint8_t*)0x7fff001fedb1 = 0x70;
    *(uint64_t*)0x7fff001fedb0 = v3059;

    // 0x1418ad247: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t200;
    *(uint8_t*)0x7fff001fed86 = t201;
    *(uint8_t*)0x7fff001fed85 = t202;
    *(uint8_t*)0x7fff001fed84 = t203;
    *(uint8_t*)0x7fff001fed83 = t204;
    *(uint8_t*)0x7fff001fed82 = t205;
    *(uint8_t*)0x7fff001fed81 = t206;
    *(uint64_t*)0x7fff001fed80 = v3072;

    // 0x1418ad252: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t207;
    *(uint8_t*)0x7fff001fedce = t208;
    *(uint8_t*)0x7fff001fedcd = t209;
    *(uint8_t*)0x7fff001fedcc = t210;
    *(uint8_t*)0x7fff001fedcb = t211;
    *(uint8_t*)0x7fff001fedca = t212;
    *(uint8_t*)0x7fff001fedc9 = t213;
    *(uint64_t*)0x7fff001fedc8 = v3085;

    // 0x1418ad25a: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3098;

    // 0x1418ad265: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t214;
    *(uint8_t*)0x7fff001fed66 = t215;
    *(uint8_t*)0x7fff001fed65 = t216;
    *(uint8_t*)0x7fff001fed64 = t217;
    *(uint8_t*)0x7fff001fed63 = t218;
    *(uint8_t*)0x7fff001fed62 = t219;
    *(uint8_t*)0x7fff001fed61 = t220;
    *(uint64_t*)0x7fff001fed60 = v3111;

    // 0x1418ad273: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3124;

    // 0x1418ad281: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t221;
    *(uint8_t*)0x7fff001fedc6 = t222;
    *(uint8_t*)0x7fff001fedc5 = t223;
    *(uint8_t*)0x7fff001fedc4 = t224;
    *(uint8_t*)0x7fff001fedc3 = t225;
    *(uint8_t*)0x7fff001fedc2 = t226;
    *(uint8_t*)0x7fff001fedc1 = t227;
    *(uint64_t*)0x7fff001fedc0 = v3137;

    // 0x1418ad28c: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t228;
    *(uint8_t*)0x7fff001fed56 = t229;
    *(uint8_t*)0x7fff001fed55 = t230;
    *(uint8_t*)0x7fff001fed54 = t231;
    *(uint8_t*)0x7fff001fed53 = t232;
    *(uint8_t*)0x7fff001fed52 = t233;
    *(uint8_t*)0x7fff001fed51 = t234;
    *(uint64_t*)0x7fff001fed50 = v3150;

    // 0x1418ad29a: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t235;
    *(uint8_t*)0x7fff001fed4e = t236;
    *(uint8_t*)0x7fff001fed4d = t237;
    *(uint8_t*)0x7fff001fed4c = t238;
    *(uint8_t*)0x7fff001fed4b = t239;
    *(uint8_t*)0x7fff001fed4a = t240;
    *(uint8_t*)0x7fff001fed49 = t241;
    *(uint64_t*)0x7fff001fed48 = v3163;

    // 0x1418ad2c5: cmp r9, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ad2e7: mov qword ptr [r9 + r12], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3176;

    // 0x1418ad33a: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3372;

    // 0x1418ad349: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3389;

    // 0x1418ad364: cmp rdx, rcx
    *(bytes<0>*)<sym> = v3413;

    // 0x1418ad37b: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v2849;

    // 0x1418ad386: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2813;

    // 0x1418ad3a3: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x18e5b709cfa87df4;

    // 0x1418ad3aa: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3537;

    // 0x1418ad3d9: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xe9fec56b0818d533;

    // 0x1418ad3ec: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xe9fec56b0818d534;

    // 0x1418ad3f6: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3612;

    // 0x1418ad401: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3635;

    // 0x1418ad408: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v2863;

    // 0x1418ad42f: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x4e;
    *(uint8_t*)0x7fff001fedd6 = 0x40;
    *(uint8_t*)0x7fff001fedd5 = 0x82;
    *(uint8_t*)0x7fff001fedd4 = 0xa9;
    *(uint8_t*)0x7fff001fedd3 = 0xce;
    *(uint8_t*)0x7fff001fedd2 = 0x13;
    *(uint8_t*)0x7fff001fedd1 = 0x16;
    *(uint64_t*)0x7fff001fedd0 = v2794;

    // 0x1418ad47f: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2815;

    // 0x1418ad497: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3837;

    // 0x1418ad507: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ad511: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ad548: cmp r13, rdi
    *(bytes<0>*)<sym> = v3868;

    // 0x1418ad54e: cmp r9, rdi
    *(bytes<0>*)<sym> = v3910;

    // 0x1418ad5ab: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ad5b3: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ad5c4: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ad5d3: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418ad5fb: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xdd;
    *(uint8_t*)0x7fff001fed76 = 0xeb;
    *(uint8_t*)0x7fff001fed75 = 0xbf;
    *(uint8_t*)0x7fff001fed74 = 0x48;
    *(uint8_t*)0x7fff001fed73 = 0x7d;
    *(uint8_t*)0x7fff001fed72 = 0x80;
    *(uint8_t*)0x7fff001fed71 = 0x11;
    *(uint64_t*)0x7fff001fed70 = v4416;

    // 0x1418ad66e: mov qword ptr [rcx + r10], rax
    *(uint8_t*)0x7fff001ff00f = 0xdd;
    *(uint8_t*)0x7fff001ff00e = 0xeb;
    *(uint8_t*)0x7fff001ff00d = 0xbf;
    *(uint8_t*)0x7fff001ff00c = 0x48;
    *(uint8_t*)0x7fff001ff00b = 0x7d;
    *(uint8_t*)0x7fff001ff00a = 0x80;
    *(uint8_t*)0x7fff001ff009 = 0x11;
    *(uint64_t*)0x7fff001ff008 = v4529;

    // 0x1418ad898: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5079;

    // 0x1418ad917: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc96e060d301f816f;

    // 0x1418ad95d: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5396;

    // 0x1418ad9f9: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5581;

    // 0x1418ada60: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfafa49f6ab5699a;

    // 0x1418ada75: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5719;

    // 0x1418adba0: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6067;

    // 0x1418adbf0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1584063655c8078;

    // 0x1418adc35: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0xfb;
    *(uint8_t*)0x7fff001fed9e = 0x10;
    *(uint8_t*)0x7fff001fed9d = 0x7a;
    *(uint8_t*)0x7fff001fed9c = 0xd1;
    *(uint8_t*)0x7fff001fed9b = 0x50;
    *(uint8_t*)0x7fff001fed9a = 0xb7;
    *(uint8_t*)0x7fff001fed99 = 0xa4;
    *(uint64_t*)0x7fff001fed98 = v6249;

    // 0x1418add4f: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6236;

    // 0x1418addc5: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x94;
    *(uint8_t*)0x7fff001fede6 = 0x57;
    *(uint8_t*)0x7fff001fede5 = 0x67;
    *(uint8_t*)0x7fff001fede4 = 0x6a;
    *(uint8_t*)0x7fff001fede3 = 0x5a;
    *(uint8_t*)0x7fff001fede2 = 0x43;
    *(uint8_t*)0x7fff001fede1 = 0xbc;
    *(uint64_t*)0x7fff001fede0 = v6729;

    // 0x1418ade88: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t242;
    *(uint8_t*)0x7fff001fedde = t243;
    *(uint8_t*)0x7fff001feddd = t244;
    *(uint8_t*)0x7fff001feddc = t245;
    *(uint8_t*)0x7fff001feddb = t246;
    *(uint8_t*)0x7fff001fedda = t247;
    *(uint8_t*)0x7fff001fedd9 = t248;
    *(uint64_t*)0x7fff001fedd8 = v7005;

    // 0x1418adee7: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6943;

    // 0x1418adf02: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6659;

    // 0x1418adf1a: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t249;
    *(uint8_t*)0x7fff001fedce = t250;
    *(uint8_t*)0x7fff001fedcd = t251;
    *(uint8_t*)0x7fff001fedcc = t252;
    *(uint8_t*)0x7fff001fedcb = t253;
    *(uint8_t*)0x7fff001fedca = t254;
    *(uint8_t*)0x7fff001fedc9 = t255;
    *(uint64_t*)0x7fff001fedc8 = v7187;

    // 0x1418adf7e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7292;

    // 0x1418adf89: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x60;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v7314;

    // 0x1418adf94: mov eax, r15d
    *(bytes<0>*)<sym> = t256;

    // 0x1418adf97: and eax, 0x1bd717e
    *(bytes<0>*)<sym> = t257;

    // 0x1418adf9c: add eax, eax
    *(bytes<0>*)<sym> = t258;

    // 0x1418adfa3: lea edi, [r15 + rcx]
    *(bytes<0>*)<sym> = t259;

    // 0x1418adfac: and edi, ebx
    *(bytes<0>*)<sym> = t260;

    // 0x1418adfae: neg eax
    *(bytes<0>*)<sym> = t261;

    // 0x1418adfb0: lea r11d, [r15 + rax]
    *(bytes<0>*)<sym> = t262;

    // 0x1418adfb4: add r11d, 0x3bd717e
    *(bytes<0>*)<sym> = t263;

    // 0x1418adfbb: and r11d, ebx
    *(bytes<0>*)<sym> = t264;

    // 0x1418adfcc: and esi, 0x182ecd7
    *(bytes<0>*)<sym> = t265;

    // 0x1418adfd5: cmp edi, ecx
    *(bytes<0>*)<sym> = t266;

    // 0x1418adfde: cmp r11d, edi
    *(bytes<0>*)<sym> = t267;

    // 0x1418adfe5: add r8d, r9d
    *(bytes<0>*)<sym> = t268;

    // 0x1418adfed: lea ecx, [r8 + rax]
    *(bytes<0>*)<sym> = t269;

    // 0x1418adff3: and edi, ebx
    *(bytes<0>*)<sym> = t270;

    // 0x1418adff5: sub ecx, esi
    *(bytes<0>*)<sym> = t271;

    // 0x1418adff7: sub ecx, r12d
    *(bytes<0>*)<sym> = t272;

    // 0x1418adffa: and ebx, ecx
    *(bytes<0>*)<sym> = t273;

    // 0x1418ae011: and edx, 0x79e
    *(bytes<0>*)<sym> = t274;

    // 0x1418ae019: cmp edi, eax
    *(bytes<0>*)<sym> = t275;

    // 0x1418ae020: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t276;

    // 0x1418ae02a: and eax, r9d
    *(bytes<0>*)<sym> = t277;

    // 0x1418ae02d: or eax, ecx
    *(bytes<0>*)<sym> = t278;

    // 0x1418ae031: cmp ebx, edi
    *(bytes<0>*)<sym> = t279;

    // 0x1418ae036: add esi, r12d
    *(bytes<0>*)<sym> = t280;

    // 0x1418ae039: neg esi
    *(bytes<0>*)<sym> = t281;

    // 0x1418ae03d: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = t282;

    // 0x1418ae047: and edi, r12d
    *(bytes<0>*)<sym> = t283;

    // 0x1418ae04a: or edi, ecx
    *(bytes<0>*)<sym> = t284;

    // 0x1418ae04c: or edi, edx
    *(bytes<0>*)<sym> = t285;

    // 0x1418ae04e: add eax, r10d
    *(bytes<0>*)<sym> = t286;

    // 0x1418ae051: sub eax, edi
    *(bytes<0>*)<sym> = t287;

    // 0x1418ae060: add eax, 0xbcf
    *(bytes<0>*)<sym> = t288;

    // 0x1418ae070: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7181;

    // 0x1418ae0fc: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t289;
    *(uint8_t*)0x7fff001fedc6 = t290;
    *(uint8_t*)0x7fff001fedc5 = t291;
    *(uint8_t*)0x7fff001fedc4 = t292;
    *(uint8_t*)0x7fff001fedc3 = t293;
    *(uint8_t*)0x7fff001fedc2 = t294;
    *(uint8_t*)0x7fff001fedc1 = t295;
    *(uint64_t*)0x7fff001fedc0 = v7877;

    // 0x1418ae28f: and r15d, 0xef32b0
    *(bytes<0>*)<sym> = t296;

    // 0x1418ae298: cmp rax, r10
    *(bytes<0>*)<sym> = t297;

    // 0x1418ae29e: or ebx, r15d
    *(bytes<0>*)<sym> = t298;

    // 0x1418ae2a1: cmp r10, r9
    *(bytes<0>*)<sym> = t299;

    // 0x1418ae2af: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = 0x94;
    *(uint8_t*)0x7fff001fee46 = 0x57;
    *(uint8_t*)0x7fff001fee45 = 0x67;
    *(uint8_t*)0x7fff001fee44 = 0x6a;
    *(uint8_t*)0x7fff001fee43 = 0x5a;
    *(uint8_t*)0x7fff001fee42 = 0x43;
    *(uint8_t*)0x7fff001fee41 = 0xbc;
    *(uint64_t*)0x7fff001fee40 = v8419;

    // 0x1418ae2b7: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t300;
    *(uint8_t*)0x7fff001fee4e = t301;
    *(uint8_t*)0x7fff001fee4d = t302;
    *(uint8_t*)0x7fff001fee4c = t303;
    *(uint8_t*)0x7fff001fee4b = t304;
    *(uint8_t*)0x7fff001fee4a = t305;
    *(uint8_t*)0x7fff001fee49 = t306;
    *(uint64_t*)0x7fff001fee48 = v8432;

    // 0x1418ae2c0: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t307;
    *(uint8_t*)0x7fff001fee76 = t308;
    *(uint8_t*)0x7fff001fee75 = t309;
    *(uint8_t*)0x7fff001fee74 = t310;
    *(uint8_t*)0x7fff001fee73 = t311;
    *(uint8_t*)0x7fff001fee72 = t312;
    *(uint8_t*)0x7fff001fee71 = t313;
    *(uint64_t*)0x7fff001fee70 = v8445;

    // 0x1418ae2c9: mov qword ptr [r12 + 0x48], r10
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8458;

    // 0x1418ae2ce: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t314;
    *(uint8_t*)0x7fff001feece = t315;
    *(uint8_t*)0x7fff001feecd = t316;
    *(uint8_t*)0x7fff001feecc = t317;
    *(uint8_t*)0x7fff001feecb = t318;
    *(uint8_t*)0x7fff001feeca = t319;
    *(uint8_t*)0x7fff001feec9 = t320;
    *(uint64_t*)0x7fff001feec8 = v8257;

    // 0x1418ae2da: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t321;
    *(uint8_t*)0x7fff001fef2e = t322;
    *(uint8_t*)0x7fff001fef2d = t323;
    *(uint8_t*)0x7fff001fef2c = t324;
    *(uint8_t*)0x7fff001fef2b = t325;
    *(uint8_t*)0x7fff001fef2a = t326;
    *(uint8_t*)0x7fff001fef29 = t327;
    *(uint64_t*)0x7fff001fef28 = v8482;

    // 0x1418ae2e2: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0xdd;
    *(uint8_t*)0x7fff001fef36 = 0xeb;
    *(uint8_t*)0x7fff001fef35 = 0xbf;
    *(uint8_t*)0x7fff001fef34 = 0x48;
    *(uint8_t*)0x7fff001fef33 = 0x7d;
    *(uint8_t*)0x7fff001fef32 = 0x80;
    *(uint8_t*)0x7fff001fef31 = 0x11;
    *(uint64_t*)0x7fff001fef30 = v8133;

    // 0x1418ae2ea: mov qword ptr [r12 + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t328;
    *(uint8_t*)0x7fff001fef46 = t329;
    *(uint8_t*)0x7fff001fef45 = t330;
    *(uint8_t*)0x7fff001fef44 = t331;
    *(uint8_t*)0x7fff001fef43 = t332;
    *(uint8_t*)0x7fff001fef42 = t333;
    *(uint8_t*)0x7fff001fef41 = t334;
    *(uint64_t*)0x7fff001fef40 = v8229;

    // 0x1418ae2f2: adc r11d, 0
    *(bytes<0>*)<sym> = t335;

    // 0x1418ae2f6: sub r11d, ebx
    *(bytes<0>*)<sym> = t336;

    // 0x1418ae2f9: add r11d, 0x10779958
    *(bytes<0>*)<sym> = t337;

    // 0x1418ae336: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t338;
    *(uint8_t*)0x7fff001fefb6 = t339;
    *(uint8_t*)0x7fff001fefb5 = t340;
    *(uint8_t*)0x7fff001fefb4 = t341;
    *(uint8_t*)0x7fff001fefb3 = t342;
    *(uint8_t*)0x7fff001fefb2 = t343;
    *(uint8_t*)0x7fff001fefb1 = t344;
    *(uint64_t*)0x7fff001fefb0 = v8629;

    // 0x1418ae379: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x23;
    *(uint8_t*)0x7fff001fefde = 0xc9;
    *(uint8_t*)0x7fff001fefdd = 0x2b;
    *(uint8_t*)0x7fff001fefdc = 0xfd;
    *(uint8_t*)0x7fff001fefdb = 0x64;
    *(uint8_t*)0x7fff001fefda = 0xe6;
    *(uint8_t*)0x7fff001fefd9 = 0x6;
    *(uint64_t*)0x7fff001fefd8 = v8694;

    // 0x1403e0be5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xb;
    *(uint64_t*)0x7fff001fee38 = 0x1403e0bea;

    // 0x1403e0bf2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xb;
    *(uint64_t*)0x7fff001feff8 = 0x1403e0bf6;

    // 0xddebbf487d8026c3: add byte ptr [rax], al
    *(uint8_t*)0xddebbf487d80118b = 0x3f;
```
