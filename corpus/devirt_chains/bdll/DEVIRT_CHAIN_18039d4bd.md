# Devirtualized pseudocode — chain bdll_18039d4bd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039d4bd` |
| seed | `0xa83018ced008b9d5` |
| insns_emulated | `3659` |
| expected_insns | `1169` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc3980bd1812fa1c2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1151 |
| raw mem_writes | 6243 |
| stmts after lifting | 2774 |
| constant-only writes before fold | 1568 |
| constant-only writes after fold  | 1568 |
| byte-stores coalesced | 163 |
| stmts killed by DCE | 936 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.69 |

## Final register state (meta.final_regs)

```
   rax = 0x8a36a70b037c7729
   rcx = 0x7be53cc10886e26e
   rdx = 0x0
   r12 = 0x17eac164d068cb46
   r13 = 0x0
   rsp = 0x7fff001fef58
   rip = 0xc3980bd1812fa1c4
```

## CSE common sub-expressions

```
    t1 = (v2941 - v2844)
    t2 = (v3569 * v3571)
    t3 = (v3573 + v2939)
    t4 = (v3643 * v3571)
    t5 = (v4916 * v3072)
    t6 = (v4924 ^ v4922)
    t7 = (v4928 * v4922)
    t8 = (v4939 >> 0x3c)
    t9 = (v4948 >> 0x20)
   t10 = (v4950 >> (zext<64>(extract<7:0>(v4941)) & 0x3f))
   t11 = (v4957 ^ v4935)
   t12 = (v4998 ^ v4996)
   t13 = (v5000 * v4996)
   t14 = (v5011 >> 0x3c)
   t15 = (v5020 >> 0x20)
   t16 = (v5022 >> (zext<64>(extract<7:0>(v5013)) & 0x3f))
   t17 = (v5029 ^ v5007)
   t18 = (v5036 * v4996)
   t19 = (v4989 * v4922)
   t20 = (v5043 ^ v5047)
   t21 = (v5060 ^ v5058)
   t22 = (v5073 * v5058)
   t23 = (v5084 >> 0x3c)
   t24 = (v5093 >> 0x20)
   t25 = (v5095 >> (zext<64>(extract<7:0>(v5086)) & 0x3f))
   t26 = (v5109 ^ v5051)
   t27 = (v5102 ^ v5080)
   t28 = (v5118 * v5058)
   t29 = (v5125 ^ v5047)
   t30 = (v5136 ^ v5129)
   t31 = (v5138 | v5111)
   t32 = (v5154 ^ v5152)
   t33 = (v5156 * v5152)
   t34 = (v5167 >> 0x3c)
   t35 = (v5176 >> 0x20)
   t36 = (v5178 >> (zext<64>(extract<7:0>(v5169)) & 0x3f))
   t37 = (v5185 ^ v5163)
   t38 = (v5192 * v5152)
   t39 = (v5199 ^ v5047)
   t40 = (v5210 ^ v5203)
   t41 = (v5212 | v5145)
   t42 = concat(extract<63:8>(v5047), ((v5234 == 1) ? 0x1 : 0x0))
   t43 = concat(extract<63:8>(v5169), 0x1a)
   t44 = concat(0xd72232, ((v5234 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v5867)
   t46 = (v6383 ^ v6379)
   t47 = (v6385 * v6379)
   t48 = (v6396 >> 0x3c)
   t49 = (v6405 >> 0x20)
   t50 = (v6407 >> (zext<64>(extract<7:0>(v6398)) & 0x3f))
   t51 = (v6414 ^ v6392)
   t52 = (v6428 ^ v6430)
   t53 = (v6432 * v6430)
   t54 = (v6443 >> 0x3c)
   t55 = (v6452 >> 0x20)
   t56 = (v6454 >> (zext<64>(extract<7:0>(v6445)) & 0x3f))
   t57 = (v6421 * v6379)
   t58 = (v6461 ^ v6439)
   t59 = (v6472 * v6430)
   t60 = (v6479 ^ v6468)
   t61 = (v6492 ^ v6490)
   t62 = (v6496 * v6490)
   t63 = (v6507 >> 0x3c)
   t64 = (v6516 >> 0x20)
   t65 = (v6518 >> (zext<64>(extract<7:0>(v6509)) & 0x3f))
   t66 = (v6532 ^ v6483)
   t67 = (v6525 ^ v6503)
   t68 = (v6541 * v6490)
   t69 = (v6548 ^ v6468)
   t70 = (v6559 ^ v6552)
   t71 = (v6561 | v6534)
   t72 = (v6577 ^ v6575)
   t73 = (v6581 * v6575)
   t74 = (v6592 >> 0x3c)
   t75 = (v6601 >> 0x20)
   t76 = (v6603 >> (zext<64>(extract<7:0>(v6594)) & 0x3f))
   t77 = (v6610 ^ v6588)
   t78 = (v6617 * v6575)
   t79 = (v6624 ^ v6468)
   t80 = (v6635 ^ v6628)
   t81 = (v6637 | v6568)
   t82 = concat(0x0, ((v6686 == 1) ? 0x1 : 0x0))
   t83 = (v6723 ^ v6721)
   t84 = (v6725 * v6721)
   t85 = (v6736 >> 0x3c)
   t86 = (v6745 >> 0x20)
   t87 = (v6747 >> (zext<64>(extract<7:0>(v6738)) & 0x3f))
   t88 = (v6754 ^ v6732)
   t89 = (v6785 * v6721)
   t90 = (v6792 ^ v6468)
   t91 = (v6858 + v6850)
   t92 = (v6927 & v6923)
   t93 = (v6925 >> 0x13)
   t94 = (v6936 & v6923)
   t95 = (v6929 + (v6929 * 0x4))
   t96 = (v6943 + (v6943 * 0x4))
   t97 = (v6952 << 0x13)
   t98 = (v6954 + v6950)
   t99 = zext<?>(v6980)
  t100 = (v6983 * v6981)
  t101 = (v6989 * v6981)
  t102 = (v7006 + v3072)
  t103 = (v7008 + v6999)
  t104 = (v6991 + v7051)
  t105 = (v7076 >> 0x37)
  t106 = (v6991 - v7055)
  t107 = (v7078 + v7094)
  t108 = (v7053 - v7055)
  t109 = (v7130 * v7051)
  t110 = (v7132 + v7094)
  t111 = (v7055 + v6985)
  t112 = (v7238 & v7234)
  t113 = (0x1 + v7236)
  t114 = (v7247 & v7234)
  t115 = (v7226 ^ v3098)
  t116 = (v7274 - v7256)
  t117 = (v7236 >> 0x27)
  t118 = zext<?>(v7313)
  t119 = (v7314 << 0x27)
  t120 = (v7339 | v7249)
  t121 = (v7353 * v7346)
  t122 = (v7370 - v7290)
  t123 = (v7372 + v7361)
  t124 = (v7355 - v7290)
  t125 = (v7408 + v7400)
  t126 = (v7418 - v7290)
  t127 = (v7505 * v7507)
  t128 = concat(extract<63:8>(v7400), 0x6)
  t129 = concat(extract<63:8>(v7400), 0xc0)
  t130 = (v7579 & 0xffffffffffffff00)
  t131 = (v7588 | v7581)
  t132 = (v7597 * v7590)
  t133 = zext<?>(v7629)
  t134 = (v7671 * v7507)
  t135 = (v7908 ^ v3098)
  t136 = (v7923 - v7916)
  t137 = concat(extract<63:8>(v7992), 0x1)
  t138 = (v8093 * v3033)
  t139 = (v8095 - v7916)
  t140 = (v7916 + v8089)
  t141 = (v8099 - v8089)
  t142 = (v8148 - v8150)
  t143 = zext<?>(v8220)
  t144 = zext<?>(v8223)
  t145 = zext<?>(v8231)
  t146 = zext<?>(v8240)
  t147 = zext<?>(v8248)
  t148 = zext<?>(v8251)
  t149 = zext<?>(v8254)
  t150 = (v8263 * v8255)
  t151 = (v8269 * v8255)
  t152 = (v8265 - v8275)
  t153 = (v8271 - v8275)
  t154 = (v8439 + v8431)
  t155 = (v8905 * v8892)
  t156 = (v8911 >> 0x20)
  t157 = (v8920 >> 0x3c)
  t158 = (v8929 >> (zext<64>(extract<7:0>(v8922)) & 0x3f))
  t159 = (v8931 ^ v8907)
  t160 = (v8949 * v8892)
  t161 = (v8956 ^ v8960)
  t162 = (v8913 >> (zext<64>(extract<7:0>(v8922)) & 0x3f))
  t163 = (v8969 ^ v8907)
  t164 = (v8976 * v8892)
  t165 = (v8983 ^ v8960)
  t166 = (v8994 * v8987)
  t167 = (v9000 ^ v8960)
  t168 = (v9002 ^ v8996)
  t169 = (v9027 * v8987)
  t170 = (v9033 ^ v8960)
  t171 = (v9035 ^ v9029)
  t172 = (v9049 * v8987)
  t173 = (v9055 ^ v9051)
  t174 = (v9064 * v8987)
  t175 = (v9070 ^ v8960)
  t176 = (v9072 ^ v9066)
  t177 = (v9097 * v8962)
  t178 = (v9103 - v9099)
  t179 = (v9124 * v8962)
  t180 = (v9130 - v9126)
  t181 = (v9151 * v8962)
  t182 = (v9157 - v9153)
  t183 = (v9178 * v8962)
  t184 = (v9184 - v9180)
  t185 = (v9194 - v9153)
  t186 = extract<63:56>(v2059)
  t187 = extract<55:48>(v2059)
  t188 = extract<47:40>(v2059)
  t189 = extract<39:32>(v2059)
  t190 = extract<31:24>(v2059)
  t191 = extract<23:16>(v2059)
  t192 = extract<15:8>(v2059)
  t193 = extract<63:56>(v2050)
  t194 = extract<55:48>(v2050)
  t195 = extract<47:40>(v2050)
  t196 = extract<39:32>(v2050)
  t197 = extract<31:24>(v2050)
  t198 = extract<23:16>(v2050)
  t199 = extract<15:8>(v2050)
  t200 = extract<63:56>(v2056)
  t201 = extract<55:48>(v2056)
  t202 = extract<47:40>(v2056)
  t203 = extract<39:32>(v2056)
  t204 = extract<31:24>(v2056)
  t205 = extract<23:16>(v2056)
  t206 = extract<15:8>(v2056)
  t207 = extract<63:56>(v2048)
  t208 = extract<55:48>(v2048)
  t209 = extract<47:40>(v2048)
  t210 = extract<39:32>(v2048)
  t211 = extract<31:24>(v2048)
  t212 = extract<23:16>(v2048)
  t213 = extract<15:8>(v2048)
  t214 = extract<63:56>(v2049)
  t215 = extract<55:48>(v2049)
  t216 = extract<47:40>(v2049)
  t217 = extract<39:32>(v2049)
  t218 = extract<31:24>(v2049)
  t219 = extract<23:16>(v2049)
  t220 = extract<15:8>(v2049)
  t221 = extract<63:56>(v2055)
  t222 = extract<55:48>(v2055)
  t223 = extract<47:40>(v2055)
  t224 = extract<39:32>(v2055)
  t225 = extract<31:24>(v2055)
  t226 = extract<23:16>(v2055)
  t227 = extract<15:8>(v2055)
  t228 = extract<63:56>(v2054)
  t229 = extract<55:48>(v2054)
  t230 = extract<47:40>(v2054)
  t231 = extract<39:32>(v2054)
  t232 = extract<31:24>(v2054)
  t233 = extract<23:16>(v2054)
  t234 = extract<15:8>(v2054)
  t235 = extract<63:56>(v2051)
  t236 = extract<55:48>(v2051)
  t237 = extract<47:40>(v2051)
  t238 = extract<39:32>(v2051)
  t239 = extract<31:24>(v2051)
  t240 = extract<23:16>(v2051)
  t241 = extract<15:8>(v2051)
  t242 = extract<63:56>(v2247)
  t243 = extract<55:48>(v2247)
  t244 = extract<47:40>(v2247)
  t245 = extract<39:32>(v2247)
  t246 = extract<31:24>(v2247)
  t247 = extract<23:16>(v2247)
  t248 = extract<15:8>(v2247)
  t249 = extract<63:56>(v2058)
  t250 = extract<55:48>(v2058)
  t251 = extract<47:40>(v2058)
  t252 = extract<39:32>(v2058)
  t253 = extract<31:24>(v2058)
  t254 = extract<23:16>(v2058)
  t255 = extract<15:8>(v2058)
  t256 = extract<63:56>(v2053)
  t257 = extract<55:48>(v2053)
  t258 = extract<47:40>(v2053)
  t259 = extract<39:32>(v2053)
  t260 = extract<31:24>(v2053)
  t261 = extract<23:16>(v2053)
  t262 = extract<15:8>(v2053)
  t263 = extract<63:56>(v2057)
  t264 = extract<55:48>(v2057)
  t265 = extract<47:40>(v2057)
  t266 = extract<39:32>(v2057)
  t267 = extract<31:24>(v2057)
  t268 = extract<23:16>(v2057)
  t269 = extract<15:8>(v2057)
  t270 = extract<63:56>(v2805)
  t271 = extract<55:48>(v2805)
  t272 = extract<47:40>(v2805)
  t273 = extract<39:32>(v2805)
  t274 = extract<31:24>(v2805)
  t275 = extract<23:16>(v2805)
  t276 = extract<15:8>(v2805)
  t277 = extract<63:56>(v2818)
  t278 = extract<55:48>(v2818)
  t279 = extract<47:40>(v2818)
  t280 = extract<39:32>(v2818)
  t281 = extract<31:24>(v2818)
  t282 = extract<23:16>(v2818)
  t283 = extract<15:8>(v2818)
  t284 = extract<63:56>(v2844)
  t285 = extract<55:48>(v2844)
  t286 = extract<47:40>(v2844)
  t287 = extract<39:32>(v2844)
  t288 = extract<31:24>(v2844)
  t289 = extract<23:16>(v2844)
  t290 = extract<15:8>(v2844)
  t291 = extract<63:56>(v2968)
  t292 = extract<55:48>(v2968)
  t293 = extract<47:40>(v2968)
  t294 = extract<39:32>(v2968)
  t295 = extract<31:24>(v2968)
  t296 = extract<23:16>(v2968)
  t297 = extract<15:8>(v2968)
  t298 = extract<63:56>(v2981)
  t299 = extract<55:48>(v2981)
  t300 = extract<47:40>(v2981)
  t301 = extract<39:32>(v2981)
  t302 = extract<31:24>(v2981)
  t303 = extract<23:16>(v2981)
  t304 = extract<15:8>(v2981)
  t305 = extract<63:56>(v2994)
  t306 = extract<55:48>(v2994)
  t307 = extract<47:40>(v2994)
  t308 = extract<39:32>(v2994)
  t309 = extract<31:24>(v2994)
  t310 = extract<23:16>(v2994)
  t311 = extract<15:8>(v2994)
  t312 = extract<63:56>(v3007)
  t313 = extract<55:48>(v3007)
  t314 = extract<47:40>(v3007)
  t315 = extract<39:32>(v3007)
  t316 = extract<31:24>(v3007)
  t317 = extract<23:16>(v3007)
  t318 = extract<15:8>(v3007)
  t319 = extract<63:56>(v3033)
  t320 = extract<55:48>(v3033)
  t321 = extract<47:40>(v3033)
  t322 = extract<39:32>(v3033)
  t323 = extract<31:24>(v3033)
  t324 = extract<23:16>(v3033)
  t325 = extract<15:8>(v3033)
  t326 = extract<63:56>(v3059)
  t327 = extract<55:48>(v3059)
  t328 = extract<47:40>(v3059)
  t329 = extract<39:32>(v3059)
  t330 = extract<31:24>(v3059)
  t331 = extract<23:16>(v3059)
  t332 = extract<15:8>(v3059)
  t333 = extract<63:56>(v3072)
  t334 = extract<55:48>(v3072)
  t335 = extract<47:40>(v3072)
  t336 = extract<39:32>(v3072)
  t337 = extract<31:24>(v3072)
  t338 = extract<23:16>(v3072)
  t339 = extract<15:8>(v3072)
  t340 = extract<63:56>(v3098)
  t341 = extract<55:48>(v3098)
  t342 = extract<47:40>(v3098)
  t343 = extract<39:32>(v3098)
  t344 = extract<31:24>(v3098)
  t345 = extract<23:16>(v3098)
  t346 = extract<15:8>(v3098)
  t347 = extract<63:56>(v3645)
  t348 = extract<55:48>(v3645)
  t349 = extract<47:40>(v3645)
  t350 = extract<39:32>(v3645)
  t351 = extract<31:24>(v3645)
  t352 = extract<23:16>(v3645)
  t353 = extract<15:8>(v3645)
  t354 = extract<63:56>(v3677)
  t355 = extract<55:48>(v3677)
  t356 = extract<47:40>(v3677)
  t357 = extract<39:32>(v3677)
  t358 = extract<31:24>(v3677)
  t359 = extract<23:16>(v3677)
  t360 = extract<15:8>(v3677)
  t361 = extract<63:56>(v3721)
  t362 = extract<55:48>(v3721)
  t363 = extract<47:40>(v3721)
  t364 = extract<39:32>(v3721)
  t365 = extract<31:24>(v3721)
  t366 = extract<23:16>(v3721)
  t367 = extract<15:8>(v3721)
  t368 = extract<63:56>(v3767)
  t369 = extract<55:48>(v3767)
  t370 = extract<47:40>(v3767)
  t371 = extract<39:32>(v3767)
  t372 = extract<31:24>(v3767)
  t373 = extract<23:16>(v3767)
  t374 = extract<15:8>(v3767)
  t375 = extract<63:56>(v3855)
  t376 = extract<55:48>(v3855)
  t377 = extract<47:40>(v3855)
  t378 = extract<39:32>(v3855)
  t379 = extract<31:24>(v3855)
  t380 = extract<23:16>(v3855)
  t381 = extract<15:8>(v3855)
  t382 = extract<63:56>(v3899)
  t383 = extract<55:48>(v3899)
  t384 = extract<47:40>(v3899)
  t385 = extract<39:32>(v3899)
  t386 = extract<31:24>(v3899)
  t387 = extract<23:16>(v3899)
  t388 = extract<15:8>(v3899)
  t389 = extract<63:56>(v4926)
  t390 = extract<55:48>(v4926)
  t391 = extract<47:40>(v4926)
  t392 = extract<39:32>(v4926)
  t393 = extract<31:24>(v4926)
  t394 = extract<23:16>(v4926)
  t395 = extract<15:8>(v4926)
  t396 = extract<63:56>(v5238)
  t397 = extract<55:48>(v5238)
  t398 = extract<47:40>(v5238)
  t399 = extract<39:32>(v5238)
  t400 = extract<31:24>(v5238)
  t401 = extract<23:16>(v5238)
  t402 = extract<15:8>(v5238)
  t403 = extract<63:56>(v5253)
  t404 = extract<55:48>(v5253)
  t405 = extract<47:40>(v5253)
  t406 = extract<39:32>(v5253)
  t407 = extract<31:24>(v5253)
  t408 = extract<23:16>(v5253)
  t409 = extract<15:8>(v5253)
  t410 = extract<63:56>(v5289)
  t411 = extract<55:48>(v5289)
  t412 = extract<47:40>(v5289)
  t413 = extract<39:32>(v5289)
  t414 = extract<31:24>(v5289)
  t415 = extract<23:16>(v5289)
  t416 = extract<15:8>(v5289)
  t417 = extract<63:56>(v5302)
  t418 = extract<55:48>(v5302)
  t419 = extract<47:40>(v5302)
  t420 = extract<39:32>(v5302)
  t421 = extract<31:24>(v5302)
  t422 = extract<23:16>(v5302)
  t423 = extract<15:8>(v5302)
  t424 = ((v5234 == 1) ? 0x1 : 0x0)
  t425 = zext<?>(v5866)
  t426 = extract<63:56>(v6796)
  t427 = extract<55:48>(v6796)
  t428 = extract<47:40>(v6796)
  t429 = extract<39:32>(v6796)
  t430 = extract<31:24>(v6796)
  t431 = extract<23:16>(v6796)
  t432 = extract<15:8>(v6796)
  t433 = extract<63:56>(v6961)
  t434 = extract<55:48>(v6961)
  t435 = extract<47:40>(v6961)
  t436 = extract<39:32>(v6961)
  t437 = extract<31:24>(v6961)
  t438 = extract<23:16>(v6961)
  t439 = extract<15:8>(v6961)
  t440 = extract<31:0>(v6961)
  t441 = extract<63:56>(v7256)
  t442 = extract<55:48>(v7256)
  t443 = extract<47:40>(v7256)
  t444 = extract<39:32>(v7256)
  t445 = extract<31:24>(v7256)
  t446 = extract<23:16>(v7256)
  t447 = extract<15:8>(v7256)
  t448 = (v7249 - v7240)
  t449 = (extract<31:0>(v7298) + zext<?>(v7307))
  t450 = extract<63:56>(v7486)
  t451 = extract<55:48>(v7486)
  t452 = extract<47:40>(v7486)
  t453 = extract<39:32>(v7486)
  t454 = extract<31:24>(v7486)
  t455 = extract<23:16>(v7486)
  t456 = extract<15:8>(v7486)
  t457 = extract<63:56>(v7509)
  t458 = extract<55:48>(v7509)
  t459 = extract<47:40>(v7509)
  t460 = extract<39:32>(v7509)
  t461 = extract<31:24>(v7509)
  t462 = extract<23:16>(v7509)
  t463 = extract<15:8>(v7509)
  t464 = (extract<31:0>(v7016) & 0x8f012c4f)
  t465 = extract<63:56>(v7205)
  t466 = extract<55:48>(v7205)
  t467 = extract<47:40>(v7205)
  t468 = extract<39:32>(v7205)
  t469 = extract<31:24>(v7205)
  t470 = extract<23:16>(v7205)
  t471 = extract<15:8>(v7205)
  t472 = extract<63:56>(v7992)
  t473 = extract<55:48>(v7992)
  t474 = extract<47:40>(v7992)
  t475 = extract<39:32>(v7992)
  t476 = extract<31:24>(v7992)
  t477 = extract<23:16>(v7992)
  t478 = extract<15:8>(v7992)
  t479 = extract<63:56>(v8129)
  t480 = extract<55:48>(v8129)
  t481 = extract<47:40>(v8129)
  t482 = extract<39:32>(v8129)
  t483 = extract<31:24>(v8129)
  t484 = extract<23:16>(v8129)
  t485 = extract<15:8>(v8129)
  t486 = extract<63:56>(v8164)
  t487 = extract<55:48>(v8164)
  t488 = extract<47:40>(v8164)
  t489 = extract<39:32>(v8164)
  t490 = extract<31:24>(v8164)
  t491 = extract<23:16>(v8164)
  t492 = extract<15:8>(v8164)
  t493 = extract<31:0>(v8218)
  t494 = (v8220 & 0x7ffff)
  t495 = (v8223 + v8223)
  t496 = (extract<31:0>(v8218) & 0xfff80000)
  t497 = extract<31:0>((v8232 + (v8241 * 0x2)))
  t498 = zext<?>(v7525)
  t499 = (v8248 + v8251)
  t500 = extract<63:56>(v8339)
  t501 = extract<55:48>(v8339)
  t502 = extract<47:40>(v8339)
  t503 = extract<39:32>(v8339)
  t504 = extract<31:24>(v8339)
  t505 = extract<23:16>(v8339)
  t506 = extract<15:8>(v8339)
  t507 = extract<63:56>(v8736)
  t508 = extract<55:48>(v8736)
  t509 = extract<47:40>(v8736)
  t510 = extract<39:32>(v8736)
  t511 = extract<31:24>(v8736)
  t512 = extract<23:16>(v8736)
  t513 = extract<15:8>(v8736)
  t514 = extract<63:56>(v8756)
  t515 = extract<55:48>(v8756)
  t516 = extract<47:40>(v8756)
  t517 = extract<39:32>(v8756)
  t518 = extract<31:24>(v8756)
  t519 = extract<23:16>(v8756)
  t520 = extract<15:8>(v8756)
  t521 = extract<63:56>(v8752)
  t522 = extract<55:48>(v8752)
  t523 = extract<47:40>(v8752)
  t524 = extract<39:32>(v8752)
  t525 = extract<31:24>(v8752)
  t526 = extract<23:16>(v8752)
  t527 = extract<15:8>(v8752)
  t528 = extract<63:56>(v8710)
  t529 = extract<55:48>(v8710)
  t530 = extract<47:40>(v8710)
  t531 = extract<39:32>(v8710)
  t532 = extract<31:24>(v8710)
  t533 = extract<23:16>(v8710)
  t534 = extract<15:8>(v8710)
  t535 = extract<63:56>(v8766)
  t536 = extract<55:48>(v8766)
  t537 = extract<47:40>(v8766)
  t538 = extract<39:32>(v8766)
  t539 = extract<31:24>(v8766)
  t540 = extract<23:16>(v8766)
  t541 = extract<15:8>(v8766)
  t542 = extract<63:56>(v8744)
  t543 = extract<55:48>(v8744)
  t544 = extract<47:40>(v8744)
  t545 = extract<39:32>(v8744)
  t546 = extract<31:24>(v8744)
  t547 = extract<23:16>(v8744)
  t548 = extract<15:8>(v8744)
  t549 = extract<63:56>(v8724)
  t550 = extract<55:48>(v8724)
  t551 = extract<47:40>(v8724)
  t552 = extract<39:32>(v8724)
  t553 = extract<31:24>(v8724)
  t554 = extract<23:16>(v8724)
  t555 = extract<15:8>(v8724)
  t556 = extract<63:56>(v9009)
  t557 = extract<55:48>(v9009)
  t558 = extract<47:40>(v9009)
  t559 = extract<39:32>(v9009)
  t560 = extract<31:24>(v9009)
  t561 = extract<23:16>(v9009)
  t562 = extract<15:8>(v9009)
  t563 = extract<63:56>(v9079)
  t564 = extract<55:48>(v9079)
  t565 = extract<47:40>(v9079)
  t566 = extract<39:32>(v9079)
  t567 = extract<31:24>(v9079)
  t568 = extract<23:16>(v9079)
  t569 = extract<15:8>(v9079)
  t570 = extract<63:56>(v9105)
  t571 = extract<55:48>(v9105)
  t572 = extract<47:40>(v9105)
  t573 = extract<39:32>(v9105)
  t574 = extract<31:24>(v9105)
  t575 = extract<23:16>(v9105)
  t576 = extract<15:8>(v9105)
  t577 = extract<63:56>(v9132)
  t578 = extract<55:48>(v9132)
  t579 = extract<47:40>(v9132)
  t580 = extract<39:32>(v9132)
  t581 = extract<31:24>(v9132)
  t582 = extract<23:16>(v9132)
  t583 = extract<15:8>(v9132)
  t584 = extract<63:56>(v9159)
  t585 = extract<55:48>(v9159)
  t586 = extract<47:40>(v9159)
  t587 = extract<39:32>(v9159)
  t588 = extract<31:24>(v9159)
  t589 = extract<23:16>(v9159)
  t590 = extract<15:8>(v9159)
  t591 = extract<7:0>(v8962)
  t592 = (0x2 * extract<7:0>(v8962))
  t593 = (0x3 * extract<7:0>(v8962))
  t594 = (0x4 * extract<7:0>(v8962))
  t595 = (0x5 * extract<7:0>(v8962))
  t596 = (0x6 * extract<7:0>(v8962))
  t597 = (0x7 * extract<7:0>(v8962))
  t598 = (0x8 * extract<7:0>(v8962))
  t599 = (0x9 * extract<7:0>(v8962))
  t600 = (0xa * extract<7:0>(v8962))
  t601 = (0xb * extract<7:0>(v8962))
  t602 = (0xc * extract<7:0>(v8962))
  t603 = (0xd * extract<7:0>(v8962))
  t604 = (0xe * extract<7:0>(v8962))
  t605 = (0xf * extract<7:0>(v8962))
  t606 = (0x10 * extract<7:0>(v8962))
  t607 = (0x11 * extract<7:0>(v8962))
  t608 = (0x12 * extract<7:0>(v8962))
  t609 = (0x13 * extract<7:0>(v8962))
  t610 = (0x14 * extract<7:0>(v8962))
  t611 = (0x15 * extract<7:0>(v8962))
  t612 = (0x16 * extract<7:0>(v8962))
  t613 = (0x17 * extract<7:0>(v8962))
  t614 = (0x18 * extract<7:0>(v8962))
  t615 = (0x19 * extract<7:0>(v8962))
  t616 = (0x1a * extract<7:0>(v8962))
  t617 = (0x1b * extract<7:0>(v8962))
  t618 = (0x1c * extract<7:0>(v8962))
  t619 = (0x1d * extract<7:0>(v8962))
  t620 = (0x1e * extract<7:0>(v8962))
  t621 = (0x1f * extract<7:0>(v8962))
  t622 = (0x20 * extract<7:0>(v8962))
  t623 = (0x21 * extract<7:0>(v8962))
  t624 = (0x22 * extract<7:0>(v8962))
  t625 = (0x23 * extract<7:0>(v8962))
  t626 = (0x24 * extract<7:0>(v8962))
  t627 = (0x25 * extract<7:0>(v8962))
  t628 = (0x26 * extract<7:0>(v8962))
  t629 = (0x27 * extract<7:0>(v8962))
  t630 = (0x28 * extract<7:0>(v8962))
  t631 = (0x29 * extract<7:0>(v8962))
  t632 = (0x2a * extract<7:0>(v8962))
  t633 = (0x2b * extract<7:0>(v8962))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180c5c057: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1800547ca: mov rbp, rsp
    rbp = v2770;

    // 0x1800547d4: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1800547df: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1800547e8: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1800547f4: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180054800: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x180054811: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x18005488c: mov rsi, rcx
    rsi = v2939;

    // 0x180054896: sub rsi, r8
    rsi = t1;

    // 0x18005489d: mov rdx, rax
    rdx = v2937;

    // 0x1800548a0: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1800548a9: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1800548b8: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1800548c7: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1800548d3: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1800548df: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1800548fd: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180054909: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180054915: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180054924: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180054946: mov r9, rax
    r9 = v3111;

    // 0x180054968: mov r14, r12
    r14 = v3179;

    // 0x18005496f: or r15, r14
    r15 = v3126;

    // 0x180054972: mov r14, rax
    r14 = v3111;

    // 0x1800549a5: or r15, r13
    r15 = v3257;

    // 0x1800549a8: mov r12, rcx
    r12 = v2939;

    // 0x1800549dc: or r15, r9
    r15 = v3311;

    // 0x1800549f0: or r15, r14
    r15 = v3380;

    // 0x1800549f3: mov r9, rcx
    r9 = v2939;

    // 0x180054a10: mov r10, rax
    r10 = v3419;

    // 0x180054a13: mov r13, rax
    r13 = v3419;

    // 0x180054a2e: or r9, r10
    r9 = v3432;

    // 0x180054a31: mov r10, rax
    r10 = v3419;

    // 0x180054a46: or r9, r10
    r9 = v3521;

    // 0x180054a49: mov rsi, rcx
    rsi = v2939;

    // 0x180054a68: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2968;

    // 0x180054a6c: imul rsi, rdx
    rsi = t2;

    // 0x180054a70: add rsi, rcx
    rsi = t3;

    // 0x180054a73: mov r10, rcx
    r10 = v2939;

    // 0x180054a80: imul r8, rsi
    r8 = v3577;

    // 0x180054a8e: mov rcx, r11
    rcx = v2848;

    // 0x180054a94: mov r11, qword ptr [rbp - 0x60]
    r11 = v3020;

    // 0x180054a98: mov rsi, r11
    rsi = v3613;

    // 0x180054ab8: imul rax, rdx
    rax = t4;

    // 0x180054ad0: mov rax, qword ptr [rbp - 0xd8]
    rax = v2994;

    // 0x180054afc: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3007;

    // 0x180054b11: mov r9, rcx
    r9 = v3604;

    // 0x180054b28: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3072;

    // 0x180054b51: mov rax, qword ptr [rbp - 0xe8]
    rax = v3046;

    // 0x180054b7d: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3059;

    // 0x180054ba6: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2805;

    // 0x180054bae: mov r8, r10
    r8 = v3585;

    // 0x180054bce: mov rbx, rcx
    rbx = v3933;

    // 0x180054bee: mov r14, rcx
    r14 = v3962;

    // 0x180054c0e: mov r12, rcx
    r12 = v3991;

    // 0x180054c90: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2831;

    // 0x180054caa: mov r8, rax
    r8 = v4133;

    // 0x180054d24: mov r14, r9
    r14 = v3743;

    // 0x180054dab: mov r11, rax
    r11 = v4436;

    // 0x180054dcc: mov r12, r13
    r12 = v3441;

    // 0x180054dcf: xor r12, rbx
    r12 = v4466;

    // 0x180054dd6: mov rcx, r12
    rcx = v4477;

    // 0x180054ddd: mov r9, r12
    r9 = v4477;

    // 0x180054e0c: mov r12, r13
    r12 = v3441;

    // 0x180054e0f: mov rdi, r13
    rdi = v3441;

    // 0x180054e12: xor r12, rbx
    r12 = v4538;

    // 0x180054e19: mov rcx, r12
    rcx = v4551;

    // 0x180054e20: mov rsi, r12
    rsi = v4551;

    // 0x180054e3e: mov rax, rdi
    rax = v4542;

    // 0x180054e41: xor rax, r13
    rax = v4598;

    // 0x180054e48: mov rcx, rax
    rcx = v4609;

    // 0x180054e4f: mov r12, rax
    r12 = v4609;

    // 0x180054e7a: mov r9, rdi
    r9 = v4542;

    // 0x180054e84: xor r9, rax
    r9 = v4666;

    // 0x180054e8b: mov rcx, r9
    rcx = v4688;

    // 0x180054e92: mov r13, r9
    r13 = v4688;

    // 0x180054ec0: mov r9, qword ptr [rbp - 0x30]
    r9 = v2895;

    // 0x180054eee: mov r12, rdi
    r12 = v4542;

    // 0x180054ef1: xor r12, rax
    r12 = v4801;

    // 0x180054ef8: mov rcx, r12
    rcx = v4812;

    // 0x180054eff: mov r13, r12
    r13 = v4812;

    // 0x180054f36: mov rax, qword ptr [rbp - 0x20]
    rax = v2966;

    // 0x180054f49: sub r13, rbx
    r13 = v4906;

    // 0x180054f56: imul rcx, qword ptr [rbp - 0x68]
    rcx = t5;

    // 0x180054f65: mov rax, rcx
    rax = v4918;

    // 0x180054f68: mov rdi, rcx
    rdi = v4918;

    // 0x180054f6b: xor rax, r8
    rax = t6;

    // 0x180054f6e: imul rax, r8
    rax = t7;

    // 0x180054f72: mov rcx, rax
    rcx = v4935;

    // 0x180054f75: shr rcx, 0x3c
    rcx = t8;

    // 0x180054f79: mov r12, rax
    r12 = v4935;

    // 0x180054f7c: shr r12, 0x20
    r12 = t9;

    // 0x180054f80: shr r12, cl
    r12 = t10;

    // 0x180054f8f: add r13, rbx
    r13 = v4891;

    // 0x180054f92: xor r12, rax
    r12 = t11;

    // 0x180054f9f: mov rbx, rdi
    rbx = v4926;

    // 0x180054fa2: xor rbx, rax
    rbx = t12;

    // 0x180054fa5: imul rbx, rax
    rbx = t13;

    // 0x180054fa9: mov rcx, rbx
    rcx = v5007;

    // 0x180054fac: shr rcx, 0x3c
    rcx = t14;

    // 0x180054fb0: mov rsi, rbx
    rsi = v5007;

    // 0x180054fb3: shr rsi, 0x20
    rsi = t15;

    // 0x180054fb7: shr rsi, cl
    rsi = t16;

    // 0x180054fba: xor rsi, rbx
    rsi = t17;

    // 0x180054fbd: imul rsi, rax
    rsi = t18;

    // 0x180054fc1: imul r12, r8
    r12 = t19;

    // 0x180054fc5: xor rsi, r12
    rsi = t20;

    // 0x180054fd2: mov r9, rdi
    r9 = v4926;

    // 0x180054fdc: xor r9, rax
    r9 = t21;

    // 0x180054fdf: imul r9, rax
    r9 = t22;

    // 0x180054fe3: mov rcx, r9
    rcx = v5080;

    // 0x180054fe6: shr rcx, 0x3c
    rcx = t23;

    // 0x180054fea: mov rbx, r9
    rbx = v5080;

    // 0x180054fed: shr rbx, 0x20
    rbx = t24;

    // 0x180054ff1: shr rbx, cl
    rbx = t25;

    // 0x180054ffe: xor rcx, rsi
    rcx = t26;

    // 0x180055001: xor rbx, r9
    rbx = t27;

    // 0x180055004: imul rbx, rax
    rbx = t28;

    // 0x180055008: xor rbx, r12
    rbx = t29;

    // 0x180055015: xor rsi, rbx
    rsi = t30;

    // 0x180055018: or rsi, rcx
    rsi = t31;

    // 0x180055025: mov r9, rdi
    r9 = v4926;

    // 0x180055028: xor r9, rax
    r9 = t32;

    // 0x18005502b: imul r9, rax
    r9 = t33;

    // 0x18005502f: mov rcx, r9
    rcx = v5163;

    // 0x180055032: shr rcx, 0x3c
    rcx = t34;

    // 0x180055036: mov rbx, r9
    rbx = v5163;

    // 0x180055039: shr rbx, 0x20
    rbx = t35;

    // 0x18005503d: shr rbx, cl
    rbx = t36;

    // 0x180055040: xor rbx, r9
    rbx = t37;

    // 0x180055043: imul rbx, rax
    rbx = t38;

    // 0x180055047: xor rbx, r12
    rbx = t39;

    // 0x180055054: xor rax, rbx
    rax = t40;

    // 0x180055061: sub r11, r13
    r11 = v5219;

    // 0x180055064: or rax, rsi
    rax = t41;

    // 0x18005506e: mov rax, qword ptr [rbp - 0x40]
    rax = v3098;

    // 0x180055072: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4181;

    // 0x18005507d: mov rax, qword ptr [rbp - 0xf0]
    rax = v2844;

    // 0x180055084: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4196;

    // 0x18005508f: mov rax, qword ptr [rbp - 0x70]
    rax = v4211;

    // 0x180055097: mov rax, qword ptr [rbp - 0xe0]
    rax = v2981;

    // 0x1800550a2: mov rax, qword ptr [rbp - 0x48]
    rax = v2968;

    // 0x1800550aa: sete r12b
    r12 = t42;

    // 0x1800550ae: mov r10, qword ptr [rbp - 0x50]
    r10 = v3660;

    // 0x1800550c0: mov cl, 0x1a
    rcx = t43;

    // 0x1800550c2: sub cl, r10b
    rcx = t43;

    // 0x1800550c5: and cl, 0x1f
    rcx = t43;

    // 0x1800550f7: mov rax, qword ptr [rbp - 0x18]
    rax = v4085;

    // 0x1800550fb: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4236;

    // 0x18005511e: mov rdx, r10
    rdx = v5317;

    // 0x180055121: xor rdx, rsi
    rdx = v5499;

    // 0x180055128: mov rcx, rdx
    rcx = v5510;

    // 0x18005512f: mov rax, rdx
    rax = v5510;

    // 0x180055146: mov r9, r10
    r9 = v5317;

    // 0x180055149: xor r9, rdx
    r9 = v5546;

    // 0x180055150: mov rcx, r9
    rcx = v5557;

    // 0x180055157: mov r15, r9
    r15 = v5557;

    // 0x180055179: mov rsi, r10
    rsi = v5317;

    // 0x18005517c: xor rsi, rdx
    rsi = v5608;

    // 0x180055183: mov rcx, rsi
    rcx = v5619;

    // 0x18005518a: mov r9, rsi
    r9 = v5619;

    // 0x1800551c5: mov rdi, r10
    rdi = v5317;

    // 0x1800551c8: xor rdi, rdx
    rdi = v5691;

    // 0x1800551cf: mov rcx, rdi
    rcx = v5702;

    // 0x1800551d6: mov r9, rdi
    r9 = v5702;

    // 0x180055204: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3743;

    // 0x180055219: or al, r12b
    rax = t44;

    // 0x180055226: mov r9, qword ptr [rbp - 0xd0]
    r9 = v3085;

    // 0x18005522d: mov r8, r9
    r8 = v5826;

    // 0x180055230: xor r8, rsi
    r8 = v5824;

    // 0x180055237: mov rcx, r8
    rcx = v5837;

    // 0x18005523e: mov rdx, r8
    rdx = v5837;

    // 0x180055248: movzx eax, al
    rax = t45;

    // 0x18005524e: mov r10, rax
    r10 = v5870;

    // 0x180055266: mov r8, r9
    r8 = v5826;

    // 0x180055269: xor r8, rsi
    r8 = v5901;

    // 0x180055270: mov rcx, r8
    rcx = v5912;

    // 0x180055277: mov rax, r8
    rax = v5912;

    // 0x1800552a2: mov r8, r9
    r8 = v5826;

    // 0x1800552a5: mov r14, r9
    r14 = v5826;

    // 0x1800552a8: xor r8, rdx
    r8 = v5968;

    // 0x1800552af: mov rcx, r8
    rcx = v5981;

    // 0x1800552b6: mov r9, r8
    r9 = v5981;

    // 0x1800552d7: mov rdx, rcx
    rdx = v6030;

    // 0x1800552eb: mov r12, r11
    r12 = v6039;

    // 0x1800552ff: sub rbx, r8
    rbx = v6069;

    // 0x180055325: mov r10, r14
    r10 = v5972;

    // 0x180055328: mov r15, r14
    r15 = v5972;

    // 0x18005532b: xor r10, r9
    r10 = v6124;

    // 0x180055332: mov rcx, r10
    rcx = v6137;

    // 0x180055339: mov r14, r10
    r14 = v6137;

    // 0x180055343: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4251;

    // 0x180055347: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4266;

    // 0x180055391: mov r9, r15
    r9 = v6128;

    // 0x180055394: xor r9, rsi
    r9 = v6252;

    // 0x18005539b: mov rcx, r9
    rcx = v6263;

    // 0x1800553a2: mov r10, r9
    r10 = v6263;

    // 0x1800553b6: sub r10, r13
    r10 = v6303;

    // 0x1800553b9: sub r10, r12
    r10 = v6310;

    // 0x1800553bc: sub r10, rbx
    r10 = v6318;

    // 0x1800553d8: sub r8, rax
    r8 = v6079;

    // 0x1800553e5: add r15, r8
    r15 = v6369;

    // 0x1800553f2: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3033;

    // 0x1800553f9: mov rsi, r12
    rsi = v6381;

    // 0x1800553fc: xor rsi, r8
    rsi = t46;

    // 0x1800553ff: imul rsi, r8
    rsi = t47;

    // 0x180055403: mov rcx, rsi
    rcx = v6392;

    // 0x180055406: shr rcx, 0x3c
    rcx = t48;

    // 0x18005540a: mov r10, rsi
    r10 = v6392;

    // 0x18005540d: shr r10, 0x20
    r10 = t49;

    // 0x180055411: shr r10, cl
    r10 = t50;

    // 0x180055414: xor r10, rsi
    r10 = t51;

    // 0x180055417: mov r9, r12
    r9 = v6381;

    // 0x180055424: xor r9, rax
    r9 = t52;

    // 0x180055427: imul r9, rax
    r9 = t53;

    // 0x18005542b: mov rcx, r9
    rcx = v6439;

    // 0x18005542e: shr rcx, 0x3c
    rcx = t54;

    // 0x180055432: mov rsi, r9
    rsi = v6439;

    // 0x180055435: shr rsi, 0x20
    rsi = t55;

    // 0x180055439: shr rsi, cl
    rsi = t56;

    // 0x18005543c: imul r10, r8
    r10 = t57;

    // 0x180055440: xor rsi, r9
    rsi = t58;

    // 0x180055443: imul rsi, rax
    rsi = t59;

    // 0x180055447: xor rsi, r10
    rsi = t60;

    // 0x180055454: mov r9, r12
    r9 = v6381;

    // 0x180055457: mov rdi, r12
    rdi = v6381;

    // 0x18005545a: xor r9, r8
    r9 = t61;

    // 0x18005545d: imul r9, r8
    r9 = t62;

    // 0x180055461: mov rcx, r9
    rcx = v6503;

    // 0x180055464: shr rcx, 0x3c
    rcx = t63;

    // 0x180055468: mov r12, r9
    r12 = v6503;

    // 0x18005546b: shr r12, 0x20
    r12 = t64;

    // 0x18005546f: shr r12, cl
    r12 = t65;

    // 0x18005547c: xor rcx, rsi
    rcx = t66;

    // 0x18005547f: xor r12, r9
    r12 = t67;

    // 0x180055482: imul r12, r8
    r12 = t68;

    // 0x180055486: xor r12, r10
    r12 = t69;

    // 0x180055493: xor rsi, r12
    rsi = t70;

    // 0x180055496: or rsi, rcx
    rsi = t71;

    // 0x1800554a3: mov r9, rdi
    r9 = v6494;

    // 0x1800554a6: mov rax, rdi
    rax = v6494;

    // 0x1800554a9: xor r9, r8
    r9 = t72;

    // 0x1800554ac: imul r9, r8
    r9 = t73;

    // 0x1800554b0: mov rcx, r9
    rcx = v6588;

    // 0x1800554b3: shr rcx, 0x3c
    rcx = t74;

    // 0x1800554b7: mov r12, r9
    r12 = v6588;

    // 0x1800554ba: shr r12, 0x20
    r12 = t75;

    // 0x1800554be: shr r12, cl
    r12 = t76;

    // 0x1800554c1: xor r12, r9
    r12 = t77;

    // 0x1800554c4: imul r12, r8
    r12 = t78;

    // 0x1800554c8: xor r12, r10
    r12 = t79;

    // 0x1800554d5: xor rcx, r12
    rcx = t80;

    // 0x1800554d8: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2895;

    // 0x1800554df: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3743;

    // 0x1800554f7: or rcx, rsi
    rcx = t81;

    // 0x18005550d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4285;

    // 0x180055520: sete dil
    rdi = t82;

    // 0x180055524: mov r8, rdi
    r8 = v6717;

    // 0x180055531: mov r9, rax
    r9 = v6579;

    // 0x180055534: xor r9, rsi
    r9 = t83;

    // 0x180055537: imul r9, rsi
    r9 = t84;

    // 0x18005553b: mov rcx, r9
    rcx = v6732;

    // 0x18005553e: shr rcx, 0x3c
    rcx = t85;

    // 0x180055542: mov rax, r9
    rax = v6732;

    // 0x180055545: shr rax, 0x20
    rax = t86;

    // 0x180055549: shr rax, cl
    rax = t87;

    // 0x18005554c: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4398;

    // 0x180055553: mov rdi, qword ptr [rbp - 0x128]
    rdi = v4755;

    // 0x18005555e: mov r12, r8
    r12 = v6719;

    // 0x180055564: xor rax, r9
    rax = t88;

    // 0x180055567: imul rax, rsi
    rax = t89;

    // 0x18005556b: xor rax, r10
    rax = t90;

    // 0x180055575: mov rcx, rax
    rcx = v6796;

    // 0x180055578: sub rcx, r13
    rcx = v6814;

    // 0x18005557b: mov rdx, qword ptr [rbp - 0x118]
    rdx = v6039;

    // 0x180055582: sub rcx, rdx
    rcx = v6816;

    // 0x180055585: sub rcx, rbx
    rcx = v6826;

    // 0x180055588: sub rcx, r11
    rcx = v6834;

    // 0x18005558b: sub rcx, r15
    rcx = v6842;

    // 0x180055598: add rax, rcx
    rax = t91;

    // 0x18005559b: add r13, qword ptr [rbp - 0x100]
    r13 = v2792;

    // 0x1800555a2: add r13, rdx
    r13 = v6868;

    // 0x1800555a5: add r13, qword ptr [rbp - 0x70]
    r13 = v6876;

    // 0x1800555a9: add r13, r15
    r13 = v6884;

    // 0x1800555b0: add r13, rax
    r13 = v6892;

    // 0x1800555bf: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4926;

    // 0x1800555c6: mov rcx, rdx
    rcx = v6925;

    // 0x1800555c9: and rcx, rax
    rcx = t92;

    // 0x1800555cc: shr rdx, 0x13
    rdx = t93;

    // 0x1800555d0: and rdx, rax
    rdx = t94;

    // 0x1800555d3: lea rax, [rcx + rcx*4]
    rax = t95;

    // 0x1800555d7: lea rcx, [rdx + rdx*4]
    rcx = t96;

    // 0x1800555db: shl rcx, 0x13
    rcx = t97;

    // 0x1800555df: add rcx, rax
    rcx = t98;

    // 0x1800555e9: mov eax, ecx
    rax = t99;

    // 0x1800555f5: imul rdx, rax
    rdx = t100;

    // 0x180055603: imul rsi, rax
    rsi = t101;

    // 0x180055611: mov rdi, r14
    rdi = v6648;

    // 0x180055621: add r14, qword ptr [rbp - 0x68]
    r14 = t102;

    // 0x180055625: add r14, rax
    r14 = t103;

    // 0x180055636: mov r15, qword ptr [rbp - 0x50]
    r15 = v5870;

    // 0x18005563a: or r11, r15
    r11 = v7035;

    // 0x18005563d: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2818;

    // 0x180055644: lea rax, [rsi + r8]
    rax = t104;

    // 0x180055648: imul r11, rax
    r11 = v7053;

    // 0x180055654: mov r9, r14
    r9 = v7016;

    // 0x180055657: shr r9, cl
    r9 = t105;

    // 0x18005565a: mov r13, qword ptr [rbp - 0x28]
    r13 = v6234;

    // 0x18005565e: or r13, qword ptr [rbp - 0x20]
    r13 = v6087;

    // 0x180055662: sub rsi, r11
    rsi = t106;

    // 0x180055665: add r9, rsi
    r9 = t107;

    // 0x18005566c: sub rax, r11
    rax = t108;

    // 0x18005566f: sub rax, r9
    rax = v7114;

    // 0x18005567c: imul rbx, r8
    rbx = t109;

    // 0x180055680: add rbx, rsi
    rbx = t110;

    // 0x180055683: add r11, rdx
    r11 = t111;

    // 0x180055686: sub rbx, r9
    rbx = v7136;

    // 0x180055689: add r11, r9
    r11 = v7144;

    // 0x18005568c: mov r10, qword ptr [rbp - 0x10]
    r10 = v6657;

    // 0x180055694: sub rbx, rax
    rbx = v7152;

    // 0x180055697: add r11, rax
    r11 = v7160;

    // 0x1800556a2: add r11, rbx
    r11 = v7182;

    // 0x1800556b2: mov rcx, rdi
    rcx = v6997;

    // 0x1800556cc: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3645;

    // 0x1800556d3: mov rdx, r8
    rdx = v7236;

    // 0x1800556d6: and rdx, rax
    rdx = t112;

    // 0x1800556d9: lea rsi, [r8 + 1]
    rsi = t113;

    // 0x1800556dd: and rsi, rax
    rsi = t114;

    // 0x1800556e0: xor rbx, qword ptr [rbp - 0x40]
    rbx = t115;

    // 0x1800556eb: mov rax, r8
    rax = v7236;

    // 0x1800556ee: sub rax, rbx
    rax = t116;

    // 0x1800556f1: mov r9, qword ptr [rbp - 0x58]
    r9 = v4964;

    // 0x1800556f9: add rax, rbx
    rax = v7256;

    // 0x1800556fc: shr r8, 0x27
    r8 = t117;

    // 0x180055703: adc r8d, 0
    r8 = t118;

    // 0x180055707: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4508;

    // 0x18005570e: mov rbx, qword ptr [rbp - 0x138]
    rbx = v4770;

    // 0x180055720: shl r8, 0x27
    r8 = t119;

    // 0x180055724: or r8, rsi
    r8 = t120;

    // 0x180055731: imul rdx, r8
    rdx = t121;

    // 0x180055742: mov rdi, rcx
    rdi = v7222;

    // 0x180055745: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3020;

    // 0x180055749: sub rbx, rax
    rbx = t122;

    // 0x18005574c: add rbx, rsi
    rbx = t123;

    // 0x18005574f: sub rdx, rax
    rdx = t124;

    // 0x180055756: sub rbx, rdx
    rbx = v7380;

    // 0x180055763: add rsi, rbx
    rsi = t125;

    // 0x180055766: mov r8, qword ptr [rbp - 0x48]
    r8 = v2968;

    // 0x18005576a: sub r8, rax
    r8 = t126;

    // 0x18005576d: add rax, rdx
    rax = v7290;

    // 0x180055770: sub r8, rdx
    r8 = v7420;

    // 0x180055777: add rax, rsi
    rax = v7428;

    // 0x18005577a: sub r8, rsi
    r8 = v7436;

    // 0x18005577d: or r12, r10
    r12 = v7168;

    // 0x180055788: add r8, rax
    r8 = v7448;

    // 0x180055799: mov r8, qword ptr [rbp - 0xe0]
    r8 = v2981;

    // 0x1800557a0: imul rax, r8
    rax = t127;

    // 0x1800557a4: mov rdx, rax
    rdx = v7509;

    // 0x1800557a7: mov rcx, rax
    rcx = v7509;

    // 0x1800557b1: mov rax, qword ptr [rbp - 0x158]
    rax = v3556;

    // 0x1800557b8: sub rdx, rax
    rdx = v7513;

    // 0x1800557bf: mov r12, r9
    r12 = v7284;

    // 0x1800557c2: add rdx, rax
    rdx = v7528;

    // 0x1800557c5: mov bl, byte ptr [rbp - 0x88]
    rbx = t128;

    // 0x1800557cb: shl bl, 5
    rbx = t129;

    // 0x1800557da: mov rax, rcx
    rax = v7515;

    // 0x1800557dd: and rax, 0xffffffffffffff00
    rax = t130;

    // 0x1800557e7: or rsi, rax
    rsi = t131;

    // 0x1800557f4: imul rbx, rsi
    rbx = t132;

    // 0x180055802: mov rax, rdi
    rax = v7368;

    // 0x180055812: and r14d, eax
    r14 = t133;

    // 0x180055815: sub rbx, rdx
    rbx = v7599;

    // 0x180055818: mov rdi, r15
    rdi = v7042;

    // 0x18005581f: sub r14, rdx
    r14 = v7630;

    // 0x180055822: sub r14, rbx
    r14 = v7651;

    // 0x180055833: mov rcx, r8
    rcx = v7507;

    // 0x180055836: imul rax, r8
    rax = t134;

    // 0x18005583a: sub rcx, rdx
    rcx = v7673;

    // 0x18005583d: sub rax, rdx
    rax = v7675;

    // 0x180055840: add rdx, rbx
    rdx = v7647;

    // 0x180055843: sub rcx, rbx
    rcx = v7679;

    // 0x180055846: sub rax, rbx
    rax = v7687;

    // 0x180055849: add rdx, r14
    rdx = v7667;

    // 0x18005584c: sub rcx, r14
    rcx = v7703;

    // 0x18005584f: sub rax, r14
    rax = v7711;

    // 0x180055856: add rdx, rcx
    rdx = v7743;

    // 0x180055859: sub rax, rcx
    rax = v7735;

    // 0x18005585c: mov r15, qword ptr [rbp - 0x30]
    r15 = v6778;

    // 0x180055864: add rax, rdx
    rax = v7747;

    // 0x180055867: mov r8, qword ptr [rbp - 0xd8]
    r8 = v2994;

    // 0x18005586e: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4542;

    // 0x180055875: sub r8, rcx
    r8 = v7777;

    // 0x180055878: mov r9, qword ptr [rbp - 0x38]
    r9 = v7464;

    // 0x18005587c: or r9, qword ptr [rbp - 0x20]
    r9 = v6087;

    // 0x180055880: or r9, qword ptr [rbp - 0x28]
    r9 = v6234;

    // 0x180055884: mov r14, r9
    r14 = v7798;

    // 0x180055887: or r14, r12
    r14 = v7542;

    // 0x18005588a: or r14, rdi
    r14 = v7645;

    // 0x180055891: add r8, rcx
    r8 = v7779;

    // 0x18005589e: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3020;

    // 0x1800558de: or rbx, r15
    rbx = v7880;

    // 0x1800558e1: imul rdi, rbx
    rdi = v7843;

    // 0x1800558f5: xor rdi, qword ptr [rbp - 0x40]
    rdi = t135;

    // 0x1800558f9: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3033;

    // 0x180055900: sub rsi, rdi
    rsi = t136;

    // 0x180055909: mov r15, qword ptr [rbp - 0x78]
    r15 = v6210;

    // 0x18005591b: mov r12, qword ptr [rbp - 0x98]
    r12 = v6904;

    // 0x18005592e: mov r12, qword ptr [rbp - 0x160]
    r12 = v2673;

    // 0x18005593e: mov r11, qword ptr [rbp - 0x48]
    r11 = v7486;

    // 0x18005595f: setne r11b
    r11 = t137;

    // 0x180055963: or r11b, cl
    r11 = t137;

    // 0x180055966: and r11b, r10b
    r11 = t137;

    // 0x180055973: mov r8, qword ptr [rbp - 0x50]
    r8 = v5870;

    // 0x180055985: add r13, rax
    r13 = v8062;

    // 0x180055988: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6657;

    // 0x180055998: imul rdx, rsi
    rdx = v7925;

    // 0x1800559a6: imul rsi, qword ptr [rbp - 0xc0]
    rsi = t138;

    // 0x1800559ae: sub rsi, rdi
    rsi = t139;

    // 0x1800559b1: add rdi, rdx
    rdi = t140;

    // 0x1800559b4: sub rsi, rdx
    rsi = t141;

    // 0x1800559b7: mov r11, qword ptr [rbp - 0x30]
    r11 = v6778;

    // 0x1800559bf: add rsi, rdi
    rsi = v8107;

    // 0x1800559ca: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2844;

    // 0x1800559d1: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7256;

    // 0x1800559d8: sub rdx, rcx
    rdx = t142;

    // 0x1800559df: add rdx, rcx
    rdx = v8150;

    // 0x1800559ea: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3046;

    // 0x1800559f1: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3111;

    // 0x1800559f8: sub rdx, rsi
    rdx = v8183;

    // 0x1800559ff: add rdx, rsi
    rdx = v8185;

    // 0x180055a0a: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6961;

    // 0x180055a11: mov edx, ecx
    rdx = t143;

    // 0x180055a13: and edx, 0x7ffff
    rdx = t144;

    // 0x180055a19: add edx, edx
    rdx = t145;

    // 0x180055a1b: and ecx, 0xfff80000
    rcx = t146;

    // 0x180055a21: lea edx, [rdx + rcx*2]
    rdx = t147;

    // 0x180055a24: movzx esi, byte ptr [rbp - 0xb0]
    rsi = t148;

    // 0x180055a2b: add edx, esi
    rdx = t149;

    // 0x180055a37: imul rsi, rdx
    rsi = t150;

    // 0x180055a45: imul rdi, rdx
    rdi = t151;

    // 0x180055a49: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3072;

    // 0x180055a4d: sub rsi, rdx
    rsi = t152;

    // 0x180055a50: mov r10, qword ptr [rbp - 0x58]
    r10 = v4964;

    // 0x180055a58: sub rdi, rdx
    rdi = t153;

    // 0x180055a5b: sub rdi, rsi
    rdi = v8291;

    // 0x180055a62: add rdi, rsi
    rdi = v8287;

    // 0x180055a65: add rdx, rdi
    rdx = v8275;

    // 0x180055a6f: add rdi, rdx
    rdi = v8319;

    // 0x180055a84: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3020;

    // 0x180055aa4: add rdi, qword ptr [rbp - 0xd0]
    rdi = v8372;

    // 0x180055aae: imul rdi, rbx
    rdi = v8382;

    // 0x180055aca: add rax, qword ptr [rbp - 0xa8]
    rax = v6796;

    // 0x180055ad1: sub rax, r13
    rax = v8423;

    // 0x180055ade: add rdx, rax
    rdx = t154;

    // 0x180055af3: add rax, qword ptr [rbp - 0x100]
    rax = v2792;

    // 0x180055afa: add rax, r13
    rax = v8459;

    // 0x180055b0a: add rsi, rdx
    rsi = v8477;

    // 0x180055b1f: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4873;

    // 0x180055b42: add rdx, rsi
    rdx = v8518;

    // 0x180055b49: sub rsi, rdx
    rsi = v8514;

    // 0x180055b4c: add r15, rsi
    r15 = v7951;

    // 0x180055b53: sub rsi, r15
    rsi = v8532;

    // 0x180055b60: add rdi, rsi
    rdi = v8560;

    // 0x180055b68: sub rsi, rdi
    rsi = v8552;

    // 0x180055b75: add r8, rsi
    r8 = v8582;

    // 0x180055b7d: sub rsi, r8
    rsi = v8574;

    // 0x180055b8a: add r9, rsi
    r9 = v8604;

    // 0x180055b92: add rax, qword ptr [rbp - 0xf8]
    rax = v2831;

    // 0x180055b99: add rax, rdx
    rax = v8618;

    // 0x180055b9c: add rax, r15
    rax = v8626;

    // 0x180055b9f: add rax, rdi
    rax = v8634;

    // 0x180055ba2: add rax, r8
    rax = v8642;

    // 0x180055ba5: add rax, r9
    rax = v8650;

    // 0x180055bc0: pop rbp
    rbp = v2057;

    // 0x1803b318f: mov rsp, r12
    rsp = v7968;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7205;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7992;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7769;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7825;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8129;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8164;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8199;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8339;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8404;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180059c21: mov r10, rcx
    r10 = v8724;

    // 0x180059c24: imul r10, r9
    r10 = t155;

    // 0x180059c28: mov r8, r10
    r8 = v8907;

    // 0x180059c2b: shr r8, 0x20
    r8 = t156;

    // 0x180059c2f: mov rcx, r10
    rcx = v8907;

    // 0x180059c32: shr rcx, 0x3c
    rcx = t157;

    // 0x180059c36: mov rax, r8
    rax = v8913;

    // 0x180059c39: shr rax, cl
    rax = t158;

    // 0x180059c46: mov rdi, rdx
    rdi = v8726;

    // 0x180059c49: xor rax, r10
    rax = t159;

    // 0x180059c4c: imul rax, r9
    rax = t160;

    // 0x180059c50: mov rdx, qword ptr [rsp + 0x28]
    rdx = v8724;

    // 0x180059c55: xor rax, rdx
    rax = t161;

    // 0x180059c58: shr r8, cl
    r8 = t162;

    // 0x180059c5b: xor r8, r10
    r8 = t163;

    // 0x180059c5e: imul r8, r9
    r8 = t164;

    // 0x180059c62: xor r8, rdx
    r8 = t165;

    // 0x180059c6f: imul rcx, r8
    rcx = t166;

    // 0x180059c7d: xor r9, rdx
    r9 = t167;

    // 0x180059c80: xor r9, rcx
    r9 = t168;

    // 0x180059c92: imul rcx, r8
    rcx = t169;

    // 0x180059ca0: xor r14, rdx
    r14 = t170;

    // 0x180059ca3: xor r14, rcx
    r14 = t171;

    // 0x180059cb0: imul rcx, r8
    rcx = t172;

    // 0x180059cbe: xor r15, rcx
    r15 = t173;

    // 0x180059ccb: imul rcx, r8
    rcx = t174;

    // 0x180059cd9: xor r8, rdx
    r8 = t175;

    // 0x180059cdc: xor r8, rcx
    r8 = t176;

    // 0x180059cee: imul rcx, rax
    rcx = t177;

    // 0x180059cf9: sub rdx, rcx
    rdx = t178;

    // 0x180059d0b: imul rcx, rax
    rcx = t179;

    // 0x180059d16: sub rdx, rcx
    rdx = t180;

    // 0x180059d28: imul rcx, rax
    rcx = t181;

    // 0x180059d33: sub rdx, rcx
    rdx = t182;

    // 0x180059d45: imul rdx, rax
    rdx = t183;

    // 0x180059d50: sub r12, rdx
    r12 = t184;

    // 0x180059d5a: sub rbp, rcx
    rbp = t185;

    // 0x180059d5d: mov esi, 0x1ff
    rsi = 0x1ff;

    // 0x180059d62: mov rdx, qword ptr [rdi + 0x10]
    rdx = 0x0;

    // 0x180059d66: mov rcx, qword ptr [rsp + 0x28]
    rcx = v8724;

    // 0x180059d6b: call qword ptr [rsp + 0x40]
    rsp = 0x7fff001fef58;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t186;
    *(uint8_t*)0x7fff001fee4e = t187;
    *(uint8_t*)0x7fff001fee4d = t188;
    *(uint8_t*)0x7fff001fee4c = t189;
    *(uint8_t*)0x7fff001fee4b = t190;
    *(uint8_t*)0x7fff001fee4a = t191;
    *(uint8_t*)0x7fff001fee49 = t192;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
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
    *(uint8_t*)0x7fff001fee7f = t193;
    *(uint8_t*)0x7fff001fee7e = t194;
    *(uint8_t*)0x7fff001fee7d = t195;
    *(uint8_t*)0x7fff001fee7c = t196;
    *(uint8_t*)0x7fff001fee7b = t197;
    *(uint8_t*)0x7fff001fee7a = t198;
    *(uint8_t*)0x7fff001fee79 = t199;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t200;
    *(uint8_t*)0x7fff001fee26 = t201;
    *(uint8_t*)0x7fff001fee25 = t202;
    *(uint8_t*)0x7fff001fee24 = t203;
    *(uint8_t*)0x7fff001fee23 = t204;
    *(uint8_t*)0x7fff001fee22 = t205;
    *(uint8_t*)0x7fff001fee21 = t206;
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
    *(uint8_t*)0x7fff001feebf = t207;
    *(uint8_t*)0x7fff001feebe = t208;
    *(uint8_t*)0x7fff001feebd = t209;
    *(uint8_t*)0x7fff001feebc = t210;
    *(uint8_t*)0x7fff001feebb = t211;
    *(uint8_t*)0x7fff001feeba = t212;
    *(uint8_t*)0x7fff001feeb9 = t213;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t214;
    *(uint8_t*)0x7fff001feec6 = t215;
    *(uint8_t*)0x7fff001feec5 = t216;
    *(uint8_t*)0x7fff001feec4 = t217;
    *(uint8_t*)0x7fff001feec3 = t218;
    *(uint8_t*)0x7fff001feec2 = t219;
    *(uint8_t*)0x7fff001feec1 = t220;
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
    *(uint8_t*)0x7fff001feee7 = t221;
    *(uint8_t*)0x7fff001feee6 = t222;
    *(uint8_t*)0x7fff001feee5 = t223;
    *(uint8_t*)0x7fff001feee4 = t224;
    *(uint8_t*)0x7fff001feee3 = t225;
    *(uint8_t*)0x7fff001feee2 = t226;
    *(uint8_t*)0x7fff001feee1 = t227;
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
    *(uint8_t*)0x7fff001feeff = t228;
    *(uint8_t*)0x7fff001feefe = t229;
    *(uint8_t*)0x7fff001feefd = t230;
    *(uint8_t*)0x7fff001feefc = t231;
    *(uint8_t*)0x7fff001feefb = t232;
    *(uint8_t*)0x7fff001feefa = t233;
    *(uint8_t*)0x7fff001feef9 = t234;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t235;
    *(uint8_t*)0x7fff001fef0e = t236;
    *(uint8_t*)0x7fff001fef0d = t237;
    *(uint8_t*)0x7fff001fef0c = t238;
    *(uint8_t*)0x7fff001fef0b = t239;
    *(uint8_t*)0x7fff001fef0a = t240;
    *(uint8_t*)0x7fff001fef09 = t241;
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
    *(uint8_t*)0x7fff001fef37 = t242;
    *(uint8_t*)0x7fff001fef36 = t243;
    *(uint8_t*)0x7fff001fef35 = t244;
    *(uint8_t*)0x7fff001fef34 = t245;
    *(uint8_t*)0x7fff001fef33 = t246;
    *(uint8_t*)0x7fff001fef32 = t247;
    *(uint8_t*)0x7fff001fef31 = t248;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t249;
    *(uint8_t*)0x7fff001fef66 = t250;
    *(uint8_t*)0x7fff001fef65 = t251;
    *(uint8_t*)0x7fff001fef64 = t252;
    *(uint8_t*)0x7fff001fef63 = t253;
    *(uint8_t*)0x7fff001fef62 = t254;
    *(uint8_t*)0x7fff001fef61 = t255;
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
    *(uint8_t*)0x7fff001fef7f = t256;
    *(uint8_t*)0x7fff001fef7e = t257;
    *(uint8_t*)0x7fff001fef7d = t258;
    *(uint8_t*)0x7fff001fef7c = t259;
    *(uint8_t*)0x7fff001fef7b = t260;
    *(uint8_t*)0x7fff001fef7a = t261;
    *(uint8_t*)0x7fff001fef79 = t262;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t263;
    *(uint8_t*)0x7fff001fefbe = t264;
    *(uint8_t*)0x7fff001fefbd = t265;
    *(uint8_t*)0x7fff001fefbc = t266;
    *(uint8_t*)0x7fff001fefbb = t267;
    *(uint8_t*)0x7fff001fefba = t268;
    *(uint8_t*)0x7fff001fefb9 = t269;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039d4d4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180c5c068: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180c5c079: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1800547c9: push rbp
    *(uint8_t*)0x7fff001fee37 = t263;
    *(uint8_t*)0x7fff001fee36 = t264;
    *(uint8_t*)0x7fff001fee35 = t265;
    *(uint8_t*)0x7fff001fee34 = t266;
    *(uint8_t*)0x7fff001fee33 = t267;
    *(uint8_t*)0x7fff001fee32 = t268;
    *(uint8_t*)0x7fff001fee31 = t269;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1800547d8: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x8c;
    *(uint8_t*)0x7fff001fed36 = 0x83;
    *(uint8_t*)0x7fff001fed35 = 0x3c;
    *(uint8_t*)0x7fff001fed34 = 0xac;
    *(uint8_t*)0x7fff001fed33 = 0xed;
    *(uint8_t*)0x7fff001fed32 = 0xc2;
    *(uint8_t*)0x7fff001fed31 = 0xed;
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x1800547e4: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t270;
    *(uint8_t*)0x7fff001fedde = t271;
    *(uint8_t*)0x7fff001feddd = t272;
    *(uint8_t*)0x7fff001feddc = t273;
    *(uint8_t*)0x7fff001feddb = t274;
    *(uint8_t*)0x7fff001fedda = t275;
    *(uint8_t*)0x7fff001fedd9 = t276;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x1800547ed: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t277;
    *(uint8_t*)0x7fff001fed7e = t278;
    *(uint8_t*)0x7fff001fed7d = t279;
    *(uint8_t*)0x7fff001fed7c = t280;
    *(uint8_t*)0x7fff001fed7b = t281;
    *(uint8_t*)0x7fff001fed7a = t282;
    *(uint8_t*)0x7fff001fed79 = t283;
    *(uint64_t*)0x7fff001fed78 = v2818;

    // 0x1800547f9: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x7f;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xb6;
    *(uint64_t*)0x7fff001fed38 = v2831;

    // 0x180054823: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7dba41a72c1578a7;

    // 0x180054826: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180054834: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x601e941b76392b55;

    // 0x180054837: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180054847: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x601e941b76392b56;

    // 0x180054858: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7dba41a72c1578a8;

    // 0x180054869: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf09f33c32c5a2055;

    // 0x18005487a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf09f33c32c5a2056;

    // 0x18005488f: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t284;
    *(uint8_t*)0x7fff001fed46 = t285;
    *(uint8_t*)0x7fff001fed45 = t286;
    *(uint8_t*)0x7fff001fed44 = t287;
    *(uint8_t*)0x7fff001fed43 = t288;
    *(uint8_t*)0x7fff001fed42 = t289;
    *(uint8_t*)0x7fff001fed41 = t290;
    *(uint64_t*)0x7fff001fed40 = v2844;

    // 0x1800548a5: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t291;
    *(uint8_t*)0x7fff001fedee = t292;
    *(uint8_t*)0x7fff001feded = t293;
    *(uint8_t*)0x7fff001fedec = t294;
    *(uint8_t*)0x7fff001fedeb = t295;
    *(uint8_t*)0x7fff001fedea = t296;
    *(uint8_t*)0x7fff001fede9 = t297;
    *(uint64_t*)0x7fff001fede8 = v2968;

    // 0x1800548b1: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t298;
    *(uint8_t*)0x7fff001fed56 = t299;
    *(uint8_t*)0x7fff001fed55 = t300;
    *(uint8_t*)0x7fff001fed54 = t301;
    *(uint8_t*)0x7fff001fed53 = t302;
    *(uint8_t*)0x7fff001fed52 = t303;
    *(uint8_t*)0x7fff001fed51 = t304;
    *(uint64_t*)0x7fff001fed50 = v2981;

    // 0x1800548c0: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t305;
    *(uint8_t*)0x7fff001fed5e = t306;
    *(uint8_t*)0x7fff001fed5d = t307;
    *(uint8_t*)0x7fff001fed5c = t308;
    *(uint8_t*)0x7fff001fed5b = t309;
    *(uint8_t*)0x7fff001fed5a = t310;
    *(uint8_t*)0x7fff001fed59 = t311;
    *(uint64_t*)0x7fff001fed58 = v2994;

    // 0x1800548cf: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t312;
    *(uint8_t*)0x7fff001fee26 = t313;
    *(uint8_t*)0x7fff001fee25 = t314;
    *(uint8_t*)0x7fff001fee24 = t315;
    *(uint8_t*)0x7fff001fee23 = t316;
    *(uint8_t*)0x7fff001fee22 = t317;
    *(uint8_t*)0x7fff001fee21 = t318;
    *(uint64_t*)0x7fff001fee20 = v3007;

    // 0x1800548db: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v3020;

    // 0x1800548e7: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t319;
    *(uint8_t*)0x7fff001fed76 = t320;
    *(uint8_t*)0x7fff001fed75 = t321;
    *(uint8_t*)0x7fff001fed74 = t322;
    *(uint8_t*)0x7fff001fed73 = t323;
    *(uint8_t*)0x7fff001fed72 = t324;
    *(uint8_t*)0x7fff001fed71 = t325;
    *(uint64_t*)0x7fff001fed70 = v3033;

    // 0x1800548f6: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x60;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v3046;

    // 0x180054905: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t326;
    *(uint8_t*)0x7fff001fee1e = t327;
    *(uint8_t*)0x7fff001fee1d = t328;
    *(uint8_t*)0x7fff001fee1c = t329;
    *(uint8_t*)0x7fff001fee1b = t330;
    *(uint8_t*)0x7fff001fee1a = t331;
    *(uint8_t*)0x7fff001fee19 = t332;
    *(uint64_t*)0x7fff001fee18 = v3059;

    // 0x180054911: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t333;
    *(uint8_t*)0x7fff001fedce = t334;
    *(uint8_t*)0x7fff001fedcd = t335;
    *(uint8_t*)0x7fff001fedcc = t336;
    *(uint8_t*)0x7fff001fedcb = t337;
    *(uint8_t*)0x7fff001fedca = t338;
    *(uint8_t*)0x7fff001fedc9 = t339;
    *(uint64_t*)0x7fff001fedc8 = v3072;

    // 0x18005491d: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3085;

    // 0x18005492c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t340;
    *(uint8_t*)0x7fff001fedf6 = t341;
    *(uint8_t*)0x7fff001fedf5 = t342;
    *(uint8_t*)0x7fff001fedf4 = t343;
    *(uint8_t*)0x7fff001fedf3 = t344;
    *(uint8_t*)0x7fff001fedf2 = t345;
    *(uint8_t*)0x7fff001fedf1 = t346;
    *(uint64_t*)0x7fff001fedf0 = v3098;

    // 0x180054955: cmp r15d, 0x40
    *(bytes<0>*)<sym> = 0x0;

    // 0x18005495d: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v2673;

    // 0x180054975: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3111;

    // 0x180054983: test r12d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800549c3: mov dword ptr [r12 + r15], r13d
    *(uint8_t*)0x43 = 0x0;
    *(uint8_t*)0x42 = 0x0;
    *(uint8_t*)0x41 = 0x0;
    *(uint8_t*)0x40 = 0x1;
    *(uint32_t*)0x40 = 0x1;

    // 0x1800549ce: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x48;

    // 0x1800549e2: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1800549f9: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2966;

    // 0x180054a20: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x8;

    // 0x180054a38: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180054a57: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3556;

    // 0x180054abc: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t347;
    *(uint8_t*)0x7fff001fed86 = t348;
    *(uint8_t*)0x7fff001fed85 = t349;
    *(uint8_t*)0x7fff001fed84 = t350;
    *(uint8_t*)0x7fff001fed83 = t351;
    *(uint8_t*)0x7fff001fed82 = t352;
    *(uint8_t*)0x7fff001fed81 = t353;
    *(uint64_t*)0x7fff001fed80 = v3645;

    // 0x180054ac8: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3660;

    // 0x180054ad7: mov qword ptr [rbx + r10], rax
    *(uint8_t*)0x7fff001fed27 = t354;
    *(uint8_t*)0x7fff001fed26 = t355;
    *(uint8_t*)0x7fff001fed25 = t356;
    *(uint8_t*)0x7fff001fed24 = t357;
    *(uint8_t*)0x7fff001fed23 = t358;
    *(uint8_t*)0x7fff001fed22 = t359;
    *(uint8_t*)0x7fff001fed21 = t360;
    *(uint64_t*)0x7fff001fed20 = v3677;

    // 0x180054b00: mov qword ptr [r9 + r10], rdx
    *(uint8_t*)0x7fff001fed27 = t361;
    *(uint8_t*)0x7fff001fed26 = t362;
    *(uint8_t*)0x7fff001fed25 = t363;
    *(uint8_t*)0x7fff001fed24 = t364;
    *(uint8_t*)0x7fff001fed23 = t365;
    *(uint8_t*)0x7fff001fed22 = t366;
    *(uint8_t*)0x7fff001fed21 = t367;
    *(uint64_t*)0x7fff001fed20 = v3721;

    // 0x180054b2c: mov qword ptr [r8 + r10], rcx
    *(uint8_t*)0x7fff001fed27 = t368;
    *(uint8_t*)0x7fff001fed26 = t369;
    *(uint8_t*)0x7fff001fed25 = t370;
    *(uint8_t*)0x7fff001fed24 = t371;
    *(uint8_t*)0x7fff001fed23 = t372;
    *(uint8_t*)0x7fff001fed22 = t373;
    *(uint8_t*)0x7fff001fed21 = t374;
    *(uint64_t*)0x7fff001fed20 = v3767;

    // 0x180054b58: mov qword ptr [r8 + r10], rax
    *(uint64_t*)0x7fff001fed20 = v3811;

    // 0x180054b81: mov qword ptr [r8 + r10], rcx
    *(uint8_t*)0x7fff001fed27 = t375;
    *(uint8_t*)0x7fff001fed26 = t376;
    *(uint8_t*)0x7fff001fed25 = t377;
    *(uint8_t*)0x7fff001fed24 = t378;
    *(uint8_t*)0x7fff001fed23 = t379;
    *(uint8_t*)0x7fff001fed22 = t380;
    *(uint8_t*)0x7fff001fed21 = t381;
    *(uint64_t*)0x7fff001fed20 = v3855;

    // 0x180054baa: mov qword ptr [rdx + r10], rcx
    *(uint8_t*)0x7fff001fed27 = t382;
    *(uint8_t*)0x7fff001fed26 = t383;
    *(uint8_t*)0x7fff001fed25 = t384;
    *(uint8_t*)0x7fff001fed24 = t385;
    *(uint8_t*)0x7fff001fed23 = t386;
    *(uint8_t*)0x7fff001fed22 = t387;
    *(uint8_t*)0x7fff001fed21 = t388;
    *(uint64_t*)0x7fff001fed20 = v3899;

    // 0x180054c7f: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x9c;
    *(uint8_t*)0x7fff001fee1e = 0xcb;
    *(uint8_t*)0x7fff001fee1d = 0xef;
    *(uint8_t*)0x7fff001fee1c = 0xca;
    *(uint8_t*)0x7fff001fee1b = 0xaa;
    *(uint8_t*)0x7fff001fee1a = 0xe0;
    *(uint8_t*)0x7fff001fee19 = 0x7d;
    *(uint64_t*)0x7fff001fee18 = v4085;

    // 0x180054cca: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2895;

    // 0x180054cd2: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4181;

    // 0x180054cdd: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4196;

    // 0x180054ce8: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v4211;

    // 0x180054cfc: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4236;

    // 0x180054d04: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4251;

    // 0x180054d0b: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4266;

    // 0x180054d13: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4285;

    // 0x180054d39: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4320;

    // 0x180054d49: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4341;

    // 0x180054d87: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4398;

    // 0x180054dbb: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x26;
    *(uint8_t*)0x7fff001fed6e = 0xb2;
    *(uint8_t*)0x7fff001fed6d = 0x3f;
    *(uint8_t*)0x7fff001fed6c = 0xe5;
    *(uint8_t*)0x7fff001fed6b = 0xd7;
    *(uint8_t*)0x7fff001fed6a = 0x22;
    *(uint8_t*)0x7fff001fed69 = 0x32;
    *(uint64_t*)0x7fff001fed68 = v3743;

    // 0x180054df4: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x2f;
    *(uint8_t*)0x7fff001fecf6 = 0x3b;
    *(uint8_t*)0x7fff001fecf5 = 0xaf;
    *(uint8_t*)0x7fff001fecf4 = 0xf5;
    *(uint8_t*)0x7fff001fecf3 = 0x1b;
    *(uint8_t*)0x7fff001fecf2 = 0xcb;
    *(uint8_t*)0x7fff001fecf1 = 0xbb;
    *(uint64_t*)0x7fff001fecf0 = v4508;

    // 0x180054e7d: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4542;

    // 0x180054ec8: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4755;

    // 0x180054ed3: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4770;

    // 0x180054f1d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6a99b35960957b73;

    // 0x180054f2b: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4873;

    // 0x180054f87: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4964;

    // 0x180054fd5: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t389;
    *(uint8_t*)0x7fff001fed16 = t390;
    *(uint8_t*)0x7fff001fed15 = t391;
    *(uint8_t*)0x7fff001fed14 = t392;
    *(uint8_t*)0x7fff001fed13 = t393;
    *(uint8_t*)0x7fff001fed12 = t394;
    *(uint8_t*)0x7fff001fed11 = t395;
    *(uint64_t*)0x7fff001fed10 = v4926;

    // 0x180055079: mov qword ptr [rsi + rdi], rax
    *(uint8_t*)0x7fff001fed27 = t396;
    *(uint8_t*)0x7fff001fed26 = t397;
    *(uint8_t*)0x7fff001fed25 = t398;
    *(uint8_t*)0x7fff001fed24 = t399;
    *(uint8_t*)0x7fff001fed23 = t400;
    *(uint8_t*)0x7fff001fed22 = t401;
    *(uint8_t*)0x7fff001fed21 = t402;
    *(uint64_t*)0x7fff001fed20 = v5238;

    // 0x18005508b: mov qword ptr [rsi + rdi], rax
    *(uint8_t*)0x7fff001fed27 = t403;
    *(uint8_t*)0x7fff001fed26 = t404;
    *(uint8_t*)0x7fff001fed25 = t405;
    *(uint8_t*)0x7fff001fed24 = t406;
    *(uint8_t*)0x7fff001fed23 = t407;
    *(uint8_t*)0x7fff001fed22 = t408;
    *(uint8_t*)0x7fff001fed21 = t409;
    *(uint64_t*)0x7fff001fed20 = v5253;

    // 0x18005509e: mov qword ptr [r10 + rdi], rax
    *(uint8_t*)0x7fff001fed27 = t410;
    *(uint8_t*)0x7fff001fed26 = t411;
    *(uint8_t*)0x7fff001fed25 = t412;
    *(uint8_t*)0x7fff001fed24 = t413;
    *(uint8_t*)0x7fff001fed23 = t414;
    *(uint8_t*)0x7fff001fed22 = t415;
    *(uint8_t*)0x7fff001fed21 = t416;
    *(uint64_t*)0x7fff001fed20 = v5289;

    // 0x1800550a6: mov qword ptr [r15 + rdi], rax
    *(uint8_t*)0x7fff001fed27 = t417;
    *(uint8_t*)0x7fff001fed26 = t418;
    *(uint8_t*)0x7fff001fed25 = t419;
    *(uint8_t*)0x7fff001fed24 = t420;
    *(uint8_t*)0x7fff001fed23 = t421;
    *(uint8_t*)0x7fff001fed22 = t422;
    *(uint8_t*)0x7fff001fed21 = t423;
    *(uint64_t*)0x7fff001fed20 = v5302;

    // 0x1800550c8: cmp cl, al
    *(bytes<0>*)<sym> = 0x1a;

    // 0x1800550cd: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1800550df: mov dword ptr [rbp - 0x90], eax
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x10;

    // 0x1800550e7: cmp al, 1
    *(bytes<0>*)<sym> = 0xf;

    // 0x1800550ff: mov qword ptr [rcx + rdi], rax
    *(uint64_t*)0x7fff001fed20 = v5454;

    // 0x180055248: movzx eax, al
    *(bytes<0>*)<sym> = t424;
    *(bytes<0>*)<sym> = t425;

    // 0x180055251: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5870;

    // 0x1800552ee: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6039;

    // 0x180055308: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6087;

    // 0x180055313: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x7f;
    *(uint8_t*)0x7fff001fedb6 = 0x7a;
    *(uint8_t*)0x7fff001fedb5 = 0xff;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0xbd;
    *(uint8_t*)0x7fff001fedb2 = 0xd7;
    *(uint8_t*)0x7fff001fedb1 = 0xbf;
    *(uint64_t*)0x7fff001fedb0 = v6104;

    // 0x180055352: mov qword ptr [rcx + r11], rdx
    *(uint64_t*)0x7fff001fed20 = v6168;

    // 0x180055370: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xeb;
    *(uint8_t*)0x7fff001fedbe = 0xd8;
    *(uint8_t*)0x7fff001fedbd = 0xce;
    *(uint8_t*)0x7fff001fedbc = 0x35;
    *(uint8_t*)0x7fff001fedbb = 0xad;
    *(uint8_t*)0x7fff001fedba = 0xb8;
    *(uint8_t*)0x7fff001fedb9 = 0xcb;
    *(uint64_t*)0x7fff001fedb8 = v6210;

    // 0x180055383: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6234;

    // 0x1800553d4: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6348;

    // 0x1800554ed: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6657;

    // 0x18005551b: movups xmmword ptr [rcx + r12], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x40cbefcd23b44ae2;

    // 0x18005555a: mov qword ptr [rdi + r12], rcx
    *(uint64_t*)0x7fff001fed20 = v6761;

    // 0x18005556e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t426;
    *(uint8_t*)0x7fff001fed8e = t427;
    *(uint8_t*)0x7fff001fed8d = t428;
    *(uint8_t*)0x7fff001fed8c = t429;
    *(uint8_t*)0x7fff001fed8b = t430;
    *(uint8_t*)0x7fff001fed8a = t431;
    *(uint8_t*)0x7fff001fed89 = t432;
    *(uint64_t*)0x7fff001fed88 = v6796;

    // 0x1800555b3: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x8c;
    *(uint8_t*)0x7fff001fed9e = 0x83;
    *(uint8_t*)0x7fff001fed9d = 0x3c;
    *(uint8_t*)0x7fff001fed9c = 0xac;
    *(uint8_t*)0x7fff001fed9b = 0xed;
    *(uint8_t*)0x7fff001fed9a = 0xc2;
    *(uint8_t*)0x7fff001fed99 = 0xed;
    *(uint64_t*)0x7fff001fed98 = v6904;

    // 0x1800555e2: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t433;
    *(uint8_t*)0x7fff001fed96 = t434;
    *(uint8_t*)0x7fff001fed95 = t435;
    *(uint8_t*)0x7fff001fed94 = t436;
    *(uint8_t*)0x7fff001fed93 = t437;
    *(uint8_t*)0x7fff001fed92 = t438;
    *(uint8_t*)0x7fff001fed91 = t439;
    *(uint64_t*)0x7fff001fed90 = v6961;

    // 0x1800555e9: mov eax, ecx
    *(bytes<0>*)<sym> = t440;

    // 0x18005569a: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6778;

    // 0x1800556e4: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t441;
    *(uint8_t*)0x7fff001fed7e = t442;
    *(uint8_t*)0x7fff001fed7d = t443;
    *(uint8_t*)0x7fff001fed7c = t444;
    *(uint8_t*)0x7fff001fed7b = t445;
    *(uint8_t*)0x7fff001fed7a = t446;
    *(uint8_t*)0x7fff001fed79 = t447;
    *(uint64_t*)0x7fff001fed78 = v7256;

    // 0x180055700: cmp rsi, rdx
    *(bytes<0>*)<sym> = t448;

    // 0x180055703: adc r8d, 0
    *(bytes<0>*)<sym> = t449;

    // 0x18005571c: mov qword ptr [rbx + rdi], rdx
    *(uint8_t*)0x7fff001fed27 = 0x2f;
    *(uint8_t*)0x7fff001fed26 = 0x3b;
    *(uint8_t*)0x7fff001fed25 = 0xaf;
    *(uint8_t*)0x7fff001fed24 = 0xf5;
    *(uint8_t*)0x7fff001fed23 = 0x1b;
    *(uint8_t*)0x7fff001fed22 = 0xcb;
    *(uint8_t*)0x7fff001fed21 = 0xbb;
    *(uint64_t*)0x7fff001fed20 = v7322;

    // 0x180055780: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7464;

    // 0x18005578b: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t450;
    *(uint8_t*)0x7fff001fedee = t451;
    *(uint8_t*)0x7fff001feded = t452;
    *(uint8_t*)0x7fff001fedec = t453;
    *(uint8_t*)0x7fff001fedeb = t454;
    *(uint8_t*)0x7fff001fedea = t455;
    *(uint8_t*)0x7fff001fede9 = t456;
    *(uint64_t*)0x7fff001fede8 = v7486;

    // 0x1800557aa: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t457;
    *(uint8_t*)0x7fff001fed86 = t458;
    *(uint8_t*)0x7fff001fed85 = t459;
    *(uint8_t*)0x7fff001fed84 = t460;
    *(uint8_t*)0x7fff001fed83 = t461;
    *(uint8_t*)0x7fff001fed82 = t462;
    *(uint8_t*)0x7fff001fed81 = t463;
    *(uint64_t*)0x7fff001fed80 = v7509;

    // 0x180055812: and r14d, eax
    *(bytes<0>*)<sym> = t464;

    // 0x18005592a: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0xd6;
    *(uint8_t*)0x7fff001fedf6 = 0x41;
    *(uint8_t*)0x7fff001fedf5 = 0x81;
    *(uint8_t*)0x7fff001fedf4 = 0xa9;
    *(uint8_t*)0x7fff001fedf3 = 0xea;
    *(uint8_t*)0x7fff001fedf2 = 0xa3;
    *(uint8_t*)0x7fff001fedf1 = 0xee;
    *(uint64_t*)0x7fff001fedf0 = v7955;

    // 0x180055935: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = 0xd6;
    *(uint8_t*)0x7fff001fee46 = 0x41;
    *(uint8_t*)0x7fff001fee45 = 0x81;
    *(uint8_t*)0x7fff001fee44 = 0xa9;
    *(uint8_t*)0x7fff001fee43 = 0xea;
    *(uint8_t*)0x7fff001fee42 = 0xa3;
    *(uint8_t*)0x7fff001fee41 = 0xee;
    *(uint64_t*)0x7fff001fee40 = v7955;

    // 0x180055939: mov qword ptr [r12 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t465;
    *(uint8_t*)0x7fff001fee7e = t466;
    *(uint8_t*)0x7fff001fee7d = t467;
    *(uint8_t*)0x7fff001fee7c = t468;
    *(uint8_t*)0x7fff001fee7b = t469;
    *(uint8_t*)0x7fff001fee7a = t470;
    *(uint8_t*)0x7fff001fee79 = t471;
    *(uint64_t*)0x7fff001fee78 = v7205;

    // 0x180055942: mov qword ptr [r12 + 0x78], r11
    *(uint8_t*)0x7fff001feebf = t472;
    *(uint8_t*)0x7fff001feebe = t473;
    *(uint8_t*)0x7fff001feebd = t474;
    *(uint8_t*)0x7fff001feebc = t475;
    *(uint8_t*)0x7fff001feebb = t476;
    *(uint8_t*)0x7fff001feeba = t477;
    *(uint8_t*)0x7fff001feeb9 = t478;
    *(uint64_t*)0x7fff001feeb8 = v7992;

    // 0x180055947: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v7769;

    // 0x18005594f: mov qword ptr [r12 + 0xa0], r8
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v7825;

    // 0x180055957: mov qword ptr [r12 + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7898;

    // 0x1800559c2: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t479;
    *(uint8_t*)0x7fff001fef0e = t480;
    *(uint8_t*)0x7fff001fef0d = t481;
    *(uint8_t*)0x7fff001fef0c = t482;
    *(uint8_t*)0x7fff001fef0b = t483;
    *(uint8_t*)0x7fff001fef0a = t484;
    *(uint8_t*)0x7fff001fef09 = t485;
    *(uint64_t*)0x7fff001fef08 = v8129;

    // 0x1800559e2: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t486;
    *(uint8_t*)0x7fff001fef36 = t487;
    *(uint8_t*)0x7fff001fef35 = t488;
    *(uint8_t*)0x7fff001fef34 = t489;
    *(uint8_t*)0x7fff001fef33 = t490;
    *(uint8_t*)0x7fff001fef32 = t491;
    *(uint8_t*)0x7fff001fef31 = t492;
    *(uint64_t*)0x7fff001fef30 = v8164;

    // 0x180055a02: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v8199;

    // 0x180055a11: mov edx, ecx
    *(bytes<0>*)<sym> = t493;

    // 0x180055a13: and edx, 0x7ffff
    *(bytes<0>*)<sym> = t494;

    // 0x180055a19: add edx, edx
    *(bytes<0>*)<sym> = t495;

    // 0x180055a1b: and ecx, 0xfff80000
    *(bytes<0>*)<sym> = t496;

    // 0x180055a21: lea edx, [rdx + rcx*2]
    *(bytes<0>*)<sym> = t497;

    // 0x180055a24: movzx esi, byte ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t498;

    // 0x180055a2b: add edx, esi
    *(bytes<0>*)<sym> = t499;

    // 0x180055a72: mov qword ptr [r12 + 0x138], rdi
    *(uint8_t*)0x7fff001fef7f = t500;
    *(uint8_t*)0x7fff001fef7e = t501;
    *(uint8_t*)0x7fff001fef7d = t502;
    *(uint8_t*)0x7fff001fef7c = t503;
    *(uint8_t*)0x7fff001fef7b = t504;
    *(uint8_t*)0x7fff001fef7a = t505;
    *(uint8_t*)0x7fff001fef79 = t506;
    *(uint64_t*)0x7fff001fef78 = v8339;

    // 0x180055ac2: mov qword ptr [r12 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v8404;

    // 0x180055b0d: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v8485;

    // 0x1803b3192: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x31;
    *(uint64_t*)0x7fff001fee38 = 0x1803b3197;

    // 0x1803b319f: call 0x180059c02
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x31;
    *(uint64_t*)0x7fff001feff8 = 0x1803b31a4;

    // 0x180059c02: push r15
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v8732;

    // 0x180059c04: push r14
    *(uint8_t*)0x7fff001fefef = t507;
    *(uint8_t*)0x7fff001fefee = t508;
    *(uint8_t*)0x7fff001fefed = t509;
    *(uint8_t*)0x7fff001fefec = t510;
    *(uint8_t*)0x7fff001fefeb = t511;
    *(uint8_t*)0x7fff001fefea = t512;
    *(uint8_t*)0x7fff001fefe9 = t513;
    *(uint64_t*)0x7fff001fefe8 = v8736;

    // 0x180059c06: push r13
    *(uint8_t*)0x7fff001fefe7 = t514;
    *(uint8_t*)0x7fff001fefe6 = t515;
    *(uint8_t*)0x7fff001fefe5 = t516;
    *(uint8_t*)0x7fff001fefe4 = t517;
    *(uint8_t*)0x7fff001fefe3 = t518;
    *(uint8_t*)0x7fff001fefe2 = t519;
    *(uint8_t*)0x7fff001fefe1 = t520;
    *(uint64_t*)0x7fff001fefe0 = v8756;

    // 0x180059c08: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v8746;

    // 0x180059c0a: push rsi
    *(uint8_t*)0x7fff001fefd7 = t521;
    *(uint8_t*)0x7fff001fefd6 = t522;
    *(uint8_t*)0x7fff001fefd5 = t523;
    *(uint8_t*)0x7fff001fefd4 = t524;
    *(uint8_t*)0x7fff001fefd3 = t525;
    *(uint8_t*)0x7fff001fefd2 = t526;
    *(uint8_t*)0x7fff001fefd1 = t527;
    *(uint64_t*)0x7fff001fefd0 = v8752;

    // 0x180059c0b: push rdi
    *(uint8_t*)0x7fff001fefcf = t528;
    *(uint8_t*)0x7fff001fefce = t529;
    *(uint8_t*)0x7fff001fefcd = t530;
    *(uint8_t*)0x7fff001fefcc = t531;
    *(uint8_t*)0x7fff001fefcb = t532;
    *(uint8_t*)0x7fff001fefca = t533;
    *(uint8_t*)0x7fff001fefc9 = t534;
    *(uint64_t*)0x7fff001fefc8 = v8710;

    // 0x180059c0c: push rbp
    *(uint8_t*)0x7fff001fefc7 = t535;
    *(uint8_t*)0x7fff001fefc6 = t536;
    *(uint8_t*)0x7fff001fefc5 = t537;
    *(uint8_t*)0x7fff001fefc4 = t538;
    *(uint8_t*)0x7fff001fefc3 = t539;
    *(uint8_t*)0x7fff001fefc2 = t540;
    *(uint8_t*)0x7fff001fefc1 = t541;
    *(uint64_t*)0x7fff001fefc0 = v8766;

    // 0x180059c0d: push rbx
    *(uint8_t*)0x7fff001fefbf = t542;
    *(uint8_t*)0x7fff001fefbe = t543;
    *(uint8_t*)0x7fff001fefbd = t544;
    *(uint8_t*)0x7fff001fefbc = t545;
    *(uint8_t*)0x7fff001fefbb = t546;
    *(uint8_t*)0x7fff001fefba = t547;
    *(uint8_t*)0x7fff001fefb9 = t548;
    *(uint64_t*)0x7fff001fefb8 = v8744;

    // 0x180059c1c: mov qword ptr [rsp + 0x28], rcx
    *(uint8_t*)0x7fff001fef8f = t549;
    *(uint8_t*)0x7fff001fef8e = t550;
    *(uint8_t*)0x7fff001fef8d = t551;
    *(uint8_t*)0x7fff001fef8c = t552;
    *(uint8_t*)0x7fff001fef8b = t553;
    *(uint8_t*)0x7fff001fef8a = t554;
    *(uint8_t*)0x7fff001fef89 = t555;
    *(uint64_t*)0x7fff001fef88 = v8724;

    // 0x180059c3c: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180059c83: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefb7 = t556;
    *(uint8_t*)0x7fff001fefb6 = t557;
    *(uint8_t*)0x7fff001fefb5 = t558;
    *(uint8_t*)0x7fff001fefb4 = t559;
    *(uint8_t*)0x7fff001fefb3 = t560;
    *(uint8_t*)0x7fff001fefb2 = t561;
    *(uint8_t*)0x7fff001fefb1 = t562;
    *(uint64_t*)0x7fff001fefb0 = v9009;

    // 0x180059cdf: mov qword ptr [rsp + 0x48], r8
    *(uint8_t*)0x7fff001fefaf = t563;
    *(uint8_t*)0x7fff001fefae = t564;
    *(uint8_t*)0x7fff001fefad = t565;
    *(uint8_t*)0x7fff001fefac = t566;
    *(uint8_t*)0x7fff001fefab = t567;
    *(uint8_t*)0x7fff001fefaa = t568;
    *(uint8_t*)0x7fff001fefa9 = t569;
    *(uint64_t*)0x7fff001fefa8 = v9079;

    // 0x180059cfc: mov qword ptr [rsp + 0x40], rdx
    *(uint8_t*)0x7fff001fefa7 = t570;
    *(uint8_t*)0x7fff001fefa6 = t571;
    *(uint8_t*)0x7fff001fefa5 = t572;
    *(uint8_t*)0x7fff001fefa4 = t573;
    *(uint8_t*)0x7fff001fefa3 = t574;
    *(uint8_t*)0x7fff001fefa2 = t575;
    *(uint8_t*)0x7fff001fefa1 = t576;
    *(uint64_t*)0x7fff001fefa0 = v9105;

    // 0x180059d19: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fef9f = t577;
    *(uint8_t*)0x7fff001fef9e = t578;
    *(uint8_t*)0x7fff001fef9d = t579;
    *(uint8_t*)0x7fff001fef9c = t580;
    *(uint8_t*)0x7fff001fef9b = t581;
    *(uint8_t*)0x7fff001fef9a = t582;
    *(uint8_t*)0x7fff001fef99 = t583;
    *(uint64_t*)0x7fff001fef98 = v9132;

    // 0x180059d36: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef97 = t584;
    *(uint8_t*)0x7fff001fef96 = t585;
    *(uint8_t*)0x7fff001fef95 = t586;
    *(uint8_t*)0x7fff001fef94 = t587;
    *(uint8_t*)0x7fff001fef93 = t588;
    *(uint8_t*)0x7fff001fef92 = t589;
    *(uint8_t*)0x7fff001fef91 = t590;
    *(uint64_t*)0x7fff001fef90 = v9159;

    // 0x180059d6b: call qword ptr [rsp + 0x40]
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x80;
    *(uint8_t*)0x7fff001fef5a = 0x5;
    *(uint8_t*)0x7fff001fef59 = 0x9d;
    *(uint64_t*)0x7fff001fef58 = 0x180059d6f;

    // 0xc3980bd1812f8f62: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t591;
    *(uint8_t*)0x8a36a70b037c7729 = t591;

    // 0xc3980bd1812f8f64: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t592;
    *(uint8_t*)0x8a36a70b037c7729 = t592;

    // 0xc3980bd1812f8f66: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t593;
    *(uint8_t*)0x8a36a70b037c7729 = t593;

    // 0xc3980bd1812f8f68: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t594;
    *(uint8_t*)0x8a36a70b037c7729 = t594;

    // 0xc3980bd1812f8f6a: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t595;
    *(uint8_t*)0x8a36a70b037c7729 = t595;

    // 0xc3980bd1812f8f6c: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t596;
    *(uint8_t*)0x8a36a70b037c7729 = t596;

    // 0xc3980bd1812f8f6e: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t597;
    *(uint8_t*)0x8a36a70b037c7729 = t597;

    // 0xc3980bd1812f8f70: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t598;
    *(uint8_t*)0x8a36a70b037c7729 = t598;

    // 0xc3980bd1812f8f72: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t599;
    *(uint8_t*)0x8a36a70b037c7729 = t599;

    // 0xc3980bd1812f8f74: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t600;
    *(uint8_t*)0x8a36a70b037c7729 = t600;

    // 0xc3980bd1812f8f76: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t601;
    *(uint8_t*)0x8a36a70b037c7729 = t601;

    // 0xc3980bd1812f8f78: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t602;
    *(uint8_t*)0x8a36a70b037c7729 = t602;

    // 0xc3980bd1812f8f7a: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t603;
    *(uint8_t*)0x8a36a70b037c7729 = t603;

    // 0xc3980bd1812f8f7c: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t604;
    *(uint8_t*)0x8a36a70b037c7729 = t604;

    // 0xc3980bd1812f8f7e: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t605;
    *(uint8_t*)0x8a36a70b037c7729 = t605;

    // 0xc3980bd1812f8f80: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t606;
    *(uint8_t*)0x8a36a70b037c7729 = t606;

    // 0xc3980bd1812f8f82: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t607;
    *(uint8_t*)0x8a36a70b037c7729 = t607;

    // 0xc3980bd1812f8f84: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t608;
    *(uint8_t*)0x8a36a70b037c7729 = t608;

    // 0xc3980bd1812f8f86: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t609;
    *(uint8_t*)0x8a36a70b037c7729 = t609;

    // 0xc3980bd1812f8f88: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t610;
    *(uint8_t*)0x8a36a70b037c7729 = t610;

    // 0xc3980bd1812f8f8a: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t611;
    *(uint8_t*)0x8a36a70b037c7729 = t611;

    // 0xc3980bd1812f8f8c: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t612;
    *(uint8_t*)0x8a36a70b037c7729 = t612;

    // 0xc3980bd1812f8f8e: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t613;
    *(uint8_t*)0x8a36a70b037c7729 = t613;

    // 0xc3980bd1812f8f90: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t614;
    *(uint8_t*)0x8a36a70b037c7729 = t614;

    // 0xc3980bd1812f8f92: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t615;
    *(uint8_t*)0x8a36a70b037c7729 = t615;

    // 0xc3980bd1812f8f94: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t616;
    *(uint8_t*)0x8a36a70b037c7729 = t616;

    // 0xc3980bd1812f8f96: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t617;
    *(uint8_t*)0x8a36a70b037c7729 = t617;

    // 0xc3980bd1812f8f98: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t618;
    *(uint8_t*)0x8a36a70b037c7729 = t618;

    // 0xc3980bd1812f8f9a: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t619;
    *(uint8_t*)0x8a36a70b037c7729 = t619;

    // 0xc3980bd1812f8f9c: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t620;
    *(uint8_t*)0x8a36a70b037c7729 = t620;

    // 0xc3980bd1812f8f9e: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t621;
    *(uint8_t*)0x8a36a70b037c7729 = t621;

    // 0xc3980bd1812f8fa0: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t622;
    *(uint8_t*)0x8a36a70b037c7729 = t622;

    // 0xc3980bd1812f8fa2: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t623;
    *(uint8_t*)0x8a36a70b037c7729 = t623;

    // 0xc3980bd1812f8fa4: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t624;
    *(uint8_t*)0x8a36a70b037c7729 = t624;

    // 0xc3980bd1812f8fa6: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t625;
    *(uint8_t*)0x8a36a70b037c7729 = t625;

    // 0xc3980bd1812f8fa8: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t626;
    *(uint8_t*)0x8a36a70b037c7729 = t626;

    // 0xc3980bd1812f8faa: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t627;
    *(uint8_t*)0x8a36a70b037c7729 = t627;

    // 0xc3980bd1812f8fac: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t628;
    *(uint8_t*)0x8a36a70b037c7729 = t628;

    // 0xc3980bd1812f8fae: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t629;
    *(uint8_t*)0x8a36a70b037c7729 = t629;

    // 0xc3980bd1812f8fb0: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t630;
    *(uint8_t*)0x8a36a70b037c7729 = t630;

    // 0xc3980bd1812f8fb2: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t631;
    *(uint8_t*)0x8a36a70b037c7729 = t631;

    // 0xc3980bd1812f8fb4: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t632;
    *(uint8_t*)0x8a36a70b037c7729 = t632;

    // 0xc3980bd1812f8fb6: add byte ptr [rax], al
    *(uint8_t*)0x8a36a70b037c7729 = t633;
    *(uint8_t*)0x8a36a70b037c7729 = t633;
```
