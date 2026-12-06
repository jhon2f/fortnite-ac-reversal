# Devirtualized pseudocode — chain bdll_1803d00ee

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d00ee` |
| seed | `0x476e1a1aece977a7` |
| insns_emulated | `1136` |
| expected_insns | `7912` |
| halt_reason | `cpu_fault=3 (disasm='ucomisd xmm0, xmm1' va=0x1803d28a7)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803d28a7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 992 |
| raw mem_writes | 1412 |
| stmts after lifting | 2404 |
| constant-only writes before fold | 1272 |
| constant-only writes after fold  | 1272 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 681 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xecac76a93b08927e
   rcx = 0x1803d288d
   rdx = 0x1353895844f723eb
   r12 = 0x7fff001fee40
   r13 = 0x1
   rsp = 0x7fff001fee38
   rip = 0x1803d28a7
```

## CSE common sub-expressions

```
    t1 = (v2926 ^ v2922)
    t2 = (v2928 * v2922)
    t3 = (v2967 >> 0xe)
    t4 = (v2995 >> 0x2e)
    t5 = zext<?>(v3006)
    t6 = (v2999 >> (zext<64>(extract<7:0>(v2971)) & 0x3f))
    t7 = (v3009 ^ v2935)
    t8 = (v3033 ^ v3031)
    t9 = (v3035 * v3031)
   t10 = (v3046 >> 0xe)
   t11 = (v3057 >> 0x2e)
   t12 = zext<?>(v3068)
   t13 = (v3061 >> (zext<64>(extract<7:0>(v3050)) & 0x3f))
   t14 = (v3024 * v2922)
   t15 = (v3071 ^ v3042)
   t16 = (v3082 * v3031)
   t17 = (v3078 ^ v3089)
   t18 = (v3100 ^ v3093)
   t19 = (v3111 ^ v3109)
   t20 = (v3113 * v3109)
   t21 = (v3124 >> 0xe)
   t22 = (v3135 >> 0x2e)
   t23 = zext<?>(v3146)
   t24 = (v3139 >> (zext<64>(extract<7:0>(v3128)) & 0x3f))
   t25 = (v3149 ^ v3120)
   t26 = (v3156 * v3109)
   t27 = (v3163 ^ v3089)
   t28 = (v3174 ^ v3167)
   t29 = (v3176 | v3102)
   t30 = concat(0xc9d2a3acaed556, ((v3188 == 1) ? 0x1 : 0x0))
   t31 = (v3194 ^ v3192)
   t32 = (v3209 * v3192)
   t33 = (v3220 >> 0xe)
   t34 = concat(0xc9d2a3acaed556, (((v3188 == 1) ? 0x1 : 0x0) & 0x1))
   t35 = (v3238 >> 0x2e)
   t36 = zext<?>(v3249)
   t37 = (v3242 >> (zext<64>(extract<7:0>(v3224)) & 0x3f))
   t38 = (v3252 ^ v3216)
   t39 = (v3259 * v3192)
   t40 = (v3266 ^ v3089)
   t41 = concat(0x0, ((v3292 == 1) ? 0x1 : 0x0))
   t42 = (v3300 ^ v3298)
   t43 = (v3302 * v3298)
   t44 = (v3313 >> 0xe)
   t45 = (v3324 >> 0x2e)
   t46 = zext<?>(v3335)
   t47 = (v3328 >> (zext<64>(extract<7:0>(v3317)) & 0x3f))
   t48 = (v3338 ^ v3309)
   t49 = (v3345 * v3298)
   t50 = zext<?>(v3372)
   t51 = (v3365 ^ v3089)
   t52 = zext<?>(v3393)
   t53 = (v3412 - v3369)
   t54 = (v3435 + v3414)
   t55 = (v3437 * v3394)
   t56 = (v3704 + v3422)
   t57 = (v3749 - v3719)
   t58 = (v3845 + v3751)
   t59 = (v4361 ^ v4359)
   t60 = (v4363 * v4359)
   t61 = (v4374 >> 0x30)
   t62 = (v4385 >> 0xc)
   t63 = zext<?>(v4396)
   t64 = (v4389 >> (zext<64>(extract<7:0>(v4378)) & 0x3f))
   t65 = (v4430 ^ v4428)
   t66 = (v4432 * v4428)
   t67 = (v4443 >> 0x30)
   t68 = (v4454 >> 0xc)
   t69 = zext<?>(v4465)
   t70 = (v4458 >> (zext<64>(extract<7:0>(v4447)) & 0x3f))
   t71 = (v4399 ^ v4370)
   t72 = (v4475 * v4359)
   t73 = (v4468 ^ v4439)
   t74 = (v4495 ^ v4493)
   t75 = (v4497 * v4493)
   t76 = (v4508 >> 0x30)
   t77 = (v4486 * v4428)
   t78 = (v4482 ^ v4519)
   t79 = (v4530 >> 0xc)
   t80 = zext<?>(v4541)
   t81 = (v4534 >> (zext<64>(extract<7:0>(v4512)) & 0x3f))
   t82 = (v4551 ^ v4523)
   t83 = (v4544 ^ v4504)
   t84 = (v4560 * v4493)
   t85 = (v4567 ^ v4519)
   t86 = (v4578 ^ v4571)
   t87 = (v4580 | v4553)
   t88 = concat(0x0, ((v4609 == 1) ? 0x1 : 0x0))
   t89 = (v3549 ^ v4624)
   t90 = (v4626 * v4624)
   t91 = (v4637 >> 0x30)
   t92 = (v4648 >> 0xc)
   t93 = zext<?>(v4659)
   t94 = (v4652 >> (zext<64>(extract<7:0>(v4641)) & 0x3f))
   t95 = (v4662 ^ v4633)
   t96 = (v4669 * v4624)
   t97 = (v4676 ^ v4519)
   t98 = (v4687 ^ v4680)
   t99 = concat(0x0, ((v4694 == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v4711)
  t101 = (v4589 * v4719)
  t102 = (v4752 - v4737)
  t103 = (v4775 + v4737)
  t104 = (v4787 - v4779)
  t105 = (v4797 + v4789)
  t106 = (v4799 * v3394)
  t107 = (v4807 + v4779)
  t108 = (v5036 - v4862)
  t109 = concat(extract<63:8>(v4633), 0x0)
  t110 = (v5447 - v4862)
  t111 = (v5449 - v5457)
  t112 = (v5467 + v5459)
  t113 = (v5549 ^ v5545)
  t114 = (v5551 * v5545)
  t115 = (v5579 >> 0x3c)
  t116 = (v5611 >> 0x20)
  t117 = zext<?>(v5622)
  t118 = (v5615 >> (zext<64>(extract<7:0>(v5583)) & 0x3f))
  t119 = (v5625 ^ v5558)
  t120 = (v5632 * v5545)
  t121 = (v5645 ^ v5643)
  t122 = (v5647 * v5643)
  t123 = (v5658 >> 0x3c)
  t124 = (v5669 >> 0x20)
  t125 = zext<?>(v5680)
  t126 = (v5673 >> (zext<64>(extract<7:0>(v5662)) & 0x3f))
  t127 = (v5683 ^ v5654)
  t128 = (v5690 * v5643)
  t129 = (v5697 ^ v5639)
  t130 = (v5710 ^ v5708)
  t131 = (v5712 * v5708)
  t132 = (v5723 >> 0x3c)
  t133 = (v5734 ^ v5701)
  t134 = (v5743 >> 0x20)
  t135 = zext<?>(v5754)
  t136 = (v5747 >> (zext<64>(extract<7:0>(v5727)) & 0x3f))
  t137 = (v5757 ^ v5719)
  t138 = (v5764 * v5708)
  t139 = (v5771 ^ v5639)
  t140 = (v5782 ^ v5775)
  t141 = (v5827 + v4862)
  t142 = (v5837 - v5829)
  t143 = (v5784 | v5736)
  t144 = concat(extract<63:8>(v5851), ((v5856 == 1) ? 0x1 : 0x0))
  t145 = (v5862 ^ v5860)
  t146 = (v5864 * v5860)
  t147 = (v5875 >> 0x3c)
  t148 = (v5886 >> 0x20)
  t149 = zext<?>(v5897)
  t150 = (v5890 >> (zext<64>(extract<7:0>(v5879)) & 0x3f))
  t151 = (v5900 ^ v5871)
  t152 = (v5907 * v5860)
  t153 = concat(0x0, (0x1 & ((v5856 == 1) ? 0x1 : 0x0)))
  t154 = (v5914 ^ v5639)
  t155 = concat(0x0, ((v5947 == 1) ? 0x1 : 0x0))
  t156 = (v5959 ^ v5957)
  t157 = (v5961 * v5957)
  t158 = (v5972 >> 0x3c)
  t159 = (v5983 >> 0x20)
  t160 = zext<?>(v5994)
  t161 = (v5987 >> (zext<64>(extract<7:0>(v5976)) & 0x3f))
  t162 = zext<?>(v6005)
  t163 = zext<?>(v6008)
  t164 = (v5997 ^ v5968)
  t165 = (v6016 * v5957)
  t166 = (v6023 ^ v5639)
  t167 = (v6045 - v4862)
  t168 = (v6047 - v5070)
  t169 = (v6063 - v5847)
  t170 = (v6079 + v6071)
  t171 = (v5829 + v3352)
  t172 = (v6089 + v5847)
  t173 = (v6105 + v6097)
  t174 = (v6081 * v6009)
  t175 = (v6107 + v6115)
  t176 = (v6138 * v6140)
  t177 = (v6142 * v6009)
  t178 = (v6146 + v6140)
  t179 = concat(extract<63:8>(v5847), 0x89)
  t180 = concat(extract<63:8>(v5847), 0x76)
  t181 = concat(extract<63:8>(v6027), 0x0)
  t182 = concat(extract<63:8>(v6027), 0x76)
  t183 = (v6270 * v5547)
  t184 = (v6272 * v6150)
  t185 = (v6278 + v5547)
  t186 = (v6301 * v6303)
  t187 = (v6305 * v6150)
  t188 = (v6309 + v6303)
  t189 = (v6353 | v3394)
  t190 = (v6369 | v6360)
  t191 = (v6376 * v6336)
  t192 = (v6395 * v6397)
  t193 = (v6399 * v6150)
  t194 = (v6403 + v6397)
  t195 = (v6430 * v6150)
  t196 = (v6434 + v6428)
  t197 = (v6804 + v2924)
  t198 = (v6816 | v6276)
  t199 = (v6825 | v4719)
  t200 = (v6808 * v6832)
  t201 = (v6839 + v6798)
  t202 = (v7025 * v7033)
  t203 = (v7017 * v7033)
  t204 = (v6923 + v7039)
  t205 = (v7035 + zext<?>(v7045))
  t206 = zext<?>(v7122)
  t207 = (v7001 - v7039)
  t208 = (v7009 - (v7035 + zext<?>(v7132)))
  t209 = (v7138 * v7123)
  t210 = (v7150 * v7123)
  t211 = extract<127:64>((zext<?>(v7150) * zext<?>(v7123)))
  t212 = (v7153 | v7146)
  t213 = (v7152 + v7043)
  t214 = ((v7157 + v7051) + zext<?>(v7166))
  t215 = (v7182 * v7184)
  t216 = (v7206 | v4604)
  t217 = concat(0x0, ((v7213 == 0) ? 0x1 : 0x0))
  t218 = zext<?>(v7392)
  t219 = (v7393 | v7192)
  t220 = (v7400 * v7184)
  t221 = (v7411 * v7407)
  t222 = (v7413 + v7186)
  t223 = (v7425 * v7184)
  t224 = (v7407 * v7180)
  t225 = (v7431 + v7427)
  t226 = (v7435 * v6276)
  t227 = (v7443 + v7417)
  t228 = (v7476 * v7478)
  t229 = (v7484 + v7480)
  t230 = (v7480 - v7496)
  t231 = (v7519 + v7511)
  t232 = (v7521 * v7529)
  t233 = (v7529 | v7494)
  t234 = (v7468 * v7478)
  t235 = (v7559 - v7555)
  t236 = (v7580 + v7561)
  t237 = (v7590 + v7582)
  t238 = (v7592 * v7548)
  t239 = (v7631 + v7616)
  t240 = (v7641 - v7633)
  t241 = (v7651 + v7643)
  t242 = (v7511 - v7535)
  t243 = (v7675 + v7667)
  t244 = (v7667 - v7685)
  t245 = (v7697 + v7689)
  t246 = (v7718 + v7582)
  t247 = (v7720 - v7600)
  t248 = (v7740 - v7600)
  t249 = (v7748 - v7736)
  t250 = (v7770 - v7600)
  t251 = (v7772 - v7736)
  t252 = (v7782 - v7766)
  t253 = (v7802 + v7800)
  t254 = (v7555 + v7812)
  t255 = (v7814 + v7780)
  t256 = (v7822 + v7790)
  t257 = (v7830 + v7766)
  t258 = (v7846 + v7838)
  t259 = (v7804 * v7856)
  t260 = (v7848 + v7858)
  t261 = (v7945 * v7856)
  t262 = (v7976 - v7633)
  t263 = (v7986 - v7988)
  t264 = (v8010 - v8006)
  t265 = (v8028 + v8018)
  t266 = (v8050 + v8042)
  t267 = (v8052 + v7988)
  t268 = (v8068 + v8026)
  t269 = (v8030 * v7856)
  t270 = (v8076 + v8084)
  t271 = (v8096 + v8088)
  t272 = (v8098 + 0x20efa)
  t273 = (v8161 * v4719)
  t274 = (v8175 + v8167)
  t275 = (v8167 - v8185)
  t276 = (v8197 + v8189)
  t277 = (v8199 * v7856)
  t278 = (v8163 + v8038)
  t279 = (v8211 + v7496)
  t280 = (v8219 + v7531)
  t281 = (v8227 + v7685)
  t282 = (v8243 + v8185)
  t283 = (v8251 + v8207)
  t284 = (v8267 + v8259)
  t285 = (v8269 + v6119)
  t286 = zext<?>(v8299)
  t287 = zext<?>(v8302)
  t288 = extract<63:56>(v2059)
  t289 = extract<55:48>(v2059)
  t290 = extract<47:40>(v2059)
  t291 = extract<39:32>(v2059)
  t292 = extract<31:24>(v2059)
  t293 = extract<23:16>(v2059)
  t294 = extract<15:8>(v2059)
  t295 = extract<63:56>(v2050)
  t296 = extract<55:48>(v2050)
  t297 = extract<47:40>(v2050)
  t298 = extract<39:32>(v2050)
  t299 = extract<31:24>(v2050)
  t300 = extract<23:16>(v2050)
  t301 = extract<15:8>(v2050)
  t302 = extract<63:56>(v2056)
  t303 = extract<55:48>(v2056)
  t304 = extract<47:40>(v2056)
  t305 = extract<39:32>(v2056)
  t306 = extract<31:24>(v2056)
  t307 = extract<23:16>(v2056)
  t308 = extract<15:8>(v2056)
  t309 = extract<63:56>(v2048)
  t310 = extract<55:48>(v2048)
  t311 = extract<47:40>(v2048)
  t312 = extract<39:32>(v2048)
  t313 = extract<31:24>(v2048)
  t314 = extract<23:16>(v2048)
  t315 = extract<15:8>(v2048)
  t316 = extract<63:56>(v2049)
  t317 = extract<55:48>(v2049)
  t318 = extract<47:40>(v2049)
  t319 = extract<39:32>(v2049)
  t320 = extract<31:24>(v2049)
  t321 = extract<23:16>(v2049)
  t322 = extract<15:8>(v2049)
  t323 = extract<63:56>(v2055)
  t324 = extract<55:48>(v2055)
  t325 = extract<47:40>(v2055)
  t326 = extract<39:32>(v2055)
  t327 = extract<31:24>(v2055)
  t328 = extract<23:16>(v2055)
  t329 = extract<15:8>(v2055)
  t330 = extract<63:56>(v2054)
  t331 = extract<55:48>(v2054)
  t332 = extract<47:40>(v2054)
  t333 = extract<39:32>(v2054)
  t334 = extract<31:24>(v2054)
  t335 = extract<23:16>(v2054)
  t336 = extract<15:8>(v2054)
  t337 = extract<63:56>(v2051)
  t338 = extract<55:48>(v2051)
  t339 = extract<47:40>(v2051)
  t340 = extract<39:32>(v2051)
  t341 = extract<31:24>(v2051)
  t342 = extract<23:16>(v2051)
  t343 = extract<15:8>(v2051)
  t344 = extract<63:56>(v2247)
  t345 = extract<55:48>(v2247)
  t346 = extract<47:40>(v2247)
  t347 = extract<39:32>(v2247)
  t348 = extract<31:24>(v2247)
  t349 = extract<23:16>(v2247)
  t350 = extract<15:8>(v2247)
  t351 = extract<63:56>(v2058)
  t352 = extract<55:48>(v2058)
  t353 = extract<47:40>(v2058)
  t354 = extract<39:32>(v2058)
  t355 = extract<31:24>(v2058)
  t356 = extract<23:16>(v2058)
  t357 = extract<15:8>(v2058)
  t358 = extract<63:56>(v2053)
  t359 = extract<55:48>(v2053)
  t360 = extract<47:40>(v2053)
  t361 = extract<39:32>(v2053)
  t362 = extract<31:24>(v2053)
  t363 = extract<23:16>(v2053)
  t364 = extract<15:8>(v2053)
  t365 = extract<63:56>(v2057)
  t366 = extract<55:48>(v2057)
  t367 = extract<47:40>(v2057)
  t368 = extract<39:32>(v2057)
  t369 = extract<31:24>(v2057)
  t370 = extract<23:16>(v2057)
  t371 = extract<15:8>(v2057)
  t372 = extract<31:0>(v2971)
  t373 = extract<31:0>(v3050)
  t374 = extract<31:0>(v3128)
  t375 = extract<63:56>(v2924)
  t376 = extract<55:48>(v2924)
  t377 = extract<47:40>(v2924)
  t378 = extract<39:32>(v2924)
  t379 = extract<31:24>(v2924)
  t380 = extract<23:16>(v2924)
  t381 = extract<15:8>(v2924)
  t382 = extract<31:0>(v3224)
  t383 = (v3270 - v3277)
  t384 = extract<31:0>(v3317)
  t385 = (((v3188 == 1) ? 0x1 : 0x0) & 0x1)
  t386 = zext<?>(v3371)
  t387 = extract<63:56>(v3375)
  t388 = extract<55:48>(v3375)
  t389 = extract<47:40>(v3375)
  t390 = extract<39:32>(v3375)
  t391 = extract<31:24>(v3375)
  t392 = extract<23:16>(v3375)
  t393 = extract<15:8>(v3375)
  t394 = (extract<31:0>(v3296) & v3372)
  t395 = extract<63:56>(v3394)
  t396 = extract<55:48>(v3394)
  t397 = extract<47:40>(v3394)
  t398 = extract<39:32>(v3394)
  t399 = extract<31:24>(v3393)
  t400 = extract<23:16>(v3393)
  t401 = extract<15:8>(v3393)
  t402 = extract<63:56>(v3445)
  t403 = extract<55:48>(v3445)
  t404 = extract<47:40>(v3445)
  t405 = extract<39:32>(v3445)
  t406 = extract<31:24>(v3445)
  t407 = extract<23:16>(v3445)
  t408 = extract<15:8>(v3445)
  t409 = extract<63:56>(v3484)
  t410 = extract<55:48>(v3484)
  t411 = extract<47:40>(v3484)
  t412 = extract<39:32>(v3484)
  t413 = extract<31:24>(v3484)
  t414 = extract<23:16>(v3484)
  t415 = extract<15:8>(v3484)
  t416 = extract<63:56>(v3497)
  t417 = extract<55:48>(v3497)
  t418 = extract<47:40>(v3497)
  t419 = extract<39:32>(v3497)
  t420 = extract<31:24>(v3497)
  t421 = extract<23:16>(v3497)
  t422 = extract<15:8>(v3497)
  t423 = extract<63:56>(v3510)
  t424 = extract<55:48>(v3510)
  t425 = extract<47:40>(v3510)
  t426 = extract<39:32>(v3510)
  t427 = extract<31:24>(v3510)
  t428 = extract<23:16>(v3510)
  t429 = extract<15:8>(v3510)
  t430 = extract<63:56>(v3523)
  t431 = extract<55:48>(v3523)
  t432 = extract<47:40>(v3523)
  t433 = extract<39:32>(v3523)
  t434 = extract<31:24>(v3523)
  t435 = extract<23:16>(v3523)
  t436 = extract<15:8>(v3523)
  t437 = extract<63:56>(v3564)
  t438 = extract<55:48>(v3564)
  t439 = extract<47:40>(v3564)
  t440 = extract<39:32>(v3564)
  t441 = extract<31:24>(v3564)
  t442 = extract<23:16>(v3564)
  t443 = extract<15:8>(v3564)
  t444 = extract<63:56>(v3704)
  t445 = extract<55:48>(v3704)
  t446 = extract<47:40>(v3704)
  t447 = extract<39:32>(v3704)
  t448 = extract<31:24>(v3704)
  t449 = extract<23:16>(v3704)
  t450 = extract<15:8>(v3704)
  t451 = extract<63:56>(v3719)
  t452 = extract<55:48>(v3719)
  t453 = extract<47:40>(v3719)
  t454 = extract<39:32>(v3719)
  t455 = extract<31:24>(v3719)
  t456 = extract<23:16>(v3719)
  t457 = extract<15:8>(v3719)
  t458 = extract<63:56>(v3847)
  t459 = extract<55:48>(v3847)
  t460 = extract<47:40>(v3847)
  t461 = extract<39:32>(v3847)
  t462 = extract<31:24>(v3847)
  t463 = extract<23:16>(v3847)
  t464 = extract<15:8>(v3847)
  t465 = extract<31:0>(v4378)
  t466 = extract<31:0>(v4447)
  t467 = extract<31:0>(v4512)
  t468 = extract<63:56>(v4604)
  t469 = extract<55:48>(v4604)
  t470 = extract<47:40>(v4604)
  t471 = extract<39:32>(v4604)
  t472 = extract<31:24>(v4604)
  t473 = extract<23:16>(v4604)
  t474 = extract<15:8>(v4604)
  t475 = extract<31:0>(v4641)
  t476 = extract<63:56>(v4689)
  t477 = extract<55:48>(v4689)
  t478 = extract<47:40>(v4689)
  t479 = extract<39:32>(v4689)
  t480 = extract<31:24>(v4689)
  t481 = extract<23:16>(v4689)
  t482 = extract<15:8>(v4689)
  t483 = (extract<31:0>(v4709) & extract<31:0>(v4622))
  t484 = extract<63:56>(v4719)
  t485 = extract<55:48>(v4719)
  t486 = extract<47:40>(v4719)
  t487 = extract<39:32>(v4719)
  t488 = extract<31:24>(v4711)
  t489 = extract<23:16>(v4711)
  t490 = extract<15:8>(v4711)
  t491 = extract<63:56>(v4862)
  t492 = extract<55:48>(v4862)
  t493 = extract<47:40>(v4862)
  t494 = extract<39:32>(v4862)
  t495 = extract<31:24>(v4862)
  t496 = extract<23:16>(v4862)
  t497 = extract<15:8>(v4862)
  t498 = extract<63:56>(v5070)
  t499 = extract<55:48>(v5070)
  t500 = extract<47:40>(v5070)
  t501 = extract<39:32>(v5070)
  t502 = extract<31:24>(v5070)
  t503 = extract<23:16>(v5070)
  t504 = extract<15:8>(v5070)
  t505 = extract<31:0>(v5583)
  t506 = extract<31:0>(v5662)
  t507 = extract<31:0>(v5727)
  t508 = extract<31:0>(v5879)
  t509 = (v5925 - v5932)
  t510 = extract<31:0>(v5976)
  t511 = (0x1 & ((v5856 == 1) ? 0x1 : 0x0))
  t512 = zext<?>(v6004)
  t513 = (extract<31:0>(v5955) & v6005)
  t514 = extract<63:56>(v6027)
  t515 = extract<55:48>(v6027)
  t516 = extract<47:40>(v6027)
  t517 = extract<39:32>(v6027)
  t518 = extract<31:24>(v6027)
  t519 = extract<23:16>(v6027)
  t520 = extract<15:8>(v6027)
  t521 = extract<63:56>(v6119)
  t522 = extract<55:48>(v6119)
  t523 = extract<47:40>(v6119)
  t524 = extract<39:32>(v6119)
  t525 = extract<31:24>(v6119)
  t526 = extract<23:16>(v6119)
  t527 = extract<15:8>(v6119)
  t528 = extract<63:56>(v6152)
  t529 = extract<55:48>(v6152)
  t530 = extract<47:40>(v6152)
  t531 = extract<39:32>(v6152)
  t532 = extract<31:24>(v6152)
  t533 = extract<23:16>(v6152)
  t534 = extract<15:8>(v6152)
  t535 = extract<63:56>(v6282)
  t536 = extract<55:48>(v6282)
  t537 = extract<47:40>(v6282)
  t538 = extract<39:32>(v6282)
  t539 = extract<31:24>(v6282)
  t540 = extract<23:16>(v6282)
  t541 = extract<15:8>(v6282)
  t542 = extract<63:56>(v6313)
  t543 = extract<55:48>(v6313)
  t544 = extract<47:40>(v6313)
  t545 = extract<39:32>(v6313)
  t546 = extract<31:24>(v6313)
  t547 = extract<23:16>(v6313)
  t548 = extract<15:8>(v6313)
  t549 = extract<63:56>(v6407)
  t550 = extract<55:48>(v6407)
  t551 = extract<47:40>(v6407)
  t552 = extract<39:32>(v6407)
  t553 = extract<31:24>(v6407)
  t554 = extract<23:16>(v6407)
  t555 = extract<15:8>(v6407)
  t556 = extract<63:56>(v6438)
  t557 = extract<55:48>(v6438)
  t558 = extract<47:40>(v6438)
  t559 = extract<39:32>(v6438)
  t560 = extract<31:24>(v6438)
  t561 = extract<23:16>(v6438)
  t562 = extract<15:8>(v6438)
  t563 = extract<63:56>(v6276)
  t564 = extract<55:48>(v6276)
  t565 = extract<47:40>(v6276)
  t566 = extract<39:32>(v6276)
  t567 = extract<31:24>(v6008)
  t568 = extract<23:16>(v6008)
  t569 = extract<15:8>(v6008)
  t570 = (0x1 | v6008)
  t571 = extract<63:56>(v7242)
  t572 = extract<55:48>(v7242)
  t573 = extract<47:40>(v7242)
  t574 = extract<39:32>(v7242)
  t575 = extract<31:24>(v7242)
  t576 = extract<23:16>(v7242)
  t577 = extract<15:8>(v7242)
  t578 = extract<63:56>(v7255)
  t579 = extract<55:48>(v7255)
  t580 = extract<47:40>(v7255)
  t581 = extract<39:32>(v7255)
  t582 = extract<31:24>(v7255)
  t583 = extract<23:16>(v7255)
  t584 = extract<15:8>(v7255)
  t585 = extract<63:56>(v7294)
  t586 = extract<55:48>(v7294)
  t587 = extract<47:40>(v7294)
  t588 = extract<39:32>(v7294)
  t589 = extract<31:24>(v7294)
  t590 = extract<23:16>(v7294)
  t591 = extract<15:8>(v7294)
  t592 = extract<63:56>(v7307)
  t593 = extract<55:48>(v7307)
  t594 = extract<47:40>(v7307)
  t595 = extract<39:32>(v7307)
  t596 = extract<31:24>(v7307)
  t597 = extract<23:16>(v7307)
  t598 = extract<15:8>(v7307)
  t599 = extract<63:56>(v6387)
  t600 = extract<55:48>(v6387)
  t601 = extract<47:40>(v6387)
  t602 = extract<39:32>(v6387)
  t603 = extract<31:24>(v6387)
  t604 = extract<23:16>(v6387)
  t605 = extract<15:8>(v6387)
  t606 = extract<63:56>(v7331)
  t607 = extract<55:48>(v7331)
  t608 = extract<47:40>(v7331)
  t609 = extract<39:32>(v7331)
  t610 = extract<31:24>(v7331)
  t611 = extract<23:16>(v7331)
  t612 = extract<15:8>(v7331)
  t613 = extract<63:56>(v7344)
  t614 = extract<55:48>(v7344)
  t615 = extract<47:40>(v7344)
  t616 = extract<39:32>(v7344)
  t617 = extract<31:24>(v7344)
  t618 = extract<23:16>(v7344)
  t619 = extract<15:8>(v7344)
  t620 = extract<63:56>(v6843)
  t621 = extract<55:48>(v6843)
  t622 = extract<47:40>(v6843)
  t623 = extract<39:32>(v6843)
  t624 = extract<31:24>(v6843)
  t625 = extract<23:16>(v6843)
  t626 = extract<15:8>(v6843)
  t627 = extract<63:56>(v7172)
  t628 = extract<55:48>(v7172)
  t629 = extract<47:40>(v7172)
  t630 = extract<39:32>(v7172)
  t631 = extract<31:24>(v7172)
  t632 = extract<23:16>(v7172)
  t633 = extract<15:8>(v7172)
  t634 = extract<63:56>(v7164)
  t635 = extract<55:48>(v7164)
  t636 = extract<47:40>(v7164)
  t637 = extract<39:32>(v7164)
  t638 = extract<31:24>(v7164)
  t639 = extract<23:16>(v7164)
  t640 = extract<15:8>(v7164)
  t641 = (extract<31:0>(v7215) & 0x1)
  t642 = extract<63:56>(v7447)
  t643 = extract<55:48>(v7447)
  t644 = extract<47:40>(v7447)
  t645 = extract<39:32>(v7447)
  t646 = extract<31:24>(v7447)
  t647 = extract<23:16>(v7447)
  t648 = extract<15:8>(v7447)
  t649 = extract<63:56>(v7496)
  t650 = extract<55:48>(v7496)
  t651 = extract<47:40>(v7496)
  t652 = extract<39:32>(v7496)
  t653 = extract<31:24>(v7496)
  t654 = extract<23:16>(v7496)
  t655 = extract<15:8>(v7496)
  t656 = extract<63:56>(v7531)
  t657 = extract<55:48>(v7531)
  t658 = extract<47:40>(v7531)
  t659 = extract<39:32>(v7531)
  t660 = extract<31:24>(v7531)
  t661 = extract<23:16>(v7531)
  t662 = extract<15:8>(v7531)
  t663 = extract<63:56>(v7561)
  t664 = extract<55:48>(v7561)
  t665 = extract<47:40>(v7561)
  t666 = extract<39:32>(v7561)
  t667 = extract<31:24>(v7561)
  t668 = extract<23:16>(v7561)
  t669 = extract<15:8>(v7561)
  t670 = extract<63:56>(v7616)
  t671 = extract<55:48>(v7616)
  t672 = extract<47:40>(v7616)
  t673 = extract<39:32>(v7616)
  t674 = extract<31:24>(v7616)
  t675 = extract<23:16>(v7616)
  t676 = extract<15:8>(v7616)
  t677 = extract<63:56>(v7862)
  t678 = extract<55:48>(v7862)
  t679 = extract<47:40>(v7862)
  t680 = extract<39:32>(v7862)
  t681 = extract<31:24>(v7862)
  t682 = extract<23:16>(v7862)
  t683 = extract<15:8>(v7862)
  t684 = extract<63:56>(v7957)
  t685 = extract<55:48>(v7957)
  t686 = extract<47:40>(v7957)
  t687 = extract<39:32>(v7957)
  t688 = extract<31:24>(v7957)
  t689 = extract<23:16>(v7957)
  t690 = extract<15:8>(v7957)
  t691 = extract<63:56>(v8100)
  t692 = extract<55:48>(v8100)
  t693 = extract<47:40>(v8100)
  t694 = extract<39:32>(v8100)
  t695 = extract<31:24>(v8100)
  t696 = extract<23:16>(v8100)
  t697 = extract<15:8>(v8100)
  t698 = concat(v7966, v7967, v7968, v7969, v7970, v7971, v7972, v7973, v7873, v7874, v7875, v7876, v7877, v7878, v7879, v7880)
  t699 = concat(v8140, v8141, v8142, v8143, v8144, v8145, v8146, v8147, v8109, v8110, v8111, v8112, v8113, v8114, v8115, v8116)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18169603d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1809433b4: mov rbp, rsp
    rbp = v2791;

    // 0x1809433be: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x1809433c6: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x1809433ce: mov r11, qword ptr [r12 + 0x1a8]
    r11 = v2752;

    // 0x180943417: imul r10, rax
    r10 = v2889;

    // 0x18094341b: mov r9, rax
    r9 = v2845;

    // 0x18094342f: mov rax, rdx
    rax = v2815;

    // 0x180943432: mov r14, rdx
    r14 = v2815;

    // 0x180943435: xor r14, r8
    r14 = t1;

    // 0x180943438: imul r14, r8
    r14 = t2;

    // 0x180943449: mov rsi, r14
    rsi = v2935;

    // 0x18094344e: shr rsi, cl
    rsi = t3;

    // 0x18094345a: mov r11, r14
    r11 = v2935;

    // 0x18094345f: shr r11, cl
    r11 = t4;

    // 0x180943462: mov ecx, esi
    rcx = t5;

    // 0x180943464: shr r11, cl
    r11 = t6;

    // 0x18094346a: xor r11, r14
    r11 = t7;

    // 0x180943477: mov r15, rax
    r15 = v2924;

    // 0x18094347a: xor r15, r14
    r15 = t8;

    // 0x18094347d: imul r15, r14
    r15 = t9;

    // 0x180943481: mov rsi, r15
    rsi = v3042;

    // 0x180943486: shr rsi, cl
    rsi = t10;

    // 0x180943489: mov r10, r15
    r10 = v3042;

    // 0x18094348e: shr r10, cl
    r10 = t11;

    // 0x180943491: mov ecx, esi
    rcx = t12;

    // 0x180943493: shr r10, cl
    r10 = t13;

    // 0x180943496: imul r11, r8
    r11 = t14;

    // 0x18094349a: xor r10, r15
    r10 = t15;

    // 0x18094349d: imul r10, r14
    r10 = t16;

    // 0x1809434a1: xor r11, r10
    r11 = t17;

    // 0x1809434ae: xor r8, r11
    r8 = t18;

    // 0x1809434bb: mov r14, rax
    r14 = v2924;

    // 0x1809434be: xor r14, r11
    r14 = t19;

    // 0x1809434c1: imul r14, r11
    r14 = t20;

    // 0x1809434c5: mov rsi, r14
    rsi = v3120;

    // 0x1809434ca: shr rsi, cl
    rsi = t21;

    // 0x1809434cd: mov r15, r14
    r15 = v3120;

    // 0x1809434d2: shr r15, cl
    r15 = t22;

    // 0x1809434d5: mov ecx, esi
    rcx = t23;

    // 0x1809434d7: shr r15, cl
    r15 = t24;

    // 0x1809434da: xor r15, r14
    r15 = t25;

    // 0x1809434dd: imul r15, r11
    r15 = t26;

    // 0x1809434e1: xor r15, r10
    r15 = t27;

    // 0x1809434ee: xor rcx, r15
    rcx = t28;

    // 0x1809434f1: or rcx, r8
    rcx = t29;

    // 0x1809434f4: sete r11b
    r11 = t30;

    // 0x180943502: mov r14, rax
    r14 = v2924;

    // 0x180943505: mov r13, rax
    r13 = v2924;

    // 0x18094350f: xor r14, r8
    r14 = t31;

    // 0x180943512: imul r14, r8
    r14 = t32;

    // 0x180943516: mov rsi, r14
    rsi = v3216;

    // 0x18094351b: shr rsi, cl
    rsi = t33;

    // 0x18094351e: and r11b, r9b
    r11 = t34;

    // 0x180943521: mov r15, r14
    r15 = v3216;

    // 0x180943526: shr r15, cl
    r15 = t35;

    // 0x180943529: mov ecx, esi
    rcx = t36;

    // 0x18094352b: shr r15, cl
    r15 = t37;

    // 0x18094352e: xor r15, r14
    r15 = t38;

    // 0x180943531: imul r15, r8
    r15 = t39;

    // 0x180943535: xor r15, r10
    r15 = t40;

    // 0x180943547: sete al
    rax = t41;

    // 0x18094354a: mov r9, rax
    r9 = v3294;

    // 0x180943557: mov r15, r13
    r15 = v3196;

    // 0x18094355a: xor r15, r14
    r15 = t42;

    // 0x18094355d: imul r15, r14
    r15 = t43;

    // 0x180943561: mov rsi, r15
    rsi = v3309;

    // 0x180943566: shr rsi, cl
    rsi = t44;

    // 0x180943569: mov rdx, r15
    rdx = v3309;

    // 0x18094356e: shr rdx, cl
    rdx = t45;

    // 0x180943571: mov ecx, esi
    rcx = t46;

    // 0x180943573: shr rdx, cl
    rdx = t47;

    // 0x180943576: xor rdx, r15
    rdx = t48;

    // 0x180943579: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x180943584: imul rdx, r14
    rdx = t49;

    // 0x180943588: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18094358d: movzx ecx, r11b
    rcx = t50;

    // 0x180943591: xor rdx, r10
    rdx = t51;

    // 0x180943598: and r9d, ecx
    r9 = t52;

    // 0x18094359f: mov rcx, rdx
    rcx = v3375;

    // 0x1809435a2: sub rcx, rax
    rcx = t53;

    // 0x1809435a5: mov rdx, rax
    rdx = v3369;

    // 0x1809435b9: add rax, rcx
    rax = t54;

    // 0x1809435bc: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1809435e3: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1809435f2: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1809435fe: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18094360d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180943628: mov r14, qword ptr [r12 + 0x138]
    r14 = v2053;

    // 0x18094363f: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1809436db: imul rax, r9
    rax = t55;

    // 0x1809436e6: add rax, rdx
    rax = t56;

    // 0x1809436f7: mov r12, rsi
    r12 = v3685;

    // 0x1809436fa: sub r12, rax
    r12 = t57;

    // 0x180943707: mov r10, rcx
    r10 = v3683;

    // 0x18094370a: mov rdi, rcx
    rdi = v3683;

    // 0x18094370d: xor r10, r9
    r10 = v3759;

    // 0x180943714: mov rax, qword ptr [rbp - 0x18]
    rax = v2817;

    // 0x180943720: mov rsi, r10
    rsi = v3772;

    // 0x18094372a: mov r8, rax
    r8 = v3776;

    // 0x180943733: mov r15, r10
    r15 = v3772;

    // 0x18094374a: add rax, r12
    rax = t58;

    // 0x18094375e: mov rsi, rdi
    rsi = v3763;

    // 0x180943761: mov r11, rdi
    r11 = v3763;

    // 0x180943764: xor rsi, r13
    rsi = v3866;

    // 0x18094376b: mov rdi, rsi
    rdi = v3879;

    // 0x180943773: mov r12, rsi
    r12 = v3879;

    // 0x180943794: mov r9, r11
    r9 = v3870;

    // 0x180943797: xor r9, rdi
    r9 = v3932;

    // 0x18094379e: mov rsi, r9
    rsi = v3943;

    // 0x1809437ad: mov r10, r9
    r10 = v3943;

    // 0x1809437c7: mov rsi, rcx
    rsi = v3991;

    // 0x1809437d1: xor r10, r9
    r10 = v3943;

    // 0x18094381e: mov r8, qword ptr [rbp - 0x68]
    r8 = v2813;

    // 0x180943839: mov rax, r11
    rax = v3870;

    // 0x180943843: xor rax, r9
    rax = v4132;

    // 0x18094384a: mov rsi, rax
    rsi = v4154;

    // 0x180943852: mov r13, rax
    r13 = v4154;

    // 0x180943889: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4068;

    // 0x180943894: sub rdi, r10
    rdi = v4243;

    // 0x180943897: add rcx, r10
    rcx = v4253;

    // 0x18094389a: mov r13, rcx
    r13 = v4273;

    // 0x18094389d: imul rdi, qword ptr [rbp - 0x38]
    rdi = v4265;

    // 0x1809438ac: mov r9, r11
    r9 = v3870;

    // 0x1809438af: xor r9, r10
    r9 = v4287;

    // 0x1809438b6: mov rsi, r9
    rsi = v4298;

    // 0x1809438be: mov r11, r9
    r11 = v4298;

    // 0x1809438df: mov rsi, r14
    rsi = v3549;

    // 0x1809438e2: xor rsi, r12
    rsi = t59;

    // 0x1809438e5: imul rsi, r12
    rsi = t60;

    // 0x1809438e9: mov rdi, rsi
    rdi = v4370;

    // 0x1809438ee: shr rdi, cl
    rdi = t61;

    // 0x1809438f1: mov r9, rsi
    r9 = v4370;

    // 0x1809438f6: shr r9, cl
    r9 = t62;

    // 0x1809438f9: mov ecx, edi
    rcx = t63;

    // 0x1809438fb: shr r9, cl
    r9 = t64;

    // 0x180943916: mov r13, r14
    r13 = v3549;

    // 0x180943919: xor r13, r15
    r13 = t65;

    // 0x18094391c: imul r13, r15
    r13 = t66;

    // 0x180943920: mov r10, r13
    r10 = v4439;

    // 0x180943925: shr r10, cl
    r10 = t67;

    // 0x180943928: mov rdi, r13
    rdi = v4439;

    // 0x18094392d: shr rdi, cl
    rdi = t68;

    // 0x180943930: mov ecx, r10d
    rcx = t69;

    // 0x180943933: shr rdi, cl
    rdi = t70;

    // 0x180943936: xor r9, rsi
    r9 = t71;

    // 0x180943939: imul r9, r12
    r9 = t72;

    // 0x18094393d: xor rdi, r13
    rdi = t73;

    // 0x18094394a: mov r12, r14
    r12 = v3549;

    // 0x18094394d: xor r12, r10
    r12 = t74;

    // 0x180943950: imul r12, r10
    r12 = t75;

    // 0x180943954: mov rsi, r12
    rsi = v4504;

    // 0x180943959: shr rsi, cl
    rsi = t76;

    // 0x18094395c: imul rdi, r15
    rdi = t77;

    // 0x180943960: xor r9, rdi
    r9 = t78;

    // 0x180943963: mov r15, r12
    r15 = v4504;

    // 0x180943968: shr r15, cl
    r15 = t79;

    // 0x18094396b: mov ecx, esi
    rcx = t80;

    // 0x18094396d: shr r15, cl
    r15 = t81;

    // 0x18094397a: xor rcx, r9
    rcx = t82;

    // 0x18094397d: xor r15, r12
    r15 = t83;

    // 0x180943980: imul r15, r10
    r15 = t84;

    // 0x180943984: xor r15, rdi
    r15 = t85;

    // 0x180943991: xor rsi, r15
    rsi = t86;

    // 0x1809439a4: or rsi, rcx
    rsi = t87;

    // 0x1809439ae: sete r10b
    r10 = t88;

    // 0x1809439bc: xor r14, r15
    r14 = t89;

    // 0x1809439bf: imul r14, r15
    r14 = t90;

    // 0x1809439c3: mov rsi, r14
    rsi = v4633;

    // 0x1809439c8: shr rsi, cl
    rsi = t91;

    // 0x1809439cb: mov rdx, r14
    rdx = v4633;

    // 0x1809439d0: shr rdx, cl
    rdx = t92;

    // 0x1809439d3: mov ecx, esi
    rcx = t93;

    // 0x1809439d5: shr rdx, cl
    rdx = t94;

    // 0x1809439d8: xor rdx, r14
    rdx = t95;

    // 0x1809439db: imul rdx, r15
    rdx = t96;

    // 0x1809439df: xor rdx, rdi
    rdx = t97;

    // 0x1809439ec: xor rcx, rdx
    rcx = t98;

    // 0x1809439fb: sete cl
    rcx = t99;

    // 0x1809439fe: and ecx, r10d
    rcx = t100;

    // 0x180943a01: or ecx, eax
    rcx = t100;

    // 0x180943a07: imul r9, rcx
    r9 = t101;

    // 0x180943a0b: mov rax, qword ptr [rbp - 0x38]
    rax = v2845;

    // 0x180943a0f: mov r12, qword ptr [rbp - 0x18]
    r12 = v2817;

    // 0x180943a20: sub rcx, r9
    rcx = t102;

    // 0x180943a2a: imul rcx, rax
    rcx = v4754;

    // 0x180943a2e: add rcx, r9
    rcx = t103;

    // 0x180943a31: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3375;

    // 0x180943a35: sub rdx, rcx
    rdx = t104;

    // 0x180943a42: add r13, rdx
    r13 = t105;

    // 0x180943a45: imul r13, qword ptr [rbp - 0x70]
    r13 = t106;

    // 0x180943a78: add r13, rcx
    r13 = t107;

    // 0x180943a85: mov r15, qword ptr [rbp - 0x20]
    r15 = v3603;

    // 0x180943a89: mov rdi, r15
    rdi = v4872;

    // 0x180943a8c: xor rdi, rax
    rdi = v4870;

    // 0x180943a9c: mov rsi, rdi
    rsi = v4883;

    // 0x180943aad: mov r8, rdi
    r8 = v4883;

    // 0x180943acb: mov r9, r15
    r9 = v4872;

    // 0x180943ace: xor r9, rax
    r9 = v4963;

    // 0x180943ad5: mov rsi, r9
    rsi = v4974;

    // 0x180943add: mov rdi, r9
    rdi = v4974;

    // 0x180943b08: sub rcx, r13
    rcx = t108;

    // 0x180943b16: imul rcx, rax
    rcx = v5038;

    // 0x180943b40: mov r11, rsi
    r11 = v5129;

    // 0x180943b54: mov r8, r15
    r8 = v4872;

    // 0x180943b57: xor r8, rax
    r8 = v5144;

    // 0x180943b5e: mov rsi, r8
    rsi = v5155;

    // 0x180943b66: mov r9, r8
    r9 = v5155;

    // 0x180943b96: sete r14b
    r14 = t109;

    // 0x180943ba8: mov r8, r15
    r8 = v4872;

    // 0x180943bab: xor r8, rax
    r8 = v5244;

    // 0x180943bb2: mov rsi, r8
    rsi = v5255;

    // 0x180943bba: mov r9, r8
    r9 = v5255;

    // 0x180943c0c: mov r9, r15
    r9 = v4872;

    // 0x180943c0f: xor r9, rax
    r9 = v5372;

    // 0x180943c16: mov rsi, r9
    rsi = v5383;

    // 0x180943c1e: mov rdx, r9
    rdx = v5383;

    // 0x180943c3c: mov rax, rdx
    rax = v5429;

    // 0x180943c3f: sub rax, r13
    rax = t110;

    // 0x180943c42: mov r15, qword ptr [rbp - 0x48]
    r15 = v5070;

    // 0x180943c46: sub rax, r15
    rax = t111;

    // 0x180943c53: add rcx, rax
    rcx = t112;

    // 0x180943c98: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3484;

    // 0x180943c9f: mov rax, r10
    rax = v5547;

    // 0x180943ca2: xor rax, r9
    rax = t113;

    // 0x180943ca5: imul rax, r9
    rax = t114;

    // 0x180943cb4: mov rsi, rax
    rsi = v5558;

    // 0x180943cba: shr rsi, cl
    rsi = t115;

    // 0x180943ccc: mov rdi, rax
    rdi = v5558;

    // 0x180943cd2: shr rdi, cl
    rdi = t116;

    // 0x180943cd5: mov ecx, esi
    rcx = t117;

    // 0x180943cd7: shr rdi, cl
    rdi = t118;

    // 0x180943cda: xor rdi, rax
    rdi = t119;

    // 0x180943cdd: imul rdi, r9
    rdi = t120;

    // 0x180943ceb: mov r9, r10
    r9 = v5547;

    // 0x180943cee: xor r9, rax
    r9 = t121;

    // 0x180943cf1: imul r9, rax
    r9 = t122;

    // 0x180943cf5: mov rsi, r9
    rsi = v5654;

    // 0x180943cfb: shr rsi, cl
    rsi = t123;

    // 0x180943cfe: mov r11, r9
    r11 = v5654;

    // 0x180943d04: shr r11, cl
    r11 = t124;

    // 0x180943d07: mov ecx, esi
    rcx = t125;

    // 0x180943d09: shr r11, cl
    r11 = t126;

    // 0x180943d0c: xor r11, r9
    r11 = t127;

    // 0x180943d0f: imul r11, rax
    r11 = t128;

    // 0x180943d13: xor r11, rdi
    r11 = t129;

    // 0x180943d20: mov r9, r10
    r9 = v5547;

    // 0x180943d23: xor r9, rax
    r9 = t130;

    // 0x180943d26: imul r9, rax
    r9 = t131;

    // 0x180943d2a: mov rsi, r9
    rsi = v5719;

    // 0x180943d30: shr rsi, cl
    rsi = t132;

    // 0x180943d3d: xor rbx, r11
    rbx = t133;

    // 0x180943d40: mov r11, r9
    r11 = v5719;

    // 0x180943d46: shr r11, cl
    r11 = t134;

    // 0x180943d49: mov ecx, esi
    rcx = t135;

    // 0x180943d4b: shr r11, cl
    r11 = t136;

    // 0x180943d4e: xor r11, r9
    r11 = t137;

    // 0x180943d51: imul r11, rax
    r11 = t138;

    // 0x180943d55: xor r11, rdi
    r11 = t139;

    // 0x180943d62: xor rax, r11
    rax = t140;

    // 0x180943d74: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5497;

    // 0x180943d78: lea r13, [r15 + rdx]
    r13 = v5457;

    // 0x180943d7c: add r13, qword ptr [rbp - 0x50]
    r13 = t141;

    // 0x180943d8a: sub r9, r13
    r9 = t142;

    // 0x180943d8d: imul r9, rcx
    r9 = v5839;

    // 0x180943d91: or rax, rbx
    rax = t143;

    // 0x180943d94: sete al
    rax = t144;

    // 0x180943da1: mov rbx, r10
    rbx = v5547;

    // 0x180943da4: xor rbx, r11
    rbx = t145;

    // 0x180943da7: imul rbx, r11
    rbx = t146;

    // 0x180943dab: mov rsi, rbx
    rsi = v5871;

    // 0x180943db1: shr rsi, cl
    rsi = t147;

    // 0x180943db4: mov r15, rbx
    r15 = v5871;

    // 0x180943dba: shr r15, cl
    r15 = t148;

    // 0x180943dbd: mov ecx, esi
    rcx = t149;

    // 0x180943dbf: shr r15, cl
    r15 = t150;

    // 0x180943dc2: xor r15, rbx
    r15 = t151;

    // 0x180943dc5: imul r15, r11
    r15 = t152;

    // 0x180943dc9: and r14b, al
    r14 = t153;

    // 0x180943dcc: xor r15, rdi
    r15 = t154;

    // 0x180943de8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4333;

    // 0x180943df0: sete dl
    rdx = t155;

    // 0x180943dfd: mov r11, r10
    r11 = v5547;

    // 0x180943e00: xor r11, rax
    r11 = t156;

    // 0x180943e03: imul r11, rax
    r11 = t157;

    // 0x180943e07: mov rsi, r11
    rsi = v5968;

    // 0x180943e0d: shr rsi, cl
    rsi = t158;

    // 0x180943e10: mov r8, r11
    r8 = v5968;

    // 0x180943e16: shr r8, cl
    r8 = t159;

    // 0x180943e19: mov ecx, esi
    rcx = t160;

    // 0x180943e1b: shr r8, cl
    r8 = t161;

    // 0x180943e1e: movzx ecx, r14b
    rcx = t162;

    // 0x180943e22: and edx, ecx
    rdx = t163;

    // 0x180943e24: xor r8, r11
    r8 = t164;

    // 0x180943e27: imul r8, rax
    r8 = t165;

    // 0x180943e2b: xor r8, rdi
    r8 = t166;

    // 0x180943e35: mov rax, r8
    rax = v6027;

    // 0x180943e38: sub rax, qword ptr [rbp - 0x50]
    rax = t167;

    // 0x180943e3c: sub rax, qword ptr [rbp - 0x48]
    rax = t168;

    // 0x180943e40: sub rax, qword ptr [rbp - 0x40]
    rax = v6055;

    // 0x180943e44: sub rax, r9
    rax = t169;

    // 0x180943e51: add rcx, rax
    rcx = t170;

    // 0x180943e54: add r13, qword ptr [rbp - 0xb8]
    r13 = t171;

    // 0x180943e5b: add r13, r9
    r13 = t172;

    // 0x180943e68: add rax, r13
    rax = t173;

    // 0x180943e6b: imul rcx, rdx
    rcx = t174;

    // 0x180943e6f: add rax, rcx
    rax = t175;

    // 0x180943e80: mov rax, qword ptr [rbp - 0x118]
    rax = v3445;

    // 0x180943e87: imul rcx, rax
    rcx = t176;

    // 0x180943e8b: imul rcx, rdx
    rcx = t177;

    // 0x180943e8f: mov rdi, rdx
    rdi = v6009;

    // 0x180943e92: add rcx, rax
    rcx = t178;

    // 0x180943e99: mov r9b, byte ptr [rbp - 1]
    r9 = t179;

    // 0x180943e9d: not r9b
    r9 = t180;

    // 0x180943ea0: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3471;

    // 0x180943ea7: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3590;

    // 0x180943eae: sub rcx, rsi
    rcx = v6175;

    // 0x180943eb1: mov rax, qword ptr [rbp - 0x28]
    rax = v3458;

    // 0x180943eb5: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3577;

    // 0x180943ebc: sbb rax, rdx
    rax = v6187;

    // 0x180943ebf: mov r8b, byte ptr [rbp - 2]
    r8 = t181;

    // 0x180943ec3: or r8b, r9b
    r8 = t182;

    // 0x180943ece: or r8, rdi
    r8 = v6150;

    // 0x180943ed9: add r8, rsi
    r8 = v6177;

    // 0x180943ef1: imul rcx, r10
    rcx = t183;

    // 0x180943ef5: mov r15, rdi
    r15 = v6150;

    // 0x180943ef8: imul rcx, rdi
    rcx = t184;

    // 0x180943efc: add rcx, r10
    rcx = t185;

    // 0x180943f0d: mov rax, qword ptr [rbp - 0x78]
    rax = v3497;

    // 0x180943f11: imul rcx, rax
    rcx = t186;

    // 0x180943f15: imul rcx, rdi
    rcx = t187;

    // 0x180943f19: add rcx, rax
    rcx = t188;

    // 0x180943f20: mov rax, qword ptr [rbp - 0x130]
    rax = v3510;

    // 0x180943f27: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3870;

    // 0x180943f2e: sub rax, rcx
    rax = v6332;

    // 0x180943f31: mov r12, qword ptr [rbp - 0x68]
    r12 = v4762;

    // 0x180943f39: or r12, qword ptr [rbp - 0x60]
    r12 = v6346;

    // 0x180943f3d: or r12, qword ptr [rbp - 0x70]
    r12 = t189;

    // 0x180943f41: mov r13, qword ptr [rbp - 0x20]
    r13 = v5479;

    // 0x180943f45: or r13, rdi
    r13 = v6150;

    // 0x180943f48: or r13, r12
    r13 = t190;

    // 0x180943f4b: imul r13, rax
    r13 = t191;

    // 0x180943f4f: add r13, rcx
    r13 = v6383;

    // 0x180943f5c: mov rax, qword ptr [rbp - 0x80]
    rax = v3523;

    // 0x180943f60: imul rcx, rax
    rcx = t192;

    // 0x180943f64: imul rcx, rdi
    rcx = t193;

    // 0x180943f68: add rcx, rax
    rcx = t194;

    // 0x180943f79: mov rax, qword ptr [rbp - 0x88]
    rax = v3536;

    // 0x180943f84: imul rcx, rdi
    rcx = t195;

    // 0x180943f88: add rcx, rax
    rcx = t196;

    // 0x180943fbb: mov rcx, rbx
    rcx = v5953;

    // 0x180943fc6: mov rdi, rbx
    rdi = v5953;

    // 0x180943ffe: mov rsi, rbx
    rsi = v5953;

    // 0x18094406f: add r11, qword ptr [rbp - 0x180]
    r11 = t197;

    // 0x180944076: mov rcx, r12
    rcx = v6360;

    // 0x180944079: or rcx, r15
    rcx = t198;

    // 0x18094407c: or rcx, qword ptr [rbp - 0x20]
    rcx = v6818;

    // 0x180944080: or rcx, qword ptr [rbp - 0x30]
    rcx = t199;

    // 0x180944084: imul r11, rcx
    r11 = t200;

    // 0x180944088: add r11, rax
    r11 = t201;

    // 0x18094408b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2845;

    // 0x18094409c: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3655;

    // 0x1809440b0: or rax, rsi
    rax = v6871;

    // 0x1809440b3: mov r9, rax
    r9 = v6884;

    // 0x1809440b6: sub r9, r10
    r9 = v6891;

    // 0x1809440b9: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3551;

    // 0x1809440c0: mov r8, rsi
    r8 = v6901;

    // 0x1809440c3: sbb r8, rsi
    r8 = v6903;

    // 0x1809440ca: imul r9, rdx
    r9 = v6893;

    // 0x1809440ce: mov rbx, r9
    rbx = v6917;

    // 0x1809440d1: add rbx, r10
    rbx = v6921;

    // 0x1809440d4: mov r14, r8
    r14 = v6913;

    // 0x1809440da: mov rdi, rsi
    rdi = v6901;

    // 0x1809440fc: add rcx, rdx
    rcx = v6952;

    // 0x180944102: sub rax, r10
    rax = v6951;

    // 0x180944105: sbb rcx, rdi
    rcx = v6968;

    // 0x18094410a: mov rdx, r9
    rdx = v6917;

    // 0x180944116: sbb rcx, r8
    rcx = v6984;

    // 0x180944119: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3394;

    // 0x18094411d: imul rcx, rdi
    rcx = t202;

    // 0x180944121: imul rax, rdi
    rax = t203;

    // 0x180944125: add rbx, rax
    rbx = t204;

    // 0x180944128: adc r14, rcx
    r14 = t205;

    // 0x18094414a: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v5129;

    // 0x180944162: or edi, r15d
    rdi = t206;

    // 0x180944165: sub rdx, rax
    rdx = t207;

    // 0x180944168: sbb rsi, rcx
    rsi = t208;

    // 0x18094416b: imul rsi, rdi
    rsi = t209;

    // 0x18094416f: mov rax, rdx
    rax = v7130;

    // 0x180944172: mul rdi
    rax = t210;
    rdx = t211;

    // 0x180944175: or rdx, rsi
    rdx = t212;

    // 0x180944178: add rax, rbx
    rax = t213;

    // 0x18094417b: adc rdx, r14
    rdx = t214;

    // 0x18094418c: mov rdi, qword ptr [rbp - 0x188]
    rdi = v3564;

    // 0x180944193: imul r8, rdi
    r8 = t215;

    // 0x180944197: mov r14, qword ptr [rbp - 0x20]
    r14 = v5479;

    // 0x18094419b: or r12, r14
    r12 = v6360;

    // 0x1809441a0: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4689;

    // 0x1809441a7: or r9, qword ptr [rbp - 0x120]
    r9 = t216;

    // 0x1809441ae: setne cl
    rcx = t217;

    // 0x1809441b1: mov r10, qword ptr [rbp - 0x158]
    r10 = v4216;

    // 0x1809441c9: mov r10, qword ptr [rbp - 0xb0]
    r10 = v2673;

    // 0x1809441d0: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6119;

    // 0x1809441d7: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6152;

    // 0x1809441df: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6251;

    // 0x1809441ea: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6232;

    // 0x1809441f5: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6282;

    // 0x180944200: mov rbx, qword ptr [rbp - 0x78]
    rbx = v6313;

    // 0x180944212: mov rbx, qword ptr [rbp - 0x80]
    rbx = v6407;

    // 0x18094421d: mov rbx, qword ptr [rbp - 0x88]
    rbx = v6438;

    // 0x180944244: and ecx, r9d
    rcx = t218;

    // 0x180944247: or rcx, r12
    rcx = t219;

    // 0x18094424a: imul rcx, rdi
    rcx = t220;

    // 0x180944258: imul rax, rcx
    rax = t221;

    // 0x18094425c: add rax, r8
    rax = t222;

    // 0x180944269: imul rdx, rdi
    rdx = t223;

    // 0x18094426d: imul rcx, rsi
    rcx = t224;

    // 0x180944271: add rcx, rdx
    rcx = t225;

    // 0x180944274: imul rcx, r15
    rcx = t226;

    // 0x180944278: add rcx, rax
    rcx = t227;

    // 0x18094429d: mov r8, qword ptr [rbp - 0x30]
    r8 = v4719;

    // 0x1809442a1: imul rdx, r8
    rdx = t228;

    // 0x1809442af: add rcx, rdx
    rcx = t229;

    // 0x1809442b2: mov r9, qword ptr [rbp - 0x68]
    r9 = v4762;

    // 0x1809442b6: imul rcx, r9
    rcx = v7486;

    // 0x1809442be: sub rdx, rcx
    rdx = t230;

    // 0x1809442cb: add rcx, rdx
    rcx = t231;

    // 0x1809442ce: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3394;

    // 0x1809442d2: imul rcx, rdi
    rcx = t232;

    // 0x1809442d6: mov rsi, rcx
    rsi = v7531;

    // 0x1809442dd: or rdi, r9
    rdi = t233;

    // 0x1809442e0: imul rax, r8
    rax = t234;

    // 0x1809442e4: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3685;

    // 0x1809442eb: sub rcx, rax
    rcx = t235;

    // 0x1809442ff: add r10, rcx
    r10 = t236;

    // 0x180944302: mov r13, qword ptr [rbp - 0x38]
    r13 = v6871;

    // 0x180944306: add r13, r10
    r13 = t237;

    // 0x180944309: imul r13, rdi
    r13 = t238;

    // 0x18094430d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3847;

    // 0x180944314: add rcx, qword ptr [rbp - 0xa8]
    rcx = v7604;

    // 0x18094431b: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5057;

    // 0x18094431f: imul rcx, rbx
    rcx = v7606;

    // 0x18094432a: mov r15, qword ptr [rbp - 0x190]
    r15 = v3719;

    // 0x180944331: add r15, rcx
    r15 = t239;

    // 0x180944334: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5429;

    // 0x18094433b: sub rdi, r15
    rdi = t240;

    // 0x180944348: add r9, rdi
    r9 = t241;

    // 0x18094434b: mov r11, r14
    r11 = v7190;

    // 0x180944352: sub rdx, rsi
    rdx = t242;

    // 0x18094435f: add rdi, rdx
    rdi = t243;

    // 0x180944362: imul rdi, rbx
    rdi = v7677;

    // 0x180944366: sub rdx, rdi
    rdx = t244;

    // 0x180944373: add r8, rdx
    r8 = t245;

    // 0x180944376: imul r8, r14
    r8 = 0x0;

    // 0x18094437a: or r11, rbx
    r11 = v7614;

    // 0x18094437d: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3629;

    // 0x180944384: add r14, r10
    r14 = t246;

    // 0x180944387: sub r14, r13
    r14 = t247;

    // 0x18094438a: imul r14, r11
    r14 = v7728;

    // 0x18094438e: add r10, qword ptr [rbp - 0x198]
    r10 = v7582;

    // 0x180944395: sub r10, r13
    r10 = t248;

    // 0x180944398: sub r10, r14
    r10 = t249;

    // 0x18094439b: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5807;

    // 0x18094439f: imul r10, rbx
    r10 = v7756;

    // 0x1809443a3: mov r11, qword ptr [rbp - 0x98]
    r11 = v7561;

    // 0x1809443aa: sub r11, r13
    r11 = t250;

    // 0x1809443ad: mov r12, r13
    r12 = v7600;

    // 0x1809443b0: sub r11, r14
    r11 = t251;

    // 0x1809443b3: mov r13, r14
    r13 = v7736;

    // 0x1809443b6: sub r11, r10
    r11 = t252;

    // 0x1809443b9: mov r14, r11
    r14 = v7792;

    // 0x1809443c6: add r11, r14
    r11 = t253;

    // 0x1809443c9: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3352;

    // 0x1809443d0: add rax, r14
    rax = t254;

    // 0x1809443d3: add rax, r12
    rax = t255;

    // 0x1809443d6: add rax, r13
    rax = t256;

    // 0x1809443d9: add rax, r10
    rax = t257;

    // 0x1809443e6: add r10, rax
    r10 = t258;

    // 0x1809443e9: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v6276;

    // 0x1809443f0: imul r11, rsi
    r11 = t259;

    // 0x1809443f4: add r10, r11
    r10 = t260;

    // 0x1809443f7: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x180944406: mov rax, qword ptr [rbp - 0x170]
    rax = v4828;

    // 0x18094440d: or rax, rbx
    rax = v7764;

    // 0x180944410: mov r13, rbx
    r13 = v7764;

    // 0x180944413: mov r10, qword ptr [rbp - 0x148]
    r10 = v5225;

    // 0x18094441d: mov r11, qword ptr [rbp - 0x150]
    r11 = v5116;

    // 0x18094442b: or r11, r10
    r11 = v7905;

    // 0x18094442e: mov r10, qword ptr [rbp - 0x1b0]
    r10 = v3616;

    // 0x180944435: imul r11, r10
    r11 = v7919;

    // 0x180944439: mov rax, r10
    rax = v7919;

    // 0x18094444c: add r10, r11
    r10 = v7943;

    // 0x18094444f: imul r10, rsi
    r10 = t261;

    // 0x180944453: add r10, rax
    r10 = v7953;

    // 0x18094445e: mov r10, qword ptr [rbp - 0xf0]
    r10 = v6027;

    // 0x180944465: sub r10, r15
    r10 = t262;

    // 0x180944468: mov rax, qword ptr [rbp - 0xc8]
    rax = v3847;

    // 0x18094446f: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7616;

    // 0x180944476: sub rax, rcx
    rax = t263;

    // 0x180944479: sub rax, r9
    rax = v7990;

    // 0x18094447c: imul rax, rbx
    rax = v7998;

    // 0x180944480: sub r10, r9
    r10 = v7978;

    // 0x180944483: sub r10, rax
    r10 = t264;

    // 0x180944486: mov r15, rax
    r15 = v8006;

    // 0x180944493: add rax, r10
    rax = t265;

    // 0x180944496: mov r11, qword ptr [rbp - 0x1a0]
    r11 = v3369;

    // 0x18094449d: mov r10, r14
    r10 = v7812;

    // 0x1809444a3: mov rbx, qword ptr [rbp - 0x1a8]
    rbx = v3704;

    // 0x1809444aa: add rbx, r10
    rbx = t266;

    // 0x1809444ad: add rbx, rcx
    rbx = t267;

    // 0x1809444b0: add rbx, r9
    rbx = v8060;

    // 0x1809444b3: add rbx, r15
    rbx = t268;

    // 0x1809444b6: imul rax, rsi
    rax = t269;

    // 0x1809444ba: add rbx, rax
    rbx = t270;

    // 0x1809444c7: lea r9, [rax + rbx]
    r9 = t271;

    // 0x1809444cb: add r9, 0x20efa
    r9 = t272;

    // 0x180944505: imul rax, qword ptr [rbp - 0x30]
    rax = t273;

    // 0x18094450a: sub rdx, r8
    rdx = v7689;

    // 0x180944517: add r9, rdx
    r9 = t274;

    // 0x18094451a: imul r9, r13
    r9 = v8177;

    // 0x18094451e: sub rdx, r9
    rdx = t275;

    // 0x18094452b: add r10, rdx
    r10 = t276;

    // 0x18094452e: imul r10, rsi
    r10 = t277;

    // 0x180944532: add rax, r11
    rax = t278;

    // 0x180944535: add rax, qword ptr [rbp - 0x28]
    rax = t279;

    // 0x180944539: add rax, qword ptr [rbp - 0x58]
    rax = t280;

    // 0x18094453d: add rax, rdi
    rax = t281;

    // 0x180944540: add rax, r8
    rax = v8235;

    // 0x180944543: add rax, r9
    rax = t282;

    // 0x180944546: add rax, r10
    rax = t283;

    // 0x180944553: add rcx, rax
    rcx = t284;

    // 0x180944556: add rcx, qword ptr [rbp - 0x10]
    rcx = t285;

    // 0x180944561: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1803d288d: mov rbp, qword ptr [r12 + 0x1b8]
    rbp = v8131;

    // 0x1803d2895: movups xmm0, xmmword ptr [r12 + 0x198]
    zmm0 = t286;

    // 0x1803d289e: movups xmm1, xmmword ptr [r12 + 0x1a8]
    zmm1 = t287;

    // 0x1803d00f6: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = 0x1803d00fb;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t288;
    *(uint8_t*)0x7fff001fee4e = t289;
    *(uint8_t*)0x7fff001fee4d = t290;
    *(uint8_t*)0x7fff001fee4c = t291;
    *(uint8_t*)0x7fff001fee4b = t292;
    *(uint8_t*)0x7fff001fee4a = t293;
    *(uint8_t*)0x7fff001fee49 = t294;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t295;
    *(uint8_t*)0x7fff001fee7e = t296;
    *(uint8_t*)0x7fff001fee7d = t297;
    *(uint8_t*)0x7fff001fee7c = t298;
    *(uint8_t*)0x7fff001fee7b = t299;
    *(uint8_t*)0x7fff001fee7a = t300;
    *(uint8_t*)0x7fff001fee79 = t301;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t302;
    *(uint8_t*)0x7fff001fee26 = t303;
    *(uint8_t*)0x7fff001fee25 = t304;
    *(uint8_t*)0x7fff001fee24 = t305;
    *(uint8_t*)0x7fff001fee23 = t306;
    *(uint8_t*)0x7fff001fee22 = t307;
    *(uint8_t*)0x7fff001fee21 = t308;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t309;
    *(uint8_t*)0x7fff001feebe = t310;
    *(uint8_t*)0x7fff001feebd = t311;
    *(uint8_t*)0x7fff001feebc = t312;
    *(uint8_t*)0x7fff001feebb = t313;
    *(uint8_t*)0x7fff001feeba = t314;
    *(uint8_t*)0x7fff001feeb9 = t315;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t316;
    *(uint8_t*)0x7fff001feec6 = t317;
    *(uint8_t*)0x7fff001feec5 = t318;
    *(uint8_t*)0x7fff001feec4 = t319;
    *(uint8_t*)0x7fff001feec3 = t320;
    *(uint8_t*)0x7fff001feec2 = t321;
    *(uint8_t*)0x7fff001feec1 = t322;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t323;
    *(uint8_t*)0x7fff001feee6 = t324;
    *(uint8_t*)0x7fff001feee5 = t325;
    *(uint8_t*)0x7fff001feee4 = t326;
    *(uint8_t*)0x7fff001feee3 = t327;
    *(uint8_t*)0x7fff001feee2 = t328;
    *(uint8_t*)0x7fff001feee1 = t329;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t330;
    *(uint8_t*)0x7fff001feefe = t331;
    *(uint8_t*)0x7fff001feefd = t332;
    *(uint8_t*)0x7fff001feefc = t333;
    *(uint8_t*)0x7fff001feefb = t334;
    *(uint8_t*)0x7fff001feefa = t335;
    *(uint8_t*)0x7fff001feef9 = t336;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t337;
    *(uint8_t*)0x7fff001fef0e = t338;
    *(uint8_t*)0x7fff001fef0d = t339;
    *(uint8_t*)0x7fff001fef0c = t340;
    *(uint8_t*)0x7fff001fef0b = t341;
    *(uint8_t*)0x7fff001fef0a = t342;
    *(uint8_t*)0x7fff001fef09 = t343;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t344;
    *(uint8_t*)0x7fff001fef36 = t345;
    *(uint8_t*)0x7fff001fef35 = t346;
    *(uint8_t*)0x7fff001fef34 = t347;
    *(uint8_t*)0x7fff001fef33 = t348;
    *(uint8_t*)0x7fff001fef32 = t349;
    *(uint8_t*)0x7fff001fef31 = t350;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t351;
    *(uint8_t*)0x7fff001fef66 = t352;
    *(uint8_t*)0x7fff001fef65 = t353;
    *(uint8_t*)0x7fff001fef64 = t354;
    *(uint8_t*)0x7fff001fef63 = t355;
    *(uint8_t*)0x7fff001fef62 = t356;
    *(uint8_t*)0x7fff001fef61 = t357;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t358;
    *(uint8_t*)0x7fff001fef7e = t359;
    *(uint8_t*)0x7fff001fef7d = t360;
    *(uint8_t*)0x7fff001fef7c = t361;
    *(uint8_t*)0x7fff001fef7b = t362;
    *(uint8_t*)0x7fff001fef7a = t363;
    *(uint8_t*)0x7fff001fef79 = t364;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t365;
    *(uint8_t*)0x7fff001fefbe = t366;
    *(uint8_t*)0x7fff001fefbd = t367;
    *(uint8_t*)0x7fff001fefbc = t368;
    *(uint8_t*)0x7fff001fefbb = t369;
    *(uint8_t*)0x7fff001fefba = t370;
    *(uint8_t*)0x7fff001fefb9 = t371;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803d0105: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18169604e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181696059: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0x725c98723b8448aca358d83d111fd543;

    // 0x18169606f: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x1809433b3: push rbp
    *(uint8_t*)0x7fff001fee37 = t365;
    *(uint8_t*)0x7fff001fee36 = t366;
    *(uint8_t*)0x7fff001fee35 = t367;
    *(uint8_t*)0x7fff001fee34 = t368;
    *(uint8_t*)0x7fff001fee33 = t369;
    *(uint8_t*)0x7fff001fee32 = t370;
    *(uint8_t*)0x7fff001fee31 = t371;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1809433ef: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xcd3eef7540915d10;

    // 0x1809433fc: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v2813;

    // 0x180943403: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2860;

    // 0x18094341e: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2845;

    // 0x18094343c: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2817;

    // 0x180943462: mov ecx, esi
    *(bytes<0>*)<sym> = t372;

    // 0x180943491: mov ecx, esi
    *(bytes<0>*)<sym> = t373;

    // 0x1809434d5: mov ecx, esi
    *(bytes<0>*)<sym> = t374;

    // 0x180943508: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t375;
    *(uint8_t*)0x7fff001fecb6 = t376;
    *(uint8_t*)0x7fff001fecb5 = t377;
    *(uint8_t*)0x7fff001fecb4 = t378;
    *(uint8_t*)0x7fff001fecb3 = t379;
    *(uint8_t*)0x7fff001fecb2 = t380;
    *(uint8_t*)0x7fff001fecb1 = t381;
    *(uint64_t*)0x7fff001fecb0 = v2924;

    // 0x180943529: mov ecx, esi
    *(bytes<0>*)<sym> = t382;

    // 0x180943544: cmp r15, rcx
    *(bytes<0>*)<sym> = t383;

    // 0x180943571: mov ecx, esi
    *(bytes<0>*)<sym> = t384;

    // 0x18094357d: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x3f;
    *(uint8_t*)0x7fff001fed7e = 0x4;
    *(uint8_t*)0x7fff001fed7d = 0x20;
    *(uint8_t*)0x7fff001fed7c = 0x57;
    *(uint8_t*)0x7fff001fed7b = 0x6b;
    *(uint8_t*)0x7fff001fed7a = 0x8b;
    *(uint8_t*)0x7fff001fed79 = 0x64;
    *(uint64_t*)0x7fff001fed78 = v3352;

    // 0x18094358d: movzx ecx, r11b
    *(bytes<0>*)<sym> = t385;
    *(bytes<0>*)<sym> = t386;

    // 0x180943594: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t387;
    *(uint8_t*)0x7fff001fedd6 = t388;
    *(uint8_t*)0x7fff001fedd5 = t389;
    *(uint8_t*)0x7fff001fedd4 = t390;
    *(uint8_t*)0x7fff001fedd3 = t391;
    *(uint8_t*)0x7fff001fedd2 = t392;
    *(uint8_t*)0x7fff001fedd1 = t393;
    *(uint64_t*)0x7fff001fedd0 = v3375;

    // 0x180943598: and r9d, ecx
    *(bytes<0>*)<sym> = t394;

    // 0x18094359b: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t395;
    *(uint8_t*)0x7fff001fedc6 = t396;
    *(uint8_t*)0x7fff001fedc5 = t397;
    *(uint8_t*)0x7fff001fedc4 = t398;
    *(uint8_t*)0x7fff001fedc3 = t399;
    *(uint8_t*)0x7fff001fedc2 = t400;
    *(uint8_t*)0x7fff001fedc1 = t401;
    *(uint64_t*)0x7fff001fedc0 = v3394;

    // 0x1809435a8: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x7f;
    *(uint8_t*)0x7fff001fec92 = 0xff;
    *(uint8_t*)0x7fff001fec91 = 0xb6;
    *(uint64_t*)0x7fff001fec90 = v3369;

    // 0x1809435c1: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t402;
    *(uint8_t*)0x7fff001fed1e = t403;
    *(uint8_t*)0x7fff001fed1d = t404;
    *(uint8_t*)0x7fff001fed1c = t405;
    *(uint8_t*)0x7fff001fed1b = t406;
    *(uint8_t*)0x7fff001fed1a = t407;
    *(uint8_t*)0x7fff001fed19 = t408;
    *(uint64_t*)0x7fff001fed18 = v3445;

    // 0x1809435d0: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3458;

    // 0x1809435dc: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3471;

    // 0x1809435eb: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t409;
    *(uint8_t*)0x7fff001fed56 = t410;
    *(uint8_t*)0x7fff001fed55 = t411;
    *(uint8_t*)0x7fff001fed54 = t412;
    *(uint8_t*)0x7fff001fed53 = t413;
    *(uint8_t*)0x7fff001fed52 = t414;
    *(uint8_t*)0x7fff001fed51 = t415;
    *(uint64_t*)0x7fff001fed50 = v3484;

    // 0x1809435fa: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t416;
    *(uint8_t*)0x7fff001fedbe = t417;
    *(uint8_t*)0x7fff001fedbd = t418;
    *(uint8_t*)0x7fff001fedbc = t419;
    *(uint8_t*)0x7fff001fedbb = t420;
    *(uint8_t*)0x7fff001fedba = t421;
    *(uint8_t*)0x7fff001fedb9 = t422;
    *(uint64_t*)0x7fff001fedb8 = v3497;

    // 0x180943606: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t423;
    *(uint8_t*)0x7fff001fed06 = t424;
    *(uint8_t*)0x7fff001fed05 = t425;
    *(uint8_t*)0x7fff001fed04 = t426;
    *(uint8_t*)0x7fff001fed03 = t427;
    *(uint8_t*)0x7fff001fed02 = t428;
    *(uint8_t*)0x7fff001fed01 = t429;
    *(uint64_t*)0x7fff001fed00 = v3510;

    // 0x180943615: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t430;
    *(uint8_t*)0x7fff001fedb6 = t431;
    *(uint8_t*)0x7fff001fedb5 = t432;
    *(uint8_t*)0x7fff001fedb4 = t433;
    *(uint8_t*)0x7fff001fedb3 = t434;
    *(uint8_t*)0x7fff001fedb2 = t435;
    *(uint8_t*)0x7fff001fedb1 = t436;
    *(uint64_t*)0x7fff001fedb0 = v3523;

    // 0x180943621: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3536;

    // 0x180943638: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3551;

    // 0x180943647: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t437;
    *(uint8_t*)0x7fff001fecae = t438;
    *(uint8_t*)0x7fff001fecad = t439;
    *(uint8_t*)0x7fff001fecac = t440;
    *(uint8_t*)0x7fff001fecab = t441;
    *(uint8_t*)0x7fff001fecaa = t442;
    *(uint8_t*)0x7fff001feca9 = t443;
    *(uint64_t*)0x7fff001feca8 = v3564;

    // 0x180943656: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3577;

    // 0x180943665: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3590;

    // 0x180943674: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3603;

    // 0x180943680: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x72;
    *(uint8_t*)0x7fff001fec86 = 0x5c;
    *(uint8_t*)0x7fff001fec85 = 0x98;
    *(uint8_t*)0x7fff001fec84 = 0x72;
    *(uint8_t*)0x7fff001fec83 = 0x3b;
    *(uint8_t*)0x7fff001fec82 = 0x84;
    *(uint8_t*)0x7fff001fec81 = 0x48;
    *(uint64_t*)0x7fff001fec80 = v3616;

    // 0x18094368f: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xa3;
    *(uint8_t*)0x7fff001fed76 = 0x58;
    *(uint8_t*)0x7fff001fed75 = 0xd8;
    *(uint8_t*)0x7fff001fed74 = 0x3d;
    *(uint8_t*)0x7fff001fed73 = 0x11;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xd5;
    *(uint64_t*)0x7fff001fed70 = v3629;

    // 0x18094369e: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3642;

    // 0x1809436ad: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3655;

    // 0x1809436bc: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3668;

    // 0x1809436d4: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v3685;

    // 0x1809436df: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t444;
    *(uint8_t*)0x7fff001fec8e = t445;
    *(uint8_t*)0x7fff001fec8d = t446;
    *(uint8_t*)0x7fff001fec8c = t447;
    *(uint8_t*)0x7fff001fec8b = t448;
    *(uint8_t*)0x7fff001fec8a = t449;
    *(uint8_t*)0x7fff001fec89 = t450;
    *(uint64_t*)0x7fff001fec88 = v3704;

    // 0x1809436e9: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t451;
    *(uint8_t*)0x7fff001feca6 = t452;
    *(uint8_t*)0x7fff001feca5 = t453;
    *(uint8_t*)0x7fff001feca4 = t454;
    *(uint8_t*)0x7fff001feca3 = t455;
    *(uint8_t*)0x7fff001feca2 = t456;
    *(uint8_t*)0x7fff001feca1 = t457;
    *(uint64_t*)0x7fff001feca0 = v3719;

    // 0x1809436f0: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x18094374d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t458;
    *(uint8_t*)0x7fff001feda6 = t459;
    *(uint8_t*)0x7fff001feda5 = t460;
    *(uint8_t*)0x7fff001feda4 = t461;
    *(uint8_t*)0x7fff001feda3 = t462;
    *(uint8_t*)0x7fff001feda2 = t463;
    *(uint8_t*)0x7fff001feda1 = t464;
    *(uint64_t*)0x7fff001feda0 = v3847;

    // 0x1809437ca: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x6b;
    *(uint8_t*)0x7fff001fecd6 = 0xca;
    *(uint8_t*)0x7fff001fecd5 = 0xf;
    *(uint8_t*)0x7fff001fecd4 = 0x7a;
    *(uint8_t*)0x7fff001fecd3 = 0x37;
    *(uint8_t*)0x7fff001fecd2 = 0xdb;
    *(uint8_t*)0x7fff001fecd1 = 0x29;
    *(uint64_t*)0x7fff001fecd0 = v3991;

    // 0x1809437e8: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0xd5;
    *(uint8_t*)0x7fff001fecce = 0x8a;
    *(uint8_t*)0x7fff001feccd = 0xee;
    *(uint8_t*)0x7fff001feccc = 0x13;
    *(uint8_t*)0x7fff001feccb = 0x7b;
    *(uint8_t*)0x7fff001fecca = 0xd8;
    *(uint8_t*)0x7fff001fecc9 = 0xd2;
    *(uint64_t*)0x7fff001fecc8 = v4031;

    // 0x1809437ef: add qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t458;
    *(uint8_t*)0x7fff001fed6e = t459;
    *(uint8_t*)0x7fff001fed6d = t460;
    *(uint8_t*)0x7fff001fed6c = t461;
    *(uint8_t*)0x7fff001fed6b = t462;
    *(uint8_t*)0x7fff001fed6a = t463;
    *(uint8_t*)0x7fff001fed69 = t464;
    *(uint64_t*)0x7fff001fed68 = v3847;

    // 0x180943803: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4068;

    // 0x18094383c: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3870;

    // 0x180943878: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x17;
    *(uint8_t*)0x7fff001fecde = 0x49;
    *(uint8_t*)0x7fff001fecdd = 0x3e;
    *(uint8_t*)0x7fff001fecdc = 0x15;
    *(uint8_t*)0x7fff001fecdb = 0x25;
    *(uint8_t*)0x7fff001fecda = 0x31;
    *(uint8_t*)0x7fff001fecd9 = 0xa4;
    *(uint64_t*)0x7fff001fecd8 = v4216;

    // 0x1809438ce: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v4333;

    // 0x1809438f9: mov ecx, edi
    *(bytes<0>*)<sym> = t465;

    // 0x180943905: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0xf3;
    *(uint8_t*)0x7fff001fecfe = 0xf5;
    *(uint8_t*)0x7fff001fecfd = 0x21;
    *(uint8_t*)0x7fff001fecfc = 0xb6;
    *(uint8_t*)0x7fff001fecfb = 0xc6;
    *(uint8_t*)0x7fff001fecfa = 0x3f;
    *(uint8_t*)0x7fff001fecf9 = 0x1;
    *(uint64_t*)0x7fff001fecf8 = v4410;

    // 0x180943930: mov ecx, r10d
    *(bytes<0>*)<sym> = t466;

    // 0x18094396b: mov ecx, esi
    *(bytes<0>*)<sym> = t467;

    // 0x1809439a7: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t468;
    *(uint8_t*)0x7fff001fed16 = t469;
    *(uint8_t*)0x7fff001fed15 = t470;
    *(uint8_t*)0x7fff001fed14 = t471;
    *(uint8_t*)0x7fff001fed13 = t472;
    *(uint8_t*)0x7fff001fed12 = t473;
    *(uint8_t*)0x7fff001fed11 = t474;
    *(uint64_t*)0x7fff001fed10 = v4604;

    // 0x1809439d3: mov ecx, esi
    *(bytes<0>*)<sym> = t475;

    // 0x1809439ef: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t476;
    *(uint8_t*)0x7fff001fed3e = t477;
    *(uint8_t*)0x7fff001fed3d = t478;
    *(uint8_t*)0x7fff001fed3c = t479;
    *(uint8_t*)0x7fff001fed3b = t480;
    *(uint8_t*)0x7fff001fed3a = t481;
    *(uint8_t*)0x7fff001fed39 = t482;
    *(uint64_t*)0x7fff001fed38 = v4689;

    // 0x1809439fe: and ecx, r10d
    *(bytes<0>*)<sym> = t483;

    // 0x180943a03: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t484;
    *(uint8_t*)0x7fff001fee06 = t485;
    *(uint8_t*)0x7fff001fee05 = t486;
    *(uint8_t*)0x7fff001fee04 = t487;
    *(uint8_t*)0x7fff001fee03 = t488;
    *(uint8_t*)0x7fff001fee02 = t489;
    *(uint8_t*)0x7fff001fee01 = t490;
    *(uint64_t*)0x7fff001fee00 = v4719;

    // 0x180943a26: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4762;

    // 0x180943a56: cmp r12, rax
    *(bytes<0>*)<sym> = 0x458ab8f92eb78859;

    // 0x180943a5c: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4828;

    // 0x180943a6f: cmp r12, rax
    *(bytes<0>*)<sym> = 0x458ab8f92eb7885a;

    // 0x180943af7: mov dword ptr [rbp - 0xa0], r10d
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x1;
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x180943b0b: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t491;
    *(uint8_t*)0x7fff001fede6 = t492;
    *(uint8_t*)0x7fff001fede5 = t493;
    *(uint8_t*)0x7fff001fede4 = t494;
    *(uint8_t*)0x7fff001fede3 = t495;
    *(uint8_t*)0x7fff001fede2 = t496;
    *(uint8_t*)0x7fff001fede1 = t497;
    *(uint64_t*)0x7fff001fede0 = v4862;

    // 0x180943b12: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5057;

    // 0x180943b1a: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t498;
    *(uint8_t*)0x7fff001fedee = t499;
    *(uint8_t*)0x7fff001feded = t500;
    *(uint8_t*)0x7fff001fedec = t501;
    *(uint8_t*)0x7fff001fedeb = t502;
    *(uint8_t*)0x7fff001fedea = t503;
    *(uint8_t*)0x7fff001fede9 = t504;
    *(uint64_t*)0x7fff001fede8 = v5070;

    // 0x180943b2f: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf8c6c55e1d40c0d4;

    // 0x180943b35: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5116;

    // 0x180943b43: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5129;

    // 0x180943b89: cmp r9, rax
    *(bytes<0>*)<sym> = 0x90e2536c97fcabae;

    // 0x180943b8f: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5225;

    // 0x180943b9a: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x180943be8: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa37d064a80ea7d99;

    // 0x180943bee: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5348;

    // 0x180943bfc: mov dword ptr [rbp - 0x9c], esi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x180943c35: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x73;
    *(uint8_t*)0x7fff001fed36 = 0x3f;
    *(uint8_t*)0x7fff001fed35 = 0xe0;
    *(uint8_t*)0x7fff001fed34 = 0x2d;
    *(uint8_t*)0x7fff001fed33 = 0xed;
    *(uint8_t*)0x7fff001fed32 = 0xe1;
    *(uint8_t*)0x7fff001fed31 = 0x47;
    *(uint64_t*)0x7fff001fed30 = v5429;

    // 0x180943c5d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5479;

    // 0x180943c65: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5497;

    // 0x180943c73: cmp r12, rax
    *(bytes<0>*)<sym> = 0x2b13359a157baf9f;

    // 0x180943c76: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180943c87: cmp r12, rax
    *(bytes<0>*)<sym> = 0x2b13359a157bafa0;

    // 0x180943cbd: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = 0x89;

    // 0x180943cd5: mov ecx, esi
    *(bytes<0>*)<sym> = t505;

    // 0x180943d07: mov ecx, esi
    *(bytes<0>*)<sym> = t506;

    // 0x180943d49: mov ecx, esi
    *(bytes<0>*)<sym> = t507;

    // 0x180943d68: mov dword ptr [rbp - 0x58], edx
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x180943d70: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5807;

    // 0x180943dbd: mov ecx, esi
    *(bytes<0>*)<sym> = t508;

    // 0x180943ddb: cmp r15, rax
    *(bytes<0>*)<sym> = t509;

    // 0x180943e19: mov ecx, esi
    *(bytes<0>*)<sym> = t510;

    // 0x180943e1e: movzx ecx, r14b
    *(bytes<0>*)<sym> = t511;
    *(bytes<0>*)<sym> = t512;

    // 0x180943e22: and edx, ecx
    *(bytes<0>*)<sym> = t513;

    // 0x180943e2e: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t514;
    *(uint8_t*)0x7fff001fed46 = t515;
    *(uint8_t*)0x7fff001fed45 = t516;
    *(uint8_t*)0x7fff001fed44 = t517;
    *(uint8_t*)0x7fff001fed43 = t518;
    *(uint8_t*)0x7fff001fed42 = t519;
    *(uint8_t*)0x7fff001fed41 = t520;
    *(uint64_t*)0x7fff001fed40 = v6027;

    // 0x180943e72: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t521;
    *(uint8_t*)0x7fff001fee26 = t522;
    *(uint8_t*)0x7fff001fee25 = t523;
    *(uint8_t*)0x7fff001fee24 = t524;
    *(uint8_t*)0x7fff001fee23 = t525;
    *(uint8_t*)0x7fff001fee22 = t526;
    *(uint8_t*)0x7fff001fee21 = t527;
    *(uint64_t*)0x7fff001fee20 = v6119;

    // 0x180943e95: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t528;
    *(uint8_t*)0x7fff001fede6 = t529;
    *(uint8_t*)0x7fff001fede5 = t530;
    *(uint8_t*)0x7fff001fede4 = t531;
    *(uint8_t*)0x7fff001fede3 = t532;
    *(uint8_t*)0x7fff001fede2 = t533;
    *(uint8_t*)0x7fff001fede1 = t534;
    *(uint64_t*)0x7fff001fede0 = v6152;

    // 0x180943edc: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6232;

    // 0x180943ee3: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6251;

    // 0x180943eff: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t535;
    *(uint8_t*)0x7fff001fedf6 = t536;
    *(uint8_t*)0x7fff001fedf5 = t537;
    *(uint8_t*)0x7fff001fedf4 = t538;
    *(uint8_t*)0x7fff001fedf3 = t539;
    *(uint8_t*)0x7fff001fedf2 = t540;
    *(uint8_t*)0x7fff001fedf1 = t541;
    *(uint64_t*)0x7fff001fedf0 = v6282;

    // 0x180943f1c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t542;
    *(uint8_t*)0x7fff001fedbe = t543;
    *(uint8_t*)0x7fff001fedbd = t544;
    *(uint8_t*)0x7fff001fedbc = t545;
    *(uint8_t*)0x7fff001fedbb = t546;
    *(uint8_t*)0x7fff001fedba = t547;
    *(uint8_t*)0x7fff001fedb9 = t548;
    *(uint64_t*)0x7fff001fedb8 = v6313;

    // 0x180943f6b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t549;
    *(uint8_t*)0x7fff001fedb6 = t550;
    *(uint8_t*)0x7fff001fedb5 = t551;
    *(uint8_t*)0x7fff001fedb4 = t552;
    *(uint8_t*)0x7fff001fedb3 = t553;
    *(uint8_t*)0x7fff001fedb2 = t554;
    *(uint8_t*)0x7fff001fedb1 = t555;
    *(uint64_t*)0x7fff001fedb0 = v6407;

    // 0x180943f8b: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t556;
    *(uint8_t*)0x7fff001fedae = t557;
    *(uint8_t*)0x7fff001fedad = t558;
    *(uint8_t*)0x7fff001fedac = t559;
    *(uint8_t*)0x7fff001fedab = t560;
    *(uint8_t*)0x7fff001fedaa = t561;
    *(uint8_t*)0x7fff001feda9 = t562;
    *(uint64_t*)0x7fff001feda8 = v6438;

    // 0x180943fd6: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180943fdd: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x1d5f5e;

    // 0x180944017: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180944026: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180944032: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x375820;

    // 0x1809440ac: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x11;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xd5;
    *(uint64_t*)0x7fff001fedf8 = v6871;

    // 0x18094415b: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t563;
    *(uint8_t*)0x7fff001fed66 = t564;
    *(uint8_t*)0x7fff001fed65 = t565;
    *(uint8_t*)0x7fff001fed64 = t566;
    *(uint8_t*)0x7fff001fed63 = t567;
    *(uint8_t*)0x7fff001fed62 = t568;
    *(uint8_t*)0x7fff001fed61 = t569;
    *(uint64_t*)0x7fff001fed60 = v6276;

    // 0x180944162: or edi, r15d
    *(bytes<0>*)<sym> = t570;

    // 0x1809441d4: mov qword ptr [r10], rbx
    *(uint8_t*)0x7fff001fee47 = t571;
    *(uint8_t*)0x7fff001fee46 = t572;
    *(uint8_t*)0x7fff001fee45 = t573;
    *(uint8_t*)0x7fff001fee44 = t574;
    *(uint8_t*)0x7fff001fee43 = t575;
    *(uint8_t*)0x7fff001fee42 = t576;
    *(uint8_t*)0x7fff001fee41 = t577;
    *(uint64_t*)0x7fff001fee40 = v7242;

    // 0x1809441db: mov qword ptr [r10 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t578;
    *(uint8_t*)0x7fff001fee4e = t579;
    *(uint8_t*)0x7fff001fee4d = t580;
    *(uint8_t*)0x7fff001fee4c = t581;
    *(uint8_t*)0x7fff001fee4b = t582;
    *(uint8_t*)0x7fff001fee4a = t583;
    *(uint8_t*)0x7fff001fee49 = t584;
    *(uint64_t*)0x7fff001fee48 = v7255;

    // 0x1809441e3: mov qword ptr [r10 + 0x98], rbx
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint64_t*)0x7fff001feed8 = v7268;

    // 0x1809441ee: mov qword ptr [r10 + 0x90], rbx
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v7281;

    // 0x1809441f9: mov qword ptr [r10 + 0xa0], rbx
    *(uint8_t*)0x7fff001feee7 = t585;
    *(uint8_t*)0x7fff001feee6 = t586;
    *(uint8_t*)0x7fff001feee5 = t587;
    *(uint8_t*)0x7fff001feee4 = t588;
    *(uint8_t*)0x7fff001feee3 = t589;
    *(uint8_t*)0x7fff001feee2 = t590;
    *(uint8_t*)0x7fff001feee1 = t591;
    *(uint64_t*)0x7fff001feee0 = v7294;

    // 0x180944204: mov qword ptr [r10 + 0xb8], rbx
    *(uint8_t*)0x7fff001feeff = t592;
    *(uint8_t*)0x7fff001feefe = t593;
    *(uint8_t*)0x7fff001feefd = t594;
    *(uint8_t*)0x7fff001feefc = t595;
    *(uint8_t*)0x7fff001feefb = t596;
    *(uint8_t*)0x7fff001feefa = t597;
    *(uint8_t*)0x7fff001feef9 = t598;
    *(uint64_t*)0x7fff001feef8 = v7307;

    // 0x18094420b: mov qword ptr [r10 + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = t599;
    *(uint8_t*)0x7fff001fef0e = t600;
    *(uint8_t*)0x7fff001fef0d = t601;
    *(uint8_t*)0x7fff001fef0c = t602;
    *(uint8_t*)0x7fff001fef0b = t603;
    *(uint8_t*)0x7fff001fef0a = t604;
    *(uint8_t*)0x7fff001fef09 = t605;
    *(uint64_t*)0x7fff001fef08 = v6387;

    // 0x180944216: mov qword ptr [r10 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t606;
    *(uint8_t*)0x7fff001fef36 = t607;
    *(uint8_t*)0x7fff001fef35 = t608;
    *(uint8_t*)0x7fff001fef34 = t609;
    *(uint8_t*)0x7fff001fef33 = t610;
    *(uint8_t*)0x7fff001fef32 = t611;
    *(uint8_t*)0x7fff001fef31 = t612;
    *(uint64_t*)0x7fff001fef30 = v7331;

    // 0x180944224: mov qword ptr [r10 + 0xf8], rbx
    *(uint8_t*)0x7fff001fef3f = t613;
    *(uint8_t*)0x7fff001fef3e = t614;
    *(uint8_t*)0x7fff001fef3d = t615;
    *(uint8_t*)0x7fff001fef3c = t616;
    *(uint8_t*)0x7fff001fef3b = t617;
    *(uint8_t*)0x7fff001fef3a = t618;
    *(uint8_t*)0x7fff001fef39 = t619;
    *(uint64_t*)0x7fff001fef38 = v7344;

    // 0x18094422b: mov qword ptr [r10 + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t620;
    *(uint8_t*)0x7fff001fef66 = t621;
    *(uint8_t*)0x7fff001fef65 = t622;
    *(uint8_t*)0x7fff001fef64 = t623;
    *(uint8_t*)0x7fff001fef63 = t624;
    *(uint8_t*)0x7fff001fef62 = t625;
    *(uint8_t*)0x7fff001fef61 = t626;
    *(uint64_t*)0x7fff001fef60 = v6843;

    // 0x180944232: mov qword ptr [r10 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t627;
    *(uint8_t*)0x7fff001fef9e = t628;
    *(uint8_t*)0x7fff001fef9d = t629;
    *(uint8_t*)0x7fff001fef9c = t630;
    *(uint8_t*)0x7fff001fef9b = t631;
    *(uint8_t*)0x7fff001fef9a = t632;
    *(uint8_t*)0x7fff001fef99 = t633;
    *(uint64_t*)0x7fff001fef98 = v7172;

    // 0x180944239: mov qword ptr [r10 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t634;
    *(uint8_t*)0x7fff001fef96 = t635;
    *(uint8_t*)0x7fff001fef95 = t636;
    *(uint8_t*)0x7fff001fef94 = t637;
    *(uint8_t*)0x7fff001fef93 = t638;
    *(uint8_t*)0x7fff001fef92 = t639;
    *(uint8_t*)0x7fff001fef91 = t640;
    *(uint64_t*)0x7fff001fef90 = v7164;

    // 0x180944244: and ecx, r9d
    *(bytes<0>*)<sym> = t641;

    // 0x18094427b: mov qword ptr [r10 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t642;
    *(uint8_t*)0x7fff001fefbe = t643;
    *(uint8_t*)0x7fff001fefbd = t644;
    *(uint8_t*)0x7fff001fefbc = t645;
    *(uint8_t*)0x7fff001fefbb = t646;
    *(uint8_t*)0x7fff001fefba = t647;
    *(uint8_t*)0x7fff001fefb9 = t648;
    *(uint64_t*)0x7fff001fefb8 = v7447;

    // 0x1809442ba: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t649;
    *(uint8_t*)0x7fff001fee0e = t650;
    *(uint8_t*)0x7fff001fee0d = t651;
    *(uint8_t*)0x7fff001fee0c = t652;
    *(uint8_t*)0x7fff001fee0b = t653;
    *(uint8_t*)0x7fff001fee0a = t654;
    *(uint8_t*)0x7fff001fee09 = t655;
    *(uint64_t*)0x7fff001fee08 = v7496;

    // 0x1809442d9: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t656;
    *(uint8_t*)0x7fff001fedde = t657;
    *(uint8_t*)0x7fff001feddd = t658;
    *(uint8_t*)0x7fff001feddc = t659;
    *(uint8_t*)0x7fff001feddb = t660;
    *(uint8_t*)0x7fff001fedda = t661;
    *(uint8_t*)0x7fff001fedd9 = t662;
    *(uint64_t*)0x7fff001fedd8 = v7531;

    // 0x1809442ee: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t663;
    *(uint8_t*)0x7fff001fed9e = t664;
    *(uint8_t*)0x7fff001fed9d = t665;
    *(uint8_t*)0x7fff001fed9c = t666;
    *(uint8_t*)0x7fff001fed9b = t667;
    *(uint8_t*)0x7fff001fed9a = t668;
    *(uint8_t*)0x7fff001fed99 = t669;
    *(uint64_t*)0x7fff001fed98 = v7561;

    // 0x180944323: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t670;
    *(uint8_t*)0x7fff001feda6 = t671;
    *(uint8_t*)0x7fff001feda5 = t672;
    *(uint8_t*)0x7fff001feda4 = t673;
    *(uint8_t*)0x7fff001feda3 = t674;
    *(uint8_t*)0x7fff001feda2 = t675;
    *(uint8_t*)0x7fff001feda1 = t676;
    *(uint64_t*)0x7fff001feda0 = v7616;

    // 0x1809443fe: mov qword ptr [r12 + 0x198], r10
    *(uint8_t*)0x7fff001fefdf = t677;
    *(uint8_t*)0x7fff001fefde = t678;
    *(uint8_t*)0x7fff001fefdd = t679;
    *(uint8_t*)0x7fff001fefdc = t680;
    *(uint8_t*)0x7fff001fefdb = t681;
    *(uint8_t*)0x7fff001fefda = t682;
    *(uint8_t*)0x7fff001fefd9 = t683;
    *(uint64_t*)0x7fff001fefd8 = v7862;

    // 0x180944456: mov qword ptr [r12 + 0x1a0], r10
    *(uint8_t*)0x7fff001fefe7 = t684;
    *(uint8_t*)0x7fff001fefe6 = t685;
    *(uint8_t*)0x7fff001fefe5 = t686;
    *(uint8_t*)0x7fff001fefe4 = t687;
    *(uint8_t*)0x7fff001fefe3 = t688;
    *(uint8_t*)0x7fff001fefe2 = t689;
    *(uint8_t*)0x7fff001fefe1 = t690;
    *(uint64_t*)0x7fff001fefe0 = v7957;

    // 0x1809444d2: mov qword ptr [r12 + 0x1a8], r9
    *(uint8_t*)0x7fff001fefef = t691;
    *(uint8_t*)0x7fff001fefee = t692;
    *(uint8_t*)0x7fff001fefed = t693;
    *(uint8_t*)0x7fff001fefec = t694;
    *(uint8_t*)0x7fff001fefeb = t695;
    *(uint8_t*)0x7fff001fefea = t696;
    *(uint8_t*)0x7fff001fefe9 = t697;
    *(uint64_t*)0x7fff001fefe8 = v8100;

    // 0x1809444e7: mov qword ptr [r12 + 0x1b0], 0
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = 0x0;

    // 0x1809444f3: mov qword ptr [r12 + 0x1b8], r10
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x3a;
    *(uint64_t*)0x7fff001feff8 = v8131;

    // 0x1803d2895: movups xmm0, xmmword ptr [r12 + 0x198]
    *(bytes<0>*)<sym> = t698;

    // 0x1803d289e: movups xmm1, xmmword ptr [r12 + 0x1a8]
    *(bytes<0>*)<sym> = t699;
```
