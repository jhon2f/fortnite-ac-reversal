# Devirtualized pseudocode — chain bdll_1803b7fd7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b7fd7` |
| seed | `0xe4bb611dd1cdadfc` |
| insns_emulated | `3508` |
| expected_insns | `946` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xad29a00788587980` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 947 |
| raw mem_writes | 6133 |
| stmts after lifting | 2266 |
| constant-only writes before fold | 1085 |
| constant-only writes after fold  | 1085 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 604 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.28 |

## Final register state (meta.final_regs)

```
   rax = 0xad29a0078858665e
   rcx = 0x0
   rdx = 0x0
   r12 = 0xb24ed861324edbb3
   r13 = 0x948a9e189fa77f0
   rsp = 0x7fff001fef68
   rip = 0xad29a00788587982
```

## CSE common sub-expressions

```
    t1 = -(v3259)
    t2 = (v3261 & v3269)
    t3 = (v3291 - v3257)
    t4 = (v3301 >> 0x2a)
    t5 = (v3321 >> 0x2a)
    t6 = (v3293 & v3269)
    t7 = zext<?>(v3345)
    t8 = zext<?>(v3362)
    t9 = zext<?>(v3371)
   t10 = (v3372 << 0x2a)
   t11 = (v3380 | v3330)
   t12 = (v3396 ^ v3394)
   t13 = (v3398 * v3394)
   t14 = (v3409 >> 0x3c)
   t15 = (v3418 >> 0x20)
   t16 = (v3420 >> (zext<64>(extract<7:0>(v3411)) & 0x3f))
   t17 = (v3427 ^ v3405)
   t18 = (v3443 ^ v3441)
   t19 = (v3445 * v3441)
   t20 = (v3456 >> 0x3c)
   t21 = (v3465 >> 0x20)
   t22 = (v3467 >> (zext<64>(extract<7:0>(v3458)) & 0x3f))
   t23 = (v3434 * v3394)
   t24 = (v3474 ^ v3452)
   t25 = (v3485 * v3441)
   t26 = (v3492 ^ v3481)
   t27 = (v3505 ^ v3503)
   t28 = (v3507 * v3503)
   t29 = (v3518 >> 0x3c)
   t30 = (v3527 >> 0x20)
   t31 = (v3529 >> (zext<64>(extract<7:0>(v3520)) & 0x3f))
   t32 = (v3543 ^ v3496)
   t33 = (v3536 ^ v3514)
   t34 = (v3552 * v3503)
   t35 = (v3559 ^ v3481)
   t36 = (v3581 ^ v3563)
   t37 = (v3583 | v3545)
   t38 = (v3599 ^ v3597)
   t39 = (v3601 * v3597)
   t40 = (v3612 >> 0x3c)
   t41 = (v3621 >> 0x20)
   t42 = (v3623 >> (zext<64>(extract<7:0>(v3614)) & 0x3f))
   t43 = (v3630 ^ v3608)
   t44 = (v3637 * v3597)
   t45 = (v3644 ^ v3481)
   t46 = (v3655 ^ v3648)
   t47 = (v3657 | v3590)
   t48 = concat(0x0, ((v3676 == 0) ? 0x1 : 0x0))
   t49 = concat(extract<63:8>(v3590), ((v3676 == 1) ? 0x1 : 0x0))
   t50 = (v3822 ^ v3820)
   t51 = (v3824 * v3820)
   t52 = (v3835 >> 0x3c)
   t53 = (v3844 >> 0x20)
   t54 = (v3846 >> (zext<64>(extract<7:0>(v3837)) & 0x3f))
   t55 = (v3853 ^ v3831)
   t56 = (v3869 ^ v3867)
   t57 = (v3871 * v3867)
   t58 = (v3882 >> 0x3c)
   t59 = (v3891 >> 0x20)
   t60 = (v3893 >> (zext<64>(extract<7:0>(v3884)) & 0x3f))
   t61 = (v3860 * v3820)
   t62 = (v3900 ^ v3878)
   t63 = (v3911 * v3867)
   t64 = (v3907 ^ v3918)
   t65 = (v3931 ^ v3929)
   t66 = (v3944 * v3929)
   t67 = (v3955 >> 0x3c)
   t68 = (v3964 >> 0x20)
   t69 = (v3966 >> (zext<64>(extract<7:0>(v3957)) & 0x3f))
   t70 = (v3980 ^ v3922)
   t71 = (v3973 ^ v3951)
   t72 = (v4002 * v3929)
   t73 = (v4009 ^ v3918)
   t74 = (v4020 ^ v4013)
   t75 = (v3257 ^ v4042)
   t76 = (v4044 * v4042)
   t77 = (v4055 >> 0x3c)
   t78 = (v4064 >> 0x20)
   t79 = (v4066 >> (zext<64>(extract<7:0>(v4057)) & 0x3f))
   t80 = (v4073 ^ v4051)
   t81 = (v4080 * v4042)
   t82 = (v4087 ^ v3918)
   t83 = (v4098 ^ v4091)
   t84 = (v4118 | v3989)
   t85 = (v4120 | v4100)
   t86 = concat(extract<63:8>(v4127), ((v4132 == 1) ? 0x1 : 0x0))
   t87 = concat(extract<63:8>(v4127), (((v4132 == 1) ? 0x1 : 0x0) | ((v3676 == 1) ? 0x1 : 0x0)))
   t88 = zext<?>(v4331)
   t89 = zext<?>(v4334)
   t90 = concat(extract<63:8>(v3590), 0x0)
   t91 = (v4882 | v4335)
   t92 = (v4896 * v4889)
   t93 = (v4915 + v4898)
   t94 = (v4929 ^ v4927)
   t95 = (v4931 * v4927)
   t96 = (v4942 >> 0x3c)
   t97 = (v4951 >> 0x20)
   t98 = (v4953 >> (zext<64>(extract<7:0>(v4944)) & 0x3f))
   t99 = (v4960 ^ v4938)
  t100 = (v4976 ^ v4974)
  t101 = (v4978 * v4974)
  t102 = (v4989 >> 0x3c)
  t103 = (v4998 >> 0x20)
  t104 = (v5000 >> (zext<64>(extract<7:0>(v4991)) & 0x3f))
  t105 = (v4967 * v4927)
  t106 = (v5007 ^ v4985)
  t107 = (v5018 * v4974)
  t108 = (v5025 ^ v5014)
  t109 = (v5049 * v4902)
  t110 = (v5055 + v5051)
  t111 = (v4925 * v2059)
  t112 = (v5082 ^ v5036)
  t113 = (v5102 - v5084)
  t114 = (v5112 + v5104)
  t115 = (v5104 + v2058)
  t116 = (v5057 * 0x600000000400)
  t117 = (v5373 - v5222)
  t118 = (v5401 + v5393)
  t119 = (v5411 + v5222)
  t120 = (v3387 ^ v5507)
  t121 = (v5509 * v5507)
  t122 = (v5520 >> 0x3c)
  t123 = (v5529 >> 0x20)
  t124 = (v5531 >> (zext<64>(extract<7:0>(v5522)) & 0x3f))
  t125 = (v5538 ^ v5516)
  t126 = (v5545 * v5507)
  t127 = (v5552 ^ v3481)
  t128 = (v5556 - v5609)
  t129 = (v5625 + v5617)
  t130 = (v5627 * v4335)
  t131 = (v5635 + v5609)
  t132 = (v5707 - v5639)
  t133 = (v5723 - v5639)
  t134 = (v5725 - v5719)
  t135 = (v5779 + v5733)
  t136 = (v5813 + v5639)
  t137 = (v5800 - v5639)
  t138 = (v5823 - v5719)
  t139 = (v5847 - v5815)
  t140 = (v5839 - v5859)
  t141 = (v5871 + v5863)
  t142 = (v5815 + v5181)
  t143 = (v5881 + v5859)
  t144 = (v5897 + v5889)
  t145 = (v5934 | v3982)
  t146 = (v5943 & v5945)
  t147 = (v5936 | v4022)
  t148 = concat(0x0, ((v5970 == 0) ? 0x1 : 0x0))
  t149 = zext<?>(v6002)
  t150 = (v6023 | v6003)
  t151 = (v6032 * v5114)
  t152 = (v5133 - v6039)
  t153 = (v6039 + v5084)
  t154 = (v6059 + v6051)
  t155 = (v6061 + v6087)
  t156 = (v6110 ^ v5029)
  t157 = (v6119 + v6112)
  t158 = (v6129 * v6131)
  t159 = (v6133 + v6137)
  t160 = (v6151 + v6137)
  t161 = (v6167 & v5945)
  t162 = (v6121 + v6178)
  t163 = (v6180 & v6169)
  t164 = (v6121 >> 0x2a)
  t165 = zext<?>(v6211)
  t166 = (v6212 << 0x2a)
  t167 = (v6220 | v6182)
  t168 = (v6137 - v6163)
  t169 = (v6234 + v6151)
  t170 = (v6252 + v6227)
  t171 = (v6260 * v6262)
  t172 = (v6244 - v6264)
  t173 = (v6300 ^ v5209)
  t174 = (v6308 + v6252)
  t175 = (v6315 - v6264)
  t176 = (v6323 + v6264)
  t177 = (v6331 - v6283)
  t178 = (v6339 + v6283)
  t179 = (v6363 + v6355)
  t180 = (v6365 + v6375)
  t181 = (v6427 * v5207)
  t182 = (v6439 * v6437)
  t183 = (v6443 + v6429)
  t184 = (v6441 * v6425)
  t185 = (v6459 ^ v6461)
  t186 = (v6470 + v6463)
  t187 = (v6480 * v5207)
  t188 = (v6472 + v6455)
  t189 = (v6486 + v6482)
  t190 = (v6502 * v5207)
  t191 = (v5207 * v6437)
  t192 = (v6514 + v6482)
  t193 = (v6494 * v6262)
  t194 = (v6455 - v6529)
  t195 = (v6504 + v6533)
  t196 = (v6508 + v6533)
  t197 = (v6521 + v6533)
  t198 = (v6549 - v6567)
  t199 = (v6557 - v6567)
  t200 = (v6601 + v6593)
  t201 = (v6529 + v6447)
  t202 = (v6611 + v6567)
  t203 = (v6627 + v6637)
  t204 = (v6662 ^ v6461)
  t205 = (v6671 - v6664)
  t206 = (v6681 + v6673)
  t207 = (v6713 | v6003)
  t208 = (v6720 * v6683)
  t209 = (v6731 + v6664)
  t210 = (v6733 + v6727)
  t211 = (v6760 + 0x2)
  t212 = (v6762 & v6770)
  t213 = zext<?>(v6789)
  t214 = (v6790 << 0x2a)
  t215 = (v6798 | v6772)
  t216 = (v6814 * v6812)
  t217 = (v6965 * v6973)
  t218 = (v6955 - v6975)
  t219 = (v6987 + v6979)
  t220 = (v6979 - v6997)
  t221 = (v7009 + v7001)
  t222 = (v6816 - v7037)
  t223 = (v7037 + v7047)
  t224 = (v6227 - v7051)
  t225 = (v7059 * v6973)
  t226 = (v7051 + v7067)
  t227 = (v7067 + v7047)
  t228 = -(v7079)
  t229 = (v7095 + v7071)
  t230 = (v7120 * v4889)
  t231 = (v7126 + v7122)
  t232 = (v7128 * v3257)
  t233 = (v7203 | v5577)
  t234 = (v7205 * v7226)
  t235 = (v7252 - v7234)
  t236 = (v7280 - v7234)
  t237 = (v7288 - v7268)
  t238 = (v7308 + v7234)
  t239 = (v7316 + v7268)
  t240 = (v7332 + v7324)
  t241 = (v7334 + v7304)
  t242 = (v7361 * v4889)
  t243 = (v7367 + v7363)
  t244 = (v7369 * v5222)
  t245 = (v7445 + v7437)
  t246 = (v7437 - v7455)
  t247 = (v7467 + v7459)
  t248 = (v7481 + v6975)
  t249 = (v7489 + v6997)
  t250 = (v7505 + v7455)
  t251 = (v7529 + v7521)
  t252 = (v7531 + v5913)
  t253 = (v7789 * v7787)
  t254 = (v7795 >> 0x20)
  t255 = (v7804 >> 0x3c)
  t256 = (v7797 >> (zext<64>(extract<7:0>(v7806)) & 0x3f))
  t257 = (v7813 ^ v7791)
  t258 = (v7820 * v7787)
  t259 = (v7827 ^ v7779)
  t260 = (v7838 * v7831)
  t261 = -(v7840)
  t262 = (v7856 * v7831)
  t263 = -(v7858)
  t264 = (v7785 * v7831)
  t265 = -(v7885)
  t266 = (v7901 * v7831)
  t267 = (v7907 ^ v7779)
  t268 = (v7909 ^ v7903)
  t269 = (v7781 * v7831)
  t270 = (v7927 - v7923)
  t271 = extract<63:56>(v2059)
  t272 = extract<55:48>(v2059)
  t273 = extract<47:40>(v2059)
  t274 = extract<39:32>(v2059)
  t275 = extract<31:24>(v2059)
  t276 = extract<23:16>(v2059)
  t277 = extract<15:8>(v2059)
  t278 = extract<63:56>(v2050)
  t279 = extract<55:48>(v2050)
  t280 = extract<47:40>(v2050)
  t281 = extract<39:32>(v2050)
  t282 = extract<31:24>(v2050)
  t283 = extract<23:16>(v2050)
  t284 = extract<15:8>(v2050)
  t285 = extract<63:56>(v2056)
  t286 = extract<55:48>(v2056)
  t287 = extract<47:40>(v2056)
  t288 = extract<39:32>(v2056)
  t289 = extract<31:24>(v2056)
  t290 = extract<23:16>(v2056)
  t291 = extract<15:8>(v2056)
  t292 = extract<63:56>(v2048)
  t293 = extract<55:48>(v2048)
  t294 = extract<47:40>(v2048)
  t295 = extract<39:32>(v2048)
  t296 = extract<31:24>(v2048)
  t297 = extract<23:16>(v2048)
  t298 = extract<15:8>(v2048)
  t299 = extract<63:56>(v2049)
  t300 = extract<55:48>(v2049)
  t301 = extract<47:40>(v2049)
  t302 = extract<39:32>(v2049)
  t303 = extract<31:24>(v2049)
  t304 = extract<23:16>(v2049)
  t305 = extract<15:8>(v2049)
  t306 = extract<63:56>(v2055)
  t307 = extract<55:48>(v2055)
  t308 = extract<47:40>(v2055)
  t309 = extract<39:32>(v2055)
  t310 = extract<31:24>(v2055)
  t311 = extract<23:16>(v2055)
  t312 = extract<15:8>(v2055)
  t313 = extract<63:56>(v2054)
  t314 = extract<55:48>(v2054)
  t315 = extract<47:40>(v2054)
  t316 = extract<39:32>(v2054)
  t317 = extract<31:24>(v2054)
  t318 = extract<23:16>(v2054)
  t319 = extract<15:8>(v2054)
  t320 = extract<63:56>(v2051)
  t321 = extract<55:48>(v2051)
  t322 = extract<47:40>(v2051)
  t323 = extract<39:32>(v2051)
  t324 = extract<31:24>(v2051)
  t325 = extract<23:16>(v2051)
  t326 = extract<15:8>(v2051)
  t327 = extract<63:56>(v2247)
  t328 = extract<55:48>(v2247)
  t329 = extract<47:40>(v2247)
  t330 = extract<39:32>(v2247)
  t331 = extract<31:24>(v2247)
  t332 = extract<23:16>(v2247)
  t333 = extract<15:8>(v2247)
  t334 = extract<63:56>(v2058)
  t335 = extract<55:48>(v2058)
  t336 = extract<47:40>(v2058)
  t337 = extract<39:32>(v2058)
  t338 = extract<31:24>(v2058)
  t339 = extract<23:16>(v2058)
  t340 = extract<15:8>(v2058)
  t341 = extract<63:56>(v2053)
  t342 = extract<55:48>(v2053)
  t343 = extract<47:40>(v2053)
  t344 = extract<39:32>(v2053)
  t345 = extract<31:24>(v2053)
  t346 = extract<23:16>(v2053)
  t347 = extract<15:8>(v2053)
  t348 = extract<63:56>(v2057)
  t349 = extract<55:48>(v2057)
  t350 = extract<47:40>(v2057)
  t351 = extract<39:32>(v2057)
  t352 = extract<31:24>(v2057)
  t353 = extract<23:16>(v2057)
  t354 = extract<15:8>(v2057)
  t355 = extract<63:56>(v3278)
  t356 = extract<55:48>(v3278)
  t357 = extract<47:40>(v3278)
  t358 = extract<39:32>(v3278)
  t359 = extract<31:24>(v3278)
  t360 = extract<23:16>(v3278)
  t361 = extract<15:8>(v3278)
  t362 = extract<63:56>(v3303)
  t363 = extract<55:48>(v3303)
  t364 = extract<47:40>(v3303)
  t365 = extract<39:32>(v3303)
  t366 = extract<31:24>(v3303)
  t367 = extract<23:16>(v3303)
  t368 = extract<15:8>(v3303)
  t369 = (v3330 - v3271)
  t370 = (extract<31:0>(v3303) + zext<?>(v3339))
  t371 = (v3271 - 0x1)
  t372 = ((v3345 + 0xffffffff) + zext<?>(v3356))
  t373 = (v3362 - extract<31:0>(v3323))
  t374 = extract<63:56>(v3481)
  t375 = extract<55:48>(v3481)
  t376 = extract<47:40>(v3481)
  t377 = extract<39:32>(v3481)
  t378 = extract<31:24>(v3481)
  t379 = extract<23:16>(v3481)
  t380 = extract<15:8>(v3481)
  t381 = extract<31:0>(v3678)
  t382 = extract<63:56>(v3257)
  t383 = extract<55:48>(v3257)
  t384 = extract<47:40>(v3257)
  t385 = extract<39:32>(v3257)
  t386 = extract<31:24>(v3257)
  t387 = extract<23:16>(v3257)
  t388 = extract<15:8>(v3257)
  t389 = extract<63:56>(v3982)
  t390 = extract<55:48>(v3982)
  t391 = extract<47:40>(v3982)
  t392 = extract<39:32>(v3982)
  t393 = extract<31:24>(v3982)
  t394 = extract<23:16>(v3982)
  t395 = extract<15:8>(v3982)
  t396 = extract<63:56>(v4022)
  t397 = extract<55:48>(v4022)
  t398 = extract<47:40>(v4022)
  t399 = extract<39:32>(v4022)
  t400 = extract<31:24>(v4022)
  t401 = extract<23:16>(v4022)
  t402 = extract<15:8>(v4022)
  t403 = extract<63:56>(v4100)
  t404 = extract<55:48>(v4100)
  t405 = extract<47:40>(v4100)
  t406 = extract<39:32>(v4100)
  t407 = extract<31:24>(v4100)
  t408 = extract<23:16>(v4100)
  t409 = extract<15:8>(v4100)
  t410 = (((v4132 == 1) ? 0x1 : 0x0) | ((v3676 == 1) ? 0x1 : 0x0))
  t411 = zext<?>(v4330)
  t412 = (v4331 & 0x1)
  t413 = extract<63:56>(v4335)
  t414 = extract<55:48>(v4335)
  t415 = extract<47:40>(v4335)
  t416 = extract<39:32>(v4335)
  t417 = extract<31:24>(v4334)
  t418 = extract<23:16>(v4334)
  t419 = extract<15:8>(v4334)
  t420 = extract<63:56>(v4889)
  t421 = extract<55:48>(v4889)
  t422 = extract<47:40>(v4889)
  t423 = extract<39:32>(v4889)
  t424 = extract<31:24>(v4889)
  t425 = extract<23:16>(v4889)
  t426 = extract<15:8>(v4889)
  t427 = extract<63:56>(v5029)
  t428 = extract<55:48>(v5029)
  t429 = extract<47:40>(v5029)
  t430 = extract<39:32>(v5029)
  t431 = extract<31:24>(v5029)
  t432 = extract<23:16>(v5029)
  t433 = extract<15:8>(v5029)
  t434 = extract<63:56>(v5067)
  t435 = extract<55:48>(v5067)
  t436 = extract<47:40>(v5067)
  t437 = extract<39:32>(v5067)
  t438 = extract<31:24>(v5067)
  t439 = extract<23:16>(v5067)
  t440 = extract<15:8>(v5067)
  t441 = extract<63:56>(v5084)
  t442 = extract<55:48>(v5084)
  t443 = extract<47:40>(v5084)
  t444 = extract<39:32>(v5084)
  t445 = extract<31:24>(v5084)
  t446 = extract<23:16>(v5084)
  t447 = extract<15:8>(v5084)
  t448 = extract<63:56>(v5114)
  t449 = extract<55:48>(v5114)
  t450 = extract<47:40>(v5114)
  t451 = extract<39:32>(v5114)
  t452 = extract<31:24>(v5114)
  t453 = extract<23:16>(v5114)
  t454 = extract<15:8>(v5114)
  t455 = extract<63:56>(v5141)
  t456 = extract<55:48>(v5141)
  t457 = extract<47:40>(v5141)
  t458 = extract<39:32>(v5141)
  t459 = extract<31:24>(v5141)
  t460 = extract<23:16>(v5141)
  t461 = extract<15:8>(v5141)
  t462 = extract<63:56>(v5194)
  t463 = extract<55:48>(v5194)
  t464 = extract<47:40>(v5194)
  t465 = extract<39:32>(v5194)
  t466 = extract<31:24>(v5194)
  t467 = extract<23:16>(v5194)
  t468 = extract<15:8>(v5194)
  t469 = extract<63:56>(v5209)
  t470 = extract<55:48>(v5209)
  t471 = extract<47:40>(v5209)
  t472 = extract<39:32>(v5209)
  t473 = extract<31:24>(v5209)
  t474 = extract<23:16>(v5209)
  t475 = extract<15:8>(v5209)
  t476 = extract<63:56>(v5222)
  t477 = extract<55:48>(v5222)
  t478 = extract<47:40>(v5222)
  t479 = extract<39:32>(v5222)
  t480 = extract<31:24>(v5222)
  t481 = extract<23:16>(v5222)
  t482 = extract<15:8>(v5222)
  t483 = extract<63:56>(v5415)
  t484 = extract<55:48>(v5415)
  t485 = extract<47:40>(v5415)
  t486 = extract<39:32>(v5415)
  t487 = extract<31:24>(v5415)
  t488 = extract<23:16>(v5415)
  t489 = extract<15:8>(v5415)
  t490 = extract<63:56>(v5913)
  t491 = extract<55:48>(v5913)
  t492 = extract<47:40>(v5913)
  t493 = extract<39:32>(v5913)
  t494 = extract<31:24>(v5913)
  t495 = extract<23:16>(v5913)
  t496 = extract<15:8>(v5913)
  t497 = extract<63:56>(v5947)
  t498 = extract<55:48>(v5947)
  t499 = extract<47:40>(v5947)
  t500 = extract<39:32>(v5947)
  t501 = extract<31:24>(v5947)
  t502 = extract<23:16>(v5947)
  t503 = extract<15:8>(v5947)
  t504 = extract<63:56>(v5921)
  t505 = extract<55:48>(v5921)
  t506 = extract<47:40>(v5921)
  t507 = extract<39:32>(v5921)
  t508 = extract<31:24>(v5921)
  t509 = extract<23:16>(v5921)
  t510 = extract<15:8>(v5921)
  t511 = extract<63:56>(v5985)
  t512 = extract<55:48>(v5985)
  t513 = extract<47:40>(v5985)
  t514 = extract<39:32>(v5985)
  t515 = extract<31:24>(v5985)
  t516 = extract<23:16>(v5985)
  t517 = extract<15:8>(v5985)
  t518 = (extract<31:0>(v6000) & extract<31:0>(v3678))
  t519 = extract<63:56>(v6003)
  t520 = extract<55:48>(v6003)
  t521 = extract<47:40>(v6003)
  t522 = extract<39:32>(v6003)
  t523 = extract<31:24>(v6002)
  t524 = extract<23:16>(v6002)
  t525 = extract<15:8>(v6002)
  t526 = extract<63:56>(v6091)
  t527 = extract<55:48>(v6091)
  t528 = extract<47:40>(v6091)
  t529 = extract<39:32>(v6091)
  t530 = extract<31:24>(v6091)
  t531 = extract<23:16>(v6091)
  t532 = extract<15:8>(v6091)
  t533 = (v6182 - v6171)
  t534 = ((extract<31:0>(v6196) + 0x1f) + zext<?>(v6205))
  t535 = extract<63:56>(v6379)
  t536 = extract<55:48>(v6379)
  t537 = extract<47:40>(v6379)
  t538 = extract<39:32>(v6379)
  t539 = extract<31:24>(v6379)
  t540 = extract<23:16>(v6379)
  t541 = extract<15:8>(v6379)
  t542 = extract<63:56>(v6641)
  t543 = extract<55:48>(v6641)
  t544 = extract<47:40>(v6641)
  t545 = extract<39:32>(v6641)
  t546 = extract<31:24>(v6641)
  t547 = extract<23:16>(v6641)
  t548 = extract<15:8>(v6641)
  t549 = extract<63:56>(v6741)
  t550 = extract<55:48>(v6741)
  t551 = extract<47:40>(v6741)
  t552 = extract<39:32>(v6741)
  t553 = extract<31:24>(v6741)
  t554 = extract<23:16>(v6741)
  t555 = extract<15:8>(v6741)
  t556 = (v6772 - v5947)
  t557 = (extract<31:0>(v6787) + zext<?>(v6781))
  t558 = extract<63:56>(v7099)
  t559 = extract<55:48>(v7099)
  t560 = extract<47:40>(v7099)
  t561 = extract<39:32>(v7099)
  t562 = extract<31:24>(v7099)
  t563 = extract<23:16>(v7099)
  t564 = extract<15:8>(v7099)
  t565 = extract<63:56>(v7136)
  t566 = extract<55:48>(v7136)
  t567 = extract<47:40>(v7136)
  t568 = extract<39:32>(v7136)
  t569 = extract<31:24>(v7136)
  t570 = extract<23:16>(v7136)
  t571 = extract<15:8>(v7136)
  t572 = extract<63:56>(v7151)
  t573 = extract<55:48>(v7151)
  t574 = extract<47:40>(v7151)
  t575 = extract<39:32>(v7151)
  t576 = extract<31:24>(v7151)
  t577 = extract<23:16>(v7151)
  t578 = extract<15:8>(v7151)
  t579 = extract<63:56>(v7342)
  t580 = extract<55:48>(v7342)
  t581 = extract<47:40>(v7342)
  t582 = extract<39:32>(v7342)
  t583 = extract<31:24>(v7342)
  t584 = extract<23:16>(v7342)
  t585 = extract<15:8>(v7342)
  t586 = extract<63:56>(v7377)
  t587 = extract<55:48>(v7377)
  t588 = extract<47:40>(v7377)
  t589 = extract<39:32>(v7377)
  t590 = extract<31:24>(v7377)
  t591 = extract<23:16>(v7377)
  t592 = extract<15:8>(v7377)
  t593 = extract<63:56>(v7597)
  t594 = extract<55:48>(v7597)
  t595 = extract<47:40>(v7597)
  t596 = extract<39:32>(v7597)
  t597 = extract<31:24>(v7597)
  t598 = extract<23:16>(v7597)
  t599 = extract<15:8>(v7597)
  t600 = extract<63:56>(v7601)
  t601 = extract<55:48>(v7601)
  t602 = extract<47:40>(v7601)
  t603 = extract<39:32>(v7601)
  t604 = extract<31:24>(v7601)
  t605 = extract<23:16>(v7601)
  t606 = extract<15:8>(v7601)
  t607 = extract<63:56>(v7621)
  t608 = extract<55:48>(v7621)
  t609 = extract<47:40>(v7621)
  t610 = extract<39:32>(v7621)
  t611 = extract<31:24>(v7621)
  t612 = extract<23:16>(v7621)
  t613 = extract<15:8>(v7621)
  t614 = extract<63:56>(v7611)
  t615 = extract<55:48>(v7611)
  t616 = extract<47:40>(v7611)
  t617 = extract<39:32>(v7611)
  t618 = extract<31:24>(v7611)
  t619 = extract<23:16>(v7611)
  t620 = extract<15:8>(v7611)
  t621 = extract<63:56>(v7617)
  t622 = extract<55:48>(v7617)
  t623 = extract<47:40>(v7617)
  t624 = extract<39:32>(v7617)
  t625 = extract<31:24>(v7617)
  t626 = extract<23:16>(v7617)
  t627 = extract<15:8>(v7617)
  t628 = extract<63:56>(v7575)
  t629 = extract<55:48>(v7575)
  t630 = extract<47:40>(v7575)
  t631 = extract<39:32>(v7575)
  t632 = extract<31:24>(v7575)
  t633 = extract<23:16>(v7575)
  t634 = extract<15:8>(v7575)
  t635 = extract<63:56>(v7631)
  t636 = extract<55:48>(v7631)
  t637 = extract<47:40>(v7631)
  t638 = extract<39:32>(v7631)
  t639 = extract<31:24>(v7631)
  t640 = extract<23:16>(v7631)
  t641 = extract<15:8>(v7631)
  t642 = extract<63:56>(v7609)
  t643 = extract<55:48>(v7609)
  t644 = extract<47:40>(v7609)
  t645 = extract<39:32>(v7609)
  t646 = extract<31:24>(v7609)
  t647 = extract<23:16>(v7609)
  t648 = extract<15:8>(v7609)
  t649 = extract<63:56>(v7581)
  t650 = extract<55:48>(v7581)
  t651 = extract<47:40>(v7581)
  t652 = extract<39:32>(v7581)
  t653 = extract<31:24>(v7581)
  t654 = extract<23:16>(v7581)
  t655 = extract<15:8>(v7581)
  t656 = extract<63:56>(v7591)
  t657 = extract<55:48>(v7591)
  t658 = extract<47:40>(v7591)
  t659 = extract<39:32>(v7591)
  t660 = extract<31:24>(v7591)
  t661 = extract<23:16>(v7591)
  t662 = extract<15:8>(v7591)
  t663 = extract<7:0>(v7929)
  t664 = (0x2 * extract<7:0>(v7929))
  t665 = (0x3 * extract<7:0>(v7929))
  t666 = (0x4 * extract<7:0>(v7929))
  t667 = (0x5 * extract<7:0>(v7929))
  t668 = (0x6 * extract<7:0>(v7929))
  t669 = (0x7 * extract<7:0>(v7929))
  t670 = (0x8 * extract<7:0>(v7929))
  t671 = (0x9 * extract<7:0>(v7929))
  t672 = (0xa * extract<7:0>(v7929))
  t673 = (0xb * extract<7:0>(v7929))
  t674 = (0xc * extract<7:0>(v7929))
  t675 = (0xd * extract<7:0>(v7929))
  t676 = (0xe * extract<7:0>(v7929))
  t677 = (0xf * extract<7:0>(v7929))
  t678 = (0x10 * extract<7:0>(v7929))
  t679 = (0x11 * extract<7:0>(v7929))
  t680 = (0x12 * extract<7:0>(v7929))
  t681 = (0x13 * extract<7:0>(v7929))
  t682 = (0x14 * extract<7:0>(v7929))
  t683 = (0x15 * extract<7:0>(v7929))
  t684 = (0x16 * extract<7:0>(v7929))
  t685 = (0x17 * extract<7:0>(v7929))
  t686 = (0x18 * extract<7:0>(v7929))
  t687 = (0x19 * extract<7:0>(v7929))
  t688 = (0x1a * extract<7:0>(v7929))
  t689 = (0x1b * extract<7:0>(v7929))
  t690 = (0x1c * extract<7:0>(v7929))
  t691 = (0x1d * extract<7:0>(v7929))
  t692 = (0x1e * extract<7:0>(v7929))
  t693 = (0x1f * extract<7:0>(v7929))
  t694 = (0x20 * extract<7:0>(v7929))
  t695 = (0x21 * extract<7:0>(v7929))
  t696 = (0x22 * extract<7:0>(v7929))
  t697 = (0x23 * extract<7:0>(v7929))
  t698 = (0x24 * extract<7:0>(v7929))
  t699 = (0x25 * extract<7:0>(v7929))
  t700 = (0x26 * extract<7:0>(v7929))
  t701 = (0x27 * extract<7:0>(v7929))
  t702 = (0x28 * extract<7:0>(v7929))
  t703 = (0x29 * extract<7:0>(v7929))
  t704 = (0x2a * extract<7:0>(v7929))
  t705 = (0x2b * extract<7:0>(v7929))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181458be6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1809eed66: mov rbp, rsp
    rbp = v2770;

    // 0x1809eed70: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1809eed7f: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x1809eedb9: mov rdx, rcx
    rdx = v2805;

    // 0x1809eedc4: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x1809eedea: imul rcx, rdi
    rcx = v2911;

    // 0x1809eee32: mov rsi, r15
    rsi = v2878;

    // 0x1809eee35: xor rsi, rdx
    rsi = v3021;

    // 0x1809eee3c: mov rcx, rsi
    rcx = v3032;

    // 0x1809eee43: mov r11, rsi
    r11 = v3032;

    // 0x1809eee4a: shr r11, cl
    r11 = v3047;

    // 0x1809eee57: mov r8, r15
    r8 = v2878;

    // 0x1809eee5a: xor r8, rdi
    r8 = v3061;

    // 0x1809eee61: mov rcx, r8
    rcx = v3072;

    // 0x1809eee68: mov rax, r8
    rax = v3072;

    // 0x1809eee8a: mov rdi, r15
    rdi = v2878;

    // 0x1809eee8d: xor rdi, rdx
    rdi = v3123;

    // 0x1809eee94: mov rcx, rdi
    rcx = v3134;

    // 0x1809eee9b: mov rsi, rdi
    rsi = v3134;

    // 0x1809eeeaf: mov r10, r15
    r10 = v2878;

    // 0x1809eeeb2: xor r10, r9
    r10 = v3163;

    // 0x1809eeeb9: mov rcx, r10
    rcx = v3174;

    // 0x1809eeec0: mov r8, r10
    r8 = v3174;

    // 0x1809eeee8: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2247;

    // 0x1809eeef0: mov rcx, r13
    rcx = v3257;

    // 0x1809eeef3: neg rcx
    rcx = t1;

    // 0x1809eef00: and rcx, r10
    rcx = t2;

    // 0x1809eef03: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x1809eef0f: mov rdx, rdi
    rdx = v3278;

    // 0x1809eef12: sub rdx, r13
    rdx = t3;

    // 0x1809eef15: mov r14, rdi
    r14 = v3278;

    // 0x1809eef18: shr r14, 0x2a
    r14 = t4;

    // 0x1809eef23: mov rdi, r13
    rdi = v3257;

    // 0x1809eef26: shr rdi, 0x2a
    rdi = t5;

    // 0x1809eef2a: and rdx, r10
    rdx = t6;

    // 0x1809eef30: adc r14d, 0
    r14 = t7;

    // 0x1809eef38: adc r14d, -1
    r14 = t8;

    // 0x1809eef3c: sub r14d, edi
    r14 = t9;

    // 0x1809eef3f: shl r14, 0x2a
    r14 = t10;

    // 0x1809eef43: or r14, rdx
    r14 = t11;

    // 0x1809eef50: mov r9, r14
    r9 = v3387;

    // 0x1809eef53: xor r9, rdx
    r9 = t12;

    // 0x1809eef56: imul r9, rdx
    r9 = t13;

    // 0x1809eef5a: mov rcx, r9
    rcx = v3405;

    // 0x1809eef5d: shr rcx, 0x3c
    rcx = t14;

    // 0x1809eef61: mov rdi, r9
    rdi = v3405;

    // 0x1809eef64: shr rdi, 0x20
    rdi = t15;

    // 0x1809eef68: shr rdi, cl
    rdi = t16;

    // 0x1809eef6b: xor rdi, r9
    rdi = t17;

    // 0x1809eef78: mov rbx, r14
    rbx = v3387;

    // 0x1809eef7b: xor rbx, r10
    rbx = t18;

    // 0x1809eef7e: imul rbx, r10
    rbx = t19;

    // 0x1809eef82: mov rcx, rbx
    rcx = v3452;

    // 0x1809eef85: shr rcx, 0x3c
    rcx = t20;

    // 0x1809eef89: mov r9, rbx
    r9 = v3452;

    // 0x1809eef8c: shr r9, 0x20
    r9 = t21;

    // 0x1809eef90: shr r9, cl
    r9 = t22;

    // 0x1809eef93: imul rdi, rdx
    rdi = t23;

    // 0x1809eef97: xor r9, rbx
    r9 = t24;

    // 0x1809eef9a: imul r9, r10
    r9 = t25;

    // 0x1809eef9e: xor r9, rdi
    r9 = t26;

    // 0x1809eefab: mov r10, r14
    r10 = v3387;

    // 0x1809eefae: xor r10, rdx
    r10 = t27;

    // 0x1809eefb1: imul r10, rdx
    r10 = t28;

    // 0x1809eefb5: mov rcx, r10
    rcx = v3514;

    // 0x1809eefb8: shr rcx, 0x3c
    rcx = t29;

    // 0x1809eefbc: mov rbx, r10
    rbx = v3514;

    // 0x1809eefbf: shr rbx, 0x20
    rbx = t30;

    // 0x1809eefc3: shr rbx, cl
    rbx = t31;

    // 0x1809eefd0: xor rcx, r9
    rcx = t32;

    // 0x1809eefd3: xor rbx, r10
    rbx = t33;

    // 0x1809eefd6: imul rbx, rdx
    rbx = t34;

    // 0x1809eefda: xor rbx, rdi
    rbx = t35;

    // 0x1809eefee: xor rdx, rbx
    rdx = t36;

    // 0x1809eeff1: or rdx, rcx
    rdx = t37;

    // 0x1809eeffe: mov r10, r14
    r10 = v3387;

    // 0x1809ef001: xor r10, r9
    r10 = t38;

    // 0x1809ef004: imul r10, r9
    r10 = t39;

    // 0x1809ef008: mov rcx, r10
    rcx = v3608;

    // 0x1809ef00b: shr rcx, 0x3c
    rcx = t40;

    // 0x1809ef00f: mov rbx, r10
    rbx = v3608;

    // 0x1809ef012: shr rbx, 0x20
    rbx = t41;

    // 0x1809ef016: shr rbx, cl
    rbx = t42;

    // 0x1809ef019: xor rbx, r10
    rbx = t43;

    // 0x1809ef01c: imul rbx, r9
    rbx = t44;

    // 0x1809ef020: xor rbx, rdi
    rbx = t45;

    // 0x1809ef02d: xor rcx, rbx
    rcx = t46;

    // 0x1809ef032: or rcx, rdx
    rcx = t47;

    // 0x1809ef035: setne dil
    rdi = t48;

    // 0x1809ef03c: sete dl
    rdx = t49;

    // 0x1809ef0ae: mov rax, r13
    rax = v3257;

    // 0x1809ef0b1: xor rax, r8
    rax = t50;

    // 0x1809ef0b4: imul rax, r8
    rax = t51;

    // 0x1809ef0b8: mov rcx, rax
    rcx = v3831;

    // 0x1809ef0bb: shr rcx, 0x3c
    rcx = t52;

    // 0x1809ef0bf: mov rsi, rax
    rsi = v3831;

    // 0x1809ef0c2: shr rsi, 0x20
    rsi = t53;

    // 0x1809ef0c6: shr rsi, cl
    rsi = t54;

    // 0x1809ef0c9: xor rsi, rax
    rsi = t55;

    // 0x1809ef0d6: mov r10, r13
    r10 = v3257;

    // 0x1809ef0d9: xor r10, r9
    r10 = t56;

    // 0x1809ef0dc: imul r10, r9
    r10 = t57;

    // 0x1809ef0e0: mov rcx, r10
    rcx = v3878;

    // 0x1809ef0e3: shr rcx, 0x3c
    rcx = t58;

    // 0x1809ef0e7: mov rax, r10
    rax = v3878;

    // 0x1809ef0ea: shr rax, 0x20
    rax = t59;

    // 0x1809ef0ee: shr rax, cl
    rax = t60;

    // 0x1809ef0f1: imul rsi, r8
    rsi = t61;

    // 0x1809ef0f5: xor rax, r10
    rax = t62;

    // 0x1809ef0f8: imul rax, r9
    rax = t63;

    // 0x1809ef0fc: xor rsi, rax
    rsi = t64;

    // 0x1809ef109: mov r9, r13
    r9 = v3257;

    // 0x1809ef113: xor r9, r8
    r9 = t65;

    // 0x1809ef116: imul r9, r8
    r9 = t66;

    // 0x1809ef11a: mov rcx, r9
    rcx = v3951;

    // 0x1809ef11d: shr rcx, 0x3c
    rcx = t67;

    // 0x1809ef121: mov r10, r9
    r10 = v3951;

    // 0x1809ef124: shr r10, 0x20
    r10 = t68;

    // 0x1809ef128: shr r10, cl
    r10 = t69;

    // 0x1809ef135: xor rcx, rsi
    rcx = t70;

    // 0x1809ef138: mov rdi, rcx
    rdi = v3982;

    // 0x1809ef142: xor r10, r9
    r10 = t71;

    // 0x1809ef145: imul r10, r8
    r10 = t72;

    // 0x1809ef149: xor r10, rax
    r10 = t73;

    // 0x1809ef156: xor rcx, r10
    rcx = t74;

    // 0x1809ef159: mov r10, rcx
    r10 = v4022;

    // 0x1809ef16d: xor r13, rsi
    r13 = t75;

    // 0x1809ef170: imul r13, rsi
    r13 = t76;

    // 0x1809ef174: mov rcx, r13
    rcx = v4051;

    // 0x1809ef177: shr rcx, 0x3c
    rcx = t77;

    // 0x1809ef17b: mov r9, r13
    r9 = v4051;

    // 0x1809ef17e: shr r9, 0x20
    r9 = t78;

    // 0x1809ef182: shr r9, cl
    r9 = t79;

    // 0x1809ef185: xor r9, r13
    r9 = t80;

    // 0x1809ef188: imul r9, rsi
    r9 = t81;

    // 0x1809ef18c: xor r9, rax
    r9 = t82;

    // 0x1809ef199: xor rcx, r9
    rcx = t83;

    // 0x1809ef1a3: mov rax, r10
    rax = v4029;

    // 0x1809ef1a6: or rax, rdi
    rax = t84;

    // 0x1809ef1a9: or rax, rcx
    rax = t85;

    // 0x1809ef1ac: sete al
    rax = t86;

    // 0x1809ef1b9: mov r8, r15
    r8 = v2878;

    // 0x1809ef1bc: xor r8, rsi
    r8 = v4136;

    // 0x1809ef1c3: mov rcx, r8
    rcx = v4147;

    // 0x1809ef1ca: mov r10, r8
    r10 = v4147;

    // 0x1809ef1e5: mov r8, r15
    r8 = v2878;

    // 0x1809ef1e8: mov rdi, r15
    rdi = v2878;

    // 0x1809ef1eb: xor r8, rsi
    r8 = v4187;

    // 0x1809ef1f2: mov rcx, r8
    rcx = v4200;

    // 0x1809ef1f9: mov r9, r8
    r9 = v4200;

    // 0x1809ef224: mov r9, r15
    r9 = v2878;

    // 0x1809ef227: xor r9, r8
    r9 = v4256;

    // 0x1809ef22e: mov rcx, r9
    rcx = v4267;

    // 0x1809ef235: mov rbx, r9
    rbx = v4267;

    // 0x1809ef256: or al, dl
    rax = t87;

    // 0x1809ef258: movzx eax, al
    rax = t88;

    // 0x1809ef25b: and eax, dword ptr [rbp - 0x18]
    rax = t89;

    // 0x1809ef262: mov r11, qword ptr [rbp - 0x30]
    r11 = v2978;

    // 0x1809ef269: mov rax, qword ptr [rbp - 0x68]
    rax = v2863;

    // 0x1809ef273: sete dl
    rdx = t90;

    // 0x1809ef280: mov r8, r15
    r8 = v2878;

    // 0x1809ef283: xor r8, rsi
    r8 = v4375;

    // 0x1809ef28a: mov rcx, r8
    rcx = v4386;

    // 0x1809ef291: mov r9, r8
    r9 = v4386;

    // 0x1809ef298: shr r9, cl
    r9 = v4401;

    // 0x1809ef2a2: and dl, r11b
    rdx = t90;

    // 0x1809ef2d1: mov r9, r15
    r9 = v2878;

    // 0x1809ef2d4: xor r9, r8
    r9 = v4474;

    // 0x1809ef2db: mov rcx, r9
    rcx = v4485;

    // 0x1809ef2e2: mov rdx, r9
    rdx = v4485;

    // 0x1809ef2fa: mov r12, r15
    r12 = v2878;

    // 0x1809ef2fd: xor r12, rbx
    r12 = v4514;

    // 0x1809ef304: mov rcx, r12
    rcx = v4536;

    // 0x1809ef30b: mov r15, r12
    r15 = v4536;

    // 0x1809ef344: mov r9, rdi
    r9 = v4191;

    // 0x1809ef347: xor r9, rdx
    r9 = v4603;

    // 0x1809ef34e: mov rcx, r9
    rcx = v4625;

    // 0x1809ef355: mov rbx, r9
    rbx = v4625;

    // 0x1809ef376: mov r11, qword ptr [rbp - 8]
    r11 = v3008;

    // 0x1809ef38f: mov r9, rdi
    r9 = v4191;

    // 0x1809ef392: xor r9, r8
    r9 = v4701;

    // 0x1809ef399: mov rcx, r9
    rcx = v4712;

    // 0x1809ef3a0: mov r12, r9
    r12 = v4712;

    // 0x1809ef3d8: mov r11, rax
    r11 = v4357;

    // 0x1809ef3e5: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2833;

    // 0x1809ef3e9: or rcx, rsi
    rcx = v4456;

    // 0x1809ef3f7: or r8, rax
    r8 = v4835;

    // 0x1809ef405: or r8, rdi
    r8 = v4868;

    // 0x1809ef408: or r8, rcx
    r8 = v4875;

    // 0x1809ef40b: or r8, qword ptr [rbp - 0x38]
    r8 = t91;

    // 0x1809ef419: imul rax, r8
    rax = t92;

    // 0x1809ef41d: mov rdi, r8
    rdi = v4889;

    // 0x1809ef431: add rcx, rax
    rcx = t93;

    // 0x1809ef434: mov r9, rcx
    r9 = v4917;

    // 0x1809ef441: mov r8, r14
    r8 = v3387;

    // 0x1809ef444: xor r8, rax
    r8 = t94;

    // 0x1809ef447: imul r8, rax
    r8 = t95;

    // 0x1809ef44b: mov rcx, r8
    rcx = v4938;

    // 0x1809ef44e: shr rcx, 0x3c
    rcx = t96;

    // 0x1809ef452: mov rdx, r8
    rdx = v4938;

    // 0x1809ef455: shr rdx, 0x20
    rdx = t97;

    // 0x1809ef459: shr rdx, cl
    rdx = t98;

    // 0x1809ef45c: xor rdx, r8
    rdx = t99;

    // 0x1809ef469: mov rbx, r14
    rbx = v3387;

    // 0x1809ef46c: xor rbx, r8
    rbx = t100;

    // 0x1809ef46f: imul rbx, r8
    rbx = t101;

    // 0x1809ef473: mov rcx, rbx
    rcx = v4985;

    // 0x1809ef476: shr rcx, 0x3c
    rcx = t102;

    // 0x1809ef47a: mov rsi, rbx
    rsi = v4985;

    // 0x1809ef47d: shr rsi, 0x20
    rsi = t103;

    // 0x1809ef481: shr rsi, cl
    rsi = t104;

    // 0x1809ef484: imul rdx, rax
    rdx = t105;

    // 0x1809ef488: xor rsi, rbx
    rsi = t106;

    // 0x1809ef48b: imul rsi, r8
    rsi = t107;

    // 0x1809ef48f: xor rsi, rdx
    rsi = t108;

    // 0x1809ef492: mov rdx, rsi
    rdx = v5029;

    // 0x1809ef4a6: imul rax, rdi
    rax = t109;

    // 0x1809ef4b4: add rcx, rax
    rcx = t110;

    // 0x1809ef4b7: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2673;

    // 0x1809ef4bb: imul r9, qword ptr [rsi + 8]
    r9 = t111;

    // 0x1809ef4d1: xor rax, rdx
    rax = t112;

    // 0x1809ef4e5: sub r9, rax
    r9 = t113;

    // 0x1809ef4e8: mov rax, qword ptr [rsi + 0x38]
    rax = v2050;

    // 0x1809ef4ec: add rax, r9
    rax = t114;

    // 0x1809ef4f6: add r9, qword ptr [rsi + 0x120]
    r9 = t115;

    // 0x1809ef4fd: imul rcx, qword ptr [rsi + 0xf8]
    rcx = t116;

    // 0x1809ef51b: add rax, qword ptr [rsi + 0x50]
    rax = v2234;

    // 0x1809ef526: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x1809ef530: mov rax, qword ptr [rsi + 0x78]
    rax = v2048;

    // 0x1809ef53b: mov r12, qword ptr [rsi + 0x80]
    r12 = v2049;

    // 0x1809ef542: mov rax, qword ptr [rsi + 0xa0]
    rax = v2055;

    // 0x1809ef550: mov r8, qword ptr [rsi + 0x178]
    r8 = v2057;

    // 0x1809ef561: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2931;

    // 0x1809ef573: mov r13, r11
    r13 = v4802;

    // 0x1809ef579: mov rax, qword ptr [rbp - 0x48]
    rax = v2882;

    // 0x1809ef58d: mov rbx, rcx
    rbx = v5262;

    // 0x1809ef590: mov r11, qword ptr [rbp - 0x18]
    r11 = v2865;

    // 0x1809ef594: imul rbx, r11
    rbx = v5270;

    // 0x1809ef5b8: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2978;

    // 0x1809ef5bc: imul rdx, rdi
    rdx = v5305;

    // 0x1809ef5c6: imul rcx, qword ptr [rbp - 8]
    rcx = v5327;

    // 0x1809ef5e8: mov rbx, r13
    rbx = v5241;

    // 0x1809ef5f2: sub rax, r8
    rax = t117;

    // 0x1809ef5ff: add rdx, rax
    rdx = t118;

    // 0x1809ef602: imul rdx, rdi
    rdx = v5403;

    // 0x1809ef606: add rdx, r8
    rdx = t119;

    // 0x1809ef613: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4191;

    // 0x1809ef61a: mov r8, rdi
    r8 = v5425;

    // 0x1809ef61d: xor r8, rax
    r8 = v5423;

    // 0x1809ef624: mov rcx, r8
    rcx = v5436;

    // 0x1809ef62b: mov r13, r8
    r13 = v5436;

    // 0x1809ef65f: xor r14, rax
    r14 = t120;

    // 0x1809ef662: imul r14, rax
    r14 = t121;

    // 0x1809ef666: mov rcx, r14
    rcx = v5516;

    // 0x1809ef669: shr rcx, 0x3c
    rcx = t122;

    // 0x1809ef66d: mov rdx, r14
    rdx = v5516;

    // 0x1809ef670: shr rdx, 0x20
    rdx = t123;

    // 0x1809ef674: shr rdx, cl
    rdx = t124;

    // 0x1809ef677: xor rdx, r14
    rdx = t125;

    // 0x1809ef67a: imul rdx, rax
    rdx = t126;

    // 0x1809ef67e: xor rdx, qword ptr [rbp - 0xf0]
    rdx = t127;

    // 0x1809ef6a8: sub rcx, rax
    rcx = v5595;

    // 0x1809ef6ab: imul rcx, r11
    rcx = v5597;

    // 0x1809ef6af: add rcx, rax
    rcx = v5605;

    // 0x1809ef6b2: sub rdx, rcx
    rdx = t128;

    // 0x1809ef6bf: add r11, rdx
    r11 = t129;

    // 0x1809ef6c2: imul r11, qword ptr [rbp - 0x38]
    r11 = t130;

    // 0x1809ef6c7: add r11, rcx
    r11 = t131;

    // 0x1809ef6d4: mov rsi, rdi
    rsi = v5425;

    // 0x1809ef6d7: mov rdx, rdi
    rdx = v5425;

    // 0x1809ef6da: xor rdx, rax
    rdx = v5647;

    // 0x1809ef6e1: mov rcx, rdx
    rcx = v5660;

    // 0x1809ef6e8: mov rbx, rdx
    rbx = v5660;

    // 0x1809ef706: sub rax, r11
    rax = t132;

    // 0x1809ef709: mov r8, qword ptr [rbp - 0x58]
    r8 = v4855;

    // 0x1809ef70d: imul rax, r8
    rax = v5709;

    // 0x1809ef711: mov r10, rbx
    r10 = v5700;

    // 0x1809ef714: sub r10, r11
    r10 = t133;

    // 0x1809ef717: sub r10, rax
    r10 = t134;

    // 0x1809ef724: xor rsi, rdx
    rsi = v5741;

    // 0x1809ef72b: mov rcx, rsi
    rcx = v5750;

    // 0x1809ef732: mov r14, rsi
    r14 = v5750;

    // 0x1809ef746: add rcx, r10
    rcx = t135;

    // 0x1809ef753: mov r13, qword ptr [rbp - 0x80]
    r13 = v4456;

    // 0x1809ef75b: lea rdx, [rax + rcx]
    rdx = v5719;

    // 0x1809ef75f: add rdx, r11
    rdx = t136;

    // 0x1809ef762: sub r14, r11
    r14 = t137;

    // 0x1809ef765: sub r14, rax
    r14 = t138;

    // 0x1809ef768: sub r14, rcx
    r14 = v5831;

    // 0x1809ef775: sub rax, rdx
    rax = t139;

    // 0x1809ef778: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4835;

    // 0x1809ef77c: imul rax, rsi
    rax = v5849;

    // 0x1809ef780: sub r14, rax
    r14 = t140;

    // 0x1809ef78d: add rcx, r14
    rcx = t141;

    // 0x1809ef790: add rdx, qword ptr [rbp - 0xa0]
    rdx = t142;

    // 0x1809ef797: add rdx, rax
    rdx = t143;

    // 0x1809ef7a4: add rax, rdx
    rax = t144;

    // 0x1809ef7a7: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4782;

    // 0x1809ef7af: add rax, rcx
    rax = v5899;

    // 0x1809ef7b2: mov rcx, rax
    rcx = v5913;

    // 0x1809ef7b9: mov rax, qword ptr [rbp - 0xd8]
    rax = v4100;

    // 0x1809ef7c0: or rax, qword ptr [rbp - 0xe0]
    rax = t145;

    // 0x1809ef7c7: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3278;

    // 0x1809ef7d5: and rdi, r10
    rdi = t146;

    // 0x1809ef7dc: or rax, qword ptr [rbp - 0xe8]
    rax = t147;

    // 0x1809ef7e3: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2673;

    // 0x1809ef7ea: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5067;

    // 0x1809ef7fa: setne cl
    rcx = t148;

    // 0x1809ef7fd: and ecx, dword ptr [rbp - 0x50]
    rcx = t149;

    // 0x1809ef804: mov rax, qword ptr [rbp - 0x10]
    rax = v4817;

    // 0x1809ef808: or rax, r8
    rax = v5717;

    // 0x1809ef80b: mov r15, r8
    r15 = v5717;

    // 0x1809ef80e: or rax, rcx
    rax = t150;

    // 0x1809ef811: imul rax, qword ptr [rbp - 0xc0]
    rax = t151;

    // 0x1809ef819: sub r9, rax
    r9 = t152;

    // 0x1809ef81c: add rax, qword ptr [rbp - 0xc8]
    rax = t153;

    // 0x1809ef82d: add rcx, rax
    rcx = t154;

    // 0x1809ef830: or rdx, rsi
    rdx = v5857;

    // 0x1809ef837: imul r9, rdx
    r9 = v6043;

    // 0x1809ef83b: add rcx, r9
    rcx = t155;

    // 0x1809ef84c: xor rax, qword ptr [rbp - 0x88]
    rax = t156;

    // 0x1809ef85d: add r11, rax
    r11 = t157;

    // 0x1809ef86a: mov r14, qword ptr [rbp - 0xd0]
    r14 = v5194;

    // 0x1809ef871: imul rdx, r14
    rdx = t158;

    // 0x1809ef87f: add rdx, rsi
    rdx = t159;

    // 0x1809ef887: sub r14, rdx
    r14 = v6131;

    // 0x1809ef88a: lea rcx, [r14 + rsi]
    rcx = t160;

    // 0x1809ef88e: mov r9, qword ptr [rbp - 0x18]
    r9 = v5577;

    // 0x1809ef892: imul rcx, r9
    rcx = v6159;

    // 0x1809ef896: mov rax, r11
    rax = v6121;

    // 0x1809ef899: mov r8, r10
    r8 = v5945;

    // 0x1809ef89c: and rax, r10
    rax = t161;

    // 0x1809ef89f: mov r10, qword ptr [rbp - 0xb0]
    r10 = v2792;

    // 0x1809ef8a6: lea rdi, [r11 + r10]
    rdi = t162;

    // 0x1809ef8aa: and rdi, r8
    rdi = t163;

    // 0x1809ef8b1: shr r11, 0x2a
    r11 = t164;

    // 0x1809ef8b8: adc r11d, r10d
    r11 = t165;

    // 0x1809ef8bb: shl r11, 0x2a
    r11 = t166;

    // 0x1809ef8bf: or r11, rdi
    r11 = t167;

    // 0x1809ef8c2: sub rsi, rcx
    rsi = t168;

    // 0x1809ef8c5: mov r8, rsi
    r8 = v6234;

    // 0x1809ef8c8: add rsi, r14
    rsi = t169;

    // 0x1809ef8cb: sub r8, rdx
    r8 = v6242;

    // 0x1809ef8ce: lea rdi, [r8 + r11]
    rdi = t170;

    // 0x1809ef8d2: mov r14, qword ptr [rbp - 0x38]
    r14 = v4335;

    // 0x1809ef8d6: imul rdi, r14
    rdi = t171;

    // 0x1809ef8da: or r13, r15
    r13 = v6030;

    // 0x1809ef8dd: sub rsi, rdi
    rsi = t172;

    // 0x1809ef8e0: imul rsi, r13
    rsi = v6275;

    // 0x1809ef8ee: mov r13, qword ptr [rbp - 0x68]
    r13 = v2863;

    // 0x1809ef902: xor rax, qword ptr [rbp - 0x90]
    rax = t173;

    // 0x1809ef909: add rax, r8
    rax = t174;

    // 0x1809ef90c: add rcx, rdx
    rcx = v6163;

    // 0x1809ef90f: sub rax, rdi
    rax = t175;

    // 0x1809ef912: add rcx, rdi
    rcx = t176;

    // 0x1809ef915: sub rax, rsi
    rax = t177;

    // 0x1809ef918: add rcx, rsi
    rcx = t178;

    // 0x1809ef925: add rdx, rcx
    rdx = t179;

    // 0x1809ef928: mov r15, qword ptr [rbp - 8]
    r15 = v6069;

    // 0x1809ef92c: imul rax, r15
    rax = v6347;

    // 0x1809ef930: add rdx, rax
    rdx = t180;

    // 0x1809ef933: mov rax, qword ptr [rbp - 0x20]
    rax = v2673;

    // 0x1809ef93b: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3744;

    // 0x1809ef949: mov rax, qword ptr [rbp - 0x128]
    rax = v3713;

    // 0x1809ef950: or rax, r9
    rax = v6409;

    // 0x1809ef964: imul rdx, r12
    rdx = t181;

    // 0x1809ef968: imul rsi, r12
    rsi = v5207;

    // 0x1809ef976: mov rax, rsi
    rax = v6433;

    // 0x1809ef979: mov r8, rsi
    r8 = v6433;

    // 0x1809ef97c: imul rax, r10
    rax = t182;

    // 0x1809ef980: add rax, rdx
    rax = t183;

    // 0x1809ef983: imul r8, rcx
    r8 = t184;

    // 0x1809ef991: mov r9, qword ptr [rbp - 0x88]
    r9 = v5029;

    // 0x1809ef998: xor rdx, r9
    rdx = t185;

    // 0x1809ef9a5: add rcx, rdx
    rcx = t186;

    // 0x1809ef9ac: imul rsi, r12
    rsi = t187;

    // 0x1809ef9b0: add rcx, r8
    rcx = t188;

    // 0x1809ef9b3: add rcx, rsi
    rcx = t189;

    // 0x1809ef9c0: imul rdx, r12
    rdx = t190;

    // 0x1809ef9c4: imul r12, r10
    r12 = t191;

    // 0x1809ef9d5: add rdi, rsi
    rdi = t192;

    // 0x1809ef9d8: imul rcx, r14
    rcx = t193;

    // 0x1809ef9dc: sub r8, rcx
    r8 = t194;

    // 0x1809ef9df: add rdx, r8
    rdx = t195;

    // 0x1809ef9e2: add r12, r8
    r12 = t196;

    // 0x1809ef9e5: add rdi, r8
    rdi = t197;

    // 0x1809ef9e8: mov r10, qword ptr [rbp - 0x58]
    r10 = v4855;

    // 0x1809ef9ec: imul rdx, r10
    rdx = v6541;

    // 0x1809ef9f0: sub r12, rdx
    r12 = t198;

    // 0x1809ef9f3: mov r8, qword ptr [rbp - 0x80]
    r8 = v4456;

    // 0x1809ef9fb: sub rdi, rdx
    rdi = t199;

    // 0x1809ef9fe: sub rdi, r12
    rdi = v6585;

    // 0x1809efa0b: add rsi, rdi
    rsi = t200;

    // 0x1809efa0e: add rcx, rax
    rcx = t201;

    // 0x1809efa11: add rcx, rdx
    rcx = t202;

    // 0x1809efa14: add rcx, r12
    rcx = v6619;

    // 0x1809efa17: mov rdi, r15
    rdi = v6373;

    // 0x1809efa1a: imul rsi, r15
    rsi = v6603;

    // 0x1809efa1e: add rcx, rsi
    rcx = t203;

    // 0x1809efa21: mov r14, qword ptr [rbp - 0x20]
    r14 = v2673;

    // 0x1809efa36: xor rax, r9
    rax = t204;

    // 0x1809efa39: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5209;

    // 0x1809efa40: sub rcx, rax
    rcx = t205;

    // 0x1809efa4d: add rdx, rcx
    rdx = t206;

    // 0x1809efa50: mov rcx, r10
    rcx = v6565;

    // 0x1809efa53: mov r13, r10
    r13 = v6565;

    // 0x1809efa5a: mov rsi, rcx
    rsi = v6695;

    // 0x1809efa5d: mov r12, qword ptr [rbp - 0x60]
    r12 = v4782;

    // 0x1809efa61: or rsi, r12
    rsi = v6702;

    // 0x1809efa64: or rsi, qword ptr [rbp - 0x10]
    rsi = v6706;

    // 0x1809efa68: or rsi, qword ptr [rbp - 0x50]
    rsi = t207;

    // 0x1809efa6c: imul rsi, rdx
    rsi = t208;

    // 0x1809efa7a: add rdx, rax
    rdx = t209;

    // 0x1809efa7d: add rdx, rsi
    rdx = t210;

    // 0x1809efa87: mov rax, qword ptr [rbp - 0x78]
    rax = v3278;

    // 0x1809efa8b: add rax, 2
    rax = t211;

    // 0x1809efa99: and rax, rdx
    rax = t212;

    // 0x1809efaa0: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3303;

    // 0x1809efaa7: adc edx, 0
    rdx = t213;

    // 0x1809efaaa: shl rdx, 0x2a
    rdx = t214;

    // 0x1809efaae: or rdx, rax
    rdx = t215;

    // 0x1809efab1: mov rax, rdx
    rax = v6805;

    // 0x1809efabe: imul rdx, rax
    rdx = t216;

    // 0x1809efad0: mov r15, qword ptr [rbp - 0x28]
    r15 = v3802;

    // 0x1809efae2: sub rsi, rax
    rsi = v6836;

    // 0x1809efae5: mov r10, qword ptr [rbp - 0x18]
    r10 = v5577;

    // 0x1809efae9: imul rsi, r10
    rsi = v6838;

    // 0x1809efaed: add rsi, rax
    rsi = v6848;

    // 0x1809efafd: mov rax, r13
    rax = v6693;

    // 0x1809efb00: imul r9, r13
    r9 = v6862;

    // 0x1809efb17: or rdi, r8
    rdi = v6635;

    // 0x1809efb3e: add rdi, rbx
    rdi = v6941;

    // 0x1809efb41: imul rdi, r10
    rdi = v6943;

    // 0x1809efb55: mov r15, qword ptr [rbp - 0x38]
    r15 = v4335;

    // 0x1809efb59: imul r14, r15
    r14 = t217;

    // 0x1809efb5d: sub rbx, r14
    rbx = t218;

    // 0x1809efb6a: add r13, rbx
    r13 = t219;

    // 0x1809efb6d: imul r13, rax
    r13 = v6989;

    // 0x1809efb71: sub rbx, r13
    rbx = t220;

    // 0x1809efb7e: add rax, rbx
    rax = t221;

    // 0x1809efb85: or r8, r12
    r8 = v6704;

    // 0x1809efb88: or r8, rcx
    r8 = v6695;

    // 0x1809efb8b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3278;

    // 0x1809efb8f: sub rdx, rcx
    rdx = t222;

    // 0x1809efb92: imul rdx, r10
    rdx = v7039;

    // 0x1809efb96: add rcx, rdx
    rcx = t223;

    // 0x1809efb99: sub r11, rcx
    r11 = t224;

    // 0x1809efb9c: imul r11, r15
    r11 = t225;

    // 0x1809efba0: add rcx, r11
    rcx = t226;

    // 0x1809efba3: add r11, rdx
    r11 = t227;

    // 0x1809efba6: neg r11
    r11 = t228;

    // 0x1809efba9: imul r11, r8
    r11 = v7087;

    // 0x1809efbad: add r11, rcx
    r11 = t229;

    // 0x1809efbb0: mov r10, qword ptr [rbp - 0x20]
    r10 = v2673;

    // 0x1809efbc5: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t230;

    // 0x1809efbd7: add rdx, rcx
    rdx = t231;

    // 0x1809efbda: imul rdx, qword ptr [rbp - 0x130]
    rdx = t232;

    // 0x1809efbe9: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5141;

    // 0x1809efc0f: mov r12, qword ptr [rbp - 0x98]
    r12 = v4191;

    // 0x1809efc27: add rdx, r8
    rdx = v7183;

    // 0x1809efc2f: mov r11, r15
    r11 = v6973;

    // 0x1809efc32: or r11, qword ptr [rbp - 0x18]
    r11 = t233;

    // 0x1809efc44: add r15, r8
    r15 = v7183;

    // 0x1809efc47: sub r15, rdx
    r15 = v7218;

    // 0x1809efc4a: imul r11, r15
    r11 = t234;

    // 0x1809efc5c: add r15, r8
    r15 = v7183;

    // 0x1809efc5f: sub r15, rdx
    r15 = v7244;

    // 0x1809efc62: sub r15, r11
    r15 = t235;

    // 0x1809efc65: imul r15, qword ptr [rbp - 0x58]
    r15 = v7260;

    // 0x1809efc6a: add r8, r12
    r8 = v7183;

    // 0x1809efc6d: sub r8, rdx
    r8 = v7272;

    // 0x1809efc70: sub r8, r11
    r8 = t236;

    // 0x1809efc73: sub r8, r15
    r8 = t237;

    // 0x1809efc76: imul r8, qword ptr [rbp - 8]
    r8 = v7296;

    // 0x1809efc7b: add rdx, rcx
    rdx = v7166;

    // 0x1809efc7e: add rdx, r11
    rdx = t238;

    // 0x1809efc81: add rdx, r15
    rdx = t239;

    // 0x1809efc8e: add rcx, rdx
    rcx = t240;

    // 0x1809efc91: add rcx, r8
    rcx = t241;

    // 0x1809efca5: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t242;

    // 0x1809efcb7: add rdx, rcx
    rdx = t243;

    // 0x1809efcba: imul rdx, qword ptr [rbp - 0x100]
    rdx = t244;

    // 0x1809efce0: add rcx, qword ptr [rbp - 0x10]
    rcx = v7410;

    // 0x1809efceb: sub rbx, rax
    rbx = v7001;

    // 0x1809efcf8: add rcx, rbx
    rcx = t245;

    // 0x1809efcfb: imul rcx, qword ptr [rbp - 0x70]
    rcx = v7447;

    // 0x1809efd00: sub rbx, rcx
    rbx = t246;

    // 0x1809efd0d: add rdx, rbx
    rdx = t247;

    // 0x1809efd1c: add rdi, r14
    rdi = t248;

    // 0x1809efd1f: add rdi, r13
    rdi = t249;

    // 0x1809efd22: add rdi, rax
    rdi = v7497;

    // 0x1809efd25: add rdi, rcx
    rdi = t250;

    // 0x1809efd28: add rdi, rdx
    rdi = v7513;

    // 0x1809efd35: add rax, rdi
    rax = t251;

    // 0x1809efd38: add rax, qword ptr [rbp - 0x30]
    rax = t252;

    // 0x1809efd3c: mov r12, r10
    r12 = v7107;

    // 0x1809efd46: pop rbp
    rbp = v2057;

    // 0x180397811: mov rsp, r12
    rsp = v7547;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5985;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6091;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6379;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6641;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6741;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7099;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7136;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7151;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7342;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7377;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801975d8: mov r15, rcx
    r15 = v7589;

    // 0x1801975e5: movabs r12, 0xb24ed861324edbb3
    r12 = 0xb24ed861324edbb3;

    // 0x180197603: mov rdx, rcx
    rdx = v7589;

    // 0x180197606: imul rdx, rax
    rdx = t253;

    // 0x18019760a: mov r13, rdx
    r13 = v7791;

    // 0x18019760d: shr r13, 0x20
    r13 = t254;

    // 0x180197611: mov rcx, rdx
    rcx = v7791;

    // 0x180197614: shr rcx, 0x3c
    rcx = t255;

    // 0x180197618: shr r13, cl
    r13 = t256;

    // 0x18019761b: xor r13, rdx
    r13 = t257;

    // 0x18019761e: imul r13, rax
    r13 = t258;

    // 0x180197622: xor r13, r15
    r13 = t259;

    // 0x18019762f: imul rax, r13
    rax = t260;

    // 0x18019763a: neg rax
    rax = t261;

    // 0x18019763d: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019764b: imul rax, r13
    rax = t262;

    // 0x180197656: neg rax
    rax = t263;

    // 0x180197662: imul rdi, r13
    rdi = t264;

    // 0x18019766d: neg rdi
    rdi = t265;

    // 0x180197670: mov rdx, qword ptr [rax + rdi]
    rdx = 0x0;

    // 0x18019767e: imul rax, r13
    rax = t266;

    // 0x18019768c: xor rbx, r15
    rbx = t267;

    // 0x18019768f: xor rbx, rax
    rbx = t268;

    // 0x180197692: imul rsi, r13
    rsi = t269;

    // 0x18019769d: sub rax, rsi
    rax = t270;

    // 0x1801976a0: mov r8, rbx
    r8 = v7916;

    // 0x1801976a3: call rax
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t271;
    *(uint8_t*)0x7fff001fee4e = t272;
    *(uint8_t*)0x7fff001fee4d = t273;
    *(uint8_t*)0x7fff001fee4c = t274;
    *(uint8_t*)0x7fff001fee4b = t275;
    *(uint8_t*)0x7fff001fee4a = t276;
    *(uint8_t*)0x7fff001fee49 = t277;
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
    *(uint8_t*)0x7fff001fee7f = t278;
    *(uint8_t*)0x7fff001fee7e = t279;
    *(uint8_t*)0x7fff001fee7d = t280;
    *(uint8_t*)0x7fff001fee7c = t281;
    *(uint8_t*)0x7fff001fee7b = t282;
    *(uint8_t*)0x7fff001fee7a = t283;
    *(uint8_t*)0x7fff001fee79 = t284;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t285;
    *(uint8_t*)0x7fff001fee26 = t286;
    *(uint8_t*)0x7fff001fee25 = t287;
    *(uint8_t*)0x7fff001fee24 = t288;
    *(uint8_t*)0x7fff001fee23 = t289;
    *(uint8_t*)0x7fff001fee22 = t290;
    *(uint8_t*)0x7fff001fee21 = t291;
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
    *(uint8_t*)0x7fff001feebf = t292;
    *(uint8_t*)0x7fff001feebe = t293;
    *(uint8_t*)0x7fff001feebd = t294;
    *(uint8_t*)0x7fff001feebc = t295;
    *(uint8_t*)0x7fff001feebb = t296;
    *(uint8_t*)0x7fff001feeba = t297;
    *(uint8_t*)0x7fff001feeb9 = t298;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t299;
    *(uint8_t*)0x7fff001feec6 = t300;
    *(uint8_t*)0x7fff001feec5 = t301;
    *(uint8_t*)0x7fff001feec4 = t302;
    *(uint8_t*)0x7fff001feec3 = t303;
    *(uint8_t*)0x7fff001feec2 = t304;
    *(uint8_t*)0x7fff001feec1 = t305;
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
    *(uint8_t*)0x7fff001feee7 = t306;
    *(uint8_t*)0x7fff001feee6 = t307;
    *(uint8_t*)0x7fff001feee5 = t308;
    *(uint8_t*)0x7fff001feee4 = t309;
    *(uint8_t*)0x7fff001feee3 = t310;
    *(uint8_t*)0x7fff001feee2 = t311;
    *(uint8_t*)0x7fff001feee1 = t312;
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
    *(uint8_t*)0x7fff001feeff = t313;
    *(uint8_t*)0x7fff001feefe = t314;
    *(uint8_t*)0x7fff001feefd = t315;
    *(uint8_t*)0x7fff001feefc = t316;
    *(uint8_t*)0x7fff001feefb = t317;
    *(uint8_t*)0x7fff001feefa = t318;
    *(uint8_t*)0x7fff001feef9 = t319;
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
    *(uint8_t*)0x7fff001fef0f = t320;
    *(uint8_t*)0x7fff001fef0e = t321;
    *(uint8_t*)0x7fff001fef0d = t322;
    *(uint8_t*)0x7fff001fef0c = t323;
    *(uint8_t*)0x7fff001fef0b = t324;
    *(uint8_t*)0x7fff001fef0a = t325;
    *(uint8_t*)0x7fff001fef09 = t326;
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
    *(uint8_t*)0x7fff001fef37 = t327;
    *(uint8_t*)0x7fff001fef36 = t328;
    *(uint8_t*)0x7fff001fef35 = t329;
    *(uint8_t*)0x7fff001fef34 = t330;
    *(uint8_t*)0x7fff001fef33 = t331;
    *(uint8_t*)0x7fff001fef32 = t332;
    *(uint8_t*)0x7fff001fef31 = t333;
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
    *(uint8_t*)0x7fff001fef67 = t334;
    *(uint8_t*)0x7fff001fef66 = t335;
    *(uint8_t*)0x7fff001fef65 = t336;
    *(uint8_t*)0x7fff001fef64 = t337;
    *(uint8_t*)0x7fff001fef63 = t338;
    *(uint8_t*)0x7fff001fef62 = t339;
    *(uint8_t*)0x7fff001fef61 = t340;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t341;
    *(uint8_t*)0x7fff001fef7e = t342;
    *(uint8_t*)0x7fff001fef7d = t343;
    *(uint8_t*)0x7fff001fef7c = t344;
    *(uint8_t*)0x7fff001fef7b = t345;
    *(uint8_t*)0x7fff001fef7a = t346;
    *(uint8_t*)0x7fff001fef79 = t347;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t348;
    *(uint8_t*)0x7fff001fefbe = t349;
    *(uint8_t*)0x7fff001fefbd = t350;
    *(uint8_t*)0x7fff001fefbc = t351;
    *(uint8_t*)0x7fff001fefbb = t352;
    *(uint8_t*)0x7fff001fefba = t353;
    *(uint8_t*)0x7fff001fefb9 = t354;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b7fee: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181458bf7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181458c08: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1809eed65: push rbp
    *(uint8_t*)0x7fff001fee37 = t348;
    *(uint8_t*)0x7fff001fee36 = t349;
    *(uint8_t*)0x7fff001fee35 = t350;
    *(uint8_t*)0x7fff001fee34 = t351;
    *(uint8_t*)0x7fff001fee33 = t352;
    *(uint8_t*)0x7fff001fee32 = t353;
    *(uint8_t*)0x7fff001fee31 = t354;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1809eed78: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x1809eeda0: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x1b8ebaa01c3f742f;

    // 0x1809eeda6: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2833;

    // 0x1809eedb6: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x1b8ebaa01c3f7430;

    // 0x1809eedc0: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2865;

    // 0x1809eedd6: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2882;

    // 0x1809eedf4: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2931;

    // 0x1809eee04: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0xe5;
    *(uint8_t*)0x7fff001fedce = 0x7d;
    *(uint8_t*)0x7fff001fedcd = 0x9c;
    *(uint8_t*)0x7fff001fedcc = 0x46;
    *(uint8_t*)0x7fff001fedcb = 0x12;
    *(uint8_t*)0x7fff001fedca = 0x50;
    *(uint8_t*)0x7fff001fedc9 = 0x2a;
    *(uint64_t*)0x7fff001fedc8 = v2863;

    // 0x1809eee08: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x6bd4930a58de2ac;

    // 0x1809eee0e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2978;

    // 0x1809eee1e: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x37cfb949d49e16a;

    // 0x1809eee24: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3008;

    // 0x1809eeed8: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0xa5;
    *(uint8_t*)0x7fff001fed3e = 0x52;
    *(uint8_t*)0x7fff001fed3d = 0x4b;
    *(uint8_t*)0x7fff001fed3c = 0x17;
    *(uint8_t*)0x7fff001fed3b = 0x4c;
    *(uint8_t*)0x7fff001fed3a = 0x98;
    *(uint8_t*)0x7fff001fed39 = 0xbb;
    *(uint64_t*)0x7fff001fed38 = v3108;

    // 0x1809eef0b: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t355;
    *(uint8_t*)0x7fff001fedbe = t356;
    *(uint8_t*)0x7fff001fedbd = t357;
    *(uint8_t*)0x7fff001fedbc = t358;
    *(uint8_t*)0x7fff001fedbb = t359;
    *(uint8_t*)0x7fff001fedba = t360;
    *(uint8_t*)0x7fff001fedb9 = t361;
    *(uint64_t*)0x7fff001fedb8 = v3278;

    // 0x1809eef1c: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = t362;
    *(uint8_t*)0x7fff001fecfe = t363;
    *(uint8_t*)0x7fff001fecfd = t364;
    *(uint8_t*)0x7fff001fecfc = t365;
    *(uint8_t*)0x7fff001fecfb = t366;
    *(uint8_t*)0x7fff001fecfa = t367;
    *(uint8_t*)0x7fff001fecf9 = t368;
    *(uint64_t*)0x7fff001fecf8 = v3303;

    // 0x1809eef2d: cmp rdx, rcx
    *(bytes<0>*)<sym> = t369;

    // 0x1809eef30: adc r14d, 0
    *(bytes<0>*)<sym> = t370;

    // 0x1809eef34: cmp rcx, 1
    *(bytes<0>*)<sym> = t371;

    // 0x1809eef38: adc r14d, -1
    *(bytes<0>*)<sym> = t372;

    // 0x1809eef3c: sub r14d, edi
    *(bytes<0>*)<sym> = t373;

    // 0x1809eefdd: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t374;
    *(uint8_t*)0x7fff001fed46 = t375;
    *(uint8_t*)0x7fff001fed45 = t376;
    *(uint8_t*)0x7fff001fed44 = t377;
    *(uint8_t*)0x7fff001fed43 = t378;
    *(uint8_t*)0x7fff001fed42 = t379;
    *(uint8_t*)0x7fff001fed41 = t380;
    *(uint64_t*)0x7fff001fed40 = v3481;

    // 0x1809ef039: mov dword ptr [rbp - 0x50], edi
    *(uint32_t*)0x7fff001fede0 = t381;

    // 0x1809ef04e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xdf0407d244d7d1d5;

    // 0x1809ef055: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3713;

    // 0x1809ef074: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3744;

    // 0x1809ef08f: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3773;

    // 0x1809ef0a0: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3802;

    // 0x1809ef10c: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = t382;
    *(uint8_t*)0x7fff001fed06 = t383;
    *(uint8_t*)0x7fff001fed05 = t384;
    *(uint8_t*)0x7fff001fed04 = t385;
    *(uint8_t*)0x7fff001fed03 = t386;
    *(uint8_t*)0x7fff001fed02 = t387;
    *(uint8_t*)0x7fff001fed01 = t388;
    *(uint64_t*)0x7fff001fed00 = v3257;

    // 0x1809ef13b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t389;
    *(uint8_t*)0x7fff001fed56 = t390;
    *(uint8_t*)0x7fff001fed55 = t391;
    *(uint8_t*)0x7fff001fed54 = t392;
    *(uint8_t*)0x7fff001fed53 = t393;
    *(uint8_t*)0x7fff001fed52 = t394;
    *(uint8_t*)0x7fff001fed51 = t395;
    *(uint64_t*)0x7fff001fed50 = v3982;

    // 0x1809ef15c: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t396;
    *(uint8_t*)0x7fff001fed4e = t397;
    *(uint8_t*)0x7fff001fed4d = t398;
    *(uint8_t*)0x7fff001fed4c = t399;
    *(uint8_t*)0x7fff001fed4b = t400;
    *(uint8_t*)0x7fff001fed4a = t401;
    *(uint8_t*)0x7fff001fed49 = t402;
    *(uint64_t*)0x7fff001fed48 = v4022;

    // 0x1809ef19c: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t403;
    *(uint8_t*)0x7fff001fed5e = t404;
    *(uint8_t*)0x7fff001fed5d = t405;
    *(uint8_t*)0x7fff001fed5c = t406;
    *(uint8_t*)0x7fff001fed5b = t407;
    *(uint8_t*)0x7fff001fed5a = t408;
    *(uint8_t*)0x7fff001fed59 = t409;
    *(uint64_t*)0x7fff001fed58 = v4100;

    // 0x1809ef258: movzx eax, al
    *(bytes<0>*)<sym> = t410;
    *(bytes<0>*)<sym> = t411;

    // 0x1809ef25b: and eax, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t412;

    // 0x1809ef25e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t413;
    *(uint8_t*)0x7fff001fedfe = t414;
    *(uint8_t*)0x7fff001fedfd = t415;
    *(uint8_t*)0x7fff001fedfc = t416;
    *(uint8_t*)0x7fff001fedfb = t417;
    *(uint8_t*)0x7fff001fedfa = t418;
    *(uint8_t*)0x7fff001fedf9 = t419;
    *(uint64_t*)0x7fff001fedf8 = v4335;

    // 0x1809ef2b2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xbbe72cc76d644d53;

    // 0x1809ef2c3: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4456;

    // 0x1809ef2f6: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xee;
    *(uint64_t*)0x7fff001fee10 = v2673;

    // 0x1809ef33d: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4191;

    // 0x1809ef3c1: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x37fb3320dc900d29;

    // 0x1809ef3d2: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4782;

    // 0x1809ef3ec: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4817;

    // 0x1809ef3f3: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4835;

    // 0x1809ef3fe: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4855;

    // 0x1809ef420: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t420;
    *(uint8_t*)0x7fff001fed8e = t421;
    *(uint8_t*)0x7fff001fed8d = t422;
    *(uint8_t*)0x7fff001fed8c = t423;
    *(uint8_t*)0x7fff001fed8b = t424;
    *(uint8_t*)0x7fff001fed8a = t425;
    *(uint8_t*)0x7fff001fed89 = t426;
    *(uint64_t*)0x7fff001fed88 = v4889;

    // 0x1809ef495: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t427;
    *(uint8_t*)0x7fff001fedae = t428;
    *(uint8_t*)0x7fff001fedad = t429;
    *(uint8_t*)0x7fff001fedac = t430;
    *(uint8_t*)0x7fff001fedab = t431;
    *(uint8_t*)0x7fff001fedaa = t432;
    *(uint8_t*)0x7fff001feda9 = t433;
    *(uint64_t*)0x7fff001feda8 = v5029;

    // 0x1809ef4c0: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t434;
    *(uint8_t*)0x7fff001fed7e = t435;
    *(uint8_t*)0x7fff001fed7d = t436;
    *(uint8_t*)0x7fff001fed7c = t437;
    *(uint8_t*)0x7fff001fed7b = t438;
    *(uint8_t*)0x7fff001fed7a = t439;
    *(uint8_t*)0x7fff001fed79 = t440;
    *(uint64_t*)0x7fff001fed78 = v5067;

    // 0x1809ef4d4: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t441;
    *(uint8_t*)0x7fff001fed6e = t442;
    *(uint8_t*)0x7fff001fed6d = t443;
    *(uint8_t*)0x7fff001fed6c = t444;
    *(uint8_t*)0x7fff001fed6b = t445;
    *(uint8_t*)0x7fff001fed6a = t446;
    *(uint8_t*)0x7fff001fed69 = t447;
    *(uint64_t*)0x7fff001fed68 = v5084;

    // 0x1809ef4ef: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t448;
    *(uint8_t*)0x7fff001fed76 = t449;
    *(uint8_t*)0x7fff001fed75 = t450;
    *(uint8_t*)0x7fff001fed74 = t451;
    *(uint8_t*)0x7fff001fed73 = t452;
    *(uint8_t*)0x7fff001fed72 = t453;
    *(uint8_t*)0x7fff001fed71 = t454;
    *(uint64_t*)0x7fff001fed70 = v5114;

    // 0x1809ef505: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t455;
    *(uint8_t*)0x7fff001fed2e = t456;
    *(uint8_t*)0x7fff001fed2d = t457;
    *(uint8_t*)0x7fff001fed2c = t458;
    *(uint8_t*)0x7fff001fed2b = t459;
    *(uint8_t*)0x7fff001fed2a = t460;
    *(uint8_t*)0x7fff001fed29 = t461;
    *(uint64_t*)0x7fff001fed28 = v5141;

    // 0x1809ef51f: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v5162;

    // 0x1809ef529: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xc3;
    *(uint8_t*)0x7fff001fed96 = 0x53;
    *(uint8_t*)0x7fff001fed95 = 0xdf;
    *(uint8_t*)0x7fff001fed94 = 0xa3;
    *(uint8_t*)0x7fff001fed93 = 0xa9;
    *(uint8_t*)0x7fff001fed92 = 0xa6;
    *(uint8_t*)0x7fff001fed91 = 0x4f;
    *(uint64_t*)0x7fff001fed90 = v5181;

    // 0x1809ef534: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t462;
    *(uint8_t*)0x7fff001fed66 = t463;
    *(uint8_t*)0x7fff001fed65 = t464;
    *(uint8_t*)0x7fff001fed64 = t465;
    *(uint8_t*)0x7fff001fed63 = t466;
    *(uint8_t*)0x7fff001fed62 = t467;
    *(uint8_t*)0x7fff001fed61 = t468;
    *(uint64_t*)0x7fff001fed60 = v5194;

    // 0x1809ef549: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t469;
    *(uint8_t*)0x7fff001feda6 = t470;
    *(uint8_t*)0x7fff001feda5 = t471;
    *(uint8_t*)0x7fff001feda4 = t472;
    *(uint8_t*)0x7fff001feda3 = t473;
    *(uint8_t*)0x7fff001feda2 = t474;
    *(uint8_t*)0x7fff001feda1 = t475;
    *(uint64_t*)0x7fff001feda0 = v5209;

    // 0x1809ef565: mov qword ptr [rax + rcx], r8
    *(uint8_t*)0x7fff001fecf7 = t476;
    *(uint8_t*)0x7fff001fecf6 = t477;
    *(uint8_t*)0x7fff001fecf5 = t478;
    *(uint8_t*)0x7fff001fecf4 = t479;
    *(uint8_t*)0x7fff001fecf3 = t480;
    *(uint8_t*)0x7fff001fecf2 = t481;
    *(uint8_t*)0x7fff001fecf1 = t482;
    *(uint64_t*)0x7fff001fecf0 = v5222;

    // 0x1809ef5eb: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t476;
    *(uint8_t*)0x7fff001fed36 = t477;
    *(uint8_t*)0x7fff001fed35 = t478;
    *(uint8_t*)0x7fff001fed34 = t479;
    *(uint8_t*)0x7fff001fed33 = t480;
    *(uint8_t*)0x7fff001fed32 = t481;
    *(uint8_t*)0x7fff001fed31 = t482;
    *(uint64_t*)0x7fff001fed30 = v5222;

    // 0x1809ef63f: mov qword ptr [rcx + rsi], rdx
    *(uint8_t*)0x7fff001fecf7 = t483;
    *(uint8_t*)0x7fff001fecf6 = t484;
    *(uint8_t*)0x7fff001fecf5 = t485;
    *(uint8_t*)0x7fff001fecf4 = t486;
    *(uint8_t*)0x7fff001fecf3 = t487;
    *(uint8_t*)0x7fff001fecf2 = t488;
    *(uint8_t*)0x7fff001fecf1 = t489;
    *(uint64_t*)0x7fff001fecf0 = v5415;

    // 0x1809ef651: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x49;
    *(uint8_t*)0x7fff001fedee = 0x79;
    *(uint8_t*)0x7fff001feded = 0x3f;
    *(uint8_t*)0x7fff001fedec = 0x57;
    *(uint8_t*)0x7fff001fedeb = 0xa2;
    *(uint8_t*)0x7fff001fedea = 0x4b;
    *(uint8_t*)0x7fff001fede9 = 0x93;
    *(uint64_t*)0x7fff001fede8 = v5489;

    // 0x1809ef69a: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5577;

    // 0x1809ef7b5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t490;
    *(uint8_t*)0x7fff001fee06 = t491;
    *(uint8_t*)0x7fff001fee05 = t492;
    *(uint8_t*)0x7fff001fee04 = t493;
    *(uint8_t*)0x7fff001fee03 = t494;
    *(uint8_t*)0x7fff001fee02 = t495;
    *(uint8_t*)0x7fff001fee01 = t496;
    *(uint64_t*)0x7fff001fee00 = v5913;

    // 0x1809ef7d8: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t497;
    *(uint8_t*)0x7fff001fedf6 = t498;
    *(uint8_t*)0x7fff001fedf5 = t499;
    *(uint8_t*)0x7fff001fedf4 = t500;
    *(uint8_t*)0x7fff001fedf3 = t501;
    *(uint8_t*)0x7fff001fedf2 = t502;
    *(uint8_t*)0x7fff001fedf1 = t503;
    *(uint64_t*)0x7fff001fedf0 = v5947;

    // 0x1809ef7e7: mov qword ptr [rdi], rcx
    *(uint8_t*)0x7fff001fee47 = t504;
    *(uint8_t*)0x7fff001fee46 = t505;
    *(uint8_t*)0x7fff001fee45 = t506;
    *(uint8_t*)0x7fff001fee44 = t507;
    *(uint8_t*)0x7fff001fee43 = t508;
    *(uint8_t*)0x7fff001fee42 = t509;
    *(uint8_t*)0x7fff001fee41 = t510;
    *(uint64_t*)0x7fff001fee40 = v5921;

    // 0x1809ef7f1: mov qword ptr [rdi + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t511;
    *(uint8_t*)0x7fff001fee4e = t512;
    *(uint8_t*)0x7fff001fee4d = t513;
    *(uint8_t*)0x7fff001fee4c = t514;
    *(uint8_t*)0x7fff001fee4b = t515;
    *(uint8_t*)0x7fff001fee4a = t516;
    *(uint8_t*)0x7fff001fee49 = t517;
    *(uint64_t*)0x7fff001fee48 = v5985;

    // 0x1809ef7fd: and ecx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t518;

    // 0x1809ef800: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t519;
    *(uint8_t*)0x7fff001fede6 = t520;
    *(uint8_t*)0x7fff001fede5 = t521;
    *(uint8_t*)0x7fff001fede4 = t522;
    *(uint8_t*)0x7fff001fede3 = t523;
    *(uint8_t*)0x7fff001fede2 = t524;
    *(uint8_t*)0x7fff001fede1 = t525;
    *(uint64_t*)0x7fff001fede0 = v6003;

    // 0x1809ef833: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v6069;

    // 0x1809ef83e: mov qword ptr [rdi + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t526;
    *(uint8_t*)0x7fff001fee7e = t527;
    *(uint8_t*)0x7fff001fee7d = t528;
    *(uint8_t*)0x7fff001fee7c = t529;
    *(uint8_t*)0x7fff001fee7b = t530;
    *(uint8_t*)0x7fff001fee7a = t531;
    *(uint8_t*)0x7fff001fee79 = t532;
    *(uint64_t*)0x7fff001fee78 = v6091;

    // 0x1809ef8b5: cmp rdi, rax
    *(bytes<0>*)<sym> = t533;

    // 0x1809ef8b8: adc r11d, r10d
    *(bytes<0>*)<sym> = t534;

    // 0x1809ef937: mov qword ptr [rax + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t535;
    *(uint8_t*)0x7fff001feebe = t536;
    *(uint8_t*)0x7fff001feebd = t537;
    *(uint8_t*)0x7fff001feebc = t538;
    *(uint8_t*)0x7fff001feebb = t539;
    *(uint8_t*)0x7fff001feeba = t540;
    *(uint8_t*)0x7fff001feeb9 = t541;
    *(uint64_t*)0x7fff001feeb8 = v6379;

    // 0x1809efa25: mov qword ptr [r14 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t542;
    *(uint8_t*)0x7fff001feec6 = t543;
    *(uint8_t*)0x7fff001feec5 = t544;
    *(uint8_t*)0x7fff001feec4 = t545;
    *(uint8_t*)0x7fff001feec3 = t546;
    *(uint8_t*)0x7fff001feec2 = t547;
    *(uint8_t*)0x7fff001feec1 = t548;
    *(uint64_t*)0x7fff001feec0 = v6641;

    // 0x1809efa80: mov qword ptr [r14 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t549;
    *(uint8_t*)0x7fff001feee6 = t550;
    *(uint8_t*)0x7fff001feee5 = t551;
    *(uint8_t*)0x7fff001feee4 = t552;
    *(uint8_t*)0x7fff001feee3 = t553;
    *(uint8_t*)0x7fff001feee2 = t554;
    *(uint8_t*)0x7fff001feee1 = t555;
    *(uint64_t*)0x7fff001feee0 = v6741;

    // 0x1809efa9c: cmp rax, qword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t556;

    // 0x1809efaa7: adc edx, 0
    *(bytes<0>*)<sym> = t557;

    // 0x1809efb1a: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6902;

    // 0x1809efb22: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6920;

    // 0x1809efbb4: mov qword ptr [r10 + 0xb8], r11
    *(uint8_t*)0x7fff001feeff = t558;
    *(uint8_t*)0x7fff001feefe = t559;
    *(uint8_t*)0x7fff001feefd = t560;
    *(uint8_t*)0x7fff001feefc = t561;
    *(uint8_t*)0x7fff001feefb = t562;
    *(uint8_t*)0x7fff001feefa = t563;
    *(uint8_t*)0x7fff001feef9 = t564;
    *(uint64_t*)0x7fff001feef8 = v7099;

    // 0x1809efbe2: mov qword ptr [r10 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t565;
    *(uint8_t*)0x7fff001fef36 = t566;
    *(uint8_t*)0x7fff001fef35 = t567;
    *(uint8_t*)0x7fff001fef34 = t568;
    *(uint8_t*)0x7fff001fef33 = t569;
    *(uint8_t*)0x7fff001fef32 = t570;
    *(uint8_t*)0x7fff001fef31 = t571;
    *(uint64_t*)0x7fff001fef30 = v7136;

    // 0x1809efbf0: mov qword ptr [r10 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t572;
    *(uint8_t*)0x7fff001fef3e = t573;
    *(uint8_t*)0x7fff001fef3d = t574;
    *(uint8_t*)0x7fff001fef3c = t575;
    *(uint8_t*)0x7fff001fef3b = t576;
    *(uint8_t*)0x7fff001fef3a = t577;
    *(uint8_t*)0x7fff001fef39 = t578;
    *(uint64_t*)0x7fff001fef38 = v7151;

    // 0x1809efc94: mov qword ptr [r10 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t579;
    *(uint8_t*)0x7fff001fefb6 = t580;
    *(uint8_t*)0x7fff001fefb5 = t581;
    *(uint8_t*)0x7fff001fefb4 = t582;
    *(uint8_t*)0x7fff001fefb3 = t583;
    *(uint8_t*)0x7fff001fefb2 = t584;
    *(uint8_t*)0x7fff001fefb1 = t585;
    *(uint64_t*)0x7fff001fefb0 = v7342;

    // 0x1809efcc2: mov qword ptr [r10 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t586;
    *(uint8_t*)0x7fff001fefbe = t587;
    *(uint8_t*)0x7fff001fefbd = t588;
    *(uint8_t*)0x7fff001fefbc = t589;
    *(uint8_t*)0x7fff001fefbb = t590;
    *(uint8_t*)0x7fff001fefba = t591;
    *(uint8_t*)0x7fff001fefb9 = t592;
    *(uint64_t*)0x7fff001fefb8 = v7377;

    // 0x1809efce4: mov qword ptr [r10 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7418;

    // 0x180397814: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x78;
    *(uint64_t*)0x7fff001fee38 = 0x180397819;

    // 0x180397821: call 0x1801975be
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x78;
    *(uint64_t*)0x7fff001feff8 = 0x180397826;

    // 0x1801975be: push r15
    *(uint8_t*)0x7fff001feff7 = t593;
    *(uint8_t*)0x7fff001feff6 = t594;
    *(uint8_t*)0x7fff001feff5 = t595;
    *(uint8_t*)0x7fff001feff4 = t596;
    *(uint8_t*)0x7fff001feff3 = t597;
    *(uint8_t*)0x7fff001feff2 = t598;
    *(uint8_t*)0x7fff001feff1 = t599;
    *(uint64_t*)0x7fff001feff0 = v7597;

    // 0x1801975c0: push r14
    *(uint8_t*)0x7fff001fefef = t600;
    *(uint8_t*)0x7fff001fefee = t601;
    *(uint8_t*)0x7fff001fefed = t602;
    *(uint8_t*)0x7fff001fefec = t603;
    *(uint8_t*)0x7fff001fefeb = t604;
    *(uint8_t*)0x7fff001fefea = t605;
    *(uint8_t*)0x7fff001fefe9 = t606;
    *(uint64_t*)0x7fff001fefe8 = v7601;

    // 0x1801975c2: push r13
    *(uint8_t*)0x7fff001fefe7 = t607;
    *(uint8_t*)0x7fff001fefe6 = t608;
    *(uint8_t*)0x7fff001fefe5 = t609;
    *(uint8_t*)0x7fff001fefe4 = t610;
    *(uint8_t*)0x7fff001fefe3 = t611;
    *(uint8_t*)0x7fff001fefe2 = t612;
    *(uint8_t*)0x7fff001fefe1 = t613;
    *(uint64_t*)0x7fff001fefe0 = v7621;

    // 0x1801975c4: push r12
    *(uint8_t*)0x7fff001fefdf = t614;
    *(uint8_t*)0x7fff001fefde = t615;
    *(uint8_t*)0x7fff001fefdd = t616;
    *(uint8_t*)0x7fff001fefdc = t617;
    *(uint8_t*)0x7fff001fefdb = t618;
    *(uint8_t*)0x7fff001fefda = t619;
    *(uint8_t*)0x7fff001fefd9 = t620;
    *(uint64_t*)0x7fff001fefd8 = v7611;

    // 0x1801975c6: push rsi
    *(uint8_t*)0x7fff001fefd7 = t621;
    *(uint8_t*)0x7fff001fefd6 = t622;
    *(uint8_t*)0x7fff001fefd5 = t623;
    *(uint8_t*)0x7fff001fefd4 = t624;
    *(uint8_t*)0x7fff001fefd3 = t625;
    *(uint8_t*)0x7fff001fefd2 = t626;
    *(uint8_t*)0x7fff001fefd1 = t627;
    *(uint64_t*)0x7fff001fefd0 = v7617;

    // 0x1801975c7: push rdi
    *(uint8_t*)0x7fff001fefcf = t628;
    *(uint8_t*)0x7fff001fefce = t629;
    *(uint8_t*)0x7fff001fefcd = t630;
    *(uint8_t*)0x7fff001fefcc = t631;
    *(uint8_t*)0x7fff001fefcb = t632;
    *(uint8_t*)0x7fff001fefca = t633;
    *(uint8_t*)0x7fff001fefc9 = t634;
    *(uint64_t*)0x7fff001fefc8 = v7575;

    // 0x1801975c8: push rbp
    *(uint8_t*)0x7fff001fefc7 = t635;
    *(uint8_t*)0x7fff001fefc6 = t636;
    *(uint8_t*)0x7fff001fefc5 = t637;
    *(uint8_t*)0x7fff001fefc4 = t638;
    *(uint8_t*)0x7fff001fefc3 = t639;
    *(uint8_t*)0x7fff001fefc2 = t640;
    *(uint8_t*)0x7fff001fefc1 = t641;
    *(uint64_t*)0x7fff001fefc0 = v7631;

    // 0x1801975c9: push rbx
    *(uint8_t*)0x7fff001fefbf = t642;
    *(uint8_t*)0x7fff001fefbe = t643;
    *(uint8_t*)0x7fff001fefbd = t644;
    *(uint8_t*)0x7fff001fefbc = t645;
    *(uint8_t*)0x7fff001fefbb = t646;
    *(uint8_t*)0x7fff001fefba = t647;
    *(uint8_t*)0x7fff001fefb9 = t648;
    *(uint64_t*)0x7fff001fefb8 = v7609;

    // 0x1801975ce: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fefb7 = t649;
    *(uint8_t*)0x7fff001fefb6 = t650;
    *(uint8_t*)0x7fff001fefb5 = t651;
    *(uint8_t*)0x7fff001fefb4 = t652;
    *(uint8_t*)0x7fff001fefb3 = t653;
    *(uint8_t*)0x7fff001fefb2 = t654;
    *(uint8_t*)0x7fff001fefb1 = t655;
    *(uint64_t*)0x7fff001fefb0 = v7581;

    // 0x1801975d3: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fefaf = t656;
    *(uint8_t*)0x7fff001fefae = t657;
    *(uint8_t*)0x7fff001fefad = t658;
    *(uint8_t*)0x7fff001fefac = t659;
    *(uint8_t*)0x7fff001fefab = t660;
    *(uint8_t*)0x7fff001fefaa = t661;
    *(uint8_t*)0x7fff001fefa9 = t662;
    *(uint64_t*)0x7fff001fefa8 = v7591;

    // 0x18019765d: mov qword ptr [rsp + 0x30], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7872;

    // 0x1801976a3: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x19;
    *(uint8_t*)0x7fff001fef69 = 0x76;
    *(uint64_t*)0x7fff001fef68 = 0x1801976a5;

    // 0xad29a0078858665e: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t663;
    *(uint8_t*)0xad29a0078858665e = t663;

    // 0xad29a00788586660: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t664;
    *(uint8_t*)0xad29a0078858665e = t664;

    // 0xad29a00788586662: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t665;
    *(uint8_t*)0xad29a0078858665e = t665;

    // 0xad29a00788586664: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t666;
    *(uint8_t*)0xad29a0078858665e = t666;

    // 0xad29a00788586666: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t667;
    *(uint8_t*)0xad29a0078858665e = t667;

    // 0xad29a00788586668: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t668;
    *(uint8_t*)0xad29a0078858665e = t668;

    // 0xad29a0078858666a: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t669;
    *(uint8_t*)0xad29a0078858665e = t669;

    // 0xad29a0078858666c: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t670;
    *(uint8_t*)0xad29a0078858665e = t670;

    // 0xad29a0078858666e: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t671;
    *(uint8_t*)0xad29a0078858665e = t671;

    // 0xad29a00788586670: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t672;
    *(uint8_t*)0xad29a0078858665e = t672;

    // 0xad29a00788586672: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t673;
    *(uint8_t*)0xad29a0078858665e = t673;

    // 0xad29a00788586674: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t674;
    *(uint8_t*)0xad29a0078858665e = t674;

    // 0xad29a00788586676: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t675;
    *(uint8_t*)0xad29a0078858665e = t675;

    // 0xad29a00788586678: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t676;
    *(uint8_t*)0xad29a0078858665e = t676;

    // 0xad29a0078858667a: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t677;
    *(uint8_t*)0xad29a0078858665e = t677;

    // 0xad29a0078858667c: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t678;
    *(uint8_t*)0xad29a0078858665e = t678;

    // 0xad29a0078858667e: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t679;
    *(uint8_t*)0xad29a0078858665e = t679;

    // 0xad29a00788586680: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t680;
    *(uint8_t*)0xad29a0078858665e = t680;

    // 0xad29a00788586682: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t681;
    *(uint8_t*)0xad29a0078858665e = t681;

    // 0xad29a00788586684: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t682;
    *(uint8_t*)0xad29a0078858665e = t682;

    // 0xad29a00788586686: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t683;
    *(uint8_t*)0xad29a0078858665e = t683;

    // 0xad29a00788586688: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t684;
    *(uint8_t*)0xad29a0078858665e = t684;

    // 0xad29a0078858668a: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t685;
    *(uint8_t*)0xad29a0078858665e = t685;

    // 0xad29a0078858668c: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t686;
    *(uint8_t*)0xad29a0078858665e = t686;

    // 0xad29a0078858668e: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t687;
    *(uint8_t*)0xad29a0078858665e = t687;

    // 0xad29a00788586690: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t688;
    *(uint8_t*)0xad29a0078858665e = t688;

    // 0xad29a00788586692: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t689;
    *(uint8_t*)0xad29a0078858665e = t689;

    // 0xad29a00788586694: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t690;
    *(uint8_t*)0xad29a0078858665e = t690;

    // 0xad29a00788586696: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t691;
    *(uint8_t*)0xad29a0078858665e = t691;

    // 0xad29a00788586698: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t692;
    *(uint8_t*)0xad29a0078858665e = t692;

    // 0xad29a0078858669a: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t693;
    *(uint8_t*)0xad29a0078858665e = t693;

    // 0xad29a0078858669c: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t694;
    *(uint8_t*)0xad29a0078858665e = t694;

    // 0xad29a0078858669e: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t695;
    *(uint8_t*)0xad29a0078858665e = t695;

    // 0xad29a007885866a0: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t696;
    *(uint8_t*)0xad29a0078858665e = t696;

    // 0xad29a007885866a2: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t697;
    *(uint8_t*)0xad29a0078858665e = t697;

    // 0xad29a007885866a4: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t698;
    *(uint8_t*)0xad29a0078858665e = t698;

    // 0xad29a007885866a6: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t699;
    *(uint8_t*)0xad29a0078858665e = t699;

    // 0xad29a007885866a8: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t700;
    *(uint8_t*)0xad29a0078858665e = t700;

    // 0xad29a007885866aa: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t701;
    *(uint8_t*)0xad29a0078858665e = t701;

    // 0xad29a007885866ac: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t702;
    *(uint8_t*)0xad29a0078858665e = t702;

    // 0xad29a007885866ae: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t703;
    *(uint8_t*)0xad29a0078858665e = t703;

    // 0xad29a007885866b0: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t704;
    *(uint8_t*)0xad29a0078858665e = t704;

    // 0xad29a007885866b2: add byte ptr [rax], al
    *(uint8_t*)0xad29a0078858665e = t705;
    *(uint8_t*)0xad29a0078858665e = t705;
```
