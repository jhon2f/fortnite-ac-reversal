# Devirtualized pseudocode — chain driver_1404613a9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404613a9` |
| seed | `0x2d09f11210d65ed3` |
| insns_emulated | `3923` |
| expected_insns | `1244` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x333b49f7a254fd98` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1161 |
| raw mem_writes | 6391 |
| stmts after lifting | 2402 |
| constant-only writes before fold | 1512 |
| constant-only writes after fold  | 1512 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 944 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.31 |

## Final register state (meta.final_regs)

```
   rax = 0x333b49f7a254e926
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x333b49f7a254fd9a
```

## CSE common sub-expressions

```
    t1 = (v3187 + v3179)
    t2 = (v3267 ^ v3265)
    t3 = (v3271 * v3265)
    t4 = (v3282 >> 0x3c)
    t5 = (v3291 >> 0x20)
    t6 = (v3293 >> (zext<64>(extract<7:0>(v3284)) & 0x3f))
    t7 = (v3300 ^ v3278)
    t8 = (v3307 * v3265)
    t9 = (v3320 ^ v3318)
   t10 = (v3324 * v3318)
   t11 = (v3335 >> 0x3c)
   t12 = (v3344 >> 0x20)
   t13 = (v3346 >> (zext<64>(extract<7:0>(v3337)) & 0x3f))
   t14 = (v3353 ^ v3331)
   t15 = (v3360 * v3318)
   t16 = (v3367 ^ v3314)
   t17 = (v3380 ^ v3371)
   t18 = (v3391 ^ v3389)
   t19 = (v3404 * v3389)
   t20 = (v3415 >> 0x3c)
   t21 = (v3424 >> 0x20)
   t22 = (v3426 >> (zext<64>(extract<7:0>(v3417)) & 0x3f))
   t23 = (v3433 ^ v3411)
   t24 = (v3440 * v3389)
   t25 = (v3447 ^ v3378)
   t26 = (v3471 ^ v3469)
   t27 = (v3473 * v3469)
   t28 = (v3484 >> 0x3c)
   t29 = (v3493 >> 0x20)
   t30 = (v3495 >> (zext<64>(extract<7:0>(v3486)) & 0x3f))
   t31 = (v3509 ^ v3451)
   t32 = (v3511 | v3382)
   t33 = (v3502 ^ v3480)
   t34 = (v3525 * v3469)
   t35 = (v3532 ^ v3378)
   t36 = (v3543 ^ v3536)
   t37 = (v3545 | v3518)
   t38 = concat(0x0, ((v3557 == 1) ? 0x1 : 0x0))
   t39 = (v3635 + v3179)
   t40 = (v3667 + v3179)
   t41 = (v3703 + v3179)
   t42 = (v3724 + v3179)
   t43 = (v4678 + v4684)
   t44 = concat(v4742, v4743, v4744, v4745, v4746, v4747, v4748, v5056)
   t45 = zext<?>(v5255)
   t46 = zext<?>(v5258)
   t47 = (v5275 >> 0x15)
   t48 = concat(0x0, ((v5295 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v5303)
   t50 = (v5312 << 0x15)
   t51 = (v5259 | v5314)
   t52 = (v5328 >> 0x2a)
   t53 = concat(0x0, ((v5362 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v5366)
   t55 = zext<?>(v5374)
   t56 = (v5321 & v4837)
   t57 = zext<?>(v5390)
   t58 = (v5375 << 0x2a)
   t59 = (v5383 | v5398)
   t60 = (v5412 >> 0x3f)
   t61 = concat(extract<63:8>(v5391), ((v5426 == 1) ? 0x1 : 0x0))
   t62 = (v5430 + concat(v4742, v4743, v4744, v4745, v4746, v4747, v4748, v5056))
   t63 = concat(0x0, (((v5295 == 1) ? 0x1 : 0x0) & ((v5426 == 1) ? 0x1 : 0x0)))
   t64 = concat(0x0, ((((v5295 == 1) ? 0x1 : 0x0) & ((v5426 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v5414)))
   t65 = ((extract<0:0>((v5405 >> 0x3f)) == 0) ? v5405 : (v5405 & (v5405 - 0x8000000000000000)))
   t66 = (v5484 + v5468)
   t67 = zext<?>(v5501)
   t68 = (v5502 << 0x3f)
   t69 = (v5492 + v5504)
   t70 = (v5525 - v5521)
   t71 = (v5541 + v5521)
   t72 = (v5549 + v5559)
   t73 = (v6386 - v6291)
   t74 = (v6794 - v6396)
   t75 = (v6792 + v6396)
   t76 = (v6831 + v6821)
   t77 = (v8086 ^ v8082)
   t78 = (v8088 * v8082)
   t79 = (v8099 >> 0x3c)
   t80 = (v8108 >> 0x20)
   t81 = (v8110 >> (zext<64>(extract<7:0>(v8101)) & 0x3f))
   t82 = (v8117 ^ v8095)
   t83 = (v8124 * v8082)
   t84 = (v8131 ^ v3378)
   t85 = (v8135 - v7640)
   t86 = (v8156 - v7867)
   t87 = (v8213 + v8205)
   t88 = (v8298 * v8084)
   t89 = (v8306 - v8290)
   t90 = (v8300 - v8290)
   t91 = (v8302 - v8290)
   t92 = (v8356 - v8344)
   t93 = (v8364 + v8290)
   t94 = (v8318 - v8364)
   t95 = (v8651 - v8653)
   t96 = (v8680 - v8663)
   t97 = (v8713 - v8663)
   t98 = (v8746 - v8742)
   t99 = (v8769 + v8763)
  t100 = (v8802 - v8798)
  t101 = (v8798 + v8767)
  t102 = (v8816 + v8812)
  t103 = (v8843 + v8845)
  t104 = (v8855 + v8731)
  t105 = (v8865 - v8731)
  t106 = (v8931 - v8927)
  t107 = (v8927 + v4684)
  t108 = (v8945 + v8941)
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
  t193 = extract<63:56>(v3189)
  t194 = extract<55:48>(v3189)
  t195 = extract<47:40>(v3189)
  t196 = extract<39:32>(v3189)
  t197 = extract<31:24>(v3189)
  t198 = extract<23:16>(v3189)
  t199 = extract<15:8>(v3189)
  t200 = extract<63:56>(v3322)
  t201 = extract<55:48>(v3322)
  t202 = extract<47:40>(v3322)
  t203 = extract<39:32>(v3322)
  t204 = extract<31:24>(v3322)
  t205 = extract<23:16>(v3322)
  t206 = extract<15:8>(v3322)
  t207 = extract<63:56>(v3378)
  t208 = extract<55:48>(v3378)
  t209 = extract<47:40>(v3378)
  t210 = extract<39:32>(v3378)
  t211 = extract<31:24>(v3378)
  t212 = extract<23:16>(v3378)
  t213 = extract<15:8>(v3378)
  t214 = extract<63:56>(v3648)
  t215 = extract<55:48>(v3648)
  t216 = extract<47:40>(v3648)
  t217 = extract<39:32>(v3648)
  t218 = extract<31:24>(v3648)
  t219 = extract<23:16>(v3648)
  t220 = extract<15:8>(v3648)
  t221 = extract<63:56>(v3669)
  t222 = extract<55:48>(v3669)
  t223 = extract<47:40>(v3669)
  t224 = extract<39:32>(v3669)
  t225 = extract<31:24>(v3669)
  t226 = extract<23:16>(v3669)
  t227 = extract<15:8>(v3669)
  t228 = extract<63:56>(v3688)
  t229 = extract<55:48>(v3688)
  t230 = extract<47:40>(v3688)
  t231 = extract<39:32>(v3688)
  t232 = extract<31:24>(v3688)
  t233 = extract<23:16>(v3688)
  t234 = extract<15:8>(v3688)
  t235 = extract<63:56>(v3705)
  t236 = extract<55:48>(v3705)
  t237 = extract<47:40>(v3705)
  t238 = extract<39:32>(v3705)
  t239 = extract<31:24>(v3705)
  t240 = extract<23:16>(v3705)
  t241 = extract<15:8>(v3705)
  t242 = extract<63:56>(v3726)
  t243 = extract<55:48>(v3726)
  t244 = extract<47:40>(v3726)
  t245 = extract<39:32>(v3726)
  t246 = extract<31:24>(v3726)
  t247 = extract<23:16>(v3726)
  t248 = extract<15:8>(v3726)
  t249 = extract<63:56>(v3758)
  t250 = extract<55:48>(v3758)
  t251 = extract<47:40>(v3758)
  t252 = extract<39:32>(v3758)
  t253 = extract<31:24>(v3758)
  t254 = extract<23:16>(v3758)
  t255 = extract<15:8>(v3758)
  t256 = extract<63:56>(v4711)
  t257 = extract<55:48>(v4711)
  t258 = extract<47:40>(v4711)
  t259 = extract<39:32>(v4711)
  t260 = extract<31:24>(v4711)
  t261 = extract<23:16>(v4711)
  t262 = extract<15:8>(v4711)
  t263 = extract<31:0>((0x10 + v5253))
  t264 = (v5255 & 0x1fffff)
  t265 = (v5258 - 0x10)
  t266 = (extract<31:0>(v5279) + extract<31:0>(v5301))
  t267 = (v5303 & 0x1fffff)
  t268 = (extract<31:0>(v5364) & extract<31:0>(v5301))
  t269 = (v5366 + extract<31:0>(v5343))
  t270 = (v5303 | v5374)
  t271 = (v5390 & 0x1fffff)
  t272 = extract<63:56>(v5434)
  t273 = extract<55:48>(v5434)
  t274 = extract<47:40>(v5434)
  t275 = extract<39:32>(v5434)
  t276 = extract<31:24>(v5434)
  t277 = extract<23:16>(v5434)
  t278 = extract<15:8>(v5434)
  t279 = ((((v5295 == 1) ? 0x1 : 0x0) & ((v5426 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v5414))
  t280 = zext<?>(v5500)
  t281 = extract<63:56>(v5563)
  t282 = extract<55:48>(v5563)
  t283 = extract<47:40>(v5563)
  t284 = extract<39:32>(v5563)
  t285 = extract<31:24>(v5563)
  t286 = extract<23:16>(v5563)
  t287 = extract<15:8>(v5563)
  t288 = extract<63:56>(v6835)
  t289 = extract<55:48>(v6835)
  t290 = extract<47:40>(v6835)
  t291 = extract<39:32>(v6835)
  t292 = extract<31:24>(v6835)
  t293 = extract<23:16>(v6835)
  t294 = extract<15:8>(v6835)
  t295 = extract<63:56>(v8583)
  t296 = extract<55:48>(v8583)
  t297 = extract<47:40>(v8583)
  t298 = extract<39:32>(v8583)
  t299 = extract<31:24>(v8583)
  t300 = extract<23:16>(v8583)
  t301 = extract<15:8>(v8583)
  t302 = extract<63:56>(v8663)
  t303 = extract<55:48>(v8663)
  t304 = extract<47:40>(v8663)
  t305 = extract<39:32>(v8663)
  t306 = extract<31:24>(v8663)
  t307 = extract<23:16>(v8663)
  t308 = extract<15:8>(v8663)
  t309 = extract<63:56>(v8688)
  t310 = extract<55:48>(v8688)
  t311 = extract<47:40>(v8688)
  t312 = extract<39:32>(v8688)
  t313 = extract<31:24>(v8688)
  t314 = extract<23:16>(v8688)
  t315 = extract<15:8>(v8688)
  t316 = extract<63:56>(v8777)
  t317 = extract<55:48>(v8777)
  t318 = extract<47:40>(v8777)
  t319 = extract<39:32>(v8777)
  t320 = extract<31:24>(v8777)
  t321 = extract<23:16>(v8777)
  t322 = extract<15:8>(v8777)
  t323 = extract<63:56>(v8824)
  t324 = extract<55:48>(v8824)
  t325 = extract<47:40>(v8824)
  t326 = extract<39:32>(v8824)
  t327 = extract<31:24>(v8824)
  t328 = extract<23:16>(v8824)
  t329 = extract<15:8>(v8824)
  t330 = extract<63:56>(v8893)
  t331 = extract<55:48>(v8893)
  t332 = extract<47:40>(v8893)
  t333 = extract<39:32>(v8893)
  t334 = extract<31:24>(v8893)
  t335 = extract<23:16>(v8893)
  t336 = extract<15:8>(v8893)
  t337 = extract<63:56>(v8912)
  t338 = extract<55:48>(v8912)
  t339 = extract<47:40>(v8912)
  t340 = extract<39:32>(v8912)
  t341 = extract<31:24>(v8912)
  t342 = extract<23:16>(v8912)
  t343 = extract<15:8>(v8912)
  t344 = extract<63:56>(v8953)
  t345 = extract<55:48>(v8953)
  t346 = extract<47:40>(v8953)
  t347 = extract<39:32>(v8953)
  t348 = extract<31:24>(v8953)
  t349 = extract<23:16>(v8953)
  t350 = extract<15:8>(v8953)
  t351 = extract<7:0>(v9167)
  t352 = (0x2 * extract<7:0>(v9167))
  t353 = (0x3 * extract<7:0>(v9167))
  t354 = (0x4 * extract<7:0>(v9167))
  t355 = (0x5 * extract<7:0>(v9167))
  t356 = (0x6 * extract<7:0>(v9167))
  t357 = (0x7 * extract<7:0>(v9167))
  t358 = (0x8 * extract<7:0>(v9167))
  t359 = (0x9 * extract<7:0>(v9167))
  t360 = (0xa * extract<7:0>(v9167))
  t361 = (0xb * extract<7:0>(v9167))
  t362 = (0xc * extract<7:0>(v9167))
  t363 = (0xd * extract<7:0>(v9167))
  t364 = (0xe * extract<7:0>(v9167))
  t365 = (0xf * extract<7:0>(v9167))
  t366 = (0x10 * extract<7:0>(v9167))
  t367 = (0x11 * extract<7:0>(v9167))
  t368 = (0x12 * extract<7:0>(v9167))
  t369 = (0x13 * extract<7:0>(v9167))
  t370 = (0x14 * extract<7:0>(v9167))
  t371 = (0x15 * extract<7:0>(v9167))
  t372 = (0x16 * extract<7:0>(v9167))
  t373 = (0x17 * extract<7:0>(v9167))
  t374 = (0x18 * extract<7:0>(v9167))
  t375 = (0x19 * extract<7:0>(v9167))
  t376 = (0x1a * extract<7:0>(v9167))
  t377 = (0x1b * extract<7:0>(v9167))
  t378 = (0x1c * extract<7:0>(v9167))
  t379 = (0x1d * extract<7:0>(v9167))
  t380 = (0x1e * extract<7:0>(v9167))
  t381 = (0x1f * extract<7:0>(v9167))
  t382 = (0x20 * extract<7:0>(v9167))
  t383 = (0x21 * extract<7:0>(v9167))
  t384 = (0x22 * extract<7:0>(v9167))
  t385 = (0x23 * extract<7:0>(v9167))
  t386 = (0x24 * extract<7:0>(v9167))
  t387 = (0x25 * extract<7:0>(v9167))
  t388 = (0x26 * extract<7:0>(v9167))
  t389 = (0x27 * extract<7:0>(v9167))
  t390 = (0x28 * extract<7:0>(v9167))
  t391 = (0x29 * extract<7:0>(v9167))
  t392 = (0x2a * extract<7:0>(v9167))
  t393 = (0x2b * extract<7:0>(v9167))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428b352d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14086ee48: mov rbp, rsp
    rbp = v2770;

    // 0x14086ee60: mov r10, r12
    r10 = v2673;

    // 0x14086ee6a: mov rdx, rcx
    rdx = v2792;

    // 0x14086ee6d: mov r8, rcx
    r8 = v2792;

    // 0x14086ee94: mov rdi, r8
    rdi = v2818;

    // 0x14086eec6: mov rcx, r8
    rcx = v2818;

    // 0x14086eed6: mov r13, qword ptr [r10 + 0x198]
    r13 = v2731;

    // 0x14086eee6: btr r12, 0x3f
    r12 = v2973;

    // 0x14086eeeb: or r12, rax
    r12 = v3029;

    // 0x14086ef3d: imul rcx, rax
    rcx = v3119;

    // 0x14086ef41: mov r14, rcx
    r14 = v3140;

    // 0x14086ef69: mov rax, qword ptr [r10 + 0x50]
    rax = v2054;

    // 0x14086ef6d: add rax, r11
    rax = t1;

    // 0x14086ef9a: mov r15, rdx
    r15 = v3248;

    // 0x14086efa1: mov rcx, qword ptr [r10 + 0x88]
    rcx = v2058;

    // 0x14086efb2: mov rsi, rcx
    rsi = v3263;

    // 0x14086efb5: mov rdi, rcx
    rdi = v3263;

    // 0x14086efb8: xor rsi, rdx
    rsi = t2;

    // 0x14086efbb: imul rsi, rdx
    rsi = t3;

    // 0x14086efbf: mov rcx, rsi
    rcx = v3278;

    // 0x14086efc2: shr rcx, 0x3c
    rcx = t4;

    // 0x14086efc6: mov r8, rsi
    r8 = v3278;

    // 0x14086efc9: shr r8, 0x20
    r8 = t5;

    // 0x14086efcd: shr r8, cl
    r8 = t6;

    // 0x14086efd0: xor r8, rsi
    r8 = t7;

    // 0x14086efd3: imul r8, rdx
    r8 = t8;

    // 0x14086efe1: mov rsi, rdi
    rsi = v3269;

    // 0x14086efe4: mov r9, rdi
    r9 = v3269;

    // 0x14086efe7: xor rsi, rdx
    rsi = t9;

    // 0x14086efea: imul rsi, rdx
    rsi = t10;

    // 0x14086efee: mov rcx, rsi
    rcx = v3331;

    // 0x14086eff1: shr rcx, 0x3c
    rcx = t11;

    // 0x14086eff5: mov rdi, rsi
    rdi = v3331;

    // 0x14086eff8: shr rdi, 0x20
    rdi = t12;

    // 0x14086effc: shr rdi, cl
    rdi = t13;

    // 0x14086efff: xor rdi, rsi
    rdi = t14;

    // 0x14086f002: imul rdi, rdx
    rdi = t15;

    // 0x14086f006: xor rdi, r8
    rdi = t16;

    // 0x14086f009: mov rbx, r8
    rbx = v3314;

    // 0x14086f016: xor rdx, rdi
    rdx = t17;

    // 0x14086f023: mov r8, r9
    r8 = v3322;

    // 0x14086f02d: xor r8, rdi
    r8 = t18;

    // 0x14086f030: imul r8, rdi
    r8 = t19;

    // 0x14086f034: mov rcx, r8
    rcx = v3411;

    // 0x14086f037: shr rcx, 0x3c
    rcx = t20;

    // 0x14086f03b: mov rsi, r8
    rsi = v3411;

    // 0x14086f03e: shr rsi, 0x20
    rsi = t21;

    // 0x14086f042: shr rsi, cl
    rsi = t22;

    // 0x14086f045: xor rsi, r8
    rsi = t23;

    // 0x14086f048: imul rsi, rdi
    rsi = t24;

    // 0x14086f04c: xor rsi, rbx
    rsi = t25;

    // 0x14086f060: mov r8, r9
    r8 = v3322;

    // 0x14086f063: xor r8, rdi
    r8 = t26;

    // 0x14086f066: imul r8, rdi
    r8 = t27;

    // 0x14086f06a: mov rcx, r8
    rcx = v3480;

    // 0x14086f06d: shr rcx, 0x3c
    rcx = t28;

    // 0x14086f071: mov r9, r8
    r9 = v3480;

    // 0x14086f074: shr r9, 0x20
    r9 = t29;

    // 0x14086f078: shr r9, cl
    r9 = t30;

    // 0x14086f085: xor rcx, rsi
    rcx = t31;

    // 0x14086f088: or rcx, rdx
    rcx = t32;

    // 0x14086f08b: xor r9, r8
    r9 = t33;

    // 0x14086f08e: imul r9, rdi
    r9 = t34;

    // 0x14086f092: xor r9, rbx
    r9 = t35;

    // 0x14086f09f: xor rdx, r9
    rdx = t36;

    // 0x14086f0a2: or rdx, rcx
    rdx = t37;

    // 0x14086f0af: sete dl
    rdx = t38;

    // 0x14086f0c4: or rax, rdx
    rax = v3594;

    // 0x14086f0d1: imul rcx, rax
    rcx = v3608;

    // 0x14086f0e9: mov rcx, qword ptr [r10 + 0x30]
    rcx = v2050;

    // 0x14086f0f4: add rcx, r11
    rcx = t39;

    // 0x14086f0fe: mov rcx, qword ptr [r10 + 0xe8]
    rcx = v2051;

    // 0x14086f105: add rcx, r11
    rcx = t40;

    // 0x14086f10f: imul rax, qword ptr [r10 + 0x120]
    rax = v2057;

    // 0x14086f11e: mov rax, qword ptr [r10 + 0x100]
    rax = v2055;

    // 0x14086f125: add rax, r11
    rax = t41;

    // 0x14086f12f: mov rax, qword ptr [r10 + 0x170]
    rax = v2049;

    // 0x14086f136: add rax, r11
    rax = t42;

    // 0x14086f140: mov rax, qword ptr [r10]
    rax = v2710;

    // 0x14086f14a: mov rax, qword ptr [r10 + 8]
    rax = v2048;

    // 0x14086f155: mov rax, qword ptr [r10 + 0xa8]
    rax = v2315;

    // 0x14086f160: mov rax, qword ptr [r10 + 0xc0]
    rax = v2390;

    // 0x14086f16e: mov rax, qword ptr [r10 + 0xf0]
    rax = v2406;

    // 0x14086f191: mov rsi, rcx
    rsi = v3810;

    // 0x14086f1ae: or rax, rsi
    rax = v3825;

    // 0x14086f1b4: mov rsi, rcx
    rsi = v3810;

    // 0x14086f1d8: or rax, rsi
    rax = v3936;

    // 0x14086f1f0: btr rax, 0x3f
    rax = v3943;

    // 0x14086f1f5: or rax, rcx
    rax = v3991;

    // 0x14086f202: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3127;

    // 0x14086f206: imul rcx, rsi
    rcx = v4002;

    // 0x14086f226: mov r14, r15
    r14 = v4016;

    // 0x14086f24b: mov rdx, r11
    rdx = v4093;

    // 0x14086f255: mov r10, r15
    r10 = v4016;

    // 0x14086f28e: mov r11, rbx
    r11 = v4194;

    // 0x14086f29b: mov r11, r15
    r11 = v4016;

    // 0x14086f2a2: mov r9, qword ptr [rbp - 0x50]
    r9 = v3010;

    // 0x14086f2d0: btr rcx, 0x3f
    rcx = v4212;

    // 0x14086f2e2: mov rdi, r9
    rdi = v4228;

    // 0x14086f306: imul rax, rsi
    rax = v4342;

    // 0x14086f338: mov rcx, rdx
    rcx = v4404;

    // 0x14086f369: mov rcx, rbx
    rcx = v4480;

    // 0x14086f39c: btr rdi, 0x3f
    rdi = v4500;

    // 0x14086f3ae: mov rdx, rcx
    rdx = v4553;

    // 0x14086f3b1: mov rsi, qword ptr [rbp - 8]
    rsi = v3771;

    // 0x14086f3ca: mov rax, qword ptr [rbp - 0x10]
    rax = v3085;

    // 0x14086f3ce: imul rdx, rax
    rdx = v4604;

    // 0x14086f3d9: mov r8, rbx
    r8 = v4618;

    // 0x14086f3eb: imul rcx, qword ptr [rbp - 0x38]
    rcx = v4638;

    // 0x14086f3fa: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3189;

    // 0x14086f3fe: imul rcx, rax
    rcx = v4676;

    // 0x14086f417: add rcx, rax
    rcx = t43;

    // 0x14086f41a: mov rdx, rcx
    rdx = v4703;

    // 0x14086f48d: btr rsi, 0x3f
    rsi = v4846;

    // 0x14086f495: mov r9, qword ptr [rbp - 0x70]
    r9 = v2818;

    // 0x14086f4aa: mov r11, rbx
    r11 = v4618;

    // 0x14086f4ad: mov rax, rbx
    rax = v4618;

    // 0x14086f4b3: mov r14, qword ptr [rbp - 0x28]
    r14 = v3127;

    // 0x14086f4b7: imul rax, r14
    rax = v4920;

    // 0x14086f4bb: mov rcx, r9
    rcx = v4903;

    // 0x14086f4da: mov r13, qword ptr [rbp - 0x50]
    r13 = v3010;

    // 0x14086f4ed: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3248;

    // 0x14086f4fa: mov r10, rsi
    r10 = v5027;

    // 0x14086f502: mov rax, r11
    rax = v4916;

    // 0x14086f508: imul rax, r14
    rax = v5061;

    // 0x14086f50c: mov rax, qword ptr [rax + r9]
    rax = t44;

    // 0x14086f522: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2820;

    // 0x14086f528: mov rdx, rsi
    rdx = v5114;

    // 0x14086f563: btr rax, 0x3f
    rax = v5190;

    // 0x14086f568: or rax, rcx
    rax = v5230;

    // 0x14086f56b: mov rcx, r11
    rcx = v4916;

    // 0x14086f571: imul rcx, r14
    rcx = v5241;

    // 0x14086f575: mov rax, qword ptr [rcx + rax]
    rax = t44;

    // 0x14086f579: lea ecx, [rax + 0x10]
    rcx = t45;

    // 0x14086f57c: and ecx, edi
    rcx = t46;

    // 0x14086f58b: mov rdx, rax
    rdx = v5253;

    // 0x14086f58e: mov rdi, rax
    rdi = v5253;

    // 0x14086f591: shr rdx, 0x15
    rdx = t47;

    // 0x14086f59a: setb al
    rax = t48;

    // 0x14086f59d: add edx, eax
    rdx = t49;

    // 0x14086f59f: mov rsi, rdx
    rsi = v5304;

    // 0x14086f5a2: shl rsi, 0x15
    rsi = t50;

    // 0x14086f5a6: or rcx, rsi
    rcx = t51;

    // 0x14086f5a9: mov rsi, rdi
    rsi = v5277;

    // 0x14086f5ac: mov r9, rdi
    r9 = v5277;

    // 0x14086f5b3: shr rsi, 0x2a
    rsi = t52;

    // 0x14086f5bf: sete dil
    rdi = t53;

    // 0x14086f5c3: and edi, eax
    rdi = t54;

    // 0x14086f5c5: add edi, esi
    rdi = t55;

    // 0x14086f5c7: and rcx, r15
    rcx = t56;

    // 0x14086f5ca: or edx, edi
    rdx = t57;

    // 0x14086f5cc: shl rdi, 0x2a
    rdi = t58;

    // 0x14086f5d0: or rcx, rdi
    rcx = t59;

    // 0x14086f5d3: mov rsi, r9
    rsi = v5330;

    // 0x14086f5d6: shr rsi, 0x3f
    rsi = t60;

    // 0x14086f5e0: sete dl
    rdx = t61;

    // 0x14086f5e3: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3179;

    // 0x14086f5ea: mov r9, qword ptr [rbp - 0x68]
    r9 = v3140;

    // 0x14086f5ee: add rdi, qword ptr [r9 + r12]
    rdi = t62;

    // 0x14086f5f9: and al, dl
    rax = t63;

    // 0x14086f5fb: xor al, sil
    rax = t64;

    // 0x14086f5fe: btr rcx, 0x3f
    rcx = t65;

    // 0x14086f610: mov rsi, rdx
    rsi = v5472;

    // 0x14086f613: mov r9, qword ptr [rbp - 8]
    r9 = v3771;

    // 0x14086f61a: add rsi, rcx
    rsi = t66;

    // 0x14086f61d: movzx eax, al
    rax = t67;

    // 0x14086f620: shl rax, 0x3f
    rax = t68;

    // 0x14086f624: add rsi, rax
    rsi = t69;

    // 0x14086f627: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3085;

    // 0x14086f62b: imul rsi, rdi
    rsi = v5511;

    // 0x14086f632: sub rdx, rsi
    rdx = t70;

    // 0x14086f638: add rbx, rsi
    rbx = t71;

    // 0x14086f63b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3055;

    // 0x14086f63f: imul rdx, rsi
    rdx = v5533;

    // 0x14086f643: add rbx, rdx
    rbx = t72;

    // 0x14086f674: imul rdx, rdi
    rdx = v5610;

    // 0x14086f698: imul rcx, rsi
    rcx = v5649;

    // 0x14086f6b9: add rdx, rax
    rdx = v5695;

    // 0x14086f6c5: mov r8, qword ptr [rbp - 0x30]
    r8 = v3797;

    // 0x14086f6c9: mov r11, r8
    r11 = v5728;

    // 0x14086f6dd: mov r10, r9
    r10 = v5753;

    // 0x14086f6ef: add r10, rax
    r10 = v5766;

    // 0x14086f6f9: mov rdx, r12
    rdx = v5789;

    // 0x14086f700: add rdx, r10
    rdx = v5781;

    // 0x14086f714: mov r14, rdx
    r14 = v5802;

    // 0x14086f744: mov r15, r14
    r15 = v5832;

    // 0x14086f7b6: mov r11, qword ptr [rbp - 0x30]
    r11 = v3797;

    // 0x14086f7ba: mov rax, r11
    rax = v6094;

    // 0x14086f7cf: mov r8, qword ptr [rbp - 0x18]
    r8 = v5812;

    // 0x14086f7f7: mov r9, qword ptr [rbp - 0x20]
    r9 = v5563;

    // 0x14086f7fb: mov r9, qword ptr [rdi + r9]
    r9 = t44;

    // 0x14086f841: mov rsi, r11
    rsi = v6094;

    // 0x14086f852: mov rax, rsi
    rax = v6311;

    // 0x14086f858: mov rcx, rax
    rcx = v6322;

    // 0x14086f86d: mov rdx, r11
    rdx = v6094;

    // 0x14086f875: mov r8, r11
    r8 = v6094;

    // 0x14086f88d: mov rsi, r9
    rsi = v6188;

    // 0x14086f890: sub rsi, r10
    rsi = t73;

    // 0x14086f893: imul rsi, qword ptr [rbp - 0x10]
    rsi = v6388;

    // 0x14086f898: add rax, rcx
    rax = v6327;

    // 0x14086f8ca: mov r9, rax
    r9 = v6400;

    // 0x14086f8d1: mov rdi, rax
    rdi = v6400;

    // 0x14086f917: mov r11, rax
    r11 = v6400;

    // 0x14086f987: mov rax, qword ptr [rbp - 8]
    rax = v6291;

    // 0x14086f992: sub r13, rsi
    r13 = t74;

    // 0x14086f995: add rax, rsi
    rax = t75;

    // 0x14086f998: mov r11, qword ptr [rbp - 0x38]
    r11 = v3055;

    // 0x14086f99c: imul r13, r11
    r13 = v6813;

    // 0x14086f9a0: add r13, rax
    r13 = t76;

    // 0x14086f9ad: mov r9, qword ptr [rbp - 0x30]
    r9 = v3797;

    // 0x14086f9b1: mov rax, r9
    rax = v6845;

    // 0x14086f9b4: xor rax, rdx
    rax = v6843;

    // 0x14086f9bb: mov rcx, rax
    rcx = v6856;

    // 0x14086f9c2: mov rsi, rax
    rsi = v6856;

    // 0x14086f9d9: mov r8, r9
    r8 = v6845;

    // 0x14086f9dc: mov r14, r9
    r14 = v6845;

    // 0x14086f9df: xor r8, rdi
    r8 = v6892;

    // 0x14086f9e6: mov rcx, r8
    rcx = v6905;

    // 0x14086f9ed: mov rax, r8
    rax = v6905;

    // 0x14086fa0f: mov r8, r9
    r8 = v6845;

    // 0x14086fa12: xor r8, rdi
    r8 = v6956;

    // 0x14086fa19: mov rcx, r8
    rcx = v6967;

    // 0x14086fa20: mov r9, r8
    r9 = v6967;

    // 0x14086fa58: mov r8, r14
    r8 = v6896;

    // 0x14086fa5b: xor r8, rsi
    r8 = v7033;

    // 0x14086fa62: mov rcx, r8
    rcx = v7044;

    // 0x14086fa69: mov r9, r8
    r9 = v7044;

    // 0x14086fa9d: mov r8, r14
    r8 = v6896;

    // 0x14086faa0: xor r8, rdi
    r8 = v7116;

    // 0x14086faa7: mov rcx, r8
    rcx = v7127;

    // 0x14086faae: mov r9, r8
    r9 = v7127;

    // 0x14086fad9: mov r10, rax
    r10 = v7188;

    // 0x14086faea: mov rdi, r14
    rdi = v6896;

    // 0x14086faed: xor rdi, rax
    rdi = v7208;

    // 0x14086faf4: mov rcx, rdi
    rcx = v7219;

    // 0x14086fafb: mov rsi, rdi
    rsi = v7219;

    // 0x14086fb12: mov r9, r14
    r9 = v6896;

    // 0x14086fb15: xor r9, r8
    r9 = v7255;

    // 0x14086fb1c: mov rcx, r9
    rcx = v7266;

    // 0x14086fb23: mov rdi, r9
    rdi = v7266;

    // 0x14086fb45: mov r8, r14
    r8 = v6896;

    // 0x14086fb48: xor r8, rax
    r8 = v7317;

    // 0x14086fb4f: mov rcx, r8
    rcx = v7328;

    // 0x14086fb56: mov r9, r8
    r9 = v7328;

    // 0x14086fb88: mov r15, qword ptr [rbp - 0x10]
    r15 = v3085;

    // 0x14086fb8f: mov r10, qword ptr [rbp - 0x50]
    r10 = v3010;

    // 0x14086fba0: sub rax, rdx
    rax = v7410;

    // 0x14086fbab: imul rax, r8
    rax = v7412;

    // 0x14086fbbf: mov r8, r14
    r8 = v6896;

    // 0x14086fbc2: xor r8, rdi
    r8 = v7446;

    // 0x14086fbc9: mov rcx, r8
    rcx = v7457;

    // 0x14086fbd0: mov r9, r8
    r9 = v7457;

    // 0x14086fbfa: mov r15, rdi
    r15 = v7528;

    // 0x14086fc07: mov r8, r14
    r8 = v6896;

    // 0x14086fc0a: xor r8, rdi
    r8 = v7532;

    // 0x14086fc11: mov rcx, r8
    rcx = v7543;

    // 0x14086fc18: mov r9, r8
    r9 = v7543;

    // 0x14086fc36: add rax, rdx
    rax = v7433;

    // 0x14086fc4d: add rdx, rax
    rdx = v7610;

    // 0x14086fc5a: mov rdi, r14
    rdi = v6896;

    // 0x14086fc5d: xor rdi, rsi
    rdi = v7648;

    // 0x14086fc64: mov rcx, rdi
    rcx = v7659;

    // 0x14086fc6b: mov rax, rdi
    rax = v7659;

    // 0x14086fc82: mov r8, r14
    r8 = v6896;

    // 0x14086fc85: xor r8, rdi
    r8 = v7695;

    // 0x14086fc8c: mov rcx, r8
    rcx = v7706;

    // 0x14086fc93: mov r12, r8
    r12 = v7706;

    // 0x14086fcb5: mov rdi, r14
    rdi = v6896;

    // 0x14086fcb8: xor rdi, rsi
    rdi = v7757;

    // 0x14086fcbf: mov rcx, rdi
    rcx = v7768;

    // 0x14086fcc6: mov r8, rdi
    r8 = v7768;

    // 0x14086fcf4: mov r9, r11
    r9 = v6829;

    // 0x14086fd11: imul r15, rsi
    r15 = v7846;

    // 0x14086fd25: mov rdi, r14
    rdi = v6896;

    // 0x14086fd28: xor rdi, rsi
    rdi = v7880;

    // 0x14086fd2f: mov rcx, rdi
    rcx = v7891;

    // 0x14086fd36: mov r8, rdi
    r8 = v7891;

    // 0x14086fd4a: mov r11, qword ptr [rbp - 0x78]
    r11 = v5707;

    // 0x14086fd79: mov r9, rcx
    r9 = v7976;

    // 0x14086fd86: mov rsi, r14
    rsi = v6896;

    // 0x14086fd89: xor rsi, rax
    rsi = v7985;

    // 0x14086fd90: mov rcx, rsi
    rcx = v7996;

    // 0x14086fd97: mov rdi, rsi
    rdi = v7996;

    // 0x14086fdaf: mov rcx, rdi
    rcx = v8036;

    // 0x14086fdcf: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3322;

    // 0x14086fdd6: mov r8, r11
    r8 = v8084;

    // 0x14086fdd9: xor r8, rdi
    r8 = t77;

    // 0x14086fddc: imul r8, rdi
    r8 = t78;

    // 0x14086fde0: mov rcx, r8
    rcx = v8095;

    // 0x14086fde3: shr rcx, 0x3c
    rcx = t79;

    // 0x14086fde7: mov rsi, r8
    rsi = v8095;

    // 0x14086fdea: shr rsi, 0x20
    rsi = t80;

    // 0x14086fdee: shr rsi, cl
    rsi = t81;

    // 0x14086fdf1: xor rsi, r8
    rsi = t82;

    // 0x14086fdf4: imul rsi, rdi
    rsi = t83;

    // 0x14086fdf8: xor rsi, qword ptr [rbp - 0x88]
    rsi = t84;

    // 0x14086fe03: lea rcx, [r15 + rax]
    rcx = v7867;

    // 0x14086fe0a: sub rsi, rdx
    rsi = t85;

    // 0x14086fe0d: sub rsi, r15
    rsi = t86;

    // 0x14086fe10: sub rsi, rax
    rsi = v8164;

    // 0x14086fe13: mov rax, qword ptr [rbp - 0x40]
    rax = v3248;

    // 0x14086fe2f: sub rsi, rax
    rsi = v8172;

    // 0x14086fe3c: add rdx, rsi
    rdx = t87;

    // 0x14086fe46: add rcx, rax
    rcx = v8223;

    // 0x14086fe5e: add rax, rdx
    rax = v8241;

    // 0x14086fe65: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5073;

    // 0x14086fe69: mov rax, qword ptr [rbp - 0x68]
    rax = v6188;

    // 0x14086fe70: mov r8, qword ptr [rbp - 0x60]
    r8 = v7420;

    // 0x14086fe78: add rdi, rax
    rdi = v8274;

    // 0x14086fe85: mov rcx, r11
    rcx = v8084;

    // 0x14086fe88: imul rax, r11
    rax = t88;

    // 0x14086fe8c: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3758;

    // 0x14086fe93: sub rsi, rdi
    rsi = t89;

    // 0x14086fe96: mov rdx, rsi
    rdx = v8308;

    // 0x14086fe99: mov rbx, rsi
    rbx = v8308;

    // 0x14086fe9c: mov r13, qword ptr [rbp - 0x18]
    r13 = v7574;

    // 0x14086fea4: sub rcx, rdi
    rcx = t90;

    // 0x14086fea7: sub rcx, rdx
    rcx = v8326;

    // 0x14086feaa: mov r11, qword ptr [rbp - 0x58]
    r11 = v7854;

    // 0x14086feae: imul rcx, r11
    rcx = v8334;

    // 0x14086feb2: sub rax, rdi
    rax = t91;

    // 0x14086feb5: sub rax, rdx
    rax = v8348;

    // 0x14086feb8: add rdx, rcx
    rdx = v8344;

    // 0x14086febb: sub rax, rcx
    rax = t92;

    // 0x14086febe: lea r14, [rdx + rdi]
    r14 = t93;

    // 0x14086fec2: sub rbx, rdx
    rbx = t94;

    // 0x14086fec9: mov r10, r9
    r10 = v7983;

    // 0x14086fecc: add r14, rax
    r14 = v8380;

    // 0x14086fecf: sub rbx, rax
    rbx = v8382;

    // 0x14086feeb: add rcx, rax
    rcx = v8418;

    // 0x14086feee: mov rsi, r8
    rsi = v8284;

    // 0x14086fef1: imul rcx, r8
    rcx = v8420;

    // 0x14086ff0d: sub rax, r12
    rax = v8445;

    // 0x14086ff1d: imul r9, r11
    r9 = v8477;

    // 0x14086ff21: mov r13, r11
    r13 = v8342;

    // 0x14086ff38: sub rax, r8
    rax = v8491;

    // 0x14086ff48: mov r11, r15
    r11 = v8189;

    // 0x14086ff56: sub rax, rdi
    rax = v8513;

    // 0x14086ff66: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3574;

    // 0x14086ff71: or rdx, r11
    rdx = v8531;

    // 0x14086ff78: add rbx, r14
    rbx = v8396;

    // 0x14086ff7b: mov r11, qword ptr [rbp - 0xd0]
    r11 = v2805;

    // 0x14086ff82: mov rax, qword ptr [rbp - 0x10]
    rax = v8253;

    // 0x14086ffaf: or rdx, r10
    rdx = v8394;

    // 0x14086ffb2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5277;

    // 0x14086ffb6: mov r10, qword ptr [rbp - 8]
    r10 = v6291;

    // 0x14086ffba: sub rcx, r10
    rcx = t95;

    // 0x14086ffbd: imul rcx, rsi
    rcx = v8655;

    // 0x14086ffc5: mov r14, qword ptr [rbp - 0x30]
    r14 = v3797;

    // 0x14086ffcc: sub r14, rcx
    r14 = t96;

    // 0x14086ffd3: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7574;

    // 0x14086ffdb: mov r10, qword ptr [rbp - 0x70]
    r10 = v6794;

    // 0x14086ffdf: sub r10, rcx
    r10 = t97;

    // 0x14086ffe2: sub r10, r14
    r10 = v8715;

    // 0x14086ffe5: imul r10, r13
    r10 = v8723;

    // 0x14086ffe9: or r13, rbx
    r13 = v8489;

    // 0x14086ffec: imul rax, rsi
    rax = v8636;

    // 0x14086fff0: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3648;

    // 0x14086fff7: sub rbx, rax
    rbx = t98;

    // 0x14086fffa: or r13, rdx
    r13 = v8735;

    // 0x14086fffd: imul rbx, r13
    rbx = v8748;

    // 0x140870001: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4684;

    // 0x140870008: add rax, rbx
    rax = t99;

    // 0x14087000f: mov rax, qword ptr [rbp - 0x90]
    rax = v5434;

    // 0x140870016: imul rax, rsi
    rax = v8796;

    // 0x14087001a: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3669;

    // 0x140870021: sub rbx, rax
    rbx = t100;

    // 0x140870024: imul rbx, r13
    rbx = v8804;

    // 0x140870028: add rax, rcx
    rax = t101;

    // 0x14087002b: add rax, rbx
    rax = t102;

    // 0x140870035: mov rax, qword ptr [rbp - 8]
    rax = v6291;

    // 0x140870039: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8663;

    // 0x14087003d: add rax, rcx
    rax = t103;

    // 0x140870040: add rax, r14
    rax = v8847;

    // 0x140870043: mov rbx, qword ptr [rbp - 0x30]
    rbx = v8688;

    // 0x140870047: sub rbx, r14
    rbx = v8863;

    // 0x14087004a: add rax, r10
    rax = t104;

    // 0x14087004d: sub rbx, r10
    rbx = t105;

    // 0x140870054: add rbx, rax
    rbx = v8873;

    // 0x14087005e: mov rax, qword ptr [rbp - 0xf8]
    rax = v3688;

    // 0x14087006c: mov rax, qword ptr [rbp - 0xf0]
    rax = v3705;

    // 0x140870073: imul rax, rsi
    rax = v8925;

    // 0x140870077: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3726;

    // 0x14087007e: sub rcx, rax
    rcx = t106;

    // 0x140870081: imul rcx, r13
    rcx = v8933;

    // 0x140870085: add rax, qword ptr [rbp - 0x48]
    rax = t107;

    // 0x140870089: add rax, rcx
    rax = t108;

    // 0x14087009d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8036;

    // 0x1408700b3: mov rdx, rcx
    rdx = v8988;

    // 0x1408700c3: add rcx, rax
    rcx = v9000;

    // 0x1408700dc: add rax, qword ptr [rbp - 0xa8]
    rax = v3784;

    // 0x1408700e7: add rax, r12
    rax = v9041;

    // 0x1408700ed: add rax, r8
    rax = v9057;

    // 0x1408700f0: add rax, rdi
    rax = v9065;

    // 0x1408700f3: add rax, r15
    rax = v9073;

    // 0x140870107: mov r12, r11
    r12 = v8591;

    // 0x140870111: pop rbp
    rbp = v2057;

    // 0x1403ad71d: mov rsp, r12
    rsp = v9107;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8583;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8777;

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
    r9 = v8824;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8893;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8912;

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
    rdx = v8953;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ad72d: call qword ptr [rsp + 8]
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

    // 0x1404613c0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428b353e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428b354f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14086ee47: push rbp
    *(uint8_t*)0x7fff001fee37 = t165;
    *(uint8_t*)0x7fff001fee36 = t166;
    *(uint8_t*)0x7fff001fee35 = t167;
    *(uint8_t*)0x7fff001fee34 = t168;
    *(uint8_t*)0x7fff001fee33 = t169;
    *(uint8_t*)0x7fff001fee32 = t170;
    *(uint8_t*)0x7fff001fee31 = t171;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14086ee74: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2820;

    // 0x14086ee7c: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x10;

    // 0x14086ee97: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x14086ee9f: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2903;

    // 0x14086eea7: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086eecd: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2982;

    // 0x14086eed1: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086eefa: cmp r13, rax
    *(bytes<0>*)<sym> = 0x329a84697d2cb04c;

    // 0x14086ef00: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3055;

    // 0x14086ef10: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5d4319be329807fe;

    // 0x14086ef16: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3085;

    // 0x14086ef24: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5d4319be329807fd;

    // 0x14086ef39: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3127;

    // 0x14086ef44: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3140;

    // 0x14086ef55: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xe9;
    *(uint8_t*)0x7fff001fed7e = 0x4a;
    *(uint8_t*)0x7fff001fed7d = 0xce;
    *(uint8_t*)0x7fff001fed7c = 0x7b;
    *(uint8_t*)0x7fff001fed7b = 0x5b;
    *(uint8_t*)0x7fff001fed7a = 0xa4;
    *(uint8_t*)0x7fff001fed79 = 0x5f;
    *(uint64_t*)0x7fff001fed78 = v3159;

    // 0x14086ef70: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t193;
    *(uint8_t*)0x7fff001fedee = t194;
    *(uint8_t*)0x7fff001feded = t195;
    *(uint8_t*)0x7fff001fedec = t196;
    *(uint8_t*)0x7fff001fedeb = t197;
    *(uint8_t*)0x7fff001fedea = t198;
    *(uint8_t*)0x7fff001fede9 = t199;
    *(uint64_t*)0x7fff001fede8 = v3189;

    // 0x14086ef7e: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa2761b4f8f36b851;

    // 0x14086ef90: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa2761b4f8f36b852;

    // 0x14086ef93: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x9c;
    *(uint8_t*)0x7fff001fede6 = 0x43;
    *(uint8_t*)0x7fff001fede5 = 0xd8;
    *(uint8_t*)0x7fff001fede4 = 0x13;
    *(uint8_t*)0x7fff001fede3 = 0xc3;
    *(uint8_t*)0x7fff001fede2 = 0x57;
    *(uint8_t*)0x7fff001fede1 = 0xd0;
    *(uint64_t*)0x7fff001fede0 = v3010;

    // 0x14086ef9d: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3248;

    // 0x14086f026: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t200;
    *(uint8_t*)0x7fff001fed76 = t201;
    *(uint8_t*)0x7fff001fed75 = t202;
    *(uint8_t*)0x7fff001fed74 = t203;
    *(uint8_t*)0x7fff001fed73 = t204;
    *(uint8_t*)0x7fff001fed72 = t205;
    *(uint8_t*)0x7fff001fed71 = t206;
    *(uint64_t*)0x7fff001fed70 = v3322;

    // 0x14086f04f: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t207;
    *(uint8_t*)0x7fff001fedae = t208;
    *(uint8_t*)0x7fff001fedad = t209;
    *(uint8_t*)0x7fff001fedac = t210;
    *(uint8_t*)0x7fff001fedab = t211;
    *(uint8_t*)0x7fff001fedaa = t212;
    *(uint8_t*)0x7fff001feda9 = t213;
    *(uint64_t*)0x7fff001feda8 = v3378;

    // 0x14086f0b7: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3574;

    // 0x14086f0e2: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x14086f0ed: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v3179;

    // 0x14086f0f7: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t214;
    *(uint8_t*)0x7fff001fed5e = t215;
    *(uint8_t*)0x7fff001fed5d = t216;
    *(uint8_t*)0x7fff001fed5c = t217;
    *(uint8_t*)0x7fff001fed5b = t218;
    *(uint8_t*)0x7fff001fed5a = t219;
    *(uint8_t*)0x7fff001fed59 = t220;
    *(uint64_t*)0x7fff001fed58 = v3648;

    // 0x14086f108: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t221;
    *(uint8_t*)0x7fff001fed56 = t222;
    *(uint8_t*)0x7fff001fed55 = t223;
    *(uint8_t*)0x7fff001fed54 = t224;
    *(uint8_t*)0x7fff001fed53 = t225;
    *(uint8_t*)0x7fff001fed52 = t226;
    *(uint8_t*)0x7fff001fed51 = t227;
    *(uint64_t*)0x7fff001fed50 = v3669;

    // 0x14086f117: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t228;
    *(uint8_t*)0x7fff001fed3e = t229;
    *(uint8_t*)0x7fff001fed3d = t230;
    *(uint8_t*)0x7fff001fed3c = t231;
    *(uint8_t*)0x7fff001fed3b = t232;
    *(uint8_t*)0x7fff001fed3a = t233;
    *(uint8_t*)0x7fff001fed39 = t234;
    *(uint64_t*)0x7fff001fed38 = v3688;

    // 0x14086f128: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t235;
    *(uint8_t*)0x7fff001fed46 = t236;
    *(uint8_t*)0x7fff001fed45 = t237;
    *(uint8_t*)0x7fff001fed44 = t238;
    *(uint8_t*)0x7fff001fed43 = t239;
    *(uint8_t*)0x7fff001fed42 = t240;
    *(uint8_t*)0x7fff001fed41 = t241;
    *(uint64_t*)0x7fff001fed40 = v3705;

    // 0x14086f139: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t242;
    *(uint8_t*)0x7fff001fed4e = t243;
    *(uint8_t*)0x7fff001fed4d = t244;
    *(uint8_t*)0x7fff001fed4c = t245;
    *(uint8_t*)0x7fff001fed4b = t246;
    *(uint8_t*)0x7fff001fed4a = t247;
    *(uint8_t*)0x7fff001fed49 = t248;
    *(uint64_t*)0x7fff001fed48 = v3726;

    // 0x14086f143: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xf;
    *(uint8_t*)0x7fff001fed86 = 0x21;
    *(uint8_t*)0x7fff001fed85 = 0x8f;
    *(uint8_t*)0x7fff001fed84 = 0xe4;
    *(uint8_t*)0x7fff001fed83 = 0xbf;
    *(uint8_t*)0x7fff001fed82 = 0x55;
    *(uint8_t*)0x7fff001fed81 = 0x5f;
    *(uint64_t*)0x7fff001fed80 = v3745;

    // 0x14086f14e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t249;
    *(uint8_t*)0x7fff001fed6e = t250;
    *(uint8_t*)0x7fff001fed6d = t251;
    *(uint8_t*)0x7fff001fed6c = t252;
    *(uint8_t*)0x7fff001fed6b = t253;
    *(uint8_t*)0x7fff001fed6a = t254;
    *(uint8_t*)0x7fff001fed69 = t255;
    *(uint64_t*)0x7fff001fed68 = v3758;

    // 0x14086f15c: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3771;

    // 0x14086f167: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3784;

    // 0x14086f175: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3797;

    // 0x14086f1a3: cmp eax, edx
    *(bytes<0>*)<sym> = 0xb8;

    // 0x14086f1c0: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086f1e2: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086f218: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x14086f232: mov dword ptr [rbp - 0x80], edi
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x14086f23d: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086f262: mov dword ptr [rbp - 0x60], edx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x14086f268: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086f27b: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086f2ab: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086f2ba: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086f30a: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001fed98 = v4332;

    // 0x14086f32a: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086f346: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086f352: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086f382: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086f391: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086f413: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x70;
    *(uint8_t*)0x7fff001fedee = 0x7d;
    *(uint8_t*)0x7fff001feded = 0xb1;
    *(uint8_t*)0x7fff001fedec = 0x61;
    *(uint8_t*)0x7fff001fedeb = 0xb7;
    *(uint8_t*)0x7fff001fedea = 0xec;
    *(uint8_t*)0x7fff001fede9 = 0xcb;
    *(uint64_t*)0x7fff001fede8 = v4684;

    // 0x14086f426: cmp dword ptr [rbp - 0x58], esi
    *(bytes<0>*)<sym> = 0xffe00045;

    // 0x14086f436: mov qword ptr [rcx + r9], rdx
    *(uint8_t*)0x7fff001fed9f = t256;
    *(uint8_t*)0x7fff001fed9e = t257;
    *(uint8_t*)0x7fff001fed9d = t258;
    *(uint8_t*)0x7fff001fed9c = t259;
    *(uint8_t*)0x7fff001fed9b = t260;
    *(uint8_t*)0x7fff001fed9a = t261;
    *(uint8_t*)0x7fff001fed99 = t262;
    *(uint64_t*)0x7fff001fed98 = v4711;

    // 0x14086f44c: cmp dword ptr [rbp - 0x80], ecx
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x14086f47b: cmp dword ptr [rbp - 0x60], ecx
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x14086f4c2: cmp rdx, 0x30
    *(bytes<0>*)<sym> = 0x400;

    // 0x14086f510: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = v4742;
    *(uint8_t*)0x7fff001fedb6 = v4743;
    *(uint8_t*)0x7fff001fedb5 = v4744;
    *(uint8_t*)0x7fff001fedb4 = v4745;
    *(uint8_t*)0x7fff001fedb3 = v4746;
    *(uint8_t*)0x7fff001fedb2 = v4747;
    *(uint8_t*)0x7fff001fedb1 = v4748;
    *(uint64_t*)0x7fff001fedb0 = v5073;

    // 0x14086f51c: cmp eax, 8
    *(bytes<0>*)<sym> = 0x400;

    // 0x14086f534: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086f54e: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x18;

    // 0x14086f579: lea ecx, [rax + 0x10]
    *(bytes<0>*)<sym> = t263;

    // 0x14086f57c: and ecx, edi
    *(bytes<0>*)<sym> = t264;

    // 0x14086f597: cmp ecx, 0x10
    *(bytes<0>*)<sym> = t265;

    // 0x14086f59d: add edx, eax
    *(bytes<0>*)<sym> = t266;

    // 0x14086f5af: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = v4742;
    *(uint8_t*)0x7fff001fee0e = v4743;
    *(uint8_t*)0x7fff001fee0d = v4744;
    *(uint8_t*)0x7fff001fee0c = v4745;
    *(uint8_t*)0x7fff001fee0b = v4746;
    *(uint8_t*)0x7fff001fee0a = v4747;
    *(uint8_t*)0x7fff001fee09 = v4748;
    *(uint64_t*)0x7fff001fee08 = v5277;

    // 0x14086f5b9: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t267;

    // 0x14086f5c3: and edi, eax
    *(bytes<0>*)<sym> = t268;

    // 0x14086f5c5: add edi, esi
    *(bytes<0>*)<sym> = t269;

    // 0x14086f5ca: or edx, edi
    *(bytes<0>*)<sym> = t270;

    // 0x14086f5da: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t271;

    // 0x14086f5f2: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t272;
    *(uint8_t*)0x7fff001feda6 = t273;
    *(uint8_t*)0x7fff001feda5 = t274;
    *(uint8_t*)0x7fff001feda4 = t275;
    *(uint8_t*)0x7fff001feda3 = t276;
    *(uint8_t*)0x7fff001feda2 = t277;
    *(uint8_t*)0x7fff001feda1 = t278;
    *(uint64_t*)0x7fff001feda0 = v5434;

    // 0x14086f61d: movzx eax, al
    *(bytes<0>*)<sym> = t279;
    *(bytes<0>*)<sym> = t280;

    // 0x14086f646: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t281;
    *(uint8_t*)0x7fff001fee16 = t282;
    *(uint8_t*)0x7fff001fee15 = t283;
    *(uint8_t*)0x7fff001fee14 = t284;
    *(uint8_t*)0x7fff001fee13 = t285;
    *(uint8_t*)0x7fff001fee12 = t286;
    *(uint8_t*)0x7fff001fee11 = t287;
    *(uint64_t*)0x7fff001fee10 = v5563;

    // 0x14086f6bc: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x77;
    *(uint8_t*)0x7fff001fedbe = 0xc8;
    *(uint8_t*)0x7fff001fedbd = 0x16;
    *(uint8_t*)0x7fff001fedbc = 0x27;
    *(uint8_t*)0x7fff001fedbb = 0x12;
    *(uint8_t*)0x7fff001fedba = 0xf7;
    *(uint8_t*)0x7fff001fedb9 = 0x5e;
    *(uint64_t*)0x7fff001fedb8 = v5707;

    // 0x14086f6eb: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5766;

    // 0x14086f710: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v5812;

    // 0x14086f757: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086f75f: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086f786: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086f78d: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086f7d3: cmp qword ptr [rbp - 8], r8
    *(bytes<0>*)<sym> = v5766;

    // 0x14086f7db: cmp r14, r8
    *(bytes<0>*)<sym> = v5832;

    // 0x14086f7ea: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086f7ff: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = v4742;
    *(uint8_t*)0x7fff001fedce = v4743;
    *(uint8_t*)0x7fff001fedcd = v4744;
    *(uint8_t*)0x7fff001fedcc = v4745;
    *(uint8_t*)0x7fff001fedcb = v4746;
    *(uint8_t*)0x7fff001fedca = v4747;
    *(uint8_t*)0x7fff001fedc9 = v4748;
    *(uint64_t*)0x7fff001fedc8 = v6188;

    // 0x14086f80d: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086f83d: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = 0x13;
    *(uint8_t*)0x7fff001fee2e = 0xd7;
    *(uint8_t*)0x7fff001fee2d = 0x55;
    *(uint8_t*)0x7fff001fee2c = 0x1e;
    *(uint8_t*)0x7fff001fee2b = 0x38;
    *(uint8_t*)0x7fff001fee2a = 0xd2;
    *(uint8_t*)0x7fff001fee29 = 0x42;
    *(uint64_t*)0x7fff001fee28 = v6291;

    // 0x14086f8e1: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086f8ea: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086f92d: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086f93d: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086f94d: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086f95c: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14086f98e: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x1f;
    *(uint8_t*)0x7fff001fedc6 = 0x63;
    *(uint8_t*)0x7fff001fedc5 = 0xf4;
    *(uint8_t*)0x7fff001fedc4 = 0xd9;
    *(uint8_t*)0x7fff001fedc3 = 0x69;
    *(uint8_t*)0x7fff001fedc2 = 0x82;
    *(uint8_t*)0x7fff001fedc1 = 0xa6;
    *(uint64_t*)0x7fff001fedc0 = v6794;

    // 0x14086facc: cmp r9, rax
    *(bytes<0>*)<sym> = 0x4bf0f3940b7f9e69;

    // 0x14086fadc: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7188;

    // 0x14086fba7: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7420;

    // 0x14086fbf3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x53602f8f8a1847ba;

    // 0x14086fc28: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7574;

    // 0x14086fd0d: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7854;

    // 0x14086fd4e: mov qword ptr [rcx + r11], r13
    *(uint8_t*)0x7fff001ff00f = t288;
    *(uint8_t*)0x7fff001ff00e = t289;
    *(uint8_t*)0x7fff001ff00d = t290;
    *(uint8_t*)0x7fff001ff00c = t291;
    *(uint8_t*)0x7fff001ff00b = t292;
    *(uint8_t*)0x7fff001ff00a = t293;
    *(uint8_t*)0x7fff001ff009 = t294;
    *(uint64_t*)0x7fff001ff008 = v6835;

    // 0x14086fd69: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xaa0e53167d5e5f1d;

    // 0x14086fdab: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x84;
    *(uint8_t*)0x7fff001fedfe = 0xcc;
    *(uint8_t*)0x7fff001fedfd = 0x4d;
    *(uint8_t*)0x7fff001fedfc = 0x5c;
    *(uint8_t*)0x7fff001fedfb = 0x18;
    *(uint8_t*)0x7fff001fedfa = 0x3c;
    *(uint8_t*)0x7fff001fedf9 = 0xd8;
    *(uint64_t*)0x7fff001fedf8 = v8036;

    // 0x14086fe61: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x91;
    *(uint8_t*)0x7fff001fee26 = 0xb2;
    *(uint8_t*)0x7fff001fee25 = 0x56;
    *(uint8_t*)0x7fff001fee24 = 0x22;
    *(uint8_t*)0x7fff001fee23 = 0x81;
    *(uint8_t*)0x7fff001fee22 = 0xe8;
    *(uint8_t*)0x7fff001fee21 = 0xdf;
    *(uint64_t*)0x7fff001fee20 = v8253;

    // 0x14086fef5: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xcc;
    *(uint8_t*)0x7fff001fedf6 = 0x34;
    *(uint8_t*)0x7fff001fedf5 = 0x60;
    *(uint8_t*)0x7fff001fedf4 = 0xbe;
    *(uint8_t*)0x7fff001fedf3 = 0x50;
    *(uint8_t*)0x7fff001fedf2 = 0x7b;
    *(uint8_t*)0x7fff001fedf1 = 0xba;
    *(uint64_t*)0x7fff001fedf0 = v8430;

    // 0x14086ff4b: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8189;

    // 0x14086ff86: mov qword ptr [r11], rax
    *(uint8_t*)0x7fff001fee47 = 0x91;
    *(uint8_t*)0x7fff001fee46 = 0xb2;
    *(uint8_t*)0x7fff001fee45 = 0x56;
    *(uint8_t*)0x7fff001fee44 = 0x22;
    *(uint8_t*)0x7fff001fee43 = 0x81;
    *(uint8_t*)0x7fff001fee42 = 0xe8;
    *(uint8_t*)0x7fff001fee41 = 0xdf;
    *(uint64_t*)0x7fff001fee40 = v8593;

    // 0x14086ff89: mov qword ptr [r11 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t295;
    *(uint8_t*)0x7fff001fee4e = t296;
    *(uint8_t*)0x7fff001fee4d = t297;
    *(uint8_t*)0x7fff001fee4c = t298;
    *(uint8_t*)0x7fff001fee4b = t299;
    *(uint8_t*)0x7fff001fee4a = t300;
    *(uint8_t*)0x7fff001fee49 = t301;
    *(uint64_t*)0x7fff001fee48 = v8583;

    // 0x14086ffc1: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t302;
    *(uint8_t*)0x7fff001fee0e = t303;
    *(uint8_t*)0x7fff001fee0d = t304;
    *(uint8_t*)0x7fff001fee0c = t305;
    *(uint8_t*)0x7fff001fee0b = t306;
    *(uint8_t*)0x7fff001fee0a = t307;
    *(uint8_t*)0x7fff001fee09 = t308;
    *(uint64_t*)0x7fff001fee08 = v8663;

    // 0x14086ffcf: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t309;
    *(uint8_t*)0x7fff001fee06 = t310;
    *(uint8_t*)0x7fff001fee05 = t311;
    *(uint8_t*)0x7fff001fee04 = t312;
    *(uint8_t*)0x7fff001fee03 = t313;
    *(uint8_t*)0x7fff001fee02 = t314;
    *(uint8_t*)0x7fff001fee01 = t315;
    *(uint64_t*)0x7fff001fee00 = v8688;

    // 0x14087000b: mov qword ptr [r11 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t316;
    *(uint8_t*)0x7fff001fee76 = t317;
    *(uint8_t*)0x7fff001fee75 = t318;
    *(uint8_t*)0x7fff001fee74 = t319;
    *(uint8_t*)0x7fff001fee73 = t320;
    *(uint8_t*)0x7fff001fee72 = t321;
    *(uint8_t*)0x7fff001fee71 = t322;
    *(uint64_t*)0x7fff001fee70 = v8777;

    // 0x14087002e: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t323;
    *(uint8_t*)0x7fff001fef2e = t324;
    *(uint8_t*)0x7fff001fef2d = t325;
    *(uint8_t*)0x7fff001fef2c = t326;
    *(uint8_t*)0x7fff001fef2b = t327;
    *(uint8_t*)0x7fff001fef2a = t328;
    *(uint8_t*)0x7fff001fef29 = t329;
    *(uint64_t*)0x7fff001fef28 = v8824;

    // 0x140870057: mov qword ptr [r11 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t330;
    *(uint8_t*)0x7fff001fef36 = t331;
    *(uint8_t*)0x7fff001fef35 = t332;
    *(uint8_t*)0x7fff001fef34 = t333;
    *(uint8_t*)0x7fff001fef33 = t334;
    *(uint8_t*)0x7fff001fef32 = t335;
    *(uint8_t*)0x7fff001fef31 = t336;
    *(uint64_t*)0x7fff001fef30 = v8893;

    // 0x140870065: mov qword ptr [r11 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t337;
    *(uint8_t*)0x7fff001fef66 = t338;
    *(uint8_t*)0x7fff001fef65 = t339;
    *(uint8_t*)0x7fff001fef64 = t340;
    *(uint8_t*)0x7fff001fef63 = t341;
    *(uint8_t*)0x7fff001fef62 = t342;
    *(uint8_t*)0x7fff001fef61 = t343;
    *(uint64_t*)0x7fff001fef60 = v8912;

    // 0x14087008c: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t344;
    *(uint8_t*)0x7fff001fefb6 = t345;
    *(uint8_t*)0x7fff001fefb5 = t346;
    *(uint8_t*)0x7fff001fefb4 = t347;
    *(uint8_t*)0x7fff001fefb3 = t348;
    *(uint8_t*)0x7fff001fefb2 = t349;
    *(uint8_t*)0x7fff001fefb1 = t350;
    *(uint64_t*)0x7fff001fefb0 = v8953;

    // 0x1408700c6: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x6b;
    *(uint8_t*)0x7fff001fefde = 0x57;
    *(uint8_t*)0x7fff001fefdd = 0x9d;
    *(uint8_t*)0x7fff001fefdc = 0x8a;
    *(uint8_t*)0x7fff001fefdb = 0xb4;
    *(uint8_t*)0x7fff001fefda = 0x2f;
    *(uint8_t*)0x7fff001fefd9 = 0xdd;
    *(uint64_t*)0x7fff001fefd8 = v9008;

    // 0x1403ad720: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xd7;
    *(uint64_t*)0x7fff001fee38 = 0x1403ad725;

    // 0x1403ad72d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xd7;
    *(uint64_t*)0x7fff001feff8 = 0x1403ad731;

    // 0x333b49f7a254e926: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t351;
    *(uint8_t*)0x333b49f7a254e926 = t351;

    // 0x333b49f7a254e928: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t352;
    *(uint8_t*)0x333b49f7a254e926 = t352;

    // 0x333b49f7a254e92a: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t353;
    *(uint8_t*)0x333b49f7a254e926 = t353;

    // 0x333b49f7a254e92c: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t354;
    *(uint8_t*)0x333b49f7a254e926 = t354;

    // 0x333b49f7a254e92e: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t355;
    *(uint8_t*)0x333b49f7a254e926 = t355;

    // 0x333b49f7a254e930: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t356;
    *(uint8_t*)0x333b49f7a254e926 = t356;

    // 0x333b49f7a254e932: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t357;
    *(uint8_t*)0x333b49f7a254e926 = t357;

    // 0x333b49f7a254e934: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t358;
    *(uint8_t*)0x333b49f7a254e926 = t358;

    // 0x333b49f7a254e936: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t359;
    *(uint8_t*)0x333b49f7a254e926 = t359;

    // 0x333b49f7a254e938: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t360;
    *(uint8_t*)0x333b49f7a254e926 = t360;

    // 0x333b49f7a254e93a: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t361;
    *(uint8_t*)0x333b49f7a254e926 = t361;

    // 0x333b49f7a254e93c: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t362;
    *(uint8_t*)0x333b49f7a254e926 = t362;

    // 0x333b49f7a254e93e: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t363;
    *(uint8_t*)0x333b49f7a254e926 = t363;

    // 0x333b49f7a254e940: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t364;
    *(uint8_t*)0x333b49f7a254e926 = t364;

    // 0x333b49f7a254e942: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t365;
    *(uint8_t*)0x333b49f7a254e926 = t365;

    // 0x333b49f7a254e944: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t366;
    *(uint8_t*)0x333b49f7a254e926 = t366;

    // 0x333b49f7a254e946: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t367;
    *(uint8_t*)0x333b49f7a254e926 = t367;

    // 0x333b49f7a254e948: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t368;
    *(uint8_t*)0x333b49f7a254e926 = t368;

    // 0x333b49f7a254e94a: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t369;
    *(uint8_t*)0x333b49f7a254e926 = t369;

    // 0x333b49f7a254e94c: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t370;
    *(uint8_t*)0x333b49f7a254e926 = t370;

    // 0x333b49f7a254e94e: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t371;
    *(uint8_t*)0x333b49f7a254e926 = t371;

    // 0x333b49f7a254e950: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t372;
    *(uint8_t*)0x333b49f7a254e926 = t372;

    // 0x333b49f7a254e952: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t373;
    *(uint8_t*)0x333b49f7a254e926 = t373;

    // 0x333b49f7a254e954: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t374;
    *(uint8_t*)0x333b49f7a254e926 = t374;

    // 0x333b49f7a254e956: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t375;
    *(uint8_t*)0x333b49f7a254e926 = t375;

    // 0x333b49f7a254e958: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t376;
    *(uint8_t*)0x333b49f7a254e926 = t376;

    // 0x333b49f7a254e95a: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t377;
    *(uint8_t*)0x333b49f7a254e926 = t377;

    // 0x333b49f7a254e95c: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t378;
    *(uint8_t*)0x333b49f7a254e926 = t378;

    // 0x333b49f7a254e95e: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t379;
    *(uint8_t*)0x333b49f7a254e926 = t379;

    // 0x333b49f7a254e960: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t380;
    *(uint8_t*)0x333b49f7a254e926 = t380;

    // 0x333b49f7a254e962: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t381;
    *(uint8_t*)0x333b49f7a254e926 = t381;

    // 0x333b49f7a254e964: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t382;
    *(uint8_t*)0x333b49f7a254e926 = t382;

    // 0x333b49f7a254e966: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t383;
    *(uint8_t*)0x333b49f7a254e926 = t383;

    // 0x333b49f7a254e968: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t384;
    *(uint8_t*)0x333b49f7a254e926 = t384;

    // 0x333b49f7a254e96a: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t385;
    *(uint8_t*)0x333b49f7a254e926 = t385;

    // 0x333b49f7a254e96c: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t386;
    *(uint8_t*)0x333b49f7a254e926 = t386;

    // 0x333b49f7a254e96e: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t387;
    *(uint8_t*)0x333b49f7a254e926 = t387;

    // 0x333b49f7a254e970: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t388;
    *(uint8_t*)0x333b49f7a254e926 = t388;

    // 0x333b49f7a254e972: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t389;
    *(uint8_t*)0x333b49f7a254e926 = t389;

    // 0x333b49f7a254e974: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t390;
    *(uint8_t*)0x333b49f7a254e926 = t390;

    // 0x333b49f7a254e976: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t391;
    *(uint8_t*)0x333b49f7a254e926 = t391;

    // 0x333b49f7a254e978: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t392;
    *(uint8_t*)0x333b49f7a254e926 = t392;

    // 0x333b49f7a254e97a: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = t393;
    *(uint8_t*)0x333b49f7a254e926 = t393;
```
