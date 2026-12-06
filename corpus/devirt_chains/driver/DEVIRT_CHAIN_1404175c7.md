# Devirtualized pseudocode — chain driver_1404175c7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404175c7` |
| seed | `0xb42bb98259502216` |
| insns_emulated | `4000` |
| expected_insns | `1409` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13c2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1290 |
| raw mem_writes | 6560 |
| stmts after lifting | 2872 |
| constant-only writes before fold | 1527 |
| constant-only writes after fold  | 1527 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 796 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13c4
```

## CSE common sub-expressions

```
    t1 = (v2835 - v2820)
    t2 = (v2845 - v2826)
    t3 = (v2855 + v2847)
    t4 = (v2826 + v2820)
    t5 = (v2955 + v2951)
    t6 = (v3157 - v3150)
    t7 = (v3167 + v3159)
    t8 = (v3150 + v2820)
    t9 = (v3181 + v3177)
   t10 = (v3219 - v3212)
   t11 = (v3229 + v3221)
   t12 = (v3212 + v2820)
   t13 = (v3247 + v3239)
   t14 = (v3362 - v3355)
   t15 = (v3372 + v3364)
   t16 = (v3355 + v2820)
   t17 = (v3386 + v3382)
   t18 = (v2837 - v3430)
   t19 = (v3445 + v3437)
   t20 = (v3480 * v2820)
   t21 = (v3499 + v3482)
   t22 = (v3506 - v3430)
   t23 = (v3514 - v3455)
   t24 = (v3530 + v3522)
   t25 = (v3430 + v2820)
   t26 = (v3540 + v3455)
   t27 = (v3066 - v2833)
   t28 = (v2833 + v3769)
   t29 = (v3736 - v3769)
   t30 = (v3789 + v3781)
   t31 = (v3825 - v3036)
   t32 = (v3829 + v3818)
   t33 = (v3837 - v3847)
   t34 = (v3862 + v3854)
   t35 = (v3874 + v3847)
   t36 = (v3888 - v3878)
   t37 = (v3903 + v3895)
   t38 = (v3952 - v3878)
   t39 = (v3954 + v3945)
   t40 = (v3962 - v3970)
   t41 = (v3993 + v3985)
   t42 = (v3878 + v3930)
   t43 = (v4003 + v3970)
   t44 = (v3239 - v4062)
   t45 = (v4072 + v4064)
   t46 = (v4088 - v4082)
   t47 = (v4104 + v4096)
   t48 = (v4055 + v4082)
   t49 = (v4116 - v4123)
   t50 = (v4131 - v4139)
   t51 = (v4151 + v4143)
   t52 = (v4082 + v4062)
   t53 = (v4161 + v4139)
   t54 = (v4177 + v4169)
   t55 = (v4603 ^ v4599)
   t56 = (v4605 * v4599)
   t57 = (v4616 >> 0x3c)
   t58 = (v4642 >> 0x24)
   t59 = zext<?>(v4653)
   t60 = (v4646 >> (zext<64>(extract<7:0>(v4618)) & 0x3f))
   t61 = (v4656 ^ v4612)
   t62 = (v4681 * v4599)
   t63 = (v4694 ^ v4692)
   t64 = (v4696 * v4692)
   t65 = (v4707 >> 0x3c)
   t66 = (v4716 >> 0x24)
   t67 = zext<?>(v4727)
   t68 = (v4720 >> (zext<64>(extract<7:0>(v4709)) & 0x3f))
   t69 = (v4730 ^ v4703)
   t70 = (v4737 * v4692)
   t71 = (v4744 ^ v4688)
   t72 = concat(0x0, ((v4825 == 1) ? 0x1 : 0x0))
   t73 = (v4835 ^ v4833)
   t74 = (v4837 * v4833)
   t75 = (v4848 >> 0x3c)
   t76 = (v4857 >> 0x24)
   t77 = zext<?>(v4868)
   t78 = (v4861 >> (zext<64>(extract<7:0>(v4850)) & 0x3f))
   t79 = (v4871 ^ v4844)
   t80 = (v4878 * v4833)
   t81 = (v4885 ^ v4688)
   t82 = concat(0x0, ((v4911 == 1) ? 0x1 : 0x0))
   t83 = (v4930 ^ v4928)
   t84 = (v4932 * v4928)
   t85 = (v4943 >> 0x3c)
   t86 = (v4952 >> 0x24)
   t87 = zext<?>(v4963)
   t88 = (v4956 >> (zext<64>(extract<7:0>(v4945)) & 0x3f))
   t89 = (v4966 ^ v4939)
   t90 = (v4973 * v4928)
   t91 = concat(0x0, (((v4825 == 1) ? 0x1 : 0x0) & ((v4911 == 1) ? 0x1 : 0x0)))
   t92 = concat(0x0, ((((v4825 == 1) ? 0x1 : 0x0) & ((v4911 == 1) ? 0x1 : 0x0)) & 0x1))
   t93 = (v4980 ^ v4688)
   t94 = concat(0x0, ((v5020 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v5024)
   t96 = (v4601 ^ v5034)
   t97 = (v5036 * v5034)
   t98 = (v5047 >> 0x3c)
   t99 = (v5056 >> 0x24)
  t100 = zext<?>(v5067)
  t101 = (v5060 >> (zext<64>(extract<7:0>(v5049)) & 0x3f))
  t102 = (v5070 ^ v5043)
  t103 = (v5077 * v5034)
  t104 = (v5084 ^ v4688)
  t105 = (v5088 - v5095)
  t106 = (v5111 + v5103)
  t107 = zext<?>(v5122)
  t108 = zext<?>(v5125)
  t109 = (v5113 * v5126)
  t110 = (v5144 + v5095)
  t111 = (v5162 ^ v5158)
  t112 = (v5164 * v5158)
  t113 = (v5175 >> 0x3c)
  t114 = (v5203 >> 0x20)
  t115 = zext<?>(v5214)
  t116 = (v5207 >> (zext<64>(extract<7:0>(v5177)) & 0x3f))
  t117 = (v5217 ^ v5171)
  t118 = (v5233 ^ v5231)
  t119 = (v5237 * v5231)
  t120 = (v5248 >> 0x3c)
  t121 = (v5257 >> 0x20)
  t122 = zext<?>(v5268)
  t123 = (v5261 >> (zext<64>(extract<7:0>(v5250)) & 0x3f))
  t124 = (v5224 * v5158)
  t125 = (v5271 ^ v5244)
  t126 = (v5282 * v5231)
  t127 = (v5306 - v5156)
  t128 = (v5289 ^ v5278)
  t129 = concat(extract<63:8>(v5156), ((v5352 == 1) ? 0x1 : 0x0))
  t130 = (v5362 ^ v5360)
  t131 = (v5364 * v5360)
  t132 = (v5375 >> 0x3c)
  t133 = (v5384 >> 0x20)
  t134 = zext<?>(v5395)
  t135 = (v5388 >> (zext<64>(extract<7:0>(v5377)) & 0x3f))
  t136 = (v5398 ^ v5371)
  t137 = (v5405 * v5360)
  t138 = (v5412 ^ v5278)
  t139 = concat(0x0, ((v5438 == 1) ? 0x1 : 0x0))
  t140 = (v5457 ^ v5455)
  t141 = (v5459 * v5455)
  t142 = (v5470 >> 0x3c)
  t143 = (v5479 >> 0x20)
  t144 = zext<?>(v5490)
  t145 = (v5483 >> (zext<64>(extract<7:0>(v5472)) & 0x3f))
  t146 = (v5493 ^ v5466)
  t147 = (v5500 * v5455)
  t148 = concat(extract<63:8>(v5156), (((v5352 == 1) ? 0x1 : 0x0) & ((v5438 == 1) ? 0x1 : 0x0)))
  t149 = concat(extract<63:8>(v5156), ((((v5352 == 1) ? 0x1 : 0x0) & ((v5438 == 1) ? 0x1 : 0x0)) & 0x1))
  t150 = (v5507 ^ v5278)
  t151 = concat(0x0, ((v5547 == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v5551)
  t153 = (v5563 ^ v5561)
  t154 = (v5565 * v5561)
  t155 = (v5576 >> 0x3c)
  t156 = (v5585 >> 0x20)
  t157 = zext<?>(v5596)
  t158 = (v5589 >> (zext<64>(extract<7:0>(v5578)) & 0x3f))
  t159 = (v5599 ^ v5572)
  t160 = (v5606 * v5561)
  t161 = (v5613 ^ v5278)
  t162 = (v5635 - v5316)
  t163 = (v5637 - v5335)
  t164 = (v5738 + v5656)
  t165 = zext<?>(v5815)
  t166 = zext<?>(v5818)
  t167 = (v5740 * v5819)
  t168 = (v5335 + v5837)
  t169 = (v5852 + v5316)
  t170 = (v5862 - v5854)
  t171 = (v6167 - v5316)
  t172 = (v6174 - v5335)
  t173 = (v6182 - v5837)
  t174 = (v6206 + v6198)
  t175 = (v5854 + v2794)
  t176 = (v6232 + v6224)
  t177 = (v7185 - v7178)
  t178 = (v7187 - v7237)
  t179 = (v7281 - v7201)
  t180 = (v7283 - v7233)
  t181 = (v7317 * v7319)
  t182 = (v7299 + v7321)
  t183 = (v7301 - v7321)
  t184 = (v7309 - v7321)
  t185 = (v7349 | v5318)
  t186 = (v7333 * v7351)
  t187 = (v7325 + v7369)
  t188 = (v7341 - v7369)
  t189 = zext<?>(v7434)
  t190 = zext<?>(v7439)
  t191 = zext<?>(v7447)
  t192 = zext<?>(v7450)
  t193 = zext<?>(v7458)
  t194 = zext<?>(v7467)
  t195 = zext<?>(v7470)
  t196 = zext<?>(v7478)
  t197 = zext<?>(v7487)
  t198 = zext<?>(v7496)
  t199 = zext<?>(v7505)
  t200 = (v7513 >> 0x15)
  t201 = zext<?>(v7522)
  t202 = zext<?>(v7525)
  t203 = (v7533 >> 0x14)
  t204 = zext<?>(v7542)
  t205 = concat(0x0, (((~(v7559) & ~(v7563)) == 1) ? 0x1 : 0x0))
  t206 = zext<?>(v7575)
  t207 = zext<?>(v7586)
  t208 = zext<?>(v7595)
  t209 = (v7596 << 0x15)
  t210 = (v7506 | v7606)
  t211 = zext<?>(v7622)
  t212 = (v7630 >> 0x2a)
  t213 = zext<?>(v7639)
  t214 = zext<?>(v7642)
  t215 = (v7650 >> 0x29)
  t216 = zext<?>(v7659)
  t217 = zext<?>(v7667)
  t218 = concat(0x0, (((~(v7684) & ~(v7688)) == 1) ? 0x1 : 0x0))
  t219 = zext<?>(v7692)
  t220 = zext<?>(v7701)
  t221 = concat(0x0, ((v7722 == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v7726)
  t223 = zext<?>(v7729)
  t224 = zext<?>(v7737)
  t225 = zext<?>(v7753)
  t226 = (v7613 & v7762)
  t227 = zext<?>(v7773)
  t228 = zext<?>(v7782)
  t229 = (v7783 << 0x2a)
  t230 = (v7764 | v7793)
  t231 = zext<?>(v7809)
  t232 = (v7817 >> 0x3f)
  t233 = zext<?>(v7826)
  t234 = zext<?>(v7834)
  t235 = concat(extract<63:8>(v7643), (((~(v7844) & ~(v7848)) == 1) ? 0x1 : 0x0))
  t236 = concat(extract<63:8>(v7643), ((((~(v7844) & ~(v7848)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v7826)))
  t237 = concat(extract<63:8>(v7827), (((~(v7861) & ~(v7865)) == 1) ? 0x1 : 0x0))
  t238 = concat(0x0, (((v7722 == 1) ? 0x1 : 0x0) & (((~(v7559) & ~(v7563)) == 1) ? 0x1 : 0x0)))
  t239 = concat(0x0, ((((~(v7684) & ~(v7688)) == 1) ? 0x1 : 0x0) | (((v7722 == 1) ? 0x1 : 0x0) & (((~(v7559) & ~(v7563)) == 1) ? 0x1 : 0x0))))
  t240 = zext<?>(v7883)
  t241 = zext<?>(v7892)
  t242 = concat(0x0, ((v7906 == 1) ? 0x1 : 0x0))
  t243 = concat(0x0, (((v7906 == 1) ? 0x1 : 0x0) & ((((~(v7684) & ~(v7688)) == 1) ? 0x1 : 0x0) | (((v7722 == 1) ? 0x1 : 0x0) & (((~(v7559) & ~(v7563)) == 1) ? 0x1 : 0x0)))))
  t244 = concat(0x0, ((((v7906 == 1) ? 0x1 : 0x0) & ((((~(v7684) & ~(v7688)) == 1) ? 0x1 : 0x0) | (((v7722 == 1) ? 0x1 : 0x0) & (((~(v7559) & ~(v7563)) == 1) ? 0x1 : 0x0)))) | (((~(v7861) & ~(v7865)) == 1) ? 0x1 : 0x0)))
  t245 = concat(0x0, (((((v7906 == 1) ? 0x1 : 0x0) & ((((~(v7684) & ~(v7688)) == 1) ? 0x1 : 0x0) | (((v7722 == 1) ? 0x1 : 0x0) & (((~(v7559) & ~(v7563)) == 1) ? 0x1 : 0x0)))) | (((~(v7861) & ~(v7865)) == 1) ? 0x1 : 0x0)) ^ ((((~(v7844) & ~(v7848)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v7826))))
  t246 = zext<?>(v7932)
  t247 = (v7933 << 0x3f)
  t248 = ((extract<0:0>((v7800 >> 0x3f)) == 0) ? v7800 : (v7800 & (v7800 - 0x8000000000000000)))
  t249 = (v7943 | v7935)
  t250 = (v7952 - v7945)
  t251 = (v7976 - v7968)
  t252 = (v7954 - v7990)
  t253 = (v8006 | v7319)
  t254 = (v7998 * v8008)
  t255 = (v7968 + v7986)
  t256 = (v8030 + v8026)
  t257 = zext<?>(v8042)
  t258 = zext<?>(v8045)
  t259 = zext<?>(v8053)
  t260 = zext<?>(v8056)
  t261 = zext<?>(v8064)
  t262 = zext<?>(v8073)
  t263 = zext<?>(v8076)
  t264 = zext<?>(v8084)
  t265 = zext<?>(v8093)
  t266 = zext<?>(v8096)
  t267 = zext<?>(v8105)
  t268 = (v8113 >> 0x19)
  t269 = zext<?>(v8122)
  t270 = zext<?>(v8125)
  t271 = (v8133 >> 0x18)
  t272 = zext<?>(v8142)
  t273 = concat(0x0, (((~(v8159) & ~(v8163)) == 1) ? 0x1 : 0x0))
  t274 = zext<?>(v8175)
  t275 = zext<?>(v8186)
  t276 = zext<?>(v8195)
  t277 = (v8196 << 0x19)
  t278 = (v8106 | v8206)
  t279 = zext<?>(v8220)
  t280 = (v8228 >> 0x32)
  t281 = (v7432 >> 0x31)
  t282 = zext<?>(v8244)
  t283 = zext<?>(v8252)
  t284 = zext<?>(v8260)
  t285 = zext<?>(v8269)
  t286 = concat(0x0, ((v8290 == 1) ? 0x1 : 0x0))
  t287 = zext<?>(v8294)
  t288 = concat(0x0, (((~(v8311) & ~(v8315)) == 1) ? 0x1 : 0x0))
  t289 = zext<?>(v8319)
  t290 = zext<?>(v8327)
  t291 = concat(extract<63:16>(v8230), (extract<15:0>(v8230) + zext<?>(v8338)))
  t292 = zext<?>(v8352)
  t293 = zext<?>(v8361)
  t294 = (v8362 << 0x32)
  t295 = (v8213 & v8377)
  t296 = (v8379 | v8370)
  t297 = (v8393 - v7968)
  t298 = (v8395 - v7986)
  t299 = (v8403 - v8026)
  t300 = (v8478 - v8476)
  t301 = (v8488 + v8480)
  t302 = (v8770 | v5126)
  t303 = (v8777 | v7351)
  t304 = (v8791 - v8750)
  t305 = (v8793 * v8784)
  t306 = (v9187 + v9197)
  t307 = (v9189 - v9197)
  t308 = (v9240 * v9242)
  t309 = (v9248 + v9244)
  t310 = (v9280 | v7351)
  t311 = (v9287 * v9296)
  t312 = (v9316 * v9242)
  t313 = (v9308 - v9298)
  t314 = (v9298 + v9318)
  t315 = (v9338 + v9330)
  t316 = (v8386 - v9396)
  t317 = zext<?>(v9498)
  t318 = concat(extract<63:8>(v9499), (((v5020 == 1) ? 0x1 : 0x0) & ((v4825 == 1) ? 0x1 : 0x0)))
  t319 = concat(extract<63:8>(v9499), ((((v5020 == 1) ? 0x1 : 0x0) & ((v4825 == 1) ? 0x1 : 0x0)) & v2911))
  t320 = zext<?>(v9516)
  t321 = zext<?>(v9521)
  t322 = zext<?>(v9529)
  t323 = concat(extract<63:8>(v9530), (((v5547 == 1) ? 0x1 : 0x0) & ((v5352 == 1) ? 0x1 : 0x0)))
  t324 = concat(extract<63:8>(v9530), ((((v5547 == 1) ? 0x1 : 0x0) & ((v5352 == 1) ? 0x1 : 0x0)) & 0x1))
  t325 = zext<?>(v9574)
  t326 = zext<?>(v9579)
  t327 = (v9610 | v9522)
  t328 = (v9617 | v9580)
  t329 = (v9450 * v9631)
  t330 = (v9631 * v9442)
  t331 = extract<127:64>((zext<?>(v9631) * 0xcdbf296e33f0ea84))
  t332 = (v9643 + v9638)
  t333 = (v9642 + v3288)
  t334 = (v9647 + zext<?>(v9657))
  t335 = (v9702 - v9704)
  t336 = (v9695 - v9732)
  t337 = (v9750 + v9740)
  t338 = (v9706 - v9766)
  t339 = (v9782 * v8008)
  t340 = (v9762 + v9748)
  t341 = -(v9788)
  t342 = (v9798 - v9784)
  t343 = (v9788 + v9784)
  t344 = (v9849 + v5617)
  t345 = (v9857 * v9865)
  t346 = (v9871 + v9867)
  t347 = (v9950 * v9278)
  t348 = (v9940 - v9958)
  t349 = (v9970 + v9962)
  t350 = (v9962 - v9980)
  t351 = (v9992 + v9984)
  t352 = (v9994 * v9865)
  t353 = (v9984 - v10002)
  t354 = (v10014 + v10006)
  t355 = (v10036 + v10028)
  t356 = (v10058 + v9958)
  t357 = (v10066 + v9980)
  t358 = (v10074 + v10002)
  t359 = (v10106 + v10098)
  t360 = (v10108 + v6266)
  t361 = zext<?>(v10204)
  t362 = extract<63:56>(v2048)
  t363 = extract<55:48>(v2048)
  t364 = extract<47:40>(v2048)
  t365 = extract<39:32>(v2048)
  t366 = extract<31:24>(v2048)
  t367 = extract<23:16>(v2048)
  t368 = extract<15:8>(v2048)
  t369 = extract<63:56>(v2050)
  t370 = extract<55:48>(v2050)
  t371 = extract<47:40>(v2050)
  t372 = extract<39:32>(v2050)
  t373 = extract<31:24>(v2050)
  t374 = extract<23:16>(v2050)
  t375 = extract<15:8>(v2050)
  t376 = extract<63:56>(v2054)
  t377 = extract<55:48>(v2054)
  t378 = extract<47:40>(v2054)
  t379 = extract<39:32>(v2054)
  t380 = extract<31:24>(v2054)
  t381 = extract<23:16>(v2054)
  t382 = extract<15:8>(v2054)
  t383 = extract<63:56>(v2058)
  t384 = extract<55:48>(v2058)
  t385 = extract<47:40>(v2058)
  t386 = extract<39:32>(v2058)
  t387 = extract<31:24>(v2058)
  t388 = extract<23:16>(v2058)
  t389 = extract<15:8>(v2058)
  t390 = extract<63:56>(v2056)
  t391 = extract<55:48>(v2056)
  t392 = extract<47:40>(v2056)
  t393 = extract<39:32>(v2056)
  t394 = extract<31:24>(v2056)
  t395 = extract<23:16>(v2056)
  t396 = extract<15:8>(v2056)
  t397 = extract<63:56>(v2051)
  t398 = extract<55:48>(v2051)
  t399 = extract<47:40>(v2051)
  t400 = extract<39:32>(v2051)
  t401 = extract<31:24>(v2051)
  t402 = extract<23:16>(v2051)
  t403 = extract<15:8>(v2051)
  t404 = extract<63:56>(v2053)
  t405 = extract<55:48>(v2053)
  t406 = extract<47:40>(v2053)
  t407 = extract<39:32>(v2053)
  t408 = extract<31:24>(v2053)
  t409 = extract<23:16>(v2053)
  t410 = extract<15:8>(v2053)
  t411 = extract<63:56>(v2055)
  t412 = extract<55:48>(v2055)
  t413 = extract<47:40>(v2055)
  t414 = extract<39:32>(v2055)
  t415 = extract<31:24>(v2055)
  t416 = extract<23:16>(v2055)
  t417 = extract<15:8>(v2055)
  t418 = extract<63:56>(v2057)
  t419 = extract<55:48>(v2057)
  t420 = extract<47:40>(v2057)
  t421 = extract<39:32>(v2057)
  t422 = extract<31:24>(v2057)
  t423 = extract<23:16>(v2057)
  t424 = extract<15:8>(v2057)
  t425 = extract<63:56>(v2403)
  t426 = extract<55:48>(v2403)
  t427 = extract<47:40>(v2403)
  t428 = extract<39:32>(v2403)
  t429 = extract<31:24>(v2403)
  t430 = extract<23:16>(v2403)
  t431 = extract<15:8>(v2403)
  t432 = extract<63:56>(v2059)
  t433 = extract<55:48>(v2059)
  t434 = extract<47:40>(v2059)
  t435 = extract<39:32>(v2059)
  t436 = extract<31:24>(v2059)
  t437 = extract<23:16>(v2059)
  t438 = extract<15:8>(v2059)
  t439 = extract<63:56>(v2049)
  t440 = extract<55:48>(v2049)
  t441 = extract<47:40>(v2049)
  t442 = extract<39:32>(v2049)
  t443 = extract<31:24>(v2049)
  t444 = extract<23:16>(v2049)
  t445 = extract<15:8>(v2049)
  t446 = extract<63:56>(v2807)
  t447 = extract<55:48>(v2807)
  t448 = extract<47:40>(v2807)
  t449 = extract<39:32>(v2807)
  t450 = extract<31:24>(v2807)
  t451 = extract<23:16>(v2807)
  t452 = extract<15:8>(v2807)
  t453 = extract<63:56>(v2984)
  t454 = extract<55:48>(v2984)
  t455 = extract<47:40>(v2984)
  t456 = extract<39:32>(v2984)
  t457 = extract<31:24>(v2984)
  t458 = extract<23:16>(v2984)
  t459 = extract<15:8>(v2984)
  t460 = extract<63:56>(v3010)
  t461 = extract<55:48>(v3010)
  t462 = extract<47:40>(v3010)
  t463 = extract<39:32>(v3010)
  t464 = extract<31:24>(v3010)
  t465 = extract<23:16>(v3010)
  t466 = extract<15:8>(v3010)
  t467 = extract<63:56>(v3023)
  t468 = extract<55:48>(v3023)
  t469 = extract<47:40>(v3023)
  t470 = extract<39:32>(v3023)
  t471 = extract<31:24>(v3023)
  t472 = extract<23:16>(v3023)
  t473 = extract<15:8>(v3023)
  t474 = extract<63:56>(v3040)
  t475 = extract<55:48>(v3040)
  t476 = extract<47:40>(v3040)
  t477 = extract<39:32>(v3040)
  t478 = extract<31:24>(v3040)
  t479 = extract<23:16>(v3040)
  t480 = extract<15:8>(v3040)
  t481 = extract<63:56>(v3068)
  t482 = extract<55:48>(v3068)
  t483 = extract<47:40>(v3068)
  t484 = extract<39:32>(v3068)
  t485 = extract<31:24>(v3068)
  t486 = extract<23:16>(v3068)
  t487 = extract<15:8>(v3068)
  t488 = extract<63:56>(v3083)
  t489 = extract<55:48>(v3083)
  t490 = extract<47:40>(v3083)
  t491 = extract<39:32>(v3083)
  t492 = extract<31:24>(v3083)
  t493 = extract<23:16>(v3083)
  t494 = extract<15:8>(v3083)
  t495 = extract<63:56>(v3122)
  t496 = extract<55:48>(v3122)
  t497 = extract<47:40>(v3122)
  t498 = extract<39:32>(v3122)
  t499 = extract<31:24>(v3122)
  t500 = extract<23:16>(v3122)
  t501 = extract<15:8>(v3122)
  t502 = extract<63:56>(v3081)
  t503 = extract<55:48>(v3081)
  t504 = extract<47:40>(v3081)
  t505 = extract<39:32>(v3081)
  t506 = extract<31:24>(v3081)
  t507 = extract<23:16>(v3081)
  t508 = extract<15:8>(v3081)
  t509 = extract<63:56>(v3482)
  t510 = extract<55:48>(v3482)
  t511 = extract<47:40>(v3482)
  t512 = extract<39:32>(v3482)
  t513 = extract<31:24>(v3482)
  t514 = extract<23:16>(v3482)
  t515 = extract<15:8>(v3482)
  t516 = extract<63:56>(v2820)
  t517 = extract<55:48>(v2820)
  t518 = extract<47:40>(v2820)
  t519 = extract<39:32>(v2820)
  t520 = extract<31:24>(v2820)
  t521 = extract<23:16>(v2820)
  t522 = extract<15:8>(v2820)
  t523 = extract<63:56>(v4034)
  t524 = extract<55:48>(v4034)
  t525 = extract<47:40>(v4034)
  t526 = extract<39:32>(v4034)
  t527 = extract<31:24>(v4034)
  t528 = extract<23:16>(v4034)
  t529 = extract<15:8>(v4034)
  t530 = extract<63:56>(v4191)
  t531 = extract<55:48>(v4191)
  t532 = extract<47:40>(v4191)
  t533 = extract<39:32>(v4191)
  t534 = extract<31:24>(v4191)
  t535 = extract<23:16>(v4191)
  t536 = extract<15:8>(v4191)
  t537 = extract<31:0>(v4618)
  t538 = extract<31:0>(v4709)
  t539 = (v4810 - v4817)
  t540 = ((v4825 == 1) ? 0x1 : 0x0)
  t541 = extract<31:0>(v4850)
  t542 = (v4889 - v4896)
  t543 = extract<31:0>(v4945)
  t544 = (v4998 - v5005)
  t545 = extract<31:0>(v5022)
  t546 = ((v5020 == 1) ? 0x1 : 0x0)
  t547 = extract<31:0>(v5049)
  t548 = ((((v4825 == 1) ? 0x1 : 0x0) & ((v4911 == 1) ? 0x1 : 0x0)) & 0x1)
  t549 = zext<?>(v5121)
  t550 = (v5122 & v5024)
  t551 = extract<63:56>(v5126)
  t552 = extract<55:48>(v5126)
  t553 = extract<47:40>(v5126)
  t554 = extract<39:32>(v5126)
  t555 = extract<31:24>(v5125)
  t556 = extract<23:16>(v5125)
  t557 = extract<15:8>(v5125)
  t558 = extract<31:0>(v5177)
  t559 = extract<31:0>(v5250)
  t560 = (v5337 - v5344)
  t561 = ((v5352 == 1) ? 0x1 : 0x0)
  t562 = extract<31:0>(v5377)
  t563 = (v5416 - v5423)
  t564 = extract<31:0>(v5472)
  t565 = (v5525 - v5532)
  t566 = extract<31:0>(v5549)
  t567 = ((v5547 == 1) ? 0x1 : 0x0)
  t568 = extract<31:0>(v5578)
  t569 = extract<63:56>(v5617)
  t570 = extract<55:48>(v5617)
  t571 = extract<47:40>(v5617)
  t572 = extract<39:32>(v5617)
  t573 = extract<31:24>(v5617)
  t574 = extract<23:16>(v5617)
  t575 = extract<15:8>(v5617)
  t576 = extract<63:56>(v5316)
  t577 = extract<55:48>(v5316)
  t578 = extract<47:40>(v5316)
  t579 = extract<39:32>(v5316)
  t580 = extract<31:24>(v5316)
  t581 = extract<23:16>(v5316)
  t582 = extract<15:8>(v5316)
  t583 = extract<63:56>(v5335)
  t584 = extract<55:48>(v5335)
  t585 = extract<47:40>(v5335)
  t586 = extract<39:32>(v5335)
  t587 = extract<31:24>(v5335)
  t588 = extract<23:16>(v5335)
  t589 = extract<15:8>(v5335)
  t590 = ((((v5352 == 1) ? 0x1 : 0x0) & ((v5438 == 1) ? 0x1 : 0x0)) & 0x1)
  t591 = zext<?>(v5814)
  t592 = (v5815 & v5551)
  t593 = extract<63:56>(v5819)
  t594 = extract<55:48>(v5819)
  t595 = extract<47:40>(v5819)
  t596 = extract<39:32>(v5819)
  t597 = extract<31:24>(v5818)
  t598 = extract<23:16>(v5818)
  t599 = extract<15:8>(v5818)
  t600 = extract<63:56>(v6266)
  t601 = extract<55:48>(v6266)
  t602 = extract<47:40>(v6266)
  t603 = extract<39:32>(v6266)
  t604 = extract<31:24>(v6266)
  t605 = extract<23:16>(v6266)
  t606 = extract<15:8>(v6266)
  t607 = extract<63:56>(v7351)
  t608 = extract<55:48>(v7351)
  t609 = extract<47:40>(v7351)
  t610 = extract<39:32>(v7351)
  t611 = extract<31:24>(v7351)
  t612 = extract<23:16>(v7351)
  t613 = extract<15:8>(v7351)
  t614 = extract<63:56>(v7413)
  t615 = extract<55:48>(v7413)
  t616 = extract<47:40>(v7413)
  t617 = extract<39:32>(v7413)
  t618 = extract<31:24>(v7413)
  t619 = extract<23:16>(v7413)
  t620 = extract<15:8>(v7413)
  t621 = extract<31:0>(v7432)
  t622 = (v7434 & 0x1fffff)
  t623 = (v7447 & 0x3d5c7)
  t624 = (v7450 + v7450)
  t625 = extract<31:0>((0x13d5c7 + v7432))
  t626 = (v7467 & 0x1fffff)
  t627 = -(v7458)
  t628 = (v7478 + extract<31:0>(v7432))
  t629 = (v7487 + 0x13d5c7)
  t630 = (v7496 & 0x1fffff)
  t631 = extract<31:0>(v7515)
  t632 = (v7522 & 0x1fffff)
  t633 = (extract<31:0>(v7535) & 0x106fdb)
  t634 = (v7505 - v7470)
  t635 = (v7470 - v7439)
  t636 = ((extract<31:0>(v7515) + 0x1837ed) + zext<?>(v7569))
  t637 = (v7575 - v7542)
  t638 = (v7586 - extract<31:0>(v7565))
  t639 = (v7595 & 0x1fffff)
  t640 = extract<31:0>(v7632)
  t641 = (v7639 & 0x1fffff)
  t642 = (extract<31:0>(v7652) & 0xf9445)
  t643 = (v7575 & 0x1fffff)
  t644 = (v7622 - v7667)
  t645 = (v7542 + extract<31:0>(v7565))
  t646 = -(v7692)
  t647 = (v7701 & 0x1fffff)
  t648 = extract<31:0>(v7724)
  t649 = (v7726 & extract<31:0>(v7565))
  t650 = (v7729 | extract<31:0>(v7690))
  t651 = (v7667 - v7525)
  t652 = ((extract<31:0>(v7632) + 0x7ca22) + zext<?>(v7747))
  t653 = (v7753 - v7659)
  t654 = (v7773 - v7737)
  t655 = (v7782 & 0x1fffff)
  t656 = (extract<31:0>(v7819) ^ 0x59335e69)
  t657 = (v7753 & 0x1fffff)
  t658 = (v7642 - v7834)
  t659 = (v7809 - v7834)
  t660 = (v7737 + v7659)
  t661 = -(v7883)
  t662 = (v7892 & 0x1fffff)
  t663 = (((((v7906 == 1) ? 0x1 : 0x0) & ((((~(v7684) & ~(v7688)) == 1) ? 0x1 : 0x0) | (((v7722 == 1) ? 0x1 : 0x0) & (((~(v7559) & ~(v7563)) == 1) ? 0x1 : 0x0)))) | (((~(v7861) & ~(v7865)) == 1) ? 0x1 : 0x0)) ^ ((((~(v7844) & ~(v7848)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v7826)))
  t664 = zext<?>(v7931)
  t665 = extract<63:56>(v8008)
  t666 = extract<55:48>(v8008)
  t667 = extract<47:40>(v8008)
  t668 = extract<39:32>(v8008)
  t669 = extract<31:24>(v8008)
  t670 = extract<23:16>(v8008)
  t671 = extract<15:8>(v8008)
  t672 = (v8042 & 0x1ffffff)
  t673 = (v8053 & 0x24414c)
  t674 = (v8056 + v8056)
  t675 = extract<31:0>((0x124414c + v7432))
  t676 = (v8073 & 0x1ffffff)
  t677 = -(v8064)
  t678 = extract<31:0>((v7432 + v8085))
  t679 = (v8093 + 0x124414c)
  t680 = (v8096 & 0x1ffffff)
  t681 = extract<31:0>(v8115)
  t682 = (v8122 & 0x1ffffff)
  t683 = (extract<31:0>(v8135) & 0x18e8bdf)
  t684 = (v8105 - v8076)
  t685 = (v8076 - v8045)
  t686 = ((extract<31:0>(v8115) + 0x1c745ef) + zext<?>(v8169))
  t687 = (v8175 - v8142)
  t688 = (v8186 - extract<31:0>(v8165))
  t689 = (v8195 & 0x1ffffff)
  t690 = (extract<31:0>(v8237) & 0x1cd)
  t691 = (v8175 & 0x1ffffff)
  t692 = (v8142 + extract<31:0>(v8165))
  t693 = -(v8260)
  t694 = (v8269 & 0x1ffffff)
  t695 = (extract<31:0>(v8292) & extract<31:0>(v8165))
  t696 = (v8220 - v8252)
  t697 = (extract<31:0>(v8317) | v8294)
  t698 = (v8319 + v8244)
  t699 = (v8252 - v8125)
  t700 = (extract<31:0>(v8344) - v8327)
  t701 = (v8352 + 0xe6)
  t702 = extract<63:56>(v8801)
  t703 = extract<55:48>(v8801)
  t704 = extract<47:40>(v8801)
  t705 = extract<39:32>(v8801)
  t706 = extract<31:24>(v8801)
  t707 = extract<23:16>(v8801)
  t708 = extract<15:8>(v8801)
  t709 = extract<63:56>(v8894)
  t710 = extract<55:48>(v8894)
  t711 = extract<47:40>(v8894)
  t712 = extract<39:32>(v8894)
  t713 = extract<31:24>(v8894)
  t714 = extract<23:16>(v8894)
  t715 = extract<15:8>(v8894)
  t716 = extract<63:56>(v9034)
  t717 = extract<55:48>(v9034)
  t718 = extract<47:40>(v9034)
  t719 = extract<39:32>(v9034)
  t720 = extract<31:24>(v9034)
  t721 = extract<23:16>(v9034)
  t722 = extract<15:8>(v9034)
  t723 = extract<63:56>(v9047)
  t724 = extract<55:48>(v9047)
  t725 = extract<47:40>(v9047)
  t726 = extract<39:32>(v9047)
  t727 = extract<31:24>(v9047)
  t728 = extract<23:16>(v9047)
  t729 = extract<15:8>(v9047)
  t730 = extract<63:56>(v8425)
  t731 = extract<55:48>(v8425)
  t732 = extract<47:40>(v8425)
  t733 = extract<39:32>(v8425)
  t734 = extract<31:24>(v8425)
  t735 = extract<23:16>(v8425)
  t736 = extract<15:8>(v8425)
  t737 = extract<63:56>(v8562)
  t738 = extract<55:48>(v8562)
  t739 = extract<47:40>(v8562)
  t740 = extract<39:32>(v8562)
  t741 = extract<31:24>(v8562)
  t742 = extract<23:16>(v8562)
  t743 = extract<15:8>(v8562)
  t744 = extract<63:56>(v9221)
  t745 = extract<55:48>(v9221)
  t746 = extract<47:40>(v9221)
  t747 = extract<39:32>(v9221)
  t748 = extract<31:24>(v9221)
  t749 = extract<23:16>(v9221)
  t750 = extract<15:8>(v9221)
  t751 = extract<63:56>(v9352)
  t752 = extract<55:48>(v9352)
  t753 = extract<47:40>(v9352)
  t754 = extract<39:32>(v9352)
  t755 = extract<31:24>(v9352)
  t756 = extract<23:16>(v9352)
  t757 = extract<15:8>(v9352)
  t758 = extract<63:56>(v9377)
  t759 = extract<55:48>(v9377)
  t760 = extract<47:40>(v9377)
  t761 = extract<39:32>(v9377)
  t762 = extract<31:24>(v9377)
  t763 = extract<23:16>(v9377)
  t764 = extract<15:8>(v9377)
  t765 = extract<63:56>(v9410)
  t766 = extract<55:48>(v9410)
  t767 = extract<47:40>(v9410)
  t768 = extract<39:32>(v9410)
  t769 = extract<31:24>(v9410)
  t770 = extract<23:16>(v9410)
  t771 = extract<15:8>(v9410)
  t772 = ((((v5020 == 1) ? 0x1 : 0x0) & ((v4825 == 1) ? 0x1 : 0x0)) & v2911)
  t773 = zext<?>(v9515)
  t774 = (extract<31:0>(v9519) & v9516)
  t775 = ((((v5547 == 1) ? 0x1 : 0x0) & ((v5352 == 1) ? 0x1 : 0x0)) & 0x1)
  t776 = zext<?>(v9573)
  t777 = (extract<31:0>(v9577) & v9574)
  t778 = extract<63:56>(v9655)
  t779 = extract<55:48>(v9655)
  t780 = extract<47:40>(v9655)
  t781 = extract<39:32>(v9655)
  t782 = extract<31:24>(v9655)
  t783 = extract<23:16>(v9655)
  t784 = extract<15:8>(v9655)
  t785 = extract<63:56>(v9663)
  t786 = extract<55:48>(v9663)
  t787 = extract<47:40>(v9663)
  t788 = extract<39:32>(v9663)
  t789 = extract<31:24>(v9663)
  t790 = extract<23:16>(v9663)
  t791 = extract<15:8>(v9663)
  t792 = extract<63:56>(v9826)
  t793 = extract<55:48>(v9826)
  t794 = extract<47:40>(v9826)
  t795 = extract<39:32>(v9826)
  t796 = extract<31:24>(v9826)
  t797 = extract<23:16>(v9826)
  t798 = extract<15:8>(v9826)
  t799 = extract<63:56>(v9873)
  t800 = extract<55:48>(v9873)
  t801 = extract<47:40>(v9873)
  t802 = extract<39:32>(v9873)
  t803 = extract<31:24>(v9873)
  t804 = extract<23:16>(v9873)
  t805 = extract<15:8>(v9873)
  t806 = concat(v9683, v9684, v9685, v9686, v9687, v9688, v9689, v9690, v9672, v9673, v9674, v9675, v9676, v9677, v9678, v9679)
  t807 = extract<7:0>(v10182)
  t808 = (0x2 * extract<7:0>(v10182))
  t809 = (0x3 * extract<7:0>(v10182))
  t810 = (0x4 * extract<7:0>(v10182))
  t811 = (0x5 * extract<7:0>(v10182))
  t812 = (0x6 * extract<7:0>(v10182))
  t813 = (0x7 * extract<7:0>(v10182))
  t814 = (0x8 * extract<7:0>(v10182))
  t815 = (0x9 * extract<7:0>(v10182))
  t816 = (0xa * extract<7:0>(v10182))
  t817 = (0xb * extract<7:0>(v10182))
  t818 = (0xc * extract<7:0>(v10182))
  t819 = (0xd * extract<7:0>(v10182))
  t820 = (0xe * extract<7:0>(v10182))
  t821 = (0xf * extract<7:0>(v10182))
  t822 = (0x10 * extract<7:0>(v10182))
  t823 = (0x11 * extract<7:0>(v10182))
  t824 = (0x12 * extract<7:0>(v10182))
  t825 = (0x13 * extract<7:0>(v10182))
  t826 = (0x14 * extract<7:0>(v10182))
  t827 = (0x15 * extract<7:0>(v10182))
  t828 = (0x16 * extract<7:0>(v10182))
  t829 = (0x17 * extract<7:0>(v10182))
  t830 = (0x18 * extract<7:0>(v10182))
  t831 = (0x19 * extract<7:0>(v10182))
  t832 = (0x1a * extract<7:0>(v10182))
  t833 = (0x1b * extract<7:0>(v10182))
  t834 = (0x1c * extract<7:0>(v10182))
  t835 = (0x1d * extract<7:0>(v10182))
  t836 = (0x1e * extract<7:0>(v10182))
  t837 = (0x1f * extract<7:0>(v10182))
  t838 = (0x20 * extract<7:0>(v10182))
  t839 = (0x21 * extract<7:0>(v10182))
  t840 = (0x22 * extract<7:0>(v10182))
  t841 = (0x23 * extract<7:0>(v10182))
  t842 = (0x24 * extract<7:0>(v10182))
  t843 = (0x25 * extract<7:0>(v10182))
  t844 = (0x26 * extract<7:0>(v10182))
  t845 = (0x27 * extract<7:0>(v10182))
  t846 = (0x28 * extract<7:0>(v10182))
  t847 = (0x29 * extract<7:0>(v10182))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a6be56: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142638b75: mov rbp, rsp
    rbp = v2770;

    // 0x142638b7f: mov r9, r12
    r9 = v2673;

    // 0x142638b82: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142638b8d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142638b96: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142638b9e: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x142638bba: mov rsi, r12
    rsi = v2833;

    // 0x142638bbd: sub rsi, rcx
    rsi = t1;

    // 0x142638bc0: mov rdx, rsi
    rdx = v2837;

    // 0x142638bc3: sub rdx, rax
    rdx = t2;

    // 0x142638bd0: add r8, rdx
    r8 = t3;

    // 0x142638c1b: or rdi, r14
    rdi = v2882;

    // 0x142638c1e: imul r8, rdi
    r8 = v2857;

    // 0x142638c22: add rax, rcx
    rax = t4;

    // 0x142638c25: add rax, r8
    rax = t5;

    // 0x142638c28: mov r10, r9
    r10 = v2792;

    // 0x142638c32: mov rdx, qword ptr [r9 + 0x30]
    rdx = v2050;

    // 0x142638c45: mov rdx, qword ptr [r9 + 0x50]
    rdx = v2054;

    // 0x142638c4d: mov rdx, qword ptr [r9 + 0x88]
    rdx = v2058;

    // 0x142638c5b: mov r13, qword ptr [r9 + 0xa8]
    r13 = v2315;

    // 0x142638c62: mov r11, qword ptr [r9 + 0xc0]
    r11 = v2390;

    // 0x142638c69: mov rdx, qword ptr [r9 + 0xe8]
    rdx = v2051;

    // 0x142638c77: mov rbx, qword ptr [r9 + 0xf0]
    rbx = v2406;

    // 0x142638c82: mov rdx, qword ptr [r9 + 0xf8]
    rdx = v2053;

    // 0x142638c89: mov r8, qword ptr [r9 + 0x100]
    r8 = v2055;

    // 0x142638c94: mov r8, qword ptr [r9 + 0x150]
    r8 = v2403;

    // 0x142638c9b: mov r9, qword ptr [r9 + 0x158]
    r9 = v2059;

    // 0x142638cc5: mov r9, qword ptr [r10 + 0x170]
    r9 = v2049;

    // 0x142638cee: mov r8, rsi
    r8 = v2837;

    // 0x142638cf1: sub r8, rax
    r8 = t6;

    // 0x142638cfe: add r9, r8
    r9 = t7;

    // 0x142638d01: imul r9, rdi
    r9 = v3169;

    // 0x142638d05: add rax, rcx
    rax = t8;

    // 0x142638d08: add rax, r9
    rax = t9;

    // 0x142638d26: mov r8, rsi
    r8 = v2837;

    // 0x142638d29: sub r8, rax
    r8 = t10;

    // 0x142638d36: add r9, r8
    r9 = t11;

    // 0x142638d39: add rax, rcx
    rax = t12;

    // 0x142638d3c: imul r9, rdi
    r9 = v3231;

    // 0x142638d40: add r9, rax
    r9 = t13;

    // 0x142638da4: mov r9, rsi
    r9 = v2837;

    // 0x142638da7: sub r9, r8
    r9 = t14;

    // 0x142638db4: add r10, r9
    r10 = t15;

    // 0x142638db7: imul r10, rdi
    r10 = v3374;

    // 0x142638dbb: add r8, rcx
    r8 = t16;

    // 0x142638dbe: add r8, r10
    r8 = t17;

    // 0x142638deb: sub rsi, r8
    rsi = t18;

    // 0x142638df8: add r9, rsi
    r9 = t19;

    // 0x142638dfb: imul r9, rdi
    r9 = v3447;

    // 0x142638e12: mov r10, rdi
    r10 = v3476;

    // 0x142638e1f: imul rdi, rcx
    rdi = t20;

    // 0x142638e37: add rsi, rdi
    rsi = t21;

    // 0x142638e3a: sub rsi, r8
    rsi = t22;

    // 0x142638e3d: sub rsi, r9
    rsi = t23;

    // 0x142638e4a: add rdi, rsi
    rdi = t24;

    // 0x142638e4d: add r8, rcx
    r8 = t25;

    // 0x142638e50: mov rbx, rcx
    rbx = v2820;

    // 0x142638e5a: add r8, r9
    r8 = t26;

    // 0x142638e61: add r8, rdi
    r8 = v3561;

    // 0x142638eac: add rdi, r9
    rdi = v3646;

    // 0x142638eca: mov rdi, r11
    rdi = v3038;

    // 0x142638efb: mov rcx, qword ptr [r8 + r12]
    rcx = v3658;

    // 0x142638f03: sub rdx, r12
    rdx = t27;

    // 0x142638f06: imul rdx, r14
    rdx = v3761;

    // 0x142638f0a: add r12, rdx
    r12 = t28;

    // 0x142638f0d: sub rsi, rdx
    rsi = t29;

    // 0x142638f1a: add rdx, rsi
    rdx = t30;

    // 0x142638f39: mov rdx, rbx
    rdx = v3548;

    // 0x142638f3c: mov rsi, r13
    rsi = v3036;

    // 0x142638f3f: sub rdx, r13
    rdx = t31;

    // 0x142638f42: add rdx, rcx
    rdx = t32;

    // 0x142638f52: sub rdx, rcx
    rdx = t33;

    // 0x142638f5f: add r8, rdx
    r8 = t34;

    // 0x142638f62: mov r13, qword ptr [rbp - 0xf0]
    r13 = v2901;

    // 0x142638f69: imul r8, r13
    r8 = v3864;

    // 0x142638f6d: add r8, rcx
    r8 = t35;

    // 0x142638f7d: sub rcx, r8
    rcx = t36;

    // 0x142638f8a: add rdx, rcx
    rdx = t37;

    // 0x142638fa2: mov r9, rsi
    r9 = v3827;

    // 0x142638fb9: mov rsi, rbx
    rsi = v3915;

    // 0x142638fbc: sub rsi, r8
    rsi = t38;

    // 0x142638fbf: add rsi, rcx
    rsi = t39;

    // 0x142638fc2: imul rdx, r14
    rdx = v3905;

    // 0x142638fcd: sub rsi, rdx
    rsi = t40;

    // 0x142638fda: add rcx, rsi
    rcx = t41;

    // 0x142638fdd: add r8, r9
    r8 = t42;

    // 0x142638fe0: add r8, rdx
    r8 = t43;

    // 0x142638fee: add r8, rcx
    r8 = v4011;

    // 0x142639009: sub rax, rdx
    rax = t44;

    // 0x142639016: add rcx, rax
    rcx = t45;

    // 0x142639019: imul rcx, r13
    rcx = v4074;

    // 0x14263901d: mov rax, rdi
    rax = v3803;

    // 0x142639023: sub rax, rcx
    rax = t46;

    // 0x142639030: add rdi, rax
    rdi = t47;

    // 0x142639040: add rsi, rcx
    rsi = t48;

    // 0x142639043: sub rax, rsi
    rax = t49;

    // 0x142639046: imul rdi, r14
    rdi = v4106;

    // 0x14263904a: sub rax, rdi
    rax = t50;

    // 0x142639057: add rsi, rax
    rsi = t51;

    // 0x14263905a: add rcx, rdx
    rcx = t52;

    // 0x14263905d: add rcx, rdi
    rcx = t53;

    // 0x14263906a: add rax, rcx
    rax = t54;

    // 0x142639071: add rax, rsi
    rax = v4179;

    // 0x142639085: mov r10, qword ptr [rbp - 0x50]
    r10 = v3053;

    // 0x142639089: mov rdi, r10
    rdi = v4212;

    // 0x14263908c: xor rdi, rsi
    rdi = v4210;

    // 0x142639093: mov rdx, rdi
    rdx = v4223;

    // 0x1426390a1: mov r8, rdi
    r8 = v4223;

    // 0x1426390ab: shr r8, cl
    r8 = v4257;

    // 0x1426390bf: mov r9, r10
    r9 = v4212;

    // 0x1426390c2: xor r9, rsi
    r9 = v4284;

    // 0x1426390c9: mov rdx, r9
    rdx = v4295;

    // 0x1426390d0: mov rdi, r9
    rdi = v4295;

    // 0x1426390fe: mov r9, r10
    r9 = v4212;

    // 0x142639101: mov rsi, r10
    rsi = v4212;

    // 0x142639104: xor r9, r8
    r9 = v4356;

    // 0x14263910b: mov rdx, r9
    rdx = v4369;

    // 0x142639112: mov r10, r9
    r10 = v4369;

    // 0x14263911c: shr r10, cl
    r10 = v4386;

    // 0x142639140: mov r10, rsi
    r10 = v4360;

    // 0x142639143: xor r10, r9
    r10 = v4429;

    // 0x14263914a: mov rdx, r10
    rdx = v4440;

    // 0x142639151: mov r11, r10
    r11 = v4440;

    // 0x142639187: mov r9, rsi
    r9 = v4360;

    // 0x14263918a: xor r9, r8
    r9 = v4516;

    // 0x142639191: mov rdx, r9
    rdx = v4527;

    // 0x142639198: mov r10, r9
    r10 = v4527;

    // 0x1426391c1: mov r11, rcx
    r11 = v4595;

    // 0x1426391ce: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3010;

    // 0x1426391d2: mov r9, rsi
    r9 = v4601;

    // 0x1426391d5: xor r9, r8
    r9 = t55;

    // 0x1426391d8: imul r9, r8
    r9 = t56;

    // 0x1426391dc: mov rdx, r9
    rdx = v4612;

    // 0x1426391df: shr rdx, 0x3c
    rdx = t57;

    // 0x1426391ea: mov rdi, r9
    rdi = v4612;

    // 0x1426391ef: shr rdi, cl
    rdi = t58;

    // 0x1426391f2: mov ecx, edx
    rcx = t59;

    // 0x1426391f4: shr rdi, cl
    rdi = t60;

    // 0x1426391fe: xor rdi, r9
    rdi = t61;

    // 0x142639201: imul rdi, r8
    rdi = t62;

    // 0x14263920f: mov r9, rsi
    r9 = v4601;

    // 0x142639212: xor r9, r8
    r9 = t63;

    // 0x142639215: imul r9, r8
    r9 = t64;

    // 0x142639219: mov rdx, r9
    rdx = v4703;

    // 0x14263921c: shr rdx, 0x3c
    rdx = t65;

    // 0x142639220: mov r10, r9
    r10 = v4703;

    // 0x142639225: shr r10, cl
    r10 = t66;

    // 0x142639228: mov ecx, edx
    rcx = t67;

    // 0x14263922a: shr r10, cl
    r10 = t68;

    // 0x14263922d: xor r10, r9
    r10 = t69;

    // 0x142639230: imul r10, r8
    r10 = t70;

    // 0x142639259: sub r8, r12
    r8 = v4796;

    // 0x14263925c: imul r8, rcx
    r8 = v4798;

    // 0x142639260: xor r10, rdi
    r10 = t71;

    // 0x142639270: sete r14b
    r14 = t72;

    // 0x142639282: mov r10, rsi
    r10 = v4601;

    // 0x142639285: xor r10, r9
    r10 = t73;

    // 0x142639288: imul r10, r9
    r10 = t74;

    // 0x14263928c: mov rdx, r10
    rdx = v4844;

    // 0x14263928f: shr rdx, 0x3c
    rdx = t75;

    // 0x142639293: mov r11, r10
    r11 = v4844;

    // 0x142639298: shr r11, cl
    r11 = t76;

    // 0x14263929b: mov ecx, edx
    rcx = t77;

    // 0x14263929d: shr r11, cl
    r11 = t78;

    // 0x1426392a0: xor r11, r10
    r11 = t79;

    // 0x1426392a3: imul r11, r9
    r11 = t80;

    // 0x1426392a7: xor r11, rdi
    r11 = t81;

    // 0x1426392b9: sete dl
    rdx = t82;

    // 0x1426392bc: mov r15, rdx
    r15 = v4913;

    // 0x1426392d0: mov r10, rsi
    r10 = v4601;

    // 0x1426392d3: xor r10, r9
    r10 = t83;

    // 0x1426392d6: imul r10, r9
    r10 = t84;

    // 0x1426392da: mov rdx, r10
    rdx = v4939;

    // 0x1426392dd: shr rdx, 0x3c
    rdx = t85;

    // 0x1426392e1: mov r11, r10
    r11 = v4939;

    // 0x1426392e6: shr r11, cl
    r11 = t86;

    // 0x1426392e9: mov ecx, edx
    rcx = t87;

    // 0x1426392eb: shr r11, cl
    r11 = t88;

    // 0x1426392ee: xor r11, r10
    r11 = t89;

    // 0x1426392f1: imul r11, r9
    r11 = t90;

    // 0x1426392f5: and r14b, r15b
    r14 = t91;

    // 0x1426392f8: and r14b, r13b
    r14 = t92;

    // 0x1426392fb: xor r11, rdi
    r11 = t93;

    // 0x14263930d: sete dl
    rdx = t94;

    // 0x142639310: mov r15d, edx
    r15 = t95;

    // 0x142639323: xor rsi, r9
    rsi = t96;

    // 0x142639326: imul rsi, r9
    rsi = t97;

    // 0x14263932a: mov rdx, rsi
    rdx = v5043;

    // 0x14263932d: shr rdx, 0x3c
    rdx = t98;

    // 0x142639331: mov r11, rsi
    r11 = v5043;

    // 0x142639336: shr r11, cl
    r11 = t99;

    // 0x142639339: mov ecx, edx
    rcx = t100;

    // 0x14263933b: shr r11, cl
    r11 = t101;

    // 0x14263933e: xor r11, rsi
    r11 = t102;

    // 0x142639341: imul r11, r9
    r11 = t103;

    // 0x142639345: xor r11, rdi
    r11 = t104;

    // 0x142639348: add r8, r12
    r8 = v4806;

    // 0x14263934b: sub r11, r8
    r11 = t105;

    // 0x142639358: add rcx, r11
    rcx = t106;

    // 0x14263935b: movzx eax, r14b
    rax = t107;

    // 0x14263935f: and eax, r15d
    rax = t108;

    // 0x142639366: imul rcx, rax
    rcx = t109;

    // 0x14263936a: add rcx, r8
    rcx = t110;

    // 0x14263936d: mov rbx, rcx
    rbx = v5148;

    // 0x14263937a: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3023;

    // 0x142639381: mov r9, r11
    r9 = v5160;

    // 0x142639384: xor r9, rdi
    r9 = t111;

    // 0x142639387: imul r9, rdi
    r9 = t112;

    // 0x14263938b: mov rdx, r9
    rdx = v5171;

    // 0x14263938e: shr rdx, 0x3c
    rdx = t113;

    // 0x142639392: mov r12, qword ptr [rbp - 0x38]
    r12 = v2822;

    // 0x14263939d: mov r8, r9
    r8 = v5171;

    // 0x1426393a2: shr r8, cl
    r8 = t114;

    // 0x1426393a5: mov ecx, edx
    rcx = t115;

    // 0x1426393a7: shr r8, cl
    r8 = t116;

    // 0x1426393aa: xor r8, r9
    r8 = t117;

    // 0x1426393b7: mov r10, r11
    r10 = v5160;

    // 0x1426393ba: mov r15, r11
    r15 = v5160;

    // 0x1426393bd: xor r10, r9
    r10 = t118;

    // 0x1426393c0: imul r10, r9
    r10 = t119;

    // 0x1426393c4: mov rdx, r10
    rdx = v5244;

    // 0x1426393c7: shr rdx, 0x3c
    rdx = t120;

    // 0x1426393cb: mov r11, r10
    r11 = v5244;

    // 0x1426393d0: shr r11, cl
    r11 = t121;

    // 0x1426393d3: mov ecx, edx
    rcx = t122;

    // 0x1426393d5: shr r11, cl
    r11 = t123;

    // 0x1426393d8: imul r8, rdi
    r8 = t124;

    // 0x1426393dc: xor r11, r10
    r11 = t125;

    // 0x1426393df: imul r11, r9
    r11 = t126;

    // 0x1426393e6: mov rsi, r12
    rsi = v5184;

    // 0x1426393e9: mov r14, qword ptr [rbp - 0xd8]
    r14 = v2882;

    // 0x1426393fd: sub rdx, rbx
    rdx = t127;

    // 0x142639400: mov r13, rbx
    r13 = v5156;

    // 0x14263940d: imul rdx, rcx
    rdx = v5308;

    // 0x142639411: mov rdi, rdx
    rdi = v5331;

    // 0x142639414: xor r11, r8
    r11 = t128;

    // 0x142639424: sete bl
    rbx = t129;

    // 0x142639434: mov r10, r15
    r10 = v5235;

    // 0x142639437: xor r10, r9
    r10 = t130;

    // 0x14263943a: imul r10, r9
    r10 = t131;

    // 0x14263943e: mov rdx, r10
    rdx = v5371;

    // 0x142639441: shr rdx, 0x3c
    rdx = t132;

    // 0x142639445: mov r11, r10
    r11 = v5371;

    // 0x14263944a: shr r11, cl
    r11 = t133;

    // 0x14263944d: mov ecx, edx
    rcx = t134;

    // 0x14263944f: shr r11, cl
    r11 = t135;

    // 0x142639452: xor r11, r10
    r11 = t136;

    // 0x142639455: imul r11, r9
    r11 = t137;

    // 0x142639459: xor r11, r8
    r11 = t138;

    // 0x14263946b: sete dl
    rdx = t139;

    // 0x14263946e: mov r12, rdx
    r12 = v5440;

    // 0x142639482: mov r10, r15
    r10 = v5235;

    // 0x142639485: xor r10, r9
    r10 = t140;

    // 0x142639488: imul r10, r9
    r10 = t141;

    // 0x14263948c: mov rdx, r10
    rdx = v5466;

    // 0x14263948f: shr rdx, 0x3c
    rdx = t142;

    // 0x142639493: mov r11, r10
    r11 = v5466;

    // 0x142639498: shr r11, cl
    r11 = t143;

    // 0x14263949b: mov ecx, edx
    rcx = t144;

    // 0x14263949d: shr r11, cl
    r11 = t145;

    // 0x1426394a0: xor r11, r10
    r11 = t146;

    // 0x1426394a3: imul r11, r9
    r11 = t147;

    // 0x1426394a7: and bl, r12b
    rbx = t148;

    // 0x1426394aa: and bl, r14b
    rbx = t149;

    // 0x1426394ad: xor r11, r8
    r11 = t150;

    // 0x1426394bf: sete dl
    rdx = t151;

    // 0x1426394c2: mov r12d, edx
    r12 = t152;

    // 0x1426394d5: mov r10, r15
    r10 = v5235;

    // 0x1426394d8: xor r10, r9
    r10 = t153;

    // 0x1426394db: imul r10, r9
    r10 = t154;

    // 0x1426394df: mov rdx, r10
    rdx = v5572;

    // 0x1426394e2: shr rdx, 0x3c
    rdx = t155;

    // 0x1426394e6: mov r11, r10
    r11 = v5572;

    // 0x1426394eb: shr r11, cl
    r11 = t156;

    // 0x1426394ee: mov ecx, edx
    rcx = t157;

    // 0x1426394f0: shr r11, cl
    r11 = t158;

    // 0x1426394f3: xor r11, r10
    r11 = t159;

    // 0x1426394f6: imul r11, r9
    r11 = t160;

    // 0x1426394fa: xor r11, r8
    r11 = t161;

    // 0x142639504: mov r9, r11
    r9 = v5617;

    // 0x142639507: sub r9, r13
    r9 = t162;

    // 0x14263950e: sub r9, rdi
    r9 = t163;

    // 0x14263951f: mov r15, qword ptr [rbp - 0x78]
    r15 = v3748;

    // 0x142639523: mov r11, r15
    r11 = v5677;

    // 0x14263952d: mov rdx, r11
    rdx = v5688;

    // 0x14263953a: mov r14, r11
    r14 = v5688;

    // 0x142639551: add r8, r9
    r8 = t164;

    // 0x142639565: mov r11, r15
    r11 = v5677;

    // 0x14263956f: mov rdx, r11
    rdx = v5770;

    // 0x142639576: mov r10, r11
    r10 = v5770;

    // 0x14263958a: movzx ecx, bl
    rcx = t165;

    // 0x14263958d: and ecx, r12d
    rcx = t166;

    // 0x142639597: imul r8, rcx
    r8 = t167;

    // 0x14263959b: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3478;

    // 0x1426395a8: lea r9, [rdi + r8]
    r9 = t168;

    // 0x1426395ac: add r9, r13
    r9 = t169;

    // 0x1426395b9: sub r11, r9
    r11 = t170;

    // 0x1426395df: mov r13, rdx
    r13 = v5913;

    // 0x1426395f3: mov r14, r15
    r14 = v5677;

    // 0x1426395f6: mov rdi, r15
    rdi = v5677;

    // 0x142639600: mov rdx, r14
    rdx = v5941;

    // 0x142639607: mov r15, r14
    r15 = v5941;

    // 0x14263963d: mov r14, rdi
    r14 = v5932;

    // 0x142639647: mov rdx, r14
    rdx = v6019;

    // 0x14263964e: mov r15, r14
    r15 = v6019;

    // 0x142639699: mov rdx, rdi
    rdx = v6123;

    // 0x1426396a0: mov r12, rdi
    r12 = v6123;

    // 0x1426396b7: sub r12, qword ptr [rbp - 0x30]
    r12 = t171;

    // 0x1426396bb: sub r12, qword ptr [rbp - 0x10]
    r12 = t172;

    // 0x1426396bf: sub r12, r8
    r12 = t173;

    // 0x1426396c2: sub r12, r11
    r12 = v6190;

    // 0x1426396cf: add rax, r12
    rax = t174;

    // 0x1426396d2: add r9, qword ptr [rbp - 0x108]
    r9 = t175;

    // 0x1426396d9: add r9, r11
    r9 = v6216;

    // 0x1426396e6: add rcx, r9
    rcx = t176;

    // 0x1426396f6: add rcx, rax
    rcx = v6234;

    // 0x142639705: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3053;

    // 0x142639709: mov r14, rbx
    r14 = v6287;

    // 0x14263972c: mov rsi, r10
    rsi = v6334;

    // 0x14263973e: add rsi, rcx
    rsi = v6347;

    // 0x142639741: mov rcx, rsi
    rcx = v6362;

    // 0x142639744: add rsi, rax
    rsi = v6327;

    // 0x14263977a: mov rcx, r9
    rcx = v6400;

    // 0x142639781: mov rdi, rsi
    rdi = v6372;

    // 0x142639849: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6312;

    // 0x142639851: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3053;

    // 0x142639867: mov r10, r9
    r10 = v6400;

    // 0x142639870: mov r11, qword ptr [rbp - 0x58]
    r11 = v6382;

    // 0x14263988e: mov rdx, r10
    rdx = v6877;

    // 0x1426398f1: mov rdi, rdx
    rdi = v6939;

    // 0x142639948: or rdx, r9
    rdx = v7160;

    // 0x14263994b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2807;

    // 0x14263994f: sub rdi, rdx
    rdi = t177;

    // 0x142639952: mov rax, rdi
    rax = v7187;

    // 0x14263995a: add rdx, rax
    rdx = v7178;

    // 0x14263997f: imul rsi, qword ptr [rbp - 0x48]
    rsi = v7225;

    // 0x142639984: add rax, rsi
    rax = v7233;

    // 0x142639987: mov r11, qword ptr [rbp - 0x38]
    r11 = v2822;

    // 0x142639994: mov r9, qword ptr [rbp - 0x78]
    r9 = v3748;

    // 0x14263999b: sub rdi, rax
    rdi = t178;

    // 0x14263999e: mov r8, qword ptr [rbp - 0x28]
    r8 = v3068;

    // 0x1426399a2: sub r8, rdx
    r8 = t179;

    // 0x1426399ac: sub r8, rsi
    r8 = t180;

    // 0x1426399b2: mov rcx, rdi
    rcx = v7273;

    // 0x1426399b5: mov r12, qword ptr [rbp - 0x70]
    r12 = v5126;

    // 0x1426399b9: imul rcx, r12
    rcx = t181;

    // 0x1426399bd: add rax, rcx
    rax = t182;

    // 0x1426399c0: sub r8, rcx
    r8 = t183;

    // 0x1426399c3: sub r9, rcx
    r9 = t184;

    // 0x1426399c6: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5819;

    // 0x1426399cd: or rcx, qword ptr [rbp - 0xf8]
    rcx = t185;

    // 0x1426399d8: imul r8, rcx
    r8 = t186;

    // 0x1426399dc: add rax, r8
    rax = t187;

    // 0x1426399df: sub r9, r8
    r9 = t188;

    // 0x1426399e2: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6244;

    // 0x1426399e6: or rcx, qword ptr [rbp - 0xe8]
    rcx = v5872;

    // 0x1426399f5: add r9, rax
    r9 = v7373;

    // 0x1426399ff: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3023;

    // 0x142639a06: mov eax, r10d
    rax = t189;

    // 0x142639a0e: and eax, edx
    rax = t190;

    // 0x142639a10: mov ecx, r10d
    rcx = t191;

    // 0x142639a13: and ecx, 0x3d5c7
    rcx = t192;

    // 0x142639a19: add ecx, ecx
    rcx = t193;

    // 0x142639a1b: lea esi, [r10 + 0x13d5c7]
    rsi = t194;

    // 0x142639a22: and esi, edx
    rsi = t195;

    // 0x142639a24: neg ecx
    rcx = t196;

    // 0x142639a26: add ecx, r10d
    rcx = t197;

    // 0x142639a29: add ecx, 0x13d5c7
    rcx = t198;

    // 0x142639a2f: and ecx, edx
    rcx = t199;

    // 0x142639a31: mov r13, r10
    r13 = v7432;

    // 0x142639a34: shr r13, 0x15
    r13 = t200;

    // 0x142639a38: mov r8d, r13d
    r8 = t201;

    // 0x142639a3b: and r8d, edx
    r8 = t202;

    // 0x142639a3e: mov r14, r10
    r14 = v7432;

    // 0x142639a41: shr r14, 0x14
    r14 = t203;

    // 0x142639a45: and r14d, 0x106fdb
    r14 = t204;

    // 0x142639a50: seta dl
    rdx = t205;

    // 0x142639a55: adc r13d, 0x1837ed
    r13 = t206;

    // 0x142639a5c: mov eax, r13d
    rax = t206;

    // 0x142639a5f: sub eax, r14d
    rax = t207;

    // 0x142639a62: sub eax, edx
    rax = t208;

    // 0x142639a64: mov r9d, eax
    r9 = t208;

    // 0x142639a67: shl rax, 0x15
    rax = t209;

    // 0x142639a6b: or rcx, rax
    rcx = t210;

    // 0x142639a73: and r9d, eax
    r9 = t211;

    // 0x142639a76: mov r15, r10
    r15 = v7432;

    // 0x142639a79: shr r15, 0x2a
    r15 = t212;

    // 0x142639a7d: mov ebx, r15d
    rbx = t213;

    // 0x142639a80: and ebx, eax
    rbx = t214;

    // 0x142639a82: mov rsi, r10
    rsi = v7432;

    // 0x142639a85: shr rsi, 0x29
    rsi = t215;

    // 0x142639a89: and esi, 0xf9445
    rsi = t216;

    // 0x142639a8f: and r13d, eax
    r13 = t217;

    // 0x142639a97: seta dil
    rdi = t218;

    // 0x142639a9b: add r14d, edx
    r14 = t219;

    // 0x142639a9e: neg r14d
    r14 = t220;

    // 0x142639aaa: sete al
    rax = t221;

    // 0x142639aad: mov r14d, eax
    r14 = t222;

    // 0x142639ab0: and r14d, edx
    r14 = t223;

    // 0x142639ab3: or r14d, edi
    r14 = t224;

    // 0x142639ab9: adc r15d, 0x7ca22
    r15 = t225;

    // 0x142639aca: and rcx, r8
    rcx = t226;

    // 0x142639acd: mov r8d, r15d
    r8 = t225;

    // 0x142639ad0: sub r8d, esi
    r8 = t227;

    // 0x142639ad3: sub r8d, r14d
    r8 = t228;

    // 0x142639ad6: mov r9d, r8d
    r9 = t228;

    // 0x142639ad9: shl r8, 0x2a
    r8 = t229;

    // 0x142639add: or rcx, r8
    rcx = t230;

    // 0x142639ae6: and r9d, r13d
    r9 = t231;

    // 0x142639ae9: mov r8, r10
    r8 = v7432;

    // 0x142639aec: shr r8, 0x3f
    r8 = t232;

    // 0x142639af0: xor r8d, r11d
    r8 = t233;

    // 0x142639af3: and r15d, r13d
    r15 = t234;

    // 0x142639af9: seta bl
    rbx = t235;

    // 0x142639afc: xor bl, r8b
    rbx = t236;

    // 0x142639b02: seta r8b
    r8 = t237;

    // 0x142639b06: and al, dl
    rax = t238;

    // 0x142639b08: or dil, al
    rdi = t239;

    // 0x142639b0b: add r14d, esi
    r14 = t240;

    // 0x142639b0e: neg r14d
    r14 = t241;

    // 0x142639b18: sete al
    rax = t242;

    // 0x142639b1b: and al, dil
    rax = t243;

    // 0x142639b1e: or al, r8b
    rax = t244;

    // 0x142639b21: xor al, bl
    rax = t245;

    // 0x142639b23: movzx eax, al
    rax = t246;

    // 0x142639b26: shl rax, 0x3f
    rax = t247;

    // 0x142639b2a: btr rcx, 0x3f
    rcx = t248;

    // 0x142639b2f: or rcx, rax
    rcx = t249;

    // 0x142639b32: mov r9, qword ptr [rbp - 0x68]
    r9 = v2984;

    // 0x142639b36: sub r9, rcx
    r9 = t250;

    // 0x142639b39: mov rax, qword ptr [rbp - 0x40]
    rax = v4663;

    // 0x142639b41: add rcx, rax
    rcx = v7945;

    // 0x142639b4e: sub rdi, rcx
    rdi = t251;

    // 0x142639b51: imul rdi, qword ptr [rbp - 0x48]
    rdi = v7978;

    // 0x142639b56: add rax, rdi
    rax = v7986;

    // 0x142639b59: sub r9, rax
    r9 = t252;

    // 0x142639b5c: mov rax, qword ptr [rbp - 0x18]
    rax = v7351;

    // 0x142639b60: or rax, r12
    rax = t253;

    // 0x142639b67: imul r9, rax
    r9 = t254;

    // 0x142639b6b: lea r11, [rcx + rdi]
    r11 = t255;

    // 0x142639b6f: add r11, r9
    r11 = t256;

    // 0x142639b78: mov eax, r10d
    rax = t257;

    // 0x142639b7b: and eax, r12d
    rax = t258;

    // 0x142639b7e: mov edx, r10d
    rdx = t259;

    // 0x142639b81: and edx, 0x24414c
    rdx = t260;

    // 0x142639b87: add edx, edx
    rdx = t261;

    // 0x142639b89: lea r8d, [r10 + 0x124414c]
    r8 = t262;

    // 0x142639b90: and r8d, r12d
    r8 = t263;

    // 0x142639b93: neg edx
    rdx = t264;

    // 0x142639b95: lea r13d, [r10 + rdx]
    r13 = t265;

    // 0x142639b99: add r13d, 0x124414c
    r13 = t266;

    // 0x142639ba0: and r13d, r12d
    r13 = t267;

    // 0x142639ba3: mov rdx, r10
    rdx = v7432;

    // 0x142639ba6: shr rdx, 0x19
    rdx = t268;

    // 0x142639baa: mov r15d, edx
    r15 = t269;

    // 0x142639bad: and r15d, r12d
    r15 = t270;

    // 0x142639bb0: mov rbx, r10
    rbx = v7432;

    // 0x142639bb3: shr rbx, 0x18
    rbx = t271;

    // 0x142639bb7: and ebx, 0x18e8bdf
    rbx = t272;

    // 0x142639bc3: seta r14b
    r14 = t273;

    // 0x142639bca: adc edx, 0x1c745ef
    rdx = t274;

    // 0x142639bd0: mov r8d, edx
    r8 = t274;

    // 0x142639bd3: sub r8d, ebx
    r8 = t275;

    // 0x142639bd6: sub r8d, r14d
    r8 = t276;

    // 0x142639bd9: mov esi, r8d
    rsi = t276;

    // 0x142639bdc: shl r8, 0x19
    r8 = t277;

    // 0x142639be0: or r13, r8
    r13 = t278;

    // 0x142639be3: and esi, r12d
    rsi = t279;

    // 0x142639be6: mov r8, r10
    r8 = v7432;

    // 0x142639be9: shr r8, 0x32
    r8 = t280;

    // 0x142639bed: shr r10, 0x31
    r10 = t281;

    // 0x142639bf1: and r10d, 0x1cd
    r10 = t282;

    // 0x142639bf8: and edx, r12d
    rdx = t283;

    // 0x142639bfb: add ebx, r14d
    rbx = t284;

    // 0x142639bfe: neg ebx
    rbx = t285;

    // 0x142639c08: sete al
    rax = t286;

    // 0x142639c0b: and eax, r14d
    rax = t287;

    // 0x142639c12: seta bl
    rbx = t288;

    // 0x142639c15: or ebx, eax
    rbx = t289;

    // 0x142639c17: add ebx, r10d
    rbx = t290;

    // 0x142639c1d: adc r8w, 0
    r8 = t291;

    // 0x142639c22: sub r8d, ebx
    r8 = t292;

    // 0x142639c25: add r8d, 0xe6
    r8 = t293;

    // 0x142639c2c: shl r8, 0x32
    r8 = t294;

    // 0x142639c3a: and r13, rax
    r13 = t295;

    // 0x142639c3d: or r13, r8
    r13 = t296;

    // 0x142639c40: mov r10, r13
    r10 = v8386;

    // 0x142639c43: sub r10, rcx
    r10 = t297;

    // 0x142639c46: sub r10, rdi
    r10 = t298;

    // 0x142639c49: sub r10, r9
    r10 = t299;

    // 0x142639c4c: mov r8, qword ptr [rbp - 0x28]
    r8 = v7391;

    // 0x142639c54: add r10, r11
    r10 = v8032;

    // 0x142639c61: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2822;

    // 0x142639c68: mov rcx, qword ptr [rbp - 0x170]
    rcx = v2997;

    // 0x142639c83: add rdi, rcx
    rdi = v8444;

    // 0x142639c86: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3010;

    // 0x142639c8a: mov rax, qword ptr [rbp - 0x160]
    rax = v3592;

    // 0x142639c91: sub rax, rcx
    rax = t300;

    // 0x142639c9e: add r9, rax
    r9 = t301;

    // 0x142639ca1: mov rax, qword ptr [rbp - 0x88]
    rax = v3915;

    // 0x142639cac: add rax, qword ptr [rbp - 0x150]
    rax = v3827;

    // 0x142639cba: mov r11, qword ptr [rbp - 0x10]
    r11 = v7080;

    // 0x142639ce2: add r9, rcx
    r9 = v8476;

    // 0x142639ce5: mov rax, rdx
    rax = v8435;

    // 0x142639cfb: mov rdx, qword ptr [rbp - 0x120]
    rdx = v6877;

    // 0x142639d5f: mov rdx, r11
    rdx = v8532;

    // 0x142639d62: btr rdx, 0x3f
    rdx = v8738;

    // 0x142639d71: mov rax, qword ptr [rbp - 0x48]
    rax = v4778;

    // 0x142639d75: or rax, qword ptr [rbp - 0x40]
    rax = v8768;

    // 0x142639d79: or rax, qword ptr [rbp - 0x70]
    rax = t302;

    // 0x142639d7d: or rax, qword ptr [rbp - 0x18]
    rax = t303;

    // 0x142639d81: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3040;

    // 0x142639d88: sub rcx, rdx
    rcx = t304;

    // 0x142639d8b: imul rcx, rax
    rcx = t305;

    // 0x142639d96: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3748;

    // 0x142639d9f: mov r8, rdx
    r8 = v8816;

    // 0x142639dd3: mov rsi, qword ptr [rbp - 0x168]
    rsi = v4034;

    // 0x142639dda: mov r14, qword ptr [rbp - 0x158]
    r14 = v4191;

    // 0x142639e27: mov r12, qword ptr [rbp - 0x128]
    r12 = v2792;

    // 0x142639e2e: mov rax, qword ptr [rbp - 0xc8]
    rax = v6266;

    // 0x142639e39: mov rax, qword ptr [rbp - 0x118]
    rax = v7413;

    // 0x142639e58: mov rax, qword ptr [rbp - 0x88]
    rax = v8504;

    // 0x142639e7d: mov rcx, rdx
    rcx = v8963;

    // 0x142639e91: or rcx, r14
    rcx = v9166;

    // 0x142639e94: mov rax, qword ptr [rbp - 0x10]
    rax = v8750;

    // 0x142639e9b: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8801;

    // 0x142639ea2: add rax, rdx
    rax = t306;

    // 0x142639ea5: sub rcx, rdx
    rcx = t307;

    // 0x142639ea8: mov r15, qword ptr [rbp - 0x28]
    r15 = v7391;

    // 0x142639eb0: add rcx, rax
    rcx = v9199;

    // 0x142639ec5: mov rdi, qword ptr [rbp - 0x178]
    rdi = v2820;

    // 0x142639ecc: imul rax, rdi
    rax = t308;

    // 0x142639eda: add rcx, rax
    rcx = t309;

    // 0x142639ee6: mov r9, qword ptr [rbp - 0x198]
    r9 = v2931;

    // 0x142639eed: or rdx, r9
    rdx = v9269;

    // 0x142639ef0: mov r11, qword ptr [rbp - 0x70]
    r11 = v5126;

    // 0x142639ef4: or rdx, r11
    rdx = v9278;

    // 0x142639ef7: or rdx, qword ptr [rbp - 0x18]
    rdx = t310;

    // 0x142639efb: mov r8, qword ptr [rbp - 0x50]
    r8 = v3053;

    // 0x142639eff: lea rsi, [rcx + r8]
    rsi = v9250;

    // 0x142639f03: imul rdx, rsi
    rdx = t311;

    // 0x142639f15: add rsi, rcx
    rsi = v9250;

    // 0x142639f22: imul rcx, rdi
    rcx = t312;

    // 0x142639f26: sub rsi, rdx
    rsi = t313;

    // 0x142639f29: add rdx, rcx
    rdx = t314;

    // 0x142639f36: add rcx, rdx
    rcx = t315;

    // 0x142639f3d: add rcx, rsi
    rcx = v9340;

    // 0x142639f48: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3482;

    // 0x142639f53: add rcx, rdi
    rcx = v9242;

    // 0x142639f5e: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3083;

    // 0x142639f65: sub r13, rcx
    r13 = t316;

    // 0x142639f6c: add r13, rcx
    r13 = v9396;

    // 0x142639f6f: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v3109;

    // 0x142639f87: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v3096;

    // 0x142639fb2: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3478;

    // 0x142639fbf: mov r14, qword ptr [rbp - 0x130]
    r14 = v5913;

    // 0x142639fc9: mov edx, dword ptr [rbp - 0xb8]
    rdx = t317;

    // 0x142639fcf: and dl, byte ptr [rbp - 4]
    rdx = t318;

    // 0x142639fd2: and dl, byte ptr [rbp - 0xf0]
    rdx = t319;

    // 0x142639fd8: movzx edx, dl
    rdx = t320;

    // 0x142639fdb: mov r10, qword ptr [rbp - 0x148]
    r10 = v4913;

    // 0x142639fe2: and r10d, edx
    r10 = t321;

    // 0x142639fe5: mov ebx, dword ptr [rbp - 0xb4]
    rbx = t322;

    // 0x142639feb: and bl, byte ptr [rbp - 2]
    rbx = t323;

    // 0x142639fee: mov r13, qword ptr [rbp - 0x38]
    r13 = v2822;

    // 0x142639ffa: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2882;

    // 0x14263a003: and bl, dil
    rbx = t324;

    // 0x14263a006: movzx edi, bl
    rdi = t325;

    // 0x14263a009: mov rbx, qword ptr [rbp - 0x138]
    rbx = v5440;

    // 0x14263a010: and ebx, edi
    rbx = t326;

    // 0x14263a01b: or rax, rsi
    rax = v9550;

    // 0x14263a01e: or rax, rdx
    rax = v9559;

    // 0x14263a021: or rax, r10
    rax = t327;

    // 0x14263a024: or rax, rbx
    rax = t328;

    // 0x14263a027: or rax, r14
    rax = v9624;

    // 0x14263a02a: imul r8, rax
    r8 = t329;

    // 0x14263a02e: mul rcx
    rax = t330;
    rdx = t331;

    // 0x14263a031: add rdx, r8
    rdx = t332;

    // 0x14263a034: add rax, qword ptr [rbp - 0x1b8]
    rax = t333;

    // 0x14263a03b: adc rdx, qword ptr [rbp - 0x1c0]
    rdx = t334;

    // 0x14263a05f: mov r8, qword ptr [rbp - 0x1c8]
    r8 = v3122;

    // 0x14263a066: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3010;

    // 0x14263a06a: sub r8, rdi
    r8 = t335;

    // 0x14263a077: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4663;

    // 0x14263a091: add rdi, rsi
    rdi = v9704;

    // 0x14263a094: sub rdx, rdi
    rdx = t336;

    // 0x14263a097: mov r9, rdi
    r9 = v9732;

    // 0x14263a0a4: add rdi, rdx
    rdi = t337;

    // 0x14263a0a7: mov r10, qword ptr [rbp - 0x48]
    r10 = v4778;

    // 0x14263a0ab: imul rdi, r10
    rdi = v9752;

    // 0x14263a0af: add rsi, rdi
    rsi = v9762;

    // 0x14263a0b2: sub r8, rsi
    r8 = t338;

    // 0x14263a0b5: mov rdx, r8
    rdx = v9774;

    // 0x14263a0b8: imul rdx, qword ptr [rbp - 0x68]
    rdx = t339;

    // 0x14263a0bd: add rdi, r9
    rdi = t340;

    // 0x14263a0c0: mov rsi, qword ptr [rbp - 0x188]
    rsi = v3803;

    // 0x14263a0c7: sub rsi, rdi
    rsi = t341;

    // 0x14263a0ca: sub rsi, rdx
    rsi = t342;

    // 0x14263a0d1: add rdi, rdx
    rdi = t343;

    // 0x14263a0d4: add rdi, rsi
    rdi = v9818;

    // 0x14263a0e9: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2794;

    // 0x14263a0f3: add rdx, qword ptr [rbp - 0x140]
    rdx = t344;

    // 0x14263a0fa: mov r9, qword ptr [rbp - 0xe0]
    r9 = v5819;

    // 0x14263a101: imul rdx, r9
    rdx = t345;

    // 0x14263a10f: add rsi, rdx
    rsi = t346;

    // 0x14263a14b: add rdx, rcx
    rdx = v9926;

    // 0x14263a14e: imul rdx, r10
    rdx = v9928;

    // 0x14263a162: imul rsi, r11
    rsi = t347;

    // 0x14263a166: sub rcx, rsi
    rcx = t348;

    // 0x14263a173: add rdi, rcx
    rdi = t349;

    // 0x14263a176: imul rdi, qword ptr [rbp - 0xf8]
    rdi = v9972;

    // 0x14263a17e: sub rcx, rdi
    rcx = t350;

    // 0x14263a18b: add r8, rcx
    r8 = t351;

    // 0x14263a18e: imul r8, r9
    r8 = t352;

    // 0x14263a192: sub rcx, r8
    rcx = t353;

    // 0x14263a19f: add r9, rcx
    r9 = t354;

    // 0x14263a1aa: sub rcx, r9
    rcx = v10006;

    // 0x14263a1b7: add r10, rcx
    r10 = t355;

    // 0x14263a1bf: add rax, qword ptr [rbp - 0x100]
    rax = v3038;

    // 0x14263a1c9: add rax, rsi
    rax = t356;

    // 0x14263a1cc: add rax, rdi
    rax = t357;

    // 0x14263a1cf: add rax, r8
    rax = t358;

    // 0x14263a1d2: add rax, r9
    rax = v10082;

    // 0x14263a1d5: add rax, r10
    rax = v10090;

    // 0x14263a1e2: add rcx, rax
    rcx = t359;

    // 0x14263a1e5: add rcx, qword ptr [rbp - 0xc8]
    rcx = t360;

    // 0x14263a1f3: pop rbp
    rbp = v2057;

    // 0x1403bd38a: mov rsp, r12
    rsp = v9032;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9047;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8425;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8468;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8562;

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
    r9 = v9221;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9352;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9377;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9410;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t361;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9826;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403bd39a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t362;
    *(uint8_t*)0x7fff001fee4e = t363;
    *(uint8_t*)0x7fff001fee4d = t364;
    *(uint8_t*)0x7fff001fee4c = t365;
    *(uint8_t*)0x7fff001fee4b = t366;
    *(uint8_t*)0x7fff001fee4a = t367;
    *(uint8_t*)0x7fff001fee49 = t368;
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
    *(uint8_t*)0x7fff001fee77 = t369;
    *(uint8_t*)0x7fff001fee76 = t370;
    *(uint8_t*)0x7fff001fee75 = t371;
    *(uint8_t*)0x7fff001fee74 = t372;
    *(uint8_t*)0x7fff001fee73 = t373;
    *(uint8_t*)0x7fff001fee72 = t374;
    *(uint8_t*)0x7fff001fee71 = t375;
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
    *(uint8_t*)0x7fff001fee97 = t376;
    *(uint8_t*)0x7fff001fee96 = t377;
    *(uint8_t*)0x7fff001fee95 = t378;
    *(uint8_t*)0x7fff001fee94 = t379;
    *(uint8_t*)0x7fff001fee93 = t380;
    *(uint8_t*)0x7fff001fee92 = t381;
    *(uint8_t*)0x7fff001fee91 = t382;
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
    *(uint8_t*)0x7fff001feecf = t383;
    *(uint8_t*)0x7fff001feece = t384;
    *(uint8_t*)0x7fff001feecd = t385;
    *(uint8_t*)0x7fff001feecc = t386;
    *(uint8_t*)0x7fff001feecb = t387;
    *(uint8_t*)0x7fff001feeca = t388;
    *(uint8_t*)0x7fff001feec9 = t389;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t390;
    *(uint8_t*)0x7fff001fee26 = t391;
    *(uint8_t*)0x7fff001fee25 = t392;
    *(uint8_t*)0x7fff001fee24 = t393;
    *(uint8_t*)0x7fff001fee23 = t394;
    *(uint8_t*)0x7fff001fee22 = t395;
    *(uint8_t*)0x7fff001fee21 = t396;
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
    *(uint8_t*)0x7fff001fef2f = t397;
    *(uint8_t*)0x7fff001fef2e = t398;
    *(uint8_t*)0x7fff001fef2d = t399;
    *(uint8_t*)0x7fff001fef2c = t400;
    *(uint8_t*)0x7fff001fef2b = t401;
    *(uint8_t*)0x7fff001fef2a = t402;
    *(uint8_t*)0x7fff001fef29 = t403;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t404;
    *(uint8_t*)0x7fff001fef3e = t405;
    *(uint8_t*)0x7fff001fef3d = t406;
    *(uint8_t*)0x7fff001fef3c = t407;
    *(uint8_t*)0x7fff001fef3b = t408;
    *(uint8_t*)0x7fff001fef3a = t409;
    *(uint8_t*)0x7fff001fef39 = t410;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t411;
    *(uint8_t*)0x7fff001fef46 = t412;
    *(uint8_t*)0x7fff001fef45 = t413;
    *(uint8_t*)0x7fff001fef44 = t414;
    *(uint8_t*)0x7fff001fef43 = t415;
    *(uint8_t*)0x7fff001fef42 = t416;
    *(uint8_t*)0x7fff001fef41 = t417;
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
    *(uint8_t*)0x7fff001fef67 = t418;
    *(uint8_t*)0x7fff001fef66 = t419;
    *(uint8_t*)0x7fff001fef65 = t420;
    *(uint8_t*)0x7fff001fef64 = t421;
    *(uint8_t*)0x7fff001fef63 = t422;
    *(uint8_t*)0x7fff001fef62 = t423;
    *(uint8_t*)0x7fff001fef61 = t424;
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
    *(uint8_t*)0x7fff001fef97 = t425;
    *(uint8_t*)0x7fff001fef96 = t426;
    *(uint8_t*)0x7fff001fef95 = t427;
    *(uint8_t*)0x7fff001fef94 = t428;
    *(uint8_t*)0x7fff001fef93 = t429;
    *(uint8_t*)0x7fff001fef92 = t430;
    *(uint8_t*)0x7fff001fef91 = t431;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t432;
    *(uint8_t*)0x7fff001fef9e = t433;
    *(uint8_t*)0x7fff001fef9d = t434;
    *(uint8_t*)0x7fff001fef9c = t435;
    *(uint8_t*)0x7fff001fef9b = t436;
    *(uint8_t*)0x7fff001fef9a = t437;
    *(uint8_t*)0x7fff001fef99 = t438;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t439;
    *(uint8_t*)0x7fff001fefb6 = t440;
    *(uint8_t*)0x7fff001fefb5 = t441;
    *(uint8_t*)0x7fff001fefb4 = t442;
    *(uint8_t*)0x7fff001fefb3 = t443;
    *(uint8_t*)0x7fff001fefb2 = t444;
    *(uint8_t*)0x7fff001fefb1 = t445;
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

    // 0x1404175de: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a6be67: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a6be78: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142638b74: push rbp
    *(uint8_t*)0x7fff001fee37 = t418;
    *(uint8_t*)0x7fff001fee36 = t419;
    *(uint8_t*)0x7fff001fee35 = t420;
    *(uint8_t*)0x7fff001fee34 = t421;
    *(uint8_t*)0x7fff001fee33 = t422;
    *(uint8_t*)0x7fff001fee32 = t423;
    *(uint8_t*)0x7fff001fee31 = t424;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142638b86: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xc3;
    *(uint8_t*)0x7fff001fed2e = 0xde;
    *(uint8_t*)0x7fff001fed2d = 0x35;
    *(uint8_t*)0x7fff001fed2c = 0x4f;
    *(uint8_t*)0x7fff001fed2b = 0x83;
    *(uint8_t*)0x7fff001fed2a = 0xef;
    *(uint8_t*)0x7fff001fed29 = 0xf5;
    *(uint64_t*)0x7fff001fed28 = v2794;

    // 0x142638b92: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t446;
    *(uint8_t*)0x7fff001fee1e = t447;
    *(uint8_t*)0x7fff001fee1d = t448;
    *(uint8_t*)0x7fff001fee1c = t449;
    *(uint8_t*)0x7fff001fee1b = t450;
    *(uint8_t*)0x7fff001fee1a = t451;
    *(uint8_t*)0x7fff001fee19 = t452;
    *(uint64_t*)0x7fff001fee18 = v2807;

    // 0x142638be0: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x18fba85abb01dbe;

    // 0x142638bf3: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x778e18a7ff792002;

    // 0x142638bfa: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2901;

    // 0x142638c0d: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x778e18a7ff792001;

    // 0x142638c14: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v2931;

    // 0x142638c2b: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x142638c36: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t453;
    *(uint8_t*)0x7fff001fedce = t454;
    *(uint8_t*)0x7fff001fedcd = t455;
    *(uint8_t*)0x7fff001fedcc = t456;
    *(uint8_t*)0x7fff001fedcb = t457;
    *(uint8_t*)0x7fff001fedca = t458;
    *(uint8_t*)0x7fff001fedc9 = t459;
    *(uint64_t*)0x7fff001fedc8 = v2984;

    // 0x142638c3e: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x60;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x4;
    *(uint64_t*)0x7fff001fecc0 = v2997;

    // 0x142638c49: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t460;
    *(uint8_t*)0x7fff001fedb6 = t461;
    *(uint8_t*)0x7fff001fedb5 = t462;
    *(uint8_t*)0x7fff001fedb4 = t463;
    *(uint8_t*)0x7fff001fedb3 = t464;
    *(uint8_t*)0x7fff001fedb2 = t465;
    *(uint8_t*)0x7fff001fedb1 = t466;
    *(uint64_t*)0x7fff001fedb0 = v3010;

    // 0x142638c54: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t467;
    *(uint8_t*)0x7fff001fed76 = t468;
    *(uint8_t*)0x7fff001fed75 = t469;
    *(uint8_t*)0x7fff001fed74 = t470;
    *(uint8_t*)0x7fff001fed73 = t471;
    *(uint8_t*)0x7fff001fed72 = t472;
    *(uint8_t*)0x7fff001fed71 = t473;
    *(uint64_t*)0x7fff001fed70 = v3023;

    // 0x142638c70: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t474;
    *(uint8_t*)0x7fff001feda6 = t475;
    *(uint8_t*)0x7fff001feda5 = t476;
    *(uint8_t*)0x7fff001feda4 = t477;
    *(uint8_t*)0x7fff001feda3 = t478;
    *(uint8_t*)0x7fff001feda2 = t479;
    *(uint8_t*)0x7fff001feda1 = t480;
    *(uint64_t*)0x7fff001feda0 = v3040;

    // 0x142638c7e: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3053;

    // 0x142638c90: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t481;
    *(uint8_t*)0x7fff001fee0e = t482;
    *(uint8_t*)0x7fff001fee0d = t483;
    *(uint8_t*)0x7fff001fee0c = t484;
    *(uint8_t*)0x7fff001fee0b = t485;
    *(uint8_t*)0x7fff001fee0a = t486;
    *(uint8_t*)0x7fff001fee09 = t487;
    *(uint64_t*)0x7fff001fee08 = v3068;

    // 0x142638ca2: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = t488;
    *(uint8_t*)0x7fff001fec96 = t489;
    *(uint8_t*)0x7fff001fec95 = t490;
    *(uint8_t*)0x7fff001fec94 = t491;
    *(uint8_t*)0x7fff001fec93 = t492;
    *(uint8_t*)0x7fff001fec92 = t493;
    *(uint8_t*)0x7fff001fec91 = t494;
    *(uint64_t*)0x7fff001fec90 = v3083;

    // 0x142638cb0: mov qword ptr [rbp - 0x1b0], r9
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3096;

    // 0x142638cbe: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3109;

    // 0x142638ccc: mov qword ptr [rbp - 0x1c8], r9
    *(uint8_t*)0x7fff001fec6f = t495;
    *(uint8_t*)0x7fff001fec6e = t496;
    *(uint8_t*)0x7fff001fec6d = t497;
    *(uint8_t*)0x7fff001fec6c = t498;
    *(uint8_t*)0x7fff001fec6b = t499;
    *(uint8_t*)0x7fff001fec6a = t500;
    *(uint8_t*)0x7fff001fec69 = t501;
    *(uint64_t*)0x7fff001fec68 = v3122;

    // 0x142638cdd: mov qword ptr [r9 + rax], r8
    *(uint8_t*)0x7fff001fec57 = t502;
    *(uint8_t*)0x7fff001fec56 = t503;
    *(uint8_t*)0x7fff001fec55 = t504;
    *(uint8_t*)0x7fff001fec54 = t505;
    *(uint8_t*)0x7fff001fec53 = t506;
    *(uint8_t*)0x7fff001fec52 = t507;
    *(uint8_t*)0x7fff001fec51 = t508;
    *(uint64_t*)0x7fff001fec50 = v3081;

    // 0x142638d15: mov qword ptr [r8 + rax], rbx
    *(uint64_t*)0x7fff001fec50 = v3053;

    // 0x142638d50: mov qword ptr [rbp - 0x190], rbx
    *(uint8_t*)0x7fff001feca7 = 0x51;
    *(uint8_t*)0x7fff001feca6 = 0x16;
    *(uint8_t*)0x7fff001feca5 = 0x5e;
    *(uint8_t*)0x7fff001feca4 = 0xfd;
    *(uint8_t*)0x7fff001feca3 = 0x4a;
    *(uint8_t*)0x7fff001feca2 = 0x19;
    *(uint8_t*)0x7fff001feca1 = 0x29;
    *(uint64_t*)0x7fff001feca0 = v3261;

    // 0x142638d67: mov qword ptr [rbp - 0x1b8], r10
    *(uint8_t*)0x7fff001fec7f = 0x32;
    *(uint8_t*)0x7fff001fec7e = 0x40;
    *(uint8_t*)0x7fff001fec7d = 0xd6;
    *(uint8_t*)0x7fff001fec7c = 0x91;
    *(uint8_t*)0x7fff001fec7b = 0xcc;
    *(uint8_t*)0x7fff001fec7a = 0xf;
    *(uint8_t*)0x7fff001fec79 = 0x15;
    *(uint64_t*)0x7fff001fec78 = v3288;

    // 0x142638d72: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3307;

    // 0x142638d91: movdqu xmmword ptr [r8 + r9], xmm0
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint128_t*)0x7fff001fec50 = 0x3240d691cc0f157c;

    // 0x142638dda: mov dword ptr [r9 + r8], ebx
    *(uint32_t*)0x7fff001fec50 = 0xcbf0e674;

    // 0x142638e0b: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xe8d65a05248509f2;

    // 0x142638e23: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t509;
    *(uint8_t*)0x7fff001fecb6 = t510;
    *(uint8_t*)0x7fff001fecb5 = t511;
    *(uint8_t*)0x7fff001fecb4 = t512;
    *(uint8_t*)0x7fff001fecb3 = t513;
    *(uint8_t*)0x7fff001fecb2 = t514;
    *(uint8_t*)0x7fff001fecb1 = t515;
    *(uint64_t*)0x7fff001fecb0 = v3482;

    // 0x142638e53: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t516;
    *(uint8_t*)0x7fff001fecbe = t517;
    *(uint8_t*)0x7fff001fecbd = t518;
    *(uint8_t*)0x7fff001fecbc = t519;
    *(uint8_t*)0x7fff001fecbb = t520;
    *(uint8_t*)0x7fff001fecba = t521;
    *(uint8_t*)0x7fff001fecb9 = t522;
    *(uint64_t*)0x7fff001fecb8 = v2820;

    // 0x142638e7e: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x73;
    *(uint8_t*)0x7fff001fecd6 = 0xa2;
    *(uint8_t*)0x7fff001fecd5 = 0xa6;
    *(uint8_t*)0x7fff001fecd4 = 0xf4;
    *(uint8_t*)0x7fff001fecd3 = 0x68;
    *(uint8_t*)0x7fff001fecd2 = 0x2c;
    *(uint8_t*)0x7fff001fecd1 = 0x32;
    *(uint64_t*)0x7fff001fecd0 = v3592;

    // 0x142638eb9: mov qword ptr [rsi + r8], rdi
    *(uint8_t*)0x7fff001fec57 = 0xb1;
    *(uint8_t*)0x7fff001fec56 = 0xbf;
    *(uint8_t*)0x7fff001fec55 = 0x32;
    *(uint8_t*)0x7fff001fec54 = 0x8f;
    *(uint8_t*)0x7fff001fec53 = 0xc;
    *(uint8_t*)0x7fff001fec52 = 0x3d;
    *(uint8_t*)0x7fff001fec51 = 0x77;
    *(uint64_t*)0x7fff001fec50 = v3658;

    // 0x142638ecd: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v3038;

    // 0x142638eff: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xb1;
    *(uint8_t*)0x7fff001fedbe = 0xbf;
    *(uint8_t*)0x7fff001fedbd = 0x32;
    *(uint8_t*)0x7fff001fedbc = 0x8f;
    *(uint8_t*)0x7fff001fedbb = 0xc;
    *(uint8_t*)0x7fff001fedba = 0x3d;
    *(uint8_t*)0x7fff001fedb9 = 0x77;
    *(uint64_t*)0x7fff001fedb8 = v3748;

    // 0x142638f25: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3803;

    // 0x142638f9b: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v3915;

    // 0x142638fa5: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xf0;
    *(uint64_t*)0x7fff001fece0 = v3827;

    // 0x142638fc6: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2882;

    // 0x142638fe3: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3478;

    // 0x142638ff1: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t523;
    *(uint8_t*)0x7fff001fecce = t524;
    *(uint8_t*)0x7fff001feccd = t525;
    *(uint8_t*)0x7fff001feccc = t526;
    *(uint8_t*)0x7fff001feccb = t527;
    *(uint8_t*)0x7fff001fecca = t528;
    *(uint8_t*)0x7fff001fecc9 = t529;
    *(uint64_t*)0x7fff001fecc8 = v4034;

    // 0x142639074: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t530;
    *(uint8_t*)0x7fff001fecde = t531;
    *(uint8_t*)0x7fff001fecdd = t532;
    *(uint8_t*)0x7fff001fecdc = t533;
    *(uint8_t*)0x7fff001fecdb = t534;
    *(uint8_t*)0x7fff001fecda = t535;
    *(uint8_t*)0x7fff001fecd9 = t536;
    *(uint64_t*)0x7fff001fecd8 = v4191;

    // 0x1426391bb: cmp r10, rax
    *(bytes<0>*)<sym> = 0x217bdc4cf1566364;

    // 0x1426391f2: mov ecx, edx
    *(bytes<0>*)<sym> = t537;

    // 0x1426391fa: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4663;

    // 0x142639228: mov ecx, edx
    *(bytes<0>*)<sym> = t538;

    // 0x142639238: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0xe1;
    *(uint8_t*)0x7fff001fedfe = 0xe;
    *(uint8_t*)0x7fff001fedfd = 0x85;
    *(uint8_t*)0x7fff001fedfc = 0x21;
    *(uint8_t*)0x7fff001fedfb = 0x59;
    *(uint8_t*)0x7fff001fedfa = 0x33;
    *(uint8_t*)0x7fff001fedf9 = 0x5e;
    *(uint64_t*)0x7fff001fedf8 = v2822;

    // 0x142639242: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x68;

    // 0x14263924b: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4778;

    // 0x14263926d: cmp r10, rcx
    *(bytes<0>*)<sym> = t539;

    // 0x142639274: mov byte ptr [rbp - 4], r14b
    *(uint8_t*)0x7fff001fee2c = t540;
    *(uint8_t*)0x7fff001fee2c = t540;

    // 0x14263929b: mov ecx, edx
    *(bytes<0>*)<sym> = t541;

    // 0x1426392b6: cmp r11, rcx
    *(bytes<0>*)<sym> = t542;

    // 0x1426392bf: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4913;

    // 0x1426392e9: mov ecx, edx
    *(bytes<0>*)<sym> = t543;

    // 0x14263930a: cmp r11, rcx
    *(bytes<0>*)<sym> = t544;

    // 0x142639310: mov r15d, edx
    *(bytes<0>*)<sym> = t545;

    // 0x142639313: mov dword ptr [rbp - 0xb8], edx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = t546;
    *(uint32_t*)0x7fff001fed78 = t545;

    // 0x142639339: mov ecx, edx
    *(bytes<0>*)<sym> = t547;

    // 0x14263935b: movzx eax, r14b
    *(bytes<0>*)<sym> = t548;
    *(bytes<0>*)<sym> = t549;

    // 0x14263935f: and eax, r15d
    *(bytes<0>*)<sym> = t550;

    // 0x142639362: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t551;
    *(uint8_t*)0x7fff001fedc6 = t552;
    *(uint8_t*)0x7fff001fedc5 = t553;
    *(uint8_t*)0x7fff001fedc4 = t554;
    *(uint8_t*)0x7fff001fedc3 = t555;
    *(uint8_t*)0x7fff001fedc2 = t556;
    *(uint8_t*)0x7fff001fedc1 = t557;
    *(uint64_t*)0x7fff001fedc0 = v5126;

    // 0x1426393a5: mov ecx, edx
    *(bytes<0>*)<sym> = t558;

    // 0x1426393d3: mov ecx, edx
    *(bytes<0>*)<sym> = t559;

    // 0x142639406: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5318;

    // 0x142639421: cmp r11, rcx
    *(bytes<0>*)<sym> = t560;

    // 0x142639427: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t561;
    *(uint8_t*)0x7fff001fee2e = t561;

    // 0x14263944d: mov ecx, edx
    *(bytes<0>*)<sym> = t562;

    // 0x142639468: cmp r11, rcx
    *(bytes<0>*)<sym> = t563;

    // 0x142639471: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5440;

    // 0x14263949b: mov ecx, edx
    *(bytes<0>*)<sym> = t564;

    // 0x1426394bc: cmp r11, rcx
    *(bytes<0>*)<sym> = t565;

    // 0x1426394c2: mov r12d, edx
    *(bytes<0>*)<sym> = t566;

    // 0x1426394c5: mov dword ptr [rbp - 0xb4], edx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = t567;
    *(uint32_t*)0x7fff001fed7c = t566;

    // 0x1426394ee: mov ecx, edx
    *(bytes<0>*)<sym> = t568;

    // 0x1426394fd: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = t569;
    *(uint8_t*)0x7fff001fecf6 = t570;
    *(uint8_t*)0x7fff001fecf5 = t571;
    *(uint8_t*)0x7fff001fecf4 = t572;
    *(uint8_t*)0x7fff001fecf3 = t573;
    *(uint8_t*)0x7fff001fecf2 = t574;
    *(uint8_t*)0x7fff001fecf1 = t575;
    *(uint64_t*)0x7fff001fecf0 = v5617;

    // 0x14263950a: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t576;
    *(uint8_t*)0x7fff001fee06 = t577;
    *(uint8_t*)0x7fff001fee05 = t578;
    *(uint8_t*)0x7fff001fee04 = t579;
    *(uint8_t*)0x7fff001fee03 = t580;
    *(uint8_t*)0x7fff001fee02 = t581;
    *(uint8_t*)0x7fff001fee01 = t582;
    *(uint64_t*)0x7fff001fee00 = v5316;

    // 0x142639511: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t583;
    *(uint8_t*)0x7fff001fee26 = t584;
    *(uint8_t*)0x7fff001fee25 = t585;
    *(uint8_t*)0x7fff001fee24 = t586;
    *(uint8_t*)0x7fff001fee23 = t587;
    *(uint8_t*)0x7fff001fee22 = t588;
    *(uint8_t*)0x7fff001fee21 = t589;
    *(uint64_t*)0x7fff001fee20 = v5335;

    // 0x14263958a: movzx ecx, bl
    *(bytes<0>*)<sym> = t590;
    *(bytes<0>*)<sym> = t591;

    // 0x14263958d: and ecx, r12d
    *(bytes<0>*)<sym> = t592;

    // 0x142639590: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t593;
    *(uint8_t*)0x7fff001fed56 = t594;
    *(uint8_t*)0x7fff001fed55 = t595;
    *(uint8_t*)0x7fff001fed54 = t596;
    *(uint8_t*)0x7fff001fed53 = t597;
    *(uint8_t*)0x7fff001fed52 = t598;
    *(uint8_t*)0x7fff001fed51 = t599;
    *(uint64_t*)0x7fff001fed50 = v5819;

    // 0x1426395bf: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5872;

    // 0x1426395d9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xca13d088522ca4ce;

    // 0x1426395e2: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5913;

    // 0x142639628: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf713d0e84585c0c1;

    // 0x14263962f: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14263967a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2de3bd4db5931bf;

    // 0x142639682: mov dword ptr [rbp - 0xb0], edx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x1426396ee: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6244;

    // 0x1426396f9: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t600;
    *(uint8_t*)0x7fff001fed6e = t601;
    *(uint8_t*)0x7fff001fed6d = t602;
    *(uint8_t*)0x7fff001fed6c = t603;
    *(uint8_t*)0x7fff001fed6b = t604;
    *(uint8_t*)0x7fff001fed6a = t605;
    *(uint8_t*)0x7fff001fed69 = t606;
    *(uint64_t*)0x7fff001fed68 = v6266;

    // 0x14263971d: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v6312;

    // 0x14263973a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6347;

    // 0x142639754: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6382;

    // 0x142639798: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426397a2: mov dword ptr [rbp - 0xa8], r15d
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1426397af: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426397b8: mov dword ptr [rbp - 0x1c], eax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x1426397ea: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x1;

    // 0x142639801: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14263980b: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142639814: mov dword ptr [rbp - 0xac], eax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint32_t*)0x7fff001fed84 = 0x1;

    // 0x142639824: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14263982d: mov dword ptr [rbp - 0xa4], edx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x142639874: cmp qword ptr [rbp - 0x10], r11
    *(bytes<0>*)<sym> = v6347;

    // 0x14263987b: cmp r9, r11
    *(bytes<0>*)<sym> = v6400;

    // 0x142639882: mov dword ptr [rbp - 0x58], ebx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x142639891: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6877;

    // 0x1426398ab: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6921;

    // 0x1426398b4: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426398bf: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1426398d0: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426398de: mov dword ptr [rbp - 0x98], esi
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x1;
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x1426398eb: mov dword ptr [rbp - 0xa0], ebx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x14263990d: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v7080;

    // 0x142639915: mov dword ptr [rbp - 0x94], ebx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x3;
    *(uint8_t*)0x7fff001fed9d = 0x27;
    *(uint8_t*)0x7fff001fed9c = 0xbe;
    *(uint32_t*)0x7fff001fed9c = 0x327be;

    // 0x14263991b: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x142639920: cmp edx, 0x1cd842
    *(bytes<0>*)<sym> = 0xffe327bf;

    // 0x142639941: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x2;
    *(uint8_t*)0x7fff001fed24 = 0xb3;
    *(uint8_t*)0x7fff001fed23 = 0x86;
    *(uint8_t*)0x7fff001fed22 = 0xca;
    *(uint8_t*)0x7fff001fed21 = 0xe5;
    *(uint64_t*)0x7fff001fed20 = v7160;

    // 0x1426399d4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t607;
    *(uint8_t*)0x7fff001fee1e = t608;
    *(uint8_t*)0x7fff001fee1d = t609;
    *(uint8_t*)0x7fff001fee1c = t610;
    *(uint8_t*)0x7fff001fee1b = t611;
    *(uint8_t*)0x7fff001fee1a = t612;
    *(uint8_t*)0x7fff001fee19 = t613;
    *(uint64_t*)0x7fff001fee18 = v7351;

    // 0x1426399ed: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7391;

    // 0x1426399f8: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t614;
    *(uint8_t*)0x7fff001fed1e = t615;
    *(uint8_t*)0x7fff001fed1d = t616;
    *(uint8_t*)0x7fff001fed1c = t617;
    *(uint8_t*)0x7fff001fed1b = t618;
    *(uint8_t*)0x7fff001fed1a = t619;
    *(uint8_t*)0x7fff001fed19 = t620;
    *(uint64_t*)0x7fff001fed18 = v7413;

    // 0x142639a06: mov eax, r10d
    *(bytes<0>*)<sym> = t621;

    // 0x142639a0e: and eax, edx
    *(bytes<0>*)<sym> = t622;

    // 0x142639a10: mov ecx, r10d
    *(bytes<0>*)<sym> = t621;

    // 0x142639a13: and ecx, 0x3d5c7
    *(bytes<0>*)<sym> = t623;

    // 0x142639a19: add ecx, ecx
    *(bytes<0>*)<sym> = t624;

    // 0x142639a1b: lea esi, [r10 + 0x13d5c7]
    *(bytes<0>*)<sym> = t625;

    // 0x142639a22: and esi, edx
    *(bytes<0>*)<sym> = t626;

    // 0x142639a24: neg ecx
    *(bytes<0>*)<sym> = t627;

    // 0x142639a26: add ecx, r10d
    *(bytes<0>*)<sym> = t628;

    // 0x142639a29: add ecx, 0x13d5c7
    *(bytes<0>*)<sym> = t629;

    // 0x142639a2f: and ecx, edx
    *(bytes<0>*)<sym> = t630;

    // 0x142639a38: mov r8d, r13d
    *(bytes<0>*)<sym> = t631;

    // 0x142639a3b: and r8d, edx
    *(bytes<0>*)<sym> = t632;

    // 0x142639a45: and r14d, 0x106fdb
    *(bytes<0>*)<sym> = t633;

    // 0x142639a4e: cmp ecx, esi
    *(bytes<0>*)<sym> = t634;

    // 0x142639a53: cmp esi, eax
    *(bytes<0>*)<sym> = t635;

    // 0x142639a55: adc r13d, 0x1837ed
    *(bytes<0>*)<sym> = t636;

    // 0x142639a5f: sub eax, r14d
    *(bytes<0>*)<sym> = t637;

    // 0x142639a62: sub eax, edx
    *(bytes<0>*)<sym> = t638;

    // 0x142639a73: and r9d, eax
    *(bytes<0>*)<sym> = t639;

    // 0x142639a7d: mov ebx, r15d
    *(bytes<0>*)<sym> = t640;

    // 0x142639a80: and ebx, eax
    *(bytes<0>*)<sym> = t641;

    // 0x142639a89: and esi, 0xf9445
    *(bytes<0>*)<sym> = t642;

    // 0x142639a8f: and r13d, eax
    *(bytes<0>*)<sym> = t643;

    // 0x142639a94: cmp r9d, r13d
    *(bytes<0>*)<sym> = t644;

    // 0x142639a9b: add r14d, edx
    *(bytes<0>*)<sym> = t645;

    // 0x142639a9e: neg r14d
    *(bytes<0>*)<sym> = t646;

    // 0x142639aa3: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = t647;

    // 0x142639aad: mov r14d, eax
    *(bytes<0>*)<sym> = t648;

    // 0x142639ab0: and r14d, edx
    *(bytes<0>*)<sym> = t649;

    // 0x142639ab3: or r14d, edi
    *(bytes<0>*)<sym> = t650;

    // 0x142639ab6: cmp r13d, r8d
    *(bytes<0>*)<sym> = t651;

    // 0x142639ab9: adc r15d, 0x7ca22
    *(bytes<0>*)<sym> = t652;

    // 0x142639ad0: sub r8d, esi
    *(bytes<0>*)<sym> = t653;

    // 0x142639ad3: sub r8d, r14d
    *(bytes<0>*)<sym> = t654;

    // 0x142639ae6: and r9d, r13d
    *(bytes<0>*)<sym> = t655;

    // 0x142639af0: xor r8d, r11d
    *(bytes<0>*)<sym> = t656;

    // 0x142639af3: and r15d, r13d
    *(bytes<0>*)<sym> = t657;

    // 0x142639af6: cmp ebx, r15d
    *(bytes<0>*)<sym> = t658;

    // 0x142639aff: cmp r9d, r15d
    *(bytes<0>*)<sym> = t659;

    // 0x142639b0b: add r14d, esi
    *(bytes<0>*)<sym> = t660;

    // 0x142639b0e: neg r14d
    *(bytes<0>*)<sym> = t661;

    // 0x142639b11: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = t662;

    // 0x142639b23: movzx eax, al
    *(bytes<0>*)<sym> = t663;
    *(bytes<0>*)<sym> = t664;

    // 0x142639b63: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t665;
    *(uint8_t*)0x7fff001fedce = t666;
    *(uint8_t*)0x7fff001fedcd = t667;
    *(uint8_t*)0x7fff001fedcc = t668;
    *(uint8_t*)0x7fff001fedcb = t669;
    *(uint8_t*)0x7fff001fedca = t670;
    *(uint8_t*)0x7fff001fedc9 = t671;
    *(uint64_t*)0x7fff001fedc8 = v8008;

    // 0x142639b78: mov eax, r10d
    *(bytes<0>*)<sym> = t621;

    // 0x142639b7b: and eax, r12d
    *(bytes<0>*)<sym> = t672;

    // 0x142639b7e: mov edx, r10d
    *(bytes<0>*)<sym> = t621;

    // 0x142639b81: and edx, 0x24414c
    *(bytes<0>*)<sym> = t673;

    // 0x142639b87: add edx, edx
    *(bytes<0>*)<sym> = t674;

    // 0x142639b89: lea r8d, [r10 + 0x124414c]
    *(bytes<0>*)<sym> = t675;

    // 0x142639b90: and r8d, r12d
    *(bytes<0>*)<sym> = t676;

    // 0x142639b93: neg edx
    *(bytes<0>*)<sym> = t677;

    // 0x142639b95: lea r13d, [r10 + rdx]
    *(bytes<0>*)<sym> = t678;

    // 0x142639b99: add r13d, 0x124414c
    *(bytes<0>*)<sym> = t679;

    // 0x142639ba0: and r13d, r12d
    *(bytes<0>*)<sym> = t680;

    // 0x142639baa: mov r15d, edx
    *(bytes<0>*)<sym> = t681;

    // 0x142639bad: and r15d, r12d
    *(bytes<0>*)<sym> = t682;

    // 0x142639bb7: and ebx, 0x18e8bdf
    *(bytes<0>*)<sym> = t683;

    // 0x142639bc0: cmp r13d, r8d
    *(bytes<0>*)<sym> = t684;

    // 0x142639bc7: cmp r8d, eax
    *(bytes<0>*)<sym> = t685;

    // 0x142639bca: adc edx, 0x1c745ef
    *(bytes<0>*)<sym> = t686;

    // 0x142639bd3: sub r8d, ebx
    *(bytes<0>*)<sym> = t687;

    // 0x142639bd6: sub r8d, r14d
    *(bytes<0>*)<sym> = t688;

    // 0x142639be3: and esi, r12d
    *(bytes<0>*)<sym> = t689;

    // 0x142639bf1: and r10d, 0x1cd
    *(bytes<0>*)<sym> = t690;

    // 0x142639bf8: and edx, r12d
    *(bytes<0>*)<sym> = t691;

    // 0x142639bfb: add ebx, r14d
    *(bytes<0>*)<sym> = t692;

    // 0x142639bfe: neg ebx
    *(bytes<0>*)<sym> = t693;

    // 0x142639c02: test ebx, 0x1ffffff
    *(bytes<0>*)<sym> = t694;

    // 0x142639c0b: and eax, r14d
    *(bytes<0>*)<sym> = t695;

    // 0x142639c10: cmp esi, edx
    *(bytes<0>*)<sym> = t696;

    // 0x142639c15: or ebx, eax
    *(bytes<0>*)<sym> = t697;

    // 0x142639c17: add ebx, r10d
    *(bytes<0>*)<sym> = t698;

    // 0x142639c1a: cmp edx, r15d
    *(bytes<0>*)<sym> = t699;

    // 0x142639c22: sub r8d, ebx
    *(bytes<0>*)<sym> = t700;

    // 0x142639c25: add r8d, 0xe6
    *(bytes<0>*)<sym> = t701;

    // 0x142639cb3: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v8504;

    // 0x142639d02: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142639d1c: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142639d47: cmp dword ptr [rbp - 0x94], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142639d6d: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x8c;
    *(uint64_t*)0x7fff001fee20 = v8750;

    // 0x142639d8f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t702;
    *(uint8_t*)0x7fff001feda6 = t703;
    *(uint8_t*)0x7fff001feda5 = t704;
    *(uint8_t*)0x7fff001feda4 = t705;
    *(uint8_t*)0x7fff001feda3 = t706;
    *(uint8_t*)0x7fff001feda2 = t707;
    *(uint8_t*)0x7fff001feda1 = t708;
    *(uint64_t*)0x7fff001feda0 = v8801;

    // 0x142639dbb: cmp esi, r12d
    *(bytes<0>*)<sym> = 0xfe3d771f;

    // 0x142639dc4: cmp eax, esi
    *(bytes<0>*)<sym> = 0x1;

    // 0x142639de1: mov qword ptr [rax + rsi], r14
    *(uint8_t*)0x7fff001ff00f = t709;
    *(uint8_t*)0x7fff001ff00e = t710;
    *(uint8_t*)0x7fff001ff00d = t711;
    *(uint8_t*)0x7fff001ff00c = t712;
    *(uint8_t*)0x7fff001ff00b = t713;
    *(uint8_t*)0x7fff001ff00a = t714;
    *(uint8_t*)0x7fff001ff009 = t715;
    *(uint64_t*)0x7fff001ff008 = v8894;

    // 0x142639e07: cmp eax, r15d
    *(bytes<0>*)<sym> = 0xff994787;

    // 0x142639e11: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x1994787;

    // 0x142639e24: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142639e35: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t716;
    *(uint8_t*)0x7fff001fee46 = t717;
    *(uint8_t*)0x7fff001fee45 = t718;
    *(uint8_t*)0x7fff001fee44 = t719;
    *(uint8_t*)0x7fff001fee43 = t720;
    *(uint8_t*)0x7fff001fee42 = t721;
    *(uint8_t*)0x7fff001fee41 = t722;
    *(uint64_t*)0x7fff001fee40 = v9034;

    // 0x142639e40: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t723;
    *(uint8_t*)0x7fff001fee4e = t724;
    *(uint8_t*)0x7fff001fee4d = t725;
    *(uint8_t*)0x7fff001fee4c = t726;
    *(uint8_t*)0x7fff001fee4b = t727;
    *(uint8_t*)0x7fff001fee4a = t728;
    *(uint8_t*)0x7fff001fee49 = t729;
    *(uint64_t*)0x7fff001fee48 = v9047;

    // 0x142639e45: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t730;
    *(uint8_t*)0x7fff001fee76 = t731;
    *(uint8_t*)0x7fff001fee75 = t732;
    *(uint8_t*)0x7fff001fee74 = t733;
    *(uint8_t*)0x7fff001fee73 = t734;
    *(uint8_t*)0x7fff001fee72 = t735;
    *(uint8_t*)0x7fff001fee71 = t736;
    *(uint64_t*)0x7fff001fee70 = v8425;

    // 0x142639e4a: mov qword ptr [r12 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8468;

    // 0x142639e4f: mov qword ptr [r12 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t737;
    *(uint8_t*)0x7fff001fee96 = t738;
    *(uint8_t*)0x7fff001fee95 = t739;
    *(uint8_t*)0x7fff001fee94 = t740;
    *(uint8_t*)0x7fff001fee93 = t741;
    *(uint8_t*)0x7fff001fee92 = t742;
    *(uint8_t*)0x7fff001fee91 = t743;
    *(uint64_t*)0x7fff001fee90 = v8562;

    // 0x142639e5f: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9095;

    // 0x142639e6d: test ecx, 0x1800001
    *(bytes<0>*)<sym> = 0x0;

    // 0x142639eb3: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t744;
    *(uint8_t*)0x7fff001fef2e = t745;
    *(uint8_t*)0x7fff001fef2d = t746;
    *(uint8_t*)0x7fff001fef2c = t747;
    *(uint8_t*)0x7fff001fef2b = t748;
    *(uint8_t*)0x7fff001fef2a = t749;
    *(uint8_t*)0x7fff001fef29 = t750;
    *(uint64_t*)0x7fff001fef28 = v9221;

    // 0x142639f40: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t751;
    *(uint8_t*)0x7fff001fef36 = t752;
    *(uint8_t*)0x7fff001fef35 = t753;
    *(uint8_t*)0x7fff001fef34 = t754;
    *(uint8_t*)0x7fff001fef33 = t755;
    *(uint8_t*)0x7fff001fef32 = t756;
    *(uint8_t*)0x7fff001fef31 = t757;
    *(uint64_t*)0x7fff001fef30 = v9352;

    // 0x142639f56: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t758;
    *(uint8_t*)0x7fff001fef66 = t759;
    *(uint8_t*)0x7fff001fef65 = t760;
    *(uint8_t*)0x7fff001fef64 = t761;
    *(uint8_t*)0x7fff001fef63 = t762;
    *(uint8_t*)0x7fff001fef62 = t763;
    *(uint8_t*)0x7fff001fef61 = t764;
    *(uint64_t*)0x7fff001fef60 = v9377;

    // 0x142639fa1: mov qword ptr [r12 + 0x158], r13
    *(uint8_t*)0x7fff001fef9f = t765;
    *(uint8_t*)0x7fff001fef9e = t766;
    *(uint8_t*)0x7fff001fef9d = t767;
    *(uint8_t*)0x7fff001fef9c = t768;
    *(uint8_t*)0x7fff001fef9b = t769;
    *(uint8_t*)0x7fff001fef9a = t770;
    *(uint8_t*)0x7fff001fef99 = t771;
    *(uint64_t*)0x7fff001fef98 = v9410;

    // 0x142639fc9: mov edx, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t545;

    // 0x142639fd8: movzx edx, dl
    *(bytes<0>*)<sym> = t772;
    *(bytes<0>*)<sym> = t773;

    // 0x142639fe2: and r10d, edx
    *(bytes<0>*)<sym> = t774;

    // 0x142639fe5: mov ebx, dword ptr [rbp - 0xb4]
    *(bytes<0>*)<sym> = t566;

    // 0x14263a006: movzx edi, bl
    *(bytes<0>*)<sym> = t775;
    *(bytes<0>*)<sym> = t776;

    // 0x14263a010: and ebx, edi
    *(bytes<0>*)<sym> = t777;

    // 0x14263a042: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t778;
    *(uint8_t*)0x7fff001fefa6 = t779;
    *(uint8_t*)0x7fff001fefa5 = t780;
    *(uint8_t*)0x7fff001fefa4 = t781;
    *(uint8_t*)0x7fff001fefa3 = t782;
    *(uint8_t*)0x7fff001fefa2 = t783;
    *(uint8_t*)0x7fff001fefa1 = t784;
    *(uint64_t*)0x7fff001fefa0 = v9655;

    // 0x14263a04a: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t785;
    *(uint8_t*)0x7fff001fefae = t786;
    *(uint8_t*)0x7fff001fefad = t787;
    *(uint8_t*)0x7fff001fefac = t788;
    *(uint8_t*)0x7fff001fefab = t789;
    *(uint8_t*)0x7fff001fefaa = t790;
    *(uint8_t*)0x7fff001fefa9 = t791;
    *(uint64_t*)0x7fff001fefa8 = v9663;

    // 0x14263a0d7: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t792;
    *(uint8_t*)0x7fff001fefb6 = t793;
    *(uint8_t*)0x7fff001fefb5 = t794;
    *(uint8_t*)0x7fff001fefb4 = t795;
    *(uint8_t*)0x7fff001fefb3 = t796;
    *(uint8_t*)0x7fff001fefb2 = t797;
    *(uint8_t*)0x7fff001fefb1 = t798;
    *(uint64_t*)0x7fff001fefb0 = v9826;

    // 0x14263a112: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t799;
    *(uint8_t*)0x7fff001fefde = t800;
    *(uint8_t*)0x7fff001fefdd = t801;
    *(uint8_t*)0x7fff001fefdc = t802;
    *(uint8_t*)0x7fff001fefdb = t803;
    *(uint8_t*)0x7fff001fefda = t804;
    *(uint8_t*)0x7fff001fefd9 = t805;
    *(uint64_t*)0x7fff001fefd8 = v9873;

    // 0x14263a124: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xa7;
    *(uint8_t*)0x7fff001fefe6 = 0xc7;
    *(uint8_t*)0x7fff001fefe5 = 0xb3;
    *(uint8_t*)0x7fff001fefe4 = 0xd1;
    *(uint8_t*)0x7fff001fefe3 = 0x61;
    *(uint8_t*)0x7fff001fefe2 = 0xe4;
    *(uint8_t*)0x7fff001fefe1 = 0xc0;
    *(uint64_t*)0x7fff001fefe0 = v9892;

    // 0x14263a139: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x98;
    *(uint8_t*)0x7fff001fefee = 0x35;
    *(uint8_t*)0x7fff001fefed = 0x7c;
    *(uint8_t*)0x7fff001fefec = 0xb6;
    *(uint8_t*)0x7fff001fefeb = 0x89;
    *(uint8_t*)0x7fff001fefea = 0xed;
    *(uint8_t*)0x7fff001fefe9 = 0x1a;
    *(uint64_t*)0x7fff001fefe8 = v9907;

    // 0x1403bd38d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xd3;
    *(uint64_t*)0x7fff001fee38 = 0x1403bd392;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t806;

    // 0x1403bd39a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xd3;
    *(uint64_t*)0x7fff001feff8 = 0x1403bd39e;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;
```
