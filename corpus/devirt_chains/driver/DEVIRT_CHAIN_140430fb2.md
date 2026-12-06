# Devirtualized pseudocode — chain driver_140430fb2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140430fb2` |
| seed | `0x6925538243cacdbf` |
| insns_emulated | `3436` |
| expected_insns | `830` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259a8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 822 |
| raw mem_writes | 6126 |
| stmts after lifting | 2018 |
| constant-only writes before fold | 1179 |
| constant-only writes after fold  | 1179 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 594 |
| CSE duplicate RHS avoided | 76 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.64 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259aa
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3788)
    t2 = zext<?>(v3815)
    t3 = (v4476 * v3838)
    t4 = (v4484 ^ v4457)
    t5 = (v4488 + v4497)
    t6 = (v4531 - v4504)
    t7 = (v4523 + v4533)
    t8 = (v4649 + v4504)
    t9 = (v5041 - v5033)
   t10 = (v5051 + v5043)
   t11 = (v5061 + v5033)
   t12 = (v5278 ^ v5274)
   t13 = (v5280 * v5274)
   t14 = (v5291 >> 0x3c)
   t15 = (v5300 >> 0x20)
   t16 = (v5302 >> (zext<64>(extract<7:0>(v5293)) & 0x3f))
   t17 = (v5309 ^ v5287)
   t18 = (v5325 ^ v5323)
   t19 = (v5327 * v5323)
   t20 = (v5338 >> 0x3c)
   t21 = (v5347 >> 0x20)
   t22 = (v5349 >> (zext<64>(extract<7:0>(v5340)) & 0x3f))
   t23 = (v5316 * v5274)
   t24 = (v5356 ^ v5334)
   t25 = (v5367 * v5323)
   t26 = (v5363 ^ v5374)
   t27 = (v5387 ^ v5385)
   t28 = (v5389 * v5385)
   t29 = (v5400 >> 0x3c)
   t30 = (v5409 >> 0x20)
   t31 = (v5411 >> (zext<64>(extract<7:0>(v5402)) & 0x3f))
   t32 = (v5425 ^ v5378)
   t33 = (v5418 ^ v5396)
   t34 = (v5434 * v5385)
   t35 = (v5441 ^ v5374)
   t36 = (v5452 ^ v5445)
   t37 = (v5454 | v5427)
   t38 = (v5470 ^ v5468)
   t39 = (v5472 * v5468)
   t40 = (v5483 >> 0x3c)
   t41 = (v5492 >> 0x20)
   t42 = (v5494 >> (zext<64>(extract<7:0>(v5485)) & 0x3f))
   t43 = (v5501 ^ v5479)
   t44 = (v5508 * v5468)
   t45 = (v5515 ^ v5374)
   t46 = (v5526 ^ v5519)
   t47 = (v5528 | v5461)
   t48 = concat(0x0, ((v5568 == 1) ? 0x1 : 0x0))
   t49 = (v5585 ^ v5583)
   t50 = (v5587 * v5583)
   t51 = (v5598 >> 0x3c)
   t52 = (v5607 >> 0x20)
   t53 = (v5609 >> (zext<64>(extract<7:0>(v5600)) & 0x3f))
   t54 = (v5616 ^ v5594)
   t55 = (v5623 * v5583)
   t56 = (v5630 ^ v5374)
   t57 = (v5634 - v5226)
   t58 = (v5641 - v5252)
   t59 = (v5665 + v5657)
   t60 = -(v5762)
   t61 = (v5798 - v5762)
   t62 = (v5800 - v5781)
   t63 = (v5762 + v5820)
   t64 = -(v5820)
   t65 = (v5888 - v5886)
   t66 = (v5902 - v5886)
   t67 = (v5904 - v5898)
   t68 = (v5886 + v5935)
   t69 = -(v5935)
   t70 = zext<?>(v6073)
   t71 = zext<?>(v6081)
   t72 = zext<?>(v6096)
   t73 = zext<?>(v6099)
   t74 = zext<?>(v6107)
   t75 = (v6122 >> 0x1c)
   t76 = zext<?>(v6131)
   t77 = zext<?>(v6134)
   t78 = zext<?>(v6151)
   t79 = zext<?>(v6154)
   t80 = concat(0x0, (((~(v6188) & ~(v6192)) == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v6206)
   t82 = zext<?>(v6222)
   t83 = zext<?>(v6231)
   t84 = (v6223 << 0x1c)
   t85 = (v6253 >> 0x38)
   t86 = concat(0x0, extract<7:0>(v6255))
   t87 = concat(extract<63:8>(v6135), 0x0)
   t88 = concat(extract<63:8>(v6342), (((~(v6321) & ~(v6325)) == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v6379)
   t90 = zext<?>(v6388)
   t91 = concat(extract<63:8>(v6389), ((v6402 == 1) ? 0x1 : 0x0))
   t92 = concat(0x0, ((((~(v6188) & ~(v6192)) == 1) ? 0x1 : 0x0) & ((v6402 == 1) ? 0x1 : 0x0)))
   t93 = concat(0x0, (((((~(v6188) & ~(v6192)) == 1) ? 0x1 : 0x0) & ((v6402 == 1) ? 0x1 : 0x0)) | (((~(v6321) & ~(v6325)) == 1) ? 0x1 : 0x0)))
   t94 = concat(0x0, ((((((~(v6188) & ~(v6192)) == 1) ? 0x1 : 0x0) & ((v6402 == 1) ? 0x1 : 0x0)) | (((~(v6321) & ~(v6325)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6255)))
   t95 = concat(0x0, (extract<7:0>(v6255) - ((((((~(v6188) & ~(v6192)) == 1) ? 0x1 : 0x0) & ((v6402 == 1) ? 0x1 : 0x0)) | (((~(v6321) & ~(v6325)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6255))))
   t96 = (v6452 & v6246)
   t97 = zext<?>(v6462)
   t98 = (v6463 << 0x38)
   t99 = (v6454 | v6465)
  t100 = (v6530 - v6472)
  t101 = (v6472 - v6552)
  t102 = (v6568 - v6552)
  t103 = (v6570 - v6564)
  t104 = (v6552 + v6590)
  t105 = -(v6590)
  t106 = -(v6759)
  t107 = (v5878 - v6759)
  t108 = (v6775 - v6771)
  t109 = (v6759 + v6795)
  t110 = -(v6795)
  t111 = (v7159 * v7157)
  t112 = (v7165 >> 0x20)
  t113 = (v7174 >> 0x3c)
  t114 = (v7167 >> (zext<64>(extract<7:0>(v7176)) & 0x3f))
  t115 = (v7183 ^ v7161)
  t116 = (v7192 * v7157)
  t117 = (v7199 ^ v7153)
  t118 = (v7155 << 0x30)
  t119 = (v7210 | v7049)
  t120 = (v7224 * v7203)
  t121 = -(v7226)
  t122 = (v7242 * v7203)
  t123 = (v7248 ^ v7153)
  t124 = (v7250 ^ v7244)
  t125 = (v7264 * v7203)
  t126 = (v7270 - v7266)
  t127 = extract<63:56>(v2048)
  t128 = extract<55:48>(v2048)
  t129 = extract<47:40>(v2048)
  t130 = extract<39:32>(v2048)
  t131 = extract<31:24>(v2048)
  t132 = extract<23:16>(v2048)
  t133 = extract<15:8>(v2048)
  t134 = extract<63:56>(v2050)
  t135 = extract<55:48>(v2050)
  t136 = extract<47:40>(v2050)
  t137 = extract<39:32>(v2050)
  t138 = extract<31:24>(v2050)
  t139 = extract<23:16>(v2050)
  t140 = extract<15:8>(v2050)
  t141 = extract<63:56>(v2054)
  t142 = extract<55:48>(v2054)
  t143 = extract<47:40>(v2054)
  t144 = extract<39:32>(v2054)
  t145 = extract<31:24>(v2054)
  t146 = extract<23:16>(v2054)
  t147 = extract<15:8>(v2054)
  t148 = extract<63:56>(v2058)
  t149 = extract<55:48>(v2058)
  t150 = extract<47:40>(v2058)
  t151 = extract<39:32>(v2058)
  t152 = extract<31:24>(v2058)
  t153 = extract<23:16>(v2058)
  t154 = extract<15:8>(v2058)
  t155 = extract<63:56>(v2056)
  t156 = extract<55:48>(v2056)
  t157 = extract<47:40>(v2056)
  t158 = extract<39:32>(v2056)
  t159 = extract<31:24>(v2056)
  t160 = extract<23:16>(v2056)
  t161 = extract<15:8>(v2056)
  t162 = extract<63:56>(v2051)
  t163 = extract<55:48>(v2051)
  t164 = extract<47:40>(v2051)
  t165 = extract<39:32>(v2051)
  t166 = extract<31:24>(v2051)
  t167 = extract<23:16>(v2051)
  t168 = extract<15:8>(v2051)
  t169 = extract<63:56>(v2053)
  t170 = extract<55:48>(v2053)
  t171 = extract<47:40>(v2053)
  t172 = extract<39:32>(v2053)
  t173 = extract<31:24>(v2053)
  t174 = extract<23:16>(v2053)
  t175 = extract<15:8>(v2053)
  t176 = extract<63:56>(v2055)
  t177 = extract<55:48>(v2055)
  t178 = extract<47:40>(v2055)
  t179 = extract<39:32>(v2055)
  t180 = extract<31:24>(v2055)
  t181 = extract<23:16>(v2055)
  t182 = extract<15:8>(v2055)
  t183 = extract<63:56>(v2057)
  t184 = extract<55:48>(v2057)
  t185 = extract<47:40>(v2057)
  t186 = extract<39:32>(v2057)
  t187 = extract<31:24>(v2057)
  t188 = extract<23:16>(v2057)
  t189 = extract<15:8>(v2057)
  t190 = extract<63:56>(v2403)
  t191 = extract<55:48>(v2403)
  t192 = extract<47:40>(v2403)
  t193 = extract<39:32>(v2403)
  t194 = extract<31:24>(v2403)
  t195 = extract<23:16>(v2403)
  t196 = extract<15:8>(v2403)
  t197 = extract<63:56>(v2059)
  t198 = extract<55:48>(v2059)
  t199 = extract<47:40>(v2059)
  t200 = extract<39:32>(v2059)
  t201 = extract<31:24>(v2059)
  t202 = extract<23:16>(v2059)
  t203 = extract<15:8>(v2059)
  t204 = extract<63:56>(v2049)
  t205 = extract<55:48>(v2049)
  t206 = extract<47:40>(v2049)
  t207 = extract<39:32>(v2049)
  t208 = extract<31:24>(v2049)
  t209 = extract<23:16>(v2049)
  t210 = extract<15:8>(v2049)
  t211 = extract<63:56>(v3708)
  t212 = extract<55:48>(v3708)
  t213 = extract<47:40>(v3708)
  t214 = extract<39:32>(v3708)
  t215 = extract<31:24>(v3708)
  t216 = extract<23:16>(v3708)
  t217 = extract<15:8>(v3708)
  t218 = extract<63:56>(v3721)
  t219 = extract<55:48>(v3721)
  t220 = extract<47:40>(v3721)
  t221 = extract<39:32>(v3721)
  t222 = extract<31:24>(v3721)
  t223 = extract<23:16>(v3721)
  t224 = extract<15:8>(v3721)
  t225 = extract<63:56>(v3734)
  t226 = extract<55:48>(v3734)
  t227 = extract<47:40>(v3734)
  t228 = extract<39:32>(v3734)
  t229 = extract<31:24>(v3734)
  t230 = extract<23:16>(v3734)
  t231 = extract<15:8>(v3734)
  t232 = extract<63:56>(v3747)
  t233 = extract<55:48>(v3747)
  t234 = extract<47:40>(v3747)
  t235 = extract<39:32>(v3747)
  t236 = extract<31:24>(v3747)
  t237 = extract<23:16>(v3747)
  t238 = extract<15:8>(v3747)
  t239 = extract<63:56>(v3762)
  t240 = extract<55:48>(v3762)
  t241 = extract<47:40>(v3762)
  t242 = extract<39:32>(v3762)
  t243 = extract<31:24>(v3762)
  t244 = extract<23:16>(v3762)
  t245 = extract<15:8>(v3762)
  t246 = extract<63:56>(v3775)
  t247 = extract<55:48>(v3775)
  t248 = extract<47:40>(v3775)
  t249 = extract<39:32>(v3775)
  t250 = extract<31:24>(v3775)
  t251 = extract<23:16>(v3775)
  t252 = extract<15:8>(v3775)
  t253 = extract<31:0>(v2057)
  t254 = extract<63:56>(v3789)
  t255 = extract<55:48>(v3789)
  t256 = extract<47:40>(v3789)
  t257 = extract<39:32>(v3789)
  t258 = extract<63:56>(v3802)
  t259 = extract<55:48>(v3802)
  t260 = extract<47:40>(v3802)
  t261 = extract<39:32>(v3802)
  t262 = extract<31:24>(v3802)
  t263 = extract<23:16>(v3802)
  t264 = extract<15:8>(v3802)
  t265 = extract<31:0>(v2059)
  t266 = extract<63:56>(v3825)
  t267 = extract<55:48>(v3825)
  t268 = extract<47:40>(v3825)
  t269 = extract<39:32>(v3825)
  t270 = extract<31:24>(v3825)
  t271 = extract<23:16>(v3825)
  t272 = extract<15:8>(v3825)
  t273 = extract<63:56>(v3838)
  t274 = extract<55:48>(v3838)
  t275 = extract<47:40>(v3838)
  t276 = extract<39:32>(v3838)
  t277 = extract<31:24>(v3838)
  t278 = extract<23:16>(v3838)
  t279 = extract<15:8>(v3838)
  t280 = extract<63:56>(v5077)
  t281 = extract<55:48>(v5077)
  t282 = extract<47:40>(v5077)
  t283 = extract<39:32>(v5077)
  t284 = extract<31:24>(v5077)
  t285 = extract<23:16>(v5077)
  t286 = extract<15:8>(v5077)
  t287 = extract<63:56>(v5848)
  t288 = extract<55:48>(v5848)
  t289 = extract<47:40>(v5848)
  t290 = extract<39:32>(v5848)
  t291 = extract<31:24>(v5848)
  t292 = extract<23:16>(v5848)
  t293 = extract<15:8>(v5848)
  t294 = extract<31:0>(v6071)
  t295 = (v6096 & 0xfffffff)
  t296 = (v6081 & 0xfffffff)
  t297 = extract<31:0>(v6124)
  t298 = (v6131 & 0xfffffff)
  t299 = -(v6107)
  t300 = (v6151 & 0xfffffff)
  t301 = -(extract<31:0>(v6194))
  t302 = (0xfffffff & v6222)
  t303 = (v6231 - v6206)
  t304 = extract<63:56>(v6342)
  t305 = extract<55:48>(v6342)
  t306 = extract<47:40>(v6342)
  t307 = extract<39:32>(v6342)
  t308 = extract<31:24>(v6342)
  t309 = extract<23:16>(v6342)
  t310 = extract<15:8>(v6342)
  t311 = extract<63:56>(v5974)
  t312 = extract<55:48>(v5974)
  t313 = extract<47:40>(v5974)
  t314 = extract<39:32>(v5974)
  t315 = extract<31:24>(v5974)
  t316 = extract<23:16>(v5974)
  t317 = extract<15:8>(v5974)
  t318 = (v6154 + extract<31:0>(v6194))
  t319 = -(v6379)
  t320 = (v6388 & 0xfffffff)
  t321 = (extract<7:0>(v6255) - ((((((~(v6188) & ~(v6192)) == 1) ? 0x1 : 0x0) & ((v6402 == 1) ? 0x1 : 0x0)) | (((~(v6321) & ~(v6325)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6255)))
  t322 = zext<?>(v6461)
  t323 = extract<63:56>(v6618)
  t324 = extract<55:48>(v6618)
  t325 = extract<47:40>(v6618)
  t326 = extract<39:32>(v6618)
  t327 = extract<31:24>(v6618)
  t328 = extract<23:16>(v6618)
  t329 = extract<15:8>(v6618)
  t330 = extract<63:56>(v6694)
  t331 = extract<55:48>(v6694)
  t332 = extract<47:40>(v6694)
  t333 = extract<39:32>(v6694)
  t334 = extract<31:24>(v6694)
  t335 = extract<23:16>(v6694)
  t336 = extract<15:8>(v6694)
  t337 = extract<63:56>(v6544)
  t338 = extract<55:48>(v6544)
  t339 = extract<47:40>(v6544)
  t340 = extract<39:32>(v6544)
  t341 = extract<31:24>(v6544)
  t342 = extract<23:16>(v6544)
  t343 = extract<15:8>(v6544)
  t344 = extract<63:56>(v6823)
  t345 = extract<55:48>(v6823)
  t346 = extract<47:40>(v6823)
  t347 = extract<39:32>(v6823)
  t348 = extract<31:24>(v6823)
  t349 = extract<23:16>(v6823)
  t350 = extract<15:8>(v6823)
  t351 = extract<63:56>(v7031)
  t352 = extract<55:48>(v7031)
  t353 = extract<47:40>(v7031)
  t354 = extract<39:32>(v7031)
  t355 = extract<31:24>(v7031)
  t356 = extract<23:16>(v7031)
  t357 = extract<15:8>(v7031)
  t358 = extract<63:56>(v7071)
  t359 = extract<55:48>(v7071)
  t360 = extract<47:40>(v7071)
  t361 = extract<39:32>(v7071)
  t362 = extract<31:24>(v7071)
  t363 = extract<23:16>(v7071)
  t364 = extract<15:8>(v7071)
  t365 = extract<63:56>(v7069)
  t366 = extract<55:48>(v7069)
  t367 = extract<47:40>(v7069)
  t368 = extract<31:24>(v7069)
  t369 = extract<23:16>(v7069)
  t370 = extract<15:8>(v7069)
  t371 = extract<7:0>(v7217)
  t372 = (0x2 * extract<7:0>(v7217))
  t373 = (0x3 * extract<7:0>(v7217))
  t374 = (0x4 * extract<7:0>(v7217))
  t375 = (0x5 * extract<7:0>(v7217))
  t376 = (0x6 * extract<7:0>(v7217))
  t377 = (0x7 * extract<7:0>(v7217))
  t378 = (0x8 * extract<7:0>(v7217))
  t379 = (0x9 * extract<7:0>(v7217))
  t380 = (0xa * extract<7:0>(v7217))
  t381 = (0xb * extract<7:0>(v7217))
  t382 = (0xc * extract<7:0>(v7217))
  t383 = (0xd * extract<7:0>(v7217))
  t384 = (0xe * extract<7:0>(v7217))
  t385 = (0xf * extract<7:0>(v7217))
  t386 = (0x10 * extract<7:0>(v7217))
  t387 = (0x11 * extract<7:0>(v7217))
  t388 = (0x12 * extract<7:0>(v7217))
  t389 = (0x13 * extract<7:0>(v7217))
  t390 = (0x14 * extract<7:0>(v7217))
  t391 = (0x15 * extract<7:0>(v7217))
  t392 = (0x16 * extract<7:0>(v7217))
  t393 = (0x17 * extract<7:0>(v7217))
  t394 = (0x18 * extract<7:0>(v7217))
  t395 = (0x19 * extract<7:0>(v7217))
  t396 = (0x1a * extract<7:0>(v7217))
  t397 = (0x1b * extract<7:0>(v7217))
  t398 = (0x1c * extract<7:0>(v7217))
  t399 = (0x1d * extract<7:0>(v7217))
  t400 = (0x1e * extract<7:0>(v7217))
  t401 = (0x1f * extract<7:0>(v7217))
  t402 = (0x20 * extract<7:0>(v7217))
  t403 = (0x21 * extract<7:0>(v7217))
  t404 = (0x22 * extract<7:0>(v7217))
  t405 = (0x23 * extract<7:0>(v7217))
  t406 = (0x24 * extract<7:0>(v7217))
  t407 = (0x25 * extract<7:0>(v7217))
  t408 = (0x26 * extract<7:0>(v7217))
  t409 = (0x27 * extract<7:0>(v7217))
  t410 = (0x28 * extract<7:0>(v7217))
  t411 = (0x29 * extract<7:0>(v7217))
  t412 = (0x2a * extract<7:0>(v7217))
  t413 = (0x2b * extract<7:0>(v7217))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412e9277: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140aa9af9: mov rbp, rsp
    rbp = v2770;

    // 0x140aa9b03: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140aa9b0f: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x140aa9b17: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140aa9b50: mov r8, r14
    r8 = v2805;

    // 0x140aa9b53: xor r8, rdi
    r8 = v2846;

    // 0x140aa9b5a: mov rcx, r8
    rcx = v2857;

    // 0x140aa9b61: mov rdx, r8
    rdx = v2857;

    // 0x140aa9b75: mov r10, r14
    r10 = v2805;

    // 0x140aa9b78: xor r10, r9
    r10 = v2886;

    // 0x140aa9b7f: mov rcx, r10
    rcx = v2897;

    // 0x140aa9b86: mov rax, r10
    rax = v2897;

    // 0x140aa9ba1: mov r9, rax
    r9 = v2944;

    // 0x140aa9bc2: mov rdi, r14
    rdi = v2805;

    // 0x140aa9bc5: xor rdi, rdx
    rdi = v2977;

    // 0x140aa9bcc: mov rcx, rdi
    rcx = v2988;

    // 0x140aa9bd3: mov r8, rdi
    r8 = v2988;

    // 0x140aa9be7: mov r10, r9
    r10 = v2955;

    // 0x140aa9c01: or rcx, rax
    rcx = v2959;

    // 0x140aa9c11: mov r8, r14
    r8 = v2805;

    // 0x140aa9c14: xor r8, rdi
    r8 = v3077;

    // 0x140aa9c1b: mov rcx, r8
    rcx = v3088;

    // 0x140aa9c22: mov r9, r8
    r9 = v3088;

    // 0x140aa9c58: imul rsi, rax
    rsi = v2838;

    // 0x140aa9cb5: mov rax, rdx
    rax = v3288;

    // 0x140aa9cc6: mov r8, r14
    r8 = v2805;

    // 0x140aa9cc9: xor r8, rdi
    r8 = v3303;

    // 0x140aa9cd0: mov rcx, r8
    rcx = v3314;

    // 0x140aa9cd7: mov rdx, r8
    rdx = v3314;

    // 0x140aa9ceb: mov r10, r14
    r10 = v2805;

    // 0x140aa9cee: xor r10, r9
    r10 = v3343;

    // 0x140aa9cf5: mov rcx, r10
    rcx = v3354;

    // 0x140aa9cfc: mov rbx, r10
    rbx = v3354;

    // 0x140aa9d32: mov rdi, r14
    rdi = v2805;

    // 0x140aa9d35: mov r8, r14
    r8 = v2805;

    // 0x140aa9d38: xor r8, rdx
    r8 = v3433;

    // 0x140aa9d3f: mov rcx, r8
    rcx = v3446;

    // 0x140aa9d46: mov r9, r8
    r9 = v3446;

    // 0x140aa9d71: mov r8, rdi
    r8 = v3435;

    // 0x140aa9d78: xor r8, rdx
    r8 = v3502;

    // 0x140aa9d7f: mov rcx, r8
    rcx = v3524;

    // 0x140aa9d86: mov r9, r8
    r9 = v3524;

    // 0x140aa9da7: mov rdx, rax
    rdx = v3290;

    // 0x140aa9daa: or rdx, r11
    rdx = v3228;

    // 0x140aa9db4: mov r8, r15
    r8 = v2818;

    // 0x140aa9dd5: mov r15, rdi
    r15 = v3435;

    // 0x140aa9dd8: xor r15, r14
    r15 = v3629;

    // 0x140aa9ddf: mov rcx, r15
    rcx = v3640;

    // 0x140aa9de6: mov rax, r12
    rax = v2673;

    // 0x140aa9de9: mov r12, r15
    r12 = v3640;

    // 0x140aa9e10: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x140aa9e1b: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x140aa9e23: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x140aa9e2e: mov r8, qword ptr [rax + 0x88]
    r8 = v2058;

    // 0x140aa9e3c: mov rbx, qword ptr [rax + 0xc0]
    rbx = v2390;

    // 0x140aa9e43: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x140aa9e51: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x140aa9e5c: mov ecx, dword ptr [rax + 0x120]
    rcx = t1;

    // 0x140aa9e69: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x140aa9e74: mov ecx, dword ptr [rax + 0x158]
    rcx = t2;

    // 0x140aa9e7d: mov r14, qword ptr [rax + 0x170]
    r14 = v2049;

    // 0x140aa9e8b: mov r14, qword ptr [rax + 0x100]
    r14 = v2055;

    // 0x140aa9e9d: mov r15, qword ptr [rax]
    r15 = v2710;

    // 0x140aa9ec9: mov r12, r13
    r12 = v2807;

    // 0x140aa9edc: mov r13, qword ptr [rbp - 8]
    r13 = v3159;

    // 0x140aa9ee0: imul r11, r13
    r11 = v3909;

    // 0x140aa9eeb: mov rsi, rcx
    rsi = v3923;

    // 0x140aa9eee: mov rax, rbx
    rax = v3760;

    // 0x140aa9ef4: mov rbx, rsi
    rbx = v3929;

    // 0x140aa9f14: add r10, r14
    r10 = v3973;

    // 0x140aa9f56: imul rbx, r13
    rbx = v4036;

    // 0x140aa9f77: add r10, r11
    r10 = v4086;

    // 0x140aa9f8f: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2792;

    // 0x140aa9f93: mov rdx, rbx
    rdx = v4117;

    // 0x140aa9fb6: mov r11, qword ptr [rbp - 0x10]
    r11 = v3228;

    // 0x140aa9fc2: mov r14, rcx
    r14 = v3923;

    // 0x140aa9fe6: mov ecx, dword ptr [rbp - 0x38]
    rcx = t2;

    // 0x140aaa023: mov r8, rdi
    r8 = v4274;

    // 0x140aaa044: mov rsi, rax
    rsi = v3927;

    // 0x140aaa047: mov rax, rbx
    rax = v4117;

    // 0x140aaa070: mov r13, qword ptr [rbp - 0x18]
    r13 = v3258;

    // 0x140aaa074: imul rdx, r13
    rdx = v4339;

    // 0x140aaa09c: add r14, rax
    r14 = v4415;

    // 0x140aaa0d7: imul r10, qword ptr [rbp - 0x78]
    r10 = t3;

    // 0x140aaa0dc: xor r10, rcx
    r10 = t4;

    // 0x140aaa0ec: add r10, rax
    r10 = t5;

    // 0x140aaa109: mov rax, rsi
    rax = v4309;

    // 0x140aaa10c: sub rax, r10
    rax = t6;

    // 0x140aaa10f: add r9, rax
    r9 = t7;

    // 0x140aaa112: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3435;

    // 0x140aaa116: mov rsi, rdi
    rsi = v4549;

    // 0x140aaa127: mov rax, rsi
    rax = v4553;

    // 0x140aaa12d: mov rcx, rax
    rcx = v4564;

    // 0x140aaa142: mov rdx, rdi
    rdx = v4549;

    // 0x140aaa15c: mov r12, rax
    r12 = v4613;

    // 0x140aaa15f: mov rdi, rdx
    rdi = v4614;

    // 0x140aaa164: add r15, r8
    r15 = v3862;

    // 0x140aaa16b: imul r9, r13
    r9 = v4541;

    // 0x140aaa16f: add r12, rcx
    r12 = v4569;

    // 0x140aaa1a1: mov rdx, r12
    rdx = v4653;

    // 0x140aaa1ae: mov rcx, r12
    rcx = v4653;

    // 0x140aaa1df: mov rax, r12
    rax = v4653;

    // 0x140aaa23d: add r9, r10
    r9 = t8;

    // 0x140aaa240: mov rax, rcx
    rax = v5015;

    // 0x140aaa243: sub rax, r9
    rax = t9;

    // 0x140aaa250: add rcx, rax
    rcx = t10;

    // 0x140aaa25d: add rax, r9
    rax = t11;

    // 0x140aaa260: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3228;

    // 0x140aaa268: add rax, rcx
    rax = v5063;

    // 0x140aaa279: mov r13, qword ptr [rbp - 0x70]
    r13 = v3897;

    // 0x140aaa280: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3258;

    // 0x140aaa286: mov rdi, rax
    rdi = v5104;

    // 0x140aaa28d: mov r9, qword ptr [rbp - 8]
    r9 = v3159;

    // 0x140aaa2a2: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3435;

    // 0x140aaa2a6: xor rdx, rax
    rdx = v5144;

    // 0x140aaa2ad: mov rcx, rdx
    rcx = v5155;

    // 0x140aaa2b4: mov rsi, rdx
    rsi = v5155;

    // 0x140aaa2d3: mov r15, qword ptr [rbp - 0x30]
    r15 = v4274;

    // 0x140aaa2d7: sub r8, r15
    r8 = v5202;

    // 0x140aaa2e1: imul r8, rdi
    r8 = v5214;

    // 0x140aaa2e5: add r15, r8
    r15 = v5222;

    // 0x140aaa2f8: imul rdi, r9
    rdi = v5244;

    // 0x140aaa316: mov r14, qword ptr [rbp - 0x90]
    r14 = v3734;

    // 0x140aaa31d: mov rax, r14
    rax = v5276;

    // 0x140aaa320: xor rax, rsi
    rax = t12;

    // 0x140aaa323: imul rax, rsi
    rax = t13;

    // 0x140aaa327: mov rcx, rax
    rcx = v5287;

    // 0x140aaa32a: shr rcx, 0x3c
    rcx = t14;

    // 0x140aaa32e: mov rdx, rax
    rdx = v5287;

    // 0x140aaa331: shr rdx, 0x20
    rdx = t15;

    // 0x140aaa335: shr rdx, cl
    rdx = t16;

    // 0x140aaa338: xor rdx, rax
    rdx = t17;

    // 0x140aaa345: mov r11, r14
    r11 = v5276;

    // 0x140aaa348: xor r11, r10
    r11 = t18;

    // 0x140aaa34b: imul r11, r10
    r11 = t19;

    // 0x140aaa34f: mov rcx, r11
    rcx = v5334;

    // 0x140aaa352: shr rcx, 0x3c
    rcx = t20;

    // 0x140aaa356: mov rax, r11
    rax = v5334;

    // 0x140aaa359: shr rax, 0x20
    rax = t21;

    // 0x140aaa35d: shr rax, cl
    rax = t22;

    // 0x140aaa360: imul rdx, rsi
    rdx = t23;

    // 0x140aaa364: xor rax, r11
    rax = t24;

    // 0x140aaa367: imul rax, r10
    rax = t25;

    // 0x140aaa36b: xor rdx, rax
    rdx = t26;

    // 0x140aaa378: mov r10, r14
    r10 = v5276;

    // 0x140aaa37b: xor r10, rsi
    r10 = t27;

    // 0x140aaa37e: imul r10, rsi
    r10 = t28;

    // 0x140aaa382: mov rcx, r10
    rcx = v5396;

    // 0x140aaa385: shr rcx, 0x3c
    rcx = t29;

    // 0x140aaa389: mov r11, r10
    r11 = v5396;

    // 0x140aaa38c: shr r11, 0x20
    r11 = t30;

    // 0x140aaa390: shr r11, cl
    r11 = t31;

    // 0x140aaa39d: xor rcx, rdx
    rcx = t32;

    // 0x140aaa3a0: xor r11, r10
    r11 = t33;

    // 0x140aaa3a3: imul r11, rsi
    r11 = t34;

    // 0x140aaa3a7: xor r11, rax
    r11 = t35;

    // 0x140aaa3b4: xor rdx, r11
    rdx = t36;

    // 0x140aaa3b7: or rdx, rcx
    rdx = t37;

    // 0x140aaa3c4: mov r10, r14
    r10 = v5276;

    // 0x140aaa3c7: xor r10, rsi
    r10 = t38;

    // 0x140aaa3ca: imul r10, rsi
    r10 = t39;

    // 0x140aaa3ce: mov rcx, r10
    rcx = v5479;

    // 0x140aaa3d1: shr rcx, 0x3c
    rcx = t40;

    // 0x140aaa3d5: mov r11, r10
    r11 = v5479;

    // 0x140aaa3d8: shr r11, 0x20
    r11 = t41;

    // 0x140aaa3dc: shr r11, cl
    r11 = t42;

    // 0x140aaa3df: xor r11, r10
    r11 = t43;

    // 0x140aaa3e2: imul r11, rsi
    r11 = t44;

    // 0x140aaa3e6: xor r11, rax
    r11 = t45;

    // 0x140aaa3f3: xor rcx, r11
    rcx = t46;

    // 0x140aaa401: mov rsi, rbx
    rsi = v5071;

    // 0x140aaa40f: or rcx, rdx
    rcx = t47;

    // 0x140aaa417: sete cl
    rcx = t48;

    // 0x140aaa41c: mov rbx, rcx
    rbx = v5574;

    // 0x140aaa429: mov rsi, r14
    rsi = v5276;

    // 0x140aaa42c: xor rsi, rdx
    rsi = t49;

    // 0x140aaa42f: imul rsi, rdx
    rsi = t50;

    // 0x140aaa433: mov rcx, rsi
    rcx = v5594;

    // 0x140aaa436: shr rcx, 0x3c
    rcx = t51;

    // 0x140aaa43a: mov r10, rsi
    r10 = v5594;

    // 0x140aaa43d: shr r10, 0x20
    r10 = t52;

    // 0x140aaa441: shr r10, cl
    r10 = t53;

    // 0x140aaa444: xor r10, rsi
    r10 = t54;

    // 0x140aaa447: imul r10, rdx
    r10 = t55;

    // 0x140aaa44b: xor r10, rax
    r10 = t56;

    // 0x140aaa44e: sub r10, r15
    r10 = t57;

    // 0x140aaa451: sub r10, rdi
    r10 = t58;

    // 0x140aaa454: sub r10, r9
    r10 = v5649;

    // 0x140aaa461: add rax, r10
    rax = t59;

    // 0x140aaa46b: add r8, r9
    r8 = v5683;

    // 0x140aaa47b: mov rsi, rcx
    rsi = v5701;

    // 0x140aaa487: mov r11, qword ptr [rbp - 0x98]
    r11 = v3995;

    // 0x140aaa48e: mov rdx, r11
    rdx = v5728;

    // 0x140aaa498: add rsi, rax
    rsi = v5709;

    // 0x140aaa4a2: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3708;

    // 0x140aaa4a9: sub rdx, rcx
    rdx = t60;

    // 0x140aaa4ac: mov rax, qword ptr [rbp - 8]
    rax = v5126;

    // 0x140aaa4b4: imul rdx, rax
    rdx = v5764;

    // 0x140aaa4b8: mov rsi, rax
    rsi = v5774;

    // 0x140aaa4bf: mov rax, qword ptr [rbp - 0x58]
    rax = v3775;

    // 0x140aaa4c3: sub rax, rcx
    rax = t61;

    // 0x140aaa4c6: sub rax, rdx
    rax = t62;

    // 0x140aaa4cd: add rax, rdx
    rax = v5781;

    // 0x140aaa4d0: add rcx, rax
    rcx = t63;

    // 0x140aaa4d3: neg rax
    rax = t64;

    // 0x140aaa4da: add rax, rcx
    rax = v5828;

    // 0x140aaa4fb: mov rax, qword ptr [rbp - 0x48]
    rax = v3721;

    // 0x140aaa4ff: mov rcx, r14
    rcx = v5276;

    // 0x140aaa502: sub rcx, rax
    rcx = t65;

    // 0x140aaa505: imul rcx, rsi
    rcx = v5890;

    // 0x140aaa509: mov r8, r15
    r8 = v5878;

    // 0x140aaa50c: sub r8, rax
    r8 = t66;

    // 0x140aaa50f: sub r8, rcx
    r8 = t67;

    // 0x140aaa51a: add r8, rcx
    r8 = v5898;

    // 0x140aaa51d: add rax, r8
    rax = t68;

    // 0x140aaa520: neg r8
    r8 = t69;

    // 0x140aaa52b: add r8, rax
    r8 = v5943;

    // 0x140aaa52e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3747;

    // 0x140aaa535: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3864;

    // 0x140aaa53c: sub rcx, rdx
    rcx = v5982;

    // 0x140aaa53f: or r12, qword ptr [rbp - 0x80]
    r12 = v3288;

    // 0x140aaa547: mov rax, qword ptr [rbp - 0xd0]
    rax = v3137;

    // 0x140aaa54e: or rax, qword ptr [rbp - 0xd8]
    rax = v2959;

    // 0x140aaa563: or r13, r12
    r13 = v5994;

    // 0x140aaa566: or r13, rbx
    r13 = v5581;

    // 0x140aaa56d: add r13, rdx
    r13 = v5984;

    // 0x140aaa573: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3802;

    // 0x140aaa577: or eax, edx
    rax = t70;

    // 0x140aaa579: lea ebx, [r11 + rdx]
    rbx = t71;

    // 0x140aaa57d: mov edi, ebx
    rdi = t71;

    // 0x140aaa586: mov ecx, edx
    rcx = t72;

    // 0x140aaa588: and ecx, esi
    rcx = t73;

    // 0x140aaa58a: and edi, esi
    rdi = t74;

    // 0x140aaa58e: mov rax, rdx
    rax = v6071;

    // 0x140aaa591: shr rax, 0x1c
    rax = t75;

    // 0x140aaa595: mov r14d, eax
    r14 = t76;

    // 0x140aaa598: and r14d, esi
    r14 = t77;

    // 0x140aaa59b: mov r10, r11
    r10 = v5728;

    // 0x140aaa5a2: lea r9d, [r10 + rax]
    r9 = t78;

    // 0x140aaa5a6: or eax, r10d
    rax = t79;

    // 0x140aaa5b4: seta cl
    rcx = t80;

    // 0x140aaa5b7: add r9d, edx
    r9 = t78;

    // 0x140aaa5ba: mov edi, r9d
    rdi = t78;

    // 0x140aaa5bd: and edi, esi
    rdi = t81;

    // 0x140aaa5c2: sub r9d, ecx
    r9 = t82;

    // 0x140aaa5c5: and esi, r9d
    rsi = t83;

    // 0x140aaa5c8: shl r9, 0x1c
    r9 = t84;

    // 0x140aaa5cc: or rbx, r9
    rbx = v6239;

    // 0x140aaa5cf: mov r12, qword ptr [rbp - 0x68]
    r12 = v3802;

    // 0x140aaa5d3: shr r12, 0x38
    r12 = t85;

    // 0x140aaa5de: or r9b, r12b
    r9 = t86;

    // 0x140aaa5e4: seta r14b
    r14 = t87;

    // 0x140aaa5fe: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3653;

    // 0x140aaa605: mov r14, qword ptr [rbp - 0x88]
    r14 = v5743;

    // 0x140aaa60f: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5848;

    // 0x140aaa622: seta sil
    rsi = t88;

    // 0x140aaa626: add eax, ecx
    rax = t89;

    // 0x140aaa628: neg eax
    rax = t90;

    // 0x140aaa62f: sete al
    rax = t91;

    // 0x140aaa632: add r11b, r12b
    r11 = t86;

    // 0x140aaa635: add r11b, dl
    r11 = t86;

    // 0x140aaa638: and cl, al
    rcx = t92;

    // 0x140aaa63a: or cl, sil
    rcx = t93;

    // 0x140aaa63d: add cl, r9b
    rcx = t94;

    // 0x140aaa640: sub r11b, cl
    r11 = t95;

    // 0x140aaa64d: and r8, rbx
    r8 = t96;

    // 0x140aaa650: movzx eax, r11b
    rax = t97;

    // 0x140aaa654: shl rax, 0x38
    rax = t98;

    // 0x140aaa658: or r8, rax
    r8 = t99;

    // 0x140aaa661: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3288;

    // 0x140aaa667: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6030;

    // 0x140aaa671: mov r10, qword ptr [rbp - 0x30]
    r10 = v5581;

    // 0x140aaa675: mov rax, r10
    rax = v6508;

    // 0x140aaa678: mov r11, qword ptr [rbp - 0x40]
    r11 = v5557;

    // 0x140aaa67c: or rax, r11
    rax = v6512;

    // 0x140aaa683: or rdx, rax
    rdx = v6514;

    // 0x140aaa686: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3802;

    // 0x140aaa68a: sub rsi, r8
    rsi = t100;

    // 0x140aaa691: add rsi, r8
    rsi = v6472;

    // 0x140aaa694: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3762;

    // 0x140aaa69b: sub r8, rdx
    r8 = t101;

    // 0x140aaa69e: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5774;

    // 0x140aaa6a2: imul r8, rbx
    r8 = v6554;

    // 0x140aaa6a6: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3789;

    // 0x140aaa6ad: sub r9, rdx
    r9 = t102;

    // 0x140aaa6b0: sub r9, r8
    r9 = t103;

    // 0x140aaa6b7: add r9, r8
    r9 = v6564;

    // 0x140aaa6ba: add rdx, r9
    rdx = t104;

    // 0x140aaa6bd: neg r9
    r9 = t105;

    // 0x140aaa6c4: add r9, rdx
    r9 = v6598;

    // 0x140aaa6d1: or rcx, r10
    rcx = v6508;

    // 0x140aaa6d4: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3198;

    // 0x140aaa6db: or rdx, rcx
    rdx = v6651;

    // 0x140aaa6de: mov r9, qword ptr [rbp - 8]
    r9 = v5126;

    // 0x140aaa6e2: mov r12, qword ptr [rbp - 0x48]
    r12 = v5994;

    // 0x140aaa6e6: or r12, r9
    r12 = v6660;

    // 0x140aaa6e9: or r12, rcx
    r12 = v6664;

    // 0x140aaa6ec: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3838;

    // 0x140aaa6f0: mov r8, qword ptr [rbp - 0x60]
    r8 = v3435;

    // 0x140aaa6f4: sub rcx, r8
    rcx = v6678;

    // 0x140aaa6f7: imul r12, rcx
    r12 = v6682;

    // 0x140aaa6fb: add r12, r8
    r12 = v6690;

    // 0x140aaa6fe: mov rcx, r8
    rcx = v6680;

    // 0x140aaa701: mov r8, qword ptr [rbp - 0x38]
    r8 = v5015;

    // 0x140aaa708: imul rcx, rdx
    rcx = v6706;

    // 0x140aaa724: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3825;

    // 0x140aaa72b: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4104;

    // 0x140aaa732: sub rdx, rcx
    rdx = t106;

    // 0x140aaa735: imul rdx, rbx
    rdx = v6763;

    // 0x140aaa739: sub r15, rcx
    r15 = t107;

    // 0x140aaa73c: sub r15, rdx
    r15 = t108;

    // 0x140aaa743: add r15, rdx
    r15 = v6771;

    // 0x140aaa746: add rcx, r15
    rcx = t109;

    // 0x140aaa749: neg r15
    r15 = t110;

    // 0x140aaa750: add r15, rcx
    r15 = v6803;

    // 0x140aaa75a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3897;

    // 0x140aaa77a: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4309;

    // 0x140aaa799: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5104;

    // 0x140aaa79d: imul rcx, rsi
    rcx = v6897;

    // 0x140aaa7ab: imul rsi, rdx
    rsi = v6905;

    // 0x140aaa7bc: imul rdx, r9
    rdx = v6913;

    // 0x140aaa7c3: mov r9, rsi
    r9 = v6925;

    // 0x140aaa7dd: add rcx, rsi
    rcx = v6957;

    // 0x140aaa7f0: mov r12, rdi
    r12 = v6327;

    // 0x140aaa7fa: pop rbp
    rbp = v2057;

    // 0x14045777f: mov rsp, r12
    rsp = v6991;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6342;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5974;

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
    rsi = v6061;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6618;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6718;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6694;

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
    rbx = v6544;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6823;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7025;

    // 0x14014ff7b: mov rax, rcx
    rax = v7019;

    // 0x14014ff88: mov r10, rsi
    r10 = v7153;

    // 0x14014ff8b: imul r10, r8
    r10 = t111;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7161;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t112;

    // 0x14014ff96: mov rcx, r10
    rcx = v7161;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t113;

    // 0x14014ff9d: shr rbx, cl
    rbx = t114;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7075;

    // 0x14014ffa3: xor rbx, r10
    rbx = t115;

    // 0x14014ffa6: imul rbx, r8
    rbx = t116;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t117;

    // 0x14014ffad: shl rax, 0x30
    rax = t118;

    // 0x14014ffb1: or rax, r9
    rax = t119;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t120;

    // 0x14014ffc9: neg rcx
    rcx = t121;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t122;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t123;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t124;

    // 0x14014fff8: imul rdx, rbx
    rdx = t125;

    // 0x140150003: sub r9, rdx
    r9 = t126;

    // 0x140150006: mov rdx, rax
    rdx = v7217;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t127;
    *(uint8_t*)0x7fff001fee4e = t128;
    *(uint8_t*)0x7fff001fee4d = t129;
    *(uint8_t*)0x7fff001fee4c = t130;
    *(uint8_t*)0x7fff001fee4b = t131;
    *(uint8_t*)0x7fff001fee4a = t132;
    *(uint8_t*)0x7fff001fee49 = t133;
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
    *(uint8_t*)0x7fff001fee77 = t134;
    *(uint8_t*)0x7fff001fee76 = t135;
    *(uint8_t*)0x7fff001fee75 = t136;
    *(uint8_t*)0x7fff001fee74 = t137;
    *(uint8_t*)0x7fff001fee73 = t138;
    *(uint8_t*)0x7fff001fee72 = t139;
    *(uint8_t*)0x7fff001fee71 = t140;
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
    *(uint8_t*)0x7fff001fee97 = t141;
    *(uint8_t*)0x7fff001fee96 = t142;
    *(uint8_t*)0x7fff001fee95 = t143;
    *(uint8_t*)0x7fff001fee94 = t144;
    *(uint8_t*)0x7fff001fee93 = t145;
    *(uint8_t*)0x7fff001fee92 = t146;
    *(uint8_t*)0x7fff001fee91 = t147;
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
    *(uint8_t*)0x7fff001feecf = t148;
    *(uint8_t*)0x7fff001feece = t149;
    *(uint8_t*)0x7fff001feecd = t150;
    *(uint8_t*)0x7fff001feecc = t151;
    *(uint8_t*)0x7fff001feecb = t152;
    *(uint8_t*)0x7fff001feeca = t153;
    *(uint8_t*)0x7fff001feec9 = t154;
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
    *(uint8_t*)0x7fff001fee27 = t155;
    *(uint8_t*)0x7fff001fee26 = t156;
    *(uint8_t*)0x7fff001fee25 = t157;
    *(uint8_t*)0x7fff001fee24 = t158;
    *(uint8_t*)0x7fff001fee23 = t159;
    *(uint8_t*)0x7fff001fee22 = t160;
    *(uint8_t*)0x7fff001fee21 = t161;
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
    *(uint8_t*)0x7fff001fef2f = t162;
    *(uint8_t*)0x7fff001fef2e = t163;
    *(uint8_t*)0x7fff001fef2d = t164;
    *(uint8_t*)0x7fff001fef2c = t165;
    *(uint8_t*)0x7fff001fef2b = t166;
    *(uint8_t*)0x7fff001fef2a = t167;
    *(uint8_t*)0x7fff001fef29 = t168;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t169;
    *(uint8_t*)0x7fff001fef3e = t170;
    *(uint8_t*)0x7fff001fef3d = t171;
    *(uint8_t*)0x7fff001fef3c = t172;
    *(uint8_t*)0x7fff001fef3b = t173;
    *(uint8_t*)0x7fff001fef3a = t174;
    *(uint8_t*)0x7fff001fef39 = t175;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t176;
    *(uint8_t*)0x7fff001fef46 = t177;
    *(uint8_t*)0x7fff001fef45 = t178;
    *(uint8_t*)0x7fff001fef44 = t179;
    *(uint8_t*)0x7fff001fef43 = t180;
    *(uint8_t*)0x7fff001fef42 = t181;
    *(uint8_t*)0x7fff001fef41 = t182;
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
    *(uint8_t*)0x7fff001fef67 = t183;
    *(uint8_t*)0x7fff001fef66 = t184;
    *(uint8_t*)0x7fff001fef65 = t185;
    *(uint8_t*)0x7fff001fef64 = t186;
    *(uint8_t*)0x7fff001fef63 = t187;
    *(uint8_t*)0x7fff001fef62 = t188;
    *(uint8_t*)0x7fff001fef61 = t189;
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
    *(uint8_t*)0x7fff001fef97 = t190;
    *(uint8_t*)0x7fff001fef96 = t191;
    *(uint8_t*)0x7fff001fef95 = t192;
    *(uint8_t*)0x7fff001fef94 = t193;
    *(uint8_t*)0x7fff001fef93 = t194;
    *(uint8_t*)0x7fff001fef92 = t195;
    *(uint8_t*)0x7fff001fef91 = t196;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t197;
    *(uint8_t*)0x7fff001fef9e = t198;
    *(uint8_t*)0x7fff001fef9d = t199;
    *(uint8_t*)0x7fff001fef9c = t200;
    *(uint8_t*)0x7fff001fef9b = t201;
    *(uint8_t*)0x7fff001fef9a = t202;
    *(uint8_t*)0x7fff001fef99 = t203;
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
    *(uint8_t*)0x7fff001fefb7 = t204;
    *(uint8_t*)0x7fff001fefb6 = t205;
    *(uint8_t*)0x7fff001fefb5 = t206;
    *(uint8_t*)0x7fff001fefb4 = t207;
    *(uint8_t*)0x7fff001fefb3 = t208;
    *(uint8_t*)0x7fff001fefb2 = t209;
    *(uint8_t*)0x7fff001fefb1 = t210;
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

    // 0x140430fc9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412e9288: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412e9299: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140aa9af8: push rbp
    *(uint8_t*)0x7fff001fee37 = t183;
    *(uint8_t*)0x7fff001fee36 = t184;
    *(uint8_t*)0x7fff001fee35 = t185;
    *(uint8_t*)0x7fff001fee34 = t186;
    *(uint8_t*)0x7fff001fee33 = t187;
    *(uint8_t*)0x7fff001fee32 = t188;
    *(uint8_t*)0x7fff001fee31 = t189;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140aa9b0b: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x140aa9bb1: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2959;

    // 0x140aa9bea: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v2955;

    // 0x140aa9c43: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3137;

    // 0x140aa9c54: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3159;

    // 0x140aa9c68: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc8218bb4b4212883;

    // 0x140aa9c6e: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3198;

    // 0x140aa9c82: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc8218bb4b4212884;

    // 0x140aa9c89: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3228;

    // 0x140aa9c99: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x1a11314aa1a52444;

    // 0x140aa9c9f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3258;

    // 0x140aa9caf: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x1a11314aa1a52443;

    // 0x140aa9cb8: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3288;

    // 0x140aa9d24: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3414;

    // 0x140aa9d74: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3435;

    // 0x140aa9e09: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x93038c93f872fd7f;

    // 0x140aa9e14: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t211;
    *(uint8_t*)0x7fff001fed8e = t212;
    *(uint8_t*)0x7fff001fed8d = t213;
    *(uint8_t*)0x7fff001fed8c = t214;
    *(uint8_t*)0x7fff001fed8b = t215;
    *(uint8_t*)0x7fff001fed8a = t216;
    *(uint8_t*)0x7fff001fed89 = t217;
    *(uint64_t*)0x7fff001fed88 = v3708;

    // 0x140aa9e1f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t218;
    *(uint8_t*)0x7fff001fedee = t219;
    *(uint8_t*)0x7fff001feded = t220;
    *(uint8_t*)0x7fff001fedec = t221;
    *(uint8_t*)0x7fff001fedeb = t222;
    *(uint8_t*)0x7fff001fedea = t223;
    *(uint8_t*)0x7fff001fede9 = t224;
    *(uint64_t*)0x7fff001fede8 = v3721;

    // 0x140aa9e27: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t225;
    *(uint8_t*)0x7fff001feda6 = t226;
    *(uint8_t*)0x7fff001feda5 = t227;
    *(uint8_t*)0x7fff001feda4 = t228;
    *(uint8_t*)0x7fff001feda3 = t229;
    *(uint8_t*)0x7fff001feda2 = t230;
    *(uint8_t*)0x7fff001feda1 = t231;
    *(uint64_t*)0x7fff001feda0 = v3734;

    // 0x140aa9e35: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t232;
    *(uint8_t*)0x7fff001fed96 = t233;
    *(uint8_t*)0x7fff001fed95 = t234;
    *(uint8_t*)0x7fff001fed94 = t235;
    *(uint8_t*)0x7fff001fed93 = t236;
    *(uint8_t*)0x7fff001fed92 = t237;
    *(uint8_t*)0x7fff001fed91 = t238;
    *(uint64_t*)0x7fff001fed90 = v3747;

    // 0x140aa9e4a: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t239;
    *(uint8_t*)0x7fff001fed4e = t240;
    *(uint8_t*)0x7fff001fed4d = t241;
    *(uint8_t*)0x7fff001fed4c = t242;
    *(uint8_t*)0x7fff001fed4b = t243;
    *(uint8_t*)0x7fff001fed4a = t244;
    *(uint8_t*)0x7fff001fed49 = t245;
    *(uint64_t*)0x7fff001fed48 = v3762;

    // 0x140aa9e58: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t246;
    *(uint8_t*)0x7fff001fedde = t247;
    *(uint8_t*)0x7fff001feddd = t248;
    *(uint8_t*)0x7fff001feddc = t249;
    *(uint8_t*)0x7fff001feddb = t250;
    *(uint8_t*)0x7fff001fedda = t251;
    *(uint8_t*)0x7fff001fedd9 = t252;
    *(uint64_t*)0x7fff001fedd8 = v3775;

    // 0x140aa9e5c: mov ecx, dword ptr [rax + 0x120]
    *(bytes<0>*)<sym> = t253;

    // 0x140aa9e62: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t254;
    *(uint8_t*)0x7fff001fed56 = t255;
    *(uint8_t*)0x7fff001fed55 = t256;
    *(uint8_t*)0x7fff001fed54 = t257;
    *(uint8_t*)0x7fff001fed53 = t187;
    *(uint8_t*)0x7fff001fed52 = t188;
    *(uint8_t*)0x7fff001fed51 = t189;
    *(uint64_t*)0x7fff001fed50 = v3789;

    // 0x140aa9e70: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t258;
    *(uint8_t*)0x7fff001fedce = t259;
    *(uint8_t*)0x7fff001fedcd = t260;
    *(uint8_t*)0x7fff001fedcc = t261;
    *(uint8_t*)0x7fff001fedcb = t262;
    *(uint8_t*)0x7fff001fedca = t263;
    *(uint8_t*)0x7fff001fedc9 = t264;
    *(uint64_t*)0x7fff001fedc8 = v3802;

    // 0x140aa9e74: mov ecx, dword ptr [rax + 0x158]
    *(bytes<0>*)<sym> = t265;

    // 0x140aa9e7a: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = t201;
    *(uint8_t*)0x7fff001fedfa = t202;
    *(uint8_t*)0x7fff001fedf9 = t203;
    *(uint32_t*)0x7fff001fedf8 = v3815;

    // 0x140aa9e84: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t266;
    *(uint8_t*)0x7fff001fed46 = t267;
    *(uint8_t*)0x7fff001fed45 = t268;
    *(uint8_t*)0x7fff001fed44 = t269;
    *(uint8_t*)0x7fff001fed43 = t270;
    *(uint8_t*)0x7fff001fed42 = t271;
    *(uint8_t*)0x7fff001fed41 = t272;
    *(uint64_t*)0x7fff001fed40 = v3825;

    // 0x140aa9e92: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t273;
    *(uint8_t*)0x7fff001fedbe = t274;
    *(uint8_t*)0x7fff001fedbd = t275;
    *(uint8_t*)0x7fff001fedbc = t276;
    *(uint8_t*)0x7fff001fedbb = t277;
    *(uint8_t*)0x7fff001fedba = t278;
    *(uint8_t*)0x7fff001fedb9 = t279;
    *(uint64_t*)0x7fff001fedb8 = v3838;

    // 0x140aa9e96: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v3653;

    // 0x140aa9ea4: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3864;

    // 0x140aa9f25: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3995;

    // 0x140aa9f88: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4104;

    // 0x140aa9fbe: mov qword ptr [r10 + rcx], r8
    *(uint8_t*)0x7fff001fed37 = t232;
    *(uint8_t*)0x7fff001fed36 = t233;
    *(uint8_t*)0x7fff001fed35 = t234;
    *(uint8_t*)0x7fff001fed34 = t235;
    *(uint8_t*)0x7fff001fed33 = t236;
    *(uint8_t*)0x7fff001fed32 = t237;
    *(uint8_t*)0x7fff001fed31 = t238;
    *(uint64_t*)0x7fff001fed30 = v3747;

    // 0x140aa9fe9: mov dword ptr [r10 + r14], ecx
    *(uint8_t*)0x7fff001fed33 = t201;
    *(uint8_t*)0x7fff001fed32 = t202;
    *(uint8_t*)0x7fff001fed31 = t203;
    *(uint32_t*)0x7fff001fed30 = v3815;

    // 0x140aaa026: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4274;

    // 0x140aaa08e: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v4309;

    // 0x140aaa0a9: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0xa0;
    *(uint8_t*)0x7fff001fedc6 = 0xd;
    *(uint8_t*)0x7fff001fedc5 = 0x45;
    *(uint8_t*)0x7fff001fedc4 = 0xcb;
    *(uint8_t*)0x7fff001fedc3 = 0x4d;
    *(uint8_t*)0x7fff001fedc2 = 0x80;
    *(uint8_t*)0x7fff001fedc1 = 0x44;
    *(uint64_t*)0x7fff001fedc0 = v3897;

    // 0x140aaa167: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0xb2;
    *(uint8_t*)0x7fff001fee0e = 0x61;
    *(uint8_t*)0x7fff001fee0d = 0x9c;
    *(uint8_t*)0x7fff001fee0c = 0x81;
    *(uint8_t*)0x7fff001fee0b = 0x34;
    *(uint8_t*)0x7fff001fee0a = 0xbf;
    *(uint8_t*)0x7fff001fee09 = 0x86;
    *(uint64_t*)0x7fff001fee08 = v4630;

    // 0x140aaa1bd: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aaa1c3: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x14dc39;

    // 0x140aaa1ff: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aaa20d: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aaa218: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x2a7bc9;

    // 0x140aaa239: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x18;
    *(uint8_t*)0x7fff001fedfe = 0x9c;
    *(uint8_t*)0x7fff001fedfd = 0x8a;
    *(uint8_t*)0x7fff001fedfc = 0x9e;
    *(uint8_t*)0x7fff001fedfb = 0xf2;
    *(uint8_t*)0x7fff001fedfa = 0x54;
    *(uint8_t*)0x7fff001fedf9 = 0xdc;
    *(uint64_t*)0x7fff001fedf8 = v5015;

    // 0x140aaa275: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x7fff001ff00f = t280;
    *(uint8_t*)0x7fff001ff00e = t281;
    *(uint8_t*)0x7fff001ff00d = t282;
    *(uint8_t*)0x7fff001ff00c = t283;
    *(uint8_t*)0x7fff001ff00b = t284;
    *(uint8_t*)0x7fff001ff00a = t285;
    *(uint8_t*)0x7fff001ff009 = t286;
    *(uint64_t*)0x7fff001ff008 = v5077;

    // 0x140aaa289: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5104;

    // 0x140aaa294: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5126;

    // 0x140aaa49b: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0xc3;
    *(uint8_t*)0x7fff001fedae = 0x4c;
    *(uint8_t*)0x7fff001fedad = 0x40;
    *(uint8_t*)0x7fff001fedac = 0x39;
    *(uint8_t*)0x7fff001fedab = 0x12;
    *(uint8_t*)0x7fff001fedaa = 0xc0;
    *(uint8_t*)0x7fff001feda9 = 0xe;
    *(uint64_t*)0x7fff001feda8 = v5743;

    // 0x140aaa4bb: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5774;

    // 0x140aaa4dd: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t287;
    *(uint8_t*)0x7fff001fedde = t288;
    *(uint8_t*)0x7fff001feddd = t289;
    *(uint8_t*)0x7fff001feddc = t290;
    *(uint8_t*)0x7fff001feddb = t291;
    *(uint8_t*)0x7fff001fedda = t292;
    *(uint8_t*)0x7fff001fedd9 = t293;
    *(uint64_t*)0x7fff001fedd8 = v5848;

    // 0x140aaa512: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5557;

    // 0x140aaa523: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5581;

    // 0x140aaa543: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5994;

    // 0x140aaa55f: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6030;

    // 0x140aaa577: or eax, edx
    *(bytes<0>*)<sym> = t294;

    // 0x140aaa579: lea ebx, [r11 + rdx]
    *(bytes<0>*)<sym> = t294;

    // 0x140aaa586: mov ecx, edx
    *(bytes<0>*)<sym> = t294;

    // 0x140aaa588: and ecx, esi
    *(bytes<0>*)<sym> = t295;

    // 0x140aaa58a: and edi, esi
    *(bytes<0>*)<sym> = t296;

    // 0x140aaa595: mov r14d, eax
    *(bytes<0>*)<sym> = t297;

    // 0x140aaa598: and r14d, esi
    *(bytes<0>*)<sym> = t298;

    // 0x140aaa5a2: lea r9d, [r10 + rax]
    *(bytes<0>*)<sym> = t297;

    // 0x140aaa5a6: or eax, r10d
    *(bytes<0>*)<sym> = t297;

    // 0x140aaa5ab: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aaa5b2: cmp ebx, edi
    *(bytes<0>*)<sym> = t299;

    // 0x140aaa5bd: and edi, esi
    *(bytes<0>*)<sym> = t300;

    // 0x140aaa5c2: sub r9d, ecx
    *(bytes<0>*)<sym> = t301;

    // 0x140aaa5c5: and esi, r9d
    *(bytes<0>*)<sym> = t302;

    // 0x140aaa5e1: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aaa5eb: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aaa5fc: cmp esi, edi
    *(bytes<0>*)<sym> = t303;

    // 0x140aaa60c: mov qword ptr [rdi], r14
    *(uint8_t*)0x7fff001fee47 = 0xc3;
    *(uint8_t*)0x7fff001fee46 = 0x4c;
    *(uint8_t*)0x7fff001fee45 = 0x40;
    *(uint8_t*)0x7fff001fee44 = 0x39;
    *(uint8_t*)0x7fff001fee43 = 0x12;
    *(uint8_t*)0x7fff001fee42 = 0xc0;
    *(uint8_t*)0x7fff001fee41 = 0xe;
    *(uint64_t*)0x7fff001fee40 = v6329;

    // 0x140aaa613: mov qword ptr [rdi + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t304;
    *(uint8_t*)0x7fff001fee4e = t305;
    *(uint8_t*)0x7fff001fee4d = t306;
    *(uint8_t*)0x7fff001fee4c = t307;
    *(uint8_t*)0x7fff001fee4b = t308;
    *(uint8_t*)0x7fff001fee4a = t309;
    *(uint8_t*)0x7fff001fee49 = t310;
    *(uint64_t*)0x7fff001fee48 = v6342;

    // 0x140aaa617: mov qword ptr [rdi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t311;
    *(uint8_t*)0x7fff001fee76 = t312;
    *(uint8_t*)0x7fff001fee75 = t313;
    *(uint8_t*)0x7fff001fee74 = t314;
    *(uint8_t*)0x7fff001fee73 = t315;
    *(uint8_t*)0x7fff001fee72 = t316;
    *(uint8_t*)0x7fff001fee71 = t317;
    *(uint64_t*)0x7fff001fee70 = v5974;

    // 0x140aaa61b: mov qword ptr [rdi + 0x88], r13
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6061;

    // 0x140aaa626: add eax, ecx
    *(bytes<0>*)<sym> = t318;

    // 0x140aaa628: neg eax
    *(bytes<0>*)<sym> = t319;

    // 0x140aaa62a: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t320;

    // 0x140aaa650: movzx eax, r11b
    *(bytes<0>*)<sym> = t321;
    *(bytes<0>*)<sym> = t322;

    // 0x140aaa6c7: mov qword ptr [rdi + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t323;
    *(uint8_t*)0x7fff001fef2e = t324;
    *(uint8_t*)0x7fff001fef2d = t325;
    *(uint8_t*)0x7fff001fef2c = t326;
    *(uint8_t*)0x7fff001fef2b = t327;
    *(uint8_t*)0x7fff001fef2a = t328;
    *(uint8_t*)0x7fff001fef29 = t329;
    *(uint64_t*)0x7fff001fef28 = v6618;

    // 0x140aaa70f: mov qword ptr [rdi + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6718;

    // 0x140aaa716: mov qword ptr [rdi + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = t330;
    *(uint8_t*)0x7fff001fef46 = t331;
    *(uint8_t*)0x7fff001fef45 = t332;
    *(uint8_t*)0x7fff001fef44 = t333;
    *(uint8_t*)0x7fff001fef43 = t334;
    *(uint8_t*)0x7fff001fef42 = t335;
    *(uint8_t*)0x7fff001fef41 = t336;
    *(uint64_t*)0x7fff001fef40 = v6694;

    // 0x140aaa71d: mov qword ptr [rdi + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t337;
    *(uint8_t*)0x7fff001fef96 = t338;
    *(uint8_t*)0x7fff001fef95 = t339;
    *(uint8_t*)0x7fff001fef94 = t340;
    *(uint8_t*)0x7fff001fef93 = t341;
    *(uint8_t*)0x7fff001fef92 = t342;
    *(uint8_t*)0x7fff001fef91 = t343;
    *(uint64_t*)0x7fff001fef90 = v6544;

    // 0x140aaa753: mov qword ptr [rdi + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t344;
    *(uint8_t*)0x7fff001fefb6 = t345;
    *(uint8_t*)0x7fff001fefb5 = t346;
    *(uint8_t*)0x7fff001fefb4 = t347;
    *(uint8_t*)0x7fff001fefb3 = t348;
    *(uint8_t*)0x7fff001fefb2 = t349;
    *(uint8_t*)0x7fff001fefb1 = t350;
    *(uint64_t*)0x7fff001fefb0 = v6823;

    // 0x140aaa76a: mov dword ptr [rdi + 0x198], ecx
    *(uint32_t*)0x7fff001fefd8 = 0x1ca6590a;

    // 0x140aaa788: mov qword ptr [rdi + 0x19c], rcx
    *(uint64_t*)0x7fff001fefdc = v6878;

    // 0x140457782: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x77;
    *(uint64_t*)0x7fff001fee38 = 0x140457787;

    // 0x14045778f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x77;
    *(uint64_t*)0x7fff001feff8 = 0x140457793;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t351;
    *(uint8_t*)0x7fff001feff6 = t352;
    *(uint8_t*)0x7fff001feff5 = t353;
    *(uint8_t*)0x7fff001feff4 = t354;
    *(uint8_t*)0x7fff001feff3 = t355;
    *(uint8_t*)0x7fff001feff2 = t356;
    *(uint8_t*)0x7fff001feff1 = t357;
    *(uint64_t*)0x7fff001feff0 = v7031;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v7039;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t358;
    *(uint8_t*)0x7fff001fefe6 = t359;
    *(uint8_t*)0x7fff001fefe5 = t360;
    *(uint8_t*)0x7fff001fefe4 = t361;
    *(uint8_t*)0x7fff001fefe3 = t362;
    *(uint8_t*)0x7fff001fefe2 = t363;
    *(uint8_t*)0x7fff001fefe1 = t364;
    *(uint64_t*)0x7fff001fefe0 = v7071;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t365;
    *(uint8_t*)0x7fff001fefde = t366;
    *(uint8_t*)0x7fff001fefdd = t367;
    *(uint8_t*)0x7fff001fefdb = t368;
    *(uint8_t*)0x7fff001fefda = t369;
    *(uint8_t*)0x7fff001fefd9 = t370;
    *(uint64_t*)0x7fff001fefd8 = v7069;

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
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;
```
