# Devirtualized pseudocode — chain driver_1403f8129

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f8129` |
| seed | `0xe123dd75eecc6caf` |
| insns_emulated | `3949` |
| expected_insns | `1341` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x61f5b968455a4c9c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1285 |
| raw mem_writes | 6422 |
| stmts after lifting | 2773 |
| constant-only writes before fold | 1463 |
| constant-only writes after fold  | 1463 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 858 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7cda44b3c40de832
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x61f5b968455a4c9e
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2844)
    t2 = zext<?>(v2847)
    t3 = zext<?>(v2862)
    t4 = zext<?>(v2865)
    t5 = (v2873 >> 0x1d)
    t6 = zext<?>(v2882)
    t7 = zext<?>(v2885)
    t8 = concat(0x0, ((v2911 == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v2919)
   t10 = (v2933 << 0x1d)
   t11 = (v2866 | v2935)
   t12 = (v2949 >> 0x3a)
   t13 = concat(extract<63:8>(v2403), ((v2974 == 1) ? 0x1 : 0x0))
   t14 = concat(0x0, (((v2911 == 1) ? 0x1 : 0x0) & ((v2974 == 1) ? 0x1 : 0x0)))
   t15 = concat(0x0, ((((v2911 == 1) ? 0x1 : 0x0) & ((v2974 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2962)))
   t16 = zext<?>(v2994)
   t17 = (v2995 << 0x3a)
   t18 = (v2942 & v3004)
   t19 = (v3006 - v3013)
   t20 = (v3015 + v2997)
   t21 = zext<?>(v3289)
   t22 = zext<?>(v3292)
   t23 = concat(0x0, ((v3309 == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v3317)
   t25 = (v3320 << 0x1d)
   t26 = (v3293 | v3322)
   t27 = concat(extract<63:8>(v3318), ((v3341 == 1) ? 0x1 : 0x0))
   t28 = concat(0x0, (((v3309 == 1) ? 0x1 : 0x0) & ((v3341 == 1) ? 0x1 : 0x0)))
   t29 = concat(0x0, ((((v3309 == 1) ? 0x1 : 0x0) & ((v3341 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2962)))
   t30 = zext<?>(v3361)
   t31 = (v3362 << 0x3a)
   t32 = (v3329 & v3004)
   t33 = (v3371 | v3364)
   t34 = (v3725 - v3378)
   t35 = (v3378 - v3739)
   t36 = (v3741 - v3274)
   t37 = (v3749 + v3735)
   t38 = (v3919 - v3814)
   t39 = (v3923 - v3901)
   t40 = (v3941 + v3939)
   t41 = (v3921 - v3959)
   t42 = (v3959 + v4001)
   t43 = (v3951 - v4001)
   t44 = (v4032 + v4024)
   t45 = (v4034 + v4042)
   t46 = (v5218 ^ v5214)
   t47 = (v5220 * v5214)
   t48 = (v5231 >> 0x3c)
   t49 = (v5240 >> 0x20)
   t50 = (v5242 >> (zext<64>(extract<7:0>(v5233)) & 0x3f))
   t51 = (v5249 ^ v5227)
   t52 = (v5265 ^ v5263)
   t53 = (v5267 * v5263)
   t54 = (v5278 >> 0x3c)
   t55 = (v5287 >> 0x20)
   t56 = (v5289 >> (zext<64>(extract<7:0>(v5280)) & 0x3f))
   t57 = (v5256 * v5214)
   t58 = (v5296 ^ v5274)
   t59 = (v5307 * v5263)
   t60 = (v5314 ^ v5303)
   t61 = (v5327 ^ v5325)
   t62 = (v5331 * v5325)
   t63 = (v5342 >> 0x3c)
   t64 = (v5351 >> 0x20)
   t65 = (v5353 >> (zext<64>(extract<7:0>(v5344)) & 0x3f))
   t66 = (v5367 ^ v5318)
   t67 = (v5360 ^ v5338)
   t68 = (v5389 * v5325)
   t69 = (v5396 ^ v5303)
   t70 = (v5407 ^ v5400)
   t71 = (v5431 ^ v5429)
   t72 = (v5435 * v5429)
   t73 = (v5446 >> 0x3c)
   t74 = (v5455 >> 0x20)
   t75 = (v5457 >> (zext<64>(extract<7:0>(v5448)) & 0x3f))
   t76 = (v5464 ^ v5442)
   t77 = (v5471 * v5429)
   t78 = (v5478 ^ v5303)
   t79 = (v5489 ^ v5482)
   t80 = (v5551 | v5376)
   t81 = (v5553 | v5498)
   t82 = concat(0x0, ((v5565 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v5571)
   t84 = (v5594 ^ v5592)
   t85 = (v5596 * v5592)
   t86 = (v5607 >> 0x3c)
   t87 = (v5616 >> 0x20)
   t88 = (v5618 >> (zext<64>(extract<7:0>(v5609)) & 0x3f))
   t89 = (v5625 ^ v5603)
   t90 = (v5632 * v5592)
   t91 = (v5639 ^ v5303)
   t92 = (v5643 - v5206)
   t93 = (v5650 - v5547)
   t94 = (v5666 + v5658)
   t95 = (v5668 * v5579)
   t96 = (v5547 + v5676)
   t97 = (v5695 - v5680)
   t98 = (v5697 - v5206)
   t99 = (v5807 - v5676)
  t100 = (v5873 + v5825)
  t101 = (v6238 - v5676)
  t102 = (v6270 + v6262)
  t103 = (v6280 + v5680)
  t104 = (v6312 + v6304)
  t105 = -(v6360)
  t106 = zext<?>(v6426)
  t107 = zext<?>(v6429)
  t108 = zext<?>(v6437)
  t109 = zext<?>(v6446)
  t110 = (v6447 << 0x1d)
  t111 = zext<?>(v6466)
  t112 = zext<?>(v6469)
  t113 = (v6470 | v6457)
  t114 = (v6540 | v5534)
  t115 = -(v6506)
  t116 = (v6560 * v6542)
  t117 = (v6598 - v6568)
  t118 = (v6506 + v6568)
  t119 = zext<?>(v6630)
  t120 = zext<?>(v6638)
  t121 = zext<?>(v6641)
  t122 = concat(0x0, (((~(v6660) & ~(v6664)) == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v6668)
  t124 = zext<?>(v6671)
  t125 = zext<?>(v6680)
  t126 = concat(extract<63:8>(v6631), (((~(v6690) & ~(v6694)) == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v6698)
  t128 = concat(extract<63:8>(v6699), ((v6712 == 1) ? 0x1 : 0x0))
  t129 = concat(0x0, ((((~(v6660) & ~(v6664)) == 1) ? 0x1 : 0x0) & ((v6712 == 1) ? 0x1 : 0x0)))
  t130 = concat(0x0, (((((~(v6660) & ~(v6664)) == 1) ? 0x1 : 0x0) & ((v6712 == 1) ? 0x1 : 0x0)) | (((~(v6690) & ~(v6694)) == 1) ? 0x1 : 0x0)))
  t131 = concat(0x0, ((((((~(v6660) & ~(v6664)) == 1) ? 0x1 : 0x0) & ((v6712 == 1) ? 0x1 : 0x0)) | (((~(v6690) & ~(v6694)) == 1) ? 0x1 : 0x0)) - zext<?>(v6732)))
  t132 = (v6477 & v6752)
  t133 = (v6754 - v6506)
  t134 = concat(0x0, -(((((((~(v6660) & ~(v6664)) == 1) ? 0x1 : 0x0) & ((v6712 == 1) ? 0x1 : 0x0)) | (((~(v6690) & ~(v6694)) == 1) ? 0x1 : 0x0)) - zext<?>(v6732))))
  t135 = zext<?>(v6778)
  t136 = (v6779 << 0x3a)
  t137 = (v6761 + v6781)
  t138 = (v6788 - v6568)
  t139 = -(v6840)
  t140 = (v6898 * v6900)
  t141 = (v6900 * v6906)
  t142 = (v6890 + v6908)
  t143 = (v6924 + v7286)
  t144 = (v7304 * v7306)
  t145 = (v6924 + v7320)
  t146 = (v7322 - v7308)
  t147 = (v7353 >> 0x8)
  t148 = (v6924 + v7355)
  t149 = (v7362 - v7308)
  t150 = (v7380 * v3061)
  t151 = (v6902 + v7312)
  t152 = (v7387 - v7312)
  t153 = (v7497 - v7488)
  t154 = (v7507 + v7499)
  t155 = (v7517 | v5409)
  t156 = (v7519 | v5369)
  t157 = concat(0xd9da29ae27e5e1, ((v7544 == 0) ? 0x1 : 0x0))
  t158 = concat(0xd9da29ae27e5e1, (((v7544 == 0) ? 0x1 : 0x0) & 0x78))
  t159 = zext<?>(v7592)
  t160 = (v7509 * v7595)
  t161 = (v7615 + v7623)
  t162 = (v7782 + v7780)
  t163 = (v7784 + v7800)
  t164 = (v7844 * v7808)
  t165 = (v7826 - v7851)
  t166 = (v7816 - v7851)
  t167 = (v7834 + v7851)
  t168 = (v7899 + v7891)
  t169 = -(v8159)
  t170 = zext<?>(v8183)
  t171 = zext<?>(v8191)
  t172 = zext<?>(v8196)
  t173 = (v8169 * v7306)
  t174 = zext<?>(v8220)
  t175 = zext<?>(v8228)
  t176 = (v8256 >> 0x1d)
  t177 = zext<?>(v8265)
  t178 = zext<?>(v8268)
  t179 = concat(0x0, (((~(v8285) & ~(v8289)) == 1) ? 0x1 : 0x0))
  t180 = concat(0x0, (((~(v8302) & ~(v8306)) == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v8310)
  t182 = zext<?>(v8321)
  t183 = zext<?>(v8330)
  t184 = (v8331 << 0x1d)
  t185 = (v8229 | v8341)
  t186 = zext<?>(v8355)
  t187 = zext<?>(v8363)
  t188 = (v8181 >> 0x3a)
  t189 = concat(0x0, extract<7:0>(v8371))
  t190 = concat(0x0, (((~(v8396) & ~(v8400)) == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v8404)
  t192 = concat(extract<63:8>(v8405), ((v8418 == 1) ? 0x1 : 0x0))
  t193 = concat(0x0, ((((~(v8285) & ~(v8289)) == 1) ? 0x1 : 0x0) & ((v8418 == 1) ? 0x1 : 0x0)))
  t194 = concat(0x0, (((((~(v8285) & ~(v8289)) == 1) ? 0x1 : 0x0) & ((v8418 == 1) ? 0x1 : 0x0)) | (((~(v8396) & ~(v8400)) == 1) ? 0x1 : 0x0)))
  t195 = concat(extract<63:8>(v8356), (((~(v8438) & ~(v8442)) == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v8463)
  t197 = zext<?>(v8472)
  t198 = concat(extract<63:8>(v8473), ((v8486 == 1) ? 0x1 : 0x0))
  t199 = concat(0x0, (extract<7:0>(v8371) + (((((~(v8285) & ~(v8289)) == 1) ? 0x1 : 0x0) & ((v8418 == 1) ? 0x1 : 0x0)) | (((~(v8396) & ~(v8400)) == 1) ? 0x1 : 0x0))))
  t200 = concat(0x0, ((((~(v8302) & ~(v8306)) == 1) ? 0x1 : 0x0) & ((v8486 == 1) ? 0x1 : 0x0)))
  t201 = concat(0x0, (((((~(v8302) & ~(v8306)) == 1) ? 0x1 : 0x0) & ((v8486 == 1) ? 0x1 : 0x0)) | (((~(v8438) & ~(v8442)) == 1) ? 0x1 : 0x0)))
  t202 = concat(0x0, ((((((~(v8302) & ~(v8306)) == 1) ? 0x1 : 0x0) & ((v8486 == 1) ? 0x1 : 0x0)) | (((~(v8438) & ~(v8442)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8371)))
  t203 = concat(0x0, ((extract<7:0>(v8371) + (((((~(v8285) & ~(v8289)) == 1) ? 0x1 : 0x0) & ((v8418 == 1) ? 0x1 : 0x0)) | (((~(v8396) & ~(v8400)) == 1) ? 0x1 : 0x0))) - ((((((~(v8302) & ~(v8306)) == 1) ? 0x1 : 0x0) & ((v8486 == 1) ? 0x1 : 0x0)) | (((~(v8438) & ~(v8442)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8371))))
  t204 = zext<?>(v8537)
  t205 = (v8538 << 0x3a)
  t206 = (v8348 & v8547)
  t207 = (v8549 - v8159)
  t208 = (v8558 - v8205)
  t209 = (v8566 + v8540)
  t210 = (v8556 + v8588)
  t211 = -(v8588)
  t212 = (v8724 - v8726)
  t213 = (v8728 * v7595)
  t214 = (v8736 + v8726)
  t215 = -(v8763)
  t216 = (v8765 * v8773)
  t217 = (v8781 - v8775)
  t218 = (v8763 + v8801)
  t219 = -(v8801)
  t220 = (v8871 * v8867)
  t221 = (v8859 + v8873)
  t222 = (v8899 * v8773)
  t223 = (v8922 * v8869)
  t224 = (v8889 - v8907)
  t225 = (v9350 + v9343)
  t226 = (v9358 + v9384)
  t227 = (v9399 * v3167)
  t228 = (v9412 - v9410)
  t229 = (v9428 + v9410)
  t230 = (v9596 * v5572)
  t231 = (v9586 - v9604)
  t232 = (v9616 + v9608)
  t233 = (v9638 + v9630)
  t234 = (v9660 + v9652)
  t235 = (v9690 + v9604)
  t236 = (v9730 + v9722)
  t237 = (v9732 + v6339)
  t238 = (v9914 * v9912)
  t239 = (v9920 >> 0x20)
  t240 = (v9929 >> 0x3c)
  t241 = (v9922 >> (zext<64>(extract<7:0>(v9931)) & 0x3f))
  t242 = (v9938 ^ v9916)
  t243 = (v9947 * v9912)
  t244 = (v9954 ^ v9908)
  t245 = (v9910 << 0x30)
  t246 = (v9965 | v9804)
  t247 = (v9979 * v9958)
  t248 = -(v9981)
  t249 = (v9997 * v9958)
  t250 = (v10003 ^ v9908)
  t251 = (v10005 ^ v9999)
  t252 = (v10019 * v9958)
  t253 = (v10025 - v10021)
  t254 = extract<63:56>(v2048)
  t255 = extract<55:48>(v2048)
  t256 = extract<47:40>(v2048)
  t257 = extract<39:32>(v2048)
  t258 = extract<31:24>(v2048)
  t259 = extract<23:16>(v2048)
  t260 = extract<15:8>(v2048)
  t261 = extract<63:56>(v2050)
  t262 = extract<55:48>(v2050)
  t263 = extract<47:40>(v2050)
  t264 = extract<39:32>(v2050)
  t265 = extract<31:24>(v2050)
  t266 = extract<23:16>(v2050)
  t267 = extract<15:8>(v2050)
  t268 = extract<63:56>(v2054)
  t269 = extract<55:48>(v2054)
  t270 = extract<47:40>(v2054)
  t271 = extract<39:32>(v2054)
  t272 = extract<31:24>(v2054)
  t273 = extract<23:16>(v2054)
  t274 = extract<15:8>(v2054)
  t275 = extract<63:56>(v2058)
  t276 = extract<55:48>(v2058)
  t277 = extract<47:40>(v2058)
  t278 = extract<39:32>(v2058)
  t279 = extract<31:24>(v2058)
  t280 = extract<23:16>(v2058)
  t281 = extract<15:8>(v2058)
  t282 = extract<63:56>(v2056)
  t283 = extract<55:48>(v2056)
  t284 = extract<47:40>(v2056)
  t285 = extract<39:32>(v2056)
  t286 = extract<31:24>(v2056)
  t287 = extract<23:16>(v2056)
  t288 = extract<15:8>(v2056)
  t289 = extract<63:56>(v2051)
  t290 = extract<55:48>(v2051)
  t291 = extract<47:40>(v2051)
  t292 = extract<39:32>(v2051)
  t293 = extract<31:24>(v2051)
  t294 = extract<23:16>(v2051)
  t295 = extract<15:8>(v2051)
  t296 = extract<63:56>(v2053)
  t297 = extract<55:48>(v2053)
  t298 = extract<47:40>(v2053)
  t299 = extract<39:32>(v2053)
  t300 = extract<31:24>(v2053)
  t301 = extract<23:16>(v2053)
  t302 = extract<15:8>(v2053)
  t303 = extract<63:56>(v2055)
  t304 = extract<55:48>(v2055)
  t305 = extract<47:40>(v2055)
  t306 = extract<39:32>(v2055)
  t307 = extract<31:24>(v2055)
  t308 = extract<23:16>(v2055)
  t309 = extract<15:8>(v2055)
  t310 = extract<63:56>(v2057)
  t311 = extract<55:48>(v2057)
  t312 = extract<47:40>(v2057)
  t313 = extract<39:32>(v2057)
  t314 = extract<31:24>(v2057)
  t315 = extract<23:16>(v2057)
  t316 = extract<15:8>(v2057)
  t317 = extract<63:56>(v2403)
  t318 = extract<55:48>(v2403)
  t319 = extract<47:40>(v2403)
  t320 = extract<39:32>(v2403)
  t321 = extract<31:24>(v2403)
  t322 = extract<23:16>(v2403)
  t323 = extract<15:8>(v2403)
  t324 = extract<63:56>(v2059)
  t325 = extract<55:48>(v2059)
  t326 = extract<47:40>(v2059)
  t327 = extract<39:32>(v2059)
  t328 = extract<31:24>(v2059)
  t329 = extract<23:16>(v2059)
  t330 = extract<15:8>(v2059)
  t331 = extract<63:56>(v2049)
  t332 = extract<55:48>(v2049)
  t333 = extract<47:40>(v2049)
  t334 = extract<39:32>(v2049)
  t335 = extract<31:24>(v2049)
  t336 = extract<23:16>(v2049)
  t337 = extract<15:8>(v2049)
  t338 = extract<31:0>(v2792)
  t339 = (v2844 & 0x1fffffff)
  t340 = extract<31:24>(v2847)
  t341 = extract<23:16>(v2847)
  t342 = extract<15:8>(v2847)
  t343 = extract<7:0>(v2847)
  t344 = extract<31:0>((0x58 + v2792))
  t345 = (v2862 & 0x1fffffff)
  t346 = extract<31:0>(v2875)
  t347 = (v2882 & 0x1fffffff)
  t348 = extract<31:24>(v2885)
  t349 = extract<23:16>(v2885)
  t350 = extract<15:8>(v2885)
  t351 = (v2865 - 0x58)
  t352 = extract<31:0>((v2917 + v2875))
  t353 = extract<63:56>(v2875)
  t354 = extract<55:48>(v2875)
  t355 = extract<47:40>(v2875)
  t356 = extract<39:32>(v2875)
  t357 = extract<31:24>(v2875)
  t358 = extract<23:16>(v2875)
  t359 = extract<15:8>(v2875)
  t360 = extract<63:56>(v2792)
  t361 = extract<55:48>(v2792)
  t362 = extract<47:40>(v2792)
  t363 = extract<39:32>(v2792)
  t364 = extract<31:24>(v2792)
  t365 = extract<23:16>(v2792)
  t366 = extract<15:8>(v2792)
  t367 = (v2919 & 0x1fffffff)
  t368 = ((((v2911 == 1) ? 0x1 : 0x0) & ((v2974 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2962))
  t369 = zext<?>(v2993)
  t370 = extract<63:56>(v3048)
  t371 = extract<55:48>(v3048)
  t372 = extract<47:40>(v3048)
  t373 = extract<39:32>(v3048)
  t374 = extract<31:24>(v3048)
  t375 = extract<23:16>(v3048)
  t376 = extract<15:8>(v3048)
  t377 = extract<63:56>(v3061)
  t378 = extract<55:48>(v3061)
  t379 = extract<47:40>(v3061)
  t380 = extract<39:32>(v3061)
  t381 = extract<31:24>(v3061)
  t382 = extract<23:16>(v3061)
  t383 = extract<15:8>(v3061)
  t384 = extract<63:56>(v3074)
  t385 = extract<55:48>(v3074)
  t386 = extract<47:40>(v3074)
  t387 = extract<39:32>(v3074)
  t388 = extract<31:24>(v3074)
  t389 = extract<23:16>(v3074)
  t390 = extract<15:8>(v3074)
  t391 = extract<63:56>(v3113)
  t392 = extract<55:48>(v3113)
  t393 = extract<47:40>(v3113)
  t394 = extract<39:32>(v3113)
  t395 = extract<31:24>(v3113)
  t396 = extract<23:16>(v3113)
  t397 = extract<15:8>(v3113)
  t398 = extract<63:56>(v3128)
  t399 = extract<55:48>(v3128)
  t400 = extract<47:40>(v3128)
  t401 = extract<39:32>(v3128)
  t402 = extract<31:24>(v3128)
  t403 = extract<23:16>(v3128)
  t404 = extract<15:8>(v3128)
  t405 = extract<63:56>(v3141)
  t406 = extract<55:48>(v3141)
  t407 = extract<47:40>(v3141)
  t408 = extract<39:32>(v3141)
  t409 = extract<31:24>(v3141)
  t410 = extract<23:16>(v3141)
  t411 = extract<15:8>(v3141)
  t412 = extract<63:56>(v3154)
  t413 = extract<55:48>(v3154)
  t414 = extract<47:40>(v3154)
  t415 = extract<39:32>(v3154)
  t416 = extract<31:24>(v3154)
  t417 = extract<23:16>(v3154)
  t418 = extract<15:8>(v3154)
  t419 = extract<63:56>(v3167)
  t420 = extract<55:48>(v3167)
  t421 = extract<47:40>(v3167)
  t422 = extract<39:32>(v3167)
  t423 = extract<31:24>(v3167)
  t424 = extract<23:16>(v3167)
  t425 = extract<15:8>(v3167)
  t426 = extract<31:0>((0x50 + v2792))
  t427 = (v3289 & 0x1fffffff)
  t428 = (v3292 - 0x50)
  t429 = extract<31:0>((v3315 + v2875))
  t430 = (v3317 & 0x1fffffff)
  t431 = ((((v3309 == 1) ? 0x1 : 0x0) & ((v3341 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2962))
  t432 = zext<?>(v3360)
  t433 = extract<63:56>(v3757)
  t434 = extract<55:48>(v3757)
  t435 = extract<47:40>(v3757)
  t436 = extract<39:32>(v3757)
  t437 = extract<31:24>(v3757)
  t438 = extract<23:16>(v3757)
  t439 = extract<15:8>(v3757)
  t440 = extract<63:56>(v4005)
  t441 = extract<55:48>(v4005)
  t442 = extract<47:40>(v4005)
  t443 = extract<39:32>(v4005)
  t444 = extract<31:24>(v4005)
  t445 = extract<23:16>(v4005)
  t446 = extract<15:8>(v4005)
  t447 = extract<63:56>(v5369)
  t448 = extract<55:48>(v5369)
  t449 = extract<47:40>(v5369)
  t450 = extract<39:32>(v5369)
  t451 = extract<31:24>(v5369)
  t452 = extract<23:16>(v5369)
  t453 = extract<15:8>(v5369)
  t454 = extract<63:56>(v5409)
  t455 = extract<55:48>(v5409)
  t456 = extract<47:40>(v5409)
  t457 = extract<39:32>(v5409)
  t458 = extract<31:24>(v5409)
  t459 = extract<23:16>(v5409)
  t460 = extract<15:8>(v5409)
  t461 = extract<63:56>(v5491)
  t462 = extract<55:48>(v5491)
  t463 = extract<47:40>(v5491)
  t464 = extract<39:32>(v5491)
  t465 = extract<31:24>(v5491)
  t466 = extract<23:16>(v5491)
  t467 = extract<15:8>(v5491)
  t468 = (extract<31:0>(v5569) & 0x1)
  t469 = extract<63:56>(v5572)
  t470 = extract<55:48>(v5572)
  t471 = extract<47:40>(v5572)
  t472 = extract<39:32>(v5572)
  t473 = extract<31:24>(v5571)
  t474 = extract<23:16>(v5571)
  t475 = extract<15:8>(v5571)
  t476 = extract<63:56>(v5680)
  t477 = extract<55:48>(v5680)
  t478 = extract<47:40>(v5680)
  t479 = extract<39:32>(v5680)
  t480 = extract<31:24>(v5680)
  t481 = extract<23:16>(v5680)
  t482 = extract<15:8>(v5680)
  t483 = extract<63:56>(v6339)
  t484 = extract<55:48>(v6339)
  t485 = extract<47:40>(v6339)
  t486 = extract<39:32>(v6339)
  t487 = extract<31:24>(v6339)
  t488 = extract<23:16>(v6339)
  t489 = extract<15:8>(v6339)
  t490 = extract<31:0>(v6424)
  t491 = (v6426 | 0x7fffff)
  t492 = (0x7fffff + extract<31:0>(v6424))
  t493 = (v6437 - v6429)
  t494 = extract<31:0>(v6464)
  t495 = (v6466 & 0x1fffffff)
  t496 = extract<63:56>(v6542)
  t497 = extract<55:48>(v6542)
  t498 = extract<47:40>(v6542)
  t499 = extract<39:32>(v6542)
  t500 = extract<31:24>(v6542)
  t501 = extract<23:16>(v6542)
  t502 = extract<15:8>(v6542)
  t503 = (v6446 & 0x1fffffff)
  t504 = extract<31:0>((0xffffffffffffffff + v6464))
  t505 = (v6638 & 0x1fffffff)
  t506 = (v2847 - v6641)
  t507 = extract<31:0>((v6424 + v6666))
  t508 = (v6668 + 0x7fffff)
  t509 = (v6671 & 0x1fffffff)
  t510 = (v6630 - v6680)
  t511 = (v6429 + extract<31:0>(v6666))
  t512 = (v6698 & 0x1fffffff)
  t513 = (v6680 - v2885)
  t514 = -(((((((~(v6660) & ~(v6664)) == 1) ? 0x1 : 0x0) & ((v6712 == 1) ? 0x1 : 0x0)) | (((~(v6690) & ~(v6694)) == 1) ? 0x1 : 0x0)) - zext<?>(v6732)))
  t515 = zext<?>(v6777)
  t516 = extract<63:56>(v6860)
  t517 = extract<55:48>(v6860)
  t518 = extract<47:40>(v6860)
  t519 = extract<39:32>(v6860)
  t520 = extract<31:24>(v6860)
  t521 = extract<23:16>(v6860)
  t522 = extract<15:8>(v6860)
  t523 = extract<63:56>(v7465)
  t524 = extract<55:48>(v7465)
  t525 = extract<47:40>(v7465)
  t526 = extract<39:32>(v7465)
  t527 = extract<31:24>(v7465)
  t528 = extract<23:16>(v7465)
  t529 = extract<15:8>(v7465)
  t530 = (((v7544 == 0) ? 0x1 : 0x0) & 0x78)
  t531 = zext<?>(v7591)
  t532 = extract<63:56>(v7595)
  t533 = extract<55:48>(v7595)
  t534 = extract<47:40>(v7595)
  t535 = extract<39:32>(v7595)
  t536 = extract<31:24>(v7592)
  t537 = extract<23:16>(v7592)
  t538 = extract<15:8>(v7592)
  t539 = extract<63:56>(v7627)
  t540 = extract<55:48>(v7627)
  t541 = extract<47:40>(v7627)
  t542 = extract<39:32>(v7627)
  t543 = extract<31:24>(v7627)
  t544 = extract<23:16>(v7627)
  t545 = extract<15:8>(v7627)
  t546 = extract<63:56>(v7913)
  t547 = extract<55:48>(v7913)
  t548 = extract<47:40>(v7913)
  t549 = extract<39:32>(v7913)
  t550 = extract<31:24>(v7913)
  t551 = extract<23:16>(v7913)
  t552 = extract<15:8>(v7913)
  t553 = extract<31:0>(v8181)
  t554 = extract<31:0>(v7495)
  t555 = (v8191 - v8183)
  t556 = (v8191 & 0x1fffffff)
  t557 = (v8196 & 0x1fffffff)
  t558 = extract<31:0>(v8258)
  t559 = -(v8220)
  t560 = (v8228 - v8220)
  t561 = (v8265 + extract<31:0>(v8291))
  t562 = (v8310 - v8268)
  t563 = (v8321 - extract<31:0>(v8308))
  t564 = (v8310 & 0x1fffffff)
  t565 = (v8330 & 0x1fffffff)
  t566 = -(v8355)
  t567 = (extract<31:0>(v8258) + extract<31:0>(v8291))
  t568 = (v8404 & 0x1fffffff)
  t569 = (v8363 - v8355)
  t570 = (v8268 + extract<31:0>(v8308))
  t571 = -(v8463)
  t572 = (v8472 & 0x1fffffff)
  t573 = ((extract<7:0>(v8371) + (((((~(v8285) & ~(v8289)) == 1) ? 0x1 : 0x0) & ((v8418 == 1) ? 0x1 : 0x0)) | (((~(v8396) & ~(v8400)) == 1) ? 0x1 : 0x0))) - ((((((~(v8302) & ~(v8306)) == 1) ? 0x1 : 0x0) & ((v8486 == 1) ? 0x1 : 0x0)) | (((~(v8438) & ~(v8442)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8371)))
  t574 = zext<?>(v8536)
  t575 = extract<63:56>(v8740)
  t576 = extract<55:48>(v8740)
  t577 = extract<47:40>(v8740)
  t578 = extract<39:32>(v8740)
  t579 = extract<31:24>(v8740)
  t580 = extract<23:16>(v8740)
  t581 = extract<15:8>(v8740)
  t582 = extract<63:56>(v8829)
  t583 = extract<55:48>(v8829)
  t584 = extract<47:40>(v8829)
  t585 = extract<39:32>(v8829)
  t586 = extract<31:24>(v8829)
  t587 = extract<23:16>(v8829)
  t588 = extract<15:8>(v8829)
  t589 = extract<63:56>(v8907)
  t590 = extract<55:48>(v8907)
  t591 = extract<47:40>(v8907)
  t592 = extract<39:32>(v8907)
  t593 = extract<31:24>(v8907)
  t594 = extract<23:16>(v8907)
  t595 = extract<15:8>(v8907)
  t596 = extract<63:56>(v8924)
  t597 = extract<55:48>(v8924)
  t598 = extract<47:40>(v8924)
  t599 = extract<39:32>(v8924)
  t600 = extract<31:24>(v8924)
  t601 = extract<23:16>(v8924)
  t602 = extract<15:8>(v8924)
  t603 = extract<63:56>(v9218)
  t604 = extract<55:48>(v9218)
  t605 = extract<47:40>(v9218)
  t606 = extract<39:32>(v9218)
  t607 = extract<31:24>(v9218)
  t608 = extract<23:16>(v9218)
  t609 = extract<15:8>(v9218)
  t610 = extract<63:56>(v9231)
  t611 = extract<55:48>(v9231)
  t612 = extract<47:40>(v9231)
  t613 = extract<39:32>(v9231)
  t614 = extract<31:24>(v9231)
  t615 = extract<23:16>(v9231)
  t616 = extract<15:8>(v9231)
  t617 = extract<63:56>(v9244)
  t618 = extract<55:48>(v9244)
  t619 = extract<47:40>(v9244)
  t620 = extract<39:32>(v9244)
  t621 = extract<31:24>(v9244)
  t622 = extract<23:16>(v9244)
  t623 = extract<15:8>(v9244)
  t624 = extract<63:56>(v9257)
  t625 = extract<55:48>(v9257)
  t626 = extract<47:40>(v9257)
  t627 = extract<39:32>(v9257)
  t628 = extract<31:24>(v9257)
  t629 = extract<23:16>(v9257)
  t630 = extract<15:8>(v9257)
  t631 = extract<63:56>(v9270)
  t632 = extract<55:48>(v9270)
  t633 = extract<47:40>(v9270)
  t634 = extract<39:32>(v9270)
  t635 = extract<31:24>(v9270)
  t636 = extract<23:16>(v9270)
  t637 = extract<15:8>(v9270)
  t638 = extract<63:56>(v8618)
  t639 = extract<55:48>(v8618)
  t640 = extract<47:40>(v8618)
  t641 = extract<39:32>(v8618)
  t642 = extract<31:24>(v8618)
  t643 = extract<23:16>(v8618)
  t644 = extract<15:8>(v8618)
  t645 = extract<63:56>(v9307)
  t646 = extract<55:48>(v9307)
  t647 = extract<47:40>(v9307)
  t648 = extract<39:32>(v9307)
  t649 = extract<31:24>(v9307)
  t650 = extract<23:16>(v9307)
  t651 = extract<15:8>(v9307)
  t652 = extract<63:56>(v9320)
  t653 = extract<55:48>(v9320)
  t654 = extract<47:40>(v9320)
  t655 = extract<39:32>(v9320)
  t656 = extract<31:24>(v9320)
  t657 = extract<23:16>(v9320)
  t658 = extract<15:8>(v9320)
  t659 = extract<63:56>(v9488)
  t660 = extract<55:48>(v9488)
  t661 = extract<47:40>(v9488)
  t662 = extract<39:32>(v9488)
  t663 = extract<31:24>(v9488)
  t664 = extract<23:16>(v9488)
  t665 = extract<15:8>(v9488)
  t666 = extract<63:56>(v9786)
  t667 = extract<55:48>(v9786)
  t668 = extract<47:40>(v9786)
  t669 = extract<39:32>(v9786)
  t670 = extract<31:24>(v9786)
  t671 = extract<23:16>(v9786)
  t672 = extract<15:8>(v9786)
  t673 = extract<63:56>(v9794)
  t674 = extract<55:48>(v9794)
  t675 = extract<47:40>(v9794)
  t676 = extract<39:32>(v9794)
  t677 = extract<31:24>(v9794)
  t678 = extract<23:16>(v9794)
  t679 = extract<15:8>(v9794)
  t680 = extract<63:56>(v9826)
  t681 = extract<55:48>(v9826)
  t682 = extract<47:40>(v9826)
  t683 = extract<39:32>(v9826)
  t684 = extract<31:24>(v9826)
  t685 = extract<23:16>(v9826)
  t686 = extract<15:8>(v9826)
  t687 = extract<63:56>(v9824)
  t688 = extract<55:48>(v9824)
  t689 = extract<47:40>(v9824)
  t690 = extract<39:32>(v9824)
  t691 = extract<31:24>(v9824)
  t692 = extract<23:16>(v9824)
  t693 = extract<15:8>(v9824)
  t694 = extract<7:0>(v9972)
  t695 = (0x2 * extract<7:0>(v9972))
  t696 = (0x3 * extract<7:0>(v9972))
  t697 = (0x4 * extract<7:0>(v9972))
  t698 = (0x5 * extract<7:0>(v9972))
  t699 = (0x6 * extract<7:0>(v9972))
  t700 = (0x7 * extract<7:0>(v9972))
  t701 = (0x8 * extract<7:0>(v9972))
  t702 = (0x9 * extract<7:0>(v9972))
  t703 = (0xa * extract<7:0>(v9972))
  t704 = (0xb * extract<7:0>(v9972))
  t705 = (0xc * extract<7:0>(v9972))
  t706 = (0xd * extract<7:0>(v9972))
  t707 = (0xe * extract<7:0>(v9972))
  t708 = (0xf * extract<7:0>(v9972))
  t709 = (0x10 * extract<7:0>(v9972))
  t710 = (0x11 * extract<7:0>(v9972))
  t711 = (0x12 * extract<7:0>(v9972))
  t712 = (0x13 * extract<7:0>(v9972))
  t713 = (0x14 * extract<7:0>(v9972))
  t714 = (0x15 * extract<7:0>(v9972))
  t715 = (0x16 * extract<7:0>(v9972))
  t716 = (0x17 * extract<7:0>(v9972))
  t717 = (0x18 * extract<7:0>(v9972))
  t718 = (0x19 * extract<7:0>(v9972))
  t719 = (0x1a * extract<7:0>(v9972))
  t720 = (0x1b * extract<7:0>(v9972))
  t721 = (0x1c * extract<7:0>(v9972))
  t722 = (0x1d * extract<7:0>(v9972))
  t723 = (0x1e * extract<7:0>(v9972))
  t724 = (0x1f * extract<7:0>(v9972))
  t725 = (0x20 * extract<7:0>(v9972))
  t726 = (0x21 * extract<7:0>(v9972))
  t727 = (0x22 * extract<7:0>(v9972))
  t728 = (0x23 * extract<7:0>(v9972))
  t729 = (0x24 * extract<7:0>(v9972))
  t730 = (0x25 * extract<7:0>(v9972))
  t731 = (0x26 * extract<7:0>(v9972))
  t732 = (0x27 * extract<7:0>(v9972))
  t733 = (0x28 * extract<7:0>(v9972))
  t734 = (0x29 * extract<7:0>(v9972))
  t735 = (0x2a * extract<7:0>(v9972))
  t736 = (0x2b * extract<7:0>(v9972))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14141434b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d6eb84: mov rbp, rsp
    rbp = v2770;

    // 0x141d6eb8e: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x141d6eb96: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141d6ebc1: mov r11, rdx
    r11 = v2827;

    // 0x141d6ebcd: mov ecx, r9d
    rcx = t1;

    // 0x141d6ebd0: and ecx, edx
    rcx = t2;

    // 0x141d6ebd5: lea ecx, [r9 + 0x58]
    rcx = t3;

    // 0x141d6ebd9: and ecx, edx
    rcx = t4;

    // 0x141d6ebdb: mov r10, r9
    r10 = v2792;

    // 0x141d6ebde: shr r10, 0x1d
    r10 = t5;

    // 0x141d6ebe2: mov eax, r10d
    rax = t6;

    // 0x141d6ebe5: and eax, edx
    rax = t7;

    // 0x141d6ebf8: setb dl
    rdx = t8;

    // 0x141d6ebfb: lea esi, [rdx + r10]
    rsi = t9;

    // 0x141d6ec06: mov rax, rsi
    rax = v2920;

    // 0x141d6ec09: shl rax, 0x1d
    rax = t10;

    // 0x141d6ec0d: or rcx, rax
    rcx = t11;

    // 0x141d6ec10: mov rax, r9
    rax = v2792;

    // 0x141d6ec17: shr rax, 0x3a
    rax = t12;

    // 0x141d6ec21: sete bl
    rbx = t13;

    // 0x141d6ec24: and dl, bl
    rdx = t14;

    // 0x141d6ec26: add dl, al
    rdx = t15;

    // 0x141d6ec28: movzx edx, dl
    rdx = t16;

    // 0x141d6ec2b: shl rdx, 0x3a
    rdx = t17;

    // 0x141d6ec39: and rcx, rsi
    rcx = t18;

    // 0x141d6ec43: sub rcx, r13
    rcx = t19;

    // 0x141d6ec46: add rcx, rdx
    rcx = t20;

    // 0x141d6ec4d: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x141d6ec58: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x141d6ec61: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141d6ec6a: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141d6ec76: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141d6ec82: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141d6ec91: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x141d6eca0: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x141d6eca8: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x141d6ecb4: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x141d6ecc0: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x141d6eccf: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141d6ecec: mov r11, r14
    r11 = v2794;

    // 0x141d6ed10: mov r14, rdx
    r14 = v3100;

    // 0x141d6ed33: imul r13, rdi
    r13 = v3266;

    // 0x141d6ed3e: lea r12d, [r9 + 0x50]
    r12 = t21;

    // 0x141d6ed42: and r12d, r15d
    r12 = t22;

    // 0x141d6ed4b: setb cl
    rcx = t23;

    // 0x141d6ed4e: lea edx, [rcx + r10]
    rdx = t24;

    // 0x141d6ed52: mov rdi, rdx
    rdi = v3318;

    // 0x141d6ed55: shl rdi, 0x1d
    rdi = t25;

    // 0x141d6ed59: or r12, rdi
    r12 = t26;

    // 0x141d6ed62: sete dl
    rdx = t27;

    // 0x141d6ed65: and cl, dl
    rcx = t28;

    // 0x141d6ed67: add cl, al
    rcx = t29;

    // 0x141d6ed69: movzx eax, cl
    rax = t30;

    // 0x141d6ed6c: shl rax, 0x3a
    rax = t31;

    // 0x141d6ed70: and r12, rsi
    r12 = t32;

    // 0x141d6ed73: or r12, rax
    r12 = t33;

    // 0x141d6ed80: mov r9, rbx
    r9 = v3126;

    // 0x141d6ed83: mov rdx, rbx
    rdx = v3126;

    // 0x141d6ed86: xor rdx, rsi
    rdx = v3385;

    // 0x141d6ed8d: mov rcx, rdx
    rcx = v3398;

    // 0x141d6ed94: mov rdi, rdx
    rdi = v3398;

    // 0x141d6eda8: mov rax, r9
    rax = v3387;

    // 0x141d6edab: xor rax, rbx
    rax = v3427;

    // 0x141d6edb2: mov rcx, rax
    rcx = v3438;

    // 0x141d6edb9: mov r15, rax
    r15 = v3438;

    // 0x141d6edc0: shr r15, cl
    r15 = v3453;

    // 0x141d6ede1: mov rbx, rax
    rbx = v3498;

    // 0x141d6edf9: mov rdx, r9
    rdx = v3387;

    // 0x141d6edfc: xor rdx, rax
    rdx = v3518;

    // 0x141d6ee03: mov rcx, rdx
    rcx = v3540;

    // 0x141d6ee0a: mov rsi, rdx
    rsi = v3540;

    // 0x141d6ee38: or rcx, rbx
    rcx = v3505;

    // 0x141d6ee48: mov rsi, r9
    rsi = v3387;

    // 0x141d6ee4b: xor rsi, rdx
    rsi = v3634;

    // 0x141d6ee52: mov rcx, rsi
    rcx = v3645;

    // 0x141d6ee59: mov rbx, rsi
    rbx = v3645;

    // 0x141d6ee95: mov rax, rdi
    rax = v3723;

    // 0x141d6ee98: sub rax, r12
    rax = t34;

    // 0x141d6ee9b: imul rax, r15
    rax = v3727;

    // 0x141d6eea6: sub r12, rcx
    r12 = t35;

    // 0x141d6eea9: sub r12, r13
    r12 = t36;

    // 0x141d6eeac: add r12, rax
    r12 = t37;

    // 0x141d6eedd: mov rcx, rdi
    rcx = v3723;

    // 0x141d6eee0: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3100;

    // 0x141d6eefa: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3224;

    // 0x141d6eefe: imul r9, rdx
    r9 = v3795;

    // 0x141d6ef08: mov rbx, r9
    rbx = v3844;

    // 0x141d6ef18: imul rsi, r15
    rsi = v3834;

    // 0x141d6ef34: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3128;

    // 0x141d6ef38: mov rcx, rsi
    rcx = v3919;

    // 0x141d6ef3b: sub rsi, r8
    rsi = t38;

    // 0x141d6ef3e: sub rsi, rax
    rsi = t39;

    // 0x141d6ef41: mov r8, rsi
    r8 = v3931;

    // 0x141d6ef4e: add rsi, r8
    rsi = t40;

    // 0x141d6ef6d: sub rcx, r9
    rcx = t41;

    // 0x141d6ef70: imul rcx, rdx
    rcx = v3993;

    // 0x141d6ef74: add r9, rcx
    r9 = t42;

    // 0x141d6ef7e: sub rax, rcx
    rax = t43;

    // 0x141d6ef8b: add rcx, rax
    rcx = t44;

    // 0x141d6ef8e: imul rsi, r15
    rsi = v3943;

    // 0x141d6ef92: add rcx, rsi
    rcx = t45;

    // 0x141d6ef95: mov r10, rcx
    r10 = v4046;

    // 0x141d6efa5: mov r8, qword ptr [rbp - 0x78]
    r8 = v3087;

    // 0x141d6efb9: mov r11, qword ptr [rbp - 0x48]
    r11 = v3387;

    // 0x141d6efbd: mov r9, r11
    r9 = v4085;

    // 0x141d6efc0: xor r9, rsi
    r9 = v4083;

    // 0x141d6efc7: mov rcx, r9
    rcx = v4096;

    // 0x141d6efce: mov r14, r9
    r14 = v4096;

    // 0x141d6eff6: mov r9, r11
    r9 = v4085;

    // 0x141d6eff9: xor r9, rsi
    r9 = v4146;

    // 0x141d6f000: mov rcx, r9
    rcx = v4157;

    // 0x141d6f007: mov rdx, r9
    rdx = v4157;

    // 0x141d6f025: mov r9, r11
    r9 = v4085;

    // 0x141d6f028: xor r9, rsi
    r9 = v4204;

    // 0x141d6f02f: mov rcx, r9
    rcx = v4215;

    // 0x141d6f036: mov rbx, r9
    rbx = v4215;

    // 0x141d6f064: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2827;

    // 0x141d6f068: mov r9, qword ptr [rbp - 0x10]
    r9 = v3757;

    // 0x141d6f08c: or rsi, rcx
    rsi = v4246;

    // 0x141d6f0a3: mov rbx, r11
    rbx = v4085;

    // 0x141d6f0a6: xor rbx, rsi
    rbx = v4356;

    // 0x141d6f0ad: mov rcx, rbx
    rcx = v4367;

    // 0x141d6f0b4: mov r15, rbx
    r15 = v4367;

    // 0x141d6f0e6: imul rax, rcx
    rax = v4127;

    // 0x141d6f0ea: mov r9, rcx
    r9 = v4438;

    // 0x141d6f0fe: mov r12, qword ptr [rbp - 0x38]
    r12 = v3193;

    // 0x141d6f129: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3224;

    // 0x141d6f12d: imul rsi, rbx
    rsi = v4485;

    // 0x141d6f14e: add r13, rdx
    r13 = v4550;

    // 0x141d6f1ac: imul rcx, rbx
    rcx = v4609;

    // 0x141d6f1b0: mov r13, rbx
    r13 = v4510;

    // 0x141d6f1c6: imul r10, qword ptr [rbp - 0x40]
    r10 = v4645;

    // 0x141d6f1e5: mov r10, rcx
    r10 = v4715;

    // 0x141d6f1f2: mov rsi, r11
    rsi = v4085;

    // 0x141d6f1f5: xor rsi, rax
    rsi = v4725;

    // 0x141d6f1fc: mov rcx, rsi
    rcx = v4736;

    // 0x141d6f203: mov r8, rsi
    r8 = v4736;

    // 0x141d6f211: add r10, rdx
    r10 = v4723;

    // 0x141d6f22c: mov rsi, r11
    rsi = v4085;

    // 0x141d6f22f: xor rsi, rdx
    rsi = v4799;

    // 0x141d6f236: mov rcx, rsi
    rcx = v4810;

    // 0x141d6f23d: mov rax, rsi
    rax = v4810;

    // 0x141d6f262: mov rsi, r11
    rsi = v4085;

    // 0x141d6f265: mov r15, r11
    r15 = v4085;

    // 0x141d6f268: xor rsi, rdx
    rsi = v4868;

    // 0x141d6f26f: mov rcx, rsi
    rcx = v4881;

    // 0x141d6f276: mov rbx, rsi
    rbx = v4881;

    // 0x141d6f2a1: mov rsi, r11
    rsi = v4085;

    // 0x141d6f2a4: xor rsi, rdx
    rsi = v4937;

    // 0x141d6f2ab: mov rcx, rsi
    rcx = v4948;

    // 0x141d6f2b2: mov rbx, rsi
    rbx = v4948;

    // 0x141d6f2e0: imul rdx, r9
    rdx = v5006;

    // 0x141d6f2f6: mov r10, r11
    r10 = v4085;

    // 0x141d6f2f9: xor r10, rsi
    r10 = v5034;

    // 0x141d6f300: mov rcx, r10
    rcx = v5045;

    // 0x141d6f307: mov r14, r10
    r14 = v5045;

    // 0x141d6f332: mov r8, rcx
    r8 = v5106;

    // 0x141d6f343: mov r10, r11
    r10 = v4085;

    // 0x141d6f346: xor r10, rsi
    r10 = v5126;

    // 0x141d6f34d: mov rcx, r10
    rcx = v5137;

    // 0x141d6f354: mov rbx, r10
    rbx = v5137;

    // 0x141d6f35b: shr rbx, cl
    rbx = v5152;

    // 0x141d6f37c: add r10, rdx
    r10 = v5014;

    // 0x141d6f389: mov r8, qword ptr [rbp - 0x58]
    r8 = v2792;

    // 0x141d6f38d: mov rsi, r8
    rsi = v5216;

    // 0x141d6f390: xor rsi, rdx
    rsi = t46;

    // 0x141d6f393: imul rsi, rdx
    rsi = t47;

    // 0x141d6f397: mov rcx, rsi
    rcx = v5227;

    // 0x141d6f39a: shr rcx, 0x3c
    rcx = t48;

    // 0x141d6f39e: mov rax, rsi
    rax = v5227;

    // 0x141d6f3a1: shr rax, 0x20
    rax = t49;

    // 0x141d6f3a5: shr rax, cl
    rax = t50;

    // 0x141d6f3a8: xor rax, rsi
    rax = t51;

    // 0x141d6f3b5: mov r14, r8
    r14 = v5216;

    // 0x141d6f3b8: xor r14, rsi
    r14 = t52;

    // 0x141d6f3bb: imul r14, rsi
    r14 = t53;

    // 0x141d6f3bf: mov rcx, r14
    rcx = v5274;

    // 0x141d6f3c2: shr rcx, 0x3c
    rcx = t54;

    // 0x141d6f3c6: mov rbx, r14
    rbx = v5274;

    // 0x141d6f3c9: shr rbx, 0x20
    rbx = t55;

    // 0x141d6f3cd: shr rbx, cl
    rbx = t56;

    // 0x141d6f3d0: imul rax, rdx
    rax = t57;

    // 0x141d6f3d4: xor rbx, r14
    rbx = t58;

    // 0x141d6f3d7: imul rbx, rsi
    rbx = t59;

    // 0x141d6f3db: xor rbx, rax
    rbx = t60;

    // 0x141d6f3e8: mov rsi, r8
    rsi = v5216;

    // 0x141d6f3eb: mov r9, r8
    r9 = v5216;

    // 0x141d6f3ee: xor rsi, rdx
    rsi = t61;

    // 0x141d6f3f1: imul rsi, rdx
    rsi = t62;

    // 0x141d6f3f5: mov rcx, rsi
    rcx = v5338;

    // 0x141d6f3f8: shr rcx, 0x3c
    rcx = t63;

    // 0x141d6f3fc: mov r14, rsi
    r14 = v5338;

    // 0x141d6f3ff: shr r14, 0x20
    r14 = t64;

    // 0x141d6f403: shr r14, cl
    r14 = t65;

    // 0x141d6f410: xor rcx, rbx
    rcx = t66;

    // 0x141d6f413: mov r8, rcx
    r8 = v5369;

    // 0x141d6f41d: xor r14, rsi
    r14 = t67;

    // 0x141d6f420: imul r14, rdx
    r14 = t68;

    // 0x141d6f424: xor r14, rax
    r14 = t69;

    // 0x141d6f431: xor rcx, r14
    rcx = t70;

    // 0x141d6f434: mov rdi, rcx
    rdi = v5409;

    // 0x141d6f448: mov rsi, r9
    rsi = v5329;

    // 0x141d6f44b: mov r11, r9
    r11 = v5329;

    // 0x141d6f44e: xor rsi, rdx
    rsi = t71;

    // 0x141d6f451: imul rsi, rdx
    rsi = t72;

    // 0x141d6f455: mov rcx, rsi
    rcx = v5442;

    // 0x141d6f458: shr rcx, 0x3c
    rcx = t73;

    // 0x141d6f45c: mov rbx, rsi
    rbx = v5442;

    // 0x141d6f45f: shr rbx, 0x20
    rbx = t74;

    // 0x141d6f463: shr rbx, cl
    rbx = t75;

    // 0x141d6f466: xor rbx, rsi
    rbx = t76;

    // 0x141d6f469: imul rbx, rdx
    rbx = t77;

    // 0x141d6f46d: xor rbx, rax
    rbx = t78;

    // 0x141d6f47a: xor rcx, rbx
    rcx = t79;

    // 0x141d6f47d: mov rsi, rcx
    rsi = v5491;

    // 0x141d6f487: mov rdx, r13
    rdx = v4657;

    // 0x141d6f48c: mov r9, r12
    r9 = v4464;

    // 0x141d6f4a9: imul rbx, rcx
    rbx = v5526;

    // 0x141d6f4ad: mov rcx, rdi
    rcx = v5416;

    // 0x141d6f4b0: or rcx, r8
    rcx = t80;

    // 0x141d6f4b3: or rcx, rsi
    rcx = t81;

    // 0x141d6f4bb: sete cl
    rcx = t82;

    // 0x141d6f4be: and ecx, edx
    rcx = t83;

    // 0x141d6f4c0: mov r8, rcx
    r8 = v5572;

    // 0x141d6f4d4: mov rsi, r11
    rsi = v5433;

    // 0x141d6f4d7: xor rsi, rdx
    rsi = t84;

    // 0x141d6f4da: imul rsi, rdx
    rsi = t85;

    // 0x141d6f4de: mov rcx, rsi
    rcx = v5603;

    // 0x141d6f4e1: shr rcx, 0x3c
    rcx = t86;

    // 0x141d6f4e5: mov r11, rsi
    r11 = v5603;

    // 0x141d6f4e8: shr r11, 0x20
    r11 = t87;

    // 0x141d6f4ec: shr r11, cl
    r11 = t88;

    // 0x141d6f4ef: xor r11, rsi
    r11 = t89;

    // 0x141d6f4f2: imul r11, rdx
    r11 = t90;

    // 0x141d6f4f6: xor r11, rax
    r11 = t91;

    // 0x141d6f4f9: sub r11, r10
    r11 = t92;

    // 0x141d6f4fc: sub r11, rbx
    r11 = t93;

    // 0x141d6f509: add r14, r11
    r14 = t94;

    // 0x141d6f50c: imul r14, r8
    r14 = t95;

    // 0x141d6f510: lea rax, [rbx + r14]
    rax = t96;

    // 0x141d6f518: mov rsi, rbx
    rsi = v5547;

    // 0x141d6f525: sub r12, rax
    r12 = t97;

    // 0x141d6f528: sub r12, r10
    r12 = t98;

    // 0x141d6f535: mov rbx, r15
    rbx = v4872;

    // 0x141d6f538: xor rbx, r11
    rbx = v5713;

    // 0x141d6f53f: mov rcx, rbx
    rcx = v5724;

    // 0x141d6f546: mov r13, rbx
    r13 = v5724;

    // 0x141d6f54d: shr r13, cl
    r13 = v5739;

    // 0x141d6f55b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2827;

    // 0x141d6f575: mov r9, rsi
    r9 = v5693;

    // 0x141d6f578: sub r13, r14
    r13 = t99;

    // 0x141d6f57b: sub r13, r12
    r13 = v5817;

    // 0x141d6f588: mov rsi, r15
    rsi = v4872;

    // 0x141d6f58b: xor r15, r11
    r15 = v5833;

    // 0x141d6f592: mov rcx, r15
    rcx = v5844;

    // 0x141d6f599: mov rbx, r15
    rbx = v5844;

    // 0x141d6f5ad: add r8, r13
    r8 = t100;

    // 0x141d6f5c1: mov r13, rsi
    r13 = v5835;

    // 0x141d6f5c4: xor r13, r11
    r13 = v5894;

    // 0x141d6f5cb: mov rcx, r13
    rcx = v5905;

    // 0x141d6f5d2: mov r15, r13
    r15 = v5905;

    // 0x141d6f5e3: mov rax, qword ptr [rbp - 0x40]
    rax = v3716;

    // 0x141d6f612: mov rax, rsi
    rax = v5835;

    // 0x141d6f615: xor rax, r11
    rax = v5995;

    // 0x141d6f61c: mov rcx, rax
    rcx = v6006;

    // 0x141d6f623: mov r15, rax
    r15 = v6006;

    // 0x141d6f658: mov rax, rsi
    rax = v5835;

    // 0x141d6f65b: xor rax, rdx
    rax = v6079;

    // 0x141d6f662: mov rcx, rax
    rcx = v6090;

    // 0x141d6f669: mov r15, rax
    r15 = v6090;

    // 0x141d6f699: mov rdx, rsi
    rdx = v5835;

    // 0x141d6f69c: xor rdx, rdi
    rdx = v6156;

    // 0x141d6f6a3: mov rcx, rdx
    rcx = v6167;

    // 0x141d6f6aa: mov r15, rdx
    r15 = v6167;

    // 0x141d6f6ba: mov r11, rax
    r11 = v6203;

    // 0x141d6f6cd: sub r15, r14
    r15 = t101;

    // 0x141d6f6d0: sub r15, r12
    r15 = v6246;

    // 0x141d6f6d3: sub r15, r8
    r15 = v6254;

    // 0x141d6f6e0: add rax, r15
    rax = t102;

    // 0x141d6f6ea: add r10, qword ptr [rbp - 0x68]
    r10 = t103;

    // 0x141d6f6ee: add r10, r12
    r10 = v6288;

    // 0x141d6f6f1: add r10, r8
    r10 = v6296;

    // 0x141d6f6fe: add rcx, r10
    rcx = t104;

    // 0x141d6f705: mov r13, r11
    r13 = v6210;

    // 0x141d6f70c: add rcx, rax
    rcx = v6314;

    // 0x141d6f713: mov rax, rsi
    rax = v5835;

    // 0x141d6f716: mov r14, qword ptr [rbp - 0x60]
    r14 = v3048;

    // 0x141d6f71a: sub rax, r14
    rax = t105;

    // 0x141d6f71f: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4416;

    // 0x141d6f726: or rcx, qword ptr [rbp - 0x110]
    rcx = v4336;

    // 0x141d6f72d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3961;

    // 0x141d6f731: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4284;

    // 0x141d6f73d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3974;

    // 0x141d6f744: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4299;

    // 0x141d6f75b: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2875;

    // 0x141d6f762: mov ebx, r10d
    rbx = t106;

    // 0x141d6f765: or ebx, ecx
    rbx = t107;

    // 0x141d6f767: add ecx, r10d
    rcx = t108;

    // 0x141d6f76a: sub ecx, ebx
    rcx = t109;

    // 0x141d6f76c: mov r8d, ecx
    r8 = t109;

    // 0x141d6f76f: shl rcx, 0x1d
    rcx = t110;

    // 0x141d6f773: mov r11, qword ptr [rbp - 0x58]
    r11 = v2792;

    // 0x141d6f777: mov esi, r11d
    rsi = t111;

    // 0x141d6f77a: and esi, 0x1fffffff
    rsi = t112;

    // 0x141d6f780: or rsi, rcx
    rsi = t113;

    // 0x141d6f783: or rdx, qword ptr [rbp - 0x78]
    rdx = v5106;

    // 0x141d6f78f: add r14, rax
    r14 = v6360;

    // 0x141d6f792: mov r12, qword ptr [rbp - 0x38]
    r12 = v3193;

    // 0x141d6f7a2: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5572;

    // 0x141d6f7a9: or rcx, qword ptr [rbp - 0xd0]
    rcx = t114;

    // 0x141d6f7b4: sub r15, r14
    r15 = t115;

    // 0x141d6f7b7: imul r15, rcx
    r15 = t116;

    // 0x141d6f7c4: mov rdx, rdi
    rdx = v6407;

    // 0x141d6f7ca: sub rdx, r14
    rdx = t115;

    // 0x141d6f7cd: sub rdx, r15
    rdx = t117;

    // 0x141d6f7d5: lea rcx, [r14 + r15]
    rcx = t118;

    // 0x141d6f7d9: add rcx, rdx
    rcx = v6618;

    // 0x141d6f7e2: and r8d, r9d
    r8 = t119;

    // 0x141d6f7e5: lea edi, [r11 - 1]
    rdi = t120;

    // 0x141d6f7e9: and edi, r9d
    rdi = t121;

    // 0x141d6f7f8: seta r9b
    r9 = t122;

    // 0x141d6f7fc: lea edi, [r10 + r9]
    rdi = t123;

    // 0x141d6f800: add edi, 0x7fffff
    rdi = t124;

    // 0x141d6f806: and edi, r11d
    rdi = t125;

    // 0x141d6f80c: seta r8b
    r8 = t126;

    // 0x141d6f810: add ebx, r9d
    rbx = t127;

    // 0x141d6f819: sete bl
    rbx = t128;

    // 0x141d6f81c: and r9b, bl
    r9 = t129;

    // 0x141d6f81f: or r9b, r8b
    r9 = t130;

    // 0x141d6f828: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4005;

    // 0x141d6f82f: mov r8, qword ptr [rbp - 0x98]
    r8 = v4314;

    // 0x141d6f83a: sbb r9b, 0
    r9 = t131;

    // 0x141d6f848: and rsi, rdi
    rsi = t132;

    // 0x141d6f84b: sub rsi, r14
    rsi = t133;

    // 0x141d6f84e: neg r9b
    r9 = t134;

    // 0x141d6f851: movzx edi, r9b
    rdi = t135;

    // 0x141d6f855: shl rdi, 0x3a
    rdi = t136;

    // 0x141d6f859: add rsi, rdi
    rsi = t137;

    // 0x141d6f85c: sub rsi, r15
    rsi = t138;

    // 0x141d6f85f: add r15, rax
    r15 = v6568;

    // 0x141d6f862: sub rsi, rdx
    rsi = v6796;

    // 0x141d6f865: add r15, rdx
    r15 = v6804;

    // 0x141d6f86d: add rcx, rsi
    rcx = v6620;

    // 0x141d6f870: add r15, rsi
    r15 = v6820;

    // 0x141d6f873: neg r15
    r15 = t139;

    // 0x141d6f87a: add r15, rcx
    r15 = v6832;

    // 0x141d6f8a8: mov r10, qword ptr [rbp - 0x70]
    r10 = v3061;

    // 0x141d6f8ac: imul r12, r10
    r12 = t140;

    // 0x141d6f8ba: imul r10, rax
    r10 = t141;

    // 0x141d6f8be: add r13, r10
    r13 = t142;

    // 0x141d6f8c6: sub r10, r13
    r10 = v6908;

    // 0x141d6f8c9: mov r15, rbx
    r15 = v6742;

    // 0x141d6f8fb: mov r11, rbx
    r11 = v6742;

    // 0x141d6f902: mov rcx, rbx
    rcx = v6742;

    // 0x141d6f950: mov rax, r15
    rax = v6932;

    // 0x141d6f9b0: lea rsi, [r10 + r8]
    rsi = t143;

    // 0x141d6f9b4: mov r14, qword ptr [rbp - 0x60]
    r14 = v6542;

    // 0x141d6f9b8: imul rsi, r14
    rsi = t144;

    // 0x141d6f9bc: add r13, rsi
    r13 = v7308;

    // 0x141d6f9bf: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3141;

    // 0x141d6f9c3: lea rdx, [r10 + rcx]
    rdx = t145;

    // 0x141d6f9c7: sub rdx, rsi
    rdx = t146;

    // 0x141d6f9ca: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3193;

    // 0x141d6f9d6: mov r8, qword ptr [rbp - 0x58]
    r8 = v2792;

    // 0x141d6f9da: mov rbx, r8
    rbx = v7351;

    // 0x141d6f9dd: shr rbx, cl
    rbx = t147;

    // 0x141d6f9e0: add r10, rbx
    r10 = t148;

    // 0x141d6f9e3: sub r10, rsi
    r10 = t149;

    // 0x141d6f9f3: imul rax, qword ptr [rbp - 0x70]
    rax = t150;

    // 0x141d6f9f8: add r12, r13
    r12 = t151;

    // 0x141d6f9fb: sub rax, r13
    rax = t152;

    // 0x141d6f9fe: mov r13, qword ptr [rbp - 0x20]
    r13 = v5782;

    // 0x141d6fa06: add r12, rdx
    r12 = v7391;

    // 0x141d6fa09: sub r10, rdx
    r10 = v7370;

    // 0x141d6fa0c: sub rax, rdx
    rax = v7399;

    // 0x141d6fa0f: mov r11, qword ptr [rbp - 0x40]
    r11 = v5947;

    // 0x141d6fa17: add r12, r10
    r12 = v7413;

    // 0x141d6fa1a: sub rax, r10
    rax = v7429;

    // 0x141d6fa1d: mov r10, qword ptr [rbp - 0x50]
    r10 = v6210;

    // 0x141d6fa25: add rax, r12
    rax = v7443;

    // 0x141d6fa36: mov rsi, rdi
    rsi = v7332;

    // 0x141d6fa3c: mov r12, qword ptr [rbp - 0x128]
    r12 = v3074;

    // 0x141d6fa43: mov rdx, r12
    rdx = v7495;

    // 0x141d6fa46: sub rdx, rax
    rdx = t153;

    // 0x141d6fa53: add rcx, rdx
    rcx = t154;

    // 0x141d6fa56: mov r15, qword ptr [rbp - 0xf0]
    r15 = v5491;

    // 0x141d6fa5d: or r15, qword ptr [rbp - 0xf8]
    r15 = t155;

    // 0x141d6fa72: or r15, qword ptr [rbp - 0x100]
    r15 = t156;

    // 0x141d6fa79: setne sil
    rsi = t157;

    // 0x141d6fa7d: or sil, dil
    rsi = t157;

    // 0x141d6fa80: and sil, dl
    rsi = t158;

    // 0x141d6fa83: mov rdx, r10
    rdx = v7459;

    // 0x141d6fa86: or rdx, r11
    rdx = v7437;

    // 0x141d6fa90: mov rdi, rdx
    rdi = v7564;

    // 0x141d6fa93: or rdi, r13
    rdi = v7407;

    // 0x141d6fa96: movzx edx, sil
    rdx = t159;

    // 0x141d6fa9a: or rdi, rdx
    rdi = v7593;

    // 0x141d6fab1: imul rcx, rdi
    rcx = t160;

    // 0x141d6fab5: add rdx, rcx
    rdx = t161;

    // 0x141d6fac9: mov r9, qword ptr [rbp - 0x48]
    r9 = v3387;

    // 0x141d6facd: mov rsi, r9
    rsi = v7648;

    // 0x141d6fad0: xor rsi, rax
    rsi = v7646;

    // 0x141d6fad7: mov rcx, rsi
    rcx = v7659;

    // 0x141d6fade: mov rdx, rsi
    rdx = v7659;

    // 0x141d6fae5: shr rdx, cl
    rdx = v7674;

    // 0x141d6faf5: mov rdi, r9
    rdi = v7648;

    // 0x141d6faf8: mov r15, r9
    r15 = v7648;

    // 0x141d6fafb: xor rdi, rsi
    rdi = v7695;

    // 0x141d6fb02: mov rcx, rdi
    rcx = v7708;

    // 0x141d6fb09: mov r9, rdi
    r9 = v7708;

    // 0x141d6fb54: mov rdi, r8
    rdi = v7351;

    // 0x141d6fb57: add rdi, rcx
    rdi = t162;

    // 0x141d6fb67: sub rdx, rcx
    rdx = v7776;

    // 0x141d6fb6a: add rdi, rdx
    rdi = t163;

    // 0x141d6fb6d: mov rdx, rdi
    rdx = v7808;

    // 0x141d6fb70: add rbx, rsi
    rbx = v7355;

    // 0x141d6fb73: sub rbx, rcx
    rbx = v7818;

    // 0x141d6fb76: add rcx, rax
    rcx = v7770;

    // 0x141d6fb79: mov rax, r14
    rax = v7306;

    // 0x141d6fb7c: or rax, r13
    rax = v7842;

    // 0x141d6fb7f: imul rax, rdi
    rax = t164;

    // 0x141d6fb83: sub rbx, rax
    rbx = t165;

    // 0x141d6fb86: sub rdx, rax
    rdx = t166;

    // 0x141d6fb89: add rcx, rax
    rcx = t167;

    // 0x141d6fb90: sub rdx, rbx
    rdx = v7863;

    // 0x141d6fb93: add rcx, rbx
    rcx = v7871;

    // 0x141d6fba0: add rax, rcx
    rax = t168;

    // 0x141d6fba7: add rax, rdx
    rax = v7901;

    // 0x141d6fbae: mov r9, qword ptr [rbp - 0x28]
    r9 = v6390;

    // 0x141d6fbb2: mov rax, r9
    rax = v7932;

    // 0x141d6fbd5: or rsi, rdi
    rsi = v7972;

    // 0x141d6fc39: mov r13, qword ptr [rbp - 0x148]
    r13 = v3113;

    // 0x141d6fc40: sub rsi, r13
    rsi = t169;

    // 0x141d6fc43: add rsi, rax
    rsi = v8161;

    // 0x141d6fc46: mov r10, qword ptr [rbp - 0x10]
    r10 = v6407;

    // 0x141d6fc4d: mov r8, r12
    r8 = v7495;

    // 0x141d6fc50: or eax, r8d
    rax = t170;

    // 0x141d6fc53: lea ebx, [r10 + r12]
    rbx = t171;

    // 0x141d6fc57: mov edx, ebx
    rdx = t171;

    // 0x141d6fc59: sub ebx, eax
    rbx = t172;

    // 0x141d6fc5b: imul rsi, r14
    rsi = t173;

    // 0x141d6fc69: and edx, edi
    rdx = t174;

    // 0x141d6fc6b: and ebx, edi
    rbx = t175;

    // 0x141d6fc6d: mov rcx, r10
    rcx = v8177;

    // 0x141d6fc80: mov r11, r12
    r11 = v7495;

    // 0x141d6fc83: shr r11, 0x1d
    r11 = t176;

    // 0x141d6fc87: lea edi, [rcx + r11]
    rdi = t177;

    // 0x141d6fc8b: or ecx, r11d
    rcx = t178;

    // 0x141d6fc93: seta r12b
    r12 = t179;

    // 0x141d6fc9b: seta al
    rax = t180;

    // 0x141d6fc9e: add edi, r12d
    rdi = t181;

    // 0x141d6fca1: mov edx, edi
    rdx = t181;

    // 0x141d6fca3: sub edi, ecx
    rdi = t182;

    // 0x141d6fca5: sub edi, eax
    rdi = t183;

    // 0x141d6fca7: mov r15d, edi
    r15 = t183;

    // 0x141d6fcaa: shl rdi, 0x1d
    rdi = t184;

    // 0x141d6fcae: or rbx, rdi
    rbx = t185;

    // 0x141d6fcb1: and edx, r9d
    rdx = t186;

    // 0x141d6fcb4: and r15d, r9d
    r15 = t187;

    // 0x141d6fcb7: shr r8, 0x3a
    r8 = t188;

    // 0x141d6fcc2: or dil, r8b
    rdi = t189;

    // 0x141d6fcc8: seta r14b
    r14 = t190;

    // 0x141d6fccc: add r11d, r12d
    r11 = t191;

    // 0x141d6fcd6: sete r11b
    r11 = t192;

    // 0x141d6fcda: and r12b, r11b
    r12 = t193;

    // 0x141d6fcdd: or r12b, r14b
    r12 = t194;

    // 0x141d6fce3: seta dl
    rdx = t195;

    // 0x141d6fcf0: mov r14, qword ptr [rbp - 0x120]
    r14 = v4562;

    // 0x141d6fcf7: mov r15, qword ptr [rbp - 0x118]
    r15 = v4769;

    // 0x141d6fd02: add ecx, eax
    rcx = t196;

    // 0x141d6fd04: neg ecx
    rcx = t197;

    // 0x141d6fd0c: sete cl
    rcx = t198;

    // 0x141d6fd0f: add r10b, r8b
    r10 = t189;

    // 0x141d6fd12: add r10b, r12b
    r10 = t199;

    // 0x141d6fd15: and al, cl
    rax = t200;

    // 0x141d6fd17: or al, dl
    rax = t201;

    // 0x141d6fd19: add al, dil
    rax = t202;

    // 0x141d6fd1c: sub r10b, al
    r10 = t203;

    // 0x141d6fd1f: movzx eax, r10b
    rax = t204;

    // 0x141d6fd23: shl rax, 0x3a
    rax = t205;

    // 0x141d6fd31: and rbx, rcx
    rbx = t206;

    // 0x141d6fd34: mov rcx, r13
    rcx = v8159;

    // 0x141d6fd37: sub rbx, r13
    rbx = t207;

    // 0x141d6fd3a: sub rbx, rsi
    rbx = t208;

    // 0x141d6fd3d: add rbx, rax
    rbx = t209;

    // 0x141d6fd40: mov r9, qword ptr [rbp - 0x20]
    r9 = v5782;

    // 0x141d6fd48: add rbx, rsi
    rbx = v8205;

    // 0x141d6fd4b: add rcx, rbx
    rcx = t210;

    // 0x141d6fd4e: neg rbx
    rbx = t211;

    // 0x141d6fd51: mov r8, qword ptr [rbp - 0x88]
    r8 = v7564;

    // 0x141d6fd5c: add rbx, rcx
    rbx = v8596;

    // 0x141d6fd69: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3193;

    // 0x141d6fd70: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3387;

    // 0x141d6fd84: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3694;

    // 0x141d6fd8b: or rdx, qword ptr [rbp - 0x150]
    rdx = v3600;

    // 0x141d6fd92: or rdx, qword ptr [rbp - 0x158]
    rdx = v3498;

    // 0x141d6fda2: or rdx, qword ptr [rbp - 0x50]
    rdx = v8682;

    // 0x141d6fda6: imul rdx, rcx
    rdx = v8649;

    // 0x141d6fdbe: mov rax, qword ptr [rbp - 0x80]
    rax = v3141;

    // 0x141d6fdc2: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7286;

    // 0x141d6fdc9: sub rax, rcx
    rax = t212;

    // 0x141d6fdcc: imul rax, qword ptr [rbp - 0x90]
    rax = t213;

    // 0x141d6fdd4: add rax, rcx
    rax = t214;

    // 0x141d6fddb: mov r14, qword ptr [rbp - 0xa0]
    r14 = v6932;

    // 0x141d6fde2: mov rax, r14
    rax = v8759;

    // 0x141d6fde5: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3154;

    // 0x141d6fdec: sub rax, rcx
    rax = t215;

    // 0x141d6fdef: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6542;

    // 0x141d6fdf3: imul rax, rsi
    rax = t216;

    // 0x141d6fdf7: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6390;

    // 0x141d6fdfb: sub rdx, rcx
    rdx = t215;

    // 0x141d6fdfe: sub rdx, rax
    rdx = t217;

    // 0x141d6fe05: add rdx, rax
    rdx = v8775;

    // 0x141d6fe08: add rcx, rdx
    rcx = t218;

    // 0x141d6fe0b: neg rdx
    rdx = t219;

    // 0x141d6fe12: add rdx, rcx
    rdx = v8809;

    // 0x141d6fe3d: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3167;

    // 0x141d6fe44: mov r10, rcx
    r10 = v8869;

    // 0x141d6fe47: imul r10, r8
    r10 = t220;

    // 0x141d6fe4b: add rax, r10
    rax = t221;

    // 0x141d6fe53: sub r10, rax
    r10 = v8873;

    // 0x141d6fe56: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6407;

    // 0x141d6fe5a: add rdx, r10
    rdx = v8889;

    // 0x141d6fe5d: imul rdx, rsi
    rdx = t222;

    // 0x141d6fe6f: imul rsi, rcx
    rsi = t223;

    // 0x141d6fe77: sub r10, rdx
    r10 = t224;

    // 0x141d6fe7a: lea r13, [r10 + r14]
    r13 = v8939;

    // 0x141d6fea5: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7016;

    // 0x141d6feb8: mov r9, r14
    r9 = v8759;

    // 0x141d6feef: mov r15, r14
    r15 = v8759;

    // 0x141d6ff21: mov r12, qword ptr [rbp - 0x168]
    r12 = v2673;

    // 0x141d6ff28: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6339;

    // 0x141d6ff30: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6860;

    // 0x141d6ff3c: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7465;

    // 0x141d6ff45: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7627;

    // 0x141d6ff51: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7913;

    // 0x141d6ff65: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8705;

    // 0x141d6ff71: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8740;

    // 0x141d6ff7d: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8829;

    // 0x141d6ff9a: sub r10, r13
    r10 = v8939;

    // 0x141d6ff9d: add r10, rcx
    r10 = t225;

    // 0x141d6ffaf: add r10, rcx
    r10 = t226;

    // 0x141d6ffb5: imul r8, qword ptr [rbp - 0xd8]
    r8 = t227;

    // 0x141d6ffbd: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8907;

    // 0x141d6ffc1: sub r8, rax
    r8 = v9406;

    // 0x141d6ffc4: sub r8, rdx
    r8 = t228;

    // 0x141d6ffc7: add rax, qword ptr [rbp - 0x38]
    rax = v8924;

    // 0x141d6ffcb: add rax, rdx
    rax = t229;

    // 0x141d6ffce: sub r8, r13
    r8 = v9420;

    // 0x141d6ffd1: add rax, r13
    rax = v9436;

    // 0x141d6ffd4: mov r14, qword ptr [rbp - 0x40]
    r14 = v5947;

    // 0x141d6ffdc: sub r8, r10
    r8 = v9444;

    // 0x141d6ffdf: add rax, r10
    rax = v9452;

    // 0x141d6ffe2: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6210;

    // 0x141d6ffea: add rax, r8
    rax = v9474;

    // 0x141d7001f: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4438;

    // 0x141d70026: imul rax, rcx
    rax = v9536;

    // 0x141d70034: imul rdx, rcx
    rdx = v9544;

    // 0x141d7004a: sub rdx, rcx
    rdx = v9546;

    // 0x141d7005a: imul rsi, qword ptr [rbp - 0xd0]
    rsi = v9574;

    // 0x141d70072: imul rdi, qword ptr [rbp - 0xc8]
    rdi = t230;

    // 0x141d7007a: sub rdx, rdi
    rdx = t231;

    // 0x141d70087: add r8, rdx
    r8 = t232;

    // 0x141d7008f: sub rdx, r8
    rdx = v9608;

    // 0x141d7009c: add r9, rdx
    r9 = t233;

    // 0x141d700a3: sub rdx, r9
    rdx = v9630;

    // 0x141d700b0: add r10, rdx
    r10 = t234;

    // 0x141d700be: add rax, rcx
    rax = v9674;

    // 0x141d700c4: add rax, rdi
    rax = t235;

    // 0x141d700c7: add rax, r8
    rax = v9698;

    // 0x141d700ca: add rax, r9
    rax = v9706;

    // 0x141d700cd: add rax, r10
    rax = v9714;

    // 0x141d700da: add rcx, rax
    rcx = t236;

    // 0x141d700dd: add rcx, qword ptr [rbp - 0x68]
    rcx = t237;

    // 0x141d700e8: pop rbp
    rbp = v2057;

    // 0x14041114c: mov rsp, r12
    rsp = v9216;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9231;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9244;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9257;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9270;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8618;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9294;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9307;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9320;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9488;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9780;

    // 0x14014ff7b: mov rax, rcx
    rax = v9774;

    // 0x14014ff88: mov r10, rsi
    r10 = v9908;

    // 0x14014ff8b: imul r10, r8
    r10 = t238;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9916;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t239;

    // 0x14014ff96: mov rcx, r10
    rcx = v9916;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t240;

    // 0x14014ff9d: shr rbx, cl
    rbx = t241;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9830;

    // 0x14014ffa3: xor rbx, r10
    rbx = t242;

    // 0x14014ffa6: imul rbx, r8
    rbx = t243;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t244;

    // 0x14014ffad: shl rax, 0x30
    rax = t245;

    // 0x14014ffb1: or rax, r9
    rax = t246;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t247;

    // 0x14014ffc9: neg rcx
    rcx = t248;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t249;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t250;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t251;

    // 0x14014fff8: imul rdx, rbx
    rdx = t252;

    // 0x140150003: sub r9, rdx
    r9 = t253;

    // 0x140150006: mov rdx, rax
    rdx = v9972;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t254;
    *(uint8_t*)0x7fff001fee4e = t255;
    *(uint8_t*)0x7fff001fee4d = t256;
    *(uint8_t*)0x7fff001fee4c = t257;
    *(uint8_t*)0x7fff001fee4b = t258;
    *(uint8_t*)0x7fff001fee4a = t259;
    *(uint8_t*)0x7fff001fee49 = t260;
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
    *(uint8_t*)0x7fff001fee77 = t261;
    *(uint8_t*)0x7fff001fee76 = t262;
    *(uint8_t*)0x7fff001fee75 = t263;
    *(uint8_t*)0x7fff001fee74 = t264;
    *(uint8_t*)0x7fff001fee73 = t265;
    *(uint8_t*)0x7fff001fee72 = t266;
    *(uint8_t*)0x7fff001fee71 = t267;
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
    *(uint8_t*)0x7fff001fee97 = t268;
    *(uint8_t*)0x7fff001fee96 = t269;
    *(uint8_t*)0x7fff001fee95 = t270;
    *(uint8_t*)0x7fff001fee94 = t271;
    *(uint8_t*)0x7fff001fee93 = t272;
    *(uint8_t*)0x7fff001fee92 = t273;
    *(uint8_t*)0x7fff001fee91 = t274;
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
    *(uint8_t*)0x7fff001feecf = t275;
    *(uint8_t*)0x7fff001feece = t276;
    *(uint8_t*)0x7fff001feecd = t277;
    *(uint8_t*)0x7fff001feecc = t278;
    *(uint8_t*)0x7fff001feecb = t279;
    *(uint8_t*)0x7fff001feeca = t280;
    *(uint8_t*)0x7fff001feec9 = t281;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t282;
    *(uint8_t*)0x7fff001fee26 = t283;
    *(uint8_t*)0x7fff001fee25 = t284;
    *(uint8_t*)0x7fff001fee24 = t285;
    *(uint8_t*)0x7fff001fee23 = t286;
    *(uint8_t*)0x7fff001fee22 = t287;
    *(uint8_t*)0x7fff001fee21 = t288;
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
    *(uint8_t*)0x7fff001fef2f = t289;
    *(uint8_t*)0x7fff001fef2e = t290;
    *(uint8_t*)0x7fff001fef2d = t291;
    *(uint8_t*)0x7fff001fef2c = t292;
    *(uint8_t*)0x7fff001fef2b = t293;
    *(uint8_t*)0x7fff001fef2a = t294;
    *(uint8_t*)0x7fff001fef29 = t295;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t296;
    *(uint8_t*)0x7fff001fef3e = t297;
    *(uint8_t*)0x7fff001fef3d = t298;
    *(uint8_t*)0x7fff001fef3c = t299;
    *(uint8_t*)0x7fff001fef3b = t300;
    *(uint8_t*)0x7fff001fef3a = t301;
    *(uint8_t*)0x7fff001fef39 = t302;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t303;
    *(uint8_t*)0x7fff001fef46 = t304;
    *(uint8_t*)0x7fff001fef45 = t305;
    *(uint8_t*)0x7fff001fef44 = t306;
    *(uint8_t*)0x7fff001fef43 = t307;
    *(uint8_t*)0x7fff001fef42 = t308;
    *(uint8_t*)0x7fff001fef41 = t309;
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
    *(uint8_t*)0x7fff001fef67 = t310;
    *(uint8_t*)0x7fff001fef66 = t311;
    *(uint8_t*)0x7fff001fef65 = t312;
    *(uint8_t*)0x7fff001fef64 = t313;
    *(uint8_t*)0x7fff001fef63 = t314;
    *(uint8_t*)0x7fff001fef62 = t315;
    *(uint8_t*)0x7fff001fef61 = t316;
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
    *(uint8_t*)0x7fff001fef97 = t317;
    *(uint8_t*)0x7fff001fef96 = t318;
    *(uint8_t*)0x7fff001fef95 = t319;
    *(uint8_t*)0x7fff001fef94 = t320;
    *(uint8_t*)0x7fff001fef93 = t321;
    *(uint8_t*)0x7fff001fef92 = t322;
    *(uint8_t*)0x7fff001fef91 = t323;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t324;
    *(uint8_t*)0x7fff001fef9e = t325;
    *(uint8_t*)0x7fff001fef9d = t326;
    *(uint8_t*)0x7fff001fef9c = t327;
    *(uint8_t*)0x7fff001fef9b = t328;
    *(uint8_t*)0x7fff001fef9a = t329;
    *(uint8_t*)0x7fff001fef99 = t330;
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
    *(uint8_t*)0x7fff001fefb7 = t331;
    *(uint8_t*)0x7fff001fefb6 = t332;
    *(uint8_t*)0x7fff001fefb5 = t333;
    *(uint8_t*)0x7fff001fefb4 = t334;
    *(uint8_t*)0x7fff001fefb3 = t335;
    *(uint8_t*)0x7fff001fefb2 = t336;
    *(uint8_t*)0x7fff001fefb1 = t337;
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

    // 0x1403f8140: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14141435c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14141436d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d6eb83: push rbp
    *(uint8_t*)0x7fff001fee37 = t310;
    *(uint8_t*)0x7fff001fee36 = t311;
    *(uint8_t*)0x7fff001fee35 = t312;
    *(uint8_t*)0x7fff001fee34 = t313;
    *(uint8_t*)0x7fff001fee33 = t314;
    *(uint8_t*)0x7fff001fee32 = t315;
    *(uint8_t*)0x7fff001fee31 = t316;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d6eba8: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf94c91eafb44b17d;

    // 0x141d6ebab: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141d6ebbb: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf94c91eafb44b17e;

    // 0x141d6ebc4: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2827;

    // 0x141d6ebcd: mov ecx, r9d
    *(bytes<0>*)<sym> = t338;

    // 0x141d6ebd0: and ecx, edx
    *(bytes<0>*)<sym> = t339;

    // 0x141d6ebd2: mov dword ptr [rbp - 0x2c], ecx
    *(uint8_t*)0x7fff001fee07 = t340;
    *(uint8_t*)0x7fff001fee06 = t341;
    *(uint8_t*)0x7fff001fee05 = t342;
    *(uint8_t*)0x7fff001fee04 = t343;
    *(uint32_t*)0x7fff001fee04 = v2847;

    // 0x141d6ebd5: lea ecx, [r9 + 0x58]
    *(bytes<0>*)<sym> = t344;

    // 0x141d6ebd9: and ecx, edx
    *(bytes<0>*)<sym> = t345;

    // 0x141d6ebe2: mov eax, r10d
    *(bytes<0>*)<sym> = t346;

    // 0x141d6ebe5: and eax, edx
    *(bytes<0>*)<sym> = t347;

    // 0x141d6ebe7: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = t348;
    *(uint8_t*)0x7fff001fed82 = t349;
    *(uint8_t*)0x7fff001fed81 = t350;
    *(uint32_t*)0x7fff001fed80 = v2885;

    // 0x141d6ebf5: cmp ecx, 0x58
    *(bytes<0>*)<sym> = t351;

    // 0x141d6ebfb: lea esi, [rdx + r10]
    *(bytes<0>*)<sym> = t352;

    // 0x141d6ebff: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t353;
    *(uint8_t*)0x7fff001fed8e = t354;
    *(uint8_t*)0x7fff001fed8d = t355;
    *(uint8_t*)0x7fff001fed8c = t356;
    *(uint8_t*)0x7fff001fed8b = t357;
    *(uint8_t*)0x7fff001fed8a = t358;
    *(uint8_t*)0x7fff001fed89 = t359;
    *(uint64_t*)0x7fff001fed88 = v2875;

    // 0x141d6ec13: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t360;
    *(uint8_t*)0x7fff001fedde = t361;
    *(uint8_t*)0x7fff001feddd = t362;
    *(uint8_t*)0x7fff001feddc = t363;
    *(uint8_t*)0x7fff001feddb = t364;
    *(uint8_t*)0x7fff001fedda = t365;
    *(uint8_t*)0x7fff001fedd9 = t366;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x141d6ec1b: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t367;

    // 0x141d6ec28: movzx edx, dl
    *(bytes<0>*)<sym> = t368;
    *(bytes<0>*)<sym> = t369;

    // 0x141d6ec51: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x46;
    *(uint8_t*)0x7fff001fed56 = 0x90;
    *(uint8_t*)0x7fff001fed55 = 0xa9;
    *(uint8_t*)0x7fff001fed54 = 0x70;
    *(uint8_t*)0x7fff001fed53 = 0xe1;
    *(uint8_t*)0x7fff001fed52 = 0x95;
    *(uint8_t*)0x7fff001fed51 = 0x6;
    *(uint64_t*)0x7fff001fed50 = v3035;

    // 0x141d6ec5d: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t370;
    *(uint8_t*)0x7fff001fedd6 = t371;
    *(uint8_t*)0x7fff001fedd5 = t372;
    *(uint8_t*)0x7fff001fedd4 = t373;
    *(uint8_t*)0x7fff001fedd3 = t374;
    *(uint8_t*)0x7fff001fedd2 = t375;
    *(uint8_t*)0x7fff001fedd1 = t376;
    *(uint64_t*)0x7fff001fedd0 = v3048;

    // 0x141d6ec66: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t377;
    *(uint8_t*)0x7fff001fedc6 = t378;
    *(uint8_t*)0x7fff001fedc5 = t379;
    *(uint8_t*)0x7fff001fedc4 = t380;
    *(uint8_t*)0x7fff001fedc3 = t381;
    *(uint8_t*)0x7fff001fedc2 = t382;
    *(uint8_t*)0x7fff001fedc1 = t383;
    *(uint64_t*)0x7fff001fedc0 = v3061;

    // 0x141d6ec6f: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t384;
    *(uint8_t*)0x7fff001fed0e = t385;
    *(uint8_t*)0x7fff001fed0d = t386;
    *(uint8_t*)0x7fff001fed0c = t387;
    *(uint8_t*)0x7fff001fed0b = t388;
    *(uint8_t*)0x7fff001fed0a = t389;
    *(uint8_t*)0x7fff001fed09 = t390;
    *(uint64_t*)0x7fff001fed08 = v3074;

    // 0x141d6ec7e: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3087;

    // 0x141d6ec8a: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3100;

    // 0x141d6ec99: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t391;
    *(uint8_t*)0x7fff001fecee = t392;
    *(uint8_t*)0x7fff001feced = t393;
    *(uint8_t*)0x7fff001fecec = t394;
    *(uint8_t*)0x7fff001feceb = t395;
    *(uint8_t*)0x7fff001fecea = t396;
    *(uint8_t*)0x7fff001fece9 = t397;
    *(uint64_t*)0x7fff001fece8 = v3113;

    // 0x141d6ecb0: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t398;
    *(uint8_t*)0x7fff001fee1e = t399;
    *(uint8_t*)0x7fff001fee1d = t400;
    *(uint8_t*)0x7fff001fee1c = t401;
    *(uint8_t*)0x7fff001fee1b = t402;
    *(uint8_t*)0x7fff001fee1a = t403;
    *(uint8_t*)0x7fff001fee19 = t404;
    *(uint64_t*)0x7fff001fee18 = v3128;

    // 0x141d6ecbc: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t405;
    *(uint8_t*)0x7fff001fedb6 = t406;
    *(uint8_t*)0x7fff001fedb5 = t407;
    *(uint8_t*)0x7fff001fedb4 = t408;
    *(uint8_t*)0x7fff001fedb3 = t409;
    *(uint8_t*)0x7fff001fedb2 = t410;
    *(uint8_t*)0x7fff001fedb1 = t411;
    *(uint64_t*)0x7fff001fedb0 = v3141;

    // 0x141d6ecc8: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t412;
    *(uint8_t*)0x7fff001fecd6 = t413;
    *(uint8_t*)0x7fff001fecd5 = t414;
    *(uint8_t*)0x7fff001fecd4 = t415;
    *(uint8_t*)0x7fff001fecd3 = t416;
    *(uint8_t*)0x7fff001fecd2 = t417;
    *(uint8_t*)0x7fff001fecd1 = t418;
    *(uint64_t*)0x7fff001fecd0 = v3154;

    // 0x141d6ecd7: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t419;
    *(uint8_t*)0x7fff001fed5e = t420;
    *(uint8_t*)0x7fff001fed5d = t421;
    *(uint8_t*)0x7fff001fed5c = t422;
    *(uint8_t*)0x7fff001fed5b = t423;
    *(uint8_t*)0x7fff001fed5a = t424;
    *(uint8_t*)0x7fff001fed59 = t425;
    *(uint64_t*)0x7fff001fed58 = v3167;

    // 0x141d6ecde: mov qword ptr [rcx + r13], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3126;

    // 0x141d6ecef: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1a2bda0816fc56cd;

    // 0x141d6ed05: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1a2bda0816fc56ce;

    // 0x141d6ed0c: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3224;

    // 0x141d6ed37: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xee;
    *(uint64_t*)0x7fff001fecc8 = v2673;

    // 0x141d6ed3e: lea r12d, [r9 + 0x50]
    *(bytes<0>*)<sym> = t426;

    // 0x141d6ed42: and r12d, r15d
    *(bytes<0>*)<sym> = t427;

    // 0x141d6ed47: cmp r12d, 0x50
    *(bytes<0>*)<sym> = t428;

    // 0x141d6ed4e: lea edx, [rcx + r10]
    *(bytes<0>*)<sym> = t429;

    // 0x141d6ed5c: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = t430;

    // 0x141d6ed69: movzx eax, cl
    *(bytes<0>*)<sym> = t431;
    *(bytes<0>*)<sym> = t432;

    // 0x141d6ede4: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3498;

    // 0x141d6edf5: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3387;

    // 0x141d6ee1b: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3474;

    // 0x141d6ee2f: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3600;

    // 0x141d6ee7a: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3694;

    // 0x141d6eeaf: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t433;
    *(uint8_t*)0x7fff001fee26 = t434;
    *(uint8_t*)0x7fff001fee25 = t435;
    *(uint8_t*)0x7fff001fee24 = t436;
    *(uint8_t*)0x7fff001fee23 = t437;
    *(uint8_t*)0x7fff001fee22 = t438;
    *(uint8_t*)0x7fff001fee21 = t439;
    *(uint64_t*)0x7fff001fee20 = v3757;

    // 0x141d6ef1c: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v3716;

    // 0x141d6ef30: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3193;

    // 0x141d6ef5f: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3961;

    // 0x141d6ef66: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v3974;

    // 0x141d6ef77: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t440;
    *(uint8_t*)0x7fff001fed96 = t441;
    *(uint8_t*)0x7fff001fed95 = t442;
    *(uint8_t*)0x7fff001fed94 = t443;
    *(uint8_t*)0x7fff001fed93 = t444;
    *(uint8_t*)0x7fff001fed92 = t445;
    *(uint8_t*)0x7fff001fed91 = t446;
    *(uint64_t*)0x7fff001fed90 = v4005;

    // 0x141d6f070: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v4284;

    // 0x141d6f078: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v4299;

    // 0x141d6f083: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v4314;

    // 0x141d6f08f: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4336;

    // 0x141d6f0d5: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4416;

    // 0x141d6f0ed: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4438;

    // 0x141d6f151: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = 0xe4;
    *(uint8_t*)0x7fff001fed16 = 0xc6;
    *(uint8_t*)0x7fff001fed15 = 0x72;
    *(uint8_t*)0x7fff001fed14 = 0xc0;
    *(uint8_t*)0x7fff001fed13 = 0x26;
    *(uint8_t*)0x7fff001fed12 = 0x1e;
    *(uint8_t*)0x7fff001fed11 = 0x22;
    *(uint64_t*)0x7fff001fed10 = v4562;

    // 0x141d6f214: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x14;
    *(uint8_t*)0x7fff001fed19 = 0xff;
    *(uint64_t*)0x7fff001fed18 = v4769;

    // 0x141d6f24a: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x6f;
    *(uint8_t*)0x7fff001fed06 = 0xf8;
    *(uint8_t*)0x7fff001fed05 = 0xd3;
    *(uint8_t*)0x7fff001fed04 = 0x37;
    *(uint8_t*)0x7fff001fed03 = 0x84;
    *(uint8_t*)0x7fff001fed02 = 0x8f;
    *(uint8_t*)0x7fff001fed01 = 0xfe;
    *(uint64_t*)0x7fff001fed00 = v4839;

    // 0x141d6f325: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x86a536e99d3ce488;

    // 0x141d6f335: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5106;

    // 0x141d6f416: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t447;
    *(uint8_t*)0x7fff001fed36 = t448;
    *(uint8_t*)0x7fff001fed35 = t449;
    *(uint8_t*)0x7fff001fed34 = t450;
    *(uint8_t*)0x7fff001fed33 = t451;
    *(uint8_t*)0x7fff001fed32 = t452;
    *(uint8_t*)0x7fff001fed31 = t453;
    *(uint64_t*)0x7fff001fed30 = v5369;

    // 0x141d6f437: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t454;
    *(uint8_t*)0x7fff001fed3e = t455;
    *(uint8_t*)0x7fff001fed3d = t456;
    *(uint8_t*)0x7fff001fed3c = t457;
    *(uint8_t*)0x7fff001fed3b = t458;
    *(uint8_t*)0x7fff001fed3a = t459;
    *(uint8_t*)0x7fff001fed39 = t460;
    *(uint64_t*)0x7fff001fed38 = v5409;

    // 0x141d6f480: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t461;
    *(uint8_t*)0x7fff001fed46 = t462;
    *(uint8_t*)0x7fff001fed45 = t463;
    *(uint8_t*)0x7fff001fed44 = t464;
    *(uint8_t*)0x7fff001fed43 = t465;
    *(uint8_t*)0x7fff001fed42 = t466;
    *(uint8_t*)0x7fff001fed41 = t467;
    *(uint64_t*)0x7fff001fed40 = v5491;

    // 0x141d6f4a2: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5534;

    // 0x141d6f4be: and ecx, edx
    *(bytes<0>*)<sym> = t468;

    // 0x141d6f4c3: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t469;
    *(uint8_t*)0x7fff001fed6e = t470;
    *(uint8_t*)0x7fff001fed6d = t471;
    *(uint8_t*)0x7fff001fed6c = t472;
    *(uint8_t*)0x7fff001fed6b = t473;
    *(uint8_t*)0x7fff001fed6a = t474;
    *(uint8_t*)0x7fff001fed69 = t475;
    *(uint64_t*)0x7fff001fed68 = v5572;

    // 0x141d6f514: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t476;
    *(uint8_t*)0x7fff001fedce = t477;
    *(uint8_t*)0x7fff001fedcd = t478;
    *(uint8_t*)0x7fff001fedcc = t479;
    *(uint8_t*)0x7fff001fedcb = t480;
    *(uint8_t*)0x7fff001fedca = t481;
    *(uint8_t*)0x7fff001fedc9 = t482;
    *(uint64_t*)0x7fff001fedc8 = v5680;

    // 0x141d6f567: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5782;

    // 0x141d6f5e9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5947;

    // 0x141d6f601: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1382bd8ae9e25a3f;

    // 0x141d6f647: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9f520e61de118182;

    // 0x141d6f689: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x56e1aae27623e8c;

    // 0x141d6f708: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6210;

    // 0x141d6f70f: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t483;
    *(uint8_t*)0x7fff001fedce = t484;
    *(uint8_t*)0x7fff001fedcd = t485;
    *(uint8_t*)0x7fff001fedcc = t486;
    *(uint8_t*)0x7fff001fedcb = t487;
    *(uint8_t*)0x7fff001fedca = t488;
    *(uint8_t*)0x7fff001fedc9 = t489;
    *(uint64_t*)0x7fff001fedc8 = v6339;

    // 0x141d6f739: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v6390;

    // 0x141d6f74f: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6407;

    // 0x141d6f762: mov ebx, r10d
    *(bytes<0>*)<sym> = t490;

    // 0x141d6f765: or ebx, ecx
    *(bytes<0>*)<sym> = t491;

    // 0x141d6f767: add ecx, r10d
    *(bytes<0>*)<sym> = t492;

    // 0x141d6f76a: sub ecx, ebx
    *(bytes<0>*)<sym> = t493;

    // 0x141d6f777: mov esi, r11d
    *(bytes<0>*)<sym> = t494;

    // 0x141d6f77a: and esi, 0x1fffffff
    *(bytes<0>*)<sym> = t495;

    // 0x141d6f787: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6484;

    // 0x141d6f7b0: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t496;
    *(uint8_t*)0x7fff001fedd6 = t497;
    *(uint8_t*)0x7fff001fedd5 = t498;
    *(uint8_t*)0x7fff001fedd4 = t499;
    *(uint8_t*)0x7fff001fedd3 = t500;
    *(uint8_t*)0x7fff001fedd2 = t501;
    *(uint8_t*)0x7fff001fedd1 = t502;
    *(uint64_t*)0x7fff001fedd0 = v6542;

    // 0x141d6f7e2: and r8d, r9d
    *(bytes<0>*)<sym> = t503;

    // 0x141d6f7e5: lea edi, [r11 - 1]
    *(bytes<0>*)<sym> = t504;

    // 0x141d6f7e9: and edi, r9d
    *(bytes<0>*)<sym> = t505;

    // 0x141d6f7f5: cmp dword ptr [rbp - 0x2c], edi
    *(bytes<0>*)<sym> = t506;

    // 0x141d6f7fc: lea edi, [r10 + r9]
    *(bytes<0>*)<sym> = t507;

    // 0x141d6f800: add edi, 0x7fffff
    *(bytes<0>*)<sym> = t508;

    // 0x141d6f806: and edi, r11d
    *(bytes<0>*)<sym> = t509;

    // 0x141d6f809: cmp r8d, edi
    *(bytes<0>*)<sym> = t510;

    // 0x141d6f810: add ebx, r9d
    *(bytes<0>*)<sym> = t511;

    // 0x141d6f813: test ebx, 0x1fffffff
    *(bytes<0>*)<sym> = t512;

    // 0x141d6f822: cmp edi, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t513;

    // 0x141d6f851: movzx edi, r9b
    *(bytes<0>*)<sym> = t514;
    *(bytes<0>*)<sym> = t515;

    // 0x141d6f87d: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = t516;
    *(uint8_t*)0x7fff001fed86 = t517;
    *(uint8_t*)0x7fff001fed85 = t518;
    *(uint8_t*)0x7fff001fed84 = t519;
    *(uint8_t*)0x7fff001fed83 = t520;
    *(uint8_t*)0x7fff001fed82 = t521;
    *(uint8_t*)0x7fff001fed81 = t522;
    *(uint64_t*)0x7fff001fed80 = v6860;

    // 0x141d6f8d2: mov dword ptr [rbp - 0x2c], ecx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x141d6f909: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7016;

    // 0x141d6f91a: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d6f921: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d6f949: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6932;

    // 0x141d6f95f: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d6f966: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d6f977: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d6f9a9: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x30;
    *(uint8_t*)0x7fff001fed9e = 0x44;
    *(uint8_t*)0x7fff001fed9d = 0x7d;
    *(uint8_t*)0x7fff001fed9c = 0xfa;
    *(uint8_t*)0x7fff001fed9b = 0xe;
    *(uint8_t*)0x7fff001fed9a = 0xe0;
    *(uint8_t*)0x7fff001fed99 = 0xc0;
    *(uint64_t*)0x7fff001fed98 = v7286;

    // 0x141d6fa28: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t523;
    *(uint8_t*)0x7fff001fedc6 = t524;
    *(uint8_t*)0x7fff001fedc5 = t525;
    *(uint8_t*)0x7fff001fedc4 = t526;
    *(uint8_t*)0x7fff001fedc3 = t527;
    *(uint8_t*)0x7fff001fedc2 = t528;
    *(uint8_t*)0x7fff001fedc1 = t529;
    *(uint64_t*)0x7fff001fedc0 = v7465;

    // 0x141d6fa89: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7564;

    // 0x141d6fa96: movzx edx, sil
    *(bytes<0>*)<sym> = t530;
    *(bytes<0>*)<sym> = t531;

    // 0x141d6fa9d: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t532;
    *(uint8_t*)0x7fff001feda6 = t533;
    *(uint8_t*)0x7fff001feda5 = t534;
    *(uint8_t*)0x7fff001feda4 = t535;
    *(uint8_t*)0x7fff001feda3 = t536;
    *(uint8_t*)0x7fff001feda2 = t537;
    *(uint8_t*)0x7fff001feda1 = t538;
    *(uint64_t*)0x7fff001feda0 = v7595;

    // 0x141d6fab8: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t539;
    *(uint8_t*)0x7fff001fed7e = t540;
    *(uint8_t*)0x7fff001fed7d = t541;
    *(uint8_t*)0x7fff001fed7c = t542;
    *(uint8_t*)0x7fff001fed7b = t543;
    *(uint8_t*)0x7fff001fed7a = t544;
    *(uint8_t*)0x7fff001fed79 = t545;
    *(uint64_t*)0x7fff001fed78 = v7627;

    // 0x141d6fbaa: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t546;
    *(uint8_t*)0x7fff001fedde = t547;
    *(uint8_t*)0x7fff001feddd = t548;
    *(uint8_t*)0x7fff001feddc = t549;
    *(uint8_t*)0x7fff001feddb = t550;
    *(uint8_t*)0x7fff001fedda = t551;
    *(uint8_t*)0x7fff001fedd9 = t552;
    *(uint64_t*)0x7fff001fedd8 = v7913;

    // 0x141d6fbf5: cmp edi, r9d
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x141d6fc0a: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x3ffff;

    // 0x141d6fc16: cmp edx, eax
    *(bytes<0>*)<sym> = 0xfffc0001;

    // 0x141d6fc1e: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x3ffff;

    // 0x141d6fc50: or eax, r8d
    *(bytes<0>*)<sym> = t553;

    // 0x141d6fc53: lea ebx, [r10 + r12]
    *(bytes<0>*)<sym> = t554;

    // 0x141d6fc59: sub ebx, eax
    *(bytes<0>*)<sym> = t555;

    // 0x141d6fc69: and edx, edi
    *(bytes<0>*)<sym> = t556;

    // 0x141d6fc6b: and ebx, edi
    *(bytes<0>*)<sym> = t557;

    // 0x141d6fc87: lea edi, [rcx + r11]
    *(bytes<0>*)<sym> = t558;

    // 0x141d6fc8b: or ecx, r11d
    *(bytes<0>*)<sym> = t558;

    // 0x141d6fc91: cmp eax, edx
    *(bytes<0>*)<sym> = t559;

    // 0x141d6fc99: cmp ebx, edx
    *(bytes<0>*)<sym> = t560;

    // 0x141d6fc9e: add edi, r12d
    *(bytes<0>*)<sym> = t561;

    // 0x141d6fca3: sub edi, ecx
    *(bytes<0>*)<sym> = t562;

    // 0x141d6fca5: sub edi, eax
    *(bytes<0>*)<sym> = t563;

    // 0x141d6fcb1: and edx, r9d
    *(bytes<0>*)<sym> = t564;

    // 0x141d6fcb4: and r15d, r9d
    *(bytes<0>*)<sym> = t565;

    // 0x141d6fcc5: cmp r14d, edx
    *(bytes<0>*)<sym> = t566;

    // 0x141d6fccc: add r11d, r12d
    *(bytes<0>*)<sym> = t567;

    // 0x141d6fccf: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = t568;

    // 0x141d6fce0: cmp r15d, edx
    *(bytes<0>*)<sym> = t569;

    // 0x141d6fcfe: mov qword ptr [r11 + r14], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8450;

    // 0x141d6fd02: add ecx, eax
    *(bytes<0>*)<sym> = t570;

    // 0x141d6fd04: neg ecx
    *(bytes<0>*)<sym> = t571;

    // 0x141d6fd06: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t572;

    // 0x141d6fd1f: movzx eax, r10b
    *(bytes<0>*)<sym> = t573;
    *(bytes<0>*)<sym> = t574;

    // 0x141d6fdba: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8705;

    // 0x141d6fdd7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t575;
    *(uint8_t*)0x7fff001fedb6 = t576;
    *(uint8_t*)0x7fff001fedb5 = t577;
    *(uint8_t*)0x7fff001fedb4 = t578;
    *(uint8_t*)0x7fff001fedb3 = t579;
    *(uint8_t*)0x7fff001fedb2 = t580;
    *(uint8_t*)0x7fff001fedb1 = t581;
    *(uint64_t*)0x7fff001fedb0 = v8740;

    // 0x141d6fe15: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t582;
    *(uint8_t*)0x7fff001fee0e = t583;
    *(uint8_t*)0x7fff001fee0d = t584;
    *(uint8_t*)0x7fff001fee0c = t585;
    *(uint8_t*)0x7fff001fee0b = t586;
    *(uint8_t*)0x7fff001fee0a = t587;
    *(uint8_t*)0x7fff001fee09 = t588;
    *(uint64_t*)0x7fff001fee08 = v8829;

    // 0x141d6fe61: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t589;
    *(uint8_t*)0x7fff001fee26 = t590;
    *(uint8_t*)0x7fff001fee25 = t591;
    *(uint8_t*)0x7fff001fee24 = t592;
    *(uint8_t*)0x7fff001fee23 = t593;
    *(uint8_t*)0x7fff001fee22 = t594;
    *(uint8_t*)0x7fff001fee21 = t595;
    *(uint64_t*)0x7fff001fee20 = v8907;

    // 0x141d6fe73: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t596;
    *(uint8_t*)0x7fff001fedfe = t597;
    *(uint8_t*)0x7fff001fedfd = t598;
    *(uint8_t*)0x7fff001fedfc = t599;
    *(uint8_t*)0x7fff001fedfb = t600;
    *(uint8_t*)0x7fff001fedfa = t601;
    *(uint8_t*)0x7fff001fedf9 = t602;
    *(uint64_t*)0x7fff001fedf8 = v8924;

    // 0x141d6fec9: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d6fecf: cmp esi, dword ptr [rbp - 0x2c]
    *(bytes<0>*)<sym> = 0xa14b2e6;

    // 0x141d6ff04: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d6ff12: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d6ff1e: cmp edx, r12d
    *(bytes<0>*)<sym> = 0xc697acc;

    // 0x141d6ff2c: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t603;
    *(uint8_t*)0x7fff001fee46 = t604;
    *(uint8_t*)0x7fff001fee45 = t605;
    *(uint8_t*)0x7fff001fee44 = t606;
    *(uint8_t*)0x7fff001fee43 = t607;
    *(uint8_t*)0x7fff001fee42 = t608;
    *(uint8_t*)0x7fff001fee41 = t609;
    *(uint64_t*)0x7fff001fee40 = v9218;

    // 0x141d6ff37: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t610;
    *(uint8_t*)0x7fff001fee4e = t611;
    *(uint8_t*)0x7fff001fee4d = t612;
    *(uint8_t*)0x7fff001fee4c = t613;
    *(uint8_t*)0x7fff001fee4b = t614;
    *(uint8_t*)0x7fff001fee4a = t615;
    *(uint8_t*)0x7fff001fee49 = t616;
    *(uint64_t*)0x7fff001fee48 = v9231;

    // 0x141d6ff40: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t617;
    *(uint8_t*)0x7fff001fee76 = t618;
    *(uint8_t*)0x7fff001fee75 = t619;
    *(uint8_t*)0x7fff001fee74 = t620;
    *(uint8_t*)0x7fff001fee73 = t621;
    *(uint8_t*)0x7fff001fee72 = t622;
    *(uint8_t*)0x7fff001fee71 = t623;
    *(uint64_t*)0x7fff001fee70 = v9244;

    // 0x141d6ff4c: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t624;
    *(uint8_t*)0x7fff001fee96 = t625;
    *(uint8_t*)0x7fff001fee95 = t626;
    *(uint8_t*)0x7fff001fee94 = t627;
    *(uint8_t*)0x7fff001fee93 = t628;
    *(uint8_t*)0x7fff001fee92 = t629;
    *(uint8_t*)0x7fff001fee91 = t630;
    *(uint64_t*)0x7fff001fee90 = v9257;

    // 0x141d6ff55: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t631;
    *(uint8_t*)0x7fff001feece = t632;
    *(uint8_t*)0x7fff001feecd = t633;
    *(uint8_t*)0x7fff001feecc = t634;
    *(uint8_t*)0x7fff001feecb = t635;
    *(uint8_t*)0x7fff001feeca = t636;
    *(uint8_t*)0x7fff001feec9 = t637;
    *(uint64_t*)0x7fff001feec8 = v9270;

    // 0x141d6ff5d: mov qword ptr [r12 + 0xe8], rbx
    *(uint8_t*)0x7fff001fef2f = t638;
    *(uint8_t*)0x7fff001fef2e = t639;
    *(uint8_t*)0x7fff001fef2d = t640;
    *(uint8_t*)0x7fff001fef2c = t641;
    *(uint8_t*)0x7fff001fef2b = t642;
    *(uint8_t*)0x7fff001fef2a = t643;
    *(uint8_t*)0x7fff001fef29 = t644;
    *(uint64_t*)0x7fff001fef28 = v8618;

    // 0x141d6ff69: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9294;

    // 0x141d6ff75: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t645;
    *(uint8_t*)0x7fff001fef96 = t646;
    *(uint8_t*)0x7fff001fef95 = t647;
    *(uint8_t*)0x7fff001fef94 = t648;
    *(uint8_t*)0x7fff001fef93 = t649;
    *(uint8_t*)0x7fff001fef92 = t650;
    *(uint8_t*)0x7fff001fef91 = t651;
    *(uint64_t*)0x7fff001fef90 = v9307;

    // 0x141d6ff81: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t652;
    *(uint8_t*)0x7fff001fef9e = t653;
    *(uint8_t*)0x7fff001fef9d = t654;
    *(uint8_t*)0x7fff001fef9c = t655;
    *(uint8_t*)0x7fff001fef9b = t656;
    *(uint8_t*)0x7fff001fef9a = t657;
    *(uint8_t*)0x7fff001fef99 = t658;
    *(uint64_t*)0x7fff001fef98 = v9320;

    // 0x141d6ffed: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t659;
    *(uint8_t*)0x7fff001fefb6 = t660;
    *(uint8_t*)0x7fff001fefb5 = t661;
    *(uint8_t*)0x7fff001fefb4 = t662;
    *(uint8_t*)0x7fff001fefb3 = t663;
    *(uint8_t*)0x7fff001fefb2 = t664;
    *(uint8_t*)0x7fff001fefb1 = t665;
    *(uint64_t*)0x7fff001fefb0 = v9488;

    // 0x141d7000d: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9517;

    // 0x14041114f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x11;
    *(uint64_t*)0x7fff001fee38 = 0x140411154;

    // 0x14041115c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x11;
    *(uint64_t*)0x7fff001feff8 = 0x140411160;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t666;
    *(uint8_t*)0x7fff001feff6 = t667;
    *(uint8_t*)0x7fff001feff5 = t668;
    *(uint8_t*)0x7fff001feff4 = t669;
    *(uint8_t*)0x7fff001feff3 = t670;
    *(uint8_t*)0x7fff001feff2 = t671;
    *(uint8_t*)0x7fff001feff1 = t672;
    *(uint64_t*)0x7fff001feff0 = v9786;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t673;
    *(uint8_t*)0x7fff001fefee = t674;
    *(uint8_t*)0x7fff001fefed = t675;
    *(uint8_t*)0x7fff001fefec = t676;
    *(uint8_t*)0x7fff001fefeb = t677;
    *(uint8_t*)0x7fff001fefea = t678;
    *(uint8_t*)0x7fff001fefe9 = t679;
    *(uint64_t*)0x7fff001fefe8 = v9794;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t680;
    *(uint8_t*)0x7fff001fefe6 = t681;
    *(uint8_t*)0x7fff001fefe5 = t682;
    *(uint8_t*)0x7fff001fefe4 = t683;
    *(uint8_t*)0x7fff001fefe3 = t684;
    *(uint8_t*)0x7fff001fefe2 = t685;
    *(uint8_t*)0x7fff001fefe1 = t686;
    *(uint64_t*)0x7fff001fefe0 = v9826;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t687;
    *(uint8_t*)0x7fff001fefde = t688;
    *(uint8_t*)0x7fff001fefdd = t689;
    *(uint8_t*)0x7fff001fefdc = t690;
    *(uint8_t*)0x7fff001fefdb = t691;
    *(uint8_t*)0x7fff001fefda = t692;
    *(uint8_t*)0x7fff001fefd9 = t693;
    *(uint64_t*)0x7fff001fefd8 = v9824;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x61f5b968455a3902: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x61f5b968455a3904: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x61f5b968455a3906: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x61f5b968455a3908: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x61f5b968455a390a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x61f5b968455a390c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x61f5b968455a390e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x61f5b968455a3910: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x61f5b968455a3912: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x61f5b968455a3914: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x61f5b968455a3916: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x61f5b968455a3918: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x61f5b968455a391a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x61f5b968455a391c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x61f5b968455a391e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x61f5b968455a3920: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x61f5b968455a3922: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x61f5b968455a3924: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x61f5b968455a3926: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x61f5b968455a3928: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x61f5b968455a392a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x61f5b968455a392c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x61f5b968455a392e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x61f5b968455a3930: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x61f5b968455a3932: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x61f5b968455a3934: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x61f5b968455a3936: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x61f5b968455a3938: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x61f5b968455a393a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x61f5b968455a393c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x61f5b968455a393e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x61f5b968455a3940: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x61f5b968455a3942: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x61f5b968455a3944: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x61f5b968455a3946: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x61f5b968455a3948: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x61f5b968455a394a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x61f5b968455a394c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x61f5b968455a394e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x61f5b968455a3950: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x61f5b968455a3952: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x61f5b968455a3954: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x61f5b968455a3956: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;
```
