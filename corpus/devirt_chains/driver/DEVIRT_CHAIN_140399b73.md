# Devirtualized pseudocode — chain driver_140399b73

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140399b73` |
| seed | `0x6c1738e88c2c18d0` |
| insns_emulated | `10000` |
| expected_insns | `1476` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x33b461fc733efb61` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1443 |
| raw mem_writes | 18285 |
| stmts after lifting | 19728 |
| constant-only writes before fold | 18565 |
| constant-only writes after fold  | 18565 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 17829 |
| CSE duplicate RHS avoided | 25 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.51 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x33b461fc733efb63
```

## CSE common sub-expressions

```
    t1 = (v3074 + v2055)
    t2 = (v4125 - v3081)
    t3 = (v4135 + v4127)
    t4 = (v4158 + v3081)
    t5 = concat(extract<63:8>(v4137), v3752)
    t6 = (v4160 - v4123)
    t7 = zext<?>(v4305)
    t8 = concat(extract<63:8>(v4306), 0x0)
    t9 = zext<?>(v4315)
   t10 = concat(extract<63:8>(v4318), (extract<7:0>((0x10 + v4168)) & 0x1f))
   t11 = concat(extract<63:8>(v4306), extract<7:0>((0x10 + v4168)))
   t12 = concat(extract<63:8>(v4306), (extract<7:0>((0x10 + v4168)) & 0x1f))
   t13 = concat(extract<63:8>(v4137), 0x0)
   t14 = concat(extract<63:8>(v4316), (extract<7:0>((0x10 + v4168)) & 0x10))
   t15 = concat(extract<63:8>(v4137), zext<?>(v4358))
   t16 = concat(extract<63:8>(v4318), 0x8c)
   t17 = concat(extract<63:8>(v4318), 0x80)
   t18 = concat(extract<63:8>(v4318), 0x82)
   t19 = concat(extract<63:8>(v4137), (zext<?>(v4358) << 0x5))
   t20 = concat(extract<63:8>(v4318), 0xc7)
   t21 = concat(extract<63:8>(v4137), ((zext<?>(v4358) << 0x5) | (extract<7:0>((0x10 + v4168)) & 0x1f)))
   t22 = concat(0x5aa4, (0x42 - ((zext<?>(v4358) << 0x5) | (extract<7:0>((0x10 + v4168)) & 0x1f))))
   t23 = zext<?>(v4471)
   t24 = concat(extract<63:16>(v4472), 0x0)
   t25 = concat(extract<63:8>(v4474), ((zext<?>(v4358) << 0x5) | (extract<7:0>((0x10 + v4168)) & 0x1f)))
   t26 = zext<?>(v4554)
   t27 = zext<?>(v4559)
   t28 = zext<?>(v4567)
   t29 = zext<?>(v4581)
   t30 = concat(0x0, ((v4587 == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v4591)
   t32 = zext<?>(v4602)
   t33 = zext<?>(v4610)
   t34 = zext<?>(v4622)
   t35 = zext<?>(v4630)
   t36 = concat(0x0, ((v4650 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v4654)
   t38 = zext<?>(v4662)
   t39 = zext<?>(v4673)
   t40 = zext<?>(v4681)
   t41 = zext<?>(v4689)
   t42 = zext<?>(v4697)
   t43 = zext<?>(v4705)
   t44 = zext<?>(v4713)
   t45 = concat(extract<63:8>(v4714), (extract<7:0>(v4713) + zext<?>(v4723)))
   t46 = zext<?>(v4739)
   t47 = zext<?>(v4748)
   t48 = zext<?>(v4751)
   t49 = zext<?>(v4759)
   t50 = -(v4767)
   t51 = (v4827 & v4198)
   t52 = zext<?>(v4859)
   t53 = zext<?>(v4876)
   t54 = zext<?>(v4887)
   t55 = zext<?>(v4895)
   t56 = concat(0x0, extract<7:0>(v4895))
   t57 = (v4877 << 0x27)
   t58 = (v4933 | v4835)
   t59 = (v4949 ^ v4947)
   t60 = (v4951 * v4947)
   t61 = (v4962 >> 0x3c)
   t62 = (v4971 >> 0x20)
   t63 = (v4973 >> (zext<64>(extract<7:0>(v4964)) & 0x3f))
   t64 = (v4989 ^ v4987)
   t65 = (v4991 * v4987)
   t66 = (v5002 >> 0x3c)
   t67 = (v5011 >> 0x20)
   t68 = (v5013 >> (zext<64>(extract<7:0>(v5004)) & 0x3f))
   t69 = (v4980 ^ v4958)
   t70 = (v5027 * v4947)
   t71 = (v5020 ^ v4998)
   t72 = (v5038 * v4987)
   t73 = (v5034 ^ v5045)
   t74 = (v5056 ^ v5049)
   t75 = (v5067 ^ v5065)
   t76 = (v5069 * v5065)
   t77 = (v5080 >> 0x3c)
   t78 = (v5089 >> 0x20)
   t79 = (v5091 >> (zext<64>(extract<7:0>(v5082)) & 0x3f))
   t80 = (v5098 ^ v5076)
   t81 = (v5105 * v5065)
   t82 = (v5112 ^ v5045)
   t83 = (v5123 ^ v5116)
   t84 = (v5125 | v5058)
   t85 = (v4940 ^ v5139)
   t86 = (v5141 * v5139)
   t87 = (v5152 >> 0x3c)
   t88 = (v5161 >> 0x20)
   t89 = (v5163 >> (zext<64>(extract<7:0>(v5154)) & 0x3f))
   t90 = (v5170 ^ v5148)
   t91 = (v5177 * v5139)
   t92 = (v5184 ^ v5045)
   t93 = (v5195 ^ v5188)
   t94 = (v5197 | v5132)
   t95 = concat(0x0, ~(extract<7:0>(v4895)))
   t96 = concat(extract<63:8>(v5204), ((v5209 == 0) ? 0x1 : 0x0))
   t97 = concat(extract<63:8>(v5204), (((v5209 == 0) ? 0x1 : 0x0) & ~(extract<7:0>(v4895))))
   t98 = concat(0x0, (((v5209 == 0) ? 0x1 : 0x0) & ~(extract<7:0>(v4895))))
   t99 = zext<?>(v5246)
  t100 = (v4802 * v5247)
  t101 = (v5255 - v5249)
  t102 = (v5249 + v3491)
  t103 = (v5296 * v5253)
  t104 = (v5304 - v5327)
  t105 = (v5358 + v5327)
  t106 = (v5366 + v5352)
  t107 = (v5762 ^ v5758)
  t108 = (v5764 * v5758)
  t109 = (v5775 >> 0x3c)
  t110 = (v5784 >> 0x20)
  t111 = (v5786 >> (zext<64>(extract<7:0>(v5777)) & 0x3f))
  t112 = (v5802 ^ v5800)
  t113 = (v5806 * v5800)
  t114 = (v5817 >> 0x3c)
  t115 = (v5826 >> 0x20)
  t116 = (v5828 >> (zext<64>(extract<7:0>(v5819)) & 0x3f))
  t117 = (v5793 ^ v5771)
  t118 = (v5842 * v5758)
  t119 = (v5835 ^ v5813)
  t120 = (v5853 * v5800)
  t121 = (v5849 ^ v5860)
  t122 = (v5871 ^ v5864)
  t123 = (v5882 ^ v5880)
  t124 = (v5884 * v5880)
  t125 = (v5895 >> 0x3c)
  t126 = (v5904 >> 0x20)
  t127 = (v5906 >> (zext<64>(extract<7:0>(v5897)) & 0x3f))
  t128 = (v5913 ^ v5891)
  t129 = (v5920 * v5880)
  t130 = (v5927 ^ v5860)
  t131 = (v5938 ^ v5931)
  t132 = (v5940 | v5873)
  t133 = concat(0x0, ((v5996 == 1) ? 0x1 : 0x0))
  t134 = (v6002 ^ v6000)
  t135 = (v6004 * v6000)
  t136 = (v6015 >> 0x3c)
  t137 = (v6024 >> 0x20)
  t138 = (v6026 >> (zext<64>(extract<7:0>(v6017)) & 0x3f))
  t139 = (v6033 ^ v6011)
  t140 = (v6040 * v6000)
  t141 = (v6047 ^ v5860)
  t142 = concat(0x0, ((v6080 == 1) ? 0x1 : 0x0))
  t143 = (v6088 ^ v6086)
  t144 = (v6090 * v6086)
  t145 = (v6101 >> 0x3c)
  t146 = (v6110 >> 0x20)
  t147 = (v6112 >> (zext<64>(extract<7:0>(v6103)) & 0x3f))
  t148 = (v6119 ^ v6097)
  t149 = (v6126 * v6086)
  t150 = (v6133 ^ v5860)
  t151 = (v6173 + v6165)
  t152 = concat(extract<63:8>(v6556), 0x0)
  t153 = concat(0x0, 0x0, 0x0, 0x0, v6802, v6803, v6804, v6805)
  t154 = (v7173 * v7175)
  t155 = (v7177 + v7183)
  t156 = (v7199 * v7175)
  t157 = (v7201 + v7183)
  t158 = (v7183 + v7175)
  t159 = (v7818 * v7792)
  t160 = -(v7792)
  t161 = (v7864 * v7866)
  t162 = (v7856 + v7868)
  t163 = (v8013 - v8017)
  t164 = (v8027 + v8019)
  t165 = (v8039 - v8017)
  t166 = (v8063 + v8055)
  t167 = (v8085 * v8017)
  t168 = (v8159 * v6910)
  t169 = (v8161 - v8176)
  t170 = (v8601 * v8603)
  t171 = (v8609 * v8603)
  t172 = (v8713 * v8693)
  t173 = (v9285 * v9287)
  t174 = (v9877 + v6137)
  t175 = extract<63:56>(v2048)
  t176 = extract<55:48>(v2048)
  t177 = extract<47:40>(v2048)
  t178 = extract<39:32>(v2048)
  t179 = extract<31:24>(v2048)
  t180 = extract<23:16>(v2048)
  t181 = extract<15:8>(v2048)
  t182 = extract<63:56>(v2050)
  t183 = extract<55:48>(v2050)
  t184 = extract<47:40>(v2050)
  t185 = extract<39:32>(v2050)
  t186 = extract<31:24>(v2050)
  t187 = extract<23:16>(v2050)
  t188 = extract<15:8>(v2050)
  t189 = extract<63:56>(v2054)
  t190 = extract<55:48>(v2054)
  t191 = extract<47:40>(v2054)
  t192 = extract<39:32>(v2054)
  t193 = extract<31:24>(v2054)
  t194 = extract<23:16>(v2054)
  t195 = extract<15:8>(v2054)
  t196 = extract<63:56>(v2058)
  t197 = extract<55:48>(v2058)
  t198 = extract<47:40>(v2058)
  t199 = extract<39:32>(v2058)
  t200 = extract<31:24>(v2058)
  t201 = extract<23:16>(v2058)
  t202 = extract<15:8>(v2058)
  t203 = extract<63:56>(v2056)
  t204 = extract<55:48>(v2056)
  t205 = extract<47:40>(v2056)
  t206 = extract<39:32>(v2056)
  t207 = extract<31:24>(v2056)
  t208 = extract<23:16>(v2056)
  t209 = extract<15:8>(v2056)
  t210 = extract<63:56>(v2051)
  t211 = extract<55:48>(v2051)
  t212 = extract<47:40>(v2051)
  t213 = extract<39:32>(v2051)
  t214 = extract<31:24>(v2051)
  t215 = extract<23:16>(v2051)
  t216 = extract<15:8>(v2051)
  t217 = extract<63:56>(v2053)
  t218 = extract<55:48>(v2053)
  t219 = extract<47:40>(v2053)
  t220 = extract<39:32>(v2053)
  t221 = extract<31:24>(v2053)
  t222 = extract<23:16>(v2053)
  t223 = extract<15:8>(v2053)
  t224 = extract<63:56>(v2055)
  t225 = extract<55:48>(v2055)
  t226 = extract<47:40>(v2055)
  t227 = extract<39:32>(v2055)
  t228 = extract<31:24>(v2055)
  t229 = extract<23:16>(v2055)
  t230 = extract<15:8>(v2055)
  t231 = extract<63:56>(v2057)
  t232 = extract<55:48>(v2057)
  t233 = extract<47:40>(v2057)
  t234 = extract<39:32>(v2057)
  t235 = extract<31:24>(v2057)
  t236 = extract<23:16>(v2057)
  t237 = extract<15:8>(v2057)
  t238 = extract<63:56>(v2403)
  t239 = extract<55:48>(v2403)
  t240 = extract<47:40>(v2403)
  t241 = extract<39:32>(v2403)
  t242 = extract<31:24>(v2403)
  t243 = extract<23:16>(v2403)
  t244 = extract<15:8>(v2403)
  t245 = extract<63:56>(v2059)
  t246 = extract<55:48>(v2059)
  t247 = extract<47:40>(v2059)
  t248 = extract<39:32>(v2059)
  t249 = extract<31:24>(v2059)
  t250 = extract<23:16>(v2059)
  t251 = extract<15:8>(v2059)
  t252 = extract<63:56>(v2049)
  t253 = extract<55:48>(v2049)
  t254 = extract<47:40>(v2049)
  t255 = extract<39:32>(v2049)
  t256 = extract<31:24>(v2049)
  t257 = extract<23:16>(v2049)
  t258 = extract<15:8>(v2049)
  t259 = extract<63:56>(v3102)
  t260 = extract<55:48>(v3102)
  t261 = extract<47:40>(v3102)
  t262 = extract<39:32>(v3102)
  t263 = extract<31:24>(v3102)
  t264 = extract<23:16>(v3102)
  t265 = extract<15:8>(v3102)
  t266 = extract<63:56>(v3141)
  t267 = extract<55:48>(v3141)
  t268 = extract<47:40>(v3141)
  t269 = extract<39:32>(v3141)
  t270 = extract<31:24>(v3141)
  t271 = extract<23:16>(v3141)
  t272 = extract<15:8>(v3141)
  t273 = extract<63:56>(v3167)
  t274 = extract<55:48>(v3167)
  t275 = extract<47:40>(v3167)
  t276 = extract<39:32>(v3167)
  t277 = extract<31:24>(v3167)
  t278 = extract<23:16>(v3167)
  t279 = extract<15:8>(v3167)
  t280 = extract<63:56>(v3180)
  t281 = extract<55:48>(v3180)
  t282 = extract<47:40>(v3180)
  t283 = extract<39:32>(v3180)
  t284 = extract<31:24>(v3180)
  t285 = extract<23:16>(v3180)
  t286 = extract<15:8>(v3180)
  t287 = extract<63:56>(v3206)
  t288 = extract<55:48>(v3206)
  t289 = extract<47:40>(v3206)
  t290 = extract<39:32>(v3206)
  t291 = extract<31:24>(v3206)
  t292 = extract<23:16>(v3206)
  t293 = extract<15:8>(v3206)
  t294 = extract<63:56>(v3232)
  t295 = extract<55:48>(v3232)
  t296 = extract<47:40>(v3232)
  t297 = extract<39:32>(v3232)
  t298 = extract<31:24>(v3232)
  t299 = extract<23:16>(v3232)
  t300 = extract<15:8>(v3232)
  t301 = extract<63:56>(v3271)
  t302 = extract<55:48>(v3271)
  t303 = extract<47:40>(v3271)
  t304 = extract<39:32>(v3271)
  t305 = extract<31:24>(v3271)
  t306 = extract<23:16>(v3271)
  t307 = extract<15:8>(v3271)
  t308 = extract<63:56>(v3284)
  t309 = extract<55:48>(v3284)
  t310 = extract<47:40>(v3284)
  t311 = extract<39:32>(v3284)
  t312 = extract<31:24>(v3284)
  t313 = extract<23:16>(v3284)
  t314 = extract<15:8>(v3284)
  t315 = extract<63:56>(v3323)
  t316 = extract<55:48>(v3323)
  t317 = extract<47:40>(v3323)
  t318 = extract<39:32>(v3323)
  t319 = extract<31:24>(v3323)
  t320 = extract<23:16>(v3323)
  t321 = extract<15:8>(v3323)
  t322 = extract<31:0>(v4168)
  t323 = extract<31:0>((0x10 + v4168))
  t324 = ((extract<7:0>((0x10 + v4168)) & 0x10) - 0x1)
  t325 = extract<31:0>(v4463)
  t326 = ((zext<?>(v4358) << 0x5) | (extract<7:0>((0x10 + v4168)) & 0x1f))
  t327 = concat(v3749, v3750, v3751, v4487)
  t328 = (v4554 >> 0xa)
  t329 = extract<31:0>((0x1 + v4555))
  t330 = (v4567 & 0x3ff)
  t331 = (v4559 + extract<31:0>(v4589))
  t332 = (v4591 << 0xa)
  t333 = (v4602 | v4581)
  t334 = (v4554 >> 0x14)
  t335 = (v4567 | v4591)
  t336 = (v4591 & 0x3ff)
  t337 = (extract<31:0>(v4652) & extract<31:0>(v4589))
  t338 = (v4654 + v4622)
  t339 = (v4610 & 0xfffff)
  t340 = (v4630 | v4662)
  t341 = (v4662 << 0x14)
  t342 = (v4673 | v4689)
  t343 = (v4681 & 0x3ff)
  t344 = (v4554 >> 0x1e)
  t345 = (extract<15:0>(v4705) - 0x1)
  t346 = (v4697 & 0x3fffffff)
  t347 = (extract<7:0>(v4713) + zext<?>(v4723))
  t348 = zext<?>(v4747)
  t349 = (v4748 << 0x1e)
  t350 = (v4739 | v4751)
  t351 = extract<63:56>(v4760)
  t352 = extract<55:48>(v4760)
  t353 = extract<47:40>(v4760)
  t354 = extract<39:32>(v4760)
  t355 = extract<31:24>(v4759)
  t356 = extract<23:16>(v4759)
  t357 = extract<15:8>(v4759)
  t358 = zext<?>(v4853)
  t359 = (v4759 - 0x1)
  t360 = ((v4859 + 0xffffffff) + zext<?>(v4870))
  t361 = (v4876 >> 0x18)
  t362 = (v4887 & 0x1)
  t363 = (((v5209 == 0) ? 0x1 : 0x0) & ~(extract<7:0>(v4895)))
  t364 = zext<?>(v5245)
  t365 = extract<63:56>(v5265)
  t366 = extract<55:48>(v5265)
  t367 = extract<47:40>(v5265)
  t368 = extract<39:32>(v5265)
  t369 = extract<31:24>(v5265)
  t370 = extract<23:16>(v5265)
  t371 = extract<15:8>(v5265)
  t372 = extract<63:56>(v5312)
  t373 = extract<55:48>(v5312)
  t374 = extract<47:40>(v5312)
  t375 = extract<39:32>(v5312)
  t376 = extract<31:24>(v5312)
  t377 = extract<23:16>(v5312)
  t378 = extract<15:8>(v5312)
  t379 = extract<63:56>(v5253)
  t380 = extract<55:48>(v5253)
  t381 = extract<47:40>(v5253)
  t382 = extract<39:32>(v5253)
  t383 = extract<31:24>(v5246)
  t384 = extract<23:16>(v5246)
  t385 = extract<15:8>(v5246)
  t386 = extract<63:56>(v5374)
  t387 = extract<55:48>(v5374)
  t388 = extract<47:40>(v5374)
  t389 = extract<39:32>(v5374)
  t390 = extract<31:24>(v5374)
  t391 = extract<23:16>(v5374)
  t392 = extract<15:8>(v5374)
  t393 = (v6058 - v6065)
  t394 = extract<63:56>(v6137)
  t395 = extract<55:48>(v6137)
  t396 = extract<47:40>(v6137)
  t397 = extract<39:32>(v6137)
  t398 = extract<31:24>(v6137)
  t399 = extract<23:16>(v6137)
  t400 = extract<15:8>(v6137)
  t401 = extract<7:0>(v4759)
  t402 = extract<63:56>(v6910)
  t403 = extract<55:48>(v6910)
  t404 = extract<47:40>(v6910)
  t405 = extract<39:32>(v6910)
  t406 = extract<63:56>(v7919)
  t407 = extract<55:48>(v7919)
  t408 = extract<47:40>(v7919)
  t409 = extract<39:32>(v7919)
  t410 = extract<31:24>(v7919)
  t411 = extract<23:16>(v7919)
  t412 = extract<15:8>(v7919)
  t413 = extract<63:56>(v7992)
  t414 = extract<55:48>(v7992)
  t415 = extract<47:40>(v7992)
  t416 = extract<39:32>(v7992)
  t417 = extract<31:24>(v7992)
  t418 = extract<23:16>(v7992)
  t419 = extract<15:8>(v7992)
  t420 = extract<63:56>(v8140)
  t421 = extract<55:48>(v8140)
  t422 = extract<47:40>(v8140)
  t423 = extract<39:32>(v8140)
  t424 = extract<31:24>(v8140)
  t425 = extract<23:16>(v8140)
  t426 = extract<15:8>(v8140)
  t427 = extract<63:56>(v8253)
  t428 = extract<55:48>(v8253)
  t429 = extract<47:40>(v8253)
  t430 = extract<39:32>(v8253)
  t431 = extract<31:24>(v8253)
  t432 = extract<23:16>(v8253)
  t433 = extract<15:8>(v8253)
  t434 = extract<63:56>(v8781)
  t435 = extract<55:48>(v8781)
  t436 = extract<47:40>(v8781)
  t437 = extract<39:32>(v8781)
  t438 = extract<31:24>(v8781)
  t439 = extract<23:16>(v8781)
  t440 = extract<15:8>(v8781)
  t441 = extract<63:56>(v8757)
  t442 = extract<55:48>(v8757)
  t443 = extract<47:40>(v8757)
  t444 = extract<39:32>(v8757)
  t445 = extract<31:24>(v8757)
  t446 = extract<23:16>(v8757)
  t447 = extract<15:8>(v8757)
  t448 = extract<63:56>(v9155)
  t449 = extract<55:48>(v9155)
  t450 = extract<47:40>(v9155)
  t451 = extract<39:32>(v9155)
  t452 = extract<31:24>(v9155)
  t453 = extract<23:16>(v9155)
  t454 = extract<15:8>(v9155)
  t455 = extract<63:56>(v10299)
  t456 = extract<55:48>(v10299)
  t457 = extract<47:40>(v10299)
  t458 = extract<39:32>(v10299)
  t459 = extract<31:24>(v10299)
  t460 = extract<23:16>(v10299)
  t461 = extract<15:8>(v10299)
  t462 = extract<63:56>(v10331)
  t463 = extract<55:48>(v10331)
  t464 = extract<47:40>(v10331)
  t465 = extract<39:32>(v10331)
  t466 = extract<31:24>(v10331)
  t467 = extract<23:16>(v10331)
  t468 = extract<15:8>(v10331)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425aa7ec: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14243428d: mov rbp, rsp
    rbp = v2770;

    // 0x142434297: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x14243429f: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1424342e1: mov rdi, rsi
    rdi = v2852;

    // 0x1424342f2: mov rax, rbx
    rax = v2869;

    // 0x142434305: mov rsi, rcx
    rsi = v2889;

    // 0x142434340: mov r9, r10
    r9 = v2947;

    // 0x142434343: mov r14, r10
    r14 = v2947;

    // 0x142434349: sub r9, rsi
    r9 = v2958;

    // 0x142434370: sub rcx, rsi
    rcx = v2889;

    // 0x142434376: add rdx, rsi
    rdx = v3015;

    // 0x142434379: sub rcx, r11
    rcx = v3007;

    // 0x14243437c: add rdx, r11
    rdx = v3023;

    // 0x142434383: mov r11, rdi
    r11 = v3005;

    // 0x14243438a: add rdx, rcx
    rdx = v3039;

    // 0x14243439a: add r10, qword ptr [r12 + 0x100]
    r10 = t1;

    // 0x1424343a2: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1424343ad: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1424343ce: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1424343e6: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1424343f2: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x142434401: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142434410: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14243441f: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14243442e: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x14243445b: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x14243446a: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x142434494: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1424344f4: add rdx, rsi
    rdx = v3388;

    // 0x1424344f7: mov r9, rbx
    r9 = v2869;

    // 0x14243451c: imul r9, rax
    r9 = v3436;

    // 0x14243452d: mov r11, r15
    r11 = v2792;

    // 0x14243456d: mov r14, rdx
    r14 = v3405;

    // 0x1424345d7: mov r14, rbx
    r14 = v2869;

    // 0x1424345ea: mov r14, r9
    r14 = v3776;

    // 0x1424345ed: mov rax, qword ptr [rbp - 0x18]
    rax = v2852;

    // 0x142434609: sub r15, r14
    r15 = v3812;

    // 0x142434619: sub r9, r14
    r9 = v3776;

    // 0x14243461c: mov rcx, r11
    rcx = v3489;

    // 0x142434629: add rdx, r14
    rdx = v3859;

    // 0x14243462c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2932;

    // 0x142434634: sub r9, r12
    r9 = v3838;

    // 0x142434637: add rdx, r12
    rdx = v3867;

    // 0x14243463a: mov r11, qword ptr [rbp - 0x30]
    r11 = v3005;

    // 0x142434642: add rdx, r9
    rdx = v3889;

    // 0x142434667: mov r9, rbx
    r9 = v2869;

    // 0x142434692: sub r9, r14
    r9 = v3979;

    // 0x1424346a5: add rdx, r14
    rdx = v4005;

    // 0x1424346ac: add rdx, r15
    rdx = v4013;

    // 0x1424346f8: add r14, r15
    r14 = v4090;

    // 0x142434710: mov rdx, rcx
    rdx = v4123;

    // 0x142434713: sub rdx, r10
    rdx = t2;

    // 0x142434720: add r9, rdx
    r9 = t3;

    // 0x142434723: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2822;

    // 0x14243472a: or rdx, rsi
    rdx = v4145;

    // 0x14243472d: imul rdx, r9
    rdx = v4137;

    // 0x14243473b: add r12, r10
    r12 = t4;

    // 0x14243473e: mov r9b, byte ptr [rdx + r12]
    r9 = t5;

    // 0x142434742: mov r10, rcx
    r10 = v4123;

    // 0x142434745: sub r12, rcx
    r12 = t6;

    // 0x14243474c: add r10, r12
    r10 = v4170;

    // 0x14243476b: mov r15, rcx
    r15 = v4194;

    // 0x142434771: mov rax, qword ptr [rbp - 0xd8]
    rax = v3913;

    // 0x142434793: add rdx, rcx
    rdx = v4257;

    // 0x14243479a: add r10, rdx
    r10 = v4184;

    // 0x14243479d: add rdx, r12
    rdx = v4180;

    // 0x1424347a7: mov r12d, r9d
    r12 = t7;

    // 0x1424347aa: and r12b, 0x10
    r12 = t8;

    // 0x1424347ae: lea eax, [r9 + 0x10]
    rax = t9;

    // 0x1424347b2: mov ecx, eax
    rcx = t9;

    // 0x1424347b4: and cl, 0x1f
    rcx = t10;

    // 0x1424347b7: add r12b, al
    r12 = t11;

    // 0x1424347ba: and r12b, 0x1f
    r12 = t12;

    // 0x1424347be: shr r9b, 5
    r9 = t13;

    // 0x1424347c2: and al, 0x10
    rax = t14;

    // 0x1424347c6: adc r9b, 0
    r9 = t15;

    // 0x1424347cd: sbb r9b, 0
    r9 = t15;

    // 0x1424347e2: mov cl, byte ptr [rbp - 1]
    rcx = t16;

    // 0x1424347e5: shl cl, 5
    rcx = t17;

    // 0x1424347e8: or cl, r13b
    rcx = t18;

    // 0x1424347eb: shl r9b, 5
    r9 = t19;

    // 0x1424347ef: add cl, 0x45
    rcx = t20;

    // 0x1424347f4: or r9b, r12b
    r9 = t21;

    // 0x1424347f7: sub dil, r9b
    rdi = t22;

    // 0x1424347fa: mov eax, edi
    rax = t23;

    // 0x1424347fc: mul sil
    rax = t24;

    // 0x1424347ff: add al, r9b
    rax = t25;

    // 0x142434827: mov r13, qword ptr [rbp - 0x38]
    r13 = v3462;

    // 0x14243482b: imul rcx, r13
    rcx = v4509;

    // 0x14243482f: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3489;

    // 0x14243484d: mov eax, dword ptr [rax + rdx]
    rax = t26;

    // 0x142434850: mov edx, eax
    rdx = t26;

    // 0x142434852: shr edx, 0xa
    rdx = t27;

    // 0x142434855: lea ecx, [rax + 1]
    rcx = t28;

    // 0x14243485a: mov edi, ecx
    rdi = t28;

    // 0x142434861: and edi, ebx
    rdi = t29;

    // 0x142434863: sete sil
    rsi = t30;

    // 0x142434867: add edx, esi
    rdx = t31;

    // 0x142434869: mov r8d, edx
    r8 = t31;

    // 0x14243486c: shl r8d, 0xa
    r8 = t32;

    // 0x142434870: or r8d, edi
    r8 = t33;

    // 0x142434873: mov r9, r8
    r9 = v4611;

    // 0x142434876: mov edi, eax
    rdi = t26;

    // 0x142434878: shr edi, 0x14
    rdi = t34;

    // 0x14243487b: or ecx, edx
    rcx = t35;

    // 0x142434886: sete r8b
    r8 = t36;

    // 0x14243488a: and r8d, esi
    r8 = t37;

    // 0x14243488d: add r8d, edi
    r8 = t38;

    // 0x142434895: and r9d, edx
    r9 = t39;

    // 0x142434898: or ecx, r8d
    rcx = t40;

    // 0x14243489b: shl r8d, 0x14
    r8 = t41;

    // 0x14243489f: or r9d, r8d
    r9 = t42;

    // 0x1424348a2: and ecx, ebx
    rcx = t43;

    // 0x1424348a4: shr eax, 0x1e
    rax = t44;

    // 0x1424348ab: adc al, 0
    rax = t45;

    // 0x1424348b2: and r9d, ecx
    r9 = t46;

    // 0x1424348b5: movzx eax, al
    rax = t47;

    // 0x1424348b8: shl eax, 0x1e
    rax = t48;

    // 0x1424348bb: or r9d, eax
    r9 = t49;

    // 0x1424348be: mov rsi, r9
    rsi = v4760;

    // 0x1424348cf: mov r10, r9
    r10 = v4782;

    // 0x1424348f5: mov rax, rdi
    rax = v4812;

    // 0x1424348fb: mov rcx, rdi
    rcx = v4812;

    // 0x1424348fe: sub rcx, rsi
    rcx = t50;

    // 0x142434901: and rcx, r14
    rcx = t51;

    // 0x142434904: mov rdx, rdi
    rdx = v4812;

    // 0x14243490e: adc edx, 0
    rdx = t52;

    // 0x142434914: adc edx, -1
    rdx = t53;

    // 0x142434917: mov eax, edx
    rax = t53;

    // 0x142434919: shr eax, 0x18
    rax = t54;

    // 0x14243491c: and eax, 1
    rax = t55;

    // 0x142434925: xor bl, al
    rbx = t56;

    // 0x14243492a: xor bl, al
    rbx = t56;

    // 0x14243492c: shl rdx, 0x27
    rdx = t57;

    // 0x142434930: or rdx, rcx
    rdx = t58;

    // 0x14243493d: mov rax, rdx
    rax = v4940;

    // 0x142434940: xor rax, r12
    rax = t59;

    // 0x142434943: imul rax, r12
    rax = t60;

    // 0x142434947: mov rcx, rax
    rcx = v4958;

    // 0x14243494a: shr rcx, 0x3c
    rcx = t61;

    // 0x14243494e: mov r14, rax
    r14 = v4958;

    // 0x142434951: shr r14, 0x20
    r14 = t62;

    // 0x142434955: shr r14, cl
    r14 = t63;

    // 0x142434962: mov rsi, rdx
    rsi = v4940;

    // 0x142434965: xor rsi, r8
    rsi = t64;

    // 0x142434968: imul rsi, r8
    rsi = t65;

    // 0x14243496c: mov rcx, rsi
    rcx = v4998;

    // 0x14243496f: shr rcx, 0x3c
    rcx = t66;

    // 0x142434973: mov r11, rsi
    r11 = v4998;

    // 0x142434976: shr r11, 0x20
    r11 = t67;

    // 0x14243497a: shr r11, cl
    r11 = t68;

    // 0x14243497d: xor r14, rax
    r14 = t69;

    // 0x142434980: imul r14, r12
    r14 = t70;

    // 0x142434984: xor r11, rsi
    r11 = t71;

    // 0x142434987: imul r11, r8
    r11 = t72;

    // 0x14243498b: xor r14, r11
    r14 = t73;

    // 0x142434998: xor rax, r14
    rax = t74;

    // 0x1424349a5: mov r8, rdx
    r8 = v4940;

    // 0x1424349a8: xor r8, rsi
    r8 = t75;

    // 0x1424349ab: imul r8, rsi
    r8 = t76;

    // 0x1424349af: mov rcx, r8
    rcx = v5076;

    // 0x1424349b2: shr rcx, 0x3c
    rcx = t77;

    // 0x1424349b6: mov r14, r8
    r14 = v5076;

    // 0x1424349b9: shr r14, 0x20
    r14 = t78;

    // 0x1424349bd: shr r14, cl
    r14 = t79;

    // 0x1424349c0: xor r14, r8
    r14 = t80;

    // 0x1424349c3: imul r14, rsi
    r14 = t81;

    // 0x1424349c7: xor r14, r11
    r14 = t82;

    // 0x1424349d4: xor rsi, r14
    rsi = t83;

    // 0x1424349d7: or rsi, rax
    rsi = t84;

    // 0x1424349e4: xor rdx, rax
    rdx = t85;

    // 0x1424349e7: imul rdx, rax
    rdx = t86;

    // 0x1424349eb: mov rcx, rdx
    rcx = v5148;

    // 0x1424349ee: shr rcx, 0x3c
    rcx = t87;

    // 0x1424349f2: mov r8, rdx
    r8 = v5148;

    // 0x1424349f5: shr r8, 0x20
    r8 = t88;

    // 0x1424349f9: shr r8, cl
    r8 = t89;

    // 0x1424349fc: xor r8, rdx
    r8 = t90;

    // 0x1424349ff: imul r8, rax
    r8 = t91;

    // 0x142434a03: xor r8, r11
    r8 = t92;

    // 0x142434a10: xor rax, r8
    rax = t93;

    // 0x142434a13: or rax, rsi
    rax = t94;

    // 0x142434a16: not bl
    rbx = t95;

    // 0x142434a18: setne al
    rax = t96;

    // 0x142434a1b: and al, bl
    rax = t97;

    // 0x142434a1f: xor cl, al
    rcx = t98;

    // 0x142434a24: xor cl, al
    rcx = t98;

    // 0x142434a26: movzx eax, cl
    rax = t99;

    // 0x142434a29: imul r10, rax
    r10 = t100;

    // 0x142434a2d: mov rdx, rax
    rdx = v5247;

    // 0x142434a30: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3436;

    // 0x142434a34: sub rcx, r10
    rcx = t101;

    // 0x142434a37: add r10, qword ptr [rbp - 0x48]
    r10 = t102;

    // 0x142434a49: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3794;

    // 0x142434a57: imul rcx, r13
    rcx = v5257;

    // 0x142434a5f: imul r9, rdx
    r9 = t103;

    // 0x142434a63: mov r12, rdx
    r12 = v5253;

    // 0x142434a6a: sub rax, r9
    rax = t104;

    // 0x142434a6d: imul rax, r13
    rax = v5344;

    // 0x142434a71: mov rcx, rdi
    rcx = v5286;

    // 0x142434a77: add rcx, r9
    rcx = t105;

    // 0x142434a7a: add rcx, rax
    rcx = t106;

    // 0x142434a8b: mov rax, qword ptr [rbp - 0xa8]
    rax = v3219;

    // 0x142434a92: mov rdi, rax
    rdi = v5395;

    // 0x142434a95: xor rdi, rdx
    rdi = v5393;

    // 0x142434a9c: mov rcx, rdi
    rcx = v5406;

    // 0x142434aa3: mov rsi, rdi
    rsi = v5406;

    // 0x142434ab7: mov r9, rax
    r9 = v5395;

    // 0x142434aba: mov r10, rax
    r10 = v5395;

    // 0x142434abd: xor r9, r8
    r9 = v5435;

    // 0x142434ac4: mov rcx, r9
    rcx = v5448;

    // 0x142434acb: mov rax, r9
    rax = v5448;

    // 0x142434afd: mov rdi, r10
    rdi = v5439;

    // 0x142434b00: xor rdi, rsi
    rdi = v5516;

    // 0x142434b07: mov rcx, rdi
    rcx = v5527;

    // 0x142434b0e: mov r8, rdi
    r8 = v5527;

    // 0x142434b39: mov r8, r10
    r8 = v5439;

    // 0x142434b3c: xor r8, rsi
    r8 = v5583;

    // 0x142434b43: mov rcx, r8
    rcx = v5594;

    // 0x142434b4a: mov r9, r8
    r9 = v5594;

    // 0x142434b7e: mov r8, r10
    r8 = v5439;

    // 0x142434b81: xor r8, rdi
    r8 = v5666;

    // 0x142434b88: mov rcx, r8
    rcx = v5677;

    // 0x142434b8f: mov r9, r8
    r9 = v5677;

    // 0x142434bba: mov r10, rax
    r10 = v5738;

    // 0x142434bce: mov rax, qword ptr [rbp - 0x68]
    rax = v3323;

    // 0x142434bd2: mov rdi, rax
    rdi = v5760;

    // 0x142434bd5: xor rdi, r8
    rdi = t107;

    // 0x142434bd8: imul rdi, r8
    rdi = t108;

    // 0x142434bdc: mov rcx, rdi
    rcx = v5771;

    // 0x142434bdf: shr rcx, 0x3c
    rcx = t109;

    // 0x142434be3: mov rsi, rdi
    rsi = v5771;

    // 0x142434be6: shr rsi, 0x20
    rsi = t110;

    // 0x142434bea: shr rsi, cl
    rsi = t111;

    // 0x142434bf7: mov r11, rax
    r11 = v5760;

    // 0x142434bfa: mov r14, rax
    r14 = v5760;

    // 0x142434bfd: xor r11, r9
    r11 = t112;

    // 0x142434c00: imul r11, r9
    r11 = t113;

    // 0x142434c04: mov rcx, r11
    rcx = v5813;

    // 0x142434c07: shr rcx, 0x3c
    rcx = t114;

    // 0x142434c0b: mov rax, r11
    rax = v5813;

    // 0x142434c0e: shr rax, 0x20
    rax = t115;

    // 0x142434c12: shr rax, cl
    rax = t116;

    // 0x142434c15: xor rsi, rdi
    rsi = t117;

    // 0x142434c18: imul rsi, r8
    rsi = t118;

    // 0x142434c1c: xor rax, r11
    rax = t119;

    // 0x142434c1f: imul rax, r9
    rax = t120;

    // 0x142434c23: xor rsi, rax
    rsi = t121;

    // 0x142434c30: xor r11, rsi
    r11 = t122;

    // 0x142434c3d: mov rdi, r14
    rdi = v5804;

    // 0x142434c40: xor rdi, rsi
    rdi = t123;

    // 0x142434c43: imul rdi, rsi
    rdi = t124;

    // 0x142434c47: mov rcx, rdi
    rcx = v5891;

    // 0x142434c4a: shr rcx, 0x3c
    rcx = t125;

    // 0x142434c4e: mov r8, rdi
    r8 = v5891;

    // 0x142434c51: shr r8, 0x20
    r8 = t126;

    // 0x142434c55: shr r8, cl
    r8 = t127;

    // 0x142434c58: xor r8, rdi
    r8 = t128;

    // 0x142434c5b: imul r8, rsi
    r8 = t129;

    // 0x142434c5f: xor r8, rax
    r8 = t130;

    // 0x142434c6c: xor rcx, r8
    rcx = t131;

    // 0x142434c73: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2794;

    // 0x142434c7c: mov r15, rdi
    r15 = v5951;

    // 0x142434c7f: mov r10, qword ptr [rbp - 0x18]
    r10 = v2852;

    // 0x142434c94: sub r8, rdx
    r8 = v5977;

    // 0x142434c9b: or rcx, r11
    rcx = t132;

    // 0x142434c9e: sete bl
    rbx = t133;

    // 0x142434cab: mov rdi, r14
    rdi = v5804;

    // 0x142434cae: xor rdi, rsi
    rdi = t134;

    // 0x142434cb1: imul rdi, rsi
    rdi = t135;

    // 0x142434cb5: mov rcx, rdi
    rcx = v6011;

    // 0x142434cb8: shr rcx, 0x3c
    rcx = t136;

    // 0x142434cbc: mov r9, rdi
    r9 = v6011;

    // 0x142434cbf: shr r9, 0x20
    r9 = t137;

    // 0x142434cc3: shr r9, cl
    r9 = t138;

    // 0x142434cc6: xor r9, rdi
    r9 = t139;

    // 0x142434cc9: imul r9, rsi
    r9 = t140;

    // 0x142434cd0: xor r9, rax
    r9 = t141;

    // 0x142434ce2: sete sil
    rsi = t142;

    // 0x142434ce6: mov r11, rsi
    r11 = v6082;

    // 0x142434cf3: mov rdi, r14
    rdi = v5804;

    // 0x142434cf6: xor rdi, rsi
    rdi = t143;

    // 0x142434cf9: imul rdi, rsi
    rdi = t144;

    // 0x142434cfd: mov rcx, rdi
    rcx = v6097;

    // 0x142434d00: shr rcx, 0x3c
    rcx = t145;

    // 0x142434d04: mov r9, rdi
    r9 = v6097;

    // 0x142434d07: shr r9, 0x20
    r9 = t146;

    // 0x142434d0b: shr r9, cl
    r9 = t147;

    // 0x142434d0e: xor r9, rdi
    r9 = t148;

    // 0x142434d11: imul r9, rsi
    r9 = t149;

    // 0x142434d15: xor r9, rax
    r9 = t150;

    // 0x142434d1f: add r8, rdx
    r8 = v5947;

    // 0x142434d22: mov rax, r9
    rax = v6137;

    // 0x142434d25: sub rax, r8
    rax = v6163;

    // 0x142434d32: add r13, rax
    r13 = t151;

    // 0x142434d4a: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3364;

    // 0x142434d51: mov rsi, r9
    rsi = v6205;

    // 0x142434d54: xor rsi, rdx
    rsi = v6203;

    // 0x142434d5b: mov rcx, rsi
    rcx = v6216;

    // 0x142434d62: mov rax, rsi
    rax = v6216;

    // 0x142434d69: shr rax, cl
    rax = v6231;

    // 0x142434d79: mov rdi, r9
    rdi = v6205;

    // 0x142434d7c: mov r10, r9
    r10 = v6205;

    // 0x142434d7f: xor rdi, rsi
    rdi = v6252;

    // 0x142434d86: mov rcx, rdi
    rcx = v6265;

    // 0x142434d8d: mov r9, rdi
    r9 = v6265;

    // 0x142434dc6: mov rsi, r10
    rsi = v6256;

    // 0x142434dc9: xor rsi, rdx
    rsi = v6336;

    // 0x142434dd0: mov rcx, rsi
    rcx = v6347;

    // 0x142434dd7: mov rdi, rsi
    rdi = v6347;

    // 0x142434e0a: mov rsi, r10
    rsi = v6256;

    // 0x142434e0d: xor rsi, rdx
    rsi = v6410;

    // 0x142434e14: mov rcx, rsi
    rcx = v6421;

    // 0x142434e1b: mov rdi, rsi
    rdi = v6421;

    // 0x142434e47: add r13, r8
    r13 = v6155;

    // 0x142434e4f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2932;

    // 0x142434e63: sub rsi, r13
    rsi = v6530;

    // 0x142434e78: sub r8, rax
    r8 = v6546;

    // 0x142434e7b: mov ecx, r12d
    rcx = t99;

    // 0x142434e7e: and cl, dl
    rcx = t152;

    // 0x142434e8e: add rax, r8
    rax = v6578;

    // 0x142434e9b: sub r10, rax
    r10 = v6590;

    // 0x142434ea8: mov r11, qword ptr [rbp - 0x90]
    r11 = v3154;

    // 0x142434eaf: mov rdi, r11
    rdi = v6602;

    // 0x142434eb9: mov rcx, rdi
    rcx = v6613;

    // 0x142434ec0: mov rdx, rdi
    rdx = v6613;

    // 0x142434ed4: mov rax, r11
    rax = v6602;

    // 0x142434ede: mov rcx, rax
    rcx = v6653;

    // 0x142434ee5: mov r12, rax
    r12 = v6653;

    // 0x142434f00: mov r15, qword ptr [rbp - 0x30]
    r15 = v3005;

    // 0x142434f32: mov rdi, r11
    rdi = v6602;

    // 0x142434f3c: mov rcx, rdi
    rcx = v6766;

    // 0x142434f43: mov r9, rdi
    r9 = v6766;

    // 0x142434f4d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4760;

    // 0x142434f5b: mov r12, qword ptr [rbp - 0x88]
    r12 = v4533;

    // 0x142434f8b: mov rdi, r11
    rdi = v6602;

    // 0x142434f95: mov rcx, rdi
    rcx = v6849;

    // 0x142434f9c: mov r9, rdi
    r9 = v6849;

    // 0x142434fbd: mov rax, qword ptr [rbp - 0x80]
    rax = v5265;

    // 0x142434fc1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5312;

    // 0x142434fc5: mov eax, dword ptr [rcx + rax]
    rax = t49;

    // 0x142434fd9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5374;

    // 0x142434fdd: mov rax, qword ptr [rax + rcx]
    rax = t153;

    // 0x142434ffe: mov rcx, r11
    rcx = v6955;

    // 0x142435005: mov r9, r11
    r9 = v6955;

    // 0x142435020: mov rax, r9
    rax = v6995;

    // 0x142435023: sub rax, r13
    rax = v7013;

    // 0x142435026: sub rax, rsi
    rax = v7015;

    // 0x142435029: sub rax, r8
    rax = v7023;

    // 0x14243502c: sub rax, r10
    rax = v7031;

    // 0x14243503c: add r13, qword ptr [rbp - 0xe8]
    r13 = v3089;

    // 0x142435043: add r13, rsi
    r13 = v7057;

    // 0x142435046: add r13, r8
    r13 = v7065;

    // 0x142435049: add r13, r10
    r13 = v7073;

    // 0x142435057: mov r9, r15
    r9 = v6706;

    // 0x142435061: mov r11, rax
    r11 = v7109;

    // 0x142435075: add r13, rcx
    r13 = v7135;

    // 0x142435089: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2794;

    // 0x14243509d: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3102;

    // 0x1424350a1: imul rcx, rdi
    rcx = t154;

    // 0x1424350b2: add rcx, rax
    rcx = t155;

    // 0x1424350bf: imul rsi, rdi
    rsi = t156;

    // 0x1424350c3: add rsi, rax
    rsi = t157;

    // 0x1424350c6: add rax, rdi
    rax = t158;

    // 0x1424350ce: sub rsi, rcx
    rsi = v7205;

    // 0x1424350d1: sub rax, rcx
    rax = v7213;

    // 0x1424350d4: add rcx, rdx
    rcx = v7166;

    // 0x1424350d7: mov r10, qword ptr [rbp - 0x38]
    r10 = v6185;

    // 0x1424350df: sub rax, rsi
    rax = v7233;

    // 0x1424350e2: add rcx, rsi
    rcx = v7241;

    // 0x1424350f2: mov rsi, r11
    rsi = v7120;

    // 0x1424350f5: or rsi, qword ptr [rbp - 0x58]
    rsi = v6715;

    // 0x1424350fd: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6565;

    // 0x142435104: or rcx, qword ptr [rbp - 0x18]
    rcx = v6512;

    // 0x14243510f: or rcx, rsi
    rcx = v7283;

    // 0x14243511d: add rdx, rax
    rdx = v7273;

    // 0x142435120: mov rax, qword ptr [rbp - 0x70]
    rax = v2673;

    // 0x142435135: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3128;

    // 0x14243513c: mov rsi, rdi
    rsi = v7377;

    // 0x14243514d: mov rax, rdi
    rax = v7377;

    // 0x14243515a: add rdx, rsi
    rdx = v7381;

    // 0x14243515d: mov r15, qword ptr [rbp - 0x120]
    r15 = v3115;

    // 0x142435168: add rcx, rdx
    rcx = v7405;

    // 0x142435177: mov rax, qword ptr [rbp - 0x50]
    rax = v2932;

    // 0x14243517d: mov rsi, rdx
    rsi = v7447;

    // 0x142435184: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5253;

    // 0x14243518a: mov rax, r8
    rax = v7164;

    // 0x14243519f: or r8, qword ptr [rbp - 0xc0]
    r8 = v2822;

    // 0x1424351a6: mov rax, r8
    rax = v7512;

    // 0x1424351a9: or rax, r10
    rax = v7519;

    // 0x1424351ac: or rax, rsi
    rax = v7521;

    // 0x1424351af: or rax, rdx
    rax = v7528;

    // 0x1424351b2: mov r10, rax
    r10 = v7535;

    // 0x1424351bc: mov rsi, rax
    rsi = v7548;

    // 0x1424351bf: mov r9, rdx
    r9 = v7549;

    // 0x1424351c2: add r9, r10
    r9 = v7544;

    // 0x1424351cf: mov r12, r9
    r12 = v7557;

    // 0x1424351e7: mov r11, rax
    r11 = v7579;

    // 0x1424351ea: mov r10, rdx
    r10 = v7580;

    // 0x1424351ed: add r10, rbx
    r10 = v7575;

    // 0x1424351f0: add r10, r12
    r10 = v7569;

    // 0x1424351f3: add r11, qword ptr [rbp - 0xf0]
    r11 = v7389;

    // 0x142435225: mov rax, rdi
    rax = v7377;

    // 0x14243522b: mov rcx, rax
    rcx = v7653;

    // 0x14243522e: add rdx, rbx
    rdx = v7645;

    // 0x142435235: add r15, rdx
    r15 = v7660;

    // 0x14243524a: mov rax, rsi
    rax = v7553;

    // 0x142435250: add rdx, r13
    rdx = v7686;

    // 0x142435253: add rdx, r9
    rdx = v7682;

    // 0x142435256: add rax, rcx
    rax = v7658;

    // 0x142435268: add rax, r11
    rax = v7604;

    // 0x14243526e: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2673;

    // 0x14243527a: mov r15, qword ptr [rbp - 0x48]
    r15 = v5959;

    // 0x14243527e: mov rdx, r15
    rdx = v7788;

    // 0x142435281: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3141;

    // 0x1424352a8: add rax, rsi
    rax = v7792;

    // 0x1424352b5: imul rdx, rsi
    rdx = t159;

    // 0x1424352b9: add rdx, rcx
    rdx = v7820;

    // 0x1424352bc: mov r14, qword ptr [rbp - 0x38]
    r14 = v6185;

    // 0x1424352c4: add rax, rdx
    rax = v7810;

    // 0x1424352c7: sub rcx, rdx
    rcx = v7806;

    // 0x1424352ca: mov rdx, rcx
    rdx = v7846;

    // 0x1424352cd: sub rdx, rsi
    rdx = t160;

    // 0x1424352da: mov r9, qword ptr [rbp - 0x10]
    r9 = v4760;

    // 0x1424352de: imul rsi, r9
    rsi = t161;

    // 0x1424352e2: add rdx, rsi
    rdx = t162;

    // 0x1424352e5: mov r10, qword ptr [rbp - 0x18]
    r10 = v6512;

    // 0x1424352ed: add rax, rdx
    rax = v7838;

    // 0x1424352f0: sub rcx, rdx
    rcx = v7846;

    // 0x1424352f3: mov r13, qword ptr [rbp - 0x98]
    r13 = v6565;

    // 0x1424352fa: mov rdx, r13
    rdx = v7902;

    // 0x1424352fd: or rdx, qword ptr [rbp - 0x60]
    rdx = v7283;

    // 0x142435305: mov r12, rdx
    r12 = v7906;

    // 0x142435308: add rcx, rax
    rcx = v7886;

    // 0x14243530b: mov rdx, rdi
    rdx = v7764;

    // 0x142435312: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6715;

    // 0x142435316: or r8, rdi
    r8 = v7512;

    // 0x142435319: mov r11, qword ptr [rbp - 0x28]
    r11 = v7109;

    // 0x14243531d: or r8, r11
    r8 = v7942;

    // 0x142435320: or r8, r14
    r8 = v7951;

    // 0x142435323: mov r9, r14
    r9 = v7832;

    // 0x142435326: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v7303;

    // 0x14243532d: or r8, rbx
    r8 = v7958;

    // 0x14243533a: imul rax, r8
    rax = v7976;

    // 0x14243534b: imul rcx, qword ptr [rbp - 0x138]
    rcx = v3167;

    // 0x142435357: mov r14, rdx
    r14 = v7927;

    // 0x142435364: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3489;

    // 0x14243536f: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3180;

    // 0x142435376: sub rax, rsi
    rax = t163;

    // 0x142435383: add rcx, rax
    rcx = t164;

    // 0x142435398: sub rax, rsi
    rax = t165;

    // 0x14243539b: sub rax, rcx
    rax = v8047;

    // 0x1424353a8: add rdx, rax
    rdx = t166;

    // 0x1424353af: add rdx, rcx
    rdx = v8043;

    // 0x1424353bc: imul rax, rsi
    rax = t167;

    // 0x1424353c0: lea rcx, [rdx + rsi]
    rcx = v8017;

    // 0x1424353c4: sub rax, rdx
    rax = v8087;

    // 0x1424353ca: or rbx, rdi
    rbx = v7940;

    // 0x1424353d1: add rcx, rdx
    rcx = v8091;

    // 0x1424353d4: sub rax, rdx
    rax = v8093;

    // 0x1424353db: add rax, rcx
    rax = v8120;

    // 0x1424353ef: imul rax, qword ptr [rbp - 0x108]
    rax = t168;

    // 0x1424353f7: mov rcx, r9
    rcx = v7965;

    // 0x1424353fa: mov rdi, r15
    rdi = v7788;

    // 0x1424353fd: or rcx, r15
    rcx = v7788;

    // 0x142435400: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3206;

    // 0x142435419: add rdx, rsi
    rdx = v8176;

    // 0x14243541c: sub rax, rsi
    rax = t169;

    // 0x14243542d: add rax, rsi
    rax = v8196;

    // 0x142435434: add rdx, rax
    rdx = v8188;

    // 0x142435437: sub rsi, rax
    rsi = v8206;

    // 0x142435442: add rsi, rdx
    rsi = v8222;

    // 0x14243544c: mov rax, r15
    rax = v7788;

    // 0x14243544f: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3219;

    // 0x142435468: add rcx, rsi
    rcx = v8274;

    // 0x142435487: add rdx, rsi
    rdx = v8302;

    // 0x14243548e: add rcx, rdx
    rcx = v8314;

    // 0x142435491: sub rsi, rdx
    rsi = v8302;

    // 0x142435494: mov r15, qword ptr [rbp - 0x100]
    r15 = v7321;

    // 0x14243549f: add rsi, rcx
    rsi = v8318;

    // 0x1424354a9: mov rax, rdi
    rax = v8167;

    // 0x1424354ac: or rax, r11
    rax = v7949;

    // 0x1424354af: or rax, r9
    rax = v7965;

    // 0x1424354b2: or rax, rbx
    rax = v8109;

    // 0x1424354b5: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3232;

    // 0x1424354bc: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3364;

    // 0x1424354c3: sub rcx, rdx
    rcx = v8382;

    // 0x1424354ca: add rax, rdx
    rax = v8384;

    // 0x1424354d4: mov rcx, rdi
    rcx = v8167;

    // 0x1424354d7: mov r14, rdi
    r14 = v8167;

    // 0x1424354da: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3245;

    // 0x142435501: add rax, rsi
    rax = v8421;

    // 0x142435520: add rcx, rdi
    rcx = v8435;

    // 0x142435527: add rax, rcx
    rax = v8467;

    // 0x14243552a: sub rdi, rcx
    rdi = v8435;

    // 0x14243552d: add rdx, rdi
    rdx = v8479;

    // 0x142435534: add rax, rdx
    rax = v8495;

    // 0x142435537: sub rdi, rdx
    rdi = v8479;

    // 0x14243553e: add rdi, rax
    rdi = v8499;

    // 0x142435541: mov rcx, r14
    rcx = v8419;

    // 0x142435544: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3258;

    // 0x14243556b: add rax, rdx
    rax = v8529;

    // 0x14243557c: add rcx, r11
    rcx = v8543;

    // 0x142435583: mov r12, r9
    r12 = v7965;

    // 0x142435586: add rax, rcx
    rax = v8569;

    // 0x142435589: sub r11, rcx
    r11 = v8543;

    // 0x14243558c: mov rcx, r11
    rcx = v8583;

    // 0x14243558f: sub rcx, rdx
    rcx = v8591;

    // 0x14243559c: mov r9, qword ptr [rbp - 0x10]
    r9 = v4760;

    // 0x1424355a0: imul rdx, r9
    rdx = t170;

    // 0x1424355ae: imul rsi, r9
    rsi = t171;

    // 0x1424355b2: add rdx, rcx
    rdx = v8605;

    // 0x1424355b5: add rsi, rcx
    rsi = v8611;

    // 0x1424355bc: add rax, rdx
    rax = v8631;

    // 0x1424355bf: sub rsi, rdx
    rsi = v8623;

    // 0x1424355c2: sub r11, rdx
    r11 = v8583;

    // 0x1424355c9: add rax, rsi
    rax = v8659;

    // 0x1424355cc: sub r11, rsi
    r11 = v8651;

    // 0x1424355d4: add r11, rax
    r11 = v8663;

    // 0x1424355d7: mov rax, r14
    rax = v8419;

    // 0x1424355da: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3271;

    // 0x1424355f3: add rcx, rsi
    rcx = v8693;

    // 0x142435600: imul rdx, rsi
    rdx = t172;

    // 0x142435612: add rdx, rbx
    rdx = v8715;

    // 0x142435619: add rcx, rdx
    rcx = v8705;

    // 0x14243561c: sub rbx, rdx
    rbx = v8721;

    // 0x142435623: add rbx, rcx
    rbx = v8737;

    // 0x142435630: imul rax, r8
    rax = v8765;

    // 0x142435641: imul rcx, qword ptr [rbp - 0x160]
    rcx = v3284;

    // 0x14243564d: mov r8, r14
    r8 = v8419;

    // 0x142435650: mov r12, qword ptr [rbp - 0x168]
    r12 = v3297;

    // 0x142435665: mov rax, r8
    rax = v8800;

    // 0x14243566b: mov r10, rax
    r10 = v8808;

    // 0x14243567c: add rdx, rax
    rdx = v8817;

    // 0x14243567f: mov rcx, r14
    rcx = v8419;

    // 0x142435682: mov r15, qword ptr [rbp - 0x78]
    r15 = v3310;

    // 0x14243568e: add rsi, rdx
    rsi = v8821;

    // 0x142435691: add r10, r12
    r10 = v8798;

    // 0x1424356a1: mov rax, r12
    rax = v8798;

    // 0x1424356a7: mov r9, rax
    r9 = v8869;

    // 0x1424356b8: add rdx, rax
    rdx = v8878;

    // 0x1424356bf: add r14, rdx
    r14 = v8882;

    // 0x1424356da: mov rax, r8
    rax = v8800;

    // 0x1424356e0: mov r8, rax
    r8 = v8912;

    // 0x1424356e3: add rdx, r15
    rdx = v8904;

    // 0x1424356ea: add rcx, rdx
    rcx = v8919;

    // 0x1424356ed: add r9, rax
    r9 = v8912;

    // 0x1424356f3: mov r13, qword ptr [rbp - 0x70]
    r13 = v2673;

    // 0x1424356fe: mov rax, qword ptr [rbp - 0x38]
    rax = v6185;

    // 0x14243570a: add r10, r9
    r10 = v8974;

    // 0x142435728: mov rax, r12
    rax = v8798;

    // 0x14243572e: add rdx, r15
    rdx = v8996;

    // 0x142435731: mov r15, qword ptr [rbp - 0x78]
    r15 = v3310;

    // 0x142435739: add rdi, rdx
    rdi = v9009;

    // 0x14243573c: sub r8, r9
    r8 = v8917;

    // 0x14243573f: sbb rcx, r14
    rcx = v8931;

    // 0x142435742: add rax, r8
    rax = v9031;

    // 0x142435748: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7447;

    // 0x142435754: add r10, rax
    r10 = v9069;

    // 0x142435761: sub r8, rax
    r8 = v9031;

    // 0x142435764: sbb rcx, rdi
    rcx = v9039;

    // 0x14243576e: mov r9, qword ptr [rbp - 0x40]
    r9 = v7485;

    // 0x142435772: mov rdi, r9
    rdi = v9127;

    // 0x14243577d: add r10, r9
    r10 = v9135;

    // 0x142435783: mov rax, qword ptr [rbp - 0x10]
    rax = v8781;

    // 0x1424357a6: mov rax, r12
    rax = v8798;

    // 0x1424357ac: add rdx, r11
    rdx = v9170;

    // 0x1424357af: mov r11, r15
    r11 = v9017;

    // 0x1424357b6: add r11, rdx
    r11 = v9183;

    // 0x1424357b9: add rax, r8
    rax = v9100;

    // 0x1424357bf: sub rax, r9
    rax = v9205;

    // 0x1424357c2: sbb r11, rdi
    r11 = v9213;

    // 0x1424357c5: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7636;

    // 0x1424357d1: add rax, r10
    rax = v9139;

    // 0x1424357ec: mov r12, qword ptr [rbp - 0x68]
    r12 = v3323;

    // 0x1424357f0: imul rax, r12
    rax = t173;

    // 0x1424357f4: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3913;

    // 0x1424357fb: sub rax, rcx
    rax = v9289;

    // 0x1424357fe: mov r9, qword ptr [rbp - 0x48]
    r9 = v5959;

    // 0x142435806: add rax, rcx
    rax = v9293;

    // 0x142435809: sub r12, rax
    r12 = v9287;

    // 0x14243580c: mov r13, qword ptr [rbp - 0x38]
    r13 = v6185;

    // 0x142435810: mov rcx, r13
    rcx = v9325;

    // 0x142435817: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6927;

    // 0x14243581b: sub rdx, rax
    rdx = v9333;

    // 0x14243581e: add rax, rcx
    rax = v9329;

    // 0x142435821: sub rdx, rcx
    rdx = v9335;

    // 0x142435824: sub r12, rcx
    r12 = v9317;

    // 0x14243582c: add rax, rdx
    rax = v9367;

    // 0x14243582f: mov rcx, r12
    rcx = v9359;

    // 0x142435832: sub rcx, rdx
    rcx = v9379;

    // 0x14243583a: add rcx, rax
    rcx = v9371;

    // 0x142435841: mov rdi, r9
    rdi = v9303;

    // 0x142435844: mov r15, qword ptr [rbp - 0x170]
    r15 = v3336;

    // 0x142435859: mov rax, rdi
    rax = v9416;

    // 0x14243585f: mov rcx, rax
    rcx = v9424;

    // 0x142435870: add rdx, rax
    rdx = v9433;

    // 0x142435873: mov r14, qword ptr [rbp - 0x178]
    r14 = v3349;

    // 0x142435882: add rsi, rdx
    rsi = v9437;

    // 0x142435885: add rcx, r15
    rcx = v9414;

    // 0x142435895: mov rax, r15
    rax = v9414;

    // 0x14243589b: mov r8, rax
    r8 = v9483;

    // 0x1424358ac: add rdx, rax
    rdx = v9492;

    // 0x1424358b3: add r10, rdx
    r10 = v9496;

    // 0x1424358ce: mov rax, rdi
    rax = v9416;

    // 0x1424358d4: mov rdi, rax
    rdi = v9526;

    // 0x1424358d7: add rdx, r11
    rdx = v9518;

    // 0x1424358de: add r9, rdx
    r9 = v9533;

    // 0x1424358e1: add r8, rax
    r8 = v9526;

    // 0x1424358e7: mov r12, qword ptr [rbp - 0x70]
    r12 = v2673;

    // 0x1424358eb: mov rax, qword ptr [rbp - 0x78]
    rax = v9255;

    // 0x1424358ff: add rcx, r8
    rcx = v9588;

    // 0x14243591d: mov rax, r15
    rax = v9414;

    // 0x142435923: add rdx, rbx
    rdx = v9610;

    // 0x14243592a: add r11, rdx
    r11 = v9623;

    // 0x14243592d: sub rdi, r8
    rdi = v9531;

    // 0x142435930: sbb r9, r10
    r9 = v9545;

    // 0x142435933: add rax, rdi
    rax = v9643;

    // 0x142435939: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7447;

    // 0x142435945: add rcx, rax
    rcx = v9681;

    // 0x14243594b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v9393;

    // 0x142435957: sub rdi, rax
    rdi = v9643;

    // 0x14243595a: sbb r9, r11
    r9 = v9651;

    // 0x14243595d: mov rax, qword ptr [rbp - 0x40]
    rax = v7485;

    // 0x142435961: mov r8, rax
    r8 = v9730;

    // 0x14243596c: add rcx, rax
    rcx = v9738;

    // 0x14243596f: mov rbx, rax
    rbx = v9738;

    // 0x14243598d: mov rax, r15
    rax = v9414;

    // 0x142435993: add rdx, r10
    rdx = v9762;

    // 0x142435996: mov r10, r14
    r10 = v9445;

    // 0x14243599d: add r10, rdx
    r10 = v9775;

    // 0x1424359a0: add rax, rdi
    rax = v9714;

    // 0x1424359a6: sub rax, rbx
    rax = v9797;

    // 0x1424359a9: sbb r10, r8
    r10 = v9805;

    // 0x1424359ac: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7636;

    // 0x1424359b8: add rax, rcx
    rax = v9742;

    // 0x1424359d8: add rax, qword ptr [rbp - 0x110]
    rax = t174;

    // 0x1424359ed: sub rcx, rax
    rcx = v9891;

    // 0x1424359f0: mov r8, qword ptr [rbp - 0x18]
    r8 = v6512;

    // 0x1424359f8: add rcx, rax
    rcx = v9887;

    // 0x142435a05: sub rax, rcx
    rax = v9915;

    // 0x142435a08: mov r9, qword ptr [rbp - 0x98]
    r9 = v6565;

    // 0x142435a13: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3089;

    // 0x142435a1a: lea rdx, [rax + rdi]
    rdx = v9931;

    // 0x142435a1e: add rdx, rcx
    rdx = v9933;

    // 0x142435a2e: add rcx, rdi
    rcx = v9931;

    // 0x142435a31: add rcx, rax
    rcx = v9953;

    // 0x142435a41: mov r11, qword ptr [rbp - 0x28]
    r11 = v7109;

    // 0x142435a49: add rax, rsi
    rax = v9971;

    // 0x142435a7a: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5738;

    // 0x142435a9d: add rcx, rdx
    rcx = v10047;

    // 0x142435aa5: sub rdx, rcx
    rdx = v10043;

    // 0x142435ab2: add rsi, rdx
    rsi = v10069;

    // 0x142435ab9: sub rdx, rsi
    rdx = v10061;

    // 0x142435ac6: add rdi, rdx
    rdi = v10091;

    // 0x142435acd: sub rdx, rdi
    rdx = v10083;

    // 0x142435ada: add r8, rdx
    r8 = v10113;

    // 0x142435ae8: sub rdx, r8
    rdx = v10105;

    // 0x142435af5: add r9, rdx
    r9 = v10143;

    // 0x142435afd: sub rdx, r9
    rdx = v10135;

    // 0x142435b0a: add r10, rdx
    r10 = v10165;

    // 0x142435b11: add rax, qword ptr [rbp - 0xe0]
    rax = v3193;

    // 0x142435b18: add rax, rcx
    rax = v10179;

    // 0x142435b1b: add rax, rsi
    rax = v10187;

    // 0x142435b1e: add rax, rdi
    rax = v10195;

    // 0x142435b21: add rax, r8
    rax = v10203;

    // 0x142435b24: add rax, r9
    rax = v10211;

    // 0x142435b27: add rax, r10
    rax = v10219;

    // 0x142435b45: pop rbp
    rbp = v2057;

    // 0x1403ac5d2: mov rsp, r12
    rsp = v9569;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7343;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7919;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7992;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8140;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8253;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8340;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8398;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8519;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8683;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8757;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9155;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9701;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400cc804: mov r9, rdx
    r9 = v10335;

    // 0x1400cc80b: mov rdi, r9
    rdi = v10395;

    // 0x1400cc812: mov rcx, r9
    rcx = v10395;

    // 0x1400cc81c: xor rdi, r9
    rdi = v10417;

    // 0x1400cc823: xor rdi, rdx
    rdi = v10431;

    // 0x1400cc840: xor r8, rcx
    r8 = v10450;

    // 0x1400cc847: lea rsi, [rsp + 0x20]
    rsi = 0x7fff001fefe0;

    // 0x1400cc883: mov rax, qword ptr [r8 + rax]
    rax = 0x0;

    // 0x1400cc89f: xor r8, rdx
    r8 = v10518;

    // 0x1400cc8a2: xor r8, r9
    r8 = v10520;

    // 0x1400cc8af: and r9, rcx
    r9 = 0x0;

    // 0x1400cc8b2: shr rcx, 0x30
    rcx = 0x0;

    // 0x1400cc8cb: sub r10, rdx
    r10 = v10556;

    // 0x1400cc8ce: mov rdx, rax
    rdx = v10510;

    // 0x1400cc8d1: call r10
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t175;
    *(uint8_t*)0x7fff001fee4e = t176;
    *(uint8_t*)0x7fff001fee4d = t177;
    *(uint8_t*)0x7fff001fee4c = t178;
    *(uint8_t*)0x7fff001fee4b = t179;
    *(uint8_t*)0x7fff001fee4a = t180;
    *(uint8_t*)0x7fff001fee49 = t181;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t182;
    *(uint8_t*)0x7fff001fee76 = t183;
    *(uint8_t*)0x7fff001fee75 = t184;
    *(uint8_t*)0x7fff001fee74 = t185;
    *(uint8_t*)0x7fff001fee73 = t186;
    *(uint8_t*)0x7fff001fee72 = t187;
    *(uint8_t*)0x7fff001fee71 = t188;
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
    *(uint8_t*)0x7fff001fee97 = t189;
    *(uint8_t*)0x7fff001fee96 = t190;
    *(uint8_t*)0x7fff001fee95 = t191;
    *(uint8_t*)0x7fff001fee94 = t192;
    *(uint8_t*)0x7fff001fee93 = t193;
    *(uint8_t*)0x7fff001fee92 = t194;
    *(uint8_t*)0x7fff001fee91 = t195;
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
    *(uint8_t*)0x7fff001feecf = t196;
    *(uint8_t*)0x7fff001feece = t197;
    *(uint8_t*)0x7fff001feecd = t198;
    *(uint8_t*)0x7fff001feecc = t199;
    *(uint8_t*)0x7fff001feecb = t200;
    *(uint8_t*)0x7fff001feeca = t201;
    *(uint8_t*)0x7fff001feec9 = t202;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t203;
    *(uint8_t*)0x7fff001fee26 = t204;
    *(uint8_t*)0x7fff001fee25 = t205;
    *(uint8_t*)0x7fff001fee24 = t206;
    *(uint8_t*)0x7fff001fee23 = t207;
    *(uint8_t*)0x7fff001fee22 = t208;
    *(uint8_t*)0x7fff001fee21 = t209;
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
    *(uint8_t*)0x7fff001fef2f = t210;
    *(uint8_t*)0x7fff001fef2e = t211;
    *(uint8_t*)0x7fff001fef2d = t212;
    *(uint8_t*)0x7fff001fef2c = t213;
    *(uint8_t*)0x7fff001fef2b = t214;
    *(uint8_t*)0x7fff001fef2a = t215;
    *(uint8_t*)0x7fff001fef29 = t216;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t217;
    *(uint8_t*)0x7fff001fef3e = t218;
    *(uint8_t*)0x7fff001fef3d = t219;
    *(uint8_t*)0x7fff001fef3c = t220;
    *(uint8_t*)0x7fff001fef3b = t221;
    *(uint8_t*)0x7fff001fef3a = t222;
    *(uint8_t*)0x7fff001fef39 = t223;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t224;
    *(uint8_t*)0x7fff001fef46 = t225;
    *(uint8_t*)0x7fff001fef45 = t226;
    *(uint8_t*)0x7fff001fef44 = t227;
    *(uint8_t*)0x7fff001fef43 = t228;
    *(uint8_t*)0x7fff001fef42 = t229;
    *(uint8_t*)0x7fff001fef41 = t230;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t231;
    *(uint8_t*)0x7fff001fef66 = t232;
    *(uint8_t*)0x7fff001fef65 = t233;
    *(uint8_t*)0x7fff001fef64 = t234;
    *(uint8_t*)0x7fff001fef63 = t235;
    *(uint8_t*)0x7fff001fef62 = t236;
    *(uint8_t*)0x7fff001fef61 = t237;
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
    *(uint8_t*)0x7fff001fef97 = t238;
    *(uint8_t*)0x7fff001fef96 = t239;
    *(uint8_t*)0x7fff001fef95 = t240;
    *(uint8_t*)0x7fff001fef94 = t241;
    *(uint8_t*)0x7fff001fef93 = t242;
    *(uint8_t*)0x7fff001fef92 = t243;
    *(uint8_t*)0x7fff001fef91 = t244;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t245;
    *(uint8_t*)0x7fff001fef9e = t246;
    *(uint8_t*)0x7fff001fef9d = t247;
    *(uint8_t*)0x7fff001fef9c = t248;
    *(uint8_t*)0x7fff001fef9b = t249;
    *(uint8_t*)0x7fff001fef9a = t250;
    *(uint8_t*)0x7fff001fef99 = t251;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t252;
    *(uint8_t*)0x7fff001fefb6 = t253;
    *(uint8_t*)0x7fff001fefb5 = t254;
    *(uint8_t*)0x7fff001fefb4 = t255;
    *(uint8_t*)0x7fff001fefb3 = t256;
    *(uint8_t*)0x7fff001fefb2 = t257;
    *(uint8_t*)0x7fff001fefb1 = t258;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x140399b8a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425aa7fd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425aa80e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14243428c: push rbp
    *(uint8_t*)0x7fff001fee37 = t231;
    *(uint8_t*)0x7fff001fee36 = t232;
    *(uint8_t*)0x7fff001fee35 = t233;
    *(uint8_t*)0x7fff001fee34 = t234;
    *(uint8_t*)0x7fff001fee33 = t235;
    *(uint8_t*)0x7fff001fee32 = t236;
    *(uint8_t*)0x7fff001fee31 = t237;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1424342c0: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfdf657ae8e0200b5;

    // 0x1424342c7: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2822;

    // 0x1424342da: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfdf657ae8e0200b6;

    // 0x1424342e4: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2852;

    // 0x142434316: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd8110c8eb0f7ad89;

    // 0x142434328: cmp r8, r9
    *(bytes<0>*)<sym> = 0xd8110c8eb0f7ad8a;

    // 0x14243432f: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v2932;

    // 0x142434369: cmp r8, r9
    *(bytes<0>*)<sym> = 0x512722f2beee7ccc;

    // 0x142434386: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3005;

    // 0x1424343a6: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0xde;
    *(uint8_t*)0x7fff001fed4e = 0x94;
    *(uint8_t*)0x7fff001fed4d = 0x4c;
    *(uint8_t*)0x7fff001fed4c = 0xa1;
    *(uint8_t*)0x7fff001fed4b = 0x7f;
    *(uint8_t*)0x7fff001fed4a = 0x13;
    *(uint8_t*)0x7fff001fed49 = 0xe5;
    *(uint64_t*)0x7fff001fed48 = v3089;

    // 0x1424343b2: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t259;
    *(uint8_t*)0x7fff001fedd6 = t260;
    *(uint8_t*)0x7fff001fedd5 = t261;
    *(uint8_t*)0x7fff001fedd4 = t262;
    *(uint8_t*)0x7fff001fedd3 = t263;
    *(uint8_t*)0x7fff001fedd2 = t264;
    *(uint8_t*)0x7fff001fedd1 = t265;
    *(uint64_t*)0x7fff001fedd0 = v3102;

    // 0x1424343bb: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3115;

    // 0x1424343c7: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3128;

    // 0x1424343d3: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t266;
    *(uint8_t*)0x7fff001fed06 = t267;
    *(uint8_t*)0x7fff001fed05 = t268;
    *(uint8_t*)0x7fff001fed04 = t269;
    *(uint8_t*)0x7fff001fed03 = t270;
    *(uint8_t*)0x7fff001fed02 = t271;
    *(uint8_t*)0x7fff001fed01 = t272;
    *(uint64_t*)0x7fff001fed00 = v3141;

    // 0x1424343df: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v3154;

    // 0x1424343eb: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t273;
    *(uint8_t*)0x7fff001fecfe = t274;
    *(uint8_t*)0x7fff001fecfd = t275;
    *(uint8_t*)0x7fff001fecfc = t276;
    *(uint8_t*)0x7fff001fecfb = t277;
    *(uint8_t*)0x7fff001fecfa = t278;
    *(uint8_t*)0x7fff001fecf9 = t279;
    *(uint64_t*)0x7fff001fecf8 = v3167;

    // 0x1424343fa: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t280;
    *(uint8_t*)0x7fff001fecf6 = t281;
    *(uint8_t*)0x7fff001fecf5 = t282;
    *(uint8_t*)0x7fff001fecf4 = t283;
    *(uint8_t*)0x7fff001fecf3 = t284;
    *(uint8_t*)0x7fff001fecf2 = t285;
    *(uint8_t*)0x7fff001fecf1 = t286;
    *(uint64_t*)0x7fff001fecf0 = v3180;

    // 0x142434409: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3193;

    // 0x142434418: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t287;
    *(uint8_t*)0x7fff001fecee = t288;
    *(uint8_t*)0x7fff001feced = t289;
    *(uint8_t*)0x7fff001fecec = t290;
    *(uint8_t*)0x7fff001feceb = t291;
    *(uint8_t*)0x7fff001fecea = t292;
    *(uint8_t*)0x7fff001fece9 = t293;
    *(uint64_t*)0x7fff001fece8 = v3206;

    // 0x142434427: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3219;

    // 0x142434436: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t294;
    *(uint8_t*)0x7fff001fece6 = t295;
    *(uint8_t*)0x7fff001fece5 = t296;
    *(uint8_t*)0x7fff001fece4 = t297;
    *(uint8_t*)0x7fff001fece3 = t298;
    *(uint8_t*)0x7fff001fece2 = t299;
    *(uint8_t*)0x7fff001fece1 = t300;
    *(uint64_t*)0x7fff001fece0 = v3232;

    // 0x142434445: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3245;

    // 0x142434454: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3258;

    // 0x142434463: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t301;
    *(uint8_t*)0x7fff001fecde = t302;
    *(uint8_t*)0x7fff001fecdd = t303;
    *(uint8_t*)0x7fff001fecdc = t304;
    *(uint8_t*)0x7fff001fecdb = t305;
    *(uint8_t*)0x7fff001fecda = t306;
    *(uint8_t*)0x7fff001fecd9 = t307;
    *(uint64_t*)0x7fff001fecd8 = v3271;

    // 0x142434472: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t308;
    *(uint8_t*)0x7fff001fecd6 = t309;
    *(uint8_t*)0x7fff001fecd5 = t310;
    *(uint8_t*)0x7fff001fecd4 = t311;
    *(uint8_t*)0x7fff001fecd3 = t312;
    *(uint8_t*)0x7fff001fecd2 = t313;
    *(uint8_t*)0x7fff001fecd1 = t314;
    *(uint64_t*)0x7fff001fecd0 = v3284;

    // 0x142434481: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3297;

    // 0x142434490: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3310;

    // 0x14243449c: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t315;
    *(uint8_t*)0x7fff001fedce = t316;
    *(uint8_t*)0x7fff001fedcd = t317;
    *(uint8_t*)0x7fff001fedcc = t318;
    *(uint8_t*)0x7fff001fedcb = t319;
    *(uint8_t*)0x7fff001fedca = t320;
    *(uint8_t*)0x7fff001fedc9 = t321;
    *(uint64_t*)0x7fff001fedc8 = v3323;

    // 0x1424344a8: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3336;

    // 0x1424344b7: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3349;

    // 0x1424344cb: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3364;

    // 0x1424344fa: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v2956;

    // 0x14243450e: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3436;

    // 0x142434518: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3462;

    // 0x142434533: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3491;

    // 0x142434555: cmp r14w, si
    *(bytes<0>*)<sym> = 0x107;

    // 0x142434574: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x14243457e: cmp si, r15w
    *(bytes<0>*)<sym> = 0x88;

    // 0x1424345ab: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x8c;

    // 0x1424345ae: cmp r13w, r12w
    *(bytes<0>*)<sym> = 0x2d5;

    // 0x1424345b7: mov dword ptr [rbp - 0x10], edx
    *(uint32_t*)0x7fff001fee20 = 0x8c;

    // 0x142434602: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3794;

    // 0x14243461f: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v3489;

    // 0x142434653: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3913;

    // 0x14243466a: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v2869;

    // 0x1424346b9: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x29;
    *(uint8_t*)0x7fff001fed96 = 0x3d;
    *(uint8_t*)0x7fff001fed95 = 0xab;
    *(uint8_t*)0x7fff001fed94 = 0xc0;
    *(uint8_t*)0x7fff001fed93 = 0xc9;
    *(uint8_t*)0x7fff001fed92 = 0xe5;
    *(uint8_t*)0x7fff001fed91 = 0x37;
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x142434705: mov qword ptr [r9 + rdx], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xc;
    *(uint8_t*)0x7fff001ff009 = 0xc7;
    *(uint64_t*)0x7fff001ff008 = v4102;

    // 0x142434787: cmp rdx, r15
    *(bytes<0>*)<sym> = v4213;

    // 0x1424347a7: mov r12d, r9d
    *(bytes<0>*)<sym> = t322;

    // 0x1424347ae: lea eax, [r9 + 0x10]
    *(bytes<0>*)<sym> = t323;

    // 0x1424347c4: cmp al, 1
    *(bytes<0>*)<sym> = t324;

    // 0x1424347ca: cmp cl, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424347fa: mov eax, edi
    *(bytes<0>*)<sym> = t325;

    // 0x142434802: mov byte ptr [rdx + r10], al
    *(uint8_t*)0x7fff001fecb0 = t326;
    *(uint8_t*)0x7fff001fecb0 = t326;

    // 0x14243483c: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4533;

    // 0x14243484d: mov eax, dword ptr [rax + rdx]
    *(bytes<0>*)<sym> = t327;

    // 0x142434852: shr edx, 0xa
    *(bytes<0>*)<sym> = t328;

    // 0x142434855: lea ecx, [rax + 1]
    *(bytes<0>*)<sym> = t329;

    // 0x142434861: and edi, ebx
    *(bytes<0>*)<sym> = t330;

    // 0x142434867: add edx, esi
    *(bytes<0>*)<sym> = t331;

    // 0x14243486c: shl r8d, 0xa
    *(bytes<0>*)<sym> = t332;

    // 0x142434870: or r8d, edi
    *(bytes<0>*)<sym> = t333;

    // 0x142434878: shr edi, 0x14
    *(bytes<0>*)<sym> = t334;

    // 0x14243487b: or ecx, edx
    *(bytes<0>*)<sym> = t335;

    // 0x142434880: test edx, 0x3ff
    *(bytes<0>*)<sym> = t336;

    // 0x14243488a: and r8d, esi
    *(bytes<0>*)<sym> = t337;

    // 0x14243488d: add r8d, edi
    *(bytes<0>*)<sym> = t338;

    // 0x142434895: and r9d, edx
    *(bytes<0>*)<sym> = t339;

    // 0x142434898: or ecx, r8d
    *(bytes<0>*)<sym> = t340;

    // 0x14243489b: shl r8d, 0x14
    *(bytes<0>*)<sym> = t341;

    // 0x14243489f: or r9d, r8d
    *(bytes<0>*)<sym> = t342;

    // 0x1424348a2: and ecx, ebx
    *(bytes<0>*)<sym> = t343;

    // 0x1424348a4: shr eax, 0x1e
    *(bytes<0>*)<sym> = t344;

    // 0x1424348a7: cmp cx, 1
    *(bytes<0>*)<sym> = t345;

    // 0x1424348b2: and r9d, ecx
    *(bytes<0>*)<sym> = t346;

    // 0x1424348b5: movzx eax, al
    *(bytes<0>*)<sym> = t347;
    *(bytes<0>*)<sym> = t348;

    // 0x1424348b8: shl eax, 0x1e
    *(bytes<0>*)<sym> = t349;

    // 0x1424348bb: or r9d, eax
    *(bytes<0>*)<sym> = t350;

    // 0x1424348c1: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t351;
    *(uint8_t*)0x7fff001fee26 = t352;
    *(uint8_t*)0x7fff001fee25 = t353;
    *(uint8_t*)0x7fff001fee24 = t354;
    *(uint8_t*)0x7fff001fee23 = t355;
    *(uint8_t*)0x7fff001fee22 = t356;
    *(uint8_t*)0x7fff001fee21 = t357;
    *(uint64_t*)0x7fff001fee20 = v4760;

    // 0x14243490b: cmp rcx, rax
    *(bytes<0>*)<sym> = v4835;

    // 0x14243490e: adc edx, 0
    *(bytes<0>*)<sym> = t358;

    // 0x142434911: cmp esi, 1
    *(bytes<0>*)<sym> = t359;

    // 0x142434914: adc edx, -1
    *(bytes<0>*)<sym> = t360;

    // 0x142434919: shr eax, 0x18
    *(bytes<0>*)<sym> = t361;

    // 0x14243491c: and eax, 1
    *(bytes<0>*)<sym> = t362;

    // 0x142434a26: movzx eax, cl
    *(bytes<0>*)<sym> = t363;
    *(bytes<0>*)<sym> = t364;

    // 0x142434a3b: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t365;
    *(uint8_t*)0x7fff001fedb6 = t366;
    *(uint8_t*)0x7fff001fedb5 = t367;
    *(uint8_t*)0x7fff001fedb4 = t368;
    *(uint8_t*)0x7fff001fedb3 = t369;
    *(uint8_t*)0x7fff001fedb2 = t370;
    *(uint8_t*)0x7fff001fedb1 = t371;
    *(uint64_t*)0x7fff001fedb0 = v5265;

    // 0x142434a5b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t372;
    *(uint8_t*)0x7fff001fee0e = t373;
    *(uint8_t*)0x7fff001fee0d = t374;
    *(uint8_t*)0x7fff001fee0c = t375;
    *(uint8_t*)0x7fff001fee0b = t376;
    *(uint8_t*)0x7fff001fee0a = t377;
    *(uint8_t*)0x7fff001fee09 = t378;
    *(uint64_t*)0x7fff001fee08 = v5312;

    // 0x142434a66: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t379;
    *(uint8_t*)0x7fff001fedf6 = t380;
    *(uint8_t*)0x7fff001fedf5 = t381;
    *(uint8_t*)0x7fff001fedf4 = t382;
    *(uint8_t*)0x7fff001fedf3 = t383;
    *(uint8_t*)0x7fff001fedf2 = t384;
    *(uint8_t*)0x7fff001fedf1 = t385;
    *(uint64_t*)0x7fff001fedf0 = v5253;

    // 0x142434a7d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t386;
    *(uint8_t*)0x7fff001fee16 = t387;
    *(uint8_t*)0x7fff001fee15 = t388;
    *(uint8_t*)0x7fff001fee14 = t389;
    *(uint8_t*)0x7fff001fee13 = t390;
    *(uint8_t*)0x7fff001fee12 = t391;
    *(uint8_t*)0x7fff001fee11 = t392;
    *(uint64_t*)0x7fff001fee10 = v5374;

    // 0x142434bad: cmp r9, rax
    *(bytes<0>*)<sym> = 0x4602178fa5586958;

    // 0x142434bbd: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5738;

    // 0x142434c86: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5959;

    // 0x142434cdf: cmp r9, rcx
    *(bytes<0>*)<sym> = t393;

    // 0x142434d18: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t394;
    *(uint8_t*)0x7fff001fed26 = t395;
    *(uint8_t*)0x7fff001fed25 = t396;
    *(uint8_t*)0x7fff001fed24 = t397;
    *(uint8_t*)0x7fff001fed23 = t398;
    *(uint8_t*)0x7fff001fed22 = t399;
    *(uint8_t*)0x7fff001fed21 = t400;
    *(uint64_t*)0x7fff001fed20 = v6137;

    // 0x142434d3c: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6185;

    // 0x142434db3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd258e2d8217d1b52;

    // 0x142434db9: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x142434df5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xabd6e21a8f7e5570;

    // 0x142434dfc: mov byte ptr [rbp - 5], r9b
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x142434e3e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xab7640f42b706dcd;

    // 0x142434e44: mov byte ptr [rbp - 4], cl
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x142434e55: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6512;

    // 0x142434e83: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6565;

    // 0x142434f0a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6715;

    // 0x142434f1f: cmp r12, rax
    *(bytes<0>*)<sym> = 0x9da12e27e53ede55;

    // 0x142434f25: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x142434f62: mov dword ptr [r14 + r12], ecx
    *(uint8_t*)0x7fff001fecb3 = t355;
    *(uint8_t*)0x7fff001fecb2 = t356;
    *(uint8_t*)0x7fff001fecb1 = t357;
    *(uint8_t*)0x7fff001fecb0 = t401;
    *(uint32_t*)0x7fff001fecb0 = v4759;

    // 0x142434f7a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x48665eae02dcb981;

    // 0x142434fba: cmp r9, rax
    *(bytes<0>*)<sym> = 0x449fefdfbff1d30;

    // 0x142434fc8: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t402;
    *(uint8_t*)0x7fff001fed2e = t403;
    *(uint8_t*)0x7fff001fed2d = t404;
    *(uint8_t*)0x7fff001fed2c = t405;
    *(uint8_t*)0x7fff001fed2b = t355;
    *(uint8_t*)0x7fff001fed2a = t356;
    *(uint8_t*)0x7fff001fed29 = t357;
    *(uint64_t*)0x7fff001fed28 = v6910;

    // 0x142434fe1: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = v6802;
    *(uint8_t*)0x7fff001fedb2 = v6803;
    *(uint8_t*)0x7fff001fedb1 = v6804;
    *(uint64_t*)0x7fff001fedb0 = v6927;

    // 0x142434fe9: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142435019: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x8d;
    *(uint8_t*)0x7fff001feda6 = 0xaf;
    *(uint8_t*)0x7fff001feda5 = 0x6a;
    *(uint8_t*)0x7fff001feda4 = 0xe7;
    *(uint8_t*)0x7fff001feda3 = 0x47;
    *(uint8_t*)0x7fff001feda2 = 0xd7;
    *(uint8_t*)0x7fff001feda1 = 0x2;
    *(uint64_t*)0x7fff001feda0 = v6995;

    // 0x142435064: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7109;

    // 0x142435078: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0xa3;
    *(uint8_t*)0x7fff001fedae = 0xde;
    *(uint8_t*)0x7fff001fedad = 0xb7;
    *(uint8_t*)0x7fff001fedac = 0xb0;
    *(uint8_t*)0x7fff001fedab = 0x1c;
    *(uint8_t*)0x7fff001fedaa = 0x16;
    *(uint8_t*)0x7fff001feda9 = 0xe7;
    *(uint64_t*)0x7fff001feda8 = v7143;

    // 0x1424350f9: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7283;

    // 0x142435108: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7303;

    // 0x142435112: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7321;

    // 0x142435124: mov qword ptr [rax], r13
    *(uint8_t*)0x7fff001fee47 = 0xa3;
    *(uint8_t*)0x7fff001fee46 = 0xde;
    *(uint8_t*)0x7fff001fee45 = 0xb7;
    *(uint8_t*)0x7fff001fee44 = 0xb0;
    *(uint8_t*)0x7fff001fee43 = 0x1c;
    *(uint8_t*)0x7fff001fee42 = 0x16;
    *(uint8_t*)0x7fff001fee41 = 0xe7;
    *(uint64_t*)0x7fff001fee40 = v7143;

    // 0x142435127: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7343;

    // 0x142435153: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7389;

    // 0x142435180: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7447;

    // 0x142435192: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7485;

    // 0x14243525c: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7636;

    // 0x142435272: mov qword ptr [rdi + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7748;

    // 0x142435276: mov qword ptr [rdi + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v7756;

    // 0x14243530e: mov qword ptr [rdi + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t406;
    *(uint8_t*)0x7fff001fee76 = t407;
    *(uint8_t*)0x7fff001fee75 = t408;
    *(uint8_t*)0x7fff001fee74 = t409;
    *(uint8_t*)0x7fff001fee73 = t410;
    *(uint8_t*)0x7fff001fee72 = t411;
    *(uint8_t*)0x7fff001fee71 = t412;
    *(uint64_t*)0x7fff001fee70 = v7919;

    // 0x142435353: mov qword ptr [rdx + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t413;
    *(uint8_t*)0x7fff001fee96 = t414;
    *(uint8_t*)0x7fff001fee95 = t415;
    *(uint8_t*)0x7fff001fee94 = t416;
    *(uint8_t*)0x7fff001fee93 = t417;
    *(uint8_t*)0x7fff001fee92 = t418;
    *(uint8_t*)0x7fff001fee91 = t419;
    *(uint64_t*)0x7fff001fee90 = v7992;

    // 0x1424353de: mov qword ptr [r14 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t420;
    *(uint8_t*)0x7fff001feece = t421;
    *(uint8_t*)0x7fff001feecd = t422;
    *(uint8_t*)0x7fff001feecc = t423;
    *(uint8_t*)0x7fff001feecb = t424;
    *(uint8_t*)0x7fff001feeca = t425;
    *(uint8_t*)0x7fff001feec9 = t426;
    *(uint64_t*)0x7fff001feec8 = v8140;

    // 0x14243543a: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7917;

    // 0x142435445: mov qword ptr [r14 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t427;
    *(uint8_t*)0x7fff001fef2e = t428;
    *(uint8_t*)0x7fff001fef2d = t429;
    *(uint8_t*)0x7fff001fef2c = t430;
    *(uint8_t*)0x7fff001fef2b = t431;
    *(uint8_t*)0x7fff001fef2a = t432;
    *(uint8_t*)0x7fff001fef29 = t433;
    *(uint64_t*)0x7fff001fef28 = v8253;

    // 0x1424354a2: mov qword ptr [r14 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8340;

    // 0x1424354cd: mov qword ptr [r14 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v8398;

    // 0x142435649: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t434;
    *(uint8_t*)0x7fff001fee26 = t435;
    *(uint8_t*)0x7fff001fee25 = t436;
    *(uint8_t*)0x7fff001fee24 = t437;
    *(uint8_t*)0x7fff001fee23 = t438;
    *(uint8_t*)0x7fff001fee22 = t439;
    *(uint8_t*)0x7fff001fee21 = t440;
    *(uint64_t*)0x7fff001fee20 = v8781;

    // 0x1424356f7: mov qword ptr [r13 + 0x108], rdi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8519;

    // 0x14243575a: mov qword ptr [r13 + 0x128], r11
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8683;

    // 0x142435767: mov qword ptr [r13 + 0x150], rbx
    *(uint8_t*)0x7fff001fef97 = t441;
    *(uint8_t*)0x7fff001fef96 = t442;
    *(uint8_t*)0x7fff001fef95 = t443;
    *(uint8_t*)0x7fff001fef94 = t444;
    *(uint8_t*)0x7fff001fef93 = t445;
    *(uint8_t*)0x7fff001fef92 = t446;
    *(uint8_t*)0x7fff001fef91 = t447;
    *(uint64_t*)0x7fff001fef90 = v8757;

    // 0x142435787: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t448;
    *(uint8_t*)0x7fff001fef9e = t449;
    *(uint8_t*)0x7fff001fef9d = t450;
    *(uint8_t*)0x7fff001fef9c = t451;
    *(uint8_t*)0x7fff001fef9b = t452;
    *(uint8_t*)0x7fff001fef9a = t453;
    *(uint8_t*)0x7fff001fef99 = t454;
    *(uint64_t*)0x7fff001fef98 = v9155;

    // 0x1424357d7: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9255;

    // 0x1424357db: mov qword ptr [r13 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9247;

    // 0x14243583d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9393;

    // 0x1424358ef: mov qword ptr [r12 + 0x168], rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9571;

    // 0x14243594f: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9701;

    // 0x1424359be: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v9839;

    // 0x1424359c6: mov qword ptr [r12 + 0x180], r10
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v9847;

    // 0x142435a4c: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xd8;
    *(uint8_t*)0x7fff001fefde = 0xdb;
    *(uint8_t*)0x7fff001fefdd = 0xb0;
    *(uint8_t*)0x7fff001fefdc = 0x1a;
    *(uint8_t*)0x7fff001fefdb = 0x14;
    *(uint8_t*)0x7fff001fefda = 0x25;
    *(uint8_t*)0x7fff001fefd9 = 0xc1;
    *(uint64_t*)0x7fff001fefd8 = v9985;

    // 0x142435a68: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10014;

    // 0x1403ac5d5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xc5;
    *(uint64_t*)0x7fff001fee38 = 0x1403ac5da;

    // 0x1403ac5e2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xc5;
    *(uint64_t*)0x7fff001feff8 = 0x1403ac5e6;

    // 0x1400cc7f2: push rsi
    *(uint8_t*)0x7fff001feff7 = t455;
    *(uint8_t*)0x7fff001feff6 = t456;
    *(uint8_t*)0x7fff001feff5 = t457;
    *(uint8_t*)0x7fff001feff4 = t458;
    *(uint8_t*)0x7fff001feff3 = t459;
    *(uint8_t*)0x7fff001feff2 = t460;
    *(uint8_t*)0x7fff001feff1 = t461;
    *(uint64_t*)0x7fff001feff0 = v10299;

    // 0x1400cc7f3: push rdi
    *(uint8_t*)0x7fff001fefef = t462;
    *(uint8_t*)0x7fff001fefee = t463;
    *(uint8_t*)0x7fff001fefed = t464;
    *(uint8_t*)0x7fff001fefec = t465;
    *(uint8_t*)0x7fff001fefeb = t466;
    *(uint8_t*)0x7fff001fefea = t467;
    *(uint8_t*)0x7fff001fefe9 = t468;
    *(uint64_t*)0x7fff001fefe8 = v10331;

    // 0x1400cc84c: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001fefe7 = 0xa5;
    *(uint8_t*)0x7fff001fefe6 = 0x67;
    *(uint8_t*)0x7fff001fefe5 = 0xbd;
    *(uint8_t*)0x7fff001fefe4 = 0x56;
    *(uint8_t*)0x7fff001fefe3 = 0xe8;
    *(uint8_t*)0x7fff001fefe2 = 0xef;
    *(uint8_t*)0x7fff001fefe1 = 0x7f;
    *(uint64_t*)0x7fff001fefe0 = v10459;

    // 0x1400cc8d1: call r10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0xc;
    *(uint8_t*)0x7fff001fefb9 = 0xc8;
    *(uint64_t*)0x7fff001fefb8 = 0x1400cc8d4;

    // 0x33b461fc733efb61: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
