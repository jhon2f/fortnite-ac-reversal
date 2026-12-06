# Devirtualized pseudocode — chain driver_14044b446

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044b446` |
| seed | `0x1615d6ad84863681` |
| insns_emulated | `4000` |
| expected_insns | `1410` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13c0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1334 |
| raw mem_writes | 6378 |
| stmts after lifting | 7712 |
| constant-only writes before fold | 6576 |
| constant-only writes after fold  | 6576 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 5904 |
| CSE duplicate RHS avoided | 40 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001ff120
   rdx = 0x40110000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13c2
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = zext<?>(v3198)
    t3 = (v3230 * v3206)
    t4 = (v3269 - v3232)
    t5 = (v3285 + v3232)
    t6 = (v3293 + v3321)
    t7 = (v3375 * v3206)
    t8 = (v3381 - v3377)
    t9 = (v3397 + v3377)
   t10 = (v3405 + v3413)
   t11 = (v3491 * v3206)
   t12 = (v3518 + v3526)
   t13 = (v3611 - v2944)
   t14 = (v3626 + v3618)
   t15 = (v3927 * v3206)
   t16 = (v3929 - v3937)
   t17 = (v3949 + v3937)
   t18 = (v3957 + v3965)
   t19 = (0x3 + v2944)
   t20 = (v4046 >> 0x3f)
   t21 = (v4055 >> 0x3f)
   t22 = zext<?>(v4064)
   t23 = concat(extract<63:8>(v4065), (extract<7:0>(v4057) ^ extract<7:0>(v4048)))
   t24 = zext<?>(v4074)
   t25 = concat(extract<63:8>(v4075), (extract<7:0>(v4057) ^ 0x3b))
   t26 = concat(extract<63:8>(v4065), ((extract<7:0>(v4057) ^ extract<7:0>(v4048)) & (extract<7:0>(v4057) ^ 0x3b)))
   t27 = concat(extract<63:8>(v4065), (((extract<7:0>(v4057) ^ extract<7:0>(v4048)) & (extract<7:0>(v4057) ^ 0x3b)) ^ extract<7:0>(v4048)))
   t28 = (v4104 ^ v4102)
   t29 = (v4106 * v4102)
   t30 = (v4117 >> 0x3c)
   t31 = (v4143 >> 0x2c)
   t32 = zext<?>(v4154)
   t33 = (v4147 >> (zext<64>(extract<7:0>(v4119)) & 0x3f))
   t34 = (v4157 ^ v4113)
   t35 = (v4173 ^ v4171)
   t36 = (v4175 * v4171)
   t37 = (v4186 >> 0x3c)
   t38 = (v4206 >> 0x2c)
   t39 = zext<?>(v4217)
   t40 = (v4210 >> (zext<64>(extract<7:0>(v4188)) & 0x3f))
   t41 = (v4164 * v4227)
   t42 = (v4220 ^ v4182)
   t43 = (v4233 * v4171)
   t44 = (v4229 ^ v4240)
   t45 = (v4253 ^ v4251)
   t46 = (v4266 * v4251)
   t47 = (v4277 >> 0x3c)
   t48 = (v4286 >> 0x2c)
   t49 = zext<?>(v4301)
   t50 = (v4294 >> (zext<64>(extract<7:0>(v4279)) & 0x3f))
   t51 = (v4311 ^ v4244)
   t52 = (v4304 ^ v4273)
   t53 = (v4320 * v4251)
   t54 = (v4327 ^ v4240)
   t55 = (v4340 ^ v4338)
   t56 = (v4342 * v4338)
   t57 = (v4353 >> 0x3c)
   t58 = (v4362 >> 0x2c)
   t59 = zext<?>(v4373)
   t60 = (v4366 >> (zext<64>(extract<7:0>(v4355)) & 0x3f))
   t61 = (v4383 ^ v4331)
   t62 = (v4385 | v4313)
   t63 = (v4376 ^ v4349)
   t64 = (v4399 * v4338)
   t65 = (v4406 ^ v4240)
   t66 = (v4417 ^ v4410)
   t67 = (v4419 | v4392)
   t68 = concat(extract<63:8>(v4392), ((v4440 == 0) ? 0x1 : 0x0))
   t69 = concat(extract<63:8>(v4065), ~((((extract<7:0>(v4057) ^ extract<7:0>(v4048)) & (extract<7:0>(v4057) ^ 0x3b)) ^ extract<7:0>(v4048))))
   t70 = concat(extract<63:8>(v4392), (((v4440 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4057) ^ extract<7:0>(v4048)) & (extract<7:0>(v4057) ^ 0x3b)) ^ extract<7:0>(v4048)))))
   t71 = concat(extract<63:8>(v4057), (extract<7:0>(v4057) ^ (((v4440 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4057) ^ extract<7:0>(v4048)) & (extract<7:0>(v4057) ^ 0x3b)) ^ extract<7:0>(v4048))))))
   t72 = concat(extract<63:8>(v4057), ((extract<7:0>(v4057) ^ (((v4440 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4057) ^ extract<7:0>(v4048)) & (extract<7:0>(v4057) ^ 0x3b)) ^ extract<7:0>(v4048))))) & (extract<7:0>(v4057) ^ 0x3b)))
   t73 = concat(extract<63:8>(v4057), (((extract<7:0>(v4057) ^ (((v4440 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4057) ^ extract<7:0>(v4048)) & (extract<7:0>(v4057) ^ 0x3b)) ^ extract<7:0>(v4048))))) & (extract<7:0>(v4057) ^ 0x3b)) ^ (((v4440 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4057) ^ extract<7:0>(v4048)) & (extract<7:0>(v4057) ^ 0x3b)) ^ extract<7:0>(v4048))))))
   t74 = zext<?>(v4493)
   t75 = (v4038 * v4494)
   t76 = (v4454 + v4496)
   t77 = (v4502 * v4510)
   t78 = (v4530 - v4512)
   t79 = (v4546 + v4538)
   t80 = (v4560 + v4512)
   t81 = (v4568 + v4556)
   t82 = (v4620 * v4500)
   t83 = (v4658 + v4666)
   t84 = (v4683 * v4510)
   t85 = (v4711 + v4719)
   t86 = (v4800 * v2805)
   t87 = (v4808 & v4806)
   t88 = (v4817 & v4806)
   t89 = (v4848 >> 0x21)
   t90 = zext<?>(v4868)
   t91 = (v4894 + 0x24)
   t92 = (v4896 & v4806)
   t93 = zext<?>(v4919)
   t94 = (v4920 << 0x21)
   t95 = (v4904 - v4792)
   t96 = (v4935 + v4928)
   t97 = concat(extract<63:8>(v5003), ~(extract<7:0>(v3198)))
   t98 = concat(extract<63:8>(v5007), ~(v4492))
   t99 = concat(extract<63:8>(v5007), (~(v4492) | ~(extract<7:0>(v3198))))
  t100 = (v5018 - v5020)
  t101 = zext<?>(v5031)
  t102 = zext<?>(v5034)
  t103 = (v4995 * v5035)
  t104 = (v5053 + v5022)
  t105 = (v5074 - v5020)
  t106 = (v5076 + v5067)
  t107 = (v5106 + v5098)
  t108 = concat(extract<63:8>(v4670), v3995)
  t109 = (v5154 & v4806)
  t110 = (v5163 + 0x24)
  t111 = (v5165 & v4806)
  t112 = zext<?>(v5189)
  t113 = concat(0x0, (((~(v5207) & ~(v5211)) == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v5223)
  t115 = (v5224 << 0x21)
  t116 = (v5173 - v5122)
  t117 = (v5239 + v5232)
  t118 = zext<?>(v5261)
  t119 = concat(extract<63:8>(v5262), 0x0)
  t120 = zext<?>(v5271)
  t121 = zext<?>(v5278)
  t122 = concat(extract<63:8>(v5272), -(extract<7:0>((v5264 + v5264))))
  t123 = zext<?>(v5289)
  t124 = concat(extract<63:8>(v5290), 0x0)
  t125 = zext<?>(v5319)
  t126 = concat(extract<63:8>(v5320), 0x0)
  t127 = concat(extract<63:8>(v5276), 0x0)
  t128 = zext<?>(v5336)
  t129 = concat(extract<63:8>(v5337), 0x0)
  t130 = zext<?>(v5346)
  t131 = concat(extract<63:8>(v5347), 0x0)
  t132 = concat(extract<63:8>(v5272), (-(extract<7:0>((v5264 + v5264))) & 0x7))
  t133 = concat(extract<63:8>(v5276), (((~(v5405) & ~(v5409)) == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v5421)
  t135 = concat(extract<63:8>(v5337), -((((~(v5405) & ~(v5409)) == 1) ? 0x1 : 0x0)))
  t136 = zext<?>(v5440)
  t137 = concat(extract<63:8>(v5337), (-((((~(v5405) & ~(v5409)) == 1) ? 0x1 : 0x0)) << 0x3))
  t138 = concat(extract<63:8>(v5337), ((-((((~(v5405) & ~(v5409)) == 1) ? 0x1 : 0x0)) << 0x3) | (-(extract<7:0>((v5264 + v5264))) & 0x7)))
  t139 = concat(extract<63:8>(v5422), 0x0)
  t140 = concat(extract<63:8>(v5441), (-((((~(v5405) & ~(v5409)) == 1) ? 0x1 : 0x0)) & 0x7))
  t141 = concat(extract<63:8>(v4670), 0x0)
  t142 = concat(extract<63:8>(v5422), (((~(v5537) & ~(v5541)) == 1) ? 0x1 : 0x0))
  t143 = concat(0x0, (((~(v5405) & ~(v5409)) == 1) ? 0x1 : 0x0))
  t144 = concat(0x0, -((((~(v5405) & ~(v5409)) == 1) ? 0x1 : 0x0)))
  t145 = concat(extract<63:8>(v5347), ((v5566 == 1) ? 0x1 : 0x0))
  t146 = concat(extract<63:8>(v5347), (((v5566 == 1) ? 0x1 : 0x0) & (((~(v5405) & ~(v5409)) == 1) ? 0x1 : 0x0)))
  t147 = concat(extract<63:8>(v5347), ((((v5566 == 1) ? 0x1 : 0x0) & (((~(v5405) & ~(v5409)) == 1) ? 0x1 : 0x0)) | (((~(v5537) & ~(v5541)) == 1) ? 0x1 : 0x0)))
  t148 = concat(0x0, -(((((v5566 == 1) ? 0x1 : 0x0) & (((~(v5405) & ~(v5409)) == 1) ? 0x1 : 0x0)) | (((~(v5537) & ~(v5541)) == 1) ? 0x1 : 0x0))))
  t149 = concat(0x0, (-(((((v5566 == 1) ? 0x1 : 0x0) & (((~(v5405) & ~(v5409)) == 1) ? 0x1 : 0x0)) | (((~(v5537) & ~(v5541)) == 1) ? 0x1 : 0x0))) << 0x6))
  t150 = concat(extract<63:8>(v5337), (((-((((~(v5405) & ~(v5409)) == 1) ? 0x1 : 0x0)) << 0x3) | (-(extract<7:0>((v5264 + v5264))) & 0x7)) & 0x3f))
  t151 = concat(extract<63:8>(v5337), ((((-((((~(v5405) & ~(v5409)) == 1) ? 0x1 : 0x0)) << 0x3) | (-(extract<7:0>((v5264 + v5264))) & 0x7)) & 0x3f) | (-(((((v5566 == 1) ? 0x1 : 0x0) & (((~(v5405) & ~(v5409)) == 1) ? 0x1 : 0x0)) | (((~(v5537) & ~(v5541)) == 1) ? 0x1 : 0x0))) << 0x6)))
  t152 = (v5641 ^ v5637)
  t153 = (v5643 * v5637)
  t154 = (v5654 >> 0x3c)
  t155 = (v5682 >> 0x12)
  t156 = zext<?>(v5693)
  t157 = (v5686 >> (zext<64>(extract<7:0>(v5656)) & 0x3f))
  t158 = (v5711 ^ v5709)
  t159 = (v5715 * v5709)
  t160 = (v5726 >> 0x3c)
  t161 = (v5735 >> 0x12)
  t162 = zext<?>(v5746)
  t163 = (v5739 >> (zext<64>(extract<7:0>(v5728)) & 0x3f))
  t164 = (v5696 ^ v5650)
  t165 = (v5756 * v5637)
  t166 = (v5749 ^ v5722)
  t167 = (v5767 * v5709)
  t168 = (v5763 ^ v5774)
  t169 = (v5787 ^ v5785)
  t170 = (v5789 * v5785)
  t171 = (v5800 >> 0x3c)
  t172 = (v5809 >> 0x12)
  t173 = zext<?>(v5824)
  t174 = (v5817 >> (zext<64>(extract<7:0>(v5802)) & 0x3f))
  t175 = (v5834 ^ v5778)
  t176 = (v5827 ^ v5796)
  t177 = (v5856 * v5785)
  t178 = (v5863 ^ v5774)
  t179 = (v5874 ^ v5867)
  t180 = (v5876 | v5843)
  t181 = concat(0x0, ((v5926 == 1) ? 0x1 : 0x0))
  t182 = (v5932 ^ v5930)
  t183 = (v5934 * v5930)
  t184 = (v5945 >> 0x3c)
  t185 = (v5954 >> 0x12)
  t186 = zext<?>(v5965)
  t187 = (v5958 >> (zext<64>(extract<7:0>(v5947)) & 0x3f))
  t188 = (v5968 ^ v5941)
  t189 = (v5975 * v5930)
  t190 = (v5982 ^ v5774)
  t191 = (v5993 ^ v5986)
  t192 = concat(0x0, ((v6000 == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v6017)
  t194 = (v5906 * v6018)
  t195 = (v6025 + v5896)
  t196 = (v6109 * v5035)
  t197 = (v6117 + v6142)
  t198 = (v6169 * v6029)
  t199 = (v6185 + v6142)
  t200 = concat(extract<63:8>(v7141), (v4492 & extract<7:0>(v3198)))
  t201 = zext<?>(v7158)
  t202 = (v7226 ^ v7224)
  t203 = (v7228 * v7224)
  t204 = (v7239 >> 0x3c)
  t205 = (v7248 >> 0x12)
  t206 = zext<?>(v7261)
  t207 = (v7254 >> (zext<64>(extract<7:0>(v7241)) & 0x3f))
  t208 = (v7264 ^ v7235)
  t209 = (v7271 * v7224)
  t210 = (v7278 ^ v5774)
  t211 = (v7360 + v7352)
  t212 = (v7374 ^ v7370)
  t213 = (v7376 * v7370)
  t214 = (v7387 >> 0x3c)
  t215 = (v7396 >> 0x12)
  t216 = zext<?>(v7407)
  t217 = (v7400 >> (zext<64>(extract<7:0>(v7389)) & 0x3f))
  t218 = (v7410 ^ v7383)
  t219 = (v7417 * v7370)
  t220 = (v7430 ^ v7428)
  t221 = (v7432 * v7428)
  t222 = (v7443 >> 0x3c)
  t223 = (v7452 >> 0x12)
  t224 = zext<?>(v7463)
  t225 = (v7456 >> (zext<64>(extract<7:0>(v7445)) & 0x3f))
  t226 = (v7466 ^ v7439)
  t227 = (v7473 * v7428)
  t228 = (v7424 ^ v7480)
  t229 = concat(0x0, ((v7530 == 1) ? 0x1 : 0x0))
  t230 = (v7536 ^ v7534)
  t231 = (v7538 * v7534)
  t232 = (v7549 >> 0x3c)
  t233 = (v7558 >> 0x12)
  t234 = zext<?>(v7569)
  t235 = (v7562 >> (zext<64>(extract<7:0>(v7551)) & 0x3f))
  t236 = (v7572 ^ v7545)
  t237 = (v7586 * v7534)
  t238 = (v7593 ^ v7480)
  t239 = concat(0x0, ((v7619 == 1) ? 0x1 : 0x0))
  t240 = (v7625 ^ v7623)
  t241 = (v7627 * v7623)
  t242 = (v7638 >> 0x3c)
  t243 = (v7647 >> 0x12)
  t244 = zext<?>(v7658)
  t245 = (v7651 >> (zext<64>(extract<7:0>(v7640)) & 0x3f))
  t246 = (v7661 ^ v7634)
  t247 = (v7685 * v7623)
  t248 = (v7692 ^ v7480)
  t249 = concat(0x0, ((v7711 == 1) ? 0x1 : 0x0))
  t250 = zext<?>(v7717)
  t251 = (v7729 ^ v7727)
  t252 = (v7731 * v7727)
  t253 = (v7742 >> 0x3c)
  t254 = (v7751 >> 0x12)
  t255 = zext<?>(v7762)
  t256 = (v7755 >> (zext<64>(extract<7:0>(v7744)) & 0x3f))
  t257 = (v7765 ^ v7738)
  t258 = (v7781 * v7727)
  t259 = (v7788 ^ v7480)
  t260 = (v7856 + v7848)
  t261 = (v7952 + v7960)
  t262 = (v7962 + v7964)
  t263 = (v8046 * v7960)
  t264 = (v8048 + v7968)
  t265 = (v8098 + v8090)
  t266 = (v8108 * v7960)
  t267 = (v7968 + v8114)
  t268 = (v8110 + v7968)
  t269 = (v8272 - v8114)
  t270 = -(v8114)
  t271 = (v8469 | v5876)
  t272 = (v8471 | v5836)
  t273 = concat(0x7fff001ff1, ((v8483 == 0) ? 0x1 : 0x0))
  t274 = concat(0x7fff001ff1, (((v8483 == 0) ? 0x1 : 0x0) | 0x1))
  t275 = zext<?>(v8532)
  t276 = (v8546 * v8461)
  t277 = (v8559 + v8553)
  t278 = (v7968 + v2944)
  t279 = (v8679 + v8677)
  t280 = (v8681 + v8669)
  t281 = (v9137 ^ v9133)
  t282 = (v9139 * v9133)
  t283 = (v9150 >> 0x3c)
  t284 = (v9159 >> 0x12)
  t285 = zext<?>(v9172)
  t286 = (v9165 >> (zext<64>(extract<7:0>(v9152)) & 0x3f))
  t287 = (v9135 ^ v9188)
  t288 = (v9190 * v9188)
  t289 = (v9201 >> 0x3c)
  t290 = (v9210 >> 0x12)
  t291 = zext<?>(v9221)
  t292 = (v9214 >> (zext<64>(extract<7:0>(v9203)) & 0x3f))
  t293 = zext<?>(v9231)
  t294 = zext<?>(v9239)
  t295 = zext<?>(v9244)
  t296 = zext<?>(v9252)
  t297 = zext<?>(v9257)
  t298 = concat(extract<63:8>(v9258), (extract<7:0>(v9257) ^ 0xfb))
  t299 = concat(extract<63:8>(v9258), ((extract<7:0>(v9257) ^ 0xfb) + 0xca))
  t300 = zext<?>(v9284)
  t301 = (v9470 - v9472)
  t302 = (v9474 + v9482)
  t303 = (v9675 + v7792)
  t304 = extract<63:56>(v2048)
  t305 = extract<55:48>(v2048)
  t306 = extract<47:40>(v2048)
  t307 = extract<39:32>(v2048)
  t308 = extract<31:24>(v2048)
  t309 = extract<23:16>(v2048)
  t310 = extract<15:8>(v2048)
  t311 = extract<63:56>(v2050)
  t312 = extract<55:48>(v2050)
  t313 = extract<47:40>(v2050)
  t314 = extract<39:32>(v2050)
  t315 = extract<31:24>(v2050)
  t316 = extract<23:16>(v2050)
  t317 = extract<15:8>(v2050)
  t318 = extract<63:56>(v2054)
  t319 = extract<55:48>(v2054)
  t320 = extract<47:40>(v2054)
  t321 = extract<39:32>(v2054)
  t322 = extract<31:24>(v2054)
  t323 = extract<23:16>(v2054)
  t324 = extract<15:8>(v2054)
  t325 = extract<63:56>(v2058)
  t326 = extract<55:48>(v2058)
  t327 = extract<47:40>(v2058)
  t328 = extract<39:32>(v2058)
  t329 = extract<31:24>(v2058)
  t330 = extract<23:16>(v2058)
  t331 = extract<15:8>(v2058)
  t332 = extract<63:56>(v2056)
  t333 = extract<55:48>(v2056)
  t334 = extract<47:40>(v2056)
  t335 = extract<39:32>(v2056)
  t336 = extract<31:24>(v2056)
  t337 = extract<23:16>(v2056)
  t338 = extract<15:8>(v2056)
  t339 = extract<63:56>(v2051)
  t340 = extract<55:48>(v2051)
  t341 = extract<47:40>(v2051)
  t342 = extract<39:32>(v2051)
  t343 = extract<31:24>(v2051)
  t344 = extract<23:16>(v2051)
  t345 = extract<15:8>(v2051)
  t346 = extract<63:56>(v2053)
  t347 = extract<55:48>(v2053)
  t348 = extract<47:40>(v2053)
  t349 = extract<39:32>(v2053)
  t350 = extract<31:24>(v2053)
  t351 = extract<23:16>(v2053)
  t352 = extract<15:8>(v2053)
  t353 = extract<63:56>(v2055)
  t354 = extract<55:48>(v2055)
  t355 = extract<47:40>(v2055)
  t356 = extract<39:32>(v2055)
  t357 = extract<31:24>(v2055)
  t358 = extract<23:16>(v2055)
  t359 = extract<15:8>(v2055)
  t360 = extract<63:56>(v2057)
  t361 = extract<55:48>(v2057)
  t362 = extract<47:40>(v2057)
  t363 = extract<39:32>(v2057)
  t364 = extract<31:24>(v2057)
  t365 = extract<23:16>(v2057)
  t366 = extract<15:8>(v2057)
  t367 = extract<63:56>(v2403)
  t368 = extract<55:48>(v2403)
  t369 = extract<47:40>(v2403)
  t370 = extract<39:32>(v2403)
  t371 = extract<31:24>(v2403)
  t372 = extract<23:16>(v2403)
  t373 = extract<15:8>(v2403)
  t374 = extract<63:56>(v2059)
  t375 = extract<55:48>(v2059)
  t376 = extract<47:40>(v2059)
  t377 = extract<39:32>(v2059)
  t378 = extract<31:24>(v2059)
  t379 = extract<23:16>(v2059)
  t380 = extract<15:8>(v2059)
  t381 = extract<63:56>(v2049)
  t382 = extract<55:48>(v2049)
  t383 = extract<47:40>(v2049)
  t384 = extract<39:32>(v2049)
  t385 = extract<31:24>(v2049)
  t386 = extract<23:16>(v2049)
  t387 = extract<15:8>(v2049)
  t388 = extract<63:56>(v2805)
  t389 = extract<55:48>(v2805)
  t390 = extract<47:40>(v2805)
  t391 = extract<39:32>(v2805)
  t392 = extract<31:24>(v2805)
  t393 = extract<23:16>(v2805)
  t394 = extract<15:8>(v2805)
  t395 = extract<63:56>(v2818)
  t396 = extract<55:48>(v2818)
  t397 = extract<47:40>(v2818)
  t398 = extract<39:32>(v2818)
  t399 = extract<31:24>(v2818)
  t400 = extract<23:16>(v2818)
  t401 = extract<15:8>(v2818)
  t402 = extract<63:56>(v2961)
  t403 = extract<55:48>(v2961)
  t404 = extract<47:40>(v2961)
  t405 = extract<39:32>(v2961)
  t406 = extract<31:24>(v2961)
  t407 = extract<23:16>(v2961)
  t408 = extract<15:8>(v2961)
  t409 = extract<63:56>(v2987)
  t410 = extract<55:48>(v2987)
  t411 = extract<47:40>(v2987)
  t412 = extract<39:32>(v2987)
  t413 = extract<31:24>(v2987)
  t414 = extract<23:16>(v2987)
  t415 = extract<15:8>(v2987)
  t416 = extract<63:56>(v3000)
  t417 = extract<55:48>(v3000)
  t418 = extract<47:40>(v3000)
  t419 = extract<39:32>(v3000)
  t420 = extract<31:24>(v3000)
  t421 = extract<23:16>(v3000)
  t422 = extract<15:8>(v3000)
  t423 = extract<63:56>(v3026)
  t424 = extract<55:48>(v3026)
  t425 = extract<47:40>(v3026)
  t426 = extract<39:32>(v3026)
  t427 = extract<31:24>(v3026)
  t428 = extract<23:16>(v3026)
  t429 = extract<15:8>(v3026)
  t430 = extract<31:24>(v2944)
  t431 = extract<23:16>(v2944)
  t432 = extract<15:8>(v2944)
  t433 = extract<7:0>(v2944)
  t434 = extract<31:0>(v2944)
  t435 = extract<63:56>(v2944)
  t436 = extract<55:48>(v2944)
  t437 = extract<47:40>(v2944)
  t438 = extract<39:32>(v2944)
  t439 = (extract<31:0>(v3000) >> 0x1f)
  t440 = extract<63:56>(v3206)
  t441 = extract<55:48>(v3206)
  t442 = extract<47:40>(v3206)
  t443 = extract<39:32>(v3206)
  t444 = extract<31:24>(v3198)
  t445 = extract<23:16>(v3198)
  t446 = extract<15:8>(v3198)
  t447 = extract<63:56>(v3640)
  t448 = extract<55:48>(v3640)
  t449 = extract<47:40>(v3640)
  t450 = extract<39:32>(v3640)
  t451 = extract<31:24>(v3640)
  t452 = extract<23:16>(v3640)
  t453 = extract<15:8>(v3640)
  t454 = extract<31:0>(v4057)
  t455 = extract<31:0>(v4119)
  t456 = extract<31:0>(v4188)
  t457 = extract<31:0>(v4279)
  t458 = extract<31:0>(v4355)
  t459 = (((extract<7:0>(v4057) ^ (((v4440 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4057) ^ extract<7:0>(v4048)) & (extract<7:0>(v4057) ^ 0x3b)) ^ extract<7:0>(v4048))))) & (extract<7:0>(v4057) ^ 0x3b)) ^ (((v4440 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4057) ^ extract<7:0>(v4048)) & (extract<7:0>(v4057) ^ 0x3b)) ^ extract<7:0>(v4048)))))
  t460 = zext<?>(v4492)
  t461 = extract<63:56>(v4500)
  t462 = extract<55:48>(v4500)
  t463 = extract<47:40>(v4500)
  t464 = extract<39:32>(v4500)
  t465 = extract<31:24>(v4493)
  t466 = extract<23:16>(v4493)
  t467 = extract<15:8>(v4493)
  t468 = extract<63:56>(v4802)
  t469 = extract<55:48>(v4802)
  t470 = extract<47:40>(v4802)
  t471 = extract<39:32>(v4802)
  t472 = extract<31:24>(v4802)
  t473 = extract<23:16>(v4802)
  t474 = extract<15:8>(v4802)
  t475 = extract<31:0>(v4861)
  t476 = (v4904 - 0x24)
  t477 = (v4868 + zext<?>(v4913))
  t478 = (~(v4492) | ~(extract<7:0>(v3198)))
  t479 = zext<?>(v5030)
  t480 = (v5031 & 0x1)
  t481 = extract<63:56>(v5035)
  t482 = extract<55:48>(v5035)
  t483 = extract<47:40>(v5035)
  t484 = extract<39:32>(v5035)
  t485 = extract<31:24>(v5034)
  t486 = extract<23:16>(v5034)
  t487 = extract<15:8>(v5034)
  t488 = -(v5156)
  t489 = (v5173 - v5156)
  t490 = ((extract<31:0>(v5213) + v5189) + zext<?>(v5217))
  t491 = extract<31:0>(v5124)
  t492 = extract<31:0>((v5264 + v5264))
  t493 = extract<31:0>(v5339)
  t494 = (-(extract<7:0>((v5264 + v5264))) & 0x7)
  t495 = extract<31:0>(v5413)
  t496 = extract<31:0>(v5432)
  t497 = (-((((~(v5405) & ~(v5409)) == 1) ? 0x1 : 0x0)) & 0x7)
  t498 = extract<31:0>(v5656)
  t499 = extract<31:0>(v5728)
  t500 = extract<31:0>(v5802)
  t501 = extract<63:56>(v5836)
  t502 = extract<55:48>(v5836)
  t503 = extract<47:40>(v5836)
  t504 = extract<39:32>(v5836)
  t505 = extract<31:24>(v5836)
  t506 = extract<23:16>(v5836)
  t507 = extract<15:8>(v5836)
  t508 = extract<63:56>(v5876)
  t509 = extract<55:48>(v5876)
  t510 = extract<47:40>(v5876)
  t511 = extract<39:32>(v5876)
  t512 = extract<31:24>(v5876)
  t513 = extract<23:16>(v5876)
  t514 = extract<15:8>(v5876)
  t515 = extract<31:0>(v5947)
  t516 = extract<63:56>(v5995)
  t517 = extract<55:48>(v5995)
  t518 = extract<47:40>(v5995)
  t519 = extract<39:32>(v5995)
  t520 = extract<31:24>(v5995)
  t521 = extract<23:16>(v5995)
  t522 = extract<15:8>(v5995)
  t523 = (extract<31:0>(v6015) & extract<31:0>(v5928))
  t524 = extract<63:56>(v6018)
  t525 = extract<55:48>(v6018)
  t526 = extract<47:40>(v6018)
  t527 = extract<39:32>(v6018)
  t528 = extract<31:24>(v6017)
  t529 = extract<23:16>(v6017)
  t530 = extract<15:8>(v6017)
  t531 = (v4492 & extract<7:0>(v3198))
  t532 = zext<?>(v7157)
  t533 = extract<31:0>(v7241)
  t534 = extract<31:0>(v7389)
  t535 = extract<31:0>(v7445)
  t536 = (v7508 - v7515)
  t537 = extract<31:0>(v7551)
  t538 = (v7597 - v7604)
  t539 = extract<31:0>(v7640)
  t540 = (v7696 - v7703)
  t541 = (extract<31:0>(v7715) & extract<31:0>(v7621))
  t542 = extract<31:0>(v7744)
  t543 = extract<63:56>(v7792)
  t544 = extract<55:48>(v7792)
  t545 = extract<47:40>(v7792)
  t546 = extract<39:32>(v7792)
  t547 = extract<31:24>(v7792)
  t548 = extract<23:16>(v7792)
  t549 = extract<15:8>(v7792)
  t550 = extract<63:56>(v8436)
  t551 = extract<55:48>(v8436)
  t552 = extract<47:40>(v8436)
  t553 = extract<39:32>(v8436)
  t554 = extract<31:24>(v8436)
  t555 = extract<23:16>(v8436)
  t556 = extract<15:8>(v8436)
  t557 = (((v8483 == 0) ? 0x1 : 0x0) | 0x1)
  t558 = zext<?>(v8531)
  t559 = extract<63:56>(v8567)
  t560 = extract<55:48>(v8567)
  t561 = extract<47:40>(v8567)
  t562 = extract<39:32>(v8567)
  t563 = extract<31:24>(v8567)
  t564 = extract<23:16>(v8567)
  t565 = extract<15:8>(v8567)
  t566 = extract<31:0>(v9152)
  t567 = extract<31:0>(v9203)
  t568 = (extract<31:0>(v9146) ^ extract<31:0>(v9175))
  t569 = (0x24acbb45 * v9231)
  t570 = (extract<31:0>(v9197) ^ extract<31:0>(v9224))
  t571 = (0xaa6a249d * v9244)
  t572 = (v9252 ^ v9239)
  t573 = extract<31:0>(v9272)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411ce9ea: mov rax, qword ptr [r12]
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

    // 0x14104cf19: add rcx, rsi
    rcx = v2928;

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

    // 0x14104cfc2: add rcx, rsi
    rcx = v3081;

    // 0x14104cfe0: mov rdx, rax
    rdx = v2883;

    // 0x14104cffa: add rcx, rsi
    rcx = v3143;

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

    // 0x14104d086: imul rdx, rsi
    rdx = v3277;

    // 0x14104d08a: mov rdi, rsi
    rdi = v3319;

    // 0x14104d08d: add rcx, rdx
    rcx = t6;

    // 0x14104d0bc: imul rsi, r14
    rsi = t7;

    // 0x14104d0c3: sub rdx, rsi
    rdx = t8;

    // 0x14104d0c9: add rcx, rsi
    rcx = t9;

    // 0x14104d0cc: imul rdx, rdi
    rdx = v3389;

    // 0x14104d0d0: mov rbx, rdi
    rbx = v3325;

    // 0x14104d0d7: add rcx, rdx
    rcx = t10;

    // 0x14104d0f5: mov rcx, r15
    rcx = v3210;

    // 0x14104d129: imul rsi, r14
    rsi = t11;

    // 0x14104d131: add rdi, rsi
    rdi = t12;

    // 0x14104d138: mov rdx, rax
    rdx = v2883;

    // 0x14104d13e: sub rdx, rdi
    rdx = v3555;

    // 0x14104d151: add rcx, rdi
    rcx = v3581;

    // 0x14104d158: add rcx, rsi
    rcx = v3589;

    // 0x14104d168: sub rdx, r9
    rdx = t13;

    // 0x14104d175: add rsi, rdx
    rsi = t14;

    // 0x14104d17c: add rsi, r9
    rsi = v2944;

    // 0x14104d19a: mov rdx, rax
    rdx = v2883;

    // 0x14104d1b4: add rcx, rsi
    rcx = v3694;

    // 0x14104d1e0: mov rdx, rax
    rdx = v2883;

    // 0x14104d1fe: add rcx, rsi
    rcx = v3780;

    // 0x14104d22a: mov rdx, rax
    rdx = v2883;

    // 0x14104d248: add rcx, rsi
    rcx = v3855;

    // 0x14104d288: imul rsi, r14
    rsi = t15;

    // 0x14104d28c: sub rdx, rsi
    rdx = t16;

    // 0x14104d292: add rcx, rsi
    rcx = t17;

    // 0x14104d295: imul rdx, rbx
    rdx = v3941;

    // 0x14104d299: add rcx, rdx
    rcx = t18;

    // 0x14104d2d9: lea rax, [r9 + 3]
    rax = t19;

    // 0x14104d2dd: shr rax, 0x3f
    rax = t20;

    // 0x14104d2e1: mov rbx, r9
    rbx = v2944;

    // 0x14104d2e4: shr rbx, 0x3f
    rbx = t21;

    // 0x14104d2e8: mov r14d, ebx
    r14 = t22;

    // 0x14104d2eb: xor r14b, al
    r14 = t23;

    // 0x14104d2ee: mov edx, ebx
    rdx = t24;

    // 0x14104d2f0: xor dl, r10b
    rdx = t25;

    // 0x14104d2f6: and r14b, dl
    r14 = t26;

    // 0x14104d2f9: xor r14b, al
    r14 = t27;

    // 0x14104d306: mov r11, r9
    r11 = v2944;

    // 0x14104d309: xor r11, rax
    r11 = t28;

    // 0x14104d30c: imul r11, rax
    r11 = t29;

    // 0x14104d310: mov rax, r11
    rax = v4113;

    // 0x14104d313: shr rax, 0x3c
    rax = t30;

    // 0x14104d322: mov rsi, r11
    rsi = v4113;

    // 0x14104d327: shr rsi, cl
    rsi = t31;

    // 0x14104d32a: mov ecx, eax
    rcx = t32;

    // 0x14104d32c: shr rsi, cl
    rsi = t33;

    // 0x14104d32f: xor rsi, r11
    rsi = t34;

    // 0x14104d33c: mov r15, r9
    r15 = v2944;

    // 0x14104d33f: xor r15, r11
    r15 = t35;

    // 0x14104d342: imul r15, r11
    r15 = t36;

    // 0x14104d346: mov rax, r15
    rax = v4182;

    // 0x14104d349: shr rax, 0x3c
    rax = t37;

    // 0x14104d354: mov r12, r15
    r12 = v4182;

    // 0x14104d359: shr r12, cl
    r12 = t38;

    // 0x14104d35c: mov ecx, eax
    rcx = t39;

    // 0x14104d35e: shr r12, cl
    r12 = t40;

    // 0x14104d36b: imul rsi, rax
    rsi = t41;

    // 0x14104d36f: xor r12, r15
    r12 = t42;

    // 0x14104d372: imul r12, r11
    r12 = t43;

    // 0x14104d376: xor rsi, r12
    rsi = t44;

    // 0x14104d383: mov rax, r9
    rax = v2944;

    // 0x14104d38d: xor rax, r11
    rax = t45;

    // 0x14104d390: imul rax, r11
    rax = t46;

    // 0x14104d394: mov r15, rax
    r15 = v4273;

    // 0x14104d397: shr r15, 0x3c
    r15 = t47;

    // 0x14104d39b: mov rdx, rax
    rdx = v4273;

    // 0x14104d3a4: shr rdx, cl
    rdx = t48;

    // 0x14104d3a7: mov ecx, r15d
    rcx = t49;

    // 0x14104d3aa: shr rdx, cl
    rdx = t50;

    // 0x14104d3b7: xor r15, rsi
    r15 = t51;

    // 0x14104d3ba: xor rdx, rax
    rdx = t52;

    // 0x14104d3bd: imul rdx, r11
    rdx = t53;

    // 0x14104d3c1: xor rdx, r12
    rdx = t54;

    // 0x14104d3ce: mov rax, r9
    rax = v2944;

    // 0x14104d3d1: xor rax, rsi
    rax = t55;

    // 0x14104d3d4: imul rax, rsi
    rax = t56;

    // 0x14104d3d8: mov r9, rax
    r9 = v4349;

    // 0x14104d3db: shr r9, 0x3c
    r9 = t57;

    // 0x14104d3df: mov r11, rax
    r11 = v4349;

    // 0x14104d3e4: shr r11, cl
    r11 = t58;

    // 0x14104d3e7: mov ecx, r9d
    rcx = t59;

    // 0x14104d3ea: shr r11, cl
    r11 = t60;

    // 0x14104d3f7: xor rcx, rdx
    rcx = t61;

    // 0x14104d3fa: or rcx, r15
    rcx = t62;

    // 0x14104d3fd: xor r11, rax
    r11 = t63;

    // 0x14104d400: imul r11, rsi
    r11 = t64;

    // 0x14104d404: xor r11, r12
    r11 = t65;

    // 0x14104d411: xor rdx, r11
    rdx = t66;

    // 0x14104d421: or rdx, rcx
    rdx = t67;

    // 0x14104d424: setne cl
    rcx = t68;

    // 0x14104d437: not r14b
    r14 = t69;

    // 0x14104d43a: and cl, r14b
    rcx = t70;

    // 0x14104d43d: xor bl, cl
    rbx = t71;

    // 0x14104d43f: and bl, byte ptr [rbp - 0x78]
    rbx = t72;

    // 0x14104d442: xor bl, cl
    rbx = t73;

    // 0x14104d444: movzx ecx, bl
    rcx = t74;

    // 0x14104d447: imul r13, rcx
    r13 = t75;

    // 0x14104d44b: mov r9, rcx
    r9 = v4494;

    // 0x14104d44e: add rdx, r13
    rdx = t76;

    // 0x14104d451: mov r15, qword ptr [rbp - 0x18]
    r15 = v3206;

    // 0x14104d455: imul rdx, r15
    rdx = t77;

    // 0x14104d460: mov rcx, r11
    rcx = v4516;

    // 0x14104d463: mov r8, qword ptr [rbp - 0x90]
    r8 = v2948;

    // 0x14104d470: sub rcx, rdx
    rcx = t78;

    // 0x14104d47d: add rsi, rcx
    rsi = t79;

    // 0x14104d480: imul rsi, qword ptr [rbp - 0x10]
    rsi = v4548;

    // 0x14104d488: add rax, rdx
    rax = t80;

    // 0x14104d48b: add rax, rsi
    rax = t81;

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

    // 0x14104d535: mov rax, r14
    rax = v4742;

    // 0x14104d53b: mov r10, qword ptr [rbp - 0x48]
    r10 = v3218;

    // 0x14104d542: sub rax, rcx
    rax = v4768;

    // 0x14104d545: add rcx, r11
    rcx = v4516;

    // 0x14104d548: mov rdi, r11
    rdi = v4516;

    // 0x14104d55e: imul r8, qword ptr [rbp - 0x88]
    r8 = t86;

    // 0x14104d570: mov rax, r8
    rax = v4802;

    // 0x14104d573: and rax, r13
    rax = t87;

    // 0x14104d576: lea rcx, [rsi + r8]
    rcx = v4802;

    // 0x14104d57a: and rcx, r13
    rcx = t88;

    // 0x14104d57d: mov rdx, rsi
    rdx = v4798;

    // 0x14104d580: mov r11, rsi
    r11 = v4798;

    // 0x14104d58e: mov r9, r8
    r9 = v4802;

    // 0x14104d595: shr r9, 0x21
    r9 = t89;

    // 0x14104d599: add edx, r9d
    rdx = t90;

    // 0x14104d5a5: lea rax, [r11 + r8]
    rax = v4802;

    // 0x14104d5a9: add rax, 0x24
    rax = t91;

    // 0x14104d5ad: and rax, r13
    rax = t92;

    // 0x14104d5b4: adc esi, edx
    rsi = t93;

    // 0x14104d5b6: shl rsi, 0x21
    rsi = t94;

    // 0x14104d5ba: sub rax, rdi
    rax = t95;

    // 0x14104d5bd: add rax, rsi
    rax = t96;

    // 0x14104d5ca: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2833;

    // 0x14104d5d1: mov rcx, r10
    rcx = v4766;

    // 0x14104d5f2: mov edx, r15d
    rdx = t2;

    // 0x14104d5f5: not dl
    rdx = t97;

    // 0x14104d5f7: mov esi, ebx
    rsi = t74;

    // 0x14104d5f9: not sil
    rsi = t98;

    // 0x14104d5fc: or sil, dl
    rsi = t99;

    // 0x14104d5ff: mov rdx, r8
    rdx = v4964;

    // 0x14104d602: mov r11, qword ptr [rbp - 0x30]
    r11 = v2987;

    // 0x14104d606: sub rdx, r11
    rdx = t100;

    // 0x14104d609: movzx esi, sil
    rsi = t101;

    // 0x14104d60d: and esi, 1
    rsi = t102;

    // 0x14104d614: imul rcx, rsi
    rcx = t103;

    // 0x14104d618: add rcx, rdx
    rcx = t104;

    // 0x14104d628: mov rsi, r10
    rsi = v4766;

    // 0x14104d62b: sub rsi, r11
    rsi = t105;

    // 0x14104d62e: add rsi, rdx
    rsi = t106;

    // 0x14104d635: lea rdx, [rcx + r11]
    rdx = v5020;

    // 0x14104d639: sub rsi, rcx
    rsi = v5084;

    // 0x14104d646: add rcx, rsi
    rcx = t107;

    // 0x14104d649: mov r8, qword ptr [rbp - 0x20]
    r8 = v3267;

    // 0x14104d658: mov bl, byte ptr [rax + rdi]
    rbx = t108;

    // 0x14104d667: mov rax, rsi
    rax = v5130;

    // 0x14104d66d: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4802;

    // 0x14104d671: lea rcx, [rsi + rdx]
    rcx = v5152;

    // 0x14104d675: and rcx, r13
    rcx = t109;

    // 0x14104d678: lea r11, [rsi + rdx]
    r11 = v5152;

    // 0x14104d67c: add r11, 0x24
    r11 = t110;

    // 0x14104d680: and r11, r13
    r11 = t111;

    // 0x14104d683: mov rdx, rsi
    rdx = v5130;

    // 0x14104d68a: add edx, r9d
    rdx = t112;

    // 0x14104d692: seta sil
    rsi = t113;

    // 0x14104d699: adc esi, edx
    rsi = t114;

    // 0x14104d69b: shl rsi, 0x21
    rsi = t115;

    // 0x14104d69f: sub r11, rdi
    r11 = t116;

    // 0x14104d6a2: add r11, rsi
    r11 = t117;

    // 0x14104d6b7: mov esi, ebx
    rsi = t118;

    // 0x14104d6b9: and sil, al
    rsi = t119;

    // 0x14104d6bc: lea r10d, [rbx + rax]
    r10 = t120;

    // 0x14104d6c0: mov r12, rax
    r12 = v5257;

    // 0x14104d6c3: mov r15d, r10d
    r15 = t120;

    // 0x14104d6c6: lea eax, [rsi + rsi]
    rax = t121;

    // 0x14104d6c9: sub r10b, al
    r10 = t122;

    // 0x14104d6cc: mov eax, ebx
    rax = t123;

    // 0x14104d6ce: shr al, 2
    rax = t124;

    // 0x14104d6df: mov eax, ebx
    rax = t125;

    // 0x14104d6e1: and al, 7
    rax = t126;

    // 0x14104d6e3: and r15b, 7
    r15 = t127;

    // 0x14104d6e7: mov edi, ebx
    rdi = t128;

    // 0x14104d6e9: shr dil, 3
    rdi = t129;

    // 0x14104d6ed: mov ecx, edi
    rcx = t130;

    // 0x14104d6ef: and cl, 7
    rcx = t131;

    // 0x14104d6f5: mov r8, r12
    r8 = v5274;

    // 0x14104d6ff: add dil, dl
    rdi = t129;

    // 0x14104d709: and r10b, 7
    r10 = t132;

    // 0x14104d710: seta r15b
    r15 = t133;

    // 0x14104d714: add dil, r12b
    rdi = t129;

    // 0x14104d717: mov eax, edi
    rax = t134;

    // 0x14104d719: sub dil, r9b
    rdi = t129;

    // 0x14104d71c: sub dil, r15b
    rdi = t135;

    // 0x14104d71f: mov r13d, edi
    r13 = t136;

    // 0x14104d722: shl dil, 3
    rdi = t137;

    // 0x14104d726: or dil, r10b
    rdi = t138;

    // 0x14104d729: and al, 7
    rax = t139;

    // 0x14104d72b: and r13b, 7
    r13 = t140;

    // 0x14104d72f: shr bl, 6
    rbx = t141;

    // 0x14104d739: shr sil, 5
    rsi = t119;

    // 0x14104d73f: seta cl
    rcx = t131;

    // 0x14104d753: seta al
    rax = t142;

    // 0x14104d756: add r9b, r15b
    r9 = t143;

    // 0x14104d759: neg r9b
    r9 = t144;

    // 0x14104d760: sete cl
    rcx = t145;

    // 0x14104d763: and cl, r15b
    rcx = t146;

    // 0x14104d766: or cl, al
    rcx = t147;

    // 0x14104d768: add cl, sil
    rcx = t147;

    // 0x14104d771: sub r10b, cl
    r10 = t148;

    // 0x14104d774: shl r10b, 6
    r10 = t149;

    // 0x14104d778: and dil, 0x3f
    rdi = t150;

    // 0x14104d77c: or dil, r10b
    rdi = t151;

    // 0x14104d789: mov rax, qword ptr [rbp - 0x40]
    rax = v4802;

    // 0x14104d78d: mov rdx, rax
    rdx = v5639;

    // 0x14104d790: xor rdx, r10
    rdx = t152;

    // 0x14104d793: imul rdx, r10
    rdx = t153;

    // 0x14104d797: mov rsi, rdx
    rsi = v5650;

    // 0x14104d79a: shr rsi, 0x3c
    rsi = t154;

    // 0x14104d79e: mov r13, qword ptr [rbp - 0x28]
    r13 = v2833;

    // 0x14104d7ab: mov r9, rdx
    r9 = v5650;

    // 0x14104d7b0: shr r9, cl
    r9 = t155;

    // 0x14104d7b3: mov ecx, esi
    rcx = t156;

    // 0x14104d7b5: shr r9, cl
    r9 = t157;

    // 0x14104d7cd: mov r8, rax
    r8 = v5639;

    // 0x14104d7d0: mov r11, rax
    r11 = v5639;

    // 0x14104d7d3: xor r8, rdi
    r8 = t158;

    // 0x14104d7d6: imul r8, rdi
    r8 = t159;

    // 0x14104d7da: mov rsi, r8
    rsi = v5722;

    // 0x14104d7dd: shr rsi, 0x3c
    rsi = t160;

    // 0x14104d7e1: mov rax, r8
    rax = v5722;

    // 0x14104d7e6: shr rax, cl
    rax = t161;

    // 0x14104d7e9: mov ecx, esi
    rcx = t162;

    // 0x14104d7eb: shr rax, cl
    rax = t163;

    // 0x14104d7ee: xor r9, rdx
    r9 = t164;

    // 0x14104d7f1: imul r9, r10
    r9 = t165;

    // 0x14104d7f5: xor rax, r8
    rax = t166;

    // 0x14104d7f8: imul rax, rdi
    rax = t167;

    // 0x14104d7fc: xor r9, rax
    r9 = t168;

    // 0x14104d809: mov rdi, r11
    rdi = v5713;

    // 0x14104d80c: xor rdi, rdx
    rdi = t169;

    // 0x14104d80f: imul rdi, rdx
    rdi = t170;

    // 0x14104d813: mov rsi, rdi
    rsi = v5796;

    // 0x14104d816: shr rsi, 0x3c
    rsi = t171;

    // 0x14104d81a: mov r8, rdi
    r8 = v5796;

    // 0x14104d822: shr r8, cl
    r8 = t172;

    // 0x14104d825: mov ecx, esi
    rcx = t173;

    // 0x14104d827: shr r8, cl
    r8 = t174;

    // 0x14104d834: xor rcx, r9
    rcx = t175;

    // 0x14104d837: mov rsi, rcx
    rsi = v5836;

    // 0x14104d841: xor r8, rdi
    r8 = t176;

    // 0x14104d844: imul r8, rdx
    r8 = t177;

    // 0x14104d848: xor r8, rax
    r8 = t178;

    // 0x14104d855: xor rcx, r8
    rcx = t179;

    // 0x14104d869: mov r10, qword ptr [rbp - 0x68]
    r10 = v4966;

    // 0x14104d872: or rcx, rsi
    rcx = t180;

    // 0x14104d875: sete dl
    rdx = t181;

    // 0x14104d882: mov r8, r11
    r8 = v5713;

    // 0x14104d885: xor r8, rdi
    r8 = t182;

    // 0x14104d888: imul r8, rdi
    r8 = t183;

    // 0x14104d88c: mov rsi, r8
    rsi = v5941;

    // 0x14104d88f: shr rsi, 0x3c
    rsi = t184;

    // 0x14104d893: mov r9, r8
    r9 = v5941;

    // 0x14104d898: shr r9, cl
    r9 = t185;

    // 0x14104d89b: mov ecx, esi
    rcx = t186;

    // 0x14104d89d: shr r9, cl
    r9 = t187;

    // 0x14104d8a0: xor r9, r8
    r9 = t188;

    // 0x14104d8a3: imul r9, rdi
    r9 = t189;

    // 0x14104d8a7: xor r9, rax
    r9 = t190;

    // 0x14104d8b4: xor rcx, r9
    rcx = t191;

    // 0x14104d8c3: sete cl
    rcx = t192;

    // 0x14104d8c6: and ecx, edx
    rcx = t193;

    // 0x14104d8c8: imul r14, rcx
    r14 = t194;

    // 0x14104d8cc: mov r11, rcx
    r11 = v6018;

    // 0x14104d8d3: add r14, r15
    r14 = t195;

    // 0x14104d8e0: mov r15, r13
    r15 = v5663;

    // 0x14104d8f3: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3267;

    // 0x14104d90c: mov rbx, r10
    rbx = v5904;

    // 0x14104d91f: imul rcx, qword ptr [rbp - 0x10]
    rcx = t196;

    // 0x14104d931: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3210;

    // 0x14104d962: add rcx, rdx
    rcx = t197;

    // 0x14104d965: imul r8, r11
    r8 = t198;

    // 0x14104d969: add r8, rdx
    r8 = t199;

    // 0x14104d96c: mov r13, qword ptr [rbp - 0x50]
    r13 = v2879;

    // 0x14104d974: sub r8, rcx
    r8 = v6189;

    // 0x14104d97b: add r10, rcx
    r10 = v6211;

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

    // 0x14104d9ce: sub rsi, rdx
    rsi = v6300;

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

    // 0x14104db99: add r15, r8
    r15 = v6761;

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

    // 0x14104dc7d: sub r14, r15
    r14 = v7105;

    // 0x14104dc92: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4500;

    // 0x14104dc99: and dl, sil
    rdx = t200;

    // 0x14104dc9c: or dl, cl
    rdx = t200;

    // 0x14104dc9e: movzx edx, dl
    rdx = t201;

    // 0x14104dcba: sub r13, rcx
    r13 = v7192;

    // 0x14104dcc1: add rcx, r13
    rcx = v7202;

    // 0x14104dcce: sub rsi, rcx
    rsi = v7214;

    // 0x14104dcdb: mov r10, qword ptr [rbp - 0x40]
    r10 = v4802;

    // 0x14104dcdf: xor r10, r9
    r10 = t202;

    // 0x14104dce2: imul r10, r9
    r10 = t203;

    // 0x14104dce6: mov rdx, r10
    rdx = v7235;

    // 0x14104dce9: shr rdx, 0x3c
    rdx = t204;

    // 0x14104dced: mov r11, r10
    r11 = v7235;

    // 0x14104dcf7: shr r11, cl
    r11 = t205;

    // 0x14104dcfa: mov ecx, edx
    rcx = t206;

    // 0x14104dcfc: shr r11, cl
    r11 = t207;

    // 0x14104dcff: xor r11, r10
    r11 = t208;

    // 0x14104dd02: imul r11, r9
    r11 = t209;

    // 0x14104dd06: xor r11, rax
    r11 = t210;

    // 0x14104dd0b: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3267;

    // 0x14104dd24: sub r11, r15
    r11 = v7282;

    // 0x14104dd27: sub r11, r14
    r11 = v7328;

    // 0x14104dd2a: sub r11, r13
    r11 = v7336;

    // 0x14104dd2d: sub r11, rsi
    r11 = v7344;

    // 0x14104dd3a: add r9, r11
    r9 = t211;

    // 0x14104dd47: mov r15, qword ptr [rbp - 0x70]
    r15 = v2961;

    // 0x14104dd4b: mov r11, r15
    r11 = v7372;

    // 0x14104dd4e: xor r11, r10
    r11 = t212;

    // 0x14104dd51: imul r11, r10
    r11 = t213;

    // 0x14104dd55: mov rdx, r11
    rdx = v7383;

    // 0x14104dd58: shr rdx, 0x3c
    rdx = t214;

    // 0x14104dd5c: mov rax, r11
    rax = v7383;

    // 0x14104dd62: shr rax, cl
    rax = t215;

    // 0x14104dd65: mov ecx, edx
    rcx = t216;

    // 0x14104dd67: shr rax, cl
    rax = t217;

    // 0x14104dd6a: xor rax, r11
    rax = t218;

    // 0x14104dd6d: imul rax, r10
    rax = t219;

    // 0x14104dd7b: mov rbx, r15
    rbx = v7372;

    // 0x14104dd7e: xor rbx, r11
    rbx = t220;

    // 0x14104dd81: imul rbx, r11
    rbx = t221;

    // 0x14104dd85: mov rdx, rbx
    rdx = v7439;

    // 0x14104dd88: shr rdx, 0x3c
    rdx = t222;

    // 0x14104dd8c: mov r10, rbx
    r10 = v7439;

    // 0x14104dd92: shr r10, cl
    r10 = t223;

    // 0x14104dd95: mov ecx, edx
    rcx = t224;

    // 0x14104dd97: shr r10, cl
    r10 = t225;

    // 0x14104dd9a: xor r10, rbx
    r10 = t226;

    // 0x14104dd9d: imul r10, r11
    r10 = t227;

    // 0x14104dda1: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6018;

    // 0x14104ddaf: xor rax, r10
    rax = t228;

    // 0x14104ddc2: sete r12b
    r12 = t229;

    // 0x14104ddd0: mov r11, r15
    r11 = v7372;

    // 0x14104ddd3: xor r11, rax
    r11 = t230;

    // 0x14104ddd6: imul r11, rax
    r11 = t231;

    // 0x14104ddda: mov rdx, r11
    rdx = v7545;

    // 0x14104dddd: shr rdx, 0x3c
    rdx = t232;

    // 0x14104dde1: mov rbx, r11
    rbx = v7545;

    // 0x14104dde7: shr rbx, cl
    rbx = t233;

    // 0x14104ddea: mov ecx, edx
    rcx = t234;

    // 0x14104ddec: shr rbx, cl
    rbx = t235;

    // 0x14104ddf2: xor rbx, r11
    rbx = t236;

    // 0x14104ddf5: imul rbx, rax
    rbx = t237;

    // 0x14104ddf9: xor rbx, r10
    rbx = t238;

    // 0x14104de0b: sete al
    rax = t239;

    // 0x14104de18: mov rdx, r15
    rdx = v7372;

    // 0x14104de1b: xor rdx, rdi
    rdx = t240;

    // 0x14104de1e: imul rdx, rdi
    rdx = t241;

    // 0x14104de22: mov r11, rdx
    r11 = v7634;

    // 0x14104de25: shr r11, 0x3c
    r11 = t242;

    // 0x14104de29: mov rbx, rdx
    rbx = v7634;

    // 0x14104de2f: shr rbx, cl
    rbx = t243;

    // 0x14104de32: mov ecx, r11d
    rcx = t244;

    // 0x14104de35: shr rbx, cl
    rbx = t245;

    // 0x14104de42: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6233;

    // 0x14104de49: mov r11, qword ptr [rbp - 0x100]
    r11 = v6342;

    // 0x14104de54: xor rbx, rdx
    rbx = t246;

    // 0x14104de57: imul rbx, rdi
    rbx = t247;

    // 0x14104de5b: xor rbx, r10
    rbx = t248;

    // 0x14104de70: sete cl
    rcx = t249;

    // 0x14104de73: and ecx, eax
    rcx = t250;

    // 0x14104de75: mov r11, rcx
    r11 = v7718;

    // 0x14104de82: mov rsi, r15
    rsi = v7372;

    // 0x14104de85: xor rsi, rax
    rsi = t251;

    // 0x14104de88: imul rsi, rax
    rsi = t252;

    // 0x14104de8c: mov rdx, rsi
    rdx = v7738;

    // 0x14104de8f: shr rdx, 0x3c
    rdx = t253;

    // 0x14104de93: mov rdi, rsi
    rdi = v7738;

    // 0x14104de99: shr rdi, cl
    rdi = t254;

    // 0x14104de9c: mov ecx, edx
    rcx = t255;

    // 0x14104de9e: shr rdi, cl
    rdi = t256;

    // 0x14104dea1: mov r15, r11
    r15 = v7725;

    // 0x14104dea7: xor rdi, rsi
    rdi = t257;

    // 0x14104deaa: imul rdi, rax
    rdi = t258;

    // 0x14104deae: xor rdi, r10
    rdi = t259;

    // 0x14104deb8: mov rax, rdi
    rax = v7792;

    // 0x14104debb: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6851;

    // 0x14104debf: sub rax, rdx
    rax = v7810;

    // 0x14104dec2: sub rax, r14
    rax = v7814;

    // 0x14104dec5: sub rax, r13
    rax = v7822;

    // 0x14104dec8: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v7313;

    // 0x14104decf: sub rax, rsi
    rax = v7830;

    // 0x14104ded2: sub rax, r9
    rax = v7840;

    // 0x14104dedf: add rcx, rax
    rcx = t260;

    // 0x14104dee2: add rdx, qword ptr [rbp - 0xc8]
    rdx = v2792;

    // 0x14104dee9: add rdx, r14
    rdx = v7866;

    // 0x14104deec: add rdx, r13
    rdx = v7874;

    // 0x14104deef: add rdx, rsi
    rdx = v7882;

    // 0x14104def2: add rdx, r9
    rdx = v7890;

    // 0x14104df06: add rdx, rcx
    rdx = v7912;

    // 0x14104df17: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2833;

    // 0x14104df1e: mov rax, qword ptr [rbp - 0x80]
    rax = v3170;

    // 0x14104df25: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2805;

    // 0x14104df2c: lea r14, [rax + rsi]
    r14 = t261;

    // 0x14104df3a: lea r9, [r14 + rdx]
    r9 = t262;

    // 0x14104df41: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6743;

    // 0x14104df49: mov rax, qword ptr [rbp - 0x68]
    rax = v6769;

    // 0x14104df4d: or rax, qword ptr [rbp - 0x60]
    rax = v7115;

    // 0x14104df5b: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4586;

    // 0x14104df65: add rdi, rdx
    rdi = v7968;

    // 0x14104df68: sub rdi, r9
    rdi = v8026;

    // 0x14104df79: imul rax, rsi
    rax = t263;

    // 0x14104df7d: add rax, rdx
    rax = t264;

    // 0x14104df80: sub rax, r9
    rax = v8052;

    // 0x14104df83: sub rax, rdi
    rax = v8060;

    // 0x14104df8f: sub r14, rcx
    r14 = v7962;

    // 0x14104df92: sub r14, rax
    r14 = v8082;

    // 0x14104df9f: add r10, r14
    r10 = t265;

    // 0x14104dfac: imul r14, rsi
    r14 = t266;

    // 0x14104dfb0: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3000;

    // 0x14104dfb7: lea r12, [rdx + rsi]
    r12 = t267;

    // 0x14104dfbb: sub r12, r9
    r12 = v8116;

    // 0x14104dfbe: add r14, rdx
    r14 = t268;

    // 0x14104dfc1: sub r14, r9
    r14 = v8126;

    // 0x14104dfc4: sub r12, rdi
    r12 = v8118;

    // 0x14104dfc7: sub r14, rdi
    r14 = v8134;

    // 0x14104dfdb: sub r12, rax
    r12 = v8142;

    // 0x14104dfde: sub r14, rax
    r14 = v8150;

    // 0x14104dfe1: add rcx, r9
    rcx = v8168;

    // 0x14104dfe4: add rcx, rax
    rcx = v8192;

    // 0x14104dfe7: mov r13, qword ptr [rbp - 0x50]
    r13 = v7300;

    // 0x14104dfef: sub r12, r10
    r12 = v8176;

    // 0x14104dff2: sub r14, r10
    r14 = v8184;

    // 0x14104dff5: add rcx, r10
    rcx = v8200;

    // 0x14104dff8: mov r11, qword ptr [rbp - 0x30]
    r11 = v7486;

    // 0x14104e000: sub r14, r12
    r14 = v8222;

    // 0x14104e003: add rcx, r12
    rcx = v8230;

    // 0x14104e00a: add rcx, r14
    rcx = v8252;

    // 0x14104e00d: mov rdi, qword ptr [rbp - 0x130]
    rdi = v2818;

    // 0x14104e014: sub rdi, rsi
    rdi = t269;

    // 0x14104e01b: mov r8, qword ptr [rbp - 0x58]
    r8 = v5130;

    // 0x14104e01f: sub r8, rsi
    r8 = t270;

    // 0x14104e022: lea rax, [rbx + rsi]
    rax = v8114;

    // 0x14104e026: sub r8, rbx
    r8 = v8288;

    // 0x14104e029: sub rdi, rbx
    rdi = v8274;

    // 0x14104e02c: mov rsi, r8
    rsi = v8298;

    // 0x14104e02f: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7984;

    // 0x14104e037: add rax, rsi
    rax = v8296;

    // 0x14104e03a: sub rdi, rsi
    rdi = v8306;

    // 0x14104e03d: sub r8, rsi
    r8 = v8298;

    // 0x14104e040: mov r10, qword ptr [rbp - 0x18]
    r10 = v7161;

    // 0x14104e044: mov rsi, r10
    rsi = v8346;

    // 0x14104e047: or rsi, r13
    rsi = v8208;

    // 0x14104e051: mov r12, r13
    r12 = v8208;

    // 0x14104e058: add rax, rsi
    rax = v8322;

    // 0x14104e05b: sub r8, rsi
    r8 = v8338;

    // 0x14104e05e: sub rdi, rsi
    rdi = v8330;

    // 0x14104e061: mov r14, r11
    r14 = v8238;

    // 0x14104e068: add rax, r8
    rax = v8374;

    // 0x14104e06b: mov rsi, rdi
    rsi = v8390;

    // 0x14104e06e: sub rsi, r8
    rsi = v8412;

    // 0x14104e071: mov r11, r15
    r11 = v7774;

    // 0x14104e078: add rsi, rax
    rsi = v8404;

    // 0x14104e07b: mov r8, rsi
    r8 = v8428;

    // 0x14104e088: mov r13, qword ptr [rbp - 0x28]
    r13 = v2833;

    // 0x14104e08f: mov rdi, qword ptr [rbp - 0x138]
    rdi = v2911;

    // 0x14104e0a6: mov rdi, qword ptr [rbp - 0x108]
    rdi = v5995;

    // 0x14104e0ad: or rdi, qword ptr [rbp - 0x110]
    rdi = t271;

    // 0x14104e0b4: or rdi, qword ptr [rbp - 0x118]
    rdi = t272;

    // 0x14104e0bb: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2673;

    // 0x14104e0c2: mov r15, qword ptr [rbp - 0x38]
    r15 = v7920;

    // 0x14104e0d1: setne cl
    rcx = t273;

    // 0x14104e0d4: or cl, byte ptr [rbp - 2]
    rcx = t274;

    // 0x14104e0d7: movzx ecx, cl
    rcx = t275;

    // 0x14104e0e1: or rcx, r11
    rcx = v8533;

    // 0x14104e0e4: imul rcx, rsi
    rcx = t276;

    // 0x14104e0f5: add rsi, rcx
    rsi = t277;

    // 0x14104e0fc: add rdx, qword ptr [rbp - 0x120]
    rdx = t278;

    // 0x14104e103: mov rcx, r11
    rcx = v8422;

    // 0x14104e106: or rcx, r14
    rcx = v8398;

    // 0x14104e10d: or rcx, r12
    rcx = v8368;

    // 0x14104e110: mov rdi, rbx
    rdi = v8316;

    // 0x14104e113: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6743;

    // 0x14104e117: or rdi, rsi
    rdi = v8623;

    // 0x14104e11a: or rdi, rcx
    rdi = v8614;

    // 0x14104e11d: or rdi, r10
    rdi = v8346;

    // 0x14104e124: add rdi, r9
    rdi = v8168;

    // 0x14104e134: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3170;

    // 0x14104e145: mov r14, qword ptr [rbp - 0x70]
    r14 = v2961;

    // 0x14104e149: add r14, r8
    r14 = t279;

    // 0x14104e14c: add r14, rdx
    r14 = t280;

    // 0x14104e14f: mov r15, rdx
    r15 = v8669;

    // 0x14104e152: mov rdx, rsi
    rdx = v8623;

    // 0x14104e159: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4586;

    // 0x14104e160: mov rsi, r11
    rsi = v8705;

    // 0x14104e177: mov r13, r11
    r13 = v8705;

    // 0x14104e184: and r10, r11
    r10 = v8731;

    // 0x14104e194: mov rsi, r13
    rsi = v8729;

    // 0x14104e1a0: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2673;

    // 0x14104e1ae: add rsi, r15
    rsi = v8697;

    // 0x14104e1b1: sub rsi, rdx
    rsi = v8811;

    // 0x14104e1c5: add rsi, r12
    rsi = v8829;

    // 0x14104e1cc: sub r14, rdx
    r14 = v8689;

    // 0x14104e1cf: sub r14, rsi
    r14 = v8856;

    // 0x14104e1d2: mov r8, qword ptr [rbp - 0x18]
    r8 = v7161;

    // 0x14104e1d6: or rcx, r8
    rcx = v8872;

    // 0x14104e1e1: add rax, rdx
    rax = v8885;

    // 0x14104e1e4: add rax, rsi
    rax = v8893;

    // 0x14104e1f4: add rdx, rcx
    rdx = v8911;

    // 0x14104e217: add rax, r15
    rax = v8944;

    // 0x14104e21f: mov rdx, rax
    rdx = v8954;

    // 0x14104e230: mov rax, qword ptr [rbp - 0x28]
    rax = v2833;

    // 0x14104e237: mov rdi, rcx
    rdi = v8975;

    // 0x14104e263: sub r15, rdx
    r15 = v8940;

    // 0x14104e270: add rsi, r15
    rsi = v9043;

    // 0x14104e273: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7115;

    // 0x14104e28e: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2974;

    // 0x14104e295: add rdi, rax
    rdi = v9079;

    // 0x14104e29e: or rsi, r8
    rsi = v9099;

    // 0x14104e2a4: mov r8, qword ptr [rbp - 0x78]
    r8 = v5274;

    // 0x14104e2ab: imul rsi, rdi
    rsi = v9089;

    // 0x14104e2b9: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4802;

    // 0x14104e2bd: mov r9, rbx
    r9 = v9135;

    // 0x14104e2c0: xor r9, r14
    r9 = t281;

    // 0x14104e2c3: imul r9, r14
    r9 = t282;

    // 0x14104e2c7: mov rdx, r9
    rdx = v9146;

    // 0x14104e2ca: shr rdx, 0x3c
    rdx = t283;

    // 0x14104e2ce: mov r10, r9
    r10 = v9146;

    // 0x14104e2d8: shr r10, cl
    r10 = t284;

    // 0x14104e2db: mov ecx, edx
    rcx = t285;

    // 0x14104e2dd: shr r10, cl
    r10 = t286;

    // 0x14104e2f8: xor rbx, rdx
    rbx = t287;

    // 0x14104e2fb: imul rbx, rdx
    rbx = t288;

    // 0x14104e2ff: mov r8, rbx
    r8 = v9197;

    // 0x14104e302: shr r8, 0x3c
    r8 = t289;

    // 0x14104e306: mov r11, rbx
    r11 = v9197;

    // 0x14104e30c: shr r11, cl
    r11 = t290;

    // 0x14104e30f: mov ecx, r8d
    rcx = t291;

    // 0x14104e312: shr r11, cl
    r11 = t292;

    // 0x14104e315: xor r9d, r10d
    r9 = t293;

    // 0x14104e318: imul r14d, r9d
    r14 = t294;

    // 0x14104e31c: xor ebx, r11d
    rbx = t295;

    // 0x14104e31f: imul edx, ebx
    rdx = t296;

    // 0x14104e322: xor edx, r14d
    rdx = t297;

    // 0x14104e325: xor dl, 0xfb
    rdx = t298;

    // 0x14104e328: add dl, 0xca
    rdx = t299;

    // 0x14104e32b: mov r9, qword ptr [rbp - 0x78]
    r9 = v5274;

    // 0x14104e332: mov ecx, edx
    rcx = t300;

    // 0x14104e337: add rdi, rax
    rdi = v9079;

    // 0x14104e33a: add r8, rax
    r8 = v9079;

    // 0x14104e33d: add rax, r9
    rax = v9079;

    // 0x14104e34d: mov r10, qword ptr [rbp - 0x50]
    r10 = v7300;

    // 0x14104e355: sub r8, rdi
    r8 = v9326;

    // 0x14104e358: sub rax, rdi
    rax = v9334;

    // 0x14104e35b: add rsi, rdi
    rsi = v9342;

    // 0x14104e35e: mov r9, qword ptr [rbp - 0x30]
    r9 = v7486;

    // 0x14104e366: sub rax, r8
    rax = v9364;

    // 0x14104e369: add rsi, r8
    rsi = v9372;

    // 0x14104e379: mov r11, qword ptr [rbp - 0x98]
    r11 = v8422;

    // 0x14104e384: add rcx, rax
    rcx = v9414;

    // 0x14104e387: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x14104e3a0: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3013;

    // 0x14104e3b0: add rax, rcx
    rax = v9441;

    // 0x14104e3bb: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3026;

    // 0x14104e3c2: mov r8, qword ptr [rbp - 0x80]
    r8 = v8997;

    // 0x14104e3c6: sub rsi, r8
    rsi = t301;

    // 0x14104e3d3: add rsi, rax
    rsi = t302;

    // 0x14104e3e0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6743;

    // 0x14104e3ec: add r8, rdx
    r8 = v9472;

    // 0x14104e3ef: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4798;

    // 0x14104e401: add rdx, rdi
    rdx = v9530;

    // 0x14104e404: sub rsi, rdx
    rsi = v9484;

    // 0x14104e407: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8350;

    // 0x14104e415: sub r13, rdi
    r13 = v9556;

    // 0x14104e418: sub r13, rdx
    r13 = v9564;

    // 0x14104e428: add rdi, r8
    rdi = v9504;

    // 0x14104e42b: sub rsi, rdx
    rsi = v9542;

    // 0x14104e42e: add rdi, rdx
    rdi = v9590;

    // 0x14104e435: sub rsi, rax
    rsi = v9598;

    // 0x14104e438: add rdi, rax
    rdi = v9606;

    // 0x14104e44c: add rax, rsi
    rax = v9636;

    // 0x14104e46f: add rdx, rax
    rdx = v9673;

    // 0x14104e472: add rdx, qword ptr [rbp - 0xa0]
    rdx = t303;

    // 0x14104e487: mov rdi, r10
    rdi = v9350;

    // 0x14104e48a: add rax, qword ptr [rbp - 0xc8]
    rax = v2792;

    // 0x14104e4a2: add rsi, rdx
    rsi = v9709;

    // 0x14104e4ad: mov r10, qword ptr [rbp - 0x28]
    r10 = v9055;

    // 0x14104e4b1: sub r15, r10
    r15 = v9035;

    // 0x14104e4be: lea rdx, [r15 + rax]
    rdx = v9750;

    // 0x14104e4c7: sub r15, rdx
    r15 = v9742;

    // 0x14104e4d4: add rsi, r15
    rsi = v9766;

    // 0x14104e4e2: sub r15, rsi
    r15 = v9758;

    // 0x14104e4ef: add rdi, r15
    rdi = v9796;

    // 0x14104e4f6: sub r15, rdi
    r15 = v9788;

    // 0x14104e4f9: add r15, rax
    r15 = v9750;

    // 0x14104e500: add rcx, qword ptr [rbp - 0x90]
    rcx = v2948;

    // 0x14104e507: add rcx, qword ptr [rbp - 0x48]
    rcx = v9830;

    // 0x14104e50b: add rcx, r10
    rcx = v9838;

    // 0x14104e50e: add rcx, rdx
    rcx = v9846;

    // 0x14104e511: add rcx, rsi
    rcx = v9854;

    // 0x14104e514: add rcx, rdi
    rcx = v9862;

    // 0x14104e517: add rcx, r15
    rcx = v9870;

    // 0x14104e532: pop rbp
    rbp = v2057;

    // 0x1403d8f68: mov rsp, r12
    rsp = v9426;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8264;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8436;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8567;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8650;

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
    r9 = v8919;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9418;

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
    r10 = v9451;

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
    rdx = v9648;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d8f78: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t304;
    *(uint8_t*)0x7fff001fee4e = t305;
    *(uint8_t*)0x7fff001fee4d = t306;
    *(uint8_t*)0x7fff001fee4c = t307;
    *(uint8_t*)0x7fff001fee4b = t308;
    *(uint8_t*)0x7fff001fee4a = t309;
    *(uint8_t*)0x7fff001fee49 = t310;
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
    *(uint8_t*)0x7fff001fee77 = t311;
    *(uint8_t*)0x7fff001fee76 = t312;
    *(uint8_t*)0x7fff001fee75 = t313;
    *(uint8_t*)0x7fff001fee74 = t314;
    *(uint8_t*)0x7fff001fee73 = t315;
    *(uint8_t*)0x7fff001fee72 = t316;
    *(uint8_t*)0x7fff001fee71 = t317;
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
    *(uint8_t*)0x7fff001fee97 = t318;
    *(uint8_t*)0x7fff001fee96 = t319;
    *(uint8_t*)0x7fff001fee95 = t320;
    *(uint8_t*)0x7fff001fee94 = t321;
    *(uint8_t*)0x7fff001fee93 = t322;
    *(uint8_t*)0x7fff001fee92 = t323;
    *(uint8_t*)0x7fff001fee91 = t324;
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
    *(uint8_t*)0x7fff001feecf = t325;
    *(uint8_t*)0x7fff001feece = t326;
    *(uint8_t*)0x7fff001feecd = t327;
    *(uint8_t*)0x7fff001feecc = t328;
    *(uint8_t*)0x7fff001feecb = t329;
    *(uint8_t*)0x7fff001feeca = t330;
    *(uint8_t*)0x7fff001feec9 = t331;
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
    *(uint8_t*)0x7fff001fee27 = t332;
    *(uint8_t*)0x7fff001fee26 = t333;
    *(uint8_t*)0x7fff001fee25 = t334;
    *(uint8_t*)0x7fff001fee24 = t335;
    *(uint8_t*)0x7fff001fee23 = t336;
    *(uint8_t*)0x7fff001fee22 = t337;
    *(uint8_t*)0x7fff001fee21 = t338;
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
    *(uint8_t*)0x7fff001fef2f = t339;
    *(uint8_t*)0x7fff001fef2e = t340;
    *(uint8_t*)0x7fff001fef2d = t341;
    *(uint8_t*)0x7fff001fef2c = t342;
    *(uint8_t*)0x7fff001fef2b = t343;
    *(uint8_t*)0x7fff001fef2a = t344;
    *(uint8_t*)0x7fff001fef29 = t345;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t346;
    *(uint8_t*)0x7fff001fef3e = t347;
    *(uint8_t*)0x7fff001fef3d = t348;
    *(uint8_t*)0x7fff001fef3c = t349;
    *(uint8_t*)0x7fff001fef3b = t350;
    *(uint8_t*)0x7fff001fef3a = t351;
    *(uint8_t*)0x7fff001fef39 = t352;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t353;
    *(uint8_t*)0x7fff001fef46 = t354;
    *(uint8_t*)0x7fff001fef45 = t355;
    *(uint8_t*)0x7fff001fef44 = t356;
    *(uint8_t*)0x7fff001fef43 = t357;
    *(uint8_t*)0x7fff001fef42 = t358;
    *(uint8_t*)0x7fff001fef41 = t359;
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
    *(uint8_t*)0x7fff001fef67 = t360;
    *(uint8_t*)0x7fff001fef66 = t361;
    *(uint8_t*)0x7fff001fef65 = t362;
    *(uint8_t*)0x7fff001fef64 = t363;
    *(uint8_t*)0x7fff001fef63 = t364;
    *(uint8_t*)0x7fff001fef62 = t365;
    *(uint8_t*)0x7fff001fef61 = t366;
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
    *(uint8_t*)0x7fff001fef97 = t367;
    *(uint8_t*)0x7fff001fef96 = t368;
    *(uint8_t*)0x7fff001fef95 = t369;
    *(uint8_t*)0x7fff001fef94 = t370;
    *(uint8_t*)0x7fff001fef93 = t371;
    *(uint8_t*)0x7fff001fef92 = t372;
    *(uint8_t*)0x7fff001fef91 = t373;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t374;
    *(uint8_t*)0x7fff001fef9e = t375;
    *(uint8_t*)0x7fff001fef9d = t376;
    *(uint8_t*)0x7fff001fef9c = t377;
    *(uint8_t*)0x7fff001fef9b = t378;
    *(uint8_t*)0x7fff001fef9a = t379;
    *(uint8_t*)0x7fff001fef99 = t380;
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
    *(uint8_t*)0x7fff001fefb7 = t381;
    *(uint8_t*)0x7fff001fefb6 = t382;
    *(uint8_t*)0x7fff001fefb5 = t383;
    *(uint8_t*)0x7fff001fefb4 = t384;
    *(uint8_t*)0x7fff001fefb3 = t385;
    *(uint8_t*)0x7fff001fefb2 = t386;
    *(uint8_t*)0x7fff001fefb1 = t387;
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

    // 0x14044b45d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411ce9fb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411cea0c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14104ce75: push rbp
    *(uint8_t*)0x7fff001fee37 = t360;
    *(uint8_t*)0x7fff001fee36 = t361;
    *(uint8_t*)0x7fff001fee35 = t362;
    *(uint8_t*)0x7fff001fee34 = t363;
    *(uint8_t*)0x7fff001fee33 = t364;
    *(uint8_t*)0x7fff001fee32 = t365;
    *(uint8_t*)0x7fff001fee31 = t366;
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
    *(uint8_t*)0x7fff001fedaf = t388;
    *(uint8_t*)0x7fff001fedae = t389;
    *(uint8_t*)0x7fff001fedad = t390;
    *(uint8_t*)0x7fff001fedac = t391;
    *(uint8_t*)0x7fff001fedab = t392;
    *(uint8_t*)0x7fff001fedaa = t393;
    *(uint8_t*)0x7fff001feda9 = t394;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x14104ce9c: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t395;
    *(uint8_t*)0x7fff001fed06 = t396;
    *(uint8_t*)0x7fff001fed05 = t397;
    *(uint8_t*)0x7fff001fed04 = t398;
    *(uint8_t*)0x7fff001fed03 = t399;
    *(uint8_t*)0x7fff001fed02 = t400;
    *(uint8_t*)0x7fff001fed01 = t401;
    *(uint64_t*)0x7fff001fed00 = v2818;

    // 0x14104ceca: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd12e9b9889dfdfeb;

    // 0x14104ced0: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14104cedf: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd12e9b9889dfdfec;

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
    *(uint8_t*)0x7fff001fedc7 = t402;
    *(uint8_t*)0x7fff001fedc6 = t403;
    *(uint8_t*)0x7fff001fedc5 = t404;
    *(uint8_t*)0x7fff001fedc4 = t405;
    *(uint8_t*)0x7fff001fedc3 = t406;
    *(uint8_t*)0x7fff001fedc2 = t407;
    *(uint8_t*)0x7fff001fedc1 = t408;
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
    *(uint8_t*)0x7fff001fee07 = t409;
    *(uint8_t*)0x7fff001fee06 = t410;
    *(uint8_t*)0x7fff001fee05 = t411;
    *(uint8_t*)0x7fff001fee04 = t412;
    *(uint8_t*)0x7fff001fee03 = t413;
    *(uint8_t*)0x7fff001fee02 = t414;
    *(uint8_t*)0x7fff001fee01 = t415;
    *(uint64_t*)0x7fff001fee00 = v2987;

    // 0x14104cf68: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t416;
    *(uint8_t*)0x7fff001fed0e = t417;
    *(uint8_t*)0x7fff001fed0d = t418;
    *(uint8_t*)0x7fff001fed0c = t419;
    *(uint8_t*)0x7fff001fed0b = t420;
    *(uint8_t*)0x7fff001fed0a = t421;
    *(uint8_t*)0x7fff001fed09 = t422;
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
    *(uint8_t*)0x7fff001fecef = t423;
    *(uint8_t*)0x7fff001fecee = t424;
    *(uint8_t*)0x7fff001feced = t425;
    *(uint8_t*)0x7fff001fecec = t426;
    *(uint8_t*)0x7fff001feceb = t427;
    *(uint8_t*)0x7fff001fecea = t428;
    *(uint8_t*)0x7fff001fece9 = t429;
    *(uint64_t*)0x7fff001fece8 = v3026;

    // 0x14104cf97: mov dword ptr [rdx + rcx], r9d
    *(uint8_t*)0x7fff001ff053 = t430;
    *(uint8_t*)0x7fff001ff052 = t431;
    *(uint8_t*)0x7fff001ff051 = t432;
    *(uint8_t*)0x7fff001ff050 = t433;
    *(uint32_t*)0x7fff001ff050 = t434;

    // 0x14104cfcf: mov qword ptr [rdx + rcx], r9
    *(uint8_t*)0x7fff001ff04f = t435;
    *(uint8_t*)0x7fff001ff04e = t436;
    *(uint8_t*)0x7fff001ff04d = t437;
    *(uint8_t*)0x7fff001ff04c = t438;
    *(uint8_t*)0x7fff001ff04b = t430;
    *(uint8_t*)0x7fff001ff04a = t431;
    *(uint8_t*)0x7fff001ff049 = t432;
    *(uint64_t*)0x7fff001ff048 = v2944;

    // 0x14104d007: mov dword ptr [rdx + rcx], r9d
    *(uint8_t*)0x7fff001ff033 = t430;
    *(uint8_t*)0x7fff001ff032 = t431;
    *(uint8_t*)0x7fff001ff031 = t432;
    *(uint8_t*)0x7fff001ff030 = t433;
    *(uint32_t*)0x7fff001ff030 = t434;

    // 0x14104d011: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3170;

    // 0x14104d022: shr r8d, 0x1f
    *(bytes<0>*)<sym> = t439;

    // 0x14104d055: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x5e20336134603e63;

    // 0x14104d058: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14104d069: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x5e20336134603e64;

    // 0x14104d07f: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v3267;

    // 0x14104d0d3: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3325;

    // 0x14104d0f8: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v3210;

    // 0x14104d12d: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t440;
    *(uint8_t*)0x7fff001fee1e = t441;
    *(uint8_t*)0x7fff001fee1d = t442;
    *(uint8_t*)0x7fff001fee1c = t443;
    *(uint8_t*)0x7fff001fee1b = t444;
    *(uint8_t*)0x7fff001fee1a = t445;
    *(uint8_t*)0x7fff001fee19 = t446;
    *(uint64_t*)0x7fff001fee18 = v3206;

    // 0x14104d189: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001ff027 = t447;
    *(uint8_t*)0x7fff001ff026 = t448;
    *(uint8_t*)0x7fff001ff025 = t449;
    *(uint8_t*)0x7fff001ff024 = t450;
    *(uint8_t*)0x7fff001ff023 = t451;
    *(uint8_t*)0x7fff001ff022 = t452;
    *(uint8_t*)0x7fff001ff021 = t453;
    *(uint64_t*)0x7fff001ff020 = v3640;

    // 0x14104d1d0: mov dword ptr [rsi + rcx], edx
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x10;
    *(uint8_t*)0x7fff001ff040 = 0x6a;
    *(uint32_t*)0x7fff001ff040 = 0x106a;

    // 0x14104d1f7: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v2879;

    // 0x14104d21a: mov dword ptr [rsi + rcx], edx
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x2;
    *(uint32_t*)0x7fff001ff038 = 0x2;

    // 0x14104d244: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3218;

    // 0x14104d264: mov dword ptr [rsi + rcx], edx
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x80;
    *(uint32_t*)0x7fff001ff028 = 0x80;

    // 0x14104d2a6: movups xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x14104d2c5: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4009;

    // 0x14104d2e8: mov r14d, ebx
    *(bytes<0>*)<sym> = t454;

    // 0x14104d2ee: mov edx, ebx
    *(bytes<0>*)<sym> = t454;

    // 0x14104d32a: mov ecx, eax
    *(bytes<0>*)<sym> = t455;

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
    *(bytes<0>*)<sym> = t456;

    // 0x14104d386: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t435;
    *(uint8_t*)0x7fff001fed16 = t436;
    *(uint8_t*)0x7fff001fed15 = t437;
    *(uint8_t*)0x7fff001fed14 = t438;
    *(uint8_t*)0x7fff001fed13 = t430;
    *(uint8_t*)0x7fff001fed12 = t431;
    *(uint8_t*)0x7fff001fed11 = t432;
    *(uint64_t*)0x7fff001fed10 = v2944;

    // 0x14104d3a7: mov ecx, r15d
    *(bytes<0>*)<sym> = t457;

    // 0x14104d3e7: mov ecx, r9d
    *(bytes<0>*)<sym> = t458;

    // 0x14104d444: movzx ecx, bl
    *(bytes<0>*)<sym> = t459;
    *(bytes<0>*)<sym> = t460;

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
    *(uint8_t*)0x7fff001fed97 = t461;
    *(uint8_t*)0x7fff001fed96 = t462;
    *(uint8_t*)0x7fff001fed95 = t463;
    *(uint8_t*)0x7fff001fed94 = t464;
    *(uint8_t*)0x7fff001fed93 = t465;
    *(uint8_t*)0x7fff001fed92 = t466;
    *(uint8_t*)0x7fff001fed91 = t467;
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
    *(uint8_t*)0x7fff001fedf7 = t468;
    *(uint8_t*)0x7fff001fedf6 = t469;
    *(uint8_t*)0x7fff001fedf5 = t470;
    *(uint8_t*)0x7fff001fedf4 = t471;
    *(uint8_t*)0x7fff001fedf3 = t472;
    *(uint8_t*)0x7fff001fedf2 = t473;
    *(uint8_t*)0x7fff001fedf1 = t474;
    *(uint64_t*)0x7fff001fedf0 = v4802;

    // 0x14104d599: add edx, r9d
    *(bytes<0>*)<sym> = t475;

    // 0x14104d59e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14104d5b0: cmp rax, 0x24
    *(bytes<0>*)<sym> = t476;

    // 0x14104d5b4: adc esi, edx
    *(bytes<0>*)<sym> = t477;

    // 0x14104d5de: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4966;

    // 0x14104d609: movzx esi, sil
    *(bytes<0>*)<sym> = t478;
    *(bytes<0>*)<sym> = t479;

    // 0x14104d60d: and esi, 1
    *(bytes<0>*)<sym> = t480;

    // 0x14104d610: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t481;
    *(uint8_t*)0x7fff001fee26 = t482;
    *(uint8_t*)0x7fff001fee25 = t483;
    *(uint8_t*)0x7fff001fee24 = t484;
    *(uint8_t*)0x7fff001fee23 = t485;
    *(uint8_t*)0x7fff001fee22 = t486;
    *(uint8_t*)0x7fff001fee21 = t487;
    *(uint64_t*)0x7fff001fee20 = v5035;

    // 0x14104d663: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v5130;

    // 0x14104d68a: add edx, r9d
    *(bytes<0>*)<sym> = t475;

    // 0x14104d68f: cmp rax, rcx
    *(bytes<0>*)<sym> = t488;

    // 0x14104d696: cmp r11, rcx
    *(bytes<0>*)<sym> = t489;

    // 0x14104d699: adc esi, edx
    *(bytes<0>*)<sym> = t490;

    // 0x14104d6b7: mov esi, ebx
    *(bytes<0>*)<sym> = t491;

    // 0x14104d6bc: lea r10d, [rbx + rax]
    *(bytes<0>*)<sym> = t491;

    // 0x14104d6c6: lea eax, [rsi + rsi]
    *(bytes<0>*)<sym> = t492;

    // 0x14104d6cc: mov eax, ebx
    *(bytes<0>*)<sym> = t491;

    // 0x14104d6df: mov eax, ebx
    *(bytes<0>*)<sym> = t491;

    // 0x14104d6e7: mov edi, ebx
    *(bytes<0>*)<sym> = t491;

    // 0x14104d6ed: mov ecx, edi
    *(bytes<0>*)<sym> = t493;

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
    *(bytes<0>*)<sym> = t494;

    // 0x14104d717: mov eax, edi
    *(bytes<0>*)<sym> = t495;

    // 0x14104d71f: mov r13d, edi
    *(bytes<0>*)<sym> = t496;

    // 0x14104d73d: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14104d745: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14104d750: cmp r13b, al
    *(bytes<0>*)<sym> = t497;

    // 0x14104d75c: test r9b, 7
    *(bytes<0>*)<sym> = t497;

    // 0x14104d7b3: mov ecx, esi
    *(bytes<0>*)<sym> = t498;

    // 0x14104d7e9: mov ecx, esi
    *(bytes<0>*)<sym> = t499;

    // 0x14104d81f: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x12;

    // 0x14104d825: mov ecx, esi
    *(bytes<0>*)<sym> = t500;

    // 0x14104d83a: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t501;
    *(uint8_t*)0x7fff001fed1e = t502;
    *(uint8_t*)0x7fff001fed1d = t503;
    *(uint8_t*)0x7fff001fed1c = t504;
    *(uint8_t*)0x7fff001fed1b = t505;
    *(uint8_t*)0x7fff001fed1a = t506;
    *(uint8_t*)0x7fff001fed19 = t507;
    *(uint64_t*)0x7fff001fed18 = v5836;

    // 0x14104d858: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t508;
    *(uint8_t*)0x7fff001fed26 = t509;
    *(uint8_t*)0x7fff001fed25 = t510;
    *(uint8_t*)0x7fff001fed24 = t511;
    *(uint8_t*)0x7fff001fed23 = t512;
    *(uint8_t*)0x7fff001fed22 = t513;
    *(uint8_t*)0x7fff001fed21 = t514;
    *(uint64_t*)0x7fff001fed20 = v5876;

    // 0x14104d89b: mov ecx, esi
    *(bytes<0>*)<sym> = t515;

    // 0x14104d8b7: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t516;
    *(uint8_t*)0x7fff001fed2e = t517;
    *(uint8_t*)0x7fff001fed2d = t518;
    *(uint8_t*)0x7fff001fed2c = t519;
    *(uint8_t*)0x7fff001fed2b = t520;
    *(uint8_t*)0x7fff001fed2a = t521;
    *(uint8_t*)0x7fff001fed29 = t522;
    *(uint64_t*)0x7fff001fed28 = v5995;

    // 0x14104d8c6: and ecx, edx
    *(bytes<0>*)<sym> = t523;

    // 0x14104d8cf: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t524;
    *(uint8_t*)0x7fff001fee06 = t525;
    *(uint8_t*)0x7fff001fee05 = t526;
    *(uint8_t*)0x7fff001fee04 = t527;
    *(uint8_t*)0x7fff001fee03 = t528;
    *(uint8_t*)0x7fff001fee02 = t529;
    *(uint8_t*)0x7fff001fee01 = t530;
    *(uint64_t*)0x7fff001fee00 = v6018;

    // 0x14104d8fb: mov qword ptr [r14 + r12], rdx
    *(uint8_t*)0x7fff001fed47 = 0x53;
    *(uint8_t*)0x7fff001fed46 = 0xe3;
    *(uint8_t*)0x7fff001fed45 = 0xf7;
    *(uint8_t*)0x7fff001fed44 = 0x84;
    *(uint8_t*)0x7fff001fed43 = 0xa2;
    *(uint8_t*)0x7fff001fed42 = 0x65;
    *(uint8_t*)0x7fff001fed41 = 0x15;
    *(uint64_t*)0x7fff001fed40 = v6063;

    // 0x14104d988: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v6233;

    // 0x14104d9e8: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6342;

    // 0x14104db32: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xabcfe4cffa5cae71;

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

    // 0x14104dc84: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7115;

    // 0x14104dc9e: movzx edx, dl
    *(bytes<0>*)<sym> = t531;
    *(bytes<0>*)<sym> = t532;

    // 0x14104dca4: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7161;

    // 0x14104dcac: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v6851;

    // 0x14104dcfa: mov ecx, edx
    *(bytes<0>*)<sym> = t533;

    // 0x14104dd15: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7300;

    // 0x14104dd1d: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7313;

    // 0x14104dd65: mov ecx, edx
    *(bytes<0>*)<sym> = t534;

    // 0x14104dd95: mov ecx, edx
    *(bytes<0>*)<sym> = t535;

    // 0x14104dda7: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7486;

    // 0x14104ddbf: cmp rax, rcx
    *(bytes<0>*)<sym> = t536;

    // 0x14104ddea: mov ecx, edx
    *(bytes<0>*)<sym> = t537;

    // 0x14104de08: cmp rbx, rcx
    *(bytes<0>*)<sym> = t538;

    // 0x14104de32: mov ecx, r11d
    *(bytes<0>*)<sym> = t539;

    // 0x14104de50: mov qword ptr [rcx + rsi], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v7672;

    // 0x14104de68: cmp rbx, rcx
    *(bytes<0>*)<sym> = t540;

    // 0x14104de73: and ecx, eax
    *(bytes<0>*)<sym> = t541;

    // 0x14104de9c: mov ecx, edx
    *(bytes<0>*)<sym> = t542;

    // 0x14104deb1: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t543;
    *(uint8_t*)0x7fff001fed96 = t544;
    *(uint8_t*)0x7fff001fed95 = t545;
    *(uint8_t*)0x7fff001fed94 = t546;
    *(uint8_t*)0x7fff001fed93 = t547;
    *(uint8_t*)0x7fff001fed92 = t548;
    *(uint8_t*)0x7fff001fed91 = t549;
    *(uint64_t*)0x7fff001fed90 = v7792;

    // 0x14104df09: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x7d;
    *(uint8_t*)0x7fff001fedfe = 0x23;
    *(uint8_t*)0x7fff001fedfd = 0x1f;
    *(uint8_t*)0x7fff001fedfc = 0x64;
    *(uint8_t*)0x7fff001fedfb = 0x7c;
    *(uint8_t*)0x7fff001fedfa = 0xc;
    *(uint8_t*)0x7fff001fedf9 = 0x16;
    *(uint64_t*)0x7fff001fedf8 = v7920;

    // 0x14104df51: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7984;

    // 0x14104e04a: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8350;

    // 0x14104e0c6: mov qword ptr [rdi], r15
    *(uint8_t*)0x7fff001fee47 = 0x7d;
    *(uint8_t*)0x7fff001fee46 = 0x23;
    *(uint8_t*)0x7fff001fee45 = 0x1f;
    *(uint8_t*)0x7fff001fee44 = 0x64;
    *(uint8_t*)0x7fff001fee43 = 0x7c;
    *(uint8_t*)0x7fff001fee42 = 0xc;
    *(uint8_t*)0x7fff001fee41 = 0x16;
    *(uint64_t*)0x7fff001fee40 = v8487;

    // 0x14104e0c9: mov qword ptr [rdi + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf1;
    *(uint64_t*)0x7fff001fee48 = v8264;

    // 0x14104e0cd: mov qword ptr [rdi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t550;
    *(uint8_t*)0x7fff001fee76 = t551;
    *(uint8_t*)0x7fff001fee75 = t552;
    *(uint8_t*)0x7fff001fee74 = t553;
    *(uint8_t*)0x7fff001fee73 = t554;
    *(uint8_t*)0x7fff001fee72 = t555;
    *(uint8_t*)0x7fff001fee71 = t556;
    *(uint64_t*)0x7fff001fee70 = v8436;

    // 0x14104e0d7: movzx ecx, cl
    *(bytes<0>*)<sym> = t557;
    *(bytes<0>*)<sym> = t558;

    // 0x14104e0da: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8422;

    // 0x14104e0f8: mov qword ptr [rdi + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t559;
    *(uint8_t*)0x7fff001fee8e = t560;
    *(uint8_t*)0x7fff001fee8d = t561;
    *(uint8_t*)0x7fff001fee8c = t562;
    *(uint8_t*)0x7fff001fee8b = t563;
    *(uint8_t*)0x7fff001fee8a = t564;
    *(uint8_t*)0x7fff001fee89 = t565;
    *(uint64_t*)0x7fff001fee88 = v8567;

    // 0x14104e109: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8596;

    // 0x14104e18a: cmp r10, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x14104e19a: cmp r10, rsi
    *(bytes<0>*)<sym> = v8733;

    // 0x14104e1a7: mov qword ptr [r9 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x7f;
    *(uint8_t*)0x7fff001fee94 = 0xff;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x1f;
    *(uint8_t*)0x7fff001fee91 = 0xf1;
    *(uint64_t*)0x7fff001fee90 = v8650;

    // 0x14104e1f7: mov qword ptr [r9 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x7f;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x1f;
    *(uint8_t*)0x7fff001fef29 = 0xf1;
    *(uint64_t*)0x7fff001fef28 = v8919;

    // 0x14104e222: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8954;

    // 0x14104e23a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x43;
    *(uint8_t*)0x7fff001fedc6 = 0x6e;
    *(uint8_t*)0x7fff001fedc5 = 0xda;
    *(uint8_t*)0x7fff001fedc4 = 0xf3;
    *(uint8_t*)0x7fff001fedc3 = 0x4e;
    *(uint8_t*)0x7fff001fedc2 = 0xde;
    *(uint8_t*)0x7fff001fedc1 = 0x71;
    *(uint64_t*)0x7fff001fedc0 = v8975;

    // 0x14104e24b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xfd;
    *(uint8_t*)0x7fff001fedb6 = 0xb9;
    *(uint8_t*)0x7fff001fedb5 = 0x7c;
    *(uint8_t*)0x7fff001fedb4 = 0x42;
    *(uint8_t*)0x7fff001fedb3 = 0xb8;
    *(uint8_t*)0x7fff001fedb2 = 0xa6;
    *(uint8_t*)0x7fff001fedb1 = 0xf4;
    *(uint64_t*)0x7fff001fedb0 = v8997;

    // 0x14104e27b: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9055;

    // 0x14104e2db: mov ecx, edx
    *(bytes<0>*)<sym> = t566;

    // 0x14104e30f: mov ecx, r8d
    *(bytes<0>*)<sym> = t567;

    // 0x14104e315: xor r9d, r10d
    *(bytes<0>*)<sym> = t568;

    // 0x14104e318: imul r14d, r9d
    *(bytes<0>*)<sym> = t569;

    // 0x14104e31c: xor ebx, r11d
    *(bytes<0>*)<sym> = t570;

    // 0x14104e31f: imul edx, ebx
    *(bytes<0>*)<sym> = t571;

    // 0x14104e322: xor edx, r14d
    *(bytes<0>*)<sym> = t572;

    // 0x14104e332: mov ecx, edx
    *(bytes<0>*)<sym> = t573;

    // 0x14104e38e: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9418;

    // 0x14104e3b3: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9451;

    // 0x14104e44f: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x40;
    *(uint8_t*)0x7fff001fefb2 = 0x11;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9648;

    // 0x14104e4a5: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0xe2;
    *(uint8_t*)0x7fff001fefde = 0xe6;
    *(uint8_t*)0x7fff001fefdd = 0xe6;
    *(uint8_t*)0x7fff001fefdc = 0x9;
    *(uint8_t*)0x7fff001fefdb = 0x45;
    *(uint8_t*)0x7fff001fefda = 0xaa;
    *(uint8_t*)0x7fff001fefd9 = 0x1d;
    *(uint64_t*)0x7fff001fefd8 = v9721;

    // 0x1403d8f6b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x8f;
    *(uint64_t*)0x7fff001fee38 = 0x1403d8f70;

    // 0x1403d8f78: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x8f;
    *(uint64_t*)0x7fff001feff8 = 0x1403d8f7c;

    // 0x13c0: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
