# Devirtualized pseudocode — chain driver_14043f63d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043f63d` |
| seed | `0xe81ba7715e62137e` |
| insns_emulated | `3681` |
| expected_insns | `1039` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc5626519154d8cfe` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1021 |
| raw mem_writes | 6282 |
| stmts after lifting | 2303 |
| constant-only writes before fold | 1389 |
| constant-only writes after fold  | 1389 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 780 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.34 |

## Final register state (meta.final_regs)

```
   rax = 0xc5626519154d7922
   rcx = 0x302d014dab867242
   rdx = 0x217a056e3dd86c03
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xc5626519154d8d00
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3897)
    t2 = (v4740 ^ v4738)
    t3 = (v4742 * v4738)
    t4 = (v4753 >> 0x3c)
    t5 = (v4762 >> 0x20)
    t6 = (v4764 >> (zext<64>(extract<7:0>(v4755)) & 0x3f))
    t7 = (v4771 ^ v4749)
    t8 = (v4811 * v4738)
    t9 = (v4824 ^ v4822)
   t10 = (v4826 * v4822)
   t11 = (v4837 >> 0x3c)
   t12 = (v4846 >> 0x20)
   t13 = (v4848 >> (zext<64>(extract<7:0>(v4839)) & 0x3f))
   t14 = (v4855 ^ v4833)
   t15 = (v4862 * v4822)
   t16 = (v4818 ^ v4869)
   t17 = (v4882 ^ v4880)
   t18 = (v4884 * v4880)
   t19 = (v4895 >> 0x3c)
   t20 = (v4904 >> 0x20)
   t21 = (v4906 >> (zext<64>(extract<7:0>(v4897)) & 0x3f))
   t22 = (v4920 ^ v4873)
   t23 = (v4913 ^ v4891)
   t24 = (v4929 * v4880)
   t25 = (v4936 ^ v4869)
   t26 = (v4947 ^ v4940)
   t27 = (v4949 | v4922)
   t28 = (v4965 ^ v4963)
   t29 = (v4980 * v4963)
   t30 = (v4991 >> 0x3c)
   t31 = (v5000 >> 0x20)
   t32 = (v5002 >> (zext<64>(extract<7:0>(v4993)) & 0x3f))
   t33 = (v5009 ^ v4987)
   t34 = (v5016 * v4963)
   t35 = (v5023 ^ v4869)
   t36 = (v5034 ^ v5027)
   t37 = (v5036 | v4956)
   t38 = concat(0x0, ((v5092 == 1) ? 0x1 : 0x0))
   t39 = (v5120 ^ v5118)
   t40 = (v5122 * v5118)
   t41 = (v5133 >> 0x3c)
   t42 = (v5142 >> 0x20)
   t43 = (v5144 >> (zext<64>(extract<7:0>(v5135)) & 0x3f))
   t44 = (v5151 ^ v5129)
   t45 = (v5158 * v5118)
   t46 = (v5165 ^ v4869)
   t47 = (v5205 + v5197)
   t48 = zext<?>(v6229)
   t49 = zext<?>(v6232)
   t50 = zext<?>(v6240)
   t51 = zext<?>(v6251)
   t52 = zext<?>(v6256)
   t53 = zext<?>(v6264)
   t54 = zext<?>(v6273)
   t55 = zext<?>(v6282)
   t56 = zext<?>(v6291)
   t57 = (v6299 >> 0x16)
   t58 = (v6308 >> 0x15)
   t59 = zext<?>(v6317)
   t60 = concat(0x0, ((v6334 == 1) ? 0x1 : 0x0))
   t61 = concat(0x0, (((~(v6351) & ~(v6355)) == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v6359)
   t63 = zext<?>(v6370)
   t64 = zext<?>(v6375)
   t65 = zext<?>(v6383)
   t66 = zext<?>(v6392)
   t67 = zext<?>(v6401)
   t68 = (v6393 << 0x16)
   t69 = (v6292 | v6409)
   t70 = (v6423 >> 0x2c)
   t71 = (v6227 >> 0x2b)
   t72 = zext<?>(v6439)
   t73 = concat(0x0, ((v6459 == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v6463)
   t75 = concat(0x0, ((v6480 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v6488)
   t77 = zext<?>(v6496)
   t78 = zext<?>(v6505)
   t79 = concat(0x0, ((v6526 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v6530)
   t81 = concat(0x0, (((~(v6547) & ~(v6551)) == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v6572)
   t83 = zext<?>(v6580)
   t84 = zext<?>(v6588)
   t85 = zext<?>(v6597)
   t86 = (v6606 & v6416)
   t87 = zext<?>(v6615)
   t88 = (v6616 << 0x2c)
   t89 = (v6608 | v6624)
   t90 = (v6638 - v6631)
   t91 = -(v6631)
   t92 = (v7071 - v7064)
   t93 = (v7081 + v7073)
   t94 = (v7392 - v7385)
   t95 = (v7402 + v7394)
   t96 = (v7385 + v7475)
   t97 = (v7414 - v7479)
   t98 = (v7495 + v7487)
   t99 = (v7423 - v7479)
  t100 = (v7553 + v7545)
  t101 = (v7579 + v7571)
  t102 = (v7773 - v7775)
  t103 = (v7808 - v7432)
  t104 = (v7818 + v7810)
  t105 = (v8067 - v8065)
  t106 = (v8077 + v8069)
  t107 = (v8065 + v4560)
  t108 = (v8101 + v8099)
  t109 = (v8376 * v8374)
  t110 = (v8382 >> 0x20)
  t111 = (v8391 >> 0x3c)
  t112 = (v8400 >> (zext<64>(extract<7:0>(v8393)) & 0x3f))
  t113 = (v8402 ^ v8378)
  t114 = (v8418 * v8374)
  t115 = (v8425 ^ v8372)
  t116 = (v8384 >> (zext<64>(extract<7:0>(v8393)) & 0x3f))
  t117 = (v8443 * v8429)
  t118 = (v8436 ^ v8378)
  t119 = (v8449 * v8374)
  t120 = (v8456 ^ v8372)
  t121 = (v8467 * v8460)
  t122 = (v8473 ^ v8372)
  t123 = (v8475 ^ v8469)
  t124 = (v8489 - v8445)
  t125 = extract<63:56>(v2048)
  t126 = extract<55:48>(v2048)
  t127 = extract<47:40>(v2048)
  t128 = extract<39:32>(v2048)
  t129 = extract<31:24>(v2048)
  t130 = extract<23:16>(v2048)
  t131 = extract<15:8>(v2048)
  t132 = extract<63:56>(v2050)
  t133 = extract<55:48>(v2050)
  t134 = extract<47:40>(v2050)
  t135 = extract<39:32>(v2050)
  t136 = extract<31:24>(v2050)
  t137 = extract<23:16>(v2050)
  t138 = extract<15:8>(v2050)
  t139 = extract<63:56>(v2054)
  t140 = extract<55:48>(v2054)
  t141 = extract<47:40>(v2054)
  t142 = extract<39:32>(v2054)
  t143 = extract<31:24>(v2054)
  t144 = extract<23:16>(v2054)
  t145 = extract<15:8>(v2054)
  t146 = extract<63:56>(v2058)
  t147 = extract<55:48>(v2058)
  t148 = extract<47:40>(v2058)
  t149 = extract<39:32>(v2058)
  t150 = extract<31:24>(v2058)
  t151 = extract<23:16>(v2058)
  t152 = extract<15:8>(v2058)
  t153 = extract<63:56>(v2056)
  t154 = extract<55:48>(v2056)
  t155 = extract<47:40>(v2056)
  t156 = extract<39:32>(v2056)
  t157 = extract<31:24>(v2056)
  t158 = extract<23:16>(v2056)
  t159 = extract<15:8>(v2056)
  t160 = extract<63:56>(v2051)
  t161 = extract<55:48>(v2051)
  t162 = extract<47:40>(v2051)
  t163 = extract<39:32>(v2051)
  t164 = extract<31:24>(v2051)
  t165 = extract<23:16>(v2051)
  t166 = extract<15:8>(v2051)
  t167 = extract<63:56>(v2053)
  t168 = extract<55:48>(v2053)
  t169 = extract<47:40>(v2053)
  t170 = extract<39:32>(v2053)
  t171 = extract<31:24>(v2053)
  t172 = extract<23:16>(v2053)
  t173 = extract<15:8>(v2053)
  t174 = extract<63:56>(v2055)
  t175 = extract<55:48>(v2055)
  t176 = extract<47:40>(v2055)
  t177 = extract<39:32>(v2055)
  t178 = extract<31:24>(v2055)
  t179 = extract<23:16>(v2055)
  t180 = extract<15:8>(v2055)
  t181 = extract<63:56>(v2057)
  t182 = extract<55:48>(v2057)
  t183 = extract<47:40>(v2057)
  t184 = extract<39:32>(v2057)
  t185 = extract<31:24>(v2057)
  t186 = extract<23:16>(v2057)
  t187 = extract<15:8>(v2057)
  t188 = extract<63:56>(v2403)
  t189 = extract<55:48>(v2403)
  t190 = extract<47:40>(v2403)
  t191 = extract<39:32>(v2403)
  t192 = extract<31:24>(v2403)
  t193 = extract<23:16>(v2403)
  t194 = extract<15:8>(v2403)
  t195 = extract<63:56>(v2059)
  t196 = extract<55:48>(v2059)
  t197 = extract<47:40>(v2059)
  t198 = extract<39:32>(v2059)
  t199 = extract<31:24>(v2059)
  t200 = extract<23:16>(v2059)
  t201 = extract<15:8>(v2059)
  t202 = extract<63:56>(v2049)
  t203 = extract<55:48>(v2049)
  t204 = extract<47:40>(v2049)
  t205 = extract<39:32>(v2049)
  t206 = extract<31:24>(v2049)
  t207 = extract<23:16>(v2049)
  t208 = extract<15:8>(v2049)
  t209 = extract<31:0>(v2059)
  t210 = extract<63:56>(v4573)
  t211 = extract<55:48>(v4573)
  t212 = extract<47:40>(v4573)
  t213 = extract<39:32>(v4573)
  t214 = extract<31:24>(v4573)
  t215 = extract<23:16>(v4573)
  t216 = extract<15:8>(v4573)
  t217 = extract<63:56>(v4586)
  t218 = extract<55:48>(v4586)
  t219 = extract<47:40>(v4586)
  t220 = extract<39:32>(v4586)
  t221 = extract<31:24>(v4586)
  t222 = extract<23:16>(v4586)
  t223 = extract<15:8>(v4586)
  t224 = extract<63:56>(v4601)
  t225 = extract<55:48>(v4601)
  t226 = extract<47:40>(v4601)
  t227 = extract<39:32>(v4601)
  t228 = extract<31:24>(v4601)
  t229 = extract<23:16>(v4601)
  t230 = extract<15:8>(v4601)
  t231 = extract<63:56>(v4616)
  t232 = extract<55:48>(v4616)
  t233 = extract<47:40>(v4616)
  t234 = extract<39:32>(v4616)
  t235 = extract<31:24>(v4616)
  t236 = extract<23:16>(v4616)
  t237 = extract<15:8>(v4616)
  t238 = extract<63:56>(v4629)
  t239 = extract<55:48>(v4629)
  t240 = extract<47:40>(v4629)
  t241 = extract<39:32>(v4629)
  t242 = extract<31:24>(v4629)
  t243 = extract<23:16>(v4629)
  t244 = extract<15:8>(v4629)
  t245 = extract<63:56>(v4614)
  t246 = extract<55:48>(v4614)
  t247 = extract<47:40>(v4614)
  t248 = extract<39:32>(v4614)
  t249 = extract<31:24>(v4614)
  t250 = extract<23:16>(v4614)
  t251 = extract<15:8>(v4614)
  t252 = extract<63:56>(v4599)
  t253 = extract<55:48>(v4599)
  t254 = extract<47:40>(v4599)
  t255 = extract<39:32>(v4599)
  t256 = extract<31:24>(v4599)
  t257 = extract<23:16>(v4599)
  t258 = extract<15:8>(v4599)
  t259 = extract<63:56>(v5169)
  t260 = extract<55:48>(v5169)
  t261 = extract<47:40>(v5169)
  t262 = extract<39:32>(v5169)
  t263 = extract<31:24>(v5169)
  t264 = extract<23:16>(v5169)
  t265 = extract<15:8>(v5169)
  t266 = extract<31:0>(v6227)
  t267 = (v6229 & 0x11b2ac)
  t268 = (v6232 + v6232)
  t269 = extract<31:0>((v6227 + v6249))
  t270 = (v6251 & 0x3fffff)
  t271 = -(v6240)
  t272 = (v6264 + extract<31:0>(v6227))
  t273 = (v6273 + 0x31b2ac)
  t274 = (v6282 & 0x3fffff)
  t275 = (extract<31:0>(v6310) & 0x2f6b97)
  t276 = (v6256 - 0x31b2ac)
  t277 = (v6291 - v6256)
  t278 = (extract<31:0>(v6301) + extract<31:0>(v6340))
  t279 = extract<31:0>((v6360 + v6368))
  t280 = (v6370 & 0x3fffff)
  t281 = (v6370 - v6317)
  t282 = (v6383 - extract<31:0>(v6357))
  t283 = (0x3fffff & v6392)
  t284 = (extract<31:0>(v6432) & 0x97c1a)
  t285 = (v6359 & 0x3fffff)
  t286 = (extract<31:0>(v6461) & extract<31:0>(v6340))
  t287 = (v6375 - 0x17b5cb)
  t288 = (extract<31:0>(v6486) | v6463)
  t289 = (v6317 + extract<31:0>(v6357))
  t290 = -(v6496)
  t291 = (v6505 & 0x3fffff)
  t292 = (extract<31:0>(v6528) & extract<31:0>(v6357))
  t293 = (v6401 - v6375)
  t294 = (extract<31:0>(v6553) | v6530)
  t295 = (v6572 | v6439)
  t296 = (v6488 + extract<31:0>(v6425))
  t297 = (v6588 - v6580)
  t298 = (v6597 + 0xcbe0d)
  t299 = extract<63:56>(v6631)
  t300 = extract<55:48>(v6631)
  t301 = extract<47:40>(v6631)
  t302 = extract<39:32>(v6631)
  t303 = extract<31:24>(v6631)
  t304 = extract<23:16>(v6631)
  t305 = extract<15:8>(v6631)
  t306 = extract<63:56>(v7026)
  t307 = extract<55:48>(v7026)
  t308 = extract<47:40>(v7026)
  t309 = extract<39:32>(v7026)
  t310 = extract<31:24>(v7026)
  t311 = extract<23:16>(v7026)
  t312 = extract<15:8>(v7026)
  t313 = extract<63:56>(v7593)
  t314 = extract<55:48>(v7593)
  t315 = extract<47:40>(v7593)
  t316 = extract<39:32>(v7593)
  t317 = extract<31:24>(v7593)
  t318 = extract<23:16>(v7593)
  t319 = extract<15:8>(v7593)
  t320 = extract<63:56>(v7789)
  t321 = extract<55:48>(v7789)
  t322 = extract<47:40>(v7789)
  t323 = extract<39:32>(v7789)
  t324 = extract<31:24>(v7789)
  t325 = extract<23:16>(v7789)
  t326 = extract<15:8>(v7789)
  t327 = extract<63:56>(v8111)
  t328 = extract<55:48>(v8111)
  t329 = extract<47:40>(v8111)
  t330 = extract<39:32>(v8111)
  t331 = extract<31:24>(v8111)
  t332 = extract<23:16>(v8111)
  t333 = extract<15:8>(v8111)
  t334 = extract<63:56>(v8258)
  t335 = extract<55:48>(v8258)
  t336 = extract<47:40>(v8258)
  t337 = extract<39:32>(v8258)
  t338 = extract<31:24>(v8258)
  t339 = extract<23:16>(v8258)
  t340 = extract<15:8>(v8258)
  t341 = extract<63:56>(v8234)
  t342 = extract<55:48>(v8234)
  t343 = extract<47:40>(v8234)
  t344 = extract<39:32>(v8234)
  t345 = extract<31:24>(v8234)
  t346 = extract<23:16>(v8234)
  t347 = extract<15:8>(v8234)
  t348 = extract<63:56>(v8242)
  t349 = extract<55:48>(v8242)
  t350 = extract<47:40>(v8242)
  t351 = extract<39:32>(v8242)
  t352 = extract<31:24>(v8242)
  t353 = extract<23:16>(v8242)
  t354 = extract<15:8>(v8242)
  t355 = extract<63:56>(v8274)
  t356 = extract<55:48>(v8274)
  t357 = extract<47:40>(v8274)
  t358 = extract<39:32>(v8274)
  t359 = extract<31:24>(v8274)
  t360 = extract<23:16>(v8274)
  t361 = extract<15:8>(v8274)
  t362 = extract<63:56>(v8272)
  t363 = extract<55:48>(v8272)
  t364 = extract<47:40>(v8272)
  t365 = extract<39:32>(v8272)
  t366 = extract<31:24>(v8272)
  t367 = extract<23:16>(v8272)
  t368 = extract<15:8>(v8272)
  t369 = extract<7:0>(v8491)
  t370 = (0x2 * extract<7:0>(v8491))
  t371 = (0x3 * extract<7:0>(v8491))
  t372 = (0x4 * extract<7:0>(v8491))
  t373 = (0x5 * extract<7:0>(v8491))
  t374 = (0x6 * extract<7:0>(v8491))
  t375 = (0x7 * extract<7:0>(v8491))
  t376 = (0x8 * extract<7:0>(v8491))
  t377 = (0x9 * extract<7:0>(v8491))
  t378 = (0xa * extract<7:0>(v8491))
  t379 = (0xb * extract<7:0>(v8491))
  t380 = (0xc * extract<7:0>(v8491))
  t381 = (0xd * extract<7:0>(v8491))
  t382 = (0xe * extract<7:0>(v8491))
  t383 = (0xf * extract<7:0>(v8491))
  t384 = (0x10 * extract<7:0>(v8491))
  t385 = (0x11 * extract<7:0>(v8491))
  t386 = (0x12 * extract<7:0>(v8491))
  t387 = (0x13 * extract<7:0>(v8491))
  t388 = (0x14 * extract<7:0>(v8491))
  t389 = (0x15 * extract<7:0>(v8491))
  t390 = (0x16 * extract<7:0>(v8491))
  t391 = (0x17 * extract<7:0>(v8491))
  t392 = (0x18 * extract<7:0>(v8491))
  t393 = (0x19 * extract<7:0>(v8491))
  t394 = (0x1a * extract<7:0>(v8491))
  t395 = (0x1b * extract<7:0>(v8491))
  t396 = (0x1c * extract<7:0>(v8491))
  t397 = (0x1d * extract<7:0>(v8491))
  t398 = (0x1e * extract<7:0>(v8491))
  t399 = (0x1f * extract<7:0>(v8491))
  t400 = (0x20 * extract<7:0>(v8491))
  t401 = (0x21 * extract<7:0>(v8491))
  t402 = (0x22 * extract<7:0>(v8491))
  t403 = (0x23 * extract<7:0>(v8491))
  t404 = (0x24 * extract<7:0>(v8491))
  t405 = (0x25 * extract<7:0>(v8491))
  t406 = (0x26 * extract<7:0>(v8491))
  t407 = (0x27 * extract<7:0>(v8491))
  t408 = (0x28 * extract<7:0>(v8491))
  t409 = (0x29 * extract<7:0>(v8491))
  t410 = (0x2a * extract<7:0>(v8491))
  t411 = (0x2b * extract<7:0>(v8491))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428be728: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141de6ff1: mov rbp, rsp
    rbp = v2770;

    // 0x141de6ffb: mov r10, r12
    r10 = v2673;

    // 0x141de6ffe: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x141de7029: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141de7063: lea rdi, [rdx + r8]
    rdi = v2842;

    // 0x141de7099: sub rax, rdx
    rax = v2844;

    // 0x141de70b0: add rdi, rdx
    rdi = v2883;

    // 0x141de70de: sub rcx, rdx
    rcx = v3015;

    // 0x141de712d: add r12, rax
    r12 = v3054;

    // 0x141de7143: mov rax, qword ptr [r10 + 0xa8]
    rax = v2315;

    // 0x141de714d: mov r14, r8
    r14 = v2842;

    // 0x141de718e: mov rdx, rax
    rdx = v3146;

    // 0x141de7191: sub rdx, rcx
    rdx = v3204;

    // 0x141de71a7: add rcx, r14
    rcx = v3144;

    // 0x141de71aa: mov r15, r14
    r15 = v3144;

    // 0x141de71b1: add rcx, r8
    rcx = v3239;

    // 0x141de71b8: sub r9, r8
    r9 = v3231;

    // 0x141de7211: mov rdx, rax
    rdx = v3146;

    // 0x141de7214: sub rdx, r14
    rdx = v3362;

    // 0x141de722a: add r14, r15
    r14 = v3247;

    // 0x141de722d: mov r8, r15
    r8 = v3247;

    // 0x141de7234: add r14, r9
    r14 = v3397;

    // 0x141de7237: sub r10, r9
    r10 = v3389;

    // 0x141de72a1: sub rdx, r9
    rdx = v3530;

    // 0x141de72b1: add r9, r15
    r9 = v3450;

    // 0x141de72c1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2993;

    // 0x141de72c9: add rdx, r10
    rdx = v3566;

    // 0x141de730b: mov rdx, rax
    rdx = v3146;

    // 0x141de730e: sub rdx, r15
    rdx = v3649;

    // 0x141de7324: add r15, r8
    r15 = v3405;

    // 0x141de732b: add r15, r9
    r15 = v3684;

    // 0x141de7332: sub r10, r9
    r10 = v3676;

    // 0x141de7367: mov r8, rbx
    r8 = v2827;

    // 0x141de7375: add r10, r9
    r10 = v3788;

    // 0x141de7378: sub rax, r9
    rax = v3146;

    // 0x141de73ac: add r10, r9
    r10 = v3790;

    // 0x141de73b3: sub rdx, r9
    rdx = v3842;

    // 0x141de73c3: mov r15, rax
    r15 = v3883;

    // 0x141de73c6: mov rax, qword ptr [rbp - 0x98]
    rax = v2792;

    // 0x141de73cd: mov rdx, qword ptr [rax + 0xf0]
    rdx = v2406;

    // 0x141de73d4: mov eax, dword ptr [rax + 0x158]
    rax = t1;

    // 0x141de73da: sub eax, edx
    rax = t1;

    // 0x141de73e0: mov r10, r13
    r10 = v2916;

    // 0x141de73f1: mov r9, rdx
    r9 = v3895;

    // 0x141de73fa: mov r13, rcx
    r13 = v3574;

    // 0x141de741b: sub rdi, rax
    rdi = v3126;

    // 0x141de742b: add r12, rax
    r12 = v3136;

    // 0x141de7432: add r12, rcx
    r12 = v4021;

    // 0x141de7467: add rax, rcx
    rax = v4054;

    // 0x141de74a2: sub rcx, rdi
    rcx = v4151;

    // 0x141de74b9: add rax, rdi
    rax = v4177;

    // 0x141de74c9: mov r10, rcx
    r10 = v4195;

    // 0x141de74d6: mov rbx, r9
    rbx = v3947;

    // 0x141de74d9: xor r9, rdi
    r9 = v4205;

    // 0x141de74e0: mov rcx, r9
    rcx = v4216;

    // 0x141de74e7: mov rsi, r9
    rsi = v4216;

    // 0x141de74f5: add r10, rdx
    r10 = v4203;

    // 0x141de750d: mov r9, rbx
    r9 = v4207;

    // 0x141de7510: xor r9, rdx
    r9 = v4279;

    // 0x141de7517: mov rcx, r9
    rcx = v4290;

    // 0x141de751e: mov rdi, r9
    rdi = v4290;

    // 0x141de753c: mov rax, rbx
    rax = v4207;

    // 0x141de753f: xor rax, r10
    rax = v4337;

    // 0x141de7546: mov rcx, rax
    rcx = v4348;

    // 0x141de754d: mov rdx, rax
    rdx = v4348;

    // 0x141de7578: mov rdi, rbx
    rdi = v4207;

    // 0x141de7582: xor rdi, rax
    rdi = v4405;

    // 0x141de7589: mov rcx, rdi
    rcx = v4427;

    // 0x141de7590: mov r10, rdi
    r10 = v4427;

    // 0x141de75be: mov rdx, r13
    rdx = v3957;

    // 0x141de75c1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3033;

    // 0x141de75c9: mov r13, qword ptr [rbp - 0x90]
    r13 = v3293;

    // 0x141de75d4: mov r11, qword ptr [rbp - 0x88]
    r11 = v3429;

    // 0x141de75df: mov r9, qword ptr [rbp - 0x10]
    r9 = v3725;

    // 0x141de75f9: mov rax, qword ptr [rbp - 0x98]
    rax = v2792;

    // 0x141de7600: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x141de7607: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x141de760f: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x141de761a: mov r10, qword ptr [rax + 0x88]
    r10 = v2058;

    // 0x141de7621: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x141de762f: mov r8, qword ptr [rax + 0x100]
    r8 = v2055;

    // 0x141de7636: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x141de7644: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x141de7652: mov rax, qword ptr [rbp - 0x38]
    rax = v2957;

    // 0x141de7668: xor rbx, rdi
    rbx = v4648;

    // 0x141de766f: mov rcx, rbx
    rcx = v4657;

    // 0x141de7676: mov rax, rbx
    rax = v4657;

    // 0x141de7680: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3253;

    // 0x141de76a5: mov rdi, rdx
    rdi = v4734;

    // 0x141de76b2: mov rdx, r10
    rdx = v4599;

    // 0x141de76b5: xor rdx, rax
    rdx = t2;

    // 0x141de76b8: imul rdx, rax
    rdx = t3;

    // 0x141de76bc: mov rcx, rdx
    rcx = v4749;

    // 0x141de76bf: shr rcx, 0x3c
    rcx = t4;

    // 0x141de76c3: mov rsi, rdx
    rsi = v4749;

    // 0x141de76c6: shr rsi, 0x20
    rsi = t5;

    // 0x141de76ca: shr rsi, cl
    rsi = t6;

    // 0x141de76cd: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3580;

    // 0x141de76d8: mov r9, rdi
    r9 = v4791;

    // 0x141de76df: xor rsi, rdx
    rsi = t7;

    // 0x141de76e2: imul rsi, rax
    rsi = t8;

    // 0x141de76f0: mov rdi, r10
    rdi = v4599;

    // 0x141de76f3: xor rdi, rdx
    rdi = t9;

    // 0x141de76f6: imul rdi, rdx
    rdi = t10;

    // 0x141de76fa: mov rcx, rdi
    rcx = v4833;

    // 0x141de76fd: shr rcx, 0x3c
    rcx = t11;

    // 0x141de7701: mov rax, rdi
    rax = v4833;

    // 0x141de7704: shr rax, 0x20
    rax = t12;

    // 0x141de7708: shr rax, cl
    rax = t13;

    // 0x141de770b: xor rax, rdi
    rax = t14;

    // 0x141de770e: imul rax, rdx
    rax = t15;

    // 0x141de7712: xor rsi, rax
    rsi = t16;

    // 0x141de771f: mov rdi, r10
    rdi = v4599;

    // 0x141de7722: xor rdi, rdx
    rdi = t17;

    // 0x141de7725: imul rdi, rdx
    rdi = t18;

    // 0x141de7729: mov rcx, rdi
    rcx = v4891;

    // 0x141de772c: shr rcx, 0x3c
    rcx = t19;

    // 0x141de7730: mov r8, rdi
    r8 = v4891;

    // 0x141de7733: shr r8, 0x20
    r8 = t20;

    // 0x141de7737: shr r8, cl
    r8 = t21;

    // 0x141de7744: xor rcx, rsi
    rcx = t22;

    // 0x141de7747: xor r8, rdi
    r8 = t23;

    // 0x141de774a: imul r8, rdx
    r8 = t24;

    // 0x141de774e: xor r8, rax
    r8 = t25;

    // 0x141de775b: xor rsi, r8
    rsi = t26;

    // 0x141de775e: or rsi, rcx
    rsi = t27;

    // 0x141de776b: mov rdi, r10
    rdi = v4599;

    // 0x141de776e: mov r11, r10
    r11 = v4599;

    // 0x141de7778: xor rdi, rdx
    rdi = t28;

    // 0x141de777b: imul rdi, rdx
    rdi = t29;

    // 0x141de777f: mov rcx, rdi
    rcx = v4987;

    // 0x141de7782: shr rcx, 0x3c
    rcx = t30;

    // 0x141de7786: mov r8, rdi
    r8 = v4987;

    // 0x141de7789: shr r8, 0x20
    r8 = t31;

    // 0x141de778d: shr r8, cl
    r8 = t32;

    // 0x141de7790: xor r8, rdi
    r8 = t33;

    // 0x141de7793: imul r8, rdx
    r8 = t34;

    // 0x141de7797: xor r8, rax
    r8 = t35;

    // 0x141de77a4: xor rcx, r8
    rcx = t36;

    // 0x141de77ab: mov r9, qword ptr [rbp - 0x28]
    r9 = v2827;

    // 0x141de77b2: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2794;

    // 0x141de77c6: sub rdx, r12
    rdx = v5060;

    // 0x141de77d4: or rcx, rsi
    rcx = t37;

    // 0x141de77dc: sete cl
    rcx = t38;

    // 0x141de77e2: mov r10, rcx
    r10 = v5098;

    // 0x141de77f3: mov rdi, r11
    rdi = v4967;

    // 0x141de77f6: xor rdi, rsi
    rdi = t39;

    // 0x141de77f9: imul rdi, rsi
    rdi = t40;

    // 0x141de77fd: mov rcx, rdi
    rcx = v5129;

    // 0x141de7800: shr rcx, 0x3c
    rcx = t41;

    // 0x141de7804: mov r9, rdi
    r9 = v5129;

    // 0x141de7807: shr r9, 0x20
    r9 = t42;

    // 0x141de780b: shr r9, cl
    r9 = t43;

    // 0x141de780e: xor r9, rdi
    r9 = t44;

    // 0x141de7811: imul r9, rsi
    r9 = t45;

    // 0x141de7815: xor r9, rax
    r9 = t46;

    // 0x141de781f: add rdx, r12
    rdx = v5043;

    // 0x141de7822: mov rax, r9
    rax = v5169;

    // 0x141de7825: sub rax, rdx
    rax = v5195;

    // 0x141de7832: add r13, rax
    r13 = t47;

    // 0x141de7843: mov rdi, r15
    rdi = v4644;

    // 0x141de7846: xor rdi, rsi
    rdi = v5219;

    // 0x141de784d: mov rcx, rdi
    rcx = v5230;

    // 0x141de7854: mov rax, rdi
    rax = v5230;

    // 0x141de785e: add r13, rdx
    r13 = v5187;

    // 0x141de7872: mov rsi, r15
    rsi = v4644;

    // 0x141de7875: xor rsi, rdx
    rsi = v5278;

    // 0x141de787c: mov rcx, rsi
    rcx = v5289;

    // 0x141de7883: mov rdi, rsi
    rdi = v5289;

    // 0x141de7894: mov r11, qword ptr [rbp - 0x58]
    r11 = v3912;

    // 0x141de789e: mov r10, r8
    r10 = v5051;

    // 0x141de78ab: sub rdx, r13
    rdx = v5342;

    // 0x141de78bc: mov r14, rdx
    r14 = v5365;

    // 0x141de78df: mov rdi, r15
    rdi = v4644;

    // 0x141de78e2: xor rdi, rdx
    rdi = v5397;

    // 0x141de78e9: mov rcx, rdi
    rcx = v5408;

    // 0x141de78f0: mov r9, rdi
    r9 = v5408;

    // 0x141de7925: mov rdi, r15
    rdi = v4644;

    // 0x141de7928: xor rdi, rdx
    rdi = v5481;

    // 0x141de792f: mov rcx, rdi
    rcx = v5492;

    // 0x141de7936: mov r9, rdi
    r9 = v5492;

    // 0x141de7940: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3580;

    // 0x141de7944: mov r11, qword ptr [rbp - 0x80]
    r11 = v3696;

    // 0x141de7948: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4514;

    // 0x141de7978: mov rdi, r15
    rdi = v4644;

    // 0x141de797b: xor rdi, rdx
    rdi = v5575;

    // 0x141de7982: mov rcx, rdi
    rcx = v5586;

    // 0x141de7989: mov r9, rdi
    r9 = v5586;

    // 0x141de79ab: mov rsi, r9
    rsi = v5651;

    // 0x141de79ae: sub rsi, r13
    rsi = v5669;

    // 0x141de79b1: mov rbx, r14
    rbx = v5369;

    // 0x141de79bb: sub rsi, r14
    rsi = v5671;

    // 0x141de79c8: mov rdi, r15
    rdi = v4644;

    // 0x141de79cb: xor rdi, rdx
    rdi = v5700;

    // 0x141de79d2: mov rcx, rdi
    rcx = v5711;

    // 0x141de79d9: mov r9, rdi
    r9 = v5711;

    // 0x141de7a01: mov rsi, r15
    rsi = v4644;

    // 0x141de7a04: xor rsi, rdx
    rsi = v5761;

    // 0x141de7a0b: mov rcx, rsi
    rcx = v5772;

    // 0x141de7a12: mov r8, rsi
    r8 = v5772;

    // 0x141de7a27: mov r14, qword ptr [rbp - 0x20]
    r14 = v2993;

    // 0x141de7a35: add r10, r13
    r10 = v5259;

    // 0x141de7a42: sub rsi, r10
    rsi = v5837;

    // 0x141de7a71: mov rdi, r15
    rdi = v4644;

    // 0x141de7a74: xor rdi, rdx
    rdi = v5890;

    // 0x141de7a7b: mov rcx, rdi
    rcx = v5901;

    // 0x141de7a82: mov rbx, rdi
    rbx = v5901;

    // 0x141de7ab7: mov rdi, r15
    rdi = v4644;

    // 0x141de7aba: xor rdi, rdx
    rdi = v5974;

    // 0x141de7ac1: mov rcx, rdi
    rcx = v5985;

    // 0x141de7ac8: mov rbx, rdi
    rbx = v5985;

    // 0x141de7ad2: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3854;

    // 0x141de7ada: mov r12, qword ptr [rbp - 0x48]
    r12 = v4529;

    // 0x141de7b09: mov rbx, r15
    rbx = v4644;

    // 0x141de7b0c: xor rbx, rdx
    rbx = v6064;

    // 0x141de7b13: mov rcx, rbx
    rcx = v6075;

    // 0x141de7b1a: mov r14, rbx
    r14 = v6075;

    // 0x141de7b34: sub r14, r13
    r14 = v6129;

    // 0x141de7b37: sub r14, qword ptr [rbp - 0xb0]
    r14 = v6136;

    // 0x141de7b3e: sub r14, rax
    r14 = v6144;

    // 0x141de7b41: sub r14, rsi
    r14 = v6152;

    // 0x141de7b51: add r10, qword ptr [rbp - 0x40]
    r10 = v4560;

    // 0x141de7b55: add r10, rsi
    r10 = v6178;

    // 0x141de7b69: add r10, rax
    r10 = v6200;

    // 0x141de7b70: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4599;

    // 0x141de7b77: mov eax, r10d
    rax = t48;

    // 0x141de7b7a: and eax, 0x11b2ac
    rax = t49;

    // 0x141de7b7f: add eax, eax
    rax = t50;

    // 0x141de7b86: lea ebx, [r10 + rdx]
    rbx = t51;

    // 0x141de7b8f: and ebx, ecx
    rbx = t52;

    // 0x141de7b91: neg eax
    rax = t53;

    // 0x141de7b93: add eax, r10d
    rax = t54;

    // 0x141de7b96: add eax, 0x31b2ac
    rax = t55;

    // 0x141de7b9b: and eax, ecx
    rax = t56;

    // 0x141de7b9d: mov r11, r10
    r11 = v6227;

    // 0x141de7ba0: shr r11, 0x16
    r11 = t57;

    // 0x141de7ba4: mov rsi, r10
    rsi = v6227;

    // 0x141de7ba7: shr rsi, 0x15
    rsi = t58;

    // 0x141de7bab: and esi, 0x2f6b97
    rsi = t59;

    // 0x141de7bb6: setb r13b
    r13 = t60;

    // 0x141de7bbf: seta r8b
    r8 = t61;

    // 0x141de7bc3: add r11d, r13d
    r11 = t62;

    // 0x141de7bcb: lea ebx, [r11 + rdx]
    rbx = t63;

    // 0x141de7bcf: mov r9d, ebx
    r9 = t63;

    // 0x141de7bd2: and r9d, ecx
    r9 = t64;

    // 0x141de7bd5: sub ebx, esi
    rbx = t65;

    // 0x141de7bd7: sub ebx, r8d
    rbx = t66;

    // 0x141de7bda: and ecx, ebx
    rcx = t67;

    // 0x141de7bdc: shl rbx, 0x16
    rbx = t68;

    // 0x141de7be0: or rax, rbx
    rax = t69;

    // 0x141de7be3: mov r14, r10
    r14 = v6227;

    // 0x141de7be6: shr r14, 0x2c
    r14 = t70;

    // 0x141de7bea: shr r10, 0x2b
    r10 = t71;

    // 0x141de7bee: and r10d, 0x97c1a
    r10 = t72;

    // 0x141de7bfe: sete bl
    rbx = t73;

    // 0x141de7c01: and ebx, r13d
    rbx = t74;

    // 0x141de7c0a: setb r11b
    r11 = t75;

    // 0x141de7c0e: or r11d, ebx
    r11 = t76;

    // 0x141de7c11: add esi, r8d
    rsi = t77;

    // 0x141de7c14: neg esi
    rsi = t78;

    // 0x141de7c1e: sete dl
    rdx = t79;

    // 0x141de7c21: and edx, r8d
    rdx = t80;

    // 0x141de7c29: seta sil
    rsi = t81;

    // 0x141de7c37: mov r8, qword ptr [rbp - 0x78]
    r8 = v4033;

    // 0x141de7c3b: mov r9, qword ptr [rbp - 0x70]
    r9 = v4249;

    // 0x141de7c43: or esi, edx
    rsi = t82;

    // 0x141de7c45: or esi, r10d
    rsi = t83;

    // 0x141de7c48: add r11d, r14d
    r11 = t84;

    // 0x141de7c4b: sub r11d, esi
    r11 = t85;

    // 0x141de7c58: and rdx, rax
    rdx = t86;

    // 0x141de7c5b: add r11d, 0xcbe0d
    r11 = t87;

    // 0x141de7c62: shl r11, 0x2c
    r11 = t88;

    // 0x141de7c66: or rdx, r11
    rdx = t89;

    // 0x141de7c69: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4573;

    // 0x141de7c6d: sub rcx, rdx
    rcx = t90;

    // 0x141de7c70: mov rax, rcx
    rax = v6640;

    // 0x141de7c73: mov rbx, rcx
    rbx = v6640;

    // 0x141de7c76: mov r8, qword ptr [rbp - 0x30]
    r8 = v4791;

    // 0x141de7c7e: sub r15, rdx
    r15 = t91;

    // 0x141de7c85: sub r15, rax
    r15 = v6658;

    // 0x141de7c88: sub rbx, rax
    rbx = v6650;

    // 0x141de7c8b: lea r11, [rax + rdx]
    r11 = v6631;

    // 0x141de7c8f: mov rax, r15
    rax = v6677;

    // 0x141de7c92: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5070;

    // 0x141de7c9a: add r11, rax
    r11 = v6693;

    // 0x141de7c9d: sub rbx, rax
    rbx = v6685;

    // 0x141de7ca0: sub r15, rax
    r15 = v6677;

    // 0x141de7ca3: mov rax, rbx
    rax = v6711;

    // 0x141de7ca6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5098;

    // 0x141de7cae: add r11, rax
    r11 = v6703;

    // 0x141de7cb1: sub r15, rax
    r15 = v6719;

    // 0x141de7cb4: sub rbx, rax
    rbx = v6711;

    // 0x141de7ccf: add rax, r9
    rax = v6765;

    // 0x141de7cda: sub r9, rax
    r9 = v6761;

    // 0x141de7cdd: lea rax, [r9 + r12]
    rax = v6198;

    // 0x141de7cef: sub r9, rax
    r9 = v6790;

    // 0x141de7cfc: add rdx, r9
    rdx = v6831;

    // 0x141de7cff: mov r13, qword ptr [rbp - 0xc0]
    r13 = v5352;

    // 0x141de7d0e: sub r9, rdx
    r9 = v6823;

    // 0x141de7d1b: add rdx, r9
    rdx = v6866;

    // 0x141de7d1e: mov r10, qword ptr [rbp - 0x18]
    r10 = v5622;

    // 0x141de7d2a: sub r9, rdx
    r9 = v6858;

    // 0x141de7d37: add r14, r9
    r14 = v6901;

    // 0x141de7d3a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5847;

    // 0x141de7d46: sub r9, r14
    r9 = v6893;

    // 0x141de7d53: add r14, r9
    r14 = v6936;

    // 0x141de7d5e: mov r14, rdi
    r14 = v6111;

    // 0x141de7d61: or r14, rdx
    r14 = v6911;

    // 0x141de7d64: mov rdx, r15
    rdx = v6743;

    // 0x141de7d6b: add r11, rdx
    r11 = v6735;

    // 0x141de7d6e: mov rax, rbx
    rax = v6751;

    // 0x141de7d71: sub rax, rdx
    rax = v6984;

    // 0x141de7d74: sub r15, rdx
    r15 = v6743;

    // 0x141de7d7b: add r11, rax
    r11 = v6976;

    // 0x141de7d7e: sub r15, rax
    r15 = v6994;

    // 0x141de7d85: add r15, r11
    r15 = v7006;

    // 0x141de7d88: mov r12, qword ptr [rbp - 0x98]
    r12 = v2792;

    // 0x141de7d8f: mov rax, qword ptr [rbp - 0x10]
    rax = v6208;

    // 0x141de7da6: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v2794;

    // 0x141de7db0: mov rax, qword ptr [rbp - 0xd0]
    rax = v4586;

    // 0x141de7db7: sub rax, rdi
    rax = t92;

    // 0x141de7dc4: add r9, rax
    r9 = t93;

    // 0x141de7de6: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2829;

    // 0x141de7ded: add r11, r15
    r11 = v7110;

    // 0x141de7df6: sub r10, r8
    r10 = v7128;

    // 0x141de7e0e: sub r9, r10
    r9 = v7083;

    // 0x141de7e11: mov rsi, r9
    rsi = v7160;

    // 0x141de7e28: sub rax, r8
    rax = v7183;

    // 0x141de7e2b: sub rax, rdx
    rax = v7191;

    // 0x141de7e2e: sub rax, rsi
    rax = v7199;

    // 0x141de7e4e: sub rax, r8
    rax = v7234;

    // 0x141de7e51: sub rax, rdx
    rax = v7242;

    // 0x141de7e58: sub r9, rsi
    r9 = v7160;

    // 0x141de7e5b: sub r9, rcx
    r9 = v7262;

    // 0x141de7e5e: mov r15, qword ptr [rbp - 0x18]
    r15 = v5622;

    // 0x141de7e66: sub rax, rsi
    rax = v7250;

    // 0x141de7e69: sub rax, rcx
    rax = v7284;

    // 0x141de7e6c: sub rax, r9
    rax = v7292;

    // 0x141de7e7c: add rdi, r10
    rdi = v7064;

    // 0x141de7e7f: add rdi, rsi
    rdi = v7318;

    // 0x141de7e82: add rdi, rcx
    rdi = v7326;

    // 0x141de7e85: add rdi, r9
    rdi = v7334;

    // 0x141de7e99: add rax, rdx
    rax = v7352;

    // 0x141de7eae: mov rax, qword ptr [rbp - 0xd8]
    rax = v4601;

    // 0x141de7eb5: sub rax, rdx
    rax = t94;

    // 0x141de7ec2: add r10, rax
    r10 = t95;

    // 0x141de7f01: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5098;

    // 0x141de7f05: or rsi, rbx
    rsi = v7459;

    // 0x141de7f08: imul rsi, r10
    rsi = v7404;

    // 0x141de7f0c: add rdx, rsi
    rdx = t96;

    // 0x141de7f0f: sub rax, rdx
    rax = t97;

    // 0x141de7f1c: add r8, rax
    r8 = t98;

    // 0x141de7f23: sub r10, r8
    r10 = v7404;

    // 0x141de7f2d: sub rcx, rdx
    rcx = t99;

    // 0x141de7f30: sub rcx, r8
    rcx = v7529;

    // 0x141de7f33: sub rcx, r10
    rcx = v7537;

    // 0x141de7f40: add rax, rcx
    rax = t100;

    // 0x141de7f43: add r8, rdx
    r8 = v7479;

    // 0x141de7f46: add r8, r10
    r8 = v7563;

    // 0x141de7f53: add rcx, r8
    rcx = t101;

    // 0x141de7f5a: add rcx, rax
    rcx = v7581;

    // 0x141de7f65: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3470;

    // 0x141de7f6c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4207;

    // 0x141de7f8e: or rcx, r15
    rcx = v7643;

    // 0x141de7f91: imul rcx, rax
    rcx = v7626;

    // 0x141de7f95: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3512;

    // 0x141de7f9c: mov rax, r9
    rax = v7661;

    // 0x141de7fc6: add rax, rdx
    rax = v7709;

    // 0x141de7fd1: mov rax, r13
    rax = v6841;

    // 0x141de7fd4: mov r10, qword ptr [rbp - 0x38]
    r10 = v5070;

    // 0x141de7fd8: or rax, r10
    rax = v7734;

    // 0x141de7fdb: or rax, rbx
    rax = v7466;

    // 0x141de7fde: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4791;

    // 0x141de7fe2: or rax, rsi
    rax = v7750;

    // 0x141de7fe5: or rax, r15
    rax = v7278;

    // 0x141de7fe8: or rax, r14
    rax = v6963;

    // 0x141de7feb: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4616;

    // 0x141de7ff2: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6631;

    // 0x141de7ff6: sub rcx, rdx
    rcx = t102;

    // 0x141de7ffd: add rcx, rdx
    rcx = v7775;

    // 0x141de8008: mov rax, qword ptr [rbp - 0x90]
    rax = v4629;

    // 0x141de800f: sub rax, rdi
    rax = t103;

    // 0x141de801c: add rcx, rax
    rcx = t104;

    // 0x141de801f: mov rax, rsi
    rax = v7750;

    // 0x141de8026: add rdi, rax
    rdi = v7432;

    // 0x141de8029: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3450;

    // 0x141de8044: add rax, rdx
    rax = v7862;

    // 0x141de8047: sub rcx, rax
    rcx = v7820;

    // 0x141de804a: mov rax, rcx
    rax = v7874;

    // 0x141de8054: sub r8, rdx
    r8 = v7888;

    // 0x141de8057: sub r8, rax
    r8 = v7896;

    // 0x141de806b: sub rcx, rax
    rcx = v7874;

    // 0x141de806e: sub rcx, rsi
    rcx = v7926;

    // 0x141de8075: mov r8, r9
    r8 = v7661;

    // 0x141de807b: sub r8, rdx
    r8 = v7948;

    // 0x141de807e: sub r8, rax
    r8 = v7956;

    // 0x141de8081: sub r8, rsi
    r8 = v7964;

    // 0x141de8084: sub r8, rcx
    r8 = v7972;

    // 0x141de8087: mov r9, r8
    r9 = v7980;

    // 0x141de809b: add rdx, rdi
    rdx = v7834;

    // 0x141de809e: add rdx, rax
    rdx = v8004;

    // 0x141de80a1: add rdx, rsi
    rdx = v8012;

    // 0x141de80a4: add rdx, rcx
    rdx = v8020;

    // 0x141de80b4: add rax, r8
    rax = v8038;

    // 0x141de80bf: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5169;

    // 0x141de80c6: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5651;

    // 0x141de80ca: sub rdx, rcx
    rdx = t105;

    // 0x141de80d7: add rax, rdx
    rax = t106;

    // 0x141de80de: add rcx, qword ptr [rbp - 0x40]
    rcx = t107;

    // 0x141de80e2: mov rdx, rcx
    rdx = v8091;

    // 0x141de80ef: add rcx, rdx
    rcx = t108;

    // 0x141de80f2: add rcx, rax
    rcx = v8103;

    // 0x141de80fd: add r11, qword ptr [rbp - 0x78]
    r11 = v7112;

    // 0x141de8101: add r11, qword ptr [rbp - 0x70]
    r11 = v8130;

    // 0x141de8105: add r11, qword ptr [rbp - 0x68]
    r11 = v8138;

    // 0x141de8109: add r11, qword ptr [rbp - 0x60]
    r11 = v8146;

    // 0x141de810d: add r11, qword ptr [rbp - 0x48]
    r11 = v8154;

    // 0x141de8111: add r11, qword ptr [rbp - 0x50]
    r11 = v8162;

    // 0x141de812d: pop rbp
    rbp = v2057;

    // 0x14039fcc8: mov rsp, r12
    rsp = v7034;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7026;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7364;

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
    r9 = v7593;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7713;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7789;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8046;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400ccdbd: mov rdi, r8
    rdi = v8228;

    // 0x1400ccdc0: mov rsi, rdx
    rsi = v8278;

    // 0x1400ccdc3: mov rax, rcx
    rax = v8222;

    // 0x1400ccdc6: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x1400ccdd0: mov r9, rcx
    r9 = v8222;

    // 0x1400ccdd3: imul r9, r8
    r9 = t109;

    // 0x1400ccdd7: mov rdx, r9
    rdx = v8378;

    // 0x1400ccdda: shr rdx, 0x20
    rdx = t110;

    // 0x1400ccdde: mov rcx, r9
    rcx = v8378;

    // 0x1400ccde1: shr rcx, 0x3c
    rcx = t111;

    // 0x1400ccde5: mov r10, rdx
    r10 = v8384;

    // 0x1400ccde8: shr r10, cl
    r10 = t112;

    // 0x1400ccdeb: sub rdi, rsi
    rdi = 0x1d4c0;

    // 0x1400ccdf4: xor r10, r9
    r10 = t113;

    // 0x1400ccdf7: imul r10, r8
    r10 = t114;

    // 0x1400ccdfb: xor r10, rax
    r10 = t115;

    // 0x1400ccdfe: shr rdx, cl
    rdx = t116;

    // 0x1400cce0b: imul r15, r10
    r15 = t117;

    // 0x1400cce0f: xor rdx, r9
    rdx = t118;

    // 0x1400cce12: imul rdx, r8
    rdx = t119;

    // 0x1400cce16: xor rdx, rax
    rdx = t120;

    // 0x1400cce23: imul rcx, rdx
    rcx = t121;

    // 0x1400cce31: xor rbx, rax
    rbx = t122;

    // 0x1400cce34: xor rbx, rcx
    rbx = t123;

    // 0x1400cce3e: sub rax, r15
    rax = t124;

    // 0x1400cce41: mov rcx, rbx
    rcx = v8482;

    // 0x1400cce44: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t125;
    *(uint8_t*)0x7fff001fee4e = t126;
    *(uint8_t*)0x7fff001fee4d = t127;
    *(uint8_t*)0x7fff001fee4c = t128;
    *(uint8_t*)0x7fff001fee4b = t129;
    *(uint8_t*)0x7fff001fee4a = t130;
    *(uint8_t*)0x7fff001fee49 = t131;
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
    *(uint8_t*)0x7fff001fee77 = t132;
    *(uint8_t*)0x7fff001fee76 = t133;
    *(uint8_t*)0x7fff001fee75 = t134;
    *(uint8_t*)0x7fff001fee74 = t135;
    *(uint8_t*)0x7fff001fee73 = t136;
    *(uint8_t*)0x7fff001fee72 = t137;
    *(uint8_t*)0x7fff001fee71 = t138;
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
    *(uint8_t*)0x7fff001fee97 = t139;
    *(uint8_t*)0x7fff001fee96 = t140;
    *(uint8_t*)0x7fff001fee95 = t141;
    *(uint8_t*)0x7fff001fee94 = t142;
    *(uint8_t*)0x7fff001fee93 = t143;
    *(uint8_t*)0x7fff001fee92 = t144;
    *(uint8_t*)0x7fff001fee91 = t145;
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
    *(uint8_t*)0x7fff001feecf = t146;
    *(uint8_t*)0x7fff001feece = t147;
    *(uint8_t*)0x7fff001feecd = t148;
    *(uint8_t*)0x7fff001feecc = t149;
    *(uint8_t*)0x7fff001feecb = t150;
    *(uint8_t*)0x7fff001feeca = t151;
    *(uint8_t*)0x7fff001feec9 = t152;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t153;
    *(uint8_t*)0x7fff001fee26 = t154;
    *(uint8_t*)0x7fff001fee25 = t155;
    *(uint8_t*)0x7fff001fee24 = t156;
    *(uint8_t*)0x7fff001fee23 = t157;
    *(uint8_t*)0x7fff001fee22 = t158;
    *(uint8_t*)0x7fff001fee21 = t159;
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
    *(uint8_t*)0x7fff001fef2f = t160;
    *(uint8_t*)0x7fff001fef2e = t161;
    *(uint8_t*)0x7fff001fef2d = t162;
    *(uint8_t*)0x7fff001fef2c = t163;
    *(uint8_t*)0x7fff001fef2b = t164;
    *(uint8_t*)0x7fff001fef2a = t165;
    *(uint8_t*)0x7fff001fef29 = t166;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t167;
    *(uint8_t*)0x7fff001fef3e = t168;
    *(uint8_t*)0x7fff001fef3d = t169;
    *(uint8_t*)0x7fff001fef3c = t170;
    *(uint8_t*)0x7fff001fef3b = t171;
    *(uint8_t*)0x7fff001fef3a = t172;
    *(uint8_t*)0x7fff001fef39 = t173;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t174;
    *(uint8_t*)0x7fff001fef46 = t175;
    *(uint8_t*)0x7fff001fef45 = t176;
    *(uint8_t*)0x7fff001fef44 = t177;
    *(uint8_t*)0x7fff001fef43 = t178;
    *(uint8_t*)0x7fff001fef42 = t179;
    *(uint8_t*)0x7fff001fef41 = t180;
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
    *(uint8_t*)0x7fff001fef67 = t181;
    *(uint8_t*)0x7fff001fef66 = t182;
    *(uint8_t*)0x7fff001fef65 = t183;
    *(uint8_t*)0x7fff001fef64 = t184;
    *(uint8_t*)0x7fff001fef63 = t185;
    *(uint8_t*)0x7fff001fef62 = t186;
    *(uint8_t*)0x7fff001fef61 = t187;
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
    *(uint8_t*)0x7fff001fef97 = t188;
    *(uint8_t*)0x7fff001fef96 = t189;
    *(uint8_t*)0x7fff001fef95 = t190;
    *(uint8_t*)0x7fff001fef94 = t191;
    *(uint8_t*)0x7fff001fef93 = t192;
    *(uint8_t*)0x7fff001fef92 = t193;
    *(uint8_t*)0x7fff001fef91 = t194;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t195;
    *(uint8_t*)0x7fff001fef9e = t196;
    *(uint8_t*)0x7fff001fef9d = t197;
    *(uint8_t*)0x7fff001fef9c = t198;
    *(uint8_t*)0x7fff001fef9b = t199;
    *(uint8_t*)0x7fff001fef9a = t200;
    *(uint8_t*)0x7fff001fef99 = t201;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t202;
    *(uint8_t*)0x7fff001fefb6 = t203;
    *(uint8_t*)0x7fff001fefb5 = t204;
    *(uint8_t*)0x7fff001fefb4 = t205;
    *(uint8_t*)0x7fff001fefb3 = t206;
    *(uint8_t*)0x7fff001fefb2 = t207;
    *(uint8_t*)0x7fff001fefb1 = t208;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14043f654: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428be739: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428be74a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141de6ff0: push rbp
    *(uint8_t*)0x7fff001fee37 = t181;
    *(uint8_t*)0x7fff001fee36 = t182;
    *(uint8_t*)0x7fff001fee35 = t183;
    *(uint8_t*)0x7fff001fee34 = t184;
    *(uint8_t*)0x7fff001fee33 = t185;
    *(uint8_t*)0x7fff001fee32 = t186;
    *(uint8_t*)0x7fff001fee31 = t187;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141de7010: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xd4607b36feb0c06b;

    // 0x141de7013: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141de7023: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xd4607b36feb0c06c;

    // 0x141de7031: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2829;

    // 0x141de7071: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x9695b299749581d5;

    // 0x141de7074: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141de7085: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x9695b299749581d6;

    // 0x141de70b3: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2957;

    // 0x141de70c3: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x30b7bb077ce2592e;

    // 0x141de70ca: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2993;

    // 0x141de70ee: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3033;

    // 0x141de71b4: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3253;

    // 0x141de71bb: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x141de71cf: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3293;

    // 0x141de7247: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3429;

    // 0x141de725b: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x48;
    *(uint8_t*)0x7fff001fed3e = 0x7a;
    *(uint8_t*)0x7fff001fed3d = 0x37;
    *(uint8_t*)0x7fff001fed3c = 0x5e;
    *(uint8_t*)0x7fff001fed3b = 0xa3;
    *(uint8_t*)0x7fff001fed3a = 0x36;
    *(uint8_t*)0x7fff001fed39 = 0x2b;
    *(uint64_t*)0x7fff001fed38 = v3450;

    // 0x141de726f: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xbf;
    *(uint8_t*)0x7fff001fed4e = 0xe2;
    *(uint8_t*)0x7fff001fed4d = 0xda;
    *(uint8_t*)0x7fff001fed4c = 0x96;
    *(uint8_t*)0x7fff001fed4b = 0x2d;
    *(uint8_t*)0x7fff001fed4a = 0xd9;
    *(uint8_t*)0x7fff001fed49 = 0xe2;
    *(uint64_t*)0x7fff001fed48 = v3470;

    // 0x141de7297: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x6c;
    *(uint8_t*)0x7fff001fed46 = 0xff;
    *(uint8_t*)0x7fff001fed45 = 0x2;
    *(uint8_t*)0x7fff001fed44 = 0x83;
    *(uint8_t*)0x7fff001fed43 = 0xb;
    *(uint8_t*)0x7fff001fed42 = 0x2a;
    *(uint8_t*)0x7fff001fed41 = 0xe7;
    *(uint64_t*)0x7fff001fed40 = v3512;

    // 0x141de72cc: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3580;

    // 0x141de732e: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v3696;

    // 0x141de7342: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3725;

    // 0x141de736a: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2827;

    // 0x141de73af: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v3854;

    // 0x141de73d4: mov eax, dword ptr [rax + 0x158]
    *(bytes<0>*)<sym> = t209;

    // 0x141de7403: mov dword ptr [rbp - 0x50], ebx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x141de7417: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3912;

    // 0x141de7435: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v4033;

    // 0x141de7474: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0xf;
    *(uint8_t*)0x7fff001fed96 = 0x60;
    *(uint8_t*)0x7fff001fed95 = 0xa3;
    *(uint8_t*)0x7fff001fed94 = 0xa2;
    *(uint8_t*)0x7fff001fed93 = 0xb4;
    *(uint8_t*)0x7fff001fed92 = 0xb;
    *(uint8_t*)0x7fff001fed91 = 0xfb;
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x141de74f8: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v4249;

    // 0x141de757b: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4207;

    // 0x141de75e7: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v4514;

    // 0x141de75ef: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v4529;

    // 0x141de7603: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x9;
    *(uint8_t*)0x7fff001fedf6 = 0x19;
    *(uint8_t*)0x7fff001fedf5 = 0x4c;
    *(uint8_t*)0x7fff001fedf4 = 0x8e;
    *(uint8_t*)0x7fff001fedf3 = 0xb7;
    *(uint8_t*)0x7fff001fedf2 = 0x85;
    *(uint8_t*)0x7fff001fedf1 = 0x92;
    *(uint64_t*)0x7fff001fedf0 = v4560;

    // 0x141de760b: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t210;
    *(uint8_t*)0x7fff001fedce = t211;
    *(uint8_t*)0x7fff001fedcd = t212;
    *(uint8_t*)0x7fff001fedcc = t213;
    *(uint8_t*)0x7fff001fedcb = t214;
    *(uint8_t*)0x7fff001fedca = t215;
    *(uint8_t*)0x7fff001fedc9 = t216;
    *(uint64_t*)0x7fff001fedc8 = v4573;

    // 0x141de7613: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t217;
    *(uint8_t*)0x7fff001fed66 = t218;
    *(uint8_t*)0x7fff001fed65 = t219;
    *(uint8_t*)0x7fff001fed64 = t220;
    *(uint8_t*)0x7fff001fed63 = t221;
    *(uint8_t*)0x7fff001fed62 = t222;
    *(uint8_t*)0x7fff001fed61 = t223;
    *(uint64_t*)0x7fff001fed60 = v4586;

    // 0x141de7628: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t224;
    *(uint8_t*)0x7fff001fed5e = t225;
    *(uint8_t*)0x7fff001fed5d = t226;
    *(uint8_t*)0x7fff001fed5c = t227;
    *(uint8_t*)0x7fff001fed5b = t228;
    *(uint8_t*)0x7fff001fed5a = t229;
    *(uint8_t*)0x7fff001fed59 = t230;
    *(uint64_t*)0x7fff001fed58 = v4601;

    // 0x141de763d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t231;
    *(uint8_t*)0x7fff001fedae = t232;
    *(uint8_t*)0x7fff001fedad = t233;
    *(uint8_t*)0x7fff001fedac = t234;
    *(uint8_t*)0x7fff001fedab = t235;
    *(uint8_t*)0x7fff001fedaa = t236;
    *(uint8_t*)0x7fff001feda9 = t237;
    *(uint64_t*)0x7fff001feda8 = v4616;

    // 0x141de764b: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t238;
    *(uint8_t*)0x7fff001feda6 = t239;
    *(uint8_t*)0x7fff001feda5 = t240;
    *(uint8_t*)0x7fff001feda4 = t241;
    *(uint8_t*)0x7fff001feda3 = t242;
    *(uint8_t*)0x7fff001feda2 = t243;
    *(uint8_t*)0x7fff001feda1 = t244;
    *(uint64_t*)0x7fff001feda0 = v4629;

    // 0x141de7684: mov qword ptr [r13 + rcx], r8
    *(uint8_t*)0x7fff001fed37 = t245;
    *(uint8_t*)0x7fff001fed36 = t246;
    *(uint8_t*)0x7fff001fed35 = t247;
    *(uint8_t*)0x7fff001fed34 = t248;
    *(uint8_t*)0x7fff001fed33 = t249;
    *(uint8_t*)0x7fff001fed32 = t250;
    *(uint8_t*)0x7fff001fed31 = t251;
    *(uint64_t*)0x7fff001fed30 = v4614;

    // 0x141de769f: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x659b43bb2cd9ff9b;

    // 0x141de76d1: mov qword ptr [r11 + r14], rcx
    *(uint64_t*)0x7fff001fed30 = v4778;

    // 0x141de76db: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4791;

    // 0x141de7771: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t252;
    *(uint8_t*)0x7fff001fed7e = t253;
    *(uint8_t*)0x7fff001fed7d = t254;
    *(uint8_t*)0x7fff001fed7c = t255;
    *(uint8_t*)0x7fff001fed7b = t256;
    *(uint8_t*)0x7fff001fed7a = t257;
    *(uint8_t*)0x7fff001fed79 = t258;
    *(uint64_t*)0x7fff001fed78 = v4599;

    // 0x141de77cc: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5070;

    // 0x141de77e5: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5098;

    // 0x141de7818: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t259;
    *(uint8_t*)0x7fff001fed6e = t260;
    *(uint8_t*)0x7fff001fed6d = t261;
    *(uint8_t*)0x7fff001fed6c = t262;
    *(uint8_t*)0x7fff001fed6b = t263;
    *(uint8_t*)0x7fff001fed6a = t264;
    *(uint8_t*)0x7fff001fed69 = t265;
    *(uint64_t*)0x7fff001fed68 = v5169;

    // 0x141de78b1: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5352;

    // 0x141de78ce: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x37fc03e55f539c40;

    // 0x141de7914: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdb48a3f311536a7d;

    // 0x141de794c: mov qword ptr [rbx + r11], rcx
    *(uint8_t*)0x7fff001fed37 = 0x46;
    *(uint8_t*)0x7fff001fed36 = 0x59;
    *(uint8_t*)0x7fff001fed35 = 0xe3;
    *(uint8_t*)0x7fff001fed34 = 0xe2;
    *(uint64_t*)0x7fff001fed30 = v5521;

    // 0x141de7967: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe3d574f40f424fdc;

    // 0x141de7999: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5622;

    // 0x141de79a7: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0xc9;
    *(uint8_t*)0x7fff001fedb6 = 0xb6;
    *(uint8_t*)0x7fff001fedb5 = 0xd5;
    *(uint8_t*)0x7fff001fedb4 = 0xef;
    *(uint8_t*)0x7fff001fedb3 = 0xc2;
    *(uint8_t*)0x7fff001fedb2 = 0x72;
    *(uint8_t*)0x7fff001fedb1 = 0xc;
    *(uint64_t*)0x7fff001fedb0 = v5651;

    // 0x141de79b4: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5369;

    // 0x141de7a48: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5847;

    // 0x141de7a60: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x536d43a9090f76ae;

    // 0x141de7aa6: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x85c5726c40a2fca1;

    // 0x141de7ade: mov dword ptr [r12 + rcx], r14d
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x141de7af8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x67d3035fe5842c6f;

    // 0x141de7b6c: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x48;
    *(uint8_t*)0x7fff001fee26 = 0x9;
    *(uint8_t*)0x7fff001fee25 = 0x5d;
    *(uint8_t*)0x7fff001fee24 = 0x1e;
    *(uint8_t*)0x7fff001fee23 = 0x1a;
    *(uint8_t*)0x7fff001fee22 = 0x7f;
    *(uint8_t*)0x7fff001fee21 = 0xc9;
    *(uint64_t*)0x7fff001fee20 = v6208;

    // 0x141de7b77: mov eax, r10d
    *(bytes<0>*)<sym> = t266;

    // 0x141de7b7a: and eax, 0x11b2ac
    *(bytes<0>*)<sym> = t267;

    // 0x141de7b7f: add eax, eax
    *(bytes<0>*)<sym> = t268;

    // 0x141de7b86: lea ebx, [r10 + rdx]
    *(bytes<0>*)<sym> = t269;

    // 0x141de7b8f: and ebx, ecx
    *(bytes<0>*)<sym> = t270;

    // 0x141de7b91: neg eax
    *(bytes<0>*)<sym> = t271;

    // 0x141de7b93: add eax, r10d
    *(bytes<0>*)<sym> = t272;

    // 0x141de7b96: add eax, 0x31b2ac
    *(bytes<0>*)<sym> = t273;

    // 0x141de7b9b: and eax, ecx
    *(bytes<0>*)<sym> = t274;

    // 0x141de7bab: and esi, 0x2f6b97
    *(bytes<0>*)<sym> = t275;

    // 0x141de7bb4: cmp ebx, edx
    *(bytes<0>*)<sym> = t276;

    // 0x141de7bbd: cmp eax, ebx
    *(bytes<0>*)<sym> = t277;

    // 0x141de7bc3: add r11d, r13d
    *(bytes<0>*)<sym> = t278;

    // 0x141de7bcb: lea ebx, [r11 + rdx]
    *(bytes<0>*)<sym> = t279;

    // 0x141de7bd2: and r9d, ecx
    *(bytes<0>*)<sym> = t280;

    // 0x141de7bd5: sub ebx, esi
    *(bytes<0>*)<sym> = t281;

    // 0x141de7bd7: sub ebx, r8d
    *(bytes<0>*)<sym> = t282;

    // 0x141de7bda: and ecx, ebx
    *(bytes<0>*)<sym> = t283;

    // 0x141de7bee: and r10d, 0x97c1a
    *(bytes<0>*)<sym> = t284;

    // 0x141de7bf7: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = t285;

    // 0x141de7c01: and ebx, r13d
    *(bytes<0>*)<sym> = t286;

    // 0x141de7c07: cmp r9d, edx
    *(bytes<0>*)<sym> = t287;

    // 0x141de7c0e: or r11d, ebx
    *(bytes<0>*)<sym> = t288;

    // 0x141de7c11: add esi, r8d
    *(bytes<0>*)<sym> = t289;

    // 0x141de7c14: neg esi
    *(bytes<0>*)<sym> = t290;

    // 0x141de7c18: test esi, 0x3fffff
    *(bytes<0>*)<sym> = t291;

    // 0x141de7c21: and edx, r8d
    *(bytes<0>*)<sym> = t292;

    // 0x141de7c26: cmp ecx, r9d
    *(bytes<0>*)<sym> = t293;

    // 0x141de7c3f: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xc;
    *(uint8_t*)0x7fff001ff009 = 0xcd;
    *(uint64_t*)0x7fff001ff008 = v6559;

    // 0x141de7c43: or esi, edx
    *(bytes<0>*)<sym> = t294;

    // 0x141de7c45: or esi, r10d
    *(bytes<0>*)<sym> = t295;

    // 0x141de7c48: add r11d, r14d
    *(bytes<0>*)<sym> = t296;

    // 0x141de7c4b: sub r11d, esi
    *(bytes<0>*)<sym> = t297;

    // 0x141de7c5b: add r11d, 0xcbe0d
    *(bytes<0>*)<sym> = t298;

    // 0x141de7c81: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t299;
    *(uint8_t*)0x7fff001fee16 = t300;
    *(uint8_t*)0x7fff001fee15 = t301;
    *(uint8_t*)0x7fff001fee14 = t302;
    *(uint8_t*)0x7fff001fee13 = t303;
    *(uint8_t*)0x7fff001fee12 = t304;
    *(uint8_t*)0x7fff001fee11 = t305;
    *(uint64_t*)0x7fff001fee10 = v6631;

    // 0x141de7cd6: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6775;

    // 0x141de7ceb: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6808;

    // 0x141de7d0a: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6843;

    // 0x141de7d26: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6878;

    // 0x141de7d42: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6913;

    // 0x141de7d5a: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6946;

    // 0x141de7d93: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0x48;
    *(uint8_t*)0x7fff001fee46 = 0x9;
    *(uint8_t*)0x7fff001fee45 = 0x5d;
    *(uint8_t*)0x7fff001fee44 = 0x1e;
    *(uint8_t*)0x7fff001fee43 = 0x1a;
    *(uint8_t*)0x7fff001fee42 = 0x7f;
    *(uint8_t*)0x7fff001fee41 = 0xc9;
    *(uint64_t*)0x7fff001fee40 = v7036;

    // 0x141de7d97: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t306;
    *(uint8_t*)0x7fff001fee4e = t307;
    *(uint8_t*)0x7fff001fee4d = t308;
    *(uint8_t*)0x7fff001fee4c = t309;
    *(uint8_t*)0x7fff001fee4b = t310;
    *(uint8_t*)0x7fff001fee4a = t311;
    *(uint8_t*)0x7fff001fee49 = t312;
    *(uint64_t*)0x7fff001fee48 = v7026;

    // 0x141de7e9c: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x3;
    *(uint8_t*)0x7fff001fee71 = 0xa9;
    *(uint64_t*)0x7fff001fee70 = v7364;

    // 0x141de7f5d: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t313;
    *(uint8_t*)0x7fff001fef2e = t314;
    *(uint8_t*)0x7fff001fef2d = t315;
    *(uint8_t*)0x7fff001fef2c = t316;
    *(uint8_t*)0x7fff001fef2b = t317;
    *(uint8_t*)0x7fff001fef2a = t318;
    *(uint8_t*)0x7fff001fef29 = t319;
    *(uint64_t*)0x7fff001fef28 = v7593;

    // 0x141de7fc9: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7713;

    // 0x141de8000: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t320;
    *(uint8_t*)0x7fff001fef96 = t321;
    *(uint8_t*)0x7fff001fef95 = t322;
    *(uint8_t*)0x7fff001fef94 = t323;
    *(uint8_t*)0x7fff001fef93 = t324;
    *(uint8_t*)0x7fff001fef92 = t325;
    *(uint8_t*)0x7fff001fef91 = t326;
    *(uint64_t*)0x7fff001fef90 = v7789;

    // 0x141de80b7: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1;
    *(uint8_t*)0x7fff001fefb1 = 0xd4;
    *(uint64_t*)0x7fff001fefb0 = v8046;

    // 0x141de80f5: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t327;
    *(uint8_t*)0x7fff001fefde = t328;
    *(uint8_t*)0x7fff001fefdd = t329;
    *(uint8_t*)0x7fff001fefdc = t330;
    *(uint8_t*)0x7fff001fefdb = t331;
    *(uint8_t*)0x7fff001fefda = t332;
    *(uint8_t*)0x7fff001fefd9 = t333;
    *(uint64_t*)0x7fff001fefd8 = v8111;

    // 0x14039fccb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xfc;
    *(uint64_t*)0x7fff001fee38 = 0x14039fcd0;

    // 0x14039fcd8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xfc;
    *(uint64_t*)0x7fff001feff8 = 0x14039fcdc;

    // 0x1400ccdb2: push r15
    *(uint8_t*)0x7fff001feff7 = t334;
    *(uint8_t*)0x7fff001feff6 = t335;
    *(uint8_t*)0x7fff001feff5 = t336;
    *(uint8_t*)0x7fff001feff4 = t337;
    *(uint8_t*)0x7fff001feff3 = t338;
    *(uint8_t*)0x7fff001feff2 = t339;
    *(uint8_t*)0x7fff001feff1 = t340;
    *(uint64_t*)0x7fff001feff0 = v8258;

    // 0x1400ccdb4: push r14
    *(uint8_t*)0x7fff001fefef = t341;
    *(uint8_t*)0x7fff001fefee = t342;
    *(uint8_t*)0x7fff001fefed = t343;
    *(uint8_t*)0x7fff001fefec = t344;
    *(uint8_t*)0x7fff001fefeb = t345;
    *(uint8_t*)0x7fff001fefea = t346;
    *(uint8_t*)0x7fff001fefe9 = t347;
    *(uint64_t*)0x7fff001fefe8 = v8234;

    // 0x1400ccdb6: push rsi
    *(uint8_t*)0x7fff001fefe7 = t348;
    *(uint8_t*)0x7fff001fefe6 = t349;
    *(uint8_t*)0x7fff001fefe5 = t350;
    *(uint8_t*)0x7fff001fefe4 = t351;
    *(uint8_t*)0x7fff001fefe3 = t352;
    *(uint8_t*)0x7fff001fefe2 = t353;
    *(uint8_t*)0x7fff001fefe1 = t354;
    *(uint64_t*)0x7fff001fefe0 = v8242;

    // 0x1400ccdb7: push rdi
    *(uint8_t*)0x7fff001fefdf = t355;
    *(uint8_t*)0x7fff001fefde = t356;
    *(uint8_t*)0x7fff001fefdd = t357;
    *(uint8_t*)0x7fff001fefdc = t358;
    *(uint8_t*)0x7fff001fefdb = t359;
    *(uint8_t*)0x7fff001fefda = t360;
    *(uint8_t*)0x7fff001fefd9 = t361;
    *(uint64_t*)0x7fff001fefd8 = v8274;

    // 0x1400ccdb8: push rbx
    *(uint8_t*)0x7fff001fefd7 = t362;
    *(uint8_t*)0x7fff001fefd6 = t363;
    *(uint8_t*)0x7fff001fefd5 = t364;
    *(uint8_t*)0x7fff001fefd4 = t365;
    *(uint8_t*)0x7fff001fefd3 = t366;
    *(uint8_t*)0x7fff001fefd2 = t367;
    *(uint8_t*)0x7fff001fefd1 = t368;
    *(uint64_t*)0x7fff001fefd0 = v8272;

    // 0x1400cce44: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0xc;
    *(uint8_t*)0x7fff001fefa9 = 0xce;
    *(uint64_t*)0x7fff001fefa8 = 0x1400cce46;

    // 0xc5626519154d7922: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t369;
    *(uint8_t*)0xc5626519154d7922 = t369;

    // 0xc5626519154d7924: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t370;
    *(uint8_t*)0xc5626519154d7922 = t370;

    // 0xc5626519154d7926: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t371;
    *(uint8_t*)0xc5626519154d7922 = t371;

    // 0xc5626519154d7928: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t372;
    *(uint8_t*)0xc5626519154d7922 = t372;

    // 0xc5626519154d792a: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t373;
    *(uint8_t*)0xc5626519154d7922 = t373;

    // 0xc5626519154d792c: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t374;
    *(uint8_t*)0xc5626519154d7922 = t374;

    // 0xc5626519154d792e: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t375;
    *(uint8_t*)0xc5626519154d7922 = t375;

    // 0xc5626519154d7930: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t376;
    *(uint8_t*)0xc5626519154d7922 = t376;

    // 0xc5626519154d7932: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t377;
    *(uint8_t*)0xc5626519154d7922 = t377;

    // 0xc5626519154d7934: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t378;
    *(uint8_t*)0xc5626519154d7922 = t378;

    // 0xc5626519154d7936: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t379;
    *(uint8_t*)0xc5626519154d7922 = t379;

    // 0xc5626519154d7938: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t380;
    *(uint8_t*)0xc5626519154d7922 = t380;

    // 0xc5626519154d793a: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t381;
    *(uint8_t*)0xc5626519154d7922 = t381;

    // 0xc5626519154d793c: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t382;
    *(uint8_t*)0xc5626519154d7922 = t382;

    // 0xc5626519154d793e: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t383;
    *(uint8_t*)0xc5626519154d7922 = t383;

    // 0xc5626519154d7940: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t384;
    *(uint8_t*)0xc5626519154d7922 = t384;

    // 0xc5626519154d7942: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t385;
    *(uint8_t*)0xc5626519154d7922 = t385;

    // 0xc5626519154d7944: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t386;
    *(uint8_t*)0xc5626519154d7922 = t386;

    // 0xc5626519154d7946: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t387;
    *(uint8_t*)0xc5626519154d7922 = t387;

    // 0xc5626519154d7948: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t388;
    *(uint8_t*)0xc5626519154d7922 = t388;

    // 0xc5626519154d794a: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t389;
    *(uint8_t*)0xc5626519154d7922 = t389;

    // 0xc5626519154d794c: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t390;
    *(uint8_t*)0xc5626519154d7922 = t390;

    // 0xc5626519154d794e: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t391;
    *(uint8_t*)0xc5626519154d7922 = t391;

    // 0xc5626519154d7950: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t392;
    *(uint8_t*)0xc5626519154d7922 = t392;

    // 0xc5626519154d7952: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t393;
    *(uint8_t*)0xc5626519154d7922 = t393;

    // 0xc5626519154d7954: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t394;
    *(uint8_t*)0xc5626519154d7922 = t394;

    // 0xc5626519154d7956: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t395;
    *(uint8_t*)0xc5626519154d7922 = t395;

    // 0xc5626519154d7958: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t396;
    *(uint8_t*)0xc5626519154d7922 = t396;

    // 0xc5626519154d795a: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t397;
    *(uint8_t*)0xc5626519154d7922 = t397;

    // 0xc5626519154d795c: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t398;
    *(uint8_t*)0xc5626519154d7922 = t398;

    // 0xc5626519154d795e: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t399;
    *(uint8_t*)0xc5626519154d7922 = t399;

    // 0xc5626519154d7960: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t400;
    *(uint8_t*)0xc5626519154d7922 = t400;

    // 0xc5626519154d7962: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t401;
    *(uint8_t*)0xc5626519154d7922 = t401;

    // 0xc5626519154d7964: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t402;
    *(uint8_t*)0xc5626519154d7922 = t402;

    // 0xc5626519154d7966: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t403;
    *(uint8_t*)0xc5626519154d7922 = t403;

    // 0xc5626519154d7968: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t404;
    *(uint8_t*)0xc5626519154d7922 = t404;

    // 0xc5626519154d796a: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t405;
    *(uint8_t*)0xc5626519154d7922 = t405;

    // 0xc5626519154d796c: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t406;
    *(uint8_t*)0xc5626519154d7922 = t406;

    // 0xc5626519154d796e: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t407;
    *(uint8_t*)0xc5626519154d7922 = t407;

    // 0xc5626519154d7970: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t408;
    *(uint8_t*)0xc5626519154d7922 = t408;

    // 0xc5626519154d7972: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t409;
    *(uint8_t*)0xc5626519154d7922 = t409;

    // 0xc5626519154d7974: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t410;
    *(uint8_t*)0xc5626519154d7922 = t410;

    // 0xc5626519154d7976: add byte ptr [rax], al
    *(uint8_t*)0xc5626519154d7922 = t411;
    *(uint8_t*)0xc5626519154d7922 = t411;
```
