# Devirtualized pseudocode — chain bdll_1803e3b60

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e3b60` |
| seed | `0x282e5d1486765d6f` |
| insns_emulated | `4000` |
| expected_insns | `1385` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1804c1e3c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3282 |
| raw mem_writes | 7634 |
| stmts after lifting | 10916 |
| constant-only writes before fold | 9070 |
| constant-only writes after fold  | 9070 |
| byte-stores coalesced | 598 |
| stmts killed by DCE | 3486 |
| CSE duplicate RHS avoided | 45 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.24 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feac0
   rip = 0x1804c1e3f
```

## CSE common sub-expressions

```
    t1 = (v3033 * v2925)
    t2 = (v3039 & v3035)
    t3 = (v3059 & v3022)
    t4 = (v3075 >> 0x28)
    t5 = zext<?>(v3092)
    t6 = (v3093 << 0x28)
    t7 = (v3061 - v2895)
    t8 = (v3108 + v3101)
    t9 = (v3407 - v3409)
   t10 = (v3534 - v2895)
   t11 = (v3536 + v3527)
   t12 = (v3552 + v3544)
   t13 = (v3575 & v3583)
   t14 = zext<?>(v3630)
   t15 = (v3631 << 0x28)
   t16 = (v3585 - v3596)
   t17 = (v3646 + v3639)
   t18 = (v3662 * v2805)
   t19 = zext<?>(v3732)
   t20 = (v3754 >> 0xc)
   t21 = zext<?>(v3774)
   t22 = zext<?>(v3810)
   t23 = zext<?>(v3813)
   t24 = zext<?>(v3821)
   t25 = zext<?>(v3829)
   t26 = zext<?>(v3846)
   t27 = zext<?>(v3849)
   t28 = zext<?>(v3859)
   t29 = zext<?>(v3911)
   t30 = zext<?>(v3935)
   t31 = zext<?>(v3943)
   t32 = zext<?>(v3951)
   t33 = zext<?>(v3970)
   t34 = zext<?>(v3973)
   t35 = (v3968 >> 0x19)
   t36 = concat(extract<63:8>(v3988), 0x0)
   t37 = concat(extract<63:8>(v3860), 0x1)
   t38 = concat(extract<63:8>(v4081), 0x0)
   t39 = concat(extract<63:8>(v3974), extract<7:0>(v3973))
   t40 = zext<?>(v4176)
   t41 = zext<?>(v4179)
   t42 = zext<?>(v4187)
   t43 = zext<?>(v4195)
   t44 = zext<?>(v4204)
   t45 = zext<?>(v4213)
   t46 = (v4264 - v4255)
   t47 = (v4274 + v4266)
   t48 = (v4255 + v4079)
   t49 = (v4290 + v4286)
   t50 = (v4326 - v4319)
   t51 = (v4336 + v4328)
   t52 = (v4319 + v4079)
   t53 = (v4350 + v4346)
   t54 = (v4875 * v2925)
   t55 = (v4883 ^ v4881)
   t56 = (v4887 * v4881)
   t57 = (v4898 >> 0x3c)
   t58 = (v4907 >> 0x20)
   t59 = (v4909 >> (zext<64>(extract<7:0>(v4900)) & 0x3f))
   t60 = (v4925 ^ v4923)
   t61 = (v4927 * v4923)
   t62 = (v4938 >> 0x3c)
   t63 = (v4947 >> 0x20)
   t64 = (v4949 >> (zext<64>(extract<7:0>(v4940)) & 0x3f))
   t65 = (v4916 ^ v4894)
   t66 = (v4963 * v4881)
   t67 = (v4956 ^ v4934)
   t68 = (v4974 * v4923)
   t69 = (v4970 ^ v4981)
   t70 = (v4992 ^ v4985)
   t71 = (v5014 ^ v5001)
   t72 = (v5016 * v5001)
   t73 = (v5027 >> 0x3c)
   t74 = (v5036 >> 0x20)
   t75 = (v5038 >> (zext<64>(extract<7:0>(v5029)) & 0x3f))
   t76 = (v5045 ^ v5023)
   t77 = (v5052 * v5001)
   t78 = (v5059 ^ v4981)
   t79 = (v5083 ^ v5063)
   t80 = (v5085 | v4994)
   t81 = concat(0x0, ((v5140 == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v5144)
   t83 = (v5156 ^ v5154)
   t84 = (v5158 * v5154)
   t85 = (v5169 >> 0x3c)
   t86 = (v5178 >> 0x20)
   t87 = (v5180 >> (zext<64>(extract<7:0>(v5171)) & 0x3f))
   t88 = (v5187 ^ v5165)
   t89 = (v5194 * v5154)
   t90 = (v5201 ^ v5070)
   t91 = concat(0x0, ((v5227 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v5231)
   t93 = (v5250 * v2831)
   t94 = (v5252 - v5243)
   t95 = (v5275 + v5267)
   t96 = zext<?>(v5410)
   t97 = (v5120 * v5411)
   t98 = (v5429 + v5112)
   t99 = (v5400 * v5411)
  t100 = (v5441 + v5112)
  t101 = concat(extract<63:8>(v6256), 0x1)
  t102 = zext<?>(v6367)
  t103 = concat(extract<63:8>(v6368), 0x1)
  t104 = (v6604 ^ v6600)
  t105 = (v6606 * v6600)
  t106 = (v6617 >> 0x3c)
  t107 = (v6626 >> 0x20)
  t108 = (v6628 >> (zext<64>(extract<7:0>(v6619)) & 0x3f))
  t109 = (v6644 ^ v6642)
  t110 = (v6648 * v6642)
  t111 = (v6659 >> 0x3c)
  t112 = (v6668 >> 0x20)
  t113 = (v6670 >> (zext<64>(extract<7:0>(v6661)) & 0x3f))
  t114 = (v6635 ^ v6613)
  t115 = (v6677 ^ v6655)
  t116 = (v6691 * v6642)
  t117 = (v6684 * v6600)
  t118 = (v6739 ^ v6698)
  t119 = concat(0x0, ((v6765 == 1) ? 0x1 : 0x0))
  t120 = (v6778 ^ v6776)
  t121 = (v6782 * v6776)
  t122 = (v6793 >> 0x3c)
  t123 = (v6802 >> 0x20)
  t124 = (v6804 >> (zext<64>(extract<7:0>(v6795)) & 0x3f))
  t125 = (v6811 ^ v6789)
  t126 = (v6818 * v6776)
  t127 = (v6825 ^ v6698)
  t128 = concat(0x0, ((v6851 == 1) ? 0x1 : 0x0))
  t129 = (v6868 ^ v6866)
  t130 = (v6870 * v6866)
  t131 = (v6881 >> 0x3c)
  t132 = (v6890 >> 0x20)
  t133 = (v6892 >> (zext<64>(extract<7:0>(v6883)) & 0x3f))
  t134 = (v6899 ^ v6877)
  t135 = (v6916 * v6866)
  t136 = zext<?>(v6927)
  t137 = concat(extract<63:8>(v6928), (((v6765 == 1) ? 0x1 : 0x0) & ((v6851 == 1) ? 0x1 : 0x0)))
  t138 = (v6923 ^ v6698)
  t139 = concat(0x0, ((v6970 == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v6974)
  t141 = (v6986 ^ v6984)
  t142 = (v6988 * v6984)
  t143 = (v6999 >> 0x3c)
  t144 = (v7008 >> 0x20)
  t145 = (v7010 >> (zext<64>(extract<7:0>(v7001)) & 0x3f))
  t146 = (v7017 ^ v6995)
  t147 = (v7058 * v6984)
  t148 = (v7065 ^ v6698)
  t149 = (v7110 ^ v7112)
  t150 = (v7114 * v7112)
  t151 = (v7125 >> 0x3c)
  t152 = (v7134 >> 0x20)
  t153 = (v7136 >> (zext<64>(extract<7:0>(v7127)) & 0x3f))
  t154 = (v7150 + v7102)
  t155 = (v7143 ^ v7121)
  t156 = (v7160 * v7112)
  t157 = (v7167 ^ v4981)
  t158 = (v7253 + v7245)
  t159 = (v7381 - v7363)
  t160 = (v7383 + v7422)
  t161 = zext<?>(v7463)
  t162 = zext<?>(v7466)
  t163 = zext<?>(v7474)
  t164 = zext<?>(v7477)
  t165 = zext<?>(v7485)
  t166 = zext<?>(v7493)
  t167 = zext<?>(v7496)
  t168 = zext<?>(v7504)
  t169 = zext<?>(v7507)
  t170 = zext<?>(v7515)
  t171 = zext<?>(v7523)
  t172 = zext<?>(v7531)
  t173 = zext<?>(v7534)
  t174 = zext<?>(v7542)
  t175 = zext<?>(v7550)
  t176 = zext<?>(v7553)
  t177 = zext<?>(v7561)
  t178 = zext<?>(v7569)
  t179 = zext<?>(v7572)
  t180 = concat(extract<63:8>(v7573), (extract<7:0>(v7572) & 0xf))
  t181 = zext<?>(v7587)
  t182 = zext<?>(v7592)
  t183 = concat(extract<63:8>(v7593), (extract<7:0>(v7592) ^ (extract<7:0>(v7572) & 0xf)))
  t184 = concat(extract<63:8>(v7593), ((extract<7:0>(v7592) ^ (extract<7:0>(v7572) & 0xf)) ^ extract<7:0>(v7561)))
  t185 = zext<?>(v7631)
  t186 = concat(0x0, (0x2 | extract<7:0>((v7590 * 0x4))))
  t187 = concat(0x0, ((0x2 | extract<7:0>((v7590 * 0x4))) ^ ((extract<7:0>(v7592) ^ (extract<7:0>(v7572) & 0xf)) ^ extract<7:0>(v7561))))
  t188 = zext<?>(v7649)
  t189 = zext<?>(v7652)
  t190 = zext<?>(v7661)
  t191 = zext<?>(v7664)
  t192 = zext<?>(v7672)
  t193 = zext<?>(v7675)
  t194 = zext<?>(v7683)
  t195 = zext<?>(v7691)
  t196 = zext<?>(v7694)
  t197 = zext<?>(v7702)
  t198 = zext<?>(v7705)
  t199 = zext<?>(v7713)
  t200 = zext<?>(v7721)
  t201 = concat(extract<63:8>(v7729), (extract<7:0>(v7729) & 0x7f))
  t202 = concat(extract<63:8>(v7738), (extract<7:0>(v7738) & 0x7f))
  t203 = concat(extract<63:8>(v7738), ((extract<7:0>(v7738) & 0x7f) ^ (extract<7:0>(v7729) & 0x7f)))
  t204 = concat(extract<63:8>(v7738), (((extract<7:0>(v7738) & 0x7f) ^ (extract<7:0>(v7729) & 0x7f)) ^ extract<7:0>(v7721)))
  t205 = concat(extract<63:8>(v7590), (extract<7:0>(v7590) << 0x5))
  t206 = concat(extract<63:8>(v7590), ((extract<7:0>(v7590) << 0x5) | 0x2))
  t207 = concat(extract<63:8>(v7590), (((extract<7:0>(v7590) << 0x5) | 0x2) ^ (((extract<7:0>(v7738) & 0x7f) ^ (extract<7:0>(v7729) & 0x7f)) ^ extract<7:0>(v7721))))
  t208 = zext<?>(v7898)
  t209 = zext<?>(v7901)
  t210 = zext<?>(v7910)
  t211 = zext<?>(v7913)
  t212 = (v7921 >> 0x4)
  t213 = zext<?>(v7930)
  t214 = zext<?>(v7933)
  t215 = (v7941 >> 0x11)
  t216 = zext<?>(v7950)
  t217 = concat(extract<63:8>(v7951), (extract<7:0>(v7943) ^ extract<7:0>(v7933)))
  t218 = zext<?>(v7960)
  t219 = concat(extract<63:8>(v7923), (extract<7:0>(v7923) ^ extract<7:0>(v7960)))
  t220 = concat(extract<63:8>(v7923), ((extract<7:0>(v7923) ^ extract<7:0>(v7960)) << 0x5))
  t221 = concat(extract<63:8>(v7923), (((extract<7:0>(v7923) ^ extract<7:0>(v7960)) << 0x5) | 0x2))
  t222 = concat(extract<63:8>(v7923), ((((extract<7:0>(v7923) ^ extract<7:0>(v7960)) << 0x5) | 0x2) ^ (extract<7:0>(v7943) ^ extract<7:0>(v7933))))
  t223 = zext<?>(v7997)
  t224 = zext<?>(v8000)
  t225 = zext<?>(v8008)
  t226 = zext<?>(v8016)
  t227 = (v8024 * v8017)
  t228 = (v8042 + v8034)
  t229 = (v8026 + v8052)
  t230 = (v8052 + v7867)
  t231 = (v8621 - v8623)
  t232 = (v8625 + v8633)
  t233 = (v8716 + v8633)
  t234 = (v8740 + v8732)
  t235 = (v8756 - v8694)
  t236 = (v8782 + v8633)
  t237 = (v8844 - v8846)
  t238 = (v8856 + v8848)
  t239 = (v8979 + v8973)
  t240 = zext<?>(v9269)
  t241 = zext<?>(v9279)
  t242 = (v9427 ^ v9423)
  t243 = (v9429 * v9423)
  t244 = (v9440 >> 0x3c)
  t245 = (v9449 >> 0x20)
  t246 = (v9451 >> (zext<64>(extract<7:0>(v9442)) & 0x3f))
  t247 = zext<?>(v9465)
  t248 = (v9425 ^ v9473)
  t249 = (v9475 * v9473)
  t250 = (v9486 >> 0x3c)
  t251 = (v9495 >> 0x20)
  t252 = (v9497 >> (zext<64>(extract<7:0>(v9488)) & 0x3f))
  t253 = zext<?>(v9511)
  t254 = zext<?>(v9516)
  t255 = zext<?>(v9524)
  t256 = zext<?>(v9529)
  t257 = concat(extract<63:8>(v9537), (extract<7:0>(v9529) ^ 0xdb))
  t258 = concat(extract<63:8>(v9537), ((extract<7:0>(v9529) ^ 0xdb) + 0x5b))
  t259 = zext<?>(v9556)
  t260 = zext<?>(v9559)
  t261 = zext<?>(v9567)
  t262 = concat(extract<63:8>(v9530), (extract<7:0>(v9529) ^ 0xaf))
  t263 = concat(extract<63:8>(v9530), ((extract<7:0>(v9529) ^ 0xaf) + 0x4b))
  t264 = zext<?>(v9592)
  t265 = zext<?>(v9595)
  t266 = zext<?>(v9603)
  t267 = (v9611 * v9604)
  t268 = (v9692 - v9670)
  t269 = (v9712 + v9710)
  t270 = concat(extract<63:8>(v10023), 0x1)
  t271 = concat(extract<63:8>(v16063), 0x0)
  t272 = zext<?>(v16761)
  t273 = concat(extract<63:8>(v16762), 0x1)
  t274 = (v20823 + v10065)
  t275 = extract<63:56>(v2059)
  t276 = extract<55:48>(v2059)
  t277 = extract<47:40>(v2059)
  t278 = extract<39:32>(v2059)
  t279 = extract<31:24>(v2059)
  t280 = extract<23:16>(v2059)
  t281 = extract<15:8>(v2059)
  t282 = extract<63:56>(v2050)
  t283 = extract<55:48>(v2050)
  t284 = extract<47:40>(v2050)
  t285 = extract<39:32>(v2050)
  t286 = extract<31:24>(v2050)
  t287 = extract<23:16>(v2050)
  t288 = extract<15:8>(v2050)
  t289 = extract<63:56>(v2056)
  t290 = extract<55:48>(v2056)
  t291 = extract<47:40>(v2056)
  t292 = extract<39:32>(v2056)
  t293 = extract<31:24>(v2056)
  t294 = extract<23:16>(v2056)
  t295 = extract<15:8>(v2056)
  t296 = extract<63:56>(v2048)
  t297 = extract<55:48>(v2048)
  t298 = extract<47:40>(v2048)
  t299 = extract<39:32>(v2048)
  t300 = extract<31:24>(v2048)
  t301 = extract<23:16>(v2048)
  t302 = extract<15:8>(v2048)
  t303 = extract<63:56>(v2049)
  t304 = extract<55:48>(v2049)
  t305 = extract<47:40>(v2049)
  t306 = extract<39:32>(v2049)
  t307 = extract<31:24>(v2049)
  t308 = extract<23:16>(v2049)
  t309 = extract<15:8>(v2049)
  t310 = extract<63:56>(v2055)
  t311 = extract<55:48>(v2055)
  t312 = extract<47:40>(v2055)
  t313 = extract<39:32>(v2055)
  t314 = extract<31:24>(v2055)
  t315 = extract<23:16>(v2055)
  t316 = extract<15:8>(v2055)
  t317 = extract<63:56>(v2054)
  t318 = extract<55:48>(v2054)
  t319 = extract<47:40>(v2054)
  t320 = extract<39:32>(v2054)
  t321 = extract<31:24>(v2054)
  t322 = extract<23:16>(v2054)
  t323 = extract<15:8>(v2054)
  t324 = extract<63:56>(v2051)
  t325 = extract<55:48>(v2051)
  t326 = extract<47:40>(v2051)
  t327 = extract<39:32>(v2051)
  t328 = extract<31:24>(v2051)
  t329 = extract<23:16>(v2051)
  t330 = extract<15:8>(v2051)
  t331 = extract<63:56>(v2247)
  t332 = extract<55:48>(v2247)
  t333 = extract<47:40>(v2247)
  t334 = extract<39:32>(v2247)
  t335 = extract<31:24>(v2247)
  t336 = extract<23:16>(v2247)
  t337 = extract<15:8>(v2247)
  t338 = extract<63:56>(v2058)
  t339 = extract<55:48>(v2058)
  t340 = extract<47:40>(v2058)
  t341 = extract<39:32>(v2058)
  t342 = extract<31:24>(v2058)
  t343 = extract<23:16>(v2058)
  t344 = extract<15:8>(v2058)
  t345 = extract<63:56>(v2053)
  t346 = extract<55:48>(v2053)
  t347 = extract<47:40>(v2053)
  t348 = extract<39:32>(v2053)
  t349 = extract<31:24>(v2053)
  t350 = extract<23:16>(v2053)
  t351 = extract<15:8>(v2053)
  t352 = extract<63:56>(v2057)
  t353 = extract<55:48>(v2057)
  t354 = extract<47:40>(v2057)
  t355 = extract<39:32>(v2057)
  t356 = extract<31:24>(v2057)
  t357 = extract<23:16>(v2057)
  t358 = extract<15:8>(v2057)
  t359 = extract<63:56>(v2805)
  t360 = extract<55:48>(v2805)
  t361 = extract<47:40>(v2805)
  t362 = extract<39:32>(v2805)
  t363 = extract<31:24>(v2805)
  t364 = extract<23:16>(v2805)
  t365 = extract<15:8>(v2805)
  t366 = extract<63:56>(v2831)
  t367 = extract<55:48>(v2831)
  t368 = extract<47:40>(v2831)
  t369 = extract<39:32>(v2831)
  t370 = extract<31:24>(v2831)
  t371 = extract<23:16>(v2831)
  t372 = extract<15:8>(v2831)
  t373 = extract<63:56>(v2925)
  t374 = extract<55:48>(v2925)
  t375 = extract<47:40>(v2925)
  t376 = extract<39:32>(v2925)
  t377 = extract<31:24>(v2925)
  t378 = extract<23:16>(v2925)
  t379 = extract<15:8>(v2925)
  t380 = extract<63:56>(v2942)
  t381 = extract<55:48>(v2942)
  t382 = extract<47:40>(v2942)
  t383 = extract<39:32>(v2942)
  t384 = extract<31:24>(v2942)
  t385 = extract<23:16>(v2942)
  t386 = extract<15:8>(v2942)
  t387 = extract<63:56>(v2955)
  t388 = extract<55:48>(v2955)
  t389 = extract<47:40>(v2955)
  t390 = extract<39:32>(v2955)
  t391 = extract<31:24>(v2955)
  t392 = extract<23:16>(v2955)
  t393 = extract<15:8>(v2955)
  t394 = extract<63:56>(v3041)
  t395 = extract<55:48>(v3041)
  t396 = extract<47:40>(v3041)
  t397 = extract<39:32>(v3041)
  t398 = extract<31:24>(v3041)
  t399 = extract<23:16>(v3041)
  t400 = extract<15:8>(v3041)
  t401 = (extract<31:0>(v3077) + zext<?>(v3086))
  t402 = extract<63:56>(v3411)
  t403 = extract<55:48>(v3411)
  t404 = extract<47:40>(v3411)
  t405 = extract<39:32>(v3411)
  t406 = extract<31:24>(v3411)
  t407 = extract<23:16>(v3411)
  t408 = extract<15:8>(v3411)
  t409 = extract<63:56>(v3459)
  t410 = extract<55:48>(v3459)
  t411 = extract<47:40>(v3459)
  t412 = extract<39:32>(v3459)
  t413 = extract<31:24>(v3459)
  t414 = extract<23:16>(v3459)
  t415 = extract<15:8>(v3459)
  t416 = (v3585 - v3041)
  t417 = (extract<31:0>(v3077) + zext<?>(v3624))
  t418 = extract<63:56>(v3664)
  t419 = extract<55:48>(v3664)
  t420 = extract<47:40>(v3664)
  t421 = extract<39:32>(v3664)
  t422 = extract<31:24>(v3664)
  t423 = extract<23:16>(v3664)
  t424 = extract<15:8>(v3664)
  t425 = extract<31:0>(v3668)
  t426 = extract<63:56>(v3756)
  t427 = extract<55:48>(v3756)
  t428 = extract<47:40>(v3756)
  t429 = extract<39:32>(v3756)
  t430 = extract<31:24>(v3756)
  t431 = extract<23:16>(v3756)
  t432 = extract<15:8>(v3756)
  t433 = extract<31:0>(v3756)
  t434 = (v3810 & 0x1fff)
  t435 = (v3732 & 0x1fff)
  t436 = (v3846 >> 0xd)
  t437 = (v3849 & 0x1fff)
  t438 = (0x1fff & v3849)
  t439 = (v3849 << 0xd)
  t440 = (v3943 | v3829)
  t441 = extract<31:0>(v3968)
  t442 = (v3970 >> 0x1a)
  t443 = extract<63:56>(v3988)
  t444 = extract<55:48>(v3988)
  t445 = extract<47:40>(v3988)
  t446 = extract<39:32>(v3988)
  t447 = extract<31:24>(v3988)
  t448 = extract<23:16>(v3988)
  t449 = extract<15:8>(v3988)
  t450 = extract<7:0>(v3973)
  t451 = zext<?>(v4175)
  t452 = (v4176 << 0x1a)
  t453 = (v3951 & 0x3ffffff)
  t454 = (v4187 - 0xe017b60)
  t455 = (v4179 + v4195)
  t456 = (v4204 + 0x2fb4f57e)
  t457 = extract<63:56>(v4298)
  t458 = extract<55:48>(v4298)
  t459 = extract<47:40>(v4298)
  t460 = extract<39:32>(v4298)
  t461 = extract<31:24>(v4298)
  t462 = extract<23:16>(v4298)
  t463 = extract<15:8>(v4298)
  t464 = extract<63:56>(v4358)
  t465 = extract<55:48>(v4358)
  t466 = extract<47:40>(v4358)
  t467 = extract<39:32>(v4358)
  t468 = extract<31:24>(v4358)
  t469 = extract<23:16>(v4358)
  t470 = extract<15:8>(v4358)
  t471 = extract<63:56>(v4885)
  t472 = extract<55:48>(v4885)
  t473 = extract<47:40>(v4885)
  t474 = extract<39:32>(v4885)
  t475 = extract<31:24>(v4885)
  t476 = extract<23:16>(v4885)
  t477 = extract<15:8>(v4885)
  t478 = extract<63:56>(v4981)
  t479 = extract<55:48>(v4981)
  t480 = extract<47:40>(v4981)
  t481 = extract<39:32>(v4981)
  t482 = extract<31:24>(v4981)
  t483 = extract<23:16>(v4981)
  t484 = extract<15:8>(v4981)
  t485 = extract<31:0>(v5142)
  t486 = (v5205 - v5212)
  t487 = extract<31:0>(v5229)
  t488 = ((v5227 == 1) ? 0x1 : 0x0)
  t489 = extract<63:56>(v5252)
  t490 = extract<55:48>(v5252)
  t491 = extract<47:40>(v5252)
  t492 = extract<39:32>(v5252)
  t493 = extract<31:24>(v5252)
  t494 = extract<23:16>(v5252)
  t495 = extract<15:8>(v5252)
  t496 = (v5144 & v5231)
  t497 = extract<63:56>(v5411)
  t498 = extract<55:48>(v5411)
  t499 = extract<47:40>(v5411)
  t500 = extract<39:32>(v5411)
  t501 = extract<31:24>(v5410)
  t502 = extract<23:16>(v5410)
  t503 = extract<15:8>(v5410)
  t504 = extract<31:0>(v6303)
  t505 = (v6743 - v6750)
  t506 = extract<31:0>(v6767)
  t507 = (v6829 - v6836)
  t508 = (v6948 - v6955)
  t509 = extract<31:0>(v6972)
  t510 = ((v6970 == 1) ? 0x1 : 0x0)
  t511 = extract<63:56>(v7171)
  t512 = extract<55:48>(v7171)
  t513 = extract<47:40>(v7171)
  t514 = extract<39:32>(v7171)
  t515 = extract<31:24>(v7171)
  t516 = extract<23:16>(v7171)
  t517 = extract<15:8>(v7171)
  t518 = extract<63:56>(v7383)
  t519 = extract<55:48>(v7383)
  t520 = extract<47:40>(v7383)
  t521 = extract<39:32>(v7383)
  t522 = extract<31:24>(v7383)
  t523 = extract<23:16>(v7383)
  t524 = extract<15:8>(v7383)
  t525 = extract<31:0>(v7461)
  t526 = (v7463 >> 0x6)
  t527 = (v7474 >> 0x13)
  t528 = (v7477 ^ v7466)
  t529 = (v7493 >> 0xb)
  t530 = (v7504 >> 0x18)
  t531 = (v7507 ^ v7496)
  t532 = (v7485 ^ v7515)
  t533 = (v7531 >> 0x3)
  t534 = (v7496 ^ v7534)
  t535 = (v7550 >> 0x10)
  t536 = (v7553 ^ v7542)
  t537 = (v7569 >> 0xf)
  t538 = (v7587 >> 0x1c)
  t539 = extract<31:0>((v7590 * 0x4))
  t540 = ((0x2 | extract<7:0>((v7590 * 0x4))) ^ ((extract<7:0>(v7592) ^ (extract<7:0>(v7572) & 0xf)) ^ extract<7:0>(v7561)))
  t541 = zext<?>(v7648)
  t542 = (v7649 << 0x8)
  t543 = extract<7:0>(v7523)
  t544 = zext<?>(v7660)
  t545 = (v7661 | v7652)
  t546 = extract<31:0>(v7590)
  t547 = (v7672 >> 0x14)
  t548 = (v7675 ^ v7534)
  t549 = (v7691 >> 0x8)
  t550 = (v7702 >> 0x7)
  t551 = (v7705 ^ v7694)
  t552 = (v7713 ^ v7683)
  t553 = (((extract<7:0>(v7590) << 0x5) | 0x2) ^ (((extract<7:0>(v7738) & 0x7f) ^ (extract<7:0>(v7729) & 0x7f)) ^ extract<7:0>(v7721)))
  t554 = zext<?>(v7897)
  t555 = (v7898 << 0x10)
  t556 = extract<15:0>(v7664)
  t557 = zext<?>(v7909)
  t558 = (v7910 | v7901)
  t559 = extract<31:0>(v7923)
  t560 = (v7930 ^ extract<31:0>(v7867))
  t561 = extract<31:0>(v7943)
  t562 = (extract<31:0>(v7943) ^ extract<31:0>(v7867))
  t563 = ((((extract<7:0>(v7923) ^ extract<7:0>(v7960)) << 0x5) | 0x2) ^ (extract<7:0>(v7943) ^ extract<7:0>(v7933)))
  t564 = zext<?>(v7996)
  t565 = (v7997 << 0x18)
  t566 = (v7913 & 0xffffff)
  t567 = (v8008 | v8000)
  t568 = extract<63:56>(v8987)
  t569 = extract<55:48>(v8987)
  t570 = extract<47:40>(v8987)
  t571 = extract<39:32>(v8987)
  t572 = extract<31:24>(v8987)
  t573 = extract<23:16>(v8987)
  t574 = extract<15:8>(v8987)
  t575 = (extract<31:0>(v9267) & extract<31:0>(v6972))
  t576 = (extract<31:0>(v9436) ^ extract<31:0>(v9458))
  t577 = (0x24b46cc9 * v9465)
  t578 = (extract<31:0>(v9482) ^ extract<31:0>(v9504))
  t579 = (0xe8cdce5d * v9516)
  t580 = (v9524 ^ v9511)
  t581 = extract<31:0>(v9554)
  t582 = (v9556 << (zext<32>(((extract<7:0>(v9529) ^ 0xdb) + 0x5b)) & 0x1f))
  t583 = (v9559 ^ extract<31:0>(v9554))
  t584 = extract<31:0>(v9582)
  t585 = (v9567 >> (zext<32>(((extract<7:0>(v9529) ^ 0xaf) + 0x4b)) & 0x1f))
  t586 = (v9595 ^ v9567)
  t587 = extract<63:56>(v10023)
  t588 = extract<55:48>(v10023)
  t589 = extract<47:40>(v10023)
  t590 = extract<39:32>(v10023)
  t591 = extract<31:24>(v10023)
  t592 = extract<23:16>(v10023)
  t593 = extract<15:8>(v10023)
  t594 = extract<63:56>(v10057)
  t595 = extract<55:48>(v10057)
  t596 = extract<47:40>(v10057)
  t597 = extract<39:32>(v10057)
  t598 = extract<31:24>(v10057)
  t599 = extract<23:16>(v10057)
  t600 = extract<15:8>(v10057)
  t601 = extract<63:56>(v10045)
  t602 = extract<55:48>(v10045)
  t603 = extract<47:40>(v10045)
  t604 = extract<39:32>(v10045)
  t605 = extract<31:24>(v10045)
  t606 = extract<23:16>(v10045)
  t607 = extract<15:8>(v10045)
  t608 = extract<63:56>(v10049)
  t609 = extract<55:48>(v10049)
  t610 = extract<47:40>(v10049)
  t611 = extract<39:32>(v10049)
  t612 = extract<31:24>(v10049)
  t613 = extract<23:16>(v10049)
  t614 = extract<15:8>(v10049)
  t615 = extract<63:56>(v16063)
  t616 = extract<55:48>(v16063)
  t617 = extract<47:40>(v16063)
  t618 = extract<39:32>(v16063)
  t619 = extract<31:24>(v16063)
  t620 = extract<23:16>(v16063)
  t621 = extract<15:8>(v16063)
  t622 = extract<63:56>(v10065)
  t623 = extract<55:48>(v10065)
  t624 = extract<47:40>(v10065)
  t625 = extract<39:32>(v10065)
  t626 = extract<31:24>(v10065)
  t627 = extract<23:16>(v10065)
  t628 = extract<15:8>(v10065)
  t629 = extract<63:56>(v10069)
  t630 = extract<55:48>(v10069)
  t631 = extract<47:40>(v10069)
  t632 = extract<39:32>(v10069)
  t633 = extract<31:24>(v10069)
  t634 = extract<23:16>(v10069)
  t635 = extract<15:8>(v10069)
  t636 = extract<63:56>(v10079)
  t637 = extract<55:48>(v10079)
  t638 = extract<47:40>(v10079)
  t639 = extract<39:32>(v10079)
  t640 = extract<31:24>(v10079)
  t641 = extract<23:16>(v10079)
  t642 = extract<15:8>(v10079)
  t643 = extract<31:0>(v16703)
  t644 = extract<63:56>(v16808)
  t645 = extract<55:48>(v16808)
  t646 = extract<47:40>(v16808)
  t647 = extract<39:32>(v16808)
  t648 = extract<31:24>(v16808)
  t649 = extract<23:16>(v16808)
  t650 = extract<15:8>(v16808)
  t651 = extract<63:56>(v20616)
  t652 = extract<55:48>(v20616)
  t653 = extract<47:40>(v20616)
  t654 = extract<39:32>(v20616)
  t655 = extract<31:24>(v20616)
  t656 = extract<23:16>(v20616)
  t657 = extract<15:8>(v20616)
  t658 = extract<63:56>(v20852)
  t659 = extract<55:48>(v20852)
  t660 = extract<47:40>(v20852)
  t661 = extract<39:32>(v20852)
  t662 = extract<31:24>(v20852)
  t663 = extract<23:16>(v20852)
  t664 = extract<15:8>(v20852)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e88c8d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180eed2cf: mov rbp, rsp
    rbp = v2770;

    // 0x180eed2d9: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180eed2e4: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180eed2ed: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180eed2f9: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180eed305: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180eed320: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x180eed35f: mov rax, rdx
    rax = v2871;

    // 0x180eed368: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180eed37b: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180eed38a: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180eed396: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x180eed3dd: mov rsi, rcx
    rsi = v3020;

    // 0x180eed3ed: imul r13, rdx
    r13 = t1;

    // 0x180eed3fb: and rax, r13
    rax = t2;

    // 0x180eed402: lea rdx, [rcx + r13]
    rdx = v3035;

    // 0x180eed406: and rdx, r8
    rdx = t3;

    // 0x180eed40d: mov r15, r13
    r15 = v3035;

    // 0x180eed410: shr r15, 0x28
    r15 = t4;

    // 0x180eed417: adc ecx, r15d
    rcx = t5;

    // 0x180eed41a: shl rcx, 0x28
    rcx = t6;

    // 0x180eed41e: sub rdx, r14
    rdx = t7;

    // 0x180eed421: add rdx, rcx
    rdx = t8;

    // 0x180eed43b: mov r9, rcx
    r9 = v3139;

    // 0x180eed449: mov rax, r11
    rax = v2865;

    // 0x180eed47b: mov rbx, r11
    rbx = v3221;

    // 0x180eed49f: sub rsi, rcx
    rsi = v3263;

    // 0x180eed4a2: add rcx, r8
    rcx = v3130;

    // 0x180eed4dc: sub r9, rsi
    r9 = v3332;

    // 0x180eed4ef: add rcx, rsi
    rcx = v3373;

    // 0x180eed4f6: add rcx, r8
    rcx = v3381;

    // 0x180eed50b: mov rcx, r14
    rcx = v2895;

    // 0x180eed50e: mov rax, qword ptr [rbp - 0x10]
    rax = v2955;

    // 0x180eed512: sub rcx, rax
    rcx = t9;

    // 0x180eed519: or rbx, rdi
    rbx = v3223;

    // 0x180eed527: imul rbx, rcx
    rbx = v3411;

    // 0x180eed56d: mov rdx, rax
    rdx = v3409;

    // 0x180eed570: sub rdx, r14
    rdx = t10;

    // 0x180eed573: add rdx, rcx
    rdx = t11;

    // 0x180eed580: add rax, rdx
    rax = t12;

    // 0x180eed583: mov rcx, rsi
    rcx = v3405;

    // 0x180eed58d: add r13, rsi
    r13 = v3035;

    // 0x180eed59a: and r13, rdx
    r13 = t13;

    // 0x180eed5a1: add rax, r14
    rax = v2895;

    // 0x180eed5b0: adc ecx, r15d
    rcx = t14;

    // 0x180eed5b3: shl rcx, 0x28
    rcx = t15;

    // 0x180eed5b7: sub r13, rax
    r13 = t16;

    // 0x180eed5ba: add r13, rcx
    r13 = t17;

    // 0x180eed5c7: imul rax, qword ptr [rbp - 0x40]
    rax = t18;

    // 0x180eed5cc: mov rsi, rax
    rsi = v3664;

    // 0x180eed5d3: mov r14, r8
    r14 = v3401;

    // 0x180eed5db: mov r8, r10
    r8 = v2844;

    // 0x180eed5fa: lea edx, [r14 + rsi]
    rdx = t19;

    // 0x180eed5fe: mov r10d, edx
    r10 = t19;

    // 0x180eed601: sub edx, eax
    rdx = t19;

    // 0x180eed609: mov rcx, rsi
    rcx = v3668;

    // 0x180eed60c: shr rcx, 0xc
    rcx = t20;

    // 0x180eed617: mov r9d, ecx
    r9 = t21;

    // 0x180eed637: mov eax, esi
    rax = t22;

    // 0x180eed639: and eax, ebx
    rax = t23;

    // 0x180eed63b: and r10d, ebx
    r10 = t24;

    // 0x180eed63e: and edx, ebx
    rdx = t25;

    // 0x180eed647: mov edi, esi
    rdi = t26;

    // 0x180eed649: shr edi, 0xd
    rdi = t27;

    // 0x180eed64c: lea r15d, [r11 + rdi]
    r15 = t27;

    // 0x180eed650: and edi, ebx
    rdi = t28;

    // 0x180eed666: add r15d, r8d
    r15 = t27;

    // 0x180eed669: mov r10d, r15d
    r10 = t27;

    // 0x180eed66c: and r10d, ebx
    r10 = t29;

    // 0x180eed66f: sub r15d, r9d
    r15 = t27;

    // 0x180eed672: sub r15d, ecx
    r15 = t27;

    // 0x180eed675: and ebx, r15d
    rbx = t30;

    // 0x180eed678: shl r15d, 0xd
    r15 = t31;

    // 0x180eed67c: or r15d, edx
    r15 = t32;

    // 0x180eed67f: mov rsi, r14
    rsi = v3681;

    // 0x180eed686: mov rax, qword ptr [rbp - 0x48]
    rax = v3664;

    // 0x180eed68a: mov edx, eax
    rdx = t33;

    // 0x180eed68c: shr edx, 0x1a
    rdx = t34;

    // 0x180eed692: shr rax, 0x19
    rax = t35;

    // 0x180eed6a8: seta al
    rax = t36;

    // 0x180eed6b5: sete dil
    rdi = t37;

    // 0x180eed6d6: mov r10, qword ptr [rbp - 0x10]
    r10 = v2955;

    // 0x180eed6da: mov rax, qword ptr [rbp - 0x28]
    rax = v3459;

    // 0x180eed6e3: seta al
    rax = t38;

    // 0x180eed6ff: add dl, r14b
    rdx = t39;

    // 0x180eed702: add dl, r8b
    rdx = t39;

    // 0x180eed705: sub dl, cl
    rdx = t39;

    // 0x180eed707: movzx eax, dl
    rax = t40;

    // 0x180eed70a: shl eax, 0x1a
    rax = t41;

    // 0x180eed70d: and r15d, 0x3ffffff
    r15 = t42;

    // 0x180eed714: sub r15d, r12d
    r15 = t43;

    // 0x180eed717: add eax, r15d
    rax = t44;

    // 0x180eed71a: add eax, 0x2fb4f57e
    rax = t45;

    // 0x180eed72e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3596;

    // 0x180eed741: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v2844;

    // 0x180eed74b: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3411;

    // 0x180eed74f: mov rax, rdi
    rax = v4262;

    // 0x180eed752: sub rax, rdx
    rax = t46;

    // 0x180eed75f: add rcx, rax
    rcx = t47;

    // 0x180eed762: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3430;

    // 0x180eed766: imul rcx, rsi
    rcx = v4276;

    // 0x180eed76a: add rdx, r10
    rdx = t48;

    // 0x180eed76d: add rdx, rcx
    rdx = t49;

    // 0x180eed781: mov rdx, rdi
    rdx = v4262;

    // 0x180eed784: sub rdx, rcx
    rdx = t50;

    // 0x180eed791: add rax, rdx
    rax = t51;

    // 0x180eed794: imul rax, rsi
    rax = v4338;

    // 0x180eed798: add rcx, r10
    rcx = t52;

    // 0x180eed79b: add rcx, rax
    rcx = t53;

    // 0x180eed7af: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3163;

    // 0x180eed7b6: mov r8, rax
    r8 = v4379;

    // 0x180eed7d7: mov r9, qword ptr [rbp - 0x68]
    r9 = v2968;

    // 0x180eed7db: mov rsi, r9
    rsi = v4421;

    // 0x180eed7de: xor rsi, rdx
    rsi = v4419;

    // 0x180eed7e5: mov rcx, rsi
    rcx = v4432;

    // 0x180eed7ec: mov rdi, rsi
    rdi = v4432;

    // 0x180eed7f9: mov r10, rdi
    r10 = v4461;

    // 0x180eed806: mov rdi, r9
    rdi = v4421;

    // 0x180eed809: mov r11, r9
    r11 = v4421;

    // 0x180eed80c: xor rdi, rsi
    rdi = v4470;

    // 0x180eed813: mov rcx, rdi
    rcx = v4483;

    // 0x180eed81a: mov r9, rdi
    r9 = v4483;

    // 0x180eed82f: mov rcx, rbx
    rcx = v4253;

    // 0x180eed848: mov r12, rbx
    r12 = v4253;

    // 0x180eed857: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3161;

    // 0x180eed887: mov rdi, r11
    rdi = v4474;

    // 0x180eed88a: xor rdi, rsi
    rdi = v4616;

    // 0x180eed891: mov rcx, rdi
    rcx = v4627;

    // 0x180eed898: mov r9, rdi
    r9 = v4627;

    // 0x180eed8d5: mov rdi, r11
    rdi = v4474;

    // 0x180eed8d8: xor rdi, rsi
    rdi = v4718;

    // 0x180eed8df: mov rcx, rdi
    rcx = v4729;

    // 0x180eed8e6: mov r9, rdi
    r9 = v4729;

    // 0x180eed92c: imul rax, rcx
    rax = v4411;

    // 0x180eed957: imul rax, qword ptr [rbp - 0x118]
    rax = t54;

    // 0x180eed969: mov r10, rax
    r10 = v4877;

    // 0x180eed96c: mov rsi, rax
    rsi = v4877;

    // 0x180eed96f: xor r10, r9
    r10 = t55;

    // 0x180eed972: imul r10, r9
    r10 = t56;

    // 0x180eed976: mov rcx, r10
    rcx = v4894;

    // 0x180eed979: shr rcx, 0x3c
    rcx = t57;

    // 0x180eed97d: mov rax, r10
    rax = v4894;

    // 0x180eed980: shr rax, 0x20
    rax = t58;

    // 0x180eed984: shr rax, cl
    rax = t59;

    // 0x180eed991: mov r14, rsi
    r14 = v4885;

    // 0x180eed994: xor r14, r11
    r14 = t60;

    // 0x180eed997: imul r14, r11
    r14 = t61;

    // 0x180eed99b: mov rcx, r14
    rcx = v4934;

    // 0x180eed99e: shr rcx, 0x3c
    rcx = t62;

    // 0x180eed9a2: mov rdi, r14
    rdi = v4934;

    // 0x180eed9a5: shr rdi, 0x20
    rdi = t63;

    // 0x180eed9a9: shr rdi, cl
    rdi = t64;

    // 0x180eed9ac: xor rax, r10
    rax = t65;

    // 0x180eed9af: imul rax, r9
    rax = t66;

    // 0x180eed9b3: xor rdi, r14
    rdi = t67;

    // 0x180eed9b6: imul rdi, r11
    rdi = t68;

    // 0x180eed9ba: xor rax, rdi
    rax = t69;

    // 0x180eed9c7: xor r9, rax
    r9 = t70;

    // 0x180eed9d8: mov r10, rsi
    r10 = v4885;

    // 0x180eed9db: xor r10, rax
    r10 = t71;

    // 0x180eed9de: imul r10, rax
    r10 = t72;

    // 0x180eed9e2: mov rcx, r10
    rcx = v5023;

    // 0x180eed9e5: shr rcx, 0x3c
    rcx = t73;

    // 0x180eed9e9: mov r11, r10
    r11 = v5023;

    // 0x180eed9ec: shr r11, 0x20
    r11 = t74;

    // 0x180eed9f0: shr r11, cl
    r11 = t75;

    // 0x180eed9f3: xor r11, r10
    r11 = t76;

    // 0x180eed9f6: imul r11, rax
    r11 = t77;

    // 0x180eed9fa: xor r11, rdi
    r11 = t78;

    // 0x180eed9fd: mov r8, rdi
    r8 = v4981;

    // 0x180eeda0e: xor rax, r11
    rax = t79;

    // 0x180eeda11: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3253;

    // 0x180eeda1c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2871;

    // 0x180eeda39: or rax, r9
    rax = t80;

    // 0x180eeda3c: sete cl
    rcx = t81;

    // 0x180eeda3f: mov r11d, ecx
    r11 = t82;

    // 0x180eeda52: mov r9, rsi
    r9 = v4885;

    // 0x180eeda55: xor r9, rax
    r9 = t83;

    // 0x180eeda58: imul r9, rax
    r9 = t84;

    // 0x180eeda5c: mov rcx, r9
    rcx = v5165;

    // 0x180eeda5f: shr rcx, 0x3c
    rcx = t85;

    // 0x180eeda63: mov r10, r9
    r10 = v5165;

    // 0x180eeda66: shr r10, 0x20
    r10 = t86;

    // 0x180eeda6a: shr r10, cl
    r10 = t87;

    // 0x180eeda6d: xor r10, r9
    r10 = t88;

    // 0x180eeda70: imul r10, rax
    r10 = t89;

    // 0x180eeda74: xor r10, r8
    r10 = t90;

    // 0x180eeda86: sete cl
    rcx = t91;

    // 0x180eeda89: mov esi, ecx
    rsi = t92;

    // 0x180eedaa8: imul rcx, qword ptr [rbp - 0x110]
    rcx = t93;

    // 0x180eedab7: sub rcx, rax
    rcx = t94;

    // 0x180eedac4: add r9, rcx
    r9 = t95;

    // 0x180eedad4: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2863;

    // 0x180eedadf: add rcx, r9
    rcx = v5287;

    // 0x180eedaf6: mov rax, qword ptr [rbp - 0x30]
    rax = v3163;

    // 0x180eedb1a: imul r9, qword ptr [rbp - 0x10]
    r9 = v5341;

    // 0x180eedb2c: mov rdx, r12
    rdx = v4555;

    // 0x180eedb42: mov ecx, r11d
    rcx = t82;

    // 0x180eedb45: and ecx, esi
    rcx = t96;

    // 0x180eedb4b: imul r13, rcx
    r13 = t97;

    // 0x180eedb4f: add r13, r14
    r13 = t98;

    // 0x180eedb52: imul r9, rcx
    r9 = t99;

    // 0x180eedb56: add r9, r14
    r9 = t100;

    // 0x180eedb59: sub r13, r15
    r13 = v5433;

    // 0x180eedb5c: mov r11, r13
    r11 = v5453;

    // 0x180eedb66: lea rsi, [r15 + rcx]
    rsi = v5463;

    // 0x180eedb75: add rcx, rax
    rcx = v5463;

    // 0x180eedb7f: sub r9, rax
    r9 = v5445;

    // 0x180eedb82: mov r12, r9
    r12 = v5501;

    // 0x180eedba0: mov r15, qword ptr [rbp - 0x68]
    r15 = v2968;

    // 0x180eedba8: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3161;

    // 0x180eedbcf: mov rdi, rdx
    rdi = v5568;

    // 0x180eedbdc: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3405;

    // 0x180eedbe3: mov r10, rsi
    r10 = v5580;

    // 0x180eedbe6: xor r10, rdx
    r10 = v5578;

    // 0x180eedbed: mov rcx, r10
    rcx = v5591;

    // 0x180eedbf4: mov r9, r10
    r9 = v5591;

    // 0x180eedc02: add rdi, rax
    rdi = v5576;

    // 0x180eedc1d: mov r10, rsi
    r10 = v5580;

    // 0x180eedc20: mov rdi, rsi
    rdi = v5580;

    // 0x180eedc23: xor r10, rdx
    r10 = v5654;

    // 0x180eedc2a: mov rcx, r10
    rcx = v5667;

    // 0x180eedc31: mov rax, r10
    rax = v5667;

    // 0x180eedc4c: mov r14, qword ptr [rbp - 0x78]
    r14 = v3139;

    // 0x180eedc50: mov rbx, r14
    rbx = v5709;

    // 0x180eedc64: add rsi, rbx
    rsi = v5724;

    // 0x180eedc71: mov r13, rdi
    r13 = v5658;

    // 0x180eedc74: xor r13, r10
    r13 = v5734;

    // 0x180eedc7b: mov rcx, r13
    rcx = v5745;

    // 0x180eedc82: mov rdx, r13
    rdx = v5745;

    // 0x180eedca7: mov r10, rdi
    r10 = v5658;

    // 0x180eedcaa: xor r10, rax
    r10 = v5811;

    // 0x180eedcb1: mov rcx, r10
    rcx = v5822;

    // 0x180eedcb8: mov r13, r10
    r13 = v5822;

    // 0x180eedcfc: mov r12, r8
    r12 = v5295;

    // 0x180eedd2c: mov r10, rdi
    r10 = v5658;

    // 0x180eedd2f: xor r10, rdx
    r10 = v5962;

    // 0x180eedd36: mov rcx, r10
    rcx = v5973;

    // 0x180eedd3d: mov r13, r10
    r13 = v5973;

    // 0x180eedd77: mov r10, r15
    r10 = v5524;

    // 0x180eedd7a: xor r10, r9
    r10 = v6052;

    // 0x180eedd81: mov rcx, r10
    rcx = v6063;

    // 0x180eedd88: mov rdx, r10
    rdx = v6063;

    // 0x180eedd9c: mov rax, r15
    rax = v5524;

    // 0x180eedd9f: xor rax, r13
    rax = v6092;

    // 0x180eedda6: mov rcx, rax
    rcx = v6103;

    // 0x180eeddad: mov rsi, rax
    rsi = v6103;

    // 0x180eeddc5: mov r14, qword ptr [rbp - 0x20]
    r14 = v5774;

    // 0x180eeddff: mov rdx, r15
    rdx = v5524;

    // 0x180eede02: xor rdx, rax
    rdx = v6214;

    // 0x180eede09: mov rcx, rdx
    rcx = v6225;

    // 0x180eede10: mov r9, rdx
    r9 = v6225;

    // 0x180eede24: mov r10, qword ptr [rbp - 0x28]
    r10 = v4298;

    // 0x180eede52: setne r10b
    r10 = t101;

    // 0x180eede64: mov rdx, r15
    rdx = v5524;

    // 0x180eede67: xor rdx, rax
    rdx = v6309;

    // 0x180eede6e: mov rcx, rdx
    rcx = v6320;

    // 0x180eede75: mov r9, rdx
    r9 = v6320;

    // 0x180eede89: mov eax, r10d
    rax = t102;

    // 0x180eede8c: or al, dil
    rax = t103;

    // 0x180eedeb5: xor r15, rdx
    r15 = v6403;

    // 0x180eedebc: mov rcx, r15
    rcx = v6412;

    // 0x180eedec3: mov rdi, r15
    rdi = v6412;

    // 0x180eededf: or al, r9b
    rax = t103;

    // 0x180eedee5: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3253;

    // 0x180eedef2: sub rbx, r14
    rbx = v5713;

    // 0x180eedeff: add r10, rbx
    r10 = v6507;

    // 0x180eedf06: lea rax, [rbx + rdi]
    rax = v6452;

    // 0x180eedf0a: sub rax, r10
    rax = v6521;

    // 0x180eedf1a: mov rax, qword ptr [rbp - 0x10]
    rax = v4826;

    // 0x180eedf33: mov rax, rbx
    rax = v6499;

    // 0x180eedf36: sub rax, rcx
    rax = v6578;

    // 0x180eedf43: add rcx, rax
    rcx = v6588;

    // 0x180eedf46: mov r14, rcx
    r14 = v6590;

    // 0x180eedf53: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2942;

    // 0x180eedf5a: mov r13, rsi
    r13 = v6602;

    // 0x180eedf5d: xor r13, r9
    r13 = t104;

    // 0x180eedf60: imul r13, r9
    r13 = t105;

    // 0x180eedf64: mov rcx, r13
    rcx = v6613;

    // 0x180eedf67: shr rcx, 0x3c
    rcx = t106;

    // 0x180eedf6b: mov rdx, r13
    rdx = v6613;

    // 0x180eedf6e: shr rdx, 0x20
    rdx = t107;

    // 0x180eedf72: shr rdx, cl
    rdx = t108;

    // 0x180eedf7f: mov rax, rsi
    rax = v6602;

    // 0x180eedf82: mov r8, rsi
    r8 = v6602;

    // 0x180eedf85: xor rax, rdi
    rax = t109;

    // 0x180eedf88: imul rax, rdi
    rax = t110;

    // 0x180eedf8c: mov rcx, rax
    rcx = v6655;

    // 0x180eedf8f: shr rcx, 0x3c
    rcx = t111;

    // 0x180eedf93: mov rsi, rax
    rsi = v6655;

    // 0x180eedf96: shr rsi, 0x20
    rsi = t112;

    // 0x180eedf9a: shr rsi, cl
    rsi = t113;

    // 0x180eedf9d: xor rdx, r13
    rdx = t114;

    // 0x180eedfa0: xor rsi, rax
    rsi = t115;

    // 0x180eedfa3: imul rsi, rdi
    rsi = t116;

    // 0x180eedfa7: mov rax, qword ptr [rbp - 0xb8]
    rax = v2844;

    // 0x180eedfae: mov r13, r12
    r13 = v5917;

    // 0x180eedfc3: imul rdx, r9
    rdx = t117;

    // 0x180eedfc7: xor rdx, rsi
    rdx = t118;

    // 0x180eedfda: sete r14b
    r14 = t119;

    // 0x180eedfef: mov rdx, r8
    rdx = v6646;

    // 0x180eedff2: mov r9, r8
    r9 = v6646;

    // 0x180eedff5: xor rdx, rax
    rdx = t120;

    // 0x180eedff8: imul rdx, rax
    rdx = t121;

    // 0x180eedffc: mov rcx, rdx
    rcx = v6789;

    // 0x180eedfff: shr rcx, 0x3c
    rcx = t122;

    // 0x180eee003: mov rdi, rdx
    rdi = v6789;

    // 0x180eee006: shr rdi, 0x20
    rdi = t123;

    // 0x180eee00a: shr rdi, cl
    rdi = t124;

    // 0x180eee00d: xor rdi, rdx
    rdi = t125;

    // 0x180eee010: imul rdi, rax
    rdi = t126;

    // 0x180eee014: xor rdi, rsi
    rdi = t127;

    // 0x180eee027: sete r8b
    r8 = t128;

    // 0x180eee03c: mov rdx, r9
    rdx = v6780;

    // 0x180eee03f: xor rdx, rax
    rdx = t129;

    // 0x180eee042: imul rdx, rax
    rdx = t130;

    // 0x180eee046: mov rcx, rdx
    rcx = v6877;

    // 0x180eee049: shr rcx, 0x3c
    rcx = t131;

    // 0x180eee04d: mov rdi, rdx
    rdi = v6877;

    // 0x180eee050: shr rdi, 0x20
    rdi = t132;

    // 0x180eee054: shr rdi, cl
    rdi = t133;

    // 0x180eee061: mov r15, qword ptr [rbp - 0x18]
    r15 = v4358;

    // 0x180eee070: xor rdi, rdx
    rdi = t134;

    // 0x180eee073: imul rdi, rax
    rdi = t135;

    // 0x180eee077: mov eax, r14d
    rax = t136;

    // 0x180eee07a: and al, r8b
    rax = t137;

    // 0x180eee080: mov r8, r13
    r8 = v6704;

    // 0x180eee085: xor rdi, rsi
    rdi = t138;

    // 0x180eee097: sete cl
    rcx = t139;

    // 0x180eee09a: mov r14d, ecx
    r14 = t140;

    // 0x180eee0ad: mov rdi, r9
    rdi = v6780;

    // 0x180eee0b0: xor rdi, rax
    rdi = t141;

    // 0x180eee0b3: imul rdi, rax
    rdi = t142;

    // 0x180eee0b7: mov rcx, rdi
    rcx = v6995;

    // 0x180eee0ba: shr rcx, 0x3c
    rcx = t143;

    // 0x180eee0be: mov r13, rdi
    r13 = v6995;

    // 0x180eee0c1: shr r13, 0x20
    r13 = t144;

    // 0x180eee0c5: shr r13, cl
    r13 = t145;

    // 0x180eee0c8: mov rcx, qword ptr [rbp - 0x170]
    rcx = v5301;

    // 0x180eee0cf: mov r9, qword ptr [rbp - 0x168]
    r9 = v5465;

    // 0x180eee0d6: mov r15, qword ptr [rbp - 0x148]
    r15 = v5887;

    // 0x180eee0e1: mov rcx, qword ptr [rbp - 0x160]
    rcx = v5482;

    // 0x180eee0e8: mov r9, qword ptr [rbp - 0x158]
    r9 = v5624;

    // 0x180eee0ef: mov r15, qword ptr [rbp - 0x150]
    r15 = v5902;

    // 0x180eee0fa: xor r13, rdi
    r13 = t146;

    // 0x180eee0fd: imul r13, rax
    r13 = t147;

    // 0x180eee101: xor r13, rsi
    r13 = t148;

    // 0x180eee104: add r13, rbx
    r13 = v7069;

    // 0x180eee107: sub r13, r10
    r13 = v7076;

    // 0x180eee10a: sub r13, r11
    r13 = v7084;

    // 0x180eee10d: mov r9, qword ptr [rbp - 0x138]
    r9 = v6724;

    // 0x180eee114: sub r13, r9
    r13 = v7092;

    // 0x180eee117: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4885;

    // 0x180eee125: xor rsi, r15
    rsi = t149;

    // 0x180eee128: imul rsi, r15
    rsi = t150;

    // 0x180eee12c: mov rcx, rsi
    rcx = v7121;

    // 0x180eee12f: shr rcx, 0x3c
    rcx = t151;

    // 0x180eee133: mov rdi, rsi
    rdi = v7121;

    // 0x180eee136: shr rdi, 0x20
    rdi = t152;

    // 0x180eee13a: shr rdi, cl
    rdi = t153;

    // 0x180eee147: add rax, r13
    rax = t154;

    // 0x180eee14a: xor rdi, rsi
    rdi = t155;

    // 0x180eee14d: imul rdi, r15
    rdi = t156;

    // 0x180eee151: xor rdi, qword ptr [rbp - 0x80]
    rdi = t157;

    // 0x180eee15c: add rbx, rdi
    rbx = v7171;

    // 0x180eee15f: sub rbx, r10
    rbx = v7189;

    // 0x180eee162: sub rbx, r11
    rbx = v7197;

    // 0x180eee173: sub rbx, r9
    rbx = v7205;

    // 0x180eee176: sub rbx, rax
    rbx = v7237;

    // 0x180eee183: add rcx, rbx
    rcx = t158;

    // 0x180eee186: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5931;

    // 0x180eee18a: add rdx, qword ptr [rbp - 0x120]
    rdx = v2792;

    // 0x180eee191: add rdx, qword ptr [rbp - 0x20]
    rdx = v7265;

    // 0x180eee195: add rdx, qword ptr [rbp - 0x140]
    rdx = v7273;

    // 0x180eee19c: add rdx, r9
    rdx = v7281;

    // 0x180eee19f: add rdx, rax
    rdx = v7289;

    // 0x180eee1a2: mov rax, qword ptr [rbp - 0x38]
    rax = v5411;

    // 0x180eee1ad: mov r15, rax
    r15 = v7307;

    // 0x180eee1bd: add rdx, rcx
    rdx = v7322;

    // 0x180eee1df: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2844;

    // 0x180eee1ed: mov rax, qword ptr [rbp - 0x40]
    rax = v2805;

    // 0x180eee1f1: sub rax, rsi
    rax = t159;

    // 0x180eee1f8: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6034;

    // 0x180eee1fc: or rcx, qword ptr [rbp - 0x78]
    rcx = v3139;

    // 0x180eee20e: lea r14, [rax + r9]
    r14 = t160;

    // 0x180eee216: lea rcx, [rsi + r14]
    rcx = v7363;

    // 0x180eee221: mov rax, qword ptr [rbp - 0x70]
    rax = v3161;

    // 0x180eee22b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3664;

    // 0x180eee22f: mov esi, ecx
    rsi = t161;

    // 0x180eee231: shr esi, 6
    rsi = t162;

    // 0x180eee234: mov eax, ecx
    rax = t163;

    // 0x180eee236: shr eax, 0x13
    rax = t164;

    // 0x180eee239: xor eax, esi
    rax = t165;

    // 0x180eee23b: mov edi, ecx
    rdi = t166;

    // 0x180eee23d: shr edi, 0xb
    rdi = t167;

    // 0x180eee240: mov esi, ecx
    rsi = t168;

    // 0x180eee242: shr esi, 0x18
    rsi = t169;

    // 0x180eee245: xor esi, edi
    rsi = t170;

    // 0x180eee247: xor eax, esi
    rax = t171;

    // 0x180eee249: mov esi, ecx
    rsi = t172;

    // 0x180eee24b: shr esi, 3
    rsi = t173;

    // 0x180eee24e: xor edi, esi
    rdi = t174;

    // 0x180eee250: mov ebx, ecx
    rbx = t175;

    // 0x180eee252: shr ebx, 0x10
    rbx = t176;

    // 0x180eee255: xor ebx, edi
    rbx = t177;

    // 0x180eee257: mov edi, ecx
    rdi = t178;

    // 0x180eee259: shr edi, 0xf
    rdi = t179;

    // 0x180eee25c: and dil, 0xf
    rdi = t180;

    // 0x180eee260: mov r8d, ecx
    r8 = t181;

    // 0x180eee263: mov r11, rcx
    r11 = v7461;

    // 0x180eee266: shr r8d, 0x1c
    r8 = t182;

    // 0x180eee26a: xor r8b, dil
    r8 = t183;

    // 0x180eee26d: xor r8b, bl
    r8 = t184;

    // 0x180eee27c: lea edi, [r11*4]
    rdi = t185;

    // 0x180eee284: or cl, dil
    rcx = t186;

    // 0x180eee287: xor cl, r8b
    rcx = t187;

    // 0x180eee28a: movzx edi, cl
    rdi = t188;

    // 0x180eee28d: shl edi, 8
    rdi = t189;

    // 0x180eee290: movzx r13d, al
    r13 = t190;

    // 0x180eee294: or r13d, edi
    r13 = t191;

    // 0x180eee297: mov eax, r11d
    rax = t192;

    // 0x180eee29a: shr eax, 0x14
    rax = t193;

    // 0x180eee29d: xor eax, esi
    rax = t194;

    // 0x180eee29f: mov esi, r11d
    rsi = t195;

    // 0x180eee2a2: shr esi, 8
    rsi = t196;

    // 0x180eee2a5: mov edi, r11d
    rdi = t197;

    // 0x180eee2a8: shr edi, 7
    rdi = t198;

    // 0x180eee2ab: xor edi, esi
    rdi = t199;

    // 0x180eee2ad: xor edi, eax
    rdi = t200;

    // 0x180eee2af: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3756;

    // 0x180eee2b6: and cl, 0x7f
    rcx = t201;

    // 0x180eee2b9: mov rax, qword ptr [rbp - 0xa0]
    rax = v3988;

    // 0x180eee2c0: and al, 0x7f
    rax = t202;

    // 0x180eee2c2: xor al, cl
    rax = t203;

    // 0x180eee2c4: xor al, dil
    rax = t204;

    // 0x180eee2d1: mov rcx, rdx
    rcx = v7361;

    // 0x180eee335: mov rdi, r11
    rdi = v7590;

    // 0x180eee338: shl r11b, 5
    r11 = t205;

    // 0x180eee33f: or r11b, bl
    r11 = t206;

    // 0x180eee342: xor r11b, al
    r11 = t207;

    // 0x180eee345: movzx r11d, r11b
    r11 = t208;

    // 0x180eee349: shl r11d, 0x10
    r11 = t209;

    // 0x180eee34d: movzx r13d, r13w
    r13 = t210;

    // 0x180eee351: or r13d, r11d
    r13 = t211;

    // 0x180eee354: mov r11, rdi
    r11 = v7867;

    // 0x180eee357: shr r11, 4
    r11 = t212;

    // 0x180eee35b: mov ecx, r11d
    rcx = t213;

    // 0x180eee35e: xor ecx, edi
    rcx = t214;

    // 0x180eee360: mov rax, rdi
    rax = v7867;

    // 0x180eee363: shr rax, 0x11
    rax = t215;

    // 0x180eee367: mov edx, eax
    rdx = t216;

    // 0x180eee369: xor dl, cl
    rdx = t217;

    // 0x180eee36b: xor eax, edi
    rax = t218;

    // 0x180eee36d: xor r11b, al
    r11 = t219;

    // 0x180eee370: shl r11b, 5
    r11 = t220;

    // 0x180eee374: or r11b, bl
    r11 = t221;

    // 0x180eee377: xor r11b, dl
    r11 = t222;

    // 0x180eee37a: movzx eax, r11b
    rax = t223;

    // 0x180eee37e: shl eax, 0x18
    rax = t224;

    // 0x180eee381: and r13d, 0xffffff
    r13 = t225;

    // 0x180eee388: or r13d, eax
    r13 = t226;

    // 0x180eee395: imul rax, r13
    rax = t227;

    // 0x180eee39e: sub r9, r10
    r9 = v7422;

    // 0x180eee3a1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7383;

    // 0x180eee3a5: add rcx, r9
    rcx = t228;

    // 0x180eee3ac: sub rcx, r14
    rcx = v8044;

    // 0x180eee3af: add rax, r9
    rax = t229;

    // 0x180eee3b2: sub rax, r14
    rax = v8068;

    // 0x180eee3b5: add r9, rdi
    r9 = t230;

    // 0x180eee3b8: sub r9, r14
    r9 = v8084;

    // 0x180eee3bb: add r10, qword ptr [rbp - 0x88]
    r10 = v7430;

    // 0x180eee3c7: sub rax, rcx
    rax = v8076;

    // 0x180eee3ca: sub r9, rcx
    r9 = v8092;

    // 0x180eee3cd: add r10, rcx
    r10 = v8100;

    // 0x180eee3d5: sub r9, rax
    r9 = v8120;

    // 0x180eee3d8: add r10, rax
    r10 = v8128;

    // 0x180eee3e8: mov r14, qword ptr [rbp - 0x18]
    r14 = v7215;

    // 0x180eee3ec: or r14, r15
    r14 = v7318;

    // 0x180eee3ef: mov r11, r15
    r11 = v7318;

    // 0x180eee3fa: add rax, r9
    rax = v8158;

    // 0x180eee401: mov rax, qword ptr [rbp - 0xf0]
    rax = v3405;

    // 0x180eee408: sub r12, rax
    r12 = v7765;

    // 0x180eee41d: add rbx, rax
    rbx = v8211;

    // 0x180eee420: mov rdi, qword ptr [rbp - 0x110]
    rdi = v2831;

    // 0x180eee427: sub rdi, rbx
    rdi = v8243;

    // 0x180eee42a: mov r9, qword ptr [rbp - 0x50]
    r9 = v6034;

    // 0x180eee432: sub r8, rbx
    r8 = v7774;

    // 0x180eee435: sub r8, r9
    r8 = v8259;

    // 0x180eee44f: mov r13, qword ptr [rbp - 0x68]
    r13 = v2968;

    // 0x180eee453: mov rdx, r13
    rdx = v8287;

    // 0x180eee456: xor rdx, rax
    rdx = v8285;

    // 0x180eee45d: mov rcx, rdx
    rcx = v8298;

    // 0x180eee464: mov r8, rdx
    r8 = v8298;

    // 0x180eee47b: xor r13, r10
    r13 = v8334;

    // 0x180eee482: mov rcx, r13
    rcx = v8343;

    // 0x180eee489: mov rdx, r13
    rdx = v8343;

    // 0x180eee4a1: mov r13, qword ptr [rbp - 0x28]
    r13 = v6481;

    // 0x180eee4b6: sub rax, rbx
    rax = v8402;

    // 0x180eee4b9: sub rax, r9
    rax = v8409;

    // 0x180eee4bc: sub rax, r12
    rax = v8417;

    // 0x180eee4d0: sub rdi, rax
    rdi = v8245;

    // 0x180eee4d3: add rax, rbx
    rax = v8235;

    // 0x180eee4d6: mov r10, qword ptr [rbp - 0x198]
    r10 = v5252;

    // 0x180eee4dd: sub r10, rbx
    r10 = v8461;

    // 0x180eee4e0: sub rsi, rbx
    rsi = v7783;

    // 0x180eee4e3: sub r10, r9
    r10 = v8463;

    // 0x180eee4e6: sub rsi, r9
    rsi = v8471;

    // 0x180eee4e9: sub r10, r12
    r10 = v8479;

    // 0x180eee4ec: sub rsi, r12
    rsi = v8487;

    // 0x180eee4ef: mov r12, qword ptr [rbp - 0x10]
    r12 = v6543;

    // 0x180eee4f7: add rax, rcx
    rax = v8513;

    // 0x180eee4fa: sub rdi, rcx
    rdi = v8445;

    // 0x180eee4fd: sub r10, rcx
    r10 = v8495;

    // 0x180eee500: sub rsi, rcx
    rsi = v8503;

    // 0x180eee503: mov r15, qword ptr [rbp - 0x58]
    r15 = v6706;

    // 0x180eee50b: add rax, rdi
    rax = v8551;

    // 0x180eee50e: sub r10, rdi
    r10 = v8533;

    // 0x180eee511: sub rsi, rdi
    rsi = v8541;

    // 0x180eee519: add rax, r10
    rax = v8579;

    // 0x180eee51c: sub rsi, r10
    rsi = v8571;

    // 0x180eee530: add rcx, rax
    rcx = v8583;

    // 0x180eee533: mov rdi, qword ptr [rbp - 0x118]
    rdi = v2925;

    // 0x180eee53a: mov r10, qword ptr [rbp - 0xb0]
    r10 = v7792;

    // 0x180eee541: sub rdi, r10
    rdi = t231;

    // 0x180eee54e: lea rsi, [rdi + rbx]
    rsi = t232;

    // 0x180eee568: mov rax, qword ptr [rbp - 0xd0]
    rax = v3289;

    // 0x180eee573: mov r9, qword ptr [rbp - 0x70]
    r9 = v3161;

    // 0x180eee577: add rax, r9
    rax = v8657;

    // 0x180eee581: add r10, rsi
    r10 = v8623;

    // 0x180eee587: mov rax, r10
    rax = v8678;

    // 0x180eee591: add rsi, r8
    rsi = v8704;

    // 0x180eee594: sub rdi, rsi
    rdi = v8625;

    // 0x180eee597: lea rsi, [rdi + rbx]
    rsi = t233;

    // 0x180eee59f: mov r11, r12
    r11 = v8511;

    // 0x180eee5a2: sub rdi, rsi
    rdi = v8716;

    // 0x180eee5af: add r9, rdi
    r9 = t234;

    // 0x180eee5b6: mov r13, qword ptr [rbp - 0x60]
    r13 = v4885;

    // 0x180eee5ba: mov r10, r13
    r10 = v8754;

    // 0x180eee5bd: sub r10, rax
    r10 = t235;

    // 0x180eee5c0: sub r10, r8
    r10 = v8758;

    // 0x180eee5c3: sub r10, rsi
    r10 = v8766;

    // 0x180eee5c6: sub r10, r9
    r10 = v8774;

    // 0x180eee5c9: add r10, rbx
    r10 = t236;

    // 0x180eee5cc: add r8, rax
    r8 = v8694;

    // 0x180eee5cf: add r8, rsi
    r8 = v8798;

    // 0x180eee5d2: add r8, r9
    r8 = v8806;

    // 0x180eee5e6: add rax, r10
    rax = v8832;

    // 0x180eee5e9: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v2942;

    // 0x180eee5f0: mov r10, qword ptr [rbp - 0xa0]
    r10 = v7832;

    // 0x180eee5f7: sub rdi, r10
    rdi = t237;

    // 0x180eee604: add rsi, rdi
    rsi = t238;

    // 0x180eee609: mov r8, qword ptr [rbp - 0x180]
    r8 = v6379;

    // 0x180eee617: mov r12, qword ptr [rbp - 0x1a8]
    r12 = v2673;

    // 0x180eee61e: mov r8, qword ptr [rbp - 0x30]
    r8 = v7330;

    // 0x180eee626: mov r8, qword ptr [rbp - 0x40]
    r8 = v8192;

    // 0x180eee640: mov rcx, qword ptr [rbp - 0x190]
    rcx = v6195;

    // 0x180eee649: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3221;

    // 0x180eee650: or rax, r15
    rax = v8943;

    // 0x180eee653: or rax, rcx
    rax = v8945;

    // 0x180eee656: or rax, r11
    rax = v8952;

    // 0x180eee659: or rax, r14
    rax = v8959;

    // 0x180eee65c: imul rax, rsi
    rax = v8858;

    // 0x180eee66d: add r9, rax
    r9 = t239;

    // 0x180eee670: mov rax, qword ptr [rbp - 0x18]
    rax = v7215;

    // 0x180eee674: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2968;

    // 0x180eee698: add rdi, rcx
    rdi = v8997;

    // 0x180eee69b: sub rsi, rcx
    rsi = v9011;

    // 0x180eee6a8: add rcx, rsi
    rcx = v9031;

    // 0x180eee6b0: add rcx, rdi
    rcx = v9015;

    // 0x180eee6b3: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v2994;

    // 0x180eee6ba: mov r10, qword ptr [rbp - 0x108]
    r10 = v3485;

    // 0x180eee6c1: sub r10, rdi
    r10 = v9055;

    // 0x180eee6c4: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v2981;

    // 0x180eee6cb: mov r14, qword ptr [rbp - 0x100]
    r14 = v3506;

    // 0x180eee6d2: sbb r14, r8
    r14 = v9067;

    // 0x180eee6d5: mov rax, qword ptr [rbp - 0xd0]
    rax = v8659;

    // 0x180eee6f0: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3253;

    // 0x180eee701: mov rsi, r10
    rsi = v9121;

    // 0x180eee704: mov r11, r10
    r11 = v9121;

    // 0x180eee707: add rsi, rdi
    rsi = v9053;

    // 0x180eee70a: mov r10, rdi
    r10 = v9053;

    // 0x180eee70d: mov rdi, r14
    rdi = v9117;

    // 0x180eee713: mov rax, r8
    rax = v9065;

    // 0x180eee716: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v4793;

    // 0x180eee727: mov rbx, r8
    rbx = v9160;

    // 0x180eee737: sub r8, r10
    r8 = v9171;

    // 0x180eee744: sbb r10, rax
    r10 = v9186;

    // 0x180eee747: sub r8, r11
    r8 = v9178;

    // 0x180eee74a: sbb r10, r14
    r10 = v9188;

    // 0x180eee777: add rsi, rax
    rsi = v9247;

    // 0x180eee77d: mov r9, qword ptr [rbp - 0x178]
    r9 = v6853;

    // 0x180eee784: and r9d, dword ptr [rbp - 0xd4]
    r9 = t240;

    // 0x180eee78b: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2863;

    // 0x180eee792: mov ebx, dword ptr [rbp - 0xd8]
    rbx = t241;

    // 0x180eee7b2: add rax, r11
    rax = v9127;

    // 0x180eee7c8: sbb rcx, rdx
    rcx = v9359;

    // 0x180eee7d2: or rcx, rdx
    rcx = v9374;

    // 0x180eee7d5: add rax, rsi
    rax = v9251;

    // 0x180eee7f5: mov r8, r13
    r8 = v8754;

    // 0x180eee7f8: mov rsi, r13
    rsi = v8754;

    // 0x180eee7fb: xor rsi, rdx
    rsi = t242;

    // 0x180eee7fe: imul rsi, rdx
    rsi = t243;

    // 0x180eee802: mov rcx, rsi
    rcx = v9436;

    // 0x180eee805: shr rcx, 0x3c
    rcx = t244;

    // 0x180eee809: mov rax, rsi
    rax = v9436;

    // 0x180eee80c: shr rax, 0x20
    rax = t245;

    // 0x180eee810: shr rax, cl
    rax = t246;

    // 0x180eee813: xor esi, eax
    rsi = t247;

    // 0x180eee81f: xor r8, rax
    r8 = t248;

    // 0x180eee822: imul r8, rax
    r8 = t249;

    // 0x180eee826: mov rcx, r8
    rcx = v9482;

    // 0x180eee829: shr rcx, 0x3c
    rcx = t250;

    // 0x180eee82d: mov rdi, r8
    rdi = v9482;

    // 0x180eee830: shr rdi, 0x20
    rdi = t251;

    // 0x180eee834: shr rdi, cl
    rdi = t252;

    // 0x180eee837: imul edx, esi
    rdx = t253;

    // 0x180eee83a: xor r8d, edi
    r8 = t254;

    // 0x180eee83d: imul eax, r8d
    rax = t255;

    // 0x180eee841: xor eax, edx
    rax = t256;

    // 0x180eee843: mov ecx, eax
    rcx = t256;

    // 0x180eee845: xor cl, 0xdb
    rcx = t257;

    // 0x180eee848: add cl, 0x5b
    rcx = t258;

    // 0x180eee84b: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3664;

    // 0x180eee84f: mov edx, esi
    rdx = t259;

    // 0x180eee851: shl edx, cl
    rdx = t260;

    // 0x180eee853: xor edx, esi
    rdx = t261;

    // 0x180eee855: xor al, 0xaf
    rax = t262;

    // 0x180eee857: add al, 0x4b
    rax = t263;

    // 0x180eee859: mov esi, edx
    rsi = t261;

    // 0x180eee85b: mov ecx, eax
    rcx = t264;

    // 0x180eee85d: shr esi, cl
    rsi = t265;

    // 0x180eee85f: xor esi, edx
    rsi = t266;

    // 0x180eee86b: imul rax, rsi
    rax = t267;

    // 0x180eee86f: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v3007;

    // 0x180eee876: sub rax, rcx
    rax = v9613;

    // 0x180eee879: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7318;

    // 0x180eee881: add rax, rcx
    rax = v9617;

    // 0x180eee89d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6543;

    // 0x180eee8a5: mov r9, qword ptr [rbp - 0x1d0]
    r9 = v2818;

    // 0x180eee8ac: add rax, r9
    rax = v9668;

    // 0x180eee8c0: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7171;

    // 0x180eee8c7: sub rdx, rax
    rdx = t268;

    // 0x180eee8ca: sub rdx, rcx
    rdx = v9694;

    // 0x180eee8cd: mov rsi, rdx
    rsi = v9702;

    // 0x180eee8da: add rdx, rsi
    rdx = t269;

    // 0x180eee8e4: add rax, rcx
    rax = v9722;

    // 0x180eee8f8: add rcx, rdx
    rcx = v9740;

    // 0x180eee915: mov r8, qword ptr [rbp - 0x78]
    r8 = v3139;

    // 0x180eee935: add rcx, r8
    rcx = v9795;

    // 0x180eee93d: sub r8, rcx
    r8 = v9791;

    // 0x180eee94a: lea rdx, [r8 + rax]
    rdx = v9817;

    // 0x180eee953: sub r8, rdx
    r8 = v9809;

    // 0x180eee960: add rsi, r8
    rsi = v9833;

    // 0x180eee967: sub r8, rsi
    r8 = v9825;

    // 0x180eee974: add rdi, r8
    rdi = v9855;

    // 0x180eee982: sub r8, rdi
    r8 = v9847;

    // 0x180eee985: add rax, r8
    rax = v9817;

    // 0x180eee98d: sub r8, rax
    r8 = v9877;

    // 0x180eee990: mov r10, r8
    r10 = v9897;

    // 0x180eee99d: add r8, r10
    r8 = v9907;

    // 0x180eee9a4: mov r10, r11
    r10 = v9785;

    // 0x180eee9a7: add r10, r9
    r10 = v9668;

    // 0x180eee9aa: add r10, rcx
    r10 = v9923;

    // 0x180eee9ad: add r10, rdx
    r10 = v9931;

    // 0x180eee9b0: add r10, rsi
    r10 = v9939;

    // 0x180eee9b3: add r10, rdi
    r10 = v9947;

    // 0x180eee9b6: add r10, rax
    r10 = v9955;

    // 0x180eee9b9: add r10, r8
    r10 = v9963;

    // 0x180eee9d4: pop rbp
    rbp = v2057;

    // 0x1803c12e3: mov rsp, r12
    rsp = v8882;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8897;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8613;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8836;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8987;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9045;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9633;

    // 0x1802925d0: mov rax, rcx
    rax = v10037;

    // 0x1802925d3: mov r9, rcx
    r9 = v10037;

    // 0x180292896: mov r9, rcx
    r9 = v10037;

    // 0x180292906: mov r11, r9
    r11 = v15695;

    // 0x180390143: pop rax
    rax = v10101;

    // 0x18039025e: pop rbx
    rbx = v10057;

    // 0x18039025f: pop rax
    rax = v15939;

    // 0x1803901b4: pop rax
    rax = v16066;

    // 0x1816df0fc: mov rax, qword ptr [r12]
    rax = v16493;

    // 0x180a81e64: mov rbp, rsp
    rbp = v16586;

    // 0x180a81e6e: mov rax, qword ptr [r12]
    rax = v16526;

    // 0x180a81e76: mov rax, qword ptr [r12 + 0x38]
    rax = v15676;

    // 0x180a81e7f: mov r10, qword ptr [r12 + 0x50]
    r10 = v16050;

    // 0x180a81e88: mov r8, qword ptr [r12 + 0xc0]
    r8 = v16214;

    // 0x180a81e90: mov r9, qword ptr [r12 + 0x198]
    r9 = v16547;

    // 0x180a81eba: seta dil
    rdi = t270;

    // 0x180a81ecf: setb bl
    rbx = t271;

    // 0x180a81eed: mov r13, rcx
    r13 = v16729;

    // 0x180a81ef3: mov rax, r13
    rax = v16733;

    // 0x180a81f06: mov eax, ebx
    rax = t272;

    // 0x180a81f08: or al, dil
    rax = t273;

    // 0x180a81f0f: imul rsi, r15
    rsi = v16753;

    // 0x180a81f19: mov r11, qword ptr [r12 + 0x78]
    r11 = v15668;

    // 0x180a81f1e: mov rsi, qword ptr [r12 + 0x80]
    rsi = v10180;

    // 0x180a81f2d: mov rsi, qword ptr [r12 + 0x120]
    rsi = v10065;

    // 0x180a81f35: mov rdi, qword ptr [r12 + 0x170]
    rdi = v16227;

    // 0x180a81f5c: mov rsi, r13
    rsi = v16733;

    // 0x180a81f6f: imul rdi, r15
    rdi = v16857;

    // 0x180a81f94: mov rsi, r13
    rsi = v16733;

    // 0x180a81fb4: mov r14, r8
    r14 = v16647;

    // 0x180a81fd4: imul rdi, r15
    rdi = v16919;

    // 0x180a82006: mov r10, r11
    r10 = v16793;

    // 0x180a82010: mov rcx, r10
    rcx = v17027;

    // 0x180a82017: mov rdi, r10
    rdi = v17027;

    // 0x180a82021: imul r8, r15
    r8 = v17008;

    // 0x180a82039: mov r10, r11
    r10 = v16793;

    // 0x180a82043: mov rcx, r10
    rcx = v17090;

    // 0x180a8204a: mov rdx, r10
    rdx = v17090;

    // 0x180a82068: mov r10, r11
    r10 = v16793;

    // 0x180a8206b: mov rbx, r11
    rbx = v16793;

    // 0x180a82079: mov rcx, r10
    rcx = v17161;

    // 0x180a82080: mov r11, r10
    r11 = v17161;

    // 0x180a820bc: mov rax, r14
    rax = v16937;

    // 0x180a820d6: mov r11, rbx
    r11 = v17141;

    // 0x180a820e0: mov rcx, r11
    rcx = v17287;

    // 0x180a820e7: mov r14, r11
    r14 = v17287;

    // 0x180a82128: mov rsi, r13
    rsi = v16733;

    // 0x180a8212b: sub rsi, rcx
    rsi = v17374;

    // 0x180a82132: imul rsi, r15
    rsi = v17384;

    // 0x180a82140: mov r11, qword ptr [rbp - 0x30]
    r11 = v16649;

    // 0x180a82160: movq xmm1, r8
    zmm1 = 0x0;

    // 0x180a82165: add rcx, rax
    rcx = v17247;

    // 0x180a8219f: mov r11, r13
    r11 = v16733;

    // 0x180a821a2: sub r11, r9
    r11 = v17517;

    // 0x180a821a9: imul r11, r15
    r11 = v17527;

    // 0x180a821b5: mov rsi, r13
    rsi = v16733;

    // 0x180a821b8: sub rsi, r14
    rsi = v17545;

    // 0x180a821bf: imul rsi, r15
    rsi = v17555;

    // 0x180a821c3: mov rax, r15
    rax = v16771;

    // 0x180a821d2: sub r13, r10
    r13 = v16733;

    // 0x180a821d9: mov r8, r13
    r8 = v17600;

    // 0x180a821e6: mov rdx, qword ptr [rbp - 0x58]
    rdx = v16621;

    // 0x180a821ea: mov r13, rdx
    r13 = v17612;

    // 0x180a821f4: mov rcx, r13
    rcx = v17623;

    // 0x180a821fb: mov r15, r13
    r15 = v17623;

    // 0x180a82205: imul r8, rax
    r8 = v17608;

    // 0x180a82221: mov r13, rdx
    r13 = v17612;

    // 0x180a82224: mov r8, rdx
    r8 = v17612;

    // 0x180a8222e: mov rcx, r13
    rcx = v17691;

    // 0x180a82235: mov rdi, r13
    rdi = v17691;

    // 0x180a8226b: mov r12, rdx
    r12 = v17612;

    // 0x180a82275: mov rcx, r12
    rcx = v17781;

    // 0x180a8227c: mov r15, r12
    r15 = v17781;

    // 0x180a8229a: mov rax, rdx
    rax = v17612;

    // 0x180a822a4: mov rcx, rax
    rcx = v17839;

    // 0x180a822ab: mov r13, rax
    r13 = v17839;

    // 0x180a822d9: mov r15, qword ptr [rbp - 0x48]
    r15 = v16937;

    // 0x180a822dd: add r9, r15
    r9 = v17904;

    // 0x180a822ea: mov r10, qword ptr [rbp - 0x30]
    r10 = v16649;

    // 0x180a82305: mov rdx, r12
    rdx = v17938;

    // 0x180a8230f: add r14, r15
    r14 = v17904;

    // 0x180a8232a: mov r13, r8
    r13 = v17682;

    // 0x180a82334: mov rcx, r13
    rcx = v18011;

    // 0x180a8233b: mov r12, r13
    r12 = v18011;

    // 0x180a8237f: mov rsi, qword ptr [rbp - 0x68]
    rsi = v16793;

    // 0x180a8238a: mov rcx, rsi
    rcx = v18121;

    // 0x180a82391: mov rdi, rsi
    rdi = v18121;

    // 0x180a823c8: sub r11, r13
    r11 = v18203;

    // 0x180a823d2: imul r11, rax
    r11 = v18213;

    // 0x180a823d6: mov rax, qword ptr [rbp - 0x70]
    rax = v16608;

    // 0x180a823da: add rax, r13
    rax = v18225;

    // 0x180a823e1: add r13, r11
    r13 = v18221;

    // 0x180a823e4: mov rax, rdi
    rax = v18161;

    // 0x180a823f7: mov r15, rcx
    r15 = v18266;

    // 0x180a82404: mov rsi, r8
    rsi = v17682;

    // 0x180a82407: mov rdi, r8
    rdi = v17682;

    // 0x180a82411: mov rcx, rdi
    rcx = v18289;

    // 0x180a82418: mov rdx, rdi
    rdx = v18289;

    // 0x180a8242c: mov r9, rsi
    r9 = v18278;

    // 0x180a82436: mov rcx, r9
    rcx = v18329;

    // 0x180a8243d: mov r10, r9
    r10 = v18329;

    // 0x180a8246f: mov r10, rsi
    r10 = v18278;

    // 0x180a82472: mov r8, rsi
    r8 = v18278;

    // 0x180a8247c: mov rcx, r8
    rcx = v18409;

    // 0x180a82483: mov r9, r8
    r9 = v18409;

    // 0x180a824a4: mov rbx, qword ptr [rbp - 0x10]
    rbx = v17361;

    // 0x180a824ca: mov r8, r10
    r8 = v18398;

    // 0x180a824d4: mov rcx, r8
    rcx = v18522;

    // 0x180a824db: mov r9, r8
    r9 = v18522;

    // 0x180a82506: mov rsi, rcx
    rsi = v18595;

    // 0x180a82513: mov rdi, r10
    rdi = v18398;

    // 0x180a8251d: mov rcx, rdi
    rcx = v18610;

    // 0x180a82524: mov r8, rdi
    r8 = v18610;

    // 0x180a8254b: add r13, r15
    r13 = v18246;

    // 0x180a8254e: mov rax, r8
    rax = v18670;

    // 0x180a82565: mov rdi, rcx
    rdi = v18716;

    // 0x180a82576: mov rsi, qword ptr [rbp - 0x60]
    rsi = v16810;

    // 0x180a8257a: mov r10, rsi
    r10 = v18735;

    // 0x180a8257d: xor r10, rax
    r10 = v18733;

    // 0x180a82584: mov rcx, r10
    rcx = v18746;

    // 0x180a8258b: mov rdx, r10
    rdx = v18746;

    // 0x180a825a2: sub r8, rdi
    r8 = v18777;

    // 0x180a825b6: mov r12, rsi
    r12 = v18735;

    // 0x180a825b9: mov rdi, rsi
    rdi = v18735;

    // 0x180a825bc: xor r12, r10
    r12 = v18804;

    // 0x180a825c3: mov rcx, r12
    rcx = v18817;

    // 0x180a825ca: mov rsi, r12
    rsi = v18817;

    // 0x180a825e8: mov rax, rdi
    rax = v18808;

    // 0x180a825eb: xor rax, r10
    rax = v18864;

    // 0x180a825f2: mov rcx, rax
    rcx = v18875;

    // 0x180a825f9: mov r12, rax
    r12 = v18875;

    // 0x180a82627: mov r9, qword ptr [rbp - 0x30]
    r9 = v16649;

    // 0x180a8263a: imul r8, rdx
    r8 = v18785;

    // 0x180a8264e: mov r10, rdi
    r10 = v18808;

    // 0x180a82651: xor r10, rdx
    r10 = v18979;

    // 0x180a82658: mov rcx, r10
    rcx = v18990;

    // 0x180a8265f: mov r12, r10
    r12 = v18990;

    // 0x180a82669: mov rcx, qword ptr [rbp - 0x48]
    rcx = v16937;

    // 0x180a82671: mov r14, qword ptr [rbp - 0x18]
    r14 = v17904;

    // 0x180a82675: mov r15, qword ptr [rbp - 0x98]
    r15 = v17652;

    // 0x180a826a7: mov rbx, rcx
    rbx = v19085;

    // 0x180a826b4: xor rdi, rax
    rdi = v19094;

    // 0x180a826bb: mov rcx, rdi
    rcx = v19103;

    // 0x180a826c2: mov r10, rdi
    r10 = v19103;

    // 0x180a826d6: mov rax, r10
    rax = v19143;

    // 0x180a826dc: mov rdx, qword ptr [rbp - 0x78]
    rdx = v18716;

    // 0x180a826e0: sub rax, rdx
    rax = v19152;

    // 0x180a826f7: add r11, qword ptr [rbp - 0x80]
    r11 = v19188;

    // 0x180a826fb: add r11, rdx
    r11 = v19196;

    // 0x180a8270e: mov r13, rbx
    r13 = v19092;

    // 0x180a82719: add rax, rcx
    rax = v19222;

    // 0x180a8271c: mov r8, rax
    r8 = v19247;

    // 0x180a82735: mov rcx, qword ptr [rbp - 0x58]
    rcx = v16621;

    // 0x180a82750: or rax, qword ptr [rbp - 0x10]
    rax = v18469;

    // 0x180a82754: mov rdi, rax
    rdi = v19306;

    // 0x180a8275b: sub rdx, rdi
    rdx = v19283;

    // 0x180a82761: mov r14, qword ptr [rbp - 0x88]
    r14 = v18641;

    // 0x180a8276c: sub rcx, rdi
    rcx = v19289;

    // 0x180a8276f: sub rcx, rdx
    rcx = v19341;

    // 0x180a82772: add rdx, rdi
    rdx = v19315;

    // 0x180a8277f: add rsi, rdx
    rsi = v19365;

    // 0x180a82782: or r13, qword ptr [rbp - 0x20]
    r13 = v18953;

    // 0x180a82786: imul rcx, r13
    rcx = v19349;

    // 0x180a8278d: mov r12, qword ptr [rbp - 0xa8]
    r12 = v16489;

    // 0x180a827a7: mov rdi, qword ptr [rbp - 0x50]
    rdi = v16634;

    // 0x180a827ab: mov rdx, rdi
    rdx = v19420;

    // 0x180a827c0: mov rbx, qword ptr [rbp - 0x68]
    rbx = v16793;

    // 0x180a827db: mov r8, rax
    r8 = v19306;

    // 0x180a827e2: sub rsi, r8
    rsi = v19430;

    // 0x180a827ec: sub rdi, rcx
    rdi = v19458;

    // 0x180a827ef: sub rdi, r8
    rdi = v19492;

    // 0x180a827f2: add r8, rdx
    r8 = v19424;

    // 0x180a827f5: add r8, rcx
    r8 = v19508;

    // 0x180a82805: imul rdi, r13
    rdi = v19500;

    // 0x180a8281b: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v16795;

    // 0x180a82826: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v17918;

    // 0x180a82841: sub rcx, rax
    rcx = v19561;

    // 0x180a8284e: sub rdx, rcx
    rdx = v19577;

    // 0x180a82851: sub rdx, rax
    rdx = v19617;

    // 0x180a82854: add rax, qword ptr [rbp - 0xb0]
    rax = v17938;

    // 0x180a8285b: add rax, rcx
    rax = v19633;

    // 0x180a8285e: imul rdx, r13
    rdx = v19625;

    // 0x180a82877: mov r9, qword ptr [rbp - 0x48]
    r9 = v16937;

    // 0x180a8287b: mov rdx, r9
    rdx = v19674;

    // 0x180a8288c: mov r11, rbx
    r11 = v19434;

    // 0x180a82896: mov rcx, r11
    rcx = v19693;

    // 0x180a8289d: mov rsi, r11
    rsi = v19693;

    // 0x180a828c5: mov r11, rbx
    r11 = v19434;

    // 0x180a828cf: mov rcx, r11
    rcx = v19754;

    // 0x180a828d6: mov rdx, r11
    rdx = v19754;

    // 0x180a82904: mov r15, qword ptr [rbp - 0x90]
    r15 = v18190;

    // 0x180a8290b: imul rdi, r15
    rdi = v19724;

    // 0x180a82919: mov r8, r9
    r8 = v19674;

    // 0x180a82923: mov rcx, r9
    rcx = v19674;

    // 0x180a8296c: add rdi, rbx
    rdi = v19923;

    // 0x180a8296f: sub rax, rbx
    rax = v19943;

    // 0x180a82972: sub r8, rbx
    r8 = v19915;

    // 0x180a82979: add rdi, rax
    rdi = v19951;

    // 0x180a8297c: sub r8, rax
    r8 = v19967;

    // 0x180a8297f: imul r8, r13
    r8 = v19987;

    // 0x180a82998: mov rax, rcx
    rax = v19839;

    // 0x180a8299f: mov rbx, qword ptr [rbp - 0x60]
    rbx = v16810;

    // 0x180a829a3: sub rax, rbx
    rax = v20022;

    // 0x180a829cd: mov rdx, rax
    rdx = v20057;

    // 0x180a829d9: imul rdi, r15
    rdi = v20038;

    // 0x180a82a04: mov r8, rbx
    r8 = v20026;

    // 0x180a82a07: lea rdx, [rdi + rbx]
    rdx = v20089;

    // 0x180a82a15: mov r9, qword ptr [rbp - 0x10]
    r9 = v18469;

    // 0x180a82a20: add rdx, rcx
    rdx = v20144;

    // 0x180a82a23: sub rax, rcx
    rax = v20172;

    // 0x180a82a26: sub r8, rcx
    r8 = v20150;

    // 0x180a82a2d: add rdx, rax
    rdx = v20180;

    // 0x180a82a30: sub r8, rax
    r8 = v20196;

    // 0x180a82a33: imul r8, r13
    r8 = v20216;

    // 0x180a82a50: mov r11, qword ptr [rbp - 0x70]
    r11 = v16608;

    // 0x180a82a64: imul rax, r15
    rax = v20268;

    // 0x180a82a91: sub r11, rdx
    r11 = v20280;

    // 0x180a82a9b: mov rdi, r11
    rdi = v20320;

    // 0x180a82a9e: sub rdi, rsi
    rdi = v20340;

    // 0x180a82aae: imul r8, qword ptr [rbp - 0x20]
    r8 = v20352;

    // 0x180a82ab6: sub r11, rsi
    r11 = v20364;

    // 0x180a82ad1: add rax, rdx
    rax = v20402;

    // 0x180a82ad4: add rax, rsi
    rax = v20410;

    // 0x180a82ae7: add rcx, rdi
    rcx = v20436;

    // 0x180a82afc: mov r8, qword ptr [rbp - 0x50]
    r8 = v16634;

    // 0x180a82b0f: mov rdi, r15
    rdi = v19820;

    // 0x180a82b12: mov rax, r15
    rax = v19820;

    // 0x180a82b1f: imul rdi, rcx
    rdi = v20498;

    // 0x180a82b3f: imul rax, rsi
    rax = v20512;

    // 0x180a82b43: sub rdi, rdx
    rdi = v20500;

    // 0x180a82b4d: sub rdi, rsi
    rdi = v20518;

    // 0x180a82b53: imul rdi, r13
    rdi = v20546;

    // 0x180a82b5a: add rax, rdx
    rax = v20558;

    // 0x180a82b5d: add rax, rsi
    rax = v20566;

    // 0x180a82b7b: pop rbp
    rbp = v10079;

    // 0x1804c0b0e: mov rbp, rsp
    rbp = v20621;

    // 0x1804c0b11: sub rsp, 0x370
    rsp = 0x7fff001feac0;

    // 0x1804c0b18: mov r9, qword ptr [r12 + 0xc0]
    r9 = v19999;

    // 0x1804c0b65: mov rbx, qword ptr [r12 + 0x198]
    rbx = v20444;

    // 0x1804c0b7f: mov r11, rdx
    r11 = v20744;

    // 0x1804c0bad: mov rcx, rdx
    rcx = v20784;

    // 0x1804c0bb0: mov r15, rdx
    r15 = v20784;

    // 0x1804c0be1: mov rdi, qword ptr [r12 + 0x80]
    rdi = v19653;

    // 0x1804c0bf3: add rdx, qword ptr [r12 + 0x120]
    rdx = t274;

    // 0x1804c0c0e: mov rdx, qword ptr [r12]
    rdx = v19255;

    // 0x1804c0c25: mov rdx, qword ptr [r12 + 0x38]
    rdx = v19386;

    // 0x1804c0c31: mov rdx, qword ptr [r12 + 0x50]
    rdx = v16050;

    // 0x1804c0c3d: mov rdi, qword ptr [r12 + 0x78]
    rdi = v19538;

    // 0x1804c0c42: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v15695;

    // 0x1804c0c6f: mov r10, qword ptr [r12 + 0x170]
    r10 = v20228;

    // 0x1804c0c8e: mov rdx, qword ptr [r12 + 0x190]
    rdx = v10105;

    // 0x1804c0cab: mov r14, rbx
    r14 = v20725;

    // 0x1804c0ccd: mov rbx, rdi
    rbx = v20936;

    // 0x1804c0ce6: mov r13, r14
    r13 = v21020;

    // 0x1804c0ced: mov r14, rdi
    r14 = v21073;

    // 0x1804c0d1d: add rsi, rdi
    rsi = v21108;

    // 0x1804c0d30: add rax, rdx
    rax = v21037;

    // 0x1804c0d36: or r11, r14
    r11 = v20746;

    // 0x1804c0d39: imul rdi, r11
    rdi = v21134;

    // 0x1804c0d6b: mov rcx, r15
    rcx = v20788;

    // 0x1804c0d78: add rcx, rax
    rcx = v21222;

    // 0x1804c0d8b: mov rdx, rax
    rdx = v21240;

    // 0x1804c0db4: imul rax, r11
    rax = v21270;

    // 0x1804c0dbb: add rdx, rcx
    rdx = v21299;

    // 0x1804c0ddb: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x1804c0e1f: mov r14, rdi
    r14 = v21477;

    // 0x1804c0e25: mov r11, r8
    r11 = v20992;

    // 0x1804c0e2f: mov rsi, r9
    rsi = v21334;

    // 0x1804c0e36: mov r9, rcx
    r9 = v21503;

    // 0x1804c0e5c: mov r10, rsi
    r10 = v21499;

    // 0x1804c0ee7: mov rdi, rdx
    rdi = v21810;

    // 0x1804c0eea: xor rdi, r10
    rdi = v21817;

    // 0x1804c0ef1: mov rcx, rdi
    rcx = v21828;

    // 0x1804c0ef8: mov rsi, rdi
    rsi = v21828;

    // 0x1804c0f0f: mov r9, rdx
    r9 = v21810;

    // 0x1804c0f12: xor r9, r8
    r9 = v21864;

    // 0x1804c0f19: mov rcx, r9
    rcx = v21875;

    // 0x1804c0f20: mov rdi, r9
    rdi = v21875;

    // 0x1804c0f42: mov r9, rdx
    r9 = v21810;

    // 0x1804c0f45: xor r9, r8
    r9 = v21926;

    // 0x1804c0f4c: mov rcx, r9
    rcx = v21937;

    // 0x1804c0f53: mov rbx, r9
    rbx = v21937;

    // 0x1804c0f8e: xor rdx, r8
    rdx = v22009;

    // 0x1804c0f95: mov rcx, rdx
    rcx = v22018;

    // 0x1804c0f9c: mov r9, rdx
    r9 = v22018;

    // 0x1804c1011: mov rax, r11
    rax = v21488;

    // 0x1804c1018: mov r13, qword ptr [rbp - 0x80]
    r13 = v21499;

    // 0x1804c101c: mov rdx, r13
    rdx = v22224;

    // 0x1804c1050: mov r9, qword ptr [rbp - 0x38]
    r9 = v21384;

    // 0x1804c1054: mov rcx, r9
    rcx = v22314;

    // 0x1804c1083: mov rbx, r9
    rbx = v22314;

    // 0x1804c10ba: mov r15, rsi
    r15 = v22473;

    // 0x1804c10d9: mov rcx, rbx
    rcx = v22381;

    // 0x1804c10e7: mov rsi, r13
    rsi = v22224;

    // 0x1804c10ea: mov r12, r13
    r12 = v22224;

    // 0x1804c10f8: mov rcx, r11
    rcx = v21488;

    // 0x1804c1179: mov r13, rax
    r13 = v22763;

    // 0x1804c117c: xor r13, r15
    r13 = v22770;

    // 0x1804c1183: mov rcx, r13
    rcx = v22781;

    // 0x1804c118a: mov r8, r13
    r8 = v22781;

    // 0x1804c11a8: mov r12, rax
    r12 = v22763;

    // 0x1804c11ab: xor r12, r15
    r12 = v22828;

    // 0x1804c11b2: mov rcx, r12
    rcx = v22839;

    // 0x1804c11b9: mov r13, r12
    r13 = v22839;

    // 0x1804c11e4: mov rdx, rax
    rdx = v22763;

    // 0x1804c11e7: xor rdx, r15
    rdx = v22895;

    // 0x1804c11ee: mov rcx, rdx
    rcx = v22906;

    // 0x1804c11f5: mov r13, rdx
    r13 = v22906;

    // 0x1804c1220: xor rax, rdx
    rax = v22962;

    // 0x1804c1227: mov rcx, rax
    rcx = v22971;

    // 0x1804c122e: mov r13, rax
    r13 = v22971;

    // 0x1804c1282: mov r12, r11
    r12 = v22722;

    // 0x1804c1292: mov rax, qword ptr [rbp - 0xd0]
    rax = v21071;

    // 0x1804c12b8: mov r13, r12
    r13 = v23112;

    // 0x1804c12f9: mov rcx, qword ptr [rbp - 0x10]
    rcx = v22152;

    // 0x1804c132e: mov rbx, rax
    rbx = v23364;

    // 0x1804c1331: xor rbx, r8
    rbx = v23371;

    // 0x1804c1338: mov rcx, rbx
    rcx = v23382;

    // 0x1804c133f: mov r9, rbx
    r9 = v23382;

    // 0x1804c135a: mov r14, rax
    r14 = v23364;

    // 0x1804c135d: xor r14, rbx
    r14 = v23422;

    // 0x1804c1364: mov rcx, r14
    rcx = v23433;

    // 0x1804c136b: mov r8, r14
    r8 = v23433;

    // 0x1804c1389: mov r15, rax
    r15 = v23364;

    // 0x1804c138c: xor r15, rbx
    r15 = v23480;

    // 0x1804c1393: mov rcx, r15
    rcx = v23491;

    // 0x1804c139a: mov r14, r15
    r14 = v23491;

    // 0x1804c13c5: xor rax, r9
    rax = v23547;

    // 0x1804c13cc: mov rcx, rax
    rcx = v23556;

    // 0x1804c13d3: mov rbx, rax
    rbx = v23556;

    // 0x1804c147c: mov r11, qword ptr [rbp - 0x80]
    r11 = v21499;

    // 0x1804c1480: mov rax, r11
    rax = v23850;

    // 0x1804c1487: mov r13, qword ptr [rbp - 0x210]
    r13 = v21488;

    // 0x1804c148e: mov rcx, r13
    rcx = v23861;

    // 0x1804c14a0: mov r9, qword ptr [rbp - 0x38]
    r9 = v21384;

    // 0x1804c14a4: mov rdi, r9
    rdi = v23893;

    // 0x1804c14bb: mov rdi, r13
    rdi = v23861;

    // 0x1804c14be: mov r14, r13
    r14 = v23861;

    // 0x1804c14c5: mov r8, r9
    r8 = v23893;

    // 0x1804c14c8: mov r10, r9
    r10 = v23893;

    // 0x1804c14d6: mov r9, r11
    r9 = v23850;

    // 0x1804c14d9: mov r13, r11
    r13 = v23850;

    // 0x1804c14fc: mov r15, r9
    r15 = v24030;

    // 0x1804c150a: mov rdi, rsi
    rdi = v24052;

    // 0x1804c1514: mov rax, r10
    rax = v23944;

    // 0x1804c1522: mov rsi, r13
    rsi = v23966;

    // 0x1804c1529: mov rax, r14
    rax = v23933;

    // 0x1804c1586: mov rcx, qword ptr [rbp - 0x78]
    rcx = v22704;

    // 0x1804c1595: mov r12, rcx
    r12 = v24263;

    // 0x1804c15a9: mov r10, rdx
    r10 = v24290;

    // 0x1804c15ac: xor r10, rdi
    r10 = v24297;

    // 0x1804c15b3: mov rcx, r10
    rcx = v24308;

    // 0x1804c15ba: mov r9, r10
    r9 = v24308;

    // 0x1804c15ce: mov r14, rdx
    r14 = v24290;

    // 0x1804c15d1: xor r14, rbx
    r14 = v24337;

    // 0x1804c15d8: mov rcx, r14
    rcx = v24348;

    // 0x1804c15df: mov r8, r14
    r8 = v24348;

    // 0x1804c1614: mov r10, rdx
    r10 = v24290;

    // 0x1804c1617: xor r10, r9
    r10 = v24422;

    // 0x1804c161e: mov rcx, r10
    rcx = v24433;

    // 0x1804c1625: mov rbx, r10
    rbx = v24433;

    // 0x1804c1650: xor rdx, r10
    rdx = v24489;

    // 0x1804c1657: mov rcx, rdx
    rcx = v24498;

    // 0x1804c165e: mov rbx, rdx
    rbx = v24498;

    // 0x1804c16ad: mov rax, qword ptr [rbp - 0x10]
    rax = v22152;

    // 0x1804c16b1: mov rdi, r15
    rdi = v24037;

    // 0x1804c16cd: mov r10, qword ptr [rbp - 0x210]
    r10 = v21488;

    // 0x1804c16d4: mov rax, r10
    rax = v24688;

    // 0x1804c16db: mov rdx, r13
    rdx = v23966;

    // 0x1804c1712: mov rdi, qword ptr [rbp - 0x38]
    rdi = v21384;

    // 0x1804c1716: mov rcx, rdi
    rcx = v24783;

    // 0x1804c173a: mov rsi, rdi
    rsi = v24783;

    // 0x1804c1745: mov r11, r13
    r11 = v23966;

    // 0x1804c1748: mov r9, r13
    r9 = v23966;

    // 0x1804c174f: mov rsi, r10
    rsi = v24688;

    // 0x1804c1752: mov r12, r10
    r12 = v24688;

    // 0x1804c176b: mov r10, qword ptr [rbp - 0x100]
    r10 = v20979;

    // 0x1804c1778: mov r15, rsi
    r15 = v24870;

    // 0x1804c1782: mov rcx, r11
    rcx = v24859;

    // 0x1804c1789: mov rbx, rdi
    rbx = v24783;

    // 0x1804c17b8: mov rdi, rbx
    rdi = v24958;

    // 0x1804c17bb: mov r12, rbx
    r12 = v24958;

    // 0x1804c1813: mov rax, r11
    rax = v24859;

    // 0x1804c1848: mov rax, r11
    rax = v25221;

    // 0x1804c184b: xor rax, r15
    rax = v25228;

    // 0x1804c1852: mov rcx, rax
    rcx = v25239;

    // 0x1804c1859: mov rsi, rax
    rsi = v25239;

    // 0x1804c186d: mov r12, r11
    r12 = v25221;

    // 0x1804c1870: xor r12, r13
    r12 = v25268;

    // 0x1804c1877: mov rcx, r12
    rcx = v25279;

    // 0x1804c187e: mov rdx, r12
    rdx = v25279;

    // 0x1804c18b0: mov r15, r11
    r15 = v25221;

    // 0x1804c18b3: xor r15, rdx
    r15 = v25346;

    // 0x1804c18ba: mov rcx, r15
    rcx = v25357;

    // 0x1804c18c1: mov r12, r15
    r12 = v25357;

    // 0x1804c18ef: xor r11, rax
    r11 = v25420;

    // 0x1804c18f6: mov rcx, r11
    rcx = v25429;

    // 0x1804c18fd: mov r15, r11
    r15 = v25429;

    // 0x1804c1982: mov r15, r10
    r15 = v25187;

    // 0x1804c1a05: mov r11, rax
    r11 = v25835;

    // 0x1804c1a08: xor r11, rdi
    r11 = v25842;

    // 0x1804c1a0f: mov rcx, r11
    rcx = v25853;

    // 0x1804c1a16: mov r10, r11
    r10 = v25853;

    // 0x1804c1a2a: mov r14, rax
    r14 = v25835;

    // 0x1804c1a2d: xor r14, rbx
    r14 = v25882;

    // 0x1804c1a34: mov rcx, r14
    rcx = v25893;

    // 0x1804c1a3b: mov r9, r14
    r9 = v25893;

    // 0x1804c1a6d: mov rbx, rax
    rbx = v25835;

    // 0x1804c1a70: xor rbx, r10
    rbx = v25960;

    // 0x1804c1a77: mov rcx, rbx
    rcx = v25971;

    // 0x1804c1a7e: mov r14, rbx
    r14 = v25971;

    // 0x1804c1aac: xor rax, r11
    rax = v26034;

    // 0x1804c1ab3: mov rcx, rax
    rcx = v26043;

    // 0x1804c1aba: mov rbx, rax
    rbx = v26043;

    // 0x1804c1adb: mov rdi, qword ptr [rbp - 0x78]
    rdi = v22704;

    // 0x1804c1b17: mov rdi, qword ptr [rbp - 0x38]
    rdi = v21384;

    // 0x1804c1b1b: mov rcx, rdi
    rcx = v26220;

    // 0x1804c1b6f: mov rdx, qword ptr [rbp - 0x100]
    rdx = v20979;

    // 0x1804c1b7b: mov rsi, qword ptr [rbp - 0x50]
    rsi = v21559;

    // 0x1804c1b88: mov rax, rdx
    rax = v26366;

    // 0x1804c1b94: mov rdx, rdi
    rdx = v26220;

    // 0x1804c1baa: sub r12b, dil
    r12 = 0x0;

    // 0x1804c1bb7: mov rsi, rax
    rsi = v26396;

    // 0x1804c1bbd: mov rbx, rdi
    rbx = v26462;

    // 0x1804c1bc8: mov r8, rdx
    r8 = v26409;

    // 0x1804c1bdb: mov r11, rsi
    r11 = v26460;

    // 0x1804c1c23: mov r13, r8
    r13 = v26483;

    // 0x1804c1c4e: mov r8, rdx
    r8 = v26692;

    // 0x1804c1c51: xor r8, rdi
    r8 = v26699;

    // 0x1804c1c58: mov rcx, r8
    rcx = v26710;

    // 0x1804c1c5f: mov rsi, r8
    rsi = v26710;

    // 0x1804c1c69: movabs r14, 0x2252c4e9549462eb
    r14 = 0x2252c4e9549462eb;

    // 0x1804c1c73: mov r9, rdx
    r9 = v26692;

    // 0x1804c1c76: xor r9, r14
    r9 = v26739;

    // 0x1804c1c7d: mov rcx, r9
    rcx = v26750;

    // 0x1804c1c84: mov r10, r9
    r10 = v26750;

    // 0x1804c1cb6: mov r9, rdx
    r9 = v26692;

    // 0x1804c1cb9: xor r9, r8
    r9 = v26817;

    // 0x1804c1cc0: mov rcx, r9
    rcx = v26828;

    // 0x1804c1cc7: mov r10, r9
    r10 = v26828;

    // 0x1804c1cf5: xor rdx, rdi
    rdx = v26891;

    // 0x1804c1cfc: mov rcx, rdx
    rcx = v26900;

    // 0x1804c1d03: mov r9, rdx
    r9 = v26900;

    // 0x1804c1d50: mov rax, qword ptr [rbp - 0xd0]
    rax = v21071;

    // 0x1804c1d6e: mov r10, r11
    r10 = v26519;

    // 0x1804c1d71: shr r10, 0x10
    r10 = 0x0;

    // 0x1804c1d75: mov r9, qword ptr [rbp - 0xf0]
    r9 = v22318;

    // 0x1804c1db4: and bl, 0x1f
    rbx = 0x0;

    // 0x1804c1dcb: mov r8, qword ptr [rbp - 0xa0]
    r8 = v22383;

    // 0x1804c1de2: mov rax, r8
    rax = v27255;

    // 0x1804c1df8: mov r8, rsi
    r8 = v27287;

    // 0x1804c1e1c: mov rcx, r11
    rcx = v26519;

    // 0x1804c1e1f: shr rcx, 0x19
    rcx = 0x0;

    // 0x1804c1e23: mov r15, qword ptr [rbp - 0xc8]
    r15 = v22532;

    // 0x1804c1e2d: or sil, cl
    rsi = 0x0;

    // 0x1804c1e33: mov edi, 0x1ff
    rdi = 0x1ff;

    // 0x1804c1e38: and eax, edi
    rax = 0x0;

    // 0x1804c1e3a: and edx, edi
    rdx = 0x0;

    // 0x1804c1e3c: mov r9d, r8d
    r9 = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t275;
    *(uint8_t*)0x7fff001fee4e = t276;
    *(uint8_t*)0x7fff001fee4d = t277;
    *(uint8_t*)0x7fff001fee4c = t278;
    *(uint8_t*)0x7fff001fee4b = t279;
    *(uint8_t*)0x7fff001fee4a = t280;
    *(uint8_t*)0x7fff001fee49 = t281;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t282;
    *(uint8_t*)0x7fff001fee7e = t283;
    *(uint8_t*)0x7fff001fee7d = t284;
    *(uint8_t*)0x7fff001fee7c = t285;
    *(uint8_t*)0x7fff001fee7b = t286;
    *(uint8_t*)0x7fff001fee7a = t287;
    *(uint8_t*)0x7fff001fee79 = t288;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t289;
    *(uint8_t*)0x7fff001fee26 = t290;
    *(uint8_t*)0x7fff001fee25 = t291;
    *(uint8_t*)0x7fff001fee24 = t292;
    *(uint8_t*)0x7fff001fee23 = t293;
    *(uint8_t*)0x7fff001fee22 = t294;
    *(uint8_t*)0x7fff001fee21 = t295;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t296;
    *(uint8_t*)0x7fff001feebe = t297;
    *(uint8_t*)0x7fff001feebd = t298;
    *(uint8_t*)0x7fff001feebc = t299;
    *(uint8_t*)0x7fff001feebb = t300;
    *(uint8_t*)0x7fff001feeba = t301;
    *(uint8_t*)0x7fff001feeb9 = t302;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t303;
    *(uint8_t*)0x7fff001feec6 = t304;
    *(uint8_t*)0x7fff001feec5 = t305;
    *(uint8_t*)0x7fff001feec4 = t306;
    *(uint8_t*)0x7fff001feec3 = t307;
    *(uint8_t*)0x7fff001feec2 = t308;
    *(uint8_t*)0x7fff001feec1 = t309;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t310;
    *(uint8_t*)0x7fff001feee6 = t311;
    *(uint8_t*)0x7fff001feee5 = t312;
    *(uint8_t*)0x7fff001feee4 = t313;
    *(uint8_t*)0x7fff001feee3 = t314;
    *(uint8_t*)0x7fff001feee2 = t315;
    *(uint8_t*)0x7fff001feee1 = t316;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t317;
    *(uint8_t*)0x7fff001feefe = t318;
    *(uint8_t*)0x7fff001feefd = t319;
    *(uint8_t*)0x7fff001feefc = t320;
    *(uint8_t*)0x7fff001feefb = t321;
    *(uint8_t*)0x7fff001feefa = t322;
    *(uint8_t*)0x7fff001feef9 = t323;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t324;
    *(uint8_t*)0x7fff001fef0e = t325;
    *(uint8_t*)0x7fff001fef0d = t326;
    *(uint8_t*)0x7fff001fef0c = t327;
    *(uint8_t*)0x7fff001fef0b = t328;
    *(uint8_t*)0x7fff001fef0a = t329;
    *(uint8_t*)0x7fff001fef09 = t330;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t331;
    *(uint8_t*)0x7fff001fef36 = t332;
    *(uint8_t*)0x7fff001fef35 = t333;
    *(uint8_t*)0x7fff001fef34 = t334;
    *(uint8_t*)0x7fff001fef33 = t335;
    *(uint8_t*)0x7fff001fef32 = t336;
    *(uint8_t*)0x7fff001fef31 = t337;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t338;
    *(uint8_t*)0x7fff001fef66 = t339;
    *(uint8_t*)0x7fff001fef65 = t340;
    *(uint8_t*)0x7fff001fef64 = t341;
    *(uint8_t*)0x7fff001fef63 = t342;
    *(uint8_t*)0x7fff001fef62 = t343;
    *(uint8_t*)0x7fff001fef61 = t344;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t345;
    *(uint8_t*)0x7fff001fef7e = t346;
    *(uint8_t*)0x7fff001fef7d = t347;
    *(uint8_t*)0x7fff001fef7c = t348;
    *(uint8_t*)0x7fff001fef7b = t349;
    *(uint8_t*)0x7fff001fef7a = t350;
    *(uint8_t*)0x7fff001fef79 = t351;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t352;
    *(uint8_t*)0x7fff001fefbe = t353;
    *(uint8_t*)0x7fff001fefbd = t354;
    *(uint8_t*)0x7fff001fefbc = t355;
    *(uint8_t*)0x7fff001fefbb = t356;
    *(uint8_t*)0x7fff001fefba = t357;
    *(uint8_t*)0x7fff001fefb9 = t358;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803e3b77: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e88c9e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e88caf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180eed2ce: push rbp
    *(uint8_t*)0x7fff001fee37 = t352;
    *(uint8_t*)0x7fff001fee36 = t353;
    *(uint8_t*)0x7fff001fee35 = t354;
    *(uint8_t*)0x7fff001fee34 = t355;
    *(uint8_t*)0x7fff001fee33 = t356;
    *(uint8_t*)0x7fff001fee32 = t357;
    *(uint8_t*)0x7fff001fee31 = t358;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180eed2dd: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v2792;

    // 0x180eed2e9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t359;
    *(uint8_t*)0x7fff001fedf6 = t360;
    *(uint8_t*)0x7fff001fedf5 = t361;
    *(uint8_t*)0x7fff001fedf4 = t362;
    *(uint8_t*)0x7fff001fedf3 = t363;
    *(uint8_t*)0x7fff001fedf2 = t364;
    *(uint8_t*)0x7fff001fedf1 = t365;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x180eed2f2: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x1;
    *(uint8_t*)0x7fff001fec63 = 0x7f;
    *(uint8_t*)0x7fff001fec62 = 0xff;
    *(uint8_t*)0x7fff001fec61 = 0xb6;
    *(uint64_t*)0x7fff001fec60 = v2818;

    // 0x180eed2fe: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t366;
    *(uint8_t*)0x7fff001fed26 = t367;
    *(uint8_t*)0x7fff001fed25 = t368;
    *(uint8_t*)0x7fff001fed24 = t369;
    *(uint8_t*)0x7fff001fed23 = t370;
    *(uint8_t*)0x7fff001fed22 = t371;
    *(uint8_t*)0x7fff001fed21 = t372;
    *(uint64_t*)0x7fff001fed20 = v2831;

    // 0x180eed319: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9bc347d99c6f19d8;

    // 0x180eed33a: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2871;

    // 0x180eed370: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t373;
    *(uint8_t*)0x7fff001fed1e = t374;
    *(uint8_t*)0x7fff001fed1d = t375;
    *(uint8_t*)0x7fff001fed1c = t376;
    *(uint8_t*)0x7fff001fed1b = t377;
    *(uint8_t*)0x7fff001fed1a = t378;
    *(uint8_t*)0x7fff001fed19 = t379;
    *(uint64_t*)0x7fff001fed18 = v2925;

    // 0x180eed383: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t380;
    *(uint8_t*)0x7fff001fed3e = t381;
    *(uint8_t*)0x7fff001fed3d = t382;
    *(uint8_t*)0x7fff001fed3c = t383;
    *(uint8_t*)0x7fff001fed3b = t384;
    *(uint8_t*)0x7fff001fed3a = t385;
    *(uint8_t*)0x7fff001fed39 = t386;
    *(uint64_t*)0x7fff001fed38 = v2942;

    // 0x180eed392: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t387;
    *(uint8_t*)0x7fff001fee26 = t388;
    *(uint8_t*)0x7fff001fee25 = t389;
    *(uint8_t*)0x7fff001fee24 = t390;
    *(uint8_t*)0x7fff001fee23 = t391;
    *(uint8_t*)0x7fff001fee22 = t392;
    *(uint8_t*)0x7fff001fee21 = t393;
    *(uint64_t*)0x7fff001fee20 = v2955;

    // 0x180eed39e: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v2968;

    // 0x180eed3aa: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v2981;

    // 0x180eed3b9: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v2994;

    // 0x180eed3c8: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3007;

    // 0x180eed3fe: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t394;
    *(uint8_t*)0x7fff001fedee = t395;
    *(uint8_t*)0x7fff001feded = t396;
    *(uint8_t*)0x7fff001fedec = t397;
    *(uint8_t*)0x7fff001fedeb = t398;
    *(uint8_t*)0x7fff001fedea = t399;
    *(uint8_t*)0x7fff001fede9 = t400;
    *(uint64_t*)0x7fff001fede8 = v3041;

    // 0x180eed414: cmp rdx, rsi
    *(bytes<0>*)<sym> = v3061;

    // 0x180eed417: adc ecx, r15d
    *(bytes<0>*)<sym> = t401;

    // 0x180eed43e: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3139;

    // 0x180eed44f: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3163;

    // 0x180eed474: cmp r10, r9
    *(bytes<0>*)<sym> = 0xe1094830126cfe5b;

    // 0x180eed47e: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3221;

    // 0x180eed492: cmp r10, r9
    *(bytes<0>*)<sym> = 0xe1094830126cfe5c;

    // 0x180eed4b3: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3161;

    // 0x180eed4b7: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v3289;

    // 0x180eed4d5: mov qword ptr [rbp - 0xc8], r11
    *(uint64_t*)0x7fff001fed68 = v3253;

    // 0x180eed515: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t402;
    *(uint8_t*)0x7fff001fede6 = t403;
    *(uint8_t*)0x7fff001fede5 = t404;
    *(uint8_t*)0x7fff001fede4 = t405;
    *(uint8_t*)0x7fff001fede3 = t406;
    *(uint8_t*)0x7fff001fede2 = t407;
    *(uint8_t*)0x7fff001fede1 = t408;
    *(uint64_t*)0x7fff001fede0 = v3411;

    // 0x180eed51c: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3430;

    // 0x180eed520: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v2863;

    // 0x180eed52b: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t409;
    *(uint8_t*)0x7fff001fee0e = t410;
    *(uint8_t*)0x7fff001fee0d = t411;
    *(uint8_t*)0x7fff001fee0c = t412;
    *(uint8_t*)0x7fff001fee0b = t413;
    *(uint8_t*)0x7fff001fee0a = t414;
    *(uint8_t*)0x7fff001fee09 = t415;
    *(uint64_t*)0x7fff001fee08 = v3459;

    // 0x180eed549: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x61;
    *(uint8_t*)0x7fff001fed2e = 0xf7;
    *(uint8_t*)0x7fff001fed2d = 0x3c;
    *(uint8_t*)0x7fff001fed2c = 0x57;
    *(uint8_t*)0x7fff001fed2b = 0xe1;
    *(uint8_t*)0x7fff001fed2a = 0x8b;
    *(uint8_t*)0x7fff001fed29 = 0x8a;
    *(uint64_t*)0x7fff001fed28 = v3485;

    // 0x180eed559: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3506;

    // 0x180eed586: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v3405;

    // 0x180eed5a4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3596;

    // 0x180eed5ac: cmp r13, qword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t416;

    // 0x180eed5b0: adc ecx, r15d
    *(bytes<0>*)<sym> = t417;

    // 0x180eed5cf: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t418;
    *(uint8_t*)0x7fff001fedee = t419;
    *(uint8_t*)0x7fff001feded = t420;
    *(uint8_t*)0x7fff001fedec = t421;
    *(uint8_t*)0x7fff001fedeb = t422;
    *(uint8_t*)0x7fff001fedea = t423;
    *(uint8_t*)0x7fff001fede9 = t424;
    *(uint64_t*)0x7fff001fede8 = v3664;

    // 0x180eed5de: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v2844;

    // 0x180eed5fa: lea edx, [r14 + rsi]
    *(bytes<0>*)<sym> = t425;

    // 0x180eed610: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t426;
    *(uint8_t*)0x7fff001fed86 = t427;
    *(uint8_t*)0x7fff001fed85 = t428;
    *(uint8_t*)0x7fff001fed84 = t429;
    *(uint8_t*)0x7fff001fed83 = t430;
    *(uint8_t*)0x7fff001fed82 = t431;
    *(uint8_t*)0x7fff001fed81 = t432;
    *(uint64_t*)0x7fff001fed80 = v3756;

    // 0x180eed617: mov r9d, ecx
    *(bytes<0>*)<sym> = t433;

    // 0x180eed621: mov qword ptr [rbp - 0x1a8], r12
    *(uint64_t*)0x7fff001fec88 = v2673;

    // 0x180eed637: mov eax, esi
    *(bytes<0>*)<sym> = t425;

    // 0x180eed639: and eax, ebx
    *(bytes<0>*)<sym> = t434;

    // 0x180eed63b: and r10d, ebx
    *(bytes<0>*)<sym> = t435;

    // 0x180eed63e: and edx, ebx
    *(bytes<0>*)<sym> = t435;

    // 0x180eed647: mov edi, esi
    *(bytes<0>*)<sym> = t425;

    // 0x180eed649: shr edi, 0xd
    *(bytes<0>*)<sym> = t436;

    // 0x180eed650: and edi, ebx
    *(bytes<0>*)<sym> = t437;

    // 0x180eed655: cmp ax, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180eed65f: cmp dx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180eed66c: and r10d, ebx
    *(bytes<0>*)<sym> = t437;

    // 0x180eed675: and ebx, r15d
    *(bytes<0>*)<sym> = t438;

    // 0x180eed678: shl r15d, 0xd
    *(bytes<0>*)<sym> = t439;

    // 0x180eed67c: or r15d, edx
    *(bytes<0>*)<sym> = t440;

    // 0x180eed68a: mov edx, eax
    *(bytes<0>*)<sym> = t441;

    // 0x180eed68c: shr edx, 0x1a
    *(bytes<0>*)<sym> = t442;

    // 0x180eed696: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t443;
    *(uint8_t*)0x7fff001fed96 = t444;
    *(uint8_t*)0x7fff001fed95 = t445;
    *(uint8_t*)0x7fff001fed94 = t446;
    *(uint8_t*)0x7fff001fed93 = t447;
    *(uint8_t*)0x7fff001fed92 = t448;
    *(uint8_t*)0x7fff001fed91 = t449;
    *(uint64_t*)0x7fff001fed90 = v3988;

    // 0x180eed6a0: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4006;

    // 0x180eed6a4: cmp di, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180eed6ae: test r11d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180eed6bf: cmp bx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180eed6de: movups xmmword ptr [rax + r10], xmm0
    *(uint128_t*)0x7fff001fed00 = 0x61f73c57e18b8a12;

    // 0x180eed6ec: test r9d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180eed707: movzx eax, dl
    *(bytes<0>*)<sym> = t450;
    *(bytes<0>*)<sym> = t451;

    // 0x180eed70a: shl eax, 0x1a
    *(bytes<0>*)<sym> = t452;

    // 0x180eed70d: and r15d, 0x3ffffff
    *(bytes<0>*)<sym> = t453;

    // 0x180eed714: sub r15d, r12d
    *(bytes<0>*)<sym> = t454;

    // 0x180eed717: add eax, r15d
    *(bytes<0>*)<sym> = t455;

    // 0x180eed71a: add eax, 0x2fb4f57e
    *(bytes<0>*)<sym> = t456;

    // 0x180eed732: mov dword ptr [r13 + rcx], eax
    *(uint32_t*)0x7fff001fed00 = 0xde4c85e2;

    // 0x180eed770: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t457;
    *(uint8_t*)0x7fff001fee0e = t458;
    *(uint8_t*)0x7fff001fee0d = t459;
    *(uint8_t*)0x7fff001fee0c = t460;
    *(uint8_t*)0x7fff001fee0b = t461;
    *(uint8_t*)0x7fff001fee0a = t462;
    *(uint8_t*)0x7fff001fee09 = t463;
    *(uint64_t*)0x7fff001fee08 = v4298;

    // 0x180eed79e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t464;
    *(uint8_t*)0x7fff001fee1e = t465;
    *(uint8_t*)0x7fff001fee1d = t466;
    *(uint8_t*)0x7fff001fee1c = t467;
    *(uint8_t*)0x7fff001fee1b = t468;
    *(uint8_t*)0x7fff001fee1a = t469;
    *(uint8_t*)0x7fff001fee19 = t470;
    *(uint64_t*)0x7fff001fee18 = v4358;

    // 0x180eed7b9: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4379;

    // 0x180eed874: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180eed8ac: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v4512;

    // 0x180eed8bc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180eed8c5: mov dword ptr [rbp - 0xe4], ebx
    *(uint32_t*)0x7fff001fed4c = 0x1;

    // 0x180eed906: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180eed90d: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4793;

    // 0x180eed928: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4826;

    // 0x180eed9d4: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t471;
    *(uint8_t*)0x7fff001fedd6 = t472;
    *(uint8_t*)0x7fff001fedd5 = t473;
    *(uint8_t*)0x7fff001fedd4 = t474;
    *(uint8_t*)0x7fff001fedd3 = t475;
    *(uint8_t*)0x7fff001fedd2 = t476;
    *(uint8_t*)0x7fff001fedd1 = t477;
    *(uint64_t*)0x7fff001fedd0 = v4885;

    // 0x180eeda00: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t478;
    *(uint8_t*)0x7fff001fedb6 = t479;
    *(uint8_t*)0x7fff001fedb5 = t480;
    *(uint8_t*)0x7fff001fedb4 = t481;
    *(uint8_t*)0x7fff001fedb3 = t482;
    *(uint8_t*)0x7fff001fedb2 = t483;
    *(uint8_t*)0x7fff001fedb1 = t484;
    *(uint64_t*)0x7fff001fedb0 = v4981;

    // 0x180eeda3f: mov r11d, ecx
    *(bytes<0>*)<sym> = t485;

    // 0x180eeda42: mov dword ptr [rbp - 0xe0], ecx
    *(uint32_t*)0x7fff001fed50 = t485;

    // 0x180eeda83: cmp r10, rax
    *(bytes<0>*)<sym> = t486;

    // 0x180eeda89: mov esi, ecx
    *(bytes<0>*)<sym> = t487;

    // 0x180eeda8b: mov dword ptr [rbp - 0xdc], ecx
    *(uint8_t*)0x7fff001fed54 = t488;
    *(uint32_t*)0x7fff001fed54 = t487;

    // 0x180eedab0: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t489;
    *(uint8_t*)0x7fff001fec9e = t490;
    *(uint8_t*)0x7fff001fec9d = t491;
    *(uint8_t*)0x7fff001fec9c = t492;
    *(uint8_t*)0x7fff001fec9b = t493;
    *(uint8_t*)0x7fff001fec9a = t494;
    *(uint8_t*)0x7fff001fec99 = t495;
    *(uint64_t*)0x7fff001fec98 = v5252;

    // 0x180eedae2: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x5e;
    *(uint8_t*)0x7fff001fecc6 = 0x16;
    *(uint8_t*)0x7fff001fecc5 = 0xac;
    *(uint8_t*)0x7fff001fecc4 = 0x67;
    *(uint8_t*)0x7fff001fecc3 = 0xde;
    *(uint8_t*)0x7fff001fecc2 = 0x4c;
    *(uint8_t*)0x7fff001fecc1 = 0x86;
    *(uint64_t*)0x7fff001fecc0 = v5301;

    // 0x180eedb45: and ecx, esi
    *(bytes<0>*)<sym> = t496;

    // 0x180eedb47: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t497;
    *(uint8_t*)0x7fff001fedfe = t498;
    *(uint8_t*)0x7fff001fedfd = t499;
    *(uint8_t*)0x7fff001fedfc = t500;
    *(uint8_t*)0x7fff001fedfb = t501;
    *(uint8_t*)0x7fff001fedfa = t502;
    *(uint8_t*)0x7fff001fedf9 = t503;
    *(uint64_t*)0x7fff001fedf8 = v5411;

    // 0x180eedb6a: mov qword ptr [rbp - 0x168], rsi
    *(uint64_t*)0x7fff001fecc8 = v5465;

    // 0x180eedb78: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v5482;

    // 0x180eedc05: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x62;
    *(uint8_t*)0x7fff001fecde = 0x7;
    *(uint8_t*)0x7fff001fecdd = 0xa3;
    *(uint8_t*)0x7fff001fecdc = 0xd6;
    *(uint8_t*)0x7fff001fecdb = 0xe1;
    *(uint8_t*)0x7fff001fecda = 0xca;
    *(uint8_t*)0x7fff001fecd9 = 0x66;
    *(uint64_t*)0x7fff001fecd8 = v5624;

    // 0x180eedc8f: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5774;

    // 0x180eedcea: mov qword ptr [rbp - 0x148], r11
    *(uint64_t*)0x7fff001fece8 = v5887;

    // 0x180eedcf5: mov qword ptr [rbp - 0x150], r12
    *(uint64_t*)0x7fff001fece0 = v5902;

    // 0x180eedd16: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5931;

    // 0x180eedd5b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd2384489196c0b57;

    // 0x180eedd69: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v6034;

    // 0x180eeddcd: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v6156;

    // 0x180eedde0: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xcd322799ba1a7d8f;

    // 0x180eedde6: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v6195;

    // 0x180eede2f: mov word ptr [rcx + r10], r11w
    *(uint16_t*)0x7fff001fed00 = 0x8e16;

    // 0x180eede4b: mov qword ptr [rbp - 0x188], rax
    *(uint64_t*)0x7fff001feca8 = v6285;

    // 0x180eede89: mov eax, r10d
    *(bytes<0>*)<sym> = t504;

    // 0x180eede9c: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0xd;
    *(uint8_t*)0x7fff001fecb6 = 0xbd;
    *(uint8_t*)0x7fff001fecb5 = 0x27;
    *(uint8_t*)0x7fff001fecb4 = 0x87;
    *(uint8_t*)0x7fff001fecb3 = 0x79;
    *(uint8_t*)0x7fff001fecb2 = 0xa1;
    *(uint8_t*)0x7fff001fecb1 = 0x26;
    *(uint64_t*)0x7fff001fecb0 = v6379;

    // 0x180eeded8: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v6452;

    // 0x180eedeee: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6481;

    // 0x180eedf20: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6543;

    // 0x180eedf2c: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v6565;

    // 0x180eedfb4: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6706;

    // 0x180eedfbc: mov qword ptr [rbp - 0x138], r14
    *(uint64_t*)0x7fff001fecf8 = v6724;

    // 0x180eedfd7: cmp rdx, rax
    *(bytes<0>*)<sym> = t505;

    // 0x180eedfde: mov dword ptr [rbp - 0xd8], r14d
    *(uint32_t*)0x7fff001fed58 = t506;

    // 0x180eee024: cmp rdi, rax
    *(bytes<0>*)<sym> = t507;

    // 0x180eee02b: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v6853;

    // 0x180eee077: mov eax, r14d
    *(bytes<0>*)<sym> = t506;

    // 0x180eee094: cmp rdi, rax
    *(bytes<0>*)<sym> = t508;

    // 0x180eee09a: mov r14d, ecx
    *(bytes<0>*)<sym> = t509;

    // 0x180eee09d: mov dword ptr [rbp - 0xd4], ecx
    *(uint8_t*)0x7fff001fed5c = t510;
    *(uint32_t*)0x7fff001fed5c = t509;

    // 0x180eee0dd: mov qword ptr [r15 + r9], rcx
    *(uint64_t*)0x7fff001fed00 = v7024;

    // 0x180eee0f6: mov qword ptr [r15 + rcx], r9
    *(uint64_t*)0x7fff001fed00 = v7043;

    // 0x180eee155: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t511;
    *(uint8_t*)0x7fff001feda6 = t512;
    *(uint8_t*)0x7fff001feda5 = t513;
    *(uint8_t*)0x7fff001feda4 = t514;
    *(uint8_t*)0x7fff001feda3 = t515;
    *(uint8_t*)0x7fff001feda2 = t516;
    *(uint8_t*)0x7fff001feda1 = t517;
    *(uint64_t*)0x7fff001feda0 = v7171;

    // 0x180eee16b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7215;

    // 0x180eee1c0: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v7330;

    // 0x180eee1e9: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v7363;

    // 0x180eee1f4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t518;
    *(uint8_t*)0x7fff001fedf6 = t519;
    *(uint8_t*)0x7fff001fedf5 = t520;
    *(uint8_t*)0x7fff001fedf4 = t521;
    *(uint8_t*)0x7fff001fedf3 = t522;
    *(uint8_t*)0x7fff001fedf2 = t523;
    *(uint8_t*)0x7fff001fedf1 = t524;
    *(uint64_t*)0x7fff001fedf0 = v7383;

    // 0x180eee200: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7404;

    // 0x180eee21a: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v7430;

    // 0x180eee22f: mov esi, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x180eee231: shr esi, 6
    *(bytes<0>*)<sym> = t526;

    // 0x180eee234: mov eax, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x180eee236: shr eax, 0x13
    *(bytes<0>*)<sym> = t527;

    // 0x180eee239: xor eax, esi
    *(bytes<0>*)<sym> = t528;

    // 0x180eee23b: mov edi, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x180eee23d: shr edi, 0xb
    *(bytes<0>*)<sym> = t529;

    // 0x180eee240: mov esi, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x180eee242: shr esi, 0x18
    *(bytes<0>*)<sym> = t530;

    // 0x180eee245: xor esi, edi
    *(bytes<0>*)<sym> = t531;

    // 0x180eee247: xor eax, esi
    *(bytes<0>*)<sym> = t532;

    // 0x180eee249: mov esi, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x180eee24b: shr esi, 3
    *(bytes<0>*)<sym> = t533;

    // 0x180eee24e: xor edi, esi
    *(bytes<0>*)<sym> = t534;

    // 0x180eee250: mov ebx, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x180eee252: shr ebx, 0x10
    *(bytes<0>*)<sym> = t535;

    // 0x180eee255: xor ebx, edi
    *(bytes<0>*)<sym> = t536;

    // 0x180eee257: mov edi, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x180eee259: shr edi, 0xf
    *(bytes<0>*)<sym> = t537;

    // 0x180eee260: mov r8d, ecx
    *(bytes<0>*)<sym> = t525;

    // 0x180eee266: shr r8d, 0x1c
    *(bytes<0>*)<sym> = t538;

    // 0x180eee27c: lea edi, [r11*4]
    *(bytes<0>*)<sym> = t539;

    // 0x180eee28a: movzx edi, cl
    *(bytes<0>*)<sym> = t540;
    *(bytes<0>*)<sym> = t541;

    // 0x180eee28d: shl edi, 8
    *(bytes<0>*)<sym> = t542;

    // 0x180eee290: movzx r13d, al
    *(bytes<0>*)<sym> = t543;
    *(bytes<0>*)<sym> = t544;

    // 0x180eee294: or r13d, edi
    *(bytes<0>*)<sym> = t545;

    // 0x180eee297: mov eax, r11d
    *(bytes<0>*)<sym> = t546;

    // 0x180eee29a: shr eax, 0x14
    *(bytes<0>*)<sym> = t547;

    // 0x180eee29d: xor eax, esi
    *(bytes<0>*)<sym> = t548;

    // 0x180eee29f: mov esi, r11d
    *(bytes<0>*)<sym> = t546;

    // 0x180eee2a2: shr esi, 8
    *(bytes<0>*)<sym> = t549;

    // 0x180eee2a5: mov edi, r11d
    *(bytes<0>*)<sym> = t546;

    // 0x180eee2a8: shr edi, 7
    *(bytes<0>*)<sym> = t550;

    // 0x180eee2ab: xor edi, esi
    *(bytes<0>*)<sym> = t551;

    // 0x180eee2ad: xor edi, eax
    *(bytes<0>*)<sym> = t552;

    // 0x180eee2fe: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v7792;

    // 0x180eee312: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v7812;

    // 0x180eee326: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v7832;

    // 0x180eee345: movzx r11d, r11b
    *(bytes<0>*)<sym> = t553;
    *(bytes<0>*)<sym> = t554;

    // 0x180eee349: shl r11d, 0x10
    *(bytes<0>*)<sym> = t555;

    // 0x180eee34d: movzx r13d, r13w
    *(bytes<0>*)<sym> = t556;
    *(bytes<0>*)<sym> = t557;

    // 0x180eee351: or r13d, r11d
    *(bytes<0>*)<sym> = t558;

    // 0x180eee35b: mov ecx, r11d
    *(bytes<0>*)<sym> = t559;

    // 0x180eee35e: xor ecx, edi
    *(bytes<0>*)<sym> = t560;

    // 0x180eee367: mov edx, eax
    *(bytes<0>*)<sym> = t561;

    // 0x180eee36b: xor eax, edi
    *(bytes<0>*)<sym> = t562;

    // 0x180eee37a: movzx eax, r11b
    *(bytes<0>*)<sym> = t563;
    *(bytes<0>*)<sym> = t564;

    // 0x180eee37e: shl eax, 0x18
    *(bytes<0>*)<sym> = t565;

    // 0x180eee381: and r13d, 0xffffff
    *(bytes<0>*)<sym> = t566;

    // 0x180eee388: or r13d, eax
    *(bytes<0>*)<sym> = t567;

    // 0x180eee3f2: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v7318;

    // 0x180eee3fd: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v8192;

    // 0x180eee57a: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v8659;

    // 0x180eee622: mov qword ptr [r12], r8
    *(uint64_t*)0x7fff001fee40 = v8884;

    // 0x180eee62a: mov qword ptr [r12 + 0x38], r8
    *(uint64_t*)0x7fff001fee78 = v8897;

    // 0x180eee62f: mov qword ptr [r12 + 0x78], rcx
    *(uint64_t*)0x7fff001feeb8 = v8613;

    // 0x180eee634: mov qword ptr [r12 + 0x80], rax
    *(uint64_t*)0x7fff001feec0 = v8836;

    // 0x180eee6dc: mov qword ptr [r12 + 0xc0], rax
    *(uint64_t*)0x7fff001fef00 = v9077;

    // 0x180eee767: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t568;
    *(uint8_t*)0x7fff001fef0e = t569;
    *(uint8_t*)0x7fff001fef0d = t570;
    *(uint8_t*)0x7fff001fef0c = t571;
    *(uint8_t*)0x7fff001fef0b = t572;
    *(uint8_t*)0x7fff001fef0a = t573;
    *(uint8_t*)0x7fff001fef09 = t574;
    *(uint64_t*)0x7fff001fef08 = v8987;

    // 0x180eee784: and r9d, dword ptr [rbp - 0xd4]
    *(bytes<0>*)<sym> = t575;

    // 0x180eee792: mov ebx, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t506;

    // 0x180eee7b8: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v9045;

    // 0x180eee7db: mov qword ptr [r12 + 0x188], rcx
    *(uint64_t*)0x7fff001fefc8 = v9393;

    // 0x180eee7e3: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v9385;

    // 0x180eee813: xor esi, eax
    *(bytes<0>*)<sym> = t576;

    // 0x180eee837: imul edx, esi
    *(bytes<0>*)<sym> = t577;

    // 0x180eee83a: xor r8d, edi
    *(bytes<0>*)<sym> = t578;

    // 0x180eee83d: imul eax, r8d
    *(bytes<0>*)<sym> = t579;

    // 0x180eee841: xor eax, edx
    *(bytes<0>*)<sym> = t580;

    // 0x180eee84f: mov edx, esi
    *(bytes<0>*)<sym> = t581;

    // 0x180eee851: shl edx, cl
    *(bytes<0>*)<sym> = t582;

    // 0x180eee853: xor edx, esi
    *(bytes<0>*)<sym> = t583;

    // 0x180eee85b: mov ecx, eax
    *(bytes<0>*)<sym> = t584;

    // 0x180eee85d: shr esi, cl
    *(bytes<0>*)<sym> = t585;

    // 0x180eee85f: xor esi, edx
    *(bytes<0>*)<sym> = t586;

    // 0x180eee884: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v9633;

    // 0x180eee8fb: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9752;

    // 0x1803c12f3: call 0x1802925d0
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x12;
    *(uint64_t*)0x7fff001feff8 = 0x1803c12f8;

    // 0x1802925f3: cmp r8, 0xf
    *(bytes<0>*)<sym> = 0xff1;

    // 0x180292684: cmp r8, 0x20
    *(bytes<0>*)<sym> = 0xfe0;

    // 0x180292696: cmp dword ptr [rip + 0x7797b], 3
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x180292880: cmp r8, qword ptr [rip + 0x77799]
    *(bytes<0>*)<sym> = 0xfffffffffff81000;

    // 0x1802928aa: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xf70;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x0;
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint8_t*)0x18 = 0x0;
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint128_t*)0x10 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x2f = 0x0;
    *(uint8_t*)0x2e = 0x0;
    *(uint8_t*)0x2d = 0x0;
    *(uint8_t*)0x2c = 0x0;
    *(uint8_t*)0x2b = 0x0;
    *(uint8_t*)0x2a = 0x0;
    *(uint8_t*)0x29 = 0x0;
    *(uint8_t*)0x28 = 0x0;
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x0;
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint128_t*)0x20 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint8_t*)0x38 = 0x0;
    *(uint8_t*)0x37 = 0x0;
    *(uint8_t*)0x36 = 0x0;
    *(uint8_t*)0x35 = 0x0;
    *(uint8_t*)0x34 = 0x0;
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint128_t*)0x30 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x4f = 0x0;
    *(uint8_t*)0x4e = 0x0;
    *(uint8_t*)0x4d = 0x0;
    *(uint8_t*)0x4c = 0x0;
    *(uint8_t*)0x4b = 0x0;
    *(uint8_t*)0x4a = 0x0;
    *(uint8_t*)0x49 = 0x0;
    *(uint8_t*)0x48 = 0x0;
    *(uint8_t*)0x47 = 0x0;
    *(uint8_t*)0x46 = 0x0;
    *(uint8_t*)0x45 = 0x0;
    *(uint8_t*)0x44 = 0x0;
    *(uint8_t*)0x43 = 0x0;
    *(uint8_t*)0x42 = 0x0;
    *(uint8_t*)0x41 = 0x0;
    *(uint128_t*)0x40 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x5f = 0x0;
    *(uint8_t*)0x5e = 0x0;
    *(uint8_t*)0x5d = 0x0;
    *(uint8_t*)0x5c = 0x0;
    *(uint8_t*)0x5b = 0x0;
    *(uint8_t*)0x5a = 0x0;
    *(uint8_t*)0x59 = 0x0;
    *(uint8_t*)0x58 = 0x0;
    *(uint8_t*)0x57 = 0x0;
    *(uint8_t*)0x56 = 0x0;
    *(uint8_t*)0x55 = 0x0;
    *(uint8_t*)0x54 = 0x0;
    *(uint8_t*)0x53 = 0x0;
    *(uint8_t*)0x52 = 0x0;
    *(uint8_t*)0x51 = 0x0;
    *(uint128_t*)0x50 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x6f = 0x0;
    *(uint8_t*)0x6e = 0x0;
    *(uint8_t*)0x6d = 0x0;
    *(uint8_t*)0x6c = 0x0;
    *(uint8_t*)0x6b = 0x0;
    *(uint8_t*)0x6a = 0x0;
    *(uint8_t*)0x69 = 0x0;
    *(uint8_t*)0x68 = 0x0;
    *(uint8_t*)0x67 = 0x0;
    *(uint8_t*)0x66 = 0x0;
    *(uint8_t*)0x65 = 0x0;
    *(uint8_t*)0x64 = 0x0;
    *(uint8_t*)0x63 = 0x0;
    *(uint8_t*)0x62 = 0x0;
    *(uint8_t*)0x61 = 0x0;
    *(uint128_t*)0x60 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7f = 0x0;
    *(uint8_t*)0x7e = 0x0;
    *(uint8_t*)0x7d = 0x0;
    *(uint8_t*)0x7c = 0x0;
    *(uint8_t*)0x7b = 0x0;
    *(uint8_t*)0x7a = 0x0;
    *(uint8_t*)0x79 = 0x0;
    *(uint8_t*)0x78 = 0x0;
    *(uint8_t*)0x77 = 0x0;
    *(uint8_t*)0x76 = 0x0;
    *(uint8_t*)0x75 = 0x0;
    *(uint8_t*)0x74 = 0x0;
    *(uint8_t*)0x73 = 0x0;
    *(uint8_t*)0x72 = 0x0;
    *(uint8_t*)0x71 = 0x0;
    *(uint128_t*)0x70 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x8f = 0x0;
    *(uint8_t*)0x8e = 0x0;
    *(uint8_t*)0x8d = 0x0;
    *(uint8_t*)0x8c = 0x0;
    *(uint8_t*)0x8b = 0x0;
    *(uint8_t*)0x8a = 0x0;
    *(uint8_t*)0x89 = 0x0;
    *(uint8_t*)0x88 = 0x0;
    *(uint8_t*)0x87 = 0x0;
    *(uint8_t*)0x86 = 0x0;
    *(uint8_t*)0x85 = 0x0;
    *(uint8_t*)0x84 = 0x0;
    *(uint8_t*)0x83 = 0x0;
    *(uint8_t*)0x82 = 0x0;
    *(uint8_t*)0x81 = 0x0;
    *(uint128_t*)0x80 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xef0;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x9f = 0x0;
    *(uint8_t*)0x9e = 0x0;
    *(uint8_t*)0x9d = 0x0;
    *(uint8_t*)0x9c = 0x0;
    *(uint8_t*)0x9b = 0x0;
    *(uint8_t*)0x9a = 0x0;
    *(uint8_t*)0x99 = 0x0;
    *(uint8_t*)0x98 = 0x0;
    *(uint8_t*)0x97 = 0x0;
    *(uint8_t*)0x96 = 0x0;
    *(uint8_t*)0x95 = 0x0;
    *(uint8_t*)0x94 = 0x0;
    *(uint8_t*)0x93 = 0x0;
    *(uint8_t*)0x92 = 0x0;
    *(uint8_t*)0x91 = 0x0;
    *(uint128_t*)0x90 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0xaf = 0x0;
    *(uint8_t*)0xae = 0x0;
    *(uint8_t*)0xad = 0x0;
    *(uint8_t*)0xac = 0x0;
    *(uint8_t*)0xab = 0x0;
    *(uint8_t*)0xaa = 0x0;
    *(uint8_t*)0xa9 = 0x0;
    *(uint8_t*)0xa8 = 0x0;
    *(uint8_t*)0xa7 = 0x0;
    *(uint8_t*)0xa6 = 0x0;
    *(uint8_t*)0xa5 = 0x0;
    *(uint8_t*)0xa4 = 0x0;
    *(uint8_t*)0xa3 = 0x0;
    *(uint8_t*)0xa2 = 0x0;
    *(uint8_t*)0xa1 = 0x0;
    *(uint128_t*)0xa0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0xbf = 0x0;
    *(uint8_t*)0xbe = 0x0;
    *(uint8_t*)0xbd = 0x0;
    *(uint8_t*)0xbc = 0x0;
    *(uint8_t*)0xbb = 0x0;
    *(uint8_t*)0xba = 0x0;
    *(uint8_t*)0xb9 = 0x0;
    *(uint8_t*)0xb8 = 0x0;
    *(uint8_t*)0xb7 = 0x0;
    *(uint8_t*)0xb6 = 0x0;
    *(uint8_t*)0xb5 = 0x0;
    *(uint8_t*)0xb4 = 0x0;
    *(uint8_t*)0xb3 = 0x0;
    *(uint8_t*)0xb2 = 0x0;
    *(uint8_t*)0xb1 = 0x0;
    *(uint128_t*)0xb0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0xcf = 0x0;
    *(uint8_t*)0xce = 0x0;
    *(uint8_t*)0xcd = 0x0;
    *(uint8_t*)0xcc = 0x0;
    *(uint8_t*)0xcb = 0x0;
    *(uint8_t*)0xca = 0x0;
    *(uint8_t*)0xc9 = 0x0;
    *(uint8_t*)0xc8 = 0x0;
    *(uint8_t*)0xc7 = 0x0;
    *(uint8_t*)0xc6 = 0x0;
    *(uint8_t*)0xc5 = 0x0;
    *(uint8_t*)0xc4 = 0x0;
    *(uint8_t*)0xc3 = 0x0;
    *(uint8_t*)0xc2 = 0x0;
    *(uint8_t*)0xc1 = 0x0;
    *(uint128_t*)0xc0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0xdf = 0x0;
    *(uint8_t*)0xde = 0x0;
    *(uint8_t*)0xdd = 0x0;
    *(uint8_t*)0xdc = 0x0;
    *(uint8_t*)0xdb = 0x0;
    *(uint8_t*)0xda = 0x0;
    *(uint8_t*)0xd9 = 0x0;
    *(uint8_t*)0xd8 = 0x0;
    *(uint8_t*)0xd7 = 0x0;
    *(uint8_t*)0xd6 = 0x0;
    *(uint8_t*)0xd5 = 0x0;
    *(uint8_t*)0xd4 = 0x0;
    *(uint8_t*)0xd3 = 0x0;
    *(uint8_t*)0xd2 = 0x0;
    *(uint8_t*)0xd1 = 0x0;
    *(uint128_t*)0xd0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0xef = 0x0;
    *(uint8_t*)0xee = 0x0;
    *(uint8_t*)0xed = 0x0;
    *(uint8_t*)0xec = 0x0;
    *(uint8_t*)0xeb = 0x0;
    *(uint8_t*)0xea = 0x0;
    *(uint8_t*)0xe9 = 0x0;
    *(uint8_t*)0xe8 = 0x0;
    *(uint8_t*)0xe7 = 0x0;
    *(uint8_t*)0xe6 = 0x0;
    *(uint8_t*)0xe5 = 0x0;
    *(uint8_t*)0xe4 = 0x0;
    *(uint8_t*)0xe3 = 0x0;
    *(uint8_t*)0xe2 = 0x0;
    *(uint8_t*)0xe1 = 0x0;
    *(uint128_t*)0xe0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0xff = 0x0;
    *(uint8_t*)0xfe = 0x0;
    *(uint8_t*)0xfd = 0x0;
    *(uint8_t*)0xfc = 0x0;
    *(uint8_t*)0xfb = 0x0;
    *(uint8_t*)0xfa = 0x0;
    *(uint8_t*)0xf9 = 0x0;
    *(uint8_t*)0xf8 = 0x0;
    *(uint8_t*)0xf7 = 0x0;
    *(uint8_t*)0xf6 = 0x0;
    *(uint8_t*)0xf5 = 0x0;
    *(uint8_t*)0xf4 = 0x0;
    *(uint8_t*)0xf3 = 0x0;
    *(uint8_t*)0xf2 = 0x0;
    *(uint8_t*)0xf1 = 0x0;
    *(uint128_t*)0xf0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x10f = 0x0;
    *(uint8_t*)0x10e = 0x0;
    *(uint8_t*)0x10d = 0x0;
    *(uint8_t*)0x10c = 0x0;
    *(uint8_t*)0x10b = 0x0;
    *(uint8_t*)0x10a = 0x0;
    *(uint8_t*)0x109 = 0x0;
    *(uint8_t*)0x108 = 0x0;
    *(uint8_t*)0x107 = 0x0;
    *(uint8_t*)0x106 = 0x0;
    *(uint8_t*)0x105 = 0x0;
    *(uint8_t*)0x104 = 0x0;
    *(uint8_t*)0x103 = 0x0;
    *(uint8_t*)0x102 = 0x0;
    *(uint8_t*)0x101 = 0x0;
    *(uint128_t*)0x100 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xe70;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x11f = 0x0;
    *(uint8_t*)0x11e = 0x0;
    *(uint8_t*)0x11d = 0x0;
    *(uint8_t*)0x11c = 0x0;
    *(uint8_t*)0x11b = 0x0;
    *(uint8_t*)0x11a = 0x0;
    *(uint8_t*)0x119 = 0x0;
    *(uint8_t*)0x118 = 0x0;
    *(uint8_t*)0x117 = 0x0;
    *(uint8_t*)0x116 = 0x0;
    *(uint8_t*)0x115 = 0x0;
    *(uint8_t*)0x114 = 0x0;
    *(uint8_t*)0x113 = 0x0;
    *(uint8_t*)0x112 = 0x0;
    *(uint8_t*)0x111 = 0x0;
    *(uint128_t*)0x110 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x12f = 0x0;
    *(uint8_t*)0x12e = 0x0;
    *(uint8_t*)0x12d = 0x0;
    *(uint8_t*)0x12c = 0x0;
    *(uint8_t*)0x12b = 0x0;
    *(uint8_t*)0x12a = 0x0;
    *(uint8_t*)0x129 = 0x0;
    *(uint8_t*)0x128 = 0x0;
    *(uint8_t*)0x127 = 0x0;
    *(uint8_t*)0x126 = 0x0;
    *(uint8_t*)0x125 = 0x0;
    *(uint8_t*)0x124 = 0x0;
    *(uint8_t*)0x123 = 0x0;
    *(uint8_t*)0x122 = 0x0;
    *(uint8_t*)0x121 = 0x0;
    *(uint128_t*)0x120 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x13f = 0x0;
    *(uint8_t*)0x13e = 0x0;
    *(uint8_t*)0x13d = 0x0;
    *(uint8_t*)0x13c = 0x0;
    *(uint8_t*)0x13b = 0x0;
    *(uint8_t*)0x13a = 0x0;
    *(uint8_t*)0x139 = 0x0;
    *(uint8_t*)0x138 = 0x0;
    *(uint8_t*)0x137 = 0x0;
    *(uint8_t*)0x136 = 0x0;
    *(uint8_t*)0x135 = 0x0;
    *(uint8_t*)0x134 = 0x0;
    *(uint8_t*)0x133 = 0x0;
    *(uint8_t*)0x132 = 0x0;
    *(uint8_t*)0x131 = 0x0;
    *(uint128_t*)0x130 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x14f = 0x0;
    *(uint8_t*)0x14e = 0x0;
    *(uint8_t*)0x14d = 0x0;
    *(uint8_t*)0x14c = 0x0;
    *(uint8_t*)0x14b = 0x0;
    *(uint8_t*)0x14a = 0x0;
    *(uint8_t*)0x149 = 0x0;
    *(uint8_t*)0x148 = 0x0;
    *(uint8_t*)0x147 = 0x0;
    *(uint8_t*)0x146 = 0x0;
    *(uint8_t*)0x145 = 0x0;
    *(uint8_t*)0x144 = 0x0;
    *(uint8_t*)0x143 = 0x0;
    *(uint8_t*)0x142 = 0x0;
    *(uint8_t*)0x141 = 0x0;
    *(uint128_t*)0x140 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x15f = 0x0;
    *(uint8_t*)0x15e = 0x0;
    *(uint8_t*)0x15d = 0x0;
    *(uint8_t*)0x15c = 0x0;
    *(uint8_t*)0x15b = 0x0;
    *(uint8_t*)0x15a = 0x0;
    *(uint8_t*)0x159 = 0x0;
    *(uint8_t*)0x158 = 0x0;
    *(uint8_t*)0x157 = 0x0;
    *(uint8_t*)0x156 = 0x0;
    *(uint8_t*)0x155 = 0x0;
    *(uint8_t*)0x154 = 0x0;
    *(uint8_t*)0x153 = 0x0;
    *(uint8_t*)0x152 = 0x0;
    *(uint8_t*)0x151 = 0x0;
    *(uint128_t*)0x150 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x16f = 0x0;
    *(uint8_t*)0x16e = 0x0;
    *(uint8_t*)0x16d = 0x0;
    *(uint8_t*)0x16c = 0x0;
    *(uint8_t*)0x16b = 0x0;
    *(uint8_t*)0x16a = 0x0;
    *(uint8_t*)0x169 = 0x0;
    *(uint8_t*)0x168 = 0x0;
    *(uint8_t*)0x167 = 0x0;
    *(uint8_t*)0x166 = 0x0;
    *(uint8_t*)0x165 = 0x0;
    *(uint8_t*)0x164 = 0x0;
    *(uint8_t*)0x163 = 0x0;
    *(uint8_t*)0x162 = 0x0;
    *(uint8_t*)0x161 = 0x0;
    *(uint128_t*)0x160 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x17f = 0x0;
    *(uint8_t*)0x17e = 0x0;
    *(uint8_t*)0x17d = 0x0;
    *(uint8_t*)0x17c = 0x0;
    *(uint8_t*)0x17b = 0x0;
    *(uint8_t*)0x17a = 0x0;
    *(uint8_t*)0x179 = 0x0;
    *(uint8_t*)0x178 = 0x0;
    *(uint8_t*)0x177 = 0x0;
    *(uint8_t*)0x176 = 0x0;
    *(uint8_t*)0x175 = 0x0;
    *(uint8_t*)0x174 = 0x0;
    *(uint8_t*)0x173 = 0x0;
    *(uint8_t*)0x172 = 0x0;
    *(uint8_t*)0x171 = 0x0;
    *(uint128_t*)0x170 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x18f = 0x0;
    *(uint8_t*)0x18e = 0x0;
    *(uint8_t*)0x18d = 0x0;
    *(uint8_t*)0x18c = 0x0;
    *(uint8_t*)0x18b = 0x0;
    *(uint8_t*)0x18a = 0x0;
    *(uint8_t*)0x189 = 0x0;
    *(uint8_t*)0x188 = 0x0;
    *(uint8_t*)0x187 = 0x0;
    *(uint8_t*)0x186 = 0x0;
    *(uint8_t*)0x185 = 0x0;
    *(uint8_t*)0x184 = 0x0;
    *(uint8_t*)0x183 = 0x0;
    *(uint8_t*)0x182 = 0x0;
    *(uint8_t*)0x181 = 0x0;
    *(uint128_t*)0x180 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xdf0;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x19f = 0x0;
    *(uint8_t*)0x19e = 0x0;
    *(uint8_t*)0x19d = 0x0;
    *(uint8_t*)0x19c = 0x0;
    *(uint8_t*)0x19b = 0x0;
    *(uint8_t*)0x19a = 0x0;
    *(uint8_t*)0x199 = 0x0;
    *(uint8_t*)0x198 = 0x0;
    *(uint8_t*)0x197 = 0x0;
    *(uint8_t*)0x196 = 0x0;
    *(uint8_t*)0x195 = 0x0;
    *(uint8_t*)0x194 = 0x0;
    *(uint8_t*)0x193 = 0x0;
    *(uint8_t*)0x192 = 0x0;
    *(uint8_t*)0x191 = 0x0;
    *(uint128_t*)0x190 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x1af = 0x0;
    *(uint8_t*)0x1ae = 0x0;
    *(uint8_t*)0x1ad = 0x0;
    *(uint8_t*)0x1ac = 0x0;
    *(uint8_t*)0x1ab = 0x0;
    *(uint8_t*)0x1aa = 0x0;
    *(uint8_t*)0x1a9 = 0x0;
    *(uint8_t*)0x1a8 = 0x0;
    *(uint8_t*)0x1a7 = 0x0;
    *(uint8_t*)0x1a6 = 0x0;
    *(uint8_t*)0x1a5 = 0x0;
    *(uint8_t*)0x1a4 = 0x0;
    *(uint8_t*)0x1a3 = 0x0;
    *(uint8_t*)0x1a2 = 0x0;
    *(uint8_t*)0x1a1 = 0x0;
    *(uint128_t*)0x1a0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x1bf = 0x0;
    *(uint8_t*)0x1be = 0x0;
    *(uint8_t*)0x1bd = 0x0;
    *(uint8_t*)0x1bc = 0x0;
    *(uint8_t*)0x1bb = 0x0;
    *(uint8_t*)0x1ba = 0x0;
    *(uint8_t*)0x1b9 = 0x0;
    *(uint8_t*)0x1b8 = 0x0;
    *(uint8_t*)0x1b7 = 0x0;
    *(uint8_t*)0x1b6 = 0x0;
    *(uint8_t*)0x1b5 = 0x0;
    *(uint8_t*)0x1b4 = 0x0;
    *(uint8_t*)0x1b3 = 0x0;
    *(uint8_t*)0x1b2 = 0x0;
    *(uint8_t*)0x1b1 = 0x0;
    *(uint128_t*)0x1b0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x1cf = 0x0;
    *(uint8_t*)0x1ce = 0x0;
    *(uint8_t*)0x1cd = 0x0;
    *(uint8_t*)0x1cc = 0x0;
    *(uint8_t*)0x1cb = 0x0;
    *(uint8_t*)0x1ca = 0x0;
    *(uint8_t*)0x1c9 = 0x0;
    *(uint8_t*)0x1c8 = 0x0;
    *(uint8_t*)0x1c7 = 0x0;
    *(uint8_t*)0x1c6 = 0x0;
    *(uint8_t*)0x1c5 = 0x0;
    *(uint8_t*)0x1c4 = 0x0;
    *(uint8_t*)0x1c3 = 0x0;
    *(uint8_t*)0x1c2 = 0x0;
    *(uint8_t*)0x1c1 = 0x0;
    *(uint128_t*)0x1c0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x1df = 0x0;
    *(uint8_t*)0x1de = 0x0;
    *(uint8_t*)0x1dd = 0x0;
    *(uint8_t*)0x1dc = 0x0;
    *(uint8_t*)0x1db = 0x0;
    *(uint8_t*)0x1da = 0x0;
    *(uint8_t*)0x1d9 = 0x0;
    *(uint8_t*)0x1d8 = 0x0;
    *(uint8_t*)0x1d7 = 0x0;
    *(uint8_t*)0x1d6 = 0x0;
    *(uint8_t*)0x1d5 = 0x0;
    *(uint8_t*)0x1d4 = 0x0;
    *(uint8_t*)0x1d3 = 0x0;
    *(uint8_t*)0x1d2 = 0x0;
    *(uint8_t*)0x1d1 = 0x0;
    *(uint128_t*)0x1d0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x1ef = 0x0;
    *(uint8_t*)0x1ee = 0x0;
    *(uint8_t*)0x1ed = 0x0;
    *(uint8_t*)0x1ec = 0x0;
    *(uint8_t*)0x1eb = 0x0;
    *(uint8_t*)0x1ea = 0x0;
    *(uint8_t*)0x1e9 = 0x0;
    *(uint8_t*)0x1e8 = 0x0;
    *(uint8_t*)0x1e7 = 0x0;
    *(uint8_t*)0x1e6 = 0x0;
    *(uint8_t*)0x1e5 = 0x0;
    *(uint8_t*)0x1e4 = 0x0;
    *(uint8_t*)0x1e3 = 0x0;
    *(uint8_t*)0x1e2 = 0x0;
    *(uint8_t*)0x1e1 = 0x0;
    *(uint128_t*)0x1e0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x1ff = 0x0;
    *(uint8_t*)0x1fe = 0x0;
    *(uint8_t*)0x1fd = 0x0;
    *(uint8_t*)0x1fc = 0x0;
    *(uint8_t*)0x1fb = 0x0;
    *(uint8_t*)0x1fa = 0x0;
    *(uint8_t*)0x1f9 = 0x0;
    *(uint8_t*)0x1f8 = 0x0;
    *(uint8_t*)0x1f7 = 0x0;
    *(uint8_t*)0x1f6 = 0x0;
    *(uint8_t*)0x1f5 = 0x0;
    *(uint8_t*)0x1f4 = 0x0;
    *(uint8_t*)0x1f3 = 0x0;
    *(uint8_t*)0x1f2 = 0x0;
    *(uint8_t*)0x1f1 = 0x0;
    *(uint128_t*)0x1f0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x20f = 0x0;
    *(uint8_t*)0x20e = 0x0;
    *(uint8_t*)0x20d = 0x0;
    *(uint8_t*)0x20c = 0x0;
    *(uint8_t*)0x20b = 0x0;
    *(uint8_t*)0x20a = 0x0;
    *(uint8_t*)0x209 = 0x0;
    *(uint8_t*)0x208 = 0x0;
    *(uint8_t*)0x207 = 0x0;
    *(uint8_t*)0x206 = 0x0;
    *(uint8_t*)0x205 = 0x0;
    *(uint8_t*)0x204 = 0x0;
    *(uint8_t*)0x203 = 0x0;
    *(uint8_t*)0x202 = 0x0;
    *(uint8_t*)0x201 = 0x0;
    *(uint128_t*)0x200 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xd70;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x21f = 0x0;
    *(uint8_t*)0x21e = 0x0;
    *(uint8_t*)0x21d = 0x0;
    *(uint8_t*)0x21c = 0x0;
    *(uint8_t*)0x21b = 0x0;
    *(uint8_t*)0x21a = 0x0;
    *(uint8_t*)0x219 = 0x0;
    *(uint8_t*)0x218 = 0x0;
    *(uint8_t*)0x217 = 0x0;
    *(uint8_t*)0x216 = 0x0;
    *(uint8_t*)0x215 = 0x0;
    *(uint8_t*)0x214 = 0x0;
    *(uint8_t*)0x213 = 0x0;
    *(uint8_t*)0x212 = 0x0;
    *(uint8_t*)0x211 = 0x0;
    *(uint128_t*)0x210 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x22f = 0x0;
    *(uint8_t*)0x22e = 0x0;
    *(uint8_t*)0x22d = 0x0;
    *(uint8_t*)0x22c = 0x0;
    *(uint8_t*)0x22b = 0x0;
    *(uint8_t*)0x22a = 0x0;
    *(uint8_t*)0x229 = 0x0;
    *(uint8_t*)0x228 = 0x0;
    *(uint8_t*)0x227 = 0x0;
    *(uint8_t*)0x226 = 0x0;
    *(uint8_t*)0x225 = 0x0;
    *(uint8_t*)0x224 = 0x0;
    *(uint8_t*)0x223 = 0x0;
    *(uint8_t*)0x222 = 0x0;
    *(uint8_t*)0x221 = 0x0;
    *(uint128_t*)0x220 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x23f = 0x0;
    *(uint8_t*)0x23e = 0x0;
    *(uint8_t*)0x23d = 0x0;
    *(uint8_t*)0x23c = 0x0;
    *(uint8_t*)0x23b = 0x0;
    *(uint8_t*)0x23a = 0x0;
    *(uint8_t*)0x239 = 0x0;
    *(uint8_t*)0x238 = 0x0;
    *(uint8_t*)0x237 = 0x0;
    *(uint8_t*)0x236 = 0x0;
    *(uint8_t*)0x235 = 0x0;
    *(uint8_t*)0x234 = 0x0;
    *(uint8_t*)0x233 = 0x0;
    *(uint8_t*)0x232 = 0x0;
    *(uint8_t*)0x231 = 0x0;
    *(uint128_t*)0x230 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x24f = 0x0;
    *(uint8_t*)0x24e = 0x0;
    *(uint8_t*)0x24d = 0x0;
    *(uint8_t*)0x24c = 0x0;
    *(uint8_t*)0x24b = 0x0;
    *(uint8_t*)0x24a = 0x0;
    *(uint8_t*)0x249 = 0x0;
    *(uint8_t*)0x248 = 0x0;
    *(uint8_t*)0x247 = 0x0;
    *(uint8_t*)0x246 = 0x0;
    *(uint8_t*)0x245 = 0x0;
    *(uint8_t*)0x244 = 0x0;
    *(uint8_t*)0x243 = 0x0;
    *(uint8_t*)0x242 = 0x0;
    *(uint8_t*)0x241 = 0x0;
    *(uint128_t*)0x240 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x25f = 0x0;
    *(uint8_t*)0x25e = 0x0;
    *(uint8_t*)0x25d = 0x0;
    *(uint8_t*)0x25c = 0x0;
    *(uint8_t*)0x25b = 0x0;
    *(uint8_t*)0x25a = 0x0;
    *(uint8_t*)0x259 = 0x0;
    *(uint8_t*)0x258 = 0x0;
    *(uint8_t*)0x257 = 0x0;
    *(uint8_t*)0x256 = 0x0;
    *(uint8_t*)0x255 = 0x0;
    *(uint8_t*)0x254 = 0x0;
    *(uint8_t*)0x253 = 0x0;
    *(uint8_t*)0x252 = 0x0;
    *(uint8_t*)0x251 = 0x0;
    *(uint128_t*)0x250 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x26f = 0x0;
    *(uint8_t*)0x26e = 0x0;
    *(uint8_t*)0x26d = 0x0;
    *(uint8_t*)0x26c = 0x0;
    *(uint8_t*)0x26b = 0x0;
    *(uint8_t*)0x26a = 0x0;
    *(uint8_t*)0x269 = 0x0;
    *(uint8_t*)0x268 = 0x0;
    *(uint8_t*)0x267 = 0x0;
    *(uint8_t*)0x266 = 0x0;
    *(uint8_t*)0x265 = 0x0;
    *(uint8_t*)0x264 = 0x0;
    *(uint8_t*)0x263 = 0x0;
    *(uint8_t*)0x262 = 0x0;
    *(uint8_t*)0x261 = 0x0;
    *(uint128_t*)0x260 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x27f = 0x0;
    *(uint8_t*)0x27e = 0x0;
    *(uint8_t*)0x27d = 0x0;
    *(uint8_t*)0x27c = 0x0;
    *(uint8_t*)0x27b = 0x0;
    *(uint8_t*)0x27a = 0x0;
    *(uint8_t*)0x279 = 0x0;
    *(uint8_t*)0x278 = 0x0;
    *(uint8_t*)0x277 = 0x0;
    *(uint8_t*)0x276 = 0x0;
    *(uint8_t*)0x275 = 0x0;
    *(uint8_t*)0x274 = 0x0;
    *(uint8_t*)0x273 = 0x0;
    *(uint8_t*)0x272 = 0x0;
    *(uint8_t*)0x271 = 0x0;
    *(uint128_t*)0x270 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x28f = 0x0;
    *(uint8_t*)0x28e = 0x0;
    *(uint8_t*)0x28d = 0x0;
    *(uint8_t*)0x28c = 0x0;
    *(uint8_t*)0x28b = 0x0;
    *(uint8_t*)0x28a = 0x0;
    *(uint8_t*)0x289 = 0x0;
    *(uint8_t*)0x288 = 0x0;
    *(uint8_t*)0x287 = 0x0;
    *(uint8_t*)0x286 = 0x0;
    *(uint8_t*)0x285 = 0x0;
    *(uint8_t*)0x284 = 0x0;
    *(uint8_t*)0x283 = 0x0;
    *(uint8_t*)0x282 = 0x0;
    *(uint8_t*)0x281 = 0x0;
    *(uint128_t*)0x280 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xcf0;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x29f = 0x0;
    *(uint8_t*)0x29e = 0x0;
    *(uint8_t*)0x29d = 0x0;
    *(uint8_t*)0x29c = 0x0;
    *(uint8_t*)0x29b = 0x0;
    *(uint8_t*)0x29a = 0x0;
    *(uint8_t*)0x299 = 0x0;
    *(uint8_t*)0x298 = 0x0;
    *(uint8_t*)0x297 = 0x0;
    *(uint8_t*)0x296 = 0x0;
    *(uint8_t*)0x295 = 0x0;
    *(uint8_t*)0x294 = 0x0;
    *(uint8_t*)0x293 = 0x0;
    *(uint8_t*)0x292 = 0x0;
    *(uint8_t*)0x291 = 0x0;
    *(uint128_t*)0x290 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x2af = 0x0;
    *(uint8_t*)0x2ae = 0x0;
    *(uint8_t*)0x2ad = 0x0;
    *(uint8_t*)0x2ac = 0x0;
    *(uint8_t*)0x2ab = 0x0;
    *(uint8_t*)0x2aa = 0x0;
    *(uint8_t*)0x2a9 = 0x0;
    *(uint8_t*)0x2a8 = 0x0;
    *(uint8_t*)0x2a7 = 0x0;
    *(uint8_t*)0x2a6 = 0x0;
    *(uint8_t*)0x2a5 = 0x0;
    *(uint8_t*)0x2a4 = 0x0;
    *(uint8_t*)0x2a3 = 0x0;
    *(uint8_t*)0x2a2 = 0x0;
    *(uint8_t*)0x2a1 = 0x0;
    *(uint128_t*)0x2a0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x2bf = 0x0;
    *(uint8_t*)0x2be = 0x0;
    *(uint8_t*)0x2bd = 0x0;
    *(uint8_t*)0x2bc = 0x0;
    *(uint8_t*)0x2bb = 0x0;
    *(uint8_t*)0x2ba = 0x0;
    *(uint8_t*)0x2b9 = 0x0;
    *(uint8_t*)0x2b8 = 0x0;
    *(uint8_t*)0x2b7 = 0x0;
    *(uint8_t*)0x2b6 = 0x0;
    *(uint8_t*)0x2b5 = 0x0;
    *(uint8_t*)0x2b4 = 0x0;
    *(uint8_t*)0x2b3 = 0x0;
    *(uint8_t*)0x2b2 = 0x0;
    *(uint8_t*)0x2b1 = 0x0;
    *(uint128_t*)0x2b0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x2cf = 0x0;
    *(uint8_t*)0x2ce = 0x0;
    *(uint8_t*)0x2cd = 0x0;
    *(uint8_t*)0x2cc = 0x0;
    *(uint8_t*)0x2cb = 0x0;
    *(uint8_t*)0x2ca = 0x0;
    *(uint8_t*)0x2c9 = 0x0;
    *(uint8_t*)0x2c8 = 0x0;
    *(uint8_t*)0x2c7 = 0x0;
    *(uint8_t*)0x2c6 = 0x0;
    *(uint8_t*)0x2c5 = 0x0;
    *(uint8_t*)0x2c4 = 0x0;
    *(uint8_t*)0x2c3 = 0x0;
    *(uint8_t*)0x2c2 = 0x0;
    *(uint8_t*)0x2c1 = 0x0;
    *(uint128_t*)0x2c0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x2df = 0x0;
    *(uint8_t*)0x2de = 0x0;
    *(uint8_t*)0x2dd = 0x0;
    *(uint8_t*)0x2dc = 0x0;
    *(uint8_t*)0x2db = 0x0;
    *(uint8_t*)0x2da = 0x0;
    *(uint8_t*)0x2d9 = 0x0;
    *(uint8_t*)0x2d8 = 0x0;
    *(uint8_t*)0x2d7 = 0x0;
    *(uint8_t*)0x2d6 = 0x0;
    *(uint8_t*)0x2d5 = 0x0;
    *(uint8_t*)0x2d4 = 0x0;
    *(uint8_t*)0x2d3 = 0x0;
    *(uint8_t*)0x2d2 = 0x0;
    *(uint8_t*)0x2d1 = 0x0;
    *(uint128_t*)0x2d0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x2ef = 0x0;
    *(uint8_t*)0x2ee = 0x0;
    *(uint8_t*)0x2ed = 0x0;
    *(uint8_t*)0x2ec = 0x0;
    *(uint8_t*)0x2eb = 0x0;
    *(uint8_t*)0x2ea = 0x0;
    *(uint8_t*)0x2e9 = 0x0;
    *(uint8_t*)0x2e8 = 0x0;
    *(uint8_t*)0x2e7 = 0x0;
    *(uint8_t*)0x2e6 = 0x0;
    *(uint8_t*)0x2e5 = 0x0;
    *(uint8_t*)0x2e4 = 0x0;
    *(uint8_t*)0x2e3 = 0x0;
    *(uint8_t*)0x2e2 = 0x0;
    *(uint8_t*)0x2e1 = 0x0;
    *(uint128_t*)0x2e0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x2ff = 0x0;
    *(uint8_t*)0x2fe = 0x0;
    *(uint8_t*)0x2fd = 0x0;
    *(uint8_t*)0x2fc = 0x0;
    *(uint8_t*)0x2fb = 0x0;
    *(uint8_t*)0x2fa = 0x0;
    *(uint8_t*)0x2f9 = 0x0;
    *(uint8_t*)0x2f8 = 0x0;
    *(uint8_t*)0x2f7 = 0x0;
    *(uint8_t*)0x2f6 = 0x0;
    *(uint8_t*)0x2f5 = 0x0;
    *(uint8_t*)0x2f4 = 0x0;
    *(uint8_t*)0x2f3 = 0x0;
    *(uint8_t*)0x2f2 = 0x0;
    *(uint8_t*)0x2f1 = 0x0;
    *(uint128_t*)0x2f0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x30f = 0x0;
    *(uint8_t*)0x30e = 0x0;
    *(uint8_t*)0x30d = 0x0;
    *(uint8_t*)0x30c = 0x0;
    *(uint8_t*)0x30b = 0x0;
    *(uint8_t*)0x30a = 0x0;
    *(uint8_t*)0x309 = 0x0;
    *(uint8_t*)0x308 = 0x0;
    *(uint8_t*)0x307 = 0x0;
    *(uint8_t*)0x306 = 0x0;
    *(uint8_t*)0x305 = 0x0;
    *(uint8_t*)0x304 = 0x0;
    *(uint8_t*)0x303 = 0x0;
    *(uint8_t*)0x302 = 0x0;
    *(uint8_t*)0x301 = 0x0;
    *(uint128_t*)0x300 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xc70;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x31f = 0x0;
    *(uint8_t*)0x31e = 0x0;
    *(uint8_t*)0x31d = 0x0;
    *(uint8_t*)0x31c = 0x0;
    *(uint8_t*)0x31b = 0x0;
    *(uint8_t*)0x31a = 0x0;
    *(uint8_t*)0x319 = 0x0;
    *(uint8_t*)0x318 = 0x0;
    *(uint8_t*)0x317 = 0x0;
    *(uint8_t*)0x316 = 0x0;
    *(uint8_t*)0x315 = 0x0;
    *(uint8_t*)0x314 = 0x0;
    *(uint8_t*)0x313 = 0x0;
    *(uint8_t*)0x312 = 0x0;
    *(uint8_t*)0x311 = 0x0;
    *(uint128_t*)0x310 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x32f = 0x0;
    *(uint8_t*)0x32e = 0x0;
    *(uint8_t*)0x32d = 0x0;
    *(uint8_t*)0x32c = 0x0;
    *(uint8_t*)0x32b = 0x0;
    *(uint8_t*)0x32a = 0x0;
    *(uint8_t*)0x329 = 0x0;
    *(uint8_t*)0x328 = 0x0;
    *(uint8_t*)0x327 = 0x0;
    *(uint8_t*)0x326 = 0x0;
    *(uint8_t*)0x325 = 0x0;
    *(uint8_t*)0x324 = 0x0;
    *(uint8_t*)0x323 = 0x0;
    *(uint8_t*)0x322 = 0x0;
    *(uint8_t*)0x321 = 0x0;
    *(uint128_t*)0x320 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x33f = 0x0;
    *(uint8_t*)0x33e = 0x0;
    *(uint8_t*)0x33d = 0x0;
    *(uint8_t*)0x33c = 0x0;
    *(uint8_t*)0x33b = 0x0;
    *(uint8_t*)0x33a = 0x0;
    *(uint8_t*)0x339 = 0x0;
    *(uint8_t*)0x338 = 0x0;
    *(uint8_t*)0x337 = 0x0;
    *(uint8_t*)0x336 = 0x0;
    *(uint8_t*)0x335 = 0x0;
    *(uint8_t*)0x334 = 0x0;
    *(uint8_t*)0x333 = 0x0;
    *(uint8_t*)0x332 = 0x0;
    *(uint8_t*)0x331 = 0x0;
    *(uint128_t*)0x330 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x34f = 0x0;
    *(uint8_t*)0x34e = 0x0;
    *(uint8_t*)0x34d = 0x0;
    *(uint8_t*)0x34c = 0x0;
    *(uint8_t*)0x34b = 0x0;
    *(uint8_t*)0x34a = 0x0;
    *(uint8_t*)0x349 = 0x0;
    *(uint8_t*)0x348 = 0x0;
    *(uint8_t*)0x347 = 0x0;
    *(uint8_t*)0x346 = 0x0;
    *(uint8_t*)0x345 = 0x0;
    *(uint8_t*)0x344 = 0x0;
    *(uint8_t*)0x343 = 0x0;
    *(uint8_t*)0x342 = 0x0;
    *(uint8_t*)0x341 = 0x0;
    *(uint128_t*)0x340 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x35f = 0x0;
    *(uint8_t*)0x35e = 0x0;
    *(uint8_t*)0x35d = 0x0;
    *(uint8_t*)0x35c = 0x0;
    *(uint8_t*)0x35b = 0x0;
    *(uint8_t*)0x35a = 0x0;
    *(uint8_t*)0x359 = 0x0;
    *(uint8_t*)0x358 = 0x0;
    *(uint8_t*)0x357 = 0x0;
    *(uint8_t*)0x356 = 0x0;
    *(uint8_t*)0x355 = 0x0;
    *(uint8_t*)0x354 = 0x0;
    *(uint8_t*)0x353 = 0x0;
    *(uint8_t*)0x352 = 0x0;
    *(uint8_t*)0x351 = 0x0;
    *(uint128_t*)0x350 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x36f = 0x0;
    *(uint8_t*)0x36e = 0x0;
    *(uint8_t*)0x36d = 0x0;
    *(uint8_t*)0x36c = 0x0;
    *(uint8_t*)0x36b = 0x0;
    *(uint8_t*)0x36a = 0x0;
    *(uint8_t*)0x369 = 0x0;
    *(uint8_t*)0x368 = 0x0;
    *(uint8_t*)0x367 = 0x0;
    *(uint8_t*)0x366 = 0x0;
    *(uint8_t*)0x365 = 0x0;
    *(uint8_t*)0x364 = 0x0;
    *(uint8_t*)0x363 = 0x0;
    *(uint8_t*)0x362 = 0x0;
    *(uint8_t*)0x361 = 0x0;
    *(uint128_t*)0x360 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x37f = 0x0;
    *(uint8_t*)0x37e = 0x0;
    *(uint8_t*)0x37d = 0x0;
    *(uint8_t*)0x37c = 0x0;
    *(uint8_t*)0x37b = 0x0;
    *(uint8_t*)0x37a = 0x0;
    *(uint8_t*)0x379 = 0x0;
    *(uint8_t*)0x378 = 0x0;
    *(uint8_t*)0x377 = 0x0;
    *(uint8_t*)0x376 = 0x0;
    *(uint8_t*)0x375 = 0x0;
    *(uint8_t*)0x374 = 0x0;
    *(uint8_t*)0x373 = 0x0;
    *(uint8_t*)0x372 = 0x0;
    *(uint8_t*)0x371 = 0x0;
    *(uint128_t*)0x370 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x38f = 0x0;
    *(uint8_t*)0x38e = 0x0;
    *(uint8_t*)0x38d = 0x0;
    *(uint8_t*)0x38c = 0x0;
    *(uint8_t*)0x38b = 0x0;
    *(uint8_t*)0x38a = 0x0;
    *(uint8_t*)0x389 = 0x0;
    *(uint8_t*)0x388 = 0x0;
    *(uint8_t*)0x387 = 0x0;
    *(uint8_t*)0x386 = 0x0;
    *(uint8_t*)0x385 = 0x0;
    *(uint8_t*)0x384 = 0x0;
    *(uint8_t*)0x383 = 0x0;
    *(uint8_t*)0x382 = 0x0;
    *(uint8_t*)0x381 = 0x0;
    *(uint128_t*)0x380 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xbf0;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x39f = 0x0;
    *(uint8_t*)0x39e = 0x0;
    *(uint8_t*)0x39d = 0x0;
    *(uint8_t*)0x39c = 0x0;
    *(uint8_t*)0x39b = 0x0;
    *(uint8_t*)0x39a = 0x0;
    *(uint8_t*)0x399 = 0x0;
    *(uint8_t*)0x398 = 0x0;
    *(uint8_t*)0x397 = 0x0;
    *(uint8_t*)0x396 = 0x0;
    *(uint8_t*)0x395 = 0x0;
    *(uint8_t*)0x394 = 0x0;
    *(uint8_t*)0x393 = 0x0;
    *(uint8_t*)0x392 = 0x0;
    *(uint8_t*)0x391 = 0x0;
    *(uint128_t*)0x390 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x3af = 0x0;
    *(uint8_t*)0x3ae = 0x0;
    *(uint8_t*)0x3ad = 0x0;
    *(uint8_t*)0x3ac = 0x0;
    *(uint8_t*)0x3ab = 0x0;
    *(uint8_t*)0x3aa = 0x0;
    *(uint8_t*)0x3a9 = 0x0;
    *(uint8_t*)0x3a8 = 0x0;
    *(uint8_t*)0x3a7 = 0x0;
    *(uint8_t*)0x3a6 = 0x0;
    *(uint8_t*)0x3a5 = 0x0;
    *(uint8_t*)0x3a4 = 0x0;
    *(uint8_t*)0x3a3 = 0x0;
    *(uint8_t*)0x3a2 = 0x0;
    *(uint8_t*)0x3a1 = 0x0;
    *(uint128_t*)0x3a0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x3bf = 0x0;
    *(uint8_t*)0x3be = 0x0;
    *(uint8_t*)0x3bd = 0x0;
    *(uint8_t*)0x3bc = 0x0;
    *(uint8_t*)0x3bb = 0x0;
    *(uint8_t*)0x3ba = 0x0;
    *(uint8_t*)0x3b9 = 0x0;
    *(uint8_t*)0x3b8 = 0x0;
    *(uint8_t*)0x3b7 = 0x0;
    *(uint8_t*)0x3b6 = 0x0;
    *(uint8_t*)0x3b5 = 0x0;
    *(uint8_t*)0x3b4 = 0x0;
    *(uint8_t*)0x3b3 = 0x0;
    *(uint8_t*)0x3b2 = 0x0;
    *(uint8_t*)0x3b1 = 0x0;
    *(uint128_t*)0x3b0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x3cf = 0x0;
    *(uint8_t*)0x3ce = 0x0;
    *(uint8_t*)0x3cd = 0x0;
    *(uint8_t*)0x3cc = 0x0;
    *(uint8_t*)0x3cb = 0x0;
    *(uint8_t*)0x3ca = 0x0;
    *(uint8_t*)0x3c9 = 0x0;
    *(uint8_t*)0x3c8 = 0x0;
    *(uint8_t*)0x3c7 = 0x0;
    *(uint8_t*)0x3c6 = 0x0;
    *(uint8_t*)0x3c5 = 0x0;
    *(uint8_t*)0x3c4 = 0x0;
    *(uint8_t*)0x3c3 = 0x0;
    *(uint8_t*)0x3c2 = 0x0;
    *(uint8_t*)0x3c1 = 0x0;
    *(uint128_t*)0x3c0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x3df = 0x0;
    *(uint8_t*)0x3de = 0x0;
    *(uint8_t*)0x3dd = 0x0;
    *(uint8_t*)0x3dc = 0x0;
    *(uint8_t*)0x3db = 0x0;
    *(uint8_t*)0x3da = 0x0;
    *(uint8_t*)0x3d9 = 0x0;
    *(uint8_t*)0x3d8 = 0x0;
    *(uint8_t*)0x3d7 = 0x0;
    *(uint8_t*)0x3d6 = 0x0;
    *(uint8_t*)0x3d5 = 0x0;
    *(uint8_t*)0x3d4 = 0x0;
    *(uint8_t*)0x3d3 = 0x0;
    *(uint8_t*)0x3d2 = 0x0;
    *(uint8_t*)0x3d1 = 0x0;
    *(uint128_t*)0x3d0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x3ef = 0x0;
    *(uint8_t*)0x3ee = 0x0;
    *(uint8_t*)0x3ed = 0x0;
    *(uint8_t*)0x3ec = 0x0;
    *(uint8_t*)0x3eb = 0x0;
    *(uint8_t*)0x3ea = 0x0;
    *(uint8_t*)0x3e9 = 0x0;
    *(uint8_t*)0x3e8 = 0x0;
    *(uint8_t*)0x3e7 = 0x0;
    *(uint8_t*)0x3e6 = 0x0;
    *(uint8_t*)0x3e5 = 0x0;
    *(uint8_t*)0x3e4 = 0x0;
    *(uint8_t*)0x3e3 = 0x0;
    *(uint8_t*)0x3e2 = 0x0;
    *(uint8_t*)0x3e1 = 0x0;
    *(uint128_t*)0x3e0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x3ff = 0x0;
    *(uint8_t*)0x3fe = 0x0;
    *(uint8_t*)0x3fd = 0x0;
    *(uint8_t*)0x3fc = 0x0;
    *(uint8_t*)0x3fb = 0x0;
    *(uint8_t*)0x3fa = 0x0;
    *(uint8_t*)0x3f9 = 0x0;
    *(uint8_t*)0x3f8 = 0x0;
    *(uint8_t*)0x3f7 = 0x0;
    *(uint8_t*)0x3f6 = 0x0;
    *(uint8_t*)0x3f5 = 0x0;
    *(uint8_t*)0x3f4 = 0x0;
    *(uint8_t*)0x3f3 = 0x0;
    *(uint8_t*)0x3f2 = 0x0;
    *(uint8_t*)0x3f1 = 0x0;
    *(uint128_t*)0x3f0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x40f = 0x0;
    *(uint8_t*)0x40e = 0x0;
    *(uint8_t*)0x40d = 0x0;
    *(uint8_t*)0x40c = 0x0;
    *(uint8_t*)0x40b = 0x0;
    *(uint8_t*)0x40a = 0x0;
    *(uint8_t*)0x409 = 0x0;
    *(uint8_t*)0x408 = 0x0;
    *(uint8_t*)0x407 = 0x0;
    *(uint8_t*)0x406 = 0x0;
    *(uint8_t*)0x405 = 0x0;
    *(uint8_t*)0x404 = 0x0;
    *(uint8_t*)0x403 = 0x0;
    *(uint8_t*)0x402 = 0x0;
    *(uint8_t*)0x401 = 0x0;
    *(uint128_t*)0x400 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xb70;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x41f = 0x0;
    *(uint8_t*)0x41e = 0x0;
    *(uint8_t*)0x41d = 0x0;
    *(uint8_t*)0x41c = 0x0;
    *(uint8_t*)0x41b = 0x0;
    *(uint8_t*)0x41a = 0x0;
    *(uint8_t*)0x419 = 0x0;
    *(uint8_t*)0x418 = 0x0;
    *(uint8_t*)0x417 = 0x0;
    *(uint8_t*)0x416 = 0x0;
    *(uint8_t*)0x415 = 0x0;
    *(uint8_t*)0x414 = 0x0;
    *(uint8_t*)0x413 = 0x0;
    *(uint8_t*)0x412 = 0x0;
    *(uint8_t*)0x411 = 0x0;
    *(uint128_t*)0x410 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x42f = 0x0;
    *(uint8_t*)0x42e = 0x0;
    *(uint8_t*)0x42d = 0x0;
    *(uint8_t*)0x42c = 0x0;
    *(uint8_t*)0x42b = 0x0;
    *(uint8_t*)0x42a = 0x0;
    *(uint8_t*)0x429 = 0x0;
    *(uint8_t*)0x428 = 0x0;
    *(uint8_t*)0x427 = 0x0;
    *(uint8_t*)0x426 = 0x0;
    *(uint8_t*)0x425 = 0x0;
    *(uint8_t*)0x424 = 0x0;
    *(uint8_t*)0x423 = 0x0;
    *(uint8_t*)0x422 = 0x0;
    *(uint8_t*)0x421 = 0x0;
    *(uint128_t*)0x420 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x43f = 0x0;
    *(uint8_t*)0x43e = 0x0;
    *(uint8_t*)0x43d = 0x0;
    *(uint8_t*)0x43c = 0x0;
    *(uint8_t*)0x43b = 0x0;
    *(uint8_t*)0x43a = 0x0;
    *(uint8_t*)0x439 = 0x0;
    *(uint8_t*)0x438 = 0x0;
    *(uint8_t*)0x437 = 0x0;
    *(uint8_t*)0x436 = 0x0;
    *(uint8_t*)0x435 = 0x0;
    *(uint8_t*)0x434 = 0x0;
    *(uint8_t*)0x433 = 0x0;
    *(uint8_t*)0x432 = 0x0;
    *(uint8_t*)0x431 = 0x0;
    *(uint128_t*)0x430 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x44f = 0x0;
    *(uint8_t*)0x44e = 0x0;
    *(uint8_t*)0x44d = 0x0;
    *(uint8_t*)0x44c = 0x0;
    *(uint8_t*)0x44b = 0x0;
    *(uint8_t*)0x44a = 0x0;
    *(uint8_t*)0x449 = 0x0;
    *(uint8_t*)0x448 = 0x0;
    *(uint8_t*)0x447 = 0x0;
    *(uint8_t*)0x446 = 0x0;
    *(uint8_t*)0x445 = 0x0;
    *(uint8_t*)0x444 = 0x0;
    *(uint8_t*)0x443 = 0x0;
    *(uint8_t*)0x442 = 0x0;
    *(uint8_t*)0x441 = 0x0;
    *(uint128_t*)0x440 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x45f = 0x0;
    *(uint8_t*)0x45e = 0x0;
    *(uint8_t*)0x45d = 0x0;
    *(uint8_t*)0x45c = 0x0;
    *(uint8_t*)0x45b = 0x0;
    *(uint8_t*)0x45a = 0x0;
    *(uint8_t*)0x459 = 0x0;
    *(uint8_t*)0x458 = 0x0;
    *(uint8_t*)0x457 = 0x0;
    *(uint8_t*)0x456 = 0x0;
    *(uint8_t*)0x455 = 0x0;
    *(uint8_t*)0x454 = 0x0;
    *(uint8_t*)0x453 = 0x0;
    *(uint8_t*)0x452 = 0x0;
    *(uint8_t*)0x451 = 0x0;
    *(uint128_t*)0x450 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x46f = 0x0;
    *(uint8_t*)0x46e = 0x0;
    *(uint8_t*)0x46d = 0x0;
    *(uint8_t*)0x46c = 0x0;
    *(uint8_t*)0x46b = 0x0;
    *(uint8_t*)0x46a = 0x0;
    *(uint8_t*)0x469 = 0x0;
    *(uint8_t*)0x468 = 0x0;
    *(uint8_t*)0x467 = 0x0;
    *(uint8_t*)0x466 = 0x0;
    *(uint8_t*)0x465 = 0x0;
    *(uint8_t*)0x464 = 0x0;
    *(uint8_t*)0x463 = 0x0;
    *(uint8_t*)0x462 = 0x0;
    *(uint8_t*)0x461 = 0x0;
    *(uint128_t*)0x460 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x47f = 0x0;
    *(uint8_t*)0x47e = 0x0;
    *(uint8_t*)0x47d = 0x0;
    *(uint8_t*)0x47c = 0x0;
    *(uint8_t*)0x47b = 0x0;
    *(uint8_t*)0x47a = 0x0;
    *(uint8_t*)0x479 = 0x0;
    *(uint8_t*)0x478 = 0x0;
    *(uint8_t*)0x477 = 0x0;
    *(uint8_t*)0x476 = 0x0;
    *(uint8_t*)0x475 = 0x0;
    *(uint8_t*)0x474 = 0x0;
    *(uint8_t*)0x473 = 0x0;
    *(uint8_t*)0x472 = 0x0;
    *(uint8_t*)0x471 = 0x0;
    *(uint128_t*)0x470 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x48f = 0x0;
    *(uint8_t*)0x48e = 0x0;
    *(uint8_t*)0x48d = 0x0;
    *(uint8_t*)0x48c = 0x0;
    *(uint8_t*)0x48b = 0x0;
    *(uint8_t*)0x48a = 0x0;
    *(uint8_t*)0x489 = 0x0;
    *(uint8_t*)0x488 = 0x0;
    *(uint8_t*)0x487 = 0x0;
    *(uint8_t*)0x486 = 0x0;
    *(uint8_t*)0x485 = 0x0;
    *(uint8_t*)0x484 = 0x0;
    *(uint8_t*)0x483 = 0x0;
    *(uint8_t*)0x482 = 0x0;
    *(uint8_t*)0x481 = 0x0;
    *(uint128_t*)0x480 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xaf0;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x49f = 0x0;
    *(uint8_t*)0x49e = 0x0;
    *(uint8_t*)0x49d = 0x0;
    *(uint8_t*)0x49c = 0x0;
    *(uint8_t*)0x49b = 0x0;
    *(uint8_t*)0x49a = 0x0;
    *(uint8_t*)0x499 = 0x0;
    *(uint8_t*)0x498 = 0x0;
    *(uint8_t*)0x497 = 0x0;
    *(uint8_t*)0x496 = 0x0;
    *(uint8_t*)0x495 = 0x0;
    *(uint8_t*)0x494 = 0x0;
    *(uint8_t*)0x493 = 0x0;
    *(uint8_t*)0x492 = 0x0;
    *(uint8_t*)0x491 = 0x0;
    *(uint128_t*)0x490 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x4af = 0x0;
    *(uint8_t*)0x4ae = 0x0;
    *(uint8_t*)0x4ad = 0x0;
    *(uint8_t*)0x4ac = 0x0;
    *(uint8_t*)0x4ab = 0x0;
    *(uint8_t*)0x4aa = 0x0;
    *(uint8_t*)0x4a9 = 0x0;
    *(uint8_t*)0x4a8 = 0x0;
    *(uint8_t*)0x4a7 = 0x0;
    *(uint8_t*)0x4a6 = 0x0;
    *(uint8_t*)0x4a5 = 0x0;
    *(uint8_t*)0x4a4 = 0x0;
    *(uint8_t*)0x4a3 = 0x0;
    *(uint8_t*)0x4a2 = 0x0;
    *(uint8_t*)0x4a1 = 0x0;
    *(uint128_t*)0x4a0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x4bf = 0x0;
    *(uint8_t*)0x4be = 0x0;
    *(uint8_t*)0x4bd = 0x0;
    *(uint8_t*)0x4bc = 0x0;
    *(uint8_t*)0x4bb = 0x0;
    *(uint8_t*)0x4ba = 0x0;
    *(uint8_t*)0x4b9 = 0x0;
    *(uint8_t*)0x4b8 = 0x0;
    *(uint8_t*)0x4b7 = 0x0;
    *(uint8_t*)0x4b6 = 0x0;
    *(uint8_t*)0x4b5 = 0x0;
    *(uint8_t*)0x4b4 = 0x0;
    *(uint8_t*)0x4b3 = 0x0;
    *(uint8_t*)0x4b2 = 0x0;
    *(uint8_t*)0x4b1 = 0x0;
    *(uint128_t*)0x4b0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x4cf = 0x0;
    *(uint8_t*)0x4ce = 0x0;
    *(uint8_t*)0x4cd = 0x0;
    *(uint8_t*)0x4cc = 0x0;
    *(uint8_t*)0x4cb = 0x0;
    *(uint8_t*)0x4ca = 0x0;
    *(uint8_t*)0x4c9 = 0x0;
    *(uint8_t*)0x4c8 = 0x0;
    *(uint8_t*)0x4c7 = 0x0;
    *(uint8_t*)0x4c6 = 0x0;
    *(uint8_t*)0x4c5 = 0x0;
    *(uint8_t*)0x4c4 = 0x0;
    *(uint8_t*)0x4c3 = 0x0;
    *(uint8_t*)0x4c2 = 0x0;
    *(uint8_t*)0x4c1 = 0x0;
    *(uint128_t*)0x4c0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x4df = 0x0;
    *(uint8_t*)0x4de = 0x0;
    *(uint8_t*)0x4dd = 0x0;
    *(uint8_t*)0x4dc = 0x0;
    *(uint8_t*)0x4db = 0x0;
    *(uint8_t*)0x4da = 0x0;
    *(uint8_t*)0x4d9 = 0x0;
    *(uint8_t*)0x4d8 = 0x0;
    *(uint8_t*)0x4d7 = 0x0;
    *(uint8_t*)0x4d6 = 0x0;
    *(uint8_t*)0x4d5 = 0x0;
    *(uint8_t*)0x4d4 = 0x0;
    *(uint8_t*)0x4d3 = 0x0;
    *(uint8_t*)0x4d2 = 0x0;
    *(uint8_t*)0x4d1 = 0x0;
    *(uint128_t*)0x4d0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x4ef = 0x0;
    *(uint8_t*)0x4ee = 0x0;
    *(uint8_t*)0x4ed = 0x0;
    *(uint8_t*)0x4ec = 0x0;
    *(uint8_t*)0x4eb = 0x0;
    *(uint8_t*)0x4ea = 0x0;
    *(uint8_t*)0x4e9 = 0x0;
    *(uint8_t*)0x4e8 = 0x0;
    *(uint8_t*)0x4e7 = 0x0;
    *(uint8_t*)0x4e6 = 0x0;
    *(uint8_t*)0x4e5 = 0x0;
    *(uint8_t*)0x4e4 = 0x0;
    *(uint8_t*)0x4e3 = 0x0;
    *(uint8_t*)0x4e2 = 0x0;
    *(uint8_t*)0x4e1 = 0x0;
    *(uint128_t*)0x4e0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x4ff = 0x0;
    *(uint8_t*)0x4fe = 0x0;
    *(uint8_t*)0x4fd = 0x0;
    *(uint8_t*)0x4fc = 0x0;
    *(uint8_t*)0x4fb = 0x0;
    *(uint8_t*)0x4fa = 0x0;
    *(uint8_t*)0x4f9 = 0x0;
    *(uint8_t*)0x4f8 = 0x0;
    *(uint8_t*)0x4f7 = 0x0;
    *(uint8_t*)0x4f6 = 0x0;
    *(uint8_t*)0x4f5 = 0x0;
    *(uint8_t*)0x4f4 = 0x0;
    *(uint8_t*)0x4f3 = 0x0;
    *(uint8_t*)0x4f2 = 0x0;
    *(uint8_t*)0x4f1 = 0x0;
    *(uint128_t*)0x4f0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x50f = 0x0;
    *(uint8_t*)0x50e = 0x0;
    *(uint8_t*)0x50d = 0x0;
    *(uint8_t*)0x50c = 0x0;
    *(uint8_t*)0x50b = 0x0;
    *(uint8_t*)0x50a = 0x0;
    *(uint8_t*)0x509 = 0x0;
    *(uint8_t*)0x508 = 0x0;
    *(uint8_t*)0x507 = 0x0;
    *(uint8_t*)0x506 = 0x0;
    *(uint8_t*)0x505 = 0x0;
    *(uint8_t*)0x504 = 0x0;
    *(uint8_t*)0x503 = 0x0;
    *(uint8_t*)0x502 = 0x0;
    *(uint8_t*)0x501 = 0x0;
    *(uint128_t*)0x500 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xa70;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x51f = 0x0;
    *(uint8_t*)0x51e = 0x0;
    *(uint8_t*)0x51d = 0x0;
    *(uint8_t*)0x51c = 0x0;
    *(uint8_t*)0x51b = 0x0;
    *(uint8_t*)0x51a = 0x0;
    *(uint8_t*)0x519 = 0x0;
    *(uint8_t*)0x518 = 0x0;
    *(uint8_t*)0x517 = 0x0;
    *(uint8_t*)0x516 = 0x0;
    *(uint8_t*)0x515 = 0x0;
    *(uint8_t*)0x514 = 0x0;
    *(uint8_t*)0x513 = 0x0;
    *(uint8_t*)0x512 = 0x0;
    *(uint8_t*)0x511 = 0x0;
    *(uint128_t*)0x510 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x52f = 0x0;
    *(uint8_t*)0x52e = 0x0;
    *(uint8_t*)0x52d = 0x0;
    *(uint8_t*)0x52c = 0x0;
    *(uint8_t*)0x52b = 0x0;
    *(uint8_t*)0x52a = 0x0;
    *(uint8_t*)0x529 = 0x0;
    *(uint8_t*)0x528 = 0x0;
    *(uint8_t*)0x527 = 0x0;
    *(uint8_t*)0x526 = 0x0;
    *(uint8_t*)0x525 = 0x0;
    *(uint8_t*)0x524 = 0x0;
    *(uint8_t*)0x523 = 0x0;
    *(uint8_t*)0x522 = 0x0;
    *(uint8_t*)0x521 = 0x0;
    *(uint128_t*)0x520 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x53f = 0x0;
    *(uint8_t*)0x53e = 0x0;
    *(uint8_t*)0x53d = 0x0;
    *(uint8_t*)0x53c = 0x0;
    *(uint8_t*)0x53b = 0x0;
    *(uint8_t*)0x53a = 0x0;
    *(uint8_t*)0x539 = 0x0;
    *(uint8_t*)0x538 = 0x0;
    *(uint8_t*)0x537 = 0x0;
    *(uint8_t*)0x536 = 0x0;
    *(uint8_t*)0x535 = 0x0;
    *(uint8_t*)0x534 = 0x0;
    *(uint8_t*)0x533 = 0x0;
    *(uint8_t*)0x532 = 0x0;
    *(uint8_t*)0x531 = 0x0;
    *(uint128_t*)0x530 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x54f = 0x0;
    *(uint8_t*)0x54e = 0x0;
    *(uint8_t*)0x54d = 0x0;
    *(uint8_t*)0x54c = 0x0;
    *(uint8_t*)0x54b = 0x0;
    *(uint8_t*)0x54a = 0x0;
    *(uint8_t*)0x549 = 0x0;
    *(uint8_t*)0x548 = 0x0;
    *(uint8_t*)0x547 = 0x0;
    *(uint8_t*)0x546 = 0x0;
    *(uint8_t*)0x545 = 0x0;
    *(uint8_t*)0x544 = 0x0;
    *(uint8_t*)0x543 = 0x0;
    *(uint8_t*)0x542 = 0x0;
    *(uint8_t*)0x541 = 0x0;
    *(uint128_t*)0x540 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x55f = 0x0;
    *(uint8_t*)0x55e = 0x0;
    *(uint8_t*)0x55d = 0x0;
    *(uint8_t*)0x55c = 0x0;
    *(uint8_t*)0x55b = 0x0;
    *(uint8_t*)0x55a = 0x0;
    *(uint8_t*)0x559 = 0x0;
    *(uint8_t*)0x558 = 0x0;
    *(uint8_t*)0x557 = 0x0;
    *(uint8_t*)0x556 = 0x0;
    *(uint8_t*)0x555 = 0x0;
    *(uint8_t*)0x554 = 0x0;
    *(uint8_t*)0x553 = 0x0;
    *(uint8_t*)0x552 = 0x0;
    *(uint8_t*)0x551 = 0x0;
    *(uint128_t*)0x550 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x56f = 0x0;
    *(uint8_t*)0x56e = 0x0;
    *(uint8_t*)0x56d = 0x0;
    *(uint8_t*)0x56c = 0x0;
    *(uint8_t*)0x56b = 0x0;
    *(uint8_t*)0x56a = 0x0;
    *(uint8_t*)0x569 = 0x0;
    *(uint8_t*)0x568 = 0x0;
    *(uint8_t*)0x567 = 0x0;
    *(uint8_t*)0x566 = 0x0;
    *(uint8_t*)0x565 = 0x0;
    *(uint8_t*)0x564 = 0x0;
    *(uint8_t*)0x563 = 0x0;
    *(uint8_t*)0x562 = 0x0;
    *(uint8_t*)0x561 = 0x0;
    *(uint128_t*)0x560 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x57f = 0x0;
    *(uint8_t*)0x57e = 0x0;
    *(uint8_t*)0x57d = 0x0;
    *(uint8_t*)0x57c = 0x0;
    *(uint8_t*)0x57b = 0x0;
    *(uint8_t*)0x57a = 0x0;
    *(uint8_t*)0x579 = 0x0;
    *(uint8_t*)0x578 = 0x0;
    *(uint8_t*)0x577 = 0x0;
    *(uint8_t*)0x576 = 0x0;
    *(uint8_t*)0x575 = 0x0;
    *(uint8_t*)0x574 = 0x0;
    *(uint8_t*)0x573 = 0x0;
    *(uint8_t*)0x572 = 0x0;
    *(uint8_t*)0x571 = 0x0;
    *(uint128_t*)0x570 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x58f = 0x0;
    *(uint8_t*)0x58e = 0x0;
    *(uint8_t*)0x58d = 0x0;
    *(uint8_t*)0x58c = 0x0;
    *(uint8_t*)0x58b = 0x0;
    *(uint8_t*)0x58a = 0x0;
    *(uint8_t*)0x589 = 0x0;
    *(uint8_t*)0x588 = 0x0;
    *(uint8_t*)0x587 = 0x0;
    *(uint8_t*)0x586 = 0x0;
    *(uint8_t*)0x585 = 0x0;
    *(uint8_t*)0x584 = 0x0;
    *(uint8_t*)0x583 = 0x0;
    *(uint8_t*)0x582 = 0x0;
    *(uint8_t*)0x581 = 0x0;
    *(uint128_t*)0x580 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x9f0;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x59f = 0x0;
    *(uint8_t*)0x59e = 0x0;
    *(uint8_t*)0x59d = 0x0;
    *(uint8_t*)0x59c = 0x0;
    *(uint8_t*)0x59b = 0x0;
    *(uint8_t*)0x59a = 0x0;
    *(uint8_t*)0x599 = 0x0;
    *(uint8_t*)0x598 = 0x0;
    *(uint8_t*)0x597 = 0x0;
    *(uint8_t*)0x596 = 0x0;
    *(uint8_t*)0x595 = 0x0;
    *(uint8_t*)0x594 = 0x0;
    *(uint8_t*)0x593 = 0x0;
    *(uint8_t*)0x592 = 0x0;
    *(uint8_t*)0x591 = 0x0;
    *(uint128_t*)0x590 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x5af = 0x0;
    *(uint8_t*)0x5ae = 0x0;
    *(uint8_t*)0x5ad = 0x0;
    *(uint8_t*)0x5ac = 0x0;
    *(uint8_t*)0x5ab = 0x0;
    *(uint8_t*)0x5aa = 0x0;
    *(uint8_t*)0x5a9 = 0x0;
    *(uint8_t*)0x5a8 = 0x0;
    *(uint8_t*)0x5a7 = 0x0;
    *(uint8_t*)0x5a6 = 0x0;
    *(uint8_t*)0x5a5 = 0x0;
    *(uint8_t*)0x5a4 = 0x0;
    *(uint8_t*)0x5a3 = 0x0;
    *(uint8_t*)0x5a2 = 0x0;
    *(uint8_t*)0x5a1 = 0x0;
    *(uint128_t*)0x5a0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x5bf = 0x0;
    *(uint8_t*)0x5be = 0x0;
    *(uint8_t*)0x5bd = 0x0;
    *(uint8_t*)0x5bc = 0x0;
    *(uint8_t*)0x5bb = 0x0;
    *(uint8_t*)0x5ba = 0x0;
    *(uint8_t*)0x5b9 = 0x0;
    *(uint8_t*)0x5b8 = 0x0;
    *(uint8_t*)0x5b7 = 0x0;
    *(uint8_t*)0x5b6 = 0x0;
    *(uint8_t*)0x5b5 = 0x0;
    *(uint8_t*)0x5b4 = 0x0;
    *(uint8_t*)0x5b3 = 0x0;
    *(uint8_t*)0x5b2 = 0x0;
    *(uint8_t*)0x5b1 = 0x0;
    *(uint128_t*)0x5b0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x5cf = 0x0;
    *(uint8_t*)0x5ce = 0x0;
    *(uint8_t*)0x5cd = 0x0;
    *(uint8_t*)0x5cc = 0x0;
    *(uint8_t*)0x5cb = 0x0;
    *(uint8_t*)0x5ca = 0x0;
    *(uint8_t*)0x5c9 = 0x0;
    *(uint8_t*)0x5c8 = 0x0;
    *(uint8_t*)0x5c7 = 0x0;
    *(uint8_t*)0x5c6 = 0x0;
    *(uint8_t*)0x5c5 = 0x0;
    *(uint8_t*)0x5c4 = 0x0;
    *(uint8_t*)0x5c3 = 0x0;
    *(uint8_t*)0x5c2 = 0x0;
    *(uint8_t*)0x5c1 = 0x0;
    *(uint128_t*)0x5c0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x5df = 0x0;
    *(uint8_t*)0x5de = 0x0;
    *(uint8_t*)0x5dd = 0x0;
    *(uint8_t*)0x5dc = 0x0;
    *(uint8_t*)0x5db = 0x0;
    *(uint8_t*)0x5da = 0x0;
    *(uint8_t*)0x5d9 = 0x0;
    *(uint8_t*)0x5d8 = 0x0;
    *(uint8_t*)0x5d7 = 0x0;
    *(uint8_t*)0x5d6 = 0x0;
    *(uint8_t*)0x5d5 = 0x0;
    *(uint8_t*)0x5d4 = 0x0;
    *(uint8_t*)0x5d3 = 0x0;
    *(uint8_t*)0x5d2 = 0x0;
    *(uint8_t*)0x5d1 = 0x0;
    *(uint128_t*)0x5d0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x5ef = 0x0;
    *(uint8_t*)0x5ee = 0x0;
    *(uint8_t*)0x5ed = 0x0;
    *(uint8_t*)0x5ec = 0x0;
    *(uint8_t*)0x5eb = 0x0;
    *(uint8_t*)0x5ea = 0x0;
    *(uint8_t*)0x5e9 = 0x0;
    *(uint8_t*)0x5e8 = 0x0;
    *(uint8_t*)0x5e7 = 0x0;
    *(uint8_t*)0x5e6 = 0x0;
    *(uint8_t*)0x5e5 = 0x0;
    *(uint8_t*)0x5e4 = 0x0;
    *(uint8_t*)0x5e3 = 0x0;
    *(uint8_t*)0x5e2 = 0x0;
    *(uint8_t*)0x5e1 = 0x0;
    *(uint128_t*)0x5e0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x5ff = 0x0;
    *(uint8_t*)0x5fe = 0x0;
    *(uint8_t*)0x5fd = 0x0;
    *(uint8_t*)0x5fc = 0x0;
    *(uint8_t*)0x5fb = 0x0;
    *(uint8_t*)0x5fa = 0x0;
    *(uint8_t*)0x5f9 = 0x0;
    *(uint8_t*)0x5f8 = 0x0;
    *(uint8_t*)0x5f7 = 0x0;
    *(uint8_t*)0x5f6 = 0x0;
    *(uint8_t*)0x5f5 = 0x0;
    *(uint8_t*)0x5f4 = 0x0;
    *(uint8_t*)0x5f3 = 0x0;
    *(uint8_t*)0x5f2 = 0x0;
    *(uint8_t*)0x5f1 = 0x0;
    *(uint128_t*)0x5f0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x60f = 0x0;
    *(uint8_t*)0x60e = 0x0;
    *(uint8_t*)0x60d = 0x0;
    *(uint8_t*)0x60c = 0x0;
    *(uint8_t*)0x60b = 0x0;
    *(uint8_t*)0x60a = 0x0;
    *(uint8_t*)0x609 = 0x0;
    *(uint8_t*)0x608 = 0x0;
    *(uint8_t*)0x607 = 0x0;
    *(uint8_t*)0x606 = 0x0;
    *(uint8_t*)0x605 = 0x0;
    *(uint8_t*)0x604 = 0x0;
    *(uint8_t*)0x603 = 0x0;
    *(uint8_t*)0x602 = 0x0;
    *(uint8_t*)0x601 = 0x0;
    *(uint128_t*)0x600 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x970;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x61f = 0x0;
    *(uint8_t*)0x61e = 0x0;
    *(uint8_t*)0x61d = 0x0;
    *(uint8_t*)0x61c = 0x0;
    *(uint8_t*)0x61b = 0x0;
    *(uint8_t*)0x61a = 0x0;
    *(uint8_t*)0x619 = 0x0;
    *(uint8_t*)0x618 = 0x0;
    *(uint8_t*)0x617 = 0x0;
    *(uint8_t*)0x616 = 0x0;
    *(uint8_t*)0x615 = 0x0;
    *(uint8_t*)0x614 = 0x0;
    *(uint8_t*)0x613 = 0x0;
    *(uint8_t*)0x612 = 0x0;
    *(uint8_t*)0x611 = 0x0;
    *(uint128_t*)0x610 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x62f = 0x0;
    *(uint8_t*)0x62e = 0x0;
    *(uint8_t*)0x62d = 0x0;
    *(uint8_t*)0x62c = 0x0;
    *(uint8_t*)0x62b = 0x0;
    *(uint8_t*)0x62a = 0x0;
    *(uint8_t*)0x629 = 0x0;
    *(uint8_t*)0x628 = 0x0;
    *(uint8_t*)0x627 = 0x0;
    *(uint8_t*)0x626 = 0x0;
    *(uint8_t*)0x625 = 0x0;
    *(uint8_t*)0x624 = 0x0;
    *(uint8_t*)0x623 = 0x0;
    *(uint8_t*)0x622 = 0x0;
    *(uint8_t*)0x621 = 0x0;
    *(uint128_t*)0x620 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x63f = 0x0;
    *(uint8_t*)0x63e = 0x0;
    *(uint8_t*)0x63d = 0x0;
    *(uint8_t*)0x63c = 0x0;
    *(uint8_t*)0x63b = 0x0;
    *(uint8_t*)0x63a = 0x0;
    *(uint8_t*)0x639 = 0x0;
    *(uint8_t*)0x638 = 0x0;
    *(uint8_t*)0x637 = 0x0;
    *(uint8_t*)0x636 = 0x0;
    *(uint8_t*)0x635 = 0x0;
    *(uint8_t*)0x634 = 0x0;
    *(uint8_t*)0x633 = 0x0;
    *(uint8_t*)0x632 = 0x0;
    *(uint8_t*)0x631 = 0x0;
    *(uint128_t*)0x630 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x64f = 0x0;
    *(uint8_t*)0x64e = 0x0;
    *(uint8_t*)0x64d = 0x0;
    *(uint8_t*)0x64c = 0x0;
    *(uint8_t*)0x64b = 0x0;
    *(uint8_t*)0x64a = 0x0;
    *(uint8_t*)0x649 = 0x0;
    *(uint8_t*)0x648 = 0x0;
    *(uint8_t*)0x647 = 0x0;
    *(uint8_t*)0x646 = 0x0;
    *(uint8_t*)0x645 = 0x0;
    *(uint8_t*)0x644 = 0x0;
    *(uint8_t*)0x643 = 0x0;
    *(uint8_t*)0x642 = 0x0;
    *(uint8_t*)0x641 = 0x0;
    *(uint128_t*)0x640 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x65f = 0x0;
    *(uint8_t*)0x65e = 0x0;
    *(uint8_t*)0x65d = 0x0;
    *(uint8_t*)0x65c = 0x0;
    *(uint8_t*)0x65b = 0x0;
    *(uint8_t*)0x65a = 0x0;
    *(uint8_t*)0x659 = 0x0;
    *(uint8_t*)0x658 = 0x0;
    *(uint8_t*)0x657 = 0x0;
    *(uint8_t*)0x656 = 0x0;
    *(uint8_t*)0x655 = 0x0;
    *(uint8_t*)0x654 = 0x0;
    *(uint8_t*)0x653 = 0x0;
    *(uint8_t*)0x652 = 0x0;
    *(uint8_t*)0x651 = 0x0;
    *(uint128_t*)0x650 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x66f = 0x0;
    *(uint8_t*)0x66e = 0x0;
    *(uint8_t*)0x66d = 0x0;
    *(uint8_t*)0x66c = 0x0;
    *(uint8_t*)0x66b = 0x0;
    *(uint8_t*)0x66a = 0x0;
    *(uint8_t*)0x669 = 0x0;
    *(uint8_t*)0x668 = 0x0;
    *(uint8_t*)0x667 = 0x0;
    *(uint8_t*)0x666 = 0x0;
    *(uint8_t*)0x665 = 0x0;
    *(uint8_t*)0x664 = 0x0;
    *(uint8_t*)0x663 = 0x0;
    *(uint8_t*)0x662 = 0x0;
    *(uint8_t*)0x661 = 0x0;
    *(uint128_t*)0x660 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x67f = 0x0;
    *(uint8_t*)0x67e = 0x0;
    *(uint8_t*)0x67d = 0x0;
    *(uint8_t*)0x67c = 0x0;
    *(uint8_t*)0x67b = 0x0;
    *(uint8_t*)0x67a = 0x0;
    *(uint8_t*)0x679 = 0x0;
    *(uint8_t*)0x678 = 0x0;
    *(uint8_t*)0x677 = 0x0;
    *(uint8_t*)0x676 = 0x0;
    *(uint8_t*)0x675 = 0x0;
    *(uint8_t*)0x674 = 0x0;
    *(uint8_t*)0x673 = 0x0;
    *(uint8_t*)0x672 = 0x0;
    *(uint8_t*)0x671 = 0x0;
    *(uint128_t*)0x670 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x68f = 0x0;
    *(uint8_t*)0x68e = 0x0;
    *(uint8_t*)0x68d = 0x0;
    *(uint8_t*)0x68c = 0x0;
    *(uint8_t*)0x68b = 0x0;
    *(uint8_t*)0x68a = 0x0;
    *(uint8_t*)0x689 = 0x0;
    *(uint8_t*)0x688 = 0x0;
    *(uint8_t*)0x687 = 0x0;
    *(uint8_t*)0x686 = 0x0;
    *(uint8_t*)0x685 = 0x0;
    *(uint8_t*)0x684 = 0x0;
    *(uint8_t*)0x683 = 0x0;
    *(uint8_t*)0x682 = 0x0;
    *(uint8_t*)0x681 = 0x0;
    *(uint128_t*)0x680 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x8f0;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x69f = 0x0;
    *(uint8_t*)0x69e = 0x0;
    *(uint8_t*)0x69d = 0x0;
    *(uint8_t*)0x69c = 0x0;
    *(uint8_t*)0x69b = 0x0;
    *(uint8_t*)0x69a = 0x0;
    *(uint8_t*)0x699 = 0x0;
    *(uint8_t*)0x698 = 0x0;
    *(uint8_t*)0x697 = 0x0;
    *(uint8_t*)0x696 = 0x0;
    *(uint8_t*)0x695 = 0x0;
    *(uint8_t*)0x694 = 0x0;
    *(uint8_t*)0x693 = 0x0;
    *(uint8_t*)0x692 = 0x0;
    *(uint8_t*)0x691 = 0x0;
    *(uint128_t*)0x690 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x6af = 0x0;
    *(uint8_t*)0x6ae = 0x0;
    *(uint8_t*)0x6ad = 0x0;
    *(uint8_t*)0x6ac = 0x0;
    *(uint8_t*)0x6ab = 0x0;
    *(uint8_t*)0x6aa = 0x0;
    *(uint8_t*)0x6a9 = 0x0;
    *(uint8_t*)0x6a8 = 0x0;
    *(uint8_t*)0x6a7 = 0x0;
    *(uint8_t*)0x6a6 = 0x0;
    *(uint8_t*)0x6a5 = 0x0;
    *(uint8_t*)0x6a4 = 0x0;
    *(uint8_t*)0x6a3 = 0x0;
    *(uint8_t*)0x6a2 = 0x0;
    *(uint8_t*)0x6a1 = 0x0;
    *(uint128_t*)0x6a0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x6bf = 0x0;
    *(uint8_t*)0x6be = 0x0;
    *(uint8_t*)0x6bd = 0x0;
    *(uint8_t*)0x6bc = 0x0;
    *(uint8_t*)0x6bb = 0x0;
    *(uint8_t*)0x6ba = 0x0;
    *(uint8_t*)0x6b9 = 0x0;
    *(uint8_t*)0x6b8 = 0x0;
    *(uint8_t*)0x6b7 = 0x0;
    *(uint8_t*)0x6b6 = 0x0;
    *(uint8_t*)0x6b5 = 0x0;
    *(uint8_t*)0x6b4 = 0x0;
    *(uint8_t*)0x6b3 = 0x0;
    *(uint8_t*)0x6b2 = 0x0;
    *(uint8_t*)0x6b1 = 0x0;
    *(uint128_t*)0x6b0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x6cf = 0x0;
    *(uint8_t*)0x6ce = 0x0;
    *(uint8_t*)0x6cd = 0x0;
    *(uint8_t*)0x6cc = 0x0;
    *(uint8_t*)0x6cb = 0x0;
    *(uint8_t*)0x6ca = 0x0;
    *(uint8_t*)0x6c9 = 0x0;
    *(uint8_t*)0x6c8 = 0x0;
    *(uint8_t*)0x6c7 = 0x0;
    *(uint8_t*)0x6c6 = 0x0;
    *(uint8_t*)0x6c5 = 0x0;
    *(uint8_t*)0x6c4 = 0x0;
    *(uint8_t*)0x6c3 = 0x0;
    *(uint8_t*)0x6c2 = 0x0;
    *(uint8_t*)0x6c1 = 0x0;
    *(uint128_t*)0x6c0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x6df = 0x0;
    *(uint8_t*)0x6de = 0x0;
    *(uint8_t*)0x6dd = 0x0;
    *(uint8_t*)0x6dc = 0x0;
    *(uint8_t*)0x6db = 0x0;
    *(uint8_t*)0x6da = 0x0;
    *(uint8_t*)0x6d9 = 0x0;
    *(uint8_t*)0x6d8 = 0x0;
    *(uint8_t*)0x6d7 = 0x0;
    *(uint8_t*)0x6d6 = 0x0;
    *(uint8_t*)0x6d5 = 0x0;
    *(uint8_t*)0x6d4 = 0x0;
    *(uint8_t*)0x6d3 = 0x0;
    *(uint8_t*)0x6d2 = 0x0;
    *(uint8_t*)0x6d1 = 0x0;
    *(uint128_t*)0x6d0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x6ef = 0x0;
    *(uint8_t*)0x6ee = 0x0;
    *(uint8_t*)0x6ed = 0x0;
    *(uint8_t*)0x6ec = 0x0;
    *(uint8_t*)0x6eb = 0x0;
    *(uint8_t*)0x6ea = 0x0;
    *(uint8_t*)0x6e9 = 0x0;
    *(uint8_t*)0x6e8 = 0x0;
    *(uint8_t*)0x6e7 = 0x0;
    *(uint8_t*)0x6e6 = 0x0;
    *(uint8_t*)0x6e5 = 0x0;
    *(uint8_t*)0x6e4 = 0x0;
    *(uint8_t*)0x6e3 = 0x0;
    *(uint8_t*)0x6e2 = 0x0;
    *(uint8_t*)0x6e1 = 0x0;
    *(uint128_t*)0x6e0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x6ff = 0x0;
    *(uint8_t*)0x6fe = 0x0;
    *(uint8_t*)0x6fd = 0x0;
    *(uint8_t*)0x6fc = 0x0;
    *(uint8_t*)0x6fb = 0x0;
    *(uint8_t*)0x6fa = 0x0;
    *(uint8_t*)0x6f9 = 0x0;
    *(uint8_t*)0x6f8 = 0x0;
    *(uint8_t*)0x6f7 = 0x0;
    *(uint8_t*)0x6f6 = 0x0;
    *(uint8_t*)0x6f5 = 0x0;
    *(uint8_t*)0x6f4 = 0x0;
    *(uint8_t*)0x6f3 = 0x0;
    *(uint8_t*)0x6f2 = 0x0;
    *(uint8_t*)0x6f1 = 0x0;
    *(uint128_t*)0x6f0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x70f = 0x0;
    *(uint8_t*)0x70e = 0x0;
    *(uint8_t*)0x70d = 0x0;
    *(uint8_t*)0x70c = 0x0;
    *(uint8_t*)0x70b = 0x0;
    *(uint8_t*)0x70a = 0x0;
    *(uint8_t*)0x709 = 0x0;
    *(uint8_t*)0x708 = 0x0;
    *(uint8_t*)0x707 = 0x0;
    *(uint8_t*)0x706 = 0x0;
    *(uint8_t*)0x705 = 0x0;
    *(uint8_t*)0x704 = 0x0;
    *(uint8_t*)0x703 = 0x0;
    *(uint8_t*)0x702 = 0x0;
    *(uint8_t*)0x701 = 0x0;
    *(uint128_t*)0x700 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x870;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x71f = 0x0;
    *(uint8_t*)0x71e = 0x0;
    *(uint8_t*)0x71d = 0x0;
    *(uint8_t*)0x71c = 0x0;
    *(uint8_t*)0x71b = 0x0;
    *(uint8_t*)0x71a = 0x0;
    *(uint8_t*)0x719 = 0x0;
    *(uint8_t*)0x718 = 0x0;
    *(uint8_t*)0x717 = 0x0;
    *(uint8_t*)0x716 = 0x0;
    *(uint8_t*)0x715 = 0x0;
    *(uint8_t*)0x714 = 0x0;
    *(uint8_t*)0x713 = 0x0;
    *(uint8_t*)0x712 = 0x0;
    *(uint8_t*)0x711 = 0x0;
    *(uint128_t*)0x710 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x72f = 0x0;
    *(uint8_t*)0x72e = 0x0;
    *(uint8_t*)0x72d = 0x0;
    *(uint8_t*)0x72c = 0x0;
    *(uint8_t*)0x72b = 0x0;
    *(uint8_t*)0x72a = 0x0;
    *(uint8_t*)0x729 = 0x0;
    *(uint8_t*)0x728 = 0x0;
    *(uint8_t*)0x727 = 0x0;
    *(uint8_t*)0x726 = 0x0;
    *(uint8_t*)0x725 = 0x0;
    *(uint8_t*)0x724 = 0x0;
    *(uint8_t*)0x723 = 0x0;
    *(uint8_t*)0x722 = 0x0;
    *(uint8_t*)0x721 = 0x0;
    *(uint128_t*)0x720 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x73f = 0x0;
    *(uint8_t*)0x73e = 0x0;
    *(uint8_t*)0x73d = 0x0;
    *(uint8_t*)0x73c = 0x0;
    *(uint8_t*)0x73b = 0x0;
    *(uint8_t*)0x73a = 0x0;
    *(uint8_t*)0x739 = 0x0;
    *(uint8_t*)0x738 = 0x0;
    *(uint8_t*)0x737 = 0x0;
    *(uint8_t*)0x736 = 0x0;
    *(uint8_t*)0x735 = 0x0;
    *(uint8_t*)0x734 = 0x0;
    *(uint8_t*)0x733 = 0x0;
    *(uint8_t*)0x732 = 0x0;
    *(uint8_t*)0x731 = 0x0;
    *(uint128_t*)0x730 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x74f = 0x0;
    *(uint8_t*)0x74e = 0x0;
    *(uint8_t*)0x74d = 0x0;
    *(uint8_t*)0x74c = 0x0;
    *(uint8_t*)0x74b = 0x0;
    *(uint8_t*)0x74a = 0x0;
    *(uint8_t*)0x749 = 0x0;
    *(uint8_t*)0x748 = 0x0;
    *(uint8_t*)0x747 = 0x0;
    *(uint8_t*)0x746 = 0x0;
    *(uint8_t*)0x745 = 0x0;
    *(uint8_t*)0x744 = 0x0;
    *(uint8_t*)0x743 = 0x0;
    *(uint8_t*)0x742 = 0x0;
    *(uint8_t*)0x741 = 0x0;
    *(uint128_t*)0x740 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x75f = 0x0;
    *(uint8_t*)0x75e = 0x0;
    *(uint8_t*)0x75d = 0x0;
    *(uint8_t*)0x75c = 0x0;
    *(uint8_t*)0x75b = 0x0;
    *(uint8_t*)0x75a = 0x0;
    *(uint8_t*)0x759 = 0x0;
    *(uint8_t*)0x758 = 0x0;
    *(uint8_t*)0x757 = 0x0;
    *(uint8_t*)0x756 = 0x0;
    *(uint8_t*)0x755 = 0x0;
    *(uint8_t*)0x754 = 0x0;
    *(uint8_t*)0x753 = 0x0;
    *(uint8_t*)0x752 = 0x0;
    *(uint8_t*)0x751 = 0x0;
    *(uint128_t*)0x750 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x76f = 0x0;
    *(uint8_t*)0x76e = 0x0;
    *(uint8_t*)0x76d = 0x0;
    *(uint8_t*)0x76c = 0x0;
    *(uint8_t*)0x76b = 0x0;
    *(uint8_t*)0x76a = 0x0;
    *(uint8_t*)0x769 = 0x0;
    *(uint8_t*)0x768 = 0x0;
    *(uint8_t*)0x767 = 0x0;
    *(uint8_t*)0x766 = 0x0;
    *(uint8_t*)0x765 = 0x0;
    *(uint8_t*)0x764 = 0x0;
    *(uint8_t*)0x763 = 0x0;
    *(uint8_t*)0x762 = 0x0;
    *(uint8_t*)0x761 = 0x0;
    *(uint128_t*)0x760 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x77f = 0x0;
    *(uint8_t*)0x77e = 0x0;
    *(uint8_t*)0x77d = 0x0;
    *(uint8_t*)0x77c = 0x0;
    *(uint8_t*)0x77b = 0x0;
    *(uint8_t*)0x77a = 0x0;
    *(uint8_t*)0x779 = 0x0;
    *(uint8_t*)0x778 = 0x0;
    *(uint8_t*)0x777 = 0x0;
    *(uint8_t*)0x776 = 0x0;
    *(uint8_t*)0x775 = 0x0;
    *(uint8_t*)0x774 = 0x0;
    *(uint8_t*)0x773 = 0x0;
    *(uint8_t*)0x772 = 0x0;
    *(uint8_t*)0x771 = 0x0;
    *(uint128_t*)0x770 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x78f = 0x0;
    *(uint8_t*)0x78e = 0x0;
    *(uint8_t*)0x78d = 0x0;
    *(uint8_t*)0x78c = 0x0;
    *(uint8_t*)0x78b = 0x0;
    *(uint8_t*)0x78a = 0x0;
    *(uint8_t*)0x789 = 0x0;
    *(uint8_t*)0x788 = 0x0;
    *(uint8_t*)0x787 = 0x0;
    *(uint8_t*)0x786 = 0x0;
    *(uint8_t*)0x785 = 0x0;
    *(uint8_t*)0x784 = 0x0;
    *(uint8_t*)0x783 = 0x0;
    *(uint8_t*)0x782 = 0x0;
    *(uint8_t*)0x781 = 0x0;
    *(uint128_t*)0x780 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x7f0;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x79f = 0x0;
    *(uint8_t*)0x79e = 0x0;
    *(uint8_t*)0x79d = 0x0;
    *(uint8_t*)0x79c = 0x0;
    *(uint8_t*)0x79b = 0x0;
    *(uint8_t*)0x79a = 0x0;
    *(uint8_t*)0x799 = 0x0;
    *(uint8_t*)0x798 = 0x0;
    *(uint8_t*)0x797 = 0x0;
    *(uint8_t*)0x796 = 0x0;
    *(uint8_t*)0x795 = 0x0;
    *(uint8_t*)0x794 = 0x0;
    *(uint8_t*)0x793 = 0x0;
    *(uint8_t*)0x792 = 0x0;
    *(uint8_t*)0x791 = 0x0;
    *(uint128_t*)0x790 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7af = 0x0;
    *(uint8_t*)0x7ae = 0x0;
    *(uint8_t*)0x7ad = 0x0;
    *(uint8_t*)0x7ac = 0x0;
    *(uint8_t*)0x7ab = 0x0;
    *(uint8_t*)0x7aa = 0x0;
    *(uint8_t*)0x7a9 = 0x0;
    *(uint8_t*)0x7a8 = 0x0;
    *(uint8_t*)0x7a7 = 0x0;
    *(uint8_t*)0x7a6 = 0x0;
    *(uint8_t*)0x7a5 = 0x0;
    *(uint8_t*)0x7a4 = 0x0;
    *(uint8_t*)0x7a3 = 0x0;
    *(uint8_t*)0x7a2 = 0x0;
    *(uint8_t*)0x7a1 = 0x0;
    *(uint128_t*)0x7a0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7bf = 0x0;
    *(uint8_t*)0x7be = 0x0;
    *(uint8_t*)0x7bd = 0x0;
    *(uint8_t*)0x7bc = 0x0;
    *(uint8_t*)0x7bb = 0x0;
    *(uint8_t*)0x7ba = 0x0;
    *(uint8_t*)0x7b9 = 0x0;
    *(uint8_t*)0x7b8 = 0x0;
    *(uint8_t*)0x7b7 = 0x0;
    *(uint8_t*)0x7b6 = 0x0;
    *(uint8_t*)0x7b5 = 0x0;
    *(uint8_t*)0x7b4 = 0x0;
    *(uint8_t*)0x7b3 = 0x0;
    *(uint8_t*)0x7b2 = 0x0;
    *(uint8_t*)0x7b1 = 0x0;
    *(uint128_t*)0x7b0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7cf = 0x0;
    *(uint8_t*)0x7ce = 0x0;
    *(uint8_t*)0x7cd = 0x0;
    *(uint8_t*)0x7cc = 0x0;
    *(uint8_t*)0x7cb = 0x0;
    *(uint8_t*)0x7ca = 0x0;
    *(uint8_t*)0x7c9 = 0x0;
    *(uint8_t*)0x7c8 = 0x0;
    *(uint8_t*)0x7c7 = 0x0;
    *(uint8_t*)0x7c6 = 0x0;
    *(uint8_t*)0x7c5 = 0x0;
    *(uint8_t*)0x7c4 = 0x0;
    *(uint8_t*)0x7c3 = 0x0;
    *(uint8_t*)0x7c2 = 0x0;
    *(uint8_t*)0x7c1 = 0x0;
    *(uint128_t*)0x7c0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7df = 0x0;
    *(uint8_t*)0x7de = 0x0;
    *(uint8_t*)0x7dd = 0x0;
    *(uint8_t*)0x7dc = 0x0;
    *(uint8_t*)0x7db = 0x0;
    *(uint8_t*)0x7da = 0x0;
    *(uint8_t*)0x7d9 = 0x0;
    *(uint8_t*)0x7d8 = 0x0;
    *(uint8_t*)0x7d7 = 0x0;
    *(uint8_t*)0x7d6 = 0x0;
    *(uint8_t*)0x7d5 = 0x0;
    *(uint8_t*)0x7d4 = 0x0;
    *(uint8_t*)0x7d3 = 0x0;
    *(uint8_t*)0x7d2 = 0x0;
    *(uint8_t*)0x7d1 = 0x0;
    *(uint128_t*)0x7d0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7ef = 0x0;
    *(uint8_t*)0x7ee = 0x0;
    *(uint8_t*)0x7ed = 0x0;
    *(uint8_t*)0x7ec = 0x0;
    *(uint8_t*)0x7eb = 0x0;
    *(uint8_t*)0x7ea = 0x0;
    *(uint8_t*)0x7e9 = 0x0;
    *(uint8_t*)0x7e8 = 0x0;
    *(uint8_t*)0x7e7 = 0x0;
    *(uint8_t*)0x7e6 = 0x0;
    *(uint8_t*)0x7e5 = 0x0;
    *(uint8_t*)0x7e4 = 0x0;
    *(uint8_t*)0x7e3 = 0x0;
    *(uint8_t*)0x7e2 = 0x0;
    *(uint8_t*)0x7e1 = 0x0;
    *(uint128_t*)0x7e0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7ff = 0x0;
    *(uint8_t*)0x7fe = 0x0;
    *(uint8_t*)0x7fd = 0x0;
    *(uint8_t*)0x7fc = 0x0;
    *(uint8_t*)0x7fb = 0x0;
    *(uint8_t*)0x7fa = 0x0;
    *(uint8_t*)0x7f9 = 0x0;
    *(uint8_t*)0x7f8 = 0x0;
    *(uint8_t*)0x7f7 = 0x0;
    *(uint8_t*)0x7f6 = 0x0;
    *(uint8_t*)0x7f5 = 0x0;
    *(uint8_t*)0x7f4 = 0x0;
    *(uint8_t*)0x7f3 = 0x0;
    *(uint8_t*)0x7f2 = 0x0;
    *(uint8_t*)0x7f1 = 0x0;
    *(uint128_t*)0x7f0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x80f = 0x0;
    *(uint8_t*)0x80e = 0x0;
    *(uint8_t*)0x80d = 0x0;
    *(uint8_t*)0x80c = 0x0;
    *(uint8_t*)0x80b = 0x0;
    *(uint8_t*)0x80a = 0x0;
    *(uint8_t*)0x809 = 0x0;
    *(uint8_t*)0x808 = 0x0;
    *(uint8_t*)0x807 = 0x0;
    *(uint8_t*)0x806 = 0x0;
    *(uint8_t*)0x805 = 0x0;
    *(uint8_t*)0x804 = 0x0;
    *(uint8_t*)0x803 = 0x0;
    *(uint8_t*)0x802 = 0x0;
    *(uint8_t*)0x801 = 0x0;
    *(uint128_t*)0x800 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x770;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x81f = 0x0;
    *(uint8_t*)0x81e = 0x0;
    *(uint8_t*)0x81d = 0x0;
    *(uint8_t*)0x81c = 0x0;
    *(uint8_t*)0x81b = 0x0;
    *(uint8_t*)0x81a = 0x0;
    *(uint8_t*)0x819 = 0x0;
    *(uint8_t*)0x818 = 0x0;
    *(uint8_t*)0x817 = 0x0;
    *(uint8_t*)0x816 = 0x0;
    *(uint8_t*)0x815 = 0x0;
    *(uint8_t*)0x814 = 0x0;
    *(uint8_t*)0x813 = 0x0;
    *(uint8_t*)0x812 = 0x0;
    *(uint8_t*)0x811 = 0x0;
    *(uint128_t*)0x810 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x82f = 0x0;
    *(uint8_t*)0x82e = 0x0;
    *(uint8_t*)0x82d = 0x0;
    *(uint8_t*)0x82c = 0x0;
    *(uint8_t*)0x82b = 0x0;
    *(uint8_t*)0x82a = 0x0;
    *(uint8_t*)0x829 = 0x0;
    *(uint8_t*)0x828 = 0x0;
    *(uint8_t*)0x827 = 0x0;
    *(uint8_t*)0x826 = 0x0;
    *(uint8_t*)0x825 = 0x0;
    *(uint8_t*)0x824 = 0x0;
    *(uint8_t*)0x823 = 0x0;
    *(uint8_t*)0x822 = 0x0;
    *(uint8_t*)0x821 = 0x0;
    *(uint128_t*)0x820 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x83f = 0x0;
    *(uint8_t*)0x83e = 0x0;
    *(uint8_t*)0x83d = 0x0;
    *(uint8_t*)0x83c = 0x0;
    *(uint8_t*)0x83b = 0x0;
    *(uint8_t*)0x83a = 0x0;
    *(uint8_t*)0x839 = 0x0;
    *(uint8_t*)0x838 = 0x0;
    *(uint8_t*)0x837 = 0x0;
    *(uint8_t*)0x836 = 0x0;
    *(uint8_t*)0x835 = 0x0;
    *(uint8_t*)0x834 = 0x0;
    *(uint8_t*)0x833 = 0x0;
    *(uint8_t*)0x832 = 0x0;
    *(uint8_t*)0x831 = 0x0;
    *(uint128_t*)0x830 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x84f = 0x0;
    *(uint8_t*)0x84e = 0x0;
    *(uint8_t*)0x84d = 0x0;
    *(uint8_t*)0x84c = 0x0;
    *(uint8_t*)0x84b = 0x0;
    *(uint8_t*)0x84a = 0x0;
    *(uint8_t*)0x849 = 0x0;
    *(uint8_t*)0x848 = 0x0;
    *(uint8_t*)0x847 = 0x0;
    *(uint8_t*)0x846 = 0x0;
    *(uint8_t*)0x845 = 0x0;
    *(uint8_t*)0x844 = 0x0;
    *(uint8_t*)0x843 = 0x0;
    *(uint8_t*)0x842 = 0x0;
    *(uint8_t*)0x841 = 0x0;
    *(uint128_t*)0x840 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x85f = 0x0;
    *(uint8_t*)0x85e = 0x0;
    *(uint8_t*)0x85d = 0x0;
    *(uint8_t*)0x85c = 0x0;
    *(uint8_t*)0x85b = 0x0;
    *(uint8_t*)0x85a = 0x0;
    *(uint8_t*)0x859 = 0x0;
    *(uint8_t*)0x858 = 0x0;
    *(uint8_t*)0x857 = 0x0;
    *(uint8_t*)0x856 = 0x0;
    *(uint8_t*)0x855 = 0x0;
    *(uint8_t*)0x854 = 0x0;
    *(uint8_t*)0x853 = 0x0;
    *(uint8_t*)0x852 = 0x0;
    *(uint8_t*)0x851 = 0x0;
    *(uint128_t*)0x850 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x86f = 0x0;
    *(uint8_t*)0x86e = 0x0;
    *(uint8_t*)0x86d = 0x0;
    *(uint8_t*)0x86c = 0x0;
    *(uint8_t*)0x86b = 0x0;
    *(uint8_t*)0x86a = 0x0;
    *(uint8_t*)0x869 = 0x0;
    *(uint8_t*)0x868 = 0x0;
    *(uint8_t*)0x867 = 0x0;
    *(uint8_t*)0x866 = 0x0;
    *(uint8_t*)0x865 = 0x0;
    *(uint8_t*)0x864 = 0x0;
    *(uint8_t*)0x863 = 0x0;
    *(uint8_t*)0x862 = 0x0;
    *(uint8_t*)0x861 = 0x0;
    *(uint128_t*)0x860 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x87f = 0x0;
    *(uint8_t*)0x87e = 0x0;
    *(uint8_t*)0x87d = 0x0;
    *(uint8_t*)0x87c = 0x0;
    *(uint8_t*)0x87b = 0x0;
    *(uint8_t*)0x87a = 0x0;
    *(uint8_t*)0x879 = 0x0;
    *(uint8_t*)0x878 = 0x0;
    *(uint8_t*)0x877 = 0x0;
    *(uint8_t*)0x876 = 0x0;
    *(uint8_t*)0x875 = 0x0;
    *(uint8_t*)0x874 = 0x0;
    *(uint8_t*)0x873 = 0x0;
    *(uint8_t*)0x872 = 0x0;
    *(uint8_t*)0x871 = 0x0;
    *(uint128_t*)0x870 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x88f = 0x0;
    *(uint8_t*)0x88e = 0x0;
    *(uint8_t*)0x88d = 0x0;
    *(uint8_t*)0x88c = 0x0;
    *(uint8_t*)0x88b = 0x0;
    *(uint8_t*)0x88a = 0x0;
    *(uint8_t*)0x889 = 0x0;
    *(uint8_t*)0x888 = 0x0;
    *(uint8_t*)0x887 = 0x0;
    *(uint8_t*)0x886 = 0x0;
    *(uint8_t*)0x885 = 0x0;
    *(uint8_t*)0x884 = 0x0;
    *(uint8_t*)0x883 = 0x0;
    *(uint8_t*)0x882 = 0x0;
    *(uint8_t*)0x881 = 0x0;
    *(uint128_t*)0x880 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x6f0;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x89f = 0x0;
    *(uint8_t*)0x89e = 0x0;
    *(uint8_t*)0x89d = 0x0;
    *(uint8_t*)0x89c = 0x0;
    *(uint8_t*)0x89b = 0x0;
    *(uint8_t*)0x89a = 0x0;
    *(uint8_t*)0x899 = 0x0;
    *(uint8_t*)0x898 = 0x0;
    *(uint8_t*)0x897 = 0x0;
    *(uint8_t*)0x896 = 0x0;
    *(uint8_t*)0x895 = 0x0;
    *(uint8_t*)0x894 = 0x0;
    *(uint8_t*)0x893 = 0x0;
    *(uint8_t*)0x892 = 0x0;
    *(uint8_t*)0x891 = 0x0;
    *(uint128_t*)0x890 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x8af = 0x0;
    *(uint8_t*)0x8ae = 0x0;
    *(uint8_t*)0x8ad = 0x0;
    *(uint8_t*)0x8ac = 0x0;
    *(uint8_t*)0x8ab = 0x0;
    *(uint8_t*)0x8aa = 0x0;
    *(uint8_t*)0x8a9 = 0x0;
    *(uint8_t*)0x8a8 = 0x0;
    *(uint8_t*)0x8a7 = 0x0;
    *(uint8_t*)0x8a6 = 0x0;
    *(uint8_t*)0x8a5 = 0x0;
    *(uint8_t*)0x8a4 = 0x0;
    *(uint8_t*)0x8a3 = 0x0;
    *(uint8_t*)0x8a2 = 0x0;
    *(uint8_t*)0x8a1 = 0x0;
    *(uint128_t*)0x8a0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x8bf = 0x0;
    *(uint8_t*)0x8be = 0x0;
    *(uint8_t*)0x8bd = 0x0;
    *(uint8_t*)0x8bc = 0x0;
    *(uint8_t*)0x8bb = 0x0;
    *(uint8_t*)0x8ba = 0x0;
    *(uint8_t*)0x8b9 = 0x0;
    *(uint8_t*)0x8b8 = 0x0;
    *(uint8_t*)0x8b7 = 0x0;
    *(uint8_t*)0x8b6 = 0x0;
    *(uint8_t*)0x8b5 = 0x0;
    *(uint8_t*)0x8b4 = 0x0;
    *(uint8_t*)0x8b3 = 0x0;
    *(uint8_t*)0x8b2 = 0x0;
    *(uint8_t*)0x8b1 = 0x0;
    *(uint128_t*)0x8b0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x8cf = 0x0;
    *(uint8_t*)0x8ce = 0x0;
    *(uint8_t*)0x8cd = 0x0;
    *(uint8_t*)0x8cc = 0x0;
    *(uint8_t*)0x8cb = 0x0;
    *(uint8_t*)0x8ca = 0x0;
    *(uint8_t*)0x8c9 = 0x0;
    *(uint8_t*)0x8c8 = 0x0;
    *(uint8_t*)0x8c7 = 0x0;
    *(uint8_t*)0x8c6 = 0x0;
    *(uint8_t*)0x8c5 = 0x0;
    *(uint8_t*)0x8c4 = 0x0;
    *(uint8_t*)0x8c3 = 0x0;
    *(uint8_t*)0x8c2 = 0x0;
    *(uint8_t*)0x8c1 = 0x0;
    *(uint128_t*)0x8c0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x8df = 0x0;
    *(uint8_t*)0x8de = 0x0;
    *(uint8_t*)0x8dd = 0x0;
    *(uint8_t*)0x8dc = 0x0;
    *(uint8_t*)0x8db = 0x0;
    *(uint8_t*)0x8da = 0x0;
    *(uint8_t*)0x8d9 = 0x0;
    *(uint8_t*)0x8d8 = 0x0;
    *(uint8_t*)0x8d7 = 0x0;
    *(uint8_t*)0x8d6 = 0x0;
    *(uint8_t*)0x8d5 = 0x0;
    *(uint8_t*)0x8d4 = 0x0;
    *(uint8_t*)0x8d3 = 0x0;
    *(uint8_t*)0x8d2 = 0x0;
    *(uint8_t*)0x8d1 = 0x0;
    *(uint128_t*)0x8d0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x8ef = 0x0;
    *(uint8_t*)0x8ee = 0x0;
    *(uint8_t*)0x8ed = 0x0;
    *(uint8_t*)0x8ec = 0x0;
    *(uint8_t*)0x8eb = 0x0;
    *(uint8_t*)0x8ea = 0x0;
    *(uint8_t*)0x8e9 = 0x0;
    *(uint8_t*)0x8e8 = 0x0;
    *(uint8_t*)0x8e7 = 0x0;
    *(uint8_t*)0x8e6 = 0x0;
    *(uint8_t*)0x8e5 = 0x0;
    *(uint8_t*)0x8e4 = 0x0;
    *(uint8_t*)0x8e3 = 0x0;
    *(uint8_t*)0x8e2 = 0x0;
    *(uint8_t*)0x8e1 = 0x0;
    *(uint128_t*)0x8e0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x8ff = 0x0;
    *(uint8_t*)0x8fe = 0x0;
    *(uint8_t*)0x8fd = 0x0;
    *(uint8_t*)0x8fc = 0x0;
    *(uint8_t*)0x8fb = 0x0;
    *(uint8_t*)0x8fa = 0x0;
    *(uint8_t*)0x8f9 = 0x0;
    *(uint8_t*)0x8f8 = 0x0;
    *(uint8_t*)0x8f7 = 0x0;
    *(uint8_t*)0x8f6 = 0x0;
    *(uint8_t*)0x8f5 = 0x0;
    *(uint8_t*)0x8f4 = 0x0;
    *(uint8_t*)0x8f3 = 0x0;
    *(uint8_t*)0x8f2 = 0x0;
    *(uint8_t*)0x8f1 = 0x0;
    *(uint128_t*)0x8f0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x90f = 0x0;
    *(uint8_t*)0x90e = 0x0;
    *(uint8_t*)0x90d = 0x0;
    *(uint8_t*)0x90c = 0x0;
    *(uint8_t*)0x90b = 0x0;
    *(uint8_t*)0x90a = 0x0;
    *(uint8_t*)0x909 = 0x0;
    *(uint8_t*)0x908 = 0x0;
    *(uint8_t*)0x907 = 0x0;
    *(uint8_t*)0x906 = 0x0;
    *(uint8_t*)0x905 = 0x0;
    *(uint8_t*)0x904 = 0x0;
    *(uint8_t*)0x903 = 0x0;
    *(uint8_t*)0x902 = 0x0;
    *(uint8_t*)0x901 = 0x0;
    *(uint128_t*)0x900 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x670;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x91f = 0x0;
    *(uint8_t*)0x91e = 0x0;
    *(uint8_t*)0x91d = 0x0;
    *(uint8_t*)0x91c = 0x0;
    *(uint8_t*)0x91b = 0x0;
    *(uint8_t*)0x91a = 0x0;
    *(uint8_t*)0x919 = 0x0;
    *(uint8_t*)0x918 = 0x0;
    *(uint8_t*)0x917 = 0x0;
    *(uint8_t*)0x916 = 0x0;
    *(uint8_t*)0x915 = 0x0;
    *(uint8_t*)0x914 = 0x0;
    *(uint8_t*)0x913 = 0x0;
    *(uint8_t*)0x912 = 0x0;
    *(uint8_t*)0x911 = 0x0;
    *(uint128_t*)0x910 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x92f = 0x0;
    *(uint8_t*)0x92e = 0x0;
    *(uint8_t*)0x92d = 0x0;
    *(uint8_t*)0x92c = 0x0;
    *(uint8_t*)0x92b = 0x0;
    *(uint8_t*)0x92a = 0x0;
    *(uint8_t*)0x929 = 0x0;
    *(uint8_t*)0x928 = 0x0;
    *(uint8_t*)0x927 = 0x0;
    *(uint8_t*)0x926 = 0x0;
    *(uint8_t*)0x925 = 0x0;
    *(uint8_t*)0x924 = 0x0;
    *(uint8_t*)0x923 = 0x0;
    *(uint8_t*)0x922 = 0x0;
    *(uint8_t*)0x921 = 0x0;
    *(uint128_t*)0x920 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x93f = 0x0;
    *(uint8_t*)0x93e = 0x0;
    *(uint8_t*)0x93d = 0x0;
    *(uint8_t*)0x93c = 0x0;
    *(uint8_t*)0x93b = 0x0;
    *(uint8_t*)0x93a = 0x0;
    *(uint8_t*)0x939 = 0x0;
    *(uint8_t*)0x938 = 0x0;
    *(uint8_t*)0x937 = 0x0;
    *(uint8_t*)0x936 = 0x0;
    *(uint8_t*)0x935 = 0x0;
    *(uint8_t*)0x934 = 0x0;
    *(uint8_t*)0x933 = 0x0;
    *(uint8_t*)0x932 = 0x0;
    *(uint8_t*)0x931 = 0x0;
    *(uint128_t*)0x930 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x94f = 0x0;
    *(uint8_t*)0x94e = 0x0;
    *(uint8_t*)0x94d = 0x0;
    *(uint8_t*)0x94c = 0x0;
    *(uint8_t*)0x94b = 0x0;
    *(uint8_t*)0x94a = 0x0;
    *(uint8_t*)0x949 = 0x0;
    *(uint8_t*)0x948 = 0x0;
    *(uint8_t*)0x947 = 0x0;
    *(uint8_t*)0x946 = 0x0;
    *(uint8_t*)0x945 = 0x0;
    *(uint8_t*)0x944 = 0x0;
    *(uint8_t*)0x943 = 0x0;
    *(uint8_t*)0x942 = 0x0;
    *(uint8_t*)0x941 = 0x0;
    *(uint128_t*)0x940 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x95f = 0x0;
    *(uint8_t*)0x95e = 0x0;
    *(uint8_t*)0x95d = 0x0;
    *(uint8_t*)0x95c = 0x0;
    *(uint8_t*)0x95b = 0x0;
    *(uint8_t*)0x95a = 0x0;
    *(uint8_t*)0x959 = 0x0;
    *(uint8_t*)0x958 = 0x0;
    *(uint8_t*)0x957 = 0x0;
    *(uint8_t*)0x956 = 0x0;
    *(uint8_t*)0x955 = 0x0;
    *(uint8_t*)0x954 = 0x0;
    *(uint8_t*)0x953 = 0x0;
    *(uint8_t*)0x952 = 0x0;
    *(uint8_t*)0x951 = 0x0;
    *(uint128_t*)0x950 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x96f = 0x0;
    *(uint8_t*)0x96e = 0x0;
    *(uint8_t*)0x96d = 0x0;
    *(uint8_t*)0x96c = 0x0;
    *(uint8_t*)0x96b = 0x0;
    *(uint8_t*)0x96a = 0x0;
    *(uint8_t*)0x969 = 0x0;
    *(uint8_t*)0x968 = 0x0;
    *(uint8_t*)0x967 = 0x0;
    *(uint8_t*)0x966 = 0x0;
    *(uint8_t*)0x965 = 0x0;
    *(uint8_t*)0x964 = 0x0;
    *(uint8_t*)0x963 = 0x0;
    *(uint8_t*)0x962 = 0x0;
    *(uint8_t*)0x961 = 0x0;
    *(uint128_t*)0x960 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x97f = 0x0;
    *(uint8_t*)0x97e = 0x0;
    *(uint8_t*)0x97d = 0x0;
    *(uint8_t*)0x97c = 0x0;
    *(uint8_t*)0x97b = 0x0;
    *(uint8_t*)0x97a = 0x0;
    *(uint8_t*)0x979 = 0x0;
    *(uint8_t*)0x978 = 0x0;
    *(uint8_t*)0x977 = 0x0;
    *(uint8_t*)0x976 = 0x0;
    *(uint8_t*)0x975 = 0x0;
    *(uint8_t*)0x974 = 0x0;
    *(uint8_t*)0x973 = 0x0;
    *(uint8_t*)0x972 = 0x0;
    *(uint8_t*)0x971 = 0x0;
    *(uint128_t*)0x970 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x98f = 0x0;
    *(uint8_t*)0x98e = 0x0;
    *(uint8_t*)0x98d = 0x0;
    *(uint8_t*)0x98c = 0x0;
    *(uint8_t*)0x98b = 0x0;
    *(uint8_t*)0x98a = 0x0;
    *(uint8_t*)0x989 = 0x0;
    *(uint8_t*)0x988 = 0x0;
    *(uint8_t*)0x987 = 0x0;
    *(uint8_t*)0x986 = 0x0;
    *(uint8_t*)0x985 = 0x0;
    *(uint8_t*)0x984 = 0x0;
    *(uint8_t*)0x983 = 0x0;
    *(uint8_t*)0x982 = 0x0;
    *(uint8_t*)0x981 = 0x0;
    *(uint128_t*)0x980 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x5f0;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x99f = 0x0;
    *(uint8_t*)0x99e = 0x0;
    *(uint8_t*)0x99d = 0x0;
    *(uint8_t*)0x99c = 0x0;
    *(uint8_t*)0x99b = 0x0;
    *(uint8_t*)0x99a = 0x0;
    *(uint8_t*)0x999 = 0x0;
    *(uint8_t*)0x998 = 0x0;
    *(uint8_t*)0x997 = 0x0;
    *(uint8_t*)0x996 = 0x0;
    *(uint8_t*)0x995 = 0x0;
    *(uint8_t*)0x994 = 0x0;
    *(uint8_t*)0x993 = 0x0;
    *(uint8_t*)0x992 = 0x0;
    *(uint8_t*)0x991 = 0x0;
    *(uint128_t*)0x990 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x9af = 0x0;
    *(uint8_t*)0x9ae = 0x0;
    *(uint8_t*)0x9ad = 0x0;
    *(uint8_t*)0x9ac = 0x0;
    *(uint8_t*)0x9ab = 0x0;
    *(uint8_t*)0x9aa = 0x0;
    *(uint8_t*)0x9a9 = 0x0;
    *(uint8_t*)0x9a8 = 0x0;
    *(uint8_t*)0x9a7 = 0x0;
    *(uint8_t*)0x9a6 = 0x0;
    *(uint8_t*)0x9a5 = 0x0;
    *(uint8_t*)0x9a4 = 0x0;
    *(uint8_t*)0x9a3 = 0x0;
    *(uint8_t*)0x9a2 = 0x0;
    *(uint8_t*)0x9a1 = 0x0;
    *(uint128_t*)0x9a0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x9bf = 0x0;
    *(uint8_t*)0x9be = 0x0;
    *(uint8_t*)0x9bd = 0x0;
    *(uint8_t*)0x9bc = 0x0;
    *(uint8_t*)0x9bb = 0x0;
    *(uint8_t*)0x9ba = 0x0;
    *(uint8_t*)0x9b9 = 0x0;
    *(uint8_t*)0x9b8 = 0x0;
    *(uint8_t*)0x9b7 = 0x0;
    *(uint8_t*)0x9b6 = 0x0;
    *(uint8_t*)0x9b5 = 0x0;
    *(uint8_t*)0x9b4 = 0x0;
    *(uint8_t*)0x9b3 = 0x0;
    *(uint8_t*)0x9b2 = 0x0;
    *(uint8_t*)0x9b1 = 0x0;
    *(uint128_t*)0x9b0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x9cf = 0x0;
    *(uint8_t*)0x9ce = 0x0;
    *(uint8_t*)0x9cd = 0x0;
    *(uint8_t*)0x9cc = 0x0;
    *(uint8_t*)0x9cb = 0x0;
    *(uint8_t*)0x9ca = 0x0;
    *(uint8_t*)0x9c9 = 0x0;
    *(uint8_t*)0x9c8 = 0x0;
    *(uint8_t*)0x9c7 = 0x0;
    *(uint8_t*)0x9c6 = 0x0;
    *(uint8_t*)0x9c5 = 0x0;
    *(uint8_t*)0x9c4 = 0x0;
    *(uint8_t*)0x9c3 = 0x0;
    *(uint8_t*)0x9c2 = 0x0;
    *(uint8_t*)0x9c1 = 0x0;
    *(uint128_t*)0x9c0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x9df = 0x0;
    *(uint8_t*)0x9de = 0x0;
    *(uint8_t*)0x9dd = 0x0;
    *(uint8_t*)0x9dc = 0x0;
    *(uint8_t*)0x9db = 0x0;
    *(uint8_t*)0x9da = 0x0;
    *(uint8_t*)0x9d9 = 0x0;
    *(uint8_t*)0x9d8 = 0x0;
    *(uint8_t*)0x9d7 = 0x0;
    *(uint8_t*)0x9d6 = 0x0;
    *(uint8_t*)0x9d5 = 0x0;
    *(uint8_t*)0x9d4 = 0x0;
    *(uint8_t*)0x9d3 = 0x0;
    *(uint8_t*)0x9d2 = 0x0;
    *(uint8_t*)0x9d1 = 0x0;
    *(uint128_t*)0x9d0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x9ef = 0x0;
    *(uint8_t*)0x9ee = 0x0;
    *(uint8_t*)0x9ed = 0x0;
    *(uint8_t*)0x9ec = 0x0;
    *(uint8_t*)0x9eb = 0x0;
    *(uint8_t*)0x9ea = 0x0;
    *(uint8_t*)0x9e9 = 0x0;
    *(uint8_t*)0x9e8 = 0x0;
    *(uint8_t*)0x9e7 = 0x0;
    *(uint8_t*)0x9e6 = 0x0;
    *(uint8_t*)0x9e5 = 0x0;
    *(uint8_t*)0x9e4 = 0x0;
    *(uint8_t*)0x9e3 = 0x0;
    *(uint8_t*)0x9e2 = 0x0;
    *(uint8_t*)0x9e1 = 0x0;
    *(uint128_t*)0x9e0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x9ff = 0x0;
    *(uint8_t*)0x9fe = 0x0;
    *(uint8_t*)0x9fd = 0x0;
    *(uint8_t*)0x9fc = 0x0;
    *(uint8_t*)0x9fb = 0x0;
    *(uint8_t*)0x9fa = 0x0;
    *(uint8_t*)0x9f9 = 0x0;
    *(uint8_t*)0x9f8 = 0x0;
    *(uint8_t*)0x9f7 = 0x0;
    *(uint8_t*)0x9f6 = 0x0;
    *(uint8_t*)0x9f5 = 0x0;
    *(uint8_t*)0x9f4 = 0x0;
    *(uint8_t*)0x9f3 = 0x0;
    *(uint8_t*)0x9f2 = 0x0;
    *(uint8_t*)0x9f1 = 0x0;
    *(uint128_t*)0x9f0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0xa0f = 0x0;
    *(uint8_t*)0xa0e = 0x0;
    *(uint8_t*)0xa0d = 0x0;
    *(uint8_t*)0xa0c = 0x0;
    *(uint8_t*)0xa0b = 0x0;
    *(uint8_t*)0xa0a = 0x0;
    *(uint8_t*)0xa09 = 0x0;
    *(uint8_t*)0xa08 = 0x0;
    *(uint8_t*)0xa07 = 0x0;
    *(uint8_t*)0xa06 = 0x0;
    *(uint8_t*)0xa05 = 0x0;
    *(uint8_t*)0xa04 = 0x0;
    *(uint8_t*)0xa03 = 0x0;
    *(uint8_t*)0xa02 = 0x0;
    *(uint8_t*)0xa01 = 0x0;
    *(uint128_t*)0xa00 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x570;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0xa1f = 0x0;
    *(uint8_t*)0xa1e = 0x0;
    *(uint8_t*)0xa1d = 0x0;
    *(uint8_t*)0xa1c = 0x0;
    *(uint8_t*)0xa1b = 0x0;
    *(uint8_t*)0xa1a = 0x0;
    *(uint8_t*)0xa19 = 0x0;
    *(uint8_t*)0xa18 = 0x0;
    *(uint8_t*)0xa17 = 0x0;
    *(uint8_t*)0xa16 = 0x0;
    *(uint8_t*)0xa15 = 0x0;
    *(uint8_t*)0xa14 = 0x0;
    *(uint8_t*)0xa13 = 0x0;
    *(uint8_t*)0xa12 = 0x0;
    *(uint8_t*)0xa11 = 0x0;
    *(uint128_t*)0xa10 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0xa2f = 0x0;
    *(uint8_t*)0xa2e = 0x0;
    *(uint8_t*)0xa2d = 0x0;
    *(uint8_t*)0xa2c = 0x0;
    *(uint8_t*)0xa2b = 0x0;
    *(uint8_t*)0xa2a = 0x0;
    *(uint8_t*)0xa29 = 0x0;
    *(uint8_t*)0xa28 = 0x0;
    *(uint8_t*)0xa27 = 0x0;
    *(uint8_t*)0xa26 = 0x0;
    *(uint8_t*)0xa25 = 0x0;
    *(uint8_t*)0xa24 = 0x0;
    *(uint8_t*)0xa23 = 0x0;
    *(uint8_t*)0xa22 = 0x0;
    *(uint8_t*)0xa21 = 0x0;
    *(uint128_t*)0xa20 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0xa3f = 0x0;
    *(uint8_t*)0xa3e = 0x0;
    *(uint8_t*)0xa3d = 0x0;
    *(uint8_t*)0xa3c = 0x0;
    *(uint8_t*)0xa3b = 0x0;
    *(uint8_t*)0xa3a = 0x0;
    *(uint8_t*)0xa39 = 0x0;
    *(uint8_t*)0xa38 = 0x0;
    *(uint8_t*)0xa37 = 0x0;
    *(uint8_t*)0xa36 = 0x0;
    *(uint8_t*)0xa35 = 0x0;
    *(uint8_t*)0xa34 = 0x0;
    *(uint8_t*)0xa33 = 0x0;
    *(uint8_t*)0xa32 = 0x0;
    *(uint8_t*)0xa31 = 0x0;
    *(uint128_t*)0xa30 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0xa4f = 0x0;
    *(uint8_t*)0xa4e = 0x0;
    *(uint8_t*)0xa4d = 0x0;
    *(uint8_t*)0xa4c = 0x0;
    *(uint8_t*)0xa4b = 0x0;
    *(uint8_t*)0xa4a = 0x0;
    *(uint8_t*)0xa49 = 0x0;
    *(uint8_t*)0xa48 = 0x0;
    *(uint8_t*)0xa47 = 0x0;
    *(uint8_t*)0xa46 = 0x0;
    *(uint8_t*)0xa45 = 0x0;
    *(uint8_t*)0xa44 = 0x0;
    *(uint8_t*)0xa43 = 0x0;
    *(uint8_t*)0xa42 = 0x0;
    *(uint8_t*)0xa41 = 0x0;
    *(uint128_t*)0xa40 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0xa5f = 0x0;
    *(uint8_t*)0xa5e = 0x0;
    *(uint8_t*)0xa5d = 0x0;
    *(uint8_t*)0xa5c = 0x0;
    *(uint8_t*)0xa5b = 0x0;
    *(uint8_t*)0xa5a = 0x0;
    *(uint8_t*)0xa59 = 0x0;
    *(uint8_t*)0xa58 = 0x0;
    *(uint8_t*)0xa57 = 0x0;
    *(uint8_t*)0xa56 = 0x0;
    *(uint8_t*)0xa55 = 0x0;
    *(uint8_t*)0xa54 = 0x0;
    *(uint8_t*)0xa53 = 0x0;
    *(uint8_t*)0xa52 = 0x0;
    *(uint8_t*)0xa51 = 0x0;
    *(uint128_t*)0xa50 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0xa6f = 0x0;
    *(uint8_t*)0xa6e = 0x0;
    *(uint8_t*)0xa6d = 0x0;
    *(uint8_t*)0xa6c = 0x0;
    *(uint8_t*)0xa6b = 0x0;
    *(uint8_t*)0xa6a = 0x0;
    *(uint8_t*)0xa69 = 0x0;
    *(uint8_t*)0xa68 = 0x0;
    *(uint8_t*)0xa67 = 0x0;
    *(uint8_t*)0xa66 = 0x0;
    *(uint8_t*)0xa65 = 0x0;
    *(uint8_t*)0xa64 = 0x0;
    *(uint8_t*)0xa63 = 0x0;
    *(uint8_t*)0xa62 = 0x0;
    *(uint8_t*)0xa61 = 0x0;
    *(uint128_t*)0xa60 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0xa7f = 0x0;
    *(uint8_t*)0xa7e = 0x0;
    *(uint8_t*)0xa7d = 0x0;
    *(uint8_t*)0xa7c = 0x0;
    *(uint8_t*)0xa7b = 0x0;
    *(uint8_t*)0xa7a = 0x0;
    *(uint8_t*)0xa79 = 0x0;
    *(uint8_t*)0xa78 = 0x0;
    *(uint8_t*)0xa77 = 0x0;
    *(uint8_t*)0xa76 = 0x0;
    *(uint8_t*)0xa75 = 0x0;
    *(uint8_t*)0xa74 = 0x0;
    *(uint8_t*)0xa73 = 0x0;
    *(uint8_t*)0xa72 = 0x0;
    *(uint8_t*)0xa71 = 0x0;
    *(uint128_t*)0xa70 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0xa8f = 0x0;
    *(uint8_t*)0xa8e = 0x0;
    *(uint8_t*)0xa8d = 0x0;
    *(uint8_t*)0xa8c = 0x0;
    *(uint8_t*)0xa8b = 0x0;
    *(uint8_t*)0xa8a = 0x0;
    *(uint8_t*)0xa89 = 0x0;
    *(uint8_t*)0xa88 = 0x0;
    *(uint8_t*)0xa87 = 0x0;
    *(uint8_t*)0xa86 = 0x0;
    *(uint8_t*)0xa85 = 0x0;
    *(uint8_t*)0xa84 = 0x0;
    *(uint8_t*)0xa83 = 0x0;
    *(uint8_t*)0xa82 = 0x0;
    *(uint8_t*)0xa81 = 0x0;
    *(uint128_t*)0xa80 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x4f0;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0xa9f = 0x0;
    *(uint8_t*)0xa9e = 0x0;
    *(uint8_t*)0xa9d = 0x0;
    *(uint8_t*)0xa9c = 0x0;
    *(uint8_t*)0xa9b = 0x0;
    *(uint8_t*)0xa9a = 0x0;
    *(uint8_t*)0xa99 = 0x0;
    *(uint8_t*)0xa98 = 0x0;
    *(uint8_t*)0xa97 = 0x0;
    *(uint8_t*)0xa96 = 0x0;
    *(uint8_t*)0xa95 = 0x0;
    *(uint8_t*)0xa94 = 0x0;
    *(uint8_t*)0xa93 = 0x0;
    *(uint8_t*)0xa92 = 0x0;
    *(uint8_t*)0xa91 = 0x0;
    *(uint128_t*)0xa90 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0xaaf = 0x0;
    *(uint8_t*)0xaae = 0x0;
    *(uint8_t*)0xaad = 0x0;
    *(uint8_t*)0xaac = 0x0;
    *(uint8_t*)0xaab = 0x0;
    *(uint8_t*)0xaaa = 0x0;
    *(uint8_t*)0xaa9 = 0x0;
    *(uint8_t*)0xaa8 = 0x0;
    *(uint8_t*)0xaa7 = 0x0;
    *(uint8_t*)0xaa6 = 0x0;
    *(uint8_t*)0xaa5 = 0x0;
    *(uint8_t*)0xaa4 = 0x0;
    *(uint8_t*)0xaa3 = 0x0;
    *(uint8_t*)0xaa2 = 0x0;
    *(uint8_t*)0xaa1 = 0x0;
    *(uint128_t*)0xaa0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0xabf = 0x0;
    *(uint8_t*)0xabe = 0x0;
    *(uint8_t*)0xabd = 0x0;
    *(uint8_t*)0xabc = 0x0;
    *(uint8_t*)0xabb = 0x0;
    *(uint8_t*)0xaba = 0x0;
    *(uint8_t*)0xab9 = 0x0;
    *(uint8_t*)0xab8 = 0x0;
    *(uint8_t*)0xab7 = 0x0;
    *(uint8_t*)0xab6 = 0x0;
    *(uint8_t*)0xab5 = 0x0;
    *(uint8_t*)0xab4 = 0x0;
    *(uint8_t*)0xab3 = 0x0;
    *(uint8_t*)0xab2 = 0x0;
    *(uint8_t*)0xab1 = 0x0;
    *(uint128_t*)0xab0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0xacf = 0x0;
    *(uint8_t*)0xace = 0x0;
    *(uint8_t*)0xacd = 0x0;
    *(uint8_t*)0xacc = 0x0;
    *(uint8_t*)0xacb = 0x0;
    *(uint8_t*)0xaca = 0x0;
    *(uint8_t*)0xac9 = 0x0;
    *(uint8_t*)0xac8 = 0x0;
    *(uint8_t*)0xac7 = 0x0;
    *(uint8_t*)0xac6 = 0x0;
    *(uint8_t*)0xac5 = 0x0;
    *(uint8_t*)0xac4 = 0x0;
    *(uint8_t*)0xac3 = 0x0;
    *(uint8_t*)0xac2 = 0x0;
    *(uint8_t*)0xac1 = 0x0;
    *(uint128_t*)0xac0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0xadf = 0x0;
    *(uint8_t*)0xade = 0x0;
    *(uint8_t*)0xadd = 0x0;
    *(uint8_t*)0xadc = 0x0;
    *(uint8_t*)0xadb = 0x0;
    *(uint8_t*)0xada = 0x0;
    *(uint8_t*)0xad9 = 0x0;
    *(uint8_t*)0xad8 = 0x0;
    *(uint8_t*)0xad7 = 0x0;
    *(uint8_t*)0xad6 = 0x0;
    *(uint8_t*)0xad5 = 0x0;
    *(uint8_t*)0xad4 = 0x0;
    *(uint8_t*)0xad3 = 0x0;
    *(uint8_t*)0xad2 = 0x0;
    *(uint8_t*)0xad1 = 0x0;
    *(uint128_t*)0xad0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0xaef = 0x0;
    *(uint8_t*)0xaee = 0x0;
    *(uint8_t*)0xaed = 0x0;
    *(uint8_t*)0xaec = 0x0;
    *(uint8_t*)0xaeb = 0x0;
    *(uint8_t*)0xaea = 0x0;
    *(uint8_t*)0xae9 = 0x0;
    *(uint8_t*)0xae8 = 0x0;
    *(uint8_t*)0xae7 = 0x0;
    *(uint8_t*)0xae6 = 0x0;
    *(uint8_t*)0xae5 = 0x0;
    *(uint8_t*)0xae4 = 0x0;
    *(uint8_t*)0xae3 = 0x0;
    *(uint8_t*)0xae2 = 0x0;
    *(uint8_t*)0xae1 = 0x0;
    *(uint128_t*)0xae0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0xaff = 0x0;
    *(uint8_t*)0xafe = 0x0;
    *(uint8_t*)0xafd = 0x0;
    *(uint8_t*)0xafc = 0x0;
    *(uint8_t*)0xafb = 0x0;
    *(uint8_t*)0xafa = 0x0;
    *(uint8_t*)0xaf9 = 0x0;
    *(uint8_t*)0xaf8 = 0x0;
    *(uint8_t*)0xaf7 = 0x0;
    *(uint8_t*)0xaf6 = 0x0;
    *(uint8_t*)0xaf5 = 0x0;
    *(uint8_t*)0xaf4 = 0x0;
    *(uint8_t*)0xaf3 = 0x0;
    *(uint8_t*)0xaf2 = 0x0;
    *(uint8_t*)0xaf1 = 0x0;
    *(uint128_t*)0xaf0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0xb0f = 0x0;
    *(uint8_t*)0xb0e = 0x0;
    *(uint8_t*)0xb0d = 0x0;
    *(uint8_t*)0xb0c = 0x0;
    *(uint8_t*)0xb0b = 0x0;
    *(uint8_t*)0xb0a = 0x0;
    *(uint8_t*)0xb09 = 0x0;
    *(uint8_t*)0xb08 = 0x0;
    *(uint8_t*)0xb07 = 0x0;
    *(uint8_t*)0xb06 = 0x0;
    *(uint8_t*)0xb05 = 0x0;
    *(uint8_t*)0xb04 = 0x0;
    *(uint8_t*)0xb03 = 0x0;
    *(uint8_t*)0xb02 = 0x0;
    *(uint8_t*)0xb01 = 0x0;
    *(uint128_t*)0xb00 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x470;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0xb1f = 0x0;
    *(uint8_t*)0xb1e = 0x0;
    *(uint8_t*)0xb1d = 0x0;
    *(uint8_t*)0xb1c = 0x0;
    *(uint8_t*)0xb1b = 0x0;
    *(uint8_t*)0xb1a = 0x0;
    *(uint8_t*)0xb19 = 0x0;
    *(uint8_t*)0xb18 = 0x0;
    *(uint8_t*)0xb17 = 0x0;
    *(uint8_t*)0xb16 = 0x0;
    *(uint8_t*)0xb15 = 0x0;
    *(uint8_t*)0xb14 = 0x0;
    *(uint8_t*)0xb13 = 0x0;
    *(uint8_t*)0xb12 = 0x0;
    *(uint8_t*)0xb11 = 0x0;
    *(uint128_t*)0xb10 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0xb2f = 0x0;
    *(uint8_t*)0xb2e = 0x0;
    *(uint8_t*)0xb2d = 0x0;
    *(uint8_t*)0xb2c = 0x0;
    *(uint8_t*)0xb2b = 0x0;
    *(uint8_t*)0xb2a = 0x0;
    *(uint8_t*)0xb29 = 0x0;
    *(uint8_t*)0xb28 = 0x0;
    *(uint8_t*)0xb27 = 0x0;
    *(uint8_t*)0xb26 = 0x0;
    *(uint8_t*)0xb25 = 0x0;
    *(uint8_t*)0xb24 = 0x0;
    *(uint8_t*)0xb23 = 0x0;
    *(uint8_t*)0xb22 = 0x0;
    *(uint8_t*)0xb21 = 0x0;
    *(uint128_t*)0xb20 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0xb3f = 0x0;
    *(uint8_t*)0xb3e = 0x0;
    *(uint8_t*)0xb3d = 0x0;
    *(uint8_t*)0xb3c = 0x0;
    *(uint8_t*)0xb3b = 0x0;
    *(uint8_t*)0xb3a = 0x0;
    *(uint8_t*)0xb39 = 0x0;
    *(uint8_t*)0xb38 = 0x0;
    *(uint8_t*)0xb37 = 0x0;
    *(uint8_t*)0xb36 = 0x0;
    *(uint8_t*)0xb35 = 0x0;
    *(uint8_t*)0xb34 = 0x0;
    *(uint8_t*)0xb33 = 0x0;
    *(uint8_t*)0xb32 = 0x0;
    *(uint8_t*)0xb31 = 0x0;
    *(uint128_t*)0xb30 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0xb4f = 0x0;
    *(uint8_t*)0xb4e = 0x0;
    *(uint8_t*)0xb4d = 0x0;
    *(uint8_t*)0xb4c = 0x0;
    *(uint8_t*)0xb4b = 0x0;
    *(uint8_t*)0xb4a = 0x0;
    *(uint8_t*)0xb49 = 0x0;
    *(uint8_t*)0xb48 = 0x0;
    *(uint8_t*)0xb47 = 0x0;
    *(uint8_t*)0xb46 = 0x0;
    *(uint8_t*)0xb45 = 0x0;
    *(uint8_t*)0xb44 = 0x0;
    *(uint8_t*)0xb43 = 0x0;
    *(uint8_t*)0xb42 = 0x0;
    *(uint8_t*)0xb41 = 0x0;
    *(uint128_t*)0xb40 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0xb5f = 0x0;
    *(uint8_t*)0xb5e = 0x0;
    *(uint8_t*)0xb5d = 0x0;
    *(uint8_t*)0xb5c = 0x0;
    *(uint8_t*)0xb5b = 0x0;
    *(uint8_t*)0xb5a = 0x0;
    *(uint8_t*)0xb59 = 0x0;
    *(uint8_t*)0xb58 = 0x0;
    *(uint8_t*)0xb57 = 0x0;
    *(uint8_t*)0xb56 = 0x0;
    *(uint8_t*)0xb55 = 0x0;
    *(uint8_t*)0xb54 = 0x0;
    *(uint8_t*)0xb53 = 0x0;
    *(uint8_t*)0xb52 = 0x0;
    *(uint8_t*)0xb51 = 0x0;
    *(uint128_t*)0xb50 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0xb6f = 0x0;
    *(uint8_t*)0xb6e = 0x0;
    *(uint8_t*)0xb6d = 0x0;
    *(uint8_t*)0xb6c = 0x0;
    *(uint8_t*)0xb6b = 0x0;
    *(uint8_t*)0xb6a = 0x0;
    *(uint8_t*)0xb69 = 0x0;
    *(uint8_t*)0xb68 = 0x0;
    *(uint8_t*)0xb67 = 0x0;
    *(uint8_t*)0xb66 = 0x0;
    *(uint8_t*)0xb65 = 0x0;
    *(uint8_t*)0xb64 = 0x0;
    *(uint8_t*)0xb63 = 0x0;
    *(uint8_t*)0xb62 = 0x0;
    *(uint8_t*)0xb61 = 0x0;
    *(uint128_t*)0xb60 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0xb7f = 0x0;
    *(uint8_t*)0xb7e = 0x0;
    *(uint8_t*)0xb7d = 0x0;
    *(uint8_t*)0xb7c = 0x0;
    *(uint8_t*)0xb7b = 0x0;
    *(uint8_t*)0xb7a = 0x0;
    *(uint8_t*)0xb79 = 0x0;
    *(uint8_t*)0xb78 = 0x0;
    *(uint8_t*)0xb77 = 0x0;
    *(uint8_t*)0xb76 = 0x0;
    *(uint8_t*)0xb75 = 0x0;
    *(uint8_t*)0xb74 = 0x0;
    *(uint8_t*)0xb73 = 0x0;
    *(uint8_t*)0xb72 = 0x0;
    *(uint8_t*)0xb71 = 0x0;
    *(uint128_t*)0xb70 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0xb8f = 0x0;
    *(uint8_t*)0xb8e = 0x0;
    *(uint8_t*)0xb8d = 0x0;
    *(uint8_t*)0xb8c = 0x0;
    *(uint8_t*)0xb8b = 0x0;
    *(uint8_t*)0xb8a = 0x0;
    *(uint8_t*)0xb89 = 0x0;
    *(uint8_t*)0xb88 = 0x0;
    *(uint8_t*)0xb87 = 0x0;
    *(uint8_t*)0xb86 = 0x0;
    *(uint8_t*)0xb85 = 0x0;
    *(uint8_t*)0xb84 = 0x0;
    *(uint8_t*)0xb83 = 0x0;
    *(uint8_t*)0xb82 = 0x0;
    *(uint8_t*)0xb81 = 0x0;
    *(uint128_t*)0xb80 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x3f0;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0xb9f = 0x0;
    *(uint8_t*)0xb9e = 0x0;
    *(uint8_t*)0xb9d = 0x0;
    *(uint8_t*)0xb9c = 0x0;
    *(uint8_t*)0xb9b = 0x0;
    *(uint8_t*)0xb9a = 0x0;
    *(uint8_t*)0xb99 = 0x0;
    *(uint8_t*)0xb98 = 0x0;
    *(uint8_t*)0xb97 = 0x0;
    *(uint8_t*)0xb96 = 0x0;
    *(uint8_t*)0xb95 = 0x0;
    *(uint8_t*)0xb94 = 0x0;
    *(uint8_t*)0xb93 = 0x0;
    *(uint8_t*)0xb92 = 0x0;
    *(uint8_t*)0xb91 = 0x0;
    *(uint128_t*)0xb90 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0xbaf = 0x0;
    *(uint8_t*)0xbae = 0x0;
    *(uint8_t*)0xbad = 0x0;
    *(uint8_t*)0xbac = 0x0;
    *(uint8_t*)0xbab = 0x0;
    *(uint8_t*)0xbaa = 0x0;
    *(uint8_t*)0xba9 = 0x0;
    *(uint8_t*)0xba8 = 0x0;
    *(uint8_t*)0xba7 = 0x0;
    *(uint8_t*)0xba6 = 0x0;
    *(uint8_t*)0xba5 = 0x0;
    *(uint8_t*)0xba4 = 0x0;
    *(uint8_t*)0xba3 = 0x0;
    *(uint8_t*)0xba2 = 0x0;
    *(uint8_t*)0xba1 = 0x0;
    *(uint128_t*)0xba0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0xbbf = 0x0;
    *(uint8_t*)0xbbe = 0x0;
    *(uint8_t*)0xbbd = 0x0;
    *(uint8_t*)0xbbc = 0x0;
    *(uint8_t*)0xbbb = 0x0;
    *(uint8_t*)0xbba = 0x0;
    *(uint8_t*)0xbb9 = 0x0;
    *(uint8_t*)0xbb8 = 0x0;
    *(uint8_t*)0xbb7 = 0x0;
    *(uint8_t*)0xbb6 = 0x0;
    *(uint8_t*)0xbb5 = 0x0;
    *(uint8_t*)0xbb4 = 0x0;
    *(uint8_t*)0xbb3 = 0x0;
    *(uint8_t*)0xbb2 = 0x0;
    *(uint8_t*)0xbb1 = 0x0;
    *(uint128_t*)0xbb0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0xbcf = 0x0;
    *(uint8_t*)0xbce = 0x0;
    *(uint8_t*)0xbcd = 0x0;
    *(uint8_t*)0xbcc = 0x0;
    *(uint8_t*)0xbcb = 0x0;
    *(uint8_t*)0xbca = 0x0;
    *(uint8_t*)0xbc9 = 0x0;
    *(uint8_t*)0xbc8 = 0x0;
    *(uint8_t*)0xbc7 = 0x0;
    *(uint8_t*)0xbc6 = 0x0;
    *(uint8_t*)0xbc5 = 0x0;
    *(uint8_t*)0xbc4 = 0x0;
    *(uint8_t*)0xbc3 = 0x0;
    *(uint8_t*)0xbc2 = 0x0;
    *(uint8_t*)0xbc1 = 0x0;
    *(uint128_t*)0xbc0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0xbdf = 0x0;
    *(uint8_t*)0xbde = 0x0;
    *(uint8_t*)0xbdd = 0x0;
    *(uint8_t*)0xbdc = 0x0;
    *(uint8_t*)0xbdb = 0x0;
    *(uint8_t*)0xbda = 0x0;
    *(uint8_t*)0xbd9 = 0x0;
    *(uint8_t*)0xbd8 = 0x0;
    *(uint8_t*)0xbd7 = 0x0;
    *(uint8_t*)0xbd6 = 0x0;
    *(uint8_t*)0xbd5 = 0x0;
    *(uint8_t*)0xbd4 = 0x0;
    *(uint8_t*)0xbd3 = 0x0;
    *(uint8_t*)0xbd2 = 0x0;
    *(uint8_t*)0xbd1 = 0x0;
    *(uint128_t*)0xbd0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0xbef = 0x0;
    *(uint8_t*)0xbee = 0x0;
    *(uint8_t*)0xbed = 0x0;
    *(uint8_t*)0xbec = 0x0;
    *(uint8_t*)0xbeb = 0x0;
    *(uint8_t*)0xbea = 0x0;
    *(uint8_t*)0xbe9 = 0x0;
    *(uint8_t*)0xbe8 = 0x0;
    *(uint8_t*)0xbe7 = 0x0;
    *(uint8_t*)0xbe6 = 0x0;
    *(uint8_t*)0xbe5 = 0x0;
    *(uint8_t*)0xbe4 = 0x0;
    *(uint8_t*)0xbe3 = 0x0;
    *(uint8_t*)0xbe2 = 0x0;
    *(uint8_t*)0xbe1 = 0x0;
    *(uint128_t*)0xbe0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0xbff = 0x0;
    *(uint8_t*)0xbfe = 0x0;
    *(uint8_t*)0xbfd = 0x0;
    *(uint8_t*)0xbfc = 0x0;
    *(uint8_t*)0xbfb = 0x0;
    *(uint8_t*)0xbfa = 0x0;
    *(uint8_t*)0xbf9 = 0x0;
    *(uint8_t*)0xbf8 = 0x0;
    *(uint8_t*)0xbf7 = 0x0;
    *(uint8_t*)0xbf6 = 0x0;
    *(uint8_t*)0xbf5 = 0x0;
    *(uint8_t*)0xbf4 = 0x0;
    *(uint8_t*)0xbf3 = 0x0;
    *(uint8_t*)0xbf2 = 0x0;
    *(uint8_t*)0xbf1 = 0x0;
    *(uint128_t*)0xbf0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0xc0f = 0x0;
    *(uint8_t*)0xc0e = 0x0;
    *(uint8_t*)0xc0d = 0x0;
    *(uint8_t*)0xc0c = 0x0;
    *(uint8_t*)0xc0b = 0x0;
    *(uint8_t*)0xc0a = 0x0;
    *(uint8_t*)0xc09 = 0x0;
    *(uint8_t*)0xc08 = 0x0;
    *(uint8_t*)0xc07 = 0x0;
    *(uint8_t*)0xc06 = 0x0;
    *(uint8_t*)0xc05 = 0x0;
    *(uint8_t*)0xc04 = 0x0;
    *(uint8_t*)0xc03 = 0x0;
    *(uint8_t*)0xc02 = 0x0;
    *(uint8_t*)0xc01 = 0x0;
    *(uint128_t*)0xc00 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x370;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0xc1f = 0x0;
    *(uint8_t*)0xc1e = 0x0;
    *(uint8_t*)0xc1d = 0x0;
    *(uint8_t*)0xc1c = 0x0;
    *(uint8_t*)0xc1b = 0x0;
    *(uint8_t*)0xc1a = 0x0;
    *(uint8_t*)0xc19 = 0x0;
    *(uint8_t*)0xc18 = 0x0;
    *(uint8_t*)0xc17 = 0x0;
    *(uint8_t*)0xc16 = 0x0;
    *(uint8_t*)0xc15 = 0x0;
    *(uint8_t*)0xc14 = 0x0;
    *(uint8_t*)0xc13 = 0x0;
    *(uint8_t*)0xc12 = 0x0;
    *(uint8_t*)0xc11 = 0x0;
    *(uint128_t*)0xc10 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0xc2f = 0x0;
    *(uint8_t*)0xc2e = 0x0;
    *(uint8_t*)0xc2d = 0x0;
    *(uint8_t*)0xc2c = 0x0;
    *(uint8_t*)0xc2b = 0x0;
    *(uint8_t*)0xc2a = 0x0;
    *(uint8_t*)0xc29 = 0x0;
    *(uint8_t*)0xc28 = 0x0;
    *(uint8_t*)0xc27 = 0x0;
    *(uint8_t*)0xc26 = 0x0;
    *(uint8_t*)0xc25 = 0x0;
    *(uint8_t*)0xc24 = 0x0;
    *(uint8_t*)0xc23 = 0x0;
    *(uint8_t*)0xc22 = 0x0;
    *(uint8_t*)0xc21 = 0x0;
    *(uint128_t*)0xc20 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0xc3f = 0x0;
    *(uint8_t*)0xc3e = 0x0;
    *(uint8_t*)0xc3d = 0x0;
    *(uint8_t*)0xc3c = 0x0;
    *(uint8_t*)0xc3b = 0x0;
    *(uint8_t*)0xc3a = 0x0;
    *(uint8_t*)0xc39 = 0x0;
    *(uint8_t*)0xc38 = 0x0;
    *(uint8_t*)0xc37 = 0x0;
    *(uint8_t*)0xc36 = 0x0;
    *(uint8_t*)0xc35 = 0x0;
    *(uint8_t*)0xc34 = 0x0;
    *(uint8_t*)0xc33 = 0x0;
    *(uint8_t*)0xc32 = 0x0;
    *(uint8_t*)0xc31 = 0x0;
    *(uint128_t*)0xc30 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0xc4f = 0x0;
    *(uint8_t*)0xc4e = 0x0;
    *(uint8_t*)0xc4d = 0x0;
    *(uint8_t*)0xc4c = 0x0;
    *(uint8_t*)0xc4b = 0x0;
    *(uint8_t*)0xc4a = 0x0;
    *(uint8_t*)0xc49 = 0x0;
    *(uint8_t*)0xc48 = 0x0;
    *(uint8_t*)0xc47 = 0x0;
    *(uint8_t*)0xc46 = 0x0;
    *(uint8_t*)0xc45 = 0x0;
    *(uint8_t*)0xc44 = 0x0;
    *(uint8_t*)0xc43 = 0x0;
    *(uint8_t*)0xc42 = 0x0;
    *(uint8_t*)0xc41 = 0x0;
    *(uint128_t*)0xc40 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0xc5f = 0x0;
    *(uint8_t*)0xc5e = 0x0;
    *(uint8_t*)0xc5d = 0x0;
    *(uint8_t*)0xc5c = 0x0;
    *(uint8_t*)0xc5b = 0x0;
    *(uint8_t*)0xc5a = 0x0;
    *(uint8_t*)0xc59 = 0x0;
    *(uint8_t*)0xc58 = 0x0;
    *(uint8_t*)0xc57 = 0x0;
    *(uint8_t*)0xc56 = 0x0;
    *(uint8_t*)0xc55 = 0x0;
    *(uint8_t*)0xc54 = 0x0;
    *(uint8_t*)0xc53 = 0x0;
    *(uint8_t*)0xc52 = 0x0;
    *(uint8_t*)0xc51 = 0x0;
    *(uint128_t*)0xc50 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0xc6f = 0x0;
    *(uint8_t*)0xc6e = 0x0;
    *(uint8_t*)0xc6d = 0x0;
    *(uint8_t*)0xc6c = 0x0;
    *(uint8_t*)0xc6b = 0x0;
    *(uint8_t*)0xc6a = 0x0;
    *(uint8_t*)0xc69 = 0x0;
    *(uint8_t*)0xc68 = 0x0;
    *(uint8_t*)0xc67 = 0x0;
    *(uint8_t*)0xc66 = 0x0;
    *(uint8_t*)0xc65 = 0x0;
    *(uint8_t*)0xc64 = 0x0;
    *(uint8_t*)0xc63 = 0x0;
    *(uint8_t*)0xc62 = 0x0;
    *(uint8_t*)0xc61 = 0x0;
    *(uint128_t*)0xc60 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0xc7f = 0x0;
    *(uint8_t*)0xc7e = 0x0;
    *(uint8_t*)0xc7d = 0x0;
    *(uint8_t*)0xc7c = 0x0;
    *(uint8_t*)0xc7b = 0x0;
    *(uint8_t*)0xc7a = 0x0;
    *(uint8_t*)0xc79 = 0x0;
    *(uint8_t*)0xc78 = 0x0;
    *(uint8_t*)0xc77 = 0x0;
    *(uint8_t*)0xc76 = 0x0;
    *(uint8_t*)0xc75 = 0x0;
    *(uint8_t*)0xc74 = 0x0;
    *(uint8_t*)0xc73 = 0x0;
    *(uint8_t*)0xc72 = 0x0;
    *(uint8_t*)0xc71 = 0x0;
    *(uint128_t*)0xc70 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0xc8f = 0x0;
    *(uint8_t*)0xc8e = 0x0;
    *(uint8_t*)0xc8d = 0x0;
    *(uint8_t*)0xc8c = 0x0;
    *(uint8_t*)0xc8b = 0x0;
    *(uint8_t*)0xc8a = 0x0;
    *(uint8_t*)0xc89 = 0x0;
    *(uint8_t*)0xc88 = 0x0;
    *(uint8_t*)0xc87 = 0x0;
    *(uint8_t*)0xc86 = 0x0;
    *(uint8_t*)0xc85 = 0x0;
    *(uint8_t*)0xc84 = 0x0;
    *(uint8_t*)0xc83 = 0x0;
    *(uint8_t*)0xc82 = 0x0;
    *(uint8_t*)0xc81 = 0x0;
    *(uint128_t*)0xc80 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x2f0;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0xc9f = 0x0;
    *(uint8_t*)0xc9e = 0x0;
    *(uint8_t*)0xc9d = 0x0;
    *(uint8_t*)0xc9c = 0x0;
    *(uint8_t*)0xc9b = 0x0;
    *(uint8_t*)0xc9a = 0x0;
    *(uint8_t*)0xc99 = 0x0;
    *(uint8_t*)0xc98 = 0x0;
    *(uint8_t*)0xc97 = 0x0;
    *(uint8_t*)0xc96 = 0x0;
    *(uint8_t*)0xc95 = 0x0;
    *(uint8_t*)0xc94 = 0x0;
    *(uint8_t*)0xc93 = 0x0;
    *(uint8_t*)0xc92 = 0x0;
    *(uint8_t*)0xc91 = 0x0;
    *(uint128_t*)0xc90 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0xcaf = 0x0;
    *(uint8_t*)0xcae = 0x0;
    *(uint8_t*)0xcad = 0x0;
    *(uint8_t*)0xcac = 0x0;
    *(uint8_t*)0xcab = 0x0;
    *(uint8_t*)0xcaa = 0x0;
    *(uint8_t*)0xca9 = 0x0;
    *(uint8_t*)0xca8 = 0x0;
    *(uint8_t*)0xca7 = 0x0;
    *(uint8_t*)0xca6 = 0x0;
    *(uint8_t*)0xca5 = 0x0;
    *(uint8_t*)0xca4 = 0x0;
    *(uint8_t*)0xca3 = 0x0;
    *(uint8_t*)0xca2 = 0x0;
    *(uint8_t*)0xca1 = 0x0;
    *(uint128_t*)0xca0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0xcbf = 0x0;
    *(uint8_t*)0xcbe = 0x0;
    *(uint8_t*)0xcbd = 0x0;
    *(uint8_t*)0xcbc = 0x0;
    *(uint8_t*)0xcbb = 0x0;
    *(uint8_t*)0xcba = 0x0;
    *(uint8_t*)0xcb9 = 0x0;
    *(uint8_t*)0xcb8 = 0x0;
    *(uint8_t*)0xcb7 = 0x0;
    *(uint8_t*)0xcb6 = 0x0;
    *(uint8_t*)0xcb5 = 0x0;
    *(uint8_t*)0xcb4 = 0x0;
    *(uint8_t*)0xcb3 = 0x0;
    *(uint8_t*)0xcb2 = 0x0;
    *(uint8_t*)0xcb1 = 0x0;
    *(uint128_t*)0xcb0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0xccf = 0x0;
    *(uint8_t*)0xcce = 0x0;
    *(uint8_t*)0xccd = 0x0;
    *(uint8_t*)0xccc = 0x0;
    *(uint8_t*)0xccb = 0x0;
    *(uint8_t*)0xcca = 0x0;
    *(uint8_t*)0xcc9 = 0x0;
    *(uint8_t*)0xcc8 = 0x0;
    *(uint8_t*)0xcc7 = 0x0;
    *(uint8_t*)0xcc6 = 0x0;
    *(uint8_t*)0xcc5 = 0x0;
    *(uint8_t*)0xcc4 = 0x0;
    *(uint8_t*)0xcc3 = 0x0;
    *(uint8_t*)0xcc2 = 0x0;
    *(uint8_t*)0xcc1 = 0x0;
    *(uint128_t*)0xcc0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0xcdf = 0x0;
    *(uint8_t*)0xcde = 0x0;
    *(uint8_t*)0xcdd = 0x0;
    *(uint8_t*)0xcdc = 0x0;
    *(uint8_t*)0xcdb = 0x0;
    *(uint8_t*)0xcda = 0x0;
    *(uint8_t*)0xcd9 = 0x0;
    *(uint8_t*)0xcd8 = 0x0;
    *(uint8_t*)0xcd7 = 0x0;
    *(uint8_t*)0xcd6 = 0x0;
    *(uint8_t*)0xcd5 = 0x0;
    *(uint8_t*)0xcd4 = 0x0;
    *(uint8_t*)0xcd3 = 0x0;
    *(uint8_t*)0xcd2 = 0x0;
    *(uint8_t*)0xcd1 = 0x0;
    *(uint128_t*)0xcd0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0xcef = 0x0;
    *(uint8_t*)0xcee = 0x0;
    *(uint8_t*)0xced = 0x0;
    *(uint8_t*)0xcec = 0x0;
    *(uint8_t*)0xceb = 0x0;
    *(uint8_t*)0xcea = 0x0;
    *(uint8_t*)0xce9 = 0x0;
    *(uint8_t*)0xce8 = 0x0;
    *(uint8_t*)0xce7 = 0x0;
    *(uint8_t*)0xce6 = 0x0;
    *(uint8_t*)0xce5 = 0x0;
    *(uint8_t*)0xce4 = 0x0;
    *(uint8_t*)0xce3 = 0x0;
    *(uint8_t*)0xce2 = 0x0;
    *(uint8_t*)0xce1 = 0x0;
    *(uint128_t*)0xce0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0xcff = 0x0;
    *(uint8_t*)0xcfe = 0x0;
    *(uint8_t*)0xcfd = 0x0;
    *(uint8_t*)0xcfc = 0x0;
    *(uint8_t*)0xcfb = 0x0;
    *(uint8_t*)0xcfa = 0x0;
    *(uint8_t*)0xcf9 = 0x0;
    *(uint8_t*)0xcf8 = 0x0;
    *(uint8_t*)0xcf7 = 0x0;
    *(uint8_t*)0xcf6 = 0x0;
    *(uint8_t*)0xcf5 = 0x0;
    *(uint8_t*)0xcf4 = 0x0;
    *(uint8_t*)0xcf3 = 0x0;
    *(uint8_t*)0xcf2 = 0x0;
    *(uint8_t*)0xcf1 = 0x0;
    *(uint128_t*)0xcf0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0xd0f = 0x0;
    *(uint8_t*)0xd0e = 0x0;
    *(uint8_t*)0xd0d = 0x0;
    *(uint8_t*)0xd0c = 0x0;
    *(uint8_t*)0xd0b = 0x0;
    *(uint8_t*)0xd0a = 0x0;
    *(uint8_t*)0xd09 = 0x0;
    *(uint8_t*)0xd08 = 0x0;
    *(uint8_t*)0xd07 = 0x0;
    *(uint8_t*)0xd06 = 0x0;
    *(uint8_t*)0xd05 = 0x0;
    *(uint8_t*)0xd04 = 0x0;
    *(uint8_t*)0xd03 = 0x0;
    *(uint8_t*)0xd02 = 0x0;
    *(uint8_t*)0xd01 = 0x0;
    *(uint128_t*)0xd00 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x270;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0xd1f = 0x0;
    *(uint8_t*)0xd1e = 0x0;
    *(uint8_t*)0xd1d = 0x0;
    *(uint8_t*)0xd1c = 0x0;
    *(uint8_t*)0xd1b = 0x0;
    *(uint8_t*)0xd1a = 0x0;
    *(uint8_t*)0xd19 = 0x0;
    *(uint8_t*)0xd18 = 0x0;
    *(uint8_t*)0xd17 = 0x0;
    *(uint8_t*)0xd16 = 0x0;
    *(uint8_t*)0xd15 = 0x0;
    *(uint8_t*)0xd14 = 0x0;
    *(uint8_t*)0xd13 = 0x0;
    *(uint8_t*)0xd12 = 0x0;
    *(uint8_t*)0xd11 = 0x0;
    *(uint128_t*)0xd10 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0xd2f = 0x0;
    *(uint8_t*)0xd2e = 0x0;
    *(uint8_t*)0xd2d = 0x0;
    *(uint8_t*)0xd2c = 0x0;
    *(uint8_t*)0xd2b = 0x0;
    *(uint8_t*)0xd2a = 0x0;
    *(uint8_t*)0xd29 = 0x0;
    *(uint8_t*)0xd28 = 0x0;
    *(uint8_t*)0xd27 = 0x0;
    *(uint8_t*)0xd26 = 0x0;
    *(uint8_t*)0xd25 = 0x0;
    *(uint8_t*)0xd24 = 0x0;
    *(uint8_t*)0xd23 = 0x0;
    *(uint8_t*)0xd22 = 0x0;
    *(uint8_t*)0xd21 = 0x0;
    *(uint128_t*)0xd20 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0xd3f = 0x0;
    *(uint8_t*)0xd3e = 0x0;
    *(uint8_t*)0xd3d = 0x0;
    *(uint8_t*)0xd3c = 0x0;
    *(uint8_t*)0xd3b = 0x0;
    *(uint8_t*)0xd3a = 0x0;
    *(uint8_t*)0xd39 = 0x0;
    *(uint8_t*)0xd38 = 0x0;
    *(uint8_t*)0xd37 = 0x0;
    *(uint8_t*)0xd36 = 0x0;
    *(uint8_t*)0xd35 = 0x0;
    *(uint8_t*)0xd34 = 0x0;
    *(uint8_t*)0xd33 = 0x0;
    *(uint8_t*)0xd32 = 0x0;
    *(uint8_t*)0xd31 = 0x0;
    *(uint128_t*)0xd30 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0xd4f = 0x0;
    *(uint8_t*)0xd4e = 0x0;
    *(uint8_t*)0xd4d = 0x0;
    *(uint8_t*)0xd4c = 0x0;
    *(uint8_t*)0xd4b = 0x0;
    *(uint8_t*)0xd4a = 0x0;
    *(uint8_t*)0xd49 = 0x0;
    *(uint8_t*)0xd48 = 0x0;
    *(uint8_t*)0xd47 = 0x0;
    *(uint8_t*)0xd46 = 0x0;
    *(uint8_t*)0xd45 = 0x0;
    *(uint8_t*)0xd44 = 0x0;
    *(uint8_t*)0xd43 = 0x0;
    *(uint8_t*)0xd42 = 0x0;
    *(uint8_t*)0xd41 = 0x0;
    *(uint128_t*)0xd40 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0xd5f = 0x0;
    *(uint8_t*)0xd5e = 0x0;
    *(uint8_t*)0xd5d = 0x0;
    *(uint8_t*)0xd5c = 0x0;
    *(uint8_t*)0xd5b = 0x0;
    *(uint8_t*)0xd5a = 0x0;
    *(uint8_t*)0xd59 = 0x0;
    *(uint8_t*)0xd58 = 0x0;
    *(uint8_t*)0xd57 = 0x0;
    *(uint8_t*)0xd56 = 0x0;
    *(uint8_t*)0xd55 = 0x0;
    *(uint8_t*)0xd54 = 0x0;
    *(uint8_t*)0xd53 = 0x0;
    *(uint8_t*)0xd52 = 0x0;
    *(uint8_t*)0xd51 = 0x0;
    *(uint128_t*)0xd50 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0xd6f = 0x0;
    *(uint8_t*)0xd6e = 0x0;
    *(uint8_t*)0xd6d = 0x0;
    *(uint8_t*)0xd6c = 0x0;
    *(uint8_t*)0xd6b = 0x0;
    *(uint8_t*)0xd6a = 0x0;
    *(uint8_t*)0xd69 = 0x0;
    *(uint8_t*)0xd68 = 0x0;
    *(uint8_t*)0xd67 = 0x0;
    *(uint8_t*)0xd66 = 0x0;
    *(uint8_t*)0xd65 = 0x0;
    *(uint8_t*)0xd64 = 0x0;
    *(uint8_t*)0xd63 = 0x0;
    *(uint8_t*)0xd62 = 0x0;
    *(uint8_t*)0xd61 = 0x0;
    *(uint128_t*)0xd60 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0xd7f = 0x0;
    *(uint8_t*)0xd7e = 0x0;
    *(uint8_t*)0xd7d = 0x0;
    *(uint8_t*)0xd7c = 0x0;
    *(uint8_t*)0xd7b = 0x0;
    *(uint8_t*)0xd7a = 0x0;
    *(uint8_t*)0xd79 = 0x0;
    *(uint8_t*)0xd78 = 0x0;
    *(uint8_t*)0xd77 = 0x0;
    *(uint8_t*)0xd76 = 0x0;
    *(uint8_t*)0xd75 = 0x0;
    *(uint8_t*)0xd74 = 0x0;
    *(uint8_t*)0xd73 = 0x0;
    *(uint8_t*)0xd72 = 0x0;
    *(uint8_t*)0xd71 = 0x0;
    *(uint128_t*)0xd70 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0xd8f = 0x0;
    *(uint8_t*)0xd8e = 0x0;
    *(uint8_t*)0xd8d = 0x0;
    *(uint8_t*)0xd8c = 0x0;
    *(uint8_t*)0xd8b = 0x0;
    *(uint8_t*)0xd8a = 0x0;
    *(uint8_t*)0xd89 = 0x0;
    *(uint8_t*)0xd88 = 0x0;
    *(uint8_t*)0xd87 = 0x0;
    *(uint8_t*)0xd86 = 0x0;
    *(uint8_t*)0xd85 = 0x0;
    *(uint8_t*)0xd84 = 0x0;
    *(uint8_t*)0xd83 = 0x0;
    *(uint8_t*)0xd82 = 0x0;
    *(uint8_t*)0xd81 = 0x0;
    *(uint128_t*)0xd80 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x1f0;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0xd9f = 0x0;
    *(uint8_t*)0xd9e = 0x0;
    *(uint8_t*)0xd9d = 0x0;
    *(uint8_t*)0xd9c = 0x0;
    *(uint8_t*)0xd9b = 0x0;
    *(uint8_t*)0xd9a = 0x0;
    *(uint8_t*)0xd99 = 0x0;
    *(uint8_t*)0xd98 = 0x0;
    *(uint8_t*)0xd97 = 0x0;
    *(uint8_t*)0xd96 = 0x0;
    *(uint8_t*)0xd95 = 0x0;
    *(uint8_t*)0xd94 = 0x0;
    *(uint8_t*)0xd93 = 0x0;
    *(uint8_t*)0xd92 = 0x0;
    *(uint8_t*)0xd91 = 0x0;
    *(uint128_t*)0xd90 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0xdaf = 0x0;
    *(uint8_t*)0xdae = 0x0;
    *(uint8_t*)0xdad = 0x0;
    *(uint8_t*)0xdac = 0x0;
    *(uint8_t*)0xdab = 0x0;
    *(uint8_t*)0xdaa = 0x0;
    *(uint8_t*)0xda9 = 0x0;
    *(uint8_t*)0xda8 = 0x0;
    *(uint8_t*)0xda7 = 0x0;
    *(uint8_t*)0xda6 = 0x0;
    *(uint8_t*)0xda5 = 0x0;
    *(uint8_t*)0xda4 = 0x0;
    *(uint8_t*)0xda3 = 0x0;
    *(uint8_t*)0xda2 = 0x0;
    *(uint8_t*)0xda1 = 0x0;
    *(uint128_t*)0xda0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0xdbf = 0x0;
    *(uint8_t*)0xdbe = 0x0;
    *(uint8_t*)0xdbd = 0x0;
    *(uint8_t*)0xdbc = 0x0;
    *(uint8_t*)0xdbb = 0x0;
    *(uint8_t*)0xdba = 0x0;
    *(uint8_t*)0xdb9 = 0x0;
    *(uint8_t*)0xdb8 = 0x0;
    *(uint8_t*)0xdb7 = 0x0;
    *(uint8_t*)0xdb6 = 0x0;
    *(uint8_t*)0xdb5 = 0x0;
    *(uint8_t*)0xdb4 = 0x0;
    *(uint8_t*)0xdb3 = 0x0;
    *(uint8_t*)0xdb2 = 0x0;
    *(uint8_t*)0xdb1 = 0x0;
    *(uint128_t*)0xdb0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0xdcf = 0x0;
    *(uint8_t*)0xdce = 0x0;
    *(uint8_t*)0xdcd = 0x0;
    *(uint8_t*)0xdcc = 0x0;
    *(uint8_t*)0xdcb = 0x0;
    *(uint8_t*)0xdca = 0x0;
    *(uint8_t*)0xdc9 = 0x0;
    *(uint8_t*)0xdc8 = 0x0;
    *(uint8_t*)0xdc7 = 0x0;
    *(uint8_t*)0xdc6 = 0x0;
    *(uint8_t*)0xdc5 = 0x0;
    *(uint8_t*)0xdc4 = 0x0;
    *(uint8_t*)0xdc3 = 0x0;
    *(uint8_t*)0xdc2 = 0x0;
    *(uint8_t*)0xdc1 = 0x0;
    *(uint128_t*)0xdc0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0xddf = 0x0;
    *(uint8_t*)0xdde = 0x0;
    *(uint8_t*)0xddd = 0x0;
    *(uint8_t*)0xddc = 0x0;
    *(uint8_t*)0xddb = 0x0;
    *(uint8_t*)0xdda = 0x0;
    *(uint8_t*)0xdd9 = 0x0;
    *(uint8_t*)0xdd8 = 0x0;
    *(uint8_t*)0xdd7 = 0x0;
    *(uint8_t*)0xdd6 = 0x0;
    *(uint8_t*)0xdd5 = 0x0;
    *(uint8_t*)0xdd4 = 0x0;
    *(uint8_t*)0xdd3 = 0x0;
    *(uint8_t*)0xdd2 = 0x0;
    *(uint8_t*)0xdd1 = 0x0;
    *(uint128_t*)0xdd0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0xdef = 0x0;
    *(uint8_t*)0xdee = 0x0;
    *(uint8_t*)0xded = 0x0;
    *(uint8_t*)0xdec = 0x0;
    *(uint8_t*)0xdeb = 0x0;
    *(uint8_t*)0xdea = 0x0;
    *(uint8_t*)0xde9 = 0x0;
    *(uint8_t*)0xde8 = 0x0;
    *(uint8_t*)0xde7 = 0x0;
    *(uint8_t*)0xde6 = 0x0;
    *(uint8_t*)0xde5 = 0x0;
    *(uint8_t*)0xde4 = 0x0;
    *(uint8_t*)0xde3 = 0x0;
    *(uint8_t*)0xde2 = 0x0;
    *(uint8_t*)0xde1 = 0x0;
    *(uint128_t*)0xde0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0xdff = 0x0;
    *(uint8_t*)0xdfe = 0x0;
    *(uint8_t*)0xdfd = 0x0;
    *(uint8_t*)0xdfc = 0x0;
    *(uint8_t*)0xdfb = 0x0;
    *(uint8_t*)0xdfa = 0x0;
    *(uint8_t*)0xdf9 = 0x0;
    *(uint8_t*)0xdf8 = 0x0;
    *(uint8_t*)0xdf7 = 0x0;
    *(uint8_t*)0xdf6 = 0x0;
    *(uint8_t*)0xdf5 = 0x0;
    *(uint8_t*)0xdf4 = 0x0;
    *(uint8_t*)0xdf3 = 0x0;
    *(uint8_t*)0xdf2 = 0x0;
    *(uint8_t*)0xdf1 = 0x0;
    *(uint128_t*)0xdf0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0xe0f = 0x0;
    *(uint8_t*)0xe0e = 0x0;
    *(uint8_t*)0xe0d = 0x0;
    *(uint8_t*)0xe0c = 0x0;
    *(uint8_t*)0xe0b = 0x0;
    *(uint8_t*)0xe0a = 0x0;
    *(uint8_t*)0xe09 = 0x0;
    *(uint8_t*)0xe08 = 0x0;
    *(uint8_t*)0xe07 = 0x0;
    *(uint8_t*)0xe06 = 0x0;
    *(uint8_t*)0xe05 = 0x0;
    *(uint8_t*)0xe04 = 0x0;
    *(uint8_t*)0xe03 = 0x0;
    *(uint8_t*)0xe02 = 0x0;
    *(uint8_t*)0xe01 = 0x0;
    *(uint128_t*)0xe00 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x170;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0xe1f = 0x0;
    *(uint8_t*)0xe1e = 0x0;
    *(uint8_t*)0xe1d = 0x0;
    *(uint8_t*)0xe1c = 0x0;
    *(uint8_t*)0xe1b = 0x0;
    *(uint8_t*)0xe1a = 0x0;
    *(uint8_t*)0xe19 = 0x0;
    *(uint8_t*)0xe18 = 0x0;
    *(uint8_t*)0xe17 = 0x0;
    *(uint8_t*)0xe16 = 0x0;
    *(uint8_t*)0xe15 = 0x0;
    *(uint8_t*)0xe14 = 0x0;
    *(uint8_t*)0xe13 = 0x0;
    *(uint8_t*)0xe12 = 0x0;
    *(uint8_t*)0xe11 = 0x0;
    *(uint128_t*)0xe10 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0xe2f = 0x0;
    *(uint8_t*)0xe2e = 0x0;
    *(uint8_t*)0xe2d = 0x0;
    *(uint8_t*)0xe2c = 0x0;
    *(uint8_t*)0xe2b = 0x0;
    *(uint8_t*)0xe2a = 0x0;
    *(uint8_t*)0xe29 = 0x0;
    *(uint8_t*)0xe28 = 0x0;
    *(uint8_t*)0xe27 = 0x0;
    *(uint8_t*)0xe26 = 0x0;
    *(uint8_t*)0xe25 = 0x0;
    *(uint8_t*)0xe24 = 0x0;
    *(uint8_t*)0xe23 = 0x0;
    *(uint8_t*)0xe22 = 0x0;
    *(uint8_t*)0xe21 = 0x0;
    *(uint128_t*)0xe20 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0xe3f = 0x0;
    *(uint8_t*)0xe3e = 0x0;
    *(uint8_t*)0xe3d = 0x0;
    *(uint8_t*)0xe3c = 0x0;
    *(uint8_t*)0xe3b = 0x0;
    *(uint8_t*)0xe3a = 0x0;
    *(uint8_t*)0xe39 = 0x0;
    *(uint8_t*)0xe38 = 0x0;
    *(uint8_t*)0xe37 = 0x0;
    *(uint8_t*)0xe36 = 0x0;
    *(uint8_t*)0xe35 = 0x0;
    *(uint8_t*)0xe34 = 0x0;
    *(uint8_t*)0xe33 = 0x0;
    *(uint8_t*)0xe32 = 0x0;
    *(uint8_t*)0xe31 = 0x0;
    *(uint128_t*)0xe30 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0xe4f = 0x0;
    *(uint8_t*)0xe4e = 0x0;
    *(uint8_t*)0xe4d = 0x0;
    *(uint8_t*)0xe4c = 0x0;
    *(uint8_t*)0xe4b = 0x0;
    *(uint8_t*)0xe4a = 0x0;
    *(uint8_t*)0xe49 = 0x0;
    *(uint8_t*)0xe48 = 0x0;
    *(uint8_t*)0xe47 = 0x0;
    *(uint8_t*)0xe46 = 0x0;
    *(uint8_t*)0xe45 = 0x0;
    *(uint8_t*)0xe44 = 0x0;
    *(uint8_t*)0xe43 = 0x0;
    *(uint8_t*)0xe42 = 0x0;
    *(uint8_t*)0xe41 = 0x0;
    *(uint128_t*)0xe40 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0xe5f = 0x0;
    *(uint8_t*)0xe5e = 0x0;
    *(uint8_t*)0xe5d = 0x0;
    *(uint8_t*)0xe5c = 0x0;
    *(uint8_t*)0xe5b = 0x0;
    *(uint8_t*)0xe5a = 0x0;
    *(uint8_t*)0xe59 = 0x0;
    *(uint8_t*)0xe58 = 0x0;
    *(uint8_t*)0xe57 = 0x0;
    *(uint8_t*)0xe56 = 0x0;
    *(uint8_t*)0xe55 = 0x0;
    *(uint8_t*)0xe54 = 0x0;
    *(uint8_t*)0xe53 = 0x0;
    *(uint8_t*)0xe52 = 0x0;
    *(uint8_t*)0xe51 = 0x0;
    *(uint128_t*)0xe50 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0xe6f = 0x0;
    *(uint8_t*)0xe6e = 0x0;
    *(uint8_t*)0xe6d = 0x0;
    *(uint8_t*)0xe6c = 0x0;
    *(uint8_t*)0xe6b = 0x0;
    *(uint8_t*)0xe6a = 0x0;
    *(uint8_t*)0xe69 = 0x0;
    *(uint8_t*)0xe68 = 0x0;
    *(uint8_t*)0xe67 = 0x0;
    *(uint8_t*)0xe66 = 0x0;
    *(uint8_t*)0xe65 = 0x0;
    *(uint8_t*)0xe64 = 0x0;
    *(uint8_t*)0xe63 = 0x0;
    *(uint8_t*)0xe62 = 0x0;
    *(uint8_t*)0xe61 = 0x0;
    *(uint128_t*)0xe60 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0xe7f = 0x0;
    *(uint8_t*)0xe7e = 0x0;
    *(uint8_t*)0xe7d = 0x0;
    *(uint8_t*)0xe7c = 0x0;
    *(uint8_t*)0xe7b = 0x0;
    *(uint8_t*)0xe7a = 0x0;
    *(uint8_t*)0xe79 = 0x0;
    *(uint8_t*)0xe78 = 0x0;
    *(uint8_t*)0xe77 = 0x0;
    *(uint8_t*)0xe76 = 0x0;
    *(uint8_t*)0xe75 = 0x0;
    *(uint8_t*)0xe74 = 0x0;
    *(uint8_t*)0xe73 = 0x0;
    *(uint8_t*)0xe72 = 0x0;
    *(uint8_t*)0xe71 = 0x0;
    *(uint128_t*)0xe70 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0xe8f = 0x0;
    *(uint8_t*)0xe8e = 0x0;
    *(uint8_t*)0xe8d = 0x0;
    *(uint8_t*)0xe8c = 0x0;
    *(uint8_t*)0xe8b = 0x0;
    *(uint8_t*)0xe8a = 0x0;
    *(uint8_t*)0xe89 = 0x0;
    *(uint8_t*)0xe88 = 0x0;
    *(uint8_t*)0xe87 = 0x0;
    *(uint8_t*)0xe86 = 0x0;
    *(uint8_t*)0xe85 = 0x0;
    *(uint8_t*)0xe84 = 0x0;
    *(uint8_t*)0xe83 = 0x0;
    *(uint8_t*)0xe82 = 0x0;
    *(uint8_t*)0xe81 = 0x0;
    *(uint128_t*)0xe80 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xf0;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0xe9f = 0x0;
    *(uint8_t*)0xe9e = 0x0;
    *(uint8_t*)0xe9d = 0x0;
    *(uint8_t*)0xe9c = 0x0;
    *(uint8_t*)0xe9b = 0x0;
    *(uint8_t*)0xe9a = 0x0;
    *(uint8_t*)0xe99 = 0x0;
    *(uint8_t*)0xe98 = 0x0;
    *(uint8_t*)0xe97 = 0x0;
    *(uint8_t*)0xe96 = 0x0;
    *(uint8_t*)0xe95 = 0x0;
    *(uint8_t*)0xe94 = 0x0;
    *(uint8_t*)0xe93 = 0x0;
    *(uint8_t*)0xe92 = 0x0;
    *(uint8_t*)0xe91 = 0x0;
    *(uint128_t*)0xe90 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0xeaf = 0x0;
    *(uint8_t*)0xeae = 0x0;
    *(uint8_t*)0xead = 0x0;
    *(uint8_t*)0xeac = 0x0;
    *(uint8_t*)0xeab = 0x0;
    *(uint8_t*)0xeaa = 0x0;
    *(uint8_t*)0xea9 = 0x0;
    *(uint8_t*)0xea8 = 0x0;
    *(uint8_t*)0xea7 = 0x0;
    *(uint8_t*)0xea6 = 0x0;
    *(uint8_t*)0xea5 = 0x0;
    *(uint8_t*)0xea4 = 0x0;
    *(uint8_t*)0xea3 = 0x0;
    *(uint8_t*)0xea2 = 0x0;
    *(uint8_t*)0xea1 = 0x0;
    *(uint128_t*)0xea0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0xebf = 0x0;
    *(uint8_t*)0xebe = 0x0;
    *(uint8_t*)0xebd = 0x0;
    *(uint8_t*)0xebc = 0x0;
    *(uint8_t*)0xebb = 0x0;
    *(uint8_t*)0xeba = 0x0;
    *(uint8_t*)0xeb9 = 0x0;
    *(uint8_t*)0xeb8 = 0x0;
    *(uint8_t*)0xeb7 = 0x0;
    *(uint8_t*)0xeb6 = 0x0;
    *(uint8_t*)0xeb5 = 0x0;
    *(uint8_t*)0xeb4 = 0x0;
    *(uint8_t*)0xeb3 = 0x0;
    *(uint8_t*)0xeb2 = 0x0;
    *(uint8_t*)0xeb1 = 0x0;
    *(uint128_t*)0xeb0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0xecf = 0x0;
    *(uint8_t*)0xece = 0x0;
    *(uint8_t*)0xecd = 0x0;
    *(uint8_t*)0xecc = 0x0;
    *(uint8_t*)0xecb = 0x0;
    *(uint8_t*)0xeca = 0x0;
    *(uint8_t*)0xec9 = 0x0;
    *(uint8_t*)0xec8 = 0x0;
    *(uint8_t*)0xec7 = 0x0;
    *(uint8_t*)0xec6 = 0x0;
    *(uint8_t*)0xec5 = 0x0;
    *(uint8_t*)0xec4 = 0x0;
    *(uint8_t*)0xec3 = 0x0;
    *(uint8_t*)0xec2 = 0x0;
    *(uint8_t*)0xec1 = 0x0;
    *(uint128_t*)0xec0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0xedf = 0x0;
    *(uint8_t*)0xede = 0x0;
    *(uint8_t*)0xedd = 0x0;
    *(uint8_t*)0xedc = 0x0;
    *(uint8_t*)0xedb = 0x0;
    *(uint8_t*)0xeda = 0x0;
    *(uint8_t*)0xed9 = 0x0;
    *(uint8_t*)0xed8 = 0x0;
    *(uint8_t*)0xed7 = 0x0;
    *(uint8_t*)0xed6 = 0x0;
    *(uint8_t*)0xed5 = 0x0;
    *(uint8_t*)0xed4 = 0x0;
    *(uint8_t*)0xed3 = 0x0;
    *(uint8_t*)0xed2 = 0x0;
    *(uint8_t*)0xed1 = 0x0;
    *(uint128_t*)0xed0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0xeef = 0x0;
    *(uint8_t*)0xeee = 0x0;
    *(uint8_t*)0xeed = 0x0;
    *(uint8_t*)0xeec = 0x0;
    *(uint8_t*)0xeeb = 0x0;
    *(uint8_t*)0xeea = 0x0;
    *(uint8_t*)0xee9 = 0x0;
    *(uint8_t*)0xee8 = 0x0;
    *(uint8_t*)0xee7 = 0x0;
    *(uint8_t*)0xee6 = 0x0;
    *(uint8_t*)0xee5 = 0x0;
    *(uint8_t*)0xee4 = 0x0;
    *(uint8_t*)0xee3 = 0x0;
    *(uint8_t*)0xee2 = 0x0;
    *(uint8_t*)0xee1 = 0x0;
    *(uint128_t*)0xee0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0xeff = 0x0;
    *(uint8_t*)0xefe = 0x0;
    *(uint8_t*)0xefd = 0x0;
    *(uint8_t*)0xefc = 0x0;
    *(uint8_t*)0xefb = 0x0;
    *(uint8_t*)0xefa = 0x0;
    *(uint8_t*)0xef9 = 0x0;
    *(uint8_t*)0xef8 = 0x0;
    *(uint8_t*)0xef7 = 0x0;
    *(uint8_t*)0xef6 = 0x0;
    *(uint8_t*)0xef5 = 0x0;
    *(uint8_t*)0xef4 = 0x0;
    *(uint8_t*)0xef3 = 0x0;
    *(uint8_t*)0xef2 = 0x0;
    *(uint8_t*)0xef1 = 0x0;
    *(uint128_t*)0xef0 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0xf0f = 0x0;
    *(uint8_t*)0xf0e = 0x0;
    *(uint8_t*)0xf0d = 0x0;
    *(uint8_t*)0xf0c = 0x0;
    *(uint8_t*)0xf0b = 0x0;
    *(uint8_t*)0xf0a = 0x0;
    *(uint8_t*)0xf09 = 0x0;
    *(uint8_t*)0xf08 = 0x0;
    *(uint8_t*)0xf07 = 0x0;
    *(uint8_t*)0xf06 = 0x0;
    *(uint8_t*)0xf05 = 0x0;
    *(uint8_t*)0xf04 = 0x0;
    *(uint8_t*)0xf03 = 0x0;
    *(uint8_t*)0xf02 = 0x0;
    *(uint8_t*)0xf01 = 0x0;
    *(uint128_t*)0xf00 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x70;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0xf1f = 0x0;
    *(uint8_t*)0xf1e = 0x0;
    *(uint8_t*)0xf1d = 0x0;
    *(uint8_t*)0xf1c = 0x0;
    *(uint8_t*)0xf1b = 0x0;
    *(uint8_t*)0xf1a = 0x0;
    *(uint8_t*)0xf19 = 0x0;
    *(uint8_t*)0xf18 = 0x0;
    *(uint8_t*)0xf17 = 0x0;
    *(uint8_t*)0xf16 = 0x0;
    *(uint8_t*)0xf15 = 0x0;
    *(uint8_t*)0xf14 = 0x0;
    *(uint8_t*)0xf13 = 0x0;
    *(uint8_t*)0xf12 = 0x0;
    *(uint8_t*)0xf11 = 0x0;
    *(uint128_t*)0xf10 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0xf2f = 0x0;
    *(uint8_t*)0xf2e = 0x0;
    *(uint8_t*)0xf2d = 0x0;
    *(uint8_t*)0xf2c = 0x0;
    *(uint8_t*)0xf2b = 0x0;
    *(uint8_t*)0xf2a = 0x0;
    *(uint8_t*)0xf29 = 0x0;
    *(uint8_t*)0xf28 = 0x0;
    *(uint8_t*)0xf27 = 0x0;
    *(uint8_t*)0xf26 = 0x0;
    *(uint8_t*)0xf25 = 0x0;
    *(uint8_t*)0xf24 = 0x0;
    *(uint8_t*)0xf23 = 0x0;
    *(uint8_t*)0xf22 = 0x0;
    *(uint8_t*)0xf21 = 0x0;
    *(uint128_t*)0xf20 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0xf3f = 0x0;
    *(uint8_t*)0xf3e = 0x0;
    *(uint8_t*)0xf3d = 0x0;
    *(uint8_t*)0xf3c = 0x0;
    *(uint8_t*)0xf3b = 0x0;
    *(uint8_t*)0xf3a = 0x0;
    *(uint8_t*)0xf39 = 0x0;
    *(uint8_t*)0xf38 = 0x0;
    *(uint8_t*)0xf37 = 0x0;
    *(uint8_t*)0xf36 = 0x0;
    *(uint8_t*)0xf35 = 0x0;
    *(uint8_t*)0xf34 = 0x0;
    *(uint8_t*)0xf33 = 0x0;
    *(uint8_t*)0xf32 = 0x0;
    *(uint8_t*)0xf31 = 0x0;
    *(uint128_t*)0xf30 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0xf4f = 0x0;
    *(uint8_t*)0xf4e = 0x0;
    *(uint8_t*)0xf4d = 0x0;
    *(uint8_t*)0xf4c = 0x0;
    *(uint8_t*)0xf4b = 0x0;
    *(uint8_t*)0xf4a = 0x0;
    *(uint8_t*)0xf49 = 0x0;
    *(uint8_t*)0xf48 = 0x0;
    *(uint8_t*)0xf47 = 0x0;
    *(uint8_t*)0xf46 = 0x0;
    *(uint8_t*)0xf45 = 0x0;
    *(uint8_t*)0xf44 = 0x0;
    *(uint8_t*)0xf43 = 0x0;
    *(uint8_t*)0xf42 = 0x0;
    *(uint8_t*)0xf41 = 0x0;
    *(uint128_t*)0xf40 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0xf5f = 0x0;
    *(uint8_t*)0xf5e = 0x0;
    *(uint8_t*)0xf5d = 0x0;
    *(uint8_t*)0xf5c = 0x0;
    *(uint8_t*)0xf5b = 0x0;
    *(uint8_t*)0xf5a = 0x0;
    *(uint8_t*)0xf59 = 0x0;
    *(uint8_t*)0xf58 = 0x0;
    *(uint8_t*)0xf57 = 0x0;
    *(uint8_t*)0xf56 = 0x0;
    *(uint8_t*)0xf55 = 0x0;
    *(uint8_t*)0xf54 = 0x0;
    *(uint8_t*)0xf53 = 0x0;
    *(uint8_t*)0xf52 = 0x0;
    *(uint8_t*)0xf51 = 0x0;
    *(uint128_t*)0xf50 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0xf6f = 0x0;
    *(uint8_t*)0xf6e = 0x0;
    *(uint8_t*)0xf6d = 0x0;
    *(uint8_t*)0xf6c = 0x0;
    *(uint8_t*)0xf6b = 0x0;
    *(uint8_t*)0xf6a = 0x0;
    *(uint8_t*)0xf69 = 0x0;
    *(uint8_t*)0xf68 = 0x0;
    *(uint8_t*)0xf67 = 0x0;
    *(uint8_t*)0xf66 = 0x0;
    *(uint8_t*)0xf65 = 0x0;
    *(uint8_t*)0xf64 = 0x0;
    *(uint8_t*)0xf63 = 0x0;
    *(uint8_t*)0xf62 = 0x0;
    *(uint8_t*)0xf61 = 0x0;
    *(uint128_t*)0xf60 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0xf7f = 0x0;
    *(uint8_t*)0xf7e = 0x0;
    *(uint8_t*)0xf7d = 0x0;
    *(uint8_t*)0xf7c = 0x0;
    *(uint8_t*)0xf7b = 0x0;
    *(uint8_t*)0xf7a = 0x0;
    *(uint8_t*)0xf79 = 0x0;
    *(uint8_t*)0xf78 = 0x0;
    *(uint8_t*)0xf77 = 0x0;
    *(uint8_t*)0xf76 = 0x0;
    *(uint8_t*)0xf75 = 0x0;
    *(uint8_t*)0xf74 = 0x0;
    *(uint8_t*)0xf73 = 0x0;
    *(uint8_t*)0xf72 = 0x0;
    *(uint8_t*)0xf71 = 0x0;
    *(uint128_t*)0xf70 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0xf8f = 0x0;
    *(uint8_t*)0xf8e = 0x0;
    *(uint8_t*)0xf8d = 0x0;
    *(uint8_t*)0xf8c = 0x0;
    *(uint8_t*)0xf8b = 0x0;
    *(uint8_t*)0xf8a = 0x0;
    *(uint8_t*)0xf89 = 0x0;
    *(uint8_t*)0xf88 = 0x0;
    *(uint8_t*)0xf87 = 0x0;
    *(uint8_t*)0xf86 = 0x0;
    *(uint8_t*)0xf85 = 0x0;
    *(uint8_t*)0xf84 = 0x0;
    *(uint8_t*)0xf83 = 0x0;
    *(uint8_t*)0xf82 = 0x0;
    *(uint8_t*)0xf81 = 0x0;
    *(uint128_t*)0xf80 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x180292922: movdqu xmmword ptr [rcx + r9 - 0x70], xmm0
    *(uint8_t*)0xf9f = 0x0;
    *(uint8_t*)0xf9e = 0x0;
    *(uint8_t*)0xf9d = 0x0;
    *(uint8_t*)0xf9c = 0x0;
    *(uint8_t*)0xf9b = 0x0;
    *(uint8_t*)0xf9a = 0x0;
    *(uint8_t*)0xf99 = 0x0;
    *(uint8_t*)0xf98 = 0x0;
    *(uint8_t*)0xf97 = 0x0;
    *(uint8_t*)0xf96 = 0x0;
    *(uint8_t*)0xf95 = 0x0;
    *(uint8_t*)0xf94 = 0x0;
    *(uint8_t*)0xf93 = 0x0;
    *(uint8_t*)0xf92 = 0x0;
    *(uint8_t*)0xf91 = 0x0;
    *(uint128_t*)0xf90 = 0x0;

    // 0x180292929: movdqu xmmword ptr [rcx + r9 - 0x60], xmm0
    *(uint8_t*)0xfaf = 0x0;
    *(uint8_t*)0xfae = 0x0;
    *(uint8_t*)0xfad = 0x0;
    *(uint8_t*)0xfac = 0x0;
    *(uint8_t*)0xfab = 0x0;
    *(uint8_t*)0xfaa = 0x0;
    *(uint8_t*)0xfa9 = 0x0;
    *(uint8_t*)0xfa8 = 0x0;
    *(uint8_t*)0xfa7 = 0x0;
    *(uint8_t*)0xfa6 = 0x0;
    *(uint8_t*)0xfa5 = 0x0;
    *(uint8_t*)0xfa4 = 0x0;
    *(uint8_t*)0xfa3 = 0x0;
    *(uint8_t*)0xfa2 = 0x0;
    *(uint8_t*)0xfa1 = 0x0;
    *(uint128_t*)0xfa0 = 0x0;

    // 0x180292930: movdqu xmmword ptr [rcx + r9 - 0x50], xmm0
    *(uint8_t*)0xfbf = 0x0;
    *(uint8_t*)0xfbe = 0x0;
    *(uint8_t*)0xfbd = 0x0;
    *(uint8_t*)0xfbc = 0x0;
    *(uint8_t*)0xfbb = 0x0;
    *(uint8_t*)0xfba = 0x0;
    *(uint8_t*)0xfb9 = 0x0;
    *(uint8_t*)0xfb8 = 0x0;
    *(uint8_t*)0xfb7 = 0x0;
    *(uint8_t*)0xfb6 = 0x0;
    *(uint8_t*)0xfb5 = 0x0;
    *(uint8_t*)0xfb4 = 0x0;
    *(uint8_t*)0xfb3 = 0x0;
    *(uint8_t*)0xfb2 = 0x0;
    *(uint8_t*)0xfb1 = 0x0;
    *(uint128_t*)0xfb0 = 0x0;

    // 0x180292937: movdqu xmmword ptr [rcx + r9 - 0x40], xmm0
    *(uint8_t*)0xfcf = 0x0;
    *(uint8_t*)0xfce = 0x0;
    *(uint8_t*)0xfcd = 0x0;
    *(uint8_t*)0xfcc = 0x0;
    *(uint8_t*)0xfcb = 0x0;
    *(uint8_t*)0xfca = 0x0;
    *(uint8_t*)0xfc9 = 0x0;
    *(uint8_t*)0xfc8 = 0x0;
    *(uint8_t*)0xfc7 = 0x0;
    *(uint8_t*)0xfc6 = 0x0;
    *(uint8_t*)0xfc5 = 0x0;
    *(uint8_t*)0xfc4 = 0x0;
    *(uint8_t*)0xfc3 = 0x0;
    *(uint8_t*)0xfc2 = 0x0;
    *(uint8_t*)0xfc1 = 0x0;
    *(uint128_t*)0xfc0 = 0x0;

    // 0x18029293e: movdqu xmmword ptr [rcx + r9 - 0x30], xmm0
    *(uint8_t*)0xfdf = 0x0;
    *(uint8_t*)0xfde = 0x0;
    *(uint8_t*)0xfdd = 0x0;
    *(uint8_t*)0xfdc = 0x0;
    *(uint8_t*)0xfdb = 0x0;
    *(uint8_t*)0xfda = 0x0;
    *(uint8_t*)0xfd9 = 0x0;
    *(uint8_t*)0xfd8 = 0x0;
    *(uint8_t*)0xfd7 = 0x0;
    *(uint8_t*)0xfd6 = 0x0;
    *(uint8_t*)0xfd5 = 0x0;
    *(uint8_t*)0xfd4 = 0x0;
    *(uint8_t*)0xfd3 = 0x0;
    *(uint8_t*)0xfd2 = 0x0;
    *(uint8_t*)0xfd1 = 0x0;
    *(uint128_t*)0xfd0 = 0x0;

    // 0x180292945: movdqu xmmword ptr [rcx + r9 - 0x20], xmm0
    *(uint8_t*)0xfef = 0x0;
    *(uint8_t*)0xfee = 0x0;
    *(uint8_t*)0xfed = 0x0;
    *(uint8_t*)0xfec = 0x0;
    *(uint8_t*)0xfeb = 0x0;
    *(uint8_t*)0xfea = 0x0;
    *(uint8_t*)0xfe9 = 0x0;
    *(uint8_t*)0xfe8 = 0x0;
    *(uint8_t*)0xfe7 = 0x0;
    *(uint8_t*)0xfe6 = 0x0;
    *(uint8_t*)0xfe5 = 0x0;
    *(uint8_t*)0xfe4 = 0x0;
    *(uint8_t*)0xfe3 = 0x0;
    *(uint8_t*)0xfe2 = 0x0;
    *(uint8_t*)0xfe1 = 0x0;
    *(uint128_t*)0xfe0 = 0x0;

    // 0x18029294c: movdqu xmmword ptr [rcx + r8 - 0x10], xmm0
    *(uint8_t*)0xfff = 0x0;
    *(uint8_t*)0xffe = 0x0;
    *(uint8_t*)0xffd = 0x0;
    *(uint8_t*)0xffc = 0x0;
    *(uint8_t*)0xffb = 0x0;
    *(uint8_t*)0xffa = 0x0;
    *(uint8_t*)0xff9 = 0x0;
    *(uint8_t*)0xff8 = 0x0;
    *(uint8_t*)0xff7 = 0x0;
    *(uint8_t*)0xff6 = 0x0;
    *(uint8_t*)0xff5 = 0x0;
    *(uint8_t*)0xff4 = 0x0;
    *(uint8_t*)0xff3 = 0x0;
    *(uint8_t*)0xff2 = 0x0;
    *(uint8_t*)0xff1 = 0x0;
    *(uint128_t*)0xff0 = 0x0;

    // 0x180292953: movdqu xmmword ptr [rax], xmm0
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x1803c1300: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x13;
    *(uint64_t*)0x7fff001fee38 = 0x1803c1305;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t587;
    *(uint8_t*)0x7fff001fee4e = t588;
    *(uint8_t*)0x7fff001fee4d = t589;
    *(uint8_t*)0x7fff001fee4c = t590;
    *(uint8_t*)0x7fff001fee4b = t591;
    *(uint8_t*)0x7fff001fee4a = t592;
    *(uint8_t*)0x7fff001fee49 = t593;
    *(uint64_t*)0x7fff001fee48 = v10023;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v10101;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v15925;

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
    *(uint64_t*)0x7fff001fee78 = v15676;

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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v15939;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t594;
    *(uint8_t*)0x7fff001fee26 = t595;
    *(uint8_t*)0x7fff001fee25 = t596;
    *(uint8_t*)0x7fff001fee24 = t597;
    *(uint8_t*)0x7fff001fee23 = t598;
    *(uint8_t*)0x7fff001fee22 = t599;
    *(uint8_t*)0x7fff001fee21 = t600;
    *(uint64_t*)0x7fff001fee20 = v10057;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v16050;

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
    *(uint64_t*)0x7fff001feeb8 = v15668;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v10180;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x80;
    *(uint8_t*)0x7fff001feeca = 0x29;
    *(uint8_t*)0x7fff001feec9 = 0x29;
    *(uint64_t*)0x7fff001feec8 = v15713;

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
    *(uint8_t*)0x7fff001feee7 = t601;
    *(uint8_t*)0x7fff001feee6 = t602;
    *(uint8_t*)0x7fff001feee5 = t603;
    *(uint8_t*)0x7fff001feee4 = t604;
    *(uint8_t*)0x7fff001feee3 = t605;
    *(uint8_t*)0x7fff001feee2 = t606;
    *(uint8_t*)0x7fff001feee1 = t607;
    *(uint64_t*)0x7fff001feee0 = v10045;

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
    *(uint8_t*)0x7fff001feeff = t608;
    *(uint8_t*)0x7fff001feefe = t609;
    *(uint8_t*)0x7fff001feefd = t610;
    *(uint8_t*)0x7fff001feefc = t611;
    *(uint8_t*)0x7fff001feefb = t612;
    *(uint8_t*)0x7fff001feefa = t613;
    *(uint8_t*)0x7fff001feef9 = t614;
    *(uint64_t*)0x7fff001feef8 = v10049;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v16066;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v16214;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v15695;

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
    *(uint8_t*)0x7fff001fef37 = t615;
    *(uint8_t*)0x7fff001fef36 = t616;
    *(uint8_t*)0x7fff001fef35 = t617;
    *(uint8_t*)0x7fff001fef34 = t618;
    *(uint8_t*)0x7fff001fef33 = t619;
    *(uint8_t*)0x7fff001fef32 = t620;
    *(uint8_t*)0x7fff001fef31 = t621;
    *(uint64_t*)0x7fff001fef30 = v16063;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v10059;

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
    *(uint8_t*)0x7fff001fef67 = t622;
    *(uint8_t*)0x7fff001fef66 = t623;
    *(uint8_t*)0x7fff001fef65 = t624;
    *(uint8_t*)0x7fff001fef64 = t625;
    *(uint8_t*)0x7fff001fef63 = t626;
    *(uint8_t*)0x7fff001fef62 = t627;
    *(uint8_t*)0x7fff001fef61 = t628;
    *(uint64_t*)0x7fff001fef60 = v10065;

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
    *(uint8_t*)0x7fff001fef7f = t629;
    *(uint8_t*)0x7fff001fef7e = t630;
    *(uint8_t*)0x7fff001fef7d = t631;
    *(uint8_t*)0x7fff001fef7c = t632;
    *(uint8_t*)0x7fff001fef7b = t633;
    *(uint8_t*)0x7fff001fef7a = t634;
    *(uint8_t*)0x7fff001fef79 = t635;
    *(uint64_t*)0x7fff001fef78 = v10069;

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
    *(uint64_t*)0x7fff001fefb0 = v16227;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t636;
    *(uint8_t*)0x7fff001fefbe = t637;
    *(uint8_t*)0x7fff001fefbd = t638;
    *(uint8_t*)0x7fff001fefbc = t639;
    *(uint8_t*)0x7fff001fefbb = t640;
    *(uint8_t*)0x7fff001fefba = t641;
    *(uint8_t*)0x7fff001fefb9 = t642;
    *(uint64_t*)0x7fff001fefb8 = v10079;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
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
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x80;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v10105;

    // 0x1803c130f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v16493;

    // 0x1816df10d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v16526;

    // 0x1816df11e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v16547;

    // 0x180a81e63: push rbp
    *(uint8_t*)0x7fff001fee37 = t636;
    *(uint8_t*)0x7fff001fee36 = t637;
    *(uint8_t*)0x7fff001fee35 = t638;
    *(uint8_t*)0x7fff001fee34 = t639;
    *(uint8_t*)0x7fff001fee33 = t640;
    *(uint8_t*)0x7fff001fee32 = t641;
    *(uint8_t*)0x7fff001fee31 = t642;
    *(uint64_t*)0x7fff001fee30 = v10079;

    // 0x180a81e72: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v16608;

    // 0x180a81e7b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v16621;

    // 0x180a81e84: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v16634;

    // 0x180a81ea4: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc1e6be2d12ea83ba;

    // 0x180a81eaa: mov dword ptr [rbp - 0x20], edx
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x180a81eb7: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe5b85554c64640c;

    // 0x180a81ecc: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc1e6be2d12ea83b9;

    // 0x180a81ee2: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v16649;

    // 0x180a81f06: mov eax, ebx
    *(bytes<0>*)<sym> = t643;

    // 0x180a81f26: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v16795;

    // 0x180a81f3d: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v16810;

    // 0x180a81f4b: mov qword ptr [rdi + rdx], rsi
    *(uint8_t*)0x7fff001fed57 = t644;
    *(uint8_t*)0x7fff001fed56 = t645;
    *(uint8_t*)0x7fff001fed55 = t646;
    *(uint8_t*)0x7fff001fed54 = t647;
    *(uint8_t*)0x7fff001fed53 = t648;
    *(uint8_t*)0x7fff001fed52 = t649;
    *(uint8_t*)0x7fff001fed51 = t650;
    *(uint64_t*)0x7fff001fed50 = v16808;

    // 0x180a81f83: mov qword ptr [rsi + rdx], r11
    *(uint64_t*)0x7fff001fed50 = v16793;

    // 0x180a81fd8: mov qword ptr [rdi + rsi], r8
    *(uint64_t*)0x7fff001fed50 = v16958;

    // 0x180a8206e: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v16793;

    // 0x180a820a1: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v17126;

    // 0x180a820bf: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v16937;

    // 0x180a820fb: mov qword ptr [rcx + r8], rsi
    *(uint64_t*)0x7fff001fed50 = v16939;

    // 0x180a82113: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4bf2fc49e1aa236c;

    // 0x180a82170: movdqu xmmword ptr [rsi + rcx], xmm0
    *(uint128_t*)0x7fff001fed50 = 0x3bc383dd8bb8adf4;

    // 0x180a82197: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v17361;

    // 0x180a821ce: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v17577;

    // 0x180a82209: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v17652;

    // 0x180a82256: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v17740;

    // 0x180a82264: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint64_t*)0x7fff001fed88 = v16489;

    // 0x180a822f1: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v17918;

    // 0x180a82308: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v17938;

    // 0x180a82312: add qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v17904;

    // 0x180a82345: mov qword ptr [r11 + r9 - 0x39], rdx
    *(uint64_t*)0x7fff001fed50 = v17946;

    // 0x180a8234a: mov qword ptr [rsi + r14 - 0x70], rbx
    *(uint64_t*)0x7fff001fed50 = v17492;

    // 0x180a82366: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf26a6acf14bea26f;

    // 0x180a823a6: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v18161;

    // 0x180a823b7: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v18190;

    // 0x180a823dd: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x99;
    *(uint8_t*)0x7fff001fee0e = 0xba;
    *(uint8_t*)0x7fff001fee0d = 0xf1;
    *(uint8_t*)0x7fff001fee0c = 0x23;
    *(uint64_t*)0x7fff001fee08 = v18227;

    // 0x180a824ae: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v18469;

    // 0x180a824b6: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v18487;

    // 0x180a82500: cmp r9, rax
    *(bytes<0>*)<sym> = 0xcdc3854bdc5aee94;

    // 0x180a82533: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v18641;

    // 0x180a82544: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v18670;

    // 0x180a82568: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v18716;

    // 0x180a82636: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v18953;

    // 0x180a8267c: mov qword ptr [r15 + r14 - 0x50], rcx
    *(uint64_t*)0x7fff001fed50 = v19021;

    // 0x180a82697: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x53fce49bd5e3ad02;

    // 0x180a82711: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v19092;

    // 0x180a8271f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xa8;
    *(uint8_t*)0x7fff001fee1e = 0x72;
    *(uint8_t*)0x7fff001fee1d = 0x72;
    *(uint8_t*)0x7fff001fee1c = 0x61;
    *(uint8_t*)0x7fff001fee1b = 0xe6;
    *(uint8_t*)0x7fff001fee1a = 0x96;
    *(uint8_t*)0x7fff001fee19 = 0x1e;
    *(uint64_t*)0x7fff001fee18 = v19247;

    // 0x180a82794: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = 0xa8;
    *(uint8_t*)0x7fff001fee46 = 0x72;
    *(uint8_t*)0x7fff001fee45 = 0x72;
    *(uint8_t*)0x7fff001fee44 = 0x61;
    *(uint8_t*)0x7fff001fee43 = 0xe6;
    *(uint8_t*)0x7fff001fee42 = 0x96;
    *(uint8_t*)0x7fff001fee41 = 0x1e;
    *(uint64_t*)0x7fff001fee40 = v19255;

    // 0x180a82798: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v19386;

    // 0x180a8280c: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0xf;
    *(uint64_t*)0x7fff001feeb8 = v19538;

    // 0x180a82865: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v19653;

    // 0x180a82931: cmp rbx, r8
    *(bytes<0>*)<sym> = 0xfffffffac5d5b1ca;

    // 0x180a82986: mov qword ptr [r12 + 0xc0], r8
    *(uint8_t*)0x7fff001fef07 = 0x78;
    *(uint8_t*)0x7fff001fef06 = 0x5e;
    *(uint8_t*)0x7fff001fef05 = 0x2e;
    *(uint8_t*)0x7fff001fef04 = 0x7;
    *(uint8_t*)0x7fff001fef03 = 0x64;
    *(uint8_t*)0x7fff001fef02 = 0x90;
    *(uint8_t*)0x7fff001fef01 = 0x70;
    *(uint64_t*)0x7fff001fef00 = v19999;

    // 0x180a829e1: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0xffffffff001ff000;

    // 0x180a82a3a: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v20228;

    // 0x180a82aea: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x50;
    *(uint8_t*)0x7fff001fefde = 0xe8;
    *(uint8_t*)0x7fff001fefdd = 0xf7;
    *(uint8_t*)0x7fff001fefdc = 0x8d;
    *(uint8_t*)0x7fff001fefdb = 0x79;
    *(uint8_t*)0x7fff001fefda = 0x38;
    *(uint8_t*)0x7fff001fefd9 = 0x88;
    *(uint64_t*)0x7fff001fefd8 = v20444;

    // 0x180a82b07: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x80;
    *(uint8_t*)0x7fff001fefe2 = 0x3a;
    *(uint8_t*)0x7fff001fefe1 = 0x20;
    *(uint64_t*)0x7fff001fefe0 = v20475;

    // 0x1804c0b0d: push rbp
    *(uint8_t*)0x7fff001fee37 = t651;
    *(uint8_t*)0x7fff001fee36 = t652;
    *(uint8_t*)0x7fff001fee35 = t653;
    *(uint8_t*)0x7fff001fee34 = t654;
    *(uint8_t*)0x7fff001fee33 = t655;
    *(uint8_t*)0x7fff001fee32 = t656;
    *(uint8_t*)0x7fff001fee31 = t657;
    *(uint64_t*)0x7fff001fee30 = v20616;

    // 0x1804c0b2e: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x7f;
    *(uint8_t*)0x7fff001fec3c = 0xff;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x1f;
    *(uint8_t*)0x7fff001fec39 = 0xf0;
    *(uint64_t*)0x7fff001fec38 = v20647;

    // 0x1804c0b42: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v20666;

    // 0x1804c0b56: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x3ff001ff000;

    // 0x1804c0b79: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xac7babdf5a4099a3;

    // 0x1804c0b82: mov qword ptr [rbp - 0x338], rdx
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v20744;

    // 0x1804c0b93: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xac7babdf5a4099a4;

    // 0x1804c0b9f: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v20771;

    // 0x1804c0bec: mov qword ptr [rbp - 0x358], rdi
    *(uint8_t*)0x7fff001feadf = 0x50;
    *(uint8_t*)0x7fff001feade = 0xf0;
    *(uint8_t*)0x7fff001feadd = 0xa2;
    *(uint8_t*)0x7fff001feadc = 0xb1;
    *(uint8_t*)0x7fff001feadb = 0xfa;
    *(uint8_t*)0x7fff001feada = 0xaf;
    *(uint8_t*)0x7fff001fead9 = 0xa0;
    *(uint64_t*)0x7fff001fead8 = v20833;

    // 0x1804c0bfb: mov qword ptr [rbp - 0x368], rdx
    *(uint8_t*)0x7fff001feacf = t658;
    *(uint8_t*)0x7fff001feace = t659;
    *(uint8_t*)0x7fff001feacd = t660;
    *(uint8_t*)0x7fff001feacc = t661;
    *(uint8_t*)0x7fff001feacb = t662;
    *(uint8_t*)0x7fff001feaca = t663;
    *(uint8_t*)0x7fff001feac9 = t664;
    *(uint64_t*)0x7fff001feac8 = v20852;

    // 0x1804c0c07: mov qword ptr [rbp - 0x348], rdx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v20871;

    // 0x1804c0c12: mov qword ptr [rbp - 0x280], rdx
    *(uint8_t*)0x7fff001febb7 = 0xa8;
    *(uint8_t*)0x7fff001febb6 = 0x72;
    *(uint8_t*)0x7fff001febb5 = 0x72;
    *(uint8_t*)0x7fff001febb4 = 0x61;
    *(uint8_t*)0x7fff001febb3 = 0xe6;
    *(uint8_t*)0x7fff001febb2 = 0x96;
    *(uint8_t*)0x7fff001febb1 = 0x1e;
    *(uint64_t*)0x7fff001febb0 = v20884;

    // 0x1804c0c1e: mov qword ptr [rbp - 0x340], rdx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v20897;

    // 0x1804c0c2a: mov qword ptr [rbp - 0x350], rdx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v20910;

    // 0x1804c0c36: mov qword ptr [rbp - 0x228], rdx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x1;
    *(uint8_t*)0x7fff001fec0b = 0x7f;
    *(uint8_t*)0x7fff001fec0a = 0xff;
    *(uint8_t*)0x7fff001fec09 = 0xb6;
    *(uint64_t*)0x7fff001fec08 = v20923;

    // 0x1804c0c4a: mov qword ptr [rbp - 0x360], rdx
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v20938;

    // 0x1804c0c59: mov qword ptr [rbp - 0x218], rdx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v20951;

    // 0x1804c0c68: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v20964;

    // 0x1804c0c7f: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v20979;

    // 0x1804c0c96: mov qword ptr [rbp - 0x370], rdx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x1;
    *(uint8_t*)0x7fff001feac3 = 0x80;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v20994;

    // 0x1804c0c9d: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint64_t*)0x7fff001ff088 = v20813;

    // 0x1804c0cd0: mov qword ptr [rbp - 0x278], rdi
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0xf;
    *(uint64_t*)0x7fff001febb8 = v20936;

    // 0x1804c0ce3: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x8d8676ca479f5b44;

    // 0x1804c0cf0: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v21073;

    // 0x1804c0d3d: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v21158;

    // 0x1804c0d60: mov qword ptr [rbp - 0x200], r10
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v20977;

    // 0x1804c0d6e: mov qword ptr [rbp - 0x220], r9
    *(uint8_t*)0x7fff001fec17 = 0x78;
    *(uint8_t*)0x7fff001fec16 = 0x5e;
    *(uint8_t*)0x7fff001fec15 = 0x2e;
    *(uint8_t*)0x7fff001fec14 = 0x7;
    *(uint8_t*)0x7fff001fec13 = 0x64;
    *(uint8_t*)0x7fff001fec12 = 0x90;
    *(uint8_t*)0x7fff001fec11 = 0x70;
    *(uint64_t*)0x7fff001fec10 = v20643;

    // 0x1804c0d8e: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xd3;
    *(uint8_t*)0x7fff001fed06 = 0xc9;
    *(uint8_t*)0x7fff001fed05 = 0x21;
    *(uint8_t*)0x7fff001fed04 = 0xf6;
    *(uint8_t*)0x7fff001fed03 = 0xdf;
    *(uint8_t*)0x7fff001fed02 = 0xc9;
    *(uint8_t*)0x7fff001fed01 = 0x51;
    *(uint64_t*)0x7fff001fed00 = v21240;

    // 0x1804c0db0: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v21280;

    // 0x1804c0dc1: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x3a;
    *(uint8_t*)0x7fff001fed7e = 0x2b;
    *(uint8_t*)0x7fff001fed7d = 0xc9;
    *(uint8_t*)0x7fff001fed7c = 0xab;
    *(uint8_t*)0x7fff001fed7b = 0xb6;
    *(uint8_t*)0x7fff001fed7a = 0x64;
    *(uint8_t*)0x7fff001fed79 = 0x88;
    *(uint64_t*)0x7fff001fed78 = v21315;

    // 0x1804c0df7: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v21384;

    // 0x1804c0dfe: mov dword ptr [rbp - 0x28], edi
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1804c0e0c: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c0e13: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c0e3c: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x50;
    *(uint8_t*)0x7fff001fed66 = 0xe8;
    *(uint8_t*)0x7fff001fed65 = 0xf7;
    *(uint8_t*)0x7fff001fed64 = 0x8d;
    *(uint8_t*)0x7fff001fed63 = 0x79;
    *(uint8_t*)0x7fff001fed62 = 0x38;
    *(uint8_t*)0x7fff001fed61 = 0x88;
    *(uint64_t*)0x7fff001fed60 = v21071;

    // 0x1804c0e56: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v21559;

    // 0x1804c0e5f: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v21499;

    // 0x1804c0e7c: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v21511;

    // 0x1804c0e89: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c0e8e: cmp dx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c0e92: mov dword ptr [rbp - 0x3c], r8d
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x1804c0ea3: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c0ea8: mov dword ptr [rbp - 0x90], esi
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1804c0fcf: mov dword ptr [rbp - 0x10c], r15d
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x1804c0fea: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1804c0ff1: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = 0x50;
    *(uint8_t*)0x7fff001fee26 = 0xe8;
    *(uint8_t*)0x7fff001fee25 = 0xf7;
    *(uint8_t*)0x7fff001fee24 = 0x8d;
    *(uint8_t*)0x7fff001fee23 = 0x79;
    *(uint8_t*)0x7fff001fee22 = 0x38;
    *(uint8_t*)0x7fff001fee21 = 0x88;
    *(uint64_t*)0x7fff001fee20 = v22152;

    // 0x1804c0ff8: mov qword ptr [rbp - 0x1e8], r14
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v21484;

    // 0x1804c1032: mov dword ptr [rbp - 0x60], ebx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1804c1044: mov dword ptr [rbp - 0x98], ecx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1804c105b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v22318;

    // 0x1804c1089: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v22383;

    // 0x1804c1097: mov qword ptr [rbp - 0x330], r12
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x7f;
    *(uint8_t*)0x7fff001feb04 = 0xff;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x1f;
    *(uint8_t*)0x7fff001feb01 = 0xee;
    *(uint64_t*)0x7fff001feb00 = v19394;

    // 0x1804c10a4: cmp dil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c10aa: cmp dil, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c10bd: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v22473;

    // 0x1804c10cc: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v22503;

    // 0x1804c10e0: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v22532;

    // 0x1804c10f1: mov qword ptr [rbp - 0x210], r11
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v21488;

    // 0x1804c1114: cmp r8w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c111b: cmp r8w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c111f: mov dword ptr [rbp - 0x258], r13d
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint8_t*)0x7fff001febd8 = 0x0;
    *(uint32_t*)0x7fff001febd8 = 0x0;

    // 0x1804c1134: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c113a: mov dword ptr [rbp - 0x25c], ecx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint32_t*)0x7fff001febd4 = 0x0;

    // 0x1804c114f: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v22704;

    // 0x1804c128d: mov byte ptr [rbp - 0x59], bl
    *(uint8_t*)0x7fff001fedd7 = 0x0;

    // 0x1804c12bb: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v23112;

    // 0x1804c12e3: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c1300: mov dword ptr [rbp - 0x54], ecx
    *(uint8_t*)0x7fff001feddf = 0x79;
    *(uint8_t*)0x7fff001fedde = 0x38;
    *(uint8_t*)0x7fff001feddd = 0x88;
    *(uint8_t*)0x7fff001feddc = 0x3c;
    *(uint32_t*)0x7fff001feddc = 0x7938883c;

    // 0x1804c140c: mov dword ptr [rbp - 0x68], r8d
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1804c141a: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0xaa;

    // 0x1804c14ab: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v23897;

    // 0x1804c14cf: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v23946;

    // 0x1804c14e6: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c14ef: cmp sil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c151b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v24074;

    // 0x1804c1540: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c1546: mov qword ptr [rbp - 0x318], rdi
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v24060;

    // 0x1804c1557: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c1566: cmp cx, ax
    *(bytes<0>*)<sym> = 0x101;

    // 0x1804c156d: mov dword ptr [rbp - 0x254], ecx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint32_t*)0x7fff001febdc = 0x0;

    // 0x1804c1694: mov qword ptr [rbp - 0x310], r12
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v24286;

    // 0x1804c16b4: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v24037;

    // 0x1804c16f0: mov dword ptr [rbp - 0xac], ebx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x1804c171d: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v24787;

    // 0x1804c1741: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v24841;

    // 0x1804c175f: cmp r15b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c1765: cmp r15b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c17aa: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v25002;

    // 0x1804c17c2: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v25033;

    // 0x1804c17dd: cmp r13w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c17e8: mov qword ptr [rbp - 0x308], rdi
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v25096;

    // 0x1804c1805: cmp r13w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c180c: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c1826: mov dword ptr [rbp - 0x250], eax
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint8_t*)0x7fff001febe0 = 0x0;
    *(uint32_t*)0x7fff001febe0 = 0x0;

    // 0x1804c1985: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v25187;

    // 0x1804c1995: mov byte ptr [rbp - 0x56], sil
    *(uint8_t*)0x7fff001fedda = 0x0;

    // 0x1804c19c2: cmp bx, ax
    *(bytes<0>*)<sym> = 0x101;

    // 0x1804c1ae3: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v26101;

    // 0x1804c1aed: mov byte ptr [rbp - 0x57], cl
    *(uint8_t*)0x7fff001fedd9 = 0xaa;

    // 0x1804c1b22: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v26224;

    // 0x1804c1b6c: mov dword ptr [rbp - 0x80], ecx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1804c1bad: mov qword ptr [rbp - 0x188], r12
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v26433;

    // 0x1804c1bd0: cmp dx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c1be0: mov qword ptr [rbp - 0x300], rdi
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v26521;

    // 0x1804c1bf9: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c1bfc: mov dword ptr [rbp - 0x248], esi
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint8_t*)0x7fff001febe8 = 0x0;
    *(uint32_t*)0x7fff001febe8 = 0x0;

    // 0x1804c1c05: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c1c0b: mov dword ptr [rbp - 0x24c], edi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint32_t*)0x7fff001febe4 = 0x0;

    // 0x1804c1c20: mov dword ptr [rbp - 0x6c], eax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x1804c1d36: mov dword ptr [rbp - 0x70], r15d
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1804c1d41: mov qword ptr [rbp - 0x328], rbx
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v26470;

    // 0x1804c1d5d: mov dword ptr [rbp - 0x178], eax
    *(uint8_t*)0x7fff001fecbb = 0x79;
    *(uint8_t*)0x7fff001fecba = 0x38;
    *(uint8_t*)0x7fff001fecb9 = 0x88;
    *(uint32_t*)0x7fff001fecb8 = 0x793888bc;

    // 0x1804c1d69: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1804c1d8b: mov dword ptr [rbp - 0xa8], esi
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1804c1d97: mov byte ptr [rbp - 0xa4], al
    *(uint8_t*)0x7fff001fed8c = 0x0;

    // 0x1804c1d9f: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x1804c1da8: mov dword ptr [rbp - 0x1b0], edi
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint32_t*)0x7fff001fec80 = 0x1f;

    // 0x1804c1dd8: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c1ddd: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c1de5: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v27255;

    // 0x1804c1dfb: mov qword ptr [rbp - 0x2f8], rsi
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v27287;

    // 0x1804c1e0b: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v27317;
```
