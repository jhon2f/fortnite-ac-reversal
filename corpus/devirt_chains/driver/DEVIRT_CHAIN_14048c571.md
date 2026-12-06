# Devirtualized pseudocode — chain driver_14048c571

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048c571` |
| seed | `0x472c1c34efd3f251` |
| insns_emulated | `1002` |
| expected_insns | `858` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 881 |
| raw mem_writes | 1333 |
| stmts after lifting | 2214 |
| constant-only writes before fold | 1163 |
| constant-only writes after fold  | 1163 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 631 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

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
    t1 = (v2942 ^ v2938)
    t2 = (v2944 * v2938)
    t3 = (v2955 >> 0x3c)
    t4 = (v2964 >> 0x20)
    t5 = (v2966 >> (zext<64>(extract<7:0>(v2957)) & 0x3f))
    t6 = (v2973 ^ v2951)
    t7 = (v2992 * v2938)
    t8 = (v3005 ^ v3003)
    t9 = (v3007 * v3003)
   t10 = (v3018 >> 0x3c)
   t11 = (v3027 >> 0x20)
   t12 = (v3029 >> (zext<64>(extract<7:0>(v3020)) & 0x3f))
   t13 = (v3036 ^ v3014)
   t14 = (v3043 * v3003)
   t15 = (v3050 ^ v2999)
   t16 = (v3061 ^ v3054)
   t17 = (v3083 ^ v3081)
   t18 = (v3096 * v3081)
   t19 = (v3107 >> 0x3c)
   t20 = (v3116 >> 0x20)
   t21 = (v3118 >> (zext<64>(extract<7:0>(v3109)) & 0x3f))
   t22 = (v3125 ^ v3103)
   t23 = (v3132 * v3081)
   t24 = (v3139 ^ v2999)
   t25 = (v3163 ^ v3161)
   t26 = (v3165 * v3161)
   t27 = (v3176 >> 0x3c)
   t28 = (v3185 >> 0x20)
   t29 = (v3187 >> (zext<64>(extract<7:0>(v3178)) & 0x3f))
   t30 = (v3201 ^ v3143)
   t31 = (v3194 ^ v3172)
   t32 = (v3221 * v3161)
   t33 = (v3228 ^ v2999)
   t34 = (v3267 ^ v3260)
   t35 = concat(0x0, ((v3281 == 1) ? 0x1 : 0x0))
   t36 = (v3276 | v3203)
   t37 = (v3666 | v3063)
   t38 = concat(0x0, ((v3678 == 0) ? 0x1 : 0x0))
   t39 = concat(0x0, (((v3678 == 0) ? 0x1 : 0x0) & 0x64))
   t40 = zext<?>(v3697)
   t41 = (v3698 | v3635)
   t42 = (v3707 * v3700)
   t43 = (v3713 + v3709)
   t44 = (v3921 ^ v3919)
   t45 = (v3923 * v3919)
   t46 = (v3934 >> 0x3c)
   t47 = (v3943 >> 0x20)
   t48 = (v3945 >> (zext<64>(extract<7:0>(v3936)) & 0x3f))
   t49 = (v3952 ^ v3930)
   t50 = (v3978 * v3919)
   t51 = (v3993 ^ v3991)
   t52 = (v3995 * v3991)
   t53 = (v4006 >> 0x3c)
   t54 = (v4015 >> 0x20)
   t55 = (v4017 >> (zext<64>(extract<7:0>(v4008)) & 0x3f))
   t56 = (v4024 ^ v4002)
   t57 = (v4040 ^ v4038)
   t58 = (v4042 * v4038)
   t59 = (v4053 >> 0x3c)
   t60 = (v4062 >> 0x20)
   t61 = (v4064 >> (zext<64>(extract<7:0>(v4055)) & 0x3f))
   t62 = (v4031 * v3991)
   t63 = (v4071 ^ v4049)
   t64 = (v4082 * v4038)
   t65 = (v4089 ^ v4078)
   t66 = (v4102 ^ v4100)
   t67 = (v4104 * v4100)
   t68 = (v4115 >> 0x3c)
   t69 = (v4124 >> 0x20)
   t70 = (v4126 >> (zext<64>(extract<7:0>(v4117)) & 0x3f))
   t71 = (v4140 ^ v4093)
   t72 = (v4133 ^ v4111)
   t73 = (v4149 * v4100)
   t74 = (v3723 * v2055)
   t75 = (v4156 ^ v4078)
   t76 = (v4182 ^ v4175)
   t77 = (v3989 ^ v4078)
   t78 = (v4209 + v4191)
   t79 = (v4184 | v4142)
   t80 = concat(0x0, ((v4231 == 1) ? 0x1 : 0x0))
   t81 = (v4237 ^ v4235)
   t82 = (v4239 * v4235)
   t83 = (v4250 >> 0x3c)
   t84 = (v4259 >> 0x20)
   t85 = (v4261 >> (zext<64>(extract<7:0>(v4252)) & 0x3f))
   t86 = (v4268 ^ v4246)
   t87 = (v4275 * v4235)
   t88 = (v4282 ^ v4078)
   t89 = concat(0x0, ((v4301 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v4307)
   t91 = (v4211 * v4308)
   t92 = (v4365 ^ v4363)
   t93 = (v4367 * v4363)
   t94 = (v4378 >> 0x3c)
   t95 = (v4387 >> 0x20)
   t96 = (v4389 >> (zext<64>(extract<7:0>(v4380)) & 0x3f))
   t97 = (v4396 ^ v4374)
   t98 = (v4403 * v4363)
   t99 = (v4416 ^ v4414)
  t100 = (v4418 * v4414)
  t101 = (v4429 >> 0x3c)
  t102 = (v4438 >> 0x20)
  t103 = (v4440 >> (zext<64>(extract<7:0>(v4431)) & 0x3f))
  t104 = (v4447 ^ v4425)
  t105 = (v4454 * v4414)
  t106 = (v4461 ^ v4410)
  t107 = (v4472 ^ v4465)
  t108 = (v4483 ^ v4481)
  t109 = (v4485 * v4481)
  t110 = (v4496 >> 0x3c)
  t111 = (v4505 >> 0x20)
  t112 = (v4507 >> (zext<64>(extract<7:0>(v4498)) & 0x3f))
  t113 = (v4514 ^ v4492)
  t114 = (v4521 * v4481)
  t115 = (v4528 ^ v4410)
  t116 = (v4541 ^ v4539)
  t117 = (v4543 * v4539)
  t118 = (v4554 >> 0x3c)
  t119 = (v4563 >> 0x20)
  t120 = (v4565 >> (zext<64>(extract<7:0>(v4556)) & 0x3f))
  t121 = (v4579 ^ v4532)
  t122 = (v4581 | v4474)
  t123 = (v4572 ^ v4550)
  t124 = (v4595 * v4539)
  t125 = (v4602 ^ v4410)
  t126 = (v4613 ^ v4606)
  t127 = (v4655 - v4326)
  t128 = (v4657 + 0x1b2db)
  t129 = (v4615 | v4588)
  t130 = concat(0x0, ((v4682 == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v4688)
  t132 = (v4698 ^ v4696)
  t133 = (v4700 * v4696)
  t134 = (v4711 >> 0x3c)
  t135 = (v4720 >> 0x20)
  t136 = (v4722 >> (zext<64>(extract<7:0>(v4713)) & 0x3f))
  t137 = (v4729 ^ v4707)
  t138 = (v4736 * v4696)
  t139 = (v4743 ^ v4410)
  t140 = (v4673 + v4326)
  t141 = (v4747 - v4754)
  t142 = (v4770 + v4762)
  t143 = (v4772 * v4689)
  t144 = (v4780 + v4754)
  t145 = (v4803 - v4784)
  t146 = (v4830 | v3063)
  t147 = concat(extract<63:8>(v4410), ((v4837 == 1) ? 0x1 : 0x0))
  t148 = concat(extract<63:8>(v4410), (((v4837 == 1) ? 0x1 : 0x0) & 0x1))
  t149 = (v4949 ^ v4947)
  t150 = (v4951 * v4947)
  t151 = (v4962 >> 0x3c)
  t152 = (v4971 >> 0x20)
  t153 = (v4975 >> (zext<64>(extract<7:0>(v4964)) & 0x3f))
  t154 = zext<?>(v4990)
  t155 = zext<?>(v4995)
  t156 = (v4982 ^ v4973)
  t157 = (v5014 * v4947)
  t158 = (v5021 ^ v2999)
  t159 = (v5043 - v4784)
  t160 = (v5045 - v4826)
  t161 = (v5101 + v5053)
  t162 = (v5103 * v4996)
  t163 = (v4826 + v5140)
  t164 = (v5144 + v4784)
  t165 = (v5154 - v4784)
  t166 = (v5156 - v4826)
  t167 = (v5164 - v5140)
  t168 = (v5180 - v5146)
  t169 = (v5172 - v5192)
  t170 = (v5204 + v5196)
  t171 = (v5146 + v4841)
  t172 = (v5214 + v5192)
  t173 = (v5230 + v5222)
  t174 = (v5267 - v4854)
  t175 = (v5282 + v5274)
  t176 = (v5292 | v5294)
  t177 = (v5296 * v5284)
  t178 = (v5303 + v4854)
  t179 = (v5408 - v5438)
  t180 = (v5456 * v4854)
  t181 = (v5303 + v5464)
  t182 = (v5458 - v5468)
  t183 = (v5294 | v5484)
  t184 = (v5497 | v5486)
  t185 = (v5513 | v4689)
  t186 = (v5528 | v5504)
  t187 = (v5551 * v5544)
  t188 = (v5557 + v5553)
  t189 = (v5559 * v5578)
  t190 = (v5578 - v5438)
  t191 = (v5599 + v5569)
  t192 = (v5476 * v5511)
  t193 = (v5607 - v5615)
  t194 = (v5621 - v5464)
  t195 = (v5637 + v5629)
  t196 = (v5580 - v5438)
  t197 = (v5651 - v5615)
  t198 = (v5659 - v5464)
  t199 = (v5667 - v5647)
  t200 = (v5683 + v5675)
  t201 = (v5464 + v5438)
  t202 = (v5693 + v5615)
  t203 = (v5701 + v5647)
  t204 = (v5729 - v5731)
  t205 = (v5743 + v5731)
  t206 = (v5768 * v3917)
  t207 = (v5774 | v5486)
  t208 = (v5776 * v3917)
  t209 = (v5789 * v5787)
  t210 = (v5791 + v5770)
  t211 = (v5783 * v5766)
  t212 = (v5619 | v5462)
  t213 = (v5816 * v3917)
  t214 = (v5818 + v5803)
  t215 = (v5822 * v5807)
  t216 = (v3917 * v5787)
  t217 = (v5834 + v5803)
  t218 = (v5795 + v5830)
  t219 = (v5838 - v5830)
  t220 = (v5862 + v5846)
  t221 = (v5923 * v5925)
  t222 = -(v5953)
  t223 = (v5973 + v5965)
  t224 = (v5997 * v6029)
  t225 = (v5957 + v6031)
  t226 = (v6005 - v6031)
  t227 = (v6013 - v6031)
  t228 = (v6059 - v6031)
  t229 = (v6035 + v6069)
  t230 = (v6051 - v6069)
  t231 = (v6061 - v6069)
  t232 = (v6081 * v6097)
  t233 = (v6073 + v6099)
  t234 = (v6089 - v6099)
  t235 = (v6119 + v6103)
  t236 = concat(extract<63:8>(v6099), 0x0)
  t237 = concat(extract<63:8>(v6099), 0x64)
  t238 = (v6153 * v6155)
  t239 = (v6170 * v6155)
  t240 = (v6183 * v6181)
  t241 = (v6185 + v6157)
  t242 = (v6177 * v6151)
  t243 = (v6201 * v6155)
  t244 = (v6203 + v6197)
  t245 = (v6189 + v6215)
  t246 = (v6197 - v6215)
  t247 = (v6235 * v6155)
  t248 = (v6155 * v6181)
  t249 = (v6237 + v6227)
  t250 = (v6241 + v6227)
  t251 = (v6245 * v6097)
  t252 = (v6219 + v6263)
  t253 = (v6261 - v6263)
  t254 = (v6283 + v6267)
  t255 = (v6613 - v6584)
  t256 = (v6615 * v6606)
  t257 = (v6627 - v6623)
  t258 = (v6643 + v6623)
  t259 = (v6647 + v6584)
  t260 = (v6674 + v4191)
  t261 = (v6676 * v4308)
  t262 = (v6688 - v6684)
  t263 = (v6698 + v6684)
  t264 = (v6710 - v6702)
  t265 = (v6720 + v6712)
  t266 = (v6722 * v6604)
  t267 = (v6730 + v6736)
  t268 = (v6738 + v6702)
  t269 = (v6748 - v6740)
  t270 = (v6702 + v6736)
  t271 = (v6758 + v6730)
  t272 = (v6774 + v6766)
  t273 = (v5486 * v6840)
  t274 = (v6846 + v6842)
  t275 = (v6848 * v4689)
  t276 = (v6842 - v6856)
  t277 = (v6868 + v6860)
  t278 = (v6838 * v6882)
  t279 = (v6860 - v6878)
  t280 = (v6882 + v6888)
  t281 = (v6896 * v6734)
  t282 = (v6888 - v6904)
  t283 = (v6916 + v6908)
  t284 = (v6908 - v6926)
  t285 = (v6938 + v6930)
  t286 = (v6884 + v3884)
  t287 = (v6952 + v6856)
  t288 = (v6960 + v6878)
  t289 = (v6968 + v6904)
  t290 = (v6976 + v6926)
  t291 = (v7000 + v6992)
  t292 = (v7002 + v6457)
  t293 = (v7102 * v7317)
  t294 = (v7323 >> 0x20)
  t295 = (v7332 >> 0x3c)
  t296 = (v7325 >> (zext<64>(extract<7:0>(v7334)) & 0x3f))
  t297 = (v7341 ^ v7319)
  t298 = (v7350 * v7317)
  t299 = (v7357 ^ v7313)
  t300 = (v7368 * v7361)
  t301 = (v7374 ^ v7370)
  t302 = concat(extract<63:8>(v7376), 0x0)
  t303 = concat(extract<63:8>(v7376), 0x8)
  t304 = extract<63:56>(v2048)
  t305 = extract<55:48>(v2048)
  t306 = extract<47:40>(v2048)
  t307 = extract<39:32>(v2048)
  t308 = extract<31:24>(v2048)
  t309 = extract<23:16>(v2048)
  t310 = extract<15:8>(v2048)
  t311 = extract<63:56>(v2050)
  t312 = extract<55:48>(v2050)
  t313 = extract<47:40>(v2050)
  t314 = extract<39:32>(v2050)
  t315 = extract<31:24>(v2050)
  t316 = extract<23:16>(v2050)
  t317 = extract<15:8>(v2050)
  t318 = extract<63:56>(v2054)
  t319 = extract<55:48>(v2054)
  t320 = extract<47:40>(v2054)
  t321 = extract<39:32>(v2054)
  t322 = extract<31:24>(v2054)
  t323 = extract<23:16>(v2054)
  t324 = extract<15:8>(v2054)
  t325 = extract<63:56>(v2058)
  t326 = extract<55:48>(v2058)
  t327 = extract<47:40>(v2058)
  t328 = extract<39:32>(v2058)
  t329 = extract<31:24>(v2058)
  t330 = extract<23:16>(v2058)
  t331 = extract<15:8>(v2058)
  t332 = extract<63:56>(v2056)
  t333 = extract<55:48>(v2056)
  t334 = extract<47:40>(v2056)
  t335 = extract<39:32>(v2056)
  t336 = extract<31:24>(v2056)
  t337 = extract<23:16>(v2056)
  t338 = extract<15:8>(v2056)
  t339 = extract<63:56>(v2051)
  t340 = extract<55:48>(v2051)
  t341 = extract<47:40>(v2051)
  t342 = extract<39:32>(v2051)
  t343 = extract<31:24>(v2051)
  t344 = extract<23:16>(v2051)
  t345 = extract<15:8>(v2051)
  t346 = extract<63:56>(v2053)
  t347 = extract<55:48>(v2053)
  t348 = extract<47:40>(v2053)
  t349 = extract<39:32>(v2053)
  t350 = extract<31:24>(v2053)
  t351 = extract<23:16>(v2053)
  t352 = extract<15:8>(v2053)
  t353 = extract<63:56>(v2055)
  t354 = extract<55:48>(v2055)
  t355 = extract<47:40>(v2055)
  t356 = extract<39:32>(v2055)
  t357 = extract<31:24>(v2055)
  t358 = extract<23:16>(v2055)
  t359 = extract<15:8>(v2055)
  t360 = extract<63:56>(v2057)
  t361 = extract<55:48>(v2057)
  t362 = extract<47:40>(v2057)
  t363 = extract<39:32>(v2057)
  t364 = extract<31:24>(v2057)
  t365 = extract<23:16>(v2057)
  t366 = extract<15:8>(v2057)
  t367 = extract<63:56>(v2403)
  t368 = extract<55:48>(v2403)
  t369 = extract<47:40>(v2403)
  t370 = extract<39:32>(v2403)
  t371 = extract<31:24>(v2403)
  t372 = extract<23:16>(v2403)
  t373 = extract<15:8>(v2403)
  t374 = extract<63:56>(v2059)
  t375 = extract<55:48>(v2059)
  t376 = extract<47:40>(v2059)
  t377 = extract<39:32>(v2059)
  t378 = extract<31:24>(v2059)
  t379 = extract<23:16>(v2059)
  t380 = extract<15:8>(v2059)
  t381 = extract<63:56>(v2049)
  t382 = extract<55:48>(v2049)
  t383 = extract<47:40>(v2049)
  t384 = extract<39:32>(v2049)
  t385 = extract<31:24>(v2049)
  t386 = extract<23:16>(v2049)
  t387 = extract<15:8>(v2049)
  t388 = extract<63:56>(v3063)
  t389 = extract<55:48>(v3063)
  t390 = extract<47:40>(v3063)
  t391 = extract<39:32>(v3063)
  t392 = extract<31:24>(v3063)
  t393 = extract<23:16>(v3063)
  t394 = extract<15:8>(v3063)
  t395 = extract<63:56>(v2940)
  t396 = extract<55:48>(v2940)
  t397 = extract<47:40>(v2940)
  t398 = extract<39:32>(v2940)
  t399 = extract<31:24>(v2940)
  t400 = extract<23:16>(v2940)
  t401 = extract<15:8>(v2940)
  t402 = extract<63:56>(v2999)
  t403 = extract<55:48>(v2999)
  t404 = extract<47:40>(v2999)
  t405 = extract<39:32>(v2999)
  t406 = extract<31:24>(v2999)
  t407 = extract<23:16>(v2999)
  t408 = extract<15:8>(v2999)
  t409 = extract<63:56>(v3203)
  t410 = extract<55:48>(v3203)
  t411 = extract<47:40>(v3203)
  t412 = extract<39:32>(v3203)
  t413 = extract<31:24>(v3203)
  t414 = extract<23:16>(v3203)
  t415 = extract<15:8>(v3203)
  t416 = (((v3678 == 0) ? 0x1 : 0x0) & 0x64)
  t417 = zext<?>(v3696)
  t418 = extract<63:56>(v4160)
  t419 = extract<55:48>(v4160)
  t420 = extract<47:40>(v4160)
  t421 = extract<39:32>(v4160)
  t422 = extract<31:24>(v4160)
  t423 = extract<23:16>(v4160)
  t424 = extract<15:8>(v4160)
  t425 = extract<63:56>(v4191)
  t426 = extract<55:48>(v4191)
  t427 = extract<47:40>(v4191)
  t428 = extract<39:32>(v4191)
  t429 = extract<31:24>(v4191)
  t430 = extract<23:16>(v4191)
  t431 = extract<15:8>(v4191)
  t432 = (v4286 - v4293)
  t433 = (extract<31:0>(v4305) & extract<31:0>(v4233))
  t434 = extract<63:56>(v4308)
  t435 = extract<55:48>(v4308)
  t436 = extract<47:40>(v4308)
  t437 = extract<39:32>(v4308)
  t438 = extract<31:24>(v4307)
  t439 = extract<23:16>(v4307)
  t440 = extract<15:8>(v4307)
  t441 = (extract<31:0>(v4686) & 0x1)
  t442 = extract<63:56>(v4856)
  t443 = extract<55:48>(v4856)
  t444 = extract<47:40>(v4856)
  t445 = extract<39:32>(v4856)
  t446 = extract<31:24>(v4856)
  t447 = extract<23:16>(v4856)
  t448 = extract<15:8>(v4856)
  t449 = extract<63:56>(v4869)
  t450 = extract<55:48>(v4869)
  t451 = extract<47:40>(v4869)
  t452 = extract<39:32>(v4869)
  t453 = extract<31:24>(v4869)
  t454 = extract<23:16>(v4869)
  t455 = extract<15:8>(v4869)
  t456 = extract<63:56>(v4882)
  t457 = extract<55:48>(v4882)
  t458 = extract<47:40>(v4882)
  t459 = extract<39:32>(v4882)
  t460 = extract<31:24>(v4882)
  t461 = extract<23:16>(v4882)
  t462 = extract<15:8>(v4882)
  t463 = extract<63:56>(v4895)
  t464 = extract<55:48>(v4895)
  t465 = extract<47:40>(v4895)
  t466 = extract<39:32>(v4895)
  t467 = extract<31:24>(v4895)
  t468 = extract<23:16>(v4895)
  t469 = extract<15:8>(v4895)
  t470 = extract<63:56>(v4908)
  t471 = extract<55:48>(v4908)
  t472 = extract<47:40>(v4908)
  t473 = extract<39:32>(v4908)
  t474 = extract<31:24>(v4908)
  t475 = extract<23:16>(v4908)
  t476 = extract<15:8>(v4908)
  t477 = (((v4837 == 1) ? 0x1 : 0x0) & 0x1)
  t478 = zext<?>(v4989)
  t479 = (extract<31:0>(v4993) & v4990)
  t480 = extract<63:56>(v4996)
  t481 = extract<55:48>(v4996)
  t482 = extract<47:40>(v4996)
  t483 = extract<39:32>(v4996)
  t484 = extract<31:24>(v4995)
  t485 = extract<23:16>(v4995)
  t486 = extract<15:8>(v4995)
  t487 = extract<63:56>(v5025)
  t488 = extract<55:48>(v5025)
  t489 = extract<47:40>(v5025)
  t490 = extract<39:32>(v5025)
  t491 = extract<31:24>(v5025)
  t492 = extract<23:16>(v5025)
  t493 = extract<15:8>(v5025)
  t494 = extract<63:56>(v5244)
  t495 = extract<55:48>(v5244)
  t496 = extract<47:40>(v5244)
  t497 = extract<39:32>(v5244)
  t498 = extract<31:24>(v5244)
  t499 = extract<23:16>(v5244)
  t500 = extract<15:8>(v5244)
  t501 = extract<63:56>(v4689)
  t502 = extract<55:48>(v4689)
  t503 = extract<47:40>(v4689)
  t504 = extract<39:32>(v4689)
  t505 = extract<31:24>(v4688)
  t506 = extract<23:16>(v4688)
  t507 = extract<15:8>(v4688)
  t508 = extract<63:56>(v5584)
  t509 = extract<55:48>(v5584)
  t510 = extract<47:40>(v5584)
  t511 = extract<39:32>(v5584)
  t512 = extract<31:24>(v5584)
  t513 = extract<23:16>(v5584)
  t514 = extract<15:8>(v5584)
  t515 = extract<63:56>(v5747)
  t516 = extract<55:48>(v5747)
  t517 = extract<47:40>(v5747)
  t518 = extract<39:32>(v5747)
  t519 = extract<31:24>(v5747)
  t520 = extract<23:16>(v5747)
  t521 = extract<15:8>(v5747)
  t522 = extract<63:56>(v5868)
  t523 = extract<55:48>(v5868)
  t524 = extract<47:40>(v5868)
  t525 = extract<39:32>(v5868)
  t526 = extract<31:24>(v5868)
  t527 = extract<23:16>(v5868)
  t528 = extract<15:8>(v5868)
  t529 = extract<63:56>(v6123)
  t530 = extract<55:48>(v6123)
  t531 = extract<47:40>(v6123)
  t532 = extract<39:32>(v6123)
  t533 = extract<31:24>(v6123)
  t534 = extract<23:16>(v6123)
  t535 = extract<15:8>(v6123)
  t536 = extract<63:56>(v6287)
  t537 = extract<55:48>(v6287)
  t538 = extract<47:40>(v6287)
  t539 = extract<39:32>(v6287)
  t540 = extract<31:24>(v6287)
  t541 = extract<23:16>(v6287)
  t542 = extract<15:8>(v6287)
  t543 = extract<63:56>(v6457)
  t544 = extract<55:48>(v6457)
  t545 = extract<47:40>(v6457)
  t546 = extract<39:32>(v6457)
  t547 = extract<31:24>(v6457)
  t548 = extract<23:16>(v6457)
  t549 = extract<15:8>(v6457)
  t550 = extract<63:56>(v5721)
  t551 = extract<55:48>(v5721)
  t552 = extract<47:40>(v5721)
  t553 = extract<39:32>(v5721)
  t554 = extract<31:24>(v5721)
  t555 = extract<23:16>(v5721)
  t556 = extract<15:8>(v5721)
  t557 = extract<63:56>(v6481)
  t558 = extract<55:48>(v6481)
  t559 = extract<47:40>(v6481)
  t560 = extract<39:32>(v6481)
  t561 = extract<31:24>(v6481)
  t562 = extract<23:16>(v6481)
  t563 = extract<15:8>(v6481)
  t564 = extract<63:56>(v6494)
  t565 = extract<55:48>(v6494)
  t566 = extract<47:40>(v6494)
  t567 = extract<39:32>(v6494)
  t568 = extract<31:24>(v6494)
  t569 = extract<23:16>(v6494)
  t570 = extract<15:8>(v6494)
  t571 = extract<63:56>(v6507)
  t572 = extract<55:48>(v6507)
  t573 = extract<47:40>(v6507)
  t574 = extract<39:32>(v6507)
  t575 = extract<31:24>(v6507)
  t576 = extract<23:16>(v6507)
  t577 = extract<15:8>(v6507)
  t578 = extract<63:56>(v6520)
  t579 = extract<55:48>(v6520)
  t580 = extract<47:40>(v6520)
  t581 = extract<39:32>(v6520)
  t582 = extract<31:24>(v6520)
  t583 = extract<23:16>(v6520)
  t584 = extract<15:8>(v6520)
  t585 = extract<63:56>(v6533)
  t586 = extract<55:48>(v6533)
  t587 = extract<47:40>(v6533)
  t588 = extract<39:32>(v6533)
  t589 = extract<31:24>(v6533)
  t590 = extract<23:16>(v6533)
  t591 = extract<15:8>(v6533)
  t592 = extract<63:56>(v6591)
  t593 = extract<55:48>(v6591)
  t594 = extract<47:40>(v6591)
  t595 = extract<39:32>(v6591)
  t596 = extract<31:24>(v6591)
  t597 = extract<23:16>(v6591)
  t598 = extract<15:8>(v6591)
  t599 = extract<63:56>(v6655)
  t600 = extract<55:48>(v6655)
  t601 = extract<47:40>(v6655)
  t602 = extract<39:32>(v6655)
  t603 = extract<31:24>(v6655)
  t604 = extract<23:16>(v6655)
  t605 = extract<15:8>(v6655)
  t606 = extract<63:56>(v6790)
  t607 = extract<55:48>(v6790)
  t608 = extract<47:40>(v6790)
  t609 = extract<39:32>(v6790)
  t610 = extract<31:24>(v6790)
  t611 = extract<23:16>(v6790)
  t612 = extract<15:8>(v6790)
  t613 = extract<63:56>(v7082)
  t614 = extract<55:48>(v7082)
  t615 = extract<47:40>(v7082)
  t616 = extract<39:32>(v7082)
  t617 = extract<31:24>(v7082)
  t618 = extract<23:16>(v7082)
  t619 = extract<15:8>(v7082)
  t620 = extract<63:56>(v7058)
  t621 = extract<55:48>(v7058)
  t622 = extract<47:40>(v7058)
  t623 = extract<39:32>(v7058)
  t624 = extract<31:24>(v7058)
  t625 = extract<23:16>(v7058)
  t626 = extract<15:8>(v7058)
  t627 = extract<63:56>(v7080)
  t628 = extract<55:48>(v7080)
  t629 = extract<47:40>(v7080)
  t630 = extract<39:32>(v7080)
  t631 = extract<31:24>(v7080)
  t632 = extract<23:16>(v7080)
  t633 = extract<15:8>(v7080)
  t634 = extract<63:56>(v7066)
  t635 = extract<55:48>(v7066)
  t636 = extract<47:40>(v7066)
  t637 = extract<39:32>(v7066)
  t638 = extract<31:24>(v7066)
  t639 = extract<23:16>(v7066)
  t640 = extract<15:8>(v7066)
  t641 = extract<63:56>(v7098)
  t642 = extract<55:48>(v7098)
  t643 = extract<47:40>(v7098)
  t644 = extract<39:32>(v7098)
  t645 = extract<31:24>(v7098)
  t646 = extract<23:16>(v7098)
  t647 = extract<15:8>(v7098)
  t648 = extract<63:56>(v7096)
  t649 = extract<55:48>(v7096)
  t650 = extract<47:40>(v7096)
  t651 = extract<39:32>(v7096)
  t652 = extract<31:24>(v7096)
  t653 = extract<23:16>(v7096)
  t654 = extract<15:8>(v7096)
  t655 = (v7376 - 0x40)
  t656 = (v7376 - 0x320)
  t657 = extract<63:56>(v7315)
  t658 = extract<55:48>(v7315)
  t659 = extract<47:40>(v7315)
  t660 = extract<39:32>(v7315)
  t661 = extract<31:24>(v7315)
  t662 = extract<23:16>(v7315)
  t663 = extract<15:8>(v7315)
  t664 = extract<63:56>(v7376)
  t665 = extract<55:48>(v7376)
  t666 = extract<47:40>(v7376)
  t667 = extract<39:32>(v7376)
  t668 = extract<31:24>(v7376)
  t669 = extract<23:16>(v7376)
  t670 = extract<15:8>(v7376)
  t671 = extract<63:56>(v7313)
  t672 = extract<55:48>(v7313)
  t673 = extract<47:40>(v7313)
  t674 = extract<39:32>(v7313)
  t675 = extract<31:24>(v7313)
  t676 = extract<23:16>(v7313)
  t677 = extract<15:8>(v7313)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14019a7db: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141cb8f7a: mov rbp, rsp
    rbp = v2770;

    // 0x141cb8f84: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x141cb8f90: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x141cb8fbf: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141cb8fee: imul r10, rcx
    r10 = v2882;

    // 0x141cb9023: mov rax, rdx
    rax = v2851;

    // 0x141cb9026: mov r9, rdx
    r9 = v2851;

    // 0x141cb9029: xor r9, rdi
    r9 = t1;

    // 0x141cb902c: imul r9, rdi
    r9 = t2;

    // 0x141cb9030: mov rcx, r9
    rcx = v2951;

    // 0x141cb9033: shr rcx, 0x3c
    rcx = t3;

    // 0x141cb9037: mov rdx, r9
    rdx = v2951;

    // 0x141cb903a: shr rdx, 0x20
    rdx = t4;

    // 0x141cb903e: shr rdx, cl
    rdx = t5;

    // 0x141cb904e: mov r11, rcx
    r11 = v2982;

    // 0x141cb9051: xor rdx, r9
    rdx = t6;

    // 0x141cb9054: imul rdx, rdi
    rdx = t7;

    // 0x141cb9062: mov rdi, rax
    rdi = v2940;

    // 0x141cb9065: xor rdi, rsi
    rdi = t8;

    // 0x141cb9068: imul rdi, rsi
    rdi = t9;

    // 0x141cb906c: mov rcx, rdi
    rcx = v3014;

    // 0x141cb906f: shr rcx, 0x3c
    rcx = t10;

    // 0x141cb9073: mov r9, rdi
    r9 = v3014;

    // 0x141cb9076: shr r9, 0x20
    r9 = t11;

    // 0x141cb907a: shr r9, cl
    r9 = t12;

    // 0x141cb907d: xor r9, rdi
    r9 = t13;

    // 0x141cb9080: imul r9, rsi
    r9 = t14;

    // 0x141cb9084: xor r9, rdx
    r9 = t15;

    // 0x141cb9091: xor rcx, r9
    rcx = t16;

    // 0x141cb90a2: mov r9, rax
    r9 = v2940;

    // 0x141cb90a9: xor r9, rdi
    r9 = t17;

    // 0x141cb90ac: imul r9, rdi
    r9 = t18;

    // 0x141cb90b0: mov rcx, r9
    rcx = v3103;

    // 0x141cb90b3: shr rcx, 0x3c
    rcx = t19;

    // 0x141cb90b7: mov rsi, r9
    rsi = v3103;

    // 0x141cb90ba: shr rsi, 0x20
    rsi = t20;

    // 0x141cb90be: shr rsi, cl
    rsi = t21;

    // 0x141cb90c1: xor rsi, r9
    rsi = t22;

    // 0x141cb90c4: imul rsi, rdi
    rsi = t23;

    // 0x141cb90c8: xor rsi, rdx
    rsi = t24;

    // 0x141cb90d9: mov r9, rax
    r9 = v2940;

    // 0x141cb90dc: xor r9, rdi
    r9 = t25;

    // 0x141cb90df: imul r9, rdi
    r9 = t26;

    // 0x141cb90e3: mov rcx, r9
    rcx = v3172;

    // 0x141cb90e6: shr rcx, 0x3c
    rcx = t27;

    // 0x141cb90ea: mov r14, r9
    r14 = v3172;

    // 0x141cb90ed: shr r14, 0x20
    r14 = t28;

    // 0x141cb90f1: shr r14, cl
    r14 = t29;

    // 0x141cb90fe: xor rax, rsi
    rax = t30;

    // 0x141cb9105: xor r14, r9
    r14 = t31;

    // 0x141cb9108: imul r14, rdi
    r14 = t32;

    // 0x141cb910c: imul r11, r15
    r11 = v2990;

    // 0x141cb911f: xor r14, rdx
    r14 = t33;

    // 0x141cb912e: xor rsi, r14
    rsi = t34;

    // 0x141cb9131: sete al
    rax = t35;

    // 0x141cb9138: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141cb914e: mov r12, rdx
    r12 = v3296;

    // 0x141cb9151: xor r12, r9
    r12 = v3298;

    // 0x141cb9158: mov rcx, r12
    rcx = v3320;

    // 0x141cb915f: mov rdi, r12
    rdi = v3320;

    // 0x141cb9173: mov rax, rdx
    rax = v3296;

    // 0x141cb9176: xor rax, r13
    rax = v3349;

    // 0x141cb917d: mov rcx, rax
    rcx = v3360;

    // 0x141cb9184: mov r14, rax
    r14 = v3360;

    // 0x141cb91b6: mov r14, rdx
    r14 = v3296;

    // 0x141cb91bd: xor r14, r9
    r14 = v3427;

    // 0x141cb91c4: mov rcx, r14
    rcx = v3449;

    // 0x141cb91cb: mov r12, r14
    r12 = v3449;

    // 0x141cb9202: xor rdx, r14
    rdx = v3523;

    // 0x141cb9209: mov rcx, rdx
    rcx = v3532;

    // 0x141cb9210: mov r13, rdx
    r13 = v3532;

    // 0x141cb9250: mov r9, rcx
    r9 = v3602;

    // 0x141cb9253: or r9, rax
    r9 = v3620;

    // 0x141cb9267: or rsi, qword ptr [rbp - 0x10]
    rsi = t36;

    // 0x141cb926b: or rsi, qword ptr [rbp - 0x18]
    rsi = t37;

    // 0x141cb926f: setne al
    rax = t38;

    // 0x141cb9272: or al, dl
    rax = t38;

    // 0x141cb9274: and al, r11b
    rax = t39;

    // 0x141cb9277: movzx eax, al
    rax = t40;

    // 0x141cb927a: or rax, r9
    rax = t41;

    // 0x141cb9287: imul rcx, rax
    rcx = t42;

    // 0x141cb9295: add rax, rcx
    rax = t43;

    // 0x141cb9298: mov r11, rax
    r11 = v3715;

    // 0x141cb92d7: imul rcx, qword ptr [rbp - 0x38]
    rcx = v3744;

    // 0x141cb92f6: mov rsi, rcx
    rsi = v3817;

    // 0x141cb9323: imul rsi, r15
    rsi = v3825;

    // 0x141cb932e: imul rdx, r15
    rdx = v3855;

    // 0x141cb9332: mov r14, qword ptr [rbp - 0x78]
    r14 = v2673;

    // 0x141cb9336: mov rcx, qword ptr [r14 + 0xc0]
    rcx = v2390;

    // 0x141cb9354: mov r10, rcx
    r10 = v3907;

    // 0x141cb9357: mov r15, qword ptr [r14 + 0x88]
    r15 = v2058;

    // 0x141cb9368: mov rsi, r15
    rsi = v3917;

    // 0x141cb936b: xor rsi, rax
    rsi = t44;

    // 0x141cb936e: imul rsi, rax
    rsi = t45;

    // 0x141cb9372: mov rcx, rsi
    rcx = v3930;

    // 0x141cb9375: shr rcx, 0x3c
    rcx = t46;

    // 0x141cb9379: mov r9, rsi
    r9 = v3930;

    // 0x141cb937c: shr r9, 0x20
    r9 = t47;

    // 0x141cb9380: shr r9, cl
    r9 = t48;

    // 0x141cb938d: xor r9, rsi
    r9 = t49;

    // 0x141cb9390: imul r9, rax
    r9 = t50;

    // 0x141cb9394: mov rbx, r9
    rbx = v3985;

    // 0x141cb93a1: mov rsi, r15
    rsi = v3917;

    // 0x141cb93a4: xor rsi, rdx
    rsi = t51;

    // 0x141cb93a7: imul rsi, rdx
    rsi = t52;

    // 0x141cb93ab: mov rcx, rsi
    rcx = v4002;

    // 0x141cb93ae: shr rcx, 0x3c
    rcx = t53;

    // 0x141cb93b2: mov rax, rsi
    rax = v4002;

    // 0x141cb93b5: shr rax, 0x20
    rax = t54;

    // 0x141cb93b9: shr rax, cl
    rax = t55;

    // 0x141cb93bc: xor rax, rsi
    rax = t56;

    // 0x141cb93c9: mov r10, r15
    r10 = v3917;

    // 0x141cb93cc: xor r10, r9
    r10 = t57;

    // 0x141cb93cf: imul r10, r9
    r10 = t58;

    // 0x141cb93d3: mov rcx, r10
    rcx = v4049;

    // 0x141cb93d6: shr rcx, 0x3c
    rcx = t59;

    // 0x141cb93da: mov rsi, r10
    rsi = v4049;

    // 0x141cb93dd: shr rsi, 0x20
    rsi = t60;

    // 0x141cb93e1: shr rsi, cl
    rsi = t61;

    // 0x141cb93e4: imul rax, rdx
    rax = t62;

    // 0x141cb93e8: xor rsi, r10
    rsi = t63;

    // 0x141cb93eb: imul rsi, r9
    rsi = t64;

    // 0x141cb93ef: xor rsi, rax
    rsi = t65;

    // 0x141cb93fc: mov r9, r15
    r9 = v3917;

    // 0x141cb93ff: xor r9, rdx
    r9 = t66;

    // 0x141cb9402: imul r9, rdx
    r9 = t67;

    // 0x141cb9406: mov rcx, r9
    rcx = v4111;

    // 0x141cb9409: shr rcx, 0x3c
    rcx = t68;

    // 0x141cb940d: mov r10, r9
    r10 = v4111;

    // 0x141cb9410: shr r10, 0x20
    r10 = t69;

    // 0x141cb9414: shr r10, cl
    r10 = t70;

    // 0x141cb9421: xor rcx, rsi
    rcx = t71;

    // 0x141cb9424: xor r10, r9
    r10 = t72;

    // 0x141cb9427: imul r10, rdx
    r10 = t73;

    // 0x141cb942b: imul r11, qword ptr [r14 + 0x100]
    r11 = t74;

    // 0x141cb943a: xor r10, rax
    r10 = t75;

    // 0x141cb9447: xor r9, r10
    r9 = t76;

    // 0x141cb944a: xor rbx, rax
    rbx = t77;

    // 0x141cb945e: add rdx, rbx
    rdx = t78;

    // 0x141cb9463: or r9, rcx
    r9 = t79;

    // 0x141cb9466: sete sil
    rsi = t80;

    // 0x141cb9474: mov r10, r15
    r10 = v3917;

    // 0x141cb9477: xor r10, r9
    r10 = t81;

    // 0x141cb947a: imul r10, r9
    r10 = t82;

    // 0x141cb947e: mov rcx, r10
    rcx = v4246;

    // 0x141cb9481: shr rcx, 0x3c
    rcx = t83;

    // 0x141cb9485: mov rbx, r10
    rbx = v4246;

    // 0x141cb9488: shr rbx, 0x20
    rbx = t84;

    // 0x141cb948c: shr rbx, cl
    rbx = t85;

    // 0x141cb948f: xor rbx, r10
    rbx = t86;

    // 0x141cb9492: imul rbx, r9
    rbx = t87;

    // 0x141cb9496: xor rbx, rax
    rbx = t88;

    // 0x141cb94ab: sete al
    rax = t89;

    // 0x141cb94ae: and eax, esi
    rax = t90;

    // 0x141cb94b4: imul rdx, rax
    rdx = t91;

    // 0x141cb94e5: mov r9, r15
    r9 = v3917;

    // 0x141cb94e8: xor r9, rsi
    r9 = t92;

    // 0x141cb94eb: imul r9, rsi
    r9 = t93;

    // 0x141cb94ef: mov rcx, r9
    rcx = v4374;

    // 0x141cb94f2: shr rcx, 0x3c
    rcx = t94;

    // 0x141cb94f6: mov rbx, r9
    rbx = v4374;

    // 0x141cb94f9: shr rbx, 0x20
    rbx = t95;

    // 0x141cb94fd: shr rbx, cl
    rbx = t96;

    // 0x141cb9500: xor rbx, r9
    rbx = t97;

    // 0x141cb9503: imul rbx, rsi
    rbx = t98;

    // 0x141cb9511: mov r9, r15
    r9 = v3917;

    // 0x141cb9514: xor r9, rsi
    r9 = t99;

    // 0x141cb9517: imul r9, rsi
    r9 = t100;

    // 0x141cb951b: mov rcx, r9
    rcx = v4425;

    // 0x141cb951e: shr rcx, 0x3c
    rcx = t101;

    // 0x141cb9522: mov r10, r9
    r10 = v4425;

    // 0x141cb9525: shr r10, 0x20
    r10 = t102;

    // 0x141cb9529: shr r10, cl
    r10 = t103;

    // 0x141cb952c: xor r10, r9
    r10 = t104;

    // 0x141cb952f: imul r10, rsi
    r10 = t105;

    // 0x141cb9533: xor r10, rbx
    r10 = t106;

    // 0x141cb9540: xor rsi, r10
    rsi = t107;

    // 0x141cb954d: mov r14, r15
    r14 = v3917;

    // 0x141cb9550: xor r14, r10
    r14 = t108;

    // 0x141cb9553: imul r14, r10
    r14 = t109;

    // 0x141cb9557: mov rcx, r14
    rcx = v4492;

    // 0x141cb955a: shr rcx, 0x3c
    rcx = t110;

    // 0x141cb955e: mov r9, r14
    r9 = v4492;

    // 0x141cb9561: shr r9, 0x20
    r9 = t111;

    // 0x141cb9565: shr r9, cl
    r9 = t112;

    // 0x141cb9568: xor r9, r14
    r9 = t113;

    // 0x141cb956b: imul r9, r10
    r9 = t114;

    // 0x141cb956f: xor r9, rbx
    r9 = t115;

    // 0x141cb957c: mov r14, r15
    r14 = v3917;

    // 0x141cb957f: xor r14, r10
    r14 = t116;

    // 0x141cb9582: imul r14, r10
    r14 = t117;

    // 0x141cb9586: mov rcx, r14
    rcx = v4550;

    // 0x141cb9589: shr rcx, 0x3c
    rcx = t118;

    // 0x141cb958d: mov r12, r14
    r12 = v4550;

    // 0x141cb9590: shr r12, 0x20
    r12 = t119;

    // 0x141cb9594: shr r12, cl
    r12 = t120;

    // 0x141cb95a1: xor rcx, r9
    rcx = t121;

    // 0x141cb95a4: or rcx, rsi
    rcx = t122;

    // 0x141cb95a7: xor r12, r14
    r12 = t123;

    // 0x141cb95aa: imul r12, r10
    r12 = t124;

    // 0x141cb95ae: xor r12, rbx
    r12 = t125;

    // 0x141cb95bb: xor r9, r12
    r9 = t126;

    // 0x141cb95dc: sub rsi, rdx
    rsi = t127;

    // 0x141cb95df: add rsi, 0x1b2db
    rsi = t128;

    // 0x141cb95e6: imul rsi, r10
    rsi = v4665;

    // 0x141cb95ea: or r9, rcx
    r9 = t129;

    // 0x141cb95f3: sete r13b
    r13 = t130;

    // 0x141cb95f7: and r13d, eax
    r13 = t131;

    // 0x141cb9604: mov r9, r15
    r9 = v3917;

    // 0x141cb9607: xor r9, rax
    r9 = t132;

    // 0x141cb960a: imul r9, rax
    r9 = t133;

    // 0x141cb960e: mov rcx, r9
    rcx = v4707;

    // 0x141cb9611: shr rcx, 0x3c
    rcx = t134;

    // 0x141cb9615: mov r10, r9
    r10 = v4707;

    // 0x141cb9618: shr r10, 0x20
    r10 = t135;

    // 0x141cb961c: shr r10, cl
    r10 = t136;

    // 0x141cb961f: xor r10, r9
    r10 = t137;

    // 0x141cb9622: imul r10, rax
    r10 = t138;

    // 0x141cb9626: xor r10, rbx
    r10 = t139;

    // 0x141cb9629: add rsi, rdx
    rsi = t140;

    // 0x141cb962c: sub r10, rsi
    r10 = t141;

    // 0x141cb9639: add rax, r10
    rax = t142;

    // 0x141cb963c: imul rax, r13
    rax = t143;

    // 0x141cb9640: add rax, rsi
    rax = t144;

    // 0x141cb9646: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2838;

    // 0x141cb9657: sub rdx, rax
    rdx = t145;

    // 0x141cb9661: imul rdx, rcx
    rdx = v4805;

    // 0x141cb9665: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3203;

    // 0x141cb9669: or rcx, qword ptr [rbp - 0x18]
    rcx = t146;

    // 0x141cb966d: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2673;

    // 0x141cb9671: mov r10, qword ptr [rcx]
    r10 = v2710;

    // 0x141cb967b: mov r12, qword ptr [rcx + 8]
    r12 = v2048;

    // 0x141cb967f: mov r8, qword ptr [rcx + 0x30]
    r8 = v2050;

    // 0x141cb968a: mov r8, qword ptr [rcx + 0xf8]
    r8 = v2053;

    // 0x141cb9698: mov r8, qword ptr [rcx + 0x120]
    r8 = v2057;

    // 0x141cb96a3: mov r8, qword ptr [rcx + 0x150]
    r8 = v2403;

    // 0x141cb96ae: mov r8, qword ptr [rcx + 0x170]
    r8 = v2049;

    // 0x141cb96bc: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3232;

    // 0x141cb96c0: mov r8, qword ptr [rbp - 0x48]
    r8 = v3771;

    // 0x141cb96cc: sete bl
    rbx = t147;

    // 0x141cb96cf: and bl, sil
    rbx = t148;

    // 0x141cb96dc: mov r8, qword ptr [rbp - 0x58]
    r8 = v2940;

    // 0x141cb96e0: xor r8, rsi
    r8 = t149;

    // 0x141cb96e3: imul r8, rsi
    r8 = t150;

    // 0x141cb96e7: mov rcx, r8
    rcx = v4958;

    // 0x141cb96ea: shr rcx, 0x3c
    rcx = t151;

    // 0x141cb96ee: mov r11, r8
    r11 = v4958;

    // 0x141cb96f1: mov r9, r8
    r9 = v4958;

    // 0x141cb96f4: shr r11, 0x20
    r11 = t152;

    // 0x141cb96f8: shr r11, cl
    r11 = t153;

    // 0x141cb96fb: movzx ecx, bl
    rcx = t154;

    // 0x141cb96fe: mov r8, qword ptr [rbp - 0x28]
    r8 = v3283;

    // 0x141cb9702: and r8d, ecx
    r8 = t155;

    // 0x141cb9709: xor r11, r9
    r11 = t156;

    // 0x141cb970c: imul r11, rsi
    r11 = t157;

    // 0x141cb9710: xor r11, qword ptr [rbp - 0x50]
    r11 = t158;

    // 0x141cb9718: mov rsi, r11
    rsi = v5025;

    // 0x141cb971b: sub rsi, rax
    rsi = t159;

    // 0x141cb971e: sub rsi, rdx
    rsi = t160;

    // 0x141cb972b: mov r14, qword ptr [rbp - 0x40]
    r14 = v3296;

    // 0x141cb972f: xor r14, r11
    r14 = v5061;

    // 0x141cb9736: mov rcx, r14
    rcx = v5072;

    // 0x141cb973d: mov r9, r14
    r9 = v5072;

    // 0x141cb9751: add rcx, rsi
    rcx = t161;

    // 0x141cb9762: imul rcx, r8
    rcx = t162;

    // 0x141cb9766: lea rsi, [rdx + rcx]
    rsi = t163;

    // 0x141cb976a: add rsi, rax
    rsi = t164;

    // 0x141cb976d: mov rdi, r9
    rdi = v5122;

    // 0x141cb9770: sub rdi, rax
    rdi = t165;

    // 0x141cb9773: sub rdi, rdx
    rdi = t166;

    // 0x141cb9776: sub rdi, rcx
    rdi = t167;

    // 0x141cb9783: sub rax, rsi
    rax = t168;

    // 0x141cb9786: mov r8, qword ptr [rbp - 0x98]
    r8 = v3620;

    // 0x141cb978d: imul rax, r8
    rax = v5182;

    // 0x141cb9791: sub rdi, rax
    rdi = t169;

    // 0x141cb979e: add rcx, rdi
    rcx = t170;

    // 0x141cb97a1: add rsi, r10
    rsi = t171;

    // 0x141cb97a4: add rsi, rax
    rsi = t172;

    // 0x141cb97b1: add rax, rsi
    rax = t173;

    // 0x141cb97b9: add rax, rcx
    rax = v5232;

    // 0x141cb97ca: mov r14, qword ptr [rbp - 0x90]
    r14 = v2805;

    // 0x141cb97d4: sub rax, r12
    rax = t174;

    // 0x141cb97e1: add rcx, rax
    rcx = t175;

    // 0x141cb97e4: mov rdx, r13
    rdx = v4689;

    // 0x141cb97e7: mov r11, qword ptr [rbp - 0x68]
    r11 = v4642;

    // 0x141cb97eb: or rdx, r11
    rdx = t176;

    // 0x141cb97ee: imul rdx, rcx
    rdx = t177;

    // 0x141cb97f2: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4925;

    // 0x141cb97fd: add rax, rax
    rax = v5311;

    // 0x141cb9802: sub rcx, rax
    rcx = v5326;

    // 0x141cb980a: add rsi, rcx
    rsi = v5336;

    // 0x141cb981a: mov rcx, rax
    rcx = v5348;

    // 0x141cb9823: mov rdi, rsi
    rdi = v5338;

    // 0x141cb984e: lea rbx, [rdx + r12]
    rbx = t178;

    // 0x141cb9852: sub rsi, rbx
    rsi = t179;

    // 0x141cb9855: add rsi, rax
    rsi = v5440;

    // 0x141cb9862: imul rax, r12
    rax = t180;

    // 0x141cb9866: mov r9, qword ptr [rbp - 0x80]
    r9 = v4813;

    // 0x141cb986a: imul rsi, r9
    rsi = v5448;

    // 0x141cb986e: add rdx, rsi
    rdx = t181;

    // 0x141cb9871: sub rax, rdx
    rax = t182;

    // 0x141cb9874: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4308;

    // 0x141cb9878: or r11, rcx
    r11 = t183;

    // 0x141cb987b: mov r12, r8
    r12 = v5190;

    // 0x141cb987e: mov rcx, r8
    rcx = v5190;

    // 0x141cb9884: or rcx, r11
    rcx = t184;

    // 0x141cb9887: mov r8, qword ptr [rbp - 0x28]
    r8 = v4996;

    // 0x141cb988b: mov rdx, r8
    rdx = v5511;

    // 0x141cb988e: mov r10, r13
    r10 = v4689;

    // 0x141cb9898: or rdx, r13
    rdx = t185;

    // 0x141cb989b: or rdx, rcx
    rdx = t186;

    // 0x141cb989e: mov r13, qword ptr [rbp - 0x70]
    r13 = v3602;

    // 0x141cb98a2: or rdx, r13
    rdx = v5535;

    // 0x141cb98af: imul rcx, rdx
    rcx = t187;

    // 0x141cb98bd: add rdi, rcx
    rdi = t188;

    // 0x141cb98d7: mov r14, qword ptr [rbp - 0x60]
    r14 = v2792;

    // 0x141cb98df: imul rdi, r14
    rdi = t189;

    // 0x141cb98e7: sub r14, rbx
    r14 = t190;

    // 0x141cb98ea: add r14, rcx
    r14 = t191;

    // 0x141cb98ed: imul rax, r8
    rax = t192;

    // 0x141cb98f1: mov rdi, r8
    rdi = v5511;

    // 0x141cb98f4: sub r14, rax
    r14 = t193;

    // 0x141cb98f7: sub r14, rsi
    r14 = t194;

    // 0x141cb9904: add rcx, r14
    rcx = t195;

    // 0x141cb9907: imul rcx, r12
    rcx = v5639;

    // 0x141cb990b: sub rdx, rbx
    rdx = t196;

    // 0x141cb990e: sub rdx, rax
    rdx = t197;

    // 0x141cb9911: sub rdx, rsi
    rdx = t198;

    // 0x141cb9914: sub rdx, rcx
    rdx = t199;

    // 0x141cb9921: add r14, rdx
    r14 = t200;

    // 0x141cb9924: add rsi, rbx
    rsi = t201;

    // 0x141cb9927: add rsi, rax
    rsi = t202;

    // 0x141cb992a: add rsi, rcx
    rsi = t203;

    // 0x141cb9931: add rsi, r14
    rsi = v5709;

    // 0x141cb9934: mov rax, qword ptr [rbp - 0x10]
    rax = v4895;

    // 0x141cb9938: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4856;

    // 0x141cb993f: sub rax, rcx
    rax = t204;

    // 0x141cb9942: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3635;

    // 0x141cb9949: imul rax, r8
    rax = v5733;

    // 0x141cb994d: add rax, rcx
    rax = t205;

    // 0x141cb9962: imul rcx, r15
    rcx = t206;

    // 0x141cb9966: mov rdx, r10
    rdx = v5515;

    // 0x141cb9969: or rdx, r11
    rdx = t207;

    // 0x141cb996c: imul rdx, r15
    rdx = t208;

    // 0x141cb997a: mov r14, rdx
    r14 = v5783;

    // 0x141cb997d: imul r14, rbx
    r14 = t209;

    // 0x141cb9981: add r14, rcx
    r14 = t210;

    // 0x141cb9984: imul rdx, rax
    rdx = t211;

    // 0x141cb9988: or rdi, r9
    rdi = t212;

    // 0x141cb998b: mov r10, r9
    r10 = v5462;

    // 0x141cb9998: imul rcx, r15
    rcx = t213;

    // 0x141cb999c: add rcx, rdx
    rcx = t214;

    // 0x141cb999f: imul rcx, rdi
    rcx = t215;

    // 0x141cb99a3: imul r15, rbx
    r15 = t216;

    // 0x141cb99a7: add r15, rdx
    r15 = t217;

    // 0x141cb99aa: add r14, rcx
    r14 = t218;

    // 0x141cb99ad: sub r15, rcx
    r15 = t219;

    // 0x141cb99b0: imul r15, r8
    r15 = v5854;

    // 0x141cb99b4: mov rbx, r8
    rbx = v5741;

    // 0x141cb99b7: add r15, r14
    r15 = t220;

    // 0x141cb99cc: mov r8, qword ptr [rbp - 0x40]
    r8 = v3296;

    // 0x141cb99d4: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4308;

    // 0x141cb99e6: mov rdx, rdi
    rdx = v5899;

    // 0x141cb99ed: add rdx, rcx
    rdx = v5893;

    // 0x141cb99fe: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4869;

    // 0x141cb9a05: imul rax, r9
    rax = t221;

    // 0x141cb9a12: add rax, rcx
    rax = v5927;

    // 0x141cb9a15: add rax, rdi
    rax = v5937;

    // 0x141cb9a18: imul rax, qword ptr [rbp - 0x68]
    rax = v5945;

    // 0x141cb9a1d: add rdx, rax
    rdx = v5953;

    // 0x141cb9a20: sub rdi, rax
    rdi = t222;

    // 0x141cb9a23: add rcx, r9
    rcx = v5925;

    // 0x141cb9a46: add rcx, rdi
    rcx = t223;

    // 0x141cb9a49: add r13, rdi
    r13 = v5965;

    // 0x141cb9a4c: add rax, rdi
    rax = v5965;

    // 0x141cb9a4f: add r8, rdi
    r8 = v5965;

    // 0x141cb9a52: mov r9, qword ptr [rbp - 0x88]
    r9 = v4689;

    // 0x141cb9a59: imul rcx, r9
    rcx = t224;

    // 0x141cb9a5d: add rdx, rcx
    rdx = t225;

    // 0x141cb9a60: sub r13, rcx
    r13 = t226;

    // 0x141cb9a63: sub rax, rcx
    rax = t227;

    // 0x141cb9a66: mov rdi, r8
    rdi = v6021;

    // 0x141cb9a69: sub rdi, rcx
    rdi = t228;

    // 0x141cb9a6c: imul r13, r10
    r13 = v6043;

    // 0x141cb9a70: add rdx, r13
    rdx = t229;

    // 0x141cb9a73: sub rax, r13
    rax = t230;

    // 0x141cb9a76: sub rdi, r13
    rdi = t231;

    // 0x141cb9a79: mov r15, qword ptr [rbp - 0x28]
    r15 = v4996;

    // 0x141cb9a7d: imul rax, r15
    rax = t232;

    // 0x141cb9a81: add rdx, rax
    rdx = t233;

    // 0x141cb9a84: sub rdi, rax
    rdi = t234;

    // 0x141cb9a87: imul rdi, rbx
    rdi = v6111;

    // 0x141cb9a8b: add rdi, rdx
    rdi = t235;

    // 0x141cb9a92: mov al, byte ptr [rbp - 1]
    rax = t236;

    // 0x141cb9a95: or al, byte ptr [rbp - 2]
    rax = t237;

    // 0x141cb9aa6: mov r8, qword ptr [rbp - 0x18]
    r8 = v4882;

    // 0x141cb9aaa: imul r14, r8
    r14 = t238;

    // 0x141cb9ab4: or rax, r9
    rax = v6029;

    // 0x141cb9ab7: imul rax, r8
    rax = t239;

    // 0x141cb9ac5: mov rcx, rax
    rcx = v6177;

    // 0x141cb9ac8: imul rcx, rdx
    rcx = t240;

    // 0x141cb9acc: add rcx, r14
    rcx = t241;

    // 0x141cb9acf: imul rax, rdi
    rax = t242;

    // 0x141cb9add: imul rdi, r8
    rdi = t243;

    // 0x141cb9ae1: add rdi, rax
    rdi = t244;

    // 0x141cb9ae4: imul rdi, r10
    rdi = v6207;

    // 0x141cb9ae8: add rcx, rdi
    rcx = t245;

    // 0x141cb9aeb: sub rax, rdi
    rax = t246;

    // 0x141cb9af8: imul rdi, r8
    rdi = t247;

    // 0x141cb9afc: imul r8, rdx
    r8 = t248;

    // 0x141cb9b00: add rdi, rax
    rdi = t249;

    // 0x141cb9b03: add r8, rax
    r8 = t250;

    // 0x141cb9b06: mov rax, r8
    rax = v6253;

    // 0x141cb9b09: imul rdi, r15
    rdi = t251;

    // 0x141cb9b0d: add rcx, rdi
    rcx = t252;

    // 0x141cb9b10: sub rax, rdi
    rax = t253;

    // 0x141cb9b13: imul rax, rbx
    rax = v6275;

    // 0x141cb9b17: add rax, rcx
    rax = t254;

    // 0x141cb9b28: mov r8, qword ptr [rbp - 0x30]
    r8 = v4925;

    // 0x141cb9b2c: mov rdi, r8
    rdi = v6308;

    // 0x141cb9b32: add rdi, rdi
    rdi = v6312;

    // 0x141cb9b35: lea rax, [r8 + r15]
    rax = v6306;

    // 0x141cb9b39: mov rdx, rax
    rdx = v6327;

    // 0x141cb9b3c: sub rax, rdi
    rax = v6327;

    // 0x141cb9b58: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2805;

    // 0x141cb9b65: mov rdi, r8
    rdi = v6308;

    // 0x141cb9b6c: mov r14, r8
    r14 = v6308;

    // 0x141cb9b84: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v3788;

    // 0x141cb9b8b: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3863;

    // 0x141cb9b92: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3959;

    // 0x141cb9ba3: mov r14, qword ptr [rbp - 0x78]
    r14 = v2673;

    // 0x141cb9ba7: mov r9, qword ptr [rbp - 0x50]
    r9 = v5244;

    // 0x141cb9bb2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5747;

    // 0x141cb9bba: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5868;

    // 0x141cb9bc5: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5584;

    // 0x141cb9bd0: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6123;

    // 0x141cb9bdb: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4160;

    // 0x141cb9bff: mov rax, qword ptr [rbp - 0x18]
    rax = v6287;

    // 0x141cb9c0a: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4996;

    // 0x141cb9c0e: or r12, rsi
    r12 = v6604;

    // 0x141cb9c11: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4908;

    // 0x141cb9c18: sub rdx, rdi
    rdx = t255;

    // 0x141cb9c1b: imul rdx, r12
    rdx = t256;

    // 0x141cb9c22: sub r8, rdx
    r8 = t257;

    // 0x141cb9c25: imul r8, qword ptr [rbp - 0xa0]
    r8 = v6635;

    // 0x141cb9c2d: add r8, rdx
    r8 = t258;

    // 0x141cb9c30: add r8, rdi
    r8 = t259;

    // 0x141cb9c44: add rax, qword ptr [rbp - 0xd0]
    rax = t260;

    // 0x141cb9c4b: imul rax, qword ptr [rbp - 0x20]
    rax = t261;

    // 0x141cb9c5a: sub rcx, rax
    rcx = t262;

    // 0x141cb9c5d: imul rcx, qword ptr [rbp - 0x68]
    rcx = v6690;

    // 0x141cb9c62: add rcx, rax
    rcx = t263;

    // 0x141cb9c65: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5025;

    // 0x141cb9c69: sub rdx, rcx
    rdx = t264;

    // 0x141cb9c76: add rax, rdx
    rax = t265;

    // 0x141cb9c79: imul rax, rsi
    rax = t266;

    // 0x141cb9c7d: mov r8, rsi
    r8 = v6604;

    // 0x141cb9c80: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4841;

    // 0x141cb9c87: lea rdx, [rax + rdi]
    rdx = t267;

    // 0x141cb9c8b: add rdx, rcx
    rdx = t268;

    // 0x141cb9c98: sub rsi, rdx
    rsi = t269;

    // 0x141cb9c9b: add rcx, rdi
    rcx = t270;

    // 0x141cb9c9e: add rcx, rax
    rcx = t271;

    // 0x141cb9cab: add rax, rcx
    rax = t272;

    // 0x141cb9cae: mov r10, qword ptr [rbp - 0x70]
    r10 = v3602;

    // 0x141cb9cb6: add rax, rsi
    rax = v6776;

    // 0x141cb9cd8: mov rax, r11
    rax = v5486;

    // 0x141cb9ce5: imul r11, rcx
    r11 = t273;

    // 0x141cb9cf3: add rcx, r11
    rcx = t274;

    // 0x141cb9cf6: imul rcx, qword ptr [rbp - 0x88]
    rcx = t275;

    // 0x141cb9cfe: sub r11, rcx
    r11 = t276;

    // 0x141cb9d0b: add rdx, r11
    rdx = t277;

    // 0x141cb9d0e: imul rdx, qword ptr [rbp - 0x80]
    rdx = v6870;

    // 0x141cb9d1d: imul rax, rsi
    rax = t278;

    // 0x141cb9d21: sub r11, rdx
    r11 = t279;

    // 0x141cb9d24: add rsi, r11
    rsi = t280;

    // 0x141cb9d27: imul rsi, r8
    rsi = t281;

    // 0x141cb9d2b: sub r11, rsi
    r11 = t282;

    // 0x141cb9d38: add rdi, r11
    rdi = t283;

    // 0x141cb9d3b: imul rdi, qword ptr [rbp - 0x98]
    rdi = v6918;

    // 0x141cb9d43: sub r11, rdi
    r11 = t284;

    // 0x141cb9d50: add r8, r11
    r8 = t285;

    // 0x141cb9d57: add rax, qword ptr [rbp - 0xf0]
    rax = t286;

    // 0x141cb9d5e: add rax, rcx
    rax = t287;

    // 0x141cb9d61: add rax, rdx
    rax = t288;

    // 0x141cb9d64: add rax, rsi
    rax = t289;

    // 0x141cb9d67: add rax, rdi
    rax = t290;

    // 0x141cb9d6a: add rax, r8
    rax = v6984;

    // 0x141cb9d77: add rcx, rax
    rcx = t291;

    // 0x141cb9d7a: add rcx, r9
    rcx = t292;

    // 0x141cb9d7d: mov r12, r14
    r12 = v6455;

    // 0x141cb9d87: pop rbp
    rbp = v2057;

    // 0x14042770c: mov rsp, r12
    rsp = v7018;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5721;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6481;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6494;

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
    rax = v6520;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6533;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6591;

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
    rdx = v6655;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v7052;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v7102;

    // 0x14001ac30: mov rdi, rcx
    rdi = v7046;

    // 0x14001ac3d: imul rdx, rax
    rdx = t293;

    // 0x14001ac41: mov r15, rdx
    r15 = v7319;

    // 0x14001ac44: shr r15, 0x20
    r15 = t294;

    // 0x14001ac48: mov rcx, rdx
    rcx = v7319;

    // 0x14001ac4b: shr rcx, 0x3c
    rcx = t295;

    // 0x14001ac4f: shr r15, cl
    r15 = t296;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac5c: xor r15, rdx
    r15 = t297;

    // 0x14001ac5f: imul r15, rax
    r15 = t298;

    // 0x14001ac63: xor r15, rbx
    r15 = t299;

    // 0x14001ac70: imul rax, r15
    rax = t300;

    // 0x14001ac7e: xor r8, rax
    r8 = t301;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v7390;

    // 0x14027c200: mov rax, rcx
    rax = v7392;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t302;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t303;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t304;
    *(uint8_t*)0x7fff001fee4e = t305;
    *(uint8_t*)0x7fff001fee4d = t306;
    *(uint8_t*)0x7fff001fee4c = t307;
    *(uint8_t*)0x7fff001fee4b = t308;
    *(uint8_t*)0x7fff001fee4a = t309;
    *(uint8_t*)0x7fff001fee49 = t310;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t311;
    *(uint8_t*)0x7fff001fee76 = t312;
    *(uint8_t*)0x7fff001fee75 = t313;
    *(uint8_t*)0x7fff001fee74 = t314;
    *(uint8_t*)0x7fff001fee73 = t315;
    *(uint8_t*)0x7fff001fee72 = t316;
    *(uint8_t*)0x7fff001fee71 = t317;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t318;
    *(uint8_t*)0x7fff001fee96 = t319;
    *(uint8_t*)0x7fff001fee95 = t320;
    *(uint8_t*)0x7fff001fee94 = t321;
    *(uint8_t*)0x7fff001fee93 = t322;
    *(uint8_t*)0x7fff001fee92 = t323;
    *(uint8_t*)0x7fff001fee91 = t324;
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
    *(uint8_t*)0x7fff001feecf = t325;
    *(uint8_t*)0x7fff001feece = t326;
    *(uint8_t*)0x7fff001feecd = t327;
    *(uint8_t*)0x7fff001feecc = t328;
    *(uint8_t*)0x7fff001feecb = t329;
    *(uint8_t*)0x7fff001feeca = t330;
    *(uint8_t*)0x7fff001feec9 = t331;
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
    *(uint8_t*)0x7fff001fee27 = t332;
    *(uint8_t*)0x7fff001fee26 = t333;
    *(uint8_t*)0x7fff001fee25 = t334;
    *(uint8_t*)0x7fff001fee24 = t335;
    *(uint8_t*)0x7fff001fee23 = t336;
    *(uint8_t*)0x7fff001fee22 = t337;
    *(uint8_t*)0x7fff001fee21 = t338;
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
    *(uint8_t*)0x7fff001fef2f = t339;
    *(uint8_t*)0x7fff001fef2e = t340;
    *(uint8_t*)0x7fff001fef2d = t341;
    *(uint8_t*)0x7fff001fef2c = t342;
    *(uint8_t*)0x7fff001fef2b = t343;
    *(uint8_t*)0x7fff001fef2a = t344;
    *(uint8_t*)0x7fff001fef29 = t345;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t346;
    *(uint8_t*)0x7fff001fef3e = t347;
    *(uint8_t*)0x7fff001fef3d = t348;
    *(uint8_t*)0x7fff001fef3c = t349;
    *(uint8_t*)0x7fff001fef3b = t350;
    *(uint8_t*)0x7fff001fef3a = t351;
    *(uint8_t*)0x7fff001fef39 = t352;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t353;
    *(uint8_t*)0x7fff001fef46 = t354;
    *(uint8_t*)0x7fff001fef45 = t355;
    *(uint8_t*)0x7fff001fef44 = t356;
    *(uint8_t*)0x7fff001fef43 = t357;
    *(uint8_t*)0x7fff001fef42 = t358;
    *(uint8_t*)0x7fff001fef41 = t359;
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
    *(uint8_t*)0x7fff001fef67 = t360;
    *(uint8_t*)0x7fff001fef66 = t361;
    *(uint8_t*)0x7fff001fef65 = t362;
    *(uint8_t*)0x7fff001fef64 = t363;
    *(uint8_t*)0x7fff001fef63 = t364;
    *(uint8_t*)0x7fff001fef62 = t365;
    *(uint8_t*)0x7fff001fef61 = t366;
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
    *(uint8_t*)0x7fff001fef97 = t367;
    *(uint8_t*)0x7fff001fef96 = t368;
    *(uint8_t*)0x7fff001fef95 = t369;
    *(uint8_t*)0x7fff001fef94 = t370;
    *(uint8_t*)0x7fff001fef93 = t371;
    *(uint8_t*)0x7fff001fef92 = t372;
    *(uint8_t*)0x7fff001fef91 = t373;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t374;
    *(uint8_t*)0x7fff001fef9e = t375;
    *(uint8_t*)0x7fff001fef9d = t376;
    *(uint8_t*)0x7fff001fef9c = t377;
    *(uint8_t*)0x7fff001fef9b = t378;
    *(uint8_t*)0x7fff001fef9a = t379;
    *(uint8_t*)0x7fff001fef99 = t380;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t381;
    *(uint8_t*)0x7fff001fefb6 = t382;
    *(uint8_t*)0x7fff001fefb5 = t383;
    *(uint8_t*)0x7fff001fefb4 = t384;
    *(uint8_t*)0x7fff001fefb3 = t385;
    *(uint8_t*)0x7fff001fefb2 = t386;
    *(uint8_t*)0x7fff001fefb1 = t387;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14048c588: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14019a7ec: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14019a7fd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141cb8f79: push rbp
    *(uint8_t*)0x7fff001fee37 = t360;
    *(uint8_t*)0x7fff001fee36 = t361;
    *(uint8_t*)0x7fff001fee35 = t362;
    *(uint8_t*)0x7fff001fee34 = t363;
    *(uint8_t*)0x7fff001fee33 = t364;
    *(uint8_t*)0x7fff001fee32 = t365;
    *(uint8_t*)0x7fff001fee31 = t366;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141cb8f8c: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x141cb8fa2: cmp r8, rax
    *(bytes<0>*)<sym> = 0x48ee263f428f25b1;

    // 0x141cb8fb5: cmp r8, rax
    *(bytes<0>*)<sym> = 0x48ee263f428f25b2;

    // 0x141cb8fbb: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2838;

    // 0x141cb8fff: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2e3314c472878586;

    // 0x141cb9094: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t388;
    *(uint8_t*)0x7fff001fee1e = t389;
    *(uint8_t*)0x7fff001fee1d = t390;
    *(uint8_t*)0x7fff001fee1c = t391;
    *(uint8_t*)0x7fff001fee1b = t392;
    *(uint8_t*)0x7fff001fee1a = t393;
    *(uint8_t*)0x7fff001fee19 = t394;
    *(uint64_t*)0x7fff001fee18 = v3063;

    // 0x141cb90a5: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t395;
    *(uint8_t*)0x7fff001fedde = t396;
    *(uint8_t*)0x7fff001feddd = t397;
    *(uint8_t*)0x7fff001feddc = t398;
    *(uint8_t*)0x7fff001feddb = t399;
    *(uint8_t*)0x7fff001fedda = t400;
    *(uint8_t*)0x7fff001fedd9 = t401;
    *(uint64_t*)0x7fff001fedd8 = v2940;

    // 0x141cb90cb: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t402;
    *(uint8_t*)0x7fff001fede6 = t403;
    *(uint8_t*)0x7fff001fede5 = t404;
    *(uint8_t*)0x7fff001fede4 = t405;
    *(uint8_t*)0x7fff001fede3 = t406;
    *(uint8_t*)0x7fff001fede2 = t407;
    *(uint8_t*)0x7fff001fede1 = t408;
    *(uint64_t*)0x7fff001fede0 = v2999;

    // 0x141cb9101: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t409;
    *(uint8_t*)0x7fff001fee26 = t410;
    *(uint8_t*)0x7fff001fee25 = t411;
    *(uint8_t*)0x7fff001fee24 = t412;
    *(uint8_t*)0x7fff001fee23 = t413;
    *(uint8_t*)0x7fff001fee22 = t414;
    *(uint8_t*)0x7fff001fee21 = t415;
    *(uint64_t*)0x7fff001fee20 = v3203;

    // 0x141cb9110: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3232;

    // 0x141cb9134: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3283;

    // 0x141cb914a: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x141cb91b9: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3296;

    // 0x141cb9231: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x16678e19091927aa;

    // 0x141cb9241: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3602;

    // 0x141cb9249: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3620;

    // 0x141cb9256: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3635;

    // 0x141cb9277: movzx eax, al
    *(bytes<0>*)<sym> = t416;
    *(bytes<0>*)<sym> = t417;

    // 0x141cb92d3: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3771;

    // 0x141cb92df: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0xc9;
    *(uint8_t*)0x7fff001fed4e = 0x25;
    *(uint8_t*)0x7fff001fed4d = 0x94;
    *(uint8_t*)0x7fff001fed4c = 0x32;
    *(uint8_t*)0x7fff001fed4b = 0x60;
    *(uint8_t*)0x7fff001fed4a = 0x6c;
    *(uint8_t*)0x7fff001fed49 = 0xc3;
    *(uint64_t*)0x7fff001fed48 = v3788;

    // 0x141cb9327: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x36;
    *(uint8_t*)0x7fff001fed56 = 0xda;
    *(uint8_t*)0x7fff001fed55 = 0xeb;
    *(uint8_t*)0x7fff001fed54 = 0xcc;
    *(uint8_t*)0x7fff001fed53 = 0x9f;
    *(uint8_t*)0x7fff001fed52 = 0xb3;
    *(uint8_t*)0x7fff001fed51 = 0x2c;
    *(uint64_t*)0x7fff001fed50 = v3863;

    // 0x141cb933d: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v3884;

    // 0x141cb9386: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x1;
    *(uint8_t*)0x7fff001fed59 = 0xab;
    *(uint64_t*)0x7fff001fed58 = v3959;

    // 0x141cb9433: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t418;
    *(uint8_t*)0x7fff001fed6e = t419;
    *(uint8_t*)0x7fff001fed6d = t420;
    *(uint8_t*)0x7fff001fed6c = t421;
    *(uint8_t*)0x7fff001fed6b = t422;
    *(uint8_t*)0x7fff001fed6a = t423;
    *(uint8_t*)0x7fff001fed69 = t424;
    *(uint64_t*)0x7fff001fed68 = v4160;

    // 0x141cb944d: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t425;
    *(uint8_t*)0x7fff001fed66 = t426;
    *(uint8_t*)0x7fff001fed65 = t427;
    *(uint8_t*)0x7fff001fed64 = t428;
    *(uint8_t*)0x7fff001fed63 = t429;
    *(uint8_t*)0x7fff001fed62 = t430;
    *(uint8_t*)0x7fff001fed61 = t431;
    *(uint64_t*)0x7fff001fed60 = v4191;

    // 0x141cb94a3: cmp rbx, rax
    *(bytes<0>*)<sym> = t432;

    // 0x141cb94ae: and eax, esi
    *(bytes<0>*)<sym> = t433;

    // 0x141cb94b0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t434;
    *(uint8_t*)0x7fff001fee16 = t435;
    *(uint8_t*)0x7fff001fee15 = t436;
    *(uint8_t*)0x7fff001fee14 = t437;
    *(uint8_t*)0x7fff001fee13 = t438;
    *(uint8_t*)0x7fff001fee12 = t439;
    *(uint8_t*)0x7fff001fee11 = t440;
    *(uint64_t*)0x7fff001fee10 = v4308;

    // 0x141cb94c2: cmp r8, rax
    *(bytes<0>*)<sym> = 0x6d35075091946461;

    // 0x141cb94d5: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x6d35075091946462;

    // 0x141cb95be: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0xf4;
    *(uint8_t*)0x7fff001feda6 = 0xe9;
    *(uint8_t*)0x7fff001feda5 = 0x25;
    *(uint8_t*)0x7fff001feda4 = 0x13;
    *(uint8_t*)0x7fff001feda3 = 0x22;
    *(uint8_t*)0x7fff001feda2 = 0x85;
    *(uint8_t*)0x7fff001feda1 = 0xd3;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x141cb95ce: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4642;

    // 0x141cb95f7: and r13d, eax
    *(bytes<0>*)<sym> = t441;

    // 0x141cb965d: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4813;

    // 0x141cb9674: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0xff;
    *(uint8_t*)0x7fff001fed7e = 0xb7;
    *(uint8_t*)0x7fff001fed7d = 0x82;
    *(uint8_t*)0x7fff001fed7c = 0x16;
    *(uint8_t*)0x7fff001fed7b = 0xf2;
    *(uint8_t*)0x7fff001fed7a = 0xa5;
    *(uint8_t*)0x7fff001fed79 = 0xa4;
    *(uint64_t*)0x7fff001fed78 = v4841;

    // 0x141cb9683: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t442;
    *(uint8_t*)0x7fff001fed8e = t443;
    *(uint8_t*)0x7fff001fed8d = t444;
    *(uint8_t*)0x7fff001fed8c = t445;
    *(uint8_t*)0x7fff001fed8b = t446;
    *(uint8_t*)0x7fff001fed8a = t447;
    *(uint8_t*)0x7fff001fed89 = t448;
    *(uint64_t*)0x7fff001fed88 = v4856;

    // 0x141cb9691: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t449;
    *(uint8_t*)0x7fff001fed86 = t450;
    *(uint8_t*)0x7fff001fed85 = t451;
    *(uint8_t*)0x7fff001fed84 = t452;
    *(uint8_t*)0x7fff001fed83 = t453;
    *(uint8_t*)0x7fff001fed82 = t454;
    *(uint8_t*)0x7fff001fed81 = t455;
    *(uint64_t*)0x7fff001fed80 = v4869;

    // 0x141cb969f: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t456;
    *(uint8_t*)0x7fff001fee1e = t457;
    *(uint8_t*)0x7fff001fee1d = t458;
    *(uint8_t*)0x7fff001fee1c = t459;
    *(uint8_t*)0x7fff001fee1b = t460;
    *(uint8_t*)0x7fff001fee1a = t461;
    *(uint8_t*)0x7fff001fee19 = t462;
    *(uint64_t*)0x7fff001fee18 = v4882;

    // 0x141cb96aa: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t463;
    *(uint8_t*)0x7fff001fee26 = t464;
    *(uint8_t*)0x7fff001fee25 = t465;
    *(uint8_t*)0x7fff001fee24 = t466;
    *(uint8_t*)0x7fff001fee23 = t467;
    *(uint8_t*)0x7fff001fee22 = t468;
    *(uint8_t*)0x7fff001fee21 = t469;
    *(uint64_t*)0x7fff001fee20 = v4895;

    // 0x141cb96b5: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t470;
    *(uint8_t*)0x7fff001fed76 = t471;
    *(uint8_t*)0x7fff001fed75 = t472;
    *(uint8_t*)0x7fff001fed74 = t473;
    *(uint8_t*)0x7fff001fed73 = t474;
    *(uint8_t*)0x7fff001fed72 = t475;
    *(uint8_t*)0x7fff001fed71 = t476;
    *(uint64_t*)0x7fff001fed70 = v4908;

    // 0x141cb96c8: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4925;

    // 0x141cb96fb: movzx ecx, bl
    *(bytes<0>*)<sym> = t477;
    *(bytes<0>*)<sym> = t478;

    // 0x141cb9702: and r8d, ecx
    *(bytes<0>*)<sym> = t479;

    // 0x141cb9705: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t480;
    *(uint8_t*)0x7fff001fee0e = t481;
    *(uint8_t*)0x7fff001fee0d = t482;
    *(uint8_t*)0x7fff001fee0c = t483;
    *(uint8_t*)0x7fff001fee0b = t484;
    *(uint8_t*)0x7fff001fee0a = t485;
    *(uint8_t*)0x7fff001fee09 = t486;
    *(uint64_t*)0x7fff001fee08 = v4996;

    // 0x141cb9714: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t487;
    *(uint8_t*)0x7fff001fedfe = t488;
    *(uint8_t*)0x7fff001fedfd = t489;
    *(uint8_t*)0x7fff001fedfc = t490;
    *(uint8_t*)0x7fff001fedfb = t491;
    *(uint8_t*)0x7fff001fedfa = t492;
    *(uint8_t*)0x7fff001fedf9 = t493;
    *(uint64_t*)0x7fff001fedf8 = v5025;

    // 0x141cb975e: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x4d;
    *(uint8_t*)0x7fff001fedde = 0xc9;
    *(uint8_t*)0x7fff001feddd = 0x14;
    *(uint8_t*)0x7fff001feddc = 0x37;
    *(uint8_t*)0x7fff001feddb = 0xf0;
    *(uint8_t*)0x7fff001fedda = 0xbf;
    *(uint8_t*)0x7fff001fedd9 = 0x23;
    *(uint64_t*)0x7fff001fedd8 = v5122;

    // 0x141cb97bc: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t494;
    *(uint8_t*)0x7fff001fede6 = t495;
    *(uint8_t*)0x7fff001fede5 = t496;
    *(uint8_t*)0x7fff001fede4 = t497;
    *(uint8_t*)0x7fff001fede3 = t498;
    *(uint8_t*)0x7fff001fede2 = t499;
    *(uint8_t*)0x7fff001fede1 = t500;
    *(uint64_t*)0x7fff001fede0 = v5244;

    // 0x141cb983b: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0xfffffffffff00001;

    // 0x141cb9844: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xd30fffff;

    // 0x141cb9891: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t501;
    *(uint8_t*)0x7fff001fedae = t502;
    *(uint8_t*)0x7fff001fedad = t503;
    *(uint8_t*)0x7fff001fedac = t504;
    *(uint8_t*)0x7fff001fedab = t505;
    *(uint8_t*)0x7fff001fedaa = t506;
    *(uint8_t*)0x7fff001feda9 = t507;
    *(uint64_t*)0x7fff001feda8 = v4689;

    // 0x141cb98e3: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t508;
    *(uint8_t*)0x7fff001fedee = t509;
    *(uint8_t*)0x7fff001feded = t510;
    *(uint8_t*)0x7fff001fedec = t511;
    *(uint8_t*)0x7fff001fedeb = t512;
    *(uint8_t*)0x7fff001fedea = t513;
    *(uint8_t*)0x7fff001fede9 = t514;
    *(uint64_t*)0x7fff001fede8 = v5584;

    // 0x141cb9950: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t515;
    *(uint8_t*)0x7fff001fee26 = t516;
    *(uint8_t*)0x7fff001fee25 = t517;
    *(uint8_t*)0x7fff001fee24 = t518;
    *(uint8_t*)0x7fff001fee23 = t519;
    *(uint8_t*)0x7fff001fee22 = t520;
    *(uint8_t*)0x7fff001fee21 = t521;
    *(uint64_t*)0x7fff001fee20 = v5747;

    // 0x141cb99ba: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t522;
    *(uint8_t*)0x7fff001fedd6 = t523;
    *(uint8_t*)0x7fff001fedd5 = t524;
    *(uint8_t*)0x7fff001fedd4 = t525;
    *(uint8_t*)0x7fff001fedd3 = t526;
    *(uint8_t*)0x7fff001fedd2 = t527;
    *(uint8_t*)0x7fff001fedd1 = t528;
    *(uint64_t*)0x7fff001fedd0 = v5868;

    // 0x141cb9a8e: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t529;
    *(uint8_t*)0x7fff001fedf6 = t530;
    *(uint8_t*)0x7fff001fedf5 = t531;
    *(uint8_t*)0x7fff001fedf4 = t532;
    *(uint8_t*)0x7fff001fedf3 = t533;
    *(uint8_t*)0x7fff001fedf2 = t534;
    *(uint8_t*)0x7fff001fedf1 = t535;
    *(uint64_t*)0x7fff001fedf0 = v6123;

    // 0x141cb9b1a: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t536;
    *(uint8_t*)0x7fff001fee1e = t537;
    *(uint8_t*)0x7fff001fee1d = t538;
    *(uint8_t*)0x7fff001fee1c = t539;
    *(uint8_t*)0x7fff001fee1b = t540;
    *(uint8_t*)0x7fff001fee1a = t541;
    *(uint8_t*)0x7fff001fee19 = t542;
    *(uint64_t*)0x7fff001fee18 = v6287;

    // 0x141cb9b7d: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cb9b99: mov qword ptr [r10 + rbx], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v6427;

    // 0x141cb9ba0: cmp rdx, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cb9bab: mov qword ptr [r14], r9
    *(uint8_t*)0x7fff001fee47 = t543;
    *(uint8_t*)0x7fff001fee46 = t544;
    *(uint8_t*)0x7fff001fee45 = t545;
    *(uint8_t*)0x7fff001fee44 = t546;
    *(uint8_t*)0x7fff001fee43 = t547;
    *(uint8_t*)0x7fff001fee42 = t548;
    *(uint8_t*)0x7fff001fee41 = t549;
    *(uint64_t*)0x7fff001fee40 = v6457;

    // 0x141cb9bae: mov qword ptr [r14 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t550;
    *(uint8_t*)0x7fff001fee4e = t551;
    *(uint8_t*)0x7fff001fee4d = t552;
    *(uint8_t*)0x7fff001fee4c = t553;
    *(uint8_t*)0x7fff001fee4b = t554;
    *(uint8_t*)0x7fff001fee4a = t555;
    *(uint8_t*)0x7fff001fee49 = t556;
    *(uint64_t*)0x7fff001fee48 = v5721;

    // 0x141cb9bb6: mov qword ptr [r14 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t557;
    *(uint8_t*)0x7fff001fee76 = t558;
    *(uint8_t*)0x7fff001fee75 = t559;
    *(uint8_t*)0x7fff001fee74 = t560;
    *(uint8_t*)0x7fff001fee73 = t561;
    *(uint8_t*)0x7fff001fee72 = t562;
    *(uint8_t*)0x7fff001fee71 = t563;
    *(uint64_t*)0x7fff001fee70 = v6481;

    // 0x141cb9bbe: mov qword ptr [r14 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t564;
    *(uint8_t*)0x7fff001feece = t565;
    *(uint8_t*)0x7fff001feecd = t566;
    *(uint8_t*)0x7fff001feecc = t567;
    *(uint8_t*)0x7fff001feecb = t568;
    *(uint8_t*)0x7fff001feeca = t569;
    *(uint8_t*)0x7fff001feec9 = t570;
    *(uint64_t*)0x7fff001feec8 = v6494;

    // 0x141cb9bc9: mov qword ptr [r14 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t571;
    *(uint8_t*)0x7fff001feeee = t572;
    *(uint8_t*)0x7fff001feeed = t573;
    *(uint8_t*)0x7fff001feeec = t574;
    *(uint8_t*)0x7fff001feeeb = t575;
    *(uint8_t*)0x7fff001feeea = t576;
    *(uint8_t*)0x7fff001feee9 = t577;
    *(uint64_t*)0x7fff001feee8 = v6507;

    // 0x141cb9bd4: mov qword ptr [r14 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t578;
    *(uint8_t*)0x7fff001fef36 = t579;
    *(uint8_t*)0x7fff001fef35 = t580;
    *(uint8_t*)0x7fff001fef34 = t581;
    *(uint8_t*)0x7fff001fef33 = t582;
    *(uint8_t*)0x7fff001fef32 = t583;
    *(uint8_t*)0x7fff001fef31 = t584;
    *(uint64_t*)0x7fff001fef30 = v6520;

    // 0x141cb9be2: mov qword ptr [r14 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t585;
    *(uint8_t*)0x7fff001fef46 = t586;
    *(uint8_t*)0x7fff001fef45 = t587;
    *(uint8_t*)0x7fff001fef44 = t588;
    *(uint8_t*)0x7fff001fef43 = t589;
    *(uint8_t*)0x7fff001fef42 = t590;
    *(uint8_t*)0x7fff001fef41 = t591;
    *(uint64_t*)0x7fff001fef40 = v6533;

    // 0x141cb9c03: mov qword ptr [r14 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t592;
    *(uint8_t*)0x7fff001fef66 = t593;
    *(uint8_t*)0x7fff001fef65 = t594;
    *(uint8_t*)0x7fff001fef64 = t595;
    *(uint8_t*)0x7fff001fef63 = t596;
    *(uint8_t*)0x7fff001fef62 = t597;
    *(uint8_t*)0x7fff001fef61 = t598;
    *(uint64_t*)0x7fff001fef60 = v6591;

    // 0x141cb9c33: mov qword ptr [r14 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t599;
    *(uint8_t*)0x7fff001fefb6 = t600;
    *(uint8_t*)0x7fff001fefb5 = t601;
    *(uint8_t*)0x7fff001fefb4 = t602;
    *(uint8_t*)0x7fff001fefb3 = t603;
    *(uint8_t*)0x7fff001fefb2 = t604;
    *(uint8_t*)0x7fff001fefb1 = t605;
    *(uint64_t*)0x7fff001fefb0 = v6655;

    // 0x141cb9cb9: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t606;
    *(uint8_t*)0x7fff001fefde = t607;
    *(uint8_t*)0x7fff001fefdd = t608;
    *(uint8_t*)0x7fff001fefdc = t609;
    *(uint8_t*)0x7fff001fefdb = t610;
    *(uint8_t*)0x7fff001fefda = t611;
    *(uint8_t*)0x7fff001fefd9 = t612;
    *(uint64_t*)0x7fff001fefd8 = v6790;

    // 0x141cb9cd1: mov qword ptr [r14 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6819;

    // 0x14042770f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x77;
    *(uint64_t*)0x7fff001fee38 = 0x140427714;

    // 0x14042771c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x77;
    *(uint64_t*)0x7fff001feff8 = 0x140427720;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t613;
    *(uint8_t*)0x7fff001feff6 = t614;
    *(uint8_t*)0x7fff001feff5 = t615;
    *(uint8_t*)0x7fff001feff4 = t616;
    *(uint8_t*)0x7fff001feff3 = t617;
    *(uint8_t*)0x7fff001feff2 = t618;
    *(uint8_t*)0x7fff001feff1 = t619;
    *(uint64_t*)0x7fff001feff0 = v7082;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t620;
    *(uint8_t*)0x7fff001fefee = t621;
    *(uint8_t*)0x7fff001fefed = t622;
    *(uint8_t*)0x7fff001fefec = t623;
    *(uint8_t*)0x7fff001fefeb = t624;
    *(uint8_t*)0x7fff001fefea = t625;
    *(uint8_t*)0x7fff001fefe9 = t626;
    *(uint64_t*)0x7fff001fefe8 = v7058;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t627;
    *(uint8_t*)0x7fff001fefe6 = t628;
    *(uint8_t*)0x7fff001fefe5 = t629;
    *(uint8_t*)0x7fff001fefe4 = t630;
    *(uint8_t*)0x7fff001fefe3 = t631;
    *(uint8_t*)0x7fff001fefe2 = t632;
    *(uint8_t*)0x7fff001fefe1 = t633;
    *(uint64_t*)0x7fff001fefe0 = v7080;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7056;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t634;
    *(uint8_t*)0x7fff001fefd6 = t635;
    *(uint8_t*)0x7fff001fefd5 = t636;
    *(uint8_t*)0x7fff001fefd4 = t637;
    *(uint8_t*)0x7fff001fefd3 = t638;
    *(uint8_t*)0x7fff001fefd2 = t639;
    *(uint8_t*)0x7fff001fefd1 = t640;
    *(uint64_t*)0x7fff001fefd0 = v7066;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t641;
    *(uint8_t*)0x7fff001fefce = t642;
    *(uint8_t*)0x7fff001fefcd = t643;
    *(uint8_t*)0x7fff001fefcc = t644;
    *(uint8_t*)0x7fff001fefcb = t645;
    *(uint8_t*)0x7fff001fefca = t646;
    *(uint8_t*)0x7fff001fefc9 = t647;
    *(uint64_t*)0x7fff001fefc8 = v7098;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t648;
    *(uint8_t*)0x7fff001fefc6 = t649;
    *(uint8_t*)0x7fff001fefc5 = t650;
    *(uint8_t*)0x7fff001fefc4 = t651;
    *(uint8_t*)0x7fff001fefc3 = t652;
    *(uint8_t*)0x7fff001fefc2 = t653;
    *(uint8_t*)0x7fff001fefc1 = t654;
    *(uint64_t*)0x7fff001fefc0 = v7096;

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
    *(bytes<0>*)<sym> = t655;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t656;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = t657;
    *(uint8_t*)0x7fff001fee96 = t658;
    *(uint8_t*)0x7fff001fee95 = t659;
    *(uint8_t*)0x7fff001fee94 = t660;
    *(uint8_t*)0x7fff001fee93 = t661;
    *(uint8_t*)0x7fff001fee92 = t662;
    *(uint8_t*)0x7fff001fee91 = t663;
    *(uint64_t*)0x7fff001fee90 = v7315;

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
    *(uint64_t*)0x7fff001fee80 = v7417;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = t664;
    *(uint8_t*)0x7fff001fee7e = t665;
    *(uint8_t*)0x7fff001fee7d = t666;
    *(uint8_t*)0x7fff001fee7c = t667;
    *(uint8_t*)0x7fff001fee7b = t668;
    *(uint8_t*)0x7fff001fee7a = t669;
    *(uint8_t*)0x7fff001fee79 = t670;
    *(uint64_t*)0x7fff001fee78 = v7376;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v7419;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v7392;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v7413;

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
    *(uint8_t*)0x7fff001fee27 = t671;
    *(uint8_t*)0x7fff001fee26 = t672;
    *(uint8_t*)0x7fff001fee25 = t673;
    *(uint8_t*)0x7fff001fee24 = t674;
    *(uint8_t*)0x7fff001fee23 = t675;
    *(uint8_t*)0x7fff001fee22 = t676;
    *(uint8_t*)0x7fff001fee21 = t677;
    *(uint64_t*)0x7fff001fee20 = v7313;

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
