# Devirtualized pseudocode — chain driver_1403cfb3b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cfb3b` |
| seed | `0xc5a94a9f9e4dd481` |
| insns_emulated | `4000` |
| expected_insns | `1110` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1618` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1045 |
| raw mem_writes | 6863 |
| stmts after lifting | 7908 |
| constant-only writes before fold | 6773 |
| constant-only writes after fold  | 6773 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 6211 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x161a
```

## CSE common sub-expressions

```
    t1 = (v2811 + v2794)
    t2 = (v2877 - v2867)
    t3 = (v2887 + v2879)
    t4 = (v2943 - v2867)
    t5 = (v2958 + v2936)
    t6 = (v2966 - v2897)
    t7 = (v2982 + v2974)
    t8 = (v2897 + v2867)
    t9 = (v3345 + v3109)
   t10 = (v3353 - v3322)
   t11 = (v3390 - v3377)
   t12 = (v3406 + v3398)
   t13 = (v3416 + v3377)
   t14 = (v3792 ^ v3788)
   t15 = (v3794 * v3788)
   t16 = (v3805 >> 0x3c)
   t17 = (v3814 >> 0x20)
   t18 = (v3816 >> (zext<64>(extract<7:0>(v3807)) & 0x3f))
   t19 = (v3832 ^ v3830)
   t20 = (v3836 * v3830)
   t21 = (v3847 >> 0x3c)
   t22 = (v3856 >> 0x20)
   t23 = (v3858 >> (zext<64>(extract<7:0>(v3849)) & 0x3f))
   t24 = (v3823 ^ v3801)
   t25 = (v3872 * v3788)
   t26 = (v3865 ^ v3843)
   t27 = (v3883 * v3830)
   t28 = (v3896 ^ v3894)
   t29 = (v3898 * v3894)
   t30 = (v3909 >> 0x3c)
   t31 = (v3918 >> 0x20)
   t32 = (v3920 >> (zext<64>(extract<7:0>(v3911)) & 0x3f))
   t33 = (v3927 ^ v3905)
   t34 = (v3934 * v3894)
   t35 = (v3941 ^ v3890)
   t36 = (v3954 ^ v3952)
   t37 = (v3956 * v3952)
   t38 = (v3967 >> 0x3c)
   t39 = (v3976 >> 0x20)
   t40 = (v3978 >> (zext<64>(extract<7:0>(v3969)) & 0x3f))
   t41 = (v3992 ^ v3945)
   t42 = (v3985 ^ v3963)
   t43 = (v4001 * v3952)
   t44 = (v4008 ^ v3890)
   t45 = (v4019 ^ v4012)
   t46 = (v3879 ^ v3890)
   t47 = (v4046 + v4028)
   t48 = (v4021 | v3994)
   t49 = concat(0x0, ((v4068 == 1) ? 0x1 : 0x0))
   t50 = (v4074 ^ v4072)
   t51 = (v4076 * v4072)
   t52 = (v4087 >> 0x3c)
   t53 = (v4096 >> 0x20)
   t54 = (v4098 >> (zext<64>(extract<7:0>(v4089)) & 0x3f))
   t55 = (v4105 ^ v4083)
   t56 = (v4112 * v4072)
   t57 = (v4119 ^ v3890)
   t58 = concat(0x0, ((v4138 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v4144)
   t60 = (v4167 ^ v4165)
   t61 = (v4169 * v4165)
   t62 = (v4180 >> 0x3c)
   t63 = (v4189 >> 0x20)
   t64 = (v4191 >> (zext<64>(extract<7:0>(v4182)) & 0x3f))
   t65 = (v4218 ^ v4205)
   t66 = (v4220 * v4205)
   t67 = (v4231 >> 0x3c)
   t68 = (v4240 >> 0x20)
   t69 = (v4242 >> (zext<64>(extract<7:0>(v4233)) & 0x3f))
   t70 = (v4198 ^ v4176)
   t71 = (v4256 * v4165)
   t72 = (v4249 ^ v4227)
   t73 = (v4267 * v4205)
   t74 = (v4048 * v4152)
   t75 = (v4291 - v4278)
   t76 = (v4263 ^ v4274)
   t77 = (v4325 ^ v4318)
   t78 = concat(0x0, ((v4339 == 0) ? 0x1 : 0x0))
   t79 = (v4356 ^ v4354)
   t80 = (v4358 * v4354)
   t81 = (v4369 >> 0x3c)
   t82 = (v4378 >> 0x20)
   t83 = (v4380 >> (zext<64>(extract<7:0>(v4371)) & 0x3f))
   t84 = (v4387 ^ v4365)
   t85 = (v4394 * v4354)
   t86 = (v4401 ^ v4274)
   t87 = (v4412 ^ v4405)
   t88 = concat(0x0, ((v4426 == 0) ? 0x1 : 0x0))
   t89 = (v4443 ^ v4441)
   t90 = (v4445 * v4441)
   t91 = (v4456 >> 0x3c)
   t92 = (v4465 >> 0x20)
   t93 = (v4467 >> (zext<64>(extract<7:0>(v4458)) & 0x3f))
   t94 = (v4474 ^ v4452)
   t95 = (v4481 * v4441)
   t96 = (v4488 ^ v4274)
   t97 = (v4499 ^ v4492)
   t98 = concat(0x0, ((v4513 == 0) ? 0x1 : 0x0))
   t99 = (v4421 | v4334)
  t100 = (v4528 | v4508)
  t101 = concat(0x0, ((v4540 == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v4546)
  t103 = (v3053 ^ v4567)
  t104 = (v4569 * v4567)
  t105 = (v4580 >> 0x3c)
  t106 = (v4589 >> 0x20)
  t107 = (v4591 >> (zext<64>(extract<7:0>(v4582)) & 0x3f))
  t108 = (v4598 ^ v4576)
  t109 = (v4605 * v4567)
  t110 = (v4612 ^ v4274)
  t111 = (v4314 + v4278)
  t112 = (v4642 - v4634)
  t113 = (v4652 + v4644)
  t114 = (v4654 * v4554)
  t115 = (v4702 + v4634)
  t116 = (v4944 - v4706)
  t117 = (v5074 - v4706)
  t118 = (v5076 - v4967)
  t119 = (v5134 + v5084)
  t120 = (v5319 + v4706)
  t121 = (v5329 - v5321)
  t122 = (v5537 - v4706)
  t123 = (v5539 - v4967)
  t124 = (v5571 + v5563)
  t125 = (v5339 + v2992)
  t126 = (v5658 * v5650)
  t127 = zext<?>(v5676)
  t128 = zext<?>(v5679)
  t129 = zext<?>(v5687)
  t130 = zext<?>(v5690)
  t131 = zext<?>(v5698)
  t132 = zext<?>(v5707)
  t133 = zext<?>(v5710)
  t134 = zext<?>(v5718)
  t135 = zext<?>(v5727)
  t136 = zext<?>(v5730)
  t137 = zext<?>(v5739)
  t138 = (v5747 >> 0x1e)
  t139 = zext<?>(v5756)
  t140 = zext<?>(v5759)
  t141 = (v5767 >> 0x1d)
  t142 = zext<?>(v5778)
  t143 = concat(0x0, (((~(v5795) & ~(v5799)) == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v5811)
  t145 = zext<?>(v5822)
  t146 = zext<?>(v5831)
  t147 = (v5832 << 0x1e)
  t148 = (v5740 | v5842)
  t149 = zext<?>(v5856)
  t150 = (v5864 >> 0x3c)
  t151 = (v5769 >> 0x3b)
  t152 = concat(extract<63:8>(v5873), (extract<7:0>(v5873) & 0xb))
  t153 = zext<?>(v5887)
  t154 = concat(extract<63:8>(v5857), (((~(v5897) & ~(v5901)) == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v5905)
  t156 = zext<?>(v5914)
  t157 = concat(extract<63:8>(v5915), ((v5928 == 1) ? 0x1 : 0x0))
  t158 = concat(0x0, ((((~(v5795) & ~(v5799)) == 1) ? 0x1 : 0x0) & ((v5928 == 1) ? 0x1 : 0x0)))
  t159 = concat(0x0, (((((~(v5795) & ~(v5799)) == 1) ? 0x1 : 0x0) & ((v5928 == 1) ? 0x1 : 0x0)) | (((~(v5897) & ~(v5901)) == 1) ? 0x1 : 0x0)))
  t160 = concat(0x0, ((((((~(v5795) & ~(v5799)) == 1) ? 0x1 : 0x0) & ((v5928 == 1) ? 0x1 : 0x0)) | (((~(v5897) & ~(v5901)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5873) & 0xb)))
  t161 = concat(extract<63:8>(v5866), (extract<7:0>(v5866) + zext<?>(v5956)))
  t162 = concat(extract<63:8>(v5866), ((extract<7:0>(v5866) + zext<?>(v5956)) - ((((((~(v5795) & ~(v5799)) == 1) ? 0x1 : 0x0) & ((v5928 == 1) ? 0x1 : 0x0)) | (((~(v5897) & ~(v5901)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5873) & 0xb))))
  t163 = concat(extract<63:8>(v5866), (((extract<7:0>(v5866) + zext<?>(v5956)) - ((((((~(v5795) & ~(v5799)) == 1) ? 0x1 : 0x0) & ((v5928 == 1) ? 0x1 : 0x0)) | (((~(v5897) & ~(v5901)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5873) & 0xb))) + 0x5))
  t164 = zext<?>(v5987)
  t165 = (v5988 << 0x3c)
  t166 = (v5849 & v5997)
  t167 = (v5999 - v5664)
  t168 = (v6006 + v5990)
  t169 = (v6022 * v5646)
  t170 = (v5660 + v6028)
  t171 = (v5650 - v6032)
  t172 = (v6024 - v5664)
  t173 = (v6082 - v5664)
  t174 = -(v5664)
  t175 = (v5664 + v6028)
  t176 = (v6048 - v6028)
  t177 = (v6084 - v6028)
  t178 = (v6092 - v6028)
  t179 = (v6102 * v4547)
  t180 = (v6100 + v6126)
  t181 = (v6110 - v6126)
  t182 = (v6040 - v6126)
  t183 = (v6118 - v6126)
  t184 = (v6130 + v6162)
  t185 = (v6146 - v6162)
  t186 = (v6154 - v6162)
  t187 = (v6328 - v6330)
  t188 = (v6351 * v6332)
  t189 = (v6330 + v6353)
  t190 = (v6780 - v6357)
  t191 = (v6804 + v6797)
  t192 = (v6353 + v6822)
  t193 = (v6822 + v6357)
  t194 = (v6851 | v6855)
  t195 = (v6875 - v6826)
  t196 = (v6877 * v6857)
  t197 = (v6826 + v6885)
  t198 = (v6834 + v6885)
  t199 = -(v6889)
  t200 = (v6925 | v4515)
  t201 = (v6934 | v6927)
  t202 = (v6950 | v6853)
  t203 = (v6997 * v6979)
  t204 = (v7003 + v6999)
  t205 = (v7013 * v2792)
  t206 = (v7030 & v7128)
  t207 = (v7155 >> 0x28)
  t208 = zext<?>(v7166)
  t209 = zext<?>(v7182)
  t210 = zext<?>(v7206)
  t211 = (v7207 << 0x28)
  t212 = (v7229 * v7231)
  t213 = (v7231 - v7222)
  t214 = (v7245 | v6820)
  t215 = (v7247 * v7237)
  t216 = (v7222 + v7254)
  t217 = (v7233 - v7258)
  t218 = (v7266 * v6855)
  t219 = (v7258 + v7274)
  t220 = (v7274 + v7254)
  t221 = (v7237 - v7286)
  t222 = zext<?>(v7304)
  t223 = zext<?>(v7312)
  t224 = zext<?>(v7353)
  t225 = (v7315 >> 0x18)
  t226 = zext<?>(v7393)
  t227 = zext<?>(v7396)
  t228 = concat(0x0, (((~(v7413) & ~(v7417)) == 1) ? 0x1 : 0x0))
  t229 = concat(0x0, (((~(v7430) & ~(v7434)) == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v7455)
  t231 = zext<?>(v7466)
  t232 = zext<?>(v7474)
  t233 = zext<?>(v7483)
  t234 = zext<?>(v7492)
  t235 = (v7484 << 0x18)
  t236 = (v7521 >> 0x30)
  t237 = zext<?>(v7532)
  t238 = concat(0x0, (((~(v7549) & ~(v7553)) == 1) ? 0x1 : 0x0))
  t239 = zext<?>(v7557)
  t240 = concat(0x0, ((v7578 == 1) ? 0x1 : 0x0))
  t241 = zext<?>(v7582)
  t242 = zext<?>(v7590)
  t243 = (0x330d9 + (v7613 + v7615))
  t244 = concat(0x0, (((~(v7607) & ~(v7611)) == 1) ? 0x1 : 0x0))
  t245 = zext<?>(v7695)
  t246 = zext<?>(v7704)
  t247 = concat(0x0, ((v7725 == 1) ? 0x1 : 0x0))
  t248 = zext<?>(v7729)
  t249 = zext<?>(v7737)
  t250 = zext<?>(v7745)
  t251 = zext<?>(v7754)
  t252 = zext<?>(v7763)
  t253 = zext<?>(v7772)
  t254 = (v7781 & v7507)
  t255 = (v7773 << 0x30)
  t256 = (v7783 | v7790)
  t257 = (v7804 - v7797)
  t258 = (v7814 + v7797)
  t259 = (v7797 - v7278)
  t260 = (v7837 - v7845)
  t261 = (v7859 + v7845)
  t262 = (v7886 * v6979)
  t263 = (v7892 + v7888)
  t264 = (v7946 * v7944)
  t265 = (v7948 + v7936)
  t266 = (v7991 * v7970)
  t267 = (v7997 - v7993)
  t268 = (v8017 * v7989)
  t269 = (v8023 + v8019)
  t270 = (v8039 | v8046)
  t271 = (v8048 | v6853)
  t272 = (v8055 | v7989)
  t273 = (v8083 * v8066)
  t274 = (v8115 * v8117)
  t275 = (v8123 * v8117)
  t276 = (v8119 + v7962)
  t277 = (v8130 - v7962)
  t278 = (v8013 + v7993)
  t279 = (v8158 - v8150)
  t280 = (v8160 * v8168)
  t281 = (v8183 * v8142)
  t282 = (v8190 + v8134)
  t283 = (v8230 + v8170)
  t284 = (v8238 + v8150)
  t285 = -(v8248)
  t286 = (v8289 - v8287)
  t287 = (v8299 + v8291)
  t288 = (v8301 * v8046)
  t289 = (v8309 + v8287)
  t290 = (v8321 - v8313)
  t291 = (v8331 + v8323)
  t292 = (v8347 - v8313)
  t293 = (v8365 + v8357)
  t294 = (v8313 + v2992)
  t295 = (v8391 + v8383)
  t296 = (v7613 * v7989)
  t297 = (v8019 - v8033)
  t298 = (v8436 + v8428)
  t299 = (v8438 * v8046)
  t300 = (v8428 - v8446)
  t301 = (v8458 + v8450)
  t302 = (v8450 - v8468)
  t303 = (v8480 + v8472)
  t304 = (v8502 + v8494)
  t305 = (v8524 + v8516)
  t306 = (v8424 + v3068)
  t307 = (v8538 + v8033)
  t308 = (v8546 + v8446)
  t309 = (v8554 + v8468)
  t310 = (v8594 + v8586)
  t311 = (v8596 + v7617)
  t312 = extract<63:56>(v2048)
  t313 = extract<55:48>(v2048)
  t314 = extract<47:40>(v2048)
  t315 = extract<39:32>(v2048)
  t316 = extract<31:24>(v2048)
  t317 = extract<23:16>(v2048)
  t318 = extract<15:8>(v2048)
  t319 = extract<63:56>(v2050)
  t320 = extract<55:48>(v2050)
  t321 = extract<47:40>(v2050)
  t322 = extract<39:32>(v2050)
  t323 = extract<31:24>(v2050)
  t324 = extract<23:16>(v2050)
  t325 = extract<15:8>(v2050)
  t326 = extract<63:56>(v2054)
  t327 = extract<55:48>(v2054)
  t328 = extract<47:40>(v2054)
  t329 = extract<39:32>(v2054)
  t330 = extract<31:24>(v2054)
  t331 = extract<23:16>(v2054)
  t332 = extract<15:8>(v2054)
  t333 = extract<63:56>(v2058)
  t334 = extract<55:48>(v2058)
  t335 = extract<47:40>(v2058)
  t336 = extract<39:32>(v2058)
  t337 = extract<31:24>(v2058)
  t338 = extract<23:16>(v2058)
  t339 = extract<15:8>(v2058)
  t340 = extract<63:56>(v2056)
  t341 = extract<55:48>(v2056)
  t342 = extract<47:40>(v2056)
  t343 = extract<39:32>(v2056)
  t344 = extract<31:24>(v2056)
  t345 = extract<23:16>(v2056)
  t346 = extract<15:8>(v2056)
  t347 = extract<63:56>(v2051)
  t348 = extract<55:48>(v2051)
  t349 = extract<47:40>(v2051)
  t350 = extract<39:32>(v2051)
  t351 = extract<31:24>(v2051)
  t352 = extract<23:16>(v2051)
  t353 = extract<15:8>(v2051)
  t354 = extract<63:56>(v2053)
  t355 = extract<55:48>(v2053)
  t356 = extract<47:40>(v2053)
  t357 = extract<39:32>(v2053)
  t358 = extract<31:24>(v2053)
  t359 = extract<23:16>(v2053)
  t360 = extract<15:8>(v2053)
  t361 = extract<63:56>(v2055)
  t362 = extract<55:48>(v2055)
  t363 = extract<47:40>(v2055)
  t364 = extract<39:32>(v2055)
  t365 = extract<31:24>(v2055)
  t366 = extract<23:16>(v2055)
  t367 = extract<15:8>(v2055)
  t368 = extract<63:56>(v2057)
  t369 = extract<55:48>(v2057)
  t370 = extract<47:40>(v2057)
  t371 = extract<39:32>(v2057)
  t372 = extract<31:24>(v2057)
  t373 = extract<23:16>(v2057)
  t374 = extract<15:8>(v2057)
  t375 = extract<63:56>(v2403)
  t376 = extract<55:48>(v2403)
  t377 = extract<47:40>(v2403)
  t378 = extract<39:32>(v2403)
  t379 = extract<31:24>(v2403)
  t380 = extract<23:16>(v2403)
  t381 = extract<15:8>(v2403)
  t382 = extract<63:56>(v2059)
  t383 = extract<55:48>(v2059)
  t384 = extract<47:40>(v2059)
  t385 = extract<39:32>(v2059)
  t386 = extract<31:24>(v2059)
  t387 = extract<23:16>(v2059)
  t388 = extract<15:8>(v2059)
  t389 = extract<63:56>(v2049)
  t390 = extract<55:48>(v2049)
  t391 = extract<47:40>(v2049)
  t392 = extract<39:32>(v2049)
  t393 = extract<31:24>(v2049)
  t394 = extract<23:16>(v2049)
  t395 = extract<15:8>(v2049)
  t396 = extract<63:56>(v2794)
  t397 = extract<55:48>(v2794)
  t398 = extract<47:40>(v2794)
  t399 = extract<39:32>(v2794)
  t400 = extract<31:24>(v2794)
  t401 = extract<23:16>(v2794)
  t402 = extract<15:8>(v2794)
  t403 = extract<63:56>(v3013)
  t404 = extract<55:48>(v3013)
  t405 = extract<47:40>(v3013)
  t406 = extract<39:32>(v3013)
  t407 = extract<31:24>(v3013)
  t408 = extract<23:16>(v3013)
  t409 = extract<15:8>(v3013)
  t410 = extract<63:56>(v3038)
  t411 = extract<55:48>(v3038)
  t412 = extract<47:40>(v3038)
  t413 = extract<39:32>(v3038)
  t414 = extract<31:24>(v3038)
  t415 = extract<23:16>(v3038)
  t416 = extract<15:8>(v3038)
  t417 = extract<63:56>(v3055)
  t418 = extract<55:48>(v3055)
  t419 = extract<47:40>(v3055)
  t420 = extract<39:32>(v3055)
  t421 = extract<31:24>(v3055)
  t422 = extract<23:16>(v3055)
  t423 = extract<15:8>(v3055)
  t424 = extract<63:56>(v3070)
  t425 = extract<55:48>(v3070)
  t426 = extract<47:40>(v3070)
  t427 = extract<39:32>(v3070)
  t428 = extract<31:24>(v3070)
  t429 = extract<23:16>(v3070)
  t430 = extract<15:8>(v3070)
  t431 = extract<63:56>(v3096)
  t432 = extract<55:48>(v3096)
  t433 = extract<47:40>(v3096)
  t434 = extract<39:32>(v3096)
  t435 = extract<31:24>(v3096)
  t436 = extract<23:16>(v3096)
  t437 = extract<15:8>(v3096)
  t438 = extract<63:56>(v3109)
  t439 = extract<55:48>(v3109)
  t440 = extract<47:40>(v3109)
  t441 = extract<39:32>(v3109)
  t442 = extract<31:24>(v3109)
  t443 = extract<23:16>(v3109)
  t444 = extract<15:8>(v3109)
  t445 = extract<63:56>(v3122)
  t446 = extract<55:48>(v3122)
  t447 = extract<47:40>(v3122)
  t448 = extract<39:32>(v3122)
  t449 = extract<31:24>(v3122)
  t450 = extract<23:16>(v3122)
  t451 = extract<15:8>(v3122)
  t452 = extract<63:56>(v3135)
  t453 = extract<55:48>(v3135)
  t454 = extract<47:40>(v3135)
  t455 = extract<39:32>(v3135)
  t456 = extract<31:24>(v3135)
  t457 = extract<23:16>(v3135)
  t458 = extract<15:8>(v3135)
  t459 = extract<63:56>(v3148)
  t460 = extract<55:48>(v3148)
  t461 = extract<47:40>(v3148)
  t462 = extract<39:32>(v3148)
  t463 = extract<31:24>(v3148)
  t464 = extract<23:16>(v3148)
  t465 = extract<15:8>(v3148)
  t466 = extract<63:56>(v4028)
  t467 = extract<55:48>(v4028)
  t468 = extract<47:40>(v4028)
  t469 = extract<39:32>(v4028)
  t470 = extract<31:24>(v4028)
  t471 = extract<23:16>(v4028)
  t472 = extract<15:8>(v4028)
  t473 = (v4123 - v4130)
  t474 = (extract<31:0>(v4142) & extract<31:0>(v4070))
  t475 = extract<63:56>(v4145)
  t476 = extract<55:48>(v4145)
  t477 = extract<47:40>(v4145)
  t478 = extract<39:32>(v4145)
  t479 = extract<31:24>(v4144)
  t480 = extract<23:16>(v4144)
  t481 = extract<15:8>(v4144)
  t482 = (extract<31:0>(v4544) & 0x1)
  t483 = extract<63:56>(v4547)
  t484 = extract<55:48>(v4547)
  t485 = extract<47:40>(v4547)
  t486 = extract<39:32>(v4547)
  t487 = extract<31:24>(v4546)
  t488 = extract<23:16>(v4546)
  t489 = extract<15:8>(v4546)
  t490 = extract<63:56>(v4616)
  t491 = extract<55:48>(v4616)
  t492 = extract<47:40>(v4616)
  t493 = extract<39:32>(v4616)
  t494 = extract<31:24>(v4616)
  t495 = extract<23:16>(v4616)
  t496 = extract<15:8>(v4616)
  t497 = extract<63:56>(v5627)
  t498 = extract<55:48>(v5627)
  t499 = extract<47:40>(v5627)
  t500 = extract<39:32>(v5627)
  t501 = extract<31:24>(v5627)
  t502 = extract<23:16>(v5627)
  t503 = extract<15:8>(v5627)
  t504 = extract<31:0>(v5674)
  t505 = (v5676 & 0x3fffffff)
  t506 = (v5687 & 0x9711351)
  t507 = (v5690 + v5690)
  t508 = extract<31:0>((0x29711351 + v5674))
  t509 = (v5707 & 0x3fffffff)
  t510 = -(v5698)
  t511 = extract<31:0>((v5674 + v5719))
  t512 = (v5727 + 0x29711351)
  t513 = (v5730 & 0x3fffffff)
  t514 = extract<31:0>(v5749)
  t515 = (v5756 & 0x3fffffff)
  t516 = (extract<31:0>(v5771) & 0x3374a12f)
  t517 = (v5739 - v5710)
  t518 = (v5710 - v5679)
  t519 = ((extract<31:0>(v5749) + 0x39ba5097) + zext<?>(v5805))
  t520 = (v5811 - v5778)
  t521 = (v5822 - extract<31:0>(v5801))
  t522 = (v5831 & 0x3fffffff)
  t523 = (v5811 & 0x3fffffff)
  t524 = (v5856 - v5887)
  t525 = (v5778 + extract<31:0>(v5801))
  t526 = -(v5905)
  t527 = (v5914 & 0x3fffffff)
  t528 = (v5887 - v5759)
  t529 = (((extract<7:0>(v5866) + zext<?>(v5956)) - ((((((~(v5795) & ~(v5799)) == 1) ? 0x1 : 0x0) & ((v5928 == 1) ? 0x1 : 0x0)) | (((~(v5897) & ~(v5901)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5873) & 0xb))) + 0x5)
  t530 = zext<?>(v5986)
  t531 = extract<63:56>(v6234)
  t532 = extract<55:48>(v6234)
  t533 = extract<47:40>(v6234)
  t534 = extract<39:32>(v6234)
  t535 = extract<31:24>(v6234)
  t536 = extract<23:16>(v6234)
  t537 = extract<15:8>(v6234)
  t538 = extract<63:56>(v6332)
  t539 = extract<55:48>(v6332)
  t540 = extract<47:40>(v6332)
  t541 = extract<39:32>(v6332)
  t542 = extract<31:24>(v6332)
  t543 = extract<23:16>(v6332)
  t544 = extract<15:8>(v6332)
  t545 = extract<63:56>(v6857)
  t546 = extract<55:48>(v6857)
  t547 = extract<47:40>(v6857)
  t548 = extract<39:32>(v6857)
  t549 = extract<31:24>(v6857)
  t550 = extract<23:16>(v6857)
  t551 = extract<15:8>(v6857)
  t552 = extract<63:56>(v6979)
  t553 = extract<55:48>(v6979)
  t554 = extract<47:40>(v6979)
  t555 = extract<39:32>(v6979)
  t556 = extract<31:24>(v6979)
  t557 = extract<23:16>(v6979)
  t558 = extract<15:8>(v6979)
  t559 = extract<63:56>(v7094)
  t560 = extract<55:48>(v7094)
  t561 = extract<47:40>(v7094)
  t562 = extract<39:32>(v7094)
  t563 = extract<31:24>(v7094)
  t564 = extract<23:16>(v7094)
  t565 = extract<15:8>(v7094)
  t566 = extract<63:56>(v7113)
  t567 = extract<55:48>(v7113)
  t568 = extract<47:40>(v7113)
  t569 = extract<39:32>(v7113)
  t570 = extract<31:24>(v7113)
  t571 = extract<23:16>(v7113)
  t572 = extract<15:8>(v7113)
  t573 = extract<31:0>(v7157)
  t574 = (extract<31:0>(v7157) + zext<?>(v7176))
  t575 = (v7182 - (v7166 + zext<?>(v7200)))
  t576 = extract<31:0>(v7019)
  t577 = extract<63:56>(v7327)
  t578 = extract<55:48>(v7327)
  t579 = extract<47:40>(v7327)
  t580 = extract<39:32>(v7327)
  t581 = extract<31:24>(v7327)
  t582 = extract<23:16>(v7327)
  t583 = extract<15:8>(v7327)
  t584 = (v7312 & 0xffffff)
  t585 = extract<31:0>(v7368)
  t586 = -(v7353)
  t587 = (v7393 + extract<31:0>(v7419))
  t588 = (v7455 & 0xffffff)
  t589 = (v7455 - v7396)
  t590 = (v7474 - extract<31:0>(v7436))
  t591 = (0xffffff & v7483)
  t592 = extract<31:0>(v7523)
  t593 = -(v7466)
  t594 = (extract<31:0>(v7368) + extract<31:0>(v7419))
  t595 = (v7557 & 0xffffff)
  t596 = (extract<31:0>(v7580) & extract<31:0>(v7419))
  t597 = (v7582 | extract<31:0>(v7555))
  t598 = (v7492 - v7466)
  t599 = extract<63:56>(v7617)
  t600 = extract<55:48>(v7617)
  t601 = extract<47:40>(v7617)
  t602 = extract<39:32>(v7617)
  t603 = extract<31:24>(v7617)
  t604 = extract<23:16>(v7617)
  t605 = extract<15:8>(v7617)
  t606 = extract<63:56>(v7643)
  t607 = extract<55:48>(v7643)
  t608 = extract<47:40>(v7643)
  t609 = extract<39:32>(v7643)
  t610 = extract<31:24>(v7643)
  t611 = extract<23:16>(v7643)
  t612 = extract<15:8>(v7643)
  t613 = extract<63:56>(v6917)
  t614 = extract<55:48>(v6917)
  t615 = extract<47:40>(v6917)
  t616 = extract<39:32>(v6917)
  t617 = extract<31:24>(v6917)
  t618 = extract<23:16>(v6917)
  t619 = extract<15:8>(v6917)
  t620 = extract<63:56>(v7667)
  t621 = extract<55:48>(v7667)
  t622 = extract<47:40>(v7667)
  t623 = extract<39:32>(v7667)
  t624 = extract<31:24>(v7667)
  t625 = extract<23:16>(v7667)
  t626 = extract<15:8>(v7667)
  t627 = extract<63:56>(v7680)
  t628 = extract<55:48>(v7680)
  t629 = extract<47:40>(v7680)
  t630 = extract<39:32>(v7680)
  t631 = extract<31:24>(v7680)
  t632 = extract<23:16>(v7680)
  t633 = extract<15:8>(v7680)
  t634 = (v7396 + extract<31:0>(v7436))
  t635 = -(v7695)
  t636 = (v7704 & 0xffffff)
  t637 = (extract<31:0>(v7727) & extract<31:0>(v7436))
  t638 = (v7729 | extract<31:0>(v7693))
  t639 = (v7737 + v7532)
  t640 = (v7754 + v7590)
  t641 = (v7763 - v7745)
  t642 = extract<63:56>(v7818)
  t643 = extract<55:48>(v7818)
  t644 = extract<47:40>(v7818)
  t645 = extract<39:32>(v7818)
  t646 = extract<31:24>(v7818)
  t647 = extract<23:16>(v7818)
  t648 = extract<15:8>(v7818)
  t649 = extract<63:56>(v7867)
  t650 = extract<55:48>(v7867)
  t651 = extract<47:40>(v7867)
  t652 = extract<39:32>(v7867)
  t653 = extract<31:24>(v7867)
  t654 = extract<23:16>(v7867)
  t655 = extract<15:8>(v7867)
  t656 = extract<63:56>(v7970)
  t657 = extract<55:48>(v7970)
  t658 = extract<47:40>(v7970)
  t659 = extract<39:32>(v7970)
  t660 = extract<31:24>(v7970)
  t661 = extract<23:16>(v7970)
  t662 = extract<15:8>(v7970)
  t663 = extract<63:56>(v8094)
  t664 = extract<55:48>(v8094)
  t665 = extract<47:40>(v8094)
  t666 = extract<39:32>(v8094)
  t667 = extract<31:24>(v8094)
  t668 = extract<23:16>(v8094)
  t669 = extract<15:8>(v8094)
  t670 = extract<63:56>(v8194)
  t671 = extract<55:48>(v8194)
  t672 = extract<47:40>(v8194)
  t673 = extract<39:32>(v8194)
  t674 = extract<31:24>(v8194)
  t675 = extract<23:16>(v8194)
  t676 = extract<15:8>(v8194)
  t677 = extract<63:56>(v8215)
  t678 = extract<55:48>(v8215)
  t679 = extract<47:40>(v8215)
  t680 = extract<39:32>(v8215)
  t681 = extract<31:24>(v8215)
  t682 = extract<23:16>(v8215)
  t683 = extract<15:8>(v8215)
  t684 = extract<63:56>(v8268)
  t685 = extract<55:48>(v8268)
  t686 = extract<47:40>(v8268)
  t687 = extract<39:32>(v8268)
  t688 = extract<31:24>(v8268)
  t689 = extract<23:16>(v8268)
  t690 = extract<15:8>(v8268)
  t691 = extract<63:56>(v8405)
  t692 = extract<55:48>(v8405)
  t693 = extract<47:40>(v8405)
  t694 = extract<39:32>(v8405)
  t695 = extract<31:24>(v8405)
  t696 = extract<23:16>(v8405)
  t697 = extract<15:8>(v8405)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14116d82d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b4af65: mov rbp, rsp
    rbp = v2770;

    // 0x140b4af6f: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x140b4af77: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140b4af86: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140b4afc5: add rdx, rcx
    rdx = t1;

    // 0x140b4afcf: mov rax, rcx
    rax = v2875;

    // 0x140b4afd2: sub rax, rdx
    rax = t2;

    // 0x140b4afdf: add r8, rax
    r8 = t3;

    // 0x140b4afe2: imul r8, rdi
    r8 = v2889;

    // 0x140b4b016: mov r9, r10
    r9 = v2792;

    // 0x140b4b019: mov r13, r10
    r13 = v2792;

    // 0x140b4b023: sub r9, rdx
    r9 = t4;

    // 0x140b4b026: add r9, rsi
    r9 = t5;

    // 0x140b4b029: sub r9, r8
    r9 = t6;

    // 0x140b4b036: add rsi, r9
    rsi = t7;

    // 0x140b4b039: mov r9, qword ptr [r12]
    r9 = v2710;

    // 0x140b4b044: add r8, rdx
    r8 = t8;

    // 0x140b4b047: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x140b4b054: add r8, rsi
    r8 = v3005;

    // 0x140b4b057: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x140b4b065: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x140b4b06a: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140b4b076: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x140b4b07e: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x140b4b08a: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140b4b099: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x140b4b0a5: mov r14, qword ptr [r12 + 0x120]
    r14 = v2057;

    // 0x140b4b0b4: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x140b4b0c0: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x140b4b0cc: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140b4b0fd: mov r8, rcx
    r8 = v3185;

    // 0x140b4b110: imul r10, rdi
    r10 = v3205;

    // 0x140b4b13e: add rdx, r11
    rdx = v3260;

    // 0x140b4b170: imul rcx, rdi
    rcx = v3314;

    // 0x140b4b189: add r8, r14
    r8 = t9;

    // 0x140b4b18c: sub r8, rcx
    r8 = t10;

    // 0x140b4b192: imul r8, rdx
    r8 = v3361;

    // 0x140b4b1a6: sub r10, r8
    r10 = t11;

    // 0x140b4b1b3: add r11, r10
    r11 = t12;

    // 0x140b4b1c0: add rcx, r8
    rcx = t13;

    // 0x140b4b1c7: add rcx, r11
    rcx = v3435;

    // 0x140b4b209: imul r14, rdi
    r14 = v3498;

    // 0x140b4b22d: imul r8, rdx
    r8 = v3537;

    // 0x140b4b25b: mov r13, rax
    r13 = v2932;

    // 0x140b4b262: add r14, r10
    r14 = v3592;

    // 0x140b4b276: mov rax, r15
    rax = v2807;

    // 0x140b4b299: imul r10, rdi
    r10 = v3666;

    // 0x140b4b2a4: mov r8, r11
    r8 = v3457;

    // 0x140b4b2c7: imul r11, rdx
    r11 = v3700;

    // 0x140b4b2ef: add rcx, r10
    rcx = v3765;

    // 0x140b4b303: mov r10, qword ptr [rbp - 8]
    r10 = v3135;

    // 0x140b4b307: mov r11, r10
    r11 = v3790;

    // 0x140b4b30a: xor r11, r8
    r11 = t14;

    // 0x140b4b30d: imul r11, r8
    r11 = t15;

    // 0x140b4b311: mov rcx, r11
    rcx = v3801;

    // 0x140b4b314: shr rcx, 0x3c
    rcx = t16;

    // 0x140b4b318: mov r15, r11
    r15 = v3801;

    // 0x140b4b31b: shr r15, 0x20
    r15 = t17;

    // 0x140b4b31f: shr r15, cl
    r15 = t18;

    // 0x140b4b32c: mov r14, r10
    r14 = v3790;

    // 0x140b4b32f: mov r13, r10
    r13 = v3790;

    // 0x140b4b332: xor r14, rbx
    r14 = t19;

    // 0x140b4b335: imul r14, rbx
    r14 = t20;

    // 0x140b4b339: mov rcx, r14
    rcx = v3843;

    // 0x140b4b33c: shr rcx, 0x3c
    rcx = t21;

    // 0x140b4b340: mov r10, r14
    r10 = v3843;

    // 0x140b4b343: shr r10, 0x20
    r10 = t22;

    // 0x140b4b347: shr r10, cl
    r10 = t23;

    // 0x140b4b34a: xor r15, r11
    r15 = t24;

    // 0x140b4b34d: imul r15, r8
    r15 = t25;

    // 0x140b4b351: xor r10, r14
    r10 = t26;

    // 0x140b4b354: imul r10, rbx
    r10 = t27;

    // 0x140b4b362: mov rbx, r13
    rbx = v3834;

    // 0x140b4b365: xor rbx, r11
    rbx = t28;

    // 0x140b4b368: imul rbx, r11
    rbx = t29;

    // 0x140b4b36c: mov rcx, rbx
    rcx = v3905;

    // 0x140b4b36f: shr rcx, 0x3c
    rcx = t30;

    // 0x140b4b373: mov r8, rbx
    r8 = v3905;

    // 0x140b4b376: shr r8, 0x20
    r8 = t31;

    // 0x140b4b37a: shr r8, cl
    r8 = t32;

    // 0x140b4b37d: xor r8, rbx
    r8 = t33;

    // 0x140b4b380: imul r8, r11
    r8 = t34;

    // 0x140b4b384: xor r8, r10
    r8 = t35;

    // 0x140b4b391: mov rbx, r13
    rbx = v3834;

    // 0x140b4b394: xor rbx, r11
    rbx = t36;

    // 0x140b4b397: imul rbx, r11
    rbx = t37;

    // 0x140b4b39b: mov rcx, rbx
    rcx = v3963;

    // 0x140b4b39e: shr rcx, 0x3c
    rcx = t38;

    // 0x140b4b3a2: mov r14, rbx
    r14 = v3963;

    // 0x140b4b3a5: shr r14, 0x20
    r14 = t39;

    // 0x140b4b3a9: shr r14, cl
    r14 = t40;

    // 0x140b4b3b6: xor rcx, r8
    rcx = t41;

    // 0x140b4b3b9: xor r14, rbx
    r14 = t42;

    // 0x140b4b3bc: imul r14, r11
    r14 = t43;

    // 0x140b4b3c0: xor r14, r10
    r14 = t44;

    // 0x140b4b3cd: xor r11, r14
    r11 = t45;

    // 0x140b4b3d0: xor r15, r10
    r15 = t46;

    // 0x140b4b3e4: add r8, r15
    r8 = t47;

    // 0x140b4b3e9: or r11, rcx
    r11 = t48;

    // 0x140b4b3ec: sete bl
    rbx = t49;

    // 0x140b4b3f9: mov r14, r13
    r14 = v3834;

    // 0x140b4b3fc: xor r14, r11
    r14 = t50;

    // 0x140b4b3ff: imul r14, r11
    r14 = t51;

    // 0x140b4b403: mov rcx, r14
    rcx = v4083;

    // 0x140b4b406: shr rcx, 0x3c
    rcx = t52;

    // 0x140b4b40a: mov r15, r14
    r15 = v4083;

    // 0x140b4b40d: shr r15, 0x20
    r15 = t53;

    // 0x140b4b411: shr r15, cl
    r15 = t54;

    // 0x140b4b414: xor r15, r14
    r15 = t55;

    // 0x140b4b417: imul r15, r11
    r15 = t56;

    // 0x140b4b41b: xor r15, r10
    r15 = t57;

    // 0x140b4b430: sete cl
    rcx = t58;

    // 0x140b4b433: and ecx, ebx
    rcx = t59;

    // 0x140b4b435: mov r13, rcx
    r13 = v4145;

    // 0x140b4b446: mov r11, r9
    r11 = v3053;

    // 0x140b4b449: xor r11, r10
    r11 = t60;

    // 0x140b4b44c: imul r11, r10
    r11 = t61;

    // 0x140b4b450: mov rcx, r11
    rcx = v4176;

    // 0x140b4b453: shr rcx, 0x3c
    rcx = t62;

    // 0x140b4b457: mov rbx, r11
    rbx = v4176;

    // 0x140b4b45a: shr rbx, 0x20
    rbx = t63;

    // 0x140b4b45e: shr rbx, cl
    rbx = t64;

    // 0x140b4b472: mov r12, r9
    r12 = v3053;

    // 0x140b4b475: xor r12, r14
    r12 = t65;

    // 0x140b4b478: imul r12, r14
    r12 = t66;

    // 0x140b4b47c: mov rcx, r12
    rcx = v4227;

    // 0x140b4b47f: shr rcx, 0x3c
    rcx = t67;

    // 0x140b4b483: mov r15, r12
    r15 = v4227;

    // 0x140b4b486: shr r15, 0x20
    r15 = t68;

    // 0x140b4b48a: shr r15, cl
    r15 = t69;

    // 0x140b4b48d: xor rbx, r11
    rbx = t70;

    // 0x140b4b490: imul rbx, r10
    rbx = t71;

    // 0x140b4b494: xor r15, r12
    r15 = t72;

    // 0x140b4b497: imul r15, r14
    r15 = t73;

    // 0x140b4b49b: imul r8, r13
    r8 = t74;

    // 0x140b4b4ad: sub r10, r8
    r10 = t75;

    // 0x140b4b4ba: imul r10, rcx
    r10 = v4293;

    // 0x140b4b4be: xor rbx, r15
    rbx = t76;

    // 0x140b4b4cd: xor r11, rbx
    r11 = t77;

    // 0x140b4b4d0: setne cl
    rcx = t78;

    // 0x140b4b4e4: mov r14, r9
    r14 = v3053;

    // 0x140b4b4e7: xor r14, rbx
    r14 = t79;

    // 0x140b4b4ea: imul r14, rbx
    r14 = t80;

    // 0x140b4b4ee: mov rcx, r14
    rcx = v4365;

    // 0x140b4b4f1: shr rcx, 0x3c
    rcx = t81;

    // 0x140b4b4f5: mov r12, r14
    r12 = v4365;

    // 0x140b4b4f8: shr r12, 0x20
    r12 = t82;

    // 0x140b4b4fc: shr r12, cl
    r12 = t83;

    // 0x140b4b4ff: xor r12, r14
    r12 = t84;

    // 0x140b4b502: imul r12, rbx
    r12 = t85;

    // 0x140b4b506: xor r12, r15
    r12 = t86;

    // 0x140b4b515: xor rbx, r12
    rbx = t87;

    // 0x140b4b518: setne cl
    rcx = t88;

    // 0x140b4b52c: mov r12, r9
    r12 = v3053;

    // 0x140b4b52f: xor r12, r14
    r12 = t89;

    // 0x140b4b532: imul r12, r14
    r12 = t90;

    // 0x140b4b536: mov rcx, r12
    rcx = v4452;

    // 0x140b4b539: shr rcx, 0x3c
    rcx = t91;

    // 0x140b4b53d: mov r13, r12
    r13 = v4452;

    // 0x140b4b540: shr r13, 0x20
    r13 = t92;

    // 0x140b4b544: shr r13, cl
    r13 = t93;

    // 0x140b4b547: xor r13, r12
    r13 = t94;

    // 0x140b4b54a: imul r13, r14
    r13 = t95;

    // 0x140b4b54e: xor r13, r15
    r13 = t96;

    // 0x140b4b55e: xor rcx, r13
    rcx = t97;

    // 0x140b4b561: setne r14b
    r14 = t98;

    // 0x140b4b56c: or rbx, r11
    rbx = t99;

    // 0x140b4b56f: or rbx, rcx
    rbx = t100;

    // 0x140b4b577: sete cl
    rcx = t101;

    // 0x140b4b57a: and ecx, edi
    rcx = t102;

    // 0x140b4b57c: mov rbx, rcx
    rbx = v4547;

    // 0x140b4b58d: xor r9, rdi
    r9 = t103;

    // 0x140b4b590: imul r9, rdi
    r9 = t104;

    // 0x140b4b594: mov rcx, r9
    rcx = v4576;

    // 0x140b4b597: shr rcx, 0x3c
    rcx = t105;

    // 0x140b4b59b: mov r11, r9
    r11 = v4576;

    // 0x140b4b59e: shr r11, 0x20
    r11 = t106;

    // 0x140b4b5a2: shr r11, cl
    r11 = t107;

    // 0x140b4b5a5: xor r11, r9
    r11 = t108;

    // 0x140b4b5a8: imul r11, rdi
    r11 = t109;

    // 0x140b4b5ac: xor r11, r15
    r11 = t110;

    // 0x140b4b5b6: add r10, r8
    r10 = t111;

    // 0x140b4b5b9: mov rcx, r11
    rcx = v4616;

    // 0x140b4b5bc: sub rcx, r10
    rcx = t112;

    // 0x140b4b5c9: add r8, rcx
    r8 = t113;

    // 0x140b4b5d6: mov r11, rsi
    r11 = v3051;

    // 0x140b4b5e0: mov rcx, r11
    rcx = v4673;

    // 0x140b4b5e7: mov rdi, r11
    rdi = v4673;

    // 0x140b4b5f1: imul r8, rbx
    r8 = t114;

    // 0x140b4b5f5: add r8, r10
    r8 = t115;

    // 0x140b4b609: mov r11, rsi
    r11 = v3051;

    // 0x140b4b613: mov rcx, r11
    rcx = v4736;

    // 0x140b4b61a: mov r9, r11
    r9 = v4736;

    // 0x140b4b638: mov r11, rsi
    r11 = v3051;

    // 0x140b4b642: mov rcx, r11
    rcx = v4794;

    // 0x140b4b649: mov rbx, r11
    rbx = v4794;

    // 0x140b4b684: mov r11, rsi
    r11 = v3051;

    // 0x140b4b68e: mov rcx, r11
    rcx = v4877;

    // 0x140b4b695: mov rbx, r11
    rbx = v4877;

    // 0x140b4b6b8: mov r14, rax
    r14 = v3638;

    // 0x140b4b6c8: sub r10, r8
    r10 = t116;

    // 0x140b4b6d2: imul r10, rax
    r10 = v4946;

    // 0x140b4b6f1: mov rcx, rsi
    rcx = v4996;

    // 0x140b4b6f8: mov rbx, rsi
    rbx = v4996;

    // 0x140b4b705: mov rax, r11
    rax = v5025;

    // 0x140b4b71d: mov rdi, rbx
    rdi = v5056;

    // 0x140b4b720: sub rdi, r8
    rdi = t117;

    // 0x140b4b723: sub rdi, r10
    rdi = t118;

    // 0x140b4b730: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3163;

    // 0x140b4b734: mov r11, rbx
    r11 = v5094;

    // 0x140b4b737: xor r11, r9
    r11 = v5092;

    // 0x140b4b73e: mov rcx, r11
    rcx = v5105;

    // 0x140b4b745: mov rsi, r11
    rsi = v5105;

    // 0x140b4b759: add rdx, rdi
    rdx = t119;

    // 0x140b4b76d: mov r9, rbx
    r9 = v5094;

    // 0x140b4b770: xor r9, rdi
    r9 = v5155;

    // 0x140b4b777: mov rcx, r9
    rcx = v5166;

    // 0x140b4b77e: mov r11, r9
    r11 = v5166;

    // 0x140b4b7a9: mov r11, rbx
    r11 = v5094;

    // 0x140b4b7ac: mov r13, rbx
    r13 = v5094;

    // 0x140b4b7af: xor r11, rdi
    r11 = v5222;

    // 0x140b4b7b6: mov rcx, r11
    rcx = v5235;

    // 0x140b4b7bd: mov rbx, r11
    rbx = v5235;

    // 0x140b4b7e5: mov r15, r14
    r15 = v4935;

    // 0x140b4b7ef: mov rax, qword ptr [rbp - 0x10]
    rax = v2932;

    // 0x140b4b7f5: lea r11, [r10 + rdx]
    r11 = v4967;

    // 0x140b4b7f9: add r11, r8
    r11 = t120;

    // 0x140b4b806: sub rdi, r11
    rdi = t121;

    // 0x140b4b809: mov r12, r11
    r12 = v5321;

    // 0x140b4b82b: mov r11, r13
    r11 = v5226;

    // 0x140b4b82e: xor r11, r9
    r11 = v5367;

    // 0x140b4b835: mov rcx, r11
    rcx = v5378;

    // 0x140b4b83c: mov r14, r11
    r14 = v5378;

    // 0x140b4b86c: mov rbx, rcx
    rbx = v5448;

    // 0x140b4b87d: mov r9, r13
    r9 = v5226;

    // 0x140b4b880: xor r9, rax
    r9 = v5468;

    // 0x140b4b887: mov rcx, r9
    rcx = v5479;

    // 0x140b4b88e: mov r11, r9
    r11 = v5479;

    // 0x140b4b8a9: mov rax, r11
    rax = v5519;

    // 0x140b4b8ac: sub rax, r8
    rax = t122;

    // 0x140b4b8af: sub rax, r10
    rax = t123;

    // 0x140b4b8b2: sub rax, rdx
    rax = v5547;

    // 0x140b4b8b5: sub rax, rdi
    rax = v5555;

    // 0x140b4b8c2: add rdx, rax
    rdx = t124;

    // 0x140b4b8c5: add r12, qword ptr [rbp - 0xd8]
    r12 = t125;

    // 0x140b4b8cc: add r12, rdi
    r12 = v5581;

    // 0x140b4b8dc: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3282;

    // 0x140b4b8e3: add r12, rdx
    r12 = v5589;

    // 0x140b4b8ed: mov r13, qword ptr [rbp - 0x38]
    r13 = v3013;

    // 0x140b4b8f1: mov rsi, r13
    rsi = v5646;

    // 0x140b4b8f4: sub rsi, rbx
    rsi = v5648;

    // 0x140b4b8f7: mov r15, qword ptr [rbp - 0x30]
    r15 = v4145;

    // 0x140b4b8fb: imul r15, rsi
    r15 = t126;

    // 0x140b4b8ff: add rbx, r15
    rbx = v5660;

    // 0x140b4b908: mov r8, qword ptr [rbp - 0x28]
    r8 = v3055;

    // 0x140b4b90c: mov r10d, r8d
    r10 = t127;

    // 0x140b4b90f: and r10d, r12d
    r10 = t128;

    // 0x140b4b912: mov eax, r8d
    rax = t129;

    // 0x140b4b915: and eax, 0x9711351
    rax = t130;

    // 0x140b4b91a: add eax, eax
    rax = t131;

    // 0x140b4b91c: lea r11d, [r8 + 0x29711351]
    r11 = t132;

    // 0x140b4b923: and r11d, r12d
    r11 = t133;

    // 0x140b4b926: neg eax
    rax = t134;

    // 0x140b4b928: lea edx, [r8 + rax]
    rdx = t135;

    // 0x140b4b92c: add edx, 0x29711351
    rdx = t136;

    // 0x140b4b932: and edx, r12d
    rdx = t137;

    // 0x140b4b935: mov rdi, r8
    rdi = v5674;

    // 0x140b4b938: shr rdi, 0x1e
    rdi = t138;

    // 0x140b4b93c: mov ecx, edi
    rcx = t139;

    // 0x140b4b93e: and ecx, r12d
    rcx = t140;

    // 0x140b4b941: mov r9, r8
    r9 = v5674;

    // 0x140b4b944: mov rax, r8
    rax = v5674;

    // 0x140b4b947: shr r9, 0x1d
    r9 = t141;

    // 0x140b4b94b: and r9d, 0x3374a12f
    r9 = t142;

    // 0x140b4b958: seta r8b
    r8 = t143;

    // 0x140b4b95f: adc edi, 0x39ba5097
    rdi = t144;

    // 0x140b4b965: mov r10d, edi
    r10 = t144;

    // 0x140b4b968: sub r10d, r9d
    r10 = t145;

    // 0x140b4b96b: sub r10d, r8d
    r10 = t146;

    // 0x140b4b96e: mov r11d, r10d
    r11 = t146;

    // 0x140b4b971: shl r10, 0x1e
    r10 = t147;

    // 0x140b4b975: or rdx, r10
    rdx = t148;

    // 0x140b4b978: and r11d, r12d
    r11 = t149;

    // 0x140b4b97b: mov r10, rax
    r10 = v5769;

    // 0x140b4b97e: shr r10, 0x3c
    r10 = t150;

    // 0x140b4b982: shr rax, 0x3b
    rax = t151;

    // 0x140b4b986: and al, 0xb
    rax = t152;

    // 0x140b4b988: and edi, r12d
    rdi = t153;

    // 0x140b4b98e: seta r11b
    r11 = t154;

    // 0x140b4b992: add r9d, r8d
    r9 = t155;

    // 0x140b4b995: neg r9d
    r9 = t156;

    // 0x140b4b99f: sete r9b
    r9 = t157;

    // 0x140b4b9a3: and r8b, r9b
    r8 = t158;

    // 0x140b4b9a6: or r8b, r11b
    r8 = t159;

    // 0x140b4b9a9: add r8b, al
    r8 = t160;

    // 0x140b4b9ae: adc r10b, 0
    r10 = t161;

    // 0x140b4b9b2: sub r10b, r8b
    r10 = t162;

    // 0x140b4b9b5: add r10b, 5
    r10 = t163;

    // 0x140b4b9b9: movzx edi, r10b
    rdi = t164;

    // 0x140b4b9bd: shl rdi, 0x3c
    rdi = t165;

    // 0x140b4b9cb: and rdx, rax
    rdx = t166;

    // 0x140b4b9ce: sub rdx, rbx
    rdx = t167;

    // 0x140b4b9d1: add rdx, rdi
    rdx = t168;

    // 0x140b4b9de: imul rdi, r13
    rdi = t169;

    // 0x140b4b9e2: imul rdx, qword ptr [rbp - 0x90]
    rdx = v6014;

    // 0x140b4b9ea: add r15, rdx
    r15 = t170;

    // 0x140b4b9ed: sub rsi, r15
    rsi = t171;

    // 0x140b4b9f0: sub rdi, rbx
    rdi = t172;

    // 0x140b4b9f3: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4935;

    // 0x140b4ba00: mov r9, qword ptr [rbp - 0x80]
    r9 = v3282;

    // 0x140b4ba07: mov r8, qword ptr [rbp - 0x18]
    r8 = v3096;

    // 0x140b4ba0b: sub r8, rbx
    r8 = t173;

    // 0x140b4ba0e: sub r9, rbx
    r9 = t174;

    // 0x140b4ba11: lea rcx, [rbx + rdx]
    rcx = t175;

    // 0x140b4ba15: sub rdi, rdx
    rdi = t176;

    // 0x140b4ba18: sub r8, rdx
    r8 = t177;

    // 0x140b4ba1b: sub r9, rdx
    r9 = t178;

    // 0x140b4ba1e: imul rdi, qword ptr [rbp - 0x68]
    rdi = t179;

    // 0x140b4ba23: add rcx, rdi
    rcx = t180;

    // 0x140b4ba26: sub r8, rdi
    r8 = t181;

    // 0x140b4ba29: sub rsi, rdi
    rsi = t182;

    // 0x140b4ba2c: sub r9, rdi
    r9 = t183;

    // 0x140b4ba2f: imul r8, qword ptr [rbp - 0x78]
    r8 = v6138;

    // 0x140b4ba34: add rcx, r8
    rcx = t184;

    // 0x140b4ba37: sub rsi, r8
    rsi = t185;

    // 0x140b4ba3a: sub r9, r8
    r9 = t186;

    // 0x140b4ba42: add rcx, rsi
    rcx = v6166;

    // 0x140b4ba45: sub r9, rsi
    r9 = v6182;

    // 0x140b4ba48: mov rax, qword ptr [rbp - 0x10]
    rax = v5448;

    // 0x140b4ba4c: or rax, qword ptr [rbp - 0xa0]
    rax = v5341;

    // 0x140b4ba5b: add r9, rcx
    r9 = v6194;

    // 0x140b4ba67: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3083;

    // 0x140b4ba6e: mov r8, rcx
    r8 = v6255;

    // 0x140b4ba82: mov rax, r10
    rax = v6280;

    // 0x140b4ba90: mov rsi, rdx
    rsi = v6293;

    // 0x140b4ba9e: add rsi, r15
    rsi = v6306;

    // 0x140b4baa1: mov r11, rsi
    r11 = v6310;

    // 0x140b4baa4: add rsi, rax
    rsi = v6286;

    // 0x140b4baa7: mov r9, qword ptr [rbp - 0x20]
    r9 = v3038;

    // 0x140b4baab: mov r13, qword ptr [rbp - 0x40]
    r13 = v3122;

    // 0x140b4baaf: sub r9, r13
    r9 = t187;

    // 0x140b4bab6: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4145;

    // 0x140b4baba: imul rdi, r9
    rdi = t188;

    // 0x140b4babe: add r13, rdi
    r13 = t189;

    // 0x140b4bb21: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3083;

    // 0x140b4bb39: mov rdx, rax
    rdx = v6374;

    // 0x140b4bbcd: sub r9, r13
    r9 = t190;

    // 0x140b4bbd0: add r9, rax
    r9 = t191;

    // 0x140b4bbd3: mov r8, qword ptr [rbp - 0x90]
    r8 = v4301;

    // 0x140b4bbda: imul r9, r8
    r9 = v6812;

    // 0x140b4bbde: add rdi, r9
    rdi = t192;

    // 0x140b4bbe1: add r9, r13
    r9 = t193;

    // 0x140b4bbe4: mov rax, qword ptr [rbp - 0x70]
    rax = v5025;

    // 0x140b4bbe8: or rax, qword ptr [rbp - 0x78]
    rax = v4954;

    // 0x140b4bbec: mov rcx, rax
    rcx = v6844;

    // 0x140b4bbef: mov rdx, rax
    rdx = v6844;

    // 0x140b4bbf2: mov r11, qword ptr [rbp - 0x68]
    r11 = v4547;

    // 0x140b4bbf6: or rcx, r11
    rcx = t194;

    // 0x140b4bbfd: mov rax, qword ptr [rbp - 0x20]
    rax = v6332;

    // 0x140b4bc01: sub rax, rdi
    rax = t195;

    // 0x140b4bc04: imul rax, rcx
    rax = t196;

    // 0x140b4bc08: add rdi, rax
    rdi = t197;

    // 0x140b4bc0b: add r9, rax
    r9 = t198;

    // 0x140b4bc0e: neg rdi
    rdi = t199;

    // 0x140b4bc16: add r9, rdi
    r9 = v6897;

    // 0x140b4bc19: mov rax, qword ptr [rbp - 0xf8]
    rax = v4428;

    // 0x140b4bc20: or rax, qword ptr [rbp - 0xf0]
    rax = t200;

    // 0x140b4bc27: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4341;

    // 0x140b4bc2e: or rcx, rax
    rcx = t201;

    // 0x140b4bc31: or rcx, qword ptr [rbp - 0x48]
    rcx = v6936;

    // 0x140b4bc35: or rcx, qword ptr [rbp - 0xa0]
    rcx = v6943;

    // 0x140b4bc3c: or rcx, rdx
    rcx = t202;

    // 0x140b4bc3f: mov r14, rdx
    r14 = v6853;

    // 0x140b4bc49: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5448;

    // 0x140b4bc4d: or rcx, rdi
    rcx = v6957;

    // 0x140b4bc61: imul rax, rcx
    rax = t203;

    // 0x140b4bc6f: add rcx, rax
    rcx = t204;

    // 0x140b4bc72: mov rbx, rcx
    rbx = v7005;

    // 0x140b4bc75: mov r13, qword ptr [rbp - 0x80]
    r13 = v3282;

    // 0x140b4bc79: mov rdx, r13
    rdx = v7015;

    // 0x140b4bc7c: mov r15, qword ptr [rbp - 8]
    r15 = v3135;

    // 0x140b4bc80: or rdx, r15
    rdx = v7019;

    // 0x140b4bc83: lea rax, [r15 + r13]
    rax = v7019;

    // 0x140b4bc87: mov rcx, rax
    rcx = v7028;

    // 0x140b4bc8d: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4935;

    // 0x140b4bc99: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3163;

    // 0x140b4bc9d: mov r10, qword ptr [rbp - 0x28]
    r10 = v3055;

    // 0x140b4bca1: sub r10, rsi
    r10 = v7053;

    // 0x140b4bcaa: or rdx, rdi
    rdx = v7065;

    // 0x140b4bcb1: imul r10, rdx
    r10 = v7055;

    // 0x140b4bcb5: add r10, rsi
    r10 = v7090;

    // 0x140b4bcbc: imul rbx, qword ptr [rbp - 0xc8]
    rbx = t205;

    // 0x140b4bcd2: mov rsi, r13
    rsi = v7015;

    // 0x140b4bcd8: and rcx, rdx
    rcx = t206;

    // 0x140b4bcdb: mov r10, r13
    r10 = v7015;

    // 0x140b4bce2: mov rdi, r15
    rdi = v7019;

    // 0x140b4bce5: shr rdi, 0x28
    rdi = t207;

    // 0x140b4bcec: or ebx, edi
    rbx = t208;

    // 0x140b4bcf1: adc r10d, edi
    r10 = t209;

    // 0x140b4bcfa: sbb r10d, ebx
    r10 = t210;

    // 0x140b4bcfd: shl r10, 0x28
    r10 = t211;

    // 0x140b4bd01: or r10, rax
    r10 = v7215;

    // 0x140b4bd0e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3070;

    // 0x140b4bd12: imul rax, rdx
    rax = t212;

    // 0x140b4bd16: sub rdx, r10
    rdx = t213;

    // 0x140b4bd19: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4145;

    // 0x140b4bd1d: or rcx, r8
    rcx = t214;

    // 0x140b4bd20: imul rcx, rdx
    rcx = t215;

    // 0x140b4bd24: add r10, rcx
    r10 = t216;

    // 0x140b4bd27: sub rax, r10
    rax = t217;

    // 0x140b4bd2a: imul rax, r11
    rax = t218;

    // 0x140b4bd2e: add r10, rax
    r10 = t219;

    // 0x140b4bd31: add rax, rcx
    rax = t220;

    // 0x140b4bd34: sub rdx, rax
    rdx = t221;

    // 0x140b4bd3a: or eax, r15d
    rax = t222;

    // 0x140b4bd3d: lea esi, [r15 + r13]
    rsi = t223;

    // 0x140b4bd41: mov rdi, r15
    rdi = v7019;

    // 0x140b4bd44: mov ecx, esi
    rcx = t223;

    // 0x140b4bd48: imul rdx, r14
    rdx = v7294;

    // 0x140b4bd5a: and ecx, edx
    rcx = t224;

    // 0x140b4bd5e: shr rdi, 0x18
    rdi = t225;

    // 0x140b4bd62: mov r11, r13
    r11 = v7015;

    // 0x140b4bd6f: lea ebx, [r11 + rdi]
    rbx = t226;

    // 0x140b4bd73: or r11d, edi
    r11 = t227;

    // 0x140b4bd7b: seta r14b
    r14 = t228;

    // 0x140b4bd84: seta r8b
    r8 = t229;

    // 0x140b4bd92: mov rax, qword ptr [rbp - 0x120]
    rax = v3617;

    // 0x140b4bd99: mov r15, qword ptr [rbp - 0x110]
    r15 = v3769;

    // 0x140b4bda4: add ebx, r14d
    rbx = t230;

    // 0x140b4bda7: mov ecx, ebx
    rcx = t230;

    // 0x140b4bda9: and ecx, edx
    rcx = t231;

    // 0x140b4bdab: sub ebx, r11d
    rbx = t232;

    // 0x140b4bdae: sub ebx, r8d
    rbx = t233;

    // 0x140b4bdb1: and edx, ebx
    rdx = t234;

    // 0x140b4bdb3: shl rbx, 0x18
    rbx = t235;

    // 0x140b4bdb7: or rsi, rbx
    rsi = v7500;

    // 0x140b4bdbe: mov r15, qword ptr [rbp - 8]
    r15 = v3135;

    // 0x140b4bdc2: shr r15, 0x30
    r15 = t236;

    // 0x140b4bdc9: or ebx, r15d
    rbx = t237;

    // 0x140b4bdd1: seta al
    rax = t238;

    // 0x140b4bdd4: add edi, r14d
    rdi = t239;

    // 0x140b4bde0: sete r12b
    r12 = t240;

    // 0x140b4bde4: and r12d, r14d
    r12 = t241;

    // 0x140b4bde7: or r12d, eax
    r12 = t242;

    // 0x140b4bdf8: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5627;

    // 0x140b4bdff: lea rdx, [r14 + rcx + 0x330d9]
    rdx = t243;

    // 0x140b4be0b: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2673;

    // 0x140b4be15: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6234;

    // 0x140b4be21: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7094;

    // 0x140b4be2c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7113;

    // 0x140b4be37: seta al
    rax = t244;

    // 0x140b4be3a: add r11d, r8d
    r11 = t245;

    // 0x140b4be3d: neg r11d
    r11 = t246;

    // 0x140b4be49: sete cl
    rcx = t247;

    // 0x140b4be4c: and ecx, r8d
    rcx = t248;

    // 0x140b4be4f: or ecx, eax
    rcx = t249;

    // 0x140b4be51: add ecx, ebx
    rcx = t250;

    // 0x140b4be53: add r13d, r15d
    r13 = t251;

    // 0x140b4be56: add r13d, r12d
    r13 = t252;

    // 0x140b4be59: sub r13d, ecx
    r13 = t253;

    // 0x140b4be66: and rdx, rsi
    rdx = t254;

    // 0x140b4be69: shl r13, 0x30
    r13 = t255;

    // 0x140b4be6d: or rdx, r13
    rdx = t256;

    // 0x140b4be70: mov rax, qword ptr [rbp - 8]
    rax = v3135;

    // 0x140b4be74: sub rax, rdx
    rax = t257;

    // 0x140b4be77: imul rax, qword ptr [rbp - 0x50]
    rax = v7806;

    // 0x140b4be7c: add rax, rdx
    rax = t258;

    // 0x140b4be83: sub rdx, r10
    rdx = t259;

    // 0x140b4be86: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7327;

    // 0x140b4be8a: sub rdx, rcx
    rdx = t260;

    // 0x140b4be92: add rdx, r10
    rdx = v7278;

    // 0x140b4be95: add rdx, rcx
    rdx = t261;

    // 0x140b4bea9: imul rax, qword ptr [rbp - 0x98]
    rax = t262;

    // 0x140b4bebb: add rcx, rax
    rcx = t263;

    // 0x140b4befc: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3109;

    // 0x140b4bf03: imul rsi, r11
    rsi = t264;

    // 0x140b4bf07: add rsi, rax
    rsi = t265;

    // 0x140b4bf0a: mov r9, qword ptr [rbp - 0x90]
    r9 = v4301;

    // 0x140b4bf11: imul rsi, r9
    rsi = v7952;

    // 0x140b4bf15: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3148;

    // 0x140b4bf1c: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3457;

    // 0x140b4bf23: sub rdx, rcx
    rdx = v7966;

    // 0x140b4bf2d: mov r13, qword ptr [rbp - 0x30]
    r13 = v4145;

    // 0x140b4bf31: mov r8, r13
    r8 = v7989;

    // 0x140b4bf34: imul r8, rdx
    r8 = t266;

    // 0x140b4bf38: sub rax, rcx
    rax = v7936;

    // 0x140b4bf3b: sub rax, r8
    rax = t267;

    // 0x140b4bf3e: imul rax, r9
    rax = v8005;

    // 0x140b4bf4c: imul rdi, r13
    rdi = t268;

    // 0x140b4bf5a: add rbx, rdi
    rbx = t269;

    // 0x140b4bf5d: imul rbx, r9
    rbx = v8025;

    // 0x140b4bf61: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5341;

    // 0x140b4bf68: or r9, rdx
    r9 = v7960;

    // 0x140b4bf6b: mov r12, qword ptr [rbp - 0x68]
    r12 = v4547;

    // 0x140b4bf6f: or r9, r12
    r9 = t270;

    // 0x140b4bf72: or r9, qword ptr [rbp - 0xe0]
    r9 = t271;

    // 0x140b4bf79: mov r10, qword ptr [rbp - 0x138]
    r10 = v2794;

    // 0x140b4bf80: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3163;

    // 0x140b4bf84: sub r10, rcx
    r10 = v8062;

    // 0x140b4bf87: or r9, r13
    r9 = t272;

    // 0x140b4bf8a: mov r15, qword ptr [rbp - 0x10]
    r15 = v5448;

    // 0x140b4bf8e: or r9, r15
    r9 = v8074;

    // 0x140b4bf91: imul r9, r10
    r9 = t273;

    // 0x140b4bf95: add r9, rcx
    r9 = v8090;

    // 0x140b4bf98: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2673;

    // 0x140b4bfb0: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3109;

    // 0x140b4bfb7: imul r9, r10
    r9 = t274;

    // 0x140b4bfbe: imul r11, r10
    r11 = t275;

    // 0x140b4bfc2: add r9, rsi
    r9 = t276;

    // 0x140b4bfc5: sub r11, rsi
    r11 = t277;

    // 0x140b4bfc8: add rax, r8
    rax = t278;

    // 0x140b4bfcb: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7970;

    // 0x140b4bfd2: sub r8, rax
    r8 = t279;

    // 0x140b4bfd5: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6857;

    // 0x140b4bfd9: imul r8, rsi
    r8 = t280;

    // 0x140b4bfdd: or rsi, rdx
    rsi = v8168;

    // 0x140b4bfe0: mov r10, rdx
    r10 = v8037;

    // 0x140b4bfe3: or rsi, r15
    rsi = v8174;

    // 0x140b4bfe6: imul rsi, r11
    rsi = t281;

    // 0x140b4bfea: add rsi, r9
    rsi = t282;

    // 0x140b4bfed: mov r11, rcx
    r11 = v8102;

    // 0x140b4bff7: mov rcx, qword ptr [rbp - 8]
    rcx = v7818;

    // 0x140b4c002: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3457;

    // 0x140b4c009: add rsi, rax
    rsi = v8150;

    // 0x140b4c00c: mov rcx, r8
    rcx = v8170;

    // 0x140b4c00f: add rsi, r8
    rsi = t283;

    // 0x140b4c012: add rcx, rax
    rcx = t284;

    // 0x140b4c015: neg rcx
    rcx = t285;

    // 0x140b4c01d: add rcx, rsi
    rcx = v8240;

    // 0x140b4c027: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4028;

    // 0x140b4c02e: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4616;

    // 0x140b4c035: sub rsi, rcx
    rsi = t286;

    // 0x140b4c042: add rax, rsi
    rax = t287;

    // 0x140b4c045: imul rax, r12
    rax = t288;

    // 0x140b4c049: add rax, rcx
    rax = t289;

    // 0x140b4c04c: mov rsi, qword ptr [rbp - 0x108]
    rsi = v5056;

    // 0x140b4c053: sub rsi, rax
    rsi = t290;

    // 0x140b4c060: add rcx, rsi
    rcx = t291;

    // 0x140b4c063: mov r9, qword ptr [rbp - 0x70]
    r9 = v5025;

    // 0x140b4c06b: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5519;

    // 0x140b4c072: sub rdx, rax
    rdx = t292;

    // 0x140b4c075: sub rdx, rcx
    rdx = v8349;

    // 0x140b4c082: add rsi, rdx
    rsi = t293;

    // 0x140b4c085: add rax, qword ptr [rbp - 0xd8]
    rax = t294;

    // 0x140b4c08c: add rax, rcx
    rax = v8375;

    // 0x140b4c099: add rcx, rax
    rcx = t295;

    // 0x140b4c0a0: add rcx, rsi
    rcx = v8393;

    // 0x140b4c0aa: imul r14, r13
    r14 = t296;

    // 0x140b4c0ae: sub rdi, rbx
    rdi = t297;

    // 0x140b4c0bb: add rax, rdi
    rax = t298;

    // 0x140b4c0be: imul rax, r12
    rax = t299;

    // 0x140b4c0c2: sub rdi, rax
    rdi = t300;

    // 0x140b4c0cf: add rcx, rdi
    rcx = t301;

    // 0x140b4c0d2: imul rcx, qword ptr [rbp - 0x78]
    rcx = v8460;

    // 0x140b4c0d7: sub rdi, rcx
    rdi = t302;

    // 0x140b4c0e4: add rsi, rdi
    rsi = t303;

    // 0x140b4c0eb: sub rdi, rsi
    rdi = v8472;

    // 0x140b4c0f8: add r8, rdi
    r8 = t304;

    // 0x140b4c0ff: sub rdi, r8
    rdi = v8494;

    // 0x140b4c10c: add r9, rdi
    r9 = t305;

    // 0x140b4c113: add r14, qword ptr [rbp - 0x130]
    r14 = t306;

    // 0x140b4c11a: add r14, rbx
    r14 = t307;

    // 0x140b4c11d: add r14, rax
    r14 = t308;

    // 0x140b4c120: add r14, rcx
    r14 = t309;

    // 0x140b4c123: add r14, rsi
    r14 = v8562;

    // 0x140b4c126: add r14, r8
    r14 = v8570;

    // 0x140b4c129: add r14, r9
    r14 = v8578;

    // 0x140b4c136: add rax, r14
    rax = t310;

    // 0x140b4c139: add rax, qword ptr [rbp - 0x20]
    rax = t311;

    // 0x140b4c13d: mov r12, r11
    r12 = v8202;

    // 0x140b4c147: pop rbp
    rbp = v2057;

    // 0x1403ae9eb: mov rsp, r12
    rsp = v8612;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7643;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6917;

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
    rsi = v7667;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7867;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7902;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8094;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8194;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8215;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8268;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ae9fb: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t312;
    *(uint8_t*)0x7fff001fee4e = t313;
    *(uint8_t*)0x7fff001fee4d = t314;
    *(uint8_t*)0x7fff001fee4c = t315;
    *(uint8_t*)0x7fff001fee4b = t316;
    *(uint8_t*)0x7fff001fee4a = t317;
    *(uint8_t*)0x7fff001fee49 = t318;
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
    *(uint8_t*)0x7fff001fee77 = t319;
    *(uint8_t*)0x7fff001fee76 = t320;
    *(uint8_t*)0x7fff001fee75 = t321;
    *(uint8_t*)0x7fff001fee74 = t322;
    *(uint8_t*)0x7fff001fee73 = t323;
    *(uint8_t*)0x7fff001fee72 = t324;
    *(uint8_t*)0x7fff001fee71 = t325;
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
    *(uint8_t*)0x7fff001fee97 = t326;
    *(uint8_t*)0x7fff001fee96 = t327;
    *(uint8_t*)0x7fff001fee95 = t328;
    *(uint8_t*)0x7fff001fee94 = t329;
    *(uint8_t*)0x7fff001fee93 = t330;
    *(uint8_t*)0x7fff001fee92 = t331;
    *(uint8_t*)0x7fff001fee91 = t332;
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
    *(uint8_t*)0x7fff001feecf = t333;
    *(uint8_t*)0x7fff001feece = t334;
    *(uint8_t*)0x7fff001feecd = t335;
    *(uint8_t*)0x7fff001feecc = t336;
    *(uint8_t*)0x7fff001feecb = t337;
    *(uint8_t*)0x7fff001feeca = t338;
    *(uint8_t*)0x7fff001feec9 = t339;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t340;
    *(uint8_t*)0x7fff001fee26 = t341;
    *(uint8_t*)0x7fff001fee25 = t342;
    *(uint8_t*)0x7fff001fee24 = t343;
    *(uint8_t*)0x7fff001fee23 = t344;
    *(uint8_t*)0x7fff001fee22 = t345;
    *(uint8_t*)0x7fff001fee21 = t346;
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
    *(uint8_t*)0x7fff001fef2f = t347;
    *(uint8_t*)0x7fff001fef2e = t348;
    *(uint8_t*)0x7fff001fef2d = t349;
    *(uint8_t*)0x7fff001fef2c = t350;
    *(uint8_t*)0x7fff001fef2b = t351;
    *(uint8_t*)0x7fff001fef2a = t352;
    *(uint8_t*)0x7fff001fef29 = t353;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t354;
    *(uint8_t*)0x7fff001fef3e = t355;
    *(uint8_t*)0x7fff001fef3d = t356;
    *(uint8_t*)0x7fff001fef3c = t357;
    *(uint8_t*)0x7fff001fef3b = t358;
    *(uint8_t*)0x7fff001fef3a = t359;
    *(uint8_t*)0x7fff001fef39 = t360;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t361;
    *(uint8_t*)0x7fff001fef46 = t362;
    *(uint8_t*)0x7fff001fef45 = t363;
    *(uint8_t*)0x7fff001fef44 = t364;
    *(uint8_t*)0x7fff001fef43 = t365;
    *(uint8_t*)0x7fff001fef42 = t366;
    *(uint8_t*)0x7fff001fef41 = t367;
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
    *(uint8_t*)0x7fff001fef67 = t368;
    *(uint8_t*)0x7fff001fef66 = t369;
    *(uint8_t*)0x7fff001fef65 = t370;
    *(uint8_t*)0x7fff001fef64 = t371;
    *(uint8_t*)0x7fff001fef63 = t372;
    *(uint8_t*)0x7fff001fef62 = t373;
    *(uint8_t*)0x7fff001fef61 = t374;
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
    *(uint8_t*)0x7fff001fef97 = t375;
    *(uint8_t*)0x7fff001fef96 = t376;
    *(uint8_t*)0x7fff001fef95 = t377;
    *(uint8_t*)0x7fff001fef94 = t378;
    *(uint8_t*)0x7fff001fef93 = t379;
    *(uint8_t*)0x7fff001fef92 = t380;
    *(uint8_t*)0x7fff001fef91 = t381;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t382;
    *(uint8_t*)0x7fff001fef9e = t383;
    *(uint8_t*)0x7fff001fef9d = t384;
    *(uint8_t*)0x7fff001fef9c = t385;
    *(uint8_t*)0x7fff001fef9b = t386;
    *(uint8_t*)0x7fff001fef9a = t387;
    *(uint8_t*)0x7fff001fef99 = t388;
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
    *(uint8_t*)0x7fff001fefb7 = t389;
    *(uint8_t*)0x7fff001fefb6 = t390;
    *(uint8_t*)0x7fff001fefb5 = t391;
    *(uint8_t*)0x7fff001fefb4 = t392;
    *(uint8_t*)0x7fff001fefb3 = t393;
    *(uint8_t*)0x7fff001fefb2 = t394;
    *(uint8_t*)0x7fff001fefb1 = t395;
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

    // 0x1403cfb52: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14116d83e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14116d84f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140b4af64: push rbp
    *(uint8_t*)0x7fff001fee37 = t368;
    *(uint8_t*)0x7fff001fee36 = t369;
    *(uint8_t*)0x7fff001fee35 = t370;
    *(uint8_t*)0x7fff001fee34 = t371;
    *(uint8_t*)0x7fff001fee33 = t372;
    *(uint8_t*)0x7fff001fee32 = t373;
    *(uint8_t*)0x7fff001fee31 = t374;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b4af7f: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t396;
    *(uint8_t*)0x7fff001fecfe = t397;
    *(uint8_t*)0x7fff001fecfd = t398;
    *(uint8_t*)0x7fff001fecfc = t399;
    *(uint8_t*)0x7fff001fecfb = t400;
    *(uint8_t*)0x7fff001fecfa = t401;
    *(uint8_t*)0x7fff001fecf9 = t402;
    *(uint64_t*)0x7fff001fecf8 = v2794;

    // 0x140b4afa7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x57de6e4a3c3e94bf;

    // 0x140b4afae: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2835;

    // 0x140b4afbe: cmp r15, rax
    *(bytes<0>*)<sym> = 0x57de6e4a3c3e94c0;

    // 0x140b4aff0: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd431ce0b5bd76d09;

    // 0x140b4b003: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xd431ce0b5bd76d0a;

    // 0x140b4b01c: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x140b4b03d: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0xc8;
    *(uint8_t*)0x7fff001fed5e = 0x99;
    *(uint8_t*)0x7fff001fed5d = 0xab;
    *(uint8_t*)0x7fff001fed5c = 0x5;
    *(uint8_t*)0x7fff001fed5b = 0xf3;
    *(uint8_t*)0x7fff001fed5a = 0xad;
    *(uint8_t*)0x7fff001fed59 = 0x34;
    *(uint64_t*)0x7fff001fed58 = v2992;

    // 0x140b4b04c: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t403;
    *(uint8_t*)0x7fff001fedfe = t404;
    *(uint8_t*)0x7fff001fedfd = t405;
    *(uint8_t*)0x7fff001fedfc = t406;
    *(uint8_t*)0x7fff001fedfb = t407;
    *(uint8_t*)0x7fff001fedfa = t408;
    *(uint8_t*)0x7fff001fedf9 = t409;
    *(uint64_t*)0x7fff001fedf8 = v3013;

    // 0x140b4b05c: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t410;
    *(uint8_t*)0x7fff001fee16 = t411;
    *(uint8_t*)0x7fff001fee15 = t412;
    *(uint8_t*)0x7fff001fee14 = t413;
    *(uint8_t*)0x7fff001fee13 = t414;
    *(uint8_t*)0x7fff001fee12 = t415;
    *(uint8_t*)0x7fff001fee11 = t416;
    *(uint64_t*)0x7fff001fee10 = v3038;

    // 0x140b4b072: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t417;
    *(uint8_t*)0x7fff001fee0e = t418;
    *(uint8_t*)0x7fff001fee0d = t419;
    *(uint8_t*)0x7fff001fee0c = t420;
    *(uint8_t*)0x7fff001fee0b = t421;
    *(uint8_t*)0x7fff001fee0a = t422;
    *(uint8_t*)0x7fff001fee09 = t423;
    *(uint64_t*)0x7fff001fee08 = v3055;

    // 0x140b4b086: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t424;
    *(uint8_t*)0x7fff001fedde = t425;
    *(uint8_t*)0x7fff001feddd = t426;
    *(uint8_t*)0x7fff001feddc = t427;
    *(uint8_t*)0x7fff001feddb = t428;
    *(uint8_t*)0x7fff001fedda = t429;
    *(uint8_t*)0x7fff001fedd9 = t430;
    *(uint64_t*)0x7fff001fedd8 = v3070;

    // 0x140b4b092: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3083;

    // 0x140b4b0a1: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t431;
    *(uint8_t*)0x7fff001fee1e = t432;
    *(uint8_t*)0x7fff001fee1d = t433;
    *(uint8_t*)0x7fff001fee1c = t434;
    *(uint8_t*)0x7fff001fee1b = t435;
    *(uint8_t*)0x7fff001fee1a = t436;
    *(uint8_t*)0x7fff001fee19 = t437;
    *(uint64_t*)0x7fff001fee18 = v3096;

    // 0x140b4b0ad: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t438;
    *(uint8_t*)0x7fff001fed66 = t439;
    *(uint8_t*)0x7fff001fed65 = t440;
    *(uint8_t*)0x7fff001fed64 = t441;
    *(uint8_t*)0x7fff001fed63 = t442;
    *(uint8_t*)0x7fff001fed62 = t443;
    *(uint8_t*)0x7fff001fed61 = t444;
    *(uint64_t*)0x7fff001fed60 = v3109;

    // 0x140b4b0bc: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t445;
    *(uint8_t*)0x7fff001fedf6 = t446;
    *(uint8_t*)0x7fff001fedf5 = t447;
    *(uint8_t*)0x7fff001fedf4 = t448;
    *(uint8_t*)0x7fff001fedf3 = t449;
    *(uint8_t*)0x7fff001fedf2 = t450;
    *(uint8_t*)0x7fff001fedf1 = t451;
    *(uint64_t*)0x7fff001fedf0 = v3122;

    // 0x140b4b0c8: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t452;
    *(uint8_t*)0x7fff001fee2e = t453;
    *(uint8_t*)0x7fff001fee2d = t454;
    *(uint8_t*)0x7fff001fee2c = t455;
    *(uint8_t*)0x7fff001fee2b = t456;
    *(uint8_t*)0x7fff001fee2a = t457;
    *(uint8_t*)0x7fff001fee29 = t458;
    *(uint64_t*)0x7fff001fee28 = v3135;

    // 0x140b4b0d4: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t459;
    *(uint8_t*)0x7fff001fed86 = t460;
    *(uint8_t*)0x7fff001fed85 = t461;
    *(uint8_t*)0x7fff001fed84 = t462;
    *(uint8_t*)0x7fff001fed83 = t463;
    *(uint8_t*)0x7fff001fed82 = t464;
    *(uint8_t*)0x7fff001fed81 = t465;
    *(uint64_t*)0x7fff001fed80 = v3148;

    // 0x140b4b0e9: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3163;

    // 0x140b4b14f: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3282;

    // 0x140b4b180: cmp r15, r11
    *(bytes<0>*)<sym> = 0x490bd5605bf7cabc;

    // 0x140b4b1b9: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v3068;

    // 0x140b4b1d8: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3457;

    // 0x140b4b25e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2932;

    // 0x140b4b265: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0x92;
    *(uint8_t*)0x7fff001fed16 = 0xb;
    *(uint8_t*)0x7fff001fed15 = 0xa6;
    *(uint8_t*)0x7fff001fed14 = 0x83;
    *(uint8_t*)0x7fff001fed13 = 0xc8;
    *(uint8_t*)0x7fff001fed12 = 0xfa;
    *(uint8_t*)0x7fff001fed11 = 0x33;
    *(uint64_t*)0x7fff001fed10 = v3617;

    // 0x140b4b2f2: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3769;

    // 0x140b4b3d3: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = t466;
    *(uint8_t*)0x7fff001fed0e = t467;
    *(uint8_t*)0x7fff001fed0d = t468;
    *(uint8_t*)0x7fff001fed0c = t469;
    *(uint8_t*)0x7fff001fed0b = t470;
    *(uint8_t*)0x7fff001fed0a = t471;
    *(uint8_t*)0x7fff001fed09 = t472;
    *(uint64_t*)0x7fff001fed08 = v4028;

    // 0x140b4b428: cmp r15, rcx
    *(bytes<0>*)<sym> = t473;

    // 0x140b4b433: and ecx, ebx
    *(bytes<0>*)<sym> = t474;

    // 0x140b4b438: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t475;
    *(uint8_t*)0x7fff001fee06 = t476;
    *(uint8_t*)0x7fff001fee05 = t477;
    *(uint8_t*)0x7fff001fee04 = t478;
    *(uint8_t*)0x7fff001fee03 = t479;
    *(uint8_t*)0x7fff001fee02 = t480;
    *(uint8_t*)0x7fff001fee01 = t481;
    *(uint64_t*)0x7fff001fee00 = v4145;

    // 0x140b4b46b: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x140b4b4b3: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4301;

    // 0x140b4b4d3: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4341;

    // 0x140b4b51b: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4428;

    // 0x140b4b565: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4515;

    // 0x140b4b57a: and ecx, edi
    *(bytes<0>*)<sym> = t482;

    // 0x140b4b57f: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t483;
    *(uint8_t*)0x7fff001fedce = t484;
    *(uint8_t*)0x7fff001fedcd = t485;
    *(uint8_t*)0x7fff001fedcc = t486;
    *(uint8_t*)0x7fff001fedcb = t487;
    *(uint8_t*)0x7fff001fedca = t488;
    *(uint8_t*)0x7fff001fedc9 = t489;
    *(uint64_t*)0x7fff001fedc8 = v4547;

    // 0x140b4b5af: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t490;
    *(uint8_t*)0x7fff001fed1e = t491;
    *(uint8_t*)0x7fff001fed1d = t492;
    *(uint8_t*)0x7fff001fed1c = t493;
    *(uint8_t*)0x7fff001fed1b = t494;
    *(uint8_t*)0x7fff001fed1a = t495;
    *(uint8_t*)0x7fff001fed19 = t496;
    *(uint64_t*)0x7fff001fed18 = v4616;

    // 0x140b4b6ce: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4954;

    // 0x140b4b708: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5025;

    // 0x140b4b716: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x14;
    *(uint8_t*)0x7fff001fed2e = 0x45;
    *(uint8_t*)0x7fff001fed2d = 0x54;
    *(uint8_t*)0x7fff001fed2c = 0xe6;
    *(uint8_t*)0x7fff001fed2b = 0x31;
    *(uint8_t*)0x7fff001fed2a = 0xcc;
    *(uint8_t*)0x7fff001fed29 = 0x36;
    *(uint64_t*)0x7fff001fed28 = v5056;

    // 0x140b4b7e8: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0xbb;
    *(uint8_t*)0x7fff001fedae = 0x87;
    *(uint8_t*)0x7fff001fedad = 0xe;
    *(uint8_t*)0x7fff001fedac = 0x3f;
    *(uint8_t*)0x7fff001fedab = 0x7e;
    *(uint8_t*)0x7fff001fedaa = 0xf;
    *(uint8_t*)0x7fff001feda9 = 0x79;
    *(uint64_t*)0x7fff001feda8 = v4935;

    // 0x140b4b810: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5341;

    // 0x140b4b85c: cmp r14, rax
    *(bytes<0>*)<sym> = 0x966cbe17bc353ee6;

    // 0x140b4b86f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5448;

    // 0x140b4b8a2: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0xb1;
    *(uint8_t*)0x7fff001fed36 = 0x5d;
    *(uint8_t*)0x7fff001fed35 = 0xd7;
    *(uint8_t*)0x7fff001fed34 = 0x64;
    *(uint8_t*)0x7fff001fed33 = 0x75;
    *(uint8_t*)0x7fff001fed32 = 0x77;
    *(uint8_t*)0x7fff001fed31 = 0x3f;
    *(uint64_t*)0x7fff001fed30 = v5519;

    // 0x140b4b8e6: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = t497;
    *(uint8_t*)0x7fff001fed4e = t498;
    *(uint8_t*)0x7fff001fed4d = t499;
    *(uint8_t*)0x7fff001fed4c = t500;
    *(uint8_t*)0x7fff001fed4b = t501;
    *(uint8_t*)0x7fff001fed4a = t502;
    *(uint8_t*)0x7fff001fed49 = t503;
    *(uint64_t*)0x7fff001fed48 = v5627;

    // 0x140b4b90c: mov r10d, r8d
    *(bytes<0>*)<sym> = t504;

    // 0x140b4b90f: and r10d, r12d
    *(bytes<0>*)<sym> = t505;

    // 0x140b4b912: mov eax, r8d
    *(bytes<0>*)<sym> = t504;

    // 0x140b4b915: and eax, 0x9711351
    *(bytes<0>*)<sym> = t506;

    // 0x140b4b91a: add eax, eax
    *(bytes<0>*)<sym> = t507;

    // 0x140b4b91c: lea r11d, [r8 + 0x29711351]
    *(bytes<0>*)<sym> = t508;

    // 0x140b4b923: and r11d, r12d
    *(bytes<0>*)<sym> = t509;

    // 0x140b4b926: neg eax
    *(bytes<0>*)<sym> = t510;

    // 0x140b4b928: lea edx, [r8 + rax]
    *(bytes<0>*)<sym> = t511;

    // 0x140b4b92c: add edx, 0x29711351
    *(bytes<0>*)<sym> = t512;

    // 0x140b4b932: and edx, r12d
    *(bytes<0>*)<sym> = t513;

    // 0x140b4b93c: mov ecx, edi
    *(bytes<0>*)<sym> = t514;

    // 0x140b4b93e: and ecx, r12d
    *(bytes<0>*)<sym> = t515;

    // 0x140b4b94b: and r9d, 0x3374a12f
    *(bytes<0>*)<sym> = t516;

    // 0x140b4b955: cmp edx, r11d
    *(bytes<0>*)<sym> = t517;

    // 0x140b4b95c: cmp r11d, r10d
    *(bytes<0>*)<sym> = t518;

    // 0x140b4b95f: adc edi, 0x39ba5097
    *(bytes<0>*)<sym> = t519;

    // 0x140b4b968: sub r10d, r9d
    *(bytes<0>*)<sym> = t520;

    // 0x140b4b96b: sub r10d, r8d
    *(bytes<0>*)<sym> = t521;

    // 0x140b4b978: and r11d, r12d
    *(bytes<0>*)<sym> = t522;

    // 0x140b4b988: and edi, r12d
    *(bytes<0>*)<sym> = t523;

    // 0x140b4b98b: cmp r11d, edi
    *(bytes<0>*)<sym> = t524;

    // 0x140b4b992: add r9d, r8d
    *(bytes<0>*)<sym> = t525;

    // 0x140b4b995: neg r9d
    *(bytes<0>*)<sym> = t526;

    // 0x140b4b998: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t527;

    // 0x140b4b9ac: cmp edi, ecx
    *(bytes<0>*)<sym> = t528;

    // 0x140b4b9b9: movzx edi, r10b
    *(bytes<0>*)<sym> = t529;
    *(bytes<0>*)<sym> = t530;

    // 0x140b4ba53: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6212;

    // 0x140b4ba5e: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t531;
    *(uint8_t*)0x7fff001fedfe = t532;
    *(uint8_t*)0x7fff001fedfd = t533;
    *(uint8_t*)0x7fff001fedfc = t534;
    *(uint8_t*)0x7fff001fedfb = t535;
    *(uint8_t*)0x7fff001fedfa = t536;
    *(uint8_t*)0x7fff001fedf9 = t537;
    *(uint64_t*)0x7fff001fedf8 = v6234;

    // 0x140b4bab2: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t538;
    *(uint8_t*)0x7fff001fee16 = t539;
    *(uint8_t*)0x7fff001fee15 = t540;
    *(uint8_t*)0x7fff001fee14 = t541;
    *(uint8_t*)0x7fff001fee13 = t542;
    *(uint8_t*)0x7fff001fee12 = t543;
    *(uint8_t*)0x7fff001fee11 = t544;
    *(uint64_t*)0x7fff001fee10 = v6332;

    // 0x140b4baff: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b4bb42: cmp r15, r11
    *(bytes<0>*)<sym> = v6306;

    // 0x140b4bb48: cmp rax, r11
    *(bytes<0>*)<sym> = v6374;

    // 0x140b4bb71: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x32efe44c;

    // 0x140b4bb98: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b4bbad: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x58512d7;

    // 0x140b4bbf9: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t545;
    *(uint8_t*)0x7fff001fedf6 = t546;
    *(uint8_t*)0x7fff001fedf5 = t547;
    *(uint8_t*)0x7fff001fedf4 = t548;
    *(uint8_t*)0x7fff001fedf3 = t549;
    *(uint8_t*)0x7fff001fedf2 = t550;
    *(uint8_t*)0x7fff001fedf1 = t551;
    *(uint64_t*)0x7fff001fedf0 = v6857;

    // 0x140b4bc42: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6853;

    // 0x140b4bc50: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t552;
    *(uint8_t*)0x7fff001fed9e = t553;
    *(uint8_t*)0x7fff001fed9d = t554;
    *(uint8_t*)0x7fff001fed9c = t555;
    *(uint8_t*)0x7fff001fed9b = t556;
    *(uint8_t*)0x7fff001fed9a = t557;
    *(uint8_t*)0x7fff001fed99 = t558;
    *(uint64_t*)0x7fff001fed98 = v6979;

    // 0x140b4bcad: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7072;

    // 0x140b4bcb8: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t559;
    *(uint8_t*)0x7fff001fee0e = t560;
    *(uint8_t*)0x7fff001fee0d = t561;
    *(uint8_t*)0x7fff001fee0c = t562;
    *(uint8_t*)0x7fff001fee0b = t563;
    *(uint8_t*)0x7fff001fee0a = t564;
    *(uint8_t*)0x7fff001fee09 = t565;
    *(uint64_t*)0x7fff001fee08 = v7094;

    // 0x140b4bcc4: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t566;
    *(uint8_t*)0x7fff001fedee = t567;
    *(uint8_t*)0x7fff001feded = t568;
    *(uint8_t*)0x7fff001fedec = t569;
    *(uint8_t*)0x7fff001fedeb = t570;
    *(uint8_t*)0x7fff001fedea = t571;
    *(uint8_t*)0x7fff001fede9 = t572;
    *(uint64_t*)0x7fff001fede8 = v7113;

    // 0x140b4bcec: or ebx, edi
    *(bytes<0>*)<sym> = t573;

    // 0x140b4bcee: cmp rcx, rsi
    *(bytes<0>*)<sym> = v7139;

    // 0x140b4bcf1: adc r10d, edi
    *(bytes<0>*)<sym> = t574;

    // 0x140b4bcf7: cmp rcx, rax
    *(bytes<0>*)<sym> = v7139;

    // 0x140b4bcfa: sbb r10d, ebx
    *(bytes<0>*)<sym> = t575;

    // 0x140b4bd3a: or eax, r15d
    *(bytes<0>*)<sym> = t576;

    // 0x140b4bd3d: lea esi, [r15 + r13]
    *(bytes<0>*)<sym> = t576;

    // 0x140b4bd4c: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t577;
    *(uint8_t*)0x7fff001fedde = t578;
    *(uint8_t*)0x7fff001feddd = t579;
    *(uint8_t*)0x7fff001feddc = t580;
    *(uint8_t*)0x7fff001feddb = t581;
    *(uint8_t*)0x7fff001fedda = t582;
    *(uint8_t*)0x7fff001fedd9 = t583;
    *(uint64_t*)0x7fff001fedd8 = v7327;

    // 0x140b4bd5a: and ecx, edx
    *(bytes<0>*)<sym> = t584;

    // 0x140b4bd6f: lea ebx, [r11 + rdi]
    *(bytes<0>*)<sym> = t585;

    // 0x140b4bd73: or r11d, edi
    *(bytes<0>*)<sym> = t585;

    // 0x140b4bd79: cmp eax, ecx
    *(bytes<0>*)<sym> = t586;

    // 0x140b4bd82: cmp esi, ecx
    *(bytes<0>*)<sym> = t586;

    // 0x140b4bda0: mov qword ptr [rcx + rax], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v7442;

    // 0x140b4bda4: add ebx, r14d
    *(bytes<0>*)<sym> = t587;

    // 0x140b4bda9: and ecx, edx
    *(bytes<0>*)<sym> = t588;

    // 0x140b4bdab: sub ebx, r11d
    *(bytes<0>*)<sym> = t589;

    // 0x140b4bdae: sub ebx, r8d
    *(bytes<0>*)<sym> = t590;

    // 0x140b4bdb1: and edx, ebx
    *(bytes<0>*)<sym> = t591;

    // 0x140b4bdc9: or ebx, r15d
    *(bytes<0>*)<sym> = t592;

    // 0x140b4bdce: cmp r12d, ecx
    *(bytes<0>*)<sym> = t593;

    // 0x140b4bdd4: add edi, r14d
    *(bytes<0>*)<sym> = t594;

    // 0x140b4bdda: test edi, 0xffffff
    *(bytes<0>*)<sym> = t595;

    // 0x140b4bde4: and r12d, r14d
    *(bytes<0>*)<sym> = t596;

    // 0x140b4bde7: or r12d, eax
    *(bytes<0>*)<sym> = t597;

    // 0x140b4bdec: cmp edx, ecx
    *(bytes<0>*)<sym> = t598;

    // 0x140b4be07: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t599;
    *(uint8_t*)0x7fff001fee16 = t600;
    *(uint8_t*)0x7fff001fee15 = t601;
    *(uint8_t*)0x7fff001fee14 = t602;
    *(uint8_t*)0x7fff001fee13 = t603;
    *(uint8_t*)0x7fff001fee12 = t604;
    *(uint8_t*)0x7fff001fee11 = t605;
    *(uint64_t*)0x7fff001fee10 = v7617;

    // 0x140b4be12: mov qword ptr [rdi], rdx
    *(uint8_t*)0x7fff001fee47 = t599;
    *(uint8_t*)0x7fff001fee46 = t600;
    *(uint8_t*)0x7fff001fee45 = t601;
    *(uint8_t*)0x7fff001fee44 = t602;
    *(uint8_t*)0x7fff001fee43 = t603;
    *(uint8_t*)0x7fff001fee42 = t604;
    *(uint8_t*)0x7fff001fee41 = t605;
    *(uint64_t*)0x7fff001fee40 = v7617;

    // 0x140b4be19: mov qword ptr [rdi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t606;
    *(uint8_t*)0x7fff001fee4e = t607;
    *(uint8_t*)0x7fff001fee4d = t608;
    *(uint8_t*)0x7fff001fee4c = t609;
    *(uint8_t*)0x7fff001fee4b = t610;
    *(uint8_t*)0x7fff001fee4a = t611;
    *(uint8_t*)0x7fff001fee49 = t612;
    *(uint64_t*)0x7fff001fee48 = v7643;

    // 0x140b4be1d: mov qword ptr [rdi + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t613;
    *(uint8_t*)0x7fff001fee76 = t614;
    *(uint8_t*)0x7fff001fee75 = t615;
    *(uint8_t*)0x7fff001fee74 = t616;
    *(uint8_t*)0x7fff001fee73 = t617;
    *(uint8_t*)0x7fff001fee72 = t618;
    *(uint8_t*)0x7fff001fee71 = t619;
    *(uint64_t*)0x7fff001fee70 = v6917;

    // 0x140b4be25: mov qword ptr [rdi + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t620;
    *(uint8_t*)0x7fff001feece = t621;
    *(uint8_t*)0x7fff001feecd = t622;
    *(uint8_t*)0x7fff001feecc = t623;
    *(uint8_t*)0x7fff001feecb = t624;
    *(uint8_t*)0x7fff001feeca = t625;
    *(uint8_t*)0x7fff001feec9 = t626;
    *(uint64_t*)0x7fff001feec8 = v7667;

    // 0x140b4be30: mov qword ptr [rdi + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t627;
    *(uint8_t*)0x7fff001feeee = t628;
    *(uint8_t*)0x7fff001feeed = t629;
    *(uint8_t*)0x7fff001feeec = t630;
    *(uint8_t*)0x7fff001feeeb = t631;
    *(uint8_t*)0x7fff001feeea = t632;
    *(uint8_t*)0x7fff001feee9 = t633;
    *(uint64_t*)0x7fff001feee8 = v7680;

    // 0x140b4be3a: add r11d, r8d
    *(bytes<0>*)<sym> = t634;

    // 0x140b4be3d: neg r11d
    *(bytes<0>*)<sym> = t635;

    // 0x140b4be42: test r11d, 0xffffff
    *(bytes<0>*)<sym> = t636;

    // 0x140b4be4c: and ecx, r8d
    *(bytes<0>*)<sym> = t637;

    // 0x140b4be4f: or ecx, eax
    *(bytes<0>*)<sym> = t638;

    // 0x140b4be51: add ecx, ebx
    *(bytes<0>*)<sym> = t639;

    // 0x140b4be53: add r13d, r15d
    *(bytes<0>*)<sym> = t592;

    // 0x140b4be56: add r13d, r12d
    *(bytes<0>*)<sym> = t640;

    // 0x140b4be59: sub r13d, ecx
    *(bytes<0>*)<sym> = t641;

    // 0x140b4be7f: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t642;
    *(uint8_t*)0x7fff001fee2e = t643;
    *(uint8_t*)0x7fff001fee2d = t644;
    *(uint8_t*)0x7fff001fee2c = t645;
    *(uint8_t*)0x7fff001fee2b = t646;
    *(uint8_t*)0x7fff001fee2a = t647;
    *(uint8_t*)0x7fff001fee29 = t648;
    *(uint64_t*)0x7fff001fee28 = v7818;

    // 0x140b4be98: mov qword ptr [rdi + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t649;
    *(uint8_t*)0x7fff001fef2e = t650;
    *(uint8_t*)0x7fff001fef2d = t651;
    *(uint8_t*)0x7fff001fef2c = t652;
    *(uint8_t*)0x7fff001fef2b = t653;
    *(uint8_t*)0x7fff001fef2a = t654;
    *(uint8_t*)0x7fff001fef29 = t655;
    *(uint64_t*)0x7fff001fef28 = v7867;

    // 0x140b4bec6: mov qword ptr [rdi + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7902;

    // 0x140b4bf26: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t656;
    *(uint8_t*)0x7fff001fed86 = t657;
    *(uint8_t*)0x7fff001fed85 = t658;
    *(uint8_t*)0x7fff001fed84 = t659;
    *(uint8_t*)0x7fff001fed83 = t660;
    *(uint8_t*)0x7fff001fed82 = t661;
    *(uint8_t*)0x7fff001fed81 = t662;
    *(uint64_t*)0x7fff001fed80 = v7970;

    // 0x140b4bf9f: mov qword ptr [rcx + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t663;
    *(uint8_t*)0x7fff001fef46 = t664;
    *(uint8_t*)0x7fff001fef45 = t665;
    *(uint8_t*)0x7fff001fef44 = t666;
    *(uint8_t*)0x7fff001fef43 = t667;
    *(uint8_t*)0x7fff001fef42 = t668;
    *(uint8_t*)0x7fff001fef41 = t669;
    *(uint64_t*)0x7fff001fef40 = v8094;

    // 0x140b4bff0: mov qword ptr [rcx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t670;
    *(uint8_t*)0x7fff001fef66 = t671;
    *(uint8_t*)0x7fff001fef65 = t672;
    *(uint8_t*)0x7fff001fef64 = t673;
    *(uint8_t*)0x7fff001fef63 = t674;
    *(uint8_t*)0x7fff001fef62 = t675;
    *(uint8_t*)0x7fff001fef61 = t676;
    *(uint64_t*)0x7fff001fef60 = v8194;

    // 0x140b4bffb: mov qword ptr [r11 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t677;
    *(uint8_t*)0x7fff001fef9e = t678;
    *(uint8_t*)0x7fff001fef9d = t679;
    *(uint8_t*)0x7fff001fef9c = t680;
    *(uint8_t*)0x7fff001fef9b = t681;
    *(uint8_t*)0x7fff001fef9a = t682;
    *(uint8_t*)0x7fff001fef99 = t683;
    *(uint64_t*)0x7fff001fef98 = v8215;

    // 0x140b4c020: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t684;
    *(uint8_t*)0x7fff001fefb6 = t685;
    *(uint8_t*)0x7fff001fefb5 = t686;
    *(uint8_t*)0x7fff001fefb4 = t687;
    *(uint8_t*)0x7fff001fefb3 = t688;
    *(uint8_t*)0x7fff001fefb2 = t689;
    *(uint8_t*)0x7fff001fefb1 = t690;
    *(uint64_t*)0x7fff001fefb0 = v8268;

    // 0x140b4c0a3: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t691;
    *(uint8_t*)0x7fff001fefde = t692;
    *(uint8_t*)0x7fff001fefdd = t693;
    *(uint8_t*)0x7fff001fefdc = t694;
    *(uint8_t*)0x7fff001fefdb = t695;
    *(uint8_t*)0x7fff001fefda = t696;
    *(uint8_t*)0x7fff001fefd9 = t697;
    *(uint64_t*)0x7fff001fefd8 = v8405;

    // 0x1403ae9ee: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xe9;
    *(uint64_t*)0x7fff001fee38 = 0x1403ae9f3;

    // 0x1403ae9fb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xe9;
    *(uint64_t*)0x7fff001feff8 = 0x1403ae9ff;

    // 0x1618: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
