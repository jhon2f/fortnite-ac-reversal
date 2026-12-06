# Devirtualized pseudocode — chain driver_14045e207

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045e207` |
| seed | `0xde998ae68d1914f` |
| insns_emulated | `4000` |
| expected_insns | `969` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe95ddb317feac9a5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 923 |
| raw mem_writes | 6933 |
| stmts after lifting | 7856 |
| constant-only writes before fold | 7148 |
| constant-only writes after fold  | 7148 |
| byte-stores coalesced | 93 |
| stmts killed by DCE | 6574 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0xe95ddb317feab273
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe95ddb317feac9a7
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v3302 ^ v3300)
    t3 = (v3304 * v3300)
    t4 = (v3315 >> 0x3c)
    t5 = (v3324 >> 0x20)
    t6 = (v3326 >> (zext<64>(extract<7:0>(v3317)) & 0x3f))
    t7 = (v3333 ^ v3311)
    t8 = (v3349 ^ v3347)
    t9 = (v3353 * v3347)
   t10 = (v3364 >> 0x3c)
   t11 = (v3373 >> 0x20)
   t12 = (v3375 >> (zext<64>(extract<7:0>(v3366)) & 0x3f))
   t13 = (v3340 * v3300)
   t14 = (v3382 ^ v3360)
   t15 = (v3393 * v3347)
   t16 = (v3400 ^ v3389)
   t17 = (v3413 ^ v3411)
   t18 = (v3426 * v3411)
   t19 = (v3437 >> 0x3c)
   t20 = (v3446 >> 0x20)
   t21 = (v3448 >> (zext<64>(extract<7:0>(v3439)) & 0x3f))
   t22 = (v3462 ^ v3404)
   t23 = (v3455 ^ v3433)
   t24 = (v3471 * v3411)
   t25 = (v3478 ^ v3389)
   t26 = (v3500 ^ v3482)
   t27 = (v3502 | v3464)
   t28 = concat(0x0, ((v3525 == 1) ? 0x1 : 0x0))
   t29 = (v3351 ^ v3529)
   t30 = (v3531 * v3529)
   t31 = (v3542 >> 0x3c)
   t32 = (v3551 >> 0x20)
   t33 = (v3553 >> (zext<64>(extract<7:0>(v3544)) & 0x3f))
   t34 = (v3560 ^ v3538)
   t35 = (v3567 * v3529)
   t36 = (v3574 ^ v3389)
   t37 = concat(0x0, ((v3593 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3599)
   t39 = (v3292 * v3607)
   t40 = (v3640 + v3648)
   t41 = (v5132 ^ v5128)
   t42 = (v5134 * v5128)
   t43 = (v5145 >> 0x3c)
   t44 = (v5154 >> 0x20)
   t45 = (v5156 >> (zext<64>(extract<7:0>(v5147)) & 0x3f))
   t46 = (v5163 ^ v5141)
   t47 = (v5179 ^ v5177)
   t48 = (v5181 * v5177)
   t49 = (v5192 >> 0x3c)
   t50 = (v5201 >> 0x20)
   t51 = (v5203 >> (zext<64>(extract<7:0>(v5194)) & 0x3f))
   t52 = (v5170 * v5128)
   t53 = (v5210 ^ v5188)
   t54 = (v5221 * v5177)
   t55 = (v5217 ^ v5228)
   t56 = (v5241 ^ v5239)
   t57 = (v5243 * v5239)
   t58 = (v5254 >> 0x3c)
   t59 = (v5263 >> 0x20)
   t60 = (v5265 >> (zext<64>(extract<7:0>(v5256)) & 0x3f))
   t61 = (v5279 ^ v5232)
   t62 = (v5272 ^ v5250)
   t63 = (v5288 * v5239)
   t64 = (v5295 ^ v5228)
   t65 = (v5306 ^ v5299)
   t66 = (v5308 | v5281)
   t67 = concat(extract<63:8>(v5357), ((v5362 == 1) ? 0x1 : 0x0))
   t68 = (v5368 ^ v5366)
   t69 = (v5370 * v5366)
   t70 = (v5381 >> 0x3c)
   t71 = (v5390 >> 0x20)
   t72 = (v5392 >> (zext<64>(extract<7:0>(v5383)) & 0x3f))
   t73 = concat(extract<63:8>(v5357), 0x0)
   t74 = (v5399 ^ v5377)
   t75 = (v5413 * v5366)
   t76 = (v5420 ^ v5228)
   t77 = concat(0x0, ((v5446 == 1) ? 0x1 : 0x0))
   t78 = (v5454 ^ v5452)
   t79 = (v5456 * v5452)
   t80 = (v5467 >> 0x3c)
   t81 = (v5476 >> 0x20)
   t82 = (v5478 >> (zext<64>(extract<7:0>(v5469)) & 0x3f))
   t83 = (v5485 ^ v5463)
   t84 = (v5512 * v5452)
   t85 = (v5519 ^ v5228)
   t86 = (v5559 + v5551)
   t87 = (v5995 ^ v5993)
   t88 = (v5997 * v5993)
   t89 = (v6008 >> 0x3c)
   t90 = (v6017 >> 0x20)
   t91 = (v6019 >> (zext<64>(extract<7:0>(v6010)) & 0x3f))
   t92 = (v6026 ^ v6004)
   t93 = (v6043 * v5993)
   t94 = (v6056 ^ v6054)
   t95 = (v6058 * v6054)
   t96 = (v6069 >> 0x3c)
   t97 = (v6078 >> 0x20)
   t98 = (v6080 >> (zext<64>(extract<7:0>(v6071)) & 0x3f))
   t99 = (v6087 ^ v6065)
  t100 = (v6094 * v6054)
  t101 = (v6101 ^ v6050)
  t102 = (v6127 ^ v6120)
  t103 = concat(0x0, ((v6141 == 1) ? 0x1 : 0x0))
  t104 = (v6147 ^ v6145)
  t105 = (v6149 * v6145)
  t106 = (v6160 >> 0x3c)
  t107 = (v6169 >> 0x20)
  t108 = (v6171 >> (zext<64>(extract<7:0>(v6162)) & 0x3f))
  t109 = (v6178 ^ v6156)
  t110 = (v6202 * v6145)
  t111 = (v6209 ^ v6050)
  t112 = (v6222 ^ v6220)
  t113 = (v6224 * v6220)
  t114 = (v6235 >> 0x3c)
  t115 = (v6231 >> 0x20)
  t116 = (v6246 >> (zext<64>(extract<7:0>(v6239)) & 0x3f))
  t117 = (v6260 ^ v6213)
  t118 = (v6253 ^ v6237)
  t119 = (v6280 * v6220)
  t120 = (v6287 ^ v6050)
  t121 = (v6298 ^ v6291)
  t122 = (v6136 | v6262)
  t123 = (v6318 | v6300)
  t124 = concat(0x0, ((v6337 == 0) ? 0x1 : 0x0))
  t125 = (v6365 ^ v6363)
  t126 = (v6367 * v6363)
  t127 = (v6378 >> 0x3c)
  t128 = (v6387 >> 0x20)
  t129 = (v6389 >> (zext<64>(extract<7:0>(v6380)) & 0x3f))
  t130 = (v6396 ^ v6374)
  t131 = (v6423 * v6363)
  t132 = (v6430 ^ v3389)
  t133 = (v6499 + v6491)
  t134 = (v6537 - v6539)
  t135 = (v6572 - v6553)
  t136 = (v6913 * v2805)
  t137 = (v6919 - v6921)
  t138 = (v6915 - v6921)
  t139 = (v7006 | v6262)
  t140 = concat(0x0, ((v7013 == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v7056)
  t142 = (v7057 | v3087)
  t143 = (v7078 * v7071)
  t144 = (v7086 + v6906)
  t145 = (v7237 * v7239)
  t146 = (v7239 - v7245)
  t147 = (v7241 - v7245)
  t148 = (v7308 - v7306)
  t149 = (v7318 + v7310)
  t150 = (v7382 + v6434)
  t151 = (v7420 + v7412)
  t152 = extract<63:56>(v2048)
  t153 = extract<55:48>(v2048)
  t154 = extract<47:40>(v2048)
  t155 = extract<39:32>(v2048)
  t156 = extract<31:24>(v2048)
  t157 = extract<23:16>(v2048)
  t158 = extract<15:8>(v2048)
  t159 = extract<63:56>(v2050)
  t160 = extract<55:48>(v2050)
  t161 = extract<47:40>(v2050)
  t162 = extract<39:32>(v2050)
  t163 = extract<31:24>(v2050)
  t164 = extract<23:16>(v2050)
  t165 = extract<15:8>(v2050)
  t166 = extract<63:56>(v2054)
  t167 = extract<55:48>(v2054)
  t168 = extract<47:40>(v2054)
  t169 = extract<39:32>(v2054)
  t170 = extract<31:24>(v2054)
  t171 = extract<23:16>(v2054)
  t172 = extract<15:8>(v2054)
  t173 = extract<63:56>(v2058)
  t174 = extract<55:48>(v2058)
  t175 = extract<47:40>(v2058)
  t176 = extract<39:32>(v2058)
  t177 = extract<31:24>(v2058)
  t178 = extract<23:16>(v2058)
  t179 = extract<15:8>(v2058)
  t180 = extract<63:56>(v2056)
  t181 = extract<55:48>(v2056)
  t182 = extract<47:40>(v2056)
  t183 = extract<39:32>(v2056)
  t184 = extract<31:24>(v2056)
  t185 = extract<23:16>(v2056)
  t186 = extract<15:8>(v2056)
  t187 = extract<63:56>(v2051)
  t188 = extract<55:48>(v2051)
  t189 = extract<47:40>(v2051)
  t190 = extract<39:32>(v2051)
  t191 = extract<31:24>(v2051)
  t192 = extract<23:16>(v2051)
  t193 = extract<15:8>(v2051)
  t194 = extract<63:56>(v2053)
  t195 = extract<55:48>(v2053)
  t196 = extract<47:40>(v2053)
  t197 = extract<39:32>(v2053)
  t198 = extract<31:24>(v2053)
  t199 = extract<23:16>(v2053)
  t200 = extract<15:8>(v2053)
  t201 = extract<63:56>(v2055)
  t202 = extract<55:48>(v2055)
  t203 = extract<47:40>(v2055)
  t204 = extract<39:32>(v2055)
  t205 = extract<31:24>(v2055)
  t206 = extract<23:16>(v2055)
  t207 = extract<15:8>(v2055)
  t208 = extract<63:56>(v2057)
  t209 = extract<55:48>(v2057)
  t210 = extract<47:40>(v2057)
  t211 = extract<39:32>(v2057)
  t212 = extract<31:24>(v2057)
  t213 = extract<23:16>(v2057)
  t214 = extract<15:8>(v2057)
  t215 = extract<63:56>(v2403)
  t216 = extract<55:48>(v2403)
  t217 = extract<47:40>(v2403)
  t218 = extract<39:32>(v2403)
  t219 = extract<31:24>(v2403)
  t220 = extract<23:16>(v2403)
  t221 = extract<15:8>(v2403)
  t222 = extract<63:56>(v2059)
  t223 = extract<55:48>(v2059)
  t224 = extract<47:40>(v2059)
  t225 = extract<39:32>(v2059)
  t226 = extract<31:24>(v2059)
  t227 = extract<23:16>(v2059)
  t228 = extract<15:8>(v2059)
  t229 = extract<63:56>(v2049)
  t230 = extract<55:48>(v2049)
  t231 = extract<47:40>(v2049)
  t232 = extract<39:32>(v2049)
  t233 = extract<31:24>(v2049)
  t234 = extract<23:16>(v2049)
  t235 = extract<15:8>(v2049)
  t236 = extract<63:56>(v2805)
  t237 = extract<55:48>(v2805)
  t238 = extract<47:40>(v2805)
  t239 = extract<39:32>(v2805)
  t240 = extract<31:24>(v2805)
  t241 = extract<23:16>(v2805)
  t242 = extract<15:8>(v2805)
  t243 = extract<63:56>(v2963)
  t244 = extract<55:48>(v2963)
  t245 = extract<47:40>(v2963)
  t246 = extract<39:32>(v2963)
  t247 = extract<31:24>(v2963)
  t248 = extract<23:16>(v2963)
  t249 = extract<15:8>(v2963)
  t250 = extract<63:56>(v2992)
  t251 = extract<55:48>(v2992)
  t252 = extract<47:40>(v2992)
  t253 = extract<39:32>(v2992)
  t254 = extract<31:24>(v2992)
  t255 = extract<23:16>(v2992)
  t256 = extract<15:8>(v2992)
  t257 = extract<63:56>(v3031)
  t258 = extract<55:48>(v3031)
  t259 = extract<47:40>(v3031)
  t260 = extract<39:32>(v3031)
  t261 = extract<31:24>(v3031)
  t262 = extract<23:16>(v3031)
  t263 = extract<15:8>(v3031)
  t264 = extract<63:56>(v3044)
  t265 = extract<55:48>(v3044)
  t266 = extract<47:40>(v3044)
  t267 = extract<39:32>(v3044)
  t268 = extract<31:24>(v3044)
  t269 = extract<23:16>(v3044)
  t270 = extract<15:8>(v3044)
  t271 = extract<63:56>(v3173)
  t272 = extract<55:48>(v3173)
  t273 = extract<47:40>(v3173)
  t274 = extract<39:32>(v3173)
  t275 = extract<31:24>(v3173)
  t276 = extract<23:16>(v3173)
  t277 = extract<15:8>(v3173)
  t278 = extract<63:56>(v3389)
  t279 = extract<55:48>(v3389)
  t280 = extract<47:40>(v3389)
  t281 = extract<39:32>(v3389)
  t282 = extract<31:24>(v3389)
  t283 = extract<23:16>(v3389)
  t284 = extract<15:8>(v3389)
  t285 = (v3578 - v3585)
  t286 = (extract<31:0>(v3597) & extract<31:0>(v3527))
  t287 = extract<63:56>(v3600)
  t288 = extract<55:48>(v3600)
  t289 = extract<47:40>(v3600)
  t290 = extract<39:32>(v3600)
  t291 = extract<31:24>(v3599)
  t292 = extract<23:16>(v3599)
  t293 = extract<15:8>(v3599)
  t294 = (v5424 - v5431)
  t295 = extract<63:56>(v5523)
  t296 = extract<55:48>(v5523)
  t297 = extract<47:40>(v5523)
  t298 = extract<39:32>(v5523)
  t299 = extract<31:24>(v5523)
  t300 = extract<23:16>(v5523)
  t301 = extract<15:8>(v5523)
  t302 = extract<63:56>(v6262)
  t303 = extract<55:48>(v6262)
  t304 = extract<47:40>(v6262)
  t305 = extract<39:32>(v6262)
  t306 = extract<31:24>(v6262)
  t307 = extract<23:16>(v6262)
  t308 = extract<15:8>(v6262)
  t309 = extract<63:56>(v6300)
  t310 = extract<55:48>(v6300)
  t311 = extract<47:40>(v6300)
  t312 = extract<39:32>(v6300)
  t313 = extract<31:24>(v6300)
  t314 = extract<23:16>(v6300)
  t315 = extract<15:8>(v6300)
  t316 = extract<63:56>(v6553)
  t317 = extract<55:48>(v6553)
  t318 = extract<47:40>(v6553)
  t319 = extract<39:32>(v6553)
  t320 = extract<31:24>(v6553)
  t321 = extract<23:16>(v6553)
  t322 = extract<15:8>(v6553)
  t323 = extract<63:56>(v6991)
  t324 = extract<55:48>(v6991)
  t325 = extract<47:40>(v6991)
  t326 = extract<39:32>(v6991)
  t327 = extract<31:24>(v6991)
  t328 = extract<23:16>(v6991)
  t329 = extract<15:8>(v6991)
  t330 = (extract<31:0>(v6143) & extract<31:0>(v7054))
  t331 = extract<63:56>(v7090)
  t332 = extract<55:48>(v7090)
  t333 = extract<47:40>(v7090)
  t334 = extract<39:32>(v7090)
  t335 = extract<31:24>(v7090)
  t336 = extract<23:16>(v7090)
  t337 = extract<15:8>(v7090)
  t338 = extract<63:56>(v7287)
  t339 = extract<55:48>(v7287)
  t340 = extract<47:40>(v7287)
  t341 = extract<39:32>(v7287)
  t342 = extract<31:24>(v7287)
  t343 = extract<23:16>(v7287)
  t344 = extract<15:8>(v7287)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14009b9fa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14273997b: mov rbp, rsp
    rbp = v2770;

    // 0x142739985: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142739990: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142739999: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1427399c2: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x1427399dd: mov r10, rdi
    r10 = v2867;

    // 0x1427399f1: setb bl
    rbx = t1;

    // 0x1427399fb: mov rcx, rdx
    rcx = v2894;

    // 0x142739a01: mov rdi, rcx
    rdi = v2898;

    // 0x142739a1d: or bl, r13b
    rbx = t1;

    // 0x142739a27: imul r8, rdi
    r8 = v2918;

    // 0x142739a2b: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x142739a3a: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x142739a46: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x142739a52: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142739a5e: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x142739a6d: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x142739ab7: mov rax, rdi
    rax = v3117;

    // 0x142739acb: mov rdi, r15
    rdi = v2848;

    // 0x142739ae5: mov rbx, qword ptr [rsi + rdx]
    rbx = v2992;

    // 0x142739b1b: add rax, rdx
    rax = v3177;

    // 0x142739b63: mov r9, rbx
    r9 = v3173;

    // 0x142739b66: xor r9, r8
    r9 = t2;

    // 0x142739b69: imul r9, r8
    r9 = t3;

    // 0x142739b6d: mov rcx, r9
    rcx = v3311;

    // 0x142739b70: shr rcx, 0x3c
    rcx = t4;

    // 0x142739b74: mov r14, r9
    r14 = v3311;

    // 0x142739b77: shr r14, 0x20
    r14 = t5;

    // 0x142739b7b: shr r14, cl
    r14 = t6;

    // 0x142739b7e: xor r14, r9
    r14 = t7;

    // 0x142739b8b: mov r11, rbx
    r11 = v3173;

    // 0x142739b8e: mov rax, rbx
    rax = v3173;

    // 0x142739b91: xor r11, r10
    r11 = t8;

    // 0x142739b94: imul r11, r10
    r11 = t9;

    // 0x142739b98: mov rcx, r11
    rcx = v3360;

    // 0x142739b9b: shr rcx, 0x3c
    rcx = t10;

    // 0x142739b9f: mov r9, r11
    r9 = v3360;

    // 0x142739ba2: shr r9, 0x20
    r9 = t11;

    // 0x142739ba6: shr r9, cl
    r9 = t12;

    // 0x142739ba9: imul r14, r8
    r14 = t13;

    // 0x142739bad: xor r9, r11
    r9 = t14;

    // 0x142739bb0: imul r9, r10
    r9 = t15;

    // 0x142739bb4: xor r9, r14
    r9 = t16;

    // 0x142739bc1: mov r10, rbx
    r10 = v3173;

    // 0x142739bc8: xor r10, r8
    r10 = t17;

    // 0x142739bcb: imul r10, r8
    r10 = t18;

    // 0x142739bcf: mov rcx, r10
    rcx = v3433;

    // 0x142739bd2: shr rcx, 0x3c
    rcx = t19;

    // 0x142739bd6: mov r11, r10
    r11 = v3433;

    // 0x142739bd9: shr r11, 0x20
    r11 = t20;

    // 0x142739bdd: shr r11, cl
    r11 = t21;

    // 0x142739bea: xor rcx, r9
    rcx = t22;

    // 0x142739bed: xor r11, r10
    r11 = t23;

    // 0x142739bf0: imul r11, r8
    r11 = t24;

    // 0x142739bf4: xor r11, r14
    r11 = t25;

    // 0x142739c08: xor r8, r11
    r8 = t26;

    // 0x142739c11: or r8, rcx
    r8 = t27;

    // 0x142739c14: sete bl
    rbx = t28;

    // 0x142739c21: xor rax, r8
    rax = t29;

    // 0x142739c24: imul rax, r8
    rax = t30;

    // 0x142739c28: mov rcx, rax
    rcx = v3538;

    // 0x142739c2b: shr rcx, 0x3c
    rcx = t31;

    // 0x142739c2f: mov r10, rax
    r10 = v3538;

    // 0x142739c32: shr r10, 0x20
    r10 = t32;

    // 0x142739c36: shr r10, cl
    r10 = t33;

    // 0x142739c39: xor r10, rax
    r10 = t34;

    // 0x142739c3c: imul r10, r8
    r10 = t35;

    // 0x142739c40: xor r10, r14
    r10 = t36;

    // 0x142739c55: sete cl
    rcx = t37;

    // 0x142739c58: and ecx, ebx
    rcx = t38;

    // 0x142739c5a: mov r8, rcx
    r8 = v3600;

    // 0x142739c61: mov rax, qword ptr [rbp - 8]
    rax = v3226;

    // 0x142739c68: sub rsi, rdx
    rsi = v3622;

    // 0x142739c78: imul rdi, r8
    rdi = t39;

    // 0x142739c7c: add rcx, rdi
    rcx = t40;

    // 0x142739c82: add rax, rdx
    rax = v3660;

    // 0x142739c8a: add rax, rcx
    rax = v3668;

    // 0x142739c96: mov r13, qword ptr [rbp - 0x48]
    r13 = v3018;

    // 0x142739c9a: mov r11, r13
    r11 = v3701;

    // 0x142739ca0: mov rbx, r13
    rbx = v3701;

    // 0x142739cb1: mov r10, r9
    r10 = v3728;

    // 0x142739cbf: add r10, r8
    r10 = v3741;

    // 0x142739cc9: mov rdx, rdi
    rdx = v3753;

    // 0x142739cd0: add rdx, r10
    rdx = v3745;

    // 0x142739d22: mov r12, r13
    r12 = v3701;

    // 0x142739d4a: mov r9, rcx
    r9 = v3783;

    // 0x142739df3: mov r11, rcx
    r11 = v4253;

    // 0x142739df6: mov rax, r13
    rax = v3701;

    // 0x142739e18: mov r15, r13
    r15 = v3701;

    // 0x142739e29: add rax, rcx
    rax = v4273;

    // 0x142739e56: mov rdx, rax
    rdx = v4294;

    // 0x142739e61: mov r8, rax
    r8 = v4294;

    // 0x142739e98: mov rdi, rax
    rdi = v4294;

    // 0x142739f03: mov r13, qword ptr [rbp - 0x18]
    r13 = v2867;

    // 0x142739f15: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2818;

    // 0x142739f23: sub rcx, rax
    rcx = v4695;

    // 0x142739f33: add rax, r11
    rax = v4260;

    // 0x142739f3b: add rdx, rax
    rdx = v4721;

    // 0x142739f4c: mov r14, qword ptr [rbp - 0x60]
    r14 = v2926;

    // 0x142739f50: mov rdx, r14
    rdx = v4754;

    // 0x142739f5a: mov rcx, rdx
    rcx = v4765;

    // 0x142739f61: mov rsi, rdx
    rsi = v4765;

    // 0x142739f6e: mov r9, rsi
    r9 = v4794;

    // 0x142739f7b: mov rdi, r14
    rdi = v4754;

    // 0x142739f85: mov rcx, rdi
    rcx = v4814;

    // 0x142739f8c: mov rdx, rdi
    rdx = v4814;

    // 0x142739fab: mov rsi, r14
    rsi = v4754;

    // 0x142739fb5: mov rcx, rsi
    rcx = v4869;

    // 0x142739fbc: mov r8, rsi
    r8 = v4869;

    // 0x142739fc3: shr r8, cl
    r8 = v4884;

    // 0x142739fe7: mov rsi, r14
    rsi = v4754;

    // 0x142739ff1: mov rcx, rsi
    rcx = v4936;

    // 0x142739ff8: mov r8, rsi
    r8 = v4936;

    // 0x14273a043: mov r8, r14
    r8 = v4754;

    // 0x14273a04d: mov rcx, r8
    rcx = v5047;

    // 0x14273a054: mov r9, r8
    r9 = v5047;

    // 0x14273a07f: mov r12, rcx
    r12 = v5108;

    // 0x14273a093: mov r11, qword ptr [rbp - 0x28]
    r11 = v2963;

    // 0x14273a097: mov rdx, r11
    rdx = v5130;

    // 0x14273a09a: xor rdx, rdi
    rdx = t41;

    // 0x14273a09d: imul rdx, rdi
    rdx = t42;

    // 0x14273a0a1: mov rcx, rdx
    rcx = v5141;

    // 0x14273a0a4: shr rcx, 0x3c
    rcx = t43;

    // 0x14273a0a8: mov rsi, rdx
    rsi = v5141;

    // 0x14273a0ab: shr rsi, 0x20
    rsi = t44;

    // 0x14273a0af: shr rsi, cl
    rsi = t45;

    // 0x14273a0b2: xor rsi, rdx
    rsi = t46;

    // 0x14273a0bf: mov r9, r11
    r9 = v5130;

    // 0x14273a0c2: xor r9, r8
    r9 = t47;

    // 0x14273a0c5: imul r9, r8
    r9 = t48;

    // 0x14273a0c9: mov rcx, r9
    rcx = v5188;

    // 0x14273a0cc: shr rcx, 0x3c
    rcx = t49;

    // 0x14273a0d0: mov rdx, r9
    rdx = v5188;

    // 0x14273a0d3: shr rdx, 0x20
    rdx = t50;

    // 0x14273a0d7: shr rdx, cl
    rdx = t51;

    // 0x14273a0da: imul rsi, rdi
    rsi = t52;

    // 0x14273a0de: xor rdx, r9
    rdx = t53;

    // 0x14273a0e1: imul rdx, r8
    rdx = t54;

    // 0x14273a0e5: xor rsi, rdx
    rsi = t55;

    // 0x14273a0f2: mov r8, r11
    r8 = v5130;

    // 0x14273a0f5: xor r8, rdi
    r8 = t56;

    // 0x14273a0f8: imul r8, rdi
    r8 = t57;

    // 0x14273a0fc: mov rcx, r8
    rcx = v5250;

    // 0x14273a0ff: shr rcx, 0x3c
    rcx = t58;

    // 0x14273a103: mov r9, r8
    r9 = v5250;

    // 0x14273a106: shr r9, 0x20
    r9 = t59;

    // 0x14273a10a: shr r9, cl
    r9 = t60;

    // 0x14273a117: xor rcx, rsi
    rcx = t61;

    // 0x14273a11a: xor r9, r8
    r9 = t62;

    // 0x14273a11d: imul r9, rdi
    r9 = t63;

    // 0x14273a121: xor r9, rdx
    r9 = t64;

    // 0x14273a12e: xor rdi, r9
    rdi = t65;

    // 0x14273a135: mov r12, r13
    r12 = v4670;

    // 0x14273a148: sub rsi, rax
    rsi = v5330;

    // 0x14273a157: or rdi, rcx
    rdi = t66;

    // 0x14273a15a: sete dil
    rdi = t67;

    // 0x14273a168: mov r9, r11
    r9 = v5130;

    // 0x14273a16b: xor r9, r8
    r9 = t68;

    // 0x14273a16e: imul r9, r8
    r9 = t69;

    // 0x14273a172: mov rcx, r9
    rcx = v5377;

    // 0x14273a175: shr rcx, 0x3c
    rcx = t70;

    // 0x14273a179: mov r10, r9
    r10 = v5377;

    // 0x14273a17c: shr r10, 0x20
    r10 = t71;

    // 0x14273a180: shr r10, cl
    r10 = t72;

    // 0x14273a183: and dil, r12b
    rdi = t73;

    // 0x14273a186: xor r10, r9
    r10 = t74;

    // 0x14273a189: imul r10, r8
    r10 = t75;

    // 0x14273a18d: xor r10, rdx
    r10 = t76;

    // 0x14273a1a0: sete r8b
    r8 = t77;

    // 0x14273a1a4: mov r10, r8
    r10 = v5448;

    // 0x14273a1b1: mov r9, r11
    r9 = v5130;

    // 0x14273a1b4: xor r9, r8
    r9 = t78;

    // 0x14273a1b7: imul r9, r8
    r9 = t79;

    // 0x14273a1bb: mov rcx, r9
    rcx = v5463;

    // 0x14273a1be: shr rcx, 0x3c
    rcx = t80;

    // 0x14273a1c2: mov r12, r9
    r12 = v5463;

    // 0x14273a1c5: shr r12, 0x20
    r12 = t81;

    // 0x14273a1c9: shr r12, cl
    r12 = t82;

    // 0x14273a1d7: xor r12, r9
    r12 = t83;

    // 0x14273a1da: imul r12, r8
    r12 = t84;

    // 0x14273a1de: xor r12, rdx
    r12 = t85;

    // 0x14273a1e8: add rsi, rax
    rsi = v5315;

    // 0x14273a1eb: mov rax, r12
    rax = v5523;

    // 0x14273a1ee: sub rax, rsi
    rax = v5549;

    // 0x14273a1fb: add r13, rax
    r13 = t86;

    // 0x14273a202: add r13, rsi
    r13 = v5541;

    // 0x14273a20f: mov rdi, r15
    rdi = v4286;

    // 0x14273a212: xor rdi, rsi
    rdi = v5581;

    // 0x14273a219: mov rcx, rdi
    rcx = v5592;

    // 0x14273a220: mov rdx, rdi
    rdx = v5592;

    // 0x14273a234: mov r9, r15
    r9 = v4286;

    // 0x14273a237: xor r9, r8
    r9 = v5621;

    // 0x14273a23e: mov rcx, r9
    rcx = v5632;

    // 0x14273a245: mov rax, r9
    rax = v5632;

    // 0x14273a277: mov rsi, r15
    rsi = v4286;

    // 0x14273a27a: xor rsi, rdx
    rsi = v5699;

    // 0x14273a281: mov rcx, rsi
    rcx = v5710;

    // 0x14273a288: mov r8, rsi
    r8 = v5710;

    // 0x14273a2ab: mov r10, qword ptr [rbp - 0x30]
    r10 = v2846;

    // 0x14273a2bc: sub rsi, r13
    rsi = v5777;

    // 0x14273a2da: mov r8, r15
    r8 = v4286;

    // 0x14273a2dd: xor r8, rdi
    r8 = v5813;

    // 0x14273a2e4: mov rcx, r8
    rcx = v5824;

    // 0x14273a2eb: mov r9, r8
    r9 = v5824;

    // 0x14273a320: mov r8, r15
    r8 = v4286;

    // 0x14273a323: xor r8, rdi
    r8 = v5897;

    // 0x14273a32a: mov rcx, r8
    rcx = v5908;

    // 0x14273a331: mov rbx, r8
    rbx = v5908;

    // 0x14273a34f: mov rdi, rbx
    rdi = v5957;

    // 0x14273a352: sub rdi, r13
    rdi = v5975;

    // 0x14273a355: sub rdi, rsi
    rdi = v5977;

    // 0x14273a362: mov r9, r11
    r9 = v5130;

    // 0x14273a365: xor r9, r8
    r9 = t87;

    // 0x14273a368: imul r9, r8
    r9 = t88;

    // 0x14273a36c: mov rcx, r9
    rcx = v6004;

    // 0x14273a36f: shr rcx, 0x3c
    rcx = t89;

    // 0x14273a373: mov rax, r9
    rax = v6004;

    // 0x14273a376: shr rax, 0x20
    rax = t90;

    // 0x14273a37a: shr rax, cl
    rax = t91;

    // 0x14273a38a: xor rax, r9
    rax = t92;

    // 0x14273a38d: imul rax, r8
    rax = t93;

    // 0x14273a39b: mov r8, r11
    r8 = v5130;

    // 0x14273a39e: xor r8, rdi
    r8 = t94;

    // 0x14273a3a1: imul r8, rdi
    r8 = t95;

    // 0x14273a3a5: mov rcx, r8
    rcx = v6065;

    // 0x14273a3a8: shr rcx, 0x3c
    rcx = t96;

    // 0x14273a3ac: mov r9, r8
    r9 = v6065;

    // 0x14273a3af: shr r9, 0x20
    r9 = t97;

    // 0x14273a3b3: shr r9, cl
    r9 = t98;

    // 0x14273a3b6: xor r9, r8
    r9 = t99;

    // 0x14273a3b9: imul r9, rdi
    r9 = t100;

    // 0x14273a3c8: xor r9, rax
    r9 = t101;

    // 0x14273a3d8: xor rdi, r9
    rdi = t102;

    // 0x14273a3db: sete r12b
    r12 = t103;

    // 0x14273a3e9: mov r10, r11
    r10 = v5130;

    // 0x14273a3ec: xor r10, r9
    r10 = t104;

    // 0x14273a3ef: imul r10, r9
    r10 = t105;

    // 0x14273a3f3: mov rcx, r10
    rcx = v6156;

    // 0x14273a3f6: shr rcx, 0x3c
    rcx = t106;

    // 0x14273a3fa: mov r8, r10
    r8 = v6156;

    // 0x14273a3fd: shr r8, 0x20
    r8 = t107;

    // 0x14273a401: shr r8, cl
    r8 = t108;

    // 0x14273a40e: mov r15, qword ptr [rbp - 8]
    r15 = v3680;

    // 0x14273a412: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4733;

    // 0x14273a41a: xor r8, r10
    r8 = t109;

    // 0x14273a41d: imul r8, r9
    r8 = t110;

    // 0x14273a421: xor r8, rax
    r8 = t111;

    // 0x14273a42e: mov r10, r11
    r10 = v5130;

    // 0x14273a431: xor r10, r9
    r10 = t112;

    // 0x14273a434: imul r10, r9
    r10 = t113;

    // 0x14273a438: mov rcx, r10
    rcx = v6231;

    // 0x14273a43b: mov r11, r10
    r11 = v6231;

    // 0x14273a43e: shr rcx, 0x3c
    rcx = t114;

    // 0x14273a442: shr r10, 0x20
    r10 = t115;

    // 0x14273a446: shr r10, cl
    r10 = t116;

    // 0x14273a453: xor rcx, r8
    rcx = t117;

    // 0x14273a45a: xor r10, r11
    r10 = t118;

    // 0x14273a45d: imul r10, r9
    r10 = t119;

    // 0x14273a461: xor r10, rax
    r10 = t120;

    // 0x14273a46e: xor r8, r10
    r8 = t121;

    // 0x14273a475: or rdi, rcx
    rdi = t122;

    // 0x14273a47a: or rdi, r8
    rdi = t123;

    // 0x14273a47d: setne al
    rax = t124;

    // 0x14273a480: mov r9, qword ptr [rbp - 0x38]
    r9 = v3117;

    // 0x14273a487: mov r11, rax
    r11 = v6343;

    // 0x14273a498: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3173;

    // 0x14273a49c: xor rdi, rax
    rdi = t125;

    // 0x14273a49f: imul rdi, rax
    rdi = t126;

    // 0x14273a4a3: mov rcx, rdi
    rcx = v6374;

    // 0x14273a4a6: shr rcx, 0x3c
    rcx = t127;

    // 0x14273a4aa: mov r15, rdi
    r15 = v6374;

    // 0x14273a4ad: shr r15, 0x20
    r15 = t128;

    // 0x14273a4b1: shr r15, cl
    r15 = t129;

    // 0x14273a4b4: mov r8, qword ptr [rbp - 0x40]
    r8 = v3600;

    // 0x14273a4bf: xor r15, rdi
    r15 = t130;

    // 0x14273a4c2: imul r15, rax
    r15 = t131;

    // 0x14273a4c6: xor r15, qword ptr [rbp - 0xc0]
    r15 = t132;

    // 0x14273a4d1: add r10, r13
    r10 = v5573;

    // 0x14273a4d4: mov rax, r15
    rax = v6434;

    // 0x14273a4d7: sub rax, r13
    rax = v6451;

    // 0x14273a4da: sub rax, rsi
    rax = v6453;

    // 0x14273a4dd: sub rax, rdx
    rax = v6461;

    // 0x14273a4ea: sub rcx, r10
    rcx = v6477;

    // 0x14273a4f1: sub rax, rcx
    rax = v6469;

    // 0x14273a4fe: add rdx, rax
    rdx = t133;

    // 0x14273a501: add r10, qword ptr [rbp - 0x88]
    r10 = v2792;

    // 0x14273a508: add r10, rcx
    r10 = v6509;

    // 0x14273a50f: add r10, rdx
    r10 = v6517;

    // 0x14273a512: mov rax, qword ptr [rbp - 0x10]
    rax = v2992;

    // 0x14273a516: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3031;

    // 0x14273a51d: sub rax, rcx
    rax = t134;

    // 0x14273a525: add rax, rcx
    rax = v6539;

    // 0x14273a52c: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2805;

    // 0x14273a530: sub rbx, rax
    rbx = t135;

    // 0x14273a533: mov r13, qword ptr [rbp - 0x18]
    r13 = v5494;

    // 0x14273a537: or r13, qword ptr [rbp - 0x50]
    r13 = v5787;

    // 0x14273a53b: or r13, r14
    r13 = v5939;

    // 0x14273a548: mov r8, qword ptr [rbp - 0x60]
    r8 = v2926;

    // 0x14273a576: mov rcx, r8
    rcx = v6604;

    // 0x14273a583: mov rax, r8
    rax = v6604;

    // 0x14273a5b5: mov rdx, r8
    rdx = v6604;

    // 0x14273a5bc: mov r11, r8
    r11 = v6604;

    // 0x14273a610: imul rcx, qword ptr [rbp - 0x78]
    rcx = t136;

    // 0x14273a615: mov rdx, rax
    rdx = v6906;

    // 0x14273a618: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6553;

    // 0x14273a61c: sub rdx, rsi
    rdx = t137;

    // 0x14273a61f: sub rcx, rsi
    rcx = t138;

    // 0x14273a622: add rsi, rbx
    rsi = v6921;

    // 0x14273a625: sub rdx, rbx
    rdx = v6923;

    // 0x14273a628: sub rcx, rbx
    rcx = v6931;

    // 0x14273a62b: mov r9, qword ptr [rbp - 8]
    r9 = v6343;

    // 0x14273a633: add rsi, rdx
    rsi = v6939;

    // 0x14273a636: sub rcx, rdx
    rcx = v6955;

    // 0x14273a639: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6405;

    // 0x14273a641: add rcx, rsi
    rcx = v6969;

    // 0x14273a646: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6300;

    // 0x14273a64a: or rdx, qword ptr [rbp - 0x28]
    rdx = t139;

    // 0x14273a664: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2673;

    // 0x14273a672: sete dil
    rdi = t140;

    // 0x14273a676: and r12d, edi
    r12 = t141;

    // 0x14273a679: or r12, qword ptr [rbp - 0xd8]
    r12 = t142;

    // 0x14273a680: or r12, rbx
    r12 = v7064;

    // 0x14273a686: imul r8, r12
    r8 = t143;

    // 0x14273a68a: add r8, rax
    r8 = t144;

    // 0x14273a691: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4651;

    // 0x14273a698: mov r12, qword ptr [rbp - 0x68]
    r12 = v5340;

    // 0x14273a6a0: add rcx, qword ptr [rbp - 0xb0]
    rcx = v4260;

    // 0x14273a6b5: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3018;

    // 0x14273a6c3: mov r8, rcx
    r8 = v7117;

    // 0x14273a6c6: sub rax, r13
    rax = v7148;

    // 0x14273a6d6: add r8, r13
    r8 = v7156;

    // 0x14273a6d9: mov rax, rdi
    rax = v7136;

    // 0x14273a6dc: sub rax, r13
    rax = v7184;

    // 0x14273a6e3: add r8, rcx
    r8 = v7176;

    // 0x14273a6e6: sub rax, rcx
    rax = v7186;

    // 0x14273a6ed: add rax, r8
    rax = v7198;

    // 0x14273a701: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3173;

    // 0x14273a705: imul rax, rcx
    rax = t145;

    // 0x14273a709: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3044;

    // 0x14273a710: sub rcx, rdi
    rcx = t146;

    // 0x14273a717: sub rax, rdi
    rax = t147;

    // 0x14273a71a: add rdi, rcx
    rdi = v7245;

    // 0x14273a71d: sub rax, rcx
    rax = v7259;

    // 0x14273a724: add rax, rdi
    rax = v7267;

    // 0x14273a72e: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4992;

    // 0x14273a735: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5523;

    // 0x14273a73c: sub rcx, r11
    rcx = t148;

    // 0x14273a749: add rax, rcx
    rax = t149;

    // 0x14273a74c: mov r13, qword ptr [rbp - 0x18]
    r13 = v5494;

    // 0x14273a754: lea rdi, [r11 + rax]
    rdi = v7306;

    // 0x14273a75b: mov r8, rdi
    r8 = v7336;

    // 0x14273a75e: mov r10, qword ptr [rbp - 0x88]
    r10 = v2792;

    // 0x14273a783: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5787;

    // 0x14273a78b: sub rdi, rcx
    rdi = v7336;

    // 0x14273a791: add rdi, r15
    rdi = t150;

    // 0x14273a794: mov r15, qword ptr [rbp - 0x90]
    r15 = v5939;

    // 0x14273a79f: sub rdi, r8
    rdi = v7398;

    // 0x14273a7ac: add r9, rdi
    r9 = t151;

    // 0x14273a7af: mov rdi, r11
    rdi = v7306;

    // 0x14273a7b5: add rdi, rax
    rdi = v7432;

    // 0x14273a7b8: add rdi, rcx
    rdi = v7440;

    // 0x14273a7bb: add rdi, r8
    rdi = v7448;

    // 0x14273a7cf: add rax, r9
    rax = v7466;

    // 0x14273a7f7: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5108;

    // 0x14273a81a: add rcx, rdi
    rcx = v7532;

    // 0x14273a821: sub rdi, rcx
    rdi = v7528;

    // 0x14273a82e: add r8, rdi
    r8 = v7554;

    // 0x14273a835: sub rdi, r8
    rdi = v7546;

    // 0x14273a842: add r9, rdi
    r9 = v7576;

    // 0x14273a849: sub rdi, r9
    rdi = v7568;

    // 0x14273a84c: add rsi, rdi
    rsi = v7015;

    // 0x14273a853: sub rdi, rsi
    rdi = v7590;

    // 0x14273a860: add r10, rdi
    r10 = v7618;

    // 0x14273a868: sub rdi, r10
    rdi = v7610;

    // 0x14273a875: add r11, rdi
    r11 = v7640;

    // 0x14273a87c: add rax, qword ptr [rbp - 0x80]
    rax = v3005;

    // 0x14273a880: add rax, rcx
    rax = v7654;

    // 0x14273a883: add rax, r8
    rax = v7662;

    // 0x14273a886: add rax, r9
    rax = v7670;

    // 0x14273a889: add rax, rsi
    rax = v7678;

    // 0x14273a88c: add rax, r10
    rax = v7686;

    // 0x14273a88f: add rax, r11
    rax = v7694;

    // 0x14273a8a3: mov r12, r14
    r12 = v7030;

    // 0x14273a8ad: pop rbp
    rbp = v2057;

    // 0x1404992f5: mov rsp, r12
    rsp = v7728;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6991;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7090;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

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
    rax = v7218;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdx = v7287;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140499305: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t152;
    *(uint8_t*)0x7fff001fee4e = t153;
    *(uint8_t*)0x7fff001fee4d = t154;
    *(uint8_t*)0x7fff001fee4c = t155;
    *(uint8_t*)0x7fff001fee4b = t156;
    *(uint8_t*)0x7fff001fee4a = t157;
    *(uint8_t*)0x7fff001fee49 = t158;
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
    *(uint8_t*)0x7fff001fee77 = t159;
    *(uint8_t*)0x7fff001fee76 = t160;
    *(uint8_t*)0x7fff001fee75 = t161;
    *(uint8_t*)0x7fff001fee74 = t162;
    *(uint8_t*)0x7fff001fee73 = t163;
    *(uint8_t*)0x7fff001fee72 = t164;
    *(uint8_t*)0x7fff001fee71 = t165;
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
    *(uint8_t*)0x7fff001fee97 = t166;
    *(uint8_t*)0x7fff001fee96 = t167;
    *(uint8_t*)0x7fff001fee95 = t168;
    *(uint8_t*)0x7fff001fee94 = t169;
    *(uint8_t*)0x7fff001fee93 = t170;
    *(uint8_t*)0x7fff001fee92 = t171;
    *(uint8_t*)0x7fff001fee91 = t172;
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
    *(uint8_t*)0x7fff001feecf = t173;
    *(uint8_t*)0x7fff001feece = t174;
    *(uint8_t*)0x7fff001feecd = t175;
    *(uint8_t*)0x7fff001feecc = t176;
    *(uint8_t*)0x7fff001feecb = t177;
    *(uint8_t*)0x7fff001feeca = t178;
    *(uint8_t*)0x7fff001feec9 = t179;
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
    *(uint8_t*)0x7fff001fee27 = t180;
    *(uint8_t*)0x7fff001fee26 = t181;
    *(uint8_t*)0x7fff001fee25 = t182;
    *(uint8_t*)0x7fff001fee24 = t183;
    *(uint8_t*)0x7fff001fee23 = t184;
    *(uint8_t*)0x7fff001fee22 = t185;
    *(uint8_t*)0x7fff001fee21 = t186;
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
    *(uint8_t*)0x7fff001fef2f = t187;
    *(uint8_t*)0x7fff001fef2e = t188;
    *(uint8_t*)0x7fff001fef2d = t189;
    *(uint8_t*)0x7fff001fef2c = t190;
    *(uint8_t*)0x7fff001fef2b = t191;
    *(uint8_t*)0x7fff001fef2a = t192;
    *(uint8_t*)0x7fff001fef29 = t193;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t194;
    *(uint8_t*)0x7fff001fef3e = t195;
    *(uint8_t*)0x7fff001fef3d = t196;
    *(uint8_t*)0x7fff001fef3c = t197;
    *(uint8_t*)0x7fff001fef3b = t198;
    *(uint8_t*)0x7fff001fef3a = t199;
    *(uint8_t*)0x7fff001fef39 = t200;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t201;
    *(uint8_t*)0x7fff001fef46 = t202;
    *(uint8_t*)0x7fff001fef45 = t203;
    *(uint8_t*)0x7fff001fef44 = t204;
    *(uint8_t*)0x7fff001fef43 = t205;
    *(uint8_t*)0x7fff001fef42 = t206;
    *(uint8_t*)0x7fff001fef41 = t207;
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
    *(uint8_t*)0x7fff001fef67 = t208;
    *(uint8_t*)0x7fff001fef66 = t209;
    *(uint8_t*)0x7fff001fef65 = t210;
    *(uint8_t*)0x7fff001fef64 = t211;
    *(uint8_t*)0x7fff001fef63 = t212;
    *(uint8_t*)0x7fff001fef62 = t213;
    *(uint8_t*)0x7fff001fef61 = t214;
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
    *(uint8_t*)0x7fff001fef97 = t215;
    *(uint8_t*)0x7fff001fef96 = t216;
    *(uint8_t*)0x7fff001fef95 = t217;
    *(uint8_t*)0x7fff001fef94 = t218;
    *(uint8_t*)0x7fff001fef93 = t219;
    *(uint8_t*)0x7fff001fef92 = t220;
    *(uint8_t*)0x7fff001fef91 = t221;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t222;
    *(uint8_t*)0x7fff001fef9e = t223;
    *(uint8_t*)0x7fff001fef9d = t224;
    *(uint8_t*)0x7fff001fef9c = t225;
    *(uint8_t*)0x7fff001fef9b = t226;
    *(uint8_t*)0x7fff001fef9a = t227;
    *(uint8_t*)0x7fff001fef99 = t228;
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
    *(uint8_t*)0x7fff001fefb7 = t229;
    *(uint8_t*)0x7fff001fefb6 = t230;
    *(uint8_t*)0x7fff001fefb5 = t231;
    *(uint8_t*)0x7fff001fefb4 = t232;
    *(uint8_t*)0x7fff001fefb3 = t233;
    *(uint8_t*)0x7fff001fefb2 = t234;
    *(uint8_t*)0x7fff001fefb1 = t235;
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

    // 0x14045e21e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14009ba0b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14009ba1c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14273997a: push rbp
    *(uint8_t*)0x7fff001fee37 = t208;
    *(uint8_t*)0x7fff001fee36 = t209;
    *(uint8_t*)0x7fff001fee35 = t210;
    *(uint8_t*)0x7fff001fee34 = t211;
    *(uint8_t*)0x7fff001fee33 = t212;
    *(uint8_t*)0x7fff001fee32 = t213;
    *(uint8_t*)0x7fff001fee31 = t214;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142739989: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xbc;
    *(uint8_t*)0x7fff001fedae = 0x1c;
    *(uint8_t*)0x7fff001fedad = 0x4a;
    *(uint8_t*)0x7fff001fedac = 0x78;
    *(uint8_t*)0x7fff001fedab = 0xc5;
    *(uint8_t*)0x7fff001fedaa = 0xf5;
    *(uint8_t*)0x7fff001feda9 = 0xf1;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x142739995: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t236;
    *(uint8_t*)0x7fff001fedbe = t237;
    *(uint8_t*)0x7fff001fedbd = t238;
    *(uint8_t*)0x7fff001fedbc = t239;
    *(uint8_t*)0x7fff001fedbb = t240;
    *(uint8_t*)0x7fff001fedba = t241;
    *(uint8_t*)0x7fff001fedb9 = t242;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x1427399bb: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6bdf22638d777de4;

    // 0x1427399d6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x943e3e9a4cea26c4;

    // 0x1427399e0: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2867;

    // 0x1427399ee: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x943e3e9a4cea26c3;

    // 0x142739a19: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v2926;

    // 0x142739a20: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2846;

    // 0x142739a30: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t243;
    *(uint8_t*)0x7fff001fee0e = t244;
    *(uint8_t*)0x7fff001fee0d = t245;
    *(uint8_t*)0x7fff001fee0c = t246;
    *(uint8_t*)0x7fff001fee0b = t247;
    *(uint8_t*)0x7fff001fee0a = t248;
    *(uint8_t*)0x7fff001fee09 = t249;
    *(uint64_t*)0x7fff001fee08 = v2963;

    // 0x142739a42: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t250;
    *(uint8_t*)0x7fff001fee26 = t251;
    *(uint8_t*)0x7fff001fee25 = t252;
    *(uint8_t*)0x7fff001fee24 = t253;
    *(uint8_t*)0x7fff001fee23 = t254;
    *(uint8_t*)0x7fff001fee22 = t255;
    *(uint8_t*)0x7fff001fee21 = t256;
    *(uint64_t*)0x7fff001fee20 = v2992;

    // 0x142739a4e: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3005;

    // 0x142739a5a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3018;

    // 0x142739a66: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t257;
    *(uint8_t*)0x7fff001fed66 = t258;
    *(uint8_t*)0x7fff001fed65 = t259;
    *(uint8_t*)0x7fff001fed64 = t260;
    *(uint8_t*)0x7fff001fed63 = t261;
    *(uint8_t*)0x7fff001fed62 = t262;
    *(uint8_t*)0x7fff001fed61 = t263;
    *(uint64_t*)0x7fff001fed60 = v3031;

    // 0x142739a75: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t264;
    *(uint8_t*)0x7fff001fed56 = t265;
    *(uint8_t*)0x7fff001fed55 = t266;
    *(uint8_t*)0x7fff001fed54 = t267;
    *(uint8_t*)0x7fff001fed53 = t268;
    *(uint8_t*)0x7fff001fed52 = t269;
    *(uint8_t*)0x7fff001fed51 = t270;
    *(uint64_t*)0x7fff001fed50 = v3044;

    // 0x142739a86: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001fed47 = t250;
    *(uint8_t*)0x7fff001fed46 = t251;
    *(uint8_t*)0x7fff001fed45 = t252;
    *(uint8_t*)0x7fff001fed44 = t253;
    *(uint8_t*)0x7fff001fed43 = t254;
    *(uint8_t*)0x7fff001fed42 = t255;
    *(uint8_t*)0x7fff001fed41 = t256;
    *(uint64_t*)0x7fff001fed40 = v2992;

    // 0x142739a96: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x54e37e016aba62a1;

    // 0x142739a9d: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3087;

    // 0x142739ab0: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x54e37e016aba62a2;

    // 0x142739aba: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3117;

    // 0x142739b03: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x1b;
    *(uint8_t*)0x7fff001fedde = 0x30;
    *(uint8_t*)0x7fff001feddd = 0x58;
    *(uint8_t*)0x7fff001feddc = 0xd9;
    *(uint8_t*)0x7fff001feddb = 0x6d;
    *(uint8_t*)0x7fff001fedda = 0x71;
    *(uint8_t*)0x7fff001fedd9 = 0xe1;
    *(uint64_t*)0x7fff001fedd8 = v2818;

    // 0x142739b1e: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3226;

    // 0x142739bc4: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t271;
    *(uint8_t*)0x7fff001fedc6 = t272;
    *(uint8_t*)0x7fff001fedc5 = t273;
    *(uint8_t*)0x7fff001fedc4 = t274;
    *(uint8_t*)0x7fff001fedc3 = t275;
    *(uint8_t*)0x7fff001fedc2 = t276;
    *(uint8_t*)0x7fff001fedc1 = t277;
    *(uint64_t*)0x7fff001fedc0 = v3173;

    // 0x142739bf7: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t278;
    *(uint8_t*)0x7fff001fed76 = t279;
    *(uint8_t*)0x7fff001fed75 = t280;
    *(uint8_t*)0x7fff001fed74 = t281;
    *(uint8_t*)0x7fff001fed73 = t282;
    *(uint8_t*)0x7fff001fed72 = t283;
    *(uint8_t*)0x7fff001fed71 = t284;
    *(uint64_t*)0x7fff001fed70 = v3389;

    // 0x142739c4d: cmp r10, rcx
    *(bytes<0>*)<sym> = t285;

    // 0x142739c58: and ecx, ebx
    *(bytes<0>*)<sym> = t286;

    // 0x142739c5d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t287;
    *(uint8_t*)0x7fff001fedf6 = t288;
    *(uint8_t*)0x7fff001fedf5 = t289;
    *(uint8_t*)0x7fff001fedf4 = t290;
    *(uint8_t*)0x7fff001fedf3 = t291;
    *(uint8_t*)0x7fff001fedf2 = t292;
    *(uint8_t*)0x7fff001fedf1 = t293;
    *(uint64_t*)0x7fff001fedf0 = v3600;

    // 0x142739c8d: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3680;

    // 0x142739d0e: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142739d1b: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x142739d53: cmp r8, r10
    *(bytes<0>*)<sym> = v3741;

    // 0x142739d59: cmp rcx, r10
    *(bytes<0>*)<sym> = v3783;

    // 0x142739d7c: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x1eab273;

    // 0x142739daf: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142739dbc: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142739dcd: cmp r10d, edi
    *(bytes<0>*)<sym> = 0xed98bf;

    // 0x142739e71: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142739e77: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x630be7;

    // 0x142739eab: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142739ebb: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142739ecf: cmp edx, esi
    *(bytes<0>*)<sym> = 0x6189b3;

    // 0x142739ef2: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0xe9;
    *(uint8_t*)0x7fff001fed86 = 0x5d;
    *(uint8_t*)0x7fff001fed85 = 0xdb;
    *(uint8_t*)0x7fff001fed84 = 0x31;
    *(uint8_t*)0x7fff001fed83 = 0x7f;
    *(uint8_t*)0x7fff001fed82 = 0xea;
    *(uint8_t*)0x7fff001fed81 = 0xb2;
    *(uint64_t*)0x7fff001fed80 = v4260;

    // 0x142739efc: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xcf;
    *(uint8_t*)0x7fff001fed7e = 0xb6;
    *(uint8_t*)0x7fff001fed7d = 0x86;
    *(uint8_t*)0x7fff001fed7c = 0x58;
    *(uint8_t*)0x7fff001fed7b = 0x33;
    *(uint8_t*)0x7fff001fed7a = 0x78;
    *(uint8_t*)0x7fff001fed79 = 0x59;
    *(uint64_t*)0x7fff001fed78 = v4651;

    // 0x142739f3e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4733;

    // 0x14273a01c: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0xd3;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x3;
    *(uint8_t*)0x7fff001fed8c = 0xdd;
    *(uint8_t*)0x7fff001fed8b = 0x86;
    *(uint8_t*)0x7fff001fed8a = 0x1d;
    *(uint8_t*)0x7fff001fed89 = 0x53;
    *(uint64_t*)0x7fff001fed88 = v4992;

    // 0x14273a072: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc6e4f933bb17d89c;

    // 0x14273a082: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5108;

    // 0x14273a14f: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5340;

    // 0x14273a19d: cmp r10, rcx
    *(bytes<0>*)<sym> = t294;

    // 0x14273a1d3: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5494;

    // 0x14273a1e1: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t295;
    *(uint8_t*)0x7fff001fed9e = t296;
    *(uint8_t*)0x7fff001fed9d = t297;
    *(uint8_t*)0x7fff001fed9c = t298;
    *(uint8_t*)0x7fff001fed9b = t299;
    *(uint8_t*)0x7fff001fed9a = t300;
    *(uint8_t*)0x7fff001fed99 = t301;
    *(uint64_t*)0x7fff001fed98 = v5523;

    // 0x14273a2c2: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5787;

    // 0x14273a30f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf1bc0c098dc6fa3b;

    // 0x14273a34b: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0xeb;
    *(uint8_t*)0x7fff001fee06 = 0x43;
    *(uint8_t*)0x7fff001fee05 = 0x2;
    *(uint8_t*)0x7fff001fee04 = 0x2e;
    *(uint8_t*)0x7fff001fee03 = 0xd5;
    *(uint8_t*)0x7fff001fee02 = 0xbd;
    *(uint8_t*)0x7fff001fee01 = 0x6b;
    *(uint64_t*)0x7fff001fee00 = v5957;

    // 0x14273a3c1: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5939;

    // 0x14273a416: mov qword ptr [rcx + r15], rbx
    *(uint8_t*)0x7fff001ff00f = 0xe9;
    *(uint8_t*)0x7fff001ff00e = 0x5d;
    *(uint8_t*)0x7fff001ff00d = 0xdb;
    *(uint8_t*)0x7fff001ff00c = 0x31;
    *(uint8_t*)0x7fff001ff00b = 0x7f;
    *(uint8_t*)0x7fff001ff00a = 0xea;
    *(uint8_t*)0x7fff001ff009 = 0xb2;
    *(uint64_t*)0x7fff001ff008 = v6189;

    // 0x14273a456: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t302;
    *(uint8_t*)0x7fff001fee0e = t303;
    *(uint8_t*)0x7fff001fee0d = t304;
    *(uint8_t*)0x7fff001fee0c = t305;
    *(uint8_t*)0x7fff001fee0b = t306;
    *(uint8_t*)0x7fff001fee0a = t307;
    *(uint8_t*)0x7fff001fee09 = t308;
    *(uint64_t*)0x7fff001fee08 = v6262;

    // 0x14273a471: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t309;
    *(uint8_t*)0x7fff001fee16 = t310;
    *(uint8_t*)0x7fff001fee15 = t311;
    *(uint8_t*)0x7fff001fee14 = t312;
    *(uint8_t*)0x7fff001fee13 = t313;
    *(uint8_t*)0x7fff001fee12 = t314;
    *(uint8_t*)0x7fff001fee11 = t315;
    *(uint64_t*)0x7fff001fee10 = v6300;

    // 0x14273a48a: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6343;

    // 0x14273a4bb: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6405;

    // 0x14273a528: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t316;
    *(uint8_t*)0x7fff001fee26 = t317;
    *(uint8_t*)0x7fff001fee25 = t318;
    *(uint8_t*)0x7fff001fee24 = t319;
    *(uint8_t*)0x7fff001fee23 = t320;
    *(uint8_t*)0x7fff001fee22 = t321;
    *(uint8_t*)0x7fff001fee21 = t322;
    *(uint64_t*)0x7fff001fee20 = v6553;

    // 0x14273a591: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14273a598: cmp edx, edi
    *(bytes<0>*)<sym> = 0x46b249a3;

    // 0x14273a5c7: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xfffe8000;

    // 0x14273a5d1: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x7ffe8000;

    // 0x14273a5e2: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x1f89de39;

    // 0x14273a660: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x58;
    *(uint8_t*)0x7fff001fee26 = 0x3f;
    *(uint8_t*)0x7fff001fee25 = 0x42;
    *(uint8_t*)0x7fff001fee24 = 0x1f;
    *(uint8_t*)0x7fff001fee23 = 0x9c;
    *(uint8_t*)0x7fff001fee22 = 0x32;
    *(uint8_t*)0x7fff001fee21 = 0xdf;
    *(uint64_t*)0x7fff001fee20 = v7017;

    // 0x14273a66b: mov qword ptr [r14], rdx
    *(uint8_t*)0x7fff001fee47 = 0x58;
    *(uint8_t*)0x7fff001fee46 = 0x3f;
    *(uint8_t*)0x7fff001fee45 = 0x42;
    *(uint8_t*)0x7fff001fee44 = 0x1f;
    *(uint8_t*)0x7fff001fee43 = 0x9c;
    *(uint8_t*)0x7fff001fee42 = 0x32;
    *(uint8_t*)0x7fff001fee41 = 0xdf;
    *(uint64_t*)0x7fff001fee40 = v7017;

    // 0x14273a66e: mov qword ptr [r14 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t323;
    *(uint8_t*)0x7fff001fee4e = t324;
    *(uint8_t*)0x7fff001fee4d = t325;
    *(uint8_t*)0x7fff001fee4c = t326;
    *(uint8_t*)0x7fff001fee4b = t327;
    *(uint8_t*)0x7fff001fee4a = t328;
    *(uint8_t*)0x7fff001fee49 = t329;
    *(uint64_t*)0x7fff001fee48 = v6991;

    // 0x14273a676: and r12d, edi
    *(bytes<0>*)<sym> = t330;

    // 0x14273a68d: mov qword ptr [r14 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t331;
    *(uint8_t*)0x7fff001fee8e = t332;
    *(uint8_t*)0x7fff001fee8d = t333;
    *(uint8_t*)0x7fff001fee8c = t334;
    *(uint8_t*)0x7fff001fee8b = t335;
    *(uint8_t*)0x7fff001fee8a = t336;
    *(uint8_t*)0x7fff001fee89 = t337;
    *(uint64_t*)0x7fff001fee88 = v7090;

    // 0x14273a6f0: mov qword ptr [r14 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xe9;
    *(uint8_t*)0x7fff001fef36 = 0x5d;
    *(uint8_t*)0x7fff001fef35 = 0xdb;
    *(uint8_t*)0x7fff001fef34 = 0x31;
    *(uint8_t*)0x7fff001fef33 = 0x7f;
    *(uint8_t*)0x7fff001fef32 = 0xea;
    *(uint8_t*)0x7fff001fef31 = 0xb2;
    *(uint64_t*)0x7fff001fef30 = v7218;

    // 0x14273a727: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t338;
    *(uint8_t*)0x7fff001fefb6 = t339;
    *(uint8_t*)0x7fff001fefb5 = t340;
    *(uint8_t*)0x7fff001fefb4 = t341;
    *(uint8_t*)0x7fff001fefb3 = t342;
    *(uint8_t*)0x7fff001fefb2 = t343;
    *(uint8_t*)0x7fff001fefb1 = t344;
    *(uint64_t*)0x7fff001fefb0 = v7287;

    // 0x14273a7d2: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x36;
    *(uint8_t*)0x7fff001fefde = 0xc5;
    *(uint8_t*)0x7fff001fefdd = 0x1d;
    *(uint8_t*)0x7fff001fefdc = 0x66;
    *(uint8_t*)0x7fff001fefdb = 0xf7;
    *(uint8_t*)0x7fff001fefda = 0xa2;
    *(uint8_t*)0x7fff001fefd9 = 0x85;
    *(uint64_t*)0x7fff001fefd8 = v7478;

    // 0x14273a7e6: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x5a;
    *(uint8_t*)0x7fff001fefe6 = 0x26;
    *(uint8_t*)0x7fff001fefe5 = 0xfd;
    *(uint8_t*)0x7fff001fefe4 = 0x98;
    *(uint8_t*)0x7fff001fefe3 = 0xfc;
    *(uint8_t*)0x7fff001fefe2 = 0x19;
    *(uint8_t*)0x7fff001fefe1 = 0xcc;
    *(uint64_t*)0x7fff001fefe0 = v7499;

    // 0x1404992f8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x92;
    *(uint64_t*)0x7fff001fee38 = 0x1404992fd;

    // 0x140499305: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x93;
    *(uint64_t*)0x7fff001feff8 = 0x140499309;

    // 0xe95ddb317feac9a5: add byte ptr [rax], al
    *(uint8_t*)0xe95ddb317feab273 = 0x2e;
```
