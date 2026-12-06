# Devirtualized pseudocode — chain bdll_18039c324

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039c324` |
| seed | `0x4d9c10e574869c25` |
| insns_emulated | `2958` |
| expected_insns | `825` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x371f807e272d0066` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 832 |
| raw mem_writes | 5098 |
| stmts after lifting | 1944 |
| constant-only writes before fold | 956 |
| constant-only writes after fold  | 956 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 451 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.71 |

## Final register state (meta.final_regs)

```
   rax = 0x738e89063da4688c
   rcx = 0x8e55b5839fe5d653
   rdx = 0xb00c82fe580f14f8
   r12 = 0xb52c1478db32e88e
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0x371f807e272d0068
```

## CSE common sub-expressions

```
    t1 = (v2800 - v2794)
    t2 = (v2872 ^ v2870)
    t3 = (v2874 * v2870)
    t4 = (v2885 >> 0x3c)
    t5 = (v2894 >> 0x20)
    t6 = (v2896 >> (zext<64>(extract<7:0>(v2887)) & 0x3f))
    t7 = (v2903 ^ v2881)
    t8 = (v2914 * v2870)
    t9 = (v2927 ^ v2925)
   t10 = (v2929 * v2925)
   t11 = (v2940 >> 0x3c)
   t12 = (v2949 >> 0x20)
   t13 = (v2951 >> (zext<64>(extract<7:0>(v2942)) & 0x3f))
   t14 = (v2958 ^ v2936)
   t15 = (v2965 * v2925)
   t16 = (v2972 ^ v2921)
   t17 = (v2983 ^ v2976)
   t18 = (v2994 ^ v2992)
   t19 = (v2996 * v2992)
   t20 = (v3007 >> 0x3c)
   t21 = (v3016 >> 0x20)
   t22 = (v3018 >> (zext<64>(extract<7:0>(v3009)) & 0x3f))
   t23 = (v3025 ^ v3003)
   t24 = (v3032 * v2992)
   t25 = (v3039 ^ v2921)
   t26 = (v3050 ^ v3043)
   t27 = (v3052 | v2985)
   t28 = concat(0x0, ((v3071 == 1) ? 0x1 : 0x0))
   t29 = (v3077 ^ v3075)
   t30 = (v3079 * v3075)
   t31 = (v3090 >> 0x3c)
   t32 = (v3099 >> 0x20)
   t33 = (v3101 >> (zext<64>(extract<7:0>(v3092)) & 0x3f))
   t34 = (v3108 ^ v3086)
   t35 = (v3115 * v3075)
   t36 = (v3122 ^ v2921)
   t37 = concat(0x0, ((v3141 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3149)
   t39 = (v3229 * v3157)
   t40 = (v3231 + v2234)
   t41 = (v3388 - v3347)
   t42 = (v3585 - v2792)
   t43 = (v3600 + v3592)
   t44 = (v3319 - v3390)
   t45 = (v3619 + v3612)
   t46 = (v3635 + v3627)
   t47 = (v2792 ^ v3761)
   t48 = (v3763 * v3761)
   t49 = (v3774 >> 0x3c)
   t50 = (v3783 >> 0x20)
   t51 = (v3785 >> (zext<64>(extract<7:0>(v3776)) & 0x3f))
   t52 = (v3792 ^ v3770)
   t53 = (v3799 * v3761)
   t54 = (v3806 ^ v2921)
   t55 = (v3834 ^ v3830)
   t56 = (v3836 * v3830)
   t57 = (v3847 >> 0x3c)
   t58 = (v3856 >> 0x20)
   t59 = (v3858 >> (zext<64>(extract<7:0>(v3849)) & 0x3f))
   t60 = (v3865 ^ v3843)
   t61 = (v3881 ^ v3879)
   t62 = (v3883 * v3879)
   t63 = (v3894 >> 0x3c)
   t64 = (v3903 >> 0x20)
   t65 = (v3905 >> (zext<64>(extract<7:0>(v3896)) & 0x3f))
   t66 = (v3872 * v3830)
   t67 = (v3912 ^ v3890)
   t68 = (v3923 * v3879)
   t69 = (v3919 ^ v3930)
   t70 = (v3943 ^ v3941)
   t71 = (v3945 * v3941)
   t72 = (v3956 >> 0x3c)
   t73 = (v3965 >> 0x20)
   t74 = (v3967 >> (zext<64>(extract<7:0>(v3958)) & 0x3f))
   t75 = (v3981 ^ v3934)
   t76 = (v3974 ^ v3952)
   t77 = (v3990 * v3941)
   t78 = (v3997 ^ v3930)
   t79 = (v4008 ^ v4001)
   t80 = (v4010 | v3983)
   t81 = (v4026 ^ v4024)
   t82 = (v4030 * v4024)
   t83 = (v4041 >> 0x3c)
   t84 = (v4050 >> 0x20)
   t85 = (v4052 >> (zext<64>(extract<7:0>(v4043)) & 0x3f))
   t86 = (v4059 ^ v4037)
   t87 = (v4066 * v4024)
   t88 = (v4073 ^ v3930)
   t89 = (v4084 ^ v4077)
   t90 = (v4115 + v3817)
   t91 = (v4117 * v3150)
   t92 = (v4138 - v4125)
   t93 = (v4086 | v4017)
   t94 = concat(0x0, ((v4170 == 1) ? 0x1 : 0x0))
   t95 = (v4215 ^ v4213)
   t96 = (v4217 * v4213)
   t97 = (v4228 >> 0x3c)
   t98 = (v4237 >> 0x20)
   t99 = (v4239 >> (zext<64>(extract<7:0>(v4230)) & 0x3f))
  t100 = (v4246 ^ v4224)
  t101 = (v4253 * v4213)
  t102 = (v4260 ^ v3930)
  t103 = (v4264 - v4271)
  t104 = (v4287 + v4279)
  t105 = (v4505 - v4301)
  t106 = (v4704 - v4301)
  t107 = (v4769 + v4719)
  t108 = (v4975 - v4967)
  t109 = (v5153 - v4301)
  t110 = (v5192 + v5184)
  t111 = (v4967 + v3254)
  t112 = (v5218 + v5210)
  t113 = (v5271 * v5273)
  t114 = (v5275 + v5293)
  t115 = (v5301 * v3150)
  t116 = (v5264 + v5309)
  t117 = (v5321 - v5313)
  t118 = (v5331 + v5323)
  t119 = (v5273 - v5281)
  t120 = (v5345 - v5309)
  t121 = (v5361 + v5289)
  t122 = (v5379 - v5309)
  t123 = (v5309 + v5281)
  t124 = (v5489 + v5481)
  t125 = zext<?>(v5533)
  t126 = zext<?>(v5536)
  t127 = zext<?>(v5544)
  t128 = zext<?>(v5553)
  t129 = zext<?>(v5558)
  t130 = zext<?>(v5566)
  t131 = zext<?>(v5575)
  t132 = zext<?>(v5578)
  t133 = zext<?>(v5587)
  t134 = (v5595 >> 0x19)
  t135 = (v5604 >> 0x18)
  t136 = zext<?>(v5613)
  t137 = concat(0x0, ((v5630 == 1) ? 0x1 : 0x0))
  t138 = concat(0x0, (((~(v5647) & ~(v5651)) == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v5655)
  t140 = zext<?>(v5666)
  t141 = zext<?>(v5671)
  t142 = zext<?>(v5679)
  t143 = zext<?>(v5688)
  t144 = zext<?>(v5699)
  t145 = (v5689 << 0x19)
  t146 = (v5707 | v5588)
  t147 = (v5721 >> 0x32)
  t148 = (v5531 >> 0x31)
  t149 = zext<?>(v5737)
  t150 = concat(0x0, ((v5754 == 1) ? 0x1 : 0x0))
  t151 = concat(0x0, ((v5774 == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v5778)
  t153 = zext<?>(v5786)
  t154 = concat(0x0, (((~(v5803) & ~(v5807)) == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v5844)
  t156 = concat(0x0, ((v5850 == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v5854)
  t158 = zext<?>(v5862)
  t159 = zext<?>(v5870)
  t160 = zext<?>(v5879)
  t161 = zext<?>(v5888)
  t162 = (v5897 & v5714)
  t163 = zext<?>(v5906)
  t164 = (v5907 << 0x32)
  t165 = (v5899 | v5915)
  t166 = (v5929 - v5922)
  t167 = (v5939 * v5941)
  t168 = (v5922 + v5943)
  t169 = (v5955 - v5947)
  t170 = (v5931 - v5971)
  t171 = (v6002 - v5947)
  t172 = (v6004 + v5993)
  t173 = (v6052 + v6044)
  t174 = (v6146 - v6000)
  t175 = (v6150 - v6158)
  t176 = (v6190 * v6182)
  t177 = (v6148 - v6196)
  t178 = (v6138 + v6204)
  t179 = (v6182 - v6224)
  t180 = -(v6196)
  t181 = (v6333 * v5941)
  t182 = (v6335 * v6345)
  t183 = (v6359 - v6353)
  t184 = (v6345 - v6353)
  t185 = concat(0x0, ((v4170 == 0) ? 0x1 : 0x0))
  t186 = concat(0x0, (((v4170 == 0) ? 0x1 : 0x0) | 0x1))
  t187 = concat(0x0, ((((v4170 == 0) ? 0x1 : 0x0) | 0x1) & 0x57))
  t188 = zext<?>(v6525)
  t189 = zext<?>(v6575)
  t190 = (v6594 * v6587)
  t191 = (v6600 + v6596)
  t192 = (v6602 * v3334)
  t193 = (v6625 + v6160)
  t194 = (v6648 + v6642)
  t195 = (v6675 - v6677)
  t196 = (v6677 + v3254)
  t197 = (v6697 + v6695)
  t198 = (v6732 + v6337)
  t199 = (v6754 + v6746)
  t200 = (v6776 + v6768)
  t201 = (v6798 + v6790)
  t202 = (v6820 + v6812)
  t203 = (v6842 + v6834)
  t204 = (v6904 + v6896)
  t205 = (v6906 + v5243)
  t206 = zext<?>(v7112)
  t207 = (v7119 * v7117)
  t208 = (v7125 >> 0x20)
  t209 = (v7134 >> 0x3c)
  t210 = (v7127 >> (zext<64>(extract<7:0>(v7136)) & 0x3f))
  t211 = (v7143 ^ v7121)
  t212 = (v7150 * v7117)
  t213 = (v7157 ^ v7115)
  t214 = (v7168 * v7161)
  t215 = (v7174 ^ v7115)
  t216 = (v7176 ^ v7170)
  t217 = (v7190 * v7161)
  t218 = (v7196 ^ v7192)
  t219 = (v7205 * v7161)
  t220 = (v7211 - v7207)
  t221 = extract<63:56>(v2059)
  t222 = extract<55:48>(v2059)
  t223 = extract<47:40>(v2059)
  t224 = extract<39:32>(v2059)
  t225 = extract<31:24>(v2059)
  t226 = extract<23:16>(v2059)
  t227 = extract<15:8>(v2059)
  t228 = extract<63:56>(v2050)
  t229 = extract<55:48>(v2050)
  t230 = extract<47:40>(v2050)
  t231 = extract<39:32>(v2050)
  t232 = extract<31:24>(v2050)
  t233 = extract<23:16>(v2050)
  t234 = extract<15:8>(v2050)
  t235 = extract<63:56>(v2056)
  t236 = extract<55:48>(v2056)
  t237 = extract<47:40>(v2056)
  t238 = extract<39:32>(v2056)
  t239 = extract<31:24>(v2056)
  t240 = extract<23:16>(v2056)
  t241 = extract<15:8>(v2056)
  t242 = extract<63:56>(v2048)
  t243 = extract<55:48>(v2048)
  t244 = extract<47:40>(v2048)
  t245 = extract<39:32>(v2048)
  t246 = extract<31:24>(v2048)
  t247 = extract<23:16>(v2048)
  t248 = extract<15:8>(v2048)
  t249 = extract<63:56>(v2049)
  t250 = extract<55:48>(v2049)
  t251 = extract<47:40>(v2049)
  t252 = extract<39:32>(v2049)
  t253 = extract<31:24>(v2049)
  t254 = extract<23:16>(v2049)
  t255 = extract<15:8>(v2049)
  t256 = extract<63:56>(v2055)
  t257 = extract<55:48>(v2055)
  t258 = extract<47:40>(v2055)
  t259 = extract<39:32>(v2055)
  t260 = extract<31:24>(v2055)
  t261 = extract<23:16>(v2055)
  t262 = extract<15:8>(v2055)
  t263 = extract<63:56>(v2054)
  t264 = extract<55:48>(v2054)
  t265 = extract<47:40>(v2054)
  t266 = extract<39:32>(v2054)
  t267 = extract<31:24>(v2054)
  t268 = extract<23:16>(v2054)
  t269 = extract<15:8>(v2054)
  t270 = extract<63:56>(v2051)
  t271 = extract<55:48>(v2051)
  t272 = extract<47:40>(v2051)
  t273 = extract<39:32>(v2051)
  t274 = extract<31:24>(v2051)
  t275 = extract<23:16>(v2051)
  t276 = extract<15:8>(v2051)
  t277 = extract<63:56>(v2247)
  t278 = extract<55:48>(v2247)
  t279 = extract<47:40>(v2247)
  t280 = extract<39:32>(v2247)
  t281 = extract<31:24>(v2247)
  t282 = extract<23:16>(v2247)
  t283 = extract<15:8>(v2247)
  t284 = extract<63:56>(v2058)
  t285 = extract<55:48>(v2058)
  t286 = extract<47:40>(v2058)
  t287 = extract<39:32>(v2058)
  t288 = extract<31:24>(v2058)
  t289 = extract<23:16>(v2058)
  t290 = extract<15:8>(v2058)
  t291 = extract<63:56>(v2053)
  t292 = extract<55:48>(v2053)
  t293 = extract<47:40>(v2053)
  t294 = extract<39:32>(v2053)
  t295 = extract<31:24>(v2053)
  t296 = extract<23:16>(v2053)
  t297 = extract<15:8>(v2053)
  t298 = extract<63:56>(v2057)
  t299 = extract<55:48>(v2057)
  t300 = extract<47:40>(v2057)
  t301 = extract<39:32>(v2057)
  t302 = extract<31:24>(v2057)
  t303 = extract<23:16>(v2057)
  t304 = extract<15:8>(v2057)
  t305 = extract<63:56>(v2794)
  t306 = extract<55:48>(v2794)
  t307 = extract<47:40>(v2794)
  t308 = extract<39:32>(v2794)
  t309 = extract<31:24>(v2794)
  t310 = extract<23:16>(v2794)
  t311 = extract<15:8>(v2794)
  t312 = (v3126 - v3133)
  t313 = (extract<31:0>(v3147) & extract<31:0>(v3073))
  t314 = extract<63:56>(v3150)
  t315 = extract<55:48>(v3150)
  t316 = extract<47:40>(v3150)
  t317 = extract<39:32>(v3150)
  t318 = extract<31:24>(v3149)
  t319 = extract<23:16>(v3149)
  t320 = extract<15:8>(v3149)
  t321 = extract<63:56>(v3235)
  t322 = extract<55:48>(v3235)
  t323 = extract<47:40>(v3235)
  t324 = extract<39:32>(v3235)
  t325 = extract<31:24>(v3235)
  t326 = extract<23:16>(v3235)
  t327 = extract<15:8>(v3235)
  t328 = extract<63:56>(v3267)
  t329 = extract<55:48>(v3267)
  t330 = extract<47:40>(v3267)
  t331 = extract<39:32>(v3267)
  t332 = extract<31:24>(v3267)
  t333 = extract<23:16>(v3267)
  t334 = extract<15:8>(v3267)
  t335 = extract<63:56>(v3280)
  t336 = extract<55:48>(v3280)
  t337 = extract<47:40>(v3280)
  t338 = extract<39:32>(v3280)
  t339 = extract<31:24>(v3280)
  t340 = extract<23:16>(v3280)
  t341 = extract<15:8>(v3280)
  t342 = extract<63:56>(v3293)
  t343 = extract<55:48>(v3293)
  t344 = extract<47:40>(v3293)
  t345 = extract<39:32>(v3293)
  t346 = extract<31:24>(v3293)
  t347 = extract<23:16>(v3293)
  t348 = extract<15:8>(v3293)
  t349 = extract<63:56>(v3306)
  t350 = extract<55:48>(v3306)
  t351 = extract<47:40>(v3306)
  t352 = extract<39:32>(v3306)
  t353 = extract<31:24>(v3306)
  t354 = extract<23:16>(v3306)
  t355 = extract<15:8>(v3306)
  t356 = extract<63:56>(v3321)
  t357 = extract<55:48>(v3321)
  t358 = extract<47:40>(v3321)
  t359 = extract<39:32>(v3321)
  t360 = extract<31:24>(v3321)
  t361 = extract<23:16>(v3321)
  t362 = extract<15:8>(v3321)
  t363 = extract<63:56>(v3319)
  t364 = extract<55:48>(v3319)
  t365 = extract<47:40>(v3319)
  t366 = extract<39:32>(v3319)
  t367 = extract<31:24>(v3319)
  t368 = extract<23:16>(v3319)
  t369 = extract<15:8>(v3319)
  t370 = extract<63:56>(v3347)
  t371 = extract<55:48>(v3347)
  t372 = extract<47:40>(v3347)
  t373 = extract<39:32>(v3347)
  t374 = extract<31:24>(v3347)
  t375 = extract<23:16>(v3347)
  t376 = extract<15:8>(v3347)
  t377 = extract<63:56>(v3710)
  t378 = extract<55:48>(v3710)
  t379 = extract<47:40>(v3710)
  t380 = extract<39:32>(v3710)
  t381 = extract<31:24>(v3710)
  t382 = extract<23:16>(v3710)
  t383 = extract<15:8>(v3710)
  t384 = extract<63:56>(v3810)
  t385 = extract<55:48>(v3810)
  t386 = extract<47:40>(v3810)
  t387 = extract<39:32>(v3810)
  t388 = extract<31:24>(v3810)
  t389 = extract<23:16>(v3810)
  t390 = extract<15:8>(v3810)
  t391 = ((v4170 == 0) ? 0x1 : 0x0)
  t392 = extract<63:56>(v5243)
  t393 = extract<55:48>(v5243)
  t394 = extract<47:40>(v5243)
  t395 = extract<39:32>(v5243)
  t396 = extract<31:24>(v5243)
  t397 = extract<23:16>(v5243)
  t398 = extract<15:8>(v5243)
  t399 = extract<31:0>(v5531)
  t400 = (v5533 & 0x2fc5d5)
  t401 = (v5536 + v5536)
  t402 = extract<31:0>((v5531 + v5529))
  t403 = (v5553 & 0x1ffffff)
  t404 = -(v5544)
  t405 = extract<31:0>((v5531 + v5567))
  t406 = (v5575 + 0x2fc5d5)
  t407 = (v5578 & 0x1ffffff)
  t408 = (extract<31:0>(v5606) & 0x4ddf56)
  t409 = (v5558 - 0x2fc5d5)
  t410 = (v5587 - v5558)
  t411 = (extract<31:0>(v5597) + extract<31:0>(v5636))
  t412 = extract<31:0>((v5656 + v5664))
  t413 = (v5666 & 0x1ffffff)
  t414 = (v5666 - v5613)
  t415 = (v5679 - extract<31:0>(v5653))
  t416 = (v5688 & 0x1ffffff)
  t417 = (extract<31:0>(v5730) & 0x15fd)
  t418 = (v5671 - 0x126efab)
  t419 = (v5655 & 0x1ffffff)
  t420 = (extract<31:0>(v5776) & extract<31:0>(v5636))
  t421 = (v5778 | extract<31:0>(v5760))
  t422 = (v5699 - v5671)
  t423 = extract<63:56>(v5811)
  t424 = extract<55:48>(v5811)
  t425 = extract<47:40>(v5811)
  t426 = extract<39:32>(v5811)
  t427 = extract<31:24>(v5811)
  t428 = extract<23:16>(v5811)
  t429 = extract<15:8>(v5811)
  t430 = extract<63:56>(v5521)
  t431 = extract<55:48>(v5521)
  t432 = extract<47:40>(v5521)
  t433 = extract<39:32>(v5521)
  t434 = extract<31:24>(v5521)
  t435 = extract<23:16>(v5521)
  t436 = extract<15:8>(v5521)
  t437 = (v5613 | extract<31:0>(v5653))
  t438 = (extract<31:0>(v5852) & extract<31:0>(v5653))
  t439 = (v5854 | extract<31:0>(v5835))
  t440 = (v5862 + v5737)
  t441 = (v5786 + extract<31:0>(v5723))
  t442 = (v5879 - v5870)
  t443 = (v5888 + 0xafe)
  t444 = extract<63:56>(v6108)
  t445 = extract<55:48>(v6108)
  t446 = extract<47:40>(v6108)
  t447 = extract<39:32>(v6108)
  t448 = extract<31:24>(v6108)
  t449 = extract<23:16>(v6108)
  t450 = extract<15:8>(v6108)
  t451 = extract<63:56>(v6314)
  t452 = extract<55:48>(v6314)
  t453 = extract<47:40>(v6314)
  t454 = extract<39:32>(v6314)
  t455 = extract<31:24>(v6314)
  t456 = extract<23:16>(v6314)
  t457 = extract<15:8>(v6314)
  t458 = extract<63:56>(v6477)
  t459 = extract<55:48>(v6477)
  t460 = extract<47:40>(v6477)
  t461 = extract<39:32>(v6477)
  t462 = extract<31:24>(v6477)
  t463 = extract<23:16>(v6477)
  t464 = extract<15:8>(v6477)
  t465 = extract<31:0>(v6518)
  t466 = ((((v4170 == 0) ? 0x1 : 0x0) | 0x1) & 0x57)
  t467 = zext<?>(v6574)
  t468 = extract<63:56>(v6610)
  t469 = extract<55:48>(v6610)
  t470 = extract<47:40>(v6610)
  t471 = extract<39:32>(v6610)
  t472 = extract<31:24>(v6610)
  t473 = extract<23:16>(v6610)
  t474 = extract<15:8>(v6610)
  t475 = extract<63:56>(v6656)
  t476 = extract<55:48>(v6656)
  t477 = extract<47:40>(v6656)
  t478 = extract<39:32>(v6656)
  t479 = extract<31:24>(v6656)
  t480 = extract<23:16>(v6656)
  t481 = extract<15:8>(v6656)
  t482 = extract<63:56>(v6713)
  t483 = extract<55:48>(v6713)
  t484 = extract<47:40>(v6713)
  t485 = extract<39:32>(v6713)
  t486 = extract<31:24>(v6713)
  t487 = extract<23:16>(v6713)
  t488 = extract<15:8>(v6713)
  t489 = extract<63:56>(v6972)
  t490 = extract<55:48>(v6972)
  t491 = extract<47:40>(v6972)
  t492 = extract<39:32>(v6972)
  t493 = extract<31:24>(v6972)
  t494 = extract<23:16>(v6972)
  t495 = extract<15:8>(v6972)
  t496 = extract<63:56>(v6976)
  t497 = extract<55:48>(v6976)
  t498 = extract<47:40>(v6976)
  t499 = extract<39:32>(v6976)
  t500 = extract<31:24>(v6976)
  t501 = extract<23:16>(v6976)
  t502 = extract<15:8>(v6976)
  t503 = extract<63:56>(v6986)
  t504 = extract<55:48>(v6986)
  t505 = extract<47:40>(v6986)
  t506 = extract<39:32>(v6986)
  t507 = extract<31:24>(v6986)
  t508 = extract<23:16>(v6986)
  t509 = extract<15:8>(v6986)
  t510 = extract<63:56>(v6992)
  t511 = extract<55:48>(v6992)
  t512 = extract<47:40>(v6992)
  t513 = extract<39:32>(v6992)
  t514 = extract<31:24>(v6992)
  t515 = extract<23:16>(v6992)
  t516 = extract<15:8>(v6992)
  t517 = extract<63:56>(v6950)
  t518 = extract<55:48>(v6950)
  t519 = extract<47:40>(v6950)
  t520 = extract<39:32>(v6950)
  t521 = extract<31:24>(v6950)
  t522 = extract<23:16>(v6950)
  t523 = extract<15:8>(v6950)
  t524 = extract<63:56>(v6984)
  t525 = extract<55:48>(v6984)
  t526 = extract<47:40>(v6984)
  t527 = extract<39:32>(v6984)
  t528 = extract<31:24>(v6984)
  t529 = extract<23:16>(v6984)
  t530 = extract<15:8>(v6984)
  t531 = extract<31:0>(v6966)
  t532 = extract<7:0>(v7207)
  t533 = (0x2 * extract<7:0>(v7207))
  t534 = (0x3 * extract<7:0>(v7207))
  t535 = (0x4 * extract<7:0>(v7207))
  t536 = (0x5 * extract<7:0>(v7207))
  t537 = (0x6 * extract<7:0>(v7207))
  t538 = (0x7 * extract<7:0>(v7207))
  t539 = (0x8 * extract<7:0>(v7207))
  t540 = (0x9 * extract<7:0>(v7207))
  t541 = (0xa * extract<7:0>(v7207))
  t542 = (0xb * extract<7:0>(v7207))
  t543 = (0xc * extract<7:0>(v7207))
  t544 = (0xd * extract<7:0>(v7207))
  t545 = (0xe * extract<7:0>(v7207))
  t546 = (0xf * extract<7:0>(v7207))
  t547 = (0x10 * extract<7:0>(v7207))
  t548 = (0x11 * extract<7:0>(v7207))
  t549 = (0x12 * extract<7:0>(v7207))
  t550 = (0x13 * extract<7:0>(v7207))
  t551 = (0x14 * extract<7:0>(v7207))
  t552 = (0x15 * extract<7:0>(v7207))
  t553 = (0x16 * extract<7:0>(v7207))
  t554 = (0x17 * extract<7:0>(v7207))
  t555 = (0x18 * extract<7:0>(v7207))
  t556 = (0x19 * extract<7:0>(v7207))
  t557 = (0x1a * extract<7:0>(v7207))
  t558 = (0x1b * extract<7:0>(v7207))
  t559 = (0x1c * extract<7:0>(v7207))
  t560 = (0x1d * extract<7:0>(v7207))
  t561 = (0x1e * extract<7:0>(v7207))
  t562 = (0x1f * extract<7:0>(v7207))
  t563 = (0x20 * extract<7:0>(v7207))
  t564 = (0x21 * extract<7:0>(v7207))
  t565 = (0x22 * extract<7:0>(v7207))
  t566 = (0x23 * extract<7:0>(v7207))
  t567 = (0x24 * extract<7:0>(v7207))
  t568 = (0x25 * extract<7:0>(v7207))
  t569 = (0x26 * extract<7:0>(v7207))
  t570 = (0x27 * extract<7:0>(v7207))
  t571 = (0x28 * extract<7:0>(v7207))
  t572 = (0x29 * extract<7:0>(v7207))
  t573 = (0x2a * extract<7:0>(v7207))
  t574 = (0x2b * extract<7:0>(v7207))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1812a0554: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1812b3309: mov rbp, rsp
    rbp = v2770;

    // 0x1812b3313: mov r14, qword ptr [r12 + 0xb8]
    r14 = v2054;

    // 0x1812b331b: mov r11, qword ptr [r12 + 0x138]
    r11 = v2053;

    // 0x1812b3323: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1812b3332: mov r8, r10
    r8 = v2798;

    // 0x1812b3335: sub r8, r11
    r8 = t1;

    // 0x1812b3373: mov rdx, r14
    rdx = v2792;

    // 0x1812b3376: xor rdx, rax
    rdx = t2;

    // 0x1812b3379: imul rdx, rax
    rdx = t3;

    // 0x1812b337d: mov rcx, rdx
    rcx = v2881;

    // 0x1812b3380: shr rcx, 0x3c
    rcx = t4;

    // 0x1812b3384: mov rsi, rdx
    rsi = v2881;

    // 0x1812b3387: shr rsi, 0x20
    rsi = t5;

    // 0x1812b338b: shr rsi, cl
    rsi = t6;

    // 0x1812b3392: xor rsi, rdx
    rsi = t7;

    // 0x1812b3395: imul rsi, rax
    rsi = t8;

    // 0x1812b33a3: mov rdx, r14
    rdx = v2792;

    // 0x1812b33a6: xor rdx, rax
    rdx = t9;

    // 0x1812b33a9: imul rdx, rax
    rdx = t10;

    // 0x1812b33ad: mov rcx, rdx
    rcx = v2936;

    // 0x1812b33b0: shr rcx, 0x3c
    rcx = t11;

    // 0x1812b33b4: mov rdi, rdx
    rdi = v2936;

    // 0x1812b33b7: shr rdi, 0x20
    rdi = t12;

    // 0x1812b33bb: shr rdi, cl
    rdi = t13;

    // 0x1812b33be: xor rdi, rdx
    rdi = t14;

    // 0x1812b33c1: imul rdi, rax
    rdi = t15;

    // 0x1812b33c5: xor rdi, rsi
    rdi = t16;

    // 0x1812b33d2: xor rdx, rdi
    rdx = t17;

    // 0x1812b33df: mov rdi, r14
    rdi = v2792;

    // 0x1812b33e2: xor rdi, rax
    rdi = t18;

    // 0x1812b33e5: imul rdi, rax
    rdi = t19;

    // 0x1812b33e9: mov rcx, rdi
    rcx = v3003;

    // 0x1812b33ec: shr rcx, 0x3c
    rcx = t20;

    // 0x1812b33f0: mov r9, rdi
    r9 = v3003;

    // 0x1812b33f3: shr r9, 0x20
    r9 = t21;

    // 0x1812b33f7: shr r9, cl
    r9 = t22;

    // 0x1812b33fa: xor r9, rdi
    r9 = t23;

    // 0x1812b33fd: imul r9, rax
    r9 = t24;

    // 0x1812b3401: xor r9, rsi
    r9 = t25;

    // 0x1812b340e: xor rcx, r9
    rcx = t26;

    // 0x1812b3413: or rcx, rdx
    rcx = t27;

    // 0x1812b3416: sete al
    rax = t28;

    // 0x1812b3423: mov rdi, r14
    rdi = v2792;

    // 0x1812b3426: xor rdi, rdx
    rdi = t29;

    // 0x1812b3429: imul rdi, rdx
    rdi = t30;

    // 0x1812b342d: mov rcx, rdi
    rcx = v3086;

    // 0x1812b3430: shr rcx, 0x3c
    rcx = t31;

    // 0x1812b3434: mov r9, rdi
    r9 = v3086;

    // 0x1812b3437: shr r9, 0x20
    r9 = t32;

    // 0x1812b343b: shr r9, cl
    r9 = t33;

    // 0x1812b343e: xor r9, rdi
    r9 = t34;

    // 0x1812b3441: imul r9, rdx
    r9 = t35;

    // 0x1812b3445: xor r9, rsi
    r9 = t36;

    // 0x1812b3455: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x1812b3462: sete cl
    rcx = t37;

    // 0x1812b3465: and ecx, eax
    rcx = t38;

    // 0x1812b3467: mov r9, rcx
    r9 = v3150;

    // 0x1812b347b: mov rax, r10
    rax = v2798;

    // 0x1812b3481: mov rdx, rax
    rdx = v3181;

    // 0x1812b349b: add rcx, rdi
    rcx = v3213;

    // 0x1812b34a8: imul rdx, r9
    rdx = t39;

    // 0x1812b34ac: add rdx, qword ptr [r12 + 0x50]
    rdx = t40;

    // 0x1812b34b8: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1812b34c0: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x1812b34c9: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x1812b34d2: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x1812b34de: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x1812b34ed: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1812b34f5: mov r9, qword ptr [r12 + 0xc8]
    r9 = v2051;

    // 0x1812b3513: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x1812b351b: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x1812b3540: mov rcx, r10
    rcx = v2798;

    // 0x1812b3543: mov rdi, r10
    rdi = v2798;

    // 0x1812b3546: sub rcx, r9
    rcx = t41;

    // 0x1812b3564: mov r8, qword ptr [rbp - 0x70]
    r8 = v2838;

    // 0x1812b3568: or r8, r10
    r8 = v3430;

    // 0x1812b356b: imul r8, rcx
    r8 = v3392;

    // 0x1812b35b7: sub rax, r9
    rax = v3518;

    // 0x1812b35ce: add rcx, r9
    rcx = v3555;

    // 0x1812b35d5: add rcx, r8
    rcx = v3563;

    // 0x1812b35e5: sub rax, r14
    rax = t42;

    // 0x1812b35f2: add r8, rax
    r8 = t43;

    // 0x1812b3602: sub rdx, rdi
    rdx = t44;

    // 0x1812b3605: add rdx, rax
    rdx = t45;

    // 0x1812b3612: add r9, rdx
    r9 = t46;

    // 0x1812b3615: mov rdx, rbx
    rdx = v3143;

    // 0x1812b362f: sub rdx, r9
    rdx = v3664;

    // 0x1812b3643: add rax, r9
    rax = v3672;

    // 0x1812b364a: add r8, r14
    r8 = v2792;

    // 0x1812b367c: xor r14, rdx
    r14 = t47;

    // 0x1812b367f: imul r14, rdx
    r14 = t48;

    // 0x1812b3683: mov rcx, r14
    rcx = v3770;

    // 0x1812b3686: shr rcx, 0x3c
    rcx = t49;

    // 0x1812b368a: mov r8, r14
    r8 = v3770;

    // 0x1812b368d: shr r8, 0x20
    r8 = t50;

    // 0x1812b3691: shr r8, cl
    r8 = t51;

    // 0x1812b3694: xor r8, r14
    r8 = t52;

    // 0x1812b3697: imul r8, rdx
    r8 = t53;

    // 0x1812b369b: xor r8, rsi
    r8 = t54;

    // 0x1812b369e: mov r11, r8
    r11 = v3810;

    // 0x1812b36b2: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3267;

    // 0x1812b36b6: mov r8, rbx
    r8 = v3832;

    // 0x1812b36b9: xor r8, rsi
    r8 = t55;

    // 0x1812b36bc: imul r8, rsi
    r8 = t56;

    // 0x1812b36c0: mov rcx, r8
    rcx = v3843;

    // 0x1812b36c3: shr rcx, 0x3c
    rcx = t57;

    // 0x1812b36c7: mov rdx, r8
    rdx = v3843;

    // 0x1812b36ca: shr rdx, 0x20
    rdx = t58;

    // 0x1812b36ce: shr rdx, cl
    rdx = t59;

    // 0x1812b36d1: xor rdx, r8
    rdx = t60;

    // 0x1812b36de: mov r9, rbx
    r9 = v3832;

    // 0x1812b36e1: xor r9, r8
    r9 = t61;

    // 0x1812b36e4: imul r9, r8
    r9 = t62;

    // 0x1812b36e8: mov rcx, r9
    rcx = v3890;

    // 0x1812b36eb: shr rcx, 0x3c
    rcx = t63;

    // 0x1812b36ef: mov r14, r9
    r14 = v3890;

    // 0x1812b36f2: shr r14, 0x20
    r14 = t64;

    // 0x1812b36f6: shr r14, cl
    r14 = t65;

    // 0x1812b36f9: imul rdx, rsi
    rdx = t66;

    // 0x1812b36fd: xor r14, r9
    r14 = t67;

    // 0x1812b3700: imul r14, r8
    r14 = t68;

    // 0x1812b3704: xor rdx, r14
    rdx = t69;

    // 0x1812b3711: mov r8, rbx
    r8 = v3832;

    // 0x1812b3714: xor r8, rsi
    r8 = t70;

    // 0x1812b3717: imul r8, rsi
    r8 = t71;

    // 0x1812b371b: mov rcx, r8
    rcx = v3952;

    // 0x1812b371e: shr rcx, 0x3c
    rcx = t72;

    // 0x1812b3722: mov r9, r8
    r9 = v3952;

    // 0x1812b3725: shr r9, 0x20
    r9 = t73;

    // 0x1812b3729: shr r9, cl
    r9 = t74;

    // 0x1812b3736: xor rcx, rdx
    rcx = t75;

    // 0x1812b3739: xor r9, r8
    r9 = t76;

    // 0x1812b373c: imul r9, rsi
    r9 = t77;

    // 0x1812b3740: xor r9, r14
    r9 = t78;

    // 0x1812b374d: xor rsi, r9
    rsi = t79;

    // 0x1812b3750: or rsi, rcx
    rsi = t80;

    // 0x1812b375d: mov r8, rbx
    r8 = v3832;

    // 0x1812b3760: mov rdi, rbx
    rdi = v3832;

    // 0x1812b3763: xor r8, rdx
    r8 = t81;

    // 0x1812b3766: imul r8, rdx
    r8 = t82;

    // 0x1812b376a: mov rcx, r8
    rcx = v4037;

    // 0x1812b376d: shr rcx, 0x3c
    rcx = t83;

    // 0x1812b3771: mov r9, r8
    r9 = v4037;

    // 0x1812b3774: shr r9, 0x20
    r9 = t84;

    // 0x1812b3778: shr r9, cl
    r9 = t85;

    // 0x1812b377b: xor r9, r8
    r9 = t86;

    // 0x1812b377e: imul r9, rdx
    r9 = t87;

    // 0x1812b3782: xor r9, r14
    r9 = t88;

    // 0x1812b378f: xor rcx, r9
    rcx = t89;

    // 0x1812b3792: lea r8, [rax + rbp]
    r8 = v2782;

    // 0x1812b37af: add r9, r11
    r9 = t90;

    // 0x1812b37b2: imul r9, qword ptr [rbp - 0x20]
    r9 = t91;

    // 0x1812b37c7: sub rdx, r9
    rdx = t92;

    // 0x1812b37d6: or rcx, rsi
    rcx = t93;

    // 0x1812b37e9: sete al
    rax = t94;

    // 0x1812b37f3: mov r8, rax
    r8 = v4193;

    // 0x1812b3804: mov rsi, rdi
    rsi = v4028;

    // 0x1812b3807: xor rsi, rax
    rsi = t95;

    // 0x1812b380a: imul rsi, rax
    rsi = t96;

    // 0x1812b380e: mov rcx, rsi
    rcx = v4224;

    // 0x1812b3811: shr rcx, 0x3c
    rcx = t97;

    // 0x1812b3815: mov r11, rsi
    r11 = v4224;

    // 0x1812b3818: shr r11, 0x20
    r11 = t98;

    // 0x1812b381c: shr r11, cl
    r11 = t99;

    // 0x1812b381f: xor r11, rsi
    r11 = t100;

    // 0x1812b3822: imul r11, rax
    r11 = t101;

    // 0x1812b3826: xor r11, r14
    r11 = t102;

    // 0x1812b3829: add rdx, r9
    rdx = v4125;

    // 0x1812b382c: sub r11, rdx
    r11 = t103;

    // 0x1812b3839: add rsi, r11
    rsi = t104;

    // 0x1812b3840: add rsi, rdx
    rsi = v4271;

    // 0x1812b384d: mov rdi, rbx
    rdi = v4183;

    // 0x1812b3850: mov rdx, rbx
    rdx = v4183;

    // 0x1812b385a: mov rcx, rdx
    rcx = v4322;

    // 0x1812b3861: mov r14, rdx
    r14 = v4322;

    // 0x1812b3875: mov r11, rbx
    r11 = v4183;

    // 0x1812b387f: mov rcx, r11
    rcx = v4362;

    // 0x1812b3886: mov rbx, r11
    rbx = v4362;

    // 0x1812b38b8: mov r9, rdi
    r9 = v4311;

    // 0x1812b38c2: mov rcx, r9
    rcx = v4440;

    // 0x1812b38c9: mov r11, r9
    r11 = v4440;

    // 0x1812b38fa: sub r15, rsi
    r15 = t105;

    // 0x1812b3918: mov r9, rdi
    r9 = v4311;

    // 0x1812b3929: mov rcx, r9
    rcx = v4563;

    // 0x1812b3930: mov r11, r9
    r11 = v4563;

    // 0x1812b3937: shr r11, cl
    r11 = v4578;

    // 0x1812b3961: mov rbx, rcx
    rbx = v4633;

    // 0x1812b3972: mov r9, rdi
    r9 = v4311;

    // 0x1812b397c: mov rcx, r9
    rcx = v4664;

    // 0x1812b3983: mov rax, r9
    rax = v4664;

    // 0x1812b3997: sub rax, rsi
    rax = t106;

    // 0x1812b399a: sub rax, r15
    rax = v4711;

    // 0x1812b39a7: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3349;

    // 0x1812b39ab: mov r10, rdi
    r10 = v4729;

    // 0x1812b39ae: xor r10, r9
    r10 = v4727;

    // 0x1812b39b5: mov rcx, r10
    rcx = v4740;

    // 0x1812b39bc: mov rdx, r10
    rdx = v4740;

    // 0x1812b39d0: add r14, rax
    r14 = t107;

    // 0x1812b39e4: mov r10, rdi
    r10 = v4729;

    // 0x1812b39e7: xor r10, r9
    r10 = v4790;

    // 0x1812b39ee: mov rcx, r10
    rcx = v4801;

    // 0x1812b39f5: mov rax, r10
    rax = v4801;

    // 0x1812b3a13: mov r10, rdi
    r10 = v4729;

    // 0x1812b3a16: xor r10, r9
    r10 = v4848;

    // 0x1812b3a1d: mov rcx, r10
    rcx = v4859;

    // 0x1812b3a24: mov r11, r10
    r11 = v4859;

    // 0x1812b3a56: mov r12, r13
    r12 = v2796;

    // 0x1812b3a6c: mov r11, qword ptr [rbp - 0x10]
    r11 = v3735;

    // 0x1812b3a77: add rdx, rsi
    rdx = v4301;

    // 0x1812b3a84: sub r10, rdx
    r10 = t108;

    // 0x1812b3aa6: mov r13, rdi
    r13 = v4729;

    // 0x1812b3aa9: xor r13, r9
    r13 = v5018;

    // 0x1812b3ab0: mov rcx, r13
    rcx = v5029;

    // 0x1812b3ab7: mov r11, r13
    r11 = v5029;

    // 0x1812b3ae9: xor rdi, r9
    rdi = v5095;

    // 0x1812b3af0: mov rcx, rdi
    rcx = v5104;

    // 0x1812b3af7: mov r13, rdi
    r13 = v5104;

    // 0x1812b3b11: sub r13, rsi
    r13 = t109;

    // 0x1812b3b14: sub r13, r15
    r13 = v5160;

    // 0x1812b3b17: sub r13, r14
    r13 = v5168;

    // 0x1812b3b1a: sub r13, r10
    r13 = v5176;

    // 0x1812b3b27: add rax, r13
    rax = t110;

    // 0x1812b3b2a: add rdx, qword ptr [rbp - 0x78]
    rdx = t111;

    // 0x1812b3b2e: add rdx, r10
    rdx = v5202;

    // 0x1812b3b3b: add rcx, rdx
    rcx = t112;

    // 0x1812b3b49: add rcx, rax
    rcx = v5220;

    // 0x1812b3b67: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3280;

    // 0x1812b3b6b: imul rcx, rdi
    rcx = t113;

    // 0x1812b3b6f: mov rax, qword ptr [rbp - 0x60]
    rax = v3143;

    // 0x1812b3b80: mov rdx, r9
    rdx = v5289;

    // 0x1812b3b86: add rcx, rdx
    rcx = t114;

    // 0x1812b3b89: imul rcx, qword ptr [rbp - 0x20]
    rcx = t115;

    // 0x1812b3b8e: add rsi, rcx
    rsi = t116;

    // 0x1812b3b91: mov r10, qword ptr [rbp - 0x68]
    r10 = v3478;

    // 0x1812b3b95: sub r10, rsi
    r10 = t117;

    // 0x1812b3ba2: add rsi, r10
    rsi = t118;

    // 0x1812b3baa: sub rdi, rax
    rdi = t119;

    // 0x1812b3bad: sub rdi, rcx
    rdi = t120;

    // 0x1812b3bb0: sub rdi, rsi
    rdi = v5353;

    // 0x1812b3bb3: add rdi, r9
    rdi = t121;

    // 0x1812b3bb6: mov r12, qword ptr [rbp - 0x90]
    r12 = v4311;

    // 0x1812b3bc0: sub rdx, rcx
    rdx = t122;

    // 0x1812b3bc3: add rcx, rax
    rcx = t123;

    // 0x1812b3bc6: sub rdx, rsi
    rdx = v5387;

    // 0x1812b3bc9: add rcx, rsi
    rcx = v5395;

    // 0x1812b3bcc: mov rax, rdi
    rax = v5369;

    // 0x1812b3bd4: sub rdx, rax
    rdx = v5403;

    // 0x1812b3bd7: sub rdi, rax
    rdi = v5369;

    // 0x1812b3bda: add rcx, rax
    rcx = v5411;

    // 0x1812b3bdd: mov rax, qword ptr [rbp - 0x48]
    rax = v4633;

    // 0x1812b3be1: or rax, qword ptr [rbp - 0x58]
    rax = v4515;

    // 0x1812b3bed: sub rdi, rdx
    rdi = v5433;

    // 0x1812b3bf0: add rcx, rdx
    rcx = v5441;

    // 0x1812b3bfd: add r11, rcx
    r11 = t124;

    // 0x1812b3c00: or r8, qword ptr [rbp - 0x50]
    r8 = v4985;

    // 0x1812b3c0c: add r11, rdi
    r11 = v5491;

    // 0x1812b3c14: mov r8, qword ptr [rbp - 0x28]
    r8 = v3267;

    // 0x1812b3c18: mov ecx, r8d
    rcx = t125;

    // 0x1812b3c1b: and ecx, eax
    rcx = t126;

    // 0x1812b3c1d: add ecx, ecx
    rcx = t127;

    // 0x1812b3c1f: lea esi, [r8 + rax]
    rsi = t128;

    // 0x1812b3c28: and esi, ebx
    rsi = t129;

    // 0x1812b3c2a: neg ecx
    rcx = t130;

    // 0x1812b3c2c: lea r9d, [r8 + rcx]
    r9 = t131;

    // 0x1812b3c30: add r9d, 0x2fc5d5
    r9 = t132;

    // 0x1812b3c37: and r9d, ebx
    r9 = t133;

    // 0x1812b3c3a: mov r14, r8
    r14 = v5531;

    // 0x1812b3c3d: shr r14, 0x19
    r14 = t134;

    // 0x1812b3c41: mov rdi, r8
    rdi = v5531;

    // 0x1812b3c44: shr rdi, 0x18
    rdi = t135;

    // 0x1812b3c48: and edi, 0x4ddf56
    rdi = t136;

    // 0x1812b3c53: setb r15b
    r15 = t137;

    // 0x1812b3c5d: seta r10b
    r10 = t138;

    // 0x1812b3c61: add r14d, r15d
    r14 = t139;

    // 0x1812b3c6a: lea esi, [r14 + r13]
    rsi = t140;

    // 0x1812b3c6e: mov ecx, esi
    rcx = t140;

    // 0x1812b3c70: and ecx, ebx
    rcx = t141;

    // 0x1812b3c72: sub esi, edi
    rsi = t142;

    // 0x1812b3c74: sub esi, r10d
    rsi = t143;

    // 0x1812b3c77: mov edx, esi
    rdx = t143;

    // 0x1812b3c79: and edx, ebx
    rdx = t144;

    // 0x1812b3c7b: shl rsi, 0x19
    rsi = t145;

    // 0x1812b3c7f: or rsi, r9
    rsi = t146;

    // 0x1812b3c82: mov r9, r8
    r9 = v5531;

    // 0x1812b3c85: shr r9, 0x32
    r9 = t147;

    // 0x1812b3c89: shr r8, 0x31
    r8 = t148;

    // 0x1812b3c8d: and r8d, 0x15fd
    r8 = t149;

    // 0x1812b3c99: setb al
    rax = t150;

    // 0x1812b3ca5: sete bl
    rbx = t151;

    // 0x1812b3ca8: and ebx, r15d
    rbx = t152;

    // 0x1812b3cab: or ebx, eax
    rbx = t153;

    // 0x1812b3cb1: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2673;

    // 0x1812b3cb8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5243;

    // 0x1812b3cc3: seta al
    rax = t154;

    // 0x1812b3cc8: or edi, r10d
    rdi = t155;

    // 0x1812b3ccb: sete cl
    rcx = t156;

    // 0x1812b3cce: and ecx, r10d
    rcx = t157;

    // 0x1812b3cd1: or ecx, eax
    rcx = t158;

    // 0x1812b3cd3: add ecx, r8d
    rcx = t159;

    // 0x1812b3cd6: add ebx, r9d
    rbx = t160;

    // 0x1812b3cd9: sub ebx, ecx
    rbx = t161;

    // 0x1812b3ce5: and rax, rsi
    rax = t162;

    // 0x1812b3ce8: add ebx, 0xafe
    rbx = t163;

    // 0x1812b3cee: shl rbx, 0x32
    rbx = t164;

    // 0x1812b3cf2: or rax, rbx
    rax = t165;

    // 0x1812b3cf5: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3293;

    // 0x1812b3cfc: sub rdi, rax
    rdi = t166;

    // 0x1812b3cff: mov rcx, rdi
    rcx = v5931;

    // 0x1812b3d02: mov r8, qword ptr [rbp - 0x20]
    r8 = v3150;

    // 0x1812b3d06: imul rcx, r8
    rcx = t167;

    // 0x1812b3d0a: add rax, rcx
    rax = t168;

    // 0x1812b3d0d: mov rdx, r12
    rdx = v5377;

    // 0x1812b3d10: sub rdx, rax
    rdx = t169;

    // 0x1812b3d13: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4148;

    // 0x1812b3d1b: add rcx, rdx
    rcx = v5943;

    // 0x1812b3d1e: mov rsi, rdx
    rsi = v5967;

    // 0x1812b3d21: sub rdi, rcx
    rdi = t170;

    // 0x1812b3d2e: mov r10, qword ptr [rbp - 0x88]
    r10 = v2796;

    // 0x1812b3d38: mov r9, qword ptr [rbp - 0x60]
    r9 = v3143;

    // 0x1812b3d3c: mov rdx, r9
    rdx = v6000;

    // 0x1812b3d3f: sub rdx, rax
    rdx = t171;

    // 0x1812b3d42: add rdx, rcx
    rdx = t172;

    // 0x1812b3d45: add rax, rsi
    rax = v5947;

    // 0x1812b3d48: sub rdx, rsi
    rdx = v6012;

    // 0x1812b3d4b: mov rcx, rdi
    rcx = v5981;

    // 0x1812b3d4e: mov r11, qword ptr [rbp - 0x38]
    r11 = v4193;

    // 0x1812b3d56: sub rdx, rcx
    rdx = v6028;

    // 0x1812b3d63: add rsi, rdx
    rsi = t173;

    // 0x1812b3d66: add rax, rcx
    rax = v6020;

    // 0x1812b3d69: mov rdx, rdi
    rdx = v5981;

    // 0x1812b3d6c: sub rdx, rcx
    rdx = v6070;

    // 0x1812b3d6f: mov r12, qword ptr [rbp - 0x18]
    r12 = v5451;

    // 0x1812b3d77: add rax, rsi
    rax = v6062;

    // 0x1812b3d7a: sub rdx, rsi
    rdx = v6072;

    // 0x1812b3d7d: mov r13, qword ptr [rbp - 0x80]
    r13 = v5499;

    // 0x1812b3d85: add rdx, rax
    rdx = v6086;

    // 0x1812b3da6: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2794;

    // 0x1812b3dad: mov rax, r9
    rax = v6000;

    // 0x1812b3db0: sub rdi, r9
    rdi = t174;

    // 0x1812b3db3: mov r9, qword ptr [rbp - 0x68]
    r9 = v3478;

    // 0x1812b3db7: sub rdi, r9
    rdi = t175;

    // 0x1812b3dbd: mov r15, qword ptr [rbp - 0x30]
    r15 = v3349;

    // 0x1812b3dc4: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3306;

    // 0x1812b3dcb: sub r10, rcx
    r10 = v6180;

    // 0x1812b3dce: mov rsi, r8
    rsi = v5941;

    // 0x1812b3dd1: imul rsi, r10
    rsi = t176;

    // 0x1812b3dd5: add rcx, rsi
    rcx = v6192;

    // 0x1812b3dd8: sub rax, rcx
    rax = t177;

    // 0x1812b3ddb: add rdx, rax
    rdx = t178;

    // 0x1812b3de2: add rsi, rdx
    rsi = v6192;

    // 0x1812b3de5: sub r10, rsi
    r10 = t179;

    // 0x1812b3de8: mov rsi, r15
    rsi = v6176;

    // 0x1812b3deb: sub rsi, rcx
    rsi = t180;

    // 0x1812b3dee: lea rax, [rcx + rdx]
    rax = v6196;

    // 0x1812b3df2: sub rsi, rdx
    rsi = v6242;

    // 0x1812b3df5: mov rcx, r10
    rcx = v6232;

    // 0x1812b3dfc: add rax, rcx
    rax = v6250;

    // 0x1812b3dff: sub rsi, rcx
    rsi = v6252;

    // 0x1812b3e02: sub r10, rcx
    r10 = v6232;

    // 0x1812b3e09: add rax, rsi
    rax = v6266;

    // 0x1812b3e0c: sub r10, rsi
    r10 = v6282;

    // 0x1812b3e13: add r10, rax
    r10 = v6294;

    // 0x1812b3e27: mov rax, r8
    rax = v5941;

    // 0x1812b3e2a: imul rdx, r8
    rdx = t181;

    // 0x1812b3e2e: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3321;

    // 0x1812b3e35: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3362;

    // 0x1812b3e3c: sub rsi, rcx
    rsi = v6341;

    // 0x1812b3e3f: imul rax, rsi
    rax = t182;

    // 0x1812b3e43: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3347;

    // 0x1812b3e4a: sub r8, rcx
    r8 = v6357;

    // 0x1812b3e4d: add rcx, rax
    rcx = v6353;

    // 0x1812b3e50: sub r8, rax
    r8 = t183;

    // 0x1812b3e53: sub rsi, rax
    rsi = t184;

    // 0x1812b3e56: mov rax, r8
    rax = v6375;

    // 0x1812b3e5d: mov r10, rbx
    r10 = v5965;

    // 0x1812b3e60: add rcx, rax
    rcx = v6367;

    // 0x1812b3e63: sub rsi, rax
    rsi = v6383;

    // 0x1812b3e66: sub r8, rax
    r8 = v6375;

    // 0x1812b3e69: mov rax, rsi
    rax = v6407;

    // 0x1812b3e70: sub r8, rax
    r8 = v6415;

    // 0x1812b3e77: add rcx, rax
    rcx = v6399;

    // 0x1812b3e7a: sub rsi, rax
    rsi = v6407;

    // 0x1812b3e7d: add rcx, r8
    rcx = v6441;

    // 0x1812b3e80: sub rsi, r8
    rsi = v6449;

    // 0x1812b3e87: add rsi, rcx
    rsi = v6457;

    // 0x1812b3e97: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2838;

    // 0x1812b3e9e: mov r8b, byte ptr [rbp - 2]
    r8 = t185;

    // 0x1812b3ea2: or r8b, sil
    r8 = t186;

    // 0x1812b3ea5: and r8b, al
    r8 = t187;

    // 0x1812b3ea8: mov eax, r8d
    rax = t188;

    // 0x1812b3eae: or rcx, rsi
    rcx = v6500;

    // 0x1812b3eb1: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4515;

    // 0x1812b3eb5: or rcx, rbx
    rcx = v6535;

    // 0x1812b3eb8: or rcx, r11
    rcx = v6544;

    // 0x1812b3ebb: mov r8, r11
    r8 = v6038;

    // 0x1812b3ebe: or rcx, r13
    rcx = v6551;

    // 0x1812b3ec1: or r13, rbx
    r13 = v6542;

    // 0x1812b3ec4: movzx eax, al
    rax = t189;

    // 0x1812b3ec7: or r13, rax
    r13 = v6576;

    // 0x1812b3eca: mov r11, qword ptr [rbp - 0x48]
    r11 = v4633;

    // 0x1812b3ece: or r13, r11
    r13 = v6578;

    // 0x1812b3edb: imul rax, r13
    rax = t190;

    // 0x1812b3ee9: add rsi, rax
    rsi = t191;

    // 0x1812b3eec: imul rsi, qword ptr [rbp - 0xe0]
    rsi = t192;

    // 0x1812b3f05: add rax, rdi
    rax = t193;

    // 0x1812b3f08: or rcx, r11
    rcx = v6560;

    // 0x1812b3f0b: imul rcx, rax
    rcx = v6627;

    // 0x1812b3f1c: add rax, rcx
    rax = t194;

    // 0x1812b3f30: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3810;

    // 0x1812b3f37: sub rax, rcx
    rax = t195;

    // 0x1812b3f3a: add rcx, qword ptr [rbp - 0x78]
    rcx = t196;

    // 0x1812b3f3e: mov rsi, rcx
    rsi = v6687;

    // 0x1812b3f4b: add rcx, rsi
    rcx = t197;

    // 0x1812b3f4e: mov r9, qword ptr [rbp - 0x50]
    r9 = v4985;

    // 0x1812b3f56: add rcx, rax
    rcx = v6699;

    // 0x1812b3f6a: add rax, rdx
    rax = t198;

    // 0x1812b3f71: sub rdx, rax
    rdx = v6337;

    // 0x1812b3f7e: add rcx, rdx
    rcx = t199;

    // 0x1812b3f85: sub rdx, rcx
    rdx = v6746;

    // 0x1812b3f92: add rsi, rdx
    rsi = t200;

    // 0x1812b3f99: sub rdx, rsi
    rdx = v6768;

    // 0x1812b3fa6: add rdi, rdx
    rdi = t201;

    // 0x1812b3fad: sub rdx, rdi
    rdx = v6790;

    // 0x1812b3fba: add r8, rdx
    r8 = t202;

    // 0x1812b3fc1: sub rdx, r8
    rdx = v6812;

    // 0x1812b3fce: add r9, rdx
    r9 = t203;

    // 0x1812b3fd9: add rax, qword ptr [rbp - 0xe8]
    rax = v3235;

    // 0x1812b3fe0: add rax, rcx
    rax = v6856;

    // 0x1812b3fe3: add rax, rsi
    rax = v6864;

    // 0x1812b3fe6: add rax, rdi
    rax = v6872;

    // 0x1812b3fe9: add rax, r8
    rax = v6880;

    // 0x1812b3fec: add rax, r9
    rax = v6888;

    // 0x1812b3ff9: add rcx, rax
    rcx = t204;

    // 0x1812b3ffc: add rcx, qword ptr [rbp - 0x10]
    rcx = t205;

    // 0x1812b4000: mov r12, r14
    r12 = v5809;

    // 0x1812b400a: pop rbp
    rbp = v2057;

    // 0x1803bf941: mov rsp, r12
    rsp = v6922;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5521;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6108;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6314;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6477;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6610;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6656;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1800cb4dc: mov rbx, r9
    rbx = v6978;

    // 0x1800cb4df: mov rsi, r8
    rsi = v6956;

    // 0x1800cb4e2: mov edi, edx
    rdi = t206;

    // 0x1800cb4e4: mov r14, rcx
    r14 = v6964;

    // 0x1800cb4f1: mov rdx, rcx
    rdx = v6964;

    // 0x1800cb4f4: imul rdx, rax
    rdx = t207;

    // 0x1800cb4f8: mov r12, rdx
    r12 = v7121;

    // 0x1800cb4fb: shr r12, 0x20
    r12 = t208;

    // 0x1800cb4ff: mov rcx, rdx
    rcx = v7121;

    // 0x1800cb502: shr rcx, 0x3c
    rcx = t209;

    // 0x1800cb506: shr r12, cl
    r12 = t210;

    // 0x1800cb509: xor r12, rdx
    r12 = t211;

    // 0x1800cb50c: imul r12, rax
    r12 = t212;

    // 0x1800cb510: xor r12, r14
    r12 = t213;

    // 0x1800cb51d: imul rax, r12
    rax = t214;

    // 0x1800cb52b: xor rcx, r14
    rcx = t215;

    // 0x1800cb52e: xor rcx, rax
    rcx = t216;

    // 0x1800cb53b: imul rax, r12
    rax = t217;

    // 0x1800cb549: xor rdx, rax
    rdx = t218;

    // 0x1800cb556: imul rax, r12
    rax = t219;

    // 0x1800cb561: sub r8, rax
    r8 = t220;

    // 0x1800cb564: call r8
    rsp = 0x7fff001fef88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t221;
    *(uint8_t*)0x7fff001fee4e = t222;
    *(uint8_t*)0x7fff001fee4d = t223;
    *(uint8_t*)0x7fff001fee4c = t224;
    *(uint8_t*)0x7fff001fee4b = t225;
    *(uint8_t*)0x7fff001fee4a = t226;
    *(uint8_t*)0x7fff001fee49 = t227;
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
    *(uint8_t*)0x7fff001fee7f = t228;
    *(uint8_t*)0x7fff001fee7e = t229;
    *(uint8_t*)0x7fff001fee7d = t230;
    *(uint8_t*)0x7fff001fee7c = t231;
    *(uint8_t*)0x7fff001fee7b = t232;
    *(uint8_t*)0x7fff001fee7a = t233;
    *(uint8_t*)0x7fff001fee79 = t234;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t235;
    *(uint8_t*)0x7fff001fee26 = t236;
    *(uint8_t*)0x7fff001fee25 = t237;
    *(uint8_t*)0x7fff001fee24 = t238;
    *(uint8_t*)0x7fff001fee23 = t239;
    *(uint8_t*)0x7fff001fee22 = t240;
    *(uint8_t*)0x7fff001fee21 = t241;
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
    *(uint8_t*)0x7fff001feebf = t242;
    *(uint8_t*)0x7fff001feebe = t243;
    *(uint8_t*)0x7fff001feebd = t244;
    *(uint8_t*)0x7fff001feebc = t245;
    *(uint8_t*)0x7fff001feebb = t246;
    *(uint8_t*)0x7fff001feeba = t247;
    *(uint8_t*)0x7fff001feeb9 = t248;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t249;
    *(uint8_t*)0x7fff001feec6 = t250;
    *(uint8_t*)0x7fff001feec5 = t251;
    *(uint8_t*)0x7fff001feec4 = t252;
    *(uint8_t*)0x7fff001feec3 = t253;
    *(uint8_t*)0x7fff001feec2 = t254;
    *(uint8_t*)0x7fff001feec1 = t255;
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
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t256;
    *(uint8_t*)0x7fff001feee6 = t257;
    *(uint8_t*)0x7fff001feee5 = t258;
    *(uint8_t*)0x7fff001feee4 = t259;
    *(uint8_t*)0x7fff001feee3 = t260;
    *(uint8_t*)0x7fff001feee2 = t261;
    *(uint8_t*)0x7fff001feee1 = t262;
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
    *(uint8_t*)0x7fff001feeff = t263;
    *(uint8_t*)0x7fff001feefe = t264;
    *(uint8_t*)0x7fff001feefd = t265;
    *(uint8_t*)0x7fff001feefc = t266;
    *(uint8_t*)0x7fff001feefb = t267;
    *(uint8_t*)0x7fff001feefa = t268;
    *(uint8_t*)0x7fff001feef9 = t269;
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
    *(uint8_t*)0x7fff001fef0f = t270;
    *(uint8_t*)0x7fff001fef0e = t271;
    *(uint8_t*)0x7fff001fef0d = t272;
    *(uint8_t*)0x7fff001fef0c = t273;
    *(uint8_t*)0x7fff001fef0b = t274;
    *(uint8_t*)0x7fff001fef0a = t275;
    *(uint8_t*)0x7fff001fef09 = t276;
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
    *(uint8_t*)0x7fff001fef37 = t277;
    *(uint8_t*)0x7fff001fef36 = t278;
    *(uint8_t*)0x7fff001fef35 = t279;
    *(uint8_t*)0x7fff001fef34 = t280;
    *(uint8_t*)0x7fff001fef33 = t281;
    *(uint8_t*)0x7fff001fef32 = t282;
    *(uint8_t*)0x7fff001fef31 = t283;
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
    *(uint8_t*)0x7fff001fef67 = t284;
    *(uint8_t*)0x7fff001fef66 = t285;
    *(uint8_t*)0x7fff001fef65 = t286;
    *(uint8_t*)0x7fff001fef64 = t287;
    *(uint8_t*)0x7fff001fef63 = t288;
    *(uint8_t*)0x7fff001fef62 = t289;
    *(uint8_t*)0x7fff001fef61 = t290;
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
    *(uint8_t*)0x7fff001fef7f = t291;
    *(uint8_t*)0x7fff001fef7e = t292;
    *(uint8_t*)0x7fff001fef7d = t293;
    *(uint8_t*)0x7fff001fef7c = t294;
    *(uint8_t*)0x7fff001fef7b = t295;
    *(uint8_t*)0x7fff001fef7a = t296;
    *(uint8_t*)0x7fff001fef79 = t297;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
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
    *(uint8_t*)0x7fff001fefbf = t298;
    *(uint8_t*)0x7fff001fefbe = t299;
    *(uint8_t*)0x7fff001fefbd = t300;
    *(uint8_t*)0x7fff001fefbc = t301;
    *(uint8_t*)0x7fff001fefbb = t302;
    *(uint8_t*)0x7fff001fefba = t303;
    *(uint8_t*)0x7fff001fefb9 = t304;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039c33b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1812a0565: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1812a0576: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1812b3308: push rbp
    *(uint8_t*)0x7fff001fee37 = t298;
    *(uint8_t*)0x7fff001fee36 = t299;
    *(uint8_t*)0x7fff001fee35 = t300;
    *(uint8_t*)0x7fff001fee34 = t301;
    *(uint8_t*)0x7fff001fee33 = t302;
    *(uint8_t*)0x7fff001fee32 = t303;
    *(uint8_t*)0x7fff001fee31 = t304;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1812b3338: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t305;
    *(uint8_t*)0x7fff001fed7e = t306;
    *(uint8_t*)0x7fff001fed7d = t307;
    *(uint8_t*)0x7fff001fed7c = t308;
    *(uint8_t*)0x7fff001fed7b = t309;
    *(uint8_t*)0x7fff001fed7a = t310;
    *(uint8_t*)0x7fff001fed79 = t311;
    *(uint64_t*)0x7fff001fed78 = v2794;

    // 0x1812b334b: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe06a4be53afb2b65;

    // 0x1812b3351: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2838;

    // 0x1812b3362: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe06a4be53afb2b66;

    // 0x1812b3452: cmp r9, rcx
    *(bytes<0>*)<sym> = t312;

    // 0x1812b3465: and ecx, eax
    *(bytes<0>*)<sym> = t313;

    // 0x1812b346a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t314;
    *(uint8_t*)0x7fff001fee16 = t315;
    *(uint8_t*)0x7fff001fee15 = t316;
    *(uint8_t*)0x7fff001fee14 = t317;
    *(uint8_t*)0x7fff001fee13 = t318;
    *(uint8_t*)0x7fff001fee12 = t319;
    *(uint8_t*)0x7fff001fee11 = t320;
    *(uint64_t*)0x7fff001fee10 = v3150;

    // 0x1812b34b1: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t321;
    *(uint8_t*)0x7fff001fed4e = t322;
    *(uint8_t*)0x7fff001fed4d = t323;
    *(uint8_t*)0x7fff001fed4c = t324;
    *(uint8_t*)0x7fff001fed4b = t325;
    *(uint8_t*)0x7fff001fed4a = t326;
    *(uint8_t*)0x7fff001fed49 = t327;
    *(uint64_t*)0x7fff001fed48 = v3235;

    // 0x1812b34bc: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x15;
    *(uint8_t*)0x7fff001fedbe = 0xc5;
    *(uint8_t*)0x7fff001fedbd = 0xd5;
    *(uint8_t*)0x7fff001fedbc = 0xc0;
    *(uint8_t*)0x7fff001fedbb = 0xaa;
    *(uint8_t*)0x7fff001fedba = 0xec;
    *(uint8_t*)0x7fff001fedb9 = 0x5c;
    *(uint64_t*)0x7fff001fedb8 = v3254;

    // 0x1812b34c5: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t328;
    *(uint8_t*)0x7fff001fee0e = t329;
    *(uint8_t*)0x7fff001fee0d = t330;
    *(uint8_t*)0x7fff001fee0c = t331;
    *(uint8_t*)0x7fff001fee0b = t332;
    *(uint8_t*)0x7fff001fee0a = t333;
    *(uint8_t*)0x7fff001fee09 = t334;
    *(uint64_t*)0x7fff001fee08 = v3267;

    // 0x1812b34ce: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t335;
    *(uint8_t*)0x7fff001fee1e = t336;
    *(uint8_t*)0x7fff001fee1d = t337;
    *(uint8_t*)0x7fff001fee1c = t338;
    *(uint8_t*)0x7fff001fee1b = t339;
    *(uint8_t*)0x7fff001fee1a = t340;
    *(uint8_t*)0x7fff001fee19 = t341;
    *(uint64_t*)0x7fff001fee18 = v3280;

    // 0x1812b34d7: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t342;
    *(uint8_t*)0x7fff001fed8e = t343;
    *(uint8_t*)0x7fff001fed8d = t344;
    *(uint8_t*)0x7fff001fed8c = t345;
    *(uint8_t*)0x7fff001fed8b = t346;
    *(uint8_t*)0x7fff001fed8a = t347;
    *(uint8_t*)0x7fff001fed89 = t348;
    *(uint64_t*)0x7fff001fed88 = v3293;

    // 0x1812b34e6: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t349;
    *(uint8_t*)0x7fff001fed76 = t350;
    *(uint8_t*)0x7fff001fed75 = t351;
    *(uint8_t*)0x7fff001fed74 = t352;
    *(uint8_t*)0x7fff001fed73 = t353;
    *(uint8_t*)0x7fff001fed72 = t354;
    *(uint8_t*)0x7fff001fed71 = t355;
    *(uint64_t*)0x7fff001fed70 = v3306;

    // 0x1812b34fd: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t356;
    *(uint8_t*)0x7fff001fed5e = t357;
    *(uint8_t*)0x7fff001fed5d = t358;
    *(uint8_t*)0x7fff001fed5c = t359;
    *(uint8_t*)0x7fff001fed5b = t360;
    *(uint8_t*)0x7fff001fed5a = t361;
    *(uint8_t*)0x7fff001fed59 = t362;
    *(uint64_t*)0x7fff001fed58 = v3321;

    // 0x1812b350c: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v3334;

    // 0x1812b3523: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3349;

    // 0x1812b352b: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3362;

    // 0x1812b353c: mov qword ptr [r8 + rcx], rdx
    *(uint8_t*)0x7fff001ff02f = t363;
    *(uint8_t*)0x7fff001ff02e = t364;
    *(uint8_t*)0x7fff001ff02d = t365;
    *(uint8_t*)0x7fff001ff02c = t366;
    *(uint8_t*)0x7fff001ff02b = t367;
    *(uint8_t*)0x7fff001ff02a = t368;
    *(uint8_t*)0x7fff001ff029 = t369;
    *(uint64_t*)0x7fff001ff028 = v3319;

    // 0x1812b3549: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t370;
    *(uint8_t*)0x7fff001fed6e = t371;
    *(uint8_t*)0x7fff001fed6d = t372;
    *(uint8_t*)0x7fff001fed6c = t373;
    *(uint8_t*)0x7fff001fed6b = t374;
    *(uint8_t*)0x7fff001fed6a = t375;
    *(uint8_t*)0x7fff001fed69 = t376;
    *(uint64_t*)0x7fff001fed68 = v3347;

    // 0x1812b355d: cmp r13, r8
    *(bytes<0>*)<sym> = 0x9727b00aa34ba39a;

    // 0x1812b357e: mov dword ptr [r8 + r9], ecx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0xf9;
    *(uint8_t*)0x7fff001fed41 = 0x87;
    *(uint8_t*)0x7fff001fed40 = 0x26;
    *(uint32_t*)0x7fff001fed40 = 0xf98726;

    // 0x1812b359c: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x7f;
    *(uint8_t*)0x7fff001fedce = 0xc8;
    *(uint8_t*)0x7fff001fedcd = 0x66;
    *(uint8_t*)0x7fff001fedcc = 0x7f;
    *(uint8_t*)0x7fff001fedcb = 0x50;
    *(uint8_t*)0x7fff001fedca = 0x79;
    *(uint8_t*)0x7fff001fedc9 = 0xab;
    *(uint64_t*)0x7fff001fedc8 = v3478;

    // 0x1812b35c7: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v3143;

    // 0x1812b3659: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x7289ea338c1285e0;

    // 0x1812b3660: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3735;

    // 0x1812b366e: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001ff027 = t377;
    *(uint8_t*)0x7fff001ff026 = t378;
    *(uint8_t*)0x7fff001ff025 = t379;
    *(uint8_t*)0x7fff001ff024 = t380;
    *(uint8_t*)0x7fff001ff023 = t381;
    *(uint8_t*)0x7fff001ff022 = t382;
    *(uint8_t*)0x7fff001ff021 = t383;
    *(uint64_t*)0x7fff001ff020 = v3710;

    // 0x1812b36a1: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t384;
    *(uint8_t*)0x7fff001fed86 = t385;
    *(uint8_t*)0x7fff001fed85 = t386;
    *(uint8_t*)0x7fff001fed84 = t387;
    *(uint8_t*)0x7fff001fed83 = t388;
    *(uint8_t*)0x7fff001fed82 = t389;
    *(uint8_t*)0x7fff001fed81 = t390;
    *(uint64_t*)0x7fff001fed80 = v3810;

    // 0x1812b37ce: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4148;

    // 0x1812b37d9: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x1812b37ec: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t391;
    *(uint8_t*)0x7fff001fee2e = t391;

    // 0x1812b37f6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4193;

    // 0x1812b3900: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4515;

    // 0x1812b391b: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0xf9;
    *(uint8_t*)0x7fff001feda1 = 0x87;
    *(uint64_t*)0x7fff001feda0 = v4311;

    // 0x1812b3951: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xcbb003bf46bf3bcc;

    // 0x1812b3964: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4633;

    // 0x1812b3a5f: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x56;

    // 0x1812b3a65: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x25;
    *(uint8_t*)0x7fff001fedae = 0xf4;
    *(uint8_t*)0x7fff001fedad = 0x64;
    *(uint8_t*)0x7fff001fedac = 0x86;
    *(uint8_t*)0x7fff001fedab = 0xe7;
    *(uint8_t*)0x7fff001fedaa = 0xed;
    *(uint8_t*)0x7fff001feda9 = 0x2b;
    *(uint64_t*)0x7fff001feda8 = v2796;

    // 0x1812b3a8b: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4985;

    // 0x1812b3ad8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x343cf2bffb07ed49;

    // 0x1812b3b42: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5135;

    // 0x1812b3b4c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t392;
    *(uint8_t*)0x7fff001fee26 = t393;
    *(uint8_t*)0x7fff001fee25 = t394;
    *(uint8_t*)0x7fff001fee24 = t395;
    *(uint8_t*)0x7fff001fee23 = t396;
    *(uint8_t*)0x7fff001fee22 = t397;
    *(uint8_t*)0x7fff001fee21 = t398;
    *(uint64_t*)0x7fff001fee20 = v5243;

    // 0x1812b3be5: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5451;

    // 0x1812b3c04: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5499;

    // 0x1812b3c18: mov ecx, r8d
    *(bytes<0>*)<sym> = t399;

    // 0x1812b3c1b: and ecx, eax
    *(bytes<0>*)<sym> = t400;

    // 0x1812b3c1d: add ecx, ecx
    *(bytes<0>*)<sym> = t401;

    // 0x1812b3c1f: lea esi, [r8 + rax]
    *(bytes<0>*)<sym> = t402;

    // 0x1812b3c28: and esi, ebx
    *(bytes<0>*)<sym> = t403;

    // 0x1812b3c2a: neg ecx
    *(bytes<0>*)<sym> = t404;

    // 0x1812b3c2c: lea r9d, [r8 + rcx]
    *(bytes<0>*)<sym> = t405;

    // 0x1812b3c30: add r9d, 0x2fc5d5
    *(bytes<0>*)<sym> = t406;

    // 0x1812b3c37: and r9d, ebx
    *(bytes<0>*)<sym> = t407;

    // 0x1812b3c48: and edi, 0x4ddf56
    *(bytes<0>*)<sym> = t408;

    // 0x1812b3c51: cmp esi, eax
    *(bytes<0>*)<sym> = t409;

    // 0x1812b3c5a: cmp r9d, esi
    *(bytes<0>*)<sym> = t410;

    // 0x1812b3c61: add r14d, r15d
    *(bytes<0>*)<sym> = t411;

    // 0x1812b3c6a: lea esi, [r14 + r13]
    *(bytes<0>*)<sym> = t412;

    // 0x1812b3c70: and ecx, ebx
    *(bytes<0>*)<sym> = t413;

    // 0x1812b3c72: sub esi, edi
    *(bytes<0>*)<sym> = t414;

    // 0x1812b3c74: sub esi, r10d
    *(bytes<0>*)<sym> = t415;

    // 0x1812b3c79: and edx, ebx
    *(bytes<0>*)<sym> = t416;

    // 0x1812b3c8d: and r8d, 0x15fd
    *(bytes<0>*)<sym> = t417;

    // 0x1812b3c96: cmp ecx, r13d
    *(bytes<0>*)<sym> = t418;

    // 0x1812b3c9e: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = t419;

    // 0x1812b3ca8: and ebx, r15d
    *(bytes<0>*)<sym> = t420;

    // 0x1812b3cab: or ebx, eax
    *(bytes<0>*)<sym> = t421;

    // 0x1812b3caf: cmp edx, ecx
    *(bytes<0>*)<sym> = t422;

    // 0x1812b3cbc: mov qword ptr [r14], rcx
    *(uint8_t*)0x7fff001fee47 = t423;
    *(uint8_t*)0x7fff001fee46 = t424;
    *(uint8_t*)0x7fff001fee45 = t425;
    *(uint8_t*)0x7fff001fee44 = t426;
    *(uint8_t*)0x7fff001fee43 = t427;
    *(uint8_t*)0x7fff001fee42 = t428;
    *(uint8_t*)0x7fff001fee41 = t429;
    *(uint64_t*)0x7fff001fee40 = v5811;

    // 0x1812b3cbf: mov qword ptr [r14 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t430;
    *(uint8_t*)0x7fff001fee7e = t431;
    *(uint8_t*)0x7fff001fee7d = t432;
    *(uint8_t*)0x7fff001fee7c = t433;
    *(uint8_t*)0x7fff001fee7b = t434;
    *(uint8_t*)0x7fff001fee7a = t435;
    *(uint8_t*)0x7fff001fee79 = t436;
    *(uint64_t*)0x7fff001fee78 = v5521;

    // 0x1812b3cc8: or edi, r10d
    *(bytes<0>*)<sym> = t437;

    // 0x1812b3cce: and ecx, r10d
    *(bytes<0>*)<sym> = t438;

    // 0x1812b3cd1: or ecx, eax
    *(bytes<0>*)<sym> = t439;

    // 0x1812b3cd3: add ecx, r8d
    *(bytes<0>*)<sym> = t440;

    // 0x1812b3cd6: add ebx, r9d
    *(bytes<0>*)<sym> = t441;

    // 0x1812b3cd9: sub ebx, ecx
    *(bytes<0>*)<sym> = t442;

    // 0x1812b3ce8: add ebx, 0xafe
    *(bytes<0>*)<sym> = t443;

    // 0x1812b3d88: mov qword ptr [r14 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t444;
    *(uint8_t*)0x7fff001feebe = t445;
    *(uint8_t*)0x7fff001feebd = t446;
    *(uint8_t*)0x7fff001feebc = t447;
    *(uint8_t*)0x7fff001feebb = t448;
    *(uint8_t*)0x7fff001feeba = t449;
    *(uint8_t*)0x7fff001feeb9 = t450;
    *(uint64_t*)0x7fff001feeb8 = v6108;

    // 0x1812b3e16: mov qword ptr [r14 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t451;
    *(uint8_t*)0x7fff001feec6 = t452;
    *(uint8_t*)0x7fff001feec5 = t453;
    *(uint8_t*)0x7fff001feec4 = t454;
    *(uint8_t*)0x7fff001feec3 = t455;
    *(uint8_t*)0x7fff001feec2 = t456;
    *(uint8_t*)0x7fff001feec1 = t457;
    *(uint64_t*)0x7fff001feec0 = v6314;

    // 0x1812b3e8a: mov qword ptr [r14 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t458;
    *(uint8_t*)0x7fff001fef0e = t459;
    *(uint8_t*)0x7fff001fef0d = t460;
    *(uint8_t*)0x7fff001fef0c = t461;
    *(uint8_t*)0x7fff001fef0b = t462;
    *(uint8_t*)0x7fff001fef0a = t463;
    *(uint8_t*)0x7fff001fef09 = t464;
    *(uint64_t*)0x7fff001fef08 = v6477;

    // 0x1812b3ea8: mov eax, r8d
    *(bytes<0>*)<sym> = t465;

    // 0x1812b3ec4: movzx eax, al
    *(bytes<0>*)<sym> = t466;
    *(bytes<0>*)<sym> = t467;

    // 0x1812b3ef4: mov qword ptr [r14 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t468;
    *(uint8_t*)0x7fff001fef3e = t469;
    *(uint8_t*)0x7fff001fef3d = t470;
    *(uint8_t*)0x7fff001fef3c = t471;
    *(uint8_t*)0x7fff001fef3b = t472;
    *(uint8_t*)0x7fff001fef3a = t473;
    *(uint8_t*)0x7fff001fef39 = t474;
    *(uint64_t*)0x7fff001fef38 = v6610;

    // 0x1812b3f1f: mov qword ptr [r14 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t475;
    *(uint8_t*)0x7fff001fef7e = t476;
    *(uint8_t*)0x7fff001fef7d = t477;
    *(uint8_t*)0x7fff001fef7c = t478;
    *(uint8_t*)0x7fff001fef7b = t479;
    *(uint8_t*)0x7fff001fef7a = t480;
    *(uint8_t*)0x7fff001fef79 = t481;
    *(uint64_t*)0x7fff001fef78 = v6656;

    // 0x1812b3f59: mov qword ptr [r14 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t482;
    *(uint8_t*)0x7fff001fefde = t483;
    *(uint8_t*)0x7fff001fefdd = t484;
    *(uint8_t*)0x7fff001fefdc = t485;
    *(uint8_t*)0x7fff001fefdb = t486;
    *(uint8_t*)0x7fff001fefda = t487;
    *(uint8_t*)0x7fff001fefd9 = t488;
    *(uint64_t*)0x7fff001fefd8 = v6713;

    // 0x1803bf944: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xf9;
    *(uint64_t*)0x7fff001fee38 = 0x1803bf949;

    // 0x1803bf951: call 0x1800cb4cf
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xf9;
    *(uint64_t*)0x7fff001feff8 = 0x1803bf956;

    // 0x1800cb4cf: push r15
    *(uint8_t*)0x7fff001feff7 = t489;
    *(uint8_t*)0x7fff001feff6 = t490;
    *(uint8_t*)0x7fff001feff5 = t491;
    *(uint8_t*)0x7fff001feff4 = t492;
    *(uint8_t*)0x7fff001feff3 = t493;
    *(uint8_t*)0x7fff001feff2 = t494;
    *(uint8_t*)0x7fff001feff1 = t495;
    *(uint64_t*)0x7fff001feff0 = v6972;

    // 0x1800cb4d1: push r14
    *(uint8_t*)0x7fff001fefef = t496;
    *(uint8_t*)0x7fff001fefee = t497;
    *(uint8_t*)0x7fff001fefed = t498;
    *(uint8_t*)0x7fff001fefec = t499;
    *(uint8_t*)0x7fff001fefeb = t500;
    *(uint8_t*)0x7fff001fefea = t501;
    *(uint8_t*)0x7fff001fefe9 = t502;
    *(uint64_t*)0x7fff001fefe8 = v6976;

    // 0x1800cb4d3: push r12
    *(uint8_t*)0x7fff001fefe7 = t503;
    *(uint8_t*)0x7fff001fefe6 = t504;
    *(uint8_t*)0x7fff001fefe5 = t505;
    *(uint8_t*)0x7fff001fefe4 = t506;
    *(uint8_t*)0x7fff001fefe3 = t507;
    *(uint8_t*)0x7fff001fefe2 = t508;
    *(uint8_t*)0x7fff001fefe1 = t509;
    *(uint64_t*)0x7fff001fefe0 = v6986;

    // 0x1800cb4d5: push rsi
    *(uint8_t*)0x7fff001fefdf = t510;
    *(uint8_t*)0x7fff001fefde = t511;
    *(uint8_t*)0x7fff001fefdd = t512;
    *(uint8_t*)0x7fff001fefdc = t513;
    *(uint8_t*)0x7fff001fefdb = t514;
    *(uint8_t*)0x7fff001fefda = t515;
    *(uint8_t*)0x7fff001fefd9 = t516;
    *(uint64_t*)0x7fff001fefd8 = v6992;

    // 0x1800cb4d6: push rdi
    *(uint8_t*)0x7fff001fefd7 = t517;
    *(uint8_t*)0x7fff001fefd6 = t518;
    *(uint8_t*)0x7fff001fefd5 = t519;
    *(uint8_t*)0x7fff001fefd4 = t520;
    *(uint8_t*)0x7fff001fefd3 = t521;
    *(uint8_t*)0x7fff001fefd2 = t522;
    *(uint8_t*)0x7fff001fefd1 = t523;
    *(uint64_t*)0x7fff001fefd0 = v6950;

    // 0x1800cb4d7: push rbx
    *(uint8_t*)0x7fff001fefcf = t524;
    *(uint8_t*)0x7fff001fefce = t525;
    *(uint8_t*)0x7fff001fefcd = t526;
    *(uint8_t*)0x7fff001fefcc = t527;
    *(uint8_t*)0x7fff001fefcb = t528;
    *(uint8_t*)0x7fff001fefca = t529;
    *(uint8_t*)0x7fff001fefc9 = t530;
    *(uint64_t*)0x7fff001fefc8 = v6984;

    // 0x1800cb4e2: mov edi, edx
    *(bytes<0>*)<sym> = t531;

    // 0x1800cb564: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0xc;
    *(uint8_t*)0x7fff001fef89 = 0xb5;
    *(uint64_t*)0x7fff001fef88 = 0x1800cb567;

    // 0x371f807e272cf080: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t532;
    *(uint8_t*)0x738e89063da4688c = t532;

    // 0x371f807e272cf082: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t533;
    *(uint8_t*)0x738e89063da4688c = t533;

    // 0x371f807e272cf084: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t534;
    *(uint8_t*)0x738e89063da4688c = t534;

    // 0x371f807e272cf086: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t535;
    *(uint8_t*)0x738e89063da4688c = t535;

    // 0x371f807e272cf088: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t536;
    *(uint8_t*)0x738e89063da4688c = t536;

    // 0x371f807e272cf08a: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t537;
    *(uint8_t*)0x738e89063da4688c = t537;

    // 0x371f807e272cf08c: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t538;
    *(uint8_t*)0x738e89063da4688c = t538;

    // 0x371f807e272cf08e: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t539;
    *(uint8_t*)0x738e89063da4688c = t539;

    // 0x371f807e272cf090: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t540;
    *(uint8_t*)0x738e89063da4688c = t540;

    // 0x371f807e272cf092: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t541;
    *(uint8_t*)0x738e89063da4688c = t541;

    // 0x371f807e272cf094: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t542;
    *(uint8_t*)0x738e89063da4688c = t542;

    // 0x371f807e272cf096: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t543;
    *(uint8_t*)0x738e89063da4688c = t543;

    // 0x371f807e272cf098: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t544;
    *(uint8_t*)0x738e89063da4688c = t544;

    // 0x371f807e272cf09a: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t545;
    *(uint8_t*)0x738e89063da4688c = t545;

    // 0x371f807e272cf09c: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t546;
    *(uint8_t*)0x738e89063da4688c = t546;

    // 0x371f807e272cf09e: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t547;
    *(uint8_t*)0x738e89063da4688c = t547;

    // 0x371f807e272cf0a0: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t548;
    *(uint8_t*)0x738e89063da4688c = t548;

    // 0x371f807e272cf0a2: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t549;
    *(uint8_t*)0x738e89063da4688c = t549;

    // 0x371f807e272cf0a4: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t550;
    *(uint8_t*)0x738e89063da4688c = t550;

    // 0x371f807e272cf0a6: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t551;
    *(uint8_t*)0x738e89063da4688c = t551;

    // 0x371f807e272cf0a8: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t552;
    *(uint8_t*)0x738e89063da4688c = t552;

    // 0x371f807e272cf0aa: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t553;
    *(uint8_t*)0x738e89063da4688c = t553;

    // 0x371f807e272cf0ac: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t554;
    *(uint8_t*)0x738e89063da4688c = t554;

    // 0x371f807e272cf0ae: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t555;
    *(uint8_t*)0x738e89063da4688c = t555;

    // 0x371f807e272cf0b0: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t556;
    *(uint8_t*)0x738e89063da4688c = t556;

    // 0x371f807e272cf0b2: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t557;
    *(uint8_t*)0x738e89063da4688c = t557;

    // 0x371f807e272cf0b4: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t558;
    *(uint8_t*)0x738e89063da4688c = t558;

    // 0x371f807e272cf0b6: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t559;
    *(uint8_t*)0x738e89063da4688c = t559;

    // 0x371f807e272cf0b8: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t560;
    *(uint8_t*)0x738e89063da4688c = t560;

    // 0x371f807e272cf0ba: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t561;
    *(uint8_t*)0x738e89063da4688c = t561;

    // 0x371f807e272cf0bc: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t562;
    *(uint8_t*)0x738e89063da4688c = t562;

    // 0x371f807e272cf0be: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t563;
    *(uint8_t*)0x738e89063da4688c = t563;

    // 0x371f807e272cf0c0: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t564;
    *(uint8_t*)0x738e89063da4688c = t564;

    // 0x371f807e272cf0c2: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t565;
    *(uint8_t*)0x738e89063da4688c = t565;

    // 0x371f807e272cf0c4: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t566;
    *(uint8_t*)0x738e89063da4688c = t566;

    // 0x371f807e272cf0c6: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t567;
    *(uint8_t*)0x738e89063da4688c = t567;

    // 0x371f807e272cf0c8: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t568;
    *(uint8_t*)0x738e89063da4688c = t568;

    // 0x371f807e272cf0ca: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t569;
    *(uint8_t*)0x738e89063da4688c = t569;

    // 0x371f807e272cf0cc: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t570;
    *(uint8_t*)0x738e89063da4688c = t570;

    // 0x371f807e272cf0ce: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t571;
    *(uint8_t*)0x738e89063da4688c = t571;

    // 0x371f807e272cf0d0: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t572;
    *(uint8_t*)0x738e89063da4688c = t572;

    // 0x371f807e272cf0d2: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t573;
    *(uint8_t*)0x738e89063da4688c = t573;

    // 0x371f807e272cf0d4: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t574;
    *(uint8_t*)0x738e89063da4688c = t574;
```
