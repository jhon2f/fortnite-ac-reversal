# Devirtualized pseudocode — chain driver_1403b6403

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b6403` |
| seed | `0x741b1bf1e5448326` |
| insns_emulated | `3808` |
| expected_insns | `1279` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x669f85d2da67fb25` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1205 |
| raw mem_writes | 6315 |
| stmts after lifting | 2724 |
| constant-only writes before fold | 1318 |
| constant-only writes after fold  | 1318 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 694 |
| CSE duplicate RHS avoided | 76 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.71 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xec16a759fb2b385c
   rdx = 0x669f85d2da67e815
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x669f85d2da67fb27
```

## CSE common sub-expressions

```
    t1 = (v2796 * v2792)
    t2 = (v2884 * v2792)
    t3 = (v2886 + v2901)
    t4 = (v2905 - v2824)
    t5 = (v2915 + v2907)
    t6 = (v2824 + v2807)
    t7 = (v2929 + v2925)
    t8 = (v2969 * v2956)
    t9 = zext<?>(v3262)
   t10 = (v2903 - v3267)
   t11 = (v3282 + v3274)
   t12 = (v3267 + v2807)
   t13 = (v3296 + v3292)
   t14 = zext<?>(v3312)
   t15 = zext<?>(v3319)
   t16 = extract<63:0>(v3262)
   t17 = zext<?>(v3336)
   t18 = zext<?>(v3339)
   t19 = zext<?>(v3347)
   t20 = zext<?>(v3363)
   t21 = extract<63:0>(v3312)
   t22 = (v3373 >> 0x1b)
   t23 = (v3382 >> 0x1b)
   t24 = zext<?>(v3402)
   t25 = zext<?>(v3405)
   t26 = (v3350 >> 0x1b)
   t27 = zext<?>(v3420)
   t28 = zext<?>(v3423)
   t29 = concat(0x0, (((~(v3447) & ~(v3451)) == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v3455)
   t31 = zext<?>(v3458)
   t32 = (v3459 << 0x1b)
   t33 = (v3364 | v3469)
   t34 = (v3334 >> 0x36)
   t35 = zext<?>(v3490)
   t36 = zext<?>(v3493)
   t37 = zext<?>(v3501)
   t38 = zext<?>(v3509)
   t39 = (v3517 >> 0x36)
   t40 = (v3528 >> 0x36)
   t41 = zext<?>(v3537)
   t42 = concat(0x0, (((~(v3555) & ~(v3559)) == 1) ? 0x1 : 0x0))
   t43 = concat(0x0, ((v3575 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v3579)
   t45 = zext<?>(v3587)
   t46 = zext<?>(v3595)
   t47 = (v3596 << 0x36)
   t48 = (v3476 & v3611)
   t49 = (v3613 | v3604)
   t50 = zext<?>(v3640)
   t51 = zext<?>(v3645)
   t52 = concat(0x0, (((~(v3662) & ~(v3666)) == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v3670)
   t54 = zext<?>(v3679)
   t55 = (v3680 << 0x1b)
   t56 = (v3646 | v3690)
   t57 = zext<?>(v3704)
   t58 = zext<?>(v3713)
   t59 = concat(0x0, (((~(v3730) & ~(v3734)) == 1) ? 0x1 : 0x0))
   t60 = concat(0x0, ((v3750 == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v3754)
   t62 = zext<?>(v3762)
   t63 = zext<?>(v3770)
   t64 = (v3771 << 0x36)
   t65 = (v3697 & v3611)
   t66 = (v3786 | v3779)
   t67 = zext<?>(v3811)
   t68 = zext<?>(v3814)
   t69 = zext<?>(v3817)
   t70 = (v4014 - v4016)
   t71 = (v4018 - v3951)
   t72 = (v4026 - v3985)
   t73 = (v4042 + v4034)
   t74 = (v3951 + v4016)
   t75 = (v4052 + v3985)
   t76 = (v4060 + v4068)
   t77 = (v4806 ^ v4804)
   t78 = (v4810 * v4804)
   t79 = (v4821 >> 0x3c)
   t80 = (v4830 >> 0x20)
   t81 = (v4832 >> (zext<64>(extract<7:0>(v4823)) & 0x3f))
   t82 = (v4839 ^ v4817)
   t83 = (v4866 * v4804)
   t84 = (v4879 ^ v4877)
   t85 = (v4883 * v4877)
   t86 = (v4894 >> 0x3c)
   t87 = (v4903 >> 0x20)
   t88 = (v4905 >> (zext<64>(extract<7:0>(v4896)) & 0x3f))
   t89 = (v4912 ^ v4890)
   t90 = (v4919 * v4877)
   t91 = (v4926 ^ v4873)
   t92 = concat(0x0, ((v4992 == 1) ? 0x1 : 0x0))
   t93 = (v5011 ^ v5009)
   t94 = (v5015 * v5009)
   t95 = (v5026 >> 0x3c)
   t96 = (v5035 >> 0x20)
   t97 = (v5037 >> (zext<64>(extract<7:0>(v5028)) & 0x3f))
   t98 = (v5044 ^ v5022)
   t99 = (v5051 * v5009)
  t100 = (v5058 ^ v4873)
  t101 = concat(extract<63:8>(v4881), ((v5077 == 1) ? 0x1 : 0x0))
  t102 = (v5087 ^ v5085)
  t103 = (v5102 * v5085)
  t104 = (v5113 >> 0x3c)
  t105 = (v5122 >> 0x20)
  t106 = (v5124 >> (zext<64>(extract<7:0>(v5115)) & 0x3f))
  t107 = (v5131 ^ v5109)
  t108 = (v5138 * v5085)
  t109 = zext<?>(v5149)
  t110 = concat(extract<63:8>(v5150), (((v4992 == 1) ? 0x1 : 0x0) & ((v5077 == 1) ? 0x1 : 0x0)))
  t111 = concat(extract<63:8>(v5150), ((((v4992 == 1) ? 0x1 : 0x0) & ((v5077 == 1) ? 0x1 : 0x0)) & 0x1))
  t112 = (v5145 ^ v4873)
  t113 = concat(0x0, ((v5188 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v5192)
  t115 = (v5204 ^ v5202)
  t116 = (v5206 * v5202)
  t117 = (v5217 >> 0x3c)
  t118 = (v5226 >> 0x20)
  t119 = (v5228 >> (zext<64>(extract<7:0>(v5219)) & 0x3f))
  t120 = (v5235 ^ v5213)
  t121 = (v5242 * v5202)
  t122 = (v5249 ^ v4873)
  t123 = (v5279 - v5271)
  t124 = (v5289 + v5281)
  t125 = zext<?>(v5300)
  t126 = zext<?>(v5303)
  t127 = (v5291 * v5311)
  t128 = (v5364 + v5271)
  t129 = (v5451 - v5368)
  t130 = concat(extract<63:8>(v5150), 0x0)
  t131 = (v5702 - v5368)
  t132 = (v5709 - v5474)
  t133 = (v5729 ^ v5725)
  t134 = (v5731 * v5725)
  t135 = (v5742 >> 0x3c)
  t136 = (v5751 >> 0x20)
  t137 = (v5753 >> (zext<64>(extract<7:0>(v5744)) & 0x3f))
  t138 = (v5767 + v5717)
  t139 = (v5760 ^ v5738)
  t140 = (v5777 * v5725)
  t141 = (v5790 ^ v5788)
  t142 = (v5792 * v5788)
  t143 = (v5803 >> 0x3c)
  t144 = (v5812 >> 0x20)
  t145 = (v5814 >> (zext<64>(extract<7:0>(v5805)) & 0x3f))
  t146 = (v5821 ^ v5799)
  t147 = (v5828 * v5788)
  t148 = (v5888 + v5368)
  t149 = (v5898 - v5890)
  t150 = (v5835 ^ v5784)
  t151 = concat(0x0, ((v5940 == 1) ? 0x1 : 0x0))
  t152 = (v5950 ^ v5948)
  t153 = (v5952 * v5948)
  t154 = (v5963 >> 0x3c)
  t155 = (v5972 >> 0x20)
  t156 = (v5974 >> (zext<64>(extract<7:0>(v5965)) & 0x3f))
  t157 = (v5981 ^ v5959)
  t158 = (v5988 * v5948)
  t159 = (v5995 ^ v5784)
  t160 = concat(0x0, ((v6014 == 1) ? 0x1 : 0x0))
  t161 = (v6024 ^ v6022)
  t162 = (v6026 * v6022)
  t163 = (v6037 >> 0x3c)
  t164 = (v6046 >> 0x20)
  t165 = (v6048 >> (zext<64>(extract<7:0>(v6039)) & 0x3f))
  t166 = (v6055 ^ v6033)
  t167 = (v6062 * v6022)
  t168 = (v6069 ^ v5784)
  t169 = concat(0xaf40a1e3878487, ((v6088 == 1) ? 0x1 : 0x0))
  t170 = (v6098 ^ v6096)
  t171 = (v6100 * v6096)
  t172 = (v6111 >> 0x3c)
  t173 = (v6120 >> 0x20)
  t174 = (v6122 >> (zext<64>(extract<7:0>(v6113)) & 0x3f))
  t175 = (v6129 ^ v6107)
  t176 = (v6136 * v6096)
  t177 = (v6143 ^ v5784)
  t178 = (v6165 - v5368)
  t179 = (v6167 - v5474)
  t180 = (v6199 + v6191)
  t181 = (v5890 + v2986)
  t182 = (v6225 + v6217)
  t183 = zext<?>(v6235)
  t184 = concat(extract<63:8>(v6236), (((v6014 == 1) ? 0x1 : 0x0) & ((v5940 == 1) ? 0x1 : 0x0)))
  t185 = concat(extract<63:8>(v6236), ((((v6014 == 1) ? 0x1 : 0x0) & ((v5940 == 1) ? 0x1 : 0x0)) & ((v6088 == 1) ? 0x1 : 0x0)))
  t186 = zext<?>(v6253)
  t187 = (v6422 >> 0x28)
  t188 = (v6431 - v6424)
  t189 = (v7102 - v7120)
  t190 = (v6445 - v7138)
  t191 = (v7158 * v7148)
  t192 = (v7164 - v7120)
  t193 = (v7166 - v7160)
  t194 = (v7174 - v7146)
  t195 = (v7146 + v7120)
  t196 = (v7148 - v7160)
  t197 = (v7190 + v7160)
  t198 = (v7198 - v7216)
  t199 = (v7206 + v7216)
  t200 = (v7307 + v7309)
  t201 = (v7319 - v7309)
  t202 = (v7311 + v7333)
  t203 = (v7321 - v7333)
  t204 = (v7356 + v7348)
  t205 = (v7411 | v7156)
  t206 = (v7431 * v7358)
  t207 = (v7442 - v7444)
  t208 = (v7438 + v7340)
  t209 = (v7340 - v7444)
  t210 = (v7505 - v7493)
  t211 = (v7493 + v7501)
  t212 = (v7507 - v7501)
  t213 = (v7531 | v7156)
  t214 = (v7523 * v7538)
  t215 = (v7556 + v7515)
  t216 = zext<?>(v7581)
  t217 = zext<?>(v7586)
  t218 = zext<?>(v7594)
  t219 = zext<?>(v7599)
  t220 = zext<?>(v7608)
  t221 = zext<?>(v7613)
  t222 = zext<?>(v7621)
  t223 = zext<?>(v7629)
  t224 = (v7639 >> 0x1b)
  t225 = (v7648 >> 0x1b)
  t226 = zext<?>(v7657)
  t227 = zext<?>(v7660)
  t228 = zext<?>(v7668)
  t229 = zext<?>(v7671)
  t230 = concat(0x0, (((~(v7688) & ~(v7692)) == 1) ? 0x1 : 0x0))
  t231 = concat(0x0, (((~(v7705) & ~(v7709)) == 1) ? 0x1 : 0x0))
  t232 = zext<?>(v7713)
  t233 = zext<?>(v7724)
  t234 = zext<?>(v7732)
  t235 = zext<?>(v7741)
  t236 = zext<?>(v7750)
  t237 = (v7742 << 0x1b)
  t238 = (v7630 | v7758)
  t239 = (v7584 >> 0x36)
  t240 = (v7579 >> 0x36)
  t241 = zext<?>(v7786)
  t242 = zext<?>(v7789)
  t243 = concat(0x0, (((~(v7806) & ~(v7810)) == 1) ? 0x1 : 0x0))
  t244 = zext<?>(v7831)
  t245 = concat(0x0, ((v7852 == 1) ? 0x1 : 0x0))
  t246 = zext<?>(v7856)
  t247 = zext<?>(v7864)
  t248 = concat(0x0, (((~(v7881) & ~(v7885)) == 1) ? 0x1 : 0x0))
  t249 = zext<?>(v7889)
  t250 = zext<?>(v7898)
  t251 = concat(0x0, ((v7919 == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v7923)
  t253 = zext<?>(v7931)
  t254 = zext<?>(v7939)
  t255 = zext<?>(v7948)
  t256 = zext<?>(v7957)
  t257 = zext<?>(v7966)
  t258 = (v7765 & v7975)
  t259 = (v7967 << 0x36)
  t260 = (v7977 | v7984)
  t261 = (v8060 - v7991)
  t262 = (v8411 - v7991)
  t263 = (v8426 + v8448)
  t264 = (v8438 - v8448)
  t265 = (v8460 * v8468)
  t266 = (v8470 + v8452)
  t267 = (v8542 * v8468)
  t268 = (v8550 + v8521)
  t269 = (v8573 | v8446)
  t270 = (v8575 * v8582)
  t271 = (v8588 * v8590)
  t272 = (v8592 + v2807)
  t273 = (v8584 * v8614)
  t274 = (v8582 * v8590)
  t275 = (v8606 + v8616)
  t276 = (v8620 + v8616)
  t277 = (v8596 + v8644)
  t278 = (v8640 - v8644)
  t279 = concat(extract<63:8>(v8648), ((v6014 == 1) ? 0x1 : 0x0))
  t280 = concat(extract<63:8>(v8648), (((v6014 == 1) ? 0x1 : 0x0) & ((v6088 == 1) ? 0x1 : 0x0)))
  t281 = concat(extract<63:8>(v8648), ((((v6014 == 1) ? 0x1 : 0x0) & ((v6088 == 1) ? 0x1 : 0x0)) & ((v5940 == 1) ? 0x1 : 0x0)))
  t282 = zext<?>(v8719)
  t283 = zext<?>(v8729)
  t284 = concat(extract<63:8>(v8730), (((v5188 == 1) ? 0x1 : 0x0) & ((v5077 == 1) ? 0x1 : 0x0)))
  t285 = concat(extract<63:8>(v8730), ((((v5188 == 1) ? 0x1 : 0x0) & ((v5077 == 1) ? 0x1 : 0x0)) & v3237))
  t286 = zext<?>(v8747)
  t287 = zext<?>(v8752)
  t288 = concat(extract<63:8>(v8748), 0x0)
  t289 = zext<?>(v8776)
  t290 = (v8829 | v8753)
  t291 = -(v8845)
  t292 = -((v8857 + zext<?>(v8849)))
  t293 = (v8859 * v8836)
  t294 = (v8847 * v8836)
  t295 = extract<127:64>((zext<?>(v8847) * zext<?>(v8836)))
  t296 = (v8872 + v8867)
  t297 = (v8871 + v8845)
  t298 = ((v8876 + v8857) + zext<?>(v8886))
  t299 = (v8922 - v8924)
  t300 = (v8948 - v8940)
  t301 = (v8926 - v8962)
  t302 = (v8978 - v8940)
  t303 = (v8940 + v8958)
  t304 = (v8980 - v8958)
  t305 = (v9002 + v5253)
  t306 = (v9010 * v9038)
  t307 = (v9054 * v9038)
  t308 = (v9038 * v8970)
  t309 = (v8990 - v9066)
  t310 = (v8988 + v9066)
  t311 = (v8970 - v9066)
  t312 = (v9082 + v9078)
  t313 = (v9106 - v9078)
  t314 = (v9141 - v9040)
  t315 = (v9156 + v9148)
  t316 = (v9166 + v9040)
  t317 = (v9219 + v6147)
  t318 = (v9257 + v9249)
  t319 = (v9044 - v9062)
  t320 = (v9328 + v9320)
  t321 = (v9320 - v9338)
  t322 = (v9350 + v9342)
  t323 = (v9364 + v9062)
  t324 = (v9372 + v9338)
  t325 = (v9396 + v9388)
  t326 = (v9398 + v6278)
  t327 = zext<?>(v9494)
  t328 = (v9555 * v9553)
  t329 = (v9561 >> 0x20)
  t330 = (v9570 >> 0x3c)
  t331 = (v9563 >> (zext<64>(extract<7:0>(v9572)) & 0x3f))
  t332 = (v9579 ^ v9557)
  t333 = (v9586 * v9553)
  t334 = (v9593 ^ v9551)
  t335 = concat(extract<63:8>(v9490), 0x0)
  t336 = (v9608 * v9597)
  t337 = (v9614 ^ v9551)
  t338 = (v9616 ^ v9610)
  t339 = (v9630 * v9597)
  t340 = (v9636 - v9632)
  t341 = extract<63:56>(v2048)
  t342 = extract<55:48>(v2048)
  t343 = extract<47:40>(v2048)
  t344 = extract<39:32>(v2048)
  t345 = extract<31:24>(v2048)
  t346 = extract<23:16>(v2048)
  t347 = extract<15:8>(v2048)
  t348 = extract<63:56>(v2050)
  t349 = extract<55:48>(v2050)
  t350 = extract<47:40>(v2050)
  t351 = extract<39:32>(v2050)
  t352 = extract<31:24>(v2050)
  t353 = extract<23:16>(v2050)
  t354 = extract<15:8>(v2050)
  t355 = extract<63:56>(v2054)
  t356 = extract<55:48>(v2054)
  t357 = extract<47:40>(v2054)
  t358 = extract<39:32>(v2054)
  t359 = extract<31:24>(v2054)
  t360 = extract<23:16>(v2054)
  t361 = extract<15:8>(v2054)
  t362 = extract<63:56>(v2058)
  t363 = extract<55:48>(v2058)
  t364 = extract<47:40>(v2058)
  t365 = extract<39:32>(v2058)
  t366 = extract<31:24>(v2058)
  t367 = extract<23:16>(v2058)
  t368 = extract<15:8>(v2058)
  t369 = extract<63:56>(v2056)
  t370 = extract<55:48>(v2056)
  t371 = extract<47:40>(v2056)
  t372 = extract<39:32>(v2056)
  t373 = extract<31:24>(v2056)
  t374 = extract<23:16>(v2056)
  t375 = extract<15:8>(v2056)
  t376 = extract<63:56>(v2051)
  t377 = extract<55:48>(v2051)
  t378 = extract<47:40>(v2051)
  t379 = extract<39:32>(v2051)
  t380 = extract<31:24>(v2051)
  t381 = extract<23:16>(v2051)
  t382 = extract<15:8>(v2051)
  t383 = extract<63:56>(v2053)
  t384 = extract<55:48>(v2053)
  t385 = extract<47:40>(v2053)
  t386 = extract<39:32>(v2053)
  t387 = extract<31:24>(v2053)
  t388 = extract<23:16>(v2053)
  t389 = extract<15:8>(v2053)
  t390 = extract<63:56>(v2055)
  t391 = extract<55:48>(v2055)
  t392 = extract<47:40>(v2055)
  t393 = extract<39:32>(v2055)
  t394 = extract<31:24>(v2055)
  t395 = extract<23:16>(v2055)
  t396 = extract<15:8>(v2055)
  t397 = extract<63:56>(v2057)
  t398 = extract<55:48>(v2057)
  t399 = extract<47:40>(v2057)
  t400 = extract<39:32>(v2057)
  t401 = extract<31:24>(v2057)
  t402 = extract<23:16>(v2057)
  t403 = extract<15:8>(v2057)
  t404 = extract<63:56>(v2403)
  t405 = extract<55:48>(v2403)
  t406 = extract<47:40>(v2403)
  t407 = extract<39:32>(v2403)
  t408 = extract<31:24>(v2403)
  t409 = extract<23:16>(v2403)
  t410 = extract<15:8>(v2403)
  t411 = extract<63:56>(v2059)
  t412 = extract<55:48>(v2059)
  t413 = extract<47:40>(v2059)
  t414 = extract<39:32>(v2059)
  t415 = extract<31:24>(v2059)
  t416 = extract<23:16>(v2059)
  t417 = extract<15:8>(v2059)
  t418 = extract<63:56>(v2049)
  t419 = extract<55:48>(v2049)
  t420 = extract<47:40>(v2049)
  t421 = extract<39:32>(v2049)
  t422 = extract<31:24>(v2049)
  t423 = extract<23:16>(v2049)
  t424 = extract<15:8>(v2049)
  t425 = extract<63:56>(v2792)
  t426 = extract<55:48>(v2792)
  t427 = extract<47:40>(v2792)
  t428 = extract<39:32>(v2792)
  t429 = extract<31:24>(v2792)
  t430 = extract<23:16>(v2792)
  t431 = extract<15:8>(v2792)
  t432 = extract<63:56>(v2886)
  t433 = extract<55:48>(v2886)
  t434 = extract<47:40>(v2886)
  t435 = extract<39:32>(v2886)
  t436 = extract<31:24>(v2886)
  t437 = extract<23:16>(v2886)
  t438 = extract<15:8>(v2886)
  t439 = extract<63:56>(v2807)
  t440 = extract<55:48>(v2807)
  t441 = extract<47:40>(v2807)
  t442 = extract<39:32>(v2807)
  t443 = extract<31:24>(v2807)
  t444 = extract<23:16>(v2807)
  t445 = extract<15:8>(v2807)
  t446 = extract<63:56>(v2956)
  t447 = extract<55:48>(v2956)
  t448 = extract<47:40>(v2956)
  t449 = extract<39:32>(v2956)
  t450 = extract<31:24>(v2956)
  t451 = extract<23:16>(v2956)
  t452 = extract<15:8>(v2956)
  t453 = extract<63:56>(v2971)
  t454 = extract<55:48>(v2971)
  t455 = extract<47:40>(v2971)
  t456 = extract<39:32>(v2971)
  t457 = extract<31:24>(v2971)
  t458 = extract<23:16>(v2971)
  t459 = extract<15:8>(v2971)
  t460 = extract<63:56>(v2999)
  t461 = extract<55:48>(v2999)
  t462 = extract<47:40>(v2999)
  t463 = extract<39:32>(v2999)
  t464 = extract<31:24>(v2999)
  t465 = extract<23:16>(v2999)
  t466 = extract<15:8>(v2999)
  t467 = extract<63:56>(v3025)
  t468 = extract<55:48>(v3025)
  t469 = extract<47:40>(v3025)
  t470 = extract<39:32>(v3025)
  t471 = extract<31:24>(v3025)
  t472 = extract<23:16>(v3025)
  t473 = extract<15:8>(v3025)
  t474 = extract<63:56>(v3053)
  t475 = extract<55:48>(v3053)
  t476 = extract<47:40>(v3053)
  t477 = extract<39:32>(v3053)
  t478 = extract<31:24>(v3053)
  t479 = extract<23:16>(v3053)
  t480 = extract<15:8>(v3053)
  t481 = extract<63:56>(v3079)
  t482 = extract<55:48>(v3079)
  t483 = extract<47:40>(v3079)
  t484 = extract<39:32>(v3079)
  t485 = extract<31:24>(v3079)
  t486 = extract<23:16>(v3079)
  t487 = extract<15:8>(v3079)
  t488 = extract<63:56>(v3092)
  t489 = extract<55:48>(v3092)
  t490 = extract<47:40>(v3092)
  t491 = extract<39:32>(v3092)
  t492 = extract<31:24>(v3092)
  t493 = extract<23:16>(v3092)
  t494 = extract<15:8>(v3092)
  t495 = extract<63:56>(v3105)
  t496 = extract<55:48>(v3105)
  t497 = extract<47:40>(v3105)
  t498 = extract<39:32>(v3105)
  t499 = extract<31:24>(v3105)
  t500 = extract<23:16>(v3105)
  t501 = extract<15:8>(v3105)
  t502 = concat(0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, 0x0, v3149, v3150, v3151, v3152, v3153, v3154, v3155, v3156)
  t503 = concat(extract<31:0>((v3262 >> 0x60)), extract<31:0>((v3262 >> 0x40)), extract<31:0>((v3262 >> 0x60)), extract<31:0>((v3262 >> 0x40)))
  t504 = (extract<31:0>(v3144) & 0x7ffffff)
  t505 = extract<31:24>(v3319)
  t506 = extract<23:16>(v3319)
  t507 = extract<15:8>(v3319)
  t508 = extract<31:0>(v3262)
  t509 = (v3336 & 0x7ffffff)
  t510 = extract<31:0>((v3334 + v3317))
  t511 = extract<63:56>(v3317)
  t512 = extract<55:48>(v3317)
  t513 = extract<47:40>(v3317)
  t514 = extract<39:32>(v3317)
  t515 = extract<31:24>(v3317)
  t516 = extract<23:16>(v3317)
  t517 = extract<15:8>(v3317)
  t518 = (v3347 & 0x7ffffff)
  t519 = extract<31:0>(v3384)
  t520 = (v3402 & 0x7ffffff)
  t521 = extract<31:0>(v3413)
  t522 = (v3420 & 0x7ffffff)
  t523 = extract<31:24>(v3423)
  t524 = extract<23:16>(v3423)
  t525 = extract<15:8>(v3423)
  t526 = (v3339 - v3363)
  t527 = extract<31:0>((v3453 + v3413))
  t528 = (extract<31:0>(v3384) + v3455)
  t529 = extract<31:0>((v3262 >> 0x40))
  t530 = (v3490 << 0xa)
  t531 = (v3493 | extract<31:0>(v3483))
  t532 = (v3458 & 0x7ffffff)
  t533 = (v3501 + extract<31:0>(v3530))
  t534 = (v3405 - v3509)
  t535 = (v3455 & 0x7ffffff)
  t536 = (extract<31:0>(v3577) & extract<31:0>(v3453))
  t537 = (v3579 | extract<31:0>(v3561))
  t538 = (v3587 + v3537)
  t539 = extract<63:56>(v3620)
  t540 = extract<55:48>(v3620)
  t541 = extract<47:40>(v3620)
  t542 = extract<39:32>(v3620)
  t543 = extract<31:24>(v3620)
  t544 = extract<23:16>(v3620)
  t545 = extract<15:8>(v3620)
  t546 = extract<31:0>((v3371 + v3526))
  t547 = (v3640 & 0x7ffffff)
  t548 = (v3319 - v3645)
  t549 = (extract<31:0>(v3375) + extract<31:0>(v3668))
  t550 = (extract<31:0>(v3413) + v3670)
  t551 = (extract<31:0>(v3519) + extract<31:0>(v3530))
  t552 = (v3679 & 0x7ffffff)
  t553 = (v3423 - v3713)
  t554 = (v3670 & 0x7ffffff)
  t555 = (extract<31:0>(v3752) & extract<31:0>(v3668))
  t556 = (v3754 | extract<31:0>(v3736))
  t557 = (v3762 + v3704)
  t558 = extract<63:56>(v3793)
  t559 = extract<55:48>(v3793)
  t560 = extract<47:40>(v3793)
  t561 = extract<39:32>(v3793)
  t562 = extract<31:24>(v3793)
  t563 = extract<23:16>(v3793)
  t564 = extract<15:8>(v3793)
  t565 = zext<?>(v3627)
  t566 = zext<?>(v3793)
  t567 = concat(v3793, v3627)
  t568 = extract<7:0>(v3793)
  t569 = extract<63:56>(v3627)
  t570 = extract<55:48>(v3627)
  t571 = extract<47:40>(v3627)
  t572 = extract<39:32>(v3627)
  t573 = extract<31:24>(v3627)
  t574 = extract<23:16>(v3627)
  t575 = extract<15:8>(v3627)
  t576 = extract<63:56>(v4768)
  t577 = extract<55:48>(v4768)
  t578 = extract<47:40>(v4768)
  t579 = extract<39:32>(v4768)
  t580 = extract<31:24>(v4768)
  t581 = extract<23:16>(v4768)
  t582 = extract<15:8>(v4768)
  t583 = extract<63:56>(v4783)
  t584 = extract<55:48>(v4783)
  t585 = extract<47:40>(v4783)
  t586 = extract<39:32>(v4783)
  t587 = extract<31:24>(v4783)
  t588 = extract<23:16>(v4783)
  t589 = extract<15:8>(v4783)
  t590 = (v4970 - v4977)
  t591 = (v5062 - v5069)
  t592 = ((v5077 == 1) ? 0x1 : 0x0)
  t593 = extract<63:56>(v5013)
  t594 = extract<55:48>(v5013)
  t595 = extract<47:40>(v5013)
  t596 = extract<39:32>(v5013)
  t597 = extract<31:24>(v5013)
  t598 = extract<23:16>(v5013)
  t599 = extract<15:8>(v5013)
  t600 = extract<31:0>(v4996)
  t601 = (v5166 - v5173)
  t602 = extract<31:0>(v5190)
  t603 = ((v5188 == 1) ? 0x1 : 0x0)
  t604 = extract<63:56>(v5253)
  t605 = extract<55:48>(v5253)
  t606 = extract<47:40>(v5253)
  t607 = extract<39:32>(v5253)
  t608 = extract<31:24>(v5253)
  t609 = extract<23:16>(v5253)
  t610 = extract<15:8>(v5253)
  t611 = ((((v4992 == 1) ? 0x1 : 0x0) & ((v5077 == 1) ? 0x1 : 0x0)) & 0x1)
  t612 = zext<?>(v5299)
  t613 = (v5300 & v5192)
  t614 = extract<63:56>(v5304)
  t615 = extract<55:48>(v5304)
  t616 = extract<47:40>(v5304)
  t617 = extract<39:32>(v5304)
  t618 = extract<31:24>(v5303)
  t619 = extract<23:16>(v5303)
  t620 = extract<15:8>(v5303)
  t621 = (v5925 - v5932)
  t622 = ((v5940 == 1) ? 0x1 : 0x0)
  t623 = (v5999 - v6006)
  t624 = ((v6014 == 1) ? 0x1 : 0x0)
  t625 = (v6073 - v6080)
  t626 = ((v6088 == 1) ? 0x1 : 0x0)
  t627 = extract<63:56>(v6147)
  t628 = extract<55:48>(v6147)
  t629 = extract<47:40>(v6147)
  t630 = extract<39:32>(v6147)
  t631 = extract<31:24>(v6147)
  t632 = extract<23:16>(v6147)
  t633 = extract<15:8>(v6147)
  t634 = extract<31:0>(v6016)
  t635 = ((((v6014 == 1) ? 0x1 : 0x0) & ((v5940 == 1) ? 0x1 : 0x0)) & ((v6088 == 1) ? 0x1 : 0x0))
  t636 = zext<?>(v6252)
  t637 = extract<63:56>(v6278)
  t638 = extract<55:48>(v6278)
  t639 = extract<47:40>(v6278)
  t640 = extract<39:32>(v6278)
  t641 = extract<31:24>(v6278)
  t642 = extract<23:16>(v6278)
  t643 = extract<15:8>(v6278)
  t644 = extract<63:56>(v6462)
  t645 = extract<55:48>(v6462)
  t646 = extract<47:40>(v6462)
  t647 = extract<39:32>(v6462)
  t648 = extract<31:24>(v6462)
  t649 = extract<23:16>(v6462)
  t650 = extract<15:8>(v6462)
  t651 = extract<63:56>(v7288)
  t652 = extract<55:48>(v7288)
  t653 = extract<47:40>(v7288)
  t654 = extract<39:32>(v7288)
  t655 = extract<31:24>(v7288)
  t656 = extract<23:16>(v7288)
  t657 = extract<15:8>(v7288)
  t658 = extract<63:56>(v7458)
  t659 = extract<55:48>(v7458)
  t660 = extract<47:40>(v7458)
  t661 = extract<39:32>(v7458)
  t662 = extract<31:24>(v7458)
  t663 = extract<23:16>(v7458)
  t664 = extract<15:8>(v7458)
  t665 = extract<63:56>(v7538)
  t666 = extract<55:48>(v7538)
  t667 = extract<47:40>(v7538)
  t668 = extract<39:32>(v7538)
  t669 = extract<31:24>(v7538)
  t670 = extract<23:16>(v7538)
  t671 = extract<15:8>(v7538)
  t672 = extract<63:56>(v7560)
  t673 = extract<55:48>(v7560)
  t674 = extract<47:40>(v7560)
  t675 = extract<39:32>(v7560)
  t676 = extract<31:24>(v7560)
  t677 = extract<23:16>(v7560)
  t678 = extract<15:8>(v7560)
  t679 = extract<31:0>(v7579)
  t680 = (v7581 | extract<31:0>(v7584))
  t681 = extract<31:0>((v7579 + v7584))
  t682 = (v7594 - v7586)
  t683 = extract<31:0>(v7584)
  t684 = (v7608 & 0x7ffffff)
  t685 = (v7594 & 0x7ffffff)
  t686 = (v7599 & 0x7ffffff)
  t687 = extract<31:0>(v7650)
  t688 = (v7657 & 0x7ffffff)
  t689 = extract<31:0>((v7641 + v7650))
  t690 = (extract<31:0>(v7650) | extract<31:0>(v7641))
  t691 = (v7613 - v7621)
  t692 = (v7629 - v7621)
  t693 = (v7668 + extract<31:0>(v7694))
  t694 = (v7713 & 0x7ffffff)
  t695 = (v7713 - v7671)
  t696 = (v7732 - extract<31:0>(v7711))
  t697 = (0x7ffffff & v7741)
  t698 = extract<31:0>(v7779)
  t699 = (v7786 | extract<31:0>(v7772))
  t700 = (v7660 - v7724)
  t701 = (extract<31:0>(v7641) + extract<31:0>(v7694))
  t702 = (v7831 & 0x7ffffff)
  t703 = (extract<31:0>(v7854) & extract<31:0>(v7694))
  t704 = (v7856 | extract<31:0>(v7812))
  t705 = (v7750 - v7724)
  t706 = (v7671 + extract<31:0>(v7711))
  t707 = -(v7889)
  t708 = (v7898 & 0x7ffffff)
  t709 = (extract<31:0>(v7921) & extract<31:0>(v7711))
  t710 = (v7923 | extract<31:0>(v7887))
  t711 = (v7931 + v7789)
  t712 = (extract<31:0>(v7779) + extract<31:0>(v7772))
  t713 = (v7948 + v7864)
  t714 = (v7957 - v7939)
  t715 = extract<63:56>(v8326)
  t716 = extract<55:48>(v8326)
  t717 = extract<47:40>(v8326)
  t718 = extract<39:32>(v8326)
  t719 = extract<31:24>(v8326)
  t720 = extract<23:16>(v8326)
  t721 = extract<15:8>(v8326)
  t722 = extract<63:56>(v8339)
  t723 = extract<55:48>(v8339)
  t724 = extract<47:40>(v8339)
  t725 = extract<39:32>(v8339)
  t726 = extract<31:24>(v8339)
  t727 = extract<23:16>(v8339)
  t728 = extract<15:8>(v8339)
  t729 = extract<63:56>(v8352)
  t730 = extract<55:48>(v8352)
  t731 = extract<47:40>(v8352)
  t732 = extract<39:32>(v8352)
  t733 = extract<31:24>(v8352)
  t734 = extract<23:16>(v8352)
  t735 = extract<15:8>(v8352)
  t736 = extract<63:56>(v8365)
  t737 = extract<55:48>(v8365)
  t738 = extract<47:40>(v8365)
  t739 = extract<39:32>(v8365)
  t740 = extract<31:24>(v8365)
  t741 = extract<23:16>(v8365)
  t742 = extract<15:8>(v8365)
  t743 = extract<63:56>(v8474)
  t744 = extract<55:48>(v8474)
  t745 = extract<47:40>(v8474)
  t746 = extract<39:32>(v8474)
  t747 = extract<31:24>(v8474)
  t748 = extract<23:16>(v8474)
  t749 = extract<15:8>(v8474)
  t750 = extract<63:56>(v8554)
  t751 = extract<55:48>(v8554)
  t752 = extract<47:40>(v8554)
  t753 = extract<39:32>(v8554)
  t754 = extract<31:24>(v8554)
  t755 = extract<23:16>(v8554)
  t756 = extract<15:8>(v8554)
  t757 = extract<63:56>(v8670)
  t758 = extract<55:48>(v8670)
  t759 = extract<47:40>(v8670)
  t760 = extract<39:32>(v8670)
  t761 = extract<31:24>(v8670)
  t762 = extract<23:16>(v8670)
  t763 = extract<15:8>(v8670)
  t764 = ((((v6014 == 1) ? 0x1 : 0x0) & ((v6088 == 1) ? 0x1 : 0x0)) & ((v5940 == 1) ? 0x1 : 0x0))
  t765 = zext<?>(v8718)
  t766 = ((((v5188 == 1) ? 0x1 : 0x0) & ((v5077 == 1) ? 0x1 : 0x0)) & v3237)
  t767 = zext<?>(v8746)
  t768 = (extract<31:0>(v8750) & v8747)
  t769 = extract<31:0>(v8769)
  t770 = extract<63:56>(v8884)
  t771 = extract<55:48>(v8884)
  t772 = extract<47:40>(v8884)
  t773 = extract<39:32>(v8884)
  t774 = extract<31:24>(v8884)
  t775 = extract<23:16>(v8884)
  t776 = extract<15:8>(v8884)
  t777 = extract<63:56>(v8892)
  t778 = extract<55:48>(v8892)
  t779 = extract<47:40>(v8892)
  t780 = extract<39:32>(v8892)
  t781 = extract<31:24>(v8892)
  t782 = extract<23:16>(v8892)
  t783 = extract<15:8>(v8892)
  t784 = extract<63:56>(v9120)
  t785 = extract<55:48>(v9120)
  t786 = extract<47:40>(v9120)
  t787 = extract<39:32>(v9120)
  t788 = extract<31:24>(v9120)
  t789 = extract<23:16>(v9120)
  t790 = extract<15:8>(v9120)
  t791 = extract<63:56>(v9182)
  t792 = extract<55:48>(v9182)
  t793 = extract<47:40>(v9182)
  t794 = extract<39:32>(v9182)
  t795 = extract<31:24>(v9182)
  t796 = extract<23:16>(v9182)
  t797 = extract<15:8>(v9182)
  t798 = concat(v8912, v8913, v8914, v8915, v8916, v8917, v8918, v8919, v8901, v8902, v8903, v8904, v8905, v8906, v8907, v8908)
  t799 = extract<63:56>(v9460)
  t800 = extract<55:48>(v9460)
  t801 = extract<47:40>(v9460)
  t802 = extract<39:32>(v9460)
  t803 = extract<31:24>(v9460)
  t804 = extract<23:16>(v9460)
  t805 = extract<15:8>(v9460)
  t806 = extract<63:56>(v9490)
  t807 = extract<55:48>(v9490)
  t808 = extract<47:40>(v9490)
  t809 = extract<39:32>(v9490)
  t810 = extract<31:24>(v9490)
  t811 = extract<23:16>(v9490)
  t812 = extract<15:8>(v9490)
  t813 = extract<7:0>(v9632)
  t814 = (0x2 * extract<7:0>(v9632))
  t815 = (0x3 * extract<7:0>(v9632))
  t816 = (0x4 * extract<7:0>(v9632))
  t817 = (0x5 * extract<7:0>(v9632))
  t818 = (0x6 * extract<7:0>(v9632))
  t819 = (0x7 * extract<7:0>(v9632))
  t820 = (0x8 * extract<7:0>(v9632))
  t821 = (0x9 * extract<7:0>(v9632))
  t822 = (0xa * extract<7:0>(v9632))
  t823 = (0xb * extract<7:0>(v9632))
  t824 = (0xc * extract<7:0>(v9632))
  t825 = (0xd * extract<7:0>(v9632))
  t826 = (0xe * extract<7:0>(v9632))
  t827 = (0xf * extract<7:0>(v9632))
  t828 = (0x10 * extract<7:0>(v9632))
  t829 = (0x11 * extract<7:0>(v9632))
  t830 = (0x12 * extract<7:0>(v9632))
  t831 = (0x13 * extract<7:0>(v9632))
  t832 = (0x14 * extract<7:0>(v9632))
  t833 = (0x15 * extract<7:0>(v9632))
  t834 = (0x16 * extract<7:0>(v9632))
  t835 = (0x17 * extract<7:0>(v9632))
  t836 = (0x18 * extract<7:0>(v9632))
  t837 = (0x19 * extract<7:0>(v9632))
  t838 = (0x1a * extract<7:0>(v9632))
  t839 = (0x1b * extract<7:0>(v9632))
  t840 = (0x1c * extract<7:0>(v9632))
  t841 = (0x1d * extract<7:0>(v9632))
  t842 = (0x1e * extract<7:0>(v9632))
  t843 = (0x1f * extract<7:0>(v9632))
  t844 = (0x20 * extract<7:0>(v9632))
  t845 = (0x21 * extract<7:0>(v9632))
  t846 = (0x22 * extract<7:0>(v9632))
  t847 = (0x23 * extract<7:0>(v9632))
  t848 = (0x24 * extract<7:0>(v9632))
  t849 = (0x25 * extract<7:0>(v9632))
  t850 = (0x26 * extract<7:0>(v9632))
  t851 = (0x27 * extract<7:0>(v9632))
  t852 = (0x28 * extract<7:0>(v9632))
  t853 = (0x29 * extract<7:0>(v9632))
  t854 = (0x2a * extract<7:0>(v9632))
  t855 = (0x2b * extract<7:0>(v9632))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400836a9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14186e174: mov rbp, rsp
    rbp = v2770;

    // 0x14186e17e: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x14186e193: imul rax, rdi
    rax = t1;

    // 0x14186e197: mov r8, rax
    r8 = v2803;

    // 0x14186e1a1: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14186e1e0: mov r10, rsi
    r10 = v2878;

    // 0x14186e1f1: imul rcx, rdi
    rcx = t2;

    // 0x14186e203: lea rsi, [rcx + r9]
    rsi = t3;

    // 0x14186e207: mov rcx, rsi
    rcx = v2903;

    // 0x14186e20a: sub rcx, rdx
    rcx = t4;

    // 0x14186e217: add rdi, rcx
    rdi = t5;

    // 0x14186e21a: imul rdi, r10
    rdi = v2917;

    // 0x14186e21e: add rdx, r8
    rdx = t6;

    // 0x14186e228: add rdx, rdi
    rdx = t7;

    // 0x14186e22b: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14186e23e: imul rcx, rax
    rcx = t8;

    // 0x14186e249: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14186e254: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14186e266: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14186e272: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14186e27e: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x14186e286: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14186e295: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14186e2a1: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14186e2ad: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14186e2bc: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14186e2e6: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14186e30d: mov rdi, r9
    rdi = v2901;

    // 0x14186e335: imul r9, r10
    r9 = v3221;

    // 0x14186e349: movdqu xmm0, xmmword ptr [rdi + rdx]
    zmm0 = t9;

    // 0x14186e35b: sub rsi, rbx
    rsi = t10;

    // 0x14186e368: add rdi, rsi
    rdi = t11;

    // 0x14186e36b: imul rdi, r10
    rdi = v3284;

    // 0x14186e36f: add rbx, r8
    rbx = t12;

    // 0x14186e372: add rbx, rdi
    rbx = t13;

    // 0x14186e375: pshufd xmm1, xmm0, 0xee
    zmm1 = t14;

    // 0x14186e37f: mov rcx, rax
    rcx = v3144;

    // 0x14186e382: and eax, esi
    rax = t15;

    // 0x14186e387: movq rax, xmm0
    rax = t16;

    // 0x14186e38c: mov r14d, eax
    r14 = t17;

    // 0x14186e38f: and r14d, esi
    r14 = t18;

    // 0x14186e392: lea edx, [rax + rcx]
    rdx = t19;

    // 0x14186e395: mov r9, rcx
    r9 = v3317;

    // 0x14186e39f: and edx, esi
    rdx = t20;

    // 0x14186e3a1: movq r11, xmm1
    r11 = t21;

    // 0x14186e3a6: mov r8, r11
    r8 = v3371;

    // 0x14186e3a9: shr r8, 0x1b
    r8 = t22;

    // 0x14186e3ad: mov r10, rax
    r10 = v3334;

    // 0x14186e3b0: shr r10, 0x1b
    r10 = t23;

    // 0x14186e3bb: mov r12d, r10d
    r12 = t24;

    // 0x14186e3be: and r12d, esi
    r12 = t25;

    // 0x14186e3c1: shr r9, 0x1b
    r9 = t26;

    // 0x14186e3c5: mov ecx, r9d
    rcx = t27;

    // 0x14186e3c8: and ecx, esi
    rcx = t28;

    // 0x14186e3d3: seta r15b
    r15 = t29;

    // 0x14186e3d7: lea r13d, [r15 + r9]
    r13 = t30;

    // 0x14186e3db: add r10d, r13d
    r10 = t31;

    // 0x14186e3de: mov ecx, r10d
    rcx = t31;

    // 0x14186e3e1: shl r10, 0x1b
    r10 = t32;

    // 0x14186e3e5: or rdx, r10
    rdx = t33;

    // 0x14186e3e8: shr rax, 0x36
    rax = t34;

    // 0x14186e3ec: mov r10d, r11d
    r10 = t35;

    // 0x14186e3ef: shl r10d, 0xa
    r10 = t36;

    // 0x14186e3f3: or r10d, eax
    r10 = t37;

    // 0x14186e3f6: and ecx, esi
    rcx = t38;

    // 0x14186e3f8: mov rdi, r11
    rdi = v3371;

    // 0x14186e3fb: shr rdi, 0x36
    rdi = t39;

    // 0x14186e3ff: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3317;

    // 0x14186e406: mov rsi, r14
    rsi = v3526;

    // 0x14186e409: shr rsi, 0x36
    rsi = t40;

    // 0x14186e40d: add r10d, esi
    r10 = t41;

    // 0x14186e415: seta al
    rax = t42;

    // 0x14186e421: sete cl
    rcx = t43;

    // 0x14186e424: and ecx, r15d
    rcx = t44;

    // 0x14186e427: or ecx, eax
    rcx = t45;

    // 0x14186e429: add ecx, r10d
    rcx = t46;

    // 0x14186e42c: shl rcx, 0x36
    rcx = t47;

    // 0x14186e43a: and rdx, r15
    rdx = t48;

    // 0x14186e43d: or rdx, rcx
    rdx = t49;

    // 0x14186e440: mov r10, rdx
    r10 = v3620;

    // 0x14186e44a: lea edx, [r11 + r14]
    rdx = t50;

    // 0x14186e453: and edx, ecx
    rdx = t51;

    // 0x14186e45b: seta r11b
    r11 = t52;

    // 0x14186e45f: add r8d, r11d
    r8 = t53;

    // 0x14186e462: add r9d, r8d
    r9 = t54;

    // 0x14186e465: mov eax, r9d
    rax = t54;

    // 0x14186e468: shl r9, 0x1b
    r9 = t55;

    // 0x14186e46c: or rdx, r9
    rdx = t56;

    // 0x14186e46f: add edi, esi
    rdi = t57;

    // 0x14186e471: and eax, ecx
    rax = t58;

    // 0x14186e478: seta cl
    rcx = t59;

    // 0x14186e484: sete al
    rax = t60;

    // 0x14186e487: and eax, r11d
    rax = t61;

    // 0x14186e48a: or eax, ecx
    rax = t62;

    // 0x14186e48c: add eax, edi
    rax = t63;

    // 0x14186e48e: shl rax, 0x36
    rax = t64;

    // 0x14186e492: and rdx, r15
    rdx = t65;

    // 0x14186e495: or rdx, rax
    rdx = t66;

    // 0x14186e49f: movq xmm0, r10
    zmm0 = t67;

    // 0x14186e4a4: movq xmm1, rdx
    zmm1 = t68;

    // 0x14186e4a9: punpcklqdq xmm0, xmm1
    zmm0 = t69;

    // 0x14186e4c6: mov r14, qword ptr [rbp - 0x18]
    r14 = v2820;

    // 0x14186e4cd: mov r9, qword ptr [rbp - 0x40]
    r9 = v3192;

    // 0x14186e4d1: mov rax, r9
    rax = v3852;

    // 0x14186e4e4: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2880;

    // 0x14186e4eb: imul rcx, r8
    rcx = v3866;

    // 0x14186e4ef: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3051;

    // 0x14186e509: mov rcx, r9
    rcx = v3852;

    // 0x14186e51c: imul rax, r8
    rax = v3919;

    // 0x14186e520: mov r9, r8
    r9 = v3874;

    // 0x14186e553: imul rcx, r9
    rcx = v3977;

    // 0x14186e557: mov r11, r9
    r11 = v3931;

    // 0x14186e56d: mov r9, rsi
    r9 = v4008;

    // 0x14186e577: mov rax, r12
    rax = v4012;

    // 0x14186e57a: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3105;

    // 0x14186e57e: sub rax, rbx
    rax = t70;

    // 0x14186e581: sub rax, r8
    rax = t71;

    // 0x14186e584: sub rax, rcx
    rax = t72;

    // 0x14186e591: add rsi, rax
    rsi = t73;

    // 0x14186e594: add r8, rbx
    r8 = t74;

    // 0x14186e597: add r8, rcx
    r8 = t75;

    // 0x14186e59a: imul rsi, r9
    rsi = v4044;

    // 0x14186e59e: add r8, rsi
    r8 = t76;

    // 0x14186e5cb: imul rsi, r11
    rsi = v4108;

    // 0x14186e5e2: mov r15, rsi
    r15 = v4120;

    // 0x14186e5f2: imul rcx, r9
    rcx = v4149;

    // 0x14186e5f6: mov rbx, r9
    rbx = v4010;

    // 0x14186e617: mov r9, r12
    r9 = v4012;

    // 0x14186e61d: mov r12, qword ptr [rbp - 0x10]
    r12 = v3038;

    // 0x14186e63e: add r15, rax
    r15 = v4250;

    // 0x14186e672: imul rsi, r11
    rsi = v4309;

    // 0x14186e676: mov r15, r11
    r15 = v3989;

    // 0x14186e6ac: imul r9, rbx
    r9 = v4350;

    // 0x14186e6c4: mov r12, qword ptr [rbp - 0x28]
    r12 = v3012;

    // 0x14186e6c8: mov rsi, r12
    rsi = v4409;

    // 0x14186e6d2: mov rcx, rsi
    rcx = v4420;

    // 0x14186e6d9: mov r9, rsi
    r9 = v4420;

    // 0x14186e6e6: mov rbx, r9
    rbx = v4449;

    // 0x14186e6f3: mov r10, r12
    r10 = v4409;

    // 0x14186e6fd: mov rcx, r10
    rcx = v4469;

    // 0x14186e704: mov rsi, r10
    rsi = v4469;

    // 0x14186e723: mov r9, r12
    r9 = v4409;

    // 0x14186e72d: mov rcx, r9
    rcx = v4524;

    // 0x14186e734: mov r10, r9
    r10 = v4524;

    // 0x14186e75f: mov r10, r12
    r10 = v4409;

    // 0x14186e769: mov rcx, r10
    rcx = v4591;

    // 0x14186e770: mov r11, r10
    r11 = v4591;

    // 0x14186e7ba: mov r10, r12
    r10 = v4409;

    // 0x14186e7c4: mov rcx, r10
    rcx = v4702;

    // 0x14186e7cb: mov r11, r10
    r11 = v4702;

    // 0x14186e7f8: mov rcx, qword ptr [rcx + rdx]
    rcx = v3627;

    // 0x14186e80d: mov rcx, qword ptr [rcx + rdi]
    rcx = v3627;

    // 0x14186e822: mov rcx, qword ptr [rcx + r8]
    rcx = v3627;

    // 0x14186e82a: mov r8, rsi
    r8 = v4800;

    // 0x14186e837: mov rsi, rcx
    rsi = v4798;

    // 0x14186e83a: mov r10, rcx
    r10 = v4798;

    // 0x14186e83d: xor rsi, rdx
    rsi = t77;

    // 0x14186e840: imul rsi, rdx
    rsi = t78;

    // 0x14186e844: mov rcx, rsi
    rcx = v4817;

    // 0x14186e847: shr rcx, 0x3c
    rcx = t79;

    // 0x14186e84b: mov rdi, rsi
    rdi = v4817;

    // 0x14186e84e: shr rdi, 0x20
    rdi = t80;

    // 0x14186e852: shr rdi, cl
    rdi = t81;

    // 0x14186e858: mov r9, r8
    r9 = v4846;

    // 0x14186e85f: xor rdi, rsi
    rdi = t82;

    // 0x14186e862: imul rdi, rdx
    rdi = t83;

    // 0x14186e870: mov rsi, r10
    rsi = v4808;

    // 0x14186e873: mov r11, r10
    r11 = v4808;

    // 0x14186e876: xor rsi, rdx
    rsi = t84;

    // 0x14186e879: imul rsi, rdx
    rsi = t85;

    // 0x14186e87d: mov rcx, rsi
    rcx = v4890;

    // 0x14186e880: shr rcx, 0x3c
    rcx = t86;

    // 0x14186e884: mov r8, rsi
    r8 = v4890;

    // 0x14186e887: shr r8, 0x20
    r8 = t87;

    // 0x14186e88b: shr r8, cl
    r8 = t88;

    // 0x14186e88e: xor r8, rsi
    r8 = t89;

    // 0x14186e891: imul r8, rdx
    r8 = t90;

    // 0x14186e899: mov r13, r14
    r13 = v3843;

    // 0x14186e8b3: sub rdx, rax
    rdx = v4956;

    // 0x14186e8b6: imul rdx, rcx
    rdx = v4958;

    // 0x14186e8ba: xor r8, rdi
    r8 = t91;

    // 0x14186e8cc: sete sil
    rsi = t92;

    // 0x14186e8d0: mov r10, rsi
    r10 = v4994;

    // 0x14186e8e4: mov r8, r11
    r8 = v4881;

    // 0x14186e8e7: mov rbx, r11
    rbx = v4881;

    // 0x14186e8ea: xor r8, rsi
    r8 = t93;

    // 0x14186e8ed: imul r8, rsi
    r8 = t94;

    // 0x14186e8f1: mov rcx, r8
    rcx = v5022;

    // 0x14186e8f4: shr rcx, 0x3c
    rcx = t95;

    // 0x14186e8f8: mov r9, r8
    r9 = v5022;

    // 0x14186e8fb: shr r9, 0x20
    r9 = t96;

    // 0x14186e8ff: shr r9, cl
    r9 = t97;

    // 0x14186e902: xor r9, r8
    r9 = t98;

    // 0x14186e905: imul r9, rsi
    r9 = t99;

    // 0x14186e909: xor r9, rdi
    r9 = t100;

    // 0x14186e919: sete r11b
    r11 = t101;

    // 0x14186e92b: mov r8, rbx
    r8 = v5013;

    // 0x14186e92e: mov r14, rbx
    r14 = v5013;

    // 0x14186e938: xor r8, rsi
    r8 = t102;

    // 0x14186e93b: imul r8, rsi
    r8 = t103;

    // 0x14186e93f: mov rcx, r8
    rcx = v5109;

    // 0x14186e942: shr rcx, 0x3c
    rcx = t104;

    // 0x14186e946: mov r9, r8
    r9 = v5109;

    // 0x14186e949: shr r9, 0x20
    r9 = t105;

    // 0x14186e94d: shr r9, cl
    r9 = t106;

    // 0x14186e950: xor r9, r8
    r9 = t107;

    // 0x14186e953: imul r9, rsi
    r9 = t108;

    // 0x14186e957: mov ebx, r10d
    rbx = t109;

    // 0x14186e95a: and bl, r11b
    rbx = t110;

    // 0x14186e95d: and bl, r15b
    rbx = t111;

    // 0x14186e960: xor r9, rdi
    r9 = t112;

    // 0x14186e972: sete sil
    rsi = t113;

    // 0x14186e976: mov r10d, esi
    r10 = t114;

    // 0x14186e986: mov r8, r14
    r8 = v5089;

    // 0x14186e989: xor r8, rsi
    r8 = t115;

    // 0x14186e98c: imul r8, rsi
    r8 = t116;

    // 0x14186e990: mov rcx, r8
    rcx = v5213;

    // 0x14186e993: shr rcx, 0x3c
    rcx = t117;

    // 0x14186e997: mov r9, r8
    r9 = v5213;

    // 0x14186e99a: shr r9, 0x20
    r9 = t118;

    // 0x14186e99e: shr r9, cl
    r9 = t119;

    // 0x14186e9a1: xor r9, r8
    r9 = t120;

    // 0x14186e9a4: imul r9, rsi
    r9 = t121;

    // 0x14186e9a8: xor r9, rdi
    r9 = t122;

    // 0x14186e9b2: add rdx, rax
    rdx = v4966;

    // 0x14186e9b5: mov rcx, r9
    rcx = v5253;

    // 0x14186e9b8: sub rcx, rdx
    rcx = t123;

    // 0x14186e9c5: add rax, rcx
    rax = t124;

    // 0x14186e9c8: movzx ecx, bl
    rcx = t125;

    // 0x14186e9cb: and ecx, r10d
    rcx = t126;

    // 0x14186e9ce: mov r9, rcx
    r9 = v5304;

    // 0x14186e9df: mov r8, r12
    r8 = v4409;

    // 0x14186e9e9: mov rcx, r8
    rcx = v5335;

    // 0x14186e9f0: mov rdi, r8
    rdi = v5335;

    // 0x14186e9fa: imul rax, r9
    rax = t127;

    // 0x14186e9fe: add rax, rdx
    rax = t128;

    // 0x14186ea12: mov rsi, r12
    rsi = v4409;

    // 0x14186ea15: mov r9, r12
    r9 = v4409;

    // 0x14186ea1f: mov rcx, rsi
    rcx = v5400;

    // 0x14186ea26: mov r8, rsi
    r8 = v5400;

    // 0x14186ea37: mov r12, qword ptr [rbp - 0xb8]
    r12 = v4010;

    // 0x14186ea4e: sub rdx, rax
    rdx = t129;

    // 0x14186ea5b: imul rdx, rcx
    rdx = v5453;

    // 0x14186ea81: mov r8, r9
    r8 = v5391;

    // 0x14186ea84: mov r10, r9
    r10 = v5391;

    // 0x14186ea8e: mov rcx, r8
    rcx = v5514;

    // 0x14186ea95: mov r9, r8
    r9 = v5514;

    // 0x14186eac8: mov r8, r10
    r8 = v5505;

    // 0x14186ead2: mov rcx, r8
    rcx = v5588;

    // 0x14186ead9: mov r9, r8
    r9 = v5588;

    // 0x14186eafa: sete bl
    rbx = t130;

    // 0x14186eb0a: mov r9, r10
    r9 = v5505;

    // 0x14186eb14: mov rcx, r9
    rcx = v5662;

    // 0x14186eb1b: mov rsi, r9
    rsi = v5662;

    // 0x14186eb2f: sub rsi, rax
    rsi = t131;

    // 0x14186eb32: sub rsi, rdx
    rsi = t132;

    // 0x14186eb3f: mov r14, qword ptr [rbp - 0x20]
    r14 = v2999;

    // 0x14186eb43: mov r10, r14
    r10 = v5727;

    // 0x14186eb46: xor r10, r9
    r10 = t133;

    // 0x14186eb49: imul r10, r9
    r10 = t134;

    // 0x14186eb4d: mov rcx, r10
    rcx = v5738;

    // 0x14186eb50: shr rcx, 0x3c
    rcx = t135;

    // 0x14186eb54: mov r8, r10
    r8 = v5738;

    // 0x14186eb57: shr r8, 0x20
    r8 = t136;

    // 0x14186eb5b: shr r8, cl
    r8 = t137;

    // 0x14186eb68: add rdi, rsi
    rdi = t138;

    // 0x14186eb6b: xor r8, r10
    r8 = t139;

    // 0x14186eb6e: imul r8, r9
    r8 = t140;

    // 0x14186eb7c: mov r9, r14
    r9 = v5727;

    // 0x14186eb7f: xor r9, rsi
    r9 = t141;

    // 0x14186eb82: imul r9, rsi
    r9 = t142;

    // 0x14186eb86: mov rcx, r9
    rcx = v5799;

    // 0x14186eb89: shr rcx, 0x3c
    rcx = t143;

    // 0x14186eb8d: mov r11, r9
    r11 = v5799;

    // 0x14186eb90: shr r11, 0x20
    r11 = t144;

    // 0x14186eb94: shr r11, cl
    r11 = t145;

    // 0x14186eb97: xor r11, r9
    r11 = t146;

    // 0x14186eb9a: imul r11, rsi
    r11 = t147;

    // 0x14186ebb4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4191;

    // 0x14186ebbb: lea r9, [rdx + rdi]
    r9 = v5474;

    // 0x14186ebbf: add r9, rax
    r9 = t148;

    // 0x14186ebcc: sub r10, r9
    r10 = t149;

    // 0x14186ebdd: xor r11, r8
    r11 = t150;

    // 0x14186ebed: sete r15b
    r15 = t151;

    // 0x14186ebff: mov r11, r14
    r11 = v5727;

    // 0x14186ec02: xor r11, rsi
    r11 = t152;

    // 0x14186ec05: imul r11, rsi
    r11 = t153;

    // 0x14186ec09: mov rcx, r11
    rcx = v5959;

    // 0x14186ec0c: shr rcx, 0x3c
    rcx = t154;

    // 0x14186ec10: mov rbx, r11
    rbx = v5959;

    // 0x14186ec13: shr rbx, 0x20
    rbx = t155;

    // 0x14186ec17: shr rbx, cl
    rbx = t156;

    // 0x14186ec1a: xor rbx, r11
    rbx = t157;

    // 0x14186ec1d: imul rbx, rsi
    rbx = t158;

    // 0x14186ec21: xor rbx, r8
    rbx = t159;

    // 0x14186ec31: sete r12b
    r12 = t160;

    // 0x14186ec43: mov r11, r14
    r11 = v5727;

    // 0x14186ec46: xor r11, rsi
    r11 = t161;

    // 0x14186ec49: imul r11, rsi
    r11 = t162;

    // 0x14186ec4d: mov rcx, r11
    rcx = v6033;

    // 0x14186ec50: shr rcx, 0x3c
    rcx = t163;

    // 0x14186ec54: mov rbx, r11
    rbx = v6033;

    // 0x14186ec57: shr rbx, 0x20
    rbx = t164;

    // 0x14186ec5b: shr rbx, cl
    rbx = t165;

    // 0x14186ec5e: xor rbx, r11
    rbx = t166;

    // 0x14186ec61: imul rbx, rsi
    rbx = t167;

    // 0x14186ec65: xor rbx, r8
    rbx = t168;

    // 0x14186ec75: sete r13b
    r13 = t169;

    // 0x14186ec87: mov r11, r14
    r11 = v5727;

    // 0x14186ec8a: xor r11, rsi
    r11 = t170;

    // 0x14186ec8d: imul r11, rsi
    r11 = t171;

    // 0x14186ec91: mov rcx, r11
    rcx = v6107;

    // 0x14186ec94: shr rcx, 0x3c
    rcx = t172;

    // 0x14186ec98: mov rbx, r11
    rbx = v6107;

    // 0x14186ec9b: shr rbx, 0x20
    rbx = t173;

    // 0x14186ec9f: shr rbx, cl
    rbx = t174;

    // 0x14186eca2: xor rbx, r11
    rbx = t175;

    // 0x14186eca5: imul rbx, rsi
    rbx = t176;

    // 0x14186eca9: xor rbx, r8
    rbx = t177;

    // 0x14186ecb3: mov rcx, rbx
    rcx = v6147;

    // 0x14186ecb6: sub rcx, rax
    rcx = t178;

    // 0x14186ecb9: sub rcx, rdx
    rcx = t179;

    // 0x14186ecbc: sub rcx, rdi
    rcx = v6175;

    // 0x14186ecbf: sub rcx, r10
    rcx = v6183;

    // 0x14186eccc: add rax, rcx
    rax = t180;

    // 0x14186eccf: add r9, qword ptr [rbp - 0xf0]
    r9 = t181;

    // 0x14186ecd6: add r9, r10
    r9 = v6209;

    // 0x14186ece3: add rdx, r9
    rdx = t182;

    // 0x14186ece6: mov ecx, r12d
    rcx = t183;

    // 0x14186ece9: and cl, r15b
    rcx = t184;

    // 0x14186ecec: and cl, r13b
    rcx = t185;

    // 0x14186ecef: movzx ecx, cl
    rcx = t186;

    // 0x14186ed00: add rdx, rax
    rdx = v6227;

    // 0x14186ed0f: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3012;

    // 0x14186ed13: mov r11, rsi
    r11 = v6299;

    // 0x14186ed19: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3066;

    // 0x14186ed1d: mov r9, rdi
    r9 = v6310;

    // 0x14186ed31: mov r12, r9
    r12 = v6314;

    // 0x14186ed38: mov r13, rdi
    r13 = v6328;

    // 0x14186ed3f: mov rcx, r13
    rcx = v6357;

    // 0x14186ed46: mov r8, r9
    r8 = v6314;

    // 0x14186ed4d: mov r10, r8
    r10 = v6372;

    // 0x14186ed54: add r10, r12
    r10 = v6351;

    // 0x14186ed57: mov r15, r10
    r15 = v6385;

    // 0x14186ed5a: add r10, rcx
    r10 = v6363;

    // 0x14186ed5d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2820;

    // 0x14186ed69: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v4768;

    // 0x14186ed70: shr rbx, cl
    rbx = t187;

    // 0x14186ed73: mov rax, r14
    rax = v5727;

    // 0x14186ed76: sub rax, rbx
    rax = t188;

    // 0x14186ed79: mov r14, rbx
    r14 = v6424;

    // 0x14186ed7c: mov rcx, rax
    rcx = v6433;

    // 0x14186ed7f: mov rbx, rax
    rbx = v6433;

    // 0x14186ed8b: add r14, rcx
    r14 = v6441;

    // 0x14186edf8: mov r10, rdx
    r10 = v6647;

    // 0x14186ee0f: mov rax, qword ptr [rbp - 0x28]
    rax = v3012;

    // 0x14186ee1b: mov r9, rax
    r9 = v6694;

    // 0x14186ee1e: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3066;

    // 0x14186ee2a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6511;

    // 0x14186ee2e: mov rax, rcx
    rax = v6713;

    // 0x14186ee35: mov r11, rax
    r11 = v6717;

    // 0x14186ef01: mov rax, rcx
    rax = v6942;

    // 0x14186ef14: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v6462;

    // 0x14186ef1b: sub rax, rsi
    rax = t189;

    // 0x14186ef1e: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4938;

    // 0x14186ef25: imul rax, r9
    rax = v7122;

    // 0x14186ef29: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6447;

    // 0x14186ef2d: add rcx, rax
    rcx = v7132;

    // 0x14186ef30: mov rdx, rax
    rdx = v7132;

    // 0x14186ef33: sub rbx, rcx
    rbx = t190;

    // 0x14186ef36: mov r15, qword ptr [rbp - 0x30]
    r15 = v5304;

    // 0x14186ef3a: mov rax, r15
    rax = v7156;

    // 0x14186ef3d: imul rax, rbx
    rax = t191;

    // 0x14186ef41: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3079;

    // 0x14186ef45: sub rcx, rsi
    rcx = t192;

    // 0x14186ef48: sub rcx, rax
    rcx = t193;

    // 0x14186ef4b: sub rcx, rdx
    rcx = t194;

    // 0x14186ef4e: add rdx, rsi
    rdx = t195;

    // 0x14186ef51: sub rbx, rax
    rbx = t196;

    // 0x14186ef54: add rdx, rax
    rdx = t197;

    // 0x14186ef57: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5461;

    // 0x14186ef5e: imul rcx, rsi
    rcx = v7182;

    // 0x14186ef62: sub rbx, rcx
    rbx = t198;

    // 0x14186ef65: add rdx, rcx
    rdx = t199;

    // 0x14186ef68: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v6256;

    // 0x14186ef6f: mov rax, rdi
    rax = v7236;

    // 0x14186ef72: mov r10, qword ptr [rbp - 0x98]
    r10 = v5908;

    // 0x14186ef79: or rax, r10
    rax = v7240;

    // 0x14186ef7c: mov rcx, rax
    rcx = v7242;

    // 0x14186ef7f: mov r11, rax
    r11 = v7242;

    // 0x14186ef86: mov r14, qword ptr [rbp - 0x38]
    r14 = v5857;

    // 0x14186ef8a: or rcx, r14
    rcx = v7264;

    // 0x14186ef95: add rdx, rbx
    rdx = v7228;

    // 0x14186efa6: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3105;

    // 0x14186efaa: add rax, rdx
    rax = t200;

    // 0x14186efad: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3025;

    // 0x14186efb4: sub rcx, rdx
    rcx = t201;

    // 0x14186efc1: mov r8, qword ptr [rbp - 0x18]
    r8 = v2820;

    // 0x14186efc8: add rax, rdx
    rax = t202;

    // 0x14186efcb: sub rcx, rdx
    rcx = t203;

    // 0x14186efd8: add rdx, rcx
    rdx = t204;

    // 0x14186efe6: mov r8, qword ptr [rbp - 0x78]
    r8 = v2848;

    // 0x14186efea: or r8, rcx
    r8 = v7372;

    // 0x14186efed: mov rcx, r14
    rcx = v7264;

    // 0x14186eff0: or rcx, rsi
    rcx = v7214;

    // 0x14186eff3: or r8, r10
    r8 = v7240;

    // 0x14186eff6: or r8, rdi
    r8 = v7236;

    // 0x14186eff9: or r8, rcx
    r8 = v7390;

    // 0x14186effc: mov rsi, rcx
    rsi = v7390;

    // 0x14186f003: or r8, r15
    r8 = t205;

    // 0x14186f006: imul r8, rdx
    r8 = t206;

    // 0x14186f00a: mov rdx, qword ptr [rbp - 0x150]
    rdx = v2971;

    // 0x14186f011: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5013;

    // 0x14186f018: sub rdx, rcx
    rdx = t207;

    // 0x14186f020: add r8, rax
    r8 = t208;

    // 0x14186f027: sub rax, rcx
    rax = t209;

    // 0x14186f02a: sub rax, rdx
    rax = v7477;

    // 0x14186f02d: add rdx, rcx
    rdx = v7444;

    // 0x14186f030: imul rax, r9
    rax = v7485;

    // 0x14186f034: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2956;

    // 0x14186f038: sub rcx, rdx
    rcx = t210;

    // 0x14186f03b: add rdx, rax
    rdx = t211;

    // 0x14186f03e: sub rcx, rax
    rcx = t212;

    // 0x14186f041: or rsi, r11
    rsi = v7418;

    // 0x14186f044: or rsi, r15
    rsi = t213;

    // 0x14186f04b: imul rcx, rsi
    rcx = t214;

    // 0x14186f04f: add rcx, rdx
    rcx = t215;

    // 0x14186f056: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4768;

    // 0x14186f05d: mov eax, edi
    rax = t216;

    // 0x14186f05f: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3092;

    // 0x14186f066: or eax, esi
    rax = t217;

    // 0x14186f068: lea ecx, [rdi + rsi]
    rcx = t218;

    // 0x14186f06b: mov edx, ecx
    rdx = t218;

    // 0x14186f06d: sub ecx, eax
    rcx = t219;

    // 0x14186f06f: mov eax, esi
    rax = t220;

    // 0x14186f076: and eax, ebx
    rax = t221;

    // 0x14186f078: and edx, ebx
    rdx = t222;

    // 0x14186f07a: and ecx, ebx
    rcx = t223;

    // 0x14186f082: mov r10, rdi
    r10 = v7579;

    // 0x14186f085: shr r10, 0x1b
    r10 = t224;

    // 0x14186f089: mov r8, rsi
    r8 = v7584;

    // 0x14186f08c: shr r8, 0x1b
    r8 = t225;

    // 0x14186f090: mov r13d, r8d
    r13 = t226;

    // 0x14186f093: and r13d, r12d
    r13 = t227;

    // 0x14186f096: lea ebx, [r10 + r8]
    rbx = t228;

    // 0x14186f09a: or r8d, r10d
    r8 = t229;

    // 0x14186f0a2: seta r11b
    r11 = t230;

    // 0x14186f0ab: seta r9b
    r9 = t231;

    // 0x14186f0af: add ebx, r11d
    rbx = t232;

    // 0x14186f0b2: mov eax, ebx
    rax = t232;

    // 0x14186f0b4: and eax, r12d
    rax = t233;

    // 0x14186f0b7: sub ebx, r8d
    rbx = t234;

    // 0x14186f0ba: sub ebx, r9d
    rbx = t235;

    // 0x14186f0bd: and r12d, ebx
    r12 = t236;

    // 0x14186f0c0: shl rbx, 0x1b
    rbx = t237;

    // 0x14186f0c4: or rcx, rbx
    rcx = t238;

    // 0x14186f0c7: shr rsi, 0x36
    rsi = t239;

    // 0x14186f0cb: shr rdi, 0x36
    rdi = t240;

    // 0x14186f0cf: mov edx, edi
    rdx = t241;

    // 0x14186f0d1: or edx, esi
    rdx = t242;

    // 0x14186f0d8: seta bl
    rbx = t243;

    // 0x14186f0e5: mov r15, qword ptr [rbp - 0x138]
    r15 = v4262;

    // 0x14186f0ec: mov r14, qword ptr [rbp - 0x128]
    r14 = v4388;

    // 0x14186f0f8: add r10d, r11d
    r10 = t244;

    // 0x14186f105: sete r13b
    r13 = t245;

    // 0x14186f109: and r13d, r11d
    r13 = t246;

    // 0x14186f10c: or r13d, ebx
    r13 = t247;

    // 0x14186f114: seta bl
    rbx = t248;

    // 0x14186f117: add r8d, r9d
    r8 = t249;

    // 0x14186f11a: neg r8d
    r8 = t250;

    // 0x14186f126: sete al
    rax = t251;

    // 0x14186f129: and eax, r9d
    rax = t252;

    // 0x14186f12c: or eax, ebx
    rax = t253;

    // 0x14186f12e: add eax, edx
    rax = t254;

    // 0x14186f130: add edi, esi
    rdi = t255;

    // 0x14186f132: add edi, r13d
    rdi = t256;

    // 0x14186f135: sub edi, eax
    rdi = t257;

    // 0x14186f141: and rcx, rax
    rcx = t258;

    // 0x14186f144: shl rdi, 0x36
    rdi = t259;

    // 0x14186f148: or rcx, rdi
    rcx = t260;

    // 0x14186f14b: mov rdi, qword ptr [rbp - 0x108]
    rdi = v6717;

    // 0x14186f15b: mov rax, qword ptr [rbp - 0x20]
    rax = v6832;

    // 0x14186f166: mov rax, qword ptr [rbp - 0x118]
    rax = v6549;

    // 0x14186f16f: mov rdx, qword ptr [rbp - 0x110]
    rdx = v6395;

    // 0x14186f17d: mov r13, qword ptr [rbp - 0x168]
    r13 = v3053;

    // 0x14186f184: sub r13, rcx
    r13 = t261;

    // 0x14186f187: mov r8, r13
    r8 = v8062;

    // 0x14186f1a7: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6599;

    // 0x14186f219: mov r12, qword ptr [rbp - 0x170]
    r12 = v2673;

    // 0x14186f220: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v6278;

    // 0x14186f22b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7288;

    // 0x14186f234: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7560;

    // 0x14186f23d: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7458;

    // 0x14186f260: or r9, rax
    r9 = v8397;

    // 0x14186f263: sub r9, rcx
    r9 = t262;

    // 0x14186f266: lea rax, [r8 + rcx]
    rax = v7991;

    // 0x14186f26a: sub r9, r8
    r9 = v8418;

    // 0x14186f26d: mov rcx, r13
    rcx = v8062;

    // 0x14186f270: sub rcx, r8
    rcx = v8436;

    // 0x14186f273: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4938;

    // 0x14186f27a: imul r9, r14
    r9 = v8428;

    // 0x14186f27e: add rax, r9
    rax = t263;

    // 0x14186f281: sub rcx, r9
    rcx = t264;

    // 0x14186f284: mov r8, qword ptr [rbp - 0x48]
    r8 = v7538;

    // 0x14186f288: imul rcx, r8
    rcx = t265;

    // 0x14186f28c: add rcx, rax
    rcx = t266;

    // 0x14186f2a1: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3066;

    // 0x14186f2a5: mov rcx, rsi
    rcx = v8495;

    // 0x14186f2ac: add rcx, qword ptr [rbp - 0x58]
    rcx = v7102;

    // 0x14186f2be: imul rcx, r14
    rcx = v8503;

    // 0x14186f2c2: add rdx, rcx
    rdx = v8517;

    // 0x14186f2cc: mov rdi, rsi
    rdi = v8495;

    // 0x14186f2d2: imul rax, r8
    rax = t267;

    // 0x14186f2d6: add rax, rdx
    rax = t268;

    // 0x14186f2e1: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5304;

    // 0x14186f2e5: or rcx, r14
    rcx = t269;

    // 0x14186f2e8: mov rsi, qword ptr [rbp - 0x190]
    rsi = v2792;

    // 0x14186f2ef: imul rcx, rsi
    rcx = t270;

    // 0x14186f2f3: mov rax, rcx
    rax = v8584;

    // 0x14186f300: imul rax, r8
    rax = t271;

    // 0x14186f304: add rax, qword ptr [rbp - 0x188]
    rax = t272;

    // 0x14186f30d: add rdx, qword ptr [rbp - 0x198]
    rdx = v2886;

    // 0x14186f31e: imul rcx, rdi
    rcx = t273;

    // 0x14186f322: imul rsi, r8
    rsi = t274;

    // 0x14186f326: add rdx, rcx
    rdx = t275;

    // 0x14186f329: add rsi, rcx
    rsi = t276;

    // 0x14186f32c: mov rcx, rsi
    rcx = v8632;

    // 0x14186f32f: mov r15, qword ptr [rbp - 0x90]
    r15 = v5461;

    // 0x14186f336: imul rdx, r15
    rdx = v8624;

    // 0x14186f33a: add rax, rdx
    rax = t277;

    // 0x14186f33d: sub rcx, rdx
    rcx = t278;

    // 0x14186f340: mov r13, qword ptr [rbp - 0x60]
    r13 = v7266;

    // 0x14186f348: add rcx, rax
    rcx = v8648;

    // 0x14186f353: mov al, byte ptr [rbp - 2]
    rax = t279;

    // 0x14186f356: and al, byte ptr [rbp - 1]
    rax = t280;

    // 0x14186f359: and al, byte ptr [rbp - 3]
    rax = t281;

    // 0x14186f35c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2820;

    // 0x14186f362: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4191;

    // 0x14186f368: movzx eax, al
    rax = t282;

    // 0x14186f36d: mov ecx, dword ptr [rbp - 0x80]
    rcx = t283;

    // 0x14186f370: and cl, byte ptr [rbp - 7]
    rcx = t284;

    // 0x14186f373: and cl, byte ptr [rbp - 0xd0]
    rcx = t285;

    // 0x14186f379: movzx ecx, cl
    rcx = t286;

    // 0x14186f37c: mov r8, qword ptr [rbp - 0x130]
    r8 = v4994;

    // 0x14186f383: and r8d, ecx
    r8 = t287;

    // 0x14186f386: mov cl, byte ptr [rbp - 5]
    rcx = t288;

    // 0x14186f389: and cl, byte ptr [rbp - 4]
    rcx = t288;

    // 0x14186f38c: and cl, byte ptr [rbp - 6]
    rcx = t288;

    // 0x14186f38f: mov ebx, ecx
    rbx = t289;

    // 0x14186f393: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4010;

    // 0x14186f3a1: or rdx, r14
    rdx = v8446;

    // 0x14186f3a7: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4846;

    // 0x14186f3ab: or rdx, rbx
    rdx = v8806;

    // 0x14186f3ae: or rdx, rax
    rdx = v8815;

    // 0x14186f3b1: or rdx, rsi
    rdx = v8822;

    // 0x14186f3b4: or rdx, r8
    rdx = t290;

    // 0x14186f3b7: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3131;

    // 0x14186f3be: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3620;

    // 0x14186f3c5: sub rax, rsi
    rax = t291;

    // 0x14186f3c8: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v3118;

    // 0x14186f3cf: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3793;

    // 0x14186f3d6: sbb rcx, rdi
    rcx = t292;

    // 0x14186f3d9: imul rcx, rdx
    rcx = t293;

    // 0x14186f3dd: mul rdx
    rax = t294;
    rdx = t295;

    // 0x14186f3e0: add rdx, rcx
    rdx = t296;

    // 0x14186f3e3: add rax, rsi
    rax = t297;

    // 0x14186f3e6: adc rdx, rdi
    rdx = t298;

    // 0x14186f3f9: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3317;

    // 0x14186f400: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4783;

    // 0x14186f407: sub r11, rcx
    r11 = t299;

    // 0x14186f40a: mov rax, r11
    rax = v8926;

    // 0x14186f411: add rcx, rax
    rcx = v8924;

    // 0x14186f414: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5013;

    // 0x14186f41b: sub rdx, rcx
    rdx = t300;

    // 0x14186f41e: imul rdx, r14
    rdx = v8950;

    // 0x14186f422: add rax, rdx
    rax = v8958;

    // 0x14186f425: sub r11, rax
    r11 = t301;

    // 0x14186f428: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3025;

    // 0x14186f42f: sub r9, rcx
    r9 = t302;

    // 0x14186f432: lea rax, [rcx + rdx]
    rax = t303;

    // 0x14186f436: sub r9, rdx
    r9 = t304;

    // 0x14186f443: mov r10, qword ptr [rbp - 0xf0]
    r10 = v2986;

    // 0x14186f44d: add rdx, qword ptr [rbp - 0x140]
    rdx = t305;

    // 0x14186f46c: add rsi, rdi
    rsi = v9024;

    // 0x14186f46f: imul rsi, r14
    rsi = v9026;

    // 0x14186f473: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5304;

    // 0x14186f477: imul rdx, rcx
    rdx = t306;

    // 0x14186f48b: imul r8, rcx
    r8 = t307;

    // 0x14186f48f: imul rcx, r11
    rcx = t308;

    // 0x14186f493: sub r9, rcx
    r9 = t309;

    // 0x14186f496: imul r9, r15
    r9 = v9070;

    // 0x14186f49a: add rax, rcx
    rax = t310;

    // 0x14186f49d: sub r11, rcx
    r11 = t311;

    // 0x14186f4a0: add rax, r9
    rax = t312;

    // 0x14186f4a3: mov rcx, r11
    rcx = v9090;

    // 0x14186f4a6: sub rcx, r9
    rcx = t313;

    // 0x14186f4ad: add rcx, rax
    rcx = v9098;

    // 0x14186f4c6: sub rax, rdx
    rax = t314;

    // 0x14186f4d3: add rcx, rax
    rcx = t315;

    // 0x14186f4e0: add rax, rdx
    rax = t316;

    // 0x14186f4e3: mov r14, qword ptr [rbp - 0x28]
    r14 = v7242;

    // 0x14186f4eb: add rax, rcx
    rax = v9168;

    // 0x14186f504: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3051;

    // 0x14186f50b: add rax, rcx
    rax = v9207;

    // 0x14186f50e: mov r11, qword ptr [rbp - 0x160]
    r11 = v4647;

    // 0x14186f52d: add rcx, qword ptr [rbp - 0x120]
    rcx = t317;

    // 0x14186f534: sub rcx, rdx
    rcx = v9241;

    // 0x14186f541: add r9, rcx
    r9 = t318;

    // 0x14186f54c: mov rcx, r11
    rcx = v9217;

    // 0x14186f552: add rcx, rdx
    rcx = v9273;

    // 0x14186f555: mov rdx, rcx
    rdx = v9281;

    // 0x14186f565: add rcx, r9
    rcx = v9293;

    // 0x14186f570: sub rdi, r8
    rdi = t319;

    // 0x14186f57d: add rcx, rdi
    rcx = t320;

    // 0x14186f580: imul rcx, qword ptr [rbp - 0x38]
    rcx = v9330;

    // 0x14186f585: sub rdi, rcx
    rdi = t321;

    // 0x14186f592: add rdx, rdi
    rdx = t322;

    // 0x14186f59c: add rax, r8
    rax = t323;

    // 0x14186f59f: add rax, rcx
    rax = t324;

    // 0x14186f5a2: add rax, rdx
    rax = v9380;

    // 0x14186f5af: add rcx, rax
    rcx = t325;

    // 0x14186f5b2: add rcx, qword ptr [rbp - 0xc8]
    rcx = t326;

    // 0x14186f5c0: pop rbp
    rbp = v2057;

    // 0x1403b1fc8: mov rsp, r12
    rsp = v8324;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8339;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8352;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8365;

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
    r9 = v8474;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8554;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8670;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t327;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9120;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401726ea: mov rax, rcx
    rax = v9440;

    // 0x1401726ed: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x1401726f7: mov r9, rcx
    r9 = v9440;

    // 0x1401726fa: imul r9, r8
    r9 = t328;

    // 0x1401726fe: mov r10, r9
    r10 = v9557;

    // 0x140172701: shr r10, 0x20
    r10 = t329;

    // 0x140172705: mov rcx, r9
    rcx = v9557;

    // 0x140172708: shr rcx, 0x3c
    rcx = t330;

    // 0x14017270c: shr r10, cl
    r10 = t331;

    // 0x14017270f: xor r10, r9
    r10 = t332;

    // 0x140172712: imul r10, r8
    r10 = t333;

    // 0x140172716: xor r10, rax
    r10 = t334;

    // 0x140172719: mov bl, byte ptr [rdx + 8]
    rbx = t335;

    // 0x14017271c: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14017272f: imul rdx, r10
    rdx = t336;

    // 0x14017273d: xor rcx, rax
    rcx = t337;

    // 0x140172740: xor rcx, rdx
    rcx = t338;

    // 0x14017274d: imul rax, r10
    rax = t339;

    // 0x140172758: sub rdx, rax
    rdx = t340;

    // 0x14017275b: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t341;
    *(uint8_t*)0x7fff001fee4e = t342;
    *(uint8_t*)0x7fff001fee4d = t343;
    *(uint8_t*)0x7fff001fee4c = t344;
    *(uint8_t*)0x7fff001fee4b = t345;
    *(uint8_t*)0x7fff001fee4a = t346;
    *(uint8_t*)0x7fff001fee49 = t347;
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
    *(uint8_t*)0x7fff001fee77 = t348;
    *(uint8_t*)0x7fff001fee76 = t349;
    *(uint8_t*)0x7fff001fee75 = t350;
    *(uint8_t*)0x7fff001fee74 = t351;
    *(uint8_t*)0x7fff001fee73 = t352;
    *(uint8_t*)0x7fff001fee72 = t353;
    *(uint8_t*)0x7fff001fee71 = t354;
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
    *(uint8_t*)0x7fff001fee97 = t355;
    *(uint8_t*)0x7fff001fee96 = t356;
    *(uint8_t*)0x7fff001fee95 = t357;
    *(uint8_t*)0x7fff001fee94 = t358;
    *(uint8_t*)0x7fff001fee93 = t359;
    *(uint8_t*)0x7fff001fee92 = t360;
    *(uint8_t*)0x7fff001fee91 = t361;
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
    *(uint8_t*)0x7fff001feecf = t362;
    *(uint8_t*)0x7fff001feece = t363;
    *(uint8_t*)0x7fff001feecd = t364;
    *(uint8_t*)0x7fff001feecc = t365;
    *(uint8_t*)0x7fff001feecb = t366;
    *(uint8_t*)0x7fff001feeca = t367;
    *(uint8_t*)0x7fff001feec9 = t368;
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
    *(uint8_t*)0x7fff001fee27 = t369;
    *(uint8_t*)0x7fff001fee26 = t370;
    *(uint8_t*)0x7fff001fee25 = t371;
    *(uint8_t*)0x7fff001fee24 = t372;
    *(uint8_t*)0x7fff001fee23 = t373;
    *(uint8_t*)0x7fff001fee22 = t374;
    *(uint8_t*)0x7fff001fee21 = t375;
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
    *(uint8_t*)0x7fff001fef2f = t376;
    *(uint8_t*)0x7fff001fef2e = t377;
    *(uint8_t*)0x7fff001fef2d = t378;
    *(uint8_t*)0x7fff001fef2c = t379;
    *(uint8_t*)0x7fff001fef2b = t380;
    *(uint8_t*)0x7fff001fef2a = t381;
    *(uint8_t*)0x7fff001fef29 = t382;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t383;
    *(uint8_t*)0x7fff001fef3e = t384;
    *(uint8_t*)0x7fff001fef3d = t385;
    *(uint8_t*)0x7fff001fef3c = t386;
    *(uint8_t*)0x7fff001fef3b = t387;
    *(uint8_t*)0x7fff001fef3a = t388;
    *(uint8_t*)0x7fff001fef39 = t389;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t390;
    *(uint8_t*)0x7fff001fef46 = t391;
    *(uint8_t*)0x7fff001fef45 = t392;
    *(uint8_t*)0x7fff001fef44 = t393;
    *(uint8_t*)0x7fff001fef43 = t394;
    *(uint8_t*)0x7fff001fef42 = t395;
    *(uint8_t*)0x7fff001fef41 = t396;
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
    *(uint8_t*)0x7fff001fef67 = t397;
    *(uint8_t*)0x7fff001fef66 = t398;
    *(uint8_t*)0x7fff001fef65 = t399;
    *(uint8_t*)0x7fff001fef64 = t400;
    *(uint8_t*)0x7fff001fef63 = t401;
    *(uint8_t*)0x7fff001fef62 = t402;
    *(uint8_t*)0x7fff001fef61 = t403;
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
    *(uint8_t*)0x7fff001fef97 = t404;
    *(uint8_t*)0x7fff001fef96 = t405;
    *(uint8_t*)0x7fff001fef95 = t406;
    *(uint8_t*)0x7fff001fef94 = t407;
    *(uint8_t*)0x7fff001fef93 = t408;
    *(uint8_t*)0x7fff001fef92 = t409;
    *(uint8_t*)0x7fff001fef91 = t410;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t411;
    *(uint8_t*)0x7fff001fef9e = t412;
    *(uint8_t*)0x7fff001fef9d = t413;
    *(uint8_t*)0x7fff001fef9c = t414;
    *(uint8_t*)0x7fff001fef9b = t415;
    *(uint8_t*)0x7fff001fef9a = t416;
    *(uint8_t*)0x7fff001fef99 = t417;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t418;
    *(uint8_t*)0x7fff001fefb6 = t419;
    *(uint8_t*)0x7fff001fefb5 = t420;
    *(uint8_t*)0x7fff001fefb4 = t421;
    *(uint8_t*)0x7fff001fefb3 = t422;
    *(uint8_t*)0x7fff001fefb2 = t423;
    *(uint8_t*)0x7fff001fefb1 = t424;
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

    // 0x1403b641a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400836ba: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400836cb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14186e173: push rbp
    *(uint8_t*)0x7fff001fee37 = t397;
    *(uint8_t*)0x7fff001fee36 = t398;
    *(uint8_t*)0x7fff001fee35 = t399;
    *(uint8_t*)0x7fff001fee34 = t400;
    *(uint8_t*)0x7fff001fee33 = t401;
    *(uint8_t*)0x7fff001fee32 = t402;
    *(uint8_t*)0x7fff001fee31 = t403;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14186e19a: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = t425;
    *(uint8_t*)0x7fff001feca6 = t426;
    *(uint8_t*)0x7fff001feca5 = t427;
    *(uint8_t*)0x7fff001feca4 = t428;
    *(uint8_t*)0x7fff001feca3 = t429;
    *(uint8_t*)0x7fff001feca2 = t430;
    *(uint8_t*)0x7fff001feca1 = t431;
    *(uint64_t*)0x7fff001feca0 = v2792;

    // 0x14186e1c2: cmp r11, rax
    *(bytes<0>*)<sym> = 0x8ce657b36ad85c01;

    // 0x14186e1c9: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v2848;

    // 0x14186e1d9: cmp r11, rax
    *(bytes<0>*)<sym> = 0x8ce657b36ad85c02;

    // 0x14186e1f5: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t432;
    *(uint8_t*)0x7fff001fec9e = t433;
    *(uint8_t*)0x7fff001fec9d = t434;
    *(uint8_t*)0x7fff001fec9c = t435;
    *(uint8_t*)0x7fff001fec9b = t436;
    *(uint8_t*)0x7fff001fec9a = t437;
    *(uint8_t*)0x7fff001fec99 = t438;
    *(uint64_t*)0x7fff001fec98 = v2886;

    // 0x14186e221: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = t439;
    *(uint8_t*)0x7fff001fecae = t440;
    *(uint8_t*)0x7fff001fecad = t441;
    *(uint8_t*)0x7fff001fecac = t442;
    *(uint8_t*)0x7fff001fecab = t443;
    *(uint8_t*)0x7fff001fecaa = t444;
    *(uint8_t*)0x7fff001feca9 = t445;
    *(uint64_t*)0x7fff001feca8 = v2807;

    // 0x14186e230: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t446;
    *(uint8_t*)0x7fff001fedc6 = t447;
    *(uint8_t*)0x7fff001fedc5 = t448;
    *(uint8_t*)0x7fff001fedc4 = t449;
    *(uint8_t*)0x7fff001fedc3 = t450;
    *(uint8_t*)0x7fff001fedc2 = t451;
    *(uint8_t*)0x7fff001fedc1 = t452;
    *(uint64_t*)0x7fff001fedc0 = v2956;

    // 0x14186e242: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t453;
    *(uint8_t*)0x7fff001fece6 = t454;
    *(uint8_t*)0x7fff001fece5 = t455;
    *(uint8_t*)0x7fff001fece4 = t456;
    *(uint8_t*)0x7fff001fece3 = t457;
    *(uint8_t*)0x7fff001fece2 = t458;
    *(uint8_t*)0x7fff001fece1 = t459;
    *(uint64_t*)0x7fff001fece0 = v2971;

    // 0x14186e24d: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xa7;
    *(uint8_t*)0x7fff001fed46 = 0xbb;
    *(uint8_t*)0x7fff001fed45 = 0x4d;
    *(uint8_t*)0x7fff001fed44 = 0xaa;
    *(uint8_t*)0x7fff001fed43 = 0x69;
    *(uint8_t*)0x7fff001fed42 = 0xc6;
    *(uint8_t*)0x7fff001fed41 = 0x2a;
    *(uint64_t*)0x7fff001fed40 = v2986;

    // 0x14186e259: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t460;
    *(uint8_t*)0x7fff001fee16 = t461;
    *(uint8_t*)0x7fff001fee15 = t462;
    *(uint8_t*)0x7fff001fee14 = t463;
    *(uint8_t*)0x7fff001fee13 = t464;
    *(uint8_t*)0x7fff001fee12 = t465;
    *(uint8_t*)0x7fff001fee11 = t466;
    *(uint64_t*)0x7fff001fee10 = v2999;

    // 0x14186e262: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3012;

    // 0x14186e26b: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t467;
    *(uint8_t*)0x7fff001fed4e = t468;
    *(uint8_t*)0x7fff001fed4d = t469;
    *(uint8_t*)0x7fff001fed4c = t470;
    *(uint8_t*)0x7fff001fed4b = t471;
    *(uint8_t*)0x7fff001fed4a = t472;
    *(uint8_t*)0x7fff001fed49 = t473;
    *(uint64_t*)0x7fff001fed48 = v3025;

    // 0x14186e27a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3038;

    // 0x14186e28e: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t474;
    *(uint8_t*)0x7fff001fecce = t475;
    *(uint8_t*)0x7fff001feccd = t476;
    *(uint8_t*)0x7fff001feccc = t477;
    *(uint8_t*)0x7fff001feccb = t478;
    *(uint8_t*)0x7fff001fecca = t479;
    *(uint8_t*)0x7fff001fecc9 = t480;
    *(uint64_t*)0x7fff001fecc8 = v3053;

    // 0x14186e29d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3066;

    // 0x14186e2a9: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t481;
    *(uint8_t*)0x7fff001fedd6 = t482;
    *(uint8_t*)0x7fff001fedd5 = t483;
    *(uint8_t*)0x7fff001fedd4 = t484;
    *(uint8_t*)0x7fff001fedd3 = t485;
    *(uint8_t*)0x7fff001fedd2 = t486;
    *(uint8_t*)0x7fff001fedd1 = t487;
    *(uint64_t*)0x7fff001fedd0 = v3079;

    // 0x14186e2b5: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t488;
    *(uint8_t*)0x7fff001fecde = t489;
    *(uint8_t*)0x7fff001fecdd = t490;
    *(uint8_t*)0x7fff001fecdc = t491;
    *(uint8_t*)0x7fff001fecdb = t492;
    *(uint8_t*)0x7fff001fecda = t493;
    *(uint8_t*)0x7fff001fecd9 = t494;
    *(uint64_t*)0x7fff001fecd8 = v3092;

    // 0x14186e2c4: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t495;
    *(uint8_t*)0x7fff001fedee = t496;
    *(uint8_t*)0x7fff001feded = t497;
    *(uint8_t*)0x7fff001fedec = t498;
    *(uint8_t*)0x7fff001fedeb = t499;
    *(uint8_t*)0x7fff001fedea = t500;
    *(uint8_t*)0x7fff001fede9 = t501;
    *(uint64_t*)0x7fff001fede8 = v3105;

    // 0x14186e2d0: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3118;

    // 0x14186e2df: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3131;

    // 0x14186e2f8: mov qword ptr [rdi + rdx], rcx
    *(uint8_t*)0x7fff001fec77 = t453;
    *(uint8_t*)0x7fff001fec76 = t454;
    *(uint8_t*)0x7fff001fec75 = t455;
    *(uint8_t*)0x7fff001fec74 = t456;
    *(uint8_t*)0x7fff001fec73 = t457;
    *(uint8_t*)0x7fff001fec72 = t458;
    *(uint8_t*)0x7fff001fec71 = t459;
    *(uint64_t*)0x7fff001fec70 = v2971;

    // 0x14186e306: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0xaf;
    *(uint8_t*)0x7fff001fee1e = 0x40;
    *(uint8_t*)0x7fff001fee1d = 0xa1;
    *(uint8_t*)0x7fff001fee1c = 0xe3;
    *(uint8_t*)0x7fff001fee1b = 0x87;
    *(uint8_t*)0x7fff001fee1a = 0x84;
    *(uint8_t*)0x7fff001fee19 = 0x87;
    *(uint64_t*)0x7fff001fee18 = v2820;

    // 0x14186e310: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3051;

    // 0x14186e31a: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3192;

    // 0x14186e32e: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2880;

    // 0x14186e349: movdqu xmm0, xmmword ptr [rdi + rdx]
    *(bytes<0>*)<sym> = t502;

    // 0x14186e375: pshufd xmm1, xmm0, 0xee
    *(bytes<0>*)<sym> = t503;

    // 0x14186e382: and eax, esi
    *(bytes<0>*)<sym> = t504;

    // 0x14186e384: mov dword ptr [rbp - 0x38], eax
    *(uint8_t*)0x7fff001fedfb = t505;
    *(uint8_t*)0x7fff001fedfa = t506;
    *(uint8_t*)0x7fff001fedf9 = t507;
    *(uint32_t*)0x7fff001fedf8 = v3319;

    // 0x14186e38c: mov r14d, eax
    *(bytes<0>*)<sym> = t508;

    // 0x14186e38f: and r14d, esi
    *(bytes<0>*)<sym> = t509;

    // 0x14186e392: lea edx, [rax + rcx]
    *(bytes<0>*)<sym> = t510;

    // 0x14186e398: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t511;
    *(uint8_t*)0x7fff001fed56 = t512;
    *(uint8_t*)0x7fff001fed55 = t513;
    *(uint8_t*)0x7fff001fed54 = t514;
    *(uint8_t*)0x7fff001fed53 = t515;
    *(uint8_t*)0x7fff001fed52 = t516;
    *(uint8_t*)0x7fff001fed51 = t517;
    *(uint64_t*)0x7fff001fed50 = v3317;

    // 0x14186e39f: and edx, esi
    *(bytes<0>*)<sym> = t518;

    // 0x14186e3b4: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x14186e3bb: mov r12d, r10d
    *(bytes<0>*)<sym> = t519;

    // 0x14186e3be: and r12d, esi
    *(bytes<0>*)<sym> = t520;

    // 0x14186e3c5: mov ecx, r9d
    *(bytes<0>*)<sym> = t521;

    // 0x14186e3c8: and ecx, esi
    *(bytes<0>*)<sym> = t522;

    // 0x14186e3ca: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = t523;
    *(uint8_t*)0x7fff001fee02 = t524;
    *(uint8_t*)0x7fff001fee01 = t525;
    *(uint32_t*)0x7fff001fee00 = v3423;

    // 0x14186e3d0: cmp r14d, edx
    *(bytes<0>*)<sym> = t526;

    // 0x14186e3d7: lea r13d, [r15 + r9]
    *(bytes<0>*)<sym> = t527;

    // 0x14186e3db: add r10d, r13d
    *(bytes<0>*)<sym> = t528;

    // 0x14186e3ec: mov r10d, r11d
    *(bytes<0>*)<sym> = t529;

    // 0x14186e3ef: shl r10d, 0xa
    *(bytes<0>*)<sym> = t530;

    // 0x14186e3f3: or r10d, eax
    *(bytes<0>*)<sym> = t531;

    // 0x14186e3f6: and ecx, esi
    *(bytes<0>*)<sym> = t532;

    // 0x14186e40d: add r10d, esi
    *(bytes<0>*)<sym> = t533;

    // 0x14186e412: cmp r12d, ecx
    *(bytes<0>*)<sym> = t534;

    // 0x14186e41a: test r13d, 0x7ffffff
    *(bytes<0>*)<sym> = t535;

    // 0x14186e424: and ecx, r15d
    *(bytes<0>*)<sym> = t536;

    // 0x14186e427: or ecx, eax
    *(bytes<0>*)<sym> = t537;

    // 0x14186e429: add ecx, r10d
    *(bytes<0>*)<sym> = t538;

    // 0x14186e443: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t539;
    *(uint8_t*)0x7fff001fecbe = t540;
    *(uint8_t*)0x7fff001fecbd = t541;
    *(uint8_t*)0x7fff001fecbc = t542;
    *(uint8_t*)0x7fff001fecbb = t543;
    *(uint8_t*)0x7fff001fecba = t544;
    *(uint8_t*)0x7fff001fecb9 = t545;
    *(uint64_t*)0x7fff001fecb8 = v3620;

    // 0x14186e44a: lea edx, [r11 + r14]
    *(bytes<0>*)<sym> = t546;

    // 0x14186e453: and edx, ecx
    *(bytes<0>*)<sym> = t547;

    // 0x14186e458: cmp dword ptr [rbp - 0x38], edx
    *(bytes<0>*)<sym> = t548;

    // 0x14186e45f: add r8d, r11d
    *(bytes<0>*)<sym> = t549;

    // 0x14186e462: add r9d, r8d
    *(bytes<0>*)<sym> = t550;

    // 0x14186e46f: add edi, esi
    *(bytes<0>*)<sym> = t551;

    // 0x14186e471: and eax, ecx
    *(bytes<0>*)<sym> = t552;

    // 0x14186e475: cmp dword ptr [rbp - 0x30], eax
    *(bytes<0>*)<sym> = t553;

    // 0x14186e47d: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = t554;

    // 0x14186e487: and eax, r11d
    *(bytes<0>*)<sym> = t555;

    // 0x14186e48a: or eax, ecx
    *(bytes<0>*)<sym> = t556;

    // 0x14186e48c: add eax, edi
    *(bytes<0>*)<sym> = t557;

    // 0x14186e498: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t558;
    *(uint8_t*)0x7fff001fecb6 = t559;
    *(uint8_t*)0x7fff001fecb5 = t560;
    *(uint8_t*)0x7fff001fecb4 = t561;
    *(uint8_t*)0x7fff001fecb3 = t562;
    *(uint8_t*)0x7fff001fecb2 = t563;
    *(uint8_t*)0x7fff001fecb1 = t564;
    *(uint64_t*)0x7fff001fecb0 = v3793;

    // 0x14186e49f: movq xmm0, r10
    *(bytes<0>*)<sym> = t565;

    // 0x14186e4a4: movq xmm1, rdx
    *(bytes<0>*)<sym> = t566;

    // 0x14186e4a9: punpcklqdq xmm0, xmm1
    *(bytes<0>*)<sym> = t567;

    // 0x14186e4b7: movdqu xmmword ptr [rax + rbx], xmm0
    *(uint8_t*)0x7fff001fec7f = t558;
    *(uint8_t*)0x7fff001fec7e = t559;
    *(uint8_t*)0x7fff001fec7d = t560;
    *(uint8_t*)0x7fff001fec7c = t561;
    *(uint8_t*)0x7fff001fec7b = t562;
    *(uint8_t*)0x7fff001fec7a = t563;
    *(uint8_t*)0x7fff001fec79 = t564;
    *(uint8_t*)0x7fff001fec78 = t568;
    *(uint8_t*)0x7fff001fec77 = t569;
    *(uint8_t*)0x7fff001fec76 = t570;
    *(uint8_t*)0x7fff001fec75 = t571;
    *(uint8_t*)0x7fff001fec74 = t572;
    *(uint8_t*)0x7fff001fec73 = t573;
    *(uint8_t*)0x7fff001fec72 = t574;
    *(uint8_t*)0x7fff001fec71 = t575;
    *(uint128_t*)0x7fff001fec70 = v3817;

    // 0x14186e566: cmp r14, rax
    *(bytes<0>*)<sym> = 0x5d0f67aa10aa8f5c;

    // 0x14186e5f9: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4010;

    // 0x14186e60c: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfee963d0fb52ec06;

    // 0x14186e613: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4191;

    // 0x14186e641: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = 0xc3;
    *(uint8_t*)0x7fff001fecfe = 0x3e;
    *(uint8_t*)0x7fff001fecfd = 0xc1;
    *(uint8_t*)0x7fff001fecfc = 0xb6;
    *(uint8_t*)0x7fff001fecfb = 0xc5;
    *(uint8_t*)0x7fff001fecfa = 0xf4;
    *(uint8_t*)0x7fff001fecf9 = 0xe1;
    *(uint64_t*)0x7fff001fecf8 = v4262;

    // 0x14186e6b3: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x17;
    *(uint8_t*)0x7fff001fed09 = 0x26;
    *(uint64_t*)0x7fff001fed08 = v4388;

    // 0x14186e794: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = 0x63;
    *(uint8_t*)0x7fff001fecd6 = 0x3c;
    *(uint8_t*)0x7fff001fecd5 = 0x48;
    *(uint8_t*)0x7fff001fecd4 = 0x3b;
    *(uint8_t*)0x7fff001fecd3 = 0x73;
    *(uint8_t*)0x7fff001fecd2 = 0xbb;
    *(uint8_t*)0x7fff001fecd1 = 0xc9;
    *(uint64_t*)0x7fff001fecd0 = v4647;

    // 0x14186e7eb: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x40f08ccc94f16fd2;

    // 0x14186e7fc: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t576;
    *(uint8_t*)0x7fff001fed76 = t577;
    *(uint8_t*)0x7fff001fed75 = t578;
    *(uint8_t*)0x7fff001fed74 = t579;
    *(uint8_t*)0x7fff001fed73 = t580;
    *(uint8_t*)0x7fff001fed72 = t581;
    *(uint8_t*)0x7fff001fed71 = t582;
    *(uint64_t*)0x7fff001fed70 = v4768;

    // 0x14186e811: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t583;
    *(uint8_t*)0x7fff001fecee = t584;
    *(uint8_t*)0x7fff001feced = t585;
    *(uint8_t*)0x7fff001fecec = t586;
    *(uint8_t*)0x7fff001feceb = t587;
    *(uint8_t*)0x7fff001fecea = t588;
    *(uint8_t*)0x7fff001fece9 = t589;
    *(uint64_t*)0x7fff001fece8 = v4783;

    // 0x14186e85b: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4846;

    // 0x14186e8a2: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4938;

    // 0x14186e8c9: cmp r8, rcx
    *(bytes<0>*)<sym> = t590;

    // 0x14186e8d3: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4994;

    // 0x14186e916: cmp r9, rcx
    *(bytes<0>*)<sym> = t591;

    // 0x14186e91d: mov byte ptr [rbp - 7], r11b
    *(uint8_t*)0x7fff001fee29 = t592;
    *(uint8_t*)0x7fff001fee29 = t592;

    // 0x14186e931: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t593;
    *(uint8_t*)0x7fff001fed86 = t594;
    *(uint8_t*)0x7fff001fed85 = t595;
    *(uint8_t*)0x7fff001fed84 = t596;
    *(uint8_t*)0x7fff001fed83 = t597;
    *(uint8_t*)0x7fff001fed82 = t598;
    *(uint8_t*)0x7fff001fed81 = t599;
    *(uint64_t*)0x7fff001fed80 = v5013;

    // 0x14186e957: mov ebx, r10d
    *(bytes<0>*)<sym> = t600;

    // 0x14186e96f: cmp r9, rcx
    *(bytes<0>*)<sym> = t601;

    // 0x14186e976: mov r10d, esi
    *(bytes<0>*)<sym> = t602;

    // 0x14186e979: mov dword ptr [rbp - 0x80], esi
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = t603;
    *(uint32_t*)0x7fff001fedb0 = t602;

    // 0x14186e9ab: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t604;
    *(uint8_t*)0x7fff001fecf6 = t605;
    *(uint8_t*)0x7fff001fecf5 = t606;
    *(uint8_t*)0x7fff001fecf4 = t607;
    *(uint8_t*)0x7fff001fecf3 = t608;
    *(uint8_t*)0x7fff001fecf2 = t609;
    *(uint8_t*)0x7fff001fecf1 = t610;
    *(uint64_t*)0x7fff001fecf0 = v5253;

    // 0x14186e9c8: movzx ecx, bl
    *(bytes<0>*)<sym> = t611;
    *(bytes<0>*)<sym> = t612;

    // 0x14186e9cb: and ecx, r10d
    *(bytes<0>*)<sym> = t613;

    // 0x14186e9d1: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t614;
    *(uint8_t*)0x7fff001fee06 = t615;
    *(uint8_t*)0x7fff001fee05 = t616;
    *(uint8_t*)0x7fff001fee04 = t617;
    *(uint8_t*)0x7fff001fee03 = t618;
    *(uint8_t*)0x7fff001fee02 = t619;
    *(uint8_t*)0x7fff001fee01 = t620;
    *(uint64_t*)0x7fff001fee00 = v5304;

    // 0x14186ea54: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5461;

    // 0x14186ea6c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x51461532193351c4;

    // 0x14186ea73: mov byte ptr [rbp - 5], r13b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x14186eab3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x97e570e6dfe80217;

    // 0x14186eaba: mov byte ptr [rbp - 6], r15b
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x14186eaf7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6f358fa0575a8d17;

    // 0x14186eafd: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x14186ebac: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5857;

    // 0x14186ebd2: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5908;

    // 0x14186ebea: cmp r11, rcx
    *(bytes<0>*)<sym> = t621;

    // 0x14186ebf1: mov byte ptr [rbp - 3], r15b
    *(uint8_t*)0x7fff001fee2d = t622;
    *(uint8_t*)0x7fff001fee2d = t622;

    // 0x14186ec2e: cmp rbx, rcx
    *(bytes<0>*)<sym> = t623;

    // 0x14186ec35: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = t624;
    *(uint8_t*)0x7fff001fee2e = t624;

    // 0x14186ec72: cmp rbx, rcx
    *(bytes<0>*)<sym> = t625;

    // 0x14186ec79: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = t626;
    *(uint8_t*)0x7fff001fee2f = t626;

    // 0x14186ecac: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = t627;
    *(uint8_t*)0x7fff001fed16 = t628;
    *(uint8_t*)0x7fff001fed15 = t629;
    *(uint8_t*)0x7fff001fed14 = t630;
    *(uint8_t*)0x7fff001fed13 = t631;
    *(uint8_t*)0x7fff001fed12 = t632;
    *(uint8_t*)0x7fff001fed11 = t633;
    *(uint64_t*)0x7fff001fed10 = v6147;

    // 0x14186ece6: mov ecx, r12d
    *(bytes<0>*)<sym> = t634;

    // 0x14186ecef: movzx ecx, cl
    *(bytes<0>*)<sym> = t635;
    *(bytes<0>*)<sym> = t636;

    // 0x14186ecf5: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6256;

    // 0x14186ed03: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t637;
    *(uint8_t*)0x7fff001fed6e = t638;
    *(uint8_t*)0x7fff001fed6d = t639;
    *(uint8_t*)0x7fff001fed6c = t640;
    *(uint8_t*)0x7fff001fed6b = t641;
    *(uint8_t*)0x7fff001fed6a = t642;
    *(uint8_t*)0x7fff001fed69 = t643;
    *(uint64_t*)0x7fff001fed68 = v6278;

    // 0x14186ed87: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6447;

    // 0x14186ed8e: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t644;
    *(uint8_t*)0x7fff001fed3e = t645;
    *(uint8_t*)0x7fff001fed3d = t646;
    *(uint8_t*)0x7fff001fed3c = t647;
    *(uint8_t*)0x7fff001fed3b = t648;
    *(uint8_t*)0x7fff001fed3a = t649;
    *(uint8_t*)0x7fff001fed39 = t650;
    *(uint64_t*)0x7fff001fed38 = v6462;

    // 0x14186edae: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6511;

    // 0x14186edc8: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6549;

    // 0x14186edd2: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6395;

    // 0x14186ede4: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x1;
    *(uint8_t*)0x7fff001fedaa = 0x8c;
    *(uint8_t*)0x7fff001feda9 = 0x87;
    *(uint64_t*)0x7fff001feda8 = v6599;

    // 0x14186edf2: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0xfe73785e;

    // 0x14186edfb: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6647;

    // 0x14186ee04: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14186ee38: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6717;

    // 0x14186ee49: cmp r12, r15
    *(bytes<0>*)<sym> = v6351;

    // 0x14186ee5b: cmp rcx, r15
    *(bytes<0>*)<sym> = v6713;

    // 0x14186ee6d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6832;

    // 0x14186ee99: mov dword ptr [rbp - 0x7c], r14d
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x14186eec2: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14186eed0: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14186eee1: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0xde41cb;

    // 0x14186ef10: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x1;
    *(uint8_t*)0x7fff001fedde = 0xf8;
    *(uint8_t*)0x7fff001feddd = 0x6;
    *(uint8_t*)0x7fff001feddc = 0xf2;
    *(uint8_t*)0x7fff001feddb = 0xe;
    *(uint8_t*)0x7fff001fedda = 0x5e;
    *(uint8_t*)0x7fff001fedd9 = 0x32;
    *(uint64_t*)0x7fff001fedd8 = v7102;

    // 0x14186ef82: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7242;

    // 0x14186ef8d: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7266;

    // 0x14186ef98: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t651;
    *(uint8_t*)0x7fff001fede6 = t652;
    *(uint8_t*)0x7fff001fede5 = t653;
    *(uint8_t*)0x7fff001fede4 = t654;
    *(uint8_t*)0x7fff001fede3 = t655;
    *(uint8_t*)0x7fff001fede2 = t656;
    *(uint8_t*)0x7fff001fede1 = t657;
    *(uint64_t*)0x7fff001fede0 = v7288;

    // 0x14186efff: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7390;

    // 0x14186f023: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t658;
    *(uint8_t*)0x7fff001fedbe = t659;
    *(uint8_t*)0x7fff001fedbd = t660;
    *(uint8_t*)0x7fff001fedbc = t661;
    *(uint8_t*)0x7fff001fedbb = t662;
    *(uint8_t*)0x7fff001fedba = t663;
    *(uint8_t*)0x7fff001fedb9 = t664;
    *(uint64_t*)0x7fff001fedb8 = v7458;

    // 0x14186f047: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t665;
    *(uint8_t*)0x7fff001fedee = t666;
    *(uint8_t*)0x7fff001feded = t667;
    *(uint8_t*)0x7fff001fedec = t668;
    *(uint8_t*)0x7fff001fedeb = t669;
    *(uint8_t*)0x7fff001fedea = t670;
    *(uint8_t*)0x7fff001fede9 = t671;
    *(uint64_t*)0x7fff001fede8 = v7538;

    // 0x14186f052: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t672;
    *(uint8_t*)0x7fff001fedc6 = t673;
    *(uint8_t*)0x7fff001fedc5 = t674;
    *(uint8_t*)0x7fff001fedc4 = t675;
    *(uint8_t*)0x7fff001fedc3 = t676;
    *(uint8_t*)0x7fff001fedc2 = t677;
    *(uint8_t*)0x7fff001fedc1 = t678;
    *(uint64_t*)0x7fff001fedc0 = v7560;

    // 0x14186f05d: mov eax, edi
    *(bytes<0>*)<sym> = t679;

    // 0x14186f066: or eax, esi
    *(bytes<0>*)<sym> = t680;

    // 0x14186f068: lea ecx, [rdi + rsi]
    *(bytes<0>*)<sym> = t681;

    // 0x14186f06d: sub ecx, eax
    *(bytes<0>*)<sym> = t682;

    // 0x14186f06f: mov eax, esi
    *(bytes<0>*)<sym> = t683;

    // 0x14186f076: and eax, ebx
    *(bytes<0>*)<sym> = t684;

    // 0x14186f078: and edx, ebx
    *(bytes<0>*)<sym> = t685;

    // 0x14186f07a: and ecx, ebx
    *(bytes<0>*)<sym> = t686;

    // 0x14186f090: mov r13d, r8d
    *(bytes<0>*)<sym> = t687;

    // 0x14186f093: and r13d, r12d
    *(bytes<0>*)<sym> = t688;

    // 0x14186f096: lea ebx, [r10 + r8]
    *(bytes<0>*)<sym> = t689;

    // 0x14186f09a: or r8d, r10d
    *(bytes<0>*)<sym> = t690;

    // 0x14186f0a0: cmp eax, edx
    *(bytes<0>*)<sym> = t691;

    // 0x14186f0a9: cmp ecx, edx
    *(bytes<0>*)<sym> = t692;

    // 0x14186f0af: add ebx, r11d
    *(bytes<0>*)<sym> = t693;

    // 0x14186f0b4: and eax, r12d
    *(bytes<0>*)<sym> = t694;

    // 0x14186f0b7: sub ebx, r8d
    *(bytes<0>*)<sym> = t695;

    // 0x14186f0ba: sub ebx, r9d
    *(bytes<0>*)<sym> = t696;

    // 0x14186f0bd: and r12d, ebx
    *(bytes<0>*)<sym> = t697;

    // 0x14186f0cf: mov edx, edi
    *(bytes<0>*)<sym> = t698;

    // 0x14186f0d1: or edx, esi
    *(bytes<0>*)<sym> = t699;

    // 0x14186f0d5: cmp r13d, eax
    *(bytes<0>*)<sym> = t700;

    // 0x14186f0f3: mov qword ptr [r13 + r15], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x17;
    *(uint8_t*)0x7fff001ff009 = 0x26;
    *(uint64_t*)0x7fff001ff008 = v7818;

    // 0x14186f0f8: add r10d, r11d
    *(bytes<0>*)<sym> = t701;

    // 0x14186f0fe: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = t702;

    // 0x14186f109: and r13d, r11d
    *(bytes<0>*)<sym> = t703;

    // 0x14186f10c: or r13d, ebx
    *(bytes<0>*)<sym> = t704;

    // 0x14186f111: cmp r12d, eax
    *(bytes<0>*)<sym> = t705;

    // 0x14186f117: add r8d, r9d
    *(bytes<0>*)<sym> = t706;

    // 0x14186f11a: neg r8d
    *(bytes<0>*)<sym> = t707;

    // 0x14186f11f: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = t708;

    // 0x14186f129: and eax, r9d
    *(bytes<0>*)<sym> = t709;

    // 0x14186f12c: or eax, ebx
    *(bytes<0>*)<sym> = t710;

    // 0x14186f12e: add eax, edx
    *(bytes<0>*)<sym> = t711;

    // 0x14186f130: add edi, esi
    *(bytes<0>*)<sym> = t712;

    // 0x14186f132: add edi, r13d
    *(bytes<0>*)<sym> = t713;

    // 0x14186f135: sub edi, eax
    *(bytes<0>*)<sym> = t714;

    // 0x14186f199: cmp eax, edx
    *(bytes<0>*)<sym> = 0xff8c87a2;

    // 0x14186f1ae: cmp esi, eax
    *(bytes<0>*)<sym> = 0x1;

    // 0x14186f1e8: test eax, eax
    *(bytes<0>*)<sym> = 0x4d;

    // 0x14186f1f0: cmp r11d, 0x1ffffb5
    *(bytes<0>*)<sym> = 0xfe00004c;

    // 0x14186f207: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x1ffffb4;

    // 0x14186f216: cmp r14d, edx
    *(bytes<0>*)<sym> = 0xffffffb4;

    // 0x14186f227: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t715;
    *(uint8_t*)0x7fff001fee46 = t716;
    *(uint8_t*)0x7fff001fee45 = t717;
    *(uint8_t*)0x7fff001fee44 = t718;
    *(uint8_t*)0x7fff001fee43 = t719;
    *(uint8_t*)0x7fff001fee42 = t720;
    *(uint8_t*)0x7fff001fee41 = t721;
    *(uint64_t*)0x7fff001fee40 = v8326;

    // 0x14186f22f: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t722;
    *(uint8_t*)0x7fff001fee4e = t723;
    *(uint8_t*)0x7fff001fee4d = t724;
    *(uint8_t*)0x7fff001fee4c = t725;
    *(uint8_t*)0x7fff001fee4b = t726;
    *(uint8_t*)0x7fff001fee4a = t727;
    *(uint8_t*)0x7fff001fee49 = t728;
    *(uint64_t*)0x7fff001fee48 = v8339;

    // 0x14186f238: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t729;
    *(uint8_t*)0x7fff001fee76 = t730;
    *(uint8_t*)0x7fff001fee75 = t731;
    *(uint8_t*)0x7fff001fee74 = t732;
    *(uint8_t*)0x7fff001fee73 = t733;
    *(uint8_t*)0x7fff001fee72 = t734;
    *(uint8_t*)0x7fff001fee71 = t735;
    *(uint64_t*)0x7fff001fee70 = v8352;

    // 0x14186f241: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t736;
    *(uint8_t*)0x7fff001fee96 = t737;
    *(uint8_t*)0x7fff001fee95 = t738;
    *(uint8_t*)0x7fff001fee94 = t739;
    *(uint8_t*)0x7fff001fee93 = t740;
    *(uint8_t*)0x7fff001fee92 = t741;
    *(uint8_t*)0x7fff001fee91 = t742;
    *(uint64_t*)0x7fff001fee90 = v8365;

    // 0x14186f28f: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t743;
    *(uint8_t*)0x7fff001fef2e = t744;
    *(uint8_t*)0x7fff001fef2d = t745;
    *(uint8_t*)0x7fff001fef2c = t746;
    *(uint8_t*)0x7fff001fef2b = t747;
    *(uint8_t*)0x7fff001fef2a = t748;
    *(uint8_t*)0x7fff001fef29 = t749;
    *(uint64_t*)0x7fff001fef28 = v8474;

    // 0x14186f2d9: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t750;
    *(uint8_t*)0x7fff001fef36 = t751;
    *(uint8_t*)0x7fff001fef35 = t752;
    *(uint8_t*)0x7fff001fef34 = t753;
    *(uint8_t*)0x7fff001fef33 = t754;
    *(uint8_t*)0x7fff001fef32 = t755;
    *(uint8_t*)0x7fff001fef31 = t756;
    *(uint64_t*)0x7fff001fef30 = v8554;

    // 0x14186f34b: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t757;
    *(uint8_t*)0x7fff001fef9e = t758;
    *(uint8_t*)0x7fff001fef9d = t759;
    *(uint8_t*)0x7fff001fef9c = t760;
    *(uint8_t*)0x7fff001fef9b = t761;
    *(uint8_t*)0x7fff001fef9a = t762;
    *(uint8_t*)0x7fff001fef99 = t763;
    *(uint64_t*)0x7fff001fef98 = v8670;

    // 0x14186f368: movzx eax, al
    *(bytes<0>*)<sym> = t764;
    *(bytes<0>*)<sym> = t765;

    // 0x14186f36d: mov ecx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t602;

    // 0x14186f379: movzx ecx, cl
    *(bytes<0>*)<sym> = t766;
    *(bytes<0>*)<sym> = t767;

    // 0x14186f383: and r8d, ecx
    *(bytes<0>*)<sym> = t768;

    // 0x14186f38f: mov ebx, ecx
    *(bytes<0>*)<sym> = t769;

    // 0x14186f3e9: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t770;
    *(uint8_t*)0x7fff001fefa6 = t771;
    *(uint8_t*)0x7fff001fefa5 = t772;
    *(uint8_t*)0x7fff001fefa4 = t773;
    *(uint8_t*)0x7fff001fefa3 = t774;
    *(uint8_t*)0x7fff001fefa2 = t775;
    *(uint8_t*)0x7fff001fefa1 = t776;
    *(uint64_t*)0x7fff001fefa0 = v8884;

    // 0x14186f3f1: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t777;
    *(uint8_t*)0x7fff001fefae = t778;
    *(uint8_t*)0x7fff001fefad = t779;
    *(uint8_t*)0x7fff001fefac = t780;
    *(uint8_t*)0x7fff001fefab = t781;
    *(uint8_t*)0x7fff001fefaa = t782;
    *(uint8_t*)0x7fff001fefa9 = t783;
    *(uint64_t*)0x7fff001fefa8 = v8892;

    // 0x14186f4b0: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t784;
    *(uint8_t*)0x7fff001fefb6 = t785;
    *(uint8_t*)0x7fff001fefb5 = t786;
    *(uint8_t*)0x7fff001fefb4 = t787;
    *(uint8_t*)0x7fff001fefb3 = t788;
    *(uint8_t*)0x7fff001fefb2 = t789;
    *(uint8_t*)0x7fff001fefb1 = t790;
    *(uint64_t*)0x7fff001fefb0 = v9120;

    // 0x14186f4ee: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t791;
    *(uint8_t*)0x7fff001fefde = t792;
    *(uint8_t*)0x7fff001fefdd = t793;
    *(uint8_t*)0x7fff001fefdc = t794;
    *(uint8_t*)0x7fff001fefdb = t795;
    *(uint8_t*)0x7fff001fefda = t796;
    *(uint8_t*)0x7fff001fefd9 = t797;
    *(uint64_t*)0x7fff001fefd8 = v9182;

    // 0x14186f568: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x53;
    *(uint8_t*)0x7fff001fefe6 = 0x7e;
    *(uint8_t*)0x7fff001fefe5 = 0xe9;
    *(uint8_t*)0x7fff001fefe4 = 0x7e;
    *(uint8_t*)0x7fff001fefe3 = 0xb6;
    *(uint8_t*)0x7fff001fefe2 = 0xaf;
    *(uint8_t*)0x7fff001fefe1 = 0x83;
    *(uint64_t*)0x7fff001fefe0 = v9301;

    // 0x1403b1fcb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x1f;
    *(uint64_t*)0x7fff001fee38 = 0x1403b1fd0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t798;

    // 0x1403b1fd8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x1f;
    *(uint64_t*)0x7fff001feff8 = 0x1403b1fdc;

    // 0x1401726e4: push rsi
    *(uint8_t*)0x7fff001feff7 = t799;
    *(uint8_t*)0x7fff001feff6 = t800;
    *(uint8_t*)0x7fff001feff5 = t801;
    *(uint8_t*)0x7fff001feff4 = t802;
    *(uint8_t*)0x7fff001feff3 = t803;
    *(uint8_t*)0x7fff001feff2 = t804;
    *(uint8_t*)0x7fff001feff1 = t805;
    *(uint64_t*)0x7fff001feff0 = v9460;

    // 0x1401726e5: push rbx
    *(uint8_t*)0x7fff001fefef = t806;
    *(uint8_t*)0x7fff001fefee = t807;
    *(uint8_t*)0x7fff001fefed = t808;
    *(uint8_t*)0x7fff001fefec = t809;
    *(uint8_t*)0x7fff001fefeb = t810;
    *(uint8_t*)0x7fff001fefea = t811;
    *(uint8_t*)0x7fff001fefe9 = t812;
    *(uint64_t*)0x7fff001fefe8 = v9490;

    // 0x14017275b: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x17;
    *(uint8_t*)0x7fff001fefb9 = 0x27;
    *(uint64_t*)0x7fff001fefb8 = 0x14017275d;

    // 0x669f85d2da67e815: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0x669f85d2da67e817: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x669f85d2da67e819: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x669f85d2da67e81b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x669f85d2da67e81d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x669f85d2da67e81f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x669f85d2da67e821: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x669f85d2da67e823: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x669f85d2da67e825: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x669f85d2da67e827: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x669f85d2da67e829: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x669f85d2da67e82b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x669f85d2da67e82d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x669f85d2da67e82f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x669f85d2da67e831: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x669f85d2da67e833: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x669f85d2da67e835: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x669f85d2da67e837: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x669f85d2da67e839: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x669f85d2da67e83b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x669f85d2da67e83d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0x669f85d2da67e83f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x669f85d2da67e841: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x669f85d2da67e843: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x669f85d2da67e845: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x669f85d2da67e847: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x669f85d2da67e849: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x669f85d2da67e84b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x669f85d2da67e84d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x669f85d2da67e84f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x669f85d2da67e851: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x669f85d2da67e853: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x669f85d2da67e855: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0x669f85d2da67e857: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0x669f85d2da67e859: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0x669f85d2da67e85b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0x669f85d2da67e85d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0x669f85d2da67e85f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x669f85d2da67e861: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x669f85d2da67e863: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x669f85d2da67e865: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x669f85d2da67e867: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x669f85d2da67e869: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;
```
