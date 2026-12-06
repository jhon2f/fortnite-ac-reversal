# Devirtualized pseudocode — chain driver_140475379

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140475379` |
| seed | `0x836e078195fc5d52` |
| insns_emulated | `3826` |
| expected_insns | `1110` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a84` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1082 |
| raw mem_writes | 6486 |
| stmts after lifting | 2418 |
| constant-only writes before fold | 1155 |
| constant-only writes after fold  | 1155 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 569 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.37 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a86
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
    t9 = (v3005 + v3026)
   t10 = (v3345 + v3109)
   t11 = (v3353 - v3322)
   t12 = (v3390 - v3377)
   t13 = (v3406 + v3398)
   t14 = (v3416 + v3377)
   t15 = (v3435 + v3443)
   t16 = (v3792 ^ v3788)
   t17 = (v3794 * v3788)
   t18 = (v3805 >> 0x3c)
   t19 = (v3814 >> 0x20)
   t20 = (v3816 >> (zext<64>(extract<7:0>(v3807)) & 0x3f))
   t21 = (v3832 ^ v3830)
   t22 = (v3836 * v3830)
   t23 = (v3847 >> 0x3c)
   t24 = (v3856 >> 0x20)
   t25 = (v3858 >> (zext<64>(extract<7:0>(v3849)) & 0x3f))
   t26 = (v3823 ^ v3801)
   t27 = (v3872 * v3788)
   t28 = (v3865 ^ v3843)
   t29 = (v3883 * v3830)
   t30 = (v3896 ^ v3894)
   t31 = (v3898 * v3894)
   t32 = (v3909 >> 0x3c)
   t33 = (v3918 >> 0x20)
   t34 = (v3920 >> (zext<64>(extract<7:0>(v3911)) & 0x3f))
   t35 = (v3927 ^ v3905)
   t36 = (v3934 * v3894)
   t37 = (v3941 ^ v3890)
   t38 = (v3954 ^ v3952)
   t39 = (v3956 * v3952)
   t40 = (v3967 >> 0x3c)
   t41 = (v3976 >> 0x20)
   t42 = (v3978 >> (zext<64>(extract<7:0>(v3969)) & 0x3f))
   t43 = (v3992 ^ v3945)
   t44 = (v3985 ^ v3963)
   t45 = (v4001 * v3952)
   t46 = (v4008 ^ v3890)
   t47 = (v4019 ^ v4012)
   t48 = (v3879 ^ v3890)
   t49 = (v4046 + v4028)
   t50 = (v4021 | v3994)
   t51 = concat(0x0, ((v4068 == 1) ? 0x1 : 0x0))
   t52 = (v4074 ^ v4072)
   t53 = (v4076 * v4072)
   t54 = (v4087 >> 0x3c)
   t55 = (v4096 >> 0x20)
   t56 = (v4098 >> (zext<64>(extract<7:0>(v4089)) & 0x3f))
   t57 = (v4105 ^ v4083)
   t58 = (v4112 * v4072)
   t59 = (v4119 ^ v3890)
   t60 = concat(0x0, ((v4138 == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v4144)
   t62 = (v4167 ^ v4165)
   t63 = (v4169 * v4165)
   t64 = (v4180 >> 0x3c)
   t65 = (v4189 >> 0x20)
   t66 = (v4191 >> (zext<64>(extract<7:0>(v4182)) & 0x3f))
   t67 = (v4218 ^ v4205)
   t68 = (v4220 * v4205)
   t69 = (v4231 >> 0x3c)
   t70 = (v4240 >> 0x20)
   t71 = (v4242 >> (zext<64>(extract<7:0>(v4233)) & 0x3f))
   t72 = (v4198 ^ v4176)
   t73 = (v4256 * v4165)
   t74 = (v4249 ^ v4227)
   t75 = (v4267 * v4205)
   t76 = (v4048 * v4152)
   t77 = (v4291 - v4278)
   t78 = (v4263 ^ v4274)
   t79 = (v4325 ^ v4318)
   t80 = concat(0x0, ((v4339 == 0) ? 0x1 : 0x0))
   t81 = (v4356 ^ v4354)
   t82 = (v4358 * v4354)
   t83 = (v4369 >> 0x3c)
   t84 = (v4378 >> 0x20)
   t85 = (v4380 >> (zext<64>(extract<7:0>(v4371)) & 0x3f))
   t86 = (v4387 ^ v4365)
   t87 = (v4394 * v4354)
   t88 = (v4401 ^ v4274)
   t89 = (v4412 ^ v4405)
   t90 = concat(0x0, ((v4426 == 0) ? 0x1 : 0x0))
   t91 = (v4443 ^ v4441)
   t92 = (v4445 * v4441)
   t93 = (v4456 >> 0x3c)
   t94 = (v4465 >> 0x20)
   t95 = (v4467 >> (zext<64>(extract<7:0>(v4458)) & 0x3f))
   t96 = (v4474 ^ v4452)
   t97 = (v4481 * v4441)
   t98 = (v4488 ^ v4274)
   t99 = (v4499 ^ v4492)
  t100 = concat(0x0, ((v4513 == 0) ? 0x1 : 0x0))
  t101 = (v4421 | v4334)
  t102 = (v4528 | v4508)
  t103 = concat(0x0, ((v4540 == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v4546)
  t105 = (v3053 ^ v4567)
  t106 = (v4569 * v4567)
  t107 = (v4580 >> 0x3c)
  t108 = (v4589 >> 0x20)
  t109 = (v4591 >> (zext<64>(extract<7:0>(v4582)) & 0x3f))
  t110 = (v4598 ^ v4576)
  t111 = (v4605 * v4567)
  t112 = (v4612 ^ v4274)
  t113 = (v4314 + v4278)
  t114 = (v4642 - v4634)
  t115 = (v4652 + v4644)
  t116 = (v4654 * v4554)
  t117 = (v4702 + v4634)
  t118 = (v4944 - v4706)
  t119 = (v5074 - v4706)
  t120 = (v5076 - v4967)
  t121 = (v5134 + v5084)
  t122 = (v5319 + v4706)
  t123 = (v5329 - v5321)
  t124 = (v5537 - v4706)
  t125 = (v5539 - v4967)
  t126 = (v5555 - v5354)
  t127 = (v5571 + v5563)
  t128 = (v5339 + v2992)
  t129 = (v5581 + v5354)
  t130 = (v5658 * v5650)
  t131 = zext<?>(v5676)
  t132 = zext<?>(v5679)
  t133 = zext<?>(v5687)
  t134 = zext<?>(v5690)
  t135 = zext<?>(v5698)
  t136 = zext<?>(v5707)
  t137 = zext<?>(v5710)
  t138 = zext<?>(v5718)
  t139 = zext<?>(v5727)
  t140 = zext<?>(v5730)
  t141 = zext<?>(v5739)
  t142 = (v5747 >> 0x1e)
  t143 = zext<?>(v5756)
  t144 = zext<?>(v5759)
  t145 = (v5767 >> 0x1d)
  t146 = zext<?>(v5778)
  t147 = concat(0x0, (((~(v5795) & ~(v5799)) == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v5811)
  t149 = zext<?>(v5822)
  t150 = zext<?>(v5831)
  t151 = (v5832 << 0x1e)
  t152 = (v5740 | v5842)
  t153 = zext<?>(v5856)
  t154 = (v5864 >> 0x3c)
  t155 = (v5769 >> 0x3b)
  t156 = concat(extract<63:8>(v5873), (extract<7:0>(v5873) & 0xb))
  t157 = zext<?>(v5887)
  t158 = concat(extract<63:8>(v5857), (((~(v5897) & ~(v5901)) == 1) ? 0x1 : 0x0))
  t159 = zext<?>(v5905)
  t160 = zext<?>(v5914)
  t161 = concat(extract<63:8>(v5915), ((v5928 == 1) ? 0x1 : 0x0))
  t162 = concat(0x0, ((((~(v5795) & ~(v5799)) == 1) ? 0x1 : 0x0) & ((v5928 == 1) ? 0x1 : 0x0)))
  t163 = concat(0x0, (((((~(v5795) & ~(v5799)) == 1) ? 0x1 : 0x0) & ((v5928 == 1) ? 0x1 : 0x0)) | (((~(v5897) & ~(v5901)) == 1) ? 0x1 : 0x0)))
  t164 = concat(0x0, ((((((~(v5795) & ~(v5799)) == 1) ? 0x1 : 0x0) & ((v5928 == 1) ? 0x1 : 0x0)) | (((~(v5897) & ~(v5901)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5873) & 0xb)))
  t165 = concat(extract<63:8>(v5866), (extract<7:0>(v5866) + zext<?>(v5956)))
  t166 = concat(extract<63:8>(v5866), ((extract<7:0>(v5866) + zext<?>(v5956)) - ((((((~(v5795) & ~(v5799)) == 1) ? 0x1 : 0x0) & ((v5928 == 1) ? 0x1 : 0x0)) | (((~(v5897) & ~(v5901)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5873) & 0xb))))
  t167 = concat(extract<63:8>(v5866), (((extract<7:0>(v5866) + zext<?>(v5956)) - ((((((~(v5795) & ~(v5799)) == 1) ? 0x1 : 0x0) & ((v5928 == 1) ? 0x1 : 0x0)) | (((~(v5897) & ~(v5901)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5873) & 0xb))) + 0x5))
  t168 = zext<?>(v5987)
  t169 = (v5988 << 0x3c)
  t170 = (v5849 & v5997)
  t171 = (v5999 - v5664)
  t172 = (v6006 + v5990)
  t173 = (v6022 * v5646)
  t174 = (v5660 + v6028)
  t175 = (v5650 - v6032)
  t176 = (v6024 - v5664)
  t177 = (v6082 - v5664)
  t178 = -(v5664)
  t179 = (v5664 + v6028)
  t180 = (v6048 - v6028)
  t181 = (v6084 - v6028)
  t182 = (v6092 - v6028)
  t183 = (v6102 * v4547)
  t184 = (v6100 + v6126)
  t185 = (v6110 - v6126)
  t186 = (v6040 - v6126)
  t187 = (v6118 - v6126)
  t188 = (v6130 + v6162)
  t189 = (v6146 - v6162)
  t190 = (v6154 - v6162)
  t191 = (v6230 + v6194)
  t192 = (v6328 - v6330)
  t193 = (v6351 * v6332)
  t194 = (v6330 + v6353)
  t195 = (v6780 - v6357)
  t196 = (v6804 + v6797)
  t197 = (v6353 + v6822)
  t198 = (v6822 + v6357)
  t199 = (v6851 | v6855)
  t200 = (v6875 - v6826)
  t201 = (v6877 * v6857)
  t202 = (v6826 + v6885)
  t203 = (v6834 + v6885)
  t204 = -(v6889)
  t205 = (v6897 + v6913)
  t206 = (v6925 | v4515)
  t207 = (v6934 | v6927)
  t208 = (v6943 | v5341)
  t209 = (v6950 | v6853)
  t210 = (v6997 * v6979)
  t211 = (v7003 + v6999)
  t212 = (v7013 * v2792)
  t213 = (v7030 & v7128)
  t214 = (v7155 >> 0x28)
  t215 = zext<?>(v7166)
  t216 = zext<?>(v7182)
  t217 = zext<?>(v7206)
  t218 = (v7207 << 0x28)
  t219 = (v7229 * v7231)
  t220 = (v7231 - v7222)
  t221 = (v7245 | v6820)
  t222 = (v7247 * v7237)
  t223 = (v7222 + v7254)
  t224 = (v7233 - v7258)
  t225 = (v7266 * v6855)
  t226 = (v7258 + v7274)
  t227 = (v7274 + v7254)
  t228 = (v7237 - v7286)
  t229 = zext<?>(v7304)
  t230 = zext<?>(v7312)
  t231 = zext<?>(v7353)
  t232 = (v7315 >> 0x18)
  t233 = zext<?>(v7393)
  t234 = zext<?>(v7396)
  t235 = concat(0x0, (((~(v7413) & ~(v7417)) == 1) ? 0x1 : 0x0))
  t236 = concat(0x0, (((~(v7430) & ~(v7434)) == 1) ? 0x1 : 0x0))
  t237 = zext<?>(v7455)
  t238 = zext<?>(v7466)
  t239 = zext<?>(v7474)
  t240 = zext<?>(v7483)
  t241 = zext<?>(v7492)
  t242 = (v7484 << 0x18)
  t243 = (v7521 >> 0x30)
  t244 = zext<?>(v7532)
  t245 = concat(0x0, (((~(v7549) & ~(v7553)) == 1) ? 0x1 : 0x0))
  t246 = zext<?>(v7557)
  t247 = concat(0x0, ((v7578 == 1) ? 0x1 : 0x0))
  t248 = zext<?>(v7582)
  t249 = zext<?>(v7590)
  t250 = (0x330d9 + (v7613 + v7615))
  t251 = concat(0x0, (((~(v7607) & ~(v7611)) == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v7695)
  t253 = zext<?>(v7704)
  t254 = concat(0x0, ((v7725 == 1) ? 0x1 : 0x0))
  t255 = zext<?>(v7729)
  t256 = zext<?>(v7737)
  t257 = zext<?>(v7745)
  t258 = zext<?>(v7754)
  t259 = zext<?>(v7763)
  t260 = zext<?>(v7772)
  t261 = (v7781 & v7507)
  t262 = (v7773 << 0x30)
  t263 = (v7783 | v7790)
  t264 = (v7804 - v7797)
  t265 = (v7797 - v7278)
  t266 = (v7837 - v7845)
  t267 = (v7855 + v7278)
  t268 = (v7859 + v7845)
  t269 = (v7886 * v6979)
  t270 = (v7892 + v7888)
  t271 = (v7946 * v7944)
  t272 = (v7948 + v7936)
  t273 = (v7991 * v7970)
  t274 = (v7997 - v7993)
  t275 = (v8017 * v7989)
  t276 = (v8023 + v8019)
  t277 = (v8039 | v8046)
  t278 = (v8048 | v6853)
  t279 = (v8055 | v7989)
  t280 = (v8083 * v8066)
  t281 = (v8115 * v8117)
  t282 = (v8123 * v8117)
  t283 = (v8119 + v7962)
  t284 = (v8130 - v7962)
  t285 = (v8013 + v7993)
  t286 = (v8158 - v8150)
  t287 = (v8160 * v8168)
  t288 = (v8168 | v8037)
  t289 = (v8183 * v8142)
  t290 = (v8190 + v8134)
  t291 = (v8230 + v8170)
  t292 = (v8238 + v8150)
  t293 = -(v8248)
  t294 = (v8264 + v8240)
  t295 = (v8289 - v8287)
  t296 = (v8299 + v8291)
  t297 = (v8301 * v8046)
  t298 = (v8309 + v8287)
  t299 = (v8321 - v8313)
  t300 = (v8331 + v8323)
  t301 = (v8347 - v8313)
  t302 = (v8365 + v8357)
  t303 = (v8313 + v2992)
  t304 = (v8391 + v8383)
  t305 = (v7613 * v7989)
  t306 = (v8019 - v8033)
  t307 = (v8436 + v8428)
  t308 = (v8438 * v8046)
  t309 = (v8428 - v8446)
  t310 = (v8458 + v8450)
  t311 = (v8450 - v8468)
  t312 = (v8480 + v8472)
  t313 = (v8502 + v8494)
  t314 = (v8494 - v8512)
  t315 = (v8524 + v8516)
  t316 = (v8424 + v3068)
  t317 = (v8538 + v8033)
  t318 = (v8546 + v8446)
  t319 = (v8554 + v8468)
  t320 = (v8570 + v8512)
  t321 = (v8594 + v8586)
  t322 = (v8596 + v7617)
  t323 = (v8780 * v8778)
  t324 = (v8786 >> 0x20)
  t325 = (v8795 >> 0x3c)
  t326 = (v8788 >> (zext<64>(extract<7:0>(v8797)) & 0x3f))
  t327 = (v8804 ^ v8782)
  t328 = (v8813 * v8778)
  t329 = (v8820 ^ v8774)
  t330 = (v8776 << 0x30)
  t331 = (v8831 | v8670)
  t332 = (v8845 * v8824)
  t333 = -(v8847)
  t334 = (v8863 * v8824)
  t335 = (v8869 ^ v8774)
  t336 = (v8871 ^ v8865)
  t337 = (v8885 * v8824)
  t338 = (v8891 - v8887)
  t339 = extract<63:56>(v2048)
  t340 = extract<55:48>(v2048)
  t341 = extract<47:40>(v2048)
  t342 = extract<39:32>(v2048)
  t343 = extract<31:24>(v2048)
  t344 = extract<23:16>(v2048)
  t345 = extract<15:8>(v2048)
  t346 = extract<63:56>(v2050)
  t347 = extract<55:48>(v2050)
  t348 = extract<47:40>(v2050)
  t349 = extract<39:32>(v2050)
  t350 = extract<31:24>(v2050)
  t351 = extract<23:16>(v2050)
  t352 = extract<15:8>(v2050)
  t353 = extract<63:56>(v2054)
  t354 = extract<55:48>(v2054)
  t355 = extract<47:40>(v2054)
  t356 = extract<39:32>(v2054)
  t357 = extract<31:24>(v2054)
  t358 = extract<23:16>(v2054)
  t359 = extract<15:8>(v2054)
  t360 = extract<63:56>(v2058)
  t361 = extract<55:48>(v2058)
  t362 = extract<47:40>(v2058)
  t363 = extract<39:32>(v2058)
  t364 = extract<31:24>(v2058)
  t365 = extract<23:16>(v2058)
  t366 = extract<15:8>(v2058)
  t367 = extract<63:56>(v2056)
  t368 = extract<55:48>(v2056)
  t369 = extract<47:40>(v2056)
  t370 = extract<39:32>(v2056)
  t371 = extract<31:24>(v2056)
  t372 = extract<23:16>(v2056)
  t373 = extract<15:8>(v2056)
  t374 = extract<63:56>(v2051)
  t375 = extract<55:48>(v2051)
  t376 = extract<47:40>(v2051)
  t377 = extract<39:32>(v2051)
  t378 = extract<31:24>(v2051)
  t379 = extract<23:16>(v2051)
  t380 = extract<15:8>(v2051)
  t381 = extract<63:56>(v2053)
  t382 = extract<55:48>(v2053)
  t383 = extract<47:40>(v2053)
  t384 = extract<39:32>(v2053)
  t385 = extract<31:24>(v2053)
  t386 = extract<23:16>(v2053)
  t387 = extract<15:8>(v2053)
  t388 = extract<63:56>(v2055)
  t389 = extract<55:48>(v2055)
  t390 = extract<47:40>(v2055)
  t391 = extract<39:32>(v2055)
  t392 = extract<31:24>(v2055)
  t393 = extract<23:16>(v2055)
  t394 = extract<15:8>(v2055)
  t395 = extract<63:56>(v2057)
  t396 = extract<55:48>(v2057)
  t397 = extract<47:40>(v2057)
  t398 = extract<39:32>(v2057)
  t399 = extract<31:24>(v2057)
  t400 = extract<23:16>(v2057)
  t401 = extract<15:8>(v2057)
  t402 = extract<63:56>(v2403)
  t403 = extract<55:48>(v2403)
  t404 = extract<47:40>(v2403)
  t405 = extract<39:32>(v2403)
  t406 = extract<31:24>(v2403)
  t407 = extract<23:16>(v2403)
  t408 = extract<15:8>(v2403)
  t409 = extract<63:56>(v2059)
  t410 = extract<55:48>(v2059)
  t411 = extract<47:40>(v2059)
  t412 = extract<39:32>(v2059)
  t413 = extract<31:24>(v2059)
  t414 = extract<23:16>(v2059)
  t415 = extract<15:8>(v2059)
  t416 = extract<63:56>(v2049)
  t417 = extract<55:48>(v2049)
  t418 = extract<47:40>(v2049)
  t419 = extract<39:32>(v2049)
  t420 = extract<31:24>(v2049)
  t421 = extract<23:16>(v2049)
  t422 = extract<15:8>(v2049)
  t423 = extract<63:56>(v2794)
  t424 = extract<55:48>(v2794)
  t425 = extract<47:40>(v2794)
  t426 = extract<39:32>(v2794)
  t427 = extract<31:24>(v2794)
  t428 = extract<23:16>(v2794)
  t429 = extract<15:8>(v2794)
  t430 = extract<63:56>(v3013)
  t431 = extract<55:48>(v3013)
  t432 = extract<47:40>(v3013)
  t433 = extract<39:32>(v3013)
  t434 = extract<31:24>(v3013)
  t435 = extract<23:16>(v3013)
  t436 = extract<15:8>(v3013)
  t437 = extract<63:56>(v3038)
  t438 = extract<55:48>(v3038)
  t439 = extract<47:40>(v3038)
  t440 = extract<39:32>(v3038)
  t441 = extract<31:24>(v3038)
  t442 = extract<23:16>(v3038)
  t443 = extract<15:8>(v3038)
  t444 = extract<63:56>(v3055)
  t445 = extract<55:48>(v3055)
  t446 = extract<47:40>(v3055)
  t447 = extract<39:32>(v3055)
  t448 = extract<31:24>(v3055)
  t449 = extract<23:16>(v3055)
  t450 = extract<15:8>(v3055)
  t451 = extract<63:56>(v3070)
  t452 = extract<55:48>(v3070)
  t453 = extract<47:40>(v3070)
  t454 = extract<39:32>(v3070)
  t455 = extract<31:24>(v3070)
  t456 = extract<23:16>(v3070)
  t457 = extract<15:8>(v3070)
  t458 = extract<63:56>(v3096)
  t459 = extract<55:48>(v3096)
  t460 = extract<47:40>(v3096)
  t461 = extract<39:32>(v3096)
  t462 = extract<31:24>(v3096)
  t463 = extract<23:16>(v3096)
  t464 = extract<15:8>(v3096)
  t465 = extract<63:56>(v3109)
  t466 = extract<55:48>(v3109)
  t467 = extract<47:40>(v3109)
  t468 = extract<39:32>(v3109)
  t469 = extract<31:24>(v3109)
  t470 = extract<23:16>(v3109)
  t471 = extract<15:8>(v3109)
  t472 = extract<63:56>(v3122)
  t473 = extract<55:48>(v3122)
  t474 = extract<47:40>(v3122)
  t475 = extract<39:32>(v3122)
  t476 = extract<31:24>(v3122)
  t477 = extract<23:16>(v3122)
  t478 = extract<15:8>(v3122)
  t479 = extract<63:56>(v3135)
  t480 = extract<55:48>(v3135)
  t481 = extract<47:40>(v3135)
  t482 = extract<39:32>(v3135)
  t483 = extract<31:24>(v3135)
  t484 = extract<23:16>(v3135)
  t485 = extract<15:8>(v3135)
  t486 = extract<63:56>(v3148)
  t487 = extract<55:48>(v3148)
  t488 = extract<47:40>(v3148)
  t489 = extract<39:32>(v3148)
  t490 = extract<31:24>(v3148)
  t491 = extract<23:16>(v3148)
  t492 = extract<15:8>(v3148)
  t493 = extract<63:56>(v4028)
  t494 = extract<55:48>(v4028)
  t495 = extract<47:40>(v4028)
  t496 = extract<39:32>(v4028)
  t497 = extract<31:24>(v4028)
  t498 = extract<23:16>(v4028)
  t499 = extract<15:8>(v4028)
  t500 = (v4123 - v4130)
  t501 = (extract<31:0>(v4142) & extract<31:0>(v4070))
  t502 = extract<63:56>(v4145)
  t503 = extract<55:48>(v4145)
  t504 = extract<47:40>(v4145)
  t505 = extract<39:32>(v4145)
  t506 = extract<31:24>(v4144)
  t507 = extract<23:16>(v4144)
  t508 = extract<15:8>(v4144)
  t509 = (extract<31:0>(v4544) & 0x1)
  t510 = extract<63:56>(v4547)
  t511 = extract<55:48>(v4547)
  t512 = extract<47:40>(v4547)
  t513 = extract<39:32>(v4547)
  t514 = extract<31:24>(v4546)
  t515 = extract<23:16>(v4546)
  t516 = extract<15:8>(v4546)
  t517 = extract<63:56>(v4616)
  t518 = extract<55:48>(v4616)
  t519 = extract<47:40>(v4616)
  t520 = extract<39:32>(v4616)
  t521 = extract<31:24>(v4616)
  t522 = extract<23:16>(v4616)
  t523 = extract<15:8>(v4616)
  t524 = extract<63:56>(v5627)
  t525 = extract<55:48>(v5627)
  t526 = extract<47:40>(v5627)
  t527 = extract<39:32>(v5627)
  t528 = extract<31:24>(v5627)
  t529 = extract<23:16>(v5627)
  t530 = extract<15:8>(v5627)
  t531 = extract<31:0>(v5674)
  t532 = (v5676 & 0x3fffffff)
  t533 = (v5687 & 0x9711351)
  t534 = (v5690 + v5690)
  t535 = extract<31:0>((0x29711351 + v5674))
  t536 = (v5707 & 0x3fffffff)
  t537 = -(v5698)
  t538 = extract<31:0>((v5674 + v5719))
  t539 = (v5727 + 0x29711351)
  t540 = (v5730 & 0x3fffffff)
  t541 = extract<31:0>(v5749)
  t542 = (v5756 & 0x3fffffff)
  t543 = (extract<31:0>(v5771) & 0x3374a12f)
  t544 = (v5739 - v5710)
  t545 = (v5710 - v5679)
  t546 = ((extract<31:0>(v5749) + 0x39ba5097) + zext<?>(v5805))
  t547 = (v5811 - v5778)
  t548 = (v5822 - extract<31:0>(v5801))
  t549 = (v5831 & 0x3fffffff)
  t550 = (v5811 & 0x3fffffff)
  t551 = (v5856 - v5887)
  t552 = (v5778 + extract<31:0>(v5801))
  t553 = -(v5905)
  t554 = (v5914 & 0x3fffffff)
  t555 = (v5887 - v5759)
  t556 = (((extract<7:0>(v5866) + zext<?>(v5956)) - ((((((~(v5795) & ~(v5799)) == 1) ? 0x1 : 0x0) & ((v5928 == 1) ? 0x1 : 0x0)) | (((~(v5897) & ~(v5901)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5873) & 0xb))) + 0x5)
  t557 = zext<?>(v5986)
  t558 = extract<63:56>(v6234)
  t559 = extract<55:48>(v6234)
  t560 = extract<47:40>(v6234)
  t561 = extract<39:32>(v6234)
  t562 = extract<31:24>(v6234)
  t563 = extract<23:16>(v6234)
  t564 = extract<15:8>(v6234)
  t565 = extract<63:56>(v6332)
  t566 = extract<55:48>(v6332)
  t567 = extract<47:40>(v6332)
  t568 = extract<39:32>(v6332)
  t569 = extract<31:24>(v6332)
  t570 = extract<23:16>(v6332)
  t571 = extract<15:8>(v6332)
  t572 = extract<63:56>(v6857)
  t573 = extract<55:48>(v6857)
  t574 = extract<47:40>(v6857)
  t575 = extract<39:32>(v6857)
  t576 = extract<31:24>(v6857)
  t577 = extract<23:16>(v6857)
  t578 = extract<15:8>(v6857)
  t579 = extract<63:56>(v6979)
  t580 = extract<55:48>(v6979)
  t581 = extract<47:40>(v6979)
  t582 = extract<39:32>(v6979)
  t583 = extract<31:24>(v6979)
  t584 = extract<23:16>(v6979)
  t585 = extract<15:8>(v6979)
  t586 = extract<63:56>(v7113)
  t587 = extract<55:48>(v7113)
  t588 = extract<47:40>(v7113)
  t589 = extract<39:32>(v7113)
  t590 = extract<31:24>(v7113)
  t591 = extract<23:16>(v7113)
  t592 = extract<15:8>(v7113)
  t593 = extract<31:0>(v7157)
  t594 = (extract<31:0>(v7157) + zext<?>(v7176))
  t595 = (v7182 - (v7166 + zext<?>(v7200)))
  t596 = extract<31:0>(v7019)
  t597 = extract<63:56>(v7327)
  t598 = extract<55:48>(v7327)
  t599 = extract<47:40>(v7327)
  t600 = extract<39:32>(v7327)
  t601 = extract<31:24>(v7327)
  t602 = extract<23:16>(v7327)
  t603 = extract<15:8>(v7327)
  t604 = (v7312 & 0xffffff)
  t605 = extract<31:0>(v7368)
  t606 = -(v7353)
  t607 = (v7393 + extract<31:0>(v7419))
  t608 = (v7455 & 0xffffff)
  t609 = (v7455 - v7396)
  t610 = (v7474 - extract<31:0>(v7436))
  t611 = (0xffffff & v7483)
  t612 = extract<31:0>(v7523)
  t613 = -(v7466)
  t614 = (extract<31:0>(v7368) + extract<31:0>(v7419))
  t615 = (v7557 & 0xffffff)
  t616 = (extract<31:0>(v7580) & extract<31:0>(v7419))
  t617 = (v7582 | extract<31:0>(v7555))
  t618 = (v7492 - v7466)
  t619 = extract<63:56>(v7617)
  t620 = extract<55:48>(v7617)
  t621 = extract<47:40>(v7617)
  t622 = extract<39:32>(v7617)
  t623 = extract<31:24>(v7617)
  t624 = extract<23:16>(v7617)
  t625 = extract<15:8>(v7617)
  t626 = extract<63:56>(v7643)
  t627 = extract<55:48>(v7643)
  t628 = extract<47:40>(v7643)
  t629 = extract<39:32>(v7643)
  t630 = extract<31:24>(v7643)
  t631 = extract<23:16>(v7643)
  t632 = extract<15:8>(v7643)
  t633 = extract<63:56>(v6917)
  t634 = extract<55:48>(v6917)
  t635 = extract<47:40>(v6917)
  t636 = extract<39:32>(v6917)
  t637 = extract<31:24>(v6917)
  t638 = extract<23:16>(v6917)
  t639 = extract<15:8>(v6917)
  t640 = extract<63:56>(v7680)
  t641 = extract<55:48>(v7680)
  t642 = extract<47:40>(v7680)
  t643 = extract<39:32>(v7680)
  t644 = extract<31:24>(v7680)
  t645 = extract<23:16>(v7680)
  t646 = extract<15:8>(v7680)
  t647 = (v7396 + extract<31:0>(v7436))
  t648 = -(v7695)
  t649 = (v7704 & 0xffffff)
  t650 = (extract<31:0>(v7727) & extract<31:0>(v7436))
  t651 = (v7729 | extract<31:0>(v7693))
  t652 = (v7737 + v7532)
  t653 = (v7754 + v7590)
  t654 = (v7763 - v7745)
  t655 = extract<63:56>(v7818)
  t656 = extract<55:48>(v7818)
  t657 = extract<47:40>(v7818)
  t658 = extract<39:32>(v7818)
  t659 = extract<31:24>(v7818)
  t660 = extract<23:16>(v7818)
  t661 = extract<15:8>(v7818)
  t662 = extract<63:56>(v7867)
  t663 = extract<55:48>(v7867)
  t664 = extract<47:40>(v7867)
  t665 = extract<39:32>(v7867)
  t666 = extract<31:24>(v7867)
  t667 = extract<23:16>(v7867)
  t668 = extract<15:8>(v7867)
  t669 = extract<63:56>(v7970)
  t670 = extract<55:48>(v7970)
  t671 = extract<47:40>(v7970)
  t672 = extract<39:32>(v7970)
  t673 = extract<31:24>(v7970)
  t674 = extract<23:16>(v7970)
  t675 = extract<15:8>(v7970)
  t676 = extract<63:56>(v8094)
  t677 = extract<55:48>(v8094)
  t678 = extract<47:40>(v8094)
  t679 = extract<39:32>(v8094)
  t680 = extract<31:24>(v8094)
  t681 = extract<23:16>(v8094)
  t682 = extract<15:8>(v8094)
  t683 = extract<63:56>(v8194)
  t684 = extract<55:48>(v8194)
  t685 = extract<47:40>(v8194)
  t686 = extract<39:32>(v8194)
  t687 = extract<31:24>(v8194)
  t688 = extract<23:16>(v8194)
  t689 = extract<15:8>(v8194)
  t690 = extract<63:56>(v8215)
  t691 = extract<55:48>(v8215)
  t692 = extract<47:40>(v8215)
  t693 = extract<39:32>(v8215)
  t694 = extract<31:24>(v8215)
  t695 = extract<23:16>(v8215)
  t696 = extract<15:8>(v8215)
  t697 = extract<63:56>(v8268)
  t698 = extract<55:48>(v8268)
  t699 = extract<47:40>(v8268)
  t700 = extract<39:32>(v8268)
  t701 = extract<31:24>(v8268)
  t702 = extract<23:16>(v8268)
  t703 = extract<15:8>(v8268)
  t704 = extract<63:56>(v8405)
  t705 = extract<55:48>(v8405)
  t706 = extract<47:40>(v8405)
  t707 = extract<39:32>(v8405)
  t708 = extract<31:24>(v8405)
  t709 = extract<23:16>(v8405)
  t710 = extract<15:8>(v8405)
  t711 = extract<63:56>(v8652)
  t712 = extract<55:48>(v8652)
  t713 = extract<47:40>(v8652)
  t714 = extract<39:32>(v8652)
  t715 = extract<31:24>(v8652)
  t716 = extract<23:16>(v8652)
  t717 = extract<15:8>(v8652)
  t718 = extract<63:56>(v8692)
  t719 = extract<55:48>(v8692)
  t720 = extract<47:40>(v8692)
  t721 = extract<39:32>(v8692)
  t722 = extract<31:24>(v8692)
  t723 = extract<23:16>(v8692)
  t724 = extract<15:8>(v8692)
  t725 = extract<63:56>(v8690)
  t726 = extract<55:48>(v8690)
  t727 = extract<47:40>(v8690)
  t728 = extract<39:32>(v8690)
  t729 = extract<31:24>(v8690)
  t730 = extract<23:16>(v8690)
  t731 = extract<15:8>(v8690)
  t732 = extract<7:0>(v8838)
  t733 = (0x2 * extract<7:0>(v8838))
  t734 = (0x3 * extract<7:0>(v8838))
  t735 = (0x4 * extract<7:0>(v8838))
  t736 = (0x5 * extract<7:0>(v8838))
  t737 = (0x6 * extract<7:0>(v8838))
  t738 = (0x7 * extract<7:0>(v8838))
  t739 = (0x8 * extract<7:0>(v8838))
  t740 = (0x9 * extract<7:0>(v8838))
  t741 = (0xa * extract<7:0>(v8838))
  t742 = (0xb * extract<7:0>(v8838))
  t743 = (0xc * extract<7:0>(v8838))
  t744 = (0xd * extract<7:0>(v8838))
  t745 = (0xe * extract<7:0>(v8838))
  t746 = (0xf * extract<7:0>(v8838))
  t747 = (0x10 * extract<7:0>(v8838))
  t748 = (0x11 * extract<7:0>(v8838))
  t749 = (0x12 * extract<7:0>(v8838))
  t750 = (0x13 * extract<7:0>(v8838))
  t751 = (0x14 * extract<7:0>(v8838))
  t752 = (0x15 * extract<7:0>(v8838))
  t753 = (0x16 * extract<7:0>(v8838))
  t754 = (0x17 * extract<7:0>(v8838))
  t755 = (0x18 * extract<7:0>(v8838))
  t756 = (0x19 * extract<7:0>(v8838))
  t757 = (0x1a * extract<7:0>(v8838))
  t758 = (0x1b * extract<7:0>(v8838))
  t759 = (0x1c * extract<7:0>(v8838))
  t760 = (0x1d * extract<7:0>(v8838))
  t761 = (0x1e * extract<7:0>(v8838))
  t762 = (0x1f * extract<7:0>(v8838))
  t763 = (0x20 * extract<7:0>(v8838))
  t764 = (0x21 * extract<7:0>(v8838))
  t765 = (0x22 * extract<7:0>(v8838))
  t766 = (0x23 * extract<7:0>(v8838))
  t767 = (0x24 * extract<7:0>(v8838))
  t768 = (0x25 * extract<7:0>(v8838))
  t769 = (0x26 * extract<7:0>(v8838))
  t770 = (0x27 * extract<7:0>(v8838))
  t771 = (0x28 * extract<7:0>(v8838))
  t772 = (0x29 * extract<7:0>(v8838))
  t773 = (0x2a * extract<7:0>(v8838))
  t774 = (0x2b * extract<7:0>(v8838))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140193ee9: mov rax, qword ptr [r12]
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

    // 0x140b4b050: imul rsi, rax
    rsi = v2984;

    // 0x140b4b054: add r8, rsi
    r8 = t9;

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

    // 0x140b4b13a: imul r11, rax
    r11 = v3244;

    // 0x140b4b170: imul rcx, rdi
    rcx = v3314;

    // 0x140b4b189: add r8, r14
    r8 = t10;

    // 0x140b4b18c: sub r8, rcx
    r8 = t11;

    // 0x140b4b192: imul r8, rdx
    r8 = v3361;

    // 0x140b4b1a6: sub r10, r8
    r10 = t12;

    // 0x140b4b1b3: add r11, r10
    r11 = t13;

    // 0x140b4b1c0: add rcx, r8
    rcx = t14;

    // 0x140b4b1c3: imul r11, rax
    r11 = v3408;

    // 0x140b4b1c7: add rcx, r11
    rcx = t15;

    // 0x140b4b209: imul r14, rdi
    r14 = v3498;

    // 0x140b4b22d: imul r8, rdx
    r8 = v3537;

    // 0x140b4b257: imul r10, rax
    r10 = v3576;

    // 0x140b4b25b: mov r13, rax
    r13 = v2932;

    // 0x140b4b276: mov rax, r15
    rax = v2807;

    // 0x140b4b299: imul r10, rdi
    r10 = v3666;

    // 0x140b4b2a4: mov r8, r11
    r8 = v3457;

    // 0x140b4b2c7: imul r11, rdx
    r11 = v3700;

    // 0x140b4b2eb: imul r10, r13
    r10 = v3739;

    // 0x140b4b2ef: add rcx, r10
    rcx = v3765;

    // 0x140b4b303: mov r10, qword ptr [rbp - 8]
    r10 = v3135;

    // 0x140b4b307: mov r11, r10
    r11 = v3790;

    // 0x140b4b30a: xor r11, r8
    r11 = t16;

    // 0x140b4b30d: imul r11, r8
    r11 = t17;

    // 0x140b4b311: mov rcx, r11
    rcx = v3801;

    // 0x140b4b314: shr rcx, 0x3c
    rcx = t18;

    // 0x140b4b318: mov r15, r11
    r15 = v3801;

    // 0x140b4b31b: shr r15, 0x20
    r15 = t19;

    // 0x140b4b31f: shr r15, cl
    r15 = t20;

    // 0x140b4b32c: mov r14, r10
    r14 = v3790;

    // 0x140b4b32f: mov r13, r10
    r13 = v3790;

    // 0x140b4b332: xor r14, rbx
    r14 = t21;

    // 0x140b4b335: imul r14, rbx
    r14 = t22;

    // 0x140b4b339: mov rcx, r14
    rcx = v3843;

    // 0x140b4b33c: shr rcx, 0x3c
    rcx = t23;

    // 0x140b4b340: mov r10, r14
    r10 = v3843;

    // 0x140b4b343: shr r10, 0x20
    r10 = t24;

    // 0x140b4b347: shr r10, cl
    r10 = t25;

    // 0x140b4b34a: xor r15, r11
    r15 = t26;

    // 0x140b4b34d: imul r15, r8
    r15 = t27;

    // 0x140b4b351: xor r10, r14
    r10 = t28;

    // 0x140b4b354: imul r10, rbx
    r10 = t29;

    // 0x140b4b362: mov rbx, r13
    rbx = v3834;

    // 0x140b4b365: xor rbx, r11
    rbx = t30;

    // 0x140b4b368: imul rbx, r11
    rbx = t31;

    // 0x140b4b36c: mov rcx, rbx
    rcx = v3905;

    // 0x140b4b36f: shr rcx, 0x3c
    rcx = t32;

    // 0x140b4b373: mov r8, rbx
    r8 = v3905;

    // 0x140b4b376: shr r8, 0x20
    r8 = t33;

    // 0x140b4b37a: shr r8, cl
    r8 = t34;

    // 0x140b4b37d: xor r8, rbx
    r8 = t35;

    // 0x140b4b380: imul r8, r11
    r8 = t36;

    // 0x140b4b384: xor r8, r10
    r8 = t37;

    // 0x140b4b391: mov rbx, r13
    rbx = v3834;

    // 0x140b4b394: xor rbx, r11
    rbx = t38;

    // 0x140b4b397: imul rbx, r11
    rbx = t39;

    // 0x140b4b39b: mov rcx, rbx
    rcx = v3963;

    // 0x140b4b39e: shr rcx, 0x3c
    rcx = t40;

    // 0x140b4b3a2: mov r14, rbx
    r14 = v3963;

    // 0x140b4b3a5: shr r14, 0x20
    r14 = t41;

    // 0x140b4b3a9: shr r14, cl
    r14 = t42;

    // 0x140b4b3b6: xor rcx, r8
    rcx = t43;

    // 0x140b4b3b9: xor r14, rbx
    r14 = t44;

    // 0x140b4b3bc: imul r14, r11
    r14 = t45;

    // 0x140b4b3c0: xor r14, r10
    r14 = t46;

    // 0x140b4b3cd: xor r11, r14
    r11 = t47;

    // 0x140b4b3d0: xor r15, r10
    r15 = t48;

    // 0x140b4b3e4: add r8, r15
    r8 = t49;

    // 0x140b4b3e9: or r11, rcx
    r11 = t50;

    // 0x140b4b3ec: sete bl
    rbx = t51;

    // 0x140b4b3f9: mov r14, r13
    r14 = v3834;

    // 0x140b4b3fc: xor r14, r11
    r14 = t52;

    // 0x140b4b3ff: imul r14, r11
    r14 = t53;

    // 0x140b4b403: mov rcx, r14
    rcx = v4083;

    // 0x140b4b406: shr rcx, 0x3c
    rcx = t54;

    // 0x140b4b40a: mov r15, r14
    r15 = v4083;

    // 0x140b4b40d: shr r15, 0x20
    r15 = t55;

    // 0x140b4b411: shr r15, cl
    r15 = t56;

    // 0x140b4b414: xor r15, r14
    r15 = t57;

    // 0x140b4b417: imul r15, r11
    r15 = t58;

    // 0x140b4b41b: xor r15, r10
    r15 = t59;

    // 0x140b4b430: sete cl
    rcx = t60;

    // 0x140b4b433: and ecx, ebx
    rcx = t61;

    // 0x140b4b435: mov r13, rcx
    r13 = v4145;

    // 0x140b4b446: mov r11, r9
    r11 = v3053;

    // 0x140b4b449: xor r11, r10
    r11 = t62;

    // 0x140b4b44c: imul r11, r10
    r11 = t63;

    // 0x140b4b450: mov rcx, r11
    rcx = v4176;

    // 0x140b4b453: shr rcx, 0x3c
    rcx = t64;

    // 0x140b4b457: mov rbx, r11
    rbx = v4176;

    // 0x140b4b45a: shr rbx, 0x20
    rbx = t65;

    // 0x140b4b45e: shr rbx, cl
    rbx = t66;

    // 0x140b4b472: mov r12, r9
    r12 = v3053;

    // 0x140b4b475: xor r12, r14
    r12 = t67;

    // 0x140b4b478: imul r12, r14
    r12 = t68;

    // 0x140b4b47c: mov rcx, r12
    rcx = v4227;

    // 0x140b4b47f: shr rcx, 0x3c
    rcx = t69;

    // 0x140b4b483: mov r15, r12
    r15 = v4227;

    // 0x140b4b486: shr r15, 0x20
    r15 = t70;

    // 0x140b4b48a: shr r15, cl
    r15 = t71;

    // 0x140b4b48d: xor rbx, r11
    rbx = t72;

    // 0x140b4b490: imul rbx, r10
    rbx = t73;

    // 0x140b4b494: xor r15, r12
    r15 = t74;

    // 0x140b4b497: imul r15, r14
    r15 = t75;

    // 0x140b4b49b: imul r8, r13
    r8 = t76;

    // 0x140b4b4ad: sub r10, r8
    r10 = t77;

    // 0x140b4b4ba: imul r10, rcx
    r10 = v4293;

    // 0x140b4b4be: xor rbx, r15
    rbx = t78;

    // 0x140b4b4cd: xor r11, rbx
    r11 = t79;

    // 0x140b4b4d0: setne cl
    rcx = t80;

    // 0x140b4b4e4: mov r14, r9
    r14 = v3053;

    // 0x140b4b4e7: xor r14, rbx
    r14 = t81;

    // 0x140b4b4ea: imul r14, rbx
    r14 = t82;

    // 0x140b4b4ee: mov rcx, r14
    rcx = v4365;

    // 0x140b4b4f1: shr rcx, 0x3c
    rcx = t83;

    // 0x140b4b4f5: mov r12, r14
    r12 = v4365;

    // 0x140b4b4f8: shr r12, 0x20
    r12 = t84;

    // 0x140b4b4fc: shr r12, cl
    r12 = t85;

    // 0x140b4b4ff: xor r12, r14
    r12 = t86;

    // 0x140b4b502: imul r12, rbx
    r12 = t87;

    // 0x140b4b506: xor r12, r15
    r12 = t88;

    // 0x140b4b515: xor rbx, r12
    rbx = t89;

    // 0x140b4b518: setne cl
    rcx = t90;

    // 0x140b4b52c: mov r12, r9
    r12 = v3053;

    // 0x140b4b52f: xor r12, r14
    r12 = t91;

    // 0x140b4b532: imul r12, r14
    r12 = t92;

    // 0x140b4b536: mov rcx, r12
    rcx = v4452;

    // 0x140b4b539: shr rcx, 0x3c
    rcx = t93;

    // 0x140b4b53d: mov r13, r12
    r13 = v4452;

    // 0x140b4b540: shr r13, 0x20
    r13 = t94;

    // 0x140b4b544: shr r13, cl
    r13 = t95;

    // 0x140b4b547: xor r13, r12
    r13 = t96;

    // 0x140b4b54a: imul r13, r14
    r13 = t97;

    // 0x140b4b54e: xor r13, r15
    r13 = t98;

    // 0x140b4b55e: xor rcx, r13
    rcx = t99;

    // 0x140b4b561: setne r14b
    r14 = t100;

    // 0x140b4b56c: or rbx, r11
    rbx = t101;

    // 0x140b4b56f: or rbx, rcx
    rbx = t102;

    // 0x140b4b577: sete cl
    rcx = t103;

    // 0x140b4b57a: and ecx, edi
    rcx = t104;

    // 0x140b4b57c: mov rbx, rcx
    rbx = v4547;

    // 0x140b4b58d: xor r9, rdi
    r9 = t105;

    // 0x140b4b590: imul r9, rdi
    r9 = t106;

    // 0x140b4b594: mov rcx, r9
    rcx = v4576;

    // 0x140b4b597: shr rcx, 0x3c
    rcx = t107;

    // 0x140b4b59b: mov r11, r9
    r11 = v4576;

    // 0x140b4b59e: shr r11, 0x20
    r11 = t108;

    // 0x140b4b5a2: shr r11, cl
    r11 = t109;

    // 0x140b4b5a5: xor r11, r9
    r11 = t110;

    // 0x140b4b5a8: imul r11, rdi
    r11 = t111;

    // 0x140b4b5ac: xor r11, r15
    r11 = t112;

    // 0x140b4b5b6: add r10, r8
    r10 = t113;

    // 0x140b4b5b9: mov rcx, r11
    rcx = v4616;

    // 0x140b4b5bc: sub rcx, r10
    rcx = t114;

    // 0x140b4b5c9: add r8, rcx
    r8 = t115;

    // 0x140b4b5d6: mov r11, rsi
    r11 = v3051;

    // 0x140b4b5e0: mov rcx, r11
    rcx = v4673;

    // 0x140b4b5e7: mov rdi, r11
    rdi = v4673;

    // 0x140b4b5f1: imul r8, rbx
    r8 = t116;

    // 0x140b4b5f5: add r8, r10
    r8 = t117;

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
    r10 = t118;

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
    rdi = t119;

    // 0x140b4b723: sub rdi, r10
    rdi = t120;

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
    rdx = t121;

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
    r11 = t122;

    // 0x140b4b806: sub rdi, r11
    rdi = t123;

    // 0x140b4b809: mov r12, r11
    r12 = v5321;

    // 0x140b4b817: imul rdi, r11
    rdi = v5331;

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
    rax = t124;

    // 0x140b4b8af: sub rax, r10
    rax = t125;

    // 0x140b4b8b2: sub rax, rdx
    rax = v5547;

    // 0x140b4b8b5: sub rax, rdi
    rax = t126;

    // 0x140b4b8c2: add rdx, rax
    rdx = t127;

    // 0x140b4b8c5: add r12, qword ptr [rbp - 0xd8]
    r12 = t128;

    // 0x140b4b8cc: add r12, rdi
    r12 = t129;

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
    r15 = t130;

    // 0x140b4b8ff: add rbx, r15
    rbx = v5660;

    // 0x140b4b908: mov r8, qword ptr [rbp - 0x28]
    r8 = v3055;

    // 0x140b4b90c: mov r10d, r8d
    r10 = t131;

    // 0x140b4b90f: and r10d, r12d
    r10 = t132;

    // 0x140b4b912: mov eax, r8d
    rax = t133;

    // 0x140b4b915: and eax, 0x9711351
    rax = t134;

    // 0x140b4b91a: add eax, eax
    rax = t135;

    // 0x140b4b91c: lea r11d, [r8 + 0x29711351]
    r11 = t136;

    // 0x140b4b923: and r11d, r12d
    r11 = t137;

    // 0x140b4b926: neg eax
    rax = t138;

    // 0x140b4b928: lea edx, [r8 + rax]
    rdx = t139;

    // 0x140b4b92c: add edx, 0x29711351
    rdx = t140;

    // 0x140b4b932: and edx, r12d
    rdx = t141;

    // 0x140b4b935: mov rdi, r8
    rdi = v5674;

    // 0x140b4b938: shr rdi, 0x1e
    rdi = t142;

    // 0x140b4b93c: mov ecx, edi
    rcx = t143;

    // 0x140b4b93e: and ecx, r12d
    rcx = t144;

    // 0x140b4b941: mov r9, r8
    r9 = v5674;

    // 0x140b4b944: mov rax, r8
    rax = v5674;

    // 0x140b4b947: shr r9, 0x1d
    r9 = t145;

    // 0x140b4b94b: and r9d, 0x3374a12f
    r9 = t146;

    // 0x140b4b958: seta r8b
    r8 = t147;

    // 0x140b4b95f: adc edi, 0x39ba5097
    rdi = t148;

    // 0x140b4b965: mov r10d, edi
    r10 = t148;

    // 0x140b4b968: sub r10d, r9d
    r10 = t149;

    // 0x140b4b96b: sub r10d, r8d
    r10 = t150;

    // 0x140b4b96e: mov r11d, r10d
    r11 = t150;

    // 0x140b4b971: shl r10, 0x1e
    r10 = t151;

    // 0x140b4b975: or rdx, r10
    rdx = t152;

    // 0x140b4b978: and r11d, r12d
    r11 = t153;

    // 0x140b4b97b: mov r10, rax
    r10 = v5769;

    // 0x140b4b97e: shr r10, 0x3c
    r10 = t154;

    // 0x140b4b982: shr rax, 0x3b
    rax = t155;

    // 0x140b4b986: and al, 0xb
    rax = t156;

    // 0x140b4b988: and edi, r12d
    rdi = t157;

    // 0x140b4b98e: seta r11b
    r11 = t158;

    // 0x140b4b992: add r9d, r8d
    r9 = t159;

    // 0x140b4b995: neg r9d
    r9 = t160;

    // 0x140b4b99f: sete r9b
    r9 = t161;

    // 0x140b4b9a3: and r8b, r9b
    r8 = t162;

    // 0x140b4b9a6: or r8b, r11b
    r8 = t163;

    // 0x140b4b9a9: add r8b, al
    r8 = t164;

    // 0x140b4b9ae: adc r10b, 0
    r10 = t165;

    // 0x140b4b9b2: sub r10b, r8b
    r10 = t166;

    // 0x140b4b9b5: add r10b, 5
    r10 = t167;

    // 0x140b4b9b9: movzx edi, r10b
    rdi = t168;

    // 0x140b4b9bd: shl rdi, 0x3c
    rdi = t169;

    // 0x140b4b9cb: and rdx, rax
    rdx = t170;

    // 0x140b4b9ce: sub rdx, rbx
    rdx = t171;

    // 0x140b4b9d1: add rdx, rdi
    rdx = t172;

    // 0x140b4b9de: imul rdi, r13
    rdi = t173;

    // 0x140b4b9e2: imul rdx, qword ptr [rbp - 0x90]
    rdx = v6014;

    // 0x140b4b9ea: add r15, rdx
    r15 = t174;

    // 0x140b4b9ed: sub rsi, r15
    rsi = t175;

    // 0x140b4b9f0: sub rdi, rbx
    rdi = t176;

    // 0x140b4b9f3: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4935;

    // 0x140b4ba00: mov r9, qword ptr [rbp - 0x80]
    r9 = v3282;

    // 0x140b4ba07: mov r8, qword ptr [rbp - 0x18]
    r8 = v3096;

    // 0x140b4ba0b: sub r8, rbx
    r8 = t177;

    // 0x140b4ba0e: sub r9, rbx
    r9 = t178;

    // 0x140b4ba11: lea rcx, [rbx + rdx]
    rcx = t179;

    // 0x140b4ba15: sub rdi, rdx
    rdi = t180;

    // 0x140b4ba18: sub r8, rdx
    r8 = t181;

    // 0x140b4ba1b: sub r9, rdx
    r9 = t182;

    // 0x140b4ba1e: imul rdi, qword ptr [rbp - 0x68]
    rdi = t183;

    // 0x140b4ba23: add rcx, rdi
    rcx = t184;

    // 0x140b4ba26: sub r8, rdi
    r8 = t185;

    // 0x140b4ba29: sub rsi, rdi
    rsi = t186;

    // 0x140b4ba2c: sub r9, rdi
    r9 = t187;

    // 0x140b4ba2f: imul r8, qword ptr [rbp - 0x78]
    r8 = v6138;

    // 0x140b4ba34: add rcx, r8
    rcx = t188;

    // 0x140b4ba37: sub rsi, r8
    rsi = t189;

    // 0x140b4ba3a: sub r9, r8
    r9 = t190;

    // 0x140b4ba42: add rcx, rsi
    rcx = v6166;

    // 0x140b4ba45: sub r9, rsi
    r9 = v6182;

    // 0x140b4ba48: mov rax, qword ptr [rbp - 0x10]
    rax = v5448;

    // 0x140b4ba4c: or rax, qword ptr [rbp - 0xa0]
    rax = v5341;

    // 0x140b4ba57: imul r9, rax
    r9 = v6202;

    // 0x140b4ba5b: add r9, rcx
    r9 = t191;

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
    r9 = t192;

    // 0x140b4bab6: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4145;

    // 0x140b4baba: imul rdi, r9
    rdi = t193;

    // 0x140b4babe: add r13, rdi
    r13 = t194;

    // 0x140b4bb21: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3083;

    // 0x140b4bb39: mov rdx, rax
    rdx = v6374;

    // 0x140b4bbcd: sub r9, r13
    r9 = t195;

    // 0x140b4bbd0: add r9, rax
    r9 = t196;

    // 0x140b4bbd3: mov r8, qword ptr [rbp - 0x90]
    r8 = v4301;

    // 0x140b4bbda: imul r9, r8
    r9 = v6812;

    // 0x140b4bbde: add rdi, r9
    rdi = t197;

    // 0x140b4bbe1: add r9, r13
    r9 = t198;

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
    rcx = t199;

    // 0x140b4bbfd: mov rax, qword ptr [rbp - 0x20]
    rax = v6332;

    // 0x140b4bc01: sub rax, rdi
    rax = t200;

    // 0x140b4bc04: imul rax, rcx
    rax = t201;

    // 0x140b4bc08: add rdi, rax
    rdi = t202;

    // 0x140b4bc0b: add r9, rax
    r9 = t203;

    // 0x140b4bc0e: neg rdi
    rdi = t204;

    // 0x140b4bc11: imul rdi, qword ptr [rbp - 0x18]
    rdi = v6905;

    // 0x140b4bc16: add r9, rdi
    r9 = t205;

    // 0x140b4bc19: mov rax, qword ptr [rbp - 0xf8]
    rax = v4428;

    // 0x140b4bc20: or rax, qword ptr [rbp - 0xf0]
    rax = t206;

    // 0x140b4bc27: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4341;

    // 0x140b4bc2e: or rcx, rax
    rcx = t207;

    // 0x140b4bc31: or rcx, qword ptr [rbp - 0x48]
    rcx = v6936;

    // 0x140b4bc35: or rcx, qword ptr [rbp - 0xa0]
    rcx = t208;

    // 0x140b4bc3c: or rcx, rdx
    rcx = t209;

    // 0x140b4bc3f: mov r14, rdx
    r14 = v6853;

    // 0x140b4bc49: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5448;

    // 0x140b4bc4d: or rcx, rdi
    rcx = v6957;

    // 0x140b4bc61: imul rax, rcx
    rax = t210;

    // 0x140b4bc6f: add rcx, rax
    rcx = t211;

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
    rdx = v6977;

    // 0x140b4bcb5: add r10, rsi
    r10 = v7051;

    // 0x140b4bcbc: imul rbx, qword ptr [rbp - 0xc8]
    rbx = t212;

    // 0x140b4bcd2: mov rsi, r13
    rsi = v7015;

    // 0x140b4bcd8: and rcx, rdx
    rcx = t213;

    // 0x140b4bcdb: mov r10, r13
    r10 = v7015;

    // 0x140b4bce2: mov rdi, r15
    rdi = v7019;

    // 0x140b4bce5: shr rdi, 0x28
    rdi = t214;

    // 0x140b4bcec: or ebx, edi
    rbx = t215;

    // 0x140b4bcf1: adc r10d, edi
    r10 = t216;

    // 0x140b4bcfa: sbb r10d, ebx
    r10 = t217;

    // 0x140b4bcfd: shl r10, 0x28
    r10 = t218;

    // 0x140b4bd01: or r10, rax
    r10 = v7215;

    // 0x140b4bd0e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3070;

    // 0x140b4bd12: imul rax, rdx
    rax = t219;

    // 0x140b4bd16: sub rdx, r10
    rdx = t220;

    // 0x140b4bd19: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4145;

    // 0x140b4bd1d: or rcx, r8
    rcx = t221;

    // 0x140b4bd20: imul rcx, rdx
    rcx = t222;

    // 0x140b4bd24: add r10, rcx
    r10 = t223;

    // 0x140b4bd27: sub rax, r10
    rax = t224;

    // 0x140b4bd2a: imul rax, r11
    rax = t225;

    // 0x140b4bd2e: add r10, rax
    r10 = t226;

    // 0x140b4bd31: add rax, rcx
    rax = t227;

    // 0x140b4bd34: sub rdx, rax
    rdx = t228;

    // 0x140b4bd3a: or eax, r15d
    rax = t229;

    // 0x140b4bd3d: lea esi, [r15 + r13]
    rsi = t230;

    // 0x140b4bd41: mov rdi, r15
    rdi = v7019;

    // 0x140b4bd44: mov ecx, esi
    rcx = t230;

    // 0x140b4bd48: imul rdx, r14
    rdx = v7294;

    // 0x140b4bd5a: and ecx, edx
    rcx = t231;

    // 0x140b4bd5e: shr rdi, 0x18
    rdi = t232;

    // 0x140b4bd62: mov r11, r13
    r11 = v7015;

    // 0x140b4bd6f: lea ebx, [r11 + rdi]
    rbx = t233;

    // 0x140b4bd73: or r11d, edi
    r11 = t234;

    // 0x140b4bd7b: seta r14b
    r14 = t235;

    // 0x140b4bd84: seta r8b
    r8 = t236;

    // 0x140b4bd92: mov rax, qword ptr [rbp - 0x120]
    rax = v3617;

    // 0x140b4bd99: mov r15, qword ptr [rbp - 0x110]
    r15 = v3769;

    // 0x140b4bda4: add ebx, r14d
    rbx = t237;

    // 0x140b4bda7: mov ecx, ebx
    rcx = t237;

    // 0x140b4bda9: and ecx, edx
    rcx = t238;

    // 0x140b4bdab: sub ebx, r11d
    rbx = t239;

    // 0x140b4bdae: sub ebx, r8d
    rbx = t240;

    // 0x140b4bdb1: and edx, ebx
    rdx = t241;

    // 0x140b4bdb3: shl rbx, 0x18
    rbx = t242;

    // 0x140b4bdb7: or rsi, rbx
    rsi = v7500;

    // 0x140b4bdbe: mov r15, qword ptr [rbp - 8]
    r15 = v3135;

    // 0x140b4bdc2: shr r15, 0x30
    r15 = t243;

    // 0x140b4bdc9: or ebx, r15d
    rbx = t244;

    // 0x140b4bdd1: seta al
    rax = t245;

    // 0x140b4bdd4: add edi, r14d
    rdi = t246;

    // 0x140b4bde0: sete r12b
    r12 = t247;

    // 0x140b4bde4: and r12d, r14d
    r12 = t248;

    // 0x140b4bde7: or r12d, eax
    r12 = t249;

    // 0x140b4bdf8: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5627;

    // 0x140b4bdff: lea rdx, [r14 + rcx + 0x330d9]
    rdx = t250;

    // 0x140b4be0b: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2673;

    // 0x140b4be15: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6234;

    // 0x140b4be21: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7094;

    // 0x140b4be2c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7113;

    // 0x140b4be37: seta al
    rax = t251;

    // 0x140b4be3a: add r11d, r8d
    r11 = t252;

    // 0x140b4be3d: neg r11d
    r11 = t253;

    // 0x140b4be49: sete cl
    rcx = t254;

    // 0x140b4be4c: and ecx, r8d
    rcx = t255;

    // 0x140b4be4f: or ecx, eax
    rcx = t256;

    // 0x140b4be51: add ecx, ebx
    rcx = t257;

    // 0x140b4be53: add r13d, r15d
    r13 = t258;

    // 0x140b4be56: add r13d, r12d
    r13 = t259;

    // 0x140b4be59: sub r13d, ecx
    r13 = t260;

    // 0x140b4be66: and rdx, rsi
    rdx = t261;

    // 0x140b4be69: shl r13, 0x30
    r13 = t262;

    // 0x140b4be6d: or rdx, r13
    rdx = t263;

    // 0x140b4be70: mov rax, qword ptr [rbp - 8]
    rax = v3135;

    // 0x140b4be74: sub rax, rdx
    rax = t264;

    // 0x140b4be7c: add rax, rdx
    rax = v7797;

    // 0x140b4be83: sub rdx, r10
    rdx = t265;

    // 0x140b4be86: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7327;

    // 0x140b4be8a: sub rdx, rcx
    rdx = t266;

    // 0x140b4be8d: imul rdx, qword ptr [rbp - 0x18]
    rdx = v7847;

    // 0x140b4be92: add rdx, r10
    rdx = t267;

    // 0x140b4be95: add rdx, rcx
    rdx = t268;

    // 0x140b4bea9: imul rax, qword ptr [rbp - 0x98]
    rax = t269;

    // 0x140b4bebb: add rcx, rax
    rcx = t270;

    // 0x140b4befc: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3109;

    // 0x140b4bf03: imul rsi, r11
    rsi = t271;

    // 0x140b4bf07: add rsi, rax
    rsi = t272;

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
    r8 = t273;

    // 0x140b4bf38: sub rax, rcx
    rax = v7936;

    // 0x140b4bf3b: sub rax, r8
    rax = t274;

    // 0x140b4bf3e: imul rax, r9
    rax = v8005;

    // 0x140b4bf4c: imul rdi, r13
    rdi = t275;

    // 0x140b4bf5a: add rbx, rdi
    rbx = t276;

    // 0x140b4bf5d: imul rbx, r9
    rbx = v8025;

    // 0x140b4bf61: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5341;

    // 0x140b4bf68: or r9, rdx
    r9 = v7960;

    // 0x140b4bf6b: mov r12, qword ptr [rbp - 0x68]
    r12 = v4547;

    // 0x140b4bf6f: or r9, r12
    r9 = t277;

    // 0x140b4bf72: or r9, qword ptr [rbp - 0xe0]
    r9 = t278;

    // 0x140b4bf79: mov r10, qword ptr [rbp - 0x138]
    r10 = v2794;

    // 0x140b4bf80: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3163;

    // 0x140b4bf84: sub r10, rcx
    r10 = v8062;

    // 0x140b4bf87: or r9, r13
    r9 = t279;

    // 0x140b4bf8a: mov r15, qword ptr [rbp - 0x10]
    r15 = v5448;

    // 0x140b4bf8e: or r9, r15
    r9 = v8074;

    // 0x140b4bf91: imul r9, r10
    r9 = t280;

    // 0x140b4bf95: add r9, rcx
    r9 = v8090;

    // 0x140b4bf98: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2673;

    // 0x140b4bfb0: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3109;

    // 0x140b4bfb7: imul r9, r10
    r9 = t281;

    // 0x140b4bfbe: imul r11, r10
    r11 = t282;

    // 0x140b4bfc2: add r9, rsi
    r9 = t283;

    // 0x140b4bfc5: sub r11, rsi
    r11 = t284;

    // 0x140b4bfc8: add rax, r8
    rax = t285;

    // 0x140b4bfcb: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7970;

    // 0x140b4bfd2: sub r8, rax
    r8 = t286;

    // 0x140b4bfd5: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6857;

    // 0x140b4bfd9: imul r8, rsi
    r8 = t287;

    // 0x140b4bfdd: or rsi, rdx
    rsi = t288;

    // 0x140b4bfe0: mov r10, rdx
    r10 = v8037;

    // 0x140b4bfe3: or rsi, r15
    rsi = v8174;

    // 0x140b4bfe6: imul rsi, r11
    rsi = t289;

    // 0x140b4bfea: add rsi, r9
    rsi = t290;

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
    rsi = t291;

    // 0x140b4c012: add rcx, rax
    rcx = t292;

    // 0x140b4c015: neg rcx
    rcx = t293;

    // 0x140b4c018: imul rcx, qword ptr [rbp - 0x18]
    rcx = v8256;

    // 0x140b4c01d: add rcx, rsi
    rcx = t294;

    // 0x140b4c027: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4028;

    // 0x140b4c02e: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4616;

    // 0x140b4c035: sub rsi, rcx
    rsi = t295;

    // 0x140b4c042: add rax, rsi
    rax = t296;

    // 0x140b4c045: imul rax, r12
    rax = t297;

    // 0x140b4c049: add rax, rcx
    rax = t298;

    // 0x140b4c04c: mov rsi, qword ptr [rbp - 0x108]
    rsi = v5056;

    // 0x140b4c053: sub rsi, rax
    rsi = t299;

    // 0x140b4c060: add rcx, rsi
    rcx = t300;

    // 0x140b4c063: mov r9, qword ptr [rbp - 0x70]
    r9 = v5025;

    // 0x140b4c06b: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5519;

    // 0x140b4c072: sub rdx, rax
    rdx = t301;

    // 0x140b4c075: sub rdx, rcx
    rdx = v8349;

    // 0x140b4c082: add rsi, rdx
    rsi = t302;

    // 0x140b4c085: add rax, qword ptr [rbp - 0xd8]
    rax = t303;

    // 0x140b4c08c: add rax, rcx
    rax = v8375;

    // 0x140b4c099: add rcx, rax
    rcx = t304;

    // 0x140b4c0a0: add rcx, rsi
    rcx = v8393;

    // 0x140b4c0aa: imul r14, r13
    r14 = t305;

    // 0x140b4c0ae: sub rdi, rbx
    rdi = t306;

    // 0x140b4c0bb: add rax, rdi
    rax = t307;

    // 0x140b4c0be: imul rax, r12
    rax = t308;

    // 0x140b4c0c2: sub rdi, rax
    rdi = t309;

    // 0x140b4c0cf: add rcx, rdi
    rcx = t310;

    // 0x140b4c0d2: imul rcx, qword ptr [rbp - 0x78]
    rcx = v8460;

    // 0x140b4c0d7: sub rdi, rcx
    rdi = t311;

    // 0x140b4c0e4: add rsi, rdi
    rsi = t312;

    // 0x140b4c0eb: sub rdi, rsi
    rdi = v8472;

    // 0x140b4c0f8: add r8, rdi
    r8 = t313;

    // 0x140b4c0fb: imul r8, r10
    r8 = v8504;

    // 0x140b4c0ff: sub rdi, r8
    rdi = t314;

    // 0x140b4c10c: add r9, rdi
    r9 = t315;

    // 0x140b4c113: add r14, qword ptr [rbp - 0x130]
    r14 = t316;

    // 0x140b4c11a: add r14, rbx
    r14 = t317;

    // 0x140b4c11d: add r14, rax
    r14 = t318;

    // 0x140b4c120: add r14, rcx
    r14 = t319;

    // 0x140b4c123: add r14, rsi
    r14 = v8562;

    // 0x140b4c126: add r14, r8
    r14 = t320;

    // 0x140b4c129: add r14, r9
    r14 = v8578;

    // 0x140b4c136: add rax, r14
    rax = t321;

    // 0x140b4c139: add rax, qword ptr [rbp - 0x20]
    rax = t322;

    // 0x140b4c13d: mov r12, r11
    r12 = v8202;

    // 0x140b4c147: pop rbp
    rbp = v2057;

    // 0x1403b9f94: mov rsp, r12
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

    // 0x14014ff78: mov rsi, r8
    rsi = v8646;

    // 0x14014ff7b: mov rax, rcx
    rax = v8640;

    // 0x14014ff88: mov r10, rsi
    r10 = v8774;

    // 0x14014ff8b: imul r10, r8
    r10 = t323;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8782;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t324;

    // 0x14014ff96: mov rcx, r10
    rcx = v8782;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t325;

    // 0x14014ff9d: shr rbx, cl
    rbx = t326;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8696;

    // 0x14014ffa3: xor rbx, r10
    rbx = t327;

    // 0x14014ffa6: imul rbx, r8
    rbx = t328;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t329;

    // 0x14014ffad: shl rax, 0x30
    rax = t330;

    // 0x14014ffb1: or rax, r9
    rax = t331;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t332;

    // 0x14014ffc9: neg rcx
    rcx = t333;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t334;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t335;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t336;

    // 0x14014fff8: imul rdx, rbx
    rdx = t337;

    // 0x140150003: sub r9, rdx
    r9 = t338;

    // 0x140150006: mov rdx, rax
    rdx = v8838;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t339;
    *(uint8_t*)0x7fff001fee4e = t340;
    *(uint8_t*)0x7fff001fee4d = t341;
    *(uint8_t*)0x7fff001fee4c = t342;
    *(uint8_t*)0x7fff001fee4b = t343;
    *(uint8_t*)0x7fff001fee4a = t344;
    *(uint8_t*)0x7fff001fee49 = t345;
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
    *(uint8_t*)0x7fff001fee77 = t346;
    *(uint8_t*)0x7fff001fee76 = t347;
    *(uint8_t*)0x7fff001fee75 = t348;
    *(uint8_t*)0x7fff001fee74 = t349;
    *(uint8_t*)0x7fff001fee73 = t350;
    *(uint8_t*)0x7fff001fee72 = t351;
    *(uint8_t*)0x7fff001fee71 = t352;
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
    *(uint8_t*)0x7fff001fee97 = t353;
    *(uint8_t*)0x7fff001fee96 = t354;
    *(uint8_t*)0x7fff001fee95 = t355;
    *(uint8_t*)0x7fff001fee94 = t356;
    *(uint8_t*)0x7fff001fee93 = t357;
    *(uint8_t*)0x7fff001fee92 = t358;
    *(uint8_t*)0x7fff001fee91 = t359;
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
    *(uint8_t*)0x7fff001feecf = t360;
    *(uint8_t*)0x7fff001feece = t361;
    *(uint8_t*)0x7fff001feecd = t362;
    *(uint8_t*)0x7fff001feecc = t363;
    *(uint8_t*)0x7fff001feecb = t364;
    *(uint8_t*)0x7fff001feeca = t365;
    *(uint8_t*)0x7fff001feec9 = t366;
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
    *(uint8_t*)0x7fff001fee27 = t367;
    *(uint8_t*)0x7fff001fee26 = t368;
    *(uint8_t*)0x7fff001fee25 = t369;
    *(uint8_t*)0x7fff001fee24 = t370;
    *(uint8_t*)0x7fff001fee23 = t371;
    *(uint8_t*)0x7fff001fee22 = t372;
    *(uint8_t*)0x7fff001fee21 = t373;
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
    *(uint8_t*)0x7fff001fef2f = t374;
    *(uint8_t*)0x7fff001fef2e = t375;
    *(uint8_t*)0x7fff001fef2d = t376;
    *(uint8_t*)0x7fff001fef2c = t377;
    *(uint8_t*)0x7fff001fef2b = t378;
    *(uint8_t*)0x7fff001fef2a = t379;
    *(uint8_t*)0x7fff001fef29 = t380;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t381;
    *(uint8_t*)0x7fff001fef3e = t382;
    *(uint8_t*)0x7fff001fef3d = t383;
    *(uint8_t*)0x7fff001fef3c = t384;
    *(uint8_t*)0x7fff001fef3b = t385;
    *(uint8_t*)0x7fff001fef3a = t386;
    *(uint8_t*)0x7fff001fef39 = t387;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t388;
    *(uint8_t*)0x7fff001fef46 = t389;
    *(uint8_t*)0x7fff001fef45 = t390;
    *(uint8_t*)0x7fff001fef44 = t391;
    *(uint8_t*)0x7fff001fef43 = t392;
    *(uint8_t*)0x7fff001fef42 = t393;
    *(uint8_t*)0x7fff001fef41 = t394;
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
    *(uint8_t*)0x7fff001fef67 = t395;
    *(uint8_t*)0x7fff001fef66 = t396;
    *(uint8_t*)0x7fff001fef65 = t397;
    *(uint8_t*)0x7fff001fef64 = t398;
    *(uint8_t*)0x7fff001fef63 = t399;
    *(uint8_t*)0x7fff001fef62 = t400;
    *(uint8_t*)0x7fff001fef61 = t401;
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
    *(uint8_t*)0x7fff001fef97 = t402;
    *(uint8_t*)0x7fff001fef96 = t403;
    *(uint8_t*)0x7fff001fef95 = t404;
    *(uint8_t*)0x7fff001fef94 = t405;
    *(uint8_t*)0x7fff001fef93 = t406;
    *(uint8_t*)0x7fff001fef92 = t407;
    *(uint8_t*)0x7fff001fef91 = t408;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t409;
    *(uint8_t*)0x7fff001fef9e = t410;
    *(uint8_t*)0x7fff001fef9d = t411;
    *(uint8_t*)0x7fff001fef9c = t412;
    *(uint8_t*)0x7fff001fef9b = t413;
    *(uint8_t*)0x7fff001fef9a = t414;
    *(uint8_t*)0x7fff001fef99 = t415;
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
    *(uint8_t*)0x7fff001fefb7 = t416;
    *(uint8_t*)0x7fff001fefb6 = t417;
    *(uint8_t*)0x7fff001fefb5 = t418;
    *(uint8_t*)0x7fff001fefb4 = t419;
    *(uint8_t*)0x7fff001fefb3 = t420;
    *(uint8_t*)0x7fff001fefb2 = t421;
    *(uint8_t*)0x7fff001fefb1 = t422;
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

    // 0x140475390: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140193efa: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140193f0b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140b4af64: push rbp
    *(uint8_t*)0x7fff001fee37 = t395;
    *(uint8_t*)0x7fff001fee36 = t396;
    *(uint8_t*)0x7fff001fee35 = t397;
    *(uint8_t*)0x7fff001fee34 = t398;
    *(uint8_t*)0x7fff001fee33 = t399;
    *(uint8_t*)0x7fff001fee32 = t400;
    *(uint8_t*)0x7fff001fee31 = t401;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b4af7f: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t423;
    *(uint8_t*)0x7fff001fecfe = t424;
    *(uint8_t*)0x7fff001fecfd = t425;
    *(uint8_t*)0x7fff001fecfc = t426;
    *(uint8_t*)0x7fff001fecfb = t427;
    *(uint8_t*)0x7fff001fecfa = t428;
    *(uint8_t*)0x7fff001fecf9 = t429;
    *(uint64_t*)0x7fff001fecf8 = v2794;

    // 0x140b4afa7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x8869975a68871b33;

    // 0x140b4afae: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2835;

    // 0x140b4afbe: cmp r15, rax
    *(bytes<0>*)<sym> = 0x8869975a68871b34;

    // 0x140b4aff0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4bcf71b881ff37d;

    // 0x140b4b003: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x4bcf71b881ff37e;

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
    *(uint8_t*)0x7fff001fedff = t430;
    *(uint8_t*)0x7fff001fedfe = t431;
    *(uint8_t*)0x7fff001fedfd = t432;
    *(uint8_t*)0x7fff001fedfc = t433;
    *(uint8_t*)0x7fff001fedfb = t434;
    *(uint8_t*)0x7fff001fedfa = t435;
    *(uint8_t*)0x7fff001fedf9 = t436;
    *(uint64_t*)0x7fff001fedf8 = v3013;

    // 0x140b4b05c: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t437;
    *(uint8_t*)0x7fff001fee16 = t438;
    *(uint8_t*)0x7fff001fee15 = t439;
    *(uint8_t*)0x7fff001fee14 = t440;
    *(uint8_t*)0x7fff001fee13 = t441;
    *(uint8_t*)0x7fff001fee12 = t442;
    *(uint8_t*)0x7fff001fee11 = t443;
    *(uint64_t*)0x7fff001fee10 = v3038;

    // 0x140b4b072: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t444;
    *(uint8_t*)0x7fff001fee0e = t445;
    *(uint8_t*)0x7fff001fee0d = t446;
    *(uint8_t*)0x7fff001fee0c = t447;
    *(uint8_t*)0x7fff001fee0b = t448;
    *(uint8_t*)0x7fff001fee0a = t449;
    *(uint8_t*)0x7fff001fee09 = t450;
    *(uint64_t*)0x7fff001fee08 = v3055;

    // 0x140b4b086: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t451;
    *(uint8_t*)0x7fff001fedde = t452;
    *(uint8_t*)0x7fff001feddd = t453;
    *(uint8_t*)0x7fff001feddc = t454;
    *(uint8_t*)0x7fff001feddb = t455;
    *(uint8_t*)0x7fff001fedda = t456;
    *(uint8_t*)0x7fff001fedd9 = t457;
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
    *(uint8_t*)0x7fff001fee1f = t458;
    *(uint8_t*)0x7fff001fee1e = t459;
    *(uint8_t*)0x7fff001fee1d = t460;
    *(uint8_t*)0x7fff001fee1c = t461;
    *(uint8_t*)0x7fff001fee1b = t462;
    *(uint8_t*)0x7fff001fee1a = t463;
    *(uint8_t*)0x7fff001fee19 = t464;
    *(uint64_t*)0x7fff001fee18 = v3096;

    // 0x140b4b0ad: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t465;
    *(uint8_t*)0x7fff001fed66 = t466;
    *(uint8_t*)0x7fff001fed65 = t467;
    *(uint8_t*)0x7fff001fed64 = t468;
    *(uint8_t*)0x7fff001fed63 = t469;
    *(uint8_t*)0x7fff001fed62 = t470;
    *(uint8_t*)0x7fff001fed61 = t471;
    *(uint64_t*)0x7fff001fed60 = v3109;

    // 0x140b4b0bc: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t472;
    *(uint8_t*)0x7fff001fedf6 = t473;
    *(uint8_t*)0x7fff001fedf5 = t474;
    *(uint8_t*)0x7fff001fedf4 = t475;
    *(uint8_t*)0x7fff001fedf3 = t476;
    *(uint8_t*)0x7fff001fedf2 = t477;
    *(uint8_t*)0x7fff001fedf1 = t478;
    *(uint64_t*)0x7fff001fedf0 = v3122;

    // 0x140b4b0c8: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t479;
    *(uint8_t*)0x7fff001fee2e = t480;
    *(uint8_t*)0x7fff001fee2d = t481;
    *(uint8_t*)0x7fff001fee2c = t482;
    *(uint8_t*)0x7fff001fee2b = t483;
    *(uint8_t*)0x7fff001fee2a = t484;
    *(uint8_t*)0x7fff001fee29 = t485;
    *(uint64_t*)0x7fff001fee28 = v3135;

    // 0x140b4b0d4: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t486;
    *(uint8_t*)0x7fff001fed86 = t487;
    *(uint8_t*)0x7fff001fed85 = t488;
    *(uint8_t*)0x7fff001fed84 = t489;
    *(uint8_t*)0x7fff001fed83 = t490;
    *(uint8_t*)0x7fff001fed82 = t491;
    *(uint8_t*)0x7fff001fed81 = t492;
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
    *(bytes<0>*)<sym> = 0x7996fe7088405130;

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
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x14;
    *(uint8_t*)0x7fff001fed21 = 0xff;
    *(uint64_t*)0x7fff001fed20 = v3769;

    // 0x140b4b3d3: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = t493;
    *(uint8_t*)0x7fff001fed0e = t494;
    *(uint8_t*)0x7fff001fed0d = t495;
    *(uint8_t*)0x7fff001fed0c = t496;
    *(uint8_t*)0x7fff001fed0b = t497;
    *(uint8_t*)0x7fff001fed0a = t498;
    *(uint8_t*)0x7fff001fed09 = t499;
    *(uint64_t*)0x7fff001fed08 = v4028;

    // 0x140b4b428: cmp r15, rcx
    *(bytes<0>*)<sym> = t500;

    // 0x140b4b433: and ecx, ebx
    *(bytes<0>*)<sym> = t501;

    // 0x140b4b438: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t502;
    *(uint8_t*)0x7fff001fee06 = t503;
    *(uint8_t*)0x7fff001fee05 = t504;
    *(uint8_t*)0x7fff001fee04 = t505;
    *(uint8_t*)0x7fff001fee03 = t506;
    *(uint8_t*)0x7fff001fee02 = t507;
    *(uint8_t*)0x7fff001fee01 = t508;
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
    *(bytes<0>*)<sym> = t509;

    // 0x140b4b57f: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t510;
    *(uint8_t*)0x7fff001fedce = t511;
    *(uint8_t*)0x7fff001fedcd = t512;
    *(uint8_t*)0x7fff001fedcc = t513;
    *(uint8_t*)0x7fff001fedcb = t514;
    *(uint8_t*)0x7fff001fedca = t515;
    *(uint8_t*)0x7fff001fedc9 = t516;
    *(uint64_t*)0x7fff001fedc8 = v4547;

    // 0x140b4b5af: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t517;
    *(uint8_t*)0x7fff001fed1e = t518;
    *(uint8_t*)0x7fff001fed1d = t519;
    *(uint8_t*)0x7fff001fed1c = t520;
    *(uint8_t*)0x7fff001fed1b = t521;
    *(uint8_t*)0x7fff001fed1a = t522;
    *(uint8_t*)0x7fff001fed19 = t523;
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
    *(uint8_t*)0x7fff001fedaf = 0xec;
    *(uint8_t*)0x7fff001fedae = 0x12;
    *(uint8_t*)0x7fff001fedad = 0x37;
    *(uint8_t*)0x7fff001fedac = 0x4f;
    *(uint8_t*)0x7fff001fedab = 0xaa;
    *(uint8_t*)0x7fff001fedaa = 0x57;
    *(uint8_t*)0x7fff001feda9 = 0xff;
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
    *(uint8_t*)0x7fff001fed4f = t524;
    *(uint8_t*)0x7fff001fed4e = t525;
    *(uint8_t*)0x7fff001fed4d = t526;
    *(uint8_t*)0x7fff001fed4c = t527;
    *(uint8_t*)0x7fff001fed4b = t528;
    *(uint8_t*)0x7fff001fed4a = t529;
    *(uint8_t*)0x7fff001fed49 = t530;
    *(uint64_t*)0x7fff001fed48 = v5627;

    // 0x140b4b90c: mov r10d, r8d
    *(bytes<0>*)<sym> = t531;

    // 0x140b4b90f: and r10d, r12d
    *(bytes<0>*)<sym> = t532;

    // 0x140b4b912: mov eax, r8d
    *(bytes<0>*)<sym> = t531;

    // 0x140b4b915: and eax, 0x9711351
    *(bytes<0>*)<sym> = t533;

    // 0x140b4b91a: add eax, eax
    *(bytes<0>*)<sym> = t534;

    // 0x140b4b91c: lea r11d, [r8 + 0x29711351]
    *(bytes<0>*)<sym> = t535;

    // 0x140b4b923: and r11d, r12d
    *(bytes<0>*)<sym> = t536;

    // 0x140b4b926: neg eax
    *(bytes<0>*)<sym> = t537;

    // 0x140b4b928: lea edx, [r8 + rax]
    *(bytes<0>*)<sym> = t538;

    // 0x140b4b92c: add edx, 0x29711351
    *(bytes<0>*)<sym> = t539;

    // 0x140b4b932: and edx, r12d
    *(bytes<0>*)<sym> = t540;

    // 0x140b4b93c: mov ecx, edi
    *(bytes<0>*)<sym> = t541;

    // 0x140b4b93e: and ecx, r12d
    *(bytes<0>*)<sym> = t542;

    // 0x140b4b94b: and r9d, 0x3374a12f
    *(bytes<0>*)<sym> = t543;

    // 0x140b4b955: cmp edx, r11d
    *(bytes<0>*)<sym> = t544;

    // 0x140b4b95c: cmp r11d, r10d
    *(bytes<0>*)<sym> = t545;

    // 0x140b4b95f: adc edi, 0x39ba5097
    *(bytes<0>*)<sym> = t546;

    // 0x140b4b968: sub r10d, r9d
    *(bytes<0>*)<sym> = t547;

    // 0x140b4b96b: sub r10d, r8d
    *(bytes<0>*)<sym> = t548;

    // 0x140b4b978: and r11d, r12d
    *(bytes<0>*)<sym> = t549;

    // 0x140b4b988: and edi, r12d
    *(bytes<0>*)<sym> = t550;

    // 0x140b4b98b: cmp r11d, edi
    *(bytes<0>*)<sym> = t551;

    // 0x140b4b992: add r9d, r8d
    *(bytes<0>*)<sym> = t552;

    // 0x140b4b995: neg r9d
    *(bytes<0>*)<sym> = t553;

    // 0x140b4b998: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t554;

    // 0x140b4b9ac: cmp edi, ecx
    *(bytes<0>*)<sym> = t555;

    // 0x140b4b9b9: movzx edi, r10b
    *(bytes<0>*)<sym> = t556;
    *(bytes<0>*)<sym> = t557;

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
    *(uint8_t*)0x7fff001fedff = t558;
    *(uint8_t*)0x7fff001fedfe = t559;
    *(uint8_t*)0x7fff001fedfd = t560;
    *(uint8_t*)0x7fff001fedfc = t561;
    *(uint8_t*)0x7fff001fedfb = t562;
    *(uint8_t*)0x7fff001fedfa = t563;
    *(uint8_t*)0x7fff001fedf9 = t564;
    *(uint64_t*)0x7fff001fedf8 = v6234;

    // 0x140b4bab2: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t565;
    *(uint8_t*)0x7fff001fee16 = t566;
    *(uint8_t*)0x7fff001fee15 = t567;
    *(uint8_t*)0x7fff001fee14 = t568;
    *(uint8_t*)0x7fff001fee13 = t569;
    *(uint8_t*)0x7fff001fee12 = t570;
    *(uint8_t*)0x7fff001fee11 = t571;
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
    *(uint8_t*)0x7fff001fedf7 = t572;
    *(uint8_t*)0x7fff001fedf6 = t573;
    *(uint8_t*)0x7fff001fedf5 = t574;
    *(uint8_t*)0x7fff001fedf4 = t575;
    *(uint8_t*)0x7fff001fedf3 = t576;
    *(uint8_t*)0x7fff001fedf2 = t577;
    *(uint8_t*)0x7fff001fedf1 = t578;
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
    *(uint8_t*)0x7fff001fed9f = t579;
    *(uint8_t*)0x7fff001fed9e = t580;
    *(uint8_t*)0x7fff001fed9d = t581;
    *(uint8_t*)0x7fff001fed9c = t582;
    *(uint8_t*)0x7fff001fed9b = t583;
    *(uint8_t*)0x7fff001fed9a = t584;
    *(uint8_t*)0x7fff001fed99 = t585;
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
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7094;

    // 0x140b4bcc4: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t586;
    *(uint8_t*)0x7fff001fedee = t587;
    *(uint8_t*)0x7fff001feded = t588;
    *(uint8_t*)0x7fff001fedec = t589;
    *(uint8_t*)0x7fff001fedeb = t590;
    *(uint8_t*)0x7fff001fedea = t591;
    *(uint8_t*)0x7fff001fede9 = t592;
    *(uint64_t*)0x7fff001fede8 = v7113;

    // 0x140b4bcec: or ebx, edi
    *(bytes<0>*)<sym> = t593;

    // 0x140b4bcee: cmp rcx, rsi
    *(bytes<0>*)<sym> = v7139;

    // 0x140b4bcf1: adc r10d, edi
    *(bytes<0>*)<sym> = t594;

    // 0x140b4bcf7: cmp rcx, rax
    *(bytes<0>*)<sym> = v7139;

    // 0x140b4bcfa: sbb r10d, ebx
    *(bytes<0>*)<sym> = t595;

    // 0x140b4bd3a: or eax, r15d
    *(bytes<0>*)<sym> = t596;

    // 0x140b4bd3d: lea esi, [r15 + r13]
    *(bytes<0>*)<sym> = t596;

    // 0x140b4bd4c: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t597;
    *(uint8_t*)0x7fff001fedde = t598;
    *(uint8_t*)0x7fff001feddd = t599;
    *(uint8_t*)0x7fff001feddc = t600;
    *(uint8_t*)0x7fff001feddb = t601;
    *(uint8_t*)0x7fff001fedda = t602;
    *(uint8_t*)0x7fff001fedd9 = t603;
    *(uint64_t*)0x7fff001fedd8 = v7327;

    // 0x140b4bd5a: and ecx, edx
    *(bytes<0>*)<sym> = t604;

    // 0x140b4bd6f: lea ebx, [r11 + rdi]
    *(bytes<0>*)<sym> = t605;

    // 0x140b4bd73: or r11d, edi
    *(bytes<0>*)<sym> = t605;

    // 0x140b4bd79: cmp eax, ecx
    *(bytes<0>*)<sym> = t606;

    // 0x140b4bd82: cmp esi, ecx
    *(bytes<0>*)<sym> = t606;

    // 0x140b4bda0: mov qword ptr [rcx + rax], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7442;

    // 0x140b4bda4: add ebx, r14d
    *(bytes<0>*)<sym> = t607;

    // 0x140b4bda9: and ecx, edx
    *(bytes<0>*)<sym> = t608;

    // 0x140b4bdab: sub ebx, r11d
    *(bytes<0>*)<sym> = t609;

    // 0x140b4bdae: sub ebx, r8d
    *(bytes<0>*)<sym> = t610;

    // 0x140b4bdb1: and edx, ebx
    *(bytes<0>*)<sym> = t611;

    // 0x140b4bdc9: or ebx, r15d
    *(bytes<0>*)<sym> = t612;

    // 0x140b4bdce: cmp r12d, ecx
    *(bytes<0>*)<sym> = t613;

    // 0x140b4bdd4: add edi, r14d
    *(bytes<0>*)<sym> = t614;

    // 0x140b4bdda: test edi, 0xffffff
    *(bytes<0>*)<sym> = t615;

    // 0x140b4bde4: and r12d, r14d
    *(bytes<0>*)<sym> = t616;

    // 0x140b4bde7: or r12d, eax
    *(bytes<0>*)<sym> = t617;

    // 0x140b4bdec: cmp edx, ecx
    *(bytes<0>*)<sym> = t618;

    // 0x140b4be07: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t619;
    *(uint8_t*)0x7fff001fee16 = t620;
    *(uint8_t*)0x7fff001fee15 = t621;
    *(uint8_t*)0x7fff001fee14 = t622;
    *(uint8_t*)0x7fff001fee13 = t623;
    *(uint8_t*)0x7fff001fee12 = t624;
    *(uint8_t*)0x7fff001fee11 = t625;
    *(uint64_t*)0x7fff001fee10 = v7617;

    // 0x140b4be12: mov qword ptr [rdi], rdx
    *(uint8_t*)0x7fff001fee47 = t619;
    *(uint8_t*)0x7fff001fee46 = t620;
    *(uint8_t*)0x7fff001fee45 = t621;
    *(uint8_t*)0x7fff001fee44 = t622;
    *(uint8_t*)0x7fff001fee43 = t623;
    *(uint8_t*)0x7fff001fee42 = t624;
    *(uint8_t*)0x7fff001fee41 = t625;
    *(uint64_t*)0x7fff001fee40 = v7617;

    // 0x140b4be19: mov qword ptr [rdi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t626;
    *(uint8_t*)0x7fff001fee4e = t627;
    *(uint8_t*)0x7fff001fee4d = t628;
    *(uint8_t*)0x7fff001fee4c = t629;
    *(uint8_t*)0x7fff001fee4b = t630;
    *(uint8_t*)0x7fff001fee4a = t631;
    *(uint8_t*)0x7fff001fee49 = t632;
    *(uint64_t*)0x7fff001fee48 = v7643;

    // 0x140b4be1d: mov qword ptr [rdi + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t633;
    *(uint8_t*)0x7fff001fee76 = t634;
    *(uint8_t*)0x7fff001fee75 = t635;
    *(uint8_t*)0x7fff001fee74 = t636;
    *(uint8_t*)0x7fff001fee73 = t637;
    *(uint8_t*)0x7fff001fee72 = t638;
    *(uint8_t*)0x7fff001fee71 = t639;
    *(uint64_t*)0x7fff001fee70 = v6917;

    // 0x140b4be25: mov qword ptr [rdi + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7667;

    // 0x140b4be30: mov qword ptr [rdi + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t640;
    *(uint8_t*)0x7fff001feeee = t641;
    *(uint8_t*)0x7fff001feeed = t642;
    *(uint8_t*)0x7fff001feeec = t643;
    *(uint8_t*)0x7fff001feeeb = t644;
    *(uint8_t*)0x7fff001feeea = t645;
    *(uint8_t*)0x7fff001feee9 = t646;
    *(uint64_t*)0x7fff001feee8 = v7680;

    // 0x140b4be3a: add r11d, r8d
    *(bytes<0>*)<sym> = t647;

    // 0x140b4be3d: neg r11d
    *(bytes<0>*)<sym> = t648;

    // 0x140b4be42: test r11d, 0xffffff
    *(bytes<0>*)<sym> = t649;

    // 0x140b4be4c: and ecx, r8d
    *(bytes<0>*)<sym> = t650;

    // 0x140b4be4f: or ecx, eax
    *(bytes<0>*)<sym> = t651;

    // 0x140b4be51: add ecx, ebx
    *(bytes<0>*)<sym> = t652;

    // 0x140b4be53: add r13d, r15d
    *(bytes<0>*)<sym> = t612;

    // 0x140b4be56: add r13d, r12d
    *(bytes<0>*)<sym> = t653;

    // 0x140b4be59: sub r13d, ecx
    *(bytes<0>*)<sym> = t654;

    // 0x140b4be7f: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t655;
    *(uint8_t*)0x7fff001fee2e = t656;
    *(uint8_t*)0x7fff001fee2d = t657;
    *(uint8_t*)0x7fff001fee2c = t658;
    *(uint8_t*)0x7fff001fee2b = t659;
    *(uint8_t*)0x7fff001fee2a = t660;
    *(uint8_t*)0x7fff001fee29 = t661;
    *(uint64_t*)0x7fff001fee28 = v7818;

    // 0x140b4be98: mov qword ptr [rdi + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t662;
    *(uint8_t*)0x7fff001fef2e = t663;
    *(uint8_t*)0x7fff001fef2d = t664;
    *(uint8_t*)0x7fff001fef2c = t665;
    *(uint8_t*)0x7fff001fef2b = t666;
    *(uint8_t*)0x7fff001fef2a = t667;
    *(uint8_t*)0x7fff001fef29 = t668;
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
    *(uint8_t*)0x7fff001fed87 = t669;
    *(uint8_t*)0x7fff001fed86 = t670;
    *(uint8_t*)0x7fff001fed85 = t671;
    *(uint8_t*)0x7fff001fed84 = t672;
    *(uint8_t*)0x7fff001fed83 = t673;
    *(uint8_t*)0x7fff001fed82 = t674;
    *(uint8_t*)0x7fff001fed81 = t675;
    *(uint64_t*)0x7fff001fed80 = v7970;

    // 0x140b4bf9f: mov qword ptr [rcx + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t676;
    *(uint8_t*)0x7fff001fef46 = t677;
    *(uint8_t*)0x7fff001fef45 = t678;
    *(uint8_t*)0x7fff001fef44 = t679;
    *(uint8_t*)0x7fff001fef43 = t680;
    *(uint8_t*)0x7fff001fef42 = t681;
    *(uint8_t*)0x7fff001fef41 = t682;
    *(uint64_t*)0x7fff001fef40 = v8094;

    // 0x140b4bff0: mov qword ptr [rcx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t683;
    *(uint8_t*)0x7fff001fef66 = t684;
    *(uint8_t*)0x7fff001fef65 = t685;
    *(uint8_t*)0x7fff001fef64 = t686;
    *(uint8_t*)0x7fff001fef63 = t687;
    *(uint8_t*)0x7fff001fef62 = t688;
    *(uint8_t*)0x7fff001fef61 = t689;
    *(uint64_t*)0x7fff001fef60 = v8194;

    // 0x140b4bffb: mov qword ptr [r11 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t690;
    *(uint8_t*)0x7fff001fef9e = t691;
    *(uint8_t*)0x7fff001fef9d = t692;
    *(uint8_t*)0x7fff001fef9c = t693;
    *(uint8_t*)0x7fff001fef9b = t694;
    *(uint8_t*)0x7fff001fef9a = t695;
    *(uint8_t*)0x7fff001fef99 = t696;
    *(uint64_t*)0x7fff001fef98 = v8215;

    // 0x140b4c020: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t697;
    *(uint8_t*)0x7fff001fefb6 = t698;
    *(uint8_t*)0x7fff001fefb5 = t699;
    *(uint8_t*)0x7fff001fefb4 = t700;
    *(uint8_t*)0x7fff001fefb3 = t701;
    *(uint8_t*)0x7fff001fefb2 = t702;
    *(uint8_t*)0x7fff001fefb1 = t703;
    *(uint64_t*)0x7fff001fefb0 = v8268;

    // 0x140b4c0a3: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t704;
    *(uint8_t*)0x7fff001fefde = t705;
    *(uint8_t*)0x7fff001fefdd = t706;
    *(uint8_t*)0x7fff001fefdc = t707;
    *(uint8_t*)0x7fff001fefdb = t708;
    *(uint8_t*)0x7fff001fefda = t709;
    *(uint8_t*)0x7fff001fefd9 = t710;
    *(uint64_t*)0x7fff001fefd8 = v8405;

    // 0x1403b9f97: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x9f;
    *(uint64_t*)0x7fff001fee38 = 0x1403b9f9c;

    // 0x1403b9fa4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x9f;
    *(uint64_t*)0x7fff001feff8 = 0x1403b9fa8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t711;
    *(uint8_t*)0x7fff001feff6 = t712;
    *(uint8_t*)0x7fff001feff5 = t713;
    *(uint8_t*)0x7fff001feff4 = t714;
    *(uint8_t*)0x7fff001feff3 = t715;
    *(uint8_t*)0x7fff001feff2 = t716;
    *(uint8_t*)0x7fff001feff1 = t717;
    *(uint64_t*)0x7fff001feff0 = v8652;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v8660;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t718;
    *(uint8_t*)0x7fff001fefe6 = t719;
    *(uint8_t*)0x7fff001fefe5 = t720;
    *(uint8_t*)0x7fff001fefe4 = t721;
    *(uint8_t*)0x7fff001fefe3 = t722;
    *(uint8_t*)0x7fff001fefe2 = t723;
    *(uint8_t*)0x7fff001fefe1 = t724;
    *(uint64_t*)0x7fff001fefe0 = v8692;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t725;
    *(uint8_t*)0x7fff001fefde = t726;
    *(uint8_t*)0x7fff001fefdd = t727;
    *(uint8_t*)0x7fff001fefdc = t728;
    *(uint8_t*)0x7fff001fefdb = t729;
    *(uint8_t*)0x7fff001fefda = t730;
    *(uint8_t*)0x7fff001fefd9 = t731;
    *(uint64_t*)0x7fff001fefd8 = v8690;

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
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;
```
