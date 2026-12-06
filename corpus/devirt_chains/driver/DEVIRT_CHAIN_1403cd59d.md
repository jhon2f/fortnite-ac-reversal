# Devirtualized pseudocode — chain driver_1403cd59d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cd59d` |
| seed | `0x47c553aa56235eb` |
| insns_emulated | `4000` |
| expected_insns | `2004` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8c0626d6462bf494` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1805 |
| raw mem_writes | 5726 |
| stmts after lifting | 3743 |
| constant-only writes before fold | 2284 |
| constant-only writes after fold  | 2284 |
| byte-stores coalesced | 183 |
| stmts killed by DCE | 1430 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.15 |

## Final register state (meta.final_regs)

```
   rax = 0x8c0626d6462be578
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x8c0626d6462bf496
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2861)
    t2 = zext<?>(v2864)
    t3 = zext<?>(v2872)
    t4 = zext<?>(v2875)
    t5 = (v2883 >> 0x1a)
    t6 = zext<?>(v2892)
    t7 = zext<?>(v2895)
    t8 = zext<?>(v2911)
    t9 = zext<?>(v2914)
   t10 = zext<?>(v2925)
   t11 = (v2915 << 0x1a)
   t12 = (v2876 | v2933)
   t13 = (v2947 >> 0x34)
   t14 = zext<?>(v2964)
   t15 = concat(extract<63:16>(v2965), (extract<15:0>(v2949) + zext<?>(v2958)))
   t16 = zext<?>(v2976)
   t17 = (v2977 << 0x34)
   t18 = (v3037 & v3035)
   t19 = (v3039 | v2979)
   t20 = (v3220 - v3046)
   t21 = (v3459 - v3046)
   t22 = (v3461 - v3355)
   t23 = zext<?>(v3509)
   t24 = zext<?>(v3514)
   t25 = concat(0x0, ((v3531 == 1) ? 0x1 : 0x0))
   t26 = zext<?>(v3539)
   t27 = (v3542 << 0x1a)
   t28 = (v3515 | v3544)
   t29 = concat(0x0, ((v3570 == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v3574)
   t31 = zext<?>(v3582)
   t32 = (v3583 << 0x34)
   t33 = (v3551 & v3598)
   t34 = (v3600 | v3591)
   t35 = (v3627 - v3607)
   t36 = (v3652 - v3607)
   t37 = (v3654 - v3637)
   t38 = zext<?>(v3687)
   t39 = zext<?>(v3696)
   t40 = concat(0x0, ((v3713 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v3721)
   t42 = (v3730 << 0x1a)
   t43 = (v3697 | v3732)
   t44 = concat(0x0, ((v3758 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v3762)
   t46 = zext<?>(v3770)
   t47 = (v3771 << 0x34)
   t48 = (v3739 & v3598)
   t49 = (v3786 | v3779)
   t50 = (v3813 - v3625)
   t51 = (v3817 + v3804)
   t52 = (v3833 + v3825)
   t53 = (v3815 - v3800)
   t54 = (v3964 - v3800)
   t55 = (v3966 - v3910)
   t56 = (v5187 ^ v5185)
   t57 = (v5189 * v5185)
   t58 = (v5200 >> 0x3c)
   t59 = (v5209 >> 0x20)
   t60 = (v5211 >> (zext<64>(extract<7:0>(v5202)) & 0x3f))
   t61 = (v5227 ^ v5225)
   t62 = (v5229 * v5225)
   t63 = (v5240 >> 0x3c)
   t64 = (v5249 >> 0x20)
   t65 = (v5251 >> (zext<64>(extract<7:0>(v5242)) & 0x3f))
   t66 = (v5218 ^ v5196)
   t67 = (v5265 * v5185)
   t68 = (v5258 ^ v5236)
   t69 = (v5276 * v5225)
   t70 = (v5283 ^ v5272)
   t71 = concat(0xffffffff, ((v5393 == 1) ? 0x1 : 0x0))
   t72 = (v5403 ^ v5401)
   t73 = (v5405 * v5401)
   t74 = (v5416 >> 0x3c)
   t75 = (v5425 >> 0x20)
   t76 = (v5427 >> (zext<64>(extract<7:0>(v5418)) & 0x3f))
   t77 = (v5434 ^ v5412)
   t78 = (v5441 * v5401)
   t79 = (v5448 ^ v5272)
   t80 = concat(0xc01a12db61a2f8, ((v5467 == 1) ? 0x1 : 0x0))
   t81 = (v5477 ^ v5475)
   t82 = (v5479 * v5475)
   t83 = (v5490 >> 0x3c)
   t84 = (v5499 >> 0x20)
   t85 = (v5501 >> (zext<64>(extract<7:0>(v5492)) & 0x3f))
   t86 = (v5508 ^ v5486)
   t87 = (v5515 * v5475)
   t88 = (v5522 ^ v5272)
   t89 = zext<?>(v5533)
   t90 = concat(extract<63:8>(v5534), (((v5467 == 1) ? 0x1 : 0x0) & ((v5393 == 1) ? 0x1 : 0x0)))
   t91 = concat(0x26ffd75d52fddf, ((v5551 == 1) ? 0x1 : 0x0))
   t92 = concat(extract<63:8>(v5534), ((((v5467 == 1) ? 0x1 : 0x0) & ((v5393 == 1) ? 0x1 : 0x0)) & ((v5551 == 1) ? 0x1 : 0x0)))
   t93 = zext<?>(v5605)
   t94 = zext<?>(v5608)
   t95 = (v5649 ^ v5647)
   t96 = (v5651 * v5647)
   t97 = (v5662 >> 0x3c)
   t98 = (v5671 >> 0x20)
   t99 = (v5673 >> (zext<64>(extract<7:0>(v5664)) & 0x3f))
  t100 = (v5689 ^ v5687)
  t101 = (v5691 * v5687)
  t102 = (v5702 >> 0x3c)
  t103 = (v5711 >> 0x20)
  t104 = (v5713 >> (zext<64>(extract<7:0>(v5704)) & 0x3f))
  t105 = (v5680 ^ v5658)
  t106 = (v5727 * v5647)
  t107 = (v5720 ^ v5698)
  t108 = (v5738 * v5687)
  t109 = (v5734 ^ v5745)
  t110 = (v5756 ^ v5749)
  t111 = (v5767 ^ v5765)
  t112 = (v5769 * v5765)
  t113 = (v5780 >> 0x3c)
  t114 = (v5789 >> 0x20)
  t115 = (v5791 >> (zext<64>(extract<7:0>(v5782)) & 0x3f))
  t116 = (v5798 ^ v5776)
  t117 = (v5805 * v5765)
  t118 = (v5812 ^ v5745)
  t119 = (v5823 ^ v5816)
  t120 = zext<?>(v5832)
  t121 = (v5869 * v5833)
  t122 = (v5851 - v5877)
  t123 = (v5913 + v5905)
  t124 = (v5825 | v5758)
  t125 = concat(extract<63:8>(v5758), ((v5947 == 1) ? 0x1 : 0x0))
  t126 = concat(extract<63:8>(v5758), (((v5947 == 1) ? 0x1 : 0x0) & 0x1))
  t127 = (v5971 ^ v5958)
  t128 = (v5973 * v5958)
  t129 = (v5984 >> 0x3c)
  t130 = (v5993 >> 0x20)
  t131 = (v5995 >> (zext<64>(extract<7:0>(v5986)) & 0x3f))
  t132 = (v6002 ^ v5980)
  t133 = (v6009 * v5958)
  t134 = (v6016 ^ v5745)
  t135 = concat(0x0, ((v6042 == 1) ? 0x1 : 0x0))
  t136 = (v6050 ^ v6048)
  t137 = (v6052 * v6048)
  t138 = (v6063 >> 0x3c)
  t139 = (v6072 >> 0x20)
  t140 = (v6074 >> (zext<64>(extract<7:0>(v6065)) & 0x3f))
  t141 = zext<?>(v6089)
  t142 = zext<?>(v6092)
  t143 = (v6081 ^ v6059)
  t144 = (v6111 * v6048)
  t145 = (v6118 ^ v5745)
  t146 = (v6122 + v5905)
  t147 = (v6129 - v5940)
  t148 = (v6158 + v6150)
  t149 = (v6160 * v6093)
  t150 = (v6137 + v6168)
  t151 = (v6185 - v6172)
  t152 = (v6195 + v6187)
  t153 = (v6545 + v6543)
  t154 = (v6700 + v6698)
  t155 = (v6721 + v6719)
  t156 = (v5905 + v6806)
  t157 = (v6824 - v5940)
  t158 = (v6832 - v6168)
  t159 = (v6856 + v6848)
  t160 = (v6876 + v5877)
  t161 = (v6884 + v6172)
  t162 = (v6910 + v6908)
  t163 = (v7029 * v7008)
  t164 = (v7042 - v7036)
  t165 = (v7008 - v7036)
  t166 = (v7050 + v7070)
  t167 = (v7060 - v7070)
  t168 = (v7082 * v7105)
  t169 = (v7112 + v7074)
  t170 = (v6575 - v6629)
  t171 = (v7165 | v7145)
  t172 = (v7167 | v7025)
  t173 = (v7174 * v7135)
  t174 = (v7200 - v6629)
  t175 = (v7207 - v7194)
  t176 = (v7223 + v7215)
  t177 = (v7194 + v6629)
  t178 = (v7135 - v7194)
  t179 = (v7310 - v7303)
  t180 = (v7320 + v7312)
  t181 = (v7368 | v7361)
  t182 = (v7383 | v7163)
  t183 = (v7403 | v7390)
  t184 = (v7322 * v7410)
  t185 = (v7430 + v7438)
  t186 = (v7470 - v7463)
  t187 = (v7522 + v7472)
  t188 = (v7618 - v7614)
  t189 = (v7634 + v7626)
  t190 = (v7636 * v7399)
  t191 = (v7652 | v7370)
  t192 = (v7524 - v7614)
  t193 = (v7666 - v7644)
  t194 = (v7674 * v7659)
  t195 = (v7614 + v7463)
  t196 = (v7686 + v7644)
  t197 = (v7702 + v7694)
  t198 = (v7704 + v7682)
  t199 = (v8122 & v8126)
  t200 = (v8137 | v8135)
  t201 = (v8154 * v7174)
  t202 = (v8160 - v8156)
  t203 = (v8146 - v8156)
  t204 = (v9120 * v9122)
  t205 = (v9100 + v9124)
  t206 = (v9138 - v9130)
  t207 = (v9124 + v9148)
  t208 = (v9152 + v9154)
  t209 = (v9112 - v9154)
  t210 = (v9182 - v9124)
  t211 = (v9190 - v9148)
  t212 = (v9164 * v9206)
  t213 = (v9156 + v9208)
  t214 = (v9198 - v9208)
  t215 = (v9672 | v9206)
  t216 = (v9674 | v9122)
  t217 = (v9706 - v9665)
  t218 = (v9708 * v9688)
  t219 = (v9716 + v9665)
  t220 = (v9752 * v7410)
  t221 = concat(extract<63:8>(v12226), 0x1)
  t222 = concat(extract<63:8>(v12226), 0x0)
  t223 = (v12277 - v12279)
  t224 = (v12281 - v12273)
  t225 = (v12297 * v9688)
  t226 = (v12305 + v12289)
  t227 = (v12330 & v12332)
  t228 = (v12334 + v12334)
  t229 = (v12328 + v12332)
  t230 = (v12349 - v12341)
  t231 = (v12365 >> 0x25)
  t232 = zext<?>(v12385)
  t233 = (v12405 * v12397)
  t234 = (v12351 & v12411)
  t235 = (v12363 >> 0x26)
  t236 = zext<?>(v12449)
  t237 = (v12353 & v12411)
  t238 = zext<?>(v12473)
  t239 = (v12474 << 0x26)
  t240 = (v12489 + v12482)
  t241 = (v12497 - v12407)
  t242 = (v12397 - v12407)
  t243 = concat(0x7fbd708297382d, ((v5393 == 1) ? 0x1 : 0x0))
  t244 = zext<?>(v12676)
  t245 = concat(extract<63:8>(v12427), ((v5551 == 1) ? 0x1 : 0x0))
  t246 = concat(extract<63:8>(v12677), (((v5393 == 1) ? 0x1 : 0x0) & ((v5551 == 1) ? 0x1 : 0x0)))
  t247 = concat(extract<63:8>(v12393), ((v5467 == 1) ? 0x1 : 0x0))
  t248 = concat(extract<63:8>(v12677), ((((v5393 == 1) ? 0x1 : 0x0) & ((v5551 == 1) ? 0x1 : 0x0)) & ((v5467 == 1) ? 0x1 : 0x0)))
  t249 = concat(extract<63:8>(v12427), (((v5551 == 1) ? 0x1 : 0x0) & ((v5467 == 1) ? 0x1 : 0x0)))
  t250 = concat(extract<63:8>(v12427), ((((v5551 == 1) ? 0x1 : 0x0) & ((v5467 == 1) ? 0x1 : 0x0)) & ((v5393 == 1) ? 0x1 : 0x0)))
  t251 = concat(extract<63:8>(v12677), (((((v5393 == 1) ? 0x1 : 0x0) & ((v5551 == 1) ? 0x1 : 0x0)) & ((v5467 == 1) ? 0x1 : 0x0)) | 0x1))
  t252 = concat(extract<63:8>(v12427), (((((v5551 == 1) ? 0x1 : 0x0) & ((v5467 == 1) ? 0x1 : 0x0)) & ((v5393 == 1) ? 0x1 : 0x0)) | 0x1))
  t253 = zext<?>(v12793)
  t254 = zext<?>(v12798)
  t255 = (v12822 * v12799)
  t256 = concat(extract<63:8>(v12799), 0x0)
  t257 = (v12784 + v12830)
  t258 = (v12876 - v12830)
  t259 = (v12891 - v12830)
  t260 = concat(0x0, (0x1 & (((((v5393 == 1) ? 0x1 : 0x0) & ((v5551 == 1) ? 0x1 : 0x0)) & ((v5467 == 1) ? 0x1 : 0x0)) | 0x1)))
  t261 = concat(0x0, (zext<16>((0x1 & (((((v5393 == 1) ? 0x1 : 0x0) & ((v5551 == 1) ? 0x1 : 0x0)) & ((v5467 == 1) ? 0x1 : 0x0)) | 0x1))) * 0x75))
  t262 = zext<?>(v12964)
  t263 = concat(0x6e8562, (0x70 - extract<7:0>((zext<16>((0x1 & (((((v5393 == 1) ? 0x1 : 0x0) & ((v5551 == 1) ? 0x1 : 0x0)) & ((v5467 == 1) ? 0x1 : 0x0)) | 0x1))) * 0x75))))
  t264 = concat(0x1ed507, (0x80 - extract<7:0>((zext<16>((0x1 & (((((v5393 == 1) ? 0x1 : 0x0) & ((v5551 == 1) ? 0x1 : 0x0)) & ((v5467 == 1) ? 0x1 : 0x0)) | 0x1))) * 0x75))))
  t265 = zext<?>(v12983)
  t266 = concat(extract<63:16>(v12984), 0x0)
  t267 = zext<?>(v12990)
  t268 = zext<?>(v13001)
  t269 = concat(extract<63:16>(v13002), 0x0)
  t270 = concat(0x0, extract<7:0>((zext<16>((0x1 & (((((v5393 == 1) ? 0x1 : 0x0) & ((v5551 == 1) ? 0x1 : 0x0)) & ((v5467 == 1) ? 0x1 : 0x0)) | 0x1))) * 0x75)))
  t271 = concat(0x0, (extract<7:0>((zext<16>((0x1 & (((((v5393 == 1) ? 0x1 : 0x0) & ((v5551 == 1) ? 0x1 : 0x0)) & ((v5467 == 1) ? 0x1 : 0x0)) | 0x1))) * 0x75)) + 0xbe))
  t272 = (v13044 >> 0x30)
  t273 = (v12943 >> 0x20)
  t274 = (v13252 * v5833)
  t275 = (v13264 | v5923)
  t276 = (v13242 - v13260)
  t277 = (v13281 + v13273)
  t278 = (v13283 * v13266)
  t279 = (v13273 - v13291)
  t280 = (v13303 + v13295)
  t281 = (v13323 + v13317)
  t282 = (v13351 + v13260)
  t283 = (v13359 + v13291)
  t284 = (v13391 + v13383)
  t285 = (v13393 + v6974)
  t286 = extract<63:56>(v2048)
  t287 = extract<55:48>(v2048)
  t288 = extract<47:40>(v2048)
  t289 = extract<39:32>(v2048)
  t290 = extract<31:24>(v2048)
  t291 = extract<23:16>(v2048)
  t292 = extract<15:8>(v2048)
  t293 = extract<63:56>(v2050)
  t294 = extract<55:48>(v2050)
  t295 = extract<47:40>(v2050)
  t296 = extract<39:32>(v2050)
  t297 = extract<31:24>(v2050)
  t298 = extract<23:16>(v2050)
  t299 = extract<15:8>(v2050)
  t300 = extract<63:56>(v2054)
  t301 = extract<55:48>(v2054)
  t302 = extract<47:40>(v2054)
  t303 = extract<39:32>(v2054)
  t304 = extract<31:24>(v2054)
  t305 = extract<23:16>(v2054)
  t306 = extract<15:8>(v2054)
  t307 = extract<63:56>(v2058)
  t308 = extract<55:48>(v2058)
  t309 = extract<47:40>(v2058)
  t310 = extract<39:32>(v2058)
  t311 = extract<31:24>(v2058)
  t312 = extract<23:16>(v2058)
  t313 = extract<15:8>(v2058)
  t314 = extract<63:56>(v2056)
  t315 = extract<55:48>(v2056)
  t316 = extract<47:40>(v2056)
  t317 = extract<39:32>(v2056)
  t318 = extract<31:24>(v2056)
  t319 = extract<23:16>(v2056)
  t320 = extract<15:8>(v2056)
  t321 = extract<63:56>(v2051)
  t322 = extract<55:48>(v2051)
  t323 = extract<47:40>(v2051)
  t324 = extract<39:32>(v2051)
  t325 = extract<31:24>(v2051)
  t326 = extract<23:16>(v2051)
  t327 = extract<15:8>(v2051)
  t328 = extract<63:56>(v2053)
  t329 = extract<55:48>(v2053)
  t330 = extract<47:40>(v2053)
  t331 = extract<39:32>(v2053)
  t332 = extract<31:24>(v2053)
  t333 = extract<23:16>(v2053)
  t334 = extract<15:8>(v2053)
  t335 = extract<63:56>(v2055)
  t336 = extract<55:48>(v2055)
  t337 = extract<47:40>(v2055)
  t338 = extract<39:32>(v2055)
  t339 = extract<31:24>(v2055)
  t340 = extract<23:16>(v2055)
  t341 = extract<15:8>(v2055)
  t342 = extract<63:56>(v2057)
  t343 = extract<55:48>(v2057)
  t344 = extract<47:40>(v2057)
  t345 = extract<39:32>(v2057)
  t346 = extract<31:24>(v2057)
  t347 = extract<23:16>(v2057)
  t348 = extract<15:8>(v2057)
  t349 = extract<63:56>(v2403)
  t350 = extract<55:48>(v2403)
  t351 = extract<47:40>(v2403)
  t352 = extract<39:32>(v2403)
  t353 = extract<31:24>(v2403)
  t354 = extract<23:16>(v2403)
  t355 = extract<15:8>(v2403)
  t356 = extract<63:56>(v2059)
  t357 = extract<55:48>(v2059)
  t358 = extract<47:40>(v2059)
  t359 = extract<39:32>(v2059)
  t360 = extract<31:24>(v2059)
  t361 = extract<23:16>(v2059)
  t362 = extract<15:8>(v2059)
  t363 = extract<63:56>(v2049)
  t364 = extract<55:48>(v2049)
  t365 = extract<47:40>(v2049)
  t366 = extract<39:32>(v2049)
  t367 = extract<31:24>(v2049)
  t368 = extract<23:16>(v2049)
  t369 = extract<15:8>(v2049)
  t370 = extract<31:0>(v2844)
  t371 = (v2861 & 0x3ffffff)
  t372 = extract<31:0>((0x528 + v2844))
  t373 = (v2872 & 0x3ffffff)
  t374 = extract<31:0>(v2885)
  t375 = (v2892 & 0x3ffffff)
  t376 = (v2875 - v2864)
  t377 = (v2911 + zext<?>(v2905))
  t378 = (v2914 & 0x3ffffff)
  t379 = (v2925 - v2895)
  t380 = extract<31:0>(v2949)
  t381 = (extract<15:0>(v2949) + zext<?>(v2958))
  t382 = zext<?>(v2975)
  t383 = extract<63:56>(v3046)
  t384 = extract<55:48>(v3046)
  t385 = extract<47:40>(v3046)
  t386 = extract<39:32>(v3046)
  t387 = extract<31:24>(v3046)
  t388 = extract<23:16>(v3046)
  t389 = extract<15:8>(v3046)
  t390 = extract<63:56>(v3355)
  t391 = extract<55:48>(v3355)
  t392 = extract<47:40>(v3355)
  t393 = extract<39:32>(v3355)
  t394 = extract<31:24>(v3355)
  t395 = extract<23:16>(v3355)
  t396 = extract<15:8>(v3355)
  t397 = extract<63:56>(v3479)
  t398 = extract<55:48>(v3479)
  t399 = extract<47:40>(v3479)
  t400 = extract<39:32>(v3479)
  t401 = extract<31:24>(v3479)
  t402 = extract<23:16>(v3479)
  t403 = extract<15:8>(v3479)
  t404 = extract<63:56>(v2844)
  t405 = extract<55:48>(v2844)
  t406 = extract<47:40>(v2844)
  t407 = extract<39:32>(v2844)
  t408 = extract<31:24>(v2844)
  t409 = extract<23:16>(v2844)
  t410 = extract<15:8>(v2844)
  t411 = extract<31:0>((v3494 + v2844))
  t412 = (v3509 & 0x3ffffff)
  t413 = (v3514 - 0x4f0)
  t414 = extract<31:0>((v3537 + v2885))
  t415 = (v3539 & 0x3ffffff)
  t416 = (extract<31:0>(v3572) & extract<31:0>(v3537))
  t417 = (v3574 + extract<31:0>(v2949))
  t418 = extract<63:56>(v3607)
  t419 = extract<55:48>(v3607)
  t420 = extract<47:40>(v3607)
  t421 = extract<39:32>(v3607)
  t422 = extract<31:24>(v3607)
  t423 = extract<23:16>(v3607)
  t424 = extract<15:8>(v3607)
  t425 = extract<63:56>(v3637)
  t426 = extract<55:48>(v3637)
  t427 = extract<47:40>(v3637)
  t428 = extract<39:32>(v3637)
  t429 = extract<31:24>(v3637)
  t430 = extract<23:16>(v3637)
  t431 = extract<15:8>(v3637)
  t432 = extract<63:56>(v3670)
  t433 = extract<55:48>(v3670)
  t434 = extract<47:40>(v3670)
  t435 = extract<39:32>(v3670)
  t436 = extract<31:24>(v3670)
  t437 = extract<23:16>(v3670)
  t438 = extract<15:8>(v3670)
  t439 = (extract<31:0>(v3496) + 0x4e0)
  t440 = (v3687 & 0x3ffffff)
  t441 = (v3696 - 0x4e0)
  t442 = (extract<31:0>(v2885) + extract<31:0>(v3719))
  t443 = (v3721 & 0x3ffffff)
  t444 = (extract<31:0>(v3760) & extract<31:0>(v3719))
  t445 = (v3762 + extract<31:0>(v2949))
  t446 = extract<63:56>(v3800)
  t447 = extract<55:48>(v3800)
  t448 = extract<47:40>(v3800)
  t449 = extract<39:32>(v3800)
  t450 = extract<31:24>(v3800)
  t451 = extract<23:16>(v3800)
  t452 = extract<15:8>(v3800)
  t453 = extract<63:56>(v3910)
  t454 = extract<55:48>(v3910)
  t455 = extract<47:40>(v3910)
  t456 = extract<39:32>(v3910)
  t457 = extract<31:24>(v3910)
  t458 = extract<23:16>(v3910)
  t459 = extract<15:8>(v3910)
  t460 = extract<63:56>(v3982)
  t461 = extract<55:48>(v3982)
  t462 = extract<47:40>(v3982)
  t463 = extract<39:32>(v3982)
  t464 = extract<31:24>(v3982)
  t465 = extract<23:16>(v3982)
  t466 = extract<15:8>(v3982)
  t467 = (v5378 - v5385)
  t468 = ((v5393 == 1) ? 0x1 : 0x0)
  t469 = (v5452 - v5459)
  t470 = ((v5467 == 1) ? 0x1 : 0x0)
  t471 = extract<31:0>(v5469)
  t472 = (v5526 - v5543)
  t473 = ((v5551 == 1) ? 0x1 : 0x0)
  t474 = ((((v5467 == 1) ? 0x1 : 0x0) & ((v5393 == 1) ? 0x1 : 0x0)) & ((v5551 == 1) ? 0x1 : 0x0))
  t475 = zext<?>(v5604)
  t476 = (v5605 | 0x1)
  t477 = (v5608 & 0x1)
  t478 = extract<63:56>(v5833)
  t479 = extract<55:48>(v5833)
  t480 = extract<47:40>(v5833)
  t481 = extract<39:32>(v5833)
  t482 = extract<31:24>(v5832)
  t483 = extract<23:16>(v5832)
  t484 = extract<15:8>(v5832)
  t485 = extract<63:56>(v5877)
  t486 = extract<55:48>(v5877)
  t487 = extract<47:40>(v5877)
  t488 = extract<39:32>(v5877)
  t489 = extract<31:24>(v5877)
  t490 = extract<23:16>(v5877)
  t491 = extract<15:8>(v5877)
  t492 = extract<63:56>(v5183)
  t493 = extract<55:48>(v5183)
  t494 = extract<47:40>(v5183)
  t495 = extract<39:32>(v5183)
  t496 = extract<31:24>(v5183)
  t497 = extract<23:16>(v5183)
  t498 = extract<15:8>(v5183)
  t499 = (v6020 - v6027)
  t500 = (((v5947 == 1) ? 0x1 : 0x0) & 0x1)
  t501 = zext<?>(v6088)
  t502 = (extract<31:0>(v6046) & v6089)
  t503 = extract<63:56>(v6093)
  t504 = extract<55:48>(v6093)
  t505 = extract<47:40>(v6093)
  t506 = extract<39:32>(v6093)
  t507 = extract<31:24>(v6092)
  t508 = extract<23:16>(v6092)
  t509 = extract<15:8>(v6092)
  t510 = extract<63:56>(v5940)
  t511 = extract<55:48>(v5940)
  t512 = extract<47:40>(v5940)
  t513 = extract<39:32>(v5940)
  t514 = extract<31:24>(v5940)
  t515 = extract<23:16>(v5940)
  t516 = extract<15:8>(v5940)
  t517 = extract<63:56>(v6172)
  t518 = extract<55:48>(v6172)
  t519 = extract<47:40>(v6172)
  t520 = extract<39:32>(v6172)
  t521 = extract<31:24>(v6172)
  t522 = extract<23:16>(v6172)
  t523 = extract<15:8>(v6172)
  t524 = extract<63:56>(v6562)
  t525 = extract<55:48>(v6562)
  t526 = extract<47:40>(v6562)
  t527 = extract<39:32>(v6562)
  t528 = extract<31:24>(v6562)
  t529 = extract<23:16>(v6562)
  t530 = extract<15:8>(v6562)
  t531 = extract<63:56>(v6590)
  t532 = extract<55:48>(v6590)
  t533 = extract<47:40>(v6590)
  t534 = extract<39:32>(v6590)
  t535 = extract<31:24>(v6590)
  t536 = extract<23:16>(v6590)
  t537 = extract<15:8>(v6590)
  t538 = extract<63:56>(v6603)
  t539 = extract<55:48>(v6603)
  t540 = extract<47:40>(v6603)
  t541 = extract<39:32>(v6603)
  t542 = extract<31:24>(v6603)
  t543 = extract<23:16>(v6603)
  t544 = extract<15:8>(v6603)
  t545 = extract<63:56>(v6616)
  t546 = extract<55:48>(v6616)
  t547 = extract<47:40>(v6616)
  t548 = extract<39:32>(v6616)
  t549 = extract<31:24>(v6616)
  t550 = extract<23:16>(v6616)
  t551 = extract<15:8>(v6616)
  t552 = extract<63:56>(v6631)
  t553 = extract<55:48>(v6631)
  t554 = extract<47:40>(v6631)
  t555 = extract<39:32>(v6631)
  t556 = extract<31:24>(v6631)
  t557 = extract<23:16>(v6631)
  t558 = extract<15:8>(v6631)
  t559 = extract<63:56>(v6644)
  t560 = extract<55:48>(v6644)
  t561 = extract<47:40>(v6644)
  t562 = extract<39:32>(v6644)
  t563 = extract<31:24>(v6644)
  t564 = extract<23:16>(v6644)
  t565 = extract<15:8>(v6644)
  t566 = extract<63:56>(v6974)
  t567 = extract<55:48>(v6974)
  t568 = extract<47:40>(v6974)
  t569 = extract<39:32>(v6974)
  t570 = extract<31:24>(v6974)
  t571 = extract<23:16>(v6974)
  t572 = extract<15:8>(v6974)
  t573 = extract<63:56>(v7116)
  t574 = extract<55:48>(v7116)
  t575 = extract<47:40>(v7116)
  t576 = extract<39:32>(v7116)
  t577 = extract<31:24>(v7116)
  t578 = extract<23:16>(v7116)
  t579 = extract<15:8>(v7116)
  t580 = extract<63:56>(v7174)
  t581 = extract<55:48>(v7174)
  t582 = extract<47:40>(v7174)
  t583 = extract<39:32>(v7174)
  t584 = extract<31:24>(v7174)
  t585 = extract<23:16>(v7174)
  t586 = extract<15:8>(v7174)
  t587 = extract<63:56>(v7282)
  t588 = extract<55:48>(v7282)
  t589 = extract<47:40>(v7282)
  t590 = extract<39:32>(v7282)
  t591 = extract<31:24>(v7282)
  t592 = extract<23:16>(v7282)
  t593 = extract<15:8>(v7282)
  t594 = extract<63:56>(v7096)
  t595 = extract<55:48>(v7096)
  t596 = extract<47:40>(v7096)
  t597 = extract<39:32>(v7096)
  t598 = extract<63:56>(v7410)
  t599 = extract<55:48>(v7410)
  t600 = extract<47:40>(v7410)
  t601 = extract<39:32>(v7410)
  t602 = extract<31:24>(v7410)
  t603 = extract<23:16>(v7410)
  t604 = extract<15:8>(v7410)
  t605 = extract<63:56>(v7442)
  t606 = extract<55:48>(v7442)
  t607 = extract<47:40>(v7442)
  t608 = extract<39:32>(v7442)
  t609 = extract<31:24>(v7442)
  t610 = extract<23:16>(v7442)
  t611 = extract<15:8>(v7442)
  t612 = extract<63:56>(v7712)
  t613 = extract<55:48>(v7712)
  t614 = extract<47:40>(v7712)
  t615 = extract<39:32>(v7712)
  t616 = extract<31:24>(v7712)
  t617 = extract<23:16>(v7712)
  t618 = extract<15:8>(v7712)
  t619 = extract<63:56>(v8216)
  t620 = extract<55:48>(v8216)
  t621 = extract<47:40>(v8216)
  t622 = extract<39:32>(v8216)
  t623 = extract<31:24>(v8216)
  t624 = extract<23:16>(v8216)
  t625 = extract<15:8>(v8216)
  t626 = extract<63:56>(v9234)
  t627 = extract<55:48>(v9234)
  t628 = extract<47:40>(v9234)
  t629 = extract<39:32>(v9234)
  t630 = extract<31:24>(v9234)
  t631 = extract<23:16>(v9234)
  t632 = extract<15:8>(v9234)
  t633 = extract<63:56>(v9688)
  t634 = extract<55:48>(v9688)
  t635 = extract<47:40>(v9688)
  t636 = extract<39:32>(v9688)
  t637 = extract<31:24>(v9688)
  t638 = extract<23:16>(v9688)
  t639 = extract<15:8>(v9688)
  t640 = extract<63:56>(v9720)
  t641 = extract<55:48>(v9720)
  t642 = extract<47:40>(v9720)
  t643 = extract<39:32>(v9720)
  t644 = extract<31:24>(v9720)
  t645 = extract<23:16>(v9720)
  t646 = extract<15:8>(v9720)
  t647 = extract<63:56>(v9764)
  t648 = extract<55:48>(v9764)
  t649 = extract<47:40>(v9764)
  t650 = extract<39:32>(v9764)
  t651 = extract<31:24>(v9764)
  t652 = extract<23:16>(v9764)
  t653 = extract<15:8>(v9764)
  t654 = extract<63:56>(v12122)
  t655 = extract<55:48>(v12122)
  t656 = extract<47:40>(v12122)
  t657 = extract<39:32>(v12122)
  t658 = extract<31:24>(v12122)
  t659 = extract<23:16>(v12122)
  t660 = extract<15:8>(v12122)
  t661 = extract<63:56>(v12135)
  t662 = extract<55:48>(v12135)
  t663 = extract<47:40>(v12135)
  t664 = extract<39:32>(v12135)
  t665 = extract<31:24>(v12135)
  t666 = extract<23:16>(v12135)
  t667 = extract<15:8>(v12135)
  t668 = extract<63:56>(v12148)
  t669 = extract<55:48>(v12148)
  t670 = extract<47:40>(v12148)
  t671 = extract<39:32>(v12148)
  t672 = extract<31:24>(v12148)
  t673 = extract<23:16>(v12148)
  t674 = extract<15:8>(v12148)
  t675 = extract<63:56>(v12161)
  t676 = extract<55:48>(v12161)
  t677 = extract<47:40>(v12161)
  t678 = extract<39:32>(v12161)
  t679 = extract<31:24>(v12161)
  t680 = extract<23:16>(v12161)
  t681 = extract<15:8>(v12161)
  t682 = extract<63:56>(v12174)
  t683 = extract<55:48>(v12174)
  t684 = extract<47:40>(v12174)
  t685 = extract<39:32>(v12174)
  t686 = extract<31:24>(v12174)
  t687 = extract<23:16>(v12174)
  t688 = extract<15:8>(v12174)
  t689 = extract<63:56>(v12187)
  t690 = extract<55:48>(v12187)
  t691 = extract<47:40>(v12187)
  t692 = extract<39:32>(v12187)
  t693 = extract<31:24>(v12187)
  t694 = extract<23:16>(v12187)
  t695 = extract<15:8>(v12187)
  t696 = extract<63:56>(v12200)
  t697 = extract<55:48>(v12200)
  t698 = extract<47:40>(v12200)
  t699 = extract<39:32>(v12200)
  t700 = extract<31:24>(v12200)
  t701 = extract<23:16>(v12200)
  t702 = extract<15:8>(v12200)
  t703 = extract<63:56>(v12213)
  t704 = extract<55:48>(v12213)
  t705 = extract<47:40>(v12213)
  t706 = extract<39:32>(v12213)
  t707 = extract<31:24>(v12213)
  t708 = extract<23:16>(v12213)
  t709 = extract<15:8>(v12213)
  t710 = extract<63:56>(v12226)
  t711 = extract<55:48>(v12226)
  t712 = extract<47:40>(v12226)
  t713 = extract<39:32>(v12226)
  t714 = extract<31:24>(v12226)
  t715 = extract<23:16>(v12226)
  t716 = extract<15:8>(v12226)
  t717 = extract<63:56>(v12309)
  t718 = extract<55:48>(v12309)
  t719 = extract<47:40>(v12309)
  t720 = extract<39:32>(v12309)
  t721 = extract<31:24>(v12309)
  t722 = extract<23:16>(v12309)
  t723 = extract<15:8>(v12309)
  t724 = (0x7cbaf84 & extract<31:0>(v12367))
  t725 = (v12420 - v12413)
  t726 = ((0x3e5d7c2 + extract<31:0>(v12427)) + zext<?>(v12443))
  t727 = (v12420 - v12458)
  t728 = (v12449 - (v12385 + zext<?>(v12467)))
  t729 = extract<63:56>(v12547)
  t730 = extract<55:48>(v12547)
  t731 = extract<47:40>(v12547)
  t732 = extract<39:32>(v12547)
  t733 = extract<31:24>(v12547)
  t734 = extract<23:16>(v12547)
  t735 = extract<15:8>(v12547)
  t736 = extract<31:0>(v12674)
  t737 = (((((v5551 == 1) ? 0x1 : 0x0) & ((v5467 == 1) ? 0x1 : 0x0)) & ((v5393 == 1) ? 0x1 : 0x0)) | 0x1)
  t738 = zext<?>(v12792)
  t739 = (v12793 & 0x1)
  t740 = extract<31:0>(v12960)
  t741 = extract<31:0>(v12967)
  t742 = extract<31:0>(v12986)
  t743 = extract<31:0>(v12993)
  t744 = extract<7:0>(v13046)
  t745 = extract<31:24>(v12943)
  t746 = extract<23:16>(v12943)
  t747 = extract<15:8>(v12943)
  t748 = extract<7:0>(v12943)
  t749 = extract<31:0>(v12943)
  t750 = extract<15:8>(v13064)
  t751 = extract<7:0>(v13064)
  t752 = extract<15:0>(v13064)
  t753 = extract<7:0>(v13469)
  t754 = (0x2 * extract<7:0>(v13469))
  t755 = (0x3 * extract<7:0>(v13469))
  t756 = (0x4 * extract<7:0>(v13469))
  t757 = (0x5 * extract<7:0>(v13469))
  t758 = (0x6 * extract<7:0>(v13469))
  t759 = (0x7 * extract<7:0>(v13469))
  t760 = (0x8 * extract<7:0>(v13469))
  t761 = (0x9 * extract<7:0>(v13469))
  t762 = (0xa * extract<7:0>(v13469))
  t763 = (0xb * extract<7:0>(v13469))
  t764 = (0xc * extract<7:0>(v13469))
  t765 = (0xd * extract<7:0>(v13469))
  t766 = (0xe * extract<7:0>(v13469))
  t767 = (0xf * extract<7:0>(v13469))
  t768 = (0x10 * extract<7:0>(v13469))
  t769 = (0x11 * extract<7:0>(v13469))
  t770 = (0x12 * extract<7:0>(v13469))
  t771 = (0x13 * extract<7:0>(v13469))
  t772 = (0x14 * extract<7:0>(v13469))
  t773 = (0x15 * extract<7:0>(v13469))
  t774 = (0x16 * extract<7:0>(v13469))
  t775 = (0x17 * extract<7:0>(v13469))
  t776 = (0x18 * extract<7:0>(v13469))
  t777 = (0x19 * extract<7:0>(v13469))
  t778 = (0x1a * extract<7:0>(v13469))
  t779 = (0x1b * extract<7:0>(v13469))
  t780 = (0x1c * extract<7:0>(v13469))
  t781 = (0x1d * extract<7:0>(v13469))
  t782 = (0x1e * extract<7:0>(v13469))
  t783 = (0x1f * extract<7:0>(v13469))
  t784 = (0x20 * extract<7:0>(v13469))
  t785 = (0x21 * extract<7:0>(v13469))
  t786 = (0x22 * extract<7:0>(v13469))
  t787 = (0x23 * extract<7:0>(v13469))
  t788 = (0x24 * extract<7:0>(v13469))
  t789 = (0x25 * extract<7:0>(v13469))
  t790 = (0x26 * extract<7:0>(v13469))
  t791 = (0x27 * extract<7:0>(v13469))
  t792 = (0x28 * extract<7:0>(v13469))
  t793 = (0x29 * extract<7:0>(v13469))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140137d7e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1412c4998: mov rbp, rsp
    rbp = v2809;

    // 0x1412c49a2: mov r11, r12
    r11 = v2673;

    // 0x1412c49ac: mov r13, qword ptr [r12 + 0x50]
    r13 = v2054;

    // 0x1412c49b1: mov r12, qword ptr [r12 + 0xf0]
    r12 = v2406;

    // 0x1412c49c2: mov ecx, r13d
    rcx = t1;

    // 0x1412c49c5: and ecx, ebx
    rcx = t2;

    // 0x1412c49c7: lea eax, [r13 + 0x528]
    rax = t3;

    // 0x1412c49ce: and eax, ebx
    rax = t4;

    // 0x1412c49d0: mov r8, r13
    r8 = v2844;

    // 0x1412c49d3: shr r8, 0x1a
    r8 = t5;

    // 0x1412c49d7: mov edx, r8d
    rdx = t6;

    // 0x1412c49da: and edx, ebx
    rdx = t7;

    // 0x1412c49de: mov ecx, r8d
    rcx = t8;

    // 0x1412c49e1: adc ecx, 0
    rcx = t9;

    // 0x1412c49e4: mov esi, ecx
    rsi = t9;

    // 0x1412c49e6: and esi, ebx
    rsi = t10;

    // 0x1412c49e8: shl rcx, 0x1a
    rcx = t11;

    // 0x1412c49ec: or rax, rcx
    rax = t12;

    // 0x1412c49ef: mov r14, r13
    r14 = v2844;

    // 0x1412c49f2: shr r14, 0x34
    r14 = t13;

    // 0x1412c49f8: mov ecx, r14d
    rcx = t14;

    // 0x1412c49fb: adc cx, 0
    rcx = t15;

    // 0x1412c49ff: movzx esi, cx
    rsi = t16;

    // 0x1412c4a02: shl rsi, 0x34
    rsi = t17;

    // 0x1412c4a18: mov r9, r12
    r9 = v2988;

    // 0x1412c4a1b: xor r9, rdi
    r9 = v2995;

    // 0x1412c4a22: mov rcx, r9
    rcx = v3006;

    // 0x1412c4a29: mov rbx, r9
    rbx = v3006;

    // 0x1412c4a3d: mov rdx, rax
    rdx = v2940;

    // 0x1412c4a40: and rdx, rcx
    rdx = t18;

    // 0x1412c4a43: or rdx, rsi
    rdx = t19;

    // 0x1412c4a57: mov r9, r12
    r9 = v2988;

    // 0x1412c4a5a: xor r9, rdi
    r9 = v3064;

    // 0x1412c4a61: mov rcx, r9
    rcx = v3075;

    // 0x1412c4a68: mov rsi, r9
    rsi = v3075;

    // 0x1412c4a86: mov r9, r12
    r9 = v2988;

    // 0x1412c4a8d: xor r9, rdi
    r9 = v3122;

    // 0x1412c4a94: mov rcx, r9
    rcx = v3144;

    // 0x1412c4a9b: mov r10, r9
    r10 = v3144;

    // 0x1412c4ad4: sub r9, rdx
    r9 = t20;

    // 0x1412c4add: or rsi, rcx
    rsi = v3175;

    // 0x1412c4af4: xor r12, rsi
    r12 = v3264;

    // 0x1412c4afb: mov rcx, r12
    rcx = v3273;

    // 0x1412c4b02: mov r10, r12
    r10 = v3273;

    // 0x1412c4b33: imul r9, rax
    r9 = v3222;

    // 0x1412c4b37: mov r12, rax
    r12 = v3348;

    // 0x1412c4b3e: mov r10, qword ptr [r11 + 0x1b0]
    r10 = v2770;

    // 0x1412c4b91: mov rax, rcx
    rax = v3457;

    // 0x1412c4b94: sub rax, rdx
    rax = t21;

    // 0x1412c4b97: sub rax, r9
    rax = t22;

    // 0x1412c4b9d: imul rax, rdi
    rax = v3469;

    // 0x1412c4baa: mov rax, r13
    rax = v2844;

    // 0x1412c4bb1: lea edx, [rsi + r13]
    rdx = t23;

    // 0x1412c4bbb: and edx, r15d
    rdx = t24;

    // 0x1412c4bc3: setb r11b
    r11 = t25;

    // 0x1412c4bc7: lea esi, [r11 + r8]
    rsi = t26;

    // 0x1412c4bcb: mov rbx, rsi
    rbx = v3540;

    // 0x1412c4bce: shl rbx, 0x1a
    rbx = t27;

    // 0x1412c4bd2: or rdx, rbx
    rdx = t28;

    // 0x1412c4bdd: sete bl
    rbx = t29;

    // 0x1412c4be0: and ebx, r11d
    rbx = t30;

    // 0x1412c4be3: add ebx, r14d
    rbx = t31;

    // 0x1412c4be6: shl rbx, 0x34
    rbx = t32;

    // 0x1412c4bf4: and rdx, r13
    rdx = t33;

    // 0x1412c4bf7: or rdx, rbx
    rdx = t34;

    // 0x1412c4c05: mov rsi, r11
    rsi = v3625;

    // 0x1412c4c08: sub rsi, rdx
    rsi = t35;

    // 0x1412c4c0b: imul rsi, r12
    rsi = v3629;

    // 0x1412c4c13: mov r9, rcx
    r9 = v3457;

    // 0x1412c4c16: sub r9, rdx
    r9 = t36;

    // 0x1412c4c19: sub r9, rsi
    r9 = t37;

    // 0x1412c4c1c: imul r9, rdi
    r9 = v3662;

    // 0x1412c4c29: add eax, esi
    rax = t38;

    // 0x1412c4c2b: and eax, r15d
    rax = t39;

    // 0x1412c4c32: setb bl
    rbx = t40;

    // 0x1412c4c35: add r8d, ebx
    r8 = t41;

    // 0x1412c4c38: mov rsi, r8
    rsi = v3722;

    // 0x1412c4c3b: shl rsi, 0x1a
    rsi = t42;

    // 0x1412c4c3f: or rax, rsi
    rax = t43;

    // 0x1412c4c4b: sete sil
    rsi = t44;

    // 0x1412c4c4f: and esi, ebx
    rsi = t45;

    // 0x1412c4c51: add esi, r14d
    rsi = t46;

    // 0x1412c4c54: shl rsi, 0x34
    rsi = t47;

    // 0x1412c4c58: and rax, r13
    rax = t48;

    // 0x1412c4c5b: or rax, rsi
    rax = t49;

    // 0x1412c4c5e: mov rdx, rax
    rdx = v3793;

    // 0x1412c4c6e: mov r13, qword ptr [rbp - 0x100]
    r13 = v2673;

    // 0x1412c4c75: mov rsi, qword ptr [r13 + 0x120]
    rsi = v2057;

    // 0x1412c4c7c: mov r15, r11
    r15 = v3625;

    // 0x1412c4c7f: sub rsi, r11
    rsi = t50;

    // 0x1412c4c82: add rsi, rax
    rsi = t51;

    // 0x1412c4c8f: add rbx, rsi
    rbx = t52;

    // 0x1412c4cb0: add rbx, r11
    rbx = v3625;

    // 0x1412c4cb3: mov rsi, r11
    rsi = v3625;

    // 0x1412c4cbd: sub r15, rdx
    r15 = t53;

    // 0x1412c4cc0: imul r15, r12
    r15 = v3902;

    // 0x1412c4cd8: mov r11, qword ptr [r13 + 0xc0]
    r11 = v2390;

    // 0x1412c4cf6: mov r14, rcx
    r14 = v3457;

    // 0x1412c4cf9: sub r14, rdx
    r14 = t54;

    // 0x1412c4cfc: sub r14, r15
    r14 = t55;

    // 0x1412c4cff: imul r14, rdi
    r14 = v3974;

    // 0x1412c4d0a: imul r9, r12
    r9 = v3954;

    // 0x1412c4d14: imul r8, rdi
    r8 = v4009;

    // 0x1412c4d4c: mov r9, r11
    r9 = v3934;

    // 0x1412c4d62: imul r8, r12
    r8 = v4086;

    // 0x1412c4d70: mov r8, qword ptr [r13 + 0xa8]
    r8 = v2315;

    // 0x1412c4d7e: mov rdi, r8
    rdi = v4145;

    // 0x1412c4d84: mov rax, qword ptr [rbp - 0x170]
    rax = v3421;

    // 0x1412c4d92: add rbx, rsi
    rbx = v3881;

    // 0x1412c4d9c: sub rcx, rsi
    rcx = v4174;

    // 0x1412c4d9f: mov r9, rcx
    r9 = v4201;

    // 0x1412c4ddd: imul r8, r12
    r8 = v4248;

    // 0x1412c4df4: imul rsi, rax
    rsi = v4278;

    // 0x1412c4e08: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3391;

    // 0x1412c4e0c: imul rax, rcx
    rax = v4317;

    // 0x1412c4e13: imul r9, rcx
    r9 = v4209;

    // 0x1412c4e39: mov r15, qword ptr [rbp - 0x18]
    r15 = v2846;

    // 0x1412c4e3d: mov rbx, r15
    rbx = v4386;

    // 0x1412c4e43: mov r12, r15
    r12 = v4386;

    // 0x1412c4e54: mov rsi, rdi
    rsi = v4413;

    // 0x1412c4e62: mov rcx, r14
    rcx = v4426;

    // 0x1412c4e70: add rcx, r9
    rcx = v4439;

    // 0x1412c4e73: mov r11, rcx
    r11 = v4443;

    // 0x1412c4e76: add rcx, rsi
    rcx = v4419;

    // 0x1412c4e86: add r13, r13
    r13 = v4463;

    // 0x1412c4e93: add rsi, rcx
    rsi = v4478;

    // 0x1412c4e96: mov r8, rsi
    r8 = v4480;

    // 0x1412c4e99: sub rsi, r13
    rsi = v4480;

    // 0x1412c4e9c: mov r13, r15
    r13 = v4386;

    // 0x1412c4f16: mov rax, r14
    rax = v4634;

    // 0x1412c4f6d: mov rcx, rax
    rcx = v4769;

    // 0x1412c4f8d: imul rsi, qword ptr [rbp - 0x10]
    rsi = v4807;

    // 0x1412c4fa6: mov r9, r15
    r9 = v4386;

    // 0x1412c4fa9: xor r9, r8
    r9 = v4848;

    // 0x1412c4fb0: mov rcx, r9
    rcx = v4859;

    // 0x1412c4fb7: mov rdi, r9
    rdi = v4859;

    // 0x1412c4fcb: mov rbx, r15
    rbx = v4386;

    // 0x1412c4fce: xor rbx, r11
    rbx = v4888;

    // 0x1412c4fd5: mov rcx, rbx
    rcx = v4899;

    // 0x1412c4fdc: mov rsi, rbx
    rsi = v4899;

    // 0x1412c501b: mov r8, r15
    r8 = v4386;

    // 0x1412c501e: xor r8, rdi
    r8 = v4983;

    // 0x1412c5025: mov rcx, r8
    rcx = v4994;

    // 0x1412c502c: mov r9, r8
    r9 = v4994;

    // 0x1412c5064: xor r15, rdi
    r15 = v5067;

    // 0x1412c506b: mov rcx, r15
    rcx = v5076;

    // 0x1412c5072: mov r9, r15
    r9 = v5076;

    // 0x1412c50b8: mov r11, rax
    r11 = v5172;

    // 0x1412c50bb: mov rax, qword ptr [rbp - 0x100]
    rax = v2673;

    // 0x1412c50c2: mov r13, qword ptr [rax + 0x158]
    r13 = v2059;

    // 0x1412c50d3: mov rdi, r13
    rdi = v5183;

    // 0x1412c50d6: xor rdi, rsi
    rdi = t56;

    // 0x1412c50d9: imul rdi, rsi
    rdi = t57;

    // 0x1412c50dd: mov rcx, rdi
    rcx = v5196;

    // 0x1412c50e0: shr rcx, 0x3c
    rcx = t58;

    // 0x1412c50e4: mov rax, rdi
    rax = v5196;

    // 0x1412c50e7: shr rax, 0x20
    rax = t59;

    // 0x1412c50eb: shr rax, cl
    rax = t60;

    // 0x1412c50f8: mov r9, r13
    r9 = v5183;

    // 0x1412c50fb: xor r9, r8
    r9 = t61;

    // 0x1412c50fe: imul r9, r8
    r9 = t62;

    // 0x1412c5102: mov rcx, r9
    rcx = v5236;

    // 0x1412c5105: shr rcx, 0x3c
    rcx = t63;

    // 0x1412c5109: mov rbx, r9
    rbx = v5236;

    // 0x1412c510c: shr rbx, 0x20
    rbx = t64;

    // 0x1412c5110: shr rbx, cl
    rbx = t65;

    // 0x1412c5113: xor rax, rdi
    rax = t66;

    // 0x1412c5116: imul rax, rsi
    rax = t67;

    // 0x1412c511a: xor rbx, r9
    rbx = t68;

    // 0x1412c511d: imul rbx, r8
    rbx = t69;

    // 0x1412c512b: mov rcx, r11
    rcx = v5179;

    // 0x1412c5135: mov rdx, r11
    rdx = v5179;

    // 0x1412c5146: mov r14, qword ptr [rbp - 0x170]
    r14 = v3421;

    // 0x1412c5179: add rcx, r11
    rcx = v5351;

    // 0x1412c517c: imul rcx, rdi
    rcx = v5353;

    // 0x1412c5180: mov rsi, rcx
    rsi = v5361;

    // 0x1412c518a: xor rbx, rax
    rbx = t70;

    // 0x1412c519a: sete r12b
    r12 = t71;

    // 0x1412c51ac: mov r8, r13
    r8 = v5183;

    // 0x1412c51af: xor r8, rdi
    r8 = t72;

    // 0x1412c51b2: imul r8, rdi
    r8 = t73;

    // 0x1412c51b6: mov rcx, r8
    rcx = v5412;

    // 0x1412c51b9: shr rcx, 0x3c
    rcx = t74;

    // 0x1412c51bd: mov r9, r8
    r9 = v5412;

    // 0x1412c51c0: shr r9, 0x20
    r9 = t75;

    // 0x1412c51c4: shr r9, cl
    r9 = t76;

    // 0x1412c51c7: xor r9, r8
    r9 = t77;

    // 0x1412c51ca: imul r9, rdi
    r9 = t78;

    // 0x1412c51ce: xor r9, rax
    r9 = t79;

    // 0x1412c51de: sete r15b
    r15 = t80;

    // 0x1412c51f0: mov r9, r13
    r9 = v5183;

    // 0x1412c51f3: xor r9, r8
    r9 = t81;

    // 0x1412c51f6: imul r9, r8
    r9 = t82;

    // 0x1412c51fa: mov rcx, r9
    rcx = v5486;

    // 0x1412c51fd: shr rcx, 0x3c
    rcx = t83;

    // 0x1412c5201: mov rbx, r9
    rbx = v5486;

    // 0x1412c5204: shr rbx, 0x20
    rbx = t84;

    // 0x1412c5208: shr rbx, cl
    rbx = t85;

    // 0x1412c520b: xor rbx, r9
    rbx = t86;

    // 0x1412c520e: imul rbx, r8
    rbx = t87;

    // 0x1412c5212: xor rbx, rax
    rbx = t88;

    // 0x1412c5215: mov eax, r15d
    rax = t89;

    // 0x1412c5218: and al, r12b
    rax = t90;

    // 0x1412c5228: sete cl
    rcx = t91;

    // 0x1412c522e: and al, cl
    rax = t92;

    // 0x1412c5230: mov r8, qword ptr [rbp - 0x20]
    r8 = v2988;

    // 0x1412c5234: xor r8, rdi
    r8 = v5401;

    // 0x1412c523b: mov rcx, r8
    rcx = v5575;

    // 0x1412c5242: mov r9, r8
    r9 = v5575;

    // 0x1412c524c: movzx ebx, al
    rbx = t93;

    // 0x1412c524f: or ebx, dword ptr [rbp - 0x88]
    rbx = t94;

    // 0x1412c5260: mov r15, r9
    r15 = v5627;

    // 0x1412c5274: mov r8, r13
    r8 = v5183;

    // 0x1412c5277: xor r8, rdx
    r8 = t95;

    // 0x1412c527a: imul r8, rdx
    r8 = t96;

    // 0x1412c527e: mov rcx, r8
    rcx = v5658;

    // 0x1412c5281: shr rcx, 0x3c
    rcx = t97;

    // 0x1412c5285: mov rdi, r8
    rdi = v5658;

    // 0x1412c5288: shr rdi, 0x20
    rdi = t98;

    // 0x1412c528c: shr rdi, cl
    rdi = t99;

    // 0x1412c5299: mov r10, r13
    r10 = v5183;

    // 0x1412c529c: xor r10, r9
    r10 = t100;

    // 0x1412c529f: imul r10, r9
    r10 = t101;

    // 0x1412c52a3: mov rcx, r10
    rcx = v5698;

    // 0x1412c52a6: shr rcx, 0x3c
    rcx = t102;

    // 0x1412c52aa: mov rax, r10
    rax = v5698;

    // 0x1412c52ad: shr rax, 0x20
    rax = t103;

    // 0x1412c52b1: shr rax, cl
    rax = t104;

    // 0x1412c52b4: xor rdi, r8
    rdi = t105;

    // 0x1412c52b7: imul rdi, rdx
    rdi = t106;

    // 0x1412c52bb: xor rax, r10
    rax = t107;

    // 0x1412c52be: imul rax, r9
    rax = t108;

    // 0x1412c52c2: xor rdi, rax
    rdi = t109;

    // 0x1412c52cf: xor rdx, rdi
    rdx = t110;

    // 0x1412c52dc: mov r8, r13
    r8 = v5183;

    // 0x1412c52df: xor r8, rdi
    r8 = t111;

    // 0x1412c52e2: imul r8, rdi
    r8 = t112;

    // 0x1412c52e6: mov rcx, r8
    rcx = v5776;

    // 0x1412c52e9: shr rcx, 0x3c
    rcx = t113;

    // 0x1412c52ed: mov r9, r8
    r9 = v5776;

    // 0x1412c52f0: shr r9, 0x20
    r9 = t114;

    // 0x1412c52f4: shr r9, cl
    r9 = t115;

    // 0x1412c52f7: xor r9, r8
    r9 = t116;

    // 0x1412c52fa: imul r9, rdi
    r9 = t117;

    // 0x1412c52fe: xor r9, rax
    r9 = t118;

    // 0x1412c530b: xor rcx, r9
    rcx = t119;

    // 0x1412c530e: and ebx, r14d
    rbx = t120;

    // 0x1412c532b: imul rdi, rbx
    rdi = t121;

    // 0x1412c5336: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3391;

    // 0x1412c533c: mov r15, qword ptr [rbp - 0x98]
    r15 = v3372;

    // 0x1412c5346: sub r11, rdi
    r11 = t122;

    // 0x1412c5353: add r8, r11
    r8 = t123;

    // 0x1412c5360: imul r8, rdi
    r8 = v5915;

    // 0x1412c5364: mov r10, r8
    r10 = v5936;

    // 0x1412c5367: or rcx, rdx
    rcx = t124;

    // 0x1412c536a: sete dl
    rdx = t125;

    // 0x1412c536d: and dl, sil
    rdx = t126;

    // 0x1412c5381: mov r8, r13
    r8 = v5183;

    // 0x1412c5384: xor r8, rdi
    r8 = t127;

    // 0x1412c5387: imul r8, rdi
    r8 = t128;

    // 0x1412c538b: mov rcx, r8
    rcx = v5980;

    // 0x1412c538e: shr rcx, 0x3c
    rcx = t129;

    // 0x1412c5392: mov r9, r8
    r9 = v5980;

    // 0x1412c5395: shr r9, 0x20
    r9 = t130;

    // 0x1412c5399: shr r9, cl
    r9 = t131;

    // 0x1412c539c: xor r9, r8
    r9 = t132;

    // 0x1412c539f: imul r9, rdi
    r9 = t133;

    // 0x1412c53a3: xor r9, rax
    r9 = t134;

    // 0x1412c53b5: sete dil
    rdi = t135;

    // 0x1412c53b9: mov rsi, rdi
    rsi = v6044;

    // 0x1412c53c6: mov r8, r13
    r8 = v5183;

    // 0x1412c53c9: xor r8, rdi
    r8 = t136;

    // 0x1412c53cc: imul r8, rdi
    r8 = t137;

    // 0x1412c53d0: mov rcx, r8
    rcx = v6059;

    // 0x1412c53d3: shr rcx, 0x3c
    rcx = t138;

    // 0x1412c53d7: mov r9, r8
    r9 = v6059;

    // 0x1412c53da: shr r9, 0x20
    r9 = t139;

    // 0x1412c53de: shr r9, cl
    r9 = t140;

    // 0x1412c53e1: movzx ecx, dl
    rcx = t141;

    // 0x1412c53e4: and esi, ecx
    rsi = t142;

    // 0x1412c53ed: xor r9, r8
    r9 = t143;

    // 0x1412c53f0: imul r9, rdi
    r9 = t144;

    // 0x1412c53f4: xor r9, rax
    r9 = t145;

    // 0x1412c53f7: add r9, r11
    r9 = t146;

    // 0x1412c53fa: mov rax, r10
    rax = v5940;

    // 0x1412c5401: sub r9, r10
    r9 = t147;

    // 0x1412c540e: add r10, r9
    r10 = t148;

    // 0x1412c5411: imul r10, rsi
    r10 = t149;

    // 0x1412c5415: lea rcx, [rax + r10]
    rcx = t150;

    // 0x1412c5420: mov rax, r11
    rax = v5905;

    // 0x1412c5423: sub rax, rcx
    rax = t151;

    // 0x1412c5430: add r12, rax
    r12 = t152;

    // 0x1412c5433: mov r8, qword ptr [rbp - 0x100]
    r8 = v2673;

    // 0x1412c543a: mov rsi, qword ptr [r8 + 0x1a8]
    rsi = v2755;

    // 0x1412c544b: mov rbx, rsi
    rbx = v6207;

    // 0x1412c5455: mov rcx, rbx
    rcx = v6220;

    // 0x1412c545c: mov rax, rbx
    rax = v6220;

    // 0x1412c5473: mov r14, rsi
    r14 = v6207;

    // 0x1412c547d: mov rcx, r14
    rcx = v6267;

    // 0x1412c5484: mov r13, r14
    r13 = v6267;

    // 0x1412c549c: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4371;

    // 0x1412c54c3: mov r15, rdi
    r15 = v6363;

    // 0x1412c54d7: mov rbx, rsi
    rbx = v6207;

    // 0x1412c54e1: mov rcx, rbx
    rcx = v6389;

    // 0x1412c54e8: mov r14, rbx
    r14 = v6389;

    // 0x1412c5517: mov rbx, rsi
    rbx = v6207;

    // 0x1412c5521: mov rcx, rbx
    rcx = v6459;

    // 0x1412c5528: mov r14, rbx
    r14 = v6459;

    // 0x1412c5559: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3046;

    // 0x1412c555d: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3355;

    // 0x1412c5561: lea rcx, [rdx + rcx]
    rcx = t153;

    // 0x1412c5565: mov r14, qword ptr [r8]
    r14 = v2710;

    // 0x1412c556f: mov rdx, qword ptr [r8 + 8]
    rdx = v2048;

    // 0x1412c5577: mov r9, qword ptr [r8 + 0x30]
    r9 = v2050;

    // 0x1412c5586: mov rdx, qword ptr [r8 + 0x88]
    rdx = v2058;

    // 0x1412c5594: mov rdx, qword ptr [r8 + 0xe8]
    rdx = v2051;

    // 0x1412c55a2: mov rdx, qword ptr [r8 + 0xf8]
    rdx = v2053;

    // 0x1412c55ad: mov r13, qword ptr [r8 + 0x100]
    r13 = v2055;

    // 0x1412c55b4: mov rdx, qword ptr [r8 + 0x150]
    rdx = v2403;

    // 0x1412c55bf: mov rdx, qword ptr [r8 + 0x170]
    rdx = v2049;

    // 0x1412c55cd: mov rdx, qword ptr [r8 + 0x198]
    rdx = v2729;

    // 0x1412c55db: mov rdx, qword ptr [r8 + 0x1a0]
    rdx = v2742;

    // 0x1412c55e9: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3479;

    // 0x1412c55f5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3607;

    // 0x1412c55f9: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3637;

    // 0x1412c55fd: lea rcx, [rdx + rcx]
    rcx = t154;

    // 0x1412c5601: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3670;

    // 0x1412c560d: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3800;

    // 0x1412c5614: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3910;

    // 0x1412c561b: lea rcx, [rdx + rcx]
    rcx = t155;

    // 0x1412c561f: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3982;

    // 0x1412c5650: mov rcx, rsi
    rcx = v6760;

    // 0x1412c5657: mov rdx, rsi
    rdx = v6760;

    // 0x1412c566b: mov r15, qword ptr [rbp - 0xf8]
    r15 = v4048;

    // 0x1412c5687: add r11, rdx
    r11 = t156;

    // 0x1412c568a: sub r11, qword ptr [rbp - 0x48]
    r11 = t157;

    // 0x1412c568e: sub r11, r10
    r11 = t158;

    // 0x1412c5691: sub r11, r12
    r11 = v6840;

    // 0x1412c569e: add rax, r11
    rax = t159;

    // 0x1412c56a1: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5304;

    // 0x1412c56a8: add rcx, r14
    rcx = v6549;

    // 0x1412c56b2: add rcx, qword ptr [rbp - 0x150]
    rcx = t160;

    // 0x1412c56b9: add rcx, qword ptr [rbp - 0x148]
    rcx = t161;

    // 0x1412c56c0: add rcx, r12
    rcx = v6892;

    // 0x1412c56c3: mov rdx, rcx
    rdx = v6900;

    // 0x1412c56d0: add rcx, rdx
    rcx = t162;

    // 0x1412c56d3: mov rdi, rcx
    rdi = v6912;

    // 0x1412c56e2: mov r8, rcx
    r8 = v6931;

    // 0x1412c56e5: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3372;

    // 0x1412c56f4: mov rdx, r15
    rdx = v6793;

    // 0x1412c56fe: mov rbx, r8
    rbx = v6938;

    // 0x1412c5701: add rdi, rax
    rdi = v6920;

    // 0x1412c570d: mov r11, rsi
    r11 = v6940;

    // 0x1412c5715: mov r10, qword ptr [rbp - 0x80]
    r10 = v6562;

    // 0x1412c5719: sub r10, rdx
    r10 = v7006;

    // 0x1412c5724: mov rdi, qword ptr [rbp - 0x168]
    rdi = v5833;

    // 0x1412c572b: mov rax, rdi
    rax = v7025;

    // 0x1412c572e: or rax, r14
    rax = v7027;

    // 0x1412c5731: imul rax, r10
    rax = t163;

    // 0x1412c5735: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v5183;

    // 0x1412c573c: sub rcx, rdx
    rcx = v7040;

    // 0x1412c573f: lea rsi, [rax + rdx]
    rsi = v7036;

    // 0x1412c5743: sub rcx, rax
    rcx = t164;

    // 0x1412c5746: sub r10, rax
    r10 = t165;

    // 0x1412c5749: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5923;

    // 0x1412c5750: imul rcx, rdx
    rcx = v7052;

    // 0x1412c5754: add rsi, rcx
    rsi = t166;

    // 0x1412c5757: sub r10, rcx
    r10 = t167;

    // 0x1412c575a: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v6093;

    // 0x1412c5761: mov r12, rcx
    r12 = v7090;

    // 0x1412c5764: mov r8, qword ptr [rbp - 0x40]
    r8 = v6322;

    // 0x1412c5768: or r12, r8
    r12 = v7092;

    // 0x1412c576b: mov rax, rbx
    rax = v6972;

    // 0x1412c576e: or rax, r12
    rax = v7096;

    // 0x1412c5771: imul r10, rax
    r10 = t168;

    // 0x1412c5775: add r10, rsi
    r10 = t169;

    // 0x1412c577c: sub r9, r13
    r9 = t170;

    // 0x1412c577f: mov rsi, r14
    rsi = v7018;

    // 0x1412c5782: or rsi, rdx
    rsi = v7068;

    // 0x1412c5789: mov r14, rdx
    r14 = v7068;

    // 0x1412c578c: mov rax, rcx
    rax = v7090;

    // 0x1412c578f: or rax, rsi
    rax = t171;

    // 0x1412c5792: or rax, rdi
    rax = t172;

    // 0x1412c579c: mov r10, rdi
    r10 = v7025;

    // 0x1412c579f: imul rax, r9
    rax = t173;

    // 0x1412c57b0: sub rcx, r13
    rcx = t174;

    // 0x1412c57b3: sub rcx, rax
    rcx = t175;

    // 0x1412c57c0: add rsi, rcx
    rsi = t176;

    // 0x1412c57c3: lea rcx, [rax + r13]
    rcx = t177;

    // 0x1412c57c7: sub r9, rax
    r9 = t178;

    // 0x1412c57ce: add rcx, rsi
    rcx = v7233;

    // 0x1412c57d1: mov rax, r9
    rax = v7235;

    // 0x1412c57d4: sub rax, rsi
    rax = v7255;

    // 0x1412c57d7: mov r9, rbx
    r9 = v6972;

    // 0x1412c57e2: add rax, rcx
    rax = v7247;

    // 0x1412c57f9: mov rax, qword ptr [rbp - 0x60]
    rax = v2844;

    // 0x1412c57fd: sub rax, rcx
    rax = t179;

    // 0x1412c580a: add rsi, rax
    rsi = t180;

    // 0x1412c580d: mov rax, qword ptr [rbp - 0xc8]
    rax = v5134;

    // 0x1412c5832: or rdx, qword ptr [rbp - 0x90]
    rdx = v7359;

    // 0x1412c5839: mov rdi, r12
    rdi = v7096;

    // 0x1412c583c: mov r13, r12
    r13 = v7096;

    // 0x1412c5846: or rdi, rdx
    rdi = t181;

    // 0x1412c5849: or rdi, r14
    rdi = t182;

    // 0x1412c584c: mov r12, r14
    r12 = v7163;

    // 0x1412c584f: mov r14, r10
    r14 = v7192;

    // 0x1412c5852: mov r8, r10
    r8 = v7192;

    // 0x1412c5855: or r8, r9
    r8 = v7401;

    // 0x1412c5858: or r8, rdi
    r8 = t183;

    // 0x1412c586c: imul rsi, r8
    rsi = t184;

    // 0x1412c5870: add rax, rsi
    rax = t185;

    // 0x1412c5887: mov rdi, qword ptr [rbp - 0x138]
    rdi = v6590;

    // 0x1412c588e: sub rdi, rsi
    rdi = t186;

    // 0x1412c589b: mov rax, qword ptr [rbp - 0x20]
    rax = v2988;

    // 0x1412c589f: mov r11, rax
    r11 = v7482;

    // 0x1412c58a2: xor r11, r9
    r11 = v7480;

    // 0x1412c58a9: mov rcx, r11
    rcx = v7493;

    // 0x1412c58b0: mov r10, r11
    r10 = v7493;

    // 0x1412c58c4: add r8, rdi
    r8 = t187;

    // 0x1412c58d1: xor rax, rdi
    rax = v7532;

    // 0x1412c58d8: mov rcx, rax
    rcx = v7541;

    // 0x1412c58df: mov rbx, rax
    rbx = v7541;

    // 0x1412c5915: imul rdx, r8
    rdx = v7524;

    // 0x1412c591c: sub rdi, rdx
    rdi = t188;

    // 0x1412c5929: add rcx, rdi
    rcx = t189;

    // 0x1412c592c: imul rcx, r14
    rcx = t190;

    // 0x1412c5930: mov rdi, r12
    rdi = v7397;

    // 0x1412c5933: mov r12, qword ptr [rbp - 0x38]
    r12 = v6972;

    // 0x1412c5937: or rdi, r12
    rdi = v7648;

    // 0x1412c593a: or rdi, r13
    rdi = t191;

    // 0x1412c593d: sub r8, rdx
    r8 = t192;

    // 0x1412c5940: sub r8, rcx
    r8 = t193;

    // 0x1412c5943: imul r8, rdi
    r8 = t194;

    // 0x1412c5947: add rdx, rsi
    rdx = t195;

    // 0x1412c594a: add rdx, rcx
    rdx = t196;

    // 0x1412c5957: add rax, rdx
    rax = t197;

    // 0x1412c595a: add rax, r8
    rax = t198;

    // 0x1412c5967: mov r13, qword ptr [rbp - 0x130]
    r13 = v6577;

    // 0x1412c598c: mov r8, r15
    r8 = v6793;

    // 0x1412c5993: mov rcx, r13
    rcx = v7733;

    // 0x1412c59c9: or rax, r11
    rax = v7879;

    // 0x1412c5a39: or rax, r15
    rax = v8080;

    // 0x1412c5a3c: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3372;

    // 0x1412c5a4b: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v6603;

    // 0x1412c5a52: mov rdx, rsi
    rdx = v8122;

    // 0x1412c5a5c: and rsi, rcx
    rsi = t199;

    // 0x1412c5a5f: mov rdi, rsi
    rdi = v8128;

    // 0x1412c5a65: or rsi, rdi
    rsi = t200;

    // 0x1412c5a68: sub rdx, rax
    rdx = v8124;

    // 0x1412c5a6b: mov rdi, rdx
    rdi = v8146;

    // 0x1412c5a6e: imul rdi, qword ptr [rbp - 0xf0]
    rdi = t201;

    // 0x1412c5a76: sub rsi, rax
    rsi = v8139;

    // 0x1412c5a79: add rax, rdi
    rax = v8156;

    // 0x1412c5a7c: sub rsi, rdi
    rsi = t202;

    // 0x1412c5a7f: sub rdx, rdi
    rdx = t203;

    // 0x1412c5a87: add rax, rsi
    rax = v8168;

    // 0x1412c5a8a: sub rdx, rsi
    rdx = v8184;

    // 0x1412c5a91: add rdx, rax
    rdx = v8196;

    // 0x1412c5a9b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2846;

    // 0x1412c5aae: or rax, rcx
    rax = v8246;

    // 0x1412c5abf: sub r10, rdx
    r10 = v8262;

    // 0x1412c5aca: add rdx, r10
    rdx = v8274;

    // 0x1412c5ad1: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6685;

    // 0x1412c5afa: mov rdi, rcx
    rdi = v8297;

    // 0x1412c5b38: mov r14, rsi
    r14 = v8435;

    // 0x1412c5c47: mov rcx, rax
    rcx = v8869;

    // 0x1412c5c69: mov r15, rcx
    r15 = v8877;

    // 0x1412c5cd3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8278;

    // 0x1412c5cd7: sub r9, rcx
    r9 = v9075;

    // 0x1412c5cdd: imul r9, qword ptr [rbp - 0x90]
    r9 = v9092;

    // 0x1412c5ce5: add r10, r9
    r10 = v9100;

    // 0x1412c5ceb: mov rax, r10
    rax = v9112;

    // 0x1412c5cee: mov r15, qword ptr [rbp - 0x168]
    r15 = v5833;

    // 0x1412c5cf5: imul rax, r15
    rax = t204;

    // 0x1412c5cf9: lea rdx, [r9 + rax]
    rdx = t205;

    // 0x1412c5cfd: add rdx, rcx
    rdx = v9128;

    // 0x1412c5d00: mov r13, qword ptr [rbp - 0x140]
    r13 = v4769;

    // 0x1412c5d07: sub r13, rdx
    r13 = t206;

    // 0x1412c5d0a: imul r13, qword ptr [rbp - 0x88]
    r13 = v9140;

    // 0x1412c5d12: lea rdx, [rcx + r9]
    rdx = v9100;

    // 0x1412c5d16: lea r14, [rax + r13]
    r14 = t207;

    // 0x1412c5d1a: add rdx, r14
    rdx = t208;

    // 0x1412c5d1d: sub r10, r14
    r10 = t209;

    // 0x1412c5d20: mov r14, qword ptr [rbp - 0x160]
    r14 = v6670;

    // 0x1412c5d27: sub r14, rcx
    r14 = v9172;

    // 0x1412c5d2d: sub r14, rax
    r14 = t210;

    // 0x1412c5d30: sub r14, r13
    r14 = t211;

    // 0x1412c5d33: mov r13, qword ptr [rbp - 0x118]
    r13 = v7096;

    // 0x1412c5d3a: imul r10, r13
    r10 = t212;

    // 0x1412c5d3e: add rdx, r10
    rdx = t213;

    // 0x1412c5d41: sub r14, r10
    r14 = t214;

    // 0x1412c5d44: mov r11, qword ptr [rbp - 0x38]
    r11 = v6972;

    // 0x1412c5d4c: add r14, rdx
    r14 = v9212;

    // 0x1412c5d56: mov rax, qword ptr [rbp - 0x28]
    rax = v6706;

    // 0x1412c5d5a: mov r8, qword ptr [rbp - 0x10]
    r8 = v8442;

    // 0x1412c5d81: mov rcx, r8
    rcx = v9265;

    // 0x1412c5d8b: mov r8, rax
    r8 = v9253;

    // 0x1412c5d8e: mov r14, rax
    r14 = v9253;

    // 0x1412c5dc8: mov rdx, rbx
    rdx = v9429;

    // 0x1412c5de6: mov rcx, r14
    rcx = v9319;

    // 0x1412c5e12: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8877;

    // 0x1412c5e2a: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4182;

    // 0x1412c5e31: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4339;

    // 0x1412c5e61: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7145;

    // 0x1412c5e65: or rcx, r13
    rcx = t215;

    // 0x1412c5e68: or rcx, r15
    rcx = t216;

    // 0x1412c5e6b: or rcx, r11
    rcx = v9681;

    // 0x1412c5e72: mov rax, qword ptr [rbp - 0x70]
    rax = v6616;

    // 0x1412c5e76: sub rax, r9
    rax = t217;

    // 0x1412c5e79: imul rax, rcx
    rax = t218;

    // 0x1412c5e7d: add rax, r9
    rax = t219;

    // 0x1412c5e84: mov rax, qword ptr [rbp - 0x78]
    rax = v6631;

    // 0x1412c5e8f: sub rax, rdx
    rax = v9739;

    // 0x1412c5e92: imul rax, qword ptr [rbp - 0x48]
    rax = t220;

    // 0x1412c5e97: add rax, rdx
    rax = v9760;

    // 0x1412c5e9e: mov rdi, qword ptr [rbp - 0x128]
    rdi = v6727;

    // 0x1412c5ec0: mov r9, rdi
    r9 = v9783;

    // 0x1412c5f49: mov r14, qword ptr [rbp - 0xe8]
    r14 = v8323;

    // 0x1412c5f5c: mov rax, qword ptr [rbp - 0xb0]
    rax = v8477;

    // 0x1412c5f72: mov r10, rsi
    r10 = v10046;

    // 0x1412c5ff1: mov r14, qword ptr [rbp - 0x108]
    r14 = v10102;

    // 0x1412c6002: mov r8, qword ptr [rbp - 0x50]
    r8 = v8983;

    // 0x1412c601e: mov r15, r14
    r15 = v10246;

    // 0x1412c60cb: mov r10, qword ptr [rbp - 0xd8]
    r10 = v8593;

    // 0x1412c61b0: mov rax, qword ptr [rbp - 0x18]
    rax = v10439;

    // 0x1412c61c8: mov rax, qword ptr [rbp - 0xe8]
    rax = v8323;

    // 0x1412c61d8: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v8477;

    // 0x1412c61e7: mov rdi, qword ptr [rbp - 0x1d0]
    rdi = v9284;

    // 0x1412c6202: mov rcx, rdi
    rcx = v11016;

    // 0x1412c620d: mov r11, qword ptr [rbp - 0x10]
    r11 = v9265;

    // 0x1412c625e: mov r9, r11
    r9 = v11194;

    // 0x1412c6265: or rdx, r9
    rdx = v11052;

    // 0x1412c628c: mov rax, qword ptr [rbp - 0x120]
    rax = v9429;

    // 0x1412c62e9: or rdx, r9
    rdx = v11420;

    // 0x1412c62ec: mov r12, qword ptr [rbp - 0x128]
    r12 = v9952;

    // 0x1412c6324: mov rax, qword ptr [rbp - 0x50]
    rax = v10401;

    // 0x1412c6347: mov rdx, rax
    rdx = v11509;

    // 0x1412c6361: mov r10, qword ptr [rbp - 0x210]
    r10 = v4563;

    // 0x1412c6368: mov r11, qword ptr [rbp - 0x208]
    r11 = v4590;

    // 0x1412c636f: mov r15, qword ptr [rbp - 0x200]
    r15 = v4829;

    // 0x1412c63c1: mov rdx, qword ptr [rbp - 0x20]
    rdx = v10941;

    // 0x1412c640e: mov rdi, r9
    rdi = v11849;

    // 0x1412c6418: mov rcx, rdi
    rcx = v11867;

    // 0x1412c641f: mov rax, rdi
    rax = v11867;

    // 0x1412c6436: mov r10, r9
    r10 = v11849;

    // 0x1412c6440: mov rcx, r10
    rcx = v11914;

    // 0x1412c6447: mov rdi, r10
    rdi = v11914;

    // 0x1412c6469: mov r8, r9
    r8 = v11849;

    // 0x1412c6473: mov rcx, r8
    rcx = v11976;

    // 0x1412c647a: mov r10, r8
    r10 = v11976;

    // 0x1412c6481: shr r10, cl
    r10 = v11991;

    // 0x1412c64bc: mov rcx, r9
    rcx = v12057;

    // 0x1412c64c3: mov r8, r9
    r8 = v12057;

    // 0x1412c64e7: mov r13, qword ptr [rbp - 0x100]
    r13 = v2673;

    // 0x1412c64ee: mov rax, qword ptr [rbp - 0xf8]
    rax = v6974;

    // 0x1412c64f9: mov rax, qword ptr [rbp - 0x80]
    rax = v7116;

    // 0x1412c6501: mov rax, qword ptr [rbp - 0x150]
    rax = v7282;

    // 0x1412c650c: mov rax, qword ptr [rbp - 0x148]
    rax = v7442;

    // 0x1412c6517: mov rax, qword ptr [rbp - 0x138]
    rax = v7712;

    // 0x1412c6525: mov rax, qword ptr [rbp - 0x130]
    rax = v8216;

    // 0x1412c6533: mov rax, qword ptr [rbp - 0x160]
    rax = v9234;

    // 0x1412c6541: mov rax, qword ptr [rbp - 0x70]
    rax = v9720;

    // 0x1412c654c: mov rax, qword ptr [rbp - 0x78]
    rax = v9764;

    // 0x1412c6559: setne al
    rax = t221;

    // 0x1412c655c: and al, bl
    rax = t222;

    // 0x1412c6568: imul rax, qword ptr [rbp - 0x28]
    rax = v11460;

    // 0x1412c656d: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v5183;

    // 0x1412c6574: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10972;

    // 0x1412c6578: sub rdx, rcx
    rdx = t223;

    // 0x1412c657e: sub rdx, rax
    rdx = t224;

    // 0x1412c6581: imul rdx, qword ptr [rbp - 0x68]
    rdx = t225;

    // 0x1412c6586: add rdx, rcx
    rdx = t226;

    // 0x1412c6590: mov r9, qword ptr [rbp - 0x198]
    r9 = v6657;

    // 0x1412c6597: mov rax, r9
    rax = v12328;

    // 0x1412c659a: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v6644;

    // 0x1412c65a1: and rax, rdi
    rax = t227;

    // 0x1412c65a4: add rax, rax
    rax = t228;

    // 0x1412c65a7: lea rcx, [r9 + rdi]
    rcx = t229;

    // 0x1412c65ab: mov rdx, rcx
    rdx = v12349;

    // 0x1412c65ae: sub rcx, rax
    rcx = t230;

    // 0x1412c65b1: mov rax, rdi
    rax = v12332;

    // 0x1412c65b4: mov rsi, rdi
    rsi = v12332;

    // 0x1412c65b7: mov r10, rdi
    r10 = v12332;

    // 0x1412c65ba: shr r10, 0x25
    r10 = t231;

    // 0x1412c65be: mov rdi, r9
    rdi = v12328;

    // 0x1412c65c1: mov r8, r9
    r8 = v12328;

    // 0x1412c65c8: and r9d, r10d
    r9 = t232;

    // 0x1412c65cb: mov r10, r9
    r10 = v12386;

    // 0x1412c65ce: mov rbx, qword ptr [rbp - 0x140]
    rbx = v9615;

    // 0x1412c65d5: sub rax, rbx
    rax = v12361;

    // 0x1412c65d8: mov r11, qword ptr [rbp - 0xf0]
    r11 = v7174;

    // 0x1412c65df: imul r11, rax
    r11 = t233;

    // 0x1412c65f0: and rdx, r9
    rdx = t234;

    // 0x1412c65f3: shr rsi, 0x26
    rsi = t235;

    // 0x1412c65fe: adc r8d, esi
    r8 = t236;

    // 0x1412c6601: and rcx, r9
    rcx = t237;

    // 0x1412c6607: sbb r8d, r10d
    r8 = t238;

    // 0x1412c660a: shl r8, 0x26
    r8 = t239;

    // 0x1412c660e: sub rcx, rbx
    rcx = v12458;

    // 0x1412c6611: add rcx, r8
    rcx = t240;

    // 0x1412c6614: lea rdx, [r11 + rbx]
    rdx = v12407;

    // 0x1412c6618: sub rcx, r11
    rcx = t241;

    // 0x1412c661b: sub rax, r11
    rax = t242;

    // 0x1412c6623: add rdx, rcx
    rdx = v12505;

    // 0x1412c6626: sub rax, rcx
    rax = v12515;

    // 0x1412c662e: add rax, rdx
    rax = v12527;

    // 0x1412c6666: mov r14, qword ptr [rbp - 0x1a0]
    r14 = v6549;

    // 0x1412c66b0: mov dl, byte ptr [rbp - 3]
    rdx = t243;

    // 0x1412c66b3: mov ebx, edx
    rbx = t244;

    // 0x1412c66b5: mov sil, byte ptr [rbp - 2]
    rsi = t245;

    // 0x1412c66b9: and bl, sil
    rbx = t246;

    // 0x1412c66bc: mov r10b, byte ptr [rbp - 4]
    r10 = t247;

    // 0x1412c66c0: and bl, r10b
    rbx = t248;

    // 0x1412c66c3: and sil, r10b
    rsi = t249;

    // 0x1412c66c6: and sil, dl
    rsi = t250;

    // 0x1412c66c9: or bl, cl
    rbx = t251;

    // 0x1412c66cb: or sil, cl
    rsi = t252;

    // 0x1412c66d8: mov rdx, r14
    rdx = v12611;

    // 0x1412c6706: add r11, r14
    r11 = v12757;

    // 0x1412c6709: movzx edx, sil
    rdx = t253;

    // 0x1412c670d: mov r12, qword ptr [rbp - 0x170]
    r12 = v3421;

    // 0x1412c6714: and edx, r12d
    rdx = t254;

    // 0x1412c6724: imul rdi, rdx
    rdi = t255;

    // 0x1412c6738: mov dl, byte ptr [rbp - 1]
    rdx = t256;

    // 0x1412c673b: and dl, sil
    rdx = t256;

    // 0x1412c6741: mov rsi, qword ptr [rbp - 0x1f0]
    rsi = v6363;

    // 0x1412c6760: lea rax, [r11 + rdi]
    rax = t257;

    // 0x1412c6764: sub r9, rdi
    r9 = t258;

    // 0x1412c6767: sub r8, rdi
    r8 = t259;

    // 0x1412c676a: mov r11, qword ptr [rbp - 0x40]
    r11 = v6322;

    // 0x1412c6772: add rax, r9
    rax = v12899;

    // 0x1412c6775: sub r8, r9
    r8 = v12909;

    // 0x1412c677c: add r8, rax
    r8 = v12923;

    // 0x1412c6782: and al, bl
    rax = t260;

    // 0x1412c6784: mul byte ptr [rbp - 0x10]
    rax = t261;

    // 0x1412c6787: mov ebx, eax
    rbx = t262;

    // 0x1412c6789: sub r10b, al
    r10 = t263;

    // 0x1412c678c: sub dl, al
    rdx = t264;

    // 0x1412c678e: mov eax, r10d
    rax = t265;

    // 0x1412c6791: mul r11b
    rax = t266;

    // 0x1412c6794: mov esi, eax
    rsi = t267;

    // 0x1412c6796: sub dl, al
    rdx = t264;

    // 0x1412c6798: mov eax, edx
    rax = t268;

    // 0x1412c679a: mul r15b
    rax = t269;

    // 0x1412c679d: add cl, bl
    rcx = t270;

    // 0x1412c679f: add cl, sil
    rcx = t270;

    // 0x1412c67a2: add cl, al
    rcx = t270;

    // 0x1412c67a4: add cl, 0xbe
    rcx = t271;

    // 0x1412c67ae: mov rax, r8
    rax = v12943;

    // 0x1412c67b1: shr rax, 0x30
    rax = t272;

    // 0x1412c67c3: shr r8, 0x20
    r8 = t273;

    // 0x1412c67ea: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v3934;

    // 0x1412c680d: mov rax, rcx
    rax = v13097;

    // 0x1412c681b: mov rax, rcx
    rax = v13097;

    // 0x1412c6835: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v6549;

    // 0x1412c6865: mov rdi, qword ptr [rbp - 0x178]
    rdi = v5179;

    // 0x1412c687a: add rax, r9
    rax = v13228;

    // 0x1412c687d: imul rax, qword ptr [rbp - 0x90]
    rax = v13230;

    // 0x1412c6895: imul rcx, qword ptr [rbp - 0x168]
    rcx = t274;

    // 0x1412c689d: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v6093;

    // 0x1412c68a4: or rsi, qword ptr [rbp - 0x88]
    rsi = t275;

    // 0x1412c68ab: sub r9, rcx
    r9 = t276;

    // 0x1412c68b8: add rdx, r9
    rdx = t277;

    // 0x1412c68bb: imul rdx, rsi
    rdx = t278;

    // 0x1412c68bf: sub r9, rdx
    r9 = t279;

    // 0x1412c68cc: add rsi, r9
    rsi = t280;

    // 0x1412c68e1: sub r9, rsi
    r9 = v13295;

    // 0x1412c68e4: add r9, r10
    r9 = t281;

    // 0x1412c68ec: add rdi, r8
    rdi = v13087;

    // 0x1412c68f2: add rdi, rcx
    rdi = t282;

    // 0x1412c68f5: add rdi, rdx
    rdi = t283;

    // 0x1412c68f8: add rdi, rsi
    rdi = v13367;

    // 0x1412c68fb: add rdi, r9
    rdi = v13375;

    // 0x1412c6908: add rax, rdi
    rax = t284;

    // 0x1412c690b: add rax, qword ptr [rbp - 0xf8]
    rax = t285;

    // 0x1412c6912: mov r12, r13
    r12 = v12120;

    // 0x1412c691c: pop rbp
    rbp = v2057;

    // 0x14043adb7: mov rsp, r12
    rsp = v13409;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12135;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12148;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12161;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12174;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12187;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12200;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12213;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12226;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12309;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12547;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043adc7: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t286;
    *(uint8_t*)0x7fff001fee4e = t287;
    *(uint8_t*)0x7fff001fee4d = t288;
    *(uint8_t*)0x7fff001fee4c = t289;
    *(uint8_t*)0x7fff001fee4b = t290;
    *(uint8_t*)0x7fff001fee4a = t291;
    *(uint8_t*)0x7fff001fee49 = t292;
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
    *(uint8_t*)0x7fff001fee77 = t293;
    *(uint8_t*)0x7fff001fee76 = t294;
    *(uint8_t*)0x7fff001fee75 = t295;
    *(uint8_t*)0x7fff001fee74 = t296;
    *(uint8_t*)0x7fff001fee73 = t297;
    *(uint8_t*)0x7fff001fee72 = t298;
    *(uint8_t*)0x7fff001fee71 = t299;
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
    *(uint8_t*)0x7fff001fee97 = t300;
    *(uint8_t*)0x7fff001fee96 = t301;
    *(uint8_t*)0x7fff001fee95 = t302;
    *(uint8_t*)0x7fff001fee94 = t303;
    *(uint8_t*)0x7fff001fee93 = t304;
    *(uint8_t*)0x7fff001fee92 = t305;
    *(uint8_t*)0x7fff001fee91 = t306;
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
    *(uint8_t*)0x7fff001feecf = t307;
    *(uint8_t*)0x7fff001feece = t308;
    *(uint8_t*)0x7fff001feecd = t309;
    *(uint8_t*)0x7fff001feecc = t310;
    *(uint8_t*)0x7fff001feecb = t311;
    *(uint8_t*)0x7fff001feeca = t312;
    *(uint8_t*)0x7fff001feec9 = t313;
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
    *(uint8_t*)0x7fff001fee27 = t314;
    *(uint8_t*)0x7fff001fee26 = t315;
    *(uint8_t*)0x7fff001fee25 = t316;
    *(uint8_t*)0x7fff001fee24 = t317;
    *(uint8_t*)0x7fff001fee23 = t318;
    *(uint8_t*)0x7fff001fee22 = t319;
    *(uint8_t*)0x7fff001fee21 = t320;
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
    *(uint8_t*)0x7fff001fef2f = t321;
    *(uint8_t*)0x7fff001fef2e = t322;
    *(uint8_t*)0x7fff001fef2d = t323;
    *(uint8_t*)0x7fff001fef2c = t324;
    *(uint8_t*)0x7fff001fef2b = t325;
    *(uint8_t*)0x7fff001fef2a = t326;
    *(uint8_t*)0x7fff001fef29 = t327;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t328;
    *(uint8_t*)0x7fff001fef3e = t329;
    *(uint8_t*)0x7fff001fef3d = t330;
    *(uint8_t*)0x7fff001fef3c = t331;
    *(uint8_t*)0x7fff001fef3b = t332;
    *(uint8_t*)0x7fff001fef3a = t333;
    *(uint8_t*)0x7fff001fef39 = t334;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t335;
    *(uint8_t*)0x7fff001fef46 = t336;
    *(uint8_t*)0x7fff001fef45 = t337;
    *(uint8_t*)0x7fff001fef44 = t338;
    *(uint8_t*)0x7fff001fef43 = t339;
    *(uint8_t*)0x7fff001fef42 = t340;
    *(uint8_t*)0x7fff001fef41 = t341;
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
    *(uint8_t*)0x7fff001fef67 = t342;
    *(uint8_t*)0x7fff001fef66 = t343;
    *(uint8_t*)0x7fff001fef65 = t344;
    *(uint8_t*)0x7fff001fef64 = t345;
    *(uint8_t*)0x7fff001fef63 = t346;
    *(uint8_t*)0x7fff001fef62 = t347;
    *(uint8_t*)0x7fff001fef61 = t348;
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
    *(uint8_t*)0x7fff001fef97 = t349;
    *(uint8_t*)0x7fff001fef96 = t350;
    *(uint8_t*)0x7fff001fef95 = t351;
    *(uint8_t*)0x7fff001fef94 = t352;
    *(uint8_t*)0x7fff001fef93 = t353;
    *(uint8_t*)0x7fff001fef92 = t354;
    *(uint8_t*)0x7fff001fef91 = t355;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t356;
    *(uint8_t*)0x7fff001fef9e = t357;
    *(uint8_t*)0x7fff001fef9d = t358;
    *(uint8_t*)0x7fff001fef9c = t359;
    *(uint8_t*)0x7fff001fef9b = t360;
    *(uint8_t*)0x7fff001fef9a = t361;
    *(uint8_t*)0x7fff001fef99 = t362;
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
    *(uint8_t*)0x7fff001fefb7 = t363;
    *(uint8_t*)0x7fff001fefb6 = t364;
    *(uint8_t*)0x7fff001fefb5 = t365;
    *(uint8_t*)0x7fff001fefb4 = t366;
    *(uint8_t*)0x7fff001fefb3 = t367;
    *(uint8_t*)0x7fff001fefb2 = t368;
    *(uint8_t*)0x7fff001fefb1 = t369;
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

    // 0x1403cd5b4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140137d8f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140137d9d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140137daf: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x140137dc1: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x140137dd6: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0xaf;
    *(uint8_t*)0x7fff001feff6 = 0x9e;
    *(uint8_t*)0x7fff001feff5 = 0x46;
    *(uint8_t*)0x7fff001feff4 = 0xc9;
    *(uint8_t*)0x7fff001feff3 = 0x99;
    *(uint8_t*)0x7fff001feff2 = 0x28;
    *(uint8_t*)0x7fff001feff1 = 0x52;
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1412c4997: push rbp
    *(uint8_t*)0x7fff001fee37 = t342;
    *(uint8_t*)0x7fff001fee36 = t343;
    *(uint8_t*)0x7fff001fee35 = t344;
    *(uint8_t*)0x7fff001fee34 = t345;
    *(uint8_t*)0x7fff001fee33 = t346;
    *(uint8_t*)0x7fff001fee32 = t347;
    *(uint8_t*)0x7fff001fee31 = t348;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1412c49a5: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x1412c49b9: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v2846;

    // 0x1412c49c2: mov ecx, r13d
    *(bytes<0>*)<sym> = t370;

    // 0x1412c49c5: and ecx, ebx
    *(bytes<0>*)<sym> = t371;

    // 0x1412c49c7: lea eax, [r13 + 0x528]
    *(bytes<0>*)<sym> = t372;

    // 0x1412c49ce: and eax, ebx
    *(bytes<0>*)<sym> = t373;

    // 0x1412c49d7: mov edx, r8d
    *(bytes<0>*)<sym> = t374;

    // 0x1412c49da: and edx, ebx
    *(bytes<0>*)<sym> = t375;

    // 0x1412c49dc: cmp eax, ecx
    *(bytes<0>*)<sym> = t376;

    // 0x1412c49de: mov ecx, r8d
    *(bytes<0>*)<sym> = t374;

    // 0x1412c49e1: adc ecx, 0
    *(bytes<0>*)<sym> = t377;

    // 0x1412c49e6: and esi, ebx
    *(bytes<0>*)<sym> = t378;

    // 0x1412c49f6: cmp esi, edx
    *(bytes<0>*)<sym> = t379;

    // 0x1412c49f8: mov ecx, r14d
    *(bytes<0>*)<sym> = t380;

    // 0x1412c49ff: movzx esi, cx
    *(bytes<0>*)<sym> = t381;
    *(bytes<0>*)<sym> = t382;

    // 0x1412c4a89: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v2988;

    // 0x1412c4abc: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v3060;

    // 0x1412c4ad7: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t383;
    *(uint8_t*)0x7fff001fedb6 = t384;
    *(uint8_t*)0x7fff001fedb5 = t385;
    *(uint8_t*)0x7fff001fedb4 = t386;
    *(uint8_t*)0x7fff001fedb3 = t387;
    *(uint8_t*)0x7fff001fedb2 = t388;
    *(uint8_t*)0x7fff001fedb1 = t389;
    *(uint64_t*)0x7fff001fedb0 = v3046;

    // 0x1412c4ae4: mov dword ptr [rbp - 0x18c], edi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint32_t*)0x7fff001feca4 = 0x1;

    // 0x1412c4b22: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412c4b29: mov dword ptr [rbp - 0x188], esi
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x1;
    *(uint32_t*)0x7fff001feca8 = 0x1;

    // 0x1412c4b3a: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t390;
    *(uint8_t*)0x7fff001fedbe = t391;
    *(uint8_t*)0x7fff001fedbd = t392;
    *(uint8_t*)0x7fff001fedbc = t393;
    *(uint8_t*)0x7fff001fedbb = t394;
    *(uint8_t*)0x7fff001fedba = t395;
    *(uint8_t*)0x7fff001fedb9 = t396;
    *(uint64_t*)0x7fff001fedb8 = v3355;

    // 0x1412c4b51: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x10c73ed528017264;

    // 0x1412c4b57: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3391;

    // 0x1412c4b67: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3e7fab382d993efa;

    // 0x1412c4b6e: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3421;

    // 0x1412c4b7f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3e7fab382d993ef9;

    // 0x1412c4ba1: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t397;
    *(uint8_t*)0x7fff001fedfe = t398;
    *(uint8_t*)0x7fff001fedfd = t399;
    *(uint8_t*)0x7fff001fedfc = t400;
    *(uint8_t*)0x7fff001fedfb = t401;
    *(uint8_t*)0x7fff001fedfa = t402;
    *(uint8_t*)0x7fff001fedf9 = t403;
    *(uint64_t*)0x7fff001fedf8 = v3479;

    // 0x1412c4bad: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t404;
    *(uint8_t*)0x7fff001fedd6 = t405;
    *(uint8_t*)0x7fff001fedd5 = t406;
    *(uint8_t*)0x7fff001fedd4 = t407;
    *(uint8_t*)0x7fff001fedd3 = t408;
    *(uint8_t*)0x7fff001fedd2 = t409;
    *(uint8_t*)0x7fff001fedd1 = t410;
    *(uint64_t*)0x7fff001fedd0 = v2844;

    // 0x1412c4bb1: lea edx, [rsi + r13]
    *(bytes<0>*)<sym> = t411;

    // 0x1412c4bbb: and edx, r15d
    *(bytes<0>*)<sym> = t412;

    // 0x1412c4bc1: cmp edx, esi
    *(bytes<0>*)<sym> = t413;

    // 0x1412c4bc7: lea esi, [r11 + r8]
    *(bytes<0>*)<sym> = t414;

    // 0x1412c4bd7: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = t415;

    // 0x1412c4be0: and ebx, r11d
    *(bytes<0>*)<sym> = t416;

    // 0x1412c4be3: add ebx, r14d
    *(bytes<0>*)<sym> = t417;

    // 0x1412c4bfa: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t418;
    *(uint8_t*)0x7fff001fee0e = t419;
    *(uint8_t*)0x7fff001fee0d = t420;
    *(uint8_t*)0x7fff001fee0c = t421;
    *(uint8_t*)0x7fff001fee0b = t422;
    *(uint8_t*)0x7fff001fee0a = t423;
    *(uint8_t*)0x7fff001fee09 = t424;
    *(uint64_t*)0x7fff001fee08 = v3607;

    // 0x1412c4c0f: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t425;
    *(uint8_t*)0x7fff001fedde = t426;
    *(uint8_t*)0x7fff001feddd = t427;
    *(uint8_t*)0x7fff001feddc = t428;
    *(uint8_t*)0x7fff001feddb = t429;
    *(uint8_t*)0x7fff001fedda = t430;
    *(uint8_t*)0x7fff001fedd9 = t431;
    *(uint64_t*)0x7fff001fedd8 = v3637;

    // 0x1412c4c20: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t432;
    *(uint8_t*)0x7fff001fede6 = t433;
    *(uint8_t*)0x7fff001fede5 = t434;
    *(uint8_t*)0x7fff001fede4 = t435;
    *(uint8_t*)0x7fff001fede3 = t436;
    *(uint8_t*)0x7fff001fede2 = t437;
    *(uint8_t*)0x7fff001fede1 = t438;
    *(uint64_t*)0x7fff001fede0 = v3670;

    // 0x1412c4c29: add eax, esi
    *(bytes<0>*)<sym> = t439;

    // 0x1412c4c2b: and eax, r15d
    *(bytes<0>*)<sym> = t440;

    // 0x1412c4c30: cmp eax, esi
    *(bytes<0>*)<sym> = t441;

    // 0x1412c4c35: add r8d, ebx
    *(bytes<0>*)<sym> = t442;

    // 0x1412c4c44: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t443;

    // 0x1412c4c4f: and esi, ebx
    *(bytes<0>*)<sym> = t444;

    // 0x1412c4c51: add esi, r14d
    *(bytes<0>*)<sym> = t445;

    // 0x1412c4c9c: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1412c4ca5: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3859;

    // 0x1412c4cb6: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t446;
    *(uint8_t*)0x7fff001fed46 = t447;
    *(uint8_t*)0x7fff001fed45 = t448;
    *(uint8_t*)0x7fff001fed44 = t449;
    *(uint8_t*)0x7fff001fed43 = t450;
    *(uint8_t*)0x7fff001fed42 = t451;
    *(uint8_t*)0x7fff001fed41 = t452;
    *(uint64_t*)0x7fff001fed40 = v3800;

    // 0x1412c4cc4: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t453;
    *(uint8_t*)0x7fff001fed4e = t454;
    *(uint8_t*)0x7fff001fed4d = t455;
    *(uint8_t*)0x7fff001fed4c = t456;
    *(uint8_t*)0x7fff001fed4b = t457;
    *(uint8_t*)0x7fff001fed4a = t458;
    *(uint8_t*)0x7fff001fed49 = t459;
    *(uint64_t*)0x7fff001fed48 = v3910;

    // 0x1412c4d03: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t460;
    *(uint8_t*)0x7fff001fed56 = t461;
    *(uint8_t*)0x7fff001fed55 = t462;
    *(uint8_t*)0x7fff001fed54 = t463;
    *(uint8_t*)0x7fff001fed53 = t464;
    *(uint8_t*)0x7fff001fed52 = t465;
    *(uint8_t*)0x7fff001fed51 = t466;
    *(uint64_t*)0x7fff001fed50 = v3982;

    // 0x1412c4d1b: mov qword ptr [rbp - 0x1b8], r11
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x40;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x3d;
    *(uint64_t*)0x7fff001fec78 = v3934;

    // 0x1412c4d28: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v4048;

    // 0x1412c4d66: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v3359;

    // 0x1412c4d77: mov qword ptr [rbp - 0x218], r8
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x7f;
    *(uint8_t*)0x7fff001fec1c = 0xff;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x1f;
    *(uint8_t*)0x7fff001fec19 = 0xf0;
    *(uint64_t*)0x7fff001fec18 = v4145;

    // 0x1412c4d95: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint64_t*)0x7fff001fed70 = v4182;

    // 0x1412c4e17: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0xff;
    *(uint8_t*)0x7fff001fed7e = 0xff;
    *(uint8_t*)0x7fff001fed7d = 0xff;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint64_t*)0x7fff001fed78 = v4339;

    // 0x1412c4e2a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc54116d5ea14acdc;

    // 0x1412c4e30: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4371;

    // 0x1412c4ed0: mov qword ptr [rbp - 0x210], rbx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x7f;
    *(uint8_t*)0x7fff001fec24 = 0xff;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x1f;
    *(uint8_t*)0x7fff001fec21 = 0xf0;
    *(uint64_t*)0x7fff001fec20 = v4563;

    // 0x1412c4ede: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v4590;

    // 0x1412c4ef2: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0xaf;
    *(uint8_t*)0x7fff001fed9e = 0x9e;
    *(uint8_t*)0x7fff001fed9d = 0x46;
    *(uint8_t*)0x7fff001fed9c = 0xc9;
    *(uint8_t*)0x7fff001fed9b = 0x99;
    *(uint8_t*)0x7fff001fed9a = 0x28;
    *(uint8_t*)0x7fff001fed99 = 0x52;
    *(uint64_t*)0x7fff001fed98 = v3372;

    // 0x1412c4f20: cmp r9, r11
    *(bytes<0>*)<sym> = v4439;

    // 0x1412c4f27: cmp r14, r11
    *(bytes<0>*)<sym> = v4634;

    // 0x1412c4f45: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412c4f4e: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412c4f5f: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v4769;

    // 0x1412c4f95: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = 0x8c;
    *(uint8_t*)0x7fff001fec36 = 0x6;
    *(uint8_t*)0x7fff001fec35 = 0x26;
    *(uint8_t*)0x7fff001fec34 = 0xd6;
    *(uint8_t*)0x7fff001fec33 = 0x46;
    *(uint8_t*)0x7fff001fec32 = 0x2b;
    *(uint8_t*)0x7fff001fec31 = 0xe5;
    *(uint64_t*)0x7fff001fec30 = v4829;

    // 0x1412c5004: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v4959;

    // 0x1412c500e: mov byte ptr [rbp - 5], al
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1412c504d: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x8e;
    *(uint8_t*)0x7fff001fed66 = 0x92;
    *(uint8_t*)0x7fff001fed65 = 0xa3;
    *(uint8_t*)0x7fff001fed64 = 0xfd;
    *(uint64_t*)0x7fff001fed60 = v5043;

    // 0x1412c5057: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x1412c5097: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xfc;
    *(uint8_t*)0x7fff001fed6e = 0xce;
    *(uint8_t*)0x7fff001fed6d = 0x6e;
    *(uint8_t*)0x7fff001fed6c = 0x8;
    *(uint64_t*)0x7fff001fed68 = v5134;

    // 0x1412c50a7: mov dword ptr [rbp - 0x184], esi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint32_t*)0x7fff001fecac = 0x0;

    // 0x1412c512e: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5179;

    // 0x1412c513c: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v5304;

    // 0x1412c5150: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5323;

    // 0x1412c5183: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0xcc;
    *(uint8_t*)0x7fff001fecde = 0xb1;
    *(uint8_t*)0x7fff001fecdd = 0xb5;
    *(uint8_t*)0x7fff001fecdc = 0xbf;
    *(uint64_t*)0x7fff001fecd8 = v5361;

    // 0x1412c5197: cmp rbx, rcx
    *(bytes<0>*)<sym> = t467;

    // 0x1412c519e: mov byte ptr [rbp - 3], r12b
    *(uint8_t*)0x7fff001fee2d = t468;
    *(uint8_t*)0x7fff001fee2d = t468;

    // 0x1412c51db: cmp r9, rcx
    *(bytes<0>*)<sym> = t469;

    // 0x1412c51e2: mov byte ptr [rbp - 4], r15b
    *(uint8_t*)0x7fff001fee2c = t470;
    *(uint8_t*)0x7fff001fee2c = t470;

    // 0x1412c5215: mov eax, r15d
    *(bytes<0>*)<sym> = t471;

    // 0x1412c5225: cmp rbx, rcx
    *(bytes<0>*)<sym> = t472;

    // 0x1412c522b: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = t473;
    *(uint8_t*)0x7fff001fee2e = t473;

    // 0x1412c524c: movzx ebx, al
    *(bytes<0>*)<sym> = t474;
    *(bytes<0>*)<sym> = t475;

    // 0x1412c524f: or ebx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t476;

    // 0x1412c5263: mov qword ptr [rbp - 0x1f8], r9
    *(uint8_t*)0x7fff001fec3f = 0xb0;
    *(uint8_t*)0x7fff001fec3e = 0x64;
    *(uint8_t*)0x7fff001fec3d = 0xd9;
    *(uint8_t*)0x7fff001fec3c = 0x72;
    *(uint8_t*)0x7fff001fec3b = 0xdb;
    *(uint8_t*)0x7fff001fec3a = 0xfb;
    *(uint8_t*)0x7fff001fec39 = 0xd6;
    *(uint64_t*)0x7fff001fec38 = v5627;

    // 0x1412c530e: and ebx, r14d
    *(bytes<0>*)<sym> = t477;

    // 0x1412c5311: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = t478;
    *(uint8_t*)0x7fff001fecce = t479;
    *(uint8_t*)0x7fff001feccd = t480;
    *(uint8_t*)0x7fff001feccc = t481;
    *(uint8_t*)0x7fff001feccb = t482;
    *(uint8_t*)0x7fff001fecca = t483;
    *(uint8_t*)0x7fff001fecc9 = t484;
    *(uint64_t*)0x7fff001fecc8 = v5833;

    // 0x1412c532f: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t485;
    *(uint8_t*)0x7fff001fece6 = t486;
    *(uint8_t*)0x7fff001fece5 = t487;
    *(uint8_t*)0x7fff001fece4 = t488;
    *(uint8_t*)0x7fff001fece3 = t489;
    *(uint8_t*)0x7fff001fece2 = t490;
    *(uint8_t*)0x7fff001fece1 = t491;
    *(uint64_t*)0x7fff001fece0 = v5877;

    // 0x1412c5359: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5923;

    // 0x1412c537a: mov qword ptr [rbp - 0x1a8], r13
    *(uint8_t*)0x7fff001fec8f = t492;
    *(uint8_t*)0x7fff001fec8e = t493;
    *(uint8_t*)0x7fff001fec8d = t494;
    *(uint8_t*)0x7fff001fec8c = t495;
    *(uint8_t*)0x7fff001fec8b = t496;
    *(uint8_t*)0x7fff001fec8a = t497;
    *(uint8_t*)0x7fff001fec89 = t498;
    *(uint64_t*)0x7fff001fec88 = v5183;

    // 0x1412c53b2: cmp r9, rcx
    *(bytes<0>*)<sym> = t499;

    // 0x1412c53e1: movzx ecx, dl
    *(bytes<0>*)<sym> = t500;
    *(bytes<0>*)<sym> = t501;

    // 0x1412c53e4: and esi, ecx
    *(bytes<0>*)<sym> = t502;

    // 0x1412c53e6: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = t503;
    *(uint8_t*)0x7fff001fec86 = t504;
    *(uint8_t*)0x7fff001fec85 = t505;
    *(uint8_t*)0x7fff001fec84 = t506;
    *(uint8_t*)0x7fff001fec83 = t507;
    *(uint8_t*)0x7fff001fec82 = t508;
    *(uint8_t*)0x7fff001fec81 = t509;
    *(uint64_t*)0x7fff001fec80 = v6093;

    // 0x1412c53fd: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t510;
    *(uint8_t*)0x7fff001fedee = t511;
    *(uint8_t*)0x7fff001feded = t512;
    *(uint8_t*)0x7fff001fedec = t513;
    *(uint8_t*)0x7fff001fedeb = t514;
    *(uint8_t*)0x7fff001fedea = t515;
    *(uint8_t*)0x7fff001fede9 = t516;
    *(uint64_t*)0x7fff001fede8 = v5940;

    // 0x1412c5419: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t517;
    *(uint8_t*)0x7fff001fecee = t518;
    *(uint8_t*)0x7fff001feced = t519;
    *(uint8_t*)0x7fff001fecec = t520;
    *(uint8_t*)0x7fff001feceb = t521;
    *(uint8_t*)0x7fff001fecea = t522;
    *(uint8_t*)0x7fff001fece9 = t523;
    *(uint64_t*)0x7fff001fece8 = v6172;

    // 0x1412c54a5: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6322;

    // 0x1412c54bc: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa8f28616d981e09f;

    // 0x1412c54c6: mov qword ptr [rbp - 0x1f0], rdi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v6363;

    // 0x1412c5506: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf701bcd515c5703f;

    // 0x1412c5535: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1412c5556: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x76af535d0b8d2d18;

    // 0x1412c5568: mov qword ptr [rbp - 0x1a0], r14
    *(uint8_t*)0x7fff001fec97 = 0x91;
    *(uint8_t*)0x7fff001fec96 = 0xbe;
    *(uint8_t*)0x7fff001fec95 = 0x91;
    *(uint8_t*)0x7fff001fec94 = 0xf5;
    *(uint8_t*)0x7fff001fec93 = 0xf3;
    *(uint8_t*)0x7fff001fec92 = 0x51;
    *(uint8_t*)0x7fff001fec91 = 0xe;
    *(uint64_t*)0x7fff001fec90 = v6549;

    // 0x1412c5573: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t524;
    *(uint8_t*)0x7fff001fedb6 = t525;
    *(uint8_t*)0x7fff001fedb5 = t526;
    *(uint8_t*)0x7fff001fedb4 = t527;
    *(uint8_t*)0x7fff001fedb3 = t528;
    *(uint8_t*)0x7fff001fedb2 = t529;
    *(uint8_t*)0x7fff001fedb1 = t530;
    *(uint64_t*)0x7fff001fedb0 = v6562;

    // 0x1412c557f: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v6577;

    // 0x1412c558d: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t531;
    *(uint8_t*)0x7fff001fecfe = t532;
    *(uint8_t*)0x7fff001fecfd = t533;
    *(uint8_t*)0x7fff001fecfc = t534;
    *(uint8_t*)0x7fff001fecfb = t535;
    *(uint8_t*)0x7fff001fecfa = t536;
    *(uint8_t*)0x7fff001fecf9 = t537;
    *(uint64_t*)0x7fff001fecf8 = v6590;

    // 0x1412c559b: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t538;
    *(uint8_t*)0x7fff001fed8e = t539;
    *(uint8_t*)0x7fff001fed8d = t540;
    *(uint8_t*)0x7fff001fed8c = t541;
    *(uint8_t*)0x7fff001fed8b = t542;
    *(uint8_t*)0x7fff001fed8a = t543;
    *(uint8_t*)0x7fff001fed89 = t544;
    *(uint64_t*)0x7fff001fed88 = v6603;

    // 0x1412c55a9: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t545;
    *(uint8_t*)0x7fff001fedc6 = t546;
    *(uint8_t*)0x7fff001fedc5 = t547;
    *(uint8_t*)0x7fff001fedc4 = t548;
    *(uint8_t*)0x7fff001fedc3 = t549;
    *(uint8_t*)0x7fff001fedc2 = t550;
    *(uint8_t*)0x7fff001fedc1 = t551;
    *(uint64_t*)0x7fff001fedc0 = v6616;

    // 0x1412c55bb: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t552;
    *(uint8_t*)0x7fff001fedbe = t553;
    *(uint8_t*)0x7fff001fedbd = t554;
    *(uint8_t*)0x7fff001fedbc = t555;
    *(uint8_t*)0x7fff001fedbb = t556;
    *(uint8_t*)0x7fff001fedba = t557;
    *(uint8_t*)0x7fff001fedb9 = t558;
    *(uint64_t*)0x7fff001fedb8 = v6631;

    // 0x1412c55c6: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = t559;
    *(uint8_t*)0x7fff001fec56 = t560;
    *(uint8_t*)0x7fff001fec55 = t561;
    *(uint8_t*)0x7fff001fec54 = t562;
    *(uint8_t*)0x7fff001fec53 = t563;
    *(uint8_t*)0x7fff001fec52 = t564;
    *(uint8_t*)0x7fff001fec51 = t565;
    *(uint64_t*)0x7fff001fec50 = v6644;

    // 0x1412c55d4: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0xf9;
    *(uint8_t*)0x7fff001fec9e = 0x75;
    *(uint8_t*)0x7fff001fec9d = 0xf0;
    *(uint8_t*)0x7fff001fec9c = 0x95;
    *(uint8_t*)0x7fff001fec9b = 0xbc;
    *(uint8_t*)0x7fff001fec9a = 0xff;
    *(uint8_t*)0x7fff001fec99 = 0x84;
    *(uint64_t*)0x7fff001fec98 = v6657;

    // 0x1412c55e2: mov qword ptr [rbp - 0x160], rdx
    *(uint64_t*)0x7fff001fecd0 = v6670;

    // 0x1412c55f1: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6685;

    // 0x1412c5609: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6706;

    // 0x1412c562a: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v6727;

    // 0x1412c5638: mov dword ptr [rbp - 0x180], r15d
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint8_t*)0x7fff001fecb0 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x1412c5680: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0xba;
    *(uint8_t*)0x7fff001fec4e = 0x66;
    *(uint8_t*)0x7fff001fec4d = 0xd3;
    *(uint8_t*)0x7fff001fec4c = 0x42;
    *(uint8_t*)0x7fff001fec4b = 0x6c;
    *(uint8_t*)0x7fff001fec4a = 0x28;
    *(uint8_t*)0x7fff001fec49 = 0x63;
    *(uint64_t*)0x7fff001fec48 = v6806;

    // 0x1412c56d9: mov dword ptr [rbp - 0x158], ecx
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x1412c5704: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t566;
    *(uint8_t*)0x7fff001fed3e = t567;
    *(uint8_t*)0x7fff001fed3d = t568;
    *(uint8_t*)0x7fff001fed3c = t569;
    *(uint8_t*)0x7fff001fed3b = t570;
    *(uint8_t*)0x7fff001fed3a = t571;
    *(uint8_t*)0x7fff001fed39 = t572;
    *(uint64_t*)0x7fff001fed38 = v6974;

    // 0x1412c5778: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t573;
    *(uint8_t*)0x7fff001fedb6 = t574;
    *(uint8_t*)0x7fff001fedb5 = t575;
    *(uint8_t*)0x7fff001fedb4 = t576;
    *(uint8_t*)0x7fff001fedb3 = t577;
    *(uint8_t*)0x7fff001fedb2 = t578;
    *(uint8_t*)0x7fff001fedb1 = t579;
    *(uint64_t*)0x7fff001fedb0 = v7116;

    // 0x1412c5785: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v7145;

    // 0x1412c5795: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t580;
    *(uint8_t*)0x7fff001fed46 = t581;
    *(uint8_t*)0x7fff001fed45 = t582;
    *(uint8_t*)0x7fff001fed44 = t583;
    *(uint8_t*)0x7fff001fed43 = t584;
    *(uint8_t*)0x7fff001fed42 = t585;
    *(uint8_t*)0x7fff001fed41 = t586;
    *(uint64_t*)0x7fff001fed40 = v7174;

    // 0x1412c57da: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6972;

    // 0x1412c57e5: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t587;
    *(uint8_t*)0x7fff001fece6 = t588;
    *(uint8_t*)0x7fff001fece5 = t589;
    *(uint8_t*)0x7fff001fece4 = t590;
    *(uint8_t*)0x7fff001fece3 = t591;
    *(uint8_t*)0x7fff001fece2 = t592;
    *(uint8_t*)0x7fff001fece1 = t593;
    *(uint64_t*)0x7fff001fece0 = v7282;

    // 0x1412c583f: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = t594;
    *(uint8_t*)0x7fff001fed1e = t595;
    *(uint8_t*)0x7fff001fed1d = t596;
    *(uint8_t*)0x7fff001fed1c = t597;
    *(uint8_t*)0x7fff001fed1b = t507;
    *(uint8_t*)0x7fff001fed1a = t508;
    *(uint8_t*)0x7fff001fed19 = t509;
    *(uint64_t*)0x7fff001fed18 = v7096;

    // 0x1412c585b: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t598;
    *(uint8_t*)0x7fff001fedee = t599;
    *(uint8_t*)0x7fff001feded = t600;
    *(uint8_t*)0x7fff001fedec = t601;
    *(uint8_t*)0x7fff001fedeb = t602;
    *(uint8_t*)0x7fff001fedea = t603;
    *(uint8_t*)0x7fff001fede9 = t604;
    *(uint64_t*)0x7fff001fede8 = v7410;

    // 0x1412c5873: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t605;
    *(uint8_t*)0x7fff001fecee = t606;
    *(uint8_t*)0x7fff001feced = t607;
    *(uint8_t*)0x7fff001fecec = t608;
    *(uint8_t*)0x7fff001feceb = t609;
    *(uint8_t*)0x7fff001fecea = t610;
    *(uint8_t*)0x7fff001fece9 = t611;
    *(uint64_t*)0x7fff001fece8 = v7442;

    // 0x1412c595d: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t612;
    *(uint8_t*)0x7fff001fecfe = t613;
    *(uint8_t*)0x7fff001fecfd = t614;
    *(uint8_t*)0x7fff001fecfc = t615;
    *(uint8_t*)0x7fff001fecfb = t616;
    *(uint8_t*)0x7fff001fecfa = t617;
    *(uint8_t*)0x7fff001fecf9 = t618;
    *(uint64_t*)0x7fff001fecf8 = v7712;

    // 0x1412c59a9: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412c59b0: cmp eax, edi
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x1412c59e2: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412c59ef: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412c5a02: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0xffe80000;

    // 0x1412c5a0f: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x3e80000;

    // 0x1412c5a94: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t619;
    *(uint8_t*)0x7fff001fed06 = t620;
    *(uint8_t*)0x7fff001fed05 = t621;
    *(uint8_t*)0x7fff001fed04 = t622;
    *(uint8_t*)0x7fff001fed03 = t623;
    *(uint8_t*)0x7fff001fed02 = t624;
    *(uint8_t*)0x7fff001fed01 = t625;
    *(uint64_t*)0x7fff001fed00 = v8216;

    // 0x1412c5acd: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v8278;

    // 0x1412c5af3: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0xe6;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8323;

    // 0x1412c5b06: cmp esi, eax
    *(bytes<0>*)<sym> = 0x1289af3;

    // 0x1412c5b1c: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x181f6af;

    // 0x1412c5b3b: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x30;
    *(uint8_t*)0x7fff001fed51 = 0xec;
    *(uint64_t*)0x7fff001fed50 = v8435;

    // 0x1412c5b42: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8442;

    // 0x1412c5b51: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x44;
    *(uint64_t*)0x7fff001fed80 = v8477;

    // 0x1412c5b6e: mov dword ptr [rbp - 0x120], eax
    *(uint32_t*)0x7fff001fed10 = 0x8802;

    // 0x1412c5b8d: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0xd;
    *(uint64_t*)0x7fff001fec68 = v8555;

    // 0x1412c5b9a: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8573;

    // 0x1412c5ba6: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x5e;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8593;

    // 0x1412c5bb9: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x94;
    *(uint8_t*)0x7fff001fec59 = 0x4d;
    *(uint64_t*)0x7fff001fec58 = v8620;

    // 0x1412c5bca: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0xfe000000;

    // 0x1412c5bd5: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8665;

    // 0x1412c5be1: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0xb1b95f;

    // 0x1412c5be7: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x1412c5bfe: mov dword ptr [rbp - 0xa8], ebx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x12;
    *(uint32_t*)0x7fff001fed88 = 0x1231;

    // 0x1412c5c0e: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0xffff77fe;

    // 0x1412c5c34: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x944d79;

    // 0x1412c5c3c: test r14d, r14d
    *(bytes<0>*)<sym> = 0x2944d79;

    // 0x1412c5c57: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0xffdde667;

    // 0x1412c5c60: mov dword ptr [rbp - 0x108], eax
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x1412c5c6c: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v8877;

    // 0x1412c5c77: mov dword ptr [rbp - 0xd0], eax
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint32_t*)0x7fff001fed60 = 0x48a;

    // 0x1412c5c7f: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0xffffedcf;

    // 0x1412c5c97: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v8983;

    // 0x1412c5ca2: mov dword ptr [rbp - 0x17c], ebx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint32_t*)0x7fff001fecb4 = 0x0;

    // 0x1412c5cab: mov dword ptr [rbp - 0xc8], r8d
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1412c5d4f: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = t626;
    *(uint8_t*)0x7fff001fecd6 = t627;
    *(uint8_t*)0x7fff001fecd5 = t628;
    *(uint8_t*)0x7fff001fecd4 = t629;
    *(uint8_t*)0x7fff001fecd3 = t630;
    *(uint8_t*)0x7fff001fecd2 = t631;
    *(uint8_t*)0x7fff001fecd1 = t632;
    *(uint64_t*)0x7fff001fecd0 = v9234;

    // 0x1412c5d7a: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0xe7;
    *(uint8_t*)0x7fff001fec62 = 0x8e;
    *(uint8_t*)0x7fff001fec61 = 0x84;
    *(uint64_t*)0x7fff001fec60 = v9284;

    // 0x1412c5d84: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v9265;

    // 0x1412c5dad: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xfe815552;

    // 0x1412c5dbd: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x20fda06;

    // 0x1412c5dcb: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x60;
    *(uint8_t*)0x7fff001fed12 = 0xbc;
    *(uint8_t*)0x7fff001fed11 = 0x27;
    *(uint64_t*)0x7fff001fed10 = v9429;

    // 0x1412c5e00: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0xfeb654e1;

    // 0x1412c5e0a: cmp r8d, esi
    *(bytes<0>*)<sym> = 0xfd49ab1f;

    // 0x1412c5e1c: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0xc0;
    *(uint8_t*)0x7fff001fedd9 = 0xfb;
    *(uint64_t*)0x7fff001fedd8 = v9568;

    // 0x1412c5e28: cmp edi, esi
    *(bytes<0>*)<sym> = 0xfe05d29d;

    // 0x1412c5e6e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t633;
    *(uint8_t*)0x7fff001fedce = t634;
    *(uint8_t*)0x7fff001fedcd = t635;
    *(uint8_t*)0x7fff001fedcc = t636;
    *(uint8_t*)0x7fff001fedcb = t637;
    *(uint8_t*)0x7fff001fedca = t638;
    *(uint8_t*)0x7fff001fedc9 = t639;
    *(uint64_t*)0x7fff001fedc8 = v9688;

    // 0x1412c5e80: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t640;
    *(uint8_t*)0x7fff001fedc6 = t641;
    *(uint8_t*)0x7fff001fedc5 = t642;
    *(uint8_t*)0x7fff001fedc4 = t643;
    *(uint8_t*)0x7fff001fedc3 = t644;
    *(uint8_t*)0x7fff001fedc2 = t645;
    *(uint8_t*)0x7fff001fedc1 = t646;
    *(uint64_t*)0x7fff001fedc0 = v9720;

    // 0x1412c5e88: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v9615;

    // 0x1412c5e9a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t647;
    *(uint8_t*)0x7fff001fedbe = t648;
    *(uint8_t*)0x7fff001fedbd = t649;
    *(uint8_t*)0x7fff001fedbc = t650;
    *(uint8_t*)0x7fff001fedbb = t651;
    *(uint8_t*)0x7fff001fedba = t652;
    *(uint8_t*)0x7fff001fedb9 = t653;
    *(uint64_t*)0x7fff001fedb8 = v9764;

    // 0x1412c5ecc: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x2d571aa;

    // 0x1412c5ee3: cmp eax, edx
    *(bytes<0>*)<sym> = 0x1bfba52;

    // 0x1412c5f31: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x71;
    *(uint8_t*)0x7fff001fed0a = 0xaa;
    *(uint8_t*)0x7fff001fed09 = 0xd3;
    *(uint64_t*)0x7fff001fed08 = v9952;

    // 0x1412c5f42: mov dword ptr [rbp - 0xb8], r8d
    *(uint8_t*)0x7fff001fed7b = 0x3;
    *(uint8_t*)0x7fff001fed7a = 0x15;
    *(uint8_t*)0x7fff001fed79 = 0xa0;
    *(uint32_t*)0x7fff001fed78 = 0x315a08c;

    // 0x1412c5f88: mov dword ptr [rbp - 0x2c], esi
    *(uint8_t*)0x7fff001fee07 = 0x2;
    *(uint8_t*)0x7fff001fee06 = 0x52;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x2520000;

    // 0x1412c5f8d: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0xfe560000;

    // 0x1412c5f94: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v10102;

    // 0x1412c5fb1: cmp esi, r8d
    *(bytes<0>*)<sym> = 0xfdaad356;

    // 0x1412c5fcc: mov dword ptr [rbp - 0x110], eax
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x1;

    // 0x1412c5fd4: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x18ad868;

    // 0x1412c5fda: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x1412c604f: cmp r13d, esi
    *(bytes<0>*)<sym> = 0xea5f74;

    // 0x1412c605c: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x17;
    *(uint8_t*)0x7fff001fede2 = 0x3d;
    *(uint8_t*)0x7fff001fede1 = 0x5a;
    *(uint64_t*)0x7fff001fede0 = v10401;

    // 0x1412c6072: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v10439;

    // 0x1412c6079: mov dword ptr [rbp - 0x118], r8d
    *(uint8_t*)0x7fff001fed1b = 0x1;
    *(uint8_t*)0x7fff001fed1a = 0x85;
    *(uint8_t*)0x7fff001fed19 = 0x12;
    *(uint32_t*)0x7fff001fed18 = 0x185129a;

    // 0x1412c608c: cmp ecx, dword ptr [rbp - 0x2c]
    *(bytes<0>*)<sym> = 0xb55c;

    // 0x1412c6096: test edx, edx
    *(bytes<0>*)<sym> = 0x252b55c;

    // 0x1412c60b1: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0xfe52b55d;

    // 0x1412c60ba: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x252b55d;

    // 0x1412c612a: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x149ab1e;

    // 0x1412c6145: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0xff7edff7;

    // 0x1412c614f: test edi, edi
    *(bytes<0>*)<sym> = 0x812009;

    // 0x1412c6166: cmp eax, 0x1962dd9
    *(bytes<0>*)<sym> = 0x3b677c;

    // 0x1412c6174: cmp r10d, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = 0xffc49884;

    // 0x1412c61a8: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0xff;
    *(uint8_t*)0x7fff001fee12 = 0x3f;
    *(uint8_t*)0x7fff001fee11 = 0x19;
    *(uint64_t*)0x7fff001fee10 = v10941;

    // 0x1412c61c4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x95;
    *(uint8_t*)0x7fff001fee1e = 0x16;
    *(uint8_t*)0x7fff001fee1d = 0x14;
    *(uint8_t*)0x7fff001fee1c = 0x4a;
    *(uint8_t*)0x7fff001fee1b = 0x68;
    *(uint8_t*)0x7fff001fee1a = 0xf6;
    *(uint8_t*)0x7fff001fee19 = 0x7c;
    *(uint64_t*)0x7fff001fee18 = v10972;

    // 0x1412c6222: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x38e84b4;

    // 0x1412c622b: cmp edx, 0x200000
    *(bytes<0>*)<sym> = 0xfffffb4c;

    // 0x1412c6237: cmp esi, r9d
    *(bytes<0>*)<sym> = 0xfffffb4c;

    // 0x1412c6244: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11141;

    // 0x1412c624a: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0xfc717001;

    // 0x1412c626b: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412c627b: test r10d, r10d
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1412c62a7: cmp edi, r15d
    *(bytes<0>*)<sym> = 0xffffffc2;

    // 0x1412c62bf: test r15d, r15d
    *(bytes<0>*)<sym> = 0x3e;

    // 0x1412c62d1: and dword ptr [rbp - 0xc0], r9d
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1412c6305: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x6a;
    *(uint8_t*)0x7fff001fee0e = 0xe9;
    *(uint8_t*)0x7fff001fee0d = 0xeb;
    *(uint8_t*)0x7fff001fee0c = 0xb5;
    *(uint8_t*)0x7fff001fee0b = 0x97;
    *(uint8_t*)0x7fff001fee0a = 0x29;
    *(uint8_t*)0x7fff001fee09 = 0x7e;
    *(uint64_t*)0x7fff001fee08 = v11460;

    // 0x1412c631c: cmp dword ptr [rbp - 0x10], r9d
    *(bytes<0>*)<sym> = 0xff098316;

    // 0x1412c6339: cmp r15d, 0x1b84771
    *(bytes<0>*)<sym> = 0x185129a;

    // 0x1412c635b: cmp r10d, esi
    *(bytes<0>*)<sym> = 0xfe7aed66;

    // 0x1412c6376: mov qword ptr [r11 + r10], r15
    *(uint8_t*)0x7fff001ff00f = 0x8c;
    *(uint8_t*)0x7fff001ff00e = 0x6;
    *(uint8_t*)0x7fff001ff00d = 0x26;
    *(uint8_t*)0x7fff001ff00c = 0xd6;
    *(uint8_t*)0x7fff001ff00b = 0x46;
    *(uint8_t*)0x7fff001ff00a = 0x2b;
    *(uint8_t*)0x7fff001ff009 = 0xe5;
    *(uint64_t*)0x7fff001ff008 = v11610;

    // 0x1412c6394: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x200000;

    // 0x1412c63a6: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412c64f5: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = t654;
    *(uint8_t*)0x7fff001fee46 = t655;
    *(uint8_t*)0x7fff001fee45 = t656;
    *(uint8_t*)0x7fff001fee44 = t657;
    *(uint8_t*)0x7fff001fee43 = t658;
    *(uint8_t*)0x7fff001fee42 = t659;
    *(uint8_t*)0x7fff001fee41 = t660;
    *(uint64_t*)0x7fff001fee40 = v12122;

    // 0x1412c64fd: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t661;
    *(uint8_t*)0x7fff001fee4e = t662;
    *(uint8_t*)0x7fff001fee4d = t663;
    *(uint8_t*)0x7fff001fee4c = t664;
    *(uint8_t*)0x7fff001fee4b = t665;
    *(uint8_t*)0x7fff001fee4a = t666;
    *(uint8_t*)0x7fff001fee49 = t667;
    *(uint64_t*)0x7fff001fee48 = v12135;

    // 0x1412c6508: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t668;
    *(uint8_t*)0x7fff001fee76 = t669;
    *(uint8_t*)0x7fff001fee75 = t670;
    *(uint8_t*)0x7fff001fee74 = t671;
    *(uint8_t*)0x7fff001fee73 = t672;
    *(uint8_t*)0x7fff001fee72 = t673;
    *(uint8_t*)0x7fff001fee71 = t674;
    *(uint64_t*)0x7fff001fee70 = v12148;

    // 0x1412c6513: mov qword ptr [r13 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t675;
    *(uint8_t*)0x7fff001fee96 = t676;
    *(uint8_t*)0x7fff001fee95 = t677;
    *(uint8_t*)0x7fff001fee94 = t678;
    *(uint8_t*)0x7fff001fee93 = t679;
    *(uint8_t*)0x7fff001fee92 = t680;
    *(uint8_t*)0x7fff001fee91 = t681;
    *(uint64_t*)0x7fff001fee90 = v12161;

    // 0x1412c651e: mov qword ptr [r13 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t682;
    *(uint8_t*)0x7fff001feece = t683;
    *(uint8_t*)0x7fff001feecd = t684;
    *(uint8_t*)0x7fff001feecc = t685;
    *(uint8_t*)0x7fff001feecb = t686;
    *(uint8_t*)0x7fff001feeca = t687;
    *(uint8_t*)0x7fff001feec9 = t688;
    *(uint64_t*)0x7fff001feec8 = v12174;

    // 0x1412c652c: mov qword ptr [r13 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t689;
    *(uint8_t*)0x7fff001fef2e = t690;
    *(uint8_t*)0x7fff001fef2d = t691;
    *(uint8_t*)0x7fff001fef2c = t692;
    *(uint8_t*)0x7fff001fef2b = t693;
    *(uint8_t*)0x7fff001fef2a = t694;
    *(uint8_t*)0x7fff001fef29 = t695;
    *(uint64_t*)0x7fff001fef28 = v12187;

    // 0x1412c653a: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t696;
    *(uint8_t*)0x7fff001fef36 = t697;
    *(uint8_t*)0x7fff001fef35 = t698;
    *(uint8_t*)0x7fff001fef34 = t699;
    *(uint8_t*)0x7fff001fef33 = t700;
    *(uint8_t*)0x7fff001fef32 = t701;
    *(uint8_t*)0x7fff001fef31 = t702;
    *(uint64_t*)0x7fff001fef30 = v12200;

    // 0x1412c6545: mov qword ptr [r13 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t703;
    *(uint8_t*)0x7fff001fef3e = t704;
    *(uint8_t*)0x7fff001fef3d = t705;
    *(uint8_t*)0x7fff001fef3c = t706;
    *(uint8_t*)0x7fff001fef3b = t707;
    *(uint8_t*)0x7fff001fef3a = t708;
    *(uint8_t*)0x7fff001fef39 = t709;
    *(uint64_t*)0x7fff001fef38 = v12213;

    // 0x1412c6550: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t710;
    *(uint8_t*)0x7fff001fef96 = t711;
    *(uint8_t*)0x7fff001fef95 = t712;
    *(uint8_t*)0x7fff001fef94 = t713;
    *(uint8_t*)0x7fff001fef93 = t714;
    *(uint8_t*)0x7fff001fef92 = t715;
    *(uint8_t*)0x7fff001fef91 = t716;
    *(uint64_t*)0x7fff001fef90 = v12226;

    // 0x1412c6589: mov qword ptr [r13 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t717;
    *(uint8_t*)0x7fff001fef9e = t718;
    *(uint8_t*)0x7fff001fef9d = t719;
    *(uint8_t*)0x7fff001fef9c = t720;
    *(uint8_t*)0x7fff001fef9b = t721;
    *(uint8_t*)0x7fff001fef9a = t722;
    *(uint8_t*)0x7fff001fef99 = t723;
    *(uint64_t*)0x7fff001fef98 = v12309;

    // 0x1412c65c8: and r9d, r10d
    *(bytes<0>*)<sym> = t724;

    // 0x1412c65fb: cmp rdx, rdi
    *(bytes<0>*)<sym> = t725;

    // 0x1412c65fe: adc r8d, esi
    *(bytes<0>*)<sym> = t726;

    // 0x1412c6604: cmp rdx, rcx
    *(bytes<0>*)<sym> = t727;

    // 0x1412c6607: sbb r8d, r10d
    *(bytes<0>*)<sym> = t728;

    // 0x1412c6631: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t729;
    *(uint8_t*)0x7fff001fefb6 = t730;
    *(uint8_t*)0x7fff001fefb5 = t731;
    *(uint8_t*)0x7fff001fefb4 = t732;
    *(uint8_t*)0x7fff001fefb3 = t733;
    *(uint8_t*)0x7fff001fefb2 = t734;
    *(uint8_t*)0x7fff001fefb1 = t735;
    *(uint64_t*)0x7fff001fefb0 = v12547;

    // 0x1412c66b3: mov ebx, edx
    *(bytes<0>*)<sym> = t736;

    // 0x1412c6709: movzx edx, sil
    *(bytes<0>*)<sym> = t737;
    *(bytes<0>*)<sym> = t738;

    // 0x1412c6714: and edx, r12d
    *(bytes<0>*)<sym> = t739;

    // 0x1412c671a: mov dword ptr [rbp - 0x10], esi
    *(uint8_t*)0x7fff001fee23 = 0x8;
    *(uint8_t*)0x7fff001fee22 = 0x4c;
    *(uint8_t*)0x7fff001fee21 = 0x3;
    *(uint32_t*)0x7fff001fee20 = 0x84c0375;

    // 0x1412c6787: mov ebx, eax
    *(bytes<0>*)<sym> = t740;

    // 0x1412c678e: mov eax, r10d
    *(bytes<0>*)<sym> = t741;

    // 0x1412c6794: mov esi, eax
    *(bytes<0>*)<sym> = t742;

    // 0x1412c6798: mov eax, edx
    *(bytes<0>*)<sym> = t743;

    // 0x1412c67b5: mov byte ptr [r13 + 0x19f], al
    *(uint8_t*)0x7fff001fefdf = t744;
    *(uint8_t*)0x7fff001fefdf = t744;

    // 0x1412c67bc: mov dword ptr [r13 + 0x199], r8d
    *(uint8_t*)0x7fff001fefdc = t745;
    *(uint8_t*)0x7fff001fefdb = t746;
    *(uint8_t*)0x7fff001fefda = t747;
    *(uint8_t*)0x7fff001fefd9 = t748;
    *(uint32_t*)0x7fff001fefd9 = t749;

    // 0x1412c67c7: mov word ptr [r13 + 0x19d], r8w
    *(uint8_t*)0x7fff001fefde = t750;
    *(uint8_t*)0x7fff001fefdd = t751;
    *(uint16_t*)0x7fff001fefdd = t752;

    // 0x1412c6814: mov byte ptr [r13 + 0x1a7], al
    *(uint8_t*)0x7fff001fefe7 = 0xb0;

    // 0x1412c6822: mov word ptr [r13 + 0x1a5], cx
    *(uint8_t*)0x7fff001fefe6 = 0x1b;
    *(uint8_t*)0x7fff001fefe5 = 0x3d;
    *(uint16_t*)0x7fff001fefe5 = 0x1b3d;

    // 0x1412c682e: mov dword ptr [r13 + 0x1a1], eax
    *(uint8_t*)0x7fff001fefe4 = 0xd0;
    *(uint8_t*)0x7fff001fefe3 = 0xce;
    *(uint8_t*)0x7fff001fefe2 = 0x67;
    *(uint8_t*)0x7fff001fefe1 = 0xae;
    *(uint32_t*)0x7fff001fefe1 = 0xd0ce67ae;

    // 0x1412c684c: mov qword ptr [r13 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x41;
    *(uint8_t*)0x7fff001fefe9 = 0x36;
    *(uint64_t*)0x7fff001fefe8 = v13191;

    // 0x14043adba: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xad;
    *(uint64_t*)0x7fff001fee38 = 0x14043adbf;

    // 0x14043adc7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xad;
    *(uint64_t*)0x7fff001feff8 = 0x14043adcb;

    // 0x8c0626d6462be578: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t753;
    *(uint8_t*)0x8c0626d6462be578 = t753;

    // 0x8c0626d6462be57a: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t754;
    *(uint8_t*)0x8c0626d6462be578 = t754;

    // 0x8c0626d6462be57c: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t755;
    *(uint8_t*)0x8c0626d6462be578 = t755;

    // 0x8c0626d6462be57e: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t756;
    *(uint8_t*)0x8c0626d6462be578 = t756;

    // 0x8c0626d6462be580: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t757;
    *(uint8_t*)0x8c0626d6462be578 = t757;

    // 0x8c0626d6462be582: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t758;
    *(uint8_t*)0x8c0626d6462be578 = t758;

    // 0x8c0626d6462be584: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t759;
    *(uint8_t*)0x8c0626d6462be578 = t759;

    // 0x8c0626d6462be586: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t760;
    *(uint8_t*)0x8c0626d6462be578 = t760;

    // 0x8c0626d6462be588: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t761;
    *(uint8_t*)0x8c0626d6462be578 = t761;

    // 0x8c0626d6462be58a: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t762;
    *(uint8_t*)0x8c0626d6462be578 = t762;

    // 0x8c0626d6462be58c: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t763;
    *(uint8_t*)0x8c0626d6462be578 = t763;

    // 0x8c0626d6462be58e: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t764;
    *(uint8_t*)0x8c0626d6462be578 = t764;

    // 0x8c0626d6462be590: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t765;
    *(uint8_t*)0x8c0626d6462be578 = t765;

    // 0x8c0626d6462be592: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t766;
    *(uint8_t*)0x8c0626d6462be578 = t766;

    // 0x8c0626d6462be594: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t767;
    *(uint8_t*)0x8c0626d6462be578 = t767;

    // 0x8c0626d6462be596: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t768;
    *(uint8_t*)0x8c0626d6462be578 = t768;

    // 0x8c0626d6462be598: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t769;
    *(uint8_t*)0x8c0626d6462be578 = t769;

    // 0x8c0626d6462be59a: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t770;
    *(uint8_t*)0x8c0626d6462be578 = t770;

    // 0x8c0626d6462be59c: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t771;
    *(uint8_t*)0x8c0626d6462be578 = t771;

    // 0x8c0626d6462be59e: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t772;
    *(uint8_t*)0x8c0626d6462be578 = t772;

    // 0x8c0626d6462be5a0: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t773;
    *(uint8_t*)0x8c0626d6462be578 = t773;

    // 0x8c0626d6462be5a2: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t774;
    *(uint8_t*)0x8c0626d6462be578 = t774;

    // 0x8c0626d6462be5a4: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t775;
    *(uint8_t*)0x8c0626d6462be578 = t775;

    // 0x8c0626d6462be5a6: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t776;
    *(uint8_t*)0x8c0626d6462be578 = t776;

    // 0x8c0626d6462be5a8: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t777;
    *(uint8_t*)0x8c0626d6462be578 = t777;

    // 0x8c0626d6462be5aa: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t778;
    *(uint8_t*)0x8c0626d6462be578 = t778;

    // 0x8c0626d6462be5ac: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t779;
    *(uint8_t*)0x8c0626d6462be578 = t779;

    // 0x8c0626d6462be5ae: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t780;
    *(uint8_t*)0x8c0626d6462be578 = t780;

    // 0x8c0626d6462be5b0: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t781;
    *(uint8_t*)0x8c0626d6462be578 = t781;

    // 0x8c0626d6462be5b2: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t782;
    *(uint8_t*)0x8c0626d6462be578 = t782;

    // 0x8c0626d6462be5b4: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t783;
    *(uint8_t*)0x8c0626d6462be578 = t783;

    // 0x8c0626d6462be5b6: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t784;
    *(uint8_t*)0x8c0626d6462be578 = t784;

    // 0x8c0626d6462be5b8: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t785;
    *(uint8_t*)0x8c0626d6462be578 = t785;

    // 0x8c0626d6462be5ba: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t786;
    *(uint8_t*)0x8c0626d6462be578 = t786;

    // 0x8c0626d6462be5bc: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t787;
    *(uint8_t*)0x8c0626d6462be578 = t787;

    // 0x8c0626d6462be5be: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t788;
    *(uint8_t*)0x8c0626d6462be578 = t788;

    // 0x8c0626d6462be5c0: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t789;
    *(uint8_t*)0x8c0626d6462be578 = t789;

    // 0x8c0626d6462be5c2: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t790;
    *(uint8_t*)0x8c0626d6462be578 = t790;

    // 0x8c0626d6462be5c4: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t791;
    *(uint8_t*)0x8c0626d6462be578 = t791;

    // 0x8c0626d6462be5c6: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t792;
    *(uint8_t*)0x8c0626d6462be578 = t792;

    // 0x8c0626d6462be5c8: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t793;
    *(uint8_t*)0x8c0626d6462be578 = t793;
```
