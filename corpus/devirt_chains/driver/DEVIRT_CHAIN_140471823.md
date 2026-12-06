# Devirtualized pseudocode — chain driver_140471823

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140471823` |
| seed | `0x15ee7c942d43d352` |
| insns_emulated | `3415` |
| expected_insns | `1110` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xcf9b75a184602b64` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1075 |
| raw mem_writes | 5685 |
| stmts after lifting | 2420 |
| constant-only writes before fold | 1149 |
| constant-only writes after fold  | 1149 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 577 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.88 |

## Final register state (meta.final_regs)

```
   rax = 0xcf9b75a184601a1c
   rcx = 0xb07fd5ed887aa081
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xcf9b75a184602b66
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
   t11 = (v3792 ^ v3788)
   t12 = (v3794 * v3788)
   t13 = (v3805 >> 0x3c)
   t14 = (v3814 >> 0x20)
   t15 = (v3816 >> (zext<64>(extract<7:0>(v3807)) & 0x3f))
   t16 = (v3832 ^ v3830)
   t17 = (v3836 * v3830)
   t18 = (v3847 >> 0x3c)
   t19 = (v3856 >> 0x20)
   t20 = (v3858 >> (zext<64>(extract<7:0>(v3849)) & 0x3f))
   t21 = (v3823 ^ v3801)
   t22 = (v3872 * v3788)
   t23 = (v3865 ^ v3843)
   t24 = (v3883 * v3830)
   t25 = (v3896 ^ v3894)
   t26 = (v3898 * v3894)
   t27 = (v3909 >> 0x3c)
   t28 = (v3918 >> 0x20)
   t29 = (v3920 >> (zext<64>(extract<7:0>(v3911)) & 0x3f))
   t30 = (v3927 ^ v3905)
   t31 = (v3934 * v3894)
   t32 = (v3941 ^ v3890)
   t33 = (v3954 ^ v3952)
   t34 = (v3956 * v3952)
   t35 = (v3967 >> 0x3c)
   t36 = (v3976 >> 0x20)
   t37 = (v3978 >> (zext<64>(extract<7:0>(v3969)) & 0x3f))
   t38 = (v3992 ^ v3945)
   t39 = (v3985 ^ v3963)
   t40 = (v4001 * v3952)
   t41 = (v4008 ^ v3890)
   t42 = (v4019 ^ v4012)
   t43 = (v3879 ^ v3890)
   t44 = (v4046 + v4028)
   t45 = (v4021 | v3994)
   t46 = concat(0x0, ((v4068 == 1) ? 0x1 : 0x0))
   t47 = (v4074 ^ v4072)
   t48 = (v4076 * v4072)
   t49 = (v4087 >> 0x3c)
   t50 = (v4096 >> 0x20)
   t51 = (v4098 >> (zext<64>(extract<7:0>(v4089)) & 0x3f))
   t52 = (v4105 ^ v4083)
   t53 = (v4112 * v4072)
   t54 = (v4119 ^ v3890)
   t55 = concat(0x0, ((v4138 == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v4144)
   t57 = (v4167 ^ v4165)
   t58 = (v4169 * v4165)
   t59 = (v4180 >> 0x3c)
   t60 = (v4189 >> 0x20)
   t61 = (v4191 >> (zext<64>(extract<7:0>(v4182)) & 0x3f))
   t62 = (v4218 ^ v4205)
   t63 = (v4220 * v4205)
   t64 = (v4231 >> 0x3c)
   t65 = (v4240 >> 0x20)
   t66 = (v4242 >> (zext<64>(extract<7:0>(v4233)) & 0x3f))
   t67 = (v4198 ^ v4176)
   t68 = (v4256 * v4165)
   t69 = (v4249 ^ v4227)
   t70 = (v4267 * v4205)
   t71 = (v4048 * v4152)
   t72 = (v4291 - v4278)
   t73 = (v4263 ^ v4274)
   t74 = (v4325 ^ v4318)
   t75 = concat(0x0, ((v4339 == 0) ? 0x1 : 0x0))
   t76 = (v4356 ^ v4354)
   t77 = (v4358 * v4354)
   t78 = (v4369 >> 0x3c)
   t79 = (v4378 >> 0x20)
   t80 = (v4380 >> (zext<64>(extract<7:0>(v4371)) & 0x3f))
   t81 = (v4387 ^ v4365)
   t82 = (v4394 * v4354)
   t83 = (v4401 ^ v4274)
   t84 = (v4412 ^ v4405)
   t85 = concat(0x0, ((v4426 == 0) ? 0x1 : 0x0))
   t86 = (v4443 ^ v4441)
   t87 = (v4445 * v4441)
   t88 = (v4456 >> 0x3c)
   t89 = (v4465 >> 0x20)
   t90 = (v4467 >> (zext<64>(extract<7:0>(v4458)) & 0x3f))
   t91 = (v4474 ^ v4452)
   t92 = (v4481 * v4441)
   t93 = (v4488 ^ v4274)
   t94 = (v4499 ^ v4492)
   t95 = concat(0x0, ((v4513 == 0) ? 0x1 : 0x0))
   t96 = (v4421 | v4334)
   t97 = (v4528 | v4508)
   t98 = concat(0x0, ((v4540 == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v4546)
  t100 = (v3053 ^ v4567)
  t101 = (v4569 * v4567)
  t102 = (v4580 >> 0x3c)
  t103 = (v4589 >> 0x20)
  t104 = (v4591 >> (zext<64>(extract<7:0>(v4582)) & 0x3f))
  t105 = (v4598 ^ v4576)
  t106 = (v4605 * v4567)
  t107 = (v4612 ^ v4274)
  t108 = (v4314 + v4278)
  t109 = (v4642 - v4634)
  t110 = (v4652 + v4644)
  t111 = (v4654 * v4554)
  t112 = (v4702 + v4634)
  t113 = (v4944 - v4706)
  t114 = (v5074 - v4706)
  t115 = (v5134 + v5084)
  t116 = (v5329 - v5321)
  t117 = (v5537 - v4706)
  t118 = (v5571 + v5563)
  t119 = (v5339 + v2992)
  t120 = (v5658 * v5650)
  t121 = zext<?>(v5676)
  t122 = zext<?>(v5679)
  t123 = zext<?>(v5687)
  t124 = zext<?>(v5690)
  t125 = zext<?>(v5698)
  t126 = zext<?>(v5707)
  t127 = zext<?>(v5710)
  t128 = zext<?>(v5718)
  t129 = zext<?>(v5727)
  t130 = zext<?>(v5730)
  t131 = zext<?>(v5739)
  t132 = (v5747 >> 0x1e)
  t133 = zext<?>(v5756)
  t134 = zext<?>(v5759)
  t135 = (v5767 >> 0x1d)
  t136 = zext<?>(v5778)
  t137 = concat(0x0, (((~(v5795) & ~(v5799)) == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v5811)
  t139 = zext<?>(v5822)
  t140 = zext<?>(v5831)
  t141 = (v5832 << 0x1e)
  t142 = (v5740 | v5842)
  t143 = zext<?>(v5856)
  t144 = (v5864 >> 0x3c)
  t145 = (v5769 >> 0x3b)
  t146 = concat(extract<63:8>(v5873), (extract<7:0>(v5873) & 0xb))
  t147 = zext<?>(v5887)
  t148 = concat(extract<63:8>(v5857), (((~(v5897) & ~(v5901)) == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v5905)
  t150 = zext<?>(v5914)
  t151 = concat(extract<63:8>(v5915), ((v5928 == 1) ? 0x1 : 0x0))
  t152 = concat(0x0, ((((~(v5795) & ~(v5799)) == 1) ? 0x1 : 0x0) & ((v5928 == 1) ? 0x1 : 0x0)))
  t153 = concat(0x0, (((((~(v5795) & ~(v5799)) == 1) ? 0x1 : 0x0) & ((v5928 == 1) ? 0x1 : 0x0)) | (((~(v5897) & ~(v5901)) == 1) ? 0x1 : 0x0)))
  t154 = concat(0x0, ((((((~(v5795) & ~(v5799)) == 1) ? 0x1 : 0x0) & ((v5928 == 1) ? 0x1 : 0x0)) | (((~(v5897) & ~(v5901)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5873) & 0xb)))
  t155 = concat(extract<63:8>(v5866), (extract<7:0>(v5866) + zext<?>(v5956)))
  t156 = concat(extract<63:8>(v5866), ((extract<7:0>(v5866) + zext<?>(v5956)) - ((((((~(v5795) & ~(v5799)) == 1) ? 0x1 : 0x0) & ((v5928 == 1) ? 0x1 : 0x0)) | (((~(v5897) & ~(v5901)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5873) & 0xb))))
  t157 = concat(extract<63:8>(v5866), (((extract<7:0>(v5866) + zext<?>(v5956)) - ((((((~(v5795) & ~(v5799)) == 1) ? 0x1 : 0x0) & ((v5928 == 1) ? 0x1 : 0x0)) | (((~(v5897) & ~(v5901)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5873) & 0xb))) + 0x5))
  t158 = zext<?>(v5987)
  t159 = (v5988 << 0x3c)
  t160 = (v5849 & v5997)
  t161 = (v5999 - v5664)
  t162 = (v6006 + v5990)
  t163 = (v6022 * v5646)
  t164 = (v5660 + v6028)
  t165 = (v5650 - v6032)
  t166 = (v6024 - v5664)
  t167 = (v6082 - v5664)
  t168 = -(v5664)
  t169 = (v5664 + v6028)
  t170 = (v6048 - v6028)
  t171 = (v6084 - v6028)
  t172 = (v6092 - v6028)
  t173 = (v6102 * v4547)
  t174 = (v6100 + v6126)
  t175 = (v6110 - v6126)
  t176 = (v6040 - v6126)
  t177 = (v6118 - v6126)
  t178 = (v6328 - v6330)
  t179 = (v6351 * v6332)
  t180 = (v6330 + v6353)
  t181 = (v6780 - v6357)
  t182 = (v6804 + v6797)
  t183 = (v6353 + v6822)
  t184 = (v6822 + v6357)
  t185 = (v6875 - v6826)
  t186 = (v6877 * v6857)
  t187 = (v6826 + v6885)
  t188 = (v6834 + v6885)
  t189 = -(v6889)
  t190 = (v6925 | v4515)
  t191 = (v6934 | v6927)
  t192 = (v6997 * v6979)
  t193 = (v7003 + v6999)
  t194 = (v7013 * v2792)
  t195 = (v7030 & v7128)
  t196 = (v7155 >> 0x28)
  t197 = zext<?>(v7166)
  t198 = zext<?>(v7182)
  t199 = zext<?>(v7206)
  t200 = (v7207 << 0x28)
  t201 = (v7229 * v7231)
  t202 = (v7231 - v7222)
  t203 = (v7245 | v6820)
  t204 = (v7247 * v7237)
  t205 = (v7222 + v7254)
  t206 = (v7233 - v7258)
  t207 = (v7266 * v6855)
  t208 = (v7258 + v7274)
  t209 = (v7274 + v7254)
  t210 = (v7237 - v7286)
  t211 = zext<?>(v7304)
  t212 = zext<?>(v7312)
  t213 = zext<?>(v7353)
  t214 = (v7315 >> 0x18)
  t215 = zext<?>(v7393)
  t216 = zext<?>(v7396)
  t217 = concat(0x0, (((~(v7413) & ~(v7417)) == 1) ? 0x1 : 0x0))
  t218 = concat(0x0, (((~(v7430) & ~(v7434)) == 1) ? 0x1 : 0x0))
  t219 = zext<?>(v7455)
  t220 = zext<?>(v7466)
  t221 = zext<?>(v7474)
  t222 = zext<?>(v7483)
  t223 = zext<?>(v7492)
  t224 = (v7484 << 0x18)
  t225 = (v7521 >> 0x30)
  t226 = zext<?>(v7532)
  t227 = concat(0x0, (((~(v7549) & ~(v7553)) == 1) ? 0x1 : 0x0))
  t228 = zext<?>(v7557)
  t229 = concat(0x0, ((v7578 == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v7582)
  t231 = zext<?>(v7590)
  t232 = (0x330d9 + (v7613 + v7615))
  t233 = concat(0x0, (((~(v7607) & ~(v7611)) == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v7695)
  t235 = zext<?>(v7704)
  t236 = concat(0x0, ((v7725 == 1) ? 0x1 : 0x0))
  t237 = zext<?>(v7729)
  t238 = zext<?>(v7737)
  t239 = zext<?>(v7745)
  t240 = zext<?>(v7754)
  t241 = zext<?>(v7763)
  t242 = zext<?>(v7772)
  t243 = (v7781 & v7507)
  t244 = (v7773 << 0x30)
  t245 = (v7783 | v7790)
  t246 = (v7804 - v7797)
  t247 = (v7814 + v7797)
  t248 = (v7797 - v7278)
  t249 = (v7886 * v6979)
  t250 = (v7892 + v7888)
  t251 = (v7946 * v7944)
  t252 = (v7948 + v7936)
  t253 = (v7991 * v7970)
  t254 = (v7997 - v7993)
  t255 = (v8017 * v7989)
  t256 = (v8023 + v8019)
  t257 = (v8039 | v8046)
  t258 = (v8055 | v7989)
  t259 = (v8083 * v8066)
  t260 = (v8115 * v8117)
  t261 = (v8123 * v8117)
  t262 = (v8119 + v7962)
  t263 = (v8130 - v7962)
  t264 = (v8013 + v7993)
  t265 = (v8158 - v8150)
  t266 = (v8160 * v8168)
  t267 = (v8183 * v8142)
  t268 = (v8190 + v8134)
  t269 = (v8230 + v8170)
  t270 = (v8238 + v8150)
  t271 = -(v8248)
  t272 = (v8289 - v8287)
  t273 = (v8299 + v8291)
  t274 = (v8301 * v8046)
  t275 = (v8309 + v8287)
  t276 = (v8321 - v8313)
  t277 = (v8331 + v8323)
  t278 = (v8347 - v8313)
  t279 = (v8365 + v8357)
  t280 = (v8313 + v2992)
  t281 = (v8391 + v8383)
  t282 = (v7613 * v7989)
  t283 = (v8019 - v8033)
  t284 = (v8436 + v8428)
  t285 = (v8438 * v8046)
  t286 = (v8428 - v8446)
  t287 = (v8458 + v8450)
  t288 = (v8480 + v8472)
  t289 = (v8502 + v8494)
  t290 = (v8524 + v8516)
  t291 = (v8424 + v3068)
  t292 = (v8538 + v8033)
  t293 = (v8546 + v8446)
  t294 = (v8594 + v8586)
  t295 = (v8596 + v7617)
  t296 = (v8782 * v8780)
  t297 = (v8788 >> 0x20)
  t298 = (v8797 >> 0x3c)
  t299 = (v8790 >> (zext<64>(extract<7:0>(v8799)) & 0x3f))
  t300 = (v8806 ^ v8784)
  t301 = (v8813 * v8780)
  t302 = (v8820 ^ v8776)
  t303 = (v8844 * v8824)
  t304 = (v8850 ^ v8776)
  t305 = (v8852 ^ v8846)
  t306 = (v8824 * v8778)
  t307 = (v8870 - v8866)
  t308 = extract<63:56>(v2048)
  t309 = extract<55:48>(v2048)
  t310 = extract<47:40>(v2048)
  t311 = extract<39:32>(v2048)
  t312 = extract<31:24>(v2048)
  t313 = extract<23:16>(v2048)
  t314 = extract<15:8>(v2048)
  t315 = extract<63:56>(v2050)
  t316 = extract<55:48>(v2050)
  t317 = extract<47:40>(v2050)
  t318 = extract<39:32>(v2050)
  t319 = extract<31:24>(v2050)
  t320 = extract<23:16>(v2050)
  t321 = extract<15:8>(v2050)
  t322 = extract<63:56>(v2054)
  t323 = extract<55:48>(v2054)
  t324 = extract<47:40>(v2054)
  t325 = extract<39:32>(v2054)
  t326 = extract<31:24>(v2054)
  t327 = extract<23:16>(v2054)
  t328 = extract<15:8>(v2054)
  t329 = extract<63:56>(v2058)
  t330 = extract<55:48>(v2058)
  t331 = extract<47:40>(v2058)
  t332 = extract<39:32>(v2058)
  t333 = extract<31:24>(v2058)
  t334 = extract<23:16>(v2058)
  t335 = extract<15:8>(v2058)
  t336 = extract<63:56>(v2056)
  t337 = extract<55:48>(v2056)
  t338 = extract<47:40>(v2056)
  t339 = extract<39:32>(v2056)
  t340 = extract<31:24>(v2056)
  t341 = extract<23:16>(v2056)
  t342 = extract<15:8>(v2056)
  t343 = extract<63:56>(v2051)
  t344 = extract<55:48>(v2051)
  t345 = extract<47:40>(v2051)
  t346 = extract<39:32>(v2051)
  t347 = extract<31:24>(v2051)
  t348 = extract<23:16>(v2051)
  t349 = extract<15:8>(v2051)
  t350 = extract<63:56>(v2053)
  t351 = extract<55:48>(v2053)
  t352 = extract<47:40>(v2053)
  t353 = extract<39:32>(v2053)
  t354 = extract<31:24>(v2053)
  t355 = extract<23:16>(v2053)
  t356 = extract<15:8>(v2053)
  t357 = extract<63:56>(v2055)
  t358 = extract<55:48>(v2055)
  t359 = extract<47:40>(v2055)
  t360 = extract<39:32>(v2055)
  t361 = extract<31:24>(v2055)
  t362 = extract<23:16>(v2055)
  t363 = extract<15:8>(v2055)
  t364 = extract<63:56>(v2057)
  t365 = extract<55:48>(v2057)
  t366 = extract<47:40>(v2057)
  t367 = extract<39:32>(v2057)
  t368 = extract<31:24>(v2057)
  t369 = extract<23:16>(v2057)
  t370 = extract<15:8>(v2057)
  t371 = extract<63:56>(v2403)
  t372 = extract<55:48>(v2403)
  t373 = extract<47:40>(v2403)
  t374 = extract<39:32>(v2403)
  t375 = extract<31:24>(v2403)
  t376 = extract<23:16>(v2403)
  t377 = extract<15:8>(v2403)
  t378 = extract<63:56>(v2059)
  t379 = extract<55:48>(v2059)
  t380 = extract<47:40>(v2059)
  t381 = extract<39:32>(v2059)
  t382 = extract<31:24>(v2059)
  t383 = extract<23:16>(v2059)
  t384 = extract<15:8>(v2059)
  t385 = extract<63:56>(v2049)
  t386 = extract<55:48>(v2049)
  t387 = extract<47:40>(v2049)
  t388 = extract<39:32>(v2049)
  t389 = extract<31:24>(v2049)
  t390 = extract<23:16>(v2049)
  t391 = extract<15:8>(v2049)
  t392 = extract<63:56>(v2794)
  t393 = extract<55:48>(v2794)
  t394 = extract<47:40>(v2794)
  t395 = extract<39:32>(v2794)
  t396 = extract<31:24>(v2794)
  t397 = extract<23:16>(v2794)
  t398 = extract<15:8>(v2794)
  t399 = extract<63:56>(v3013)
  t400 = extract<55:48>(v3013)
  t401 = extract<47:40>(v3013)
  t402 = extract<39:32>(v3013)
  t403 = extract<31:24>(v3013)
  t404 = extract<23:16>(v3013)
  t405 = extract<15:8>(v3013)
  t406 = extract<63:56>(v3038)
  t407 = extract<55:48>(v3038)
  t408 = extract<47:40>(v3038)
  t409 = extract<39:32>(v3038)
  t410 = extract<31:24>(v3038)
  t411 = extract<23:16>(v3038)
  t412 = extract<15:8>(v3038)
  t413 = extract<63:56>(v3055)
  t414 = extract<55:48>(v3055)
  t415 = extract<47:40>(v3055)
  t416 = extract<39:32>(v3055)
  t417 = extract<31:24>(v3055)
  t418 = extract<23:16>(v3055)
  t419 = extract<15:8>(v3055)
  t420 = extract<63:56>(v3070)
  t421 = extract<55:48>(v3070)
  t422 = extract<47:40>(v3070)
  t423 = extract<39:32>(v3070)
  t424 = extract<31:24>(v3070)
  t425 = extract<23:16>(v3070)
  t426 = extract<15:8>(v3070)
  t427 = extract<63:56>(v3096)
  t428 = extract<55:48>(v3096)
  t429 = extract<47:40>(v3096)
  t430 = extract<39:32>(v3096)
  t431 = extract<31:24>(v3096)
  t432 = extract<23:16>(v3096)
  t433 = extract<15:8>(v3096)
  t434 = extract<63:56>(v3109)
  t435 = extract<55:48>(v3109)
  t436 = extract<47:40>(v3109)
  t437 = extract<39:32>(v3109)
  t438 = extract<31:24>(v3109)
  t439 = extract<23:16>(v3109)
  t440 = extract<15:8>(v3109)
  t441 = extract<63:56>(v3122)
  t442 = extract<55:48>(v3122)
  t443 = extract<47:40>(v3122)
  t444 = extract<39:32>(v3122)
  t445 = extract<31:24>(v3122)
  t446 = extract<23:16>(v3122)
  t447 = extract<15:8>(v3122)
  t448 = extract<63:56>(v3135)
  t449 = extract<55:48>(v3135)
  t450 = extract<47:40>(v3135)
  t451 = extract<39:32>(v3135)
  t452 = extract<31:24>(v3135)
  t453 = extract<23:16>(v3135)
  t454 = extract<15:8>(v3135)
  t455 = extract<63:56>(v3148)
  t456 = extract<55:48>(v3148)
  t457 = extract<47:40>(v3148)
  t458 = extract<39:32>(v3148)
  t459 = extract<31:24>(v3148)
  t460 = extract<23:16>(v3148)
  t461 = extract<15:8>(v3148)
  t462 = extract<63:56>(v4028)
  t463 = extract<55:48>(v4028)
  t464 = extract<47:40>(v4028)
  t465 = extract<39:32>(v4028)
  t466 = extract<31:24>(v4028)
  t467 = extract<23:16>(v4028)
  t468 = extract<15:8>(v4028)
  t469 = (v4123 - v4130)
  t470 = (extract<31:0>(v4142) & extract<31:0>(v4070))
  t471 = extract<63:56>(v4145)
  t472 = extract<55:48>(v4145)
  t473 = extract<47:40>(v4145)
  t474 = extract<39:32>(v4145)
  t475 = extract<31:24>(v4144)
  t476 = extract<23:16>(v4144)
  t477 = extract<15:8>(v4144)
  t478 = (extract<31:0>(v4544) & 0x1)
  t479 = extract<63:56>(v4547)
  t480 = extract<55:48>(v4547)
  t481 = extract<47:40>(v4547)
  t482 = extract<39:32>(v4547)
  t483 = extract<31:24>(v4546)
  t484 = extract<23:16>(v4546)
  t485 = extract<15:8>(v4546)
  t486 = extract<63:56>(v4616)
  t487 = extract<55:48>(v4616)
  t488 = extract<47:40>(v4616)
  t489 = extract<39:32>(v4616)
  t490 = extract<31:24>(v4616)
  t491 = extract<23:16>(v4616)
  t492 = extract<15:8>(v4616)
  t493 = extract<63:56>(v5627)
  t494 = extract<55:48>(v5627)
  t495 = extract<47:40>(v5627)
  t496 = extract<39:32>(v5627)
  t497 = extract<31:24>(v5627)
  t498 = extract<23:16>(v5627)
  t499 = extract<15:8>(v5627)
  t500 = extract<31:0>(v5674)
  t501 = (v5676 & 0x3fffffff)
  t502 = (v5687 & 0x9711351)
  t503 = (v5690 + v5690)
  t504 = extract<31:0>((0x29711351 + v5674))
  t505 = (v5707 & 0x3fffffff)
  t506 = -(v5698)
  t507 = extract<31:0>((v5674 + v5719))
  t508 = (v5727 + 0x29711351)
  t509 = (v5730 & 0x3fffffff)
  t510 = extract<31:0>(v5749)
  t511 = (v5756 & 0x3fffffff)
  t512 = (extract<31:0>(v5771) & 0x3374a12f)
  t513 = (v5739 - v5710)
  t514 = (v5710 - v5679)
  t515 = ((extract<31:0>(v5749) + 0x39ba5097) + zext<?>(v5805))
  t516 = (v5811 - v5778)
  t517 = (v5822 - extract<31:0>(v5801))
  t518 = (v5831 & 0x3fffffff)
  t519 = (v5811 & 0x3fffffff)
  t520 = (v5856 - v5887)
  t521 = (v5778 + extract<31:0>(v5801))
  t522 = -(v5905)
  t523 = (v5914 & 0x3fffffff)
  t524 = (v5887 - v5759)
  t525 = (((extract<7:0>(v5866) + zext<?>(v5956)) - ((((((~(v5795) & ~(v5799)) == 1) ? 0x1 : 0x0) & ((v5928 == 1) ? 0x1 : 0x0)) | (((~(v5897) & ~(v5901)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v5873) & 0xb))) + 0x5)
  t526 = zext<?>(v5986)
  t527 = extract<63:56>(v6234)
  t528 = extract<55:48>(v6234)
  t529 = extract<47:40>(v6234)
  t530 = extract<39:32>(v6234)
  t531 = extract<31:24>(v6234)
  t532 = extract<23:16>(v6234)
  t533 = extract<15:8>(v6234)
  t534 = extract<63:56>(v6332)
  t535 = extract<55:48>(v6332)
  t536 = extract<47:40>(v6332)
  t537 = extract<39:32>(v6332)
  t538 = extract<31:24>(v6332)
  t539 = extract<23:16>(v6332)
  t540 = extract<15:8>(v6332)
  t541 = extract<63:56>(v6857)
  t542 = extract<55:48>(v6857)
  t543 = extract<47:40>(v6857)
  t544 = extract<39:32>(v6857)
  t545 = extract<63:56>(v6979)
  t546 = extract<55:48>(v6979)
  t547 = extract<47:40>(v6979)
  t548 = extract<39:32>(v6979)
  t549 = extract<31:24>(v6979)
  t550 = extract<23:16>(v6979)
  t551 = extract<15:8>(v6979)
  t552 = extract<63:56>(v7094)
  t553 = extract<55:48>(v7094)
  t554 = extract<47:40>(v7094)
  t555 = extract<39:32>(v7094)
  t556 = extract<31:24>(v7094)
  t557 = extract<23:16>(v7094)
  t558 = extract<15:8>(v7094)
  t559 = extract<63:56>(v7113)
  t560 = extract<55:48>(v7113)
  t561 = extract<47:40>(v7113)
  t562 = extract<39:32>(v7113)
  t563 = extract<31:24>(v7113)
  t564 = extract<23:16>(v7113)
  t565 = extract<15:8>(v7113)
  t566 = extract<31:0>(v7157)
  t567 = (extract<31:0>(v7157) + zext<?>(v7176))
  t568 = (v7182 - (v7166 + zext<?>(v7200)))
  t569 = extract<31:0>(v7019)
  t570 = (v7312 & 0xffffff)
  t571 = extract<31:0>(v7368)
  t572 = -(v7353)
  t573 = (v7393 + extract<31:0>(v7419))
  t574 = (v7455 & 0xffffff)
  t575 = (v7455 - v7396)
  t576 = (v7474 - extract<31:0>(v7436))
  t577 = (0xffffff & v7483)
  t578 = extract<31:0>(v7523)
  t579 = -(v7466)
  t580 = (extract<31:0>(v7368) + extract<31:0>(v7419))
  t581 = (v7557 & 0xffffff)
  t582 = (extract<31:0>(v7580) & extract<31:0>(v7419))
  t583 = (v7582 | extract<31:0>(v7555))
  t584 = (v7492 - v7466)
  t585 = extract<63:56>(v7617)
  t586 = extract<55:48>(v7617)
  t587 = extract<47:40>(v7617)
  t588 = extract<39:32>(v7617)
  t589 = extract<31:24>(v7617)
  t590 = extract<23:16>(v7617)
  t591 = extract<15:8>(v7617)
  t592 = extract<63:56>(v7643)
  t593 = extract<55:48>(v7643)
  t594 = extract<47:40>(v7643)
  t595 = extract<39:32>(v7643)
  t596 = extract<31:24>(v7643)
  t597 = extract<23:16>(v7643)
  t598 = extract<15:8>(v7643)
  t599 = extract<63:56>(v6917)
  t600 = extract<55:48>(v6917)
  t601 = extract<47:40>(v6917)
  t602 = extract<39:32>(v6917)
  t603 = extract<31:24>(v6917)
  t604 = extract<23:16>(v6917)
  t605 = extract<15:8>(v6917)
  t606 = extract<63:56>(v7667)
  t607 = extract<55:48>(v7667)
  t608 = extract<47:40>(v7667)
  t609 = extract<39:32>(v7667)
  t610 = extract<31:24>(v7667)
  t611 = extract<23:16>(v7667)
  t612 = extract<15:8>(v7667)
  t613 = extract<63:56>(v7680)
  t614 = extract<55:48>(v7680)
  t615 = extract<47:40>(v7680)
  t616 = extract<39:32>(v7680)
  t617 = extract<31:24>(v7680)
  t618 = extract<23:16>(v7680)
  t619 = extract<15:8>(v7680)
  t620 = (v7396 + extract<31:0>(v7436))
  t621 = -(v7695)
  t622 = (v7704 & 0xffffff)
  t623 = (extract<31:0>(v7727) & extract<31:0>(v7436))
  t624 = (v7729 | extract<31:0>(v7693))
  t625 = (v7737 + v7532)
  t626 = (v7754 + v7590)
  t627 = (v7763 - v7745)
  t628 = extract<63:56>(v7818)
  t629 = extract<55:48>(v7818)
  t630 = extract<47:40>(v7818)
  t631 = extract<39:32>(v7818)
  t632 = extract<31:24>(v7818)
  t633 = extract<23:16>(v7818)
  t634 = extract<15:8>(v7818)
  t635 = extract<63:56>(v7867)
  t636 = extract<55:48>(v7867)
  t637 = extract<47:40>(v7867)
  t638 = extract<39:32>(v7867)
  t639 = extract<31:24>(v7867)
  t640 = extract<23:16>(v7867)
  t641 = extract<15:8>(v7867)
  t642 = extract<63:56>(v7970)
  t643 = extract<55:48>(v7970)
  t644 = extract<47:40>(v7970)
  t645 = extract<39:32>(v7970)
  t646 = extract<31:24>(v7970)
  t647 = extract<23:16>(v7970)
  t648 = extract<15:8>(v7970)
  t649 = extract<63:56>(v8094)
  t650 = extract<55:48>(v8094)
  t651 = extract<47:40>(v8094)
  t652 = extract<39:32>(v8094)
  t653 = extract<31:24>(v8094)
  t654 = extract<23:16>(v8094)
  t655 = extract<15:8>(v8094)
  t656 = extract<63:56>(v8194)
  t657 = extract<55:48>(v8194)
  t658 = extract<47:40>(v8194)
  t659 = extract<39:32>(v8194)
  t660 = extract<31:24>(v8194)
  t661 = extract<23:16>(v8194)
  t662 = extract<15:8>(v8194)
  t663 = extract<63:56>(v8215)
  t664 = extract<55:48>(v8215)
  t665 = extract<47:40>(v8215)
  t666 = extract<39:32>(v8215)
  t667 = extract<31:24>(v8215)
  t668 = extract<23:16>(v8215)
  t669 = extract<15:8>(v8215)
  t670 = extract<63:56>(v8268)
  t671 = extract<55:48>(v8268)
  t672 = extract<47:40>(v8268)
  t673 = extract<39:32>(v8268)
  t674 = extract<31:24>(v8268)
  t675 = extract<23:16>(v8268)
  t676 = extract<15:8>(v8268)
  t677 = extract<63:56>(v8405)
  t678 = extract<55:48>(v8405)
  t679 = extract<47:40>(v8405)
  t680 = extract<39:32>(v8405)
  t681 = extract<31:24>(v8405)
  t682 = extract<23:16>(v8405)
  t683 = extract<15:8>(v8405)
  t684 = extract<63:56>(v8652)
  t685 = extract<55:48>(v8652)
  t686 = extract<47:40>(v8652)
  t687 = extract<39:32>(v8652)
  t688 = extract<31:24>(v8652)
  t689 = extract<23:16>(v8652)
  t690 = extract<15:8>(v8652)
  t691 = extract<63:56>(v8660)
  t692 = extract<55:48>(v8660)
  t693 = extract<47:40>(v8660)
  t694 = extract<39:32>(v8660)
  t695 = extract<31:24>(v8660)
  t696 = extract<23:16>(v8660)
  t697 = extract<15:8>(v8660)
  t698 = extract<63:56>(v8692)
  t699 = extract<55:48>(v8692)
  t700 = extract<47:40>(v8692)
  t701 = extract<39:32>(v8692)
  t702 = extract<31:24>(v8692)
  t703 = extract<23:16>(v8692)
  t704 = extract<15:8>(v8692)
  t705 = extract<63:56>(v8690)
  t706 = extract<55:48>(v8690)
  t707 = extract<47:40>(v8690)
  t708 = extract<39:32>(v8690)
  t709 = extract<31:24>(v8690)
  t710 = extract<23:16>(v8690)
  t711 = extract<15:8>(v8690)
  t712 = extract<63:56>(v8646)
  t713 = extract<55:48>(v8646)
  t714 = extract<47:40>(v8646)
  t715 = extract<39:32>(v8646)
  t716 = extract<31:24>(v8646)
  t717 = extract<23:16>(v8646)
  t718 = extract<15:8>(v8646)
  t719 = extract<7:0>(v8872)
  t720 = (0x2 * extract<7:0>(v8872))
  t721 = (0x3 * extract<7:0>(v8872))
  t722 = (0x4 * extract<7:0>(v8872))
  t723 = (0x5 * extract<7:0>(v8872))
  t724 = (0x6 * extract<7:0>(v8872))
  t725 = (0x7 * extract<7:0>(v8872))
  t726 = (0x8 * extract<7:0>(v8872))
  t727 = (0x9 * extract<7:0>(v8872))
  t728 = (0xa * extract<7:0>(v8872))
  t729 = (0xb * extract<7:0>(v8872))
  t730 = (0xc * extract<7:0>(v8872))
  t731 = (0xd * extract<7:0>(v8872))
  t732 = (0xe * extract<7:0>(v8872))
  t733 = (0xf * extract<7:0>(v8872))
  t734 = (0x10 * extract<7:0>(v8872))
  t735 = (0x11 * extract<7:0>(v8872))
  t736 = (0x12 * extract<7:0>(v8872))
  t737 = (0x13 * extract<7:0>(v8872))
  t738 = (0x14 * extract<7:0>(v8872))
  t739 = (0x15 * extract<7:0>(v8872))
  t740 = (0x16 * extract<7:0>(v8872))
  t741 = (0x17 * extract<7:0>(v8872))
  t742 = (0x18 * extract<7:0>(v8872))
  t743 = (0x19 * extract<7:0>(v8872))
  t744 = (0x1a * extract<7:0>(v8872))
  t745 = (0x1b * extract<7:0>(v8872))
  t746 = (0x1c * extract<7:0>(v8872))
  t747 = (0x1d * extract<7:0>(v8872))
  t748 = (0x1e * extract<7:0>(v8872))
  t749 = (0x1f * extract<7:0>(v8872))
  t750 = (0x20 * extract<7:0>(v8872))
  t751 = (0x21 * extract<7:0>(v8872))
  t752 = (0x22 * extract<7:0>(v8872))
  t753 = (0x23 * extract<7:0>(v8872))
  t754 = (0x24 * extract<7:0>(v8872))
  t755 = (0x25 * extract<7:0>(v8872))
  t756 = (0x26 * extract<7:0>(v8872))
  t757 = (0x27 * extract<7:0>(v8872))
  t758 = (0x28 * extract<7:0>(v8872))
  t759 = (0x29 * extract<7:0>(v8872))
  t760 = (0x2a * extract<7:0>(v8872))
  t761 = (0x2b * extract<7:0>(v8872))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14116c5cf: mov rax, qword ptr [r12]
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

    // 0x140b4b1a6: sub r10, r8
    r10 = v3390;

    // 0x140b4b1c0: add rcx, r8
    rcx = v3416;

    // 0x140b4b1c7: add rcx, r11
    rcx = v3435;

    // 0x140b4b209: imul r14, rdi
    r14 = v3498;

    // 0x140b4b241: sub rcx, r8
    rcx = v3558;

    // 0x140b4b254: add r14, r8
    r14 = v3584;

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

    // 0x140b4b2cb: sub r8, r11
    r8 = v3717;

    // 0x140b4b2db: add r11, rcx
    r11 = v3686;

    // 0x140b4b2ef: add rcx, r10
    rcx = v3757;

    // 0x140b4b303: mov r10, qword ptr [rbp - 8]
    r10 = v3135;

    // 0x140b4b307: mov r11, r10
    r11 = v3790;

    // 0x140b4b30a: xor r11, r8
    r11 = t11;

    // 0x140b4b30d: imul r11, r8
    r11 = t12;

    // 0x140b4b311: mov rcx, r11
    rcx = v3801;

    // 0x140b4b314: shr rcx, 0x3c
    rcx = t13;

    // 0x140b4b318: mov r15, r11
    r15 = v3801;

    // 0x140b4b31b: shr r15, 0x20
    r15 = t14;

    // 0x140b4b31f: shr r15, cl
    r15 = t15;

    // 0x140b4b32c: mov r14, r10
    r14 = v3790;

    // 0x140b4b32f: mov r13, r10
    r13 = v3790;

    // 0x140b4b332: xor r14, rbx
    r14 = t16;

    // 0x140b4b335: imul r14, rbx
    r14 = t17;

    // 0x140b4b339: mov rcx, r14
    rcx = v3843;

    // 0x140b4b33c: shr rcx, 0x3c
    rcx = t18;

    // 0x140b4b340: mov r10, r14
    r10 = v3843;

    // 0x140b4b343: shr r10, 0x20
    r10 = t19;

    // 0x140b4b347: shr r10, cl
    r10 = t20;

    // 0x140b4b34a: xor r15, r11
    r15 = t21;

    // 0x140b4b34d: imul r15, r8
    r15 = t22;

    // 0x140b4b351: xor r10, r14
    r10 = t23;

    // 0x140b4b354: imul r10, rbx
    r10 = t24;

    // 0x140b4b362: mov rbx, r13
    rbx = v3834;

    // 0x140b4b365: xor rbx, r11
    rbx = t25;

    // 0x140b4b368: imul rbx, r11
    rbx = t26;

    // 0x140b4b36c: mov rcx, rbx
    rcx = v3905;

    // 0x140b4b36f: shr rcx, 0x3c
    rcx = t27;

    // 0x140b4b373: mov r8, rbx
    r8 = v3905;

    // 0x140b4b376: shr r8, 0x20
    r8 = t28;

    // 0x140b4b37a: shr r8, cl
    r8 = t29;

    // 0x140b4b37d: xor r8, rbx
    r8 = t30;

    // 0x140b4b380: imul r8, r11
    r8 = t31;

    // 0x140b4b384: xor r8, r10
    r8 = t32;

    // 0x140b4b391: mov rbx, r13
    rbx = v3834;

    // 0x140b4b394: xor rbx, r11
    rbx = t33;

    // 0x140b4b397: imul rbx, r11
    rbx = t34;

    // 0x140b4b39b: mov rcx, rbx
    rcx = v3963;

    // 0x140b4b39e: shr rcx, 0x3c
    rcx = t35;

    // 0x140b4b3a2: mov r14, rbx
    r14 = v3963;

    // 0x140b4b3a5: shr r14, 0x20
    r14 = t36;

    // 0x140b4b3a9: shr r14, cl
    r14 = t37;

    // 0x140b4b3b6: xor rcx, r8
    rcx = t38;

    // 0x140b4b3b9: xor r14, rbx
    r14 = t39;

    // 0x140b4b3bc: imul r14, r11
    r14 = t40;

    // 0x140b4b3c0: xor r14, r10
    r14 = t41;

    // 0x140b4b3cd: xor r11, r14
    r11 = t42;

    // 0x140b4b3d0: xor r15, r10
    r15 = t43;

    // 0x140b4b3e4: add r8, r15
    r8 = t44;

    // 0x140b4b3e9: or r11, rcx
    r11 = t45;

    // 0x140b4b3ec: sete bl
    rbx = t46;

    // 0x140b4b3f9: mov r14, r13
    r14 = v3834;

    // 0x140b4b3fc: xor r14, r11
    r14 = t47;

    // 0x140b4b3ff: imul r14, r11
    r14 = t48;

    // 0x140b4b403: mov rcx, r14
    rcx = v4083;

    // 0x140b4b406: shr rcx, 0x3c
    rcx = t49;

    // 0x140b4b40a: mov r15, r14
    r15 = v4083;

    // 0x140b4b40d: shr r15, 0x20
    r15 = t50;

    // 0x140b4b411: shr r15, cl
    r15 = t51;

    // 0x140b4b414: xor r15, r14
    r15 = t52;

    // 0x140b4b417: imul r15, r11
    r15 = t53;

    // 0x140b4b41b: xor r15, r10
    r15 = t54;

    // 0x140b4b430: sete cl
    rcx = t55;

    // 0x140b4b433: and ecx, ebx
    rcx = t56;

    // 0x140b4b435: mov r13, rcx
    r13 = v4145;

    // 0x140b4b446: mov r11, r9
    r11 = v3053;

    // 0x140b4b449: xor r11, r10
    r11 = t57;

    // 0x140b4b44c: imul r11, r10
    r11 = t58;

    // 0x140b4b450: mov rcx, r11
    rcx = v4176;

    // 0x140b4b453: shr rcx, 0x3c
    rcx = t59;

    // 0x140b4b457: mov rbx, r11
    rbx = v4176;

    // 0x140b4b45a: shr rbx, 0x20
    rbx = t60;

    // 0x140b4b45e: shr rbx, cl
    rbx = t61;

    // 0x140b4b472: mov r12, r9
    r12 = v3053;

    // 0x140b4b475: xor r12, r14
    r12 = t62;

    // 0x140b4b478: imul r12, r14
    r12 = t63;

    // 0x140b4b47c: mov rcx, r12
    rcx = v4227;

    // 0x140b4b47f: shr rcx, 0x3c
    rcx = t64;

    // 0x140b4b483: mov r15, r12
    r15 = v4227;

    // 0x140b4b486: shr r15, 0x20
    r15 = t65;

    // 0x140b4b48a: shr r15, cl
    r15 = t66;

    // 0x140b4b48d: xor rbx, r11
    rbx = t67;

    // 0x140b4b490: imul rbx, r10
    rbx = t68;

    // 0x140b4b494: xor r15, r12
    r15 = t69;

    // 0x140b4b497: imul r15, r14
    r15 = t70;

    // 0x140b4b49b: imul r8, r13
    r8 = t71;

    // 0x140b4b4ad: sub r10, r8
    r10 = t72;

    // 0x140b4b4ba: imul r10, rcx
    r10 = v4293;

    // 0x140b4b4be: xor rbx, r15
    rbx = t73;

    // 0x140b4b4cd: xor r11, rbx
    r11 = t74;

    // 0x140b4b4d0: setne cl
    rcx = t75;

    // 0x140b4b4e4: mov r14, r9
    r14 = v3053;

    // 0x140b4b4e7: xor r14, rbx
    r14 = t76;

    // 0x140b4b4ea: imul r14, rbx
    r14 = t77;

    // 0x140b4b4ee: mov rcx, r14
    rcx = v4365;

    // 0x140b4b4f1: shr rcx, 0x3c
    rcx = t78;

    // 0x140b4b4f5: mov r12, r14
    r12 = v4365;

    // 0x140b4b4f8: shr r12, 0x20
    r12 = t79;

    // 0x140b4b4fc: shr r12, cl
    r12 = t80;

    // 0x140b4b4ff: xor r12, r14
    r12 = t81;

    // 0x140b4b502: imul r12, rbx
    r12 = t82;

    // 0x140b4b506: xor r12, r15
    r12 = t83;

    // 0x140b4b515: xor rbx, r12
    rbx = t84;

    // 0x140b4b518: setne cl
    rcx = t85;

    // 0x140b4b52c: mov r12, r9
    r12 = v3053;

    // 0x140b4b52f: xor r12, r14
    r12 = t86;

    // 0x140b4b532: imul r12, r14
    r12 = t87;

    // 0x140b4b536: mov rcx, r12
    rcx = v4452;

    // 0x140b4b539: shr rcx, 0x3c
    rcx = t88;

    // 0x140b4b53d: mov r13, r12
    r13 = v4452;

    // 0x140b4b540: shr r13, 0x20
    r13 = t89;

    // 0x140b4b544: shr r13, cl
    r13 = t90;

    // 0x140b4b547: xor r13, r12
    r13 = t91;

    // 0x140b4b54a: imul r13, r14
    r13 = t92;

    // 0x140b4b54e: xor r13, r15
    r13 = t93;

    // 0x140b4b55e: xor rcx, r13
    rcx = t94;

    // 0x140b4b561: setne r14b
    r14 = t95;

    // 0x140b4b56c: or rbx, r11
    rbx = t96;

    // 0x140b4b56f: or rbx, rcx
    rbx = t97;

    // 0x140b4b577: sete cl
    rcx = t98;

    // 0x140b4b57a: and ecx, edi
    rcx = t99;

    // 0x140b4b57c: mov rbx, rcx
    rbx = v4547;

    // 0x140b4b58d: xor r9, rdi
    r9 = t100;

    // 0x140b4b590: imul r9, rdi
    r9 = t101;

    // 0x140b4b594: mov rcx, r9
    rcx = v4576;

    // 0x140b4b597: shr rcx, 0x3c
    rcx = t102;

    // 0x140b4b59b: mov r11, r9
    r11 = v4576;

    // 0x140b4b59e: shr r11, 0x20
    r11 = t103;

    // 0x140b4b5a2: shr r11, cl
    r11 = t104;

    // 0x140b4b5a5: xor r11, r9
    r11 = t105;

    // 0x140b4b5a8: imul r11, rdi
    r11 = t106;

    // 0x140b4b5ac: xor r11, r15
    r11 = t107;

    // 0x140b4b5b6: add r10, r8
    r10 = t108;

    // 0x140b4b5b9: mov rcx, r11
    rcx = v4616;

    // 0x140b4b5bc: sub rcx, r10
    rcx = t109;

    // 0x140b4b5c9: add r8, rcx
    r8 = t110;

    // 0x140b4b5d6: mov r11, rsi
    r11 = v3051;

    // 0x140b4b5e0: mov rcx, r11
    rcx = v4673;

    // 0x140b4b5e7: mov rdi, r11
    rdi = v4673;

    // 0x140b4b5f1: imul r8, rbx
    r8 = t111;

    // 0x140b4b5f5: add r8, r10
    r8 = t112;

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
    r10 = t113;

    // 0x140b4b6f1: mov rcx, rsi
    rcx = v4996;

    // 0x140b4b6f8: mov rbx, rsi
    rbx = v4996;

    // 0x140b4b705: mov rax, r11
    rax = v5025;

    // 0x140b4b71d: mov rdi, rbx
    rdi = v5056;

    // 0x140b4b720: sub rdi, r8
    rdi = t114;

    // 0x140b4b723: sub rdi, r10
    rdi = v5076;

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
    rdx = t115;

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

    // 0x140b4b7f9: add r11, r8
    r11 = v4706;

    // 0x140b4b806: sub rdi, r11
    rdi = t116;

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
    rax = t117;

    // 0x140b4b8af: sub rax, r10
    rax = v5539;

    // 0x140b4b8b2: sub rax, rdx
    rax = v5547;

    // 0x140b4b8b5: sub rax, rdi
    rax = v5555;

    // 0x140b4b8c2: add rdx, rax
    rdx = t118;

    // 0x140b4b8c5: add r12, qword ptr [rbp - 0xd8]
    r12 = t119;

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
    r15 = t120;

    // 0x140b4b8ff: add rbx, r15
    rbx = v5660;

    // 0x140b4b908: mov r8, qword ptr [rbp - 0x28]
    r8 = v3055;

    // 0x140b4b90c: mov r10d, r8d
    r10 = t121;

    // 0x140b4b90f: and r10d, r12d
    r10 = t122;

    // 0x140b4b912: mov eax, r8d
    rax = t123;

    // 0x140b4b915: and eax, 0x9711351
    rax = t124;

    // 0x140b4b91a: add eax, eax
    rax = t125;

    // 0x140b4b91c: lea r11d, [r8 + 0x29711351]
    r11 = t126;

    // 0x140b4b923: and r11d, r12d
    r11 = t127;

    // 0x140b4b926: neg eax
    rax = t128;

    // 0x140b4b928: lea edx, [r8 + rax]
    rdx = t129;

    // 0x140b4b92c: add edx, 0x29711351
    rdx = t130;

    // 0x140b4b932: and edx, r12d
    rdx = t131;

    // 0x140b4b935: mov rdi, r8
    rdi = v5674;

    // 0x140b4b938: shr rdi, 0x1e
    rdi = t132;

    // 0x140b4b93c: mov ecx, edi
    rcx = t133;

    // 0x140b4b93e: and ecx, r12d
    rcx = t134;

    // 0x140b4b941: mov r9, r8
    r9 = v5674;

    // 0x140b4b944: mov rax, r8
    rax = v5674;

    // 0x140b4b947: shr r9, 0x1d
    r9 = t135;

    // 0x140b4b94b: and r9d, 0x3374a12f
    r9 = t136;

    // 0x140b4b958: seta r8b
    r8 = t137;

    // 0x140b4b95f: adc edi, 0x39ba5097
    rdi = t138;

    // 0x140b4b965: mov r10d, edi
    r10 = t138;

    // 0x140b4b968: sub r10d, r9d
    r10 = t139;

    // 0x140b4b96b: sub r10d, r8d
    r10 = t140;

    // 0x140b4b96e: mov r11d, r10d
    r11 = t140;

    // 0x140b4b971: shl r10, 0x1e
    r10 = t141;

    // 0x140b4b975: or rdx, r10
    rdx = t142;

    // 0x140b4b978: and r11d, r12d
    r11 = t143;

    // 0x140b4b97b: mov r10, rax
    r10 = v5769;

    // 0x140b4b97e: shr r10, 0x3c
    r10 = t144;

    // 0x140b4b982: shr rax, 0x3b
    rax = t145;

    // 0x140b4b986: and al, 0xb
    rax = t146;

    // 0x140b4b988: and edi, r12d
    rdi = t147;

    // 0x140b4b98e: seta r11b
    r11 = t148;

    // 0x140b4b992: add r9d, r8d
    r9 = t149;

    // 0x140b4b995: neg r9d
    r9 = t150;

    // 0x140b4b99f: sete r9b
    r9 = t151;

    // 0x140b4b9a3: and r8b, r9b
    r8 = t152;

    // 0x140b4b9a6: or r8b, r11b
    r8 = t153;

    // 0x140b4b9a9: add r8b, al
    r8 = t154;

    // 0x140b4b9ae: adc r10b, 0
    r10 = t155;

    // 0x140b4b9b2: sub r10b, r8b
    r10 = t156;

    // 0x140b4b9b5: add r10b, 5
    r10 = t157;

    // 0x140b4b9b9: movzx edi, r10b
    rdi = t158;

    // 0x140b4b9bd: shl rdi, 0x3c
    rdi = t159;

    // 0x140b4b9cb: and rdx, rax
    rdx = t160;

    // 0x140b4b9ce: sub rdx, rbx
    rdx = t161;

    // 0x140b4b9d1: add rdx, rdi
    rdx = t162;

    // 0x140b4b9de: imul rdi, r13
    rdi = t163;

    // 0x140b4b9e2: imul rdx, qword ptr [rbp - 0x90]
    rdx = v6014;

    // 0x140b4b9ea: add r15, rdx
    r15 = t164;

    // 0x140b4b9ed: sub rsi, r15
    rsi = t165;

    // 0x140b4b9f0: sub rdi, rbx
    rdi = t166;

    // 0x140b4b9f3: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4935;

    // 0x140b4ba00: mov r9, qword ptr [rbp - 0x80]
    r9 = v3282;

    // 0x140b4ba07: mov r8, qword ptr [rbp - 0x18]
    r8 = v3096;

    // 0x140b4ba0b: sub r8, rbx
    r8 = t167;

    // 0x140b4ba0e: sub r9, rbx
    r9 = t168;

    // 0x140b4ba11: lea rcx, [rbx + rdx]
    rcx = t169;

    // 0x140b4ba15: sub rdi, rdx
    rdi = t170;

    // 0x140b4ba18: sub r8, rdx
    r8 = t171;

    // 0x140b4ba1b: sub r9, rdx
    r9 = t172;

    // 0x140b4ba1e: imul rdi, qword ptr [rbp - 0x68]
    rdi = t173;

    // 0x140b4ba23: add rcx, rdi
    rcx = t174;

    // 0x140b4ba26: sub r8, rdi
    r8 = t175;

    // 0x140b4ba29: sub rsi, rdi
    rsi = t176;

    // 0x140b4ba2c: sub r9, rdi
    r9 = t177;

    // 0x140b4ba34: add rcx, r8
    rcx = v6130;

    // 0x140b4ba37: sub rsi, r8
    rsi = v6146;

    // 0x140b4ba3a: sub r9, r8
    r9 = v6154;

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
    r9 = t178;

    // 0x140b4bab6: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4145;

    // 0x140b4baba: imul rdi, r9
    rdi = t179;

    // 0x140b4babe: add r13, rdi
    r13 = t180;

    // 0x140b4bb21: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3083;

    // 0x140b4bb39: mov rdx, rax
    rdx = v6374;

    // 0x140b4bbcd: sub r9, r13
    r9 = t181;

    // 0x140b4bbd0: add r9, rax
    r9 = t182;

    // 0x140b4bbd3: mov r8, qword ptr [rbp - 0x90]
    r8 = v4301;

    // 0x140b4bbda: imul r9, r8
    r9 = v6812;

    // 0x140b4bbde: add rdi, r9
    rdi = t183;

    // 0x140b4bbe1: add r9, r13
    r9 = t184;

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
    rcx = v6855;

    // 0x140b4bbfd: mov rax, qword ptr [rbp - 0x20]
    rax = v6332;

    // 0x140b4bc01: sub rax, rdi
    rax = t185;

    // 0x140b4bc04: imul rax, rcx
    rax = t186;

    // 0x140b4bc08: add rdi, rax
    rdi = t187;

    // 0x140b4bc0b: add r9, rax
    r9 = t188;

    // 0x140b4bc0e: neg rdi
    rdi = t189;

    // 0x140b4bc16: add r9, rdi
    r9 = v6897;

    // 0x140b4bc19: mov rax, qword ptr [rbp - 0xf8]
    rax = v4428;

    // 0x140b4bc20: or rax, qword ptr [rbp - 0xf0]
    rax = t190;

    // 0x140b4bc27: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4341;

    // 0x140b4bc2e: or rcx, rax
    rcx = t191;

    // 0x140b4bc31: or rcx, qword ptr [rbp - 0x48]
    rcx = v6936;

    // 0x140b4bc35: or rcx, qword ptr [rbp - 0xa0]
    rcx = v6943;

    // 0x140b4bc3c: or rcx, rdx
    rcx = v6950;

    // 0x140b4bc3f: mov r14, rdx
    r14 = v6853;

    // 0x140b4bc49: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5448;

    // 0x140b4bc4d: or rcx, rdi
    rcx = v6957;

    // 0x140b4bc61: imul rax, rcx
    rax = t192;

    // 0x140b4bc6f: add rcx, rax
    rcx = t193;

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
    rbx = t194;

    // 0x140b4bcd2: mov rsi, r13
    rsi = v7015;

    // 0x140b4bcd8: and rcx, rdx
    rcx = t195;

    // 0x140b4bcdb: mov r10, r13
    r10 = v7015;

    // 0x140b4bce2: mov rdi, r15
    rdi = v7019;

    // 0x140b4bce5: shr rdi, 0x28
    rdi = t196;

    // 0x140b4bcec: or ebx, edi
    rbx = t197;

    // 0x140b4bcf1: adc r10d, edi
    r10 = t198;

    // 0x140b4bcfa: sbb r10d, ebx
    r10 = t199;

    // 0x140b4bcfd: shl r10, 0x28
    r10 = t200;

    // 0x140b4bd01: or r10, rax
    r10 = v7215;

    // 0x140b4bd0e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3070;

    // 0x140b4bd12: imul rax, rdx
    rax = t201;

    // 0x140b4bd16: sub rdx, r10
    rdx = t202;

    // 0x140b4bd19: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4145;

    // 0x140b4bd1d: or rcx, r8
    rcx = t203;

    // 0x140b4bd20: imul rcx, rdx
    rcx = t204;

    // 0x140b4bd24: add r10, rcx
    r10 = t205;

    // 0x140b4bd27: sub rax, r10
    rax = t206;

    // 0x140b4bd2a: imul rax, r11
    rax = t207;

    // 0x140b4bd2e: add r10, rax
    r10 = t208;

    // 0x140b4bd31: add rax, rcx
    rax = t209;

    // 0x140b4bd34: sub rdx, rax
    rdx = t210;

    // 0x140b4bd3a: or eax, r15d
    rax = t211;

    // 0x140b4bd3d: lea esi, [r15 + r13]
    rsi = t212;

    // 0x140b4bd41: mov rdi, r15
    rdi = v7019;

    // 0x140b4bd44: mov ecx, esi
    rcx = t212;

    // 0x140b4bd5a: and ecx, edx
    rcx = t213;

    // 0x140b4bd5e: shr rdi, 0x18
    rdi = t214;

    // 0x140b4bd62: mov r11, r13
    r11 = v7015;

    // 0x140b4bd6f: lea ebx, [r11 + rdi]
    rbx = t215;

    // 0x140b4bd73: or r11d, edi
    r11 = t216;

    // 0x140b4bd7b: seta r14b
    r14 = t217;

    // 0x140b4bd84: seta r8b
    r8 = t218;

    // 0x140b4bd92: mov rax, qword ptr [rbp - 0x120]
    rax = v3617;

    // 0x140b4bd99: mov r15, qword ptr [rbp - 0x110]
    r15 = v3769;

    // 0x140b4bda4: add ebx, r14d
    rbx = t219;

    // 0x140b4bda7: mov ecx, ebx
    rcx = t219;

    // 0x140b4bda9: and ecx, edx
    rcx = t220;

    // 0x140b4bdab: sub ebx, r11d
    rbx = t221;

    // 0x140b4bdae: sub ebx, r8d
    rbx = t222;

    // 0x140b4bdb1: and edx, ebx
    rdx = t223;

    // 0x140b4bdb3: shl rbx, 0x18
    rbx = t224;

    // 0x140b4bdb7: or rsi, rbx
    rsi = v7500;

    // 0x140b4bdbe: mov r15, qword ptr [rbp - 8]
    r15 = v3135;

    // 0x140b4bdc2: shr r15, 0x30
    r15 = t225;

    // 0x140b4bdc9: or ebx, r15d
    rbx = t226;

    // 0x140b4bdd1: seta al
    rax = t227;

    // 0x140b4bdd4: add edi, r14d
    rdi = t228;

    // 0x140b4bde0: sete r12b
    r12 = t229;

    // 0x140b4bde4: and r12d, r14d
    r12 = t230;

    // 0x140b4bde7: or r12d, eax
    r12 = t231;

    // 0x140b4bdf8: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5627;

    // 0x140b4bdff: lea rdx, [r14 + rcx + 0x330d9]
    rdx = t232;

    // 0x140b4be0b: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2673;

    // 0x140b4be15: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6234;

    // 0x140b4be21: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7094;

    // 0x140b4be2c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7113;

    // 0x140b4be37: seta al
    rax = t233;

    // 0x140b4be3a: add r11d, r8d
    r11 = t234;

    // 0x140b4be3d: neg r11d
    r11 = t235;

    // 0x140b4be49: sete cl
    rcx = t236;

    // 0x140b4be4c: and ecx, r8d
    rcx = t237;

    // 0x140b4be4f: or ecx, eax
    rcx = t238;

    // 0x140b4be51: add ecx, ebx
    rcx = t239;

    // 0x140b4be53: add r13d, r15d
    r13 = t240;

    // 0x140b4be56: add r13d, r12d
    r13 = t241;

    // 0x140b4be59: sub r13d, ecx
    r13 = t242;

    // 0x140b4be66: and rdx, rsi
    rdx = t243;

    // 0x140b4be69: shl r13, 0x30
    r13 = t244;

    // 0x140b4be6d: or rdx, r13
    rdx = t245;

    // 0x140b4be70: mov rax, qword ptr [rbp - 8]
    rax = v3135;

    // 0x140b4be74: sub rax, rdx
    rax = t246;

    // 0x140b4be77: imul rax, qword ptr [rbp - 0x50]
    rax = v7806;

    // 0x140b4be7c: add rax, rdx
    rax = t247;

    // 0x140b4be83: sub rdx, r10
    rdx = t248;

    // 0x140b4be86: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7327;

    // 0x140b4be8a: sub rdx, rcx
    rdx = v7837;

    // 0x140b4be92: add rdx, r10
    rdx = v7278;

    // 0x140b4be95: add rdx, rcx
    rdx = v7859;

    // 0x140b4bea9: imul rax, qword ptr [rbp - 0x98]
    rax = t249;

    // 0x140b4bebb: add rcx, rax
    rcx = t250;

    // 0x140b4befc: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3109;

    // 0x140b4bf03: imul rsi, r11
    rsi = t251;

    // 0x140b4bf07: add rsi, rax
    rsi = t252;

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
    r8 = t253;

    // 0x140b4bf38: sub rax, rcx
    rax = v7936;

    // 0x140b4bf3b: sub rax, r8
    rax = t254;

    // 0x140b4bf3e: imul rax, r9
    rax = v8005;

    // 0x140b4bf4c: imul rdi, r13
    rdi = t255;

    // 0x140b4bf5a: add rbx, rdi
    rbx = t256;

    // 0x140b4bf5d: imul rbx, r9
    rbx = v8025;

    // 0x140b4bf61: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5341;

    // 0x140b4bf68: or r9, rdx
    r9 = v7960;

    // 0x140b4bf6b: mov r12, qword ptr [rbp - 0x68]
    r12 = v4547;

    // 0x140b4bf6f: or r9, r12
    r9 = t257;

    // 0x140b4bf72: or r9, qword ptr [rbp - 0xe0]
    r9 = v8048;

    // 0x140b4bf79: mov r10, qword ptr [rbp - 0x138]
    r10 = v2794;

    // 0x140b4bf80: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3163;

    // 0x140b4bf84: sub r10, rcx
    r10 = v8062;

    // 0x140b4bf87: or r9, r13
    r9 = t258;

    // 0x140b4bf8a: mov r15, qword ptr [rbp - 0x10]
    r15 = v5448;

    // 0x140b4bf8e: or r9, r15
    r9 = v8074;

    // 0x140b4bf91: imul r9, r10
    r9 = t259;

    // 0x140b4bf95: add r9, rcx
    r9 = v8090;

    // 0x140b4bf98: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2673;

    // 0x140b4bfb0: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3109;

    // 0x140b4bfb7: imul r9, r10
    r9 = t260;

    // 0x140b4bfbe: imul r11, r10
    r11 = t261;

    // 0x140b4bfc2: add r9, rsi
    r9 = t262;

    // 0x140b4bfc5: sub r11, rsi
    r11 = t263;

    // 0x140b4bfc8: add rax, r8
    rax = t264;

    // 0x140b4bfcb: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7970;

    // 0x140b4bfd2: sub r8, rax
    r8 = t265;

    // 0x140b4bfd5: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6857;

    // 0x140b4bfd9: imul r8, rsi
    r8 = t266;

    // 0x140b4bfdd: or rsi, rdx
    rsi = v8168;

    // 0x140b4bfe0: mov r10, rdx
    r10 = v8037;

    // 0x140b4bfe3: or rsi, r15
    rsi = v8174;

    // 0x140b4bfe6: imul rsi, r11
    rsi = t267;

    // 0x140b4bfea: add rsi, r9
    rsi = t268;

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
    rsi = t269;

    // 0x140b4c012: add rcx, rax
    rcx = t270;

    // 0x140b4c015: neg rcx
    rcx = t271;

    // 0x140b4c01d: add rcx, rsi
    rcx = v8240;

    // 0x140b4c027: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4028;

    // 0x140b4c02e: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4616;

    // 0x140b4c035: sub rsi, rcx
    rsi = t272;

    // 0x140b4c042: add rax, rsi
    rax = t273;

    // 0x140b4c045: imul rax, r12
    rax = t274;

    // 0x140b4c049: add rax, rcx
    rax = t275;

    // 0x140b4c04c: mov rsi, qword ptr [rbp - 0x108]
    rsi = v5056;

    // 0x140b4c053: sub rsi, rax
    rsi = t276;

    // 0x140b4c060: add rcx, rsi
    rcx = t277;

    // 0x140b4c063: mov r9, qword ptr [rbp - 0x70]
    r9 = v5025;

    // 0x140b4c06b: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5519;

    // 0x140b4c072: sub rdx, rax
    rdx = t278;

    // 0x140b4c075: sub rdx, rcx
    rdx = v8349;

    // 0x140b4c082: add rsi, rdx
    rsi = t279;

    // 0x140b4c085: add rax, qword ptr [rbp - 0xd8]
    rax = t280;

    // 0x140b4c08c: add rax, rcx
    rax = v8375;

    // 0x140b4c099: add rcx, rax
    rcx = t281;

    // 0x140b4c0a0: add rcx, rsi
    rcx = v8393;

    // 0x140b4c0aa: imul r14, r13
    r14 = t282;

    // 0x140b4c0ae: sub rdi, rbx
    rdi = t283;

    // 0x140b4c0bb: add rax, rdi
    rax = t284;

    // 0x140b4c0be: imul rax, r12
    rax = t285;

    // 0x140b4c0c2: sub rdi, rax
    rdi = t286;

    // 0x140b4c0cf: add rcx, rdi
    rcx = t287;

    // 0x140b4c0d7: sub rdi, rcx
    rdi = v8450;

    // 0x140b4c0e4: add rsi, rdi
    rsi = t288;

    // 0x140b4c0eb: sub rdi, rsi
    rdi = v8472;

    // 0x140b4c0f8: add r8, rdi
    r8 = t289;

    // 0x140b4c0ff: sub rdi, r8
    rdi = v8494;

    // 0x140b4c10c: add r9, rdi
    r9 = t290;

    // 0x140b4c113: add r14, qword ptr [rbp - 0x130]
    r14 = t291;

    // 0x140b4c11a: add r14, rbx
    r14 = t292;

    // 0x140b4c11d: add r14, rax
    r14 = t293;

    // 0x140b4c120: add r14, rcx
    r14 = v8554;

    // 0x140b4c123: add r14, rsi
    r14 = v8562;

    // 0x140b4c126: add r14, r8
    r14 = v8570;

    // 0x140b4c129: add r14, r9
    r14 = v8578;

    // 0x140b4c136: add rax, r14
    rax = t294;

    // 0x140b4c139: add rax, qword ptr [rbp - 0x20]
    rax = t295;

    // 0x140b4c13d: mov r12, r11
    r12 = v8202;

    // 0x140b4c147: pop rbp
    rbp = v2057;

    // 0x1403cfb27: mov rsp, r12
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

    // 0x140016039: mov rsi, rdx
    rsi = v8696;

    // 0x14001603c: mov rax, rcx
    rax = v8640;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v8640;

    // 0x140016056: imul r10, r9
    r10 = t296;

    // 0x14001605a: mov rbx, r10
    rbx = v8784;

    // 0x14001605d: shr rbx, 0x20
    rbx = t297;

    // 0x140016061: mov rcx, r10
    rcx = v8784;

    // 0x140016064: shr rcx, 0x3c
    rcx = t298;

    // 0x140016068: shr rbx, cl
    rbx = t299;

    // 0x14001606b: xor rbx, r10
    rbx = t300;

    // 0x14001606e: imul rbx, r9
    rbx = t301;

    // 0x140016072: xor rbx, rax
    rbx = t302;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t303;

    // 0x140016099: xor rdi, rax
    rdi = t304;

    // 0x14001609c: xor rdi, rcx
    rdi = t305;

    // 0x14001609f: imul rbx, rdx
    rbx = t306;

    // 0x1400160aa: sub rax, rbx
    rax = t307;

    // 0x1400160ad: mov rcx, rdi
    rcx = v8859;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t308;
    *(uint8_t*)0x7fff001fee4e = t309;
    *(uint8_t*)0x7fff001fee4d = t310;
    *(uint8_t*)0x7fff001fee4c = t311;
    *(uint8_t*)0x7fff001fee4b = t312;
    *(uint8_t*)0x7fff001fee4a = t313;
    *(uint8_t*)0x7fff001fee49 = t314;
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
    *(uint8_t*)0x7fff001fee77 = t315;
    *(uint8_t*)0x7fff001fee76 = t316;
    *(uint8_t*)0x7fff001fee75 = t317;
    *(uint8_t*)0x7fff001fee74 = t318;
    *(uint8_t*)0x7fff001fee73 = t319;
    *(uint8_t*)0x7fff001fee72 = t320;
    *(uint8_t*)0x7fff001fee71 = t321;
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
    *(uint8_t*)0x7fff001fee97 = t322;
    *(uint8_t*)0x7fff001fee96 = t323;
    *(uint8_t*)0x7fff001fee95 = t324;
    *(uint8_t*)0x7fff001fee94 = t325;
    *(uint8_t*)0x7fff001fee93 = t326;
    *(uint8_t*)0x7fff001fee92 = t327;
    *(uint8_t*)0x7fff001fee91 = t328;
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
    *(uint8_t*)0x7fff001feecf = t329;
    *(uint8_t*)0x7fff001feece = t330;
    *(uint8_t*)0x7fff001feecd = t331;
    *(uint8_t*)0x7fff001feecc = t332;
    *(uint8_t*)0x7fff001feecb = t333;
    *(uint8_t*)0x7fff001feeca = t334;
    *(uint8_t*)0x7fff001feec9 = t335;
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
    *(uint8_t*)0x7fff001fee27 = t336;
    *(uint8_t*)0x7fff001fee26 = t337;
    *(uint8_t*)0x7fff001fee25 = t338;
    *(uint8_t*)0x7fff001fee24 = t339;
    *(uint8_t*)0x7fff001fee23 = t340;
    *(uint8_t*)0x7fff001fee22 = t341;
    *(uint8_t*)0x7fff001fee21 = t342;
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
    *(uint8_t*)0x7fff001fef2f = t343;
    *(uint8_t*)0x7fff001fef2e = t344;
    *(uint8_t*)0x7fff001fef2d = t345;
    *(uint8_t*)0x7fff001fef2c = t346;
    *(uint8_t*)0x7fff001fef2b = t347;
    *(uint8_t*)0x7fff001fef2a = t348;
    *(uint8_t*)0x7fff001fef29 = t349;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t350;
    *(uint8_t*)0x7fff001fef3e = t351;
    *(uint8_t*)0x7fff001fef3d = t352;
    *(uint8_t*)0x7fff001fef3c = t353;
    *(uint8_t*)0x7fff001fef3b = t354;
    *(uint8_t*)0x7fff001fef3a = t355;
    *(uint8_t*)0x7fff001fef39 = t356;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t357;
    *(uint8_t*)0x7fff001fef46 = t358;
    *(uint8_t*)0x7fff001fef45 = t359;
    *(uint8_t*)0x7fff001fef44 = t360;
    *(uint8_t*)0x7fff001fef43 = t361;
    *(uint8_t*)0x7fff001fef42 = t362;
    *(uint8_t*)0x7fff001fef41 = t363;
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
    *(uint8_t*)0x7fff001fef67 = t364;
    *(uint8_t*)0x7fff001fef66 = t365;
    *(uint8_t*)0x7fff001fef65 = t366;
    *(uint8_t*)0x7fff001fef64 = t367;
    *(uint8_t*)0x7fff001fef63 = t368;
    *(uint8_t*)0x7fff001fef62 = t369;
    *(uint8_t*)0x7fff001fef61 = t370;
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
    *(uint8_t*)0x7fff001fef97 = t371;
    *(uint8_t*)0x7fff001fef96 = t372;
    *(uint8_t*)0x7fff001fef95 = t373;
    *(uint8_t*)0x7fff001fef94 = t374;
    *(uint8_t*)0x7fff001fef93 = t375;
    *(uint8_t*)0x7fff001fef92 = t376;
    *(uint8_t*)0x7fff001fef91 = t377;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t378;
    *(uint8_t*)0x7fff001fef9e = t379;
    *(uint8_t*)0x7fff001fef9d = t380;
    *(uint8_t*)0x7fff001fef9c = t381;
    *(uint8_t*)0x7fff001fef9b = t382;
    *(uint8_t*)0x7fff001fef9a = t383;
    *(uint8_t*)0x7fff001fef99 = t384;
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
    *(uint8_t*)0x7fff001fefb7 = t385;
    *(uint8_t*)0x7fff001fefb6 = t386;
    *(uint8_t*)0x7fff001fefb5 = t387;
    *(uint8_t*)0x7fff001fefb4 = t388;
    *(uint8_t*)0x7fff001fefb3 = t389;
    *(uint8_t*)0x7fff001fefb2 = t390;
    *(uint8_t*)0x7fff001fefb1 = t391;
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

    // 0x14047183a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14116c5e0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14116c5f1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140b4af64: push rbp
    *(uint8_t*)0x7fff001fee37 = t364;
    *(uint8_t*)0x7fff001fee36 = t365;
    *(uint8_t*)0x7fff001fee35 = t366;
    *(uint8_t*)0x7fff001fee34 = t367;
    *(uint8_t*)0x7fff001fee33 = t368;
    *(uint8_t*)0x7fff001fee32 = t369;
    *(uint8_t*)0x7fff001fee31 = t370;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b4af7f: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t392;
    *(uint8_t*)0x7fff001fecfe = t393;
    *(uint8_t*)0x7fff001fecfd = t394;
    *(uint8_t*)0x7fff001fecfc = t395;
    *(uint8_t*)0x7fff001fecfb = t396;
    *(uint8_t*)0x7fff001fecfa = t397;
    *(uint8_t*)0x7fff001fecf9 = t398;
    *(uint64_t*)0x7fff001fecf8 = v2794;

    // 0x140b4afa7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4948f4fb23ff5d9;

    // 0x140b4afae: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2835;

    // 0x140b4afbe: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4948f4fb23ff5da;

    // 0x140b4aff0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x80e7ef10d1d8ce23;

    // 0x140b4b003: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x80e7ef10d1d8ce24;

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
    *(uint8_t*)0x7fff001fedff = t399;
    *(uint8_t*)0x7fff001fedfe = t400;
    *(uint8_t*)0x7fff001fedfd = t401;
    *(uint8_t*)0x7fff001fedfc = t402;
    *(uint8_t*)0x7fff001fedfb = t403;
    *(uint8_t*)0x7fff001fedfa = t404;
    *(uint8_t*)0x7fff001fedf9 = t405;
    *(uint64_t*)0x7fff001fedf8 = v3013;

    // 0x140b4b05c: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t406;
    *(uint8_t*)0x7fff001fee16 = t407;
    *(uint8_t*)0x7fff001fee15 = t408;
    *(uint8_t*)0x7fff001fee14 = t409;
    *(uint8_t*)0x7fff001fee13 = t410;
    *(uint8_t*)0x7fff001fee12 = t411;
    *(uint8_t*)0x7fff001fee11 = t412;
    *(uint64_t*)0x7fff001fee10 = v3038;

    // 0x140b4b072: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t413;
    *(uint8_t*)0x7fff001fee0e = t414;
    *(uint8_t*)0x7fff001fee0d = t415;
    *(uint8_t*)0x7fff001fee0c = t416;
    *(uint8_t*)0x7fff001fee0b = t417;
    *(uint8_t*)0x7fff001fee0a = t418;
    *(uint8_t*)0x7fff001fee09 = t419;
    *(uint64_t*)0x7fff001fee08 = v3055;

    // 0x140b4b086: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t420;
    *(uint8_t*)0x7fff001fedde = t421;
    *(uint8_t*)0x7fff001feddd = t422;
    *(uint8_t*)0x7fff001feddc = t423;
    *(uint8_t*)0x7fff001feddb = t424;
    *(uint8_t*)0x7fff001fedda = t425;
    *(uint8_t*)0x7fff001fedd9 = t426;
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
    *(uint8_t*)0x7fff001fee1f = t427;
    *(uint8_t*)0x7fff001fee1e = t428;
    *(uint8_t*)0x7fff001fee1d = t429;
    *(uint8_t*)0x7fff001fee1c = t430;
    *(uint8_t*)0x7fff001fee1b = t431;
    *(uint8_t*)0x7fff001fee1a = t432;
    *(uint8_t*)0x7fff001fee19 = t433;
    *(uint64_t*)0x7fff001fee18 = v3096;

    // 0x140b4b0ad: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t434;
    *(uint8_t*)0x7fff001fed66 = t435;
    *(uint8_t*)0x7fff001fed65 = t436;
    *(uint8_t*)0x7fff001fed64 = t437;
    *(uint8_t*)0x7fff001fed63 = t438;
    *(uint8_t*)0x7fff001fed62 = t439;
    *(uint8_t*)0x7fff001fed61 = t440;
    *(uint64_t*)0x7fff001fed60 = v3109;

    // 0x140b4b0bc: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t441;
    *(uint8_t*)0x7fff001fedf6 = t442;
    *(uint8_t*)0x7fff001fedf5 = t443;
    *(uint8_t*)0x7fff001fedf4 = t444;
    *(uint8_t*)0x7fff001fedf3 = t445;
    *(uint8_t*)0x7fff001fedf2 = t446;
    *(uint8_t*)0x7fff001fedf1 = t447;
    *(uint64_t*)0x7fff001fedf0 = v3122;

    // 0x140b4b0c8: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t448;
    *(uint8_t*)0x7fff001fee2e = t449;
    *(uint8_t*)0x7fff001fee2d = t450;
    *(uint8_t*)0x7fff001fee2c = t451;
    *(uint8_t*)0x7fff001fee2b = t452;
    *(uint8_t*)0x7fff001fee2a = t453;
    *(uint8_t*)0x7fff001fee29 = t454;
    *(uint64_t*)0x7fff001fee28 = v3135;

    // 0x140b4b0d4: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t455;
    *(uint8_t*)0x7fff001fed86 = t456;
    *(uint8_t*)0x7fff001fed85 = t457;
    *(uint8_t*)0x7fff001fed84 = t458;
    *(uint8_t*)0x7fff001fed83 = t459;
    *(uint8_t*)0x7fff001fed82 = t460;
    *(uint8_t*)0x7fff001fed81 = t461;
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
    *(bytes<0>*)<sym> = 0xf5c1f665d1f92bd6;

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
    *(uint8_t*)0x7fff001fed22 = 0x1;
    *(uint8_t*)0x7fff001fed21 = 0x60;
    *(uint64_t*)0x7fff001fed20 = v3769;

    // 0x140b4b3d3: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = t462;
    *(uint8_t*)0x7fff001fed0e = t463;
    *(uint8_t*)0x7fff001fed0d = t464;
    *(uint8_t*)0x7fff001fed0c = t465;
    *(uint8_t*)0x7fff001fed0b = t466;
    *(uint8_t*)0x7fff001fed0a = t467;
    *(uint8_t*)0x7fff001fed09 = t468;
    *(uint64_t*)0x7fff001fed08 = v4028;

    // 0x140b4b428: cmp r15, rcx
    *(bytes<0>*)<sym> = t469;

    // 0x140b4b433: and ecx, ebx
    *(bytes<0>*)<sym> = t470;

    // 0x140b4b438: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t471;
    *(uint8_t*)0x7fff001fee06 = t472;
    *(uint8_t*)0x7fff001fee05 = t473;
    *(uint8_t*)0x7fff001fee04 = t474;
    *(uint8_t*)0x7fff001fee03 = t475;
    *(uint8_t*)0x7fff001fee02 = t476;
    *(uint8_t*)0x7fff001fee01 = t477;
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
    *(bytes<0>*)<sym> = t478;

    // 0x140b4b57f: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t479;
    *(uint8_t*)0x7fff001fedce = t480;
    *(uint8_t*)0x7fff001fedcd = t481;
    *(uint8_t*)0x7fff001fedcc = t482;
    *(uint8_t*)0x7fff001fedcb = t483;
    *(uint8_t*)0x7fff001fedca = t484;
    *(uint8_t*)0x7fff001fedc9 = t485;
    *(uint64_t*)0x7fff001fedc8 = v4547;

    // 0x140b4b5af: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t486;
    *(uint8_t*)0x7fff001fed1e = t487;
    *(uint8_t*)0x7fff001fed1d = t488;
    *(uint8_t*)0x7fff001fed1c = t489;
    *(uint8_t*)0x7fff001fed1b = t490;
    *(uint8_t*)0x7fff001fed1a = t491;
    *(uint8_t*)0x7fff001fed19 = t492;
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
    *(uint8_t*)0x7fff001fedaf = 0x68;
    *(uint8_t*)0x7fff001fedae = 0x3d;
    *(uint8_t*)0x7fff001fedad = 0x2f;
    *(uint8_t*)0x7fff001fedac = 0x44;
    *(uint8_t*)0x7fff001fedab = 0xf4;
    *(uint8_t*)0x7fff001fedaa = 0x10;
    *(uint8_t*)0x7fff001feda9 = 0xda;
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
    *(uint8_t*)0x7fff001fed4f = t493;
    *(uint8_t*)0x7fff001fed4e = t494;
    *(uint8_t*)0x7fff001fed4d = t495;
    *(uint8_t*)0x7fff001fed4c = t496;
    *(uint8_t*)0x7fff001fed4b = t497;
    *(uint8_t*)0x7fff001fed4a = t498;
    *(uint8_t*)0x7fff001fed49 = t499;
    *(uint64_t*)0x7fff001fed48 = v5627;

    // 0x140b4b90c: mov r10d, r8d
    *(bytes<0>*)<sym> = t500;

    // 0x140b4b90f: and r10d, r12d
    *(bytes<0>*)<sym> = t501;

    // 0x140b4b912: mov eax, r8d
    *(bytes<0>*)<sym> = t500;

    // 0x140b4b915: and eax, 0x9711351
    *(bytes<0>*)<sym> = t502;

    // 0x140b4b91a: add eax, eax
    *(bytes<0>*)<sym> = t503;

    // 0x140b4b91c: lea r11d, [r8 + 0x29711351]
    *(bytes<0>*)<sym> = t504;

    // 0x140b4b923: and r11d, r12d
    *(bytes<0>*)<sym> = t505;

    // 0x140b4b926: neg eax
    *(bytes<0>*)<sym> = t506;

    // 0x140b4b928: lea edx, [r8 + rax]
    *(bytes<0>*)<sym> = t507;

    // 0x140b4b92c: add edx, 0x29711351
    *(bytes<0>*)<sym> = t508;

    // 0x140b4b932: and edx, r12d
    *(bytes<0>*)<sym> = t509;

    // 0x140b4b93c: mov ecx, edi
    *(bytes<0>*)<sym> = t510;

    // 0x140b4b93e: and ecx, r12d
    *(bytes<0>*)<sym> = t511;

    // 0x140b4b94b: and r9d, 0x3374a12f
    *(bytes<0>*)<sym> = t512;

    // 0x140b4b955: cmp edx, r11d
    *(bytes<0>*)<sym> = t513;

    // 0x140b4b95c: cmp r11d, r10d
    *(bytes<0>*)<sym> = t514;

    // 0x140b4b95f: adc edi, 0x39ba5097
    *(bytes<0>*)<sym> = t515;

    // 0x140b4b968: sub r10d, r9d
    *(bytes<0>*)<sym> = t516;

    // 0x140b4b96b: sub r10d, r8d
    *(bytes<0>*)<sym> = t517;

    // 0x140b4b978: and r11d, r12d
    *(bytes<0>*)<sym> = t518;

    // 0x140b4b988: and edi, r12d
    *(bytes<0>*)<sym> = t519;

    // 0x140b4b98b: cmp r11d, edi
    *(bytes<0>*)<sym> = t520;

    // 0x140b4b992: add r9d, r8d
    *(bytes<0>*)<sym> = t521;

    // 0x140b4b995: neg r9d
    *(bytes<0>*)<sym> = t522;

    // 0x140b4b998: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t523;

    // 0x140b4b9ac: cmp edi, ecx
    *(bytes<0>*)<sym> = t524;

    // 0x140b4b9b9: movzx edi, r10b
    *(bytes<0>*)<sym> = t525;
    *(bytes<0>*)<sym> = t526;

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
    *(uint8_t*)0x7fff001fedff = t527;
    *(uint8_t*)0x7fff001fedfe = t528;
    *(uint8_t*)0x7fff001fedfd = t529;
    *(uint8_t*)0x7fff001fedfc = t530;
    *(uint8_t*)0x7fff001fedfb = t531;
    *(uint8_t*)0x7fff001fedfa = t532;
    *(uint8_t*)0x7fff001fedf9 = t533;
    *(uint64_t*)0x7fff001fedf8 = v6234;

    // 0x140b4bab2: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t534;
    *(uint8_t*)0x7fff001fee16 = t535;
    *(uint8_t*)0x7fff001fee15 = t536;
    *(uint8_t*)0x7fff001fee14 = t537;
    *(uint8_t*)0x7fff001fee13 = t538;
    *(uint8_t*)0x7fff001fee12 = t539;
    *(uint8_t*)0x7fff001fee11 = t540;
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
    *(uint8_t*)0x7fff001fedf7 = t541;
    *(uint8_t*)0x7fff001fedf6 = t542;
    *(uint8_t*)0x7fff001fedf5 = t543;
    *(uint8_t*)0x7fff001fedf4 = t544;
    *(uint8_t*)0x7fff001fedf3 = t483;
    *(uint8_t*)0x7fff001fedf2 = t484;
    *(uint8_t*)0x7fff001fedf1 = t485;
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
    *(uint8_t*)0x7fff001fed9f = t545;
    *(uint8_t*)0x7fff001fed9e = t546;
    *(uint8_t*)0x7fff001fed9d = t547;
    *(uint8_t*)0x7fff001fed9c = t548;
    *(uint8_t*)0x7fff001fed9b = t549;
    *(uint8_t*)0x7fff001fed9a = t550;
    *(uint8_t*)0x7fff001fed99 = t551;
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
    *(uint8_t*)0x7fff001fee0f = t552;
    *(uint8_t*)0x7fff001fee0e = t553;
    *(uint8_t*)0x7fff001fee0d = t554;
    *(uint8_t*)0x7fff001fee0c = t555;
    *(uint8_t*)0x7fff001fee0b = t556;
    *(uint8_t*)0x7fff001fee0a = t557;
    *(uint8_t*)0x7fff001fee09 = t558;
    *(uint64_t*)0x7fff001fee08 = v7094;

    // 0x140b4bcc4: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t559;
    *(uint8_t*)0x7fff001fedee = t560;
    *(uint8_t*)0x7fff001feded = t561;
    *(uint8_t*)0x7fff001fedec = t562;
    *(uint8_t*)0x7fff001fedeb = t563;
    *(uint8_t*)0x7fff001fedea = t564;
    *(uint8_t*)0x7fff001fede9 = t565;
    *(uint64_t*)0x7fff001fede8 = v7113;

    // 0x140b4bcec: or ebx, edi
    *(bytes<0>*)<sym> = t566;

    // 0x140b4bcee: cmp rcx, rsi
    *(bytes<0>*)<sym> = v7139;

    // 0x140b4bcf1: adc r10d, edi
    *(bytes<0>*)<sym> = t567;

    // 0x140b4bcf7: cmp rcx, rax
    *(bytes<0>*)<sym> = v7139;

    // 0x140b4bcfa: sbb r10d, ebx
    *(bytes<0>*)<sym> = t568;

    // 0x140b4bd3a: or eax, r15d
    *(bytes<0>*)<sym> = t569;

    // 0x140b4bd3d: lea esi, [r15 + r13]
    *(bytes<0>*)<sym> = t569;

    // 0x140b4bd4c: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7327;

    // 0x140b4bd5a: and ecx, edx
    *(bytes<0>*)<sym> = t570;

    // 0x140b4bd6f: lea ebx, [r11 + rdi]
    *(bytes<0>*)<sym> = t571;

    // 0x140b4bd73: or r11d, edi
    *(bytes<0>*)<sym> = t571;

    // 0x140b4bd79: cmp eax, ecx
    *(bytes<0>*)<sym> = t572;

    // 0x140b4bd82: cmp esi, ecx
    *(bytes<0>*)<sym> = t572;

    // 0x140b4bda0: mov qword ptr [rcx + rax], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v7442;

    // 0x140b4bda4: add ebx, r14d
    *(bytes<0>*)<sym> = t573;

    // 0x140b4bda9: and ecx, edx
    *(bytes<0>*)<sym> = t574;

    // 0x140b4bdab: sub ebx, r11d
    *(bytes<0>*)<sym> = t575;

    // 0x140b4bdae: sub ebx, r8d
    *(bytes<0>*)<sym> = t576;

    // 0x140b4bdb1: and edx, ebx
    *(bytes<0>*)<sym> = t577;

    // 0x140b4bdc9: or ebx, r15d
    *(bytes<0>*)<sym> = t578;

    // 0x140b4bdce: cmp r12d, ecx
    *(bytes<0>*)<sym> = t579;

    // 0x140b4bdd4: add edi, r14d
    *(bytes<0>*)<sym> = t580;

    // 0x140b4bdda: test edi, 0xffffff
    *(bytes<0>*)<sym> = t581;

    // 0x140b4bde4: and r12d, r14d
    *(bytes<0>*)<sym> = t582;

    // 0x140b4bde7: or r12d, eax
    *(bytes<0>*)<sym> = t583;

    // 0x140b4bdec: cmp edx, ecx
    *(bytes<0>*)<sym> = t584;

    // 0x140b4be07: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t585;
    *(uint8_t*)0x7fff001fee16 = t586;
    *(uint8_t*)0x7fff001fee15 = t587;
    *(uint8_t*)0x7fff001fee14 = t588;
    *(uint8_t*)0x7fff001fee13 = t589;
    *(uint8_t*)0x7fff001fee12 = t590;
    *(uint8_t*)0x7fff001fee11 = t591;
    *(uint64_t*)0x7fff001fee10 = v7617;

    // 0x140b4be12: mov qword ptr [rdi], rdx
    *(uint8_t*)0x7fff001fee47 = t585;
    *(uint8_t*)0x7fff001fee46 = t586;
    *(uint8_t*)0x7fff001fee45 = t587;
    *(uint8_t*)0x7fff001fee44 = t588;
    *(uint8_t*)0x7fff001fee43 = t589;
    *(uint8_t*)0x7fff001fee42 = t590;
    *(uint8_t*)0x7fff001fee41 = t591;
    *(uint64_t*)0x7fff001fee40 = v7617;

    // 0x140b4be19: mov qword ptr [rdi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t592;
    *(uint8_t*)0x7fff001fee4e = t593;
    *(uint8_t*)0x7fff001fee4d = t594;
    *(uint8_t*)0x7fff001fee4c = t595;
    *(uint8_t*)0x7fff001fee4b = t596;
    *(uint8_t*)0x7fff001fee4a = t597;
    *(uint8_t*)0x7fff001fee49 = t598;
    *(uint64_t*)0x7fff001fee48 = v7643;

    // 0x140b4be1d: mov qword ptr [rdi + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t599;
    *(uint8_t*)0x7fff001fee76 = t600;
    *(uint8_t*)0x7fff001fee75 = t601;
    *(uint8_t*)0x7fff001fee74 = t602;
    *(uint8_t*)0x7fff001fee73 = t603;
    *(uint8_t*)0x7fff001fee72 = t604;
    *(uint8_t*)0x7fff001fee71 = t605;
    *(uint64_t*)0x7fff001fee70 = v6917;

    // 0x140b4be25: mov qword ptr [rdi + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t606;
    *(uint8_t*)0x7fff001feece = t607;
    *(uint8_t*)0x7fff001feecd = t608;
    *(uint8_t*)0x7fff001feecc = t609;
    *(uint8_t*)0x7fff001feecb = t610;
    *(uint8_t*)0x7fff001feeca = t611;
    *(uint8_t*)0x7fff001feec9 = t612;
    *(uint64_t*)0x7fff001feec8 = v7667;

    // 0x140b4be30: mov qword ptr [rdi + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t613;
    *(uint8_t*)0x7fff001feeee = t614;
    *(uint8_t*)0x7fff001feeed = t615;
    *(uint8_t*)0x7fff001feeec = t616;
    *(uint8_t*)0x7fff001feeeb = t617;
    *(uint8_t*)0x7fff001feeea = t618;
    *(uint8_t*)0x7fff001feee9 = t619;
    *(uint64_t*)0x7fff001feee8 = v7680;

    // 0x140b4be3a: add r11d, r8d
    *(bytes<0>*)<sym> = t620;

    // 0x140b4be3d: neg r11d
    *(bytes<0>*)<sym> = t621;

    // 0x140b4be42: test r11d, 0xffffff
    *(bytes<0>*)<sym> = t622;

    // 0x140b4be4c: and ecx, r8d
    *(bytes<0>*)<sym> = t623;

    // 0x140b4be4f: or ecx, eax
    *(bytes<0>*)<sym> = t624;

    // 0x140b4be51: add ecx, ebx
    *(bytes<0>*)<sym> = t625;

    // 0x140b4be53: add r13d, r15d
    *(bytes<0>*)<sym> = t578;

    // 0x140b4be56: add r13d, r12d
    *(bytes<0>*)<sym> = t626;

    // 0x140b4be59: sub r13d, ecx
    *(bytes<0>*)<sym> = t627;

    // 0x140b4be7f: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t628;
    *(uint8_t*)0x7fff001fee2e = t629;
    *(uint8_t*)0x7fff001fee2d = t630;
    *(uint8_t*)0x7fff001fee2c = t631;
    *(uint8_t*)0x7fff001fee2b = t632;
    *(uint8_t*)0x7fff001fee2a = t633;
    *(uint8_t*)0x7fff001fee29 = t634;
    *(uint64_t*)0x7fff001fee28 = v7818;

    // 0x140b4be98: mov qword ptr [rdi + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t635;
    *(uint8_t*)0x7fff001fef2e = t636;
    *(uint8_t*)0x7fff001fef2d = t637;
    *(uint8_t*)0x7fff001fef2c = t638;
    *(uint8_t*)0x7fff001fef2b = t639;
    *(uint8_t*)0x7fff001fef2a = t640;
    *(uint8_t*)0x7fff001fef29 = t641;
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
    *(uint8_t*)0x7fff001fed87 = t642;
    *(uint8_t*)0x7fff001fed86 = t643;
    *(uint8_t*)0x7fff001fed85 = t644;
    *(uint8_t*)0x7fff001fed84 = t645;
    *(uint8_t*)0x7fff001fed83 = t646;
    *(uint8_t*)0x7fff001fed82 = t647;
    *(uint8_t*)0x7fff001fed81 = t648;
    *(uint64_t*)0x7fff001fed80 = v7970;

    // 0x140b4bf9f: mov qword ptr [rcx + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t649;
    *(uint8_t*)0x7fff001fef46 = t650;
    *(uint8_t*)0x7fff001fef45 = t651;
    *(uint8_t*)0x7fff001fef44 = t652;
    *(uint8_t*)0x7fff001fef43 = t653;
    *(uint8_t*)0x7fff001fef42 = t654;
    *(uint8_t*)0x7fff001fef41 = t655;
    *(uint64_t*)0x7fff001fef40 = v8094;

    // 0x140b4bff0: mov qword ptr [rcx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t656;
    *(uint8_t*)0x7fff001fef66 = t657;
    *(uint8_t*)0x7fff001fef65 = t658;
    *(uint8_t*)0x7fff001fef64 = t659;
    *(uint8_t*)0x7fff001fef63 = t660;
    *(uint8_t*)0x7fff001fef62 = t661;
    *(uint8_t*)0x7fff001fef61 = t662;
    *(uint64_t*)0x7fff001fef60 = v8194;

    // 0x140b4bffb: mov qword ptr [r11 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t663;
    *(uint8_t*)0x7fff001fef9e = t664;
    *(uint8_t*)0x7fff001fef9d = t665;
    *(uint8_t*)0x7fff001fef9c = t666;
    *(uint8_t*)0x7fff001fef9b = t667;
    *(uint8_t*)0x7fff001fef9a = t668;
    *(uint8_t*)0x7fff001fef99 = t669;
    *(uint64_t*)0x7fff001fef98 = v8215;

    // 0x140b4c020: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t670;
    *(uint8_t*)0x7fff001fefb6 = t671;
    *(uint8_t*)0x7fff001fefb5 = t672;
    *(uint8_t*)0x7fff001fefb4 = t673;
    *(uint8_t*)0x7fff001fefb3 = t674;
    *(uint8_t*)0x7fff001fefb2 = t675;
    *(uint8_t*)0x7fff001fefb1 = t676;
    *(uint64_t*)0x7fff001fefb0 = v8268;

    // 0x140b4c0a3: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t677;
    *(uint8_t*)0x7fff001fefde = t678;
    *(uint8_t*)0x7fff001fefdd = t679;
    *(uint8_t*)0x7fff001fefdc = t680;
    *(uint8_t*)0x7fff001fefdb = t681;
    *(uint8_t*)0x7fff001fefda = t682;
    *(uint8_t*)0x7fff001fefd9 = t683;
    *(uint64_t*)0x7fff001fefd8 = v8405;

    // 0x1403cfb2a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xfb;
    *(uint64_t*)0x7fff001fee38 = 0x1403cfb2f;

    // 0x1403cfb37: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xfb;
    *(uint64_t*)0x7fff001feff8 = 0x1403cfb3b;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t684;
    *(uint8_t*)0x7fff001feff6 = t685;
    *(uint8_t*)0x7fff001feff5 = t686;
    *(uint8_t*)0x7fff001feff4 = t687;
    *(uint8_t*)0x7fff001feff3 = t688;
    *(uint8_t*)0x7fff001feff2 = t689;
    *(uint8_t*)0x7fff001feff1 = t690;
    *(uint64_t*)0x7fff001feff0 = v8652;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t691;
    *(uint8_t*)0x7fff001fefee = t692;
    *(uint8_t*)0x7fff001fefed = t693;
    *(uint8_t*)0x7fff001fefec = t694;
    *(uint8_t*)0x7fff001fefeb = t695;
    *(uint8_t*)0x7fff001fefea = t696;
    *(uint8_t*)0x7fff001fefe9 = t697;
    *(uint64_t*)0x7fff001fefe8 = v8660;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t698;
    *(uint8_t*)0x7fff001fefe6 = t699;
    *(uint8_t*)0x7fff001fefe5 = t700;
    *(uint8_t*)0x7fff001fefe4 = t701;
    *(uint8_t*)0x7fff001fefe3 = t702;
    *(uint8_t*)0x7fff001fefe2 = t703;
    *(uint8_t*)0x7fff001fefe1 = t704;
    *(uint64_t*)0x7fff001fefe0 = v8692;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t705;
    *(uint8_t*)0x7fff001fefde = t706;
    *(uint8_t*)0x7fff001fefdd = t707;
    *(uint8_t*)0x7fff001fefdc = t708;
    *(uint8_t*)0x7fff001fefdb = t709;
    *(uint8_t*)0x7fff001fefda = t710;
    *(uint8_t*)0x7fff001fefd9 = t711;
    *(uint64_t*)0x7fff001fefd8 = v8690;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff04f = t712;
    *(uint8_t*)0x7fff001ff04e = t713;
    *(uint8_t*)0x7fff001ff04d = t714;
    *(uint8_t*)0x7fff001ff04c = t715;
    *(uint8_t*)0x7fff001ff04b = t716;
    *(uint8_t*)0x7fff001ff04a = t717;
    *(uint8_t*)0x7fff001ff049 = t718;
    *(uint64_t*)0x7fff001ff048 = v8646;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0xcf9b75a184601a1c: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t719;
    *(uint8_t*)0xcf9b75a184601a1c = t719;

    // 0xcf9b75a184601a1e: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t720;
    *(uint8_t*)0xcf9b75a184601a1c = t720;

    // 0xcf9b75a184601a20: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t721;
    *(uint8_t*)0xcf9b75a184601a1c = t721;

    // 0xcf9b75a184601a22: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t722;
    *(uint8_t*)0xcf9b75a184601a1c = t722;

    // 0xcf9b75a184601a24: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t723;
    *(uint8_t*)0xcf9b75a184601a1c = t723;

    // 0xcf9b75a184601a26: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t724;
    *(uint8_t*)0xcf9b75a184601a1c = t724;

    // 0xcf9b75a184601a28: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t725;
    *(uint8_t*)0xcf9b75a184601a1c = t725;

    // 0xcf9b75a184601a2a: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t726;
    *(uint8_t*)0xcf9b75a184601a1c = t726;

    // 0xcf9b75a184601a2c: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t727;
    *(uint8_t*)0xcf9b75a184601a1c = t727;

    // 0xcf9b75a184601a2e: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t728;
    *(uint8_t*)0xcf9b75a184601a1c = t728;

    // 0xcf9b75a184601a30: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t729;
    *(uint8_t*)0xcf9b75a184601a1c = t729;

    // 0xcf9b75a184601a32: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t730;
    *(uint8_t*)0xcf9b75a184601a1c = t730;

    // 0xcf9b75a184601a34: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t731;
    *(uint8_t*)0xcf9b75a184601a1c = t731;

    // 0xcf9b75a184601a36: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t732;
    *(uint8_t*)0xcf9b75a184601a1c = t732;

    // 0xcf9b75a184601a38: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t733;
    *(uint8_t*)0xcf9b75a184601a1c = t733;

    // 0xcf9b75a184601a3a: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t734;
    *(uint8_t*)0xcf9b75a184601a1c = t734;

    // 0xcf9b75a184601a3c: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t735;
    *(uint8_t*)0xcf9b75a184601a1c = t735;

    // 0xcf9b75a184601a3e: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t736;
    *(uint8_t*)0xcf9b75a184601a1c = t736;

    // 0xcf9b75a184601a40: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t737;
    *(uint8_t*)0xcf9b75a184601a1c = t737;

    // 0xcf9b75a184601a42: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t738;
    *(uint8_t*)0xcf9b75a184601a1c = t738;

    // 0xcf9b75a184601a44: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t739;
    *(uint8_t*)0xcf9b75a184601a1c = t739;

    // 0xcf9b75a184601a46: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t740;
    *(uint8_t*)0xcf9b75a184601a1c = t740;

    // 0xcf9b75a184601a48: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t741;
    *(uint8_t*)0xcf9b75a184601a1c = t741;

    // 0xcf9b75a184601a4a: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t742;
    *(uint8_t*)0xcf9b75a184601a1c = t742;

    // 0xcf9b75a184601a4c: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t743;
    *(uint8_t*)0xcf9b75a184601a1c = t743;

    // 0xcf9b75a184601a4e: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t744;
    *(uint8_t*)0xcf9b75a184601a1c = t744;

    // 0xcf9b75a184601a50: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t745;
    *(uint8_t*)0xcf9b75a184601a1c = t745;

    // 0xcf9b75a184601a52: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t746;
    *(uint8_t*)0xcf9b75a184601a1c = t746;

    // 0xcf9b75a184601a54: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t747;
    *(uint8_t*)0xcf9b75a184601a1c = t747;

    // 0xcf9b75a184601a56: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t748;
    *(uint8_t*)0xcf9b75a184601a1c = t748;

    // 0xcf9b75a184601a58: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t749;
    *(uint8_t*)0xcf9b75a184601a1c = t749;

    // 0xcf9b75a184601a5a: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t750;
    *(uint8_t*)0xcf9b75a184601a1c = t750;

    // 0xcf9b75a184601a5c: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t751;
    *(uint8_t*)0xcf9b75a184601a1c = t751;

    // 0xcf9b75a184601a5e: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t752;
    *(uint8_t*)0xcf9b75a184601a1c = t752;

    // 0xcf9b75a184601a60: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t753;
    *(uint8_t*)0xcf9b75a184601a1c = t753;

    // 0xcf9b75a184601a62: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t754;
    *(uint8_t*)0xcf9b75a184601a1c = t754;

    // 0xcf9b75a184601a64: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t755;
    *(uint8_t*)0xcf9b75a184601a1c = t755;

    // 0xcf9b75a184601a66: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t756;
    *(uint8_t*)0xcf9b75a184601a1c = t756;

    // 0xcf9b75a184601a68: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t757;
    *(uint8_t*)0xcf9b75a184601a1c = t757;

    // 0xcf9b75a184601a6a: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t758;
    *(uint8_t*)0xcf9b75a184601a1c = t758;

    // 0xcf9b75a184601a6c: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t759;
    *(uint8_t*)0xcf9b75a184601a1c = t759;

    // 0xcf9b75a184601a6e: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t760;
    *(uint8_t*)0xcf9b75a184601a1c = t760;

    // 0xcf9b75a184601a70: add byte ptr [rax], al
    *(uint8_t*)0xcf9b75a184601a1c = t761;
    *(uint8_t*)0xcf9b75a184601a1c = t761;
```
