# Devirtualized pseudocode — chain bdll_1803feb49

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803feb49` |
| seed | `0x34534174ce0cf360` |
| insns_emulated | `3921` |
| expected_insns | `1248` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x48195b5fc8561cdb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1175 |
| raw mem_writes | 6331 |
| stmts after lifting | 2368 |
| constant-only writes before fold | 1391 |
| constant-only writes after fold  | 1391 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 771 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x48195b5fc8560875
   rcx = 0xc
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x48195b5fc8561cdd
```

## CSE common sub-expressions

```
    t1 = (v2835 ^ v2833)
    t2 = (v2837 * v2833)
    t3 = (v2848 >> 0x3c)
    t4 = (v2857 >> 0x20)
    t5 = (v2859 >> (zext<64>(extract<7:0>(v2850)) & 0x3f))
    t6 = (v2875 ^ v2873)
    t7 = (v2877 * v2873)
    t8 = (v2888 >> 0x3c)
    t9 = (v2897 >> 0x20)
   t10 = (v2899 >> (zext<64>(extract<7:0>(v2890)) & 0x3f))
   t11 = (v2866 ^ v2844)
   t12 = (v2913 * v2833)
   t13 = (v2906 ^ v2884)
   t14 = (v2924 * v2873)
   t15 = (v2920 ^ v2931)
   t16 = (v2942 + v2935)
   t17 = (v2954 ^ v2952)
   t18 = (v2956 * v2952)
   t19 = (v2967 >> 0x3c)
   t20 = (v2976 >> 0x20)
   t21 = (v2978 >> (zext<64>(extract<7:0>(v2969)) & 0x3f))
   t22 = (v2985 ^ v2963)
   t23 = (v2992 * v2952)
   t24 = (v2999 ^ v2931)
   t25 = (v3010 ^ v3003)
   t26 = (v3021 ^ v3019)
   t27 = (v3034 * v3019)
   t28 = (v3045 >> 0x3c)
   t29 = (v3054 >> 0x20)
   t30 = (v3056 >> (zext<64>(extract<7:0>(v3047)) & 0x3f))
   t31 = (v3063 ^ v3041)
   t32 = (v3070 * v3019)
   t33 = (v3077 ^ v2931)
   t34 = (v3088 ^ v3081)
   t35 = (v3090 | v3012)
   t36 = concat(0x0, ((v3109 == 1) ? 0x1 : 0x0))
   t37 = (v3115 ^ v3113)
   t38 = (v3117 * v3113)
   t39 = (v3128 >> 0x3c)
   t40 = (v3137 >> 0x20)
   t41 = (v3139 >> (zext<64>(extract<7:0>(v3130)) & 0x3f))
   t42 = (v3146 ^ v3124)
   t43 = (v3155 * v3113)
   t44 = (v3162 ^ v2931)
   t45 = concat(0x0, ((v3181 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3187)
   t47 = (v2944 * v3188)
   t48 = (v3263 ^ v3261)
   t49 = (v3265 * v3261)
   t50 = (v3276 >> 0x3c)
   t51 = (v3285 >> 0x20)
   t52 = (v3287 >> (zext<64>(extract<7:0>(v3278)) & 0x3f))
   t53 = (v3294 ^ v3272)
   t54 = (v3310 ^ v3308)
   t55 = (v3312 * v3308)
   t56 = (v3323 >> 0x3c)
   t57 = (v3332 >> 0x20)
   t58 = (v3334 >> (zext<64>(extract<7:0>(v3325)) & 0x3f))
   t59 = (v3301 * v3261)
   t60 = (v3341 ^ v3319)
   t61 = (v3352 * v3308)
   t62 = (v3359 ^ v3348)
   t63 = (v3370 ^ v3363)
   t64 = concat(0x0, ((v3384 == 1) ? 0x1 : 0x0))
   t65 = (v3401 ^ v3399)
   t66 = (v3403 * v3399)
   t67 = (v3414 >> 0x3c)
   t68 = (v3423 >> 0x20)
   t69 = (v3425 >> (zext<64>(extract<7:0>(v3416)) & 0x3f))
   t70 = (v3432 ^ v3410)
   t71 = (v3439 * v3399)
   t72 = (v3446 ^ v3348)
   t73 = (v3457 ^ v3450)
   t74 = (v2831 ^ v3466)
   t75 = (v3468 * v3466)
   t76 = (v3479 >> 0x3c)
   t77 = (v3488 >> 0x20)
   t78 = (v3490 >> (zext<64>(extract<7:0>(v3481)) & 0x3f))
   t79 = (v3499 ^ v3475)
   t80 = (v3506 * v3466)
   t81 = (v3513 ^ v3348)
   t82 = (v3524 ^ v3517)
   t83 = (v3526 | v3459)
   t84 = (v3379 | v3533)
   t85 = concat(0x0, ((v3563 == 0) ? 0x1 : 0x0))
   t86 = (v3690 - v3206)
   t87 = (v4015 - v4007)
   t88 = (v4025 + v4017)
   t89 = (v4686 - v4426)
   t90 = (v4881 - v4426)
   t91 = (v4899 + v4891)
   t92 = (v4986 ^ v4984)
   t93 = (v4988 * v4984)
   t94 = (v4999 >> 0x3c)
   t95 = (v5008 >> 0x20)
   t96 = (v5010 >> (zext<64>(extract<7:0>(v5001)) & 0x3f))
   t97 = (v5017 ^ v4995)
   t98 = (v5044 ^ v5031)
   t99 = (v5046 * v5031)
  t100 = (v5057 >> 0x3c)
  t101 = (v5066 >> 0x20)
  t102 = (v5068 >> (zext<64>(extract<7:0>(v5059)) & 0x3f))
  t103 = (v5024 * v4984)
  t104 = (v5075 ^ v5053)
  t105 = (v5086 * v5031)
  t106 = (v5131 - v5123)
  t107 = (v5082 ^ v5093)
  t108 = concat(0x5bf47fc8f99857, ((v5178 == 1) ? 0x1 : 0x0))
  t109 = (v5188 ^ v5186)
  t110 = (v5190 * v5186)
  t111 = (v5201 >> 0x3c)
  t112 = (v5210 >> 0x20)
  t113 = (v5212 >> (zext<64>(extract<7:0>(v5203)) & 0x3f))
  t114 = (v5219 ^ v5197)
  t115 = (v5226 * v5186)
  t116 = (v5233 ^ v5093)
  t117 = concat(0x0, ((v5252 == 1) ? 0x1 : 0x0))
  t118 = (v5262 ^ v5260)
  t119 = (v5264 * v5260)
  t120 = (v5275 >> 0x3c)
  t121 = (v5284 >> 0x20)
  t122 = (v5286 >> (zext<64>(extract<7:0>(v5277)) & 0x3f))
  t123 = (v5293 ^ v5271)
  t124 = (v5300 * v5260)
  t125 = (v5307 ^ v5093)
  t126 = zext<?>(v5318)
  t127 = concat(extract<63:8>(v5319), (((v5252 == 1) ? 0x1 : 0x0) & ((v5178 == 1) ? 0x1 : 0x0)))
  t128 = concat(0x8e4c0793e702c3, ((v5336 == 1) ? 0x1 : 0x0))
  t129 = concat(extract<63:8>(v5319), ((((v5252 == 1) ? 0x1 : 0x0) & ((v5178 == 1) ? 0x1 : 0x0)) & ((v5336 == 1) ? 0x1 : 0x0)))
  t130 = (v5690 - v4426)
  t131 = (v5724 + v5716)
  t132 = (v5123 + v5736)
  t133 = (v5765 + v5757)
  t134 = zext<?>(v5783)
  t135 = concat(extract<63:8>(v5799), 0x1)
  t136 = concat(extract<63:8>(v5799), 0x3)
  t137 = concat(extract<63:8>(v5757), 0x1)
  t138 = (v5931 * v5933)
  t139 = concat(0x0, ((v6018 == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v6024)
  t141 = (v6025 | v3227)
  t142 = (v6082 * v6075)
  t143 = (v6088 + v6084)
  t144 = (v6090 * v2109)
  t145 = (v5956 - v6115)
  t146 = (v6130 + v6122)
  t147 = (v6183 * v6132)
  t148 = (v6196 + v6190)
  t149 = (v5958 - v6223)
  t150 = (v6251 + v6223)
  t151 = (v6274 * v6075)
  t152 = (v6280 + v6276)
  t153 = (v6292 * v4982)
  t154 = (v6050 * v4982)
  t155 = (v6304 * v6302)
  t156 = (v6306 + v6294)
  t157 = (v6318 * v4982)
  t158 = (v6324 + v6320)
  t159 = (v6298 * v6290)
  t160 = (v4982 * v6302)
  t161 = (v6326 + v6334)
  t162 = (v6338 + v6334)
  t163 = (v6282 * 0x600000000400)
  t164 = (v6513 >> 0x19)
  t165 = zext<?>(v6565)
  t166 = (v6577 << 0x19)
  t167 = zext<?>(v6594)
  t168 = zext<?>(v6597)
  t169 = (v6598 | v6587)
  t170 = zext<?>(v6621)
  t171 = zext<?>(v6629)
  t172 = (v5933 >> 0x32)
  t173 = concat(0x0, (extract<15:0>(v6637) + zext<?>(v6678)))
  t174 = zext<?>(v6692)
  t175 = (v6693 << 0x32)
  t176 = (v6605 & v6708)
  t177 = (v6710 | v6701)
  t178 = (v6724 & v6717)
  t179 = (v6717 >> 0x25)
  t180 = (v6742 * v6740)
  t181 = extract<127:64>((zext<?>(v6742) * 0x7c7374e000000000))
  t182 = (v6733 * 0xa1)
  t183 = (v6751 + v6745)
  t184 = (v6763 << 0xa)
  t185 = (v6765 - v6726)
  t186 = (v6782 * v6780)
  t187 = extract<127:64>((zext<?>(v6782) * 0xd9b434850be39ba7))
  t188 = (v6791 + v6772)
  t189 = (v6789 + v6749)
  t190 = ((v6793 + v6755) + zext<?>(v6803))
  t191 = zext<?>(v6819)
  t192 = zext<?>(v6822)
  t193 = zext<?>(v6839)
  t194 = zext<?>(v6842)
  t195 = zext<?>(v6845)
  t196 = zext<?>(v6853)
  t197 = zext<?>(v6862)
  t198 = zext<?>(v6871)
  t199 = zext<?>(v6880)
  t200 = (v6888 >> 0x19)
  t201 = (v6897 >> 0x18)
  t202 = zext<?>(v6906)
  t203 = concat(0x0, ((v6923 == 1) ? 0x1 : 0x0))
  t204 = concat(0x0, (((~(v6940) & ~(v6944)) == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v6948)
  t206 = zext<?>(v6959)
  t207 = zext<?>(v6964)
  t208 = zext<?>(v6972)
  t209 = zext<?>(v6981)
  t210 = zext<?>(v6990)
  t211 = (v6982 << 0x19)
  t212 = (v6881 | v6998)
  t213 = zext<?>(v7012)
  t214 = (v7020 >> 0x32)
  t215 = zext<?>(v7029)
  t216 = (v6801 >> 0x31)
  t217 = zext<?>(v7044)
  t218 = concat(0x0, ((v7064 == 1) ? 0x1 : 0x0))
  t219 = zext<?>(v7068)
  t220 = concat(0x0, ((v7085 == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v7093)
  t222 = concat(0x0, (((~(v7110) & ~(v7114)) == 1) ? 0x1 : 0x0))
  t223 = zext<?>(v7140)
  t224 = zext<?>(v7148)
  t225 = concat(0x0, ((v7169 == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v7173)
  t227 = zext<?>(v7181)
  t228 = zext<?>(v7189)
  t229 = zext<?>(v7197)
  t230 = zext<?>(v7206)
  t231 = (v7005 & v7215)
  t232 = zext<?>(v7224)
  t233 = (v7225 << 0x32)
  t234 = (v7217 | v7233)
  t235 = -(v7240)
  t236 = (v7269 * v3188)
  t237 = (v7240 + v7271)
  t238 = -(v7275)
  t239 = (v7261 - v7319)
  t240 = concat(extract<63:8>(v7045), 0x1)
  t241 = concat(extract<63:8>(v7045), 0x0)
  t242 = (v7491 + v7493)
  t243 = (v7495 + v7484)
  t244 = (v7527 + v7493)
  t245 = (v7529 + v7539)
  t246 = zext<?>(v7569)
  t247 = zext<?>(v7572)
  t248 = concat(extract<63:16>(v7573), 0x0)
  t249 = zext<?>(v7583)
  t250 = zext<?>(v7605)
  t251 = concat(extract<63:8>(v7606), extract<7:0>(v7605))
  t252 = zext<?>(v7638)
  t253 = concat(extract<63:16>(v7639), 0x0)
  t254 = zext<?>(v7645)
  t255 = concat(0xadaf, ((v5178 == 1) ? 0x1 : 0x0))
  t256 = concat(0xadaf, (((v5178 == 1) ? 0x1 : 0x0) & ((v5336 == 1) ? 0x1 : 0x0)))
  t257 = concat(0xadaf, ((((v5178 == 1) ? 0x1 : 0x0) & ((v5336 == 1) ? 0x1 : 0x0)) & ((v5252 == 1) ? 0x1 : 0x0)))
  t258 = zext<?>(v7671)
  t259 = concat(extract<63:8>(v7672), 0x0)
  t260 = (v7503 >> 0x8)
  t261 = (v7774 + v7789)
  t262 = (v7546 >> 0x8)
  t263 = (v7805 + v7789)
  t264 = zext<?>(v7821)
  t265 = zext<?>(v8027)
  t266 = concat(extract<63:16>(v8028), 0x0)
  t267 = zext<?>(v8034)
  t268 = (v8864 * v8866)
  t269 = (v8872 * v8866)
  t270 = (v8878 + v8874)
  t271 = (v8892 + v8900)
  t272 = (v8916 + v8908)
  t273 = (v8938 + v8930)
  t274 = (v8960 + v8952)
  t275 = (v8974 + v8900)
  t276 = (v8868 + v5943)
  t277 = (v9050 + v9042)
  t278 = (v9052 + v5799)
  t279 = extract<63:56>(v2059)
  t280 = extract<55:48>(v2059)
  t281 = extract<47:40>(v2059)
  t282 = extract<39:32>(v2059)
  t283 = extract<31:24>(v2059)
  t284 = extract<23:16>(v2059)
  t285 = extract<15:8>(v2059)
  t286 = extract<63:56>(v2050)
  t287 = extract<55:48>(v2050)
  t288 = extract<47:40>(v2050)
  t289 = extract<39:32>(v2050)
  t290 = extract<31:24>(v2050)
  t291 = extract<23:16>(v2050)
  t292 = extract<15:8>(v2050)
  t293 = extract<63:56>(v2056)
  t294 = extract<55:48>(v2056)
  t295 = extract<47:40>(v2056)
  t296 = extract<39:32>(v2056)
  t297 = extract<31:24>(v2056)
  t298 = extract<23:16>(v2056)
  t299 = extract<15:8>(v2056)
  t300 = extract<63:56>(v2048)
  t301 = extract<55:48>(v2048)
  t302 = extract<47:40>(v2048)
  t303 = extract<39:32>(v2048)
  t304 = extract<31:24>(v2048)
  t305 = extract<23:16>(v2048)
  t306 = extract<15:8>(v2048)
  t307 = extract<63:56>(v2049)
  t308 = extract<55:48>(v2049)
  t309 = extract<47:40>(v2049)
  t310 = extract<39:32>(v2049)
  t311 = extract<31:24>(v2049)
  t312 = extract<23:16>(v2049)
  t313 = extract<15:8>(v2049)
  t314 = extract<63:56>(v2055)
  t315 = extract<55:48>(v2055)
  t316 = extract<47:40>(v2055)
  t317 = extract<39:32>(v2055)
  t318 = extract<31:24>(v2055)
  t319 = extract<23:16>(v2055)
  t320 = extract<15:8>(v2055)
  t321 = extract<63:56>(v2054)
  t322 = extract<55:48>(v2054)
  t323 = extract<47:40>(v2054)
  t324 = extract<39:32>(v2054)
  t325 = extract<31:24>(v2054)
  t326 = extract<23:16>(v2054)
  t327 = extract<15:8>(v2054)
  t328 = extract<63:56>(v2051)
  t329 = extract<55:48>(v2051)
  t330 = extract<47:40>(v2051)
  t331 = extract<39:32>(v2051)
  t332 = extract<31:24>(v2051)
  t333 = extract<23:16>(v2051)
  t334 = extract<15:8>(v2051)
  t335 = extract<63:56>(v2247)
  t336 = extract<55:48>(v2247)
  t337 = extract<47:40>(v2247)
  t338 = extract<39:32>(v2247)
  t339 = extract<31:24>(v2247)
  t340 = extract<23:16>(v2247)
  t341 = extract<15:8>(v2247)
  t342 = extract<63:56>(v2058)
  t343 = extract<55:48>(v2058)
  t344 = extract<47:40>(v2058)
  t345 = extract<39:32>(v2058)
  t346 = extract<31:24>(v2058)
  t347 = extract<23:16>(v2058)
  t348 = extract<15:8>(v2058)
  t349 = extract<63:56>(v2053)
  t350 = extract<55:48>(v2053)
  t351 = extract<47:40>(v2053)
  t352 = extract<39:32>(v2053)
  t353 = extract<31:24>(v2053)
  t354 = extract<23:16>(v2053)
  t355 = extract<15:8>(v2053)
  t356 = extract<63:56>(v2057)
  t357 = extract<55:48>(v2057)
  t358 = extract<47:40>(v2057)
  t359 = extract<39:32>(v2057)
  t360 = extract<31:24>(v2057)
  t361 = extract<23:16>(v2057)
  t362 = extract<15:8>(v2057)
  t363 = extract<63:56>(v2829)
  t364 = extract<55:48>(v2829)
  t365 = extract<47:40>(v2829)
  t366 = extract<39:32>(v2829)
  t367 = extract<31:24>(v2829)
  t368 = extract<23:16>(v2829)
  t369 = extract<15:8>(v2829)
  t370 = (v3166 - v3173)
  t371 = (extract<31:0>(v3185) & extract<31:0>(v3111))
  t372 = extract<63:56>(v3188)
  t373 = extract<55:48>(v3188)
  t374 = extract<47:40>(v3188)
  t375 = extract<39:32>(v3188)
  t376 = extract<31:24>(v3187)
  t377 = extract<23:16>(v3187)
  t378 = extract<15:8>(v3187)
  t379 = extract<63:56>(v3533)
  t380 = extract<55:48>(v3533)
  t381 = extract<47:40>(v3533)
  t382 = extract<39:32>(v3533)
  t383 = extract<31:24>(v3533)
  t384 = extract<23:16>(v3533)
  t385 = extract<15:8>(v3533)
  t386 = (v5163 - v5170)
  t387 = ((v5178 == 1) ? 0x1 : 0x0)
  t388 = (v5237 - v5244)
  t389 = ((v5252 == 1) ? 0x1 : 0x0)
  t390 = extract<31:0>(v5254)
  t391 = (v5311 - v5328)
  t392 = ((v5336 == 1) ? 0x1 : 0x0)
  t393 = ((((v5252 == 1) ? 0x1 : 0x0) & ((v5178 == 1) ? 0x1 : 0x0)) & ((v5336 == 1) ? 0x1 : 0x0))
  t394 = zext<?>(v5782)
  t395 = extract<63:56>(v5799)
  t396 = extract<55:48>(v5799)
  t397 = extract<47:40>(v5799)
  t398 = extract<39:32>(v5799)
  t399 = extract<31:24>(v5799)
  t400 = extract<23:16>(v5799)
  t401 = extract<15:8>(v5799)
  t402 = extract<63:56>(v5962)
  t403 = extract<55:48>(v5962)
  t404 = extract<47:40>(v5962)
  t405 = extract<39:32>(v5962)
  t406 = extract<31:24>(v5962)
  t407 = extract<23:16>(v5962)
  t408 = extract<15:8>(v5962)
  t409 = extract<63:56>(v5807)
  t410 = extract<55:48>(v5807)
  t411 = extract<47:40>(v5807)
  t412 = extract<39:32>(v5807)
  t413 = extract<31:24>(v5807)
  t414 = extract<23:16>(v5807)
  t415 = extract<15:8>(v5807)
  t416 = extract<63:56>(v5986)
  t417 = extract<55:48>(v5986)
  t418 = extract<47:40>(v5986)
  t419 = extract<39:32>(v5986)
  t420 = extract<31:24>(v5986)
  t421 = extract<23:16>(v5986)
  t422 = extract<15:8>(v5986)
  t423 = (extract<31:0>(v6022) & extract<31:0>(v6020))
  t424 = extract<63:56>(v6098)
  t425 = extract<55:48>(v6098)
  t426 = extract<47:40>(v6098)
  t427 = extract<39:32>(v6098)
  t428 = extract<31:24>(v6098)
  t429 = extract<23:16>(v6098)
  t430 = extract<15:8>(v6098)
  t431 = extract<63:56>(v6204)
  t432 = extract<55:48>(v6204)
  t433 = extract<47:40>(v6204)
  t434 = extract<39:32>(v6204)
  t435 = extract<31:24>(v6204)
  t436 = extract<23:16>(v6204)
  t437 = extract<15:8>(v6204)
  t438 = extract<63:56>(v6255)
  t439 = extract<55:48>(v6255)
  t440 = extract<47:40>(v6255)
  t441 = extract<39:32>(v6255)
  t442 = extract<31:24>(v6255)
  t443 = extract<23:16>(v6255)
  t444 = extract<15:8>(v6255)
  t445 = extract<31:0>(v6515)
  t446 = extract<31:0>(v5933)
  t447 = (v6594 & 0x1ffffff)
  t448 = (v6565 & 0x1ffffff)
  t449 = extract<31:0>(v6684)
  t450 = extract<31:0>(v6801)
  t451 = (v6819 & 0x560875)
  t452 = extract<31:0>((v6823 * 0x2))
  t453 = extract<31:0>((v6817 + v6801))
  t454 = (v6842 & 0x1ffffff)
  t455 = -(v6839)
  t456 = (v6853 + extract<31:0>(v6801))
  t457 = (v6862 + 0x560875)
  t458 = (v6871 & 0x1ffffff)
  t459 = (extract<31:0>(v6899) & 0x15b5fc8)
  t460 = (v6845 - 0x560875)
  t461 = (v6880 - v6845)
  t462 = (extract<31:0>(v6890) + extract<31:0>(v6929))
  t463 = extract<31:0>((v6949 + v6957))
  t464 = (v6959 & 0x1ffffff)
  t465 = (v6959 - v6906)
  t466 = (v6972 - extract<31:0>(v6946))
  t467 = (0x1ffffff & v6981)
  t468 = (extract<31:0>(v6809) << 0xe)
  t469 = (extract<31:0>(v7022) | v7012)
  t470 = (extract<31:0>(v7037) & 0x240c)
  t471 = (v6948 & 0x1ffffff)
  t472 = (extract<31:0>(v7066) & extract<31:0>(v6929))
  t473 = (v6964 - 0xadafe4)
  t474 = (extract<31:0>(v7091) | v7068)
  t475 = (v6990 - v6964)
  t476 = extract<63:56>(v6479)
  t477 = extract<55:48>(v6479)
  t478 = extract<47:40>(v6479)
  t479 = extract<39:32>(v6479)
  t480 = extract<31:24>(v6479)
  t481 = extract<23:16>(v6479)
  t482 = extract<15:8>(v6479)
  t483 = extract<63:56>(v6391)
  t484 = extract<55:48>(v6391)
  t485 = extract<47:40>(v6391)
  t486 = extract<39:32>(v6391)
  t487 = extract<31:24>(v6391)
  t488 = extract<23:16>(v6391)
  t489 = extract<15:8>(v6391)
  t490 = (v6906 | extract<31:0>(v6946))
  t491 = -(v7140)
  t492 = (v7148 & 0x1ffffff)
  t493 = (extract<31:0>(v7171) & extract<31:0>(v6946))
  t494 = (v7173 | extract<31:0>(v7127))
  t495 = (v7181 | v7044)
  t496 = (v7093 + v7029)
  t497 = (v7197 - v7189)
  t498 = (v7206 + 0x1206)
  t499 = extract<63:56>(v7398)
  t500 = extract<55:48>(v7398)
  t501 = extract<47:40>(v7398)
  t502 = extract<39:32>(v7398)
  t503 = extract<31:24>(v7398)
  t504 = extract<23:16>(v7398)
  t505 = extract<15:8>(v7398)
  t506 = extract<31:0>((v7567 + v7503))
  t507 = extract<31:0>(v7473)
  t508 = extract<31:0>(v7579)
  t509 = (0x1e + extract<31:0>(v7546))
  t510 = extract<31:0>(v7630)
  t511 = extract<31:0>(v7641)
  t512 = extract<31:0>(v7664)
  t513 = ((((v5178 == 1) ? 0x1 : 0x0) & ((v5336 == 1) ? 0x1 : 0x0)) & ((v5252 == 1) ? 0x1 : 0x0))
  t514 = zext<?>(v7820)
  t515 = extract<31:0>(v8030)
  t516 = extract<7:0>(v9148)
  t517 = (0x2 * extract<7:0>(v9148))
  t518 = (0x3 * extract<7:0>(v9148))
  t519 = (0x4 * extract<7:0>(v9148))
  t520 = (0x5 * extract<7:0>(v9148))
  t521 = (0x6 * extract<7:0>(v9148))
  t522 = (0x7 * extract<7:0>(v9148))
  t523 = (0x8 * extract<7:0>(v9148))
  t524 = (0x9 * extract<7:0>(v9148))
  t525 = (0xa * extract<7:0>(v9148))
  t526 = (0xb * extract<7:0>(v9148))
  t527 = (0xc * extract<7:0>(v9148))
  t528 = (0xd * extract<7:0>(v9148))
  t529 = (0xe * extract<7:0>(v9148))
  t530 = (0xf * extract<7:0>(v9148))
  t531 = (0x10 * extract<7:0>(v9148))
  t532 = (0x11 * extract<7:0>(v9148))
  t533 = (0x12 * extract<7:0>(v9148))
  t534 = (0x13 * extract<7:0>(v9148))
  t535 = (0x14 * extract<7:0>(v9148))
  t536 = (0x15 * extract<7:0>(v9148))
  t537 = (0x16 * extract<7:0>(v9148))
  t538 = (0x17 * extract<7:0>(v9148))
  t539 = (0x18 * extract<7:0>(v9148))
  t540 = (0x19 * extract<7:0>(v9148))
  t541 = (0x1a * extract<7:0>(v9148))
  t542 = (0x1b * extract<7:0>(v9148))
  t543 = (0x1c * extract<7:0>(v9148))
  t544 = (0x1d * extract<7:0>(v9148))
  t545 = (0x1e * extract<7:0>(v9148))
  t546 = (0x1f * extract<7:0>(v9148))
  t547 = (0x20 * extract<7:0>(v9148))
  t548 = (0x21 * extract<7:0>(v9148))
  t549 = (0x22 * extract<7:0>(v9148))
  t550 = (0x23 * extract<7:0>(v9148))
  t551 = (0x24 * extract<7:0>(v9148))
  t552 = (0x25 * extract<7:0>(v9148))
  t553 = (0x26 * extract<7:0>(v9148))
  t554 = (0x27 * extract<7:0>(v9148))
  t555 = (0x28 * extract<7:0>(v9148))
  t556 = (0x29 * extract<7:0>(v9148))
  t557 = (0x2a * extract<7:0>(v9148))
  t558 = (0x2b * extract<7:0>(v9148))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180097495: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805f2d3d: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x1805f2d42: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x1805f2d54: mov r8, r11
    r8 = v2829;

    // 0x1805f2d57: xor r8, rax
    r8 = t1;

    // 0x1805f2d5a: imul r8, rax
    r8 = t2;

    // 0x1805f2d5e: mov rcx, r8
    rcx = v2844;

    // 0x1805f2d61: shr rcx, 0x3c
    rcx = t3;

    // 0x1805f2d65: mov rdi, r8
    rdi = v2844;

    // 0x1805f2d68: shr rdi, 0x20
    rdi = t4;

    // 0x1805f2d6c: shr rdi, cl
    rdi = t5;

    // 0x1805f2d79: mov r10, r11
    r10 = v2829;

    // 0x1805f2d7c: xor r10, r9
    r10 = t6;

    // 0x1805f2d7f: imul r10, r9
    r10 = t7;

    // 0x1805f2d83: mov rcx, r10
    rcx = v2884;

    // 0x1805f2d86: shr rcx, 0x3c
    rcx = t8;

    // 0x1805f2d8a: mov rsi, r10
    rsi = v2884;

    // 0x1805f2d8d: shr rsi, 0x20
    rsi = t9;

    // 0x1805f2d91: shr rsi, cl
    rsi = t10;

    // 0x1805f2d94: xor rdi, r8
    rdi = t11;

    // 0x1805f2d97: imul rdi, rax
    rdi = t12;

    // 0x1805f2d9b: xor rsi, r10
    rsi = t13;

    // 0x1805f2d9e: imul rsi, r9
    rsi = t14;

    // 0x1805f2da2: xor rdi, rsi
    rdi = t15;

    // 0x1805f2daf: add rax, rdi
    rax = t16;

    // 0x1805f2dbc: mov r8, r11
    r8 = v2829;

    // 0x1805f2dbf: xor r8, rdi
    r8 = t17;

    // 0x1805f2dc2: imul r8, rdi
    r8 = t18;

    // 0x1805f2dc6: mov rcx, r8
    rcx = v2963;

    // 0x1805f2dc9: shr rcx, 0x3c
    rcx = t19;

    // 0x1805f2dcd: mov r9, r8
    r9 = v2963;

    // 0x1805f2dd0: shr r9, 0x20
    r9 = t20;

    // 0x1805f2dd4: shr r9, cl
    r9 = t21;

    // 0x1805f2dd7: xor r9, r8
    r9 = t22;

    // 0x1805f2dda: imul r9, rdi
    r9 = t23;

    // 0x1805f2dde: xor r9, rsi
    r9 = t24;

    // 0x1805f2deb: xor r8, r9
    r8 = t25;

    // 0x1805f2df8: mov r9, r11
    r9 = v2829;

    // 0x1805f2e03: xor r9, rdi
    r9 = t26;

    // 0x1805f2e06: imul r9, rdi
    r9 = t27;

    // 0x1805f2e0a: mov rcx, r9
    rcx = v3041;

    // 0x1805f2e0d: shr rcx, 0x3c
    rcx = t28;

    // 0x1805f2e11: mov r10, r9
    r10 = v3041;

    // 0x1805f2e14: shr r10, 0x20
    r10 = t29;

    // 0x1805f2e18: shr r10, cl
    r10 = t30;

    // 0x1805f2e1b: xor r10, r9
    r10 = t31;

    // 0x1805f2e1e: imul r10, rdi
    r10 = t32;

    // 0x1805f2e22: xor r10, rsi
    r10 = t33;

    // 0x1805f2e2f: xor rcx, r10
    rcx = t34;

    // 0x1805f2e34: or rcx, r8
    rcx = t35;

    // 0x1805f2e37: sete dil
    rdi = t36;

    // 0x1805f2e45: mov r9, r11
    r9 = v2829;

    // 0x1805f2e48: xor r9, r8
    r9 = t37;

    // 0x1805f2e4b: imul r9, r8
    r9 = t38;

    // 0x1805f2e4f: mov rcx, r9
    rcx = v3124;

    // 0x1805f2e52: shr rcx, 0x3c
    rcx = t39;

    // 0x1805f2e56: mov r10, r9
    r10 = v3124;

    // 0x1805f2e59: shr r10, 0x20
    r10 = t40;

    // 0x1805f2e5d: shr r10, cl
    r10 = t41;

    // 0x1805f2e60: mov rbx, qword ptr [r12 + 0x1b0]
    rbx = v2770;

    // 0x1805f2e68: xor r10, r9
    r10 = t42;

    // 0x1805f2e6b: imul r10, r8
    r10 = t43;

    // 0x1805f2e6f: xor r10, rsi
    r10 = t44;

    // 0x1805f2e84: sete cl
    rcx = t45;

    // 0x1805f2e87: and ecx, edi
    rcx = t46;

    // 0x1805f2e8e: imul rax, rcx
    rax = t47;

    // 0x1805f2eca: mov r8, rdx
    r8 = v2831;

    // 0x1805f2ecd: xor r8, rdi
    r8 = t48;

    // 0x1805f2ed0: imul r8, rdi
    r8 = t49;

    // 0x1805f2ed4: mov rcx, r8
    rcx = v3272;

    // 0x1805f2ed7: shr rcx, 0x3c
    rcx = t50;

    // 0x1805f2edb: mov rsi, r8
    rsi = v3272;

    // 0x1805f2ede: shr rsi, 0x20
    rsi = t51;

    // 0x1805f2ee2: shr rsi, cl
    rsi = t52;

    // 0x1805f2ee5: xor rsi, r8
    rsi = t53;

    // 0x1805f2ef2: mov r9, rdx
    r9 = v2831;

    // 0x1805f2ef5: xor r9, r8
    r9 = t54;

    // 0x1805f2ef8: imul r9, r8
    r9 = t55;

    // 0x1805f2efc: mov rcx, r9
    rcx = v3319;

    // 0x1805f2eff: shr rcx, 0x3c
    rcx = t56;

    // 0x1805f2f03: mov r10, r9
    r10 = v3319;

    // 0x1805f2f06: shr r10, 0x20
    r10 = t57;

    // 0x1805f2f0a: shr r10, cl
    r10 = t58;

    // 0x1805f2f0d: imul rsi, rdi
    rsi = t59;

    // 0x1805f2f11: xor r10, r9
    r10 = t60;

    // 0x1805f2f14: imul r10, r8
    r10 = t61;

    // 0x1805f2f18: xor r10, rsi
    r10 = t62;

    // 0x1805f2f27: xor rdi, r10
    rdi = t63;

    // 0x1805f2f2a: sete cl
    rcx = t64;

    // 0x1805f2f3f: mov r9, rdx
    r9 = v2831;

    // 0x1805f2f42: xor r9, r8
    r9 = t65;

    // 0x1805f2f45: imul r9, r8
    r9 = t66;

    // 0x1805f2f49: mov rcx, r9
    rcx = v3410;

    // 0x1805f2f4c: shr rcx, 0x3c
    rcx = t67;

    // 0x1805f2f50: mov r10, r9
    r10 = v3410;

    // 0x1805f2f53: shr r10, 0x20
    r10 = t68;

    // 0x1805f2f57: shr r10, cl
    r10 = t69;

    // 0x1805f2f5a: xor r10, r9
    r10 = t70;

    // 0x1805f2f5d: imul r10, r8
    r10 = t71;

    // 0x1805f2f61: xor r10, rsi
    r10 = t72;

    // 0x1805f2f6e: xor r9, r10
    r9 = t73;

    // 0x1805f2f7b: xor rdx, r10
    rdx = t74;

    // 0x1805f2f7e: imul rdx, r10
    rdx = t75;

    // 0x1805f2f82: mov rcx, rdx
    rcx = v3475;

    // 0x1805f2f85: shr rcx, 0x3c
    rcx = t76;

    // 0x1805f2f89: mov r11, rdx
    r11 = v3475;

    // 0x1805f2f8c: shr r11, 0x20
    r11 = t77;

    // 0x1805f2f90: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v2742;

    // 0x1805f2f98: shr r11, cl
    r11 = t78;

    // 0x1805f2f9b: xor r11, rdx
    r11 = t79;

    // 0x1805f2f9e: imul r11, r10
    r11 = t80;

    // 0x1805f2fa2: xor r11, rsi
    r11 = t81;

    // 0x1805f2faf: xor rcx, r11
    rcx = t82;

    // 0x1805f2fb2: or rcx, r9
    rcx = t83;

    // 0x1805f2fc0: or rdi, rcx
    rdi = t84;

    // 0x1805f2fc3: setne r10b
    r10 = t85;

    // 0x1805f2fd1: mov rsi, r8
    rsi = v3497;

    // 0x1805f2fdb: mov rcx, rsi
    rcx = v3578;

    // 0x1805f2fe2: mov rdi, rsi
    rdi = v3578;

    // 0x1805f2ffd: mov rdx, r8
    rdx = v3497;

    // 0x1805f3007: mov rcx, rdx
    rcx = v3629;

    // 0x1805f300e: mov rsi, rdx
    rsi = v3629;

    // 0x1805f3032: sub rdx, rax
    rdx = t86;

    // 0x1805f3066: mov r9, r8
    r9 = v3497;

    // 0x1805f3070: mov rcx, r9
    rcx = v3754;

    // 0x1805f3077: mov r10, r9
    r10 = v3754;

    // 0x1805f30b5: mov r9, r8
    r9 = v3497;

    // 0x1805f30bf: mov rcx, r9
    rcx = v3849;

    // 0x1805f30c6: mov r10, r9
    r10 = v3849;

    // 0x1805f3106: mov r9, r8
    r9 = v3497;

    // 0x1805f3110: mov rcx, r9
    rcx = v3949;

    // 0x1805f3117: mov r10, r9
    r10 = v3949;

    // 0x1805f3133: add rdx, rax
    rdx = v3206;

    // 0x1805f3136: mov rax, r10
    rax = v3989;

    // 0x1805f3139: sub rax, rdx
    rax = t87;

    // 0x1805f3146: add rbp, rax
    rbp = t88;

    // 0x1805f317f: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x1805f318f: mov rax, r8
    rax = v3497;

    // 0x1805f31a1: mov r9, rax
    r9 = v4109;

    // 0x1805f31ab: mov rcx, r9
    rcx = v4127;

    // 0x1805f31b2: mov rsi, r9
    rsi = v4127;

    // 0x1805f31c6: mov r11, rax
    r11 = v4109;

    // 0x1805f31d0: mov rcx, r11
    rcx = v4167;

    // 0x1805f31d7: mov r14, r11
    r14 = v4167;

    // 0x1805f321a: mov r9, rax
    r9 = v4109;

    // 0x1805f3224: mov rcx, r9
    rcx = v4262;

    // 0x1805f322b: mov r10, r9
    r10 = v4262;

    // 0x1805f326e: mov rcx, rax
    rcx = v4344;

    // 0x1805f3275: mov r9, rax
    r9 = v4344;

    // 0x1805f32ad: add rbp, rdx
    rbp = v4007;

    // 0x1805f32b0: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v2755;

    // 0x1805f32c7: mov rdi, r8
    rdi = v4436;

    // 0x1805f32d1: mov rcx, rdi
    rcx = v4454;

    // 0x1805f32d8: mov rax, rdi
    rax = v4454;

    // 0x1805f32ef: mov r10, r8
    r10 = v4436;

    // 0x1805f32f9: mov rcx, r10
    rcx = v4501;

    // 0x1805f3300: mov r11, r10
    r11 = v4501;

    // 0x1805f3322: mov rdi, r8
    rdi = v4436;

    // 0x1805f332c: mov rcx, rdi
    rcx = v4563;

    // 0x1805f3333: mov r10, rdi
    r10 = v4563;

    // 0x1805f333a: shr r10, cl
    r10 = v4578;

    // 0x1805f334a: mov r11, rcx
    r11 = v4594;

    // 0x1805f3392: sub r13, rbp
    r13 = t89;

    // 0x1805f3399: mov rcx, r11
    rcx = v4601;

    // 0x1805f33ac: mov rdi, r8
    rdi = v4436;

    // 0x1805f33b6: mov rcx, rdi
    rcx = v4722;

    // 0x1805f33bd: mov r10, rdi
    r10 = v4722;

    // 0x1805f3406: mov rcx, r8
    rcx = v4823;

    // 0x1805f340d: mov rdi, r8
    rdi = v4823;

    // 0x1805f3429: mov rax, rdi
    rax = v4863;

    // 0x1805f342c: sub rax, rbp
    rax = t90;

    // 0x1805f342f: sub rax, r13
    rax = v4883;

    // 0x1805f343c: add r15, rax
    r15 = t91;

    // 0x1805f347d: mov r11, qword ptr [r12 + 0x120]
    r11 = v2058;

    // 0x1805f348f: mov rax, r11
    rax = v4982;

    // 0x1805f3492: xor rax, rsi
    rax = t92;

    // 0x1805f3495: imul rax, rsi
    rax = t93;

    // 0x1805f3499: mov rcx, rax
    rcx = v4995;

    // 0x1805f349c: shr rcx, 0x3c
    rcx = t94;

    // 0x1805f34a0: mov rdx, rax
    rdx = v4995;

    // 0x1805f34a3: shr rdx, 0x20
    rdx = t95;

    // 0x1805f34a7: shr rdx, cl
    rdx = t96;

    // 0x1805f34aa: xor rdx, rax
    rdx = t97;

    // 0x1805f34bf: mov r12, r11
    r12 = v4982;

    // 0x1805f34c2: xor r12, rdi
    r12 = t98;

    // 0x1805f34c5: imul r12, rdi
    r12 = t99;

    // 0x1805f34c9: mov rcx, r12
    rcx = v5053;

    // 0x1805f34cc: shr rcx, 0x3c
    rcx = t100;

    // 0x1805f34d0: mov rax, r12
    rax = v5053;

    // 0x1805f34d3: shr rax, 0x20
    rax = t101;

    // 0x1805f34d7: shr rax, cl
    rax = t102;

    // 0x1805f34da: imul rdx, rsi
    rdx = t103;

    // 0x1805f34de: xor rax, r12
    rax = t104;

    // 0x1805f34e1: imul rax, rdi
    rax = t105;

    // 0x1805f34e5: mov rcx, rbx
    rcx = v3153;

    // 0x1805f34fb: add rsi, rbp
    rsi = v4426;

    // 0x1805f3508: sub rdi, rsi
    rdi = t106;

    // 0x1805f3517: xor rdx, rax
    rdx = t107;

    // 0x1805f3527: sete bl
    rbx = t108;

    // 0x1805f3538: mov r8, r11
    r8 = v4982;

    // 0x1805f353b: xor r8, rdx
    r8 = t109;

    // 0x1805f353e: imul r8, rdx
    r8 = t110;

    // 0x1805f3542: mov rcx, r8
    rcx = v5197;

    // 0x1805f3545: shr rcx, 0x3c
    rcx = t111;

    // 0x1805f3549: mov r12, r8
    r12 = v5197;

    // 0x1805f354c: shr r12, 0x20
    r12 = t112;

    // 0x1805f3550: shr r12, cl
    r12 = t113;

    // 0x1805f3553: xor r12, r8
    r12 = t114;

    // 0x1805f3556: imul r12, rdx
    r12 = t115;

    // 0x1805f355a: xor r12, rax
    r12 = t116;

    // 0x1805f356a: sete r9b
    r9 = t117;

    // 0x1805f357d: mov r8, r11
    r8 = v4982;

    // 0x1805f3580: xor r8, rdx
    r8 = t118;

    // 0x1805f3583: imul r8, rdx
    r8 = t119;

    // 0x1805f3587: mov rcx, r8
    rcx = v5271;

    // 0x1805f358a: shr rcx, 0x3c
    rcx = t120;

    // 0x1805f358e: mov r12, r8
    r12 = v5271;

    // 0x1805f3591: shr r12, 0x20
    r12 = t121;

    // 0x1805f3595: shr r12, cl
    r12 = t122;

    // 0x1805f3598: xor r12, r8
    r12 = t123;

    // 0x1805f359b: imul r12, rdx
    r12 = t124;

    // 0x1805f359f: xor r12, rax
    r12 = t125;

    // 0x1805f35a2: mov edx, r9d
    rdx = t126;

    // 0x1805f35a5: and dl, bl
    rdx = t127;

    // 0x1805f35b4: sete r10b
    r10 = t128;

    // 0x1805f35c7: mov r12, r14
    r12 = v4434;

    // 0x1805f35d1: mov rcx, r12
    rcx = v5355;

    // 0x1805f35d8: mov rax, r12
    rax = v5355;

    // 0x1805f35ef: mov rbx, r14
    rbx = v4434;

    // 0x1805f35f9: mov rcx, rbx
    rcx = v5402;

    // 0x1805f3600: mov r9, rbx
    r9 = v5402;

    // 0x1805f3622: mov rbx, r14
    rbx = v4434;

    // 0x1805f362c: mov rcx, rbx
    rcx = v5464;

    // 0x1805f3633: mov r12, rbx
    r12 = v5464;

    // 0x1805f366e: mov rbx, r14
    rbx = v4434;

    // 0x1805f3678: mov rcx, rbx
    rcx = v5547;

    // 0x1805f367f: mov r12, rbx
    r12 = v5547;

    // 0x1805f36a0: and dl, r10b
    rdx = t129;

    // 0x1805f36be: mov rcx, r14
    rcx = v5632;

    // 0x1805f36c5: mov r9, r14
    r9 = v5632;

    // 0x1805f36e1: mov rax, r9
    rax = v5672;

    // 0x1805f36e4: sub rax, rbp
    rax = t130;

    // 0x1805f36e7: sub rax, r13
    rax = v5692;

    // 0x1805f36ea: sub rax, r15
    rax = v5700;

    // 0x1805f36ed: sub rax, rdi
    rax = v5708;

    // 0x1805f36fa: add rcx, rax
    rcx = t131;

    // 0x1805f36fd: mov r15, qword ptr [rsp + 0x80]
    r15 = v2673;

    // 0x1805f3705: mov rax, qword ptr [r15]
    rax = v2710;

    // 0x1805f3710: add rsi, rax
    rsi = t132;

    // 0x1805f3713: add rsi, rdi
    rsi = v5749;

    // 0x1805f3720: add rax, rsi
    rax = t133;

    // 0x1805f3723: or dl, bl
    rdx = t129;

    // 0x1805f3725: movzx edx, dl
    rdx = t134;

    // 0x1805f3730: mov r14, rdx
    r14 = v5786;

    // 0x1805f3733: add rax, rcx
    rax = v5767;

    // 0x1805f3736: mov rdi, rax
    rdi = v5799;

    // 0x1805f3741: mov rdx, qword ptr [rsp + 0xb8]
    rdx = v4402;

    // 0x1805f3751: mov al, byte ptr [rsp + 5]
    rax = t135;

    // 0x1805f3755: or al, byte ptr [rsp + 3]
    rax = t136;

    // 0x1805f376c: mov r8, qword ptr [rsp + 0xa0]
    r8 = v4785;

    // 0x1805f377c: mov sil, byte ptr [rsp + 0x40]
    rsi = t137;

    // 0x1805f37b1: mov r12, qword ptr [rsp + 0xe8]
    r12 = v2829;

    // 0x1805f37b9: imul rdx, r12
    rdx = t138;

    // 0x1805f37c1: mov rcx, qword ptr [r15 + 0x50]
    rcx = v2234;

    // 0x1805f37ca: mov rsi, qword ptr [r15 + 0x78]
    rsi = v2048;

    // 0x1805f37ce: mov r10, qword ptr [r15 + 0x80]
    r10 = v2049;

    // 0x1805f37d5: mov rbp, qword ptr [r15 + 0x170]
    rbp = v2411;

    // 0x1805f37dc: mov r8, qword ptr [r15 + 0x178]
    r8 = v2057;

    // 0x1805f37eb: add rdx, r12
    rdx = v5933;

    // 0x1805f37fd: sete dl
    rdx = t139;

    // 0x1805f3800: mov r13, qword ptr [rsp + 0xe0]
    r13 = v3386;

    // 0x1805f3808: and r13d, edx
    r13 = t140;

    // 0x1805f380b: or r13, qword ptr [rsp + 0x48]
    r13 = t141;

    // 0x1805f3810: mov rcx, qword ptr [rsp + 0x38]
    rcx = v4918;

    // 0x1805f3815: or rcx, qword ptr [rsp + 0x30]
    rcx = v5141;

    // 0x1805f381a: mov r9, qword ptr [rsp + 0x50]
    r9 = v4037;

    // 0x1805f381f: or r13, r9
    r13 = v6032;

    // 0x1805f3822: mov rdx, r13
    rdx = v6050;

    // 0x1805f3825: or rdx, r14
    rdx = v6057;

    // 0x1805f3828: or rdx, rcx
    rdx = v6059;

    // 0x1805f382b: mov rbx, qword ptr [rsp + 0x18]
    rbx = v4668;

    // 0x1805f3830: or rdx, rbx
    rdx = v6066;

    // 0x1805f383d: imul rdi, rdx
    rdi = t142;

    // 0x1805f384b: add r8, rdi
    r8 = t143;

    // 0x1805f384e: imul r8, qword ptr [r15 + 0x10]
    r8 = t144;

    // 0x1805f3869: sub rsi, rdi
    rsi = t145;

    // 0x1805f3876: add r8, rsi
    r8 = t146;

    // 0x1805f3879: mov rsi, qword ptr [rsp + 0x60]
    rsi = v3188;

    // 0x1805f387e: or rsi, qword ptr [rsp + 0x58]
    rsi = v6140;

    // 0x1805f3883: or rsi, r9
    rsi = v6142;

    // 0x1805f3886: or rsi, r14
    rsi = v6149;

    // 0x1805f3889: or rsi, rcx
    rsi = v6156;

    // 0x1805f388c: mov r9, rcx
    r9 = v6041;

    // 0x1805f3894: or rsi, rbx
    rsi = v6163;

    // 0x1805f3897: imul rsi, r8
    rsi = t147;

    // 0x1805f38a8: add r8, rsi
    r8 = t148;

    // 0x1805f38af: mov rdi, qword ptr [rsp + 0xd0]
    rdi = v4094;

    // 0x1805f38b7: sub r10, rdi
    r10 = t149;

    // 0x1805f38ba: or rax, r14
    rax = v5842;

    // 0x1805f38c5: imul rax, r10
    rax = v6225;

    // 0x1805f38c9: add rax, rdi
    rax = t150;

    // 0x1805f38dd: imul rax, rdx
    rax = t151;

    // 0x1805f38eb: add r8, rax
    r8 = t152;

    // 0x1805f38fc: imul rdx, r11
    rdx = t153;

    // 0x1805f3900: imul r13, r11
    r13 = t154;

    // 0x1805f390e: mov rax, r13
    rax = v6298;

    // 0x1805f3911: imul rax, rsi
    rax = t155;

    // 0x1805f3915: add rax, rdx
    rax = t156;

    // 0x1805f391c: imul rdx, r11
    rdx = t157;

    // 0x1805f3924: add rdi, rdx
    rdi = t158;

    // 0x1805f3927: imul r13, rcx
    r13 = t159;

    // 0x1805f392b: imul r11, rsi
    r11 = t160;

    // 0x1805f392f: add rdi, r13
    rdi = t161;

    // 0x1805f3932: add r11, r13
    r11 = t162;

    // 0x1805f3939: add rax, rdi
    rax = v6310;

    // 0x1805f393c: sub r11, rdi
    r11 = v6350;

    // 0x1805f393f: mov rcx, r9
    rcx = v6170;

    // 0x1805f3942: or rcx, r14
    rcx = v5797;

    // 0x1805f3949: add r11, rax
    r11 = v6362;

    // 0x1805f395b: mov r10, rbp
    r10 = v5960;

    // 0x1805f3960: mov rax, rbp
    rax = v5960;

    // 0x1805f397b: imul r8, qword ptr [r15 + 0xf8]
    r8 = t163;

    // 0x1805f3993: mov rsi, r12
    rsi = v5933;

    // 0x1805f3996: shr rsi, 0x19
    rsi = t164;

    // 0x1805f39ac: lea edi, [rcx + rsi]
    rdi = t165;

    // 0x1805f39b1: mov esi, edi
    rsi = t165;

    // 0x1805f39b3: sub edi, ecx
    rdi = t165;

    // 0x1805f39b5: mov ebx, edi
    rbx = t165;

    // 0x1805f39b7: shl rdi, 0x19
    rdi = t166;

    // 0x1805f39bb: mov ecx, r12d
    rcx = t167;

    // 0x1805f39be: and ecx, 0x1ffffff
    rcx = t168;

    // 0x1805f39c4: or rcx, rdi
    rcx = t169;

    // 0x1805f39d3: and esi, r14d
    rsi = t170;

    // 0x1805f39d6: and ebx, r14d
    rbx = t171;

    // 0x1805f39d9: shr r12, 0x32
    r12 = t172;

    // 0x1805f39ed: adc ax, r12w
    rax = t173;

    // 0x1805f39f1: sub eax, edi
    rax = t174;

    // 0x1805f39f3: shl rax, 0x32
    rax = t175;

    // 0x1805f3a01: and rcx, rdx
    rcx = t176;

    // 0x1805f3a04: or rcx, rax
    rcx = t177;

    // 0x1805f3a11: and rsi, rcx
    rsi = t178;

    // 0x1805f3a14: shr rcx, 0x25
    rcx = t179;

    // 0x1805f3a22: mov rax, rcx
    rax = v6733;

    // 0x1805f3a25: mul rdx
    rax = t180;
    rdx = t181;

    // 0x1805f3a28: mov rdi, rax
    rdi = v6744;

    // 0x1805f3a2b: imul rcx, rcx, 0xa1
    rcx = t182;

    // 0x1805f3a32: add rcx, rdx
    rcx = t183;

    // 0x1805f3a35: mov r9, rsi
    r9 = v6726;

    // 0x1805f3a38: shl r9, 0xa
    r9 = t184;

    // 0x1805f3a3c: sub r9, rsi
    r9 = t185;

    // 0x1805f3a49: mov rax, rsi
    rax = v6726;

    // 0x1805f3a4c: mul rdx
    rax = t186;
    rdx = t187;

    // 0x1805f3a4f: mov r13, rax
    r13 = v6784;

    // 0x1805f3a52: mov rax, rdx
    rax = v6785;

    // 0x1805f3a55: add rax, r9
    rax = t188;

    // 0x1805f3a58: add r13, rdi
    r13 = t189;

    // 0x1805f3a5b: adc rax, rcx
    rax = t190;

    // 0x1805f3a63: mov ecx, r13d
    rcx = t191;

    // 0x1805f3a66: and ecx, edi
    rcx = t192;

    // 0x1805f3a70: lea ecx, [rsi + rcx*2]
    rcx = t193;

    // 0x1805f3a73: lea r9d, [rdi + r13]
    r9 = t194;

    // 0x1805f3a77: and r9d, r14d
    r9 = t195;

    // 0x1805f3a7a: neg ecx
    rcx = t196;

    // 0x1805f3a7c: add ecx, r13d
    rcx = t197;

    // 0x1805f3a7f: add ecx, 0x560875
    rcx = t198;

    // 0x1805f3a85: and ecx, r14d
    rcx = t199;

    // 0x1805f3a88: mov rdx, r13
    rdx = v6801;

    // 0x1805f3a8b: shr rdx, 0x19
    rdx = t200;

    // 0x1805f3a8f: mov rsi, r13
    rsi = v6801;

    // 0x1805f3a92: shr rsi, 0x18
    rsi = t201;

    // 0x1805f3a96: and esi, 0x15b5fc8
    rsi = t202;

    // 0x1805f3aa1: setb bpl
    rbp = t203;

    // 0x1805f3aaa: seta bl
    rbx = t204;

    // 0x1805f3aad: add edx, ebp
    rdx = t205;

    // 0x1805f3ab5: lea r12d, [rdx + r9]
    r12 = t206;

    // 0x1805f3ab9: mov edi, r12d
    rdi = t206;

    // 0x1805f3abc: and edi, r14d
    rdi = t207;

    // 0x1805f3abf: sub r12d, esi
    r12 = t208;

    // 0x1805f3ac2: sub r12d, ebx
    r12 = t209;

    // 0x1805f3ac5: and r14d, r12d
    r14 = t210;

    // 0x1805f3ac8: shl r12, 0x19
    r12 = t211;

    // 0x1805f3acc: or rcx, r12
    rcx = t212;

    // 0x1805f3acf: shl eax, 0xe
    rax = t213;

    // 0x1805f3ad2: mov r12, r13
    r12 = v6801;

    // 0x1805f3ad5: shr r12, 0x32
    r12 = t214;

    // 0x1805f3ad9: or r12d, eax
    r12 = t215;

    // 0x1805f3adc: shr r13, 0x31
    r13 = t216;

    // 0x1805f3ae0: and r13d, 0x240c
    r13 = t217;

    // 0x1805f3aef: sete al
    rax = t218;

    // 0x1805f3af2: and eax, ebp
    rax = t219;

    // 0x1805f3af9: setb dl
    rdx = t220;

    // 0x1805f3afc: or edx, eax
    rdx = t221;

    // 0x1805f3b0a: seta al
    rax = t222;

    // 0x1805f3b14: or esi, ebx
    rsi = t223;

    // 0x1805f3b16: neg esi
    rsi = t224;

    // 0x1805f3b20: sete dil
    rdi = t225;

    // 0x1805f3b24: and edi, ebx
    rdi = t226;

    // 0x1805f3b26: or edi, eax
    rdi = t227;

    // 0x1805f3b28: or edi, r13d
    rdi = t228;

    // 0x1805f3b2b: add edx, r12d
    rdx = t229;

    // 0x1805f3b2e: sub edx, edi
    rdx = t230;

    // 0x1805f3b3a: and rcx, rax
    rcx = t231;

    // 0x1805f3b3d: add edx, 0x1206
    rdx = t232;

    // 0x1805f3b43: shl rdx, 0x32
    rdx = t233;

    // 0x1805f3b47: or rcx, rdx
    rcx = t234;

    // 0x1805f3b66: mov r11, r10
    r11 = v6412;

    // 0x1805f3b69: sub r11, rcx
    r11 = t235;

    // 0x1805f3b6c: mov rsi, r11
    rsi = v7261;

    // 0x1805f3b6f: imul rsi, qword ptr [rsp + 0x60]
    rsi = t236;

    // 0x1805f3b75: add rcx, rsi
    rcx = t237;

    // 0x1805f3b78: sub rdx, rcx
    rdx = t238;

    // 0x1805f3b81: sub rax, rcx
    rax = t238;

    // 0x1805f3b84: add rcx, rdx
    rcx = v7275;

    // 0x1805f3b87: sub rax, rdx
    rax = v7295;

    // 0x1805f3b8a: add rdx, rsi
    rdx = v7271;

    // 0x1805f3b8d: sub r11, rdx
    r11 = t239;

    // 0x1805f3b90: mov rdx, rax
    rdx = v7311;

    // 0x1805f3b99: mov rsi, qword ptr [rsp + 0x48]
    rsi = v6041;

    // 0x1805f3b9e: or rsi, qword ptr [rsp + 0x18]
    rsi = v4668;

    // 0x1805f3ba3: sub r11, rdx
    r11 = v7327;

    // 0x1805f3baa: add rcx, rdx
    rcx = v7303;

    // 0x1805f3bad: sub rax, rdx
    rax = v7311;

    // 0x1805f3bb0: add rcx, r11
    rcx = v7362;

    // 0x1805f3bb3: sub rax, r11
    rax = v7370;

    // 0x1805f3bbf: add rax, rcx
    rax = v7378;

    // 0x1805f3be8: mov r13b, byte ptr [rsp + 4]
    r13 = t240;

    // 0x1805f3bed: or r13b, byte ptr [rsp + 0xa]
    r13 = t240;

    // 0x1805f3bf2: or r13b, byte ptr [rsp + 0xb]
    r13 = t240;

    // 0x1805f3bf7: and r13b, byte ptr [rsp + 0x70]
    r13 = t241;

    // 0x1805f3c06: mov r11, qword ptr [rsp + 0x88]
    r11 = v3153;

    // 0x1805f3c1b: mov rsi, qword ptr [rsp + 0x40]
    rsi = v5962;

    // 0x1805f3c20: add r10, rsi
    r10 = t242;

    // 0x1805f3c23: add r10, rdx
    r10 = t243;

    // 0x1805f3c3f: add r14, rsi
    r14 = t244;

    // 0x1805f3c4f: add r14, rdx
    r14 = t245;

    // 0x1805f3c5d: lea esi, [rdi + r10]
    rsi = t246;

    // 0x1805f3c61: mov eax, r13d
    rax = t247;

    // 0x1805f3c69: mul sil
    rax = t248;

    // 0x1805f3c6c: mov esi, eax
    rsi = t249;

    // 0x1805f3c7b: add edi, r14d
    rdi = t250;

    // 0x1805f3c7e: sub dil, al
    rdi = t251;

    // 0x1805f3c8a: sub dil, al
    rdi = t251;

    // 0x1805f3c8d: mov eax, edi
    rax = t252;

    // 0x1805f3c8f: mul bl
    rax = t253;

    // 0x1805f3c91: mov edi, eax
    rdi = t254;

    // 0x1805f3c93: mov r9b, byte ptr [rsp + 8]
    r9 = t255;

    // 0x1805f3c98: and r9b, byte ptr [rsp + 7]
    r9 = t256;

    // 0x1805f3c9d: and r9b, byte ptr [rsp + 9]
    r9 = t257;

    // 0x1805f3ca2: or r9b, byte ptr [rsp + 6]
    r9 = t257;

    // 0x1805f3ca7: mov ecx, r9d
    rcx = t258;

    // 0x1805f3caa: and cl, r12b
    rcx = t259;

    // 0x1805f3cce: mov r8, qword ptr [rsp + 0x80]
    r8 = v2673;

    // 0x1805f3ce6: shr r10, 8
    r10 = t260;

    // 0x1805f3d02: add rdx, rax
    rdx = v7787;

    // 0x1805f3d05: add r10, rdx
    r10 = t261;

    // 0x1805f3d08: shr r14, 8
    r14 = t262;

    // 0x1805f3d0c: add r14, rdx
    r14 = t263;

    // 0x1805f3d0f: movzx ecx, r9b
    rcx = t264;

    // 0x1805f3d25: mov rsi, r15
    rsi = v7767;

    // 0x1805f3d32: sub rax, r10
    rax = v7783;

    // 0x1805f3d3f: add rdi, rax
    rdi = v7862;

    // 0x1805f3d48: sub r14, r10
    r14 = v7812;

    // 0x1805f3d4b: sub r14, rdi
    r14 = v7876;

    // 0x1805f3d54: sub rax, rdi
    rax = v7854;

    // 0x1805f3d57: sub rax, r14
    rax = v7896;

    // 0x1805f3d5a: add rax, rdx
    rax = v7842;

    // 0x1805f3d5d: add r10, rsi
    r10 = v7846;

    // 0x1805f3d60: add r10, rdi
    r10 = v7872;

    // 0x1805f3d63: add r10, r14
    r10 = v7892;

    // 0x1805f3d70: add rdx, r10
    rdx = v7944;

    // 0x1805f3d77: add rdx, rax
    rdx = v7946;

    // 0x1805f3d7a: mov rax, rdx
    rax = v7958;

    // 0x1805f3d81: mov r9, r8
    r9 = v7759;

    // 0x1805f3dac: mov eax, r13d
    rax = t265;

    // 0x1805f3daf: mul r11b
    rax = t266;

    // 0x1805f3db2: mov edx, eax
    rdx = t267;

    // 0x1805f3dc7: mov rax, qword ptr [rsp + 0x28]
    rax = v5943;

    // 0x1805f3dcc: mov r8, qword ptr [rsp + 0x90]
    r8 = v5736;

    // 0x1805f3e38: mov rdx, r15
    rdx = v7767;

    // 0x1805f3e53: add r8, rax
    r8 = v8192;

    // 0x1805f3e66: sub rax, r8
    rax = v8180;

    // 0x1805f3e73: add r11, rax
    r11 = v8237;

    // 0x1805f3e7c: sub r10, r8
    r10 = v8209;

    // 0x1805f3e7f: sub r10, r11
    r10 = v8251;

    // 0x1805f3e88: sub rax, r11
    rax = v8229;

    // 0x1805f3e8b: sub rax, r10
    rax = v8271;

    // 0x1805f3e8e: add rax, rdi
    rax = v8186;

    // 0x1805f3e91: add r8, rdx
    r8 = v8188;

    // 0x1805f3e94: add r8, r11
    r8 = v8247;

    // 0x1805f3e97: add r8, r10
    r8 = v8267;

    // 0x1805f3ea4: add rdx, r8
    rdx = v8319;

    // 0x1805f3ead: add rdx, rax
    rdx = v8321;

    // 0x1805f3eb0: mov rax, rdx
    rax = v8333;

    // 0x1805f3eb7: mov r12, r9
    r12 = v7975;

    // 0x1805f3f1f: mov r13, qword ptr [rsp + 0x90]
    r13 = v5736;

    // 0x1805f3f9a: add r10, rax
    r10 = v8604;

    // 0x1805f3f9d: mov r11, qword ptr [rsp + 0x38]
    r11 = v4918;

    // 0x1805f3fa6: sub rax, r10
    rax = v8558;

    // 0x1805f3fa9: add rax, r8
    rax = v8596;

    // 0x1805f3fac: add r10, r15
    r10 = v8598;

    // 0x1805f3fb9: add r8, r10
    r8 = v8650;

    // 0x1805f3fbc: mov r9, qword ptr [rsp + 0x10]
    r9 = v7824;

    // 0x1805f3fc5: add r8, rax
    r8 = v8652;

    // 0x1805f3fc8: mov rax, r8
    rax = v8666;

    // 0x1805f4020: add rdi, rsi
    rdi = v8570;

    // 0x1805f4023: sub r8, rsi
    r8 = v8776;

    // 0x1805f4036: add r8, rdi
    r8 = v8784;

    // 0x1805f4041: mov rax, r8
    rax = v8824;

    // 0x1805f4067: mov rdx, qword ptr [rsp + 0x60]
    rdx = v3188;

    // 0x1805f406c: imul rax, rdx
    rax = t268;

    // 0x1805f407a: imul rcx, rdx
    rcx = t269;

    // 0x1805f4088: add rdx, rcx
    rdx = t270;

    // 0x1805f4091: sub rcx, rdx
    rcx = v8874;

    // 0x1805f409e: lea rsi, [rcx + r8]
    rsi = t271;

    // 0x1805f40a8: sub rcx, rsi
    rcx = v8892;

    // 0x1805f40b5: add rdi, rcx
    rdi = t272;

    // 0x1805f40be: sub rcx, rdi
    rcx = v8908;

    // 0x1805f40cb: add r9, rcx
    r9 = t273;

    // 0x1805f40d2: sub rcx, r9
    rcx = v8930;

    // 0x1805f40df: add r10, rcx
    r10 = t274;

    // 0x1805f40e8: sub rcx, r10
    rcx = v8952;

    // 0x1805f40eb: add rcx, r8
    rcx = t275;

    // 0x1805f40f7: add rax, qword ptr [rsp + 0x28]
    rax = t276;

    // 0x1805f40fc: add rax, rdx
    rax = v8994;

    // 0x1805f40ff: add rax, rsi
    rax = v9002;

    // 0x1805f4102: add rax, rdi
    rax = v9010;

    // 0x1805f4105: add rax, r9
    rax = v9018;

    // 0x1805f4108: add rax, r10
    rax = v9026;

    // 0x1805f410b: add rax, rcx
    rax = v9034;

    // 0x1805f4118: add rcx, rax
    rcx = t277;

    // 0x1805f411b: add rcx, qword ptr [rsp + 0xf8]
    rcx = t278;

    // 0x1805f412a: pop rbp
    rbp = v2057;

    // 0x1803d06f9: mov rsp, r12
    rsp = v8350;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5986;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6204;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6255;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6479;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6391;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7398;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803d0709: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t279;
    *(uint8_t*)0x7fff001fee4e = t280;
    *(uint8_t*)0x7fff001fee4d = t281;
    *(uint8_t*)0x7fff001fee4c = t282;
    *(uint8_t*)0x7fff001fee4b = t283;
    *(uint8_t*)0x7fff001fee4a = t284;
    *(uint8_t*)0x7fff001fee49 = t285;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t286;
    *(uint8_t*)0x7fff001fee7e = t287;
    *(uint8_t*)0x7fff001fee7d = t288;
    *(uint8_t*)0x7fff001fee7c = t289;
    *(uint8_t*)0x7fff001fee7b = t290;
    *(uint8_t*)0x7fff001fee7a = t291;
    *(uint8_t*)0x7fff001fee79 = t292;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t293;
    *(uint8_t*)0x7fff001fee26 = t294;
    *(uint8_t*)0x7fff001fee25 = t295;
    *(uint8_t*)0x7fff001fee24 = t296;
    *(uint8_t*)0x7fff001fee23 = t297;
    *(uint8_t*)0x7fff001fee22 = t298;
    *(uint8_t*)0x7fff001fee21 = t299;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t300;
    *(uint8_t*)0x7fff001feebe = t301;
    *(uint8_t*)0x7fff001feebd = t302;
    *(uint8_t*)0x7fff001feebc = t303;
    *(uint8_t*)0x7fff001feebb = t304;
    *(uint8_t*)0x7fff001feeba = t305;
    *(uint8_t*)0x7fff001feeb9 = t306;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t307;
    *(uint8_t*)0x7fff001feec6 = t308;
    *(uint8_t*)0x7fff001feec5 = t309;
    *(uint8_t*)0x7fff001feec4 = t310;
    *(uint8_t*)0x7fff001feec3 = t311;
    *(uint8_t*)0x7fff001feec2 = t312;
    *(uint8_t*)0x7fff001feec1 = t313;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t314;
    *(uint8_t*)0x7fff001feee6 = t315;
    *(uint8_t*)0x7fff001feee5 = t316;
    *(uint8_t*)0x7fff001feee4 = t317;
    *(uint8_t*)0x7fff001feee3 = t318;
    *(uint8_t*)0x7fff001feee2 = t319;
    *(uint8_t*)0x7fff001feee1 = t320;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t321;
    *(uint8_t*)0x7fff001feefe = t322;
    *(uint8_t*)0x7fff001feefd = t323;
    *(uint8_t*)0x7fff001feefc = t324;
    *(uint8_t*)0x7fff001feefb = t325;
    *(uint8_t*)0x7fff001feefa = t326;
    *(uint8_t*)0x7fff001feef9 = t327;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t328;
    *(uint8_t*)0x7fff001fef0e = t329;
    *(uint8_t*)0x7fff001fef0d = t330;
    *(uint8_t*)0x7fff001fef0c = t331;
    *(uint8_t*)0x7fff001fef0b = t332;
    *(uint8_t*)0x7fff001fef0a = t333;
    *(uint8_t*)0x7fff001fef09 = t334;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t335;
    *(uint8_t*)0x7fff001fef36 = t336;
    *(uint8_t*)0x7fff001fef35 = t337;
    *(uint8_t*)0x7fff001fef34 = t338;
    *(uint8_t*)0x7fff001fef33 = t339;
    *(uint8_t*)0x7fff001fef32 = t340;
    *(uint8_t*)0x7fff001fef31 = t341;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t342;
    *(uint8_t*)0x7fff001fef66 = t343;
    *(uint8_t*)0x7fff001fef65 = t344;
    *(uint8_t*)0x7fff001fef64 = t345;
    *(uint8_t*)0x7fff001fef63 = t346;
    *(uint8_t*)0x7fff001fef62 = t347;
    *(uint8_t*)0x7fff001fef61 = t348;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t349;
    *(uint8_t*)0x7fff001fef7e = t350;
    *(uint8_t*)0x7fff001fef7d = t351;
    *(uint8_t*)0x7fff001fef7c = t352;
    *(uint8_t*)0x7fff001fef7b = t353;
    *(uint8_t*)0x7fff001fef7a = t354;
    *(uint8_t*)0x7fff001fef79 = t355;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t356;
    *(uint8_t*)0x7fff001fefbe = t357;
    *(uint8_t*)0x7fff001fefbd = t358;
    *(uint8_t*)0x7fff001fefbc = t359;
    *(uint8_t*)0x7fff001fefbb = t360;
    *(uint8_t*)0x7fff001fefba = t361;
    *(uint8_t*)0x7fff001fefb9 = t362;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803feb60: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800974a6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800974b4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1800974c6: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1800974d8: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1800974ed: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1805f2d35: push rbp
    *(uint8_t*)0x7fff001fee37 = t356;
    *(uint8_t*)0x7fff001fee36 = t357;
    *(uint8_t*)0x7fff001fee35 = t358;
    *(uint8_t*)0x7fff001fee34 = t359;
    *(uint8_t*)0x7fff001fee33 = t360;
    *(uint8_t*)0x7fff001fee32 = t361;
    *(uint8_t*)0x7fff001fee31 = t362;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805f2dfb: mov qword ptr [rsp + 0xe8], r11
    *(uint8_t*)0x7fff001fee0f = t363;
    *(uint8_t*)0x7fff001fee0e = t364;
    *(uint8_t*)0x7fff001fee0d = t365;
    *(uint8_t*)0x7fff001fee0c = t366;
    *(uint8_t*)0x7fff001fee0b = t367;
    *(uint8_t*)0x7fff001fee0a = t368;
    *(uint8_t*)0x7fff001fee09 = t369;
    *(uint64_t*)0x7fff001fee08 = v2829;

    // 0x1805f2e7c: cmp r10, rcx
    *(bytes<0>*)<sym> = t370;

    // 0x1805f2e87: and ecx, edi
    *(bytes<0>*)<sym> = t371;

    // 0x1805f2e89: mov qword ptr [rsp + 0x60], rcx
    *(uint8_t*)0x7fff001fed87 = t372;
    *(uint8_t*)0x7fff001fed86 = t373;
    *(uint8_t*)0x7fff001fed85 = t374;
    *(uint8_t*)0x7fff001fed84 = t375;
    *(uint8_t*)0x7fff001fed83 = t376;
    *(uint8_t*)0x7fff001fed82 = t377;
    *(uint8_t*)0x7fff001fed81 = t378;
    *(uint64_t*)0x7fff001fed80 = v3188;

    // 0x1805f2e9e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe298c5fc9aba6c25;

    // 0x1805f2ea5: mov qword ptr [rsp + 0x48], rsi
    *(uint64_t*)0x7fff001fed68 = v3227;

    // 0x1805f2eb6: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe298c5fc9aba6c26;

    // 0x1805f2f2d: mov qword ptr [rsp + 0xe0], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3386;

    // 0x1805f2fb5: mov qword ptr [rsp + 0xd8], rcx
    *(uint8_t*)0x7fff001fedff = t379;
    *(uint8_t*)0x7fff001fedfe = t380;
    *(uint8_t*)0x7fff001fedfd = t381;
    *(uint8_t*)0x7fff001fedfc = t382;
    *(uint8_t*)0x7fff001fedfb = t383;
    *(uint8_t*)0x7fff001fedfa = t384;
    *(uint8_t*)0x7fff001fedf9 = t385;
    *(uint64_t*)0x7fff001fedf8 = v3533;

    // 0x1805f3018: mov dword ptr [rsp + 0x7c], r14d
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x1805f3020: mov qword ptr [rsp + 0x58], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3665;

    // 0x1805f304d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x83e000880cd21b70;

    // 0x1805f3057: mov dword ptr [rsp + 0x74], r9d
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1805f309d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2e9d7dd8efa2a33d;

    // 0x1805f30a7: mov dword ptr [rsp + 0x78], edi
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1805f30da: mov dword ptr [rsp + 0x28], r14d
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1805f30ee: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x93289a5bf70b6133;

    // 0x1805f30f8: mov dword ptr [rsp + 0x10], edi
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x1805f312b: mov qword ptr [rsp + 0x108], r10
    *(uint8_t*)0x7fff001fee2f = 0x2f;
    *(uint8_t*)0x7fff001fee2e = 0x5b;
    *(uint8_t*)0x7fff001fee2d = 0x40;
    *(uint8_t*)0x7fff001fee2c = 0x17;
    *(uint8_t*)0x7fff001fee2b = 0xac;
    *(uint8_t*)0x7fff001fee2a = 0x20;
    *(uint8_t*)0x7fff001fee29 = 0xf5;
    *(uint64_t*)0x7fff001fee28 = v3989;

    // 0x1805f314f: mov qword ptr [rsp + 0x50], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4037;

    // 0x1805f3162: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xbcac7cb0b5c8ce9f;

    // 0x1805f3176: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xbcac7cb0b5c8cea0;

    // 0x1805f3187: mov qword ptr [rsp + 0xd0], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x81;
    *(uint8_t*)0x7fff001fedf6 = 0xcd;
    *(uint8_t*)0x7fff001fedf5 = 0x15;
    *(uint8_t*)0x7fff001fedf4 = 0xf1;
    *(uint8_t*)0x7fff001fedf3 = 0xfa;
    *(uint8_t*)0x7fff001fedf2 = 0x41;
    *(uint8_t*)0x7fff001fedf1 = 0x75;
    *(uint64_t*)0x7fff001fedf0 = v4094;

    // 0x1805f31ff: mov qword ptr [rsp + 0xc8], rcx
    *(uint8_t*)0x7fff001fedef = 0xc7;
    *(uint8_t*)0x7fff001fedee = 0x87;
    *(uint8_t*)0x7fff001feded = 0xc4;
    *(uint8_t*)0x7fff001fedec = 0x3b;
    *(uint8_t*)0x7fff001fedeb = 0xc8;
    *(uint8_t*)0x7fff001fedea = 0xfd;
    *(uint8_t*)0x7fff001fede9 = 0x7b;
    *(uint64_t*)0x7fff001fede8 = v4227;

    // 0x1805f320b: mov byte ptr [rsp + 0xb], r11b
    *(uint8_t*)0x7fff001fed2b = 0x1;

    // 0x1805f324c: mov qword ptr [rsp + 0xc0], rcx
    *(uint8_t*)0x7fff001fede7 = 0x85;
    *(uint8_t*)0x7fff001fede6 = 0x7a;
    *(uint8_t*)0x7fff001fede5 = 0xdc;
    *(uint8_t*)0x7fff001fede4 = 0x17;
    *(uint8_t*)0x7fff001fede3 = 0x4d;
    *(uint8_t*)0x7fff001fede2 = 0x74;
    *(uint8_t*)0x7fff001fede1 = 0x93;
    *(uint64_t*)0x7fff001fede0 = v4311;

    // 0x1805f329c: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feddf = 0xc4;
    *(uint8_t*)0x7fff001fedde = 0x9c;
    *(uint8_t*)0x7fff001feddd = 0xe2;
    *(uint8_t*)0x7fff001feddc = 0x33;
    *(uint8_t*)0x7fff001feddb = 0x84;
    *(uint8_t*)0x7fff001fedda = 0xb6;
    *(uint8_t*)0x7fff001fedd9 = 0x2b;
    *(uint64_t*)0x7fff001fedd8 = v4402;

    // 0x1805f32a8: mov byte ptr [rsp + 0xa], r9b
    *(uint8_t*)0x7fff001fed2a = 0x1;

    // 0x1805f334d: mov qword ptr [rsp + 0xb0], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xba;
    *(uint8_t*)0x7fff001fedd6 = 0x1e;
    *(uint8_t*)0x7fff001fedd5 = 0x3b;
    *(uint8_t*)0x7fff001fedd4 = 0xcf;
    *(uint8_t*)0x7fff001fedd3 = 0x3b;
    *(uint8_t*)0x7fff001fedd2 = 0x30;
    *(uint8_t*)0x7fff001fedd1 = 0xc0;
    *(uint64_t*)0x7fff001fedd0 = v4594;

    // 0x1805f336c: mov qword ptr [rsp + 0xa8], rdx
    *(uint8_t*)0x7fff001fedcf = 0x58;
    *(uint8_t*)0x7fff001fedce = 0xc7;
    *(uint8_t*)0x7fff001fedcd = 0x89;
    *(uint8_t*)0x7fff001fedcc = 0xa3;
    *(uint8_t*)0x7fff001fedcb = 0xa9;
    *(uint8_t*)0x7fff001fedca = 0x30;
    *(uint8_t*)0x7fff001fedc9 = 0xe8;
    *(uint64_t*)0x7fff001fedc8 = v4634;

    // 0x1805f337b: mov dword ptr [rsp + 0x70], r15d
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1805f3383: mov qword ptr [rsp + 0x18], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4668;

    // 0x1805f33e3: mov qword ptr [rsp + 0xa0], rsi
    *(uint8_t*)0x7fff001fedc7 = 0xf;
    *(uint8_t*)0x7fff001fedc6 = 0x43;
    *(uint8_t*)0x7fff001fedc5 = 0xf6;
    *(uint8_t*)0x7fff001fedc4 = 0x11;
    *(uint8_t*)0x7fff001fedc3 = 0xa3;
    *(uint8_t*)0x7fff001fedc2 = 0x3d;
    *(uint8_t*)0x7fff001fedc1 = 0xdc;
    *(uint64_t*)0x7fff001fedc0 = v4785;

    // 0x1805f3421: mov qword ptr [rsp + 0x100], rdi
    *(uint8_t*)0x7fff001fee27 = 0x9f;
    *(uint8_t*)0x7fff001fee26 = 0xaa;
    *(uint8_t*)0x7fff001fee25 = 0x2e;
    *(uint8_t*)0x7fff001fee24 = 0xa6;
    *(uint8_t*)0x7fff001fee23 = 0x7b;
    *(uint8_t*)0x7fff001fee22 = 0x81;
    *(uint8_t*)0x7fff001fee21 = 0xd;
    *(uint64_t*)0x7fff001fee20 = v4863;

    // 0x1805f3442: mov dword ptr [rsp + 0x6c], eax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x1805f3449: mov qword ptr [rsp + 0x38], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4918;

    // 0x1805f345c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x89517d7c896ca1c5;

    // 0x1805f345f: setb byte ptr [rsp + 5]
    *(uint8_t*)0x7fff001fed25 = 0x1;

    // 0x1805f3470: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x89517d7c896ca1c6;

    // 0x1805f3479: mov dword ptr [rsp + 0x24], ecx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x1805f34b7: mov qword ptr [rsp + 0x80], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x1805f34e8: mov qword ptr [rsp + 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x5b;
    *(uint8_t*)0x7fff001fedae = 0xf4;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xc8;
    *(uint8_t*)0x7fff001fedab = 0xf9;
    *(uint8_t*)0x7fff001fedaa = 0x98;
    *(uint8_t*)0x7fff001feda9 = 0x57;
    *(uint64_t*)0x7fff001feda8 = v3153;

    // 0x1805f350e: mov qword ptr [rsp + 0x30], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5141;

    // 0x1805f3524: cmp rdx, rcx
    *(bytes<0>*)<sym> = t386;

    // 0x1805f352a: mov byte ptr [rsp + 8], bl
    *(uint8_t*)0x7fff001fed28 = t387;
    *(uint8_t*)0x7fff001fed28 = t387;

    // 0x1805f3567: cmp r12, rcx
    *(bytes<0>*)<sym> = t388;

    // 0x1805f356e: mov byte ptr [rsp + 9], r9b
    *(uint8_t*)0x7fff001fed29 = t389;
    *(uint8_t*)0x7fff001fed29 = t389;

    // 0x1805f35a2: mov edx, r9d
    *(bytes<0>*)<sym> = t390;

    // 0x1805f35b1: cmp r12, rax
    *(bytes<0>*)<sym> = t391;

    // 0x1805f35b8: mov byte ptr [rsp + 7], r10b
    *(uint8_t*)0x7fff001fed27 = t392;
    *(uint8_t*)0x7fff001fed27 = t392;

    // 0x1805f36a9: mov byte ptr [rsp + 6], bl
    *(uint8_t*)0x7fff001fed26 = 0x0;

    // 0x1805f36d9: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fee17 = 0x83;
    *(uint8_t*)0x7fff001fee16 = 0x47;
    *(uint8_t*)0x7fff001fee15 = 0x45;
    *(uint8_t*)0x7fff001fee14 = 0x8d;
    *(uint8_t*)0x7fff001fee13 = 0x4e;
    *(uint8_t*)0x7fff001fee12 = 0xa8;
    *(uint8_t*)0x7fff001fee11 = 0xc6;
    *(uint64_t*)0x7fff001fee10 = v5672;

    // 0x1805f3708: mov qword ptr [rsp + 0x90], rax
    *(uint8_t*)0x7fff001fedb7 = 0xf6;
    *(uint8_t*)0x7fff001fedb6 = 0xd0;
    *(uint8_t*)0x7fff001fedb5 = 0x94;
    *(uint8_t*)0x7fff001fedb4 = 0x75;
    *(uint8_t*)0x7fff001fedb3 = 0xa5;
    *(uint8_t*)0x7fff001fedb2 = 0x42;
    *(uint8_t*)0x7fff001fedb1 = 0x2e;
    *(uint64_t*)0x7fff001fedb0 = v5736;

    // 0x1805f3725: movzx edx, dl
    *(bytes<0>*)<sym> = t393;
    *(bytes<0>*)<sym> = t394;

    // 0x1805f3739: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fee1f = t395;
    *(uint8_t*)0x7fff001fee1e = t396;
    *(uint8_t*)0x7fff001fee1d = t397;
    *(uint8_t*)0x7fff001fee1c = t398;
    *(uint8_t*)0x7fff001fee1b = t399;
    *(uint8_t*)0x7fff001fee1a = t400;
    *(uint8_t*)0x7fff001fee19 = t401;
    *(uint64_t*)0x7fff001fee18 = v5799;

    // 0x1805f37c5: mov qword ptr [rsp + 0x28], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x7f;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xb6;
    *(uint64_t*)0x7fff001fed48 = v5943;

    // 0x1805f37e3: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fed67 = t402;
    *(uint8_t*)0x7fff001fed66 = t403;
    *(uint8_t*)0x7fff001fed65 = t404;
    *(uint8_t*)0x7fff001fed64 = t405;
    *(uint8_t*)0x7fff001fed63 = t406;
    *(uint8_t*)0x7fff001fed62 = t407;
    *(uint8_t*)0x7fff001fed61 = t408;
    *(uint64_t*)0x7fff001fed60 = v5962;

    // 0x1805f37e8: mov qword ptr [r15], rdi
    *(uint8_t*)0x7fff001fee47 = t409;
    *(uint8_t*)0x7fff001fee46 = t410;
    *(uint8_t*)0x7fff001fee45 = t411;
    *(uint8_t*)0x7fff001fee44 = t412;
    *(uint8_t*)0x7fff001fee43 = t413;
    *(uint8_t*)0x7fff001fee42 = t414;
    *(uint8_t*)0x7fff001fee41 = t415;
    *(uint64_t*)0x7fff001fee40 = v5807;

    // 0x1805f37ee: mov qword ptr [r15 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t416;
    *(uint8_t*)0x7fff001fee4e = t417;
    *(uint8_t*)0x7fff001fee4d = t418;
    *(uint8_t*)0x7fff001fee4c = t419;
    *(uint8_t*)0x7fff001fee4b = t420;
    *(uint8_t*)0x7fff001fee4a = t421;
    *(uint8_t*)0x7fff001fee49 = t422;
    *(uint64_t*)0x7fff001fee48 = v5986;

    // 0x1805f37f4: cmp qword ptr [rsp + 0xd8], 0
    *(bytes<0>*)<sym> = v3533;

    // 0x1805f3808: and r13d, edx
    *(bytes<0>*)<sym> = t423;

    // 0x1805f3853: mov qword ptr [r15 + 0x10], r8
    *(uint8_t*)0x7fff001fee57 = t424;
    *(uint8_t*)0x7fff001fee56 = t425;
    *(uint8_t*)0x7fff001fee55 = t426;
    *(uint8_t*)0x7fff001fee54 = t427;
    *(uint8_t*)0x7fff001fee53 = t428;
    *(uint8_t*)0x7fff001fee52 = t429;
    *(uint8_t*)0x7fff001fee51 = t430;
    *(uint64_t*)0x7fff001fee50 = v6098;

    // 0x1805f388f: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6041;

    // 0x1805f38ab: mov qword ptr [r15 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t431;
    *(uint8_t*)0x7fff001feebe = t432;
    *(uint8_t*)0x7fff001feebd = t433;
    *(uint8_t*)0x7fff001feebc = t434;
    *(uint8_t*)0x7fff001feebb = t435;
    *(uint8_t*)0x7fff001feeba = t436;
    *(uint8_t*)0x7fff001feeb9 = t437;
    *(uint64_t*)0x7fff001feeb8 = v6204;

    // 0x1805f38bd: mov qword ptr [rsp + 0x98], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5797;

    // 0x1805f38cc: mov qword ptr [r15 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t438;
    *(uint8_t*)0x7fff001feec6 = t439;
    *(uint8_t*)0x7fff001feec5 = t440;
    *(uint8_t*)0x7fff001feec4 = t441;
    *(uint8_t*)0x7fff001feec3 = t442;
    *(uint8_t*)0x7fff001feec2 = t443;
    *(uint8_t*)0x7fff001feec1 = t444;
    *(uint64_t*)0x7fff001feec0 = v6255;

    // 0x1805f399e: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805f39ac: lea edi, [rcx + rsi]
    *(bytes<0>*)<sym> = t445;

    // 0x1805f39bb: mov ecx, r12d
    *(bytes<0>*)<sym> = t446;

    // 0x1805f39be: and ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t447;

    // 0x1805f39d3: and esi, r14d
    *(bytes<0>*)<sym> = t448;

    // 0x1805f39d6: and ebx, r14d
    *(bytes<0>*)<sym> = t448;

    // 0x1805f39e5: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1805f39eb: cmp esi, edx
    *(bytes<0>*)<sym> = v6621;

    // 0x1805f39f1: sub eax, edi
    *(bytes<0>*)<sym> = t449;

    // 0x1805f3a63: mov ecx, r13d
    *(bytes<0>*)<sym> = t450;

    // 0x1805f3a66: and ecx, edi
    *(bytes<0>*)<sym> = t451;

    // 0x1805f3a70: lea ecx, [rsi + rcx*2]
    *(bytes<0>*)<sym> = t452;

    // 0x1805f3a73: lea r9d, [rdi + r13]
    *(bytes<0>*)<sym> = t453;

    // 0x1805f3a77: and r9d, r14d
    *(bytes<0>*)<sym> = t454;

    // 0x1805f3a7a: neg ecx
    *(bytes<0>*)<sym> = t455;

    // 0x1805f3a7c: add ecx, r13d
    *(bytes<0>*)<sym> = t456;

    // 0x1805f3a7f: add ecx, 0x560875
    *(bytes<0>*)<sym> = t457;

    // 0x1805f3a85: and ecx, r14d
    *(bytes<0>*)<sym> = t458;

    // 0x1805f3a96: and esi, 0x15b5fc8
    *(bytes<0>*)<sym> = t459;

    // 0x1805f3a9e: cmp r9d, edi
    *(bytes<0>*)<sym> = t460;

    // 0x1805f3aa7: cmp ecx, r9d
    *(bytes<0>*)<sym> = t461;

    // 0x1805f3aad: add edx, ebp
    *(bytes<0>*)<sym> = t462;

    // 0x1805f3ab5: lea r12d, [rdx + r9]
    *(bytes<0>*)<sym> = t463;

    // 0x1805f3abc: and edi, r14d
    *(bytes<0>*)<sym> = t464;

    // 0x1805f3abf: sub r12d, esi
    *(bytes<0>*)<sym> = t465;

    // 0x1805f3ac2: sub r12d, ebx
    *(bytes<0>*)<sym> = t466;

    // 0x1805f3ac5: and r14d, r12d
    *(bytes<0>*)<sym> = t467;

    // 0x1805f3acf: shl eax, 0xe
    *(bytes<0>*)<sym> = t468;

    // 0x1805f3ad9: or r12d, eax
    *(bytes<0>*)<sym> = t469;

    // 0x1805f3ae0: and r13d, 0x240c
    *(bytes<0>*)<sym> = t470;

    // 0x1805f3ae9: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = t471;

    // 0x1805f3af2: and eax, ebp
    *(bytes<0>*)<sym> = t472;

    // 0x1805f3af6: cmp edi, r9d
    *(bytes<0>*)<sym> = t473;

    // 0x1805f3afc: or edx, eax
    *(bytes<0>*)<sym> = t474;

    // 0x1805f3b00: cmp r14d, edi
    *(bytes<0>*)<sym> = t475;

    // 0x1805f3b03: mov qword ptr [r15 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t476;
    *(uint8_t*)0x7fff001fef3e = t477;
    *(uint8_t*)0x7fff001fef3d = t478;
    *(uint8_t*)0x7fff001fef3c = t479;
    *(uint8_t*)0x7fff001fef3b = t480;
    *(uint8_t*)0x7fff001fef3a = t481;
    *(uint8_t*)0x7fff001fef39 = t482;
    *(uint64_t*)0x7fff001fef38 = v6479;

    // 0x1805f3b0d: mov qword ptr [r15 + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t483;
    *(uint8_t*)0x7fff001fef66 = t484;
    *(uint8_t*)0x7fff001fef65 = t485;
    *(uint8_t*)0x7fff001fef64 = t486;
    *(uint8_t*)0x7fff001fef63 = t487;
    *(uint8_t*)0x7fff001fef62 = t488;
    *(uint8_t*)0x7fff001fef61 = t489;
    *(uint64_t*)0x7fff001fef60 = v6391;

    // 0x1805f3b14: or esi, ebx
    *(bytes<0>*)<sym> = t490;

    // 0x1805f3b16: neg esi
    *(bytes<0>*)<sym> = t491;

    // 0x1805f3b1a: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t492;

    // 0x1805f3b24: and edi, ebx
    *(bytes<0>*)<sym> = t493;

    // 0x1805f3b26: or edi, eax
    *(bytes<0>*)<sym> = t494;

    // 0x1805f3b28: or edi, r13d
    *(bytes<0>*)<sym> = t495;

    // 0x1805f3b2b: add edx, r12d
    *(bytes<0>*)<sym> = t496;

    // 0x1805f3b2e: sub edx, edi
    *(bytes<0>*)<sym> = t497;

    // 0x1805f3b3d: add edx, 0x1206
    *(bytes<0>*)<sym> = t498;

    // 0x1805f3bc2: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t499;
    *(uint8_t*)0x7fff001fefb6 = t500;
    *(uint8_t*)0x7fff001fefb5 = t501;
    *(uint8_t*)0x7fff001fefb4 = t502;
    *(uint8_t*)0x7fff001fefb3 = t503;
    *(uint8_t*)0x7fff001fefb2 = t504;
    *(uint8_t*)0x7fff001fefb1 = t505;
    *(uint64_t*)0x7fff001fefb0 = v7398;

    // 0x1805f3c30: mov dword ptr [rsp + 0xc], r8d
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x1805f3c5d: lea esi, [rdi + r10]
    *(bytes<0>*)<sym> = t506;

    // 0x1805f3c61: mov eax, r13d
    *(bytes<0>*)<sym> = t507;

    // 0x1805f3c64: mov byte ptr [rsp + 4], r13b
    *(uint8_t*)0x7fff001fed24 = 0x0;

    // 0x1805f3c6c: mov esi, eax
    *(bytes<0>*)<sym> = t508;

    // 0x1805f3c7b: add edi, r14d
    *(bytes<0>*)<sym> = t509;

    // 0x1805f3c8d: mov eax, edi
    *(bytes<0>*)<sym> = t510;

    // 0x1805f3c91: mov edi, eax
    *(bytes<0>*)<sym> = t511;

    // 0x1805f3ca7: mov ecx, r9d
    *(bytes<0>*)<sym> = t512;

    // 0x1805f3cad: mov byte ptr [rsp + 3], cl
    *(uint8_t*)0x7fff001fed23 = 0x0;

    // 0x1805f3d0f: movzx ecx, r9b
    *(bytes<0>*)<sym> = t513;
    *(bytes<0>*)<sym> = t514;

    // 0x1805f3d16: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7824;

    // 0x1805f3d84: mov byte ptr [r8 + 0x19f], al
    *(uint8_t*)0x7fff001fefdf = 0xbe;

    // 0x1805f3d8b: mov dword ptr [r8 + 0x199], edx
    *(uint8_t*)0x7fff001fefdc = 0x7b;
    *(uint8_t*)0x7fff001fefdb = 0xf3;
    *(uint8_t*)0x7fff001fefda = 0xfc;
    *(uint8_t*)0x7fff001fefd9 = 0xf5;
    *(uint32_t*)0x7fff001fefd9 = 0x7bf3fcf5;

    // 0x1805f3d96: mov word ptr [r8 + 0x19d], dx
    *(uint8_t*)0x7fff001fefde = 0x54;
    *(uint8_t*)0x7fff001fefdd = 0x2c;
    *(uint16_t*)0x7fff001fefdd = 0x542c;

    // 0x1805f3dac: mov eax, r13d
    *(bytes<0>*)<sym> = t507;

    // 0x1805f3db2: mov edx, eax
    *(bytes<0>*)<sym> = t515;

    // 0x1805f3eba: mov byte ptr [r9 + 0x1a7], al
    *(uint8_t*)0x7fff001fefe7 = 0xb8;

    // 0x1805f3ec1: mov dword ptr [r9 + 0x1a1], edx
    *(uint8_t*)0x7fff001fefe4 = 0x64;
    *(uint8_t*)0x7fff001fefe3 = 0x31;
    *(uint8_t*)0x7fff001fefe2 = 0x31;
    *(uint8_t*)0x7fff001fefe1 = 0x84;
    *(uint32_t*)0x7fff001fefe1 = 0x64313184;

    // 0x1805f3ecc: mov word ptr [r9 + 0x1a5], dx
    *(uint8_t*)0x7fff001fefe6 = 0x4b;
    *(uint8_t*)0x7fff001fefe5 = 0x65;
    *(uint16_t*)0x7fff001fefe5 = 0x4b65;

    // 0x1805f3fcf: mov byte ptr [r12 + 0x1af], al
    *(uint8_t*)0x7fff001fefef = 0x4;

    // 0x1805f3fd7: mov dword ptr [r12 + 0x1a9], r8d
    *(uint8_t*)0x7fff001fefec = 0xb1;
    *(uint8_t*)0x7fff001fefeb = 0x76;
    *(uint8_t*)0x7fff001fefea = 0x65;
    *(uint8_t*)0x7fff001fefe9 = 0xe5;
    *(uint32_t*)0x7fff001fefe9 = 0xb17665e5;

    // 0x1805f3fe3: mov word ptr [r12 + 0x1ad], r8w
    *(uint8_t*)0x7fff001fefee = 0x73;
    *(uint8_t*)0x7fff001fefed = 0xa3;
    *(uint16_t*)0x7fff001fefed = 0x73a3;

    // 0x1805f4039: mov dword ptr [r12 + 0x1b1], r8d
    *(uint8_t*)0x7fff001feff4 = 0xeb;
    *(uint8_t*)0x7fff001feff3 = 0x6;
    *(uint8_t*)0x7fff001feff2 = 0x43;
    *(uint8_t*)0x7fff001feff1 = 0xa1;
    *(uint32_t*)0x7fff001feff1 = 0xeb0643a1;

    // 0x1805f4048: mov byte ptr [r12 + 0x1b7], al
    *(uint8_t*)0x7fff001feff7 = 0xf9;

    // 0x1805f4054: mov word ptr [r12 + 0x1b5], r8w
    *(uint8_t*)0x7fff001feff6 = 0xaf;
    *(uint8_t*)0x7fff001feff5 = 0x10;
    *(uint16_t*)0x7fff001feff5 = 0xaf10;

    // 0x1803d06fc: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x7;
    *(uint64_t*)0x7fff001fee38 = 0x1803d0701;

    // 0x1803d0709: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x7;
    *(uint64_t*)0x7fff001feff8 = 0x1803d070b;

    // 0x48195b5fc8560875: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t516;
    *(uint8_t*)0x48195b5fc8560875 = t516;

    // 0x48195b5fc8560877: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t517;
    *(uint8_t*)0x48195b5fc8560875 = t517;

    // 0x48195b5fc8560879: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t518;
    *(uint8_t*)0x48195b5fc8560875 = t518;

    // 0x48195b5fc856087b: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t519;
    *(uint8_t*)0x48195b5fc8560875 = t519;

    // 0x48195b5fc856087d: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t520;
    *(uint8_t*)0x48195b5fc8560875 = t520;

    // 0x48195b5fc856087f: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t521;
    *(uint8_t*)0x48195b5fc8560875 = t521;

    // 0x48195b5fc8560881: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t522;
    *(uint8_t*)0x48195b5fc8560875 = t522;

    // 0x48195b5fc8560883: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t523;
    *(uint8_t*)0x48195b5fc8560875 = t523;

    // 0x48195b5fc8560885: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t524;
    *(uint8_t*)0x48195b5fc8560875 = t524;

    // 0x48195b5fc8560887: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t525;
    *(uint8_t*)0x48195b5fc8560875 = t525;

    // 0x48195b5fc8560889: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t526;
    *(uint8_t*)0x48195b5fc8560875 = t526;

    // 0x48195b5fc856088b: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t527;
    *(uint8_t*)0x48195b5fc8560875 = t527;

    // 0x48195b5fc856088d: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t528;
    *(uint8_t*)0x48195b5fc8560875 = t528;

    // 0x48195b5fc856088f: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t529;
    *(uint8_t*)0x48195b5fc8560875 = t529;

    // 0x48195b5fc8560891: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t530;
    *(uint8_t*)0x48195b5fc8560875 = t530;

    // 0x48195b5fc8560893: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t531;
    *(uint8_t*)0x48195b5fc8560875 = t531;

    // 0x48195b5fc8560895: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t532;
    *(uint8_t*)0x48195b5fc8560875 = t532;

    // 0x48195b5fc8560897: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t533;
    *(uint8_t*)0x48195b5fc8560875 = t533;

    // 0x48195b5fc8560899: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t534;
    *(uint8_t*)0x48195b5fc8560875 = t534;

    // 0x48195b5fc856089b: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t535;
    *(uint8_t*)0x48195b5fc8560875 = t535;

    // 0x48195b5fc856089d: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t536;
    *(uint8_t*)0x48195b5fc8560875 = t536;

    // 0x48195b5fc856089f: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t537;
    *(uint8_t*)0x48195b5fc8560875 = t537;

    // 0x48195b5fc85608a1: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t538;
    *(uint8_t*)0x48195b5fc8560875 = t538;

    // 0x48195b5fc85608a3: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t539;
    *(uint8_t*)0x48195b5fc8560875 = t539;

    // 0x48195b5fc85608a5: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t540;
    *(uint8_t*)0x48195b5fc8560875 = t540;

    // 0x48195b5fc85608a7: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t541;
    *(uint8_t*)0x48195b5fc8560875 = t541;

    // 0x48195b5fc85608a9: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t542;
    *(uint8_t*)0x48195b5fc8560875 = t542;

    // 0x48195b5fc85608ab: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t543;
    *(uint8_t*)0x48195b5fc8560875 = t543;

    // 0x48195b5fc85608ad: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t544;
    *(uint8_t*)0x48195b5fc8560875 = t544;

    // 0x48195b5fc85608af: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t545;
    *(uint8_t*)0x48195b5fc8560875 = t545;

    // 0x48195b5fc85608b1: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t546;
    *(uint8_t*)0x48195b5fc8560875 = t546;

    // 0x48195b5fc85608b3: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t547;
    *(uint8_t*)0x48195b5fc8560875 = t547;

    // 0x48195b5fc85608b5: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t548;
    *(uint8_t*)0x48195b5fc8560875 = t548;

    // 0x48195b5fc85608b7: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t549;
    *(uint8_t*)0x48195b5fc8560875 = t549;

    // 0x48195b5fc85608b9: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t550;
    *(uint8_t*)0x48195b5fc8560875 = t550;

    // 0x48195b5fc85608bb: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t551;
    *(uint8_t*)0x48195b5fc8560875 = t551;

    // 0x48195b5fc85608bd: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t552;
    *(uint8_t*)0x48195b5fc8560875 = t552;

    // 0x48195b5fc85608bf: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t553;
    *(uint8_t*)0x48195b5fc8560875 = t553;

    // 0x48195b5fc85608c1: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t554;
    *(uint8_t*)0x48195b5fc8560875 = t554;

    // 0x48195b5fc85608c3: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t555;
    *(uint8_t*)0x48195b5fc8560875 = t555;

    // 0x48195b5fc85608c5: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t556;
    *(uint8_t*)0x48195b5fc8560875 = t556;

    // 0x48195b5fc85608c7: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t557;
    *(uint8_t*)0x48195b5fc8560875 = t557;

    // 0x48195b5fc85608c9: add byte ptr [rax], al
    *(uint8_t*)0x48195b5fc8560875 = t558;
    *(uint8_t*)0x48195b5fc8560875 = t558;
```
