# Devirtualized pseudocode — chain driver_140454b80

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140454b80` |
| seed | `0xbfc761bb41bd384e` |
| insns_emulated | `3755` |
| expected_insns | `1057` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14025ddbdd60548a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1030 |
| raw mem_writes | 6428 |
| stmts after lifting | 2324 |
| constant-only writes before fold | 1031 |
| constant-only writes after fold  | 1031 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 501 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0xae3881826c1735b8
   rcx = 0xc751d4d7c124298d
   rdx = 0x14025ddbdd604028
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x14025ddbdd60548c
```

## CSE common sub-expressions

```
    t1 = (v2944 * v2794)
    t2 = (v2951 ^ v2972)
    t3 = (v2987 * v2972)
    t4 = (v2998 >> 0x3c)
    t5 = (v3007 >> 0x4)
    t6 = zext<?>(v3018)
    t7 = (v3011 >> (zext<64>(extract<7:0>(v3000)) & 0x3f))
    t8 = zext<?>(v3028)
    t9 = zext<?>(v3036)
   t10 = (v3043 ^ v3041)
   t11 = (v3045 * v3041)
   t12 = (v3056 >> 0x3c)
   t13 = (v3065 >> 0x4)
   t14 = zext<?>(v3083)
   t15 = (v3076 >> (zext<64>(extract<7:0>(v3058)) & 0x3f))
   t16 = zext<?>(v3093)
   t17 = zext<?>(v3101)
   t18 = zext<?>(v3106)
   t19 = zext<?>(v3116)
   t20 = zext<?>(v3126)
   t21 = zext<?>(v3134)
   t22 = zext<?>(v3156)
   t23 = zext<?>(v3161)
   t24 = zext<?>(v3166)
   t25 = zext<?>(v3169)
   t26 = concat(extract<63:8>(v3124), (extract<7:0>(v3106) ^ 0xb6))
   t27 = concat(extract<63:8>(v3124), ((extract<7:0>(v3106) ^ 0xb6) + 0xaa))
   t28 = concat(extract<63:8>(v3124), (((extract<7:0>(v3106) ^ 0xb6) + 0xaa) + 0x84))
   t29 = zext<?>(v3211)
   t30 = zext<?>(v3216)
   t31 = zext<?>(v3224)
   t32 = zext<?>(v3235)
   t33 = zext<?>(v3245)
   t34 = zext<?>(v3253)
   t35 = (v3295 * v3254)
   t36 = (v3434 * v2794)
   t37 = (v3440 & v3423)
   t38 = (v3456 >> 0x24)
   t39 = zext<?>(v3473)
   t40 = (v3474 << 0x24)
   t41 = (v3482 | v3442)
   t42 = (v3498 - v3489)
   t43 = (v3598 & v3423)
   t44 = zext<?>(v3628)
   t45 = (v3629 << 0x24)
   t46 = (v3637 | v3606)
   t47 = zext<?>(v3697)
   t48 = zext<?>(v3705)
   t49 = zext<?>(v3713)
   t50 = (v3721 - v3644)
   t51 = zext<?>(v3742)
   t52 = concat(extract<63:16>(v3743), extract<15:0>(v3742))
   t53 = zext<?>(v3789)
   t54 = zext<?>(v3798)
   t55 = zext<?>(v3806)
   t56 = (v3884 ^ v3880)
   t57 = (v3886 * v3880)
   t58 = (v3897 >> 0x3c)
   t59 = (v3906 >> 0x4)
   t60 = zext<?>(v3919)
   t61 = (v3912 >> (zext<64>(extract<7:0>(v3899)) & 0x3f))
   t62 = (v3922 ^ v3893)
   t63 = (v3929 * v3880)
   t64 = (v3942 ^ v3940)
   t65 = (v3946 * v3940)
   t66 = (v3957 >> 0x3c)
   t67 = (v3966 >> 0x4)
   t68 = zext<?>(v3977)
   t69 = (v3970 >> (zext<64>(extract<7:0>(v3959)) & 0x3f))
   t70 = (v3980 ^ v3953)
   t71 = (v3987 * v3940)
   t72 = (v3994 ^ v3936)
   t73 = concat(0x0, ((v4027 == 0) ? 0x1 : 0x0))
   t74 = concat(0x0, ((v4027 == 1) ? 0x1 : 0x0))
   t75 = (v4048 ^ v4044)
   t76 = (v4050 * v4044)
   t77 = (v4061 >> 0x3c)
   t78 = (v4070 >> 0x4)
   t79 = zext<?>(v4081)
   t80 = (v4074 >> (zext<64>(extract<7:0>(v4063)) & 0x3f))
   t81 = (v4084 ^ v4057)
   t82 = (v4091 * v4044)
   t83 = (v4098 ^ v3936)
   t84 = concat(0x0, ((v4142 == 0) ? 0x1 : 0x0))
   t85 = concat(0x0, ((v4142 == 1) ? 0x1 : 0x0))
   t86 = (v4161 ^ v4159)
   t87 = (v4163 * v4159)
   t88 = (v4174 >> 0x3c)
   t89 = (v4183 >> 0x4)
   t90 = zext<?>(v4194)
   t91 = (v4187 >> (zext<64>(extract<7:0>(v4176)) & 0x3f))
   t92 = zext<?>(v4204)
   t93 = (v4197 ^ v4170)
   t94 = (v4219 * v4159)
   t95 = (v4226 ^ v3936)
   t96 = concat(0x0, ((v4252 == 0) ? 0x1 : 0x0))
   t97 = concat(0x0, ((v4252 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v4280)
   t99 = (v3872 * v4281)
  t100 = (v4296 - v4288)
  t101 = (v4288 + v3821)
  t102 = (v4335 * v3341)
  t103 = (v4464 * v4281)
  t104 = (v4472 + v4480)
  t105 = (v4582 ^ v4578)
  t106 = (v4584 * v4578)
  t107 = (v4595 >> 0x3c)
  t108 = (v4621 >> 0x2e)
  t109 = zext<?>(v4632)
  t110 = (v4625 >> (zext<64>(extract<7:0>(v4597)) & 0x3f))
  t111 = (v4652 ^ v4650)
  t112 = (v4654 * v4650)
  t113 = (v4665 >> 0x3c)
  t114 = (v4674 >> 0x2e)
  t115 = zext<?>(v4685)
  t116 = (v4678 >> (zext<64>(extract<7:0>(v4667)) & 0x3f))
  t117 = (v4635 ^ v4591)
  t118 = (v4695 * v4578)
  t119 = (v4688 ^ v4661)
  t120 = (v4706 * v4650)
  t121 = (v4702 ^ v4713)
  t122 = (v4726 ^ v4724)
  t123 = (v4728 * v4724)
  t124 = (v4739 >> 0x3c)
  t125 = (v4748 >> 0x2e)
  t126 = zext<?>(v4759)
  t127 = (v4752 >> (zext<64>(extract<7:0>(v4741)) & 0x3f))
  t128 = (v4769 + v4717)
  t129 = (v4762 ^ v4735)
  t130 = (v4779 * v4724)
  t131 = (v4786 ^ v4713)
  t132 = (v4799 ^ v4797)
  t133 = (v4801 * v4797)
  t134 = (v4812 >> 0x3c)
  t135 = (v4821 >> 0x2e)
  t136 = zext<?>(v4832)
  t137 = (v4825 >> (zext<64>(extract<7:0>(v4814)) & 0x3f))
  t138 = (v4842 ^ v4790)
  t139 = (v4835 ^ v4808)
  t140 = (v4851 * v4797)
  t141 = (v4858 ^ v4713)
  t142 = (v4869 ^ v4862)
  t143 = (v4871 | v4844)
  t144 = concat(0x0, ((v4912 == 1) ? 0x1 : 0x0))
  t145 = (v4580 ^ v4916)
  t146 = (v4918 * v4916)
  t147 = (v4929 >> 0x3c)
  t148 = (v4938 >> 0x2e)
  t149 = zext<?>(v4949)
  t150 = (v4942 >> (zext<64>(extract<7:0>(v4931)) & 0x3f))
  t151 = (v4952 ^ v4925)
  t152 = (v4985 * v4916)
  t153 = (v4992 ^ v4713)
  t154 = concat(0x0, ((v5018 == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v5022)
  t156 = (v5034 ^ v5030)
  t157 = (v5036 * v5030)
  t158 = (v5047 >> 0x3c)
  t159 = (v5075 >> 0x20)
  t160 = zext<?>(v5086)
  t161 = (v5079 >> (zext<64>(extract<7:0>(v5049)) & 0x3f))
  t162 = (v5023 * v4771)
  t163 = (v5102 ^ v5100)
  t164 = (v5104 * v5100)
  t165 = (v5115 >> 0x3c)
  t166 = (v5124 >> 0x20)
  t167 = zext<?>(v5135)
  t168 = (v5128 >> (zext<64>(extract<7:0>(v5117)) & 0x3f))
  t169 = (v5089 ^ v5043)
  t170 = (v5145 * v5030)
  t171 = (v5138 ^ v5111)
  t172 = (v5156 * v5100)
  t173 = (v5163 ^ v5152)
  t174 = (v5178 ^ v5174)
  t175 = (v5180 * v5174)
  t176 = (v5191 >> 0x3c)
  t177 = (v5200 >> 0x20)
  t178 = zext<?>(v5211)
  t179 = (v5204 >> (zext<64>(extract<7:0>(v5193)) & 0x3f))
  t180 = (v5221 ^ v5167)
  t181 = (v5214 ^ v5187)
  t182 = (v5243 * v5174)
  t183 = (v5250 ^ v5152)
  t184 = (v5261 ^ v5254)
  t185 = (v5303 - v5096)
  t186 = (v5305 + 0xedd5a)
  t187 = (v5338 | v5263)
  t188 = concat(extract<63:8>(v5340), ((v5345 == 1) ? 0x1 : 0x0))
  t189 = (v5351 ^ v5349)
  t190 = (v5355 * v5349)
  t191 = (v5366 >> 0x3c)
  t192 = (v5375 >> 0x20)
  t193 = zext<?>(v5386)
  t194 = (v5379 >> (zext<64>(extract<7:0>(v5368)) & 0x3f))
  t195 = (v5389 ^ v5362)
  t196 = (v5396 * v5349)
  t197 = concat(0x0, (0x1 & ((v5345 == 1) ? 0x1 : 0x0)))
  t198 = (v5403 ^ v5152)
  t199 = (v5423 ^ v5416)
  t200 = concat(0x0, ((v5437 == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v5455)
  t202 = (v5460 ^ v5458)
  t203 = (v5462 * v5458)
  t204 = (v5473 >> 0x3c)
  t205 = (v5482 >> 0x20)
  t206 = zext<?>(v5493)
  t207 = (v5486 >> (zext<64>(extract<7:0>(v5475)) & 0x3f))
  t208 = zext<?>(v5503)
  t209 = (v5496 ^ v5469)
  t210 = (v5524 * v5458)
  t211 = (v5531 ^ v5152)
  t212 = (v5553 + v5096)
  t213 = (v5096 + v5325)
  t214 = (v5582 - v5574)
  t215 = (v5640 + v5584)
  t216 = (v5642 * v5511)
  t217 = (v5574 + v5885)
  t218 = (v5921 - v5913)
  t219 = (v6004 ^ v6002)
  t220 = (v6006 * v6002)
  t221 = (v6017 >> 0x3c)
  t222 = (v6026 >> 0x4)
  t223 = zext<?>(v6039)
  t224 = (v6032 >> (zext<64>(extract<7:0>(v6019)) & 0x3f))
  t225 = (v6042 ^ v6028)
  t226 = (v6076 * v6002)
  t227 = (v6083 ^ v3936)
  t228 = (v6105 - v5913)
  t229 = (v6123 + v6115)
  t230 = (v6137 ^ v6133)
  t231 = (v6139 * v6133)
  t232 = (v6150 >> 0x3c)
  t233 = (v6176 >> 0x18)
  t234 = zext<?>(v6187)
  t235 = (v6180 >> (zext<64>(extract<7:0>(v6152)) & 0x3f))
  t236 = (v6222 - v6214)
  t237 = (v6234 ^ v6232)
  t238 = (v6238 * v6232)
  t239 = (v6249 >> 0x3c)
  t240 = (v6258 >> 0x18)
  t241 = zext<?>(v6269)
  t242 = (v6262 >> (zext<64>(extract<7:0>(v6251)) & 0x3f))
  t243 = (v6190 ^ v6146)
  t244 = (v6279 * v6133)
  t245 = (v6272 ^ v6245)
  t246 = (v6290 * v6232)
  t247 = (v6286 ^ v6297)
  t248 = (v6310 ^ v6308)
  t249 = (v6312 * v6308)
  t250 = (v6323 >> 0x3c)
  t251 = (v6332 >> 0x18)
  t252 = zext<?>(v6343)
  t253 = (v6336 >> (zext<64>(extract<7:0>(v6325)) & 0x3f))
  t254 = (v6353 ^ v6301)
  t255 = (v6346 ^ v6319)
  t256 = (v6362 * v6308)
  t257 = (v6369 ^ v6297)
  t258 = (v6380 ^ v6373)
  t259 = (v6382 | v6355)
  t260 = concat(extract<63:8>(v6373), ((v6422 == 1) ? 0x1 : 0x0))
  t261 = (v6428 ^ v6426)
  t262 = (v6430 * v6426)
  t263 = (v6441 >> 0x3c)
  t264 = (v6450 >> 0x18)
  t265 = zext<?>(v6461)
  t266 = (v6454 >> (zext<64>(extract<7:0>(v6443)) & 0x3f))
  t267 = concat(extract<63:8>(v6373), 0x0)
  t268 = (v6464 ^ v6437)
  t269 = (v6478 * v6426)
  t270 = (v6485 ^ v6297)
  t271 = concat(0x0, ((v6511 == 1) ? 0x1 : 0x0))
  t272 = (v6519 ^ v6517)
  t273 = (v6521 * v6517)
  t274 = (v6532 >> 0x3c)
  t275 = (v6541 >> 0x18)
  t276 = zext<?>(v6552)
  t277 = (v6545 >> (zext<64>(extract<7:0>(v6534)) & 0x3f))
  t278 = (v6555 ^ v6528)
  t279 = (v6571 * v6517)
  t280 = (v6578 ^ v6297)
  t281 = (v6589 - v5913)
  t282 = (v6623 + v6615)
  t283 = (v6633 + v5555)
  t284 = (v6635 + v5885)
  t285 = (v6659 + v6682)
  t286 = (v6715 & v6713)
  t287 = (v6717 + v6717)
  t288 = (v6713 + v6236)
  t289 = (v6732 - v6724)
  t290 = (v6740 & v6750)
  t291 = (v6742 & v6750)
  t292 = (v6766 >> 0x24)
  t293 = (v6236 >> 0x23)
  t294 = zext<?>(v6782)
  t295 = (v6792 >> 0x6)
  t296 = concat(0x0, (((~(v6810) & ~(v6814)) == 1) ? 0x1 : 0x0))
  t297 = zext<?>(v6818)
  t298 = zext<?>(v6834)
  t299 = zext<?>(v6843)
  t300 = zext<?>(v6852)
  t301 = (v6853 << 0x24)
  t302 = (v6861 | v6759)
  t303 = (v6875 | v5263)
  t304 = (v6890 - v6868)
  t305 = concat(extract<63:8>(v6794), 0x0)
  t306 = (v6877 | v5223)
  t307 = concat(extract<63:8>(v6752), ((v6914 == 0) ? 0x1 : 0x0))
  t308 = concat(extract<63:8>(v6752), (((v6914 == 0) ? 0x1 : 0x0) & 0x1e))
  t309 = concat(0x0, (((v6914 == 0) ? 0x1 : 0x0) & 0x1e))
  t310 = zext<?>(v6944)
  t311 = (v6945 * v6892)
  t312 = (v6953 - v6868)
  t313 = (v6960 - v6947)
  t314 = (v6976 + v6968)
  t315 = (v6868 + v6947)
  t316 = (v6994 - v6947)
  t317 = zext<?>(v7090)
  t318 = zext<?>(v7104)
  t319 = zext<?>(v7113)
  t320 = zext<?>(v7141)
  t321 = zext<?>(v7149)
  t322 = zext<?>(v7157)
  t323 = (v7165 * v7158)
  t324 = (v7167 - v7171)
  t325 = (v7187 * v7171)
  t326 = (v7323 | v2895)
  t327 = (v7332 | v4029)
  t328 = (v7334 | v7341)
  t329 = (v7362 * v7355)
  t330 = (v7391 * v7355)
  t331 = (v7403 + v7399)
  t332 = (v7424 * v3254)
  t333 = (v7368 * v3301)
  t334 = (v7430 + v7426)
  t335 = (v7455 - v7453)
  t336 = (v7467 | v7469)
  t337 = (v7471 * v7457)
  t338 = (v7482 - v7478)
  t339 = (v7498 + v7453)
  t340 = (v7453 * v7508)
  t341 = (v7510 - v7498)
  t342 = -(v7534)
  t343 = (v7594 + v5535)
  t344 = (v7602 * v7465)
  t345 = (v7584 - v7610)
  t346 = (v7622 + v7614)
  t347 = (v7636 + v7614)
  t348 = (v7656 + v7654)
  t349 = (v7682 + v7674)
  t350 = (v7614 + v6582)
  t351 = (v7728 + v7720)
  t352 = (v7610 + v7575)
  t353 = (v7766 + v7758)
  t354 = (v7799 + v5555)
  t355 = (v7840 * v7857)
  t356 = (v7834 - v7865)
  t357 = (v7877 + v7869)
  t358 = (v7899 + v7891)
  t359 = (v7913 + v7865)
  t360 = (v7945 + v7937)
  t361 = (v7947 + v6692)
  t362 = (v8105 * v8103)
  t363 = (v8111 >> 0x20)
  t364 = (v8120 >> 0x3c)
  t365 = (v8113 >> (zext<64>(extract<7:0>(v8122)) & 0x3f))
  t366 = (v8129 ^ v8107)
  t367 = (v8136 * v8103)
  t368 = (v8143 ^ v8101)
  t369 = concat(extract<63:8>(v8041), 0x0)
  t370 = (v8158 * v8147)
  t371 = (v8164 ^ v8101)
  t372 = (v8166 ^ v8160)
  t373 = (v8180 * v8147)
  t374 = (v8186 - v8182)
  t375 = extract<63:56>(v2048)
  t376 = extract<55:48>(v2048)
  t377 = extract<47:40>(v2048)
  t378 = extract<39:32>(v2048)
  t379 = extract<31:24>(v2048)
  t380 = extract<23:16>(v2048)
  t381 = extract<15:8>(v2048)
  t382 = extract<63:56>(v2050)
  t383 = extract<55:48>(v2050)
  t384 = extract<47:40>(v2050)
  t385 = extract<39:32>(v2050)
  t386 = extract<31:24>(v2050)
  t387 = extract<23:16>(v2050)
  t388 = extract<15:8>(v2050)
  t389 = extract<63:56>(v2054)
  t390 = extract<55:48>(v2054)
  t391 = extract<47:40>(v2054)
  t392 = extract<39:32>(v2054)
  t393 = extract<31:24>(v2054)
  t394 = extract<23:16>(v2054)
  t395 = extract<15:8>(v2054)
  t396 = extract<63:56>(v2058)
  t397 = extract<55:48>(v2058)
  t398 = extract<47:40>(v2058)
  t399 = extract<39:32>(v2058)
  t400 = extract<31:24>(v2058)
  t401 = extract<23:16>(v2058)
  t402 = extract<15:8>(v2058)
  t403 = extract<63:56>(v2056)
  t404 = extract<55:48>(v2056)
  t405 = extract<47:40>(v2056)
  t406 = extract<39:32>(v2056)
  t407 = extract<31:24>(v2056)
  t408 = extract<23:16>(v2056)
  t409 = extract<15:8>(v2056)
  t410 = extract<63:56>(v2051)
  t411 = extract<55:48>(v2051)
  t412 = extract<47:40>(v2051)
  t413 = extract<39:32>(v2051)
  t414 = extract<31:24>(v2051)
  t415 = extract<23:16>(v2051)
  t416 = extract<15:8>(v2051)
  t417 = extract<63:56>(v2053)
  t418 = extract<55:48>(v2053)
  t419 = extract<47:40>(v2053)
  t420 = extract<39:32>(v2053)
  t421 = extract<31:24>(v2053)
  t422 = extract<23:16>(v2053)
  t423 = extract<15:8>(v2053)
  t424 = extract<63:56>(v2055)
  t425 = extract<55:48>(v2055)
  t426 = extract<47:40>(v2055)
  t427 = extract<39:32>(v2055)
  t428 = extract<31:24>(v2055)
  t429 = extract<23:16>(v2055)
  t430 = extract<15:8>(v2055)
  t431 = extract<63:56>(v2057)
  t432 = extract<55:48>(v2057)
  t433 = extract<47:40>(v2057)
  t434 = extract<39:32>(v2057)
  t435 = extract<31:24>(v2057)
  t436 = extract<23:16>(v2057)
  t437 = extract<15:8>(v2057)
  t438 = extract<63:56>(v2403)
  t439 = extract<55:48>(v2403)
  t440 = extract<47:40>(v2403)
  t441 = extract<39:32>(v2403)
  t442 = extract<31:24>(v2403)
  t443 = extract<23:16>(v2403)
  t444 = extract<15:8>(v2403)
  t445 = extract<63:56>(v2059)
  t446 = extract<55:48>(v2059)
  t447 = extract<47:40>(v2059)
  t448 = extract<39:32>(v2059)
  t449 = extract<31:24>(v2059)
  t450 = extract<23:16>(v2059)
  t451 = extract<15:8>(v2059)
  t452 = extract<63:56>(v2049)
  t453 = extract<55:48>(v2049)
  t454 = extract<47:40>(v2049)
  t455 = extract<39:32>(v2049)
  t456 = extract<31:24>(v2049)
  t457 = extract<23:16>(v2049)
  t458 = extract<15:8>(v2049)
  t459 = extract<63:56>(v2794)
  t460 = extract<55:48>(v2794)
  t461 = extract<47:40>(v2794)
  t462 = extract<39:32>(v2794)
  t463 = extract<31:24>(v2794)
  t464 = extract<23:16>(v2794)
  t465 = extract<15:8>(v2794)
  t466 = extract<63:56>(v2951)
  t467 = extract<55:48>(v2951)
  t468 = extract<47:40>(v2951)
  t469 = extract<39:32>(v2951)
  t470 = extract<31:24>(v2951)
  t471 = extract<23:16>(v2951)
  t472 = extract<15:8>(v2951)
  t473 = extract<31:0>(v3000)
  t474 = (extract<31:0>(v2994) ^ extract<31:0>(v3021))
  t475 = (0x2e4cb94f * v3028)
  t476 = extract<31:0>(v3058)
  t477 = (extract<31:0>(v3052) ^ extract<31:0>(v3086))
  t478 = (0x6d693a3b * v3093)
  t479 = (v3101 ^ v3036)
  t480 = (v3106 ^ 0x815c23fb)
  t481 = (v3106 ^ 0xc58e6cfb)
  t482 = (v3126 + 0xcec07bc)
  t483 = extract<63:56>(v3143)
  t484 = extract<55:48>(v3143)
  t485 = extract<47:40>(v3143)
  t486 = extract<39:32>(v3143)
  t487 = extract<31:24>(v3143)
  t488 = extract<23:16>(v3143)
  t489 = extract<15:8>(v3143)
  t490 = (extract<31:0>(v3143) * 0xed01ff4f)
  t491 = (v3134 * v3156)
  t492 = extract<31:0>((v3117 + v3162))
  t493 = (v3166 + 0x48612b82)
  t494 = (((extract<7:0>(v3106) ^ 0xb6) + 0xaa) + 0x84)
  t495 = zext<?>(v3210)
  t496 = (v3211 & 0x1f)
  t497 = (0x8b0eb204 - v3216)
  t498 = (v3169 << (zext<?>(v3210) & 0x1f))
  t499 = (v3169 >> (zext<32>(extract<7:0>(v3224)) & 0x1f))
  t500 = (v3245 | v3235)
  t501 = extract<63:56>(v3254)
  t502 = extract<55:48>(v3254)
  t503 = extract<47:40>(v3254)
  t504 = extract<39:32>(v3254)
  t505 = extract<31:24>(v3253)
  t506 = extract<23:16>(v3253)
  t507 = extract<15:8>(v3253)
  t508 = extract<63:56>(v3301)
  t509 = extract<55:48>(v3301)
  t510 = extract<47:40>(v3301)
  t511 = extract<39:32>(v3301)
  t512 = extract<31:24>(v3301)
  t513 = extract<23:16>(v3301)
  t514 = extract<15:8>(v3301)
  t515 = extract<63:56>(v3341)
  t516 = extract<55:48>(v3341)
  t517 = extract<47:40>(v3341)
  t518 = extract<39:32>(v3341)
  t519 = extract<31:24>(v3341)
  t520 = extract<23:16>(v3341)
  t521 = extract<15:8>(v3341)
  t522 = extract<63:56>(v3354)
  t523 = extract<55:48>(v3354)
  t524 = extract<47:40>(v3354)
  t525 = extract<39:32>(v3354)
  t526 = extract<31:24>(v3354)
  t527 = extract<23:16>(v3354)
  t528 = extract<15:8>(v3354)
  t529 = extract<63:56>(v3380)
  t530 = extract<55:48>(v3380)
  t531 = extract<47:40>(v3380)
  t532 = extract<39:32>(v3380)
  t533 = extract<31:24>(v3380)
  t534 = extract<23:16>(v3380)
  t535 = extract<15:8>(v3380)
  t536 = extract<63:56>(v3406)
  t537 = extract<55:48>(v3406)
  t538 = extract<47:40>(v3406)
  t539 = extract<39:32>(v3406)
  t540 = extract<31:24>(v3406)
  t541 = extract<23:16>(v3406)
  t542 = extract<15:8>(v3406)
  t543 = (extract<31:0>(v3458) + zext<?>(v3467))
  t544 = (extract<31:0>(v3458) + zext<?>(v3622))
  t545 = extract<63:56>(v3653)
  t546 = extract<55:48>(v3653)
  t547 = extract<47:40>(v3653)
  t548 = extract<39:32>(v3653)
  t549 = extract<31:24>(v3156)
  t550 = extract<23:16>(v3156)
  t551 = extract<15:8>(v3156)
  t552 = (v3156 & 0xfffff)
  t553 = (v3156 >> 0x14)
  t554 = extract<31:0>(v3781)
  t555 = (v3789 << 0x14)
  t556 = (v3798 | v3713)
  t557 = extract<31:24>(v3806)
  t558 = extract<23:16>(v3806)
  t559 = extract<15:8>(v3806)
  t560 = extract<31:0>(v3899)
  t561 = extract<31:0>(v3959)
  t562 = (v3998 - v4005)
  t563 = extract<31:0>(v4063)
  t564 = extract<63:56>(v3936)
  t565 = extract<55:48>(v3936)
  t566 = extract<47:40>(v3936)
  t567 = extract<39:32>(v3936)
  t568 = extract<31:24>(v3936)
  t569 = extract<23:16>(v3936)
  t570 = extract<15:8>(v3936)
  t571 = (v4102 - v4120)
  t572 = extract<31:0>(v4176)
  t573 = (extract<31:0>(v4157) & extract<31:0>(v4042))
  t574 = extract<31:24>(v4204)
  t575 = extract<23:16>(v4204)
  t576 = extract<15:8>(v4204)
  t577 = extract<7:0>(v4204)
  t578 = (v4230 - v4237)
  t579 = ((v4252 == 1) ? 0x1 : 0x0)
  t580 = extract<31:0>(v4269)
  t581 = (v4204 & extract<31:0>(v4269))
  t582 = extract<63:56>(v4316)
  t583 = extract<55:48>(v4316)
  t584 = extract<47:40>(v4316)
  t585 = extract<39:32>(v4316)
  t586 = extract<31:24>(v4316)
  t587 = extract<23:16>(v4316)
  t588 = extract<15:8>(v4316)
  t589 = extract<63:56>(v4337)
  t590 = extract<55:48>(v4337)
  t591 = extract<47:40>(v4337)
  t592 = extract<39:32>(v4337)
  t593 = extract<31:24>(v4337)
  t594 = extract<23:16>(v4337)
  t595 = extract<15:8>(v4337)
  t596 = extract<31:0>(v4597)
  t597 = extract<31:0>(v4667)
  t598 = extract<31:0>(v4741)
  t599 = extract<31:0>(v4814)
  t600 = extract<31:0>(v4931)
  t601 = extract<63:56>(v4961)
  t602 = extract<55:48>(v4961)
  t603 = extract<47:40>(v4961)
  t604 = extract<39:32>(v4961)
  t605 = extract<31:24>(v4961)
  t606 = extract<23:16>(v4961)
  t607 = extract<15:8>(v4961)
  t608 = (v4996 - v5003)
  t609 = (extract<31:0>(v5020) & extract<31:0>(v4914))
  t610 = extract<31:0>(v5049)
  t611 = extract<31:0>(v5117)
  t612 = extract<31:0>(v5193)
  t613 = extract<63:56>(v5223)
  t614 = extract<55:48>(v5223)
  t615 = extract<47:40>(v5223)
  t616 = extract<39:32>(v5223)
  t617 = extract<31:24>(v5223)
  t618 = extract<23:16>(v5223)
  t619 = extract<15:8>(v5223)
  t620 = extract<63:56>(v5263)
  t621 = extract<55:48>(v5263)
  t622 = extract<47:40>(v5263)
  t623 = extract<39:32>(v5263)
  t624 = extract<31:24>(v5263)
  t625 = extract<23:16>(v5263)
  t626 = extract<15:8>(v5263)
  t627 = extract<63:56>(v5321)
  t628 = extract<55:48>(v5321)
  t629 = extract<47:40>(v5321)
  t630 = extract<39:32>(v5321)
  t631 = extract<31:24>(v5321)
  t632 = extract<23:16>(v5321)
  t633 = extract<15:8>(v5321)
  t634 = extract<31:0>(v5368)
  t635 = extract<63:56>(v5432)
  t636 = extract<55:48>(v5432)
  t637 = extract<47:40>(v5432)
  t638 = extract<39:32>(v5432)
  t639 = extract<31:24>(v5432)
  t640 = extract<23:16>(v5432)
  t641 = extract<15:8>(v5432)
  t642 = (0x1 & ((v5345 == 1) ? 0x1 : 0x0))
  t643 = zext<?>(v5454)
  t644 = extract<31:0>(v5475)
  t645 = (extract<31:0>(v5452) & v5455)
  t646 = extract<63:56>(v5504)
  t647 = extract<55:48>(v5504)
  t648 = extract<47:40>(v5504)
  t649 = extract<39:32>(v5504)
  t650 = extract<31:24>(v5503)
  t651 = extract<23:16>(v5503)
  t652 = extract<15:8>(v5503)
  t653 = extract<63:56>(v5535)
  t654 = extract<55:48>(v5535)
  t655 = extract<47:40>(v5535)
  t656 = extract<39:32>(v5535)
  t657 = extract<31:24>(v5535)
  t658 = extract<23:16>(v5535)
  t659 = extract<15:8>(v5535)
  t660 = extract<63:56>(v5555)
  t661 = extract<55:48>(v5555)
  t662 = extract<47:40>(v5555)
  t663 = extract<39:32>(v5555)
  t664 = extract<31:24>(v5555)
  t665 = extract<23:16>(v5555)
  t666 = extract<15:8>(v5555)
  t667 = extract<63:56>(v5885)
  t668 = extract<55:48>(v5885)
  t669 = extract<47:40>(v5885)
  t670 = extract<39:32>(v5885)
  t671 = extract<31:24>(v5885)
  t672 = extract<23:16>(v5885)
  t673 = extract<15:8>(v5885)
  t674 = extract<31:0>(v6019)
  t675 = extract<63:56>(v6087)
  t676 = extract<55:48>(v6087)
  t677 = extract<47:40>(v6087)
  t678 = extract<39:32>(v6087)
  t679 = extract<31:24>(v6087)
  t680 = extract<23:16>(v6087)
  t681 = extract<15:8>(v6087)
  t682 = extract<31:0>(v6152)
  t683 = extract<31:0>(v6251)
  t684 = extract<31:0>(v6325)
  t685 = extract<31:0>(v6443)
  t686 = (v6489 - v6496)
  t687 = extract<31:0>(v6534)
  t688 = extract<63:56>(v6692)
  t689 = extract<55:48>(v6692)
  t690 = extract<47:40>(v6692)
  t691 = extract<39:32>(v6692)
  t692 = extract<31:24>(v6692)
  t693 = extract<23:16>(v6692)
  t694 = extract<15:8>(v6692)
  t695 = (extract<31:0>(v6775) & 0xa30c67e)
  t696 = (v6759 - v6752)
  t697 = (extract<31:0>(v6816) | v6782)
  t698 = (extract<31:0>(v6794) - 0x19d4d2fb)
  t699 = (extract<31:0>(v6768) + zext<?>(v6828))
  t700 = (v6834 - v6818)
  t701 = (v6843 + 0xd18633f)
  t702 = (((v6914 == 0) ? 0x1 : 0x0) & 0x1e)
  t703 = zext<?>(v6943)
  t704 = extract<63:56>(v6700)
  t705 = extract<55:48>(v6700)
  t706 = extract<47:40>(v6700)
  t707 = extract<39:32>(v6700)
  t708 = extract<31:24>(v6700)
  t709 = extract<23:16>(v6700)
  t710 = extract<15:8>(v6700)
  t711 = extract<63:56>(v7039)
  t712 = extract<55:48>(v7039)
  t713 = extract<47:40>(v7039)
  t714 = extract<39:32>(v7039)
  t715 = extract<31:24>(v7039)
  t716 = extract<23:16>(v7039)
  t717 = extract<15:8>(v7039)
  t718 = (0x73928dd9 * v3156)
  t719 = (0x7d2e737d + v7090)
  t720 = (v7104 + 0x1746f96a)
  t721 = (v7113 >> 0x6)
  t722 = (v7113 << 0x1e)
  t723 = (v7149 | v7141)
  t724 = extract<63:56>(v7235)
  t725 = extract<55:48>(v7235)
  t726 = extract<47:40>(v7235)
  t727 = extract<39:32>(v7235)
  t728 = extract<31:24>(v7235)
  t729 = extract<23:16>(v7235)
  t730 = extract<15:8>(v7235)
  t731 = extract<63:56>(v7370)
  t732 = extract<55:48>(v7370)
  t733 = extract<47:40>(v7370)
  t734 = extract<39:32>(v7370)
  t735 = extract<31:24>(v7370)
  t736 = extract<23:16>(v7370)
  t737 = extract<15:8>(v7370)
  t738 = extract<63:56>(v7405)
  t739 = extract<55:48>(v7405)
  t740 = extract<47:40>(v7405)
  t741 = extract<39:32>(v7405)
  t742 = extract<31:24>(v7405)
  t743 = extract<23:16>(v7405)
  t744 = extract<15:8>(v7405)
  t745 = extract<63:56>(v7434)
  t746 = extract<55:48>(v7434)
  t747 = extract<47:40>(v7434)
  t748 = extract<39:32>(v7434)
  t749 = extract<31:24>(v7434)
  t750 = extract<23:16>(v7434)
  t751 = extract<15:8>(v7434)
  t752 = extract<63:56>(v7554)
  t753 = extract<55:48>(v7554)
  t754 = extract<47:40>(v7554)
  t755 = extract<39:32>(v7554)
  t756 = extract<31:24>(v7554)
  t757 = extract<23:16>(v7554)
  t758 = extract<15:8>(v7554)
  t759 = extract<63:56>(v7776)
  t760 = extract<55:48>(v7776)
  t761 = extract<47:40>(v7776)
  t762 = extract<39:32>(v7776)
  t763 = extract<31:24>(v7776)
  t764 = extract<23:16>(v7776)
  t765 = extract<15:8>(v7776)
  t766 = extract<63:56>(v7807)
  t767 = extract<55:48>(v7807)
  t768 = extract<47:40>(v7807)
  t769 = extract<39:32>(v7807)
  t770 = extract<31:24>(v7807)
  t771 = extract<23:16>(v7807)
  t772 = extract<15:8>(v7807)
  t773 = extract<63:56>(v8011)
  t774 = extract<55:48>(v8011)
  t775 = extract<47:40>(v8011)
  t776 = extract<39:32>(v8011)
  t777 = extract<31:24>(v8011)
  t778 = extract<23:16>(v8011)
  t779 = extract<15:8>(v8011)
  t780 = extract<63:56>(v8041)
  t781 = extract<55:48>(v8041)
  t782 = extract<47:40>(v8041)
  t783 = extract<39:32>(v8041)
  t784 = extract<31:24>(v8041)
  t785 = extract<23:16>(v8041)
  t786 = extract<15:8>(v8041)
  t787 = extract<7:0>(v8182)
  t788 = (0x2 * extract<7:0>(v8182))
  t789 = (0x3 * extract<7:0>(v8182))
  t790 = (0x4 * extract<7:0>(v8182))
  t791 = (0x5 * extract<7:0>(v8182))
  t792 = (0x6 * extract<7:0>(v8182))
  t793 = (0x7 * extract<7:0>(v8182))
  t794 = (0x8 * extract<7:0>(v8182))
  t795 = (0x9 * extract<7:0>(v8182))
  t796 = (0xa * extract<7:0>(v8182))
  t797 = (0xb * extract<7:0>(v8182))
  t798 = (0xc * extract<7:0>(v8182))
  t799 = (0xd * extract<7:0>(v8182))
  t800 = (0xe * extract<7:0>(v8182))
  t801 = (0xf * extract<7:0>(v8182))
  t802 = (0x10 * extract<7:0>(v8182))
  t803 = (0x11 * extract<7:0>(v8182))
  t804 = (0x12 * extract<7:0>(v8182))
  t805 = (0x13 * extract<7:0>(v8182))
  t806 = (0x14 * extract<7:0>(v8182))
  t807 = (0x15 * extract<7:0>(v8182))
  t808 = (0x16 * extract<7:0>(v8182))
  t809 = (0x17 * extract<7:0>(v8182))
  t810 = (0x18 * extract<7:0>(v8182))
  t811 = (0x19 * extract<7:0>(v8182))
  t812 = (0x1a * extract<7:0>(v8182))
  t813 = (0x1b * extract<7:0>(v8182))
  t814 = (0x1c * extract<7:0>(v8182))
  t815 = (0x1d * extract<7:0>(v8182))
  t816 = (0x1e * extract<7:0>(v8182))
  t817 = (0x1f * extract<7:0>(v8182))
  t818 = (0x20 * extract<7:0>(v8182))
  t819 = (0x21 * extract<7:0>(v8182))
  t820 = (0x22 * extract<7:0>(v8182))
  t821 = (0x23 * extract<7:0>(v8182))
  t822 = (0x24 * extract<7:0>(v8182))
  t823 = (0x25 * extract<7:0>(v8182))
  t824 = (0x26 * extract<7:0>(v8182))
  t825 = (0x27 * extract<7:0>(v8182))
  t826 = (0x28 * extract<7:0>(v8182))
  t827 = (0x29 * extract<7:0>(v8182))
  t828 = (0x2a * extract<7:0>(v8182))
  t829 = (0x2b * extract<7:0>(v8182))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a1c105: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141395736: mov rbp, rsp
    rbp = v2770;

    // 0x141395740: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141395748: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141395757: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1413957ad: mov r15, rsi
    r15 = v2895;

    // 0x1413957be: mov rsi, r8
    rsi = v2792;

    // 0x1413957c1: mov rax, rdi
    rax = v2912;

    // 0x1413957e1: imul rax, rdx
    rax = t1;

    // 0x141395800: mov rbx, rax
    rbx = v2951;

    // 0x141395807: xor rax, r8
    rax = t2;

    // 0x14139580a: imul rax, r8
    rax = t3;

    // 0x14139580e: mov rdx, rax
    rdx = v2994;

    // 0x141395811: shr rdx, 0x3c
    rdx = t4;

    // 0x141395815: mov r11, rax
    r11 = v2994;

    // 0x14139581b: shr r11, cl
    r11 = t5;

    // 0x14139581e: mov ecx, edx
    rcx = t6;

    // 0x141395820: shr r11, cl
    r11 = t7;

    // 0x141395823: xor eax, r11d
    rax = t8;

    // 0x141395826: imul r8d, eax
    r8 = t9;

    // 0x141395834: mov r11, rbx
    r11 = v2974;

    // 0x141395837: xor r11, rax
    r11 = t10;

    // 0x14139583a: imul r11, rax
    r11 = t11;

    // 0x14139583e: mov rdx, r11
    rdx = v3052;

    // 0x141395841: shr rdx, 0x3c
    rdx = t12;

    // 0x141395845: mov rbx, r11
    rbx = v3052;

    // 0x14139584f: shr rbx, cl
    rbx = t13;

    // 0x141395852: mov ecx, edx
    rcx = t14;

    // 0x141395854: shr rbx, cl
    rbx = t15;

    // 0x141395857: xor r11d, ebx
    r11 = t16;

    // 0x14139585a: imul eax, r11d
    rax = t17;

    // 0x14139585e: xor eax, r8d
    rax = t18;

    // 0x141395861: mov ecx, eax
    rcx = t18;

    // 0x141395863: xor ecx, 0x815c23fb
    rcx = t19;

    // 0x141395869: mov edx, eax
    rdx = t18;

    // 0x14139586b: xor eax, 0xc58e6cfb
    rax = t20;

    // 0x141395870: add eax, 0xcec07bc
    rax = t21;

    // 0x141395875: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x141395881: imul ebx, r8d, 0xed01ff4f
    rbx = t22;

    // 0x141395888: imul eax, ebx
    rax = t23;

    // 0x14139588b: lea r8d, [rcx + rax]
    r8 = t24;

    // 0x14139588f: add r8d, 0x48612b82
    r8 = t25;

    // 0x14139589b: xor dl, 0xb6
    rdx = t26;

    // 0x14139589e: add dl, al
    rdx = t27;

    // 0x1413958a0: add dl, 0x84
    rdx = t28;

    // 0x1413958a3: movzx ecx, dl
    rcx = t29;

    // 0x1413958a6: mov eax, ecx
    rax = t29;

    // 0x1413958a8: and eax, 0x1f
    rax = t30;

    // 0x1413958ab: sub r13d, eax
    r13 = t31;

    // 0x1413958ae: mov eax, r8d
    rax = t25;

    // 0x1413958b1: shl eax, cl
    rax = t32;

    // 0x1413958b3: mov ecx, r13d
    rcx = t31;

    // 0x1413958b6: shr r8d, cl
    r8 = t33;

    // 0x1413958b9: or r8d, eax
    r8 = t34;

    // 0x1413958c3: mov r13, r15
    r13 = v2897;

    // 0x1413958c6: or r13, qword ptr [rbp - 0x20]
    r13 = v3272;

    // 0x1413958ca: imul r10, r13
    r10 = v2934;

    // 0x1413958ce: mov r11, rsi
    r11 = v2920;

    // 0x1413958de: imul rcx, r8
    rcx = t35;

    // 0x1413958e2: add rcx, qword ptr [r12 + 0x128]
    rcx = v3297;

    // 0x1413958f4: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1413958ff: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14139590b: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141395917: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141395926: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141395932: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141395941: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141395968: mov rdx, rcx
    rdx = v3421;

    // 0x141395978: imul r9, qword ptr [rbp - 0xa8]
    r9 = t36;

    // 0x141395980: lea r10, [rcx + r9]
    r10 = v3436;

    // 0x141395984: and r10, rsi
    r10 = t37;

    // 0x14139598b: mov rax, r9
    rax = v3436;

    // 0x14139598e: shr rax, 0x24
    rax = t38;

    // 0x141395995: adc ecx, eax
    rcx = t39;

    // 0x141395997: shl rcx, 0x24
    rcx = t40;

    // 0x14139599b: or rcx, r10
    rcx = t41;

    // 0x1413959a2: mov rdx, r8
    rdx = v3496;

    // 0x1413959a5: sub rdx, rcx
    rdx = t42;

    // 0x1413959a8: imul rdx, r13
    rdx = v3500;

    // 0x1413959cc: imul r10, r13
    r10 = v3533;

    // 0x1413959d3: mov r15, r11
    r15 = v3285;

    // 0x1413959f2: mov rdi, rdx
    rdi = v3576;

    // 0x1413959f8: add r9, rdx
    r9 = v3436;

    // 0x1413959fb: and r9, rsi
    r9 = t43;

    // 0x141395a05: adc edx, eax
    rdx = t44;

    // 0x141395a07: shl rdx, 0x24
    rdx = t45;

    // 0x141395a0b: or rdx, r9
    rdx = t46;

    // 0x141395a10: mov r11, rbx
    r11 = v3157;

    // 0x141395a16: lea eax, [rcx + rbx]
    rax = t22;

    // 0x141395a19: mov ebx, eax
    rbx = t22;

    // 0x141395a1b: sub eax, edi
    rax = t22;

    // 0x141395a1d: sub eax, edi
    rax = t22;

    // 0x141395a25: mov r10d, r11d
    r10 = t22;

    // 0x141395a2f: and r10d, r9d
    r10 = t47;

    // 0x141395a32: and ebx, r9d
    rbx = t48;

    // 0x141395a35: and eax, r9d
    rax = t49;

    // 0x141395a38: mov r9, r8
    r9 = v3496;

    // 0x141395a3b: sub r9, rdx
    r9 = t50;

    // 0x141395a3e: imul r9, r13
    r9 = v3723;

    // 0x141395a45: shr r11d, 0x14
    r11 = t51;

    // 0x141395a55: adc r11w, cx
    r11 = t52;

    // 0x141395a59: sub r11d, edi
    r11 = t53;

    // 0x141395a5c: shl r11d, 0x14
    r11 = t54;

    // 0x141395a60: or r11d, eax
    r11 = t55;

    // 0x141395aa3: mov r10, qword ptr [rbp - 0x10]
    r10 = v2951;

    // 0x141395aa7: mov rdi, r10
    rdi = v3882;

    // 0x141395aaa: xor rdi, rax
    rdi = t56;

    // 0x141395aad: imul rdi, rax
    rdi = t57;

    // 0x141395ab1: mov rdx, rdi
    rdx = v3893;

    // 0x141395ab4: shr rdx, 0x3c
    rdx = t58;

    // 0x141395ab8: mov r11, rdi
    r11 = v3893;

    // 0x141395ac2: shr r11, cl
    r11 = t59;

    // 0x141395ac5: mov ecx, edx
    rcx = t60;

    // 0x141395ac7: shr r11, cl
    r11 = t61;

    // 0x141395aca: xor r11, rdi
    r11 = t62;

    // 0x141395acd: imul r11, rax
    r11 = t63;

    // 0x141395adb: mov rdi, r10
    rdi = v3882;

    // 0x141395ade: mov r15, r10
    r15 = v3882;

    // 0x141395ae1: xor rdi, rax
    rdi = t64;

    // 0x141395ae4: imul rdi, rax
    rdi = t65;

    // 0x141395ae8: mov rdx, rdi
    rdx = v3953;

    // 0x141395aeb: shr rdx, 0x3c
    rdx = t66;

    // 0x141395aef: mov r10, rdi
    r10 = v3953;

    // 0x141395af5: shr r10, cl
    r10 = t67;

    // 0x141395af8: mov ecx, edx
    rcx = t68;

    // 0x141395afa: shr r10, cl
    r10 = t69;

    // 0x141395afd: xor r10, rdi
    r10 = t70;

    // 0x141395b00: imul r10, rax
    r10 = t71;

    // 0x141395b04: xor r10, r11
    r10 = t72;

    // 0x141395b18: setne dl
    rdx = t73;

    // 0x141395b22: sete al
    rax = t74;

    // 0x141395b2f: mov rsi, r15
    rsi = v3944;

    // 0x141395b32: mov r10, r15
    r10 = v3944;

    // 0x141395b35: xor r10, rdi
    r10 = t75;

    // 0x141395b38: imul r10, rdi
    r10 = t76;

    // 0x141395b3c: mov rdx, r10
    rdx = v4057;

    // 0x141395b3f: shr rdx, 0x3c
    rdx = t77;

    // 0x141395b43: mov r15, r10
    r15 = v4057;

    // 0x141395b49: shr r15, cl
    r15 = t78;

    // 0x141395b4c: mov ecx, edx
    rcx = t79;

    // 0x141395b4e: shr r15, cl
    r15 = t80;

    // 0x141395b51: xor r15, r10
    r15 = t81;

    // 0x141395b54: imul r15, rdi
    r15 = t82;

    // 0x141395b58: xor r15, r11
    r15 = t83;

    // 0x141395b70: setne dl
    rdx = t84;

    // 0x141395b7a: sete bl
    rbx = t85;

    // 0x141395b87: mov r10, rsi
    r10 = v4046;

    // 0x141395b8a: xor r10, rdi
    r10 = t86;

    // 0x141395b8d: imul r10, rdi
    r10 = t87;

    // 0x141395b91: mov rdx, r10
    rdx = v4170;

    // 0x141395b94: shr rdx, 0x3c
    rdx = t88;

    // 0x141395b98: mov r15, r10
    r15 = v4170;

    // 0x141395b9e: shr r15, cl
    r15 = t89;

    // 0x141395ba1: mov ecx, edx
    rcx = t90;

    // 0x141395ba3: shr r15, cl
    r15 = t91;

    // 0x141395ba6: and ebx, eax
    rbx = t92;

    // 0x141395bab: xor r15, r10
    r15 = t93;

    // 0x141395bae: imul r15, rdi
    r15 = t94;

    // 0x141395bb2: xor r15, r11
    r15 = t95;

    // 0x141395bc4: setne cl
    rcx = t96;

    // 0x141395bd3: sete al
    rax = t97;

    // 0x141395bd9: mov ecx, ebx
    rcx = t92;

    // 0x141395bdb: and ecx, eax
    rcx = t98;

    // 0x141395bdd: imul r9, rcx
    r9 = t99;

    // 0x141395be5: mov r12, rsi
    r12 = v4292;

    // 0x141395beb: sub r12, r9
    r12 = t100;

    // 0x141395bee: imul r12, r13
    r12 = v4304;

    // 0x141395bf2: add r9, r8
    r9 = t101;

    // 0x141395c03: imul rax, qword ptr [rbp - 0x88]
    rax = t102;

    // 0x141395c32: mov rdi, rdx
    rdi = v4383;

    // 0x141395c46: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3285;

    // 0x141395c70: mov r13, r14
    r13 = v2807;

    // 0x141395c84: imul r14, rcx
    r14 = t103;

    // 0x141395c88: imul rax, rdi
    rax = v4427;

    // 0x141395c8f: add r14, r8
    r14 = t104;

    // 0x141395c92: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2865;

    // 0x141395c9a: add r14, rax
    r14 = v4476;

    // 0x141395caa: mov rdi, r13
    rdi = v4452;

    // 0x141395cf5: mov r10, qword ptr [rbp - 0x80]
    r10 = v3380;

    // 0x141395cf9: mov rsi, r10
    rsi = v4580;

    // 0x141395cfc: xor rsi, r9
    rsi = t105;

    // 0x141395cff: imul rsi, r9
    rsi = t106;

    // 0x141395d03: mov r13, rsi
    r13 = v4591;

    // 0x141395d06: shr r13, 0x3c
    r13 = t107;

    // 0x141395d12: mov rax, rsi
    rax = v4591;

    // 0x141395d17: shr rax, cl
    rax = t108;

    // 0x141395d1a: mov ecx, r13d
    rcx = t109;

    // 0x141395d1d: shr rax, cl
    rax = t110;

    // 0x141395d20: add rbx, r15
    rbx = v4566;

    // 0x141395d2d: mov r15, r10
    r15 = v4580;

    // 0x141395d30: xor r15, rdi
    r15 = t111;

    // 0x141395d33: imul r15, rdi
    r15 = t112;

    // 0x141395d37: mov r8, r15
    r8 = v4661;

    // 0x141395d3a: shr r8, 0x3c
    r8 = t113;

    // 0x141395d3e: mov r13, r15
    r13 = v4661;

    // 0x141395d43: shr r13, cl
    r13 = t114;

    // 0x141395d46: mov ecx, r8d
    rcx = t115;

    // 0x141395d49: shr r13, cl
    r13 = t116;

    // 0x141395d4c: xor rax, rsi
    rax = t117;

    // 0x141395d4f: imul rax, r9
    rax = t118;

    // 0x141395d53: xor r13, r15
    r13 = t119;

    // 0x141395d56: imul r13, rdi
    r13 = t120;

    // 0x141395d5a: xor rax, r13
    rax = t121;

    // 0x141395d67: mov r9, r10
    r9 = v4580;

    // 0x141395d6a: xor r9, r8
    r9 = t122;

    // 0x141395d6d: imul r9, r8
    r9 = t123;

    // 0x141395d71: mov rsi, r9
    rsi = v4735;

    // 0x141395d74: shr rsi, 0x3c
    rsi = t124;

    // 0x141395d78: mov rdi, r9
    rdi = v4735;

    // 0x141395d7d: shr rdi, cl
    rdi = t125;

    // 0x141395d80: mov ecx, esi
    rcx = t126;

    // 0x141395d82: shr rdi, cl
    rdi = t127;

    // 0x141395d8f: add r15, rax
    r15 = t128;

    // 0x141395d92: xor rdi, r9
    rdi = t129;

    // 0x141395d95: imul rdi, r8
    rdi = t130;

    // 0x141395d99: xor rdi, r13
    rdi = t131;

    // 0x141395da6: mov r8, r10
    r8 = v4580;

    // 0x141395da9: xor r8, rax
    r8 = t132;

    // 0x141395dac: imul r8, rax
    r8 = t133;

    // 0x141395db0: mov rsi, r8
    rsi = v4808;

    // 0x141395db3: shr rsi, 0x3c
    rsi = t134;

    // 0x141395db7: mov r9, r8
    r9 = v4808;

    // 0x141395dbc: shr r9, cl
    r9 = t135;

    // 0x141395dbf: mov ecx, esi
    rcx = t136;

    // 0x141395dc1: shr r9, cl
    r9 = t137;

    // 0x141395dce: xor rcx, rdi
    rcx = t138;

    // 0x141395dd1: xor r9, r8
    r9 = t139;

    // 0x141395dd4: imul r9, rax
    r9 = t140;

    // 0x141395dd8: xor r9, r13
    r9 = t141;

    // 0x141395de5: xor rsi, r9
    rsi = t142;

    // 0x141395dfa: or rsi, rcx
    rsi = t143;

    // 0x141395dfd: sete al
    rax = t144;

    // 0x141395e0a: xor r10, rdi
    r10 = t145;

    // 0x141395e0d: imul r10, rdi
    r10 = t146;

    // 0x141395e11: mov r8, r10
    r8 = v4925;

    // 0x141395e14: shr r8, 0x3c
    r8 = t147;

    // 0x141395e18: mov r9, r10
    r9 = v4925;

    // 0x141395e1d: shr r9, cl
    r9 = t148;

    // 0x141395e20: mov ecx, r8d
    rcx = t149;

    // 0x141395e23: shr r9, cl
    r9 = t150;

    // 0x141395e26: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4316;

    // 0x141395e2a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4337;

    // 0x141395e36: xor r9, r10
    r9 = t151;

    // 0x141395e39: imul r9, rdi
    r9 = t152;

    // 0x141395e3d: xor r9, r13
    r9 = t153;

    // 0x141395e50: sete r13b
    r13 = t154;

    // 0x141395e54: and r13d, eax
    r13 = t155;

    // 0x141395e61: mov r10, qword ptr [rbp - 0x70]
    r10 = v3354;

    // 0x141395e65: mov r9, r10
    r9 = v5032;

    // 0x141395e68: xor r9, rax
    r9 = t156;

    // 0x141395e6b: imul r9, rax
    r9 = t157;

    // 0x141395e6f: mov rsi, r9
    rsi = v5043;

    // 0x141395e72: shr rsi, 0x3c
    rsi = t158;

    // 0x141395e76: mov r14, qword ptr [rbp - 0x48]
    r14 = v4452;

    // 0x141395e83: mov rdi, r9
    rdi = v5043;

    // 0x141395e88: shr rdi, cl
    rdi = t159;

    // 0x141395e8b: mov ecx, esi
    rcx = t160;

    // 0x141395e8d: shr rdi, cl
    rdi = t161;

    // 0x141395e90: imul r13, r15
    r13 = t162;

    // 0x141395e9e: mov r11, r10
    r11 = v5032;

    // 0x141395ea1: xor r11, r8
    r11 = t163;

    // 0x141395ea4: imul r11, r8
    r11 = t164;

    // 0x141395ea8: mov rsi, r11
    rsi = v5111;

    // 0x141395eab: shr rsi, 0x3c
    rsi = t165;

    // 0x141395eaf: mov rbx, r11
    rbx = v5111;

    // 0x141395eb4: shr rbx, cl
    rbx = t166;

    // 0x141395eb7: mov ecx, esi
    rcx = t167;

    // 0x141395eb9: shr rbx, cl
    rbx = t168;

    // 0x141395ebc: xor rdi, r9
    rdi = t169;

    // 0x141395ebf: imul rdi, rax
    rdi = t170;

    // 0x141395ec3: xor rbx, r11
    rbx = t171;

    // 0x141395ec6: imul rbx, r8
    rbx = t172;

    // 0x141395eca: xor rbx, rdi
    rbx = t173;

    // 0x141395ed7: mov r11, r10
    r11 = v5032;

    // 0x141395eda: mov r8, r10
    r8 = v5032;

    // 0x141395edd: xor r8, rax
    r8 = t174;

    // 0x141395ee0: imul r8, rax
    r8 = t175;

    // 0x141395ee4: mov rsi, r8
    rsi = v5187;

    // 0x141395ee7: shr rsi, 0x3c
    rsi = t176;

    // 0x141395eeb: mov r9, r8
    r9 = v5187;

    // 0x141395ef0: shr r9, cl
    r9 = t177;

    // 0x141395ef3: mov ecx, esi
    rcx = t178;

    // 0x141395ef5: shr r9, cl
    r9 = t179;

    // 0x141395f02: xor rcx, rbx
    rcx = t180;

    // 0x141395f05: mov rsi, rcx
    rsi = v5223;

    // 0x141395f0f: xor r9, r8
    r9 = t181;

    // 0x141395f12: imul r9, rax
    r9 = t182;

    // 0x141395f16: xor r9, rdi
    r9 = t183;

    // 0x141395f23: xor r8, r9
    r8 = t184;

    // 0x141395f30: mov r10, qword ptr [rbp - 0x40]
    r10 = v4383;

    // 0x141395f45: sub rax, r13
    rax = t185;

    // 0x141395f48: add rax, 0xedd5a
    rax = t186;

    // 0x141395f4e: imul rax, rcx
    rax = v5313;

    // 0x141395f52: mov rbx, rax
    rbx = v5321;

    // 0x141395f59: mov rax, rsi
    rax = v5230;

    // 0x141395f5c: or rax, r8
    rax = t187;

    // 0x141395f5f: sete al
    rax = t188;

    // 0x141395f6c: mov r9, r11
    r9 = v5176;

    // 0x141395f6f: mov r14, r11
    r14 = v5176;

    // 0x141395f72: xor r9, r8
    r9 = t189;

    // 0x141395f75: imul r9, r8
    r9 = t190;

    // 0x141395f79: mov rsi, r9
    rsi = v5362;

    // 0x141395f7c: shr rsi, 0x3c
    rsi = t191;

    // 0x141395f80: mov r11, r9
    r11 = v5362;

    // 0x141395f85: shr r11, cl
    r11 = t192;

    // 0x141395f88: mov ecx, esi
    rcx = t193;

    // 0x141395f8a: shr r11, cl
    r11 = t194;

    // 0x141395f8d: xor r11, r9
    r11 = t195;

    // 0x141395f90: imul r11, r8
    r11 = t196;

    // 0x141395f94: mov rsi, r10
    rsi = v5283;

    // 0x141395f97: and sil, al
    rsi = t197;

    // 0x141395f9a: xor r11, rdi
    r11 = t198;

    // 0x141395fa9: xor rcx, r11
    rcx = t199;

    // 0x141395fb3: sete al
    rax = t200;

    // 0x141395fb6: mov r10, rax
    r10 = v5450;

    // 0x141395fb9: movzx eax, sil
    rax = t201;

    // 0x141395fc7: mov r9, r14
    r9 = v5353;

    // 0x141395fca: xor r9, r8
    r9 = t202;

    // 0x141395fcd: imul r9, r8
    r9 = t203;

    // 0x141395fd1: mov rsi, r9
    rsi = v5469;

    // 0x141395fd4: shr rsi, 0x3c
    rsi = t204;

    // 0x141395fd8: mov r11, r9
    r11 = v5469;

    // 0x141395fdd: shr r11, cl
    r11 = t205;

    // 0x141395fe0: mov ecx, esi
    rcx = t206;

    // 0x141395fe2: shr r11, cl
    r11 = t207;

    // 0x141395fe5: and r10d, eax
    r10 = t208;

    // 0x141395fe8: mov r15, r10
    r15 = v5504;

    // 0x141395fef: xor r11, r9
    r11 = t209;

    // 0x141395ff2: imul r11, r8
    r11 = t210;

    // 0x141395ff6: xor r11, rdi
    r11 = t211;

    // 0x141396000: mov rax, qword ptr [rbp - 0xb0]
    rax = v3328;

    // 0x141396007: add rax, r13
    rax = t212;

    // 0x14139600e: add r13, rbx
    r13 = t213;

    // 0x141396011: mov rdi, r11
    rdi = v5535;

    // 0x141396014: sub rdi, r13
    rdi = t214;

    // 0x141396021: mov r10, qword ptr [rbp - 0x78]
    r10 = v3576;

    // 0x141396025: mov r8, r10
    r8 = v5594;

    // 0x141396028: xor r8, rax
    r8 = v5592;

    // 0x14139602f: mov rdx, r8
    rdx = v5605;

    // 0x141396036: mov rsi, r8
    rsi = v5605;

    // 0x141396050: add r14, rdi
    r14 = t215;

    // 0x14139605d: mov r11, r10
    r11 = v5594;

    // 0x141396060: xor r11, r9
    r11 = v5650;

    // 0x141396067: mov rdx, r11
    rdx = v5661;

    // 0x14139606e: mov rdi, r11
    rdi = v5661;

    // 0x141396096: mov r8, r10
    r8 = v5594;

    // 0x141396099: xor r8, rax
    r8 = v5723;

    // 0x1413960a0: mov rdx, r8
    rdx = v5734;

    // 0x1413960a7: mov r9, r8
    r9 = v5734;

    // 0x1413960db: mov r11, rax
    r11 = v5803;

    // 0x1413960ef: mov rdi, r10
    rdi = v5594;

    // 0x1413960f2: xor rdi, rax
    rdi = v5823;

    // 0x1413960f9: mov rdx, rdi
    rdx = v5834;

    // 0x141396100: mov r8, rdi
    r8 = v5834;

    // 0x141396117: imul r14, r15
    r14 = t216;

    // 0x141396122: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2865;

    // 0x141396128: mov r9, qword ptr [rbp - 0x48]
    r9 = v4452;

    // 0x14139612f: add r13, r14
    r13 = t217;

    // 0x14139613c: sub r14, r13
    r14 = t218;

    // 0x14139616e: mov r8, rcx
    r8 = v5991;

    // 0x14139617e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2951;

    // 0x141396182: xor rcx, rax
    rcx = t219;

    // 0x141396185: imul rcx, rax
    rcx = t220;

    // 0x141396189: mov rdx, rcx
    rdx = v6013;

    // 0x14139618c: shr rdx, 0x3c
    rdx = t221;

    // 0x141396190: mov r11, rcx
    r11 = v6013;

    // 0x141396193: mov rdi, rcx
    rdi = v6013;

    // 0x141396198: shr r11, cl
    r11 = t222;

    // 0x14139619b: mov ecx, edx
    rcx = t223;

    // 0x14139619d: shr r11, cl
    r11 = t224;

    // 0x1413961a0: mov rcx, rsi
    rcx = v5995;

    // 0x1413961ad: xor r11, rdi
    r11 = t225;

    // 0x1413961b0: imul r11, rax
    r11 = t226;

    // 0x1413961b4: xor r11, qword ptr [rbp - 0x50]
    r11 = t227;

    // 0x1413961bc: mov rax, r11
    rax = v6087;

    // 0x1413961bf: sub rax, r13
    rax = t228;

    // 0x1413961c2: sub rax, r14
    rax = v6107;

    // 0x1413961cf: add rbx, rax
    rbx = t229;

    // 0x1413961dc: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3354;

    // 0x1413961e0: mov r12, rsi
    r12 = v6135;

    // 0x1413961e3: xor r12, r15
    r12 = t230;

    // 0x1413961e6: imul r12, r15
    r12 = t231;

    // 0x1413961ea: mov rdx, r12
    rdx = v6146;

    // 0x1413961ed: shr rdx, 0x3c
    rdx = t232;

    // 0x1413961f8: mov r11, r12
    r11 = v6146;

    // 0x1413961fd: shr r11, cl
    r11 = t233;

    // 0x141396200: mov ecx, edx
    rcx = t234;

    // 0x141396202: shr r11, cl
    r11 = t235;

    // 0x141396211: add rcx, r13
    rcx = v5913;

    // 0x14139621e: sub r10, rcx
    r10 = t236;

    // 0x14139622b: mov rdx, rsi
    rdx = v6135;

    // 0x14139622e: mov r8, rsi
    r8 = v6135;

    // 0x141396231: xor rdx, rdi
    rdx = t237;

    // 0x141396234: imul rdx, rdi
    rdx = t238;

    // 0x141396238: mov rsi, rdx
    rsi = v6245;

    // 0x14139623b: shr rsi, 0x3c
    rsi = t239;

    // 0x14139623f: mov r9, rdx
    r9 = v6245;

    // 0x141396244: shr r9, cl
    r9 = t240;

    // 0x141396247: mov ecx, esi
    rcx = t241;

    // 0x141396249: shr r9, cl
    r9 = t242;

    // 0x14139624c: xor r11, r12
    r11 = t243;

    // 0x14139624f: imul r11, r15
    r11 = t244;

    // 0x141396253: xor r9, rdx
    r9 = t245;

    // 0x141396256: imul r9, rdi
    r9 = t246;

    // 0x14139625a: xor r11, r9
    r11 = t247;

    // 0x141396267: mov rdi, r8
    rdi = v6236;

    // 0x14139626a: xor rdi, rsi
    rdi = t248;

    // 0x14139626d: imul rdi, rsi
    rdi = t249;

    // 0x141396271: mov rdx, rdi
    rdx = v6319;

    // 0x141396274: shr rdx, 0x3c
    rdx = t250;

    // 0x141396278: mov r15, rdi
    r15 = v6319;

    // 0x14139627d: shr r15, cl
    r15 = t251;

    // 0x141396280: mov ecx, edx
    rcx = t252;

    // 0x141396282: shr r15, cl
    r15 = t253;

    // 0x14139628f: xor rcx, r11
    rcx = t254;

    // 0x141396292: xor r15, rdi
    r15 = t255;

    // 0x141396295: imul r15, rsi
    r15 = t256;

    // 0x141396299: xor r15, r9
    r15 = t257;

    // 0x1413962a6: xor rdx, r15
    rdx = t258;

    // 0x1413962a9: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4452;

    // 0x1413962ad: mov r12, qword ptr [rbp - 0x20]
    r12 = v2835;

    // 0x1413962c0: or rdx, rcx
    rdx = t259;

    // 0x1413962c3: sete r15b
    r15 = t260;

    // 0x1413962d1: mov rdi, r8
    rdi = v6236;

    // 0x1413962d4: xor rdi, rsi
    rdi = t261;

    // 0x1413962d7: imul rdi, rsi
    rdi = t262;

    // 0x1413962db: mov rdx, rdi
    rdx = v6437;

    // 0x1413962de: shr rdx, 0x3c
    rdx = t263;

    // 0x1413962e2: mov r11, rdi
    r11 = v6437;

    // 0x1413962e7: shr r11, cl
    r11 = t264;

    // 0x1413962ea: mov ecx, edx
    rcx = t265;

    // 0x1413962ec: shr r11, cl
    r11 = t266;

    // 0x1413962ef: and r15b, r12b
    r15 = t267;

    // 0x1413962f2: xor r11, rdi
    r11 = t268;

    // 0x1413962f5: imul r11, rsi
    r11 = t269;

    // 0x1413962f9: xor r11, r9
    r11 = t270;

    // 0x14139630b: sete dl
    rdx = t271;

    // 0x14139630e: mov r12, rdx
    r12 = v6513;

    // 0x14139631b: mov rdi, r8
    rdi = v6236;

    // 0x14139631e: xor rdi, rsi
    rdi = t272;

    // 0x141396321: imul rdi, rsi
    rdi = t273;

    // 0x141396325: mov rdx, rdi
    rdx = v6528;

    // 0x141396328: shr rdx, 0x3c
    rdx = t274;

    // 0x14139632c: mov r11, rdi
    r11 = v6528;

    // 0x141396331: shr r11, cl
    r11 = t275;

    // 0x141396334: mov ecx, edx
    rcx = t276;

    // 0x141396336: shr r11, cl
    r11 = t277;

    // 0x141396340: xor r11, rdi
    r11 = t278;

    // 0x141396343: imul r11, rsi
    r11 = t279;

    // 0x141396347: xor r11, r9
    r11 = t280;

    // 0x14139634a: mov rax, r11
    rax = v6582;

    // 0x14139634d: sub rax, r13
    rax = t281;

    // 0x141396350: sub rax, r14
    rax = v6591;

    // 0x141396353: sub rax, rbx
    rax = v6599;

    // 0x141396356: sub rax, r10
    rax = v6607;

    // 0x141396363: add rcx, rax
    rcx = t282;

    // 0x141396366: mov r13, qword ptr [rbp - 0x18]
    r13 = v5321;

    // 0x14139636a: add r13, qword ptr [rbp - 0x40]
    r13 = t283;

    // 0x14139636e: add r13, qword ptr [rbp - 0xb8]
    r13 = t284;

    // 0x141396375: add r13, qword ptr [rbp - 0x50]
    r13 = v6643;

    // 0x141396379: add r13, r10
    r13 = v6651;

    // 0x14139638e: add r13, rax
    r13 = t285;

    // 0x141396391: add r13, rcx
    r13 = v6684;

    // 0x141396394: mov r10, r13
    r10 = v6692;

    // 0x1413963a5: mov rcx, r8
    rcx = v6236;

    // 0x1413963a8: and rcx, rdx
    rcx = t286;

    // 0x1413963ab: add rcx, rcx
    rcx = t287;

    // 0x1413963ae: add rdx, r8
    rdx = t288;

    // 0x1413963b1: mov rsi, rdx
    rsi = v6732;

    // 0x1413963b4: sub rdx, rcx
    rdx = t289;

    // 0x1413963c1: and rsi, rcx
    rsi = t290;

    // 0x1413963c4: and rdx, rcx
    rdx = t291;

    // 0x1413963c7: mov rcx, r8
    rcx = v6236;

    // 0x1413963ca: shr rcx, 0x24
    rcx = t292;

    // 0x1413963ce: shr r8, 0x23
    r8 = t293;

    // 0x1413963d2: and r8d, 0xa30c67e
    r8 = t294;

    // 0x1413963d9: mov r9, r8
    r9 = v6783;

    // 0x1413963dc: mov rdi, rsi
    rdi = v6752;

    // 0x1413963df: shr rdi, 6
    rdi = t295;

    // 0x1413963e9: seta r8b
    r8 = t296;

    // 0x1413963ed: or r8d, r9d
    r8 = t297;

    // 0x1413963f6: adc ecx, 0
    rcx = t298;

    // 0x1413963f9: sub ecx, r8d
    rcx = t299;

    // 0x1413963fc: add ecx, 0xd18633f
    rcx = t300;

    // 0x141396402: shl rcx, 0x24
    rcx = t301;

    // 0x141396406: or rcx, rdx
    rcx = t302;

    // 0x141396409: mov rax, qword ptr [rbp - 0xd8]
    rax = v5432;

    // 0x141396410: or rax, qword ptr [rbp - 0xe0]
    rax = t303;

    // 0x141396417: mov r9, qword ptr [rbp - 0x48]
    r9 = v4452;

    // 0x141396420: mov r8, qword ptr [rbp - 0x88]
    r8 = v3341;

    // 0x141396427: sub r8, rcx
    r8 = t304;

    // 0x14139642a: mov dil, byte ptr [rbp - 1]
    rdi = t305;

    // 0x141396431: or rax, qword ptr [rbp - 0xe8]
    rax = t306;

    // 0x141396438: setne sil
    rsi = t307;

    // 0x14139643c: or sil, dil
    rsi = t307;

    // 0x14139643f: and sil, dl
    rsi = t308;

    // 0x141396442: mov r13, qword ptr [rbp - 0xc0]
    r13 = v5931;

    // 0x14139644c: or dl, sil
    rdx = t309;

    // 0x14139644f: movzx edx, dl
    rdx = t310;

    // 0x141396452: imul rdx, r8
    rdx = t311;

    // 0x141396463: sub rsi, rcx
    rsi = t312;

    // 0x141396466: sub rsi, rdx
    rsi = t313;

    // 0x141396473: add rdi, rsi
    rdi = t314;

    // 0x141396476: add rcx, rdx
    rcx = t315;

    // 0x141396479: mov rsi, r8
    rsi = v6892;

    // 0x14139647c: sub rsi, rdx
    rsi = t316;

    // 0x14139647f: mov rax, qword ptr [rbp - 0x30]
    rax = v6058;

    // 0x141396487: add rcx, rdi
    rcx = v6986;

    // 0x14139648a: sub rsi, rdi
    rsi = v6996;

    // 0x14139648d: mov rdx, r12
    rdx = v6564;

    // 0x141396490: or rdx, qword ptr [rbp - 0x10]
    rdx = v6400;

    // 0x141396498: add rsi, rcx
    rsi = v7010;

    // 0x14139649b: mov r15, qword ptr [rbp - 0x100]
    r15 = v2673;

    // 0x1413964a9: mov rdi, r9
    rdi = v6884;

    // 0x1413964ba: imul ecx, dword ptr [rbp - 0x110]
    rcx = t317;

    // 0x1413964c9: add esi, ecx
    rsi = t318;

    // 0x1413964cb: add esi, 0x1746f96a
    rsi = t319;

    // 0x1413964d9: mov edi, esi
    rdi = t319;

    // 0x1413964db: shr edi, cl
    rdi = t320;

    // 0x1413964dd: shl esi, 0x1e
    rsi = t321;

    // 0x1413964e0: or esi, edi
    rsi = t322;

    // 0x1413964ec: imul rcx, rsi
    rcx = t323;

    // 0x1413964f0: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3143;

    // 0x1413964f7: sub rcx, rdi
    rcx = t324;

    // 0x1413964fe: mov r14, r13
    r14 = v6932;

    // 0x14139650b: imul rsi, rdi
    rsi = t325;

    // 0x14139650f: sub rsi, rcx
    rsi = v7189;

    // 0x141396516: mov r12, rax
    r12 = v7004;

    // 0x141396519: add rsi, rcx
    rsi = v7181;

    // 0x14139651c: add rdi, rsi
    rdi = v7171;

    // 0x141396526: add rsi, rdi
    rsi = v7215;

    // 0x141396537: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3285;

    // 0x141396546: add rcx, rsi
    rcx = v7256;

    // 0x141396550: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3380;

    // 0x141396554: mov rax, qword ptr [rbp - 0x78]
    rax = v3576;

    // 0x141396558: sub rdi, rax
    rdi = v7285;

    // 0x141396568: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5964;

    // 0x141396572: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4254;

    // 0x141396579: or rcx, qword ptr [rbp - 0x128]
    rcx = t326;

    // 0x141396580: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4144;

    // 0x141396587: or rsi, qword ptr [rbp - 0x118]
    rsi = t327;

    // 0x14139658e: or rcx, rdx
    rcx = v7325;

    // 0x141396591: or rsi, rcx
    rsi = t328;

    // 0x141396594: or rsi, r8
    rsi = v7348;

    // 0x141396597: mov rcx, rdi
    rcx = v7289;

    // 0x14139659a: imul rcx, rsi
    rcx = t329;

    // 0x14139659e: mov rdi, rsi
    rdi = v7355;

    // 0x1413965a1: add rcx, rax
    rcx = v7364;

    // 0x1413965b5: add rcx, qword ptr [rbp - 0xa0]
    rcx = v7389;

    // 0x1413965bc: imul rcx, rsi
    rcx = t330;

    // 0x1413965ca: add rsi, rcx
    rsi = t331;

    // 0x1413965de: imul rcx, qword ptr [rbp - 0x140]
    rcx = t332;

    // 0x1413965e6: imul rdi, qword ptr [rbp - 0x138]
    rdi = t333;

    // 0x1413965ee: add rdi, rcx
    rdi = t334;

    // 0x1413965f8: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2794;

    // 0x1413965ff: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3406;

    // 0x141396606: sub rsi, rdi
    rsi = t335;

    // 0x141396609: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5504;

    // 0x14139660d: mov rcx, rbx
    rcx = v7465;

    // 0x141396610: mov r13, qword ptr [rbp - 0x58]
    r13 = v5285;

    // 0x141396614: or rcx, r13
    rcx = t336;

    // 0x141396617: imul rcx, rsi
    rcx = t337;

    // 0x141396625: sub rsi, rcx
    rsi = t338;

    // 0x141396628: mov rax, r14
    rax = v7185;

    // 0x14139662f: add rsi, rcx
    rsi = v7478;

    // 0x141396632: lea rcx, [rsi + rdi]
    rcx = t339;

    // 0x141396640: imul rdi, r8
    rdi = t340;

    // 0x141396644: sub rdi, rsi
    rdi = t341;

    // 0x14139664b: add rcx, rdi
    rcx = v7506;

    // 0x14139664e: add rdi, rsi
    rdi = v7498;

    // 0x141396651: neg rdi
    rdi = t342;

    // 0x141396658: add rdi, rcx
    rdi = v7526;

    // 0x14139666f: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3328;

    // 0x141396686: add rcx, qword ptr [rbp - 0xf0]
    rcx = t343;

    // 0x14139668d: imul rcx, rbx
    rcx = t344;

    // 0x141396691: sub r14, rcx
    r14 = t345;

    // 0x14139669e: add rdi, r14
    rdi = t346;

    // 0x1413966a5: mov r8, qword ptr [rbp - 0x28]
    r8 = v6087;

    // 0x1413966a9: add r8, r14
    r8 = t347;

    // 0x1413966ac: sub r8, rdi
    r8 = v7638;

    // 0x1413966af: mov r9, r8
    r9 = v7646;

    // 0x1413966bc: add r8, r9
    r8 = t348;

    // 0x1413966c7: mov r10, r14
    r10 = v7614;

    // 0x1413966ca: sub r10, r9
    r10 = v7672;

    // 0x1413966d7: add rbx, r10
    rbx = t349;

    // 0x1413966df: add r14, r11
    r14 = t350;

    // 0x1413966e2: sub r14, rdi
    r14 = v7696;

    // 0x1413966e5: sub r14, r8
    r14 = v7704;

    // 0x1413966e8: sub r14, rbx
    r14 = v7712;

    // 0x1413966f5: add rdi, r14
    rdi = t351;

    // 0x1413966fd: add rcx, rsi
    rcx = t352;

    // 0x141396700: add rcx, r9
    rcx = v7742;

    // 0x141396703: add rcx, rbx
    rcx = v7750;

    // 0x141396710: add rsi, rcx
    rsi = t353;

    // 0x141396713: add rsi, rdi
    rsi = v7768;

    // 0x141396727: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3367;

    // 0x141396731: add rcx, qword ptr [rbp - 0x40]
    rcx = t354;

    // 0x141396746: imul rcx, r13
    rcx = v7826;

    // 0x141396754: imul r13, r8
    r13 = v7832;

    // 0x141396758: mov r8, qword ptr [rbp - 0x38]
    r8 = v5504;

    // 0x14139675c: or r8, rax
    r8 = v7838;

    // 0x141396772: imul r8, rax
    r8 = t355;

    // 0x141396776: sub r13, r8
    r13 = t356;

    // 0x141396783: add rax, r13
    rax = t357;

    // 0x14139678a: sub r13, rax
    r13 = v7869;

    // 0x141396797: add rsi, r13
    rsi = t358;

    // 0x1413967a1: add rcx, r8
    rcx = t359;

    // 0x1413967a4: add rcx, rax
    rcx = v7921;

    // 0x1413967a7: add rcx, rsi
    rcx = v7929;

    // 0x1413967b4: add rax, rcx
    rax = t360;

    // 0x1413967b7: add rax, qword ptr [rbp - 0x18]
    rax = t361;

    // 0x1413967bb: mov r12, r15
    r12 = v7047;

    // 0x1413967c5: pop rbp
    rbp = v2057;

    // 0x14047b277: mov rsp, r12
    rsp = v7963;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7039;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7235;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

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
    r9 = v7370;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7405;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7434;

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
    rdx = v7554;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v7991;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v7991;

    // 0x140016112: imul r9, r8
    r9 = t362;

    // 0x140016116: mov r10, r9
    r10 = v8107;

    // 0x140016119: shr r10, 0x20
    r10 = t363;

    // 0x14001611d: mov rcx, r9
    rcx = v8107;

    // 0x140016120: shr rcx, 0x3c
    rcx = t364;

    // 0x140016124: shr r10, cl
    r10 = t365;

    // 0x140016127: xor r10, r9
    r10 = t366;

    // 0x14001612a: imul r10, r8
    r10 = t367;

    // 0x14001612e: xor r10, rax
    r10 = t368;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t369;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t370;

    // 0x140016155: xor rcx, rax
    rcx = t371;

    // 0x140016158: xor rcx, rdx
    rcx = t372;

    // 0x140016165: imul rax, r10
    rax = t373;

    // 0x140016170: sub rdx, rax
    rdx = t374;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t375;
    *(uint8_t*)0x7fff001fee4e = t376;
    *(uint8_t*)0x7fff001fee4d = t377;
    *(uint8_t*)0x7fff001fee4c = t378;
    *(uint8_t*)0x7fff001fee4b = t379;
    *(uint8_t*)0x7fff001fee4a = t380;
    *(uint8_t*)0x7fff001fee49 = t381;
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
    *(uint8_t*)0x7fff001fee77 = t382;
    *(uint8_t*)0x7fff001fee76 = t383;
    *(uint8_t*)0x7fff001fee75 = t384;
    *(uint8_t*)0x7fff001fee74 = t385;
    *(uint8_t*)0x7fff001fee73 = t386;
    *(uint8_t*)0x7fff001fee72 = t387;
    *(uint8_t*)0x7fff001fee71 = t388;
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
    *(uint8_t*)0x7fff001fee97 = t389;
    *(uint8_t*)0x7fff001fee96 = t390;
    *(uint8_t*)0x7fff001fee95 = t391;
    *(uint8_t*)0x7fff001fee94 = t392;
    *(uint8_t*)0x7fff001fee93 = t393;
    *(uint8_t*)0x7fff001fee92 = t394;
    *(uint8_t*)0x7fff001fee91 = t395;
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
    *(uint8_t*)0x7fff001feecf = t396;
    *(uint8_t*)0x7fff001feece = t397;
    *(uint8_t*)0x7fff001feecd = t398;
    *(uint8_t*)0x7fff001feecc = t399;
    *(uint8_t*)0x7fff001feecb = t400;
    *(uint8_t*)0x7fff001feeca = t401;
    *(uint8_t*)0x7fff001feec9 = t402;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t403;
    *(uint8_t*)0x7fff001fee26 = t404;
    *(uint8_t*)0x7fff001fee25 = t405;
    *(uint8_t*)0x7fff001fee24 = t406;
    *(uint8_t*)0x7fff001fee23 = t407;
    *(uint8_t*)0x7fff001fee22 = t408;
    *(uint8_t*)0x7fff001fee21 = t409;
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
    *(uint8_t*)0x7fff001fef2f = t410;
    *(uint8_t*)0x7fff001fef2e = t411;
    *(uint8_t*)0x7fff001fef2d = t412;
    *(uint8_t*)0x7fff001fef2c = t413;
    *(uint8_t*)0x7fff001fef2b = t414;
    *(uint8_t*)0x7fff001fef2a = t415;
    *(uint8_t*)0x7fff001fef29 = t416;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t417;
    *(uint8_t*)0x7fff001fef3e = t418;
    *(uint8_t*)0x7fff001fef3d = t419;
    *(uint8_t*)0x7fff001fef3c = t420;
    *(uint8_t*)0x7fff001fef3b = t421;
    *(uint8_t*)0x7fff001fef3a = t422;
    *(uint8_t*)0x7fff001fef39 = t423;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t424;
    *(uint8_t*)0x7fff001fef46 = t425;
    *(uint8_t*)0x7fff001fef45 = t426;
    *(uint8_t*)0x7fff001fef44 = t427;
    *(uint8_t*)0x7fff001fef43 = t428;
    *(uint8_t*)0x7fff001fef42 = t429;
    *(uint8_t*)0x7fff001fef41 = t430;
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
    *(uint8_t*)0x7fff001fef67 = t431;
    *(uint8_t*)0x7fff001fef66 = t432;
    *(uint8_t*)0x7fff001fef65 = t433;
    *(uint8_t*)0x7fff001fef64 = t434;
    *(uint8_t*)0x7fff001fef63 = t435;
    *(uint8_t*)0x7fff001fef62 = t436;
    *(uint8_t*)0x7fff001fef61 = t437;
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
    *(uint8_t*)0x7fff001fef97 = t438;
    *(uint8_t*)0x7fff001fef96 = t439;
    *(uint8_t*)0x7fff001fef95 = t440;
    *(uint8_t*)0x7fff001fef94 = t441;
    *(uint8_t*)0x7fff001fef93 = t442;
    *(uint8_t*)0x7fff001fef92 = t443;
    *(uint8_t*)0x7fff001fef91 = t444;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t445;
    *(uint8_t*)0x7fff001fef9e = t446;
    *(uint8_t*)0x7fff001fef9d = t447;
    *(uint8_t*)0x7fff001fef9c = t448;
    *(uint8_t*)0x7fff001fef9b = t449;
    *(uint8_t*)0x7fff001fef9a = t450;
    *(uint8_t*)0x7fff001fef99 = t451;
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
    *(uint8_t*)0x7fff001fefb7 = t452;
    *(uint8_t*)0x7fff001fefb6 = t453;
    *(uint8_t*)0x7fff001fefb5 = t454;
    *(uint8_t*)0x7fff001fefb4 = t455;
    *(uint8_t*)0x7fff001fefb3 = t456;
    *(uint8_t*)0x7fff001fefb2 = t457;
    *(uint8_t*)0x7fff001fefb1 = t458;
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

    // 0x140454b97: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a1c116: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a1c127: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141395735: push rbp
    *(uint8_t*)0x7fff001fee37 = t431;
    *(uint8_t*)0x7fff001fee36 = t432;
    *(uint8_t*)0x7fff001fee35 = t433;
    *(uint8_t*)0x7fff001fee34 = t434;
    *(uint8_t*)0x7fff001fee33 = t435;
    *(uint8_t*)0x7fff001fee32 = t436;
    *(uint8_t*)0x7fff001fee31 = t437;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141395750: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t459;
    *(uint8_t*)0x7fff001fed8e = t460;
    *(uint8_t*)0x7fff001fed8d = t461;
    *(uint8_t*)0x7fff001fed8c = t462;
    *(uint8_t*)0x7fff001fed8b = t463;
    *(uint8_t*)0x7fff001fed8a = t464;
    *(uint8_t*)0x7fff001fed89 = t465;
    *(uint64_t*)0x7fff001fed88 = v2794;

    // 0x141395778: cmp r14, rax
    *(bytes<0>*)<sym> = 0x5fe6a54d9b2239c6;

    // 0x14139577f: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2835;

    // 0x14139578f: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf12e9d15dbe0833a;

    // 0x141395796: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2865;

    // 0x1413957a6: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf12e9d15dbe08339;

    // 0x1413957b0: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v2895;

    // 0x141395803: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t466;
    *(uint8_t*)0x7fff001fee26 = t467;
    *(uint8_t*)0x7fff001fee25 = t468;
    *(uint8_t*)0x7fff001fee24 = t469;
    *(uint8_t*)0x7fff001fee23 = t470;
    *(uint8_t*)0x7fff001fee22 = t471;
    *(uint8_t*)0x7fff001fee21 = t472;
    *(uint64_t*)0x7fff001fee20 = v2951;

    // 0x14139581e: mov ecx, edx
    *(bytes<0>*)<sym> = t473;

    // 0x141395823: xor eax, r11d
    *(bytes<0>*)<sym> = t474;

    // 0x141395826: imul r8d, eax
    *(bytes<0>*)<sym> = t475;

    // 0x14139584b: mov dword ptr [rbp - 0x28], r13d
    *(uint32_t*)0x7fff001fee08 = 0x8b0eb204;

    // 0x141395852: mov ecx, edx
    *(bytes<0>*)<sym> = t476;

    // 0x141395857: xor r11d, ebx
    *(bytes<0>*)<sym> = t477;

    // 0x14139585a: imul eax, r11d
    *(bytes<0>*)<sym> = t478;

    // 0x14139585e: xor eax, r8d
    *(bytes<0>*)<sym> = t479;

    // 0x141395863: xor ecx, 0x815c23fb
    *(bytes<0>*)<sym> = t480;

    // 0x14139586b: xor eax, 0xc58e6cfb
    *(bytes<0>*)<sym> = t481;

    // 0x141395870: add eax, 0xcec07bc
    *(bytes<0>*)<sym> = t482;

    // 0x14139587a: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t483;
    *(uint8_t*)0x7fff001fed16 = t484;
    *(uint8_t*)0x7fff001fed15 = t485;
    *(uint8_t*)0x7fff001fed14 = t486;
    *(uint8_t*)0x7fff001fed13 = t487;
    *(uint8_t*)0x7fff001fed12 = t488;
    *(uint8_t*)0x7fff001fed11 = t489;
    *(uint64_t*)0x7fff001fed10 = v3143;

    // 0x141395881: imul ebx, r8d, 0xed01ff4f
    *(bytes<0>*)<sym> = t490;

    // 0x141395888: imul eax, ebx
    *(bytes<0>*)<sym> = t491;

    // 0x14139588b: lea r8d, [rcx + rax]
    *(bytes<0>*)<sym> = t492;

    // 0x14139588f: add r8d, 0x48612b82
    *(bytes<0>*)<sym> = t493;

    // 0x1413958a3: movzx ecx, dl
    *(bytes<0>*)<sym> = t494;
    *(bytes<0>*)<sym> = t495;

    // 0x1413958a8: and eax, 0x1f
    *(bytes<0>*)<sym> = t496;

    // 0x1413958ab: sub r13d, eax
    *(bytes<0>*)<sym> = t497;

    // 0x1413958b1: shl eax, cl
    *(bytes<0>*)<sym> = t498;

    // 0x1413958b6: shr r8d, cl
    *(bytes<0>*)<sym> = t499;

    // 0x1413958b9: or r8d, eax
    *(bytes<0>*)<sym> = t500;

    // 0x1413958bc: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t501;
    *(uint8_t*)0x7fff001fecf6 = t502;
    *(uint8_t*)0x7fff001fecf5 = t503;
    *(uint8_t*)0x7fff001fecf4 = t504;
    *(uint8_t*)0x7fff001fecf3 = t505;
    *(uint8_t*)0x7fff001fecf2 = t506;
    *(uint8_t*)0x7fff001fecf1 = t507;
    *(uint64_t*)0x7fff001fecf0 = v3254;

    // 0x1413958ea: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t508;
    *(uint8_t*)0x7fff001fecfe = t509;
    *(uint8_t*)0x7fff001fecfd = t510;
    *(uint8_t*)0x7fff001fecfc = t511;
    *(uint8_t*)0x7fff001fecfb = t512;
    *(uint8_t*)0x7fff001fecfa = t513;
    *(uint8_t*)0x7fff001fecf9 = t514;
    *(uint64_t*)0x7fff001fecf8 = v3301;

    // 0x1413958f8: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x7e;
    *(uint8_t*)0x7fff001fed86 = 0x7c;
    *(uint8_t*)0x7fff001fed85 = 0x84;
    *(uint8_t*)0x7fff001fed84 = 0xee;
    *(uint8_t*)0x7fff001fed83 = 0xd8;
    *(uint8_t*)0x7fff001fed82 = 0x1c;
    *(uint8_t*)0x7fff001fed81 = 0xdf;
    *(uint64_t*)0x7fff001fed80 = v3328;

    // 0x141395904: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t515;
    *(uint8_t*)0x7fff001fedae = t516;
    *(uint8_t*)0x7fff001fedad = t517;
    *(uint8_t*)0x7fff001fedac = t518;
    *(uint8_t*)0x7fff001fedab = t519;
    *(uint8_t*)0x7fff001fedaa = t520;
    *(uint8_t*)0x7fff001feda9 = t521;
    *(uint64_t*)0x7fff001feda8 = v3341;

    // 0x141395913: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t522;
    *(uint8_t*)0x7fff001fedc6 = t523;
    *(uint8_t*)0x7fff001fedc5 = t524;
    *(uint8_t*)0x7fff001fedc4 = t525;
    *(uint8_t*)0x7fff001fedc3 = t526;
    *(uint8_t*)0x7fff001fedc2 = t527;
    *(uint8_t*)0x7fff001fedc1 = t528;
    *(uint64_t*)0x7fff001fedc0 = v3354;

    // 0x14139591f: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3367;

    // 0x14139592e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t529;
    *(uint8_t*)0x7fff001fedb6 = t530;
    *(uint8_t*)0x7fff001fedb5 = t531;
    *(uint8_t*)0x7fff001fedb4 = t532;
    *(uint8_t*)0x7fff001fedb3 = t533;
    *(uint8_t*)0x7fff001fedb2 = t534;
    *(uint8_t*)0x7fff001fedb1 = t535;
    *(uint64_t*)0x7fff001fedb0 = v3380;

    // 0x14139593a: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3393;

    // 0x141395949: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t536;
    *(uint8_t*)0x7fff001fed06 = t537;
    *(uint8_t*)0x7fff001fed05 = t538;
    *(uint8_t*)0x7fff001fed04 = t539;
    *(uint8_t*)0x7fff001fed03 = t540;
    *(uint8_t*)0x7fff001fed02 = t541;
    *(uint8_t*)0x7fff001fed01 = t542;
    *(uint64_t*)0x7fff001fed00 = v3406;

    // 0x141395992: cmp r10, rdx
    *(bytes<0>*)<sym> = v3442;

    // 0x141395995: adc ecx, eax
    *(bytes<0>*)<sym> = t543;

    // 0x1413959d6: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v3285;

    // 0x1413959ee: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3576;

    // 0x141395a02: cmp r9, rdi
    *(bytes<0>*)<sym> = v3606;

    // 0x141395a05: adc edx, eax
    *(bytes<0>*)<sym> = t544;

    // 0x141395a28: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t545;
    *(uint8_t*)0x7fff001fed26 = t546;
    *(uint8_t*)0x7fff001fed25 = t547;
    *(uint8_t*)0x7fff001fed24 = t548;
    *(uint8_t*)0x7fff001fed23 = t549;
    *(uint8_t*)0x7fff001fed22 = t550;
    *(uint8_t*)0x7fff001fed21 = t551;
    *(uint64_t*)0x7fff001fed20 = v3653;

    // 0x141395a2f: and r10d, r9d
    *(bytes<0>*)<sym> = t552;

    // 0x141395a32: and ebx, r9d
    *(bytes<0>*)<sym> = t552;

    // 0x141395a35: and eax, r9d
    *(bytes<0>*)<sym> = t552;

    // 0x141395a45: shr r11d, 0x14
    *(bytes<0>*)<sym> = t553;

    // 0x141395a4c: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141395a52: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141395a59: sub r11d, edi
    *(bytes<0>*)<sym> = t554;

    // 0x141395a5c: shl r11d, 0x14
    *(bytes<0>*)<sym> = t555;

    // 0x141395a60: or r11d, eax
    *(bytes<0>*)<sym> = t556;

    // 0x141395a63: mov dword ptr [r9 + rdx], r11d
    *(uint8_t*)0x7fff001fedd3 = t557;
    *(uint8_t*)0x7fff001fedd2 = t558;
    *(uint8_t*)0x7fff001fedd1 = t559;
    *(uint32_t*)0x7fff001fedd0 = v3806;

    // 0x141395a71: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v3823;

    // 0x141395a85: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x141395ac5: mov ecx, edx
    *(bytes<0>*)<sym> = t560;

    // 0x141395af8: mov ecx, edx
    *(bytes<0>*)<sym> = t561;

    // 0x141395b15: cmp r10, rcx
    *(bytes<0>*)<sym> = t562;

    // 0x141395b1b: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4029;

    // 0x141395b4c: mov ecx, edx
    *(bytes<0>*)<sym> = t563;

    // 0x141395b5b: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t564;
    *(uint8_t*)0x7fff001fede6 = t565;
    *(uint8_t*)0x7fff001fede5 = t566;
    *(uint8_t*)0x7fff001fede4 = t567;
    *(uint8_t*)0x7fff001fede3 = t568;
    *(uint8_t*)0x7fff001fede2 = t569;
    *(uint8_t*)0x7fff001fede1 = t570;
    *(uint64_t*)0x7fff001fede0 = v3936;

    // 0x141395b6d: cmp r15, rcx
    *(bytes<0>*)<sym> = t571;

    // 0x141395b73: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4144;

    // 0x141395ba1: mov ecx, edx
    *(bytes<0>*)<sym> = t572;

    // 0x141395ba6: and ebx, eax
    *(bytes<0>*)<sym> = t573;

    // 0x141395ba8: mov dword ptr [rbp - 0x68], ebx
    *(uint8_t*)0x7fff001fedcb = t574;
    *(uint8_t*)0x7fff001fedca = t575;
    *(uint8_t*)0x7fff001fedc9 = t576;
    *(uint8_t*)0x7fff001fedc8 = t577;
    *(uint32_t*)0x7fff001fedc8 = v4204;

    // 0x141395bc1: cmp r15, rax
    *(bytes<0>*)<sym> = t578;

    // 0x141395bc7: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4254;

    // 0x141395bd6: mov dword ptr [rbp - 0x64], eax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = t579;
    *(uint32_t*)0x7fff001fedcc = t580;

    // 0x141395bdb: and ecx, eax
    *(bytes<0>*)<sym> = t581;

    // 0x141395bf5: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t582;
    *(uint8_t*)0x7fff001fee1e = t583;
    *(uint8_t*)0x7fff001fee1d = t584;
    *(uint8_t*)0x7fff001fee1c = t585;
    *(uint8_t*)0x7fff001fee1b = t586;
    *(uint8_t*)0x7fff001fee1a = t587;
    *(uint8_t*)0x7fff001fee19 = t588;
    *(uint64_t*)0x7fff001fee18 = v4316;

    // 0x141395c0b: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t589;
    *(uint8_t*)0x7fff001fedfe = t590;
    *(uint8_t*)0x7fff001fedfd = t591;
    *(uint8_t*)0x7fff001fedfc = t592;
    *(uint8_t*)0x7fff001fedfb = t593;
    *(uint8_t*)0x7fff001fedfa = t594;
    *(uint8_t*)0x7fff001fedf9 = t595;
    *(uint64_t*)0x7fff001fedf8 = v4337;

    // 0x141395c19: cmp r14, rax
    *(bytes<0>*)<sym> = 0x240067641d2b753b;

    // 0x141395c1c: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141395c2c: cmp r14, rax
    *(bytes<0>*)<sym> = 0x240067641d2b753c;

    // 0x141395c35: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4383;

    // 0x141395cad: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x3d;
    *(uint8_t*)0x7fff001fedee = 0x77;
    *(uint8_t*)0x7fff001feded = 0xbc;
    *(uint8_t*)0x7fff001fedec = 0x4c;
    *(uint8_t*)0x7fff001fedeb = 0x2f;
    *(uint8_t*)0x7fff001fedea = 0xcf;
    *(uint8_t*)0x7fff001fede9 = 0xc9;
    *(uint64_t*)0x7fff001fede8 = v4452;

    // 0x141395d1a: mov ecx, r13d
    *(bytes<0>*)<sym> = t596;

    // 0x141395d46: mov ecx, r8d
    *(bytes<0>*)<sym> = t597;

    // 0x141395d80: mov ecx, esi
    *(bytes<0>*)<sym> = t598;

    // 0x141395dbf: mov ecx, esi
    *(bytes<0>*)<sym> = t599;

    // 0x141395e20: mov ecx, r8d
    *(bytes<0>*)<sym> = t600;

    // 0x141395e2e: mov qword ptr [r12 + rcx], rdx
    *(uint8_t*)0x7fff001fedd7 = t601;
    *(uint8_t*)0x7fff001fedd6 = t602;
    *(uint8_t*)0x7fff001fedd5 = t603;
    *(uint8_t*)0x7fff001fedd4 = t604;
    *(uint8_t*)0x7fff001fedd3 = t605;
    *(uint8_t*)0x7fff001fedd2 = t606;
    *(uint8_t*)0x7fff001fedd1 = t607;
    *(uint64_t*)0x7fff001fedd0 = v4961;

    // 0x141395e32: mov qword ptr [r14 + r11], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v4642;

    // 0x141395e4d: cmp r9, rcx
    *(bytes<0>*)<sym> = t608;

    // 0x141395e54: and r13d, eax
    *(bytes<0>*)<sym> = t609;

    // 0x141395e8b: mov ecx, esi
    *(bytes<0>*)<sym> = t610;

    // 0x141395eb7: mov ecx, esi
    *(bytes<0>*)<sym> = t611;

    // 0x141395ef3: mov ecx, esi
    *(bytes<0>*)<sym> = t612;

    // 0x141395f08: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t613;
    *(uint8_t*)0x7fff001fed4e = t614;
    *(uint8_t*)0x7fff001fed4d = t615;
    *(uint8_t*)0x7fff001fed4c = t616;
    *(uint8_t*)0x7fff001fed4b = t617;
    *(uint8_t*)0x7fff001fed4a = t618;
    *(uint8_t*)0x7fff001fed49 = t619;
    *(uint64_t*)0x7fff001fed48 = v5223;

    // 0x141395f26: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t620;
    *(uint8_t*)0x7fff001fed56 = t621;
    *(uint8_t*)0x7fff001fed55 = t622;
    *(uint8_t*)0x7fff001fed54 = t623;
    *(uint8_t*)0x7fff001fed53 = t624;
    *(uint8_t*)0x7fff001fed52 = t625;
    *(uint8_t*)0x7fff001fed51 = t626;
    *(uint64_t*)0x7fff001fed50 = v5263;

    // 0x141395f37: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5285;

    // 0x141395f55: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t627;
    *(uint8_t*)0x7fff001fee1e = t628;
    *(uint8_t*)0x7fff001fee1d = t629;
    *(uint8_t*)0x7fff001fee1c = t630;
    *(uint8_t*)0x7fff001fee1b = t631;
    *(uint8_t*)0x7fff001fee1a = t632;
    *(uint8_t*)0x7fff001fee19 = t633;
    *(uint64_t*)0x7fff001fee18 = v5321;

    // 0x141395f88: mov ecx, esi
    *(bytes<0>*)<sym> = t634;

    // 0x141395fac: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t635;
    *(uint8_t*)0x7fff001fed5e = t636;
    *(uint8_t*)0x7fff001fed5d = t637;
    *(uint8_t*)0x7fff001fed5c = t638;
    *(uint8_t*)0x7fff001fed5b = t639;
    *(uint8_t*)0x7fff001fed5a = t640;
    *(uint8_t*)0x7fff001fed59 = t641;
    *(uint64_t*)0x7fff001fed58 = v5432;

    // 0x141395fb9: movzx eax, sil
    *(bytes<0>*)<sym> = t642;
    *(bytes<0>*)<sym> = t643;

    // 0x141395fe0: mov ecx, esi
    *(bytes<0>*)<sym> = t644;

    // 0x141395fe5: and r10d, eax
    *(bytes<0>*)<sym> = t645;

    // 0x141395feb: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t646;
    *(uint8_t*)0x7fff001fedfe = t647;
    *(uint8_t*)0x7fff001fedfd = t648;
    *(uint8_t*)0x7fff001fedfc = t649;
    *(uint8_t*)0x7fff001fedfb = t650;
    *(uint8_t*)0x7fff001fedfa = t651;
    *(uint8_t*)0x7fff001fedf9 = t652;
    *(uint64_t*)0x7fff001fedf8 = v5504;

    // 0x141395ff9: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t653;
    *(uint8_t*)0x7fff001fed46 = t654;
    *(uint8_t*)0x7fff001fed45 = t655;
    *(uint8_t*)0x7fff001fed44 = t656;
    *(uint8_t*)0x7fff001fed43 = t657;
    *(uint8_t*)0x7fff001fed42 = t658;
    *(uint8_t*)0x7fff001fed41 = t659;
    *(uint64_t*)0x7fff001fed40 = v5535;

    // 0x14139600a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t660;
    *(uint8_t*)0x7fff001fedf6 = t661;
    *(uint8_t*)0x7fff001fedf5 = t662;
    *(uint8_t*)0x7fff001fedf4 = t663;
    *(uint8_t*)0x7fff001fedf3 = t664;
    *(uint8_t*)0x7fff001fedf2 = t665;
    *(uint8_t*)0x7fff001fedf1 = t666;
    *(uint64_t*)0x7fff001fedf0 = v5555;

    // 0x1413960de: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xab;
    *(uint8_t*)0x7fff001fed6e = 0xcf;
    *(uint8_t*)0x7fff001fed6d = 0x5f;
    *(uint8_t*)0x7fff001fed6c = 0xbf;
    *(uint8_t*)0x7fff001fed6b = 0xed;
    *(uint8_t*)0x7fff001fed6a = 0x7e;
    *(uint8_t*)0x7fff001fed69 = 0xeb;
    *(uint64_t*)0x7fff001fed68 = v5803;

    // 0x14139611b: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t667;
    *(uint8_t*)0x7fff001fed7e = t668;
    *(uint8_t*)0x7fff001fed7d = t669;
    *(uint8_t*)0x7fff001fed7c = t670;
    *(uint8_t*)0x7fff001fed7b = t671;
    *(uint8_t*)0x7fff001fed7a = t672;
    *(uint8_t*)0x7fff001fed79 = t673;
    *(uint64_t*)0x7fff001fed78 = v5885;

    // 0x141396142: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5931;

    // 0x14139615f: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5964;

    // 0x14139619b: mov ecx, edx
    *(bytes<0>*)<sym> = t674;

    // 0x1413961a9: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6058;

    // 0x1413961b8: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t675;
    *(uint8_t*)0x7fff001fee0e = t676;
    *(uint8_t*)0x7fff001fee0d = t677;
    *(uint8_t*)0x7fff001fee0c = t678;
    *(uint8_t*)0x7fff001fee0b = t679;
    *(uint8_t*)0x7fff001fee0a = t680;
    *(uint8_t*)0x7fff001fee09 = t681;
    *(uint64_t*)0x7fff001fee08 = v6087;

    // 0x141396200: mov ecx, edx
    *(bytes<0>*)<sym> = t682;

    // 0x14139620d: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6201;

    // 0x141396247: mov ecx, esi
    *(bytes<0>*)<sym> = t683;

    // 0x141396280: mov ecx, edx
    *(bytes<0>*)<sym> = t684;

    // 0x1413962b8: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6400;

    // 0x1413962ea: mov ecx, edx
    *(bytes<0>*)<sym> = t685;

    // 0x141396308: cmp r11, rcx
    *(bytes<0>*)<sym> = t686;

    // 0x141396334: mov ecx, edx
    *(bytes<0>*)<sym> = t687;

    // 0x141396380: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6564;

    // 0x141396397: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t688;
    *(uint8_t*)0x7fff001fee1e = t689;
    *(uint8_t*)0x7fff001fee1d = t690;
    *(uint8_t*)0x7fff001fee1c = t691;
    *(uint8_t*)0x7fff001fee1b = t692;
    *(uint8_t*)0x7fff001fee1a = t693;
    *(uint8_t*)0x7fff001fee19 = t694;
    *(uint64_t*)0x7fff001fee18 = v6692;

    // 0x1413963d2: and r8d, 0xa30c67e
    *(bytes<0>*)<sym> = t695;

    // 0x1413963e6: cmp rdx, rsi
    *(bytes<0>*)<sym> = t696;

    // 0x1413963ed: or r8d, r9d
    *(bytes<0>*)<sym> = t697;

    // 0x1413963f0: cmp edi, 0x19d4d2fb
    *(bytes<0>*)<sym> = t698;

    // 0x1413963f6: adc ecx, 0
    *(bytes<0>*)<sym> = t699;

    // 0x1413963f9: sub ecx, r8d
    *(bytes<0>*)<sym> = t700;

    // 0x1413963fc: add ecx, 0xd18633f
    *(bytes<0>*)<sym> = t701;

    // 0x14139644f: movzx edx, dl
    *(bytes<0>*)<sym> = t702;
    *(bytes<0>*)<sym> = t703;

    // 0x1413964a2: mov qword ptr [r15], r10
    *(uint8_t*)0x7fff001fee47 = t704;
    *(uint8_t*)0x7fff001fee46 = t705;
    *(uint8_t*)0x7fff001fee45 = t706;
    *(uint8_t*)0x7fff001fee44 = t707;
    *(uint8_t*)0x7fff001fee43 = t708;
    *(uint8_t*)0x7fff001fee42 = t709;
    *(uint8_t*)0x7fff001fee41 = t710;
    *(uint64_t*)0x7fff001fee40 = v6700;

    // 0x1413964a5: mov qword ptr [r15 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t711;
    *(uint8_t*)0x7fff001fee4e = t712;
    *(uint8_t*)0x7fff001fee4d = t713;
    *(uint8_t*)0x7fff001fee4c = t714;
    *(uint8_t*)0x7fff001fee4b = t715;
    *(uint8_t*)0x7fff001fee4a = t716;
    *(uint8_t*)0x7fff001fee49 = t717;
    *(uint64_t*)0x7fff001fee48 = v7039;

    // 0x1413964ba: imul ecx, dword ptr [rbp - 0x110]
    *(bytes<0>*)<sym> = t718;

    // 0x1413964c9: add esi, ecx
    *(bytes<0>*)<sym> = t719;

    // 0x1413964cb: add esi, 0x1746f96a
    *(bytes<0>*)<sym> = t720;

    // 0x1413964db: shr edi, cl
    *(bytes<0>*)<sym> = t721;

    // 0x1413964dd: shl esi, 0x1e
    *(bytes<0>*)<sym> = t722;

    // 0x1413964e0: or esi, edi
    *(bytes<0>*)<sym> = t723;

    // 0x141396529: mov qword ptr [r15 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t724;
    *(uint8_t*)0x7fff001fee76 = t725;
    *(uint8_t*)0x7fff001fee75 = t726;
    *(uint8_t*)0x7fff001fee74 = t727;
    *(uint8_t*)0x7fff001fee73 = t728;
    *(uint8_t*)0x7fff001fee72 = t729;
    *(uint8_t*)0x7fff001fee71 = t730;
    *(uint64_t*)0x7fff001fee70 = v7235;

    // 0x141396549: mov qword ptr [r15 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7266;

    // 0x14139655d: cmp qword ptr [rbp - 0xc8], 0
    *(bytes<0>*)<sym> = v5803;

    // 0x1413965a4: mov qword ptr [r15 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t731;
    *(uint8_t*)0x7fff001fef2e = t732;
    *(uint8_t*)0x7fff001fef2d = t733;
    *(uint8_t*)0x7fff001fef2c = t734;
    *(uint8_t*)0x7fff001fef2b = t735;
    *(uint8_t*)0x7fff001fef2a = t736;
    *(uint8_t*)0x7fff001fef29 = t737;
    *(uint64_t*)0x7fff001fef28 = v7370;

    // 0x1413965cd: mov qword ptr [r15 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t738;
    *(uint8_t*)0x7fff001fef36 = t739;
    *(uint8_t*)0x7fff001fef35 = t740;
    *(uint8_t*)0x7fff001fef34 = t741;
    *(uint8_t*)0x7fff001fef33 = t742;
    *(uint8_t*)0x7fff001fef32 = t743;
    *(uint8_t*)0x7fff001fef31 = t744;
    *(uint64_t*)0x7fff001fef30 = v7405;

    // 0x1413965f1: mov qword ptr [r15 + 0x128], rdi
    *(uint8_t*)0x7fff001fef6f = t745;
    *(uint8_t*)0x7fff001fef6e = t746;
    *(uint8_t*)0x7fff001fef6d = t747;
    *(uint8_t*)0x7fff001fef6c = t748;
    *(uint8_t*)0x7fff001fef6b = t749;
    *(uint8_t*)0x7fff001fef6a = t750;
    *(uint8_t*)0x7fff001fef69 = t751;
    *(uint64_t*)0x7fff001fef68 = v7434;

    // 0x14139665b: mov qword ptr [r15 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t752;
    *(uint8_t*)0x7fff001fefb6 = t753;
    *(uint8_t*)0x7fff001fefb5 = t754;
    *(uint8_t*)0x7fff001fefb4 = t755;
    *(uint8_t*)0x7fff001fefb3 = t756;
    *(uint8_t*)0x7fff001fefb2 = t757;
    *(uint8_t*)0x7fff001fefb1 = t758;
    *(uint64_t*)0x7fff001fefb0 = v7554;

    // 0x141396716: mov qword ptr [r15 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t759;
    *(uint8_t*)0x7fff001fefde = t760;
    *(uint8_t*)0x7fff001fefdd = t761;
    *(uint8_t*)0x7fff001fefdc = t762;
    *(uint8_t*)0x7fff001fefdb = t763;
    *(uint8_t*)0x7fff001fefda = t764;
    *(uint8_t*)0x7fff001fefd9 = t765;
    *(uint64_t*)0x7fff001fefd8 = v7776;

    // 0x141396735: mov qword ptr [r15 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t766;
    *(uint8_t*)0x7fff001fefe6 = t767;
    *(uint8_t*)0x7fff001fefe5 = t768;
    *(uint8_t*)0x7fff001fefe4 = t769;
    *(uint8_t*)0x7fff001fefe3 = t770;
    *(uint8_t*)0x7fff001fefe2 = t771;
    *(uint8_t*)0x7fff001fefe1 = t772;
    *(uint64_t*)0x7fff001fefe0 = v7807;

    // 0x14047b27a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xb2;
    *(uint64_t*)0x7fff001fee38 = 0x14047b27f;

    // 0x14047b287: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xb2;
    *(uint64_t*)0x7fff001feff8 = 0x14047b28b;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t773;
    *(uint8_t*)0x7fff001feff6 = t774;
    *(uint8_t*)0x7fff001feff5 = t775;
    *(uint8_t*)0x7fff001feff4 = t776;
    *(uint8_t*)0x7fff001feff3 = t777;
    *(uint8_t*)0x7fff001feff2 = t778;
    *(uint8_t*)0x7fff001feff1 = t779;
    *(uint64_t*)0x7fff001feff0 = v8011;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t780;
    *(uint8_t*)0x7fff001fefee = t781;
    *(uint8_t*)0x7fff001fefed = t782;
    *(uint8_t*)0x7fff001fefec = t783;
    *(uint8_t*)0x7fff001fefeb = t784;
    *(uint8_t*)0x7fff001fefea = t785;
    *(uint8_t*)0x7fff001fefe9 = t786;
    *(uint64_t*)0x7fff001fefe8 = v8041;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0x14025ddbdd604028: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t787;
    *(uint8_t*)0xae3881826c1735b8 = t787;

    // 0x14025ddbdd60402a: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t788;
    *(uint8_t*)0xae3881826c1735b8 = t788;

    // 0x14025ddbdd60402c: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t789;
    *(uint8_t*)0xae3881826c1735b8 = t789;

    // 0x14025ddbdd60402e: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t790;
    *(uint8_t*)0xae3881826c1735b8 = t790;

    // 0x14025ddbdd604030: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t791;
    *(uint8_t*)0xae3881826c1735b8 = t791;

    // 0x14025ddbdd604032: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t792;
    *(uint8_t*)0xae3881826c1735b8 = t792;

    // 0x14025ddbdd604034: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t793;
    *(uint8_t*)0xae3881826c1735b8 = t793;

    // 0x14025ddbdd604036: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t794;
    *(uint8_t*)0xae3881826c1735b8 = t794;

    // 0x14025ddbdd604038: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t795;
    *(uint8_t*)0xae3881826c1735b8 = t795;

    // 0x14025ddbdd60403a: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t796;
    *(uint8_t*)0xae3881826c1735b8 = t796;

    // 0x14025ddbdd60403c: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t797;
    *(uint8_t*)0xae3881826c1735b8 = t797;

    // 0x14025ddbdd60403e: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t798;
    *(uint8_t*)0xae3881826c1735b8 = t798;

    // 0x14025ddbdd604040: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t799;
    *(uint8_t*)0xae3881826c1735b8 = t799;

    // 0x14025ddbdd604042: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t800;
    *(uint8_t*)0xae3881826c1735b8 = t800;

    // 0x14025ddbdd604044: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t801;
    *(uint8_t*)0xae3881826c1735b8 = t801;

    // 0x14025ddbdd604046: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t802;
    *(uint8_t*)0xae3881826c1735b8 = t802;

    // 0x14025ddbdd604048: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t803;
    *(uint8_t*)0xae3881826c1735b8 = t803;

    // 0x14025ddbdd60404a: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t804;
    *(uint8_t*)0xae3881826c1735b8 = t804;

    // 0x14025ddbdd60404c: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t805;
    *(uint8_t*)0xae3881826c1735b8 = t805;

    // 0x14025ddbdd60404e: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t806;
    *(uint8_t*)0xae3881826c1735b8 = t806;

    // 0x14025ddbdd604050: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t807;
    *(uint8_t*)0xae3881826c1735b8 = t807;

    // 0x14025ddbdd604052: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t808;
    *(uint8_t*)0xae3881826c1735b8 = t808;

    // 0x14025ddbdd604054: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t809;
    *(uint8_t*)0xae3881826c1735b8 = t809;

    // 0x14025ddbdd604056: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t810;
    *(uint8_t*)0xae3881826c1735b8 = t810;

    // 0x14025ddbdd604058: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t811;
    *(uint8_t*)0xae3881826c1735b8 = t811;

    // 0x14025ddbdd60405a: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t812;
    *(uint8_t*)0xae3881826c1735b8 = t812;

    // 0x14025ddbdd60405c: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t813;
    *(uint8_t*)0xae3881826c1735b8 = t813;

    // 0x14025ddbdd60405e: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t814;
    *(uint8_t*)0xae3881826c1735b8 = t814;

    // 0x14025ddbdd604060: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t815;
    *(uint8_t*)0xae3881826c1735b8 = t815;

    // 0x14025ddbdd604062: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t816;
    *(uint8_t*)0xae3881826c1735b8 = t816;

    // 0x14025ddbdd604064: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t817;
    *(uint8_t*)0xae3881826c1735b8 = t817;

    // 0x14025ddbdd604066: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t818;
    *(uint8_t*)0xae3881826c1735b8 = t818;

    // 0x14025ddbdd604068: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t819;
    *(uint8_t*)0xae3881826c1735b8 = t819;

    // 0x14025ddbdd60406a: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t820;
    *(uint8_t*)0xae3881826c1735b8 = t820;

    // 0x14025ddbdd60406c: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t821;
    *(uint8_t*)0xae3881826c1735b8 = t821;

    // 0x14025ddbdd60406e: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t822;
    *(uint8_t*)0xae3881826c1735b8 = t822;

    // 0x14025ddbdd604070: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t823;
    *(uint8_t*)0xae3881826c1735b8 = t823;

    // 0x14025ddbdd604072: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t824;
    *(uint8_t*)0xae3881826c1735b8 = t824;

    // 0x14025ddbdd604074: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t825;
    *(uint8_t*)0xae3881826c1735b8 = t825;

    // 0x14025ddbdd604076: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t826;
    *(uint8_t*)0xae3881826c1735b8 = t826;

    // 0x14025ddbdd604078: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t827;
    *(uint8_t*)0xae3881826c1735b8 = t827;

    // 0x14025ddbdd60407a: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t828;
    *(uint8_t*)0xae3881826c1735b8 = t828;

    // 0x14025ddbdd60407c: add byte ptr [rax], al
    *(uint8_t*)0xae3881826c1735b8 = t829;
    *(uint8_t*)0xae3881826c1735b8 = t829;
```
