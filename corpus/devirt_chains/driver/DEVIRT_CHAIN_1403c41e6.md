# Devirtualized pseudocode — chain driver_1403c41e6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c41e6` |
| seed | `0x4098c71e77e1c1ff` |
| insns_emulated | `4000` |
| expected_insns | `1328` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbfcf5f906dad0025` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1247 |
| raw mem_writes | 6774 |
| stmts after lifting | 8021 |
| constant-only writes before fold | 6625 |
| constant-only writes after fold  | 6625 |
| byte-stores coalesced | 154 |
| stmts killed by DCE | 5897 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0xdf2c2fc6f830e69
   rcx = 0xa2318710628b4844
   rdx = 0xbfcf5f906dacebf7
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xbfcf5f906dad0027
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3443)
    t2 = (v3215 * v3389)
    t3 = (v3498 >> 0x2a)
    t4 = (v3516 & v2989)
    t5 = zext<?>(v3539)
    t6 = (v3540 << 0x2a)
    t7 = (v3550 | v3524)
    t8 = zext<?>(v3564)
    t9 = zext<?>(v3572)
   t10 = (v3587 >> 0x3f)
   t11 = zext<?>(v3596)
   t12 = concat(0x0, extract<7:0>(v3572))
   t13 = (v3626 ^ v3613)
   t14 = (v3628 * v3613)
   t15 = (v3639 >> 0x3c)
   t16 = (v3648 >> 0x20)
   t17 = (v3650 >> (zext<64>(extract<7:0>(v3641)) & 0x3f))
   t18 = concat(0x0, (extract<7:0>(v3572) & extract<7:0>(v3589)))
   t19 = concat(0x0, ((extract<7:0>(v3572) & extract<7:0>(v3589)) ^ extract<7:0>(v3572)))
   t20 = (v3657 ^ v3635)
   t21 = (v3678 * v3613)
   t22 = (v3691 ^ v3689)
   t23 = (v3693 * v3689)
   t24 = (v3704 >> 0x3c)
   t25 = (v3713 >> 0x20)
   t26 = (v3715 >> (zext<64>(extract<7:0>(v3706)) & 0x3f))
   t27 = (v3722 ^ v3700)
   t28 = (v3729 * v3689)
   t29 = (v3685 ^ v3736)
   t30 = (v3749 ^ v3747)
   t31 = (v3751 * v3747)
   t32 = (v3762 >> 0x3c)
   t33 = (v3771 >> 0x20)
   t34 = (v3773 >> (zext<64>(extract<7:0>(v3764)) & 0x3f))
   t35 = (v3787 ^ v3740)
   t36 = (v3780 ^ v3758)
   t37 = (v3796 * v3747)
   t38 = (v3803 ^ v3736)
   t39 = (v3557 ^ v3814)
   t40 = (v3816 * v3814)
   t41 = (v3827 >> 0x3c)
   t42 = (v3836 >> 0x20)
   t43 = (v3838 >> (zext<64>(extract<7:0>(v3829)) & 0x3f))
   t44 = (v3852 ^ v3807)
   t45 = (v3854 | v3789)
   t46 = (v3845 ^ v3823)
   t47 = (v3868 * v3814)
   t48 = (v3875 ^ v3736)
   t49 = (v3886 ^ v3879)
   t50 = (v3888 | v3861)
   t51 = concat(0x0, ~(((extract<7:0>(v3572) & extract<7:0>(v3589)) ^ extract<7:0>(v3572))))
   t52 = concat(extract<63:8>(v3861), ((v3900 == 0) ? 0x1 : 0x0))
   t53 = concat(extract<63:8>(v3861), (((v3900 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3572) & extract<7:0>(v3589)) ^ extract<7:0>(v3572)))))
   t54 = concat(0x0, (((v3900 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3572) & extract<7:0>(v3589)) ^ extract<7:0>(v3572)))))
   t55 = concat(0x0, ((((v3900 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3572) & extract<7:0>(v3589)) ^ extract<7:0>(v3572)))) & extract<7:0>(v3589)))
   t56 = concat(0x0, (((((v3900 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3572) & extract<7:0>(v3589)) ^ extract<7:0>(v3572)))) & extract<7:0>(v3589)) ^ (((v3900 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3572) & extract<7:0>(v3589)) ^ extract<7:0>(v3572))))))
   t57 = zext<?>(v3964)
   t58 = (v3978 * v3965)
   t59 = (v3998 - v3980)
   t60 = (v3948 * v3965)
   t61 = (v3990 - v4025)
   t62 = (v4124 & v4120)
   t63 = (v4126 + v4126)
   t64 = (v4120 + v4122)
   t65 = (v4141 - v4133)
   t66 = (v4008 + v3988)
   t67 = (v4037 + v3988)
   t68 = (v4229 & v4231)
   t69 = (v4149 & v4231)
   t70 = (v4260 >> 0x2a)
   t71 = (v4271 >> 0x29)
   t72 = zext<?>(v4282)
   t73 = zext<?>(v4285)
   t74 = (v4151 & v4231)
   t75 = concat(0x0, (((~(v4309) & ~(v4313)) == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v4317)
   t77 = zext<?>(v4333)
   t78 = zext<?>(v4338)
   t79 = zext<?>(v4347)
   t80 = zext<?>(v4356)
   t81 = (v4357 << 0x2a)
   t82 = (v4365 | v4293)
   t83 = (v4419 & v4417)
   t84 = (v4421 + v4421)
   t85 = (v4273 + v4417)
   t86 = (v4436 - v4428)
   t87 = (v4438 & v4231)
   t88 = zext<?>(v4470)
   t89 = zext<?>(v4473)
   t90 = (v4440 & v4231)
   t91 = concat(0x0, (((~(v4497) & ~(v4501)) == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v4505)
   t93 = zext<?>(v4521)
   t94 = zext<?>(v4524)
   t95 = zext<?>(v4533)
   t96 = zext<?>(v4542)
   t97 = (v4543 << 0x2a)
   t98 = (v4551 | v4481)
   t99 = (v4605 & v4273)
  t100 = (v4607 + v4607)
  t101 = (v4622 + v4273)
  t102 = (v4624 - v4614)
  t103 = (v4632 & v4231)
  t104 = zext<?>(v4666)
  t105 = zext<?>(v4669)
  t106 = zext<?>(v4687)
  t107 = zext<?>(v4690)
  t108 = (v4634 & v4231)
  t109 = zext<?>(v4714)
  t110 = zext<?>(v4723)
  t111 = (v4724 << 0x2a)
  t112 = (v4732 | v4699)
  t113 = (v4786 & v4784)
  t114 = (v4788 + v4788)
  t115 = (v4784 + v4273)
  t116 = (v4803 - v4795)
  t117 = (v4811 & v4231)
  t118 = zext<?>(v4843)
  t119 = zext<?>(v4848)
  t120 = (v4813 & v4231)
  t121 = concat(0x0, (((~(v4872) & ~(v4876)) == 1) ? 0x1 : 0x0))
  t122 = zext<?>(v4880)
  t123 = zext<?>(v4896)
  t124 = zext<?>(v4899)
  t125 = zext<?>(v4908)
  t126 = zext<?>(v4917)
  t127 = (v4918 << 0x2a)
  t128 = (v4926 | v4856)
  t129 = (v4984 & v4980)
  t130 = (v4986 + v4986)
  t131 = (v4273 + v4980)
  t132 = (v5001 - v4993)
  t133 = (v5003 & v4231)
  t134 = zext<?>(v5035)
  t135 = zext<?>(v5049)
  t136 = (v5005 & v4231)
  t137 = concat(0x0, (((~(v5073) & ~(v5077)) == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v5081)
  t139 = zext<?>(v5108)
  t140 = zext<?>(v5111)
  t141 = zext<?>(v5120)
  t142 = zext<?>(v5129)
  t143 = (v5130 << 0x2a)
  t144 = (v5138 | v5057)
  t145 = (v5192 & v4982)
  t146 = (v5194 + v5194)
  t147 = (v5209 + v4982)
  t148 = (v5211 - v5201)
  t149 = (v5219 & v4231)
  t150 = zext<?>(v5251)
  t151 = zext<?>(v5254)
  t152 = zext<?>(v5270)
  t153 = (v5221 & v4231)
  t154 = zext<?>(v5294)
  t155 = zext<?>(v5303)
  t156 = (v5304 << 0x2a)
  t157 = (v5312 | v5279)
  t158 = (v5370 * v5419)
  t159 = (v5411 + v5421)
  t160 = (v5555 - v5515)
  t161 = (v5567 - v5565)
  t162 = (v5583 + v5575)
  t163 = concat(extract<63:8>(v6214), 0x0)
  t164 = (v6603 * v3272)
  t165 = (v6609 ^ v6611)
  t166 = (v6613 * v6611)
  t167 = (v6624 >> 0x3c)
  t168 = (v6633 >> 0x20)
  t169 = (v6635 >> (zext<64>(extract<7:0>(v6626)) & 0x3f))
  t170 = (v6642 ^ v6620)
  t171 = (v6659 * v6611)
  t172 = (v6672 ^ v6670)
  t173 = (v6674 * v6670)
  t174 = (v6685 >> 0x3c)
  t175 = (v6694 >> 0x20)
  t176 = (v6696 >> (zext<64>(extract<7:0>(v6687)) & 0x3f))
  t177 = (v6703 ^ v6681)
  t178 = (v6710 * v6670)
  t179 = (v6666 ^ v6717)
  t180 = (v6818 ^ v6816)
  t181 = (v6820 * v6816)
  t182 = (v6831 >> 0x3c)
  t183 = (v6840 >> 0x20)
  t184 = (v6842 >> (zext<64>(extract<7:0>(v6833)) & 0x3f))
  t185 = (v6849 ^ v6827)
  t186 = (v6888 * v6816)
  t187 = (v6895 ^ v6717)
  t188 = concat(0x0, ((v6914 == 1) ? 0x1 : 0x0))
  t189 = (v6924 ^ v6922)
  t190 = (v6926 * v6922)
  t191 = (v6937 >> 0x3c)
  t192 = (v6946 >> 0x20)
  t193 = (v6948 >> (zext<64>(extract<7:0>(v6939)) & 0x3f))
  t194 = (v6955 ^ v6933)
  t195 = (v6996 * v6922)
  t196 = (v7003 ^ v6717)
  t197 = concat(extract<63:8>(v6981), ((v7022 == 1) ? 0x1 : 0x0))
  t198 = (v7028 ^ v7026)
  t199 = (v7030 * v7026)
  t200 = (v7041 >> 0x3c)
  t201 = (v7050 >> 0x20)
  t202 = (v7052 >> (zext<64>(extract<7:0>(v7043)) & 0x3f))
  t203 = (v7059 ^ v7037)
  t204 = (v7096 * v7026)
  t205 = (v7103 ^ v6717)
  t206 = (v7159 + v7151)
  t207 = concat(0x0, ((v6810 == 1) ? 0x1 : 0x0))
  t208 = concat(0x0, (((v6914 == 1) ? 0x1 : 0x0) & ((v6810 == 1) ? 0x1 : 0x0)))
  t209 = concat(0x0, ((((v6914 == 1) ? 0x1 : 0x0) & ((v6810 == 1) ? 0x1 : 0x0)) & ((v7022 == 1) ? 0x1 : 0x0)))
  t210 = zext<?>(v7212)
  t211 = (v7247 - v7249)
  t212 = (v7438 - v7436)
  t213 = concat(extract<63:8>(v7466), (v3963 ^ 0x1))
  t214 = zext<?>(v7476)
  t215 = (v7477 | v7448)
  t216 = (v7479 * v7440)
  t217 = (v6605 - v7436)
  t218 = (v7490 - v7486)
  t219 = (v7486 + v7436)
  t220 = (v7537 & v7539)
  t221 = (v7541 + v7541)
  t222 = (v7556 + v7539)
  t223 = (v7558 - v7548)
  t224 = (v7566 & v7576)
  t225 = zext<?>(v7587)
  t226 = zext<?>(v7605)
  t227 = (v7568 & v7576)
  t228 = zext<?>(v7629)
  t229 = zext<?>(v7638)
  t230 = (v7639 << 0x2a)
  t231 = (v7647 | v7614)
  t232 = (v7661 * v7654)
  t233 = (v7667 * v7654)
  t234 = (v7669 + v7311)
  t235 = (v7710 + v7663)
  t236 = (v7735 - v7726)
  t237 = (v7745 + v7737)
  t238 = (v7757 + v7765)
  t239 = (v7815 + v3311)
  t240 = (v7817 + v7811)
  t241 = (v7835 + v7843)
  t242 = concat(extract<63:8>(v6981), (((v7022 == 1) ? 0x1 : 0x0) & ((v6810 == 1) ? 0x1 : 0x0)))
  t243 = concat(extract<63:8>(v6981), ((((v7022 == 1) ? 0x1 : 0x0) & ((v6810 == 1) ? 0x1 : 0x0)) & ((v6914 == 1) ? 0x1 : 0x0)))
  t244 = zext<?>(v7937)
  t245 = (v7733 & v8094)
  t246 = (v8076 & v8094)
  t247 = (v8063 >> 0x2a)
  t248 = zext<?>(v8126)
  t249 = zext<?>(v8142)
  t250 = zext<?>(v8166)
  t251 = -(v8041)
  t252 = (v8167 << 0x2a)
  t253 = (v8185 + v8193)
  t254 = (v8230 * v8041)
  t255 = (v8236 * v8041)
  t256 = (v8376 * v5319)
  t257 = (v8538 * v8540)
  t258 = (v8747 & v8743)
  t259 = (v8749 + v8749)
  t260 = (v8745 + v8743)
  t261 = (v8764 - v8756)
  t262 = (v8766 & v8776)
  t263 = (v8768 & v8776)
  t264 = zext<?>(v8794)
  t265 = concat(0x0, (((~(v8811) & ~(v8815)) == 1) ? 0x1 : 0x0))
  t266 = zext<?>(v8819)
  t267 = zext<?>(v8985)
  t268 = zext<?>(v9007)
  t269 = zext<?>(v9016)
  t270 = (v9017 << 0x2a)
  t271 = (v9025 | v8785)
  t272 = (v9039 * v9032)
  t273 = (v9047 * v9045)
  t274 = (v9049 + v3404)
  t275 = (v9063 + v9041)
  t276 = (v8745 - v9121)
  t277 = (v9136 + v9128)
  t278 = (v9152 + v9146)
  t279 = (v9179 * v9181)
  t280 = (v9187 * v9181)
  t281 = (v9181 - v9193)
  t282 = -(v9209)
  t283 = (v9183 - v9209)
  t284 = (v9189 - v9209)
  t285 = (v9446 - v9380)
  t286 = (v9474 + v9472)
  t287 = concat(extract<63:8>(v9830), 0x0)
  t288 = extract<63:56>(v2048)
  t289 = extract<55:48>(v2048)
  t290 = extract<47:40>(v2048)
  t291 = extract<39:32>(v2048)
  t292 = extract<31:24>(v2048)
  t293 = extract<23:16>(v2048)
  t294 = extract<15:8>(v2048)
  t295 = extract<63:56>(v2050)
  t296 = extract<55:48>(v2050)
  t297 = extract<47:40>(v2050)
  t298 = extract<39:32>(v2050)
  t299 = extract<31:24>(v2050)
  t300 = extract<23:16>(v2050)
  t301 = extract<15:8>(v2050)
  t302 = extract<63:56>(v2054)
  t303 = extract<55:48>(v2054)
  t304 = extract<47:40>(v2054)
  t305 = extract<39:32>(v2054)
  t306 = extract<31:24>(v2054)
  t307 = extract<23:16>(v2054)
  t308 = extract<15:8>(v2054)
  t309 = extract<63:56>(v2058)
  t310 = extract<55:48>(v2058)
  t311 = extract<47:40>(v2058)
  t312 = extract<39:32>(v2058)
  t313 = extract<31:24>(v2058)
  t314 = extract<23:16>(v2058)
  t315 = extract<15:8>(v2058)
  t316 = extract<63:56>(v2056)
  t317 = extract<55:48>(v2056)
  t318 = extract<47:40>(v2056)
  t319 = extract<39:32>(v2056)
  t320 = extract<31:24>(v2056)
  t321 = extract<23:16>(v2056)
  t322 = extract<15:8>(v2056)
  t323 = extract<63:56>(v2051)
  t324 = extract<55:48>(v2051)
  t325 = extract<47:40>(v2051)
  t326 = extract<39:32>(v2051)
  t327 = extract<31:24>(v2051)
  t328 = extract<23:16>(v2051)
  t329 = extract<15:8>(v2051)
  t330 = extract<63:56>(v2053)
  t331 = extract<55:48>(v2053)
  t332 = extract<47:40>(v2053)
  t333 = extract<39:32>(v2053)
  t334 = extract<31:24>(v2053)
  t335 = extract<23:16>(v2053)
  t336 = extract<15:8>(v2053)
  t337 = extract<63:56>(v2055)
  t338 = extract<55:48>(v2055)
  t339 = extract<47:40>(v2055)
  t340 = extract<39:32>(v2055)
  t341 = extract<31:24>(v2055)
  t342 = extract<23:16>(v2055)
  t343 = extract<15:8>(v2055)
  t344 = extract<63:56>(v2057)
  t345 = extract<55:48>(v2057)
  t346 = extract<47:40>(v2057)
  t347 = extract<39:32>(v2057)
  t348 = extract<31:24>(v2057)
  t349 = extract<23:16>(v2057)
  t350 = extract<15:8>(v2057)
  t351 = extract<63:56>(v2403)
  t352 = extract<55:48>(v2403)
  t353 = extract<47:40>(v2403)
  t354 = extract<39:32>(v2403)
  t355 = extract<31:24>(v2403)
  t356 = extract<23:16>(v2403)
  t357 = extract<15:8>(v2403)
  t358 = extract<63:56>(v2059)
  t359 = extract<55:48>(v2059)
  t360 = extract<47:40>(v2059)
  t361 = extract<39:32>(v2059)
  t362 = extract<31:24>(v2059)
  t363 = extract<23:16>(v2059)
  t364 = extract<15:8>(v2059)
  t365 = extract<63:56>(v2049)
  t366 = extract<55:48>(v2049)
  t367 = extract<47:40>(v2049)
  t368 = extract<39:32>(v2049)
  t369 = extract<31:24>(v2049)
  t370 = extract<23:16>(v2049)
  t371 = extract<15:8>(v2049)
  t372 = extract<63:56>(v3259)
  t373 = extract<55:48>(v3259)
  t374 = extract<47:40>(v3259)
  t375 = extract<39:32>(v3259)
  t376 = extract<31:24>(v3259)
  t377 = extract<23:16>(v3259)
  t378 = extract<15:8>(v3259)
  t379 = extract<63:56>(v3272)
  t380 = extract<55:48>(v3272)
  t381 = extract<47:40>(v3272)
  t382 = extract<39:32>(v3272)
  t383 = extract<31:24>(v3272)
  t384 = extract<23:16>(v3272)
  t385 = extract<15:8>(v3272)
  t386 = extract<63:56>(v3298)
  t387 = extract<55:48>(v3298)
  t388 = extract<47:40>(v3298)
  t389 = extract<39:32>(v3298)
  t390 = extract<31:24>(v3298)
  t391 = extract<23:16>(v3298)
  t392 = extract<15:8>(v3298)
  t393 = extract<63:56>(v3311)
  t394 = extract<55:48>(v3311)
  t395 = extract<47:40>(v3311)
  t396 = extract<39:32>(v3311)
  t397 = extract<31:24>(v3311)
  t398 = extract<23:16>(v3311)
  t399 = extract<15:8>(v3311)
  t400 = extract<63:56>(v3363)
  t401 = extract<55:48>(v3363)
  t402 = extract<47:40>(v3363)
  t403 = extract<39:32>(v3363)
  t404 = extract<31:24>(v3363)
  t405 = extract<23:16>(v3363)
  t406 = extract<15:8>(v3363)
  t407 = extract<63:56>(v3376)
  t408 = extract<55:48>(v3376)
  t409 = extract<47:40>(v3376)
  t410 = extract<39:32>(v3376)
  t411 = extract<31:24>(v3376)
  t412 = extract<23:16>(v3376)
  t413 = extract<15:8>(v3376)
  t414 = extract<63:56>(v3404)
  t415 = extract<55:48>(v3404)
  t416 = extract<47:40>(v3404)
  t417 = extract<39:32>(v3404)
  t418 = extract<31:24>(v3404)
  t419 = extract<23:16>(v3404)
  t420 = extract<15:8>(v3404)
  t421 = extract<63:56>(v3430)
  t422 = extract<55:48>(v3430)
  t423 = extract<47:40>(v3430)
  t424 = extract<39:32>(v3430)
  t425 = extract<31:24>(v3430)
  t426 = extract<23:16>(v3430)
  t427 = extract<15:8>(v3430)
  t428 = extract<31:0>(v2059)
  t429 = extract<63:56>(v3444)
  t430 = extract<55:48>(v3444)
  t431 = extract<47:40>(v3444)
  t432 = extract<39:32>(v3444)
  t433 = extract<63:56>(v3457)
  t434 = extract<55:48>(v3457)
  t435 = extract<47:40>(v3457)
  t436 = extract<39:32>(v3457)
  t437 = extract<31:24>(v3457)
  t438 = extract<23:16>(v3457)
  t439 = extract<15:8>(v3457)
  t440 = extract<63:56>(v3389)
  t441 = extract<55:48>(v3389)
  t442 = extract<47:40>(v3389)
  t443 = extract<39:32>(v3389)
  t444 = extract<31:24>(v3389)
  t445 = extract<23:16>(v3389)
  t446 = extract<15:8>(v3389)
  t447 = (extract<31:0>(v3500) + zext<?>(v3533))
  t448 = (v3539 >> 0x15)
  t449 = (v3564 & 0x1)
  t450 = extract<31:0>(v3589)
  t451 = (((((v3900 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3572) & extract<7:0>(v3589)) ^ extract<7:0>(v3572)))) & extract<7:0>(v3589)) ^ (((v3900 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v3572) & extract<7:0>(v3589)) ^ extract<7:0>(v3572)))))
  t452 = zext<?>(v3963)
  t453 = extract<63:56>(v3965)
  t454 = extract<55:48>(v3965)
  t455 = extract<47:40>(v3965)
  t456 = extract<39:32>(v3965)
  t457 = extract<31:24>(v3964)
  t458 = extract<23:16>(v3964)
  t459 = extract<15:8>(v3964)
  t460 = extract<63:56>(v4010)
  t461 = extract<55:48>(v4010)
  t462 = extract<47:40>(v4010)
  t463 = extract<39:32>(v4010)
  t464 = extract<31:24>(v4010)
  t465 = extract<23:16>(v4010)
  t466 = extract<15:8>(v4010)
  t467 = extract<63:56>(v4039)
  t468 = extract<55:48>(v4039)
  t469 = extract<47:40>(v4039)
  t470 = extract<39:32>(v4039)
  t471 = extract<31:24>(v4039)
  t472 = extract<23:16>(v4039)
  t473 = extract<15:8>(v4039)
  t474 = extract<63:56>(v4159)
  t475 = extract<55:48>(v4159)
  t476 = extract<47:40>(v4159)
  t477 = extract<39:32>(v4159)
  t478 = extract<31:24>(v4159)
  t479 = extract<23:16>(v4159)
  t480 = extract<15:8>(v4159)
  t481 = extract<63:56>(v4178)
  t482 = extract<55:48>(v4178)
  t483 = extract<47:40>(v4178)
  t484 = extract<39:32>(v4178)
  t485 = extract<31:24>(v4178)
  t486 = extract<23:16>(v4178)
  t487 = extract<15:8>(v4178)
  t488 = extract<63:56>(v4233)
  t489 = extract<55:48>(v4233)
  t490 = extract<47:40>(v4233)
  t491 = extract<39:32>(v4233)
  t492 = extract<31:24>(v4233)
  t493 = extract<23:16>(v4233)
  t494 = extract<15:8>(v4233)
  t495 = extract<31:0>(v4275)
  t496 = (v4282 & 0x3ca07c)
  t497 = (v4293 - v4253)
  t498 = (extract<31:0>(v4315) | v4285)
  t499 = (v4253 - v4240)
  t500 = extract<31:0>(v4269)
  t501 = (v4333 + zext<?>(v4327))
  t502 = (v4338 - v4317)
  t503 = (v4347 + 0x1e503e)
  t504 = extract<63:56>(v4372)
  t505 = extract<55:48>(v4372)
  t506 = extract<47:40>(v4372)
  t507 = extract<39:32>(v4372)
  t508 = extract<31:24>(v4372)
  t509 = extract<23:16>(v4372)
  t510 = extract<15:8>(v4372)
  t511 = (v4470 & 0x317944)
  t512 = (v4481 - v4463)
  t513 = (extract<31:0>(v4503) | v4473)
  t514 = (v4463 - v4417)
  t515 = extract<31:0>(v4336)
  t516 = (v4521 + zext<?>(v4515))
  t517 = (v4524 - v4505)
  t518 = (v4533 + 0x18bca2)
  t519 = extract<63:56>(v4558)
  t520 = extract<55:48>(v4558)
  t521 = extract<47:40>(v4558)
  t522 = extract<39:32>(v4558)
  t523 = extract<31:24>(v4558)
  t524 = extract<23:16>(v4558)
  t525 = extract<15:8>(v4558)
  t526 = extract<31:0>(v4664)
  t527 = (v4666 & 0x9ab8d)
  t528 = (v4657 - v4677)
  t529 = (v4687 + zext<?>(v4681))
  t530 = (v4657 - v4699)
  t531 = (v4690 - (v4669 + zext<?>(v4708)))
  t532 = (v4714 + 0x24d5c6)
  t533 = extract<63:56>(v4739)
  t534 = extract<55:48>(v4739)
  t535 = extract<47:40>(v4739)
  t536 = extract<39:32>(v4739)
  t537 = extract<31:24>(v4739)
  t538 = extract<23:16>(v4739)
  t539 = extract<15:8>(v4739)
  t540 = (v4843 & 0x3f2626)
  t541 = (v4856 - v4836)
  t542 = (extract<31:0>(v4878) | v4848)
  t543 = (v4836 - v4677)
  t544 = (v4896 + zext<?>(v4890))
  t545 = (v4899 - v4880)
  t546 = (v4908 + 0x3f9313)
  t547 = extract<63:56>(v4933)
  t548 = extract<55:48>(v4933)
  t549 = extract<47:40>(v4933)
  t550 = extract<39:32>(v4933)
  t551 = extract<31:24>(v4933)
  t552 = extract<23:16>(v4933)
  t553 = extract<15:8>(v4933)
  t554 = extract<31:0>(v4846)
  t555 = extract<63:56>(v4846)
  t556 = extract<55:48>(v4846)
  t557 = extract<47:40>(v4846)
  t558 = extract<39:32>(v4846)
  t559 = extract<31:24>(v4846)
  t560 = extract<23:16>(v4846)
  t561 = extract<15:8>(v4846)
  t562 = (v5035 & 0x137aa4)
  t563 = (v5057 - v5028)
  t564 = (extract<31:0>(v5079) | v5049)
  t565 = (v5028 - v4980)
  t566 = extract<63:56>(v4336)
  t567 = extract<55:48>(v4336)
  t568 = extract<47:40>(v4336)
  t569 = extract<39:32>(v4336)
  t570 = extract<31:24>(v4336)
  t571 = extract<23:16>(v4336)
  t572 = extract<15:8>(v4336)
  t573 = (v5108 + zext<?>(v5091))
  t574 = (v5111 - v5081)
  t575 = (v5120 + 0x9bd52)
  t576 = extract<63:56>(v5145)
  t577 = extract<55:48>(v5145)
  t578 = extract<47:40>(v5145)
  t579 = extract<39:32>(v5145)
  t580 = extract<31:24>(v5145)
  t581 = extract<23:16>(v5145)
  t582 = extract<15:8>(v5145)
  t583 = (v5251 & 0x1f0b69)
  t584 = (v5244 - v4677)
  t585 = (extract<31:0>(v4336) + zext<?>(v5264))
  t586 = (v5244 - v5279)
  t587 = (v5270 - (v5254 + zext<?>(v5288)))
  t588 = (v5294 + 0x2f85b4)
  t589 = extract<63:56>(v5319)
  t590 = extract<55:48>(v5319)
  t591 = extract<47:40>(v5319)
  t592 = extract<39:32>(v5319)
  t593 = extract<31:24>(v5319)
  t594 = extract<23:16>(v5319)
  t595 = extract<15:8>(v5319)
  t596 = extract<63:56>(v6318)
  t597 = extract<55:48>(v6318)
  t598 = extract<47:40>(v6318)
  t599 = extract<39:32>(v6318)
  t600 = (v6795 - v6802)
  t601 = ((v6810 == 1) ? 0x1 : 0x0)
  t602 = extract<63:56>(v6860)
  t603 = extract<55:48>(v6860)
  t604 = extract<47:40>(v6860)
  t605 = extract<39:32>(v6860)
  t606 = extract<31:24>(v6860)
  t607 = extract<23:16>(v6860)
  t608 = extract<15:8>(v6860)
  t609 = extract<63:56>(v6875)
  t610 = extract<55:48>(v6875)
  t611 = extract<47:40>(v6875)
  t612 = extract<39:32>(v6875)
  t613 = extract<31:24>(v6875)
  t614 = extract<23:16>(v6875)
  t615 = extract<15:8>(v6875)
  t616 = (v6899 - v6906)
  t617 = ((v6914 == 1) ? 0x1 : 0x0)
  t618 = extract<63:56>(v6966)
  t619 = extract<55:48>(v6966)
  t620 = extract<47:40>(v6966)
  t621 = extract<39:32>(v6966)
  t622 = extract<31:24>(v6966)
  t623 = extract<23:16>(v6966)
  t624 = extract<15:8>(v6966)
  t625 = extract<63:56>(v6981)
  t626 = extract<55:48>(v6981)
  t627 = extract<47:40>(v6981)
  t628 = extract<39:32>(v6981)
  t629 = extract<31:24>(v6981)
  t630 = extract<23:16>(v6981)
  t631 = extract<15:8>(v6981)
  t632 = (v7007 - v7014)
  t633 = extract<63:56>(v7068)
  t634 = extract<55:48>(v7068)
  t635 = extract<47:40>(v7068)
  t636 = extract<39:32>(v7068)
  t637 = extract<31:24>(v7068)
  t638 = extract<23:16>(v7068)
  t639 = extract<15:8>(v7068)
  t640 = extract<63:56>(v7081)
  t641 = extract<55:48>(v7081)
  t642 = extract<47:40>(v7081)
  t643 = extract<39:32>(v7081)
  t644 = extract<31:24>(v7081)
  t645 = extract<23:16>(v7081)
  t646 = extract<15:8>(v7081)
  t647 = extract<63:56>(v7107)
  t648 = extract<55:48>(v7107)
  t649 = extract<47:40>(v7107)
  t650 = extract<39:32>(v7107)
  t651 = extract<31:24>(v7107)
  t652 = extract<23:16>(v7107)
  t653 = extract<15:8>(v7107)
  t654 = ((((v6914 == 1) ? 0x1 : 0x0) & ((v6810 == 1) ? 0x1 : 0x0)) & ((v7022 == 1) ? 0x1 : 0x0))
  t655 = zext<?>(v7211)
  t656 = (v3963 ^ 0x1)
  t657 = zext<?>(v7475)
  t658 = extract<63:56>(v7518)
  t659 = extract<55:48>(v7518)
  t660 = extract<47:40>(v7518)
  t661 = extract<39:32>(v7518)
  t662 = extract<31:24>(v7518)
  t663 = extract<23:16>(v7518)
  t664 = extract<15:8>(v7518)
  t665 = (extract<31:0>(v7585) & 0x2ba37f)
  t666 = (v7578 - v4233)
  t667 = (extract<31:0>(v7603) + zext<?>(v7597))
  t668 = (v7578 - v7614)
  t669 = (v7605 - (v7587 + zext<?>(v7623)))
  t670 = (v7629 + 0x35d1bf)
  t671 = extract<63:56>(v7782)
  t672 = extract<55:48>(v7782)
  t673 = extract<47:40>(v7782)
  t674 = extract<39:32>(v7782)
  t675 = extract<31:24>(v7782)
  t676 = extract<23:16>(v7782)
  t677 = extract<15:8>(v7782)
  t678 = extract<63:56>(v7847)
  t679 = extract<55:48>(v7847)
  t680 = extract<47:40>(v7847)
  t681 = extract<39:32>(v7847)
  t682 = extract<31:24>(v7847)
  t683 = extract<23:16>(v7847)
  t684 = extract<15:8>(v7847)
  t685 = ((((v7022 == 1) ? 0x1 : 0x0) & ((v6810 == 1) ? 0x1 : 0x0)) & ((v6914 == 1) ? 0x1 : 0x0))
  t686 = zext<?>(v7936)
  t687 = extract<31:0>(v8110)
  t688 = (v8103 - v8096)
  t689 = (extract<31:0>(v8110) + zext<?>(v8136))
  t690 = (v8142 - (v8126 + zext<?>(v8160)))
  t691 = (extract<31:0>(v8792) & 0x152582)
  t692 = (v8785 - v8778)
  t693 = (extract<31:0>(v8817) | v8794)
  t694 = (v8778 - v8743)
  t695 = extract<63:56>(v8863)
  t696 = extract<55:48>(v8863)
  t697 = extract<47:40>(v8863)
  t698 = extract<39:32>(v8863)
  t699 = extract<31:24>(v8863)
  t700 = extract<23:16>(v8863)
  t701 = extract<15:8>(v8863)
  t702 = extract<63:56>(v7716)
  t703 = extract<55:48>(v7716)
  t704 = extract<47:40>(v7716)
  t705 = extract<39:32>(v7716)
  t706 = extract<31:24>(v7716)
  t707 = extract<23:16>(v7716)
  t708 = extract<15:8>(v7716)
  t709 = extract<63:56>(v8887)
  t710 = extract<55:48>(v8887)
  t711 = extract<47:40>(v8887)
  t712 = extract<39:32>(v8887)
  t713 = extract<31:24>(v8887)
  t714 = extract<23:16>(v8887)
  t715 = extract<15:8>(v8887)
  t716 = extract<63:56>(v8900)
  t717 = extract<55:48>(v8900)
  t718 = extract<47:40>(v8900)
  t719 = extract<39:32>(v8900)
  t720 = extract<31:24>(v8900)
  t721 = extract<23:16>(v8900)
  t722 = extract<15:8>(v8900)
  t723 = extract<63:56>(v8316)
  t724 = extract<55:48>(v8316)
  t725 = extract<47:40>(v8316)
  t726 = extract<39:32>(v8316)
  t727 = extract<31:24>(v8316)
  t728 = extract<23:16>(v8316)
  t729 = extract<15:8>(v8316)
  t730 = extract<63:56>(v8532)
  t731 = extract<55:48>(v8532)
  t732 = extract<47:40>(v8532)
  t733 = extract<39:32>(v8532)
  t734 = extract<31:24>(v8532)
  t735 = extract<23:16>(v8532)
  t736 = extract<15:8>(v8532)
  t737 = (extract<31:0>(v8983) + zext<?>(v8829))
  t738 = (v8985 - v8819)
  t739 = (v9007 + 0x2a92c1)
  t740 = extract<63:56>(v9067)
  t741 = extract<55:48>(v9067)
  t742 = extract<47:40>(v9067)
  t743 = extract<39:32>(v9067)
  t744 = extract<31:24>(v9067)
  t745 = extract<23:16>(v9067)
  t746 = extract<15:8>(v9067)
  t747 = extract<63:56>(v9160)
  t748 = extract<55:48>(v9160)
  t749 = extract<47:40>(v9160)
  t750 = extract<39:32>(v9160)
  t751 = extract<31:24>(v9160)
  t752 = extract<23:16>(v9160)
  t753 = extract<15:8>(v9160)
  t754 = extract<63:56>(v9343)
  t755 = extract<55:48>(v9343)
  t756 = extract<47:40>(v9343)
  t757 = extract<39:32>(v9343)
  t758 = extract<31:24>(v9343)
  t759 = extract<23:16>(v9343)
  t760 = extract<15:8>(v9343)
  t761 = extract<63:56>(v9800)
  t762 = extract<55:48>(v9800)
  t763 = extract<47:40>(v9800)
  t764 = extract<39:32>(v9800)
  t765 = extract<31:24>(v9800)
  t766 = extract<23:16>(v9800)
  t767 = extract<15:8>(v9800)
  t768 = extract<63:56>(v9830)
  t769 = extract<55:48>(v9830)
  t770 = extract<47:40>(v9830)
  t771 = extract<39:32>(v9830)
  t772 = extract<31:24>(v9830)
  t773 = extract<23:16>(v9830)
  t774 = extract<15:8>(v9830)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142139c03: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141f09dff: mov rbp, rsp
    rbp = v2770;

    // 0x141f09e09: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141f09e38: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141f09e52: mov r8, rdx
    r8 = v2857;

    // 0x141f09e6e: mov r10, rdx
    r10 = v2889;

    // 0x141f09e97: mov rax, rsi
    rax = v2924;

    // 0x141f09e9d: mov rdi, rax
    rdi = v2935;

    // 0x141f09eb2: mov rax, rcx
    rax = v2917;

    // 0x141f09eb8: add rax, rdi
    rax = v2940;

    // 0x141f09ec7: add rcx, rax
    rcx = v2971;

    // 0x141f09ee1: add rdi, rdi
    rdi = v2993;

    // 0x141f09ee4: mov rsi, rcx
    rsi = v2981;

    // 0x141f09ee7: sub rcx, rdi
    rcx = v2981;

    // 0x141f09eea: mov rdi, rax
    rdi = v2963;

    // 0x141f09ef6: mov rdi, rax
    rdi = v2963;

    // 0x141f09f0b: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x141f09f7e: mov rdi, r8
    rdi = v2859;

    // 0x141f09f81: or rdi, r10
    rdi = v3223;

    // 0x141f09f8e: imul rsi, rdi
    rsi = v3234;

    // 0x141f09f92: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141f09f9d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141f09fa9: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141f09fbb: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141f09fc7: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141f09fd6: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141f0a000: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141f0a00f: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141f0a01e: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x141f0a035: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141f0a053: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141f0a062: mov eax, dword ptr [r12 + 0x158]
    rax = t1;

    // 0x141f0a06e: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141f0a081: mov rsi, r8
    rsi = v3470;

    // 0x141f0a088: imul rcx, r10
    rcx = t2;

    // 0x141f0a08c: mov rax, r10
    rax = v3389;

    // 0x141f0a096: mov r10, rcx
    r10 = v3481;

    // 0x141f0a099: shr r10, 0x2a
    r10 = t3;

    // 0x141f0a09d: mov r11, r8
    r11 = v3470;

    // 0x141f0a0a3: add rcx, r8
    rcx = v3481;

    // 0x141f0a0a6: and rcx, rbx
    rcx = t4;

    // 0x141f0a0ac: adc r10d, esi
    r10 = t5;

    // 0x141f0a0af: mov r11d, r10d
    r11 = t5;

    // 0x141f0a0b2: shl r10, 0x2a
    r10 = t6;

    // 0x141f0a0b6: or r10, rcx
    r10 = t7;

    // 0x141f0a0b9: shr r11d, 0x15
    r11 = t8;

    // 0x141f0a0bd: and r11d, 1
    r11 = t9;

    // 0x141f0a0c5: mov rsi, rax
    rsi = v3485;

    // 0x141f0a0c8: shr rsi, 0x3f
    rsi = t10;

    // 0x141f0a0cc: xor esi, r8d
    rsi = t11;

    // 0x141f0a0d2: xor bl, r11b
    rbx = t12;

    // 0x141f0a0e6: mov r12, r10
    r12 = v3557;

    // 0x141f0a0e9: xor r12, r15
    r12 = t13;

    // 0x141f0a0ec: imul r12, r15
    r12 = t14;

    // 0x141f0a0f0: mov rcx, r12
    rcx = v3635;

    // 0x141f0a0f3: shr rcx, 0x3c
    rcx = t15;

    // 0x141f0a0f7: mov r14, r12
    r14 = v3635;

    // 0x141f0a0fa: shr r14, 0x20
    r14 = t16;

    // 0x141f0a0fe: shr r14, cl
    r14 = t17;

    // 0x141f0a101: and bl, sil
    rbx = t18;

    // 0x141f0a104: xor bl, r11b
    rbx = t19;

    // 0x141f0a107: xor r14, r12
    r14 = t20;

    // 0x141f0a10a: imul r14, r15
    r14 = t21;

    // 0x141f0a118: mov r12, r10
    r12 = v3557;

    // 0x141f0a11b: xor r12, r15
    r12 = t22;

    // 0x141f0a11e: imul r12, r15
    r12 = t23;

    // 0x141f0a122: mov rcx, r12
    rcx = v3700;

    // 0x141f0a125: shr rcx, 0x3c
    rcx = t24;

    // 0x141f0a129: mov r11, r12
    r11 = v3700;

    // 0x141f0a12c: shr r11, 0x20
    r11 = t25;

    // 0x141f0a130: shr r11, cl
    r11 = t26;

    // 0x141f0a133: xor r11, r12
    r11 = t27;

    // 0x141f0a136: imul r11, r15
    r11 = t28;

    // 0x141f0a13a: xor r14, r11
    r14 = t29;

    // 0x141f0a147: mov r12, r10
    r12 = v3557;

    // 0x141f0a14a: xor r12, rdx
    r12 = t30;

    // 0x141f0a14d: imul r12, rdx
    r12 = t31;

    // 0x141f0a151: mov rcx, r12
    rcx = v3758;

    // 0x141f0a154: shr rcx, 0x3c
    rcx = t32;

    // 0x141f0a158: mov r15, r12
    r15 = v3758;

    // 0x141f0a15b: shr r15, 0x20
    r15 = t33;

    // 0x141f0a15f: shr r15, cl
    r15 = t34;

    // 0x141f0a16c: xor rax, r14
    rax = t35;

    // 0x141f0a16f: xor r15, r12
    r15 = t36;

    // 0x141f0a172: imul r15, rdx
    r15 = t37;

    // 0x141f0a176: xor r15, r11
    r15 = t38;

    // 0x141f0a183: xor r10, r14
    r10 = t39;

    // 0x141f0a186: imul r10, r14
    r10 = t40;

    // 0x141f0a18a: mov rcx, r10
    rcx = v3823;

    // 0x141f0a18d: shr rcx, 0x3c
    rcx = t41;

    // 0x141f0a191: mov r12, r10
    r12 = v3823;

    // 0x141f0a194: shr r12, 0x20
    r12 = t42;

    // 0x141f0a198: shr r12, cl
    r12 = t43;

    // 0x141f0a1a5: xor rcx, r15
    rcx = t44;

    // 0x141f0a1a8: or rcx, rax
    rcx = t45;

    // 0x141f0a1ab: xor r12, r10
    r12 = t46;

    // 0x141f0a1ae: imul r12, r14
    r12 = t47;

    // 0x141f0a1b2: xor r12, r11
    r12 = t48;

    // 0x141f0a1bf: xor rax, r12
    rax = t49;

    // 0x141f0a1c2: or rax, rcx
    rax = t50;

    // 0x141f0a1c5: not bl
    rbx = t51;

    // 0x141f0a1c7: setne cl
    rcx = t52;

    // 0x141f0a1ca: and cl, bl
    rcx = t53;

    // 0x141f0a1cc: xor r8b, cl
    r8 = t54;

    // 0x141f0a1cf: and r8b, sil
    r8 = t55;

    // 0x141f0a1dc: mov r12, r9
    r12 = v2792;

    // 0x141f0a1f2: xor r8b, cl
    r8 = t56;

    // 0x141f0a1f5: movzx ecx, r8b
    rcx = t57;

    // 0x141f0a1fd: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3185;

    // 0x141f0a201: imul rdx, rcx
    rdx = t58;

    // 0x141f0a20c: mov r8, rax
    r8 = v3984;

    // 0x141f0a219: mov r10, r8
    r10 = v3990;

    // 0x141f0a21c: sub r10, rdx
    r10 = t59;

    // 0x141f0a21f: mov r11, rdx
    r11 = v3980;

    // 0x141f0a222: imul r10, rdi
    r10 = v4000;

    // 0x141f0a22a: imul r9, rcx
    r9 = t60;

    // 0x141f0a22e: sub r8, r9
    r8 = t61;

    // 0x141f0a231: mov r10, r9
    r10 = v4025;

    // 0x141f0a234: imul r8, rdi
    r8 = v4029;

    // 0x141f0a249: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3324;

    // 0x141f0a260: mov r9, rax
    r9 = v4083;

    // 0x141f0a28a: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3430;

    // 0x141f0a291: mov rdx, r8
    rdx = v4122;

    // 0x141f0a294: and rdx, rsi
    rdx = t62;

    // 0x141f0a297: add rdx, rdx
    rdx = t63;

    // 0x141f0a29a: add rsi, r8
    rsi = t64;

    // 0x141f0a29d: mov rdi, rsi
    rdi = v4141;

    // 0x141f0a2a0: sub rsi, rdx
    rsi = t65;

    // 0x141f0a2a3: add r11, rbx
    r11 = t66;

    // 0x141f0a2aa: add r10, rbx
    r10 = t67;

    // 0x141f0a2b4: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2889;

    // 0x141f0a2cb: mov rdx, r8
    rdx = v4122;

    // 0x141f0a2d8: and rdx, r13
    rdx = t68;

    // 0x141f0a2db: mov rax, rdx
    rax = v4233;

    // 0x141f0a2e2: and rdi, r13
    rdi = t69;

    // 0x141f0a2e5: mov rdx, r8
    rdx = v4122;

    // 0x141f0a2e8: shr rdx, 0x2a
    rdx = t70;

    // 0x141f0a2ec: mov r10, rdx
    r10 = v4262;

    // 0x141f0a2ef: mov r11, r8
    r11 = v4122;

    // 0x141f0a2f2: mov r14, r8
    r14 = v4122;

    // 0x141f0a2f5: shr r11, 0x29
    r11 = t71;

    // 0x141f0a2f9: mov edx, r11d
    rdx = t72;

    // 0x141f0a2fc: and edx, 0x3ca07c
    rdx = t73;

    // 0x141f0a302: and rsi, r13
    rsi = t74;

    // 0x141f0a30b: seta r8b
    r8 = t75;

    // 0x141f0a30f: or r8d, edx
    r8 = t76;

    // 0x141f0a315: mov eax, r10d
    rax = t77;

    // 0x141f0a318: mov r15, r10
    r15 = v4269;

    // 0x141f0a31b: adc eax, 0
    rax = t78;

    // 0x141f0a31e: sub eax, r8d
    rax = t79;

    // 0x141f0a321: add eax, 0x1e503e
    rax = t80;

    // 0x141f0a326: shl rax, 0x2a
    rax = t81;

    // 0x141f0a32a: or rax, rsi
    rax = t82;

    // 0x141f0a35b: mov rdi, r14
    rdi = v4273;

    // 0x141f0a35e: and rdi, rdx
    rdi = t83;

    // 0x141f0a361: add rdi, rdi
    rdi = t84;

    // 0x141f0a364: lea rsi, [r14 + rdx]
    rsi = t85;

    // 0x141f0a368: mov r8, rsi
    r8 = v4436;

    // 0x141f0a36b: sub rsi, rdi
    rsi = t86;

    // 0x141f0a379: and r8, r13
    r8 = t87;

    // 0x141f0a37c: mov edi, r11d
    rdi = t88;

    // 0x141f0a37f: and edi, 0x317944
    rdi = t89;

    // 0x141f0a385: and rsi, r13
    rsi = t90;

    // 0x141f0a38e: seta r10b
    r10 = t91;

    // 0x141f0a392: or r10d, edi
    r10 = t92;

    // 0x141f0a398: mov eax, r15d
    rax = t93;

    // 0x141f0a39b: adc eax, 0
    rax = t94;

    // 0x141f0a39e: sub eax, r10d
    rax = t95;

    // 0x141f0a3a1: add eax, 0x18bca2
    rax = t96;

    // 0x141f0a3a6: shl rax, 0x2a
    rax = t97;

    // 0x141f0a3aa: or rax, rsi
    rax = t98;

    // 0x141f0a3be: mov r9, r12
    r9 = v3929;

    // 0x141f0a3db: and rdx, r14
    rdx = t99;

    // 0x141f0a3de: add rdx, rdx
    rdx = t100;

    // 0x141f0a3eb: add rsi, r14
    rsi = t101;

    // 0x141f0a3ee: mov rdi, rsi
    rdi = v4624;

    // 0x141f0a3f1: sub rsi, rdx
    rsi = t102;

    // 0x141f0a3fc: and rdi, r13
    rdi = t103;

    // 0x141f0a3ff: mov r8, r11
    r8 = v4275;

    // 0x141f0a402: mov edx, r8d
    rdx = t104;

    // 0x141f0a405: and edx, 0x9ab8d
    rdx = t105;

    // 0x141f0a40b: mov r10, qword ptr [rbp - 0x58]
    r10 = v4233;

    // 0x141f0a412: mov eax, r15d
    rax = t106;

    // 0x141f0a415: adc eax, 0
    rax = t107;

    // 0x141f0a418: and rsi, r13
    rsi = t108;

    // 0x141f0a41e: sbb eax, edx
    rax = t109;

    // 0x141f0a420: add eax, 0x24d5c6
    rax = t110;

    // 0x141f0a425: shl rax, 0x2a
    rax = t111;

    // 0x141f0a429: or rax, rsi
    rax = t112;

    // 0x141f0a457: mov rdx, r14
    rdx = v4273;

    // 0x141f0a45a: and rdx, rsi
    rdx = t113;

    // 0x141f0a45d: add rdx, rdx
    rdx = t114;

    // 0x141f0a460: add rsi, r14
    rsi = t115;

    // 0x141f0a463: mov rdi, rsi
    rdi = v4803;

    // 0x141f0a466: sub rsi, rdx
    rsi = t116;

    // 0x141f0a474: and rdi, r13
    rdi = t117;

    // 0x141f0a477: mov edx, r8d
    rdx = t118;

    // 0x141f0a47a: mov r12, r11
    r12 = v4275;

    // 0x141f0a47d: and edx, 0x3f2626
    rdx = t119;

    // 0x141f0a483: and rsi, r13
    rsi = t120;

    // 0x141f0a48c: seta r8b
    r8 = t121;

    // 0x141f0a490: or r8d, edx
    r8 = t122;

    // 0x141f0a496: mov eax, r15d
    rax = t123;

    // 0x141f0a499: adc eax, 0
    rax = t124;

    // 0x141f0a49c: sub eax, r8d
    rax = t125;

    // 0x141f0a49f: add eax, 0x3f9313
    rax = t126;

    // 0x141f0a4a4: shl rax, 0x2a
    rax = t127;

    // 0x141f0a4a8: or rax, rsi
    rax = t128;

    // 0x141f0a4cf: mov r11, rax
    r11 = v4970;

    // 0x141f0a4dc: mov rax, r14
    rax = v4273;

    // 0x141f0a4df: mov rdi, r14
    rdi = v4273;

    // 0x141f0a4e2: and rdi, rdx
    rdi = t129;

    // 0x141f0a4e5: add rdi, rdi
    rdi = t130;

    // 0x141f0a4e8: lea rsi, [r14 + rdx]
    rsi = t131;

    // 0x141f0a4ec: mov r8, rsi
    r8 = v5001;

    // 0x141f0a4ef: sub rsi, rdi
    rsi = t132;

    // 0x141f0a4fd: and r8, r13
    r8 = t133;

    // 0x141f0a500: mov edi, r12d
    rdi = t134;

    // 0x141f0a50a: and edi, 0x137aa4
    rdi = t135;

    // 0x141f0a510: and rsi, r13
    rsi = t136;

    // 0x141f0a519: seta r14b
    r14 = t137;

    // 0x141f0a51d: or r14d, edi
    r14 = t138;

    // 0x141f0a52a: mov edx, r15d
    rdx = t139;

    // 0x141f0a52d: adc edx, 0
    rdx = t140;

    // 0x141f0a530: sub edx, r14d
    rdx = t141;

    // 0x141f0a533: add edx, 0x9bd52
    rdx = t142;

    // 0x141f0a539: shl rdx, 0x2a
    rdx = t143;

    // 0x141f0a53d: or rdx, rsi
    rdx = t144;

    // 0x141f0a564: mov rdi, rcx
    rdi = v5182;

    // 0x141f0a571: and rcx, rax
    rcx = t145;

    // 0x141f0a574: add rcx, rcx
    rcx = t146;

    // 0x141f0a581: add rdx, rax
    rdx = t147;

    // 0x141f0a584: mov rsi, rdx
    rsi = v5211;

    // 0x141f0a587: sub rdx, rcx
    rdx = t148;

    // 0x141f0a595: and rsi, r13
    rsi = t149;

    // 0x141f0a598: mov ecx, r12d
    rcx = t150;

    // 0x141f0a59b: and ecx, 0x1f0b69
    rcx = t151;

    // 0x141f0a5a4: adc r15d, 0
    r15 = t152;

    // 0x141f0a5a8: and rdx, r13
    rdx = t153;

    // 0x141f0a5ae: sbb r15d, ecx
    r15 = t154;

    // 0x141f0a5b1: add r15d, 0x2f85b4
    r15 = t155;

    // 0x141f0a5b8: shl r15, 0x2a
    r15 = t156;

    // 0x141f0a5bc: or r15, rdx
    r15 = t157;

    // 0x141f0a5d3: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3324;

    // 0x141f0a5d7: mov rdx, rsi
    rdx = v5346;

    // 0x141f0a601: mov rdx, rax
    rdx = v5350;

    // 0x141f0a607: mov rax, rsi
    rax = v5346;

    // 0x141f0a60d: mov rsi, rdx
    rsi = v5399;

    // 0x141f0a61d: mov r13, qword ptr [rbp - 0x48]
    r13 = v3965;

    // 0x141f0a621: imul rcx, r13
    rcx = t158;

    // 0x141f0a625: add rdx, rcx
    rdx = t159;

    // 0x141f0a628: mov r15, qword ptr [rbp - 0x50]
    r15 = v2825;

    // 0x141f0a640: sub rcx, rdx
    rcx = v5448;

    // 0x141f0a653: add rdi, rdx
    rdi = v5474;

    // 0x141f0a65a: add rdi, rsi
    rdi = v5482;

    // 0x141f0a67e: mov r12, r9
    r12 = v4585;

    // 0x141f0a695: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3376;

    // 0x141f0a69c: sub rdx, rcx
    rdx = t160;

    // 0x141f0a69f: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3079;

    // 0x141f0a6a6: sub rdx, rsi
    rdx = v5557;

    // 0x141f0a6a9: sub rdx, r8
    rdx = t161;

    // 0x141f0a6b6: add rdi, rdx
    rdi = t162;

    // 0x141f0a6bc: add rcx, rsi
    rcx = v5593;

    // 0x141f0a6d0: add rdx, rdi
    rdx = v5611;

    // 0x141f0a6e4: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2838;

    // 0x141f0a6eb: mov rdx, r9
    rdx = v5644;

    // 0x141f0a6ee: xor rdx, rsi
    rdx = v5642;

    // 0x141f0a6f5: mov rcx, rdx
    rcx = v5655;

    // 0x141f0a6fc: mov rdi, rdx
    rdi = v5655;

    // 0x141f0a709: mov r14, rdi
    r14 = v5684;

    // 0x141f0a716: mov r8, r9
    r8 = v5644;

    // 0x141f0a719: xor r8, rdi
    r8 = v5693;

    // 0x141f0a720: mov rcx, r8
    rcx = v5704;

    // 0x141f0a727: mov rdx, r8
    rdx = v5704;

    // 0x141f0a746: mov rdi, r9
    rdi = v5644;

    // 0x141f0a749: mov rax, r9
    rax = v5644;

    // 0x141f0a74c: xor rdi, rsi
    rdi = v5748;

    // 0x141f0a753: mov rcx, rdi
    rcx = v5761;

    // 0x141f0a75a: mov r9, rdi
    r9 = v5761;

    // 0x141f0a785: mov rdi, rax
    rdi = v5752;

    // 0x141f0a788: xor rdi, rsi
    rdi = v5817;

    // 0x141f0a78f: mov rcx, rdi
    rcx = v5828;

    // 0x141f0a796: mov r9, rdi
    r9 = v5828;

    // 0x141f0a7e1: mov r9, rax
    r9 = v5752;

    // 0x141f0a7e4: xor r9, r8
    r9 = v5928;

    // 0x141f0a7eb: mov rcx, r9
    rcx = v5939;

    // 0x141f0a7f2: mov r14, r9
    r14 = v5939;

    // 0x141f0a813: mov rax, qword ptr [rbp - 0x38]
    rax = v4010;

    // 0x141f0a817: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4159;

    // 0x141f0a826: mov rax, qword ptr [rbp - 0x28]
    rax = v4039;

    // 0x141f0a82a: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4178;

    // 0x141f0a85e: sub r11, rsi
    r11 = v6065;

    // 0x141f0a876: mov r10, qword ptr [rbp - 0x60]
    r10 = v3285;

    // 0x141f0a87a: mov rdx, r10
    rdx = v6094;

    // 0x141f0a884: mov rcx, rdx
    rcx = v6105;

    // 0x141f0a88b: mov rdi, rdx
    rdi = v6105;

    // 0x141f0a895: add r11, rsi
    r11 = v6052;

    // 0x141f0a8a9: mov rsi, r10
    rsi = v6094;

    // 0x141f0a8b3: mov rcx, rsi
    rcx = v6164;

    // 0x141f0a8ba: mov rax, rsi
    rax = v6164;

    // 0x141f0a8d5: sub rdx, r11
    rdx = v6204;

    // 0x141f0a8d8: mov ecx, r13d
    rcx = t57;

    // 0x141f0a8db: and cl, r15b
    rcx = t163;

    // 0x141f0a8e9: mov rbx, rdx
    rbx = v6236;

    // 0x141f0a912: mov rdi, r10
    rdi = v6094;

    // 0x141f0a91c: mov rcx, rdi
    rcx = v6289;

    // 0x141f0a923: mov r8, rdi
    r8 = v6289;

    // 0x141f0a92a: shr r8, cl
    r8 = v6304;

    // 0x141f0a92d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3444;

    // 0x141f0a938: mov r9, qword ptr [rbp - 0x98]
    r9 = v4199;

    // 0x141f0a970: mov r8, r10
    r8 = v6094;

    // 0x141f0a97a: mov rcx, r8
    rcx = v6393;

    // 0x141f0a981: mov r14, r8
    r14 = v6393;

    // 0x141f0a9c0: mov r14, rcx
    r14 = v6487;

    // 0x141f0a9d8: mov rcx, r10
    rcx = v6516;

    // 0x141f0a9df: mov rdi, r10
    rdi = v6516;

    // 0x141f0a9fa: mov rdx, rdi
    rdx = v6556;

    // 0x141f0a9fd: sub rdx, r11
    rdx = v6574;

    // 0x141f0aa07: sub rdx, rbx
    rdx = v6576;

    // 0x141f0aa14: imul r9, qword ptr [rbp - 0x68]
    r9 = t164;

    // 0x141f0aa19: mov rsi, r9
    rsi = v6605;

    // 0x141f0aa26: xor rsi, rdi
    rsi = t165;

    // 0x141f0aa29: imul rsi, rdi
    rsi = t166;

    // 0x141f0aa2d: mov rcx, rsi
    rcx = v6620;

    // 0x141f0aa30: shr rcx, 0x3c
    rcx = t167;

    // 0x141f0aa34: mov rax, rsi
    rax = v6620;

    // 0x141f0aa37: shr rax, 0x20
    rax = t168;

    // 0x141f0aa3b: shr rax, cl
    rax = t169;

    // 0x141f0aa4b: xor rax, rsi
    rax = t170;

    // 0x141f0aa4e: imul rax, rdi
    rax = t171;

    // 0x141f0aa5c: mov rdi, r9
    rdi = v6605;

    // 0x141f0aa5f: xor rdi, rsi
    rdi = t172;

    // 0x141f0aa62: imul rdi, rsi
    rdi = t173;

    // 0x141f0aa66: mov rcx, rdi
    rcx = v6681;

    // 0x141f0aa69: shr rcx, 0x3c
    rcx = t174;

    // 0x141f0aa6d: mov rdx, rdi
    rdx = v6681;

    // 0x141f0aa70: shr rdx, 0x20
    rdx = t175;

    // 0x141f0aa74: shr rdx, cl
    rdx = t176;

    // 0x141f0aa77: xor rdx, rdi
    rdx = t177;

    // 0x141f0aa7a: imul rdx, rsi
    rdx = t178;

    // 0x141f0aa92: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2889;

    // 0x141f0aa9d: add rsi, r11
    rsi = v6134;

    // 0x141f0aaaa: sub rdi, rsi
    rdi = v6768;

    // 0x141f0aab8: xor rax, rdx
    rax = t179;

    // 0x141f0aad6: mov r13, r9
    r13 = v6605;

    // 0x141f0aad9: xor r13, rax
    r13 = t180;

    // 0x141f0aadc: imul r13, rax
    r13 = t181;

    // 0x141f0aae0: mov rcx, r13
    rcx = v6827;

    // 0x141f0aae3: shr rcx, 0x3c
    rcx = t182;

    // 0x141f0aae7: mov r14, r13
    r14 = v6827;

    // 0x141f0aaea: shr r14, 0x20
    r14 = t183;

    // 0x141f0aaee: shr r14, cl
    r14 = t184;

    // 0x141f0aaf8: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4214;

    // 0x141f0aafc: mov r10, qword ptr [rbp - 0x90]
    r10 = v4372;

    // 0x141f0ab07: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4448;

    // 0x141f0ab0e: mov r10, qword ptr [rbp - 0x80]
    r10 = v4558;

    // 0x141f0ab16: xor r14, r13
    r14 = t185;

    // 0x141f0ab19: imul r14, rax
    r14 = t186;

    // 0x141f0ab1d: xor r14, rdx
    r14 = t187;

    // 0x141f0ab2d: sete bl
    rbx = t188;

    // 0x141f0ab3d: mov r14, r9
    r14 = v6605;

    // 0x141f0ab40: xor r14, rax
    r14 = t189;

    // 0x141f0ab43: imul r14, rax
    r14 = t190;

    // 0x141f0ab47: mov rcx, r14
    rcx = v6933;

    // 0x141f0ab4a: shr rcx, 0x3c
    rcx = t191;

    // 0x141f0ab4e: mov r13, r14
    r13 = v6933;

    // 0x141f0ab51: shr r13, 0x20
    r13 = t192;

    // 0x141f0ab55: shr r13, cl
    r13 = t193;

    // 0x141f0ab58: mov rcx, r15
    rcx = v6856;

    // 0x141f0ab5b: mov r10, qword ptr [rbp - 0x78]
    r10 = v4642;

    // 0x141f0ab5f: mov r15, qword ptr [rbp - 0x70]
    r15 = v4739;

    // 0x141f0ab67: mov r10, qword ptr [rbp - 0x158]
    r10 = v4821;

    // 0x141f0ab6e: mov r15, qword ptr [rbp - 0x140]
    r15 = v4933;

    // 0x141f0ab79: mov r10, rcx
    r10 = v6962;

    // 0x141f0ab7c: xor r13, r14
    r13 = t194;

    // 0x141f0ab7f: imul r13, rax
    r13 = t195;

    // 0x141f0ab83: xor r13, rdx
    r13 = t196;

    // 0x141f0ab93: sete r15b
    r15 = t197;

    // 0x141f0aba1: mov r14, r9
    r14 = v6605;

    // 0x141f0aba4: xor r14, rax
    r14 = t198;

    // 0x141f0aba7: imul r14, rax
    r14 = t199;

    // 0x141f0abab: mov rcx, r14
    rcx = v7037;

    // 0x141f0abae: shr rcx, 0x3c
    rcx = t200;

    // 0x141f0abb2: mov r13, r14
    r13 = v7037;

    // 0x141f0abb5: shr r13, 0x20
    r13 = t201;

    // 0x141f0abb9: shr r13, cl
    r13 = t202;

    // 0x141f0abbc: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5013;

    // 0x141f0abc3: mov r12, qword ptr [rbp - 0x138]
    r12 = v5145;

    // 0x141f0abce: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5319;

    // 0x141f0abd5: mov r12, qword ptr [rbp - 0x130]
    r12 = v5229;

    // 0x141f0abe0: xor r13, r14
    r13 = t203;

    // 0x141f0abe3: imul r13, rax
    r13 = t204;

    // 0x141f0abe7: xor r13, rdx
    r13 = t205;

    // 0x141f0abf1: mov rax, r13
    rax = v7107;

    // 0x141f0abf4: sub rax, r11
    rax = v7125;

    // 0x141f0abf7: sub rax, qword ptr [rbp - 0x128]
    rax = v7127;

    // 0x141f0abfe: sub rax, r8
    rax = v7135;

    // 0x141f0ac01: sub rax, rdi
    rax = v7143;

    // 0x141f0ac0e: add rcx, rax
    rcx = t206;

    // 0x141f0ac11: add rsi, qword ptr [rbp - 0x118]
    rsi = v3246;

    // 0x141f0ac18: add rsi, rdi
    rsi = v7169;

    // 0x141f0ac28: mov r12b, byte ptr [rbp - 1]
    r12 = t207;

    // 0x141f0ac2c: and bl, r12b
    rbx = t208;

    // 0x141f0ac2f: and bl, r15b
    rbx = t209;

    // 0x141f0ac32: movzx eax, bl
    rax = t210;

    // 0x141f0ac3c: mov rdi, rax
    rdi = v7215;

    // 0x141f0ac3f: add rdx, rcx
    rdx = v7187;

    // 0x141f0ac46: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3259;

    // 0x141f0ac4d: mov r8, qword ptr [rbp - 0x60]
    r8 = v3285;

    // 0x141f0ac51: sub rsi, r8
    rsi = t211;

    // 0x141f0ac54: mov rax, qword ptr [rbp - 0x28]
    rax = v6075;

    // 0x141f0ac58: or rax, qword ptr [rbp - 0x38]
    rax = v6034;

    // 0x141f0ac67: mov r11, qword ptr [rbp - 0xc8]
    r11 = v5531;

    // 0x141f0ac77: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v6000;

    // 0x141f0ac81: mov rcx, r8
    rcx = v7249;

    // 0x141f0ac87: sub rdx, rax
    rdx = v7313;

    // 0x141f0ac8a: sub rsi, rax
    rsi = v7251;

    // 0x141f0ac8d: add rax, r8
    rax = v7249;

    // 0x141f0ac95: add rax, rdx
    rax = v7337;

    // 0x141f0ac98: sub rsi, rdx
    rsi = v7329;

    // 0x141f0ac9b: mov rdx, rdi
    rdx = v7226;

    // 0x141f0ac9e: mov r13, rdi
    r13 = v7226;

    // 0x141f0aca5: or rdx, qword ptr [rbp - 0x50]
    rdx = v6778;

    // 0x141f0aca9: mov rbx, rdx
    rbx = v7380;

    // 0x141f0acac: mov r10, rdx
    r10 = v7380;

    // 0x141f0acb3: mov r8, qword ptr [rbp - 0x20]
    r8 = v6487;

    // 0x141f0acb7: or rbx, r8
    rbx = v7402;

    // 0x141f0acba: mov rdx, rsi
    rdx = v7357;

    // 0x141f0acc1: add rdx, rax
    rdx = v7349;

    // 0x141f0accb: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3404;

    // 0x141f0acd2: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3272;

    // 0x141f0acd6: sub rsi, rdx
    rsi = t212;

    // 0x141f0acd9: or r8, qword ptr [rbp - 0x108]
    r8 = v2857;

    // 0x141f0ace4: mov rax, qword ptr [rbp - 0x48]
    rax = v3965;

    // 0x141f0ace8: xor al, 1
    rax = t213;

    // 0x141f0acea: movzx eax, al
    rax = t214;

    // 0x141f0aced: or rax, r8
    rax = t215;

    // 0x141f0acf0: imul rax, rsi
    rax = t216;

    // 0x141f0acf4: sub r9, rdx
    r9 = t217;

    // 0x141f0acf7: sub r9, rax
    r9 = t218;

    // 0x141f0acfa: add rax, rdx
    rax = t219;

    // 0x141f0ad01: add r9, rax
    r9 = v7506;

    // 0x141f0ad12: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3430;

    // 0x141f0ad19: and rax, rsi
    rax = t220;

    // 0x141f0ad1c: add rax, rax
    rax = t221;

    // 0x141f0ad29: add rdx, rsi
    rdx = t222;

    // 0x141f0ad2c: mov rdi, rdx
    rdi = v7558;

    // 0x141f0ad2f: sub rdx, rax
    rdx = t223;

    // 0x141f0ad3c: and rdi, rsi
    rdi = t224;

    // 0x141f0ad3f: mov rax, qword ptr [rbp - 0xe0]
    rax = v4846;

    // 0x141f0ad46: and eax, 0x2ba37f
    rax = t225;

    // 0x141f0ad4f: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4336;

    // 0x141f0ad56: adc r8d, 0
    r8 = t226;

    // 0x141f0ad5a: and rdx, rsi
    rdx = t227;

    // 0x141f0ad60: sbb r8d, eax
    r8 = t228;

    // 0x141f0ad63: add r8d, 0x35d1bf
    r8 = t229;

    // 0x141f0ad6a: shl r8, 0x2a
    r8 = t230;

    // 0x141f0ad6e: or r8, rdx
    r8 = t231;

    // 0x141f0ad7b: imul rdi, r8
    rdi = t232;

    // 0x141f0ad89: imul r14, r8
    r14 = t233;

    // 0x141f0ad8d: add r14, rcx
    r14 = t234;

    // 0x141f0ad9f: mov rax, rdx
    rax = v7694;

    // 0x141f0ada2: or rax, r13
    rax = v7701;

    // 0x141f0ada5: imul r14, rax
    r14 = v7673;

    // 0x141f0ada9: mov rsi, rax
    rsi = v7703;

    // 0x141f0adac: add r14, rdi
    r14 = t235;

    // 0x141f0adbc: mov rax, qword ptr [rbp - 0x188]
    rax = v3298;

    // 0x141f0adc3: mov r8, rax
    r8 = v7733;

    // 0x141f0adc6: sub r8, rdi
    r8 = t236;

    // 0x141f0add3: add r9, r8
    r9 = t237;

    // 0x141f0ade3: imul r9, rsi
    r9 = v7747;

    // 0x141f0ade7: mov r13, rsi
    r13 = v7714;

    // 0x141f0adee: add r8, r9
    r8 = t238;

    // 0x141f0adff: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3324;

    // 0x141f0ae1f: add r9, qword ptr [rbp - 0x110]
    r9 = t239;

    // 0x141f0ae26: add r9, r8
    r9 = t240;

    // 0x141f0ae36: imul r9, r13
    r9 = v7825;

    // 0x141f0ae3a: add rsi, r9
    rsi = t241;

    // 0x141f0ae51: mov r13, qword ptr [rbp - 0x190]
    r13 = v3350;

    // 0x141f0ae65: mov rsi, qword ptr [rbp - 0x198]
    rsi = v3337;

    // 0x141f0ae7f: and r15b, r12b
    r15 = t242;

    // 0x141f0ae82: and r15b, byte ptr [rbp - 2]
    r15 = t243;

    // 0x141f0ae86: movzx r10d, r15b
    r10 = t244;

    // 0x141f0ae8e: or r10, rdx
    r10 = v7694;

    // 0x141f0ae91: imul rsi, r10
    rsi = v7914;

    // 0x141f0ae95: imul r10, r9
    r10 = v7906;

    // 0x141f0aecb: mov rsi, qword ptr [rbp - 0x178]
    rsi = v5494;

    // 0x141f0aed2: mov rdi, qword ptr [rbp - 0x170]
    rdi = v5623;

    // 0x141f0aedd: mov r15, qword ptr [rbp - 0x28]
    r15 = v6075;

    // 0x141f0aee1: mov rdx, r15
    rdx = v8037;

    // 0x141f0aee4: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v3363;

    // 0x141f0af0b: mov r10, qword ptr [rbp - 0xc0]
    r10 = v6000;

    // 0x141f0af12: mov r13, r10
    r13 = v8059;

    // 0x141f0af15: mov r9, rax
    r9 = v7733;

    // 0x141f0af18: or r13, rax
    r13 = v7733;

    // 0x141f0af1b: lea rdx, [r10 + rax]
    rdx = v7733;

    // 0x141f0af1f: mov r11, r10
    r11 = v8059;

    // 0x141f0af22: mov r10, rdx
    r10 = v8072;

    // 0x141f0af28: add rdi, rsi
    rdi = v8041;

    // 0x141f0af35: and rax, r12
    rax = t245;

    // 0x141f0af38: and r10, r12
    r10 = t246;

    // 0x141f0af3b: shr r9, 0x2a
    r9 = t247;

    // 0x141f0af46: or r13d, r9d
    r13 = t248;

    // 0x141f0af4c: adc r11d, r9d
    r11 = t249;

    // 0x141f0af55: sbb r11d, r13d
    r11 = t250;

    // 0x141f0af58: mov r9, r8
    r9 = v8055;

    // 0x141f0af5b: sub r9, rsi
    r9 = t251;

    // 0x141f0af5e: add r9, rdx
    r9 = v8177;

    // 0x141f0af61: shl r11, 0x2a
    r11 = t252;

    // 0x141f0af65: add r9, r11
    r9 = t253;

    // 0x141f0af68: mov r12, qword ptr [rbp - 0x10]
    r12 = v6223;

    // 0x141f0af70: add rdi, r9
    rdi = v8086;

    // 0x141f0af73: sub r8, r9
    r8 = v8055;

    // 0x141f0af80: imul r9, rsi
    r9 = t254;

    // 0x141f0af8e: imul rdx, rsi
    rdx = t255;

    // 0x141f0af92: add r9, r8
    r9 = v8232;

    // 0x141f0af95: add rdx, r8
    rdx = v8238;

    // 0x141f0af98: mov r11, qword ptr [rbp - 0x20]
    r11 = v6487;

    // 0x141f0afa0: add rdi, r8
    rdi = v8214;

    // 0x141f0afa3: sub r9, r8
    r9 = v8242;

    // 0x141f0afa6: sub rdx, r8
    rdx = v8250;

    // 0x141f0afa9: mov rax, qword ptr [rbp - 0x50]
    rax = v6778;

    // 0x141f0afb1: add rdi, r9
    rdi = v8264;

    // 0x141f0afb4: sub rdx, r9
    rdx = v8280;

    // 0x141f0afb7: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7226;

    // 0x141f0afbf: add rdx, rdi
    rdx = v8294;

    // 0x141f0afcc: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v3138;

    // 0x141f0afd7: mov r13, qword ptr [rbp - 0xd0]
    r13 = v2838;

    // 0x141f0afde: sub rdi, r13
    rdi = v8328;

    // 0x141f0afe9: sub r10, r8
    r10 = v8326;

    // 0x141f0aff0: add r8, r10
    r8 = v8356;

    // 0x141f0aff3: add r10, rdi
    r10 = v8342;

    // 0x141f0b000: imul r9, qword ptr [rbp - 0xd8]
    r9 = t256;

    // 0x141f0b016: sub rdi, r10
    rdi = v8384;

    // 0x141f0b01c: mov r12, r10
    r12 = v8396;

    // 0x141f0b01f: sub r10, r13
    r10 = v8396;

    // 0x141f0b022: add r10, r9
    r10 = v8378;

    // 0x141f0b029: add r8, r12
    r8 = v8422;

    // 0x141f0b02c: sub r10, r12
    r10 = v8414;

    // 0x141f0b02f: sub rdi, r12
    rdi = v8388;

    // 0x141f0b036: mov r11, rax
    r11 = v8288;

    // 0x141f0b039: add r8, r10
    r8 = v8450;

    // 0x141f0b03c: sub rdi, r10
    rdi = v8442;

    // 0x141f0b043: add rdi, r8
    rdi = v8456;

    // 0x141f0b046: mov rax, qword ptr [rbp - 0x160]
    rax = v6369;

    // 0x141f0b054: mov rsi, qword ptr [rbp - 0x150]
    rsi = v6456;

    // 0x141f0b05e: or rsi, qword ptr [rbp - 0x108]
    rsi = v8495;

    // 0x141f0b065: or rsi, qword ptr [rbp - 0x70]
    rsi = v8502;

    // 0x141f0b073: imul r8, rsi
    r8 = v8516;

    // 0x141f0b084: imul r9, qword ptr [rbp - 0x100]
    r9 = v3376;

    // 0x141f0b099: mov r12, qword ptr [rbp - 0x1b0]
    r12 = v3389;

    // 0x141f0b0a0: imul r10, r12
    r10 = t257;

    // 0x141f0b0a4: sub r12, r8
    r12 = v8540;

    // 0x141f0b0a7: mov r13, qword ptr [rbp - 0x38]
    r13 = v6034;

    // 0x141f0b0af: sub r10, r8
    r10 = v8542;

    // 0x141f0b0b2: add r8, r13
    r8 = v8556;

    // 0x141f0b0b5: sub r10, r13
    r10 = v8560;

    // 0x141f0b0b8: sub r12, r13
    r12 = v8546;

    // 0x141f0b0bf: add r8, r10
    r8 = v8592;

    // 0x141f0b0c2: sub r12, r10
    r12 = v8584;

    // 0x141f0b0c5: mov rax, qword ptr [rbp - 0x10]
    rax = v6223;

    // 0x141f0b0c9: or rbx, rax
    rbx = v8612;

    // 0x141f0b0d0: add rbx, r8
    rbx = v8596;

    // 0x141f0b0d3: or rcx, qword ptr [rbp - 0x78]
    rcx = v7448;

    // 0x141f0b0e5: mov r13, qword ptr [rbp - 0x1b8]
    r13 = v3391;

    // 0x141f0b0f0: or rcx, rax
    rcx = v8633;

    // 0x141f0b105: add r10, r12
    r10 = v8646;

    // 0x141f0b128: add r12, rcx
    r12 = v8675;

    // 0x141f0b12b: add r8, rcx
    r8 = v8675;

    // 0x141f0b132: mov r15, r11
    r15 = v8454;

    // 0x141f0b135: add r10, r12
    r10 = v8707;

    // 0x141f0b138: sub r8, r12
    r8 = v8699;

    // 0x141f0b13b: mov r11, qword ptr [rbp - 0x40]
    r11 = v7226;

    // 0x141f0b143: add r8, r10
    r8 = v8713;

    // 0x141f0b150: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3430;

    // 0x141f0b157: mov r12, rsi
    r12 = v8745;

    // 0x141f0b15a: and r12, r10
    r12 = t258;

    // 0x141f0b15d: add r12, r12
    r12 = t259;

    // 0x141f0b160: lea rax, [rsi + r10]
    rax = t260;

    // 0x141f0b164: mov r13, rax
    r13 = v8764;

    // 0x141f0b167: sub rax, r12
    rax = t261;

    // 0x141f0b174: and r13, rcx
    r13 = t262;

    // 0x141f0b177: and rax, rcx
    rax = t263;

    // 0x141f0b17a: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4846;

    // 0x141f0b181: and ecx, 0x152582
    rcx = t264;

    // 0x141f0b18d: seta r12b
    r12 = t265;

    // 0x141f0b191: or r12d, ecx
    r12 = t266;

    // 0x141f0b197: mov r10, qword ptr [rbp - 0x1c0]
    r10 = v2673;

    // 0x141f0b19e: mov r13, qword ptr [rbp - 0x80]
    r13 = v7228;

    // 0x141f0b1a5: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7417;

    // 0x141f0b1b0: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7518;

    // 0x141f0b1bc: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7782;

    // 0x141f0b1c4: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7847;

    // 0x141f0b1cf: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8001;

    // 0x141f0b1da: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7980;

    // 0x141f0b201: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4336;

    // 0x141f0b208: adc ecx, 0
    rcx = t267;

    // 0x141f0b212: mov r14, r10
    r14 = v8835;

    // 0x141f0b215: sub ecx, r12d
    rcx = t268;

    // 0x141f0b218: add ecx, 0x2a92c1
    rcx = t269;

    // 0x141f0b21e: shl rcx, 0x2a
    rcx = t270;

    // 0x141f0b222: or rcx, rax
    rcx = t271;

    // 0x141f0b22f: imul rax, rcx
    rax = t272;

    // 0x141f0b233: mov rdx, rcx
    rdx = v9032;

    // 0x141f0b240: imul rcx, rdx
    rcx = t273;

    // 0x141f0b244: add rcx, qword ptr [rbp - 0xf0]
    rcx = t274;

    // 0x141f0b24b: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7714;

    // 0x141f0b24f: imul rcx, rdx
    rcx = v9053;

    // 0x141f0b253: add rcx, rax
    rcx = t275;

    // 0x141f0b267: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v3417;

    // 0x141f0b272: mov rbx, r11
    rbx = v8729;

    // 0x141f0b279: add rax, rcx
    rax = v9088;

    // 0x141f0b294: sub rsi, rax
    rsi = t276;

    // 0x141f0b2a1: add rcx, rsi
    rcx = t277;

    // 0x141f0b2a4: imul rcx, rdx
    rcx = v9138;

    // 0x141f0b2b5: add rdx, rcx
    rdx = t278;

    // 0x141f0b2c9: mov rdx, qword ptr [rbp - 0x1d0]
    rdx = v3457;

    // 0x141f0b2d0: imul rax, rdx
    rax = t279;

    // 0x141f0b2de: imul rcx, rdx
    rcx = t280;

    // 0x141f0b2e2: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3311;

    // 0x141f0b2e9: sub rdx, rdi
    rdx = t281;

    // 0x141f0b2ec: mov r8, qword ptr [rbp - 0x88]
    r8 = v7261;

    // 0x141f0b2f7: add rdi, r8
    rdi = v9193;

    // 0x141f0b2fa: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v6017;

    // 0x141f0b301: sub rsi, rdi
    rsi = t282;

    // 0x141f0b304: mov r12, qword ptr [rbp - 0x10]
    r12 = v6223;

    // 0x141f0b30c: add r8, rsi
    r8 = v9229;

    // 0x141f0b30f: sub rdx, r8
    rdx = v9195;

    // 0x141f0b312: mov r11, qword ptr [rbp - 0x20]
    r11 = v6487;

    // 0x141f0b31a: sub rax, rdi
    rax = t283;

    // 0x141f0b31d: sub rax, rdx
    rax = v9255;

    // 0x141f0b320: sub rax, rsi
    rax = v9263;

    // 0x141f0b323: sub rcx, rdi
    rcx = t284;

    // 0x141f0b326: sub rcx, rdx
    rcx = v9279;

    // 0x141f0b329: sub rcx, rsi
    rcx = v9287;

    // 0x141f0b32c: add rsi, rdi
    rsi = v9209;

    // 0x141f0b32f: add rsi, rdx
    rsi = v9303;

    // 0x141f0b336: sub rcx, rax
    rcx = v9295;

    // 0x141f0b339: add rsi, rax
    rsi = v9311;

    // 0x141f0b340: add rsi, rcx
    rsi = v9331;

    // 0x141f0b354: mov rcx, qword ptr [rbp - 0x180]
    rcx = v5884;

    // 0x141f0b35e: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6075;

    // 0x141f0b366: add rax, rcx
    rax = v9364;

    // 0x141f0b369: mov rcx, rax
    rcx = v9380;

    // 0x141f0b36f: mov rdx, rcx
    rdx = v9390;

    // 0x141f0b372: mov r8, qword ptr [rbp - 0x118]
    r8 = v3246;

    // 0x141f0b38d: sub rcx, rdi
    rcx = v9390;

    // 0x141f0b3a1: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7107;

    // 0x141f0b3a8: sub rcx, rax
    rcx = t285;

    // 0x141f0b3ab: sub rcx, rdi
    rcx = v9448;

    // 0x141f0b3ae: sub rcx, rdx
    rcx = v9456;

    // 0x141f0b3b1: mov r9, rcx
    r9 = v9464;

    // 0x141f0b3be: add rcx, r9
    rcx = t286;

    // 0x141f0b3c4: add rax, rdi
    rax = v9484;

    // 0x141f0b3c7: add rax, rdx
    rax = v9492;

    // 0x141f0b3db: add rdx, rcx
    rdx = v9510;

    // 0x141f0b40a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6034;

    // 0x141f0b42a: add rcx, rdx
    rcx = v9584;

    // 0x141f0b431: sub rdx, rcx
    rdx = v9580;

    // 0x141f0b43e: add rdi, rdx
    rdi = v9606;

    // 0x141f0b445: sub rdx, rdi
    rdx = v9598;

    // 0x141f0b452: add r8, rdx
    r8 = v9628;

    // 0x141f0b459: sub rdx, r8
    rdx = v9620;

    // 0x141f0b466: add r9, rdx
    r9 = v9650;

    // 0x141f0b46d: sub rdx, r9
    rdx = v9642;

    // 0x141f0b47a: add r10, rdx
    r10 = v9672;

    // 0x141f0b481: add rax, qword ptr [rbp - 0xf8]
    rax = v3079;

    // 0x141f0b488: add rax, rcx
    rax = v9686;

    // 0x141f0b48b: add rax, rdi
    rax = v9694;

    // 0x141f0b48e: add rax, r8
    rax = v9702;

    // 0x141f0b491: add rax, r9
    rax = v9710;

    // 0x141f0b494: add rax, r10
    rax = v9718;

    // 0x141f0b4a7: mov r12, r14
    r12 = v9005;

    // 0x141f0b4b1: pop rbp
    rbp = v2057;

    // 0x14039b264: mov rsp, r12
    rsp = v9752;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8850;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8863;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7716;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8887;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8900;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8316;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8476;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8532;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8625;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8735;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9067;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9100;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9160;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9343;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400558f4: mov rax, rcx
    rax = v9780;

    // 0x1400558f7: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140055901: mov r9, rcx
    r9 = v9780;

    // 0x140055904: imul r9, r8
    r9 = 0x5b8c3fb556333400;

    // 0x140055908: mov r10, r9
    r10 = v9896;

    // 0x14005590f: mov rcx, r9
    rcx = v9896;

    // 0x140055920: xor r10, rax
    r10 = 0x31d37f35acaf3399;

    // 0x140055923: mov bl, byte ptr [rdx + 8]
    rbx = t287;

    // 0x140055926: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14005594a: xor rcx, rdx
    rcx = 0xa2318710628b4844;

    // 0x140055957: imul rax, r10
    rax = 0xdf2c2fc6f830e69;

    // 0x140055962: sub rdx, rax
    rdx = 0xbfcf5f906dacebf7;

    // 0x140055965: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t288;
    *(uint8_t*)0x7fff001fee4e = t289;
    *(uint8_t*)0x7fff001fee4d = t290;
    *(uint8_t*)0x7fff001fee4c = t291;
    *(uint8_t*)0x7fff001fee4b = t292;
    *(uint8_t*)0x7fff001fee4a = t293;
    *(uint8_t*)0x7fff001fee49 = t294;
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
    *(uint8_t*)0x7fff001fee77 = t295;
    *(uint8_t*)0x7fff001fee76 = t296;
    *(uint8_t*)0x7fff001fee75 = t297;
    *(uint8_t*)0x7fff001fee74 = t298;
    *(uint8_t*)0x7fff001fee73 = t299;
    *(uint8_t*)0x7fff001fee72 = t300;
    *(uint8_t*)0x7fff001fee71 = t301;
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
    *(uint8_t*)0x7fff001fee97 = t302;
    *(uint8_t*)0x7fff001fee96 = t303;
    *(uint8_t*)0x7fff001fee95 = t304;
    *(uint8_t*)0x7fff001fee94 = t305;
    *(uint8_t*)0x7fff001fee93 = t306;
    *(uint8_t*)0x7fff001fee92 = t307;
    *(uint8_t*)0x7fff001fee91 = t308;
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
    *(uint8_t*)0x7fff001feecf = t309;
    *(uint8_t*)0x7fff001feece = t310;
    *(uint8_t*)0x7fff001feecd = t311;
    *(uint8_t*)0x7fff001feecc = t312;
    *(uint8_t*)0x7fff001feecb = t313;
    *(uint8_t*)0x7fff001feeca = t314;
    *(uint8_t*)0x7fff001feec9 = t315;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t316;
    *(uint8_t*)0x7fff001fee26 = t317;
    *(uint8_t*)0x7fff001fee25 = t318;
    *(uint8_t*)0x7fff001fee24 = t319;
    *(uint8_t*)0x7fff001fee23 = t320;
    *(uint8_t*)0x7fff001fee22 = t321;
    *(uint8_t*)0x7fff001fee21 = t322;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t323;
    *(uint8_t*)0x7fff001fef2e = t324;
    *(uint8_t*)0x7fff001fef2d = t325;
    *(uint8_t*)0x7fff001fef2c = t326;
    *(uint8_t*)0x7fff001fef2b = t327;
    *(uint8_t*)0x7fff001fef2a = t328;
    *(uint8_t*)0x7fff001fef29 = t329;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t330;
    *(uint8_t*)0x7fff001fef3e = t331;
    *(uint8_t*)0x7fff001fef3d = t332;
    *(uint8_t*)0x7fff001fef3c = t333;
    *(uint8_t*)0x7fff001fef3b = t334;
    *(uint8_t*)0x7fff001fef3a = t335;
    *(uint8_t*)0x7fff001fef39 = t336;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t337;
    *(uint8_t*)0x7fff001fef46 = t338;
    *(uint8_t*)0x7fff001fef45 = t339;
    *(uint8_t*)0x7fff001fef44 = t340;
    *(uint8_t*)0x7fff001fef43 = t341;
    *(uint8_t*)0x7fff001fef42 = t342;
    *(uint8_t*)0x7fff001fef41 = t343;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t344;
    *(uint8_t*)0x7fff001fef66 = t345;
    *(uint8_t*)0x7fff001fef65 = t346;
    *(uint8_t*)0x7fff001fef64 = t347;
    *(uint8_t*)0x7fff001fef63 = t348;
    *(uint8_t*)0x7fff001fef62 = t349;
    *(uint8_t*)0x7fff001fef61 = t350;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t351;
    *(uint8_t*)0x7fff001fef96 = t352;
    *(uint8_t*)0x7fff001fef95 = t353;
    *(uint8_t*)0x7fff001fef94 = t354;
    *(uint8_t*)0x7fff001fef93 = t355;
    *(uint8_t*)0x7fff001fef92 = t356;
    *(uint8_t*)0x7fff001fef91 = t357;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t358;
    *(uint8_t*)0x7fff001fef9e = t359;
    *(uint8_t*)0x7fff001fef9d = t360;
    *(uint8_t*)0x7fff001fef9c = t361;
    *(uint8_t*)0x7fff001fef9b = t362;
    *(uint8_t*)0x7fff001fef9a = t363;
    *(uint8_t*)0x7fff001fef99 = t364;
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
    *(uint8_t*)0x7fff001fefb7 = t365;
    *(uint8_t*)0x7fff001fefb6 = t366;
    *(uint8_t*)0x7fff001fefb5 = t367;
    *(uint8_t*)0x7fff001fefb4 = t368;
    *(uint8_t*)0x7fff001fefb3 = t369;
    *(uint8_t*)0x7fff001fefb2 = t370;
    *(uint8_t*)0x7fff001fefb1 = t371;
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

    // 0x1403c41fd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142139c14: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142139c25: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141f09dfe: push rbp
    *(uint8_t*)0x7fff001fee37 = t344;
    *(uint8_t*)0x7fff001fee36 = t345;
    *(uint8_t*)0x7fff001fee35 = t346;
    *(uint8_t*)0x7fff001fee34 = t347;
    *(uint8_t*)0x7fff001fee33 = t348;
    *(uint8_t*)0x7fff001fee32 = t349;
    *(uint8_t*)0x7fff001fee31 = t350;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141f09e1b: cmp r9, rax
    *(bytes<0>*)<sym> = 0xdb0da573484ea2b5;

    // 0x141f09e1e: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x141f09e2e: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe619526e1f904e7c;

    // 0x141f09e34: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2825;

    // 0x141f09e4c: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe619526e1f904e7b;

    // 0x141f09e55: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2857;

    // 0x141f09e68: cmp r9, rax
    *(bytes<0>*)<sym> = 0xdb0da573484ea2b6;

    // 0x141f09e71: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2889;

    // 0x141f09e7f: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2838;

    // 0x141f09f08: cmp rsi, rdi
    *(bytes<0>*)<sym> = v3050;

    // 0x141f09f13: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v3079;

    // 0x141f09f20: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f09f32: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x6;
    *(uint8_t*)0x7fff001fec8e = 0xbb;
    *(uint8_t*)0x7fff001fec8d = 0x3;
    *(uint8_t*)0x7fff001fec8c = 0x43;
    *(uint8_t*)0x7fff001fec8b = 0xeb;
    *(uint8_t*)0x7fff001fec8a = 0xfc;
    *(uint8_t*)0x7fff001fec89 = 0xf;
    *(uint64_t*)0x7fff001fec88 = v3138;

    // 0x141f09f60: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3185;

    // 0x141f09f96: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xb4;
    *(uint8_t*)0x7fff001fed1e = 0xcb;
    *(uint8_t*)0x7fff001fed1d = 0xfb;
    *(uint8_t*)0x7fff001fed1c = 0x7;
    *(uint8_t*)0x7fff001fed1b = 0xd0;
    *(uint8_t*)0x7fff001fed1a = 0xe7;
    *(uint8_t*)0x7fff001fed19 = 0x29;
    *(uint64_t*)0x7fff001fed18 = v3246;

    // 0x141f09fa2: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t372;
    *(uint8_t*)0x7fff001fed86 = t373;
    *(uint8_t*)0x7fff001fed85 = t374;
    *(uint8_t*)0x7fff001fed84 = t375;
    *(uint8_t*)0x7fff001fed83 = t376;
    *(uint8_t*)0x7fff001fed82 = t377;
    *(uint8_t*)0x7fff001fed81 = t378;
    *(uint64_t*)0x7fff001fed80 = v3259;

    // 0x141f09fae: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t379;
    *(uint8_t*)0x7fff001fedce = t380;
    *(uint8_t*)0x7fff001fedcd = t381;
    *(uint8_t*)0x7fff001fedcc = t382;
    *(uint8_t*)0x7fff001fedcb = t383;
    *(uint8_t*)0x7fff001fedca = t384;
    *(uint8_t*)0x7fff001fedc9 = t385;
    *(uint64_t*)0x7fff001fedc8 = v3272;

    // 0x141f09fb7: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3285;

    // 0x141f09fc0: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t386;
    *(uint8_t*)0x7fff001fecae = t387;
    *(uint8_t*)0x7fff001fecad = t388;
    *(uint8_t*)0x7fff001fecac = t389;
    *(uint8_t*)0x7fff001fecab = t390;
    *(uint8_t*)0x7fff001fecaa = t391;
    *(uint8_t*)0x7fff001feca9 = t392;
    *(uint64_t*)0x7fff001feca8 = v3298;

    // 0x141f09fcf: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t393;
    *(uint8_t*)0x7fff001fed26 = t394;
    *(uint8_t*)0x7fff001fed25 = t395;
    *(uint8_t*)0x7fff001fed24 = t396;
    *(uint8_t*)0x7fff001fed23 = t397;
    *(uint8_t*)0x7fff001fed22 = t398;
    *(uint8_t*)0x7fff001fed21 = t399;
    *(uint64_t*)0x7fff001fed20 = v3311;

    // 0x141f09fde: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3324;

    // 0x141f09fea: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3337;

    // 0x141f09ff9: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3350;

    // 0x141f0a008: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t400;
    *(uint8_t*)0x7fff001fec96 = t401;
    *(uint8_t*)0x7fff001fec95 = t402;
    *(uint8_t*)0x7fff001fec94 = t403;
    *(uint8_t*)0x7fff001fec93 = t404;
    *(uint8_t*)0x7fff001fec92 = t405;
    *(uint8_t*)0x7fff001fec91 = t406;
    *(uint64_t*)0x7fff001fec90 = v3363;

    // 0x141f0a017: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t407;
    *(uint8_t*)0x7fff001fed36 = t408;
    *(uint8_t*)0x7fff001fed35 = t409;
    *(uint8_t*)0x7fff001fed34 = t410;
    *(uint8_t*)0x7fff001fed33 = t411;
    *(uint8_t*)0x7fff001fed32 = t412;
    *(uint8_t*)0x7fff001fed31 = t413;
    *(uint64_t*)0x7fff001fed30 = v3376;

    // 0x141f0a02e: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3391;

    // 0x141f0a03d: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t414;
    *(uint8_t*)0x7fff001fed46 = t415;
    *(uint8_t*)0x7fff001fed45 = t416;
    *(uint8_t*)0x7fff001fed44 = t417;
    *(uint8_t*)0x7fff001fed43 = t418;
    *(uint8_t*)0x7fff001fed42 = t419;
    *(uint8_t*)0x7fff001fed41 = t420;
    *(uint64_t*)0x7fff001fed40 = v3404;

    // 0x141f0a04c: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3417;

    // 0x141f0a05b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t421;
    *(uint8_t*)0x7fff001fed8e = t422;
    *(uint8_t*)0x7fff001fed8d = t423;
    *(uint8_t*)0x7fff001fed8c = t424;
    *(uint8_t*)0x7fff001fed8b = t425;
    *(uint8_t*)0x7fff001fed8a = t426;
    *(uint8_t*)0x7fff001fed89 = t427;
    *(uint64_t*)0x7fff001fed88 = v3430;

    // 0x141f0a062: mov eax, dword ptr [r12 + 0x158]
    *(bytes<0>*)<sym> = t428;

    // 0x141f0a06a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t429;
    *(uint8_t*)0x7fff001fee16 = t430;
    *(uint8_t*)0x7fff001fee15 = t431;
    *(uint8_t*)0x7fff001fee14 = t432;
    *(uint8_t*)0x7fff001fee13 = t362;
    *(uint8_t*)0x7fff001fee12 = t363;
    *(uint8_t*)0x7fff001fee11 = t364;
    *(uint64_t*)0x7fff001fee10 = v3444;

    // 0x141f0a076: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = t433;
    *(uint8_t*)0x7fff001fec66 = t434;
    *(uint8_t*)0x7fff001fec65 = t435;
    *(uint8_t*)0x7fff001fec64 = t436;
    *(uint8_t*)0x7fff001fec63 = t437;
    *(uint8_t*)0x7fff001fec62 = t438;
    *(uint8_t*)0x7fff001fec61 = t439;
    *(uint64_t*)0x7fff001fec60 = v3457;

    // 0x141f0a08f: mov qword ptr [rbp - 0x1b0], r10
    *(uint8_t*)0x7fff001fec87 = t440;
    *(uint8_t*)0x7fff001fec86 = t441;
    *(uint8_t*)0x7fff001fec85 = t442;
    *(uint8_t*)0x7fff001fec84 = t443;
    *(uint8_t*)0x7fff001fec83 = t444;
    *(uint8_t*)0x7fff001fec82 = t445;
    *(uint8_t*)0x7fff001fec81 = t446;
    *(uint64_t*)0x7fff001fec80 = v3389;

    // 0x141f0a0a9: cmp rcx, r11
    *(bytes<0>*)<sym> = v3524;

    // 0x141f0a0ac: adc r10d, esi
    *(bytes<0>*)<sym> = t447;

    // 0x141f0a0b9: shr r11d, 0x15
    *(bytes<0>*)<sym> = t448;

    // 0x141f0a0bd: and r11d, 1
    *(bytes<0>*)<sym> = t449;

    // 0x141f0a0cc: xor esi, r8d
    *(bytes<0>*)<sym> = t450;

    // 0x141f0a0df: mov qword ptr [rbp - 0x1c0], r12
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x7f;
    *(uint8_t*)0x7fff001fec74 = 0xff;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x1f;
    *(uint8_t*)0x7fff001fec71 = 0xee;
    *(uint64_t*)0x7fff001fec70 = v2673;

    // 0x141f0a1f5: movzx ecx, r8b
    *(bytes<0>*)<sym> = t451;
    *(bytes<0>*)<sym> = t452;

    // 0x141f0a1f9: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t453;
    *(uint8_t*)0x7fff001fedee = t454;
    *(uint8_t*)0x7fff001feded = t455;
    *(uint8_t*)0x7fff001fedec = t456;
    *(uint8_t*)0x7fff001fedeb = t457;
    *(uint8_t*)0x7fff001fedea = t458;
    *(uint8_t*)0x7fff001fede9 = t459;
    *(uint64_t*)0x7fff001fede8 = v3965;

    // 0x141f0a226: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t460;
    *(uint8_t*)0x7fff001fedfe = t461;
    *(uint8_t*)0x7fff001fedfd = t462;
    *(uint8_t*)0x7fff001fedfc = t463;
    *(uint8_t*)0x7fff001fedfb = t464;
    *(uint8_t*)0x7fff001fedfa = t465;
    *(uint8_t*)0x7fff001fedf9 = t466;
    *(uint64_t*)0x7fff001fedf8 = v4010;

    // 0x141f0a238: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t467;
    *(uint8_t*)0x7fff001fee0e = t468;
    *(uint8_t*)0x7fff001fee0d = t469;
    *(uint8_t*)0x7fff001fee0c = t470;
    *(uint8_t*)0x7fff001fee0b = t471;
    *(uint8_t*)0x7fff001fee0a = t472;
    *(uint8_t*)0x7fff001fee09 = t473;
    *(uint64_t*)0x7fff001fee08 = v4039;

    // 0x141f0a2a6: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t474;
    *(uint8_t*)0x7fff001fee26 = t475;
    *(uint8_t*)0x7fff001fee25 = t476;
    *(uint8_t*)0x7fff001fee24 = t477;
    *(uint8_t*)0x7fff001fee23 = t478;
    *(uint8_t*)0x7fff001fee22 = t479;
    *(uint8_t*)0x7fff001fee21 = t480;
    *(uint64_t*)0x7fff001fee20 = v4159;

    // 0x141f0a2ad: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t481;
    *(uint8_t*)0x7fff001fed96 = t482;
    *(uint8_t*)0x7fff001fed95 = t483;
    *(uint8_t*)0x7fff001fed94 = t484;
    *(uint8_t*)0x7fff001fed93 = t485;
    *(uint8_t*)0x7fff001fed92 = t486;
    *(uint8_t*)0x7fff001fed91 = t487;
    *(uint64_t*)0x7fff001fed90 = v4178;

    // 0x141f0a2bc: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v4199;

    // 0x141f0a2c7: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4214;

    // 0x141f0a2de: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t488;
    *(uint8_t*)0x7fff001fedde = t489;
    *(uint8_t*)0x7fff001feddd = t490;
    *(uint8_t*)0x7fff001feddc = t491;
    *(uint8_t*)0x7fff001feddb = t492;
    *(uint8_t*)0x7fff001fedda = t493;
    *(uint8_t*)0x7fff001fedd9 = t494;
    *(uint64_t*)0x7fff001fedd8 = v4233;

    // 0x141f0a2f9: mov edx, r11d
    *(bytes<0>*)<sym> = t495;

    // 0x141f0a2fc: and edx, 0x3ca07c
    *(bytes<0>*)<sym> = t496;

    // 0x141f0a308: cmp rsi, rdi
    *(bytes<0>*)<sym> = t497;

    // 0x141f0a30f: or r8d, edx
    *(bytes<0>*)<sym> = t498;

    // 0x141f0a312: cmp rdi, rax
    *(bytes<0>*)<sym> = t499;

    // 0x141f0a315: mov eax, r10d
    *(bytes<0>*)<sym> = t500;

    // 0x141f0a31b: adc eax, 0
    *(bytes<0>*)<sym> = t501;

    // 0x141f0a31e: sub eax, r8d
    *(bytes<0>*)<sym> = t502;

    // 0x141f0a321: add eax, 0x1e503e
    *(bytes<0>*)<sym> = t503;

    // 0x141f0a32d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t504;
    *(uint8_t*)0x7fff001feda6 = t505;
    *(uint8_t*)0x7fff001feda5 = t506;
    *(uint8_t*)0x7fff001feda4 = t507;
    *(uint8_t*)0x7fff001feda3 = t508;
    *(uint8_t*)0x7fff001feda2 = t509;
    *(uint8_t*)0x7fff001feda1 = t510;
    *(uint64_t*)0x7fff001feda0 = v4372;

    // 0x141f0a372: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4448;

    // 0x141f0a37c: mov edi, r11d
    *(bytes<0>*)<sym> = t495;

    // 0x141f0a37f: and edi, 0x317944
    *(bytes<0>*)<sym> = t511;

    // 0x141f0a38b: cmp rsi, r8
    *(bytes<0>*)<sym> = t512;

    // 0x141f0a392: or r10d, edi
    *(bytes<0>*)<sym> = t513;

    // 0x141f0a395: cmp r8, rdx
    *(bytes<0>*)<sym> = t514;

    // 0x141f0a398: mov eax, r15d
    *(bytes<0>*)<sym> = t515;

    // 0x141f0a39b: adc eax, 0
    *(bytes<0>*)<sym> = t516;

    // 0x141f0a39e: sub eax, r10d
    *(bytes<0>*)<sym> = t517;

    // 0x141f0a3a1: add eax, 0x18bca2
    *(bytes<0>*)<sym> = t518;

    // 0x141f0a3ad: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t519;
    *(uint8_t*)0x7fff001fedb6 = t520;
    *(uint8_t*)0x7fff001fedb5 = t521;
    *(uint8_t*)0x7fff001fedb4 = t522;
    *(uint8_t*)0x7fff001fedb3 = t523;
    *(uint8_t*)0x7fff001fedb2 = t524;
    *(uint8_t*)0x7fff001fedb1 = t525;
    *(uint64_t*)0x7fff001fedb0 = v4558;

    // 0x141f0a3f8: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4642;

    // 0x141f0a402: mov edx, r8d
    *(bytes<0>*)<sym> = t526;

    // 0x141f0a405: and edx, 0x9ab8d
    *(bytes<0>*)<sym> = t527;

    // 0x141f0a40f: cmp rdi, r10
    *(bytes<0>*)<sym> = t528;

    // 0x141f0a412: mov eax, r15d
    *(bytes<0>*)<sym> = t515;

    // 0x141f0a415: adc eax, 0
    *(bytes<0>*)<sym> = t529;

    // 0x141f0a41b: cmp rdi, rsi
    *(bytes<0>*)<sym> = t530;

    // 0x141f0a41e: sbb eax, edx
    *(bytes<0>*)<sym> = t531;

    // 0x141f0a420: add eax, 0x24d5c6
    *(bytes<0>*)<sym> = t532;

    // 0x141f0a42c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t533;
    *(uint8_t*)0x7fff001fedc6 = t534;
    *(uint8_t*)0x7fff001fedc5 = t535;
    *(uint8_t*)0x7fff001fedc4 = t536;
    *(uint8_t*)0x7fff001fedc3 = t537;
    *(uint8_t*)0x7fff001fedc2 = t538;
    *(uint8_t*)0x7fff001fedc1 = t539;
    *(uint64_t*)0x7fff001fedc0 = v4739;

    // 0x141f0a46d: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4821;

    // 0x141f0a477: mov edx, r8d
    *(bytes<0>*)<sym> = t526;

    // 0x141f0a47d: and edx, 0x3f2626
    *(bytes<0>*)<sym> = t540;

    // 0x141f0a489: cmp rsi, rdi
    *(bytes<0>*)<sym> = t541;

    // 0x141f0a490: or r8d, edx
    *(bytes<0>*)<sym> = t542;

    // 0x141f0a493: cmp rdi, r10
    *(bytes<0>*)<sym> = t543;

    // 0x141f0a496: mov eax, r15d
    *(bytes<0>*)<sym> = t515;

    // 0x141f0a499: adc eax, 0
    *(bytes<0>*)<sym> = t544;

    // 0x141f0a49c: sub eax, r8d
    *(bytes<0>*)<sym> = t545;

    // 0x141f0a49f: add eax, 0x3f9313
    *(bytes<0>*)<sym> = t546;

    // 0x141f0a4ab: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t547;
    *(uint8_t*)0x7fff001fecf6 = t548;
    *(uint8_t*)0x7fff001fecf5 = t549;
    *(uint8_t*)0x7fff001fecf4 = t550;
    *(uint8_t*)0x7fff001fecf3 = t551;
    *(uint8_t*)0x7fff001fecf2 = t552;
    *(uint8_t*)0x7fff001fecf1 = t553;
    *(uint64_t*)0x7fff001fecf0 = v4933;

    // 0x141f0a4f6: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5013;

    // 0x141f0a500: mov edi, r12d
    *(bytes<0>*)<sym> = t554;

    // 0x141f0a503: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = t555;
    *(uint8_t*)0x7fff001fed56 = t556;
    *(uint8_t*)0x7fff001fed55 = t557;
    *(uint8_t*)0x7fff001fed54 = t558;
    *(uint8_t*)0x7fff001fed53 = t559;
    *(uint8_t*)0x7fff001fed52 = t560;
    *(uint8_t*)0x7fff001fed51 = t561;
    *(uint64_t*)0x7fff001fed50 = v4846;

    // 0x141f0a50a: and edi, 0x137aa4
    *(bytes<0>*)<sym> = t562;

    // 0x141f0a516: cmp rsi, r8
    *(bytes<0>*)<sym> = t563;

    // 0x141f0a51d: or r14d, edi
    *(bytes<0>*)<sym> = t564;

    // 0x141f0a520: cmp r8, rdx
    *(bytes<0>*)<sym> = t565;

    // 0x141f0a523: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t566;
    *(uint8_t*)0x7fff001fed4e = t567;
    *(uint8_t*)0x7fff001fed4d = t568;
    *(uint8_t*)0x7fff001fed4c = t569;
    *(uint8_t*)0x7fff001fed4b = t570;
    *(uint8_t*)0x7fff001fed4a = t571;
    *(uint8_t*)0x7fff001fed49 = t572;
    *(uint64_t*)0x7fff001fed48 = v4336;

    // 0x141f0a52a: mov edx, r15d
    *(bytes<0>*)<sym> = t515;

    // 0x141f0a52d: adc edx, 0
    *(bytes<0>*)<sym> = t573;

    // 0x141f0a530: sub edx, r14d
    *(bytes<0>*)<sym> = t574;

    // 0x141f0a533: add edx, 0x9bd52
    *(bytes<0>*)<sym> = t575;

    // 0x141f0a540: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t576;
    *(uint8_t*)0x7fff001fecfe = t577;
    *(uint8_t*)0x7fff001fecfd = t578;
    *(uint8_t*)0x7fff001fecfc = t579;
    *(uint8_t*)0x7fff001fecfb = t580;
    *(uint8_t*)0x7fff001fecfa = t581;
    *(uint8_t*)0x7fff001fecf9 = t582;
    *(uint64_t*)0x7fff001fecf8 = v5145;

    // 0x141f0a58e: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5229;

    // 0x141f0a598: mov ecx, r12d
    *(bytes<0>*)<sym> = t554;

    // 0x141f0a59b: and ecx, 0x1f0b69
    *(bytes<0>*)<sym> = t583;

    // 0x141f0a5a1: cmp rsi, r10
    *(bytes<0>*)<sym> = t584;

    // 0x141f0a5a4: adc r15d, 0
    *(bytes<0>*)<sym> = t585;

    // 0x141f0a5ab: cmp rsi, rdx
    *(bytes<0>*)<sym> = t586;

    // 0x141f0a5ae: sbb r15d, ecx
    *(bytes<0>*)<sym> = t587;

    // 0x141f0a5b1: add r15d, 0x2f85b4
    *(bytes<0>*)<sym> = t588;

    // 0x141f0a5bf: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = t589;
    *(uint8_t*)0x7fff001fed5e = t590;
    *(uint8_t*)0x7fff001fed5d = t591;
    *(uint8_t*)0x7fff001fed5c = t592;
    *(uint8_t*)0x7fff001fed5b = t593;
    *(uint8_t*)0x7fff001fed5a = t594;
    *(uint8_t*)0x7fff001fed59 = t595;
    *(uint64_t*)0x7fff001fed58 = v5319;

    // 0x141f0a65d: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x20;
    *(uint8_t*)0x7fff001fecbe = 0x21;
    *(uint8_t*)0x7fff001fecbd = 0xb7;
    *(uint8_t*)0x7fff001fecbc = 0xe0;
    *(uint8_t*)0x7fff001fecbb = 0xf;
    *(uint8_t*)0x7fff001fecba = 0xab;
    *(uint8_t*)0x7fff001fecb9 = 0x3f;
    *(uint64_t*)0x7fff001fecb8 = v5494;

    // 0x141f0a6d3: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x40;
    *(uint8_t*)0x7fff001fecc2 = 0x5;
    *(uint8_t*)0x7fff001fecc1 = 0x58;
    *(uint64_t*)0x7fff001fecc0 = v5623;

    // 0x141f0a7ba: mov qword ptr [rbp - 0x180], r14
    *(uint8_t*)0x7fff001fecb7 = 0x89;
    *(uint8_t*)0x7fff001fecb6 = 0x84;
    *(uint8_t*)0x7fff001fecb5 = 0x2e;
    *(uint8_t*)0x7fff001fecb4 = 0xb5;
    *(uint8_t*)0x7fff001fecb3 = 0x2e;
    *(uint8_t*)0x7fff001fecb2 = 0x1;
    *(uint8_t*)0x7fff001fecb1 = 0x85;
    *(uint64_t*)0x7fff001fecb0 = v5884;

    // 0x141f0a810: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x56c4d6a5e316fd76;

    // 0x141f0a81f: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6000;

    // 0x141f0a835: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6017;

    // 0x141f0a846: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6034;

    // 0x141f0a864: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6075;

    // 0x141f0a8e1: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6223;

    // 0x141f0a901: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v6265;

    // 0x141f0a93f: mov qword ptr [r9 + r14], rcx
    *(uint8_t*)0x7fff001fed7f = t596;
    *(uint8_t*)0x7fff001fed7e = t597;
    *(uint8_t*)0x7fff001fed7d = t598;
    *(uint8_t*)0x7fff001fed7c = t599;
    *(uint8_t*)0x7fff001fed7b = t362;
    *(uint8_t*)0x7fff001fed7a = t363;
    *(uint8_t*)0x7fff001fed79 = t364;
    *(uint64_t*)0x7fff001fed78 = v6318;

    // 0x141f0a95f: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v6369;

    // 0x141f0a9a8: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6456;

    // 0x141f0a9c3: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6487;

    // 0x141f0a9f3: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x89;
    *(uint8_t*)0x7fff001fed9e = 0x8b;
    *(uint8_t*)0x7fff001fed9d = 0x99;
    *(uint8_t*)0x7fff001fed9c = 0xec;
    *(uint8_t*)0x7fff001fed9b = 0xa3;
    *(uint8_t*)0x7fff001fed9a = 0xff;
    *(uint8_t*)0x7fff001fed99 = 0x91;
    *(uint64_t*)0x7fff001fed98 = v6556;

    // 0x141f0aa00: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6240;

    // 0x141f0aa82: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x85;
    *(uint8_t*)0x7fff001fed6e = 0xde;
    *(uint8_t*)0x7fff001fed6d = 0x75;
    *(uint8_t*)0x7fff001fed6c = 0x15;
    *(uint8_t*)0x7fff001fed6b = 0x54;
    *(uint8_t*)0x7fff001fed6a = 0xe7;
    *(uint8_t*)0x7fff001fed69 = 0x24;
    *(uint64_t*)0x7fff001fed68 = v5531;

    // 0x141f0aa8f: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0xe;

    // 0x141f0aab0: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6778;

    // 0x141f0aac5: cmp rax, rcx
    *(bytes<0>*)<sym> = t600;

    // 0x141f0aac8: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t601;
    *(uint8_t*)0x7fff001fee2f = t601;

    // 0x141f0ab03: mov qword ptr [rcx + r15], r10
    *(uint8_t*)0x7fff001fed7f = t602;
    *(uint8_t*)0x7fff001fed7e = t603;
    *(uint8_t*)0x7fff001fed7d = t604;
    *(uint8_t*)0x7fff001fed7c = t605;
    *(uint8_t*)0x7fff001fed7b = t606;
    *(uint8_t*)0x7fff001fed7a = t607;
    *(uint8_t*)0x7fff001fed79 = t608;
    *(uint64_t*)0x7fff001fed78 = v6860;

    // 0x141f0ab12: mov qword ptr [rcx + r15], r10
    *(uint8_t*)0x7fff001fed7f = t609;
    *(uint8_t*)0x7fff001fed7e = t610;
    *(uint8_t*)0x7fff001fed7d = t611;
    *(uint8_t*)0x7fff001fed7c = t612;
    *(uint8_t*)0x7fff001fed7b = t613;
    *(uint8_t*)0x7fff001fed7a = t614;
    *(uint8_t*)0x7fff001fed79 = t615;
    *(uint64_t*)0x7fff001fed78 = v6875;

    // 0x141f0ab2a: cmp r14, rax
    *(bytes<0>*)<sym> = t616;

    // 0x141f0ab30: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t617;
    *(uint8_t*)0x7fff001fee2e = t617;

    // 0x141f0ab63: mov qword ptr [r10 + rcx], r15
    *(uint8_t*)0x7fff001fed7f = t618;
    *(uint8_t*)0x7fff001fed7e = t619;
    *(uint8_t*)0x7fff001fed7d = t620;
    *(uint8_t*)0x7fff001fed7c = t621;
    *(uint8_t*)0x7fff001fed7b = t622;
    *(uint8_t*)0x7fff001fed7a = t623;
    *(uint8_t*)0x7fff001fed79 = t624;
    *(uint64_t*)0x7fff001fed78 = v6966;

    // 0x141f0ab75: mov qword ptr [r10 + rcx], r15
    *(uint8_t*)0x7fff001fed7f = t625;
    *(uint8_t*)0x7fff001fed7e = t626;
    *(uint8_t*)0x7fff001fed7d = t627;
    *(uint8_t*)0x7fff001fed7c = t628;
    *(uint8_t*)0x7fff001fed7b = t629;
    *(uint8_t*)0x7fff001fed7a = t630;
    *(uint8_t*)0x7fff001fed79 = t631;
    *(uint64_t*)0x7fff001fed78 = v6981;

    // 0x141f0ab90: cmp r13, rax
    *(bytes<0>*)<sym> = t632;

    // 0x141f0abca: mov qword ptr [rcx + r10], r12
    *(uint8_t*)0x7fff001fed7f = t633;
    *(uint8_t*)0x7fff001fed7e = t634;
    *(uint8_t*)0x7fff001fed7d = t635;
    *(uint8_t*)0x7fff001fed7c = t636;
    *(uint8_t*)0x7fff001fed7b = t637;
    *(uint8_t*)0x7fff001fed7a = t638;
    *(uint8_t*)0x7fff001fed79 = t639;
    *(uint64_t*)0x7fff001fed78 = v7068;

    // 0x141f0abdc: mov qword ptr [r12 + r10], rcx
    *(uint8_t*)0x7fff001fed7f = t640;
    *(uint8_t*)0x7fff001fed7e = t641;
    *(uint8_t*)0x7fff001fed7d = t642;
    *(uint8_t*)0x7fff001fed7c = t643;
    *(uint8_t*)0x7fff001fed7b = t644;
    *(uint8_t*)0x7fff001fed7a = t645;
    *(uint8_t*)0x7fff001fed79 = t646;
    *(uint64_t*)0x7fff001fed78 = v7081;

    // 0x141f0abea: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t647;
    *(uint8_t*)0x7fff001feda6 = t648;
    *(uint8_t*)0x7fff001feda5 = t649;
    *(uint8_t*)0x7fff001feda4 = t650;
    *(uint8_t*)0x7fff001feda3 = t651;
    *(uint8_t*)0x7fff001feda2 = t652;
    *(uint8_t*)0x7fff001feda1 = t653;
    *(uint64_t*)0x7fff001feda0 = v7107;

    // 0x141f0ac32: movzx eax, bl
    *(bytes<0>*)<sym> = t654;
    *(bytes<0>*)<sym> = t655;

    // 0x141f0ac42: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x38;
    *(uint8_t*)0x7fff001fedb6 = 0xd7;
    *(uint8_t*)0x7fff001fedb5 = 0xda;
    *(uint8_t*)0x7fff001fedb4 = 0x30;
    *(uint8_t*)0x7fff001fedb3 = 0x3d;
    *(uint8_t*)0x7fff001fedb2 = 0x87;
    *(uint8_t*)0x7fff001fedb1 = 0xb3;
    *(uint64_t*)0x7fff001fedb0 = v7228;

    // 0x141f0ac5c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7261;

    // 0x141f0aca1: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7226;

    // 0x141f0acaf: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7380;

    // 0x141f0acc4: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v7417;

    // 0x141f0ace0: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7448;

    // 0x141f0acea: movzx eax, al
    *(bytes<0>*)<sym> = t656;
    *(bytes<0>*)<sym> = t657;

    // 0x141f0ad04: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t658;
    *(uint8_t*)0x7fff001fedce = t659;
    *(uint8_t*)0x7fff001fedcd = t660;
    *(uint8_t*)0x7fff001fedcc = t661;
    *(uint8_t*)0x7fff001fedcb = t662;
    *(uint8_t*)0x7fff001fedca = t663;
    *(uint8_t*)0x7fff001fedc9 = t664;
    *(uint64_t*)0x7fff001fedc8 = v7518;

    // 0x141f0ad46: and eax, 0x2ba37f
    *(bytes<0>*)<sym> = t665;

    // 0x141f0ad4b: cmp rdi, qword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t666;

    // 0x141f0ad56: adc r8d, 0
    *(bytes<0>*)<sym> = t667;

    // 0x141f0ad5d: cmp rdi, rdx
    *(bytes<0>*)<sym> = t668;

    // 0x141f0ad60: sbb r8d, eax
    *(bytes<0>*)<sym> = t669;

    // 0x141f0ad63: add r8d, 0x35d1bf
    *(bytes<0>*)<sym> = t670;

    // 0x141f0adea: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7714;

    // 0x141f0adf1: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t671;
    *(uint8_t*)0x7fff001fedde = t672;
    *(uint8_t*)0x7fff001feddd = t673;
    *(uint8_t*)0x7fff001feddc = t674;
    *(uint8_t*)0x7fff001feddb = t675;
    *(uint8_t*)0x7fff001fedda = t676;
    *(uint8_t*)0x7fff001fedd9 = t677;
    *(uint64_t*)0x7fff001fedd8 = v7782;

    // 0x141f0ae3d: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t678;
    *(uint8_t*)0x7fff001fee06 = t679;
    *(uint8_t*)0x7fff001fee05 = t680;
    *(uint8_t*)0x7fff001fee04 = t681;
    *(uint8_t*)0x7fff001fee03 = t682;
    *(uint8_t*)0x7fff001fee02 = t683;
    *(uint8_t*)0x7fff001fee01 = t684;
    *(uint64_t*)0x7fff001fee00 = v7847;

    // 0x141f0ae86: movzx r10d, r15b
    *(bytes<0>*)<sym> = t685;
    *(bytes<0>*)<sym> = t686;

    // 0x141f0aeac: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7980;

    // 0x141f0aebd: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8001;

    // 0x141f0aed9: mov qword ptr [rdx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x5;
    *(uint8_t*)0x7fff001ff009 = 0x58;
    *(uint64_t*)0x7fff001ff008 = v8024;

    // 0x141f0af46: or r13d, r9d
    *(bytes<0>*)<sym> = t687;

    // 0x141f0af49: cmp r10, rax
    *(bytes<0>*)<sym> = t688;

    // 0x141f0af4c: adc r11d, r9d
    *(bytes<0>*)<sym> = t689;

    // 0x141f0af52: cmp r10, rdx
    *(bytes<0>*)<sym> = v8103;

    // 0x141f0af55: sbb r11d, r13d
    *(bytes<0>*)<sym> = t690;

    // 0x141f0b181: and ecx, 0x152582
    *(bytes<0>*)<sym> = t691;

    // 0x141f0b18a: cmp rax, r13
    *(bytes<0>*)<sym> = t692;

    // 0x141f0b191: or r12d, ecx
    *(bytes<0>*)<sym> = t693;

    // 0x141f0b194: cmp r13, r10
    *(bytes<0>*)<sym> = t694;

    // 0x141f0b1a2: mov qword ptr [r10], r13
    *(uint8_t*)0x7fff001fee47 = 0x38;
    *(uint8_t*)0x7fff001fee46 = 0xd7;
    *(uint8_t*)0x7fff001fee45 = 0xda;
    *(uint8_t*)0x7fff001fee44 = 0x30;
    *(uint8_t*)0x7fff001fee43 = 0x3d;
    *(uint8_t*)0x7fff001fee42 = 0x87;
    *(uint8_t*)0x7fff001fee41 = 0xb3;
    *(uint64_t*)0x7fff001fee40 = v8837;

    // 0x141f0b1ac: mov qword ptr [r10 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x60;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x4;
    *(uint64_t*)0x7fff001fee48 = v8850;

    // 0x141f0b1b4: mov qword ptr [r10 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t695;
    *(uint8_t*)0x7fff001fee76 = t696;
    *(uint8_t*)0x7fff001fee75 = t697;
    *(uint8_t*)0x7fff001fee74 = t698;
    *(uint8_t*)0x7fff001fee73 = t699;
    *(uint8_t*)0x7fff001fee72 = t700;
    *(uint8_t*)0x7fff001fee71 = t701;
    *(uint64_t*)0x7fff001fee70 = v8863;

    // 0x141f0b1b8: mov qword ptr [r10 + 0x48], r14
    *(uint8_t*)0x7fff001fee8f = t702;
    *(uint8_t*)0x7fff001fee8e = t703;
    *(uint8_t*)0x7fff001fee8d = t704;
    *(uint8_t*)0x7fff001fee8c = t705;
    *(uint8_t*)0x7fff001fee8b = t706;
    *(uint8_t*)0x7fff001fee8a = t707;
    *(uint8_t*)0x7fff001fee89 = t708;
    *(uint64_t*)0x7fff001fee88 = v7716;

    // 0x141f0b1c0: mov qword ptr [r10 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t709;
    *(uint8_t*)0x7fff001fee96 = t710;
    *(uint8_t*)0x7fff001fee95 = t711;
    *(uint8_t*)0x7fff001fee94 = t712;
    *(uint8_t*)0x7fff001fee93 = t713;
    *(uint8_t*)0x7fff001fee92 = t714;
    *(uint8_t*)0x7fff001fee91 = t715;
    *(uint64_t*)0x7fff001fee90 = v8887;

    // 0x141f0b1c8: mov qword ptr [r10 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t716;
    *(uint8_t*)0x7fff001feece = t717;
    *(uint8_t*)0x7fff001feecd = t718;
    *(uint8_t*)0x7fff001feecc = t719;
    *(uint8_t*)0x7fff001feecb = t720;
    *(uint8_t*)0x7fff001feeca = t721;
    *(uint8_t*)0x7fff001feec9 = t722;
    *(uint64_t*)0x7fff001feec8 = v8900;

    // 0x141f0b1d3: mov qword ptr [r10 + 0xe0], rcx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v8913;

    // 0x141f0b1de: mov qword ptr [r10 + 0xd8], rcx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v8926;

    // 0x141f0b1e5: mov qword ptr [r10 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t723;
    *(uint8_t*)0x7fff001fef2e = t724;
    *(uint8_t*)0x7fff001fef2d = t725;
    *(uint8_t*)0x7fff001fef2c = t726;
    *(uint8_t*)0x7fff001fef2b = t727;
    *(uint8_t*)0x7fff001fef2a = t728;
    *(uint8_t*)0x7fff001fef29 = t729;
    *(uint64_t*)0x7fff001fef28 = v8316;

    // 0x141f0b1ec: mov qword ptr [r10 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8476;

    // 0x141f0b1f3: mov qword ptr [r10 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t730;
    *(uint8_t*)0x7fff001fef3e = t731;
    *(uint8_t*)0x7fff001fef3d = t732;
    *(uint8_t*)0x7fff001fef3c = t733;
    *(uint8_t*)0x7fff001fef3b = t734;
    *(uint8_t*)0x7fff001fef3a = t735;
    *(uint8_t*)0x7fff001fef39 = t736;
    *(uint64_t*)0x7fff001fef38 = v8532;

    // 0x141f0b1fa: mov qword ptr [r10 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v8625;

    // 0x141f0b208: adc ecx, 0
    *(bytes<0>*)<sym> = t737;

    // 0x141f0b20b: mov qword ptr [r10 + 0x108], r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8735;

    // 0x141f0b215: sub ecx, r12d
    *(bytes<0>*)<sym> = t738;

    // 0x141f0b218: add ecx, 0x2a92c1
    *(bytes<0>*)<sym> = t739;

    // 0x141f0b256: mov qword ptr [r10 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t740;
    *(uint8_t*)0x7fff001fef66 = t741;
    *(uint8_t*)0x7fff001fef65 = t742;
    *(uint8_t*)0x7fff001fef64 = t743;
    *(uint8_t*)0x7fff001fef63 = t744;
    *(uint8_t*)0x7fff001fef62 = t745;
    *(uint8_t*)0x7fff001fef61 = t746;
    *(uint64_t*)0x7fff001fef60 = v9067;

    // 0x141f0b27c: mov qword ptr [r10 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9100;

    // 0x141f0b2b8: mov qword ptr [r10 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t747;
    *(uint8_t*)0x7fff001fef96 = t748;
    *(uint8_t*)0x7fff001fef95 = t749;
    *(uint8_t*)0x7fff001fef94 = t750;
    *(uint8_t*)0x7fff001fef93 = t751;
    *(uint8_t*)0x7fff001fef92 = t752;
    *(uint8_t*)0x7fff001fef91 = t753;
    *(uint64_t*)0x7fff001fef90 = v9160;

    // 0x141f0b343: mov qword ptr [r10 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t754;
    *(uint8_t*)0x7fff001fefb6 = t755;
    *(uint8_t*)0x7fff001fefb5 = t756;
    *(uint8_t*)0x7fff001fefb4 = t757;
    *(uint8_t*)0x7fff001fefb3 = t758;
    *(uint8_t*)0x7fff001fefb2 = t759;
    *(uint8_t*)0x7fff001fefb1 = t760;
    *(uint64_t*)0x7fff001fefb0 = v9343;

    // 0x141f0b3de: mov qword ptr [r10 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x98;
    *(uint8_t*)0x7fff001fefde = 0xaa;
    *(uint8_t*)0x7fff001fefdd = 0x50;
    *(uint8_t*)0x7fff001fefdc = 0x40;
    *(uint8_t*)0x7fff001fefdb = 0x6d;
    *(uint8_t*)0x7fff001fefda = 0x4a;
    *(uint8_t*)0x7fff001fefd9 = 0x60;
    *(uint64_t*)0x7fff001fefd8 = v9522;

    // 0x141f0b3f9: mov qword ptr [r10 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x94;
    *(uint8_t*)0x7fff001fefe6 = 0x59;
    *(uint8_t*)0x7fff001fefe5 = 0x1;
    *(uint8_t*)0x7fff001fefe4 = 0xc;
    *(uint8_t*)0x7fff001fefe3 = 0x5;
    *(uint8_t*)0x7fff001fefe2 = 0x40;
    *(uint8_t*)0x7fff001fefe1 = 0xf8;
    *(uint64_t*)0x7fff001fefe0 = v9551;

    // 0x14039b267: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xb2;
    *(uint64_t*)0x7fff001fee38 = 0x14039b26c;

    // 0x14039b274: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xb2;
    *(uint64_t*)0x7fff001feff8 = 0x14039b278;

    // 0x1400558ee: push rsi
    *(uint8_t*)0x7fff001feff7 = t761;
    *(uint8_t*)0x7fff001feff6 = t762;
    *(uint8_t*)0x7fff001feff5 = t763;
    *(uint8_t*)0x7fff001feff4 = t764;
    *(uint8_t*)0x7fff001feff3 = t765;
    *(uint8_t*)0x7fff001feff2 = t766;
    *(uint8_t*)0x7fff001feff1 = t767;
    *(uint64_t*)0x7fff001feff0 = v9800;

    // 0x1400558ef: push rbx
    *(uint8_t*)0x7fff001fefef = t768;
    *(uint8_t*)0x7fff001fefee = t769;
    *(uint8_t*)0x7fff001fefed = t770;
    *(uint8_t*)0x7fff001fefec = t771;
    *(uint8_t*)0x7fff001fefeb = t772;
    *(uint8_t*)0x7fff001fefea = t773;
    *(uint8_t*)0x7fff001fefe9 = t774;
    *(uint64_t*)0x7fff001fefe8 = v9830;

    // 0x140055965: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x5;
    *(uint8_t*)0x7fff001fefb9 = 0x59;
    *(uint64_t*)0x7fff001fefb8 = 0x140055967;

    // 0xbfcf5f906dad0025: add byte ptr [rax], al
    *(uint8_t*)0xdf2c2fc6f830e69 = 0xd8;
```
