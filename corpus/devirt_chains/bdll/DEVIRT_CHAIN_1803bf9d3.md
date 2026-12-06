# Devirtualized pseudocode — chain bdll_1803bf9d3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bf9d3` |
| seed | `0x9b6fd3c5b7ec4489` |
| insns_emulated | `3965` |
| expected_insns | `1287` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1470` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1197 |
| raw mem_writes | 6730 |
| stmts after lifting | 2779 |
| constant-only writes before fold | 1337 |
| constant-only writes after fold  | 1337 |
| byte-stores coalesced | 146 |
| stmts killed by DCE | 695 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.62 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x180330f00
   rdx = 0x7fff001ff100
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1472
```

## CSE common sub-expressions

```
    t1 = (v3170 * v3155)
    t2 = zext<?>(v3187)
    t3 = zext<?>(v3190)
    t4 = zext<?>(v3199)
    t5 = zext<?>(v3202)
    t6 = zext<?>(v3213)
    t7 = zext<?>(v3221)
    t8 = (v3229 >> 0x1c)
    t9 = (v3251 >> 0x1c)
   t10 = concat(0x0, (((~(v3269) & ~(v3273)) == 1) ? 0x1 : 0x0))
   t11 = concat(0x0, ((v3289 == 0) ? 0x1 : 0x0))
   t12 = zext<?>(v3293)
   t13 = zext<?>(v3302)
   t14 = zext<?>(v3305)
   t15 = zext<?>(v3314)
   t16 = zext<?>(v3323)
   t17 = zext<?>(v3331)
   t18 = zext<?>(v3340)
   t19 = (v3332 << 0x1c)
   t20 = (v3222 | v3348)
   t21 = (v3231 >> 0x38)
   t22 = (v3183 >> 0x38)
   t23 = zext<?>(v3376)
   t24 = concat(extract<63:8>(v3348), ((v3390 == 1) ? 0x1 : 0x0))
   t25 = concat(0x0, ((((~(v3269) & ~(v3273)) == 1) ? 0x1 : 0x0) & ((v3390 == 1) ? 0x1 : 0x0)))
   t26 = concat(extract<63:8>(v3341), (((~(v3403) & ~(v3407)) == 1) ? 0x1 : 0x0))
   t27 = concat(extract<63:8>(v3341), ((((~(v3403) & ~(v3407)) == 1) ? 0x1 : 0x0) | ((((~(v3269) & ~(v3273)) == 1) ? 0x1 : 0x0) & ((v3390 == 1) ? 0x1 : 0x0))))
   t28 = concat(0x0, ((v3423 == 0) ? 0x1 : 0x0))
   t29 = concat(extract<63:8>(v3324), ((v3423 == 1) ? 0x1 : 0x0))
   t30 = concat(0x0, (((v3289 == 0) ? 0x1 : 0x0) & ((v3423 == 1) ? 0x1 : 0x0)))
   t31 = concat(0x0, ((((v3289 == 0) ? 0x1 : 0x0) & ((v3423 == 1) ? 0x1 : 0x0)) | ((v3423 == 0) ? 0x1 : 0x0)))
   t32 = concat(0x0, (((((v3289 == 0) ? 0x1 : 0x0) & ((v3423 == 1) ? 0x1 : 0x0)) | ((v3423 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3369)))
   t33 = concat(extract<63:8>(v3362), (extract<7:0>(v3362) - (((((v3289 == 0) ? 0x1 : 0x0) & ((v3423 == 1) ? 0x1 : 0x0)) | ((v3423 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3369))))
   t34 = (v3459 & v3355)
   t35 = concat(extract<63:8>(v3362), ((extract<7:0>(v3362) - (((((v3289 == 0) ? 0x1 : 0x0) & ((v3423 == 1) ? 0x1 : 0x0)) | ((v3423 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3369))) + ((((~(v3403) & ~(v3407)) == 1) ? 0x1 : 0x0) | ((((~(v3269) & ~(v3273)) == 1) ? 0x1 : 0x0) & ((v3390 == 1) ? 0x1 : 0x0)))))
   t36 = zext<?>(v3477)
   t37 = (v3478 << 0x38)
   t38 = (v3461 | v3480)
   t39 = (v3496 ^ v3494)
   t40 = (v3500 * v3494)
   t41 = (v3511 >> 0x3c)
   t42 = (v3520 >> 0x20)
   t43 = (v3522 >> (zext<64>(extract<7:0>(v3513)) & 0x3f))
   t44 = (v3538 ^ v3536)
   t45 = (v3542 * v3536)
   t46 = (v3553 >> 0x3c)
   t47 = (v3562 >> 0x20)
   t48 = (v3564 >> (zext<64>(extract<7:0>(v3555)) & 0x3f))
   t49 = (v3529 ^ v3507)
   t50 = (v3578 * v3494)
   t51 = (v3571 ^ v3549)
   t52 = (v3589 * v3536)
   t53 = (v3585 ^ v3596)
   t54 = concat(0x0, ((v3631 == 0) ? 0x1 : 0x0))
   t55 = concat(0x0, ((v3631 == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v3648)
   t57 = (v3673 ^ v3658)
   t58 = (v3675 * v3658)
   t59 = (v3686 >> 0x3c)
   t60 = (v3695 >> 0x20)
   t61 = (v3697 >> (zext<64>(extract<7:0>(v3688)) & 0x3f))
   t62 = (v3704 ^ v3682)
   t63 = (v3711 * v3658)
   t64 = (v3718 ^ v3607)
   t65 = concat(0x0, ((v3764 == 0) ? 0x1 : 0x0))
   t66 = concat(0x0, ((v3764 == 1) ? 0x1 : 0x0))
   t67 = zext<?>(v3781)
   t68 = (v3793 ^ v3791)
   t69 = (v3795 * v3791)
   t70 = (v3806 >> 0x3c)
   t71 = (v3815 >> 0x20)
   t72 = (v3817 >> (zext<64>(extract<7:0>(v3808)) & 0x3f))
   t73 = (v3824 ^ v3802)
   t74 = (v3831 * v3791)
   t75 = zext<?>(v3844)
   t76 = (v3838 ^ v3729)
   t77 = concat(0x0, ((v3881 == 0) ? 0x1 : 0x0))
   t78 = concat(0x0, ((v3881 == 1) ? 0x1 : 0x0))
   t79 = (v3911 ^ v3536)
   t80 = (v3913 * v3536)
   t81 = (v3924 >> 0x3c)
   t82 = (v3933 >> 0x20)
   t83 = (v3935 >> (zext<64>(extract<7:0>(v3926)) & 0x3f))
   t84 = (v3942 ^ v3920)
   t85 = (v3949 * v3536)
   t86 = (v3962 ^ v3960)
   t87 = (v3964 * v3960)
   t88 = (v3975 >> 0x3c)
   t89 = (v3984 >> 0x20)
   t90 = (v3986 >> (zext<64>(extract<7:0>(v3977)) & 0x3f))
   t91 = (v3993 ^ v3971)
   t92 = (v4000 * v3960)
   t93 = zext<?>(v4011)
   t94 = (v3956 ^ v4007)
   t95 = (v4037 ^ v4030)
   t96 = concat(0x0, ((v4051 == 0) ? 0x1 : 0x0))
   t97 = (v4079 ^ v4077)
   t98 = (v4092 * v4077)
   t99 = (v4103 >> 0x3c)
  t100 = (v4112 >> 0x20)
  t101 = (v4114 >> (zext<64>(extract<7:0>(v4105)) & 0x3f))
  t102 = (v4121 ^ v4099)
  t103 = (v4128 * v4077)
  t104 = (v4135 ^ v4007)
  t105 = (v4159 ^ v4139)
  t106 = concat(0x0, ((v4173 == 0) ? 0x1 : 0x0))
  t107 = (v4201 ^ v4199)
  t108 = (v4203 * v4199)
  t109 = (v4214 >> 0x3c)
  t110 = (v4223 >> 0x20)
  t111 = (v4225 >> (zext<64>(extract<7:0>(v4216)) & 0x3f))
  t112 = (v4232 ^ v4210)
  t113 = (v4239 * v4199)
  t114 = (v4246 ^ v4146)
  t115 = concat(0x0, ((v4443 == 1) ? 0x1 : 0x0))
  t116 = concat(0x0, ((v4443 == 0) ? 0x1 : 0x0))
  t117 = (v4653 ^ v4651)
  t118 = (v4655 * v4651)
  t119 = (v4666 >> 0x3c)
  t120 = (v4675 >> 0x20)
  t121 = (v4677 >> (zext<64>(extract<7:0>(v4668)) & 0x3f))
  t122 = (v4684 ^ v4662)
  t123 = (v4702 ^ v4700)
  t124 = (v4704 * v4700)
  t125 = (v4715 >> 0x3c)
  t126 = (v4724 >> 0x20)
  t127 = (v4726 >> (zext<64>(extract<7:0>(v4717)) & 0x3f))
  t128 = (v4740 * v4651)
  t129 = (v4733 ^ v4711)
  t130 = (v4746 * v4700)
  t131 = zext<?>(v4768)
  t132 = (v4753 ^ v4742)
  t133 = (v4809 ^ v4800)
  t134 = concat(0x0, ((v4823 == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v4827)
  t136 = (v4839 ^ v4837)
  t137 = (v4852 * v4837)
  t138 = (v4863 >> 0x3c)
  t139 = (v4872 >> 0x20)
  t140 = (v4874 >> (zext<64>(extract<7:0>(v4865)) & 0x3f))
  t141 = (v4881 ^ v4859)
  t142 = (v4888 * v4837)
  t143 = (v4895 ^ v4807)
  t144 = (v4917 ^ v4899)
  t145 = concat(0x0, ((v4931 == 1) ? 0x1 : 0x0))
  t146 = (v4649 ^ v4948)
  t147 = (v4950 * v4948)
  t148 = (v4961 >> 0x3c)
  t149 = (v4970 >> 0x20)
  t150 = (v4972 >> (zext<64>(extract<7:0>(v4963)) & 0x3f))
  t151 = (v4979 ^ v4957)
  t152 = (v4986 * v4948)
  t153 = concat(extract<63:8>(v4997), (((v4823 == 1) ? 0x1 : 0x0) & ((v4931 == 1) ? 0x1 : 0x0)))
  t154 = concat(extract<63:8>(v4997), ((((v4823 == 1) ? 0x1 : 0x0) & ((v4931 == 1) ? 0x1 : 0x0)) & 0x1))
  t155 = (v4993 ^ v4807)
  t156 = (v5020 ^ v5013)
  t157 = concat(0x0, ((v5027 == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v5041)
  t159 = zext<?>(v5044)
  t160 = (v4769 | v5052)
  t161 = zext<?>(v5207)
  t162 = concat(extract<63:8>(v5208), (((v4051 == 0) ? 0x1 : 0x0) | v4196))
  t163 = concat(extract<63:8>(v5208), ((((v4051 == 0) ? 0x1 : 0x0) | v4196) | v4468))
  t164 = zext<?>(v5225)
  t165 = zext<?>(v5228)
  t166 = (v5229 | v5149)
  t167 = (v5236 | v5162)
  t168 = (v5250 * v5243)
  t169 = (v5256 + v5252)
  t170 = (v5022 | v4818)
  t171 = (v5294 + v2055)
  t172 = (v5341 + v2054)
  t173 = (v5266 | v4926)
  t174 = concat(0x0, ((v5391 == 0) ? 0x1 : 0x0))
  t175 = zext<?>(v5403)
  t176 = concat(0x0, (((v3764 == 0) ? 0x1 : 0x0) | v3893))
  t177 = concat(0x0, v3643)
  t178 = concat(0x0, (v3643 | (((v3764 == 0) ? 0x1 : 0x0) | v3893)))
  t179 = zext<?>(v5441)
  t180 = (v5623 & v5610)
  t181 = (v5654 >> 0x27)
  t182 = zext<?>(v5663)
  t183 = concat(0x0, (((~(v5681) & ~(v5685)) == 1) ? 0x1 : 0x0))
  t184 = (v5689 + 0x3c)
  t185 = (v5691 & v5610)
  t186 = zext<?>(v5714)
  t187 = (v5715 << 0x27)
  t188 = (v5723 | v5699)
  t189 = (v5739 - v5730)
  t190 = concat(extract<63:8>(v5664), 0x0)
  t191 = (v5944 & v5610)
  t192 = (v5953 + 0x3c)
  t193 = (v5955 & v5610)
  t194 = zext<?>(v5977)
  t195 = concat(0x0, (((~(v5995) & ~(v5999)) == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v6011)
  t197 = (v6012 << 0x27)
  t198 = (v6020 | v5963)
  t199 = zext<?>(v6040)
  t200 = concat(extract<63:8>(v6041), 0x0)
  t201 = zext<?>(v6050)
  t202 = zext<?>(v6066)
  t203 = concat(extract<63:8>(v6051), -(extract<7:0>((v6043 + v6043))))
  t204 = (v6077 - v6027)
  t205 = concat(extract<63:8>(v6064), 0x0)
  t206 = concat(extract<63:8>(v6051), (-(extract<7:0>((v6043 + v6043))) & 0x1f))
  t207 = concat(0x0, -(zext<?>(v6153)))
  t208 = concat(0x0, (-(zext<?>(v6153)) << 0x5))
  t209 = concat(0x0, ((-(zext<?>(v6153)) << 0x5) | (-(extract<7:0>((v6043 + v6043))) & 0x1f)))
  t210 = (v6216 * v6224)
  t211 = (v6251 - v6226)
  t212 = (v6226 + v6187)
  t213 = (v6322 | v4046)
  t214 = concat(0x0, ((v6329 == 1) ? 0x1 : 0x0))
  t215 = zext<?>(v6335)
  t216 = (v6370 * v6336)
  t217 = (v6362 * v6224)
  t218 = (v6378 - v6372)
  t219 = (v6392 - v6390)
  t220 = (v6390 + v6187)
  t221 = (v6402 + v6412)
  t222 = (v6394 - v6412)
  t223 = (v6546 * v6376)
  t224 = (v6573 * v6224)
  t225 = (v6587 - v6581)
  t226 = (v6599 - v6581)
  t227 = (v6581 + v6249)
  t228 = (v6609 + v6617)
  t229 = (v6601 - v6617)
  t230 = (v6774 * v6224)
  t231 = (v6747 * v6585)
  t232 = (v6249 + v6797)
  t233 = (v6782 - v6797)
  t234 = (v6253 - v6797)
  t235 = (v6801 + v6825)
  t236 = (v6817 - v6825)
  t237 = (v6870 - v6872)
  t238 = (v6882 + v6872)
  t239 = (v7015 ^ v7011)
  t240 = (v7017 * v7011)
  t241 = (v7028 >> 0x3c)
  t242 = (v7037 >> 0x20)
  t243 = (v7039 >> (zext<64>(extract<7:0>(v7030)) & 0x3f))
  t244 = (v7046 ^ v7024)
  t245 = (v7053 * v7011)
  t246 = (v7060 ^ v4007)
  t247 = (v7109 + v7101)
  t248 = (v7111 * v6585)
  t249 = (v7125 ^ v7123)
  t250 = (v7127 * v7123)
  t251 = (v7138 >> 0x3c)
  t252 = (v7147 >> 0x20)
  t253 = (v7149 >> (zext<64>(extract<7:0>(v7140)) & 0x3f))
  t254 = (v7156 ^ v7134)
  t255 = (v7171 * v7123)
  t256 = (v7178 ^ v3607)
  t257 = (v7189 - v7163)
  t258 = (v7163 + v7199)
  t259 = (v7182 - v7203)
  t260 = (v7213 + v7205)
  t261 = (v7225 ^ v7223)
  t262 = (v7227 * v7223)
  t263 = (v7238 >> 0x3c)
  t264 = (v7247 >> 0x20)
  t265 = (v7249 >> (zext<64>(extract<7:0>(v7240)) & 0x3f))
  t266 = (v7256 ^ v7234)
  t267 = (v7263 * v7223)
  t268 = (v7270 ^ v4807)
  t269 = (v7274 - v7163)
  t270 = (v7281 - v7199)
  t271 = (v7215 * v7297)
  t272 = (v7289 - v7299)
  t273 = (v7311 + v7303)
  t274 = (v7299 + v7203)
  t275 = (v7313 * v7329)
  t276 = (v7321 + v7331)
  t277 = (v7343 - v7335)
  t278 = (v7359 + v7335)
  t279 = (v7361 + v7355)
  t280 = (v7355 + v7335)
  t281 = (v7385 - v7377)
  t282 = (v7422 - v6434)
  t283 = (v7432 + v7424)
  t284 = (v7442 | v4186)
  t285 = (v7451 | v7444)
  t286 = (v7453 | v5142)
  t287 = (v7460 | v5162)
  t288 = (v7467 * v7434)
  t289 = (v7474 + v6489)
  t290 = (v7519 - v7512)
  t291 = (v7529 + v7521)
  t292 = (v7548 | v7541)
  t293 = (v7557 | v3883)
  t294 = (v7559 | v7550)
  t295 = (v7566 * v7531)
  t296 = (v7579 - v7573)
  t297 = (v7597 + v7595)
  t298 = (v7531 - v7573)
  t299 = (v7573 + v7512)
  t300 = (v7607 - v7623)
  t301 = (v7615 + v7623)
  t302 = (v7643 + v7635)
  t303 = (v7693 & 0xffffffffffffff00)
  t304 = (v7702 | v7695)
  t305 = (v7711 * v7704)
  t306 = (v7719 * v7717)
  t307 = (v7721 + v7725)
  t308 = (v7713 - v7739)
  t309 = (v7747 + v7725)
  t310 = (v7755 * v6585)
  t311 = (v7725 - v7767)
  t312 = (v7794 - v7739)
  t313 = (v7796 + v7785)
  t314 = (v7804 - v7763)
  t315 = (v7818 - v7814)
  t316 = (v7834 + v7826)
  t317 = (v7836 * v7297)
  t318 = (v7775 - v7814)
  t319 = (v7848 - v7844)
  t320 = (v7864 * v5045)
  t321 = (v7881 - v7739)
  t322 = (v7883 + v7872)
  t323 = (v7891 - v7763)
  t324 = (v7899 - v7814)
  t325 = (v7907 - v7866)
  t326 = (v7915 - v7844)
  t327 = (v7931 + v7923)
  t328 = (v7763 + v7739)
  t329 = (v7941 + v7814)
  t330 = (v7949 + v7844)
  t331 = (v7856 - v7866)
  t332 = (v7957 + v7866)
  t333 = (v7965 - v7983)
  t334 = (v7973 + v7983)
  t335 = (v8003 + v7995)
  t336 = (v8051 + v5298)
  t337 = (v8088 | v8095)
  t338 = (v8053 * v8097)
  t339 = (v8069 + v8104)
  t340 = (v8127 + v5345)
  t341 = (v8129 * v8097)
  t342 = (v8145 + v8153)
  t343 = (v8197 * v8097)
  t344 = (v8211 + v8205)
  t345 = (v8247 - v8240)
  t346 = (v8257 + v8249)
  t347 = (v8269 * v8259)
  t348 = (v8299 - v8295)
  t349 = (v8315 + v8307)
  t350 = (v8259 - v8295)
  t351 = (v8295 + v8240)
  t352 = (v8325 - v8341)
  t353 = (v8333 + v8341)
  t354 = (v8361 + v8353)
  t355 = zext<?>(v8490)
  t356 = zext<?>(v8498)
  t357 = zext<?>(v8503)
  t358 = zext<?>(v8511)
  t359 = (v8512 | v8481)
  t360 = zext<?>(v8526)
  t361 = zext<?>(v8529)
  t362 = zext<?>(v8539)
  t363 = zext<?>(v8547)
  t364 = (v8548 | v8519)
  t365 = (v8555 * v8418)
  t366 = extract<127:64>((zext<?>(v8555) * 0xb17034c49aabb97e))
  t367 = (v8426 * v8562)
  t368 = (v8565 | v8569)
  t369 = (v8564 + v8387)
  t370 = ((v8573 + v8404) + zext<?>(v8582))
  t371 = (v8596 + v8580)
  t372 = ((v8606 + v8588) + zext<?>(v8600))
  t373 = (v8725 * v8773)
  t374 = -(v8775)
  t375 = (v8749 - v8775)
  t376 = (v8779 + v8821)
  t377 = (v8795 - v8821)
  t378 = (v8803 - v8821)
  t379 = (v8811 - v8821)
  t380 = (v8833 * v8857)
  t381 = (v8825 + v8859)
  t382 = (v8841 - v8859)
  t383 = (v8849 - v8859)
  t384 = (v8887 * v8889)
  t385 = (v8863 + v8891)
  t386 = (v8879 - v8891)
  t387 = (v8871 - v8891)
  t388 = (v8895 + v8921)
  t389 = (v8911 - v8921)
  t390 = (v8968 * v8970)
  t391 = (v8976 * v8970)
  t392 = (v8984 * v8982)
  t393 = (v8986 + v8972)
  t394 = (v8998 * v8970)
  t395 = (v8978 * v8966)
  t396 = (v8970 * v8982)
  t397 = (v9004 + v9012)
  t398 = (v9016 + v9012)
  t399 = (v8990 + v9036)
  t400 = (v9028 - v9036)
  t401 = (v9221 + v9213)
  t402 = (v9223 * v8773)
  t403 = (v9243 - v9235)
  t404 = (v9253 + v9235)
  t405 = (v9265 - v9257)
  t406 = (v9257 + v5500)
  t407 = (v9283 + v9275)
  t408 = (v9330 * v8773)
  t409 = -(v9338)
  t410 = (v9350 + v9342)
  t411 = (v9342 - v9360)
  t412 = (v9372 + v9364)
  t413 = (v9374 * v8857)
  t414 = (v9364 - v9382)
  t415 = (v9394 + v9386)
  t416 = (v9396 * v8889)
  t417 = (v9386 - v9404)
  t418 = (v9416 + v9408)
  t419 = (v9408 - v9426)
  t420 = (v9438 + v9430)
  t421 = (v9452 + v9338)
  t422 = (v9460 + v9360)
  t423 = (v9468 + v9382)
  t424 = (v9476 + v9404)
  t425 = (v9484 + v9426)
  t426 = (v9500 + v7401)
  t427 = (v9516 + v9508)
  t428 = zext<?>(v9602)
  t429 = extract<63:56>(v2059)
  t430 = extract<55:48>(v2059)
  t431 = extract<47:40>(v2059)
  t432 = extract<39:32>(v2059)
  t433 = extract<31:24>(v2059)
  t434 = extract<23:16>(v2059)
  t435 = extract<15:8>(v2059)
  t436 = extract<63:56>(v2050)
  t437 = extract<55:48>(v2050)
  t438 = extract<47:40>(v2050)
  t439 = extract<39:32>(v2050)
  t440 = extract<31:24>(v2050)
  t441 = extract<23:16>(v2050)
  t442 = extract<15:8>(v2050)
  t443 = extract<63:56>(v2056)
  t444 = extract<55:48>(v2056)
  t445 = extract<47:40>(v2056)
  t446 = extract<39:32>(v2056)
  t447 = extract<31:24>(v2056)
  t448 = extract<23:16>(v2056)
  t449 = extract<15:8>(v2056)
  t450 = extract<63:56>(v2048)
  t451 = extract<55:48>(v2048)
  t452 = extract<47:40>(v2048)
  t453 = extract<39:32>(v2048)
  t454 = extract<31:24>(v2048)
  t455 = extract<23:16>(v2048)
  t456 = extract<15:8>(v2048)
  t457 = extract<63:56>(v2049)
  t458 = extract<55:48>(v2049)
  t459 = extract<47:40>(v2049)
  t460 = extract<39:32>(v2049)
  t461 = extract<31:24>(v2049)
  t462 = extract<23:16>(v2049)
  t463 = extract<15:8>(v2049)
  t464 = extract<63:56>(v2055)
  t465 = extract<55:48>(v2055)
  t466 = extract<47:40>(v2055)
  t467 = extract<39:32>(v2055)
  t468 = extract<31:24>(v2055)
  t469 = extract<23:16>(v2055)
  t470 = extract<15:8>(v2055)
  t471 = extract<63:56>(v2054)
  t472 = extract<55:48>(v2054)
  t473 = extract<47:40>(v2054)
  t474 = extract<39:32>(v2054)
  t475 = extract<31:24>(v2054)
  t476 = extract<23:16>(v2054)
  t477 = extract<15:8>(v2054)
  t478 = extract<63:56>(v2051)
  t479 = extract<55:48>(v2051)
  t480 = extract<47:40>(v2051)
  t481 = extract<39:32>(v2051)
  t482 = extract<31:24>(v2051)
  t483 = extract<23:16>(v2051)
  t484 = extract<15:8>(v2051)
  t485 = extract<63:56>(v2247)
  t486 = extract<55:48>(v2247)
  t487 = extract<47:40>(v2247)
  t488 = extract<39:32>(v2247)
  t489 = extract<31:24>(v2247)
  t490 = extract<23:16>(v2247)
  t491 = extract<15:8>(v2247)
  t492 = extract<63:56>(v2058)
  t493 = extract<55:48>(v2058)
  t494 = extract<47:40>(v2058)
  t495 = extract<39:32>(v2058)
  t496 = extract<31:24>(v2058)
  t497 = extract<23:16>(v2058)
  t498 = extract<15:8>(v2058)
  t499 = extract<63:56>(v2053)
  t500 = extract<55:48>(v2053)
  t501 = extract<47:40>(v2053)
  t502 = extract<39:32>(v2053)
  t503 = extract<31:24>(v2053)
  t504 = extract<23:16>(v2053)
  t505 = extract<15:8>(v2053)
  t506 = extract<63:56>(v2057)
  t507 = extract<55:48>(v2057)
  t508 = extract<47:40>(v2057)
  t509 = extract<39:32>(v2057)
  t510 = extract<31:24>(v2057)
  t511 = extract<23:16>(v2057)
  t512 = extract<15:8>(v2057)
  t513 = extract<63:56>(v3155)
  t514 = extract<55:48>(v3155)
  t515 = extract<47:40>(v3155)
  t516 = extract<39:32>(v3155)
  t517 = extract<31:24>(v3155)
  t518 = extract<23:16>(v3155)
  t519 = extract<15:8>(v3155)
  t520 = extract<31:0>(v3185)
  t521 = (v3187 - extract<31:0>(v3183))
  t522 = extract<31:0>(v3183)
  t523 = -(v3199)
  t524 = (v3202 & 0xfffffff)
  t525 = (v3190 & 0xfffffff)
  t526 = extract<63:56>(v3185)
  t527 = extract<55:48>(v3185)
  t528 = extract<47:40>(v3185)
  t529 = extract<39:32>(v3185)
  t530 = extract<31:24>(v3185)
  t531 = extract<23:16>(v3185)
  t532 = extract<15:8>(v3185)
  t533 = (v3213 - v3221)
  t534 = (extract<31:0>(v3253) + extract<31:0>(v3291))
  t535 = extract<31:0>(v3244)
  t536 = (v3302 - v3293)
  t537 = -(v3293)
  t538 = (v3314 & 0xfffffff)
  t539 = (v3305 + extract<31:0>(v3275))
  t540 = (0xfffffff & v3331)
  t541 = (extract<31:0>(v3244) + extract<31:0>(v3275))
  t542 = (v3376 & 0xfffffff)
  t543 = (v3323 - v3340)
  t544 = ((extract<7:0>(v3362) - (((((v3289 == 0) ? 0x1 : 0x0) & ((v3423 == 1) ? 0x1 : 0x0)) | ((v3423 == 0) ? 0x1 : 0x0)) + extract<7:0>(v3369))) + ((((~(v3403) & ~(v3407)) == 1) ? 0x1 : 0x0) | ((((~(v3269) & ~(v3273)) == 1) ? 0x1 : 0x0) & ((v3390 == 1) ? 0x1 : 0x0))))
  t545 = zext<?>(v3476)
  t546 = (v3600 - v3609)
  t547 = extract<31:0>(v3646)
  t548 = ((v3631 == 1) ? 0x1 : 0x0)
  t549 = extract<63:56>(v3540)
  t550 = extract<55:48>(v3540)
  t551 = extract<47:40>(v3540)
  t552 = extract<39:32>(v3540)
  t553 = extract<31:24>(v3540)
  t554 = extract<23:16>(v3540)
  t555 = extract<15:8>(v3540)
  t556 = extract<63:56>(v3607)
  t557 = extract<55:48>(v3607)
  t558 = extract<47:40>(v3607)
  t559 = extract<39:32>(v3607)
  t560 = extract<31:24>(v3607)
  t561 = extract<23:16>(v3607)
  t562 = extract<15:8>(v3607)
  t563 = (v3722 - v3742)
  t564 = extract<31:0>(v3779)
  t565 = ((v3764 == 1) ? 0x1 : 0x0)
  t566 = (v3781 & v3648)
  t567 = (v3852 - v3859)
  t568 = (v3844 & extract<31:0>(v3898))
  t569 = extract<63:56>(v4012)
  t570 = extract<55:48>(v4012)
  t571 = extract<47:40>(v4012)
  t572 = extract<39:32>(v4012)
  t573 = extract<31:24>(v4011)
  t574 = extract<23:16>(v4011)
  t575 = extract<15:8>(v4011)
  t576 = extract<63:56>(v4046)
  t577 = extract<55:48>(v4046)
  t578 = extract<47:40>(v4046)
  t579 = extract<39:32>(v4046)
  t580 = extract<31:24>(v4046)
  t581 = extract<23:16>(v4046)
  t582 = extract<15:8>(v4046)
  t583 = extract<63:56>(v3181)
  t584 = extract<55:48>(v3181)
  t585 = extract<47:40>(v3181)
  t586 = extract<39:32>(v3181)
  t587 = extract<31:24>(v3181)
  t588 = extract<23:16>(v3181)
  t589 = extract<15:8>(v3181)
  t590 = extract<63:56>(v4007)
  t591 = extract<55:48>(v4007)
  t592 = extract<47:40>(v4007)
  t593 = extract<39:32>(v4007)
  t594 = extract<31:24>(v4007)
  t595 = extract<23:16>(v4007)
  t596 = extract<15:8>(v4007)
  t597 = extract<63:56>(v4168)
  t598 = extract<55:48>(v4168)
  t599 = extract<47:40>(v4168)
  t600 = extract<39:32>(v4168)
  t601 = extract<31:24>(v4168)
  t602 = extract<23:16>(v4168)
  t603 = extract<15:8>(v4168)
  t604 = (v4367 - v4421)
  t605 = (v4011 & 0x1)
  t606 = extract<63:56>(v4769)
  t607 = extract<55:48>(v4769)
  t608 = extract<47:40>(v4769)
  t609 = extract<39:32>(v4769)
  t610 = extract<31:24>(v4768)
  t611 = extract<23:16>(v4768)
  t612 = extract<15:8>(v4768)
  t613 = extract<31:0>(v4825)
  t614 = ((v4823 == 1) ? 0x1 : 0x0)
  t615 = extract<63:56>(v4649)
  t616 = extract<55:48>(v4649)
  t617 = extract<47:40>(v4649)
  t618 = extract<39:32>(v4649)
  t619 = extract<31:24>(v4649)
  t620 = extract<23:16>(v4649)
  t621 = extract<15:8>(v4649)
  t622 = extract<63:56>(v4807)
  t623 = extract<55:48>(v4807)
  t624 = extract<47:40>(v4807)
  t625 = extract<39:32>(v4807)
  t626 = extract<31:24>(v4807)
  t627 = extract<23:16>(v4807)
  t628 = extract<15:8>(v4807)
  t629 = ((v5027 == 1) ? 0x1 : 0x0)
  t630 = extract<31:0>(v5031)
  t631 = ((((v4823 == 1) ? 0x1 : 0x0) & ((v4931 == 1) ? 0x1 : 0x0)) & 0x1)
  t632 = zext<?>(v5040)
  t633 = (v5041 & extract<31:0>(v5031))
  t634 = extract<63:56>(v5045)
  t635 = extract<55:48>(v5045)
  t636 = extract<47:40>(v5045)
  t637 = extract<39:32>(v5045)
  t638 = extract<31:24>(v5044)
  t639 = extract<23:16>(v5044)
  t640 = extract<15:8>(v5044)
  t641 = extract<63:56>(v5162)
  t642 = extract<55:48>(v5162)
  t643 = extract<47:40>(v5162)
  t644 = extract<39:32>(v5162)
  t645 = extract<31:24>(v5162)
  t646 = extract<23:16>(v5162)
  t647 = extract<15:8>(v5162)
  t648 = extract<31:0>(v5205)
  t649 = ((((v4051 == 0) ? 0x1 : 0x0) | v4196) | v4468)
  t650 = zext<?>(v5224)
  t651 = (v5225 & 0x1)
  t652 = extract<63:56>(v5298)
  t653 = extract<55:48>(v5298)
  t654 = extract<47:40>(v5298)
  t655 = extract<39:32>(v5298)
  t656 = extract<31:24>(v5298)
  t657 = extract<23:16>(v5298)
  t658 = extract<15:8>(v5298)
  t659 = extract<63:56>(v5345)
  t660 = extract<55:48>(v5345)
  t661 = extract<47:40>(v5345)
  t662 = extract<39:32>(v5345)
  t663 = extract<31:24>(v5345)
  t664 = extract<23:16>(v5345)
  t665 = extract<15:8>(v5345)
  t666 = ((v5391 == 0) ? 0x1 : 0x0)
  t667 = zext<?>(v5402)
  t668 = (v3643 | (((v3764 == 0) ? 0x1 : 0x0) | v3893))
  t669 = zext<?>(v5440)
  t670 = extract<63:56>(v5485)
  t671 = extract<55:48>(v5485)
  t672 = extract<47:40>(v5485)
  t673 = extract<39:32>(v5485)
  t674 = extract<31:24>(v5485)
  t675 = extract<23:16>(v5485)
  t676 = extract<15:8>(v5485)
  t677 = extract<63:56>(v5513)
  t678 = extract<55:48>(v5513)
  t679 = extract<47:40>(v5513)
  t680 = extract<39:32>(v5513)
  t681 = extract<31:24>(v5513)
  t682 = extract<23:16>(v5513)
  t683 = extract<15:8>(v5513)
  t684 = extract<63:56>(v5526)
  t685 = extract<55:48>(v5526)
  t686 = extract<47:40>(v5526)
  t687 = extract<39:32>(v5526)
  t688 = extract<31:24>(v5526)
  t689 = extract<23:16>(v5526)
  t690 = extract<15:8>(v5526)
  t691 = extract<31:0>(v5656)
  t692 = -(v5625)
  t693 = (v5699 - 0x3c)
  t694 = ((extract<31:0>(v5687) + v5663) + zext<?>(v5708))
  t695 = -(v5946)
  t696 = (v5963 - v5946)
  t697 = ((extract<31:0>(v6001) + v5977) + zext<?>(v6005))
  t698 = extract<31:0>(v5755)
  t699 = extract<31:0>((v6043 + v6043))
  t700 = -((-(extract<7:0>((v6043 + v6043))) & 0x1f))
  t701 = (extract<31:0>(v6333) & extract<31:0>(v6331))
  t702 = extract<63:56>(v6585)
  t703 = extract<55:48>(v6585)
  t704 = extract<47:40>(v6585)
  t705 = extract<39:32>(v6585)
  t706 = extract<31:24>(v6335)
  t707 = extract<23:16>(v6335)
  t708 = extract<15:8>(v6335)
  t709 = extract<63:56>(v6886)
  t710 = extract<55:48>(v6886)
  t711 = extract<47:40>(v6886)
  t712 = extract<39:32>(v6886)
  t713 = extract<31:24>(v6886)
  t714 = extract<23:16>(v6886)
  t715 = extract<15:8>(v6886)
  t716 = extract<63:56>(v7064)
  t717 = extract<55:48>(v7064)
  t718 = extract<47:40>(v7064)
  t719 = extract<39:32>(v7064)
  t720 = extract<31:24>(v7064)
  t721 = extract<23:16>(v7064)
  t722 = extract<15:8>(v7064)
  t723 = extract<63:56>(v7401)
  t724 = extract<55:48>(v7401)
  t725 = extract<47:40>(v7401)
  t726 = extract<39:32>(v7401)
  t727 = extract<31:24>(v7401)
  t728 = extract<23:16>(v7401)
  t729 = extract<15:8>(v7401)
  t730 = extract<63:56>(v7409)
  t731 = extract<55:48>(v7409)
  t732 = extract<47:40>(v7409)
  t733 = extract<39:32>(v7409)
  t734 = extract<31:24>(v7409)
  t735 = extract<23:16>(v7409)
  t736 = extract<15:8>(v7409)
  t737 = extract<63:56>(v7478)
  t738 = extract<55:48>(v7478)
  t739 = extract<47:40>(v7478)
  t740 = extract<39:32>(v7478)
  t741 = extract<31:24>(v7478)
  t742 = extract<23:16>(v7478)
  t743 = extract<15:8>(v7478)
  t744 = extract<63:56>(v7657)
  t745 = extract<55:48>(v7657)
  t746 = extract<47:40>(v7657)
  t747 = extract<39:32>(v7657)
  t748 = extract<31:24>(v7657)
  t749 = extract<23:16>(v7657)
  t750 = extract<15:8>(v7657)
  t751 = extract<63:56>(v8019)
  t752 = extract<55:48>(v8019)
  t753 = extract<47:40>(v8019)
  t754 = extract<39:32>(v8019)
  t755 = extract<31:24>(v8019)
  t756 = extract<23:16>(v8019)
  t757 = extract<15:8>(v8019)
  t758 = extract<63:56>(v8108)
  t759 = extract<55:48>(v8108)
  t760 = extract<47:40>(v8108)
  t761 = extract<39:32>(v8108)
  t762 = extract<31:24>(v8108)
  t763 = extract<23:16>(v8108)
  t764 = extract<15:8>(v8108)
  t765 = extract<63:56>(v8157)
  t766 = extract<55:48>(v8157)
  t767 = extract<47:40>(v8157)
  t768 = extract<39:32>(v8157)
  t769 = extract<31:24>(v8157)
  t770 = extract<23:16>(v8157)
  t771 = extract<15:8>(v8157)
  t772 = extract<63:56>(v8219)
  t773 = extract<55:48>(v8219)
  t774 = extract<47:40>(v8219)
  t775 = extract<39:32>(v8219)
  t776 = extract<31:24>(v8219)
  t777 = extract<23:16>(v8219)
  t778 = extract<15:8>(v8219)
  t779 = extract<63:56>(v8269)
  t780 = extract<55:48>(v8269)
  t781 = extract<47:40>(v8269)
  t782 = extract<39:32>(v8269)
  t783 = extract<31:24>(v8269)
  t784 = extract<23:16>(v8269)
  t785 = extract<15:8>(v8269)
  t786 = extract<63:56>(v8377)
  t787 = extract<55:48>(v8377)
  t788 = extract<47:40>(v8377)
  t789 = extract<39:32>(v8377)
  t790 = extract<31:24>(v8377)
  t791 = extract<23:16>(v8377)
  t792 = extract<15:8>(v8377)
  t793 = (extract<31:0>(v8488) & extract<31:0>(v5031))
  t794 = (v8498 & 0x1)
  t795 = (v8490 & v8503)
  t796 = (v8526 & 0x1)
  t797 = (extract<31:0>(v8537) & extract<31:0>(v3646))
  t798 = (v8539 & v8529)
  t799 = extract<63:56>(v8616)
  t800 = extract<55:48>(v8616)
  t801 = extract<47:40>(v8616)
  t802 = extract<39:32>(v8616)
  t803 = extract<31:24>(v8616)
  t804 = extract<23:16>(v8616)
  t805 = extract<15:8>(v8616)
  t806 = extract<63:56>(v8608)
  t807 = extract<55:48>(v8608)
  t808 = extract<47:40>(v8608)
  t809 = extract<39:32>(v8608)
  t810 = extract<31:24>(v8608)
  t811 = extract<23:16>(v8608)
  t812 = extract<15:8>(v8608)
  t813 = extract<63:56>(v8598)
  t814 = extract<55:48>(v8598)
  t815 = extract<47:40>(v8598)
  t816 = extract<39:32>(v8598)
  t817 = extract<31:24>(v8598)
  t818 = extract<23:16>(v8598)
  t819 = extract<15:8>(v8598)
  t820 = extract<63:56>(v8947)
  t821 = extract<55:48>(v8947)
  t822 = extract<47:40>(v8947)
  t823 = extract<39:32>(v8947)
  t824 = extract<31:24>(v8947)
  t825 = extract<23:16>(v8947)
  t826 = extract<15:8>(v8947)
  t827 = extract<63:56>(v9060)
  t828 = extract<55:48>(v9060)
  t829 = extract<47:40>(v9060)
  t830 = extract<39:32>(v9060)
  t831 = extract<31:24>(v9060)
  t832 = extract<23:16>(v9060)
  t833 = extract<15:8>(v9060)
  t834 = extract<63:56>(v9297)
  t835 = extract<55:48>(v9297)
  t836 = extract<47:40>(v9297)
  t837 = extract<39:32>(v9297)
  t838 = extract<31:24>(v9297)
  t839 = extract<23:16>(v9297)
  t840 = extract<15:8>(v9297)
  t841 = concat(v8658, v8659, v8660, v8661, v8662, v8663, v8664, v8665, v8669, v8670, v8671, v8672, v8673, v8674, v8675, v8676)
  t842 = extract<7:0>(v9607)
  t843 = (0x2 * extract<7:0>(v9607))
  t844 = (0x3 * extract<7:0>(v9607))
  t845 = (0x4 * extract<7:0>(v9607))
  t846 = (0x5 * extract<7:0>(v9607))
  t847 = (0x6 * extract<7:0>(v9607))
  t848 = (0x7 * extract<7:0>(v9607))
  t849 = (0x8 * extract<7:0>(v9607))
  t850 = (0x9 * extract<7:0>(v9607))
  t851 = (0xa * extract<7:0>(v9607))
  t852 = (0xb * extract<7:0>(v9607))
  t853 = (0xc * extract<7:0>(v9607))
  t854 = (0xd * extract<7:0>(v9607))
  t855 = (0xe * extract<7:0>(v9607))
  t856 = (0xf * extract<7:0>(v9607))
  t857 = (0x10 * extract<7:0>(v9607))
  t858 = (0x11 * extract<7:0>(v9607))
  t859 = (0x12 * extract<7:0>(v9607))
  t860 = (0x13 * extract<7:0>(v9607))
  t861 = (0x14 * extract<7:0>(v9607))
  t862 = (0x15 * extract<7:0>(v9607))
  t863 = (0x16 * extract<7:0>(v9607))
  t864 = (0x17 * extract<7:0>(v9607))
  t865 = (0x18 * extract<7:0>(v9607))
  t866 = (0x19 * extract<7:0>(v9607))
  t867 = (0x1a * extract<7:0>(v9607))
  t868 = (0x1b * extract<7:0>(v9607))
  t869 = (0x1c * extract<7:0>(v9607))
  t870 = (0x1d * extract<7:0>(v9607))
  t871 = (0x1e * extract<7:0>(v9607))
  t872 = (0x1f * extract<7:0>(v9607))
  t873 = (0x20 * extract<7:0>(v9607))
  t874 = (0x21 * extract<7:0>(v9607))
  t875 = (0x22 * extract<7:0>(v9607))
  t876 = (0x23 * extract<7:0>(v9607))
  t877 = (0x24 * extract<7:0>(v9607))
  t878 = (0x25 * extract<7:0>(v9607))
  t879 = (0x26 * extract<7:0>(v9607))
  t880 = (0x27 * extract<7:0>(v9607))
  t881 = (0x28 * extract<7:0>(v9607))
  t882 = (0x29 * extract<7:0>(v9607))
  t883 = (0x2a * extract<7:0>(v9607))
  t884 = (0x2b * extract<7:0>(v9607))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801a4e01: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180cf1c97: mov rbp, rsp
    rbp = v2770;

    // 0x180cf1ca1: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x180cf1ca9: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180cf1cf7: mov rcx, rdx
    rcx = v2856;

    // 0x180cf1d0a: imul rdx, r15
    rdx = v2887;

    // 0x180cf1d0e: mov r10, rdx
    r10 = v2895;

    // 0x180cf1d23: mov r9, rdx
    r9 = v2918;

    // 0x180cf1d2a: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x180cf1d5e: mov rdx, rdi
    rdx = v2933;

    // 0x180cf1d6e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180cf1d8b: add rdx, rsi
    rdx = v3058;

    // 0x180cf1db9: imul rsi, r9
    rsi = v3084;

    // 0x180cf1dc1: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180cf1ddd: imul rcx, rax
    rcx = t1;

    // 0x180cf1de1: mov r13, rcx
    r13 = v3177;

    // 0x180cf1de4: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180cf1de9: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x180cf1df1: mov eax, esi
    rax = t2;

    // 0x180cf1df3: sub eax, ecx
    rax = t3;

    // 0x180cf1df5: mov r8d, ecx
    r8 = t4;

    // 0x180cf1df8: neg r8d
    r8 = t5;

    // 0x180cf1e00: and r8d, edx
    r8 = t6;

    // 0x180cf1e03: and eax, edx
    rax = t7;

    // 0x180cf1e05: mov r10, rsi
    r10 = v3185;

    // 0x180cf1e08: mov r11, rsi
    r11 = v3185;

    // 0x180cf1e12: shr r10, 0x1c
    r10 = t8;

    // 0x180cf1e16: mov rdi, rcx
    rdi = v3183;

    // 0x180cf1e19: shr rdi, 0x1c
    rdi = t9;

    // 0x180cf1e22: seta bl
    rbx = t10;

    // 0x180cf1e2a: setne sil
    rsi = t11;

    // 0x180cf1e2e: add edi, esi
    rdi = t12;

    // 0x180cf1e30: mov r8d, r10d
    r8 = t13;

    // 0x180cf1e33: sub r8d, edi
    r8 = t14;

    // 0x180cf1e36: neg edi
    rdi = t15;

    // 0x180cf1e38: and edi, edx
    rdi = t16;

    // 0x180cf1e3a: add r8d, ebx
    r8 = t17;

    // 0x180cf1e3d: and edx, r8d
    rdx = t18;

    // 0x180cf1e40: shl r8, 0x1c
    r8 = t19;

    // 0x180cf1e44: or rax, r8
    rax = t20;

    // 0x180cf1e47: shr r11, 0x38
    r11 = t21;

    // 0x180cf1e4b: shr rcx, 0x38
    rcx = t22;

    // 0x180cf1e4f: add r10d, ebx
    r10 = t23;

    // 0x180cf1e59: sete r8b
    r8 = t24;

    // 0x180cf1e5d: and bl, r8b
    rbx = t25;

    // 0x180cf1e62: seta dl
    rdx = t26;

    // 0x180cf1e65: or dl, bl
    rdx = t27;

    // 0x180cf1e69: setne bl
    rbx = t28;

    // 0x180cf1e6c: sete dil
    rdi = t29;

    // 0x180cf1e70: and sil, dil
    rsi = t30;

    // 0x180cf1e73: or sil, bl
    rsi = t31;

    // 0x180cf1e76: add sil, cl
    rsi = t32;

    // 0x180cf1e79: sub r11b, sil
    r11 = t33;

    // 0x180cf1e86: and rcx, rax
    rcx = t34;

    // 0x180cf1e89: add r11b, dl
    r11 = t35;

    // 0x180cf1e8c: movzx eax, r11b
    rax = t36;

    // 0x180cf1e90: shl rax, 0x38
    rax = t37;

    // 0x180cf1e94: or rcx, rax
    rcx = t38;

    // 0x180cf1ea1: mov rdi, rcx
    rdi = v3487;

    // 0x180cf1ea4: mov r10, rcx
    r10 = v3487;

    // 0x180cf1ea7: xor rdi, rsi
    rdi = t39;

    // 0x180cf1eaa: imul rdi, rsi
    rdi = t40;

    // 0x180cf1eae: mov rcx, rdi
    rcx = v3507;

    // 0x180cf1eb1: shr rcx, 0x3c
    rcx = t41;

    // 0x180cf1eb5: mov rdx, rdi
    rdx = v3507;

    // 0x180cf1eb8: shr rdx, 0x20
    rdx = t42;

    // 0x180cf1ebc: shr rdx, cl
    rdx = t43;

    // 0x180cf1ec9: mov r8, r10
    r8 = v3498;

    // 0x180cf1ecc: mov r11, r10
    r11 = v3498;

    // 0x180cf1ecf: xor r8, rax
    r8 = t44;

    // 0x180cf1ed2: imul r8, rax
    r8 = t45;

    // 0x180cf1ed6: mov rcx, r8
    rcx = v3549;

    // 0x180cf1ed9: shr rcx, 0x3c
    rcx = t46;

    // 0x180cf1edd: mov r10, r8
    r10 = v3549;

    // 0x180cf1ee0: shr r10, 0x20
    r10 = t47;

    // 0x180cf1ee4: shr r10, cl
    r10 = t48;

    // 0x180cf1ee7: xor rdx, rdi
    rdx = t49;

    // 0x180cf1eea: imul rdx, rsi
    rdx = t50;

    // 0x180cf1eee: xor r10, r8
    r10 = t51;

    // 0x180cf1ef1: imul r10, rax
    r10 = t52;

    // 0x180cf1ef5: xor rdx, r10
    rdx = t53;

    // 0x180cf1ef8: mov r8, r10
    r8 = v3596;

    // 0x180cf1f0c: setne dil
    rdi = t54;

    // 0x180cf1f17: sete sil
    rsi = t55;

    // 0x180cf1f1b: mov ebx, esi
    rbx = t56;

    // 0x180cf1f2d: mov r10, r11
    r10 = v3540;

    // 0x180cf1f37: mov rsi, r11
    rsi = v3540;

    // 0x180cf1f3a: xor rsi, rdx
    rsi = t57;

    // 0x180cf1f3d: imul rsi, rdx
    rsi = t58;

    // 0x180cf1f41: mov rcx, rsi
    rcx = v3682;

    // 0x180cf1f44: shr rcx, 0x3c
    rcx = t59;

    // 0x180cf1f48: mov rdi, rsi
    rdi = v3682;

    // 0x180cf1f4b: shr rdi, 0x20
    rdi = t60;

    // 0x180cf1f4f: shr rdi, cl
    rdi = t61;

    // 0x180cf1f52: xor rdi, rsi
    rdi = t62;

    // 0x180cf1f55: imul rdi, rdx
    rdi = t63;

    // 0x180cf1f59: xor rdi, r8
    rdi = t64;

    // 0x180cf1f5c: mov r11, r8
    r11 = v3607;

    // 0x180cf1f77: setne sil
    rsi = t65;

    // 0x180cf1f82: sete dl
    rdx = t66;

    // 0x180cf1f85: mov r8d, edx
    r8 = t67;

    // 0x180cf1f98: mov rsi, r10
    rsi = v3660;

    // 0x180cf1f9b: xor rsi, rdx
    rsi = t68;

    // 0x180cf1f9e: imul rsi, rdx
    rsi = t69;

    // 0x180cf1fa2: mov rcx, rsi
    rcx = v3802;

    // 0x180cf1fa5: shr rcx, 0x3c
    rcx = t70;

    // 0x180cf1fa9: mov rdi, rsi
    rdi = v3802;

    // 0x180cf1fac: shr rdi, 0x20
    rdi = t71;

    // 0x180cf1fb0: shr rdi, cl
    rdi = t72;

    // 0x180cf1fb3: xor rdi, rsi
    rdi = t73;

    // 0x180cf1fb6: imul rdi, rdx
    rdi = t74;

    // 0x180cf1fba: mov r9d, r8d
    r9 = t67;

    // 0x180cf1fbd: and r9d, ebx
    r9 = t75;

    // 0x180cf1fc0: xor rdi, r11
    rdi = t76;

    // 0x180cf1fd4: setne sil
    rsi = t77;

    // 0x180cf1fdf: sete dl
    rdx = t78;

    // 0x180cf1fe2: mov rdi, rdx
    rdi = v3896;

    // 0x180cf1fec: mov rsi, r13
    rsi = v3181;

    // 0x180cf1fef: xor rsi, rax
    rsi = t79;

    // 0x180cf1ff2: imul rsi, rax
    rsi = t80;

    // 0x180cf1ff6: mov rcx, rsi
    rcx = v3920;

    // 0x180cf1ff9: shr rcx, 0x3c
    rcx = t81;

    // 0x180cf1ffd: mov rdx, rsi
    rdx = v3920;

    // 0x180cf2000: shr rdx, 0x20
    rdx = t82;

    // 0x180cf2004: shr rdx, cl
    rdx = t83;

    // 0x180cf2007: xor rdx, rsi
    rdx = t84;

    // 0x180cf200a: imul rdx, rax
    rdx = t85;

    // 0x180cf2018: mov rsi, r13
    rsi = v3181;

    // 0x180cf201b: xor rsi, rax
    rsi = t86;

    // 0x180cf201e: imul rsi, rax
    rsi = t87;

    // 0x180cf2022: mov rcx, rsi
    rcx = v3971;

    // 0x180cf2025: shr rcx, 0x3c
    rcx = t88;

    // 0x180cf2029: mov r8, rsi
    r8 = v3971;

    // 0x180cf202c: shr r8, 0x20
    r8 = t89;

    // 0x180cf2030: shr r8, cl
    r8 = t90;

    // 0x180cf2033: xor r8, rsi
    r8 = t91;

    // 0x180cf2036: imul r8, rax
    r8 = t92;

    // 0x180cf203a: and r9d, edi
    r9 = t93;

    // 0x180cf2044: xor rdx, r8
    rdx = t94;

    // 0x180cf2053: xor rcx, rdx
    rcx = t95;

    // 0x180cf205a: setne al
    rax = t96;

    // 0x180cf206e: mov rdx, r13
    rdx = v3181;

    // 0x180cf2078: xor rdx, rax
    rdx = t97;

    // 0x180cf207b: imul rdx, rax
    rdx = t98;

    // 0x180cf207f: mov rcx, rdx
    rcx = v4099;

    // 0x180cf2082: shr rcx, 0x3c
    rcx = t99;

    // 0x180cf2086: mov rsi, rdx
    rsi = v4099;

    // 0x180cf2089: shr rsi, 0x20
    rsi = t100;

    // 0x180cf208d: shr rsi, cl
    rsi = t101;

    // 0x180cf2090: xor rsi, rdx
    rsi = t102;

    // 0x180cf2093: imul rsi, rax
    rsi = t103;

    // 0x180cf2097: xor rsi, r8
    rsi = t104;

    // 0x180cf209a: mov r10, r8
    r10 = v4007;

    // 0x180cf20b0: xor rcx, rsi
    rcx = t105;

    // 0x180cf20ba: setne al
    rax = t106;

    // 0x180cf20ce: mov rsi, r13
    rsi = v3181;

    // 0x180cf20d1: xor rsi, rdx
    rsi = t107;

    // 0x180cf20d4: imul rsi, rdx
    rsi = t108;

    // 0x180cf20d8: mov rcx, rsi
    rcx = v4210;

    // 0x180cf20db: shr rcx, 0x3c
    rcx = t109;

    // 0x180cf20df: mov rax, rsi
    rax = v4210;

    // 0x180cf20e2: shr rax, 0x20
    rax = t110;

    // 0x180cf20e6: shr rax, cl
    rax = t111;

    // 0x180cf20e9: xor rax, rsi
    rax = t112;

    // 0x180cf20ec: imul rax, rdx
    rax = t113;

    // 0x180cf2109: mov rsi, rcx
    rsi = v4261;

    // 0x180cf210c: mov rbx, rcx
    rbx = v4261;

    // 0x180cf210f: xor rsi, rdx
    rsi = v4263;

    // 0x180cf2116: mov rcx, rsi
    rcx = v4276;

    // 0x180cf211d: mov r13, rsi
    r13 = v4276;

    // 0x180cf2131: mov r8, rbx
    r8 = v4267;

    // 0x180cf2134: xor r8, rdi
    r8 = v4305;

    // 0x180cf213b: mov rcx, r8
    rcx = v4316;

    // 0x180cf2142: mov r11, r8
    r11 = v4316;

    // 0x180cf215a: xor rax, r10
    rax = t114;

    // 0x180cf218e: sete dl
    rdx = t115;

    // 0x180cf2195: setne dil
    rdi = t116;

    // 0x180cf21b1: mov rdi, rbx
    rdi = v4267;

    // 0x180cf21b4: xor rdi, rdx
    rdi = v4471;

    // 0x180cf21bb: mov rcx, rdi
    rcx = v4493;

    // 0x180cf21c2: mov rax, rdi
    rax = v4493;

    // 0x180cf21e7: mov rdi, rbx
    rdi = v4267;

    // 0x180cf21ea: xor rdi, rdx
    rdi = v4551;

    // 0x180cf21f1: mov rcx, rdi
    rcx = v4562;

    // 0x180cf21f8: mov r8, rdi
    r8 = v4562;

    // 0x180cf21ff: shr r8, cl
    r8 = v4577;

    // 0x180cf222e: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x180cf2240: mov rdx, rsi
    rdx = v4649;

    // 0x180cf2243: xor rdx, rax
    rdx = t117;

    // 0x180cf2246: imul rdx, rax
    rdx = t118;

    // 0x180cf224a: mov rcx, rdx
    rcx = v4662;

    // 0x180cf224d: shr rcx, 0x3c
    rcx = t119;

    // 0x180cf2251: mov rdi, rdx
    rdi = v4662;

    // 0x180cf2254: shr rdi, 0x20
    rdi = t120;

    // 0x180cf2258: shr rdi, cl
    rdi = t121;

    // 0x180cf225b: xor rdi, rdx
    rdi = t122;

    // 0x180cf225e: mov r10, rdi
    r10 = v4691;

    // 0x180cf226b: mov rdi, rsi
    rdi = v4649;

    // 0x180cf226e: xor rdi, rdx
    rdi = t123;

    // 0x180cf2271: imul rdi, rdx
    rdi = t124;

    // 0x180cf2275: mov rcx, rdi
    rcx = v4711;

    // 0x180cf2278: shr rcx, 0x3c
    rcx = t125;

    // 0x180cf227c: mov r8, rdi
    r8 = v4711;

    // 0x180cf227f: shr r8, 0x20
    r8 = t126;

    // 0x180cf2283: shr r8, cl
    r8 = t127;

    // 0x180cf2286: mov rcx, r10
    rcx = v4698;

    // 0x180cf2289: imul rcx, rax
    rcx = t128;

    // 0x180cf228d: xor r8, rdi
    r8 = t129;

    // 0x180cf2290: imul r8, rdx
    r8 = t130;

    // 0x180cf229a: mov r13d, r9d
    r13 = t93;

    // 0x180cf229d: and r13d, r15d
    r13 = t131;

    // 0x180cf22a7: mov r9, r15
    r9 = v2852;

    // 0x180cf22ae: xor r8, rcx
    r8 = t132;

    // 0x180cf22b1: mov rdx, rcx
    rdx = v4742;

    // 0x180cf22c0: xor r12, r8
    r12 = t133;

    // 0x180cf22c3: sete al
    rax = t134;

    // 0x180cf22c6: mov ebx, eax
    rbx = t135;

    // 0x180cf22d8: mov rdi, rsi
    rdi = v4649;

    // 0x180cf22e2: xor rdi, rax
    rdi = t136;

    // 0x180cf22e5: imul rdi, rax
    rdi = t137;

    // 0x180cf22e9: mov rcx, rdi
    rcx = v4859;

    // 0x180cf22ec: shr rcx, 0x3c
    rcx = t138;

    // 0x180cf22f0: mov r8, rdi
    r8 = v4859;

    // 0x180cf22f3: shr r8, 0x20
    r8 = t139;

    // 0x180cf22f7: shr r8, cl
    r8 = t140;

    // 0x180cf22fa: xor r8, rdi
    r8 = t141;

    // 0x180cf22fd: imul r8, rax
    r8 = t142;

    // 0x180cf2301: xor r8, rdx
    r8 = t143;

    // 0x180cf2317: xor rdi, r8
    rdi = t144;

    // 0x180cf231a: sete al
    rax = t145;

    // 0x180cf231d: mov r15, rax
    r15 = v4933;

    // 0x180cf2331: xor rsi, rax
    rsi = t146;

    // 0x180cf2334: imul rsi, rax
    rsi = t147;

    // 0x180cf2338: mov rcx, rsi
    rcx = v4957;

    // 0x180cf233b: shr rcx, 0x3c
    rcx = t148;

    // 0x180cf233f: mov r11, rsi
    r11 = v4957;

    // 0x180cf2342: shr r11, 0x20
    r11 = t149;

    // 0x180cf2346: shr r11, cl
    r11 = t150;

    // 0x180cf2349: xor r11, rsi
    r11 = t151;

    // 0x180cf234c: imul r11, rax
    r11 = t152;

    // 0x180cf2350: mov eax, ebx
    rax = t135;

    // 0x180cf2352: and al, r15b
    rax = t153;

    // 0x180cf2355: and al, r9b
    rax = t154;

    // 0x180cf2358: xor r11, rdx
    r11 = t155;

    // 0x180cf2365: xor rcx, r11
    rcx = t156;

    // 0x180cf236d: sete bl
    rbx = t157;

    // 0x180cf2376: movzx eax, al
    rax = t158;

    // 0x180cf2379: and eax, ebx
    rax = t159;

    // 0x180cf237b: mov r15, rax
    r15 = v5045;

    // 0x180cf238a: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2918;

    // 0x180cf2390: mov r8, qword ptr [rbp - 0x20]
    r8 = v3036;

    // 0x180cf23ad: or r11, rdx
    r11 = v5094;

    // 0x180cf23bb: mov rsi, r11
    rsi = v5120;

    // 0x180cf23c1: mov r9, rsi
    r9 = v5142;

    // 0x180cf23cb: or r13, r15
    r13 = t160;

    // 0x180cf23d5: mov rsi, qword ptr [rbp - 8]
    rsi = v4390;

    // 0x180cf23e6: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4064;

    // 0x180cf23ed: mov ebx, esi
    rbx = t161;

    // 0x180cf23ef: or bl, byte ptr [rbp - 0xf0]
    rbx = t162;

    // 0x180cf23f5: or bl, byte ptr [rbp - 0xe8]
    rbx = t163;

    // 0x180cf23fb: movzx esi, bl
    rsi = t164;

    // 0x180cf23fe: and esi, edx
    rsi = t165;

    // 0x180cf2400: or rsi, r9
    rsi = t166;

    // 0x180cf2403: or rsi, r13
    rsi = t167;

    // 0x180cf2410: imul rdx, rsi
    rdx = t168;

    // 0x180cf241e: add rsi, rdx
    rsi = t169;

    // 0x180cf2421: or rcx, r12
    rcx = t170;

    // 0x180cf2424: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x180cf2445: mov r13, qword ptr [rbp - 0xc8]
    r13 = v2792;

    // 0x180cf2450: add rdx, qword ptr [r12 + 0xa0]
    rdx = t171;

    // 0x180cf2476: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2933;

    // 0x180cf247e: add rdx, qword ptr [r12 + 0xb8]
    rdx = t172;

    // 0x180cf248d: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2822;

    // 0x180cf2491: or rax, rsi
    rax = v5364;

    // 0x180cf2494: mov rdx, rax
    rdx = v5366;

    // 0x180cf249b: or rcx, rdi
    rcx = t173;

    // 0x180cf249e: setne al
    rax = t174;

    // 0x180cf24a1: or al, sil
    rax = t174;

    // 0x180cf24a4: movzx eax, al
    rax = t175;

    // 0x180cf24ab: mov rax, qword ptr [rbp - 0x108]
    rax = v3766;

    // 0x180cf24b2: or al, byte ptr [rbp - 0x100]
    rax = t176;

    // 0x180cf24ba: or dl, byte ptr [rbp - 0x110]
    rdx = t177;

    // 0x180cf24c0: or dl, al
    rdx = t178;

    // 0x180cf24c2: movzx edx, dl
    rdx = t179;

    // 0x180cf24c7: or rdx, r11
    rdx = v5120;

    // 0x180cf24db: imul rax, rdx
    rax = v5469;

    // 0x180cf24ec: imul rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180cf24fc: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180cf2507: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180cf2513: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180cf256a: mov rax, qword ptr [rbp - 0x68]
    rax = v3121;

    // 0x180cf256e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3140;

    // 0x180cf2580: mov rax, rsi
    rax = v5608;

    // 0x180cf2586: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3181;

    // 0x180cf258d: lea rcx, [rsi + r15]
    rcx = v5621;

    // 0x180cf2591: and rcx, rdx
    rcx = t180;

    // 0x180cf2594: mov rdi, rsi
    rdi = v5608;

    // 0x180cf2597: mov r9, rsi
    r9 = v5608;

    // 0x180cf25a2: mov rsi, r15
    rsi = v5621;

    // 0x180cf25a5: shr rsi, 0x27
    rsi = t181;

    // 0x180cf25a9: add edi, esi
    rdi = t182;

    // 0x180cf25b1: seta r8b
    r8 = t183;

    // 0x180cf25b5: lea rax, [r9 + r15]
    rax = v5621;

    // 0x180cf25b9: add rax, 0x3c
    rax = t184;

    // 0x180cf25bd: and rax, rdx
    rax = t185;

    // 0x180cf25c4: adc r8d, edi
    r8 = t186;

    // 0x180cf25c7: shl r8, 0x27
    r8 = t187;

    // 0x180cf25cb: or r8, rax
    r8 = t188;

    // 0x180cf25d5: mov rax, r9
    rax = v5737;

    // 0x180cf25d8: sub rax, r8
    rax = t189;

    // 0x180cf25db: mov r12, qword ptr [rbp - 0x70]
    r12 = v2852;

    // 0x180cf25df: imul rax, r12
    rax = v5741;

    // 0x180cf25e3: mov dil, byte ptr [rax + r8]
    rdi = t190;

    // 0x180cf25f4: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2856;

    // 0x180cf2615: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2957;

    // 0x180cf2635: mov rcx, r13
    rcx = v5292;

    // 0x180cf263e: add r10, r8
    r10 = v5848;

    // 0x180cf2641: imul r11, r12
    r11 = v5778;

    // 0x180cf2645: mov r13, r12
    r13 = v5749;

    // 0x180cf265b: mov r10, rcx
    r10 = v5838;

    // 0x180cf2661: mov r12, qword ptr [rbp - 0x78]
    r12 = v2918;

    // 0x180cf2665: imul r8, r12
    r8 = v5880;

    // 0x180cf267e: mov rax, rbx
    rax = v5922;

    // 0x180cf2684: lea r8, [rbx + r15]
    r8 = v5621;

    // 0x180cf2688: and r8, rdx
    r8 = t191;

    // 0x180cf268b: lea r11, [rbx + r15]
    r11 = v5621;

    // 0x180cf268f: add r11, 0x3c
    r11 = t192;

    // 0x180cf2693: and r11, rdx
    r11 = t193;

    // 0x180cf269a: add ebx, esi
    rbx = t194;

    // 0x180cf26a1: seta dl
    rdx = t195;

    // 0x180cf26a7: adc edx, ebx
    rdx = t196;

    // 0x180cf26a9: shl rdx, 0x27
    rdx = t197;

    // 0x180cf26ad: or rdx, r11
    rdx = t198;

    // 0x180cf26c2: mov esi, edi
    rsi = t199;

    // 0x180cf26c4: and sil, al
    rsi = t200;

    // 0x180cf26c7: lea ecx, [rdi + rax]
    rcx = t201;

    // 0x180cf26ce: mov ebx, ecx
    rbx = t201;

    // 0x180cf26d0: lea r8d, [rsi + rsi]
    r8 = t202;

    // 0x180cf26d4: sub cl, r8b
    rcx = t203;

    // 0x180cf26d7: mov r8, r9
    r8 = v5737;

    // 0x180cf26da: sub r8, rdx
    r8 = t204;

    // 0x180cf26dd: imul r8, r13
    r8 = v6079;

    // 0x180cf26e8: and bl, 0x1f
    rbx = t205;

    // 0x180cf26eb: shr dil, 5
    rdi = t190;

    // 0x180cf26f2: shr sil, 4
    rsi = t200;

    // 0x180cf26fc: and cl, 0x1f
    rcx = t206;

    // 0x180cf2701: sbb al, sil
    rax = t207;

    // 0x180cf2704: shl al, 5
    rax = t208;

    // 0x180cf2707: or al, cl
    rax = t209;

    // 0x180cf270d: mov rcx, r10
    rcx = v5896;

    // 0x180cf2737: mov r13, qword ptr [rbp - 0x130]
    r13 = v4012;

    // 0x180cf273e: imul rdx, r13
    rdx = t210;

    // 0x180cf2742: mov rax, qword ptr [rbp - 0x38]
    rax = v2822;

    // 0x180cf2746: or rax, r12
    rax = v5906;

    // 0x180cf2749: mov r15, r12
    r15 = v5906;

    // 0x180cf274f: mov r12, rbx
    r12 = v6187;

    // 0x180cf2752: mov rsi, r9
    rsi = v6241;

    // 0x180cf2755: mov r10, r9
    r10 = v6241;

    // 0x180cf2758: sub rsi, rdx
    rsi = t211;

    // 0x180cf275b: imul rsi, rax
    rsi = v6255;

    // 0x180cf2779: add rdx, rbx
    rdx = t212;

    // 0x180cf2780: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3094;

    // 0x180cf2789: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4168;

    // 0x180cf2790: or rdx, qword ptr [rbp - 0x40]
    rdx = t213;

    // 0x180cf2794: sete al
    rax = t214;

    // 0x180cf2797: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4445;

    // 0x180cf279b: and esi, eax
    rsi = t215;

    // 0x180cf27ba: mov rax, rdi
    rax = v6307;

    // 0x180cf27bd: imul rax, rsi
    rax = t216;

    // 0x180cf27c1: mov r8, rsi
    r8 = v6336;

    // 0x180cf27c4: imul rdx, r13
    rdx = t217;

    // 0x180cf27c8: sub rdx, rax
    rdx = t218;

    // 0x180cf27cb: mov rsi, rax
    rsi = v6372;

    // 0x180cf27ce: mov rax, r9
    rax = v6241;

    // 0x180cf27d1: sub rax, rsi
    rax = t219;

    // 0x180cf27d4: add rsi, rbx
    rsi = t220;

    // 0x180cf27d7: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2852;

    // 0x180cf27db: imul rdx, rbx
    rdx = v6382;

    // 0x180cf27df: add rsi, rdx
    rsi = t221;

    // 0x180cf27e2: sub rax, rdx
    rax = t222;

    // 0x180cf2813: imul rax, r15
    rax = v6424;

    // 0x180cf2817: imul rdi, rbx
    rdi = v6471;

    // 0x180cf286d: imul rdx, r8
    rdx = t223;

    // 0x180cf2871: mov r11, r8
    r11 = v6376;

    // 0x180cf2874: imul rsi, r13
    rsi = t224;

    // 0x180cf2878: sub rsi, rdx
    rsi = t225;

    // 0x180cf287b: mov rax, r10
    rax = v6253;

    // 0x180cf287e: sub rax, rdx
    rax = t226;

    // 0x180cf2881: add rdx, r12
    rdx = t227;

    // 0x180cf2884: imul rsi, rbx
    rsi = v6591;

    // 0x180cf2888: add rdx, rsi
    rdx = t228;

    // 0x180cf288b: sub rax, rsi
    rax = t229;

    // 0x180cf28a8: mov r9, qword ptr [rbp - 0x30]
    r9 = v2933;

    // 0x180cf28cf: imul r8, rbx
    r8 = v6675;

    // 0x180cf28d6: imul rax, r15
    rax = v6629;

    // 0x180cf2918: imul rcx, r13
    rcx = t230;

    // 0x180cf2920: imul rdx, r11
    rdx = t231;

    // 0x180cf2924: add r12, rdx
    r12 = t232;

    // 0x180cf2927: sub rcx, rdx
    rcx = t233;

    // 0x180cf292a: sub r10, rdx
    r10 = t234;

    // 0x180cf292d: imul rcx, rbx
    rcx = v6809;

    // 0x180cf2931: add r12, rcx
    r12 = t235;

    // 0x180cf2934: mov rsi, r12
    rsi = v6829;

    // 0x180cf2937: sub r10, rcx
    r10 = t236;

    // 0x180cf2954: imul r10, r15
    r10 = v6839;

    // 0x180cf2958: mov rax, r13
    rax = v6858;

    // 0x180cf295b: mov r12, qword ptr [rbp - 0xb8]
    r12 = v4649;

    // 0x180cf2962: sub rax, r12
    rax = t237;

    // 0x180cf2965: imul rax, rbx
    rax = v6874;

    // 0x180cf2969: add rax, r12
    rax = t238;

    // 0x180cf297a: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4267;

    // 0x180cf2981: xor rdx, rax
    rdx = v6905;

    // 0x180cf2988: mov rcx, rdx
    rcx = v6916;

    // 0x180cf298f: mov rsi, rdx
    rsi = v6916;

    // 0x180cf29ba: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4631;

    // 0x180cf29c5: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4408;

    // 0x180cf29d8: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3181;

    // 0x180cf29df: mov rdx, r15
    rdx = v7013;

    // 0x180cf29e2: xor rdx, rax
    rdx = t239;

    // 0x180cf29e5: imul rdx, rax
    rdx = t240;

    // 0x180cf29e9: mov rcx, rdx
    rcx = v7024;

    // 0x180cf29ec: shr rcx, 0x3c
    rcx = t241;

    // 0x180cf29f0: mov rdi, rdx
    rdi = v7024;

    // 0x180cf29f3: shr rdi, 0x20
    rdi = t242;

    // 0x180cf29f7: shr rdi, cl
    rdi = t243;

    // 0x180cf29fa: xor rdi, rdx
    rdi = t244;

    // 0x180cf29fd: imul rdi, rax
    rdi = t245;

    // 0x180cf2a01: xor rdi, qword ptr [rbp - 0x168]
    rdi = t246;

    // 0x180cf2a10: mov rbx, rsi
    rbx = v7004;

    // 0x180cf2a1a: mov rax, rdi
    rax = v7064;

    // 0x180cf2a1d: sub rax, r10
    rax = v7099;

    // 0x180cf2a2a: add r8, rax
    r8 = t247;

    // 0x180cf2a2d: imul r8, r11
    r8 = t248;

    // 0x180cf2a3b: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v3540;

    // 0x180cf2a42: xor rdx, rax
    rdx = t249;

    // 0x180cf2a45: imul rdx, rax
    rdx = t250;

    // 0x180cf2a49: mov rcx, rdx
    rcx = v7134;

    // 0x180cf2a4c: shr rcx, 0x3c
    rcx = t251;

    // 0x180cf2a50: mov rdi, rdx
    rdi = v7134;

    // 0x180cf2a53: shr rdi, 0x20
    rdi = t252;

    // 0x180cf2a57: shr rdi, cl
    rdi = t253;

    // 0x180cf2a5a: add r8, r10
    r8 = v7119;

    // 0x180cf2a5d: xor rdi, rdx
    rdi = t254;

    // 0x180cf2a60: imul rdi, rax
    rdi = t255;

    // 0x180cf2a64: xor rdi, qword ptr [rbp - 0x1a8]
    rdi = t256;

    // 0x180cf2a75: sub rsi, r8
    rsi = t257;

    // 0x180cf2a78: imul rsi, qword ptr [rbp - 0x98]
    rsi = v7191;

    // 0x180cf2a80: lea r9, [r8 + rsi]
    r9 = t258;

    // 0x180cf2a84: sub rdi, r9
    rdi = t259;

    // 0x180cf2a91: add r10, rdi
    r10 = t260;

    // 0x180cf2a9e: mov rdx, r12
    rdx = v6872;

    // 0x180cf2aa1: xor rdx, rdi
    rdx = t261;

    // 0x180cf2aa4: imul rdx, rdi
    rdx = t262;

    // 0x180cf2aa8: mov rcx, rdx
    rcx = v7234;

    // 0x180cf2aab: shr rcx, 0x3c
    rcx = t263;

    // 0x180cf2aaf: mov rax, rdx
    rax = v7234;

    // 0x180cf2ab2: shr rax, 0x20
    rax = t264;

    // 0x180cf2ab6: shr rax, cl
    rax = t265;

    // 0x180cf2ab9: xor rax, rdx
    rax = t266;

    // 0x180cf2abc: imul rax, rdi
    rax = t267;

    // 0x180cf2ac0: xor rax, qword ptr [rbp - 0x150]
    rax = t268;

    // 0x180cf2ac7: sub rax, r8
    rax = t269;

    // 0x180cf2aca: sub rax, rsi
    rax = t270;

    // 0x180cf2acd: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4769;

    // 0x180cf2ad4: imul r10, r11
    r10 = t271;

    // 0x180cf2ad8: sub rax, r10
    rax = t272;

    // 0x180cf2ae5: add rcx, rax
    rcx = t273;

    // 0x180cf2ae8: add r10, r9
    r10 = t274;

    // 0x180cf2aeb: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5045;

    // 0x180cf2aef: imul rcx, rsi
    rcx = t275;

    // 0x180cf2af3: add r10, rcx
    r10 = t276;

    // 0x180cf2b00: sub rax, r10
    rax = t277;

    // 0x180cf2b03: mov r9, qword ptr [rbp - 0x88]
    r9 = v5094;

    // 0x180cf2b0a: imul rax, r9
    rax = v7345;

    // 0x180cf2b0e: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5500;

    // 0x180cf2b15: add rcx, r10
    rcx = t278;

    // 0x180cf2b18: add rcx, rax
    rcx = t279;

    // 0x180cf2b1b: add rax, r10
    rax = t280;

    // 0x180cf2b28: sub rdx, rax
    rdx = t281;

    // 0x180cf2b2b: mov r8, qword ptr [rbp - 0xd8]
    r8 = v5107;

    // 0x180cf2b36: add rdx, rcx
    rdx = v7369;

    // 0x180cf2b39: mov rdi, rdx
    rdi = v7401;

    // 0x180cf2b40: mov rcx, qword ptr [rbp - 0x138]
    rcx = v5513;

    // 0x180cf2b47: sub rcx, qword ptr [rbp - 0x40]
    rcx = t282;

    // 0x180cf2b55: add rax, rcx
    rax = t283;

    // 0x180cf2b58: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4064;

    // 0x180cf2b5f: or rcx, qword ptr [rbp - 0xf0]
    rcx = t284;

    // 0x180cf2b66: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4458;

    // 0x180cf2b6d: or rdx, rcx
    rdx = t285;

    // 0x180cf2b70: or rdx, qword ptr [rbp - 0x158]
    rdx = t286;

    // 0x180cf2b77: or rdx, qword ptr [rbp - 0xe0]
    rdx = t287;

    // 0x180cf2b7e: imul rdx, rax
    rdx = t288;

    // 0x180cf2b82: add rdx, qword ptr [rbp - 0x48]
    rdx = t289;

    // 0x180cf2b86: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x180cf2ba3: mov rdx, qword ptr [rbp - 0x148]
    rdx = v5526;

    // 0x180cf2baa: sub rdx, rcx
    rdx = t290;

    // 0x180cf2bb7: add rax, rdx
    rax = t291;

    // 0x180cf2bba: mov rdx, rsi
    rdx = v7329;

    // 0x180cf2bbd: or rdx, qword ptr [rbp - 0x38]
    rdx = v7539;

    // 0x180cf2bc1: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3766;

    // 0x180cf2bc8: or rdi, rdx
    rdi = t292;

    // 0x180cf2bcb: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3633;

    // 0x180cf2bd2: or rsi, qword ptr [rbp - 0x100]
    rsi = t293;

    // 0x180cf2bd9: or rsi, rdi
    rsi = t294;

    // 0x180cf2bdc: imul rsi, rax
    rsi = t295;

    // 0x180cf2be0: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5819;

    // 0x180cf2be7: sub rdx, rsi
    rdx = t296;

    // 0x180cf2bea: mov rdi, rdx
    rdi = v7587;

    // 0x180cf2bf7: add rdx, rdi
    rdx = t297;

    // 0x180cf2bfa: sub rax, rsi
    rax = t298;

    // 0x180cf2bfd: add rsi, rcx
    rsi = t299;

    // 0x180cf2c00: imul rdx, r9
    rdx = v7599;

    // 0x180cf2c04: sub rax, rdx
    rax = t300;

    // 0x180cf2c07: add rsi, rdx
    rsi = t301;

    // 0x180cf2c14: add rcx, rsi
    rcx = t302;

    // 0x180cf2c1b: add rcx, rax
    rcx = v7645;

    // 0x180cf2c2a: mov rcx, r15
    rcx = v7013;

    // 0x180cf2c2d: and rcx, 0xffffffffffffff00
    rcx = t303;

    // 0x180cf2c37: or rax, rcx
    rax = t304;

    // 0x180cf2c44: imul rcx, rax
    rcx = t305;

    // 0x180cf2c48: mov r15, qword ptr [rbp - 0x1e0]
    r15 = v3155;

    // 0x180cf2c59: imul rax, r15
    rax = t306;

    // 0x180cf2c67: add rax, rdx
    rax = t307;

    // 0x180cf2c6e: add r15, rax
    r15 = v7717;

    // 0x180cf2c71: sub rcx, r15
    rcx = t308;

    // 0x180cf2c74: add rcx, rdx
    rcx = t309;

    // 0x180cf2c77: imul rcx, qword ptr [rbp - 0x28]
    rcx = t310;

    // 0x180cf2c7c: add rax, rcx
    rax = v7763;

    // 0x180cf2c7f: sub rdx, rax
    rdx = t311;

    // 0x180cf2c8f: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2933;

    // 0x180cf2c93: mov rsi, rbx
    rsi = v7792;

    // 0x180cf2c96: sub rsi, r15
    rsi = t312;

    // 0x180cf2c99: add rsi, rax
    rsi = t313;

    // 0x180cf2c9c: mov rdi, rdx
    rdi = v7775;

    // 0x180cf2c9f: imul rdi, qword ptr [rbp - 0x98]
    rdi = v7812;

    // 0x180cf2ca7: sub rsi, rcx
    rsi = t314;

    // 0x180cf2caa: sub rsi, rdi
    rsi = t315;

    // 0x180cf2cb7: add r10, rsi
    r10 = t316;

    // 0x180cf2cba: imul r10, r11
    r10 = t317;

    // 0x180cf2cbe: sub rdx, rdi
    rdx = t318;

    // 0x180cf2cc1: sub rdx, r10
    rdx = t319;

    // 0x180cf2cc4: mov r11, rdx
    r11 = v7856;

    // 0x180cf2cc7: imul r11, qword ptr [rbp - 0x80]
    r11 = t320;

    // 0x180cf2cd9: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2792;

    // 0x180cf2ce0: mov rsi, r8
    rsi = v7879;

    // 0x180cf2ce3: sub rsi, r15
    rsi = t321;

    // 0x180cf2ce6: add rsi, rax
    rsi = t322;

    // 0x180cf2ce9: sub rsi, rcx
    rsi = t323;

    // 0x180cf2cec: sub rsi, rdi
    rsi = t324;

    // 0x180cf2cef: sub rsi, r11
    rsi = t325;

    // 0x180cf2cf2: sub rsi, r10
    rsi = t326;

    // 0x180cf2cff: add r9, rsi
    r9 = t327;

    // 0x180cf2d02: add rcx, r15
    rcx = t328;

    // 0x180cf2d05: add rcx, rdi
    rcx = t329;

    // 0x180cf2d08: add rcx, r10
    rcx = t330;

    // 0x180cf2d0b: sub rdx, r11
    rdx = t331;

    // 0x180cf2d0e: add rcx, r11
    rcx = t332;

    // 0x180cf2d11: mov r11, qword ptr [rbp - 0x88]
    r11 = v5094;

    // 0x180cf2d18: imul r9, r11
    r9 = v7933;

    // 0x180cf2d1c: sub rdx, r9
    rdx = t333;

    // 0x180cf2d1f: add rcx, r9
    rcx = t334;

    // 0x180cf2d2c: add rsi, rcx
    rsi = t335;

    // 0x180cf2d2f: mov r15, qword ptr [rbp - 0xd8]
    r15 = v5107;

    // 0x180cf2d3a: add rsi, rdx
    rsi = v8005;

    // 0x180cf2d45: mov rcx, qword ptr [rbp - 0x170]
    rcx = v5275;

    // 0x180cf2d5e: add rdx, qword ptr [rbp - 0x178]
    rdx = t336;

    // 0x180cf2d80: mov r10, qword ptr [rbp - 8]
    r10 = v5366;

    // 0x180cf2d84: mov rcx, r10
    rcx = v8077;

    // 0x180cf2d87: or rcx, r15
    rcx = v8013;

    // 0x180cf2d8a: or rcx, r11
    rcx = v7981;

    // 0x180cf2d8d: mov r9, qword ptr [rbp - 0xe0]
    r9 = v5162;

    // 0x180cf2d94: or rcx, r9
    rcx = t337;

    // 0x180cf2d97: imul rdx, rcx
    rdx = t338;

    // 0x180cf2d9b: add rsi, rdx
    rsi = t339;

    // 0x180cf2db0: add rdx, qword ptr [rbp - 0x188]
    rdx = t340;

    // 0x180cf2dd2: imul rdx, rcx
    rdx = t341;

    // 0x180cf2dd6: add rdi, rdx
    rdi = t342;

    // 0x180cf2dee: mov rdi, qword ptr [rbp - 0x180]
    rdi = v5539;

    // 0x180cf2e05: imul rsi, rcx
    rsi = t343;

    // 0x180cf2e16: add rcx, rsi
    rcx = t344;

    // 0x180cf2e2e: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4649;

    // 0x180cf2e35: sub rsi, rdx
    rsi = t345;

    // 0x180cf2e42: add rcx, rsi
    rcx = t346;

    // 0x180cf2e45: mov rsi, r10
    rsi = v8077;

    // 0x180cf2e48: or rsi, r9
    rsi = v8095;

    // 0x180cf2e52: imul rsi, rcx
    rsi = t347;

    // 0x180cf2e59: sub rax, rsi
    rax = t348;

    // 0x180cf2e66: add rdi, rax
    rdi = t349;

    // 0x180cf2e69: sub rcx, rsi
    rcx = t350;

    // 0x180cf2e6c: add rsi, rdx
    rsi = t351;

    // 0x180cf2e6f: imul rdi, r11
    rdi = v8317;

    // 0x180cf2e73: sub rcx, rdi
    rcx = t352;

    // 0x180cf2e76: add rsi, rdi
    rsi = t353;

    // 0x180cf2e83: add rax, rsi
    rax = t354;

    // 0x180cf2e86: mov r8, r15
    r8 = v8013;

    // 0x180cf2e8d: add rax, rcx
    rax = v8363;

    // 0x180cf2e9d: mov rsi, qword ptr [rbp - 0x190]
    rsi = v5565;

    // 0x180cf2eb1: mov r9, qword ptr [rbp - 0x198]
    r9 = v5552;

    // 0x180cf2ed3: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v5317;

    // 0x180cf2ef0: or rsi, rax
    rsi = v8465;

    // 0x180cf2ef3: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v4933;

    // 0x180cf2efa: and edi, dword ptr [rbp - 0x9c]
    rdi = t355;

    // 0x180cf2f00: mov eax, dword ptr [rbp - 0xa0]
    rax = t356;

    // 0x180cf2f06: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2852;

    // 0x180cf2f0a: and eax, ebx
    rax = t357;

    // 0x180cf2f0c: and edi, eax
    rdi = t358;

    // 0x180cf2f0e: or rdi, rsi
    rdi = t359;

    // 0x180cf2f11: mov esi, dword ptr [rbp - 0xa4]
    rsi = t360;

    // 0x180cf2f17: and esi, ebx
    rsi = t361;

    // 0x180cf2f19: mov rax, qword ptr [rbp - 0x1e8]
    rax = v3896;

    // 0x180cf2f20: and eax, dword ptr [rbp - 0xa8]
    rax = t362;

    // 0x180cf2f26: and eax, esi
    rax = t363;

    // 0x180cf2f28: or rax, rdi
    rax = t364;

    // 0x180cf2f2b: mov rsi, rax
    rsi = v8555;

    // 0x180cf2f2e: mul rdx
    rax = t365;
    rdx = t366;

    // 0x180cf2f31: imul r9, rsi
    r9 = t367;

    // 0x180cf2f35: or rdx, r9
    rdx = t368;

    // 0x180cf2f38: add rax, rcx
    rax = t369;

    // 0x180cf2f3b: adc rdx, r10
    rdx = t370;

    // 0x180cf2f48: add rsi, rax
    rsi = t371;

    // 0x180cf2f55: adc rax, rdx
    rax = t372;

    // 0x180cf2f58: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v5485;

    // 0x180cf2f6f: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6036;

    // 0x180cf2fa6: mov rdx, rdi
    rdx = v8644;

    // 0x180cf2fa9: add rdx, rcx
    rdx = v8687;

    // 0x180cf2fac: mov r11, qword ptr [rbp - 0x90]
    r11 = v7004;

    // 0x180cf2fb7: add rax, rdx
    rax = v8703;

    // 0x180cf2fba: sub rcx, rdx
    rcx = v8687;

    // 0x180cf2fc7: add rdx, rcx
    rdx = v8723;

    // 0x180cf2fd4: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3023;

    // 0x180cf2fdf: add rdi, rcx
    rdi = v8715;

    // 0x180cf2fe2: add r13, rcx
    r13 = v6858;

    // 0x180cf2fe5: add rsi, rcx
    rsi = v8715;

    // 0x180cf2fe8: add rcx, qword ptr [rbp - 0x20]
    rcx = v5922;

    // 0x180cf2fec: mov r14, qword ptr [rbp - 0x28]
    r14 = v6585;

    // 0x180cf2ff0: imul rdx, r14
    rdx = t373;

    // 0x180cf2ff4: add rax, rdx
    rax = v8775;

    // 0x180cf2ff7: sub rdi, rdx
    rdi = t374;

    // 0x180cf2ffa: sub r13, rdx
    r13 = t375;

    // 0x180cf2ffd: sub rsi, rdx
    rsi = t374;

    // 0x180cf3000: sub rcx, rdx
    rcx = t374;

    // 0x180cf3003: mov r10, qword ptr [rbp - 0x98]
    r10 = v5127;

    // 0x180cf300a: imul rdi, r10
    rdi = v8787;

    // 0x180cf300e: add rax, rdi
    rax = t376;

    // 0x180cf3011: sub r13, rdi
    r13 = t377;

    // 0x180cf3014: sub rsi, rdi
    rsi = t378;

    // 0x180cf3017: sub rcx, rdi
    rcx = t379;

    // 0x180cf301a: mov r9, qword ptr [rbp - 0xd0]
    r9 = v4769;

    // 0x180cf3021: imul r13, r9
    r13 = t380;

    // 0x180cf3025: add rax, r13
    rax = t381;

    // 0x180cf3028: sub rsi, r13
    rsi = t382;

    // 0x180cf302b: sub rcx, r13
    rcx = t383;

    // 0x180cf302e: mov rdx, rsi
    rdx = v8871;

    // 0x180cf3031: mov r13, qword ptr [rbp - 0x80]
    r13 = v5045;

    // 0x180cf3035: imul rdx, r13
    rdx = t384;

    // 0x180cf3039: add rax, rdx
    rax = t385;

    // 0x180cf303c: sub rcx, rdx
    rcx = t386;

    // 0x180cf303f: sub rsi, rdx
    rsi = t387;

    // 0x180cf3042: mov r15, qword ptr [rbp - 0x88]
    r15 = v5094;

    // 0x180cf3049: imul rcx, r15
    rcx = v8903;

    // 0x180cf304d: add rax, rcx
    rax = t388;

    // 0x180cf3050: sub rsi, rcx
    rsi = t389;

    // 0x180cf3053: mov rbx, r8
    rbx = v8371;

    // 0x180cf305a: add rsi, rax
    rsi = v8925;

    // 0x180cf3073: mov rdi, qword ptr [rbp - 0x1f0]
    rdi = v3185;

    // 0x180cf307a: imul rdx, rdi
    rdx = t390;

    // 0x180cf307e: mov r8, qword ptr [rbp - 8]
    r8 = v8269;

    // 0x180cf3082: imul r8, rdi
    r8 = t391;

    // 0x180cf3090: mov rax, r8
    rax = v8978;

    // 0x180cf3093: imul rax, rsi
    rax = t392;

    // 0x180cf3097: add rax, rdx
    rax = t393;

    // 0x180cf309e: imul rdx, rdi
    rdx = t394;

    // 0x180cf30a2: add rdx, qword ptr [rbp - 0x68]
    rdx = v9000;

    // 0x180cf30a6: imul r8, rcx
    r8 = t395;

    // 0x180cf30aa: imul rdi, rsi
    rdi = t396;

    // 0x180cf30ae: add rdx, r8
    rdx = t397;

    // 0x180cf30b1: add rdi, r8
    rdi = t398;

    // 0x180cf30b4: imul rdx, r15
    rdx = v9020;

    // 0x180cf30b8: add rax, rdx
    rax = t399;

    // 0x180cf30bb: sub rdi, rdx
    rdi = t400;

    // 0x180cf30c2: add rdi, rax
    rdi = v9040;

    // 0x180cf30cd: mov r8, qword ptr [rbp - 0x1c8]
    r8 = v5578;

    // 0x180cf30d4: mov rcx, r8
    rcx = v9079;

    // 0x180cf30e5: mov rax, rcx
    rax = v9083;

    // 0x180cf30f9: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v5591;

    // 0x180cf3108: add rsi, rdx
    rsi = v9092;

    // 0x180cf310b: add rsi, rdi
    rsi = v9098;

    // 0x180cf310e: add rax, r8
    rax = v9079;

    // 0x180cf312e: imul rax, qword ptr [rbp - 0x1d8]
    rax = v9166;

    // 0x180cf3165: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7064;

    // 0x180cf3169: sub rdx, rax
    rdx = v9211;

    // 0x180cf3176: add rcx, rdx
    rcx = t401;

    // 0x180cf3179: imul rcx, r14
    rcx = t402;

    // 0x180cf317d: add rcx, rax
    rcx = v9231;

    // 0x180cf318a: sub rax, rcx
    rax = t403;

    // 0x180cf318d: imul rax, r10
    rax = v9245;

    // 0x180cf3191: add rax, rcx
    rax = t404;

    // 0x180cf319e: sub rcx, rax
    rcx = t405;

    // 0x180cf31a1: add rax, qword ptr [rbp - 0x118]
    rax = t406;

    // 0x180cf31b2: add rdx, rax
    rdx = t407;

    // 0x180cf31b9: add rdx, rcx
    rdx = v9285;

    // 0x180cf31ea: add rcx, rdx
    rcx = v9328;

    // 0x180cf31ed: imul rcx, r14
    rcx = t408;

    // 0x180cf31f1: sub rdx, rcx
    rdx = t409;

    // 0x180cf31fe: add rsi, rdx
    rsi = t410;

    // 0x180cf3201: imul rsi, r10
    rsi = v9352;

    // 0x180cf3205: sub rdx, rsi
    rdx = t411;

    // 0x180cf3212: add rdi, rdx
    rdi = t412;

    // 0x180cf3215: imul rdi, r9
    rdi = t413;

    // 0x180cf3219: sub rdx, rdi
    rdx = t414;

    // 0x180cf3226: add r9, rdx
    r9 = t415;

    // 0x180cf3229: imul r9, r13
    r9 = t416;

    // 0x180cf322d: sub rdx, r9
    rdx = t417;

    // 0x180cf323a: add r10, rdx
    r10 = t418;

    // 0x180cf323d: imul r10, r15
    r10 = v9418;

    // 0x180cf3241: sub rdx, r10
    rdx = t419;

    // 0x180cf324e: add r11, rdx
    r11 = t420;

    // 0x180cf3255: add rax, qword ptr [rbp - 0x30]
    rax = v2933;

    // 0x180cf3259: add rax, rcx
    rax = t421;

    // 0x180cf325c: add rax, rsi
    rax = t422;

    // 0x180cf325f: add rax, rdi
    rax = t423;

    // 0x180cf3262: add rax, r9
    rax = t424;

    // 0x180cf3265: add rax, r10
    rax = t425;

    // 0x180cf3268: add rax, r11
    rax = v9492;

    // 0x180cf326b: add rax, qword ptr [rbp - 0x10]
    rax = t426;

    // 0x180cf3279: add rcx, rax
    rcx = t427;

    // 0x180cf3283: pop rbp
    rbp = v2057;

    // 0x180406159: mov rsp, r12
    rsp = v7486;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7478;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7657;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8019;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8038;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8108;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8157;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8219;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8377;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8616;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = t428;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8947;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9060;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9182;

    // 0x180406169: call qword ptr [rax + 8]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t429;
    *(uint8_t*)0x7fff001fee4e = t430;
    *(uint8_t*)0x7fff001fee4d = t431;
    *(uint8_t*)0x7fff001fee4c = t432;
    *(uint8_t*)0x7fff001fee4b = t433;
    *(uint8_t*)0x7fff001fee4a = t434;
    *(uint8_t*)0x7fff001fee49 = t435;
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
    *(uint8_t*)0x7fff001fee7f = t436;
    *(uint8_t*)0x7fff001fee7e = t437;
    *(uint8_t*)0x7fff001fee7d = t438;
    *(uint8_t*)0x7fff001fee7c = t439;
    *(uint8_t*)0x7fff001fee7b = t440;
    *(uint8_t*)0x7fff001fee7a = t441;
    *(uint8_t*)0x7fff001fee79 = t442;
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
    *(uint8_t*)0x7fff001fee27 = t443;
    *(uint8_t*)0x7fff001fee26 = t444;
    *(uint8_t*)0x7fff001fee25 = t445;
    *(uint8_t*)0x7fff001fee24 = t446;
    *(uint8_t*)0x7fff001fee23 = t447;
    *(uint8_t*)0x7fff001fee22 = t448;
    *(uint8_t*)0x7fff001fee21 = t449;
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
    *(uint8_t*)0x7fff001feebf = t450;
    *(uint8_t*)0x7fff001feebe = t451;
    *(uint8_t*)0x7fff001feebd = t452;
    *(uint8_t*)0x7fff001feebc = t453;
    *(uint8_t*)0x7fff001feebb = t454;
    *(uint8_t*)0x7fff001feeba = t455;
    *(uint8_t*)0x7fff001feeb9 = t456;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t457;
    *(uint8_t*)0x7fff001feec6 = t458;
    *(uint8_t*)0x7fff001feec5 = t459;
    *(uint8_t*)0x7fff001feec4 = t460;
    *(uint8_t*)0x7fff001feec3 = t461;
    *(uint8_t*)0x7fff001feec2 = t462;
    *(uint8_t*)0x7fff001feec1 = t463;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t464;
    *(uint8_t*)0x7fff001feee6 = t465;
    *(uint8_t*)0x7fff001feee5 = t466;
    *(uint8_t*)0x7fff001feee4 = t467;
    *(uint8_t*)0x7fff001feee3 = t468;
    *(uint8_t*)0x7fff001feee2 = t469;
    *(uint8_t*)0x7fff001feee1 = t470;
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
    *(uint8_t*)0x7fff001feeff = t471;
    *(uint8_t*)0x7fff001feefe = t472;
    *(uint8_t*)0x7fff001feefd = t473;
    *(uint8_t*)0x7fff001feefc = t474;
    *(uint8_t*)0x7fff001feefb = t475;
    *(uint8_t*)0x7fff001feefa = t476;
    *(uint8_t*)0x7fff001feef9 = t477;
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
    *(uint8_t*)0x7fff001fef0f = t478;
    *(uint8_t*)0x7fff001fef0e = t479;
    *(uint8_t*)0x7fff001fef0d = t480;
    *(uint8_t*)0x7fff001fef0c = t481;
    *(uint8_t*)0x7fff001fef0b = t482;
    *(uint8_t*)0x7fff001fef0a = t483;
    *(uint8_t*)0x7fff001fef09 = t484;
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
    *(uint8_t*)0x7fff001fef37 = t485;
    *(uint8_t*)0x7fff001fef36 = t486;
    *(uint8_t*)0x7fff001fef35 = t487;
    *(uint8_t*)0x7fff001fef34 = t488;
    *(uint8_t*)0x7fff001fef33 = t489;
    *(uint8_t*)0x7fff001fef32 = t490;
    *(uint8_t*)0x7fff001fef31 = t491;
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
    *(uint8_t*)0x7fff001fef67 = t492;
    *(uint8_t*)0x7fff001fef66 = t493;
    *(uint8_t*)0x7fff001fef65 = t494;
    *(uint8_t*)0x7fff001fef64 = t495;
    *(uint8_t*)0x7fff001fef63 = t496;
    *(uint8_t*)0x7fff001fef62 = t497;
    *(uint8_t*)0x7fff001fef61 = t498;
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
    *(uint8_t*)0x7fff001fef7f = t499;
    *(uint8_t*)0x7fff001fef7e = t500;
    *(uint8_t*)0x7fff001fef7d = t501;
    *(uint8_t*)0x7fff001fef7c = t502;
    *(uint8_t*)0x7fff001fef7b = t503;
    *(uint8_t*)0x7fff001fef7a = t504;
    *(uint8_t*)0x7fff001fef79 = t505;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t506;
    *(uint8_t*)0x7fff001fefbe = t507;
    *(uint8_t*)0x7fff001fefbd = t508;
    *(uint8_t*)0x7fff001fefbc = t509;
    *(uint8_t*)0x7fff001fefbb = t510;
    *(uint8_t*)0x7fff001fefba = t511;
    *(uint8_t*)0x7fff001fefb9 = t512;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803bf9ea: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801a4e12: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801a4e23: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180cf1c96: push rbp
    *(uint8_t*)0x7fff001fee37 = t506;
    *(uint8_t*)0x7fff001fee36 = t507;
    *(uint8_t*)0x7fff001fee35 = t508;
    *(uint8_t*)0x7fff001fee34 = t509;
    *(uint8_t*)0x7fff001fee33 = t510;
    *(uint8_t*)0x7fff001fee32 = t511;
    *(uint8_t*)0x7fff001fee31 = t512;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180cf1cca: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8a201c3aaa6c5f51;

    // 0x180cf1cd1: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2822;

    // 0x180cf1ce2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8a201c3aaa6c5f52;

    // 0x180cf1cf3: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2856;

    // 0x180cf1d1d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5966755e167605c4;

    // 0x180cf1d26: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2918;

    // 0x180cf1d2f: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint8_t*)0x7fff001fee03 = 0x7f;
    *(uint8_t*)0x7fff001fee02 = 0xff;
    *(uint8_t*)0x7fff001fee01 = 0xb6;
    *(uint64_t*)0x7fff001fee00 = v2933;

    // 0x180cf1d4a: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2957;

    // 0x180cf1d61: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x180cf1d76: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3023;

    // 0x180cf1d80: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3036;

    // 0x180cf1dab: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3094;

    // 0x180cf1db5: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v3121;

    // 0x180cf1dbd: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3140;

    // 0x180cf1dc9: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = t513;
    *(uint8_t*)0x7fff001fec56 = t514;
    *(uint8_t*)0x7fff001fec55 = t515;
    *(uint8_t*)0x7fff001fec54 = t516;
    *(uint8_t*)0x7fff001fec53 = t517;
    *(uint8_t*)0x7fff001fec52 = t518;
    *(uint8_t*)0x7fff001fec51 = t519;
    *(uint64_t*)0x7fff001fec50 = v3155;

    // 0x180cf1df1: mov eax, esi
    *(bytes<0>*)<sym> = t520;

    // 0x180cf1df3: sub eax, ecx
    *(bytes<0>*)<sym> = t521;

    // 0x180cf1df5: mov r8d, ecx
    *(bytes<0>*)<sym> = t522;

    // 0x180cf1df8: neg r8d
    *(bytes<0>*)<sym> = t523;

    // 0x180cf1e00: and r8d, edx
    *(bytes<0>*)<sym> = t524;

    // 0x180cf1e03: and eax, edx
    *(bytes<0>*)<sym> = t525;

    // 0x180cf1e0b: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = t526;
    *(uint8_t*)0x7fff001fec46 = t527;
    *(uint8_t*)0x7fff001fec45 = t528;
    *(uint8_t*)0x7fff001fec44 = t529;
    *(uint8_t*)0x7fff001fec43 = t530;
    *(uint8_t*)0x7fff001fec42 = t531;
    *(uint8_t*)0x7fff001fec41 = t532;
    *(uint64_t*)0x7fff001fec40 = v3185;

    // 0x180cf1e1f: cmp r8d, eax
    *(bytes<0>*)<sym> = t533;

    // 0x180cf1e27: test r8d, r8d
    *(bytes<0>*)<sym> = v3213;

    // 0x180cf1e2e: add edi, esi
    *(bytes<0>*)<sym> = t534;

    // 0x180cf1e30: mov r8d, r10d
    *(bytes<0>*)<sym> = t535;

    // 0x180cf1e33: sub r8d, edi
    *(bytes<0>*)<sym> = t536;

    // 0x180cf1e36: neg edi
    *(bytes<0>*)<sym> = t537;

    // 0x180cf1e38: and edi, edx
    *(bytes<0>*)<sym> = t538;

    // 0x180cf1e3a: add r8d, ebx
    *(bytes<0>*)<sym> = t539;

    // 0x180cf1e3d: and edx, r8d
    *(bytes<0>*)<sym> = t540;

    // 0x180cf1e4f: add r10d, ebx
    *(bytes<0>*)<sym> = t541;

    // 0x180cf1e52: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = t542;

    // 0x180cf1e60: cmp edi, edx
    *(bytes<0>*)<sym> = t543;

    // 0x180cf1e67: test edi, edi
    *(bytes<0>*)<sym> = v3323;

    // 0x180cf1e8c: movzx eax, r11b
    *(bytes<0>*)<sym> = t544;
    *(bytes<0>*)<sym> = t545;

    // 0x180cf1f09: cmp rdx, rcx
    *(bytes<0>*)<sym> = t546;

    // 0x180cf1f10: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3633;

    // 0x180cf1f1b: mov ebx, esi
    *(bytes<0>*)<sym> = t547;

    // 0x180cf1f1d: mov dword ptr [rbp - 0xa8], esi
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = t548;
    *(uint32_t*)0x7fff001fed88 = t547;

    // 0x180cf1f30: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = t549;
    *(uint8_t*)0x7fff001fec86 = t550;
    *(uint8_t*)0x7fff001fec85 = t551;
    *(uint8_t*)0x7fff001fec84 = t552;
    *(uint8_t*)0x7fff001fec83 = t553;
    *(uint8_t*)0x7fff001fec82 = t554;
    *(uint8_t*)0x7fff001fec81 = t555;
    *(uint64_t*)0x7fff001fec80 = v3540;

    // 0x180cf1f5f: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = t556;
    *(uint8_t*)0x7fff001fec8e = t557;
    *(uint8_t*)0x7fff001fec8d = t558;
    *(uint8_t*)0x7fff001fec8c = t559;
    *(uint8_t*)0x7fff001fec8b = t560;
    *(uint8_t*)0x7fff001fec8a = t561;
    *(uint8_t*)0x7fff001fec89 = t562;
    *(uint64_t*)0x7fff001fec88 = v3607;

    // 0x180cf1f74: cmp rdi, rcx
    *(bytes<0>*)<sym> = t563;

    // 0x180cf1f7b: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3766;

    // 0x180cf1f85: mov r8d, edx
    *(bytes<0>*)<sym> = t564;

    // 0x180cf1f88: mov dword ptr [rbp - 0xa4], edx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = t565;
    *(uint32_t*)0x7fff001fed8c = t564;

    // 0x180cf1fbd: and r9d, ebx
    *(bytes<0>*)<sym> = t566;

    // 0x180cf1fd1: cmp rdi, rcx
    *(bytes<0>*)<sym> = t567;

    // 0x180cf1fd8: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3883;

    // 0x180cf1fe5: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3896;

    // 0x180cf203a: and r9d, edi
    *(bytes<0>*)<sym> = t568;

    // 0x180cf203d: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t569;
    *(uint8_t*)0x7fff001fed06 = t570;
    *(uint8_t*)0x7fff001fed05 = t571;
    *(uint8_t*)0x7fff001fed04 = t572;
    *(uint8_t*)0x7fff001fed03 = t573;
    *(uint8_t*)0x7fff001fed02 = t574;
    *(uint8_t*)0x7fff001fed01 = t575;
    *(uint64_t*)0x7fff001fed00 = v4012;

    // 0x180cf2056: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t576;
    *(uint8_t*)0x7fff001fedf6 = t577;
    *(uint8_t*)0x7fff001fedf5 = t578;
    *(uint8_t*)0x7fff001fedf4 = t579;
    *(uint8_t*)0x7fff001fedf3 = t580;
    *(uint8_t*)0x7fff001fedf2 = t581;
    *(uint8_t*)0x7fff001fedf1 = t582;
    *(uint64_t*)0x7fff001fedf0 = v4046;

    // 0x180cf205d: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4064;

    // 0x180cf2071: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t583;
    *(uint8_t*)0x7fff001fed86 = t584;
    *(uint8_t*)0x7fff001fed85 = t585;
    *(uint8_t*)0x7fff001fed84 = t586;
    *(uint8_t*)0x7fff001fed83 = t587;
    *(uint8_t*)0x7fff001fed82 = t588;
    *(uint8_t*)0x7fff001fed81 = t589;
    *(uint64_t*)0x7fff001fed80 = v3181;

    // 0x180cf209d: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t590;
    *(uint8_t*)0x7fff001fecce = t591;
    *(uint8_t*)0x7fff001feccd = t592;
    *(uint8_t*)0x7fff001feccc = t593;
    *(uint8_t*)0x7fff001feccb = t594;
    *(uint8_t*)0x7fff001fecca = t595;
    *(uint8_t*)0x7fff001fecc9 = t596;
    *(uint64_t*)0x7fff001fecc8 = v4007;

    // 0x180cf20b3: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t597;
    *(uint8_t*)0x7fff001fecf6 = t598;
    *(uint8_t*)0x7fff001fecf5 = t599;
    *(uint8_t*)0x7fff001fecf4 = t600;
    *(uint8_t*)0x7fff001fecf3 = t601;
    *(uint8_t*)0x7fff001fecf2 = t602;
    *(uint8_t*)0x7fff001fecf1 = t603;
    *(uint64_t*)0x7fff001fecf0 = v4168;

    // 0x180cf20bd: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4186;

    // 0x180cf20f0: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x180cf216f: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v4390;

    // 0x180cf2176: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4408;

    // 0x180cf218b: cmp rax, rcx
    *(bytes<0>*)<sym> = t604;

    // 0x180cf2191: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4445;

    // 0x180cf2199: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4458;

    // 0x180cf21aa: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4267;

    // 0x180cf21d3: mov qword ptr [rbp - 0x160], r13
    *(uint8_t*)0x7fff001fecd7 = 0x49;
    *(uint8_t*)0x7fff001fecd6 = 0x55;
    *(uint8_t*)0x7fff001fecd5 = 0xa6;
    *(uint8_t*)0x7fff001fecd4 = 0x8;
    *(uint8_t*)0x7fff001fecd3 = 0xb7;
    *(uint8_t*)0x7fff001fecd2 = 0x26;
    *(uint8_t*)0x7fff001fecd1 = 0x60;
    *(uint64_t*)0x7fff001fecd0 = v4352;

    // 0x180cf220f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4593;

    // 0x180cf222a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4631;

    // 0x180cf229d: and r13d, r15d
    *(bytes<0>*)<sym> = t605;

    // 0x180cf22a0: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t606;
    *(uint8_t*)0x7fff001fed66 = t607;
    *(uint8_t*)0x7fff001fed65 = t608;
    *(uint8_t*)0x7fff001fed64 = t609;
    *(uint8_t*)0x7fff001fed63 = t610;
    *(uint8_t*)0x7fff001fed62 = t611;
    *(uint8_t*)0x7fff001fed61 = t612;
    *(uint64_t*)0x7fff001fed60 = v4769;

    // 0x180cf22aa: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2852;

    // 0x180cf22c6: mov ebx, eax
    *(bytes<0>*)<sym> = t613;

    // 0x180cf22c8: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = t614;
    *(uint32_t*)0x7fff001fed90 = t613;

    // 0x180cf22db: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t615;
    *(uint8_t*)0x7fff001fed7e = t616;
    *(uint8_t*)0x7fff001fed7d = t617;
    *(uint8_t*)0x7fff001fed7c = t618;
    *(uint8_t*)0x7fff001fed7b = t619;
    *(uint8_t*)0x7fff001fed7a = t620;
    *(uint8_t*)0x7fff001fed79 = t621;
    *(uint64_t*)0x7fff001fed78 = v4649;

    // 0x180cf2304: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t622;
    *(uint8_t*)0x7fff001fece6 = t623;
    *(uint8_t*)0x7fff001fece5 = t624;
    *(uint8_t*)0x7fff001fece4 = t625;
    *(uint8_t*)0x7fff001fece3 = t626;
    *(uint8_t*)0x7fff001fece2 = t627;
    *(uint8_t*)0x7fff001fece1 = t628;
    *(uint64_t*)0x7fff001fece0 = v4807;

    // 0x180cf2320: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4933;

    // 0x180cf2370: mov dword ptr [rbp - 0x9c], ebx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = t629;
    *(uint32_t*)0x7fff001fed94 = t630;

    // 0x180cf2376: movzx eax, al
    *(bytes<0>*)<sym> = t631;
    *(bytes<0>*)<sym> = t632;

    // 0x180cf2379: and eax, ebx
    *(bytes<0>*)<sym> = t633;

    // 0x180cf237e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t634;
    *(uint8_t*)0x7fff001fedb6 = t635;
    *(uint8_t*)0x7fff001fedb5 = t636;
    *(uint8_t*)0x7fff001fedb4 = t637;
    *(uint8_t*)0x7fff001fedb3 = t638;
    *(uint8_t*)0x7fff001fedb2 = t639;
    *(uint8_t*)0x7fff001fedb1 = t640;
    *(uint64_t*)0x7fff001fedb0 = v5045;

    // 0x180cf239b: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5094;

    // 0x180cf23a6: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5107;

    // 0x180cf23b4: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5127;

    // 0x180cf23c4: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5142;

    // 0x180cf23ce: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = t641;
    *(uint8_t*)0x7fff001fed56 = t642;
    *(uint8_t*)0x7fff001fed55 = t643;
    *(uint8_t*)0x7fff001fed54 = t644;
    *(uint8_t*)0x7fff001fed53 = t645;
    *(uint8_t*)0x7fff001fed52 = t646;
    *(uint8_t*)0x7fff001fed51 = t647;
    *(uint64_t*)0x7fff001fed50 = v5162;

    // 0x180cf23ed: mov ebx, esi
    *(bytes<0>*)<sym> = t648;

    // 0x180cf23fb: movzx esi, bl
    *(bytes<0>*)<sym> = t649;
    *(bytes<0>*)<sym> = t650;

    // 0x180cf23fe: and esi, edx
    *(bytes<0>*)<sym> = t651;

    // 0x180cf2434: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5275;

    // 0x180cf2458: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t652;
    *(uint8_t*)0x7fff001fecbe = t653;
    *(uint8_t*)0x7fff001fecbd = t654;
    *(uint8_t*)0x7fff001fecbc = t655;
    *(uint8_t*)0x7fff001fecbb = t656;
    *(uint8_t*)0x7fff001fecba = t657;
    *(uint8_t*)0x7fff001fecb9 = t658;
    *(uint64_t*)0x7fff001fecb8 = v5298;

    // 0x180cf2462: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v5317;

    // 0x180cf2486: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t659;
    *(uint8_t*)0x7fff001fecae = t660;
    *(uint8_t*)0x7fff001fecad = t661;
    *(uint8_t*)0x7fff001fecac = t662;
    *(uint8_t*)0x7fff001fecab = t663;
    *(uint8_t*)0x7fff001fecaa = t664;
    *(uint8_t*)0x7fff001feca9 = t665;
    *(uint64_t*)0x7fff001feca8 = v5345;

    // 0x180cf2497: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5366;

    // 0x180cf24a4: movzx eax, al
    *(bytes<0>*)<sym> = t666;
    *(bytes<0>*)<sym> = t667;

    // 0x180cf24c2: movzx edx, dl
    *(bytes<0>*)<sym> = t668;
    *(bytes<0>*)<sym> = t669;

    // 0x180cf24ca: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v5451;

    // 0x180cf24f5: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t670;
    *(uint8_t*)0x7fff001fec7e = t671;
    *(uint8_t*)0x7fff001fec7d = t672;
    *(uint8_t*)0x7fff001fec7c = t673;
    *(uint8_t*)0x7fff001fec7b = t674;
    *(uint8_t*)0x7fff001fec7a = t675;
    *(uint8_t*)0x7fff001fec79 = t676;
    *(uint64_t*)0x7fff001fec78 = v5485;

    // 0x180cf2500: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xea;
    *(uint8_t*)0x7fff001fed1e = 0x83;
    *(uint8_t*)0x7fff001fed1d = 0xe2;
    *(uint8_t*)0x7fff001fed1c = 0x12;
    *(uint8_t*)0x7fff001fed1b = 0x16;
    *(uint8_t*)0x7fff001fed1a = 0x4d;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v5500;

    // 0x180cf250c: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t677;
    *(uint8_t*)0x7fff001fecfe = t678;
    *(uint8_t*)0x7fff001fecfd = t679;
    *(uint8_t*)0x7fff001fecfc = t680;
    *(uint8_t*)0x7fff001fecfb = t681;
    *(uint8_t*)0x7fff001fecfa = t682;
    *(uint8_t*)0x7fff001fecf9 = t683;
    *(uint64_t*)0x7fff001fecf8 = v5513;

    // 0x180cf2518: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t684;
    *(uint8_t*)0x7fff001fecee = t685;
    *(uint8_t*)0x7fff001feced = t686;
    *(uint8_t*)0x7fff001fecec = t687;
    *(uint8_t*)0x7fff001feceb = t688;
    *(uint8_t*)0x7fff001fecea = t689;
    *(uint8_t*)0x7fff001fece9 = t690;
    *(uint64_t*)0x7fff001fece8 = v5526;

    // 0x180cf2527: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x60;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x4;
    *(uint64_t*)0x7fff001fecb0 = v5539;

    // 0x180cf2536: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v5552;

    // 0x180cf2545: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5565;

    // 0x180cf2554: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v5578;

    // 0x180cf2563: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v5591;

    // 0x180cf259a: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5608;

    // 0x180cf25a9: add edi, esi
    *(bytes<0>*)<sym> = t691;

    // 0x180cf25ae: cmp rax, rcx
    *(bytes<0>*)<sym> = t692;

    // 0x180cf25c0: cmp rax, 0x3c
    *(bytes<0>*)<sym> = t693;

    // 0x180cf25c4: adc r8d, edi
    *(bytes<0>*)<sym> = t694;

    // 0x180cf2631: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x1a;
    *(uint8_t*)0x7fff001fede6 = 0x6;
    *(uint8_t*)0x7fff001fede5 = 0x96;
    *(uint8_t*)0x7fff001fede4 = 0x59;
    *(uint8_t*)0x7fff001fede3 = 0x81;
    *(uint8_t*)0x7fff001fede2 = 0x99;
    *(uint8_t*)0x7fff001fede1 = 0xfe;
    *(uint64_t*)0x7fff001fede0 = v5819;

    // 0x180cf267a: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5922;

    // 0x180cf269a: add ebx, esi
    *(bytes<0>*)<sym> = t691;

    // 0x180cf269e: cmp rax, r8
    *(bytes<0>*)<sym> = t695;

    // 0x180cf26a4: cmp r11, r8
    *(bytes<0>*)<sym> = t696;

    // 0x180cf26a7: adc edx, ebx
    *(bytes<0>*)<sym> = t697;

    // 0x180cf26c2: mov esi, edi
    *(bytes<0>*)<sym> = t698;

    // 0x180cf26c7: lea ecx, [rdi + rax]
    *(bytes<0>*)<sym> = t698;

    // 0x180cf26ca: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6036;

    // 0x180cf26d0: lea r8d, [rsi + rsi]
    *(bytes<0>*)<sym> = t699;

    // 0x180cf26f6: cmp bl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x180cf26ff: cmp bl, cl
    *(bytes<0>*)<sym> = t700;

    // 0x180cf277c: mov qword ptr [rsi + rdx], rdi
    *(uint64_t*)0x7fff001fec30 = v6278;

    // 0x180cf279b: and esi, eax
    *(bytes<0>*)<sym> = t701;

    // 0x180cf27f2: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0xbe;
    *(uint8_t*)0x7fff001fedf6 = 0x36;
    *(uint8_t*)0x7fff001fedf5 = 0x8;
    *(uint8_t*)0x7fff001fedf4 = 0x4;
    *(uint8_t*)0x7fff001fedf3 = 0x31;
    *(uint8_t*)0x7fff001fedf2 = 0x43;
    *(uint8_t*)0x7fff001fedf1 = 0x12;
    *(uint64_t*)0x7fff001fedf0 = v6434;

    // 0x180cf2828: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x52;
    *(uint8_t*)0x7fff001fedee = 0x72;
    *(uint8_t*)0x7fff001feded = 0x52;
    *(uint8_t*)0x7fff001fedec = 0x25;
    *(uint8_t*)0x7fff001fedeb = 0xa0;
    *(uint8_t*)0x7fff001fedea = 0x24;
    *(uint8_t*)0x7fff001fede9 = 0x66;
    *(uint64_t*)0x7fff001fede8 = v6489;

    // 0x180cf282f: mov qword ptr [rax + rsi], rdi
    *(uint64_t*)0x7fff001fec30 = v6508;

    // 0x180cf28da: mov qword ptr [rax + rdx], rdi
    *(uint64_t*)0x7fff001fec30 = v6705;

    // 0x180cf291c: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t702;
    *(uint8_t*)0x7fff001fee0e = t703;
    *(uint8_t*)0x7fff001fee0d = t704;
    *(uint8_t*)0x7fff001fee0c = t705;
    *(uint8_t*)0x7fff001fee0b = t706;
    *(uint8_t*)0x7fff001fee0a = t707;
    *(uint8_t*)0x7fff001fee09 = t708;
    *(uint64_t*)0x7fff001fee08 = v6585;

    // 0x180cf296c: mov qword ptr [r10 + rsi], rax
    *(uint8_t*)0x7fff001fec37 = t709;
    *(uint8_t*)0x7fff001fec36 = t710;
    *(uint8_t*)0x7fff001fec35 = t711;
    *(uint8_t*)0x7fff001fec34 = t712;
    *(uint8_t*)0x7fff001fec33 = t713;
    *(uint8_t*)0x7fff001fec32 = t714;
    *(uint8_t*)0x7fff001fec31 = t715;
    *(uint64_t*)0x7fff001fec30 = v6886;

    // 0x180cf29a7: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0xfb;
    *(uint8_t*)0x7fff001fedd6 = 0x35;
    *(uint8_t*)0x7fff001fedd5 = 0x40;
    *(uint8_t*)0x7fff001fedd4 = 0x2a;
    *(uint8_t*)0x7fff001fedd3 = 0x7d;
    *(uint8_t*)0x7fff001fedd2 = 0x10;
    *(uint8_t*)0x7fff001fedd1 = 0x67;
    *(uint64_t*)0x7fff001fedd0 = v6956;

    // 0x180cf2a08: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t716;
    *(uint8_t*)0x7fff001fee1e = t717;
    *(uint8_t*)0x7fff001fee1d = t718;
    *(uint8_t*)0x7fff001fee1c = t719;
    *(uint8_t*)0x7fff001fee1b = t720;
    *(uint8_t*)0x7fff001fee1a = t721;
    *(uint8_t*)0x7fff001fee19 = t722;
    *(uint64_t*)0x7fff001fee18 = v7064;

    // 0x180cf2a13: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7004;

    // 0x180cf2b3c: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t723;
    *(uint8_t*)0x7fff001fee26 = t724;
    *(uint8_t*)0x7fff001fee25 = t725;
    *(uint8_t*)0x7fff001fee24 = t726;
    *(uint8_t*)0x7fff001fee23 = t727;
    *(uint8_t*)0x7fff001fee22 = t728;
    *(uint8_t*)0x7fff001fee21 = t729;
    *(uint64_t*)0x7fff001fee20 = v7401;

    // 0x180cf2b8d: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t730;
    *(uint8_t*)0x7fff001fee46 = t731;
    *(uint8_t*)0x7fff001fee45 = t732;
    *(uint8_t*)0x7fff001fee44 = t733;
    *(uint8_t*)0x7fff001fee43 = t734;
    *(uint8_t*)0x7fff001fee42 = t735;
    *(uint8_t*)0x7fff001fee41 = t736;
    *(uint64_t*)0x7fff001fee40 = v7409;

    // 0x180cf2b91: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t737;
    *(uint8_t*)0x7fff001fee7e = t738;
    *(uint8_t*)0x7fff001fee7d = t739;
    *(uint8_t*)0x7fff001fee7c = t740;
    *(uint8_t*)0x7fff001fee7b = t741;
    *(uint8_t*)0x7fff001fee7a = t742;
    *(uint8_t*)0x7fff001fee79 = t743;
    *(uint64_t*)0x7fff001fee78 = v7478;

    // 0x180cf2c1e: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t744;
    *(uint8_t*)0x7fff001feebe = t745;
    *(uint8_t*)0x7fff001feebd = t746;
    *(uint8_t*)0x7fff001feebc = t747;
    *(uint8_t*)0x7fff001feebb = t748;
    *(uint8_t*)0x7fff001feeba = t749;
    *(uint8_t*)0x7fff001feeb9 = t750;
    *(uint64_t*)0x7fff001feeb8 = v7657;

    // 0x180cf2d3d: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t751;
    *(uint8_t*)0x7fff001feec6 = t752;
    *(uint8_t*)0x7fff001feec5 = t753;
    *(uint8_t*)0x7fff001feec4 = t754;
    *(uint8_t*)0x7fff001feec3 = t755;
    *(uint8_t*)0x7fff001feec2 = t756;
    *(uint8_t*)0x7fff001feec1 = t757;
    *(uint64_t*)0x7fff001feec0 = v8019;

    // 0x180cf2d4c: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v8038;

    // 0x180cf2d9e: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t758;
    *(uint8_t*)0x7fff001feee6 = t759;
    *(uint8_t*)0x7fff001feee5 = t760;
    *(uint8_t*)0x7fff001feee4 = t761;
    *(uint8_t*)0x7fff001feee3 = t762;
    *(uint8_t*)0x7fff001feee2 = t763;
    *(uint8_t*)0x7fff001feee1 = t764;
    *(uint64_t*)0x7fff001feee0 = v8108;

    // 0x180cf2dd9: mov qword ptr [r12 + 0xb8], rdi
    *(uint8_t*)0x7fff001feeff = t765;
    *(uint8_t*)0x7fff001feefe = t766;
    *(uint8_t*)0x7fff001feefd = t767;
    *(uint8_t*)0x7fff001feefc = t768;
    *(uint8_t*)0x7fff001feefb = t769;
    *(uint8_t*)0x7fff001feefa = t770;
    *(uint8_t*)0x7fff001feef9 = t771;
    *(uint64_t*)0x7fff001feef8 = v8157;

    // 0x180cf2e19: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t772;
    *(uint8_t*)0x7fff001fef3e = t773;
    *(uint8_t*)0x7fff001fef3d = t774;
    *(uint8_t*)0x7fff001fef3c = t775;
    *(uint8_t*)0x7fff001fef3b = t776;
    *(uint8_t*)0x7fff001fef3a = t777;
    *(uint8_t*)0x7fff001fef39 = t778;
    *(uint64_t*)0x7fff001fef38 = v8219;

    // 0x180cf2e4b: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t779;
    *(uint8_t*)0x7fff001fee2e = t780;
    *(uint8_t*)0x7fff001fee2d = t781;
    *(uint8_t*)0x7fff001fee2c = t782;
    *(uint8_t*)0x7fff001fee2b = t783;
    *(uint8_t*)0x7fff001fee2a = t784;
    *(uint8_t*)0x7fff001fee29 = t785;
    *(uint64_t*)0x7fff001fee28 = v8269;

    // 0x180cf2ecb: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t786;
    *(uint8_t*)0x7fff001fef66 = t787;
    *(uint8_t*)0x7fff001fef65 = t788;
    *(uint8_t*)0x7fff001fef64 = t789;
    *(uint8_t*)0x7fff001fef63 = t790;
    *(uint8_t*)0x7fff001fef62 = t791;
    *(uint8_t*)0x7fff001fef61 = t792;
    *(uint64_t*)0x7fff001fef60 = v8377;

    // 0x180cf2efa: and edi, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t793;

    // 0x180cf2f00: mov eax, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t613;

    // 0x180cf2f0a: and eax, ebx
    *(bytes<0>*)<sym> = t794;

    // 0x180cf2f0c: and edi, eax
    *(bytes<0>*)<sym> = t795;

    // 0x180cf2f11: mov esi, dword ptr [rbp - 0xa4]
    *(bytes<0>*)<sym> = t564;

    // 0x180cf2f17: and esi, ebx
    *(bytes<0>*)<sym> = t796;

    // 0x180cf2f20: and eax, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t797;

    // 0x180cf2f26: and eax, esi
    *(bytes<0>*)<sym> = t798;

    // 0x180cf2f5f: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t799;
    *(uint8_t*)0x7fff001fef7e = t800;
    *(uint8_t*)0x7fff001fef7d = t801;
    *(uint8_t*)0x7fff001fef7c = t802;
    *(uint8_t*)0x7fff001fef7b = t803;
    *(uint8_t*)0x7fff001fef7a = t804;
    *(uint8_t*)0x7fff001fef79 = t805;
    *(uint64_t*)0x7fff001fef78 = v8616;

    // 0x180cf2f7a: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t806;
    *(uint8_t*)0x7fff001fef9e = t807;
    *(uint8_t*)0x7fff001fef9d = t808;
    *(uint8_t*)0x7fff001fef9c = t809;
    *(uint8_t*)0x7fff001fef9b = t810;
    *(uint8_t*)0x7fff001fef9a = t811;
    *(uint8_t*)0x7fff001fef99 = t812;
    *(uint64_t*)0x7fff001fef98 = v8608;

    // 0x180cf2f82: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t813;
    *(uint8_t*)0x7fff001fef96 = t814;
    *(uint8_t*)0x7fff001fef95 = t815;
    *(uint8_t*)0x7fff001fef94 = t816;
    *(uint8_t*)0x7fff001fef93 = t817;
    *(uint8_t*)0x7fff001fef92 = t818;
    *(uint8_t*)0x7fff001fef91 = t819;
    *(uint64_t*)0x7fff001fef90 = v8598;

    // 0x180cf305d: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t820;
    *(uint8_t*)0x7fff001fefb6 = t821;
    *(uint8_t*)0x7fff001fefb5 = t822;
    *(uint8_t*)0x7fff001fefb4 = t823;
    *(uint8_t*)0x7fff001fefb3 = t824;
    *(uint8_t*)0x7fff001fefb2 = t825;
    *(uint8_t*)0x7fff001fefb1 = t826;
    *(uint64_t*)0x7fff001fefb0 = v8947;

    // 0x180cf30c5: mov qword ptr [r12 + 0x178], rdi
    *(uint8_t*)0x7fff001fefbf = t827;
    *(uint8_t*)0x7fff001fefbe = t828;
    *(uint8_t*)0x7fff001fefbd = t829;
    *(uint8_t*)0x7fff001fefbc = t830;
    *(uint8_t*)0x7fff001fefbb = t831;
    *(uint8_t*)0x7fff001fefba = t832;
    *(uint8_t*)0x7fff001fefb9 = t833;
    *(uint64_t*)0x7fff001fefb8 = v9060;

    // 0x180cf3114: mov qword ptr [r12 + 0x188], rsi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v9136;

    // 0x180cf311c: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v9128;

    // 0x180cf314b: mov qword ptr [r12 + 0x190], rcx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v9182;

    // 0x180cf31bc: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t834;
    *(uint8_t*)0x7fff001fefde = t835;
    *(uint8_t*)0x7fff001fefdd = t836;
    *(uint8_t*)0x7fff001fefdc = t837;
    *(uint8_t*)0x7fff001fefdb = t838;
    *(uint8_t*)0x7fff001fefda = t839;
    *(uint8_t*)0x7fff001fefd9 = t840;
    *(uint64_t*)0x7fff001fefd8 = v9297;

    // 0x18040615c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x61;
    *(uint64_t*)0x7fff001fee38 = 0x180406161;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    *(bytes<0>*)<sym> = t841;

    // 0x180406169: call qword ptr [rax + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x61;
    *(uint64_t*)0x7fff001feff8 = 0x18040616c;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;
```
