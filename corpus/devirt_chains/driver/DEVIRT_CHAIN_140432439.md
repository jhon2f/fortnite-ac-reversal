# Devirtualized pseudocode — chain driver_140432439

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140432439` |
| seed | `0x800eabdfb6af5fc0` |
| insns_emulated | `3520` |
| expected_insns | `942` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x55364e5323e6da14` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 907 |
| raw mem_writes | 6081 |
| stmts after lifting | 2040 |
| constant-only writes before fold | 1194 |
| constant-only writes after fold  | 1194 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 662 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.66 |

## Final register state (meta.final_regs)

```
   rax = 0x55364e5323e6c66c
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x55364e5323e6da16
```

## CSE common sub-expressions

```
    t1 = (v2948 + v2873)
    t2 = (v3249 ^ v3247)
    t3 = (v3251 * v3247)
    t4 = (v3262 >> 0x3c)
    t5 = (v3271 >> 0x20)
    t6 = (v3273 >> (zext<64>(extract<7:0>(v3264)) & 0x3f))
    t7 = (v3289 ^ v3287)
    t8 = (v3291 * v3287)
    t9 = (v3302 >> 0x3c)
   t10 = (v3313 >> 0x20)
   t11 = (v3315 >> (zext<64>(extract<7:0>(v3304)) & 0x3f))
   t12 = (v3280 ^ v3258)
   t13 = (v3329 * v3247)
   t14 = (v3322 ^ v3298)
   t15 = (v3340 * v3287)
   t16 = (v3347 ^ v3336)
   t17 = (v3358 ^ v3351)
   t18 = (v3369 ^ v3367)
   t19 = (v3371 * v3367)
   t20 = (v3382 >> 0x3c)
   t21 = (v3391 >> 0x20)
   t22 = (v3393 >> (zext<64>(extract<7:0>(v3384)) & 0x3f))
   t23 = (v3400 ^ v3378)
   t24 = (v3407 * v3367)
   t25 = (v3414 ^ v3336)
   t26 = (v3425 ^ v3418)
   t27 = (v3427 | v3360)
   t28 = concat(0x0, ((v3488 == 1) ? 0x1 : 0x0))
   t29 = (v3494 ^ v3492)
   t30 = (v3496 * v3492)
   t31 = (v3507 >> 0x3c)
   t32 = (v3516 >> 0x20)
   t33 = (v3518 >> (zext<64>(extract<7:0>(v3509)) & 0x3f))
   t34 = (v3525 ^ v3503)
   t35 = (v3532 * v3492)
   t36 = (v3539 ^ v3336)
   t37 = concat(0x0, ((v3558 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3564)
   t39 = (v3583 * v3565)
   t40 = (v3585 + v2390)
   t41 = (v3221 ^ v4190)
   t42 = (v4192 * v4190)
   t43 = (v4203 >> 0x3c)
   t44 = (v4212 >> 0x20)
   t45 = (v4214 >> (zext<64>(extract<7:0>(v4205)) & 0x3f))
   t46 = (v4221 ^ v4199)
   t47 = (v4247 * v4190)
   t48 = (v4254 ^ v3336)
   t49 = (v4343 + v4258)
   t50 = (v4345 * v3565)
   t51 = (v4370 - v4353)
   t52 = (v4405 - v4397)
   t53 = (v4415 + v4407)
   t54 = (v4828 - v4820)
   t55 = (v4878 + v4830)
   t56 = (v5050 - v5048)
   t57 = (v5261 - v4820)
   t58 = (v5287 + v5279)
   t59 = (v5677 - v4820)
   t60 = (v5711 + v5703)
   t61 = (v5048 + v3619)
   t62 = (v5745 + v5737)
   t63 = (v5920 - v5918)
   t64 = (v5959 * v5922)
   t65 = (v5914 - v5918)
   t66 = (v5970 - v5966)
   t67 = (v5986 + v5978)
   t68 = (v5966 + v5918)
   t69 = (v5998 - v5966)
   t70 = (v6094 * v6068)
   t71 = (v6128 * v6068)
   t72 = (v6150 * v5941)
   t73 = (v6148 + v6158)
   t74 = -(v6162)
   t75 = (v6203 - v6195)
   t76 = (v6376 * v6356)
   t77 = -(v6461)
   t78 = (v6683 - v6685)
   t79 = (v6707 - v6699)
   t80 = (v6717 + v6709)
   t81 = (v6739 - v6731)
   t82 = (v6749 + v6741)
   t83 = (v6791 - v6765)
   t84 = (v6818 - v6731)
   t85 = (v6844 + v6836)
   t86 = (v6856 * v3565)
   t87 = (v6862 + v6858)
   t88 = (v6884 + v6876)
   t89 = (v6917 + v6909)
   t90 = (v6939 + v6931)
   t91 = (v6978 + v6970)
   t92 = (v7057 - v7064)
   t93 = (v7074 + v7066)
   t94 = (v7110 * v7090)
   t95 = (v7177 * v7064)
   t96 = (v7242 - v6731)
   t97 = (v7282 + v7280)
   t98 = (v7292 + v3619)
   t99 = (v7320 + v7318)
  t100 = (v7363 + v7355)
  t101 = (v7425 + v7417)
  t102 = (v7427 + v5759)
  t103 = extract<63:56>(v2048)
  t104 = extract<55:48>(v2048)
  t105 = extract<47:40>(v2048)
  t106 = extract<39:32>(v2048)
  t107 = extract<31:24>(v2048)
  t108 = extract<23:16>(v2048)
  t109 = extract<15:8>(v2048)
  t110 = extract<63:56>(v2050)
  t111 = extract<55:48>(v2050)
  t112 = extract<47:40>(v2050)
  t113 = extract<39:32>(v2050)
  t114 = extract<31:24>(v2050)
  t115 = extract<23:16>(v2050)
  t116 = extract<15:8>(v2050)
  t117 = extract<63:56>(v2054)
  t118 = extract<55:48>(v2054)
  t119 = extract<47:40>(v2054)
  t120 = extract<39:32>(v2054)
  t121 = extract<31:24>(v2054)
  t122 = extract<23:16>(v2054)
  t123 = extract<15:8>(v2054)
  t124 = extract<63:56>(v2058)
  t125 = extract<55:48>(v2058)
  t126 = extract<47:40>(v2058)
  t127 = extract<39:32>(v2058)
  t128 = extract<31:24>(v2058)
  t129 = extract<23:16>(v2058)
  t130 = extract<15:8>(v2058)
  t131 = extract<63:56>(v2056)
  t132 = extract<55:48>(v2056)
  t133 = extract<47:40>(v2056)
  t134 = extract<39:32>(v2056)
  t135 = extract<31:24>(v2056)
  t136 = extract<23:16>(v2056)
  t137 = extract<15:8>(v2056)
  t138 = extract<63:56>(v2051)
  t139 = extract<55:48>(v2051)
  t140 = extract<47:40>(v2051)
  t141 = extract<39:32>(v2051)
  t142 = extract<31:24>(v2051)
  t143 = extract<23:16>(v2051)
  t144 = extract<15:8>(v2051)
  t145 = extract<63:56>(v2053)
  t146 = extract<55:48>(v2053)
  t147 = extract<47:40>(v2053)
  t148 = extract<39:32>(v2053)
  t149 = extract<31:24>(v2053)
  t150 = extract<23:16>(v2053)
  t151 = extract<15:8>(v2053)
  t152 = extract<63:56>(v2055)
  t153 = extract<55:48>(v2055)
  t154 = extract<47:40>(v2055)
  t155 = extract<39:32>(v2055)
  t156 = extract<31:24>(v2055)
  t157 = extract<23:16>(v2055)
  t158 = extract<15:8>(v2055)
  t159 = extract<63:56>(v2057)
  t160 = extract<55:48>(v2057)
  t161 = extract<47:40>(v2057)
  t162 = extract<39:32>(v2057)
  t163 = extract<31:24>(v2057)
  t164 = extract<23:16>(v2057)
  t165 = extract<15:8>(v2057)
  t166 = extract<63:56>(v2403)
  t167 = extract<55:48>(v2403)
  t168 = extract<47:40>(v2403)
  t169 = extract<39:32>(v2403)
  t170 = extract<31:24>(v2403)
  t171 = extract<23:16>(v2403)
  t172 = extract<15:8>(v2403)
  t173 = extract<63:56>(v2059)
  t174 = extract<55:48>(v2059)
  t175 = extract<47:40>(v2059)
  t176 = extract<39:32>(v2059)
  t177 = extract<31:24>(v2059)
  t178 = extract<23:16>(v2059)
  t179 = extract<15:8>(v2059)
  t180 = extract<63:56>(v2049)
  t181 = extract<55:48>(v2049)
  t182 = extract<47:40>(v2049)
  t183 = extract<39:32>(v2049)
  t184 = extract<31:24>(v2049)
  t185 = extract<23:16>(v2049)
  t186 = extract<15:8>(v2049)
  t187 = extract<63:56>(v2873)
  t188 = extract<55:48>(v2873)
  t189 = extract<47:40>(v2873)
  t190 = extract<39:32>(v2873)
  t191 = extract<31:24>(v2873)
  t192 = extract<23:16>(v2873)
  t193 = extract<15:8>(v2873)
  t194 = (v3543 - v3550)
  t195 = (extract<31:0>(v3562) & extract<31:0>(v3490))
  t196 = extract<63:56>(v3565)
  t197 = extract<55:48>(v3565)
  t198 = extract<47:40>(v3565)
  t199 = extract<39:32>(v3565)
  t200 = extract<31:24>(v3564)
  t201 = extract<23:16>(v3564)
  t202 = extract<15:8>(v3564)
  t203 = extract<63:56>(v3600)
  t204 = extract<55:48>(v3600)
  t205 = extract<47:40>(v3600)
  t206 = extract<39:32>(v3600)
  t207 = extract<31:24>(v3600)
  t208 = extract<23:16>(v3600)
  t209 = extract<15:8>(v3600)
  t210 = extract<63:56>(v3632)
  t211 = extract<55:48>(v3632)
  t212 = extract<47:40>(v3632)
  t213 = extract<39:32>(v3632)
  t214 = extract<31:24>(v3632)
  t215 = extract<23:16>(v3632)
  t216 = extract<15:8>(v3632)
  t217 = extract<63:56>(v3645)
  t218 = extract<55:48>(v3645)
  t219 = extract<47:40>(v3645)
  t220 = extract<39:32>(v3645)
  t221 = extract<31:24>(v3645)
  t222 = extract<23:16>(v3645)
  t223 = extract<15:8>(v3645)
  t224 = extract<63:56>(v3671)
  t225 = extract<55:48>(v3671)
  t226 = extract<47:40>(v3671)
  t227 = extract<39:32>(v3671)
  t228 = extract<31:24>(v3671)
  t229 = extract<23:16>(v3671)
  t230 = extract<15:8>(v3671)
  t231 = extract<63:56>(v3710)
  t232 = extract<55:48>(v3710)
  t233 = extract<47:40>(v3710)
  t234 = extract<39:32>(v3710)
  t235 = extract<31:24>(v3710)
  t236 = extract<23:16>(v3710)
  t237 = extract<15:8>(v3710)
  t238 = extract<63:56>(v3723)
  t239 = extract<55:48>(v3723)
  t240 = extract<47:40>(v3723)
  t241 = extract<39:32>(v3723)
  t242 = extract<31:24>(v3723)
  t243 = extract<23:16>(v3723)
  t244 = extract<15:8>(v3723)
  t245 = extract<63:56>(v4258)
  t246 = extract<55:48>(v4258)
  t247 = extract<47:40>(v4258)
  t248 = extract<39:32>(v4258)
  t249 = extract<31:24>(v4258)
  t250 = extract<23:16>(v4258)
  t251 = extract<15:8>(v4258)
  t252 = extract<63:56>(v5759)
  t253 = extract<55:48>(v5759)
  t254 = extract<47:40>(v5759)
  t255 = extract<39:32>(v5759)
  t256 = extract<31:24>(v5759)
  t257 = extract<23:16>(v5759)
  t258 = extract<15:8>(v5759)
  t259 = extract<63:56>(v6034)
  t260 = extract<55:48>(v6034)
  t261 = extract<47:40>(v6034)
  t262 = extract<39:32>(v6034)
  t263 = extract<31:24>(v6034)
  t264 = extract<23:16>(v6034)
  t265 = extract<15:8>(v6034)
  t266 = extract<63:56>(v6162)
  t267 = extract<55:48>(v6162)
  t268 = extract<47:40>(v6162)
  t269 = extract<39:32>(v6162)
  t270 = extract<31:24>(v6162)
  t271 = extract<23:16>(v6162)
  t272 = extract<15:8>(v6162)
  t273 = extract<63:56>(v6331)
  t274 = extract<55:48>(v6331)
  t275 = extract<47:40>(v6331)
  t276 = extract<39:32>(v6331)
  t277 = extract<31:24>(v6331)
  t278 = extract<23:16>(v6331)
  t279 = extract<15:8>(v6331)
  t280 = extract<63:56>(v6442)
  t281 = extract<55:48>(v6442)
  t282 = extract<47:40>(v6442)
  t283 = extract<39:32>(v6442)
  t284 = extract<31:24>(v6442)
  t285 = extract<23:16>(v6442)
  t286 = extract<15:8>(v6442)
  t287 = extract<63:56>(v6539)
  t288 = extract<55:48>(v6539)
  t289 = extract<47:40>(v6539)
  t290 = extract<39:32>(v6539)
  t291 = extract<31:24>(v6539)
  t292 = extract<23:16>(v6539)
  t293 = extract<15:8>(v6539)
  t294 = extract<63:56>(v6765)
  t295 = extract<55:48>(v6765)
  t296 = extract<47:40>(v6765)
  t297 = extract<39:32>(v6765)
  t298 = extract<31:24>(v6765)
  t299 = extract<23:16>(v6765)
  t300 = extract<15:8>(v6765)
  t301 = extract<63:56>(v7158)
  t302 = extract<55:48>(v7158)
  t303 = extract<47:40>(v7158)
  t304 = extract<39:32>(v7158)
  t305 = extract<31:24>(v7158)
  t306 = extract<23:16>(v7158)
  t307 = extract<15:8>(v7158)
  t308 = extract<63:56>(v7223)
  t309 = extract<55:48>(v7223)
  t310 = extract<47:40>(v7223)
  t311 = extract<39:32>(v7223)
  t312 = extract<31:24>(v7223)
  t313 = extract<23:16>(v7223)
  t314 = extract<15:8>(v7223)
  t315 = extract<63:56>(v7336)
  t316 = extract<55:48>(v7336)
  t317 = extract<47:40>(v7336)
  t318 = extract<39:32>(v7336)
  t319 = extract<31:24>(v7336)
  t320 = extract<23:16>(v7336)
  t321 = extract<15:8>(v7336)
  t322 = extract<7:0>(v7503)
  t323 = (0x2 * extract<7:0>(v7503))
  t324 = (0x3 * extract<7:0>(v7503))
  t325 = (0x4 * extract<7:0>(v7503))
  t326 = (0x5 * extract<7:0>(v7503))
  t327 = (0x6 * extract<7:0>(v7503))
  t328 = (0x7 * extract<7:0>(v7503))
  t329 = (0x8 * extract<7:0>(v7503))
  t330 = (0x9 * extract<7:0>(v7503))
  t331 = (0xa * extract<7:0>(v7503))
  t332 = (0xb * extract<7:0>(v7503))
  t333 = (0xc * extract<7:0>(v7503))
  t334 = (0xd * extract<7:0>(v7503))
  t335 = (0xe * extract<7:0>(v7503))
  t336 = (0xf * extract<7:0>(v7503))
  t337 = (0x10 * extract<7:0>(v7503))
  t338 = (0x11 * extract<7:0>(v7503))
  t339 = (0x12 * extract<7:0>(v7503))
  t340 = (0x13 * extract<7:0>(v7503))
  t341 = (0x14 * extract<7:0>(v7503))
  t342 = (0x15 * extract<7:0>(v7503))
  t343 = (0x16 * extract<7:0>(v7503))
  t344 = (0x17 * extract<7:0>(v7503))
  t345 = (0x18 * extract<7:0>(v7503))
  t346 = (0x19 * extract<7:0>(v7503))
  t347 = (0x1a * extract<7:0>(v7503))
  t348 = (0x1b * extract<7:0>(v7503))
  t349 = (0x1c * extract<7:0>(v7503))
  t350 = (0x1d * extract<7:0>(v7503))
  t351 = (0x1e * extract<7:0>(v7503))
  t352 = (0x1f * extract<7:0>(v7503))
  t353 = (0x20 * extract<7:0>(v7503))
  t354 = (0x21 * extract<7:0>(v7503))
  t355 = (0x22 * extract<7:0>(v7503))
  t356 = (0x23 * extract<7:0>(v7503))
  t357 = (0x24 * extract<7:0>(v7503))
  t358 = (0x25 * extract<7:0>(v7503))
  t359 = (0x26 * extract<7:0>(v7503))
  t360 = (0x27 * extract<7:0>(v7503))
  t361 = (0x28 * extract<7:0>(v7503))
  t362 = (0x29 * extract<7:0>(v7503))
  t363 = (0x2a * extract<7:0>(v7503))
  t364 = (0x2b * extract<7:0>(v7503))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14010b28a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1422637ea: mov rbp, rsp
    rbp = v2770;

    // 0x1422637f4: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x142263800: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x142263808: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x142263845: mov rcx, rsi
    rcx = v2858;

    // 0x14226384c: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x142263891: add rdi, rsi
    rdi = t1;

    // 0x142263894: sub rdi, rax
    rdi = v2956;

    // 0x14226389b: mov r13, r10
    r13 = v2946;

    // 0x1422638a5: add r8, rax
    r8 = v2989;

    // 0x1422638a8: mov r9, rbx
    r9 = v2805;

    // 0x1422638ab: mov rcx, rbx
    rcx = v2805;

    // 0x1422638bc: mov rax, rcx
    rax = v3009;

    // 0x1422638c2: mov rsi, rax
    rsi = v3020;

    // 0x1422638c5: add r8, rdi
    r8 = v2997;

    // 0x1422638f1: add rax, rsi
    rax = v3025;

    // 0x142263900: add rcx, rax
    rcx = v3090;

    // 0x142263910: add rdi, rdi
    rdi = v3102;

    // 0x142263913: mov rsi, rcx
    rsi = v3092;

    // 0x142263916: sub rcx, rdi
    rcx = v3092;

    // 0x142263919: mov rdi, rax
    rdi = v3074;

    // 0x14226392f: mov rdi, rax
    rdi = v3074;

    // 0x14226394f: mov r14, qword ptr [r12 + 0x50]
    r14 = v2054;

    // 0x142263961: mov r15, rdx
    r15 = v3238;

    // 0x14226396e: mov rdx, r14
    rdx = v3221;

    // 0x142263971: xor rdx, rax
    rdx = t2;

    // 0x142263974: imul rdx, rax
    rdx = t3;

    // 0x142263978: mov rcx, rdx
    rcx = v3258;

    // 0x14226397b: shr rcx, 0x3c
    rcx = t4;

    // 0x14226397f: mov rbx, rdx
    rbx = v3258;

    // 0x142263982: shr rbx, 0x20
    rbx = t5;

    // 0x142263986: shr rbx, cl
    rbx = t6;

    // 0x142263993: mov r10, r14
    r10 = v3221;

    // 0x142263996: xor r10, rsi
    r10 = t7;

    // 0x142263999: imul r10, rsi
    r10 = t8;

    // 0x14226399d: mov rcx, r10
    rcx = v3298;

    // 0x1422639a0: shr rcx, 0x3c
    rcx = t9;

    // 0x1422639a4: mov rdi, r12
    rdi = v2673;

    // 0x1422639a7: mov r12, r10
    r12 = v3298;

    // 0x1422639aa: shr r12, 0x20
    r12 = t10;

    // 0x1422639ae: shr r12, cl
    r12 = t11;

    // 0x1422639b1: xor rbx, rdx
    rbx = t12;

    // 0x1422639b4: imul rbx, rax
    rbx = t13;

    // 0x1422639b8: xor r12, r10
    r12 = t14;

    // 0x1422639bb: imul r12, rsi
    r12 = t15;

    // 0x1422639bf: xor r12, rbx
    r12 = t16;

    // 0x1422639cc: xor rax, r12
    rax = t17;

    // 0x1422639d9: mov rsi, r14
    rsi = v3221;

    // 0x1422639dc: xor rsi, rdx
    rsi = t18;

    // 0x1422639df: imul rsi, rdx
    rsi = t19;

    // 0x1422639e3: mov rcx, rsi
    rcx = v3378;

    // 0x1422639e6: shr rcx, 0x3c
    rcx = t20;

    // 0x1422639ea: mov r10, rsi
    r10 = v3378;

    // 0x1422639ed: shr r10, 0x20
    r10 = t21;

    // 0x1422639f1: shr r10, cl
    r10 = t22;

    // 0x1422639f4: xor r10, rsi
    r10 = t23;

    // 0x1422639f7: imul r10, rdx
    r10 = t24;

    // 0x1422639fb: xor r10, rbx
    r10 = t25;

    // 0x142263a08: xor rcx, r10
    rcx = t26;

    // 0x142263a1a: add r9, r15
    r9 = v3245;

    // 0x142263a1f: or rcx, rax
    rcx = t27;

    // 0x142263a22: sete dl
    rdx = t28;

    // 0x142263a2f: mov rsi, r14
    rsi = v3221;

    // 0x142263a32: xor rsi, rax
    rsi = t29;

    // 0x142263a35: imul rsi, rax
    rsi = t30;

    // 0x142263a39: mov rcx, rsi
    rcx = v3503;

    // 0x142263a3c: shr rcx, 0x3c
    rcx = t31;

    // 0x142263a40: mov r12, rsi
    r12 = v3503;

    // 0x142263a43: shr r12, 0x20
    r12 = t32;

    // 0x142263a47: shr r12, cl
    r12 = t33;

    // 0x142263a4a: xor r12, rsi
    r12 = t34;

    // 0x142263a4d: imul r12, rax
    r12 = t35;

    // 0x142263a51: xor r12, rbx
    r12 = t36;

    // 0x142263a66: sete cl
    rcx = t37;

    // 0x142263a69: and ecx, edx
    rcx = t38;

    // 0x142263a79: imul rax, rcx
    rax = t39;

    // 0x142263a81: add rax, qword ptr [rdi + 0xc0]
    rax = t40;

    // 0x142263a8f: mov rax, qword ptr [rdi]
    rax = v2710;

    // 0x142263a96: mov rax, qword ptr [rdi + 8]
    rax = v2048;

    // 0x142263aa1: mov rax, qword ptr [rdi + 0x30]
    rax = v2050;

    // 0x142263ab4: mov rax, qword ptr [rdi + 0xe8]
    rax = v2051;

    // 0x142263adb: mov rax, qword ptr [rdi + 0x158]
    rax = v2059;

    // 0x142263ae9: mov rax, qword ptr [rdi + 0x170]
    rax = v2049;

    // 0x142263b0f: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2807;

    // 0x142263b16: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2888;

    // 0x142263b35: imul rdx, rcx
    rdx = v3772;

    // 0x142263b39: mov r13, qword ptr [rbp - 0x28]
    r13 = v2792;

    // 0x142263b5b: mov rsi, r9
    rsi = v3824;

    // 0x142263b5e: xor rsi, rdx
    rsi = v3826;

    // 0x142263b65: mov rcx, rsi
    rcx = v3837;

    // 0x142263b6c: mov rax, rsi
    rax = v3837;

    // 0x142263b73: shr rax, cl
    rax = v3852;

    // 0x142263b87: mov rsi, r9
    rsi = v3824;

    // 0x142263b8a: xor rsi, rdx
    rsi = v3877;

    // 0x142263b91: mov rcx, rsi
    rcx = v3888;

    // 0x142263b98: mov r12, rsi
    r12 = v3888;

    // 0x142263bc3: mov rdx, r9
    rdx = v3824;

    // 0x142263bc6: xor rdx, rax
    rdx = v3944;

    // 0x142263bcd: mov rcx, rdx
    rcx = v3955;

    // 0x142263bd4: mov r8, rdx
    r8 = v3955;

    // 0x142263c0f: mov r8, rax
    r8 = v4013;

    // 0x142263c21: or rcx, rsi
    rcx = v3937;

    // 0x142263c31: mov rdi, r9
    rdi = v3824;

    // 0x142263c34: xor rdi, rsi
    rdi = v4066;

    // 0x142263c3b: mov rcx, rdi
    rcx = v4077;

    // 0x142263c42: mov r11, rdi
    r11 = v4077;

    // 0x142263c71: imul rax, r15
    rax = v4042;

    // 0x142263c78: imul r10, qword ptr [rbp - 0x20]
    r10 = v4162;

    // 0x142263c8d: xor r14, rax
    r14 = t41;

    // 0x142263c90: imul r14, rax
    r14 = t42;

    // 0x142263c94: mov rcx, r14
    rcx = v4199;

    // 0x142263c97: shr rcx, 0x3c
    rcx = t43;

    // 0x142263c9b: mov rdx, r14
    rdx = v4199;

    // 0x142263c9e: shr rdx, 0x20
    rdx = t44;

    // 0x142263ca2: shr rdx, cl
    rdx = t45;

    // 0x142263cac: xor rdx, r14
    rdx = t46;

    // 0x142263caf: imul rdx, rax
    rdx = t47;

    // 0x142263cb3: xor rdx, rbx
    rdx = t48;

    // 0x142263cc7: xor r9, rax
    r9 = v4276;

    // 0x142263cce: mov rcx, r9
    rcx = v4285;

    // 0x142263cd5: mov rsi, r9
    rsi = v4285;

    // 0x142263cfa: add rcx, rdx
    rcx = t49;

    // 0x142263cfd: imul rcx, qword ptr [rbp - 0x30]
    rcx = t50;

    // 0x142263d02: mov r14, qword ptr [rbp - 8]
    r14 = v2858;

    // 0x142263d09: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2807;

    // 0x142263d19: sub rax, rcx
    rax = t51;

    // 0x142263d27: add rax, rcx
    rax = v4353;

    // 0x142263d2a: mov rcx, rsi
    rcx = v4325;

    // 0x142263d2d: sub rcx, rax
    rcx = t52;

    // 0x142263d3a: add r12, rcx
    r12 = t53;

    // 0x142263d47: mov r8, qword ptr [rbp - 0x88]
    r8 = v2805;

    // 0x142263d4e: mov r9, r8
    r9 = v4427;

    // 0x142263d51: xor r9, rdi
    r9 = v4425;

    // 0x142263d58: mov rcx, r9
    rcx = v4438;

    // 0x142263d5f: mov rdx, r9
    rdx = v4438;

    // 0x142263d73: mov r11, r8
    r11 = v4427;

    // 0x142263d76: xor r11, r10
    r11 = v4467;

    // 0x142263d7d: mov rcx, r11
    rcx = v4478;

    // 0x142263d84: mov rsi, r11
    rsi = v4478;

    // 0x142263db6: mov r9, r8
    r9 = v4427;

    // 0x142263db9: xor r9, rdx
    r9 = v4545;

    // 0x142263dc0: mov rcx, r9
    rcx = v4556;

    // 0x142263dc7: mov r10, r9
    r10 = v4556;

    // 0x142263de8: mov r11, r14
    r11 = v4357;

    // 0x142263e06: mov r9, r8
    r9 = v4427;

    // 0x142263e09: xor r9, rdi
    r9 = v4645;

    // 0x142263e10: mov rcx, r9
    rcx = v4656;

    // 0x142263e17: mov r10, r9
    r10 = v4656;

    // 0x142263e41: mov r11, rdi
    r11 = v4727;

    // 0x142263e4e: mov r10, r8
    r10 = v4427;

    // 0x142263e51: xor r10, r9
    r10 = v4731;

    // 0x142263e58: mov rcx, r10
    rcx = v4742;

    // 0x142263e5f: mov rdi, r10
    rdi = v4742;

    // 0x142263e84: add r12, rax
    r12 = v4397;

    // 0x142263e87: mov rdx, rdi
    rdx = v4802;

    // 0x142263e8a: sub rdx, r12
    rdx = t54;

    // 0x142263e97: mov r9, r8
    r9 = v4427;

    // 0x142263e9a: xor r9, rsi
    r9 = v4838;

    // 0x142263ea1: mov rcx, r9
    rcx = v4849;

    // 0x142263ea8: mov rax, r9
    rax = v4849;

    // 0x142263ebc: add r13, rdx
    r13 = t55;

    // 0x142263ed0: mov r9, r8
    r9 = v4427;

    // 0x142263ed3: xor r9, rdx
    r9 = v4899;

    // 0x142263eda: mov rcx, r9
    rcx = v4910;

    // 0x142263ee1: mov rsi, r9
    rsi = v4910;

    // 0x142263eff: mov r9, r8
    r9 = v4427;

    // 0x142263f02: xor r9, rdx
    r9 = v4957;

    // 0x142263f09: mov rcx, r9
    rcx = v4968;

    // 0x142263f10: mov r10, r9
    r10 = v4968;

    // 0x142263f44: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2946;

    // 0x142263f4b: lea rbx, [r12 + r13]
    rbx = v4820;

    // 0x142263f59: sub r11, rbx
    r11 = t56;

    // 0x142263f67: or rax, rcx
    rax = v4999;

    // 0x142263f77: mov r9, r8
    r9 = v4427;

    // 0x142263f7a: xor r9, rax
    r9 = v5086;

    // 0x142263f81: mov rcx, r9
    rcx = v5097;

    // 0x142263f88: mov r10, r9
    r10 = v5097;

    // 0x142263f8f: shr r10, cl
    r10 = v5112;

    // 0x142263fb1: mov rdi, rcx
    rdi = v5168;

    // 0x142263fbe: mov r10, r8
    r10 = v4427;

    // 0x142263fc1: xor r10, r9
    r10 = v5172;

    // 0x142263fc8: mov rcx, r10
    rcx = v5183;

    // 0x142263fcf: mov rax, r10
    rax = v5183;

    // 0x142263ff3: mov rcx, rax
    rcx = v5243;

    // 0x142263ff6: sub rcx, r12
    rcx = t57;

    // 0x142263ff9: sub rcx, r13
    rcx = v5263;

    // 0x142263ffc: sub rcx, r11
    rcx = v5271;

    // 0x142264009: add r15, rcx
    r15 = t58;

    // 0x142264016: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3658;

    // 0x14226401a: mov r9, rdi
    r9 = v5299;

    // 0x142264024: mov rcx, r9
    rcx = v5310;

    // 0x14226402b: mov rdx, r9
    rdx = v5310;

    // 0x142264042: mov r14, rdi
    r14 = v5299;

    // 0x14226404c: mov rcx, r14
    rcx = v5357;

    // 0x142264053: mov r10, r14
    r10 = v5357;

    // 0x142264075: mov r9, rdi
    r9 = v5299;

    // 0x14226407f: mov rcx, r9
    rcx = v5419;

    // 0x142264086: mov r14, r9
    r14 = v5419;

    // 0x1422640c1: mov r9, rdi
    r9 = v5299;

    // 0x1422640cb: mov rcx, r9
    rcx = v5502;

    // 0x1422640d2: mov r14, r9
    r14 = v5502;

    // 0x142264105: mov rax, qword ptr [rbp - 0x40]
    rax = v4228;

    // 0x14226411e: mov r9, rax
    r9 = v5590;

    // 0x142264136: mov rcx, rdi
    rcx = v5619;

    // 0x14226413d: mov rsi, rdi
    rsi = v5619;

    // 0x142264155: mov rcx, rsi
    rcx = v5659;

    // 0x142264158: sub rcx, r12
    rcx = t59;

    // 0x14226415b: sub rcx, r13
    rcx = v5679;

    // 0x14226415e: sub rcx, r11
    rcx = v5687;

    // 0x142264161: sub rcx, r15
    rcx = v5695;

    // 0x14226416e: add rdx, rcx
    rdx = t60;

    // 0x142264171: add rbx, qword ptr [rbp - 0x80]
    rbx = t61;

    // 0x142264175: add rbx, r11
    rbx = v5721;

    // 0x142264178: add rbx, r15
    rbx = v5729;

    // 0x142264185: add rax, rbx
    rax = t62;

    // 0x14226418c: add rax, rdx
    rax = v5747;

    // 0x14226419d: mov r9, r8
    r9 = v4427;

    // 0x1422641a0: xor r9, rdx
    r9 = v5778;

    // 0x1422641a7: mov rcx, r9
    rcx = v5789;

    // 0x1422641ae: mov r11, r9
    r11 = v5789;

    // 0x1422641f3: xor r8, r9
    r8 = v5847;

    // 0x1422641fa: mov rcx, r8
    rcx = v5856;

    // 0x142264201: mov r10, r8
    r10 = v5856;

    // 0x142264230: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2873;

    // 0x142264234: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3632;

    // 0x14226423b: sub r11, rdi
    r11 = t63;

    // 0x14226423e: mov r8, qword ptr [rbp - 0x70]
    r8 = v4380;

    // 0x142264242: mov rcx, r8
    rcx = v5930;

    // 0x142264245: or rcx, qword ptr [rbp - 0x28]
    rcx = v5060;

    // 0x142264249: mov r14, qword ptr [rbp - 0x30]
    r14 = v3565;

    // 0x14226424d: or rcx, r14
    rcx = v5941;

    // 0x142264250: or rcx, qword ptr [rbp - 8]
    rcx = v5943;

    // 0x142264254: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4614;

    // 0x142264258: or rcx, rsi
    rcx = v5950;

    // 0x14226425b: imul rcx, r11
    rcx = t64;

    // 0x14226425f: sub rdx, rdi
    rdx = t65;

    // 0x142264262: sub rdx, rcx
    rdx = t66;

    // 0x14226426f: add r9, rdx
    r9 = t67;

    // 0x142264272: lea rdx, [rcx + rdi]
    rdx = t68;

    // 0x142264276: mov rdi, r11
    rdi = v5922;

    // 0x142264279: sub rdi, rcx
    rdi = t69;

    // 0x14226427c: mov r10, qword ptr [rbp - 0x20]
    r10 = v5214;

    // 0x142264284: add rdx, r9
    rdx = v5996;

    // 0x142264287: sub rdi, r9
    rdi = v6000;

    // 0x14226428f: add rdi, rdx
    rdi = v6014;

    // 0x142264292: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3311;

    // 0x14226429d: mov rcx, r8
    rcx = v5930;

    // 0x1422642a0: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3645;

    // 0x1422642c7: add rdx, rdi
    rdx = v6068;

    // 0x1422642d4: imul rcx, rdi
    rcx = t70;

    // 0x1422642d8: add rcx, r9
    rcx = v6096;

    // 0x1422642df: add rdx, rcx
    rdx = v6086;

    // 0x1422642e2: sub r9, rcx
    r9 = v6082;

    // 0x1422642ef: imul r13, rdi
    r13 = t71;

    // 0x1422642fd: mov rdi, qword ptr [rbp - 0x90]
    rdi = v5573;

    // 0x142264316: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3245;

    // 0x14226431d: imul r12, r14
    r12 = t72;

    // 0x142264321: add rdi, r12
    rdi = t73;

    // 0x142264328: sub r11, rdi
    r11 = t74;

    // 0x14226432f: mov r14, r8
    r14 = v5930;

    // 0x142264332: add r12, r11
    r12 = v6158;

    // 0x142264335: mov r8, qword ptr [rbp - 0x50]
    r8 = v3445;

    // 0x142264339: sub r8, r12
    r8 = t75;

    // 0x14226433c: or r10, qword ptr [rbp - 0x28]
    r10 = v5060;

    // 0x142264340: sub rbx, rdi
    rbx = t74;

    // 0x142264343: sub rbx, r11
    rbx = v6220;

    // 0x14226434a: sub rcx, rdi
    rcx = t74;

    // 0x14226434d: sub rcx, r11
    rcx = v6240;

    // 0x142264350: sub rcx, rbx
    rcx = v6248;

    // 0x142264353: mov rax, qword ptr [rbp - 8]
    rax = v4773;

    // 0x14226435b: sub r8, rbx
    r8 = v6205;

    // 0x14226435e: sub r8, rcx
    r8 = v6270;

    // 0x142264365: or r10, rax
    r10 = v6264;

    // 0x142264368: add r13, r9
    r13 = v6130;

    // 0x14226436f: add rdx, r9
    rdx = v6112;

    // 0x142264372: sub r13, r9
    r13 = v6297;

    // 0x142264375: mov rax, qword ptr [rbp - 0x10]
    rax = v5590;

    // 0x14226437d: add r13, rdx
    r13 = v6309;

    // 0x142264380: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3311;

    // 0x142264388: mov rdi, r14
    rdi = v6193;

    // 0x14226438b: mov rdx, r14
    rdx = v6193;

    // 0x14226438e: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3671;

    // 0x1422643a7: add r14, r12
    r14 = v6356;

    // 0x1422643b4: imul r9, r12
    r9 = t76;

    // 0x1422643c6: add r9, r12
    r9 = v6378;

    // 0x1422643c9: mov r13, qword ptr [rbp - 0x18]
    r13 = v4614;

    // 0x1422643d1: add r14, r9
    r14 = v6368;

    // 0x1422643d4: sub r12, r9
    r12 = v6384;

    // 0x1422643d7: mov rdx, r10
    rdx = v6290;

    // 0x1422643da: or rdx, rax
    rdx = v6325;

    // 0x1422643e5: add r12, r14
    r12 = v6402;

    // 0x1422643ef: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6162;

    // 0x1422643f3: sub r15, rdx
    r15 = t77;

    // 0x1422643f6: add rdx, r11
    rdx = v6461;

    // 0x1422643f9: sub r15, r11
    r15 = v6463;

    // 0x1422643fc: add rdx, rbx
    rdx = v6471;

    // 0x1422643ff: sub r15, rbx
    r15 = v6479;

    // 0x142264402: add rdx, rcx
    rdx = v6487;

    // 0x142264405: sub r15, rcx
    r15 = v6495;

    // 0x142264408: add rdx, r8
    rdx = v6503;

    // 0x14226440b: sub r15, r8
    r15 = v6511;

    // 0x142264412: add r15, rdx
    r15 = v6519;

    // 0x14226441c: mov rbx, rsi
    rbx = v6339;

    // 0x14226441f: mov rdx, rdi
    rdx = v6352;

    // 0x142264422: mov rsi, rdi
    rsi = v6352;

    // 0x142264425: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3684;

    // 0x142264449: add rcx, rdi
    rcx = v6564;

    // 0x14226445a: add rdx, r11
    rdx = v6578;

    // 0x142264461: add rcx, rdx
    rcx = v6604;

    // 0x142264464: sub r11, rdx
    r11 = v6578;

    // 0x142264479: add rdx, r11
    rdx = v6616;

    // 0x14226447c: add rcx, r10
    rcx = v6630;

    // 0x14226447f: sub rdx, r10
    rdx = v6634;

    // 0x142264486: mov r8, rax
    r8 = v6325;

    // 0x142264489: add rdx, rcx
    rdx = v6642;

    // 0x14226449d: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4258;

    // 0x1422644a4: sub rcx, rdx
    rcx = t78;

    // 0x1422644ab: add rcx, rdx
    rcx = v6685;

    // 0x1422644ae: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4325;

    // 0x1422644b5: sub rdx, rcx
    rdx = t79;

    // 0x1422644c2: add r10, rdx
    r10 = t80;

    // 0x1422644c9: add r10, rcx
    r10 = v6699;

    // 0x1422644cc: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4802;

    // 0x1422644d3: sub rcx, r10
    rcx = t81;

    // 0x1422644e0: add rax, rcx
    rax = t82;

    // 0x1422644e3: mov rdx, qword ptr [rbp - 8]
    rdx = v4773;

    // 0x1422644eb: lea rcx, [r10 + rax]
    rcx = v6731;

    // 0x1422644f3: mov r9, rax
    r9 = v6761;

    // 0x142264504: sub rdi, rcx
    rdi = t83;

    // 0x142264507: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5060;

    // 0x142264513: mov rax, qword ptr [rbp - 0x98]
    rax = v5243;

    // 0x14226451a: sub rax, r10
    rax = t84;

    // 0x14226451d: sub rax, r9
    rax = v6820;

    // 0x142264520: sub rax, rdi
    rax = v6828;

    // 0x14226452d: add rdi, rax
    rdi = t85;

    // 0x142264530: mov rax, rdi
    rax = v6846;

    // 0x14226453d: imul r15, qword ptr [rbp - 0x30]
    r15 = t86;

    // 0x14226454c: add rdi, r15
    rdi = t87;

    // 0x142264553: sub r15, rdi
    r15 = v6858;

    // 0x142264560: add rsi, r15
    rsi = t88;

    // 0x14226456b: sub r15, rsi
    r15 = v6876;

    // 0x142264578: add r12, r15
    r12 = t89;

    // 0x14226457f: sub r15, r12
    r15 = v6909;

    // 0x14226458c: add r13, r15
    r13 = t90;

    // 0x142264593: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5214;

    // 0x14226459f: sub r15, r13
    r15 = v6931;

    // 0x1422645ac: add r9, r15
    r9 = t91;

    // 0x1422645b3: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3697;

    // 0x1422645cc: add rax, rsi
    rax = v6992;

    // 0x1422645eb: add r14, rdx
    r14 = v7014;

    // 0x1422645f2: add r14, rax
    r14 = v7004;

    // 0x14226460a: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3723;

    // 0x142264611: sub rax, r11
    rax = t92;

    // 0x14226461e: add rsi, rax
    rsi = t93;

    // 0x142264621: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4380;

    // 0x142264629: mov rax, qword ptr [rbp - 0xe0]
    rax = v3710;

    // 0x142264642: add rdx, rax
    rdx = v7090;

    // 0x14226464f: imul r14, rax
    r14 = t94;

    // 0x142264661: add r14, rax
    r14 = v7112;

    // 0x142264664: mov r8, qword ptr [rbp - 0x18]
    r8 = v4614;

    // 0x14226466c: add rdx, r14
    rdx = v7102;

    // 0x14226466f: sub rax, r14
    rax = v7118;

    // 0x142264672: mov r14, qword ptr [rbp - 0x60]
    r14 = v6420;

    // 0x14226467a: add rax, rdx
    rax = v7136;

    // 0x14226468e: imul rax, r11
    rax = t95;

    // 0x142264692: sub rax, rsi
    rax = v7179;

    // 0x142264699: add rax, rsi
    rax = v7086;

    // 0x14226469c: add r11, rax
    r11 = v7064;

    // 0x1422646a6: add rax, r11
    rax = v7203;

    // 0x1422646b0: mov rax, qword ptr [rbp - 0x48]
    rax = v5659;

    // 0x1422646b4: sub rax, r10
    rax = t96;

    // 0x1422646b7: sub rax, qword ptr [rbp - 0x58]
    rax = v7244;

    // 0x1422646bb: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6803;

    // 0x1422646bf: sub rax, rsi
    rax = v7252;

    // 0x1422646c2: mov r8, qword ptr [rbp - 8]
    r8 = v6955;

    // 0x1422646c6: sub rax, r8
    rax = v7262;

    // 0x1422646c9: mov rcx, rax
    rcx = v7272;

    // 0x1422646d6: add rax, rcx
    rax = t97;

    // 0x1422646d9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6765;

    // 0x1422646dd: add rcx, qword ptr [rbp - 0x80]
    rcx = t98;

    // 0x1422646e1: add rcx, rsi
    rcx = v7294;

    // 0x1422646e4: add rcx, r8
    rcx = v7302;

    // 0x1422646e7: mov rsi, rcx
    rsi = v7310;

    // 0x1422646f4: add rcx, rsi
    rcx = t99;

    // 0x1422646f7: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5590;

    // 0x1422646ff: add rcx, rax
    rcx = v7322;

    // 0x142264709: sub r15, r9
    r15 = v6970;

    // 0x142264716: add rax, r15
    rax = t100;

    // 0x14226471d: add rdi, qword ptr [rbp - 0xe8]
    rdi = v3600;

    // 0x142264724: add rdi, qword ptr [rbp - 0x30]
    rdi = v7377;

    // 0x142264728: add rdi, r12
    rdi = v7385;

    // 0x14226472b: add rdi, r13
    rdi = v7393;

    // 0x14226472e: add rdi, r9
    rdi = v7401;

    // 0x142264731: add rdi, rax
    rdi = v7409;

    // 0x14226473e: add rax, rdi
    rax = t101;

    // 0x142264741: add rax, qword ptr [rbp - 0x40]
    rax = t102;

    // 0x142264745: mov r12, rbx
    r12 = v6558;

    // 0x14226474f: pop rbp
    rbp = v2057;

    // 0x14041783d: mov rsp, r12
    rsp = v7443;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6034;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6331;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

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
    r9 = v6442;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6539;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v6664;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7036;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7158;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7223;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14041784d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t103;
    *(uint8_t*)0x7fff001fee4e = t104;
    *(uint8_t*)0x7fff001fee4d = t105;
    *(uint8_t*)0x7fff001fee4c = t106;
    *(uint8_t*)0x7fff001fee4b = t107;
    *(uint8_t*)0x7fff001fee4a = t108;
    *(uint8_t*)0x7fff001fee49 = t109;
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
    *(uint8_t*)0x7fff001fee77 = t110;
    *(uint8_t*)0x7fff001fee76 = t111;
    *(uint8_t*)0x7fff001fee75 = t112;
    *(uint8_t*)0x7fff001fee74 = t113;
    *(uint8_t*)0x7fff001fee73 = t114;
    *(uint8_t*)0x7fff001fee72 = t115;
    *(uint8_t*)0x7fff001fee71 = t116;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t117;
    *(uint8_t*)0x7fff001fee96 = t118;
    *(uint8_t*)0x7fff001fee95 = t119;
    *(uint8_t*)0x7fff001fee94 = t120;
    *(uint8_t*)0x7fff001fee93 = t121;
    *(uint8_t*)0x7fff001fee92 = t122;
    *(uint8_t*)0x7fff001fee91 = t123;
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
    *(uint8_t*)0x7fff001feecf = t124;
    *(uint8_t*)0x7fff001feece = t125;
    *(uint8_t*)0x7fff001feecd = t126;
    *(uint8_t*)0x7fff001feecc = t127;
    *(uint8_t*)0x7fff001feecb = t128;
    *(uint8_t*)0x7fff001feeca = t129;
    *(uint8_t*)0x7fff001feec9 = t130;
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
    *(uint8_t*)0x7fff001fee27 = t131;
    *(uint8_t*)0x7fff001fee26 = t132;
    *(uint8_t*)0x7fff001fee25 = t133;
    *(uint8_t*)0x7fff001fee24 = t134;
    *(uint8_t*)0x7fff001fee23 = t135;
    *(uint8_t*)0x7fff001fee22 = t136;
    *(uint8_t*)0x7fff001fee21 = t137;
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
    *(uint8_t*)0x7fff001fef2f = t138;
    *(uint8_t*)0x7fff001fef2e = t139;
    *(uint8_t*)0x7fff001fef2d = t140;
    *(uint8_t*)0x7fff001fef2c = t141;
    *(uint8_t*)0x7fff001fef2b = t142;
    *(uint8_t*)0x7fff001fef2a = t143;
    *(uint8_t*)0x7fff001fef29 = t144;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t145;
    *(uint8_t*)0x7fff001fef3e = t146;
    *(uint8_t*)0x7fff001fef3d = t147;
    *(uint8_t*)0x7fff001fef3c = t148;
    *(uint8_t*)0x7fff001fef3b = t149;
    *(uint8_t*)0x7fff001fef3a = t150;
    *(uint8_t*)0x7fff001fef39 = t151;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t152;
    *(uint8_t*)0x7fff001fef46 = t153;
    *(uint8_t*)0x7fff001fef45 = t154;
    *(uint8_t*)0x7fff001fef44 = t155;
    *(uint8_t*)0x7fff001fef43 = t156;
    *(uint8_t*)0x7fff001fef42 = t157;
    *(uint8_t*)0x7fff001fef41 = t158;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t159;
    *(uint8_t*)0x7fff001fef66 = t160;
    *(uint8_t*)0x7fff001fef65 = t161;
    *(uint8_t*)0x7fff001fef64 = t162;
    *(uint8_t*)0x7fff001fef63 = t163;
    *(uint8_t*)0x7fff001fef62 = t164;
    *(uint8_t*)0x7fff001fef61 = t165;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t166;
    *(uint8_t*)0x7fff001fef96 = t167;
    *(uint8_t*)0x7fff001fef95 = t168;
    *(uint8_t*)0x7fff001fef94 = t169;
    *(uint8_t*)0x7fff001fef93 = t170;
    *(uint8_t*)0x7fff001fef92 = t171;
    *(uint8_t*)0x7fff001fef91 = t172;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t173;
    *(uint8_t*)0x7fff001fef9e = t174;
    *(uint8_t*)0x7fff001fef9d = t175;
    *(uint8_t*)0x7fff001fef9c = t176;
    *(uint8_t*)0x7fff001fef9b = t177;
    *(uint8_t*)0x7fff001fef9a = t178;
    *(uint8_t*)0x7fff001fef99 = t179;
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
    *(uint8_t*)0x7fff001fefb7 = t180;
    *(uint8_t*)0x7fff001fefb6 = t181;
    *(uint8_t*)0x7fff001fefb5 = t182;
    *(uint8_t*)0x7fff001fefb4 = t183;
    *(uint8_t*)0x7fff001fefb3 = t184;
    *(uint8_t*)0x7fff001fefb2 = t185;
    *(uint8_t*)0x7fff001fefb1 = t186;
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

    // 0x140432450: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14010b29b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14010b2ac: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1422637e9: push rbp
    *(uint8_t*)0x7fff001fee37 = t159;
    *(uint8_t*)0x7fff001fee36 = t160;
    *(uint8_t*)0x7fff001fee35 = t161;
    *(uint8_t*)0x7fff001fee34 = t162;
    *(uint8_t*)0x7fff001fee33 = t163;
    *(uint8_t*)0x7fff001fee32 = t164;
    *(uint8_t*)0x7fff001fee31 = t165;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1422637fc: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x142263827: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xd77a1fbae4e637c3;

    // 0x14226383a: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xd77a1fbae4e637c4;

    // 0x14226383d: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x54;
    *(uint8_t*)0x7fff001fedce = 0x9a;
    *(uint8_t*)0x7fff001fedcd = 0x70;
    *(uint8_t*)0x7fff001fedcc = 0x60;
    *(uint8_t*)0x7fff001fedcb = 0x18;
    *(uint8_t*)0x7fff001fedca = 0x83;
    *(uint8_t*)0x7fff001fedc9 = 0x6;
    *(uint64_t*)0x7fff001fedc8 = v2807;

    // 0x142263848: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2858;

    // 0x142263854: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t187;
    *(uint8_t*)0x7fff001fedd6 = t188;
    *(uint8_t*)0x7fff001fedd5 = t189;
    *(uint8_t*)0x7fff001fedd4 = t190;
    *(uint8_t*)0x7fff001fedd3 = t191;
    *(uint8_t*)0x7fff001fedd2 = t192;
    *(uint8_t*)0x7fff001fedd1 = t193;
    *(uint64_t*)0x7fff001fedd0 = v2873;

    // 0x142263862: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2888;

    // 0x142263887: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x938a37fb0c722042;

    // 0x14226389e: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2946;

    // 0x1422638dd: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x142263941: cmp rsi, rdi
    *(bytes<0>*)<sym> = v3161;

    // 0x14226394a: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142263a0b: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v3245;

    // 0x142263a12: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3445;

    // 0x142263a5e: cmp r12, rax
    *(bytes<0>*)<sym> = t194;

    // 0x142263a69: and ecx, edx
    *(bytes<0>*)<sym> = t195;

    // 0x142263a6b: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t196;
    *(uint8_t*)0x7fff001fee06 = t197;
    *(uint8_t*)0x7fff001fee05 = t198;
    *(uint8_t*)0x7fff001fee04 = t199;
    *(uint8_t*)0x7fff001fee03 = t200;
    *(uint8_t*)0x7fff001fee02 = t201;
    *(uint8_t*)0x7fff001fee01 = t202;
    *(uint64_t*)0x7fff001fee00 = v3565;

    // 0x142263a7d: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v3311;

    // 0x142263a88: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t203;
    *(uint8_t*)0x7fff001fed4e = t204;
    *(uint8_t*)0x7fff001fed4d = t205;
    *(uint8_t*)0x7fff001fed4c = t206;
    *(uint8_t*)0x7fff001fed4b = t207;
    *(uint8_t*)0x7fff001fed4a = t208;
    *(uint8_t*)0x7fff001fed49 = t209;
    *(uint64_t*)0x7fff001fed48 = v3600;

    // 0x142263a92: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xd3;
    *(uint8_t*)0x7fff001fedb6 = 0x36;
    *(uint8_t*)0x7fff001fedb5 = 0x21;
    *(uint8_t*)0x7fff001fedb4 = 0xbc;
    *(uint8_t*)0x7fff001fedb3 = 0x45;
    *(uint8_t*)0x7fff001fedb2 = 0x6f;
    *(uint8_t*)0x7fff001fedb1 = 0xe7;
    *(uint64_t*)0x7fff001fedb0 = v3619;

    // 0x142263a9a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t210;
    *(uint8_t*)0x7fff001fed86 = t211;
    *(uint8_t*)0x7fff001fed85 = t212;
    *(uint8_t*)0x7fff001fed84 = t213;
    *(uint8_t*)0x7fff001fed83 = t214;
    *(uint8_t*)0x7fff001fed82 = t215;
    *(uint8_t*)0x7fff001fed81 = t216;
    *(uint64_t*)0x7fff001fed80 = v3632;

    // 0x142263aa5: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t217;
    *(uint8_t*)0x7fff001fed76 = t218;
    *(uint8_t*)0x7fff001fed75 = t219;
    *(uint8_t*)0x7fff001fed74 = t220;
    *(uint8_t*)0x7fff001fed73 = t221;
    *(uint8_t*)0x7fff001fed72 = t222;
    *(uint8_t*)0x7fff001fed71 = t223;
    *(uint64_t*)0x7fff001fed70 = v3645;

    // 0x142263ab0: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3658;

    // 0x142263abb: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t224;
    *(uint8_t*)0x7fff001fed6e = t225;
    *(uint8_t*)0x7fff001fed6d = t226;
    *(uint8_t*)0x7fff001fed6c = t227;
    *(uint8_t*)0x7fff001fed6b = t228;
    *(uint8_t*)0x7fff001fed6a = t229;
    *(uint8_t*)0x7fff001fed69 = t230;
    *(uint64_t*)0x7fff001fed68 = v3671;

    // 0x142263ac9: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3684;

    // 0x142263ad4: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3697;

    // 0x142263ae2: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t231;
    *(uint8_t*)0x7fff001fed56 = t232;
    *(uint8_t*)0x7fff001fed55 = t233;
    *(uint8_t*)0x7fff001fed54 = t234;
    *(uint8_t*)0x7fff001fed53 = t235;
    *(uint8_t*)0x7fff001fed52 = t236;
    *(uint8_t*)0x7fff001fed51 = t237;
    *(uint64_t*)0x7fff001fed50 = v3710;

    // 0x142263af0: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t238;
    *(uint8_t*)0x7fff001fed5e = t239;
    *(uint8_t*)0x7fff001fed5d = t240;
    *(uint8_t*)0x7fff001fed5c = t241;
    *(uint8_t*)0x7fff001fed5b = t242;
    *(uint8_t*)0x7fff001fed5a = t243;
    *(uint8_t*)0x7fff001fed59 = t244;
    *(uint64_t*)0x7fff001fed58 = v3723;

    // 0x142263b01: mov qword ptr [rax + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x55;
    *(uint8_t*)0x7fff001ff00e = 0x36;
    *(uint8_t*)0x7fff001ff00d = 0x4e;
    *(uint8_t*)0x7fff001ff00c = 0x53;
    *(uint8_t*)0x7fff001ff00b = 0x23;
    *(uint8_t*)0x7fff001ff00a = 0xe6;
    *(uint8_t*)0x7fff001ff009 = 0xc6;
    *(uint64_t*)0x7fff001ff008 = v3468;

    // 0x142263b31: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3787;

    // 0x142263c63: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142263ca8: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v4228;

    // 0x142263cb6: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t245;
    *(uint8_t*)0x7fff001fed7e = t246;
    *(uint8_t*)0x7fff001fed7d = t247;
    *(uint8_t*)0x7fff001fed7c = t248;
    *(uint8_t*)0x7fff001fed7b = t249;
    *(uint8_t*)0x7fff001fed7a = t250;
    *(uint8_t*)0x7fff001fed79 = t251;
    *(uint64_t*)0x7fff001fed78 = v4258;

    // 0x142263ce9: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x92;
    *(uint8_t*)0x7fff001fed8e = 0x7a;
    *(uint8_t*)0x7fff001fed8d = 0xb;
    *(uint8_t*)0x7fff001fed8c = 0x25;
    *(uint8_t*)0x7fff001fed8b = 0xf1;
    *(uint8_t*)0x7fff001fed8a = 0xf6;
    *(uint8_t*)0x7fff001fed89 = 0xc8;
    *(uint64_t*)0x7fff001fed88 = v4325;

    // 0x142263d1f: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4380;

    // 0x142263dee: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4614;

    // 0x142263e3a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x55e0b2e1bfcf5d;

    // 0x142263e6f: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v4773;

    // 0x142263e7d: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0xa5;
    *(uint8_t*)0x7fff001fed96 = 0xc9;
    *(uint8_t*)0x7fff001fed95 = 0x96;
    *(uint8_t*)0x7fff001fed94 = 0x17;
    *(uint8_t*)0x7fff001fed93 = 0x38;
    *(uint8_t*)0x7fff001fed92 = 0xdd;
    *(uint8_t*)0x7fff001fed91 = 0x93;
    *(uint64_t*)0x7fff001fed90 = v4802;

    // 0x142263f5f: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5060;

    // 0x142263fab: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142263fde: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5214;

    // 0x142263fec: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x33;
    *(uint8_t*)0x7fff001fed9e = 0xeb;
    *(uint8_t*)0x7fff001fed9d = 0xa3;
    *(uint8_t*)0x7fff001fed9c = 0xf7;
    *(uint8_t*)0x7fff001fed9b = 0x2b;
    *(uint8_t*)0x7fff001fed9a = 0xa9;
    *(uint8_t*)0x7fff001fed99 = 0x9c;
    *(uint64_t*)0x7fff001fed98 = v5243;

    // 0x14226410c: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5573;

    // 0x142264121: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5590;

    // 0x142264151: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0xf;
    *(uint8_t*)0x7fff001fedee = 0x9c;
    *(uint8_t*)0x7fff001feded = 0xd5;
    *(uint8_t*)0x7fff001fedec = 0x2d;
    *(uint8_t*)0x7fff001fedeb = 0x28;
    *(uint8_t*)0x7fff001fedea = 0x52;
    *(uint8_t*)0x7fff001fede9 = 0xc4;
    *(uint64_t*)0x7fff001fede8 = v5659;

    // 0x14226418f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t252;
    *(uint8_t*)0x7fff001fedf6 = t253;
    *(uint8_t*)0x7fff001fedf5 = t254;
    *(uint8_t*)0x7fff001fedf4 = t255;
    *(uint8_t*)0x7fff001fedf3 = t256;
    *(uint8_t*)0x7fff001fedf2 = t257;
    *(uint8_t*)0x7fff001fedf1 = t258;
    *(uint64_t*)0x7fff001fedf0 = v5759;

    // 0x142264296: mov qword ptr [rcx], rax
    *(uint8_t*)0x7fff001fee47 = t252;
    *(uint8_t*)0x7fff001fee46 = t253;
    *(uint8_t*)0x7fff001fee45 = t254;
    *(uint8_t*)0x7fff001fee44 = t255;
    *(uint8_t*)0x7fff001fee43 = t256;
    *(uint8_t*)0x7fff001fee42 = t257;
    *(uint8_t*)0x7fff001fee41 = t258;
    *(uint64_t*)0x7fff001fee40 = v5759;

    // 0x142264299: mov qword ptr [rcx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t259;
    *(uint8_t*)0x7fff001fee4e = t260;
    *(uint8_t*)0x7fff001fee4d = t261;
    *(uint8_t*)0x7fff001fee4c = t262;
    *(uint8_t*)0x7fff001fee4b = t263;
    *(uint8_t*)0x7fff001fee4a = t264;
    *(uint8_t*)0x7fff001fee49 = t265;
    *(uint64_t*)0x7fff001fee48 = v6034;

    // 0x142264324: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t266;
    *(uint8_t*)0x7fff001fedfe = t267;
    *(uint8_t*)0x7fff001fedfd = t268;
    *(uint8_t*)0x7fff001fedfc = t269;
    *(uint8_t*)0x7fff001fedfb = t270;
    *(uint8_t*)0x7fff001fedfa = t271;
    *(uint8_t*)0x7fff001fedf9 = t272;
    *(uint64_t*)0x7fff001fedf8 = v6162;

    // 0x142264384: mov qword ptr [rsi + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t273;
    *(uint8_t*)0x7fff001fee76 = t274;
    *(uint8_t*)0x7fff001fee75 = t275;
    *(uint8_t*)0x7fff001fee74 = t276;
    *(uint8_t*)0x7fff001fee73 = t277;
    *(uint8_t*)0x7fff001fee72 = t278;
    *(uint8_t*)0x7fff001fee71 = t279;
    *(uint64_t*)0x7fff001fee70 = v6331;

    // 0x1422643dd: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6420;

    // 0x1422643e8: mov qword ptr [rsi + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t280;
    *(uint8_t*)0x7fff001fef2e = t281;
    *(uint8_t*)0x7fff001fef2d = t282;
    *(uint8_t*)0x7fff001fef2c = t283;
    *(uint8_t*)0x7fff001fef2b = t284;
    *(uint8_t*)0x7fff001fef2a = t285;
    *(uint8_t*)0x7fff001fef29 = t286;
    *(uint64_t*)0x7fff001fef28 = v6442;

    // 0x142264415: mov qword ptr [rsi + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t287;
    *(uint8_t*)0x7fff001fef36 = t288;
    *(uint8_t*)0x7fff001fef35 = t289;
    *(uint8_t*)0x7fff001fef34 = t290;
    *(uint8_t*)0x7fff001fef33 = t291;
    *(uint8_t*)0x7fff001fef32 = t292;
    *(uint8_t*)0x7fff001fef31 = t293;
    *(uint64_t*)0x7fff001fef30 = v6539;

    // 0x14226448c: mov qword ptr [rbx + 0x108], rdx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v6664;

    // 0x1422644ef: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t294;
    *(uint8_t*)0x7fff001fedfe = t295;
    *(uint8_t*)0x7fff001fedfd = t296;
    *(uint8_t*)0x7fff001fedfc = t297;
    *(uint8_t*)0x7fff001fedfb = t298;
    *(uint8_t*)0x7fff001fedfa = t299;
    *(uint8_t*)0x7fff001fedf9 = t300;
    *(uint64_t*)0x7fff001fedf8 = v6765;

    // 0x1422644f6: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6761;

    // 0x14226450f: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6803;

    // 0x142264567: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6894;

    // 0x14226459b: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6955;

    // 0x1422645f5: mov qword ptr [rbx + 0x128], r14
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7036;

    // 0x14226467d: mov qword ptr [rbx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t301;
    *(uint8_t*)0x7fff001fef9e = t302;
    *(uint8_t*)0x7fff001fef9d = t303;
    *(uint8_t*)0x7fff001fef9c = t304;
    *(uint8_t*)0x7fff001fef9b = t305;
    *(uint8_t*)0x7fff001fef9a = t306;
    *(uint8_t*)0x7fff001fef99 = t307;
    *(uint64_t*)0x7fff001fef98 = v7158;

    // 0x1422646a9: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t308;
    *(uint8_t*)0x7fff001fefb6 = t309;
    *(uint8_t*)0x7fff001fefb5 = t310;
    *(uint8_t*)0x7fff001fefb4 = t311;
    *(uint8_t*)0x7fff001fefb3 = t312;
    *(uint8_t*)0x7fff001fefb2 = t313;
    *(uint8_t*)0x7fff001fefb1 = t314;
    *(uint64_t*)0x7fff001fefb0 = v7223;

    // 0x142264702: mov qword ptr [rbx + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t315;
    *(uint8_t*)0x7fff001fefde = t316;
    *(uint8_t*)0x7fff001fefdd = t317;
    *(uint8_t*)0x7fff001fefdc = t318;
    *(uint8_t*)0x7fff001fefdb = t319;
    *(uint8_t*)0x7fff001fefda = t320;
    *(uint8_t*)0x7fff001fefd9 = t321;
    *(uint64_t*)0x7fff001fefd8 = v7336;

    // 0x140417840: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x78;
    *(uint64_t*)0x7fff001fee38 = 0x140417845;

    // 0x14041784d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x78;
    *(uint64_t*)0x7fff001feff8 = 0x140417851;

    // 0x55364e5323e6c66c: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t322;
    *(uint8_t*)0x55364e5323e6c66c = t322;

    // 0x55364e5323e6c66e: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t323;
    *(uint8_t*)0x55364e5323e6c66c = t323;

    // 0x55364e5323e6c670: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t324;
    *(uint8_t*)0x55364e5323e6c66c = t324;

    // 0x55364e5323e6c672: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t325;
    *(uint8_t*)0x55364e5323e6c66c = t325;

    // 0x55364e5323e6c674: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t326;
    *(uint8_t*)0x55364e5323e6c66c = t326;

    // 0x55364e5323e6c676: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t327;
    *(uint8_t*)0x55364e5323e6c66c = t327;

    // 0x55364e5323e6c678: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t328;
    *(uint8_t*)0x55364e5323e6c66c = t328;

    // 0x55364e5323e6c67a: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t329;
    *(uint8_t*)0x55364e5323e6c66c = t329;

    // 0x55364e5323e6c67c: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t330;
    *(uint8_t*)0x55364e5323e6c66c = t330;

    // 0x55364e5323e6c67e: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t331;
    *(uint8_t*)0x55364e5323e6c66c = t331;

    // 0x55364e5323e6c680: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t332;
    *(uint8_t*)0x55364e5323e6c66c = t332;

    // 0x55364e5323e6c682: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t333;
    *(uint8_t*)0x55364e5323e6c66c = t333;

    // 0x55364e5323e6c684: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t334;
    *(uint8_t*)0x55364e5323e6c66c = t334;

    // 0x55364e5323e6c686: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t335;
    *(uint8_t*)0x55364e5323e6c66c = t335;

    // 0x55364e5323e6c688: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t336;
    *(uint8_t*)0x55364e5323e6c66c = t336;

    // 0x55364e5323e6c68a: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t337;
    *(uint8_t*)0x55364e5323e6c66c = t337;

    // 0x55364e5323e6c68c: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t338;
    *(uint8_t*)0x55364e5323e6c66c = t338;

    // 0x55364e5323e6c68e: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t339;
    *(uint8_t*)0x55364e5323e6c66c = t339;

    // 0x55364e5323e6c690: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t340;
    *(uint8_t*)0x55364e5323e6c66c = t340;

    // 0x55364e5323e6c692: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t341;
    *(uint8_t*)0x55364e5323e6c66c = t341;

    // 0x55364e5323e6c694: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t342;
    *(uint8_t*)0x55364e5323e6c66c = t342;

    // 0x55364e5323e6c696: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t343;
    *(uint8_t*)0x55364e5323e6c66c = t343;

    // 0x55364e5323e6c698: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t344;
    *(uint8_t*)0x55364e5323e6c66c = t344;

    // 0x55364e5323e6c69a: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t345;
    *(uint8_t*)0x55364e5323e6c66c = t345;

    // 0x55364e5323e6c69c: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t346;
    *(uint8_t*)0x55364e5323e6c66c = t346;

    // 0x55364e5323e6c69e: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t347;
    *(uint8_t*)0x55364e5323e6c66c = t347;

    // 0x55364e5323e6c6a0: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t348;
    *(uint8_t*)0x55364e5323e6c66c = t348;

    // 0x55364e5323e6c6a2: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t349;
    *(uint8_t*)0x55364e5323e6c66c = t349;

    // 0x55364e5323e6c6a4: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t350;
    *(uint8_t*)0x55364e5323e6c66c = t350;

    // 0x55364e5323e6c6a6: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t351;
    *(uint8_t*)0x55364e5323e6c66c = t351;

    // 0x55364e5323e6c6a8: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t352;
    *(uint8_t*)0x55364e5323e6c66c = t352;

    // 0x55364e5323e6c6aa: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t353;
    *(uint8_t*)0x55364e5323e6c66c = t353;

    // 0x55364e5323e6c6ac: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t354;
    *(uint8_t*)0x55364e5323e6c66c = t354;

    // 0x55364e5323e6c6ae: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t355;
    *(uint8_t*)0x55364e5323e6c66c = t355;

    // 0x55364e5323e6c6b0: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t356;
    *(uint8_t*)0x55364e5323e6c66c = t356;

    // 0x55364e5323e6c6b2: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t357;
    *(uint8_t*)0x55364e5323e6c66c = t357;

    // 0x55364e5323e6c6b4: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t358;
    *(uint8_t*)0x55364e5323e6c66c = t358;

    // 0x55364e5323e6c6b6: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t359;
    *(uint8_t*)0x55364e5323e6c66c = t359;

    // 0x55364e5323e6c6b8: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t360;
    *(uint8_t*)0x55364e5323e6c66c = t360;

    // 0x55364e5323e6c6ba: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t361;
    *(uint8_t*)0x55364e5323e6c66c = t361;

    // 0x55364e5323e6c6bc: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t362;
    *(uint8_t*)0x55364e5323e6c66c = t362;

    // 0x55364e5323e6c6be: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t363;
    *(uint8_t*)0x55364e5323e6c66c = t363;

    // 0x55364e5323e6c6c0: add byte ptr [rax], al
    *(uint8_t*)0x55364e5323e6c66c = t364;
    *(uint8_t*)0x55364e5323e6c66c = t364;
```
