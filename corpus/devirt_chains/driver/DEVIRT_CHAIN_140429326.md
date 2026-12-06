# Devirtualized pseudocode — chain driver_140429326

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140429326` |
| seed | `0xfc4eb1e895bf9de4` |
| insns_emulated | `4000` |
| expected_insns | `2128` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd253ec` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2023 |
| raw mem_writes | 5276 |
| stmts after lifting | 7299 |
| constant-only writes before fold | 5962 |
| constant-only writes after fold  | 5962 |
| byte-stores coalesced | 173 |
| stmts killed by DCE | 5182 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd253ee
```

## CSE common sub-expressions

```
    t1 = (v3119 + v3072)
    t2 = -(v3139)
    t3 = (v3141 + v2782)
    t4 = (v3149 + 0xfffffffffffffef8)
    t5 = (v3199 + v3151)
    t6 = (v3072 - v3503)
    t7 = (v3511 + v3119)
    t8 = (v3527 + v3519)
    t9 = (v3529 + v3546)
   t10 = (v3562 - v3503)
   t11 = (v3564 - v3558)
   t12 = (v3580 + v3572)
   t13 = (v3558 + v3503)
   t14 = (v5599 ^ v5595)
   t15 = (v5601 * v5595)
   t16 = (v5612 >> 0x3c)
   t17 = (v5621 >> 0x20)
   t18 = (v5623 >> (zext<64>(extract<7:0>(v5614)) & 0x3f))
   t19 = (v5630 ^ v5608)
   t20 = (v5646 ^ v5644)
   t21 = (v5648 * v5644)
   t22 = (v5659 >> 0x3c)
   t23 = (v5668 >> 0x20)
   t24 = (v5670 >> (zext<64>(extract<7:0>(v5661)) & 0x3f))
   t25 = (v5637 * v5595)
   t26 = (v5677 ^ v5655)
   t27 = (v5688 * v5644)
   t28 = (v5695 ^ v5684)
   t29 = (v5708 ^ v5706)
   t30 = (v5710 * v5706)
   t31 = (v5721 >> 0x3c)
   t32 = (v5730 >> 0x20)
   t33 = (v5732 >> (zext<64>(extract<7:0>(v5723)) & 0x3f))
   t34 = (v5746 ^ v5699)
   t35 = (v5739 ^ v5717)
   t36 = (v5755 * v5706)
   t37 = (v5762 ^ v5684)
   t38 = (v5773 ^ v5766)
   t39 = (v5782 | v5748)
   t40 = concat(0x65f1258c2ad194, ((v5872 == 1) ? 0x1 : 0x0))
   t41 = (v5889 ^ v5887)
   t42 = (v5891 * v5887)
   t43 = (v5902 >> 0x3c)
   t44 = (v5911 >> 0x20)
   t45 = (v5913 >> (zext<64>(extract<7:0>(v5904)) & 0x3f))
   t46 = (v5920 ^ v5898)
   t47 = (v5927 * v5887)
   t48 = (v5934 ^ v5684)
   t49 = (v5952 ^ v5945)
   t50 = concat(0x0, ((v5966 == 1) ? 0x1 : 0x0))
   t51 = (v5983 ^ v5981)
   t52 = (v5985 * v5981)
   t53 = (v5996 >> 0x3c)
   t54 = (v6005 >> 0x20)
   t55 = (v6007 >> (zext<64>(extract<7:0>(v5998)) & 0x3f))
   t56 = (v6014 ^ v5992)
   t57 = (v6041 * v5981)
   t58 = (v6048 ^ v5684)
   t59 = (v6070 - v5567)
   t60 = (v6096 + v6088)
   t61 = zext<?>(v6127)
   t62 = zext<?>(v6136)
   t63 = zext<?>(v6139)
   t64 = zext<?>(v6148)
   t65 = (v6176 >> 0x1d)
   t66 = concat(0x0, (((~(v6194) & ~(v6198)) == 1) ? 0x1 : 0x0))
   t67 = concat(0x0, ((v6214 == 0) ? 0x1 : 0x0))
   t68 = zext<?>(v6218)
   t69 = zext<?>(v6227)
   t70 = zext<?>(v6230)
   t71 = zext<?>(v6247)
   t72 = (v6239 << 0x1d)
   t73 = (v6149 | v6255)
   t74 = zext<?>(v6269)
   t75 = (v6125 >> 0x3a)
   t76 = concat(0x0, (((~(v6294) & ~(v6298)) == 1) ? 0x1 : 0x0))
   t77 = concat(extract<63:8>(v6231), ((v6307 == 1) ? 0x1 : 0x0))
   t78 = concat(0x0, ((((~(v6194) & ~(v6198)) == 1) ? 0x1 : 0x0) & ((v6307 == 1) ? 0x1 : 0x0)))
   t79 = concat(0x0, (((((~(v6194) & ~(v6198)) == 1) ? 0x1 : 0x0) & ((v6307 == 1) ? 0x1 : 0x0)) | (((~(v6294) & ~(v6298)) == 1) ? 0x1 : 0x0)))
   t80 = concat(extract<63:8>(v6231), ((v6330 == 0) ? 0x1 : 0x0))
   t81 = concat(extract<63:8>(v6270), ((v6330 == 1) ? 0x1 : 0x0))
   t82 = concat(0x0, (((v6214 == 0) ? 0x1 : 0x0) & ((v6330 == 1) ? 0x1 : 0x0)))
   t83 = concat(0x0, ((((v6214 == 0) ? 0x1 : 0x0) & ((v6330 == 1) ? 0x1 : 0x0)) | ((v6330 == 0) ? 0x1 : 0x0)))
   t84 = concat(0x0, (((((v6214 == 0) ? 0x1 : 0x0) & ((v6330 == 1) ? 0x1 : 0x0)) | ((v6330 == 0) ? 0x1 : 0x0)) + extract<7:0>(v6285)))
   t85 = concat(0x0, -((((((v6214 == 0) ? 0x1 : 0x0) & ((v6330 == 1) ? 0x1 : 0x0)) | ((v6330 == 0) ? 0x1 : 0x0)) + extract<7:0>(v6285))))
   t86 = concat(0x0, (-((((((v6214 == 0) ? 0x1 : 0x0) & ((v6330 == 1) ? 0x1 : 0x0)) | ((v6330 == 0) ? 0x1 : 0x0)) + extract<7:0>(v6285))) + (((((~(v6194) & ~(v6198)) == 1) ? 0x1 : 0x0) & ((v6307 == 1) ? 0x1 : 0x0)) | (((~(v6294) & ~(v6298)) == 1) ? 0x1 : 0x0))))
   t87 = (v6262 & v4540)
   t88 = zext<?>(v6382)
   t89 = (v6383 << 0x3a)
   t90 = (v6374 | v6385)
   t91 = (v6401 ^ v6399)
   t92 = (v6403 * v6399)
   t93 = (v6414 >> 0x3c)
   t94 = (v6423 >> 0x20)
   t95 = (v6425 >> (zext<64>(extract<7:0>(v6416)) & 0x3f))
   t96 = (v6432 ^ v6410)
   t97 = (v6456 * v6399)
   t98 = (v6469 ^ v6467)
   t99 = (v6471 * v6467)
  t100 = (v6482 >> 0x3c)
  t101 = (v6491 >> 0x20)
  t102 = (v6493 >> (zext<64>(extract<7:0>(v6484)) & 0x3f))
  t103 = (v6500 ^ v6478)
  t104 = (v6507 * v6467)
  t105 = (v6514 ^ v6463)
  t106 = (v6525 ^ v6518)
  t107 = (v6536 ^ v6534)
  t108 = (v6538 * v6534)
  t109 = (v6549 >> 0x3c)
  t110 = (v6558 >> 0x20)
  t111 = (v6560 >> (zext<64>(extract<7:0>(v6551)) & 0x3f))
  t112 = (v6567 ^ v6545)
  t113 = (v6574 * v6534)
  t114 = (v6581 ^ v6463)
  t115 = (v6592 ^ v6585)
  t116 = (v6594 | v6527)
  t117 = concat(extract<63:8>(v6527), ((v6606 == 1) ? 0x1 : 0x0))
  t118 = concat(extract<63:8>(v6527), 0x0)
  t119 = (v6619 ^ v6617)
  t120 = (v6621 * v6617)
  t121 = (v6632 >> 0x3c)
  t122 = (v6641 >> 0x20)
  t123 = (v6643 >> (zext<64>(extract<7:0>(v6634)) & 0x3f))
  t124 = (v6650 ^ v6628)
  t125 = (v6657 * v6617)
  t126 = (v6664 ^ v6463)
  t127 = concat(0x0, ((v6690 == 1) ? 0x1 : 0x0))
  t128 = (v6392 ^ v6703)
  t129 = (v6705 * v6703)
  t130 = (v6716 >> 0x3c)
  t131 = (v6725 >> 0x20)
  t132 = (v6727 >> (zext<64>(extract<7:0>(v6718)) & 0x3f))
  t133 = (v6734 ^ v6712)
  t134 = (v6741 * v6703)
  t135 = (v6748 ^ v6463)
  t136 = (v6759 - v5814)
  t137 = (v6785 + v6777)
  t138 = (v6888 * v6890)
  t139 = (v6919 - v6915)
  t140 = (v6896 - v6915)
  t141 = (v7231 | v5867)
  t142 = concat(0x7fff001fee, ((v7238 == 0) ? 0x1 : 0x0))
  t143 = concat(0x7fff001fee, (((v7238 == 0) ? 0x1 : 0x0) | 0x1))
  t144 = concat(0x0, (0xcb & (((v7238 == 0) ? 0x1 : 0x0) | 0x1)))
  t145 = zext<?>(v7318)
  t146 = zext<?>(v7321)
  t147 = (v7329 * v7223)
  t148 = (v7418 & 0xffffffffffffff00)
  t149 = (v7427 | v7420)
  t150 = (v7394 - v7429)
  t151 = (v7444 + v7436)
  t152 = (v7416 - v7429)
  t153 = (v7456 + v7429)
  t154 = (v7460 - v7456)
  t155 = (v7494 + v7468)
  t156 = (v7575 - v7567)
  t157 = (v7585 + v7577)
  t158 = (v7687 + v6752)
  t159 = (v7950 + v7933)
  t160 = (v8013 - v8003)
  t161 = (v8025 + v8017)
  t162 = zext<?>(v8777)
  t163 = concat(extract<63:8>(v8778), (extract<7:0>(v8777) ^ 0x1))
  t164 = concat(0x0, (extract<7:0>(v8777) ^ 0x1))
  t165 = concat(0xfea760, (0x70 | (extract<7:0>(v8777) ^ 0x1)))
  t166 = concat(0x0, ((extract<7:0>(v8777) ^ 0x1) & 0x1))
  t167 = concat(0x0, (zext<16>(((extract<7:0>(v8777) ^ 0x1) & 0x1)) * 0xb5))
  t168 = zext<?>(v8846)
  t169 = concat(0xfea760, ((0x70 | (extract<7:0>(v8777) ^ 0x1)) & 0x1))
  t170 = zext<?>(v8856)
  t171 = concat(extract<63:16>(v8857), (zext<16>(((0x70 | (extract<7:0>(v8777) ^ 0x1)) & 0x1)) * 0xb5))
  t172 = (v8872 - v8766)
  t173 = (v8874 + v8865)
  t174 = (v8890 + v8882)
  t175 = concat(0x6aca9ccd2e1cf4, extract<7:0>((zext<16>(((extract<7:0>(v8777) ^ 0x1) & 0x1)) * 0xb5)))
  t176 = concat(extract<63:8>(v8859), (extract<7:0>((zext<16>(((0x70 | (extract<7:0>(v8777) ^ 0x1)) & 0x1)) * 0xb5)) - extract<7:0>((zext<16>(((extract<7:0>(v8777) ^ 0x1) & 0x1)) * 0xb5))))
  t177 = concat(extract<63:16>(v8857), zext<16>((extract<7:0>((zext<16>(((0x70 | (extract<7:0>(v8777) ^ 0x1)) & 0x1)) * 0xb5)) - extract<7:0>((zext<16>(((extract<7:0>(v8777) ^ 0x1) & 0x1)) * 0xb5)))))
  t178 = concat(extract<63:8>(v8930), ((extract<7:0>((zext<16>(((0x70 | (extract<7:0>(v8777) ^ 0x1)) & 0x1)) * 0xb5)) - extract<7:0>((zext<16>(((extract<7:0>(v8777) ^ 0x1) & 0x1)) * 0xb5))) + extract<7:0>((zext<16>(((extract<7:0>(v8777) ^ 0x1) & 0x1)) * 0xb5))))
  t179 = (v8512 - v8959)
  t180 = (v8961 + v8952)
  t181 = (v8969 - v8979)
  t182 = (v8994 + v8986)
  t183 = extract<63:56>(v2048)
  t184 = extract<55:48>(v2048)
  t185 = extract<47:40>(v2048)
  t186 = extract<39:32>(v2048)
  t187 = extract<31:24>(v2048)
  t188 = extract<23:16>(v2048)
  t189 = extract<15:8>(v2048)
  t190 = extract<63:56>(v2050)
  t191 = extract<55:48>(v2050)
  t192 = extract<47:40>(v2050)
  t193 = extract<39:32>(v2050)
  t194 = extract<31:24>(v2050)
  t195 = extract<23:16>(v2050)
  t196 = extract<15:8>(v2050)
  t197 = extract<63:56>(v2054)
  t198 = extract<55:48>(v2054)
  t199 = extract<47:40>(v2054)
  t200 = extract<39:32>(v2054)
  t201 = extract<31:24>(v2054)
  t202 = extract<23:16>(v2054)
  t203 = extract<15:8>(v2054)
  t204 = extract<63:56>(v2058)
  t205 = extract<55:48>(v2058)
  t206 = extract<47:40>(v2058)
  t207 = extract<39:32>(v2058)
  t208 = extract<31:24>(v2058)
  t209 = extract<23:16>(v2058)
  t210 = extract<15:8>(v2058)
  t211 = extract<63:56>(v2056)
  t212 = extract<55:48>(v2056)
  t213 = extract<47:40>(v2056)
  t214 = extract<39:32>(v2056)
  t215 = extract<31:24>(v2056)
  t216 = extract<23:16>(v2056)
  t217 = extract<15:8>(v2056)
  t218 = extract<63:56>(v2051)
  t219 = extract<55:48>(v2051)
  t220 = extract<47:40>(v2051)
  t221 = extract<39:32>(v2051)
  t222 = extract<31:24>(v2051)
  t223 = extract<23:16>(v2051)
  t224 = extract<15:8>(v2051)
  t225 = extract<63:56>(v2053)
  t226 = extract<55:48>(v2053)
  t227 = extract<47:40>(v2053)
  t228 = extract<39:32>(v2053)
  t229 = extract<31:24>(v2053)
  t230 = extract<23:16>(v2053)
  t231 = extract<15:8>(v2053)
  t232 = extract<63:56>(v2055)
  t233 = extract<55:48>(v2055)
  t234 = extract<47:40>(v2055)
  t235 = extract<39:32>(v2055)
  t236 = extract<31:24>(v2055)
  t237 = extract<23:16>(v2055)
  t238 = extract<15:8>(v2055)
  t239 = extract<63:56>(v2057)
  t240 = extract<55:48>(v2057)
  t241 = extract<47:40>(v2057)
  t242 = extract<39:32>(v2057)
  t243 = extract<31:24>(v2057)
  t244 = extract<23:16>(v2057)
  t245 = extract<15:8>(v2057)
  t246 = extract<63:56>(v2403)
  t247 = extract<55:48>(v2403)
  t248 = extract<47:40>(v2403)
  t249 = extract<39:32>(v2403)
  t250 = extract<31:24>(v2403)
  t251 = extract<23:16>(v2403)
  t252 = extract<15:8>(v2403)
  t253 = extract<63:56>(v2059)
  t254 = extract<55:48>(v2059)
  t255 = extract<47:40>(v2059)
  t256 = extract<39:32>(v2059)
  t257 = extract<31:24>(v2059)
  t258 = extract<23:16>(v2059)
  t259 = extract<15:8>(v2059)
  t260 = extract<63:56>(v2049)
  t261 = extract<55:48>(v2049)
  t262 = extract<47:40>(v2049)
  t263 = extract<39:32>(v2049)
  t264 = extract<31:24>(v2049)
  t265 = extract<23:16>(v2049)
  t266 = extract<15:8>(v2049)
  t267 = extract<63:56>(v2805)
  t268 = extract<55:48>(v2805)
  t269 = extract<47:40>(v2805)
  t270 = extract<39:32>(v2805)
  t271 = extract<31:24>(v2805)
  t272 = extract<23:16>(v2805)
  t273 = extract<15:8>(v2805)
  t274 = extract<63:56>(v2991)
  t275 = extract<55:48>(v2991)
  t276 = extract<47:40>(v2991)
  t277 = extract<39:32>(v2991)
  t278 = extract<31:24>(v2991)
  t279 = extract<23:16>(v2991)
  t280 = extract<15:8>(v2991)
  t281 = extract<63:56>(v3033)
  t282 = extract<55:48>(v3033)
  t283 = extract<47:40>(v3033)
  t284 = extract<39:32>(v3033)
  t285 = extract<31:24>(v3033)
  t286 = extract<23:16>(v3033)
  t287 = extract<15:8>(v3033)
  t288 = extract<63:56>(v3074)
  t289 = extract<55:48>(v3074)
  t290 = extract<47:40>(v3074)
  t291 = extract<39:32>(v3074)
  t292 = extract<31:24>(v3074)
  t293 = extract<23:16>(v3074)
  t294 = extract<15:8>(v3074)
  t295 = extract<63:56>(v3087)
  t296 = extract<55:48>(v3087)
  t297 = extract<47:40>(v3087)
  t298 = extract<39:32>(v3087)
  t299 = extract<31:24>(v3087)
  t300 = extract<23:16>(v3087)
  t301 = extract<15:8>(v3087)
  t302 = extract<63:56>(v3100)
  t303 = extract<55:48>(v3100)
  t304 = extract<47:40>(v3100)
  t305 = extract<39:32>(v3100)
  t306 = extract<31:24>(v3100)
  t307 = extract<23:16>(v3100)
  t308 = extract<15:8>(v3100)
  t309 = extract<63:56>(v5867)
  t310 = extract<55:48>(v5867)
  t311 = extract<47:40>(v5867)
  t312 = extract<39:32>(v5867)
  t313 = extract<31:24>(v5867)
  t314 = extract<23:16>(v5867)
  t315 = extract<15:8>(v5867)
  t316 = extract<63:56>(v5961)
  t317 = extract<55:48>(v5961)
  t318 = extract<47:40>(v5961)
  t319 = extract<39:32>(v5961)
  t320 = extract<31:24>(v5961)
  t321 = extract<23:16>(v5961)
  t322 = extract<15:8>(v5961)
  t323 = extract<63:56>(v6052)
  t324 = extract<55:48>(v6052)
  t325 = extract<47:40>(v6052)
  t326 = extract<39:32>(v6052)
  t327 = extract<31:24>(v6052)
  t328 = extract<23:16>(v6052)
  t329 = extract<15:8>(v6052)
  t330 = -(extract<31:0>(v6125))
  t331 = extract<31:0>(v6125)
  t332 = -(v6136)
  t333 = (v6127 & 0x1fffffff)
  t334 = -(v6148)
  t335 = (v6139 & 0x1fffffff)
  t336 = (extract<31:0>(v6178) + extract<31:0>(v6216))
  t337 = extract<31:0>(v6200)
  t338 = (v6227 - v6218)
  t339 = (0x1fffffff & v6230)
  t340 = -(v6218)
  t341 = -(v6247)
  t342 = (v6230 & 0x1fffffff)
  t343 = (v6269 & 0x1fffffff)
  t344 = (-((((((v6214 == 0) ? 0x1 : 0x0) & ((v6330 == 1) ? 0x1 : 0x0)) | ((v6330 == 0) ? 0x1 : 0x0)) + extract<7:0>(v6285))) + (((((~(v6194) & ~(v6198)) == 1) ? 0x1 : 0x0) & ((v6307 == 1) ? 0x1 : 0x0)) | (((~(v6294) & ~(v6298)) == 1) ? 0x1 : 0x0)))
  t345 = zext<?>(v6381)
  t346 = (v6668 - v6675)
  t347 = extract<63:56>(v6988)
  t348 = extract<55:48>(v6988)
  t349 = extract<47:40>(v6988)
  t350 = extract<39:32>(v6988)
  t351 = extract<31:24>(v6988)
  t352 = extract<23:16>(v6988)
  t353 = extract<15:8>(v6988)
  t354 = extract<63:56>(v7213)
  t355 = extract<55:48>(v7213)
  t356 = extract<47:40>(v7213)
  t357 = extract<39:32>(v7213)
  t358 = extract<31:24>(v7213)
  t359 = extract<23:16>(v7213)
  t360 = extract<15:8>(v7213)
  t361 = extract<63:56>(v7100)
  t362 = extract<55:48>(v7100)
  t363 = extract<47:40>(v7100)
  t364 = extract<39:32>(v7100)
  t365 = extract<31:24>(v7100)
  t366 = extract<23:16>(v7100)
  t367 = extract<15:8>(v7100)
  t368 = (0xcb & (((v7238 == 0) ? 0x1 : 0x0) | 0x1))
  t369 = zext<?>(v7317)
  t370 = (0x1 & v7318)
  t371 = extract<63:56>(v7340)
  t372 = extract<55:48>(v7340)
  t373 = extract<47:40>(v7340)
  t374 = extract<39:32>(v7340)
  t375 = extract<31:24>(v7340)
  t376 = extract<23:16>(v7340)
  t377 = extract<15:8>(v7340)
  t378 = extract<63:56>(v7375)
  t379 = extract<55:48>(v7375)
  t380 = extract<47:40>(v7375)
  t381 = extract<39:32>(v7375)
  t382 = extract<31:24>(v7375)
  t383 = extract<23:16>(v7375)
  t384 = extract<15:8>(v7375)
  t385 = extract<63:56>(v7498)
  t386 = extract<55:48>(v7498)
  t387 = extract<47:40>(v7498)
  t388 = extract<39:32>(v7498)
  t389 = extract<31:24>(v7498)
  t390 = extract<23:16>(v7498)
  t391 = extract<15:8>(v7498)
  t392 = extract<63:56>(v7695)
  t393 = extract<55:48>(v7695)
  t394 = extract<47:40>(v7695)
  t395 = extract<39:32>(v7695)
  t396 = extract<31:24>(v7695)
  t397 = extract<23:16>(v7695)
  t398 = extract<15:8>(v7695)
  t399 = extract<63:56>(v7904)
  t400 = extract<55:48>(v7904)
  t401 = extract<47:40>(v7904)
  t402 = extract<39:32>(v7904)
  t403 = extract<31:24>(v7904)
  t404 = extract<23:16>(v7904)
  t405 = extract<15:8>(v7904)
  t406 = extract<63:56>(v8447)
  t407 = extract<55:48>(v8447)
  t408 = extract<47:40>(v8447)
  t409 = extract<39:32>(v8447)
  t410 = extract<31:24>(v8447)
  t411 = extract<23:16>(v8447)
  t412 = extract<15:8>(v8447)
  t413 = extract<63:56>(v8460)
  t414 = extract<55:48>(v8460)
  t415 = extract<47:40>(v8460)
  t416 = extract<39:32>(v8460)
  t417 = extract<31:24>(v8460)
  t418 = extract<23:16>(v8460)
  t419 = extract<15:8>(v8460)
  t420 = extract<63:56>(v8499)
  t421 = extract<55:48>(v8499)
  t422 = extract<47:40>(v8499)
  t423 = extract<39:32>(v8499)
  t424 = extract<31:24>(v8499)
  t425 = extract<23:16>(v8499)
  t426 = extract<15:8>(v8499)
  t427 = extract<63:56>(v8514)
  t428 = extract<55:48>(v8514)
  t429 = extract<47:40>(v8514)
  t430 = extract<39:32>(v8514)
  t431 = extract<31:24>(v8514)
  t432 = extract<23:16>(v8514)
  t433 = extract<15:8>(v8514)
  t434 = extract<63:56>(v8553)
  t435 = extract<55:48>(v8553)
  t436 = extract<47:40>(v8553)
  t437 = extract<39:32>(v8553)
  t438 = extract<31:24>(v8553)
  t439 = extract<23:16>(v8553)
  t440 = extract<15:8>(v8553)
  t441 = (extract<31:0>(v7933) >> 0xa)
  t442 = extract<31:0>(v8842)
  t443 = extract<31:0>(v8849)
  t444 = ((extract<7:0>((zext<16>(((0x70 | (extract<7:0>(v8777) ^ 0x1)) & 0x1)) * 0xb5)) - extract<7:0>((zext<16>(((extract<7:0>(v8777) ^ 0x1) & 0x1)) * 0xb5))) + extract<7:0>((zext<16>(((extract<7:0>(v8777) ^ 0x1) & 0x1)) * 0xb5)))
  t445 = extract<63:56>(v13800)
  t446 = extract<55:48>(v13800)
  t447 = extract<47:40>(v13800)
  t448 = extract<39:32>(v13800)
  t449 = extract<31:24>(v13800)
  t450 = extract<23:16>(v13800)
  t451 = extract<15:8>(v13800)
  t452 = extract<63:56>(v13808)
  t453 = extract<55:48>(v13808)
  t454 = extract<47:40>(v13808)
  t455 = extract<39:32>(v13808)
  t456 = extract<31:24>(v13808)
  t457 = extract<23:16>(v13808)
  t458 = extract<15:8>(v13808)
  t459 = extract<63:56>(v13840)
  t460 = extract<55:48>(v13840)
  t461 = extract<47:40>(v13840)
  t462 = extract<39:32>(v13840)
  t463 = extract<31:24>(v13840)
  t464 = extract<23:16>(v13840)
  t465 = extract<15:8>(v13840)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142206e7f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1421e6d6f: mov rbp, rsp
    rbp = v2770;

    // 0x1421e6d79: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1421e6d81: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1421e6d8d: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1421e6d99: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1421e6dd2: mov r9, rdi
    r9 = v2873;

    // 0x1421e6e11: mov rax, r13
    rax = v2948;

    // 0x1421e6e27: mov rax, rdi
    rax = v2935;

    // 0x1421e6e2a: or rax, r9
    rax = v2875;

    // 0x1421e6e31: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1421e6e40: add rcx, rdx
    rcx = v3004;

    // 0x1421e6e4f: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1421e6e5e: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1421e6e6a: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1421e6e79: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x1421e6e81: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1421e6e8d: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1421e6e99: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1421e6ec3: mov r8, r11
    r8 = v2831;

    // 0x1421e6eca: lea rcx, [r15 + r10]
    rcx = t1;

    // 0x1421e6ece: neg rcx
    rcx = t2;

    // 0x1421e6ed1: lea rdx, [rcx + rbp]
    rdx = t3;

    // 0x1421e6ed5: add rdx, -0x108
    rdx = t4;

    // 0x1421e6ee6: mov rbx, rdi
    rbx = v3115;

    // 0x1421e6ef0: mov rcx, rbx
    rcx = v3170;

    // 0x1421e6ef7: mov rsi, rbx
    rsi = v3170;

    // 0x1421e6f0b: add r11, rdx
    r11 = t5;

    // 0x1421e6f1f: mov r9, rdi
    r9 = v3115;

    // 0x1421e6f29: mov rcx, r9
    rcx = v3231;

    // 0x1421e6f30: mov rax, r9
    rax = v3231;

    // 0x1421e6f6d: mov r9, rdi
    r9 = v3115;

    // 0x1421e6f7b: mov rcx, r9
    rcx = v3328;

    // 0x1421e6f82: mov rbx, r9
    rbx = v3328;

    // 0x1421e6fbe: mov rcx, rdi
    rcx = v3414;

    // 0x1421e6fc5: mov rbx, rdi
    rbx = v3414;

    // 0x1421e6ff3: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3046;

    // 0x1421e6ffa: sub r10, r14
    r10 = t6;

    // 0x1421e6ffd: add r10, r15
    r10 = t7;

    // 0x1421e700a: add rcx, r10
    rcx = t8;

    // 0x1421e7011: imul r11, rbx
    r11 = v3201;

    // 0x1421e7015: add rcx, r11
    rcx = t9;

    // 0x1421e7018: imul rcx, qword ptr [rbp - 0x10]
    rcx = v3550;

    // 0x1421e701d: mov rax, qword ptr [rbp - 0x70]
    rax = v3074;

    // 0x1421e7021: sub rax, r14
    rax = t10;

    // 0x1421e7024: sub rax, rcx
    rax = t11;

    // 0x1421e7031: add rdx, rax
    rdx = t12;

    // 0x1421e7034: add rcx, r14
    rcx = t13;

    // 0x1421e703c: add rcx, rdx
    rcx = v3590;

    // 0x1421e7057: mov r8, qword ptr [rbp - 0x60]
    r8 = v2831;

    // 0x1421e7082: mov rsi, rcx
    rsi = v3612;

    // 0x1421e7085: mov rdi, rcx
    rdi = v3612;

    // 0x1421e7088: xor rsi, rdx
    rsi = v3653;

    // 0x1421e708f: mov rcx, rsi
    rcx = v3666;

    // 0x1421e7096: mov rax, rsi
    rax = v3666;

    // 0x1421e70ad: mov r9, rdi
    r9 = v3657;

    // 0x1421e70b0: xor r9, rsi
    r9 = v3702;

    // 0x1421e70b7: mov rcx, r9
    rcx = v3713;

    // 0x1421e70be: mov r10, r9
    r10 = v3713;

    // 0x1421e70e0: mov rsi, rdi
    rsi = v3657;

    // 0x1421e70e7: xor rsi, rdx
    rsi = v3764;

    // 0x1421e70ee: mov rcx, rsi
    rcx = v3786;

    // 0x1421e70f5: mov r9, rsi
    r9 = v3786;

    // 0x1421e70fc: shr r9, cl
    r9 = v3801;

    // 0x1421e7116: mov r11, r10
    r11 = v3753;

    // 0x1421e7139: or rdx, rcx
    rdx = v3817;

    // 0x1421e7149: xor rdi, rdx
    rdi = v3889;

    // 0x1421e7150: mov rcx, rdi
    rcx = v3898;

    // 0x1421e7157: mov r9, rdi
    r9 = v3898;

    // 0x1421e7188: imul rbx, r15
    rbx = v3645;

    // 0x1421e719f: imul rax, qword ptr [rbp - 0x10]
    rax = v4006;

    // 0x1421e71a4: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3046;

    // 0x1421e71c9: add r10, rcx
    r10 = v4062;

    // 0x1421e71e5: mov r9, qword ptr [rbp - 0x20]
    r9 = v3115;

    // 0x1421e721a: mov rdx, r9
    rdx = v4104;

    // 0x1421e7280: or rdi, rax
    rdi = v4308;

    // 0x1421e730f: or rdi, rax
    rdi = v4533;

    // 0x1421e733f: add rdx, rcx
    rdx = v4574;

    // 0x1421e734d: mov rax, rdx
    rax = v4584;

    // 0x1421e736d: mov r11, qword ptr [rbp - 0x10]
    r11 = v2905;

    // 0x1421e7371: imul rcx, r11
    rcx = v4623;

    // 0x1421e7389: mov r15, qword ptr [rbp - 0x58]
    r15 = v3657;

    // 0x1421e738d: mov rsi, r15
    rsi = v4668;

    // 0x1421e7390: xor rsi, rdx
    rsi = v4666;

    // 0x1421e7397: mov rcx, rsi
    rcx = v4679;

    // 0x1421e739e: mov rax, rsi
    rax = v4679;

    // 0x1421e73b5: mov r8, r15
    r8 = v4668;

    // 0x1421e73b8: xor r8, rsi
    r8 = v4715;

    // 0x1421e73bf: mov rcx, r8
    rcx = v4726;

    // 0x1421e73c6: mov rdi, r8
    rdi = v4726;

    // 0x1421e73e8: mov rsi, r15
    rsi = v4668;

    // 0x1421e73eb: xor rsi, rdx
    rsi = v4777;

    // 0x1421e73f2: mov rcx, rsi
    rcx = v4788;

    // 0x1421e73f9: mov r9, rsi
    r9 = v4788;

    // 0x1421e7431: mov rsi, r15
    rsi = v4668;

    // 0x1421e7434: xor rsi, rax
    rsi = v4854;

    // 0x1421e743b: mov rcx, rsi
    rcx = v4865;

    // 0x1421e7442: mov r9, rsi
    r9 = v4865;

    // 0x1421e7475: mov rsi, r15
    rsi = v4668;

    // 0x1421e7478: xor rsi, rdx
    rsi = v4937;

    // 0x1421e747f: mov rcx, rsi
    rcx = v4948;

    // 0x1421e7486: mov r9, rsi
    r9 = v4948;

    // 0x1421e74b1: mov rsi, rcx
    rsi = v5009;

    // 0x1421e74c5: mov rdx, r15
    rdx = v4668;

    // 0x1421e74c8: xor rdx, rax
    rdx = v5029;

    // 0x1421e74cf: mov rcx, rdx
    rcx = v5040;

    // 0x1421e74d6: mov rdi, rdx
    rdi = v5040;

    // 0x1421e74eb: mov rdx, rdi
    rdx = v5080;

    // 0x1421e74f9: mov r12, qword ptr [rbp - 0x60]
    r12 = v2831;

    // 0x1421e750a: sub rdi, r8
    rdi = v5115;

    // 0x1421e7514: imul rdi, rax
    rdi = v5117;

    // 0x1421e7518: add rdi, r8
    rdi = v5138;

    // 0x1421e7528: mov r9, r15
    r9 = v4668;

    // 0x1421e752b: xor r9, rsi
    r9 = v5158;

    // 0x1421e7532: mov rcx, r9
    rcx = v5169;

    // 0x1421e7539: mov r8, r9
    r8 = v5169;

    // 0x1421e7561: mov r9, r15
    r9 = v4668;

    // 0x1421e7564: xor r9, rsi
    r9 = v5219;

    // 0x1421e756b: mov rcx, r9
    rcx = v5230;

    // 0x1421e7572: mov rdx, r9
    rdx = v5230;

    // 0x1421e7590: mov r9, r15
    r9 = v4668;

    // 0x1421e7593: xor r9, rsi
    r9 = v5277;

    // 0x1421e759a: mov rcx, r9
    rcx = v5288;

    // 0x1421e75a1: mov r10, r9
    r10 = v5288;

    // 0x1421e75dc: mov r9, r15
    r9 = v4668;

    // 0x1421e75df: xor r9, rsi
    r9 = v5360;

    // 0x1421e75e6: mov rcx, r9
    rcx = v5371;

    // 0x1421e75ed: mov r10, r9
    r10 = v5371;

    // 0x1421e760e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3959;

    // 0x1421e7612: mov r8, r11
    r8 = v4641;

    // 0x1421e761c: imul r14, rsi
    r14 = v5200;

    // 0x1421e7636: mov r10, rcx
    r10 = v5478;

    // 0x1421e7647: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3115;

    // 0x1421e7652: mov rcx, rsi
    rcx = v5509;

    // 0x1421e7659: mov r8, rsi
    r8 = v5509;

    // 0x1421e7675: mov rcx, r8
    rcx = v5549;

    // 0x1421e7692: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3087;

    // 0x1421e7696: mov rdi, rbx
    rdi = v5597;

    // 0x1421e7699: xor rdi, rdx
    rdi = t14;

    // 0x1421e769c: imul rdi, rdx
    rdi = t15;

    // 0x1421e76a0: mov rcx, rdi
    rcx = v5608;

    // 0x1421e76a3: shr rcx, 0x3c
    rcx = t16;

    // 0x1421e76a7: mov rsi, rdi
    rsi = v5608;

    // 0x1421e76aa: shr rsi, 0x20
    rsi = t17;

    // 0x1421e76ae: shr rsi, cl
    rsi = t18;

    // 0x1421e76b1: xor rsi, rdi
    rsi = t19;

    // 0x1421e76be: mov r9, rbx
    r9 = v5597;

    // 0x1421e76c1: xor r9, r8
    r9 = t20;

    // 0x1421e76c4: imul r9, r8
    r9 = t21;

    // 0x1421e76c8: mov rcx, r9
    rcx = v5655;

    // 0x1421e76cb: shr rcx, 0x3c
    rcx = t22;

    // 0x1421e76cf: mov rdi, r9
    rdi = v5655;

    // 0x1421e76d2: shr rdi, 0x20
    rdi = t23;

    // 0x1421e76d6: shr rdi, cl
    rdi = t24;

    // 0x1421e76d9: imul rsi, rdx
    rsi = t25;

    // 0x1421e76dd: xor rdi, r9
    rdi = t26;

    // 0x1421e76e0: imul rdi, r8
    rdi = t27;

    // 0x1421e76e4: xor rdi, rsi
    rdi = t28;

    // 0x1421e76f1: mov r8, rbx
    r8 = v5597;

    // 0x1421e76f4: xor r8, rdx
    r8 = t29;

    // 0x1421e76f7: imul r8, rdx
    r8 = t30;

    // 0x1421e76fb: mov rcx, r8
    rcx = v5717;

    // 0x1421e76fe: shr rcx, 0x3c
    rcx = t31;

    // 0x1421e7702: mov r9, r8
    r9 = v5717;

    // 0x1421e7705: shr r9, 0x20
    r9 = t32;

    // 0x1421e7709: shr r9, cl
    r9 = t33;

    // 0x1421e7716: xor rcx, rdi
    rcx = t34;

    // 0x1421e7719: xor r9, r8
    r9 = t35;

    // 0x1421e771c: imul r9, rdx
    r9 = t36;

    // 0x1421e7720: xor r9, rsi
    r9 = t37;

    // 0x1421e772d: xor rdx, r9
    rdx = t38;

    // 0x1421e7730: mov r8, rdx
    r8 = v5775;

    // 0x1421e7733: mov rdi, r11
    rdi = v5587;

    // 0x1421e773a: mov rdx, r12
    rdx = v5106;

    // 0x1421e7744: mov r11, qword ptr [rbp - 0x18]
    r11 = v2873;

    // 0x1421e774b: lea rax, [r14 + rdi]
    rax = v5567;

    // 0x1421e7756: mov r12, rdi
    r12 = v5786;

    // 0x1421e7778: or r8, rcx
    r8 = t39;

    // 0x1421e7782: sete dl
    rdx = t40;

    // 0x1421e778f: mov r9, rbx
    r9 = v5597;

    // 0x1421e7792: xor r9, r8
    r9 = t41;

    // 0x1421e7795: imul r9, r8
    r9 = t42;

    // 0x1421e7799: mov rcx, r9
    rcx = v5898;

    // 0x1421e779c: shr rcx, 0x3c
    rcx = t43;

    // 0x1421e77a0: mov r10, r9
    r10 = v5898;

    // 0x1421e77a3: shr r10, 0x20
    r10 = t44;

    // 0x1421e77a7: shr r10, cl
    r10 = t45;

    // 0x1421e77aa: xor r10, r9
    r10 = t46;

    // 0x1421e77ad: imul r10, r8
    r10 = t47;

    // 0x1421e77b4: xor r10, rsi
    r10 = t48;

    // 0x1421e77c3: xor rcx, r10
    rcx = t49;

    // 0x1421e77cd: sete al
    rax = t50;

    // 0x1421e77da: mov r9, rbx
    r9 = v5597;

    // 0x1421e77dd: xor r9, r8
    r9 = t51;

    // 0x1421e77e0: imul r9, r8
    r9 = t52;

    // 0x1421e77e4: mov rcx, r9
    rcx = v5992;

    // 0x1421e77e7: shr rcx, 0x3c
    rcx = t53;

    // 0x1421e77eb: mov r10, r9
    r10 = v5992;

    // 0x1421e77ee: shr r10, 0x20
    r10 = t54;

    // 0x1421e77f2: shr r10, cl
    r10 = t55;

    // 0x1421e77fe: xor r10, r9
    r10 = t56;

    // 0x1421e7801: imul r10, r8
    r10 = t57;

    // 0x1421e7805: xor r10, rsi
    r10 = t58;

    // 0x1421e780c: mov rcx, r10
    rcx = v6052;

    // 0x1421e780f: sub rcx, r14
    rcx = t59;

    // 0x1421e7812: sub rcx, r12
    rcx = v6072;

    // 0x1421e7815: sub rcx, rdi
    rcx = v6080;

    // 0x1421e7822: add rsi, rcx
    rsi = t60;

    // 0x1421e7829: mov rax, r15
    rax = v4668;

    // 0x1421e783a: mov r12, rbx
    r12 = v5597;

    // 0x1421e783d: sub r8d, r12d
    r8 = t61;

    // 0x1421e7840: mov r9d, r12d
    r9 = t62;

    // 0x1421e7843: neg r9d
    r9 = t63;

    // 0x1421e7846: and r8d, r11d
    r8 = t64;

    // 0x1421e7849: mov rbx, r15
    rbx = v4668;

    // 0x1421e785c: mov r11, r12
    r11 = v6125;

    // 0x1421e785f: shr r11, 0x1d
    r11 = t65;

    // 0x1421e7868: seta cl
    rcx = t66;

    // 0x1421e7874: setne dl
    rdx = t67;

    // 0x1421e7877: add r11d, edx
    r11 = t68;

    // 0x1421e787a: mov r9d, ecx
    r9 = t69;

    // 0x1421e787d: sub r9d, r11d
    r9 = t70;

    // 0x1421e7880: add ebx, r9d
    rbx = t70;

    // 0x1421e7883: and r10d, ebx
    r10 = t71;

    // 0x1421e7886: shl rbx, 0x1d
    rbx = t72;

    // 0x1421e788a: or r8, rbx
    r8 = t73;

    // 0x1421e788d: neg r11d
    r11 = t74;

    // 0x1421e7894: shr r12, 0x3a
    r12 = t75;

    // 0x1421e789b: seta r15b
    r15 = t76;

    // 0x1421e78a6: sete r9b
    r9 = t77;

    // 0x1421e78aa: and cl, r9b
    rcx = t78;

    // 0x1421e78ad: or cl, r15b
    rcx = t79;

    // 0x1421e78b7: setne r9b
    r9 = t80;

    // 0x1421e78bb: sete r11b
    r11 = t81;

    // 0x1421e78bf: and dl, r11b
    rdx = t82;

    // 0x1421e78c2: or dl, r9b
    rdx = t83;

    // 0x1421e78c5: add dl, r12b
    rdx = t84;

    // 0x1421e78c8: sub al, dl
    rax = t85;

    // 0x1421e78ca: add al, cl
    rax = t86;

    // 0x1421e78cc: and r8, r13
    r8 = t87;

    // 0x1421e78cf: movzx ecx, al
    rcx = t88;

    // 0x1421e78d2: shl rcx, 0x3a
    rcx = t89;

    // 0x1421e78d6: or r8, rcx
    r8 = t90;

    // 0x1421e78e3: mov r9, r8
    r9 = v6392;

    // 0x1421e78e6: xor r9, rdx
    r9 = t91;

    // 0x1421e78e9: imul r9, rdx
    r9 = t92;

    // 0x1421e78ed: mov rcx, r9
    rcx = v6410;

    // 0x1421e78f0: shr rcx, 0x3c
    rcx = t93;

    // 0x1421e78f4: mov r13, r9
    r13 = v6410;

    // 0x1421e78f7: shr r13, 0x20
    r13 = t94;

    // 0x1421e78fb: shr r13, cl
    r13 = t95;

    // 0x1421e7908: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4074;

    // 0x1421e790f: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4647;

    // 0x1421e791a: xor r13, r9
    r13 = t96;

    // 0x1421e791d: imul r13, rdx
    r13 = t97;

    // 0x1421e792b: mov r9, r8
    r9 = v6392;

    // 0x1421e792e: xor r9, rdx
    r9 = t98;

    // 0x1421e7931: imul r9, rdx
    r9 = t99;

    // 0x1421e7935: mov rcx, r9
    rcx = v6478;

    // 0x1421e7938: shr rcx, 0x3c
    rcx = t100;

    // 0x1421e793c: mov r11, r9
    r11 = v6478;

    // 0x1421e793f: shr r11, 0x20
    r11 = t101;

    // 0x1421e7943: shr r11, cl
    r11 = t102;

    // 0x1421e7946: xor r11, r9
    r11 = t103;

    // 0x1421e7949: imul r11, rdx
    r11 = t104;

    // 0x1421e794d: xor r11, r13
    r11 = t105;

    // 0x1421e795a: xor rdx, r11
    rdx = t106;

    // 0x1421e7967: mov r11, r8
    r11 = v6392;

    // 0x1421e796a: xor r11, r9
    r11 = t107;

    // 0x1421e796d: imul r11, r9
    r11 = t108;

    // 0x1421e7971: mov rcx, r11
    rcx = v6545;

    // 0x1421e7974: shr rcx, 0x3c
    rcx = t109;

    // 0x1421e7978: mov rbx, r11
    rbx = v6545;

    // 0x1421e797b: shr rbx, 0x20
    rbx = t110;

    // 0x1421e797f: shr rbx, cl
    rbx = t111;

    // 0x1421e7982: xor rbx, r11
    rbx = t112;

    // 0x1421e7985: imul rbx, r9
    rbx = t113;

    // 0x1421e7989: xor rbx, r13
    rbx = t114;

    // 0x1421e7996: xor rcx, rbx
    rcx = t115;

    // 0x1421e7999: or rcx, rdx
    rcx = t116;

    // 0x1421e799c: sete dl
    rdx = t117;

    // 0x1421e799f: and dl, byte ptr [rbp - 0x18]
    rdx = t118;

    // 0x1421e79ac: mov r11, r8
    r11 = v6392;

    // 0x1421e79af: xor r11, r9
    r11 = t119;

    // 0x1421e79b2: imul r11, r9
    r11 = t120;

    // 0x1421e79b6: mov rcx, r11
    rcx = v6628;

    // 0x1421e79b9: shr rcx, 0x3c
    rcx = t121;

    // 0x1421e79bd: mov rbx, r11
    rbx = v6628;

    // 0x1421e79c0: shr rbx, 0x20
    rbx = t122;

    // 0x1421e79c4: shr rbx, cl
    rbx = t123;

    // 0x1421e79c7: xor rbx, r11
    rbx = t124;

    // 0x1421e79ca: imul rbx, r9
    rbx = t125;

    // 0x1421e79ce: xor rbx, r13
    rbx = t126;

    // 0x1421e79e1: sete r15b
    r15 = t127;

    // 0x1421e79f5: xor r8, rdx
    r8 = t128;

    // 0x1421e79f8: imul r8, rdx
    r8 = t129;

    // 0x1421e79fc: mov rcx, r8
    rcx = v6712;

    // 0x1421e79ff: shr rcx, 0x3c
    rcx = t130;

    // 0x1421e7a03: mov rbx, r8
    rbx = v6712;

    // 0x1421e7a06: shr rbx, 0x20
    rbx = t131;

    // 0x1421e7a0a: shr rbx, cl
    rbx = t132;

    // 0x1421e7a0d: xor rbx, r8
    rbx = t133;

    // 0x1421e7a10: imul rbx, rdx
    rbx = t134;

    // 0x1421e7a14: xor rbx, r13
    rbx = t135;

    // 0x1421e7a17: mov rcx, rbx
    rcx = v6752;

    // 0x1421e7a1a: sub rcx, qword ptr [rbp - 0x90]
    rcx = t136;

    // 0x1421e7a21: sub rcx, rdi
    rcx = v6761;

    // 0x1421e7a24: sub rcx, rsi
    rcx = v6769;

    // 0x1421e7a31: add rdx, rcx
    rdx = t137;

    // 0x1421e7a38: add r14, qword ptr [rbp - 0x88]
    r14 = v6795;

    // 0x1421e7a3f: add r14, rdi
    r14 = v6803;

    // 0x1421e7a42: add r14, rsi
    r14 = v6811;

    // 0x1421e7a56: add rax, rdx
    rax = v6829;

    // 0x1421e7a5d: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3657;

    // 0x1421e7a61: mov rax, rdi
    rax = v6860;

    // 0x1421e7a64: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3020;

    // 0x1421e7a6e: mov r9, qword ptr [rbp - 0x28]
    r9 = v5125;

    // 0x1421e7a72: imul rax, r9
    rax = v6866;

    // 0x1421e7a83: mov r8, qword ptr [rbp - 0xe0]
    r8 = v2805;

    // 0x1421e7a8a: imul rcx, r8
    rcx = t138;

    // 0x1421e7a8e: sub r8, rax
    r8 = v6890;

    // 0x1421e7a91: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5431;

    // 0x1421e7a99: mov rdx, rsi
    rdx = v6906;

    // 0x1421e7a9c: imul rdx, r8
    rdx = v6896;

    // 0x1421e7aa0: sub rcx, rax
    rcx = v6892;

    // 0x1421e7aa3: add rax, rdx
    rax = v6915;

    // 0x1421e7aa6: sub rcx, rdx
    rcx = t139;

    // 0x1421e7aa9: sub r8, rdx
    r8 = t140;

    // 0x1421e7aac: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5850;

    // 0x1421e7ab4: add rax, rcx
    rax = v6927;

    // 0x1421e7ab7: sub r8, rcx
    r8 = v6943;

    // 0x1421e7aba: mov r11, r15
    r11 = v6696;

    // 0x1421e7abd: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6023;

    // 0x1421e7ac1: or r11, rcx
    r11 = v6975;

    // 0x1421e7ac8: add r8, rax
    r8 = v6957;

    // 0x1421e7acb: mov rax, qword ptr [rbp - 0xd8]
    rax = v2991;

    // 0x1421e7ad2: sub rax, rdi
    rax = v6996;

    // 0x1421e7ad5: mov rdi, rsi
    rdi = v6906;

    // 0x1421e7adc: or rdi, r9
    rdi = v7006;

    // 0x1421e7adf: mov r9, rdx
    r9 = v6951;

    // 0x1421e7ae2: or r9, rcx
    r9 = v6975;

    // 0x1421e7ae5: mov r13, rdi
    r13 = v7019;

    // 0x1421e7ae8: or r13, r9
    r13 = v7035;

    // 0x1421e7aeb: or r13, r15
    r13 = v7037;

    // 0x1421e7aee: imul r13, rax
    r13 = v6998;

    // 0x1421e7b06: or r14, r11
    r14 = v7070;

    // 0x1421e7b13: imul rax, r14
    rax = v7084;

    // 0x1421e7b24: imul r12, qword ptr [rbp - 0xe8]
    r12 = v3033;

    // 0x1421e7b2f: or rdx, qword ptr [rbp - 0xf8]
    rdx = v2935;

    // 0x1421e7b36: or rdx, rsi
    rdx = v6906;

    // 0x1421e7b43: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3059;

    // 0x1421e7b4e: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4584;

    // 0x1421e7b55: sub rcx, rsi
    rcx = v7127;

    // 0x1421e7b5c: sub rax, rsi
    rax = v7129;

    // 0x1421e7b5f: add rsi, rdx
    rsi = v7143;

    // 0x1421e7b62: sub rax, rdx
    rax = v7147;

    // 0x1421e7b65: sub rcx, rdx
    rcx = v7135;

    // 0x1421e7b6d: add rsi, rax
    rsi = v7179;

    // 0x1421e7b70: sub rcx, rax
    rcx = v7171;

    // 0x1421e7b77: add rcx, rsi
    rcx = v7183;

    // 0x1421e7b7a: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3657;

    // 0x1421e7b7e: add r13, rsi
    r13 = v7051;

    // 0x1421e7b81: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3074;

    // 0x1421e7b85: sub rdx, rsi
    rdx = v7221;

    // 0x1421e7b88: mov rax, qword ptr [rbp - 0x98]
    rax = v5961;

    // 0x1421e7b8f: or rax, qword ptr [rbp - 0xa0]
    rax = t141;

    // 0x1421e7b96: mov rax, qword ptr [rbp - 0xc8]
    rax = v2673;

    // 0x1421e7b9d: mov r11, qword ptr [rbp - 0x18]
    r11 = v6841;

    // 0x1421e7bba: mov r12, rax
    r12 = v7240;

    // 0x1421e7bbd: setne al
    rax = t142;

    // 0x1421e7bc0: or al, byte ptr [rbp - 1]
    rax = t143;

    // 0x1421e7bc3: and r10b, al
    r10 = t144;

    // 0x1421e7bc6: movzx eax, r10b
    rax = t145;

    // 0x1421e7bca: and edi, eax
    rdi = t146;

    // 0x1421e7bcc: or edi, r15d
    rdi = t146;

    // 0x1421e7bcf: imul rdi, rdx
    rdi = t147;

    // 0x1421e7bd3: add rdi, rsi
    rdi = v7336;

    // 0x1421e7be8: imul rax, r14
    rax = v7359;

    // 0x1421e7bf9: imul rcx, qword ptr [rbp - 0x68]
    rcx = v3087;

    // 0x1421e7c10: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2831;

    // 0x1421e7c1d: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3100;

    // 0x1421e7c24: mov rdx, rsi
    rdx = v7416;

    // 0x1421e7c27: and rdx, 0xffffffffffffff00
    rdx = t148;

    // 0x1421e7c31: or rcx, rdx
    rcx = t149;

    // 0x1421e7c34: sub rax, rcx
    rax = t150;

    // 0x1421e7c41: add rdx, rax
    rdx = t151;

    // 0x1421e7c44: mov r10, qword ptr [rbp - 0x28]
    r10 = v5125;

    // 0x1421e7c48: imul rdx, r10
    rdx = v7446;

    // 0x1421e7c4c: sub rsi, rcx
    rsi = t152;

    // 0x1421e7c4f: lea rax, [rdx + rcx]
    rax = t153;

    // 0x1421e7c53: sub rsi, rdx
    rsi = t154;

    // 0x1421e7c56: mov r14, qword ptr [rbp - 0x30]
    r14 = v6906;

    // 0x1421e7c5a: or r9, r14
    r9 = v7478;

    // 0x1421e7c5d: or r9, r15
    r9 = v7480;

    // 0x1421e7c60: imul r9, rsi
    r9 = v7470;

    // 0x1421e7c64: add r9, rax
    r9 = t155;

    // 0x1421e7c6f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5080;

    // 0x1421e7c73: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5549;

    // 0x1421e7c8c: add rax, rcx
    rax = v7517;

    // 0x1421e7c9c: mov r8, qword ptr [rbp - 0x10]
    r8 = v5850;

    // 0x1421e7ca4: add rcx, rax
    rcx = v7543;

    // 0x1421e7ca7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6052;

    // 0x1421e7cab: sub rdx, rcx
    rdx = t156;

    // 0x1421e7cb8: add rax, rdx
    rax = t157;

    // 0x1421e7cbb: mov r9, qword ptr [rbp - 0x20]
    r9 = v6023;

    // 0x1421e7cc3: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2792;

    // 0x1421e7cc7: lea rdx, [rax + rdi]
    rdx = v7601;

    // 0x1421e7cde: add rcx, rax
    rcx = v7623;

    // 0x1421e7cf2: add rax, rsi
    rax = v7641;

    // 0x1421e7d1c: add rax, rbx
    rax = t158;

    // 0x1421e7d31: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5009;

    // 0x1421e7d54: add rcx, rdx
    rcx = v7728;

    // 0x1421e7d57: imul rcx, r10
    rcx = v7730;

    // 0x1421e7d6b: imul rsi, r14
    rsi = v7752;

    // 0x1421e7d83: sub rdx, rdi
    rdx = v7764;

    // 0x1421e7d97: sub rdx, r8
    rdx = v7786;

    // 0x1421e7dab: add rax, qword ptr [rbp - 0x80]
    rax = v2818;

    // 0x1421e7db5: add rax, rdi
    rax = v7846;

    // 0x1421e7db8: add rax, r8
    rax = v7854;

    // 0x1421e7dbb: add rax, r9
    rax = v7862;

    // 0x1421e7dd5: pop rbp
    rbp = v2057;

    // 0x140ba5496: mov rbp, rsp
    rbp = v7909;

    // 0x140ba54a0: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v7203;

    // 0x140ba54a8: mov r15, qword ptr [r12 + 0x120]
    r15 = v2057;

    // 0x140ba54b0: mov rsi, qword ptr [r12 + 0x198]
    rsi = v7653;

    // 0x140ba54ec: mov rsi, rdx
    rsi = v7988;

    // 0x140ba54f6: add rax, r15
    rax = t159;

    // 0x140ba5500: mov rcx, rdx
    rcx = v8011;

    // 0x140ba5503: mov r8, rdx
    r8 = v8011;

    // 0x140ba5506: sub rcx, rax
    rcx = t160;

    // 0x140ba5513: add rdx, rcx
    rdx = t161;

    // 0x140ba551a: add rdx, rax
    rdx = v8003;

    // 0x140ba5527: mov rcx, rdi
    rcx = v7931;

    // 0x140ba5534: mov rax, r12
    rax = v7299;

    // 0x140ba5537: mov r12, rdi
    r12 = v7931;

    // 0x140ba553a: mov r10, rdi
    r10 = v7931;

    // 0x140ba554c: or r12, rsi
    r12 = v8060;

    // 0x140ba5559: mov r9, r10
    r9 = v8071;

    // 0x140ba555c: xor r9, rdi
    r9 = v8110;

    // 0x140ba5563: mov rcx, r9
    rcx = v8121;

    // 0x140ba556a: mov rsi, r9
    rsi = v8121;

    // 0x140ba5581: mov rbx, r10
    rbx = v8071;

    // 0x140ba5584: xor r10, r14
    r10 = v8157;

    // 0x140ba558b: mov rcx, r10
    rcx = v8168;

    // 0x140ba5592: mov r9, r10
    r9 = v8168;

    // 0x140ba55b7: mov rdi, r9
    rdi = v8226;

    // 0x140ba55dd: mov r9, rbx
    r9 = v8159;

    // 0x140ba55e0: mov r10, rbx
    r10 = v8159;

    // 0x140ba55e3: xor r10, rsi
    r10 = v8259;

    // 0x140ba55ea: mov rcx, r10
    rcx = v8272;

    // 0x140ba55f1: mov rbx, r10
    rbx = v8272;

    // 0x140ba5628: mov rbx, r9
    rbx = v8261;

    // 0x140ba562b: xor rbx, rsi
    rbx = v8346;

    // 0x140ba5632: mov rcx, rbx
    rcx = v8357;

    // 0x140ba5639: mov r14, rbx
    r14 = v8357;

    // 0x140ba5666: mov rcx, qword ptr [rax]
    rcx = v7242;

    // 0x140ba5670: mov rcx, qword ptr [rax + 8]
    rcx = v6988;

    // 0x140ba5678: mov rcx, qword ptr [rax + 0x30]
    rcx = v7213;

    // 0x140ba5683: mov rcx, qword ptr [rax + 0xa8]
    rcx = v2315;

    // 0x140ba568e: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x140ba569c: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x140ba56aa: mov r13, qword ptr [rax + 0x100]
    r13 = v2055;

    // 0x140ba56b1: mov rcx, qword ptr [rax + 0x150]
    rcx = v7340;

    // 0x140ba56db: mov rcx, qword ptr [rax + 0x170]
    rcx = v7498;

    // 0x140ba5726: mov rdx, r9
    rdx = v8261;

    // 0x140ba5729: xor rdx, r14
    rdx = v8616;

    // 0x140ba5730: mov rcx, rdx
    rcx = v8638;

    // 0x140ba5737: mov rax, rdx
    rax = v8638;

    // 0x140ba5741: imul r11, rdi
    r11 = v8210;

    // 0x140ba5758: mov rdx, r9
    rdx = v8261;

    // 0x140ba575b: xor rdx, rax
    rdx = v8690;

    // 0x140ba5762: mov rcx, rdx
    rcx = v8701;

    // 0x140ba5769: mov rax, rdx
    rax = v8701;

    // 0x140ba5778: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7935;

    // 0x140ba5784: mov r9, qword ptr [rbp - 0xc0]
    r9 = v7988;

    // 0x140ba579e: shr r15d, 0xa
    r15 = t162;

    // 0x140ba57a2: xor r15b, 1
    r15 = t163;

    // 0x140ba57a6: or al, r15b
    rax = t164;

    // 0x140ba57ab: or dl, r15b
    rdx = t165;

    // 0x140ba57b1: mov r15, rcx
    r15 = v8744;

    // 0x140ba57bf: and al, 1
    rax = t166;

    // 0x140ba57c1: mul r8b
    rax = t167;

    // 0x140ba57c4: mov ecx, eax
    rcx = t168;

    // 0x140ba57c6: and dl, 1
    rdx = t169;

    // 0x140ba57c9: mov eax, edx
    rax = t170;

    // 0x140ba57cb: mul r8b
    rax = t171;

    // 0x140ba57db: mov r8, r13
    r8 = v8512;

    // 0x140ba57de: sub r8, rdi
    r8 = t172;

    // 0x140ba57e1: add r8, rdx
    r8 = t173;

    // 0x140ba57ee: add rdx, r8
    rdx = t174;

    // 0x140ba57f8: add bl, cl
    rbx = t175;

    // 0x140ba57fa: sub al, cl
    rax = t176;

    // 0x140ba57fc: mul sil
    rax = t177;

    // 0x140ba57ff: add al, bl
    rax = t178;

    // 0x140ba5815: mov r14, qword ptr [rbp - 0x90]
    r14 = v8486;

    // 0x140ba581c: sub r13, r14
    r13 = t179;

    // 0x140ba581f: add r13, rax
    r13 = t180;

    // 0x140ba582f: sub r13, rax
    r13 = t181;

    // 0x140ba583c: add rcx, r13
    rcx = t182;

    // 0x140ba5843: mov r13, r9
    r13 = v8760;

    // 0x140ba5849: add rax, rcx
    rax = v9010;

    // 0x140ba585a: mov rcx, rdi
    rcx = v9028;

    // 0x140ba5881: mov rax, rdi
    rax = v9028;

    // 0x140ba5898: mov r10, rdi
    r10 = v9028;

    // 0x140ba589b: mov r9, rdi
    r9 = v9028;

    // 0x140ba589e: xor r10, r8
    r10 = v9084;

    // 0x140ba58a5: mov rcx, r10
    rcx = v9097;

    // 0x140ba58ac: mov rdi, r10
    rdi = v9097;

    // 0x140ba58ba: or rax, rsi
    rax = v9043;

    // 0x140ba58c4: mov rsi, r9
    rsi = v9088;

    // 0x140ba58d1: xor rsi, r10
    rsi = v9153;

    // 0x140ba58d8: mov rcx, rsi
    rcx = v9162;

    // 0x140ba58df: mov r8, rsi
    r8 = v9162;

    // 0x140ba58f7: mov rsi, r15
    rsi = v9202;

    // 0x140ba5900: mov r12, r8
    r12 = v9198;

    // 0x140ba5925: mov r8, r9
    r8 = v9088;

    // 0x140ba5928: mov r10, r9
    r10 = v9088;

    // 0x140ba592f: xor r8, rdi
    r8 = v9249;

    // 0x140ba5936: mov rcx, r8
    rcx = v9273;

    // 0x140ba593d: mov r9, r8
    r9 = v9273;

    // 0x140ba5977: mov r8, r10
    r8 = v9253;

    // 0x140ba597a: xor r8, rdi
    r8 = v9359;

    // 0x140ba5981: mov rcx, r8
    rcx = v9370;

    // 0x140ba5988: mov r9, r8
    r9 = v9370;

    // 0x140ba59d5: imul rsi, r14
    rsi = v9206;

    // 0x140ba59e0: add rcx, rdx
    rcx = v9443;

    // 0x140ba59fb: mov r12, qword ptr [rbp - 0x20]
    r12 = v7935;

    // 0x140ba5a02: mov rcx, r15
    rcx = v9202;

    // 0x140ba5a27: mov r10, rax
    r10 = v9524;

    // 0x140ba5a2a: xor r10, r8
    r10 = v9576;

    // 0x140ba5a31: mov rcx, r10
    rcx = v9587;

    // 0x140ba5a38: mov rdi, r10
    rdi = v9587;

    // 0x140ba5a4c: mov rbx, rax
    rbx = v9524;

    // 0x140ba5a4f: xor rbx, r11
    rbx = v9616;

    // 0x140ba5a56: mov rcx, rbx
    rcx = v9627;

    // 0x140ba5a5d: mov rsi, rbx
    rsi = v9627;

    // 0x140ba5a96: mov r10, rax
    r10 = v9524;

    // 0x140ba5a99: xor r10, rdi
    r10 = v9694;

    // 0x140ba5aa0: mov rcx, r10
    rcx = v9716;

    // 0x140ba5aa7: mov r11, r10
    r11 = v9716;

    // 0x140ba5ad6: xor rax, r10
    rax = v9783;

    // 0x140ba5add: mov rcx, rax
    rcx = v9792;

    // 0x140ba5ae4: mov rbx, rax
    rbx = v9792;

    // 0x140ba5b17: mov r11, rax
    r11 = v9865;

    // 0x140ba5b22: or rdi, r8
    rdi = v9687;

    // 0x140ba5b4b: imul r15, r14
    r15 = v9568;

    // 0x140ba5b56: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8473;

    // 0x140ba5b5d: add rdx, rcx
    rdx = v9966;

    // 0x140ba5b71: mov rdi, qword ptr [rbp - 0x58]
    rdi = v9539;

    // 0x140ba5b85: imul rdx, r14
    rdx = v10014;

    // 0x140ba5bb0: add r11, rax
    r11 = v10065;

    // 0x140ba5bcd: mov r10, r12
    r10 = v9528;

    // 0x140ba5bf8: add rcx, rdx
    rcx = v10129;

    // 0x140ba5c09: mov rax, qword ptr [rbp - 0xd8]
    rax = v8568;

    // 0x140ba5c10: mov rsi, rax
    rsi = v10162;

    // 0x140ba5c13: xor rsi, rdx
    rsi = v10160;

    // 0x140ba5c1a: mov rcx, rsi
    rcx = v10173;

    // 0x140ba5c21: mov r8, rsi
    r8 = v10173;

    // 0x140ba5c35: mov rbx, rax
    rbx = v10162;

    // 0x140ba5c38: mov r9, rax
    r9 = v10162;

    // 0x140ba5c3b: xor rbx, rdi
    rbx = v10202;

    // 0x140ba5c42: mov rcx, rbx
    rcx = v10215;

    // 0x140ba5c49: mov rax, rbx
    rax = v10215;

    // 0x140ba5c6b: mov rsi, r9
    rsi = v10206;

    // 0x140ba5c6e: xor rsi, rdx
    rsi = v10266;

    // 0x140ba5c75: mov rcx, rsi
    rcx = v10277;

    // 0x140ba5c7c: mov rdi, rsi
    rdi = v10277;

    // 0x140ba5c9a: mov rsi, r9
    rsi = v10206;

    // 0x140ba5c9d: xor rsi, rdx
    rsi = v10324;

    // 0x140ba5ca4: mov rcx, rsi
    rcx = v10335;

    // 0x140ba5cab: mov rbx, rsi
    rbx = v10335;

    // 0x140ba5d02: mov rbx, r9
    rbx = v10206;

    // 0x140ba5d05: xor rbx, rdi
    rbx = v10444;

    // 0x140ba5d0c: mov rcx, rbx
    rcx = v10455;

    // 0x140ba5d13: mov r12, rbx
    r12 = v10455;

    // 0x140ba5d45: mov rdi, qword ptr [rbp - 0x88]
    rdi = v9524;

    // 0x140ba5d4c: xor rdi, rax
    rdi = v10521;

    // 0x140ba5d53: mov rcx, rdi
    rcx = v10532;

    // 0x140ba5d5a: mov r9, rdi
    r9 = v10532;

    // 0x140ba5d95: sub rdi, rsi
    rdi = v10632;

    // 0x140ba5d9c: add rdi, rsi
    rdi = v10608;

    // 0x140ba5d9f: mov rax, r9
    rax = v10590;

    // 0x140ba5da2: sub rax, rdi
    rax = v10654;

    // 0x140ba5dbc: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v8261;

    // 0x140ba5dc3: mov rbx, rdx
    rbx = v10676;

    // 0x140ba5dc6: xor rbx, r8
    rbx = v10674;

    // 0x140ba5dcd: mov rcx, rbx
    rcx = v10687;

    // 0x140ba5dd4: mov rax, rbx
    rax = v10687;

    // 0x140ba5de8: mov rsi, rdx
    rsi = v10676;

    // 0x140ba5deb: mov r15, rdx
    r15 = v10676;

    // 0x140ba5dee: xor rsi, r12
    rsi = v10716;

    // 0x140ba5df5: mov rcx, rsi
    rcx = v10729;

    // 0x140ba5dfc: mov rdx, rsi
    rdx = v10729;

    // 0x140ba5e14: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9905;

    // 0x140ba5e4e: mov rsi, r15
    rsi = v10720;

    // 0x140ba5e51: xor rsi, rax
    rsi = v10839;

    // 0x140ba5e58: mov rcx, rsi
    rcx = v10850;

    // 0x140ba5e5f: mov r8, rsi
    r8 = v10850;

    // 0x140ba5e8c: mov rsi, qword ptr [rbp - 0x48]
    rsi = v9974;

    // 0x140ba5eb1: mov rsi, r15
    rsi = v10720;

    // 0x140ba5eb4: xor rsi, rax
    rsi = v10942;

    // 0x140ba5ebb: mov rcx, rsi
    rcx = v10953;

    // 0x140ba5ec2: mov r8, rsi
    r8 = v10953;

    // 0x140ba5ed6: mov r9, qword ptr [rbp - 0x70]
    r9 = v10141;

    // 0x140ba5f15: mov r8, r15
    r8 = v10720;

    // 0x140ba5f18: xor r8, rsi
    r8 = v11059;

    // 0x140ba5f1f: mov rcx, r8
    rcx = v11070;

    // 0x140ba5f26: mov r10, r8
    r10 = v11070;

    // 0x140ba5f3e: mov rcx, r10
    rcx = v11110;

    // 0x140ba5f41: sub rcx, rdi
    rcx = v11128;

    // 0x140ba5f44: sub rcx, r14
    rcx = v11130;

    // 0x140ba5f5e: mov rsi, qword ptr [rbp - 0x68]
    rsi = v9088;

    // 0x140ba5f62: xor rsi, rdx
    rsi = v11156;

    // 0x140ba5f69: mov rcx, rsi
    rcx = v11167;

    // 0x140ba5f70: mov r11, rsi
    r11 = v11167;

    // 0x140ba5f99: sub r11, rdi
    r11 = v11207;

    // 0x140ba5f9c: mov rax, r11
    rax = v11249;

    // 0x140ba5f9f: sub rax, r14
    rax = v11257;

    // 0x140ba5fa2: sub rax, r9
    rax = v11259;

    // 0x140ba5fbc: mov rdx, r15
    rdx = v10720;

    // 0x140ba5fbf: xor rdx, rax
    rdx = v11285;

    // 0x140ba5fc6: mov rcx, rdx
    rcx = v11296;

    // 0x140ba5fcd: mov r10, rdx
    r10 = v11296;

    // 0x140ba5fec: mov rax, qword ptr [rbp - 0x10]
    rax = v9471;

    // 0x140ba6002: mov rax, r10
    rax = v11336;

    // 0x140ba6005: mov rbx, r10
    rbx = v11336;

    // 0x140ba6008: sub rax, rdi
    rax = v11385;

    // 0x140ba600b: sub rax, r14
    rax = v11389;

    // 0x140ba600e: sub rax, r9
    rax = v11397;

    // 0x140ba6011: sub rax, r8
    rax = v11405;

    // 0x140ba6021: mov r10, qword ptr [rbp - 0x80]
    r10 = v8598;

    // 0x140ba602b: mov r13, qword ptr [rbp - 0x20]
    r13 = v7935;

    // 0x140ba603e: mov r12, qword ptr [rbp - 0x58]
    r12 = v10590;

    // 0x140ba6057: sub r12, rdi
    r12 = v11482;

    // 0x140ba605a: sub r12, r14
    r12 = v11501;

    // 0x140ba605d: sub r12, r9
    r12 = v11509;

    // 0x140ba6060: sub r12, r8
    r12 = v11517;

    // 0x140ba6063: sub r12, rdx
    r12 = v11525;

    // 0x140ba6073: mov r12, qword ptr [rbp - 0x38]
    r12 = v9905;

    // 0x140ba608f: sub r11, r14
    r11 = v11590;

    // 0x140ba6092: sub r11, r9
    r11 = v11598;

    // 0x140ba6095: sub r11, r8
    r11 = v11606;

    // 0x140ba6098: sub r11, rdx
    r11 = v11614;

    // 0x140ba609b: sub r11, rax
    r11 = v11622;

    // 0x140ba60ab: add rdi, qword ptr [rbp - 0xe0]
    rdi = v8434;

    // 0x140ba60b2: add rdi, r14
    rdi = v11648;

    // 0x140ba60b5: add rdi, r9
    rdi = v11656;

    // 0x140ba60b8: add rdi, r8
    rdi = v11664;

    // 0x140ba60bb: add rdi, rdx
    rdi = v11672;

    // 0x140ba60be: add rdi, rax
    rdi = v11680;

    // 0x140ba60e7: add rdx, rcx
    rdx = v11698;

    // 0x140ba610c: mov r9, rdx
    r9 = v11793;

    // 0x140ba6120: mov rax, r13
    rax = v11442;

    // 0x140ba6146: mov rsi, qword ptr [rbp - 0x68]
    rsi = v9088;

    // 0x140ba614d: mov r8, qword ptr [rbp - 0xc8]
    r8 = v10561;

    // 0x140ba617d: sub r11, rsi
    r11 = v11920;

    // 0x140ba6180: add r9, r11
    r9 = v11911;

    // 0x140ba6183: add r11, qword ptr [rbp - 0x78]
    r11 = v8447;

    // 0x140ba6187: add rdi, rsi
    rdi = v11875;

    // 0x140ba618a: mov rax, r9
    rax = v11932;

    // 0x140ba618d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v10614;

    // 0x140ba6195: sub r11, rax
    r11 = v11940;

    // 0x140ba6198: sub r9, rax
    r9 = v11932;

    // 0x140ba619b: add rdi, rax
    rdi = v11960;

    // 0x140ba619e: mov r10, qword ptr [rbp - 0x10]
    r10 = v11356;

    // 0x140ba61a2: mov rbx, qword ptr [rbp - 0x50]
    rbx = v11227;

    // 0x140ba61a6: or r10, rbx
    r10 = v11990;

    // 0x140ba61a9: mov r8, qword ptr [rbp - 0xb8]
    r8 = v10782;

    // 0x140ba61b0: mov r15, r8
    r15 = v11999;

    // 0x140ba61b3: or r15, r10
    r15 = v11992;

    // 0x140ba61ba: mov rsi, r15
    rsi = v12003;

    // 0x140ba61c5: sub r9, rsi
    r9 = v11972;

    // 0x140ba61c8: sub r11, rsi
    r11 = v11964;

    // 0x140ba61cb: add rdi, rsi
    rdi = v12034;

    // 0x140ba61ce: mov r13, qword ptr [rbp - 0x48]
    r13 = v11435;

    // 0x140ba61d6: sub r11, r9
    r11 = v12046;

    // 0x140ba61d9: add rdi, r9
    rdi = v12064;

    // 0x140ba61dc: mov rax, qword ptr [rbp - 0x28]
    rax = v11733;

    // 0x140ba61e0: mov rsi, rax
    rsi = v12084;

    // 0x140ba61e3: or rsi, r12
    rsi = v11553;

    // 0x140ba61f1: add rdi, r11
    rdi = v12106;

    // 0x140ba61f4: mov r12, qword ptr [rbp - 0x98]
    r12 = v8067;

    // 0x140ba61fb: mov rsi, qword ptr [rbp - 0x60]
    rsi = v11755;

    // 0x140ba6208: mov rdi, qword ptr [rbp - 0x88]
    rdi = v9524;

    // 0x140ba620f: mov r14, qword ptr [rbp - 0x100]
    r14 = v10918;

    // 0x140ba6216: sub rdi, r14
    rdi = v12144;

    // 0x140ba6219: or r8, rdx
    r8 = v11958;

    // 0x140ba6220: mov r11, qword ptr [rbp - 0x128]
    r11 = v8460;

    // 0x140ba6227: sub r11, r14
    r11 = v12167;

    // 0x140ba622a: sub r11, r8
    r11 = v12169;

    // 0x140ba622d: sub rdi, r8
    rdi = v12148;

    // 0x140ba6230: add r8, r14
    r8 = v12146;

    // 0x140ba6233: mov r9, r11
    r9 = v12177;

    // 0x140ba623a: add r8, r9
    r8 = v12203;

    // 0x140ba623d: sub rdi, r9
    rdi = v12185;

    // 0x140ba6240: sub r11, r9
    r11 = v12177;

    // 0x140ba6247: add r8, rdi
    r8 = v12231;

    // 0x140ba624a: sub r11, rdi
    r11 = v12223;

    // 0x140ba6251: add r11, r8
    r11 = v12235;

    // 0x140ba6254: mov r10, r12
    r10 = v12118;

    // 0x140ba625c: mov rax, qword ptr [rbp - 0x68]
    rax = v9088;

    // 0x140ba6260: mov rdi, rax
    rdi = v12276;

    // 0x140ba6288: or r8, rdi
    r8 = v12320;

    // 0x140ba628b: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v10561;

    // 0x140ba6292: mov rdi, rcx
    rdi = v12343;

    // 0x140ba62b5: add r9, r8
    r9 = v12336;

    // 0x140ba62b8: sub r11, r8
    r11 = v12359;

    // 0x140ba62bb: mov rax, r14
    rax = v12146;

    // 0x140ba62be: add rax, r11
    rax = v12371;

    // 0x140ba62c1: add r11, qword ptr [rbp - 0x130]
    r11 = v8499;

    // 0x140ba62c8: mov rdi, rax
    rdi = v12381;

    // 0x140ba62cb: mov r12, rdx
    r12 = v11958;

    // 0x140ba62d2: add r9, rdi
    r9 = v12401;

    // 0x140ba62d5: sub r11, rdi
    r11 = v12389;

    // 0x140ba62d8: sub rax, rdi
    rax = v12381;

    // 0x140ba62db: mov rdi, r11
    rdi = v12413;

    // 0x140ba62e2: add r9, rdi
    r9 = v12431;

    // 0x140ba62e5: sub rax, rdi
    rax = v12421;

    // 0x140ba62e8: sub r11, rdi
    r11 = v12413;

    // 0x140ba62ef: add r9, rax
    r9 = v12459;

    // 0x140ba62f2: sub r11, rax
    r11 = v12451;

    // 0x140ba62f5: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v12088;

    // 0x140ba6300: add r11, r9
    r11 = v12463;

    // 0x140ba6314: mov rax, qword ptr [rbp - 0xf0]
    rax = v11818;

    // 0x140ba6322: mov r14, rcx
    r14 = v12343;

    // 0x140ba6325: add r8, rax
    r8 = v12506;

    // 0x140ba6328: mov rdx, qword ptr [rbp - 0x18]
    rdx = v11838;

    // 0x140ba633c: mov rdx, rdi
    rdx = v12542;

    // 0x140ba6343: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v10782;

    // 0x140ba634a: mov r10, rcx
    r10 = v12556;

    // 0x140ba634d: or r10, rbx
    r10 = v11990;

    // 0x140ba6350: mov r11, qword ptr [rbp - 0xd0]
    r11 = v8261;

    // 0x140ba635a: sub r11, rdx
    r11 = v12569;

    // 0x140ba636e: mov rax, qword ptr [rbp - 0x68]
    rax = v9088;

    // 0x140ba6375: sub rax, rdx
    rax = v12601;

    // 0x140ba6378: sub rax, r10
    rax = v12609;

    // 0x140ba637e: sub rdi, rdx
    rdi = v12542;

    // 0x140ba6381: add rdx, r8
    rdx = v12522;

    // 0x140ba6384: sub rdi, r10
    rdi = v12633;

    // 0x140ba6387: sub r11, r10
    r11 = v12587;

    // 0x140ba638a: add rdx, r10
    rdx = v12641;

    // 0x140ba638d: mov r8, rax
    r8 = v12625;

    // 0x140ba6395: sub rdi, r8
    rdi = v12649;

    // 0x140ba6398: sub r11, r8
    r11 = v12657;

    // 0x140ba639b: sub rax, r8
    rax = v12625;

    // 0x140ba639e: add rdx, r8
    rdx = v12665;

    // 0x140ba63a5: sub r11, rdi
    r11 = v12687;

    // 0x140ba63a8: sub rax, rdi
    rax = v12695;

    // 0x140ba63ab: add rdx, rdi
    rdx = v12703;

    // 0x140ba63b3: sub rax, r11
    rax = v12723;

    // 0x140ba63b6: add rdx, r11
    rdx = v12731;

    // 0x140ba63cb: add rdi, rax
    rdi = v12761;

    // 0x140ba63ce: mov r8, qword ptr [rbp - 0x98]
    r8 = v8067;

    // 0x140ba63dc: mov rdx, r12
    rdx = v12399;

    // 0x140ba63df: or rdx, r13
    rdx = v12062;

    // 0x140ba63e2: or rdx, r14
    rdx = v12520;

    // 0x140ba63e5: mov r9, r14
    r9 = v12520;

    // 0x140ba63e8: or rdx, qword ptr [rbp - 0x78]
    rdx = v11992;

    // 0x140ba63ec: mov rax, qword ptr [rbp - 0x138]
    rax = v8514;

    // 0x140ba63f3: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v8568;

    // 0x140ba63fa: sub rax, rdi
    rax = v12819;

    // 0x140ba63fd: or rdx, rcx
    rdx = v12556;

    // 0x140ba6400: mov r14, rcx
    r14 = v12556;

    // 0x140ba6403: or rdx, rsi
    rdx = v12479;

    // 0x140ba6406: mov rbx, rsi
    rbx = v12479;

    // 0x140ba640d: add rdx, rdi
    rdx = v12821;

    // 0x140ba6417: mov r12, r8
    r12 = v12781;

    // 0x140ba643f: mov r8, qword ptr [rbp - 0x80]
    r8 = v11706;

    // 0x140ba6484: imul rdi, rax
    rdi = v13015;

    // 0x140ba6492: mul rdx
    rax = v13021;

    // 0x140ba6495: add rdx, rdi
    rdx = v13017;

    // 0x140ba64b2: mov rdx, qword ptr [rbp - 0x140]
    rdx = v8540;

    // 0x140ba64bd: mov r8, qword ptr [rbp - 0x148]
    r8 = v8527;

    // 0x140ba64cb: add rdx, r8
    rdx = v13064;

    // 0x140ba64ce: add rdx, rdi
    rdx = v13058;

    // 0x140ba6500: mov rdi, r9
    rdi = v12810;

    // 0x140ba6515: mov r11, qword ptr [rbp - 0x88]
    r11 = v9524;

    // 0x140ba653c: sub r10, r11
    r10 = v13156;

    // 0x140ba653f: add rax, r10
    rax = v13121;

    // 0x140ba6542: add r10, qword ptr [rbp - 0x150]
    r10 = v8553;

    // 0x140ba6549: mov rdi, rax
    rdi = v13168;

    // 0x140ba6551: sub r10, rdi
    r10 = v13176;

    // 0x140ba6554: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12003;

    // 0x140ba655c: sub rax, rdi
    rax = v13168;

    // 0x140ba655f: sub rax, rcx
    rax = v13204;

    // 0x140ba6566: sub r10, rcx
    r10 = v13190;

    // 0x140ba6569: sub r10, rax
    r10 = v13224;

    // 0x140ba6570: add r9, r11
    r9 = v13142;

    // 0x140ba6573: add r9, rdi
    r9 = v13186;

    // 0x140ba6576: add r9, rcx
    r9 = v13200;

    // 0x140ba6579: add r9, rax
    r9 = v13220;

    // 0x140ba657c: add r9, r10
    r9 = v13240;

    // 0x140ba657f: mov r11, r12
    r11 = v12872;

    // 0x140ba658a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10590;

    // 0x140ba658e: mov r10, qword ptr [rbp - 0x120]
    r10 = v10400;

    // 0x140ba65a5: mov r15, r14
    r15 = v12838;

    // 0x140ba65ac: mov rsi, qword ptr [rbp - 0x70]
    rsi = v11110;

    // 0x140ba65b3: sub rsi, rax
    rsi = v13327;

    // 0x140ba65c3: mov r12, qword ptr [rbp - 0x50]
    r12 = v11227;

    // 0x140ba65cb: mov rdi, qword ptr [rbp - 0x118]
    rdi = v11207;

    // 0x140ba65d9: mov rbx, qword ptr [rbp - 0x108]
    rbx = v11575;

    // 0x140ba65e0: sub rbx, rsi
    rbx = v13371;

    // 0x140ba65e6: sub rdi, rsi
    rdi = v13361;

    // 0x140ba65f6: add rsi, r10
    rsi = v13299;

    // 0x140ba65f9: mov rdi, qword ptr [rbp - 0x110]
    rdi = v11482;

    // 0x140ba6603: mov r14, qword ptr [rbp - 0x10]
    r14 = v11356;

    // 0x140ba660b: sub rdi, r9
    rdi = v13417;

    // 0x140ba661b: mov r13, qword ptr [rbp - 0x38]
    r13 = v11553;

    // 0x140ba6623: sub rbx, r9
    rbx = v13381;

    // 0x140ba6626: sub rbx, rsi
    rbx = v13455;

    // 0x140ba663d: add r10, rax
    r10 = v13481;

    // 0x140ba6640: add r10, rcx
    r10 = v13489;

    // 0x140ba6643: add r10, r9
    r10 = v13497;

    // 0x140ba6646: add r10, rsi
    r10 = v13505;

    // 0x140ba6656: mov rbx, qword ptr [rbp - 0x28]
    rbx = v11733;

    // 0x140ba665e: add rax, rdi
    rax = v13523;

    // 0x140ba6672: lea rsi, [r8 + rax]
    rsi = v13556;

    // 0x140ba667b: sub r8, rsi
    r8 = v13138;

    // 0x140ba6688: lea rdi, [r8 + rcx]
    rdi = v13572;

    // 0x140ba6690: sub r8, rdi
    r8 = v13564;

    // 0x140ba669d: add r9, r8
    r9 = v13588;

    // 0x140ba66a4: sub r8, r9
    r8 = v13580;

    // 0x140ba66b1: lea r10, [r8 + r11]
    r10 = v13610;

    // 0x140ba66b9: sub r8, r10
    r8 = v13602;

    // 0x140ba66bc: add rax, r8
    rax = v13556;

    // 0x140ba66c4: sub r8, rax
    r8 = v13618;

    // 0x140ba66c7: add rcx, r8
    rcx = v13572;

    // 0x140ba66ce: sub r8, rcx
    r8 = v13638;

    // 0x140ba66d1: add r8, r11
    r8 = v13610;

    // 0x140ba66d8: add rdx, qword ptr [rbp - 0x90]
    rdx = v8486;

    // 0x140ba66df: add rdx, rsi
    rdx = v13678;

    // 0x140ba66e2: add rdx, rdi
    rdx = v13686;

    // 0x140ba66e5: add rdx, r9
    rdx = v13694;

    // 0x140ba66e8: add rdx, r10
    rdx = v13702;

    // 0x140ba66eb: add rdx, rax
    rdx = v13710;

    // 0x140ba66ee: add rdx, rcx
    rdx = v13718;

    // 0x140ba66f1: add rdx, r8
    rdx = v13726;

    // 0x140ba6705: mov r12, qword ptr [rbp - 0x98]
    r12 = v8067;

    // 0x140ba6713: pop rbp
    rbp = v7904;

    // 0x14046ff6f: mov rsp, r12
    rsp = v13760;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12110;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12255;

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
    rsi = v7100;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12485;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12773;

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
    rbx = v12853;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7375;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13276;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13794;

    // 0x14014ff7b: mov rax, rcx
    rax = v13788;

    // 0x14014ff88: mov r10, rsi
    r10 = v13922;

    // 0x14014ff8b: imul r10, r8
    r10 = 0x0;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13930;

    // 0x14014ff96: mov rcx, r10
    rcx = v13930;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13844;

    // 0x14014ffa3: xor rbx, r10
    rbx = v13952;

    // 0x14014ffaa: xor rbx, rsi
    rbx = v13968;

    // 0x14014ffb1: or rax, r9
    rax = v13818;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffe8: xor rcx, rsi
    rcx = v14017;

    // 0x14014ffeb: xor rcx, rdx
    rcx = v14019;

    // 0x140150003: sub r9, rdx
    r9 = v14039;

    // 0x140150006: mov rdx, rax
    rdx = v13986;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t183;
    *(uint8_t*)0x7fff001fee4e = t184;
    *(uint8_t*)0x7fff001fee4d = t185;
    *(uint8_t*)0x7fff001fee4c = t186;
    *(uint8_t*)0x7fff001fee4b = t187;
    *(uint8_t*)0x7fff001fee4a = t188;
    *(uint8_t*)0x7fff001fee49 = t189;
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
    *(uint8_t*)0x7fff001fee77 = t190;
    *(uint8_t*)0x7fff001fee76 = t191;
    *(uint8_t*)0x7fff001fee75 = t192;
    *(uint8_t*)0x7fff001fee74 = t193;
    *(uint8_t*)0x7fff001fee73 = t194;
    *(uint8_t*)0x7fff001fee72 = t195;
    *(uint8_t*)0x7fff001fee71 = t196;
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
    *(uint8_t*)0x7fff001fee97 = t197;
    *(uint8_t*)0x7fff001fee96 = t198;
    *(uint8_t*)0x7fff001fee95 = t199;
    *(uint8_t*)0x7fff001fee94 = t200;
    *(uint8_t*)0x7fff001fee93 = t201;
    *(uint8_t*)0x7fff001fee92 = t202;
    *(uint8_t*)0x7fff001fee91 = t203;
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
    *(uint8_t*)0x7fff001feecf = t204;
    *(uint8_t*)0x7fff001feece = t205;
    *(uint8_t*)0x7fff001feecd = t206;
    *(uint8_t*)0x7fff001feecc = t207;
    *(uint8_t*)0x7fff001feecb = t208;
    *(uint8_t*)0x7fff001feeca = t209;
    *(uint8_t*)0x7fff001feec9 = t210;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t211;
    *(uint8_t*)0x7fff001fee26 = t212;
    *(uint8_t*)0x7fff001fee25 = t213;
    *(uint8_t*)0x7fff001fee24 = t214;
    *(uint8_t*)0x7fff001fee23 = t215;
    *(uint8_t*)0x7fff001fee22 = t216;
    *(uint8_t*)0x7fff001fee21 = t217;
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
    *(uint8_t*)0x7fff001fef2f = t218;
    *(uint8_t*)0x7fff001fef2e = t219;
    *(uint8_t*)0x7fff001fef2d = t220;
    *(uint8_t*)0x7fff001fef2c = t221;
    *(uint8_t*)0x7fff001fef2b = t222;
    *(uint8_t*)0x7fff001fef2a = t223;
    *(uint8_t*)0x7fff001fef29 = t224;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t225;
    *(uint8_t*)0x7fff001fef3e = t226;
    *(uint8_t*)0x7fff001fef3d = t227;
    *(uint8_t*)0x7fff001fef3c = t228;
    *(uint8_t*)0x7fff001fef3b = t229;
    *(uint8_t*)0x7fff001fef3a = t230;
    *(uint8_t*)0x7fff001fef39 = t231;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t232;
    *(uint8_t*)0x7fff001fef46 = t233;
    *(uint8_t*)0x7fff001fef45 = t234;
    *(uint8_t*)0x7fff001fef44 = t235;
    *(uint8_t*)0x7fff001fef43 = t236;
    *(uint8_t*)0x7fff001fef42 = t237;
    *(uint8_t*)0x7fff001fef41 = t238;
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
    *(uint8_t*)0x7fff001fef67 = t239;
    *(uint8_t*)0x7fff001fef66 = t240;
    *(uint8_t*)0x7fff001fef65 = t241;
    *(uint8_t*)0x7fff001fef64 = t242;
    *(uint8_t*)0x7fff001fef63 = t243;
    *(uint8_t*)0x7fff001fef62 = t244;
    *(uint8_t*)0x7fff001fef61 = t245;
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
    *(uint8_t*)0x7fff001fef97 = t246;
    *(uint8_t*)0x7fff001fef96 = t247;
    *(uint8_t*)0x7fff001fef95 = t248;
    *(uint8_t*)0x7fff001fef94 = t249;
    *(uint8_t*)0x7fff001fef93 = t250;
    *(uint8_t*)0x7fff001fef92 = t251;
    *(uint8_t*)0x7fff001fef91 = t252;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t253;
    *(uint8_t*)0x7fff001fef9e = t254;
    *(uint8_t*)0x7fff001fef9d = t255;
    *(uint8_t*)0x7fff001fef9c = t256;
    *(uint8_t*)0x7fff001fef9b = t257;
    *(uint8_t*)0x7fff001fef9a = t258;
    *(uint8_t*)0x7fff001fef99 = t259;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t260;
    *(uint8_t*)0x7fff001fefb6 = t261;
    *(uint8_t*)0x7fff001fefb5 = t262;
    *(uint8_t*)0x7fff001fefb4 = t263;
    *(uint8_t*)0x7fff001fefb3 = t264;
    *(uint8_t*)0x7fff001fefb2 = t265;
    *(uint8_t*)0x7fff001fefb1 = t266;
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

    // 0x14042933d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142206e90: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142206ea1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1421e6d6e: push rbp
    *(uint8_t*)0x7fff001fee37 = t239;
    *(uint8_t*)0x7fff001fee36 = t240;
    *(uint8_t*)0x7fff001fee35 = t241;
    *(uint8_t*)0x7fff001fee34 = t242;
    *(uint8_t*)0x7fff001fee33 = t243;
    *(uint8_t*)0x7fff001fee32 = t244;
    *(uint8_t*)0x7fff001fee31 = t245;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1421e6d7d: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x1421e6d86: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t267;
    *(uint8_t*)0x7fff001fed56 = t268;
    *(uint8_t*)0x7fff001fed55 = t269;
    *(uint8_t*)0x7fff001fed54 = t270;
    *(uint8_t*)0x7fff001fed53 = t271;
    *(uint8_t*)0x7fff001fed52 = t272;
    *(uint8_t*)0x7fff001fed51 = t273;
    *(uint64_t*)0x7fff001fed50 = v2805;

    // 0x1421e6d95: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v2818;

    // 0x1421e6db8: cmp r11, rax
    *(bytes<0>*)<sym> = 0xfb04ccb92e65d4d7;

    // 0x1421e6dcb: cmp r11, rax
    *(bytes<0>*)<sym> = 0xfb04ccb92e65d4d8;

    // 0x1421e6dd5: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2873;

    // 0x1421e6de5: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa5469af1978656a;

    // 0x1421e6dec: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2905;

    // 0x1421e6dfc: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa5469af19786569;

    // 0x1421e6e03: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v2935;

    // 0x1421e6e36: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t274;
    *(uint8_t*)0x7fff001fed5e = t275;
    *(uint8_t*)0x7fff001fed5d = t276;
    *(uint8_t*)0x7fff001fed5c = t277;
    *(uint8_t*)0x7fff001fed5b = t278;
    *(uint8_t*)0x7fff001fed5a = t279;
    *(uint8_t*)0x7fff001fed59 = t280;
    *(uint64_t*)0x7fff001fed58 = v2991;

    // 0x1421e6e48: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3020;

    // 0x1421e6e57: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t281;
    *(uint8_t*)0x7fff001fed4e = t282;
    *(uint8_t*)0x7fff001fed4d = t283;
    *(uint8_t*)0x7fff001fed4c = t284;
    *(uint8_t*)0x7fff001fed4b = t285;
    *(uint8_t*)0x7fff001fed4a = t286;
    *(uint8_t*)0x7fff001fed49 = t287;
    *(uint64_t*)0x7fff001fed48 = v3033;

    // 0x1421e6e66: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3046;

    // 0x1421e6e72: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v3059;

    // 0x1421e6e89: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t288;
    *(uint8_t*)0x7fff001fedc6 = t289;
    *(uint8_t*)0x7fff001fedc5 = t290;
    *(uint8_t*)0x7fff001fedc4 = t291;
    *(uint8_t*)0x7fff001fedc3 = t292;
    *(uint8_t*)0x7fff001fedc2 = t293;
    *(uint8_t*)0x7fff001fedc1 = t294;
    *(uint64_t*)0x7fff001fedc0 = v3074;

    // 0x1421e6e95: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t295;
    *(uint8_t*)0x7fff001fedce = t296;
    *(uint8_t*)0x7fff001fedcd = t297;
    *(uint8_t*)0x7fff001fedcc = t298;
    *(uint8_t*)0x7fff001fedcb = t299;
    *(uint8_t*)0x7fff001fedca = t300;
    *(uint8_t*)0x7fff001fedc9 = t301;
    *(uint64_t*)0x7fff001fedc8 = v3087;

    // 0x1421e6ea1: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t302;
    *(uint8_t*)0x7fff001fed36 = t303;
    *(uint8_t*)0x7fff001fed35 = t304;
    *(uint8_t*)0x7fff001fed34 = t305;
    *(uint8_t*)0x7fff001fed33 = t306;
    *(uint8_t*)0x7fff001fed32 = t307;
    *(uint8_t*)0x7fff001fed31 = t308;
    *(uint64_t*)0x7fff001fed30 = v3100;

    // 0x1421e6ec6: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v2831;

    // 0x1421e6f5d: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421e6f70: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3115;

    // 0x1421e6f96: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3267;

    // 0x1421e6fa6: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421e6fd1: mov dword ptr [rbp - 0x38], esi
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x1421e6fea: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421e70e3: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3657;

    // 0x1421e7119: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3753;

    // 0x1421e7175: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421e7182: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3959;

    // 0x1421e71cc: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed83 = 0x42;
    *(uint8_t*)0x7fff001fed82 = 0x4b;
    *(uint8_t*)0x7fff001fed81 = 0x80;
    *(uint64_t*)0x7fff001fed80 = v4074;

    // 0x1421e7224: cmp esi, ecx
    *(bytes<0>*)<sym> = 0xf4da3d10;

    // 0x1421e7230: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x25dd613;

    // 0x1421e723d: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1421e7263: cmp edi, eax
    *(bytes<0>*)<sym> = 0xfb4453da;

    // 0x1421e7290: cmp r14d, r12d
    *(bytes<0>*)<sym> = 0x1c5b90d;

    // 0x1421e7297: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1c5b90d;

    // 0x1421e72a9: cmp ebx, 0x75a626a
    *(bytes<0>*)<sym> = 0xfa6b56a3;

    // 0x1421e72b5: cmp ecx, 0x1a6b56a3
    *(bytes<0>*)<sym> = 0xfa6b56a3;

    // 0x1421e72d4: cmp esi, ecx
    *(bytes<0>*)<sym> = 0xeb2952ba;

    // 0x1421e72df: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0xb2952ba;

    // 0x1421e7342: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v4584;

    // 0x1421e7378: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4647;

    // 0x1421e74a4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb4aba8837b7bb0df;

    // 0x1421e74b4: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v5009;

    // 0x1421e74ee: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v5080;

    // 0x1421e7510: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5125;

    // 0x1421e7618: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v5431;

    // 0x1421e7639: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5478;

    // 0x1421e766e: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v5549;

    // 0x1421e774f: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v5814;

    // 0x1421e7759: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v5786;

    // 0x1421e7770: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5850;

    // 0x1421e777b: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t309;
    *(uint8_t*)0x7fff001fed96 = t310;
    *(uint8_t*)0x7fff001fed95 = t311;
    *(uint8_t*)0x7fff001fed94 = t312;
    *(uint8_t*)0x7fff001fed93 = t313;
    *(uint8_t*)0x7fff001fed92 = t314;
    *(uint8_t*)0x7fff001fed91 = t315;
    *(uint64_t*)0x7fff001fed90 = v5867;

    // 0x1421e77c6: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t316;
    *(uint8_t*)0x7fff001fed9e = t317;
    *(uint8_t*)0x7fff001fed9d = t318;
    *(uint8_t*)0x7fff001fed9c = t319;
    *(uint8_t*)0x7fff001fed9b = t320;
    *(uint8_t*)0x7fff001fed9a = t321;
    *(uint8_t*)0x7fff001fed99 = t322;
    *(uint64_t*)0x7fff001fed98 = v5961;

    // 0x1421e77fa: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6023;

    // 0x1421e7808: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t323;
    *(uint8_t*)0x7fff001fedf6 = t324;
    *(uint8_t*)0x7fff001fedf5 = t325;
    *(uint8_t*)0x7fff001fedf4 = t326;
    *(uint8_t*)0x7fff001fedf3 = t327;
    *(uint8_t*)0x7fff001fedf2 = t328;
    *(uint8_t*)0x7fff001fedf1 = t329;
    *(uint64_t*)0x7fff001fedf0 = v6052;

    // 0x1421e783d: sub r8d, r12d
    *(bytes<0>*)<sym> = t330;

    // 0x1421e7840: mov r9d, r12d
    *(bytes<0>*)<sym> = t331;

    // 0x1421e7843: neg r9d
    *(bytes<0>*)<sym> = t332;

    // 0x1421e7846: and r8d, r11d
    *(bytes<0>*)<sym> = t333;

    // 0x1421e7865: cmp edx, r8d
    *(bytes<0>*)<sym> = t334;

    // 0x1421e786d: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = t335;

    // 0x1421e7877: add r11d, edx
    *(bytes<0>*)<sym> = t336;

    // 0x1421e787a: mov r9d, ecx
    *(bytes<0>*)<sym> = t337;

    // 0x1421e787d: sub r9d, r11d
    *(bytes<0>*)<sym> = t338;

    // 0x1421e7883: and r10d, ebx
    *(bytes<0>*)<sym> = t339;

    // 0x1421e788d: neg r11d
    *(bytes<0>*)<sym> = t340;

    // 0x1421e7898: cmp r15d, r10d
    *(bytes<0>*)<sym> = t341;

    // 0x1421e789f: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = t342;

    // 0x1421e78b0: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = t343;

    // 0x1421e78cf: movzx ecx, al
    *(bytes<0>*)<sym> = t344;
    *(bytes<0>*)<sym> = t345;

    // 0x1421e7916: mov qword ptr [rcx + r10], r11
    *(uint64_t*)0x7fff001fed28 = v6443;

    // 0x1421e79de: cmp rbx, rcx
    *(bytes<0>*)<sym> = t346;

    // 0x1421e7a59: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6841;

    // 0x1421e7ad8: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v6906;

    // 0x1421e7ba1: mov qword ptr [rax], r11
    *(uint64_t*)0x7fff001fee40 = v7242;

    // 0x1421e7ba4: mov qword ptr [rax + 8], r8
    *(uint8_t*)0x7fff001fee4f = t347;
    *(uint8_t*)0x7fff001fee4e = t348;
    *(uint8_t*)0x7fff001fee4d = t349;
    *(uint8_t*)0x7fff001fee4c = t350;
    *(uint8_t*)0x7fff001fee4b = t351;
    *(uint8_t*)0x7fff001fee4a = t352;
    *(uint8_t*)0x7fff001fee49 = t353;
    *(uint64_t*)0x7fff001fee48 = v6988;

    // 0x1421e7ba8: mov qword ptr [rax + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t354;
    *(uint8_t*)0x7fff001fee76 = t355;
    *(uint8_t*)0x7fff001fee75 = t356;
    *(uint8_t*)0x7fff001fee74 = t357;
    *(uint8_t*)0x7fff001fee73 = t358;
    *(uint8_t*)0x7fff001fee72 = t359;
    *(uint8_t*)0x7fff001fee71 = t360;
    *(uint64_t*)0x7fff001fee70 = v7213;

    // 0x1421e7bac: mov qword ptr [rax + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t361;
    *(uint8_t*)0x7fff001feece = t362;
    *(uint8_t*)0x7fff001feecd = t363;
    *(uint8_t*)0x7fff001feecc = t364;
    *(uint8_t*)0x7fff001feecb = t365;
    *(uint8_t*)0x7fff001feeca = t366;
    *(uint8_t*)0x7fff001feec9 = t367;
    *(uint64_t*)0x7fff001feec8 = v7100;

    // 0x1421e7bb3: mov qword ptr [rax + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v7203;

    // 0x1421e7bc6: movzx eax, r10b
    *(bytes<0>*)<sym> = t368;
    *(bytes<0>*)<sym> = t369;

    // 0x1421e7bca: and edi, eax
    *(bytes<0>*)<sym> = t370;

    // 0x1421e7bd6: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t371;
    *(uint8_t*)0x7fff001fef96 = t372;
    *(uint8_t*)0x7fff001fef95 = t373;
    *(uint8_t*)0x7fff001fef94 = t374;
    *(uint8_t*)0x7fff001fef93 = t375;
    *(uint8_t*)0x7fff001fef92 = t376;
    *(uint8_t*)0x7fff001fef91 = t377;
    *(uint64_t*)0x7fff001fef90 = v7340;

    // 0x1421e7bfe: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t378;
    *(uint8_t*)0x7fff001fef9e = t379;
    *(uint8_t*)0x7fff001fef9d = t380;
    *(uint8_t*)0x7fff001fef9c = t381;
    *(uint8_t*)0x7fff001fef9b = t382;
    *(uint8_t*)0x7fff001fef9a = t383;
    *(uint8_t*)0x7fff001fef99 = t384;
    *(uint64_t*)0x7fff001fef98 = v7375;

    // 0x1421e7c67: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t385;
    *(uint8_t*)0x7fff001fefb6 = t386;
    *(uint8_t*)0x7fff001fefb5 = t387;
    *(uint8_t*)0x7fff001fefb4 = t388;
    *(uint8_t*)0x7fff001fefb3 = t389;
    *(uint8_t*)0x7fff001fefb2 = t390;
    *(uint8_t*)0x7fff001fefb1 = t391;
    *(uint64_t*)0x7fff001fefb0 = v7498;

    // 0x1421e7cf5: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7653;

    // 0x1421e7d07: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7672;

    // 0x1421e7d1f: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t392;
    *(uint8_t*)0x7fff001fefee = t393;
    *(uint8_t*)0x7fff001fefed = t394;
    *(uint8_t*)0x7fff001fefec = t395;
    *(uint8_t*)0x7fff001fefeb = t396;
    *(uint8_t*)0x7fff001fefea = t397;
    *(uint8_t*)0x7fff001fefe9 = t398;
    *(uint64_t*)0x7fff001fefe8 = v7695;

    // 0x140ba5495: push rbp
    *(uint8_t*)0x7fff001fee37 = t399;
    *(uint8_t*)0x7fff001fee36 = t400;
    *(uint8_t*)0x7fff001fee35 = t401;
    *(uint8_t*)0x7fff001fee34 = t402;
    *(uint8_t*)0x7fff001fee33 = t403;
    *(uint8_t*)0x7fff001fee32 = t404;
    *(uint8_t*)0x7fff001fee31 = t405;
    *(uint64_t*)0x7fff001fee30 = v7904;

    // 0x140ba54b8: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7935;

    // 0x140ba54d3: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xe41d41f2c259f71f;

    // 0x140ba54d6: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x140ba54e6: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xe41d41f2c259f720;

    // 0x140ba54ef: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7988;

    // 0x140ba5541: cmp rsi, rcx
    *(bytes<0>*)<sym> = v8060;

    // 0x140ba55c4: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ba55c7: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x140ba5602: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v8237;

    // 0x140ba5613: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ba5616: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140ba5659: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ba565c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v8067;

    // 0x140ba5669: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x5;
    *(uint8_t*)0x7fff001fed56 = 0xf5;
    *(uint8_t*)0x7fff001fed55 = 0x11;
    *(uint8_t*)0x7fff001fed54 = 0xed;
    *(uint8_t*)0x7fff001fed53 = 0x94;
    *(uint8_t*)0x7fff001fed52 = 0x18;
    *(uint8_t*)0x7fff001fed51 = 0x92;
    *(uint64_t*)0x7fff001fed50 = v8434;

    // 0x140ba5674: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t406;
    *(uint8_t*)0x7fff001fedbe = t407;
    *(uint8_t*)0x7fff001fedbd = t408;
    *(uint8_t*)0x7fff001fedbc = t409;
    *(uint8_t*)0x7fff001fedbb = t410;
    *(uint8_t*)0x7fff001fedba = t411;
    *(uint8_t*)0x7fff001fedb9 = t412;
    *(uint64_t*)0x7fff001fedb8 = v8447;

    // 0x140ba567c: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t413;
    *(uint8_t*)0x7fff001fed0e = t414;
    *(uint8_t*)0x7fff001fed0d = t415;
    *(uint8_t*)0x7fff001fed0c = t416;
    *(uint8_t*)0x7fff001fed0b = t417;
    *(uint8_t*)0x7fff001fed0a = t418;
    *(uint8_t*)0x7fff001fed09 = t419;
    *(uint64_t*)0x7fff001fed08 = v8460;

    // 0x140ba568a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8473;

    // 0x140ba5695: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v8486;

    // 0x140ba56a3: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t420;
    *(uint8_t*)0x7fff001fed06 = t421;
    *(uint8_t*)0x7fff001fed05 = t422;
    *(uint8_t*)0x7fff001fed04 = t423;
    *(uint8_t*)0x7fff001fed03 = t424;
    *(uint8_t*)0x7fff001fed02 = t425;
    *(uint8_t*)0x7fff001fed01 = t426;
    *(uint64_t*)0x7fff001fed00 = v8499;

    // 0x140ba56b8: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t427;
    *(uint8_t*)0x7fff001fecfe = t428;
    *(uint8_t*)0x7fff001fecfd = t429;
    *(uint8_t*)0x7fff001fecfc = t430;
    *(uint8_t*)0x7fff001fecfb = t431;
    *(uint8_t*)0x7fff001fecfa = t432;
    *(uint8_t*)0x7fff001fecf9 = t433;
    *(uint64_t*)0x7fff001fecf8 = v8514;

    // 0x140ba56c6: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v8527;

    // 0x140ba56d4: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v8540;

    // 0x140ba56e2: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t434;
    *(uint8_t*)0x7fff001fece6 = t435;
    *(uint8_t*)0x7fff001fece5 = t436;
    *(uint8_t*)0x7fff001fece4 = t437;
    *(uint8_t*)0x7fff001fece3 = t438;
    *(uint8_t*)0x7fff001fece2 = t439;
    *(uint8_t*)0x7fff001fece1 = t440;
    *(uint64_t*)0x7fff001fece0 = v8553;

    // 0x140ba56f7: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8568;

    // 0x140ba5702: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140ba5711: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v8598;

    // 0x140ba571f: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8261;

    // 0x140ba579e: shr r15d, 0xa
    *(bytes<0>*)<sym> = t441;

    // 0x140ba57c4: mov ecx, eax
    *(bytes<0>*)<sym> = t442;

    // 0x140ba57c9: mov eax, edx
    *(bytes<0>*)<sym> = t443;

    // 0x140ba5805: mov byte ptr [rdx + rdi], al
    *(uint8_t*)0x7fff001fecd0 = t444;
    *(uint8_t*)0x7fff001fecd0 = t444;

    // 0x140ba5888: cmp rsi, rcx
    *(bytes<0>*)<sym> = v9043;

    // 0x140ba5910: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ba5917: mov dword ptr [rbp - 0x60], r11d
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x140ba592b: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9088;

    // 0x140ba5951: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v9221;

    // 0x140ba5961: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ba596a: mov dword ptr [rbp - 0x40], edi
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x140ba59a8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ba59af: mov dword ptr [rbp - 0x3c], edi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint32_t*)0x7fff001fedf4 = 0x1;

    // 0x140ba59cb: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v9471;

    // 0x140ba5a09: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v9539;

    // 0x140ba5a8f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9524;

    // 0x140ba5abb: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v9674;

    // 0x140ba5b11: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ba5b1a: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140ba5b2b: mov dword ptr [rbp - 0xac], eax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x140ba5b34: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v9905;

    // 0x140ba5b60: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v9974;

    // 0x140ba5bfb: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v10141;

    // 0x140ba5cdc: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x7b;
    *(uint8_t*)0x7fff001fed16 = 0x43;
    *(uint8_t*)0x7fff001fed15 = 0x30;
    *(uint8_t*)0x7fff001fed14 = 0x6b;
    *(uint8_t*)0x7fff001fed13 = 0x55;
    *(uint8_t*)0x7fff001fed12 = 0x7d;
    *(uint8_t*)0x7fff001fed11 = 0xea;
    *(uint64_t*)0x7fff001fed10 = v10400;

    // 0x140ba5d34: cmp r12, rax
    *(bytes<0>*)<sym> = 0x45ae9e2f36c51c4d;

    // 0x140ba5d67: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10561;

    // 0x140ba5d79: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x24;
    *(uint8_t*)0x7fff001fedde = 0x34;
    *(uint8_t*)0x7fff001feddd = 0x61;
    *(uint8_t*)0x7fff001feddc = 0x47;
    *(uint8_t*)0x7fff001feddb = 0x62;
    *(uint8_t*)0x7fff001fedda = 0xe5;
    *(uint8_t*)0x7fff001fedd9 = 0x6c;
    *(uint64_t*)0x7fff001fedd8 = v10590;

    // 0x140ba5d87: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10614;

    // 0x140ba5e1b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10782;

    // 0x140ba5e35: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xf52c4c3075f768cc;

    // 0x140ba5e3e: mov dword ptr [rbp - 0xa8], esi
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x140ba5e7f: cmp r8, rax
    *(bytes<0>*)<sym> = 0xcc2f2115782b654d;

    // 0x140ba5e94: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10918;

    // 0x140ba5ea1: mov dword ptr [rbp - 0xa4], ecx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x140ba5eda: mov qword ptr [rcx + r11], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10984;

    // 0x140ba5efc: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1fb8b9c455b9fc89;

    // 0x140ba5f05: mov dword ptr [rbp - 0xa0], esi
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x140ba5f3a: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0xe4;
    *(uint8_t*)0x7fff001fedc6 = 0x7c;
    *(uint8_t*)0x7fff001fedc5 = 0x3a;
    *(uint8_t*)0x7fff001fedc4 = 0xe0;
    *(uint8_t*)0x7fff001fedc3 = 0xd2;
    *(uint8_t*)0x7fff001fedc2 = 0x71;
    *(uint8_t*)0x7fff001fedc1 = 0xc6;
    *(uint64_t*)0x7fff001fedc0 = v11110;

    // 0x140ba5f85: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x22;
    *(uint8_t*)0x7fff001fed1e = 0x1f;
    *(uint8_t*)0x7fff001fed1d = 0xd9;
    *(uint8_t*)0x7fff001fed1c = 0x15;
    *(uint8_t*)0x7fff001fed1b = 0xb8;
    *(uint8_t*)0x7fff001fed1a = 0x61;
    *(uint8_t*)0x7fff001fed19 = 0x6a;
    *(uint64_t*)0x7fff001fed18 = v11207;

    // 0x140ba5f91: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11227;

    // 0x140ba5ff3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11356;

    // 0x140ba5ff7: mov dword ptr [rbp - 0x9c], r15d
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x140ba6049: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11435;

    // 0x140ba6050: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0xe6;
    *(uint8_t*)0x7fff001fed26 = 0x91;
    *(uint8_t*)0x7fff001fed25 = 0x3c;
    *(uint8_t*)0x7fff001fed24 = 0xb;
    *(uint8_t*)0x7fff001fed23 = 0xb9;
    *(uint8_t*)0x7fff001fed22 = 0x26;
    *(uint8_t*)0x7fff001fed21 = 0xd2;
    *(uint64_t*)0x7fff001fed20 = v11482;

    // 0x140ba607e: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11553;

    // 0x140ba6085: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x9;
    *(uint8_t*)0x7fff001fed2e = 0xf5;
    *(uint8_t*)0x7fff001fed2d = 0xe1;
    *(uint8_t*)0x7fff001fed2c = 0x73;
    *(uint8_t*)0x7fff001fed2b = 0x51;
    *(uint8_t*)0x7fff001fed2a = 0xbd;
    *(uint8_t*)0x7fff001fed29 = 0xb;
    *(uint64_t*)0x7fff001fed28 = v11575;

    // 0x140ba60d2: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11706;

    // 0x140ba60df: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11733;

    // 0x140ba60ea: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0xa6;
    *(uint8_t*)0x7fff001fedd6 = 0x3b;
    *(uint8_t*)0x7fff001fedd5 = 0x2e;
    *(uint8_t*)0x7fff001fedd4 = 0xee;
    *(uint8_t*)0x7fff001fedd3 = 0x64;
    *(uint8_t*)0x7fff001fedd2 = 0x84;
    *(uint8_t*)0x7fff001fedd1 = 0x7e;
    *(uint64_t*)0x7fff001fedd0 = v11755;

    // 0x140ba610f: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0xda;
    *(uint8_t*)0x7fff001fed3e = 0xa0;
    *(uint8_t*)0x7fff001fed3d = 0xd8;
    *(uint8_t*)0x7fff001fed3c = 0xa3;
    *(uint8_t*)0x7fff001fed3b = 0x2f;
    *(uint8_t*)0x7fff001fed3a = 0xf7;
    *(uint8_t*)0x7fff001fed39 = 0xb7;
    *(uint64_t*)0x7fff001fed38 = v11793;

    // 0x140ba6126: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x6e;
    *(uint8_t*)0x7fff001fed46 = 0x4f;
    *(uint8_t*)0x7fff001fed45 = 0x4e;
    *(uint8_t*)0x7fff001fed44 = 0x49;
    *(uint8_t*)0x7fff001fed43 = 0x4c;
    *(uint8_t*)0x7fff001fed42 = 0x16;
    *(uint8_t*)0x7fff001fed41 = 0x28;
    *(uint64_t*)0x7fff001fed40 = v11818;

    // 0x140ba613a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xf6;
    *(uint8_t*)0x7fff001fee1e = 0x7f;
    *(uint8_t*)0x7fff001fee1d = 0xab;
    *(uint8_t*)0x7fff001fee1c = 0x92;
    *(uint8_t*)0x7fff001fee1b = 0x6;
    *(uint8_t*)0x7fff001fee1a = 0x7a;
    *(uint8_t*)0x7fff001fee19 = 0x7f;
    *(uint64_t*)0x7fff001fee18 = v11838;

    // 0x140ba61b6: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11992;

    // 0x140ba61bd: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12003;

    // 0x140ba61e6: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v12088;

    // 0x140ba61ff: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = 0xa6;
    *(uint8_t*)0x7fff001fee46 = 0x3b;
    *(uint8_t*)0x7fff001fee45 = 0x2e;
    *(uint8_t*)0x7fff001fee44 = 0xee;
    *(uint8_t*)0x7fff001fee43 = 0x64;
    *(uint8_t*)0x7fff001fee42 = 0x84;
    *(uint8_t*)0x7fff001fee41 = 0x7e;
    *(uint64_t*)0x7fff001fee40 = v12120;

    // 0x140ba6203: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v12110;

    // 0x140ba6257: mov qword ptr [r12 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v12255;

    // 0x140ba6303: mov qword ptr [r10 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v12485;

    // 0x140ba63d5: mov qword ptr [r8 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v12773;

    // 0x140ba6410: mov qword ptr [r8 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v12853;

    // 0x140ba64d1: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v13068;

    // 0x140ba64d9: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v13081;

    // 0x140ba6582: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v13276;

    // 0x140ba6661: mov qword ptr [r11 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v13537;

    // 0x14046ff72: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xff;
    *(uint64_t*)0x7fff001fee38 = 0x14046ff77;

    // 0x14046ff7f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xff;
    *(uint64_t*)0x7fff001feff8 = 0x14046ff83;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t445;
    *(uint8_t*)0x7fff001feff6 = t446;
    *(uint8_t*)0x7fff001feff5 = t447;
    *(uint8_t*)0x7fff001feff4 = t448;
    *(uint8_t*)0x7fff001feff3 = t449;
    *(uint8_t*)0x7fff001feff2 = t450;
    *(uint8_t*)0x7fff001feff1 = t451;
    *(uint64_t*)0x7fff001feff0 = v13800;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t452;
    *(uint8_t*)0x7fff001fefee = t453;
    *(uint8_t*)0x7fff001fefed = t454;
    *(uint8_t*)0x7fff001fefec = t455;
    *(uint8_t*)0x7fff001fefeb = t456;
    *(uint8_t*)0x7fff001fefea = t457;
    *(uint8_t*)0x7fff001fefe9 = t458;
    *(uint64_t*)0x7fff001fefe8 = v13808;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t459;
    *(uint8_t*)0x7fff001fefe6 = t460;
    *(uint8_t*)0x7fff001fefe5 = t461;
    *(uint8_t*)0x7fff001fefe4 = t462;
    *(uint8_t*)0x7fff001fefe3 = t463;
    *(uint8_t*)0x7fff001fefe2 = t464;
    *(uint8_t*)0x7fff001fefe1 = t465;
    *(uint64_t*)0x7fff001fefe0 = v13840;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v13838;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd253ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
