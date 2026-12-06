# Devirtualized pseudocode — chain driver_14039d6b8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039d6b8` |
| seed | `0x7c114b4a9a2fb269` |
| insns_emulated | `10000` |
| expected_insns | `667` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x42872164ab55d863` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 645 |
| raw mem_writes | 19475 |
| stmts after lifting | 20120 |
| constant-only writes before fold | 19380 |
| constant-only writes after fold  | 19380 |
| byte-stores coalesced | 85 |
| stmts killed by DCE | 18881 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.57 |

## Final register state (meta.final_regs)

```
   rax = 0x42872164ab558ff5
   rcx = 0xfed80296
   rdx = 0x2
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x42872164ab55d865
```

## CSE common sub-expressions

```
    t1 = (v3325 ^ v3323)
    t2 = (v3327 * v3323)
    t3 = (v3338 >> 0x3c)
    t4 = (v3347 >> 0x20)
    t5 = (v3349 >> (zext<64>(extract<7:0>(v3340)) & 0x3f))
    t6 = (v3356 ^ v3334)
    t7 = (v3386 * v3323)
    t8 = (v3399 ^ v3397)
    t9 = (v3403 * v3397)
   t10 = (v3414 >> 0x3c)
   t11 = (v3423 >> 0x20)
   t12 = (v3425 >> (zext<64>(extract<7:0>(v3416)) & 0x3f))
   t13 = (v3441 ^ v3439)
   t14 = (v3443 * v3439)
   t15 = (v3454 >> 0x3c)
   t16 = (v3463 >> 0x20)
   t17 = (v3465 >> (zext<64>(extract<7:0>(v3456)) & 0x3f))
   t18 = (v3479 ^ v3410)
   t19 = (v3481 * v3397)
   t20 = (v3472 ^ v3450)
   t21 = (v3492 * v3439)
   t22 = (v3505 + v2057)
   t23 = (v3531 - v3512)
   t24 = (v3552 + v3533)
   t25 = (v3488 ^ v3393)
   t26 = (v3591 + v3573)
   t27 = (v3499 ^ v3393)
   t28 = (v3608 ^ v3601)
   t29 = concat(0x0, ((v3622 == 0) ? 0x1 : 0x0))
   t30 = (v3650 ^ v3637)
   t31 = (v3652 * v3637)
   t32 = (v3663 >> 0x3c)
   t33 = (v3672 >> 0x20)
   t34 = (v3674 >> (zext<64>(extract<7:0>(v3665)) & 0x3f))
   t35 = (v3681 ^ v3659)
   t36 = (v3688 * v3637)
   t37 = (v3695 ^ v3393)
   t38 = (v3706 ^ v3699)
   t39 = concat(0x0, ((v3720 == 0) ? 0x1 : 0x0))
   t40 = (v3715 | v3617)
   t41 = concat(0x0, ((v3747 == 1) ? 0x1 : 0x0))
   t42 = (v3753 ^ v3751)
   t43 = (v3755 * v3751)
   t44 = (v3766 >> 0x3c)
   t45 = (v3775 >> 0x20)
   t46 = (v3777 >> (zext<64>(extract<7:0>(v3768)) & 0x3f))
   t47 = (v3784 ^ v3762)
   t48 = (v3791 * v3751)
   t49 = (v3798 ^ v3393)
   t50 = concat(0x0, ((v3824 == 0) ? 0x1 : 0x0))
   t51 = concat(0x0, ((v3824 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v3843)
   t53 = (v3868 ^ v3866)
   t54 = (v3872 * v3866)
   t55 = (v3883 >> 0x3c)
   t56 = (v3892 >> 0x20)
   t57 = (v3894 >> (zext<64>(extract<7:0>(v3885)) & 0x3f))
   t58 = (v3910 ^ v3908)
   t59 = (v3914 * v3908)
   t60 = (v3925 >> 0x3c)
   t61 = (v3934 >> 0x20)
   t62 = (v3936 >> (zext<64>(extract<7:0>(v3927)) & 0x3f))
   t63 = (v3901 ^ v3879)
   t64 = (v3950 * v3866)
   t65 = (v3943 ^ v3921)
   t66 = (v3961 * v3908)
   t67 = (v3957 ^ v3968)
   t68 = (v3979 ^ v3972)
   t69 = (v3990 ^ v3988)
   t70 = (v3992 * v3988)
   t71 = (v4003 >> 0x3c)
   t72 = (v4012 >> 0x20)
   t73 = (v4014 >> (zext<64>(extract<7:0>(v4005)) & 0x3f))
   t74 = (v4021 ^ v3999)
   t75 = (v4028 * v3988)
   t76 = (v4035 ^ v3968)
   t77 = (v4046 ^ v4039)
   t78 = (v3593 * v3851)
   t79 = (v4079 - v4055)
   t80 = (v4048 | v3981)
   t81 = concat(extract<63:8>(v3981), ((v4098 == 1) ? 0x1 : 0x0))
   t82 = (v4104 ^ v4102)
   t83 = (v4117 * v4102)
   t84 = (v4128 >> 0x3c)
   t85 = (v4137 >> 0x20)
   t86 = (v4139 >> (zext<64>(extract<7:0>(v4130)) & 0x3f))
   t87 = (v4146 ^ v4124)
   t88 = (v4153 * v4102)
   t89 = concat(0x0, (0x1 & ((v4098 == 1) ? 0x1 : 0x0)))
   t90 = (v4160 ^ v3968)
   t91 = concat(0x0, ((v4186 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v4193)
   t93 = zext<?>(v4196)
   t94 = (v4219 ^ v4217)
   t95 = (v4221 * v4217)
   t96 = (v4232 >> 0x3c)
   t97 = (v4241 >> 0x20)
   t98 = (v4243 >> (zext<64>(extract<7:0>(v4234)) & 0x3f))
   t99 = (v4250 ^ v4228)
  t100 = (v4257 * v4217)
  t101 = (v4264 ^ v3968)
  t102 = (v4089 + v4055)
  t103 = (v4268 - v4275)
  t104 = (v4291 + v4283)
  t105 = (v4293 * v4204)
  t106 = (v4305 - v4275)
  t107 = (v4307 - v4301)
  t108 = (v4675 - v4275)
  t109 = (v4682 - v4301)
  t110 = (v4690 - v4597)
  t111 = (v4706 + v4698)
  t112 = (v4275 + v4716)
  t113 = (v4729 + v4301)
  t114 = (v4737 + v4597)
  t115 = (v4753 + v4745)
  t116 = zext<?>(v4784)
  t117 = zext<?>(v4787)
  t118 = (v4818 - v4788)
  t119 = (v4828 | v4061)
  t120 = (v4830 | v3844)
  t121 = (v4855 * v4848)
  t122 = (v4865 - v4788)
  t123 = (v4883 - v4857)
  t124 = (v4899 + v4891)
  t125 = (v4820 - v4857)
  t126 = (v4857 + v4788)
  t127 = (v4917 + v4925)
  t128 = (v4909 - v4925)
  t129 = (v4957 - v4959)
  t130 = (v4980 * v4961)
  t131 = (v4988 - v4959)
  t132 = (v4995 - v4982)
  t133 = (v5011 + v5003)
  t134 = (v4959 + v4982)
  t135 = (v4961 - v4982)
  t136 = (v5021 + v5048)
  t137 = (v5029 - v5048)
  t138 = (v5091 - v4788)
  t139 = (v5105 | v4861)
  t140 = (v5093 * v5112)
  t141 = (v5119 + v4788)
  t142 = zext<?>(v5159)
  t143 = zext<?>(v5162)
  t144 = zext<?>(v5170)
  t145 = zext<?>(v5179)
  t146 = zext<?>(v5184)
  t147 = zext<?>(v5192)
  t148 = zext<?>(v5201)
  t149 = zext<?>(v5204)
  t150 = zext<?>(v5213)
  t151 = (v5221 >> 0x1e)
  t152 = (v5230 >> 0x1d)
  t153 = zext<?>(v5239)
  t154 = concat(0x0, ((v5256 == 1) ? 0x1 : 0x0))
  t155 = concat(0x0, (((~(v5273) & ~(v5277)) == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v5298)
  t157 = zext<?>(v5309)
  t158 = zext<?>(v5314)
  t159 = zext<?>(v5322)
  t160 = zext<?>(v5331)
  t161 = zext<?>(v5340)
  t162 = (v5332 << 0x1e)
  t163 = (v5214 | v5348)
  t164 = (v5362 >> 0x3c)
  t165 = (v5142 >> 0x3b)
  t166 = concat(extract<63:8>(v5371), (extract<7:0>(v5371) & 0xb))
  t167 = concat(0x36215b, ((v5387 == 1) ? 0x1 : 0x0))
  t168 = concat(extract<63:8>(v5299), ((v5400 == 1) ? 0x1 : 0x0))
  t169 = concat(0x0, (((v5256 == 1) ? 0x1 : 0x0) & ((v5400 == 1) ? 0x1 : 0x0)))
  t170 = concat(0x0, ((((v5256 == 1) ? 0x1 : 0x0) & ((v5400 == 1) ? 0x1 : 0x0)) | ((v5387 == 1) ? 0x1 : 0x0)))
  t171 = concat(extract<63:8>(v5315), (((~(v5420) & ~(v5424)) == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v5480)
  t173 = zext<?>(v5488)
  t174 = concat(extract<63:8>(v5489), ((v5502 == 1) ? 0x1 : 0x0))
  t175 = concat(0x0, ((((~(v5273) & ~(v5277)) == 1) ? 0x1 : 0x0) & ((v5502 == 1) ? 0x1 : 0x0)))
  t176 = concat(0x0, (((((~(v5273) & ~(v5277)) == 1) ? 0x1 : 0x0) & ((v5502 == 1) ? 0x1 : 0x0)) | (((~(v5420) & ~(v5424)) == 1) ? 0x1 : 0x0)))
  t177 = concat(0x0, ((((((~(v5273) & ~(v5277)) == 1) ? 0x1 : 0x0) & ((v5502 == 1) ? 0x1 : 0x0)) | (((~(v5420) & ~(v5424)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5371) & 0xb)))
  t178 = concat(0x0, (((((v5256 == 1) ? 0x1 : 0x0) & ((v5400 == 1) ? 0x1 : 0x0)) | ((v5387 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5364)))
  t179 = concat(0x0, ((((((v5256 == 1) ? 0x1 : 0x0) & ((v5400 == 1) ? 0x1 : 0x0)) | ((v5387 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5364)) - ((((((~(v5273) & ~(v5277)) == 1) ? 0x1 : 0x0) & ((v5502 == 1) ? 0x1 : 0x0)) | (((~(v5420) & ~(v5424)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5371) & 0xb))))
  t180 = (v5544 & v5355)
  t181 = concat(0x0, (((((((v5256 == 1) ? 0x1 : 0x0) & ((v5400 == 1) ? 0x1 : 0x0)) | ((v5387 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5364)) - ((((((~(v5273) & ~(v5277)) == 1) ? 0x1 : 0x0) & ((v5502 == 1) ? 0x1 : 0x0)) | (((~(v5420) & ~(v5424)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5371) & 0xb))) + 0x5))
  t182 = zext<?>(v5562)
  t183 = (v5563 << 0x3c)
  t184 = (v5546 | v5565)
  t185 = (v5281 - v5572)
  t186 = (v5579 * v5112)
  t187 = (v5587 + v5572)
  t188 = (v5610 | v3826)
  t189 = (v5619 | v5612)
  t190 = (v5621 | v4830)
  t191 = (v5112 * v3554)
  t192 = (v5756 + v5758)
  t193 = (v5752 + v5760)
  t194 = (v5787 + v3912)
  t195 = (v5799 - v5758)
  t196 = (v5814 * v5789)
  t197 = (v5806 - v5816)
  t198 = (v5828 + v5820)
  t199 = (v5838 - v5816)
  t200 = (v5816 + v5760)
  t201 = (v5840 - v5856)
  t202 = (v5848 + v5856)
  t203 = (v5899 - v5901)
  t204 = (v5901 + v4716)
  t205 = (v5921 + v5919)
  t206 = (v5923 + v5933)
  t207 = (v5956 * v5958)
  t208 = (v5964 * v5958)
  t209 = (v5970 + v5966)
  t210 = (v5966 - v5980)
  t211 = (v5992 + v5984)
  t212 = (v5994 * v4197)
  t213 = (v5984 - v6002)
  t214 = (v6014 + v6006)
  t215 = (v6006 - v6024)
  t216 = (v6036 + v6028)
  t217 = (v5960 + v3229)
  t218 = (v6050 + v5980)
  t219 = (v6058 + v6002)
  t220 = (v6066 + v6024)
  t221 = (v6090 + v6082)
  t222 = (v6092 + v5426)
  t223 = extract<63:56>(v2048)
  t224 = extract<55:48>(v2048)
  t225 = extract<47:40>(v2048)
  t226 = extract<39:32>(v2048)
  t227 = extract<31:24>(v2048)
  t228 = extract<23:16>(v2048)
  t229 = extract<15:8>(v2048)
  t230 = extract<63:56>(v2050)
  t231 = extract<55:48>(v2050)
  t232 = extract<47:40>(v2050)
  t233 = extract<39:32>(v2050)
  t234 = extract<31:24>(v2050)
  t235 = extract<23:16>(v2050)
  t236 = extract<15:8>(v2050)
  t237 = extract<63:56>(v2054)
  t238 = extract<55:48>(v2054)
  t239 = extract<47:40>(v2054)
  t240 = extract<39:32>(v2054)
  t241 = extract<31:24>(v2054)
  t242 = extract<23:16>(v2054)
  t243 = extract<15:8>(v2054)
  t244 = extract<63:56>(v2058)
  t245 = extract<55:48>(v2058)
  t246 = extract<47:40>(v2058)
  t247 = extract<39:32>(v2058)
  t248 = extract<31:24>(v2058)
  t249 = extract<23:16>(v2058)
  t250 = extract<15:8>(v2058)
  t251 = extract<63:56>(v2056)
  t252 = extract<55:48>(v2056)
  t253 = extract<47:40>(v2056)
  t254 = extract<39:32>(v2056)
  t255 = extract<31:24>(v2056)
  t256 = extract<23:16>(v2056)
  t257 = extract<15:8>(v2056)
  t258 = extract<63:56>(v2051)
  t259 = extract<55:48>(v2051)
  t260 = extract<47:40>(v2051)
  t261 = extract<39:32>(v2051)
  t262 = extract<31:24>(v2051)
  t263 = extract<23:16>(v2051)
  t264 = extract<15:8>(v2051)
  t265 = extract<63:56>(v2053)
  t266 = extract<55:48>(v2053)
  t267 = extract<47:40>(v2053)
  t268 = extract<39:32>(v2053)
  t269 = extract<31:24>(v2053)
  t270 = extract<23:16>(v2053)
  t271 = extract<15:8>(v2053)
  t272 = extract<63:56>(v2055)
  t273 = extract<55:48>(v2055)
  t274 = extract<47:40>(v2055)
  t275 = extract<39:32>(v2055)
  t276 = extract<31:24>(v2055)
  t277 = extract<23:16>(v2055)
  t278 = extract<15:8>(v2055)
  t279 = extract<63:56>(v2057)
  t280 = extract<55:48>(v2057)
  t281 = extract<47:40>(v2057)
  t282 = extract<39:32>(v2057)
  t283 = extract<31:24>(v2057)
  t284 = extract<23:16>(v2057)
  t285 = extract<15:8>(v2057)
  t286 = extract<63:56>(v2403)
  t287 = extract<55:48>(v2403)
  t288 = extract<47:40>(v2403)
  t289 = extract<39:32>(v2403)
  t290 = extract<31:24>(v2403)
  t291 = extract<23:16>(v2403)
  t292 = extract<15:8>(v2403)
  t293 = extract<63:56>(v2059)
  t294 = extract<55:48>(v2059)
  t295 = extract<47:40>(v2059)
  t296 = extract<39:32>(v2059)
  t297 = extract<31:24>(v2059)
  t298 = extract<23:16>(v2059)
  t299 = extract<15:8>(v2059)
  t300 = extract<63:56>(v2049)
  t301 = extract<55:48>(v2049)
  t302 = extract<47:40>(v2049)
  t303 = extract<39:32>(v2049)
  t304 = extract<31:24>(v2049)
  t305 = extract<23:16>(v2049)
  t306 = extract<15:8>(v2049)
  t307 = extract<63:56>(v3512)
  t308 = extract<55:48>(v3512)
  t309 = extract<47:40>(v3512)
  t310 = extract<39:32>(v3512)
  t311 = extract<31:24>(v3512)
  t312 = extract<23:16>(v3512)
  t313 = extract<15:8>(v3512)
  t314 = extract<63:56>(v3533)
  t315 = extract<55:48>(v3533)
  t316 = extract<47:40>(v3533)
  t317 = extract<39:32>(v3533)
  t318 = extract<31:24>(v3533)
  t319 = extract<23:16>(v3533)
  t320 = extract<15:8>(v3533)
  t321 = extract<63:56>(v3554)
  t322 = extract<55:48>(v3554)
  t323 = extract<47:40>(v3554)
  t324 = extract<39:32>(v3554)
  t325 = extract<31:24>(v3554)
  t326 = extract<23:16>(v3554)
  t327 = extract<15:8>(v3554)
  t328 = extract<63:56>(v3573)
  t329 = extract<55:48>(v3573)
  t330 = extract<47:40>(v3573)
  t331 = extract<39:32>(v3573)
  t332 = extract<31:24>(v3573)
  t333 = extract<23:16>(v3573)
  t334 = extract<15:8>(v3573)
  t335 = extract<63:56>(v3401)
  t336 = extract<55:48>(v3401)
  t337 = extract<47:40>(v3401)
  t338 = extract<39:32>(v3401)
  t339 = extract<31:24>(v3401)
  t340 = extract<23:16>(v3401)
  t341 = extract<15:8>(v3401)
  t342 = (v3802 - v3809)
  t343 = (extract<31:0>(v3841) & extract<31:0>(v3749))
  t344 = extract<63:56>(v3844)
  t345 = extract<55:48>(v3844)
  t346 = extract<47:40>(v3844)
  t347 = extract<39:32>(v3844)
  t348 = extract<31:24>(v3843)
  t349 = extract<23:16>(v3843)
  t350 = extract<15:8>(v3843)
  t351 = extract<63:56>(v3912)
  t352 = extract<55:48>(v3912)
  t353 = extract<47:40>(v3912)
  t354 = extract<39:32>(v3912)
  t355 = extract<31:24>(v3912)
  t356 = extract<23:16>(v3912)
  t357 = extract<15:8>(v3912)
  t358 = (v4171 - v4178)
  t359 = (0x1 & ((v4098 == 1) ? 0x1 : 0x0))
  t360 = zext<?>(v4192)
  t361 = (extract<31:0>(v4190) & v4193)
  t362 = extract<63:56>(v4197)
  t363 = extract<55:48>(v4197)
  t364 = extract<47:40>(v4197)
  t365 = extract<39:32>(v4197)
  t366 = extract<31:24>(v4196)
  t367 = extract<23:16>(v4196)
  t368 = extract<15:8>(v4196)
  t369 = extract<31:0>(v4782)
  t370 = (v4784 >> 0x3)
  t371 = extract<63:56>(v4799)
  t372 = extract<55:48>(v4799)
  t373 = extract<47:40>(v4799)
  t374 = extract<39:32>(v4799)
  t375 = extract<31:24>(v4799)
  t376 = extract<23:16>(v4799)
  t377 = extract<15:8>(v4799)
  t378 = extract<63:56>(v4830)
  t379 = extract<55:48>(v4830)
  t380 = extract<47:40>(v4830)
  t381 = extract<39:32>(v4830)
  t382 = extract<31:24>(v4830)
  t383 = extract<23:16>(v4830)
  t384 = extract<15:8>(v4830)
  t385 = extract<63:56>(v4861)
  t386 = extract<55:48>(v4861)
  t387 = extract<47:40>(v4861)
  t388 = extract<39:32>(v4861)
  t389 = extract<31:24>(v4861)
  t390 = extract<23:16>(v4861)
  t391 = extract<15:8>(v4861)
  t392 = extract<63:56>(v5123)
  t393 = extract<55:48>(v5123)
  t394 = extract<47:40>(v5123)
  t395 = extract<39:32>(v5123)
  t396 = extract<31:24>(v5123)
  t397 = extract<23:16>(v5123)
  t398 = extract<15:8>(v5123)
  t399 = extract<31:0>(v5142)
  t400 = (v5159 & 0xc0fcc9e)
  t401 = (v5162 + v5162)
  t402 = extract<31:0>((v5142 + v5157))
  t403 = (v5179 & 0x3fffffff)
  t404 = -(v5170)
  t405 = extract<31:0>((v5142 + v5193))
  t406 = (v5201 + 0xc0fcc9e)
  t407 = (v5204 & 0x3fffffff)
  t408 = (extract<31:0>(v5232) & 0x2c42b6f4)
  t409 = (v5184 - 0xc0fcc9e)
  t410 = (v5213 - v5184)
  t411 = (extract<31:0>(v5223) + extract<31:0>(v5262))
  t412 = extract<31:0>((v5299 + v5307))
  t413 = (v5309 & 0x3fffffff)
  t414 = (v5309 - v5239)
  t415 = (v5322 - extract<31:0>(v5279))
  t416 = (0x3fffffff & v5331)
  t417 = (v5314 - 0x36215b7a)
  t418 = (v5298 & 0x3fffffff)
  t419 = (v5340 - v5314)
  t420 = extract<63:56>(v5426)
  t421 = extract<55:48>(v5426)
  t422 = extract<47:40>(v5426)
  t423 = extract<39:32>(v5426)
  t424 = extract<31:24>(v5426)
  t425 = extract<23:16>(v5426)
  t426 = extract<15:8>(v5426)
  t427 = extract<63:56>(v4949)
  t428 = extract<55:48>(v4949)
  t429 = extract<47:40>(v4949)
  t430 = extract<39:32>(v4949)
  t431 = extract<31:24>(v4949)
  t432 = extract<23:16>(v4949)
  t433 = extract<15:8>(v4949)
  t434 = extract<63:56>(v5083)
  t435 = extract<55:48>(v5083)
  t436 = extract<47:40>(v5083)
  t437 = extract<39:32>(v5083)
  t438 = extract<31:24>(v5083)
  t439 = extract<23:16>(v5083)
  t440 = extract<15:8>(v5083)
  t441 = extract<63:56>(v5463)
  t442 = extract<55:48>(v5463)
  t443 = extract<47:40>(v5463)
  t444 = extract<39:32>(v5463)
  t445 = extract<31:24>(v5463)
  t446 = extract<23:16>(v5463)
  t447 = extract<15:8>(v5463)
  t448 = (v5239 | extract<31:0>(v5279))
  t449 = -(v5480)
  t450 = (v5488 & 0x3fffffff)
  t451 = (((((((v5256 == 1) ? 0x1 : 0x0) & ((v5400 == 1) ? 0x1 : 0x0)) | ((v5387 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5364)) - ((((((~(v5273) & ~(v5277)) == 1) ? 0x1 : 0x0) & ((v5502 == 1) ? 0x1 : 0x0)) | (((~(v5420) & ~(v5424)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5371) & 0xb))) + 0x5)
  t452 = zext<?>(v5561)
  t453 = extract<63:56>(v5591)
  t454 = extract<55:48>(v5591)
  t455 = extract<47:40>(v5591)
  t456 = extract<39:32>(v5591)
  t457 = extract<31:24>(v5591)
  t458 = extract<23:16>(v5591)
  t459 = extract<15:8>(v5591)
  t460 = extract<63:56>(v5768)
  t461 = extract<55:48>(v5768)
  t462 = extract<47:40>(v5768)
  t463 = extract<39:32>(v5768)
  t464 = extract<31:24>(v5768)
  t465 = extract<23:16>(v5768)
  t466 = extract<15:8>(v5768)
  t467 = extract<63:56>(v5880)
  t468 = extract<55:48>(v5880)
  t469 = extract<47:40>(v5880)
  t470 = extract<39:32>(v5880)
  t471 = extract<31:24>(v5880)
  t472 = extract<23:16>(v5880)
  t473 = extract<15:8>(v5880)
  t474 = extract<63:56>(v5937)
  t475 = extract<55:48>(v5937)
  t476 = extract<47:40>(v5937)
  t477 = extract<39:32>(v5937)
  t478 = extract<31:24>(v5937)
  t479 = extract<23:16>(v5937)
  t480 = extract<15:8>(v5937)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141e51710: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d078e9: mov rbp, rsp
    rbp = v2796;

    // 0x140d078f3: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140d078fb: mov r15, qword ptr [r12 + 0x1a8]
    r15 = v2757;

    // 0x140d07924: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x140d07946: imul rdx, r8
    rdx = v2872;

    // 0x140d0797e: imul rsi, r9
    rsi = v2930;

    // 0x140d07982: mov r14, r9
    r14 = v2901;

    // 0x140d079ac: mov r9, rdi
    r9 = v2850;

    // 0x140d079bd: mov rax, rdi
    rax = v2999;

    // 0x140d079c3: mov rcx, rax
    rcx = v3010;

    // 0x140d079e7: mov rax, rsi
    rax = v2990;

    // 0x140d079ef: add rax, rcx
    rax = v3015;

    // 0x140d07a01: mov rdi, rax
    rdi = v3080;

    // 0x140d07a07: add rdi, rdi
    rdi = v3107;

    // 0x140d07a0a: lea rcx, [rax + rsi]
    rcx = v3103;

    // 0x140d07a0e: mov r9, rcx
    r9 = v3122;

    // 0x140d07a11: sub rcx, rdi
    rcx = v3122;

    // 0x140d07a17: mov rdi, rax
    rdi = v3080;

    // 0x140d07a43: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x140d07a4e: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140d07a76: mov rax, rdi
    rax = v3265;

    // 0x140d07a96: mov r9, rax
    r9 = v3313;

    // 0x140d07aa3: mov rdi, r11
    rdi = v3211;

    // 0x140d07aa6: xor rdi, rsi
    rdi = t1;

    // 0x140d07aa9: imul rdi, rsi
    rdi = t2;

    // 0x140d07aad: mov rcx, rdi
    rcx = v3334;

    // 0x140d07ab0: shr rcx, 0x3c
    rcx = t3;

    // 0x140d07ab4: mov rax, rdi
    rax = v3334;

    // 0x140d07ab7: shr rax, 0x20
    rax = t4;

    // 0x140d07abb: shr rax, cl
    rax = t5;

    // 0x140d07abe: imul rdx, r14
    rdx = v3303;

    // 0x140d07ac9: xor rax, rdi
    rax = t6;

    // 0x140d07acc: imul rax, rsi
    rax = t7;

    // 0x140d07ada: mov rsi, r11
    rsi = v3211;

    // 0x140d07add: mov rbx, r11
    rbx = v3211;

    // 0x140d07ae0: xor rsi, rdx
    rsi = t8;

    // 0x140d07ae3: imul rsi, rdx
    rsi = t9;

    // 0x140d07ae7: mov rcx, rsi
    rcx = v3410;

    // 0x140d07aea: shr rcx, 0x3c
    rcx = t10;

    // 0x140d07aee: mov r10, rsi
    r10 = v3410;

    // 0x140d07af1: shr r10, 0x20
    r10 = t11;

    // 0x140d07af5: shr r10, cl
    r10 = t12;

    // 0x140d07b02: mov r9, r11
    r9 = v3211;

    // 0x140d07b05: xor r9, rdi
    r9 = t13;

    // 0x140d07b08: imul r9, rdi
    r9 = t14;

    // 0x140d07b0c: mov rcx, r9
    rcx = v3450;

    // 0x140d07b0f: shr rcx, 0x3c
    rcx = t15;

    // 0x140d07b13: mov r11, r9
    r11 = v3450;

    // 0x140d07b16: shr r11, 0x20
    r11 = t16;

    // 0x140d07b1a: shr r11, cl
    r11 = t17;

    // 0x140d07b1d: mov rcx, r10
    rcx = v3432;

    // 0x140d07b20: xor rcx, rsi
    rcx = t18;

    // 0x140d07b23: imul rcx, rdx
    rcx = t19;

    // 0x140d07b27: xor r11, r9
    r11 = t20;

    // 0x140d07b2a: imul r11, rdi
    r11 = t21;

    // 0x140d07b3b: add rsi, qword ptr [r12 + 0x120]
    rsi = t22;

    // 0x140d07b54: sub rdx, rsi
    rdx = t23;

    // 0x140d07b5e: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x140d07b66: add rsi, rdx
    rsi = t24;

    // 0x140d07b70: xor rcx, rax
    rcx = t25;

    // 0x140d07b84: add r10, rcx
    r10 = t26;

    // 0x140d07b87: xor r11, rax
    r11 = t27;

    // 0x140d07b96: xor rsi, r11
    rsi = t28;

    // 0x140d07b99: setne cl
    rcx = t29;

    // 0x140d07bb1: mov rdi, rbx
    rdi = v3401;

    // 0x140d07bb4: xor rdi, rdx
    rdi = t30;

    // 0x140d07bb7: imul rdi, rdx
    rdi = t31;

    // 0x140d07bbb: mov rcx, rdi
    rcx = v3659;

    // 0x140d07bbe: shr rcx, 0x3c
    rcx = t32;

    // 0x140d07bc2: mov r9, rdi
    r9 = v3659;

    // 0x140d07bc5: shr r9, 0x20
    r9 = t33;

    // 0x140d07bc9: shr r9, cl
    r9 = t34;

    // 0x140d07bcc: xor r9, rdi
    r9 = t35;

    // 0x140d07bcf: imul r9, rdx
    r9 = t36;

    // 0x140d07bd3: xor r9, rax
    r9 = t37;

    // 0x140d07be2: xor rcx, r9
    rcx = t38;

    // 0x140d07be5: setne dl
    rdx = t39;

    // 0x140d07bee: or rcx, rsi
    rcx = t40;

    // 0x140d07bf1: sete dl
    rdx = t41;

    // 0x140d07bfe: mov rdi, rbx
    rdi = v3401;

    // 0x140d07c01: xor rdi, rsi
    rdi = t42;

    // 0x140d07c04: imul rdi, rsi
    rdi = t43;

    // 0x140d07c08: mov rcx, rdi
    rcx = v3762;

    // 0x140d07c0b: shr rcx, 0x3c
    rcx = t44;

    // 0x140d07c0f: mov r9, rdi
    r9 = v3762;

    // 0x140d07c12: shr r9, 0x20
    r9 = t45;

    // 0x140d07c16: shr r9, cl
    r9 = t46;

    // 0x140d07c19: xor r9, rdi
    r9 = t47;

    // 0x140d07c1c: imul r9, rsi
    r9 = t48;

    // 0x140d07c20: xor r9, rax
    r9 = t49;

    // 0x140d07c32: setne cl
    rcx = t50;

    // 0x140d07c3e: sete al
    rax = t51;

    // 0x140d07c41: and eax, edx
    rax = t52;

    // 0x140d07c43: mov rbx, rax
    rbx = v3844;

    // 0x140d07c4a: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140d07c5c: mov rsi, rax
    rsi = v3864;

    // 0x140d07c5f: mov rdi, rax
    rdi = v3864;

    // 0x140d07c62: xor rsi, rdx
    rsi = t53;

    // 0x140d07c65: imul rsi, rdx
    rsi = t54;

    // 0x140d07c69: mov rcx, rsi
    rcx = v3879;

    // 0x140d07c6c: shr rcx, 0x3c
    rcx = t55;

    // 0x140d07c70: mov rax, rsi
    rax = v3879;

    // 0x140d07c73: shr rax, 0x20
    rax = t56;

    // 0x140d07c77: shr rax, cl
    rax = t57;

    // 0x140d07c84: mov r11, rdi
    r11 = v3870;

    // 0x140d07c87: mov r14, rdi
    r14 = v3870;

    // 0x140d07c8a: xor r11, r9
    r11 = t58;

    // 0x140d07c8d: imul r11, r9
    r11 = t59;

    // 0x140d07c91: mov rcx, r11
    rcx = v3921;

    // 0x140d07c94: shr rcx, 0x3c
    rcx = t60;

    // 0x140d07c98: mov rdi, r11
    rdi = v3921;

    // 0x140d07c9b: shr rdi, 0x20
    rdi = t61;

    // 0x140d07c9f: shr rdi, cl
    rdi = t62;

    // 0x140d07ca2: xor rax, rsi
    rax = t63;

    // 0x140d07ca5: imul rax, rdx
    rax = t64;

    // 0x140d07ca9: xor rdi, r11
    rdi = t65;

    // 0x140d07cac: imul rdi, r9
    rdi = t66;

    // 0x140d07cb0: xor rax, rdi
    rax = t67;

    // 0x140d07cbd: xor rdx, rax
    rdx = t68;

    // 0x140d07cca: mov rsi, r14
    rsi = v3912;

    // 0x140d07ccd: xor rsi, rax
    rsi = t69;

    // 0x140d07cd0: imul rsi, rax
    rsi = t70;

    // 0x140d07cd4: mov rcx, rsi
    rcx = v3999;

    // 0x140d07cd7: shr rcx, 0x3c
    rcx = t71;

    // 0x140d07cdb: mov r9, rsi
    r9 = v3999;

    // 0x140d07cde: shr r9, 0x20
    r9 = t72;

    // 0x140d07ce2: shr r9, cl
    r9 = t73;

    // 0x140d07ce5: xor r9, rsi
    r9 = t74;

    // 0x140d07ce8: imul r9, rax
    r9 = t75;

    // 0x140d07cec: xor r9, rdi
    r9 = t76;

    // 0x140d07cf9: xor rcx, r9
    rcx = t77;

    // 0x140d07cfc: imul r10, rbx
    r10 = t78;

    // 0x140d07d14: sub rax, r10
    rax = t79;

    // 0x140d07d17: imul rax, rsi
    rax = v4081;

    // 0x140d07d1b: or rcx, rdx
    rcx = t80;

    // 0x140d07d1e: sete dl
    rdx = t81;

    // 0x140d07d2b: mov r9, r14
    r9 = v3912;

    // 0x140d07d32: xor r9, rsi
    r9 = t82;

    // 0x140d07d35: imul r9, rsi
    r9 = t83;

    // 0x140d07d39: mov rcx, r9
    rcx = v4124;

    // 0x140d07d3c: shr rcx, 0x3c
    rcx = t84;

    // 0x140d07d40: mov r11, r9
    r11 = v4124;

    // 0x140d07d43: shr r11, 0x20
    r11 = t85;

    // 0x140d07d47: shr r11, cl
    r11 = t86;

    // 0x140d07d4a: xor r11, r9
    r11 = t87;

    // 0x140d07d4d: imul r11, rsi
    r11 = t88;

    // 0x140d07d51: and r8b, dl
    r8 = t89;

    // 0x140d07d54: xor r11, rdi
    r11 = t90;

    // 0x140d07d69: sete dl
    rdx = t91;

    // 0x140d07d6c: movzx ecx, r8b
    rcx = t92;

    // 0x140d07d70: and edx, ecx
    rdx = t93;

    // 0x140d07d72: mov r9, rdx
    r9 = v4197;

    // 0x140d07d83: mov rsi, r14
    rsi = v3912;

    // 0x140d07d86: xor rsi, rdx
    rsi = t94;

    // 0x140d07d89: imul rsi, rdx
    rsi = t95;

    // 0x140d07d8d: mov rcx, rsi
    rcx = v4228;

    // 0x140d07d90: shr rcx, 0x3c
    rcx = t96;

    // 0x140d07d94: mov r8, rsi
    r8 = v4228;

    // 0x140d07d97: shr r8, 0x20
    r8 = t97;

    // 0x140d07d9b: shr r8, cl
    r8 = t98;

    // 0x140d07d9e: xor r8, rsi
    r8 = t99;

    // 0x140d07da1: imul r8, rdx
    r8 = t100;

    // 0x140d07da5: xor r8, rdi
    r8 = t101;

    // 0x140d07da8: add rax, r10
    rax = t102;

    // 0x140d07dab: sub r8, rax
    r8 = t103;

    // 0x140d07db8: add rdi, r8
    rdi = t104;

    // 0x140d07dbb: imul rdi, r9
    rdi = t105;

    // 0x140d07dc9: sub r10, rax
    r10 = t106;

    // 0x140d07dcc: sub r10, rdi
    r10 = t107;

    // 0x140d07dde: mov r9, r11
    r9 = v4323;

    // 0x140d07de8: mov rcx, r9
    rcx = v4336;

    // 0x140d07def: mov r8, r9
    r8 = v4336;

    // 0x140d07e03: mov r14, r11
    r14 = v4323;

    // 0x140d07e0d: mov rcx, r14
    rcx = v4376;

    // 0x140d07e14: mov rdx, r14
    rdx = v4376;

    // 0x140d07e46: mov r9, r11
    r9 = v4323;

    // 0x140d07e50: mov rcx, r9
    rcx = v4454;

    // 0x140d07e57: mov rbx, r9
    rbx = v4454;

    // 0x140d07e82: mov rbx, r11
    rbx = v4323;

    // 0x140d07e8c: mov rcx, rbx
    rcx = v4521;

    // 0x140d07e93: mov r14, rbx
    r14 = v4521;

    // 0x140d07eb7: mov r9, qword ptr [rbp - 8]
    r9 = v2901;

    // 0x140d07ec4: imul r10, rsi
    r10 = v4315;

    // 0x140d07ec8: mov r14, rsi
    r14 = v4595;

    // 0x140d07ee4: mov rcx, r11
    rcx = v4628;

    // 0x140d07eeb: mov r8, r11
    r8 = v4628;

    // 0x140d07f02: sub r8, rax
    r8 = t108;

    // 0x140d07f05: sub r8, rdi
    r8 = t109;

    // 0x140d07f08: sub r8, r10
    r8 = t110;

    // 0x140d07f15: add rdx, r8
    rdx = t111;

    // 0x140d07f18: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140d07f20: add rax, rcx
    rax = t112;

    // 0x140d07f23: add rax, rdi
    rax = t113;

    // 0x140d07f26: add rax, r10
    rax = t114;

    // 0x140d07f33: add rcx, rax
    rcx = t115;

    // 0x140d07f36: mov rsi, rcx
    rsi = v4755;

    // 0x140d07f42: mov r9, qword ptr [rbp - 0x10]
    r9 = v3401;

    // 0x140d07f46: mov eax, r9d
    rax = t116;

    // 0x140d07f49: shr eax, cl
    rax = t117;

    // 0x140d07f4f: add rsi, rdx
    rsi = v4763;

    // 0x140d07f56: mov r11, qword ptr [r12 + 8]
    r11 = v2048;

    // 0x140d07f5b: sub r11, rax
    r11 = t118;

    // 0x140d07f5e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4197;

    // 0x140d07f62: or rdx, qword ptr [rbp - 0x20]
    rdx = t119;

    // 0x140d07f6a: or rdx, qword ptr [rbp - 0x28]
    rdx = t120;

    // 0x140d07f6e: mov rcx, r11
    rcx = v4820;

    // 0x140d07f71: imul rcx, rdx
    rcx = t121;

    // 0x140d07f75: mov r10, rdx
    r10 = v4848;

    // 0x140d07f89: sub rdx, rax
    rdx = t122;

    // 0x140d07f8c: sub rdx, rcx
    rdx = t123;

    // 0x140d07f99: add rsi, rdx
    rsi = t124;

    // 0x140d07f9c: sub r11, rcx
    r11 = t125;

    // 0x140d07f9f: add rcx, rax
    rcx = t126;

    // 0x140d07fa2: imul rsi, r14
    rsi = v4901;

    // 0x140d07fa6: add rcx, rsi
    rcx = t127;

    // 0x140d07fa9: sub r11, rsi
    r11 = t128;

    // 0x140d07fb0: add r11, rcx
    r11 = v4929;

    // 0x140d07fb3: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x140d07fb8: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140d07fc0: sub r8, rcx
    r8 = t129;

    // 0x140d07fc7: mov rdx, r10
    rdx = v4861;

    // 0x140d07fca: imul rdx, r8
    rdx = t130;

    // 0x140d07fdb: sub rsi, rcx
    rsi = t131;

    // 0x140d07fde: sub rsi, rdx
    rsi = t132;

    // 0x140d07feb: add rdi, rsi
    rdi = t133;

    // 0x140d07fee: add rcx, rdx
    rcx = t134;

    // 0x140d07ff1: sub r8, rdx
    r8 = t135;

    // 0x140d07ff8: imul rdi, r14
    rdi = v5013;

    // 0x140d07ffc: add rcx, rdi
    rcx = t136;

    // 0x140d07fff: sub r8, rdi
    r8 = t137;

    // 0x140d0800a: add r8, rcx
    r8 = v5052;

    // 0x140d0800d: mov rcx, r9
    rcx = v4782;

    // 0x140d08010: sub rcx, rax
    rcx = t138;

    // 0x140d08013: mov rdx, r12
    rdx = v2673;

    // 0x140d08016: mov r12, r14
    r12 = v4601;

    // 0x140d08019: or r12, rbx
    r12 = v5103;

    // 0x140d0801c: or r12, r10
    r12 = t139;

    // 0x140d0801f: imul rcx, r12
    rcx = t140;

    // 0x140d08023: add rcx, rax
    rcx = t141;

    // 0x140d0802a: mov rsi, qword ptr [rdx + 0x88]
    rsi = v2058;

    // 0x140d08031: mov r10, rdx
    r10 = v5101;

    // 0x140d0803d: mov eax, esi
    rax = t142;

    // 0x140d0803f: and eax, ecx
    rax = t143;

    // 0x140d08041: add eax, eax
    rax = t144;

    // 0x140d08043: lea ebx, [rsi + rcx]
    rbx = t145;

    // 0x140d0804c: and ebx, r9d
    rbx = t146;

    // 0x140d0804f: neg eax
    rax = t147;

    // 0x140d08051: lea r15d, [rsi + rax]
    r15 = t148;

    // 0x140d08055: add r15d, 0xc0fcc9e
    r15 = t149;

    // 0x140d0805c: and r15d, r9d
    r15 = t150;

    // 0x140d0805f: mov rdi, rsi
    rdi = v5142;

    // 0x140d08062: shr rdi, 0x1e
    rdi = t151;

    // 0x140d08066: mov rdx, rsi
    rdx = v5142;

    // 0x140d08069: shr rdx, 0x1d
    rdx = t152;

    // 0x140d0806d: and edx, 0x2c42b6f4
    rdx = t153;

    // 0x140d08077: setb al
    rax = t154;

    // 0x140d0807f: seta cl
    rcx = t155;

    // 0x140d08082: mov r10, qword ptr [r10 + 0xe8]
    r10 = v2051;

    // 0x140d08093: mov r14, qword ptr [rbp - 0x78]
    r14 = v3367;

    // 0x140d0809b: add edi, eax
    rdi = t156;

    // 0x140d080a3: lea r13d, [rdi + r14]
    r13 = t157;

    // 0x140d080a7: mov ebx, r13d
    rbx = t157;

    // 0x140d080aa: and ebx, r9d
    rbx = t158;

    // 0x140d080ad: sub r13d, edx
    r13 = t159;

    // 0x140d080b0: sub r13d, ecx
    r13 = t160;

    // 0x140d080b3: and r9d, r13d
    r9 = t161;

    // 0x140d080b6: shl r13, 0x1e
    r13 = t162;

    // 0x140d080ba: or r15, r13
    r15 = t163;

    // 0x140d080bd: mov r13, rsi
    r13 = v5142;

    // 0x140d080c0: shr r13, 0x3c
    r13 = t164;

    // 0x140d080c4: shr rsi, 0x3b
    rsi = t165;

    // 0x140d080c8: and sil, 0xb
    rsi = t166;

    // 0x140d080cf: setb r14b
    r14 = t167;

    // 0x140d080d9: sete dil
    rdi = t168;

    // 0x140d080dd: and al, dil
    rax = t169;

    // 0x140d080e0: or al, r14b
    rax = t170;

    // 0x140d080e6: mov r9, qword ptr [rbp - 0x38]
    r9 = v4799;

    // 0x140d080ea: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5101;

    // 0x140d080f9: mov r8, qword ptr [rbp - 0x10]
    r8 = v5123;

    // 0x140d08101: mov r11, rdi
    r11 = v5428;

    // 0x140d08104: seta bl
    rbx = t171;

    // 0x140d08107: or edx, ecx
    rdx = t172;

    // 0x140d08109: neg edx
    rdx = t173;

    // 0x140d08111: sete dl
    rdx = t174;

    // 0x140d08114: and cl, dl
    rcx = t175;

    // 0x140d08116: or cl, bl
    rcx = t176;

    // 0x140d08118: add cl, sil
    rcx = t177;

    // 0x140d0811b: add al, r13b
    rax = t178;

    // 0x140d0811e: sub al, cl
    rax = t179;

    // 0x140d0812a: and rcx, r15
    rcx = t180;

    // 0x140d0812d: add al, 5
    rax = t181;

    // 0x140d0812f: movzx eax, al
    rax = t182;

    // 0x140d08132: shl rax, 0x3c
    rax = t183;

    // 0x140d08136: or rcx, rax
    rcx = t184;

    // 0x140d08139: sub r10, rcx
    r10 = t185;

    // 0x140d0813c: imul r10, r12
    r10 = t186;

    // 0x140d08140: add r10, rcx
    r10 = t187;

    // 0x140d0814a: mov rax, qword ptr [rbp - 0x88]
    rax = v3624;

    // 0x140d08151: or rax, qword ptr [rbp - 0x70]
    rax = t188;

    // 0x140d08155: mov r8, qword ptr [rbp - 0x80]
    r8 = v3722;

    // 0x140d08159: or r8, rax
    r8 = t189;

    // 0x140d0815c: or r8, qword ptr [rbp - 0x58]
    r8 = t190;

    // 0x140d0816e: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2997;

    // 0x140d08187: mov rax, r8
    rax = v5645;

    // 0x140d0818e: add rax, rdx
    rax = v5641;

    // 0x140d08199: mov rdx, rdi
    rdx = v5639;

    // 0x140d081a0: add rcx, qword ptr [rbp - 0xb0]
    rcx = v3265;

    // 0x140d081ab: add rcx, r8
    rcx = v5677;

    // 0x140d081ae: add rdx, r8
    rdx = v5665;

    // 0x140d081b1: mov r8, qword ptr [rbp - 0x40]
    r8 = v4601;

    // 0x140d081b5: imul rcx, r8
    rcx = v5689;

    // 0x140d081b9: add rax, rcx
    rax = v5707;

    // 0x140d081bf: mov r10, qword ptr [rbp - 0x48]
    r10 = v4657;

    // 0x140d081c7: add rdx, rax
    rdx = v5711;

    // 0x140d081d1: imul r12, qword ptr [rbp - 0x90]
    r12 = t191;

    // 0x140d081e3: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3512;

    // 0x140d081ea: add rax, rdx
    rax = t192;

    // 0x140d081ed: add r12, rax
    r12 = t193;

    // 0x140d081f7: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3533;

    // 0x140d081fe: add rsi, qword ptr [rbp - 0x68]
    rsi = t194;

    // 0x140d08210: sub rcx, rdx
    rcx = t195;

    // 0x140d08213: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4861;

    // 0x140d08217: imul rdi, rsi
    rdi = t196;

    // 0x140d0821b: sub rcx, rdi
    rcx = t197;

    // 0x140d08228: add rdx, rcx
    rdx = t198;

    // 0x140d0822b: mov rcx, rsi
    rcx = v5789;

    // 0x140d0822e: sub rcx, rdi
    rcx = t199;

    // 0x140d08231: add rdi, rax
    rdi = t200;

    // 0x140d08234: imul rdx, r8
    rdx = v5830;

    // 0x140d08238: sub rcx, rdx
    rcx = t201;

    // 0x140d0823b: add rdi, rdx
    rdi = t202;

    // 0x140d08242: add rdi, rcx
    rdi = v5868;

    // 0x140d08256: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3573;

    // 0x140d0825d: sub rax, rcx
    rax = t203;

    // 0x140d08260: add rcx, qword ptr [rbp - 8]
    rcx = t204;

    // 0x140d08264: mov rdx, rcx
    rdx = v5911;

    // 0x140d08271: add rcx, rdx
    rcx = t205;

    // 0x140d08274: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4061;

    // 0x140d08278: imul rax, rsi
    rax = v5903;

    // 0x140d0827c: add rcx, rax
    rcx = t206;

    // 0x140d08290: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3844;

    // 0x140d08294: imul rax, rcx
    rax = t207;

    // 0x140d082a2: imul rdx, rcx
    rdx = t208;

    // 0x140d082b0: add rcx, rdx
    rcx = t209;

    // 0x140d082b3: imul rcx, rsi
    rcx = v5972;

    // 0x140d082b7: sub rdx, rcx
    rdx = t210;

    // 0x140d082c4: add rsi, rdx
    rsi = t211;

    // 0x140d082c7: imul rsi, qword ptr [rbp - 0x18]
    rsi = t212;

    // 0x140d082cc: sub rdx, rsi
    rdx = t213;

    // 0x140d082d9: add rdi, rdx
    rdi = t214;

    // 0x140d082dc: imul rdi, r8
    rdi = v6016;

    // 0x140d082e0: sub rdx, rdi
    rdx = t215;

    // 0x140d082ed: add r8, rdx
    r8 = t216;

    // 0x140d082f4: add rax, qword ptr [rbp - 0xc0]
    rax = t217;

    // 0x140d082fb: add rax, rcx
    rax = t218;

    // 0x140d082fe: add rax, rsi
    rax = t219;

    // 0x140d08301: add rax, rdi
    rax = t220;

    // 0x140d08304: add rax, r8
    rax = v6074;

    // 0x140d08311: add rcx, rax
    rcx = t221;

    // 0x140d08314: add rcx, r9
    rcx = t222;

    // 0x140d08317: mov r12, r11
    r12 = v5476;

    // 0x140d08321: pop rbp
    rbp = v2057;

    // 0x1404124fa: mov rsp, r12
    rsp = v6108;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4949;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5083;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5463;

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
    r9 = v5591;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5733;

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
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v5768;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5880;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14041250a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t223;
    *(uint8_t*)0x7fff001fee4e = t224;
    *(uint8_t*)0x7fff001fee4d = t225;
    *(uint8_t*)0x7fff001fee4c = t226;
    *(uint8_t*)0x7fff001fee4b = t227;
    *(uint8_t*)0x7fff001fee4a = t228;
    *(uint8_t*)0x7fff001fee49 = t229;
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
    *(uint8_t*)0x7fff001fee77 = t230;
    *(uint8_t*)0x7fff001fee76 = t231;
    *(uint8_t*)0x7fff001fee75 = t232;
    *(uint8_t*)0x7fff001fee74 = t233;
    *(uint8_t*)0x7fff001fee73 = t234;
    *(uint8_t*)0x7fff001fee72 = t235;
    *(uint8_t*)0x7fff001fee71 = t236;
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
    *(uint8_t*)0x7fff001fee97 = t237;
    *(uint8_t*)0x7fff001fee96 = t238;
    *(uint8_t*)0x7fff001fee95 = t239;
    *(uint8_t*)0x7fff001fee94 = t240;
    *(uint8_t*)0x7fff001fee93 = t241;
    *(uint8_t*)0x7fff001fee92 = t242;
    *(uint8_t*)0x7fff001fee91 = t243;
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
    *(uint8_t*)0x7fff001feecf = t244;
    *(uint8_t*)0x7fff001feece = t245;
    *(uint8_t*)0x7fff001feecd = t246;
    *(uint8_t*)0x7fff001feecc = t247;
    *(uint8_t*)0x7fff001feecb = t248;
    *(uint8_t*)0x7fff001feeca = t249;
    *(uint8_t*)0x7fff001feec9 = t250;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t251;
    *(uint8_t*)0x7fff001fee26 = t252;
    *(uint8_t*)0x7fff001fee25 = t253;
    *(uint8_t*)0x7fff001fee24 = t254;
    *(uint8_t*)0x7fff001fee23 = t255;
    *(uint8_t*)0x7fff001fee22 = t256;
    *(uint8_t*)0x7fff001fee21 = t257;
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
    *(uint8_t*)0x7fff001fef2f = t258;
    *(uint8_t*)0x7fff001fef2e = t259;
    *(uint8_t*)0x7fff001fef2d = t260;
    *(uint8_t*)0x7fff001fef2c = t261;
    *(uint8_t*)0x7fff001fef2b = t262;
    *(uint8_t*)0x7fff001fef2a = t263;
    *(uint8_t*)0x7fff001fef29 = t264;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t265;
    *(uint8_t*)0x7fff001fef3e = t266;
    *(uint8_t*)0x7fff001fef3d = t267;
    *(uint8_t*)0x7fff001fef3c = t268;
    *(uint8_t*)0x7fff001fef3b = t269;
    *(uint8_t*)0x7fff001fef3a = t270;
    *(uint8_t*)0x7fff001fef39 = t271;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t272;
    *(uint8_t*)0x7fff001fef46 = t273;
    *(uint8_t*)0x7fff001fef45 = t274;
    *(uint8_t*)0x7fff001fef44 = t275;
    *(uint8_t*)0x7fff001fef43 = t276;
    *(uint8_t*)0x7fff001fef42 = t277;
    *(uint8_t*)0x7fff001fef41 = t278;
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
    *(uint8_t*)0x7fff001fef67 = t279;
    *(uint8_t*)0x7fff001fef66 = t280;
    *(uint8_t*)0x7fff001fef65 = t281;
    *(uint8_t*)0x7fff001fef64 = t282;
    *(uint8_t*)0x7fff001fef63 = t283;
    *(uint8_t*)0x7fff001fef62 = t284;
    *(uint8_t*)0x7fff001fef61 = t285;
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
    *(uint8_t*)0x7fff001fef97 = t286;
    *(uint8_t*)0x7fff001fef96 = t287;
    *(uint8_t*)0x7fff001fef95 = t288;
    *(uint8_t*)0x7fff001fef94 = t289;
    *(uint8_t*)0x7fff001fef93 = t290;
    *(uint8_t*)0x7fff001fef92 = t291;
    *(uint8_t*)0x7fff001fef91 = t292;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t293;
    *(uint8_t*)0x7fff001fef9e = t294;
    *(uint8_t*)0x7fff001fef9d = t295;
    *(uint8_t*)0x7fff001fef9c = t296;
    *(uint8_t*)0x7fff001fef9b = t297;
    *(uint8_t*)0x7fff001fef9a = t298;
    *(uint8_t*)0x7fff001fef99 = t299;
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
    *(uint8_t*)0x7fff001fefb7 = t300;
    *(uint8_t*)0x7fff001fefb6 = t301;
    *(uint8_t*)0x7fff001fefb5 = t302;
    *(uint8_t*)0x7fff001fefb4 = t303;
    *(uint8_t*)0x7fff001fefb3 = t304;
    *(uint8_t*)0x7fff001fefb2 = t305;
    *(uint8_t*)0x7fff001fefb1 = t306;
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

    // 0x14039d6cf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141e51721: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141e5172f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141e51741: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xa2;
    *(uint8_t*)0x7fff001fefe6 = 0x33;
    *(uint8_t*)0x7fff001fefe5 = 0xef;
    *(uint8_t*)0x7fff001fefe4 = 0xf2;
    *(uint8_t*)0x7fff001fefe3 = 0xec;
    *(uint8_t*)0x7fff001fefe2 = 0xda;
    *(uint8_t*)0x7fff001fefe1 = 0xef;
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141e51756: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0xc0;
    *(uint8_t*)0x7fff001fefee = 0x5b;
    *(uint8_t*)0x7fff001fefed = 0xd0;
    *(uint8_t*)0x7fff001fefec = 0xf3;
    *(uint8_t*)0x7fff001fefeb = 0x1d;
    *(uint8_t*)0x7fff001fefea = 0xc2;
    *(uint8_t*)0x7fff001fefe9 = 0x59;
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x140d078e8: push rbp
    *(uint8_t*)0x7fff001fee37 = t279;
    *(uint8_t*)0x7fff001fee36 = t280;
    *(uint8_t*)0x7fff001fee35 = t281;
    *(uint8_t*)0x7fff001fee34 = t282;
    *(uint8_t*)0x7fff001fee33 = t283;
    *(uint8_t*)0x7fff001fee32 = t284;
    *(uint8_t*)0x7fff001fee31 = t285;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d0791d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x168325b067e183a8;

    // 0x140d07957: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x44eef8fd96f55ce;

    // 0x140d07985: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v2901;

    // 0x140d079cd: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2997;

    // 0x140d07a3b: cmp rcx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d07a48: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d07a56: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3229;

    // 0x140d07a6c: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x42;
    *(uint8_t*)0x7fff001fed86 = 0x87;
    *(uint8_t*)0x7fff001fed85 = 0x21;
    *(uint8_t*)0x7fff001fed84 = 0x64;
    *(uint8_t*)0x7fff001fed83 = 0xab;
    *(uint8_t*)0x7fff001fed82 = 0x55;
    *(uint8_t*)0x7fff001fed81 = 0x8f;
    *(uint64_t*)0x7fff001fed80 = v3265;

    // 0x140d07ac5: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x42;
    *(uint8_t*)0x7fff001fedbe = 0x87;
    *(uint8_t*)0x7fff001fedbd = 0x21;
    *(uint8_t*)0x7fff001fedbc = 0x64;
    *(uint8_t*)0x7fff001fedbb = 0xab;
    *(uint8_t*)0x7fff001fedba = 0x55;
    *(uint8_t*)0x7fff001fedb9 = 0x8f;
    *(uint64_t*)0x7fff001fedb8 = v3367;

    // 0x140d07b43: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t307;
    *(uint8_t*)0x7fff001fed9e = t308;
    *(uint8_t*)0x7fff001fed9d = t309;
    *(uint8_t*)0x7fff001fed9c = t310;
    *(uint8_t*)0x7fff001fed9b = t311;
    *(uint8_t*)0x7fff001fed9a = t312;
    *(uint8_t*)0x7fff001fed99 = t313;
    *(uint64_t*)0x7fff001fed98 = v3512;

    // 0x140d07b57: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t314;
    *(uint8_t*)0x7fff001fed96 = t315;
    *(uint8_t*)0x7fff001fed95 = t316;
    *(uint8_t*)0x7fff001fed94 = t317;
    *(uint8_t*)0x7fff001fed93 = t318;
    *(uint8_t*)0x7fff001fed92 = t319;
    *(uint8_t*)0x7fff001fed91 = t320;
    *(uint64_t*)0x7fff001fed90 = v3533;

    // 0x140d07b69: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t321;
    *(uint8_t*)0x7fff001feda6 = t322;
    *(uint8_t*)0x7fff001feda5 = t323;
    *(uint8_t*)0x7fff001feda4 = t324;
    *(uint8_t*)0x7fff001feda3 = t325;
    *(uint8_t*)0x7fff001feda2 = t326;
    *(uint8_t*)0x7fff001feda1 = t327;
    *(uint64_t*)0x7fff001feda0 = v3554;

    // 0x140d07b73: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t328;
    *(uint8_t*)0x7fff001fed8e = t329;
    *(uint8_t*)0x7fff001fed8d = t330;
    *(uint8_t*)0x7fff001fed8c = t331;
    *(uint8_t*)0x7fff001fed8b = t332;
    *(uint8_t*)0x7fff001fed8a = t333;
    *(uint8_t*)0x7fff001fed89 = t334;
    *(uint64_t*)0x7fff001fed88 = v3573;

    // 0x140d07b9c: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3624;

    // 0x140d07bad: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t335;
    *(uint8_t*)0x7fff001fee26 = t336;
    *(uint8_t*)0x7fff001fee25 = t337;
    *(uint8_t*)0x7fff001fee24 = t338;
    *(uint8_t*)0x7fff001fee23 = t339;
    *(uint8_t*)0x7fff001fee22 = t340;
    *(uint8_t*)0x7fff001fee21 = t341;
    *(uint64_t*)0x7fff001fee20 = v3401;

    // 0x140d07be8: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3722;

    // 0x140d07c2f: cmp r9, rax
    *(bytes<0>*)<sym> = t342;

    // 0x140d07c35: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3826;

    // 0x140d07c41: and eax, edx
    *(bytes<0>*)<sym> = t343;

    // 0x140d07c46: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t344;
    *(uint8_t*)0x7fff001fee0e = t345;
    *(uint8_t*)0x7fff001fee0d = t346;
    *(uint8_t*)0x7fff001fee0c = t347;
    *(uint8_t*)0x7fff001fee0b = t348;
    *(uint8_t*)0x7fff001fee0a = t349;
    *(uint8_t*)0x7fff001fee09 = t350;
    *(uint64_t*)0x7fff001fee08 = v3844;

    // 0x140d07d06: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4061;

    // 0x140d07d2e: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t351;
    *(uint8_t*)0x7fff001fedce = t352;
    *(uint8_t*)0x7fff001fedcd = t353;
    *(uint8_t*)0x7fff001fedcc = t354;
    *(uint8_t*)0x7fff001fedcb = t355;
    *(uint8_t*)0x7fff001fedca = t356;
    *(uint8_t*)0x7fff001fedc9 = t357;
    *(uint64_t*)0x7fff001fedc8 = v3912;

    // 0x140d07d61: cmp r11, rcx
    *(bytes<0>*)<sym> = t358;

    // 0x140d07d6c: movzx ecx, r8b
    *(bytes<0>*)<sym> = t359;
    *(bytes<0>*)<sym> = t360;

    // 0x140d07d70: and edx, ecx
    *(bytes<0>*)<sym> = t361;

    // 0x140d07d75: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t362;
    *(uint8_t*)0x7fff001fee1e = t363;
    *(uint8_t*)0x7fff001fee1d = t364;
    *(uint8_t*)0x7fff001fee1c = t365;
    *(uint8_t*)0x7fff001fee1b = t366;
    *(uint8_t*)0x7fff001fee1a = t367;
    *(uint8_t*)0x7fff001fee19 = t368;
    *(uint64_t*)0x7fff001fee18 = v4197;

    // 0x140d07f1c: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x7;
    *(uint8_t*)0x7fff001fee2e = 0xf8;
    *(uint8_t*)0x7fff001fee2d = 0xeb;
    *(uint8_t*)0x7fff001fee2c = 0xa2;
    *(uint8_t*)0x7fff001fee2b = 0x52;
    *(uint8_t*)0x7fff001fee2a = 0x44;
    *(uint8_t*)0x7fff001fee29 = 0x5a;
    *(uint64_t*)0x7fff001fee28 = v4716;

    // 0x140d07f46: mov eax, r9d
    *(bytes<0>*)<sym> = t369;

    // 0x140d07f49: shr eax, cl
    *(bytes<0>*)<sym> = t370;

    // 0x140d07f52: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t371;
    *(uint8_t*)0x7fff001fedfe = t372;
    *(uint8_t*)0x7fff001fedfd = t373;
    *(uint8_t*)0x7fff001fedfc = t374;
    *(uint8_t*)0x7fff001fedfb = t375;
    *(uint8_t*)0x7fff001fedfa = t376;
    *(uint8_t*)0x7fff001fedf9 = t377;
    *(uint64_t*)0x7fff001fedf8 = v4799;

    // 0x140d07f66: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t378;
    *(uint8_t*)0x7fff001fedde = t379;
    *(uint8_t*)0x7fff001feddd = t380;
    *(uint8_t*)0x7fff001feddc = t381;
    *(uint8_t*)0x7fff001feddb = t382;
    *(uint8_t*)0x7fff001fedda = t383;
    *(uint8_t*)0x7fff001fedd9 = t384;
    *(uint64_t*)0x7fff001fedd8 = v4830;

    // 0x140d07f85: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0xc0;
    *(uint8_t*)0x7fff001fedd6 = 0x5b;
    *(uint8_t*)0x7fff001fedd5 = 0xd0;
    *(uint8_t*)0x7fff001fedd4 = 0xf3;
    *(uint8_t*)0x7fff001fedd3 = 0x1d;
    *(uint8_t*)0x7fff001fedd2 = 0xc2;
    *(uint8_t*)0x7fff001fedd1 = 0x59;
    *(uint64_t*)0x7fff001fedd0 = v2820;

    // 0x140d07fc3: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t385;
    *(uint8_t*)0x7fff001fede6 = t386;
    *(uint8_t*)0x7fff001fede5 = t387;
    *(uint8_t*)0x7fff001fede4 = t388;
    *(uint8_t*)0x7fff001fede3 = t389;
    *(uint8_t*)0x7fff001fede2 = t390;
    *(uint8_t*)0x7fff001fede1 = t391;
    *(uint64_t*)0x7fff001fede0 = v4861;

    // 0x140d07ff4: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4601;

    // 0x140d08002: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4657;

    // 0x140d08026: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t392;
    *(uint8_t*)0x7fff001fee26 = t393;
    *(uint8_t*)0x7fff001fee25 = t394;
    *(uint8_t*)0x7fff001fee24 = t395;
    *(uint8_t*)0x7fff001fee23 = t396;
    *(uint8_t*)0x7fff001fee22 = t397;
    *(uint8_t*)0x7fff001fee21 = t398;
    *(uint64_t*)0x7fff001fee20 = v5123;

    // 0x140d08034: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v5101;

    // 0x140d0803d: mov eax, esi
    *(bytes<0>*)<sym> = t399;

    // 0x140d0803f: and eax, ecx
    *(bytes<0>*)<sym> = t400;

    // 0x140d08041: add eax, eax
    *(bytes<0>*)<sym> = t401;

    // 0x140d08043: lea ebx, [rsi + rcx]
    *(bytes<0>*)<sym> = t402;

    // 0x140d0804c: and ebx, r9d
    *(bytes<0>*)<sym> = t403;

    // 0x140d0804f: neg eax
    *(bytes<0>*)<sym> = t404;

    // 0x140d08051: lea r15d, [rsi + rax]
    *(bytes<0>*)<sym> = t405;

    // 0x140d08055: add r15d, 0xc0fcc9e
    *(bytes<0>*)<sym> = t406;

    // 0x140d0805c: and r15d, r9d
    *(bytes<0>*)<sym> = t407;

    // 0x140d0806d: and edx, 0x2c42b6f4
    *(bytes<0>*)<sym> = t408;

    // 0x140d08075: cmp ebx, ecx
    *(bytes<0>*)<sym> = t409;

    // 0x140d0807c: cmp r15d, ebx
    *(bytes<0>*)<sym> = t410;

    // 0x140d08097: mov qword ptr [rbx + r13], r14
    *(uint8_t*)0x7fff001ff00f = 0x42;
    *(uint8_t*)0x7fff001ff00e = 0x87;
    *(uint8_t*)0x7fff001ff00d = 0x21;
    *(uint8_t*)0x7fff001ff00c = 0x64;
    *(uint8_t*)0x7fff001ff00b = 0xab;
    *(uint8_t*)0x7fff001ff00a = 0x55;
    *(uint8_t*)0x7fff001ff009 = 0x8f;
    *(uint64_t*)0x7fff001ff008 = v5285;

    // 0x140d0809b: add edi, eax
    *(bytes<0>*)<sym> = t411;

    // 0x140d080a3: lea r13d, [rdi + r14]
    *(bytes<0>*)<sym> = t412;

    // 0x140d080aa: and ebx, r9d
    *(bytes<0>*)<sym> = t413;

    // 0x140d080ad: sub r13d, edx
    *(bytes<0>*)<sym> = t414;

    // 0x140d080b0: sub r13d, ecx
    *(bytes<0>*)<sym> = t415;

    // 0x140d080b3: and r9d, r13d
    *(bytes<0>*)<sym> = t416;

    // 0x140d080cc: cmp ebx, r14d
    *(bytes<0>*)<sym> = t417;

    // 0x140d080d3: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t418;

    // 0x140d080e3: cmp r9d, ebx
    *(bytes<0>*)<sym> = t419;

    // 0x140d080ee: mov qword ptr [rdi], r9
    *(uint8_t*)0x7fff001fee47 = t420;
    *(uint8_t*)0x7fff001fee46 = t421;
    *(uint8_t*)0x7fff001fee45 = t422;
    *(uint8_t*)0x7fff001fee44 = t423;
    *(uint8_t*)0x7fff001fee43 = t424;
    *(uint8_t*)0x7fff001fee42 = t425;
    *(uint8_t*)0x7fff001fee41 = t426;
    *(uint64_t*)0x7fff001fee40 = v5426;

    // 0x140d080f1: mov qword ptr [rdi + 8], r11
    *(uint8_t*)0x7fff001fee4f = t427;
    *(uint8_t*)0x7fff001fee4e = t428;
    *(uint8_t*)0x7fff001fee4d = t429;
    *(uint8_t*)0x7fff001fee4c = t430;
    *(uint8_t*)0x7fff001fee4b = t431;
    *(uint8_t*)0x7fff001fee4a = t432;
    *(uint8_t*)0x7fff001fee49 = t433;
    *(uint64_t*)0x7fff001fee48 = v4949;

    // 0x140d080f5: mov qword ptr [rdi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t434;
    *(uint8_t*)0x7fff001fee76 = t435;
    *(uint8_t*)0x7fff001fee75 = t436;
    *(uint8_t*)0x7fff001fee74 = t437;
    *(uint8_t*)0x7fff001fee73 = t438;
    *(uint8_t*)0x7fff001fee72 = t439;
    *(uint8_t*)0x7fff001fee71 = t440;
    *(uint64_t*)0x7fff001fee70 = v5083;

    // 0x140d080fd: mov qword ptr [rdi + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t441;
    *(uint8_t*)0x7fff001fee96 = t442;
    *(uint8_t*)0x7fff001fee95 = t443;
    *(uint8_t*)0x7fff001fee94 = t444;
    *(uint8_t*)0x7fff001fee93 = t445;
    *(uint8_t*)0x7fff001fee92 = t446;
    *(uint8_t*)0x7fff001fee91 = t447;
    *(uint64_t*)0x7fff001fee90 = v5463;

    // 0x140d08107: or edx, ecx
    *(bytes<0>*)<sym> = t448;

    // 0x140d08109: neg edx
    *(bytes<0>*)<sym> = t449;

    // 0x140d0810b: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t450;

    // 0x140d0812f: movzx eax, al
    *(bytes<0>*)<sym> = t451;
    *(bytes<0>*)<sym> = t452;

    // 0x140d08143: mov qword ptr [rdi + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t453;
    *(uint8_t*)0x7fff001fef2e = t454;
    *(uint8_t*)0x7fff001fef2d = t455;
    *(uint8_t*)0x7fff001fef2c = t456;
    *(uint8_t*)0x7fff001fef2b = t457;
    *(uint8_t*)0x7fff001fef2a = t458;
    *(uint8_t*)0x7fff001fef29 = t459;
    *(uint64_t*)0x7fff001fef28 = v5591;

    // 0x140d081ca: mov qword ptr [r11 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x42;
    *(uint8_t*)0x7fff001fef36 = 0x87;
    *(uint8_t*)0x7fff001fef35 = 0x21;
    *(uint8_t*)0x7fff001fef34 = 0x64;
    *(uint8_t*)0x7fff001fef33 = 0xab;
    *(uint8_t*)0x7fff001fef32 = 0x55;
    *(uint8_t*)0x7fff001fef31 = 0x8f;
    *(uint64_t*)0x7fff001fef30 = v5733;

    // 0x140d081f0: mov qword ptr [r11 + 0x150], r12
    *(uint8_t*)0x7fff001fef97 = t460;
    *(uint8_t*)0x7fff001fef96 = t461;
    *(uint8_t*)0x7fff001fef95 = t462;
    *(uint8_t*)0x7fff001fef94 = t463;
    *(uint8_t*)0x7fff001fef93 = t464;
    *(uint8_t*)0x7fff001fef92 = t465;
    *(uint8_t*)0x7fff001fef91 = t466;
    *(uint64_t*)0x7fff001fef90 = v5768;

    // 0x140d08245: mov qword ptr [r11 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t467;
    *(uint8_t*)0x7fff001fefb6 = t468;
    *(uint8_t*)0x7fff001fefb5 = t469;
    *(uint8_t*)0x7fff001fefb4 = t470;
    *(uint8_t*)0x7fff001fefb3 = t471;
    *(uint8_t*)0x7fff001fefb2 = t472;
    *(uint8_t*)0x7fff001fefb1 = t473;
    *(uint64_t*)0x7fff001fefb0 = v5880;

    // 0x140d0827f: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t474;
    *(uint8_t*)0x7fff001fefde = t475;
    *(uint8_t*)0x7fff001fefdd = t476;
    *(uint8_t*)0x7fff001fefdc = t477;
    *(uint8_t*)0x7fff001fefdb = t478;
    *(uint8_t*)0x7fff001fefda = t479;
    *(uint8_t*)0x7fff001fefd9 = t480;
    *(uint64_t*)0x7fff001fefd8 = v5937;

    // 0x1404124fd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x25;
    *(uint64_t*)0x7fff001fee38 = 0x140412502;

    // 0x14041250a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x25;
    *(uint64_t*)0x7fff001feff8 = 0x14041250e;

    // 0x42872164ab55d863: add byte ptr [rax], al
    *(uint8_t*)0x42872164ab558ff5 = 0x98;
```
