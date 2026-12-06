# Devirtualized pseudocode — chain driver_140450672

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140450672` |
| seed | `0xe1ebb5e7c0ff6ca6` |
| insns_emulated | `4000` |
| expected_insns | `1231` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc3e20ee417b3f271` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1200 |
| raw mem_writes | 6766 |
| stmts after lifting | 7966 |
| constant-only writes before fold | 6989 |
| constant-only writes after fold  | 6989 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 6291 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0xc3e20ee417b3dda7
   rcx = 0xa991e937b476d3ed
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xc3e20ee417b3f273
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2058), 0x0)
    t2 = (v2942 - v2940)
    t3 = (v2954 + v2944)
    t4 = (v2969 + v2961)
    t5 = zext<?>(v2999)
    t6 = concat(extract<63:8>(v3000), 0x0)
    t7 = -(v3009)
    t8 = (v3024 - v2992)
    t9 = (v3053 + v3043)
   t10 = (v3077 + v3043)
   t11 = (v3107 * v3092)
   t12 = (v3084 + v3114)
   t13 = (v3134 + v3126)
   t14 = (v2992 + v3011)
   t15 = (v3174 + v2944)
   t16 = (v3189 + v3181)
   t17 = (v3201 + v2944)
   t18 = (v3208 - v3229)
   t19 = (v3241 + v3233)
   t20 = (v3114 - v2940)
   t21 = (v3278 + v3251)
   t22 = (v3285 - v3229)
   t23 = (v3229 + v2940)
   t24 = (v3334 + v3326)
   t25 = (v5230 ^ v5226)
   t26 = (v5232 * v5226)
   t27 = (v5243 >> 0x3c)
   t28 = (v5269 >> 0xc)
   t29 = zext<?>(v5280)
   t30 = (v5273 >> (zext<64>(extract<7:0>(v5245)) & 0x3f))
   t31 = (v5283 ^ v5239)
   t32 = (v5290 * v5226)
   t33 = (v5303 ^ v5301)
   t34 = (v5307 * v5301)
   t35 = (v5318 >> 0x3c)
   t36 = (v5327 >> 0xc)
   t37 = zext<?>(v5338)
   t38 = (v5331 >> (zext<64>(extract<7:0>(v5320)) & 0x3f))
   t39 = (v5341 ^ v5314)
   t40 = (v5348 * v5301)
   t41 = (v5355 ^ v5297)
   t42 = (v5366 ^ v5359)
   t43 = (v5377 ^ v5375)
   t44 = (v5379 * v5375)
   t45 = (v5390 >> 0x3c)
   t46 = (v5399 >> 0xc)
   t47 = zext<?>(v5410)
   t48 = (v5403 >> (zext<64>(extract<7:0>(v5392)) & 0x3f))
   t49 = (v5413 ^ v5386)
   t50 = (v5420 * v5375)
   t51 = (v5427 ^ v5297)
   t52 = (v5438 ^ v5431)
   t53 = (v5440 | v5368)
   t54 = concat(0x69fcc87b46307e, ((v5492 == 1) ? 0x1 : 0x0))
   t55 = (v5498 ^ v5496)
   t56 = (v5500 * v5496)
   t57 = (v5511 >> 0x3c)
   t58 = (v5520 >> 0xc)
   t59 = zext<?>(v5531)
   t60 = (v5524 >> (zext<64>(extract<7:0>(v5513)) & 0x3f))
   t61 = (v5534 ^ v5507)
   t62 = (v5548 * v5496)
   t63 = (v5555 ^ v5297)
   t64 = concat(0x0, ((v5581 == 1) ? 0x1 : 0x0))
   t65 = (v5589 ^ v5587)
   t66 = (v5591 * v5587)
   t67 = (v5602 >> 0x3c)
   t68 = (v5611 >> 0xc)
   t69 = zext<?>(v5622)
   t70 = (v5615 >> (zext<64>(extract<7:0>(v5604)) & 0x3f))
   t71 = (v5625 ^ v5598)
   t72 = (v5652 * v5587)
   t73 = (v5659 ^ v5297)
   t74 = (v5681 - v5218)
   t75 = (v5712 + v5691)
   t76 = (v6277 * v6279)
   t77 = (v6285 * v6279)
   t78 = (v6494 - v6487)
   t79 = (v6504 + v6496)
   t80 = concat(extract<63:8>(v6496), 0x1)
   t81 = concat(extract<63:8>(v6496), 0x95)
   t82 = (v6539 + v6506)
   t83 = (v6914 * v4134)
   t84 = (v6506 - v6549)
   t85 = (v6916 + v6920)
   t86 = (v6487 + v2919)
   t87 = (v6944 + v6549)
   t88 = (v6982 + v6974)
   t89 = (v7028 * v7030)
   t90 = (v7070 * v7072)
   t91 = -(v7101)
   t92 = (v7117 * v7101)
   t93 = (v7916 * v7918)
   t94 = concat(extract<63:8>(v7918), 0x7)
   t95 = concat(extract<63:8>(v7930), 0x94)
   t96 = concat(extract<63:8>(v7930), 0x95)
   t97 = (v8084 * v8086)
   t98 = (v8230 * v8232)
   t99 = (v8463 - v8461)
  t100 = (v8692 + v8465)
  t101 = extract<63:56>(v2048)
  t102 = extract<55:48>(v2048)
  t103 = extract<47:40>(v2048)
  t104 = extract<39:32>(v2048)
  t105 = extract<31:24>(v2048)
  t106 = extract<23:16>(v2048)
  t107 = extract<15:8>(v2048)
  t108 = extract<63:56>(v2050)
  t109 = extract<55:48>(v2050)
  t110 = extract<47:40>(v2050)
  t111 = extract<39:32>(v2050)
  t112 = extract<31:24>(v2050)
  t113 = extract<23:16>(v2050)
  t114 = extract<15:8>(v2050)
  t115 = extract<63:56>(v2054)
  t116 = extract<55:48>(v2054)
  t117 = extract<47:40>(v2054)
  t118 = extract<39:32>(v2054)
  t119 = extract<31:24>(v2054)
  t120 = extract<23:16>(v2054)
  t121 = extract<15:8>(v2054)
  t122 = extract<63:56>(v2058)
  t123 = extract<55:48>(v2058)
  t124 = extract<47:40>(v2058)
  t125 = extract<39:32>(v2058)
  t126 = extract<31:24>(v2058)
  t127 = extract<23:16>(v2058)
  t128 = extract<15:8>(v2058)
  t129 = extract<63:56>(v2056)
  t130 = extract<55:48>(v2056)
  t131 = extract<47:40>(v2056)
  t132 = extract<39:32>(v2056)
  t133 = extract<31:24>(v2056)
  t134 = extract<23:16>(v2056)
  t135 = extract<15:8>(v2056)
  t136 = extract<63:56>(v2051)
  t137 = extract<55:48>(v2051)
  t138 = extract<47:40>(v2051)
  t139 = extract<39:32>(v2051)
  t140 = extract<31:24>(v2051)
  t141 = extract<23:16>(v2051)
  t142 = extract<15:8>(v2051)
  t143 = extract<63:56>(v2053)
  t144 = extract<55:48>(v2053)
  t145 = extract<47:40>(v2053)
  t146 = extract<39:32>(v2053)
  t147 = extract<31:24>(v2053)
  t148 = extract<23:16>(v2053)
  t149 = extract<15:8>(v2053)
  t150 = extract<63:56>(v2055)
  t151 = extract<55:48>(v2055)
  t152 = extract<47:40>(v2055)
  t153 = extract<39:32>(v2055)
  t154 = extract<31:24>(v2055)
  t155 = extract<23:16>(v2055)
  t156 = extract<15:8>(v2055)
  t157 = extract<63:56>(v2057)
  t158 = extract<55:48>(v2057)
  t159 = extract<47:40>(v2057)
  t160 = extract<39:32>(v2057)
  t161 = extract<31:24>(v2057)
  t162 = extract<23:16>(v2057)
  t163 = extract<15:8>(v2057)
  t164 = extract<63:56>(v2403)
  t165 = extract<55:48>(v2403)
  t166 = extract<47:40>(v2403)
  t167 = extract<39:32>(v2403)
  t168 = extract<31:24>(v2403)
  t169 = extract<23:16>(v2403)
  t170 = extract<15:8>(v2403)
  t171 = extract<63:56>(v2059)
  t172 = extract<55:48>(v2059)
  t173 = extract<47:40>(v2059)
  t174 = extract<39:32>(v2059)
  t175 = extract<31:24>(v2059)
  t176 = extract<23:16>(v2059)
  t177 = extract<15:8>(v2059)
  t178 = extract<63:56>(v2049)
  t179 = extract<55:48>(v2049)
  t180 = extract<47:40>(v2049)
  t181 = extract<39:32>(v2049)
  t182 = extract<31:24>(v2049)
  t183 = extract<23:16>(v2049)
  t184 = extract<15:8>(v2049)
  t185 = extract<63:56>(v2971)
  t186 = extract<55:48>(v2971)
  t187 = extract<47:40>(v2971)
  t188 = extract<39:32>(v2971)
  t189 = extract<31:24>(v2971)
  t190 = extract<23:16>(v2971)
  t191 = extract<15:8>(v2971)
  t192 = extract<31:0>(v2892)
  t193 = extract<63:56>(v2919)
  t194 = extract<55:48>(v2919)
  t195 = extract<47:40>(v2919)
  t196 = extract<39:32>(v2919)
  t197 = extract<31:24>(v2919)
  t198 = extract<23:16>(v2919)
  t199 = extract<15:8>(v2919)
  t200 = extract<63:56>(v3024)
  t201 = extract<55:48>(v3024)
  t202 = extract<47:40>(v3024)
  t203 = extract<39:32>(v3024)
  t204 = extract<31:24>(v3024)
  t205 = extract<23:16>(v3024)
  t206 = extract<15:8>(v3024)
  t207 = extract<63:56>(v3092)
  t208 = extract<55:48>(v3092)
  t209 = extract<47:40>(v3092)
  t210 = extract<39:32>(v3092)
  t211 = extract<31:24>(v3092)
  t212 = extract<23:16>(v3092)
  t213 = extract<15:8>(v3092)
  t214 = extract<63:56>(v3307)
  t215 = extract<55:48>(v3307)
  t216 = extract<47:40>(v3307)
  t217 = extract<39:32>(v3307)
  t218 = extract<31:24>(v3307)
  t219 = extract<23:16>(v3307)
  t220 = extract<15:8>(v3307)
  t221 = extract<63:56>(v3336)
  t222 = extract<55:48>(v3336)
  t223 = extract<47:40>(v3336)
  t224 = extract<39:32>(v3336)
  t225 = extract<31:24>(v3336)
  t226 = extract<23:16>(v3336)
  t227 = extract<15:8>(v3336)
  t228 = extract<63:56>(v4121)
  t229 = extract<55:48>(v4121)
  t230 = extract<47:40>(v4121)
  t231 = extract<39:32>(v4121)
  t232 = extract<31:24>(v4121)
  t233 = extract<23:16>(v4121)
  t234 = extract<15:8>(v4121)
  t235 = extract<63:56>(v4134)
  t236 = extract<55:48>(v4134)
  t237 = extract<47:40>(v4134)
  t238 = extract<39:32>(v4134)
  t239 = extract<31:24>(v4134)
  t240 = extract<23:16>(v4134)
  t241 = extract<15:8>(v4134)
  t242 = extract<63:56>(v4160)
  t243 = extract<55:48>(v4160)
  t244 = extract<47:40>(v4160)
  t245 = extract<39:32>(v4160)
  t246 = extract<31:24>(v4160)
  t247 = extract<23:16>(v4160)
  t248 = extract<15:8>(v4160)
  t249 = extract<63:56>(v4173)
  t250 = extract<55:48>(v4173)
  t251 = extract<47:40>(v4173)
  t252 = extract<39:32>(v4173)
  t253 = extract<31:24>(v4173)
  t254 = extract<23:16>(v4173)
  t255 = extract<15:8>(v4173)
  t256 = extract<63:56>(v4188)
  t257 = extract<55:48>(v4188)
  t258 = extract<47:40>(v4188)
  t259 = extract<39:32>(v4188)
  t260 = extract<31:24>(v4188)
  t261 = extract<23:16>(v4188)
  t262 = extract<15:8>(v4188)
  t263 = extract<63:56>(v4227)
  t264 = extract<55:48>(v4227)
  t265 = extract<47:40>(v4227)
  t266 = extract<39:32>(v4227)
  t267 = extract<31:24>(v4227)
  t268 = extract<23:16>(v4227)
  t269 = extract<15:8>(v4227)
  t270 = extract<63:56>(v4266)
  t271 = extract<55:48>(v4266)
  t272 = extract<47:40>(v4266)
  t273 = extract<39:32>(v4266)
  t274 = extract<31:24>(v4266)
  t275 = extract<23:16>(v4266)
  t276 = extract<15:8>(v4266)
  t277 = extract<31:0>(v5245)
  t278 = extract<31:0>(v5320)
  t279 = extract<31:0>(v5392)
  t280 = extract<31:0>(v5513)
  t281 = (v5559 - v5566)
  t282 = extract<31:0>(v5604)
  t283 = extract<63:56>(v5663)
  t284 = extract<55:48>(v5663)
  t285 = extract<47:40>(v5663)
  t286 = extract<39:32>(v5663)
  t287 = extract<31:24>(v5663)
  t288 = extract<23:16>(v5663)
  t289 = extract<15:8>(v5663)
  t290 = extract<63:56>(v6998)
  t291 = extract<55:48>(v6998)
  t292 = extract<47:40>(v6998)
  t293 = extract<39:32>(v6998)
  t294 = extract<31:24>(v6998)
  t295 = extract<23:16>(v6998)
  t296 = extract<15:8>(v6998)
  t297 = extract<63:56>(v7051)
  t298 = extract<55:48>(v7051)
  t299 = extract<47:40>(v7051)
  t300 = extract<39:32>(v7051)
  t301 = extract<31:24>(v7051)
  t302 = extract<23:16>(v7051)
  t303 = extract<15:8>(v7051)
  t304 = extract<63:56>(v7082)
  t305 = extract<55:48>(v7082)
  t306 = extract<47:40>(v7082)
  t307 = extract<39:32>(v7082)
  t308 = extract<31:24>(v7082)
  t309 = extract<23:16>(v7082)
  t310 = extract<15:8>(v7082)
  t311 = extract<63:56>(v7764)
  t312 = extract<55:48>(v7764)
  t313 = extract<47:40>(v7764)
  t314 = extract<39:32>(v7764)
  t315 = extract<31:24>(v7764)
  t316 = extract<23:16>(v7764)
  t317 = extract<15:8>(v7764)
  t318 = extract<63:56>(v7777)
  t319 = extract<55:48>(v7777)
  t320 = extract<47:40>(v7777)
  t321 = extract<39:32>(v7777)
  t322 = extract<31:24>(v7777)
  t323 = extract<23:16>(v7777)
  t324 = extract<15:8>(v7777)
  t325 = extract<63:56>(v7790)
  t326 = extract<55:48>(v7790)
  t327 = extract<47:40>(v7790)
  t328 = extract<39:32>(v7790)
  t329 = extract<31:24>(v7790)
  t330 = extract<23:16>(v7790)
  t331 = extract<15:8>(v7790)
  t332 = extract<63:56>(v7143)
  t333 = extract<55:48>(v7143)
  t334 = extract<47:40>(v7143)
  t335 = extract<39:32>(v7143)
  t336 = extract<31:24>(v7143)
  t337 = extract<23:16>(v7143)
  t338 = extract<15:8>(v7143)
  t339 = extract<63:56>(v7930)
  t340 = extract<55:48>(v7930)
  t341 = extract<47:40>(v7930)
  t342 = extract<39:32>(v7930)
  t343 = extract<31:24>(v7930)
  t344 = extract<23:16>(v7930)
  t345 = extract<15:8>(v7930)
  t346 = extract<63:56>(v8096)
  t347 = extract<55:48>(v8096)
  t348 = extract<47:40>(v8096)
  t349 = extract<39:32>(v8096)
  t350 = extract<31:24>(v8096)
  t351 = extract<23:16>(v8096)
  t352 = extract<15:8>(v8096)
  t353 = extract<63:56>(v9001)
  t354 = extract<55:48>(v9001)
  t355 = extract<47:40>(v9001)
  t356 = extract<39:32>(v9001)
  t357 = extract<31:24>(v9001)
  t358 = extract<23:16>(v9001)
  t359 = extract<15:8>(v9001)
  t360 = extract<63:56>(v8977)
  t361 = extract<55:48>(v8977)
  t362 = extract<47:40>(v8977)
  t363 = extract<39:32>(v8977)
  t364 = extract<31:24>(v8977)
  t365 = extract<23:16>(v8977)
  t366 = extract<15:8>(v8977)
  t367 = extract<63:56>(v8999)
  t368 = extract<55:48>(v8999)
  t369 = extract<47:40>(v8999)
  t370 = extract<39:32>(v8999)
  t371 = extract<31:24>(v8999)
  t372 = extract<23:16>(v8999)
  t373 = extract<15:8>(v8999)
  t374 = extract<63:56>(v8985)
  t375 = extract<55:48>(v8985)
  t376 = extract<47:40>(v8985)
  t377 = extract<39:32>(v8985)
  t378 = extract<31:24>(v8985)
  t379 = extract<23:16>(v8985)
  t380 = extract<15:8>(v8985)
  t381 = extract<63:56>(v9017)
  t382 = extract<55:48>(v9017)
  t383 = extract<47:40>(v9017)
  t384 = extract<39:32>(v9017)
  t385 = extract<31:24>(v9017)
  t386 = extract<23:16>(v9017)
  t387 = extract<15:8>(v9017)
  t388 = extract<63:56>(v9007)
  t389 = extract<55:48>(v9007)
  t390 = extract<47:40>(v9007)
  t391 = extract<39:32>(v9007)
  t392 = extract<31:24>(v9007)
  t393 = extract<23:16>(v9007)
  t394 = extract<15:8>(v9007)
  t395 = extract<63:56>(v9015)
  t396 = extract<55:48>(v9015)
  t397 = extract<47:40>(v9015)
  t398 = extract<39:32>(v9015)
  t399 = extract<31:24>(v9015)
  t400 = extract<23:16>(v9015)
  t401 = extract<15:8>(v9015)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a0afc5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14116b1c5: mov rbp, rsp
    rbp = v2809;

    // 0x14116b1cf: mov r14, qword ptr [r12 + 0x1b0]
    r14 = v2770;

    // 0x14116b20b: mov r11, rdx
    r11 = v2878;

    // 0x14116b21b: setb sil
    rsi = t1;

    // 0x14116b235: mov r9, rdx
    r9 = v2915;

    // 0x14116b238: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x14116b25b: mov rax, rdx
    rax = v2919;

    // 0x14116b25e: sub rax, r15
    rax = t2;

    // 0x14116b26e: add rcx, rax
    rcx = t3;

    // 0x14116b27b: add rdi, rcx
    rdi = t4;

    // 0x14116b28f: mov ecx, esi
    rcx = t5;

    // 0x14116b291: or cl, r9b
    rcx = t6;

    // 0x14116b294: mov rsi, rdx
    rsi = v2919;

    // 0x14116b297: mov r8, rdx
    r8 = v2919;

    // 0x14116b2a1: neg rsi
    rsi = t7;

    // 0x14116b2ab: sub rsi, rbx
    rsi = t8;

    // 0x14116b2bb: add rdx, rsi
    rdx = t9;

    // 0x14116b2d2: add rdi, rsi
    rdi = t10;

    // 0x14116b2d5: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x14116b2eb: imul rcx, rsi
    rcx = t11;

    // 0x14116b2ef: add rdi, rcx
    rdi = t12;

    // 0x14116b2f2: sub rdi, rdx
    rdi = v3118;

    // 0x14116b2ff: add rsi, rdi
    rsi = t13;

    // 0x14116b302: add rbx, r8
    rbx = t14;

    // 0x14116b305: add rbx, rdx
    rbx = v3144;

    // 0x14116b30c: add rbx, rsi
    rbx = v3152;

    // 0x14116b31c: add rsi, rax
    rsi = t15;

    // 0x14116b329: add rdx, rsi
    rdx = t16;

    // 0x14116b339: add rsi, rax
    rsi = t17;

    // 0x14116b33c: mov rdi, r11
    rdi = v2880;

    // 0x14116b343: imul rdx, r11
    rdx = v3191;

    // 0x14116b347: sub rsi, rdx
    rsi = t18;

    // 0x14116b354: add rax, rsi
    rax = t19;

    // 0x14116b357: sub rcx, r15
    rcx = t20;

    // 0x14116b35a: mov rsi, r10
    rsi = v2938;

    // 0x14116b372: add r11, rcx
    r11 = t21;

    // 0x14116b375: sub r11, rdx
    r11 = t22;

    // 0x14116b378: lea rcx, [rdx + r15]
    rcx = t23;

    // 0x14116b380: add rcx, rax
    rcx = v3301;

    // 0x14116b387: sub r11, rax
    r11 = v3293;

    // 0x14116b394: add rax, r11
    rax = t24;

    // 0x14116b39b: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14116b3d3: imul rdx, rdi
    rdx = v3384;

    // 0x14116b3ef: add r8, rdx
    r8 = v3409;

    // 0x14116b40c: mov rsi, r14
    rsi = v2831;

    // 0x14116b426: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14116b449: add rcx, rdx
    rcx = v3526;

    // 0x14116b453: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v2755;

    // 0x14116b46c: mov r11, r14
    r11 = v3557;

    // 0x14116b476: mov rdx, r11
    rdx = v3581;

    // 0x14116b483: mov r15, r11
    r15 = v3581;

    // 0x14116b49d: mov r13, r14
    r13 = v3557;

    // 0x14116b4a7: mov rdx, r13
    rdx = v3649;

    // 0x14116b4ae: mov rdi, r13
    rdi = v3649;

    // 0x14116b4c9: mov r11, r14
    r11 = v3557;

    // 0x14116b4d3: mov rsi, r11
    rsi = v3697;

    // 0x14116b4da: mov rdx, r11
    rdx = v3697;

    // 0x14116b4f9: mov r11, qword ptr [rbp - 0x40]
    r11 = v2971;

    // 0x14116b501: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3336;

    // 0x14116b56b: mov r12, r14
    r12 = v3557;

    // 0x14116b575: mov rdx, r12
    rdx = v3916;

    // 0x14116b57c: mov rdi, r12
    rdi = v3916;

    // 0x14116b5c0: mov rdx, r14
    rdx = v4012;

    // 0x14116b5c7: mov rdi, r14
    rdi = v4012;

    // 0x14116b5fc: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2673;

    // 0x14116b603: mov rsi, qword ptr [rcx]
    rsi = v2710;

    // 0x14116b60d: mov rsi, qword ptr [rcx + 8]
    rsi = v2048;

    // 0x14116b618: mov rsi, qword ptr [rcx + 0x30]
    rsi = v2050;

    // 0x14116b62b: mov rsi, qword ptr [rcx + 0x88]
    rsi = v2058;

    // 0x14116b636: mov rsi, qword ptr [rcx + 0xe8]
    rsi = v2051;

    // 0x14116b644: mov r9, qword ptr [rcx + 0xf0]
    r9 = v2406;

    // 0x14116b64b: mov rsi, qword ptr [rcx + 0xf8]
    rsi = v2053;

    // 0x14116b675: mov rsi, qword ptr [rcx + 0x150]
    rsi = v2403;

    // 0x14116b69f: mov rsi, qword ptr [rcx + 0x170]
    rsi = v2049;

    // 0x14116b6ad: mov rsi, qword ptr [rcx + 0x198]
    rsi = v2729;

    // 0x14116b6bb: mov rcx, qword ptr [rcx + 0x1a0]
    rcx = v2742;

    // 0x14116b6d0: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3261;

    // 0x14116b6ea: mov r12, rdx
    r12 = v4335;

    // 0x14116b6f7: mov r15, r9
    r15 = v4186;

    // 0x14116b6fa: xor r15, r10
    r15 = v4339;

    // 0x14116b701: mov rdx, r15
    rdx = v4350;

    // 0x14116b708: mov r14, r15
    r14 = v4350;

    // 0x14116b734: mov rdi, r9
    rdi = v4186;

    // 0x14116b737: xor rdi, rsi
    rdi = v4398;

    // 0x14116b73e: mov rdx, rdi
    rdx = v4409;

    // 0x14116b745: mov r8, rdi
    r8 = v4409;

    // 0x14116b78a: mov rdi, r9
    rdi = v4186;

    // 0x14116b78d: xor rdi, rsi
    rdi = v4500;

    // 0x14116b794: mov rdx, rdi
    rdx = v4522;

    // 0x14116b79b: mov rbx, rdi
    rbx = v4522;

    // 0x14116b7a8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3307;

    // 0x14116b7ac: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3771;

    // 0x14116b7c8: mov rdi, r9
    rdi = v4186;

    // 0x14116b7cb: xor rdi, rsi
    rdi = v4579;

    // 0x14116b7d2: mov rdx, rdi
    rdx = v4590;

    // 0x14116b7d9: mov r9, rdi
    r9 = v4590;

    // 0x14116b827: mov r10, r14
    r10 = v4559;

    // 0x14116b82a: xor r10, r8
    r10 = v4693;

    // 0x14116b831: mov rdx, r10
    rdx = v4704;

    // 0x14116b838: mov r15, qword ptr [rbp - 0x98]
    r15 = v2831;

    // 0x14116b846: mov rdi, r10
    rdi = v4704;

    // 0x14116b867: mov rbx, r14
    rbx = v4559;

    // 0x14116b86a: xor rbx, r9
    rbx = v4774;

    // 0x14116b871: mov rdx, rbx
    rdx = v4785;

    // 0x14116b878: mov rsi, rbx
    rsi = v4785;

    // 0x14116b8a0: mov r9, r14
    r9 = v4559;

    // 0x14116b8a3: xor r9, r8
    r9 = v4847;

    // 0x14116b8aa: mov rdx, r9
    rdx = v4858;

    // 0x14116b8b1: mov r10, r9
    r10 = v4858;

    // 0x14116b8e2: mov r11, qword ptr [rbp - 0x30]
    r11 = v3850;

    // 0x14116b8ea: mov rdi, r15
    rdi = v4717;

    // 0x14116b8f8: mov r12, r15
    r12 = v4717;

    // 0x14116b8fb: mov r15, qword ptr [rbp - 0x18]
    r15 = v2880;

    // 0x14116b910: sub rdi, r11
    rdi = v4972;

    // 0x14116b913: imul rdi, r8
    rdi = v4974;

    // 0x14116b92b: mov r9, r14
    r9 = v4559;

    // 0x14116b92e: xor r9, r8
    r9 = v4995;

    // 0x14116b935: mov rdx, r9
    rdx = v5017;

    // 0x14116b93c: mov r10, r9
    r10 = v5017;

    // 0x14116b950: mov r8, r15
    r8 = v4952;

    // 0x14116b974: mov r10, rdx
    r10 = v5093;

    // 0x14116b985: mov r9, r14
    r9 = v4559;

    // 0x14116b988: xor r9, r8
    r9 = v5113;

    // 0x14116b98f: mov rdx, r9
    rdx = v5124;

    // 0x14116b996: mov rbx, r9
    rbx = v5124;

    // 0x14116b9b4: add rdi, r11
    rdi = v4982;

    // 0x14116b9b7: mov rax, rbx
    rax = v5168;

    // 0x14116b9ce: add r13, rdi
    r13 = v5186;

    // 0x14116b9db: mov r10, qword ptr [rbp - 0x48]
    r10 = v3092;

    // 0x14116b9df: mov r8, r10
    r8 = v5228;

    // 0x14116b9e2: xor r8, rsi
    r8 = t25;

    // 0x14116b9e5: imul r8, rsi
    r8 = t26;

    // 0x14116b9e9: mov rdx, r8
    rdx = v5239;

    // 0x14116b9ec: shr rdx, 0x3c
    rdx = t27;

    // 0x14116b9f7: mov rdi, r8
    rdi = v5239;

    // 0x14116b9fc: shr rdi, cl
    rdi = t28;

    // 0x14116b9ff: mov ecx, edx
    rcx = t29;

    // 0x14116ba01: shr rdi, cl
    rdi = t30;

    // 0x14116ba04: xor rdi, r8
    rdi = t31;

    // 0x14116ba07: imul rdi, rsi
    rdi = t32;

    // 0x14116ba15: mov r8, r10
    r8 = v5228;

    // 0x14116ba18: mov r9, r10
    r9 = v5228;

    // 0x14116ba1b: xor r8, rsi
    r8 = t33;

    // 0x14116ba1e: imul r8, rsi
    r8 = t34;

    // 0x14116ba22: mov rdx, r8
    rdx = v5314;

    // 0x14116ba25: shr rdx, 0x3c
    rdx = t35;

    // 0x14116ba29: mov r10, r8
    r10 = v5314;

    // 0x14116ba2e: shr r10, cl
    r10 = t36;

    // 0x14116ba31: mov ecx, edx
    rcx = t37;

    // 0x14116ba33: shr r10, cl
    r10 = t38;

    // 0x14116ba36: xor r10, r8
    r10 = t39;

    // 0x14116ba39: imul r10, rsi
    r10 = t40;

    // 0x14116ba3d: xor r10, rdi
    r10 = t41;

    // 0x14116ba4a: xor r8, r10
    r8 = t42;

    // 0x14116ba57: mov r10, r9
    r10 = v5305;

    // 0x14116ba5a: xor r10, rsi
    r10 = t43;

    // 0x14116ba5d: imul r10, rsi
    r10 = t44;

    // 0x14116ba61: mov rdx, r10
    rdx = v5386;

    // 0x14116ba64: shr rdx, 0x3c
    rdx = t45;

    // 0x14116ba68: mov r11, r10
    r11 = v5386;

    // 0x14116ba6d: shr r11, cl
    r11 = t46;

    // 0x14116ba70: mov ecx, edx
    rcx = t47;

    // 0x14116ba72: shr r11, cl
    r11 = t48;

    // 0x14116ba75: xor r11, r10
    r11 = t49;

    // 0x14116ba78: imul r11, rsi
    r11 = t50;

    // 0x14116ba7c: xor r11, rdi
    r11 = t51;

    // 0x14116ba89: xor rcx, r11
    rcx = t52;

    // 0x14116ba8f: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2917;

    // 0x14116baae: mov r14, r10
    r14 = v5481;

    // 0x14116bab1: or rcx, r8
    rcx = t53;

    // 0x14116bab4: sete bl
    rbx = t54;

    // 0x14116bac1: mov r10, r9
    r10 = v5305;

    // 0x14116bac4: xor r10, r8
    r10 = t55;

    // 0x14116bac7: imul r10, r8
    r10 = t56;

    // 0x14116bacb: mov rdx, r10
    rdx = v5507;

    // 0x14116bace: shr rdx, 0x3c
    rdx = t57;

    // 0x14116bad2: mov r11, r10
    r11 = v5507;

    // 0x14116bad7: shr r11, cl
    r11 = t58;

    // 0x14116bada: mov ecx, edx
    rcx = t59;

    // 0x14116badc: shr r11, cl
    r11 = t60;

    // 0x14116bae2: xor r11, r10
    r11 = t61;

    // 0x14116bae5: imul r11, r8
    r11 = t62;

    // 0x14116bae9: xor r11, rdi
    r11 = t63;

    // 0x14116bafb: sete dl
    rdx = t64;

    // 0x14116bafe: mov rsi, rdx
    rsi = v5583;

    // 0x14116bb0b: mov r10, r9
    r10 = v5305;

    // 0x14116bb0e: xor r10, r8
    r10 = t65;

    // 0x14116bb11: imul r10, r8
    r10 = t66;

    // 0x14116bb15: mov rdx, r10
    rdx = v5598;

    // 0x14116bb18: shr rdx, 0x3c
    rdx = t67;

    // 0x14116bb1c: mov r11, r10
    r11 = v5598;

    // 0x14116bb21: shr r11, cl
    r11 = t68;

    // 0x14116bb24: mov ecx, edx
    rcx = t69;

    // 0x14116bb26: shr r11, cl
    r11 = t70;

    // 0x14116bb32: xor r11, r10
    r11 = t71;

    // 0x14116bb35: imul r11, r8
    r11 = t72;

    // 0x14116bb39: xor r11, rdi
    r11 = t73;

    // 0x14116bb43: mov rax, r11
    rax = v5663;

    // 0x14116bb46: sub rax, r13
    rax = t74;

    // 0x14116bb49: sub rax, r14
    rax = v5683;

    // 0x14116bb4c: mov rdi, r14
    rdi = v5485;

    // 0x14116bb5d: add r9, rax
    r9 = t75;

    // 0x14116bb6a: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4201;

    // 0x14116bb71: mov r11, r15
    r11 = v5724;

    // 0x14116bb74: xor r11, r10
    r11 = v5722;

    // 0x14116bb7b: mov rdx, r11
    rdx = v5735;

    // 0x14116bb82: mov rsi, r12
    rsi = v4950;

    // 0x14116bb8b: mov r8, r11
    r8 = v5735;

    // 0x14116bba5: mov r14, r15
    r14 = v5724;

    // 0x14116bba8: xor r14, rbx
    r14 = v5794;

    // 0x14116bbaf: mov rdx, r14
    rdx = v5805;

    // 0x14116bbb6: mov r11, r14
    r11 = v5805;

    // 0x14116bbdb: mov rbx, r15
    rbx = v5724;

    // 0x14116bbde: xor rbx, r10
    rbx = v5860;

    // 0x14116bbe5: mov rdx, rbx
    rdx = v5871;

    // 0x14116bbec: mov r14, rbx
    r14 = v5871;

    // 0x14116bc24: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2938;

    // 0x14116bc2f: add r10, r13
    r10 = v5218;

    // 0x14116bc5a: mov rdi, r15
    rdi = v5724;

    // 0x14116bc5d: xor r15, r14
    r15 = v6001;

    // 0x14116bc64: mov rdx, r15
    rdx = v6012;

    // 0x14116bc6b: mov r12, r15
    r12 = v6012;

    // 0x14116bc97: mov rsi, rdx
    rsi = v6087;

    // 0x14116bca4: xor rdi, r14
    rdi = v6091;

    // 0x14116bcab: mov rdx, rdi
    rdx = v6100;

    // 0x14116bcb2: mov r12, rdi
    r12 = v6100;

    // 0x14116bcd5: mov rax, r12
    rax = v6153;

    // 0x14116bcdb: sub rax, qword ptr [rbp - 0x58]
    rax = v6173;

    // 0x14116bcdf: sub rax, r9
    rax = v6181;

    // 0x14116bce2: sub rax, r11
    rax = v6189;

    // 0x14116bcf9: add r10, r11
    r10 = v6215;

    // 0x14116bd0d: mov r8, rsi
    r8 = v6135;

    // 0x14116bd14: add rax, rcx
    rax = v6233;

    // 0x14116bd25: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4121;

    // 0x14116bd2c: imul rax, rdx
    rax = t76;

    // 0x14116bd3a: imul rcx, rdx
    rcx = t77;

    // 0x14116bd3e: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4385;

    // 0x14116bd45: sub rdx, rdi
    rdx = v6279;

    // 0x14116bd58: or rsi, qword ptr [rbp - 0x30]
    rsi = v5093;

    // 0x14116bd64: add rdi, rsi
    rdi = v6339;

    // 0x14116bd67: mov r13, qword ptr [rbp - 0x38]
    r13 = v4559;

    // 0x14116bd6b: sub r13, rdi
    r13 = v6351;

    // 0x14116bd73: add rsi, r13
    rsi = v6361;

    // 0x14116bd76: sub rdx, rsi
    rdx = v6293;

    // 0x14116bd79: sub rax, rdi
    rax = v6281;

    // 0x14116bd7c: sub rax, r13
    rax = v6381;

    // 0x14116bd7f: sub rcx, rdi
    rcx = v6287;

    // 0x14116bd82: sub rcx, r13
    rcx = v6397;

    // 0x14116bd85: add r13, rdi
    r13 = v6343;

    // 0x14116bd88: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5634;

    // 0x14116bd90: sub rax, rdx
    rax = v6389;

    // 0x14116bd93: sub rcx, rdx
    rcx = v6405;

    // 0x14116bd96: add r13, rdx
    r13 = v6423;

    // 0x14116bd9e: sub rcx, rax
    rcx = v6435;

    // 0x14116bda1: add r13, rax
    r13 = v6451;

    // 0x14116bda8: add r13, rcx
    r13 = v6471;

    // 0x14116bdb5: mov r8, qword ptr [rbp - 0x98]
    r8 = v2831;

    // 0x14116bdbf: mov rax, qword ptr [rbp - 0x88]
    rax = v3024;

    // 0x14116bdc6: sub rax, rsi
    rax = t78;

    // 0x14116bdd3: add r11, rax
    r11 = t79;

    // 0x14116bdd6: mov al, byte ptr [rbp - 1]
    rax = t80;

    // 0x14116bdd9: or al, r9b
    rax = t81;

    // 0x14116bde4: or r9, rdi
    r9 = v6525;

    // 0x14116bde7: mov rax, qword ptr [rbp - 0x60]
    rax = v4134;

    // 0x14116bdeb: add rax, r11
    rax = t82;

    // 0x14116bdee: imul r9, rax
    r9 = v6541;

    // 0x14116bdf2: mov r14, qword ptr [rbp - 0x50]
    r14 = v4309;

    // 0x14116bdf6: mov rax, r14
    rax = v6553;

    // 0x14116be09: mov r12, qword ptr [rbp - 0xd8]
    r12 = v4322;

    // 0x14116be10: mov rdx, r12
    rdx = v6574;

    // 0x14116be13: sub rdx, r14
    rdx = v6576;

    // 0x14116be29: mov rcx, r14
    rcx = v6553;

    // 0x14116be46: or r12, rdx
    r12 = v6586;

    // 0x14116be53: mov rdi, r12
    rdi = v6677;

    // 0x14116be63: mov rax, rdi
    rax = v6688;

    // 0x14116be69: mov r14, rdx
    r14 = v6700;

    // 0x14116be73: mov rbx, rdi
    rbx = v6706;

    // 0x14116be7a: mov rdx, rdi
    rdx = v6706;

    // 0x14116be81: add rdx, rax
    rdx = v6699;

    // 0x14116be8c: mov r8, rbx
    r8 = v6736;

    // 0x14116bea1: mov r10, r12
    r10 = v6766;

    // 0x14116bea8: mov rcx, r12
    rcx = v6766;

    // 0x14116beaf: add rcx, rdx
    rcx = v6728;

    // 0x14116beb9: add rdi, r15
    rdi = v6762;

    // 0x14116bec0: add r12, rdi
    r12 = v6811;

    // 0x14116bece: mov rax, r8
    rax = v6748;

    // 0x14116bed1: sbb rax, r14
    rax = v6851;

    // 0x14116beda: mov rcx, r10
    rcx = v6836;

    // 0x14116bedd: sbb rcx, r8
    rcx = v6871;

    // 0x14116beea: or rax, r10
    rax = v6836;

    // 0x14116befd: imul rcx, qword ptr [rbp - 0x60]
    rcx = t83;

    // 0x14116bf02: sub r11, r9
    r11 = t84;

    // 0x14116bf05: add rax, r11
    rax = v6920;

    // 0x14116bf08: add rcx, r11
    rcx = t85;

    // 0x14116bf0b: add rsi, qword ptr [rbp - 0x90]
    rsi = t86;

    // 0x14116bf12: add rsi, r9
    rsi = t87;

    // 0x14116bf15: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5975;

    // 0x14116bf1d: sub rcx, rax
    rcx = v6936;

    // 0x14116bf20: add rsi, rax
    rsi = v6952;

    // 0x14116bf2d: add rdi, rsi
    rdi = t88;

    // 0x14116bf30: mov rax, qword ptr [rbp - 0x20]
    rax = v6135;

    // 0x14116bf38: add rdi, rcx
    rdi = v6984;

    // 0x14116bf42: mov rsi, rax
    rsi = v6992;

    // 0x14116bf45: mov rdi, rax
    rdi = v6992;

    // 0x14116bf48: or rsi, rdx
    rsi = v6960;

    // 0x14116bf55: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3092;

    // 0x14116bf59: imul rax, rcx
    rax = t89;

    // 0x14116bf68: add rax, rcx
    rax = v7030;

    // 0x14116bf79: mov rax, qword ptr [rbp - 0x70]
    rax = v4160;

    // 0x14116bf7d: imul rcx, rax
    rcx = t90;

    // 0x14116bf85: add rcx, rax
    rcx = v7072;

    // 0x14116bf8c: mov rax, qword ptr [rbp - 0xf8]
    rax = v4173;

    // 0x14116bf93: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4309;

    // 0x14116bf97: sub rcx, rax
    rcx = t91;

    // 0x14116bfa8: imul r15, rax
    r15 = t92;

    // 0x14116bfac: add rax, rcx
    rax = v7101;

    // 0x14116bfaf: sub r15, rcx
    r15 = v7119;

    // 0x14116bfb6: add r15, rax
    r15 = v7123;

    // 0x14116bfc3: mov rax, qword ptr [rbp - 0x100]
    rax = v4292;

    // 0x14116bfce: mov r11, rcx
    r11 = v7155;

    // 0x14116bfe3: mov r9, qword ptr [rbp - 0x40]
    r9 = v4186;

    // 0x14116bfe7: add r9, rcx
    r9 = v7163;

    // 0x14116bffb: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4487;

    // 0x14116c004: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4954;

    // 0x14116c008: or rdi, qword ptr [rbp - 0x18]
    rdi = v7225;

    // 0x14116c013: or rdi, qword ptr [rbp - 0x80]
    rdi = v7234;

    // 0x14116c01e: or rdi, rcx
    rdi = v7248;

    // 0x14116c021: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4559;

    // 0x14116c025: mov rsi, rcx
    rsi = v7262;

    // 0x14116c041: mov rdx, rsi
    rdx = v7279;

    // 0x14116c048: add rdx, rax
    rdx = v7273;

    // 0x14116c04b: mov rax, rcx
    rax = v7262;

    // 0x14116c062: mov rcx, r8
    rcx = v7311;

    // 0x14116c069: add rcx, rdx
    rcx = v7292;

    // 0x14116c06c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5093;

    // 0x14116c070: or rdx, qword ptr [rbp - 0x10]
    rdx = v5634;

    // 0x14116c078: or rdi, rdx
    rdi = v7255;

    // 0x14116c07b: imul rdi, r9
    rdi = v7180;

    // 0x14116c089: mov r10, rsi
    r10 = v7279;

    // 0x14116c094: add rsi, rax
    rsi = v7382;

    // 0x14116c09a: mov r11, r10
    r11 = v7411;

    // 0x14116c0a9: mov rax, r11
    rax = v7423;

    // 0x14116c0ac: sbb rax, rdx
    rax = v7438;

    // 0x14116c0b2: mov rbx, r8
    rbx = v7311;

    // 0x14116c0bd: add r8, rsi
    r8 = v7403;

    // 0x14116c0c9: mov rdx, rbx
    rdx = v7482;

    // 0x14116c0cc: sbb rdx, r11
    rdx = v7497;

    // 0x14116c0d6: mov rax, qword ptr [rbp - 0xa8]
    rax = v4385;

    // 0x14116c0dd: mov rcx, rax
    rcx = v7517;

    // 0x14116c0ee: mov r8, rsi
    r8 = v7535;

    // 0x14116c0fc: add r8, rdx
    r8 = v7548;

    // 0x14116c103: mov r9, rcx
    r9 = v7560;

    // 0x14116c10a: add r9, r8
    r9 = v7552;

    // 0x14116c10d: mov r14, r10
    r14 = v7509;

    // 0x14116c117: mov r8, rax
    r8 = v7590;

    // 0x14116c11a: mov r11, rdx
    r11 = v7591;

    // 0x14116c11d: mov rax, rcx
    rax = v7560;

    // 0x14116c128: add rcx, r8
    rcx = v7595;

    // 0x14116c12e: mov rdx, rax
    rdx = v7623;

    // 0x14116c13d: mov r8, rdx
    r8 = v7635;

    // 0x14116c140: sbb r8, r11
    r8 = v7650;

    // 0x14116c147: mov r8, rsi
    r8 = v7535;

    // 0x14116c152: add rsi, rcx
    rsi = v7615;

    // 0x14116c163: mov rax, r8
    rax = v7696;

    // 0x14116c166: sbb rax, rdx
    rax = v7711;

    // 0x14116c169: mov rax, qword ptr [rbp - 0x170]
    rax = v3538;

    // 0x14116c170: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3788;

    // 0x14116c177: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3815;

    // 0x14116c182: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x14116c189: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6258;

    // 0x14116c196: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6998;

    // 0x14116c1a2: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7051;

    // 0x14116c1ab: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7082;

    // 0x14116c1c6: mov rax, rdx
    rax = v7816;

    // 0x14116c1d0: add rax, qword ptr [rbp - 0x50]
    rax = v7163;

    // 0x14116c1d7: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7180;

    // 0x14116c1de: mov r11, qword ptr [rbp - 0x28]
    r11 = v5975;

    // 0x14116c1e6: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7363;

    // 0x14116c1ea: add rsi, rax
    rsi = v7869;

    // 0x14116c1ed: sub rcx, rax
    rcx = v7859;

    // 0x14116c1f0: mov r13, qword ptr [rbp - 0x20]
    r13 = v6135;

    // 0x14116c1f8: add rcx, rsi
    rcx = v7875;

    // 0x14116c20d: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4188;

    // 0x14116c214: imul rax, rcx
    rax = t93;

    // 0x14116c218: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7021;

    // 0x14116c223: add rax, rcx
    rax = v7918;

    // 0x14116c22a: or r10, rbx
    r10 = v7482;

    // 0x14116c22d: mov cl, byte ptr [rbp - 1]
    rcx = t94;

    // 0x14116c23b: mov al, byte ptr [rbp - 2]
    rax = t95;

    // 0x14116c23e: or al, byte ptr [rbp - 3]
    rax = t96;

    // 0x14116c247: or rdi, r13
    rdi = v7983;

    // 0x14116c24a: mov rax, qword ptr [rbp - 0xa0]
    rax = v4201;

    // 0x14116c251: sub rax, r10
    rax = v7997;

    // 0x14116c258: add rax, r10
    rax = v7954;

    // 0x14116c267: or rdx, r8
    rdx = v7696;

    // 0x14116c26d: mov rax, qword ptr [rbp - 0x130]
    rax = v4214;

    // 0x14116c274: sub rax, rdx
    rax = v8051;

    // 0x14116c27b: add rax, rdx
    rax = v8044;

    // 0x14116c290: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4227;

    // 0x14116c297: imul rax, rcx
    rax = t97;

    // 0x14116c29f: add rax, rcx
    rax = v8086;

    // 0x14116c2bb: mov r8, qword ptr [rbp - 0x150]
    r8 = v4253;

    // 0x14116c2cf: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4240;

    // 0x14116c2e9: imul rsi, rdi
    rsi = v8156;

    // 0x14116c2ed: imul rdx, rdi
    rdx = v8148;

    // 0x14116c32b: mov rcx, qword ptr [rbp - 0x160]
    rcx = v4266;

    // 0x14116c332: imul rax, rcx
    rax = t98;

    // 0x14116c336: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4559;

    // 0x14116c33a: sub rcx, rdx
    rcx = v8232;

    // 0x14116c33d: mov r8, qword ptr [rbp - 0x78]
    r8 = v6321;

    // 0x14116c345: add rdx, r8
    rdx = v8250;

    // 0x14116c348: mov rsi, qword ptr [rbp - 0x168]
    rsi = v4147;

    // 0x14116c34f: sub rsi, rdx
    rsi = v8262;

    // 0x14116c352: mov rdi, rdx
    rdi = v8254;

    // 0x14116c35a: add r8, rsi
    r8 = v8274;

    // 0x14116c35d: sub rcx, r8
    rcx = v8240;

    // 0x14116c360: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5634;

    // 0x14116c364: or rdx, r11
    rdx = v7867;

    // 0x14116c36b: sub rax, rdi
    rax = v8234;

    // 0x14116c36e: sub rax, rsi
    rax = v8307;

    // 0x14116c371: add rsi, rdi
    rsi = v8272;

    // 0x14116c374: sub rax, rcx
    rax = v8315;

    // 0x14116c377: add rsi, rcx
    rsi = v8303;

    // 0x14116c37e: add rsi, rax
    rsi = v8347;

    // 0x14116c393: mov rsi, qword ptr [rbp - 0x178]
    rsi = v4279;

    // 0x14116c39a: mov rcx, rsi
    rcx = v8372;

    // 0x14116c3b8: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4108;

    // 0x14116c3bf: mov rax, rdx
    rax = v8429;

    // 0x14116c3c5: mov r8, rsi
    r8 = v8422;

    // 0x14116c3dc: mov r15, qword ptr [rbp - 0x118]
    r15 = v5168;

    // 0x14116c3e3: mov r14, qword ptr [rbp - 0xf0]
    r14 = v5663;

    // 0x14116c3ea: sub r14, r15
    r14 = t99;

    // 0x14116c3f0: mov r13, qword ptr [rbp - 0x188]
    r13 = v3503;

    // 0x14116c3fa: mov r10, qword ptr [rbp - 0x128]
    r10 = v4756;

    // 0x14116c405: add r8, rcx
    r8 = v8441;

    // 0x14116c415: mov r9, qword ptr [rbp - 0x60]
    r9 = v7334;

    // 0x14116c41d: mov rdi, rdx
    rdi = v8483;

    // 0x14116c423: add r8, rsi
    r8 = v8497;

    // 0x14116c426: sub rdi, rsi
    rdi = v8523;

    // 0x14116c429: add rsi, rcx
    rsi = v8493;

    // 0x14116c42c: sub rax, rsi
    rax = v8433;

    // 0x14116c44f: add r8, rsi
    r8 = v8531;

    // 0x14116c452: sub rax, rsi
    rax = v8563;

    // 0x14116c462: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6135;

    // 0x14116c46a: add rsi, r8
    rsi = v8587;

    // 0x14116c489: add rdx, rax
    rdx = v8652;

    // 0x14116c4b0: add rax, r14
    rax = t100;

    // 0x14116c4b3: mov r14, qword ptr [rbp - 0x10]
    r14 = v5634;

    // 0x14116c4c8: add rcx, rax
    rcx = v8710;

    // 0x14116c4f9: add rcx, rsi
    rcx = v8749;

    // 0x14116c4fc: imul rcx, qword ptr [rbp - 0x68]
    rcx = v8751;

    // 0x14116c517: sub rsi, rdi
    rsi = v8763;

    // 0x14116c52c: sub rsi, r8
    rsi = v8779;

    // 0x14116c536: sub rsi, rdx
    rsi = v8801;

    // 0x14116c54a: sub rsi, r9
    rsi = v8821;

    // 0x14116c55e: add rax, r13
    rax = v8481;

    // 0x14116c564: add rax, rdi
    rax = v8873;

    // 0x14116c567: add rax, r8
    rax = v8881;

    // 0x14116c56a: add rax, rdx
    rax = v8889;

    // 0x14116c56d: add rax, r9
    rax = v8897;

    // 0x14116c570: add rax, r10
    rax = v8905;

    // 0x14116c58b: pop rbp
    rbp = v2057;

    // 0x14047a534: mov rsp, r12
    rsp = v7738;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6475;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7764;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7777;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7790;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7143;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7897;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7930;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8011;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8065;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8096;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8351;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140088fcd: mov rsi, rdx
    rsi = v9021;

    // 0x140088fd0: mov rdi, rcx
    rdi = v8965;

    // 0x140088fdd: movabs r8, 0xa991e937b476d3ed
    r8 = 0xa991e937b476d3ed;

    // 0x140088ffb: mov r9, rcx
    r9 = v8965;

    // 0x140088ffe: imul r9, rax
    r9 = 0x0;

    // 0x140089002: mov r15, r9
    r15 = v9161;

    // 0x140089009: mov rcx, r9
    rcx = v9161;

    // 0x140089013: xor r15, r9
    r15 = v9183;

    // 0x14008901a: xor r15, rdi
    r15 = v9197;

    // 0x1400890a0: xor rdi, r8
    rdi = v9153;

    // 0x1400890a3: xor rdi, rdx
    rdi = v9222;

    // 0x1400890b1: sub rax, r15
    rax = v9240;

    // 0x1400890b4: mov rcx, rdi
    rcx = v9229;

    // 0x1400890b7: mov rdx, rsi
    rdx = v9147;

    // 0x1400890be: pop rbx
    rbx = v9015;

    // 0x1400890bf: pop rbp
    rbp = v9007;

    // 0x1400890c0: pop rdi
    rdi = v9017;

    // 0x1400890c1: pop rsi
    rsi = v8985;

    // 0x1400890c2: pop r12
    r12 = v8975;

    // 0x1400890c4: pop r13
    r13 = v8999;

    // 0x1400890c6: pop r14
    r14 = v8977;

    // 0x1400890c8: pop r15
    r15 = v9001;
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t101;
    *(uint8_t*)0x7fff001fee4e = t102;
    *(uint8_t*)0x7fff001fee4d = t103;
    *(uint8_t*)0x7fff001fee4c = t104;
    *(uint8_t*)0x7fff001fee4b = t105;
    *(uint8_t*)0x7fff001fee4a = t106;
    *(uint8_t*)0x7fff001fee49 = t107;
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
    *(uint8_t*)0x7fff001fee77 = t108;
    *(uint8_t*)0x7fff001fee76 = t109;
    *(uint8_t*)0x7fff001fee75 = t110;
    *(uint8_t*)0x7fff001fee74 = t111;
    *(uint8_t*)0x7fff001fee73 = t112;
    *(uint8_t*)0x7fff001fee72 = t113;
    *(uint8_t*)0x7fff001fee71 = t114;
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
    *(uint8_t*)0x7fff001fee97 = t115;
    *(uint8_t*)0x7fff001fee96 = t116;
    *(uint8_t*)0x7fff001fee95 = t117;
    *(uint8_t*)0x7fff001fee94 = t118;
    *(uint8_t*)0x7fff001fee93 = t119;
    *(uint8_t*)0x7fff001fee92 = t120;
    *(uint8_t*)0x7fff001fee91 = t121;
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
    *(uint8_t*)0x7fff001feecf = t122;
    *(uint8_t*)0x7fff001feece = t123;
    *(uint8_t*)0x7fff001feecd = t124;
    *(uint8_t*)0x7fff001feecc = t125;
    *(uint8_t*)0x7fff001feecb = t126;
    *(uint8_t*)0x7fff001feeca = t127;
    *(uint8_t*)0x7fff001feec9 = t128;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t129;
    *(uint8_t*)0x7fff001fee26 = t130;
    *(uint8_t*)0x7fff001fee25 = t131;
    *(uint8_t*)0x7fff001fee24 = t132;
    *(uint8_t*)0x7fff001fee23 = t133;
    *(uint8_t*)0x7fff001fee22 = t134;
    *(uint8_t*)0x7fff001fee21 = t135;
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
    *(uint8_t*)0x7fff001fef2f = t136;
    *(uint8_t*)0x7fff001fef2e = t137;
    *(uint8_t*)0x7fff001fef2d = t138;
    *(uint8_t*)0x7fff001fef2c = t139;
    *(uint8_t*)0x7fff001fef2b = t140;
    *(uint8_t*)0x7fff001fef2a = t141;
    *(uint8_t*)0x7fff001fef29 = t142;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t143;
    *(uint8_t*)0x7fff001fef3e = t144;
    *(uint8_t*)0x7fff001fef3d = t145;
    *(uint8_t*)0x7fff001fef3c = t146;
    *(uint8_t*)0x7fff001fef3b = t147;
    *(uint8_t*)0x7fff001fef3a = t148;
    *(uint8_t*)0x7fff001fef39 = t149;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t150;
    *(uint8_t*)0x7fff001fef46 = t151;
    *(uint8_t*)0x7fff001fef45 = t152;
    *(uint8_t*)0x7fff001fef44 = t153;
    *(uint8_t*)0x7fff001fef43 = t154;
    *(uint8_t*)0x7fff001fef42 = t155;
    *(uint8_t*)0x7fff001fef41 = t156;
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
    *(uint8_t*)0x7fff001fef67 = t157;
    *(uint8_t*)0x7fff001fef66 = t158;
    *(uint8_t*)0x7fff001fef65 = t159;
    *(uint8_t*)0x7fff001fef64 = t160;
    *(uint8_t*)0x7fff001fef63 = t161;
    *(uint8_t*)0x7fff001fef62 = t162;
    *(uint8_t*)0x7fff001fef61 = t163;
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
    *(uint8_t*)0x7fff001fef97 = t164;
    *(uint8_t*)0x7fff001fef96 = t165;
    *(uint8_t*)0x7fff001fef95 = t166;
    *(uint8_t*)0x7fff001fef94 = t167;
    *(uint8_t*)0x7fff001fef93 = t168;
    *(uint8_t*)0x7fff001fef92 = t169;
    *(uint8_t*)0x7fff001fef91 = t170;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t171;
    *(uint8_t*)0x7fff001fef9e = t172;
    *(uint8_t*)0x7fff001fef9d = t173;
    *(uint8_t*)0x7fff001fef9c = t174;
    *(uint8_t*)0x7fff001fef9b = t175;
    *(uint8_t*)0x7fff001fef9a = t176;
    *(uint8_t*)0x7fff001fef99 = t177;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t178;
    *(uint8_t*)0x7fff001fefb6 = t179;
    *(uint8_t*)0x7fff001fefb5 = t180;
    *(uint8_t*)0x7fff001fefb4 = t181;
    *(uint8_t*)0x7fff001fefb3 = t182;
    *(uint8_t*)0x7fff001fefb2 = t183;
    *(uint8_t*)0x7fff001fefb1 = t184;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140450689: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a0afd6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a0afe4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141a0aff6: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141a0b008: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x141a0b01d: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x14116b1c4: push rbp
    *(uint8_t*)0x7fff001fee37 = t157;
    *(uint8_t*)0x7fff001fee36 = t158;
    *(uint8_t*)0x7fff001fee35 = t159;
    *(uint8_t*)0x7fff001fee34 = t160;
    *(uint8_t*)0x7fff001fee33 = t161;
    *(uint8_t*)0x7fff001fee32 = t162;
    *(uint8_t*)0x7fff001fee31 = t163;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14116b1e1: cmp r14, rax
    *(bytes<0>*)<sym> = 0xbe25cb7992a1d39b;

    // 0x14116b1e4: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14116b1f2: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf04735b164e1672d;

    // 0x14116b205: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb6caa52f8d16a32;

    // 0x14116b218: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb6caa52f8d16a31;

    // 0x14116b22f: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf04735b164e1672e;

    // 0x14116b24d: cmp r14, rax
    *(bytes<0>*)<sym> = 0xbe25cb7992a1d39c;

    // 0x14116b27e: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t185;
    *(uint8_t*)0x7fff001fedf6 = t186;
    *(uint8_t*)0x7fff001fedf5 = t187;
    *(uint8_t*)0x7fff001fedf4 = t188;
    *(uint8_t*)0x7fff001fedf3 = t189;
    *(uint8_t*)0x7fff001fedf2 = t190;
    *(uint8_t*)0x7fff001fedf1 = t191;
    *(uint64_t*)0x7fff001fedf0 = v2971;

    // 0x14116b28f: mov ecx, esi
    *(bytes<0>*)<sym> = t192;

    // 0x14116b29a: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t193;
    *(uint8_t*)0x7fff001feda6 = t194;
    *(uint8_t*)0x7fff001feda5 = t195;
    *(uint8_t*)0x7fff001feda4 = t196;
    *(uint8_t*)0x7fff001feda3 = t197;
    *(uint8_t*)0x7fff001feda2 = t198;
    *(uint8_t*)0x7fff001feda1 = t199;
    *(uint64_t*)0x7fff001feda0 = v2919;

    // 0x14116b2a4: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t200;
    *(uint8_t*)0x7fff001fedae = t201;
    *(uint8_t*)0x7fff001fedad = t202;
    *(uint8_t*)0x7fff001fedac = t203;
    *(uint8_t*)0x7fff001fedab = t204;
    *(uint8_t*)0x7fff001fedaa = t205;
    *(uint8_t*)0x7fff001feda9 = t206;
    *(uint64_t*)0x7fff001feda8 = v3024;

    // 0x14116b2da: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t207;
    *(uint8_t*)0x7fff001fedee = t208;
    *(uint8_t*)0x7fff001feded = t209;
    *(uint8_t*)0x7fff001fedec = t210;
    *(uint8_t*)0x7fff001fedeb = t211;
    *(uint8_t*)0x7fff001fedea = t212;
    *(uint8_t*)0x7fff001fede9 = t213;
    *(uint64_t*)0x7fff001fede8 = v3092;

    // 0x14116b33f: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2880;

    // 0x14116b361: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3261;

    // 0x14116b383: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t214;
    *(uint8_t*)0x7fff001fedfe = t215;
    *(uint8_t*)0x7fff001fedfd = t216;
    *(uint8_t*)0x7fff001fedfc = t217;
    *(uint8_t*)0x7fff001fedfb = t218;
    *(uint8_t*)0x7fff001fedfa = t219;
    *(uint8_t*)0x7fff001fedf9 = t220;
    *(uint64_t*)0x7fff001fedf8 = v3307;

    // 0x14116b397: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t221;
    *(uint8_t*)0x7fff001fee26 = t222;
    *(uint8_t*)0x7fff001fee25 = t223;
    *(uint8_t*)0x7fff001fee24 = t224;
    *(uint8_t*)0x7fff001fee23 = t225;
    *(uint8_t*)0x7fff001fee22 = t226;
    *(uint8_t*)0x7fff001fee21 = t227;
    *(uint64_t*)0x7fff001fee20 = v3336;

    // 0x14116b3e7: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2917;

    // 0x14116b40f: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x9b;
    *(uint8_t*)0x7fff001fed9e = 0xc;
    *(uint8_t*)0x7fff001fed9d = 0x97;
    *(uint8_t*)0x7fff001fed9c = 0x19;
    *(uint8_t*)0x7fff001fed9b = 0xa5;
    *(uint8_t*)0x7fff001fed9a = 0x50;
    *(uint8_t*)0x7fff001fed99 = 0x5b;
    *(uint64_t*)0x7fff001fed98 = v2831;

    // 0x14116b42e: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x40;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x3d;
    *(uint64_t*)0x7fff001feca8 = v3503;

    // 0x14116b44c: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x40;
    *(uint8_t*)0x7fff001fecc2 = 0x8;
    *(uint8_t*)0x7fff001fecc1 = 0x8f;
    *(uint64_t*)0x7fff001fecc0 = v3538;

    // 0x14116b45b: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x14116b4f5: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2938;

    // 0x14116b509: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3771;

    // 0x14116b518: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xf0;
    *(uint64_t*)0x7fff001fecf0 = v3788;

    // 0x14116b526: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3815;

    // 0x14116b530: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x64;
    *(uint8_t*)0x7fff001fecb6 = 0x88;
    *(uint8_t*)0x7fff001fecb5 = 0xf;
    *(uint8_t*)0x7fff001fecb4 = 0x38;
    *(uint8_t*)0x7fff001fecb3 = 0x3b;
    *(uint8_t*)0x7fff001fecb2 = 0xfb;
    *(uint8_t*)0x7fff001fecb1 = 0xf1;
    *(uint64_t*)0x7fff001fecb0 = v3830;

    // 0x14116b544: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3850;

    // 0x14116b55d: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3892;

    // 0x14116b5a5: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3983;

    // 0x14116b5f0: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4079;

    // 0x14116b606: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x18;
    *(uint8_t*)0x7fff001fed7e = 0x6e;
    *(uint8_t*)0x7fff001fed7d = 0xd3;
    *(uint8_t*)0x7fff001fed7c = 0x8a;
    *(uint8_t*)0x7fff001fed7b = 0x22;
    *(uint8_t*)0x7fff001fed7a = 0x94;
    *(uint8_t*)0x7fff001fed79 = 0xea;
    *(uint64_t*)0x7fff001fed78 = v4108;

    // 0x14116b611: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t228;
    *(uint8_t*)0x7fff001fed6e = t229;
    *(uint8_t*)0x7fff001fed6d = t230;
    *(uint8_t*)0x7fff001fed6c = t231;
    *(uint8_t*)0x7fff001fed6b = t232;
    *(uint8_t*)0x7fff001fed6a = t233;
    *(uint8_t*)0x7fff001fed69 = t234;
    *(uint64_t*)0x7fff001fed68 = v4121;

    // 0x14116b61c: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t235;
    *(uint8_t*)0x7fff001fedd6 = t236;
    *(uint8_t*)0x7fff001fedd5 = t237;
    *(uint8_t*)0x7fff001fedd4 = t238;
    *(uint8_t*)0x7fff001fedd3 = t239;
    *(uint8_t*)0x7fff001fedd2 = t240;
    *(uint8_t*)0x7fff001fedd1 = t241;
    *(uint64_t*)0x7fff001fedd0 = v4134;

    // 0x14116b624: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x60;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x4;
    *(uint64_t*)0x7fff001fecc8 = v4147;

    // 0x14116b632: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t242;
    *(uint8_t*)0x7fff001fedc6 = t243;
    *(uint8_t*)0x7fff001fedc5 = t244;
    *(uint8_t*)0x7fff001fedc4 = t245;
    *(uint8_t*)0x7fff001fedc3 = t246;
    *(uint8_t*)0x7fff001fedc2 = t247;
    *(uint8_t*)0x7fff001fedc1 = t248;
    *(uint64_t*)0x7fff001fedc0 = v4160;

    // 0x14116b63d: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t249;
    *(uint8_t*)0x7fff001fed3e = t250;
    *(uint8_t*)0x7fff001fed3d = t251;
    *(uint8_t*)0x7fff001fed3c = t252;
    *(uint8_t*)0x7fff001fed3b = t253;
    *(uint8_t*)0x7fff001fed3a = t254;
    *(uint8_t*)0x7fff001fed39 = t255;
    *(uint64_t*)0x7fff001fed38 = v4173;

    // 0x14116b652: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t256;
    *(uint8_t*)0x7fff001fed16 = t257;
    *(uint8_t*)0x7fff001fed15 = t258;
    *(uint8_t*)0x7fff001fed14 = t259;
    *(uint8_t*)0x7fff001fed13 = t260;
    *(uint8_t*)0x7fff001fed12 = t261;
    *(uint8_t*)0x7fff001fed11 = t262;
    *(uint64_t*)0x7fff001fed10 = v4188;

    // 0x14116b660: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4201;

    // 0x14116b66e: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4214;

    // 0x14116b67c: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t263;
    *(uint8_t*)0x7fff001fecee = t264;
    *(uint8_t*)0x7fff001feced = t265;
    *(uint8_t*)0x7fff001fecec = t266;
    *(uint8_t*)0x7fff001feceb = t267;
    *(uint8_t*)0x7fff001fecea = t268;
    *(uint8_t*)0x7fff001fece9 = t269;
    *(uint64_t*)0x7fff001fece8 = v4227;

    // 0x14116b68a: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4240;

    // 0x14116b698: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4253;

    // 0x14116b6a6: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t270;
    *(uint8_t*)0x7fff001fecd6 = t271;
    *(uint8_t*)0x7fff001fecd5 = t272;
    *(uint8_t*)0x7fff001fecd4 = t273;
    *(uint8_t*)0x7fff001fecd3 = t274;
    *(uint8_t*)0x7fff001fecd2 = t275;
    *(uint8_t*)0x7fff001fecd1 = t276;
    *(uint64_t*)0x7fff001fecd0 = v4266;

    // 0x14116b6b4: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x2;
    *(uint8_t*)0x7fff001fecbe = 0x4a;
    *(uint8_t*)0x7fff001fecbd = 0x25;
    *(uint8_t*)0x7fff001fecbc = 0x6a;
    *(uint8_t*)0x7fff001fecbb = 0xbe;
    *(uint8_t*)0x7fff001fecba = 0x8f;
    *(uint8_t*)0x7fff001fecb9 = 0xab;
    *(uint64_t*)0x7fff001fecb8 = v4279;

    // 0x14116b6c2: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0xb9;
    *(uint8_t*)0x7fff001fed35 = 0x39;
    *(uint8_t*)0x7fff001fed34 = 0x84;
    *(uint8_t*)0x7fff001fed33 = 0x2;
    *(uint8_t*)0x7fff001fed32 = 0xc6;
    *(uint8_t*)0x7fff001fed31 = 0x83;
    *(uint64_t*)0x7fff001fed30 = v4292;

    // 0x14116b6d8: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4309;

    // 0x14116b6e0: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4322;

    // 0x14116b723: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4385;

    // 0x14116b775: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4487;

    // 0x14116b786: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v4186;

    // 0x14116b80d: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x9f;
    *(uint8_t*)0x7fff001fed56 = 0xf3;
    *(uint8_t*)0x7fff001fed55 = 0xff;
    *(uint8_t*)0x7fff001fed54 = 0xdd;
    *(uint8_t*)0x7fff001fed53 = 0xf1;
    *(uint8_t*)0x7fff001fed52 = 0x3b;
    *(uint8_t*)0x7fff001fed51 = 0x5e;
    *(uint64_t*)0x7fff001fed50 = v4659;

    // 0x14116b856: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4756;

    // 0x14116b8f2: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x94;

    // 0x14116b902: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4954;

    // 0x14116b927: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4559;

    // 0x14116b963: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd20fcd2f2cbc08a6;

    // 0x14116b977: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5093;

    // 0x14116b9ad: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x69;
    *(uint8_t*)0x7fff001fed1e = 0xfc;
    *(uint8_t*)0x7fff001fed1d = 0xc8;
    *(uint8_t*)0x7fff001fed1c = 0x7b;
    *(uint8_t*)0x7fff001fed1b = 0x46;
    *(uint8_t*)0x7fff001fed1a = 0x30;
    *(uint8_t*)0x7fff001fed19 = 0x7e;
    *(uint64_t*)0x7fff001fed18 = v5168;

    // 0x14116b9ff: mov ecx, edx
    *(bytes<0>*)<sym> = t277;

    // 0x14116ba31: mov ecx, edx
    *(bytes<0>*)<sym> = t278;

    // 0x14116ba70: mov ecx, edx
    *(bytes<0>*)<sym> = t279;

    // 0x14116baa6: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5468;

    // 0x14116bada: mov ecx, edx
    *(bytes<0>*)<sym> = t280;

    // 0x14116baf8: cmp r11, rcx
    *(bytes<0>*)<sym> = t281;

    // 0x14116bb24: mov ecx, edx
    *(bytes<0>*)<sym> = t282;

    // 0x14116bb2e: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5634;

    // 0x14116bb3c: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t283;
    *(uint8_t*)0x7fff001fed46 = t284;
    *(uint8_t*)0x7fff001fed45 = t285;
    *(uint8_t*)0x7fff001fed44 = t286;
    *(uint8_t*)0x7fff001fed43 = t287;
    *(uint8_t*)0x7fff001fed42 = t288;
    *(uint8_t*)0x7fff001fed41 = t289;
    *(uint64_t*)0x7fff001fed40 = v5663;

    // 0x14116bb4f: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v5485;

    // 0x14116bc42: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5975;

    // 0x14116bc91: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x455d9bac0c0390f4;

    // 0x14116bcce: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x10;
    *(uint8_t*)0x7fff001fed66 = 0x51;
    *(uint8_t*)0x7fff001fed65 = 0xed;
    *(uint8_t*)0x7fff001fed64 = 0xac;
    *(uint8_t*)0x7fff001fed63 = 0xac;
    *(uint8_t*)0x7fff001fed62 = 0xd8;
    *(uint8_t*)0x7fff001fed61 = 0xca;
    *(uint64_t*)0x7fff001fed60 = v6153;

    // 0x14116bd10: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6135;

    // 0x14116bd17: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x4e;
    *(uint8_t*)0x7fff001fedde = 0x68;
    *(uint8_t*)0x7fff001feddd = 0x69;
    *(uint8_t*)0x7fff001feddc = 0x91;
    *(uint8_t*)0x7fff001feddb = 0xe2;
    *(uint8_t*)0x7fff001fedda = 0xd9;
    *(uint8_t*)0x7fff001fedd9 = 0xea;
    *(uint64_t*)0x7fff001fedd8 = v6258;

    // 0x14116bd5c: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6321;

    // 0x14116be22: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x7;

    // 0x14116be30: cmp rdx, rax
    *(bytes<0>*)<sym> = v6586;

    // 0x14116be37: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x14116becb: cmp rdx, rax
    *(bytes<0>*)<sym> = v6728;

    // 0x14116bed7: cmp rcx, rdx
    *(bytes<0>*)<sym> = v6788;

    // 0x14116bf3b: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t290;
    *(uint8_t*)0x7fff001fedae = t291;
    *(uint8_t*)0x7fff001fedad = t292;
    *(uint8_t*)0x7fff001fedac = t293;
    *(uint8_t*)0x7fff001fedab = t294;
    *(uint8_t*)0x7fff001fedaa = t295;
    *(uint8_t*)0x7fff001feda9 = t296;
    *(uint64_t*)0x7fff001feda8 = v6998;

    // 0x14116bf61: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7021;

    // 0x14116bf6b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t297;
    *(uint8_t*)0x7fff001fedee = t298;
    *(uint8_t*)0x7fff001feded = t299;
    *(uint8_t*)0x7fff001fedec = t300;
    *(uint8_t*)0x7fff001fedeb = t301;
    *(uint8_t*)0x7fff001fedea = t302;
    *(uint8_t*)0x7fff001fede9 = t303;
    *(uint64_t*)0x7fff001fede8 = v7051;

    // 0x14116bf88: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t304;
    *(uint8_t*)0x7fff001fedc6 = t305;
    *(uint8_t*)0x7fff001fedc5 = t306;
    *(uint8_t*)0x7fff001fedc4 = t307;
    *(uint8_t*)0x7fff001fedc3 = t308;
    *(uint8_t*)0x7fff001fedc2 = t309;
    *(uint8_t*)0x7fff001fedc1 = t310;
    *(uint64_t*)0x7fff001fedc0 = v7082;

    // 0x14116bfdf: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x5;
    *(uint8_t*)0x7fff001fede6 = 0x13;
    *(uint8_t*)0x7fff001fede5 = 0xb;
    *(uint8_t*)0x7fff001fede4 = 0x77;
    *(uint8_t*)0x7fff001fede3 = 0x7;
    *(uint8_t*)0x7fff001fede2 = 0x78;
    *(uint8_t*)0x7fff001fede1 = 0x7;
    *(uint64_t*)0x7fff001fede0 = v7163;

    // 0x14116bfea: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x5;
    *(uint8_t*)0x7fff001fedf6 = 0x13;
    *(uint8_t*)0x7fff001fedf5 = 0xb;
    *(uint8_t*)0x7fff001fedf4 = 0x77;
    *(uint8_t*)0x7fff001fedf3 = 0x7;
    *(uint8_t*)0x7fff001fedf2 = 0x78;
    *(uint8_t*)0x7fff001fedf1 = 0x7;
    *(uint64_t*)0x7fff001fedf0 = v7180;

    // 0x14116bff0: cmp qword ptr [rbp - 0xe0], 0
    *(bytes<0>*)<sym> = v4659;

    // 0x14116c074: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7334;

    // 0x14116c082: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7363;

    // 0x14116c0a6: cmp rsi, rax
    *(bytes<0>*)<sym> = v7403;

    // 0x14116c0c6: cmp r8, rsi
    *(bytes<0>*)<sym> = v7466;

    // 0x14116c13a: cmp rcx, r8
    *(bytes<0>*)<sym> = v7615;

    // 0x14116c160: cmp rsi, rcx
    *(bytes<0>*)<sym> = v7678;

    // 0x14116c17e: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0x8f;
    *(uint64_t*)0x7fff001ff008 = v7721;

    // 0x14116c18d: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x4e;
    *(uint8_t*)0x7fff001fee46 = 0x68;
    *(uint8_t*)0x7fff001fee45 = 0x69;
    *(uint8_t*)0x7fff001fee44 = 0x91;
    *(uint8_t*)0x7fff001fee43 = 0xe2;
    *(uint8_t*)0x7fff001fee42 = 0xd9;
    *(uint8_t*)0x7fff001fee41 = 0xea;
    *(uint64_t*)0x7fff001fee40 = v7740;

    // 0x14116c191: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6475;

    // 0x14116c19d: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t311;
    *(uint8_t*)0x7fff001fee76 = t312;
    *(uint8_t*)0x7fff001fee75 = t313;
    *(uint8_t*)0x7fff001fee74 = t314;
    *(uint8_t*)0x7fff001fee73 = t315;
    *(uint8_t*)0x7fff001fee72 = t316;
    *(uint8_t*)0x7fff001fee71 = t317;
    *(uint64_t*)0x7fff001fee70 = v7764;

    // 0x14116c1a6: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t318;
    *(uint8_t*)0x7fff001fee96 = t319;
    *(uint8_t*)0x7fff001fee95 = t320;
    *(uint8_t*)0x7fff001fee94 = t321;
    *(uint8_t*)0x7fff001fee93 = t322;
    *(uint8_t*)0x7fff001fee92 = t323;
    *(uint8_t*)0x7fff001fee91 = t324;
    *(uint64_t*)0x7fff001fee90 = v7777;

    // 0x14116c1af: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t325;
    *(uint8_t*)0x7fff001feece = t326;
    *(uint8_t*)0x7fff001feecd = t327;
    *(uint8_t*)0x7fff001feecc = t328;
    *(uint8_t*)0x7fff001feecb = t329;
    *(uint8_t*)0x7fff001feeca = t330;
    *(uint8_t*)0x7fff001feec9 = t331;
    *(uint64_t*)0x7fff001feec8 = v7790;

    // 0x14116c1b7: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t332;
    *(uint8_t*)0x7fff001fef2e = t333;
    *(uint8_t*)0x7fff001fef2d = t334;
    *(uint8_t*)0x7fff001fef2c = t335;
    *(uint8_t*)0x7fff001fef2b = t336;
    *(uint8_t*)0x7fff001fef2a = t337;
    *(uint8_t*)0x7fff001fef29 = t338;
    *(uint64_t*)0x7fff001fef28 = v7143;

    // 0x14116c1fb: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7897;

    // 0x14116c233: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t339;
    *(uint8_t*)0x7fff001fef3e = t340;
    *(uint8_t*)0x7fff001fef3d = t341;
    *(uint8_t*)0x7fff001fef3c = t342;
    *(uint8_t*)0x7fff001fef3b = t343;
    *(uint8_t*)0x7fff001fef3a = t344;
    *(uint8_t*)0x7fff001fef39 = t345;
    *(uint64_t*)0x7fff001fef38 = v7930;

    // 0x14116c25b: mov qword ptr [r12 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8011;

    // 0x14116c27e: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8065;

    // 0x14116c2a2: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t346;
    *(uint8_t*)0x7fff001fef96 = t347;
    *(uint8_t*)0x7fff001fef95 = t348;
    *(uint8_t*)0x7fff001fef94 = t349;
    *(uint8_t*)0x7fff001fef93 = t350;
    *(uint8_t*)0x7fff001fef92 = t351;
    *(uint8_t*)0x7fff001fef91 = t352;
    *(uint64_t*)0x7fff001fef90 = v8096;

    // 0x14116c311: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8190;

    // 0x14116c319: mov qword ptr [r12 + 0x168], rcx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8200;

    // 0x14116c381: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8351;

    // 0x14116c3ab: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x8;

    // 0x14116c46d: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v8619;

    // 0x14116c48c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8660;

    // 0x14116c49e: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8679;

    // 0x14116c4cb: mov qword ptr [r12 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v8718;

    // 0x14047a537: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xa5;
    *(uint64_t*)0x7fff001fee38 = 0x14047a53c;

    // 0x14047a544: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xa5;
    *(uint64_t*)0x7fff001feff8 = 0x14047a548;

    // 0x140088fbd: push r15
    *(uint8_t*)0x7fff001feff7 = t353;
    *(uint8_t*)0x7fff001feff6 = t354;
    *(uint8_t*)0x7fff001feff5 = t355;
    *(uint8_t*)0x7fff001feff4 = t356;
    *(uint8_t*)0x7fff001feff3 = t357;
    *(uint8_t*)0x7fff001feff2 = t358;
    *(uint8_t*)0x7fff001feff1 = t359;
    *(uint64_t*)0x7fff001feff0 = v9001;

    // 0x140088fbf: push r14
    *(uint8_t*)0x7fff001fefef = t360;
    *(uint8_t*)0x7fff001fefee = t361;
    *(uint8_t*)0x7fff001fefed = t362;
    *(uint8_t*)0x7fff001fefec = t363;
    *(uint8_t*)0x7fff001fefeb = t364;
    *(uint8_t*)0x7fff001fefea = t365;
    *(uint8_t*)0x7fff001fefe9 = t366;
    *(uint64_t*)0x7fff001fefe8 = v8977;

    // 0x140088fc1: push r13
    *(uint8_t*)0x7fff001fefe7 = t367;
    *(uint8_t*)0x7fff001fefe6 = t368;
    *(uint8_t*)0x7fff001fefe5 = t369;
    *(uint8_t*)0x7fff001fefe4 = t370;
    *(uint8_t*)0x7fff001fefe3 = t371;
    *(uint8_t*)0x7fff001fefe2 = t372;
    *(uint8_t*)0x7fff001fefe1 = t373;
    *(uint64_t*)0x7fff001fefe0 = v8999;

    // 0x140088fc3: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8975;

    // 0x140088fc5: push rsi
    *(uint8_t*)0x7fff001fefd7 = t374;
    *(uint8_t*)0x7fff001fefd6 = t375;
    *(uint8_t*)0x7fff001fefd5 = t376;
    *(uint8_t*)0x7fff001fefd4 = t377;
    *(uint8_t*)0x7fff001fefd3 = t378;
    *(uint8_t*)0x7fff001fefd2 = t379;
    *(uint8_t*)0x7fff001fefd1 = t380;
    *(uint64_t*)0x7fff001fefd0 = v8985;

    // 0x140088fc6: push rdi
    *(uint8_t*)0x7fff001fefcf = t381;
    *(uint8_t*)0x7fff001fefce = t382;
    *(uint8_t*)0x7fff001fefcd = t383;
    *(uint8_t*)0x7fff001fefcc = t384;
    *(uint8_t*)0x7fff001fefcb = t385;
    *(uint8_t*)0x7fff001fefca = t386;
    *(uint8_t*)0x7fff001fefc9 = t387;
    *(uint64_t*)0x7fff001fefc8 = v9017;

    // 0x140088fc7: push rbp
    *(uint8_t*)0x7fff001fefc7 = t388;
    *(uint8_t*)0x7fff001fefc6 = t389;
    *(uint8_t*)0x7fff001fefc5 = t390;
    *(uint8_t*)0x7fff001fefc4 = t391;
    *(uint8_t*)0x7fff001fefc3 = t392;
    *(uint8_t*)0x7fff001fefc2 = t393;
    *(uint8_t*)0x7fff001fefc1 = t394;
    *(uint64_t*)0x7fff001fefc0 = v9007;

    // 0x140088fc8: push rbx
    *(uint8_t*)0x7fff001fefbf = t395;
    *(uint8_t*)0x7fff001fefbe = t396;
    *(uint8_t*)0x7fff001fefbd = t397;
    *(uint8_t*)0x7fff001fefbc = t398;
    *(uint8_t*)0x7fff001fefbb = t399;
    *(uint8_t*)0x7fff001fefba = t400;
    *(uint8_t*)0x7fff001fefb9 = t401;
    *(uint64_t*)0x7fff001fefb8 = v9015;

    // 0x14008901f: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0xc3e20ee417b3f271: add byte ptr [rax], al
    *(uint8_t*)0xc3e20ee417b3dda7 = 0x8a;
```
