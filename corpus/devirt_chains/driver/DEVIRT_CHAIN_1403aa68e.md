# Devirtualized pseudocode — chain driver_1403aa68e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403aa68e` |
| seed | `0x972ccd1521b142a8` |
| insns_emulated | `3919` |
| expected_insns | `1410` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258e6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1371 |
| raw mem_writes | 6193 |
| stmts after lifting | 2824 |
| constant-only writes before fold | 1405 |
| constant-only writes after fold  | 1405 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 808 |
| CSE duplicate RHS avoided | 81 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.92 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258e8
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = zext<?>(v3198)
    t3 = (v3230 * v3206)
    t4 = (v3269 - v3232)
    t5 = (v3285 + v3232)
    t6 = (v3375 * v3206)
    t7 = (v3381 - v3377)
    t8 = (v3397 + v3377)
    t9 = (v3491 * v3206)
   t10 = (v3518 + v3526)
   t11 = (v3555 - v3549)
   t12 = (v3571 + v3563)
   t13 = (v3581 + v3549)
   t14 = (v3611 - v2944)
   t15 = (v3626 + v3618)
   t16 = (v3636 + v2944)
   t17 = (v3927 * v3206)
   t18 = (v3929 - v3937)
   t19 = (v3949 + v3937)
   t20 = (0x3 + v2944)
   t21 = (v4046 >> 0x3f)
   t22 = (v4055 >> 0x3f)
   t23 = zext<?>(v4064)
   t24 = concat(extract<63:8>(v4065), (extract<7:0>(v4057) ^ extract<7:0>(v4048)))
   t25 = zext<?>(v4074)
   t26 = concat(extract<63:8>(v4075), (extract<7:0>(v4057) ^ 0x77))
   t27 = concat(extract<63:8>(v4065), ((extract<7:0>(v4057) ^ extract<7:0>(v4048)) & (extract<7:0>(v4057) ^ 0x77)))
   t28 = concat(extract<63:8>(v4065), (((extract<7:0>(v4057) ^ extract<7:0>(v4048)) & (extract<7:0>(v4057) ^ 0x77)) ^ extract<7:0>(v4048)))
   t29 = (v4104 ^ v4102)
   t30 = (v4106 * v4102)
   t31 = (v4117 >> 0x3c)
   t32 = (v4143 >> 0x20)
   t33 = zext<?>(v4154)
   t34 = (v4147 >> (zext<64>(extract<7:0>(v4119)) & 0x3f))
   t35 = (v4157 ^ v4113)
   t36 = (v4173 ^ v4171)
   t37 = (v4175 * v4171)
   t38 = (v4186 >> 0x3c)
   t39 = (v4206 >> 0x20)
   t40 = zext<?>(v4217)
   t41 = (v4210 >> (zext<64>(extract<7:0>(v4188)) & 0x3f))
   t42 = (v4164 * v4227)
   t43 = (v4220 ^ v4182)
   t44 = (v4233 * v4171)
   t45 = (v4229 ^ v4240)
   t46 = (v4253 ^ v4251)
   t47 = (v4266 * v4251)
   t48 = (v4277 >> 0x3c)
   t49 = (v4286 >> 0x20)
   t50 = zext<?>(v4301)
   t51 = (v4294 >> (zext<64>(extract<7:0>(v4279)) & 0x3f))
   t52 = (v4311 ^ v4244)
   t53 = (v4304 ^ v4273)
   t54 = (v4320 * v4251)
   t55 = (v4327 ^ v4240)
   t56 = (v4340 ^ v4338)
   t57 = (v4342 * v4338)
   t58 = (v4353 >> 0x3c)
   t59 = (v4362 >> 0x20)
   t60 = zext<?>(v4373)
   t61 = (v4366 >> (zext<64>(extract<7:0>(v4355)) & 0x3f))
   t62 = (v4383 ^ v4331)
   t63 = (v4385 | v4313)
   t64 = (v4376 ^ v4349)
   t65 = (v4399 * v4338)
   t66 = (v4406 ^ v4240)
   t67 = (v4417 ^ v4410)
   t68 = (v4419 | v4392)
   t69 = concat(extract<63:8>(v4392), ((v4440 == 0) ? 0x1 : 0x0))
   t70 = concat(extract<63:8>(v4065), ~((((extract<7:0>(v4057) ^ extract<7:0>(v4048)) & (extract<7:0>(v4057) ^ 0x77)) ^ extract<7:0>(v4048))))
   t71 = concat(extract<63:8>(v4392), (((v4440 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4057) ^ extract<7:0>(v4048)) & (extract<7:0>(v4057) ^ 0x77)) ^ extract<7:0>(v4048)))))
   t72 = concat(extract<63:8>(v4057), (extract<7:0>(v4057) ^ (((v4440 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4057) ^ extract<7:0>(v4048)) & (extract<7:0>(v4057) ^ 0x77)) ^ extract<7:0>(v4048))))))
   t73 = concat(extract<63:8>(v4057), ((extract<7:0>(v4057) ^ (((v4440 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4057) ^ extract<7:0>(v4048)) & (extract<7:0>(v4057) ^ 0x77)) ^ extract<7:0>(v4048))))) & (extract<7:0>(v4057) ^ 0x77)))
   t74 = concat(extract<63:8>(v4057), (((extract<7:0>(v4057) ^ (((v4440 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4057) ^ extract<7:0>(v4048)) & (extract<7:0>(v4057) ^ 0x77)) ^ extract<7:0>(v4048))))) & (extract<7:0>(v4057) ^ 0x77)) ^ (((v4440 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4057) ^ extract<7:0>(v4048)) & (extract<7:0>(v4057) ^ 0x77)) ^ extract<7:0>(v4048))))))
   t75 = zext<?>(v4493)
   t76 = (v4038 * v4494)
   t77 = (v4454 + v4496)
   t78 = (v4502 * v4510)
   t79 = (v4530 - v4512)
   t80 = (v4546 + v4538)
   t81 = (v4560 + v4512)
   t82 = (v4620 * v4500)
   t83 = (v4658 + v4666)
   t84 = (v4683 * v4510)
   t85 = (v4711 + v4719)
   t86 = (v4768 - v4752)
   t87 = (v4752 + v4516)
   t88 = (v4800 * v2805)
   t89 = (v4808 & v4806)
   t90 = (v4817 & v4806)
   t91 = (v4848 >> 0x21)
   t92 = zext<?>(v4868)
   t93 = (v4894 + 0x24)
   t94 = (v4896 & v4806)
   t95 = zext<?>(v4919)
   t96 = (v4920 << 0x21)
   t97 = (v4904 - v4792)
   t98 = (v4935 + v4928)
   t99 = concat(extract<63:8>(v5003), ~(extract<7:0>(v3198)))
  t100 = concat(extract<63:8>(v5007), ~(v4492))
  t101 = concat(extract<63:8>(v5007), (~(v4492) | ~(extract<7:0>(v3198))))
  t102 = (v5018 - v5020)
  t103 = zext<?>(v5031)
  t104 = zext<?>(v5034)
  t105 = (v4995 * v5035)
  t106 = (v5053 + v5022)
  t107 = (v5074 - v5020)
  t108 = (v5076 + v5067)
  t109 = (v5092 + v5020)
  t110 = (v5084 - v5092)
  t111 = (v5106 + v5098)
  t112 = concat(extract<63:8>(v4670), v3905)
  t113 = (v5154 & v4806)
  t114 = (v5163 + 0x24)
  t115 = (v5165 & v4806)
  t116 = zext<?>(v5189)
  t117 = concat(0x0, (((~(v5207) & ~(v5211)) == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v5223)
  t119 = (v5224 << 0x21)
  t120 = (v5173 - v5122)
  t121 = (v5239 + v5232)
  t122 = zext<?>(v5261)
  t123 = concat(extract<63:8>(v5262), 0x0)
  t124 = zext<?>(v5271)
  t125 = zext<?>(v5278)
  t126 = concat(extract<63:8>(v5272), (v3905 - extract<7:0>((v5264 + v5264))))
  t127 = zext<?>(v5289)
  t128 = concat(extract<63:8>(v5290), 0x2f)
  t129 = zext<?>(v5319)
  t130 = concat(extract<63:8>(v5320), 0x4)
  t131 = concat(extract<63:8>(v5276), 0x4)
  t132 = zext<?>(v5336)
  t133 = concat(extract<63:8>(v5337), 0x17)
  t134 = zext<?>(v5346)
  t135 = concat(extract<63:8>(v5347), 0x7)
  t136 = concat(extract<63:8>(v5272), ((v3905 - extract<7:0>((v5264 + v5264))) & 0x7))
  t137 = concat(extract<63:8>(v5276), (((~(v5405) & ~(v5409)) == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v5421)
  t139 = concat(extract<63:8>(v5337), (0x17 - (((~(v5405) & ~(v5409)) == 1) ? 0x1 : 0x0)))
  t140 = zext<?>(v5440)
  t141 = concat(extract<63:8>(v5337), ((0x17 - (((~(v5405) & ~(v5409)) == 1) ? 0x1 : 0x0)) << 0x3))
  t142 = concat(extract<63:8>(v5337), (((0x17 - (((~(v5405) & ~(v5409)) == 1) ? 0x1 : 0x0)) << 0x3) | ((v3905 - extract<7:0>((v5264 + v5264))) & 0x7)))
  t143 = concat(extract<63:8>(v5422), 0x7)
  t144 = concat(extract<63:8>(v5441), ((0x17 - (((~(v5405) & ~(v5409)) == 1) ? 0x1 : 0x0)) & 0x7))
  t145 = concat(extract<63:8>(v4670), 0x2)
  t146 = concat(extract<63:8>(v5347), 0x0)
  t147 = concat(extract<63:8>(v5422), (((~(v5537) & ~(v5541)) == 1) ? 0x1 : 0x0))
  t148 = concat(0x0, (((~(v5405) & ~(v5409)) == 1) ? 0x1 : 0x0))
  t149 = concat(0x0, -((((~(v5405) & ~(v5409)) == 1) ? 0x1 : 0x0)))
  t150 = concat(extract<63:8>(v5347), ((v5566 == 1) ? 0x1 : 0x0))
  t151 = concat(extract<63:8>(v5347), (((v5566 == 1) ? 0x1 : 0x0) & (((~(v5405) & ~(v5409)) == 1) ? 0x1 : 0x0)))
  t152 = concat(extract<63:8>(v5347), ((((v5566 == 1) ? 0x1 : 0x0) & (((~(v5405) & ~(v5409)) == 1) ? 0x1 : 0x0)) | (((~(v5537) & ~(v5541)) == 1) ? 0x1 : 0x0)))
  t153 = concat(0x0, (0x2 - ((((v5566 == 1) ? 0x1 : 0x0) & (((~(v5405) & ~(v5409)) == 1) ? 0x1 : 0x0)) | (((~(v5537) & ~(v5541)) == 1) ? 0x1 : 0x0))))
  t154 = concat(0x0, ((0x2 - ((((v5566 == 1) ? 0x1 : 0x0) & (((~(v5405) & ~(v5409)) == 1) ? 0x1 : 0x0)) | (((~(v5537) & ~(v5541)) == 1) ? 0x1 : 0x0))) << 0x6))
  t155 = concat(extract<63:8>(v5337), ((((0x17 - (((~(v5405) & ~(v5409)) == 1) ? 0x1 : 0x0)) << 0x3) | ((v3905 - extract<7:0>((v5264 + v5264))) & 0x7)) & 0x3f))
  t156 = concat(extract<63:8>(v5337), (((((0x17 - (((~(v5405) & ~(v5409)) == 1) ? 0x1 : 0x0)) << 0x3) | ((v3905 - extract<7:0>((v5264 + v5264))) & 0x7)) & 0x3f) | ((0x2 - ((((v5566 == 1) ? 0x1 : 0x0) & (((~(v5405) & ~(v5409)) == 1) ? 0x1 : 0x0)) | (((~(v5537) & ~(v5541)) == 1) ? 0x1 : 0x0))) << 0x6)))
  t157 = (v5641 ^ v5637)
  t158 = (v5643 * v5637)
  t159 = (v5654 >> 0x3c)
  t160 = (v5682 >> 0x6)
  t161 = zext<?>(v5693)
  t162 = (v5686 >> (zext<64>(extract<7:0>(v5656)) & 0x3f))
  t163 = (v5711 ^ v5709)
  t164 = (v5715 * v5709)
  t165 = (v5726 >> 0x3c)
  t166 = (v5735 >> 0x6)
  t167 = zext<?>(v5746)
  t168 = (v5739 >> (zext<64>(extract<7:0>(v5728)) & 0x3f))
  t169 = (v5696 ^ v5650)
  t170 = (v5756 * v5637)
  t171 = (v5749 ^ v5722)
  t172 = (v5767 * v5709)
  t173 = (v5763 ^ v5774)
  t174 = (v5787 ^ v5785)
  t175 = (v5789 * v5785)
  t176 = (v5800 >> 0x3c)
  t177 = (v5809 >> 0x6)
  t178 = zext<?>(v5824)
  t179 = (v5817 >> (zext<64>(extract<7:0>(v5802)) & 0x3f))
  t180 = (v5834 ^ v5778)
  t181 = (v5827 ^ v5796)
  t182 = (v5856 * v5785)
  t183 = (v5863 ^ v5774)
  t184 = (v5874 ^ v5867)
  t185 = (v5876 | v5843)
  t186 = concat(0x0, ((v5926 == 1) ? 0x1 : 0x0))
  t187 = (v5932 ^ v5930)
  t188 = (v5934 * v5930)
  t189 = (v5945 >> 0x3c)
  t190 = (v5954 >> 0x6)
  t191 = zext<?>(v5965)
  t192 = (v5958 >> (zext<64>(extract<7:0>(v5947)) & 0x3f))
  t193 = (v5968 ^ v5941)
  t194 = (v5975 * v5930)
  t195 = (v5982 ^ v5774)
  t196 = (v5993 ^ v5986)
  t197 = concat(0x0, ((v6000 == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v6017)
  t199 = (v5906 * v6018)
  t200 = (v6025 + v5896)
  t201 = (v6109 * v5035)
  t202 = (v6117 + v6142)
  t203 = (v6169 * v6029)
  t204 = (v6185 + v6142)
  t205 = (v6189 - v6199)
  t206 = (v6211 + v6199)
  t207 = concat(0x0, (0x1 & extract<7:0>(v3198)))
  t208 = zext<?>(v7116)
  t209 = (v7107 * v7117)
  t210 = concat(extract<63:8>(v7143), (v4492 & extract<7:0>(v3198)))
  t211 = zext<?>(v7160)
  t212 = zext<?>(v7163)
  t213 = (v6851 + v7130)
  t214 = (v7195 - v7182)
  t215 = (v7197 * v7164)
  t216 = (v7182 + v7205)
  t217 = (v7217 - v7209)
  t218 = (v7229 ^ v7227)
  t219 = (v7231 * v7227)
  t220 = (v7242 >> 0x3c)
  t221 = (v7251 >> 0x6)
  t222 = zext<?>(v7264)
  t223 = (v7257 >> (zext<64>(extract<7:0>(v7244)) & 0x3f))
  t224 = (v7267 ^ v7238)
  t225 = (v7274 * v7227)
  t226 = (v7281 ^ v5774)
  t227 = (v7285 - v6851)
  t228 = (v7331 - v7130)
  t229 = (v7339 - v7205)
  t230 = (v7363 + v7355)
  t231 = (v7377 ^ v7373)
  t232 = (v7379 * v7373)
  t233 = (v7390 >> 0x3c)
  t234 = (v7399 >> 0x6)
  t235 = zext<?>(v7410)
  t236 = (v7403 >> (zext<64>(extract<7:0>(v7392)) & 0x3f))
  t237 = (v7413 ^ v7386)
  t238 = (v7420 * v7373)
  t239 = (v7433 ^ v7431)
  t240 = (v7435 * v7431)
  t241 = (v7446 >> 0x3c)
  t242 = (v7455 >> 0x6)
  t243 = zext<?>(v7466)
  t244 = (v7459 >> (zext<64>(extract<7:0>(v7448)) & 0x3f))
  t245 = (v7469 ^ v7442)
  t246 = (v7476 * v7431)
  t247 = (v7427 ^ v7483)
  t248 = concat(0x0, ((v7533 == 1) ? 0x1 : 0x0))
  t249 = (v7539 ^ v7537)
  t250 = (v7541 * v7537)
  t251 = (v7552 >> 0x3c)
  t252 = (v7561 >> 0x6)
  t253 = zext<?>(v7572)
  t254 = (v7565 >> (zext<64>(extract<7:0>(v7554)) & 0x3f))
  t255 = (v7575 ^ v7548)
  t256 = (v7589 * v7537)
  t257 = (v7596 ^ v7483)
  t258 = concat(0x0, ((v7622 == 1) ? 0x1 : 0x0))
  t259 = (v7628 ^ v7626)
  t260 = (v7630 * v7626)
  t261 = (v7641 >> 0x3c)
  t262 = (v7650 >> 0x6)
  t263 = zext<?>(v7661)
  t264 = (v7654 >> (zext<64>(extract<7:0>(v7643)) & 0x3f))
  t265 = (v7664 ^ v7637)
  t266 = (v7688 * v7626)
  t267 = (v7695 ^ v7483)
  t268 = concat(0x0, ((v7714 == 1) ? 0x1 : 0x0))
  t269 = zext<?>(v7720)
  t270 = (v7732 ^ v7730)
  t271 = (v7734 * v7730)
  t272 = (v7745 >> 0x3c)
  t273 = (v7754 >> 0x6)
  t274 = zext<?>(v7765)
  t275 = (v7758 >> (zext<64>(extract<7:0>(v7747)) & 0x3f))
  t276 = (v7768 ^ v7741)
  t277 = (v7784 * v7730)
  t278 = (v7791 ^ v7483)
  t279 = (v7813 - v7815)
  t280 = (v7817 - v7130)
  t281 = (v7825 - v7205)
  t282 = (v7859 + v7851)
  t283 = (v7869 + v7130)
  t284 = (v7877 + v7205)
  t285 = (v7901 + v7913)
  t286 = (v7955 + v7963)
  t287 = (v7965 + v7967)
  t288 = (v7985 | v7117)
  t289 = (v8037 * v7987)
  t290 = (v8049 * v7963)
  t291 = (v8051 + v7971)
  t292 = (v8063 - v8045)
  t293 = (v8071 * v7164)
  t294 = (v7965 - v8083)
  t295 = (v8085 - v8079)
  t296 = (v8101 + v8093)
  t297 = (v8111 * v7963)
  t298 = (v7971 + v8117)
  t299 = (v8113 + v7971)
  t300 = (v8121 - v8045)
  t301 = (v8137 - v8045)
  t302 = (v8145 - v8079)
  t303 = (v8153 - v8079)
  t304 = (v8083 + v8171)
  t305 = (v8195 + v8079)
  t306 = (v8275 - v8117)
  t307 = -(v8117)
  t308 = (v8317 * v8319)
  t309 = (v8299 + v8321)
  t310 = (v8309 - v8321)
  t311 = (v8301 - v8321)
  t312 = (v8353 * v8333)
  t313 = (v8325 + v8373)
  t314 = (v8341 - v8373)
  t315 = (v8333 - v8373)
  t316 = (v8472 | v5876)
  t317 = (v8474 | v5836)
  t318 = concat(extract<63:8>(v8267), ((v8486 == 0) ? 0x1 : 0x0))
  t319 = concat(extract<63:8>(v8267), (((v8486 == 0) ? 0x1 : 0x0) | 0x1))
  t320 = zext<?>(v8535)
  t321 = (v8549 * v8464)
  t322 = (v8562 + v8556)
  t323 = (v7971 + v2944)
  t324 = (v8635 | v8349)
  t325 = (v8642 * v8589)
  t326 = (v8649 + v8171)
  t327 = (v8682 + v8680)
  t328 = (v8684 + v8672)
  t329 = (v8847 * v8319)
  t330 = (v8859 - v8855)
  t331 = (v8877 * v8867)
  t332 = (v8896 + v8855)
  t333 = (v8912 + v8904)
  t334 = (v8914 + v8884)
  t335 = (v9048 * v9056)
  t336 = concat(extract<63:8>(v9056), (v7115 | 0x88))
  t337 = zext<?>(v9101)
  t338 = zext<?>(v9104)
  t339 = (v9105 | v8875)
  t340 = (v9112 * v9092)
  t341 = (v9143 ^ v9139)
  t342 = (v9145 * v9139)
  t343 = (v9156 >> 0x3c)
  t344 = (v9165 >> 0x6)
  t345 = zext<?>(v9178)
  t346 = (v9171 >> (zext<64>(extract<7:0>(v9158)) & 0x3f))
  t347 = (v9141 ^ v9194)
  t348 = (v9196 * v9194)
  t349 = (v9207 >> 0x3c)
  t350 = (v9216 >> 0x6)
  t351 = zext<?>(v9227)
  t352 = (v9220 >> (zext<64>(extract<7:0>(v9209)) & 0x3f))
  t353 = zext<?>(v9237)
  t354 = zext<?>(v9245)
  t355 = zext<?>(v9250)
  t356 = zext<?>(v9258)
  t357 = zext<?>(v9263)
  t358 = concat(extract<63:8>(v9264), (extract<7:0>(v9263) ^ 0xfb))
  t359 = concat(extract<63:8>(v9264), ((extract<7:0>(v9263) ^ 0xfb) + 0xca))
  t360 = zext<?>(v9290)
  t361 = (v9300 - v9135)
  t362 = (v9308 - v9135)
  t363 = (v9316 - v9135)
  t364 = (v9135 + v8978)
  t365 = (v9408 + v9400)
  t366 = (v9476 - v9478)
  t367 = (v9480 + v9488)
  t368 = (v9528 * v7987)
  t369 = (v9490 - v9540)
  t370 = (v9556 * v9548)
  t371 = (v9562 - v9536)
  t372 = (v9570 - v9558)
  t373 = (v9586 + v9578)
  t374 = (v9536 + v9510)
  t375 = (v9548 - v9558)
  t376 = (v9596 + v9558)
  t377 = (v9640 + v9632)
  t378 = (v9681 + v7795)
  t379 = (v9038 - v9746)
  t380 = (v9748 + v9756)
  t381 = (v9758 * v7164)
  t382 = (v9748 - v9760)
  t383 = (v9772 + v9764)
  t384 = (v9774 + 0xcc84)
  t385 = (v9802 + v9794)
  t386 = (v9816 + v9756)
  t387 = (v9844 + v9746)
  t388 = (v9852 + v9760)
  t389 = (v9884 + v7923)
  t390 = (v9900 + v9892)
  t391 = (v10076 * v10074)
  t392 = (v10082 >> 0x20)
  t393 = (v10091 >> 0x3c)
  t394 = (v10084 >> (zext<64>(extract<7:0>(v10093)) & 0x3f))
  t395 = (v10100 ^ v10078)
  t396 = (v10109 * v10074)
  t397 = (v10116 ^ v10070)
  t398 = (v10072 << 0x30)
  t399 = (v10127 | v9966)
  t400 = (v10141 * v10120)
  t401 = -(v10143)
  t402 = (v10159 * v10120)
  t403 = (v10165 ^ v10070)
  t404 = (v10167 ^ v10161)
  t405 = (v10181 * v10120)
  t406 = (v10187 - v10183)
  t407 = extract<63:56>(v2048)
  t408 = extract<55:48>(v2048)
  t409 = extract<47:40>(v2048)
  t410 = extract<39:32>(v2048)
  t411 = extract<31:24>(v2048)
  t412 = extract<23:16>(v2048)
  t413 = extract<15:8>(v2048)
  t414 = extract<63:56>(v2050)
  t415 = extract<55:48>(v2050)
  t416 = extract<47:40>(v2050)
  t417 = extract<39:32>(v2050)
  t418 = extract<31:24>(v2050)
  t419 = extract<23:16>(v2050)
  t420 = extract<15:8>(v2050)
  t421 = extract<63:56>(v2054)
  t422 = extract<55:48>(v2054)
  t423 = extract<47:40>(v2054)
  t424 = extract<39:32>(v2054)
  t425 = extract<31:24>(v2054)
  t426 = extract<23:16>(v2054)
  t427 = extract<15:8>(v2054)
  t428 = extract<63:56>(v2058)
  t429 = extract<55:48>(v2058)
  t430 = extract<47:40>(v2058)
  t431 = extract<39:32>(v2058)
  t432 = extract<31:24>(v2058)
  t433 = extract<23:16>(v2058)
  t434 = extract<15:8>(v2058)
  t435 = extract<63:56>(v2056)
  t436 = extract<55:48>(v2056)
  t437 = extract<47:40>(v2056)
  t438 = extract<39:32>(v2056)
  t439 = extract<31:24>(v2056)
  t440 = extract<23:16>(v2056)
  t441 = extract<15:8>(v2056)
  t442 = extract<63:56>(v2051)
  t443 = extract<55:48>(v2051)
  t444 = extract<47:40>(v2051)
  t445 = extract<39:32>(v2051)
  t446 = extract<31:24>(v2051)
  t447 = extract<23:16>(v2051)
  t448 = extract<15:8>(v2051)
  t449 = extract<63:56>(v2053)
  t450 = extract<55:48>(v2053)
  t451 = extract<47:40>(v2053)
  t452 = extract<39:32>(v2053)
  t453 = extract<31:24>(v2053)
  t454 = extract<23:16>(v2053)
  t455 = extract<15:8>(v2053)
  t456 = extract<63:56>(v2055)
  t457 = extract<55:48>(v2055)
  t458 = extract<47:40>(v2055)
  t459 = extract<39:32>(v2055)
  t460 = extract<31:24>(v2055)
  t461 = extract<23:16>(v2055)
  t462 = extract<15:8>(v2055)
  t463 = extract<63:56>(v2057)
  t464 = extract<55:48>(v2057)
  t465 = extract<47:40>(v2057)
  t466 = extract<39:32>(v2057)
  t467 = extract<31:24>(v2057)
  t468 = extract<23:16>(v2057)
  t469 = extract<15:8>(v2057)
  t470 = extract<63:56>(v2403)
  t471 = extract<55:48>(v2403)
  t472 = extract<47:40>(v2403)
  t473 = extract<39:32>(v2403)
  t474 = extract<31:24>(v2403)
  t475 = extract<23:16>(v2403)
  t476 = extract<15:8>(v2403)
  t477 = extract<63:56>(v2059)
  t478 = extract<55:48>(v2059)
  t479 = extract<47:40>(v2059)
  t480 = extract<39:32>(v2059)
  t481 = extract<31:24>(v2059)
  t482 = extract<23:16>(v2059)
  t483 = extract<15:8>(v2059)
  t484 = extract<63:56>(v2049)
  t485 = extract<55:48>(v2049)
  t486 = extract<47:40>(v2049)
  t487 = extract<39:32>(v2049)
  t488 = extract<31:24>(v2049)
  t489 = extract<23:16>(v2049)
  t490 = extract<15:8>(v2049)
  t491 = extract<63:56>(v2805)
  t492 = extract<55:48>(v2805)
  t493 = extract<47:40>(v2805)
  t494 = extract<39:32>(v2805)
  t495 = extract<31:24>(v2805)
  t496 = extract<23:16>(v2805)
  t497 = extract<15:8>(v2805)
  t498 = extract<63:56>(v2818)
  t499 = extract<55:48>(v2818)
  t500 = extract<47:40>(v2818)
  t501 = extract<39:32>(v2818)
  t502 = extract<31:24>(v2818)
  t503 = extract<23:16>(v2818)
  t504 = extract<15:8>(v2818)
  t505 = extract<63:56>(v2961)
  t506 = extract<55:48>(v2961)
  t507 = extract<47:40>(v2961)
  t508 = extract<39:32>(v2961)
  t509 = extract<31:24>(v2961)
  t510 = extract<23:16>(v2961)
  t511 = extract<15:8>(v2961)
  t512 = extract<63:56>(v2987)
  t513 = extract<55:48>(v2987)
  t514 = extract<47:40>(v2987)
  t515 = extract<39:32>(v2987)
  t516 = extract<31:24>(v2987)
  t517 = extract<23:16>(v2987)
  t518 = extract<15:8>(v2987)
  t519 = extract<63:56>(v3000)
  t520 = extract<55:48>(v3000)
  t521 = extract<47:40>(v3000)
  t522 = extract<39:32>(v3000)
  t523 = extract<31:24>(v3000)
  t524 = extract<23:16>(v3000)
  t525 = extract<15:8>(v3000)
  t526 = extract<63:56>(v3026)
  t527 = extract<55:48>(v3026)
  t528 = extract<47:40>(v3026)
  t529 = extract<39:32>(v3026)
  t530 = extract<31:24>(v3026)
  t531 = extract<23:16>(v3026)
  t532 = extract<15:8>(v3026)
  t533 = extract<31:24>(v2944)
  t534 = extract<23:16>(v2944)
  t535 = extract<15:8>(v2944)
  t536 = extract<31:0>(v2944)
  t537 = extract<63:56>(v2944)
  t538 = extract<55:48>(v2944)
  t539 = extract<47:40>(v2944)
  t540 = extract<39:32>(v2944)
  t541 = (extract<31:0>(v3000) >> 0x1f)
  t542 = extract<63:56>(v3206)
  t543 = extract<55:48>(v3206)
  t544 = extract<47:40>(v3206)
  t545 = extract<39:32>(v3206)
  t546 = extract<31:24>(v3198)
  t547 = extract<23:16>(v3198)
  t548 = extract<15:8>(v3198)
  t549 = extract<63:56>(v3640)
  t550 = extract<55:48>(v3640)
  t551 = extract<47:40>(v3640)
  t552 = extract<39:32>(v3640)
  t553 = extract<31:24>(v3640)
  t554 = extract<23:16>(v3640)
  t555 = extract<15:8>(v3640)
  t556 = extract<31:0>(v4057)
  t557 = extract<31:0>(v4119)
  t558 = extract<31:0>(v4188)
  t559 = extract<31:0>(v4279)
  t560 = extract<31:0>(v4355)
  t561 = (((extract<7:0>(v4057) ^ (((v4440 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4057) ^ extract<7:0>(v4048)) & (extract<7:0>(v4057) ^ 0x77)) ^ extract<7:0>(v4048))))) & (extract<7:0>(v4057) ^ 0x77)) ^ (((v4440 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4057) ^ extract<7:0>(v4048)) & (extract<7:0>(v4057) ^ 0x77)) ^ extract<7:0>(v4048)))))
  t562 = zext<?>(v4492)
  t563 = extract<63:56>(v4500)
  t564 = extract<55:48>(v4500)
  t565 = extract<47:40>(v4500)
  t566 = extract<39:32>(v4500)
  t567 = extract<31:24>(v4493)
  t568 = extract<23:16>(v4493)
  t569 = extract<15:8>(v4493)
  t570 = extract<63:56>(v4802)
  t571 = extract<55:48>(v4802)
  t572 = extract<47:40>(v4802)
  t573 = extract<39:32>(v4802)
  t574 = extract<31:24>(v4802)
  t575 = extract<23:16>(v4802)
  t576 = extract<15:8>(v4802)
  t577 = extract<31:0>(v4861)
  t578 = (v4904 - 0x24)
  t579 = (v4868 + zext<?>(v4913))
  t580 = (~(v4492) | ~(extract<7:0>(v3198)))
  t581 = zext<?>(v5030)
  t582 = (v5031 & 0x1)
  t583 = extract<63:56>(v5035)
  t584 = extract<55:48>(v5035)
  t585 = extract<47:40>(v5035)
  t586 = extract<39:32>(v5035)
  t587 = extract<31:24>(v5034)
  t588 = extract<23:16>(v5034)
  t589 = extract<15:8>(v5034)
  t590 = -(v5156)
  t591 = (v5173 - v5156)
  t592 = ((extract<31:0>(v5213) + v5189) + zext<?>(v5217))
  t593 = extract<31:0>(v5124)
  t594 = extract<31:0>((v5264 + v5264))
  t595 = extract<31:0>(v5339)
  t596 = (((v3905 - extract<7:0>((v5264 + v5264))) & 0x7) - 0x4)
  t597 = extract<31:0>(v5413)
  t598 = extract<31:0>(v5432)
  t599 = (((0x17 - (((~(v5405) & ~(v5409)) == 1) ? 0x1 : 0x0)) & 0x7) - 0x7)
  t600 = (-((((~(v5405) & ~(v5409)) == 1) ? 0x1 : 0x0)) & 0x7)
  t601 = extract<31:0>(v5656)
  t602 = extract<31:0>(v5728)
  t603 = extract<31:0>(v5802)
  t604 = extract<63:56>(v5836)
  t605 = extract<55:48>(v5836)
  t606 = extract<47:40>(v5836)
  t607 = extract<39:32>(v5836)
  t608 = extract<31:24>(v5836)
  t609 = extract<23:16>(v5836)
  t610 = extract<15:8>(v5836)
  t611 = extract<63:56>(v5876)
  t612 = extract<55:48>(v5876)
  t613 = extract<47:40>(v5876)
  t614 = extract<39:32>(v5876)
  t615 = extract<31:24>(v5876)
  t616 = extract<23:16>(v5876)
  t617 = extract<15:8>(v5876)
  t618 = extract<31:0>(v5947)
  t619 = extract<63:56>(v5995)
  t620 = extract<55:48>(v5995)
  t621 = extract<47:40>(v5995)
  t622 = extract<39:32>(v5995)
  t623 = extract<31:24>(v5995)
  t624 = extract<23:16>(v5995)
  t625 = extract<15:8>(v5995)
  t626 = (extract<31:0>(v6015) & extract<31:0>(v5928))
  t627 = extract<63:56>(v6018)
  t628 = extract<55:48>(v6018)
  t629 = extract<47:40>(v6018)
  t630 = extract<39:32>(v6018)
  t631 = extract<31:24>(v6017)
  t632 = extract<23:16>(v6017)
  t633 = extract<15:8>(v6017)
  t634 = extract<63:56>(v6233)
  t635 = extract<55:48>(v6233)
  t636 = extract<47:40>(v6233)
  t637 = extract<39:32>(v6233)
  t638 = extract<31:24>(v6233)
  t639 = extract<23:16>(v6233)
  t640 = extract<15:8>(v6233)
  t641 = (0x1 & extract<7:0>(v3198))
  t642 = zext<?>(v7115)
  t643 = extract<63:56>(v7117)
  t644 = extract<55:48>(v7117)
  t645 = extract<47:40>(v7117)
  t646 = extract<39:32>(v7117)
  t647 = extract<31:24>(v7116)
  t648 = extract<23:16>(v7116)
  t649 = extract<15:8>(v7116)
  t650 = (v4492 & extract<7:0>(v3198))
  t651 = zext<?>(v7159)
  t652 = (v7160 & 0x1)
  t653 = extract<63:56>(v7164)
  t654 = extract<55:48>(v7164)
  t655 = extract<47:40>(v7164)
  t656 = extract<39:32>(v7164)
  t657 = extract<31:24>(v7163)
  t658 = extract<23:16>(v7163)
  t659 = extract<15:8>(v7163)
  t660 = extract<31:0>(v7244)
  t661 = extract<31:0>(v7392)
  t662 = extract<31:0>(v7448)
  t663 = (v7511 - v7518)
  t664 = extract<31:0>(v7554)
  t665 = (v7600 - v7607)
  t666 = extract<31:0>(v7643)
  t667 = (v7699 - v7706)
  t668 = (extract<31:0>(v7718) & extract<31:0>(v7624))
  t669 = extract<31:0>(v7747)
  t670 = extract<63:56>(v7795)
  t671 = extract<55:48>(v7795)
  t672 = extract<47:40>(v7795)
  t673 = extract<39:32>(v7795)
  t674 = extract<31:24>(v7795)
  t675 = extract<23:16>(v7795)
  t676 = extract<15:8>(v7795)
  t677 = extract<63:56>(v7923)
  t678 = extract<55:48>(v7923)
  t679 = extract<47:40>(v7923)
  t680 = extract<39:32>(v7923)
  t681 = extract<31:24>(v7923)
  t682 = extract<23:16>(v7923)
  t683 = extract<15:8>(v7923)
  t684 = extract<63:56>(v7987)
  t685 = extract<55:48>(v7987)
  t686 = extract<47:40>(v7987)
  t687 = extract<39:32>(v7987)
  t688 = extract<31:24>(v7987)
  t689 = extract<23:16>(v7987)
  t690 = extract<15:8>(v7987)
  t691 = extract<63:56>(v8353)
  t692 = extract<55:48>(v8353)
  t693 = extract<47:40>(v8353)
  t694 = extract<39:32>(v8353)
  t695 = extract<63:56>(v8490)
  t696 = extract<55:48>(v8490)
  t697 = extract<47:40>(v8490)
  t698 = extract<39:32>(v8490)
  t699 = extract<31:24>(v8490)
  t700 = extract<23:16>(v8490)
  t701 = extract<15:8>(v8490)
  t702 = extract<63:56>(v8267)
  t703 = extract<55:48>(v8267)
  t704 = extract<47:40>(v8267)
  t705 = extract<39:32>(v8267)
  t706 = extract<31:24>(v8267)
  t707 = extract<23:16>(v8267)
  t708 = extract<15:8>(v8267)
  t709 = extract<63:56>(v8439)
  t710 = extract<55:48>(v8439)
  t711 = extract<47:40>(v8439)
  t712 = extract<39:32>(v8439)
  t713 = extract<31:24>(v8439)
  t714 = extract<23:16>(v8439)
  t715 = extract<15:8>(v8439)
  t716 = (((v8486 == 0) ? 0x1 : 0x0) | 0x1)
  t717 = zext<?>(v8534)
  t718 = extract<63:56>(v8570)
  t719 = extract<55:48>(v8570)
  t720 = extract<47:40>(v8570)
  t721 = extract<39:32>(v8570)
  t722 = extract<31:24>(v8570)
  t723 = extract<23:16>(v8570)
  t724 = extract<15:8>(v8570)
  t725 = extract<63:56>(v8653)
  t726 = extract<55:48>(v8653)
  t727 = extract<47:40>(v8653)
  t728 = extract<39:32>(v8653)
  t729 = extract<31:24>(v8653)
  t730 = extract<23:16>(v8653)
  t731 = extract<15:8>(v8653)
  t732 = extract<63:56>(v8922)
  t733 = extract<55:48>(v8922)
  t734 = extract<47:40>(v8922)
  t735 = extract<39:32>(v8922)
  t736 = extract<31:24>(v8922)
  t737 = extract<23:16>(v8922)
  t738 = extract<15:8>(v8922)
  t739 = extract<63:56>(v9058)
  t740 = extract<55:48>(v9058)
  t741 = extract<47:40>(v9058)
  t742 = extract<39:32>(v9058)
  t743 = extract<31:24>(v9058)
  t744 = extract<23:16>(v9058)
  t745 = extract<15:8>(v9058)
  t746 = (v7115 | 0x88)
  t747 = zext<?>(v9100)
  t748 = (v9101 & 0x1)
  t749 = extract<31:0>(v9158)
  t750 = extract<31:0>(v9209)
  t751 = (extract<31:0>(v9152) ^ extract<31:0>(v9181))
  t752 = (0x24acbb45 * v9237)
  t753 = (extract<31:0>(v9203) ^ extract<31:0>(v9230))
  t754 = (0xaa6a249d * v9250)
  t755 = (v9258 ^ v9245)
  t756 = extract<31:0>(v9278)
  t757 = extract<63:56>(v9424)
  t758 = extract<55:48>(v9424)
  t759 = extract<47:40>(v9424)
  t760 = extract<39:32>(v9424)
  t761 = extract<31:24>(v9424)
  t762 = extract<23:16>(v9424)
  t763 = extract<15:8>(v9424)
  t764 = extract<63:56>(v9654)
  t765 = extract<55:48>(v9654)
  t766 = extract<47:40>(v9654)
  t767 = extract<39:32>(v9654)
  t768 = extract<31:24>(v9654)
  t769 = extract<23:16>(v9654)
  t770 = extract<15:8>(v9654)
  t771 = extract<63:56>(v9948)
  t772 = extract<55:48>(v9948)
  t773 = extract<47:40>(v9948)
  t774 = extract<39:32>(v9948)
  t775 = extract<31:24>(v9948)
  t776 = extract<23:16>(v9948)
  t777 = extract<15:8>(v9948)
  t778 = extract<63:56>(v9956)
  t779 = extract<55:48>(v9956)
  t780 = extract<47:40>(v9956)
  t781 = extract<39:32>(v9956)
  t782 = extract<31:24>(v9956)
  t783 = extract<23:16>(v9956)
  t784 = extract<15:8>(v9956)
  t785 = extract<63:56>(v9988)
  t786 = extract<55:48>(v9988)
  t787 = extract<47:40>(v9988)
  t788 = extract<39:32>(v9988)
  t789 = extract<31:24>(v9988)
  t790 = extract<23:16>(v9988)
  t791 = extract<15:8>(v9988)
  t792 = extract<63:56>(v9986)
  t793 = extract<55:48>(v9986)
  t794 = extract<47:40>(v9986)
  t795 = extract<39:32>(v9986)
  t796 = extract<31:24>(v9986)
  t797 = extract<23:16>(v9986)
  t798 = extract<15:8>(v9986)
  t799 = extract<7:0>(v10134)
  t800 = (0x2 * extract<7:0>(v10134))
  t801 = (0x3 * extract<7:0>(v10134))
  t802 = (0x4 * extract<7:0>(v10134))
  t803 = (0x5 * extract<7:0>(v10134))
  t804 = (0x6 * extract<7:0>(v10134))
  t805 = (0x7 * extract<7:0>(v10134))
  t806 = (0x8 * extract<7:0>(v10134))
  t807 = (0x9 * extract<7:0>(v10134))
  t808 = (0xa * extract<7:0>(v10134))
  t809 = (0xb * extract<7:0>(v10134))
  t810 = (0xc * extract<7:0>(v10134))
  t811 = (0xd * extract<7:0>(v10134))
  t812 = (0xe * extract<7:0>(v10134))
  t813 = (0xf * extract<7:0>(v10134))
  t814 = (0x10 * extract<7:0>(v10134))
  t815 = (0x11 * extract<7:0>(v10134))
  t816 = (0x12 * extract<7:0>(v10134))
  t817 = (0x13 * extract<7:0>(v10134))
  t818 = (0x14 * extract<7:0>(v10134))
  t819 = (0x15 * extract<7:0>(v10134))
  t820 = (0x16 * extract<7:0>(v10134))
  t821 = (0x17 * extract<7:0>(v10134))
  t822 = (0x18 * extract<7:0>(v10134))
  t823 = (0x19 * extract<7:0>(v10134))
  t824 = (0x1a * extract<7:0>(v10134))
  t825 = (0x1b * extract<7:0>(v10134))
  t826 = (0x1c * extract<7:0>(v10134))
  t827 = (0x1d * extract<7:0>(v10134))
  t828 = (0x1e * extract<7:0>(v10134))
  t829 = (0x1f * extract<7:0>(v10134))
  t830 = (0x20 * extract<7:0>(v10134))
  t831 = (0x21 * extract<7:0>(v10134))
  t832 = (0x22 * extract<7:0>(v10134))
  t833 = (0x23 * extract<7:0>(v10134))
  t834 = (0x24 * extract<7:0>(v10134))
  t835 = (0x25 * extract<7:0>(v10134))
  t836 = (0x26 * extract<7:0>(v10134))
  t837 = (0x27 * extract<7:0>(v10134))
  t838 = (0x28 * extract<7:0>(v10134))
  t839 = (0x29 * extract<7:0>(v10134))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141fdd915: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14104ce76: mov rbp, rsp
    rbp = v2770;

    // 0x14104ce80: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14104ce8b: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14104ce97: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14104cea3: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14104ceab: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14104cecd: setb bl
    rbx = t1;

    // 0x14104cee6: mov r11, rsi
    r11 = v2877;

    // 0x14104cef3: mov rdx, rax
    rdx = v2883;

    // 0x14104cf12: imul rsi, r11
    rsi = v2903;

    // 0x14104cf1c: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x14104cf2a: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14104cf39: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x14104cf45: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14104cf54: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x14104cf60: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x14104cf7e: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14104cfa8: mov rdx, rax
    rdx = v2883;

    // 0x14104cfbb: imul rsi, r11
    rsi = v3069;

    // 0x14104cfe0: mov rdx, rax
    rdx = v2883;

    // 0x14104cff3: imul rsi, r11
    rsi = v3131;

    // 0x14104d00b: mov rcx, rdi
    rcx = v2831;

    // 0x14104d022: shr r8d, 0x1f
    r8 = t2;

    // 0x14104d026: mov r14, r8
    r14 = v3199;

    // 0x14104d033: mov r8, rdi
    r8 = v2831;

    // 0x14104d047: imul rsi, r14
    rsi = t3;

    // 0x14104d073: sub rdx, rsi
    rdx = t4;

    // 0x14104d079: add rcx, rsi
    rcx = t5;

    // 0x14104d07c: or bl, r13b
    rbx = t1;

    // 0x14104d08a: mov rdi, rsi
    rdi = v3319;

    // 0x14104d08d: add rcx, rdx
    rcx = v3293;

    // 0x14104d0bc: imul rsi, r14
    rsi = t6;

    // 0x14104d0c3: sub rdx, rsi
    rdx = t7;

    // 0x14104d0c9: add rcx, rsi
    rcx = t8;

    // 0x14104d0d0: mov rbx, rdi
    rbx = v3325;

    // 0x14104d0d7: add rcx, rdx
    rcx = v3405;

    // 0x14104d0f5: mov rcx, r15
    rcx = v3210;

    // 0x14104d129: imul rsi, r14
    rsi = t9;

    // 0x14104d131: add rdi, rsi
    rdi = t10;

    // 0x14104d134: imul rdi, r11
    rdi = v3541;

    // 0x14104d138: mov rdx, rax
    rdx = v2883;

    // 0x14104d13e: sub rdx, rdi
    rdx = t11;

    // 0x14104d14b: add rsi, rdx
    rsi = t12;

    // 0x14104d151: add rcx, rdi
    rcx = t13;

    // 0x14104d158: add rcx, rsi
    rcx = v3589;

    // 0x14104d168: sub rdx, r9
    rdx = t14;

    // 0x14104d175: add rsi, rdx
    rsi = t15;

    // 0x14104d178: imul rsi, r11
    rsi = v3628;

    // 0x14104d17c: add rsi, r9
    rsi = t16;

    // 0x14104d19a: mov rdx, rax
    rdx = v2883;

    // 0x14104d1ad: imul rsi, r11
    rsi = v3682;

    // 0x14104d1e0: mov rdx, rax
    rdx = v2883;

    // 0x14104d1f3: imul rsi, r11
    rsi = v3757;

    // 0x14104d22a: mov rdx, rax
    rdx = v2883;

    // 0x14104d23d: imul rsi, r11
    rsi = v3843;

    // 0x14104d288: imul rsi, r14
    rsi = t17;

    // 0x14104d28c: sub rdx, rsi
    rdx = t18;

    // 0x14104d292: add rcx, rsi
    rcx = t19;

    // 0x14104d299: add rcx, rdx
    rcx = v3957;

    // 0x14104d2d9: lea rax, [r9 + 3]
    rax = t20;

    // 0x14104d2dd: shr rax, 0x3f
    rax = t21;

    // 0x14104d2e1: mov rbx, r9
    rbx = v2944;

    // 0x14104d2e4: shr rbx, 0x3f
    rbx = t22;

    // 0x14104d2e8: mov r14d, ebx
    r14 = t23;

    // 0x14104d2eb: xor r14b, al
    r14 = t24;

    // 0x14104d2ee: mov edx, ebx
    rdx = t25;

    // 0x14104d2f0: xor dl, r10b
    rdx = t26;

    // 0x14104d2f6: and r14b, dl
    r14 = t27;

    // 0x14104d2f9: xor r14b, al
    r14 = t28;

    // 0x14104d306: mov r11, r9
    r11 = v2944;

    // 0x14104d309: xor r11, rax
    r11 = t29;

    // 0x14104d30c: imul r11, rax
    r11 = t30;

    // 0x14104d310: mov rax, r11
    rax = v4113;

    // 0x14104d313: shr rax, 0x3c
    rax = t31;

    // 0x14104d322: mov rsi, r11
    rsi = v4113;

    // 0x14104d327: shr rsi, cl
    rsi = t32;

    // 0x14104d32a: mov ecx, eax
    rcx = t33;

    // 0x14104d32c: shr rsi, cl
    rsi = t34;

    // 0x14104d32f: xor rsi, r11
    rsi = t35;

    // 0x14104d33c: mov r15, r9
    r15 = v2944;

    // 0x14104d33f: xor r15, r11
    r15 = t36;

    // 0x14104d342: imul r15, r11
    r15 = t37;

    // 0x14104d346: mov rax, r15
    rax = v4182;

    // 0x14104d349: shr rax, 0x3c
    rax = t38;

    // 0x14104d354: mov r12, r15
    r12 = v4182;

    // 0x14104d359: shr r12, cl
    r12 = t39;

    // 0x14104d35c: mov ecx, eax
    rcx = t40;

    // 0x14104d35e: shr r12, cl
    r12 = t41;

    // 0x14104d36b: imul rsi, rax
    rsi = t42;

    // 0x14104d36f: xor r12, r15
    r12 = t43;

    // 0x14104d372: imul r12, r11
    r12 = t44;

    // 0x14104d376: xor rsi, r12
    rsi = t45;

    // 0x14104d383: mov rax, r9
    rax = v2944;

    // 0x14104d38d: xor rax, r11
    rax = t46;

    // 0x14104d390: imul rax, r11
    rax = t47;

    // 0x14104d394: mov r15, rax
    r15 = v4273;

    // 0x14104d397: shr r15, 0x3c
    r15 = t48;

    // 0x14104d39b: mov rdx, rax
    rdx = v4273;

    // 0x14104d3a4: shr rdx, cl
    rdx = t49;

    // 0x14104d3a7: mov ecx, r15d
    rcx = t50;

    // 0x14104d3aa: shr rdx, cl
    rdx = t51;

    // 0x14104d3b7: xor r15, rsi
    r15 = t52;

    // 0x14104d3ba: xor rdx, rax
    rdx = t53;

    // 0x14104d3bd: imul rdx, r11
    rdx = t54;

    // 0x14104d3c1: xor rdx, r12
    rdx = t55;

    // 0x14104d3ce: mov rax, r9
    rax = v2944;

    // 0x14104d3d1: xor rax, rsi
    rax = t56;

    // 0x14104d3d4: imul rax, rsi
    rax = t57;

    // 0x14104d3d8: mov r9, rax
    r9 = v4349;

    // 0x14104d3db: shr r9, 0x3c
    r9 = t58;

    // 0x14104d3df: mov r11, rax
    r11 = v4349;

    // 0x14104d3e4: shr r11, cl
    r11 = t59;

    // 0x14104d3e7: mov ecx, r9d
    rcx = t60;

    // 0x14104d3ea: shr r11, cl
    r11 = t61;

    // 0x14104d3f7: xor rcx, rdx
    rcx = t62;

    // 0x14104d3fa: or rcx, r15
    rcx = t63;

    // 0x14104d3fd: xor r11, rax
    r11 = t64;

    // 0x14104d400: imul r11, rsi
    r11 = t65;

    // 0x14104d404: xor r11, r12
    r11 = t66;

    // 0x14104d411: xor rdx, r11
    rdx = t67;

    // 0x14104d421: or rdx, rcx
    rdx = t68;

    // 0x14104d424: setne cl
    rcx = t69;

    // 0x14104d437: not r14b
    r14 = t70;

    // 0x14104d43a: and cl, r14b
    rcx = t71;

    // 0x14104d43d: xor bl, cl
    rbx = t72;

    // 0x14104d43f: and bl, byte ptr [rbp - 0x78]
    rbx = t73;

    // 0x14104d442: xor bl, cl
    rbx = t74;

    // 0x14104d444: movzx ecx, bl
    rcx = t75;

    // 0x14104d447: imul r13, rcx
    r13 = t76;

    // 0x14104d44b: mov r9, rcx
    r9 = v4494;

    // 0x14104d44e: add rdx, r13
    rdx = t77;

    // 0x14104d451: mov r15, qword ptr [rbp - 0x18]
    r15 = v3206;

    // 0x14104d455: imul rdx, r15
    rdx = t78;

    // 0x14104d460: mov rcx, r11
    rcx = v4516;

    // 0x14104d463: mov r8, qword ptr [rbp - 0x90]
    r8 = v2948;

    // 0x14104d470: sub rcx, rdx
    rcx = t79;

    // 0x14104d47d: add rsi, rcx
    rsi = t80;

    // 0x14104d488: add rax, rdx
    rax = t81;

    // 0x14104d48b: add rax, rsi
    rax = v4568;

    // 0x14104d4b0: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4009;

    // 0x14104d4e5: imul rcx, r9
    rcx = t82;

    // 0x14104d4e9: mov rbx, r9
    rbx = v4500;

    // 0x14104d4f3: add rsi, rcx
    rsi = t83;

    // 0x14104d4f6: mov rax, r8
    rax = v4520;

    // 0x14104d50c: imul rsi, r15
    rsi = t84;

    // 0x14104d510: add rcx, rsi
    rcx = t85;

    // 0x14104d52d: mov r12, qword ptr [rbp - 0x50]
    r12 = v2879;

    // 0x14104d531: imul rcx, r12
    rcx = v4723;

    // 0x14104d535: mov rax, r14
    rax = v4742;

    // 0x14104d53b: mov r10, qword ptr [rbp - 0x48]
    r10 = v3218;

    // 0x14104d542: sub rax, rcx
    rax = t86;

    // 0x14104d545: add rcx, r11
    rcx = t87;

    // 0x14104d548: mov rdi, r11
    rdi = v4516;

    // 0x14104d55e: imul r8, qword ptr [rbp - 0x88]
    r8 = t88;

    // 0x14104d570: mov rax, r8
    rax = v4802;

    // 0x14104d573: and rax, r13
    rax = t89;

    // 0x14104d576: lea rcx, [rsi + r8]
    rcx = v4802;

    // 0x14104d57a: and rcx, r13
    rcx = t90;

    // 0x14104d57d: mov rdx, rsi
    rdx = v4798;

    // 0x14104d580: mov r11, rsi
    r11 = v4798;

    // 0x14104d58e: mov r9, r8
    r9 = v4802;

    // 0x14104d595: shr r9, 0x21
    r9 = t91;

    // 0x14104d599: add edx, r9d
    rdx = t92;

    // 0x14104d5a5: lea rax, [r11 + r8]
    rax = v4802;

    // 0x14104d5a9: add rax, 0x24
    rax = t93;

    // 0x14104d5ad: and rax, r13
    rax = t94;

    // 0x14104d5b4: adc esi, edx
    rsi = t95;

    // 0x14104d5b6: shl rsi, 0x21
    rsi = t96;

    // 0x14104d5ba: sub rax, rdi
    rax = t97;

    // 0x14104d5bd: add rax, rsi
    rax = t98;

    // 0x14104d5ca: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2833;

    // 0x14104d5d1: mov rcx, r10
    rcx = v4766;

    // 0x14104d5f2: mov edx, r15d
    rdx = t2;

    // 0x14104d5f5: not dl
    rdx = t99;

    // 0x14104d5f7: mov esi, ebx
    rsi = t75;

    // 0x14104d5f9: not sil
    rsi = t100;

    // 0x14104d5fc: or sil, dl
    rsi = t101;

    // 0x14104d5ff: mov rdx, r8
    rdx = v4964;

    // 0x14104d602: mov r11, qword ptr [rbp - 0x30]
    r11 = v2987;

    // 0x14104d606: sub rdx, r11
    rdx = t102;

    // 0x14104d609: movzx esi, sil
    rsi = t103;

    // 0x14104d60d: and esi, 1
    rsi = t104;

    // 0x14104d614: imul rcx, rsi
    rcx = t105;

    // 0x14104d618: add rcx, rdx
    rcx = t106;

    // 0x14104d628: mov rsi, r10
    rsi = v4766;

    // 0x14104d62b: sub rsi, r11
    rsi = t107;

    // 0x14104d62e: add rsi, rdx
    rsi = t108;

    // 0x14104d631: imul rcx, r12
    rcx = v5057;

    // 0x14104d635: lea rdx, [rcx + r11]
    rdx = t109;

    // 0x14104d639: sub rsi, rcx
    rsi = t110;

    // 0x14104d646: add rcx, rsi
    rcx = t111;

    // 0x14104d649: mov r8, qword ptr [rbp - 0x20]
    r8 = v3267;

    // 0x14104d658: mov bl, byte ptr [rax + rdi]
    rbx = t112;

    // 0x14104d667: mov rax, rsi
    rax = v5130;

    // 0x14104d66d: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4802;

    // 0x14104d671: lea rcx, [rsi + rdx]
    rcx = v5152;

    // 0x14104d675: and rcx, r13
    rcx = t113;

    // 0x14104d678: lea r11, [rsi + rdx]
    r11 = v5152;

    // 0x14104d67c: add r11, 0x24
    r11 = t114;

    // 0x14104d680: and r11, r13
    r11 = t115;

    // 0x14104d683: mov rdx, rsi
    rdx = v5130;

    // 0x14104d68a: add edx, r9d
    rdx = t116;

    // 0x14104d692: seta sil
    rsi = t117;

    // 0x14104d699: adc esi, edx
    rsi = t118;

    // 0x14104d69b: shl rsi, 0x21
    rsi = t119;

    // 0x14104d69f: sub r11, rdi
    r11 = t120;

    // 0x14104d6a2: add r11, rsi
    r11 = t121;

    // 0x14104d6b7: mov esi, ebx
    rsi = t122;

    // 0x14104d6b9: and sil, al
    rsi = t123;

    // 0x14104d6bc: lea r10d, [rbx + rax]
    r10 = t124;

    // 0x14104d6c0: mov r12, rax
    r12 = v5257;

    // 0x14104d6c3: mov r15d, r10d
    r15 = t124;

    // 0x14104d6c6: lea eax, [rsi + rsi]
    rax = t125;

    // 0x14104d6c9: sub r10b, al
    r10 = t126;

    // 0x14104d6cc: mov eax, ebx
    rax = t127;

    // 0x14104d6ce: shr al, 2
    rax = t128;

    // 0x14104d6df: mov eax, ebx
    rax = t129;

    // 0x14104d6e1: and al, 7
    rax = t130;

    // 0x14104d6e3: and r15b, 7
    r15 = t131;

    // 0x14104d6e7: mov edi, ebx
    rdi = t132;

    // 0x14104d6e9: shr dil, 3
    rdi = t133;

    // 0x14104d6ed: mov ecx, edi
    rcx = t134;

    // 0x14104d6ef: and cl, 7
    rcx = t135;

    // 0x14104d6f5: mov r8, r12
    r8 = v5274;

    // 0x14104d6ff: add dil, dl
    rdi = t133;

    // 0x14104d709: and r10b, 7
    r10 = t136;

    // 0x14104d710: seta r15b
    r15 = t137;

    // 0x14104d714: add dil, r12b
    rdi = t133;

    // 0x14104d717: mov eax, edi
    rax = t138;

    // 0x14104d719: sub dil, r9b
    rdi = t133;

    // 0x14104d71c: sub dil, r15b
    rdi = t139;

    // 0x14104d71f: mov r13d, edi
    r13 = t140;

    // 0x14104d722: shl dil, 3
    rdi = t141;

    // 0x14104d726: or dil, r10b
    rdi = t142;

    // 0x14104d729: and al, 7
    rax = t143;

    // 0x14104d72b: and r13b, 7
    r13 = t144;

    // 0x14104d72f: shr bl, 6
    rbx = t145;

    // 0x14104d739: shr sil, 5
    rsi = t123;

    // 0x14104d73f: seta cl
    rcx = t146;

    // 0x14104d753: seta al
    rax = t147;

    // 0x14104d756: add r9b, r15b
    r9 = t148;

    // 0x14104d759: neg r9b
    r9 = t149;

    // 0x14104d760: sete cl
    rcx = t150;

    // 0x14104d763: and cl, r15b
    rcx = t151;

    // 0x14104d766: or cl, al
    rcx = t152;

    // 0x14104d768: add cl, sil
    rcx = t152;

    // 0x14104d771: sub r10b, cl
    r10 = t153;

    // 0x14104d774: shl r10b, 6
    r10 = t154;

    // 0x14104d778: and dil, 0x3f
    rdi = t155;

    // 0x14104d77c: or dil, r10b
    rdi = t156;

    // 0x14104d789: mov rax, qword ptr [rbp - 0x40]
    rax = v4802;

    // 0x14104d78d: mov rdx, rax
    rdx = v5639;

    // 0x14104d790: xor rdx, r10
    rdx = t157;

    // 0x14104d793: imul rdx, r10
    rdx = t158;

    // 0x14104d797: mov rsi, rdx
    rsi = v5650;

    // 0x14104d79a: shr rsi, 0x3c
    rsi = t159;

    // 0x14104d79e: mov r13, qword ptr [rbp - 0x28]
    r13 = v2833;

    // 0x14104d7ab: mov r9, rdx
    r9 = v5650;

    // 0x14104d7b0: shr r9, cl
    r9 = t160;

    // 0x14104d7b3: mov ecx, esi
    rcx = t161;

    // 0x14104d7b5: shr r9, cl
    r9 = t162;

    // 0x14104d7cd: mov r8, rax
    r8 = v5639;

    // 0x14104d7d0: mov r11, rax
    r11 = v5639;

    // 0x14104d7d3: xor r8, rdi
    r8 = t163;

    // 0x14104d7d6: imul r8, rdi
    r8 = t164;

    // 0x14104d7da: mov rsi, r8
    rsi = v5722;

    // 0x14104d7dd: shr rsi, 0x3c
    rsi = t165;

    // 0x14104d7e1: mov rax, r8
    rax = v5722;

    // 0x14104d7e6: shr rax, cl
    rax = t166;

    // 0x14104d7e9: mov ecx, esi
    rcx = t167;

    // 0x14104d7eb: shr rax, cl
    rax = t168;

    // 0x14104d7ee: xor r9, rdx
    r9 = t169;

    // 0x14104d7f1: imul r9, r10
    r9 = t170;

    // 0x14104d7f5: xor rax, r8
    rax = t171;

    // 0x14104d7f8: imul rax, rdi
    rax = t172;

    // 0x14104d7fc: xor r9, rax
    r9 = t173;

    // 0x14104d809: mov rdi, r11
    rdi = v5713;

    // 0x14104d80c: xor rdi, rdx
    rdi = t174;

    // 0x14104d80f: imul rdi, rdx
    rdi = t175;

    // 0x14104d813: mov rsi, rdi
    rsi = v5796;

    // 0x14104d816: shr rsi, 0x3c
    rsi = t176;

    // 0x14104d81a: mov r8, rdi
    r8 = v5796;

    // 0x14104d822: shr r8, cl
    r8 = t177;

    // 0x14104d825: mov ecx, esi
    rcx = t178;

    // 0x14104d827: shr r8, cl
    r8 = t179;

    // 0x14104d834: xor rcx, r9
    rcx = t180;

    // 0x14104d837: mov rsi, rcx
    rsi = v5836;

    // 0x14104d841: xor r8, rdi
    r8 = t181;

    // 0x14104d844: imul r8, rdx
    r8 = t182;

    // 0x14104d848: xor r8, rax
    r8 = t183;

    // 0x14104d855: xor rcx, r8
    rcx = t184;

    // 0x14104d869: mov r10, qword ptr [rbp - 0x68]
    r10 = v4966;

    // 0x14104d872: or rcx, rsi
    rcx = t185;

    // 0x14104d875: sete dl
    rdx = t186;

    // 0x14104d882: mov r8, r11
    r8 = v5713;

    // 0x14104d885: xor r8, rdi
    r8 = t187;

    // 0x14104d888: imul r8, rdi
    r8 = t188;

    // 0x14104d88c: mov rsi, r8
    rsi = v5941;

    // 0x14104d88f: shr rsi, 0x3c
    rsi = t189;

    // 0x14104d893: mov r9, r8
    r9 = v5941;

    // 0x14104d898: shr r9, cl
    r9 = t190;

    // 0x14104d89b: mov ecx, esi
    rcx = t191;

    // 0x14104d89d: shr r9, cl
    r9 = t192;

    // 0x14104d8a0: xor r9, r8
    r9 = t193;

    // 0x14104d8a3: imul r9, rdi
    r9 = t194;

    // 0x14104d8a7: xor r9, rax
    r9 = t195;

    // 0x14104d8b4: xor rcx, r9
    rcx = t196;

    // 0x14104d8c3: sete cl
    rcx = t197;

    // 0x14104d8c6: and ecx, edx
    rcx = t198;

    // 0x14104d8c8: imul r14, rcx
    r14 = t199;

    // 0x14104d8cc: mov r11, rcx
    r11 = v6018;

    // 0x14104d8d3: add r14, r15
    r14 = t200;

    // 0x14104d8e0: mov r15, r13
    r15 = v5663;

    // 0x14104d8f3: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3267;

    // 0x14104d90c: mov rbx, r10
    rbx = v5904;

    // 0x14104d91f: imul rcx, qword ptr [rbp - 0x10]
    rcx = t201;

    // 0x14104d931: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3210;

    // 0x14104d962: add rcx, rdx
    rcx = t202;

    // 0x14104d965: imul r8, r11
    r8 = t203;

    // 0x14104d969: add r8, rdx
    r8 = t204;

    // 0x14104d96c: mov r13, qword ptr [rbp - 0x50]
    r13 = v2879;

    // 0x14104d970: imul rcx, r13
    rcx = v6177;

    // 0x14104d974: sub r8, rcx
    r8 = t205;

    // 0x14104d97b: add r10, rcx
    r10 = t206;

    // 0x14104d982: mov r11, rdi
    r11 = v6071;

    // 0x14104d985: add r10, r8
    r10 = v6219;

    // 0x14104d9a9: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2948;

    // 0x14104d9b0: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5130;

    // 0x14104d9b4: sub rcx, rdi
    rcx = v6271;

    // 0x14104d9ca: imul rdx, r13
    rdx = v6283;

    // 0x14104d9e2: add r8, rdi
    r8 = v6273;

    // 0x14104d9e5: add r8, rdx
    r8 = v6308;

    // 0x14104d9f9: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2974;

    // 0x14104da00: mov r8, r9
    r8 = v6363;

    // 0x14104da03: xor r8, rdx
    r8 = v6361;

    // 0x14104da0a: mov rsi, r8
    rsi = v6374;

    // 0x14104da1a: mov r10, r8
    r10 = v6374;

    // 0x14104da34: mov r11, r9
    r11 = v6363;

    // 0x14104da37: mov rdi, r9
    rdi = v6363;

    // 0x14104da3a: xor r11, r8
    r11 = v6431;

    // 0x14104da41: mov rsi, r11
    rsi = v6444;

    // 0x14104da48: mov r9, r11
    r9 = v6444;

    // 0x14104da6d: mov r14, rdi
    r14 = v6435;

    // 0x14104da70: xor r14, r11
    r14 = v6499;

    // 0x14104da77: mov rsi, r14
    rsi = v6510;

    // 0x14104da7e: mov rdx, r14
    rdx = v6510;

    // 0x14104daac: mov r11, rdi
    r11 = v6435;

    // 0x14104daaf: xor r11, r10
    r11 = v6571;

    // 0x14104dab6: mov rsi, r11
    rsi = v6582;

    // 0x14104dabd: mov r14, r11
    r14 = v6582;

    // 0x14104db00: mov r11, rdi
    r11 = v6435;

    // 0x14104db03: xor r11, r10
    r11 = v6667;

    // 0x14104db0a: mov rsi, r11
    rsi = v6678;

    // 0x14104db11: mov r14, r11
    r14 = v6678;

    // 0x14104db47: mov rdi, r15
    rdi = v6052;

    // 0x14104db4f: mov r14, rcx
    r14 = v6769;

    // 0x14104db60: sub r15, r8
    r15 = v6789;

    // 0x14104db6d: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4798;

    // 0x14104db74: mov r10, r11
    r10 = v6801;

    // 0x14104db77: xor r10, rdx
    r10 = v6799;

    // 0x14104db7e: mov rsi, r10
    rsi = v6812;

    // 0x14104db85: mov r9, r10
    r9 = v6812;

    // 0x14104db95: imul r15, r14
    r15 = v6791;

    // 0x14104db99: add r15, r8
    r15 = v6847;

    // 0x14104dbad: mov r8, r11
    r8 = v6801;

    // 0x14104dbb0: xor r8, rdx
    r8 = v6870;

    // 0x14104dbb7: mov rsi, r8
    rsi = v6881;

    // 0x14104dbbe: mov r10, r8
    r10 = v6881;

    // 0x14104dbc8: shr r10, cl
    r10 = v6898;

    // 0x14104dbec: mov r10, r11
    r10 = v6801;

    // 0x14104dbef: mov r14, r11
    r14 = v6801;

    // 0x14104dbf2: xor r10, rdx
    r10 = v6941;

    // 0x14104dbf9: mov rsi, r10
    rsi = v6954;

    // 0x14104dc00: mov r11, r10
    r11 = v6954;

    // 0x14104dc31: mov r10, r14
    r10 = v6945;

    // 0x14104dc34: xor r10, r8
    r10 = v7021;

    // 0x14104dc3b: mov rsi, r10
    rsi = v7032;

    // 0x14104dc42: mov r11, r10
    r11 = v7032;

    // 0x14104dc66: mov r9, r13
    r9 = v6197;

    // 0x14104dc6c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3206;

    // 0x14104dc70: and bl, sil
    rbx = t207;

    // 0x14104dc80: movzx r10d, bl
    r10 = t208;

    // 0x14104dc88: imul r14, r10
    r14 = t209;

    // 0x14104dc92: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4500;

    // 0x14104dc99: and dl, sil
    rdx = t210;

    // 0x14104dc9c: or dl, cl
    rdx = t210;

    // 0x14104dc9e: movzx edx, dl
    rdx = t211;

    // 0x14104dca1: and edx, r9d
    rdx = t212;

    // 0x14104dca8: lea rcx, [r15 + r14]
    rcx = t213;

    // 0x14104dcba: sub r13, rcx
    r13 = t214;

    // 0x14104dcbd: imul r13, rdx
    r13 = t215;

    // 0x14104dcc1: add rcx, r13
    rcx = t216;

    // 0x14104dcce: sub rsi, rcx
    rsi = t217;

    // 0x14104dcdb: mov r10, qword ptr [rbp - 0x40]
    r10 = v4802;

    // 0x14104dcdf: xor r10, r9
    r10 = t218;

    // 0x14104dce2: imul r10, r9
    r10 = t219;

    // 0x14104dce6: mov rdx, r10
    rdx = v7238;

    // 0x14104dce9: shr rdx, 0x3c
    rdx = t220;

    // 0x14104dced: mov r11, r10
    r11 = v7238;

    // 0x14104dcf7: shr r11, cl
    r11 = t221;

    // 0x14104dcfa: mov ecx, edx
    rcx = t222;

    // 0x14104dcfc: shr r11, cl
    r11 = t223;

    // 0x14104dcff: xor r11, r10
    r11 = t224;

    // 0x14104dd02: imul r11, r9
    r11 = t225;

    // 0x14104dd06: xor r11, rax
    r11 = t226;

    // 0x14104dd0b: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3267;

    // 0x14104dd24: sub r11, r15
    r11 = t227;

    // 0x14104dd27: sub r11, r14
    r11 = t228;

    // 0x14104dd2a: sub r11, r13
    r11 = t229;

    // 0x14104dd2d: sub r11, rsi
    r11 = v7347;

    // 0x14104dd3a: add r9, r11
    r9 = t230;

    // 0x14104dd47: mov r15, qword ptr [rbp - 0x70]
    r15 = v2961;

    // 0x14104dd4b: mov r11, r15
    r11 = v7375;

    // 0x14104dd4e: xor r11, r10
    r11 = t231;

    // 0x14104dd51: imul r11, r10
    r11 = t232;

    // 0x14104dd55: mov rdx, r11
    rdx = v7386;

    // 0x14104dd58: shr rdx, 0x3c
    rdx = t233;

    // 0x14104dd5c: mov rax, r11
    rax = v7386;

    // 0x14104dd62: shr rax, cl
    rax = t234;

    // 0x14104dd65: mov ecx, edx
    rcx = t235;

    // 0x14104dd67: shr rax, cl
    rax = t236;

    // 0x14104dd6a: xor rax, r11
    rax = t237;

    // 0x14104dd6d: imul rax, r10
    rax = t238;

    // 0x14104dd7b: mov rbx, r15
    rbx = v7375;

    // 0x14104dd7e: xor rbx, r11
    rbx = t239;

    // 0x14104dd81: imul rbx, r11
    rbx = t240;

    // 0x14104dd85: mov rdx, rbx
    rdx = v7442;

    // 0x14104dd88: shr rdx, 0x3c
    rdx = t241;

    // 0x14104dd8c: mov r10, rbx
    r10 = v7442;

    // 0x14104dd92: shr r10, cl
    r10 = t242;

    // 0x14104dd95: mov ecx, edx
    rcx = t243;

    // 0x14104dd97: shr r10, cl
    r10 = t244;

    // 0x14104dd9a: xor r10, rbx
    r10 = t245;

    // 0x14104dd9d: imul r10, r11
    r10 = t246;

    // 0x14104dda1: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6018;

    // 0x14104ddaf: xor rax, r10
    rax = t247;

    // 0x14104ddc2: sete r12b
    r12 = t248;

    // 0x14104ddd0: mov r11, r15
    r11 = v7375;

    // 0x14104ddd3: xor r11, rax
    r11 = t249;

    // 0x14104ddd6: imul r11, rax
    r11 = t250;

    // 0x14104ddda: mov rdx, r11
    rdx = v7548;

    // 0x14104dddd: shr rdx, 0x3c
    rdx = t251;

    // 0x14104dde1: mov rbx, r11
    rbx = v7548;

    // 0x14104dde7: shr rbx, cl
    rbx = t252;

    // 0x14104ddea: mov ecx, edx
    rcx = t253;

    // 0x14104ddec: shr rbx, cl
    rbx = t254;

    // 0x14104ddf2: xor rbx, r11
    rbx = t255;

    // 0x14104ddf5: imul rbx, rax
    rbx = t256;

    // 0x14104ddf9: xor rbx, r10
    rbx = t257;

    // 0x14104de0b: sete al
    rax = t258;

    // 0x14104de18: mov rdx, r15
    rdx = v7375;

    // 0x14104de1b: xor rdx, rdi
    rdx = t259;

    // 0x14104de1e: imul rdx, rdi
    rdx = t260;

    // 0x14104de22: mov r11, rdx
    r11 = v7637;

    // 0x14104de25: shr r11, 0x3c
    r11 = t261;

    // 0x14104de29: mov rbx, rdx
    rbx = v7637;

    // 0x14104de2f: shr rbx, cl
    rbx = t262;

    // 0x14104de32: mov ecx, r11d
    rcx = t263;

    // 0x14104de35: shr rbx, cl
    rbx = t264;

    // 0x14104de42: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6233;

    // 0x14104de49: mov r11, qword ptr [rbp - 0x100]
    r11 = v6342;

    // 0x14104de54: xor rbx, rdx
    rbx = t265;

    // 0x14104de57: imul rbx, rdi
    rbx = t266;

    // 0x14104de5b: xor rbx, r10
    rbx = t267;

    // 0x14104de70: sete cl
    rcx = t268;

    // 0x14104de73: and ecx, eax
    rcx = t269;

    // 0x14104de75: mov r11, rcx
    r11 = v7721;

    // 0x14104de82: mov rsi, r15
    rsi = v7375;

    // 0x14104de85: xor rsi, rax
    rsi = t270;

    // 0x14104de88: imul rsi, rax
    rsi = t271;

    // 0x14104de8c: mov rdx, rsi
    rdx = v7741;

    // 0x14104de8f: shr rdx, 0x3c
    rdx = t272;

    // 0x14104de93: mov rdi, rsi
    rdi = v7741;

    // 0x14104de99: shr rdi, cl
    rdi = t273;

    // 0x14104de9c: mov ecx, edx
    rcx = t274;

    // 0x14104de9e: shr rdi, cl
    rdi = t275;

    // 0x14104dea1: mov r15, r11
    r15 = v7728;

    // 0x14104dea7: xor rdi, rsi
    rdi = t276;

    // 0x14104deaa: imul rdi, rax
    rdi = t277;

    // 0x14104deae: xor rdi, r10
    rdi = t278;

    // 0x14104deb8: mov rax, rdi
    rax = v7795;

    // 0x14104debb: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6851;

    // 0x14104debf: sub rax, rdx
    rax = t279;

    // 0x14104dec2: sub rax, r14
    rax = t280;

    // 0x14104dec5: sub rax, r13
    rax = t281;

    // 0x14104dec8: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v7316;

    // 0x14104decf: sub rax, rsi
    rax = v7833;

    // 0x14104ded2: sub rax, r9
    rax = v7843;

    // 0x14104dedf: add rcx, rax
    rcx = t282;

    // 0x14104dee9: add rdx, r14
    rdx = t283;

    // 0x14104deec: add rdx, r13
    rdx = t284;

    // 0x14104deef: add rdx, rsi
    rdx = v7885;

    // 0x14104def2: add rdx, r9
    rdx = v7893;

    // 0x14104df03: add rdx, rax
    rdx = t285;

    // 0x14104df06: add rdx, rcx
    rdx = v7915;

    // 0x14104df17: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2833;

    // 0x14104df1e: mov rax, qword ptr [rbp - 0x80]
    rax = v3170;

    // 0x14104df25: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2805;

    // 0x14104df2c: lea r14, [rax + rsi]
    r14 = t286;

    // 0x14104df3a: lea r9, [r14 + rdx]
    r9 = t287;

    // 0x14104df41: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6743;

    // 0x14104df49: mov rax, qword ptr [rbp - 0x68]
    rax = v6769;

    // 0x14104df4d: or rax, qword ptr [rbp - 0x60]
    rax = t288;

    // 0x14104df5b: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4586;

    // 0x14104df65: add rdi, rdx
    rdi = v7971;

    // 0x14104df68: sub rdi, r9
    rdi = v8029;

    // 0x14104df6b: imul rdi, rax
    rdi = t289;

    // 0x14104df79: imul rax, rsi
    rax = t290;

    // 0x14104df7d: add rax, rdx
    rax = t291;

    // 0x14104df80: sub rax, r9
    rax = v8055;

    // 0x14104df83: sub rax, rdi
    rax = t292;

    // 0x14104df86: imul rax, qword ptr [rbp - 0x18]
    rax = t293;

    // 0x14104df8b: lea rcx, [r9 + rdi]
    rcx = v8045;

    // 0x14104df8f: sub r14, rcx
    r14 = t294;

    // 0x14104df92: sub r14, rax
    r14 = t295;

    // 0x14104df9f: add r10, r14
    r10 = t296;

    // 0x14104dfac: imul r14, rsi
    r14 = t297;

    // 0x14104dfb0: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3000;

    // 0x14104dfb7: lea r12, [rdx + rsi]
    r12 = t298;

    // 0x14104dfbb: sub r12, r9
    r12 = v8119;

    // 0x14104dfbe: add r14, rdx
    r14 = t299;

    // 0x14104dfc1: sub r14, r9
    r14 = v8129;

    // 0x14104dfc4: sub r12, rdi
    r12 = t300;

    // 0x14104dfc7: sub r14, rdi
    r14 = t301;

    // 0x14104dfdb: sub r12, rax
    r12 = t302;

    // 0x14104dfde: sub r14, rax
    r14 = t303;

    // 0x14104dfe1: add rcx, r9
    rcx = t304;

    // 0x14104dfe4: add rcx, rax
    rcx = t305;

    // 0x14104dfe7: mov r13, qword ptr [rbp - 0x50]
    r13 = v7303;

    // 0x14104dfef: sub r12, r10
    r12 = v8179;

    // 0x14104dff2: sub r14, r10
    r14 = v8187;

    // 0x14104dff5: add rcx, r10
    rcx = v8203;

    // 0x14104dff8: mov r11, qword ptr [rbp - 0x30]
    r11 = v7489;

    // 0x14104e000: sub r14, r12
    r14 = v8225;

    // 0x14104e003: add rcx, r12
    rcx = v8233;

    // 0x14104e00a: add rcx, r14
    rcx = v8255;

    // 0x14104e00d: mov rdi, qword ptr [rbp - 0x130]
    rdi = v2818;

    // 0x14104e014: sub rdi, rsi
    rdi = t306;

    // 0x14104e01b: mov r8, qword ptr [rbp - 0x58]
    r8 = v5130;

    // 0x14104e01f: sub r8, rsi
    r8 = t307;

    // 0x14104e022: lea rax, [rbx + rsi]
    rax = v8117;

    // 0x14104e026: sub r8, rbx
    r8 = v8291;

    // 0x14104e029: sub rdi, rbx
    rdi = v8277;

    // 0x14104e02c: mov rsi, r8
    rsi = v8301;

    // 0x14104e02f: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7987;

    // 0x14104e033: imul rsi, rbx
    rsi = t308;

    // 0x14104e037: add rax, rsi
    rax = t309;

    // 0x14104e03a: sub rdi, rsi
    rdi = t310;

    // 0x14104e03d: sub r8, rsi
    r8 = t311;

    // 0x14104e040: mov r10, qword ptr [rbp - 0x18]
    r10 = v7164;

    // 0x14104e044: mov rsi, r10
    rsi = v8349;

    // 0x14104e047: or rsi, r13
    rsi = v8351;

    // 0x14104e051: mov r12, r13
    r12 = v8211;

    // 0x14104e054: imul rsi, rdi
    rsi = t312;

    // 0x14104e058: add rax, rsi
    rax = t313;

    // 0x14104e05b: sub r8, rsi
    r8 = t314;

    // 0x14104e05e: sub rdi, rsi
    rdi = t315;

    // 0x14104e061: mov r14, r11
    r14 = v8241;

    // 0x14104e068: add rax, r8
    rax = v8377;

    // 0x14104e06b: mov rsi, rdi
    rsi = v8393;

    // 0x14104e06e: sub rsi, r8
    rsi = v8415;

    // 0x14104e071: mov r11, r15
    r11 = v7777;

    // 0x14104e078: add rsi, rax
    rsi = v8407;

    // 0x14104e07b: mov r8, rsi
    r8 = v8431;

    // 0x14104e088: mov r13, qword ptr [rbp - 0x28]
    r13 = v2833;

    // 0x14104e08f: mov rdi, qword ptr [rbp - 0x138]
    rdi = v2911;

    // 0x14104e0a6: mov rdi, qword ptr [rbp - 0x108]
    rdi = v5995;

    // 0x14104e0ad: or rdi, qword ptr [rbp - 0x110]
    rdi = t316;

    // 0x14104e0b4: or rdi, qword ptr [rbp - 0x118]
    rdi = t317;

    // 0x14104e0bb: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2673;

    // 0x14104e0c2: mov r15, qword ptr [rbp - 0x38]
    r15 = v7923;

    // 0x14104e0d1: setne cl
    rcx = t318;

    // 0x14104e0d4: or cl, byte ptr [rbp - 2]
    rcx = t319;

    // 0x14104e0d7: movzx ecx, cl
    rcx = t320;

    // 0x14104e0e1: or rcx, r11
    rcx = v8536;

    // 0x14104e0e4: imul rcx, rsi
    rcx = t321;

    // 0x14104e0f5: add rsi, rcx
    rsi = t322;

    // 0x14104e0fc: add rdx, qword ptr [rbp - 0x120]
    rdx = t323;

    // 0x14104e103: mov rcx, r11
    rcx = v8425;

    // 0x14104e106: or rcx, r14
    rcx = v8401;

    // 0x14104e10d: or rcx, r12
    rcx = v8371;

    // 0x14104e110: mov rdi, rbx
    rdi = v8319;

    // 0x14104e113: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6743;

    // 0x14104e117: or rdi, rsi
    rdi = v8624;

    // 0x14104e11a: or rdi, rcx
    rdi = v8628;

    // 0x14104e11d: or rdi, r10
    rdi = t324;

    // 0x14104e120: imul rdi, rdx
    rdi = t325;

    // 0x14104e124: add rdi, r9
    rdi = t326;

    // 0x14104e134: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3170;

    // 0x14104e145: mov r14, qword ptr [rbp - 0x70]
    r14 = v2961;

    // 0x14104e149: add r14, r8
    r14 = t327;

    // 0x14104e14c: add r14, rdx
    r14 = t328;

    // 0x14104e14f: mov r15, rdx
    r15 = v8672;

    // 0x14104e152: mov rdx, rsi
    rdx = v8626;

    // 0x14104e159: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4586;

    // 0x14104e160: mov rsi, r11
    rsi = v8708;

    // 0x14104e177: mov r13, r11
    r13 = v8708;

    // 0x14104e184: and r10, r11
    r10 = v8734;

    // 0x14104e194: mov rsi, r13
    rsi = v8732;

    // 0x14104e1a0: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2673;

    // 0x14104e1ae: add rsi, r15
    rsi = v8700;

    // 0x14104e1b1: sub rsi, rdx
    rsi = v8814;

    // 0x14104e1c5: add rsi, r12
    rsi = v8832;

    // 0x14104e1c8: imul rsi, rbx
    rsi = t329;

    // 0x14104e1cc: sub r14, rdx
    r14 = v8692;

    // 0x14104e1cf: sub r14, rsi
    r14 = t330;

    // 0x14104e1d2: mov r8, qword ptr [rbp - 0x18]
    r8 = v7164;

    // 0x14104e1d6: or rcx, r8
    rcx = v8875;

    // 0x14104e1d9: imul rcx, r14
    rcx = t331;

    // 0x14104e1e1: add rax, rdx
    rax = v8888;

    // 0x14104e1e4: add rax, rsi
    rax = t332;

    // 0x14104e1f1: add rdx, rax
    rdx = t333;

    // 0x14104e1f4: add rdx, rcx
    rdx = t334;

    // 0x14104e217: add rax, r15
    rax = v8947;

    // 0x14104e21a: imul rax, qword ptr [rbp - 0x68]
    rax = v8949;

    // 0x14104e21f: mov rdx, rax
    rdx = v8957;

    // 0x14104e230: mov rax, qword ptr [rbp - 0x28]
    rax = v2833;

    // 0x14104e237: mov rdi, rcx
    rdi = v8978;

    // 0x14104e273: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7117;

    // 0x14104e277: imul rsi, rdx
    rsi = t335;

    // 0x14104e27f: or dl, al
    rdx = t336;

    // 0x14104e28e: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2974;

    // 0x14104e295: add rdi, rax
    rdi = v9082;

    // 0x14104e298: movzx esi, dl
    rsi = t337;

    // 0x14104e29b: and esi, 1
    rsi = t338;

    // 0x14104e29e: or rsi, r8
    rsi = t339;

    // 0x14104e2a4: mov r8, qword ptr [rbp - 0x78]
    r8 = v5274;

    // 0x14104e2ab: imul rsi, rdi
    rsi = t340;

    // 0x14104e2b9: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4802;

    // 0x14104e2bd: mov r9, rbx
    r9 = v9141;

    // 0x14104e2c0: xor r9, r14
    r9 = t341;

    // 0x14104e2c3: imul r9, r14
    r9 = t342;

    // 0x14104e2c7: mov rdx, r9
    rdx = v9152;

    // 0x14104e2ca: shr rdx, 0x3c
    rdx = t343;

    // 0x14104e2ce: mov r10, r9
    r10 = v9152;

    // 0x14104e2d8: shr r10, cl
    r10 = t344;

    // 0x14104e2db: mov ecx, edx
    rcx = t345;

    // 0x14104e2dd: shr r10, cl
    r10 = t346;

    // 0x14104e2f8: xor rbx, rdx
    rbx = t347;

    // 0x14104e2fb: imul rbx, rdx
    rbx = t348;

    // 0x14104e2ff: mov r8, rbx
    r8 = v9203;

    // 0x14104e302: shr r8, 0x3c
    r8 = t349;

    // 0x14104e306: mov r11, rbx
    r11 = v9203;

    // 0x14104e30c: shr r11, cl
    r11 = t350;

    // 0x14104e30f: mov ecx, r8d
    rcx = t351;

    // 0x14104e312: shr r11, cl
    r11 = t352;

    // 0x14104e315: xor r9d, r10d
    r9 = t353;

    // 0x14104e318: imul r14d, r9d
    r14 = t354;

    // 0x14104e31c: xor ebx, r11d
    rbx = t355;

    // 0x14104e31f: imul edx, ebx
    rdx = t356;

    // 0x14104e322: xor edx, r14d
    rdx = t357;

    // 0x14104e325: xor dl, 0xfb
    rdx = t358;

    // 0x14104e328: add dl, 0xca
    rdx = t359;

    // 0x14104e32b: mov r9, qword ptr [rbp - 0x78]
    r9 = v5274;

    // 0x14104e332: mov ecx, edx
    rcx = t360;

    // 0x14104e337: add rdi, rax
    rdi = v9082;

    // 0x14104e33a: add r8, rax
    r8 = v9082;

    // 0x14104e33d: add rax, r9
    rax = v9082;

    // 0x14104e340: sub rdi, rsi
    rdi = t361;

    // 0x14104e343: sub r8, rsi
    r8 = t362;

    // 0x14104e346: sub rax, rsi
    rax = t363;

    // 0x14104e349: add rsi, qword ptr [rbp - 0x70]
    rsi = t364;

    // 0x14104e34d: mov r10, qword ptr [rbp - 0x50]
    r10 = v7303;

    // 0x14104e355: sub r8, rdi
    r8 = v9332;

    // 0x14104e358: sub rax, rdi
    rax = v9340;

    // 0x14104e35b: add rsi, rdi
    rsi = v9348;

    // 0x14104e35e: mov r9, qword ptr [rbp - 0x30]
    r9 = v7489;

    // 0x14104e366: sub rax, r8
    rax = v9370;

    // 0x14104e369: add rsi, r8
    rsi = v9378;

    // 0x14104e376: add rcx, rsi
    rcx = t365;

    // 0x14104e379: mov r11, qword ptr [rbp - 0x98]
    r11 = v8425;

    // 0x14104e384: add rcx, rax
    rcx = v9410;

    // 0x14104e387: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x14104e3a0: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3013;

    // 0x14104e3b0: add rax, rcx
    rax = v9447;

    // 0x14104e3bb: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3026;

    // 0x14104e3c2: mov r8, qword ptr [rbp - 0x80]
    r8 = v9000;

    // 0x14104e3c6: sub rsi, r8
    rsi = t366;

    // 0x14104e3d3: add rsi, rax
    rsi = t367;

    // 0x14104e3e0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6743;

    // 0x14104e3ec: add r8, rdx
    r8 = v9478;

    // 0x14104e3ef: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4798;

    // 0x14104e3fc: imul rdi, qword ptr [rbp - 0x20]
    rdi = t368;

    // 0x14104e401: add rdx, rdi
    rdx = v9536;

    // 0x14104e404: sub rsi, rdx
    rsi = t369;

    // 0x14104e407: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8353;

    // 0x14104e40e: imul rdx, rsi
    rdx = t370;

    // 0x14104e415: sub r13, rdi
    r13 = t371;

    // 0x14104e418: sub r13, rdx
    r13 = t372;

    // 0x14104e425: add rax, r13
    rax = t373;

    // 0x14104e428: add rdi, r8
    rdi = t374;

    // 0x14104e42b: sub rsi, rdx
    rsi = t375;

    // 0x14104e42e: add rdi, rdx
    rdi = t376;

    // 0x14104e435: sub rsi, rax
    rsi = v9604;

    // 0x14104e438: add rdi, rax
    rdi = v9612;

    // 0x14104e445: add rax, rdi
    rax = t377;

    // 0x14104e44c: add rax, rsi
    rax = v9642;

    // 0x14104e46f: add rdx, rax
    rdx = v9679;

    // 0x14104e472: add rdx, qword ptr [rbp - 0xa0]
    rdx = t378;

    // 0x14104e487: mov rdi, r10
    rdi = v9356;

    // 0x14104e48a: add rax, qword ptr [rbp - 0xc8]
    rax = v2792;

    // 0x14104e4a2: add rsi, rdx
    rsi = v9715;

    // 0x14104e4ad: mov r10, qword ptr [rbp - 0x28]
    r10 = v9058;

    // 0x14104e4b1: sub r15, r10
    r15 = t379;

    // 0x14104e4be: lea rdx, [r15 + rax]
    rdx = t380;

    // 0x14104e4c2: imul rdx, qword ptr [rbp - 0x18]
    rdx = t381;

    // 0x14104e4c7: sub r15, rdx
    r15 = t382;

    // 0x14104e4d4: add rsi, r15
    rsi = t383;

    // 0x14104e4d7: add rsi, 0xcc84
    rsi = t384;

    // 0x14104e4e2: sub r15, rsi
    r15 = v9764;

    // 0x14104e4ef: add rdi, r15
    rdi = t385;

    // 0x14104e4f6: sub r15, rdi
    r15 = v9794;

    // 0x14104e4f9: add r15, rax
    r15 = t386;

    // 0x14104e500: add rcx, qword ptr [rbp - 0x90]
    rcx = v2948;

    // 0x14104e50b: add rcx, r10
    rcx = t387;

    // 0x14104e50e: add rcx, rdx
    rcx = t388;

    // 0x14104e511: add rcx, rsi
    rcx = v9860;

    // 0x14104e514: add rcx, rdi
    rcx = v9868;

    // 0x14104e517: add rcx, r15
    rcx = v9876;

    // 0x14104e51a: add rcx, qword ptr [rbp - 0x38]
    rcx = t389;

    // 0x14104e528: add rax, rcx
    rax = t390;

    // 0x14104e532: pop rbp
    rbp = v2057;

    // 0x14045519c: mov rsp, r12
    rsp = v9432;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8267;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8439;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8570;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8653;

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
    r9 = v8922;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9424;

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
    r10 = v9457;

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
    rdx = v9654;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9942;

    // 0x14014ff7b: mov rax, rcx
    rax = v9936;

    // 0x14014ff88: mov r10, rsi
    r10 = v10070;

    // 0x14014ff8b: imul r10, r8
    r10 = t391;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10078;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t392;

    // 0x14014ff96: mov rcx, r10
    rcx = v10078;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t393;

    // 0x14014ff9d: shr rbx, cl
    rbx = t394;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9992;

    // 0x14014ffa3: xor rbx, r10
    rbx = t395;

    // 0x14014ffa6: imul rbx, r8
    rbx = t396;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t397;

    // 0x14014ffad: shl rax, 0x30
    rax = t398;

    // 0x14014ffb1: or rax, r9
    rax = t399;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t400;

    // 0x14014ffc9: neg rcx
    rcx = t401;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t402;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t403;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t404;

    // 0x14014fff8: imul rdx, rbx
    rdx = t405;

    // 0x140150003: sub r9, rdx
    r9 = t406;

    // 0x140150006: mov rdx, rax
    rdx = v10134;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t407;
    *(uint8_t*)0x7fff001fee4e = t408;
    *(uint8_t*)0x7fff001fee4d = t409;
    *(uint8_t*)0x7fff001fee4c = t410;
    *(uint8_t*)0x7fff001fee4b = t411;
    *(uint8_t*)0x7fff001fee4a = t412;
    *(uint8_t*)0x7fff001fee49 = t413;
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
    *(uint8_t*)0x7fff001fee77 = t414;
    *(uint8_t*)0x7fff001fee76 = t415;
    *(uint8_t*)0x7fff001fee75 = t416;
    *(uint8_t*)0x7fff001fee74 = t417;
    *(uint8_t*)0x7fff001fee73 = t418;
    *(uint8_t*)0x7fff001fee72 = t419;
    *(uint8_t*)0x7fff001fee71 = t420;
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
    *(uint8_t*)0x7fff001fee97 = t421;
    *(uint8_t*)0x7fff001fee96 = t422;
    *(uint8_t*)0x7fff001fee95 = t423;
    *(uint8_t*)0x7fff001fee94 = t424;
    *(uint8_t*)0x7fff001fee93 = t425;
    *(uint8_t*)0x7fff001fee92 = t426;
    *(uint8_t*)0x7fff001fee91 = t427;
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
    *(uint8_t*)0x7fff001feecf = t428;
    *(uint8_t*)0x7fff001feece = t429;
    *(uint8_t*)0x7fff001feecd = t430;
    *(uint8_t*)0x7fff001feecc = t431;
    *(uint8_t*)0x7fff001feecb = t432;
    *(uint8_t*)0x7fff001feeca = t433;
    *(uint8_t*)0x7fff001feec9 = t434;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t435;
    *(uint8_t*)0x7fff001fee26 = t436;
    *(uint8_t*)0x7fff001fee25 = t437;
    *(uint8_t*)0x7fff001fee24 = t438;
    *(uint8_t*)0x7fff001fee23 = t439;
    *(uint8_t*)0x7fff001fee22 = t440;
    *(uint8_t*)0x7fff001fee21 = t441;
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
    *(uint8_t*)0x7fff001fef2f = t442;
    *(uint8_t*)0x7fff001fef2e = t443;
    *(uint8_t*)0x7fff001fef2d = t444;
    *(uint8_t*)0x7fff001fef2c = t445;
    *(uint8_t*)0x7fff001fef2b = t446;
    *(uint8_t*)0x7fff001fef2a = t447;
    *(uint8_t*)0x7fff001fef29 = t448;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t449;
    *(uint8_t*)0x7fff001fef3e = t450;
    *(uint8_t*)0x7fff001fef3d = t451;
    *(uint8_t*)0x7fff001fef3c = t452;
    *(uint8_t*)0x7fff001fef3b = t453;
    *(uint8_t*)0x7fff001fef3a = t454;
    *(uint8_t*)0x7fff001fef39 = t455;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t456;
    *(uint8_t*)0x7fff001fef46 = t457;
    *(uint8_t*)0x7fff001fef45 = t458;
    *(uint8_t*)0x7fff001fef44 = t459;
    *(uint8_t*)0x7fff001fef43 = t460;
    *(uint8_t*)0x7fff001fef42 = t461;
    *(uint8_t*)0x7fff001fef41 = t462;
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
    *(uint8_t*)0x7fff001fef67 = t463;
    *(uint8_t*)0x7fff001fef66 = t464;
    *(uint8_t*)0x7fff001fef65 = t465;
    *(uint8_t*)0x7fff001fef64 = t466;
    *(uint8_t*)0x7fff001fef63 = t467;
    *(uint8_t*)0x7fff001fef62 = t468;
    *(uint8_t*)0x7fff001fef61 = t469;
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
    *(uint8_t*)0x7fff001fef97 = t470;
    *(uint8_t*)0x7fff001fef96 = t471;
    *(uint8_t*)0x7fff001fef95 = t472;
    *(uint8_t*)0x7fff001fef94 = t473;
    *(uint8_t*)0x7fff001fef93 = t474;
    *(uint8_t*)0x7fff001fef92 = t475;
    *(uint8_t*)0x7fff001fef91 = t476;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t477;
    *(uint8_t*)0x7fff001fef9e = t478;
    *(uint8_t*)0x7fff001fef9d = t479;
    *(uint8_t*)0x7fff001fef9c = t480;
    *(uint8_t*)0x7fff001fef9b = t481;
    *(uint8_t*)0x7fff001fef9a = t482;
    *(uint8_t*)0x7fff001fef99 = t483;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t484;
    *(uint8_t*)0x7fff001fefb6 = t485;
    *(uint8_t*)0x7fff001fefb5 = t486;
    *(uint8_t*)0x7fff001fefb4 = t487;
    *(uint8_t*)0x7fff001fefb3 = t488;
    *(uint8_t*)0x7fff001fefb2 = t489;
    *(uint8_t*)0x7fff001fefb1 = t490;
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

    // 0x1403aa6a5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141fdd926: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141fdd937: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14104ce75: push rbp
    *(uint8_t*)0x7fff001fee37 = t463;
    *(uint8_t*)0x7fff001fee36 = t464;
    *(uint8_t*)0x7fff001fee35 = t465;
    *(uint8_t*)0x7fff001fee34 = t466;
    *(uint8_t*)0x7fff001fee33 = t467;
    *(uint8_t*)0x7fff001fee32 = t468;
    *(uint8_t*)0x7fff001fee31 = t469;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14104ce84: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x8;
    *(uint8_t*)0x7fff001fed6e = 0xb;
    *(uint8_t*)0x7fff001fed6d = 0xee;
    *(uint8_t*)0x7fff001fed6c = 0x4d;
    *(uint8_t*)0x7fff001fed6b = 0x83;
    *(uint8_t*)0x7fff001fed6a = 0xd7;
    *(uint8_t*)0x7fff001fed69 = 0x79;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x14104ce90: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t491;
    *(uint8_t*)0x7fff001fedae = t492;
    *(uint8_t*)0x7fff001fedad = t493;
    *(uint8_t*)0x7fff001fedac = t494;
    *(uint8_t*)0x7fff001fedab = t495;
    *(uint8_t*)0x7fff001fedaa = t496;
    *(uint8_t*)0x7fff001feda9 = t497;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x14104ce9c: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t498;
    *(uint8_t*)0x7fff001fed06 = t499;
    *(uint8_t*)0x7fff001fed05 = t500;
    *(uint8_t*)0x7fff001fed04 = t501;
    *(uint8_t*)0x7fff001fed03 = t502;
    *(uint8_t*)0x7fff001fed02 = t503;
    *(uint8_t*)0x7fff001fed01 = t504;
    *(uint64_t*)0x7fff001fed00 = v2818;

    // 0x14104ceca: cmp r10, rax
    *(bytes<0>*)<sym> = 0x3c2ca06af4c11727;

    // 0x14104ced0: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14104cedf: cmp r10, rax
    *(bytes<0>*)<sym> = 0x3c2ca06af4c11728;

    // 0x14104cf0b: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x60;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v2911;

    // 0x14104cf32: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2948;

    // 0x14104cf41: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t505;
    *(uint8_t*)0x7fff001fedc6 = t506;
    *(uint8_t*)0x7fff001fedc5 = t507;
    *(uint8_t*)0x7fff001fedc4 = t508;
    *(uint8_t*)0x7fff001fedc3 = t509;
    *(uint8_t*)0x7fff001fedc2 = t510;
    *(uint8_t*)0x7fff001fedc1 = t511;
    *(uint64_t*)0x7fff001fedc0 = v2961;

    // 0x14104cf4d: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2974;

    // 0x14104cf5c: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t512;
    *(uint8_t*)0x7fff001fee06 = t513;
    *(uint8_t*)0x7fff001fee05 = t514;
    *(uint8_t*)0x7fff001fee04 = t515;
    *(uint8_t*)0x7fff001fee03 = t516;
    *(uint8_t*)0x7fff001fee02 = t517;
    *(uint8_t*)0x7fff001fee01 = t518;
    *(uint64_t*)0x7fff001fee00 = v2987;

    // 0x14104cf68: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t519;
    *(uint8_t*)0x7fff001fed0e = t520;
    *(uint8_t*)0x7fff001fed0d = t521;
    *(uint8_t*)0x7fff001fed0c = t522;
    *(uint8_t*)0x7fff001fed0b = t523;
    *(uint8_t*)0x7fff001fed0a = t524;
    *(uint8_t*)0x7fff001fed09 = t525;
    *(uint64_t*)0x7fff001fed08 = v3000;

    // 0x14104cf77: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3013;

    // 0x14104cf86: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t526;
    *(uint8_t*)0x7fff001fecee = t527;
    *(uint8_t*)0x7fff001feced = t528;
    *(uint8_t*)0x7fff001fecec = t529;
    *(uint8_t*)0x7fff001feceb = t530;
    *(uint8_t*)0x7fff001fecea = t531;
    *(uint8_t*)0x7fff001fece9 = t532;
    *(uint64_t*)0x7fff001fece8 = v3026;

    // 0x14104cf97: mov dword ptr [rdx + rcx], r9d
    *(uint8_t*)0x7fff001fed43 = t533;
    *(uint8_t*)0x7fff001fed42 = t534;
    *(uint8_t*)0x7fff001fed41 = t535;
    *(uint32_t*)0x7fff001fed40 = t536;

    // 0x14104cfcf: mov qword ptr [rdx + rcx], r9
    *(uint8_t*)0x7fff001fed47 = t537;
    *(uint8_t*)0x7fff001fed46 = t538;
    *(uint8_t*)0x7fff001fed45 = t539;
    *(uint8_t*)0x7fff001fed44 = t540;
    *(uint8_t*)0x7fff001fed43 = t533;
    *(uint8_t*)0x7fff001fed42 = t534;
    *(uint8_t*)0x7fff001fed41 = t535;
    *(uint64_t*)0x7fff001fed40 = v2944;

    // 0x14104d007: mov dword ptr [rdx + rcx], r9d
    *(uint8_t*)0x7fff001fed43 = t533;
    *(uint8_t*)0x7fff001fed42 = t534;
    *(uint8_t*)0x7fff001fed41 = t535;
    *(uint32_t*)0x7fff001fed40 = t536;

    // 0x14104d011: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3170;

    // 0x14104d022: shr r8d, 0x1f
    *(bytes<0>*)<sym> = t541;

    // 0x14104d055: cmp r10, rdi
    *(bytes<0>*)<sym> = 0xc91e38339f41759f;

    // 0x14104d058: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14104d069: cmp r10, rdi
    *(bytes<0>*)<sym> = 0xc91e38339f4175a0;

    // 0x14104d07f: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v3267;

    // 0x14104d09a: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint8_t*)0x7fff001ff0d8 = 0x0;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint128_t*)0x7fff001ff0d0 = 0x0;

    // 0x14104d0d3: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3325;

    // 0x14104d0e4: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint8_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint128_t*)0x7fff001ff0c0 = 0x0;

    // 0x14104d0f8: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v3210;

    // 0x14104d12d: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t542;
    *(uint8_t*)0x7fff001fee1e = t543;
    *(uint8_t*)0x7fff001fee1d = t544;
    *(uint8_t*)0x7fff001fee1c = t545;
    *(uint8_t*)0x7fff001fee1b = t546;
    *(uint8_t*)0x7fff001fee1a = t547;
    *(uint8_t*)0x7fff001fee19 = t548;
    *(uint64_t*)0x7fff001fee18 = v3206;

    // 0x14104d189: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001ff067 = t549;
    *(uint8_t*)0x7fff001ff066 = t550;
    *(uint8_t*)0x7fff001ff065 = t551;
    *(uint8_t*)0x7fff001ff064 = t552;
    *(uint8_t*)0x7fff001ff063 = t553;
    *(uint8_t*)0x7fff001ff062 = t554;
    *(uint8_t*)0x7fff001ff061 = t555;
    *(uint64_t*)0x7fff001ff060 = v3640;

    // 0x14104d1f7: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v2879;

    // 0x14104d244: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3218;

    // 0x14104d264: mov dword ptr [rsi + rcx], edx
    *(uint32_t*)0x7fff001fed40 = 0x92db2dbc;

    // 0x14104d2a6: movups xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint8_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint128_t*)0x7fff001ff070 = 0x0;

    // 0x14104d2c5: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4009;

    // 0x14104d2e8: mov r14d, ebx
    *(bytes<0>*)<sym> = t556;

    // 0x14104d2ee: mov edx, ebx
    *(bytes<0>*)<sym> = t556;

    // 0x14104d32a: mov ecx, eax
    *(bytes<0>*)<sym> = t557;

    // 0x14104d34d: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x14104d35c: mov ecx, eax
    *(bytes<0>*)<sym> = t558;

    // 0x14104d386: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t537;
    *(uint8_t*)0x7fff001fed16 = t538;
    *(uint8_t*)0x7fff001fed15 = t539;
    *(uint8_t*)0x7fff001fed14 = t540;
    *(uint8_t*)0x7fff001fed13 = t533;
    *(uint8_t*)0x7fff001fed12 = t534;
    *(uint8_t*)0x7fff001fed11 = t535;
    *(uint64_t*)0x7fff001fed10 = v2944;

    // 0x14104d3a7: mov ecx, r15d
    *(bytes<0>*)<sym> = t559;

    // 0x14104d3e7: mov ecx, r9d
    *(bytes<0>*)<sym> = t560;

    // 0x14104d444: movzx ecx, bl
    *(bytes<0>*)<sym> = t561;
    *(bytes<0>*)<sym> = t562;

    // 0x14104d49c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4586;

    // 0x14104d4d1: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v2833;

    // 0x14104d4ec: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t563;
    *(uint8_t*)0x7fff001fed96 = t564;
    *(uint8_t*)0x7fff001fed95 = t565;
    *(uint8_t*)0x7fff001fed94 = t566;
    *(uint8_t*)0x7fff001fed93 = t567;
    *(uint8_t*)0x7fff001fed92 = t568;
    *(uint8_t*)0x7fff001fed91 = t569;
    *(uint64_t*)0x7fff001fed90 = v4500;

    // 0x14104d583: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4798;

    // 0x14104d591: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t570;
    *(uint8_t*)0x7fff001fedf6 = t571;
    *(uint8_t*)0x7fff001fedf5 = t572;
    *(uint8_t*)0x7fff001fedf4 = t573;
    *(uint8_t*)0x7fff001fedf3 = t574;
    *(uint8_t*)0x7fff001fedf2 = t575;
    *(uint8_t*)0x7fff001fedf1 = t576;
    *(uint64_t*)0x7fff001fedf0 = v4802;

    // 0x14104d599: add edx, r9d
    *(bytes<0>*)<sym> = t577;

    // 0x14104d59e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14104d5b0: cmp rax, 0x24
    *(bytes<0>*)<sym> = t578;

    // 0x14104d5b4: adc esi, edx
    *(bytes<0>*)<sym> = t579;

    // 0x14104d5de: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4966;

    // 0x14104d609: movzx esi, sil
    *(bytes<0>*)<sym> = t580;
    *(bytes<0>*)<sym> = t581;

    // 0x14104d60d: and esi, 1
    *(bytes<0>*)<sym> = t582;

    // 0x14104d610: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t583;
    *(uint8_t*)0x7fff001fee26 = t584;
    *(uint8_t*)0x7fff001fee25 = t585;
    *(uint8_t*)0x7fff001fee24 = t586;
    *(uint8_t*)0x7fff001fee23 = t587;
    *(uint8_t*)0x7fff001fee22 = t588;
    *(uint8_t*)0x7fff001fee21 = t589;
    *(uint64_t*)0x7fff001fee20 = v5035;

    // 0x14104d663: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v5130;

    // 0x14104d68a: add edx, r9d
    *(bytes<0>*)<sym> = t577;

    // 0x14104d68f: cmp rax, rcx
    *(bytes<0>*)<sym> = t590;

    // 0x14104d696: cmp r11, rcx
    *(bytes<0>*)<sym> = t591;

    // 0x14104d699: adc esi, edx
    *(bytes<0>*)<sym> = t592;

    // 0x14104d6b7: mov esi, ebx
    *(bytes<0>*)<sym> = t593;

    // 0x14104d6bc: lea r10d, [rbx + rax]
    *(bytes<0>*)<sym> = t593;

    // 0x14104d6c6: lea eax, [rsi + rsi]
    *(bytes<0>*)<sym> = t594;

    // 0x14104d6cc: mov eax, ebx
    *(bytes<0>*)<sym> = t593;

    // 0x14104d6df: mov eax, ebx
    *(bytes<0>*)<sym> = t593;

    // 0x14104d6e7: mov edi, ebx
    *(bytes<0>*)<sym> = t593;

    // 0x14104d6ed: mov ecx, edi
    *(bytes<0>*)<sym> = t595;

    // 0x14104d6f8: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5274;

    // 0x14104d702: cmp al, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14104d70d: cmp r10b, r15b
    *(bytes<0>*)<sym> = t596;

    // 0x14104d717: mov eax, edi
    *(bytes<0>*)<sym> = t597;

    // 0x14104d71f: mov r13d, edi
    *(bytes<0>*)<sym> = t598;

    // 0x14104d73d: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14104d745: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14104d750: cmp r13b, al
    *(bytes<0>*)<sym> = t599;

    // 0x14104d75c: test r9b, 7
    *(bytes<0>*)<sym> = t600;

    // 0x14104d7b3: mov ecx, esi
    *(bytes<0>*)<sym> = t601;

    // 0x14104d7e9: mov ecx, esi
    *(bytes<0>*)<sym> = t602;

    // 0x14104d81f: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xc6;

    // 0x14104d825: mov ecx, esi
    *(bytes<0>*)<sym> = t603;

    // 0x14104d83a: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t604;
    *(uint8_t*)0x7fff001fed1e = t605;
    *(uint8_t*)0x7fff001fed1d = t606;
    *(uint8_t*)0x7fff001fed1c = t607;
    *(uint8_t*)0x7fff001fed1b = t608;
    *(uint8_t*)0x7fff001fed1a = t609;
    *(uint8_t*)0x7fff001fed19 = t610;
    *(uint64_t*)0x7fff001fed18 = v5836;

    // 0x14104d858: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t611;
    *(uint8_t*)0x7fff001fed26 = t612;
    *(uint8_t*)0x7fff001fed25 = t613;
    *(uint8_t*)0x7fff001fed24 = t614;
    *(uint8_t*)0x7fff001fed23 = t615;
    *(uint8_t*)0x7fff001fed22 = t616;
    *(uint8_t*)0x7fff001fed21 = t617;
    *(uint64_t*)0x7fff001fed20 = v5876;

    // 0x14104d89b: mov ecx, esi
    *(bytes<0>*)<sym> = t618;

    // 0x14104d8b7: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t619;
    *(uint8_t*)0x7fff001fed2e = t620;
    *(uint8_t*)0x7fff001fed2d = t621;
    *(uint8_t*)0x7fff001fed2c = t622;
    *(uint8_t*)0x7fff001fed2b = t623;
    *(uint8_t*)0x7fff001fed2a = t624;
    *(uint8_t*)0x7fff001fed29 = t625;
    *(uint64_t*)0x7fff001fed28 = v5995;

    // 0x14104d8c6: and ecx, edx
    *(bytes<0>*)<sym> = t626;

    // 0x14104d8cf: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t627;
    *(uint8_t*)0x7fff001fee06 = t628;
    *(uint8_t*)0x7fff001fee05 = t629;
    *(uint8_t*)0x7fff001fee04 = t630;
    *(uint8_t*)0x7fff001fee03 = t631;
    *(uint8_t*)0x7fff001fee02 = t632;
    *(uint8_t*)0x7fff001fee01 = t633;
    *(uint64_t*)0x7fff001fee00 = v6018;

    // 0x14104d8fb: mov qword ptr [r14 + r12], rdx
    *(uint8_t*)0x7fff001fed47 = 0xbd;
    *(uint8_t*)0x7fff001fed46 = 0x1;
    *(uint8_t*)0x7fff001fed45 = 0xee;
    *(uint8_t*)0x7fff001fed44 = 0xb1;
    *(uint8_t*)0x7fff001fed43 = 0x35;
    *(uint8_t*)0x7fff001fed42 = 0x42;
    *(uint8_t*)0x7fff001fed41 = 0x49;
    *(uint64_t*)0x7fff001fed40 = v6063;

    // 0x14104d988: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t634;
    *(uint8_t*)0x7fff001fed9e = t635;
    *(uint8_t*)0x7fff001fed9d = t636;
    *(uint8_t*)0x7fff001fed9c = t637;
    *(uint8_t*)0x7fff001fed9b = t638;
    *(uint8_t*)0x7fff001fed9a = t639;
    *(uint8_t*)0x7fff001fed99 = t640;
    *(uint64_t*)0x7fff001fed98 = v6233;

    // 0x14104d9e8: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x14;
    *(uint8_t*)0x7fff001fed31 = 0xff;
    *(uint64_t*)0x7fff001fed30 = v6342;

    // 0x14104db32: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe5c29b27c5c50516;

    // 0x14104db3f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6743;

    // 0x14104db52: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6769;

    // 0x14104dc80: movzx r10d, bl
    *(bytes<0>*)<sym> = t641;
    *(bytes<0>*)<sym> = t642;

    // 0x14104dc84: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t643;
    *(uint8_t*)0x7fff001fedd6 = t644;
    *(uint8_t*)0x7fff001fedd5 = t645;
    *(uint8_t*)0x7fff001fedd4 = t646;
    *(uint8_t*)0x7fff001fedd3 = t647;
    *(uint8_t*)0x7fff001fedd2 = t648;
    *(uint8_t*)0x7fff001fedd1 = t649;
    *(uint64_t*)0x7fff001fedd0 = v7117;

    // 0x14104dc9e: movzx edx, dl
    *(bytes<0>*)<sym> = t650;
    *(bytes<0>*)<sym> = t651;

    // 0x14104dca1: and edx, r9d
    *(bytes<0>*)<sym> = t652;

    // 0x14104dca4: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t653;
    *(uint8_t*)0x7fff001fee1e = t654;
    *(uint8_t*)0x7fff001fee1d = t655;
    *(uint8_t*)0x7fff001fee1c = t656;
    *(uint8_t*)0x7fff001fee1b = t657;
    *(uint8_t*)0x7fff001fee1a = t658;
    *(uint8_t*)0x7fff001fee19 = t659;
    *(uint64_t*)0x7fff001fee18 = v7164;

    // 0x14104dcac: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v6851;

    // 0x14104dcfa: mov ecx, edx
    *(bytes<0>*)<sym> = t660;

    // 0x14104dd15: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7303;

    // 0x14104dd1d: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7316;

    // 0x14104dd65: mov ecx, edx
    *(bytes<0>*)<sym> = t661;

    // 0x14104dd95: mov ecx, edx
    *(bytes<0>*)<sym> = t662;

    // 0x14104dda7: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7489;

    // 0x14104ddbf: cmp rax, rcx
    *(bytes<0>*)<sym> = t663;

    // 0x14104ddea: mov ecx, edx
    *(bytes<0>*)<sym> = t664;

    // 0x14104de08: cmp rbx, rcx
    *(bytes<0>*)<sym> = t665;

    // 0x14104de32: mov ecx, r11d
    *(bytes<0>*)<sym> = t666;

    // 0x14104de50: mov qword ptr [rcx + rsi], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7675;

    // 0x14104de68: cmp rbx, rcx
    *(bytes<0>*)<sym> = t667;

    // 0x14104de73: and ecx, eax
    *(bytes<0>*)<sym> = t668;

    // 0x14104de9c: mov ecx, edx
    *(bytes<0>*)<sym> = t669;

    // 0x14104deb1: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t670;
    *(uint8_t*)0x7fff001fed96 = t671;
    *(uint8_t*)0x7fff001fed95 = t672;
    *(uint8_t*)0x7fff001fed94 = t673;
    *(uint8_t*)0x7fff001fed93 = t674;
    *(uint8_t*)0x7fff001fed92 = t675;
    *(uint8_t*)0x7fff001fed91 = t676;
    *(uint64_t*)0x7fff001fed90 = v7795;

    // 0x14104df09: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t677;
    *(uint8_t*)0x7fff001fedfe = t678;
    *(uint8_t*)0x7fff001fedfd = t679;
    *(uint8_t*)0x7fff001fedfc = t680;
    *(uint8_t*)0x7fff001fedfb = t681;
    *(uint8_t*)0x7fff001fedfa = t682;
    *(uint8_t*)0x7fff001fedf9 = t683;
    *(uint64_t*)0x7fff001fedf8 = v7923;

    // 0x14104df51: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t684;
    *(uint8_t*)0x7fff001fee16 = t685;
    *(uint8_t*)0x7fff001fee15 = t686;
    *(uint8_t*)0x7fff001fee14 = t687;
    *(uint8_t*)0x7fff001fee13 = t688;
    *(uint8_t*)0x7fff001fee12 = t689;
    *(uint8_t*)0x7fff001fee11 = t690;
    *(uint64_t*)0x7fff001fee10 = v7987;

    // 0x14104e04a: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t691;
    *(uint8_t*)0x7fff001fedae = t692;
    *(uint8_t*)0x7fff001fedad = t693;
    *(uint8_t*)0x7fff001fedac = t694;
    *(uint8_t*)0x7fff001fedab = t657;
    *(uint8_t*)0x7fff001fedaa = t658;
    *(uint8_t*)0x7fff001feda9 = t659;
    *(uint64_t*)0x7fff001feda8 = v8353;

    // 0x14104e0c6: mov qword ptr [rdi], r15
    *(uint8_t*)0x7fff001fee47 = t695;
    *(uint8_t*)0x7fff001fee46 = t696;
    *(uint8_t*)0x7fff001fee45 = t697;
    *(uint8_t*)0x7fff001fee44 = t698;
    *(uint8_t*)0x7fff001fee43 = t699;
    *(uint8_t*)0x7fff001fee42 = t700;
    *(uint8_t*)0x7fff001fee41 = t701;
    *(uint64_t*)0x7fff001fee40 = v8490;

    // 0x14104e0c9: mov qword ptr [rdi + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t702;
    *(uint8_t*)0x7fff001fee4e = t703;
    *(uint8_t*)0x7fff001fee4d = t704;
    *(uint8_t*)0x7fff001fee4c = t705;
    *(uint8_t*)0x7fff001fee4b = t706;
    *(uint8_t*)0x7fff001fee4a = t707;
    *(uint8_t*)0x7fff001fee49 = t708;
    *(uint64_t*)0x7fff001fee48 = v8267;

    // 0x14104e0cd: mov qword ptr [rdi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t709;
    *(uint8_t*)0x7fff001fee76 = t710;
    *(uint8_t*)0x7fff001fee75 = t711;
    *(uint8_t*)0x7fff001fee74 = t712;
    *(uint8_t*)0x7fff001fee73 = t713;
    *(uint8_t*)0x7fff001fee72 = t714;
    *(uint8_t*)0x7fff001fee71 = t715;
    *(uint64_t*)0x7fff001fee70 = v8439;

    // 0x14104e0d7: movzx ecx, cl
    *(bytes<0>*)<sym> = t716;
    *(bytes<0>*)<sym> = t717;

    // 0x14104e0da: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8425;

    // 0x14104e0f8: mov qword ptr [rdi + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t718;
    *(uint8_t*)0x7fff001fee8e = t719;
    *(uint8_t*)0x7fff001fee8d = t720;
    *(uint8_t*)0x7fff001fee8c = t721;
    *(uint8_t*)0x7fff001fee8b = t722;
    *(uint8_t*)0x7fff001fee8a = t723;
    *(uint8_t*)0x7fff001fee89 = t724;
    *(uint64_t*)0x7fff001fee88 = v8570;

    // 0x14104e109: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8599;

    // 0x14104e18a: cmp r10, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x14104e19a: cmp r10, rsi
    *(bytes<0>*)<sym> = v8736;

    // 0x14104e1a7: mov qword ptr [r9 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t725;
    *(uint8_t*)0x7fff001fee96 = t726;
    *(uint8_t*)0x7fff001fee95 = t727;
    *(uint8_t*)0x7fff001fee94 = t728;
    *(uint8_t*)0x7fff001fee93 = t729;
    *(uint8_t*)0x7fff001fee92 = t730;
    *(uint8_t*)0x7fff001fee91 = t731;
    *(uint64_t*)0x7fff001fee90 = v8653;

    // 0x14104e1f7: mov qword ptr [r9 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t732;
    *(uint8_t*)0x7fff001fef2e = t733;
    *(uint8_t*)0x7fff001fef2d = t734;
    *(uint8_t*)0x7fff001fef2c = t735;
    *(uint8_t*)0x7fff001fef2b = t736;
    *(uint8_t*)0x7fff001fef2a = t737;
    *(uint8_t*)0x7fff001fef29 = t738;
    *(uint64_t*)0x7fff001fef28 = v8922;

    // 0x14104e222: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x71;
    *(uint8_t*)0x7fff001fedee = 0x7f;
    *(uint8_t*)0x7fff001feded = 0x66;
    *(uint8_t*)0x7fff001fedec = 0x20;
    *(uint8_t*)0x7fff001fedeb = 0x75;
    *(uint8_t*)0x7fff001fedea = 0x7f;
    *(uint8_t*)0x7fff001fede9 = 0xcb;
    *(uint64_t*)0x7fff001fede8 = v8957;

    // 0x14104e23a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xf8;
    *(uint8_t*)0x7fff001fedc6 = 0x70;
    *(uint8_t*)0x7fff001fedc5 = 0xc1;
    *(uint8_t*)0x7fff001fedc4 = 0xc0;
    *(uint8_t*)0x7fff001fedc3 = 0xdb;
    *(uint8_t*)0x7fff001fedc2 = 0xf9;
    *(uint8_t*)0x7fff001fedc1 = 0x4e;
    *(uint64_t*)0x7fff001fedc0 = v8978;

    // 0x14104e24b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x46;
    *(uint8_t*)0x7fff001fedb6 = 0xa7;
    *(uint8_t*)0x7fff001fedb5 = 0x67;
    *(uint8_t*)0x7fff001fedb4 = 0x71;
    *(uint8_t*)0x7fff001fedb3 = 0x2d;
    *(uint8_t*)0x7fff001fedb2 = 0x81;
    *(uint8_t*)0x7fff001fedb1 = 0xcb;
    *(uint64_t*)0x7fff001fedb0 = v9000;

    // 0x14104e27b: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t739;
    *(uint8_t*)0x7fff001fee0e = t740;
    *(uint8_t*)0x7fff001fee0d = t741;
    *(uint8_t*)0x7fff001fee0c = t742;
    *(uint8_t*)0x7fff001fee0b = t743;
    *(uint8_t*)0x7fff001fee0a = t744;
    *(uint8_t*)0x7fff001fee09 = t745;
    *(uint64_t*)0x7fff001fee08 = v9058;

    // 0x14104e298: movzx esi, dl
    *(bytes<0>*)<sym> = t746;
    *(bytes<0>*)<sym> = t747;

    // 0x14104e29b: and esi, 1
    *(bytes<0>*)<sym> = t748;

    // 0x14104e2db: mov ecx, edx
    *(bytes<0>*)<sym> = t749;

    // 0x14104e30f: mov ecx, r8d
    *(bytes<0>*)<sym> = t750;

    // 0x14104e315: xor r9d, r10d
    *(bytes<0>*)<sym> = t751;

    // 0x14104e318: imul r14d, r9d
    *(bytes<0>*)<sym> = t752;

    // 0x14104e31c: xor ebx, r11d
    *(bytes<0>*)<sym> = t753;

    // 0x14104e31f: imul edx, ebx
    *(bytes<0>*)<sym> = t754;

    // 0x14104e322: xor edx, r14d
    *(bytes<0>*)<sym> = t755;

    // 0x14104e332: mov ecx, edx
    *(bytes<0>*)<sym> = t756;

    // 0x14104e38e: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t757;
    *(uint8_t*)0x7fff001fef36 = t758;
    *(uint8_t*)0x7fff001fef35 = t759;
    *(uint8_t*)0x7fff001fef34 = t760;
    *(uint8_t*)0x7fff001fef33 = t761;
    *(uint8_t*)0x7fff001fef32 = t762;
    *(uint8_t*)0x7fff001fef31 = t763;
    *(uint64_t*)0x7fff001fef30 = v9424;

    // 0x14104e3b3: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9457;

    // 0x14104e44f: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t764;
    *(uint8_t*)0x7fff001fefb6 = t765;
    *(uint8_t*)0x7fff001fefb5 = t766;
    *(uint8_t*)0x7fff001fefb4 = t767;
    *(uint8_t*)0x7fff001fefb3 = t768;
    *(uint8_t*)0x7fff001fefb2 = t769;
    *(uint8_t*)0x7fff001fefb1 = t770;
    *(uint64_t*)0x7fff001fefb0 = v9654;

    // 0x14104e4a5: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v9727;

    // 0x14045519f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x51;
    *(uint64_t*)0x7fff001fee38 = 0x1404551a4;

    // 0x1404551ac: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x51;
    *(uint64_t*)0x7fff001feff8 = 0x1404551b0;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t771;
    *(uint8_t*)0x7fff001feff6 = t772;
    *(uint8_t*)0x7fff001feff5 = t773;
    *(uint8_t*)0x7fff001feff4 = t774;
    *(uint8_t*)0x7fff001feff3 = t775;
    *(uint8_t*)0x7fff001feff2 = t776;
    *(uint8_t*)0x7fff001feff1 = t777;
    *(uint64_t*)0x7fff001feff0 = v9948;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t778;
    *(uint8_t*)0x7fff001fefee = t779;
    *(uint8_t*)0x7fff001fefed = t780;
    *(uint8_t*)0x7fff001fefec = t781;
    *(uint8_t*)0x7fff001fefeb = t782;
    *(uint8_t*)0x7fff001fefea = t783;
    *(uint8_t*)0x7fff001fefe9 = t784;
    *(uint64_t*)0x7fff001fefe8 = v9956;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t785;
    *(uint8_t*)0x7fff001fefe6 = t786;
    *(uint8_t*)0x7fff001fefe5 = t787;
    *(uint8_t*)0x7fff001fefe4 = t788;
    *(uint8_t*)0x7fff001fefe3 = t789;
    *(uint8_t*)0x7fff001fefe2 = t790;
    *(uint8_t*)0x7fff001fefe1 = t791;
    *(uint64_t*)0x7fff001fefe0 = v9988;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t792;
    *(uint8_t*)0x7fff001fefde = t793;
    *(uint8_t*)0x7fff001fefdd = t794;
    *(uint8_t*)0x7fff001fefdc = t795;
    *(uint8_t*)0x7fff001fefdb = t796;
    *(uint8_t*)0x7fff001fefda = t797;
    *(uint8_t*)0x7fff001fefd9 = t798;
    *(uint64_t*)0x7fff001fefd8 = v9986;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;
```
