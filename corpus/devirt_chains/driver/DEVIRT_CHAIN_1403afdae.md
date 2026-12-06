# Devirtualized pseudocode — chain driver_1403afdae

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403afdae` |
| seed | `0x3e34c8f2de294cdd` |
| insns_emulated | `3130` |
| expected_insns | `620` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258e8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 637 |
| raw mem_writes | 5783 |
| stmts after lifting | 1682 |
| constant-only writes before fold | 923 |
| constant-only writes after fold  | 923 |
| byte-stores coalesced | 92 |
| stmts killed by DCE | 413 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.90 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258ea
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2053), 0x0)
    t2 = (v3286 ^ v3284)
    t3 = (v3288 * v3284)
    t4 = (v3299 >> 0x3c)
    t5 = (v3308 >> 0x20)
    t6 = (v3310 >> (zext<64>(extract<7:0>(v3301)) & 0x3f))
    t7 = (v3326 ^ v3324)
    t8 = (v3328 * v3324)
    t9 = (v3339 >> 0x3c)
   t10 = (v3348 >> 0x20)
   t11 = (v3350 >> (zext<64>(extract<7:0>(v3341)) & 0x3f))
   t12 = (v3317 ^ v3295)
   t13 = (v3364 * v3284)
   t14 = (v3357 ^ v3335)
   t15 = (v3375 * v3324)
   t16 = (v3382 ^ v3371)
   t17 = (v3393 + v3386)
   t18 = (v3405 ^ v3403)
   t19 = (v3407 * v3403)
   t20 = (v3418 >> 0x3c)
   t21 = (v3427 >> 0x20)
   t22 = (v3429 >> (zext<64>(extract<7:0>(v3420)) & 0x3f))
   t23 = (v3436 ^ v3414)
   t24 = (v3443 * v3403)
   t25 = (v3450 ^ v3371)
   t26 = (v3461 ^ v3454)
   t27 = (v3472 ^ v3470)
   t28 = (v3485 * v3470)
   t29 = (v3496 >> 0x3c)
   t30 = (v3505 >> 0x20)
   t31 = (v3507 >> (zext<64>(extract<7:0>(v3498)) & 0x3f))
   t32 = (v3514 ^ v3492)
   t33 = (v3521 * v3470)
   t34 = (v3528 ^ v3371)
   t35 = (v3539 ^ v3532)
   t36 = zext<?>(v3548)
   t37 = concat(extract<63:8>(v3549), 0x0)
   t38 = (v3541 | v3463)
   t39 = concat(0x0, ((v3598 == 1) ? 0x1 : 0x0))
   t40 = (v3282 ^ v3602)
   t41 = (v3604 * v3602)
   t42 = (v3615 >> 0x3c)
   t43 = (v3626 >> 0x20)
   t44 = (v3628 >> (zext<64>(extract<7:0>(v3617)) & 0x3f))
   t45 = (v3635 ^ v3611)
   t46 = (v3642 * v3602)
   t47 = (v3649 ^ v3371)
   t48 = concat(0x0, ((v3675 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3971)
   t50 = (v3972 * v3395)
   t51 = (v4043 ^ v4041)
   t52 = (v4045 * v4041)
   t53 = (v4056 >> 0x3c)
   t54 = (v4065 >> 0x20)
   t55 = (v4067 >> (zext<64>(extract<7:0>(v4058)) & 0x3f))
   t56 = (v4074 ^ v4052)
   t57 = (v4091 * v4041)
   t58 = (v4104 ^ v4102)
   t59 = (v4106 * v4102)
   t60 = (v4117 >> 0x3c)
   t61 = (v4126 >> 0x20)
   t62 = (v4128 >> (zext<64>(extract<7:0>(v4119)) & 0x3f))
   t63 = (v4135 ^ v4113)
   t64 = (v4142 * v4102)
   t65 = (v4149 ^ v4098)
   t66 = (v4160 ^ v4153)
   t67 = (v4182 ^ v4180)
   t68 = (v4184 * v4180)
   t69 = (v4195 >> 0x3c)
   t70 = (v4204 >> 0x20)
   t71 = (v4206 >> (zext<64>(extract<7:0>(v4197)) & 0x3f))
   t72 = (v4213 ^ v4191)
   t73 = (v4220 * v4180)
   t74 = (v4227 ^ v4098)
   t75 = (v4240 ^ v4238)
   t76 = (v4242 * v4238)
   t77 = (v4253 >> 0x3c)
   t78 = (v4262 >> 0x20)
   t79 = (v4264 >> (zext<64>(extract<7:0>(v4255)) & 0x3f))
   t80 = (v4278 ^ v4231)
   t81 = (v4271 ^ v4249)
   t82 = (v4298 * v4238)
   t83 = (v4305 ^ v4098)
   t84 = (v4316 ^ v4309)
   t85 = (v4383 - v3979)
   t86 = -(v3979)
   t87 = (v4436 - v4412)
   t88 = (v4083 + v4438)
   t89 = (v4280 | v4162)
   t90 = (v4458 | v4325)
   t91 = concat(0x0, ((v4477 == 1) ? 0x1 : 0x0))
   t92 = (v3718 ^ v4483)
   t93 = (v4485 * v4483)
   t94 = (v4496 >> 0x3c)
   t95 = (v4505 >> 0x20)
   t96 = (v4507 >> (zext<64>(extract<7:0>(v4498)) & 0x3f))
   t97 = zext<?>(v4521)
   t98 = (v4514 ^ v4492)
   t99 = (v4540 * v4483)
  t100 = (v4547 ^ v4098)
  t101 = (v4600 + v4551)
  t102 = (v4438 - v4454)
  t103 = (v4602 + v4829)
  t104 = (v4837 * v4522)
  t105 = (v4862 - v4845)
  t106 = (v4864 + v4381)
  t107 = (v4829 + v4971)
  t108 = (v4978 - v4845)
  t109 = (v5002 + v4994)
  t110 = (v4412 + (v3772 + v3979))
  t111 = (v5012 + v4454)
  t112 = (v5020 + v4845)
  t113 = (v5044 + v5036)
  t114 = (v5107 | v4280)
  t115 = (v5109 | v4162)
  t116 = concat(0x0, ((v5142 == 0) ? 0x1 : 0x0))
  t117 = concat(extract<63:8>(v4994), 0x0)
  t118 = zext<?>(v5181)
  t119 = (v5240 - v5242)
  t120 = (v5288 & v5298)
  t121 = (v5277 >> 0x24)
  t122 = zext<?>(v5332)
  t123 = zext<?>(v5348)
  t124 = zext<?>(v5372)
  t125 = (v5373 << 0x24)
  t126 = (v5395 - v5388)
  t127 = (v5474 - v5472)
  t128 = (v5484 + v5476)
  t129 = (v5476 + v4971)
  t130 = (v5494 - v5511)
  t131 = (v5525 + v5523)
  t132 = (v3772 + v3979)
  t133 = (v5591 + v5472)
  t134 = (v5593 + v5511)
  t135 = (v5611 + v5609)
  t136 = (v5678 * v4522)
  t137 = (v5668 - v5686)
  t138 = (v5696 + v5690)
  t139 = (v5724 + v5686)
  t140 = (v5748 + v5740)
  t141 = (v5750 + v5099)
  t142 = (v5934 * v5932)
  t143 = (v5940 >> 0x20)
  t144 = (v5949 >> 0x3c)
  t145 = (v5942 >> (zext<64>(extract<7:0>(v5951)) & 0x3f))
  t146 = (v5958 ^ v5936)
  t147 = (v5967 * v5932)
  t148 = (v5974 ^ v5928)
  t149 = (v5999 * v5978)
  t150 = -(v6001)
  t151 = (v6017 * v5978)
  t152 = (v6023 ^ v5928)
  t153 = (v6025 ^ v6019)
  t154 = (v6039 * v5978)
  t155 = (v6045 - v6041)
  t156 = extract<63:56>(v2048)
  t157 = extract<55:48>(v2048)
  t158 = extract<47:40>(v2048)
  t159 = extract<39:32>(v2048)
  t160 = extract<31:24>(v2048)
  t161 = extract<23:16>(v2048)
  t162 = extract<15:8>(v2048)
  t163 = extract<63:56>(v2050)
  t164 = extract<55:48>(v2050)
  t165 = extract<47:40>(v2050)
  t166 = extract<39:32>(v2050)
  t167 = extract<31:24>(v2050)
  t168 = extract<23:16>(v2050)
  t169 = extract<15:8>(v2050)
  t170 = extract<63:56>(v2054)
  t171 = extract<55:48>(v2054)
  t172 = extract<47:40>(v2054)
  t173 = extract<39:32>(v2054)
  t174 = extract<31:24>(v2054)
  t175 = extract<23:16>(v2054)
  t176 = extract<15:8>(v2054)
  t177 = extract<63:56>(v2058)
  t178 = extract<55:48>(v2058)
  t179 = extract<47:40>(v2058)
  t180 = extract<39:32>(v2058)
  t181 = extract<31:24>(v2058)
  t182 = extract<23:16>(v2058)
  t183 = extract<15:8>(v2058)
  t184 = extract<63:56>(v2056)
  t185 = extract<55:48>(v2056)
  t186 = extract<47:40>(v2056)
  t187 = extract<39:32>(v2056)
  t188 = extract<31:24>(v2056)
  t189 = extract<23:16>(v2056)
  t190 = extract<15:8>(v2056)
  t191 = extract<63:56>(v2051)
  t192 = extract<55:48>(v2051)
  t193 = extract<47:40>(v2051)
  t194 = extract<39:32>(v2051)
  t195 = extract<31:24>(v2051)
  t196 = extract<23:16>(v2051)
  t197 = extract<15:8>(v2051)
  t198 = extract<63:56>(v2053)
  t199 = extract<55:48>(v2053)
  t200 = extract<47:40>(v2053)
  t201 = extract<39:32>(v2053)
  t202 = extract<31:24>(v2053)
  t203 = extract<23:16>(v2053)
  t204 = extract<15:8>(v2053)
  t205 = extract<63:56>(v2055)
  t206 = extract<55:48>(v2055)
  t207 = extract<47:40>(v2055)
  t208 = extract<39:32>(v2055)
  t209 = extract<31:24>(v2055)
  t210 = extract<23:16>(v2055)
  t211 = extract<15:8>(v2055)
  t212 = extract<63:56>(v2057)
  t213 = extract<55:48>(v2057)
  t214 = extract<47:40>(v2057)
  t215 = extract<39:32>(v2057)
  t216 = extract<31:24>(v2057)
  t217 = extract<23:16>(v2057)
  t218 = extract<15:8>(v2057)
  t219 = extract<63:56>(v2403)
  t220 = extract<55:48>(v2403)
  t221 = extract<47:40>(v2403)
  t222 = extract<39:32>(v2403)
  t223 = extract<31:24>(v2403)
  t224 = extract<23:16>(v2403)
  t225 = extract<15:8>(v2403)
  t226 = extract<63:56>(v2059)
  t227 = extract<55:48>(v2059)
  t228 = extract<47:40>(v2059)
  t229 = extract<39:32>(v2059)
  t230 = extract<31:24>(v2059)
  t231 = extract<23:16>(v2059)
  t232 = extract<15:8>(v2059)
  t233 = extract<63:56>(v2049)
  t234 = extract<55:48>(v2049)
  t235 = extract<47:40>(v2049)
  t236 = extract<39:32>(v2049)
  t237 = extract<31:24>(v2049)
  t238 = extract<23:16>(v2049)
  t239 = extract<15:8>(v2049)
  t240 = extract<63:56>(v3282)
  t241 = extract<55:48>(v3282)
  t242 = extract<47:40>(v3282)
  t243 = extract<39:32>(v3282)
  t244 = extract<31:24>(v3282)
  t245 = extract<23:16>(v3282)
  t246 = extract<15:8>(v3282)
  t247 = extract<31:0>(v3276)
  t248 = (v3653 - v3660)
  t249 = extract<63:56>(v3679)
  t250 = extract<55:48>(v3679)
  t251 = extract<47:40>(v3679)
  t252 = extract<39:32>(v3679)
  t253 = extract<31:24>(v3679)
  t254 = extract<23:16>(v3679)
  t255 = extract<15:8>(v3679)
  t256 = extract<63:56>(v3692)
  t257 = extract<55:48>(v3692)
  t258 = extract<47:40>(v3692)
  t259 = extract<39:32>(v3692)
  t260 = extract<31:24>(v3692)
  t261 = extract<23:16>(v3692)
  t262 = extract<15:8>(v3692)
  t263 = extract<63:56>(v3722)
  t264 = extract<55:48>(v3722)
  t265 = extract<47:40>(v3722)
  t266 = extract<39:32>(v3722)
  t267 = extract<31:24>(v3722)
  t268 = extract<23:16>(v3722)
  t269 = extract<15:8>(v3722)
  t270 = extract<63:56>(v3735)
  t271 = extract<55:48>(v3735)
  t272 = extract<47:40>(v3735)
  t273 = extract<39:32>(v3735)
  t274 = extract<31:24>(v3735)
  t275 = extract<23:16>(v3735)
  t276 = extract<15:8>(v3735)
  t277 = extract<63:56>(v3748)
  t278 = extract<55:48>(v3748)
  t279 = extract<47:40>(v3748)
  t280 = extract<39:32>(v3748)
  t281 = extract<31:24>(v3748)
  t282 = extract<23:16>(v3748)
  t283 = extract<15:8>(v3748)
  t284 = (extract<31:0>(v3798) & extract<31:0>(v3600))
  t285 = extract<63:56>(v4162)
  t286 = extract<55:48>(v4162)
  t287 = extract<47:40>(v4162)
  t288 = extract<39:32>(v4162)
  t289 = extract<31:24>(v4162)
  t290 = extract<23:16>(v4162)
  t291 = extract<15:8>(v4162)
  t292 = extract<63:56>(v4280)
  t293 = extract<55:48>(v4280)
  t294 = extract<47:40>(v4280)
  t295 = extract<39:32>(v4280)
  t296 = extract<31:24>(v4280)
  t297 = extract<23:16>(v4280)
  t298 = extract<15:8>(v4280)
  t299 = extract<63:56>(v4318)
  t300 = extract<55:48>(v4318)
  t301 = extract<47:40>(v4318)
  t302 = extract<39:32>(v4318)
  t303 = extract<31:24>(v4318)
  t304 = extract<23:16>(v4318)
  t305 = extract<15:8>(v4318)
  t306 = extract<63:56>((v3772 + v3979))
  t307 = extract<55:48>((v3772 + v3979))
  t308 = extract<47:40>((v3772 + v3979))
  t309 = extract<39:32>((v3772 + v3979))
  t310 = extract<31:24>((v3772 + v3979))
  t311 = extract<23:16>((v3772 + v3979))
  t312 = extract<15:8>((v3772 + v3979))
  t313 = extract<63:56>(v4393)
  t314 = extract<55:48>(v4393)
  t315 = extract<47:40>(v4393)
  t316 = extract<39:32>(v4393)
  t317 = extract<31:24>(v4393)
  t318 = extract<23:16>(v4393)
  t319 = extract<15:8>(v4393)
  t320 = (extract<31:0>(v4481) & 0x1)
  t321 = extract<63:56>(v4522)
  t322 = extract<55:48>(v4522)
  t323 = extract<47:40>(v4522)
  t324 = extract<39:32>(v4522)
  t325 = extract<31:24>(v4521)
  t326 = extract<23:16>(v4521)
  t327 = extract<15:8>(v4521)
  t328 = ((v5142 == 0) ? 0x1 : 0x0)
  t329 = zext<?>(v5180)
  t330 = extract<63:56>(v5099)
  t331 = extract<55:48>(v5099)
  t332 = extract<47:40>(v5099)
  t333 = extract<39:32>(v5099)
  t334 = extract<31:24>(v5099)
  t335 = extract<23:16>(v5099)
  t336 = extract<15:8>(v5099)
  t337 = extract<63:56>(v5256)
  t338 = extract<55:48>(v5256)
  t339 = extract<47:40>(v5256)
  t340 = extract<39:32>(v5256)
  t341 = extract<31:24>(v5256)
  t342 = extract<23:16>(v5256)
  t343 = extract<15:8>(v5256)
  t344 = extract<31:0>(v5316)
  t345 = (extract<31:0>(v5316) + zext<?>(v5342))
  t346 = (v5348 - (v5332 + zext<?>(v5366)))
  t347 = extract<63:56>(v5409)
  t348 = extract<55:48>(v5409)
  t349 = extract<47:40>(v5409)
  t350 = extract<39:32>(v5409)
  t351 = extract<31:24>(v5409)
  t352 = extract<23:16>(v5409)
  t353 = extract<15:8>(v5409)
  t354 = extract<63:56>(v5621)
  t355 = extract<55:48>(v5621)
  t356 = extract<47:40>(v5621)
  t357 = extract<39:32>(v5621)
  t358 = extract<31:24>(v5621)
  t359 = extract<23:16>(v5621)
  t360 = extract<15:8>(v5621)
  t361 = extract<63:56>(v5806)
  t362 = extract<55:48>(v5806)
  t363 = extract<47:40>(v5806)
  t364 = extract<39:32>(v5806)
  t365 = extract<31:24>(v5806)
  t366 = extract<23:16>(v5806)
  t367 = extract<15:8>(v5806)
  t368 = extract<63:56>(v5814)
  t369 = extract<55:48>(v5814)
  t370 = extract<47:40>(v5814)
  t371 = extract<39:32>(v5814)
  t372 = extract<31:24>(v5814)
  t373 = extract<23:16>(v5814)
  t374 = extract<15:8>(v5814)
  t375 = extract<63:56>(v5846)
  t376 = extract<55:48>(v5846)
  t377 = extract<47:40>(v5846)
  t378 = extract<39:32>(v5846)
  t379 = extract<31:24>(v5846)
  t380 = extract<23:16>(v5846)
  t381 = extract<15:8>(v5846)
  t382 = extract<63:56>(v5844)
  t383 = extract<55:48>(v5844)
  t384 = extract<47:40>(v5844)
  t385 = extract<39:32>(v5844)
  t386 = extract<31:24>(v5844)
  t387 = extract<23:16>(v5844)
  t388 = extract<15:8>(v5844)
  t389 = extract<7:0>(v5992)
  t390 = (0x2 * extract<7:0>(v5992))
  t391 = (0x3 * extract<7:0>(v5992))
  t392 = (0x4 * extract<7:0>(v5992))
  t393 = (0x5 * extract<7:0>(v5992))
  t394 = (0x6 * extract<7:0>(v5992))
  t395 = (0x7 * extract<7:0>(v5992))
  t396 = (0x8 * extract<7:0>(v5992))
  t397 = (0x9 * extract<7:0>(v5992))
  t398 = (0xa * extract<7:0>(v5992))
  t399 = (0xb * extract<7:0>(v5992))
  t400 = (0xc * extract<7:0>(v5992))
  t401 = (0xd * extract<7:0>(v5992))
  t402 = (0xe * extract<7:0>(v5992))
  t403 = (0xf * extract<7:0>(v5992))
  t404 = (0x10 * extract<7:0>(v5992))
  t405 = (0x11 * extract<7:0>(v5992))
  t406 = (0x12 * extract<7:0>(v5992))
  t407 = (0x13 * extract<7:0>(v5992))
  t408 = (0x14 * extract<7:0>(v5992))
  t409 = (0x15 * extract<7:0>(v5992))
  t410 = (0x16 * extract<7:0>(v5992))
  t411 = (0x17 * extract<7:0>(v5992))
  t412 = (0x18 * extract<7:0>(v5992))
  t413 = (0x19 * extract<7:0>(v5992))
  t414 = (0x1a * extract<7:0>(v5992))
  t415 = (0x1b * extract<7:0>(v5992))
  t416 = (0x1c * extract<7:0>(v5992))
  t417 = (0x1d * extract<7:0>(v5992))
  t418 = (0x1e * extract<7:0>(v5992))
  t419 = (0x1f * extract<7:0>(v5992))
  t420 = (0x20 * extract<7:0>(v5992))
  t421 = (0x21 * extract<7:0>(v5992))
  t422 = (0x22 * extract<7:0>(v5992))
  t423 = (0x23 * extract<7:0>(v5992))
  t424 = (0x24 * extract<7:0>(v5992))
  t425 = (0x25 * extract<7:0>(v5992))
  t426 = (0x26 * extract<7:0>(v5992))
  t427 = (0x27 * extract<7:0>(v5992))
  t428 = (0x28 * extract<7:0>(v5992))
  t429 = (0x29 * extract<7:0>(v5992))
  t430 = (0x2a * extract<7:0>(v5992))
  t431 = (0x2b * extract<7:0>(v5992))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14016c333: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141020e90: mov rbp, rsp
    rbp = v2770;

    // 0x141020e9a: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141020eaf: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x141020ee9: mov r10, r8
    r10 = v2805;

    // 0x141020eec: xor r10, r9
    r10 = v2857;

    // 0x141020ef3: mov rcx, r10
    rcx = v2868;

    // 0x141020efa: mov rax, r10
    rax = v2868;

    // 0x141020f0e: mov rbx, r8
    rbx = v2805;

    // 0x141020f11: xor rbx, r11
    rbx = v2897;

    // 0x141020f18: mov rcx, rbx
    rcx = v2908;

    // 0x141020f1f: mov rdi, rbx
    rdi = v2908;

    // 0x141020f47: mov r11, rcx
    r11 = v2968;

    // 0x141020f5f: mov r9, r8
    r9 = v2805;

    // 0x141020f62: xor r9, rax
    r9 = v2988;

    // 0x141020f69: mov rcx, r9
    rcx = v3010;

    // 0x141020f70: mov r10, r9
    r10 = v3010;

    // 0x141020f9a: or rcx, r11
    rcx = v2975;

    // 0x141020faa: mov r10, r8
    r10 = v2805;

    // 0x141020fad: xor r10, r9
    r10 = v3093;

    // 0x141020fb4: mov rcx, r10
    rcx = v3104;

    // 0x141020fbb: mov r11, r10
    r11 = v3104;

    // 0x141020ff1: imul r14, rcx
    r14 = v2849;

    // 0x14102100b: mov rsi, rcx
    rsi = v3225;

    // 0x141021034: setb r13b
    r13 = t1;

    // 0x14102103c: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14102104e: mov r10, rax
    r10 = v3282;

    // 0x141021051: xor r10, r9
    r10 = t2;

    // 0x141021054: imul r10, r9
    r10 = t3;

    // 0x141021058: mov rcx, r10
    rcx = v3295;

    // 0x14102105b: shr rcx, 0x3c
    rcx = t4;

    // 0x14102105f: mov rdx, r10
    rdx = v3295;

    // 0x141021062: shr rdx, 0x20
    rdx = t5;

    // 0x141021066: shr rdx, cl
    rdx = t6;

    // 0x141021073: mov rbx, rax
    rbx = v3282;

    // 0x141021076: xor rbx, r11
    rbx = t7;

    // 0x141021079: imul rbx, r11
    rbx = t8;

    // 0x14102107d: mov rcx, rbx
    rcx = v3335;

    // 0x141021080: shr rcx, 0x3c
    rcx = t9;

    // 0x141021084: mov r15, rbx
    r15 = v3335;

    // 0x141021087: shr r15, 0x20
    r15 = t10;

    // 0x14102108b: shr r15, cl
    r15 = t11;

    // 0x14102108e: xor rdx, r10
    rdx = t12;

    // 0x141021091: imul rdx, r9
    rdx = t13;

    // 0x141021095: xor r15, rbx
    r15 = t14;

    // 0x141021098: imul r15, r11
    r15 = t15;

    // 0x14102109c: xor r15, rdx
    r15 = t16;

    // 0x1410210a9: add r11, r15
    r11 = t17;

    // 0x1410210b6: mov r10, rax
    r10 = v3282;

    // 0x1410210b9: xor r10, r9
    r10 = t18;

    // 0x1410210bc: imul r10, r9
    r10 = t19;

    // 0x1410210c0: mov rcx, r10
    rcx = v3414;

    // 0x1410210c3: shr rcx, 0x3c
    rcx = t20;

    // 0x1410210c7: mov rbx, r10
    rbx = v3414;

    // 0x1410210ca: shr rbx, 0x20
    rbx = t21;

    // 0x1410210ce: shr rbx, cl
    rbx = t22;

    // 0x1410210d1: xor rbx, r10
    rbx = t23;

    // 0x1410210d4: imul rbx, r9
    rbx = t24;

    // 0x1410210d8: xor rbx, rdx
    rbx = t25;

    // 0x1410210e5: xor r10, rbx
    r10 = t26;

    // 0x1410210f2: mov rbx, rax
    rbx = v3282;

    // 0x1410210fc: xor rbx, r9
    rbx = t27;

    // 0x1410210ff: imul rbx, r9
    rbx = t28;

    // 0x141021103: mov rcx, rbx
    rcx = v3492;

    // 0x141021106: shr rcx, 0x3c
    rcx = t29;

    // 0x14102110a: mov r15, rbx
    r15 = v3492;

    // 0x14102110d: shr r15, 0x20
    r15 = t30;

    // 0x141021111: shr r15, cl
    r15 = t31;

    // 0x141021114: xor r15, rbx
    r15 = t32;

    // 0x141021117: imul r15, r9
    r15 = t33;

    // 0x14102111b: xor r15, rdx
    r15 = t34;

    // 0x141021128: xor rcx, r15
    rcx = t35;

    // 0x14102112b: mov r15d, r13d
    r15 = t36;

    // 0x14102112e: or r15b, sil
    r15 = t37;

    // 0x14102113f: mov r9, rbx
    r9 = v3562;

    // 0x141021150: or rcx, r10
    rcx = t38;

    // 0x141021153: sete r15b
    r15 = t39;

    // 0x141021161: xor rax, r10
    rax = t40;

    // 0x141021164: imul rax, r10
    rax = t41;

    // 0x141021168: mov rcx, rax
    rcx = v3611;

    // 0x14102116b: shr rcx, 0x3c
    rcx = t42;

    // 0x14102116f: mov rsi, r12
    rsi = v2673;

    // 0x141021172: mov r12, rax
    r12 = v3611;

    // 0x141021175: shr r12, 0x20
    r12 = t43;

    // 0x141021179: shr r12, cl
    r12 = t44;

    // 0x14102117c: xor r12, rax
    r12 = t45;

    // 0x14102117f: imul r12, r10
    r12 = t46;

    // 0x141021183: xor r12, rdx
    r12 = t47;

    // 0x14102119a: mov rax, qword ptr [rsi + 8]
    rax = v2048;

    // 0x1410211a5: mov rax, qword ptr [rsi + 0x30]
    rax = v2050;

    // 0x1410211b8: mov r13, qword ptr [rsi + 0x88]
    r13 = v2058;

    // 0x1410211bf: mov rcx, qword ptr [rsi + 0xa8]
    rcx = v2315;

    // 0x1410211c6: mov r14, qword ptr [rsi + 0xe8]
    r14 = v2051;

    // 0x1410211d4: mov r14, qword ptr [rsi + 0x150]
    r14 = v2403;

    // 0x1410211e2: mov r14, qword ptr [rsi + 0x158]
    r14 = v2059;

    // 0x1410211f7: mov rsi, qword ptr [rsi]
    rsi = v2710;

    // 0x141021209: sete r10b
    r10 = t48;

    // 0x141021217: mov r12, qword ptr [rbp - 0x40]
    r12 = v2807;

    // 0x14102122f: mov rax, qword ptr [rbp - 0x10]
    rax = v3175;

    // 0x141021233: imul r14, rax
    r14 = v3821;

    // 0x141021237: mov rdx, rbx
    rdx = v3562;

    // 0x14102125d: mov r14, r12
    r14 = v3802;

    // 0x141021273: imul rdx, rax
    rdx = v3901;

    // 0x1410212a3: and r10d, r15d
    r10 = t49;

    // 0x1410212a6: imul r10, r11
    r10 = t50;

    // 0x1410212b4: mov r8, qword ptr [rbp - 0x20]
    r8 = v2805;

    // 0x1410212b8: xor r8, rsi
    r8 = v3983;

    // 0x1410212bf: mov rcx, r8
    rcx = v3994;

    // 0x1410212c6: mov rdx, r8
    rdx = v3994;

    // 0x1410212e4: mov r8, r13
    r8 = v3718;

    // 0x1410212e7: xor r8, rsi
    r8 = t51;

    // 0x1410212ea: imul r8, rsi
    r8 = t52;

    // 0x1410212ee: mov rcx, r8
    rcx = v4052;

    // 0x1410212f1: shr rcx, 0x3c
    rcx = t53;

    // 0x1410212f5: mov rdi, r8
    rdi = v4052;

    // 0x1410212f8: shr rdi, 0x20
    rdi = t54;

    // 0x1410212fc: shr rdi, cl
    rdi = t55;

    // 0x14102130c: xor rdi, r8
    rdi = t56;

    // 0x14102130f: imul rdi, rsi
    rdi = t57;

    // 0x14102131d: mov rsi, r13
    rsi = v3718;

    // 0x141021320: xor rsi, rdx
    rsi = t58;

    // 0x141021323: imul rsi, rdx
    rsi = t59;

    // 0x141021327: mov rcx, rsi
    rcx = v4113;

    // 0x14102132a: shr rcx, 0x3c
    rcx = t60;

    // 0x14102132e: mov r8, rsi
    r8 = v4113;

    // 0x141021331: shr r8, 0x20
    r8 = t61;

    // 0x141021335: shr r8, cl
    r8 = t62;

    // 0x141021338: xor r8, rsi
    r8 = t63;

    // 0x14102133b: imul r8, rdx
    r8 = t64;

    // 0x14102133f: xor r8, rdi
    r8 = t65;

    // 0x14102134c: xor r12, r8
    r12 = t66;

    // 0x14102135d: mov r8, r13
    r8 = v3718;

    // 0x141021360: xor r8, rsi
    r8 = t67;

    // 0x141021363: imul r8, rsi
    r8 = t68;

    // 0x141021367: mov rcx, r8
    rcx = v4191;

    // 0x14102136a: shr rcx, 0x3c
    rcx = t69;

    // 0x14102136e: mov rdx, r8
    rdx = v4191;

    // 0x141021371: shr rdx, 0x20
    rdx = t70;

    // 0x141021375: shr rdx, cl
    rdx = t71;

    // 0x141021378: xor rdx, r8
    rdx = t72;

    // 0x14102137b: imul rdx, rsi
    rdx = t73;

    // 0x14102137f: xor rdx, rdi
    rdx = t74;

    // 0x14102138c: mov r8, r13
    r8 = v3718;

    // 0x14102138f: xor r8, rsi
    r8 = t75;

    // 0x141021392: imul r8, rsi
    r8 = t76;

    // 0x141021396: mov rcx, r8
    rcx = v4249;

    // 0x141021399: shr rcx, 0x3c
    rcx = t77;

    // 0x14102139d: mov r11, r8
    r11 = v4249;

    // 0x1410213a0: shr r11, 0x20
    r11 = t78;

    // 0x1410213a4: shr r11, cl
    r11 = t79;

    // 0x1410213b1: xor rax, rdx
    rax = t80;

    // 0x1410213b8: xor r11, r8
    r11 = t81;

    // 0x1410213bb: imul r11, rsi
    r11 = t82;

    // 0x1410213bf: xor r11, rdi
    r11 = t83;

    // 0x1410213cc: xor rcx, r11
    rcx = t84;

    // 0x1410213cf: mov r11, rcx
    r11 = v4318;

    // 0x1410213da: mov r8, r14
    r8 = v3881;

    // 0x1410213f8: mov rdx, rbx
    rdx = v4381;

    // 0x1410213fb: sub rdx, r10
    rdx = t85;

    // 0x1410213fe: neg r10
    r10 = t86;

    // 0x141021405: imul rdx, rcx
    rdx = v4385;

    // 0x141021409: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3175;

    // 0x141021414: mov r14, r10
    r14 = v4393;

    // 0x141021417: sub r14, rdx
    r14 = t87;

    // 0x14102141a: add r15, r14
    r15 = t88;

    // 0x14102141d: imul r15, rcx
    r15 = v4446;

    // 0x141021421: or rax, r12
    rax = t89;

    // 0x141021426: or rax, r11
    rax = t90;

    // 0x141021429: sete sil
    rsi = t91;

    // 0x14102142d: mov r10, rsi
    r10 = v4479;

    // 0x14102143a: xor r13, rsi
    r13 = t92;

    // 0x14102143d: imul r13, rsi
    r13 = t93;

    // 0x141021441: mov rcx, r13
    rcx = v4492;

    // 0x141021444: shr rcx, 0x3c
    rcx = t94;

    // 0x141021448: mov r11, r13
    r11 = v4492;

    // 0x14102144b: shr r11, 0x20
    r11 = t95;

    // 0x14102144f: shr r11, cl
    r11 = t96;

    // 0x141021452: and r10d, r9d
    r10 = t97;

    // 0x141021459: xor r11, r13
    r11 = t98;

    // 0x14102145c: imul r11, rsi
    r11 = t99;

    // 0x141021460: xor r11, rdi
    r11 = t100;

    // 0x14102146d: mov r9, qword ptr [rbp - 0x78]
    r9 = v3705;

    // 0x141021471: mov r13, r9
    r13 = v4560;

    // 0x14102147b: mov rcx, r13
    rcx = v4571;

    // 0x141021482: mov rax, r13
    rax = v4571;

    // 0x141021496: add rsi, r11
    rsi = t101;

    // 0x1410214aa: mov r13, r9
    r13 = v4560;

    // 0x1410214b4: mov rcx, r13
    rcx = v4632;

    // 0x1410214bb: mov rdi, r13
    rdi = v4632;

    // 0x1410214d9: mov r12, r9
    r12 = v4560;

    // 0x1410214e3: mov rcx, r12
    rcx = v4690;

    // 0x1410214ea: mov r13, r12
    r13 = v4690;

    // 0x141021525: mov r12, r9
    r12 = v4560;

    // 0x14102152f: mov rcx, r12
    rcx = v4773;

    // 0x141021536: mov r13, r12
    r13 = v4773;

    // 0x141021557: sub r14, r15
    r14 = t102;

    // 0x14102155a: add rsi, r14
    rsi = t103;

    // 0x14102155d: imul rsi, r10
    rsi = t104;

    // 0x141021564: mov r10, r8
    r10 = v4355;

    // 0x141021567: mov r8, qword ptr [rbp - 0x30]
    r8 = v3225;

    // 0x14102156e: mov r13, r14
    r13 = v4829;

    // 0x141021571: sub r13, rsi
    r13 = t105;

    // 0x141021574: add r13, rbx
    r13 = t106;

    // 0x141021597: mov r11, r9
    r11 = v4560;

    // 0x1410215a1: mov rcx, r11
    rcx = v4924;

    // 0x1410215a8: mov r9, r11
    r9 = v4924;

    // 0x1410215bf: add r14, r9
    r14 = t107;

    // 0x1410215c2: sub r14, rsi
    r14 = t108;

    // 0x1410215c5: sub r14, r13
    r14 = v4986;

    // 0x1410215d2: add rdi, r14
    rdi = t109;

    // 0x1410215d5: add rdx, qword ptr [rbp - 0x38]
    rdx = t110;

    // 0x1410215d9: add rdx, r15
    rdx = t111;

    // 0x1410215dc: add rdx, rsi
    rdx = t112;

    // 0x1410215df: add rdx, r13
    rdx = v5028;

    // 0x1410215ec: add r11, rdx
    r11 = t113;

    // 0x1410215ef: mov rdx, r8
    rdx = v4953;

    // 0x141021603: mov r10, qword ptr [rbp - 0x88]
    r10 = v3785;

    // 0x14102160a: mov rsi, r10
    rsi = v5088;

    // 0x141021610: add r11, rdi
    r11 = v5046;

    // 0x141021613: mov rax, qword ptr [rbp - 0x60]
    rax = v4318;

    // 0x141021617: or rax, qword ptr [rbp - 0x68]
    rax = t114;

    // 0x14102161b: mov r8, qword ptr [rbp - 0x90]
    r8 = v3679;

    // 0x141021622: sub r8, rsi
    r8 = v5116;

    // 0x141021625: mov rcx, rdx
    rcx = v5054;

    // 0x141021628: mov r13, qword ptr [rbp - 0x58]
    r13 = v4880;

    // 0x14102162c: or rcx, r13
    rcx = v5128;

    // 0x14102162f: or rax, qword ptr [rbp - 0x70]
    rax = t115;

    // 0x141021633: setne dl
    rdx = t116;

    // 0x141021636: mov rax, qword ptr [rbp - 0xc8]
    rax = v3153;

    // 0x14102163d: or rax, qword ptr [rbp - 0xd0]
    rax = v3059;

    // 0x141021644: mov r14b, byte ptr [rbp - 1]
    r14 = t117;

    // 0x141021648: or dl, r14b
    rdx = t116;

    // 0x14102164b: or rax, qword ptr [rbp - 0xd8]
    rax = v2968;

    // 0x141021659: movzx r14d, dl
    r14 = t118;

    // 0x141021664: or rdx, rcx
    rdx = v5130;

    // 0x141021667: mov rax, r8
    rax = v5118;

    // 0x14102166e: add rax, rsi
    rax = v5092;

    // 0x141021671: mov rsi, rax
    rsi = v5206;

    // 0x141021674: mov rax, qword ptr [rbp - 0x98]
    rax = v3624;

    // 0x141021682: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3692;

    // 0x141021689: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3735;

    // 0x141021690: sub rsi, rdi
    rsi = t119;

    // 0x141021697: add rsi, rdi
    rsi = v5242;

    // 0x14102169e: mov rsi, r10
    rsi = v5088;

    // 0x1410216a1: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3748;

    // 0x1410216a8: or rsi, r8
    rsi = v5277;

    // 0x1410216ab: lea rdi, [r10 + r8]
    rdi = v5277;

    // 0x1410216af: mov r14, rdi
    r14 = v5286;

    // 0x1410216bf: mov r15, r10
    r15 = v5088;

    // 0x1410216c5: and r14, rsi
    r14 = t120;

    // 0x1410216c8: shr r8, 0x24
    r8 = t121;

    // 0x1410216d3: or r12d, r8d
    r12 = t122;

    // 0x1410216d9: adc r10d, r8d
    r10 = t123;

    // 0x1410216e2: sbb r10d, r12d
    r10 = t124;

    // 0x1410216e5: shl r10, 0x24
    r10 = t125;

    // 0x1410216e9: or r10, rdi
    r10 = v5381;

    // 0x1410216ec: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3722;

    // 0x1410216f3: sub rsi, r10
    rsi = t126;

    // 0x1410216fa: add rsi, r10
    rsi = v5388;

    // 0x141021704: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3282;

    // 0x14102170b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3859;

    // 0x14102170f: sub rsi, rdi
    rsi = v5428;

    // 0x141021716: add rsi, rdi
    rsi = v5430;

    // 0x14102172e: mov r14, qword ptr [rbp - 0x48]
    r14 = v2792;

    // 0x141021732: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4393;

    // 0x141021736: sub rdi, r14
    rdi = t127;

    // 0x141021743: add rsi, rdi
    rsi = t128;

    // 0x141021746: add rdi, r9
    rdi = t129;

    // 0x141021749: mov r8, qword ptr [rbp - 0x20]
    r8 = v4368;

    // 0x14102174d: or r13, r8
    r13 = v5502;

    // 0x141021750: imul rsi, r13
    rsi = v5486;

    // 0x141021754: sub rdi, rsi
    rdi = t130;

    // 0x141021757: mov r9, rdi
    r9 = v5515;

    // 0x141021764: add rdi, r9
    rdi = t131;

    // 0x141021767: mov r9, qword ptr [rbp - 0x30]
    r9 = v4953;

    // 0x14102176f: or r9, r13
    r9 = v5504;

    // 0x14102177f: imul r9, r10
    r9 = v5550;

    // 0x14102179a: mov rdx, qword ptr [rbp - 0x38]
    rdx = t132;

    // 0x14102179e: add rdx, r14
    rdx = t133;

    // 0x1410217a1: add rdx, rsi
    rdx = t134;

    // 0x1410217a4: mov rsi, rdx
    rsi = v5601;

    // 0x1410217b1: add rdx, rsi
    rdx = t135;

    // 0x1410217b4: add rdx, rdi
    rdx = v5613;

    // 0x1410217c5: mov r9, r8
    r9 = v5502;

    // 0x1410217c8: imul rbx, r8
    rbx = v5640;

    // 0x1410217d9: imul rdx, qword ptr [rbp - 0x10]
    rdx = v5656;

    // 0x1410217ee: imul rsi, qword ptr [rbp - 0x18]
    rsi = t136;

    // 0x1410217fd: imul r9, rdi
    r9 = v5690;

    // 0x141021801: sub rbx, rsi
    rbx = t137;

    // 0x141021804: add rbx, rdi
    rbx = t138;

    // 0x141021811: add r9, rsi
    r9 = t139;

    // 0x141021814: add r9, rbx
    r9 = v5732;

    // 0x141021821: add rcx, r9
    rcx = t140;

    // 0x141021824: add rcx, r11
    rcx = t141;

    // 0x141021827: mov r12, rax
    r12 = v5216;

    // 0x141021831: pop rbp
    rbp = v2057;

    // 0x14040fca5: mov rsp, r12
    rsp = v5766;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5214;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5256;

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
    r9 = v5409;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5444;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v5800;

    // 0x14014ff7b: mov rax, rcx
    rax = v5794;

    // 0x14014ff88: mov r10, rsi
    r10 = v5928;

    // 0x14014ff8b: imul r10, r8
    r10 = t142;

    // 0x14014ff8f: mov rbx, r10
    rbx = v5936;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t143;

    // 0x14014ff96: mov rcx, r10
    rcx = v5936;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t144;

    // 0x14014ff9d: shr rbx, cl
    rbx = t145;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v5850;

    // 0x14014ffa3: xor rbx, r10
    rbx = t146;

    // 0x14014ffa6: imul rbx, r8
    rbx = t147;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t148;

    // 0x14014ffb1: or rax, r9
    rax = v5824;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t149;

    // 0x14014ffc9: neg rcx
    rcx = t150;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t151;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t152;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t153;

    // 0x14014fff8: imul rdx, rbx
    rdx = t154;

    // 0x140150003: sub r9, rdx
    r9 = t155;

    // 0x140150006: mov rdx, rax
    rdx = v5992;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t156;
    *(uint8_t*)0x7fff001fee4e = t157;
    *(uint8_t*)0x7fff001fee4d = t158;
    *(uint8_t*)0x7fff001fee4c = t159;
    *(uint8_t*)0x7fff001fee4b = t160;
    *(uint8_t*)0x7fff001fee4a = t161;
    *(uint8_t*)0x7fff001fee49 = t162;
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
    *(uint8_t*)0x7fff001fee77 = t163;
    *(uint8_t*)0x7fff001fee76 = t164;
    *(uint8_t*)0x7fff001fee75 = t165;
    *(uint8_t*)0x7fff001fee74 = t166;
    *(uint8_t*)0x7fff001fee73 = t167;
    *(uint8_t*)0x7fff001fee72 = t168;
    *(uint8_t*)0x7fff001fee71 = t169;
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
    *(uint8_t*)0x7fff001fee97 = t170;
    *(uint8_t*)0x7fff001fee96 = t171;
    *(uint8_t*)0x7fff001fee95 = t172;
    *(uint8_t*)0x7fff001fee94 = t173;
    *(uint8_t*)0x7fff001fee93 = t174;
    *(uint8_t*)0x7fff001fee92 = t175;
    *(uint8_t*)0x7fff001fee91 = t176;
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
    *(uint8_t*)0x7fff001feecf = t177;
    *(uint8_t*)0x7fff001feece = t178;
    *(uint8_t*)0x7fff001feecd = t179;
    *(uint8_t*)0x7fff001feecc = t180;
    *(uint8_t*)0x7fff001feecb = t181;
    *(uint8_t*)0x7fff001feeca = t182;
    *(uint8_t*)0x7fff001feec9 = t183;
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
    *(uint8_t*)0x7fff001fee27 = t184;
    *(uint8_t*)0x7fff001fee26 = t185;
    *(uint8_t*)0x7fff001fee25 = t186;
    *(uint8_t*)0x7fff001fee24 = t187;
    *(uint8_t*)0x7fff001fee23 = t188;
    *(uint8_t*)0x7fff001fee22 = t189;
    *(uint8_t*)0x7fff001fee21 = t190;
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
    *(uint8_t*)0x7fff001fef2f = t191;
    *(uint8_t*)0x7fff001fef2e = t192;
    *(uint8_t*)0x7fff001fef2d = t193;
    *(uint8_t*)0x7fff001fef2c = t194;
    *(uint8_t*)0x7fff001fef2b = t195;
    *(uint8_t*)0x7fff001fef2a = t196;
    *(uint8_t*)0x7fff001fef29 = t197;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t198;
    *(uint8_t*)0x7fff001fef3e = t199;
    *(uint8_t*)0x7fff001fef3d = t200;
    *(uint8_t*)0x7fff001fef3c = t201;
    *(uint8_t*)0x7fff001fef3b = t202;
    *(uint8_t*)0x7fff001fef3a = t203;
    *(uint8_t*)0x7fff001fef39 = t204;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t205;
    *(uint8_t*)0x7fff001fef46 = t206;
    *(uint8_t*)0x7fff001fef45 = t207;
    *(uint8_t*)0x7fff001fef44 = t208;
    *(uint8_t*)0x7fff001fef43 = t209;
    *(uint8_t*)0x7fff001fef42 = t210;
    *(uint8_t*)0x7fff001fef41 = t211;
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
    *(uint8_t*)0x7fff001fef67 = t212;
    *(uint8_t*)0x7fff001fef66 = t213;
    *(uint8_t*)0x7fff001fef65 = t214;
    *(uint8_t*)0x7fff001fef64 = t215;
    *(uint8_t*)0x7fff001fef63 = t216;
    *(uint8_t*)0x7fff001fef62 = t217;
    *(uint8_t*)0x7fff001fef61 = t218;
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
    *(uint8_t*)0x7fff001fef97 = t219;
    *(uint8_t*)0x7fff001fef96 = t220;
    *(uint8_t*)0x7fff001fef95 = t221;
    *(uint8_t*)0x7fff001fef94 = t222;
    *(uint8_t*)0x7fff001fef93 = t223;
    *(uint8_t*)0x7fff001fef92 = t224;
    *(uint8_t*)0x7fff001fef91 = t225;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t226;
    *(uint8_t*)0x7fff001fef9e = t227;
    *(uint8_t*)0x7fff001fef9d = t228;
    *(uint8_t*)0x7fff001fef9c = t229;
    *(uint8_t*)0x7fff001fef9b = t230;
    *(uint8_t*)0x7fff001fef9a = t231;
    *(uint8_t*)0x7fff001fef99 = t232;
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
    *(uint8_t*)0x7fff001fefb7 = t233;
    *(uint8_t*)0x7fff001fefb6 = t234;
    *(uint8_t*)0x7fff001fefb5 = t235;
    *(uint8_t*)0x7fff001fefb4 = t236;
    *(uint8_t*)0x7fff001fefb3 = t237;
    *(uint8_t*)0x7fff001fefb2 = t238;
    *(uint8_t*)0x7fff001fefb1 = t239;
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

    // 0x1403afdc5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14016c344: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14016c355: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141020e8f: push rbp
    *(uint8_t*)0x7fff001fee37 = t212;
    *(uint8_t*)0x7fff001fee36 = t213;
    *(uint8_t*)0x7fff001fee35 = t214;
    *(uint8_t*)0x7fff001fee34 = t215;
    *(uint8_t*)0x7fff001fee33 = t216;
    *(uint8_t*)0x7fff001fee32 = t217;
    *(uint8_t*)0x7fff001fee31 = t218;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141020ea2: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x141020ecb: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2820;

    // 0x141020f4a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2968;

    // 0x141020f5b: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x141020f91: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3059;

    // 0x141020fdc: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3153;

    // 0x141020fed: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3175;

    // 0x141021001: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0xac;
    *(uint8_t*)0x7fff001fedf6 = 0xc3;
    *(uint8_t*)0x7fff001fedf5 = 0x60;
    *(uint8_t*)0x7fff001fedf4 = 0xbf;
    *(uint8_t*)0x7fff001fedf3 = 0xfe;
    *(uint8_t*)0x7fff001fedf2 = 0xf8;
    *(uint8_t*)0x7fff001fedf1 = 0xa5;
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x141021005: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf49afdd89f62cd64;

    // 0x14102100e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3225;

    // 0x14102101e: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x483c82108609d8a8;

    // 0x141021024: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x141021031: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x483c82108609d8a7;

    // 0x141021038: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1410210f5: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t240;
    *(uint8_t*)0x7fff001fed76 = t241;
    *(uint8_t*)0x7fff001fed75 = t242;
    *(uint8_t*)0x7fff001fed74 = t243;
    *(uint8_t*)0x7fff001fed73 = t244;
    *(uint8_t*)0x7fff001fed72 = t245;
    *(uint8_t*)0x7fff001fed71 = t246;
    *(uint64_t*)0x7fff001fed70 = v3282;

    // 0x14102112b: mov r15d, r13d
    *(bytes<0>*)<sym> = t247;

    // 0x141021193: cmp r12, rax
    *(bytes<0>*)<sym> = t248;

    // 0x14102119e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t249;
    *(uint8_t*)0x7fff001feda6 = t250;
    *(uint8_t*)0x7fff001feda5 = t251;
    *(uint8_t*)0x7fff001feda4 = t252;
    *(uint8_t*)0x7fff001feda3 = t253;
    *(uint8_t*)0x7fff001feda2 = t254;
    *(uint8_t*)0x7fff001feda1 = t255;
    *(uint64_t*)0x7fff001feda0 = v3679;

    // 0x1410211a9: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t256;
    *(uint8_t*)0x7fff001fed8e = t257;
    *(uint8_t*)0x7fff001fed8d = t258;
    *(uint8_t*)0x7fff001fed8c = t259;
    *(uint8_t*)0x7fff001fed8b = t260;
    *(uint8_t*)0x7fff001fed8a = t261;
    *(uint8_t*)0x7fff001fed89 = t262;
    *(uint64_t*)0x7fff001fed88 = v3692;

    // 0x1410211b4: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v3705;

    // 0x1410211cd: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t263;
    *(uint8_t*)0x7fff001fed7e = t264;
    *(uint8_t*)0x7fff001fed7d = t265;
    *(uint8_t*)0x7fff001fed7c = t266;
    *(uint8_t*)0x7fff001fed7b = t267;
    *(uint8_t*)0x7fff001fed7a = t268;
    *(uint8_t*)0x7fff001fed79 = t269;
    *(uint64_t*)0x7fff001fed78 = v3722;

    // 0x1410211db: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t270;
    *(uint8_t*)0x7fff001fed96 = t271;
    *(uint8_t*)0x7fff001fed95 = t272;
    *(uint8_t*)0x7fff001fed94 = t273;
    *(uint8_t*)0x7fff001fed93 = t274;
    *(uint8_t*)0x7fff001fed92 = t275;
    *(uint8_t*)0x7fff001fed91 = t276;
    *(uint64_t*)0x7fff001fed90 = v3735;

    // 0x1410211e9: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t277;
    *(uint8_t*)0x7fff001fed86 = t278;
    *(uint8_t*)0x7fff001fed85 = t279;
    *(uint8_t*)0x7fff001fed84 = t280;
    *(uint8_t*)0x7fff001fed83 = t281;
    *(uint8_t*)0x7fff001fed82 = t282;
    *(uint8_t*)0x7fff001fed81 = t283;
    *(uint64_t*)0x7fff001fed80 = v3748;

    // 0x1410211f0: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v3624;

    // 0x1410211fa: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3772;

    // 0x141021202: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3785;

    // 0x14102124c: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3859;

    // 0x14102129f: mov qword ptr [rbx + r9], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v3952;

    // 0x1410212a3: and r10d, r15d
    *(bytes<0>*)<sym> = t284;

    // 0x14102134f: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t285;
    *(uint8_t*)0x7fff001fedc6 = t286;
    *(uint8_t*)0x7fff001fedc5 = t287;
    *(uint8_t*)0x7fff001fedc4 = t288;
    *(uint8_t*)0x7fff001fedc3 = t289;
    *(uint8_t*)0x7fff001fedc2 = t290;
    *(uint8_t*)0x7fff001fedc1 = t291;
    *(uint64_t*)0x7fff001fedc0 = v4162;

    // 0x1410213b4: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t292;
    *(uint8_t*)0x7fff001fedce = t293;
    *(uint8_t*)0x7fff001fedcd = t294;
    *(uint8_t*)0x7fff001fedcc = t295;
    *(uint8_t*)0x7fff001fedcb = t296;
    *(uint8_t*)0x7fff001fedca = t297;
    *(uint8_t*)0x7fff001fedc9 = t298;
    *(uint64_t*)0x7fff001fedc8 = v4280;

    // 0x1410213d2: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t299;
    *(uint8_t*)0x7fff001fedd6 = t300;
    *(uint8_t*)0x7fff001fedd5 = t301;
    *(uint8_t*)0x7fff001fedd4 = t302;
    *(uint8_t*)0x7fff001fedd3 = t303;
    *(uint8_t*)0x7fff001fedd2 = t304;
    *(uint8_t*)0x7fff001fedd1 = t305;
    *(uint64_t*)0x7fff001fedd0 = v4318;

    // 0x1410213d6: add qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t306;
    *(uint8_t*)0x7fff001fedfe = t307;
    *(uint8_t*)0x7fff001fedfd = t308;
    *(uint8_t*)0x7fff001fedfc = t309;
    *(uint8_t*)0x7fff001fedfb = t310;
    *(uint8_t*)0x7fff001fedfa = t311;
    *(uint8_t*)0x7fff001fedf9 = t312;
    *(uint64_t*)0x7fff001fedf8 = t132;

    // 0x1410213ea: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4368;

    // 0x141021401: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t313;
    *(uint8_t*)0x7fff001fedb6 = t314;
    *(uint8_t*)0x7fff001fedb5 = t315;
    *(uint8_t*)0x7fff001fedb4 = t316;
    *(uint8_t*)0x7fff001fedb3 = t317;
    *(uint8_t*)0x7fff001fedb2 = t318;
    *(uint8_t*)0x7fff001fedb1 = t319;
    *(uint64_t*)0x7fff001fedb0 = v4393;

    // 0x141021410: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4418;

    // 0x141021452: and r10d, r9d
    *(bytes<0>*)<sym> = t320;

    // 0x141021455: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t321;
    *(uint8_t*)0x7fff001fee1e = t322;
    *(uint8_t*)0x7fff001fee1d = t323;
    *(uint8_t*)0x7fff001fee1c = t324;
    *(uint8_t*)0x7fff001fee1b = t325;
    *(uint8_t*)0x7fff001fee1a = t326;
    *(uint8_t*)0x7fff001fee19 = t327;
    *(uint64_t*)0x7fff001fee18 = v4522;

    // 0x14102157b: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4880;

    // 0x1410215f2: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4953;

    // 0x141021659: movzx r14d, dl
    *(bytes<0>*)<sym> = t328;
    *(bytes<0>*)<sym> = t329;

    // 0x14102167b: mov qword ptr [rax], r11
    *(uint8_t*)0x7fff001fee47 = t330;
    *(uint8_t*)0x7fff001fee46 = t331;
    *(uint8_t*)0x7fff001fee45 = t332;
    *(uint8_t*)0x7fff001fee44 = t333;
    *(uint8_t*)0x7fff001fee43 = t334;
    *(uint8_t*)0x7fff001fee42 = t335;
    *(uint8_t*)0x7fff001fee41 = t336;
    *(uint64_t*)0x7fff001fee40 = v5099;

    // 0x14102167e: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v5214;

    // 0x14102169a: mov qword ptr [rax + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t337;
    *(uint8_t*)0x7fff001fee76 = t338;
    *(uint8_t*)0x7fff001fee75 = t339;
    *(uint8_t*)0x7fff001fee74 = t340;
    *(uint8_t*)0x7fff001fee73 = t341;
    *(uint8_t*)0x7fff001fee72 = t342;
    *(uint8_t*)0x7fff001fee71 = t343;
    *(uint64_t*)0x7fff001fee70 = v5256;

    // 0x1410216d3: or r12d, r8d
    *(bytes<0>*)<sym> = t344;

    // 0x1410216d6: cmp r14, r15
    *(bytes<0>*)<sym> = v5309;

    // 0x1410216d9: adc r10d, r8d
    *(bytes<0>*)<sym> = t345;

    // 0x1410216df: cmp r14, rdi
    *(bytes<0>*)<sym> = v5309;

    // 0x1410216e2: sbb r10d, r12d
    *(bytes<0>*)<sym> = t346;

    // 0x1410216fd: mov qword ptr [rax + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t347;
    *(uint8_t*)0x7fff001fef2e = t348;
    *(uint8_t*)0x7fff001fef2d = t349;
    *(uint8_t*)0x7fff001fef2c = t350;
    *(uint8_t*)0x7fff001fef2b = t351;
    *(uint8_t*)0x7fff001fef2a = t352;
    *(uint8_t*)0x7fff001fef29 = t353;
    *(uint64_t*)0x7fff001fef28 = v5409;

    // 0x141021719: mov qword ptr [rax + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v5444;

    // 0x141021793: mov qword ptr [rax + 0x198], r10
    *(uint64_t*)0x7fff001fefd8 = v5572;

    // 0x1410217b7: mov qword ptr [rax + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t354;
    *(uint8_t*)0x7fff001fefe6 = t355;
    *(uint8_t*)0x7fff001fefe5 = t356;
    *(uint8_t*)0x7fff001fefe4 = t357;
    *(uint8_t*)0x7fff001fefe3 = t358;
    *(uint8_t*)0x7fff001fefe2 = t359;
    *(uint8_t*)0x7fff001fefe1 = t360;
    *(uint64_t*)0x7fff001fefe0 = v5621;

    // 0x14040fca8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xfc;
    *(uint64_t*)0x7fff001fee38 = 0x14040fcad;

    // 0x14040fcb5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xfc;
    *(uint64_t*)0x7fff001feff8 = 0x14040fcb9;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t361;
    *(uint8_t*)0x7fff001feff6 = t362;
    *(uint8_t*)0x7fff001feff5 = t363;
    *(uint8_t*)0x7fff001feff4 = t364;
    *(uint8_t*)0x7fff001feff3 = t365;
    *(uint8_t*)0x7fff001feff2 = t366;
    *(uint8_t*)0x7fff001feff1 = t367;
    *(uint64_t*)0x7fff001feff0 = v5806;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t368;
    *(uint8_t*)0x7fff001fefee = t369;
    *(uint8_t*)0x7fff001fefed = t370;
    *(uint8_t*)0x7fff001fefec = t371;
    *(uint8_t*)0x7fff001fefeb = t372;
    *(uint8_t*)0x7fff001fefea = t373;
    *(uint8_t*)0x7fff001fefe9 = t374;
    *(uint64_t*)0x7fff001fefe8 = v5814;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t375;
    *(uint8_t*)0x7fff001fefe6 = t376;
    *(uint8_t*)0x7fff001fefe5 = t377;
    *(uint8_t*)0x7fff001fefe4 = t378;
    *(uint8_t*)0x7fff001fefe3 = t379;
    *(uint8_t*)0x7fff001fefe2 = t380;
    *(uint8_t*)0x7fff001fefe1 = t381;
    *(uint64_t*)0x7fff001fefe0 = v5846;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t382;
    *(uint8_t*)0x7fff001fefde = t383;
    *(uint8_t*)0x7fff001fefdd = t384;
    *(uint8_t*)0x7fff001fefdc = t385;
    *(uint8_t*)0x7fff001fefdb = t386;
    *(uint8_t*)0x7fff001fefda = t387;
    *(uint8_t*)0x7fff001fefd9 = t388;
    *(uint64_t*)0x7fff001fefd8 = v5844;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;
```
