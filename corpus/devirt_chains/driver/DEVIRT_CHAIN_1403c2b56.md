# Devirtualized pseudocode — chain driver_1403c2b56

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c2b56` |
| seed | `0x1c09b8cb42201d8e` |
| insns_emulated | `4000` |
| expected_insns | `2640` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd24fec` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2477 |
| raw mem_writes | 4760 |
| stmts after lifting | 4795 |
| constant-only writes before fold | 2702 |
| constant-only writes after fold  | 2702 |
| byte-stores coalesced | 308 |
| stmts killed by DCE | 1918 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.26 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd24fee
```

## CSE common sub-expressions

```
    t1 = (v3067 + v3075)
    t2 = (v3124 * v2805)
    t3 = zext<?>(v3130)
    t4 = zext<?>(v3133)
    t5 = zext<?>(v3141)
    t6 = zext<?>(v3144)
    t7 = zext<?>(v3153)
    t8 = (v3179 >> 0x1a)
    t9 = concat(0x0, (((~(v3197) & ~(v3201)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3205)
   t11 = zext<?>(v3210)
   t12 = zext<?>(v3226)
   t13 = (v3227 << 0x1a)
   t14 = (v3154 | v3237)
   t15 = zext<?>(v3251)
   t16 = (v3266 >> 0x34)
   t17 = zext<?>(v3283)
   t18 = concat(extract<63:16>(v3284), (extract<15:0>(v3268) + zext<?>(v3277)))
   t19 = concat(0x0, (((~(v3303) & ~(v3307)) == 1) ? 0x1 : 0x0))
   t20 = concat(0x0, ((v3323 == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v3327)
   t22 = zext<?>(v3335)
   t23 = zext<?>(v3343)
   t24 = (v3344 << 0x34)
   t25 = (v3244 & v3359)
   t26 = (v3361 | v3352)
   t27 = (v3375 - v3368)
   t28 = zext<?>(v3475)
   t29 = zext<?>(v3478)
   t30 = zext<?>(v3486)
   t31 = zext<?>(v3489)
   t32 = zext<?>(v3498)
   t33 = concat(0x0, (((~(v3544) & ~(v3548)) == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v3552)
   t35 = zext<?>(v3569)
   t36 = concat(0x0, ((v3586 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3594)
   t38 = (v3603 << 0x1a)
   t39 = (v3499 | v3605)
   t40 = zext<?>(v3628)
   t41 = concat(0x0, (((~(v3646) & ~(v3650)) == 1) ? 0x1 : 0x0))
   t42 = concat(0x0, ((v3666 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v3670)
   t44 = zext<?>(v3678)
   t45 = concat(0x0, ((v3698 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3702)
   t47 = zext<?>(v3710)
   t48 = zext<?>(v3719)
   t49 = (v3612 & v3359)
   t50 = (v3720 << 0x34)
   t51 = (v3728 | v3735)
   t52 = (v3816 - v3742)
   t53 = concat(extract<63:8>(v3126), 0x0)
   t54 = concat(extract<63:8>(v3126), 0x1)
   t55 = (v4150 ^ v4146)
   t56 = (v4152 * v4146)
   t57 = (v4163 >> 0x3c)
   t58 = (v4172 >> 0x20)
   t59 = (v4174 >> (zext<64>(extract<7:0>(v4165)) & 0x3f))
   t60 = (v4181 ^ v4159)
   t61 = (v4198 * v4146)
   t62 = (v4211 ^ v4209)
   t63 = (v4213 * v4209)
   t64 = (v4224 >> 0x3c)
   t65 = (v4233 >> 0x20)
   t66 = (v4235 >> (zext<64>(extract<7:0>(v4226)) & 0x3f))
   t67 = (v4242 ^ v4220)
   t68 = (v4249 * v4209)
   t69 = (v4256 ^ v4205)
   t70 = (v4304 ^ v4297)
   t71 = concat(0x0, ((v4318 == 0) ? 0x1 : 0x0))
   t72 = (v4335 ^ v4333)
   t73 = (v4337 * v4333)
   t74 = (v4348 >> 0x3c)
   t75 = (v4357 >> 0x20)
   t76 = (v4359 >> (zext<64>(extract<7:0>(v4350)) & 0x3f))
   t77 = (v4366 ^ v4344)
   t78 = (v4373 * v4333)
   t79 = (v4380 ^ v4205)
   t80 = (v4402 ^ v4384)
   t81 = concat(0x0, ((v4416 == 0) ? 0x1 : 0x0))
   t82 = (v4411 | v4313)
   t83 = concat(0x0, ((v4443 == 1) ? 0x1 : 0x0))
   t84 = (v4449 ^ v4447)
   t85 = (v4451 * v4447)
   t86 = (v4462 >> 0x3c)
   t87 = (v4471 >> 0x20)
   t88 = (v4473 >> (zext<64>(extract<7:0>(v4464)) & 0x3f))
   t89 = (v4480 ^ v4458)
   t90 = (v4493 * v4447)
   t91 = (v4500 ^ v4205)
   t92 = concat(0x0, ((v4526 == 0) ? 0x1 : 0x0))
   t93 = concat(0x0, ((v4526 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v4545)
   t95 = (v4190 * v4546)
   t96 = (v4571 - v4553)
   t97 = (v4553 + v4117)
   t98 = (v4631 * v4557)
   t99 = (v4563 - v4639)
  t100 = (v4639 + v4589)
  t101 = (v4691 - v4559)
  t102 = (v4825 - v4589)
  t103 = (v4827 + v4818)
  t104 = (v4808 * v4643)
  t105 = (v4835 - v4843)
  t106 = (v4855 + v4847)
  t107 = (v4843 + v4589)
  t108 = (v4958 + v4693)
  t109 = (v4973 + v4965)
  t110 = (v4985 + v4693)
  t111 = (v5000 + v4992)
  t112 = (v5611 - v5609)
  t113 = (v5609 - v5391)
  t114 = (v6205 + v5621)
  t115 = (v6805 - v6807)
  t116 = (v6959 ^ v6957)
  t117 = (v6961 * v6957)
  t118 = (v6972 >> 0x3c)
  t119 = (v6981 >> 0x20)
  t120 = (v6983 >> (zext<64>(extract<7:0>(v6974)) & 0x3f))
  t121 = (v6990 ^ v6968)
  t122 = (v6997 * v6957)
  t123 = (v7004 ^ v4205)
  t124 = (v7027 + v7019)
  t125 = (v7029 * v4557)
  t126 = (v7043 - v7037)
  t127 = (v7079 + v7037)
  t128 = (v7149 - v7083)
  t129 = (v7189 + v7181)
  t130 = (v7083 + v7305)
  t131 = (v7722 - v7083)
  t132 = (v7780 + v7732)
  t133 = (v7827 - v7083)
  t134 = (v7368 + v7845)
  t135 = (v7837 - v7845)
  t136 = (v7865 + v7857)
  t137 = (v7884 + v7849)
  t138 = (v7915 - v7919)
  t139 = (v7929 + v7921)
  t140 = (v7941 - v7919)
  t141 = (v7973 + v7966)
  t142 = (v8001 + v7993)
  t143 = (v8003 * v8011)
  t144 = (v8025 - v8017)
  t145 = (v8017 + v7919)
  t146 = (v8035 + v7909)
  t147 = (v8051 | v4418)
  t148 = (v8060 | v8053)
  t149 = (v8062 | v8084)
  t150 = (v8043 + v8136)
  t151 = (v8172 - v8174)
  t152 = (v8184 | v7641)
  t153 = (v8176 * v8191)
  t154 = (v8198 + v8174)
  t155 = (v8287 ^ v8283)
  t156 = (v8289 * v8283)
  t157 = (v8300 >> 0x3c)
  t158 = (v8309 >> 0x20)
  t159 = (v8311 >> (zext<64>(extract<7:0>(v8302)) & 0x3f))
  t160 = (v8325 * v8191)
  t161 = zext<?>(v8350)
  t162 = zext<?>(v8358)
  t163 = (v8285 ^ v8363)
  t164 = (v8365 * v8363)
  t165 = (v8376 >> 0x3c)
  t166 = (v8385 >> 0x20)
  t167 = (v8387 >> (zext<64>(extract<7:0>(v8378)) & 0x3f))
  t168 = zext<?>(v8401)
  t169 = zext<?>(v8409)
  t170 = zext<?>(v8414)
  t171 = concat(extract<63:8>(v8415), (extract<7:0>(v8414) ^ 0x9d))
  t172 = concat(extract<63:8>(v8415), ((extract<7:0>(v8414) ^ 0x9d) + 0xda))
  t173 = zext<?>(v8443)
  t174 = (v8685 + v3002)
  t175 = (v8687 - v8236)
  t176 = (v8706 * v8191)
  t177 = (v8714 + v8720)
  t178 = (v9387 - v8236)
  t179 = (v9389 * v8191)
  t180 = (v9397 + v8720)
  t181 = (v9569 * v9571)
  t182 = (v9577 * v9571)
  t183 = (v9583 + v9579)
  t184 = (v9573 + v2963)
  t185 = (v9597 + v9593)
  t186 = (v9613 + v9605)
  t187 = (v9615 + v7888)
  t188 = (v9944 + v9993)
  t189 = (v10044 * v9679)
  t190 = (v10050 & v10031)
  t191 = (v9948 + v10046)
  t192 = (v10059 & v10031)
  t193 = (v10068 + 0x24)
  t194 = (v10070 & v10031)
  t195 = (v10092 >> 0x2a)
  t196 = zext<?>(v10101)
  t197 = concat(0x0, (((~(v10119) & ~(v10123)) == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v10135)
  t199 = (v10136 << 0x2a)
  t200 = (v10144 | v10078)
  t201 = (v10185 - v10151)
  t202 = zext<?>(v10385)
  t203 = (v10405 & v10407)
  t204 = (v10416 + 0x24)
  t205 = (v10418 & v10407)
  t206 = zext<?>(v10458)
  t207 = (v10459 << 0x2a)
  t208 = (v10467 | v10426)
  t209 = (v10535 - v10474)
  t210 = (v10870 ^ v10866)
  t211 = (v10872 * v10866)
  t212 = (v10883 >> 0x3c)
  t213 = (v10892 >> 0x20)
  t214 = (v10894 >> (zext<64>(extract<7:0>(v10885)) & 0x3f))
  t215 = (v10901 ^ v10879)
  t216 = (v10918 * v10866)
  t217 = (v10931 ^ v10929)
  t218 = (v10933 * v10929)
  t219 = (v10944 >> 0x3c)
  t220 = (v10953 >> 0x20)
  t221 = (v10955 >> (zext<64>(extract<7:0>(v10946)) & 0x3f))
  t222 = (v10962 ^ v10940)
  t223 = (v10969 * v10929)
  t224 = (v10976 ^ v10925)
  t225 = (v11024 ^ v11017)
  t226 = concat(0x0, ((v11038 == 0) ? 0x1 : 0x0))
  t227 = (v11055 ^ v11053)
  t228 = (v11057 * v11053)
  t229 = (v11068 >> 0x3c)
  t230 = (v11077 >> 0x20)
  t231 = (v11079 >> (zext<64>(extract<7:0>(v11070)) & 0x3f))
  t232 = (v11086 ^ v11064)
  t233 = (v11099 * v11053)
  t234 = (v11106 ^ v10925)
  t235 = (v11130 ^ v11110)
  t236 = concat(0x0, ((v11144 == 0) ? 0x1 : 0x0))
  t237 = (v11139 | v11033)
  t238 = concat(0x0, ((v11171 == 1) ? 0x1 : 0x0))
  t239 = (v11177 ^ v11175)
  t240 = (v11179 * v11175)
  t241 = (v11190 >> 0x3c)
  t242 = (v11199 >> 0x20)
  t243 = (v11201 >> (zext<64>(extract<7:0>(v11192)) & 0x3f))
  t244 = (v11208 ^ v11186)
  t245 = (v11215 * v11175)
  t246 = (v11222 ^ v11117)
  t247 = concat(0x0, ((v11248 == 0) ? 0x1 : 0x0))
  t248 = concat(0x0, ((v11248 == 1) ? 0x1 : 0x0))
  t249 = zext<?>(v11267)
  t250 = (v10910 * v11275)
  t251 = (v11594 - v11588)
  t252 = (v11588 + v10826)
  t253 = (v11625 + v11621)
  t254 = concat(extract<63:8>(v11275), 0x1)
  t255 = (v11799 - v11588)
  t256 = (v11807 - v11621)
  t257 = (v11823 + v11815)
  t258 = (v11924 * v11967)
  t259 = (v11975 - v11969)
  t260 = (v11959 - v11969)
  t261 = (v11969 + v10826)
  t262 = (v11993 + v12003)
  t263 = (v11985 - v12003)
  t264 = (v12023 + v12015)
  t265 = (v12081 * v11967)
  t266 = (v12150 - v12144)
  t267 = (v12144 + v10826)
  t268 = (v12374 * v12148)
  t269 = (v12382 + v12397)
  t270 = (v11973 - v12382)
  t271 = (v12429 - v12382)
  t272 = (v12399 + v12453)
  t273 = (v12445 - v12453)
  t274 = (v12484 + v12476)
  t275 = (v13009 ^ v13007)
  t276 = (v13011 * v13007)
  t277 = (v13022 >> 0x3c)
  t278 = (v13031 >> 0x20)
  t279 = (v13033 >> (zext<64>(extract<7:0>(v13024)) & 0x3f))
  t280 = (v13040 ^ v13018)
  t281 = (v13047 * v13007)
  t282 = (v13054 ^ v10925)
  t283 = (v13077 + v13069)
  t284 = (v13079 * v12386)
  t285 = (v13312 - v13091)
  t286 = (v13537 - v13091)
  t287 = (v13539 - v13326)
  t288 = (v13610 + v13547)
  t289 = (v13091 + v13793)
  t290 = (v13795 + v13797)
  t291 = (v13797 + v13091)
  t292 = (v13832 - v13824)
  t293 = (v13805 + v13855)
  t294 = (v14030 - v13091)
  t295 = (v14048 - v13326)
  t296 = (v14064 - v13855)
  t297 = (v14080 + v14072)
  t298 = (v13855 + v13824)
  t299 = (v14118 - v14110)
  t300 = (v14185 * v14183)
  t301 = (v14187 + v14191)
  t302 = (v14207 - v14205)
  t303 = (v14175 + v14209)
  t304 = (v14217 * v14225)
  t305 = (v14191 - v14227)
  t306 = (v14239 - v14183)
  t307 = (v14249 * v14183)
  t308 = (v14183 * v14255)
  t309 = (v14257 + v14231)
  t310 = (v14251 + v14231)
  t311 = (v14227 + v14205)
  t312 = (v14332 - v14373)
  t313 = (v14340 - v14373)
  t314 = (v14348 - v14373)
  t315 = (v14356 + v14373)
  t316 = (v14387 - v14413)
  t317 = (v14395 - v14413)
  t318 = (v14403 + v14413)
  t319 = (v14461 + v14453)
  t320 = (v14603 | v11146)
  t321 = (v14612 | v14605)
  t322 = (v14614 | v14377)
  t323 = (v14643 * v14645)
  t324 = (v14645 - v14596)
  t325 = (v14651 * v14641)
  t326 = (v14659 + v14596)
  t327 = (v14704 - v14676)
  t328 = (v14647 - v14676)
  t329 = (v14676 + v14714)
  t330 = (v14718 - v14714)
  t331 = (v14663 | v14411)
  t332 = (v14756 * v14780)
  t333 = (v14809 + v14596)
  t334 = -(v15046)
  t335 = (v15048 * v14225)
  t336 = (v15046 * v15060)
  t337 = (v15062 - v15056)
  t338 = (v15074 + v15056)
  t339 = (v15078 + v15409)
  t340 = -(v15078)
  t341 = (v15421 - v15409)
  t342 = (v15411 + v15460)
  t343 = (v15450 - v15460)
  t344 = (v15413 - v15460)
  t345 = (v15601 ^ v15597)
  t346 = (v15603 * v15597)
  t347 = (v15614 >> 0x3c)
  t348 = (v15623 >> 0x20)
  t349 = (v15625 >> (zext<64>(extract<7:0>(v15616)) & 0x3f))
  t350 = (v15599 ^ v15647)
  t351 = (v15649 * v15647)
  t352 = (v15660 >> 0x3c)
  t353 = (v15669 >> 0x20)
  t354 = (v15671 >> (zext<64>(extract<7:0>(v15662)) & 0x3f))
  t355 = zext<?>(v15685)
  t356 = zext<?>(v15693)
  t357 = zext<?>(v15698)
  t358 = zext<?>(v15706)
  t359 = zext<?>(v15711)
  t360 = concat(extract<63:8>(v15712), (extract<7:0>(v15711) ^ 0xe2))
  t361 = concat(extract<63:8>(v15712), ((extract<7:0>(v15711) ^ 0xe2) + 0x68))
  t362 = zext<?>(v15734)
  t363 = (v15922 * v15924)
  t364 = (v15926 + v15914)
  t365 = (v15949 - v15951)
  t366 = (v15953 * v15924)
  t367 = (v15961 + v15951)
  t368 = (v16115 + v16113)
  t369 = (v16117 * v14641)
  t370 = (v16125 - v16119)
  t371 = (v16145 * v16113)
  t372 = (v16147 + v16115)
  t373 = (v16151 - v16119)
  t374 = (v16119 + v15914)
  t375 = (v16159 - v16141)
  t376 = (v16167 + v16141)
  t377 = (v16220 + v9666)
  t378 = (v16328 + v16320)
  t379 = (v16373 * v15754)
  t380 = -(v16381)
  t381 = (v16385 + v16393)
  t382 = (v16385 - v16397)
  t383 = (v16409 + v16401)
  t384 = (v16401 - v16419)
  t385 = (v16393 + v16423)
  t386 = (v16451 + v16443)
  t387 = (v16465 + v16381)
  t388 = (v16473 + v16397)
  t389 = (v16481 + v16419)
  t390 = (v16513 + v16505)
  t391 = (v16515 + v14143)
  t392 = (v16697 * v16695)
  t393 = (v16703 >> 0x20)
  t394 = (v16712 >> 0x3c)
  t395 = (v16705 >> (zext<64>(extract<7:0>(v16714)) & 0x3f))
  t396 = (v16721 ^ v16699)
  t397 = (v16730 * v16695)
  t398 = (v16737 ^ v16691)
  t399 = (v16693 << 0x30)
  t400 = (v16748 | v16587)
  t401 = (v16762 * v16741)
  t402 = -(v16764)
  t403 = (v16780 * v16741)
  t404 = (v16786 ^ v16691)
  t405 = (v16788 ^ v16782)
  t406 = (v16802 * v16741)
  t407 = (v16808 - v16804)
  t408 = extract<63:56>(v2048)
  t409 = extract<55:48>(v2048)
  t410 = extract<47:40>(v2048)
  t411 = extract<39:32>(v2048)
  t412 = extract<31:24>(v2048)
  t413 = extract<23:16>(v2048)
  t414 = extract<15:8>(v2048)
  t415 = extract<63:56>(v2050)
  t416 = extract<55:48>(v2050)
  t417 = extract<47:40>(v2050)
  t418 = extract<39:32>(v2050)
  t419 = extract<31:24>(v2050)
  t420 = extract<23:16>(v2050)
  t421 = extract<15:8>(v2050)
  t422 = extract<63:56>(v2054)
  t423 = extract<55:48>(v2054)
  t424 = extract<47:40>(v2054)
  t425 = extract<39:32>(v2054)
  t426 = extract<31:24>(v2054)
  t427 = extract<23:16>(v2054)
  t428 = extract<15:8>(v2054)
  t429 = extract<63:56>(v2058)
  t430 = extract<55:48>(v2058)
  t431 = extract<47:40>(v2058)
  t432 = extract<39:32>(v2058)
  t433 = extract<31:24>(v2058)
  t434 = extract<23:16>(v2058)
  t435 = extract<15:8>(v2058)
  t436 = extract<63:56>(v2056)
  t437 = extract<55:48>(v2056)
  t438 = extract<47:40>(v2056)
  t439 = extract<39:32>(v2056)
  t440 = extract<31:24>(v2056)
  t441 = extract<23:16>(v2056)
  t442 = extract<15:8>(v2056)
  t443 = extract<63:56>(v2051)
  t444 = extract<55:48>(v2051)
  t445 = extract<47:40>(v2051)
  t446 = extract<39:32>(v2051)
  t447 = extract<31:24>(v2051)
  t448 = extract<23:16>(v2051)
  t449 = extract<15:8>(v2051)
  t450 = extract<63:56>(v2053)
  t451 = extract<55:48>(v2053)
  t452 = extract<47:40>(v2053)
  t453 = extract<39:32>(v2053)
  t454 = extract<31:24>(v2053)
  t455 = extract<23:16>(v2053)
  t456 = extract<15:8>(v2053)
  t457 = extract<63:56>(v2055)
  t458 = extract<55:48>(v2055)
  t459 = extract<47:40>(v2055)
  t460 = extract<39:32>(v2055)
  t461 = extract<31:24>(v2055)
  t462 = extract<23:16>(v2055)
  t463 = extract<15:8>(v2055)
  t464 = extract<63:56>(v2057)
  t465 = extract<55:48>(v2057)
  t466 = extract<47:40>(v2057)
  t467 = extract<39:32>(v2057)
  t468 = extract<31:24>(v2057)
  t469 = extract<23:16>(v2057)
  t470 = extract<15:8>(v2057)
  t471 = extract<63:56>(v2403)
  t472 = extract<55:48>(v2403)
  t473 = extract<47:40>(v2403)
  t474 = extract<39:32>(v2403)
  t475 = extract<31:24>(v2403)
  t476 = extract<23:16>(v2403)
  t477 = extract<15:8>(v2403)
  t478 = extract<63:56>(v2059)
  t479 = extract<55:48>(v2059)
  t480 = extract<47:40>(v2059)
  t481 = extract<39:32>(v2059)
  t482 = extract<31:24>(v2059)
  t483 = extract<23:16>(v2059)
  t484 = extract<15:8>(v2059)
  t485 = extract<63:56>(v2049)
  t486 = extract<55:48>(v2049)
  t487 = extract<47:40>(v2049)
  t488 = extract<39:32>(v2049)
  t489 = extract<31:24>(v2049)
  t490 = extract<23:16>(v2049)
  t491 = extract<15:8>(v2049)
  t492 = extract<63:56>(v2805)
  t493 = extract<55:48>(v2805)
  t494 = extract<47:40>(v2805)
  t495 = extract<39:32>(v2805)
  t496 = extract<31:24>(v2805)
  t497 = extract<23:16>(v2805)
  t498 = extract<15:8>(v2805)
  t499 = extract<63:56>(v2818)
  t500 = extract<55:48>(v2818)
  t501 = extract<47:40>(v2818)
  t502 = extract<39:32>(v2818)
  t503 = extract<31:24>(v2818)
  t504 = extract<23:16>(v2818)
  t505 = extract<15:8>(v2818)
  t506 = extract<63:56>(v2919)
  t507 = extract<55:48>(v2919)
  t508 = extract<47:40>(v2919)
  t509 = extract<39:32>(v2919)
  t510 = extract<31:24>(v2919)
  t511 = extract<23:16>(v2919)
  t512 = extract<15:8>(v2919)
  t513 = extract<63:56>(v2976)
  t514 = extract<55:48>(v2976)
  t515 = extract<47:40>(v2976)
  t516 = extract<39:32>(v2976)
  t517 = extract<31:24>(v2976)
  t518 = extract<23:16>(v2976)
  t519 = extract<15:8>(v2976)
  t520 = extract<63:56>(v3002)
  t521 = extract<55:48>(v3002)
  t522 = extract<47:40>(v3002)
  t523 = extract<39:32>(v3002)
  t524 = extract<31:24>(v3002)
  t525 = extract<23:16>(v3002)
  t526 = extract<15:8>(v3002)
  t527 = extract<63:56>(v3015)
  t528 = extract<55:48>(v3015)
  t529 = extract<47:40>(v3015)
  t530 = extract<39:32>(v3015)
  t531 = extract<31:24>(v3015)
  t532 = extract<23:16>(v3015)
  t533 = extract<15:8>(v3015)
  t534 = extract<63:56>(v3028)
  t535 = extract<55:48>(v3028)
  t536 = extract<47:40>(v3028)
  t537 = extract<39:32>(v3028)
  t538 = extract<31:24>(v3028)
  t539 = extract<23:16>(v3028)
  t540 = extract<15:8>(v3028)
  t541 = extract<63:56>(v3094)
  t542 = extract<55:48>(v3094)
  t543 = extract<47:40>(v3094)
  t544 = extract<39:32>(v3094)
  t545 = extract<31:24>(v3094)
  t546 = extract<23:16>(v3094)
  t547 = extract<15:8>(v3094)
  t548 = extract<31:0>(v3126)
  t549 = (v3130 & 0x3ffffff)
  t550 = (v3141 + 0x1c)
  t551 = (v3144 & 0x3ffffff)
  t552 = -(v3133)
  t553 = extract<31:0>((v3203 + v3181))
  t554 = (v3205 & 0x3ffffff)
  t555 = (v3153 - v3133)
  t556 = (v3205 + zext<?>(v3220))
  t557 = (v3226 & 0x3ffffff)
  t558 = (v3251 - v3210)
  t559 = extract<31:0>(v3268)
  t560 = -(v3210)
  t561 = (extract<31:0>(v3325) & extract<31:0>(v3203))
  t562 = (v3327 | extract<31:0>(v3309))
  t563 = (v3335 + extract<31:0>(v3286))
  t564 = extract<63:56>(v3126)
  t565 = extract<55:48>(v3126)
  t566 = extract<47:40>(v3126)
  t567 = extract<39:32>(v3126)
  t568 = extract<31:24>(v3126)
  t569 = extract<23:16>(v3126)
  t570 = extract<15:8>(v3126)
  t571 = (v3475 & 0x3ffffff)
  t572 = (v3486 + 0x1c)
  t573 = (v3489 & 0x3ffffff)
  t574 = -(v3478)
  t575 = (extract<31:0>(v3181) + extract<31:0>(v3550))
  t576 = (0x3ffffff & v3552)
  t577 = (v3498 - 0x1c)
  t578 = (v3552 + extract<31:0>(v3592))
  t579 = -(v3569)
  t580 = (v3552 & 0x3ffffff)
  t581 = (extract<31:0>(v3668) & extract<31:0>(v3550))
  t582 = (v3670 | extract<31:0>(v3652))
  t583 = (v3594 & 0x3ffffff)
  t584 = (extract<31:0>(v3700) & extract<31:0>(v3592))
  t585 = (v3702 + v3628)
  t586 = (v3710 + v3678)
  t587 = extract<63:56>(v3742)
  t588 = extract<55:48>(v3742)
  t589 = extract<47:40>(v3742)
  t590 = extract<39:32>(v3742)
  t591 = extract<31:24>(v3742)
  t592 = extract<23:16>(v3742)
  t593 = extract<15:8>(v3742)
  t594 = extract<63:56>(v4205)
  t595 = extract<55:48>(v4205)
  t596 = extract<47:40>(v4205)
  t597 = extract<39:32>(v4205)
  t598 = extract<31:24>(v4205)
  t599 = extract<23:16>(v4205)
  t600 = extract<15:8>(v4205)
  t601 = (v4504 - v4511)
  t602 = (extract<31:0>(v4543) & extract<31:0>(v4445))
  t603 = extract<63:56>(v4557)
  t604 = extract<55:48>(v4557)
  t605 = extract<47:40>(v4557)
  t606 = extract<39:32>(v4557)
  t607 = extract<31:24>(v4545)
  t608 = extract<23:16>(v4545)
  t609 = extract<15:8>(v4545)
  t610 = extract<63:56>(v4676)
  t611 = extract<55:48>(v4676)
  t612 = extract<47:40>(v4676)
  t613 = extract<39:32>(v4676)
  t614 = extract<31:24>(v4676)
  t615 = extract<23:16>(v4676)
  t616 = extract<15:8>(v4676)
  t617 = extract<63:56>(v5621)
  t618 = extract<55:48>(v5621)
  t619 = extract<47:40>(v5621)
  t620 = extract<39:32>(v5621)
  t621 = extract<31:24>(v5621)
  t622 = extract<23:16>(v5621)
  t623 = extract<15:8>(v5621)
  t624 = extract<63:56>(v6817)
  t625 = extract<55:48>(v6817)
  t626 = extract<47:40>(v6817)
  t627 = extract<39:32>(v6817)
  t628 = extract<31:24>(v6817)
  t629 = extract<23:16>(v6817)
  t630 = extract<15:8>(v6817)
  t631 = extract<63:56>(v7888)
  t632 = extract<55:48>(v7888)
  t633 = extract<47:40>(v7888)
  t634 = extract<39:32>(v7888)
  t635 = extract<31:24>(v7888)
  t636 = extract<23:16>(v7888)
  t637 = extract<15:8>(v7888)
  t638 = extract<63:56>(v7896)
  t639 = extract<55:48>(v7896)
  t640 = extract<47:40>(v7896)
  t641 = extract<39:32>(v7896)
  t642 = extract<31:24>(v7896)
  t643 = extract<23:16>(v7896)
  t644 = extract<15:8>(v7896)
  t645 = extract<63:56>(v8140)
  t646 = extract<55:48>(v8140)
  t647 = extract<47:40>(v8140)
  t648 = extract<39:32>(v8140)
  t649 = extract<31:24>(v8140)
  t650 = extract<23:16>(v8140)
  t651 = extract<15:8>(v8140)
  t652 = extract<63:56>(v8191)
  t653 = extract<55:48>(v8191)
  t654 = extract<47:40>(v8191)
  t655 = extract<39:32>(v8191)
  t656 = extract<31:24>(v8191)
  t657 = extract<23:16>(v8191)
  t658 = extract<15:8>(v8191)
  t659 = extract<63:56>(v8213)
  t660 = extract<55:48>(v8213)
  t661 = extract<47:40>(v8213)
  t662 = extract<39:32>(v8213)
  t663 = extract<31:24>(v8213)
  t664 = extract<23:16>(v8213)
  t665 = extract<15:8>(v8213)
  t666 = extract<63:56>(v8331)
  t667 = extract<55:48>(v8331)
  t668 = extract<47:40>(v8331)
  t669 = extract<39:32>(v8331)
  t670 = extract<31:24>(v8331)
  t671 = extract<23:16>(v8331)
  t672 = extract<15:8>(v8331)
  t673 = (extract<31:0>(v8296) ^ extract<31:0>(v8318))
  t674 = (0xcc5974af * v8350)
  t675 = (extract<31:0>(v8372) ^ extract<31:0>(v8394))
  t676 = (0x74adb59d * v8401)
  t677 = (v8409 ^ v8358)
  t678 = extract<31:0>(v8435)
  t679 = extract<63:56>(v8739)
  t680 = extract<55:48>(v8739)
  t681 = extract<47:40>(v8739)
  t682 = extract<39:32>(v8739)
  t683 = extract<31:24>(v8739)
  t684 = extract<23:16>(v8739)
  t685 = extract<15:8>(v8739)
  t686 = extract<63:56>(v8897)
  t687 = extract<55:48>(v8897)
  t688 = extract<47:40>(v8897)
  t689 = extract<39:32>(v8897)
  t690 = extract<31:24>(v8897)
  t691 = extract<23:16>(v8897)
  t692 = extract<15:8>(v8897)
  t693 = extract<63:56>(v9328)
  t694 = extract<55:48>(v9328)
  t695 = extract<47:40>(v9328)
  t696 = extract<39:32>(v9328)
  t697 = extract<31:24>(v9328)
  t698 = extract<23:16>(v9328)
  t699 = extract<15:8>(v9328)
  t700 = extract<63:56>(v9401)
  t701 = extract<55:48>(v9401)
  t702 = extract<47:40>(v9401)
  t703 = extract<39:32>(v9401)
  t704 = extract<31:24>(v9401)
  t705 = extract<23:16>(v9401)
  t706 = extract<15:8>(v9401)
  t707 = extract<63:56>(v9639)
  t708 = extract<55:48>(v9639)
  t709 = extract<47:40>(v9639)
  t710 = extract<39:32>(v9639)
  t711 = extract<31:24>(v9639)
  t712 = extract<23:16>(v9639)
  t713 = extract<15:8>(v9639)
  t714 = extract<63:56>(v9666)
  t715 = extract<55:48>(v9666)
  t716 = extract<47:40>(v9666)
  t717 = extract<39:32>(v9666)
  t718 = extract<31:24>(v9666)
  t719 = extract<23:16>(v9666)
  t720 = extract<15:8>(v9666)
  t721 = extract<63:56>(v9679)
  t722 = extract<55:48>(v9679)
  t723 = extract<47:40>(v9679)
  t724 = extract<39:32>(v9679)
  t725 = extract<31:24>(v9679)
  t726 = extract<23:16>(v9679)
  t727 = extract<15:8>(v9679)
  t728 = extract<63:56>(v9692)
  t729 = extract<55:48>(v9692)
  t730 = extract<47:40>(v9692)
  t731 = extract<39:32>(v9692)
  t732 = extract<31:24>(v9692)
  t733 = extract<23:16>(v9692)
  t734 = extract<15:8>(v9692)
  t735 = extract<63:56>(v9814)
  t736 = extract<55:48>(v9814)
  t737 = extract<47:40>(v9814)
  t738 = extract<39:32>(v9814)
  t739 = extract<31:24>(v9814)
  t740 = extract<23:16>(v9814)
  t741 = extract<15:8>(v9814)
  t742 = extract<63:56>(v9827)
  t743 = extract<55:48>(v9827)
  t744 = extract<47:40>(v9827)
  t745 = extract<39:32>(v9827)
  t746 = extract<31:24>(v9827)
  t747 = extract<23:16>(v9827)
  t748 = extract<15:8>(v9827)
  t749 = extract<63:56>(v9853)
  t750 = extract<55:48>(v9853)
  t751 = extract<47:40>(v9853)
  t752 = extract<39:32>(v9853)
  t753 = extract<31:24>(v9853)
  t754 = extract<23:16>(v9853)
  t755 = extract<15:8>(v9853)
  t756 = extract<63:56>(v9879)
  t757 = extract<55:48>(v9879)
  t758 = extract<47:40>(v9879)
  t759 = extract<39:32>(v9879)
  t760 = extract<31:24>(v9879)
  t761 = extract<23:16>(v9879)
  t762 = extract<15:8>(v9879)
  t763 = extract<63:56>(v9892)
  t764 = extract<55:48>(v9892)
  t765 = extract<47:40>(v9892)
  t766 = extract<39:32>(v9892)
  t767 = extract<31:24>(v9892)
  t768 = extract<23:16>(v9892)
  t769 = extract<15:8>(v9892)
  t770 = extract<63:56>(v9931)
  t771 = extract<55:48>(v9931)
  t772 = extract<47:40>(v9931)
  t773 = extract<39:32>(v9931)
  t774 = extract<31:24>(v9931)
  t775 = extract<23:16>(v9931)
  t776 = extract<15:8>(v9931)
  t777 = extract<63:56>(v10012)
  t778 = extract<55:48>(v10012)
  t779 = extract<47:40>(v10012)
  t780 = extract<39:32>(v10012)
  t781 = extract<31:24>(v10012)
  t782 = extract<23:16>(v10012)
  t783 = extract<15:8>(v10012)
  t784 = (0x1f + extract<31:0>(v10094))
  t785 = (v10035 - v10061)
  t786 = (v10078 - v10061)
  t787 = ((extract<31:0>(v10125) + v10101) + zext<?>(v10129))
  t788 = extract<31:0>(v10094)
  t789 = extract<63:56>(v10046)
  t790 = extract<55:48>(v10046)
  t791 = extract<47:40>(v10046)
  t792 = extract<39:32>(v10046)
  t793 = extract<31:24>(v10046)
  t794 = extract<23:16>(v10046)
  t795 = extract<15:8>(v10046)
  t796 = (v10426 - v10409)
  t797 = (v10385 + zext<?>(v10452))
  t798 = extract<63:56>(v10545)
  t799 = extract<55:48>(v10545)
  t800 = extract<47:40>(v10545)
  t801 = extract<39:32>(v10545)
  t802 = extract<31:24>(v10545)
  t803 = extract<23:16>(v10545)
  t804 = extract<15:8>(v10545)
  t805 = extract<63:56>(v10925)
  t806 = extract<55:48>(v10925)
  t807 = extract<47:40>(v10925)
  t808 = extract<39:32>(v10925)
  t809 = extract<31:24>(v10925)
  t810 = extract<23:16>(v10925)
  t811 = extract<15:8>(v10925)
  t812 = (v11226 - v11233)
  t813 = (extract<31:0>(v11265) & extract<31:0>(v11173))
  t814 = extract<63:56>(v11268)
  t815 = extract<55:48>(v11268)
  t816 = extract<47:40>(v11268)
  t817 = extract<39:32>(v11268)
  t818 = extract<31:24>(v11267)
  t819 = extract<23:16>(v11267)
  t820 = extract<15:8>(v11267)
  t821 = extract<63:56>(v12160)
  t822 = extract<55:48>(v12160)
  t823 = extract<47:40>(v12160)
  t824 = extract<39:32>(v12160)
  t825 = extract<31:24>(v12160)
  t826 = extract<23:16>(v12160)
  t827 = extract<15:8>(v12160)
  t828 = extract<63:56>(v12179)
  t829 = extract<55:48>(v12179)
  t830 = extract<47:40>(v12179)
  t831 = extract<39:32>(v12179)
  t832 = extract<31:24>(v12179)
  t833 = extract<23:16>(v12179)
  t834 = extract<15:8>(v12179)
  t835 = extract<63:56>(v12457)
  t836 = extract<55:48>(v12457)
  t837 = extract<47:40>(v12457)
  t838 = extract<39:32>(v12457)
  t839 = extract<31:24>(v12457)
  t840 = extract<23:16>(v12457)
  t841 = extract<15:8>(v12457)
  t842 = extract<63:56>(v12884)
  t843 = extract<55:48>(v12884)
  t844 = extract<47:40>(v12884)
  t845 = extract<39:32>(v12884)
  t846 = extract<31:24>(v12884)
  t847 = extract<23:16>(v12884)
  t848 = extract<15:8>(v12884)
  t849 = extract<63:56>(v13326)
  t850 = extract<55:48>(v13326)
  t851 = extract<47:40>(v13326)
  t852 = extract<39:32>(v13326)
  t853 = extract<31:24>(v13326)
  t854 = extract<23:16>(v13326)
  t855 = extract<15:8>(v13326)
  t856 = extract<63:56>(v14143)
  t857 = extract<55:48>(v14143)
  t858 = extract<47:40>(v14143)
  t859 = extract<39:32>(v14143)
  t860 = extract<31:24>(v14143)
  t861 = extract<23:16>(v14143)
  t862 = extract<15:8>(v14143)
  t863 = extract<63:56>(v14475)
  t864 = extract<55:48>(v14475)
  t865 = extract<47:40>(v14475)
  t866 = extract<39:32>(v14475)
  t867 = extract<31:24>(v14475)
  t868 = extract<23:16>(v14475)
  t869 = extract<15:8>(v14475)
  t870 = extract<63:56>(v14641)
  t871 = extract<55:48>(v14641)
  t872 = extract<47:40>(v14641)
  t873 = extract<39:32>(v14641)
  t874 = extract<31:24>(v14641)
  t875 = extract<23:16>(v14641)
  t876 = extract<15:8>(v14641)
  t877 = extract<63:56>(v14780)
  t878 = extract<55:48>(v14780)
  t879 = extract<47:40>(v14780)
  t880 = extract<39:32>(v14780)
  t881 = extract<31:24>(v14780)
  t882 = extract<23:16>(v14780)
  t883 = extract<15:8>(v14780)
  t884 = extract<63:56>(v14813)
  t885 = extract<55:48>(v14813)
  t886 = extract<47:40>(v14813)
  t887 = extract<39:32>(v14813)
  t888 = extract<31:24>(v14813)
  t889 = extract<23:16>(v14813)
  t890 = extract<15:8>(v14813)
  t891 = extract<63:56>(v15285)
  t892 = extract<55:48>(v15285)
  t893 = extract<47:40>(v15285)
  t894 = extract<39:32>(v15285)
  t895 = extract<31:24>(v15285)
  t896 = extract<23:16>(v15285)
  t897 = extract<15:8>(v15285)
  t898 = extract<63:56>(v15298)
  t899 = extract<55:48>(v15298)
  t900 = extract<47:40>(v15298)
  t901 = extract<39:32>(v15298)
  t902 = extract<31:24>(v15298)
  t903 = extract<23:16>(v15298)
  t904 = extract<15:8>(v15298)
  t905 = extract<63:56>(v14746)
  t906 = extract<55:48>(v14746)
  t907 = extract<47:40>(v14746)
  t908 = extract<39:32>(v14746)
  t909 = extract<31:24>(v14746)
  t910 = extract<23:16>(v14746)
  t911 = extract<15:8>(v14746)
  t912 = extract<63:56>(v15322)
  t913 = extract<55:48>(v15322)
  t914 = extract<47:40>(v15322)
  t915 = extract<39:32>(v15322)
  t916 = extract<31:24>(v15322)
  t917 = extract<23:16>(v15322)
  t918 = extract<15:8>(v15322)
  t919 = extract<63:56>(v15018)
  t920 = extract<55:48>(v15018)
  t921 = extract<47:40>(v15018)
  t922 = extract<39:32>(v15018)
  t923 = extract<31:24>(v15018)
  t924 = extract<23:16>(v15018)
  t925 = extract<15:8>(v15018)
  t926 = extract<63:56>(v15514)
  t927 = extract<55:48>(v15514)
  t928 = extract<47:40>(v15514)
  t929 = extract<39:32>(v15514)
  t930 = extract<31:24>(v15514)
  t931 = extract<23:16>(v15514)
  t932 = extract<15:8>(v15514)
  t933 = (extract<31:0>(v15610) ^ extract<31:0>(v15632))
  t934 = (0x19cc52a7 * v15685)
  t935 = (extract<31:0>(v15656) ^ extract<31:0>(v15678))
  t936 = (0x25b918e3 * v15698)
  t937 = (v15706 ^ v15693)
  t938 = extract<31:0>(v15726)
  t939 = extract<63:56>(v15930)
  t940 = extract<55:48>(v15930)
  t941 = extract<47:40>(v15930)
  t942 = extract<39:32>(v15930)
  t943 = extract<31:24>(v15930)
  t944 = extract<23:16>(v15930)
  t945 = extract<15:8>(v15930)
  t946 = extract<63:56>(v15965)
  t947 = extract<55:48>(v15965)
  t948 = extract<47:40>(v15965)
  t949 = extract<39:32>(v15965)
  t950 = extract<31:24>(v15965)
  t951 = extract<23:16>(v15965)
  t952 = extract<15:8>(v15965)
  t953 = extract<63:56>(v16197)
  t954 = extract<55:48>(v16197)
  t955 = extract<47:40>(v16197)
  t956 = extract<39:32>(v16197)
  t957 = extract<31:24>(v16197)
  t958 = extract<23:16>(v16197)
  t959 = extract<15:8>(v16197)
  t960 = extract<63:56>(v16338)
  t961 = extract<55:48>(v16338)
  t962 = extract<47:40>(v16338)
  t963 = extract<39:32>(v16338)
  t964 = extract<31:24>(v16338)
  t965 = extract<23:16>(v16338)
  t966 = extract<15:8>(v16338)
  t967 = extract<63:56>(v16577)
  t968 = extract<55:48>(v16577)
  t969 = extract<47:40>(v16577)
  t970 = extract<39:32>(v16577)
  t971 = extract<31:24>(v16577)
  t972 = extract<23:16>(v16577)
  t973 = extract<15:8>(v16577)
  t974 = extract<63:56>(v16609)
  t975 = extract<55:48>(v16609)
  t976 = extract<47:40>(v16609)
  t977 = extract<39:32>(v16609)
  t978 = extract<31:24>(v16609)
  t979 = extract<23:16>(v16609)
  t980 = extract<15:8>(v16609)
  t981 = extract<63:56>(v16607)
  t982 = extract<55:48>(v16607)
  t983 = extract<47:40>(v16607)
  t984 = extract<39:32>(v16607)
  t985 = extract<31:24>(v16607)
  t986 = extract<23:16>(v16607)
  t987 = extract<15:8>(v16607)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1413e7ca9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1419c1507: mov rbp, rsp
    rbp = v2770;

    // 0x1419c1511: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1419c151c: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x1419c1528: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1419c1540: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1419c1548: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1419c1574: mov r13, rsi
    r13 = v2885;

    // 0x1419c1581: mov rax, rdx
    rax = v2891;

    // 0x1419c1594: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1419c159d: imul rsi, r13
    rsi = v2911;

    // 0x1419c15ab: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1419c15ba: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1419c15c9: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1419c15d8: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1419c15e7: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1419c15f3: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1419c161d: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1419c1647: add rsi, rax
    rsi = t1;

    // 0x1419c1666: imul r15, rdi
    r15 = t2;

    // 0x1419c166a: lea eax, [r8 + r15]
    rax = t3;

    // 0x1419c166e: and eax, esi
    rax = t4;

    // 0x1419c1670: lea ecx, [r8 + r15]
    rcx = t5;

    // 0x1419c1674: add ecx, 0x1c
    rcx = t6;

    // 0x1419c1677: and ecx, esi
    rcx = t7;

    // 0x1419c1679: mov r9, r8
    r9 = v3071;

    // 0x1419c1685: mov rdi, r15
    rdi = v3126;

    // 0x1419c1688: shr rdi, 0x1a
    rdi = t8;

    // 0x1419c1692: seta r10b
    r10 = t9;

    // 0x1419c1696: lea r11d, [r10 + rdi]
    r11 = t10;

    // 0x1419c169a: lea r14d, [r11 + r9]
    r14 = t10;

    // 0x1419c169e: and r14d, esi
    r14 = t11;

    // 0x1419c16a3: adc r9d, r11d
    r9 = t12;

    // 0x1419c16a6: mov eax, r9d
    rax = t12;

    // 0x1419c16a9: shl r9, 0x1a
    r9 = t13;

    // 0x1419c16ad: or rcx, r9
    rcx = t14;

    // 0x1419c16b0: and eax, esi
    rax = t15;

    // 0x1419c16b6: mov r9, r15
    r9 = v3126;

    // 0x1419c16b9: shr r9, 0x34
    r9 = t16;

    // 0x1419c16c0: mov eax, r9d
    rax = t17;

    // 0x1419c16c3: adc ax, r8w
    rax = t18;

    // 0x1419c16cd: seta r8b
    r8 = t19;

    // 0x1419c16da: sete bl
    rbx = t20;

    // 0x1419c16dd: and ebx, r10d
    rbx = t21;

    // 0x1419c16e0: or ebx, r8d
    rbx = t22;

    // 0x1419c16e3: add ebx, eax
    rbx = t23;

    // 0x1419c16e5: shl rbx, 0x34
    rbx = t24;

    // 0x1419c16f3: and rcx, r8
    rcx = t25;

    // 0x1419c16f6: or rcx, rbx
    rcx = t26;

    // 0x1419c1700: sub rax, rcx
    rax = t27;

    // 0x1419c1703: mov r11, r13
    r11 = v2887;

    // 0x1419c170a: imul rax, r13
    rax = v3377;

    // 0x1419c1730: imul r10, r11
    r10 = v3423;

    // 0x1419c1754: lea r11d, [rcx + r15]
    r11 = t28;

    // 0x1419c1758: and r11d, esi
    r11 = t29;

    // 0x1419c175b: lea edx, [rcx + r15]
    rdx = t30;

    // 0x1419c175f: add edx, 0x1c
    rdx = t31;

    // 0x1419c1762: and edx, esi
    rdx = t32;

    // 0x1419c1764: mov r10, rcx
    r10 = v3453;

    // 0x1419c177a: seta bl
    rbx = t33;

    // 0x1419c177d: add edi, ebx
    rdi = t34;

    // 0x1419c177f: add r10d, edi
    r10 = t34;

    // 0x1419c1782: and esi, r10d
    rsi = t35;

    // 0x1419c178b: setb r11b
    r11 = t36;

    // 0x1419c178f: add r10d, r11d
    r10 = t37;

    // 0x1419c1792: mov rax, r10
    rax = v3595;

    // 0x1419c1795: shl rax, 0x1a
    rax = t38;

    // 0x1419c1799: or rdx, rax
    rdx = t39;

    // 0x1419c179c: mov rax, rcx
    rax = v3453;

    // 0x1419c17a3: add eax, r9d
    rax = t40;

    // 0x1419c17ac: seta r9b
    r9 = t41;

    // 0x1419c17b8: sete sil
    rsi = t42;

    // 0x1419c17bc: and esi, ebx
    rsi = t43;

    // 0x1419c17be: or esi, r9d
    rsi = t44;

    // 0x1419c17ca: sete dil
    rdi = t45;

    // 0x1419c17ce: and edi, r11d
    rdi = t46;

    // 0x1419c17d1: add edi, eax
    rdi = t47;

    // 0x1419c17d3: add edi, esi
    rdi = t48;

    // 0x1419c17d5: and rdx, r8
    rdx = t49;

    // 0x1419c17d8: shl rdi, 0x34
    rdi = t50;

    // 0x1419c17dc: or rdx, rdi
    rdx = t51;

    // 0x1419c17ff: mov rcx, rax
    rcx = v3762;

    // 0x1419c1822: sub rsi, rdx
    rsi = t52;

    // 0x1419c1825: imul rsi, qword ptr [rbp - 0x28]
    rsi = v3818;

    // 0x1419c184a: mov rdx, rcx
    rdx = v3777;

    // 0x1419c185e: seta r15b
    r15 = t53;

    // 0x1419c18bb: sete r15b
    r15 = t54;

    // 0x1419c18bf: and r15b, r11b
    r15 = t53;

    // 0x1419c18c2: or r15b, al
    r15 = t53;

    // 0x1419c18c5: add r15b, dil
    r15 = t53;

    // 0x1419c18d2: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2844;

    // 0x1419c18f4: mov r13, qword ptr [rbp - 0x90]
    r13 = v3126;

    // 0x1419c18fb: mov r12, r13
    r12 = v4148;

    // 0x1419c18fe: xor r12, r9
    r12 = t55;

    // 0x1419c1901: imul r12, r9
    r12 = t56;

    // 0x1419c1905: mov rcx, r12
    rcx = v4159;

    // 0x1419c1908: shr rcx, 0x3c
    rcx = t57;

    // 0x1419c190c: mov rdx, r12
    rdx = v4159;

    // 0x1419c190f: shr rdx, 0x20
    rdx = t58;

    // 0x1419c1913: shr rdx, cl
    rdx = t59;

    // 0x1419c1923: xor rdx, r12
    rdx = t60;

    // 0x1419c1926: imul rdx, r9
    rdx = t61;

    // 0x1419c1934: mov r9, r13
    r9 = v4148;

    // 0x1419c1937: xor r9, rax
    r9 = t62;

    // 0x1419c193a: imul r9, rax
    r9 = t63;

    // 0x1419c193e: mov rcx, r9
    rcx = v4220;

    // 0x1419c1941: shr rcx, 0x3c
    rcx = t64;

    // 0x1419c1945: mov r12, r9
    r12 = v4220;

    // 0x1419c1948: shr r12, 0x20
    r12 = t65;

    // 0x1419c194c: shr r12, cl
    r12 = t66;

    // 0x1419c194f: xor r12, r9
    r12 = t67;

    // 0x1419c1952: imul r12, rax
    r12 = t68;

    // 0x1419c1966: xor r12, rdx
    r12 = t69;

    // 0x1419c1975: xor r10, r12
    r10 = t70;

    // 0x1419c1978: setne al
    rax = t71;

    // 0x1419c1989: mov r9, r13
    r9 = v4148;

    // 0x1419c198c: xor r9, rax
    r9 = t72;

    // 0x1419c198f: imul r9, rax
    r9 = t73;

    // 0x1419c1993: mov rcx, r9
    rcx = v4344;

    // 0x1419c1996: shr rcx, 0x3c
    rcx = t74;

    // 0x1419c199a: mov r14, r9
    r14 = v4344;

    // 0x1419c199d: shr r14, 0x20
    r14 = t75;

    // 0x1419c19a1: shr r14, cl
    r14 = t76;

    // 0x1419c19a4: xor r14, r9
    r14 = t77;

    // 0x1419c19a7: imul r14, rax
    r14 = t78;

    // 0x1419c19ab: xor r14, rdx
    r14 = t79;

    // 0x1419c19be: xor rax, r14
    rax = t80;

    // 0x1419c19c1: setne cl
    rcx = t81;

    // 0x1419c19ce: or rax, r10
    rax = t82;

    // 0x1419c19d1: sete r9b
    r9 = t83;

    // 0x1419c19df: mov r10, r13
    r10 = v4148;

    // 0x1419c19e2: xor r10, rax
    r10 = t84;

    // 0x1419c19e5: imul r10, rax
    r10 = t85;

    // 0x1419c19e9: mov rcx, r10
    rcx = v4458;

    // 0x1419c19ec: shr rcx, 0x3c
    rcx = t86;

    // 0x1419c19f0: mov r14, r10
    r14 = v4458;

    // 0x1419c19f3: shr r14, 0x20
    r14 = t87;

    // 0x1419c19f7: shr r14, cl
    r14 = t88;

    // 0x1419c19fa: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3742;

    // 0x1419c1a01: xor r14, r10
    r14 = t89;

    // 0x1419c1a04: imul r14, rax
    r14 = t90;

    // 0x1419c1a08: xor r14, rdx
    r14 = t91;

    // 0x1419c1a1a: setne cl
    rcx = t92;

    // 0x1419c1a29: sete al
    rax = t93;

    // 0x1419c1a2c: and eax, r9d
    rax = t94;

    // 0x1419c1a2f: imul r8, rax
    r8 = t95;

    // 0x1419c1a33: mov rsi, rax
    rsi = v4546;

    // 0x1419c1a3d: mov rax, r10
    rax = v4559;

    // 0x1419c1a43: mov rcx, rax
    rcx = v4563;

    // 0x1419c1a46: sub rcx, r8
    rcx = t96;

    // 0x1419c1a49: add r8, r11
    r8 = t97;

    // 0x1419c1a4c: mov r14, r11
    r14 = v4117;

    // 0x1419c1a4f: mov r11, qword ptr [rbp - 0x28]
    r11 = v2887;

    // 0x1419c1a53: imul rcx, r11
    rcx = v4573;

    // 0x1419c1a6c: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2846;

    // 0x1419c1a83: imul rdx, rsi
    rdx = t98;

    // 0x1419c1a87: mov r9, rsi
    r9 = v4557;

    // 0x1419c1a8e: sub rax, rdx
    rax = t99;

    // 0x1419c1a91: add rdx, r14
    rdx = t100;

    // 0x1419c1a94: imul rax, r11
    rax = v4656;

    // 0x1419c1a98: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3028;

    // 0x1419c1aa0: mov r8, qword ptr [rbp - 0x108]
    r8 = v3002;

    // 0x1419c1aa7: mov rcx, r8
    rcx = v4689;

    // 0x1419c1aaa: sub rcx, r10
    rcx = t101;

    // 0x1419c1aad: mov r15, r10
    r15 = v4559;

    // 0x1419c1ab0: mov rax, r11
    rax = v4591;

    // 0x1419c1ab3: mov r10, r11
    r10 = v4591;

    // 0x1419c1ab6: imul rax, rcx
    rax = v4693;

    // 0x1419c1ac7: mov r11, rbx
    r11 = v4612;

    // 0x1419c1b2c: mov rsi, r8
    rsi = v4689;

    // 0x1419c1b2f: sub rsi, r14
    rsi = t102;

    // 0x1419c1b32: add rsi, rdx
    rsi = t103;

    // 0x1419c1b35: imul rax, r9
    rax = t104;

    // 0x1419c1b39: sub rsi, rax
    rsi = t105;

    // 0x1419c1b46: add rdx, rsi
    rdx = t106;

    // 0x1419c1b87: imul r8, r10
    r8 = v4901;

    // 0x1419c1b8e: add rax, r14
    rax = t107;

    // 0x1419c1b91: mov r8, r14
    r8 = v4589;

    // 0x1419c1b94: imul rdx, r10
    rdx = v4857;

    // 0x1419c1ba9: add rdx, rcx
    rdx = t108;

    // 0x1419c1bb6: add rax, rdx
    rax = t109;

    // 0x1419c1bc6: add rdx, rcx
    rdx = t110;

    // 0x1419c1bd3: add rsi, rdx
    rsi = t111;

    // 0x1419c1be3: mov r15, qword ptr [rbp - 0x38]
    r15 = v2844;

    // 0x1419c1bfe: mov r10, rcx
    r10 = v5037;

    // 0x1419c1c01: mov rbx, rcx
    rbx = v5037;

    // 0x1419c1c04: xor r10, r9
    r10 = v5039;

    // 0x1419c1c0b: mov rcx, r10
    rcx = v5052;

    // 0x1419c1c12: mov r14, r10
    r14 = v5052;

    // 0x1419c1c3a: mov r9, rbx
    r9 = v5043;

    // 0x1419c1c3d: xor r9, r8
    r9 = v5102;

    // 0x1419c1c44: mov rcx, r9
    rcx = v5113;

    // 0x1419c1c4b: mov r10, r9
    r10 = v5113;

    // 0x1419c1c5f: mov r12, r14
    r12 = v5098;

    // 0x1419c1c79: mov r10, rbx
    r10 = v5043;

    // 0x1419c1c7c: mov r14, rbx
    r14 = v5043;

    // 0x1419c1c86: xor r10, r9
    r10 = v5171;

    // 0x1419c1c8d: mov rcx, r10
    rcx = v5195;

    // 0x1419c1c94: mov rbx, r10
    rbx = v5195;

    // 0x1419c1ca8: mov r13, r12
    r13 = v5160;

    // 0x1419c1cbc: mov r9, qword ptr [rbp - 0x28]
    r9 = v2887;

    // 0x1419c1cc0: imul rax, r9
    rax = v4975;

    // 0x1419c1cc4: mov r10, r11
    r10 = v4720;

    // 0x1419c1cd6: imul rsi, r9
    rsi = v5002;

    // 0x1419c1cda: mov r11, r9
    r11 = v5264;

    // 0x1419c1cf1: or rcx, r8
    rcx = v5164;

    // 0x1419c1d0c: mov r10, r14
    r10 = v5175;

    // 0x1419c1d0f: xor r10, r8
    r10 = v5337;

    // 0x1419c1d16: mov rcx, r10
    rcx = v5348;

    // 0x1419c1d1d: mov r14, r10
    r14 = v5348;

    // 0x1419c1d36: mov r9, rcx
    r9 = v5377;

    // 0x1419c1d5d: mov rax, r15
    rax = v5019;

    // 0x1419c1d7c: imul rdi, rax
    rdi = v5083;

    // 0x1419c1d83: imul rcx, r11
    rcx = v5491;

    // 0x1419c1d95: mov rsi, rax
    rsi = v5503;

    // 0x1419c1d98: mov r11, rax
    r11 = v5503;

    // 0x1419c1d9b: xor rsi, rdx
    rsi = v5505;

    // 0x1419c1da2: mov rcx, rsi
    rcx = v5518;

    // 0x1419c1da9: mov r14, rsi
    r14 = v5518;

    // 0x1419c1dc4: mov rsi, rax
    rsi = v5503;

    // 0x1419c1dc7: xor rsi, rdx
    rsi = v5558;

    // 0x1419c1dce: mov rcx, rsi
    rcx = v5569;

    // 0x1419c1dd5: mov rdi, rsi
    rdi = v5569;

    // 0x1419c1de6: mov rax, qword ptr [rbp - 0x18]
    rax = v3015;

    // 0x1419c1df1: sub r10, rax
    r10 = t112;

    // 0x1419c1df4: sub rax, r9
    rax = t113;

    // 0x1419c1e1d: mov rdi, r11
    rdi = v5509;

    // 0x1419c1e20: xor rdi, rsi
    rdi = v5672;

    // 0x1419c1e27: mov rcx, rdi
    rcx = v5683;

    // 0x1419c1e2e: mov r8, rdi
    r8 = v5683;

    // 0x1419c1e65: mov r8, r11
    r8 = v5509;

    // 0x1419c1e68: xor r8, rdi
    r8 = v5759;

    // 0x1419c1e6f: mov rcx, r8
    rcx = v5770;

    // 0x1419c1e76: mov r9, r8
    r9 = v5770;

    // 0x1419c1eb4: mov r8, r11
    r8 = v5509;

    // 0x1419c1eb7: xor r8, rdi
    r8 = v5865;

    // 0x1419c1ebe: mov rcx, r8
    rcx = v5876;

    // 0x1419c1ec5: mov rsi, r8
    rsi = v5876;

    // 0x1419c1ecc: shr rsi, cl
    rsi = v5891;

    // 0x1419c1ee0: mov r8, r11
    r8 = v5509;

    // 0x1419c1ee3: mov r13, r11
    r13 = v5509;

    // 0x1419c1ee6: xor r8, rdi
    r8 = v5916;

    // 0x1419c1eed: mov rcx, r8
    rcx = v5929;

    // 0x1419c1ef4: mov rax, r8
    rax = v5929;

    // 0x1419c1f08: mov r11, rax
    r11 = v5965;

    // 0x1419c1f2a: mov r8, r13
    r8 = v5920;

    // 0x1419c1f2d: xor r8, rsi
    r8 = v6003;

    // 0x1419c1f34: mov rcx, r8
    rcx = v6014;

    // 0x1419c1f3b: mov r9, r8
    r9 = v6014;

    // 0x1419c1f68: or rsi, rdi
    rsi = v5987;

    // 0x1419c1f75: mov r8, r13
    r8 = v5920;

    // 0x1419c1f78: xor r8, rdi
    r8 = v6099;

    // 0x1419c1f7f: mov rcx, r8
    rcx = v6110;

    // 0x1419c1f86: mov r9, r8
    r9 = v6110;

    // 0x1419c1faf: or rcx, rsi
    rcx = v6092;

    // 0x1419c1fbd: imul r12, r10
    r12 = v5613;

    // 0x1419c1fcb: mov rdi, r13
    rdi = v5920;

    // 0x1419c1fce: xor rdi, rsi
    rdi = v6209;

    // 0x1419c1fd5: mov rcx, rdi
    rcx = v6220;

    // 0x1419c1fdc: mov rdx, rdi
    rdx = v6220;

    // 0x1419c1fe6: add r12, qword ptr [rbp - 0x18]
    r12 = t114;

    // 0x1419c1ffb: mov rdi, r13
    rdi = v5920;

    // 0x1419c1ffe: xor rdi, rsi
    rdi = v6268;

    // 0x1419c2005: mov rcx, rdi
    rcx = v6279;

    // 0x1419c200c: mov r8, rdi
    r8 = v6279;

    // 0x1419c202d: mov r9, rcx
    r9 = v6328;

    // 0x1419c2041: mov rdi, r13
    rdi = v5920;

    // 0x1419c2044: xor rdi, rsi
    rdi = v6348;

    // 0x1419c204b: mov rcx, rdi
    rcx = v6359;

    // 0x1419c2052: mov rdx, rdi
    rdx = v6359;

    // 0x1419c2074: mov rdi, r13
    rdi = v5920;

    // 0x1419c2077: xor rdi, rsi
    rdi = v6413;

    // 0x1419c207e: mov rcx, rdi
    rcx = v6424;

    // 0x1419c2085: mov r8, rdi
    r8 = v6424;

    // 0x1419c20d9: mov r9, qword ptr [rbp - 0x68]
    r9 = v3453;

    // 0x1419c20dd: mov rdx, r9
    rdx = v6546;

    // 0x1419c20e0: xor rdx, rdi
    rdx = v6544;

    // 0x1419c20e7: mov rcx, rdx
    rcx = v6557;

    // 0x1419c20ee: mov rsi, rdx
    rsi = v6557;

    // 0x1419c2105: mov r11, r9
    r11 = v6546;

    // 0x1419c2108: xor r11, r8
    r11 = v6593;

    // 0x1419c210f: mov rcx, r11
    rcx = v6604;

    // 0x1419c2116: mov rdx, r11
    rdx = v6604;

    // 0x1419c2138: mov r8, r9
    r8 = v6546;

    // 0x1419c213b: xor r8, rdi
    r8 = v6655;

    // 0x1419c2142: mov rcx, r8
    rcx = v6666;

    // 0x1419c2149: mov r11, r8
    r11 = v6666;

    // 0x1419c2181: mov r8, r9
    r8 = v6546;

    // 0x1419c2184: xor r8, rdi
    r8 = v6732;

    // 0x1419c218b: mov rcx, r8
    rcx = v6743;

    // 0x1419c2192: mov r11, r8
    r11 = v6743;

    // 0x1419c21b3: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2887;

    // 0x1419c21b7: imul r12, rbx
    r12 = v6249;

    // 0x1419c21bb: mov r8, qword ptr [rbp - 0x20]
    r8 = v2919;

    // 0x1419c21c6: sub r8, rax
    r8 = t115;

    // 0x1419c21c9: imul r8, rbx
    r8 = v6809;

    // 0x1419c21d1: mov rax, qword ptr [rbp - 0x10]
    rax = v2846;

    // 0x1419c21f9: xor r9, rsi
    r9 = v6867;

    // 0x1419c2200: mov rcx, r9
    rcx = v6876;

    // 0x1419c2207: mov r8, r9
    r8 = v6876;

    // 0x1419c2232: mov r8, rcx
    r8 = v6937;

    // 0x1419c2246: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3126;

    // 0x1419c224d: xor rsi, rdx
    rsi = t116;

    // 0x1419c2250: imul rsi, rdx
    rsi = t117;

    // 0x1419c2254: mov rcx, rsi
    rcx = v6968;

    // 0x1419c2257: shr rcx, 0x3c
    rcx = t118;

    // 0x1419c225b: mov rdi, rsi
    rdi = v6968;

    // 0x1419c225e: shr rdi, 0x20
    rdi = t119;

    // 0x1419c2262: shr rdi, cl
    rdi = t120;

    // 0x1419c2265: xor rdi, rsi
    rdi = t121;

    // 0x1419c2268: imul rdi, rdx
    rdi = t122;

    // 0x1419c226c: xor rdi, qword ptr [rbp - 0x60]
    rdi = t123;

    // 0x1419c2274: sub rdi, r10
    rdi = v7008;

    // 0x1419c2281: add rcx, rdi
    rcx = t124;

    // 0x1419c2284: imul rcx, qword ptr [rbp - 0x40]
    rcx = t125;

    // 0x1419c2293: sub r11, r10
    r11 = v7041;

    // 0x1419c2296: sub r11, rcx
    r11 = t126;

    // 0x1419c22a1: imul r11, rdx
    r11 = v7051;

    // 0x1419c22a5: add r11, rcx
    r11 = t127;

    // 0x1419c22b2: mov rsi, r13
    rsi = v5920;

    // 0x1419c22b5: xor rsi, rdx
    rsi = v7091;

    // 0x1419c22bc: mov rcx, rsi
    rcx = v7102;

    // 0x1419c22c3: mov rax, rsi
    rax = v7102;

    // 0x1419c22ca: shr rax, cl
    rax = v7117;

    // 0x1419c22d7: sub rax, r10
    rax = v7142;

    // 0x1419c22da: mov rbx, r10
    rbx = v7015;

    // 0x1419c22e8: sub rax, r11
    rax = t128;

    // 0x1419c22f5: add rdi, rax
    rdi = t129;

    // 0x1419c2302: mov rdx, r13
    rdx = v5920;

    // 0x1419c2305: xor rdx, r9
    rdx = v7199;

    // 0x1419c230c: mov rcx, rdx
    rcx = v7210;

    // 0x1419c2313: mov rax, rdx
    rax = v7210;

    // 0x1419c232a: mov rdx, r13
    rdx = v5920;

    // 0x1419c232d: mov r10, r13
    r10 = v5920;

    // 0x1419c2330: xor rdx, r8
    rdx = v7246;

    // 0x1419c2337: mov rcx, rdx
    rcx = v7259;

    // 0x1419c233e: mov rsi, rdx
    rsi = v7259;

    // 0x1419c2353: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2792;

    // 0x1419c235a: add rdx, rbx
    rdx = v7303;

    // 0x1419c2364: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5746;

    // 0x1419c236e: mov r9, qword ptr [rbp - 0x28]
    r9 = v2887;

    // 0x1419c2383: lea r8, [r11 + rdx]
    r8 = t130;

    // 0x1419c2387: add r8, rdi
    r8 = v7366;

    // 0x1419c23b8: mov r14, r10
    r14 = v7250;

    // 0x1419c23bb: xor r14, rax
    r14 = v7417;

    // 0x1419c23c2: mov rcx, r14
    rcx = v7428;

    // 0x1419c23c9: mov r9, r14
    r9 = v7428;

    // 0x1419c23d3: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v6328;

    // 0x1419c23da: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6529;

    // 0x1419c241a: mov r9, r10
    r9 = v7250;

    // 0x1419c241d: mov r12, r10
    r12 = v7250;

    // 0x1419c2427: xor r9, rax
    r9 = v7520;

    // 0x1419c242e: mov rcx, r9
    rcx = v7544;

    // 0x1419c2435: mov r10, r9
    r10 = v7544;

    // 0x1419c243f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6817;

    // 0x1419c2471: mov rbx, rax
    rbx = v7634;

    // 0x1419c247e: mov rdx, r12
    rdx = v7524;

    // 0x1419c2481: xor rdx, rax
    rdx = v7643;

    // 0x1419c2488: mov rcx, rdx
    rcx = v7654;

    // 0x1419c248f: mov rsi, rdx
    rsi = v7654;

    // 0x1419c24a4: mov r9, qword ptr [rbp - 0x68]
    r9 = v7015;

    // 0x1419c24a8: sub rsi, r9
    rsi = v7694;

    // 0x1419c24af: mov rax, rsi
    rax = v7703;

    // 0x1419c24b2: sub rax, r11
    rax = t131;

    // 0x1419c24b5: sub rax, rdi
    rax = v7724;

    // 0x1419c24c2: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5043;

    // 0x1419c24c9: xor rsi, rdx
    rsi = v7740;

    // 0x1419c24d0: mov rcx, rsi
    rcx = v7751;

    // 0x1419c24d7: mov r10, rsi
    r10 = v7751;

    // 0x1419c24eb: add rcx, rax
    rcx = t132;

    // 0x1419c24f9: sub r10, r9
    r10 = v7801;

    // 0x1419c2503: mov rax, r10
    rax = v7808;

    // 0x1419c2506: sub rax, r11
    rax = t133;

    // 0x1419c2509: sub rax, rdi
    rax = v7829;

    // 0x1419c250c: imul rcx, rbx
    rcx = v7782;

    // 0x1419c2510: add r8, rcx
    r8 = t134;

    // 0x1419c2513: sub rax, rcx
    rax = t135;

    // 0x1419c2520: add rcx, rax
    rcx = t136;

    // 0x1419c2523: mov r13, qword ptr [rbp - 0x30]
    r13 = v5469;

    // 0x1419c252b: imul rcx, r13
    rcx = v7867;

    // 0x1419c252f: add rcx, r8
    rcx = t137;

    // 0x1419c2532: mov r9, rcx
    r9 = v7888;

    // 0x1419c2543: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2844;

    // 0x1419c2547: mov rdx, rsi
    rdx = v7911;

    // 0x1419c254e: mov rdi, qword ptr [rbp - 0x170]
    rdi = v2805;

    // 0x1419c2555: sub rdx, rdi
    rdx = t138;

    // 0x1419c2562: add rcx, rdx
    rcx = t139;

    // 0x1419c256f: mov rdx, rsi
    rdx = v7911;

    // 0x1419c2583: mov r8, qword ptr [rbp - 0x10]
    r8 = v2846;

    // 0x1419c258a: sub rdx, rdi
    rdx = t140;

    // 0x1419c258d: add rdx, rsi
    rdx = t141;

    // 0x1419c2598: sub rdx, rcx
    rdx = v7981;

    // 0x1419c25a5: add rsi, rdx
    rsi = t142;

    // 0x1419c25a8: mov r14, qword ptr [rbp - 0x40]
    r14 = v4557;

    // 0x1419c25ac: imul rsi, r14
    rsi = t143;

    // 0x1419c25b0: add rsi, rcx
    rsi = v8013;

    // 0x1419c25bd: sub rcx, rsi
    rcx = t144;

    // 0x1419c25c0: add rsi, rdi
    rsi = t145;

    // 0x1419c25c3: add rsi, rax
    rsi = t146;

    // 0x1419c25c6: mov rax, qword ptr [rbp - 0x140]
    rax = v4528;

    // 0x1419c25cd: or rax, qword ptr [rbp - 0x150]
    rax = t147;

    // 0x1419c25d4: mov r10, qword ptr [rbp - 0x70]
    r10 = v4320;

    // 0x1419c25d8: or r10, rax
    r10 = t148;

    // 0x1419c25df: mov rax, r13
    rax = v7877;

    // 0x1419c25e2: mov r12, qword ptr [rbp - 0x60]
    r12 = v7061;

    // 0x1419c25e6: or rax, r12
    rax = v8080;

    // 0x1419c25e9: or r10, rax
    r10 = t149;

    // 0x1419c25ec: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7344;

    // 0x1419c25f0: or rax, rdi
    rax = v8084;

    // 0x1419c25fe: imul rcx, rax
    rcx = v8027;

    // 0x1419c2602: add rsi, rcx
    rsi = t150;

    // 0x1419c2605: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2673;

    // 0x1419c2613: mov rax, qword ptr [rbp - 0x88]
    rax = v2818;

    // 0x1419c261a: mov rcx, qword ptr [rbp - 0x178]
    rcx = v2831;

    // 0x1419c2621: sub rax, rcx
    rax = t151;

    // 0x1419c2624: or r10, rdi
    r10 = v8091;

    // 0x1419c2627: or r10, rbx
    r10 = t152;

    // 0x1419c262a: imul rax, r10
    rax = t153;

    // 0x1419c2632: add rax, rcx
    rax = t154;

    // 0x1419c2643: mov rax, r8
    rax = v7964;

    // 0x1419c264b: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2976;

    // 0x1419c2652: mov r11, qword ptr [rbp - 0x148]
    r11 = v4597;

    // 0x1419c2659: sub rdi, r11
    rdi = v8245;

    // 0x1419c2662: mov rbx, qword ptr [rbp - 0x168]
    rbx = v3777;

    // 0x1419c2677: mov r9, qword ptr [rbp - 0x90]
    r9 = v3126;

    // 0x1419c267e: mov rax, r9
    rax = v8285;

    // 0x1419c2681: xor rax, rdx
    rax = t155;

    // 0x1419c2684: imul rax, rdx
    rax = t156;

    // 0x1419c2688: mov rcx, rax
    rcx = v8296;

    // 0x1419c268b: shr rcx, 0x3c
    rcx = t157;

    // 0x1419c268f: mov r8, rax
    r8 = v8296;

    // 0x1419c2692: shr r8, 0x20
    r8 = t158;

    // 0x1419c2696: shr r8, cl
    r8 = t159;

    // 0x1419c2699: mov rcx, rdi
    rcx = v8249;

    // 0x1419c269c: imul rcx, r10
    rcx = t160;

    // 0x1419c26a0: add rcx, r11
    rcx = v8327;

    // 0x1419c26aa: xor eax, r8d
    rax = t161;

    // 0x1419c26ad: imul edx, eax
    rdx = t162;

    // 0x1419c26ba: xor r9, rax
    r9 = t163;

    // 0x1419c26bd: imul r9, rax
    r9 = t164;

    // 0x1419c26c1: mov rcx, r9
    rcx = v8372;

    // 0x1419c26c4: shr rcx, 0x3c
    rcx = t165;

    // 0x1419c26c8: mov r8, r9
    r8 = v8372;

    // 0x1419c26cb: shr r8, 0x20
    r8 = t166;

    // 0x1419c26cf: shr r8, cl
    r8 = t167;

    // 0x1419c26d2: xor r9d, r8d
    r9 = t168;

    // 0x1419c26d5: imul eax, r9d
    rax = t169;

    // 0x1419c26d9: xor eax, edx
    rax = t170;

    // 0x1419c26e9: xor al, 0x9d
    rax = t171;

    // 0x1419c26eb: add al, 0xda
    rax = t172;

    // 0x1419c26ed: mov ecx, eax
    rcx = t173;

    // 0x1419c26ef: mov r8, rbx
    r8 = v8272;

    // 0x1419c2707: add rcx, rdx
    rcx = v8424;

    // 0x1419c2712: sub rdx, rcx
    rdx = v8424;

    // 0x1419c2715: add r8, rdx
    r8 = v8477;

    // 0x1419c2726: mov r9, qword ptr [rbp - 0x120]
    r9 = v7250;

    // 0x1419c2731: sub rdx, r8
    rdx = v8477;

    // 0x1419c2734: mov rbx, r8
    rbx = v8493;

    // 0x1419c2737: add r9, rdx
    r9 = v8505;

    // 0x1419c273e: mov r14, r12
    r14 = v8082;

    // 0x1419c2741: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v6328;

    // 0x1419c274c: sub rdx, r9
    rdx = v8505;

    // 0x1419c274f: mov r11, r9
    r11 = v8523;

    // 0x1419c275c: add r8, rdx
    r8 = v8545;

    // 0x1419c2767: mov rdi, qword ptr [rbp - 0x130]
    rdi = v6484;

    // 0x1419c2772: add rdi, rdx
    rdi = v8569;

    // 0x1419c2775: sub rdi, r8
    rdi = v8573;

    // 0x1419c2785: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2989;

    // 0x1419c2790: add r9, rdx
    r9 = v8535;

    // 0x1419c2793: add rcx, rsi
    rcx = v8457;

    // 0x1419c2796: add rcx, rbx
    rcx = v8513;

    // 0x1419c2799: add rcx, r11
    rcx = v8543;

    // 0x1419c279c: sub r9, r8
    r9 = v8605;

    // 0x1419c279f: add rcx, r8
    rcx = v8563;

    // 0x1419c27a2: imul r10, qword ptr [rbp - 0x58]
    r10 = v8591;

    // 0x1419c27aa: add rcx, r10
    rcx = v8653;

    // 0x1419c27ad: imul r9, r13
    r9 = v8657;

    // 0x1419c27b4: mov rax, qword ptr [rbp - 0xb8]
    rax = v3075;

    // 0x1419c27bb: add rax, qword ptr [rbp - 0x108]
    rax = t174;

    // 0x1419c27c9: sub rax, r15
    rax = t175;

    // 0x1419c27cc: imul rax, qword ptr [rbp - 0x70]
    rax = t176;

    // 0x1419c27d1: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7943;

    // 0x1419c27dc: add rax, rdx
    rax = t177;

    // 0x1419c27e6: mov rax, qword ptr [rbp - 0xc0]
    rax = v3054;

    // 0x1419c27ed: mov r12, rax
    r12 = v8758;

    // 0x1419c27f3: mov r9, qword ptr [rbp - 0x180]
    r9 = v3041;

    // 0x1419c2807: mov r13, qword ptr [rbp - 0x158]
    r13 = v4724;

    // 0x1419c280e: sub r13, rax
    r13 = v8802;

    // 0x1419c2811: mov rsi, rax
    rsi = v8758;

    // 0x1419c2814: mov rdi, qword ptr [rbp - 0x160]
    rdi = v4745;

    // 0x1419c281b: sbb rdi, r9
    rdi = v8814;

    // 0x1419c281e: mov rax, qword ptr [rbp - 0xf8]
    rax = v5746;

    // 0x1419c282b: mov r10, qword ptr [rbp - 0x28]
    r10 = v2887;

    // 0x1419c283f: add rsi, r13
    rsi = v8862;

    // 0x1419c284c: mov r11, r9
    r11 = v8885;

    // 0x1419c284f: mov r15, qword ptr [rbp - 0xa0]
    r15 = v2673;

    // 0x1419c2856: mov rax, qword ptr [rbp - 0xb0]
    rax = v8331;

    // 0x1419c2896: mov rax, r8
    rax = v8930;

    // 0x1419c28b3: mov rdx, r8
    rdx = v8930;

    // 0x1419c28c7: sub r12, r13
    r12 = v8762;

    // 0x1419c28ca: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8772;

    // 0x1419c28ce: sbb rdx, rdi
    rdx = v9011;

    // 0x1419c28d5: add rax, r12
    rax = v8959;

    // 0x1419c28d8: adc r14, rdx
    r14 = v8995;

    // 0x1419c2904: mov r9, qword ptr [rbp - 0xc0]
    r9 = v8866;

    // 0x1419c290b: add r9, r13
    r9 = v9083;

    // 0x1419c2911: mov r15, r11
    r15 = v9097;

    // 0x1419c2925: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5043;

    // 0x1419c292c: mov rbx, rsi
    rbx = v9116;

    // 0x1419c292f: xor rbx, r11
    rbx = v9114;

    // 0x1419c2936: mov rcx, rbx
    rcx = v9127;

    // 0x1419c293d: mov rdx, rbx
    rdx = v9127;

    // 0x1419c2958: xor rsi, r14
    rsi = v9163;

    // 0x1419c295f: mov rcx, rsi
    rcx = v9172;

    // 0x1419c2966: mov rax, rsi
    rax = v9172;

    // 0x1419c2992: mov rax, rcx
    rax = v9232;

    // 0x1419c29b6: add rax, r12
    rax = v9247;

    // 0x1419c29b9: adc rcx, qword ptr [rbp - 0x10]
    rcx = v9266;

    // 0x1419c29bd: sub rax, r13
    rax = v9274;

    // 0x1419c29c0: sbb rcx, rdi
    rcx = v9282;

    // 0x1419c29dd: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2673;

    // 0x1419c29e4: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8739;

    // 0x1419c29fb: add rdx, r9
    rdx = v9089;

    // 0x1419c2a11: mov rax, qword ptr [rbp - 0x188]
    rax = v3094;

    // 0x1419c2a18: sub rax, qword ptr [rbp - 0x88]
    rax = t178;

    // 0x1419c2a1f: imul rax, qword ptr [rbp - 0x70]
    rax = t179;

    // 0x1419c2a24: add rax, qword ptr [rbp - 0x20]
    rax = t180;

    // 0x1419c2a3a: sub rcx, qword ptr [rbp - 0x68]
    rcx = v9420;

    // 0x1419c2a3e: imul rcx, qword ptr [rbp - 0x60]
    rcx = v9422;

    // 0x1419c2a43: mov rdx, qword ptr [rbp - 0x128]
    rdx = v7149;

    // 0x1419c2a5f: add rax, rcx
    rax = v9430;

    // 0x1419c2a62: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7703;

    // 0x1419c2a7b: mov rdx, qword ptr [rbp - 0x118]
    rdx = v7808;

    // 0x1419c2a85: sub rdx, rcx
    rdx = v9492;

    // 0x1419c2a88: mov rsi, rdx
    rsi = v9500;

    // 0x1419c2aa4: add rax, rcx
    rax = v9524;

    // 0x1419c2ab4: add rcx, rdx
    rcx = v9542;

    // 0x1419c2ac9: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4557;

    // 0x1419c2acd: imul rax, rdx
    rax = t181;

    // 0x1419c2adb: imul rcx, rdx
    rcx = t182;

    // 0x1419c2ae9: add rdx, rcx
    rdx = t183;

    // 0x1419c2aec: imul rdx, qword ptr [rbp - 0x38]
    rdx = v9585;

    // 0x1419c2af1: add rax, qword ptr [rbp - 0x110]
    rax = t184;

    // 0x1419c2af8: add rax, rdx
    rax = t185;

    // 0x1419c2b05: add rcx, rax
    rcx = t186;

    // 0x1419c2b08: add rcx, qword ptr [rbp - 0x80]
    rcx = t187;

    // 0x1419c2b13: pop rbp
    rbp = v2057;

    // 0x142b81660: mov rbp, rsp
    rbp = v9644;

    // 0x142b8166a: mov rax, qword ptr [r12]
    rax = v7896;

    // 0x142b81675: mov r9, qword ptr [r12 + 8]
    r9 = v8140;

    // 0x142b8167e: mov rax, qword ptr [r12 + 0x30]
    rax = v8213;

    // 0x142b81687: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x142b8168f: mov r11, qword ptr [r12 + 0x198]
    r11 = v9550;

    // 0x142b816d3: mov rdx, rcx
    rdx = v9753;

    // 0x142b816f2: imul rsi, r15
    rsi = v9773;

    // 0x142b816fc: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x142b81705: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x142b81714: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x142b81720: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v8897;

    // 0x142b8172f: mov r13, qword ptr [r12 + 0xf0]
    r13 = v8677;

    // 0x142b8173e: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x142b8174d: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x142b81759: mov rdx, qword ptr [r12 + 0x160]
    rdx = v9349;

    // 0x142b81768: mov rdx, qword ptr [r12 + 0x168]
    rdx = v9357;

    // 0x142b81777: mov rdx, qword ptr [r12 + 0x170]
    rdx = v9401;

    // 0x142b81786: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v9328;

    // 0x142b81798: mov rax, qword ptr [rdx + rax]
    rax = v2673;

    // 0x142b817ac: mov rbx, r8
    rbx = v9705;

    // 0x142b817ce: add rsi, rdx
    rsi = t188;

    // 0x142b817e2: mov r8, rax
    r8 = v9948;

    // 0x142b817f6: imul r14, r9
    r14 = t189;

    // 0x142b817fa: mov rdx, r14
    rdx = v10046;

    // 0x142b817fd: and rdx, rdi
    rdx = t190;

    // 0x142b81800: lea r9, [rax + r14]
    r9 = t191;

    // 0x142b81804: and r9, rdi
    r9 = t192;

    // 0x142b81807: lea r10, [rax + r14]
    r10 = t191;

    // 0x142b8180b: add r10, 0x24
    r10 = t193;

    // 0x142b8180f: and r10, rdi
    r10 = t194;

    // 0x142b81816: mov rdi, r14
    rdi = v10046;

    // 0x142b81819: shr rdi, 0x2a
    rdi = t195;

    // 0x142b8181d: add eax, edi
    rax = t196;

    // 0x142b81824: seta sil
    rsi = t197;

    // 0x142b8182b: adc esi, eax
    rsi = t198;

    // 0x142b8182d: shl rsi, 0x2a
    rsi = t199;

    // 0x142b81831: or rsi, r10
    rsi = t200;

    // 0x142b81858: sub rcx, rsi
    rcx = t201;

    // 0x142b8185b: imul rcx, r15
    rcx = v10187;

    // 0x142b8185f: imul r8, r15
    r8 = v10177;

    // 0x142b818cf: imul r9, r10
    r9 = v10325;

    // 0x142b818eb: mov rax, rcx
    rax = v10363;

    // 0x142b818f2: add eax, edi
    rax = t202;

    // 0x142b818fb: lea rsi, [rcx + r14]
    rsi = v10046;

    // 0x142b81909: and rsi, r8
    rsi = t203;

    // 0x142b8190c: lea rdi, [rcx + r14]
    rdi = v10046;

    // 0x142b81910: add rdi, 0x24
    rdi = t204;

    // 0x142b81914: and rdi, r8
    rdi = t205;

    // 0x142b81924: adc r11d, eax
    r11 = t206;

    // 0x142b81927: shl r11, 0x2a
    r11 = t207;

    // 0x142b8192b: or r11, rdi
    r11 = t208;

    // 0x142b81964: sub rsi, r11
    rsi = t209;

    // 0x142b81967: imul rsi, r15
    rsi = v10537;

    // 0x142b81a0a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9705;

    // 0x142b81a30: mov r13, qword ptr [rbp - 0x90]
    r13 = v10046;

    // 0x142b81a37: mov r12, r13
    r12 = v10868;

    // 0x142b81a3a: xor r12, rsi
    r12 = t210;

    // 0x142b81a3d: imul r12, rsi
    r12 = t211;

    // 0x142b81a41: mov rcx, r12
    rcx = v10879;

    // 0x142b81a44: shr rcx, 0x3c
    rcx = t212;

    // 0x142b81a48: mov r8, r12
    r8 = v10879;

    // 0x142b81a4b: shr r8, 0x20
    r8 = t213;

    // 0x142b81a4f: shr r8, cl
    r8 = t214;

    // 0x142b81a5f: xor r8, r12
    r8 = t215;

    // 0x142b81a62: imul r8, rsi
    r8 = t216;

    // 0x142b81a70: mov rsi, r13
    rsi = v10868;

    // 0x142b81a73: xor rsi, rdx
    rsi = t217;

    // 0x142b81a76: imul rsi, rdx
    rsi = t218;

    // 0x142b81a7a: mov rcx, rsi
    rcx = v10940;

    // 0x142b81a7d: shr rcx, 0x3c
    rcx = t219;

    // 0x142b81a81: mov r12, rsi
    r12 = v10940;

    // 0x142b81a84: shr r12, 0x20
    r12 = t220;

    // 0x142b81a88: shr r12, cl
    r12 = t221;

    // 0x142b81a8b: xor r12, rsi
    r12 = t222;

    // 0x142b81a8e: imul r12, rdx
    r12 = t223;

    // 0x142b81aa2: xor r12, r8
    r12 = t224;

    // 0x142b81ab1: xor rdx, r12
    rdx = t225;

    // 0x142b81ab4: setne al
    rax = t226;

    // 0x142b81ac8: mov rsi, r13
    rsi = v10868;

    // 0x142b81acb: xor rsi, rax
    rsi = t227;

    // 0x142b81ace: imul rsi, rax
    rsi = t228;

    // 0x142b81ad2: mov rcx, rsi
    rcx = v11064;

    // 0x142b81ad5: shr rcx, 0x3c
    rcx = t229;

    // 0x142b81ad9: mov r14, rsi
    r14 = v11064;

    // 0x142b81adc: shr r14, 0x20
    r14 = t230;

    // 0x142b81ae0: shr r14, cl
    r14 = t231;

    // 0x142b81ae3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10545;

    // 0x142b81aeb: xor r14, rsi
    r14 = t232;

    // 0x142b81aee: imul r14, rax
    r14 = t233;

    // 0x142b81af2: xor r14, r8
    r14 = t234;

    // 0x142b81af5: mov r9, r8
    r9 = v10925;

    // 0x142b81b08: xor rcx, r14
    rcx = t235;

    // 0x142b81b0b: setne al
    rax = t236;

    // 0x142b81b17: or rcx, rdx
    rcx = t237;

    // 0x142b81b1a: sete al
    rax = t238;

    // 0x142b81b27: mov rsi, r13
    rsi = v10868;

    // 0x142b81b2a: xor rsi, rdx
    rsi = t239;

    // 0x142b81b2d: imul rsi, rdx
    rsi = t240;

    // 0x142b81b31: mov rcx, rsi
    rcx = v11186;

    // 0x142b81b34: shr rcx, 0x3c
    rcx = t241;

    // 0x142b81b38: mov r8, rsi
    r8 = v11186;

    // 0x142b81b3b: shr r8, 0x20
    r8 = t242;

    // 0x142b81b3f: shr r8, cl
    r8 = t243;

    // 0x142b81b42: xor r8, rsi
    r8 = t244;

    // 0x142b81b45: imul r8, rdx
    r8 = t245;

    // 0x142b81b49: xor r8, r9
    r8 = t246;

    // 0x142b81b5b: setne dl
    rdx = t247;

    // 0x142b81b67: sete cl
    rcx = t248;

    // 0x142b81b6a: and ecx, eax
    rcx = t249;

    // 0x142b81b6c: mov r9, rcx
    r9 = v11268;

    // 0x142b81b81: mov r11, r10
    r11 = v10826;

    // 0x142b81b88: mov rax, r11
    rax = v11299;

    // 0x142b81b98: mov r12, qword ptr [rbp - 0xc8]
    r12 = v10363;

    // 0x142b81b9f: mov rsi, r12
    rsi = v11319;

    // 0x142b81ba2: xor rsi, rdx
    rsi = v11317;

    // 0x142b81ba9: mov rcx, rsi
    rcx = v11330;

    // 0x142b81bb0: mov r14, rsi
    r14 = v11330;

    // 0x142b81bd8: mov rsi, r12
    rsi = v11319;

    // 0x142b81bdb: xor rsi, rdx
    rsi = v11380;

    // 0x142b81be2: mov rcx, rsi
    rcx = v11391;

    // 0x142b81be9: mov rax, rsi
    rax = v11391;

    // 0x142b81c07: mov rsi, r12
    rsi = v11319;

    // 0x142b81c0a: xor rsi, rdx
    rsi = v11438;

    // 0x142b81c11: mov rcx, rsi
    rcx = v11449;

    // 0x142b81c18: mov r15, rsi
    r15 = v11449;

    // 0x142b81c53: mov rsi, r12
    rsi = v11319;

    // 0x142b81c56: xor rsi, rdx
    rsi = v11521;

    // 0x142b81c5d: mov rcx, rsi
    rcx = v11532;

    // 0x142b81c64: mov r15, rsi
    r15 = v11532;

    // 0x142b81c85: imul rdi, r9
    rdi = t250;

    // 0x142b81c97: sub r14, rdi
    r14 = t251;

    // 0x142b81c9a: imul r14, qword ptr [rbp - 0x10]
    r14 = v11613;

    // 0x142b81c9f: lea rsi, [rdi + r10]
    rsi = t252;

    // 0x142b81ca3: add rsi, r14
    rsi = t253;

    // 0x142b81ca9: setne r9b
    r9 = t254;

    // 0x142b81cad: mov rdx, r12
    rdx = v11319;

    // 0x142b81cb0: mov rax, r12
    rax = v11319;

    // 0x142b81cb7: mov rcx, r12
    rcx = v11319;

    // 0x142b81cc2: mov r13, rdx
    r13 = v11644;

    // 0x142b81ceb: mov rcx, r13
    rcx = v11672;

    // 0x142b81cf2: mov r15, qword ptr [rbp - 0x18]
    r15 = v9707;

    // 0x142b81d05: mov rdx, qword ptr [rbp - 0x58]
    rdx = v9840;

    // 0x142b81d0f: sub rbx, rdi
    rbx = t255;

    // 0x142b81d12: sub rbx, r14
    rbx = t256;

    // 0x142b81d1f: add rdi, rbx
    rdi = t257;

    // 0x142b81d35: mov rbx, rax
    rbx = v11868;

    // 0x142b81d38: add rdi, r8
    rdi = v11825;

    // 0x142b81d3b: mov r8, qword ptr [rbp - 0x48]
    r8 = v10272;

    // 0x142b81d3f: imul rdi, r8
    rdi = v11876;

    // 0x142b81d5b: mov r13, qword ptr [rbp - 0x20]
    r13 = v10830;

    // 0x142b81d8f: mov rdi, qword ptr [rbp - 0x80]
    rdi = v11268;

    // 0x142b81d93: imul rax, rdi
    rax = t258;

    // 0x142b81d97: mov r12, qword ptr [rbp - 0x40]
    r12 = v11594;

    // 0x142b81d9b: mov rdx, r12
    rdx = v11973;

    // 0x142b81d9e: sub rdx, rax
    rdx = t259;

    // 0x142b81da1: sub rcx, rax
    rcx = t260;

    // 0x142b81da4: add rax, r10
    rax = t261;

    // 0x142b81da7: mov r11, qword ptr [rbp - 0x10]
    r11 = v9749;

    // 0x142b81dab: imul rdx, r11
    rdx = v11977;

    // 0x142b81daf: add rax, rdx
    rax = t262;

    // 0x142b81db2: sub rcx, rdx
    rcx = t263;

    // 0x142b81dbf: add rdx, rcx
    rdx = t264;

    // 0x142b81dcd: add rdx, rsi
    rdx = v12025;

    // 0x142b81dd0: imul rdx, r8
    rdx = v12048;

    // 0x142b81dff: mov rcx, rdx
    rcx = v12060;

    // 0x142b81e05: add rcx, rcx
    rcx = v12093;

    // 0x142b81e08: mov r8, rdx
    r8 = v12060;

    // 0x142b81e0b: sub r8, rcx
    r8 = v12108;

    // 0x142b81e0e: mov rax, r8
    rax = v12110;

    // 0x142b81e21: imul rsi, rdi
    rsi = t265;

    // 0x142b81e25: mov r8, rdi
    r8 = v11967;

    // 0x142b81e28: mov rcx, r12
    rcx = v11973;

    // 0x142b81e2b: sub rcx, rsi
    rcx = t266;

    // 0x142b81e2e: add rsi, r10
    rsi = t267;

    // 0x142b81e38: imul rcx, r11
    rcx = v12152;

    // 0x142b81e43: mov r10, r11
    r10 = v12001;

    // 0x142b81e4f: add rax, r9
    rax = v12089;

    // 0x142b81e66: mov rsi, rdx
    rsi = v12060;

    // 0x142b81e70: mov r11, rdx
    r11 = v12060;

    // 0x142b81e81: add rsi, r9
    rsi = v12089;

    // 0x142b81e8c: mov r14, rax
    r14 = v12234;

    // 0x142b81eb3: mov r9, r13
    r9 = v11912;

    // 0x142b81ec6: imul rax, r8
    rax = t268;

    // 0x142b81eca: mov r13, r8
    r13 = v12148;

    // 0x142b81ee1: lea rdi, [rax + rsi]
    rdi = t269;

    // 0x142b81eec: mov r8, rsi
    r8 = v12409;

    // 0x142b81eff: sub r12, rax
    r12 = t270;

    // 0x142b81f02: sub rdx, rax
    rdx = t271;

    // 0x142b81f05: imul r12, r10
    r12 = v12437;

    // 0x142b81f09: add rdi, r12
    rdi = t272;

    // 0x142b81f13: sub rdx, r12
    rdx = t273;

    // 0x142b81f20: add rax, rdx
    rax = t274;

    // 0x142b81f27: add rax, rsi
    rax = v12486;

    // 0x142b81f2a: mov rbx, rax
    rbx = v12498;

    // 0x142b81f68: mov r10, rsi
    r10 = v12554;

    // 0x142b81f8a: mov r8, qword ptr [rbp - 0x88]
    r8 = v11890;

    // 0x142b81f91: mov rdi, r8
    rdi = v12606;

    // 0x142b81f94: xor rdi, rsi
    rdi = v12604;

    // 0x142b81f9b: mov rcx, rdi
    rcx = v12617;

    // 0x142b81fa2: mov rdx, rdi
    rdx = v12617;

    // 0x142b81fac: mov r11, qword ptr [rbp - 0x48]
    r11 = v10272;

    // 0x142b81fb0: imul rax, r11
    rax = v12536;

    // 0x142b81fc5: mov rax, r8
    rax = v12606;

    // 0x142b81fd2: xor rax, rsi
    rax = v12684;

    // 0x142b81fd9: mov rcx, rax
    rcx = v12693;

    // 0x142b81fe0: mov rdi, rax
    rdi = v12693;

    // 0x142b81ff4: mov r9, r8
    r9 = v12606;

    // 0x142b82001: xor r8, r10
    r8 = v12742;

    // 0x142b82008: mov rcx, r8
    rcx = v12751;

    // 0x142b8200f: mov rax, r8
    rax = v12751;

    // 0x142b82030: mov rdi, r9
    rdi = v12740;

    // 0x142b8203d: xor rdi, r8
    rdi = v12810;

    // 0x142b82044: mov rcx, rdi
    rcx = v12819;

    // 0x142b8204b: mov r10, rdi
    r10 = v12819;

    // 0x142b82079: imul rbx, r11
    rbx = v12506;

    // 0x142b8208c: mov rdi, r9
    rdi = v12740;

    // 0x142b82099: xor rdi, r8
    rdi = v12917;

    // 0x142b820a0: mov rcx, rdi
    rcx = v12926;

    // 0x142b820a7: mov r10, rdi
    r10 = v12926;

    // 0x142b820ae: shr r10, cl
    r10 = v12941;

    // 0x142b820d2: mov r8, rcx
    r8 = v12987;

    // 0x142b820e3: mov rdx, qword ptr [rbp - 0x90]
    rdx = v10046;

    // 0x142b820ea: xor rdx, rax
    rdx = t275;

    // 0x142b820ed: imul rdx, rax
    rdx = t276;

    // 0x142b820f1: mov rcx, rdx
    rcx = v13018;

    // 0x142b820f4: shr rcx, 0x3c
    rcx = t277;

    // 0x142b820f8: mov rdi, rdx
    rdi = v13018;

    // 0x142b820fb: shr rdi, 0x20
    rdi = t278;

    // 0x142b820ff: shr rdi, cl
    rdi = t279;

    // 0x142b82102: xor rdi, rdx
    rdi = t280;

    // 0x142b82105: imul rdi, rax
    rdi = t281;

    // 0x142b82109: xor rdi, qword ptr [rbp - 0x38]
    rdi = t282;

    // 0x142b82111: sub rdi, rsi
    rdi = v13058;

    // 0x142b8211e: add r15, rdi
    r15 = t283;

    // 0x142b82121: imul r15, r13
    r15 = t284;

    // 0x142b82125: add r15, rsi
    r15 = v13087;

    // 0x142b82132: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v9866;

    // 0x142b82139: mov rdi, rsi
    rdi = v13101;

    // 0x142b8213c: xor rdi, rdx
    rdi = v13099;

    // 0x142b82143: mov rcx, rdi
    rcx = v13112;

    // 0x142b8214a: mov rax, rdi
    rax = v13112;

    // 0x142b8215e: mov r9, rsi
    r9 = v13101;

    // 0x142b82161: mov r11, rsi
    r11 = v13101;

    // 0x142b82164: xor r9, r8
    r9 = v13141;

    // 0x142b8216b: mov rcx, r9
    rcx = v13154;

    // 0x142b82172: mov rsi, r9
    rsi = v13154;

    // 0x142b821a4: mov rdi, r11
    rdi = v13145;

    // 0x142b821a7: xor rdi, rax
    rdi = v13221;

    // 0x142b821ae: mov rcx, rdi
    rcx = v13232;

    // 0x142b821b5: mov r8, rdi
    r8 = v13232;

    // 0x142b821bc: shr r8, cl
    r8 = v13247;

    // 0x142b821d6: mov r13, qword ptr [rbp - 0x18]
    r13 = v9707;

    // 0x142b821dd: mov r9, qword ptr [rbp - 0x10]
    r9 = v9749;

    // 0x142b821f2: sub rdi, r15
    rdi = t285;

    // 0x142b821f5: imul rdi, rax
    rdi = v13314;

    // 0x142b821f9: mov r10, rdi
    r10 = v13322;

    // 0x142b82213: mov rdi, r11
    rdi = v13145;

    // 0x142b82216: xor rdi, rdx
    rdi = v13348;

    // 0x142b8221d: mov rcx, rdi
    rcx = v13359;

    // 0x142b82224: mov r8, rdi
    r8 = v13359;

    // 0x142b82235: mov rcx, r9
    rcx = v13292;

    // 0x142b82256: mov r8, rax
    r8 = v13442;

    // 0x142b82266: mov rdi, r11
    rdi = v13145;

    // 0x142b82269: xor rdi, rdx
    rdi = v13448;

    // 0x142b82270: mov rcx, rdi
    rcx = v13459;

    // 0x142b82277: mov r9, rdi
    r9 = v13459;

    // 0x142b82284: mov rbx, r8
    rbx = v13488;

    // 0x142b8229c: mov rax, r9
    rax = v13519;

    // 0x142b8229f: sub rax, r15
    rax = t286;

    // 0x142b822a2: sub rax, r10
    rax = t287;

    // 0x142b822a5: mov rdi, r10
    rdi = v13326;

    // 0x142b822b6: mov r14, qword ptr [rbp - 0xb8]
    r14 = v12060;

    // 0x142b822bd: mov r8, r14
    r8 = v13570;

    // 0x142b822c0: xor r8, rdx
    r8 = v13568;

    // 0x142b822c7: mov rcx, r8
    rcx = v13581;

    // 0x142b822ce: mov rsi, r8
    rsi = v13581;

    // 0x142b822e2: add r11, rax
    r11 = t288;

    // 0x142b822f6: mov rdx, r14
    rdx = v13570;

    // 0x142b822f9: xor rdx, rax
    rdx = v13631;

    // 0x142b82300: mov rcx, rdx
    rcx = v13642;

    // 0x142b82307: mov r8, rdx
    r8 = v13642;

    // 0x142b82339: mov rdx, r14
    rdx = v13570;

    // 0x142b8233c: xor rdx, rax
    rdx = v13709;

    // 0x142b82343: mov rcx, rdx
    rcx = v13720;

    // 0x142b8234a: mov r8, rdx
    r8 = v13720;

    // 0x142b8236b: mov rcx, rax
    rcx = v13769;

    // 0x142b82379: mov rax, qword ptr [rbp - 0xe0]
    rax = v9666;

    // 0x142b82380: lea r8, [r15 + rax]
    r8 = t289;

    // 0x142b82384: add rdi, r11
    rdi = v13555;

    // 0x142b82387: add r8, rdi
    r8 = t290;

    // 0x142b8238d: mov r13, qword ptr [rbp - 0x48]
    r13 = v10272;

    // 0x142b82394: add rdi, r15
    rdi = t291;

    // 0x142b823a1: sub r9, rdi
    r9 = t292;

    // 0x142b823ae: imul r9, rax
    r9 = v13834;

    // 0x142b823b2: add r8, r9
    r8 = t293;

    // 0x142b823c5: mov rdx, r14
    rdx = v13570;

    // 0x142b823c8: xor r14, rbx
    r14 = v13876;

    // 0x142b823cf: mov rcx, r14
    rcx = v13887;

    // 0x142b823d6: mov r12, r14
    r12 = v13887;

    // 0x142b823dd: shr r12, cl
    r12 = v13902;

    // 0x142b823e7: mov r14, r13
    r14 = v13815;

    // 0x142b82413: xor rdx, r12
    rdx = v13972;

    // 0x142b8241a: mov rcx, rdx
    rcx = v13981;

    // 0x142b82421: mov r13, rdx
    r13 = v13981;

    // 0x142b82441: sub r13, r15
    r13 = t294;

    // 0x142b82444: sub r13, qword ptr [rbp - 0x30]
    r13 = t295;

    // 0x142b82448: sub r13, r11
    r13 = v14056;

    // 0x142b8244b: sub r13, r9
    r13 = t296;

    // 0x142b82458: add rcx, r13
    rcx = t297;

    // 0x142b8245b: add r9, rdi
    r9 = t298;

    // 0x142b82462: add r8, rcx
    r8 = v13859;

    // 0x142b82465: add r9, rcx
    r9 = v14090;

    // 0x142b82472: sub rcx, r9
    rcx = t299;

    // 0x142b82475: mov rax, qword ptr [rbp - 0xd0]
    rax = v11874;

    // 0x142b82487: add rcx, r8
    rcx = v14102;

    // 0x142b82498: mov r11, qword ptr [rbp - 0x18]
    r11 = v9707;

    // 0x142b824ac: mov r9, qword ptr [rbp - 0x60]
    r9 = v9679;

    // 0x142b824ba: imul r14, r9
    r14 = t300;

    // 0x142b824c8: add r14, rsi
    r14 = t301;

    // 0x142b824d0: lea rdx, [r9 + r14]
    rdx = v14183;

    // 0x142b824d4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9705;

    // 0x142b824d8: sub rcx, rdx
    rcx = t302;

    // 0x142b824db: add rax, rcx
    rax = t303;

    // 0x142b824de: mov r13, qword ptr [rbp - 0x80]
    r13 = v11268;

    // 0x142b824e2: imul rax, r13
    rax = t304;

    // 0x142b824e6: sub rsi, rax
    rsi = t305;

    // 0x142b824e9: mov r10, rsi
    r10 = v14231;

    // 0x142b824ec: sub r10, r9
    r10 = t306;

    // 0x142b824f9: imul rdi, r9
    rdi = t307;

    // 0x142b82507: imul r9, r8
    r9 = t308;

    // 0x142b82514: mov r11, qword ptr [rbp - 0x88]
    r11 = v11890;

    // 0x142b82525: lea rcx, [r10 + r11]
    rcx = v14241;

    // 0x142b82529: add r8, r10
    r8 = v14241;

    // 0x142b8252c: add r9, rsi
    r9 = t309;

    // 0x142b8252f: add rdi, rsi
    rdi = t310;

    // 0x142b82532: sub r9, r14
    r9 = v14308;

    // 0x142b82535: sub rcx, r14
    rcx = v14298;

    // 0x142b82538: sub r8, r14
    r8 = v14300;

    // 0x142b8253b: sub rdi, r14
    rdi = v14316;

    // 0x142b8253e: add rax, rdx
    rax = t311;

    // 0x142b82541: mov rdx, qword ptr [rbp - 0x10]
    rdx = v13488;

    // 0x142b82545: or rdx, qword ptr [rbp - 0x38]
    rdx = v13294;

    // 0x142b82549: imul r9, rdx
    r9 = v14324;

    // 0x142b8254d: mov r10, rdx
    r10 = v14366;

    // 0x142b82550: sub rcx, r9
    rcx = t312;

    // 0x142b82553: sub r8, r9
    r8 = t313;

    // 0x142b82556: sub rdi, r9
    rdi = t314;

    // 0x142b82559: add rax, r9
    rax = t315;

    // 0x142b8255c: mov r14, qword ptr [rbp - 0xa8]
    r14 = v13842;

    // 0x142b82563: imul rcx, r14
    rcx = v14379;

    // 0x142b82567: sub r8, rcx
    r8 = t316;

    // 0x142b8256a: sub rdi, rcx
    rdi = t317;

    // 0x142b8256d: add rax, rcx
    rax = t318;

    // 0x142b82574: sub rdi, r8
    rdi = v14425;

    // 0x142b82577: add rax, r8
    rax = v14433;

    // 0x142b82584: add rcx, rax
    rcx = t319;

    // 0x142b8258b: add rcx, rdi
    rcx = v14463;

    // 0x142b825ad: add rcx, qword ptr [rbp - 0x138]
    rcx = v14503;

    // 0x142b825b4: mov rdx, rcx
    rdx = v14505;

    // 0x142b825dc: mov rdx, qword ptr [rbp - 0x40]
    rdx = v12586;

    // 0x142b825e0: mov rsi, qword ptr [rbp - 0x150]
    rsi = v12160;

    // 0x142b825e7: mov rdi, qword ptr [rbp - 0x148]
    rdi = v12179;

    // 0x142b825f6: or rax, rcx
    rax = v14549;

    // 0x142b825f9: mov rdx, qword ptr [rbp - 0x178]
    rdx = v11040;

    // 0x142b82600: or rdx, qword ptr [rbp - 0x170]
    rdx = t320;

    // 0x142b82607: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11250;

    // 0x142b8260b: or rcx, rdx
    rcx = t321;

    // 0x142b8260e: or rcx, r10
    rcx = t322;

    // 0x142b82611: mov r8, r10
    r8 = v14377;

    // 0x142b8261b: mov rdx, rcx
    rdx = v14621;

    // 0x142b82628: mov rcx, qword ptr [rbp - 0x78]
    rcx = v9692;

    // 0x142b8262c: imul r11, rcx
    r11 = t323;

    // 0x142b82630: sub rcx, rax
    rcx = t324;

    // 0x142b82633: imul rcx, rdx
    rcx = t325;

    // 0x142b82637: mov r9, rdx
    r9 = v14641;

    // 0x142b8263e: add rcx, rax
    rcx = t326;

    // 0x142b82641: mov rdi, rbx
    rdi = v14012;

    // 0x142b82644: or rdi, r14
    rdi = v14411;

    // 0x142b8264b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v9892;

    // 0x142b8264f: sub rdx, rcx
    rdx = t327;

    // 0x142b82652: imul rdx, rdi
    rdx = v14706;

    // 0x142b82656: sub r11, rcx
    r11 = t328;

    // 0x142b82659: add rcx, rdx
    rcx = t329;

    // 0x142b8265c: sub r11, rdx
    r11 = t330;

    // 0x142b82663: add r11, rcx
    r11 = v14726;

    // 0x142b82666: mov rcx, qword ptr [rbp - 0x98]
    rcx = v9781;

    // 0x142b82670: or r9, r14
    r9 = t331;

    // 0x142b82673: mov rdi, r14
    rdi = v14411;

    // 0x142b82676: or r9, r12
    r9 = v14764;

    // 0x142b82679: or r9, rbx
    r9 = v14773;

    // 0x142b82687: imul rcx, r9
    rcx = t332;

    // 0x142b8268b: add rcx, rax
    rcx = t333;

    // 0x142b82695: mov rcx, qword ptr [rbp - 0x70]
    rcx = v9814;

    // 0x142b82699: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v10363;

    // 0x142b826a0: sub rcx, rsi
    rcx = v14832;

    // 0x142b826ae: mov rdx, qword ptr [rbp - 0x180]
    rdx = v10242;

    // 0x142b826b5: or r10, rdx
    r10 = v14855;

    // 0x142b826b8: mov r9, r12
    r9 = v14137;

    // 0x142b826c2: or r9, rbx
    r9 = v14012;

    // 0x142b826c9: or r10, r9
    r10 = v14877;

    // 0x142b826d0: add r10, rsi
    r10 = v14834;

    // 0x142b826d3: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v13952;

    // 0x142b826ed: mov rsi, rdx
    rsi = v14932;

    // 0x142b826f5: mov rcx, qword ptr [rbp - 0x110]
    rcx = v13424;

    // 0x142b82717: or rcx, r12
    rcx = v14988;

    // 0x142b82724: imul rax, rcx
    rax = v15002;

    // 0x142b82735: imul r15, qword ptr [rbp - 0x198]
    r15 = v9827;

    // 0x142b82747: imul rax, rcx
    rax = v15022;

    // 0x142b82758: imul r14, qword ptr [rbp - 0x50]
    r14 = v9705;

    // 0x142b8275d: mov rdx, qword ptr [rbp - 0x88]
    rdx = v11890;

    // 0x142b82764: mov rcx, rdx
    rcx = v15042;

    // 0x142b82767: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v9853;

    // 0x142b8276e: sub rcx, rdi
    rcx = t334;

    // 0x142b82771: imul rcx, r13
    rcx = t335;

    // 0x142b8277f: imul rdi, rsi
    rdi = t336;

    // 0x142b82783: sub rdi, rcx
    rdi = t337;

    // 0x142b82786: imul rdi, r8
    rdi = v15066;

    // 0x142b8278a: add rdi, rcx
    rdi = t338;

    // 0x142b8278d: mov rbx, rdx
    rbx = v15042;

    // 0x142b827b5: or r9, rax
    r9 = v15124;

    // 0x142b827f9: mov rbx, qword ptr [rbp - 0x168]
    rbx = v12457;

    // 0x142b82800: mov r12, qword ptr [rbp - 0x158]
    r12 = v12652;

    // 0x142b82807: mov r13, qword ptr [rbp - 0x140]
    r13 = v12884;

    // 0x142b82818: mov r12, qword ptr [rbp - 0x190]
    r12 = v9326;

    // 0x142b8281f: mov rax, qword ptr [rbp - 0x30]
    rax = v14143;

    // 0x142b82827: mov rax, qword ptr [rbp - 0x60]
    rax = v14475;

    // 0x142b82835: mov rax, qword ptr [rbp - 0x98]
    rax = v14813;

    // 0x142b8286f: or rax, rcx
    rax = v15395;

    // 0x142b82872: mov r8, qword ptr [rbp - 0xd8]
    r8 = v9853;

    // 0x142b82879: lea rcx, [rdi + r8]
    rcx = t339;

    // 0x142b8287d: neg rdi
    rdi = t340;

    // 0x142b82880: mov rdx, rdi
    rdx = v15413;

    // 0x142b82883: sub rdx, r8
    rdx = t341;

    // 0x142b8288d: add rax, rdx
    rax = v15423;

    // 0x142b82890: add rsi, rdx
    rsi = v15423;

    // 0x142b82893: mov r15, qword ptr [rbp - 0xa8]
    r15 = v13842;

    // 0x142b8289a: imul rax, r15
    rax = v15442;

    // 0x142b8289e: add rcx, rax
    rcx = t342;

    // 0x142b828a1: sub rsi, rax
    rsi = t343;

    // 0x142b828a4: sub rdi, rax
    rdi = t344;

    // 0x142b828a7: mov r13, qword ptr [rbp - 0xe8]
    r13 = v14012;

    // 0x142b828b2: add rcx, rsi
    rcx = v15464;

    // 0x142b828b5: sub rdi, rsi
    rdi = v15480;

    // 0x142b828c0: add rdi, rcx
    rdi = v15494;

    // 0x142b828cb: mov r14, qword ptr [rbp - 0x18]
    r14 = v9707;

    // 0x142b828d8: mov rbx, qword ptr [rbp - 0x188]
    rbx = v10483;

    // 0x142b828ff: mov rax, rbx
    rax = v15552;

    // 0x142b82902: add rax, rdi
    rax = v15571;

    // 0x142b8290a: add rdx, rax
    rdx = v15585;

    // 0x142b82917: mov r11, qword ptr [rbp - 0x90]
    r11 = v10046;

    // 0x142b8291e: mov r8, r11
    r8 = v15599;

    // 0x142b82921: xor r8, rsi
    r8 = t345;

    // 0x142b82924: imul r8, rsi
    r8 = t346;

    // 0x142b82928: mov rcx, r8
    rcx = v15610;

    // 0x142b8292b: shr rcx, 0x3c
    rcx = t347;

    // 0x142b8292f: mov r9, r8
    r9 = v15610;

    // 0x142b82932: shr r9, 0x20
    r9 = t348;

    // 0x142b82936: shr r9, cl
    r9 = t349;

    // 0x142b82939: sub rdi, rax
    rdi = v15571;

    // 0x142b82946: xor r11, rax
    r11 = t350;

    // 0x142b82949: imul r11, rax
    r11 = t351;

    // 0x142b8294d: mov rcx, r11
    rcx = v15656;

    // 0x142b82950: shr rcx, 0x3c
    rcx = t352;

    // 0x142b82954: mov r10, r11
    r10 = v15656;

    // 0x142b82957: shr r10, 0x20
    r10 = t353;

    // 0x142b8295b: shr r10, cl
    r10 = t354;

    // 0x142b8295e: xor r8d, r9d
    r8 = t355;

    // 0x142b82961: imul esi, r8d
    rsi = t356;

    // 0x142b82965: xor r11d, r10d
    r11 = t357;

    // 0x142b82968: imul eax, r11d
    rax = t358;

    // 0x142b8296c: xor eax, esi
    rax = t359;

    // 0x142b8296e: xor al, 0xe2
    rax = t360;

    // 0x142b82970: add al, 0x68
    rax = t361;

    // 0x142b82972: mov ecx, eax
    rcx = t362;

    // 0x142b82974: mov rsi, rbx
    rsi = v15552;

    // 0x142b82979: add rsi, rdi
    rsi = v15639;

    // 0x142b8297c: mov r10, qword ptr [rbp - 0x80]
    r10 = v11268;

    // 0x142b82984: mov r9, qword ptr [rbp - 0xc0]
    r9 = v9866;

    // 0x142b8298f: sub rax, rsi
    rax = v15762;

    // 0x142b82992: mov r8, rsi
    r8 = v15756;

    // 0x142b82995: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v14377;

    // 0x142b829ad: add rcx, rdi
    rcx = v15782;

    // 0x142b829b0: sub rcx, rsi
    rcx = v15789;

    // 0x142b829b3: sub rcx, rax
    rcx = v15797;

    // 0x142b829d1: add rcx, rdi
    rcx = v15639;

    // 0x142b829d4: add rdx, r8
    rdx = v15772;

    // 0x142b829d7: sub rcx, r8
    rcx = v15829;

    // 0x142b829da: add rdx, rax
    rdx = v15776;

    // 0x142b829dd: sub rcx, rax
    rcx = v15845;

    // 0x142b829e0: imul rsi, r15
    rsi = v15815;

    // 0x142b829e4: add rdx, rsi
    rdx = v15869;

    // 0x142b829ef: add rcx, rdx
    rcx = v15873;

    // 0x142b82a0b: mov rax, qword ptr [rbp - 0x1a0]
    rax = v10012;

    // 0x142b82a12: mov rdx, qword ptr [rbp - 0x68]
    rdx = v14780;

    // 0x142b82a16: imul rax, rdx
    rax = t363;

    // 0x142b82a1a: add rax, rsi
    rax = t364;

    // 0x142b82a25: mov rax, qword ptr [rbp - 0x1b0]
    rax = v9879;

    // 0x142b82a2c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v12586;

    // 0x142b82a30: sub rax, rcx
    rax = t365;

    // 0x142b82a33: imul rax, rdx
    rax = t366;

    // 0x142b82a37: add rax, rcx
    rax = t367;

    // 0x142b82a42: mov rax, qword ptr [rbp - 0x48]
    rax = v10272;

    // 0x142b82a49: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v11874;

    // 0x142b82a58: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v9918;

    // 0x142b82a5f: mov rdi, r8
    rdi = v16016;

    // 0x142b82a66: mov r9, qword ptr [rbp - 0x1c0]
    r9 = v9905;

    // 0x142b82a6d: mov rax, r9
    rax = v16024;

    // 0x142b82a73: mov rcx, rdx
    rcx = v16029;

    // 0x142b82a76: or rcx, rdi
    rcx = v16020;

    // 0x142b82a98: add rdx, rdi
    rdx = v16050;

    // 0x142b82a9b: add rdx, rcx
    rdx = v16044;

    // 0x142b82a9e: add rax, r9
    rax = v16024;

    // 0x142b82ab4: mov rdx, qword ptr [rbp - 0x1d0]
    rdx = v9931;

    // 0x142b82abb: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v9993;

    // 0x142b82ac2: lea rax, [rdi + rdx]
    rax = t368;

    // 0x142b82ac6: imul rax, qword ptr [rbp - 0x28]
    rax = t369;

    // 0x142b82acb: mov r8, qword ptr [rbp - 0xb8]
    r8 = v12060;

    // 0x142b82ad2: add r8, rdi
    r8 = v16115;

    // 0x142b82ad5: sub r8, rax
    r8 = t370;

    // 0x142b82ad8: imul r8, qword ptr [rbp - 0x78]
    r8 = v16133;

    // 0x142b82ae7: imul rcx, rdx
    rcx = t371;

    // 0x142b82aeb: add rcx, rdi
    rcx = t372;

    // 0x142b82aee: sub rcx, rax
    rcx = t373;

    // 0x142b82af1: add rax, rsi
    rax = t374;

    // 0x142b82af4: sub rcx, r8
    rcx = t375;

    // 0x142b82af7: add rax, r8
    rax = t376;

    // 0x142b82afa: mov r11, qword ptr [rbp - 0xb0]
    r11 = v14137;

    // 0x142b82b05: add rax, rcx
    rax = v16183;

    // 0x142b82b1a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v13294;

    // 0x142b82b1e: imul rax, rdx
    rax = v16216;

    // 0x142b82b2c: imul rcx, rdx
    rcx = v16224;

    // 0x142b82b49: sub rcx, rdx
    rcx = v16226;

    // 0x142b82b64: sub rcx, rsi
    rcx = v16252;

    // 0x142b82b74: add rax, qword ptr [rbp - 0xe0]
    rax = t377;

    // 0x142b82b7b: add rax, rdx
    rax = v16300;

    // 0x142b82b82: add rax, rsi
    rax = v16308;

    // 0x142b82b8f: add rcx, rax
    rcx = t378;

    // 0x142b82b92: add rcx, rdi
    rcx = v16330;

    // 0x142b82ba7: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12987;

    // 0x142b82bc7: add rcx, rsi
    rcx = v16371;

    // 0x142b82bca: imul rcx, r10
    rcx = t379;

    // 0x142b82bce: sub rsi, rcx
    rsi = t380;

    // 0x142b82bdb: lea rdi, [rsi + rdx]
    rdi = t381;

    // 0x142b82bdf: imul rdi, rbx
    rdi = v16395;

    // 0x142b82be3: sub rsi, rdi
    rsi = t382;

    // 0x142b82bf0: add r8, rsi
    r8 = t383;

    // 0x142b82bf3: imul r8, r15
    r8 = v16411;

    // 0x142b82bf7: sub rsi, r8
    rsi = t384;

    // 0x142b82bfa: add rdx, rsi
    rdx = t385;

    // 0x142b82c01: sub rsi, rdx
    rsi = v16423;

    // 0x142b82c0e: add r9, rsi
    r9 = t386;

    // 0x142b82c15: add rax, qword ptr [rbp - 0x58]
    rax = v9840;

    // 0x142b82c19: add rax, rcx
    rax = t387;

    // 0x142b82c1c: add rax, rdi
    rax = t388;

    // 0x142b82c1f: add rax, r8
    rax = t389;

    // 0x142b82c22: add rax, rdx
    rax = v16489;

    // 0x142b82c25: add rax, r9
    rax = v16497;

    // 0x142b82c32: add rcx, rax
    rcx = t390;

    // 0x142b82c35: add rcx, qword ptr [rbp - 0x30]
    rcx = t391;

    // 0x142b82c40: pop rbp
    rbp = v9639;

    // 0x14040b91c: mov rsp, r12
    rsp = v15283;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v15298;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v14746;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v15322;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v14906;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v15018;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v15514;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15893;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v15930;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v15965;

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
    rdx = v16197;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v16563;

    // 0x14014ff7b: mov rax, rcx
    rax = v16557;

    // 0x14014ff88: mov r10, rsi
    r10 = v16691;

    // 0x14014ff8b: imul r10, r8
    r10 = t392;

    // 0x14014ff8f: mov rbx, r10
    rbx = v16699;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t393;

    // 0x14014ff96: mov rcx, r10
    rcx = v16699;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t394;

    // 0x14014ff9d: shr rbx, cl
    rbx = t395;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v16613;

    // 0x14014ffa3: xor rbx, r10
    rbx = t396;

    // 0x14014ffa6: imul rbx, r8
    rbx = t397;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t398;

    // 0x14014ffad: shl rax, 0x30
    rax = t399;

    // 0x14014ffb1: or rax, r9
    rax = t400;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t401;

    // 0x14014ffc9: neg rcx
    rcx = t402;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t403;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t404;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t405;

    // 0x14014fff8: imul rdx, rbx
    rdx = t406;

    // 0x140150003: sub r9, rdx
    r9 = t407;

    // 0x140150006: mov rdx, rax
    rdx = v16755;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t408;
    *(uint8_t*)0x7fff001fee4e = t409;
    *(uint8_t*)0x7fff001fee4d = t410;
    *(uint8_t*)0x7fff001fee4c = t411;
    *(uint8_t*)0x7fff001fee4b = t412;
    *(uint8_t*)0x7fff001fee4a = t413;
    *(uint8_t*)0x7fff001fee49 = t414;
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
    *(uint8_t*)0x7fff001fee77 = t415;
    *(uint8_t*)0x7fff001fee76 = t416;
    *(uint8_t*)0x7fff001fee75 = t417;
    *(uint8_t*)0x7fff001fee74 = t418;
    *(uint8_t*)0x7fff001fee73 = t419;
    *(uint8_t*)0x7fff001fee72 = t420;
    *(uint8_t*)0x7fff001fee71 = t421;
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
    *(uint8_t*)0x7fff001fee97 = t422;
    *(uint8_t*)0x7fff001fee96 = t423;
    *(uint8_t*)0x7fff001fee95 = t424;
    *(uint8_t*)0x7fff001fee94 = t425;
    *(uint8_t*)0x7fff001fee93 = t426;
    *(uint8_t*)0x7fff001fee92 = t427;
    *(uint8_t*)0x7fff001fee91 = t428;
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
    *(uint8_t*)0x7fff001feecf = t429;
    *(uint8_t*)0x7fff001feece = t430;
    *(uint8_t*)0x7fff001feecd = t431;
    *(uint8_t*)0x7fff001feecc = t432;
    *(uint8_t*)0x7fff001feecb = t433;
    *(uint8_t*)0x7fff001feeca = t434;
    *(uint8_t*)0x7fff001feec9 = t435;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t436;
    *(uint8_t*)0x7fff001fee26 = t437;
    *(uint8_t*)0x7fff001fee25 = t438;
    *(uint8_t*)0x7fff001fee24 = t439;
    *(uint8_t*)0x7fff001fee23 = t440;
    *(uint8_t*)0x7fff001fee22 = t441;
    *(uint8_t*)0x7fff001fee21 = t442;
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
    *(uint8_t*)0x7fff001fef2f = t443;
    *(uint8_t*)0x7fff001fef2e = t444;
    *(uint8_t*)0x7fff001fef2d = t445;
    *(uint8_t*)0x7fff001fef2c = t446;
    *(uint8_t*)0x7fff001fef2b = t447;
    *(uint8_t*)0x7fff001fef2a = t448;
    *(uint8_t*)0x7fff001fef29 = t449;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t450;
    *(uint8_t*)0x7fff001fef3e = t451;
    *(uint8_t*)0x7fff001fef3d = t452;
    *(uint8_t*)0x7fff001fef3c = t453;
    *(uint8_t*)0x7fff001fef3b = t454;
    *(uint8_t*)0x7fff001fef3a = t455;
    *(uint8_t*)0x7fff001fef39 = t456;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t457;
    *(uint8_t*)0x7fff001fef46 = t458;
    *(uint8_t*)0x7fff001fef45 = t459;
    *(uint8_t*)0x7fff001fef44 = t460;
    *(uint8_t*)0x7fff001fef43 = t461;
    *(uint8_t*)0x7fff001fef42 = t462;
    *(uint8_t*)0x7fff001fef41 = t463;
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
    *(uint8_t*)0x7fff001fef67 = t464;
    *(uint8_t*)0x7fff001fef66 = t465;
    *(uint8_t*)0x7fff001fef65 = t466;
    *(uint8_t*)0x7fff001fef64 = t467;
    *(uint8_t*)0x7fff001fef63 = t468;
    *(uint8_t*)0x7fff001fef62 = t469;
    *(uint8_t*)0x7fff001fef61 = t470;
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
    *(uint8_t*)0x7fff001fef97 = t471;
    *(uint8_t*)0x7fff001fef96 = t472;
    *(uint8_t*)0x7fff001fef95 = t473;
    *(uint8_t*)0x7fff001fef94 = t474;
    *(uint8_t*)0x7fff001fef93 = t475;
    *(uint8_t*)0x7fff001fef92 = t476;
    *(uint8_t*)0x7fff001fef91 = t477;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t478;
    *(uint8_t*)0x7fff001fef9e = t479;
    *(uint8_t*)0x7fff001fef9d = t480;
    *(uint8_t*)0x7fff001fef9c = t481;
    *(uint8_t*)0x7fff001fef9b = t482;
    *(uint8_t*)0x7fff001fef9a = t483;
    *(uint8_t*)0x7fff001fef99 = t484;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t485;
    *(uint8_t*)0x7fff001fefb6 = t486;
    *(uint8_t*)0x7fff001fefb5 = t487;
    *(uint8_t*)0x7fff001fefb4 = t488;
    *(uint8_t*)0x7fff001fefb3 = t489;
    *(uint8_t*)0x7fff001fefb2 = t490;
    *(uint8_t*)0x7fff001fefb1 = t491;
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

    // 0x1403c2b6d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1413e7cba: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1413e7ccb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1419c1506: push rbp
    *(uint8_t*)0x7fff001fee37 = t464;
    *(uint8_t*)0x7fff001fee36 = t465;
    *(uint8_t*)0x7fff001fee35 = t466;
    *(uint8_t*)0x7fff001fee34 = t467;
    *(uint8_t*)0x7fff001fee33 = t468;
    *(uint8_t*)0x7fff001fee32 = t469;
    *(uint8_t*)0x7fff001fee31 = t470;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1419c1515: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x1419c1521: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = t492;
    *(uint8_t*)0x7fff001fecc6 = t493;
    *(uint8_t*)0x7fff001fecc5 = t494;
    *(uint8_t*)0x7fff001fecc4 = t495;
    *(uint8_t*)0x7fff001fecc3 = t496;
    *(uint8_t*)0x7fff001fecc2 = t497;
    *(uint8_t*)0x7fff001fecc1 = t498;
    *(uint64_t*)0x7fff001fecc0 = v2805;

    // 0x1419c152d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t499;
    *(uint8_t*)0x7fff001fedae = t500;
    *(uint8_t*)0x7fff001fedad = t501;
    *(uint8_t*)0x7fff001fedac = t502;
    *(uint8_t*)0x7fff001fedab = t503;
    *(uint8_t*)0x7fff001fedaa = t504;
    *(uint8_t*)0x7fff001feda9 = t505;
    *(uint64_t*)0x7fff001feda8 = v2818;

    // 0x1419c1539: mov qword ptr [rbp - 0x178], rax
    *(uint64_t*)0x7fff001fecb8 = v2831;

    // 0x1419c1550: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2846;

    // 0x1419c156d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x12227354fa1c5fd4;

    // 0x1419c1599: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t506;
    *(uint8_t*)0x7fff001fee16 = t507;
    *(uint8_t*)0x7fff001fee15 = t508;
    *(uint8_t*)0x7fff001fee14 = t509;
    *(uint8_t*)0x7fff001fee13 = t510;
    *(uint8_t*)0x7fff001fee12 = t511;
    *(uint8_t*)0x7fff001fee11 = t512;
    *(uint64_t*)0x7fff001fee10 = v2919;

    // 0x1419c15a4: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v2844;

    // 0x1419c15b3: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v2963;

    // 0x1419c15c2: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t513;
    *(uint8_t*)0x7fff001fed86 = t514;
    *(uint8_t*)0x7fff001fed85 = t515;
    *(uint8_t*)0x7fff001fed84 = t516;
    *(uint8_t*)0x7fff001fed83 = t517;
    *(uint8_t*)0x7fff001fed82 = t518;
    *(uint8_t*)0x7fff001fed81 = t519;
    *(uint64_t*)0x7fff001fed80 = v2976;

    // 0x1419c15d1: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v2989;

    // 0x1419c15e0: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t520;
    *(uint8_t*)0x7fff001fed2e = t521;
    *(uint8_t*)0x7fff001fed2d = t522;
    *(uint8_t*)0x7fff001fed2c = t523;
    *(uint8_t*)0x7fff001fed2b = t524;
    *(uint8_t*)0x7fff001fed2a = t525;
    *(uint8_t*)0x7fff001fed29 = t526;
    *(uint64_t*)0x7fff001fed28 = v3002;

    // 0x1419c15ef: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t527;
    *(uint8_t*)0x7fff001fee1e = t528;
    *(uint8_t*)0x7fff001fee1d = t529;
    *(uint8_t*)0x7fff001fee1c = t530;
    *(uint8_t*)0x7fff001fee1b = t531;
    *(uint8_t*)0x7fff001fee1a = t532;
    *(uint8_t*)0x7fff001fee19 = t533;
    *(uint64_t*)0x7fff001fee18 = v3015;

    // 0x1419c15fb: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t534;
    *(uint8_t*)0x7fff001fee06 = t535;
    *(uint8_t*)0x7fff001fee05 = t536;
    *(uint8_t*)0x7fff001fee04 = t537;
    *(uint8_t*)0x7fff001fee03 = t538;
    *(uint8_t*)0x7fff001fee02 = t539;
    *(uint8_t*)0x7fff001fee01 = t540;
    *(uint64_t*)0x7fff001fee00 = v3028;

    // 0x1419c1607: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v3041;

    // 0x1419c1616: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3054;

    // 0x1419c1640: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3075;

    // 0x1419c164a: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t541;
    *(uint8_t*)0x7fff001fecae = t542;
    *(uint8_t*)0x7fff001fecad = t543;
    *(uint8_t*)0x7fff001fecac = t544;
    *(uint8_t*)0x7fff001fecab = t545;
    *(uint8_t*)0x7fff001fecaa = t546;
    *(uint8_t*)0x7fff001feca9 = t547;
    *(uint64_t*)0x7fff001feca8 = v3094;

    // 0x1419c166a: lea eax, [r8 + r15]
    *(bytes<0>*)<sym> = t548;

    // 0x1419c166e: and eax, esi
    *(bytes<0>*)<sym> = t549;

    // 0x1419c1670: lea ecx, [r8 + r15]
    *(bytes<0>*)<sym> = t548;

    // 0x1419c1674: add ecx, 0x1c
    *(bytes<0>*)<sym> = t550;

    // 0x1419c1677: and ecx, esi
    *(bytes<0>*)<sym> = t551;

    // 0x1419c168f: cmp r11d, eax
    *(bytes<0>*)<sym> = t552;

    // 0x1419c1696: lea r11d, [r10 + rdi]
    *(bytes<0>*)<sym> = t553;

    // 0x1419c169e: and r14d, esi
    *(bytes<0>*)<sym> = t554;

    // 0x1419c16a1: cmp ecx, eax
    *(bytes<0>*)<sym> = t555;

    // 0x1419c16a3: adc r9d, r11d
    *(bytes<0>*)<sym> = t556;

    // 0x1419c16b0: and eax, esi
    *(bytes<0>*)<sym> = t557;

    // 0x1419c16bd: cmp eax, r14d
    *(bytes<0>*)<sym> = t558;

    // 0x1419c16c0: mov eax, r9d
    *(bytes<0>*)<sym> = t559;

    // 0x1419c16ca: cmp ebx, r14d
    *(bytes<0>*)<sym> = t560;

    // 0x1419c16d3: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = t554;

    // 0x1419c16dd: and ebx, r10d
    *(bytes<0>*)<sym> = t561;

    // 0x1419c16e0: or ebx, r8d
    *(bytes<0>*)<sym> = t562;

    // 0x1419c16e3: add ebx, eax
    *(bytes<0>*)<sym> = t563;

    // 0x1419c1706: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2887;

    // 0x1419c174d: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t564;
    *(uint8_t*)0x7fff001feda6 = t565;
    *(uint8_t*)0x7fff001feda5 = t566;
    *(uint8_t*)0x7fff001feda4 = t567;
    *(uint8_t*)0x7fff001feda3 = t568;
    *(uint8_t*)0x7fff001feda2 = t569;
    *(uint8_t*)0x7fff001feda1 = t570;
    *(uint64_t*)0x7fff001feda0 = v3126;

    // 0x1419c1754: lea r11d, [rcx + r15]
    *(bytes<0>*)<sym> = t548;

    // 0x1419c1758: and r11d, esi
    *(bytes<0>*)<sym> = t571;

    // 0x1419c175b: lea edx, [rcx + r15]
    *(bytes<0>*)<sym> = t548;

    // 0x1419c175f: add edx, 0x1c
    *(bytes<0>*)<sym> = t572;

    // 0x1419c1762: and edx, esi
    *(bytes<0>*)<sym> = t573;

    // 0x1419c1767: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3453;

    // 0x1419c1777: cmp eax, r11d
    *(bytes<0>*)<sym> = t574;

    // 0x1419c177d: add edi, ebx
    *(bytes<0>*)<sym> = t575;

    // 0x1419c1782: and esi, r10d
    *(bytes<0>*)<sym> = t576;

    // 0x1419c1788: cmp edx, 0x1c
    *(bytes<0>*)<sym> = t577;

    // 0x1419c178f: add r10d, r11d
    *(bytes<0>*)<sym> = t578;

    // 0x1419c17a3: add eax, r9d
    *(bytes<0>*)<sym> = t559;

    // 0x1419c17a9: cmp r14d, esi
    *(bytes<0>*)<sym> = t579;

    // 0x1419c17b2: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = t580;

    // 0x1419c17bc: and esi, ebx
    *(bytes<0>*)<sym> = t581;

    // 0x1419c17be: or esi, r9d
    *(bytes<0>*)<sym> = t582;

    // 0x1419c17c3: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = t583;

    // 0x1419c17ce: and edi, r11d
    *(bytes<0>*)<sym> = t584;

    // 0x1419c17d1: add edi, eax
    *(bytes<0>*)<sym> = t585;

    // 0x1419c17d3: add edi, esi
    *(bytes<0>*)<sym> = t586;

    // 0x1419c17df: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t587;
    *(uint8_t*)0x7fff001fedf6 = t588;
    *(uint8_t*)0x7fff001fedf5 = t589;
    *(uint8_t*)0x7fff001fedf4 = t590;
    *(uint8_t*)0x7fff001fedf3 = t591;
    *(uint8_t*)0x7fff001fedf2 = t592;
    *(uint8_t*)0x7fff001fedf1 = t593;
    *(uint64_t*)0x7fff001fedf0 = v3742;

    // 0x1419c1839: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x1419c184d: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v3777;

    // 0x1419c185b: cmp al, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419c1866: cmp r9b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419c1894: cmp r12b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419c189e: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419c18ac: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419c18b7: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419c197b: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4320;

    // 0x1419c19ae: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t594;
    *(uint8_t*)0x7fff001fedd6 = t595;
    *(uint8_t*)0x7fff001fedd5 = t596;
    *(uint8_t*)0x7fff001fedd4 = t597;
    *(uint8_t*)0x7fff001fedd3 = t598;
    *(uint8_t*)0x7fff001fedd2 = t599;
    *(uint8_t*)0x7fff001fedd1 = t600;
    *(uint64_t*)0x7fff001fedd0 = v4205;

    // 0x1419c19c4: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v4418;

    // 0x1419c1a17: cmp r14, rax
    *(bytes<0>*)<sym> = t601;

    // 0x1419c1a1d: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v4528;

    // 0x1419c1a2c: and eax, r9d
    *(bytes<0>*)<sym> = t602;

    // 0x1419c1a5b: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v4597;

    // 0x1419c1a8a: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t603;
    *(uint8_t*)0x7fff001fedf6 = t604;
    *(uint8_t*)0x7fff001fedf5 = t605;
    *(uint8_t*)0x7fff001fedf4 = t606;
    *(uint8_t*)0x7fff001fedf3 = t607;
    *(uint8_t*)0x7fff001fedf2 = t608;
    *(uint8_t*)0x7fff001fedf1 = t609;
    *(uint64_t*)0x7fff001fedf0 = v4557;

    // 0x1419c1a9c: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7fff001fed57 = t610;
    *(uint8_t*)0x7fff001fed56 = t611;
    *(uint8_t*)0x7fff001fed55 = t612;
    *(uint8_t*)0x7fff001fed54 = t613;
    *(uint8_t*)0x7fff001fed53 = t614;
    *(uint8_t*)0x7fff001fed52 = t615;
    *(uint8_t*)0x7fff001fed51 = t616;
    *(uint64_t*)0x7fff001fed50 = v4676;

    // 0x1419c1ad7: mov qword ptr [rbp - 0x158], rsi
    *(uint64_t*)0x7fff001fecd8 = v4724;

    // 0x1419c1ae7: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v4745;

    // 0x1419c1afc: movdqu xmmword ptr [rax + r15], xmm0
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x1419c1b98: mov qword ptr [rdx + rax], rdi
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v4923;

    // 0x1419c1c7f: mov qword ptr [rbp - 0x100], rbx
    *(uint64_t*)0x7fff001fed30 = v5043;

    // 0x1419c1cab: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v5160;

    // 0x1419c1cfb: mov dword ptr [rbp - 0xc8], r10d
    *(uint32_t*)0x7fff001fed68 = 0x1;

    // 0x1419c1d2e: mov dword ptr [rax + rcx], ebx
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint8_t*)0x18 = 0x0;
    *(uint32_t*)0x18 = 0x0;

    // 0x1419c1d31: mov word ptr [rsi + rcx], r9w
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x0;
    *(uint16_t*)0x1c = 0x0;

    // 0x1419c1d4f: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419c1d57: mov dword ptr [rbp - 0xc4], ecx
    *(uint32_t*)0x7fff001fed6c = 0x1;

    // 0x1419c1d78: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5469;

    // 0x1419c1df7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t617;
    *(uint8_t*)0x7fff001fee1e = t618;
    *(uint8_t*)0x7fff001fee1d = t619;
    *(uint8_t*)0x7fff001fee1c = t620;
    *(uint8_t*)0x7fff001fee1b = t621;
    *(uint8_t*)0x7fff001fee1a = t622;
    *(uint8_t*)0x7fff001fee19 = t623;
    *(uint64_t*)0x7fff001fee18 = v5621;

    // 0x1419c1e10: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1419c1e54: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v5746;

    // 0x1419c1e9f: mov dword ptr [rbp - 0x4c], eax
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x1419c1f1d: mov dword ptr [rbp - 0x44], eax
    *(uint32_t*)0x7fff001fedec = 0x1;

    // 0x1419c1f4f: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v5976;

    // 0x1419c2030: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v6328;

    // 0x1419c205f: mov dword ptr [rbp - 0x48], r15d
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x1419c2099: mov qword ptr [rbp - 0x138], r8
    *(uint64_t*)0x7fff001fecf8 = v6464;

    // 0x1419c20ad: mov qword ptr [rbp - 0x130], rbx
    *(uint64_t*)0x7fff001fed00 = v6484;

    // 0x1419c20cb: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v6529;

    // 0x1419c21cd: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t624;
    *(uint8_t*)0x7fff001fee16 = t625;
    *(uint8_t*)0x7fff001fee15 = t626;
    *(uint8_t*)0x7fff001fee14 = t627;
    *(uint8_t*)0x7fff001fee13 = t628;
    *(uint8_t*)0x7fff001fee12 = t629;
    *(uint8_t*)0x7fff001fee11 = t630;
    *(uint64_t*)0x7fff001fee10 = v6817;

    // 0x1419c2225: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb0b9da09ab0120fc;

    // 0x1419c2235: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v6937;

    // 0x1419c229d: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v7061;

    // 0x1419c22dd: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v7015;

    // 0x1419c22e1: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v7149;

    // 0x1419c235d: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v7305;

    // 0x1419c237b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7344;

    // 0x1419c23a3: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x4bc26c77d4fc77a5;

    // 0x1419c23ed: mov dword ptr [r12 + rbx], ecx
    *(uint32_t*)0x7fff001feca0 = 0x1;

    // 0x1419c2405: cmp r9, rax
    *(bytes<0>*)<sym> = 0xad0e7fe1539975d;

    // 0x1419c240c: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1419c2420: mov qword ptr [rbp - 0x120], r10
    *(uint64_t*)0x7fff001fed10 = v7250;

    // 0x1419c2443: mov dword ptr [rcx + rbx], r15d
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint32_t*)0x0 = 0x1;

    // 0x1419c2461: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xaf980a570796cbf5;

    // 0x1419c24ab: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v7703;

    // 0x1419c24fc: mov qword ptr [rbp - 0x118], r10
    *(uint64_t*)0x7fff001fed18 = v7808;

    // 0x1419c2535: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t631;
    *(uint8_t*)0x7fff001fedb6 = t632;
    *(uint8_t*)0x7fff001fedb5 = t633;
    *(uint8_t*)0x7fff001fedb4 = t634;
    *(uint8_t*)0x7fff001fedb3 = t635;
    *(uint8_t*)0x7fff001fedb2 = t636;
    *(uint8_t*)0x7fff001fedb1 = t637;
    *(uint64_t*)0x7fff001fedb0 = v7888;

    // 0x1419c2575: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v7943;

    // 0x1419c25db: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v7877;

    // 0x1419c25f3: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v7641;

    // 0x1419c25fa: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v8118;

    // 0x1419c260c: mov qword ptr [r11], r9
    *(uint8_t*)0x7fff001fee47 = t638;
    *(uint8_t*)0x7fff001fee46 = t639;
    *(uint8_t*)0x7fff001fee45 = t640;
    *(uint8_t*)0x7fff001fee44 = t641;
    *(uint8_t*)0x7fff001fee43 = t642;
    *(uint8_t*)0x7fff001fee42 = t643;
    *(uint8_t*)0x7fff001fee41 = t644;
    *(uint64_t*)0x7fff001fee40 = v7896;

    // 0x1419c260f: mov qword ptr [r11 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t645;
    *(uint8_t*)0x7fff001fee4e = t646;
    *(uint8_t*)0x7fff001fee4d = t647;
    *(uint8_t*)0x7fff001fee4c = t648;
    *(uint8_t*)0x7fff001fee4b = t649;
    *(uint8_t*)0x7fff001fee4a = t650;
    *(uint8_t*)0x7fff001fee49 = t651;
    *(uint64_t*)0x7fff001fee48 = v8140;

    // 0x1419c262e: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t652;
    *(uint8_t*)0x7fff001fedc6 = t653;
    *(uint8_t*)0x7fff001fedc5 = t654;
    *(uint8_t*)0x7fff001fedc4 = t655;
    *(uint8_t*)0x7fff001fedc3 = t656;
    *(uint8_t*)0x7fff001fedc2 = t657;
    *(uint8_t*)0x7fff001fedc1 = t658;
    *(uint64_t*)0x7fff001fedc0 = v8191;

    // 0x1419c2635: mov qword ptr [r11 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t659;
    *(uint8_t*)0x7fff001fee76 = t660;
    *(uint8_t*)0x7fff001fee75 = t661;
    *(uint8_t*)0x7fff001fee74 = t662;
    *(uint8_t*)0x7fff001fee73 = t663;
    *(uint8_t*)0x7fff001fee72 = t664;
    *(uint8_t*)0x7fff001fee71 = t665;
    *(uint64_t*)0x7fff001fee70 = v8213;

    // 0x1419c26a3: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t666;
    *(uint8_t*)0x7fff001fed86 = t667;
    *(uint8_t*)0x7fff001fed85 = t668;
    *(uint8_t*)0x7fff001fed84 = t669;
    *(uint8_t*)0x7fff001fed83 = t670;
    *(uint8_t*)0x7fff001fed82 = t671;
    *(uint8_t*)0x7fff001fed81 = t672;
    *(uint64_t*)0x7fff001fed80 = v8331;

    // 0x1419c26aa: xor eax, r8d
    *(bytes<0>*)<sym> = t673;

    // 0x1419c26ad: imul edx, eax
    *(bytes<0>*)<sym> = t674;

    // 0x1419c26d2: xor r9d, r8d
    *(bytes<0>*)<sym> = t675;

    // 0x1419c26d5: imul eax, r9d
    *(bytes<0>*)<sym> = t676;

    // 0x1419c26d9: xor eax, edx
    *(bytes<0>*)<sym> = t677;

    // 0x1419c26ed: mov ecx, eax
    *(bytes<0>*)<sym> = t678;

    // 0x1419c27c2: mov qword ptr [rbp - 0x88], r15
    *(uint64_t*)0x7fff001feda8 = v8236;

    // 0x1419c27d8: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v8720;

    // 0x1419c27df: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t679;
    *(uint8_t*)0x7fff001fed7e = t680;
    *(uint8_t*)0x7fff001fed7d = t681;
    *(uint8_t*)0x7fff001fed7c = t682;
    *(uint8_t*)0x7fff001fed7b = t683;
    *(uint8_t*)0x7fff001fed7a = t684;
    *(uint8_t*)0x7fff001fed79 = t685;
    *(uint64_t*)0x7fff001fed78 = v8739;

    // 0x1419c27ff: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8772;

    // 0x1419c2803: sbb qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v8772;

    // 0x1419c2842: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v8866;

    // 0x1419c285d: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t686;
    *(uint8_t*)0x7fff001fef2e = t687;
    *(uint8_t*)0x7fff001fef2d = t688;
    *(uint8_t*)0x7fff001fef2c = t689;
    *(uint8_t*)0x7fff001fef2b = t690;
    *(uint8_t*)0x7fff001fef2a = t691;
    *(uint8_t*)0x7fff001fef29 = t692;
    *(uint64_t*)0x7fff001fef28 = v8897;

    // 0x1419c28d1: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v9013;

    // 0x1419c28db: mov qword ptr [r15 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v8677;

    // 0x1419c29eb: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t693;
    *(uint8_t*)0x7fff001fef3e = t694;
    *(uint8_t*)0x7fff001fef3d = t695;
    *(uint8_t*)0x7fff001fef3c = t696;
    *(uint8_t*)0x7fff001fef3b = t697;
    *(uint8_t*)0x7fff001fef3a = t698;
    *(uint8_t*)0x7fff001fef39 = t699;
    *(uint64_t*)0x7fff001fef38 = v9328;

    // 0x1419c2a01: mov qword ptr [r12 + 0x160], rdx
    *(uint64_t*)0x7fff001fefa0 = v9349;

    // 0x1419c2a09: mov qword ptr [r12 + 0x168], rax
    *(uint64_t*)0x7fff001fefa8 = v9357;

    // 0x1419c2a28: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t700;
    *(uint8_t*)0x7fff001fefb6 = t701;
    *(uint8_t*)0x7fff001fefb5 = t702;
    *(uint8_t*)0x7fff001fefb4 = t703;
    *(uint8_t*)0x7fff001fefb3 = t704;
    *(uint8_t*)0x7fff001fefb2 = t705;
    *(uint8_t*)0x7fff001fefb1 = t706;
    *(uint64_t*)0x7fff001fefb0 = v9401;

    // 0x1419c2ab7: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9550;

    // 0x142b8165f: push rbp
    *(uint8_t*)0x7fff001fee37 = t707;
    *(uint8_t*)0x7fff001fee36 = t708;
    *(uint8_t*)0x7fff001fee35 = t709;
    *(uint8_t*)0x7fff001fee34 = t710;
    *(uint8_t*)0x7fff001fee33 = t711;
    *(uint8_t*)0x7fff001fee32 = t712;
    *(uint8_t*)0x7fff001fee31 = t713;
    *(uint64_t*)0x7fff001fee30 = v9639;

    // 0x142b8166e: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t714;
    *(uint8_t*)0x7fff001fed56 = t715;
    *(uint8_t*)0x7fff001fed55 = t716;
    *(uint8_t*)0x7fff001fed54 = t717;
    *(uint8_t*)0x7fff001fed53 = t718;
    *(uint8_t*)0x7fff001fed52 = t719;
    *(uint8_t*)0x7fff001fed51 = t720;
    *(uint64_t*)0x7fff001fed50 = v9666;

    // 0x142b8167a: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t721;
    *(uint8_t*)0x7fff001fedd6 = t722;
    *(uint8_t*)0x7fff001fedd5 = t723;
    *(uint8_t*)0x7fff001fedd4 = t724;
    *(uint8_t*)0x7fff001fedd3 = t725;
    *(uint8_t*)0x7fff001fedd2 = t726;
    *(uint8_t*)0x7fff001fedd1 = t727;
    *(uint64_t*)0x7fff001fedd0 = v9679;

    // 0x142b81683: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t728;
    *(uint8_t*)0x7fff001fedbe = t729;
    *(uint8_t*)0x7fff001fedbd = t730;
    *(uint8_t*)0x7fff001fedbc = t731;
    *(uint8_t*)0x7fff001fedbb = t732;
    *(uint8_t*)0x7fff001fedba = t733;
    *(uint8_t*)0x7fff001fedb9 = t734;
    *(uint64_t*)0x7fff001fedb8 = v9692;

    // 0x142b816ae: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa4c52d3e344cdb0b;

    // 0x142b816b1: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142b816c2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa4c52d3e344cdb0c;

    // 0x142b816eb: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v9781;

    // 0x142b81701: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t735;
    *(uint8_t*)0x7fff001fedc6 = t736;
    *(uint8_t*)0x7fff001fedc5 = t737;
    *(uint8_t*)0x7fff001fedc4 = t738;
    *(uint8_t*)0x7fff001fedc3 = t739;
    *(uint8_t*)0x7fff001fedc2 = t740;
    *(uint8_t*)0x7fff001fedc1 = t741;
    *(uint64_t*)0x7fff001fedc0 = v9814;

    // 0x142b8170d: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t742;
    *(uint8_t*)0x7fff001fec9e = t743;
    *(uint8_t*)0x7fff001fec9d = t744;
    *(uint8_t*)0x7fff001fec9c = t745;
    *(uint8_t*)0x7fff001fec9b = t746;
    *(uint8_t*)0x7fff001fec9a = t747;
    *(uint8_t*)0x7fff001fec99 = t748;
    *(uint64_t*)0x7fff001fec98 = v9827;

    // 0x142b8171c: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x3d;
    *(uint64_t*)0x7fff001fedd8 = v9840;

    // 0x142b81728: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t749;
    *(uint8_t*)0x7fff001fed5e = t750;
    *(uint8_t*)0x7fff001fed5d = t751;
    *(uint8_t*)0x7fff001fed5c = t752;
    *(uint8_t*)0x7fff001fed5b = t753;
    *(uint8_t*)0x7fff001fed5a = t754;
    *(uint8_t*)0x7fff001fed59 = t755;
    *(uint64_t*)0x7fff001fed58 = v9853;

    // 0x142b81737: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9866;

    // 0x142b81746: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = t756;
    *(uint8_t*)0x7fff001fec86 = t757;
    *(uint8_t*)0x7fff001fec85 = t758;
    *(uint8_t*)0x7fff001fec84 = t759;
    *(uint8_t*)0x7fff001fec83 = t760;
    *(uint8_t*)0x7fff001fec82 = t761;
    *(uint8_t*)0x7fff001fec81 = t762;
    *(uint64_t*)0x7fff001fec80 = v9879;

    // 0x142b81755: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t763;
    *(uint8_t*)0x7fff001fedce = t764;
    *(uint8_t*)0x7fff001fedcd = t765;
    *(uint8_t*)0x7fff001fedcc = t766;
    *(uint8_t*)0x7fff001fedcb = t767;
    *(uint8_t*)0x7fff001fedca = t768;
    *(uint8_t*)0x7fff001fedc9 = t769;
    *(uint64_t*)0x7fff001fedc8 = v9892;

    // 0x142b81761: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v9905;

    // 0x142b81770: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v9918;

    // 0x142b8177f: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = t770;
    *(uint8_t*)0x7fff001fec66 = t771;
    *(uint8_t*)0x7fff001fec65 = t772;
    *(uint8_t*)0x7fff001fec64 = t773;
    *(uint8_t*)0x7fff001fec63 = t774;
    *(uint8_t*)0x7fff001fec62 = t775;
    *(uint8_t*)0x7fff001fec61 = t776;
    *(uint64_t*)0x7fff001fec60 = v9931;

    // 0x142b817af: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v9705;

    // 0x142b817b3: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x9e;
    *(uint8_t*)0x7fff001fec8e = 0x97;
    *(uint8_t*)0x7fff001fec8d = 0x12;
    *(uint8_t*)0x7fff001fec8c = 0xdf;
    *(uint8_t*)0x7fff001fec8b = 0xc7;
    *(uint8_t*)0x7fff001fec8a = 0x55;
    *(uint8_t*)0x7fff001fec89 = 0xdf;
    *(uint64_t*)0x7fff001fec88 = v9959;

    // 0x142b817c7: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0xbe;
    *(uint8_t*)0x7fff001fec6e = 0x47;
    *(uint8_t*)0x7fff001fec6d = 0xb1;
    *(uint8_t*)0x7fff001fec6c = 0xda;
    *(uint8_t*)0x7fff001fec6b = 0x93;
    *(uint8_t*)0x7fff001fec6a = 0x3;
    *(uint8_t*)0x7fff001fec69 = 0xe6;
    *(uint64_t*)0x7fff001fec68 = v9993;

    // 0x142b817d1: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = t777;
    *(uint8_t*)0x7fff001fec96 = t778;
    *(uint8_t*)0x7fff001fec95 = t779;
    *(uint8_t*)0x7fff001fec94 = t780;
    *(uint8_t*)0x7fff001fec93 = t781;
    *(uint8_t*)0x7fff001fec92 = t782;
    *(uint8_t*)0x7fff001fec91 = t783;
    *(uint64_t*)0x7fff001fec90 = v10012;

    // 0x142b8181d: add eax, edi
    *(bytes<0>*)<sym> = t784;

    // 0x142b81821: cmp r8, r9
    *(bytes<0>*)<sym> = t785;

    // 0x142b81828: cmp r10, r9
    *(bytes<0>*)<sym> = t786;

    // 0x142b8182b: adc esi, eax
    *(bytes<0>*)<sym> = t787;

    // 0x142b81863: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v9749;

    // 0x142b81874: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0xf9;
    *(uint8_t*)0x7fff001fee1e = 0x38;
    *(uint8_t*)0x7fff001fee1d = 0xe8;
    *(uint8_t*)0x7fff001fee1c = 0xc0;
    *(uint8_t*)0x7fff001fee1b = 0x59;
    *(uint8_t*)0x7fff001fee1a = 0xef;
    *(uint8_t*)0x7fff001fee19 = 0xc5;
    *(uint64_t*)0x7fff001fee18 = v9707;

    // 0x142b81878: cmp r11, r9
    *(bytes<0>*)<sym> = 0x389253db71c20b89;

    // 0x142b8187f: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v10242;

    // 0x142b81893: cmp r11, r9
    *(bytes<0>*)<sym> = 0x389253db71c20b8a;

    // 0x142b8189a: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10272;

    // 0x142b8189e: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x7f;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x1f;
    *(uint8_t*)0x7fff001feca1 = 0xee;
    *(uint64_t*)0x7fff001feca0 = v9326;

    // 0x142b818e4: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10363;

    // 0x142b818f2: add eax, edi
    *(bytes<0>*)<sym> = t788;

    // 0x142b818f4: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t789;
    *(uint8_t*)0x7fff001feda6 = t790;
    *(uint8_t*)0x7fff001feda5 = t791;
    *(uint8_t*)0x7fff001feda4 = t792;
    *(uint8_t*)0x7fff001feda3 = t793;
    *(uint8_t*)0x7fff001feda2 = t794;
    *(uint8_t*)0x7fff001feda1 = t795;
    *(uint64_t*)0x7fff001feda0 = v10046;

    // 0x142b8191a: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b81921: cmp rdi, rsi
    *(bytes<0>*)<sym> = t796;

    // 0x142b81924: adc r11d, eax
    *(bytes<0>*)<sym> = t797;

    // 0x142b8196b: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t798;
    *(uint8_t*)0x7fff001fee0e = t799;
    *(uint8_t*)0x7fff001fee0d = t800;
    *(uint8_t*)0x7fff001fee0c = t801;
    *(uint8_t*)0x7fff001fee0b = t802;
    *(uint8_t*)0x7fff001fee0a = t803;
    *(uint8_t*)0x7fff001fee09 = t804;
    *(uint64_t*)0x7fff001fee08 = v10545;

    // 0x142b81984: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v10483;

    // 0x142b81997: cmp sil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b819a2: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b819d1: cmp r14b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b819db: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b819e9: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b819f4: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b81a11: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v10830;

    // 0x142b81ab7: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v11040;

    // 0x142b81af8: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t805;
    *(uint8_t*)0x7fff001fedfe = t806;
    *(uint8_t*)0x7fff001fedfd = t807;
    *(uint8_t*)0x7fff001fedfc = t808;
    *(uint8_t*)0x7fff001fedfb = t809;
    *(uint8_t*)0x7fff001fedfa = t810;
    *(uint8_t*)0x7fff001fedf9 = t811;
    *(uint64_t*)0x7fff001fedf8 = v10925;

    // 0x142b81b0e: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v11146;

    // 0x142b81b58: cmp r8, rcx
    *(bytes<0>*)<sym> = t812;

    // 0x142b81b5e: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v11250;

    // 0x142b81b6a: and ecx, eax
    *(bytes<0>*)<sym> = t813;

    // 0x142b81b6f: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t814;
    *(uint8_t*)0x7fff001fedb6 = t815;
    *(uint8_t*)0x7fff001fedb5 = t816;
    *(uint8_t*)0x7fff001fedb4 = t817;
    *(uint8_t*)0x7fff001fedb3 = t818;
    *(uint8_t*)0x7fff001fedb2 = t819;
    *(uint8_t*)0x7fff001fedb1 = t820;
    *(uint64_t*)0x7fff001fedb0 = v11268;

    // 0x142b81c93: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v11594;

    // 0x142b81ccf: cmp r12d, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b81cd8: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b81d47: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11890;

    // 0x142b81dc6: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v11874;

    // 0x142b81e11: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v12110;

    // 0x142b81e1e: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x80;

    // 0x142b81e31: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t821;
    *(uint8_t*)0x7fff001fece6 = t822;
    *(uint8_t*)0x7fff001fece5 = t823;
    *(uint8_t*)0x7fff001fece4 = t824;
    *(uint8_t*)0x7fff001fece3 = t825;
    *(uint8_t*)0x7fff001fece2 = t826;
    *(uint8_t*)0x7fff001fece1 = t827;
    *(uint64_t*)0x7fff001fece0 = v12160;

    // 0x142b81e3c: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t828;
    *(uint8_t*)0x7fff001fecee = t829;
    *(uint8_t*)0x7fff001feced = t830;
    *(uint8_t*)0x7fff001fecec = t831;
    *(uint8_t*)0x7fff001feceb = t832;
    *(uint8_t*)0x7fff001fecea = t833;
    *(uint8_t*)0x7fff001fece9 = t834;
    *(uint64_t*)0x7fff001fece8 = v12179;

    // 0x142b81e52: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0xcf;
    *(uint8_t*)0x7fff001fed03 = 0xf7;
    *(uint8_t*)0x7fff001fed02 = 0x3b;
    *(uint8_t*)0x7fff001fed01 = 0xa6;
    *(uint64_t*)0x7fff001fed00 = v12213;

    // 0x142b81e69: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v12060;

    // 0x142b81e89: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b81e8f: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0xcf;
    *(uint8_t*)0x7fff001fed13 = 0xf7;
    *(uint8_t*)0x7fff001fed12 = 0x3b;
    *(uint8_t*)0x7fff001fed11 = 0xa6;
    *(uint64_t*)0x7fff001fed10 = v12234;

    // 0x142b81e9c: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b81f0c: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t835;
    *(uint8_t*)0x7fff001fecce = t836;
    *(uint8_t*)0x7fff001feccd = t837;
    *(uint8_t*)0x7fff001feccc = t838;
    *(uint8_t*)0x7fff001feccb = t839;
    *(uint8_t*)0x7fff001fecca = t840;
    *(uint8_t*)0x7fff001fecc9 = t841;
    *(uint64_t*)0x7fff001fecc8 = v12457;

    // 0x142b81f7c: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x2;
    *(uint8_t*)0x7fff001fedf1 = 0x6a;
    *(uint64_t*)0x7fff001fedf0 = v12586;

    // 0x142b81fb7: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x14;
    *(uint8_t*)0x7fff001fecd9 = 0xff;
    *(uint64_t*)0x7fff001fecd8 = v12652;

    // 0x142b8207d: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = t842;
    *(uint8_t*)0x7fff001fecf6 = t843;
    *(uint8_t*)0x7fff001fecf5 = t844;
    *(uint8_t*)0x7fff001fecf4 = t845;
    *(uint8_t*)0x7fff001fecf3 = t846;
    *(uint8_t*)0x7fff001fecf2 = t847;
    *(uint8_t*)0x7fff001fecf1 = t848;
    *(uint64_t*)0x7fff001fecf0 = v12884;

    // 0x142b820c5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x12ec0c9c4a90d096;

    // 0x142b820d5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12987;

    // 0x142b821e4: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v13294;

    // 0x142b821ff: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x69;
    *(uint8_t*)0x7fff001fed1e = 0x7b;
    *(uint8_t*)0x7fff001fed1d = 0xd5;
    *(uint8_t*)0x7fff001fed1c = 0xac;
    *(uint8_t*)0x7fff001fed1b = 0xef;
    *(uint8_t*)0x7fff001fed1a = 0xf3;
    *(uint8_t*)0x7fff001fed19 = 0xf7;
    *(uint64_t*)0x7fff001fed18 = v13328;

    // 0x142b8224c: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x8e;
    *(uint8_t*)0x7fff001fed26 = 0x2e;
    *(uint8_t*)0x7fff001fed25 = 0x16;
    *(uint8_t*)0x7fff001fed24 = 0xd7;
    *(uint8_t*)0x7fff001fed23 = 0x51;
    *(uint8_t*)0x7fff001fed22 = 0x87;
    *(uint8_t*)0x7fff001fed21 = 0x68;
    *(uint64_t*)0x7fff001fed20 = v13424;

    // 0x142b82287: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13488;

    // 0x142b82295: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0x1c;
    *(uint8_t*)0x7fff001fecd6 = 0x26;
    *(uint8_t*)0x7fff001fecd5 = 0x6c;
    *(uint8_t*)0x7fff001fecd4 = 0xed;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x31;
    *(uint8_t*)0x7fff001fecd1 = 0xe9;
    *(uint64_t*)0x7fff001fecd0 = v13519;

    // 0x142b822a8: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t849;
    *(uint8_t*)0x7fff001fee06 = t850;
    *(uint8_t*)0x7fff001fee05 = t851;
    *(uint8_t*)0x7fff001fee04 = t852;
    *(uint8_t*)0x7fff001fee03 = t853;
    *(uint8_t*)0x7fff001fee02 = t854;
    *(uint8_t*)0x7fff001fee01 = t855;
    *(uint64_t*)0x7fff001fee00 = v13326;

    // 0x142b82328: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x76;
    *(uint8_t*)0x7fff001fed2e = 0xf4;
    *(uint8_t*)0x7fff001fed2d = 0xd0;
    *(uint8_t*)0x7fff001fed2c = 0x3b;
    *(uint8_t*)0x7fff001fed2b = 0x2;
    *(uint8_t*)0x7fff001fed2a = 0xee;
    *(uint8_t*)0x7fff001fed29 = 0x81;
    *(uint64_t*)0x7fff001fed28 = v13691;

    // 0x142b8236e: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x90;
    *(uint8_t*)0x7fff001fed36 = 0xaf;
    *(uint8_t*)0x7fff001fed35 = 0x23;
    *(uint8_t*)0x7fff001fed34 = 0xe6;
    *(uint8_t*)0x7fff001fed33 = 0x59;
    *(uint8_t*)0x7fff001fed32 = 0x97;
    *(uint8_t*)0x7fff001fed31 = 0xa1;
    *(uint64_t*)0x7fff001fed30 = v13769;

    // 0x142b823a7: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v13842;

    // 0x142b823ff: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x83;
    *(uint8_t*)0x7fff001fed3e = 0x26;
    *(uint8_t*)0x7fff001fed3d = 0x87;
    *(uint8_t*)0x7fff001fed3c = 0x25;
    *(uint8_t*)0x7fff001fed3b = 0x21;
    *(uint8_t*)0x7fff001fed3a = 0x79;
    *(uint8_t*)0x7fff001fed39 = 0x9b;
    *(uint64_t*)0x7fff001fed38 = v13952;

    // 0x142b8243a: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = 0x15;
    *(uint8_t*)0x7fff001fed0e = 0xd6;
    *(uint8_t*)0x7fff001fed0d = 0xc7;
    *(uint8_t*)0x7fff001fed0c = 0x50;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0x76;
    *(uint8_t*)0x7fff001fed09 = 0x3c;
    *(uint64_t*)0x7fff001fed08 = v14030;

    // 0x142b8248a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t856;
    *(uint8_t*)0x7fff001fee06 = t857;
    *(uint8_t*)0x7fff001fee05 = t858;
    *(uint8_t*)0x7fff001fee04 = t859;
    *(uint8_t*)0x7fff001fee03 = t860;
    *(uint8_t*)0x7fff001fee02 = t861;
    *(uint8_t*)0x7fff001fee01 = t862;
    *(uint64_t*)0x7fff001fee00 = v14143;

    // 0x142b8258e: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t863;
    *(uint8_t*)0x7fff001fedd6 = t864;
    *(uint8_t*)0x7fff001fedd5 = t865;
    *(uint8_t*)0x7fff001fedd4 = t866;
    *(uint8_t*)0x7fff001fedd3 = t867;
    *(uint8_t*)0x7fff001fedd2 = t868;
    *(uint8_t*)0x7fff001fedd1 = t869;
    *(uint64_t*)0x7fff001fedd0 = v14475;

    // 0x142b825c9: cmp qword ptr [rbp - 0x120], rdx
    *(bytes<0>*)<sym> = 0xffffff8000000001;

    // 0x142b825d6: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xffffffffff;

    // 0x142b825ee: mov qword ptr [rdi + rsi], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x2;
    *(uint8_t*)0x7fff001fed91 = 0x6a;
    *(uint64_t*)0x7fff001fed90 = v14572;

    // 0x142b82614: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v14377;

    // 0x142b8263a: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t870;
    *(uint8_t*)0x7fff001fee0e = t871;
    *(uint8_t*)0x7fff001fee0d = t872;
    *(uint8_t*)0x7fff001fee0c = t873;
    *(uint8_t*)0x7fff001fee0b = t874;
    *(uint8_t*)0x7fff001fee0a = t875;
    *(uint8_t*)0x7fff001fee09 = t876;
    *(uint64_t*)0x7fff001fee08 = v14641;

    // 0x142b82647: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v14686;

    // 0x142b8267c: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t877;
    *(uint8_t*)0x7fff001fedce = t878;
    *(uint8_t*)0x7fff001fedcd = t879;
    *(uint8_t*)0x7fff001fedcc = t880;
    *(uint8_t*)0x7fff001fedcb = t881;
    *(uint8_t*)0x7fff001fedca = t882;
    *(uint8_t*)0x7fff001fedc9 = t883;
    *(uint64_t*)0x7fff001fedc8 = v14780;

    // 0x142b82680: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v14012;

    // 0x142b8268e: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t884;
    *(uint8_t*)0x7fff001fed9e = t885;
    *(uint8_t*)0x7fff001fed9d = t886;
    *(uint8_t*)0x7fff001fed9c = t887;
    *(uint8_t*)0x7fff001fed9b = t888;
    *(uint8_t*)0x7fff001fed9a = t889;
    *(uint8_t*)0x7fff001fed99 = t890;
    *(uint64_t*)0x7fff001fed98 = v14813;

    // 0x142b826bb: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v14137;

    // 0x142b826c5: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v14877;

    // 0x142b827cf: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x142b827e7: test r12d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x7ffff;

    // 0x142b827f3: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0xfff80001;

    // 0x142b8280e: mov qword ptr [r13 + rbx], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v15253;

    // 0x142b82815: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x7ffff;

    // 0x142b82823: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t891;
    *(uint8_t*)0x7fff001fee46 = t892;
    *(uint8_t*)0x7fff001fee45 = t893;
    *(uint8_t*)0x7fff001fee44 = t894;
    *(uint8_t*)0x7fff001fee43 = t895;
    *(uint8_t*)0x7fff001fee42 = t896;
    *(uint8_t*)0x7fff001fee41 = t897;
    *(uint64_t*)0x7fff001fee40 = v15285;

    // 0x142b8282b: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t898;
    *(uint8_t*)0x7fff001fee4e = t899;
    *(uint8_t*)0x7fff001fee4d = t900;
    *(uint8_t*)0x7fff001fee4c = t901;
    *(uint8_t*)0x7fff001fee4b = t902;
    *(uint8_t*)0x7fff001fee4a = t903;
    *(uint8_t*)0x7fff001fee49 = t904;
    *(uint64_t*)0x7fff001fee48 = v15298;

    // 0x142b82830: mov qword ptr [r12 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t905;
    *(uint8_t*)0x7fff001fee76 = t906;
    *(uint8_t*)0x7fff001fee75 = t907;
    *(uint8_t*)0x7fff001fee74 = t908;
    *(uint8_t*)0x7fff001fee73 = t909;
    *(uint8_t*)0x7fff001fee72 = t910;
    *(uint8_t*)0x7fff001fee71 = t911;
    *(uint64_t*)0x7fff001fee70 = v14746;

    // 0x142b8283c: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t912;
    *(uint8_t*)0x7fff001fee8e = t913;
    *(uint8_t*)0x7fff001fee8d = t914;
    *(uint8_t*)0x7fff001fee8c = t915;
    *(uint8_t*)0x7fff001fee8b = t916;
    *(uint8_t*)0x7fff001fee8a = t917;
    *(uint8_t*)0x7fff001fee89 = t918;
    *(uint64_t*)0x7fff001fee88 = v15322;

    // 0x142b82841: mov qword ptr [r12 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v14906;

    // 0x142b82846: mov qword ptr [r12 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t919;
    *(uint8_t*)0x7fff001feece = t920;
    *(uint8_t*)0x7fff001feecd = t921;
    *(uint8_t*)0x7fff001feecc = t922;
    *(uint8_t*)0x7fff001feecb = t923;
    *(uint8_t*)0x7fff001feeca = t924;
    *(uint8_t*)0x7fff001feec9 = t925;
    *(uint64_t*)0x7fff001feec8 = v15018;

    // 0x142b8284e: mov qword ptr [r12 + 0xa8], r14
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v15038;

    // 0x142b828c3: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t926;
    *(uint8_t*)0x7fff001fef2e = t927;
    *(uint8_t*)0x7fff001fef2d = t928;
    *(uint8_t*)0x7fff001fef2c = t929;
    *(uint8_t*)0x7fff001fef2b = t930;
    *(uint8_t*)0x7fff001fef2a = t931;
    *(uint8_t*)0x7fff001fef29 = t932;
    *(uint64_t*)0x7fff001fef28 = v15514;

    // 0x142b8295e: xor r8d, r9d
    *(bytes<0>*)<sym> = t933;

    // 0x142b82961: imul esi, r8d
    *(bytes<0>*)<sym> = t934;

    // 0x142b82965: xor r11d, r10d
    *(bytes<0>*)<sym> = t935;

    // 0x142b82968: imul eax, r11d
    *(bytes<0>*)<sym> = t936;

    // 0x142b8296c: xor eax, esi
    *(bytes<0>*)<sym> = t937;

    // 0x142b82972: mov ecx, eax
    *(bytes<0>*)<sym> = t938;

    // 0x142b829f2: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v15893;

    // 0x142b82a1d: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t939;
    *(uint8_t*)0x7fff001fef3e = t940;
    *(uint8_t*)0x7fff001fef3d = t941;
    *(uint8_t*)0x7fff001fef3c = t942;
    *(uint8_t*)0x7fff001fef3b = t943;
    *(uint8_t*)0x7fff001fef3a = t944;
    *(uint8_t*)0x7fff001fef39 = t945;
    *(uint64_t*)0x7fff001fef38 = v15930;

    // 0x142b82a3a: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t946;
    *(uint8_t*)0x7fff001fef66 = t947;
    *(uint8_t*)0x7fff001fef65 = t948;
    *(uint8_t*)0x7fff001fef64 = t949;
    *(uint8_t*)0x7fff001fef63 = t950;
    *(uint8_t*)0x7fff001fef62 = t951;
    *(uint8_t*)0x7fff001fef61 = t952;
    *(uint64_t*)0x7fff001fef60 = v15965;

    // 0x142b82aa4: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v16075;

    // 0x142b82aac: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v16083;

    // 0x142b82b08: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t953;
    *(uint8_t*)0x7fff001fefb6 = t954;
    *(uint8_t*)0x7fff001fefb5 = t955;
    *(uint8_t*)0x7fff001fefb4 = t956;
    *(uint8_t*)0x7fff001fefb3 = t957;
    *(uint8_t*)0x7fff001fefb2 = t958;
    *(uint8_t*)0x7fff001fefb1 = t959;
    *(uint64_t*)0x7fff001fefb0 = v16197;

    // 0x142b82b95: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t960;
    *(uint8_t*)0x7fff001fefde = t961;
    *(uint8_t*)0x7fff001fefdd = t962;
    *(uint8_t*)0x7fff001fefdc = t963;
    *(uint8_t*)0x7fff001fefdb = t964;
    *(uint8_t*)0x7fff001fefda = t965;
    *(uint8_t*)0x7fff001fefd9 = t966;
    *(uint64_t*)0x7fff001fefd8 = v16338;

    // 0x14040b91f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xb9;
    *(uint64_t*)0x7fff001fee38 = 0x14040b924;

    // 0x14040b92c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xb9;
    *(uint64_t*)0x7fff001feff8 = 0x14040b930;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v16569;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t967;
    *(uint8_t*)0x7fff001fefee = t968;
    *(uint8_t*)0x7fff001fefed = t969;
    *(uint8_t*)0x7fff001fefec = t970;
    *(uint8_t*)0x7fff001fefeb = t971;
    *(uint8_t*)0x7fff001fefea = t972;
    *(uint8_t*)0x7fff001fefe9 = t973;
    *(uint64_t*)0x7fff001fefe8 = v16577;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t974;
    *(uint8_t*)0x7fff001fefe6 = t975;
    *(uint8_t*)0x7fff001fefe5 = t976;
    *(uint8_t*)0x7fff001fefe4 = t977;
    *(uint8_t*)0x7fff001fefe3 = t978;
    *(uint8_t*)0x7fff001fefe2 = t979;
    *(uint8_t*)0x7fff001fefe1 = t980;
    *(uint64_t*)0x7fff001fefe0 = v16609;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t981;
    *(uint8_t*)0x7fff001fefde = t982;
    *(uint8_t*)0x7fff001fefdd = t983;
    *(uint8_t*)0x7fff001fefdc = t984;
    *(uint8_t*)0x7fff001fefdb = t985;
    *(uint8_t*)0x7fff001fefda = t986;
    *(uint8_t*)0x7fff001fefd9 = t987;
    *(uint64_t*)0x7fff001fefd8 = v16607;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;
```
