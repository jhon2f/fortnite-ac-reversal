# Devirtualized pseudocode — chain driver_14049f8fc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049f8fc` |
| seed | `0xc40ba1378afe0046` |
| insns_emulated | `859` |
| expected_insns | `715` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 753 |
| raw mem_writes | 1186 |
| stmts after lifting | 1939 |
| constant-only writes before fold | 1174 |
| constant-only writes after fold  | 1174 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 631 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x21ad7d4647644a01
   r13 = 0x0
   rsp = 0x7fff001fee10
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3167)
    t2 = zext<?>(v3170)
    t3 = (v3178 >> 0x1a)
    t4 = concat(0x0, ((v3207 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v3215)
    t6 = (v3224 << 0x1a)
    t7 = (v3171 | v3226)
    t8 = (v3240 >> 0x34)
    t9 = concat(0x0, ((v3261 == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3265)
   t11 = zext<?>(v3273)
   t12 = (v3282 & v3233)
   t13 = (v3274 << 0x34)
   t14 = (v3284 | v3291)
   t15 = (v2890 - v3298)
   t16 = (v3425 ^ v3423)
   t17 = (v3427 * v3423)
   t18 = (v3438 >> 0x3c)
   t19 = (v3447 >> 0x20)
   t20 = (v3449 >> (zext<64>(extract<7:0>(v3440)) & 0x3f))
   t21 = (v3456 ^ v3434)
   t22 = (v3472 ^ v3470)
   t23 = (v3474 * v3470)
   t24 = (v3485 >> 0x3c)
   t25 = (v3494 >> 0x20)
   t26 = (v3496 >> (zext<64>(extract<7:0>(v3487)) & 0x3f))
   t27 = (v3463 * v3423)
   t28 = (v3503 ^ v3481)
   t29 = (v3514 * v3470)
   t30 = (v3521 ^ v3510)
   t31 = (v3534 ^ v3532)
   t32 = (v3536 * v3532)
   t33 = (v3547 >> 0x3c)
   t34 = (v3556 >> 0x20)
   t35 = (v3558 >> (zext<64>(extract<7:0>(v3549)) & 0x3f))
   t36 = (v3572 + v3525)
   t37 = (v3565 ^ v3543)
   t38 = (v3582 * v3532)
   t39 = (v3589 ^ v3510)
   t40 = (v3600 ^ v3593)
   t41 = (v3611 ^ v3609)
   t42 = (v3613 * v3609)
   t43 = (v3624 >> 0x3c)
   t44 = (v3633 >> 0x20)
   t45 = (v3635 >> (zext<64>(extract<7:0>(v3626)) & 0x3f))
   t46 = (v3642 ^ v3620)
   t47 = (v3649 * v3609)
   t48 = (v3656 ^ v3510)
   t49 = (v3667 ^ v3660)
   t50 = (v3669 | v3602)
   t51 = concat(0x0, ((v3699 == 1) ? 0x1 : 0x0))
   t52 = (v2968 ^ v3703)
   t53 = (v3705 * v3703)
   t54 = (v3716 >> 0x3c)
   t55 = (v3725 >> 0x20)
   t56 = (v3727 >> (zext<64>(extract<7:0>(v3718)) & 0x3f))
   t57 = (v3734 ^ v3712)
   t58 = (v3741 * v3703)
   t59 = (v3748 ^ v3510)
   t60 = concat(0x0, ((v3767 == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v3773)
   t62 = (v3574 * v3781)
   t63 = (v4094 - v4053)
   t64 = (v4203 - v4210)
   t65 = (v4226 + v4218)
   t66 = (v4252 ^ v4248)
   t67 = (v4254 * v4248)
   t68 = (v4265 >> 0x3c)
   t69 = (v4274 >> 0x20)
   t70 = (v4276 >> (zext<64>(extract<7:0>(v4267)) & 0x3f))
   t71 = (v4283 ^ v4261)
   t72 = (v4299 ^ v4297)
   t73 = (v4301 * v4297)
   t74 = (v4312 >> 0x3c)
   t75 = (v4321 >> 0x20)
   t76 = (v4323 >> (zext<64>(extract<7:0>(v4314)) & 0x3f))
   t77 = (v4290 * v4248)
   t78 = (v4330 ^ v4308)
   t79 = (v4341 * v4297)
   t80 = (v4337 ^ v4348)
   t81 = (v4361 ^ v4359)
   t82 = (v4363 * v4359)
   t83 = (v4374 >> 0x3c)
   t84 = (v4383 >> 0x20)
   t85 = (v4385 >> (zext<64>(extract<7:0>(v4376)) & 0x3f))
   t86 = (v4399 ^ v4352)
   t87 = (v4392 ^ v4370)
   t88 = (v4408 * v4359)
   t89 = (v4415 ^ v4348)
   t90 = (v4426 ^ v4419)
   t91 = (v4428 | v4401)
   t92 = (v4444 ^ v4442)
   t93 = (v4446 * v4442)
   t94 = (v4457 >> 0x3c)
   t95 = (v4466 >> 0x20)
   t96 = (v4468 >> (zext<64>(extract<7:0>(v4459)) & 0x3f))
   t97 = (v4475 ^ v4453)
   t98 = (v4482 * v4442)
   t99 = (v4489 ^ v4348)
  t100 = (v4500 ^ v4493)
  t101 = (v4520 - v4240)
  t102 = (v4502 | v4435)
  t103 = concat(0x0, ((v4559 == 1) ? 0x1 : 0x0))
  t104 = (v4572 ^ v4570)
  t105 = (v4574 * v4570)
  t106 = (v4585 >> 0x3c)
  t107 = (v4605 >> 0x20)
  t108 = (v4607 >> (zext<64>(extract<7:0>(v4587)) & 0x3f))
  t109 = (v4614 ^ v4581)
  t110 = (v4621 * v4570)
  t111 = (v4628 ^ v4348)
  t112 = (v4650 - v4240)
  t113 = (v4670 * v2955)
  t114 = (v4678 ^ v4676)
  t115 = (v4680 * v4676)
  t116 = (v4691 >> 0x3c)
  t117 = (v4700 >> 0x20)
  t118 = (v4702 >> (zext<64>(extract<7:0>(v4693)) & 0x3f))
  t119 = (v4716 + v4660)
  t120 = (v4709 ^ v4687)
  t121 = (v4726 * v4676)
  t122 = (v4739 ^ v4737)
  t123 = (v4741 * v4737)
  t124 = (v4752 >> 0x3c)
  t125 = (v4761 >> 0x20)
  t126 = (v4763 >> (zext<64>(extract<7:0>(v4754)) & 0x3f))
  t127 = (v4770 ^ v4748)
  t128 = (v4777 * v4737)
  t129 = (v4733 ^ v4784)
  t130 = (v4797 ^ v4795)
  t131 = (v4799 * v4795)
  t132 = (v4810 >> 0x3c)
  t133 = (v4819 >> 0x20)
  t134 = (v4821 >> (zext<64>(extract<7:0>(v4812)) & 0x3f))
  t135 = (v4835 ^ v4788)
  t136 = (v4828 ^ v4806)
  t137 = (v4844 * v4795)
  t138 = (v4851 ^ v4784)
  t139 = (v4862 ^ v4855)
  t140 = (v4864 | v4837)
  t141 = (v4880 ^ v4878)
  t142 = (v4882 * v4878)
  t143 = (v4893 >> 0x3c)
  t144 = (v4902 >> 0x20)
  t145 = (v4904 >> (zext<64>(extract<7:0>(v4895)) & 0x3f))
  t146 = (v4911 ^ v4889)
  t147 = (v4918 * v4878)
  t148 = (v4925 ^ v4784)
  t149 = (v4936 ^ v4929)
  t150 = (v4972 - v4964)
  t151 = (v4938 | v4871)
  t152 = concat(0x0, ((v5000 == 1) ? 0x1 : 0x0))
  t153 = (v4672 ^ v5011)
  t154 = (v5013 * v5011)
  t155 = (v5024 >> 0x3c)
  t156 = (v5033 >> 0x20)
  t157 = (v5035 >> (zext<64>(extract<7:0>(v5026)) & 0x3f))
  t158 = (v5042 ^ v5020)
  t159 = (v5049 * v5011)
  t160 = (v5056 ^ v4784)
  t161 = (v5067 - v4240)
  t162 = (v5101 + v5093)
  t163 = (v4964 + v2805)
  t164 = (v5127 + v5119)
  t165 = (v5171 - v5173)
  t166 = (v5175 - v5164)
  t167 = (v5191 + v5183)
  t168 = (v5298 - v5300)
  t169 = (v5335 * v5355)
  t170 = (v5485 + v2996)
  t171 = (v5526 + v5522)
  t172 = concat(extract<63:8>(v5528), 0x1)
  t173 = (v5572 - v5574)
  t174 = (v5574 + v5593)
  t175 = (v5576 - v5593)
  t176 = (v5613 - v5597)
  t177 = (v5696 * v5666)
  t178 = -(v5666)
  t179 = (v5740 + v5732)
  t180 = (v5934 - v5927)
  t181 = (v5967 + v4632)
  t182 = (v6011 + v6003)
  t183 = (v6070 * v6072)
  t184 = (v6078 * v6072)
  t185 = (v6093 + v6080)
  t186 = (v6117 + v6107)
  t187 = (v6139 + v6131)
  t188 = (v6161 + v6153)
  t189 = (v6074 + v2970)
  t190 = (v6215 + v6207)
  t191 = (v6217 + v5141)
  t192 = extract<63:56>(v2048)
  t193 = extract<55:48>(v2048)
  t194 = extract<47:40>(v2048)
  t195 = extract<39:32>(v2048)
  t196 = extract<31:24>(v2048)
  t197 = extract<23:16>(v2048)
  t198 = extract<15:8>(v2048)
  t199 = extract<63:56>(v2050)
  t200 = extract<55:48>(v2050)
  t201 = extract<47:40>(v2050)
  t202 = extract<39:32>(v2050)
  t203 = extract<31:24>(v2050)
  t204 = extract<23:16>(v2050)
  t205 = extract<15:8>(v2050)
  t206 = extract<63:56>(v2054)
  t207 = extract<55:48>(v2054)
  t208 = extract<47:40>(v2054)
  t209 = extract<39:32>(v2054)
  t210 = extract<31:24>(v2054)
  t211 = extract<23:16>(v2054)
  t212 = extract<15:8>(v2054)
  t213 = extract<63:56>(v2058)
  t214 = extract<55:48>(v2058)
  t215 = extract<47:40>(v2058)
  t216 = extract<39:32>(v2058)
  t217 = extract<31:24>(v2058)
  t218 = extract<23:16>(v2058)
  t219 = extract<15:8>(v2058)
  t220 = extract<63:56>(v2056)
  t221 = extract<55:48>(v2056)
  t222 = extract<47:40>(v2056)
  t223 = extract<39:32>(v2056)
  t224 = extract<31:24>(v2056)
  t225 = extract<23:16>(v2056)
  t226 = extract<15:8>(v2056)
  t227 = extract<63:56>(v2051)
  t228 = extract<55:48>(v2051)
  t229 = extract<47:40>(v2051)
  t230 = extract<39:32>(v2051)
  t231 = extract<31:24>(v2051)
  t232 = extract<23:16>(v2051)
  t233 = extract<15:8>(v2051)
  t234 = extract<63:56>(v2053)
  t235 = extract<55:48>(v2053)
  t236 = extract<47:40>(v2053)
  t237 = extract<39:32>(v2053)
  t238 = extract<31:24>(v2053)
  t239 = extract<23:16>(v2053)
  t240 = extract<15:8>(v2053)
  t241 = extract<63:56>(v2055)
  t242 = extract<55:48>(v2055)
  t243 = extract<47:40>(v2055)
  t244 = extract<39:32>(v2055)
  t245 = extract<31:24>(v2055)
  t246 = extract<23:16>(v2055)
  t247 = extract<15:8>(v2055)
  t248 = extract<63:56>(v2057)
  t249 = extract<55:48>(v2057)
  t250 = extract<47:40>(v2057)
  t251 = extract<39:32>(v2057)
  t252 = extract<31:24>(v2057)
  t253 = extract<23:16>(v2057)
  t254 = extract<15:8>(v2057)
  t255 = extract<63:56>(v2403)
  t256 = extract<55:48>(v2403)
  t257 = extract<47:40>(v2403)
  t258 = extract<39:32>(v2403)
  t259 = extract<31:24>(v2403)
  t260 = extract<23:16>(v2403)
  t261 = extract<15:8>(v2403)
  t262 = extract<63:56>(v2059)
  t263 = extract<55:48>(v2059)
  t264 = extract<47:40>(v2059)
  t265 = extract<39:32>(v2059)
  t266 = extract<31:24>(v2059)
  t267 = extract<23:16>(v2059)
  t268 = extract<15:8>(v2059)
  t269 = extract<63:56>(v2049)
  t270 = extract<55:48>(v2049)
  t271 = extract<47:40>(v2049)
  t272 = extract<39:32>(v2049)
  t273 = extract<31:24>(v2049)
  t274 = extract<23:16>(v2049)
  t275 = extract<15:8>(v2049)
  t276 = extract<63:56>(v2818)
  t277 = extract<55:48>(v2818)
  t278 = extract<47:40>(v2818)
  t279 = extract<39:32>(v2818)
  t280 = extract<31:24>(v2818)
  t281 = extract<23:16>(v2818)
  t282 = extract<15:8>(v2818)
  t283 = extract<63:56>(v2831)
  t284 = extract<55:48>(v2831)
  t285 = extract<47:40>(v2831)
  t286 = extract<39:32>(v2831)
  t287 = extract<31:24>(v2831)
  t288 = extract<23:16>(v2831)
  t289 = extract<15:8>(v2831)
  t290 = extract<63:56>(v2955)
  t291 = extract<55:48>(v2955)
  t292 = extract<47:40>(v2955)
  t293 = extract<39:32>(v2955)
  t294 = extract<31:24>(v2955)
  t295 = extract<23:16>(v2955)
  t296 = extract<15:8>(v2955)
  t297 = extract<63:56>(v2998)
  t298 = extract<55:48>(v2998)
  t299 = extract<47:40>(v2998)
  t300 = extract<39:32>(v2998)
  t301 = extract<31:24>(v2998)
  t302 = extract<23:16>(v2998)
  t303 = extract<15:8>(v2998)
  t304 = extract<63:56>(v3011)
  t305 = extract<55:48>(v3011)
  t306 = extract<47:40>(v3011)
  t307 = extract<39:32>(v3011)
  t308 = extract<31:24>(v3011)
  t309 = extract<23:16>(v3011)
  t310 = extract<15:8>(v3011)
  t311 = extract<63:56>(v3024)
  t312 = extract<55:48>(v3024)
  t313 = extract<47:40>(v3024)
  t314 = extract<39:32>(v3024)
  t315 = extract<31:24>(v3024)
  t316 = extract<23:16>(v3024)
  t317 = extract<15:8>(v3024)
  t318 = extract<63:56>(v3037)
  t319 = extract<55:48>(v3037)
  t320 = extract<47:40>(v3037)
  t321 = extract<39:32>(v3037)
  t322 = extract<31:24>(v3037)
  t323 = extract<23:16>(v3037)
  t324 = extract<15:8>(v3037)
  t325 = extract<31:0>((v2996 + v3165))
  t326 = (v3167 & 0x3ffffff)
  t327 = extract<63:56>(v2996)
  t328 = extract<55:48>(v2996)
  t329 = extract<47:40>(v2996)
  t330 = extract<39:32>(v2996)
  t331 = extract<31:24>(v2996)
  t332 = extract<23:16>(v2996)
  t333 = extract<15:8>(v2996)
  t334 = (v3170 - 0x90)
  t335 = (extract<31:0>(v3191) + extract<31:0>(v3213))
  t336 = (v3215 & 0x3ffffff)
  t337 = (extract<31:0>(v3263) & extract<31:0>(v3213))
  t338 = (v3265 + extract<31:0>(v3242))
  t339 = (v3752 - v3759)
  t340 = (extract<31:0>(v3771) & extract<31:0>(v3701))
  t341 = extract<63:56>(v3774)
  t342 = extract<55:48>(v3774)
  t343 = extract<47:40>(v3774)
  t344 = extract<39:32>(v3774)
  t345 = extract<31:24>(v3773)
  t346 = extract<23:16>(v3773)
  t347 = extract<15:8>(v3773)
  t348 = extract<63:56>(v4632)
  t349 = extract<55:48>(v4632)
  t350 = extract<47:40>(v4632)
  t351 = extract<39:32>(v4632)
  t352 = extract<31:24>(v4632)
  t353 = extract<23:16>(v4632)
  t354 = extract<15:8>(v4632)
  t355 = extract<63:56>(v5141)
  t356 = extract<55:48>(v5141)
  t357 = extract<47:40>(v5141)
  t358 = extract<39:32>(v5141)
  t359 = extract<31:24>(v5141)
  t360 = extract<23:16>(v5141)
  t361 = extract<15:8>(v5141)
  t362 = extract<63:56>(v5149)
  t363 = extract<55:48>(v5149)
  t364 = extract<47:40>(v5149)
  t365 = extract<39:32>(v5149)
  t366 = extract<31:24>(v5149)
  t367 = extract<23:16>(v5149)
  t368 = extract<15:8>(v5149)
  t369 = extract<63:56>(v5314)
  t370 = extract<55:48>(v5314)
  t371 = extract<47:40>(v5314)
  t372 = extract<39:32>(v5314)
  t373 = extract<31:24>(v5314)
  t374 = extract<23:16>(v5314)
  t375 = extract<15:8>(v5314)
  t376 = extract<63:56>(v5379)
  t377 = extract<55:48>(v5379)
  t378 = extract<47:40>(v5379)
  t379 = extract<39:32>(v5379)
  t380 = extract<31:24>(v5379)
  t381 = extract<23:16>(v5379)
  t382 = extract<15:8>(v5379)
  t383 = extract<63:56>(v5528)
  t384 = extract<55:48>(v5528)
  t385 = extract<47:40>(v5528)
  t386 = extract<39:32>(v5528)
  t387 = extract<31:24>(v5528)
  t388 = extract<23:16>(v5528)
  t389 = extract<15:8>(v5528)
  t390 = extract<63:56>(v5647)
  t391 = extract<55:48>(v5647)
  t392 = extract<47:40>(v5647)
  t393 = extract<39:32>(v5647)
  t394 = extract<31:24>(v5647)
  t395 = extract<23:16>(v5647)
  t396 = extract<15:8>(v5647)
  t397 = extract<63:56>(v5774)
  t398 = extract<55:48>(v5774)
  t399 = extract<47:40>(v5774)
  t400 = extract<39:32>(v5774)
  t401 = extract<31:24>(v5774)
  t402 = extract<23:16>(v5774)
  t403 = extract<15:8>(v5774)
  t404 = extract<63:56>(v6297)
  t405 = extract<55:48>(v6297)
  t406 = extract<47:40>(v6297)
  t407 = extract<39:32>(v6297)
  t408 = extract<31:24>(v6297)
  t409 = extract<23:16>(v6297)
  t410 = extract<15:8>(v6297)
  t411 = extract<63:56>(v6273)
  t412 = extract<55:48>(v6273)
  t413 = extract<47:40>(v6273)
  t414 = extract<39:32>(v6273)
  t415 = extract<31:24>(v6273)
  t416 = extract<23:16>(v6273)
  t417 = extract<15:8>(v6273)
  t418 = extract<63:56>(v6295)
  t419 = extract<55:48>(v6295)
  t420 = extract<47:40>(v6295)
  t421 = extract<39:32>(v6295)
  t422 = extract<31:24>(v6295)
  t423 = extract<23:16>(v6295)
  t424 = extract<15:8>(v6295)
  t425 = extract<63:56>(v6281)
  t426 = extract<55:48>(v6281)
  t427 = extract<47:40>(v6281)
  t428 = extract<39:32>(v6281)
  t429 = extract<31:24>(v6281)
  t430 = extract<23:16>(v6281)
  t431 = extract<15:8>(v6281)
  t432 = extract<63:56>(v6313)
  t433 = extract<55:48>(v6313)
  t434 = extract<47:40>(v6313)
  t435 = extract<39:32>(v6313)
  t436 = extract<31:24>(v6313)
  t437 = extract<23:16>(v6313)
  t438 = extract<15:8>(v6313)
  t439 = extract<63:56>(v6311)
  t440 = extract<55:48>(v6311)
  t441 = extract<47:40>(v6311)
  t442 = extract<39:32>(v6311)
  t443 = extract<31:24>(v6311)
  t444 = extract<23:16>(v6311)
  t445 = extract<15:8>(v6311)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1413e20d6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1413749e7: mov rbp, rsp
    rbp = v2783;

    // 0x1413749f1: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1413749f9: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141374a02: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141374a0e: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x141374a16: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x141374a56: mov rdx, r9
    rdx = v2890;

    // 0x141374a5c: mov rax, rdx
    rax = v2894;

    // 0x141374a7f: add rcx, rsi
    rcx = v2928;

    // 0x141374a82: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x141374a8b: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x141374a93: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x141374aa2: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x141374aae: mov r11, qword ptr [r12 + 0xf8]
    r11 = v2053;

    // 0x141374ab6: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x141374ac5: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x141374ad4: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x141374ae0: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141374aef: mov r8, qword ptr [r12 + 0x198]
    r8 = v2729;

    // 0x141374b37: add rcx, r8
    rcx = v3109;

    // 0x141374b6a: lea ecx, [r11 + rdx]
    rcx = t1;

    // 0x141374b6e: and ecx, 0x3ffffff
    rcx = t2;

    // 0x141374b74: mov r8, r11
    r8 = v2996;

    // 0x141374b7b: shr r8, 0x1a
    r8 = t3;

    // 0x141374b83: setb bl
    rbx = t4;

    // 0x141374b86: add r8d, ebx
    r8 = t5;

    // 0x141374b89: mov rdx, r8
    rdx = v3216;

    // 0x141374b8c: shl rdx, 0x1a
    rdx = t6;

    // 0x141374b90: or rcx, rdx
    rcx = t7;

    // 0x141374b93: mov rdx, r11
    rdx = v2996;

    // 0x141374b96: shr rdx, 0x34
    rdx = t8;

    // 0x141374ba4: sete r10b
    r10 = t9;

    // 0x141374ba8: and r10d, ebx
    r10 = t10;

    // 0x141374bab: add r10d, edx
    r10 = t11;

    // 0x141374bb8: and r8, rcx
    r8 = t12;

    // 0x141374bbb: shl r10, 0x34
    r10 = t13;

    // 0x141374bbf: or r8, r10
    r8 = t14;

    // 0x141374c17: sub r9, r8
    r9 = t15;

    // 0x141374c1d: imul r9, rcx
    r9 = v3409;

    // 0x141374c2b: mov r11, rsi
    r11 = v2968;

    // 0x141374c2e: xor r11, rdx
    r11 = t16;

    // 0x141374c31: imul r11, rdx
    r11 = t17;

    // 0x141374c35: mov rcx, r11
    rcx = v3434;

    // 0x141374c38: shr rcx, 0x3c
    rcx = t18;

    // 0x141374c3c: mov r10, r11
    r10 = v3434;

    // 0x141374c3f: shr r10, 0x20
    r10 = t19;

    // 0x141374c43: shr r10, cl
    r10 = t20;

    // 0x141374c46: xor r10, r11
    r10 = t21;

    // 0x141374c53: mov r14, rsi
    r14 = v2968;

    // 0x141374c56: xor r14, rbx
    r14 = t22;

    // 0x141374c59: imul r14, rbx
    r14 = t23;

    // 0x141374c5d: mov rcx, r14
    rcx = v3481;

    // 0x141374c60: shr rcx, 0x3c
    rcx = t24;

    // 0x141374c64: mov r11, r14
    r11 = v3481;

    // 0x141374c67: shr r11, 0x20
    r11 = t25;

    // 0x141374c6b: shr r11, cl
    r11 = t26;

    // 0x141374c6e: imul r10, rdx
    r10 = t27;

    // 0x141374c72: xor r11, r14
    r11 = t28;

    // 0x141374c75: imul r11, rbx
    r11 = t29;

    // 0x141374c79: xor r11, r10
    r11 = t30;

    // 0x141374c86: mov r14, rsi
    r14 = v2968;

    // 0x141374c89: xor r14, rbx
    r14 = t31;

    // 0x141374c8c: imul r14, rbx
    r14 = t32;

    // 0x141374c90: mov rcx, r14
    rcx = v3543;

    // 0x141374c93: shr rcx, 0x3c
    rcx = t33;

    // 0x141374c97: mov r13, r14
    r13 = v3543;

    // 0x141374c9a: shr r13, 0x20
    r13 = t34;

    // 0x141374c9e: shr r13, cl
    r13 = t35;

    // 0x141374cab: add rdx, r11
    rdx = t36;

    // 0x141374cae: xor r13, r14
    r13 = t37;

    // 0x141374cb1: imul r13, rbx
    r13 = t38;

    // 0x141374cb5: xor r13, r10
    r13 = t39;

    // 0x141374cc2: xor r11, r13
    r11 = t40;

    // 0x141374ccf: mov r14, rsi
    r14 = v2968;

    // 0x141374cd2: xor r14, rbx
    r14 = t41;

    // 0x141374cd5: imul r14, rbx
    r14 = t42;

    // 0x141374cd9: mov rcx, r14
    rcx = v3620;

    // 0x141374cdc: shr rcx, 0x3c
    rcx = t43;

    // 0x141374ce0: mov r13, r14
    r13 = v3620;

    // 0x141374ce3: shr r13, 0x20
    r13 = t44;

    // 0x141374ce7: shr r13, cl
    r13 = t45;

    // 0x141374cea: xor r13, r14
    r13 = t46;

    // 0x141374ced: imul r13, rbx
    r13 = t47;

    // 0x141374cf1: xor r13, r10
    r13 = t48;

    // 0x141374cfe: xor rcx, r13
    rcx = t49;

    // 0x141374d0a: or rcx, r11
    rcx = t50;

    // 0x141374d0d: sete bl
    rbx = t51;

    // 0x141374d1a: xor rsi, r11
    rsi = t52;

    // 0x141374d1d: imul rsi, r11
    rsi = t53;

    // 0x141374d21: mov rcx, rsi
    rcx = v3712;

    // 0x141374d24: shr rcx, 0x3c
    rcx = t54;

    // 0x141374d28: mov r14, rsi
    r14 = v3712;

    // 0x141374d2b: shr r14, 0x20
    r14 = t55;

    // 0x141374d2f: shr r14, cl
    r14 = t56;

    // 0x141374d32: xor r14, rsi
    r14 = t57;

    // 0x141374d35: imul r14, r11
    r14 = t58;

    // 0x141374d39: xor r14, r10
    r14 = t59;

    // 0x141374d4e: sete cl
    rcx = t60;

    // 0x141374d51: and ecx, ebx
    rcx = t61;

    // 0x141374d53: mov r15, rcx
    r15 = v3774;

    // 0x141374d64: mov r11, rax
    r11 = v2922;

    // 0x141374d6e: mov rcx, r11
    rcx = v3805;

    // 0x141374d75: mov rsi, r11
    rsi = v3805;

    // 0x141374d8c: mov r14, rax
    r14 = v2922;

    // 0x141374d96: mov rcx, r14
    rcx = v3852;

    // 0x141374d9d: mov r11, r14
    r11 = v3852;

    // 0x141374dbf: mov rbx, rax
    rbx = v2922;

    // 0x141374dc9: mov rcx, rbx
    rcx = v3914;

    // 0x141374dd0: mov r14, rbx
    r14 = v3914;

    // 0x141374e0b: mov rbx, rax
    rbx = v2922;

    // 0x141374e15: mov rcx, rbx
    rcx = v3997;

    // 0x141374e1c: mov r14, rbx
    r14 = v3997;

    // 0x141374e3d: imul rdx, r15
    rdx = t62;

    // 0x141374e41: mov r10, qword ptr [rbp - 0x28]
    r10 = v2846;

    // 0x141374e51: mov r13, r10
    r13 = v4057;

    // 0x141374e64: sub r10, rdx
    r10 = t63;

    // 0x141374e73: mov r14, rbx
    r14 = v4122;

    // 0x141374e8b: mov rcx, rax
    rcx = v4139;

    // 0x141374e92: mov rbx, rax
    rbx = v4139;

    // 0x141374eb4: add r10, rdx
    r10 = v4053;

    // 0x141374eb7: sub rbx, r10
    rbx = t64;

    // 0x141374ec4: add r15, rbx
    r15 = t65;

    // 0x141374ecb: add r15, r10
    r15 = v4210;

    // 0x141374ed8: mov r9, qword ptr [rbp - 0x30]
    r9 = v2818;

    // 0x141374edc: mov rax, r9
    rax = v4250;

    // 0x141374edf: xor rax, rsi
    rax = t66;

    // 0x141374ee2: imul rax, rsi
    rax = t67;

    // 0x141374ee6: mov rcx, rax
    rcx = v4261;

    // 0x141374ee9: shr rcx, 0x3c
    rcx = t68;

    // 0x141374eed: mov rdx, rax
    rdx = v4261;

    // 0x141374ef0: shr rdx, 0x20
    rdx = t69;

    // 0x141374ef4: shr rdx, cl
    rdx = t70;

    // 0x141374ef7: xor rdx, rax
    rdx = t71;

    // 0x141374f04: mov r8, r9
    r8 = v4250;

    // 0x141374f07: xor r8, rdi
    r8 = t72;

    // 0x141374f0a: imul r8, rdi
    r8 = t73;

    // 0x141374f0e: mov rcx, r8
    rcx = v4308;

    // 0x141374f11: shr rcx, 0x3c
    rcx = t74;

    // 0x141374f15: mov rax, r8
    rax = v4308;

    // 0x141374f18: shr rax, 0x20
    rax = t75;

    // 0x141374f1c: shr rax, cl
    rax = t76;

    // 0x141374f1f: imul rdx, rsi
    rdx = t77;

    // 0x141374f23: xor rax, r8
    rax = t78;

    // 0x141374f26: imul rax, rdi
    rax = t79;

    // 0x141374f2a: xor rdx, rax
    rdx = t80;

    // 0x141374f37: mov rdi, r9
    rdi = v4250;

    // 0x141374f3a: xor rdi, rsi
    rdi = t81;

    // 0x141374f3d: imul rdi, rsi
    rdi = t82;

    // 0x141374f41: mov rcx, rdi
    rcx = v4370;

    // 0x141374f44: shr rcx, 0x3c
    rcx = t83;

    // 0x141374f48: mov r8, rdi
    r8 = v4370;

    // 0x141374f4b: shr r8, 0x20
    r8 = t84;

    // 0x141374f4f: shr r8, cl
    r8 = t85;

    // 0x141374f5c: xor rcx, rdx
    rcx = t86;

    // 0x141374f5f: xor r8, rdi
    r8 = t87;

    // 0x141374f62: imul r8, rsi
    r8 = t88;

    // 0x141374f66: xor r8, rax
    r8 = t89;

    // 0x141374f73: xor rdx, r8
    rdx = t90;

    // 0x141374f76: or rdx, rcx
    rdx = t91;

    // 0x141374f83: mov rdi, r9
    rdi = v4250;

    // 0x141374f86: xor rdi, rsi
    rdi = t92;

    // 0x141374f89: imul rdi, rsi
    rdi = t93;

    // 0x141374f8d: mov rcx, rdi
    rcx = v4453;

    // 0x141374f90: shr rcx, 0x3c
    rcx = t94;

    // 0x141374f94: mov r8, rdi
    r8 = v4453;

    // 0x141374f97: shr r8, 0x20
    r8 = t95;

    // 0x141374f9b: shr r8, cl
    r8 = t96;

    // 0x141374f9e: xor r8, rdi
    r8 = t97;

    // 0x141374fa1: imul r8, rsi
    r8 = t98;

    // 0x141374fa5: xor r8, rax
    r8 = t99;

    // 0x141374fb2: xor rcx, r8
    rcx = t100;

    // 0x141374fb8: mov r13, qword ptr [rbp - 0x18]
    r13 = v3377;

    // 0x141374fc9: sub r11, r15
    r11 = t101;

    // 0x141374fd9: or rcx, rdx
    rcx = t102;

    // 0x141374fdc: sete sil
    rsi = t103;

    // 0x141374fed: mov rsi, r9
    rsi = v4250;

    // 0x141374ff0: xor rsi, rdx
    rsi = t104;

    // 0x141374ff3: imul rsi, rdx
    rsi = t105;

    // 0x141374ff7: mov rcx, rsi
    rcx = v4581;

    // 0x141374ffa: shr rcx, 0x3c
    rcx = t106;

    // 0x141375002: mov rdi, rsi
    rdi = v4581;

    // 0x141375005: shr rdi, 0x20
    rdi = t107;

    // 0x141375009: shr rdi, cl
    rdi = t108;

    // 0x14137500c: xor rdi, rsi
    rdi = t109;

    // 0x14137500f: imul rdi, rdx
    rdi = t110;

    // 0x141375013: xor rdi, rax
    rdi = t111;

    // 0x14137501a: mov rdx, rdi
    rdx = v4632;

    // 0x14137501d: sub rdx, r15
    rdx = t112;

    // 0x141375020: sub rdx, r11
    rdx = v4652;

    // 0x141375031: imul r9, qword ptr [rbp - 0x40]
    r9 = t113;

    // 0x141375040: mov r8, r9
    r8 = v4672;

    // 0x141375043: xor r8, rdi
    r8 = t114;

    // 0x141375046: imul r8, rdi
    r8 = t115;

    // 0x14137504a: mov rcx, r8
    rcx = v4687;

    // 0x14137504d: shr rcx, 0x3c
    rcx = t116;

    // 0x141375051: mov rax, r8
    rax = v4687;

    // 0x141375054: shr rax, 0x20
    rax = t117;

    // 0x141375058: shr rax, cl
    rax = t118;

    // 0x141375065: add r10, rdx
    r10 = t119;

    // 0x141375068: xor rax, r8
    rax = t120;

    // 0x14137506b: imul rax, rdi
    rax = t121;

    // 0x141375079: mov r8, r9
    r8 = v4672;

    // 0x14137507c: xor r8, rdi
    r8 = t122;

    // 0x14137507f: imul r8, rdi
    r8 = t123;

    // 0x141375083: mov rcx, r8
    rcx = v4748;

    // 0x141375086: shr rcx, 0x3c
    rcx = t124;

    // 0x14137508a: mov rsi, r8
    rsi = v4748;

    // 0x14137508d: shr rsi, 0x20
    rsi = t125;

    // 0x141375091: shr rsi, cl
    rsi = t126;

    // 0x141375094: xor rsi, r8
    rsi = t127;

    // 0x141375097: imul rsi, rdi
    rsi = t128;

    // 0x14137509b: xor rax, rsi
    rax = t129;

    // 0x1413750a8: mov r8, r9
    r8 = v4672;

    // 0x1413750ab: xor r8, rdi
    r8 = t130;

    // 0x1413750ae: imul r8, rdi
    r8 = t131;

    // 0x1413750b2: mov rcx, r8
    rcx = v4806;

    // 0x1413750b5: shr rcx, 0x3c
    rcx = t132;

    // 0x1413750b9: mov r14, r8
    r14 = v4806;

    // 0x1413750bc: shr r14, 0x20
    r14 = t133;

    // 0x1413750c0: shr r14, cl
    r14 = t134;

    // 0x1413750cd: xor rcx, rax
    rcx = t135;

    // 0x1413750d0: xor r14, r8
    r14 = t136;

    // 0x1413750d3: imul r14, rdi
    r14 = t137;

    // 0x1413750d7: xor r14, rsi
    r14 = t138;

    // 0x1413750e4: xor r8, r14
    r8 = t139;

    // 0x1413750e7: or r8, rcx
    r8 = t140;

    // 0x1413750f4: mov rdi, r9
    rdi = v4672;

    // 0x1413750f7: xor rdi, rax
    rdi = t141;

    // 0x1413750fa: imul rdi, rax
    rdi = t142;

    // 0x1413750fe: mov rcx, rdi
    rcx = v4889;

    // 0x141375101: shr rcx, 0x3c
    rcx = t143;

    // 0x141375105: mov r14, rdi
    r14 = v4889;

    // 0x141375108: shr r14, 0x20
    r14 = t144;

    // 0x14137510c: shr r14, cl
    r14 = t145;

    // 0x14137510f: xor r14, rdi
    r14 = t146;

    // 0x141375112: imul r14, rax
    r14 = t147;

    // 0x141375116: xor r14, rsi
    r14 = t148;

    // 0x141375123: xor rcx, r14
    rcx = t149;

    // 0x14137512a: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3347;

    // 0x141375131: mov r12, qword ptr [rbp - 0x28]
    r12 = v2846;

    // 0x14137513c: add rdx, r15
    rdx = v4240;

    // 0x141375149: sub rdi, rdx
    rdi = t150;

    // 0x141375156: or rcx, r8
    rcx = t151;

    // 0x141375159: sete al
    rax = t152;

    // 0x141375168: xor r9, rax
    r9 = t153;

    // 0x14137516b: imul r9, rax
    r9 = t154;

    // 0x14137516f: mov rcx, r9
    rcx = v5020;

    // 0x141375172: shr rcx, 0x3c
    rcx = t155;

    // 0x141375176: mov r8, r9
    r8 = v5020;

    // 0x141375179: shr r8, 0x20
    r8 = t156;

    // 0x14137517d: shr r8, cl
    r8 = t157;

    // 0x141375180: xor r8, r9
    r8 = t158;

    // 0x141375183: imul r8, rax
    r8 = t159;

    // 0x141375187: xor r8, rsi
    r8 = t160;

    // 0x14137518a: mov rax, r8
    rax = v5060;

    // 0x14137518d: sub rax, r15
    rax = t161;

    // 0x141375190: sub rax, r11
    rax = v5069;

    // 0x141375193: sub rax, r10
    rax = v5077;

    // 0x141375196: sub rax, rdi
    rax = v5085;

    // 0x1413751a3: add rsi, rax
    rsi = t162;

    // 0x1413751a6: add rdx, qword ptr [rbp - 0x48]
    rdx = t163;

    // 0x1413751aa: add rdx, rdi
    rdx = v5111;

    // 0x1413751b7: add rax, rdx
    rax = t164;

    // 0x1413751be: add rax, rsi
    rax = v5129;

    // 0x1413751c1: mov r9, rax
    r9 = v5141;

    // 0x1413751d5: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2818;

    // 0x1413751d9: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2844;

    // 0x1413751dd: sub rcx, rdx
    rcx = t165;

    // 0x1413751e0: sub rcx, rax
    rcx = t166;

    // 0x1413751ed: add rsi, rcx
    rsi = t167;

    // 0x141375200: mov rcx, r13
    rcx = v4563;

    // 0x141375203: mov r12, r13
    r12 = v4563;

    // 0x141375206: mov r11, qword ptr [rbp - 0x58]
    r11 = v4530;

    // 0x14137520a: or rcx, r11
    rcx = v5223;

    // 0x14137520d: mov rdx, r14
    rdx = v4982;

    // 0x141375210: or rdx, qword ptr [rbp - 0x38]
    rdx = v4076;

    // 0x141375214: or rdx, qword ptr [rbp - 0x10]
    rdx = v4174;

    // 0x141375218: or rdx, rcx
    rdx = v5225;

    // 0x14137521b: or rdx, rbx
    rdx = v5004;

    // 0x141375222: add rdi, rsi
    rdi = v5211;

    // 0x141375225: mov r13, qword ptr [rbp - 0x18]
    r13 = v2673;

    // 0x141375231: mov rax, qword ptr [rbp - 0x88]
    rax = v2831;

    // 0x141375238: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3024;

    // 0x14137523c: sub rax, rsi
    rax = t168;

    // 0x141375243: add rax, rsi
    rax = v5300;

    // 0x14137524a: mov rsi, r14
    rsi = v4982;

    // 0x14137524d: mov rax, qword ptr [rbp - 0x40]
    rax = v2955;

    // 0x141375263: add rdi, rax
    rdi = v5335;

    // 0x141375270: imul rax, r9
    rax = t169;

    // 0x141375282: add r9, rax
    r9 = v5357;

    // 0x141375289: add r9, rdi
    r9 = v5347;

    // 0x141375290: mov rsi, rcx
    rsi = v5225;

    // 0x141375293: mov rax, qword ptr [rbp - 0x60]
    rax = v2983;

    // 0x1413752a9: add rdi, rax
    rdi = v5400;

    // 0x1413752c8: add r9, r10
    r9 = v5428;

    // 0x1413752cf: add rdi, r9
    rdi = v5440;

    // 0x1413752d2: sub r10, r9
    r10 = v5428;

    // 0x1413752d5: mov r15, rbx
    r15 = v5004;

    // 0x1413752dc: add r10, rdi
    r10 = v5444;

    // 0x1413752f0: add rsi, qword ptr [rbp - 0x80]
    rsi = t170;

    // 0x141375302: or rdi, r15
    rdi = v5508;

    // 0x141375305: imul rdi, rsi
    rdi = v5487;

    // 0x141375313: add rsi, rdi
    rsi = t171;

    // 0x141375322: mov sil, byte ptr [rbp - 2]
    rsi = t172;

    // 0x141375326: or sil, al
    rsi = t172;

    // 0x141375329: and sil, bl
    rsi = t172;

    // 0x14137532c: mov rax, qword ptr [rbp - 0x98]
    rax = v2998;

    // 0x141375333: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3050;

    // 0x14137533a: sub rax, rdi
    rax = t173;

    // 0x141375341: or rsi, rcx
    rsi = v5584;

    // 0x141375344: imul rsi, rax
    rsi = v5576;

    // 0x141375348: add rdi, rsi
    rdi = t174;

    // 0x14137534b: sub rax, rsi
    rax = t175;

    // 0x141375358: sub rsi, rdi
    rsi = t176;

    // 0x14137535f: add rdi, rsi
    rdi = v5597;

    // 0x141375362: sub rax, rsi
    rax = v5605;

    // 0x141375369: add rax, rdi
    rax = v5627;

    // 0x141375373: mov rax, qword ptr [rbp - 0xa0]
    rax = v3011;

    // 0x14137537a: mov rdi, r11
    rdi = v5223;

    // 0x14137538f: mov r9, rdi
    r9 = v5670;

    // 0x1413753a0: add rsi, rax
    rsi = v5666;

    // 0x1413753ad: imul r9, rax
    r9 = t177;

    // 0x1413753b1: add r9, rdi
    r9 = v5698;

    // 0x1413753b8: add rsi, r9
    rsi = v5688;

    // 0x1413753bb: sub rdi, r9
    rdi = v5684;

    // 0x1413753be: mov r9, rdi
    r9 = v5722;

    // 0x1413753c1: sub r9, rax
    r9 = t178;

    // 0x1413753ce: add r10, r9
    r10 = t179;

    // 0x1413753d5: add rsi, r10
    rsi = v5714;

    // 0x1413753d8: sub rdi, r10
    rdi = v5722;

    // 0x1413753df: add rdi, rsi
    rdi = v5754;

    // 0x1413753f3: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3065;

    // 0x1413753fd: add rdi, rdi
    rdi = v5797;

    // 0x14137540a: add rsi, r10
    rsi = v5812;

    // 0x14137540d: mov r9, rsi
    r9 = v5814;

    // 0x141375410: sub rsi, rdi
    rsi = v5814;

    // 0x14137541d: mov rax, r10
    rax = v5795;

    // 0x141375426: mov r11, r10
    r11 = v5795;

    // 0x141375456: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3037;

    // 0x14137545d: sub rsi, r11
    rsi = t180;

    // 0x141375464: add rsi, r11
    rsi = v5927;

    // 0x141375478: add rdx, qword ptr [rbp - 0x50]
    rdx = t181;

    // 0x14137548a: sub rsi, rdx
    rsi = v5981;

    // 0x141375491: sub r8, rdx
    r8 = v5060;

    // 0x141375494: sub r8, rsi
    r8 = v5995;

    // 0x1413754a1: add rdi, r8
    rdi = t182;

    // 0x1413754a4: add rdx, qword ptr [rbp - 0x48]
    rdx = v2805;

    // 0x1413754a8: add rdx, rsi
    rdx = v6021;

    // 0x1413754bc: add rsi, rdi
    rsi = v6039;

    // 0x1413754d0: mov rax, qword ptr [rbp - 0x68]
    rax = v3774;

    // 0x1413754d4: imul rdx, rax
    rdx = t183;

    // 0x1413754e2: imul rsi, rax
    rsi = t184;

    // 0x1413754e6: mov rax, qword ptr [rbp - 0x10]
    rax = v4174;

    // 0x1413754ea: or rax, qword ptr [rbp - 0x38]
    rax = v4076;

    // 0x1413754f8: add rdi, rsi
    rdi = t185;

    // 0x1413754ff: sub rsi, rax
    rsi = v6080;

    // 0x141375502: mov r9, rax
    r9 = v6103;

    // 0x14137550f: add rdi, rsi
    rdi = t186;

    // 0x141375516: sub rsi, rdi
    rsi = v6107;

    // 0x141375523: add rax, rsi
    rax = t187;

    // 0x14137552a: sub rsi, rax
    rsi = v6131;

    // 0x141375537: add r8, rsi
    r8 = t188;

    // 0x14137553e: add rdx, qword ptr [rbp - 0xb8]
    rdx = t189;

    // 0x141375545: add rdx, r9
    rdx = v6175;

    // 0x141375548: add rdx, rdi
    rdx = v6183;

    // 0x14137554b: add rdx, rax
    rdx = v6191;

    // 0x14137554e: add rdx, r8
    rdx = v6199;

    // 0x14137555b: add rax, rdx
    rax = t190;

    // 0x14137555e: add rax, qword ptr [rbp - 0x20]
    rax = t191;

    // 0x141375562: mov r12, r13
    r12 = v5274;

    // 0x14137556c: pop rbp
    rbp = v2057;

    // 0x1404791dc: mov rsp, r12
    rsp = v6233;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5266;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5314;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5379;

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
    rax = v5466;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v5528;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5647;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v5774;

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

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5948;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v6267;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v6317;

    // 0x14001ac30: mov rdi, rcx
    rdi = v6261;

    // 0x14001ac41: mov r15, rdx
    r15 = v6534;

    // 0x14001ac48: mov rcx, rdx
    rcx = v6534;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac63: xor r15, rbx
    r15 = 0xe50eff0c5085bb2d;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v6605;

    // 0x14027c200: mov rax, rcx
    rax = v6607;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = 0xad08c72b5f942608;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t192;
    *(uint8_t*)0x7fff001fee4e = t193;
    *(uint8_t*)0x7fff001fee4d = t194;
    *(uint8_t*)0x7fff001fee4c = t195;
    *(uint8_t*)0x7fff001fee4b = t196;
    *(uint8_t*)0x7fff001fee4a = t197;
    *(uint8_t*)0x7fff001fee49 = t198;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t199;
    *(uint8_t*)0x7fff001fee76 = t200;
    *(uint8_t*)0x7fff001fee75 = t201;
    *(uint8_t*)0x7fff001fee74 = t202;
    *(uint8_t*)0x7fff001fee73 = t203;
    *(uint8_t*)0x7fff001fee72 = t204;
    *(uint8_t*)0x7fff001fee71 = t205;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t206;
    *(uint8_t*)0x7fff001fee96 = t207;
    *(uint8_t*)0x7fff001fee95 = t208;
    *(uint8_t*)0x7fff001fee94 = t209;
    *(uint8_t*)0x7fff001fee93 = t210;
    *(uint8_t*)0x7fff001fee92 = t211;
    *(uint8_t*)0x7fff001fee91 = t212;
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
    *(uint8_t*)0x7fff001feecf = t213;
    *(uint8_t*)0x7fff001feece = t214;
    *(uint8_t*)0x7fff001feecd = t215;
    *(uint8_t*)0x7fff001feecc = t216;
    *(uint8_t*)0x7fff001feecb = t217;
    *(uint8_t*)0x7fff001feeca = t218;
    *(uint8_t*)0x7fff001feec9 = t219;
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
    *(uint8_t*)0x7fff001fee27 = t220;
    *(uint8_t*)0x7fff001fee26 = t221;
    *(uint8_t*)0x7fff001fee25 = t222;
    *(uint8_t*)0x7fff001fee24 = t223;
    *(uint8_t*)0x7fff001fee23 = t224;
    *(uint8_t*)0x7fff001fee22 = t225;
    *(uint8_t*)0x7fff001fee21 = t226;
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
    *(uint8_t*)0x7fff001fef2f = t227;
    *(uint8_t*)0x7fff001fef2e = t228;
    *(uint8_t*)0x7fff001fef2d = t229;
    *(uint8_t*)0x7fff001fef2c = t230;
    *(uint8_t*)0x7fff001fef2b = t231;
    *(uint8_t*)0x7fff001fef2a = t232;
    *(uint8_t*)0x7fff001fef29 = t233;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t234;
    *(uint8_t*)0x7fff001fef3e = t235;
    *(uint8_t*)0x7fff001fef3d = t236;
    *(uint8_t*)0x7fff001fef3c = t237;
    *(uint8_t*)0x7fff001fef3b = t238;
    *(uint8_t*)0x7fff001fef3a = t239;
    *(uint8_t*)0x7fff001fef39 = t240;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t241;
    *(uint8_t*)0x7fff001fef46 = t242;
    *(uint8_t*)0x7fff001fef45 = t243;
    *(uint8_t*)0x7fff001fef44 = t244;
    *(uint8_t*)0x7fff001fef43 = t245;
    *(uint8_t*)0x7fff001fef42 = t246;
    *(uint8_t*)0x7fff001fef41 = t247;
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
    *(uint8_t*)0x7fff001fef67 = t248;
    *(uint8_t*)0x7fff001fef66 = t249;
    *(uint8_t*)0x7fff001fef65 = t250;
    *(uint8_t*)0x7fff001fef64 = t251;
    *(uint8_t*)0x7fff001fef63 = t252;
    *(uint8_t*)0x7fff001fef62 = t253;
    *(uint8_t*)0x7fff001fef61 = t254;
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t255;
    *(uint8_t*)0x7fff001fef96 = t256;
    *(uint8_t*)0x7fff001fef95 = t257;
    *(uint8_t*)0x7fff001fef94 = t258;
    *(uint8_t*)0x7fff001fef93 = t259;
    *(uint8_t*)0x7fff001fef92 = t260;
    *(uint8_t*)0x7fff001fef91 = t261;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t262;
    *(uint8_t*)0x7fff001fef9e = t263;
    *(uint8_t*)0x7fff001fef9d = t264;
    *(uint8_t*)0x7fff001fef9c = t265;
    *(uint8_t*)0x7fff001fef9b = t266;
    *(uint8_t*)0x7fff001fef9a = t267;
    *(uint8_t*)0x7fff001fef99 = t268;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t269;
    *(uint8_t*)0x7fff001fefb6 = t270;
    *(uint8_t*)0x7fff001fefb5 = t271;
    *(uint8_t*)0x7fff001fefb4 = t272;
    *(uint8_t*)0x7fff001fefb3 = t273;
    *(uint8_t*)0x7fff001fefb2 = t274;
    *(uint8_t*)0x7fff001fefb1 = t275;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14049f913: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1413e20e7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1413e20f5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1413e210a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1413749e6: push rbp
    *(uint8_t*)0x7fff001fee37 = t248;
    *(uint8_t*)0x7fff001fee36 = t249;
    *(uint8_t*)0x7fff001fee35 = t250;
    *(uint8_t*)0x7fff001fee34 = t251;
    *(uint8_t*)0x7fff001fee33 = t252;
    *(uint8_t*)0x7fff001fee32 = t253;
    *(uint8_t*)0x7fff001fee31 = t254;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1413749f5: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x5d;
    *(uint8_t*)0x7fff001fedee = 0x2b;
    *(uint8_t*)0x7fff001feded = 0xb3;
    *(uint8_t*)0x7fff001fedec = 0xf0;
    *(uint8_t*)0x7fff001fedeb = 0xe3;
    *(uint8_t*)0x7fff001fedea = 0xbc;
    *(uint8_t*)0x7fff001fede9 = 0x1e;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x1413749fe: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t276;
    *(uint8_t*)0x7fff001fee06 = t277;
    *(uint8_t*)0x7fff001fee05 = t278;
    *(uint8_t*)0x7fff001fee04 = t279;
    *(uint8_t*)0x7fff001fee03 = t280;
    *(uint8_t*)0x7fff001fee02 = t281;
    *(uint8_t*)0x7fff001fee01 = t282;
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x141374a07: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t283;
    *(uint8_t*)0x7fff001fedae = t284;
    *(uint8_t*)0x7fff001fedad = t285;
    *(uint8_t*)0x7fff001fedac = t286;
    *(uint8_t*)0x7fff001fedab = t287;
    *(uint8_t*)0x7fff001fedaa = t288;
    *(uint8_t*)0x7fff001feda9 = t289;
    *(uint64_t*)0x7fff001feda8 = v2831;

    // 0x141374a35: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe0c7386129a161c5;

    // 0x141374a48: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe0c7386129a161c6;

    // 0x141374a7b: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v2844;

    // 0x141374a87: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t290;
    *(uint8_t*)0x7fff001fedf6 = t291;
    *(uint8_t*)0x7fff001fedf5 = t292;
    *(uint8_t*)0x7fff001fedf4 = t293;
    *(uint8_t*)0x7fff001fedf3 = t294;
    *(uint8_t*)0x7fff001fedf2 = t295;
    *(uint8_t*)0x7fff001fedf1 = t296;
    *(uint64_t*)0x7fff001fedf0 = v2955;

    // 0x141374a9b: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v2970;

    // 0x141374aaa: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2983;

    // 0x141374abe: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t297;
    *(uint8_t*)0x7fff001fed9e = t298;
    *(uint8_t*)0x7fff001fed9d = t299;
    *(uint8_t*)0x7fff001fed9c = t300;
    *(uint8_t*)0x7fff001fed9b = t301;
    *(uint8_t*)0x7fff001fed9a = t302;
    *(uint8_t*)0x7fff001fed99 = t303;
    *(uint64_t*)0x7fff001fed98 = v2998;

    // 0x141374acd: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t304;
    *(uint8_t*)0x7fff001fed96 = t305;
    *(uint8_t*)0x7fff001fed95 = t306;
    *(uint8_t*)0x7fff001fed94 = t307;
    *(uint8_t*)0x7fff001fed93 = t308;
    *(uint8_t*)0x7fff001fed92 = t309;
    *(uint8_t*)0x7fff001fed91 = t310;
    *(uint64_t*)0x7fff001fed90 = v3011;

    // 0x141374adc: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t311;
    *(uint8_t*)0x7fff001fedbe = t312;
    *(uint8_t*)0x7fff001fedbd = t313;
    *(uint8_t*)0x7fff001fedbc = t314;
    *(uint8_t*)0x7fff001fedbb = t315;
    *(uint8_t*)0x7fff001fedba = t316;
    *(uint8_t*)0x7fff001fedb9 = t317;
    *(uint64_t*)0x7fff001fedb8 = v3024;

    // 0x141374ae8: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t318;
    *(uint8_t*)0x7fff001fed86 = t319;
    *(uint8_t*)0x7fff001fed85 = t320;
    *(uint8_t*)0x7fff001fed84 = t321;
    *(uint8_t*)0x7fff001fed83 = t322;
    *(uint8_t*)0x7fff001fed82 = t323;
    *(uint8_t*)0x7fff001fed81 = t324;
    *(uint64_t*)0x7fff001fed80 = v3037;

    // 0x141374af7: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x13;
    *(uint8_t*)0x7fff001feda6 = 0xc;
    *(uint8_t*)0x7fff001feda5 = 0x75;
    *(uint8_t*)0x7fff001feda4 = 0xd3;
    *(uint8_t*)0x7fff001feda3 = 0x22;
    *(uint8_t*)0x7fff001feda2 = 0xa4;
    *(uint8_t*)0x7fff001feda1 = 0x75;
    *(uint64_t*)0x7fff001feda0 = v3050;

    // 0x141374b0c: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3065;

    // 0x141374b61: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v3144;

    // 0x141374b6a: lea ecx, [r11 + rdx]
    *(bytes<0>*)<sym> = t325;

    // 0x141374b6e: and ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t326;

    // 0x141374b77: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t327;
    *(uint8_t*)0x7fff001fedb6 = t328;
    *(uint8_t*)0x7fff001fedb5 = t329;
    *(uint8_t*)0x7fff001fedb4 = t330;
    *(uint8_t*)0x7fff001fedb3 = t331;
    *(uint8_t*)0x7fff001fedb2 = t332;
    *(uint8_t*)0x7fff001fedb1 = t333;
    *(uint64_t*)0x7fff001fedb0 = v2996;

    // 0x141374b81: cmp ecx, edx
    *(bytes<0>*)<sym> = t334;

    // 0x141374b86: add r8d, ebx
    *(bytes<0>*)<sym> = t335;

    // 0x141374b9d: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t336;

    // 0x141374ba8: and r10d, ebx
    *(bytes<0>*)<sym> = t337;

    // 0x141374bab: add r10d, edx
    *(bytes<0>*)<sym> = t338;

    // 0x141374bcc: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x16;
    *(uint8_t*)0x7fff001fee0e = 0x5d;
    *(uint8_t*)0x7fff001fee0d = 0x33;
    *(uint8_t*)0x7fff001fee0c = 0xe4;
    *(uint8_t*)0x7fff001fee0b = 0x3;
    *(uint8_t*)0x7fff001fee0a = 0x9a;
    *(uint8_t*)0x7fff001fee09 = 0x8c;
    *(uint64_t*)0x7fff001fee08 = v2846;

    // 0x141374bd0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5cb6d932a45a4f9d;

    // 0x141374be3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5cb6d932a45a4f9e;

    // 0x141374be9: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3347;

    // 0x141374bfa: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8e8aed036e572d06;

    // 0x141374c01: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3377;

    // 0x141374c0f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8e8aed036e572d05;

    // 0x141374d05: mov dword ptr [rbp - 0x10], ebx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x141374d46: cmp r14, rcx
    *(bytes<0>*)<sym> = t339;

    // 0x141374d51: and ecx, ebx
    *(bytes<0>*)<sym> = t340;

    // 0x141374d56: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t341;
    *(uint8_t*)0x7fff001fedce = t342;
    *(uint8_t*)0x7fff001fedcd = t343;
    *(uint8_t*)0x7fff001fedcc = t344;
    *(uint8_t*)0x7fff001fedcb = t345;
    *(uint8_t*)0x7fff001fedca = t346;
    *(uint8_t*)0x7fff001fedc9 = t347;
    *(uint64_t*)0x7fff001fedc8 = v3774;

    // 0x141374e56: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4076;

    // 0x141374e9f: mov byte ptr [r9 + r8], cl
    *(uint8_t*)0x7fff001fed70 = 0x0;

    // 0x141374ea6: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v4174;

    // 0x141374fcf: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4530;

    // 0x141374ffe: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v2673;

    // 0x141375016: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t348;
    *(uint8_t*)0x7fff001fede6 = t349;
    *(uint8_t*)0x7fff001fede5 = t350;
    *(uint8_t*)0x7fff001fede4 = t351;
    *(uint8_t*)0x7fff001fede3 = t352;
    *(uint8_t*)0x7fff001fede2 = t353;
    *(uint8_t*)0x7fff001fede1 = t354;
    *(uint64_t*)0x7fff001fede0 = v4632;

    // 0x1413751c4: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t355;
    *(uint8_t*)0x7fff001fee16 = t356;
    *(uint8_t*)0x7fff001fee15 = t357;
    *(uint8_t*)0x7fff001fee14 = t358;
    *(uint8_t*)0x7fff001fee13 = t359;
    *(uint8_t*)0x7fff001fee12 = t360;
    *(uint8_t*)0x7fff001fee11 = t361;
    *(uint64_t*)0x7fff001fee10 = v5141;

    // 0x141375229: mov qword ptr [r13], r9
    *(uint8_t*)0x7fff001fee47 = t362;
    *(uint8_t*)0x7fff001fee46 = t363;
    *(uint8_t*)0x7fff001fee45 = t364;
    *(uint8_t*)0x7fff001fee44 = t365;
    *(uint8_t*)0x7fff001fee43 = t366;
    *(uint8_t*)0x7fff001fee42 = t367;
    *(uint8_t*)0x7fff001fee41 = t368;
    *(uint64_t*)0x7fff001fee40 = v5149;

    // 0x14137522d: mov qword ptr [r13 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v5266;

    // 0x141375246: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t369;
    *(uint8_t*)0x7fff001fee76 = t370;
    *(uint8_t*)0x7fff001fee75 = t371;
    *(uint8_t*)0x7fff001fee74 = t372;
    *(uint8_t*)0x7fff001fee73 = t373;
    *(uint8_t*)0x7fff001fee72 = t374;
    *(uint8_t*)0x7fff001fee71 = t375;
    *(uint64_t*)0x7fff001fee70 = v5314;

    // 0x14137528c: mov qword ptr [r13 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t376;
    *(uint8_t*)0x7fff001fee96 = t377;
    *(uint8_t*)0x7fff001fee95 = t378;
    *(uint8_t*)0x7fff001fee94 = t379;
    *(uint8_t*)0x7fff001fee93 = t380;
    *(uint8_t*)0x7fff001fee92 = t381;
    *(uint8_t*)0x7fff001fee91 = t382;
    *(uint64_t*)0x7fff001fee90 = v5379;

    // 0x1413752df: mov qword ptr [r13 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5466;

    // 0x141375316: mov qword ptr [r13 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t383;
    *(uint8_t*)0x7fff001fef3e = t384;
    *(uint8_t*)0x7fff001fef3d = t385;
    *(uint8_t*)0x7fff001fef3c = t386;
    *(uint8_t*)0x7fff001fef3b = t387;
    *(uint8_t*)0x7fff001fef3a = t388;
    *(uint8_t*)0x7fff001fef39 = t389;
    *(uint64_t*)0x7fff001fef38 = v5528;

    // 0x14137536c: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t390;
    *(uint8_t*)0x7fff001fef46 = t391;
    *(uint8_t*)0x7fff001fef45 = t392;
    *(uint8_t*)0x7fff001fef44 = t393;
    *(uint8_t*)0x7fff001fef43 = t394;
    *(uint8_t*)0x7fff001fef42 = t395;
    *(uint8_t*)0x7fff001fef41 = t396;
    *(uint64_t*)0x7fff001fef40 = v5647;

    // 0x1413753e2: mov qword ptr [r13 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t397;
    *(uint8_t*)0x7fff001fef66 = t398;
    *(uint8_t*)0x7fff001fef65 = t399;
    *(uint8_t*)0x7fff001fef64 = t400;
    *(uint8_t*)0x7fff001fef63 = t401;
    *(uint8_t*)0x7fff001fef62 = t402;
    *(uint8_t*)0x7fff001fef61 = t403;
    *(uint64_t*)0x7fff001fef60 = v5774;

    // 0x141375438: cmp r9, rax
    *(bytes<0>*)<sym> = v5843;

    // 0x141375442: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141375467: mov qword ptr [r13 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v5948;

    // 0x1413754bf: mov qword ptr [r13 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v6051;

    // 0x1404791df: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x91;
    *(uint64_t*)0x7fff001fee38 = 0x1404791e4;

    // 0x1404791ec: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x91;
    *(uint64_t*)0x7fff001feff8 = 0x1404791f0;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t404;
    *(uint8_t*)0x7fff001feff6 = t405;
    *(uint8_t*)0x7fff001feff5 = t406;
    *(uint8_t*)0x7fff001feff4 = t407;
    *(uint8_t*)0x7fff001feff3 = t408;
    *(uint8_t*)0x7fff001feff2 = t409;
    *(uint8_t*)0x7fff001feff1 = t410;
    *(uint64_t*)0x7fff001feff0 = v6297;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t411;
    *(uint8_t*)0x7fff001fefee = t412;
    *(uint8_t*)0x7fff001fefed = t413;
    *(uint8_t*)0x7fff001fefec = t414;
    *(uint8_t*)0x7fff001fefeb = t415;
    *(uint8_t*)0x7fff001fefea = t416;
    *(uint8_t*)0x7fff001fefe9 = t417;
    *(uint64_t*)0x7fff001fefe8 = v6273;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t418;
    *(uint8_t*)0x7fff001fefe6 = t419;
    *(uint8_t*)0x7fff001fefe5 = t420;
    *(uint8_t*)0x7fff001fefe4 = t421;
    *(uint8_t*)0x7fff001fefe3 = t422;
    *(uint8_t*)0x7fff001fefe2 = t423;
    *(uint8_t*)0x7fff001fefe1 = t424;
    *(uint64_t*)0x7fff001fefe0 = v6295;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6271;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t425;
    *(uint8_t*)0x7fff001fefd6 = t426;
    *(uint8_t*)0x7fff001fefd5 = t427;
    *(uint8_t*)0x7fff001fefd4 = t428;
    *(uint8_t*)0x7fff001fefd3 = t429;
    *(uint8_t*)0x7fff001fefd2 = t430;
    *(uint8_t*)0x7fff001fefd1 = t431;
    *(uint64_t*)0x7fff001fefd0 = v6281;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t432;
    *(uint8_t*)0x7fff001fefce = t433;
    *(uint8_t*)0x7fff001fefcd = t434;
    *(uint8_t*)0x7fff001fefcc = t435;
    *(uint8_t*)0x7fff001fefcb = t436;
    *(uint8_t*)0x7fff001fefca = t437;
    *(uint8_t*)0x7fff001fefc9 = t438;
    *(uint64_t*)0x7fff001fefc8 = v6313;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t439;
    *(uint8_t*)0x7fff001fefc6 = t440;
    *(uint8_t*)0x7fff001fefc5 = t441;
    *(uint8_t*)0x7fff001fefc4 = t442;
    *(uint8_t*)0x7fff001fefc3 = t443;
    *(uint8_t*)0x7fff001fefc2 = t444;
    *(uint8_t*)0x7fff001fefc1 = t445;
    *(uint64_t*)0x7fff001fefc0 = v6311;

    // 0x14001abfa: movdqa xmmword ptr [rsp + 0x110], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14001ac04: movdqa xmmword ptr [rsp + 0x100], xmm9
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

    // 0x14001ac0e: movdqa xmmword ptr [rsp + 0xf0], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14001ac18: movdqa xmmword ptr [rsp + 0xe0], xmm7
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

    // 0x14001ac21: movdqa xmmword ptr [rsp + 0xd0], xmm6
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

    // 0x14001ac8e: call 0x14027c200
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x1;
    *(uint8_t*)0x7fff001fee99 = 0xac;
    *(uint64_t*)0x7fff001fee98 = 0x14001ac93;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = 0xad08c72b5f94260c;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = 0xad08c72b5f94232c;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x7f;
    *(uint8_t*)0x7fff001fee94 = 0xff;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x1f;
    *(uint8_t*)0x7fff001fee91 = 0xf0;
    *(uint64_t*)0x7fff001fee90 = v6530;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x27;
    *(uint8_t*)0x7fff001fee89 = 0xc3;
    *(uint64_t*)0x7fff001fee88 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee87 = 0x1;
    *(uint8_t*)0x7fff001fee86 = 0x1;
    *(uint8_t*)0x7fff001fee85 = 0x1;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x1;
    *(uint8_t*)0x7fff001fee82 = 0x1;
    *(uint8_t*)0x7fff001fee81 = 0x1;
    *(uint64_t*)0x7fff001fee80 = v6632;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = 0xad;
    *(uint8_t*)0x7fff001fee7e = 0x8;
    *(uint8_t*)0x7fff001fee7d = 0xc7;
    *(uint8_t*)0x7fff001fee7c = 0x2b;
    *(uint8_t*)0x7fff001fee7b = 0x5f;
    *(uint8_t*)0x7fff001fee7a = 0x94;
    *(uint8_t*)0x7fff001fee79 = 0x26;
    *(uint64_t*)0x7fff001fee78 = v6591;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v6634;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v6607;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v6628;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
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

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x27;
    *(uint8_t*)0x7fff001fee29 = 0xc3;
    *(uint64_t*)0x7fff001fee28 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee27 = 0x7;
    *(uint8_t*)0x7fff001fee26 = 0x1;
    *(uint8_t*)0x7fff001fee25 = 0x15;
    *(uint8_t*)0x7fff001fee24 = 0xf7;
    *(uint8_t*)0x7fff001fee23 = 0x55;
    *(uint8_t*)0x7fff001fee22 = 0x9;
    *(uint8_t*)0x7fff001fee21 = 0xfc;
    *(uint64_t*)0x7fff001fee20 = v6528;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x3;
    *(uint8_t*)0x7fff001fee11 = 0x6;
    *(uint32_t*)0x7fff001fee10 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee17 = 0x2;
    *(uint8_t*)0x7fff001fee16 = 0x10;
    *(uint8_t*)0x7fff001fee15 = 0x8;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee1b = 0x7f;
    *(uint8_t*)0x7fff001fee1a = 0xba;
    *(uint8_t*)0x7fff001fee19 = 0xe3;
    *(uint32_t*)0x7fff001fee18 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee1f = 0xbf;
    *(uint8_t*)0x7fff001fee1e = 0xeb;
    *(uint8_t*)0x7fff001fee1d = 0xfb;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint32_t*)0x7fff001fee1c = 0xbfebfbff;
```
