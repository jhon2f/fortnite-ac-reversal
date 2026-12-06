# Devirtualized pseudocode — chain driver_14049a62a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049a62a` |
| seed | `0x286f33df0998ea4d` |
| insns_emulated | `4000` |
| expected_insns | `1331` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x145e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1227 |
| raw mem_writes | 6729 |
| stmts after lifting | 7956 |
| constant-only writes before fold | 6760 |
| constant-only writes after fold  | 6760 |
| byte-stores coalesced | 144 |
| stmts killed by DCE | 6083 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1460
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2809)
    t2 = zext<?>(v2812)
    t3 = zext<?>(v2820)
    t4 = zext<?>(v2823)
    t5 = (v2831 >> 0x1f)
    t6 = zext<?>(v2840)
    t7 = zext<?>(v2843)
    t8 = zext<?>(v2859)
    t9 = zext<?>(v2870)
   t10 = (v2860 << 0x1f)
   t11 = (v2824 | v2878)
   t12 = (v2892 >> 0x3e)
   t13 = concat(extract<63:8>(v2894), (extract<7:0>(v2894) + zext<?>(v2903)))
   t14 = zext<?>(v2918)
   t15 = (v2919 << 0x3e)
   t16 = (v2885 & v2928)
   t17 = (v2930 | v2921)
   t18 = (v3058 - v2937)
   t19 = (v3534 - v2805)
   t20 = (v3696 >> 0x6)
   t21 = zext<?>(v3732)
   t22 = zext<?>(v3735)
   t23 = zext<?>(v3754)
   t24 = zext<?>(v3757)
   t25 = zext<?>(v3765)
   t26 = zext<?>(v3774)
   t27 = zext<?>(v3783)
   t28 = zext<?>(v3791)
   t29 = zext<?>(v3800)
   t30 = zext<?>(v3803)
   t31 = zext<?>(v3812)
   t32 = (v3820 >> 0x1b)
   t33 = zext<?>(v3829)
   t34 = zext<?>(v3843)
   t35 = (v3858 >> 0x1a)
   t36 = zext<?>(v3878)
   t37 = zext<?>(v3881)
   t38 = concat(0x0, (((~(v3898) & ~(v3902)) == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3914)
   t40 = zext<?>(v3917)
   t41 = zext<?>(v3928)
   t42 = zext<?>(v3937)
   t43 = (v3938 << 0x1b)
   t44 = (v3813 | v3948)
   t45 = zext<?>(v3962)
   t46 = (v3730 >> 0x36)
   t47 = (v3970 >> 0x35)
   t48 = zext<?>(v4008)
   t49 = zext<?>(v4011)
   t50 = zext<?>(v4019)
   t51 = concat(0x0, (((~(v4047) & ~(v4051)) == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v4055)
   t53 = zext<?>(v4063)
   t54 = concat(0x0, ((v4084 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v4088)
   t56 = zext<?>(v4096)
   t57 = zext<?>(v4104)
   t58 = zext<?>(v4120)
   t59 = concat(extract<63:16>(v4121), (extract<15:0>(v3983) + zext<?>(v4114)))
   t60 = zext<?>(v4133)
   t61 = zext<?>(v4142)
   t62 = (v4143 << 0x36)
   t63 = (v3955 & v4158)
   t64 = (v4160 | v4151)
   t65 = (v4167 - v3698)
   t66 = zext<?>(v4758)
   t67 = zext<?>(v4761)
   t68 = zext<?>(v4769)
   t69 = zext<?>(v4778)
   t70 = zext<?>(v4783)
   t71 = zext<?>(v4791)
   t72 = zext<?>(v4800)
   t73 = zext<?>(v4809)
   t74 = zext<?>(v4818)
   t75 = zext<?>(v4830)
   t76 = zext<?>(v4833)
   t77 = concat(0x0, (((~(v4850) & ~(v4854)) == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v4868)
   t79 = zext<?>(v4871)
   t80 = zext<?>(v4882)
   t81 = zext<?>(v4891)
   t82 = (v4892 << 0x1b)
   t83 = (v4819 | v4902)
   t84 = zext<?>(v4916)
   t85 = zext<?>(v4926)
   t86 = zext<?>(v4934)
   t87 = zext<?>(v4942)
   t88 = zext<?>(v4951)
   t89 = concat(0x0, ((v4972 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v4976)
   t91 = concat(0x0, (((~(v4993) & ~(v4997)) == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v5016)
   t93 = zext<?>(v5024)
   t94 = zext<?>(v5055)
   t95 = concat(extract<63:16>(v5056), (extract<15:0>(v5042) + zext<?>(v5036)))
   t96 = zext<?>(v5066)
   t97 = zext<?>(v5075)
   t98 = (v5076 << 0x36)
   t99 = (v4909 & v5091)
  t100 = (v5093 | v5084)
  t101 = (v5100 - v4732)
  t102 = zext<?>(v5336)
  t103 = zext<?>(v5339)
  t104 = zext<?>(v5347)
  t105 = zext<?>(v5356)
  t106 = zext<?>(v5361)
  t107 = zext<?>(v5369)
  t108 = zext<?>(v5378)
  t109 = zext<?>(v5387)
  t110 = zext<?>(v5396)
  t111 = zext<?>(v5406)
  t112 = zext<?>(v5409)
  t113 = concat(0x0, (((~(v5426) & ~(v5430)) == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v5442)
  t115 = zext<?>(v5445)
  t116 = zext<?>(v5456)
  t117 = zext<?>(v5465)
  t118 = (v5466 << 0x1b)
  t119 = (v5397 | v5476)
  t120 = zext<?>(v5490)
  t121 = zext<?>(v5500)
  t122 = zext<?>(v5508)
  t123 = concat(0x0, (((~(v5525) & ~(v5529)) == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v5540)
  t125 = concat(0x0, ((v5547 == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v5551)
  t127 = zext<?>(v5559)
  t128 = zext<?>(v5567)
  t129 = zext<?>(v5584)
  t130 = concat(extract<63:16>(v5585), (extract<15:0>(v5042) + zext<?>(v5578)))
  t131 = zext<?>(v5595)
  t132 = (v5483 & v5604)
  t133 = (v5606 - v4294)
  t134 = (v5621 + v5613)
  t135 = zext<?>(v5631)
  t136 = (v5632 << 0x36)
  t137 = (v5623 + v5640)
  t138 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
  t139 = (v5909 - v5844)
  t140 = (v5925 + v5917)
  t141 = zext<?>(v5939)
  t142 = zext<?>(v5942)
  t143 = zext<?>(v5950)
  t144 = zext<?>(v5959)
  t145 = zext<?>(v5968)
  t146 = zext<?>(v5977)
  t147 = zext<?>(v5980)
  t148 = zext<?>(v5995)
  t149 = zext<?>(v6003)
  t150 = zext<?>(v6013)
  t151 = concat(0x0, (((~(v6030) & ~(v6034)) == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v6048)
  t153 = zext<?>(v6061)
  t154 = zext<?>(v6070)
  t155 = (v6071 << 0x1b)
  t156 = (v6004 | v6081)
  t157 = zext<?>(v6095)
  t158 = zext<?>(v6103)
  t159 = zext<?>(v6113)
  t160 = concat(0x0, (((~(v6130) & ~(v6134)) == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v6145)
  t162 = concat(0x0, ((v6151 == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v6155)
  t164 = zext<?>(v6163)
  t165 = zext<?>(v6171)
  t166 = concat(extract<63:16>(v6187), (extract<15:0>(v6187) + zext<?>(v6181)))
  t167 = zext<?>(v6197)
  t168 = (v6206 & v6208)
  t169 = zext<?>(v6217)
  t170 = (v6218 << 0x36)
  t171 = (v6210 | v6226)
  t172 = (v6233 - v5844)
  t173 = (v6719 ^ v6717)
  t174 = (v6721 * v6717)
  t175 = (v6732 >> 0x3c)
  t176 = (v6741 >> 0x20)
  t177 = (v6743 >> (zext<64>(extract<7:0>(v6734)) & 0x3f))
  t178 = (v6750 ^ v6728)
  t179 = (v6788 * v6717)
  t180 = (v6801 ^ v6799)
  t181 = (v6803 * v6799)
  t182 = (v6814 >> 0x3c)
  t183 = (v6823 >> 0x20)
  t184 = (v6825 >> (zext<64>(extract<7:0>(v6816)) & 0x3f))
  t185 = (v6832 ^ v6810)
  t186 = (v6839 * v6799)
  t187 = (v6795 ^ v6846)
  t188 = (v6859 ^ v6857)
  t189 = (v6861 * v6857)
  t190 = (v6872 >> 0x3c)
  t191 = (v6881 >> 0x20)
  t192 = (v6883 >> (zext<64>(extract<7:0>(v6874)) & 0x3f))
  t193 = (v6897 ^ v6850)
  t194 = (v6890 ^ v6868)
  t195 = (v6906 * v6857)
  t196 = (v6913 ^ v6846)
  t197 = (v6924 ^ v6917)
  t198 = (v6926 | v6899)
  t199 = concat(0x0, ((v6991 == 1) ? 0x1 : 0x0))
  t200 = (v7008 ^ v6995)
  t201 = (v7010 * v6995)
  t202 = (v7021 >> 0x3c)
  t203 = (v7030 >> 0x20)
  t204 = (v7032 >> (zext<64>(extract<7:0>(v7023)) & 0x3f))
  t205 = (v7039 ^ v7017)
  t206 = (v7046 * v6995)
  t207 = (v7053 ^ v6846)
  t208 = concat(0x0, ((v7086 == 1) ? 0x1 : 0x0))
  t209 = (v6251 ^ v7090)
  t210 = (v7092 * v7090)
  t211 = (v7103 >> 0x3c)
  t212 = (v7112 >> 0x20)
  t213 = (v7114 >> (zext<64>(extract<7:0>(v7105)) & 0x3f))
  t214 = (v7121 ^ v7099)
  t215 = (v7148 * v7090)
  t216 = (v7155 ^ v6846)
  t217 = (v7182 + v7174)
  t218 = (v8173 - v8175)
  t219 = (v8177 + v8166)
  t220 = (v8193 - v8175)
  t221 = (v8217 + v8209)
  t222 = (v8346 & v3305)
  t223 = (v8379 - v8354)
  t224 = (v8432 + v8354)
  t225 = (v8798 * v8800)
  t226 = (v8800 - v8806)
  t227 = (v8802 - v8806)
  t228 = (v8806 + v8834)
  t229 = (v8838 - v8834)
  t230 = (v8808 - v8834)
  t231 = (v8914 * v8916)
  t232 = (v9014 - v9016)
  t233 = concat(extract<63:8>(v8986), 0x1)
  t234 = (v9067 + v9016)
  t235 = (v9079 - v9081)
  t236 = (v9566 - v9559)
  t237 = (v9576 + v9559)
  t238 = extract<63:56>(v2048)
  t239 = extract<55:48>(v2048)
  t240 = extract<47:40>(v2048)
  t241 = extract<39:32>(v2048)
  t242 = extract<31:24>(v2048)
  t243 = extract<23:16>(v2048)
  t244 = extract<15:8>(v2048)
  t245 = extract<63:56>(v2050)
  t246 = extract<55:48>(v2050)
  t247 = extract<47:40>(v2050)
  t248 = extract<39:32>(v2050)
  t249 = extract<31:24>(v2050)
  t250 = extract<23:16>(v2050)
  t251 = extract<15:8>(v2050)
  t252 = extract<63:56>(v2054)
  t253 = extract<55:48>(v2054)
  t254 = extract<47:40>(v2054)
  t255 = extract<39:32>(v2054)
  t256 = extract<31:24>(v2054)
  t257 = extract<23:16>(v2054)
  t258 = extract<15:8>(v2054)
  t259 = extract<63:56>(v2058)
  t260 = extract<55:48>(v2058)
  t261 = extract<47:40>(v2058)
  t262 = extract<39:32>(v2058)
  t263 = extract<31:24>(v2058)
  t264 = extract<23:16>(v2058)
  t265 = extract<15:8>(v2058)
  t266 = extract<63:56>(v2056)
  t267 = extract<55:48>(v2056)
  t268 = extract<47:40>(v2056)
  t269 = extract<39:32>(v2056)
  t270 = extract<31:24>(v2056)
  t271 = extract<23:16>(v2056)
  t272 = extract<15:8>(v2056)
  t273 = extract<63:56>(v2051)
  t274 = extract<55:48>(v2051)
  t275 = extract<47:40>(v2051)
  t276 = extract<39:32>(v2051)
  t277 = extract<31:24>(v2051)
  t278 = extract<23:16>(v2051)
  t279 = extract<15:8>(v2051)
  t280 = extract<63:56>(v2053)
  t281 = extract<55:48>(v2053)
  t282 = extract<47:40>(v2053)
  t283 = extract<39:32>(v2053)
  t284 = extract<31:24>(v2053)
  t285 = extract<23:16>(v2053)
  t286 = extract<15:8>(v2053)
  t287 = extract<63:56>(v2055)
  t288 = extract<55:48>(v2055)
  t289 = extract<47:40>(v2055)
  t290 = extract<39:32>(v2055)
  t291 = extract<31:24>(v2055)
  t292 = extract<23:16>(v2055)
  t293 = extract<15:8>(v2055)
  t294 = extract<63:56>(v2057)
  t295 = extract<55:48>(v2057)
  t296 = extract<47:40>(v2057)
  t297 = extract<39:32>(v2057)
  t298 = extract<31:24>(v2057)
  t299 = extract<23:16>(v2057)
  t300 = extract<15:8>(v2057)
  t301 = extract<63:56>(v2403)
  t302 = extract<55:48>(v2403)
  t303 = extract<47:40>(v2403)
  t304 = extract<39:32>(v2403)
  t305 = extract<31:24>(v2403)
  t306 = extract<23:16>(v2403)
  t307 = extract<15:8>(v2403)
  t308 = extract<63:56>(v2059)
  t309 = extract<55:48>(v2059)
  t310 = extract<47:40>(v2059)
  t311 = extract<39:32>(v2059)
  t312 = extract<31:24>(v2059)
  t313 = extract<23:16>(v2059)
  t314 = extract<15:8>(v2059)
  t315 = extract<63:56>(v2049)
  t316 = extract<55:48>(v2049)
  t317 = extract<47:40>(v2049)
  t318 = extract<39:32>(v2049)
  t319 = extract<31:24>(v2049)
  t320 = extract<23:16>(v2049)
  t321 = extract<15:8>(v2049)
  t322 = extract<31:0>(v2805)
  t323 = (v2809 & 0x7fffffff)
  t324 = extract<31:0>((0x38 + v2805))
  t325 = (v2820 & 0x7fffffff)
  t326 = extract<31:0>(v2833)
  t327 = (v2840 & 0x7fffffff)
  t328 = (v2823 - v2812)
  t329 = (extract<31:0>(v2833) + zext<?>(v2853))
  t330 = (v2859 & 0x7fffffff)
  t331 = (v2870 - v2843)
  t332 = (extract<7:0>(v2894) + zext<?>(v2903))
  t333 = zext<?>(v2917)
  t334 = extract<63:56>(v3106)
  t335 = extract<55:48>(v3106)
  t336 = extract<47:40>(v3106)
  t337 = extract<39:32>(v3106)
  t338 = extract<31:24>(v3106)
  t339 = extract<23:16>(v3106)
  t340 = extract<15:8>(v3106)
  t341 = extract<63:56>(v3119)
  t342 = extract<55:48>(v3119)
  t343 = extract<47:40>(v3119)
  t344 = extract<39:32>(v3119)
  t345 = extract<31:24>(v3119)
  t346 = extract<23:16>(v3119)
  t347 = extract<15:8>(v3119)
  t348 = extract<63:56>(v3240)
  t349 = extract<55:48>(v3240)
  t350 = extract<47:40>(v3240)
  t351 = extract<39:32>(v3240)
  t352 = extract<31:24>(v3240)
  t353 = extract<23:16>(v3240)
  t354 = extract<15:8>(v3240)
  t355 = extract<63:56>(v3266)
  t356 = extract<55:48>(v3266)
  t357 = extract<47:40>(v3266)
  t358 = extract<39:32>(v3266)
  t359 = extract<31:24>(v3266)
  t360 = extract<23:16>(v3266)
  t361 = extract<15:8>(v3266)
  t362 = extract<63:56>(v3279)
  t363 = extract<55:48>(v3279)
  t364 = extract<47:40>(v3279)
  t365 = extract<39:32>(v3279)
  t366 = extract<31:24>(v3279)
  t367 = extract<23:16>(v3279)
  t368 = extract<15:8>(v3279)
  t369 = extract<63:56>(v3292)
  t370 = extract<55:48>(v3292)
  t371 = extract<47:40>(v3292)
  t372 = extract<39:32>(v3292)
  t373 = extract<31:24>(v3292)
  t374 = extract<23:16>(v3292)
  t375 = extract<15:8>(v3292)
  t376 = extract<63:56>(v3305)
  t377 = extract<55:48>(v3305)
  t378 = extract<47:40>(v3305)
  t379 = extract<39:32>(v3305)
  t380 = extract<31:24>(v3305)
  t381 = extract<23:16>(v3305)
  t382 = extract<15:8>(v3305)
  t383 = extract<63:56>(v3318)
  t384 = extract<55:48>(v3318)
  t385 = extract<47:40>(v3318)
  t386 = extract<39:32>(v3318)
  t387 = extract<31:24>(v3318)
  t388 = extract<23:16>(v3318)
  t389 = extract<15:8>(v3318)
  t390 = extract<63:56>(v3576)
  t391 = extract<55:48>(v3576)
  t392 = extract<47:40>(v3576)
  t393 = extract<39:32>(v3576)
  t394 = extract<31:24>(v3576)
  t395 = extract<23:16>(v3576)
  t396 = extract<15:8>(v3576)
  t397 = extract<31:0>(v3730)
  t398 = (v3732 & 0x7ffffff)
  t399 = extract<31:24>(v3735)
  t400 = extract<23:16>(v3735)
  t401 = extract<15:8>(v3735)
  t402 = (v3754 & 0x2192dd3)
  t403 = (v3757 + v3757)
  t404 = (0x2192dd3 + extract<31:0>(v3730))
  t405 = (v3774 & 0x7ffffff)
  t406 = -(v3765)
  t407 = extract<31:0>((v3171 + v3792))
  t408 = (v3800 + 0x2192dd3)
  t409 = (v3803 & 0x7ffffff)
  t410 = extract<31:0>(v3822)
  t411 = extract<63:56>(v3822)
  t412 = extract<55:48>(v3822)
  t413 = extract<47:40>(v3822)
  t414 = extract<39:32>(v3822)
  t415 = extract<31:24>(v3822)
  t416 = extract<23:16>(v3822)
  t417 = extract<15:8>(v3822)
  t418 = (v3829 & 0x7ffffff)
  t419 = extract<31:24>(v3843)
  t420 = extract<23:16>(v3843)
  t421 = extract<15:8>(v3843)
  t422 = extract<63:56>(v3860)
  t423 = extract<55:48>(v3860)
  t424 = extract<47:40>(v3860)
  t425 = extract<39:32>(v3860)
  t426 = extract<31:24>(v3860)
  t427 = extract<23:16>(v3860)
  t428 = extract<15:8>(v3860)
  t429 = extract<31:0>(v3860)
  t430 = (v3878 & 0x7f8bc84)
  t431 = (v3812 - v3783)
  t432 = (v3783 - v3735)
  t433 = ((v3914 + 0x3fc5e42) + zext<?>(v3908))
  t434 = (v3917 - v3881)
  t435 = (v3928 - extract<31:0>(v3904))
  t436 = (v3937 & 0x7ffffff)
  t437 = extract<63:56>(v3730)
  t438 = extract<55:48>(v3730)
  t439 = extract<47:40>(v3730)
  t440 = extract<39:32>(v3730)
  t441 = extract<31:24>(v3730)
  t442 = extract<23:16>(v3730)
  t443 = extract<15:8>(v3730)
  t444 = extract<63:56>(v3990)
  t445 = extract<55:48>(v3990)
  t446 = extract<47:40>(v3990)
  t447 = extract<39:32>(v3990)
  t448 = extract<31:24>(v3990)
  t449 = extract<23:16>(v3990)
  t450 = extract<15:8>(v3990)
  t451 = extract<31:0>(v3990)
  t452 = (v4008 & 0x8c)
  t453 = (v3917 & 0x7ffffff)
  t454 = (v3962 - v4019)
  t455 = (v3881 | extract<31:0>(v3904))
  t456 = -(v4055)
  t457 = (v4063 & 0x7ffffff)
  t458 = (extract<31:0>(v4086) & extract<31:0>(v3904))
  t459 = (v4088 | extract<31:0>(v4053))
  t460 = (v4096 | v4011)
  t461 = (v4019 - v3843)
  t462 = extract<31:0>(v3983)
  t463 = (extract<31:0>(v4125) - v4104)
  t464 = (v4133 + 0x46)
  t465 = extract<63:56>(v4741)
  t466 = extract<55:48>(v4741)
  t467 = extract<47:40>(v4741)
  t468 = extract<39:32>(v4741)
  t469 = extract<31:24>(v4741)
  t470 = extract<23:16>(v4741)
  t471 = extract<15:8>(v4741)
  t472 = extract<31:0>(v4756)
  t473 = (v4758 & 0x29739e5)
  t474 = (v4761 + v4761)
  t475 = extract<31:0>((0x69739e5 + v4756))
  t476 = (v4778 & 0x7ffffff)
  t477 = -(v4769)
  t478 = (v4791 + extract<31:0>(v4756))
  t479 = (v4800 + 0x69739e5)
  t480 = (v4809 & 0x7ffffff)
  t481 = extract<31:0>(v4828)
  t482 = (v4830 & 0x536f303)
  t483 = (v4818 - v4783)
  t484 = (v4783 - v3735)
  t485 = extract<31:0>(v4866)
  t486 = ((v4868 + 0x29b7981) + zext<?>(v4860))
  t487 = (v4871 - v4833)
  t488 = (v4882 - extract<31:0>(v4856))
  t489 = (v4891 & 0x7ffffff)
  t490 = (extract<31:0>(v4924) & 0x226)
  t491 = (v4871 & 0x7ffffff)
  t492 = (v4833 + extract<31:0>(v4856))
  t493 = -(v4942)
  t494 = (v4951 & 0x7ffffff)
  t495 = (extract<31:0>(v4974) & extract<31:0>(v4856))
  t496 = (v4916 - v4934)
  t497 = extract<63:56>(v4188)
  t498 = extract<55:48>(v4188)
  t499 = extract<47:40>(v4188)
  t500 = extract<39:32>(v4188)
  t501 = extract<31:24>(v4188)
  t502 = extract<23:16>(v4188)
  t503 = extract<15:8>(v4188)
  t504 = (extract<31:0>(v4999) | v4976)
  t505 = (v5016 | v4926)
  t506 = (v4934 - v3843)
  t507 = extract<63:56>(v4123)
  t508 = extract<55:48>(v4123)
  t509 = extract<47:40>(v4123)
  t510 = extract<39:32>(v4123)
  t511 = extract<31:24>(v4123)
  t512 = extract<23:16>(v4123)
  t513 = extract<15:8>(v4123)
  t514 = extract<31:0>(v5042)
  t515 = (extract<31:0>(v5058) - v5024)
  t516 = (v5066 + 0x313)
  t517 = extract<31:0>(v5334)
  t518 = (v5336 & 0x1b1b988)
  t519 = (v5339 + v5339)
  t520 = extract<31:0>((0x5b1b988 + v5334))
  t521 = (v5356 & 0x7ffffff)
  t522 = -(v5347)
  t523 = (v5369 + extract<31:0>(v5334))
  t524 = (v5378 + 0x5b1b988)
  t525 = (v5387 & 0x7ffffff)
  t526 = (v5406 & 0x1de56c7)
  t527 = (v5396 - v5361)
  t528 = (v5361 - v3735)
  t529 = ((v5442 + 0x4ef2b63) + zext<?>(v5436))
  t530 = (v5445 - v5409)
  t531 = (v5456 - extract<31:0>(v5432))
  t532 = (v5465 & 0x7ffffff)
  t533 = (extract<31:0>(v5498) & 0x239)
  t534 = (v5445 & 0x7ffffff)
  t535 = (v5490 - v5508)
  t536 = (v5409 + extract<31:0>(v5432))
  t537 = (extract<31:0>(v5549) & extract<31:0>(v5432))
  t538 = (v5551 | extract<31:0>(v5531))
  t539 = (v5559 + v5500)
  t540 = (v5508 - v3843)
  t541 = (extract<31:0>(v5587) - v5567)
  t542 = (v5595 + 0x31c)
  t543 = extract<31:0>(v5937)
  t544 = (v5939 & 0x1cb9048)
  t545 = (v5942 + v5942)
  t546 = (0x1cb9048 + extract<31:0>(v5937))
  t547 = -(v5950)
  t548 = extract<31:0>((v5937 + v5969))
  t549 = (v5977 + 0x1cb9048)
  t550 = (v5959 & 0x7ffffff)
  t551 = (v5980 & 0x7ffffff)
  t552 = (extract<31:0>(v4828) & 0x18d3d90)
  t553 = (v6003 - v5995)
  t554 = (v5995 - v3735)
  t555 = ((extract<31:0>(v6046) + 0xc69ec8) + zext<?>(v6040))
  t556 = (v6048 - v6013)
  t557 = (v6061 - extract<31:0>(v6036))
  t558 = (v6070 & 0x7ffffff)
  t559 = (v6048 & 0x7ffffff)
  t560 = (extract<31:0>(v6111) & 0x2e)
  t561 = (v6095 - v6103)
  t562 = (v6013 | extract<31:0>(v6036))
  t563 = (extract<31:0>(v6153) & extract<31:0>(v6036))
  t564 = (v6155 | extract<31:0>(v6136))
  t565 = (v6163 | v6113)
  t566 = (v6103 - v3843)
  t567 = (extract<31:0>(v6189) - v6171)
  t568 = (v6197 + 0x17)
  t569 = extract<63:56>(v6233)
  t570 = extract<55:48>(v6233)
  t571 = extract<47:40>(v6233)
  t572 = extract<39:32>(v6233)
  t573 = extract<31:24>(v6233)
  t574 = extract<23:16>(v6233)
  t575 = extract<15:8>(v6233)
  t576 = (v7064 - v7071)
  t577 = extract<63:56>(v8314)
  t578 = extract<55:48>(v8314)
  t579 = extract<47:40>(v8314)
  t580 = extract<39:32>(v8314)
  t581 = extract<31:24>(v8314)
  t582 = extract<23:16>(v8314)
  t583 = extract<15:8>(v8314)
  t584 = extract<63:56>(v8436)
  t585 = extract<55:48>(v8436)
  t586 = extract<47:40>(v8436)
  t587 = extract<39:32>(v8436)
  t588 = extract<31:24>(v8436)
  t589 = extract<23:16>(v8436)
  t590 = extract<15:8>(v8436)
  t591 = extract<63:56>(v8986)
  t592 = extract<55:48>(v8986)
  t593 = extract<47:40>(v8986)
  t594 = extract<39:32>(v8986)
  t595 = extract<31:24>(v8986)
  t596 = extract<23:16>(v8986)
  t597 = extract<15:8>(v8986)
  t598 = extract<63:56>(v9095)
  t599 = extract<55:48>(v9095)
  t600 = extract<47:40>(v9095)
  t601 = extract<39:32>(v9095)
  t602 = extract<31:24>(v9095)
  t603 = extract<23:16>(v9095)
  t604 = extract<15:8>(v9095)
  t605 = extract<63:56>(v9357)
  t606 = extract<55:48>(v9357)
  t607 = extract<47:40>(v9357)
  t608 = extract<39:32>(v9357)
  t609 = extract<31:24>(v9357)
  t610 = extract<23:16>(v9357)
  t611 = extract<15:8>(v9357)
  t612 = extract<63:56>(v9370)
  t613 = extract<55:48>(v9370)
  t614 = extract<47:40>(v9370)
  t615 = extract<39:32>(v9370)
  t616 = extract<31:24>(v9370)
  t617 = extract<23:16>(v9370)
  t618 = extract<15:8>(v9370)
  t619 = extract<63:56>(v8898)
  t620 = extract<55:48>(v8898)
  t621 = extract<47:40>(v8898)
  t622 = extract<39:32>(v8898)
  t623 = extract<31:24>(v8898)
  t624 = extract<23:16>(v8898)
  t625 = extract<15:8>(v8898)
  t626 = extract<63:56>(v9488)
  t627 = extract<55:48>(v9488)
  t628 = extract<47:40>(v9488)
  t629 = extract<39:32>(v9488)
  t630 = extract<31:24>(v9488)
  t631 = extract<23:16>(v9488)
  t632 = extract<15:8>(v9488)
  t633 = extract<63:56>(v9071)
  t634 = extract<55:48>(v9071)
  t635 = extract<47:40>(v9071)
  t636 = extract<39:32>(v9071)
  t637 = extract<31:24>(v9071)
  t638 = extract<23:16>(v9071)
  t639 = extract<15:8>(v9071)
  t640 = extract<63:56>(v9512)
  t641 = extract<55:48>(v9512)
  t642 = extract<47:40>(v9512)
  t643 = extract<39:32>(v9512)
  t644 = extract<31:24>(v9512)
  t645 = extract<23:16>(v9512)
  t646 = extract<15:8>(v9512)
  t647 = extract<63:56>(v9580)
  t648 = extract<55:48>(v9580)
  t649 = extract<47:40>(v9580)
  t650 = extract<39:32>(v9580)
  t651 = extract<31:24>(v9580)
  t652 = extract<23:16>(v9580)
  t653 = extract<15:8>(v9580)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400bf9ec: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1424aa29a: mov rbp, rsp
    rbp = v2783;

    // 0x1424aa2a4: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1424aa2b1: mov edx, eax
    rdx = t1;

    // 0x1424aa2b3: and edx, ebx
    rdx = t2;

    // 0x1424aa2b5: lea ecx, [rax + 0x38]
    rcx = t3;

    // 0x1424aa2b8: and ecx, ebx
    rcx = t4;

    // 0x1424aa2ba: mov rsi, rax
    rsi = v2805;

    // 0x1424aa2bd: shr rsi, 0x1f
    rsi = t5;

    // 0x1424aa2c1: mov edi, esi
    rdi = t6;

    // 0x1424aa2c3: and edi, ebx
    rdi = t7;

    // 0x1424aa2c7: adc esi, 0
    rsi = t8;

    // 0x1424aa2ca: mov edx, esi
    rdx = t8;

    // 0x1424aa2cc: and edx, ebx
    rdx = t9;

    // 0x1424aa2ce: shl rsi, 0x1f
    rsi = t10;

    // 0x1424aa2d2: or rcx, rsi
    rcx = t11;

    // 0x1424aa2d5: mov rsi, rax
    rsi = v2805;

    // 0x1424aa2d8: shr rsi, 0x3e
    rsi = t12;

    // 0x1424aa2de: adc sil, 0
    rsi = t13;

    // 0x1424aa2e2: movzx edx, sil
    rdx = t14;

    // 0x1424aa2e6: shl rdx, 0x3e
    rdx = t15;

    // 0x1424aa2f4: and rcx, rsi
    rcx = t16;

    // 0x1424aa2f7: or rcx, rdx
    rcx = t17;

    // 0x1424aa2fa: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x1424aa326: mov r8, rdi
    r8 = v2977;

    // 0x1424aa360: mov rdi, rdx
    rdi = v3034;

    // 0x1424aa363: or rdi, r8
    rdi = v3047;

    // 0x1424aa36d: mov rdx, rsi
    rdx = v3056;

    // 0x1424aa370: mov r8, rsi
    r8 = v3056;

    // 0x1424aa373: sub rdx, rcx
    rdx = t18;

    // 0x1424aa376: imul rdx, rdi
    rdx = v3062;

    // 0x1424aa37a: mov r15, rdi
    r15 = v3049;

    // 0x1424aa386: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1424aa391: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1424aa39d: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1424aa3ca: mov r14, qword ptr [r12 + 0x88]
    r14 = v2058;

    // 0x1424aa3d2: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1424aa3f8: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1424aa422: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1424aa431: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1424aa440: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x1424aa44f: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1424aa45e: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x1424aa46d: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1424aa47c: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1424aa48b: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x1424aa4aa: mov rdx, r8
    rdx = v3060;

    // 0x1424aa4b0: mov rcx, rdx
    rcx = v3359;

    // 0x1424aa4b3: mov r11, rdx
    r11 = v3359;

    // 0x1424aa4ca: mov rbx, r15
    rbx = v3074;

    // 0x1424aa4d1: imul rdx, r15
    rdx = v3392;

    // 0x1424aa4e8: mov r8, rsi
    r8 = v3434;

    // 0x1424aa519: add r13, rsi
    r13 = v3492;

    // 0x1424aa541: sub r15, rax
    r15 = t19;

    // 0x1424aa54c: add r15, rax
    r15 = v2805;

    // 0x1424aa563: mov rax, r11
    rax = v3369;

    // 0x1424aa576: imul rcx, rbx
    rcx = v3616;

    // 0x1424aa5a9: mov r15, rdi
    r15 = v3305;

    // 0x1424aa5ac: shr r15, cl
    r15 = t20;

    // 0x1424aa5b3: add rsi, rdx
    rsi = v3671;

    // 0x1424aa5c2: mov r11, r14
    r11 = v3171;

    // 0x1424aa5c5: mov ecx, r11d
    rcx = t21;

    // 0x1424aa5c8: and ecx, ebx
    rcx = t22;

    // 0x1424aa5ca: mov r8d, ecx
    r8 = t22;

    // 0x1424aa5d5: mov ecx, r11d
    rcx = t23;

    // 0x1424aa5d8: and ecx, edx
    rcx = t24;

    // 0x1424aa5da: add ecx, ecx
    rcx = t25;

    // 0x1424aa5dc: add edx, r11d
    rdx = t26;

    // 0x1424aa5df: and edx, ebx
    rdx = t27;

    // 0x1424aa5e1: neg ecx
    rcx = t28;

    // 0x1424aa5e3: lea r9d, [r14 + rcx]
    r9 = t29;

    // 0x1424aa5e7: add r9d, 0x2192dd3
    r9 = t30;

    // 0x1424aa5ee: and r9d, ebx
    r9 = t31;

    // 0x1424aa5f1: mov rax, r14
    rax = v3171;

    // 0x1424aa5f4: shr rax, 0x1b
    rax = t32;

    // 0x1424aa5f8: mov r13d, eax
    r13 = t33;

    // 0x1424aa5ff: and r13d, ebx
    r13 = t34;

    // 0x1424aa606: mov rcx, r14
    rcx = v3171;

    // 0x1424aa609: shr rcx, 0x1a
    rcx = t35;

    // 0x1424aa614: mov r14d, ecx
    r14 = t36;

    // 0x1424aa617: and r14d, 0x7f8bc84
    r14 = t37;

    // 0x1424aa623: seta dil
    rdi = t38;

    // 0x1424aa62a: mov esi, eax
    rsi = t39;

    // 0x1424aa62c: adc esi, 0x3fc5e42
    rsi = t40;

    // 0x1424aa632: mov edx, esi
    rdx = t40;

    // 0x1424aa634: sub edx, r14d
    rdx = t41;

    // 0x1424aa637: sub edx, edi
    rdx = t42;

    // 0x1424aa639: mov r8d, edx
    r8 = t42;

    // 0x1424aa63c: shl rdx, 0x1b
    rdx = t43;

    // 0x1424aa640: or r9, rdx
    r9 = t44;

    // 0x1424aa643: and r8d, ebx
    r8 = t45;

    // 0x1424aa646: mov rax, r11
    rax = v3730;

    // 0x1424aa64d: shr r11, 0x36
    r11 = t46;

    // 0x1424aa651: shr rax, 0x35
    rax = t47;

    // 0x1424aa659: mov edx, eax
    rdx = t48;

    // 0x1424aa65b: and edx, 0x8c
    rdx = t49;

    // 0x1424aa661: and esi, ebx
    rsi = t50;

    // 0x1424aa670: seta r12b
    r12 = t51;

    // 0x1424aa674: or r14d, edi
    r14 = t52;

    // 0x1424aa677: neg r14d
    r14 = t53;

    // 0x1424aa684: sete r8b
    r8 = t54;

    // 0x1424aa688: and r8d, edi
    r8 = t55;

    // 0x1424aa68b: or r8d, r12d
    r8 = t56;

    // 0x1424aa68e: or r8d, edx
    r8 = t57;

    // 0x1424aa694: mov ecx, r11d
    rcx = t58;

    // 0x1424aa697: mov rdi, r11
    rdi = v3983;

    // 0x1424aa69a: adc cx, 0
    rcx = t59;

    // 0x1424aa69e: sub ecx, r8d
    rcx = t60;

    // 0x1424aa6a1: add ecx, 0x46
    rcx = t61;

    // 0x1424aa6a4: shl rcx, 0x36
    rcx = t62;

    // 0x1424aa6b2: and r9, rax
    r9 = t63;

    // 0x1424aa6b5: or r9, rcx
    r9 = t64;

    // 0x1424aa6b8: sub r9, r15
    r9 = t65;

    // 0x1424aa6bb: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3436;

    // 0x1424aa6c3: add r9, r15
    r9 = v3698;

    // 0x1424aa6d3: mov rax, qword ptr [rbp - 0x28]
    rax = v3359;

    // 0x1424aa6e7: imul rcx, qword ptr [rbp - 0x70]
    rcx = v4217;

    // 0x1424aa717: add r15, rdx
    r15 = v4272;

    // 0x1424aa734: mov r13, r10
    r13 = v2944;

    // 0x1424aa749: mov r11, rcx
    r11 = v4294;

    // 0x1424aa771: mov r14, rsi
    r14 = v4373;

    // 0x1424aa774: xor r14, r10
    r14 = v4375;

    // 0x1424aa77b: mov rcx, r14
    rcx = v4386;

    // 0x1424aa782: mov rax, r14
    rax = v4386;

    // 0x1424aa789: shr rax, cl
    rax = v4401;

    // 0x1424aa796: mov r12, rsi
    r12 = v4373;

    // 0x1424aa799: xor r12, r8
    r12 = v4415;

    // 0x1424aa7a0: mov rcx, r12
    rcx = v4426;

    // 0x1424aa7a7: mov rdx, r12
    rdx = v4426;

    // 0x1424aa7ec: mov r8, rsi
    r8 = v4373;

    // 0x1424aa7ef: xor r8, rax
    r8 = v4517;

    // 0x1424aa7f6: mov rcx, r8
    rcx = v4528;

    // 0x1424aa7fd: mov r10, r8
    r10 = v4528;

    // 0x1424aa830: xor rsi, rax
    rsi = v4591;

    // 0x1424aa837: mov rcx, rsi
    rcx = v4600;

    // 0x1424aa83e: mov r8, rsi
    r8 = v4600;

    // 0x1424aa87f: imul rbx, rax
    rbx = v4365;

    // 0x1424aa8aa: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3576;

    // 0x1424aa8b1: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3504;

    // 0x1424aa8b9: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3730;

    // 0x1424aa8bd: mov eax, edx
    rax = t66;

    // 0x1424aa8bf: and eax, 0x29739e5
    rax = t67;

    // 0x1424aa8c4: add eax, eax
    rax = t68;

    // 0x1424aa8c6: lea ecx, [rdx + 0x69739e5]
    rcx = t69;

    // 0x1424aa8d1: and ecx, esi
    rcx = t70;

    // 0x1424aa8d3: neg eax
    rax = t71;

    // 0x1424aa8d5: add eax, edx
    rax = t72;

    // 0x1424aa8d7: add eax, 0x69739e5
    rax = t73;

    // 0x1424aa8dc: and eax, esi
    rax = t74;

    // 0x1424aa8e4: mov r14, qword ptr [rbp - 0x90]
    r14 = v3860;

    // 0x1424aa8eb: mov r8d, r14d
    r8 = t75;

    // 0x1424aa8ee: and r8d, 0x536f303
    r8 = t76;

    // 0x1424aa8f9: seta dl
    rdx = t77;

    // 0x1424aa8ff: mov r12, qword ptr [rbp - 0x60]
    r12 = v3822;

    // 0x1424aa903: mov ecx, r12d
    rcx = t78;

    // 0x1424aa906: adc ecx, 0x29b7981
    rcx = t79;

    // 0x1424aa90c: mov esi, ecx
    rsi = t79;

    // 0x1424aa90e: sub esi, r8d
    rsi = t80;

    // 0x1424aa911: sub esi, edx
    rsi = t81;

    // 0x1424aa913: mov r10d, esi
    r10 = t81;

    // 0x1424aa916: shl rsi, 0x1b
    rsi = t82;

    // 0x1424aa91a: or rax, rsi
    rax = t83;

    // 0x1424aa91d: and r10d, r11d
    r10 = t84;

    // 0x1424aa920: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3990;

    // 0x1424aa924: and esi, 0x226
    rsi = t85;

    // 0x1424aa92a: and ecx, r11d
    rcx = t86;

    // 0x1424aa92d: add r8d, edx
    r8 = t87;

    // 0x1424aa930: neg r8d
    r8 = t88;

    // 0x1424aa93d: sete r11b
    r11 = t89;

    // 0x1424aa941: and r11d, edx
    r11 = t90;

    // 0x1424aa949: seta dl
    rdx = t91;

    // 0x1424aa956: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3709;

    // 0x1424aa961: or edx, r11d
    rdx = t92;

    // 0x1424aa964: or edx, esi
    rdx = t93;

    // 0x1424aa966: mov r11d, dword ptr [rbp - 0x58]
    r11 = t34;

    // 0x1424aa96d: mov r13, rdi
    r13 = v4123;

    // 0x1424aa977: mov ecx, r13d
    rcx = t94;

    // 0x1424aa97a: adc cx, 0
    rcx = t95;

    // 0x1424aa97e: sub ecx, edx
    rcx = t96;

    // 0x1424aa980: add ecx, 0x313
    rcx = t97;

    // 0x1424aa986: shl rcx, 0x36
    rcx = t98;

    // 0x1424aa994: and rax, rdx
    rax = t99;

    // 0x1424aa997: or rax, rcx
    rax = t100;

    // 0x1424aa9a1: sub rax, rbx
    rax = t101;

    // 0x1424aa9a4: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3436;

    // 0x1424aa9ac: add rax, rbx
    rax = v4732;

    // 0x1424aa9c7: mov r9, qword ptr [rbp - 0x78]
    r9 = v2944;

    // 0x1424aa9ce: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3359;

    // 0x1424aa9d2: mov rcx, rsi
    rcx = v5164;

    // 0x1424aa9e5: mov r8, qword ptr [rbp - 0x70]
    r8 = v3074;

    // 0x1424aa9e9: imul rdx, r8
    rdx = v5178;

    // 0x1424aa9ed: mov r10, qword ptr [rbp - 0x68]
    r10 = v3173;

    // 0x1424aaa20: mov rcx, rsi
    rcx = v5164;

    // 0x1424aaa33: imul rdx, r8
    rdx = v5257;

    // 0x1424aaa61: mov r15, rdi
    r15 = v5126;

    // 0x1424aaa64: add rax, rsi
    rax = v5312;

    // 0x1424aaa67: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3730;

    // 0x1424aaa6b: mov ecx, edx
    rcx = t102;

    // 0x1424aaa6d: and ecx, 0x1b1b988
    rcx = t103;

    // 0x1424aaa73: add ecx, ecx
    rcx = t104;

    // 0x1424aaa75: lea esi, [rdx + 0x5b1b988]
    rsi = t105;

    // 0x1424aaa80: and esi, edi
    rsi = t106;

    // 0x1424aaa82: neg ecx
    rcx = t107;

    // 0x1424aaa84: add ecx, edx
    rcx = t108;

    // 0x1424aaa86: add ecx, 0x5b1b988
    rcx = t109;

    // 0x1424aaa8c: and ecx, edi
    rcx = t110;

    // 0x1424aaa94: mov edi, r14d
    rdi = t111;

    // 0x1424aaa97: and edi, 0x1de56c7
    rdi = t112;

    // 0x1424aaaa1: seta dl
    rdx = t113;

    // 0x1424aaaa7: mov esi, r12d
    rsi = t114;

    // 0x1424aaaaa: adc esi, 0x4ef2b63
    rsi = t115;

    // 0x1424aaab0: mov r8d, esi
    r8 = t115;

    // 0x1424aaab3: sub r8d, edi
    r8 = t116;

    // 0x1424aaab6: sub r8d, edx
    r8 = t117;

    // 0x1424aaab9: mov ebx, r8d
    rbx = t117;

    // 0x1424aaabc: shl r8, 0x1b
    r8 = t118;

    // 0x1424aaac0: or rcx, r8
    rcx = t119;

    // 0x1424aaac3: and ebx, r9d
    rbx = t120;

    // 0x1424aaac6: mov r8, qword ptr [rbp - 0x30]
    r8 = v3990;

    // 0x1424aaaca: and r8d, 0x239
    r8 = t121;

    // 0x1424aaad1: and esi, r9d
    rsi = t122;

    // 0x1424aaad9: seta r9b
    r9 = t123;

    // 0x1424aaadf: add edi, edx
    rdi = t124;

    // 0x1424aaae1: sete bl
    rbx = t125;

    // 0x1424aaae4: and ebx, edx
    rbx = t126;

    // 0x1424aaae6: or ebx, r9d
    rbx = t127;

    // 0x1424aaae9: add ebx, r8d
    rbx = t128;

    // 0x1424aaaef: mov edx, r13d
    rdx = t129;

    // 0x1424aaaf2: adc dx, 0
    rdx = t130;

    // 0x1424aaaf6: sub edx, ebx
    rdx = t131;

    // 0x1424aab02: and rcx, rsi
    rcx = t132;

    // 0x1424aab05: sub rcx, qword ptr [rbp - 0x110]
    rcx = t133;

    // 0x1424aab16: add rsi, rcx
    rsi = t134;

    // 0x1424aab19: add edx, 0x31c
    rdx = t135;

    // 0x1424aab1f: shl rdx, 0x36
    rdx = t136;

    // 0x1424aab23: add rsi, rdx
    rsi = t137;

    // 0x1424aab26: mov r9, r15
    r9 = v5324;

    // 0x1424aab2d: add rsi, qword ptr [rbp - 0x88]
    rsi = v4703;

    // 0x1424aab4c: mov r13, qword ptr [rbp - 0x78]
    r13 = v2944;

    // 0x1424aab70: mov r12, qword ptr [rbp - 0x40]
    r12 = v3009;

    // 0x1424aab78: add r8, rcx
    r8 = v5686;

    // 0x1424aab88: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3359;

    // 0x1424aab9f: mov rsi, r10
    rsi = v5192;

    // 0x1424aaba5: mov rax, qword ptr [rbp - 0x50]
    rax = v3132;

    // 0x1424aabca: sub rsi, rdx
    rsi = v5814;

    // 0x1424aabcd: add rdx, rax
    rdx = v5780;

    // 0x1424aabd0: mov rax, qword ptr [rbp - 0x48]
    rax = v2977;

    // 0x1424aabd8: mov r10, qword ptr [rsi + rdx]
    r10 = t138;

    // 0x1424aabed: sub rcx, rdx
    rcx = v5762;

    // 0x1424aabfd: add r8, rdx
    r8 = v5772;

    // 0x1424aac04: add r8, rsi
    r8 = v5878;

    // 0x1424aac14: mov rax, qword ptr [rbp - 0x80]
    rax = v3201;

    // 0x1424aac1b: sub rdx, r10
    rdx = t139;

    // 0x1424aac28: add rcx, rdx
    rcx = t140;

    // 0x1424aac30: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3730;

    // 0x1424aac34: mov edx, edi
    rdx = t141;

    // 0x1424aac36: and edx, esi
    rdx = t142;

    // 0x1424aac38: add edx, edx
    rdx = t143;

    // 0x1424aac3a: add esi, edi
    rsi = t144;

    // 0x1424aac3c: neg edx
    rdx = t145;

    // 0x1424aac3e: lea r15d, [rdi + rdx]
    r15 = t146;

    // 0x1424aac42: add r15d, 0x1cb9048
    r15 = t147;

    // 0x1424aac52: and esi, edx
    rsi = t148;

    // 0x1424aac54: and r15d, edx
    r15 = t149;

    // 0x1424aac5c: and r14d, 0x18d3d90
    r14 = t150;

    // 0x1424aac68: seta dl
    rdx = t151;

    // 0x1424aac6e: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3822;

    // 0x1424aac72: adc edi, 0xc69ec8
    rdi = t152;

    // 0x1424aac78: mov esi, edi
    rsi = t152;

    // 0x1424aac7a: mov r11, rdi
    r11 = v6049;

    // 0x1424aac7d: sub esi, r14d
    rsi = t153;

    // 0x1424aac80: sub esi, edx
    rsi = t154;

    // 0x1424aac82: mov edi, esi
    rdi = t154;

    // 0x1424aac84: shl rsi, 0x1b
    rsi = t155;

    // 0x1424aac88: or r15, rsi
    r15 = t156;

    // 0x1424aac8b: and edi, ebx
    rdi = t157;

    // 0x1424aac8d: and r11d, ebx
    r11 = t158;

    // 0x1424aac90: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3990;

    // 0x1424aac94: and ebx, 0x2e
    rbx = t159;

    // 0x1424aac9c: seta sil
    rsi = t160;

    // 0x1424aaca2: or r14d, edx
    r14 = t161;

    // 0x1424aaca5: sete dil
    rdi = t162;

    // 0x1424aaca9: and edi, edx
    rdi = t163;

    // 0x1424aacab: or edi, esi
    rdi = t164;

    // 0x1424aacad: or edi, ebx
    rdi = t165;

    // 0x1424aacb3: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4123;

    // 0x1424aacba: adc dx, 0
    rdx = t166;

    // 0x1424aacbe: sub edx, edi
    rdx = t167;

    // 0x1424aacc0: mov rdi, r15
    rdi = v6088;

    // 0x1424aaccd: and rdi, rsi
    rdi = t168;

    // 0x1424aacd0: add edx, 0x17
    rdx = t169;

    // 0x1424aacd3: shl rdx, 0x36
    rdx = t170;

    // 0x1424aacd7: or rdi, rdx
    rdi = t171;

    // 0x1424aacde: mov r15, r10
    r15 = v5844;

    // 0x1424aace1: sub rdi, r10
    rdi = t172;

    // 0x1424aace4: sub rdi, rcx
    rdi = v6253;

    // 0x1424aace7: add rcx, r10
    rcx = v5844;

    // 0x1424aacee: add rdi, rcx
    rdi = v6269;

    // 0x1424aacfe: mov rsi, rax
    rsi = v5907;

    // 0x1424aad35: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3253;

    // 0x1424aad3c: mov r11, r14
    r11 = v6347;

    // 0x1424aad3f: xor r11, rsi
    r11 = v6345;

    // 0x1424aad46: mov rcx, r11
    rcx = v6358;

    // 0x1424aad4d: mov r10, r11
    r10 = v6358;

    // 0x1424aad6b: mov rsi, r14
    rsi = v6347;

    // 0x1424aad78: xor rsi, r11
    rsi = v6410;

    // 0x1424aad7f: mov rcx, rsi
    rcx = v6419;

    // 0x1424aad86: mov r9, rsi
    r9 = v6419;

    // 0x1424aad9a: mov rbx, r14
    rbx = v6347;

    // 0x1424aada7: xor rbx, rax
    rbx = v6468;

    // 0x1424aadae: mov rcx, rbx
    rcx = v6477;

    // 0x1424aadb5: mov r11, rbx
    r11 = v6477;

    // 0x1424aadd6: mov r10, r14
    r10 = v6347;

    // 0x1424aadd9: mov rax, r14
    rax = v6347;

    // 0x1424aade6: xor r10, rbx
    r10 = v6538;

    // 0x1424aaded: mov rcx, r10
    rcx = v6547;

    // 0x1424aadf4: mov r14, r10
    r14 = v6547;

    // 0x1424aae22: mov r11, qword ptr [rbp - 0x18]
    r11 = v3436;

    // 0x1424aae36: mov r10, rax
    r10 = v6536;

    // 0x1424aae43: xor r10, r11
    r10 = v6640;

    // 0x1424aae4a: mov rcx, r10
    rcx = v6649;

    // 0x1424aae51: mov r14, r10
    r14 = v6649;

    // 0x1424aae79: mov r14, r9
    r14 = v6713;

    // 0x1424aae86: mov r11, r15
    r11 = v6251;

    // 0x1424aae89: xor r11, r10
    r11 = t173;

    // 0x1424aae8c: imul r11, r10
    r11 = t174;

    // 0x1424aae90: mov rcx, r11
    rcx = v6728;

    // 0x1424aae93: shr rcx, 0x3c
    rcx = t175;

    // 0x1424aae97: mov r9, r11
    r9 = v6728;

    // 0x1424aae9a: shr r9, 0x20
    r9 = t176;

    // 0x1424aae9e: shr r9, cl
    r9 = t177;

    // 0x1424aaeb6: xor r9, r11
    r9 = t178;

    // 0x1424aaeb9: imul r9, r10
    r9 = t179;

    // 0x1424aaec7: mov r10, r15
    r10 = v6251;

    // 0x1424aaeca: xor r10, rax
    r10 = t180;

    // 0x1424aaecd: imul r10, rax
    r10 = t181;

    // 0x1424aaed1: mov rcx, r10
    rcx = v6810;

    // 0x1424aaed4: shr rcx, 0x3c
    rcx = t182;

    // 0x1424aaed8: mov rdi, r10
    rdi = v6810;

    // 0x1424aaedb: shr rdi, 0x20
    rdi = t183;

    // 0x1424aaedf: shr rdi, cl
    rdi = t184;

    // 0x1424aaee2: xor rdi, r10
    rdi = t185;

    // 0x1424aaee5: imul rdi, rax
    rdi = t186;

    // 0x1424aaee9: xor r9, rdi
    r9 = t187;

    // 0x1424aaef6: mov r10, r15
    r10 = v6251;

    // 0x1424aaef9: xor r10, rax
    r10 = t188;

    // 0x1424aaefc: imul r10, rax
    r10 = t189;

    // 0x1424aaf00: mov rcx, r10
    rcx = v6868;

    // 0x1424aaf03: shr rcx, 0x3c
    rcx = t190;

    // 0x1424aaf07: mov r11, r10
    r11 = v6868;

    // 0x1424aaf0a: shr r11, 0x20
    r11 = t191;

    // 0x1424aaf0e: shr r11, cl
    r11 = t192;

    // 0x1424aaf1b: xor rcx, r9
    rcx = t193;

    // 0x1424aaf1e: xor r11, r10
    r11 = t194;

    // 0x1424aaf21: imul r11, rax
    r11 = t195;

    // 0x1424aaf25: xor r11, rdi
    r11 = t196;

    // 0x1424aaf32: xor r10, r11
    r10 = t197;

    // 0x1424aaf47: mov r13, qword ptr [rbp - 0x40]
    r13 = v3009;

    // 0x1424aaf5c: sub r9, rsi
    r9 = v6972;

    // 0x1424aaf63: or r10, rcx
    r10 = t198;

    // 0x1424aaf66: sete bl
    rbx = t199;

    // 0x1424aaf77: mov r11, r15
    r11 = v6251;

    // 0x1424aaf7a: xor r11, r10
    r11 = t200;

    // 0x1424aaf7d: imul r11, r10
    r11 = t201;

    // 0x1424aaf81: mov rcx, r11
    rcx = v7017;

    // 0x1424aaf84: shr rcx, 0x3c
    rcx = t202;

    // 0x1424aaf88: mov r14, r11
    r14 = v7017;

    // 0x1424aaf8b: shr r14, 0x20
    r14 = t203;

    // 0x1424aaf8f: shr r14, cl
    r14 = t204;

    // 0x1424aaf92: xor r14, r11
    r14 = t205;

    // 0x1424aaf95: imul r14, r10
    r14 = t206;

    // 0x1424aaf9c: xor r14, rdi
    r14 = t207;

    // 0x1424aafaf: sete r8b
    r8 = t208;

    // 0x1424aafbd: xor r15, r10
    r15 = t209;

    // 0x1424aafc0: imul r15, r10
    r15 = t210;

    // 0x1424aafc4: mov rcx, r15
    rcx = v7099;

    // 0x1424aafc7: shr rcx, 0x3c
    rcx = t211;

    // 0x1424aafcb: mov r14, r15
    r14 = v7099;

    // 0x1424aafce: shr r14, 0x20
    r14 = t212;

    // 0x1424aafd2: shr r14, cl
    r14 = t213;

    // 0x1424aafe0: xor r14, r15
    r14 = t214;

    // 0x1424aafe3: imul r14, r10
    r14 = t215;

    // 0x1424aafe7: xor r14, rdi
    r14 = t216;

    // 0x1424aafea: add r9, rsi
    r9 = v6933;

    // 0x1424aafed: sub r14, r9
    r14 = v7159;

    // 0x1424aaffa: add rbx, r14
    rbx = t217;

    // 0x1424ab001: add rbx, r9
    rbx = v7166;

    // 0x1424ab00e: mov r14, qword ptr [rbp - 0x50]
    r14 = v3132;

    // 0x1424ab012: mov rdi, r14
    rdi = v7206;

    // 0x1424ab01c: mov rcx, rdi
    rcx = v7217;

    // 0x1424ab023: mov r10, rdi
    r10 = v7217;

    // 0x1424ab03a: mov r11, r14
    r11 = v7206;

    // 0x1424ab044: mov rcx, r11
    rcx = v7264;

    // 0x1424ab04b: mov rdi, r11
    rdi = v7264;

    // 0x1424ab052: shr rdi, cl
    rdi = v7279;

    // 0x1424ab06d: mov r9, r14
    r9 = v7206;

    // 0x1424ab077: mov rcx, r9
    rcx = v7326;

    // 0x1424ab07e: mov r11, r9
    r11 = v7326;

    // 0x1424ab095: mov r8, rax
    r8 = v7357;

    // 0x1424ab0b3: mov r11, rax
    r11 = v7397;

    // 0x1424ab0c4: mov rdi, r14
    rdi = v7206;

    // 0x1424ab0ce: mov rcx, rdi
    rcx = v7428;

    // 0x1424ab0d5: mov r9, rdi
    r9 = v7428;

    // 0x1424ab0f6: mov rsi, rax
    rsi = v7477;

    // 0x1424ab100: mov rax, qword ptr [rbp - 0x48]
    rax = v2977;

    // 0x1424ab106: mov r15, qword ptr [rbp - 0x78]
    r15 = v2944;

    // 0x1424ab117: sub r9, rbx
    r9 = v7510;

    // 0x1424ab125: mov rcx, r11
    rcx = v7404;

    // 0x1424ab13f: mov rsi, rdi
    rsi = v7564;

    // 0x1424ab14c: mov rdi, r14
    rdi = v7206;

    // 0x1424ab156: mov rcx, rdi
    rcx = v7579;

    // 0x1424ab15d: mov r14, rdi
    r14 = v7579;

    // 0x1424ab179: sub r14, rbx
    r14 = v7628;

    // 0x1424ab17c: sub r14, r9
    r14 = v7635;

    // 0x1424ab189: mov r8, r13
    r8 = v7562;

    // 0x1424ab193: mov rcx, r8
    rcx = v7662;

    // 0x1424ab19a: mov r10, r8
    r10 = v7662;

    // 0x1424ab1c2: mov r8, r13
    r8 = v7562;

    // 0x1424ab1cc: mov rcx, r8
    rcx = v7723;

    // 0x1424ab1d3: mov r11, r8
    r11 = v7723;

    // 0x1424ab1fe: mov r11, r13
    r11 = v7562;

    // 0x1424ab208: mov rcx, r11
    rcx = v7790;

    // 0x1424ab20f: mov r14, r11
    r14 = v7790;

    // 0x1424ab237: mov rax, qword ptr [rbp - 0x18]
    rax = v3436;

    // 0x1424ab242: add r14, rbx
    r14 = v7196;

    // 0x1424ab24f: sub r15, r14
    r15 = v7871;

    // 0x1424ab26f: mov r12, r13
    r12 = v7562;

    // 0x1424ab280: mov rcx, r12
    rcx = v7929;

    // 0x1424ab287: mov r11, r12
    r11 = v7929;

    // 0x1424ab2ba: mov r11, r13
    r11 = v7562;

    // 0x1424ab2c4: mov rcx, r11
    rcx = v8013;

    // 0x1424ab2cb: mov r12, r11
    r12 = v8013;

    // 0x1424ab2d9: mov r13, rax
    r13 = v8000;

    // 0x1424ab2e9: sub r12, rbx
    r12 = v8064;

    // 0x1424ab2ec: sub r12, r9
    r12 = v8071;

    // 0x1424ab2ef: sub r12, rdx
    r12 = v8079;

    // 0x1424ab2f2: sub r12, r15
    r12 = v8087;

    // 0x1424ab302: add r14, qword ptr [rbp - 0xe8]
    r14 = v3093;

    // 0x1424ab309: add r14, r15
    r14 = v8113;

    // 0x1424ab31d: add rax, rcx
    rax = v8131;

    // 0x1424ab331: mov r8, qword ptr [rbp - 0x78]
    r8 = v2944;

    // 0x1424ab338: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3201;

    // 0x1424ab33c: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3292;

    // 0x1424ab343: sub rdx, r9
    rdx = t218;

    // 0x1424ab346: add rdx, rcx
    rdx = t219;

    // 0x1424ab349: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3106;

    // 0x1424ab350: sub r10, r9
    r10 = t220;

    // 0x1424ab353: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6770;

    // 0x1424ab35b: sub rdx, rcx
    rdx = v8185;

    // 0x1424ab368: add rdi, rdx
    rdi = t221;

    // 0x1424ab36b: or rsi, qword ptr [rbp - 0x38]
    rsi = v7520;

    // 0x1424ab36f: sub r10, rcx
    r10 = v8195;

    // 0x1424ab372: add rcx, r9
    rcx = v8175;

    // 0x1424ab37a: add rcx, rdi
    rcx = v8242;

    // 0x1424ab37d: sub r10, rdi
    r10 = v8234;

    // 0x1424ab380: mov rdx, rsi
    rdx = v8227;

    // 0x1424ab383: mov r9, rsi
    r9 = v8227;

    // 0x1424ab38a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7881;

    // 0x1424ab38e: or rdx, rdi
    rdx = v8285;

    // 0x1424ab391: or rdx, r13
    rdx = v8046;

    // 0x1424ab394: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7130;

    // 0x1424ab398: or rdx, rsi
    rdx = v8301;

    // 0x1424ab39f: add r10, rcx
    r10 = v8254;

    // 0x1424ab3b6: mov r10, r8
    r10 = v8164;

    // 0x1424ab3c6: and rdx, qword ptr [rbp - 0x128]
    rdx = t222;

    // 0x1424ab3db: or rbx, qword ptr [rbp - 0x138]
    rbx = v3034;

    // 0x1424ab3e2: mov rax, qword ptr [rbp - 0xc0]
    rax = v3119;

    // 0x1424ab3e9: sub rax, rdx
    rax = t223;

    // 0x1424ab3ec: or rbx, r9
    rbx = v8372;

    // 0x1424ab3ef: or rbx, rsi
    rbx = v8389;

    // 0x1424ab3f2: mov rsi, rdi
    rsi = v8285;

    // 0x1424ab3f5: or rsi, r13
    rsi = v8046;

    // 0x1424ab3f8: mov rcx, rbx
    rcx = v8396;

    // 0x1424ab3fb: or rcx, rsi
    rcx = v8412;

    // 0x1424ab402: imul rax, rcx
    rax = v8381;

    // 0x1424ab406: add rax, rdx
    rax = t224;

    // 0x1424ab41a: mov rax, qword ptr [rbp - 0x50]
    rax = v3132;

    // 0x1424ab426: add rcx, rax
    rcx = v8457;

    // 0x1424ab437: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3158;

    // 0x1424ab43e: sub rdx, rcx
    rdx = v8488;

    // 0x1424ab446: mov rax, qword ptr [rbp - 0xa8]
    rax = v3145;

    // 0x1424ab44d: sbb r9, rax
    r9 = v8500;

    // 0x1424ab450: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3436;

    // 0x1424ab457: mov r8, r13
    r8 = v8046;

    // 0x1424ab45a: or r8, rdi
    r8 = v8514;

    // 0x1424ab465: add rdx, rcx
    rdx = v8490;

    // 0x1424ab480: mov r15, qword ptr [rbp - 0x88]
    r15 = v7562;

    // 0x1424ab495: mov rax, r15
    rax = v8578;

    // 0x1424ab49e: mov r12, qword ptr [rbp - 0x148]
    r12 = v3188;

    // 0x1424ab4a5: sub rax, r12
    rax = v8588;

    // 0x1424ab4a8: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3175;

    // 0x1424ab4af: sbb rdx, rcx
    rdx = v8593;

    // 0x1424ab4ba: mov rdi, rax
    rdi = v8625;

    // 0x1424ab4bd: add rdi, r12
    rdi = v8601;

    // 0x1424ab4c0: mov r11, rdx
    r11 = v8621;

    // 0x1424ab4c9: sub r15, r12
    r15 = v8578;

    // 0x1424ab4cc: sbb r9, rcx
    r9 = v8649;

    // 0x1424ab4cf: sub r15, rax
    r15 = v8656;

    // 0x1424ab4d2: sbb r9, rdx
    r9 = v8664;

    // 0x1424ab4e1: add r15, rdi
    r15 = v8631;

    // 0x1424ab4f4: mov r12, qword ptr [rbp - 0x158]
    r12 = v3227;

    // 0x1424ab4fb: sub rax, r12
    rax = v8725;

    // 0x1424ab508: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3214;

    // 0x1424ab50f: sbb r11, rcx
    r11 = v8742;

    // 0x1424ab534: add rdi, r12
    rdi = v8732;

    // 0x1424ab544: mov r11, qword ptr [rbp - 0x168]
    r11 = v3240;

    // 0x1424ab54b: imul r8, r11
    r8 = t225;

    // 0x1424ab54f: mov r12, qword ptr [rbp - 0x68]
    r12 = v6251;

    // 0x1424ab553: sub r11, r12
    r11 = t226;

    // 0x1424ab556: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3253;

    // 0x1424ab55d: mov rax, r10
    rax = v8816;

    // 0x1424ab560: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4732;

    // 0x1424ab56a: imul rax, rbx
    rax = v8822;

    // 0x1424ab56e: imul rbx, r11
    rbx = v8808;

    // 0x1424ab572: sub r8, r12
    r8 = t227;

    // 0x1424ab575: add r12, rbx
    r12 = t228;

    // 0x1424ab578: sub r8, rbx
    r8 = t229;

    // 0x1424ab57b: sub r11, rbx
    r11 = t230;

    // 0x1424ab57e: mov r13, qword ptr [rbp - 0x10]
    r13 = v7881;

    // 0x1424ab586: add r12, r8
    r12 = v8846;

    // 0x1424ab589: sub r11, r8
    r11 = v8862;

    // 0x1424ab58c: mov r8, qword ptr [rbp - 0x40]
    r8 = v8046;

    // 0x1424ab594: add r11, r12
    r11 = v8876;

    // 0x1424ab5a4: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6233;

    // 0x1424ab5a8: imul rbx, rcx
    rbx = t231;

    // 0x1424ab5ac: sub rbx, rax
    rbx = v8918;

    // 0x1424ab5b3: sub rcx, rax
    rcx = v8916;

    // 0x1424ab5b6: sub rcx, rbx
    rcx = v8934;

    // 0x1424ab5b9: add rbx, rax
    rbx = v8906;

    // 0x1424ab5c0: add rbx, rcx
    rbx = v8958;

    // 0x1424ab5c6: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3266;

    // 0x1424ab5cd: sub rcx, rax
    rcx = v8972;

    // 0x1424ab5d0: imul rcx, qword ptr [rbp - 0x48]
    rcx = v8974;

    // 0x1424ab5d5: add rcx, rax
    rcx = v8982;

    // 0x1424ab5df: mov rax, qword ptr [rbp - 0xa0]
    rax = v7477;

    // 0x1424ab5ea: mov r8, qword ptr [rbp - 0x180]
    r8 = v3279;

    // 0x1424ab5f1: mov r12, qword ptr [rbp - 0x178]
    r12 = v3331;

    // 0x1424ab5f8: sub r8, r12
    r8 = t232;

    // 0x1424ab5fb: mov cl, byte ptr [rbp - 3]
    rcx = t233;

    // 0x1424ab611: or r14, rsi
    r14 = v9058;

    // 0x1424ab614: imul r14, r8
    r14 = v9018;

    // 0x1424ab618: add r14, r12
    r14 = t234;

    // 0x1424ab61b: mov rax, qword ptr [rbp - 0xc8]
    rax = v3534;

    // 0x1424ab622: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3292;

    // 0x1424ab629: sub rax, rcx
    rax = t235;

    // 0x1424ab630: add rax, rcx
    rax = v9081;

    // 0x1424ab63a: mov r10, qword ptr [rbp - 0x130]
    r10 = v4323;

    // 0x1424ab648: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4679;

    // 0x1424ab68d: mov r12, rax
    r12 = v9234;

    // 0x1424ab694: or rsi, r12
    rsi = v9191;

    // 0x1424ab6cc: mov r12, qword ptr [rbp - 0x170]
    r12 = v2673;

    // 0x1424ab6d3: mov r10, qword ptr [rbp - 0x90]
    r10 = v8143;

    // 0x1424ab6de: mov rax, qword ptr [rbp - 0xb8]
    rax = v8314;

    // 0x1424ab6ea: mov rax, qword ptr [rbp - 0xc0]
    rax = v8436;

    // 0x1424ab6f6: mov rax, qword ptr [rbp - 0x50]
    rax = v8467;

    // 0x1424ab6ff: mov rax, qword ptr [rbp - 0x18]
    rax = v8538;

    // 0x1424ab708: mov rax, qword ptr [rbp - 0xa8]
    rax = v8557;

    // 0x1424ab744: mov rax, qword ptr [rbp - 0xd0]
    rax = v8986;

    // 0x1424ab75b: mov rax, qword ptr [rbp - 0xc8]
    rax = v9095;

    // 0x1424ab783: or rsi, rax
    rsi = v9535;

    // 0x1424ab786: mov rax, qword ptr [rbp - 0x188]
    rax = v3318;

    // 0x1424ab78d: sub rax, rsi
    rax = t236;

    // 0x1424ab790: imul rax, qword ptr [rbp - 0x48]
    rax = v9568;

    // 0x1424ab795: add rax, rsi
    rax = t237;

    // 0x1424ab7c3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6770;

    // 0x1424ab7e3: add rcx, rdx
    rcx = v9634;

    // 0x1424ab7eb: sub rdx, rcx
    rdx = v9630;

    // 0x1424ab7f8: add rsi, rdx
    rsi = v9656;

    // 0x1424ab800: sub rdx, rsi
    rdx = v9648;

    // 0x1424ab80d: add rdi, rdx
    rdi = v9678;

    // 0x1424ab815: sub rdx, rdi
    rdx = v9670;

    // 0x1424ab822: add r8, rdx
    r8 = v9700;

    // 0x1424ab82a: sub rdx, r8
    rdx = v9692;

    // 0x1424ab837: add r9, rdx
    r9 = v9722;

    // 0x1424ab83f: add rax, qword ptr [rbp - 0x80]
    rax = v3201;

    // 0x1424ab843: add rax, rcx
    rax = v9736;

    // 0x1424ab846: add rax, rsi
    rax = v9744;

    // 0x1424ab849: add rax, rdi
    rax = v9752;

    // 0x1424ab84c: add rax, r8
    rax = v9760;

    // 0x1424ab84f: add rax, r9
    rax = v9768;

    // 0x1424ab869: pop rbp
    rbp = v2057;

    // 0x1403d16e4: mov rsp, r12
    rsp = v9342;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9357;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9370;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9383;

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
    r9 = v8898;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8962;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9488;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9071;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9512;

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
    rdx = v9580;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d16f4: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t238;
    *(uint8_t*)0x7fff001fee4e = t239;
    *(uint8_t*)0x7fff001fee4d = t240;
    *(uint8_t*)0x7fff001fee4c = t241;
    *(uint8_t*)0x7fff001fee4b = t242;
    *(uint8_t*)0x7fff001fee4a = t243;
    *(uint8_t*)0x7fff001fee49 = t244;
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
    *(uint8_t*)0x7fff001fee77 = t245;
    *(uint8_t*)0x7fff001fee76 = t246;
    *(uint8_t*)0x7fff001fee75 = t247;
    *(uint8_t*)0x7fff001fee74 = t248;
    *(uint8_t*)0x7fff001fee73 = t249;
    *(uint8_t*)0x7fff001fee72 = t250;
    *(uint8_t*)0x7fff001fee71 = t251;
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
    *(uint8_t*)0x7fff001fee97 = t252;
    *(uint8_t*)0x7fff001fee96 = t253;
    *(uint8_t*)0x7fff001fee95 = t254;
    *(uint8_t*)0x7fff001fee94 = t255;
    *(uint8_t*)0x7fff001fee93 = t256;
    *(uint8_t*)0x7fff001fee92 = t257;
    *(uint8_t*)0x7fff001fee91 = t258;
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
    *(uint8_t*)0x7fff001feecf = t259;
    *(uint8_t*)0x7fff001feece = t260;
    *(uint8_t*)0x7fff001feecd = t261;
    *(uint8_t*)0x7fff001feecc = t262;
    *(uint8_t*)0x7fff001feecb = t263;
    *(uint8_t*)0x7fff001feeca = t264;
    *(uint8_t*)0x7fff001feec9 = t265;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t266;
    *(uint8_t*)0x7fff001fee26 = t267;
    *(uint8_t*)0x7fff001fee25 = t268;
    *(uint8_t*)0x7fff001fee24 = t269;
    *(uint8_t*)0x7fff001fee23 = t270;
    *(uint8_t*)0x7fff001fee22 = t271;
    *(uint8_t*)0x7fff001fee21 = t272;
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
    *(uint8_t*)0x7fff001fef2f = t273;
    *(uint8_t*)0x7fff001fef2e = t274;
    *(uint8_t*)0x7fff001fef2d = t275;
    *(uint8_t*)0x7fff001fef2c = t276;
    *(uint8_t*)0x7fff001fef2b = t277;
    *(uint8_t*)0x7fff001fef2a = t278;
    *(uint8_t*)0x7fff001fef29 = t279;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t280;
    *(uint8_t*)0x7fff001fef3e = t281;
    *(uint8_t*)0x7fff001fef3d = t282;
    *(uint8_t*)0x7fff001fef3c = t283;
    *(uint8_t*)0x7fff001fef3b = t284;
    *(uint8_t*)0x7fff001fef3a = t285;
    *(uint8_t*)0x7fff001fef39 = t286;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t287;
    *(uint8_t*)0x7fff001fef46 = t288;
    *(uint8_t*)0x7fff001fef45 = t289;
    *(uint8_t*)0x7fff001fef44 = t290;
    *(uint8_t*)0x7fff001fef43 = t291;
    *(uint8_t*)0x7fff001fef42 = t292;
    *(uint8_t*)0x7fff001fef41 = t293;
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
    *(uint8_t*)0x7fff001fef67 = t294;
    *(uint8_t*)0x7fff001fef66 = t295;
    *(uint8_t*)0x7fff001fef65 = t296;
    *(uint8_t*)0x7fff001fef64 = t297;
    *(uint8_t*)0x7fff001fef63 = t298;
    *(uint8_t*)0x7fff001fef62 = t299;
    *(uint8_t*)0x7fff001fef61 = t300;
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
    *(uint8_t*)0x7fff001fef97 = t301;
    *(uint8_t*)0x7fff001fef96 = t302;
    *(uint8_t*)0x7fff001fef95 = t303;
    *(uint8_t*)0x7fff001fef94 = t304;
    *(uint8_t*)0x7fff001fef93 = t305;
    *(uint8_t*)0x7fff001fef92 = t306;
    *(uint8_t*)0x7fff001fef91 = t307;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t308;
    *(uint8_t*)0x7fff001fef9e = t309;
    *(uint8_t*)0x7fff001fef9d = t310;
    *(uint8_t*)0x7fff001fef9c = t311;
    *(uint8_t*)0x7fff001fef9b = t312;
    *(uint8_t*)0x7fff001fef9a = t313;
    *(uint8_t*)0x7fff001fef99 = t314;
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
    *(uint8_t*)0x7fff001fefb7 = t315;
    *(uint8_t*)0x7fff001fefb6 = t316;
    *(uint8_t*)0x7fff001fefb5 = t317;
    *(uint8_t*)0x7fff001fefb4 = t318;
    *(uint8_t*)0x7fff001fefb3 = t319;
    *(uint8_t*)0x7fff001fefb2 = t320;
    *(uint8_t*)0x7fff001fefb1 = t321;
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

    // 0x14049a641: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400bf9fd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400bfa0b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1400bfa20: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x89;
    *(uint8_t*)0x7fff001fefe6 = 0x22;
    *(uint8_t*)0x7fff001fefe5 = 0x58;
    *(uint8_t*)0x7fff001fefe4 = 0x94;
    *(uint8_t*)0x7fff001fefe3 = 0x60;
    *(uint8_t*)0x7fff001fefe2 = 0x69;
    *(uint8_t*)0x7fff001fefe1 = 0xa9;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1424aa299: push rbp
    *(uint8_t*)0x7fff001fee37 = t294;
    *(uint8_t*)0x7fff001fee36 = t295;
    *(uint8_t*)0x7fff001fee35 = t296;
    *(uint8_t*)0x7fff001fee34 = t297;
    *(uint8_t*)0x7fff001fee33 = t298;
    *(uint8_t*)0x7fff001fee32 = t299;
    *(uint8_t*)0x7fff001fee31 = t300;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1424aa2b1: mov edx, eax
    *(bytes<0>*)<sym> = t322;

    // 0x1424aa2b3: and edx, ebx
    *(bytes<0>*)<sym> = t323;

    // 0x1424aa2b5: lea ecx, [rax + 0x38]
    *(bytes<0>*)<sym> = t324;

    // 0x1424aa2b8: and ecx, ebx
    *(bytes<0>*)<sym> = t325;

    // 0x1424aa2c1: mov edi, esi
    *(bytes<0>*)<sym> = t326;

    // 0x1424aa2c3: and edi, ebx
    *(bytes<0>*)<sym> = t327;

    // 0x1424aa2c5: cmp ecx, edx
    *(bytes<0>*)<sym> = t328;

    // 0x1424aa2c7: adc esi, 0
    *(bytes<0>*)<sym> = t329;

    // 0x1424aa2cc: and edx, ebx
    *(bytes<0>*)<sym> = t330;

    // 0x1424aa2dc: cmp edx, edi
    *(bytes<0>*)<sym> = t331;

    // 0x1424aa2e2: movzx edx, sil
    *(bytes<0>*)<sym> = t332;
    *(bytes<0>*)<sym> = t333;

    // 0x1424aa30c: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xbf425d01d14e2515;

    // 0x1424aa30f: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1424aa31f: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xbf425d01d14e2516;

    // 0x1424aa329: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2977;

    // 0x1424aa339: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xfcbe5cb891daf744;

    // 0x1424aa340: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3009;

    // 0x1424aa34e: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xfcbe5cb891daf743;

    // 0x1424aa359: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3034;

    // 0x1424aa38a: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0xf0;
    *(uint8_t*)0x7fff001fed4e = 0x13;
    *(uint8_t*)0x7fff001fed4d = 0x1f;
    *(uint8_t*)0x7fff001fed4c = 0xc;
    *(uint8_t*)0x7fff001fed4b = 0x79;
    *(uint8_t*)0x7fff001fed4a = 0x89;
    *(uint8_t*)0x7fff001fed49 = 0x3b;
    *(uint64_t*)0x7fff001fed48 = v3093;

    // 0x1424aa396: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t334;
    *(uint8_t*)0x7fff001fed7e = t335;
    *(uint8_t*)0x7fff001fed7d = t336;
    *(uint8_t*)0x7fff001fed7c = t337;
    *(uint8_t*)0x7fff001fed7b = t338;
    *(uint8_t*)0x7fff001fed7a = t339;
    *(uint8_t*)0x7fff001fed79 = t340;
    *(uint64_t*)0x7fff001fed78 = v3106;

    // 0x1424aa3a2: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t341;
    *(uint8_t*)0x7fff001fed76 = t342;
    *(uint8_t*)0x7fff001fed75 = t343;
    *(uint8_t*)0x7fff001fed74 = t344;
    *(uint8_t*)0x7fff001fed73 = t345;
    *(uint8_t*)0x7fff001fed72 = t346;
    *(uint8_t*)0x7fff001fed71 = t347;
    *(uint64_t*)0x7fff001fed70 = v3119;

    // 0x1424aa3ae: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3132;

    // 0x1424aa3b7: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v3145;

    // 0x1424aa3c3: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3158;

    // 0x1424aa3e2: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3175;

    // 0x1424aa3f1: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3188;

    // 0x1424aa400: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3201;

    // 0x1424aa40c: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3214;

    // 0x1424aa41b: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3227;

    // 0x1424aa42a: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t348;
    *(uint8_t*)0x7fff001fecce = t349;
    *(uint8_t*)0x7fff001feccd = t350;
    *(uint8_t*)0x7fff001feccc = t351;
    *(uint8_t*)0x7fff001feccb = t352;
    *(uint8_t*)0x7fff001fecca = t353;
    *(uint8_t*)0x7fff001fecc9 = t354;
    *(uint64_t*)0x7fff001fecc8 = v3240;

    // 0x1424aa439: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3253;

    // 0x1424aa448: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t355;
    *(uint8_t*)0x7fff001fed66 = t356;
    *(uint8_t*)0x7fff001fed65 = t357;
    *(uint8_t*)0x7fff001fed64 = t358;
    *(uint8_t*)0x7fff001fed63 = t359;
    *(uint8_t*)0x7fff001fed62 = t360;
    *(uint8_t*)0x7fff001fed61 = t361;
    *(uint64_t*)0x7fff001fed60 = v3266;

    // 0x1424aa457: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t362;
    *(uint8_t*)0x7fff001fecb6 = t363;
    *(uint8_t*)0x7fff001fecb5 = t364;
    *(uint8_t*)0x7fff001fecb4 = t365;
    *(uint8_t*)0x7fff001fecb3 = t366;
    *(uint8_t*)0x7fff001fecb2 = t367;
    *(uint8_t*)0x7fff001fecb1 = t368;
    *(uint64_t*)0x7fff001fecb0 = v3279;

    // 0x1424aa466: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t369;
    *(uint8_t*)0x7fff001fed56 = t370;
    *(uint8_t*)0x7fff001fed55 = t371;
    *(uint8_t*)0x7fff001fed54 = t372;
    *(uint8_t*)0x7fff001fed53 = t373;
    *(uint8_t*)0x7fff001fed52 = t374;
    *(uint8_t*)0x7fff001fed51 = t375;
    *(uint64_t*)0x7fff001fed50 = v3292;

    // 0x1424aa475: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t376;
    *(uint8_t*)0x7fff001fed0e = t377;
    *(uint8_t*)0x7fff001fed0d = t378;
    *(uint8_t*)0x7fff001fed0c = t379;
    *(uint8_t*)0x7fff001fed0b = t380;
    *(uint8_t*)0x7fff001fed0a = t381;
    *(uint8_t*)0x7fff001fed09 = t382;
    *(uint64_t*)0x7fff001fed08 = v3305;

    // 0x1424aa484: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t383;
    *(uint8_t*)0x7fff001fecae = t384;
    *(uint8_t*)0x7fff001fecad = t385;
    *(uint8_t*)0x7fff001fecac = t386;
    *(uint8_t*)0x7fff001fecab = t387;
    *(uint8_t*)0x7fff001fecaa = t388;
    *(uint8_t*)0x7fff001feca9 = t389;
    *(uint64_t*)0x7fff001feca8 = v3318;

    // 0x1424aa493: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x47;
    *(uint8_t*)0x7fff001fecbe = 0x11;
    *(uint8_t*)0x7fff001fecbd = 0xd7;
    *(uint8_t*)0x7fff001fecbc = 0xe7;
    *(uint8_t*)0x7fff001fecbb = 0xe8;
    *(uint8_t*)0x7fff001fecba = 0xdf;
    *(uint8_t*)0x7fff001fecb9 = 0x43;
    *(uint64_t*)0x7fff001fecb8 = v3331;

    // 0x1424aa4b6: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3359;

    // 0x1424aa4cd: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v3074;

    // 0x1424aa4e1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xaa4219c5921a75cc;

    // 0x1424aa50e: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3173;

    // 0x1424aa51c: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v3504;

    // 0x1424aa53a: mov qword ptr [rbp - 0xc8], r15
    *(uint64_t*)0x7fff001fed68 = v3534;

    // 0x1424aa548: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3436;

    // 0x1424aa54f: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t390;
    *(uint8_t*)0x7fff001fed9e = t391;
    *(uint8_t*)0x7fff001fed9d = t392;
    *(uint8_t*)0x7fff001fed9c = t393;
    *(uint8_t*)0x7fff001fed9b = t394;
    *(uint8_t*)0x7fff001fed9a = t395;
    *(uint8_t*)0x7fff001fed99 = t396;
    *(uint64_t*)0x7fff001fed98 = v3576;

    // 0x1424aa5b6: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v3709;

    // 0x1424aa5c5: mov ecx, r11d
    *(bytes<0>*)<sym> = t397;

    // 0x1424aa5c8: and ecx, ebx
    *(bytes<0>*)<sym> = t398;

    // 0x1424aa5cd: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = t399;
    *(uint8_t*)0x7fff001fee22 = t400;
    *(uint8_t*)0x7fff001fee21 = t401;
    *(uint32_t*)0x7fff001fee20 = v3735;

    // 0x1424aa5d5: mov ecx, r11d
    *(bytes<0>*)<sym> = t397;

    // 0x1424aa5d8: and ecx, edx
    *(bytes<0>*)<sym> = t402;

    // 0x1424aa5da: add ecx, ecx
    *(bytes<0>*)<sym> = t403;

    // 0x1424aa5dc: add edx, r11d
    *(bytes<0>*)<sym> = t404;

    // 0x1424aa5df: and edx, ebx
    *(bytes<0>*)<sym> = t405;

    // 0x1424aa5e1: neg ecx
    *(bytes<0>*)<sym> = t406;

    // 0x1424aa5e3: lea r9d, [r14 + rcx]
    *(bytes<0>*)<sym> = t407;

    // 0x1424aa5e7: add r9d, 0x2192dd3
    *(bytes<0>*)<sym> = t408;

    // 0x1424aa5ee: and r9d, ebx
    *(bytes<0>*)<sym> = t409;

    // 0x1424aa5f8: mov r13d, eax
    *(bytes<0>*)<sym> = t410;

    // 0x1424aa5fb: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t411;
    *(uint8_t*)0x7fff001fedd6 = t412;
    *(uint8_t*)0x7fff001fedd5 = t413;
    *(uint8_t*)0x7fff001fedd4 = t414;
    *(uint8_t*)0x7fff001fedd3 = t415;
    *(uint8_t*)0x7fff001fedd2 = t416;
    *(uint8_t*)0x7fff001fedd1 = t417;
    *(uint64_t*)0x7fff001fedd0 = v3822;

    // 0x1424aa5ff: and r13d, ebx
    *(bytes<0>*)<sym> = t418;

    // 0x1424aa602: mov dword ptr [rbp - 0x58], r13d
    *(uint8_t*)0x7fff001feddb = t419;
    *(uint8_t*)0x7fff001fedda = t420;
    *(uint8_t*)0x7fff001fedd9 = t421;
    *(uint32_t*)0x7fff001fedd8 = v3843;

    // 0x1424aa60d: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t422;
    *(uint8_t*)0x7fff001feda6 = t423;
    *(uint8_t*)0x7fff001feda5 = t424;
    *(uint8_t*)0x7fff001feda4 = t425;
    *(uint8_t*)0x7fff001feda3 = t426;
    *(uint8_t*)0x7fff001feda2 = t427;
    *(uint8_t*)0x7fff001feda1 = t428;
    *(uint64_t*)0x7fff001feda0 = v3860;

    // 0x1424aa614: mov r14d, ecx
    *(bytes<0>*)<sym> = t429;

    // 0x1424aa617: and r14d, 0x7f8bc84
    *(bytes<0>*)<sym> = t430;

    // 0x1424aa620: cmp r9d, edx
    *(bytes<0>*)<sym> = t431;

    // 0x1424aa627: cmp edx, r8d
    *(bytes<0>*)<sym> = t432;

    // 0x1424aa62a: mov esi, eax
    *(bytes<0>*)<sym> = t410;

    // 0x1424aa62c: adc esi, 0x3fc5e42
    *(bytes<0>*)<sym> = t433;

    // 0x1424aa634: sub edx, r14d
    *(bytes<0>*)<sym> = t434;

    // 0x1424aa637: sub edx, edi
    *(bytes<0>*)<sym> = t435;

    // 0x1424aa643: and r8d, ebx
    *(bytes<0>*)<sym> = t436;

    // 0x1424aa649: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t437;
    *(uint8_t*)0x7fff001fee16 = t438;
    *(uint8_t*)0x7fff001fee15 = t439;
    *(uint8_t*)0x7fff001fee14 = t440;
    *(uint8_t*)0x7fff001fee13 = t441;
    *(uint8_t*)0x7fff001fee12 = t442;
    *(uint8_t*)0x7fff001fee11 = t443;
    *(uint64_t*)0x7fff001fee10 = v3730;

    // 0x1424aa655: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t444;
    *(uint8_t*)0x7fff001fee06 = t445;
    *(uint8_t*)0x7fff001fee05 = t446;
    *(uint8_t*)0x7fff001fee04 = t447;
    *(uint8_t*)0x7fff001fee03 = t448;
    *(uint8_t*)0x7fff001fee02 = t449;
    *(uint8_t*)0x7fff001fee01 = t450;
    *(uint64_t*)0x7fff001fee00 = v3990;

    // 0x1424aa659: mov edx, eax
    *(bytes<0>*)<sym> = t451;

    // 0x1424aa65b: and edx, 0x8c
    *(bytes<0>*)<sym> = t452;

    // 0x1424aa661: and esi, ebx
    *(bytes<0>*)<sym> = t453;

    // 0x1424aa663: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x1424aa66d: cmp r8d, esi
    *(bytes<0>*)<sym> = t454;

    // 0x1424aa674: or r14d, edi
    *(bytes<0>*)<sym> = t455;

    // 0x1424aa677: neg r14d
    *(bytes<0>*)<sym> = t456;

    // 0x1424aa67d: test r14d, 0x7ffffff
    *(bytes<0>*)<sym> = t457;

    // 0x1424aa688: and r8d, edi
    *(bytes<0>*)<sym> = t458;

    // 0x1424aa68b: or r8d, r12d
    *(bytes<0>*)<sym> = t459;

    // 0x1424aa68e: or r8d, edx
    *(bytes<0>*)<sym> = t460;

    // 0x1424aa691: cmp esi, r13d
    *(bytes<0>*)<sym> = t461;

    // 0x1424aa694: mov ecx, r11d
    *(bytes<0>*)<sym> = t462;

    // 0x1424aa69e: sub ecx, r8d
    *(bytes<0>*)<sym> = t463;

    // 0x1424aa6a1: add ecx, 0x46
    *(bytes<0>*)<sym> = t464;

    // 0x1424aa737: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x89;
    *(uint8_t*)0x7fff001fedbe = 0x22;
    *(uint8_t*)0x7fff001fedbd = 0x58;
    *(uint8_t*)0x7fff001fedbc = 0x94;
    *(uint8_t*)0x7fff001fedbb = 0x60;
    *(uint8_t*)0x7fff001fedba = 0x69;
    *(uint8_t*)0x7fff001fedb9 = 0xa9;
    *(uint64_t*)0x7fff001fedb8 = v2944;

    // 0x1424aa73f: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x2b;
    *(uint8_t*)0x7fff001fed06 = 0x25;
    *(uint8_t*)0x7fff001fed05 = 0x3f;
    *(uint8_t*)0x7fff001fed04 = 0x30;
    *(uint8_t*)0x7fff001fed03 = 0xe;
    *(uint8_t*)0x7fff001fed02 = 0xe1;
    *(uint8_t*)0x7fff001fed01 = 0x7c;
    *(uint64_t*)0x7fff001fed00 = v4323;

    // 0x1424aa74c: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xa2;
    *(uint8_t*)0x7fff001fed26 = 0xc6;
    *(uint8_t*)0x7fff001fed25 = 0x24;
    *(uint8_t*)0x7fff001fed24 = 0xb1;
    *(uint8_t*)0x7fff001fed23 = 0x6c;
    *(uint8_t*)0x7fff001fed22 = 0x87;
    *(uint8_t*)0x7fff001fed21 = 0x18;
    *(uint64_t*)0x7fff001fed20 = v4294;

    // 0x1424aa7d7: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424aa7de: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1424aa81b: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424aa822: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1424aa85c: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424aa867: mov dword ptr [rbp - 0xd4], ecx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint32_t*)0x7fff001fed5c = 0x1;

    // 0x1424aa878: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4679;

    // 0x1424aa890: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4703;

    // 0x1424aa8b5: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7fff001fed37 = t465;
    *(uint8_t*)0x7fff001fed36 = t466;
    *(uint8_t*)0x7fff001fed35 = t467;
    *(uint8_t*)0x7fff001fed34 = t468;
    *(uint8_t*)0x7fff001fed33 = t469;
    *(uint8_t*)0x7fff001fed32 = t470;
    *(uint8_t*)0x7fff001fed31 = t471;
    *(uint64_t*)0x7fff001fed30 = v4741;

    // 0x1424aa8bd: mov eax, edx
    *(bytes<0>*)<sym> = t472;

    // 0x1424aa8bf: and eax, 0x29739e5
    *(bytes<0>*)<sym> = t473;

    // 0x1424aa8c4: add eax, eax
    *(bytes<0>*)<sym> = t474;

    // 0x1424aa8c6: lea ecx, [rdx + 0x69739e5]
    *(bytes<0>*)<sym> = t475;

    // 0x1424aa8d1: and ecx, esi
    *(bytes<0>*)<sym> = t476;

    // 0x1424aa8d3: neg eax
    *(bytes<0>*)<sym> = t477;

    // 0x1424aa8d5: add eax, edx
    *(bytes<0>*)<sym> = t478;

    // 0x1424aa8d7: add eax, 0x69739e5
    *(bytes<0>*)<sym> = t479;

    // 0x1424aa8dc: and eax, esi
    *(bytes<0>*)<sym> = t480;

    // 0x1424aa8eb: mov r8d, r14d
    *(bytes<0>*)<sym> = t481;

    // 0x1424aa8ee: and r8d, 0x536f303
    *(bytes<0>*)<sym> = t482;

    // 0x1424aa8f7: cmp eax, ecx
    *(bytes<0>*)<sym> = t483;

    // 0x1424aa8fc: cmp ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t484;

    // 0x1424aa903: mov ecx, r12d
    *(bytes<0>*)<sym> = t485;

    // 0x1424aa906: adc ecx, 0x29b7981
    *(bytes<0>*)<sym> = t486;

    // 0x1424aa90e: sub esi, r8d
    *(bytes<0>*)<sym> = t487;

    // 0x1424aa911: sub esi, edx
    *(bytes<0>*)<sym> = t488;

    // 0x1424aa91d: and r10d, r11d
    *(bytes<0>*)<sym> = t489;

    // 0x1424aa924: and esi, 0x226
    *(bytes<0>*)<sym> = t490;

    // 0x1424aa92a: and ecx, r11d
    *(bytes<0>*)<sym> = t491;

    // 0x1424aa92d: add r8d, edx
    *(bytes<0>*)<sym> = t492;

    // 0x1424aa930: neg r8d
    *(bytes<0>*)<sym> = t493;

    // 0x1424aa936: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = t494;

    // 0x1424aa941: and r11d, edx
    *(bytes<0>*)<sym> = t495;

    // 0x1424aa946: cmp r10d, ecx
    *(bytes<0>*)<sym> = t496;

    // 0x1424aa95d: mov qword ptr [r8 + r10], r9
    *(uint8_t*)0x7fff001fed37 = t497;
    *(uint8_t*)0x7fff001fed36 = t498;
    *(uint8_t*)0x7fff001fed35 = t499;
    *(uint8_t*)0x7fff001fed34 = t500;
    *(uint8_t*)0x7fff001fed33 = t501;
    *(uint8_t*)0x7fff001fed32 = t502;
    *(uint8_t*)0x7fff001fed31 = t503;
    *(uint64_t*)0x7fff001fed30 = v4188;

    // 0x1424aa961: or edx, r11d
    *(bytes<0>*)<sym> = t504;

    // 0x1424aa964: or edx, esi
    *(bytes<0>*)<sym> = t505;

    // 0x1424aa96a: cmp ecx, r11d
    *(bytes<0>*)<sym> = t506;

    // 0x1424aa970: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t507;
    *(uint8_t*)0x7fff001fed2e = t508;
    *(uint8_t*)0x7fff001fed2d = t509;
    *(uint8_t*)0x7fff001fed2c = t510;
    *(uint8_t*)0x7fff001fed2b = t511;
    *(uint8_t*)0x7fff001fed2a = t512;
    *(uint8_t*)0x7fff001fed29 = t513;
    *(uint64_t*)0x7fff001fed28 = v4123;

    // 0x1424aa977: mov ecx, r13d
    *(bytes<0>*)<sym> = t514;

    // 0x1424aa97e: sub ecx, edx
    *(bytes<0>*)<sym> = t515;

    // 0x1424aa980: add ecx, 0x313
    *(bytes<0>*)<sym> = t516;

    // 0x1424aa99a: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x7;
    *(uint8_t*)0x7fff001fed19 = 0xca;
    *(uint64_t*)0x7fff001fed18 = v4732;

    // 0x1424aa9b9: mov qword ptr [rcx + r15], rax
    *(uint64_t*)0x7fff001fed30 = v5132;

    // 0x1424aaa10: mov dword ptr [rdx + rax], ecx
    *(uint32_t*)0x7fff001fed30 = 0x74a6583a;

    // 0x1424aaa6b: mov ecx, edx
    *(bytes<0>*)<sym> = t517;

    // 0x1424aaa6d: and ecx, 0x1b1b988
    *(bytes<0>*)<sym> = t518;

    // 0x1424aaa73: add ecx, ecx
    *(bytes<0>*)<sym> = t519;

    // 0x1424aaa75: lea esi, [rdx + 0x5b1b988]
    *(bytes<0>*)<sym> = t520;

    // 0x1424aaa80: and esi, edi
    *(bytes<0>*)<sym> = t521;

    // 0x1424aaa82: neg ecx
    *(bytes<0>*)<sym> = t522;

    // 0x1424aaa84: add ecx, edx
    *(bytes<0>*)<sym> = t523;

    // 0x1424aaa86: add ecx, 0x5b1b988
    *(bytes<0>*)<sym> = t524;

    // 0x1424aaa8c: and ecx, edi
    *(bytes<0>*)<sym> = t525;

    // 0x1424aaa94: mov edi, r14d
    *(bytes<0>*)<sym> = t481;

    // 0x1424aaa97: and edi, 0x1de56c7
    *(bytes<0>*)<sym> = t526;

    // 0x1424aaa9f: cmp ecx, esi
    *(bytes<0>*)<sym> = t527;

    // 0x1424aaaa4: cmp esi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t528;

    // 0x1424aaaa7: mov esi, r12d
    *(bytes<0>*)<sym> = t485;

    // 0x1424aaaaa: adc esi, 0x4ef2b63
    *(bytes<0>*)<sym> = t529;

    // 0x1424aaab3: sub r8d, edi
    *(bytes<0>*)<sym> = t530;

    // 0x1424aaab6: sub r8d, edx
    *(bytes<0>*)<sym> = t531;

    // 0x1424aaac3: and ebx, r9d
    *(bytes<0>*)<sym> = t532;

    // 0x1424aaaca: and r8d, 0x239
    *(bytes<0>*)<sym> = t533;

    // 0x1424aaad1: and esi, r9d
    *(bytes<0>*)<sym> = t534;

    // 0x1424aaad7: cmp ebx, esi
    *(bytes<0>*)<sym> = t535;

    // 0x1424aaadf: add edi, edx
    *(bytes<0>*)<sym> = t536;

    // 0x1424aaae4: and ebx, edx
    *(bytes<0>*)<sym> = t537;

    // 0x1424aaae6: or ebx, r9d
    *(bytes<0>*)<sym> = t538;

    // 0x1424aaae9: add ebx, r8d
    *(bytes<0>*)<sym> = t539;

    // 0x1424aaaec: cmp esi, r11d
    *(bytes<0>*)<sym> = t540;

    // 0x1424aaaef: mov edx, r13d
    *(bytes<0>*)<sym> = t514;

    // 0x1424aaaf6: sub edx, ebx
    *(bytes<0>*)<sym> = t541;

    // 0x1424aab19: add edx, 0x31c
    *(bytes<0>*)<sym> = t542;

    // 0x1424aab3e: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fed37 = 0xea;
    *(uint8_t*)0x7fff001fed36 = 0x96;
    *(uint8_t*)0x7fff001fed35 = 0x4a;
    *(uint8_t*)0x7fff001fed34 = 0x1e;
    *(uint8_t*)0x7fff001fed33 = 0x94;
    *(uint8_t*)0x7fff001fed32 = 0x8d;
    *(uint8_t*)0x7fff001fed31 = 0xd8;
    *(uint64_t*)0x7fff001fed30 = v5661;

    // 0x1424aac34: mov edx, edi
    *(bytes<0>*)<sym> = t543;

    // 0x1424aac36: and edx, esi
    *(bytes<0>*)<sym> = t544;

    // 0x1424aac38: add edx, edx
    *(bytes<0>*)<sym> = t545;

    // 0x1424aac3a: add esi, edi
    *(bytes<0>*)<sym> = t546;

    // 0x1424aac3c: neg edx
    *(bytes<0>*)<sym> = t547;

    // 0x1424aac3e: lea r15d, [rdi + rdx]
    *(bytes<0>*)<sym> = t548;

    // 0x1424aac42: add r15d, 0x1cb9048
    *(bytes<0>*)<sym> = t549;

    // 0x1424aac52: and esi, edx
    *(bytes<0>*)<sym> = t550;

    // 0x1424aac54: and r15d, edx
    *(bytes<0>*)<sym> = t551;

    // 0x1424aac5c: and r14d, 0x18d3d90
    *(bytes<0>*)<sym> = t552;

    // 0x1424aac65: cmp r15d, esi
    *(bytes<0>*)<sym> = t553;

    // 0x1424aac6b: cmp esi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t554;

    // 0x1424aac72: adc edi, 0xc69ec8
    *(bytes<0>*)<sym> = t555;

    // 0x1424aac7d: sub esi, r14d
    *(bytes<0>*)<sym> = t556;

    // 0x1424aac80: sub esi, edx
    *(bytes<0>*)<sym> = t557;

    // 0x1424aac8b: and edi, ebx
    *(bytes<0>*)<sym> = t558;

    // 0x1424aac8d: and r11d, ebx
    *(bytes<0>*)<sym> = t559;

    // 0x1424aac94: and ebx, 0x2e
    *(bytes<0>*)<sym> = t560;

    // 0x1424aac99: cmp edi, r11d
    *(bytes<0>*)<sym> = t561;

    // 0x1424aaca2: or r14d, edx
    *(bytes<0>*)<sym> = t562;

    // 0x1424aaca9: and edi, edx
    *(bytes<0>*)<sym> = t563;

    // 0x1424aacab: or edi, esi
    *(bytes<0>*)<sym> = t564;

    // 0x1424aacad: or edi, ebx
    *(bytes<0>*)<sym> = t565;

    // 0x1424aacaf: cmp r11d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t566;

    // 0x1424aacbe: sub edx, edi
    *(bytes<0>*)<sym> = t567;

    // 0x1424aacd0: add edx, 0x17
    *(bytes<0>*)<sym> = t568;

    // 0x1424aacda: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t569;
    *(uint8_t*)0x7fff001fedc6 = t570;
    *(uint8_t*)0x7fff001fedc5 = t571;
    *(uint8_t*)0x7fff001fedc4 = t572;
    *(uint8_t*)0x7fff001fedc3 = t573;
    *(uint8_t*)0x7fff001fedc2 = t574;
    *(uint8_t*)0x7fff001fedc1 = t575;
    *(uint64_t*)0x7fff001fedc0 = v6233;

    // 0x1424aae72: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x94db0d4f22766868;

    // 0x1424aaeab: mov qword ptr [rcx + r8], rdi
    *(uint8_t*)0x7fff001ff00f = v1039;
    *(uint8_t*)0x7fff001ff00e = v1037;
    *(uint8_t*)0x7fff001ff00d = v1035;
    *(uint8_t*)0x7fff001ff00c = v1033;
    *(uint8_t*)0x7fff001ff00b = v1031;
    *(uint8_t*)0x7fff001ff00a = v1029;
    *(uint8_t*)0x7fff001ff009 = v1027;
    *(uint64_t*)0x7fff001ff008 = v6281;

    // 0x1424aaeb2: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6770;

    // 0x1424aaf4e: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6954;

    // 0x1424aaf73: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = v1039;
    *(uint8_t*)0x7fff001fedce = v1037;
    *(uint8_t*)0x7fff001fedcd = v1035;
    *(uint8_t*)0x7fff001fedcc = v1033;
    *(uint8_t*)0x7fff001fedcb = v1031;
    *(uint8_t*)0x7fff001fedca = v1029;
    *(uint8_t*)0x7fff001fedc9 = v1027;
    *(uint64_t*)0x7fff001fedc8 = v6251;

    // 0x1424aafac: cmp r14, rcx
    *(bytes<0>*)<sym> = t576;

    // 0x1424aafdc: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7130;

    // 0x1424ab098: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x33;
    *(uint8_t*)0x7fff001fedd6 = 0x85;
    *(uint8_t*)0x7fff001fedd5 = 0x98;
    *(uint8_t*)0x7fff001fedd4 = 0x15;
    *(uint8_t*)0x7fff001fedd3 = 0x62;
    *(uint8_t*)0x7fff001fedd2 = 0x9e;
    *(uint8_t*)0x7fff001fedd1 = 0x97;
    *(uint64_t*)0x7fff001fedd0 = v7357;

    // 0x1424ab0b6: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x89;
    *(uint8_t*)0x7fff001fedde = 0xc1;
    *(uint8_t*)0x7fff001feddd = 0x34;
    *(uint8_t*)0x7fff001feddc = 0xb1;
    *(uint8_t*)0x7fff001feddb = 0xc9;
    *(uint8_t*)0x7fff001fedda = 0x3c;
    *(uint8_t*)0x7fff001fedd9 = 0x3e;
    *(uint64_t*)0x7fff001fedd8 = v7397;

    // 0x1424ab0f9: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x8a;
    *(uint8_t*)0x7fff001fed96 = 0x8f;
    *(uint8_t*)0x7fff001fed95 = 0x46;
    *(uint8_t*)0x7fff001fed94 = 0xdf;
    *(uint8_t*)0x7fff001fed93 = 0xf6;
    *(uint8_t*)0x7fff001fed92 = 0xdb;
    *(uint8_t*)0x7fff001fed91 = 0x6;
    *(uint64_t*)0x7fff001fed90 = v7477;

    // 0x1424ab11d: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7520;

    // 0x1424ab256: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7881;

    // 0x1424ab272: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x94;
    *(uint8_t*)0x7fff001fedaa = 0x8d;
    *(uint8_t*)0x7fff001feda9 = 0xd8;
    *(uint64_t*)0x7fff001feda8 = v7562;

    // 0x1424ab2aa: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3376e164d5ec7736;

    // 0x1424ab320: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x24;
    *(uint8_t*)0x7fff001feda6 = 0xea;
    *(uint8_t*)0x7fff001feda5 = 0xb6;
    *(uint8_t*)0x7fff001feda4 = 0xd3;
    *(uint8_t*)0x7fff001feda3 = 0xe5;
    *(uint8_t*)0x7fff001feda2 = 0x9c;
    *(uint8_t*)0x7fff001feda1 = 0xed;
    *(uint64_t*)0x7fff001feda0 = v8143;

    // 0x1424ab386: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8227;

    // 0x1424ab3a2: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t577;
    *(uint8_t*)0x7fff001fed7e = t578;
    *(uint8_t*)0x7fff001fed7d = t579;
    *(uint8_t*)0x7fff001fed7c = t580;
    *(uint8_t*)0x7fff001fed7b = t581;
    *(uint8_t*)0x7fff001fed7a = t582;
    *(uint8_t*)0x7fff001fed79 = t583;
    *(uint64_t*)0x7fff001fed78 = v8314;

    // 0x1424ab3fe: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8414;

    // 0x1424ab409: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t584;
    *(uint8_t*)0x7fff001fed76 = t585;
    *(uint8_t*)0x7fff001fed75 = t586;
    *(uint8_t*)0x7fff001fed74 = t587;
    *(uint8_t*)0x7fff001fed73 = t588;
    *(uint8_t*)0x7fff001fed72 = t589;
    *(uint8_t*)0x7fff001fed71 = t590;
    *(uint64_t*)0x7fff001fed70 = v8436;

    // 0x1424ab429: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x60;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x4;
    *(uint64_t*)0x7fff001fede0 = v8467;

    // 0x1424ab468: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8538;

    // 0x1424ab46f: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8557;

    // 0x1424ab4d5: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8046;

    // 0x1424ab5d8: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t591;
    *(uint8_t*)0x7fff001fed66 = t592;
    *(uint8_t*)0x7fff001fed65 = t593;
    *(uint8_t*)0x7fff001fed64 = t594;
    *(uint8_t*)0x7fff001fed63 = t595;
    *(uint8_t*)0x7fff001fed62 = t596;
    *(uint8_t*)0x7fff001fed61 = t597;
    *(uint64_t*)0x7fff001fed60 = v8986;

    // 0x1424ab633: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t598;
    *(uint8_t*)0x7fff001fed6e = t599;
    *(uint8_t*)0x7fff001fed6d = t600;
    *(uint8_t*)0x7fff001fed6c = t601;
    *(uint8_t*)0x7fff001fed6b = t602;
    *(uint8_t*)0x7fff001fed6a = t603;
    *(uint8_t*)0x7fff001fed69 = t604;
    *(uint64_t*)0x7fff001fed68 = v9095;

    // 0x1424ab67a: cmp r8d, eax
    *(bytes<0>*)<sym> = 0xfffe0001;

    // 0x1424ab683: cmp esi, eax
    *(bytes<0>*)<sym> = 0xe6980001;

    // 0x1424ab6b4: cmp eax, r13d
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1424ab6c9: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424ab6da: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = 0x24;
    *(uint8_t*)0x7fff001fee46 = 0xea;
    *(uint8_t*)0x7fff001fee45 = 0xb6;
    *(uint8_t*)0x7fff001fee44 = 0xd3;
    *(uint8_t*)0x7fff001fee43 = 0xe5;
    *(uint8_t*)0x7fff001fee42 = 0x9c;
    *(uint8_t*)0x7fff001fee41 = 0xed;
    *(uint64_t*)0x7fff001fee40 = v9344;

    // 0x1424ab6e5: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t605;
    *(uint8_t*)0x7fff001fee4e = t606;
    *(uint8_t*)0x7fff001fee4d = t607;
    *(uint8_t*)0x7fff001fee4c = t608;
    *(uint8_t*)0x7fff001fee4b = t609;
    *(uint8_t*)0x7fff001fee4a = t610;
    *(uint8_t*)0x7fff001fee49 = t611;
    *(uint64_t*)0x7fff001fee48 = v9357;

    // 0x1424ab6f1: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t612;
    *(uint8_t*)0x7fff001fee76 = t613;
    *(uint8_t*)0x7fff001fee75 = t614;
    *(uint8_t*)0x7fff001fee74 = t615;
    *(uint8_t*)0x7fff001fee73 = t616;
    *(uint8_t*)0x7fff001fee72 = t617;
    *(uint8_t*)0x7fff001fee71 = t618;
    *(uint64_t*)0x7fff001fee70 = v9370;

    // 0x1424ab6fa: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v9383;

    // 0x1424ab703: mov qword ptr [r12 + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v9396;

    // 0x1424ab70f: mov qword ptr [r12 + 0x70], rax
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v9409;

    // 0x1424ab714: mov qword ptr [r12 + 0xb0], r15
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v8707;

    // 0x1424ab71c: mov qword ptr [r12 + 0xb8], r9
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v8715;

    // 0x1424ab724: mov qword ptr [r12 + 0xd8], rdi
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v8782;

    // 0x1424ab72c: mov qword ptr [r12 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v8790;

    // 0x1424ab734: mov qword ptr [r12 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t619;
    *(uint8_t*)0x7fff001fef2e = t620;
    *(uint8_t*)0x7fff001fef2d = t621;
    *(uint8_t*)0x7fff001fef2c = t622;
    *(uint8_t*)0x7fff001fef2b = t623;
    *(uint8_t*)0x7fff001fef2a = t624;
    *(uint8_t*)0x7fff001fef29 = t625;
    *(uint64_t*)0x7fff001fef28 = v8898;

    // 0x1424ab73c: mov qword ptr [r12 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8962;

    // 0x1424ab74b: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t626;
    *(uint8_t*)0x7fff001fef3e = t627;
    *(uint8_t*)0x7fff001fef3d = t628;
    *(uint8_t*)0x7fff001fef3c = t629;
    *(uint8_t*)0x7fff001fef3b = t630;
    *(uint8_t*)0x7fff001fef3a = t631;
    *(uint8_t*)0x7fff001fef39 = t632;
    *(uint64_t*)0x7fff001fef38 = v9488;

    // 0x1424ab753: mov qword ptr [r12 + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t633;
    *(uint8_t*)0x7fff001fef46 = t634;
    *(uint8_t*)0x7fff001fef45 = t635;
    *(uint8_t*)0x7fff001fef44 = t636;
    *(uint8_t*)0x7fff001fef43 = t637;
    *(uint8_t*)0x7fff001fef42 = t638;
    *(uint8_t*)0x7fff001fef41 = t639;
    *(uint64_t*)0x7fff001fef40 = v9071;

    // 0x1424ab762: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t640;
    *(uint8_t*)0x7fff001fef66 = t641;
    *(uint8_t*)0x7fff001fef65 = t642;
    *(uint8_t*)0x7fff001fef64 = t643;
    *(uint8_t*)0x7fff001fef63 = t644;
    *(uint8_t*)0x7fff001fef62 = t645;
    *(uint8_t*)0x7fff001fef61 = t646;
    *(uint64_t*)0x7fff001fef60 = v9512;

    // 0x1424ab798: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t647;
    *(uint8_t*)0x7fff001fefb6 = t648;
    *(uint8_t*)0x7fff001fefb5 = t649;
    *(uint8_t*)0x7fff001fefb4 = t650;
    *(uint8_t*)0x7fff001fefb3 = t651;
    *(uint8_t*)0x7fff001fefb2 = t652;
    *(uint8_t*)0x7fff001fefb1 = t653;
    *(uint64_t*)0x7fff001fefb0 = v9580;

    // 0x1424ab7b1: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x9a;
    *(uint8_t*)0x7fff001fefde = 0xae;
    *(uint8_t*)0x7fff001fefdd = 0x20;
    *(uint8_t*)0x7fff001fefdc = 0xd;
    *(uint8_t*)0x7fff001fefdb = 0xaa;
    *(uint8_t*)0x7fff001fefda = 0xd7;
    *(uint8_t*)0x7fff001fefd9 = 0xaf;
    *(uint64_t*)0x7fff001fefd8 = v9601;

    // 0x1403d16e7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x16;
    *(uint64_t*)0x7fff001fee38 = 0x1403d16ec;

    // 0x1403d16f4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x16;
    *(uint64_t*)0x7fff001feff8 = 0x1403d16f8;

    // 0x145e: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
