# Devirtualized pseudocode — chain driver_1403d52eb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d52eb` |
| seed | `0xab971e529d74392b` |
| insns_emulated | `4000` |
| expected_insns | `1028` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048e75` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1028 |
| raw mem_writes | 6953 |
| stmts after lifting | 7981 |
| constant-only writes before fold | 7008 |
| constant-only writes after fold  | 7008 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 6412 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.23 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048e77
```

## CSE common sub-expressions

```
    t1 = (v2946 - v2919)
    t2 = (v2948 - v2861)
    t3 = (v2964 + v2956)
    t4 = (v2861 + v2919)
    t5 = zext<?>(v3133)
    t6 = zext<?>(v3188)
    t7 = zext<?>(v3193)
    t8 = (v3201 >> 0x17)
    t9 = concat(0x0, ((v3232 == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3240)
   t11 = (v3249 << 0x17)
   t12 = (v3194 | v3251)
   t13 = (v3265 >> 0x2e)
   t14 = concat(0x0, ((v3286 == 1) ? 0x1 : 0x0))
   t15 = zext<?>(v3290)
   t16 = zext<?>(v3298)
   t17 = (v3299 << 0x2e)
   t18 = (v3258 & v3314)
   t19 = (v3316 - v3323)
   t20 = (v3325 + v3307)
   t21 = (v3354 - v3323)
   t22 = (v3347 + v3356)
   t23 = (v3366 - v3341)
   t24 = (v3382 + v3374)
   t25 = (v3392 + v3341)
   t26 = (v3396 + v2821)
   t27 = (v3404 + 0xffffffffffffffd0)
   t28 = -(v3396)
   t29 = (v3751 + v3356)
   t30 = (v3766 + v3758)
   t31 = (v3778 + v3356)
   t32 = (v3785 - v3806)
   t33 = (v3818 + v3810)
   t34 = (v3828 + v3806)
   t35 = (v3832 + v2821)
   t36 = (v4355 + 0xffffffffffffffd0)
   t37 = -(v3832)
   t38 = (v4550 ^ v4548)
   t39 = (v4552 * v4548)
   t40 = (v4563 >> 0x3c)
   t41 = (v4572 >> 0x20)
   t42 = (v4574 >> (zext<64>(extract<7:0>(v4565)) & 0x3f))
   t43 = (v4581 ^ v4559)
   t44 = (v4597 ^ v4595)
   t45 = (v4599 * v4595)
   t46 = (v4610 >> 0x3c)
   t47 = (v4619 >> 0x20)
   t48 = (v4621 >> (zext<64>(extract<7:0>(v4612)) & 0x3f))
   t49 = (v4588 * v4548)
   t50 = (v4628 ^ v4606)
   t51 = (v4639 * v4595)
   t52 = (v4646 ^ v4635)
   t53 = (v4659 ^ v4657)
   t54 = (v4661 * v4657)
   t55 = (v4672 >> 0x3c)
   t56 = (v4681 >> 0x20)
   t57 = (v4683 >> (zext<64>(extract<7:0>(v4674)) & 0x3f))
   t58 = (v4697 ^ v4650)
   t59 = (v4690 ^ v4668)
   t60 = (v4706 * v4657)
   t61 = (v4713 ^ v4635)
   t62 = (v4724 ^ v4717)
   t63 = (v4726 | v4699)
   t64 = (v4742 ^ v4740)
   t65 = (v4744 * v4740)
   t66 = (v4755 >> 0x3c)
   t67 = (v4764 >> 0x20)
   t68 = (v4766 >> (zext<64>(extract<7:0>(v4757)) & 0x3f))
   t69 = (v4773 ^ v4751)
   t70 = (v4780 * v4740)
   t71 = (v4787 ^ v4635)
   t72 = (v4798 ^ v4791)
   t73 = (v4800 | v4733)
   t74 = concat(0x0, ((v4852 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v4862)
   t76 = (v3064 ^ v4883)
   t77 = (v4885 * v4883)
   t78 = (v4896 >> 0x3c)
   t79 = (v4905 >> 0x20)
   t80 = (v4907 >> (zext<64>(extract<7:0>(v4898)) & 0x3f))
   t81 = (v4914 ^ v4892)
   t82 = (v4921 * v4883)
   t83 = (v4928 ^ v4635)
   t84 = (v4958 - v4950)
   t85 = (v4968 + v4960)
   t86 = (v4970 * v4870)
   t87 = (v4978 + v4950)
   t88 = (v5223 - v5024)
   t89 = concat(extract<63:8>(v4733), 0x0)
   t90 = (v5441 - v5024)
   t91 = (v5443 - v5246)
   t92 = (v5459 + v5451)
   t93 = (v5745 + v5024)
   t94 = (v5755 - v5747)
   t95 = (v5888 - v5024)
   t96 = (v5890 - v5246)
   t97 = (v5922 + v5914)
   t98 = (v5747 + v2831)
   t99 = (v5948 + v5940)
  t100 = (v5994 * v3136)
  t101 = zext<?>(v6017)
  t102 = (v6039 >> 0x16)
  t103 = zext<?>(v6066)
  t104 = zext<?>(v6074)
  t105 = (v6100 >> 0x17)
  t106 = zext<?>(v6109)
  t107 = concat(0x0, (((~(v6127) & ~(v6131)) == 1) ? 0x1 : 0x0))
  t108 = zext<?>(v6152)
  t109 = zext<?>(v6163)
  t110 = zext<?>(v6189)
  t111 = (v6179 << 0x17)
  t112 = (v6197 | v6075)
  t113 = (v5996 >> 0x2d)
  t114 = (v6220 >> 0x2e)
  t115 = concat(0x0, (((~(v6261) & ~(v6265)) == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v6269)
  t117 = concat(0x0, ((v6290 == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v6294)
  t119 = zext<?>(v6302)
  t120 = zext<?>(v6398)
  t121 = zext<?>(v6407)
  t122 = (v6204 & v6424)
  t123 = (v6416 << 0x2e)
  t124 = (v6426 | v6433)
  t125 = (v6487 - v6440)
  t126 = (v6480 * v6489)
  t127 = (v6497 + v6440)
  t128 = -(v6525)
  t129 = (v6541 - v6525)
  t130 = (v6525 + v6535)
  t131 = (v6543 - v6535)
  t132 = (v6535 + v6497)
  t133 = (v6575 - v6567)
  t134 = (v6643 - v6645)
  t135 = (v6647 + v6634)
  t136 = (v6663 + v6655)
  t137 = (v6645 + v6673)
  t138 = (v6687 - v6677)
  t139 = (v6699 + v6691)
  t140 = (v6715 - v6677)
  t141 = -(v6761)
  t142 = concat(extract<63:8>(v6673), ((v4852 == 0) ? 0x1 : 0x0))
  t143 = concat(0x0, (0x66 & ((v4852 == 0) ? 0x1 : 0x0)))
  t144 = concat(0x0, (0x1 | (0x66 & ((v4852 == 0) ? 0x1 : 0x0))))
  t145 = (v6816 * v6539)
  t146 = zext<?>(v6823)
  t147 = (v6824 * v6539)
  t148 = (v6832 * v6830)
  t149 = (v6834 + v6818)
  t150 = (v6826 * v6814)
  t151 = (v6850 * v6539)
  t152 = (v6852 * v6830)
  t153 = (v6854 + v6846)
  t154 = (v6858 + v6846)
  t155 = (v6927 - v6934)
  t156 = (v6944 + v6936)
  t157 = (v6960 - v6934)
  t158 = (v6967 - v6954)
  t159 = (v6983 + v6975)
  t160 = (v6934 + v6997)
  t161 = -(v6997)
  t162 = concat(extract<63:8>(v7025), 0x1)
  t163 = concat(extract<63:8>(v7025), 0x0)
  t164 = (v6440 - v7189)
  t165 = (v5992 * v7189)
  t166 = (v7205 - v7201)
  t167 = (v7209 * v4863)
  t168 = (v7217 + v7201)
  t169 = (v7189 + v7221)
  t170 = -(v7221)
  t171 = (v7261 + v7229)
  t172 = (v7295 - v7297)
  t173 = (v7299 - v7288)
  t174 = (v7315 + v7307)
  t175 = (v7317 + v4414)
  t176 = (v7333 - v7335)
  t177 = (v7337 - v7389)
  t178 = (v7414 * v7297)
  t179 = (v7288 + v7297)
  t180 = (v7297 - v7367)
  t181 = (v7428 + v7407)
  t182 = (v7444 * v7446)
  t183 = (v7436 - v7385)
  t184 = (v7452 - v7448)
  t185 = (v7468 + v7460)
  t186 = (v7416 - v7367)
  t187 = (v7482 - v7385)
  t188 = (v7490 - v7448)
  t189 = (v7498 - v7478)
  t190 = (v7514 + v7506)
  t191 = (v7524 - v7367)
  t192 = (v7526 - v7385)
  t193 = (v7534 - v7448)
  t194 = (v7542 - v7478)
  t195 = (v7478 + v7448)
  t196 = (v7574 - v7558)
  t197 = (v7669 + v4932)
  t198 = (v7671 + v7679)
  t199 = (v7687 * v7446)
  t200 = (v7699 - v7695)
  t201 = (v7709 + v7701)
  t202 = (v7711 + v5423)
  t203 = (v7679 + v5870)
  t204 = (v7727 - v7695)
  t205 = (v7755 + v7747)
  t206 = (v7765 + v7695)
  t207 = (v7789 + v7781)
  t208 = (v7883 * v7446)
  t209 = (v7873 - v7891)
  t210 = (v7903 + v7895)
  t211 = (v7895 - v7913)
  t212 = (v7925 + v7917)
  t213 = (v7947 + v7939)
  t214 = (v7969 + v7961)
  t215 = (v7991 + v7891)
  t216 = (v7999 + v7913)
  t217 = (v8039 + v8031)
  t218 = (v8041 + v5962)
  t219 = extract<63:56>(v2048)
  t220 = extract<55:48>(v2048)
  t221 = extract<47:40>(v2048)
  t222 = extract<39:32>(v2048)
  t223 = extract<31:24>(v2048)
  t224 = extract<23:16>(v2048)
  t225 = extract<15:8>(v2048)
  t226 = extract<63:56>(v2050)
  t227 = extract<55:48>(v2050)
  t228 = extract<47:40>(v2050)
  t229 = extract<39:32>(v2050)
  t230 = extract<31:24>(v2050)
  t231 = extract<23:16>(v2050)
  t232 = extract<15:8>(v2050)
  t233 = extract<63:56>(v2054)
  t234 = extract<55:48>(v2054)
  t235 = extract<47:40>(v2054)
  t236 = extract<39:32>(v2054)
  t237 = extract<31:24>(v2054)
  t238 = extract<23:16>(v2054)
  t239 = extract<15:8>(v2054)
  t240 = extract<63:56>(v2058)
  t241 = extract<55:48>(v2058)
  t242 = extract<47:40>(v2058)
  t243 = extract<39:32>(v2058)
  t244 = extract<31:24>(v2058)
  t245 = extract<23:16>(v2058)
  t246 = extract<15:8>(v2058)
  t247 = extract<63:56>(v2056)
  t248 = extract<55:48>(v2056)
  t249 = extract<47:40>(v2056)
  t250 = extract<39:32>(v2056)
  t251 = extract<31:24>(v2056)
  t252 = extract<23:16>(v2056)
  t253 = extract<15:8>(v2056)
  t254 = extract<63:56>(v2051)
  t255 = extract<55:48>(v2051)
  t256 = extract<47:40>(v2051)
  t257 = extract<39:32>(v2051)
  t258 = extract<31:24>(v2051)
  t259 = extract<23:16>(v2051)
  t260 = extract<15:8>(v2051)
  t261 = extract<63:56>(v2053)
  t262 = extract<55:48>(v2053)
  t263 = extract<47:40>(v2053)
  t264 = extract<39:32>(v2053)
  t265 = extract<31:24>(v2053)
  t266 = extract<23:16>(v2053)
  t267 = extract<15:8>(v2053)
  t268 = extract<63:56>(v2055)
  t269 = extract<55:48>(v2055)
  t270 = extract<47:40>(v2055)
  t271 = extract<39:32>(v2055)
  t272 = extract<31:24>(v2055)
  t273 = extract<23:16>(v2055)
  t274 = extract<15:8>(v2055)
  t275 = extract<63:56>(v2057)
  t276 = extract<55:48>(v2057)
  t277 = extract<47:40>(v2057)
  t278 = extract<39:32>(v2057)
  t279 = extract<31:24>(v2057)
  t280 = extract<23:16>(v2057)
  t281 = extract<15:8>(v2057)
  t282 = extract<63:56>(v2403)
  t283 = extract<55:48>(v2403)
  t284 = extract<47:40>(v2403)
  t285 = extract<39:32>(v2403)
  t286 = extract<31:24>(v2403)
  t287 = extract<23:16>(v2403)
  t288 = extract<15:8>(v2403)
  t289 = extract<63:56>(v2059)
  t290 = extract<55:48>(v2059)
  t291 = extract<47:40>(v2059)
  t292 = extract<39:32>(v2059)
  t293 = extract<31:24>(v2059)
  t294 = extract<23:16>(v2059)
  t295 = extract<15:8>(v2059)
  t296 = extract<63:56>(v2049)
  t297 = extract<55:48>(v2049)
  t298 = extract<47:40>(v2049)
  t299 = extract<39:32>(v2049)
  t300 = extract<31:24>(v2049)
  t301 = extract<23:16>(v2049)
  t302 = extract<15:8>(v2049)
  t303 = extract<63:56>(v2844)
  t304 = extract<55:48>(v2844)
  t305 = extract<47:40>(v2844)
  t306 = extract<39:32>(v2844)
  t307 = extract<31:24>(v2844)
  t308 = extract<23:16>(v2844)
  t309 = extract<15:8>(v2844)
  t310 = extract<63:56>(v2919)
  t311 = extract<55:48>(v2919)
  t312 = extract<47:40>(v2919)
  t313 = extract<39:32>(v2919)
  t314 = extract<31:24>(v2919)
  t315 = extract<23:16>(v2919)
  t316 = extract<15:8>(v2919)
  t317 = extract<63:56>(v3038)
  t318 = extract<55:48>(v3038)
  t319 = extract<47:40>(v3038)
  t320 = extract<39:32>(v3038)
  t321 = extract<31:24>(v3038)
  t322 = extract<23:16>(v3038)
  t323 = extract<15:8>(v3038)
  t324 = extract<63:56>(v3066)
  t325 = extract<55:48>(v3066)
  t326 = extract<47:40>(v3066)
  t327 = extract<39:32>(v3066)
  t328 = extract<31:24>(v3066)
  t329 = extract<23:16>(v3066)
  t330 = extract<15:8>(v3066)
  t331 = extract<63:56>(v3094)
  t332 = extract<55:48>(v3094)
  t333 = extract<47:40>(v3094)
  t334 = extract<39:32>(v3094)
  t335 = extract<31:24>(v3094)
  t336 = extract<23:16>(v3094)
  t337 = extract<15:8>(v3094)
  t338 = extract<63:56>(v3120)
  t339 = extract<55:48>(v3120)
  t340 = extract<47:40>(v3120)
  t341 = extract<39:32>(v3120)
  t342 = extract<31:24>(v3120)
  t343 = extract<23:16>(v3120)
  t344 = extract<15:8>(v3120)
  t345 = extract<31:0>(v2055)
  t346 = extract<63:56>(v3136)
  t347 = extract<55:48>(v3136)
  t348 = extract<47:40>(v3136)
  t349 = extract<39:32>(v3136)
  t350 = extract<31:24>(v3136)
  t351 = extract<23:16>(v3136)
  t352 = extract<15:8>(v3136)
  t353 = extract<63:56>(v3151)
  t354 = extract<55:48>(v3151)
  t355 = extract<47:40>(v3151)
  t356 = extract<39:32>(v3151)
  t357 = extract<31:24>(v3151)
  t358 = extract<23:16>(v3151)
  t359 = extract<15:8>(v3151)
  t360 = extract<7:0>(v2055)
  t361 = extract<31:0>((0x18 + v3149))
  t362 = (v3188 & 0x7fffff)
  t363 = extract<63:56>(v3149)
  t364 = extract<55:48>(v3149)
  t365 = extract<47:40>(v3149)
  t366 = extract<39:32>(v3149)
  t367 = extract<31:24>(v3149)
  t368 = extract<23:16>(v3149)
  t369 = extract<15:8>(v3149)
  t370 = (v3193 - 0x18)
  t371 = (extract<31:0>(v3216) + extract<31:0>(v3238))
  t372 = (v3240 & 0x7fffff)
  t373 = (extract<31:0>(v3288) & extract<31:0>(v3238))
  t374 = (v3290 + extract<31:0>(v3267))
  t375 = extract<63:56>(v4357)
  t376 = extract<55:48>(v4357)
  t377 = extract<47:40>(v4357)
  t378 = extract<39:32>(v4357)
  t379 = extract<31:24>(v4357)
  t380 = extract<23:16>(v4357)
  t381 = extract<15:8>(v4357)
  t382 = ((v4852 == 0) ? 0x1 : 0x0)
  t383 = (extract<31:0>(v4856) & 0x1)
  t384 = extract<63:56>(v4863)
  t385 = extract<55:48>(v4863)
  t386 = extract<47:40>(v4863)
  t387 = extract<39:32>(v4863)
  t388 = extract<31:24>(v4862)
  t389 = extract<23:16>(v4862)
  t390 = extract<15:8>(v4862)
  t391 = extract<63:56>(v4932)
  t392 = extract<55:48>(v4932)
  t393 = extract<47:40>(v4932)
  t394 = extract<39:32>(v4932)
  t395 = extract<31:24>(v4932)
  t396 = extract<23:16>(v4932)
  t397 = extract<15:8>(v4932)
  t398 = extract<63:56>(v5962)
  t399 = extract<55:48>(v5962)
  t400 = extract<47:40>(v5962)
  t401 = extract<39:32>(v5962)
  t402 = extract<31:24>(v5962)
  t403 = extract<23:16>(v5962)
  t404 = extract<15:8>(v5962)
  t405 = extract<31:0>(v5996)
  t406 = (v6017 & 0x7fffff)
  t407 = extract<31:0>(v6102)
  t408 = -(v6066)
  t409 = (v6109 + extract<31:0>(v6133))
  t410 = (v6152 & 0x7fffff)
  t411 = -(v6163)
  t412 = (extract<31:0>(v6102) + extract<31:0>(v6133))
  t413 = (v6269 & 0x7fffff)
  t414 = (extract<31:0>(v6292) & extract<31:0>(v6133))
  t415 = (v6294 | extract<31:0>(v6267))
  t416 = extract<31:0>(v6245)
  t417 = (v6398 + v6302)
  t418 = extract<63:56>(v6613)
  t419 = extract<55:48>(v6613)
  t420 = extract<47:40>(v6613)
  t421 = extract<39:32>(v6613)
  t422 = extract<31:24>(v6613)
  t423 = extract<23:16>(v6613)
  t424 = extract<15:8>(v6613)
  t425 = (0x1 | (0x66 & ((v4852 == 0) ? 0x1 : 0x0)))
  t426 = zext<?>(v6822)
  t427 = extract<63:56>(v7080)
  t428 = extract<55:48>(v7080)
  t429 = extract<47:40>(v7080)
  t430 = extract<39:32>(v7080)
  t431 = extract<31:24>(v7080)
  t432 = extract<23:16>(v7080)
  t433 = extract<15:8>(v7080)
  t434 = extract<63:56>(v7095)
  t435 = extract<55:48>(v7095)
  t436 = extract<47:40>(v7095)
  t437 = extract<39:32>(v7095)
  t438 = extract<31:24>(v7095)
  t439 = extract<23:16>(v7095)
  t440 = extract<15:8>(v7095)
  t441 = extract<63:56>(v6781)
  t442 = extract<55:48>(v6781)
  t443 = extract<47:40>(v6781)
  t444 = extract<39:32>(v6781)
  t445 = extract<31:24>(v6781)
  t446 = extract<23:16>(v6781)
  t447 = extract<15:8>(v6781)
  t448 = extract<63:56>(v6915)
  t449 = extract<55:48>(v6915)
  t450 = extract<47:40>(v6915)
  t451 = extract<39:32>(v6915)
  t452 = extract<31:24>(v6915)
  t453 = extract<23:16>(v6915)
  t454 = extract<15:8>(v6915)
  t455 = extract<63:56>(v7025)
  t456 = extract<55:48>(v7025)
  t457 = extract<47:40>(v7025)
  t458 = extract<39:32>(v7025)
  t459 = extract<31:24>(v7025)
  t460 = extract<23:16>(v7025)
  t461 = extract<15:8>(v7025)
  t462 = extract<63:56>(v7265)
  t463 = extract<55:48>(v7265)
  t464 = extract<47:40>(v7265)
  t465 = extract<39:32>(v7265)
  t466 = extract<31:24>(v7265)
  t467 = extract<23:16>(v7265)
  t468 = extract<15:8>(v7265)
  t469 = extract<63:56>(v7648)
  t470 = extract<55:48>(v7648)
  t471 = extract<47:40>(v7648)
  t472 = extract<39:32>(v7648)
  t473 = extract<31:24>(v7648)
  t474 = extract<23:16>(v7648)
  t475 = extract<15:8>(v7648)
  t476 = extract<63:56>(v7805)
  t477 = extract<55:48>(v7805)
  t478 = extract<47:40>(v7805)
  t479 = extract<39:32>(v7805)
  t480 = extract<31:24>(v7805)
  t481 = extract<23:16>(v7805)
  t482 = extract<15:8>(v7805)
  t483 = extract<63:56>(v8119)
  t484 = extract<55:48>(v8119)
  t485 = extract<47:40>(v8119)
  t486 = extract<39:32>(v8119)
  t487 = extract<31:24>(v8119)
  t488 = extract<23:16>(v8119)
  t489 = extract<15:8>(v8119)
  t490 = extract<63:56>(v8095)
  t491 = extract<55:48>(v8095)
  t492 = extract<47:40>(v8095)
  t493 = extract<39:32>(v8095)
  t494 = extract<31:24>(v8095)
  t495 = extract<23:16>(v8095)
  t496 = extract<15:8>(v8095)
  t497 = extract<63:56>(v8117)
  t498 = extract<55:48>(v8117)
  t499 = extract<47:40>(v8117)
  t500 = extract<39:32>(v8117)
  t501 = extract<31:24>(v8117)
  t502 = extract<23:16>(v8117)
  t503 = extract<15:8>(v8117)
  t504 = extract<63:56>(v8103)
  t505 = extract<55:48>(v8103)
  t506 = extract<47:40>(v8103)
  t507 = extract<39:32>(v8103)
  t508 = extract<31:24>(v8103)
  t509 = extract<23:16>(v8103)
  t510 = extract<15:8>(v8103)
  t511 = extract<63:56>(v8135)
  t512 = extract<55:48>(v8135)
  t513 = extract<47:40>(v8135)
  t514 = extract<39:32>(v8135)
  t515 = extract<31:24>(v8135)
  t516 = extract<23:16>(v8135)
  t517 = extract<15:8>(v8135)
  t518 = extract<63:56>(v8125)
  t519 = extract<55:48>(v8125)
  t520 = extract<47:40>(v8125)
  t521 = extract<39:32>(v8125)
  t522 = extract<31:24>(v8125)
  t523 = extract<23:16>(v8125)
  t524 = extract<15:8>(v8125)
  t525 = extract<63:56>(v8133)
  t526 = extract<55:48>(v8133)
  t527 = extract<47:40>(v8133)
  t528 = extract<39:32>(v8133)
  t529 = extract<31:24>(v8133)
  t530 = extract<23:16>(v8133)
  t531 = extract<15:8>(v8133)
  t532 = extract<63:56>(v8139)
  t533 = extract<55:48>(v8139)
  t534 = extract<47:40>(v8139)
  t535 = extract<39:32>(v8139)
  t536 = extract<31:24>(v8139)
  t537 = extract<23:16>(v8139)
  t538 = extract<15:8>(v8139)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141128715: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142617ab8: mov rbp, rsp
    rbp = v2809;

    // 0x142617ac2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142617aca: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142617ad3: mov r13, qword ptr [r12 + 0x1b0]
    r13 = v2770;

    // 0x142617afb: mov r8, rsi
    r8 = v2885;

    // 0x142617b16: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x142617b3b: sub rax, rdi
    rax = t1;

    // 0x142617b3e: sub rax, rdx
    rax = t2;

    // 0x142617b4b: add rsi, rax
    rsi = t3;

    // 0x142617b52: add rdx, rdi
    rdx = t4;

    // 0x142617b5c: add rdx, rsi
    rdx = v2978;

    // 0x142617b83: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142617b98: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x142617b9d: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x142617bac: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142617bb4: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x142617bc0: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x142617bcf: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x142617bde: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x142617bed: mov ebx, dword ptr [r12 + 0x100]
    rbx = t5;

    // 0x142617bf5: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x142617c04: mov r14, qword ptr [r12 + 0x158]
    r14 = v2059;

    // 0x142617c0c: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x142617c1b: mov r8, qword ptr [r12 + 0x198]
    r8 = v2729;

    // 0x142617c2a: mov r10, qword ptr [r12 + 0x1a8]
    r10 = v2755;

    // 0x142617c40: lea r8d, [r14 + 0x18]
    r8 = t6;

    // 0x142617c49: and r8d, edx
    r8 = t7;

    // 0x142617c4c: mov rdx, r14
    rdx = v3149;

    // 0x142617c4f: mov r15, r14
    r15 = v3149;

    // 0x142617c59: shr rdx, 0x17
    rdx = t8;

    // 0x142617c63: setb bl
    rbx = t9;

    // 0x142617c66: add edx, ebx
    rdx = t10;

    // 0x142617c68: mov r14, rdx
    r14 = v3241;

    // 0x142617c6b: shl r14, 0x17
    r14 = t11;

    // 0x142617c6f: or r8, r14
    r8 = t12;

    // 0x142617c72: mov r14, r15
    r14 = v3203;

    // 0x142617c75: shr r14, 0x2e
    r14 = t13;

    // 0x142617c82: sete r15b
    r15 = t14;

    // 0x142617c86: and r15d, ebx
    r15 = t15;

    // 0x142617c89: add r15d, r14d
    r15 = t16;

    // 0x142617c8c: shl r15, 0x2e
    r15 = t17;

    // 0x142617c9a: and r8, rdx
    r8 = t18;

    // 0x142617ca1: sub r8, r14
    r8 = t19;

    // 0x142617ca4: add r8, r15
    r8 = t20;

    // 0x142617ca7: imul r8, rsi
    r8 = v3333;

    // 0x142617cb8: mov rdx, rdi
    rdx = v2919;

    // 0x142617cbb: sub rdx, r14
    rdx = t21;

    // 0x142617cbe: mov r15, r14
    r15 = v3323;

    // 0x142617cc1: add rbx, rdx
    rbx = t22;

    // 0x142617cc4: sub rbx, r8
    rbx = t23;

    // 0x142617cd1: add r14, rbx
    r14 = t24;

    // 0x142617cd4: imul r14, r11
    r14 = v3384;

    // 0x142617cd8: add r14, r8
    r14 = t25;

    // 0x142617cdb: lea r8, [r14 + rbp]
    r8 = t26;

    // 0x142617cdf: add r8, -0x30
    r8 = t27;

    // 0x142617ce3: neg r14
    r14 = t28;

    // 0x142617d03: mov r8, r15
    r8 = v3364;

    // 0x142617d09: mov r14, r8
    r14 = v3450;

    // 0x142617d23: add rbx, r15
    rbx = v3482;

    // 0x142617d41: mov r14, r8
    r14 = v3450;

    // 0x142617d5b: add rbx, r15
    rbx = v3544;

    // 0x142617da1: mov r14, r8
    r14 = v3450;

    // 0x142617dbb: add rbx, r15
    rbx = v3647;

    // 0x142617df0: add rbx, r14
    rbx = v3707;

    // 0x142617e1d: add rcx, rdx
    rcx = t29;

    // 0x142617e2a: add r8, rcx
    r8 = t30;

    // 0x142617e3a: add rcx, rdx
    rcx = t31;

    // 0x142617e3d: mov rbx, rsi
    rbx = v3036;

    // 0x142617e44: imul r8, rsi
    r8 = v3768;

    // 0x142617e48: sub rcx, r8
    rcx = t32;

    // 0x142617e55: add rsi, rcx
    rsi = t33;

    // 0x142617e58: imul rsi, r11
    rsi = v3820;

    // 0x142617e5c: add rsi, r8
    rsi = t34;

    // 0x142617e83: imul r8, rbx
    r8 = v3869;

    // 0x142617eba: imul r8, r11
    r8 = v3916;

    // 0x142617f03: imul r8, r11
    r8 = v4021;

    // 0x142617f3b: mov r11, qword ptr [rbp - 0x10]
    r11 = v2885;

    // 0x142617f43: add rcx, rbx
    rcx = v4086;

    // 0x142617f54: mov rbx, r10
    rbx = v3177;

    // 0x142617f5e: mov rcx, rbx
    rcx = v4130;

    // 0x142617f65: mov r8, rbx
    r8 = v4130;

    // 0x142617f79: mov r15, r10
    r15 = v3177;

    // 0x142617f83: mov rcx, r15
    rcx = v4170;

    // 0x142617f8a: mov rdi, r15
    rdi = v4170;

    // 0x142617fac: mov r14, r10
    r14 = v3177;

    // 0x142617fb6: mov rcx, r14
    rcx = v4232;

    // 0x142617fbd: mov rax, r14
    rax = v4232;

    // 0x142617fdb: mov r14, r10
    r14 = v3177;

    // 0x142617fe5: mov rcx, r14
    rcx = v4290;

    // 0x142617fec: mov r15, r14
    r15 = v4290;

    // 0x14261801a: lea rax, [rsi + rbp]
    rax = t35;

    // 0x14261801e: add rax, -0x30
    rax = t36;

    // 0x142618026: neg rsi
    rsi = t37;

    // 0x14261806f: mov rcx, r10
    rcx = v4467;

    // 0x142618076: mov r15, r10
    r15 = v4467;

    // 0x1426180a1: mov rdi, rcx
    rdi = v4528;

    // 0x1426180b5: mov rbx, r9
    rbx = v3064;

    // 0x1426180b8: xor rbx, r10
    rbx = t38;

    // 0x1426180bb: imul rbx, r10
    rbx = t39;

    // 0x1426180bf: mov rcx, rbx
    rcx = v4559;

    // 0x1426180c2: shr rcx, 0x3c
    rcx = t40;

    // 0x1426180c6: mov r8, rbx
    r8 = v4559;

    // 0x1426180c9: shr r8, 0x20
    r8 = t41;

    // 0x1426180cd: shr r8, cl
    r8 = t42;

    // 0x1426180d0: xor r8, rbx
    r8 = t43;

    // 0x1426180dd: mov r15, r9
    r15 = v3064;

    // 0x1426180e0: xor r15, r14
    r15 = t44;

    // 0x1426180e3: imul r15, r14
    r15 = t45;

    // 0x1426180e7: mov rcx, r15
    rcx = v4606;

    // 0x1426180ea: shr rcx, 0x3c
    rcx = t46;

    // 0x1426180ee: mov rbx, r15
    rbx = v4606;

    // 0x1426180f1: shr rbx, 0x20
    rbx = t47;

    // 0x1426180f5: shr rbx, cl
    rbx = t48;

    // 0x1426180f8: imul r8, r10
    r8 = t49;

    // 0x1426180fc: xor rbx, r15
    rbx = t50;

    // 0x1426180ff: imul rbx, r14
    rbx = t51;

    // 0x142618103: xor rbx, r8
    rbx = t52;

    // 0x142618110: mov r14, r9
    r14 = v3064;

    // 0x142618113: xor r14, r10
    r14 = t53;

    // 0x142618116: imul r14, r10
    r14 = t54;

    // 0x14261811a: mov rcx, r14
    rcx = v4668;

    // 0x14261811d: shr rcx, 0x3c
    rcx = t55;

    // 0x142618121: mov r15, r14
    r15 = v4668;

    // 0x142618124: shr r15, 0x20
    r15 = t56;

    // 0x142618128: shr r15, cl
    r15 = t57;

    // 0x142618135: xor rcx, rbx
    rcx = t58;

    // 0x142618138: xor r15, r14
    r15 = t59;

    // 0x14261813b: imul r15, r10
    r15 = t60;

    // 0x14261813f: xor r15, r8
    r15 = t61;

    // 0x14261814c: xor rbx, r15
    rbx = t62;

    // 0x14261814f: or rbx, rcx
    rbx = t63;

    // 0x14261815c: mov r14, r9
    r14 = v3064;

    // 0x14261815f: xor r14, r10
    r14 = t64;

    // 0x142618162: imul r14, r10
    r14 = t65;

    // 0x142618166: mov rcx, r14
    rcx = v4751;

    // 0x142618169: shr rcx, 0x3c
    rcx = t66;

    // 0x14261816d: mov r15, r14
    r15 = v4751;

    // 0x142618170: shr r15, 0x20
    r15 = t67;

    // 0x142618174: shr r15, cl
    r15 = t68;

    // 0x142618177: xor r15, r14
    r15 = t69;

    // 0x14261817a: imul r15, r10
    r15 = t70;

    // 0x14261817e: xor r15, r8
    r15 = t71;

    // 0x14261818b: xor rcx, r15
    rcx = t72;

    // 0x142618195: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3036;

    // 0x1426181ac: sub r10, rax
    r10 = v4833;

    // 0x1426181af: imul r10, rdx
    r10 = v4835;

    // 0x1426181b3: or rcx, rbx
    rcx = t73;

    // 0x1426181bb: sete cl
    rcx = t74;

    // 0x1426181c2: and ecx, esi
    rcx = t75;

    // 0x1426181c4: mov rdx, rcx
    rdx = v4863;

    // 0x1426181d5: xor r9, rsi
    r9 = t76;

    // 0x1426181d8: imul r9, rsi
    r9 = t77;

    // 0x1426181dc: mov rcx, r9
    rcx = v4892;

    // 0x1426181df: shr rcx, 0x3c
    rcx = t78;

    // 0x1426181e3: mov rdi, r9
    rdi = v4892;

    // 0x1426181e6: shr rdi, 0x20
    rdi = t79;

    // 0x1426181ea: shr rdi, cl
    rdi = t80;

    // 0x1426181ed: xor rdi, r9
    rdi = t81;

    // 0x1426181f0: imul rdi, rsi
    rdi = t82;

    // 0x1426181f4: xor rdi, r8
    rdi = t83;

    // 0x1426181fe: add r10, rax
    r10 = v4843;

    // 0x142618201: mov rax, rdi
    rax = v4932;

    // 0x142618204: sub rax, r10
    rax = t84;

    // 0x142618211: add rdi, rax
    rdi = t85;

    // 0x142618214: imul rdi, rdx
    rdi = t86;

    // 0x142618222: mov r9, qword ptr [rbp - 0x90]
    r9 = v3426;

    // 0x142618229: mov r8, r9
    r8 = v4984;

    // 0x14261822c: xor r8, rsi
    r8 = v4982;

    // 0x142618233: mov rcx, r8
    rcx = v4995;

    // 0x14261823a: mov rax, r8
    rax = v4995;

    // 0x142618244: add rdi, r10
    rdi = t87;

    // 0x142618258: mov r8, r9
    r8 = v4984;

    // 0x14261825b: xor r8, rsi
    r8 = v5043;

    // 0x142618262: mov rcx, r8
    rcx = v5054;

    // 0x142618269: mov r10, r8
    r10 = v5054;

    // 0x142618270: shr r10, cl
    r10 = v5069;

    // 0x14261828a: mov r11, rcx
    r11 = v5103;

    // 0x14261829e: mov r8, r9
    r8 = v4984;

    // 0x1426182a1: xor r8, rsi
    r8 = v5123;

    // 0x1426182a8: mov rcx, r8
    rcx = v5134;

    // 0x1426182af: mov r10, r8
    r10 = v5134;

    // 0x1426182d7: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2917;

    // 0x1426182ee: sub r10, rdi
    r10 = t88;

    // 0x1426182f8: imul r10, rcx
    r10 = v5225;

    // 0x1426182fc: mov rcx, r11
    rcx = v5110;

    // 0x142618302: sete bl
    rbx = t89;

    // 0x142618305: and bl, dl
    rbx = t89;

    // 0x142618311: mov r8, r9
    r8 = v4984;

    // 0x142618314: xor r8, rsi
    r8 = v5268;

    // 0x14261831b: mov rcx, r8
    rcx = v5279;

    // 0x142618322: mov r11, r8
    r11 = v5279;

    // 0x142618358: mov rdx, rsi
    rdx = v5352;

    // 0x142618369: mov r8, r9
    r8 = v4984;

    // 0x14261836c: xor r8, rsi
    r8 = v5372;

    // 0x142618373: mov rcx, r8
    rcx = v5383;

    // 0x14261837a: mov r9, r8
    r9 = v5383;

    // 0x142618395: mov rax, r9
    rax = v5423;

    // 0x142618398: sub rax, rdi
    rax = t90;

    // 0x14261839b: sub rax, r10
    rax = t91;

    // 0x1426183a8: add rsi, rax
    rsi = t92;

    // 0x1426183b5: mov r9, qword ptr [rbp - 0x40]
    r9 = v3051;

    // 0x1426183b9: mov r11, r9
    r11 = v5471;

    // 0x1426183c3: mov rcx, r11
    rcx = v5482;

    // 0x1426183ca: mov rax, r11
    rax = v5482;

    // 0x1426183de: mov r14, r9
    r14 = v5471;

    // 0x1426183e8: mov rcx, r14
    rcx = v5522;

    // 0x1426183ef: mov r15, r14
    r15 = v5522;

    // 0x142618421: mov rbx, r9
    rbx = v5471;

    // 0x14261842b: mov rcx, rbx
    rcx = v5600;

    // 0x142618432: mov r15, rbx
    r15 = v5600;

    // 0x14261845d: mov rbx, r9
    rbx = v5471;

    // 0x142618467: mov rcx, rbx
    rcx = v5667;

    // 0x14261846e: mov r15, rbx
    r15 = v5667;

    // 0x142618499: mov r13, qword ptr [rbp - 0x10]
    r13 = v2885;

    // 0x1426184a0: lea rbx, [r10 + rsi]
    rbx = v5246;

    // 0x1426184a4: add rbx, rdi
    rbx = t93;

    // 0x1426184b1: sub r11, rbx
    r11 = t94;

    // 0x1426184c3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4357;

    // 0x1426184c7: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4384;

    // 0x1426184dd: mov r14, rcx
    r14 = v5799;

    // 0x1426184ee: mov r8, r9
    r8 = v5471;

    // 0x1426184f8: mov rcx, r8
    rcx = v5830;

    // 0x1426184ff: mov r9, r8
    r9 = v5830;

    // 0x142618517: mov rax, r9
    rax = v5870;

    // 0x14261851a: sub rax, rdi
    rax = t95;

    // 0x14261851d: sub rax, r10
    rax = t96;

    // 0x142618520: sub rax, rsi
    rax = v5898;

    // 0x142618523: sub rax, r11
    rax = v5906;

    // 0x142618530: add rcx, rax
    rcx = t97;

    // 0x142618533: add rbx, qword ptr [rbp - 0x68]
    rbx = t98;

    // 0x142618537: add rbx, r11
    rbx = v5932;

    // 0x142618544: add rax, rbx
    rax = t99;

    // 0x14261854b: add rax, rcx
    rax = v5950;

    // 0x142618565: imul r8, qword ptr [rbp - 0x98]
    r8 = t100;

    // 0x142618575: lea eax, [r15 + r8]
    rax = t101;

    // 0x142618579: mov ebx, eax
    rbx = t101;

    // 0x14261857b: sub eax, edx
    rax = t101;

    // 0x14261857d: mov rdx, r15
    rdx = v5793;

    // 0x142618584: mov rdi, r8
    rdi = v5996;

    // 0x142618587: shr rdi, 0x16
    rdi = t102;

    // 0x142618598: and ebx, ecx
    rbx = t103;

    // 0x14261859a: and eax, ecx
    rax = t104;

    // 0x14261859c: mov r9, r15
    r9 = v5793;

    // 0x1426185a9: mov rsi, r8
    rsi = v5996;

    // 0x1426185ac: shr rsi, 0x17
    rsi = t105;

    // 0x1426185b0: add r9d, esi
    r9 = t106;

    // 0x1426185b8: seta dl
    rdx = t107;

    // 0x1426185c4: add r9d, edx
    r9 = t108;

    // 0x1426185c7: mov ebx, r9d
    rbx = t108;

    // 0x1426185ca: and ebx, ecx
    rbx = t109;

    // 0x1426185cc: sub r9d, edi
    r9 = t108;

    // 0x1426185cf: sub r9d, r10d
    r9 = t108;

    // 0x1426185d2: mov r13d, r9d
    r13 = t108;

    // 0x1426185d5: and r13d, ecx
    r13 = t110;

    // 0x1426185d8: shl r9, 0x17
    r9 = t111;

    // 0x1426185dc: or r9, rax
    r9 = t112;

    // 0x1426185df: mov r11, r15
    r11 = v5793;

    // 0x1426185e6: mov rax, r8
    rax = v5996;

    // 0x1426185e9: shr r8, 0x2d
    r8 = t113;

    // 0x1426185f0: mov r11, r15
    r11 = v5793;

    // 0x1426185f7: shr rax, 0x2e
    rax = t114;

    // 0x142618600: seta cl
    rcx = t115;

    // 0x142618603: add esi, edx
    rsi = t116;

    // 0x14261860e: sete r14b
    r14 = t117;

    // 0x142618612: and r14d, edx
    r14 = t118;

    // 0x142618615: or r14d, ecx
    r14 = t119;

    // 0x142618620: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3956;

    // 0x142618624: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4100;

    // 0x142618628: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v4399;

    // 0x14261864b: add eax, r11d
    rax = t120;

    // 0x14261864e: add eax, r14d
    rax = t121;

    // 0x142618651: sub eax, edx
    rax = t121;

    // 0x14261865d: and r9, rcx
    r9 = t122;

    // 0x142618660: shl rax, 0x2e
    rax = t123;

    // 0x142618664: or r9, rax
    r9 = t124;

    // 0x142618667: mov r10, qword ptr [rbp - 0x70]
    r10 = v2857;

    // 0x142618680: or rcx, qword ptr [rbp - 0x20]
    rcx = v4863;

    // 0x142618684: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2844;

    // 0x142618688: sub rbx, r9
    rbx = t125;

    // 0x14261868b: imul rcx, rbx
    rcx = t126;

    // 0x14261868f: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5352;

    // 0x142618693: mov rdi, rsi
    rdi = v6501;

    // 0x142618696: mov rax, qword ptr [rbp - 0x50]
    rax = v5233;

    // 0x14261869a: or rdi, rax
    rdi = v6505;

    // 0x1426186a1: lea rdx, [rcx + r9]
    rdx = t127;

    // 0x1426186a5: sub r15, rdx
    r15 = t128;

    // 0x1426186a8: imul r15, rdi
    r15 = v6527;

    // 0x1426186ac: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3066;

    // 0x1426186b3: mov r8, r14
    r8 = v6539;

    // 0x1426186b6: sub r8, rdx
    r8 = t129;

    // 0x1426186b9: add rdx, r15
    rdx = t130;

    // 0x1426186bc: sub r8, r15
    r8 = t131;

    // 0x1426186bf: add r15, rcx
    r15 = t132;

    // 0x1426186c2: mov rcx, rbx
    rcx = v6489;

    // 0x1426186c5: sub rcx, r15
    rcx = t133;

    // 0x1426186c8: mov r13, qword ptr [rbp - 0x18]
    r13 = v5765;

    // 0x1426186d0: add rdx, r8
    rdx = v6551;

    // 0x1426186d3: sub rcx, r8
    rcx = v6577;

    // 0x1426186d6: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5799;

    // 0x1426186de: add rcx, rdx
    rcx = v6591;

    // 0x1426186f2: mov r10, qword ptr [rbp - 0x58]
    r10 = v3081;

    // 0x1426186f6: mov rdx, r10
    rdx = v6641;

    // 0x1426186f9: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3038;

    // 0x142618700: sub rdx, r15
    rdx = t134;

    // 0x142618703: add rdx, rcx
    rdx = t135;

    // 0x142618710: add rcx, rdx
    rcx = t136;

    // 0x142618713: imul rcx, rax
    rcx = v6665;

    // 0x142618717: add r15, rcx
    r15 = t137;

    // 0x142618728: sub r8, r15
    r8 = t138;

    // 0x142618735: add rdx, r8
    rdx = t139;

    // 0x14261873c: mov rbx, rsi
    rbx = v6501;

    // 0x14261873f: mov r8, qword ptr [rbp - 0x100]
    r8 = v3120;

    // 0x142618746: sub r8, r15
    r8 = t140;

    // 0x142618749: add r15, rdx
    r15 = v6677;

    // 0x14261874c: sub r8, rdx
    r8 = v6717;

    // 0x14261874f: add rdx, rcx
    rdx = v6673;

    // 0x142618756: add r15, r8
    r15 = v6725;

    // 0x142618759: add rdx, r8
    rdx = v6741;

    // 0x14261875c: neg rdx
    rdx = t141;

    // 0x142618763: add rdx, r15
    rdx = v6753;

    // 0x142618766: mov cl, byte ptr [rbp - 2]
    rcx = t142;

    // 0x142618769: or cl, byte ptr [rbp - 1]
    rcx = t142;

    // 0x14261876c: and r11b, cl
    r11 = t143;

    // 0x142618771: or cl, r11b
    rcx = t144;

    // 0x142618782: imul r10, r14
    r10 = t145;

    // 0x142618786: movzx ecx, cl
    rcx = t146;

    // 0x142618789: imul rcx, r14
    rcx = t147;

    // 0x142618797: mov rax, rcx
    rax = v6826;

    // 0x14261879a: imul rax, r11
    rax = t148;

    // 0x14261879e: add rax, r10
    rax = t149;

    // 0x1426187a1: imul rcx, r8
    rcx = t150;

    // 0x1426187af: mov r10, r14
    r10 = v6539;

    // 0x1426187b2: imul r8, r14
    r8 = t151;

    // 0x1426187b6: imul r10, r11
    r10 = t152;

    // 0x1426187ba: add r8, rcx
    r8 = t153;

    // 0x1426187bd: add r10, rcx
    r10 = t154;

    // 0x1426187c4: add rax, r8
    rax = v6838;

    // 0x1426187c7: sub r10, r8
    r10 = v6870;

    // 0x1426187ca: mov r8, rdi
    r8 = v6607;

    // 0x1426187cd: mov rsi, rdi
    rsi = v6607;

    // 0x1426187d0: mov r15, r13
    r15 = v6585;

    // 0x1426187d3: or r8, r13
    r8 = v6585;

    // 0x1426187da: add r10, rax
    r10 = v6882;

    // 0x1426187e7: mov r13, qword ptr [rbp - 0x70]
    r13 = v2857;

    // 0x1426187ee: mov r11, qword ptr [rbp - 0x110]
    r11 = v3094;

    // 0x1426187f5: sub rax, r11
    rax = t155;

    // 0x142618802: add rcx, rax
    rcx = t156;

    // 0x142618805: imul rcx, qword ptr [rbp - 0x38]
    rcx = v6946;

    // 0x142618817: sub rdi, r11
    rdi = t157;

    // 0x14261881a: sub rdi, rcx
    rdi = t158;

    // 0x142618827: add rax, rdi
    rax = t159;

    // 0x14261882e: add rax, rcx
    rax = v6954;

    // 0x142618831: add r11, rax
    r11 = t160;

    // 0x142618834: neg rax
    rax = t161;

    // 0x14261883b: add rax, r11
    rax = v7005;

    // 0x14261883e: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3107;

    // 0x142618859: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5328;

    // 0x142618879: mov r11, qword ptr [rbp - 0x10]
    r11 = v5962;

    // 0x14261887d: mov r14, qword ptr [rbp - 0x80]
    r14 = v2673;

    // 0x142618884: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6613;

    // 0x14261889e: setne al
    rax = t162;

    // 0x1426188a1: or al, dil
    rax = t162;

    // 0x1426188a4: and al, r15b
    rax = t163;

    // 0x1426188aa: or rax, r8
    rax = v6904;

    // 0x1426188b1: add rax, qword ptr [rbp - 0x108]
    rax = v3582;

    // 0x1426188bf: mov rax, qword ptr [rbp - 0x98]
    rax = v3136;

    // 0x1426188c6: sub r9, rax
    r9 = t164;

    // 0x1426188c9: mov r11, qword ptr [rbp - 0x88]
    r11 = v4815;

    // 0x1426188d0: imul r9, r11
    r9 = v7191;

    // 0x1426188d4: imul r12, rax
    r12 = t165;

    // 0x1426188d8: sub r12, r9
    r12 = t166;

    // 0x1426188db: imul r12, qword ptr [rbp - 0x20]
    r12 = t167;

    // 0x1426188e0: add r12, r9
    r12 = t168;

    // 0x1426188e3: add rax, r12
    rax = t169;

    // 0x1426188e6: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5233;

    // 0x1426188ea: or r8, rdi
    r8 = v7237;

    // 0x1426188ed: or r8, rbx
    r8 = v7239;

    // 0x1426188f0: neg r12
    r12 = t170;

    // 0x1426188f3: imul r12, r8
    r12 = v7253;

    // 0x1426188f7: add r12, rax
    r12 = t171;

    // 0x14261890b: mov r9, r13
    r9 = v6925;

    // 0x142618911: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2831;

    // 0x142618915: mov r10, qword ptr [rbp - 0x120]
    r10 = v2919;

    // 0x14261891c: sub rsi, r10
    rsi = t172;

    // 0x14261891f: sub rsi, rax
    rsi = t173;

    // 0x14261892c: add rbx, rsi
    rbx = t174;

    // 0x14261892f: add rbx, qword ptr [rbp - 0xe0]
    rbx = t175;

    // 0x142618936: mov r15, qword ptr [rbp - 0x130]
    r15 = v3151;

    // 0x14261893d: mov r12, qword ptr [rbp - 0x128]
    r12 = v3164;

    // 0x142618944: sub r15, r12
    r15 = t176;

    // 0x142618947: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4528;

    // 0x142618972: add r12, rcx
    r12 = v7335;

    // 0x142618975: mov r13, qword ptr [rbp - 0x90]
    r13 = v3426;

    // 0x14261897f: imul r13, r11
    r13 = v7377;

    // 0x142618983: add rcx, r13
    rcx = v7385;

    // 0x142618986: sub r15, rcx
    r15 = t177;

    // 0x1426189a0: imul r9, r10
    r9 = t178;

    // 0x1426189a4: add rax, r10
    rax = t179;

    // 0x1426189a7: sub r10, r12
    r10 = t180;

    // 0x1426189aa: add r10, rcx
    r10 = t181;

    // 0x1426189ad: mov rcx, r15
    rcx = v7397;

    // 0x1426189b0: mov r14, qword ptr [rbp - 0x20]
    r14 = v4863;

    // 0x1426189b4: imul rcx, r14
    rcx = t182;

    // 0x1426189b8: sub r10, r13
    r10 = t183;

    // 0x1426189bb: sub r10, rcx
    r10 = t184;

    // 0x1426189c8: add r11, r10
    r11 = t185;

    // 0x1426189cb: imul r11, rdi
    r11 = v7470;

    // 0x1426189cf: sub r9, r12
    r9 = t186;

    // 0x1426189d2: sub r9, r13
    r9 = t187;

    // 0x1426189d5: sub r9, rcx
    r9 = t188;

    // 0x1426189d8: sub r9, r11
    r9 = t189;

    // 0x1426189e5: add r10, r9
    r10 = t190;

    // 0x1426189e8: mov r9, qword ptr [rbp - 0x138]
    r9 = v3149;

    // 0x1426189ef: sub r9, r12
    r9 = t191;

    // 0x1426189f2: sub r9, r13
    r9 = t192;

    // 0x1426189f5: sub r9, rcx
    r9 = t193;

    // 0x1426189f8: sub r9, r11
    r9 = t194;

    // 0x1426189fb: add r11, rcx
    r11 = t195;

    // 0x142618a01: mov rcx, r15
    rcx = v7397;

    // 0x142618a04: sub rcx, r11
    rcx = t196;

    // 0x142618a07: add r13, r11
    r13 = v7558;

    // 0x142618a0a: mov r15, qword ptr [rbp - 0x78]
    r15 = v5352;

    // 0x142618a12: sub r9, r10
    r9 = v7550;

    // 0x142618a15: sub rcx, r10
    rcx = v7576;

    // 0x142618a18: add r13, r10
    r13 = v7584;

    // 0x142618a20: sub rcx, r9
    rcx = v7606;

    // 0x142618a23: add r13, r9
    r13 = v7614;

    // 0x142618a26: mov r12, qword ptr [rbp - 0x28]
    r12 = v5799;

    // 0x142618a2e: add r13, rcx
    r13 = v7634;

    // 0x142618a31: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2673;

    // 0x142618a46: add rcx, qword ptr [rbp - 0xd8]
    rcx = t197;

    // 0x142618a4d: sub rsi, rbx
    rsi = v7307;

    // 0x142618a50: add rcx, rsi
    rcx = t198;

    // 0x142618a53: imul rcx, r14
    rcx = t199;

    // 0x142618a57: mov r9, rsi
    r9 = v7679;

    // 0x142618a5a: sub r9, rcx
    r9 = t200;

    // 0x142618a67: add r10, r9
    r10 = t201;

    // 0x142618a6a: add r10, qword ptr [rbp - 0xc8]
    r10 = t202;

    // 0x142618a71: add rsi, qword ptr [rbp - 0x40]
    rsi = t203;

    // 0x142618a79: sub rsi, rcx
    rsi = t204;

    // 0x142618a7c: sub rsi, r10
    rsi = v7739;

    // 0x142618a89: add r9, rsi
    r9 = t205;

    // 0x142618a8c: add rax, rbx
    rax = v7420;

    // 0x142618a8f: add rax, rcx
    rax = t206;

    // 0x142618a92: add rax, r10
    rax = v7773;

    // 0x142618a9f: add rcx, rax
    rcx = t207;

    // 0x142618aa6: mov rbx, r12
    rbx = v7642;

    // 0x142618aa9: add rcx, r9
    rcx = v7791;

    // 0x142618ab3: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2831;

    // 0x142618ab7: mov r13, qword ptr [rbp - 0x58]
    r13 = v3081;

    // 0x142618ad2: mov r12, rdi
    r12 = v7656;

    // 0x142618adf: add rax, r8
    rax = v7859;

    // 0x142618ae2: imul rax, qword ptr [rbp - 0x88]
    rax = v7861;

    // 0x142618afa: imul rcx, r14
    rcx = t208;

    // 0x142618afe: sub r8, rcx
    r8 = t209;

    // 0x142618b0b: add rsi, r8
    rsi = t210;

    // 0x142618b0e: imul rsi, qword ptr [rbp - 0x50]
    rsi = v7905;

    // 0x142618b13: sub r8, rsi
    r8 = t211;

    // 0x142618b20: add rdi, r8
    rdi = t212;

    // 0x142618b27: sub r8, rdi
    r8 = v7917;

    // 0x142618b34: add r9, r8
    r9 = t213;

    // 0x142618b3c: sub r8, r9
    r8 = v7939;

    // 0x142618b49: add r10, r8
    r10 = t214;

    // 0x142618b50: add rdx, r13
    rdx = v7826;

    // 0x142618b56: add rdx, rcx
    rdx = t215;

    // 0x142618b59: add rdx, rsi
    rdx = t216;

    // 0x142618b5c: add rdx, rdi
    rdx = v8007;

    // 0x142618b5f: add rdx, r9
    rdx = v8015;

    // 0x142618b62: add rdx, r10
    rdx = v8023;

    // 0x142618b6f: add rax, rdx
    rax = t217;

    // 0x142618b72: add rax, qword ptr [rbp - 0x10]
    rax = t218;

    // 0x142618b7d: pop rbp
    rbp = v2057;

    // 0x140407d13: mov rsp, r12
    rsp = v7857;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7095;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6781;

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
    rsi = v6915;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7025;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7170;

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
    rbx = v7265;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7648;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v8113;

    // 0x1401c07ec: mov rsi, r8
    rsi = v8089;

    // 0x1401c07f4: mov r15, rcx
    r15 = v8083;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3426;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v8284;

    // 0x1401c082b: mov r13, r8
    r13 = v8294;

    // 0x1401c0832: mov rcx, r8
    rcx = v8294;

    // 0x1401c083c: xor r13, r8
    r13 = v8316;

    // 0x1401c0843: xor r13, rbx
    r13 = v8330;

    // 0x1401c085e: xor r14, rcx
    r14 = v8347;

    // 0x1401c0861: imul r14, rax
    r14 = 0x0;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08b5: xor rbp, rbx
    rbp = v8402;

    // 0x1401c08b8: xor rbp, rax
    rbp = v8404;

    // 0x1401c08bb: mov r9, rcx
    r9 = v8376;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = 0x0;

    // 0x1401c08d0: sub rax, r12
    rax = v8438;

    // 0x1401c08d3: mov r8, rbp
    r8 = v8411;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t219;
    *(uint8_t*)0x7fff001fee4e = t220;
    *(uint8_t*)0x7fff001fee4d = t221;
    *(uint8_t*)0x7fff001fee4c = t222;
    *(uint8_t*)0x7fff001fee4b = t223;
    *(uint8_t*)0x7fff001fee4a = t224;
    *(uint8_t*)0x7fff001fee49 = t225;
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
    *(uint8_t*)0x7fff001fee77 = t226;
    *(uint8_t*)0x7fff001fee76 = t227;
    *(uint8_t*)0x7fff001fee75 = t228;
    *(uint8_t*)0x7fff001fee74 = t229;
    *(uint8_t*)0x7fff001fee73 = t230;
    *(uint8_t*)0x7fff001fee72 = t231;
    *(uint8_t*)0x7fff001fee71 = t232;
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
    *(uint8_t*)0x7fff001fee97 = t233;
    *(uint8_t*)0x7fff001fee96 = t234;
    *(uint8_t*)0x7fff001fee95 = t235;
    *(uint8_t*)0x7fff001fee94 = t236;
    *(uint8_t*)0x7fff001fee93 = t237;
    *(uint8_t*)0x7fff001fee92 = t238;
    *(uint8_t*)0x7fff001fee91 = t239;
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
    *(uint8_t*)0x7fff001feecf = t240;
    *(uint8_t*)0x7fff001feece = t241;
    *(uint8_t*)0x7fff001feecd = t242;
    *(uint8_t*)0x7fff001feecc = t243;
    *(uint8_t*)0x7fff001feecb = t244;
    *(uint8_t*)0x7fff001feeca = t245;
    *(uint8_t*)0x7fff001feec9 = t246;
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
    *(uint8_t*)0x7fff001fee27 = t247;
    *(uint8_t*)0x7fff001fee26 = t248;
    *(uint8_t*)0x7fff001fee25 = t249;
    *(uint8_t*)0x7fff001fee24 = t250;
    *(uint8_t*)0x7fff001fee23 = t251;
    *(uint8_t*)0x7fff001fee22 = t252;
    *(uint8_t*)0x7fff001fee21 = t253;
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
    *(uint8_t*)0x7fff001fef2f = t254;
    *(uint8_t*)0x7fff001fef2e = t255;
    *(uint8_t*)0x7fff001fef2d = t256;
    *(uint8_t*)0x7fff001fef2c = t257;
    *(uint8_t*)0x7fff001fef2b = t258;
    *(uint8_t*)0x7fff001fef2a = t259;
    *(uint8_t*)0x7fff001fef29 = t260;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t261;
    *(uint8_t*)0x7fff001fef3e = t262;
    *(uint8_t*)0x7fff001fef3d = t263;
    *(uint8_t*)0x7fff001fef3c = t264;
    *(uint8_t*)0x7fff001fef3b = t265;
    *(uint8_t*)0x7fff001fef3a = t266;
    *(uint8_t*)0x7fff001fef39 = t267;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t268;
    *(uint8_t*)0x7fff001fef46 = t269;
    *(uint8_t*)0x7fff001fef45 = t270;
    *(uint8_t*)0x7fff001fef44 = t271;
    *(uint8_t*)0x7fff001fef43 = t272;
    *(uint8_t*)0x7fff001fef42 = t273;
    *(uint8_t*)0x7fff001fef41 = t274;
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
    *(uint8_t*)0x7fff001fef67 = t275;
    *(uint8_t*)0x7fff001fef66 = t276;
    *(uint8_t*)0x7fff001fef65 = t277;
    *(uint8_t*)0x7fff001fef64 = t278;
    *(uint8_t*)0x7fff001fef63 = t279;
    *(uint8_t*)0x7fff001fef62 = t280;
    *(uint8_t*)0x7fff001fef61 = t281;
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
    *(uint8_t*)0x7fff001fef97 = t282;
    *(uint8_t*)0x7fff001fef96 = t283;
    *(uint8_t*)0x7fff001fef95 = t284;
    *(uint8_t*)0x7fff001fef94 = t285;
    *(uint8_t*)0x7fff001fef93 = t286;
    *(uint8_t*)0x7fff001fef92 = t287;
    *(uint8_t*)0x7fff001fef91 = t288;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t289;
    *(uint8_t*)0x7fff001fef9e = t290;
    *(uint8_t*)0x7fff001fef9d = t291;
    *(uint8_t*)0x7fff001fef9c = t292;
    *(uint8_t*)0x7fff001fef9b = t293;
    *(uint8_t*)0x7fff001fef9a = t294;
    *(uint8_t*)0x7fff001fef99 = t295;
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
    *(uint8_t*)0x7fff001fefb7 = t296;
    *(uint8_t*)0x7fff001fefb6 = t297;
    *(uint8_t*)0x7fff001fefb5 = t298;
    *(uint8_t*)0x7fff001fefb4 = t299;
    *(uint8_t*)0x7fff001fefb3 = t300;
    *(uint8_t*)0x7fff001fefb2 = t301;
    *(uint8_t*)0x7fff001fefb1 = t302;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403d5302: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141128726: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141128734: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141128746: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141128758: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x14112876d: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x142617ab7: push rbp
    *(uint8_t*)0x7fff001fee37 = t275;
    *(uint8_t*)0x7fff001fee36 = t276;
    *(uint8_t*)0x7fff001fee35 = t277;
    *(uint8_t*)0x7fff001fee34 = t278;
    *(uint8_t*)0x7fff001fee33 = t279;
    *(uint8_t*)0x7fff001fee32 = t280;
    *(uint8_t*)0x7fff001fee31 = t281;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142617ac6: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x88;
    *(uint8_t*)0x7fff001fedce = 0xc2;
    *(uint8_t*)0x7fff001fedcd = 0x3;
    *(uint8_t*)0x7fff001fedcc = 0xb8;
    *(uint8_t*)0x7fff001fedcb = 0x65;
    *(uint8_t*)0x7fff001fedca = 0x43;
    *(uint8_t*)0x7fff001fedc9 = 0x31;
    *(uint64_t*)0x7fff001fedc8 = v2831;

    // 0x142617acf: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t303;
    *(uint8_t*)0x7fff001fedd6 = t304;
    *(uint8_t*)0x7fff001fedd5 = t305;
    *(uint8_t*)0x7fff001fedd4 = t306;
    *(uint8_t*)0x7fff001fedd3 = t307;
    *(uint8_t*)0x7fff001fedd2 = t308;
    *(uint8_t*)0x7fff001fedd1 = t309;
    *(uint64_t*)0x7fff001fedd0 = v2844;

    // 0x142617af4: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc479e3b20c7ef8ea;

    // 0x142617afe: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2885;

    // 0x142617b0f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x272134de641f8be;

    // 0x142617b28: cmp r13, rax
    *(bytes<0>*)<sym> = 0x272134de641f8bd;

    // 0x142617b2e: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x142617b55: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t310;
    *(uint8_t*)0x7fff001fed16 = t311;
    *(uint8_t*)0x7fff001fed15 = t312;
    *(uint8_t*)0x7fff001fed14 = t313;
    *(uint8_t*)0x7fff001fed13 = t314;
    *(uint8_t*)0x7fff001fed12 = t315;
    *(uint8_t*)0x7fff001fed11 = t316;
    *(uint64_t*)0x7fff001fed10 = v2919;

    // 0x142617b69: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2c80a2a2a2ab40f9;

    // 0x142617b6c: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142617b7c: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2c80a2a2a2ab40fa;

    // 0x142617b88: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t317;
    *(uint8_t*)0x7fff001fed46 = t318;
    *(uint8_t*)0x7fff001fed45 = t319;
    *(uint8_t*)0x7fff001fed44 = t320;
    *(uint8_t*)0x7fff001fed43 = t321;
    *(uint8_t*)0x7fff001fed42 = t322;
    *(uint8_t*)0x7fff001fed41 = t323;
    *(uint64_t*)0x7fff001fed40 = v3038;

    // 0x142617b94: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3051;

    // 0x142617ba5: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t324;
    *(uint8_t*)0x7fff001fed4e = t325;
    *(uint8_t*)0x7fff001fed4d = t326;
    *(uint8_t*)0x7fff001fed4c = t327;
    *(uint8_t*)0x7fff001fed4b = t328;
    *(uint8_t*)0x7fff001fed4a = t329;
    *(uint8_t*)0x7fff001fed49 = t330;
    *(uint64_t*)0x7fff001fed48 = v3066;

    // 0x142617bbc: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v3081;

    // 0x142617bc8: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t331;
    *(uint8_t*)0x7fff001fed26 = t332;
    *(uint8_t*)0x7fff001fed25 = t333;
    *(uint8_t*)0x7fff001fed24 = t334;
    *(uint8_t*)0x7fff001fed23 = t335;
    *(uint8_t*)0x7fff001fed22 = t336;
    *(uint8_t*)0x7fff001fed21 = t337;
    *(uint64_t*)0x7fff001fed20 = v3094;

    // 0x142617bd7: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3107;

    // 0x142617be6: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t338;
    *(uint8_t*)0x7fff001fed36 = t339;
    *(uint8_t*)0x7fff001fed35 = t340;
    *(uint8_t*)0x7fff001fed34 = t341;
    *(uint8_t*)0x7fff001fed33 = t342;
    *(uint8_t*)0x7fff001fed32 = t343;
    *(uint8_t*)0x7fff001fed31 = t344;
    *(uint64_t*)0x7fff001fed30 = v3120;

    // 0x142617bed: mov ebx, dword ptr [r12 + 0x100]
    *(bytes<0>*)<sym> = t345;

    // 0x142617bfd: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t346;
    *(uint8_t*)0x7fff001fed9e = t347;
    *(uint8_t*)0x7fff001fed9d = t348;
    *(uint8_t*)0x7fff001fed9c = t349;
    *(uint8_t*)0x7fff001fed9b = t350;
    *(uint8_t*)0x7fff001fed9a = t351;
    *(uint8_t*)0x7fff001fed99 = t352;
    *(uint64_t*)0x7fff001fed98 = v3136;

    // 0x142617c14: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t353;
    *(uint8_t*)0x7fff001fed06 = t354;
    *(uint8_t*)0x7fff001fed05 = t355;
    *(uint8_t*)0x7fff001fed04 = t356;
    *(uint8_t*)0x7fff001fed03 = t357;
    *(uint8_t*)0x7fff001fed02 = t358;
    *(uint8_t*)0x7fff001fed01 = t359;
    *(uint64_t*)0x7fff001fed00 = v3151;

    // 0x142617c23: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0xf7;
    *(uint8_t*)0x7fff001fed0e = 0xc7;
    *(uint8_t*)0x7fff001fed0d = 0xdb;
    *(uint8_t*)0x7fff001fed0c = 0x6e;
    *(uint8_t*)0x7fff001fed0b = 0x13;
    *(uint8_t*)0x7fff001fed0a = 0x34;
    *(uint8_t*)0x7fff001fed09 = 0x61;
    *(uint64_t*)0x7fff001fed08 = v3164;

    // 0x142617c3c: mov dword ptr [r8 + rdx], ebx
    *(uint8_t*)0x173 = t272;
    *(uint8_t*)0x172 = t273;
    *(uint8_t*)0x171 = t274;
    *(uint8_t*)0x170 = t360;
    *(uint32_t*)0x170 = v3133;

    // 0x142617c40: lea r8d, [r14 + 0x18]
    *(bytes<0>*)<sym> = t361;

    // 0x142617c49: and r8d, edx
    *(bytes<0>*)<sym> = t362;

    // 0x142617c52: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = t363;
    *(uint8_t*)0x7fff001fecfe = t364;
    *(uint8_t*)0x7fff001fecfd = t365;
    *(uint8_t*)0x7fff001fecfc = t366;
    *(uint8_t*)0x7fff001fecfb = t367;
    *(uint8_t*)0x7fff001fecfa = t368;
    *(uint8_t*)0x7fff001fecf9 = t369;
    *(uint64_t*)0x7fff001fecf8 = v3149;

    // 0x142617c5f: cmp r8d, 0x18
    *(bytes<0>*)<sym> = t370;

    // 0x142617c66: add edx, ebx
    *(bytes<0>*)<sym> = t371;

    // 0x142617c7c: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t372;

    // 0x142617c86: and r15d, ebx
    *(bytes<0>*)<sym> = t373;

    // 0x142617c89: add r15d, r14d
    *(bytes<0>*)<sym> = t374;

    // 0x142617cef: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3426;

    // 0x142617d30: mov qword ptr [r14 + rbx], rdi
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint64_t*)0x7fff001ff038 = v3426;

    // 0x142617d6b: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0x2c;
    *(uint8_t*)0x7fff001fed3e = 0x17;
    *(uint8_t*)0x7fff001fed3d = 0xf5;
    *(uint8_t*)0x7fff001fed3c = 0xa8;
    *(uint8_t*)0x7fff001fed3b = 0xce;
    *(uint8_t*)0x7fff001fed3a = 0x41;
    *(uint8_t*)0x7fff001fed39 = 0x2c;
    *(uint64_t*)0x7fff001fed38 = v3562;

    // 0x142617d89: mov qword ptr [r14 + rbx], rdi
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v3582;

    // 0x142617d8d: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3582;

    // 0x142617dc8: mov qword ptr [r14 + rbx], rdi
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v3582;

    // 0x142617e0c: mov dword ptr [r8 + rbx], ecx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x0;

    // 0x142617e40: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3036;

    // 0x142617ebe: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2917;

    // 0x142617ec5: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xf0;
    *(uint64_t*)0x7fff001fede8 = v3956;

    // 0x142617f46: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4100;

    // 0x142618022: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t375;
    *(uint8_t*)0x7fff001fee0e = t376;
    *(uint8_t*)0x7fff001fee0d = t377;
    *(uint8_t*)0x7fff001fee0c = t378;
    *(uint8_t*)0x7fff001fee0b = t379;
    *(uint8_t*)0x7fff001fee0a = t380;
    *(uint8_t*)0x7fff001fee09 = t381;
    *(uint64_t*)0x7fff001fee08 = v4357;

    // 0x14261802d: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4384;

    // 0x142618038: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4399;

    // 0x142618042: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x3b;
    *(uint8_t*)0x7fff001fed56 = 0x39;
    *(uint8_t*)0x7fff001fed55 = 0xa6;
    *(uint8_t*)0x7fff001fed54 = 0xda;
    *(uint8_t*)0x7fff001fed53 = 0x48;
    *(uint8_t*)0x7fff001fed52 = 0x69;
    *(uint8_t*)0x7fff001fed51 = 0xce;
    *(uint64_t*)0x7fff001fed50 = v4414;

    // 0x142618094: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x33bdb78f3ef2546f;

    // 0x1426180a4: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4528;

    // 0x14261819b: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4815;

    // 0x1426181be: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t382;
    *(uint8_t*)0x7fff001fee2e = t382;

    // 0x1426181c2: and ecx, esi
    *(bytes<0>*)<sym> = t383;

    // 0x1426181c7: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t384;
    *(uint8_t*)0x7fff001fee16 = t385;
    *(uint8_t*)0x7fff001fee15 = t386;
    *(uint8_t*)0x7fff001fee14 = t387;
    *(uint8_t*)0x7fff001fee13 = t388;
    *(uint8_t*)0x7fff001fee12 = t389;
    *(uint8_t*)0x7fff001fee11 = t390;
    *(uint64_t*)0x7fff001fee10 = v4863;

    // 0x1426181f7: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t391;
    *(uint8_t*)0x7fff001fed5e = t392;
    *(uint8_t*)0x7fff001fed5d = t393;
    *(uint8_t*)0x7fff001fed5c = t394;
    *(uint8_t*)0x7fff001fed5b = t395;
    *(uint8_t*)0x7fff001fed5a = t396;
    *(uint8_t*)0x7fff001fed59 = t397;
    *(uint64_t*)0x7fff001fed58 = v4932;

    // 0x14261828d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xc2;
    *(uint8_t*)0x7fff001fed86 = 0xef;
    *(uint8_t*)0x7fff001fed85 = 0x20;
    *(uint8_t*)0x7fff001fed84 = 0xcc;
    *(uint8_t*)0x7fff001fed83 = 0x8d;
    *(uint8_t*)0x7fff001fed82 = 0xc6;
    *(uint8_t*)0x7fff001fed81 = 0xe6;
    *(uint64_t*)0x7fff001fed80 = v5103;

    // 0x1426182d0: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x9b;
    *(uint8_t*)0x7fff001fed7e = 0xec;
    *(uint8_t*)0x7fff001fed7d = 0x82;
    *(uint8_t*)0x7fff001fed7c = 0x35;
    *(uint8_t*)0x7fff001fed7b = 0x79;
    *(uint8_t*)0x7fff001fed7a = 0x4a;
    *(uint8_t*)0x7fff001fed79 = 0x8;
    *(uint64_t*)0x7fff001fed78 = v5183;

    // 0x1426182e0: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x5f;
    *(uint8_t*)0x7fff001fedc6 = 0x9c;
    *(uint8_t*)0x7fff001fedc5 = 0x38;
    *(uint8_t*)0x7fff001fedc4 = 0xd6;
    *(uint8_t*)0x7fff001fedc3 = 0x5f;
    *(uint8_t*)0x7fff001fedc2 = 0xbe;
    *(uint8_t*)0x7fff001fedc1 = 0x79;
    *(uint64_t*)0x7fff001fedc0 = v2857;

    // 0x1426182f4: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5233;

    // 0x142618343: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xaa;
    *(uint8_t*)0x7fff001fed8e = 0x75;
    *(uint8_t*)0x7fff001fed8d = 0x55;
    *(uint8_t*)0x7fff001fed8c = 0x78;
    *(uint8_t*)0x7fff001fed8b = 0xd;
    *(uint8_t*)0x7fff001fed8a = 0x99;
    *(uint8_t*)0x7fff001fed89 = 0xc4;
    *(uint64_t*)0x7fff001fed88 = v5328;

    // 0x14261835b: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5352;

    // 0x14261838e: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x94;
    *(uint8_t*)0x7fff001fed6e = 0xda;
    *(uint8_t*)0x7fff001fed6d = 0xa3;
    *(uint8_t*)0x7fff001fed6c = 0x34;
    *(uint8_t*)0x7fff001fed6b = 0x4d;
    *(uint8_t*)0x7fff001fed6a = 0x18;
    *(uint8_t*)0x7fff001fed69 = 0x2e;
    *(uint64_t*)0x7fff001fed68 = v5423;

    // 0x1426184b8: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5765;

    // 0x1426184e0: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5799;

    // 0x142618513: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x4c;
    *(uint8_t*)0x7fff001fedf6 = 0x45;
    *(uint8_t*)0x7fff001fedf5 = 0xc8;
    *(uint8_t*)0x7fff001fedf4 = 0x1a;
    *(uint8_t*)0x7fff001fedf3 = 0x9c;
    *(uint8_t*)0x7fff001fedf2 = 0x40;
    *(uint8_t*)0x7fff001fedf1 = 0xe;
    *(uint64_t*)0x7fff001fedf0 = v5870;

    // 0x14261854e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t398;
    *(uint8_t*)0x7fff001fee26 = t399;
    *(uint8_t*)0x7fff001fee25 = t400;
    *(uint8_t*)0x7fff001fee24 = t401;
    *(uint8_t*)0x7fff001fee23 = t402;
    *(uint8_t*)0x7fff001fee22 = t403;
    *(uint8_t*)0x7fff001fee21 = t404;
    *(uint64_t*)0x7fff001fee20 = v5962;

    // 0x142618552: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x142618575: lea eax, [r15 + r8]
    *(bytes<0>*)<sym> = t405;

    // 0x142618598: and ebx, ecx
    *(bytes<0>*)<sym> = t406;

    // 0x14261859a: and eax, ecx
    *(bytes<0>*)<sym> = t406;

    // 0x1426185b0: add r9d, esi
    *(bytes<0>*)<sym> = t407;

    // 0x1426185b5: cmp r10d, ebx
    *(bytes<0>*)<sym> = t408;

    // 0x1426185be: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426185c4: add r9d, edx
    *(bytes<0>*)<sym> = t409;

    // 0x1426185ca: and ebx, ecx
    *(bytes<0>*)<sym> = t410;

    // 0x1426185d5: and r13d, ecx
    *(bytes<0>*)<sym> = t410;

    // 0x1426185fd: cmp r14d, ebx
    *(bytes<0>*)<sym> = t411;

    // 0x142618603: add esi, edx
    *(bytes<0>*)<sym> = t412;

    // 0x142618608: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t413;

    // 0x142618612: and r14d, edx
    *(bytes<0>*)<sym> = t414;

    // 0x142618615: or r14d, ecx
    *(bytes<0>*)<sym> = t415;

    // 0x14261861a: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14261862f: mov qword ptr [rbx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v6329;

    // 0x14261863a: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14261864b: add eax, r11d
    *(bytes<0>*)<sym> = t416;

    // 0x14261864e: add eax, r14d
    *(bytes<0>*)<sym> = t417;

    // 0x14261869d: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6507;

    // 0x1426186e1: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t418;
    *(uint8_t*)0x7fff001fedd6 = t419;
    *(uint8_t*)0x7fff001fedd5 = t420;
    *(uint8_t*)0x7fff001fedd4 = t421;
    *(uint8_t*)0x7fff001fedd3 = t422;
    *(uint8_t*)0x7fff001fedd2 = t423;
    *(uint8_t*)0x7fff001fedd1 = t424;
    *(uint64_t*)0x7fff001fedd0 = v6613;

    // 0x142618786: movzx ecx, cl
    *(bytes<0>*)<sym> = t425;
    *(bytes<0>*)<sym> = t426;

    // 0x142618881: mov qword ptr [r14], r11
    *(uint8_t*)0x7fff001fee47 = t427;
    *(uint8_t*)0x7fff001fee46 = t428;
    *(uint8_t*)0x7fff001fee45 = t429;
    *(uint8_t*)0x7fff001fee44 = t430;
    *(uint8_t*)0x7fff001fee43 = t431;
    *(uint8_t*)0x7fff001fee42 = t432;
    *(uint8_t*)0x7fff001fee41 = t433;
    *(uint64_t*)0x7fff001fee40 = v7080;

    // 0x142618888: mov qword ptr [r14 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t434;
    *(uint8_t*)0x7fff001fee4e = t435;
    *(uint8_t*)0x7fff001fee4d = t436;
    *(uint8_t*)0x7fff001fee4c = t437;
    *(uint8_t*)0x7fff001fee4b = t438;
    *(uint8_t*)0x7fff001fee4a = t439;
    *(uint8_t*)0x7fff001fee49 = t440;
    *(uint64_t*)0x7fff001fee48 = v7095;

    // 0x14261888c: mov qword ptr [r14 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t441;
    *(uint8_t*)0x7fff001fee76 = t442;
    *(uint8_t*)0x7fff001fee75 = t443;
    *(uint8_t*)0x7fff001fee74 = t444;
    *(uint8_t*)0x7fff001fee73 = t445;
    *(uint8_t*)0x7fff001fee72 = t446;
    *(uint8_t*)0x7fff001fee71 = t447;
    *(uint64_t*)0x7fff001fee70 = v6781;

    // 0x142618890: mov qword ptr [r14 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t448;
    *(uint8_t*)0x7fff001feece = t449;
    *(uint8_t*)0x7fff001feecd = t450;
    *(uint8_t*)0x7fff001feecc = t451;
    *(uint8_t*)0x7fff001feecb = t452;
    *(uint8_t*)0x7fff001feeca = t453;
    *(uint8_t*)0x7fff001feec9 = t454;
    *(uint64_t*)0x7fff001feec8 = v6915;

    // 0x142618897: mov qword ptr [r14 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t455;
    *(uint8_t*)0x7fff001fef2e = t456;
    *(uint8_t*)0x7fff001fef2d = t457;
    *(uint8_t*)0x7fff001fef2c = t458;
    *(uint8_t*)0x7fff001fef2b = t459;
    *(uint8_t*)0x7fff001fef2a = t460;
    *(uint8_t*)0x7fff001fef29 = t461;
    *(uint64_t*)0x7fff001fef28 = v7025;

    // 0x1426188b8: mov qword ptr [r14 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7170;

    // 0x1426188fa: mov qword ptr [r14 + 0x150], r12
    *(uint8_t*)0x7fff001fef97 = t462;
    *(uint8_t*)0x7fff001fef96 = t463;
    *(uint8_t*)0x7fff001fef95 = t464;
    *(uint8_t*)0x7fff001fef94 = t465;
    *(uint8_t*)0x7fff001fef93 = t466;
    *(uint8_t*)0x7fff001fef92 = t467;
    *(uint8_t*)0x7fff001fef91 = t468;
    *(uint64_t*)0x7fff001fef90 = v7265;

    // 0x142618a35: mov qword ptr [rdi + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t469;
    *(uint8_t*)0x7fff001fefb6 = t470;
    *(uint8_t*)0x7fff001fefb5 = t471;
    *(uint8_t*)0x7fff001fefb4 = t472;
    *(uint8_t*)0x7fff001fefb3 = t473;
    *(uint8_t*)0x7fff001fefb2 = t474;
    *(uint8_t*)0x7fff001fefb1 = t475;
    *(uint64_t*)0x7fff001fefb0 = v7648;

    // 0x142618aac: mov qword ptr [rdi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t476;
    *(uint8_t*)0x7fff001fefde = t477;
    *(uint8_t*)0x7fff001fefdd = t478;
    *(uint8_t*)0x7fff001fefdc = t479;
    *(uint8_t*)0x7fff001fefdb = t480;
    *(uint8_t*)0x7fff001fefda = t481;
    *(uint8_t*)0x7fff001fefd9 = t482;
    *(uint64_t*)0x7fff001fefd8 = v7805;

    // 0x142618acb: mov qword ptr [rdi + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7838;

    // 0x140407d16: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x7d;
    *(uint64_t*)0x7fff001fee38 = 0x140407d1b;

    // 0x140407d23: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x7d;
    *(uint64_t*)0x7fff001feff8 = 0x140407d27;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t483;
    *(uint8_t*)0x7fff001feff6 = t484;
    *(uint8_t*)0x7fff001feff5 = t485;
    *(uint8_t*)0x7fff001feff4 = t486;
    *(uint8_t*)0x7fff001feff3 = t487;
    *(uint8_t*)0x7fff001feff2 = t488;
    *(uint8_t*)0x7fff001feff1 = t489;
    *(uint64_t*)0x7fff001feff0 = v8119;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t490;
    *(uint8_t*)0x7fff001fefee = t491;
    *(uint8_t*)0x7fff001fefed = t492;
    *(uint8_t*)0x7fff001fefec = t493;
    *(uint8_t*)0x7fff001fefeb = t494;
    *(uint8_t*)0x7fff001fefea = t495;
    *(uint8_t*)0x7fff001fefe9 = t496;
    *(uint64_t*)0x7fff001fefe8 = v8095;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t497;
    *(uint8_t*)0x7fff001fefe6 = t498;
    *(uint8_t*)0x7fff001fefe5 = t499;
    *(uint8_t*)0x7fff001fefe4 = t500;
    *(uint8_t*)0x7fff001fefe3 = t501;
    *(uint8_t*)0x7fff001fefe2 = t502;
    *(uint8_t*)0x7fff001fefe1 = t503;
    *(uint64_t*)0x7fff001fefe0 = v8117;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8093;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t504;
    *(uint8_t*)0x7fff001fefd6 = t505;
    *(uint8_t*)0x7fff001fefd5 = t506;
    *(uint8_t*)0x7fff001fefd4 = t507;
    *(uint8_t*)0x7fff001fefd3 = t508;
    *(uint8_t*)0x7fff001fefd2 = t509;
    *(uint8_t*)0x7fff001fefd1 = t510;
    *(uint64_t*)0x7fff001fefd0 = v8103;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t511;
    *(uint8_t*)0x7fff001fefce = t512;
    *(uint8_t*)0x7fff001fefcd = t513;
    *(uint8_t*)0x7fff001fefcc = t514;
    *(uint8_t*)0x7fff001fefcb = t515;
    *(uint8_t*)0x7fff001fefca = t516;
    *(uint8_t*)0x7fff001fefc9 = t517;
    *(uint64_t*)0x7fff001fefc8 = v8135;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t518;
    *(uint8_t*)0x7fff001fefc6 = t519;
    *(uint8_t*)0x7fff001fefc5 = t520;
    *(uint8_t*)0x7fff001fefc4 = t521;
    *(uint8_t*)0x7fff001fefc3 = t522;
    *(uint8_t*)0x7fff001fefc2 = t523;
    *(uint8_t*)0x7fff001fefc1 = t524;
    *(uint64_t*)0x7fff001fefc0 = v8125;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t525;
    *(uint8_t*)0x7fff001fefbe = t526;
    *(uint8_t*)0x7fff001fefbd = t527;
    *(uint8_t*)0x7fff001fefbc = t528;
    *(uint8_t*)0x7fff001fefbb = t529;
    *(uint8_t*)0x7fff001fefba = t530;
    *(uint8_t*)0x7fff001fefb9 = t531;
    *(uint64_t*)0x7fff001fefb8 = v8133;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t532;
    *(uint8_t*)0x7fff001fef16 = t533;
    *(uint8_t*)0x7fff001fef15 = t534;
    *(uint8_t*)0x7fff001fef14 = t535;
    *(uint8_t*)0x7fff001fef13 = t536;
    *(uint8_t*)0x7fff001fef12 = t537;
    *(uint8_t*)0x7fff001fef11 = t538;
    *(uint64_t*)0x7fff001fef10 = v8139;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427048e75: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = 0x3f;
```
