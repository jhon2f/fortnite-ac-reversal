# Devirtualized pseudocode — chain driver_1403f0c66

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f0c66` |
| seed | `0x76d0f54f5f667997` |
| insns_emulated | `3170` |
| expected_insns | `615` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048b33` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 651 |
| raw mem_writes | 5875 |
| stmts after lifting | 1736 |
| constant-only writes before fold | 904 |
| constant-only writes after fold  | 904 |
| byte-stores coalesced | 98 |
| stmts killed by DCE | 428 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.59 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048b35
```

## CSE common sub-expressions

```
    t1 = (v3559 ^ v3555)
    t2 = (v3561 * v3555)
    t3 = (v3572 >> 0x3c)
    t4 = (v3581 >> 0x20)
    t5 = (v3583 >> (zext<64>(extract<7:0>(v3574)) & 0x3f))
    t6 = (v3599 ^ v3597)
    t7 = (v3601 * v3597)
    t8 = (v3612 >> 0x3c)
    t9 = (v3621 >> 0x20)
   t10 = (v3623 >> (zext<64>(extract<7:0>(v3614)) & 0x3f))
   t11 = (v3590 ^ v3568)
   t12 = (v3637 * v3555)
   t13 = (v3630 ^ v3608)
   t14 = (v3648 * v3597)
   t15 = (v3661 ^ v3659)
   t16 = (v3663 * v3659)
   t17 = (v3674 >> 0x3c)
   t18 = (v3683 >> 0x20)
   t19 = (v3685 >> (zext<64>(extract<7:0>(v3676)) & 0x3f))
   t20 = (v3692 ^ v3670)
   t21 = (v3699 * v3659)
   t22 = (v3706 ^ v3655)
   t23 = (v3719 ^ v3717)
   t24 = (v3721 * v3717)
   t25 = (v3732 >> 0x3c)
   t26 = (v3741 >> 0x20)
   t27 = (v3743 >> (zext<64>(extract<7:0>(v3734)) & 0x3f))
   t28 = (v3757 ^ v3710)
   t29 = (v3750 ^ v3728)
   t30 = (v3766 * v3717)
   t31 = (v3773 ^ v3655)
   t32 = (v3784 ^ v3777)
   t33 = (v3644 ^ v3655)
   t34 = (v3811 + v3793)
   t35 = (v3786 | v3759)
   t36 = concat(0x0, ((v3833 == 1) ? 0x1 : 0x0))
   t37 = (v3839 ^ v3837)
   t38 = (v3841 * v3837)
   t39 = (v3852 >> 0x3c)
   t40 = (v3861 >> 0x20)
   t41 = (v3863 >> (zext<64>(extract<7:0>(v3854)) & 0x3f))
   t42 = (v3870 ^ v3848)
   t43 = (v3877 * v3837)
   t44 = (v3884 ^ v3655)
   t45 = concat(0x0, ((v3903 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3909)
   t47 = (v3932 ^ v3930)
   t48 = (v3934 * v3930)
   t49 = (v3945 >> 0x3c)
   t50 = (v3954 >> 0x20)
   t51 = (v3956 >> (zext<64>(extract<7:0>(v3947)) & 0x3f))
   t52 = (v3972 ^ v3970)
   t53 = (v3974 * v3970)
   t54 = (v3985 >> 0x3c)
   t55 = (v3994 >> 0x20)
   t56 = (v3996 >> (zext<64>(extract<7:0>(v3987)) & 0x3f))
   t57 = (v3963 ^ v3941)
   t58 = (v4010 * v3930)
   t59 = (v4003 ^ v3981)
   t60 = (v4021 * v3970)
   t61 = (v4028 ^ v4017)
   t62 = (v4039 ^ v4032)
   t63 = (v4050 ^ v4048)
   t64 = (v4052 * v4048)
   t65 = (v4063 >> 0x3c)
   t66 = (v4072 >> 0x20)
   t67 = (v4074 >> (zext<64>(extract<7:0>(v4065)) & 0x3f))
   t68 = (v4081 ^ v4059)
   t69 = (v4088 * v4048)
   t70 = (v4095 ^ v4017)
   t71 = (v4106 ^ v4099)
   t72 = (v4117 ^ v4115)
   t73 = (v4119 * v4115)
   t74 = (v4130 >> 0x3c)
   t75 = (v4139 >> 0x20)
   t76 = (v4141 >> (zext<64>(extract<7:0>(v4132)) & 0x3f))
   t77 = (v4108 | v4041)
   t78 = (v4148 ^ v4126)
   t79 = (v4162 * v4115)
   t80 = (v4169 ^ v4017)
   t81 = (v4180 ^ v4173)
   t82 = (v3813 * v3917)
   t83 = (v4215 - v4189)
   t84 = (v4182 | v4155)
   t85 = concat(0x0, ((v4234 == 1) ? 0x1 : 0x0))
   t86 = (v4251 ^ v4249)
   t87 = (v4253 * v4249)
   t88 = (v4264 >> 0x3c)
   t89 = (v4284 >> 0x20)
   t90 = (v4286 >> (zext<64>(extract<7:0>(v4266)) & 0x3f))
   t91 = (v4293 ^ v4260)
   t92 = (v4300 * v4249)
   t93 = (v4307 ^ v4017)
   t94 = (v4337 - v4329)
   t95 = (v4347 + v4339)
   t96 = (v4374 - v4329)
   t97 = (v4775 - v4329)
   t98 = (v4801 + v4793)
   t99 = (v4329 + v2792)
  t100 = (v4835 + v4827)
  t101 = (v4883 & v4885)
  t102 = (v4887 + v4887)
  t103 = (v4902 + v4885)
  t104 = (v4904 - v4894)
  t105 = (v4952 * v4924)
  t106 = (v4965 & v4963)
  t107 = (v4912 & v4963)
  t108 = (v4981 >> 0x28)
  t109 = (v4885 >> 0x27)
  t110 = zext<?>(v4997)
  t111 = zext<?>(v5013)
  t112 = (v4914 & v4963)
  t113 = zext<?>(v5037)
  t114 = zext<?>(v5046)
  t115 = (v5047 << 0x28)
  t116 = (v5062 + v5055)
  t117 = (v5070 - v4959)
  t118 = (v4924 - v4959)
  t119 = (v5165 - v5163)
  t120 = (v5167 - v5156)
  t121 = (v5183 + v5175)
  t122 = (v5237 * v5239)
  t123 = (v5241 + v5163)
  t124 = (v5163 - v3793)
  t125 = (v5261 + v5253)
  t126 = (v5185 * v5318)
  t127 = (v5203 + v5325)
  t128 = (v5359 - v5352)
  t129 = (v5369 + v5361)
  t130 = (v5371 * v5318)
  t131 = (v5381 + v5389)
  t132 = (v5441 * v5318)
  t133 = (v5466 * v5468)
  t134 = (v5318 * v3356)
  t135 = (v5253 + v4311)
  t136 = (v5622 + v5614)
  t137 = (v5636 + v5545)
  t138 = (v5656 + v5654)
  t139 = (v5685 * v3910)
  t140 = (v5691 + v5687)
  t141 = (v5713 + v5705)
  t142 = (v5735 + v5727)
  t143 = (v5773 + v5765)
  t144 = (v5775 + v4862)
  t145 = (v6028 * v6026)
  t146 = (v6034 >> 0x20)
  t147 = (v6043 >> 0x3c)
  t148 = (v6036 >> (zext<64>(extract<7:0>(v6045)) & 0x3f))
  t149 = (v6052 ^ v6030)
  t150 = (v6059 * v6026)
  t151 = (v6066 ^ v6020)
  t152 = (v6077 * v6070)
  t153 = (v6083 ^ v6079)
  t154 = (v6085 * v6018)
  t155 = (v6096 * v6070)
  t156 = -(v6098)
  t157 = (v6114 * v6070)
  t158 = -(v6116)
  t159 = (v6132 * v6070)
  t160 = (v6138 ^ v6020)
  t161 = (v6140 ^ v6134)
  t162 = (v6022 * v6070)
  t163 = (v6174 - v6170)
  t164 = extract<63:56>(v2048)
  t165 = extract<55:48>(v2048)
  t166 = extract<47:40>(v2048)
  t167 = extract<39:32>(v2048)
  t168 = extract<31:24>(v2048)
  t169 = extract<23:16>(v2048)
  t170 = extract<15:8>(v2048)
  t171 = extract<63:56>(v2050)
  t172 = extract<55:48>(v2050)
  t173 = extract<47:40>(v2050)
  t174 = extract<39:32>(v2050)
  t175 = extract<31:24>(v2050)
  t176 = extract<23:16>(v2050)
  t177 = extract<15:8>(v2050)
  t178 = extract<63:56>(v2054)
  t179 = extract<55:48>(v2054)
  t180 = extract<47:40>(v2054)
  t181 = extract<39:32>(v2054)
  t182 = extract<31:24>(v2054)
  t183 = extract<23:16>(v2054)
  t184 = extract<15:8>(v2054)
  t185 = extract<63:56>(v2058)
  t186 = extract<55:48>(v2058)
  t187 = extract<47:40>(v2058)
  t188 = extract<39:32>(v2058)
  t189 = extract<31:24>(v2058)
  t190 = extract<23:16>(v2058)
  t191 = extract<15:8>(v2058)
  t192 = extract<63:56>(v2056)
  t193 = extract<55:48>(v2056)
  t194 = extract<47:40>(v2056)
  t195 = extract<39:32>(v2056)
  t196 = extract<31:24>(v2056)
  t197 = extract<23:16>(v2056)
  t198 = extract<15:8>(v2056)
  t199 = extract<63:56>(v2051)
  t200 = extract<55:48>(v2051)
  t201 = extract<47:40>(v2051)
  t202 = extract<39:32>(v2051)
  t203 = extract<31:24>(v2051)
  t204 = extract<23:16>(v2051)
  t205 = extract<15:8>(v2051)
  t206 = extract<63:56>(v2053)
  t207 = extract<55:48>(v2053)
  t208 = extract<47:40>(v2053)
  t209 = extract<39:32>(v2053)
  t210 = extract<31:24>(v2053)
  t211 = extract<23:16>(v2053)
  t212 = extract<15:8>(v2053)
  t213 = extract<63:56>(v2055)
  t214 = extract<55:48>(v2055)
  t215 = extract<47:40>(v2055)
  t216 = extract<39:32>(v2055)
  t217 = extract<31:24>(v2055)
  t218 = extract<23:16>(v2055)
  t219 = extract<15:8>(v2055)
  t220 = extract<63:56>(v2057)
  t221 = extract<55:48>(v2057)
  t222 = extract<47:40>(v2057)
  t223 = extract<39:32>(v2057)
  t224 = extract<31:24>(v2057)
  t225 = extract<23:16>(v2057)
  t226 = extract<15:8>(v2057)
  t227 = extract<63:56>(v2403)
  t228 = extract<55:48>(v2403)
  t229 = extract<47:40>(v2403)
  t230 = extract<39:32>(v2403)
  t231 = extract<31:24>(v2403)
  t232 = extract<23:16>(v2403)
  t233 = extract<15:8>(v2403)
  t234 = extract<63:56>(v2059)
  t235 = extract<55:48>(v2059)
  t236 = extract<47:40>(v2059)
  t237 = extract<39:32>(v2059)
  t238 = extract<31:24>(v2059)
  t239 = extract<23:16>(v2059)
  t240 = extract<15:8>(v2059)
  t241 = extract<63:56>(v2049)
  t242 = extract<55:48>(v2049)
  t243 = extract<47:40>(v2049)
  t244 = extract<39:32>(v2049)
  t245 = extract<31:24>(v2049)
  t246 = extract<23:16>(v2049)
  t247 = extract<15:8>(v2049)
  t248 = extract<63:56>(v2807)
  t249 = extract<55:48>(v2807)
  t250 = extract<47:40>(v2807)
  t251 = extract<39:32>(v2807)
  t252 = extract<31:24>(v2807)
  t253 = extract<23:16>(v2807)
  t254 = extract<15:8>(v2807)
  t255 = extract<63:56>(v2822)
  t256 = extract<55:48>(v2822)
  t257 = extract<47:40>(v2822)
  t258 = extract<39:32>(v2822)
  t259 = extract<31:24>(v2822)
  t260 = extract<23:16>(v2822)
  t261 = extract<15:8>(v2822)
  t262 = extract<63:56>(v2930)
  t263 = extract<55:48>(v2930)
  t264 = extract<47:40>(v2930)
  t265 = extract<39:32>(v2930)
  t266 = extract<31:24>(v2930)
  t267 = extract<23:16>(v2930)
  t268 = extract<15:8>(v2930)
  t269 = extract<63:56>(v2956)
  t270 = extract<55:48>(v2956)
  t271 = extract<47:40>(v2956)
  t272 = extract<39:32>(v2956)
  t273 = extract<31:24>(v2956)
  t274 = extract<23:16>(v2956)
  t275 = extract<15:8>(v2956)
  t276 = extract<63:56>(v2820)
  t277 = extract<55:48>(v2820)
  t278 = extract<47:40>(v2820)
  t279 = extract<39:32>(v2820)
  t280 = extract<31:24>(v2820)
  t281 = extract<23:16>(v2820)
  t282 = extract<15:8>(v2820)
  t283 = extract<63:56>(v3337)
  t284 = extract<55:48>(v3337)
  t285 = extract<47:40>(v3337)
  t286 = extract<39:32>(v3337)
  t287 = extract<31:24>(v3337)
  t288 = extract<23:16>(v3337)
  t289 = extract<15:8>(v3337)
  t290 = extract<63:56>(v3356)
  t291 = extract<55:48>(v3356)
  t292 = extract<47:40>(v3356)
  t293 = extract<39:32>(v3356)
  t294 = extract<31:24>(v3356)
  t295 = extract<23:16>(v3356)
  t296 = extract<15:8>(v3356)
  t297 = extract<63:56>(v3793)
  t298 = extract<55:48>(v3793)
  t299 = extract<47:40>(v3793)
  t300 = extract<39:32>(v3793)
  t301 = extract<31:24>(v3793)
  t302 = extract<23:16>(v3793)
  t303 = extract<15:8>(v3793)
  t304 = (v3888 - v3895)
  t305 = (extract<31:0>(v3907) & extract<31:0>(v3835))
  t306 = extract<63:56>(v3910)
  t307 = extract<55:48>(v3910)
  t308 = extract<47:40>(v3910)
  t309 = extract<39:32>(v3910)
  t310 = extract<31:24>(v3909)
  t311 = extract<23:16>(v3909)
  t312 = extract<15:8>(v3909)
  t313 = extract<63:56>(v4311)
  t314 = extract<55:48>(v4311)
  t315 = extract<47:40>(v4311)
  t316 = extract<39:32>(v4311)
  t317 = extract<31:24>(v4311)
  t318 = extract<23:16>(v4311)
  t319 = extract<15:8>(v4311)
  t320 = extract<63:56>(v4862)
  t321 = extract<55:48>(v4862)
  t322 = extract<47:40>(v4862)
  t323 = extract<39:32>(v4862)
  t324 = extract<31:24>(v4862)
  t325 = extract<23:16>(v4862)
  t326 = extract<15:8>(v4862)
  t327 = (extract<31:0>(v4990) & 0x6983e5)
  t328 = (v4974 - v4967)
  t329 = (extract<31:0>(v4983) + zext<?>(v5007))
  t330 = (v4974 - v5022)
  t331 = (v5013 - (v4997 + zext<?>(v5031)))
  t332 = (v5037 + 0xffb4c1f2)
  t333 = extract<63:56>(v4870)
  t334 = extract<55:48>(v4870)
  t335 = extract<47:40>(v4870)
  t336 = extract<39:32>(v4870)
  t337 = extract<31:24>(v4870)
  t338 = extract<23:16>(v4870)
  t339 = extract<15:8>(v4870)
  t340 = extract<63:56>(v5122)
  t341 = extract<55:48>(v5122)
  t342 = extract<47:40>(v5122)
  t343 = extract<39:32>(v5122)
  t344 = extract<31:24>(v5122)
  t345 = extract<23:16>(v5122)
  t346 = extract<15:8>(v5122)
  t347 = extract<63:56>(v5329)
  t348 = extract<55:48>(v5329)
  t349 = extract<47:40>(v5329)
  t350 = extract<39:32>(v5329)
  t351 = extract<31:24>(v5329)
  t352 = extract<23:16>(v5329)
  t353 = extract<15:8>(v5329)
  t354 = extract<63:56>(v5393)
  t355 = extract<55:48>(v5393)
  t356 = extract<47:40>(v5393)
  t357 = extract<39:32>(v5393)
  t358 = extract<31:24>(v5393)
  t359 = extract<23:16>(v5393)
  t360 = extract<15:8>(v5393)
  t361 = extract<63:56>(v5447)
  t362 = extract<55:48>(v5447)
  t363 = extract<47:40>(v5447)
  t364 = extract<39:32>(v5447)
  t365 = extract<31:24>(v5447)
  t366 = extract<23:16>(v5447)
  t367 = extract<15:8>(v5447)
  t368 = extract<63:56>(v5478)
  t369 = extract<55:48>(v5478)
  t370 = extract<47:40>(v5478)
  t371 = extract<39:32>(v5478)
  t372 = extract<31:24>(v5478)
  t373 = extract<23:16>(v5478)
  t374 = extract<15:8>(v5478)
  t375 = extract<63:56>(v5501)
  t376 = extract<55:48>(v5501)
  t377 = extract<47:40>(v5501)
  t378 = extract<39:32>(v5501)
  t379 = extract<31:24>(v5501)
  t380 = extract<23:16>(v5501)
  t381 = extract<15:8>(v5501)
  t382 = extract<63:56>(v5666)
  t383 = extract<55:48>(v5666)
  t384 = extract<47:40>(v5666)
  t385 = extract<39:32>(v5666)
  t386 = extract<31:24>(v5666)
  t387 = extract<23:16>(v5666)
  t388 = extract<15:8>(v5666)
  t389 = extract<63:56>(v5855)
  t390 = extract<55:48>(v5855)
  t391 = extract<47:40>(v5855)
  t392 = extract<39:32>(v5855)
  t393 = extract<31:24>(v5855)
  t394 = extract<23:16>(v5855)
  t395 = extract<15:8>(v5855)
  t396 = extract<63:56>(v5831)
  t397 = extract<55:48>(v5831)
  t398 = extract<47:40>(v5831)
  t399 = extract<39:32>(v5831)
  t400 = extract<31:24>(v5831)
  t401 = extract<23:16>(v5831)
  t402 = extract<15:8>(v5831)
  t403 = extract<63:56>(v5853)
  t404 = extract<55:48>(v5853)
  t405 = extract<47:40>(v5853)
  t406 = extract<39:32>(v5853)
  t407 = extract<31:24>(v5853)
  t408 = extract<23:16>(v5853)
  t409 = extract<15:8>(v5853)
  t410 = extract<63:56>(v5839)
  t411 = extract<55:48>(v5839)
  t412 = extract<47:40>(v5839)
  t413 = extract<39:32>(v5839)
  t414 = extract<31:24>(v5839)
  t415 = extract<23:16>(v5839)
  t416 = extract<15:8>(v5839)
  t417 = extract<63:56>(v5871)
  t418 = extract<55:48>(v5871)
  t419 = extract<47:40>(v5871)
  t420 = extract<39:32>(v5871)
  t421 = extract<31:24>(v5871)
  t422 = extract<23:16>(v5871)
  t423 = extract<15:8>(v5871)
  t424 = extract<63:56>(v5861)
  t425 = extract<55:48>(v5861)
  t426 = extract<47:40>(v5861)
  t427 = extract<39:32>(v5861)
  t428 = extract<31:24>(v5861)
  t429 = extract<23:16>(v5861)
  t430 = extract<15:8>(v5861)
  t431 = extract<63:56>(v5869)
  t432 = extract<55:48>(v5869)
  t433 = extract<47:40>(v5869)
  t434 = extract<39:32>(v5869)
  t435 = extract<31:24>(v5869)
  t436 = extract<23:16>(v5869)
  t437 = extract<15:8>(v5869)
  t438 = extract<63:56>(v5875)
  t439 = extract<55:48>(v5875)
  t440 = extract<47:40>(v5875)
  t441 = extract<39:32>(v5875)
  t442 = extract<31:24>(v5875)
  t443 = extract<23:16>(v5875)
  t444 = extract<15:8>(v5875)
  t445 = extract<7:0>(v6176)
  t446 = (0x2 * extract<7:0>(v6176))
  t447 = (0x3 * extract<7:0>(v6176))
  t448 = (0x4 * extract<7:0>(v6176))
  t449 = (0x5 * extract<7:0>(v6176))
  t450 = (0x6 * extract<7:0>(v6176))
  t451 = (0x7 * extract<7:0>(v6176))
  t452 = (0x8 * extract<7:0>(v6176))
  t453 = (0x9 * extract<7:0>(v6176))
  t454 = (0xa * extract<7:0>(v6176))
  t455 = (0xb * extract<7:0>(v6176))
  t456 = (0xc * extract<7:0>(v6176))
  t457 = (0xd * extract<7:0>(v6176))
  t458 = (0xe * extract<7:0>(v6176))
  t459 = (0xf * extract<7:0>(v6176))
  t460 = (0x10 * extract<7:0>(v6176))
  t461 = (0x11 * extract<7:0>(v6176))
  t462 = (0x12 * extract<7:0>(v6176))
  t463 = (0x13 * extract<7:0>(v6176))
  t464 = (0x14 * extract<7:0>(v6176))
  t465 = (0x15 * extract<7:0>(v6176))
  t466 = (0x16 * extract<7:0>(v6176))
  t467 = (0x17 * extract<7:0>(v6176))
  t468 = (0x18 * extract<7:0>(v6176))
  t469 = (0x19 * extract<7:0>(v6176))
  t470 = (0x1a * extract<7:0>(v6176))
  t471 = (0x1b * extract<7:0>(v6176))
  t472 = (0x1c * extract<7:0>(v6176))
  t473 = (0x1d * extract<7:0>(v6176))
  t474 = (0x1e * extract<7:0>(v6176))
  t475 = (0x1f * extract<7:0>(v6176))
  t476 = (0x20 * extract<7:0>(v6176))
  t477 = (0x21 * extract<7:0>(v6176))
  t478 = (0x22 * extract<7:0>(v6176))
  t479 = (0x23 * extract<7:0>(v6176))
  t480 = (0x24 * extract<7:0>(v6176))
  t481 = (0x25 * extract<7:0>(v6176))
  t482 = (0x26 * extract<7:0>(v6176))
  t483 = (0x27 * extract<7:0>(v6176))
  t484 = (0x28 * extract<7:0>(v6176))
  t485 = (0x29 * extract<7:0>(v6176))
  t486 = (0x2a * extract<7:0>(v6176))
  t487 = (0x2b * extract<7:0>(v6176))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142878c5b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14124a458: mov rbp, rsp
    rbp = v2770;

    // 0x14124a462: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14124a46a: mov r14, qword ptr [r12 + 8]
    r14 = v2048;

    // 0x14124a46f: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14124a47b: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x14124a480: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14124a48c: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x14124a494: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14124a4c2: mov rax, rcx
    rax = v2867;

    // 0x14124a4d8: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14124a4eb: add rdi, r8
    rdi = v2903;

    // 0x14124a4ee: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x14124a4fd: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x14124a509: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x14124a518: mov r15, qword ptr [r12 + 0x100]
    r15 = v2055;

    // 0x14124a520: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x14124a54a: mov r8, rcx
    r8 = v2997;

    // 0x14124a564: add rdi, r9
    rdi = v3029;

    // 0x14124a582: mov rsi, rcx
    rsi = v2997;

    // 0x14124a59c: add rdi, r8
    rdi = v3091;

    // 0x14124a5c7: mov rbx, r9
    rbx = v3118;

    // 0x14124a5de: mov r8, rcx
    r8 = v2997;

    // 0x14124a5f8: add rdi, r9
    rdi = v3185;

    // 0x14124a616: mov r8, rcx
    r8 = v2997;

    // 0x14124a630: add rdi, r9
    rdi = v3247;

    // 0x14124a681: add r15, r8
    r15 = v2969;

    // 0x14124a68b: add r11, r8
    r11 = v2971;

    // 0x14124a6ad: mov r9, r8
    r9 = v3396;

    // 0x14124a6c0: sub rcx, rdi
    rcx = v3409;

    // 0x14124a6d3: add rsi, rdi
    rsi = v3435;

    // 0x14124a6de: add rsi, r8
    rsi = v3443;

    // 0x14124a6fb: mov r11, r10
    r11 = v2837;

    // 0x14124a722: add rcx, rdi
    rcx = v3522;

    // 0x14124a73d: mov r15, qword ptr [rbp - 0x28]
    r15 = v2822;

    // 0x14124a741: mov rdi, r15
    rdi = v3557;

    // 0x14124a744: xor rdi, rax
    rdi = t1;

    // 0x14124a747: imul rdi, rax
    rdi = t2;

    // 0x14124a74b: mov rcx, rdi
    rcx = v3568;

    // 0x14124a74e: shr rcx, 0x3c
    rcx = t3;

    // 0x14124a752: mov r10, rdi
    r10 = v3568;

    // 0x14124a755: shr r10, 0x20
    r10 = t4;

    // 0x14124a759: shr r10, cl
    r10 = t5;

    // 0x14124a766: mov r9, r15
    r9 = v3557;

    // 0x14124a769: xor r9, r8
    r9 = t6;

    // 0x14124a76c: imul r9, r8
    r9 = t7;

    // 0x14124a770: mov rcx, r9
    rcx = v3608;

    // 0x14124a773: shr rcx, 0x3c
    rcx = t8;

    // 0x14124a777: mov rsi, r9
    rsi = v3608;

    // 0x14124a77a: shr rsi, 0x20
    rsi = t9;

    // 0x14124a77e: shr rsi, cl
    rsi = t10;

    // 0x14124a781: xor r10, rdi
    r10 = t11;

    // 0x14124a784: imul r10, rax
    r10 = t12;

    // 0x14124a788: xor rsi, r9
    rsi = t13;

    // 0x14124a78b: imul rsi, r8
    rsi = t14;

    // 0x14124a799: mov r8, r15
    r8 = v3557;

    // 0x14124a79c: xor r8, rdi
    r8 = t15;

    // 0x14124a79f: imul r8, rdi
    r8 = t16;

    // 0x14124a7a3: mov rcx, r8
    rcx = v3670;

    // 0x14124a7a6: shr rcx, 0x3c
    rcx = t17;

    // 0x14124a7aa: mov rax, r8
    rax = v3670;

    // 0x14124a7ad: shr rax, 0x20
    rax = t18;

    // 0x14124a7b1: shr rax, cl
    rax = t19;

    // 0x14124a7b4: xor rax, r8
    rax = t20;

    // 0x14124a7b7: imul rax, rdi
    rax = t21;

    // 0x14124a7bb: xor rax, rsi
    rax = t22;

    // 0x14124a7c8: mov r8, r15
    r8 = v3557;

    // 0x14124a7cb: xor r8, rdi
    r8 = t23;

    // 0x14124a7ce: imul r8, rdi
    r8 = t24;

    // 0x14124a7d2: mov rcx, r8
    rcx = v3728;

    // 0x14124a7d5: shr rcx, 0x3c
    rcx = t25;

    // 0x14124a7d9: mov r9, r8
    r9 = v3728;

    // 0x14124a7dc: shr r9, 0x20
    r9 = t26;

    // 0x14124a7e0: shr r9, cl
    r9 = t27;

    // 0x14124a7ed: xor rcx, rax
    rcx = t28;

    // 0x14124a7f0: xor r9, r8
    r9 = t29;

    // 0x14124a7f3: imul r9, rdi
    r9 = t30;

    // 0x14124a7f7: xor r9, rsi
    r9 = t31;

    // 0x14124a804: xor r8, r9
    r8 = t32;

    // 0x14124a807: xor r10, rsi
    r10 = t33;

    // 0x14124a818: add rax, r10
    rax = t34;

    // 0x14124a81d: or r8, rcx
    r8 = t35;

    // 0x14124a820: sete dil
    rdi = t36;

    // 0x14124a82e: mov r9, r15
    r9 = v3557;

    // 0x14124a831: xor r9, r8
    r9 = t37;

    // 0x14124a834: imul r9, r8
    r9 = t38;

    // 0x14124a838: mov rcx, r9
    rcx = v3848;

    // 0x14124a83b: shr rcx, 0x3c
    rcx = t39;

    // 0x14124a83f: mov rbx, r9
    rbx = v3848;

    // 0x14124a842: shr rbx, 0x20
    rbx = t40;

    // 0x14124a846: shr rbx, cl
    rbx = t41;

    // 0x14124a849: xor rbx, r9
    rbx = t42;

    // 0x14124a84c: imul rbx, r8
    rbx = t43;

    // 0x14124a850: xor rbx, rsi
    rbx = t44;

    // 0x14124a865: sete cl
    rcx = t45;

    // 0x14124a868: and ecx, edi
    rcx = t46;

    // 0x14124a86a: mov r10, rcx
    r10 = v3910;

    // 0x14124a87b: mov r8, r14
    r8 = v2805;

    // 0x14124a87e: xor r8, rdi
    r8 = t47;

    // 0x14124a881: imul r8, rdi
    r8 = t48;

    // 0x14124a885: mov rcx, r8
    rcx = v3941;

    // 0x14124a888: shr rcx, 0x3c
    rcx = t49;

    // 0x14124a88c: mov rsi, r8
    rsi = v3941;

    // 0x14124a88f: shr rsi, 0x20
    rsi = t50;

    // 0x14124a893: shr rsi, cl
    rsi = t51;

    // 0x14124a8a0: mov rbx, r14
    rbx = v2805;

    // 0x14124a8a3: xor rbx, r9
    rbx = t52;

    // 0x14124a8a6: imul rbx, r9
    rbx = t53;

    // 0x14124a8aa: mov rcx, rbx
    rcx = v3981;

    // 0x14124a8ad: shr rcx, 0x3c
    rcx = t54;

    // 0x14124a8b1: mov r13, rbx
    r13 = v3981;

    // 0x14124a8b4: shr r13, 0x20
    r13 = t55;

    // 0x14124a8b8: shr r13, cl
    r13 = t56;

    // 0x14124a8bb: xor rsi, r8
    rsi = t57;

    // 0x14124a8be: imul rsi, rdi
    rsi = t58;

    // 0x14124a8c2: xor r13, rbx
    r13 = t59;

    // 0x14124a8c5: imul r13, r9
    r13 = t60;

    // 0x14124a8c9: xor r13, rsi
    r13 = t61;

    // 0x14124a8d6: xor rdi, r13
    rdi = t62;

    // 0x14124a8e3: mov r9, r14
    r9 = v2805;

    // 0x14124a8e6: xor r9, r8
    r9 = t63;

    // 0x14124a8e9: imul r9, r8
    r9 = t64;

    // 0x14124a8ed: mov rcx, r9
    rcx = v4059;

    // 0x14124a8f0: shr rcx, 0x3c
    rcx = t65;

    // 0x14124a8f4: mov r13, r9
    r13 = v4059;

    // 0x14124a8f7: shr r13, 0x20
    r13 = t66;

    // 0x14124a8fb: shr r13, cl
    r13 = t67;

    // 0x14124a8fe: xor r13, r9
    r13 = t68;

    // 0x14124a901: imul r13, r8
    r13 = t69;

    // 0x14124a905: xor r13, rsi
    r13 = t70;

    // 0x14124a912: xor rbx, r13
    rbx = t71;

    // 0x14124a91f: mov r9, r14
    r9 = v2805;

    // 0x14124a922: xor r9, r8
    r9 = t72;

    // 0x14124a925: imul r9, r8
    r9 = t73;

    // 0x14124a929: mov rcx, r9
    rcx = v4126;

    // 0x14124a92c: shr rcx, 0x3c
    rcx = t74;

    // 0x14124a930: mov r13, r9
    r13 = v4126;

    // 0x14124a933: shr r13, 0x20
    r13 = t75;

    // 0x14124a937: shr r13, cl
    r13 = t76;

    // 0x14124a93a: or rbx, rdi
    rbx = t77;

    // 0x14124a93d: xor r13, r9
    r13 = t78;

    // 0x14124a940: imul r13, r8
    r13 = t79;

    // 0x14124a944: xor r13, rsi
    r13 = t80;

    // 0x14124a951: xor rcx, r13
    rcx = t81;

    // 0x14124a954: imul rax, r10
    rax = t82;

    // 0x14124a958: mov r15, r11
    r15 = v3492;

    // 0x14124a96e: sub r8, rax
    r8 = t83;

    // 0x14124a975: or rcx, rbx
    rcx = t84;

    // 0x14124a97d: sete cl
    rcx = t85;

    // 0x14124a982: mov r9, rcx
    r9 = v4240;

    // 0x14124a98f: mov rdi, r14
    rdi = v2805;

    // 0x14124a992: xor rdi, rdx
    rdi = t86;

    // 0x14124a995: imul rdi, rdx
    rdi = t87;

    // 0x14124a999: mov rcx, rdi
    rcx = v4260;

    // 0x14124a99c: shr rcx, 0x3c
    rcx = t88;

    // 0x14124a9a4: mov r11, rdi
    r11 = v4260;

    // 0x14124a9a7: shr r11, 0x20
    r11 = t89;

    // 0x14124a9ab: shr r11, cl
    r11 = t90;

    // 0x14124a9ae: xor r11, rdi
    r11 = t91;

    // 0x14124a9b1: imul r11, rdx
    r11 = t92;

    // 0x14124a9b5: xor r11, rsi
    r11 = t93;

    // 0x14124a9bc: add r8, rax
    r8 = v4189;

    // 0x14124a9bf: mov rax, r11
    rax = v4311;

    // 0x14124a9c2: sub rax, r8
    rax = t94;

    // 0x14124a9cf: add r11, rax
    r11 = t95;

    // 0x14124a9d6: mov r12, r9
    r12 = v4247;

    // 0x14124a9e7: sub rbx, r8
    rbx = t96;

    // 0x14124a9ea: sub rbx, r11
    rbx = v4376;

    // 0x14124a9f7: mov r10, qword ptr [rbp - 0x30]
    r10 = v2943;

    // 0x14124a9fb: mov rax, r10
    rax = v4394;

    // 0x14124a9fe: xor rax, r13
    rax = v4392;

    // 0x14124aa05: mov rcx, rax
    rcx = v4405;

    // 0x14124aa0c: mov rdx, rax
    rdx = v4405;

    // 0x14124aa20: mov rsi, r10
    rsi = v4394;

    // 0x14124aa23: xor rsi, r9
    rsi = v4434;

    // 0x14124aa2a: mov rcx, rsi
    rcx = v4445;

    // 0x14124aa31: mov rdi, rsi
    rdi = v4445;

    // 0x14124aa63: mov rdx, r10
    rdx = v4394;

    // 0x14124aa66: xor rdx, rax
    rdx = v4512;

    // 0x14124aa6d: mov rcx, rdx
    rcx = v4523;

    // 0x14124aa74: mov rsi, rdx
    rsi = v4523;

    // 0x14124aa9c: mov rdx, qword ptr [rbp - 8]
    rdx = v3398;

    // 0x14124aabf: mov rsi, r10
    rsi = v4394;

    // 0x14124aac2: xor rsi, rdx
    rsi = v4634;

    // 0x14124aac9: mov rcx, rsi
    rcx = v4645;

    // 0x14124aad0: mov r9, rsi
    r9 = v4645;

    // 0x14124aafe: mov rdx, rcx
    rdx = v4708;

    // 0x14124ab0b: mov rsi, r10
    rsi = v4394;

    // 0x14124ab0e: xor rsi, rax
    rsi = v4717;

    // 0x14124ab15: mov rcx, rsi
    rcx = v4728;

    // 0x14124ab1c: mov r10, rsi
    r10 = v4728;

    // 0x14124ab30: mov rax, r10
    rax = v4768;

    // 0x14124ab33: sub rax, r8
    rax = t97;

    // 0x14124ab36: sub rax, r11
    rax = v4777;

    // 0x14124ab39: sub rax, rbx
    rax = v4785;

    // 0x14124ab46: add rcx, rax
    rcx = t98;

    // 0x14124ab49: add r8, qword ptr [rbp - 0x40]
    r8 = t99;

    // 0x14124ab4d: add r8, r11
    r8 = v4811;

    // 0x14124ab50: add r8, rbx
    r8 = v4819;

    // 0x14124ab5d: add rax, r8
    rax = t100;

    // 0x14124ab64: mov r13, rdx
    r13 = v4715;

    // 0x14124ab6b: add rax, rcx
    rax = v4837;

    // 0x14124ab6e: mov rbx, rax
    rbx = v4862;

    // 0x14124ab7f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2822;

    // 0x14124ab83: and rcx, rdx
    rcx = t101;

    // 0x14124ab86: add rcx, rcx
    rcx = t102;

    // 0x14124ab93: add rax, rdx
    rax = t103;

    // 0x14124ab96: mov rsi, rax
    rsi = v4904;

    // 0x14124ab99: sub rax, rcx
    rax = t104;

    // 0x14124ab9c: mov r8, qword ptr [rbp - 0x80]
    r8 = v2975;

    // 0x14124aba0: sub r14, r8
    r14 = v2805;

    // 0x14124aba3: mov rcx, r12
    rcx = v4361;

    // 0x14124aba6: or rcx, qword ptr [rbp - 0x20]
    rcx = v4197;

    // 0x14124abae: or rcx, qword ptr [rbp - 0x10]
    rcx = v3910;

    // 0x14124abb2: imul rcx, r14
    rcx = t105;

    // 0x14124abc0: mov r9, rdx
    r9 = v4885;

    // 0x14124abc3: and r9, rdi
    r9 = t106;

    // 0x14124abc6: and rsi, rdi
    rsi = t107;

    // 0x14124abc9: mov r11, rdx
    r11 = v4885;

    // 0x14124abcc: shr r11, 0x28
    r11 = t108;

    // 0x14124abd0: shr rdx, 0x27
    rdx = t109;

    // 0x14124abd4: and edx, 0x6983e5
    rdx = t110;

    // 0x14124abdd: adc r11d, 0
    r11 = t111;

    // 0x14124abe1: and rax, rdi
    rax = t112;

    // 0x14124abe7: sbb r11d, edx
    r11 = t113;

    // 0x14124abea: add r11d, 0xffb4c1f2
    r11 = t114;

    // 0x14124abf1: shl r11, 0x28
    r11 = t115;

    // 0x14124abf5: sub rax, r8
    rax = v5022;

    // 0x14124abf8: add rax, r11
    rax = t116;

    // 0x14124abfb: lea rsi, [rcx + r8]
    rsi = v4959;

    // 0x14124abff: sub rax, rcx
    rax = t117;

    // 0x14124ac02: sub r14, rcx
    r14 = t118;

    // 0x14124ac05: mov r8, qword ptr [rbp - 0x18]
    r8 = v4601;

    // 0x14124ac0d: add rsi, rax
    rsi = v5078;

    // 0x14124ac10: sub r14, rax
    r14 = v5088;

    // 0x14124ac17: add r14, rsi
    r14 = v5102;

    // 0x14124ac1a: mov r13, qword ptr [rbp - 0x68]
    r13 = v2673;

    // 0x14124ac33: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2835;

    // 0x14124ac37: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2807;

    // 0x14124ac3e: sub rcx, rdx
    rcx = t119;

    // 0x14124ac41: sub rcx, rax
    rcx = t120;

    // 0x14124ac4e: add rsi, rcx
    rsi = t121;

    // 0x14124ac6b: mov rax, qword ptr [rbp - 0x30]
    rax = v2943;

    // 0x14124ac73: mov r12, qword ptr [rbp - 0x88]
    r12 = v3291;

    // 0x14124ac7a: add r9, r12
    r9 = v5219;

    // 0x14124ac7d: add r12, rax
    r12 = v5213;

    // 0x14124ac8a: mov rax, qword ptr [rbp - 0x10]
    rax = v3910;

    // 0x14124ac8e: imul r11, rax
    r11 = t122;

    // 0x14124ac92: add r11, rdx
    r11 = t123;

    // 0x14124ac95: sub rdx, qword ptr [rbp - 0x38]
    rdx = t124;

    // 0x14124aca3: add rdi, rdx
    rdi = t125;

    // 0x14124aca6: mov r14, qword ptr [rbp - 0x20]
    r14 = v4197;

    // 0x14124acae: or r14, r8
    r14 = v5096;

    // 0x14124acb1: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4247;

    // 0x14124acb5: or r14, rbx
    r14 = v5284;

    // 0x14124acb8: mov r15, qword ptr [rbp - 0x48]
    r15 = v4715;

    // 0x14124acbc: or r14, r15
    r14 = v5293;

    // 0x14124acc3: sub r12, r9
    r12 = v5229;

    // 0x14124acca: or r14, rax
    r14 = v5239;

    // 0x14124accd: imul rsi, r14
    rsi = t126;

    // 0x14124acd1: add rcx, rsi
    rcx = t127;

    // 0x14124ace2: mov r8, qword ptr [rbp - 0x50]
    r8 = v4193;

    // 0x14124ace9: mov rax, qword ptr [rbp - 0xb0]
    rax = v2930;

    // 0x14124acf0: sub rax, rcx
    rax = t128;

    // 0x14124acfd: add rsi, rax
    rsi = t129;

    // 0x14124ad0d: imul rsi, r14
    rsi = t130;

    // 0x14124ad11: add rax, rsi
    rax = t131;

    // 0x14124ad1b: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3118;

    // 0x14124ad22: add r9, rsi
    r9 = v5412;

    // 0x14124ad25: add r9, r12
    r9 = v5314;

    // 0x14124ad2f: mov rax, qword ptr [rbp - 0x98]
    rax = v3337;

    // 0x14124ad36: imul rax, r14
    rax = t132;

    // 0x14124ad3a: add rax, rsi
    rax = v5443;

    // 0x14124ad4e: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2956;

    // 0x14124ad55: imul rax, rcx
    rax = t133;

    // 0x14124ad5d: add rax, rcx
    rax = v5468;

    // 0x14124ad67: imul r14, qword ptr [rbp - 0xa0]
    r14 = t134;

    // 0x14124ad6f: add r14, rsi
    r14 = v5497;

    // 0x14124ad93: mov r8, qword ptr [rbp - 8]
    r8 = v4934;

    // 0x14124ad9b: mov r9, qword ptr [rbp - 0x40]
    r9 = v2792;

    // 0x14124ada2: sub r10, rcx
    r10 = v5547;

    // 0x14124adbc: add rsi, rcx
    rsi = v5573;

    // 0x14124adc3: add rsi, rax
    rsi = v5575;

    // 0x14124adcd: add rdx, qword ptr [rbp - 0x70]
    rdx = t135;

    // 0x14124add1: sub rdx, rdi
    rdx = v5606;

    // 0x14124adde: add rax, rdx
    rax = t136;

    // 0x14124ade5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3793;

    // 0x14124ade9: add rcx, r9
    rcx = t137;

    // 0x14124adec: add rcx, rdi
    rcx = v5638;

    // 0x14124adef: mov rdx, rcx
    rdx = v5646;

    // 0x14124adfc: add rcx, rdx
    rcx = t138;

    // 0x14124adff: add rcx, rax
    rcx = v5658;

    // 0x14124ae13: imul rax, qword ptr [rbp - 0x10]
    rax = t139;

    // 0x14124ae22: add rcx, rax
    rcx = t140;

    // 0x14124ae29: sub rax, rcx
    rax = v5687;

    // 0x14124ae36: add rdx, rax
    rdx = t141;

    // 0x14124ae3e: sub rax, rdx
    rax = v5705;

    // 0x14124ae4b: add rsi, rax
    rsi = t142;

    // 0x14124ae52: add r11, rcx
    r11 = v5245;

    // 0x14124ae55: add r11, rdx
    r11 = v5749;

    // 0x14124ae58: add r11, rsi
    r11 = v5757;

    // 0x14124ae65: add rax, r11
    rax = t143;

    // 0x14124ae68: add rax, qword ptr [rbp - 0x60]
    rax = t144;

    // 0x14124ae6c: mov r12, r13
    r12 = v5130;

    // 0x14124ae76: pop rbp
    rbp = v2057;

    // 0x14042c91c: mov rsp, r12
    rsp = v5791;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5122;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5329;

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
    r9 = v5393;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5422;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5447;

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
    rbx = v5478;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5501;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v5849;

    // 0x1401c07ec: mov rsi, r8
    rsi = v5825;

    // 0x1401c07f4: mov r15, rcx
    r15 = v5819;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2820;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v6020;

    // 0x1401c0827: imul r8, rdx
    r8 = t145;

    // 0x1401c082b: mov r13, r8
    r13 = v6030;

    // 0x1401c082e: shr r13, 0x20
    r13 = t146;

    // 0x1401c0832: mov rcx, r8
    rcx = v6030;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t147;

    // 0x1401c0839: shr r13, cl
    r13 = t148;

    // 0x1401c083c: xor r13, r8
    r13 = t149;

    // 0x1401c083f: imul r13, rdx
    r13 = t150;

    // 0x1401c0843: xor r13, rbx
    r13 = t151;

    // 0x1401c0850: imul rcx, r13
    rcx = t152;

    // 0x1401c085e: xor r14, rcx
    r14 = t153;

    // 0x1401c0861: imul r14, rax
    r14 = t154;

    // 0x1401c086f: imul rax, r13
    rax = t155;

    // 0x1401c087a: neg rax
    rax = t156;

    // 0x1401c088b: imul rax, r13
    rax = t157;

    // 0x1401c0896: neg rax
    rax = t158;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t159;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t160;

    // 0x1401c08b8: xor rbp, rax
    rbp = t161;

    // 0x1401c08bb: mov r9, rcx
    r9 = v6112;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t162;

    // 0x1401c08d0: sub rax, r12
    rax = t163;

    // 0x1401c08d3: mov r8, rbp
    r8 = v6147;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t164;
    *(uint8_t*)0x7fff001fee4e = t165;
    *(uint8_t*)0x7fff001fee4d = t166;
    *(uint8_t*)0x7fff001fee4c = t167;
    *(uint8_t*)0x7fff001fee4b = t168;
    *(uint8_t*)0x7fff001fee4a = t169;
    *(uint8_t*)0x7fff001fee49 = t170;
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
    *(uint8_t*)0x7fff001fee77 = t171;
    *(uint8_t*)0x7fff001fee76 = t172;
    *(uint8_t*)0x7fff001fee75 = t173;
    *(uint8_t*)0x7fff001fee74 = t174;
    *(uint8_t*)0x7fff001fee73 = t175;
    *(uint8_t*)0x7fff001fee72 = t176;
    *(uint8_t*)0x7fff001fee71 = t177;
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
    *(uint8_t*)0x7fff001fee97 = t178;
    *(uint8_t*)0x7fff001fee96 = t179;
    *(uint8_t*)0x7fff001fee95 = t180;
    *(uint8_t*)0x7fff001fee94 = t181;
    *(uint8_t*)0x7fff001fee93 = t182;
    *(uint8_t*)0x7fff001fee92 = t183;
    *(uint8_t*)0x7fff001fee91 = t184;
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
    *(uint8_t*)0x7fff001feecf = t185;
    *(uint8_t*)0x7fff001feece = t186;
    *(uint8_t*)0x7fff001feecd = t187;
    *(uint8_t*)0x7fff001feecc = t188;
    *(uint8_t*)0x7fff001feecb = t189;
    *(uint8_t*)0x7fff001feeca = t190;
    *(uint8_t*)0x7fff001feec9 = t191;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t192;
    *(uint8_t*)0x7fff001fee26 = t193;
    *(uint8_t*)0x7fff001fee25 = t194;
    *(uint8_t*)0x7fff001fee24 = t195;
    *(uint8_t*)0x7fff001fee23 = t196;
    *(uint8_t*)0x7fff001fee22 = t197;
    *(uint8_t*)0x7fff001fee21 = t198;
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
    *(uint8_t*)0x7fff001fef2f = t199;
    *(uint8_t*)0x7fff001fef2e = t200;
    *(uint8_t*)0x7fff001fef2d = t201;
    *(uint8_t*)0x7fff001fef2c = t202;
    *(uint8_t*)0x7fff001fef2b = t203;
    *(uint8_t*)0x7fff001fef2a = t204;
    *(uint8_t*)0x7fff001fef29 = t205;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t206;
    *(uint8_t*)0x7fff001fef3e = t207;
    *(uint8_t*)0x7fff001fef3d = t208;
    *(uint8_t*)0x7fff001fef3c = t209;
    *(uint8_t*)0x7fff001fef3b = t210;
    *(uint8_t*)0x7fff001fef3a = t211;
    *(uint8_t*)0x7fff001fef39 = t212;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t213;
    *(uint8_t*)0x7fff001fef46 = t214;
    *(uint8_t*)0x7fff001fef45 = t215;
    *(uint8_t*)0x7fff001fef44 = t216;
    *(uint8_t*)0x7fff001fef43 = t217;
    *(uint8_t*)0x7fff001fef42 = t218;
    *(uint8_t*)0x7fff001fef41 = t219;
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
    *(uint8_t*)0x7fff001fef67 = t220;
    *(uint8_t*)0x7fff001fef66 = t221;
    *(uint8_t*)0x7fff001fef65 = t222;
    *(uint8_t*)0x7fff001fef64 = t223;
    *(uint8_t*)0x7fff001fef63 = t224;
    *(uint8_t*)0x7fff001fef62 = t225;
    *(uint8_t*)0x7fff001fef61 = t226;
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
    *(uint8_t*)0x7fff001fef97 = t227;
    *(uint8_t*)0x7fff001fef96 = t228;
    *(uint8_t*)0x7fff001fef95 = t229;
    *(uint8_t*)0x7fff001fef94 = t230;
    *(uint8_t*)0x7fff001fef93 = t231;
    *(uint8_t*)0x7fff001fef92 = t232;
    *(uint8_t*)0x7fff001fef91 = t233;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t234;
    *(uint8_t*)0x7fff001fef9e = t235;
    *(uint8_t*)0x7fff001fef9d = t236;
    *(uint8_t*)0x7fff001fef9c = t237;
    *(uint8_t*)0x7fff001fef9b = t238;
    *(uint8_t*)0x7fff001fef9a = t239;
    *(uint8_t*)0x7fff001fef99 = t240;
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
    *(uint8_t*)0x7fff001fefb7 = t241;
    *(uint8_t*)0x7fff001fefb6 = t242;
    *(uint8_t*)0x7fff001fefb5 = t243;
    *(uint8_t*)0x7fff001fefb4 = t244;
    *(uint8_t*)0x7fff001fefb3 = t245;
    *(uint8_t*)0x7fff001fefb2 = t246;
    *(uint8_t*)0x7fff001fefb1 = t247;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403f0c7d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142878c6c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142878c7d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14124a457: push rbp
    *(uint8_t*)0x7fff001fee37 = t220;
    *(uint8_t*)0x7fff001fee36 = t221;
    *(uint8_t*)0x7fff001fee35 = t222;
    *(uint8_t*)0x7fff001fee34 = t223;
    *(uint8_t*)0x7fff001fee33 = t224;
    *(uint8_t*)0x7fff001fee32 = t225;
    *(uint8_t*)0x7fff001fee31 = t226;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14124a466: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x5f;
    *(uint8_t*)0x7fff001fedf6 = 0x49;
    *(uint8_t*)0x7fff001fedf5 = 0xf1;
    *(uint8_t*)0x7fff001fedf4 = 0xec;
    *(uint8_t*)0x7fff001fedf3 = 0xfa;
    *(uint8_t*)0x7fff001fedf2 = 0xa0;
    *(uint8_t*)0x7fff001fedf1 = 0x35;
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x14124a474: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t248;
    *(uint8_t*)0x7fff001feda6 = t249;
    *(uint8_t*)0x7fff001feda5 = t250;
    *(uint8_t*)0x7fff001feda4 = t251;
    *(uint8_t*)0x7fff001feda3 = t252;
    *(uint8_t*)0x7fff001feda2 = t253;
    *(uint8_t*)0x7fff001feda1 = t254;
    *(uint64_t*)0x7fff001feda0 = v2807;

    // 0x14124a488: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t255;
    *(uint8_t*)0x7fff001fee0e = t256;
    *(uint8_t*)0x7fff001fee0d = t257;
    *(uint8_t*)0x7fff001fee0c = t258;
    *(uint8_t*)0x7fff001fee0b = t259;
    *(uint8_t*)0x7fff001fee0a = t260;
    *(uint8_t*)0x7fff001fee09 = t261;
    *(uint64_t*)0x7fff001fee08 = v2822;

    // 0x14124a4b5: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfaa4fd3096ad21a6;

    // 0x14124a4e7: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v2835;

    // 0x14124a4f6: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t262;
    *(uint8_t*)0x7fff001fed86 = t263;
    *(uint8_t*)0x7fff001fed85 = t264;
    *(uint8_t*)0x7fff001fed84 = t265;
    *(uint8_t*)0x7fff001fed83 = t266;
    *(uint8_t*)0x7fff001fed82 = t267;
    *(uint8_t*)0x7fff001fed81 = t268;
    *(uint64_t*)0x7fff001fed80 = v2930;

    // 0x14124a505: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2943;

    // 0x14124a511: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t269;
    *(uint8_t*)0x7fff001fed7e = t270;
    *(uint8_t*)0x7fff001fed7d = t271;
    *(uint8_t*)0x7fff001fed7c = t272;
    *(uint8_t*)0x7fff001fed7b = t273;
    *(uint8_t*)0x7fff001fed7a = t274;
    *(uint8_t*)0x7fff001fed79 = t275;
    *(uint64_t*)0x7fff001fed78 = v2956;

    // 0x14124a536: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2975;

    // 0x14124a571: mov qword ptr [r8 + rdi], rsi
    *(uint8_t*)0x7fff001ff03f = t276;
    *(uint8_t*)0x7fff001ff03e = t277;
    *(uint8_t*)0x7fff001ff03d = t278;
    *(uint8_t*)0x7fff001ff03c = t279;
    *(uint8_t*)0x7fff001ff03b = t280;
    *(uint8_t*)0x7fff001ff03a = t281;
    *(uint8_t*)0x7fff001ff039 = t282;
    *(uint64_t*)0x7fff001ff038 = v2820;

    // 0x14124a5c3: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v3118;

    // 0x14124a5ca: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3118;

    // 0x14124a605: mov qword ptr [r8 + rdi], rbx
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v3139;

    // 0x14124a64c: mov dword ptr [r8 + rdi], ebx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x4;
    *(uint8_t*)0x7fff001ff021 = 0x93;
    *(uint8_t*)0x7fff001ff020 = 0xe0;
    *(uint32_t*)0x7fff001ff020 = 0x493e0;

    // 0x14124a65d: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3291;

    // 0x14124a684: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t283;
    *(uint8_t*)0x7fff001fed9e = t284;
    *(uint8_t*)0x7fff001fed9d = t285;
    *(uint8_t*)0x7fff001fed9c = t286;
    *(uint8_t*)0x7fff001fed9b = t287;
    *(uint8_t*)0x7fff001fed9a = t288;
    *(uint8_t*)0x7fff001fed99 = t289;
    *(uint64_t*)0x7fff001fed98 = v3337;

    // 0x14124a68e: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t290;
    *(uint8_t*)0x7fff001fed96 = t291;
    *(uint8_t*)0x7fff001fed95 = t292;
    *(uint8_t*)0x7fff001fed94 = t293;
    *(uint8_t*)0x7fff001fed93 = t294;
    *(uint8_t*)0x7fff001fed92 = t295;
    *(uint8_t*)0x7fff001fed91 = t296;
    *(uint64_t*)0x7fff001fed90 = v3356;

    // 0x14124a6a6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9f2e812f0cf5ae46;

    // 0x14124a6da: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v3398;

    // 0x14124a72f: mov qword ptr [rax + rsi], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v3534;

    // 0x14124a80a: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t297;
    *(uint8_t*)0x7fff001fedfe = t298;
    *(uint8_t*)0x7fff001fedfd = t299;
    *(uint8_t*)0x7fff001fedfc = t300;
    *(uint8_t*)0x7fff001fedfb = t301;
    *(uint8_t*)0x7fff001fedfa = t302;
    *(uint8_t*)0x7fff001fedf9 = t303;
    *(uint64_t*)0x7fff001fedf8 = v3793;

    // 0x14124a85d: cmp rbx, rcx
    *(bytes<0>*)<sym> = t304;

    // 0x14124a868: and ecx, edi
    *(bytes<0>*)<sym> = t305;

    // 0x14124a86d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t306;
    *(uint8_t*)0x7fff001fee26 = t307;
    *(uint8_t*)0x7fff001fee25 = t308;
    *(uint8_t*)0x7fff001fee24 = t309;
    *(uint8_t*)0x7fff001fee23 = t310;
    *(uint8_t*)0x7fff001fee22 = t311;
    *(uint8_t*)0x7fff001fee21 = t312;
    *(uint64_t*)0x7fff001fee20 = v3910;

    // 0x14124a960: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4197;

    // 0x14124a9a0: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x14124a9b8: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t313;
    *(uint8_t*)0x7fff001fedc6 = t314;
    *(uint8_t*)0x7fff001fedc5 = t315;
    *(uint8_t*)0x7fff001fedc4 = t316;
    *(uint8_t*)0x7fff001fedc3 = t317;
    *(uint8_t*)0x7fff001fedc2 = t318;
    *(uint8_t*)0x7fff001fedc1 = t319;
    *(uint64_t*)0x7fff001fedc0 = v4311;

    // 0x14124a9d9: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4247;

    // 0x14124aa98: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x94;
    *(uint8_t*)0x7fff001fede6 = 0x27;
    *(uint8_t*)0x7fff001fede5 = 0xca;
    *(uint8_t*)0x7fff001fede4 = 0x36;
    *(uint8_t*)0x7fff001fede3 = 0x2c;
    *(uint8_t*)0x7fff001fede2 = 0x8a;
    *(uint8_t*)0x7fff001fede1 = 0x97;
    *(uint64_t*)0x7fff001fede0 = v4193;

    // 0x14124aaa5: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4601;

    // 0x14124aaee: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x522909983237d405;

    // 0x14124ab67: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4715;

    // 0x14124ab71: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t320;
    *(uint8_t*)0x7fff001fedd6 = t321;
    *(uint8_t*)0x7fff001fedd5 = t322;
    *(uint8_t*)0x7fff001fedd4 = t323;
    *(uint8_t*)0x7fff001fedd3 = t324;
    *(uint8_t*)0x7fff001fedd2 = t325;
    *(uint8_t*)0x7fff001fedd1 = t326;
    *(uint64_t*)0x7fff001fedd0 = v4862;

    // 0x14124abaa: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4934;

    // 0x14124abd4: and edx, 0x6983e5
    *(bytes<0>*)<sym> = t327;

    // 0x14124abda: cmp rsi, r9
    *(bytes<0>*)<sym> = t328;

    // 0x14124abdd: adc r11d, 0
    *(bytes<0>*)<sym> = t329;

    // 0x14124abe4: cmp rsi, rax
    *(bytes<0>*)<sym> = t330;

    // 0x14124abe7: sbb r11d, edx
    *(bytes<0>*)<sym> = t331;

    // 0x14124abea: add r11d, 0xffb4c1f2
    *(bytes<0>*)<sym> = t332;

    // 0x14124ac1e: mov qword ptr [r13], rbx
    *(uint8_t*)0x7fff001fee47 = t333;
    *(uint8_t*)0x7fff001fee46 = t334;
    *(uint8_t*)0x7fff001fee45 = t335;
    *(uint8_t*)0x7fff001fee44 = t336;
    *(uint8_t*)0x7fff001fee43 = t337;
    *(uint8_t*)0x7fff001fee42 = t338;
    *(uint8_t*)0x7fff001fee41 = t339;
    *(uint64_t*)0x7fff001fee40 = v4870;

    // 0x14124ac22: mov qword ptr [r13 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t340;
    *(uint8_t*)0x7fff001fee4e = t341;
    *(uint8_t*)0x7fff001fee4d = t342;
    *(uint8_t*)0x7fff001fee4c = t343;
    *(uint8_t*)0x7fff001fee4b = t344;
    *(uint8_t*)0x7fff001fee4a = t345;
    *(uint8_t*)0x7fff001fee49 = t346;
    *(uint64_t*)0x7fff001fee48 = v5122;

    // 0x14124acd4: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t347;
    *(uint8_t*)0x7fff001fee76 = t348;
    *(uint8_t*)0x7fff001fee75 = t349;
    *(uint8_t*)0x7fff001fee74 = t350;
    *(uint8_t*)0x7fff001fee73 = t351;
    *(uint8_t*)0x7fff001fee72 = t352;
    *(uint8_t*)0x7fff001fee71 = t353;
    *(uint64_t*)0x7fff001fee70 = v5329;

    // 0x14124ad14: mov qword ptr [r13 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t354;
    *(uint8_t*)0x7fff001fef2e = t355;
    *(uint8_t*)0x7fff001fef2d = t356;
    *(uint8_t*)0x7fff001fef2c = t357;
    *(uint8_t*)0x7fff001fef2b = t358;
    *(uint8_t*)0x7fff001fef2a = t359;
    *(uint8_t*)0x7fff001fef29 = t360;
    *(uint64_t*)0x7fff001fef28 = v5393;

    // 0x14124ad28: mov qword ptr [r13 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5422;

    // 0x14124ad3d: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t361;
    *(uint8_t*)0x7fff001fef46 = t362;
    *(uint8_t*)0x7fff001fef45 = t363;
    *(uint8_t*)0x7fff001fef44 = t364;
    *(uint8_t*)0x7fff001fef43 = t365;
    *(uint8_t*)0x7fff001fef42 = t366;
    *(uint8_t*)0x7fff001fef41 = t367;
    *(uint64_t*)0x7fff001fef40 = v5447;

    // 0x14124ad60: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t368;
    *(uint8_t*)0x7fff001fef96 = t369;
    *(uint8_t*)0x7fff001fef95 = t370;
    *(uint8_t*)0x7fff001fef94 = t371;
    *(uint8_t*)0x7fff001fef93 = t372;
    *(uint8_t*)0x7fff001fef92 = t373;
    *(uint8_t*)0x7fff001fef91 = t374;
    *(uint64_t*)0x7fff001fef90 = v5478;

    // 0x14124ad72: mov qword ptr [r13 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t375;
    *(uint8_t*)0x7fff001fefb6 = t376;
    *(uint8_t*)0x7fff001fefb5 = t377;
    *(uint8_t*)0x7fff001fefb4 = t378;
    *(uint8_t*)0x7fff001fefb3 = t379;
    *(uint8_t*)0x7fff001fefb2 = t380;
    *(uint8_t*)0x7fff001fefb1 = t381;
    *(uint64_t*)0x7fff001fefb0 = v5501;

    // 0x14124adc6: mov qword ptr [r13 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v5587;

    // 0x14124ae02: mov qword ptr [r13 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t382;
    *(uint8_t*)0x7fff001fefe6 = t383;
    *(uint8_t*)0x7fff001fefe5 = t384;
    *(uint8_t*)0x7fff001fefe4 = t385;
    *(uint8_t*)0x7fff001fefe3 = t386;
    *(uint8_t*)0x7fff001fefe2 = t387;
    *(uint8_t*)0x7fff001fefe1 = t388;
    *(uint64_t*)0x7fff001fefe0 = v5666;

    // 0x14042c91f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xc9;
    *(uint64_t*)0x7fff001fee38 = 0x14042c924;

    // 0x14042c92c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xc9;
    *(uint64_t*)0x7fff001feff8 = 0x14042c930;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t389;
    *(uint8_t*)0x7fff001feff6 = t390;
    *(uint8_t*)0x7fff001feff5 = t391;
    *(uint8_t*)0x7fff001feff4 = t392;
    *(uint8_t*)0x7fff001feff3 = t393;
    *(uint8_t*)0x7fff001feff2 = t394;
    *(uint8_t*)0x7fff001feff1 = t395;
    *(uint64_t*)0x7fff001feff0 = v5855;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t396;
    *(uint8_t*)0x7fff001fefee = t397;
    *(uint8_t*)0x7fff001fefed = t398;
    *(uint8_t*)0x7fff001fefec = t399;
    *(uint8_t*)0x7fff001fefeb = t400;
    *(uint8_t*)0x7fff001fefea = t401;
    *(uint8_t*)0x7fff001fefe9 = t402;
    *(uint64_t*)0x7fff001fefe8 = v5831;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t403;
    *(uint8_t*)0x7fff001fefe6 = t404;
    *(uint8_t*)0x7fff001fefe5 = t405;
    *(uint8_t*)0x7fff001fefe4 = t406;
    *(uint8_t*)0x7fff001fefe3 = t407;
    *(uint8_t*)0x7fff001fefe2 = t408;
    *(uint8_t*)0x7fff001fefe1 = t409;
    *(uint64_t*)0x7fff001fefe0 = v5853;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v5829;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t410;
    *(uint8_t*)0x7fff001fefd6 = t411;
    *(uint8_t*)0x7fff001fefd5 = t412;
    *(uint8_t*)0x7fff001fefd4 = t413;
    *(uint8_t*)0x7fff001fefd3 = t414;
    *(uint8_t*)0x7fff001fefd2 = t415;
    *(uint8_t*)0x7fff001fefd1 = t416;
    *(uint64_t*)0x7fff001fefd0 = v5839;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t417;
    *(uint8_t*)0x7fff001fefce = t418;
    *(uint8_t*)0x7fff001fefcd = t419;
    *(uint8_t*)0x7fff001fefcc = t420;
    *(uint8_t*)0x7fff001fefcb = t421;
    *(uint8_t*)0x7fff001fefca = t422;
    *(uint8_t*)0x7fff001fefc9 = t423;
    *(uint64_t*)0x7fff001fefc8 = v5871;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t424;
    *(uint8_t*)0x7fff001fefc6 = t425;
    *(uint8_t*)0x7fff001fefc5 = t426;
    *(uint8_t*)0x7fff001fefc4 = t427;
    *(uint8_t*)0x7fff001fefc3 = t428;
    *(uint8_t*)0x7fff001fefc2 = t429;
    *(uint8_t*)0x7fff001fefc1 = t430;
    *(uint64_t*)0x7fff001fefc0 = v5861;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t431;
    *(uint8_t*)0x7fff001fefbe = t432;
    *(uint8_t*)0x7fff001fefbd = t433;
    *(uint8_t*)0x7fff001fefbc = t434;
    *(uint8_t*)0x7fff001fefbb = t435;
    *(uint8_t*)0x7fff001fefba = t436;
    *(uint8_t*)0x7fff001fefb9 = t437;
    *(uint64_t*)0x7fff001fefb8 = v5869;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t438;
    *(uint8_t*)0x7fff001fef16 = t439;
    *(uint8_t*)0x7fff001fef15 = t440;
    *(uint8_t*)0x7fff001fef14 = t441;
    *(uint8_t*)0x7fff001fef13 = t442;
    *(uint8_t*)0x7fff001fef12 = t443;
    *(uint8_t*)0x7fff001fef11 = t444;
    *(uint64_t*)0x7fff001fef10 = v5875;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t445;
    *(uint8_t*)0xc7ac146427047829 = t445;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t446;
    *(uint8_t*)0xc7ac146427047829 = t446;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t447;
    *(uint8_t*)0xc7ac146427047829 = t447;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t448;
    *(uint8_t*)0xc7ac146427047829 = t448;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t449;
    *(uint8_t*)0xc7ac146427047829 = t449;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t450;
    *(uint8_t*)0xc7ac146427047829 = t450;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t451;
    *(uint8_t*)0xc7ac146427047829 = t451;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t452;
    *(uint8_t*)0xc7ac146427047829 = t452;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t453;
    *(uint8_t*)0xc7ac146427047829 = t453;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t454;
    *(uint8_t*)0xc7ac146427047829 = t454;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t455;
    *(uint8_t*)0xc7ac146427047829 = t455;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t456;
    *(uint8_t*)0xc7ac146427047829 = t456;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t457;
    *(uint8_t*)0xc7ac146427047829 = t457;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t458;
    *(uint8_t*)0xc7ac146427047829 = t458;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t459;
    *(uint8_t*)0xc7ac146427047829 = t459;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t460;
    *(uint8_t*)0xc7ac146427047829 = t460;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t461;
    *(uint8_t*)0xc7ac146427047829 = t461;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t462;
    *(uint8_t*)0xc7ac146427047829 = t462;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t463;
    *(uint8_t*)0xc7ac146427047829 = t463;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t464;
    *(uint8_t*)0xc7ac146427047829 = t464;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t465;
    *(uint8_t*)0xc7ac146427047829 = t465;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t466;
    *(uint8_t*)0xc7ac146427047829 = t466;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t467;
    *(uint8_t*)0xc7ac146427047829 = t467;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t468;
    *(uint8_t*)0xc7ac146427047829 = t468;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t469;
    *(uint8_t*)0xc7ac146427047829 = t469;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t470;
    *(uint8_t*)0xc7ac146427047829 = t470;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t471;
    *(uint8_t*)0xc7ac146427047829 = t471;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t472;
    *(uint8_t*)0xc7ac146427047829 = t472;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t473;
    *(uint8_t*)0xc7ac146427047829 = t473;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t474;
    *(uint8_t*)0xc7ac146427047829 = t474;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t475;
    *(uint8_t*)0xc7ac146427047829 = t475;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t476;
    *(uint8_t*)0xc7ac146427047829 = t476;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t477;
    *(uint8_t*)0xc7ac146427047829 = t477;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t478;
    *(uint8_t*)0xc7ac146427047829 = t478;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t479;
    *(uint8_t*)0xc7ac146427047829 = t479;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t480;
    *(uint8_t*)0xc7ac146427047829 = t480;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t481;
    *(uint8_t*)0xc7ac146427047829 = t481;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t482;
    *(uint8_t*)0xc7ac146427047829 = t482;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t483;
    *(uint8_t*)0xc7ac146427047829 = t483;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t484;
    *(uint8_t*)0xc7ac146427047829 = t484;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t485;
    *(uint8_t*)0xc7ac146427047829 = t485;

    // 0xc7ac14642704787b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t486;
    *(uint8_t*)0xc7ac146427047829 = t486;

    // 0xc7ac14642704787d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t487;
    *(uint8_t*)0xc7ac146427047829 = t487;
```
