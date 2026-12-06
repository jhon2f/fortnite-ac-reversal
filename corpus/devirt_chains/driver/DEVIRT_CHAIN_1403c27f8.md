# Devirtualized pseudocode — chain driver_1403c27f8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c27f8` |
| seed | `0x4990e372396f9f9` |
| insns_emulated | `4000` |
| expected_insns | `872` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17f4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 831 |
| raw mem_writes | 7203 |
| stmts after lifting | 8034 |
| constant-only writes before fold | 7243 |
| constant-only writes after fold  | 7243 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 6617 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff2f0
   rcx = 0x0
   rdx = 0xffffffffffffffff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x17f6
```

## CSE common sub-expressions

```
    t1 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
    t2 = (v3866 - v3703)
    t3 = (v3902 + v3874)
    t4 = (v4153 - v3703)
    t5 = (v4224 ^ v4220)
    t6 = (v4226 * v4220)
    t7 = (v4237 >> 0x3c)
    t8 = (v4246 >> 0x20)
    t9 = (v4248 >> (zext<64>(extract<7:0>(v4239)) & 0x3f))
   t10 = (v4264 ^ v4262)
   t11 = (v4268 * v4262)
   t12 = (v4279 >> 0x3c)
   t13 = (v4288 >> 0x20)
   t14 = (v4290 >> (zext<64>(extract<7:0>(v4281)) & 0x3f))
   t15 = (v4255 ^ v4233)
   t16 = (v4304 * v4220)
   t17 = (v4297 ^ v4275)
   t18 = (v4315 * v4262)
   t19 = (v4311 ^ v4322)
   t20 = (v4333 + v4326)
   t21 = (v4345 ^ v4343)
   t22 = (v4347 * v4343)
   t23 = (v4358 >> 0x3c)
   t24 = (v4367 >> 0x20)
   t25 = (v4369 >> (zext<64>(extract<7:0>(v4360)) & 0x3f))
   t26 = (v4376 ^ v4354)
   t27 = (v4383 * v4343)
   t28 = (v4390 ^ v4322)
   t29 = (v4401 ^ v4394)
   t30 = (v4412 ^ v4410)
   t31 = (v4414 * v4410)
   t32 = (v4425 >> 0x3c)
   t33 = (v4434 >> 0x20)
   t34 = (v4436 >> (zext<64>(extract<7:0>(v4427)) & 0x3f))
   t35 = (v4443 ^ v4421)
   t36 = (v4450 * v4410)
   t37 = (v4457 ^ v4322)
   t38 = (v4468 ^ v4461)
   t39 = (v4470 | v4403)
   t40 = concat(0x0, ((v4489 == 1) ? 0x1 : 0x0))
   t41 = (v4495 ^ v4493)
   t42 = (v4497 * v4493)
   t43 = (v4508 >> 0x3c)
   t44 = (v4517 >> 0x20)
   t45 = (v4519 >> (zext<64>(extract<7:0>(v4510)) & 0x3f))
   t46 = (v4526 ^ v4504)
   t47 = (v4533 * v4493)
   t48 = (v4540 ^ v4322)
   t49 = concat(0x0, ((v4559 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v4565)
   t51 = (v4335 * v4573)
   t52 = (v4882 - v4856)
   t53 = (v4892 + v4856)
   t54 = (v5013 - v5005)
   t55 = (v5023 + v5015)
   t56 = (v5047 ^ v5045)
   t57 = (v5049 * v5045)
   t58 = (v5060 >> 0x3c)
   t59 = (v5069 >> 0x20)
   t60 = (v5071 >> (zext<64>(extract<7:0>(v5062)) & 0x3f))
   t61 = (v5087 ^ v5085)
   t62 = (v5089 * v5085)
   t63 = (v5100 >> 0x3c)
   t64 = (v5109 >> 0x20)
   t65 = (v5111 >> (zext<64>(extract<7:0>(v5102)) & 0x3f))
   t66 = (v5078 ^ v5056)
   t67 = (v5125 * v5045)
   t68 = (v5118 ^ v5096)
   t69 = (v5136 * v5085)
   t70 = (v5132 ^ v5143)
   t71 = (v5154 ^ v5147)
   t72 = (v5167 ^ v5163)
   t73 = (v5169 * v5163)
   t74 = (v5180 >> 0x3c)
   t75 = (v5189 >> 0x20)
   t76 = (v5191 >> (zext<64>(extract<7:0>(v5182)) & 0x3f))
   t77 = (v5198 ^ v5176)
   t78 = (v5205 * v5163)
   t79 = (v5212 ^ v5143)
   t80 = (v5223 ^ v5216)
   t81 = (v5256 - v5037)
   t82 = (v5225 | v5156)
   t83 = concat(0x0, ((v5288 == 1) ? 0x1 : 0x0))
   t84 = (v5294 ^ v5292)
   t85 = (v5296 * v5292)
   t86 = (v5307 >> 0x3c)
   t87 = (v5316 >> 0x20)
   t88 = (v5318 >> (zext<64>(extract<7:0>(v5309)) & 0x3f))
   t89 = (v5325 ^ v5303)
   t90 = (v5332 * v5292)
   t91 = (v5339 ^ v5143)
   t92 = concat(0x0, ((v5365 == 1) ? 0x1 : 0x0))
   t93 = (v5395 ^ v5393)
   t94 = (v5397 * v5393)
   t95 = (v5408 >> 0x3c)
   t96 = (v5417 >> 0x20)
   t97 = (v5419 >> (zext<64>(extract<7:0>(v5410)) & 0x3f))
   t98 = (v5426 ^ v5404)
   t99 = (v5433 * v5393)
  t100 = (v5440 ^ v5143)
  t101 = (v5462 - v5037)
  t102 = (v5480 + v5472)
  t103 = (v5494 ^ v5490)
  t104 = (v5496 * v5490)
  t105 = (v5507 >> 0x3c)
  t106 = (v5516 >> 0x20)
  t107 = (v5518 >> (zext<64>(extract<7:0>(v5509)) & 0x3f))
  t108 = (v5525 ^ v5503)
  t109 = (v5541 ^ v5539)
  t110 = (v5543 * v5539)
  t111 = (v5554 >> 0x3c)
  t112 = (v5563 >> 0x20)
  t113 = (v5565 >> (zext<64>(extract<7:0>(v5556)) & 0x3f))
  t114 = (v5532 * v5490)
  t115 = (v5572 ^ v5550)
  t116 = (v5583 * v5539)
  t117 = (v5619 - v5611)
  t118 = (v5579 ^ v5590)
  t119 = concat(0x643f205fc87bcb, ((v5661 == 1) ? 0x1 : 0x0))
  t120 = (v5671 ^ v5669)
  t121 = (v5673 * v5669)
  t122 = (v5684 >> 0x3c)
  t123 = (v5693 >> 0x20)
  t124 = (v5695 >> (zext<64>(extract<7:0>(v5686)) & 0x3f))
  t125 = (v5702 ^ v5680)
  t126 = (v5709 * v5669)
  t127 = (v5716 ^ v5590)
  t128 = concat(0x0, ((v5742 == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v5746)
  t130 = (v5758 ^ v5756)
  t131 = (v5760 * v5756)
  t132 = (v5771 >> 0x3c)
  t133 = (v5780 >> 0x20)
  t134 = (v5782 >> (zext<64>(extract<7:0>(v5773)) & 0x3f))
  t135 = (v5789 ^ v5767)
  t136 = (v5796 * v5756)
  t137 = zext<?>(v5807)
  t138 = concat(extract<63:8>(v5808), (((v5661 == 1) ? 0x1 : 0x0) & ((v5742 == 1) ? 0x1 : 0x0)))
  t139 = concat(extract<63:8>(v5808), 0x0)
  t140 = (v5803 ^ v5590)
  t141 = concat(0x0, ((v5846 == 1) ? 0x1 : 0x0))
  t142 = (v5492 ^ v5850)
  t143 = (v5852 * v5850)
  t144 = (v5863 >> 0x3c)
  t145 = (v5874 >> 0x20)
  t146 = (v5876 >> (zext<64>(extract<7:0>(v5867)) & 0x3f))
  t147 = (v5883 ^ v5865)
  t148 = (v5907 * v5850)
  t149 = (v5914 ^ v5590)
  t150 = (v5925 - v5037)
  t151 = (v5959 + v5951)
  t152 = (v5611 + v3137)
  t153 = (v5985 + v5977)
  t154 = (v6044 - v6046)
  t155 = (v6071 - v6046)
  t156 = (v6067 + v6046)
  t157 = (v6073 - v6067)
  t158 = (v6048 - v6067)
  t159 = (v6187 - v6189)
  t160 = (v6203 - v6189)
  t161 = (v6189 + v6199)
  t162 = (v6205 - v6199)
  t163 = (v6229 - v6213)
  t164 = (v6286 - v6293)
  t165 = (v6303 + v6295)
  t166 = (v6317 - v6293)
  t167 = (v6293 + v6313)
  t168 = (v6319 - v6313)
  t169 = (v6177 - v6185)
  t170 = (v6343 - v6327)
  t171 = concat(extract<63:8>(v6185), 0x1)
  t172 = concat(extract<63:8>(v6185), 0x0)
  t173 = zext<?>(v6455)
  t174 = concat(0x0, (((v5846 == 1) ? 0x1 : 0x0) & ((v5661 == 1) ? 0x1 : 0x0)))
  t175 = zext<?>(v6608)
  t176 = (v6707 - v6714)
  t177 = (v6724 + v6716)
  t178 = (v6734 + v6714)
  t179 = (v6042 - v6738)
  t180 = (v6760 - v6738)
  t181 = (v6791 + v6783)
  t182 = (v6850 + v6842)
  t183 = (v6882 + v6874)
  t184 = (v6943 * v6945)
  t185 = (v6951 * v6945)
  t186 = (v6957 + v6953)
  t187 = (v6953 - v6967)
  t188 = (v6979 + v6971)
  t189 = (v7001 + v6993)
  t190 = (v7037 + v7029)
  t191 = (v7059 + v7051)
  t192 = (v6947 + v3178)
  t193 = (v7073 + v6967)
  t194 = (v7129 + v7121)
  t195 = (v7131 + v6021)
  t196 = extract<63:56>(v2048)
  t197 = extract<55:48>(v2048)
  t198 = extract<47:40>(v2048)
  t199 = extract<39:32>(v2048)
  t200 = extract<31:24>(v2048)
  t201 = extract<23:16>(v2048)
  t202 = extract<15:8>(v2048)
  t203 = extract<63:56>(v2050)
  t204 = extract<55:48>(v2050)
  t205 = extract<47:40>(v2050)
  t206 = extract<39:32>(v2050)
  t207 = extract<31:24>(v2050)
  t208 = extract<23:16>(v2050)
  t209 = extract<15:8>(v2050)
  t210 = extract<63:56>(v2054)
  t211 = extract<55:48>(v2054)
  t212 = extract<47:40>(v2054)
  t213 = extract<39:32>(v2054)
  t214 = extract<31:24>(v2054)
  t215 = extract<23:16>(v2054)
  t216 = extract<15:8>(v2054)
  t217 = extract<63:56>(v2058)
  t218 = extract<55:48>(v2058)
  t219 = extract<47:40>(v2058)
  t220 = extract<39:32>(v2058)
  t221 = extract<31:24>(v2058)
  t222 = extract<23:16>(v2058)
  t223 = extract<15:8>(v2058)
  t224 = extract<63:56>(v2056)
  t225 = extract<55:48>(v2056)
  t226 = extract<47:40>(v2056)
  t227 = extract<39:32>(v2056)
  t228 = extract<31:24>(v2056)
  t229 = extract<23:16>(v2056)
  t230 = extract<15:8>(v2056)
  t231 = extract<63:56>(v2051)
  t232 = extract<55:48>(v2051)
  t233 = extract<47:40>(v2051)
  t234 = extract<39:32>(v2051)
  t235 = extract<31:24>(v2051)
  t236 = extract<23:16>(v2051)
  t237 = extract<15:8>(v2051)
  t238 = extract<63:56>(v2053)
  t239 = extract<55:48>(v2053)
  t240 = extract<47:40>(v2053)
  t241 = extract<39:32>(v2053)
  t242 = extract<31:24>(v2053)
  t243 = extract<23:16>(v2053)
  t244 = extract<15:8>(v2053)
  t245 = extract<63:56>(v2055)
  t246 = extract<55:48>(v2055)
  t247 = extract<47:40>(v2055)
  t248 = extract<39:32>(v2055)
  t249 = extract<31:24>(v2055)
  t250 = extract<23:16>(v2055)
  t251 = extract<15:8>(v2055)
  t252 = extract<63:56>(v2057)
  t253 = extract<55:48>(v2057)
  t254 = extract<47:40>(v2057)
  t255 = extract<39:32>(v2057)
  t256 = extract<31:24>(v2057)
  t257 = extract<23:16>(v2057)
  t258 = extract<15:8>(v2057)
  t259 = extract<63:56>(v2403)
  t260 = extract<55:48>(v2403)
  t261 = extract<47:40>(v2403)
  t262 = extract<39:32>(v2403)
  t263 = extract<31:24>(v2403)
  t264 = extract<23:16>(v2403)
  t265 = extract<15:8>(v2403)
  t266 = extract<63:56>(v2059)
  t267 = extract<55:48>(v2059)
  t268 = extract<47:40>(v2059)
  t269 = extract<39:32>(v2059)
  t270 = extract<31:24>(v2059)
  t271 = extract<23:16>(v2059)
  t272 = extract<15:8>(v2059)
  t273 = extract<63:56>(v2049)
  t274 = extract<55:48>(v2049)
  t275 = extract<47:40>(v2049)
  t276 = extract<39:32>(v2049)
  t277 = extract<31:24>(v2049)
  t278 = extract<23:16>(v2049)
  t279 = extract<15:8>(v2049)
  t280 = extract<63:56>(v3150)
  t281 = extract<55:48>(v3150)
  t282 = extract<47:40>(v3150)
  t283 = extract<39:32>(v3150)
  t284 = extract<31:24>(v3150)
  t285 = extract<23:16>(v3150)
  t286 = extract<15:8>(v3150)
  t287 = extract<63:56>(v3163)
  t288 = extract<55:48>(v3163)
  t289 = extract<47:40>(v3163)
  t290 = extract<39:32>(v3163)
  t291 = extract<31:24>(v3163)
  t292 = extract<23:16>(v3163)
  t293 = extract<15:8>(v3163)
  t294 = extract<63:56>(v3191)
  t295 = extract<55:48>(v3191)
  t296 = extract<47:40>(v3191)
  t297 = extract<39:32>(v3191)
  t298 = extract<31:24>(v3191)
  t299 = extract<23:16>(v3191)
  t300 = extract<15:8>(v3191)
  t301 = extract<63:56>(v3206)
  t302 = extract<55:48>(v3206)
  t303 = extract<47:40>(v3206)
  t304 = extract<39:32>(v3206)
  t305 = extract<31:24>(v3206)
  t306 = extract<23:16>(v3206)
  t307 = extract<15:8>(v3206)
  t308 = extract<63:56>(v3219)
  t309 = extract<55:48>(v3219)
  t310 = extract<47:40>(v3219)
  t311 = extract<39:32>(v3219)
  t312 = extract<31:24>(v3219)
  t313 = extract<23:16>(v3219)
  t314 = extract<15:8>(v3219)
  t315 = extract<63:56>(v3232)
  t316 = extract<55:48>(v3232)
  t317 = extract<47:40>(v3232)
  t318 = extract<39:32>(v3232)
  t319 = extract<31:24>(v3232)
  t320 = extract<23:16>(v3232)
  t321 = extract<15:8>(v3232)
  t322 = extract<63:56>(v3245)
  t323 = extract<55:48>(v3245)
  t324 = extract<47:40>(v3245)
  t325 = extract<39:32>(v3245)
  t326 = extract<31:24>(v3245)
  t327 = extract<23:16>(v3245)
  t328 = extract<15:8>(v3245)
  t329 = extract<63:56>(v3258)
  t330 = extract<55:48>(v3258)
  t331 = extract<47:40>(v3258)
  t332 = extract<39:32>(v3258)
  t333 = extract<31:24>(v3258)
  t334 = extract<23:16>(v3258)
  t335 = extract<15:8>(v3258)
  t336 = extract<63:56>(v3297)
  t337 = extract<55:48>(v3297)
  t338 = extract<47:40>(v3297)
  t339 = extract<39:32>(v3297)
  t340 = extract<31:24>(v3297)
  t341 = extract<23:16>(v3297)
  t342 = extract<15:8>(v3297)
  t343 = (v4544 - v4551)
  t344 = (extract<31:0>(v4563) & extract<31:0>(v4491))
  t345 = extract<63:56>(v4566)
  t346 = extract<55:48>(v4566)
  t347 = extract<47:40>(v4566)
  t348 = extract<39:32>(v4566)
  t349 = extract<31:24>(v4565)
  t350 = extract<23:16>(v4565)
  t351 = extract<15:8>(v4565)
  t352 = (v5350 - v5357)
  t353 = extract<63:56>(v5444)
  t354 = extract<55:48>(v5444)
  t355 = extract<47:40>(v5444)
  t356 = extract<39:32>(v5444)
  t357 = extract<31:24>(v5444)
  t358 = extract<23:16>(v5444)
  t359 = extract<15:8>(v5444)
  t360 = (v5646 - v5653)
  t361 = ((v5661 == 1) ? 0x1 : 0x0)
  t362 = (v5720 - v5727)
  t363 = extract<31:0>(v5744)
  t364 = ((v5742 == 1) ? 0x1 : 0x0)
  t365 = extract<31:0>(v5663)
  t366 = (v5824 - v5831)
  t367 = extract<63:56>(v6021)
  t368 = extract<55:48>(v6021)
  t369 = extract<47:40>(v6021)
  t370 = extract<39:32>(v6021)
  t371 = extract<31:24>(v6021)
  t372 = extract<23:16>(v6021)
  t373 = extract<15:8>(v6021)
  t374 = extract<63:56>(v6029)
  t375 = extract<55:48>(v6029)
  t376 = extract<47:40>(v6029)
  t377 = extract<39:32>(v6029)
  t378 = extract<31:24>(v6029)
  t379 = extract<23:16>(v6029)
  t380 = extract<15:8>(v6029)
  t381 = extract<63:56>(v6143)
  t382 = extract<55:48>(v6143)
  t383 = extract<47:40>(v6143)
  t384 = extract<39:32>(v6143)
  t385 = extract<31:24>(v6143)
  t386 = extract<23:16>(v6143)
  t387 = extract<15:8>(v6143)
  t388 = extract<63:56>(v6263)
  t389 = extract<55:48>(v6263)
  t390 = extract<47:40>(v6263)
  t391 = extract<39:32>(v6263)
  t392 = extract<31:24>(v6263)
  t393 = extract<23:16>(v6263)
  t394 = extract<15:8>(v6263)
  t395 = extract<63:56>(v6397)
  t396 = extract<55:48>(v6397)
  t397 = extract<47:40>(v6397)
  t398 = extract<39:32>(v6397)
  t399 = extract<31:24>(v6397)
  t400 = extract<23:16>(v6397)
  t401 = extract<15:8>(v6397)
  t402 = extract<31:0>(v6448)
  t403 = extract<63:56>(v6357)
  t404 = extract<55:48>(v6357)
  t405 = extract<47:40>(v6357)
  t406 = extract<39:32>(v6357)
  t407 = extract<31:24>(v6357)
  t408 = extract<23:16>(v6357)
  t409 = extract<15:8>(v6357)
  t410 = extract<63:56>(v6805)
  t411 = extract<55:48>(v6805)
  t412 = extract<47:40>(v6805)
  t413 = extract<39:32>(v6805)
  t414 = extract<31:24>(v6805)
  t415 = extract<23:16>(v6805)
  t416 = extract<15:8>(v6805)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14269731e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d2a8db: mov rbp, rsp
    rbp = v2770;

    // 0x141d2a8e5: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141d2a8ed: mov r10, r12
    r10 = v2673;

    // 0x141d2a8f0: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x141d2a90c: mov rcx, rdx
    rcx = v2807;

    // 0x141d2a90f: mov r13, rdx
    r13 = v2807;

    // 0x141d2a915: mov rdx, rcx
    rdx = v2813;

    // 0x141d2a989: mov r11, r9
    r11 = v2947;

    // 0x141d2a99c: sub r8, rsi
    r8 = v2960;

    // 0x141d2a9b7: add rdi, rsi
    rdi = v3001;

    // 0x141d2a9ba: add rdi, r9
    rdi = v3009;

    // 0x141d2a9e4: mov r9, r8
    r9 = v3034;

    // 0x141d2aa13: add r8, rsi
    r8 = v3099;

    // 0x141d2aa1d: mov rsi, qword ptr [r10]
    rsi = v2710;

    // 0x141d2aa24: mov rsi, qword ptr [r10 + 8]
    rsi = v2048;

    // 0x141d2aa2f: mov rsi, qword ptr [r10 + 0x30]
    rsi = v2050;

    // 0x141d2aa3e: mov r11, qword ptr [r10 + 0xc0]
    r11 = v2390;

    // 0x141d2aa4c: mov r9, qword ptr [r10 + 0xe8]
    r9 = v2051;

    // 0x141d2aa5a: mov r15, qword ptr [r10 + 0xf0]
    r15 = v2406;

    // 0x141d2aa61: mov r9, qword ptr [r10 + 0xf8]
    r9 = v2053;

    // 0x141d2aa6f: mov r9, qword ptr [r10 + 0x100]
    r9 = v2055;

    // 0x141d2aa7d: mov r9, qword ptr [r10 + 0x120]
    r9 = v2057;

    // 0x141d2aa8b: mov r9, qword ptr [r10 + 0x150]
    r9 = v2403;

    // 0x141d2aa96: mov r9, qword ptr [r10 + 0x158]
    r9 = v2059;

    // 0x141d2aabd: mov r9, qword ptr [r10 + 0x170]
    r9 = v2049;

    // 0x141d2aae6: mov r8, rcx
    r8 = v2813;

    // 0x141d2ab00: add rdi, r9
    rdi = v3356;

    // 0x141d2ab64: mov r8, rcx
    r8 = v2813;

    // 0x141d2ab7e: add rdi, r9
    rdi = v3499;

    // 0x141d2abab: mov r8, rcx
    r8 = v2813;

    // 0x141d2abc5: add rdi, r9
    rdi = v3574;

    // 0x141d2ac09: add rdi, r8
    rdi = v3647;

    // 0x141d2ac29: mov rcx, r13
    rcx = v2811;

    // 0x141d2ac33: mov rdi, qword ptr [rcx + rsi]
    rdi = t1;

    // 0x141d2ac57: imul rdx, r14
    rdx = v3732;

    // 0x141d2ac91: mov r10, qword ptr [rbp - 0x48]
    r10 = v2858;

    // 0x141d2ac99: add r13, rsi
    r13 = v3796;

    // 0x141d2aca0: sub rcx, rsi
    rcx = v3804;

    // 0x141d2acb0: mov r13, rax
    r13 = v3847;

    // 0x141d2acc3: sub r9, rdi
    r9 = t2;

    // 0x141d2acc6: mov rsi, r15
    rsi = v3204;

    // 0x141d2acd7: mov rax, rsi
    rax = v3884;

    // 0x141d2acdd: mov rcx, rax
    rcx = v3895;

    // 0x141d2acea: add r8, r9
    r8 = t3;

    // 0x141d2acff: mov rax, r15
    rax = v3204;

    // 0x141d2ad0f: mov r14, r15
    r14 = v3204;

    // 0x141d2ad22: mov r15, qword ptr [rbp - 0x30]
    r15 = v2949;

    // 0x141d2ad35: mov r13, r10
    r13 = v3812;

    // 0x141d2ad38: add rax, rcx
    rax = v3900;

    // 0x141d2ad47: mov r10, rax
    r10 = v3992;

    // 0x141d2ad4d: add r10, r10
    r10 = v4012;

    // 0x141d2ad50: lea rcx, [rax + r9]
    rcx = v4008;

    // 0x141d2ad54: mov r11, rcx
    r11 = v4027;

    // 0x141d2ad57: sub rcx, r10
    rcx = v4027;

    // 0x141d2ad5d: mov r10, rax
    r10 = v3992;

    // 0x141d2ad9f: sub r10, rdi
    r10 = t4;

    // 0x141d2ada2: sub r10, r8
    r10 = v4171;

    // 0x141d2ada9: mov rbx, r15
    rbx = v3969;

    // 0x141d2adac: add r10, r8
    r10 = v3986;

    // 0x141d2adaf: add r10, rdi
    r10 = v3703;

    // 0x141d2adc3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3245;

    // 0x141d2adc7: mov rdi, rdx
    rdi = v4222;

    // 0x141d2adca: xor rdi, rax
    rdi = t5;

    // 0x141d2adcd: imul rdi, rax
    rdi = t6;

    // 0x141d2add1: mov rcx, rdi
    rcx = v4233;

    // 0x141d2add4: shr rcx, 0x3c
    rcx = t7;

    // 0x141d2add8: mov rsi, rdi
    rsi = v4233;

    // 0x141d2addb: shr rsi, 0x20
    rsi = t8;

    // 0x141d2addf: shr rsi, cl
    rsi = t9;

    // 0x141d2adec: mov r9, rdx
    r9 = v4222;

    // 0x141d2adef: mov r15, rdx
    r15 = v4222;

    // 0x141d2adf2: xor r9, r8
    r9 = t10;

    // 0x141d2adf5: imul r9, r8
    r9 = t11;

    // 0x141d2adf9: mov rcx, r9
    rcx = v4275;

    // 0x141d2adfc: shr rcx, 0x3c
    rcx = t12;

    // 0x141d2ae00: mov rdx, r9
    rdx = v4275;

    // 0x141d2ae03: shr rdx, 0x20
    rdx = t13;

    // 0x141d2ae07: shr rdx, cl
    rdx = t14;

    // 0x141d2ae0a: xor rsi, rdi
    rsi = t15;

    // 0x141d2ae0d: imul rsi, rax
    rsi = t16;

    // 0x141d2ae11: xor rdx, r9
    rdx = t17;

    // 0x141d2ae14: imul rdx, r8
    rdx = t18;

    // 0x141d2ae18: xor rsi, rdx
    rsi = t19;

    // 0x141d2ae25: add rax, rsi
    rax = t20;

    // 0x141d2ae32: mov rdi, r15
    rdi = v4266;

    // 0x141d2ae35: xor rdi, rsi
    rdi = t21;

    // 0x141d2ae38: imul rdi, rsi
    rdi = t22;

    // 0x141d2ae3c: mov rcx, rdi
    rcx = v4354;

    // 0x141d2ae3f: shr rcx, 0x3c
    rcx = t23;

    // 0x141d2ae43: mov r8, rdi
    r8 = v4354;

    // 0x141d2ae46: shr r8, 0x20
    r8 = t24;

    // 0x141d2ae4a: shr r8, cl
    r8 = t25;

    // 0x141d2ae4d: xor r8, rdi
    r8 = t26;

    // 0x141d2ae50: imul r8, rsi
    r8 = t27;

    // 0x141d2ae54: xor r8, rdx
    r8 = t28;

    // 0x141d2ae61: xor rdi, r8
    rdi = t29;

    // 0x141d2ae6e: mov r8, r15
    r8 = v4266;

    // 0x141d2ae71: xor r8, rsi
    r8 = t30;

    // 0x141d2ae74: imul r8, rsi
    r8 = t31;

    // 0x141d2ae78: mov rcx, r8
    rcx = v4421;

    // 0x141d2ae7b: shr rcx, 0x3c
    rcx = t32;

    // 0x141d2ae7f: mov r9, r8
    r9 = v4421;

    // 0x141d2ae82: shr r9, 0x20
    r9 = t33;

    // 0x141d2ae86: shr r9, cl
    r9 = t34;

    // 0x141d2ae89: xor r9, r8
    r9 = t35;

    // 0x141d2ae8c: imul r9, rsi
    r9 = t36;

    // 0x141d2ae90: xor r9, rdx
    r9 = t37;

    // 0x141d2ae9d: xor rcx, r9
    rcx = t38;

    // 0x141d2aea2: or rcx, rdi
    rcx = t39;

    // 0x141d2aea5: sete sil
    rsi = t40;

    // 0x141d2aeb3: mov r8, r15
    r8 = v4266;

    // 0x141d2aeb6: xor r8, rdi
    r8 = t41;

    // 0x141d2aeb9: imul r8, rdi
    r8 = t42;

    // 0x141d2aebd: mov rcx, r8
    rcx = v4504;

    // 0x141d2aec0: shr rcx, 0x3c
    rcx = t43;

    // 0x141d2aec4: mov r9, r8
    r9 = v4504;

    // 0x141d2aec7: shr r9, 0x20
    r9 = t44;

    // 0x141d2aecb: shr r9, cl
    r9 = t45;

    // 0x141d2aece: xor r9, r8
    r9 = t46;

    // 0x141d2aed1: imul r9, rdi
    r9 = t47;

    // 0x141d2aed5: xor r9, rdx
    r9 = t48;

    // 0x141d2aeea: sete cl
    rcx = t49;

    // 0x141d2aeed: and ecx, esi
    rcx = t50;

    // 0x141d2aeef: mov r11, rcx
    r11 = v4566;

    // 0x141d2af03: mov rdi, r14
    rdi = v3952;

    // 0x141d2af06: xor rdi, rsi
    rdi = v4586;

    // 0x141d2af0d: mov rcx, rdi
    rcx = v4597;

    // 0x141d2af14: mov rdx, rdi
    rdx = v4597;

    // 0x141d2af28: mov r9, r14
    r9 = v3952;

    // 0x141d2af2b: xor r9, r8
    r9 = v4626;

    // 0x141d2af32: mov rcx, r9
    rcx = v4637;

    // 0x141d2af39: mov r10, r9
    r10 = v4637;

    // 0x141d2af6b: mov r8, r14
    r8 = v3952;

    // 0x141d2af6e: xor r8, rdi
    r8 = v4704;

    // 0x141d2af75: mov rcx, r8
    rcx = v4715;

    // 0x141d2af7c: mov r9, r8
    r9 = v4715;

    // 0x141d2afa7: mov r9, r14
    r9 = v3952;

    // 0x141d2afae: xor r9, r8
    r9 = v4771;

    // 0x141d2afb5: mov rcx, r9
    rcx = v4793;

    // 0x141d2afbc: mov r10, r9
    r10 = v4793;

    // 0x141d2afe0: imul rax, r11
    rax = t51;

    // 0x141d2afe7: mov r10, qword ptr [rbp - 0x10]
    r10 = v2888;

    // 0x141d2affc: sub rsi, rax
    rsi = t52;

    // 0x141d2afff: imul rsi, r8
    rsi = v4884;

    // 0x141d2b00d: mov r9, r8
    r9 = v4910;

    // 0x141d2b01e: mov r8, r14
    r8 = v3952;

    // 0x141d2b021: xor r8, rdi
    r8 = v4918;

    // 0x141d2b028: mov rcx, r8
    rcx = v4929;

    // 0x141d2b02f: mov r11, r8
    r11 = v4929;

    // 0x141d2b051: add rsi, rax
    rsi = t53;

    // 0x141d2b054: mov rax, r11
    rax = v4987;

    // 0x141d2b057: sub rax, rsi
    rax = t54;

    // 0x141d2b064: add r14, rax
    r14 = t55;

    // 0x141d2b06b: add r14, rsi
    r14 = v5005;

    // 0x141d2b078: mov rdi, r15
    rdi = v4266;

    // 0x141d2b07b: xor rdi, rsi
    rdi = t56;

    // 0x141d2b07e: imul rdi, rsi
    rdi = t57;

    // 0x141d2b082: mov rcx, rdi
    rcx = v5056;

    // 0x141d2b085: shr rcx, 0x3c
    rcx = t58;

    // 0x141d2b089: mov rdx, rdi
    rdx = v5056;

    // 0x141d2b08c: shr rdx, 0x20
    rdx = t59;

    // 0x141d2b090: shr rdx, cl
    rdx = t60;

    // 0x141d2b09d: mov r10, r15
    r10 = v4266;

    // 0x141d2b0a0: xor r10, r9
    r10 = t61;

    // 0x141d2b0a3: imul r10, r9
    r10 = t62;

    // 0x141d2b0a7: mov rcx, r10
    rcx = v5096;

    // 0x141d2b0aa: shr rcx, 0x3c
    rcx = t63;

    // 0x141d2b0ae: mov rax, r10
    rax = v5096;

    // 0x141d2b0b1: shr rax, 0x20
    rax = t64;

    // 0x141d2b0b5: shr rax, cl
    rax = t65;

    // 0x141d2b0b8: xor rdx, rdi
    rdx = t66;

    // 0x141d2b0bb: imul rdx, rsi
    rdx = t67;

    // 0x141d2b0bf: xor rax, r10
    rax = t68;

    // 0x141d2b0c2: imul rax, r9
    rax = t69;

    // 0x141d2b0c6: xor rdx, rax
    rdx = t70;

    // 0x141d2b0d3: xor rsi, rdx
    rsi = t71;

    // 0x141d2b0e0: mov r10, r15
    r10 = v4266;

    // 0x141d2b0e3: mov rdi, r15
    rdi = v4266;

    // 0x141d2b0e6: xor rdi, rdx
    rdi = t72;

    // 0x141d2b0e9: imul rdi, rdx
    rdi = t73;

    // 0x141d2b0ed: mov rcx, rdi
    rcx = v5176;

    // 0x141d2b0f0: shr rcx, 0x3c
    rcx = t74;

    // 0x141d2b0f4: mov r9, rdi
    r9 = v5176;

    // 0x141d2b0f7: shr r9, 0x20
    r9 = t75;

    // 0x141d2b0fb: shr r9, cl
    r9 = t76;

    // 0x141d2b0fe: xor r9, rdi
    r9 = t77;

    // 0x141d2b101: imul r9, rdx
    r9 = t78;

    // 0x141d2b105: xor r9, rax
    r9 = t79;

    // 0x141d2b112: xor rcx, r9
    rcx = t80;

    // 0x141d2b118: mov r15, r12
    r15 = v2796;

    // 0x141d2b11f: mov r8, r13
    r8 = v3990;

    // 0x141d2b12f: sub r12, r14
    r12 = t81;

    // 0x141d2b13d: or rcx, rsi
    rcx = t82;

    // 0x141d2b140: sete dl
    rdx = t83;

    // 0x141d2b14d: mov rdi, r10
    rdi = v5165;

    // 0x141d2b150: xor rdi, rsi
    rdi = t84;

    // 0x141d2b153: imul rdi, rsi
    rdi = t85;

    // 0x141d2b157: mov rcx, rdi
    rcx = v5303;

    // 0x141d2b15a: shr rcx, 0x3c
    rcx = t86;

    // 0x141d2b15e: mov r9, rdi
    r9 = v5303;

    // 0x141d2b161: shr r9, 0x20
    r9 = t87;

    // 0x141d2b165: shr r9, cl
    r9 = t88;

    // 0x141d2b168: xor r9, rdi
    r9 = t89;

    // 0x141d2b16b: imul r9, rsi
    r9 = t90;

    // 0x141d2b172: xor r9, rax
    r9 = t91;

    // 0x141d2b187: sete sil
    rsi = t92;

    // 0x141d2b190: mov r8, rsi
    r8 = v5373;

    // 0x141d2b1a1: mov rsi, r10
    rsi = v5165;

    // 0x141d2b1a4: xor rsi, rdx
    rsi = t93;

    // 0x141d2b1a7: imul rsi, rdx
    rsi = t94;

    // 0x141d2b1ab: mov rcx, rsi
    rcx = v5404;

    // 0x141d2b1ae: shr rcx, 0x3c
    rcx = t95;

    // 0x141d2b1b2: mov rdi, rsi
    rdi = v5404;

    // 0x141d2b1b5: shr rdi, 0x20
    rdi = t96;

    // 0x141d2b1b9: shr rdi, cl
    rdi = t97;

    // 0x141d2b1bc: xor rdi, rsi
    rdi = t98;

    // 0x141d2b1bf: imul rdi, rdx
    rdi = t99;

    // 0x141d2b1c3: xor rdi, rax
    rdi = t100;

    // 0x141d2b1ca: mov rax, rdi
    rax = v5444;

    // 0x141d2b1cd: sub rax, r14
    rax = t101;

    // 0x141d2b1d0: sub rax, r12
    rax = v5464;

    // 0x141d2b1dd: add r11, rax
    r11 = t102;

    // 0x141d2b1ea: mov r10, qword ptr [rbp - 0x20]
    r10 = v3258;

    // 0x141d2b1ee: mov rax, r10
    rax = v5492;

    // 0x141d2b1f1: xor rax, rsi
    rax = t103;

    // 0x141d2b1f4: imul rax, rsi
    rax = t104;

    // 0x141d2b1f8: mov rcx, rax
    rcx = v5503;

    // 0x141d2b1fb: shr rcx, 0x3c
    rcx = t105;

    // 0x141d2b1ff: mov rdx, rax
    rdx = v5503;

    // 0x141d2b202: shr rdx, 0x20
    rdx = t106;

    // 0x141d2b206: shr rdx, cl
    rdx = t107;

    // 0x141d2b209: xor rdx, rax
    rdx = t108;

    // 0x141d2b216: mov r9, r10
    r9 = v5492;

    // 0x141d2b219: xor r9, rdi
    r9 = t109;

    // 0x141d2b21c: imul r9, rdi
    r9 = t110;

    // 0x141d2b220: mov rcx, r9
    rcx = v5550;

    // 0x141d2b223: shr rcx, 0x3c
    rcx = t111;

    // 0x141d2b227: mov rax, r9
    rax = v5550;

    // 0x141d2b22a: shr rax, 0x20
    rax = t112;

    // 0x141d2b22e: shr rax, cl
    rax = t113;

    // 0x141d2b231: imul rdx, rsi
    rdx = t114;

    // 0x141d2b235: xor rax, r9
    rax = t115;

    // 0x141d2b238: imul rax, rdi
    rax = t116;

    // 0x141d2b243: mov r8, rbx
    r8 = v4191;

    // 0x141d2b24d: add rsi, r14
    rsi = v5037;

    // 0x141d2b25a: sub rdi, rsi
    rdi = t117;

    // 0x141d2b268: xor rdx, rax
    rdx = t118;

    // 0x141d2b278: sete r15b
    r15 = t119;

    // 0x141d2b28a: mov r9, r10
    r9 = v5492;

    // 0x141d2b28d: xor r9, rdx
    r9 = t120;

    // 0x141d2b290: imul r9, rdx
    r9 = t121;

    // 0x141d2b294: mov rcx, r9
    rcx = v5680;

    // 0x141d2b297: shr rcx, 0x3c
    rcx = t122;

    // 0x141d2b29b: mov rbx, r9
    rbx = v5680;

    // 0x141d2b29e: shr rbx, 0x20
    rbx = t123;

    // 0x141d2b2a2: shr rbx, cl
    rbx = t124;

    // 0x141d2b2a5: xor rbx, r9
    rbx = t125;

    // 0x141d2b2a8: imul rbx, rdx
    rbx = t126;

    // 0x141d2b2ac: xor rbx, rax
    rbx = t127;

    // 0x141d2b2be: sete dl
    rdx = t128;

    // 0x141d2b2c1: mov r13d, edx
    r13 = t129;

    // 0x141d2b2d1: mov r9, r10
    r9 = v5492;

    // 0x141d2b2d4: xor r9, rdx
    r9 = t130;

    // 0x141d2b2d7: imul r9, rdx
    r9 = t131;

    // 0x141d2b2db: mov rcx, r9
    rcx = v5767;

    // 0x141d2b2de: shr rcx, 0x3c
    rcx = t132;

    // 0x141d2b2e2: mov rbx, r9
    rbx = v5767;

    // 0x141d2b2e5: shr rbx, 0x20
    rbx = t133;

    // 0x141d2b2e9: shr rbx, cl
    rbx = t134;

    // 0x141d2b2ec: xor rbx, r9
    rbx = t135;

    // 0x141d2b2ef: imul rbx, rdx
    rbx = t136;

    // 0x141d2b2f3: mov edx, r15d
    rdx = t137;

    // 0x141d2b2f6: and dl, r13b
    rdx = t138;

    // 0x141d2b2f9: and dl, r8b
    rdx = t139;

    // 0x141d2b2fc: xor rbx, rax
    rbx = t140;

    // 0x141d2b30f: sete r15b
    r15 = t141;

    // 0x141d2b31d: xor r10, r8
    r10 = t142;

    // 0x141d2b320: imul r10, r8
    r10 = t143;

    // 0x141d2b324: mov rcx, r10
    rcx = v5859;

    // 0x141d2b327: mov rbx, r10
    rbx = v5859;

    // 0x141d2b32a: shr rcx, 0x3c
    rcx = t144;

    // 0x141d2b32e: mov r9, r10
    r9 = v5859;

    // 0x141d2b331: shr r9, 0x20
    r9 = t145;

    // 0x141d2b335: shr r9, cl
    r9 = t146;

    // 0x141d2b338: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3818;

    // 0x141d2b33c: mov r10, qword ptr [rbp - 0x98]
    r10 = v3971;

    // 0x141d2b343: mov r13, qword ptr [rbp - 0x88]
    r13 = v4201;

    // 0x141d2b34e: xor r9, rbx
    r9 = t147;

    // 0x141d2b351: imul r9, r8
    r9 = t148;

    // 0x141d2b355: xor r9, rax
    r9 = t149;

    // 0x141d2b358: mov rax, r9
    rax = v5918;

    // 0x141d2b35b: sub rax, r14
    rax = t150;

    // 0x141d2b35e: sub rax, r12
    rax = v5927;

    // 0x141d2b361: sub rax, r11
    rax = v5935;

    // 0x141d2b364: sub rax, rdi
    rax = v5943;

    // 0x141d2b371: add r8, rax
    r8 = t151;

    // 0x141d2b374: add rsi, qword ptr [rbp - 0x60]
    rsi = t152;

    // 0x141d2b378: add rsi, rdi
    rsi = v5969;

    // 0x141d2b385: add rax, rsi
    rax = t153;

    // 0x141d2b393: mov r14, r13
    r14 = v5997;

    // 0x141d2b39a: add rax, r8
    rax = v5987;

    // 0x141d2b39d: mov r8, rax
    r8 = v6021;

    // 0x141d2b3a4: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3219;

    // 0x141d2b3ab: mov rax, r13
    rax = v6042;

    // 0x141d2b3ae: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3150;

    // 0x141d2b3b5: sub rax, rsi
    rax = t154;

    // 0x141d2b3b8: mov r10, qword ptr [rbp - 0x10]
    r10 = v4958;

    // 0x141d2b3bc: or r10, qword ptr [rbp - 0x58]
    r10 = v4864;

    // 0x141d2b3c0: mov rdx, r10
    rdx = v6058;

    // 0x141d2b3c3: imul rdx, rax
    rdx = v6048;

    // 0x141d2b3c7: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3206;

    // 0x141d2b3ce: sub rcx, rsi
    rcx = t155;

    // 0x141d2b3d1: lea rdi, [rdx + rsi]
    rdi = t156;

    // 0x141d2b3d5: sub rcx, rdx
    rcx = t157;

    // 0x141d2b3d8: sub rax, rdx
    rax = t158;

    // 0x141d2b3db: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5373;

    // 0x141d2b3df: mov r11, rbx
    r11 = v6099;

    // 0x141d2b3e2: or r11, qword ptr [rbp - 0x40]
    r11 = v5266;

    // 0x141d2b3ea: add rdi, rcx
    rdi = v6081;

    // 0x141d2b3ed: sub rax, rcx
    rax = v6091;

    // 0x141d2b3f0: mov rsi, r14
    rsi = v6008;

    // 0x141d2b3f3: or rsi, qword ptr [rbp - 0x50]
    rsi = v5629;

    // 0x141d2b3fb: add rax, rdi
    rax = v6114;

    // 0x141d2b3fe: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2794;

    // 0x141d2b41d: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3232;

    // 0x141d2b424: mov rdx, rcx
    rdx = v6185;

    // 0x141d2b427: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3163;

    // 0x141d2b42e: sub rdx, r8
    rdx = t159;

    // 0x141d2b431: imul rdx, r10
    rdx = v6191;

    // 0x141d2b435: mov rdi, rax
    rdi = v6177;

    // 0x141d2b438: sub rdi, r8
    rdi = t160;

    // 0x141d2b43b: add r8, rdx
    r8 = t161;

    // 0x141d2b43e: sub rdi, rdx
    rdi = t162;

    // 0x141d2b441: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3245;

    // 0x141d2b445: sub rdx, r8
    rdx = t163;

    // 0x141d2b44c: add r8, rdx
    r8 = v6213;

    // 0x141d2b44f: sub rdi, rdx
    rdi = v6221;

    // 0x141d2b456: add rdi, r8
    rdi = v6243;

    // 0x141d2b467: mov r12, qword ptr [rbp - 0x70]
    r12 = v2796;

    // 0x141d2b46e: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3191;

    // 0x141d2b475: sub rdx, rdi
    rdx = t164;

    // 0x141d2b482: add r8, rdx
    r8 = t165;

    // 0x141d2b485: imul r8, r10
    r8 = v6305;

    // 0x141d2b489: mov rdx, rax
    rdx = v6177;

    // 0x141d2b48c: sub rdx, rdi
    rdx = t166;

    // 0x141d2b48f: add rdi, r8
    rdi = t167;

    // 0x141d2b492: sub rdx, r8
    rdx = t168;

    // 0x141d2b495: mov r8, rcx
    r8 = v6185;

    // 0x141d2b498: sub rax, rcx
    rax = t169;

    // 0x141d2b49f: add rax, rcx
    rax = v6185;

    // 0x141d2b4a2: sub r8, rdi
    r8 = t170;

    // 0x141d2b4a9: add rdi, r8
    rdi = v6327;

    // 0x141d2b4ac: sub rdx, r8
    rdx = v6335;

    // 0x141d2b4b3: add rdx, rdi
    rdx = v6377;

    // 0x141d2b4da: mov cl, byte ptr [rbp - 2]
    rcx = t171;

    // 0x141d2b4dd: or cl, r8b
    rcx = t171;

    // 0x141d2b4e0: and cl, dl
    rcx = t172;

    // 0x141d2b4e2: mov edx, ecx
    rdx = t173;

    // 0x141d2b4e4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3952;

    // 0x141d2b4e8: add rcx, rdi
    rcx = v6418;

    // 0x141d2b4ee: mov r8, rdx
    r8 = v6468;

    // 0x141d2b4f1: or r8, r11
    r8 = v6103;

    // 0x141d2b4ff: sub rdi, r8
    rdi = v6483;

    // 0x141d2b502: add r8, qword ptr [rbp - 0x118]
    r8 = v3099;

    // 0x141d2b50d: add r8, rdi
    r8 = v6499;

    // 0x141d2b51e: mov r8, qword ptr [rbp - 0x100]
    r8 = v3284;

    // 0x141d2b536: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3271;

    // 0x141d2b550: and r15b, byte ptr [rbp - 1]
    r15 = t174;

    // 0x141d2b554: mov r8, qword ptr [rbp - 0x48]
    r8 = v2858;

    // 0x141d2b558: mov rax, qword ptr [rbp - 0x30]
    rax = v2949;

    // 0x141d2b566: mov r15d, dword ptr [rbp - 0x24]
    r15 = t175;

    // 0x141d2b571: mov r8, r12
    r8 = v6284;

    // 0x141d2b585: add rdx, rcx
    rdx = v6650;

    // 0x141d2b588: add rax, qword ptr [rbp - 0x120]
    rax = v3401;

    // 0x141d2b5b1: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3297;

    // 0x141d2b5b8: sub rax, rdi
    rax = t176;

    // 0x141d2b5c5: add rdx, rax
    rdx = t177;

    // 0x141d2b5c8: imul rdx, r10
    rdx = v6726;

    // 0x141d2b5cc: add rdx, rdi
    rdx = t178;

    // 0x141d2b5cf: sub r13, rdx
    r13 = t179;

    // 0x141d2b5e3: sub rax, rdx
    rax = t180;

    // 0x141d2b5e6: add rdx, r13
    rdx = v6738;

    // 0x141d2b5e9: sub rax, r13
    rax = v6767;

    // 0x141d2b5f6: add rdi, rax
    rdi = t181;

    // 0x141d2b5fd: add rdi, rdx
    rdi = v6775;

    // 0x141d2b618: mov r8, qword ptr [rbp - 0x10]
    r8 = v4958;

    // 0x141d2b620: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5444;

    // 0x141d2b624: sub rcx, rax
    rcx = v6840;

    // 0x141d2b631: add rdx, rcx
    rdx = t182;

    // 0x141d2b638: mov r15, rbx
    r15 = v6099;

    // 0x141d2b63b: sub r9, rax
    r9 = v5918;

    // 0x141d2b63e: sub r9, rdx
    r9 = v6866;

    // 0x141d2b64b: add rsi, r9
    rsi = t183;

    // 0x141d2b64e: add rax, qword ptr [rbp - 0x60]
    rax = v3137;

    // 0x141d2b652: add rax, rdx
    rax = v6892;

    // 0x141d2b662: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5997;

    // 0x141d2b66a: add rdx, rsi
    rdx = v6910;

    // 0x141d2b67e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4566;

    // 0x141d2b685: imul rax, rcx
    rax = t184;

    // 0x141d2b693: imul rsi, rcx
    rsi = t185;

    // 0x141d2b6a1: add rdx, rsi
    rdx = t186;

    // 0x141d2b6a4: imul rdx, qword ptr [rbp - 0x58]
    rdx = v6959;

    // 0x141d2b6a9: sub rsi, rdx
    rsi = t187;

    // 0x141d2b6b6: add rdi, rsi
    rdi = t188;

    // 0x141d2b6bd: sub rsi, rdi
    rsi = v6971;

    // 0x141d2b6ca: add r8, rsi
    r8 = t189;

    // 0x141d2b6d2: sub rsi, r8
    rsi = v6993;

    // 0x141d2b6d5: mov r9, rsi
    r9 = v7015;

    // 0x141d2b6dc: sub rsi, r9
    rsi = v7015;

    // 0x141d2b6e9: add r10, rsi
    r10 = t190;

    // 0x141d2b6f1: sub rsi, r10
    rsi = v7029;

    // 0x141d2b6fe: add r11, rsi
    r11 = t191;

    // 0x141d2b705: add rax, qword ptr [rbp - 0x110]
    rax = t192;

    // 0x141d2b70c: add rax, rdx
    rax = t193;

    // 0x141d2b70f: add rax, rdi
    rax = v7081;

    // 0x141d2b712: add rax, r8
    rax = v7089;

    // 0x141d2b715: add rax, r9
    rax = v7097;

    // 0x141d2b718: add rax, r10
    rax = v7105;

    // 0x141d2b71b: add rax, r11
    rax = v7113;

    // 0x141d2b728: add rcx, rax
    rcx = t194;

    // 0x141d2b72b: add rcx, qword ptr [rbp - 0x20]
    rcx = t195;

    // 0x141d2b72f: mov r12, r14
    r12 = v6151;

    // 0x141d2b739: pop rbp
    rbp = v2057;

    // 0x1403e858e: mov rsp, r12
    rsp = v7147;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6143;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6263;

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
    r9 = v6397;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6511;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6357;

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
    rdx = v6805;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e859e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t196;
    *(uint8_t*)0x7fff001fee4e = t197;
    *(uint8_t*)0x7fff001fee4d = t198;
    *(uint8_t*)0x7fff001fee4c = t199;
    *(uint8_t*)0x7fff001fee4b = t200;
    *(uint8_t*)0x7fff001fee4a = t201;
    *(uint8_t*)0x7fff001fee49 = t202;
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
    *(uint8_t*)0x7fff001fee77 = t203;
    *(uint8_t*)0x7fff001fee76 = t204;
    *(uint8_t*)0x7fff001fee75 = t205;
    *(uint8_t*)0x7fff001fee74 = t206;
    *(uint8_t*)0x7fff001fee73 = t207;
    *(uint8_t*)0x7fff001fee72 = t208;
    *(uint8_t*)0x7fff001fee71 = t209;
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
    *(uint8_t*)0x7fff001fee97 = t210;
    *(uint8_t*)0x7fff001fee96 = t211;
    *(uint8_t*)0x7fff001fee95 = t212;
    *(uint8_t*)0x7fff001fee94 = t213;
    *(uint8_t*)0x7fff001fee93 = t214;
    *(uint8_t*)0x7fff001fee92 = t215;
    *(uint8_t*)0x7fff001fee91 = t216;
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
    *(uint8_t*)0x7fff001feecf = t217;
    *(uint8_t*)0x7fff001feece = t218;
    *(uint8_t*)0x7fff001feecd = t219;
    *(uint8_t*)0x7fff001feecc = t220;
    *(uint8_t*)0x7fff001feecb = t221;
    *(uint8_t*)0x7fff001feeca = t222;
    *(uint8_t*)0x7fff001feec9 = t223;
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
    *(uint8_t*)0x7fff001fee27 = t224;
    *(uint8_t*)0x7fff001fee26 = t225;
    *(uint8_t*)0x7fff001fee25 = t226;
    *(uint8_t*)0x7fff001fee24 = t227;
    *(uint8_t*)0x7fff001fee23 = t228;
    *(uint8_t*)0x7fff001fee22 = t229;
    *(uint8_t*)0x7fff001fee21 = t230;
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
    *(uint8_t*)0x7fff001fef2f = t231;
    *(uint8_t*)0x7fff001fef2e = t232;
    *(uint8_t*)0x7fff001fef2d = t233;
    *(uint8_t*)0x7fff001fef2c = t234;
    *(uint8_t*)0x7fff001fef2b = t235;
    *(uint8_t*)0x7fff001fef2a = t236;
    *(uint8_t*)0x7fff001fef29 = t237;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t238;
    *(uint8_t*)0x7fff001fef3e = t239;
    *(uint8_t*)0x7fff001fef3d = t240;
    *(uint8_t*)0x7fff001fef3c = t241;
    *(uint8_t*)0x7fff001fef3b = t242;
    *(uint8_t*)0x7fff001fef3a = t243;
    *(uint8_t*)0x7fff001fef39 = t244;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t245;
    *(uint8_t*)0x7fff001fef46 = t246;
    *(uint8_t*)0x7fff001fef45 = t247;
    *(uint8_t*)0x7fff001fef44 = t248;
    *(uint8_t*)0x7fff001fef43 = t249;
    *(uint8_t*)0x7fff001fef42 = t250;
    *(uint8_t*)0x7fff001fef41 = t251;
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
    *(uint8_t*)0x7fff001fef67 = t252;
    *(uint8_t*)0x7fff001fef66 = t253;
    *(uint8_t*)0x7fff001fef65 = t254;
    *(uint8_t*)0x7fff001fef64 = t255;
    *(uint8_t*)0x7fff001fef63 = t256;
    *(uint8_t*)0x7fff001fef62 = t257;
    *(uint8_t*)0x7fff001fef61 = t258;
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
    *(uint8_t*)0x7fff001fef97 = t259;
    *(uint8_t*)0x7fff001fef96 = t260;
    *(uint8_t*)0x7fff001fef95 = t261;
    *(uint8_t*)0x7fff001fef94 = t262;
    *(uint8_t*)0x7fff001fef93 = t263;
    *(uint8_t*)0x7fff001fef92 = t264;
    *(uint8_t*)0x7fff001fef91 = t265;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t266;
    *(uint8_t*)0x7fff001fef9e = t267;
    *(uint8_t*)0x7fff001fef9d = t268;
    *(uint8_t*)0x7fff001fef9c = t269;
    *(uint8_t*)0x7fff001fef9b = t270;
    *(uint8_t*)0x7fff001fef9a = t271;
    *(uint8_t*)0x7fff001fef99 = t272;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t273;
    *(uint8_t*)0x7fff001fefb6 = t274;
    *(uint8_t*)0x7fff001fefb5 = t275;
    *(uint8_t*)0x7fff001fefb4 = t276;
    *(uint8_t*)0x7fff001fefb3 = t277;
    *(uint8_t*)0x7fff001fefb2 = t278;
    *(uint8_t*)0x7fff001fefb1 = t279;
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

    // 0x1403c280f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14269732f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142697340: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d2a8da: push rbp
    *(uint8_t*)0x7fff001fee37 = t252;
    *(uint8_t*)0x7fff001fee36 = t253;
    *(uint8_t*)0x7fff001fee35 = t254;
    *(uint8_t*)0x7fff001fee34 = t255;
    *(uint8_t*)0x7fff001fee33 = t256;
    *(uint8_t*)0x7fff001fee32 = t257;
    *(uint8_t*)0x7fff001fee31 = t258;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d2a935: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xb17811aa9787c69c;

    // 0x141d2a93c: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2858;

    // 0x141d2a94d: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x870a61862dd9e6e;

    // 0x141d2a954: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2888;

    // 0x141d2a962: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x870a61862dd9e6d;

    // 0x141d2a968: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141d2a982: cmp r12, r8
    *(bytes<0>*)<sym> = 0x7dde5bf62480b512;

    // 0x141d2a9b0: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2949;

    // 0x141d2a9da: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0xd2;
    *(uint8_t*)0x7fff001fed56 = 0x9e;
    *(uint8_t*)0x7fff001fed55 = 0x8;
    *(uint8_t*)0x7fff001fed54 = 0x68;
    *(uint8_t*)0x7fff001fed53 = 0xa4;
    *(uint8_t*)0x7fff001fed52 = 0x69;
    *(uint8_t*)0x7fff001fed51 = 0xc9;
    *(uint64_t*)0x7fff001fed50 = v3044;

    // 0x141d2a9e7: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x97;
    *(uint8_t*)0x7fff001fed3e = 0xff;
    *(uint8_t*)0x7fff001fed3d = 0x96;
    *(uint8_t*)0x7fff001fed3c = 0xdb;
    *(uint8_t*)0x7fff001fed3b = 0x7f;
    *(uint8_t*)0x7fff001fed3a = 0xba;
    *(uint8_t*)0x7fff001fed39 = 0x31;
    *(uint64_t*)0x7fff001fed38 = v3034;

    // 0x141d2aa0c: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf2;
    *(uint64_t*)0x7fff001fed18 = v3099;

    // 0x141d2aa16: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2794;

    // 0x141d2aa20: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x83;
    *(uint8_t*)0x7fff001fedd6 = 0xd0;
    *(uint8_t*)0x7fff001fedd5 = 0xa4;
    *(uint8_t*)0x7fff001fedd4 = 0x2c;
    *(uint8_t*)0x7fff001fedd3 = 0xc;
    *(uint8_t*)0x7fff001fedd2 = 0x9a;
    *(uint8_t*)0x7fff001fedd1 = 0x4c;
    *(uint64_t*)0x7fff001fedd0 = v3137;

    // 0x141d2aa28: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t280;
    *(uint8_t*)0x7fff001fed7e = t281;
    *(uint8_t*)0x7fff001fed7d = t282;
    *(uint8_t*)0x7fff001fed7c = t283;
    *(uint8_t*)0x7fff001fed7b = t284;
    *(uint8_t*)0x7fff001fed7a = t285;
    *(uint8_t*)0x7fff001fed79 = t286;
    *(uint64_t*)0x7fff001fed78 = v3150;

    // 0x141d2aa33: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t287;
    *(uint8_t*)0x7fff001fed5e = t288;
    *(uint8_t*)0x7fff001fed5d = t289;
    *(uint8_t*)0x7fff001fed5c = t290;
    *(uint8_t*)0x7fff001fed5b = t291;
    *(uint8_t*)0x7fff001fed5a = t292;
    *(uint8_t*)0x7fff001fed59 = t293;
    *(uint64_t*)0x7fff001fed58 = v3163;

    // 0x141d2aa45: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v3178;

    // 0x141d2aa53: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t294;
    *(uint8_t*)0x7fff001fed4e = t295;
    *(uint8_t*)0x7fff001fed4d = t296;
    *(uint8_t*)0x7fff001fed4c = t297;
    *(uint8_t*)0x7fff001fed4b = t298;
    *(uint8_t*)0x7fff001fed4a = t299;
    *(uint8_t*)0x7fff001fed49 = t300;
    *(uint64_t*)0x7fff001fed48 = v3191;

    // 0x141d2aa68: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t301;
    *(uint8_t*)0x7fff001fed76 = t302;
    *(uint8_t*)0x7fff001fed75 = t303;
    *(uint8_t*)0x7fff001fed74 = t304;
    *(uint8_t*)0x7fff001fed73 = t305;
    *(uint8_t*)0x7fff001fed72 = t306;
    *(uint8_t*)0x7fff001fed71 = t307;
    *(uint64_t*)0x7fff001fed70 = v3206;

    // 0x141d2aa76: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t308;
    *(uint8_t*)0x7fff001fed86 = t309;
    *(uint8_t*)0x7fff001fed85 = t310;
    *(uint8_t*)0x7fff001fed84 = t311;
    *(uint8_t*)0x7fff001fed83 = t312;
    *(uint8_t*)0x7fff001fed82 = t313;
    *(uint8_t*)0x7fff001fed81 = t314;
    *(uint64_t*)0x7fff001fed80 = v3219;

    // 0x141d2aa84: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t315;
    *(uint8_t*)0x7fff001fed66 = t316;
    *(uint8_t*)0x7fff001fed65 = t317;
    *(uint8_t*)0x7fff001fed64 = t318;
    *(uint8_t*)0x7fff001fed63 = t319;
    *(uint8_t*)0x7fff001fed62 = t320;
    *(uint8_t*)0x7fff001fed61 = t321;
    *(uint64_t*)0x7fff001fed60 = v3232;

    // 0x141d2aa92: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t322;
    *(uint8_t*)0x7fff001fedfe = t323;
    *(uint8_t*)0x7fff001fedfd = t324;
    *(uint8_t*)0x7fff001fedfc = t325;
    *(uint8_t*)0x7fff001fedfb = t326;
    *(uint8_t*)0x7fff001fedfa = t327;
    *(uint8_t*)0x7fff001fedf9 = t328;
    *(uint64_t*)0x7fff001fedf8 = v3245;

    // 0x141d2aa9d: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t329;
    *(uint8_t*)0x7fff001fee16 = t330;
    *(uint8_t*)0x7fff001fee15 = t331;
    *(uint8_t*)0x7fff001fee14 = t332;
    *(uint8_t*)0x7fff001fee13 = t333;
    *(uint8_t*)0x7fff001fee12 = t334;
    *(uint8_t*)0x7fff001fee11 = t335;
    *(uint64_t*)0x7fff001fee10 = v3258;

    // 0x141d2aaa8: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3271;

    // 0x141d2aab6: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3284;

    // 0x141d2aac4: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t336;
    *(uint8_t*)0x7fff001fed06 = t337;
    *(uint8_t*)0x7fff001fed05 = t338;
    *(uint8_t*)0x7fff001fed04 = t339;
    *(uint8_t*)0x7fff001fed03 = t340;
    *(uint8_t*)0x7fff001fed02 = t341;
    *(uint8_t*)0x7fff001fed01 = t342;
    *(uint64_t*)0x7fff001fed00 = v3297;

    // 0x141d2aad5: mov qword ptr [r9 + rdi], r8
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x7f;
    *(uint8_t*)0x7fff001ff034 = 0xff;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x1f;
    *(uint8_t*)0x7fff001ff031 = 0xf2;
    *(uint64_t*)0x7fff001ff030 = v3118;

    // 0x141d2ab10: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0xa8;
    *(uint8_t*)0x7fff001fed46 = 0x3d;
    *(uint8_t*)0x7fff001fed45 = 0x67;
    *(uint8_t*)0x7fff001fed44 = 0xc0;
    *(uint8_t*)0x7fff001fed43 = 0x5b;
    *(uint8_t*)0x7fff001fed42 = 0x14;
    *(uint8_t*)0x7fff001fed41 = 0x20;
    *(uint64_t*)0x7fff001fed40 = v3374;

    // 0x141d2ab27: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3401;

    // 0x141d2ab32: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3420;

    // 0x141d2ab51: movdqu xmmword ptr [r8 + rdi], xmm0
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint128_t*)0x7fff001ff020 = 0x0;

    // 0x141d2ab9a: mov dword ptr [r8 + rdi], ebx
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint8_t*)0x7fff001ff048 = 0x2;
    *(uint32_t*)0x7fff001ff048 = 0x2;

    // 0x141d2abe1: mov dword ptr [r8 + rdi], ebx
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint32_t*)0x7fff001ff040 = 0x0;

    // 0x141d2ac25: mov dword ptr [r8 + rdi], ecx
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x1;
    *(uint32_t*)0x7fff001ff038 = 0x1;

    // 0x141d2ac9c: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3818;

    // 0x141d2ad2a: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3971;

    // 0x141d2ad78: cmp rcx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d2ad80: cmp r11, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d2ad98: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0xc7;
    *(uint8_t*)0x7fff001fed8e = 0x76;
    *(uint8_t*)0x7fff001fed8d = 0xea;
    *(uint8_t*)0x7fff001fed8c = 0x95;
    *(uint8_t*)0x7fff001fed8b = 0x33;
    *(uint8_t*)0x7fff001fed8a = 0xc5;
    *(uint8_t*)0x7fff001fed89 = 0xc3;
    *(uint64_t*)0x7fff001fed88 = v4153;

    // 0x141d2adb2: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = v1039;
    *(uint8_t*)0x7fff001fedae = v1037;
    *(uint8_t*)0x7fff001fedad = v1035;
    *(uint8_t*)0x7fff001fedac = v1033;
    *(uint8_t*)0x7fff001fedab = v1031;
    *(uint8_t*)0x7fff001fedaa = v1029;
    *(uint8_t*)0x7fff001feda9 = v1027;
    *(uint64_t*)0x7fff001feda8 = v4201;

    // 0x141d2aee2: cmp r9, rcx
    *(bytes<0>*)<sym> = t343;

    // 0x141d2aeed: and ecx, esi
    *(bytes<0>*)<sym> = t344;

    // 0x141d2aef2: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t345;
    *(uint8_t*)0x7fff001fed96 = t346;
    *(uint8_t*)0x7fff001fed95 = t347;
    *(uint8_t*)0x7fff001fed94 = t348;
    *(uint8_t*)0x7fff001fed93 = t349;
    *(uint8_t*)0x7fff001fed92 = t350;
    *(uint8_t*)0x7fff001fed91 = t351;
    *(uint64_t*)0x7fff001fed90 = v4566;

    // 0x141d2afaa: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3952;

    // 0x141d2afee: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4864;

    // 0x141d2b010: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141d2b03c: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4958;

    // 0x141d2b04a: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0xf;
    *(uint8_t*)0x7fff001feda6 = 0xb0;
    *(uint8_t*)0x7fff001feda5 = 0x14;
    *(uint8_t*)0x7fff001feda4 = 0x3d;
    *(uint8_t*)0x7fff001feda3 = 0x63;
    *(uint8_t*)0x7fff001feda2 = 0x5e;
    *(uint8_t*)0x7fff001feda1 = 0x2e;
    *(uint64_t*)0x7fff001feda0 = v4987;

    // 0x141d2b11b: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x64;
    *(uint8_t*)0x7fff001fedc6 = 0x3f;
    *(uint8_t*)0x7fff001fedc5 = 0x20;
    *(uint8_t*)0x7fff001fedc4 = 0x5f;
    *(uint8_t*)0x7fff001fedc3 = 0xc8;
    *(uint8_t*)0x7fff001fedc2 = 0x7b;
    *(uint8_t*)0x7fff001fedc1 = 0xcb;
    *(uint64_t*)0x7fff001fedc0 = v2796;

    // 0x141d2b135: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5266;

    // 0x141d2b17f: cmp r9, rcx
    *(bytes<0>*)<sym> = t352;

    // 0x141d2b193: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5373;

    // 0x141d2b1c6: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t353;
    *(uint8_t*)0x7fff001fedbe = t354;
    *(uint8_t*)0x7fff001fedbd = t355;
    *(uint8_t*)0x7fff001fedbc = t356;
    *(uint8_t*)0x7fff001fedbb = t357;
    *(uint8_t*)0x7fff001fedba = t358;
    *(uint8_t*)0x7fff001fedb9 = t359;
    *(uint64_t*)0x7fff001fedb8 = v5444;

    // 0x141d2b260: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5629;

    // 0x141d2b275: cmp rdx, rcx
    *(bytes<0>*)<sym> = t360;

    // 0x141d2b27c: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = t361;
    *(uint8_t*)0x7fff001fee2f = t361;

    // 0x141d2b2bb: cmp rbx, rcx
    *(bytes<0>*)<sym> = t362;

    // 0x141d2b2c1: mov r13d, edx
    *(bytes<0>*)<sym> = t363;

    // 0x141d2b2c4: mov dword ptr [rbp - 0x24], edx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = t364;
    *(uint32_t*)0x7fff001fee0c = t363;

    // 0x141d2b2f3: mov edx, r15d
    *(bytes<0>*)<sym> = t365;

    // 0x141d2b30c: cmp rbx, rcx
    *(bytes<0>*)<sym> = t366;

    // 0x141d2b34a: mov qword ptr [r10 + rcx], r13
    *(uint8_t*)0x7fff001ff00f = v1039;
    *(uint8_t*)0x7fff001ff00e = v1037;
    *(uint8_t*)0x7fff001ff00d = v1035;
    *(uint8_t*)0x7fff001ff00c = v1033;
    *(uint8_t*)0x7fff001ff00b = v1031;
    *(uint8_t*)0x7fff001ff00a = v1029;
    *(uint8_t*)0x7fff001ff009 = v1027;
    *(uint64_t*)0x7fff001ff008 = v5894;

    // 0x141d2b396: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5997;

    // 0x141d2b3a0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t367;
    *(uint8_t*)0x7fff001fee16 = t368;
    *(uint8_t*)0x7fff001fee15 = t369;
    *(uint8_t*)0x7fff001fee14 = t370;
    *(uint8_t*)0x7fff001fee13 = t371;
    *(uint8_t*)0x7fff001fee12 = t372;
    *(uint8_t*)0x7fff001fee11 = t373;
    *(uint64_t*)0x7fff001fee10 = v6021;

    // 0x141d2b405: mov qword ptr [r14], r8
    *(uint8_t*)0x7fff001fee47 = t374;
    *(uint8_t*)0x7fff001fee46 = t375;
    *(uint8_t*)0x7fff001fee45 = t376;
    *(uint8_t*)0x7fff001fee44 = t377;
    *(uint8_t*)0x7fff001fee43 = t378;
    *(uint8_t*)0x7fff001fee42 = t379;
    *(uint8_t*)0x7fff001fee41 = t380;
    *(uint64_t*)0x7fff001fee40 = v6029;

    // 0x141d2b408: mov qword ptr [r14 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t381;
    *(uint8_t*)0x7fff001fee4e = t382;
    *(uint8_t*)0x7fff001fee4d = t383;
    *(uint8_t*)0x7fff001fee4c = t384;
    *(uint8_t*)0x7fff001fee4b = t385;
    *(uint8_t*)0x7fff001fee4a = t386;
    *(uint8_t*)0x7fff001fee49 = t387;
    *(uint64_t*)0x7fff001fee48 = v6143;

    // 0x141d2b459: mov qword ptr [r14 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t388;
    *(uint8_t*)0x7fff001fee76 = t389;
    *(uint8_t*)0x7fff001fee75 = t390;
    *(uint8_t*)0x7fff001fee74 = t391;
    *(uint8_t*)0x7fff001fee73 = t392;
    *(uint8_t*)0x7fff001fee72 = t393;
    *(uint8_t*)0x7fff001fee71 = t394;
    *(uint64_t*)0x7fff001fee70 = v6263;

    // 0x141d2b4b6: mov qword ptr [r14 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t395;
    *(uint8_t*)0x7fff001fef2e = t396;
    *(uint8_t*)0x7fff001fef2d = t397;
    *(uint8_t*)0x7fff001fef2c = t398;
    *(uint8_t*)0x7fff001fef2b = t399;
    *(uint8_t*)0x7fff001fef2a = t400;
    *(uint8_t*)0x7fff001fef29 = t401;
    *(uint64_t*)0x7fff001fef28 = v6397;

    // 0x141d2b4e2: mov edx, ecx
    *(bytes<0>*)<sym> = t402;

    // 0x141d2b510: mov qword ptr [r14 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xf2;
    *(uint64_t*)0x7fff001fef30 = v6511;

    // 0x141d2b517: mov qword ptr [r14 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t403;
    *(uint8_t*)0x7fff001fef66 = t404;
    *(uint8_t*)0x7fff001fef65 = t405;
    *(uint8_t*)0x7fff001fef64 = t406;
    *(uint8_t*)0x7fff001fef63 = t407;
    *(uint8_t*)0x7fff001fef62 = t408;
    *(uint8_t*)0x7fff001fef61 = t409;
    *(uint64_t*)0x7fff001fef60 = v6357;

    // 0x141d2b566: mov r15d, dword ptr [rbp - 0x24]
    *(bytes<0>*)<sym> = t363;

    // 0x141d2b596: mov qword ptr [r14 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v6675;

    // 0x141d2b59d: mov qword ptr [r14 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v6667;

    // 0x141d2b600: mov qword ptr [r14 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t410;
    *(uint8_t*)0x7fff001fefb6 = t411;
    *(uint8_t*)0x7fff001fefb5 = t412;
    *(uint8_t*)0x7fff001fefb4 = t413;
    *(uint8_t*)0x7fff001fefb3 = t414;
    *(uint8_t*)0x7fff001fefb2 = t415;
    *(uint8_t*)0x7fff001fefb1 = t416;
    *(uint64_t*)0x7fff001fefb0 = v6805;

    // 0x141d2b66d: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x92;
    *(uint8_t*)0x7fff001fefde = 0x4f;
    *(uint8_t*)0x7fff001fefdd = 0x20;
    *(uint8_t*)0x7fff001fefdc = 0x70;
    *(uint8_t*)0x7fff001fefdb = 0x30;
    *(uint8_t*)0x7fff001fefda = 0xec;
    *(uint8_t*)0x7fff001fefd9 = 0x17;
    *(uint64_t*)0x7fff001fefd8 = v6924;

    // 0x1403e8591: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x85;
    *(uint64_t*)0x7fff001fee38 = 0x1403e8596;

    // 0x1403e859e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x85;
    *(uint64_t*)0x7fff001feff8 = 0x1403e85a2;

    // 0x17f4: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff2f0 = 0x50;
```
