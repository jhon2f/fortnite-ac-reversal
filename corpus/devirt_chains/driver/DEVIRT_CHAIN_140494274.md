# Devirtualized pseudocode — chain driver_140494274

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140494274` |
| seed | `0xc761164e1b998776` |
| insns_emulated | `3971` |
| expected_insns | `1036` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa70ff970395c7a1a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 988 |
| raw mem_writes | 6787 |
| stmts after lifting | 2113 |
| constant-only writes before fold | 1266 |
| constant-only writes after fold  | 1266 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 695 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.00 |

## Final register state (meta.final_regs)

```
   rax = 0xa70ff970395c63a8
   rcx = 0x0
   rdx = 0x1
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xa70ff970395c7a1c
```

## CSE common sub-expressions

```
    t1 = (v4109 ^ v4107)
    t2 = (v4111 * v4107)
    t3 = (v4122 >> 0x3c)
    t4 = (v4150 >> 0x20)
    t5 = zext<?>(v4161)
    t6 = (v4154 >> (zext<64>(extract<7:0>(v4124)) & 0x3f))
    t7 = (v4192 ^ v4190)
    t8 = (v4194 * v4190)
    t9 = (v4205 >> 0x3c)
   t10 = (v4214 >> 0x20)
   t11 = zext<?>(v4225)
   t12 = (v4218 >> (zext<64>(extract<7:0>(v4207)) & 0x3f))
   t13 = (v4164 ^ v4118)
   t14 = (v4235 * v4107)
   t15 = (v4228 ^ v4201)
   t16 = (v4246 * v4190)
   t17 = (v4253 ^ v4242)
   t18 = (v4266 ^ v4264)
   t19 = (v4268 * v4264)
   t20 = (v4279 >> 0x3c)
   t21 = (v4288 >> 0x20)
   t22 = zext<?>(v4299)
   t23 = (v4292 >> (zext<64>(extract<7:0>(v4281)) & 0x3f))
   t24 = (v4309 + v4257)
   t25 = (v4302 ^ v4275)
   t26 = (v4319 * v4264)
   t27 = (v4326 ^ v4242)
   t28 = (v4339 ^ v4337)
   t29 = (v4341 * v4337)
   t30 = (v4352 >> 0x3c)
   t31 = (v4361 >> 0x20)
   t32 = zext<?>(v4372)
   t33 = (v4365 >> (zext<64>(extract<7:0>(v4354)) & 0x3f))
   t34 = (v4382 ^ v4330)
   t35 = (v4375 ^ v4348)
   t36 = (v4391 * v4337)
   t37 = (v4398 ^ v4242)
   t38 = (v4409 ^ v4402)
   t39 = (v4411 | v4384)
   t40 = concat(0x0, ((v4430 == 1) ? 0x1 : 0x0))
   t41 = (v3279 ^ v4434)
   t42 = (v4436 * v4434)
   t43 = (v4447 >> 0x3c)
   t44 = (v4456 >> 0x20)
   t45 = zext<?>(v4467)
   t46 = (v4460 >> (zext<64>(extract<7:0>(v4449)) & 0x3f))
   t47 = (v4470 ^ v4443)
   t48 = (v4477 * v4434)
   t49 = (v4484 ^ v4242)
   t50 = concat(0x0, ((v4503 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v4509)
   t52 = (v4311 * v4517)
   t53 = (v4774 - v4748)
   t54 = (v4959 - v4966)
   t55 = (v4982 + v4974)
   t56 = (v4998 * v3294)
   t57 = (v5006 ^ v5004)
   t58 = (v5008 * v5004)
   t59 = (v5019 >> 0x3c)
   t60 = zext<?>(v5056)
   t61 = (v5049 >> (zext<64>(extract<7:0>(v5021)) & 0x3f))
   t62 = (v5076 ^ v5074)
   t63 = (v5078 * v5074)
   t64 = (v5089 >> 0x3c)
   t65 = zext<?>(v5109)
   t66 = (v5102 >> (zext<64>(extract<7:0>(v5091)) & 0x3f))
   t67 = (v5059 ^ v5015)
   t68 = (v5119 * v5004)
   t69 = (v5112 ^ v5085)
   t70 = (v5130 * v5074)
   t71 = (v5126 ^ v5137)
   t72 = (v5150 ^ v5148)
   t73 = (v5152 * v5148)
   t74 = (v5163 >> 0x3c)
   t75 = zext<?>(v5183)
   t76 = (v5176 >> (zext<64>(extract<7:0>(v5165)) & 0x3f))
   t77 = (v5193 ^ v5141)
   t78 = (v5186 ^ v5159)
   t79 = (v5202 * v5148)
   t80 = (v5209 ^ v5137)
   t81 = (v5220 ^ v5213)
   t82 = (v5251 - v5066)
   t83 = (v5222 | v5195)
   t84 = concat(0x0, ((v5283 == 1) ? 0x1 : 0x0))
   t85 = (v5296 ^ v5294)
   t86 = (v5298 * v5294)
   t87 = (v5309 >> 0x3c)
   t88 = zext<?>(v5329)
   t89 = (v5322 >> (zext<64>(extract<7:0>(v5311)) & 0x3f))
   t90 = (v5332 ^ v5305)
   t91 = (v5339 * v5294)
   t92 = (v5346 ^ v5137)
   t93 = concat(0x0, ((v5372 == 1) ? 0x1 : 0x0))
   t94 = (v5000 ^ v5376)
   t95 = (v5378 * v5376)
   t96 = (v5389 >> 0x3c)
   t97 = zext<?>(v5409)
   t98 = (v5402 >> (zext<64>(extract<7:0>(v5391)) & 0x3f))
   t99 = (v5412 ^ v5385)
  t100 = (v5439 * v5376)
  t101 = (v5446 ^ v5137)
  t102 = (v5468 - v5066)
  t103 = (v5486 + v5478)
  t104 = (v5849 - v5841)
  t105 = (v5884 - v5876)
  t106 = (v5066 + v3227)
  t107 = (v5926 + v5918)
  t108 = (v5963 - v5961)
  t109 = (v5984 * v5965)
  t110 = (v5961 + v6002)
  t111 = (v6010 - v6017)
  t112 = (v6027 + v6019)
  t113 = (v5965 - v6043)
  t114 = -(v6017)
  t115 = (v6206 - v6208)
  t116 = (v6263 + v6208)
  t117 = (v7143 * v7154)
  t118 = (v7177 - v7162)
  t119 = (v7193 + v7185)
  t120 = (v7162 + v7152)
  t121 = (v7154 - v7162)
  t122 = -(v7258)
  t123 = (v7370 & 0xffffffffffffff00)
  t124 = (v7379 | v7372)
  t125 = (v7368 - v7381)
  t126 = (v7396 * v7388)
  t127 = (v7381 + v7398)
  t128 = (v7410 - v7402)
  t129 = (v7388 - v7426)
  t130 = -(v7402)
  t131 = (v7543 + v5450)
  t132 = (v7633 * v7641)
  t133 = (v7647 + v7643)
  t134 = (v7669 + v7661)
  t135 = (v7691 + v7683)
  t136 = (v7713 + v7705)
  t137 = (v7641 * v7727)
  t138 = (v7727 + v7733)
  t139 = (v7761 + v7753)
  t140 = (v7729 + v3011)
  t141 = (v7831 + v7823)
  t142 = (v7833 + v7019)
  t143 = extract<63:56>(v2048)
  t144 = extract<55:48>(v2048)
  t145 = extract<47:40>(v2048)
  t146 = extract<39:32>(v2048)
  t147 = extract<31:24>(v2048)
  t148 = extract<23:16>(v2048)
  t149 = extract<15:8>(v2048)
  t150 = extract<63:56>(v2050)
  t151 = extract<55:48>(v2050)
  t152 = extract<47:40>(v2050)
  t153 = extract<39:32>(v2050)
  t154 = extract<31:24>(v2050)
  t155 = extract<23:16>(v2050)
  t156 = extract<15:8>(v2050)
  t157 = extract<63:56>(v2054)
  t158 = extract<55:48>(v2054)
  t159 = extract<47:40>(v2054)
  t160 = extract<39:32>(v2054)
  t161 = extract<31:24>(v2054)
  t162 = extract<23:16>(v2054)
  t163 = extract<15:8>(v2054)
  t164 = extract<63:56>(v2058)
  t165 = extract<55:48>(v2058)
  t166 = extract<47:40>(v2058)
  t167 = extract<39:32>(v2058)
  t168 = extract<31:24>(v2058)
  t169 = extract<23:16>(v2058)
  t170 = extract<15:8>(v2058)
  t171 = extract<63:56>(v2056)
  t172 = extract<55:48>(v2056)
  t173 = extract<47:40>(v2056)
  t174 = extract<39:32>(v2056)
  t175 = extract<31:24>(v2056)
  t176 = extract<23:16>(v2056)
  t177 = extract<15:8>(v2056)
  t178 = extract<63:56>(v2051)
  t179 = extract<55:48>(v2051)
  t180 = extract<47:40>(v2051)
  t181 = extract<39:32>(v2051)
  t182 = extract<31:24>(v2051)
  t183 = extract<23:16>(v2051)
  t184 = extract<15:8>(v2051)
  t185 = extract<63:56>(v2053)
  t186 = extract<55:48>(v2053)
  t187 = extract<47:40>(v2053)
  t188 = extract<39:32>(v2053)
  t189 = extract<31:24>(v2053)
  t190 = extract<23:16>(v2053)
  t191 = extract<15:8>(v2053)
  t192 = extract<63:56>(v2055)
  t193 = extract<55:48>(v2055)
  t194 = extract<47:40>(v2055)
  t195 = extract<39:32>(v2055)
  t196 = extract<31:24>(v2055)
  t197 = extract<23:16>(v2055)
  t198 = extract<15:8>(v2055)
  t199 = extract<63:56>(v2057)
  t200 = extract<55:48>(v2057)
  t201 = extract<47:40>(v2057)
  t202 = extract<39:32>(v2057)
  t203 = extract<31:24>(v2057)
  t204 = extract<23:16>(v2057)
  t205 = extract<15:8>(v2057)
  t206 = extract<63:56>(v2403)
  t207 = extract<55:48>(v2403)
  t208 = extract<47:40>(v2403)
  t209 = extract<39:32>(v2403)
  t210 = extract<31:24>(v2403)
  t211 = extract<23:16>(v2403)
  t212 = extract<15:8>(v2403)
  t213 = extract<63:56>(v2059)
  t214 = extract<55:48>(v2059)
  t215 = extract<47:40>(v2059)
  t216 = extract<39:32>(v2059)
  t217 = extract<31:24>(v2059)
  t218 = extract<23:16>(v2059)
  t219 = extract<15:8>(v2059)
  t220 = extract<63:56>(v2049)
  t221 = extract<55:48>(v2049)
  t222 = extract<47:40>(v2049)
  t223 = extract<39:32>(v2049)
  t224 = extract<31:24>(v2049)
  t225 = extract<23:16>(v2049)
  t226 = extract<15:8>(v2049)
  t227 = extract<63:56>(v3240)
  t228 = extract<55:48>(v3240)
  t229 = extract<47:40>(v3240)
  t230 = extract<39:32>(v3240)
  t231 = extract<31:24>(v3240)
  t232 = extract<23:16>(v3240)
  t233 = extract<15:8>(v3240)
  t234 = extract<63:56>(v3253)
  t235 = extract<55:48>(v3253)
  t236 = extract<47:40>(v3253)
  t237 = extract<39:32>(v3253)
  t238 = extract<31:24>(v3253)
  t239 = extract<23:16>(v3253)
  t240 = extract<15:8>(v3253)
  t241 = extract<63:56>(v3281)
  t242 = extract<55:48>(v3281)
  t243 = extract<47:40>(v3281)
  t244 = extract<39:32>(v3281)
  t245 = extract<31:24>(v3281)
  t246 = extract<23:16>(v3281)
  t247 = extract<15:8>(v3281)
  t248 = extract<63:56>(v3294)
  t249 = extract<55:48>(v3294)
  t250 = extract<47:40>(v3294)
  t251 = extract<39:32>(v3294)
  t252 = extract<31:24>(v3294)
  t253 = extract<23:16>(v3294)
  t254 = extract<15:8>(v3294)
  t255 = extract<63:56>(v3307)
  t256 = extract<55:48>(v3307)
  t257 = extract<47:40>(v3307)
  t258 = extract<39:32>(v3307)
  t259 = extract<31:24>(v3307)
  t260 = extract<23:16>(v3307)
  t261 = extract<15:8>(v3307)
  t262 = extract<63:56>(v3320)
  t263 = extract<55:48>(v3320)
  t264 = extract<47:40>(v3320)
  t265 = extract<39:32>(v3320)
  t266 = extract<31:24>(v3320)
  t267 = extract<23:16>(v3320)
  t268 = extract<15:8>(v3320)
  t269 = extract<63:56>(v3333)
  t270 = extract<55:48>(v3333)
  t271 = extract<47:40>(v3333)
  t272 = extract<39:32>(v3333)
  t273 = extract<31:24>(v3333)
  t274 = extract<23:16>(v3333)
  t275 = extract<15:8>(v3333)
  t276 = extract<31:0>(v4124)
  t277 = extract<31:0>(v4207)
  t278 = extract<31:0>(v4281)
  t279 = extract<31:0>(v4354)
  t280 = extract<31:0>(v4449)
  t281 = (v4488 - v4495)
  t282 = (extract<31:0>(v4507) & extract<31:0>(v4432))
  t283 = extract<63:56>(v4510)
  t284 = extract<55:48>(v4510)
  t285 = extract<47:40>(v4510)
  t286 = extract<39:32>(v4510)
  t287 = extract<31:24>(v4509)
  t288 = extract<23:16>(v4509)
  t289 = extract<15:8>(v4509)
  t290 = extract<31:0>(v5021)
  t291 = extract<31:0>(v5091)
  t292 = extract<31:0>(v5165)
  t293 = extract<31:0>(v5311)
  t294 = (v5350 - v5357)
  t295 = extract<31:0>(v5391)
  t296 = extract<63:56>(v5450)
  t297 = extract<55:48>(v5450)
  t298 = extract<47:40>(v5450)
  t299 = extract<39:32>(v5450)
  t300 = extract<31:24>(v5450)
  t301 = extract<23:16>(v5450)
  t302 = extract<15:8>(v5450)
  t303 = extract<63:56>(v5942)
  t304 = extract<55:48>(v5942)
  t305 = extract<47:40>(v5942)
  t306 = extract<39:32>(v5942)
  t307 = extract<31:24>(v5942)
  t308 = extract<23:16>(v5942)
  t309 = extract<15:8>(v5942)
  t310 = extract<63:56>(v5984)
  t311 = extract<55:48>(v5984)
  t312 = extract<47:40>(v5984)
  t313 = extract<39:32>(v5984)
  t314 = extract<63:56>(v6178)
  t315 = extract<55:48>(v6178)
  t316 = extract<47:40>(v6178)
  t317 = extract<39:32>(v6178)
  t318 = extract<31:24>(v6178)
  t319 = extract<23:16>(v6178)
  t320 = extract<15:8>(v6178)
  t321 = extract<63:56>(v6267)
  t322 = extract<55:48>(v6267)
  t323 = extract<47:40>(v6267)
  t324 = extract<39:32>(v6267)
  t325 = extract<31:24>(v6267)
  t326 = extract<23:16>(v6267)
  t327 = extract<15:8>(v6267)
  t328 = extract<63:56>(v7019)
  t329 = extract<55:48>(v7019)
  t330 = extract<47:40>(v7019)
  t331 = extract<39:32>(v7019)
  t332 = extract<31:24>(v7019)
  t333 = extract<23:16>(v7019)
  t334 = extract<15:8>(v7019)
  t335 = extract<63:56>(v7032)
  t336 = extract<55:48>(v7032)
  t337 = extract<47:40>(v7032)
  t338 = extract<39:32>(v7032)
  t339 = extract<31:24>(v7032)
  t340 = extract<23:16>(v7032)
  t341 = extract<15:8>(v7032)
  t342 = extract<63:56>(v7045)
  t343 = extract<55:48>(v7045)
  t344 = extract<47:40>(v7045)
  t345 = extract<39:32>(v7045)
  t346 = extract<31:24>(v7045)
  t347 = extract<23:16>(v7045)
  t348 = extract<15:8>(v7045)
  t349 = extract<63:56>(v7118)
  t350 = extract<55:48>(v7118)
  t351 = extract<47:40>(v7118)
  t352 = extract<39:32>(v7118)
  t353 = extract<31:24>(v7118)
  t354 = extract<23:16>(v7118)
  t355 = extract<15:8>(v7118)
  t356 = extract<63:56>(v7239)
  t357 = extract<55:48>(v7239)
  t358 = extract<47:40>(v7239)
  t359 = extract<39:32>(v7239)
  t360 = extract<31:24>(v7239)
  t361 = extract<23:16>(v7239)
  t362 = extract<15:8>(v7239)
  t363 = extract<63:56>(v7332)
  t364 = extract<55:48>(v7332)
  t365 = extract<47:40>(v7332)
  t366 = extract<39:32>(v7332)
  t367 = extract<31:24>(v7332)
  t368 = extract<23:16>(v7332)
  t369 = extract<15:8>(v7332)
  t370 = extract<63:56>(v7524)
  t371 = extract<55:48>(v7524)
  t372 = extract<47:40>(v7524)
  t373 = extract<39:32>(v7524)
  t374 = extract<31:24>(v7524)
  t375 = extract<23:16>(v7524)
  t376 = extract<15:8>(v7524)
  t377 = extract<7:0>(v7907)
  t378 = (0x2 * extract<7:0>(v7907))
  t379 = (0x3 * extract<7:0>(v7907))
  t380 = (0x4 * extract<7:0>(v7907))
  t381 = (0x5 * extract<7:0>(v7907))
  t382 = (0x6 * extract<7:0>(v7907))
  t383 = (0x7 * extract<7:0>(v7907))
  t384 = (0x8 * extract<7:0>(v7907))
  t385 = (0x9 * extract<7:0>(v7907))
  t386 = (0xa * extract<7:0>(v7907))
  t387 = (0xb * extract<7:0>(v7907))
  t388 = (0xc * extract<7:0>(v7907))
  t389 = (0xd * extract<7:0>(v7907))
  t390 = (0xe * extract<7:0>(v7907))
  t391 = (0xf * extract<7:0>(v7907))
  t392 = (0x10 * extract<7:0>(v7907))
  t393 = (0x11 * extract<7:0>(v7907))
  t394 = (0x12 * extract<7:0>(v7907))
  t395 = (0x13 * extract<7:0>(v7907))
  t396 = (0x14 * extract<7:0>(v7907))
  t397 = (0x15 * extract<7:0>(v7907))
  t398 = (0x16 * extract<7:0>(v7907))
  t399 = (0x17 * extract<7:0>(v7907))
  t400 = (0x18 * extract<7:0>(v7907))
  t401 = (0x19 * extract<7:0>(v7907))
  t402 = (0x1a * extract<7:0>(v7907))
  t403 = (0x1b * extract<7:0>(v7907))
  t404 = (0x1c * extract<7:0>(v7907))
  t405 = (0x1d * extract<7:0>(v7907))
  t406 = (0x1e * extract<7:0>(v7907))
  t407 = (0x1f * extract<7:0>(v7907))
  t408 = (0x20 * extract<7:0>(v7907))
  t409 = (0x21 * extract<7:0>(v7907))
  t410 = (0x22 * extract<7:0>(v7907))
  t411 = (0x23 * extract<7:0>(v7907))
  t412 = (0x24 * extract<7:0>(v7907))
  t413 = (0x25 * extract<7:0>(v7907))
  t414 = (0x26 * extract<7:0>(v7907))
  t415 = (0x27 * extract<7:0>(v7907))
  t416 = (0x28 * extract<7:0>(v7907))
  t417 = (0x29 * extract<7:0>(v7907))
  t418 = (0x2a * extract<7:0>(v7907))
  t419 = (0x2b * extract<7:0>(v7907))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14186d5d8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142893283: mov rbp, rsp
    rbp = v2770;

    // 0x14289328d: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x142893299: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1428932a8: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1428932dc: mov rdi, rsi
    rdi = v2792;

    // 0x1428932f6: mov rcx, r8
    rcx = v2874;

    // 0x1428932fc: mov rsi, rcx
    rsi = v2878;

    // 0x142893326: add rsi, r10
    rsi = v2916;

    // 0x142893336: mov r10, rcx
    r10 = v2878;

    // 0x14289335d: add rdi, r11
    rdi = v2982;

    // 0x14289336d: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x14289337f: mov r10, r8
    r10 = v3024;

    // 0x142893392: mov r10, r11
    r10 = v3011;

    // 0x1428933ac: add r11, rbx
    r11 = v3072;

    // 0x1428933e0: mov r10, rax
    r10 = v2924;

    // 0x1428933e7: add rbx, r14
    rbx = v3129;

    // 0x14289342a: mov r9, qword ptr [r12]
    r9 = v2710;

    // 0x142893435: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14289343e: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142893450: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x142893458: mov r14, qword ptr [r12 + 0xe8]
    r14 = v2051;

    // 0x142893467: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x142893473: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x142893482: mov r14, qword ptr [r12 + 0x158]
    r14 = v2059;

    // 0x142893491: mov r14, qword ptr [r12 + 0x170]
    r14 = v2049;

    // 0x1428934d1: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2792;

    // 0x1428934ff: add r11, r8
    r11 = v3180;

    // 0x142893543: add rsi, r8
    rsi = v3530;

    // 0x14289354a: sub rsi, rdx
    rsi = v3538;

    // 0x14289355d: add r11, rdx
    r11 = v3568;

    // 0x142893564: mov r10, r13
    r10 = v2851;

    // 0x14289356b: mov r13, qword ptr [rbp - 0x88]
    r13 = v2805;

    // 0x142893572: mov rsi, r13
    rsi = v3601;

    // 0x142893583: mov rax, rsi
    rax = v3605;

    // 0x142893589: mov rcx, rax
    rcx = v3616;

    // 0x14289358c: add r11, r8
    r11 = v3576;

    // 0x1428935c3: add rax, rcx
    rax = v3621;

    // 0x1428935fd: mov rsi, rax
    rsi = v3695;

    // 0x142893608: mov r14, rax
    r14 = v3695;

    // 0x142893641: mov rcx, rax
    rcx = v3695;

    // 0x1428936a0: mov rax, qword ptr [rbp - 0x98]
    rax = v3011;

    // 0x1428936aa: mov rsi, rdx
    rsi = v4003;

    // 0x1428936cb: sub rdx, rcx
    rdx = v4069;

    // 0x1428936db: lea rbx, [rsi + rcx]
    rbx = v4039;

    // 0x1428936e3: mov r14, rax
    r14 = v4101;

    // 0x1428936f0: mov r11, r9
    r11 = v3279;

    // 0x1428936f3: xor r11, rsi
    r11 = t1;

    // 0x1428936f6: imul r11, rsi
    r11 = t2;

    // 0x1428936fa: mov rdx, r11
    rdx = v4118;

    // 0x1428936fd: shr rdx, 0x3c
    rdx = t3;

    // 0x142893704: mov r13, r15
    r13 = v2818;

    // 0x14289370b: mov r8, r11
    r8 = v4118;

    // 0x142893710: shr r8, cl
    r8 = t4;

    // 0x142893713: mov ecx, edx
    rcx = t5;

    // 0x142893715: shr r8, cl
    r8 = t6;

    // 0x142893718: add r14, rbx
    r14 = v4099;

    // 0x14289372c: mov r12, r9
    r12 = v3279;

    // 0x14289372f: xor r12, r14
    r12 = t7;

    // 0x142893732: imul r12, r14
    r12 = t8;

    // 0x142893736: mov rdx, r12
    rdx = v4201;

    // 0x142893739: shr rdx, 0x3c
    rdx = t9;

    // 0x14289373d: mov rbx, r12
    rbx = v4201;

    // 0x142893742: shr rbx, cl
    rbx = t10;

    // 0x142893745: mov ecx, edx
    rcx = t11;

    // 0x142893747: shr rbx, cl
    rbx = t12;

    // 0x14289374a: xor r8, r11
    r8 = t13;

    // 0x14289374d: imul r8, rsi
    r8 = t14;

    // 0x142893751: xor rbx, r12
    rbx = t15;

    // 0x142893754: imul rbx, r14
    rbx = t16;

    // 0x142893758: xor rbx, r8
    rbx = t17;

    // 0x142893765: mov r12, r9
    r12 = v3279;

    // 0x142893768: xor r12, r14
    r12 = t18;

    // 0x14289376b: imul r12, r14
    r12 = t19;

    // 0x14289376f: mov rdx, r12
    rdx = v4275;

    // 0x142893772: shr rdx, 0x3c
    rdx = t20;

    // 0x142893776: mov r11, r12
    r11 = v4275;

    // 0x14289377b: shr r11, cl
    r11 = t21;

    // 0x14289377e: mov ecx, edx
    rcx = t22;

    // 0x142893780: shr r11, cl
    r11 = t23;

    // 0x14289378d: add rsi, rbx
    rsi = t24;

    // 0x142893790: xor r11, r12
    r11 = t25;

    // 0x142893793: imul r11, r14
    r11 = t26;

    // 0x142893797: xor r11, r8
    r11 = t27;

    // 0x1428937a4: mov r14, r9
    r14 = v3279;

    // 0x1428937a7: xor r14, rbx
    r14 = t28;

    // 0x1428937aa: imul r14, rbx
    r14 = t29;

    // 0x1428937ae: mov rdx, r14
    rdx = v4348;

    // 0x1428937b1: shr rdx, 0x3c
    rdx = t30;

    // 0x1428937b5: mov r12, r14
    r12 = v4348;

    // 0x1428937ba: shr r12, cl
    r12 = t31;

    // 0x1428937bd: mov ecx, edx
    rcx = t32;

    // 0x1428937bf: shr r12, cl
    r12 = t33;

    // 0x1428937cc: xor rcx, r11
    rcx = t34;

    // 0x1428937cf: xor r12, r14
    r12 = t35;

    // 0x1428937d2: imul r12, rbx
    r12 = t36;

    // 0x1428937d6: xor r12, r8
    r12 = t37;

    // 0x1428937e3: xor rdx, r12
    rdx = t38;

    // 0x1428937e8: or rdx, rcx
    rdx = t39;

    // 0x1428937eb: sete bl
    rbx = t40;

    // 0x1428937f8: xor r9, r11
    r9 = t41;

    // 0x1428937fb: imul r9, r11
    r9 = t42;

    // 0x1428937ff: mov rdx, r9
    rdx = v4443;

    // 0x142893802: shr rdx, 0x3c
    rdx = t43;

    // 0x142893806: mov r14, r9
    r14 = v4443;

    // 0x14289380b: shr r14, cl
    r14 = t44;

    // 0x14289380e: mov ecx, edx
    rcx = t45;

    // 0x142893810: shr r14, cl
    r14 = t46;

    // 0x142893813: xor r14, r9
    r14 = t47;

    // 0x142893816: imul r14, r11
    r14 = t48;

    // 0x14289381a: xor r14, r8
    r14 = t49;

    // 0x14289382f: sete al
    rax = t50;

    // 0x142893832: and eax, ebx
    rax = t51;

    // 0x142893834: mov r15, rax
    r15 = v4510;

    // 0x142893845: mov r14, qword ptr [rbp - 0x48]
    r14 = v3266;

    // 0x142893849: mov r11, r14
    r11 = v4532;

    // 0x142893853: mov rdx, r11
    rdx = v4543;

    // 0x142893861: mov r8, r11
    r8 = v4543;

    // 0x14289387f: mov rbx, r14
    rbx = v4532;

    // 0x142893889: mov rdx, rbx
    rdx = v4615;

    // 0x142893890: mov r9, rbx
    r9 = v4615;

    // 0x1428938be: mov rbx, r14
    rbx = v4532;

    // 0x1428938c1: mov r12, r14
    r12 = v4532;

    // 0x1428938cb: mov rdx, rbx
    rdx = v4688;

    // 0x1428938d2: mov r14, rbx
    r14 = v4688;

    // 0x1428938f6: imul rsi, r15
    rsi = t52;

    // 0x1428938fd: mov r10, qword ptr [rbp - 8]
    r10 = v3400;

    // 0x142893912: sub r8, rsi
    r8 = t53;

    // 0x142893929: mov r14, r12
    r14 = v4679;

    // 0x14289392c: mov r15, r12
    r15 = v4679;

    // 0x142893936: mov rdx, r14
    rdx = v4810;

    // 0x14289393d: mov r12, r14
    r12 = v4810;

    // 0x142893972: mov r14, rdx
    r14 = v4884;

    // 0x142893983: mov r11, r15
    r11 = v4801;

    // 0x14289398d: mov rdx, r11
    rdx = v4915;

    // 0x142893994: mov rbx, r11
    rbx = v4915;

    // 0x1428939ab: add r8, rsi
    r8 = v4748;

    // 0x1428939ae: sub rbx, r8
    rbx = t54;

    // 0x1428939bb: add rsi, rbx
    rsi = t55;

    // 0x1428939d0: imul r9, qword ptr [rbp - 0x58]
    r9 = t56;

    // 0x1428939df: mov rbx, r9
    rbx = v5000;

    // 0x1428939e2: xor rbx, r11
    rbx = t57;

    // 0x1428939e5: imul rbx, r11
    rbx = t58;

    // 0x1428939e9: mov rdx, rbx
    rdx = v5015;

    // 0x1428939ec: shr rdx, 0x3c
    rdx = t59;

    // 0x1428939f7: mov r10, rbx
    r10 = v5015;

    // 0x1428939fc: shr r10, cl
    r10 = v5045;

    // 0x1428939ff: mov ecx, edx
    rcx = t60;

    // 0x142893a01: shr r10, cl
    r10 = t61;

    // 0x142893a04: add rsi, r8
    rsi = v4966;

    // 0x142893a11: mov r12, r9
    r12 = v5000;

    // 0x142893a14: xor r12, r14
    r12 = t62;

    // 0x142893a17: imul r12, r14
    r12 = t63;

    // 0x142893a1b: mov rdx, r12
    rdx = v5085;

    // 0x142893a1e: shr rdx, 0x3c
    rdx = t64;

    // 0x142893a22: mov r8, r12
    r8 = v5085;

    // 0x142893a27: shr r8, cl
    r8 = v5098;

    // 0x142893a2a: mov ecx, edx
    rcx = t65;

    // 0x142893a2c: shr r8, cl
    r8 = t66;

    // 0x142893a2f: xor r10, rbx
    r10 = t67;

    // 0x142893a32: imul r10, r11
    r10 = t68;

    // 0x142893a36: xor r8, r12
    r8 = t69;

    // 0x142893a39: imul r8, r14
    r8 = t70;

    // 0x142893a3d: xor r10, r8
    r10 = t71;

    // 0x142893a4a: mov rbx, r9
    rbx = v5000;

    // 0x142893a4d: xor rbx, r11
    rbx = t72;

    // 0x142893a50: imul rbx, r11
    rbx = t73;

    // 0x142893a54: mov rdx, rbx
    rdx = v5159;

    // 0x142893a57: shr rdx, 0x3c
    rdx = t74;

    // 0x142893a5b: mov r14, rbx
    r14 = v5159;

    // 0x142893a60: shr r14, cl
    r14 = v5172;

    // 0x142893a63: mov ecx, edx
    rcx = t75;

    // 0x142893a65: shr r14, cl
    r14 = t76;

    // 0x142893a72: xor rcx, r10
    rcx = t77;

    // 0x142893a75: xor r14, rbx
    r14 = t78;

    // 0x142893a78: imul r14, r11
    r14 = t79;

    // 0x142893a7c: xor r14, r8
    r14 = t80;

    // 0x142893a89: xor rdx, r14
    rdx = t81;

    // 0x142893a92: mov r12, r13
    r12 = v4133;

    // 0x142893aa3: sub rbx, rsi
    rbx = t82;

    // 0x142893ab2: or rdx, rcx
    rdx = t83;

    // 0x142893ab5: sete r10b
    r10 = t84;

    // 0x142893ac6: mov r11, r9
    r11 = v5000;

    // 0x142893ac9: xor r11, rdi
    r11 = t85;

    // 0x142893acc: imul r11, rdi
    r11 = t86;

    // 0x142893ad0: mov rdx, r11
    rdx = v5305;

    // 0x142893ad3: shr rdx, 0x3c
    rdx = t87;

    // 0x142893ad7: mov r14, r11
    r14 = v5305;

    // 0x142893adc: shr r14, cl
    r14 = v5318;

    // 0x142893adf: mov ecx, edx
    rcx = t88;

    // 0x142893ae1: shr r14, cl
    r14 = t89;

    // 0x142893ae4: xor r14, r11
    r14 = t90;

    // 0x142893ae7: imul r14, rdi
    r14 = t91;

    // 0x142893aeb: xor r14, r8
    r14 = t92;

    // 0x142893afe: sete r13b
    r13 = t93;

    // 0x142893b0c: xor r9, rdi
    r9 = t94;

    // 0x142893b0f: imul r9, rdi
    r9 = t95;

    // 0x142893b13: mov rdx, r9
    rdx = v5385;

    // 0x142893b16: shr rdx, 0x3c
    rdx = t96;

    // 0x142893b1a: mov r11, r9
    r11 = v5385;

    // 0x142893b1f: shr r11, cl
    r11 = v5398;

    // 0x142893b22: mov ecx, edx
    rcx = t97;

    // 0x142893b24: shr r11, cl
    r11 = t98;

    // 0x142893b32: xor r11, r9
    r11 = t99;

    // 0x142893b35: imul r11, rdi
    r11 = t100;

    // 0x142893b39: xor r11, r8
    r11 = t101;

    // 0x142893b43: mov rax, r11
    rax = v5450;

    // 0x142893b46: sub rax, rsi
    rax = t102;

    // 0x142893b49: sub rax, rbx
    rax = v5470;

    // 0x142893b56: add rdi, rax
    rdi = t103;

    // 0x142893b63: mov r15, qword ptr [rbp - 0x50]
    r15 = v3372;

    // 0x142893b67: mov r10, r15
    r10 = v5498;

    // 0x142893b6a: xor r10, r9
    r10 = v5496;

    // 0x142893b71: mov rdx, r10
    rdx = v5509;

    // 0x142893b7f: mov r8, r10
    r8 = v5509;

    // 0x142893b99: mov r14, r15
    r14 = v5498;

    // 0x142893b9c: xor r14, r11
    r14 = v5566;

    // 0x142893ba3: mov rdx, r14
    rdx = v5577;

    // 0x142893baa: mov r10, r14
    r10 = v5577;

    // 0x142893bcf: mov r12, r15
    r12 = v5498;

    // 0x142893bd2: xor r12, r14
    r12 = v5632;

    // 0x142893bd9: mov rdx, r12
    rdx = v5643;

    // 0x142893be0: mov r9, r12
    r9 = v5643;

    // 0x142893c0e: mov r14, r15
    r14 = v5498;

    // 0x142893c11: xor r14, r10
    r14 = v5703;

    // 0x142893c18: mov rdx, r14
    rdx = v5714;

    // 0x142893c1f: mov r12, r14
    r12 = v5714;

    // 0x142893c66: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2851;

    // 0x142893c6c: mov r8, rdx
    r8 = v5821;

    // 0x142893c72: mov r9, rcx
    r9 = v5830;

    // 0x142893c75: lea rcx, [rsi + rbx]
    rcx = v5066;

    // 0x142893c79: add rcx, rdi
    rcx = v5839;

    // 0x142893c86: sub rdx, rcx
    rdx = t104;

    // 0x142893c8d: mov r15, r8
    r15 = v5828;

    // 0x142893c97: add rcx, rdx
    rcx = v5841;

    // 0x142893ca4: sub r8, rcx
    r8 = t105;

    // 0x142893ca7: add rsi, qword ptr [rbp - 0x90]
    rsi = t106;

    // 0x142893cae: add rsi, rbx
    rsi = v5894;

    // 0x142893cb1: add rsi, rdi
    rsi = v5902;

    // 0x142893cb4: add rsi, rdx
    rsi = v5910;

    // 0x142893cc1: add rcx, rsi
    rcx = t107;

    // 0x142893ccc: add rcx, r8
    rcx = v5928;

    // 0x142893cd3: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3294;

    // 0x142893cd7: mov r8, qword ptr [rbp - 0x28]
    r8 = v3240;

    // 0x142893cdb: sub r8, rdi
    r8 = t108;

    // 0x142893cde: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4510;

    // 0x142893ce2: or rcx, qword ptr [rbp - 0x10]
    rcx = v5973;

    // 0x142893ce6: mov r9, qword ptr [rbp - 8]
    r9 = v4884;

    // 0x142893cea: or rcx, r9
    rcx = v5975;

    // 0x142893cf1: imul rcx, r8
    rcx = t109;

    // 0x142893cff: mov r13, qword ptr [rbp - 0x68]
    r13 = v4133;

    // 0x142893d06: lea rdx, [rdi + rcx]
    rdx = t110;

    // 0x142893d0a: sub rsi, rdx
    rsi = t111;

    // 0x142893d17: add rdi, rsi
    rdi = t112;

    // 0x142893d1a: mov r10, qword ptr [rbp - 0x70]
    r10 = v5261;

    // 0x142893d22: add rcx, rdi
    rcx = v6002;

    // 0x142893d25: sub r8, rcx
    r8 = t113;

    // 0x142893d31: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3372;

    // 0x142893d38: sub rsi, rdx
    rsi = t114;

    // 0x142893d3b: sub rsi, rdi
    rsi = v6085;

    // 0x142893d3e: add rdi, rdx
    rdi = v6017;

    // 0x142893d41: mov rdx, r8
    rdx = v6051;

    // 0x142893d44: mov rcx, r8
    rcx = v6051;

    // 0x142893d47: mov r8, qword ptr [rbp - 0x78]
    r8 = v5421;

    // 0x142893d4f: sub rsi, rcx
    rsi = v6093;

    // 0x142893d52: sub rdx, rcx
    rdx = v6109;

    // 0x142893d55: add rdi, rcx
    rdi = v6101;

    // 0x142893d5c: sub rdx, rsi
    rdx = v6127;

    // 0x142893d5f: add rdi, rsi
    rdi = v6135;

    // 0x142893d6d: add rdi, rdx
    rdi = v6155;

    // 0x142893d7a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3253;

    // 0x142893d7e: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3307;

    // 0x142893d85: sub rsi, rdi
    rsi = t115;

    // 0x142893d96: or r14, rax
    r14 = v6241;

    // 0x142893d9d: mov rax, rsi
    rax = v6210;

    // 0x142893da0: imul rax, r14
    rax = v6261;

    // 0x142893da4: add rax, rdi
    rax = t116;

    // 0x142893db6: or rdi, qword ptr [rbp - 0x30]
    rdi = v3204;

    // 0x142893dc8: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3266;

    // 0x142893dd0: or r8, r10
    r8 = v6037;

    // 0x142893dd7: or rdi, r9
    rdi = v6299;

    // 0x142893dda: or rdi, r8
    rdi = v6334;

    // 0x142893ddd: imul rdi, rdx
    rdi = v6310;

    // 0x142893e03: mov r8, qword ptr [rbp - 0x38]
    r8 = v3346;

    // 0x142893e3d: mov rax, rcx
    rax = v6461;

    // 0x142893e44: or rdx, rax
    rdx = v6471;

    // 0x142893e47: mov rax, r8
    rax = v6378;

    // 0x142893e54: mov r8, rax
    r8 = v6487;

    // 0x142893e83: mov r9, r10
    r9 = v6580;

    // 0x142893e97: or rdx, r9
    rdx = v6590;

    // 0x142893ebd: btr rdx, 0x3f
    rdx = v6606;

    // 0x142893ec5: add r11, rdx
    r11 = v6693;

    // 0x142893ecf: add r11, rax
    r11 = v6701;

    // 0x142893ee4: mov r14, qword ptr [rbp - 0xa8]
    r14 = v5828;

    // 0x142893eef: add r13, r11
    r13 = v6360;

    // 0x142893ef2: sub rax, r11
    rax = v6732;

    // 0x142893ef5: mov r11, qword ptr [rbp - 0xa0]
    r11 = v5936;

    // 0x142893f00: add rax, r13
    rax = v6746;

    // 0x142893f03: mov r10, qword ptr [rbp - 0x50]
    r10 = v3372;

    // 0x142893f07: mov rsi, r10
    rsi = v6776;

    // 0x142893f21: or r15, rdi
    r15 = v6808;

    // 0x142893f87: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3623;

    // 0x142893f8e: mov r10, qword ptr [rbp - 0xb8]
    r10 = v4171;

    // 0x142893faa: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x142893fb1: mov r13, qword ptr [rbp - 0x20]
    r13 = v5942;

    // 0x142893fb9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6178;

    // 0x142893fc2: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6267;

    // 0x142893fdf: btr r15, 0x3f
    r15 = v6822;

    // 0x142893fe4: or r15, rax
    r15 = v7087;

    // 0x142893fe7: mov rax, qword ptr [rbp - 0xe0]
    rax = v3281;

    // 0x142893fee: sub rax, r15
    rax = v7104;

    // 0x142893ff1: imul rax, qword ptr [rbp - 0x40]
    rax = v7106;

    // 0x142893ff6: add rax, r15
    rax = v7114;

    // 0x142894001: mov r15, qword ptr [rbp - 0x30]
    r15 = v6316;

    // 0x142894005: mov rax, r15
    rax = v7137;

    // 0x142894008: mov r8, qword ptr [rbp - 0x28]
    r8 = v5984;

    // 0x14289400c: or rax, r8
    rax = v7141;

    // 0x14289400f: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2805;

    // 0x142894016: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4003;

    // 0x142894020: imul rax, rsi
    rax = t117;

    // 0x14289402e: mov r10, qword ptr [rbp - 0x68]
    r10 = v4133;

    // 0x142894038: sub rcx, rax
    rcx = t118;

    // 0x142894045: add rdx, rcx
    rdx = t119;

    // 0x142894048: lea rcx, [rax + rdi]
    rcx = t120;

    // 0x14289404c: sub rsi, rax
    rsi = t121;

    // 0x142894053: add rcx, rdx
    rcx = v7203;

    // 0x142894056: mov rax, rsi
    rax = v7205;

    // 0x142894059: sub rax, rdx
    rax = v7225;

    // 0x142894060: add rax, rcx
    rax = v7217;

    // 0x14289406b: mov rax, qword ptr [rbp - 0x58]
    rax = v3294;

    // 0x14289406f: mov rdx, r15
    rdx = v7137;

    // 0x142894084: mov rsi, rdx
    rsi = v7262;

    // 0x142894087: add rcx, rax
    rcx = v7258;

    // 0x14289408a: mov rdx, rcx
    rdx = v7274;

    // 0x14289408d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3359;

    // 0x142894094: sub rcx, rax
    rcx = t122;

    // 0x1428940a5: add rcx, rax
    rcx = v7286;

    // 0x1428940ac: add rdx, rcx
    rdx = v7282;

    // 0x1428940af: sub rax, rcx
    rax = v7296;

    // 0x1428940b6: add rax, rdx
    rax = v7312;

    // 0x1428940c1: mov rax, r10
    rax = v7168;

    // 0x1428940c8: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3333;

    // 0x1428940cf: mov rcx, rdx
    rcx = v7368;

    // 0x1428940d2: and rcx, 0xffffffffffffff00
    rcx = t123;

    // 0x1428940dc: or rax, rcx
    rax = t124;

    // 0x1428940df: sub rdx, rax
    rdx = t125;

    // 0x1428940e2: mov rsi, r8
    rsi = v7141;

    // 0x1428940e5: imul rsi, rdx
    rsi = t126;

    // 0x1428940e9: add rax, rsi
    rax = t127;

    // 0x1428940ec: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3320;

    // 0x1428940f3: sub rcx, rax
    rcx = t128;

    // 0x1428940f6: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5261;

    // 0x1428940fe: add rsi, rcx
    rsi = v7398;

    // 0x142894101: sub rdx, rsi
    rdx = t129;

    // 0x142894104: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3385;

    // 0x14289410b: sub rsi, rax
    rsi = t130;

    // 0x14289410e: sub rsi, rcx
    rsi = v7444;

    // 0x142894111: add rcx, rax
    rcx = v7402;

    // 0x142894114: mov rax, rdx
    rax = v7434;

    // 0x142894117: mov r8, qword ptr [rbp - 0x78]
    r8 = v5421;

    // 0x14289411f: sub rsi, rax
    rsi = v7452;

    // 0x142894122: sub rdx, rax
    rdx = v7434;

    // 0x142894125: add rcx, rax
    rcx = v7460;

    // 0x14289412c: sub rdx, rsi
    rdx = v7484;

    // 0x14289412f: add rcx, rsi
    rcx = v7492;

    // 0x142894136: add rcx, rdx
    rcx = v7512;

    // 0x14289414b: add rax, qword ptr [rbp - 0xb0]
    rax = t131;

    // 0x142894156: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3227;

    // 0x14289415d: add rax, rsi
    rax = v7557;

    // 0x14289417e: add rdx, rcx
    rdx = v7579;

    // 0x1428941af: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4510;

    // 0x1428941b3: imul r10, rsi
    r10 = t132;

    // 0x1428941c1: add rax, r10
    rax = t133;

    // 0x1428941c9: sub r10, rax
    r10 = v7643;

    // 0x1428941d6: add rcx, r10
    rcx = t134;

    // 0x1428941de: sub r10, rcx
    r10 = v7661;

    // 0x1428941eb: add rdx, r10
    rdx = t135;

    // 0x1428941f2: sub r10, rdx
    r10 = v7683;

    // 0x1428941ff: add rdi, r10
    rdi = t136;

    // 0x142894210: imul rsi, r8
    rsi = t137;

    // 0x142894214: sub r10, rdi
    r10 = v7705;

    // 0x142894217: add r8, r10
    r8 = t138;

    // 0x14289421e: sub r10, r8
    r10 = v7733;

    // 0x14289422b: add r9, r10
    r9 = t139;

    // 0x142894232: add rsi, qword ptr [rbp - 0x98]
    rsi = t140;

    // 0x142894239: add rsi, rax
    rsi = v7775;

    // 0x14289423c: add rsi, rcx
    rsi = v7783;

    // 0x14289423f: add rsi, rdx
    rsi = v7791;

    // 0x142894242: add rsi, rdi
    rsi = v7799;

    // 0x142894245: add rsi, r8
    rsi = v7807;

    // 0x142894248: add rsi, r9
    rsi = v7815;

    // 0x142894255: add rax, rsi
    rax = t141;

    // 0x142894258: add rax, r13
    rax = t142;

    // 0x142894262: pop rbp
    rbp = v2057;

    // 0x14039faec: mov rsp, r12
    rsp = v7017;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7032;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7045;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6768;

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
    r9 = v7118;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7239;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7332;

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
    rdx = v7524;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039fafc: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t143;
    *(uint8_t*)0x7fff001fee4e = t144;
    *(uint8_t*)0x7fff001fee4d = t145;
    *(uint8_t*)0x7fff001fee4c = t146;
    *(uint8_t*)0x7fff001fee4b = t147;
    *(uint8_t*)0x7fff001fee4a = t148;
    *(uint8_t*)0x7fff001fee49 = t149;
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
    *(uint8_t*)0x7fff001fee77 = t150;
    *(uint8_t*)0x7fff001fee76 = t151;
    *(uint8_t*)0x7fff001fee75 = t152;
    *(uint8_t*)0x7fff001fee74 = t153;
    *(uint8_t*)0x7fff001fee73 = t154;
    *(uint8_t*)0x7fff001fee72 = t155;
    *(uint8_t*)0x7fff001fee71 = t156;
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
    *(uint8_t*)0x7fff001fee97 = t157;
    *(uint8_t*)0x7fff001fee96 = t158;
    *(uint8_t*)0x7fff001fee95 = t159;
    *(uint8_t*)0x7fff001fee94 = t160;
    *(uint8_t*)0x7fff001fee93 = t161;
    *(uint8_t*)0x7fff001fee92 = t162;
    *(uint8_t*)0x7fff001fee91 = t163;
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
    *(uint8_t*)0x7fff001feecf = t164;
    *(uint8_t*)0x7fff001feece = t165;
    *(uint8_t*)0x7fff001feecd = t166;
    *(uint8_t*)0x7fff001feecc = t167;
    *(uint8_t*)0x7fff001feecb = t168;
    *(uint8_t*)0x7fff001feeca = t169;
    *(uint8_t*)0x7fff001feec9 = t170;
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
    *(uint8_t*)0x7fff001fee27 = t171;
    *(uint8_t*)0x7fff001fee26 = t172;
    *(uint8_t*)0x7fff001fee25 = t173;
    *(uint8_t*)0x7fff001fee24 = t174;
    *(uint8_t*)0x7fff001fee23 = t175;
    *(uint8_t*)0x7fff001fee22 = t176;
    *(uint8_t*)0x7fff001fee21 = t177;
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
    *(uint8_t*)0x7fff001fef2f = t178;
    *(uint8_t*)0x7fff001fef2e = t179;
    *(uint8_t*)0x7fff001fef2d = t180;
    *(uint8_t*)0x7fff001fef2c = t181;
    *(uint8_t*)0x7fff001fef2b = t182;
    *(uint8_t*)0x7fff001fef2a = t183;
    *(uint8_t*)0x7fff001fef29 = t184;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t185;
    *(uint8_t*)0x7fff001fef3e = t186;
    *(uint8_t*)0x7fff001fef3d = t187;
    *(uint8_t*)0x7fff001fef3c = t188;
    *(uint8_t*)0x7fff001fef3b = t189;
    *(uint8_t*)0x7fff001fef3a = t190;
    *(uint8_t*)0x7fff001fef39 = t191;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t192;
    *(uint8_t*)0x7fff001fef46 = t193;
    *(uint8_t*)0x7fff001fef45 = t194;
    *(uint8_t*)0x7fff001fef44 = t195;
    *(uint8_t*)0x7fff001fef43 = t196;
    *(uint8_t*)0x7fff001fef42 = t197;
    *(uint8_t*)0x7fff001fef41 = t198;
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
    *(uint8_t*)0x7fff001fef67 = t199;
    *(uint8_t*)0x7fff001fef66 = t200;
    *(uint8_t*)0x7fff001fef65 = t201;
    *(uint8_t*)0x7fff001fef64 = t202;
    *(uint8_t*)0x7fff001fef63 = t203;
    *(uint8_t*)0x7fff001fef62 = t204;
    *(uint8_t*)0x7fff001fef61 = t205;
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
    *(uint8_t*)0x7fff001fef97 = t206;
    *(uint8_t*)0x7fff001fef96 = t207;
    *(uint8_t*)0x7fff001fef95 = t208;
    *(uint8_t*)0x7fff001fef94 = t209;
    *(uint8_t*)0x7fff001fef93 = t210;
    *(uint8_t*)0x7fff001fef92 = t211;
    *(uint8_t*)0x7fff001fef91 = t212;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t213;
    *(uint8_t*)0x7fff001fef9e = t214;
    *(uint8_t*)0x7fff001fef9d = t215;
    *(uint8_t*)0x7fff001fef9c = t216;
    *(uint8_t*)0x7fff001fef9b = t217;
    *(uint8_t*)0x7fff001fef9a = t218;
    *(uint8_t*)0x7fff001fef99 = t219;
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
    *(uint8_t*)0x7fff001fefb7 = t220;
    *(uint8_t*)0x7fff001fefb6 = t221;
    *(uint8_t*)0x7fff001fefb5 = t222;
    *(uint8_t*)0x7fff001fefb4 = t223;
    *(uint8_t*)0x7fff001fefb3 = t224;
    *(uint8_t*)0x7fff001fefb2 = t225;
    *(uint8_t*)0x7fff001fefb1 = t226;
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

    // 0x14049428b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14186d5e9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14186d5fa: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142893282: push rbp
    *(uint8_t*)0x7fff001fee37 = t199;
    *(uint8_t*)0x7fff001fee36 = t200;
    *(uint8_t*)0x7fff001fee35 = t201;
    *(uint8_t*)0x7fff001fee34 = t202;
    *(uint8_t*)0x7fff001fee33 = t203;
    *(uint8_t*)0x7fff001fee32 = t204;
    *(uint8_t*)0x7fff001fee31 = t205;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142893295: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x1428932a1: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x1428932ba: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6064d4ac389d953f;

    // 0x1428932ce: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6064d4ac389d9540;

    // 0x142893375: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3011;

    // 0x1428933e3: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2924;

    // 0x142893413: cmp r15, r9
    *(bytes<0>*)<sym> = 0xc2e5d688bafde3cd;

    // 0x142893419: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3204;

    // 0x142893427: cmp r15, r9
    *(bytes<0>*)<sym> = 0xc2e5d688bafde3ce;

    // 0x14289342e: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x96;
    *(uint8_t*)0x7fff001feda6 = 0x86;
    *(uint8_t*)0x7fff001feda5 = 0xee;
    *(uint8_t*)0x7fff001feda4 = 0x23;
    *(uint8_t*)0x7fff001feda3 = 0x63;
    *(uint8_t*)0x7fff001feda2 = 0x51;
    *(uint8_t*)0x7fff001feda1 = 0xcf;
    *(uint64_t*)0x7fff001feda0 = v3227;

    // 0x14289343a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t227;
    *(uint8_t*)0x7fff001fee0e = t228;
    *(uint8_t*)0x7fff001fee0d = t229;
    *(uint8_t*)0x7fff001fee0c = t230;
    *(uint8_t*)0x7fff001fee0b = t231;
    *(uint8_t*)0x7fff001fee0a = t232;
    *(uint8_t*)0x7fff001fee09 = t233;
    *(uint64_t*)0x7fff001fee08 = v3240;

    // 0x142893443: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t234;
    *(uint8_t*)0x7fff001fedd6 = t235;
    *(uint8_t*)0x7fff001fedd5 = t236;
    *(uint8_t*)0x7fff001fedd4 = t237;
    *(uint8_t*)0x7fff001fedd3 = t238;
    *(uint8_t*)0x7fff001fedd2 = t239;
    *(uint8_t*)0x7fff001fedd1 = t240;
    *(uint64_t*)0x7fff001fedd0 = v3253;

    // 0x14289344c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x60;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v3266;

    // 0x142893460: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t241;
    *(uint8_t*)0x7fff001fed56 = t242;
    *(uint8_t*)0x7fff001fed55 = t243;
    *(uint8_t*)0x7fff001fed54 = t244;
    *(uint8_t*)0x7fff001fed53 = t245;
    *(uint8_t*)0x7fff001fed52 = t246;
    *(uint8_t*)0x7fff001fed51 = t247;
    *(uint64_t*)0x7fff001fed50 = v3281;

    // 0x14289346f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t248;
    *(uint8_t*)0x7fff001fedde = t249;
    *(uint8_t*)0x7fff001feddd = t250;
    *(uint8_t*)0x7fff001feddc = t251;
    *(uint8_t*)0x7fff001feddb = t252;
    *(uint8_t*)0x7fff001fedda = t253;
    *(uint8_t*)0x7fff001fedd9 = t254;
    *(uint64_t*)0x7fff001fedd8 = v3294;

    // 0x14289347b: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t255;
    *(uint8_t*)0x7fff001fed76 = t256;
    *(uint8_t*)0x7fff001fed75 = t257;
    *(uint8_t*)0x7fff001fed74 = t258;
    *(uint8_t*)0x7fff001fed73 = t259;
    *(uint8_t*)0x7fff001fed72 = t260;
    *(uint8_t*)0x7fff001fed71 = t261;
    *(uint64_t*)0x7fff001fed70 = v3307;

    // 0x14289348a: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t262;
    *(uint8_t*)0x7fff001fed3e = t263;
    *(uint8_t*)0x7fff001fed3d = t264;
    *(uint8_t*)0x7fff001fed3c = t265;
    *(uint8_t*)0x7fff001fed3b = t266;
    *(uint8_t*)0x7fff001fed3a = t267;
    *(uint8_t*)0x7fff001fed39 = t268;
    *(uint64_t*)0x7fff001fed38 = v3320;

    // 0x142893499: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t269;
    *(uint8_t*)0x7fff001fed46 = t270;
    *(uint8_t*)0x7fff001fed45 = t271;
    *(uint8_t*)0x7fff001fed44 = t272;
    *(uint8_t*)0x7fff001fed43 = t273;
    *(uint8_t*)0x7fff001fed42 = t274;
    *(uint8_t*)0x7fff001fed41 = t275;
    *(uint64_t*)0x7fff001fed40 = v3333;

    // 0x1428934a3: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3346;

    // 0x1428934ab: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3359;

    // 0x1428934b6: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3372;

    // 0x1428934be: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3385;

    // 0x1428934cd: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3400;

    // 0x1428934f8: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xa34ab46778031448;

    // 0x142893567: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2851;

    // 0x14289358f: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0xc0;
    *(uint8_t*)0x7fff001fed5e = 0x82;
    *(uint8_t*)0x7fff001fed5d = 0xa8;
    *(uint8_t*)0x7fff001fed5c = 0x73;
    *(uint8_t*)0x7fff001fed5b = 0xa4;
    *(uint8_t*)0x7fff001fed5a = 0xe6;
    *(uint8_t*)0x7fff001fed59 = 0x40;
    *(uint64_t*)0x7fff001fed58 = v3623;

    // 0x1428935e8: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x142893619: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142893620: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x395c63a8;

    // 0x142893652: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14289365c: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x4e1ff2e0;

    // 0x1428936ad: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xa7;
    *(uint8_t*)0x7fff001fed6e = 0xf;
    *(uint8_t*)0x7fff001fed6d = 0xf9;
    *(uint8_t*)0x7fff001fed6c = 0x70;
    *(uint8_t*)0x7fff001fed6b = 0x39;
    *(uint8_t*)0x7fff001fed6a = 0x5c;
    *(uint8_t*)0x7fff001fed69 = 0x63;
    *(uint64_t*)0x7fff001fed68 = v4003;

    // 0x142893713: mov ecx, edx
    *(bytes<0>*)<sym> = t276;

    // 0x14289371b: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0xa7;
    *(uint8_t*)0x7fff001fed7e = 0xf;
    *(uint8_t*)0x7fff001fed7d = 0xf9;
    *(uint8_t*)0x7fff001fed7c = 0x70;
    *(uint8_t*)0x7fff001fed7b = 0x39;
    *(uint8_t*)0x7fff001fed7a = 0x5c;
    *(uint8_t*)0x7fff001fed79 = 0x63;
    *(uint64_t*)0x7fff001fed78 = v4171;

    // 0x142893745: mov ecx, edx
    *(bytes<0>*)<sym> = t277;

    // 0x14289377e: mov ecx, edx
    *(bytes<0>*)<sym> = t278;

    // 0x1428937bd: mov ecx, edx
    *(bytes<0>*)<sym> = t279;

    // 0x14289380e: mov ecx, edx
    *(bytes<0>*)<sym> = t280;

    // 0x142893827: cmp r14, rax
    *(bytes<0>*)<sym> = t281;

    // 0x142893832: and eax, ebx
    *(bytes<0>*)<sym> = t282;

    // 0x142893837: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t283;
    *(uint8_t*)0x7fff001fedb6 = t284;
    *(uint8_t*)0x7fff001fedb5 = t285;
    *(uint8_t*)0x7fff001fedb4 = t286;
    *(uint8_t*)0x7fff001fedb3 = t287;
    *(uint8_t*)0x7fff001fedb2 = t288;
    *(uint8_t*)0x7fff001fedb1 = t289;
    *(uint64_t*)0x7fff001fedb0 = v4510;

    // 0x142893904: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4756;

    // 0x142893961: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4dccb6a265a80d98;

    // 0x142893975: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4884;

    // 0x1428939ff: mov ecx, edx
    *(bytes<0>*)<sym> = t290;

    // 0x142893a2a: mov ecx, edx
    *(bytes<0>*)<sym> = t291;

    // 0x142893a63: mov ecx, edx
    *(bytes<0>*)<sym> = t292;

    // 0x142893a95: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x1f;
    *(uint8_t*)0x7fff001fedce = 0xaa;
    *(uint8_t*)0x7fff001fedcd = 0xbb;
    *(uint8_t*)0x7fff001fedcc = 0x15;
    *(uint8_t*)0x7fff001fedcb = 0xf5;
    *(uint8_t*)0x7fff001fedca = 0x5d;
    *(uint8_t*)0x7fff001fedc9 = 0x6d;
    *(uint64_t*)0x7fff001fedc8 = v4133;

    // 0x142893aaa: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5261;

    // 0x142893adf: mov ecx, edx
    *(bytes<0>*)<sym> = t293;

    // 0x142893afb: cmp r14, rcx
    *(bytes<0>*)<sym> = t294;

    // 0x142893b22: mov ecx, edx
    *(bytes<0>*)<sym> = t295;

    // 0x142893b2e: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5421;

    // 0x142893b3c: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t296;
    *(uint8_t*)0x7fff001fed86 = t297;
    *(uint8_t*)0x7fff001fed85 = t298;
    *(uint8_t*)0x7fff001fed84 = t299;
    *(uint8_t*)0x7fff001fed83 = t300;
    *(uint8_t*)0x7fff001fed82 = t301;
    *(uint8_t*)0x7fff001fed81 = t302;
    *(uint64_t*)0x7fff001fed80 = v5450;

    // 0x142893c90: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5828;

    // 0x142893ccf: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t303;
    *(uint8_t*)0x7fff001fee16 = t304;
    *(uint8_t*)0x7fff001fee15 = t305;
    *(uint8_t*)0x7fff001fee14 = t306;
    *(uint8_t*)0x7fff001fee13 = t307;
    *(uint8_t*)0x7fff001fee12 = t308;
    *(uint8_t*)0x7fff001fee11 = t309;
    *(uint64_t*)0x7fff001fee10 = v5942;

    // 0x142893ced: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t310;
    *(uint8_t*)0x7fff001fee0e = t311;
    *(uint8_t*)0x7fff001fee0d = t312;
    *(uint8_t*)0x7fff001fee0c = t313;
    *(uint8_t*)0x7fff001fee0b = t287;
    *(uint8_t*)0x7fff001fee0a = t288;
    *(uint8_t*)0x7fff001fee09 = t289;
    *(uint64_t*)0x7fff001fee08 = v5984;

    // 0x142893d62: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5936;

    // 0x142893d70: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t314;
    *(uint8_t*)0x7fff001fee1e = t315;
    *(uint8_t*)0x7fff001fee1d = t316;
    *(uint8_t*)0x7fff001fee1c = t317;
    *(uint8_t*)0x7fff001fee1b = t318;
    *(uint8_t*)0x7fff001fee1a = t319;
    *(uint8_t*)0x7fff001fee19 = t320;
    *(uint64_t*)0x7fff001fee18 = v6178;

    // 0x142893d8a: test rax, rax
    *(bytes<0>*)<sym> = v5756;

    // 0x142893d99: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6243;

    // 0x142893da7: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t321;
    *(uint8_t*)0x7fff001fedd6 = t322;
    *(uint8_t*)0x7fff001fedd5 = t323;
    *(uint8_t*)0x7fff001fedd4 = t324;
    *(uint8_t*)0x7fff001fedd3 = t325;
    *(uint8_t*)0x7fff001fedd2 = t326;
    *(uint8_t*)0x7fff001fedd1 = t327;
    *(uint64_t*)0x7fff001fedd0 = v6267;

    // 0x142893dd3: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6316;

    // 0x142893e28: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142893e31: cmp edx, esi
    *(bytes<0>*)<sym> = 0xfff1f146;

    // 0x142893e60: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142893eaa: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142893eb2: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142893f48: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x142893f62: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x142893f78: cmp edi, esi
    *(bytes<0>*)<sym> = 0xffffffc1;

    // 0x142893f95: mov qword ptr [rdi + r9], r10
    *(uint8_t*)0x7fff001ff00f = 0xa7;
    *(uint8_t*)0x7fff001ff00e = 0xf;
    *(uint8_t*)0x7fff001ff00d = 0xf9;
    *(uint8_t*)0x7fff001ff00c = 0x70;
    *(uint8_t*)0x7fff001ff00b = 0x39;
    *(uint8_t*)0x7fff001ff00a = 0x5c;
    *(uint8_t*)0x7fff001ff009 = 0x63;
    *(uint64_t*)0x7fff001ff008 = v6972;

    // 0x142893f9c: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x3f;

    // 0x142893fa8: cmp edx, esi
    *(bytes<0>*)<sym> = 0xffffffc1;

    // 0x142893fb5: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t328;
    *(uint8_t*)0x7fff001fee46 = t329;
    *(uint8_t*)0x7fff001fee45 = t330;
    *(uint8_t*)0x7fff001fee44 = t331;
    *(uint8_t*)0x7fff001fee43 = t332;
    *(uint8_t*)0x7fff001fee42 = t333;
    *(uint8_t*)0x7fff001fee41 = t334;
    *(uint64_t*)0x7fff001fee40 = v7019;

    // 0x142893fbd: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t335;
    *(uint8_t*)0x7fff001fee4e = t336;
    *(uint8_t*)0x7fff001fee4d = t337;
    *(uint8_t*)0x7fff001fee4c = t338;
    *(uint8_t*)0x7fff001fee4b = t339;
    *(uint8_t*)0x7fff001fee4a = t340;
    *(uint8_t*)0x7fff001fee49 = t341;
    *(uint64_t*)0x7fff001fee48 = v7032;

    // 0x142893fc6: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t342;
    *(uint8_t*)0x7fff001fee76 = t343;
    *(uint8_t*)0x7fff001fee75 = t344;
    *(uint8_t*)0x7fff001fee74 = t345;
    *(uint8_t*)0x7fff001fee73 = t346;
    *(uint8_t*)0x7fff001fee72 = t347;
    *(uint8_t*)0x7fff001fee71 = t348;
    *(uint64_t*)0x7fff001fee70 = v7045;

    // 0x142893fcb: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6768;

    // 0x142893ff9: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t349;
    *(uint8_t*)0x7fff001fef2e = t350;
    *(uint8_t*)0x7fff001fef2d = t351;
    *(uint8_t*)0x7fff001fef2c = t352;
    *(uint8_t*)0x7fff001fef2b = t353;
    *(uint8_t*)0x7fff001fef2a = t354;
    *(uint8_t*)0x7fff001fef29 = t355;
    *(uint64_t*)0x7fff001fef28 = v7118;

    // 0x142894063: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t356;
    *(uint8_t*)0x7fff001fef36 = t357;
    *(uint8_t*)0x7fff001fef35 = t358;
    *(uint8_t*)0x7fff001fef34 = t359;
    *(uint8_t*)0x7fff001fef33 = t360;
    *(uint8_t*)0x7fff001fef32 = t361;
    *(uint8_t*)0x7fff001fef31 = t362;
    *(uint64_t*)0x7fff001fef30 = v7239;

    // 0x1428940b9: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t363;
    *(uint8_t*)0x7fff001fef3e = t364;
    *(uint8_t*)0x7fff001fef3d = t365;
    *(uint8_t*)0x7fff001fef3c = t366;
    *(uint8_t*)0x7fff001fef3b = t367;
    *(uint8_t*)0x7fff001fef3a = t368;
    *(uint8_t*)0x7fff001fef39 = t369;
    *(uint64_t*)0x7fff001fef38 = v7332;

    // 0x142894139: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t370;
    *(uint8_t*)0x7fff001fefb6 = t371;
    *(uint8_t*)0x7fff001fefb5 = t372;
    *(uint8_t*)0x7fff001fefb4 = t373;
    *(uint8_t*)0x7fff001fefb3 = t374;
    *(uint8_t*)0x7fff001fefb2 = t375;
    *(uint8_t*)0x7fff001fefb1 = t376;
    *(uint64_t*)0x7fff001fefb0 = v7524;

    // 0x142894181: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x31;
    *(uint8_t*)0x7fff001fefde = 0xed;
    *(uint8_t*)0x7fff001fefdd = 0x70;
    *(uint8_t*)0x7fff001fefdc = 0xb1;
    *(uint8_t*)0x7fff001fefdb = 0xce;
    *(uint8_t*)0x7fff001fefda = 0xbc;
    *(uint8_t*)0x7fff001fefd9 = 0xd4;
    *(uint64_t*)0x7fff001fefd8 = v7591;

    // 0x142894196: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x85;
    *(uint8_t*)0x7fff001fefe6 = 0x8;
    *(uint8_t*)0x7fff001fefe5 = 0xc7;
    *(uint8_t*)0x7fff001fefe4 = 0xc6;
    *(uint8_t*)0x7fff001fefe3 = 0x31;
    *(uint8_t*)0x7fff001fefe2 = 0x15;
    *(uint8_t*)0x7fff001fefe1 = 0x4d;
    *(uint64_t*)0x7fff001fefe0 = v7612;

    // 0x14039faef: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xfa;
    *(uint64_t*)0x7fff001fee38 = 0x14039faf4;

    // 0x14039fafc: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xfb;
    *(uint64_t*)0x7fff001feff8 = 0x14039fb00;

    // 0xa70ff970395c63a8: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t377;
    *(uint8_t*)0xa70ff970395c63a8 = t377;

    // 0xa70ff970395c63aa: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t378;
    *(uint8_t*)0xa70ff970395c63a8 = t378;

    // 0xa70ff970395c63ac: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t379;
    *(uint8_t*)0xa70ff970395c63a8 = t379;

    // 0xa70ff970395c63ae: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t380;
    *(uint8_t*)0xa70ff970395c63a8 = t380;

    // 0xa70ff970395c63b0: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t381;
    *(uint8_t*)0xa70ff970395c63a8 = t381;

    // 0xa70ff970395c63b2: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t382;
    *(uint8_t*)0xa70ff970395c63a8 = t382;

    // 0xa70ff970395c63b4: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t383;
    *(uint8_t*)0xa70ff970395c63a8 = t383;

    // 0xa70ff970395c63b6: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t384;
    *(uint8_t*)0xa70ff970395c63a8 = t384;

    // 0xa70ff970395c63b8: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t385;
    *(uint8_t*)0xa70ff970395c63a8 = t385;

    // 0xa70ff970395c63ba: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t386;
    *(uint8_t*)0xa70ff970395c63a8 = t386;

    // 0xa70ff970395c63bc: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t387;
    *(uint8_t*)0xa70ff970395c63a8 = t387;

    // 0xa70ff970395c63be: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t388;
    *(uint8_t*)0xa70ff970395c63a8 = t388;

    // 0xa70ff970395c63c0: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t389;
    *(uint8_t*)0xa70ff970395c63a8 = t389;

    // 0xa70ff970395c63c2: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t390;
    *(uint8_t*)0xa70ff970395c63a8 = t390;

    // 0xa70ff970395c63c4: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t391;
    *(uint8_t*)0xa70ff970395c63a8 = t391;

    // 0xa70ff970395c63c6: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t392;
    *(uint8_t*)0xa70ff970395c63a8 = t392;

    // 0xa70ff970395c63c8: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t393;
    *(uint8_t*)0xa70ff970395c63a8 = t393;

    // 0xa70ff970395c63ca: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t394;
    *(uint8_t*)0xa70ff970395c63a8 = t394;

    // 0xa70ff970395c63cc: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t395;
    *(uint8_t*)0xa70ff970395c63a8 = t395;

    // 0xa70ff970395c63ce: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t396;
    *(uint8_t*)0xa70ff970395c63a8 = t396;

    // 0xa70ff970395c63d0: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t397;
    *(uint8_t*)0xa70ff970395c63a8 = t397;

    // 0xa70ff970395c63d2: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t398;
    *(uint8_t*)0xa70ff970395c63a8 = t398;

    // 0xa70ff970395c63d4: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t399;
    *(uint8_t*)0xa70ff970395c63a8 = t399;

    // 0xa70ff970395c63d6: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t400;
    *(uint8_t*)0xa70ff970395c63a8 = t400;

    // 0xa70ff970395c63d8: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t401;
    *(uint8_t*)0xa70ff970395c63a8 = t401;

    // 0xa70ff970395c63da: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t402;
    *(uint8_t*)0xa70ff970395c63a8 = t402;

    // 0xa70ff970395c63dc: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t403;
    *(uint8_t*)0xa70ff970395c63a8 = t403;

    // 0xa70ff970395c63de: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t404;
    *(uint8_t*)0xa70ff970395c63a8 = t404;

    // 0xa70ff970395c63e0: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t405;
    *(uint8_t*)0xa70ff970395c63a8 = t405;

    // 0xa70ff970395c63e2: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t406;
    *(uint8_t*)0xa70ff970395c63a8 = t406;

    // 0xa70ff970395c63e4: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t407;
    *(uint8_t*)0xa70ff970395c63a8 = t407;

    // 0xa70ff970395c63e6: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t408;
    *(uint8_t*)0xa70ff970395c63a8 = t408;

    // 0xa70ff970395c63e8: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t409;
    *(uint8_t*)0xa70ff970395c63a8 = t409;

    // 0xa70ff970395c63ea: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t410;
    *(uint8_t*)0xa70ff970395c63a8 = t410;

    // 0xa70ff970395c63ec: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t411;
    *(uint8_t*)0xa70ff970395c63a8 = t411;

    // 0xa70ff970395c63ee: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t412;
    *(uint8_t*)0xa70ff970395c63a8 = t412;

    // 0xa70ff970395c63f0: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t413;
    *(uint8_t*)0xa70ff970395c63a8 = t413;

    // 0xa70ff970395c63f2: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t414;
    *(uint8_t*)0xa70ff970395c63a8 = t414;

    // 0xa70ff970395c63f4: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t415;
    *(uint8_t*)0xa70ff970395c63a8 = t415;

    // 0xa70ff970395c63f6: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t416;
    *(uint8_t*)0xa70ff970395c63a8 = t416;

    // 0xa70ff970395c63f8: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t417;
    *(uint8_t*)0xa70ff970395c63a8 = t417;

    // 0xa70ff970395c63fa: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t418;
    *(uint8_t*)0xa70ff970395c63a8 = t418;

    // 0xa70ff970395c63fc: add byte ptr [rax], al
    *(uint8_t*)0xa70ff970395c63a8 = t419;
    *(uint8_t*)0xa70ff970395c63a8 = t419;
```
