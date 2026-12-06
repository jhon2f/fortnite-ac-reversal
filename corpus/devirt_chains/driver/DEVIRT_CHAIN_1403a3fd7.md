# Devirtualized pseudocode — chain driver_1403a3fd7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a3fd7` |
| seed | `0x219ae248c5c4a081` |
| insns_emulated | `3155` |
| expected_insns | `999` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xef29dd6cbddc169e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 949 |
| raw mem_writes | 5435 |
| stmts after lifting | 2334 |
| constant-only writes before fold | 1475 |
| constant-only writes after fold  | 1475 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 808 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 5.34 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xcaab35e4170a506e
   rdx = 0xef29dd6cbddc0678
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xef29dd6cbddc16a0
```

## CSE common sub-expressions

```
    t1 = (v6153 ^ v6149)
    t2 = (v6155 * v6149)
    t3 = (v6166 >> 0x3c)
    t4 = (v6175 >> 0x20)
    t5 = (v6177 >> (zext<64>(extract<7:0>(v6168)) & 0x3f))
    t6 = (v6184 ^ v6162)
    t7 = (v6201 * v6149)
    t8 = (v6214 ^ v6212)
    t9 = (v6216 * v6212)
   t10 = (v6227 >> 0x3c)
   t11 = (v6236 >> 0x20)
   t12 = (v6238 >> (zext<64>(extract<7:0>(v6229)) & 0x3f))
   t13 = (v6245 ^ v6223)
   t14 = (v6252 * v6212)
   t15 = (v6259 ^ v6208)
   t16 = (v6270 ^ v6263)
   t17 = (v6281 ^ v6279)
   t18 = (v6283 * v6279)
   t19 = (v6294 >> 0x3c)
   t20 = (v6303 >> 0x20)
   t21 = (v6305 >> (zext<64>(extract<7:0>(v6296)) & 0x3f))
   t22 = (v6312 ^ v6290)
   t23 = (v6319 * v6279)
   t24 = (v6326 ^ v6208)
   t25 = (v6339 ^ v6337)
   t26 = (v6341 * v6337)
   t27 = (v6352 >> 0x3c)
   t28 = (v6361 >> 0x20)
   t29 = (v6363 >> (zext<64>(extract<7:0>(v6354)) & 0x3f))
   t30 = (v6377 ^ v6330)
   t31 = (v6379 | v6272)
   t32 = (v6370 ^ v6348)
   t33 = (v6393 * v6337)
   t34 = (v6400 ^ v6208)
   t35 = (v6411 ^ v6404)
   t36 = (v6413 | v6386)
   t37 = concat(0x0, ((v6479 == 1) ? 0x1 : 0x0))
   t38 = (v6494 ^ v6492)
   t39 = (v6496 * v6492)
   t40 = (v6507 >> 0x3c)
   t41 = (v6516 >> 0x20)
   t42 = (v6518 >> (zext<64>(extract<7:0>(v6509)) & 0x3f))
   t43 = (v6525 ^ v6503)
   t44 = (v6532 * v6492)
   t45 = (v6539 ^ v6208)
   t46 = (v6595 + v6587)
   t47 = (v6670 * v6672)
   t48 = (v6672 - v6678)
   t49 = (v6674 - v6716)
   t50 = (v6662 ^ v3948)
   t51 = (v6730 - v6716)
   t52 = (v7063 * v7065)
   t53 = zext<?>(v7075)
   t54 = -(v7076)
   t55 = (v7086 + v7076)
   t56 = (v7144 * v7065)
   t57 = (v7150 + v7067)
   t58 = (v7367 - v7365)
   t59 = (v7377 - v7365)
   t60 = (v7599 + v6543)
   t61 = (v7637 + v7629)
   t62 = (v7971 * v7969)
   t63 = (v7977 >> 0x20)
   t64 = (v7986 >> 0x3c)
   t65 = (v7979 >> (zext<64>(extract<7:0>(v7988)) & 0x3f))
   t66 = (v7995 ^ v7973)
   t67 = (v8002 * v7969)
   t68 = (v8009 ^ v7913)
   t69 = concat(extract<63:8>(v7907), vip_ctx_208)
   t70 = (v8024 * v8013)
   t71 = (v8030 ^ v7913)
   t72 = (v8032 ^ v8026)
   t73 = (v8046 * v8013)
   t74 = (v8052 - v8048)
   t75 = extract<63:56>(v2048)
   t76 = extract<55:48>(v2048)
   t77 = extract<47:40>(v2048)
   t78 = extract<39:32>(v2048)
   t79 = extract<31:24>(v2048)
   t80 = extract<23:16>(v2048)
   t81 = extract<15:8>(v2048)
   t82 = extract<63:56>(v2050)
   t83 = extract<55:48>(v2050)
   t84 = extract<47:40>(v2050)
   t85 = extract<39:32>(v2050)
   t86 = extract<31:24>(v2050)
   t87 = extract<23:16>(v2050)
   t88 = extract<15:8>(v2050)
   t89 = extract<63:56>(v2054)
   t90 = extract<55:48>(v2054)
   t91 = extract<47:40>(v2054)
   t92 = extract<39:32>(v2054)
   t93 = extract<31:24>(v2054)
   t94 = extract<23:16>(v2054)
   t95 = extract<15:8>(v2054)
   t96 = extract<63:56>(v2058)
   t97 = extract<55:48>(v2058)
   t98 = extract<47:40>(v2058)
   t99 = extract<39:32>(v2058)
  t100 = extract<31:24>(v2058)
  t101 = extract<23:16>(v2058)
  t102 = extract<15:8>(v2058)
  t103 = extract<63:56>(v2056)
  t104 = extract<55:48>(v2056)
  t105 = extract<47:40>(v2056)
  t106 = extract<39:32>(v2056)
  t107 = extract<31:24>(v2056)
  t108 = extract<23:16>(v2056)
  t109 = extract<15:8>(v2056)
  t110 = extract<63:56>(v2051)
  t111 = extract<55:48>(v2051)
  t112 = extract<47:40>(v2051)
  t113 = extract<39:32>(v2051)
  t114 = extract<31:24>(v2051)
  t115 = extract<23:16>(v2051)
  t116 = extract<15:8>(v2051)
  t117 = extract<63:56>(v2053)
  t118 = extract<55:48>(v2053)
  t119 = extract<47:40>(v2053)
  t120 = extract<39:32>(v2053)
  t121 = extract<31:24>(v2053)
  t122 = extract<23:16>(v2053)
  t123 = extract<15:8>(v2053)
  t124 = extract<63:56>(v2055)
  t125 = extract<55:48>(v2055)
  t126 = extract<47:40>(v2055)
  t127 = extract<39:32>(v2055)
  t128 = extract<31:24>(v2055)
  t129 = extract<23:16>(v2055)
  t130 = extract<15:8>(v2055)
  t131 = extract<63:56>(v2057)
  t132 = extract<55:48>(v2057)
  t133 = extract<47:40>(v2057)
  t134 = extract<39:32>(v2057)
  t135 = extract<31:24>(v2057)
  t136 = extract<23:16>(v2057)
  t137 = extract<15:8>(v2057)
  t138 = extract<63:56>(v2403)
  t139 = extract<55:48>(v2403)
  t140 = extract<47:40>(v2403)
  t141 = extract<39:32>(v2403)
  t142 = extract<31:24>(v2403)
  t143 = extract<23:16>(v2403)
  t144 = extract<15:8>(v2403)
  t145 = extract<63:56>(v2059)
  t146 = extract<55:48>(v2059)
  t147 = extract<47:40>(v2059)
  t148 = extract<39:32>(v2059)
  t149 = extract<31:24>(v2059)
  t150 = extract<23:16>(v2059)
  t151 = extract<15:8>(v2059)
  t152 = extract<63:56>(v2049)
  t153 = extract<55:48>(v2049)
  t154 = extract<47:40>(v2049)
  t155 = extract<39:32>(v2049)
  t156 = extract<31:24>(v2049)
  t157 = extract<23:16>(v2049)
  t158 = extract<15:8>(v2049)
  t159 = extract<63:56>(v3831)
  t160 = extract<55:48>(v3831)
  t161 = extract<47:40>(v3831)
  t162 = extract<39:32>(v3831)
  t163 = extract<31:24>(v3831)
  t164 = extract<23:16>(v3831)
  t165 = extract<15:8>(v3831)
  t166 = extract<63:56>(v3857)
  t167 = extract<55:48>(v3857)
  t168 = extract<47:40>(v3857)
  t169 = extract<39:32>(v3857)
  t170 = extract<31:24>(v3857)
  t171 = extract<23:16>(v3857)
  t172 = extract<15:8>(v3857)
  t173 = extract<63:56>(v3870)
  t174 = extract<55:48>(v3870)
  t175 = extract<47:40>(v3870)
  t176 = extract<39:32>(v3870)
  t177 = extract<31:24>(v3870)
  t178 = extract<23:16>(v3870)
  t179 = extract<15:8>(v3870)
  t180 = extract<63:56>(v3883)
  t181 = extract<55:48>(v3883)
  t182 = extract<47:40>(v3883)
  t183 = extract<39:32>(v3883)
  t184 = extract<31:24>(v3883)
  t185 = extract<23:16>(v3883)
  t186 = extract<15:8>(v3883)
  t187 = extract<63:56>(v3909)
  t188 = extract<55:48>(v3909)
  t189 = extract<47:40>(v3909)
  t190 = extract<39:32>(v3909)
  t191 = extract<31:24>(v3909)
  t192 = extract<23:16>(v3909)
  t193 = extract<15:8>(v3909)
  t194 = extract<63:56>(v3922)
  t195 = extract<55:48>(v3922)
  t196 = extract<47:40>(v3922)
  t197 = extract<39:32>(v3922)
  t198 = extract<31:24>(v3922)
  t199 = extract<23:16>(v3922)
  t200 = extract<15:8>(v3922)
  t201 = extract<63:56>(v3935)
  t202 = extract<55:48>(v3935)
  t203 = extract<47:40>(v3935)
  t204 = extract<39:32>(v3935)
  t205 = extract<31:24>(v3935)
  t206 = extract<23:16>(v3935)
  t207 = extract<15:8>(v3935)
  t208 = extract<63:56>(v3948)
  t209 = extract<55:48>(v3948)
  t210 = extract<47:40>(v3948)
  t211 = extract<39:32>(v3948)
  t212 = extract<31:24>(v3948)
  t213 = extract<23:16>(v3948)
  t214 = extract<15:8>(v3948)
  t215 = extract<63:56>(v3961)
  t216 = extract<55:48>(v3961)
  t217 = extract<47:40>(v3961)
  t218 = extract<39:32>(v3961)
  t219 = extract<31:24>(v3961)
  t220 = extract<23:16>(v3961)
  t221 = extract<15:8>(v3961)
  t222 = extract<63:56>(v3974)
  t223 = extract<55:48>(v3974)
  t224 = extract<47:40>(v3974)
  t225 = extract<39:32>(v3974)
  t226 = extract<31:24>(v3974)
  t227 = extract<23:16>(v3974)
  t228 = extract<15:8>(v3974)
  t229 = extract<63:56>(v6543)
  t230 = extract<55:48>(v6543)
  t231 = extract<47:40>(v6543)
  t232 = extract<39:32>(v6543)
  t233 = extract<31:24>(v6543)
  t234 = extract<23:16>(v6543)
  t235 = extract<15:8>(v6543)
  t236 = extract<63:56>(v6980)
  t237 = extract<55:48>(v6980)
  t238 = extract<47:40>(v6980)
  t239 = extract<39:32>(v6980)
  t240 = extract<31:24>(v6980)
  t241 = extract<23:16>(v6980)
  t242 = extract<15:8>(v6980)
  t243 = extract<63:56>(v7015)
  t244 = extract<55:48>(v7015)
  t245 = extract<47:40>(v7015)
  t246 = extract<39:32>(v7015)
  t247 = extract<31:24>(v7015)
  t248 = extract<23:16>(v7015)
  t249 = extract<15:8>(v7015)
  t250 = extract<31:0>(v7067)
  t251 = extract<63:56>(v7090)
  t252 = extract<55:48>(v7090)
  t253 = extract<47:40>(v7090)
  t254 = extract<39:32>(v7090)
  t255 = extract<31:24>(v7090)
  t256 = extract<23:16>(v7090)
  t257 = extract<15:8>(v7090)
  t258 = extract<63:56>(v7125)
  t259 = extract<55:48>(v7125)
  t260 = extract<47:40>(v7125)
  t261 = extract<39:32>(v7125)
  t262 = extract<31:24>(v7125)
  t263 = extract<23:16>(v7125)
  t264 = extract<15:8>(v7125)
  t265 = extract<63:56>(v7154)
  t266 = extract<55:48>(v7154)
  t267 = extract<47:40>(v7154)
  t268 = extract<39:32>(v7154)
  t269 = extract<31:24>(v7154)
  t270 = extract<23:16>(v7154)
  t271 = extract<15:8>(v7154)
  t272 = extract<63:56>(v7309)
  t273 = extract<55:48>(v7309)
  t274 = extract<47:40>(v7309)
  t275 = extract<39:32>(v7309)
  t276 = extract<31:24>(v7309)
  t277 = extract<23:16>(v7309)
  t278 = extract<15:8>(v7309)
  t279 = extract<63:56>(v7344)
  t280 = extract<55:48>(v7344)
  t281 = extract<47:40>(v7344)
  t282 = extract<39:32>(v7344)
  t283 = extract<31:24>(v7344)
  t284 = extract<23:16>(v7344)
  t285 = extract<15:8>(v7344)
  t286 = extract<63:56>(v7435)
  t287 = extract<55:48>(v7435)
  t288 = extract<47:40>(v7435)
  t289 = extract<39:32>(v7435)
  t290 = extract<31:24>(v7435)
  t291 = extract<23:16>(v7435)
  t292 = extract<15:8>(v7435)
  t293 = extract<63:56>(v7877)
  t294 = extract<55:48>(v7877)
  t295 = extract<47:40>(v7877)
  t296 = extract<39:32>(v7877)
  t297 = extract<31:24>(v7877)
  t298 = extract<23:16>(v7877)
  t299 = extract<15:8>(v7877)
  t300 = extract<63:56>(v7907)
  t301 = extract<55:48>(v7907)
  t302 = extract<47:40>(v7907)
  t303 = extract<39:32>(v7907)
  t304 = extract<31:24>(v7907)
  t305 = extract<23:16>(v7907)
  t306 = extract<15:8>(v7907)
  t307 = extract<7:0>(v8048)
  t308 = (0x2 * extract<7:0>(v8048))
  t309 = (0x3 * extract<7:0>(v8048))
  t310 = (0x4 * extract<7:0>(v8048))
  t311 = (0x5 * extract<7:0>(v8048))
  t312 = (0x6 * extract<7:0>(v8048))
  t313 = (0x7 * extract<7:0>(v8048))
  t314 = (0x8 * extract<7:0>(v8048))
  t315 = (0x9 * extract<7:0>(v8048))
  t316 = (0xa * extract<7:0>(v8048))
  t317 = (0xb * extract<7:0>(v8048))
  t318 = (0xc * extract<7:0>(v8048))
  t319 = (0xd * extract<7:0>(v8048))
  t320 = (0xe * extract<7:0>(v8048))
  t321 = (0xf * extract<7:0>(v8048))
  t322 = (0x10 * extract<7:0>(v8048))
  t323 = (0x11 * extract<7:0>(v8048))
  t324 = (0x12 * extract<7:0>(v8048))
  t325 = (0x13 * extract<7:0>(v8048))
  t326 = (0x14 * extract<7:0>(v8048))
  t327 = (0x15 * extract<7:0>(v8048))
  t328 = (0x16 * extract<7:0>(v8048))
  t329 = (0x17 * extract<7:0>(v8048))
  t330 = (0x18 * extract<7:0>(v8048))
  t331 = (0x19 * extract<7:0>(v8048))
  t332 = (0x1a * extract<7:0>(v8048))
  t333 = (0x1b * extract<7:0>(v8048))
  t334 = (0x1c * extract<7:0>(v8048))
  t335 = (0x1d * extract<7:0>(v8048))
  t336 = (0x1e * extract<7:0>(v8048))
  t337 = (0x1f * extract<7:0>(v8048))
  t338 = (0x20 * extract<7:0>(v8048))
  t339 = (0x21 * extract<7:0>(v8048))
  t340 = (0x22 * extract<7:0>(v8048))
  t341 = (0x23 * extract<7:0>(v8048))
  t342 = (0x24 * extract<7:0>(v8048))
  t343 = (0x25 * extract<7:0>(v8048))
  t344 = (0x26 * extract<7:0>(v8048))
  t345 = (0x27 * extract<7:0>(v8048))
  t346 = (0x28 * extract<7:0>(v8048))
  t347 = (0x29 * extract<7:0>(v8048))
  t348 = (0x2a * extract<7:0>(v8048))
  t349 = (0x2b * extract<7:0>(v8048))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400782b2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141bdfd4e: mov rbp, rsp
    rbp = v2770;

    // 0x141bdfd58: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141bdfd60: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141bdfda2: mov rcx, rdi
    rcx = v2840;

    // 0x141bdfdbc: add r8, rdx
    r8 = v2872;

    // 0x141bdfdfe: mov r14, r13
    r14 = v2910;

    // 0x141bdfe23: mov r11, r8
    r11 = v2996;

    // 0x141bdfe5c: mov r10, r8
    r10 = v3055;

    // 0x141bdfe7a: mov rdx, rax
    rdx = v2836;

    // 0x141bdfea1: add rcx, r10
    rcx = v2901;

    // 0x141bdfed4: sub r8, r10
    r8 = v3220;

    // 0x141bdfed7: sub r8, r11
    r8 = v3228;

    // 0x141bdfedd: add rcx, r11
    rcx = v3244;

    // 0x141bdfee4: add rcx, r8
    rcx = v3252;

    // 0x141bdff0c: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x141bdff42: sub r8, r9
    r8 = v3364;

    // 0x141bdff55: add rdi, r9
    rdi = v3390;

    // 0x141bdff65: mov rdx, rsi
    rdx = v3149;

    // 0x141bdff70: add rax, r10
    rax = v3408;

    // 0x141bdff7f: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2910;

    // 0x141bdff9e: mov r9, rdi
    r9 = v3484;

    // 0x141bdffe2: mov rdx, rcx
    rdx = v3576;

    // 0x141bdffec: imul rdx, r11
    rdx = v3580;

    // 0x141bdfff7: mov r8, r10
    r8 = v3454;

    // 0x141be003b: mov rax, rcx
    rax = v3576;

    // 0x141be003e: mov rbx, rcx
    rbx = v3576;

    // 0x141be0044: imul rax, r11
    rax = v3717;

    // 0x141be007d: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x141be0085: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141be009d: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x141be00a9: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141be00b8: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141be00c4: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141be00d0: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x141be00df: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141be00ee: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x141be00fd: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x141be010c: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x141be011b: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141be0134: mov rax, qword ptr [rbp - 0xa8]
    rax = v2880;

    // 0x141be0157: mov rax, rbx
    rax = v3715;

    // 0x141be015d: imul rax, r11
    rax = v4038;

    // 0x141be0171: mov r9, r8
    r9 = v3605;

    // 0x141be0187: mov rsi, rax
    rsi = v4102;

    // 0x141be01a5: mov r8, r15
    r8 = v4009;

    // 0x141be01ae: mov rax, rbx
    rax = v3715;

    // 0x141be01b4: imul rax, r11
    rax = v4176;

    // 0x141be01c5: mov rdi, r9
    rdi = v4074;

    // 0x141be01d7: mov rsi, rax
    rsi = v4229;

    // 0x141be01fb: mov rax, rbx
    rax = v3715;

    // 0x141be0201: imul rax, r11
    rax = v4301;

    // 0x141be0211: mov r10, rdi
    r10 = v4203;

    // 0x141be0223: mov rsi, rax
    rsi = v4360;

    // 0x141be0247: mov rax, rbx
    rax = v3715;

    // 0x141be024d: imul rax, r11
    rax = v4432;

    // 0x141be025c: mov rsi, r10
    rsi = v4334;

    // 0x141be026c: mov r10, rax
    r10 = v4491;

    // 0x141be029b: mov rdx, rbx
    rdx = v3715;

    // 0x141be029e: mov rcx, rbx
    rcx = v3715;

    // 0x141be02a4: imul rcx, r11
    rcx = v4582;

    // 0x141be02b6: mov rax, r14
    rax = v4622;

    // 0x141be02db: mov rax, rdx
    rax = v4578;

    // 0x141be02e1: imul rax, r11
    rax = v4700;

    // 0x141be02f3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3896;

    // 0x141be02f7: mov r11, rdx
    r11 = v4725;

    // 0x141be02fa: xor r11, rax
    r11 = v4723;

    // 0x141be0301: mov rcx, r11
    rcx = v4736;

    // 0x141be0308: mov r14, r11
    r14 = v4736;

    // 0x141be0315: mov r11, rdx
    r11 = v4725;

    // 0x141be0318: mov r10, rdx
    r10 = v4725;

    // 0x141be0325: xor r11, rbx
    r11 = v4776;

    // 0x141be032c: mov rcx, r11
    rcx = v4785;

    // 0x141be0333: mov rdx, r11
    rdx = v4785;

    // 0x141be0348: mov r8, rdx
    r8 = v4825;

    // 0x141be034b: mov rax, r10
    rax = v4774;

    // 0x141be0358: xor rax, r11
    rax = v4833;

    // 0x141be035f: mov rcx, rax
    rcx = v4842;

    // 0x141be0366: mov rbx, rax
    rbx = v4842;

    // 0x141be0387: mov rax, r10
    rax = v4774;

    // 0x141be0394: xor rax, rbx
    rax = v4900;

    // 0x141be039b: mov rcx, rax
    rcx = v4909;

    // 0x141be03a2: mov r11, rax
    r11 = v4909;

    // 0x141be03e2: mov rdx, r10
    rdx = v4774;

    // 0x141be03ef: xor rdx, r8
    rdx = v5011;

    // 0x141be03f6: mov rcx, rdx
    rcx = v5020;

    // 0x141be03fd: mov rax, rdx
    rax = v5020;

    // 0x141be0411: mov r13, qword ptr [rbp - 0x18]
    r13 = v3264;

    // 0x141be0415: mov r10, qword ptr [rbp - 0x98]
    r10 = v3433;

    // 0x141be0439: mov rax, qword ptr [rbp - 0x90]
    rax = v3549;

    // 0x141be0440: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3590;

    // 0x141be0452: mov rax, qword ptr [rbp - 0x78]
    rax = v3695;

    // 0x141be0456: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3725;

    // 0x141be0465: mov rax, qword ptr [rbp - 0x68]
    rax = v4018;

    // 0x141be0469: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4046;

    // 0x141be0478: mov rax, qword ptr [rbp - 0x58]
    rax = v4184;

    // 0x141be0484: mov rax, qword ptr [rbp - 0x50]
    rax = v4309;

    // 0x141be0490: mov rax, qword ptr [rbp - 0x48]
    rax = v4440;

    // 0x141be049c: mov rax, qword ptr [rbp - 0x40]
    rax = v4590;

    // 0x141be04a8: mov rax, qword ptr [rbp - 0x38]
    rax = v4708;

    // 0x141be04b3: mov rdi, rdx
    rdi = v5216;

    // 0x141be04c0: mov rsi, rcx
    rsi = v5214;

    // 0x141be04c3: mov r8, rcx
    r8 = v5214;

    // 0x141be04c6: xor rsi, rax
    rsi = v5220;

    // 0x141be04cd: mov rcx, rsi
    rcx = v5233;

    // 0x141be04d4: mov rdx, rsi
    rdx = v5233;

    // 0x141be04e0: mov r10, rdi
    r10 = v5262;

    // 0x141be04f8: mov rdi, r8
    rdi = v5224;

    // 0x141be04fb: xor rdi, rsi
    rdi = v5293;

    // 0x141be0502: mov rcx, rdi
    rcx = v5304;

    // 0x141be0509: mov rax, rdi
    rax = v5304;

    // 0x141be0527: mov rdi, r8
    rdi = v5224;

    // 0x141be052a: mov r9, r8
    r9 = v5224;

    // 0x141be052d: xor rdi, rsi
    rdi = v5351;

    // 0x141be0534: mov rcx, rdi
    rcx = v5364;

    // 0x141be053b: mov r8, rdi
    r8 = v5364;

    // 0x141be0552: mov rbx, rcx
    rbx = v5395;

    // 0x141be0578: mov r10, qword ptr [rbp - 0x28]
    r10 = v2836;

    // 0x141be057f: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2794;

    // 0x141be0593: sub rsi, r11
    rsi = v5470;

    // 0x141be05a1: mov rcx, rbx
    rcx = v5402;

    // 0x141be05b5: mov rdi, r9
    rdi = v5355;

    // 0x141be05b8: mov r14, r9
    r14 = v5355;

    // 0x141be05bf: xor rdi, rdx
    rdi = v5508;

    // 0x141be05c6: mov rcx, rdi
    rcx = v5532;

    // 0x141be05cd: mov r9, rdi
    r9 = v5532;

    // 0x141be05fd: mov rdx, rcx
    rdx = v5613;

    // 0x141be060a: mov r10, r14
    r10 = v5512;

    // 0x141be060d: xor r10, r9
    r10 = v5617;

    // 0x141be0614: mov rcx, r10
    rcx = v5628;

    // 0x141be061b: mov rdi, r10
    rdi = v5628;

    // 0x141be063d: add rsi, r11
    rsi = v5453;

    // 0x141be0640: mov rax, rdi
    rax = v5688;

    // 0x141be0643: sub rax, rsi
    rax = v5714;

    // 0x141be0657: add r10, rsi
    r10 = v5706;

    // 0x141be065a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3896;

    // 0x141be065e: mov r9, rdx
    r9 = v5746;

    // 0x141be066b: xor r9, rsi
    r9 = v5750;

    // 0x141be0672: mov rcx, r9
    rcx = v5759;

    // 0x141be0679: mov rax, r9
    rax = v5759;

    // 0x141be0683: mov r11, rdx
    r11 = v5746;

    // 0x141be0690: xor r11, r14
    r11 = v5790;

    // 0x141be0697: mov rcx, r11
    rcx = v5799;

    // 0x141be069e: mov r8, r11
    r8 = v5799;

    // 0x141be06c6: mov rax, rdx
    rax = v5746;

    // 0x141be06c9: mov rdi, rdx
    rdi = v5746;

    // 0x141be06d6: xor rax, rsi
    rax = v5870;

    // 0x141be06dd: mov rcx, rax
    rcx = v5879;

    // 0x141be06e4: mov r11, rax
    r11 = v5879;

    // 0x141be0705: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3149;

    // 0x141be0718: sub r14, r10
    r14 = v5946;

    // 0x141be0730: mov rax, rdi
    rax = v5868;

    // 0x141be073d: xor rax, r11
    rax = v5984;

    // 0x141be0744: mov rcx, rax
    rcx = v5993;

    // 0x141be074b: mov r15, rax
    r15 = v5993;

    // 0x141be0774: mov r15, rdi
    r15 = v5868;

    // 0x141be0781: xor r15, r12
    r15 = v6068;

    // 0x141be0788: mov rcx, r15
    rcx = v6077;

    // 0x141be078f: mov r11, r15
    r11 = v6077;

    // 0x141be07a9: sub r11, r10
    r11 = v6126;

    // 0x141be07ac: sub r11, r14
    r11 = v6133;

    // 0x141be07b9: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3883;

    // 0x141be07bd: mov r15, rsi
    r15 = v6151;

    // 0x141be07c0: xor r15, r8
    r15 = t1;

    // 0x141be07c3: imul r15, r8
    r15 = t2;

    // 0x141be07c7: mov rcx, r15
    rcx = v6162;

    // 0x141be07ca: shr rcx, 0x3c
    rcx = t3;

    // 0x141be07ce: mov r12, r15
    r12 = v6162;

    // 0x141be07d1: shr r12, 0x20
    r12 = t4;

    // 0x141be07d5: shr r12, cl
    r12 = t5;

    // 0x141be07e5: xor r12, r15
    r12 = t6;

    // 0x141be07e8: imul r12, r8
    r12 = t7;

    // 0x141be07f6: mov r11, rsi
    r11 = v6151;

    // 0x141be07f9: xor r11, r8
    r11 = t8;

    // 0x141be07fc: imul r11, r8
    r11 = t9;

    // 0x141be0800: mov rcx, r11
    rcx = v6223;

    // 0x141be0803: shr rcx, 0x3c
    rcx = t10;

    // 0x141be0807: mov r15, r11
    r15 = v6223;

    // 0x141be080a: shr r15, 0x20
    r15 = t11;

    // 0x141be080e: shr r15, cl
    r15 = t12;

    // 0x141be0811: xor r15, r11
    r15 = t13;

    // 0x141be0814: imul r15, r8
    r15 = t14;

    // 0x141be0818: xor r15, r12
    r15 = t15;

    // 0x141be0825: xor r8, r15
    r8 = t16;

    // 0x141be0832: mov r13, rsi
    r13 = v6151;

    // 0x141be0835: xor r13, r15
    r13 = t17;

    // 0x141be0838: imul r13, r15
    r13 = t18;

    // 0x141be083c: mov rcx, r13
    rcx = v6290;

    // 0x141be083f: shr rcx, 0x3c
    rcx = t19;

    // 0x141be0843: mov r11, r13
    r11 = v6290;

    // 0x141be0846: shr r11, 0x20
    r11 = t20;

    // 0x141be084a: shr r11, cl
    r11 = t21;

    // 0x141be084d: xor r11, r13
    r11 = t22;

    // 0x141be0850: imul r11, r15
    r11 = t23;

    // 0x141be0854: xor r11, r12
    r11 = t24;

    // 0x141be0861: mov rax, rsi
    rax = v6151;

    // 0x141be0864: xor rax, r15
    rax = t25;

    // 0x141be0867: imul rax, r15
    rax = t26;

    // 0x141be086b: mov rcx, rax
    rcx = v6348;

    // 0x141be086e: shr rcx, 0x3c
    rcx = t27;

    // 0x141be0872: mov r13, rax
    r13 = v6348;

    // 0x141be0875: shr r13, 0x20
    r13 = t28;

    // 0x141be0879: shr r13, cl
    r13 = t29;

    // 0x141be0886: xor rcx, r11
    rcx = t30;

    // 0x141be0889: or rcx, r8
    rcx = t31;

    // 0x141be088c: xor r13, rax
    r13 = t32;

    // 0x141be088f: imul r13, r15
    r13 = t33;

    // 0x141be0893: xor r13, r12
    r13 = t34;

    // 0x141be08a0: xor rax, r13
    rax = t35;

    // 0x141be08a7: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3207;

    // 0x141be08b1: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2794;

    // 0x141be08bf: add r8, r10
    r8 = v5738;

    // 0x141be08cc: sub r13, r8
    r13 = v6447;

    // 0x141be08db: or rax, rcx
    rax = t36;

    // 0x141be08e4: sete r11b
    r11 = t37;

    // 0x141be08f5: mov rdx, rsi
    rdx = v6151;

    // 0x141be08f8: xor rdx, rax
    rdx = t38;

    // 0x141be08fb: imul rdx, rax
    rdx = t39;

    // 0x141be08ff: mov rcx, rdx
    rcx = v6503;

    // 0x141be0902: shr rcx, 0x3c
    rcx = t40;

    // 0x141be0906: mov rsi, rdx
    rsi = v6503;

    // 0x141be0909: shr rsi, 0x20
    rsi = t41;

    // 0x141be090d: shr rsi, cl
    rsi = t42;

    // 0x141be0910: xor rsi, rdx
    rsi = t43;

    // 0x141be0913: imul rsi, rax
    rsi = t44;

    // 0x141be0917: xor rsi, r12
    rsi = t45;

    // 0x141be0921: mov rax, rsi
    rax = v6543;

    // 0x141be0924: sub rax, r10
    rax = v6561;

    // 0x141be0927: sub rax, r14
    rax = v6563;

    // 0x141be092a: sub rax, r9
    rax = v6571;

    // 0x141be092d: sub rax, r13
    rax = v6579;

    // 0x141be093a: add rcx, rax
    rcx = t46;

    // 0x141be093d: add r8, qword ptr [rbp - 0x30]
    r8 = v3818;

    // 0x141be0941: add r8, r13
    r8 = v6605;

    // 0x141be094f: add r8, rcx
    r8 = v6613;

    // 0x141be0952: or rbx, qword ptr [rbp - 0xd8]
    rbx = v5956;

    // 0x141be097d: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3831;

    // 0x141be0984: imul rax, r9
    rax = t47;

    // 0x141be0988: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3844;

    // 0x141be098f: sub r9, rdx
    r9 = t48;

    // 0x141be0992: mov r12, qword ptr [rbp - 0x38]
    r12 = v5262;

    // 0x141be0996: mov r10, r12
    r10 = v6688;

    // 0x141be099d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5480;

    // 0x141be09a1: or rdi, qword ptr [rbp - 0x28]
    rdi = v5659;

    // 0x141be09a9: lea rsi, [r10 + rdx]
    rsi = v6678;

    // 0x141be09ad: sub rax, rsi
    rax = t49;

    // 0x141be09b4: xor rcx, qword ptr [rbp - 0xc8]
    rcx = t50;

    // 0x141be09bb: sub rcx, rsi
    rcx = t51;

    // 0x141be09be: add rsi, rax
    rsi = v6716;

    // 0x141be09c1: sub rcx, rax
    rcx = v6737;

    // 0x141be09c4: add rax, r10
    rax = v6692;

    // 0x141be09c7: sub r9, rax
    r9 = v6680;

    // 0x141be09d2: add rsi, rcx
    rsi = v6745;

    // 0x141be09d5: sub r9, rcx
    r9 = v6769;

    // 0x141be09d8: or r11, qword ptr [rbp - 0x20]
    r11 = v6457;

    // 0x141be09e0: add r9, rsi
    r9 = v6792;

    // 0x141be09e3: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5595;

    // 0x141be09f4: mov r10, qword ptr [rbp - 0x50]
    r10 = v5169;

    // 0x141be09f8: sub rdx, r10
    rdx = v6678;

    // 0x141be09fb: mov rsi, rbx
    rsi = v6644;

    // 0x141be09fe: or rsi, r11
    rsi = v6808;

    // 0x141be0a24: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2673;

    // 0x141be0a3e: or r14, rsi
    r14 = v6930;

    // 0x141be0a41: mov rax, rdx
    rax = v6842;

    // 0x141be0a44: imul rax, r14
    rax = v6939;

    // 0x141be0a48: add rax, r10
    rax = v6941;

    // 0x141be0a4f: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3857;

    // 0x141be0a56: mov rax, qword ptr [rbp - 0x58]
    rax = v5199;

    // 0x141be0a5a: sub r8, rax
    r8 = v6964;

    // 0x141be0a5d: imul r8, r14
    r8 = v6968;

    // 0x141be0a61: add r8, rax
    r8 = v6976;

    // 0x141be0a68: mov rax, qword ptr [rbp - 0x100]
    rax = v3870;

    // 0x141be0a6f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5154;

    // 0x141be0a73: sub rax, rdx
    rax = v6999;

    // 0x141be0a76: imul rax, r14
    rax = v7003;

    // 0x141be0a7a: add rax, rdx
    rax = v7011;

    // 0x141be0a96: imul r8, r14
    r8 = v7036;

    // 0x141be0ab2: mov r13, qword ptr [rbp - 0x108]
    r13 = v3922;

    // 0x141be0ab9: imul r8, r13
    r8 = t52;

    // 0x141be0abd: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3896;

    // 0x141be0ac1: mov r9, rdi
    r9 = v7071;

    // 0x141be0ac4: mov ebx, r8d
    rbx = t53;

    // 0x141be0ac7: sub r9, rbx
    r9 = t54;

    // 0x141be0aca: imul r9, r14
    r9 = v7078;

    // 0x141be0ace: add r9, rbx
    r9 = t55;

    // 0x141be0ad8: mov rax, qword ptr [rbp - 0x110]
    rax = v3909;

    // 0x141be0adf: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5184;

    // 0x141be0ae3: sub rax, rdx
    rax = v7109;

    // 0x141be0ae6: imul rax, r14
    rax = v7113;

    // 0x141be0aea: add rax, rdx
    rax = v7121;

    // 0x141be0afe: imul r9, r13
    r9 = t56;

    // 0x141be0b02: imul r9, r14
    r9 = v7146;

    // 0x141be0b06: add r9, r8
    r9 = t57;

    // 0x141be0b13: mov r10, qword ptr [rbp - 0x118]
    r10 = v3935;

    // 0x141be0b1a: sub r10, r8
    r10 = v7175;

    // 0x141be0b1d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6698;

    // 0x141be0b21: mov r9, rdx
    r9 = v7185;

    // 0x141be0b24: mov rbx, r12
    rbx = v6688;

    // 0x141be0b27: or r9, r12
    r9 = v6688;

    // 0x141be0b40: mov rax, qword ptr [rbp - 0x88]
    rax = v5122;

    // 0x141be0b47: sub rax, r8
    rax = v7212;

    // 0x141be0b4a: add r8, rbx
    r8 = v7208;

    // 0x141be0b4d: sub rax, rbx
    rax = v7214;

    // 0x141be0b50: sub r10, rbx
    r10 = v7177;

    // 0x141be0b57: mov rdi, rdx
    rdi = v7185;

    // 0x141be0b5a: add r8, rax
    r8 = v7246;

    // 0x141be0b5d: sub r10, rax
    r10 = v7238;

    // 0x141be0b64: add r10, r8
    r10 = v7252;

    // 0x141be0b67: mov rax, rcx
    rax = v6890;

    // 0x141be0b71: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3948;

    // 0x141be0b78: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5105;

    // 0x141be0b7f: sub rsi, rcx
    rsi = v7293;

    // 0x141be0b82: imul rsi, r14
    rsi = v7297;

    // 0x141be0b86: add rsi, rcx
    rsi = v7305;

    // 0x141be0b90: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3961;

    // 0x141be0b97: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5139;

    // 0x141be0b9e: sub rsi, rcx
    rsi = v7328;

    // 0x141be0ba1: imul rsi, r14
    rsi = v7332;

    // 0x141be0ba5: add rsi, rcx
    rsi = v7340;

    // 0x141be0baf: mov r10, rax
    r10 = v7280;

    // 0x141be0bb2: mov rax, qword ptr [rbp - 0xd0]
    rax = v3857;

    // 0x141be0bb9: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3974;

    // 0x141be0bc0: sub rbx, rax
    rbx = t58;

    // 0x141be0bc3: mov r8, r13
    r8 = v7065;

    // 0x141be0bc6: sub r8, rax
    r8 = t59;

    // 0x141be0bcd: lea rsi, [r9 + rax]
    rsi = v7365;

    // 0x141be0bd1: sub r8, r9
    r8 = v7379;

    // 0x141be0bd4: sub rbx, r9
    rbx = v7369;

    // 0x141be0bd7: mov r13, qword ptr [rbp - 0x80]
    r13 = v6644;

    // 0x141be0bdf: add rsi, r8
    rsi = v7391;

    // 0x141be0be2: sub rbx, r8
    rbx = v7401;

    // 0x141be0be9: add rbx, rsi
    rbx = v7415;

    // 0x141be0bf3: mov rax, qword ptr [rbp - 0x30]
    rax = v3818;

    // 0x141be0bf7: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4965;

    // 0x141be0c01: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5355;

    // 0x141be0c23: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v2794;

    // 0x141be0c30: sub r8, rsi
    r8 = v7501;

    // 0x141be0c40: add rsi, rcx
    rsi = v7458;

    // 0x141be0c54: mov rcx, r11
    rcx = v6808;

    // 0x141be0c57: add r8, r9
    r8 = v7537;

    // 0x141be0c6e: mov r14, qword ptr [rbp - 0x138]
    r14 = v3312;

    // 0x141be0c9a: add rax, qword ptr [rbp - 0xb0]
    rax = t60;

    // 0x141be0ca1: sub rax, rbx
    rax = v7621;

    // 0x141be0cae: add r11, rax
    r11 = t61;

    // 0x141be0cb9: add rbx, rsi
    rbx = v7572;

    // 0x141be0cc9: add rsi, r11
    rsi = v7661;

    // 0x141be0ce6: add r8, rsi
    r8 = v7591;

    // 0x141be0cfa: add rsi, r12
    rsi = v7721;

    // 0x141be0d01: sub r12, rsi
    r12 = v7204;

    // 0x141be0d0e: add rdi, r12
    rdi = v7743;

    // 0x141be0d15: sub r12, rdi
    r12 = v7735;

    // 0x141be0d22: add rdx, r12
    rdx = v7765;

    // 0x141be0d29: add r15, r14
    r15 = v7579;

    // 0x141be0d2c: add r15, rsi
    r15 = v7779;

    // 0x141be0d2f: add r15, rdi
    r15 = v7787;

    // 0x141be0d32: add r15, rdx
    r15 = v7795;

    // 0x141be0d49: mov r12, r10
    r12 = v7363;

    // 0x141be0d53: pop rbp
    rbp = v2057;

    // 0x14045d528: mov rsp, r12
    rsp = v7829;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6819;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6945;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6980;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7015;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7090;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7125;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7154;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7272;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7309;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7344;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7435;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140015fa8: mov rax, rcx
    rax = v7857;

    // 0x140015fab: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140015fb5: mov r9, rdx
    r9 = v7913;

    // 0x140015fb8: imul r9, r8
    r9 = t62;

    // 0x140015fbc: mov r10, r9
    r10 = v7973;

    // 0x140015fbf: shr r10, 0x20
    r10 = t63;

    // 0x140015fc3: mov rcx, r9
    rcx = v7973;

    // 0x140015fc6: shr rcx, 0x3c
    rcx = t64;

    // 0x140015fca: shr r10, cl
    r10 = t65;

    // 0x140015fcd: xor r10, r9
    r10 = t66;

    // 0x140015fd0: imul r10, r8
    r10 = t67;

    // 0x140015fd4: xor r10, rdx
    r10 = t68;

    // 0x140015fd7: mov bl, byte ptr [rax + 8]
    rbx = t69;

    // 0x140015fda: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140015fed: imul rax, r10
    rax = t70;

    // 0x140015ffb: xor rcx, rdx
    rcx = t71;

    // 0x140015ffe: xor rcx, rax
    rcx = t72;

    // 0x14001600b: imul rax, r10
    rax = t73;

    // 0x140016016: sub rdx, rax
    rdx = t74;

    // 0x140016019: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t75;
    *(uint8_t*)0x7fff001fee4e = t76;
    *(uint8_t*)0x7fff001fee4d = t77;
    *(uint8_t*)0x7fff001fee4c = t78;
    *(uint8_t*)0x7fff001fee4b = t79;
    *(uint8_t*)0x7fff001fee4a = t80;
    *(uint8_t*)0x7fff001fee49 = t81;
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
    *(uint8_t*)0x7fff001fee77 = t82;
    *(uint8_t*)0x7fff001fee76 = t83;
    *(uint8_t*)0x7fff001fee75 = t84;
    *(uint8_t*)0x7fff001fee74 = t85;
    *(uint8_t*)0x7fff001fee73 = t86;
    *(uint8_t*)0x7fff001fee72 = t87;
    *(uint8_t*)0x7fff001fee71 = t88;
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
    *(uint8_t*)0x7fff001fee97 = t89;
    *(uint8_t*)0x7fff001fee96 = t90;
    *(uint8_t*)0x7fff001fee95 = t91;
    *(uint8_t*)0x7fff001fee94 = t92;
    *(uint8_t*)0x7fff001fee93 = t93;
    *(uint8_t*)0x7fff001fee92 = t94;
    *(uint8_t*)0x7fff001fee91 = t95;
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
    *(uint8_t*)0x7fff001feecf = t96;
    *(uint8_t*)0x7fff001feece = t97;
    *(uint8_t*)0x7fff001feecd = t98;
    *(uint8_t*)0x7fff001feecc = t99;
    *(uint8_t*)0x7fff001feecb = t100;
    *(uint8_t*)0x7fff001feeca = t101;
    *(uint8_t*)0x7fff001feec9 = t102;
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
    *(uint8_t*)0x7fff001fee27 = t103;
    *(uint8_t*)0x7fff001fee26 = t104;
    *(uint8_t*)0x7fff001fee25 = t105;
    *(uint8_t*)0x7fff001fee24 = t106;
    *(uint8_t*)0x7fff001fee23 = t107;
    *(uint8_t*)0x7fff001fee22 = t108;
    *(uint8_t*)0x7fff001fee21 = t109;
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
    *(uint8_t*)0x7fff001fef2f = t110;
    *(uint8_t*)0x7fff001fef2e = t111;
    *(uint8_t*)0x7fff001fef2d = t112;
    *(uint8_t*)0x7fff001fef2c = t113;
    *(uint8_t*)0x7fff001fef2b = t114;
    *(uint8_t*)0x7fff001fef2a = t115;
    *(uint8_t*)0x7fff001fef29 = t116;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t117;
    *(uint8_t*)0x7fff001fef3e = t118;
    *(uint8_t*)0x7fff001fef3d = t119;
    *(uint8_t*)0x7fff001fef3c = t120;
    *(uint8_t*)0x7fff001fef3b = t121;
    *(uint8_t*)0x7fff001fef3a = t122;
    *(uint8_t*)0x7fff001fef39 = t123;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t124;
    *(uint8_t*)0x7fff001fef46 = t125;
    *(uint8_t*)0x7fff001fef45 = t126;
    *(uint8_t*)0x7fff001fef44 = t127;
    *(uint8_t*)0x7fff001fef43 = t128;
    *(uint8_t*)0x7fff001fef42 = t129;
    *(uint8_t*)0x7fff001fef41 = t130;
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
    *(uint8_t*)0x7fff001fef67 = t131;
    *(uint8_t*)0x7fff001fef66 = t132;
    *(uint8_t*)0x7fff001fef65 = t133;
    *(uint8_t*)0x7fff001fef64 = t134;
    *(uint8_t*)0x7fff001fef63 = t135;
    *(uint8_t*)0x7fff001fef62 = t136;
    *(uint8_t*)0x7fff001fef61 = t137;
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
    *(uint8_t*)0x7fff001fef97 = t138;
    *(uint8_t*)0x7fff001fef96 = t139;
    *(uint8_t*)0x7fff001fef95 = t140;
    *(uint8_t*)0x7fff001fef94 = t141;
    *(uint8_t*)0x7fff001fef93 = t142;
    *(uint8_t*)0x7fff001fef92 = t143;
    *(uint8_t*)0x7fff001fef91 = t144;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t145;
    *(uint8_t*)0x7fff001fef9e = t146;
    *(uint8_t*)0x7fff001fef9d = t147;
    *(uint8_t*)0x7fff001fef9c = t148;
    *(uint8_t*)0x7fff001fef9b = t149;
    *(uint8_t*)0x7fff001fef9a = t150;
    *(uint8_t*)0x7fff001fef99 = t151;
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
    *(uint8_t*)0x7fff001fefb7 = t152;
    *(uint8_t*)0x7fff001fefb6 = t153;
    *(uint8_t*)0x7fff001fefb5 = t154;
    *(uint8_t*)0x7fff001fefb4 = t155;
    *(uint8_t*)0x7fff001fefb3 = t156;
    *(uint8_t*)0x7fff001fefb2 = t157;
    *(uint8_t*)0x7fff001fefb1 = t158;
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

    // 0x1403a3fee: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400782c3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400782d4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141bdfd4d: push rbp
    *(uint8_t*)0x7fff001fee37 = t131;
    *(uint8_t*)0x7fff001fee36 = t132;
    *(uint8_t*)0x7fff001fee35 = t133;
    *(uint8_t*)0x7fff001fee34 = t134;
    *(uint8_t*)0x7fff001fee33 = t135;
    *(uint8_t*)0x7fff001fee32 = t136;
    *(uint8_t*)0x7fff001fee31 = t137;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141bdfd7f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xebd3dd6af8446839;

    // 0x141bdfd82: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141bdfd92: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xebd3dd6af844683a;

    // 0x141bdfdbf: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v2880;

    // 0x141bdfded: mov dword ptr [rbp - 0x30], r8d
    *(uint32_t*)0x7fff001fee00 = 0x2bd000;

    // 0x141bdfe01: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x3b;
    *(uint8_t*)0x7fff001fed76 = 0x56;
    *(uint8_t*)0x7fff001fed75 = 0x32;
    *(uint8_t*)0x7fff001fed74 = 0x29;
    *(uint8_t*)0x7fff001fed73 = 0x5a;
    *(uint8_t*)0x7fff001fed72 = 0x6b;
    *(uint8_t*)0x7fff001fed71 = 0xd0;
    *(uint64_t*)0x7fff001fed70 = v2910;

    // 0x141bdfe12: mov dword ptr [rbp - 0x10], edx
    *(uint32_t*)0x7fff001fee20 = 0x8a569;

    // 0x141bdfe18: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x2bd000;

    // 0x141bdfe34: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x8a569;

    // 0x141bdfe62: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v2792;

    // 0x141bdfe7d: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2836;

    // 0x141bdfe8d: cmp rbx, r9
    *(bytes<0>*)<sym> = 0x6e203df8b67ceac0;

    // 0x141bdfec4: cmp rbx, r9
    *(bytes<0>*)<sym> = 0x3a5c8b3a7d1513c8;

    // 0x141bdfeca: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3207;

    // 0x141bdfee7: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3264;

    // 0x141bdff05: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x26;
    *(uint8_t*)0x7fff001fed7e = 0x3d;
    *(uint8_t*)0x7fff001fed7d = 0x76;
    *(uint8_t*)0x7fff001fed7c = 0xd;
    *(uint8_t*)0x7fff001fed7b = 0x21;
    *(uint8_t*)0x7fff001fed7a = 0xed;
    *(uint8_t*)0x7fff001fed79 = 0xb1;
    *(uint64_t*)0x7fff001fed78 = v2794;

    // 0x141bdff17: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v3312;

    // 0x141bdff68: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3149;

    // 0x141bdff73: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3433;

    // 0x141bdff94: cmp eax, edi
    *(bytes<0>*)<sym> = 0x2bd000;

    // 0x141bdffab: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x8a569;

    // 0x141bdffcf: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3549;

    // 0x141bdfff0: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3590;

    // 0x141be000c: cmp edx, r9d
    *(bytes<0>*)<sym> = 0xb0;

    // 0x141be0024: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141be0037: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3695;

    // 0x141be0048: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3725;

    // 0x141be005b: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0xb8;

    // 0x141be0074: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141be0081: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0xe4;
    *(uint8_t*)0x7fff001fee06 = 0x11;
    *(uint8_t*)0x7fff001fee05 = 0x6b;
    *(uint8_t*)0x7fff001fee04 = 0xf2;
    *(uint8_t*)0x7fff001fee03 = 0x8b;
    *(uint8_t*)0x7fff001fee02 = 0x42;
    *(uint8_t*)0x7fff001fee01 = 0xfe;
    *(uint64_t*)0x7fff001fee00 = v3818;

    // 0x141be008a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t159;
    *(uint8_t*)0x7fff001fed3e = t160;
    *(uint8_t*)0x7fff001fed3d = t161;
    *(uint8_t*)0x7fff001fed3c = t162;
    *(uint8_t*)0x7fff001fed3b = t163;
    *(uint8_t*)0x7fff001fed3a = t164;
    *(uint8_t*)0x7fff001fed39 = t165;
    *(uint64_t*)0x7fff001fed38 = v3831;

    // 0x141be0096: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3844;

    // 0x141be00a2: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t166;
    *(uint8_t*)0x7fff001fed66 = t167;
    *(uint8_t*)0x7fff001fed65 = t168;
    *(uint8_t*)0x7fff001fed64 = t169;
    *(uint8_t*)0x7fff001fed63 = t170;
    *(uint8_t*)0x7fff001fed62 = t171;
    *(uint8_t*)0x7fff001fed61 = t172;
    *(uint64_t*)0x7fff001fed60 = v3857;

    // 0x141be00b1: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t173;
    *(uint8_t*)0x7fff001fed36 = t174;
    *(uint8_t*)0x7fff001fed35 = t175;
    *(uint8_t*)0x7fff001fed34 = t176;
    *(uint8_t*)0x7fff001fed33 = t177;
    *(uint8_t*)0x7fff001fed32 = t178;
    *(uint8_t*)0x7fff001fed31 = t179;
    *(uint64_t*)0x7fff001fed30 = v3870;

    // 0x141be00c0: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t180;
    *(uint8_t*)0x7fff001fedb6 = t181;
    *(uint8_t*)0x7fff001fedb5 = t182;
    *(uint8_t*)0x7fff001fedb4 = t183;
    *(uint8_t*)0x7fff001fedb3 = t184;
    *(uint8_t*)0x7fff001fedb2 = t185;
    *(uint8_t*)0x7fff001fedb1 = t186;
    *(uint64_t*)0x7fff001fedb0 = v3883;

    // 0x141be00cc: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v3896;

    // 0x141be00d8: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t187;
    *(uint8_t*)0x7fff001fed26 = t188;
    *(uint8_t*)0x7fff001fed25 = t189;
    *(uint8_t*)0x7fff001fed24 = t190;
    *(uint8_t*)0x7fff001fed23 = t191;
    *(uint8_t*)0x7fff001fed22 = t192;
    *(uint8_t*)0x7fff001fed21 = t193;
    *(uint64_t*)0x7fff001fed20 = v3909;

    // 0x141be00e7: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t194;
    *(uint8_t*)0x7fff001fed2e = t195;
    *(uint8_t*)0x7fff001fed2d = t196;
    *(uint8_t*)0x7fff001fed2c = t197;
    *(uint8_t*)0x7fff001fed2b = t198;
    *(uint8_t*)0x7fff001fed2a = t199;
    *(uint8_t*)0x7fff001fed29 = t200;
    *(uint64_t*)0x7fff001fed28 = v3922;

    // 0x141be00f6: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t201;
    *(uint8_t*)0x7fff001fed1e = t202;
    *(uint8_t*)0x7fff001fed1d = t203;
    *(uint8_t*)0x7fff001fed1c = t204;
    *(uint8_t*)0x7fff001fed1b = t205;
    *(uint8_t*)0x7fff001fed1a = t206;
    *(uint8_t*)0x7fff001fed19 = t207;
    *(uint64_t*)0x7fff001fed18 = v3935;

    // 0x141be0105: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t208;
    *(uint8_t*)0x7fff001fed6e = t209;
    *(uint8_t*)0x7fff001fed6d = t210;
    *(uint8_t*)0x7fff001fed6c = t211;
    *(uint8_t*)0x7fff001fed6b = t212;
    *(uint8_t*)0x7fff001fed6a = t213;
    *(uint8_t*)0x7fff001fed69 = t214;
    *(uint64_t*)0x7fff001fed68 = v3948;

    // 0x141be0114: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t215;
    *(uint8_t*)0x7fff001fed0e = t216;
    *(uint8_t*)0x7fff001fed0d = t217;
    *(uint8_t*)0x7fff001fed0c = t218;
    *(uint8_t*)0x7fff001fed0b = t219;
    *(uint8_t*)0x7fff001fed0a = t220;
    *(uint8_t*)0x7fff001fed09 = t221;
    *(uint64_t*)0x7fff001fed08 = v3961;

    // 0x141be0123: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t222;
    *(uint8_t*)0x7fff001fed06 = t223;
    *(uint8_t*)0x7fff001fed05 = t224;
    *(uint8_t*)0x7fff001fed04 = t225;
    *(uint8_t*)0x7fff001fed03 = t226;
    *(uint8_t*)0x7fff001fed02 = t227;
    *(uint8_t*)0x7fff001fed01 = t228;
    *(uint64_t*)0x7fff001fed00 = v3974;

    // 0x141be013b: mov qword ptr [rsi + rax], rdi
    *(uint8_t*)0x7fff001ff04f = t166;
    *(uint8_t*)0x7fff001ff04e = t167;
    *(uint8_t*)0x7fff001ff04d = t168;
    *(uint8_t*)0x7fff001ff04c = t169;
    *(uint8_t*)0x7fff001ff04b = t170;
    *(uint8_t*)0x7fff001ff04a = t171;
    *(uint8_t*)0x7fff001ff049 = t172;
    *(uint64_t*)0x7fff001ff048 = v3857;

    // 0x141be0153: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v4018;

    // 0x141be0161: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4046;

    // 0x141be016a: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x141be017d: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x2bd000;

    // 0x141be0193: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x8a569;

    // 0x141be01b8: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4184;

    // 0x141be01cd: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x2bd000;

    // 0x141be01e3: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x8a569;

    // 0x141be0205: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4309;

    // 0x141be0219: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x2bd000;

    // 0x141be022f: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x8a569;

    // 0x141be0251: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4440;

    // 0x141be0263: cmp edi, eax
    *(bytes<0>*)<sym> = 0x2bd000;

    // 0x141be0279: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x8a569;

    // 0x141be02a8: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4590;

    // 0x141be02ae: cmp esi, eax
    *(bytes<0>*)<sym> = 0x2bd000;

    // 0x141be02c2: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = 0x8a569;

    // 0x141be02e5: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4708;

    // 0x141be03c6: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0xa6;
    *(uint8_t*)0x7fff001fed46 = 0x4;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0x1f;
    *(uint8_t*)0x7fff001fed43 = 0x3;
    *(uint8_t*)0x7fff001fed42 = 0x8b;
    *(uint8_t*)0x7fff001fed41 = 0xbb;
    *(uint64_t*)0x7fff001fed40 = v4965;

    // 0x141be041c: mov qword ptr [rcx + r13], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x5f;
    *(uint64_t*)0x7fff001ff008 = v5053;

    // 0x141be0436: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x84c8abf1ea4363bc;

    // 0x141be044b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5105;

    // 0x141be045e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5122;

    // 0x141be0471: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5139;

    // 0x141be0480: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5154;

    // 0x141be048c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5169;

    // 0x141be0498: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5184;

    // 0x141be04a4: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5199;

    // 0x141be04e3: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5262;

    // 0x141be0555: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xf4;
    *(uint8_t*)0x7fff001fedf6 = 0x87;
    *(uint8_t*)0x7fff001fedf5 = 0xd8;
    *(uint8_t*)0x7fff001fedf4 = 0x22;
    *(uint8_t*)0x7fff001fedf3 = 0x2c;
    *(uint8_t*)0x7fff001fedf2 = 0x35;
    *(uint8_t*)0x7fff001fedf1 = 0x66;
    *(uint64_t*)0x7fff001fedf0 = v5395;

    // 0x141be0570: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0xa7;
    *(uint8_t*)0x7fff001fedee = 0xf0;
    *(uint8_t*)0x7fff001feded = 0x48;
    *(uint8_t*)0x7fff001fedec = 0x1a;
    *(uint8_t*)0x7fff001fedeb = 0x3c;
    *(uint8_t*)0x7fff001fedea = 0xb9;
    *(uint8_t*)0x7fff001fede9 = 0xbe;
    *(uint64_t*)0x7fff001fede8 = v5435;

    // 0x141be0599: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5480;

    // 0x141be05bb: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5355;

    // 0x141be05f3: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x98;
    *(uint8_t*)0x7fff001fed4e = 0x24;
    *(uint8_t*)0x7fff001fed4d = 0xa5;
    *(uint8_t*)0x7fff001fed4c = 0x8b;
    *(uint8_t*)0x7fff001fed4b = 0x7d;
    *(uint8_t*)0x7fff001fed4a = 0x16;
    *(uint8_t*)0x7fff001fed49 = 0x38;
    *(uint64_t*)0x7fff001fed48 = v5595;

    // 0x141be062b: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5659;

    // 0x141be0639: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x1c;
    *(uint8_t*)0x7fff001fedbe = 0x18;
    *(uint8_t*)0x7fff001fedbd = 0xca;
    *(uint8_t*)0x7fff001fedbc = 0x4e;
    *(uint8_t*)0x7fff001fedbb = 0xe2;
    *(uint8_t*)0x7fff001fedba = 0xb5;
    *(uint8_t*)0x7fff001fedb9 = 0x7c;
    *(uint64_t*)0x7fff001fedb8 = v5688;

    // 0x141be071e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5956;

    // 0x141be076e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x542bb5644aef4c4a;

    // 0x141be08d3: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6457;

    // 0x141be091a: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t229;
    *(uint8_t*)0x7fff001fed86 = t230;
    *(uint8_t*)0x7fff001fed85 = t231;
    *(uint8_t*)0x7fff001fed84 = t232;
    *(uint8_t*)0x7fff001fed83 = t233;
    *(uint8_t*)0x7fff001fed82 = t234;
    *(uint8_t*)0x7fff001fed81 = t235;
    *(uint64_t*)0x7fff001fed80 = v6543;

    // 0x141be0944: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6485;

    // 0x141be09a5: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6698;

    // 0x141be09ca: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6644;

    // 0x141be0a1d: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x19;
    *(uint8_t*)0x7fff001fed96 = 0x47;
    *(uint8_t*)0x7fff001fed95 = 0x50;
    *(uint8_t*)0x7fff001fed94 = 0x27;
    *(uint8_t*)0x7fff001fed93 = 0xad;
    *(uint8_t*)0x7fff001fed92 = 0x8b;
    *(uint8_t*)0x7fff001fed91 = 0x64;
    *(uint64_t*)0x7fff001fed90 = v6877;

    // 0x141be0a2b: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = 0x19;
    *(uint8_t*)0x7fff001fee46 = 0x47;
    *(uint8_t*)0x7fff001fee45 = 0x50;
    *(uint8_t*)0x7fff001fee44 = 0x27;
    *(uint8_t*)0x7fff001fee43 = 0xad;
    *(uint8_t*)0x7fff001fee42 = 0x8b;
    *(uint8_t*)0x7fff001fee41 = 0x64;
    *(uint64_t*)0x7fff001fee40 = v6877;

    // 0x141be0a2e: mov qword ptr [rcx + 8], r9
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x60;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x4;
    *(uint64_t*)0x7fff001fee48 = v6819;

    // 0x141be0a4b: mov qword ptr [rcx + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6945;

    // 0x141be0a64: mov qword ptr [rcx + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t236;
    *(uint8_t*)0x7fff001fee96 = t237;
    *(uint8_t*)0x7fff001fee95 = t238;
    *(uint8_t*)0x7fff001fee94 = t239;
    *(uint8_t*)0x7fff001fee93 = t240;
    *(uint8_t*)0x7fff001fee92 = t241;
    *(uint8_t*)0x7fff001fee91 = t242;
    *(uint64_t*)0x7fff001fee90 = v6980;

    // 0x141be0a7d: mov qword ptr [rcx + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t243;
    *(uint8_t*)0x7fff001feece = t244;
    *(uint8_t*)0x7fff001feecd = t245;
    *(uint8_t*)0x7fff001feecc = t246;
    *(uint8_t*)0x7fff001feecb = t247;
    *(uint8_t*)0x7fff001feeca = t248;
    *(uint8_t*)0x7fff001feec9 = t249;
    *(uint64_t*)0x7fff001feec8 = v7015;

    // 0x141be0aa1: mov qword ptr [rcx + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7044;

    // 0x141be0ac4: mov ebx, r8d
    *(bytes<0>*)<sym> = t250;

    // 0x141be0ad1: mov qword ptr [rcx + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t251;
    *(uint8_t*)0x7fff001fef36 = t252;
    *(uint8_t*)0x7fff001fef35 = t253;
    *(uint8_t*)0x7fff001fef34 = t254;
    *(uint8_t*)0x7fff001fef33 = t255;
    *(uint8_t*)0x7fff001fef32 = t256;
    *(uint8_t*)0x7fff001fef31 = t257;
    *(uint64_t*)0x7fff001fef30 = v7090;

    // 0x141be0aed: mov qword ptr [rcx + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t258;
    *(uint8_t*)0x7fff001fef3e = t259;
    *(uint8_t*)0x7fff001fef3d = t260;
    *(uint8_t*)0x7fff001fef3c = t261;
    *(uint8_t*)0x7fff001fef3b = t262;
    *(uint8_t*)0x7fff001fef3a = t263;
    *(uint8_t*)0x7fff001fef39 = t264;
    *(uint64_t*)0x7fff001fef38 = v7125;

    // 0x141be0b09: mov qword ptr [rcx + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t265;
    *(uint8_t*)0x7fff001fef46 = t266;
    *(uint8_t*)0x7fff001fef45 = t267;
    *(uint8_t*)0x7fff001fef44 = t268;
    *(uint8_t*)0x7fff001fef43 = t269;
    *(uint8_t*)0x7fff001fef42 = t270;
    *(uint8_t*)0x7fff001fef41 = t271;
    *(uint64_t*)0x7fff001fef40 = v7154;

    // 0x141be0b6a: mov qword ptr [rcx + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v7272;

    // 0x141be0b89: mov qword ptr [rax + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t272;
    *(uint8_t*)0x7fff001fef96 = t273;
    *(uint8_t*)0x7fff001fef95 = t274;
    *(uint8_t*)0x7fff001fef94 = t275;
    *(uint8_t*)0x7fff001fef93 = t276;
    *(uint8_t*)0x7fff001fef92 = t277;
    *(uint8_t*)0x7fff001fef91 = t278;
    *(uint64_t*)0x7fff001fef90 = v7309;

    // 0x141be0ba8: mov qword ptr [rax + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t279;
    *(uint8_t*)0x7fff001fef9e = t280;
    *(uint8_t*)0x7fff001fef9d = t281;
    *(uint8_t*)0x7fff001fef9c = t282;
    *(uint8_t*)0x7fff001fef9b = t283;
    *(uint8_t*)0x7fff001fef9a = t284;
    *(uint8_t*)0x7fff001fef99 = t285;
    *(uint64_t*)0x7fff001fef98 = v7344;

    // 0x141be0bec: mov qword ptr [r10 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t286;
    *(uint8_t*)0x7fff001fefb6 = t287;
    *(uint8_t*)0x7fff001fefb5 = t288;
    *(uint8_t*)0x7fff001fefb4 = t289;
    *(uint8_t*)0x7fff001fefb3 = t290;
    *(uint8_t*)0x7fff001fefb2 = t291;
    *(uint8_t*)0x7fff001fefb1 = t292;
    *(uint64_t*)0x7fff001fefb0 = v7435;

    // 0x141be0c5a: mov qword ptr [r10 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = 0xf8;
    *(uint8_t*)0x7fff001fefde = 0xbd;
    *(uint8_t*)0x7fff001fefdd = 0x41;
    *(uint8_t*)0x7fff001fefdc = 0xe3;
    *(uint8_t*)0x7fff001fefdb = 0x7;
    *(uint8_t*)0x7fff001fefda = 0xe;
    *(uint8_t*)0x7fff001fefd9 = 0x31;
    *(uint64_t*)0x7fff001fefd8 = v7551;

    // 0x141be0ccc: mov qword ptr [r10 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0x30;
    *(uint8_t*)0x7fff001fefe6 = 0xb1;
    *(uint8_t*)0x7fff001fefe5 = 0x46;
    *(uint8_t*)0x7fff001fefe4 = 0x3;
    *(uint8_t*)0x7fff001fefe3 = 0xc4;
    *(uint8_t*)0x7fff001fefe2 = 0xb4;
    *(uint8_t*)0x7fff001fefe1 = 0x8f;
    *(uint64_t*)0x7fff001fefe0 = v7669;

    // 0x141be0ce9: mov qword ptr [r10 + 0x1a8], r8
    *(uint64_t*)0x7fff001fefe8 = v7702;

    // 0x14045d52b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xd5;
    *(uint64_t*)0x7fff001fee38 = 0x14045d530;

    // 0x14045d538: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xd5;
    *(uint64_t*)0x7fff001feff8 = 0x14045d53c;

    // 0x140015fa2: push rsi
    *(uint8_t*)0x7fff001feff7 = t293;
    *(uint8_t*)0x7fff001feff6 = t294;
    *(uint8_t*)0x7fff001feff5 = t295;
    *(uint8_t*)0x7fff001feff4 = t296;
    *(uint8_t*)0x7fff001feff3 = t297;
    *(uint8_t*)0x7fff001feff2 = t298;
    *(uint8_t*)0x7fff001feff1 = t299;
    *(uint64_t*)0x7fff001feff0 = v7877;

    // 0x140015fa3: push rbx
    *(uint8_t*)0x7fff001fefef = t300;
    *(uint8_t*)0x7fff001fefee = t301;
    *(uint8_t*)0x7fff001fefed = t302;
    *(uint8_t*)0x7fff001fefec = t303;
    *(uint8_t*)0x7fff001fefeb = t304;
    *(uint8_t*)0x7fff001fefea = t305;
    *(uint8_t*)0x7fff001fefe9 = t306;
    *(uint64_t*)0x7fff001fefe8 = v7907;

    // 0x140016019: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x60;
    *(uint64_t*)0x7fff001fefb8 = 0x14001601b;

    // 0xef29dd6cbddc0678: add byte ptr [rax], al
    *(uint8_t*)0x0 = t307;
    *(uint8_t*)0x0 = t307;

    // 0xef29dd6cbddc067a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t308;
    *(uint8_t*)0x0 = t308;

    // 0xef29dd6cbddc067c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t309;
    *(uint8_t*)0x0 = t309;

    // 0xef29dd6cbddc067e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t310;
    *(uint8_t*)0x0 = t310;

    // 0xef29dd6cbddc0680: add byte ptr [rax], al
    *(uint8_t*)0x0 = t311;
    *(uint8_t*)0x0 = t311;

    // 0xef29dd6cbddc0682: add byte ptr [rax], al
    *(uint8_t*)0x0 = t312;
    *(uint8_t*)0x0 = t312;

    // 0xef29dd6cbddc0684: add byte ptr [rax], al
    *(uint8_t*)0x0 = t313;
    *(uint8_t*)0x0 = t313;

    // 0xef29dd6cbddc0686: add byte ptr [rax], al
    *(uint8_t*)0x0 = t314;
    *(uint8_t*)0x0 = t314;

    // 0xef29dd6cbddc0688: add byte ptr [rax], al
    *(uint8_t*)0x0 = t315;
    *(uint8_t*)0x0 = t315;

    // 0xef29dd6cbddc068a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t316;
    *(uint8_t*)0x0 = t316;

    // 0xef29dd6cbddc068c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t317;
    *(uint8_t*)0x0 = t317;

    // 0xef29dd6cbddc068e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t318;
    *(uint8_t*)0x0 = t318;

    // 0xef29dd6cbddc0690: add byte ptr [rax], al
    *(uint8_t*)0x0 = t319;
    *(uint8_t*)0x0 = t319;

    // 0xef29dd6cbddc0692: add byte ptr [rax], al
    *(uint8_t*)0x0 = t320;
    *(uint8_t*)0x0 = t320;

    // 0xef29dd6cbddc0694: add byte ptr [rax], al
    *(uint8_t*)0x0 = t321;
    *(uint8_t*)0x0 = t321;

    // 0xef29dd6cbddc0696: add byte ptr [rax], al
    *(uint8_t*)0x0 = t322;
    *(uint8_t*)0x0 = t322;

    // 0xef29dd6cbddc0698: add byte ptr [rax], al
    *(uint8_t*)0x0 = t323;
    *(uint8_t*)0x0 = t323;

    // 0xef29dd6cbddc069a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t324;
    *(uint8_t*)0x0 = t324;

    // 0xef29dd6cbddc069c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t325;
    *(uint8_t*)0x0 = t325;

    // 0xef29dd6cbddc069e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t326;
    *(uint8_t*)0x0 = t326;

    // 0xef29dd6cbddc06a0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t327;
    *(uint8_t*)0x0 = t327;

    // 0xef29dd6cbddc06a2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t328;
    *(uint8_t*)0x0 = t328;

    // 0xef29dd6cbddc06a4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t329;
    *(uint8_t*)0x0 = t329;

    // 0xef29dd6cbddc06a6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t330;
    *(uint8_t*)0x0 = t330;

    // 0xef29dd6cbddc06a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t331;
    *(uint8_t*)0x0 = t331;

    // 0xef29dd6cbddc06aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t332;
    *(uint8_t*)0x0 = t332;

    // 0xef29dd6cbddc06ac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t333;
    *(uint8_t*)0x0 = t333;

    // 0xef29dd6cbddc06ae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t334;
    *(uint8_t*)0x0 = t334;

    // 0xef29dd6cbddc06b0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t335;
    *(uint8_t*)0x0 = t335;

    // 0xef29dd6cbddc06b2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t336;
    *(uint8_t*)0x0 = t336;

    // 0xef29dd6cbddc06b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t337;
    *(uint8_t*)0x0 = t337;

    // 0xef29dd6cbddc06b6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t338;
    *(uint8_t*)0x0 = t338;

    // 0xef29dd6cbddc06b8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t339;
    *(uint8_t*)0x0 = t339;

    // 0xef29dd6cbddc06ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t340;
    *(uint8_t*)0x0 = t340;

    // 0xef29dd6cbddc06bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t341;
    *(uint8_t*)0x0 = t341;

    // 0xef29dd6cbddc06be: add byte ptr [rax], al
    *(uint8_t*)0x0 = t342;
    *(uint8_t*)0x0 = t342;

    // 0xef29dd6cbddc06c0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t343;
    *(uint8_t*)0x0 = t343;

    // 0xef29dd6cbddc06c2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t344;
    *(uint8_t*)0x0 = t344;

    // 0xef29dd6cbddc06c4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t345;
    *(uint8_t*)0x0 = t345;

    // 0xef29dd6cbddc06c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t346;
    *(uint8_t*)0x0 = t346;

    // 0xef29dd6cbddc06c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t347;
    *(uint8_t*)0x0 = t347;

    // 0xef29dd6cbddc06ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t348;
    *(uint8_t*)0x0 = t348;

    // 0xef29dd6cbddc06cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t349;
    *(uint8_t*)0x0 = t349;
```
