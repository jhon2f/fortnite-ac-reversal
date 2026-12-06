# Devirtualized pseudocode — chain driver_1403b6226

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b6226` |
| seed | `0xe1dc242994d2b367` |
| insns_emulated | `3207` |
| expected_insns | `667` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb96b3b70878a6708` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 686 |
| raw mem_writes | 5885 |
| stmts after lifting | 1785 |
| constant-only writes before fold | 903 |
| constant-only writes after fold  | 903 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 419 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.90 |

## Final register state (meta.final_regs)

```
   rax = 0xb96b3b70878a5402
   rcx = 0x5a9ca08d4d9729ba
   rdx = 0x0
   r12 = 0x5e9662adb4cc76bb
   r13 = 0x0
   rsp = 0x7fff001fef38
   rip = 0xb96b3b70878a670a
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
   t89 = (v4160 ^ v3968)
   t90 = concat(0x0, ((v4186 == 1) ? 0x1 : 0x0))
   t91 = (v4216 ^ v4214)
   t92 = (v4218 * v4214)
   t93 = (v4229 >> 0x3c)
   t94 = (v4238 >> 0x20)
   t95 = (v4240 >> (zext<64>(extract<7:0>(v4231)) & 0x3f))
   t96 = (v4247 ^ v4225)
   t97 = (v4254 * v4214)
   t98 = (v4261 ^ v3968)
   t99 = (v4265 - v4272)
  t100 = (v4288 + v4280)
  t101 = (v4302 - v4272)
  t102 = (v4672 - v4272)
  t103 = (v4703 + v4695)
  t104 = (v4272 + v4713)
  t105 = (v4750 + v4742)
  t106 = zext<?>(v4781)
  t107 = zext<?>(v4784)
  t108 = (v4815 - v4785)
  t109 = (v4852 * v4845)
  t110 = (v4862 - v4785)
  t111 = (v4880 - v4854)
  t112 = (v4896 + v4888)
  t113 = (v4817 - v4854)
  t114 = (v4854 + v4785)
  t115 = (v4954 - v4956)
  t116 = (v4977 * v4958)
  t117 = (v4985 - v4956)
  t118 = (v4992 - v4979)
  t119 = (v5008 + v5000)
  t120 = (v4956 + v4979)
  t121 = (v4958 - v4979)
  t122 = (v5088 - v4785)
  t123 = (v5090 * v5109)
  t124 = (v5116 + v4785)
  t125 = zext<?>(v5156)
  t126 = zext<?>(v5159)
  t127 = zext<?>(v5167)
  t128 = zext<?>(v5176)
  t129 = zext<?>(v5181)
  t130 = zext<?>(v5189)
  t131 = zext<?>(v5198)
  t132 = zext<?>(v5201)
  t133 = zext<?>(v5210)
  t134 = (v5218 >> 0x1e)
  t135 = (v5227 >> 0x1d)
  t136 = zext<?>(v5236)
  t137 = concat(0x0, ((v5253 == 1) ? 0x1 : 0x0))
  t138 = concat(0x0, (((~(v5270) & ~(v5274)) == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v5295)
  t140 = zext<?>(v5306)
  t141 = zext<?>(v5311)
  t142 = zext<?>(v5319)
  t143 = zext<?>(v5328)
  t144 = zext<?>(v5337)
  t145 = (v5329 << 0x1e)
  t146 = (v5211 | v5345)
  t147 = (v5359 >> 0x3c)
  t148 = (v5139 >> 0x3b)
  t149 = concat(extract<63:8>(v5368), (extract<7:0>(v5368) & 0xb))
  t150 = concat(0x36215b, ((v5384 == 1) ? 0x1 : 0x0))
  t151 = concat(extract<63:8>(v5296), ((v5397 == 1) ? 0x1 : 0x0))
  t152 = concat(0x0, (((v5253 == 1) ? 0x1 : 0x0) & ((v5397 == 1) ? 0x1 : 0x0)))
  t153 = concat(0x0, ((((v5253 == 1) ? 0x1 : 0x0) & ((v5397 == 1) ? 0x1 : 0x0)) | ((v5384 == 1) ? 0x1 : 0x0)))
  t154 = concat(extract<63:8>(v5312), (((~(v5417) & ~(v5421)) == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v5477)
  t156 = zext<?>(v5485)
  t157 = concat(extract<63:8>(v5486), ((v5499 == 1) ? 0x1 : 0x0))
  t158 = concat(0x0, ((((~(v5270) & ~(v5274)) == 1) ? 0x1 : 0x0) & ((v5499 == 1) ? 0x1 : 0x0)))
  t159 = concat(0x0, (((((~(v5270) & ~(v5274)) == 1) ? 0x1 : 0x0) & ((v5499 == 1) ? 0x1 : 0x0)) | (((~(v5417) & ~(v5421)) == 1) ? 0x1 : 0x0)))
  t160 = concat(0x0, ((((((~(v5270) & ~(v5274)) == 1) ? 0x1 : 0x0) & ((v5499 == 1) ? 0x1 : 0x0)) | (((~(v5417) & ~(v5421)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5368) & 0xb)))
  t161 = concat(0x0, (((((v5253 == 1) ? 0x1 : 0x0) & ((v5397 == 1) ? 0x1 : 0x0)) | ((v5384 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5361)))
  t162 = concat(0x0, ((((((v5253 == 1) ? 0x1 : 0x0) & ((v5397 == 1) ? 0x1 : 0x0)) | ((v5384 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5361)) - ((((((~(v5270) & ~(v5274)) == 1) ? 0x1 : 0x0) & ((v5499 == 1) ? 0x1 : 0x0)) | (((~(v5417) & ~(v5421)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5368) & 0xb))))
  t163 = (v5541 & v5352)
  t164 = concat(0x0, (((((((v5253 == 1) ? 0x1 : 0x0) & ((v5397 == 1) ? 0x1 : 0x0)) | ((v5384 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5361)) - ((((((~(v5270) & ~(v5274)) == 1) ? 0x1 : 0x0) & ((v5499 == 1) ? 0x1 : 0x0)) | (((~(v5417) & ~(v5421)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5368) & 0xb))) + 0x5))
  t165 = zext<?>(v5559)
  t166 = (v5560 << 0x3c)
  t167 = (v5543 | v5562)
  t168 = (v5278 - v5569)
  t169 = (v5576 * v5109)
  t170 = (v5584 + v5569)
  t171 = (v5607 | v3826)
  t172 = (v5616 | v5609)
  t173 = (v5109 * v3554)
  t174 = (v5753 + v5755)
  t175 = (v5749 + v5757)
  t176 = (v5784 + v3912)
  t177 = (v5796 - v5755)
  t178 = (v5811 * v5786)
  t179 = (v5803 - v5813)
  t180 = (v5825 + v5817)
  t181 = (v5835 - v5813)
  t182 = (v5813 + v5757)
  t183 = (v5896 - v5898)
  t184 = (v5898 + v4713)
  t185 = (v5918 + v5916)
  t186 = (v5953 * v5955)
  t187 = (v5961 * v5955)
  t188 = (v5967 + v5963)
  t189 = (v5989 + v5981)
  t190 = (v6011 + v6003)
  t191 = (v6033 + v6025)
  t192 = (v5957 + v3229)
  t193 = (v6087 + v6079)
  t194 = (v6089 + v5423)
  t195 = (v6323 * v6321)
  t196 = (v6329 >> 0x20)
  t197 = (v6338 >> 0x3c)
  t198 = (v6331 >> (zext<64>(extract<7:0>(v6340)) & 0x3f))
  t199 = (v6347 ^ v6325)
  t200 = (v6356 * v6321)
  t201 = (v6363 ^ v6163)
  t202 = (v6389 * v6367)
  t203 = (v6395 ^ v6391)
  t204 = (v6397 * v6319)
  t205 = (v6408 * v6367)
  t206 = (v6414 ^ v6163)
  t207 = (v6416 ^ v6410)
  t208 = (v6354 * v6367)
  t209 = (v6434 - v6430)
  t210 = extract<63:56>(v2048)
  t211 = extract<55:48>(v2048)
  t212 = extract<47:40>(v2048)
  t213 = extract<39:32>(v2048)
  t214 = extract<31:24>(v2048)
  t215 = extract<23:16>(v2048)
  t216 = extract<15:8>(v2048)
  t217 = extract<63:56>(v2050)
  t218 = extract<55:48>(v2050)
  t219 = extract<47:40>(v2050)
  t220 = extract<39:32>(v2050)
  t221 = extract<31:24>(v2050)
  t222 = extract<23:16>(v2050)
  t223 = extract<15:8>(v2050)
  t224 = extract<63:56>(v2054)
  t225 = extract<55:48>(v2054)
  t226 = extract<47:40>(v2054)
  t227 = extract<39:32>(v2054)
  t228 = extract<31:24>(v2054)
  t229 = extract<23:16>(v2054)
  t230 = extract<15:8>(v2054)
  t231 = extract<63:56>(v2058)
  t232 = extract<55:48>(v2058)
  t233 = extract<47:40>(v2058)
  t234 = extract<39:32>(v2058)
  t235 = extract<31:24>(v2058)
  t236 = extract<23:16>(v2058)
  t237 = extract<15:8>(v2058)
  t238 = extract<63:56>(v2056)
  t239 = extract<55:48>(v2056)
  t240 = extract<47:40>(v2056)
  t241 = extract<39:32>(v2056)
  t242 = extract<31:24>(v2056)
  t243 = extract<23:16>(v2056)
  t244 = extract<15:8>(v2056)
  t245 = extract<63:56>(v2051)
  t246 = extract<55:48>(v2051)
  t247 = extract<47:40>(v2051)
  t248 = extract<39:32>(v2051)
  t249 = extract<31:24>(v2051)
  t250 = extract<23:16>(v2051)
  t251 = extract<15:8>(v2051)
  t252 = extract<63:56>(v2053)
  t253 = extract<55:48>(v2053)
  t254 = extract<47:40>(v2053)
  t255 = extract<39:32>(v2053)
  t256 = extract<31:24>(v2053)
  t257 = extract<23:16>(v2053)
  t258 = extract<15:8>(v2053)
  t259 = extract<63:56>(v2055)
  t260 = extract<55:48>(v2055)
  t261 = extract<47:40>(v2055)
  t262 = extract<39:32>(v2055)
  t263 = extract<31:24>(v2055)
  t264 = extract<23:16>(v2055)
  t265 = extract<15:8>(v2055)
  t266 = extract<63:56>(v2057)
  t267 = extract<55:48>(v2057)
  t268 = extract<47:40>(v2057)
  t269 = extract<39:32>(v2057)
  t270 = extract<31:24>(v2057)
  t271 = extract<23:16>(v2057)
  t272 = extract<15:8>(v2057)
  t273 = extract<63:56>(v2403)
  t274 = extract<55:48>(v2403)
  t275 = extract<47:40>(v2403)
  t276 = extract<39:32>(v2403)
  t277 = extract<31:24>(v2403)
  t278 = extract<23:16>(v2403)
  t279 = extract<15:8>(v2403)
  t280 = extract<63:56>(v2059)
  t281 = extract<55:48>(v2059)
  t282 = extract<47:40>(v2059)
  t283 = extract<39:32>(v2059)
  t284 = extract<31:24>(v2059)
  t285 = extract<23:16>(v2059)
  t286 = extract<15:8>(v2059)
  t287 = extract<63:56>(v2049)
  t288 = extract<55:48>(v2049)
  t289 = extract<47:40>(v2049)
  t290 = extract<39:32>(v2049)
  t291 = extract<31:24>(v2049)
  t292 = extract<23:16>(v2049)
  t293 = extract<15:8>(v2049)
  t294 = extract<63:56>(v3512)
  t295 = extract<55:48>(v3512)
  t296 = extract<47:40>(v3512)
  t297 = extract<39:32>(v3512)
  t298 = extract<31:24>(v3512)
  t299 = extract<23:16>(v3512)
  t300 = extract<15:8>(v3512)
  t301 = extract<63:56>(v3533)
  t302 = extract<55:48>(v3533)
  t303 = extract<47:40>(v3533)
  t304 = extract<39:32>(v3533)
  t305 = extract<31:24>(v3533)
  t306 = extract<23:16>(v3533)
  t307 = extract<15:8>(v3533)
  t308 = extract<63:56>(v3554)
  t309 = extract<55:48>(v3554)
  t310 = extract<47:40>(v3554)
  t311 = extract<39:32>(v3554)
  t312 = extract<31:24>(v3554)
  t313 = extract<23:16>(v3554)
  t314 = extract<15:8>(v3554)
  t315 = extract<63:56>(v3573)
  t316 = extract<55:48>(v3573)
  t317 = extract<47:40>(v3573)
  t318 = extract<39:32>(v3573)
  t319 = extract<31:24>(v3573)
  t320 = extract<23:16>(v3573)
  t321 = extract<15:8>(v3573)
  t322 = extract<63:56>(v3401)
  t323 = extract<55:48>(v3401)
  t324 = extract<47:40>(v3401)
  t325 = extract<39:32>(v3401)
  t326 = extract<31:24>(v3401)
  t327 = extract<23:16>(v3401)
  t328 = extract<15:8>(v3401)
  t329 = (v3802 - v3809)
  t330 = (extract<31:0>(v3841) & extract<31:0>(v3749))
  t331 = extract<63:56>(v3844)
  t332 = extract<55:48>(v3844)
  t333 = extract<47:40>(v3844)
  t334 = extract<39:32>(v3844)
  t335 = extract<31:24>(v3843)
  t336 = extract<23:16>(v3843)
  t337 = extract<15:8>(v3843)
  t338 = extract<63:56>(v3912)
  t339 = extract<55:48>(v3912)
  t340 = extract<47:40>(v3912)
  t341 = extract<39:32>(v3912)
  t342 = extract<31:24>(v3912)
  t343 = extract<23:16>(v3912)
  t344 = extract<15:8>(v3912)
  t345 = (v4171 - v4178)
  t346 = extract<31:0>(v4779)
  t347 = (v4781 >> 0x1)
  t348 = extract<63:56>(v4796)
  t349 = extract<55:48>(v4796)
  t350 = extract<47:40>(v4796)
  t351 = extract<39:32>(v4796)
  t352 = extract<31:24>(v4796)
  t353 = extract<23:16>(v4796)
  t354 = extract<15:8>(v4796)
  t355 = extract<63:56>(v4858)
  t356 = extract<55:48>(v4858)
  t357 = extract<47:40>(v4858)
  t358 = extract<39:32>(v4858)
  t359 = extract<63:56>(v5120)
  t360 = extract<55:48>(v5120)
  t361 = extract<47:40>(v5120)
  t362 = extract<39:32>(v5120)
  t363 = extract<31:24>(v5120)
  t364 = extract<23:16>(v5120)
  t365 = extract<15:8>(v5120)
  t366 = extract<31:0>(v5139)
  t367 = (v5156 & 0xc0fcc9e)
  t368 = (v5159 + v5159)
  t369 = extract<31:0>((v5139 + v5154))
  t370 = (v5176 & 0x3fffffff)
  t371 = -(v5167)
  t372 = extract<31:0>((v5139 + v5190))
  t373 = (v5198 + 0xc0fcc9e)
  t374 = (v5201 & 0x3fffffff)
  t375 = (extract<31:0>(v5229) & 0x2c42b6f4)
  t376 = (v5181 - 0xc0fcc9e)
  t377 = (v5210 - v5181)
  t378 = (extract<31:0>(v5220) + extract<31:0>(v5259))
  t379 = extract<31:0>((v5296 + v5304))
  t380 = (v5306 & 0x3fffffff)
  t381 = (v5306 - v5236)
  t382 = (v5319 - extract<31:0>(v5276))
  t383 = (0x3fffffff & v5328)
  t384 = (v5311 - 0x36215b7a)
  t385 = (v5295 & 0x3fffffff)
  t386 = (v5337 - v5311)
  t387 = extract<63:56>(v5423)
  t388 = extract<55:48>(v5423)
  t389 = extract<47:40>(v5423)
  t390 = extract<39:32>(v5423)
  t391 = extract<31:24>(v5423)
  t392 = extract<23:16>(v5423)
  t393 = extract<15:8>(v5423)
  t394 = extract<63:56>(v4946)
  t395 = extract<55:48>(v4946)
  t396 = extract<47:40>(v4946)
  t397 = extract<39:32>(v4946)
  t398 = extract<31:24>(v4946)
  t399 = extract<23:16>(v4946)
  t400 = extract<15:8>(v4946)
  t401 = extract<63:56>(v5080)
  t402 = extract<55:48>(v5080)
  t403 = extract<47:40>(v5080)
  t404 = extract<39:32>(v5080)
  t405 = extract<31:24>(v5080)
  t406 = extract<23:16>(v5080)
  t407 = extract<15:8>(v5080)
  t408 = extract<63:56>(v5460)
  t409 = extract<55:48>(v5460)
  t410 = extract<47:40>(v5460)
  t411 = extract<39:32>(v5460)
  t412 = extract<31:24>(v5460)
  t413 = extract<23:16>(v5460)
  t414 = extract<15:8>(v5460)
  t415 = (v5236 | extract<31:0>(v5276))
  t416 = -(v5477)
  t417 = (v5485 & 0x3fffffff)
  t418 = (((((((v5253 == 1) ? 0x1 : 0x0) & ((v5397 == 1) ? 0x1 : 0x0)) | ((v5384 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5361)) - ((((((~(v5270) & ~(v5274)) == 1) ? 0x1 : 0x0) & ((v5499 == 1) ? 0x1 : 0x0)) | (((~(v5417) & ~(v5421)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5368) & 0xb))) + 0x5)
  t419 = zext<?>(v5558)
  t420 = extract<63:56>(v5588)
  t421 = extract<55:48>(v5588)
  t422 = extract<47:40>(v5588)
  t423 = extract<39:32>(v5588)
  t424 = extract<31:24>(v5588)
  t425 = extract<23:16>(v5588)
  t426 = extract<15:8>(v5588)
  t427 = extract<63:56>(v5765)
  t428 = extract<55:48>(v5765)
  t429 = extract<47:40>(v5765)
  t430 = extract<39:32>(v5765)
  t431 = extract<31:24>(v5765)
  t432 = extract<23:16>(v5765)
  t433 = extract<15:8>(v5765)
  t434 = extract<63:56>(v5877)
  t435 = extract<55:48>(v5877)
  t436 = extract<47:40>(v5877)
  t437 = extract<39:32>(v5877)
  t438 = extract<31:24>(v5877)
  t439 = extract<23:16>(v5877)
  t440 = extract<15:8>(v5877)
  t441 = extract<63:56>(v5934)
  t442 = extract<55:48>(v5934)
  t443 = extract<47:40>(v5934)
  t444 = extract<39:32>(v5934)
  t445 = extract<31:24>(v5934)
  t446 = extract<23:16>(v5934)
  t447 = extract<15:8>(v5934)
  t448 = extract<63:56>(v6169)
  t449 = extract<55:48>(v6169)
  t450 = extract<47:40>(v6169)
  t451 = extract<39:32>(v6169)
  t452 = extract<31:24>(v6169)
  t453 = extract<23:16>(v6169)
  t454 = extract<15:8>(v6169)
  t455 = extract<63:56>(v6145)
  t456 = extract<55:48>(v6145)
  t457 = extract<47:40>(v6145)
  t458 = extract<39:32>(v6145)
  t459 = extract<31:24>(v6145)
  t460 = extract<23:16>(v6145)
  t461 = extract<15:8>(v6145)
  t462 = extract<63:56>(v6167)
  t463 = extract<55:48>(v6167)
  t464 = extract<47:40>(v6167)
  t465 = extract<39:32>(v6167)
  t466 = extract<31:24>(v6167)
  t467 = extract<23:16>(v6167)
  t468 = extract<15:8>(v6167)
  t469 = extract<63:56>(v6153)
  t470 = extract<55:48>(v6153)
  t471 = extract<47:40>(v6153)
  t472 = extract<39:32>(v6153)
  t473 = extract<31:24>(v6153)
  t474 = extract<23:16>(v6153)
  t475 = extract<15:8>(v6153)
  t476 = extract<63:56>(v6185)
  t477 = extract<55:48>(v6185)
  t478 = extract<47:40>(v6185)
  t479 = extract<39:32>(v6185)
  t480 = extract<31:24>(v6185)
  t481 = extract<23:16>(v6185)
  t482 = extract<15:8>(v6185)
  t483 = extract<63:56>(v6175)
  t484 = extract<55:48>(v6175)
  t485 = extract<47:40>(v6175)
  t486 = extract<39:32>(v6175)
  t487 = extract<31:24>(v6175)
  t488 = extract<23:16>(v6175)
  t489 = extract<15:8>(v6175)
  t490 = extract<63:56>(v6183)
  t491 = extract<55:48>(v6183)
  t492 = extract<47:40>(v6183)
  t493 = extract<39:32>(v6183)
  t494 = extract<31:24>(v6183)
  t495 = extract<23:16>(v6183)
  t496 = extract<15:8>(v6183)
  t497 = extract<7:0>(v6436)
  t498 = (0x2 * extract<7:0>(v6436))
  t499 = (0x3 * extract<7:0>(v6436))
  t500 = (0x4 * extract<7:0>(v6436))
  t501 = (0x5 * extract<7:0>(v6436))
  t502 = (0x6 * extract<7:0>(v6436))
  t503 = (0x7 * extract<7:0>(v6436))
  t504 = (0x8 * extract<7:0>(v6436))
  t505 = (0x9 * extract<7:0>(v6436))
  t506 = (0xa * extract<7:0>(v6436))
  t507 = (0xb * extract<7:0>(v6436))
  t508 = (0xc * extract<7:0>(v6436))
  t509 = (0xd * extract<7:0>(v6436))
  t510 = (0xe * extract<7:0>(v6436))
  t511 = (0xf * extract<7:0>(v6436))
  t512 = (0x10 * extract<7:0>(v6436))
  t513 = (0x11 * extract<7:0>(v6436))
  t514 = (0x12 * extract<7:0>(v6436))
  t515 = (0x13 * extract<7:0>(v6436))
  t516 = (0x14 * extract<7:0>(v6436))
  t517 = (0x15 * extract<7:0>(v6436))
  t518 = (0x16 * extract<7:0>(v6436))
  t519 = (0x17 * extract<7:0>(v6436))
  t520 = (0x18 * extract<7:0>(v6436))
  t521 = (0x19 * extract<7:0>(v6436))
  t522 = (0x1a * extract<7:0>(v6436))
  t523 = (0x1b * extract<7:0>(v6436))
  t524 = (0x1c * extract<7:0>(v6436))
  t525 = (0x1d * extract<7:0>(v6436))
  t526 = (0x1e * extract<7:0>(v6436))
  t527 = (0x1f * extract<7:0>(v6436))
  t528 = (0x20 * extract<7:0>(v6436))
  t529 = (0x21 * extract<7:0>(v6436))
  t530 = (0x22 * extract<7:0>(v6436))
  t531 = (0x23 * extract<7:0>(v6436))
  t532 = (0x24 * extract<7:0>(v6436))
  t533 = (0x25 * extract<7:0>(v6436))
  t534 = (0x26 * extract<7:0>(v6436))
  t535 = (0x27 * extract<7:0>(v6436))
  t536 = (0x28 * extract<7:0>(v6436))
  t537 = (0x29 * extract<7:0>(v6436))
  t538 = (0x2a * extract<7:0>(v6436))
  t539 = (0x2b * extract<7:0>(v6436))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427952bc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d078e9: mov rbp, rsp
    rbp = v2796;

    // 0x140d078f3: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140d078fb: mov r15, qword ptr [r12 + 0x1a8]
    r15 = v2757;

    // 0x140d07924: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x140d0796e: sub rcx, rdx
    rcx = v2912;

    // 0x140d07982: mov r14, r9
    r14 = v2901;

    // 0x140d0798c: add r13, rdx
    r13 = v2955;

    // 0x140d0798f: add r13, rsi
    r13 = v2963;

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

    // 0x140d07ac2: add r9, rdx
    r9 = v3321;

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

    // 0x140d07d54: xor r11, rdi
    r11 = t89;

    // 0x140d07d69: sete dl
    rdx = t90;

    // 0x140d07d72: mov r9, rdx
    r9 = v4194;

    // 0x140d07d83: mov rsi, r14
    rsi = v3912;

    // 0x140d07d86: xor rsi, rdx
    rsi = t91;

    // 0x140d07d89: imul rsi, rdx
    rsi = t92;

    // 0x140d07d8d: mov rcx, rsi
    rcx = v4225;

    // 0x140d07d90: shr rcx, 0x3c
    rcx = t93;

    // 0x140d07d94: mov r8, rsi
    r8 = v4225;

    // 0x140d07d97: shr r8, 0x20
    r8 = t94;

    // 0x140d07d9b: shr r8, cl
    r8 = t95;

    // 0x140d07d9e: xor r8, rsi
    r8 = t96;

    // 0x140d07da1: imul r8, rdx
    r8 = t97;

    // 0x140d07da5: xor r8, rdi
    r8 = t98;

    // 0x140d07da8: add rax, r10
    rax = v4055;

    // 0x140d07dab: sub r8, rax
    r8 = t99;

    // 0x140d07db8: add rdi, r8
    rdi = t100;

    // 0x140d07dc9: sub r10, rax
    r10 = t101;

    // 0x140d07dcc: sub r10, rdi
    r10 = v4304;

    // 0x140d07dde: mov r9, r11
    r9 = v4320;

    // 0x140d07de8: mov rcx, r9
    rcx = v4333;

    // 0x140d07def: mov r8, r9
    r8 = v4333;

    // 0x140d07e03: mov r14, r11
    r14 = v4320;

    // 0x140d07e0d: mov rcx, r14
    rcx = v4373;

    // 0x140d07e14: mov rdx, r14
    rdx = v4373;

    // 0x140d07e46: mov r9, r11
    r9 = v4320;

    // 0x140d07e50: mov rcx, r9
    rcx = v4451;

    // 0x140d07e57: mov rbx, r9
    rbx = v4451;

    // 0x140d07e82: mov rbx, r11
    rbx = v4320;

    // 0x140d07e8c: mov rcx, rbx
    rcx = v4518;

    // 0x140d07e93: mov r14, rbx
    r14 = v4518;

    // 0x140d07eb7: mov r9, qword ptr [rbp - 8]
    r9 = v2901;

    // 0x140d07ec8: mov r14, rsi
    r14 = v4592;

    // 0x140d07ee4: mov rcx, r11
    rcx = v4625;

    // 0x140d07eeb: mov r8, r11
    r8 = v4625;

    // 0x140d07f02: sub r8, rax
    r8 = t102;

    // 0x140d07f05: sub r8, rdi
    r8 = v4679;

    // 0x140d07f08: sub r8, r10
    r8 = v4687;

    // 0x140d07f15: add rdx, r8
    rdx = t103;

    // 0x140d07f18: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140d07f20: add rax, rcx
    rax = t104;

    // 0x140d07f23: add rax, rdi
    rax = v4726;

    // 0x140d07f26: add rax, r10
    rax = v4734;

    // 0x140d07f33: add rcx, rax
    rcx = t105;

    // 0x140d07f36: mov rsi, rcx
    rsi = v4752;

    // 0x140d07f42: mov r9, qword ptr [rbp - 0x10]
    r9 = v3401;

    // 0x140d07f46: mov eax, r9d
    rax = t106;

    // 0x140d07f49: shr eax, cl
    rax = t107;

    // 0x140d07f4f: add rsi, rdx
    rsi = v4760;

    // 0x140d07f56: mov r11, qword ptr [r12 + 8]
    r11 = v2048;

    // 0x140d07f5b: sub r11, rax
    r11 = t108;

    // 0x140d07f5e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4194;

    // 0x140d07f62: or rdx, qword ptr [rbp - 0x20]
    rdx = v4061;

    // 0x140d07f6a: or rdx, qword ptr [rbp - 0x28]
    rdx = v3844;

    // 0x140d07f6e: mov rcx, r11
    rcx = v4817;

    // 0x140d07f71: imul rcx, rdx
    rcx = t109;

    // 0x140d07f75: mov r10, rdx
    r10 = v4845;

    // 0x140d07f89: sub rdx, rax
    rdx = t110;

    // 0x140d07f8c: sub rdx, rcx
    rdx = t111;

    // 0x140d07f99: add rsi, rdx
    rsi = t112;

    // 0x140d07f9c: sub r11, rcx
    r11 = t113;

    // 0x140d07f9f: add rcx, rax
    rcx = t114;

    // 0x140d07fa6: add rcx, rsi
    rcx = v4914;

    // 0x140d07fa9: sub r11, rsi
    r11 = v4906;

    // 0x140d07fb0: add r11, rcx
    r11 = v4926;

    // 0x140d07fb3: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x140d07fb8: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140d07fc0: sub r8, rcx
    r8 = t115;

    // 0x140d07fc7: mov rdx, r10
    rdx = v4858;

    // 0x140d07fca: imul rdx, r8
    rdx = t116;

    // 0x140d07fdb: sub rsi, rcx
    rsi = t117;

    // 0x140d07fde: sub rsi, rdx
    rsi = t118;

    // 0x140d07feb: add rdi, rsi
    rdi = t119;

    // 0x140d07fee: add rcx, rdx
    rcx = t120;

    // 0x140d07ff1: sub r8, rdx
    r8 = t121;

    // 0x140d07ffc: add rcx, rdi
    rcx = v5018;

    // 0x140d07fff: sub r8, rdi
    r8 = v5026;

    // 0x140d0800a: add r8, rcx
    r8 = v5049;

    // 0x140d0800d: mov rcx, r9
    rcx = v4779;

    // 0x140d08010: sub rcx, rax
    rcx = t122;

    // 0x140d08013: mov rdx, r12
    rdx = v2673;

    // 0x140d08016: mov r12, r14
    r12 = v4598;

    // 0x140d08019: or r12, rbx
    r12 = v4654;

    // 0x140d0801c: or r12, r10
    r12 = v4858;

    // 0x140d0801f: imul rcx, r12
    rcx = t123;

    // 0x140d08023: add rcx, rax
    rcx = t124;

    // 0x140d0802a: mov rsi, qword ptr [rdx + 0x88]
    rsi = v2058;

    // 0x140d08031: mov r10, rdx
    r10 = v5098;

    // 0x140d0803d: mov eax, esi
    rax = t125;

    // 0x140d0803f: and eax, ecx
    rax = t126;

    // 0x140d08041: add eax, eax
    rax = t127;

    // 0x140d08043: lea ebx, [rsi + rcx]
    rbx = t128;

    // 0x140d0804c: and ebx, r9d
    rbx = t129;

    // 0x140d0804f: neg eax
    rax = t130;

    // 0x140d08051: lea r15d, [rsi + rax]
    r15 = t131;

    // 0x140d08055: add r15d, 0xc0fcc9e
    r15 = t132;

    // 0x140d0805c: and r15d, r9d
    r15 = t133;

    // 0x140d0805f: mov rdi, rsi
    rdi = v5139;

    // 0x140d08062: shr rdi, 0x1e
    rdi = t134;

    // 0x140d08066: mov rdx, rsi
    rdx = v5139;

    // 0x140d08069: shr rdx, 0x1d
    rdx = t135;

    // 0x140d0806d: and edx, 0x2c42b6f4
    rdx = t136;

    // 0x140d08077: setb al
    rax = t137;

    // 0x140d0807f: seta cl
    rcx = t138;

    // 0x140d08082: mov r10, qword ptr [r10 + 0xe8]
    r10 = v2051;

    // 0x140d08093: mov r14, qword ptr [rbp - 0x78]
    r14 = v3367;

    // 0x140d0809b: add edi, eax
    rdi = t139;

    // 0x140d080a3: lea r13d, [rdi + r14]
    r13 = t140;

    // 0x140d080a7: mov ebx, r13d
    rbx = t140;

    // 0x140d080aa: and ebx, r9d
    rbx = t141;

    // 0x140d080ad: sub r13d, edx
    r13 = t142;

    // 0x140d080b0: sub r13d, ecx
    r13 = t143;

    // 0x140d080b3: and r9d, r13d
    r9 = t144;

    // 0x140d080b6: shl r13, 0x1e
    r13 = t145;

    // 0x140d080ba: or r15, r13
    r15 = t146;

    // 0x140d080bd: mov r13, rsi
    r13 = v5139;

    // 0x140d080c0: shr r13, 0x3c
    r13 = t147;

    // 0x140d080c4: shr rsi, 0x3b
    rsi = t148;

    // 0x140d080c8: and sil, 0xb
    rsi = t149;

    // 0x140d080cf: setb r14b
    r14 = t150;

    // 0x140d080d9: sete dil
    rdi = t151;

    // 0x140d080dd: and al, dil
    rax = t152;

    // 0x140d080e0: or al, r14b
    rax = t153;

    // 0x140d080e6: mov r9, qword ptr [rbp - 0x38]
    r9 = v4796;

    // 0x140d080ea: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5098;

    // 0x140d080f9: mov r8, qword ptr [rbp - 0x10]
    r8 = v5120;

    // 0x140d08101: mov r11, rdi
    r11 = v5425;

    // 0x140d08104: seta bl
    rbx = t154;

    // 0x140d08107: or edx, ecx
    rdx = t155;

    // 0x140d08109: neg edx
    rdx = t156;

    // 0x140d08111: sete dl
    rdx = t157;

    // 0x140d08114: and cl, dl
    rcx = t158;

    // 0x140d08116: or cl, bl
    rcx = t159;

    // 0x140d08118: add cl, sil
    rcx = t160;

    // 0x140d0811b: add al, r13b
    rax = t161;

    // 0x140d0811e: sub al, cl
    rax = t162;

    // 0x140d0812a: and rcx, r15
    rcx = t163;

    // 0x140d0812d: add al, 5
    rax = t164;

    // 0x140d0812f: movzx eax, al
    rax = t165;

    // 0x140d08132: shl rax, 0x3c
    rax = t166;

    // 0x140d08136: or rcx, rax
    rcx = t167;

    // 0x140d08139: sub r10, rcx
    r10 = t168;

    // 0x140d0813c: imul r10, r12
    r10 = t169;

    // 0x140d08140: add r10, rcx
    r10 = t170;

    // 0x140d0814a: mov rax, qword ptr [rbp - 0x88]
    rax = v3624;

    // 0x140d08151: or rax, qword ptr [rbp - 0x70]
    rax = t171;

    // 0x140d08155: mov r8, qword ptr [rbp - 0x80]
    r8 = v3722;

    // 0x140d08159: or r8, rax
    r8 = t172;

    // 0x140d0815c: or r8, qword ptr [rbp - 0x58]
    r8 = v5618;

    // 0x140d0816e: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2997;

    // 0x140d08187: mov rax, r8
    rax = v5642;

    // 0x140d0818e: add rax, rdx
    rax = v5638;

    // 0x140d08199: mov rdx, rdi
    rdx = v5636;

    // 0x140d081a0: add rcx, qword ptr [rbp - 0xb0]
    rcx = v3265;

    // 0x140d081ab: add rcx, r8
    rcx = v5674;

    // 0x140d081ae: add rdx, r8
    rdx = v5662;

    // 0x140d081b1: mov r8, qword ptr [rbp - 0x40]
    r8 = v4598;

    // 0x140d081b9: add rax, rcx
    rax = v5704;

    // 0x140d081bc: sub rdx, rcx
    rdx = v5694;

    // 0x140d081bf: mov r10, qword ptr [rbp - 0x48]
    r10 = v4654;

    // 0x140d081c7: add rdx, rax
    rdx = v5708;

    // 0x140d081d1: imul r12, qword ptr [rbp - 0x90]
    r12 = t173;

    // 0x140d081e3: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3512;

    // 0x140d081ea: add rax, rdx
    rax = t174;

    // 0x140d081ed: add r12, rax
    r12 = t175;

    // 0x140d081f7: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3533;

    // 0x140d081fe: add rsi, qword ptr [rbp - 0x68]
    rsi = t176;

    // 0x140d08210: sub rcx, rdx
    rcx = t177;

    // 0x140d08213: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4858;

    // 0x140d08217: imul rdi, rsi
    rdi = t178;

    // 0x140d0821b: sub rcx, rdi
    rcx = t179;

    // 0x140d08228: add rdx, rcx
    rdx = t180;

    // 0x140d0822b: mov rcx, rsi
    rcx = v5786;

    // 0x140d0822e: sub rcx, rdi
    rcx = t181;

    // 0x140d08231: add rdi, rax
    rdi = t182;

    // 0x140d08238: sub rcx, rdx
    rcx = v5837;

    // 0x140d0823b: add rdi, rdx
    rdi = v5845;

    // 0x140d08242: add rdi, rcx
    rdi = v5865;

    // 0x140d08256: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3573;

    // 0x140d0825d: sub rax, rcx
    rax = t183;

    // 0x140d08260: add rcx, qword ptr [rbp - 8]
    rcx = t184;

    // 0x140d08264: mov rdx, rcx
    rdx = v5908;

    // 0x140d08271: add rcx, rdx
    rcx = t185;

    // 0x140d08274: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4061;

    // 0x140d0827c: add rcx, rax
    rcx = v5920;

    // 0x140d08290: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3844;

    // 0x140d08294: imul rax, rcx
    rax = t186;

    // 0x140d082a2: imul rdx, rcx
    rdx = t187;

    // 0x140d082b0: add rcx, rdx
    rcx = t188;

    // 0x140d082b7: sub rdx, rcx
    rdx = v5963;

    // 0x140d082c4: add rsi, rdx
    rsi = t189;

    // 0x140d082cc: sub rdx, rsi
    rdx = v5981;

    // 0x140d082d9: add rdi, rdx
    rdi = t190;

    // 0x140d082e0: sub rdx, rdi
    rdx = v6003;

    // 0x140d082ed: add r8, rdx
    r8 = t191;

    // 0x140d082f4: add rax, qword ptr [rbp - 0xc0]
    rax = t192;

    // 0x140d082fb: add rax, rcx
    rax = v6047;

    // 0x140d082fe: add rax, rsi
    rax = v6055;

    // 0x140d08301: add rax, rdi
    rax = v6063;

    // 0x140d08304: add rax, r8
    rax = v6071;

    // 0x140d08311: add rcx, rax
    rcx = t193;

    // 0x140d08314: add rcx, r9
    rcx = t194;

    // 0x140d08317: mov r12, r11
    r12 = v5473;

    // 0x140d08321: pop rbp
    rbp = v2057;

    // 0x140490280: mov rsp, r12
    rsp = v6105;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4946;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5080;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5460;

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
    r9 = v5588;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5730;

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
    rbx = v5765;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5877;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14003c5bf: mov r14, r8
    r14 = v6139;

    // 0x14003c5c2: mov rsi, rdx
    rsi = v6189;

    // 0x14003c5c5: mov r15, rcx
    r15 = v6133;

    // 0x14003c5d2: mov rdx, r9
    rdx = v6163;

    // 0x14003c5d5: imul rdx, rax
    rdx = t195;

    // 0x14003c5d9: mov rdi, rdx
    rdi = v6325;

    // 0x14003c5dc: shr rdi, 0x20
    rdi = t196;

    // 0x14003c5e0: mov rcx, rdx
    rcx = v6325;

    // 0x14003c5e3: shr rcx, 0x3c
    rcx = t197;

    // 0x14003c5e7: shr rdi, cl
    rdi = t198;

    // 0x14003c5f4: xor rdi, rdx
    rdi = t199;

    // 0x14003c5f7: imul rdi, rax
    rdi = t200;

    // 0x14003c5fb: xor rdi, r9
    rdi = t201;

    // 0x14003c60f: imul rax, rdi
    rax = t202;

    // 0x14003c61d: xor rdx, rax
    rdx = t203;

    // 0x14003c620: imul rdx, r15
    rdx = t204;

    // 0x14003c62e: imul rax, rdi
    rax = t205;

    // 0x14003c63c: xor rbp, r9
    rbp = t206;

    // 0x14003c63f: xor rbp, rax
    rbp = t207;

    // 0x14003c642: imul r12, rdi
    r12 = t208;

    // 0x14003c64d: sub rax, r12
    rax = t209;

    // 0x14003c650: mov rcx, rbp
    rcx = v6423;

    // 0x14003c653: mov r8, rsi
    r8 = v6317;

    // 0x14003c656: call rax
    rsp = 0x7fff001fef38;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t210;
    *(uint8_t*)0x7fff001fee4e = t211;
    *(uint8_t*)0x7fff001fee4d = t212;
    *(uint8_t*)0x7fff001fee4c = t213;
    *(uint8_t*)0x7fff001fee4b = t214;
    *(uint8_t*)0x7fff001fee4a = t215;
    *(uint8_t*)0x7fff001fee49 = t216;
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
    *(uint8_t*)0x7fff001fee77 = t217;
    *(uint8_t*)0x7fff001fee76 = t218;
    *(uint8_t*)0x7fff001fee75 = t219;
    *(uint8_t*)0x7fff001fee74 = t220;
    *(uint8_t*)0x7fff001fee73 = t221;
    *(uint8_t*)0x7fff001fee72 = t222;
    *(uint8_t*)0x7fff001fee71 = t223;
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
    *(uint8_t*)0x7fff001fee97 = t224;
    *(uint8_t*)0x7fff001fee96 = t225;
    *(uint8_t*)0x7fff001fee95 = t226;
    *(uint8_t*)0x7fff001fee94 = t227;
    *(uint8_t*)0x7fff001fee93 = t228;
    *(uint8_t*)0x7fff001fee92 = t229;
    *(uint8_t*)0x7fff001fee91 = t230;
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
    *(uint8_t*)0x7fff001feecf = t231;
    *(uint8_t*)0x7fff001feece = t232;
    *(uint8_t*)0x7fff001feecd = t233;
    *(uint8_t*)0x7fff001feecc = t234;
    *(uint8_t*)0x7fff001feecb = t235;
    *(uint8_t*)0x7fff001feeca = t236;
    *(uint8_t*)0x7fff001feec9 = t237;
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
    *(uint8_t*)0x7fff001fee27 = t238;
    *(uint8_t*)0x7fff001fee26 = t239;
    *(uint8_t*)0x7fff001fee25 = t240;
    *(uint8_t*)0x7fff001fee24 = t241;
    *(uint8_t*)0x7fff001fee23 = t242;
    *(uint8_t*)0x7fff001fee22 = t243;
    *(uint8_t*)0x7fff001fee21 = t244;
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
    *(uint8_t*)0x7fff001fef2f = t245;
    *(uint8_t*)0x7fff001fef2e = t246;
    *(uint8_t*)0x7fff001fef2d = t247;
    *(uint8_t*)0x7fff001fef2c = t248;
    *(uint8_t*)0x7fff001fef2b = t249;
    *(uint8_t*)0x7fff001fef2a = t250;
    *(uint8_t*)0x7fff001fef29 = t251;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t252;
    *(uint8_t*)0x7fff001fef3e = t253;
    *(uint8_t*)0x7fff001fef3d = t254;
    *(uint8_t*)0x7fff001fef3c = t255;
    *(uint8_t*)0x7fff001fef3b = t256;
    *(uint8_t*)0x7fff001fef3a = t257;
    *(uint8_t*)0x7fff001fef39 = t258;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t259;
    *(uint8_t*)0x7fff001fef46 = t260;
    *(uint8_t*)0x7fff001fef45 = t261;
    *(uint8_t*)0x7fff001fef44 = t262;
    *(uint8_t*)0x7fff001fef43 = t263;
    *(uint8_t*)0x7fff001fef42 = t264;
    *(uint8_t*)0x7fff001fef41 = t265;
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
    *(uint8_t*)0x7fff001fef67 = t266;
    *(uint8_t*)0x7fff001fef66 = t267;
    *(uint8_t*)0x7fff001fef65 = t268;
    *(uint8_t*)0x7fff001fef64 = t269;
    *(uint8_t*)0x7fff001fef63 = t270;
    *(uint8_t*)0x7fff001fef62 = t271;
    *(uint8_t*)0x7fff001fef61 = t272;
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
    *(uint8_t*)0x7fff001fef97 = t273;
    *(uint8_t*)0x7fff001fef96 = t274;
    *(uint8_t*)0x7fff001fef95 = t275;
    *(uint8_t*)0x7fff001fef94 = t276;
    *(uint8_t*)0x7fff001fef93 = t277;
    *(uint8_t*)0x7fff001fef92 = t278;
    *(uint8_t*)0x7fff001fef91 = t279;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t280;
    *(uint8_t*)0x7fff001fef9e = t281;
    *(uint8_t*)0x7fff001fef9d = t282;
    *(uint8_t*)0x7fff001fef9c = t283;
    *(uint8_t*)0x7fff001fef9b = t284;
    *(uint8_t*)0x7fff001fef9a = t285;
    *(uint8_t*)0x7fff001fef99 = t286;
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
    *(uint8_t*)0x7fff001fefb7 = t287;
    *(uint8_t*)0x7fff001fefb6 = t288;
    *(uint8_t*)0x7fff001fefb5 = t289;
    *(uint8_t*)0x7fff001fefb4 = t290;
    *(uint8_t*)0x7fff001fefb3 = t291;
    *(uint8_t*)0x7fff001fefb2 = t292;
    *(uint8_t*)0x7fff001fefb1 = t293;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403b623d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427952cd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427952db: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1427952ed: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x142795302: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x140d078e8: push rbp
    *(uint8_t*)0x7fff001fee37 = t266;
    *(uint8_t*)0x7fff001fee36 = t267;
    *(uint8_t*)0x7fff001fee35 = t268;
    *(uint8_t*)0x7fff001fee34 = t269;
    *(uint8_t*)0x7fff001fee33 = t270;
    *(uint8_t*)0x7fff001fee32 = t271;
    *(uint8_t*)0x7fff001fee31 = t272;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d0791d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd607dfed10b2214a;

    // 0x140d07957: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc3d3a9cc823ff370;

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
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x3;
    *(uint8_t*)0x7fff001fedb9 = 0xc5;
    *(uint64_t*)0x7fff001fedb8 = v3367;

    // 0x140d07b43: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t294;
    *(uint8_t*)0x7fff001fed9e = t295;
    *(uint8_t*)0x7fff001fed9d = t296;
    *(uint8_t*)0x7fff001fed9c = t297;
    *(uint8_t*)0x7fff001fed9b = t298;
    *(uint8_t*)0x7fff001fed9a = t299;
    *(uint8_t*)0x7fff001fed99 = t300;
    *(uint64_t*)0x7fff001fed98 = v3512;

    // 0x140d07b57: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t301;
    *(uint8_t*)0x7fff001fed96 = t302;
    *(uint8_t*)0x7fff001fed95 = t303;
    *(uint8_t*)0x7fff001fed94 = t304;
    *(uint8_t*)0x7fff001fed93 = t305;
    *(uint8_t*)0x7fff001fed92 = t306;
    *(uint8_t*)0x7fff001fed91 = t307;
    *(uint64_t*)0x7fff001fed90 = v3533;

    // 0x140d07b69: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t308;
    *(uint8_t*)0x7fff001feda6 = t309;
    *(uint8_t*)0x7fff001feda5 = t310;
    *(uint8_t*)0x7fff001feda4 = t311;
    *(uint8_t*)0x7fff001feda3 = t312;
    *(uint8_t*)0x7fff001feda2 = t313;
    *(uint8_t*)0x7fff001feda1 = t314;
    *(uint64_t*)0x7fff001feda0 = v3554;

    // 0x140d07b73: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t315;
    *(uint8_t*)0x7fff001fed8e = t316;
    *(uint8_t*)0x7fff001fed8d = t317;
    *(uint8_t*)0x7fff001fed8c = t318;
    *(uint8_t*)0x7fff001fed8b = t319;
    *(uint8_t*)0x7fff001fed8a = t320;
    *(uint8_t*)0x7fff001fed89 = t321;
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
    *(uint8_t*)0x7fff001fee27 = t322;
    *(uint8_t*)0x7fff001fee26 = t323;
    *(uint8_t*)0x7fff001fee25 = t324;
    *(uint8_t*)0x7fff001fee24 = t325;
    *(uint8_t*)0x7fff001fee23 = t326;
    *(uint8_t*)0x7fff001fee22 = t327;
    *(uint8_t*)0x7fff001fee21 = t328;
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
    *(bytes<0>*)<sym> = t329;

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
    *(bytes<0>*)<sym> = t330;

    // 0x140d07c46: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t331;
    *(uint8_t*)0x7fff001fee0e = t332;
    *(uint8_t*)0x7fff001fee0d = t333;
    *(uint8_t*)0x7fff001fee0c = t334;
    *(uint8_t*)0x7fff001fee0b = t335;
    *(uint8_t*)0x7fff001fee0a = t336;
    *(uint8_t*)0x7fff001fee09 = t337;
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
    *(uint8_t*)0x7fff001fedcf = t338;
    *(uint8_t*)0x7fff001fedce = t339;
    *(uint8_t*)0x7fff001fedcd = t340;
    *(uint8_t*)0x7fff001fedcc = t341;
    *(uint8_t*)0x7fff001fedcb = t342;
    *(uint8_t*)0x7fff001fedca = t343;
    *(uint8_t*)0x7fff001fedc9 = t344;
    *(uint64_t*)0x7fff001fedc8 = v3912;

    // 0x140d07d61: cmp r11, rcx
    *(bytes<0>*)<sym> = t345;

    // 0x140d07d75: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4194;

    // 0x140d07f1c: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x7;
    *(uint8_t*)0x7fff001fee2e = 0xf8;
    *(uint8_t*)0x7fff001fee2d = 0xeb;
    *(uint8_t*)0x7fff001fee2c = 0xa2;
    *(uint8_t*)0x7fff001fee2b = 0x52;
    *(uint8_t*)0x7fff001fee2a = 0x44;
    *(uint8_t*)0x7fff001fee29 = 0x5a;
    *(uint64_t*)0x7fff001fee28 = v4713;

    // 0x140d07f46: mov eax, r9d
    *(bytes<0>*)<sym> = t346;

    // 0x140d07f49: shr eax, cl
    *(bytes<0>*)<sym> = t347;

    // 0x140d07f52: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t348;
    *(uint8_t*)0x7fff001fedfe = t349;
    *(uint8_t*)0x7fff001fedfd = t350;
    *(uint8_t*)0x7fff001fedfc = t351;
    *(uint8_t*)0x7fff001fedfb = t352;
    *(uint8_t*)0x7fff001fedfa = t353;
    *(uint8_t*)0x7fff001fedf9 = t354;
    *(uint64_t*)0x7fff001fedf8 = v4796;

    // 0x140d07f66: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4827;

    // 0x140d07f85: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x7f;
    *(uint8_t*)0x7fff001fedd6 = 0xe0;
    *(uint8_t*)0x7fff001fedd5 = 0x8b;
    *(uint8_t*)0x7fff001fedd4 = 0x2f;
    *(uint8_t*)0x7fff001fedd3 = 0xc6;
    *(uint8_t*)0x7fff001fedd2 = 0x92;
    *(uint8_t*)0x7fff001fedd1 = 0xf6;
    *(uint64_t*)0x7fff001fedd0 = v2820;

    // 0x140d07fc3: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t355;
    *(uint8_t*)0x7fff001fede6 = t356;
    *(uint8_t*)0x7fff001fede5 = t357;
    *(uint8_t*)0x7fff001fede4 = t358;
    *(uint8_t*)0x7fff001fede3 = t335;
    *(uint8_t*)0x7fff001fede2 = t336;
    *(uint8_t*)0x7fff001fede1 = t337;
    *(uint64_t*)0x7fff001fede0 = v4858;

    // 0x140d07ff4: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4598;

    // 0x140d08002: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4654;

    // 0x140d08026: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t359;
    *(uint8_t*)0x7fff001fee26 = t360;
    *(uint8_t*)0x7fff001fee25 = t361;
    *(uint8_t*)0x7fff001fee24 = t362;
    *(uint8_t*)0x7fff001fee23 = t363;
    *(uint8_t*)0x7fff001fee22 = t364;
    *(uint8_t*)0x7fff001fee21 = t365;
    *(uint64_t*)0x7fff001fee20 = v5120;

    // 0x140d08034: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v5098;

    // 0x140d0803d: mov eax, esi
    *(bytes<0>*)<sym> = t366;

    // 0x140d0803f: and eax, ecx
    *(bytes<0>*)<sym> = t367;

    // 0x140d08041: add eax, eax
    *(bytes<0>*)<sym> = t368;

    // 0x140d08043: lea ebx, [rsi + rcx]
    *(bytes<0>*)<sym> = t369;

    // 0x140d0804c: and ebx, r9d
    *(bytes<0>*)<sym> = t370;

    // 0x140d0804f: neg eax
    *(bytes<0>*)<sym> = t371;

    // 0x140d08051: lea r15d, [rsi + rax]
    *(bytes<0>*)<sym> = t372;

    // 0x140d08055: add r15d, 0xc0fcc9e
    *(bytes<0>*)<sym> = t373;

    // 0x140d0805c: and r15d, r9d
    *(bytes<0>*)<sym> = t374;

    // 0x140d0806d: and edx, 0x2c42b6f4
    *(bytes<0>*)<sym> = t375;

    // 0x140d08075: cmp ebx, ecx
    *(bytes<0>*)<sym> = t376;

    // 0x140d0807c: cmp r15d, ebx
    *(bytes<0>*)<sym> = t377;

    // 0x140d08097: mov qword ptr [rbx + r13], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x3;
    *(uint8_t*)0x7fff001ff009 = 0xc5;
    *(uint64_t*)0x7fff001ff008 = v5282;

    // 0x140d0809b: add edi, eax
    *(bytes<0>*)<sym> = t378;

    // 0x140d080a3: lea r13d, [rdi + r14]
    *(bytes<0>*)<sym> = t379;

    // 0x140d080aa: and ebx, r9d
    *(bytes<0>*)<sym> = t380;

    // 0x140d080ad: sub r13d, edx
    *(bytes<0>*)<sym> = t381;

    // 0x140d080b0: sub r13d, ecx
    *(bytes<0>*)<sym> = t382;

    // 0x140d080b3: and r9d, r13d
    *(bytes<0>*)<sym> = t383;

    // 0x140d080cc: cmp ebx, r14d
    *(bytes<0>*)<sym> = t384;

    // 0x140d080d3: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t385;

    // 0x140d080e3: cmp r9d, ebx
    *(bytes<0>*)<sym> = t386;

    // 0x140d080ee: mov qword ptr [rdi], r9
    *(uint8_t*)0x7fff001fee47 = t387;
    *(uint8_t*)0x7fff001fee46 = t388;
    *(uint8_t*)0x7fff001fee45 = t389;
    *(uint8_t*)0x7fff001fee44 = t390;
    *(uint8_t*)0x7fff001fee43 = t391;
    *(uint8_t*)0x7fff001fee42 = t392;
    *(uint8_t*)0x7fff001fee41 = t393;
    *(uint64_t*)0x7fff001fee40 = v5423;

    // 0x140d080f1: mov qword ptr [rdi + 8], r11
    *(uint8_t*)0x7fff001fee4f = t394;
    *(uint8_t*)0x7fff001fee4e = t395;
    *(uint8_t*)0x7fff001fee4d = t396;
    *(uint8_t*)0x7fff001fee4c = t397;
    *(uint8_t*)0x7fff001fee4b = t398;
    *(uint8_t*)0x7fff001fee4a = t399;
    *(uint8_t*)0x7fff001fee49 = t400;
    *(uint64_t*)0x7fff001fee48 = v4946;

    // 0x140d080f5: mov qword ptr [rdi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t401;
    *(uint8_t*)0x7fff001fee76 = t402;
    *(uint8_t*)0x7fff001fee75 = t403;
    *(uint8_t*)0x7fff001fee74 = t404;
    *(uint8_t*)0x7fff001fee73 = t405;
    *(uint8_t*)0x7fff001fee72 = t406;
    *(uint8_t*)0x7fff001fee71 = t407;
    *(uint64_t*)0x7fff001fee70 = v5080;

    // 0x140d080fd: mov qword ptr [rdi + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t408;
    *(uint8_t*)0x7fff001fee96 = t409;
    *(uint8_t*)0x7fff001fee95 = t410;
    *(uint8_t*)0x7fff001fee94 = t411;
    *(uint8_t*)0x7fff001fee93 = t412;
    *(uint8_t*)0x7fff001fee92 = t413;
    *(uint8_t*)0x7fff001fee91 = t414;
    *(uint64_t*)0x7fff001fee90 = v5460;

    // 0x140d08107: or edx, ecx
    *(bytes<0>*)<sym> = t415;

    // 0x140d08109: neg edx
    *(bytes<0>*)<sym> = t416;

    // 0x140d0810b: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t417;

    // 0x140d0812f: movzx eax, al
    *(bytes<0>*)<sym> = t418;
    *(bytes<0>*)<sym> = t419;

    // 0x140d08143: mov qword ptr [rdi + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t420;
    *(uint8_t*)0x7fff001fef2e = t421;
    *(uint8_t*)0x7fff001fef2d = t422;
    *(uint8_t*)0x7fff001fef2c = t423;
    *(uint8_t*)0x7fff001fef2b = t424;
    *(uint8_t*)0x7fff001fef2a = t425;
    *(uint8_t*)0x7fff001fef29 = t426;
    *(uint64_t*)0x7fff001fef28 = v5588;

    // 0x140d081ca: mov qword ptr [r11 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5730;

    // 0x140d081f0: mov qword ptr [r11 + 0x150], r12
    *(uint8_t*)0x7fff001fef97 = t427;
    *(uint8_t*)0x7fff001fef96 = t428;
    *(uint8_t*)0x7fff001fef95 = t429;
    *(uint8_t*)0x7fff001fef94 = t430;
    *(uint8_t*)0x7fff001fef93 = t431;
    *(uint8_t*)0x7fff001fef92 = t432;
    *(uint8_t*)0x7fff001fef91 = t433;
    *(uint64_t*)0x7fff001fef90 = v5765;

    // 0x140d08245: mov qword ptr [r11 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t434;
    *(uint8_t*)0x7fff001fefb6 = t435;
    *(uint8_t*)0x7fff001fefb5 = t436;
    *(uint8_t*)0x7fff001fefb4 = t437;
    *(uint8_t*)0x7fff001fefb3 = t438;
    *(uint8_t*)0x7fff001fefb2 = t439;
    *(uint8_t*)0x7fff001fefb1 = t440;
    *(uint64_t*)0x7fff001fefb0 = v5877;

    // 0x140d0827f: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t441;
    *(uint8_t*)0x7fff001fefde = t442;
    *(uint8_t*)0x7fff001fefdd = t443;
    *(uint8_t*)0x7fff001fefdc = t444;
    *(uint8_t*)0x7fff001fefdb = t445;
    *(uint8_t*)0x7fff001fefda = t446;
    *(uint8_t*)0x7fff001fefd9 = t447;
    *(uint64_t*)0x7fff001fefd8 = v5934;

    // 0x140490283: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x2;
    *(uint64_t*)0x7fff001fee38 = 0x140490288;

    // 0x140490290: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x2;
    *(uint64_t*)0x7fff001feff8 = 0x140490294;

    // 0x14003c5af: push r15
    *(uint8_t*)0x7fff001feff7 = t448;
    *(uint8_t*)0x7fff001feff6 = t449;
    *(uint8_t*)0x7fff001feff5 = t450;
    *(uint8_t*)0x7fff001feff4 = t451;
    *(uint8_t*)0x7fff001feff3 = t452;
    *(uint8_t*)0x7fff001feff2 = t453;
    *(uint8_t*)0x7fff001feff1 = t454;
    *(uint64_t*)0x7fff001feff0 = v6169;

    // 0x14003c5b1: push r14
    *(uint8_t*)0x7fff001fefef = t455;
    *(uint8_t*)0x7fff001fefee = t456;
    *(uint8_t*)0x7fff001fefed = t457;
    *(uint8_t*)0x7fff001fefec = t458;
    *(uint8_t*)0x7fff001fefeb = t459;
    *(uint8_t*)0x7fff001fefea = t460;
    *(uint8_t*)0x7fff001fefe9 = t461;
    *(uint64_t*)0x7fff001fefe8 = v6145;

    // 0x14003c5b3: push r13
    *(uint8_t*)0x7fff001fefe7 = t462;
    *(uint8_t*)0x7fff001fefe6 = t463;
    *(uint8_t*)0x7fff001fefe5 = t464;
    *(uint8_t*)0x7fff001fefe4 = t465;
    *(uint8_t*)0x7fff001fefe3 = t466;
    *(uint8_t*)0x7fff001fefe2 = t467;
    *(uint8_t*)0x7fff001fefe1 = t468;
    *(uint64_t*)0x7fff001fefe0 = v6167;

    // 0x14003c5b5: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6143;

    // 0x14003c5b7: push rsi
    *(uint8_t*)0x7fff001fefd7 = t469;
    *(uint8_t*)0x7fff001fefd6 = t470;
    *(uint8_t*)0x7fff001fefd5 = t471;
    *(uint8_t*)0x7fff001fefd4 = t472;
    *(uint8_t*)0x7fff001fefd3 = t473;
    *(uint8_t*)0x7fff001fefd2 = t474;
    *(uint8_t*)0x7fff001fefd1 = t475;
    *(uint64_t*)0x7fff001fefd0 = v6153;

    // 0x14003c5b8: push rdi
    *(uint8_t*)0x7fff001fefcf = t476;
    *(uint8_t*)0x7fff001fefce = t477;
    *(uint8_t*)0x7fff001fefcd = t478;
    *(uint8_t*)0x7fff001fefcc = t479;
    *(uint8_t*)0x7fff001fefcb = t480;
    *(uint8_t*)0x7fff001fefca = t481;
    *(uint8_t*)0x7fff001fefc9 = t482;
    *(uint64_t*)0x7fff001fefc8 = v6185;

    // 0x14003c5b9: push rbp
    *(uint8_t*)0x7fff001fefc7 = t483;
    *(uint8_t*)0x7fff001fefc6 = t484;
    *(uint8_t*)0x7fff001fefc5 = t485;
    *(uint8_t*)0x7fff001fefc4 = t486;
    *(uint8_t*)0x7fff001fefc3 = t487;
    *(uint8_t*)0x7fff001fefc2 = t488;
    *(uint8_t*)0x7fff001fefc1 = t489;
    *(uint64_t*)0x7fff001fefc0 = v6175;

    // 0x14003c5ba: push rbx
    *(uint8_t*)0x7fff001fefbf = t490;
    *(uint8_t*)0x7fff001fefbe = t491;
    *(uint8_t*)0x7fff001fefbd = t492;
    *(uint8_t*)0x7fff001fefbc = t493;
    *(uint8_t*)0x7fff001fefbb = t494;
    *(uint8_t*)0x7fff001fefba = t495;
    *(uint8_t*)0x7fff001fefb9 = t496;
    *(uint64_t*)0x7fff001fefb8 = v6183;

    // 0x14003c600: mov byte ptr [rsi], al
    *(uint8_t*)0x2e8 = 0x0;

    // 0x14003c602: mov byte ptr [rsi + 0x1f], al
    *(uint8_t*)0x307 = 0x0;

    // 0x14003c656: call rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x3;
    *(uint8_t*)0x7fff001fef39 = 0xc6;
    *(uint64_t*)0x7fff001fef38 = 0x14003c658;

    // 0xb96b3b70878a5402: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t497;
    *(uint8_t*)0xb96b3b70878a5402 = t497;

    // 0xb96b3b70878a5404: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t498;
    *(uint8_t*)0xb96b3b70878a5402 = t498;

    // 0xb96b3b70878a5406: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t499;
    *(uint8_t*)0xb96b3b70878a5402 = t499;

    // 0xb96b3b70878a5408: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t500;
    *(uint8_t*)0xb96b3b70878a5402 = t500;

    // 0xb96b3b70878a540a: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t501;
    *(uint8_t*)0xb96b3b70878a5402 = t501;

    // 0xb96b3b70878a540c: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t502;
    *(uint8_t*)0xb96b3b70878a5402 = t502;

    // 0xb96b3b70878a540e: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t503;
    *(uint8_t*)0xb96b3b70878a5402 = t503;

    // 0xb96b3b70878a5410: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t504;
    *(uint8_t*)0xb96b3b70878a5402 = t504;

    // 0xb96b3b70878a5412: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t505;
    *(uint8_t*)0xb96b3b70878a5402 = t505;

    // 0xb96b3b70878a5414: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t506;
    *(uint8_t*)0xb96b3b70878a5402 = t506;

    // 0xb96b3b70878a5416: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t507;
    *(uint8_t*)0xb96b3b70878a5402 = t507;

    // 0xb96b3b70878a5418: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t508;
    *(uint8_t*)0xb96b3b70878a5402 = t508;

    // 0xb96b3b70878a541a: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t509;
    *(uint8_t*)0xb96b3b70878a5402 = t509;

    // 0xb96b3b70878a541c: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t510;
    *(uint8_t*)0xb96b3b70878a5402 = t510;

    // 0xb96b3b70878a541e: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t511;
    *(uint8_t*)0xb96b3b70878a5402 = t511;

    // 0xb96b3b70878a5420: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t512;
    *(uint8_t*)0xb96b3b70878a5402 = t512;

    // 0xb96b3b70878a5422: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t513;
    *(uint8_t*)0xb96b3b70878a5402 = t513;

    // 0xb96b3b70878a5424: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t514;
    *(uint8_t*)0xb96b3b70878a5402 = t514;

    // 0xb96b3b70878a5426: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t515;
    *(uint8_t*)0xb96b3b70878a5402 = t515;

    // 0xb96b3b70878a5428: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t516;
    *(uint8_t*)0xb96b3b70878a5402 = t516;

    // 0xb96b3b70878a542a: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t517;
    *(uint8_t*)0xb96b3b70878a5402 = t517;

    // 0xb96b3b70878a542c: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t518;
    *(uint8_t*)0xb96b3b70878a5402 = t518;

    // 0xb96b3b70878a542e: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t519;
    *(uint8_t*)0xb96b3b70878a5402 = t519;

    // 0xb96b3b70878a5430: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t520;
    *(uint8_t*)0xb96b3b70878a5402 = t520;

    // 0xb96b3b70878a5432: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t521;
    *(uint8_t*)0xb96b3b70878a5402 = t521;

    // 0xb96b3b70878a5434: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t522;
    *(uint8_t*)0xb96b3b70878a5402 = t522;

    // 0xb96b3b70878a5436: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t523;
    *(uint8_t*)0xb96b3b70878a5402 = t523;

    // 0xb96b3b70878a5438: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t524;
    *(uint8_t*)0xb96b3b70878a5402 = t524;

    // 0xb96b3b70878a543a: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t525;
    *(uint8_t*)0xb96b3b70878a5402 = t525;

    // 0xb96b3b70878a543c: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t526;
    *(uint8_t*)0xb96b3b70878a5402 = t526;

    // 0xb96b3b70878a543e: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t527;
    *(uint8_t*)0xb96b3b70878a5402 = t527;

    // 0xb96b3b70878a5440: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t528;
    *(uint8_t*)0xb96b3b70878a5402 = t528;

    // 0xb96b3b70878a5442: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t529;
    *(uint8_t*)0xb96b3b70878a5402 = t529;

    // 0xb96b3b70878a5444: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t530;
    *(uint8_t*)0xb96b3b70878a5402 = t530;

    // 0xb96b3b70878a5446: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t531;
    *(uint8_t*)0xb96b3b70878a5402 = t531;

    // 0xb96b3b70878a5448: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t532;
    *(uint8_t*)0xb96b3b70878a5402 = t532;

    // 0xb96b3b70878a544a: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t533;
    *(uint8_t*)0xb96b3b70878a5402 = t533;

    // 0xb96b3b70878a544c: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t534;
    *(uint8_t*)0xb96b3b70878a5402 = t534;

    // 0xb96b3b70878a544e: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t535;
    *(uint8_t*)0xb96b3b70878a5402 = t535;

    // 0xb96b3b70878a5450: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t536;
    *(uint8_t*)0xb96b3b70878a5402 = t536;

    // 0xb96b3b70878a5452: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t537;
    *(uint8_t*)0xb96b3b70878a5402 = t537;

    // 0xb96b3b70878a5454: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t538;
    *(uint8_t*)0xb96b3b70878a5402 = t538;

    // 0xb96b3b70878a5456: add byte ptr [rax], al
    *(uint8_t*)0xb96b3b70878a5402 = t539;
    *(uint8_t*)0xb96b3b70878a5402 = t539;
```
