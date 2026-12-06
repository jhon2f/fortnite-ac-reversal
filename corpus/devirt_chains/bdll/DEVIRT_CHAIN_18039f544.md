# Devirtualized pseudocode — chain bdll_18039f544

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039f544` |
| seed | `0xb741578032c92b49` |
| insns_emulated | `1412` |
| expected_insns | `1385` |
| halt_reason | `cpu_fault=3 (disasm='int 0x29' va=0x1803ea303)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803ea303` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1254 |
| raw mem_writes | 1519 |
| stmts after lifting | 2773 |
| constant-only writes before fold | 1599 |
| constant-only writes after fold  | 1599 |
| byte-stores coalesced | 140 |
| stmts killed by DCE | 802 |
| CSE duplicate RHS avoided | 38 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0xeac00004
   rcx = 0x0
   rdx = 0x78e6ddbdd040b367
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fee38
   rip = 0x1803ea303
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
   t14 = (v3592 + v2895)
   t15 = zext<?>(v3630)
   t16 = (v3631 << 0x28)
   t17 = (v3585 - v3596)
   t18 = (v3646 + v3639)
   t19 = (v3662 * v2805)
   t20 = zext<?>(v3732)
   t21 = (v3754 >> 0xc)
   t22 = zext<?>(v3774)
   t23 = zext<?>(v3810)
   t24 = zext<?>(v3813)
   t25 = zext<?>(v3821)
   t26 = zext<?>(v3829)
   t27 = zext<?>(v3846)
   t28 = zext<?>(v3849)
   t29 = zext<?>(v3859)
   t30 = zext<?>(v3911)
   t31 = zext<?>(v3935)
   t32 = zext<?>(v3943)
   t33 = zext<?>(v3951)
   t34 = zext<?>(v3970)
   t35 = zext<?>(v3973)
   t36 = (v3968 >> 0x19)
   t37 = concat(extract<63:8>(v3988), 0x0)
   t38 = concat(extract<63:8>(v3860), 0x1)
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
   t49 = (v4326 - v4319)
   t50 = (v4336 + v4328)
   t51 = (v4319 + v4079)
   t52 = (v4875 * v2925)
   t53 = (v4883 ^ v4881)
   t54 = (v4887 * v4881)
   t55 = (v4898 >> 0x3c)
   t56 = (v4907 >> 0x20)
   t57 = (v4909 >> (zext<64>(extract<7:0>(v4900)) & 0x3f))
   t58 = (v4925 ^ v4923)
   t59 = (v4927 * v4923)
   t60 = (v4938 >> 0x3c)
   t61 = (v4947 >> 0x20)
   t62 = (v4949 >> (zext<64>(extract<7:0>(v4940)) & 0x3f))
   t63 = (v4916 ^ v4894)
   t64 = (v4963 * v4881)
   t65 = (v4956 ^ v4934)
   t66 = (v4974 * v4923)
   t67 = (v4970 ^ v4981)
   t68 = (v4992 ^ v4985)
   t69 = (v5014 ^ v5001)
   t70 = (v5016 * v5001)
   t71 = (v5027 >> 0x3c)
   t72 = (v5036 >> 0x20)
   t73 = (v5038 >> (zext<64>(extract<7:0>(v5029)) & 0x3f))
   t74 = (v5045 ^ v5023)
   t75 = (v5052 * v5001)
   t76 = (v5059 ^ v4981)
   t77 = (v5083 ^ v5063)
   t78 = (v5085 | v4994)
   t79 = concat(0x0, ((v5140 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v5144)
   t81 = (v5156 ^ v5154)
   t82 = (v5158 * v5154)
   t83 = (v5169 >> 0x3c)
   t84 = (v5178 >> 0x20)
   t85 = (v5180 >> (zext<64>(extract<7:0>(v5171)) & 0x3f))
   t86 = (v5187 ^ v5165)
   t87 = (v5194 * v5154)
   t88 = (v5201 ^ v5070)
   t89 = concat(0x0, ((v5227 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v5231)
   t91 = (v5250 * v2831)
   t92 = (v5252 - v5243)
   t93 = (v5275 + v5267)
   t94 = zext<?>(v5410)
   t95 = (v5120 * v5411)
   t96 = (v5429 + v5112)
   t97 = (v5400 * v5411)
   t98 = (v5441 + v5112)
   t99 = (v5433 - v5094)
  t100 = (v5445 - v5478)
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
  t149 = (v7076 - v6517)
  t150 = (v7084 - v6561)
  t151 = (v7110 ^ v7112)
  t152 = (v7114 * v7112)
  t153 = (v7125 >> 0x3c)
  t154 = (v7134 >> 0x20)
  t155 = (v7136 >> (zext<64>(extract<7:0>(v7127)) & 0x3f))
  t156 = (v7150 + v7102)
  t157 = (v7143 ^ v7121)
  t158 = (v7160 * v7112)
  t159 = (v7167 ^ v4981)
  t160 = (v7189 - v6517)
  t161 = (v7197 - v6561)
  t162 = (v7253 + v7245)
  t163 = (v7381 - v7363)
  t164 = (v7383 + v7422)
  t165 = zext<?>(v7463)
  t166 = zext<?>(v7466)
  t167 = zext<?>(v7474)
  t168 = zext<?>(v7477)
  t169 = zext<?>(v7485)
  t170 = zext<?>(v7493)
  t171 = zext<?>(v7496)
  t172 = zext<?>(v7504)
  t173 = zext<?>(v7507)
  t174 = zext<?>(v7515)
  t175 = zext<?>(v7523)
  t176 = zext<?>(v7531)
  t177 = zext<?>(v7534)
  t178 = zext<?>(v7542)
  t179 = zext<?>(v7550)
  t180 = zext<?>(v7553)
  t181 = zext<?>(v7561)
  t182 = zext<?>(v7569)
  t183 = zext<?>(v7572)
  t184 = concat(extract<63:8>(v7573), (extract<7:0>(v7572) & 0xf))
  t185 = zext<?>(v7587)
  t186 = zext<?>(v7592)
  t187 = concat(extract<63:8>(v7593), (extract<7:0>(v7592) ^ (extract<7:0>(v7572) & 0xf)))
  t188 = concat(extract<63:8>(v7593), ((extract<7:0>(v7592) ^ (extract<7:0>(v7572) & 0xf)) ^ extract<7:0>(v7561)))
  t189 = zext<?>(v7631)
  t190 = concat(0x0, extract<7:0>((v7590 * 0x4)))
  t191 = concat(0x0, (extract<7:0>((v7590 * 0x4)) ^ ((extract<7:0>(v7592) ^ (extract<7:0>(v7572) & 0xf)) ^ extract<7:0>(v7561))))
  t192 = zext<?>(v7649)
  t193 = zext<?>(v7652)
  t194 = zext<?>(v7661)
  t195 = zext<?>(v7664)
  t196 = zext<?>(v7672)
  t197 = zext<?>(v7675)
  t198 = zext<?>(v7683)
  t199 = zext<?>(v7691)
  t200 = zext<?>(v7694)
  t201 = zext<?>(v7702)
  t202 = zext<?>(v7705)
  t203 = zext<?>(v7713)
  t204 = zext<?>(v7721)
  t205 = concat(extract<63:8>(v7729), (extract<7:0>(v7729) & 0x7f))
  t206 = concat(extract<63:8>(v7738), (extract<7:0>(v7738) & 0x7f))
  t207 = concat(extract<63:8>(v7738), ((extract<7:0>(v7738) & 0x7f) ^ (extract<7:0>(v7729) & 0x7f)))
  t208 = concat(extract<63:8>(v7738), (((extract<7:0>(v7738) & 0x7f) ^ (extract<7:0>(v7729) & 0x7f)) ^ extract<7:0>(v7721)))
  t209 = concat(extract<63:8>(v7590), (extract<7:0>(v7590) << 0x5))
  t210 = concat(extract<63:8>(v7590), ((extract<7:0>(v7590) << 0x5) | 0x18))
  t211 = concat(extract<63:8>(v7590), (((extract<7:0>(v7590) << 0x5) | 0x18) ^ (((extract<7:0>(v7738) & 0x7f) ^ (extract<7:0>(v7729) & 0x7f)) ^ extract<7:0>(v7721))))
  t212 = zext<?>(v7898)
  t213 = zext<?>(v7901)
  t214 = zext<?>(v7910)
  t215 = zext<?>(v7913)
  t216 = (v7921 >> 0x4)
  t217 = zext<?>(v7930)
  t218 = zext<?>(v7933)
  t219 = (v7941 >> 0x11)
  t220 = zext<?>(v7950)
  t221 = concat(extract<63:8>(v7951), (extract<7:0>(v7943) ^ extract<7:0>(v7933)))
  t222 = zext<?>(v7960)
  t223 = concat(extract<63:8>(v7923), (extract<7:0>(v7923) ^ extract<7:0>(v7960)))
  t224 = concat(extract<63:8>(v7923), ((extract<7:0>(v7923) ^ extract<7:0>(v7960)) << 0x5))
  t225 = concat(extract<63:8>(v7923), (((extract<7:0>(v7923) ^ extract<7:0>(v7960)) << 0x5) | 0x18))
  t226 = concat(extract<63:8>(v7923), ((((extract<7:0>(v7923) ^ extract<7:0>(v7960)) << 0x5) | 0x18) ^ (extract<7:0>(v7943) ^ extract<7:0>(v7933))))
  t227 = zext<?>(v7997)
  t228 = zext<?>(v8000)
  t229 = zext<?>(v8008)
  t230 = zext<?>(v8016)
  t231 = (v8024 * v8017)
  t232 = (v8042 + v8034)
  t233 = (v8026 + v8052)
  t234 = (v8052 + v7867)
  t235 = (v8076 - v8108)
  t236 = (v8092 - v8108)
  t237 = (v8100 + v8108)
  t238 = (v8156 + v8148)
  t239 = (v8245 - v8443)
  t240 = (v8479 - v8396)
  t241 = (v8445 - v8513)
  t242 = (v8495 - v8513)
  t243 = (v8621 - v8623)
  t244 = (v8625 + v8633)
  t245 = (v8625 - v8708)
  t246 = (v8716 + v8633)
  t247 = (v8716 - v8726)
  t248 = (v8740 + v8732)
  t249 = (v8756 - v8694)
  t250 = (v8758 - v8704)
  t251 = (v8766 - v8726)
  t252 = (v8782 + v8633)
  t253 = (v8798 + v8726)
  t254 = (v8822 + v8814)
  t255 = (v8844 - v8846)
  t256 = (v8856 + v8848)
  t257 = (v8979 + v8973)
  t258 = zext<?>(v9269)
  t259 = zext<?>(v9279)
  t260 = (v9427 ^ v9423)
  t261 = (v9429 * v9423)
  t262 = (v9440 >> 0x3c)
  t263 = (v9449 >> 0x20)
  t264 = (v9451 >> (zext<64>(extract<7:0>(v9442)) & 0x3f))
  t265 = zext<?>(v9465)
  t266 = (v9425 ^ v9473)
  t267 = (v9475 * v9473)
  t268 = (v9486 >> 0x3c)
  t269 = (v9495 >> 0x20)
  t270 = (v9497 >> (zext<64>(extract<7:0>(v9488)) & 0x3f))
  t271 = zext<?>(v9511)
  t272 = zext<?>(v9516)
  t273 = zext<?>(v9524)
  t274 = zext<?>(v9529)
  t275 = concat(extract<63:8>(v9537), (extract<7:0>(v9529) ^ 0xdb))
  t276 = concat(extract<63:8>(v9537), ((extract<7:0>(v9529) ^ 0xdb) + 0x5b))
  t277 = zext<?>(v9556)
  t278 = zext<?>(v9559)
  t279 = zext<?>(v9567)
  t280 = concat(extract<63:8>(v9530), (extract<7:0>(v9529) ^ 0xaf))
  t281 = concat(extract<63:8>(v9530), ((extract<7:0>(v9529) ^ 0xaf) + 0x4b))
  t282 = zext<?>(v9592)
  t283 = zext<?>(v9595)
  t284 = zext<?>(v9603)
  t285 = (v9611 * v9604)
  t286 = (v9692 - v9670)
  t287 = (v9712 + v9710)
  t288 = extract<63:56>(v2059)
  t289 = extract<55:48>(v2059)
  t290 = extract<47:40>(v2059)
  t291 = extract<39:32>(v2059)
  t292 = extract<31:24>(v2059)
  t293 = extract<23:16>(v2059)
  t294 = extract<15:8>(v2059)
  t295 = extract<63:56>(v2050)
  t296 = extract<55:48>(v2050)
  t297 = extract<47:40>(v2050)
  t298 = extract<39:32>(v2050)
  t299 = extract<31:24>(v2050)
  t300 = extract<23:16>(v2050)
  t301 = extract<15:8>(v2050)
  t302 = extract<63:56>(v2056)
  t303 = extract<55:48>(v2056)
  t304 = extract<47:40>(v2056)
  t305 = extract<39:32>(v2056)
  t306 = extract<31:24>(v2056)
  t307 = extract<23:16>(v2056)
  t308 = extract<15:8>(v2056)
  t309 = extract<63:56>(v2048)
  t310 = extract<55:48>(v2048)
  t311 = extract<47:40>(v2048)
  t312 = extract<39:32>(v2048)
  t313 = extract<31:24>(v2048)
  t314 = extract<23:16>(v2048)
  t315 = extract<15:8>(v2048)
  t316 = extract<63:56>(v2049)
  t317 = extract<55:48>(v2049)
  t318 = extract<47:40>(v2049)
  t319 = extract<39:32>(v2049)
  t320 = extract<31:24>(v2049)
  t321 = extract<23:16>(v2049)
  t322 = extract<15:8>(v2049)
  t323 = extract<63:56>(v2055)
  t324 = extract<55:48>(v2055)
  t325 = extract<47:40>(v2055)
  t326 = extract<39:32>(v2055)
  t327 = extract<31:24>(v2055)
  t328 = extract<23:16>(v2055)
  t329 = extract<15:8>(v2055)
  t330 = extract<63:56>(v2054)
  t331 = extract<55:48>(v2054)
  t332 = extract<47:40>(v2054)
  t333 = extract<39:32>(v2054)
  t334 = extract<31:24>(v2054)
  t335 = extract<23:16>(v2054)
  t336 = extract<15:8>(v2054)
  t337 = extract<63:56>(v2051)
  t338 = extract<55:48>(v2051)
  t339 = extract<47:40>(v2051)
  t340 = extract<39:32>(v2051)
  t341 = extract<31:24>(v2051)
  t342 = extract<23:16>(v2051)
  t343 = extract<15:8>(v2051)
  t344 = extract<63:56>(v2247)
  t345 = extract<55:48>(v2247)
  t346 = extract<47:40>(v2247)
  t347 = extract<39:32>(v2247)
  t348 = extract<31:24>(v2247)
  t349 = extract<23:16>(v2247)
  t350 = extract<15:8>(v2247)
  t351 = extract<63:56>(v2058)
  t352 = extract<55:48>(v2058)
  t353 = extract<47:40>(v2058)
  t354 = extract<39:32>(v2058)
  t355 = extract<31:24>(v2058)
  t356 = extract<23:16>(v2058)
  t357 = extract<15:8>(v2058)
  t358 = extract<63:56>(v2053)
  t359 = extract<55:48>(v2053)
  t360 = extract<47:40>(v2053)
  t361 = extract<39:32>(v2053)
  t362 = extract<31:24>(v2053)
  t363 = extract<23:16>(v2053)
  t364 = extract<15:8>(v2053)
  t365 = extract<63:56>(v2057)
  t366 = extract<55:48>(v2057)
  t367 = extract<47:40>(v2057)
  t368 = extract<39:32>(v2057)
  t369 = extract<31:24>(v2057)
  t370 = extract<23:16>(v2057)
  t371 = extract<15:8>(v2057)
  t372 = extract<63:56>(v2805)
  t373 = extract<55:48>(v2805)
  t374 = extract<47:40>(v2805)
  t375 = extract<39:32>(v2805)
  t376 = extract<31:24>(v2805)
  t377 = extract<23:16>(v2805)
  t378 = extract<15:8>(v2805)
  t379 = extract<63:56>(v2831)
  t380 = extract<55:48>(v2831)
  t381 = extract<47:40>(v2831)
  t382 = extract<39:32>(v2831)
  t383 = extract<31:24>(v2831)
  t384 = extract<23:16>(v2831)
  t385 = extract<15:8>(v2831)
  t386 = extract<63:56>(v2925)
  t387 = extract<55:48>(v2925)
  t388 = extract<47:40>(v2925)
  t389 = extract<39:32>(v2925)
  t390 = extract<31:24>(v2925)
  t391 = extract<23:16>(v2925)
  t392 = extract<15:8>(v2925)
  t393 = extract<63:56>(v2942)
  t394 = extract<55:48>(v2942)
  t395 = extract<47:40>(v2942)
  t396 = extract<39:32>(v2942)
  t397 = extract<31:24>(v2942)
  t398 = extract<23:16>(v2942)
  t399 = extract<15:8>(v2942)
  t400 = extract<63:56>(v2955)
  t401 = extract<55:48>(v2955)
  t402 = extract<47:40>(v2955)
  t403 = extract<39:32>(v2955)
  t404 = extract<31:24>(v2955)
  t405 = extract<23:16>(v2955)
  t406 = extract<15:8>(v2955)
  t407 = extract<63:56>(v3041)
  t408 = extract<55:48>(v3041)
  t409 = extract<47:40>(v3041)
  t410 = extract<39:32>(v3041)
  t411 = extract<31:24>(v3041)
  t412 = extract<23:16>(v3041)
  t413 = extract<15:8>(v3041)
  t414 = (extract<31:0>(v3077) + zext<?>(v3086))
  t415 = extract<63:56>(v3411)
  t416 = extract<55:48>(v3411)
  t417 = extract<47:40>(v3411)
  t418 = extract<39:32>(v3411)
  t419 = extract<31:24>(v3411)
  t420 = extract<23:16>(v3411)
  t421 = extract<15:8>(v3411)
  t422 = extract<63:56>(v3596)
  t423 = extract<55:48>(v3596)
  t424 = extract<47:40>(v3596)
  t425 = extract<39:32>(v3596)
  t426 = extract<31:24>(v3596)
  t427 = extract<23:16>(v3596)
  t428 = extract<15:8>(v3596)
  t429 = (v3585 - v3041)
  t430 = (extract<31:0>(v3077) + zext<?>(v3624))
  t431 = extract<63:56>(v3664)
  t432 = extract<55:48>(v3664)
  t433 = extract<47:40>(v3664)
  t434 = extract<39:32>(v3664)
  t435 = extract<31:24>(v3664)
  t436 = extract<23:16>(v3664)
  t437 = extract<15:8>(v3664)
  t438 = extract<31:0>(v3668)
  t439 = extract<63:56>(v3756)
  t440 = extract<55:48>(v3756)
  t441 = extract<47:40>(v3756)
  t442 = extract<39:32>(v3756)
  t443 = extract<31:24>(v3756)
  t444 = extract<23:16>(v3756)
  t445 = extract<15:8>(v3756)
  t446 = extract<31:0>(v3756)
  t447 = (v3810 & 0x1fff)
  t448 = (v3732 & 0x1fff)
  t449 = (v3846 >> 0xd)
  t450 = (v3849 & 0x1fff)
  t451 = (0x1fff & v3849)
  t452 = (v3849 << 0xd)
  t453 = (v3943 | v3829)
  t454 = extract<31:0>(v3968)
  t455 = (v3970 >> 0x1a)
  t456 = extract<63:56>(v3988)
  t457 = extract<55:48>(v3988)
  t458 = extract<47:40>(v3988)
  t459 = extract<39:32>(v3988)
  t460 = extract<31:24>(v3988)
  t461 = extract<23:16>(v3988)
  t462 = extract<15:8>(v3988)
  t463 = extract<7:0>(v3973)
  t464 = zext<?>(v4175)
  t465 = (v4176 << 0x1a)
  t466 = (v3951 & 0x3ffffff)
  t467 = (v4187 - 0x2fb4f57e)
  t468 = (v4179 + v4195)
  t469 = (v4204 + 0x2fb4f57e)
  t470 = extract<63:56>(v4298)
  t471 = extract<55:48>(v4298)
  t472 = extract<47:40>(v4298)
  t473 = extract<39:32>(v4298)
  t474 = extract<31:24>(v4298)
  t475 = extract<23:16>(v4298)
  t476 = extract<15:8>(v4298)
  t477 = extract<63:56>(v4358)
  t478 = extract<55:48>(v4358)
  t479 = extract<47:40>(v4358)
  t480 = extract<39:32>(v4358)
  t481 = extract<31:24>(v4358)
  t482 = extract<23:16>(v4358)
  t483 = extract<15:8>(v4358)
  t484 = extract<63:56>(v4885)
  t485 = extract<55:48>(v4885)
  t486 = extract<47:40>(v4885)
  t487 = extract<39:32>(v4885)
  t488 = extract<31:24>(v4885)
  t489 = extract<23:16>(v4885)
  t490 = extract<15:8>(v4885)
  t491 = extract<63:56>(v4981)
  t492 = extract<55:48>(v4981)
  t493 = extract<47:40>(v4981)
  t494 = extract<39:32>(v4981)
  t495 = extract<31:24>(v4981)
  t496 = extract<23:16>(v4981)
  t497 = extract<15:8>(v4981)
  t498 = extract<31:0>(v5142)
  t499 = ((v5140 == 1) ? 0x1 : 0x0)
  t500 = (v5205 - v5212)
  t501 = extract<31:0>(v5229)
  t502 = ((v5227 == 1) ? 0x1 : 0x0)
  t503 = extract<63:56>(v5252)
  t504 = extract<55:48>(v5252)
  t505 = extract<47:40>(v5252)
  t506 = extract<39:32>(v5252)
  t507 = extract<31:24>(v5252)
  t508 = extract<23:16>(v5252)
  t509 = extract<15:8>(v5252)
  t510 = (v5144 & v5231)
  t511 = extract<63:56>(v5411)
  t512 = extract<55:48>(v5411)
  t513 = extract<47:40>(v5411)
  t514 = extract<39:32>(v5411)
  t515 = extract<31:24>(v5410)
  t516 = extract<23:16>(v5410)
  t517 = extract<15:8>(v5410)
  t518 = extract<31:0>(v6303)
  t519 = (v6743 - v6750)
  t520 = ((v6765 == 1) ? 0x1 : 0x0)
  t521 = extract<31:0>(v6767)
  t522 = (v6829 - v6836)
  t523 = (v6948 - v6955)
  t524 = extract<31:0>(v6972)
  t525 = ((v6970 == 1) ? 0x1 : 0x0)
  t526 = extract<63:56>(v7171)
  t527 = extract<55:48>(v7171)
  t528 = extract<47:40>(v7171)
  t529 = extract<39:32>(v7171)
  t530 = extract<31:24>(v7171)
  t531 = extract<23:16>(v7171)
  t532 = extract<15:8>(v7171)
  t533 = extract<63:56>(v7383)
  t534 = extract<55:48>(v7383)
  t535 = extract<47:40>(v7383)
  t536 = extract<39:32>(v7383)
  t537 = extract<31:24>(v7383)
  t538 = extract<23:16>(v7383)
  t539 = extract<15:8>(v7383)
  t540 = extract<31:0>(v7461)
  t541 = (v7463 >> 0x6)
  t542 = (v7474 >> 0x13)
  t543 = (v7477 ^ v7466)
  t544 = (v7493 >> 0xb)
  t545 = (v7504 >> 0x18)
  t546 = (v7507 ^ v7496)
  t547 = (v7485 ^ v7515)
  t548 = (v7531 >> 0x3)
  t549 = (v7496 ^ v7534)
  t550 = (v7550 >> 0x10)
  t551 = (v7553 ^ v7542)
  t552 = (v7569 >> 0xf)
  t553 = (v7587 >> 0x1c)
  t554 = extract<31:0>((v7590 * 0x4))
  t555 = (extract<7:0>((v7590 * 0x4)) ^ ((extract<7:0>(v7592) ^ (extract<7:0>(v7572) & 0xf)) ^ extract<7:0>(v7561)))
  t556 = zext<?>(v7648)
  t557 = (v7649 << 0x8)
  t558 = extract<7:0>(v7523)
  t559 = zext<?>(v7660)
  t560 = (v7661 | v7652)
  t561 = extract<31:0>(v7590)
  t562 = (v7672 >> 0x14)
  t563 = (v7675 ^ v7534)
  t564 = (v7691 >> 0x8)
  t565 = (v7702 >> 0x7)
  t566 = (v7705 ^ v7694)
  t567 = (v7713 ^ v7683)
  t568 = (((extract<7:0>(v7590) << 0x5) | 0x18) ^ (((extract<7:0>(v7738) & 0x7f) ^ (extract<7:0>(v7729) & 0x7f)) ^ extract<7:0>(v7721)))
  t569 = zext<?>(v7897)
  t570 = (v7898 << 0x10)
  t571 = extract<15:0>(v7664)
  t572 = zext<?>(v7909)
  t573 = (v7910 | v7901)
  t574 = extract<31:0>(v7923)
  t575 = (v7930 ^ extract<31:0>(v7867))
  t576 = extract<31:0>(v7943)
  t577 = (extract<31:0>(v7943) ^ extract<31:0>(v7867))
  t578 = ((((extract<7:0>(v7923) ^ extract<7:0>(v7960)) << 0x5) | 0x18) ^ (extract<7:0>(v7943) ^ extract<7:0>(v7933)))
  t579 = zext<?>(v7996)
  t580 = (v7997 << 0x18)
  t581 = (v7913 & 0xffffff)
  t582 = (v8008 | v8000)
  t583 = extract<63:56>(v8192)
  t584 = extract<55:48>(v8192)
  t585 = extract<47:40>(v8192)
  t586 = extract<39:32>(v8192)
  t587 = extract<31:24>(v8192)
  t588 = extract<23:16>(v8192)
  t589 = extract<15:8>(v8192)
  t590 = extract<63:56>(v8897)
  t591 = extract<55:48>(v8897)
  t592 = extract<47:40>(v8897)
  t593 = extract<39:32>(v8897)
  t594 = extract<31:24>(v8897)
  t595 = extract<23:16>(v8897)
  t596 = extract<15:8>(v8897)
  t597 = extract<63:56>(v8836)
  t598 = extract<55:48>(v8836)
  t599 = extract<47:40>(v8836)
  t600 = extract<39:32>(v8836)
  t601 = extract<31:24>(v8836)
  t602 = extract<23:16>(v8836)
  t603 = extract<15:8>(v8836)
  t604 = extract<63:56>(v8987)
  t605 = extract<55:48>(v8987)
  t606 = extract<47:40>(v8987)
  t607 = extract<39:32>(v8987)
  t608 = extract<31:24>(v8987)
  t609 = extract<23:16>(v8987)
  t610 = extract<15:8>(v8987)
  t611 = (extract<31:0>(v9267) & extract<31:0>(v6972))
  t612 = (extract<31:0>(v9436) ^ extract<31:0>(v9458))
  t613 = (0x24b46cc9 * v9465)
  t614 = (extract<31:0>(v9482) ^ extract<31:0>(v9504))
  t615 = (0xe8cdce5d * v9516)
  t616 = (v9524 ^ v9511)
  t617 = extract<31:0>(v9554)
  t618 = (v9556 << (zext<32>(((extract<7:0>(v9529) ^ 0xdb) + 0x5b)) & 0x1f))
  t619 = (v9559 ^ extract<31:0>(v9554))
  t620 = extract<31:0>(v9582)
  t621 = (v9567 >> (zext<32>(((extract<7:0>(v9529) ^ 0xaf) + 0x4b)) & 0x1f))
  t622 = (v9595 ^ v9567)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180151e00: mov rax, qword ptr [r12]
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

    // 0x180eed4d1: imul rsi, r11
    rsi = v3271;

    // 0x180eed4f6: add rcx, r8
    rcx = v3381;

    // 0x180eed50b: mov rcx, r14
    rcx = v2895;

    // 0x180eed50e: mov rax, qword ptr [rbp - 0x10]
    rax = v2955;

    // 0x180eed512: sub rcx, rax
    rcx = t9;

    // 0x180eed519: or rbx, rdi
    rbx = v2863;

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

    // 0x180eed59d: imul rax, r11
    rax = v3554;

    // 0x180eed5a1: add rax, r14
    rax = t14;

    // 0x180eed5b0: adc ecx, r15d
    rcx = t15;

    // 0x180eed5b3: shl rcx, 0x28
    rcx = t16;

    // 0x180eed5b7: sub r13, rax
    r13 = t17;

    // 0x180eed5ba: add r13, rcx
    r13 = t18;

    // 0x180eed5c7: imul rax, qword ptr [rbp - 0x40]
    rax = t19;

    // 0x180eed5cc: mov rsi, rax
    rsi = v3664;

    // 0x180eed5d3: mov r14, r8
    r14 = v3401;

    // 0x180eed5db: mov r8, r10
    r8 = v2844;

    // 0x180eed5fa: lea edx, [r14 + rsi]
    rdx = t20;

    // 0x180eed5fe: mov r10d, edx
    r10 = t20;

    // 0x180eed601: sub edx, eax
    rdx = t20;

    // 0x180eed609: mov rcx, rsi
    rcx = v3668;

    // 0x180eed60c: shr rcx, 0xc
    rcx = t21;

    // 0x180eed617: mov r9d, ecx
    r9 = t22;

    // 0x180eed637: mov eax, esi
    rax = t23;

    // 0x180eed639: and eax, ebx
    rax = t24;

    // 0x180eed63b: and r10d, ebx
    r10 = t25;

    // 0x180eed63e: and edx, ebx
    rdx = t26;

    // 0x180eed647: mov edi, esi
    rdi = t27;

    // 0x180eed649: shr edi, 0xd
    rdi = t28;

    // 0x180eed64c: lea r15d, [r11 + rdi]
    r15 = t28;

    // 0x180eed650: and edi, ebx
    rdi = t29;

    // 0x180eed666: add r15d, r8d
    r15 = t28;

    // 0x180eed669: mov r10d, r15d
    r10 = t28;

    // 0x180eed66c: and r10d, ebx
    r10 = t30;

    // 0x180eed66f: sub r15d, r9d
    r15 = t28;

    // 0x180eed672: sub r15d, ecx
    r15 = t28;

    // 0x180eed675: and ebx, r15d
    rbx = t31;

    // 0x180eed678: shl r15d, 0xd
    r15 = t32;

    // 0x180eed67c: or r15d, edx
    r15 = t33;

    // 0x180eed67f: mov rsi, r14
    rsi = v3681;

    // 0x180eed686: mov rax, qword ptr [rbp - 0x48]
    rax = v3664;

    // 0x180eed68a: mov edx, eax
    rdx = t34;

    // 0x180eed68c: shr edx, 0x1a
    rdx = t35;

    // 0x180eed692: shr rax, 0x19
    rax = t36;

    // 0x180eed6a8: seta al
    rax = t37;

    // 0x180eed6b5: sete dil
    rdi = t38;

    // 0x180eed6cb: movsd xmm1, qword ptr [rbp - 0x100]
    zmm1 = 0x0;

    // 0x180eed6d3: movlhps xmm0, xmm1
    zmm0 = 0x0;

    // 0x180eed6d6: mov r10, qword ptr [rbp - 0x10]
    r10 = v2955;

    // 0x180eed6da: mov rax, qword ptr [rbp - 0x28]
    rax = v3459;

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

    // 0x180eed76a: add rdx, r10
    rdx = t48;

    // 0x180eed76d: add rdx, rcx
    rdx = v4290;

    // 0x180eed781: mov rdx, rdi
    rdx = v4262;

    // 0x180eed784: sub rdx, rcx
    rdx = t49;

    // 0x180eed791: add rax, rdx
    rax = t50;

    // 0x180eed798: add rcx, r10
    rcx = t51;

    // 0x180eed79b: add rcx, rax
    rcx = v4350;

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
    rax = t52;

    // 0x180eed969: mov r10, rax
    r10 = v4877;

    // 0x180eed96c: mov rsi, rax
    rsi = v4877;

    // 0x180eed96f: xor r10, r9
    r10 = t53;

    // 0x180eed972: imul r10, r9
    r10 = t54;

    // 0x180eed976: mov rcx, r10
    rcx = v4894;

    // 0x180eed979: shr rcx, 0x3c
    rcx = t55;

    // 0x180eed97d: mov rax, r10
    rax = v4894;

    // 0x180eed980: shr rax, 0x20
    rax = t56;

    // 0x180eed984: shr rax, cl
    rax = t57;

    // 0x180eed991: mov r14, rsi
    r14 = v4885;

    // 0x180eed994: xor r14, r11
    r14 = t58;

    // 0x180eed997: imul r14, r11
    r14 = t59;

    // 0x180eed99b: mov rcx, r14
    rcx = v4934;

    // 0x180eed99e: shr rcx, 0x3c
    rcx = t60;

    // 0x180eed9a2: mov rdi, r14
    rdi = v4934;

    // 0x180eed9a5: shr rdi, 0x20
    rdi = t61;

    // 0x180eed9a9: shr rdi, cl
    rdi = t62;

    // 0x180eed9ac: xor rax, r10
    rax = t63;

    // 0x180eed9af: imul rax, r9
    rax = t64;

    // 0x180eed9b3: xor rdi, r14
    rdi = t65;

    // 0x180eed9b6: imul rdi, r11
    rdi = t66;

    // 0x180eed9ba: xor rax, rdi
    rax = t67;

    // 0x180eed9c7: xor r9, rax
    r9 = t68;

    // 0x180eed9d8: mov r10, rsi
    r10 = v4885;

    // 0x180eed9db: xor r10, rax
    r10 = t69;

    // 0x180eed9de: imul r10, rax
    r10 = t70;

    // 0x180eed9e2: mov rcx, r10
    rcx = v5023;

    // 0x180eed9e5: shr rcx, 0x3c
    rcx = t71;

    // 0x180eed9e9: mov r11, r10
    r11 = v5023;

    // 0x180eed9ec: shr r11, 0x20
    r11 = t72;

    // 0x180eed9f0: shr r11, cl
    r11 = t73;

    // 0x180eed9f3: xor r11, r10
    r11 = t74;

    // 0x180eed9f6: imul r11, rax
    r11 = t75;

    // 0x180eed9fa: xor r11, rdi
    r11 = t76;

    // 0x180eed9fd: mov r8, rdi
    r8 = v4981;

    // 0x180eeda0e: xor rax, r11
    rax = t77;

    // 0x180eeda11: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3253;

    // 0x180eeda18: imul r15, rbx
    r15 = v4848;

    // 0x180eeda1c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2871;

    // 0x180eeda39: or rax, r9
    rax = t78;

    // 0x180eeda3c: sete cl
    rcx = t79;

    // 0x180eeda3f: mov r11d, ecx
    r11 = t80;

    // 0x180eeda52: mov r9, rsi
    r9 = v4885;

    // 0x180eeda55: xor r9, rax
    r9 = t81;

    // 0x180eeda58: imul r9, rax
    r9 = t82;

    // 0x180eeda5c: mov rcx, r9
    rcx = v5165;

    // 0x180eeda5f: shr rcx, 0x3c
    rcx = t83;

    // 0x180eeda63: mov r10, r9
    r10 = v5165;

    // 0x180eeda66: shr r10, 0x20
    r10 = t84;

    // 0x180eeda6a: shr r10, cl
    r10 = t85;

    // 0x180eeda6d: xor r10, r9
    r10 = t86;

    // 0x180eeda70: imul r10, rax
    r10 = t87;

    // 0x180eeda74: xor r10, r8
    r10 = t88;

    // 0x180eeda86: sete cl
    rcx = t89;

    // 0x180eeda89: mov esi, ecx
    rsi = t90;

    // 0x180eedaa8: imul rcx, qword ptr [rbp - 0x110]
    rcx = t91;

    // 0x180eedab7: sub rcx, rax
    rcx = t92;

    // 0x180eedac4: add r9, rcx
    r9 = t93;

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
    rcx = t80;

    // 0x180eedb45: and ecx, esi
    rcx = t94;

    // 0x180eedb4b: imul r13, rcx
    r13 = t95;

    // 0x180eedb4f: add r13, r14
    r13 = t96;

    // 0x180eedb52: imul r9, rcx
    r9 = t97;

    // 0x180eedb56: add r9, r14
    r9 = t98;

    // 0x180eedb59: sub r13, r15
    r13 = t99;

    // 0x180eedb5c: mov r11, r13
    r11 = v5453;

    // 0x180eedb71: imul rax, rbx
    rax = v5371;

    // 0x180eedb7f: sub r9, rax
    r9 = t100;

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

    // 0x180eedf02: imul r10, rax
    r10 = v6509;

    // 0x180eedf06: lea rax, [rbx + rdi]
    rax = v6452;

    // 0x180eedf1a: mov rax, qword ptr [rbp - 0x10]
    rax = v4826;

    // 0x180eedf24: imul r11, rax
    r11 = v6533;

    // 0x180eedf33: mov rax, rbx
    rax = v6499;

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
    r13 = t149;

    // 0x180eee10a: sub r13, r11
    r13 = t150;

    // 0x180eee10d: mov r9, qword ptr [rbp - 0x138]
    r9 = v6724;

    // 0x180eee114: sub r13, r9
    r13 = v7092;

    // 0x180eee117: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4885;

    // 0x180eee125: xor rsi, r15
    rsi = t151;

    // 0x180eee128: imul rsi, r15
    rsi = t152;

    // 0x180eee12c: mov rcx, rsi
    rcx = v7121;

    // 0x180eee12f: shr rcx, 0x3c
    rcx = t153;

    // 0x180eee133: mov rdi, rsi
    rdi = v7121;

    // 0x180eee136: shr rdi, 0x20
    rdi = t154;

    // 0x180eee13a: shr rdi, cl
    rdi = t155;

    // 0x180eee147: add rax, r13
    rax = t156;

    // 0x180eee14a: xor rdi, rsi
    rdi = t157;

    // 0x180eee14d: imul rdi, r15
    rdi = t158;

    // 0x180eee151: xor rdi, qword ptr [rbp - 0x80]
    rdi = t159;

    // 0x180eee15c: add rbx, rdi
    rbx = v7171;

    // 0x180eee15f: sub rbx, r10
    rbx = t160;

    // 0x180eee162: sub rbx, r11
    rbx = t161;

    // 0x180eee173: sub rbx, r9
    rbx = v7205;

    // 0x180eee176: sub rbx, rax
    rbx = v7237;

    // 0x180eee183: add rcx, rbx
    rcx = t162;

    // 0x180eee186: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5931;

    // 0x180eee18a: add rdx, qword ptr [rbp - 0x120]
    rdx = v2792;

    // 0x180eee191: add rdx, qword ptr [rbp - 0x20]
    rdx = v7265;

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
    rax = t163;

    // 0x180eee1f8: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6034;

    // 0x180eee1fc: or rcx, qword ptr [rbp - 0x78]
    rcx = v3139;

    // 0x180eee20e: lea r14, [rax + r9]
    r14 = t164;

    // 0x180eee216: lea rcx, [rsi + r14]
    rcx = v7363;

    // 0x180eee221: mov rax, qword ptr [rbp - 0x70]
    rax = v3161;

    // 0x180eee22b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3664;

    // 0x180eee22f: mov esi, ecx
    rsi = t165;

    // 0x180eee231: shr esi, 6
    rsi = t166;

    // 0x180eee234: mov eax, ecx
    rax = t167;

    // 0x180eee236: shr eax, 0x13
    rax = t168;

    // 0x180eee239: xor eax, esi
    rax = t169;

    // 0x180eee23b: mov edi, ecx
    rdi = t170;

    // 0x180eee23d: shr edi, 0xb
    rdi = t171;

    // 0x180eee240: mov esi, ecx
    rsi = t172;

    // 0x180eee242: shr esi, 0x18
    rsi = t173;

    // 0x180eee245: xor esi, edi
    rsi = t174;

    // 0x180eee247: xor eax, esi
    rax = t175;

    // 0x180eee249: mov esi, ecx
    rsi = t176;

    // 0x180eee24b: shr esi, 3
    rsi = t177;

    // 0x180eee24e: xor edi, esi
    rdi = t178;

    // 0x180eee250: mov ebx, ecx
    rbx = t179;

    // 0x180eee252: shr ebx, 0x10
    rbx = t180;

    // 0x180eee255: xor ebx, edi
    rbx = t181;

    // 0x180eee257: mov edi, ecx
    rdi = t182;

    // 0x180eee259: shr edi, 0xf
    rdi = t183;

    // 0x180eee25c: and dil, 0xf
    rdi = t184;

    // 0x180eee260: mov r8d, ecx
    r8 = t185;

    // 0x180eee263: mov r11, rcx
    r11 = v7461;

    // 0x180eee266: shr r8d, 0x1c
    r8 = t186;

    // 0x180eee26a: xor r8b, dil
    r8 = t187;

    // 0x180eee26d: xor r8b, bl
    r8 = t188;

    // 0x180eee27c: lea edi, [r11*4]
    rdi = t189;

    // 0x180eee284: or cl, dil
    rcx = t190;

    // 0x180eee287: xor cl, r8b
    rcx = t191;

    // 0x180eee28a: movzx edi, cl
    rdi = t192;

    // 0x180eee28d: shl edi, 8
    rdi = t193;

    // 0x180eee290: movzx r13d, al
    r13 = t194;

    // 0x180eee294: or r13d, edi
    r13 = t195;

    // 0x180eee297: mov eax, r11d
    rax = t196;

    // 0x180eee29a: shr eax, 0x14
    rax = t197;

    // 0x180eee29d: xor eax, esi
    rax = t198;

    // 0x180eee29f: mov esi, r11d
    rsi = t199;

    // 0x180eee2a2: shr esi, 8
    rsi = t200;

    // 0x180eee2a5: mov edi, r11d
    rdi = t201;

    // 0x180eee2a8: shr edi, 7
    rdi = t202;

    // 0x180eee2ab: xor edi, esi
    rdi = t203;

    // 0x180eee2ad: xor edi, eax
    rdi = t204;

    // 0x180eee2af: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3756;

    // 0x180eee2b6: and cl, 0x7f
    rcx = t205;

    // 0x180eee2b9: mov rax, qword ptr [rbp - 0xa0]
    rax = v3988;

    // 0x180eee2c0: and al, 0x7f
    rax = t206;

    // 0x180eee2c2: xor al, cl
    rax = t207;

    // 0x180eee2c4: xor al, dil
    rax = t208;

    // 0x180eee2d1: mov rcx, rdx
    rcx = v7361;

    // 0x180eee335: mov rdi, r11
    rdi = v7590;

    // 0x180eee338: shl r11b, 5
    r11 = t209;

    // 0x180eee33f: or r11b, bl
    r11 = t210;

    // 0x180eee342: xor r11b, al
    r11 = t211;

    // 0x180eee345: movzx r11d, r11b
    r11 = t212;

    // 0x180eee349: shl r11d, 0x10
    r11 = t213;

    // 0x180eee34d: movzx r13d, r13w
    r13 = t214;

    // 0x180eee351: or r13d, r11d
    r13 = t215;

    // 0x180eee354: mov r11, rdi
    r11 = v7867;

    // 0x180eee357: shr r11, 4
    r11 = t216;

    // 0x180eee35b: mov ecx, r11d
    rcx = t217;

    // 0x180eee35e: xor ecx, edi
    rcx = t218;

    // 0x180eee360: mov rax, rdi
    rax = v7867;

    // 0x180eee363: shr rax, 0x11
    rax = t219;

    // 0x180eee367: mov edx, eax
    rdx = t220;

    // 0x180eee369: xor dl, cl
    rdx = t221;

    // 0x180eee36b: xor eax, edi
    rax = t222;

    // 0x180eee36d: xor r11b, al
    r11 = t223;

    // 0x180eee370: shl r11b, 5
    r11 = t224;

    // 0x180eee374: or r11b, bl
    r11 = t225;

    // 0x180eee377: xor r11b, dl
    r11 = t226;

    // 0x180eee37a: movzx eax, r11b
    rax = t227;

    // 0x180eee37e: shl eax, 0x18
    rax = t228;

    // 0x180eee381: and r13d, 0xffffff
    r13 = t229;

    // 0x180eee388: or r13d, eax
    r13 = t230;

    // 0x180eee395: imul rax, r13
    rax = t231;

    // 0x180eee399: imul r10, qword ptr [rbp - 0x28]
    r10 = v7453;

    // 0x180eee3a1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7383;

    // 0x180eee3a5: add rcx, r9
    rcx = t232;

    // 0x180eee3ac: sub rcx, r14
    rcx = v8044;

    // 0x180eee3af: add rax, r9
    rax = t233;

    // 0x180eee3b2: sub rax, r14
    rax = v8068;

    // 0x180eee3b5: add r9, rdi
    r9 = t234;

    // 0x180eee3b8: sub r9, r14
    r9 = v8084;

    // 0x180eee3c2: imul rcx, qword ptr [rbp - 0x10]
    rcx = v8060;

    // 0x180eee3c7: sub rax, rcx
    rax = t235;

    // 0x180eee3ca: sub r9, rcx
    r9 = t236;

    // 0x180eee3cd: add r10, rcx
    r10 = t237;

    // 0x180eee3d5: sub r9, rax
    r9 = v8120;

    // 0x180eee3d8: add r10, rax
    r10 = v8128;

    // 0x180eee3e5: add rax, r10
    rax = t238;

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

    // 0x180eee4a5: imul r12, r13
    r12 = v8277;

    // 0x180eee4b6: sub rax, rbx
    rax = v8402;

    // 0x180eee4b9: sub rax, r9
    rax = v8409;

    // 0x180eee4cc: lea rax, [r9 + r12]
    rax = v8396;

    // 0x180eee4d0: sub rdi, rax
    rdi = t239;

    // 0x180eee4d3: add rax, rbx
    rax = v8443;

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
    r10 = t240;

    // 0x180eee4ef: mov r12, qword ptr [rbp - 0x10]
    r12 = v6543;

    // 0x180eee4f3: imul rcx, r12
    rcx = v8435;

    // 0x180eee4fa: sub rdi, rcx
    rdi = t241;

    // 0x180eee4fd: sub r10, rcx
    r10 = t242;

    // 0x180eee503: mov r15, qword ptr [rbp - 0x58]
    r15 = v6706;

    // 0x180eee50b: add rax, rdi
    rax = v8517;

    // 0x180eee50e: sub r10, rdi
    r10 = v8533;

    // 0x180eee511: sub rsi, rdi
    rsi = v8541;

    // 0x180eee519: add rax, r10
    rax = v8555;

    // 0x180eee51c: sub rsi, r10
    rsi = v8571;

    // 0x180eee530: add rcx, rax
    rcx = v8583;

    // 0x180eee533: mov rdi, qword ptr [rbp - 0x118]
    rdi = v2925;

    // 0x180eee53a: mov r10, qword ptr [rbp - 0xb0]
    r10 = v7792;

    // 0x180eee541: sub rdi, r10
    rdi = t243;

    // 0x180eee54e: lea rsi, [rdi + rbx]
    rsi = t244;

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

    // 0x180eee58d: imul r8, r13
    r8 = v8696;

    // 0x180eee591: add rsi, r8
    rsi = v8704;

    // 0x180eee594: sub rdi, rsi
    rdi = t245;

    // 0x180eee597: lea rsi, [rdi + rbx]
    rsi = t246;

    // 0x180eee59b: imul rsi, r12
    rsi = v8724;

    // 0x180eee59f: mov r11, r12
    r11 = v8511;

    // 0x180eee5a2: sub rdi, rsi
    rdi = t247;

    // 0x180eee5af: add r9, rdi
    r9 = t248;

    // 0x180eee5b6: mov r13, qword ptr [rbp - 0x60]
    r13 = v4885;

    // 0x180eee5ba: mov r10, r13
    r10 = v8754;

    // 0x180eee5bd: sub r10, rax
    r10 = t249;

    // 0x180eee5c0: sub r10, r8
    r10 = t250;

    // 0x180eee5c3: sub r10, rsi
    r10 = t251;

    // 0x180eee5c6: sub r10, r9
    r10 = v8774;

    // 0x180eee5c9: add r10, rbx
    r10 = t252;

    // 0x180eee5cf: add r8, rsi
    r8 = t253;

    // 0x180eee5d2: add r8, r9
    r8 = v8806;

    // 0x180eee5df: add rax, r8
    rax = t254;

    // 0x180eee5e6: add rax, r10
    rax = v8824;

    // 0x180eee5e9: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v2942;

    // 0x180eee5f0: mov r10, qword ptr [rbp - 0xa0]
    r10 = v7832;

    // 0x180eee5f7: sub rdi, r10
    rdi = t255;

    // 0x180eee604: add rsi, rdi
    rsi = t256;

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
    rax = v8549;

    // 0x180eee653: or rax, rcx
    rax = v8936;

    // 0x180eee656: or rax, r11
    rax = v8730;

    // 0x180eee659: or rax, r14
    rax = v8959;

    // 0x180eee65c: imul rax, rsi
    rax = v8858;

    // 0x180eee66d: add r9, rax
    r9 = t257;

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

    // 0x180eee6f9: imul r14, rax
    r14 = 0x0;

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
    r9 = t258;

    // 0x180eee78b: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2863;

    // 0x180eee792: mov ebx, dword ptr [rbp - 0xd8]
    rbx = t259;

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
    rsi = t260;

    // 0x180eee7fe: imul rsi, rdx
    rsi = t261;

    // 0x180eee802: mov rcx, rsi
    rcx = v9436;

    // 0x180eee805: shr rcx, 0x3c
    rcx = t262;

    // 0x180eee809: mov rax, rsi
    rax = v9436;

    // 0x180eee80c: shr rax, 0x20
    rax = t263;

    // 0x180eee810: shr rax, cl
    rax = t264;

    // 0x180eee813: xor esi, eax
    rsi = t265;

    // 0x180eee81f: xor r8, rax
    r8 = t266;

    // 0x180eee822: imul r8, rax
    r8 = t267;

    // 0x180eee826: mov rcx, r8
    rcx = v9482;

    // 0x180eee829: shr rcx, 0x3c
    rcx = t268;

    // 0x180eee82d: mov rdi, r8
    rdi = v9482;

    // 0x180eee830: shr rdi, 0x20
    rdi = t269;

    // 0x180eee834: shr rdi, cl
    rdi = t270;

    // 0x180eee837: imul edx, esi
    rdx = t271;

    // 0x180eee83a: xor r8d, edi
    r8 = t272;

    // 0x180eee83d: imul eax, r8d
    rax = t273;

    // 0x180eee841: xor eax, edx
    rax = t274;

    // 0x180eee843: mov ecx, eax
    rcx = t274;

    // 0x180eee845: xor cl, 0xdb
    rcx = t275;

    // 0x180eee848: add cl, 0x5b
    rcx = t276;

    // 0x180eee84b: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3664;

    // 0x180eee84f: mov edx, esi
    rdx = t277;

    // 0x180eee851: shl edx, cl
    rdx = t278;

    // 0x180eee853: xor edx, esi
    rdx = t279;

    // 0x180eee855: xor al, 0xaf
    rax = t280;

    // 0x180eee857: add al, 0x4b
    rax = t281;

    // 0x180eee859: mov esi, edx
    rsi = t279;

    // 0x180eee85b: mov ecx, eax
    rcx = t282;

    // 0x180eee85d: shr esi, cl
    rsi = t283;

    // 0x180eee85f: xor esi, edx
    rsi = t284;

    // 0x180eee86b: imul rax, rsi
    rax = t285;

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

    // 0x180eee8a1: imul rax, rdi
    rax = v9654;

    // 0x180eee8a5: mov r9, qword ptr [rbp - 0x1d0]
    r9 = v2818;

    // 0x180eee8c0: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7171;

    // 0x180eee8c7: sub rdx, rax
    rdx = t286;

    // 0x180eee8ca: sub rdx, rcx
    rdx = v9694;

    // 0x180eee8cd: mov rsi, rdx
    rsi = v9702;

    // 0x180eee8da: add rdx, rsi
    rdx = t287;

    // 0x180eee8e4: add rax, rcx
    rax = v9722;

    // 0x180eee8f8: add rcx, rdx
    rcx = v9740;

    // 0x180eee915: mov r8, qword ptr [rbp - 0x78]
    r8 = v3139;

    // 0x180eee919: imul r11, r8
    r11 = 0x0;

    // 0x180eee935: add rcx, r8
    rcx = v9795;

    // 0x180eee938: imul rcx, qword ptr [rbp - 0x50]
    rcx = 0x0;

    // 0x180eee93d: sub r8, rcx
    r8 = v9791;

    // 0x180eee94a: lea rdx, [r8 + rax]
    rdx = v9817;

    // 0x180eee94e: imul rdx, qword ptr [rbp - 0x28]
    rdx = v9819;

    // 0x180eee963: imul rsi, rdi
    rsi = v9835;

    // 0x180eee97e: imul rdi, r15
    rdi = 0x0;

    // 0x180eee982: sub r8, rdi
    r8 = v9847;

    // 0x180eee98d: sub r8, rax
    r8 = v9877;

    // 0x180eee990: mov r10, r8
    r10 = v9897;

    // 0x180eee9a0: imul r8, rbx
    r8 = 0x0;

    // 0x180eee9a4: mov r10, r11
    r10 = v9785;

    // 0x180eee9a7: add r10, r9
    r10 = v9668;

    // 0x180eee9aa: add r10, rcx
    r10 = v9923;

    // 0x180eee9b3: add r10, rdi
    r10 = v9947;

    // 0x180eee9b6: add r10, rax
    r10 = v9955;

    // 0x180eee9b9: add r10, r8
    r10 = v9963;

    // 0x180eee9d4: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1803ea2f6: mov rbp, qword ptr [r12 + 0x198]
    rbp = v9752;

    // 0x1803ea2fe: mov rax, qword ptr [r12 + 0x78]
    rax = v8613;

    // 0x18039f54c: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xf5;
    *(uint64_t*)0x7fff001fee38 = 0x18039f551;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t288;
    *(uint8_t*)0x7fff001fee4e = t289;
    *(uint8_t*)0x7fff001fee4d = t290;
    *(uint8_t*)0x7fff001fee4c = t291;
    *(uint8_t*)0x7fff001fee4b = t292;
    *(uint8_t*)0x7fff001fee4a = t293;
    *(uint8_t*)0x7fff001fee49 = t294;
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
    *(uint8_t*)0x7fff001fee7f = t295;
    *(uint8_t*)0x7fff001fee7e = t296;
    *(uint8_t*)0x7fff001fee7d = t297;
    *(uint8_t*)0x7fff001fee7c = t298;
    *(uint8_t*)0x7fff001fee7b = t299;
    *(uint8_t*)0x7fff001fee7a = t300;
    *(uint8_t*)0x7fff001fee79 = t301;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t302;
    *(uint8_t*)0x7fff001fee26 = t303;
    *(uint8_t*)0x7fff001fee25 = t304;
    *(uint8_t*)0x7fff001fee24 = t305;
    *(uint8_t*)0x7fff001fee23 = t306;
    *(uint8_t*)0x7fff001fee22 = t307;
    *(uint8_t*)0x7fff001fee21 = t308;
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
    *(uint8_t*)0x7fff001feebf = t309;
    *(uint8_t*)0x7fff001feebe = t310;
    *(uint8_t*)0x7fff001feebd = t311;
    *(uint8_t*)0x7fff001feebc = t312;
    *(uint8_t*)0x7fff001feebb = t313;
    *(uint8_t*)0x7fff001feeba = t314;
    *(uint8_t*)0x7fff001feeb9 = t315;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t316;
    *(uint8_t*)0x7fff001feec6 = t317;
    *(uint8_t*)0x7fff001feec5 = t318;
    *(uint8_t*)0x7fff001feec4 = t319;
    *(uint8_t*)0x7fff001feec3 = t320;
    *(uint8_t*)0x7fff001feec2 = t321;
    *(uint8_t*)0x7fff001feec1 = t322;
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
    *(uint8_t*)0x7fff001feee7 = t323;
    *(uint8_t*)0x7fff001feee6 = t324;
    *(uint8_t*)0x7fff001feee5 = t325;
    *(uint8_t*)0x7fff001feee4 = t326;
    *(uint8_t*)0x7fff001feee3 = t327;
    *(uint8_t*)0x7fff001feee2 = t328;
    *(uint8_t*)0x7fff001feee1 = t329;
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
    *(uint8_t*)0x7fff001feeff = t330;
    *(uint8_t*)0x7fff001feefe = t331;
    *(uint8_t*)0x7fff001feefd = t332;
    *(uint8_t*)0x7fff001feefc = t333;
    *(uint8_t*)0x7fff001feefb = t334;
    *(uint8_t*)0x7fff001feefa = t335;
    *(uint8_t*)0x7fff001feef9 = t336;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t337;
    *(uint8_t*)0x7fff001fef0e = t338;
    *(uint8_t*)0x7fff001fef0d = t339;
    *(uint8_t*)0x7fff001fef0c = t340;
    *(uint8_t*)0x7fff001fef0b = t341;
    *(uint8_t*)0x7fff001fef0a = t342;
    *(uint8_t*)0x7fff001fef09 = t343;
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
    *(uint8_t*)0x7fff001fef37 = t344;
    *(uint8_t*)0x7fff001fef36 = t345;
    *(uint8_t*)0x7fff001fef35 = t346;
    *(uint8_t*)0x7fff001fef34 = t347;
    *(uint8_t*)0x7fff001fef33 = t348;
    *(uint8_t*)0x7fff001fef32 = t349;
    *(uint8_t*)0x7fff001fef31 = t350;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t351;
    *(uint8_t*)0x7fff001fef66 = t352;
    *(uint8_t*)0x7fff001fef65 = t353;
    *(uint8_t*)0x7fff001fef64 = t354;
    *(uint8_t*)0x7fff001fef63 = t355;
    *(uint8_t*)0x7fff001fef62 = t356;
    *(uint8_t*)0x7fff001fef61 = t357;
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
    *(uint8_t*)0x7fff001fef7f = t358;
    *(uint8_t*)0x7fff001fef7e = t359;
    *(uint8_t*)0x7fff001fef7d = t360;
    *(uint8_t*)0x7fff001fef7c = t361;
    *(uint8_t*)0x7fff001fef7b = t362;
    *(uint8_t*)0x7fff001fef7a = t363;
    *(uint8_t*)0x7fff001fef79 = t364;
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
    *(uint8_t*)0x7fff001fefbf = t365;
    *(uint8_t*)0x7fff001fefbe = t366;
    *(uint8_t*)0x7fff001fefbd = t367;
    *(uint8_t*)0x7fff001fefbc = t368;
    *(uint8_t*)0x7fff001fefbb = t369;
    *(uint8_t*)0x7fff001fefba = t370;
    *(uint8_t*)0x7fff001fefb9 = t371;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039f55b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180151e11: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180151e22: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180eed2ce: push rbp
    *(uint8_t*)0x7fff001fee37 = t365;
    *(uint8_t*)0x7fff001fee36 = t366;
    *(uint8_t*)0x7fff001fee35 = t367;
    *(uint8_t*)0x7fff001fee34 = t368;
    *(uint8_t*)0x7fff001fee33 = t369;
    *(uint8_t*)0x7fff001fee32 = t370;
    *(uint8_t*)0x7fff001fee31 = t371;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180eed2dd: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0xa0;
    *(uint8_t*)0x7fff001fed16 = 0x88;
    *(uint8_t*)0x7fff001fed15 = 0xb8;
    *(uint8_t*)0x7fff001fed14 = 0x79;
    *(uint8_t*)0x7fff001fed13 = 0x9f;
    *(uint8_t*)0x7fff001fed12 = 0x1c;
    *(uint8_t*)0x7fff001fed11 = 0x9;
    *(uint64_t*)0x7fff001fed10 = v2792;

    // 0x180eed2e9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t372;
    *(uint8_t*)0x7fff001fedf6 = t373;
    *(uint8_t*)0x7fff001fedf5 = t374;
    *(uint8_t*)0x7fff001fedf4 = t375;
    *(uint8_t*)0x7fff001fedf3 = t376;
    *(uint8_t*)0x7fff001fedf2 = t377;
    *(uint8_t*)0x7fff001fedf1 = t378;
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
    *(uint8_t*)0x7fff001fed27 = t379;
    *(uint8_t*)0x7fff001fed26 = t380;
    *(uint8_t*)0x7fff001fed25 = t381;
    *(uint8_t*)0x7fff001fed24 = t382;
    *(uint8_t*)0x7fff001fed23 = t383;
    *(uint8_t*)0x7fff001fed22 = t384;
    *(uint8_t*)0x7fff001fed21 = t385;
    *(uint64_t*)0x7fff001fed20 = v2831;

    // 0x180eed319: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf9cc13817cc19bbe;

    // 0x180eed33a: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2871;

    // 0x180eed370: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t386;
    *(uint8_t*)0x7fff001fed1e = t387;
    *(uint8_t*)0x7fff001fed1d = t388;
    *(uint8_t*)0x7fff001fed1c = t389;
    *(uint8_t*)0x7fff001fed1b = t390;
    *(uint8_t*)0x7fff001fed1a = t391;
    *(uint8_t*)0x7fff001fed19 = t392;
    *(uint64_t*)0x7fff001fed18 = v2925;

    // 0x180eed383: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t393;
    *(uint8_t*)0x7fff001fed3e = t394;
    *(uint8_t*)0x7fff001fed3d = t395;
    *(uint8_t*)0x7fff001fed3c = t396;
    *(uint8_t*)0x7fff001fed3b = t397;
    *(uint8_t*)0x7fff001fed3a = t398;
    *(uint8_t*)0x7fff001fed39 = t399;
    *(uint64_t*)0x7fff001fed38 = v2942;

    // 0x180eed392: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t400;
    *(uint8_t*)0x7fff001fee26 = t401;
    *(uint8_t*)0x7fff001fee25 = t402;
    *(uint8_t*)0x7fff001fee24 = t403;
    *(uint8_t*)0x7fff001fee23 = t404;
    *(uint8_t*)0x7fff001fee22 = t405;
    *(uint8_t*)0x7fff001fee21 = t406;
    *(uint64_t*)0x7fff001fee20 = v2955;

    // 0x180eed39e: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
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
    *(uint8_t*)0x7fff001fedef = t407;
    *(uint8_t*)0x7fff001fedee = t408;
    *(uint8_t*)0x7fff001feded = t409;
    *(uint8_t*)0x7fff001fedec = t410;
    *(uint8_t*)0x7fff001fedeb = t411;
    *(uint8_t*)0x7fff001fedea = t412;
    *(uint8_t*)0x7fff001fede9 = t413;
    *(uint64_t*)0x7fff001fede8 = v3041;

    // 0x180eed414: cmp rdx, rsi
    *(bytes<0>*)<sym> = v3061;

    // 0x180eed417: adc ecx, r15d
    *(bytes<0>*)<sym> = t414;

    // 0x180eed43e: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3139;

    // 0x180eed44f: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3163;

    // 0x180eed474: cmp r10, r9
    *(bytes<0>*)<sym> = 0x3f1213d7f2bf8041;

    // 0x180eed47e: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3221;

    // 0x180eed492: cmp r10, r9
    *(bytes<0>*)<sym> = 0x3f1213d7f2bf8042;

    // 0x180eed4b3: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v3161;

    // 0x180eed4b7: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v3289;

    // 0x180eed4d5: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3253;

    // 0x180eed515: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t415;
    *(uint8_t*)0x7fff001fede6 = t416;
    *(uint8_t*)0x7fff001fede5 = t417;
    *(uint8_t*)0x7fff001fede4 = t418;
    *(uint8_t*)0x7fff001fede3 = t419;
    *(uint8_t*)0x7fff001fede2 = t420;
    *(uint8_t*)0x7fff001fede1 = t421;
    *(uint64_t*)0x7fff001fede0 = v3411;

    // 0x180eed51c: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3430;

    // 0x180eed520: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2863;

    // 0x180eed52b: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3459;

    // 0x180eed549: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3485;

    // 0x180eed559: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3506;

    // 0x180eed586: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3405;

    // 0x180eed5a4: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t422;
    *(uint8_t*)0x7fff001fee16 = t423;
    *(uint8_t*)0x7fff001fee15 = t424;
    *(uint8_t*)0x7fff001fee14 = t425;
    *(uint8_t*)0x7fff001fee13 = t426;
    *(uint8_t*)0x7fff001fee12 = t427;
    *(uint8_t*)0x7fff001fee11 = t428;
    *(uint64_t*)0x7fff001fee10 = v3596;

    // 0x180eed5ac: cmp r13, qword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t429;

    // 0x180eed5b0: adc ecx, r15d
    *(bytes<0>*)<sym> = t430;

    // 0x180eed5cf: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t431;
    *(uint8_t*)0x7fff001fedee = t432;
    *(uint8_t*)0x7fff001feded = t433;
    *(uint8_t*)0x7fff001fedec = t434;
    *(uint8_t*)0x7fff001fedeb = t435;
    *(uint8_t*)0x7fff001fedea = t436;
    *(uint8_t*)0x7fff001fede9 = t437;
    *(uint64_t*)0x7fff001fede8 = v3664;

    // 0x180eed5de: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x68;
    *(uint8_t*)0x7fff001fed7e = 0x35;
    *(uint8_t*)0x7fff001fed7d = 0x14;
    *(uint8_t*)0x7fff001fed7c = 0x8;
    *(uint8_t*)0x7fff001fed7b = 0x81;
    *(uint8_t*)0x7fff001fed7a = 0x4c;
    *(uint8_t*)0x7fff001fed79 = 0x18;
    *(uint64_t*)0x7fff001fed78 = v2844;

    // 0x180eed5ee: mov dword ptr [rbp - 0xa8], ecx
    *(uint32_t*)0x7fff001fed88 = 0x82;

    // 0x180eed5fa: lea edx, [r14 + rsi]
    *(bytes<0>*)<sym> = t438;

    // 0x180eed610: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t439;
    *(uint8_t*)0x7fff001fed86 = t440;
    *(uint8_t*)0x7fff001fed85 = t441;
    *(uint8_t*)0x7fff001fed84 = t442;
    *(uint8_t*)0x7fff001fed83 = t443;
    *(uint8_t*)0x7fff001fed82 = t444;
    *(uint8_t*)0x7fff001fed81 = t445;
    *(uint64_t*)0x7fff001fed80 = v3756;

    // 0x180eed617: mov r9d, ecx
    *(bytes<0>*)<sym> = t446;

    // 0x180eed621: mov qword ptr [rbp - 0x1a8], r12
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x7f;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x1f;
    *(uint8_t*)0x7fff001fec89 = 0xee;
    *(uint64_t*)0x7fff001fec88 = v2673;

    // 0x180eed637: mov eax, esi
    *(bytes<0>*)<sym> = t438;

    // 0x180eed639: and eax, ebx
    *(bytes<0>*)<sym> = t447;

    // 0x180eed63b: and r10d, ebx
    *(bytes<0>*)<sym> = t448;

    // 0x180eed63e: and edx, ebx
    *(bytes<0>*)<sym> = t448;

    // 0x180eed647: mov edi, esi
    *(bytes<0>*)<sym> = t438;

    // 0x180eed649: shr edi, 0xd
    *(bytes<0>*)<sym> = t449;

    // 0x180eed650: and edi, ebx
    *(bytes<0>*)<sym> = t450;

    // 0x180eed655: cmp ax, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180eed65f: cmp dx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180eed66c: and r10d, ebx
    *(bytes<0>*)<sym> = t450;

    // 0x180eed675: and ebx, r15d
    *(bytes<0>*)<sym> = t451;

    // 0x180eed678: shl r15d, 0xd
    *(bytes<0>*)<sym> = t452;

    // 0x180eed67c: or r15d, edx
    *(bytes<0>*)<sym> = t453;

    // 0x180eed68a: mov edx, eax
    *(bytes<0>*)<sym> = t454;

    // 0x180eed68c: shr edx, 0x1a
    *(bytes<0>*)<sym> = t455;

    // 0x180eed696: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t456;
    *(uint8_t*)0x7fff001fed96 = t457;
    *(uint8_t*)0x7fff001fed95 = t458;
    *(uint8_t*)0x7fff001fed94 = t459;
    *(uint8_t*)0x7fff001fed93 = t460;
    *(uint8_t*)0x7fff001fed92 = t461;
    *(uint8_t*)0x7fff001fed91 = t462;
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

    // 0x180eed6ec: test r9d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180eed707: movzx eax, dl
    *(bytes<0>*)<sym> = t463;
    *(bytes<0>*)<sym> = t464;

    // 0x180eed70a: shl eax, 0x1a
    *(bytes<0>*)<sym> = t465;

    // 0x180eed70d: and r15d, 0x3ffffff
    *(bytes<0>*)<sym> = t466;

    // 0x180eed714: sub r15d, r12d
    *(bytes<0>*)<sym> = t467;

    // 0x180eed717: add eax, r15d
    *(bytes<0>*)<sym> = t468;

    // 0x180eed71a: add eax, 0x2fb4f57e
    *(bytes<0>*)<sym> = t469;

    // 0x180eed732: mov dword ptr [r13 + rcx], eax
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint8_t*)0x10 = 0x0;
    *(uint32_t*)0x10 = 0x0;

    // 0x180eed770: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t470;
    *(uint8_t*)0x7fff001fee0e = t471;
    *(uint8_t*)0x7fff001fee0d = t472;
    *(uint8_t*)0x7fff001fee0c = t473;
    *(uint8_t*)0x7fff001fee0b = t474;
    *(uint8_t*)0x7fff001fee0a = t475;
    *(uint8_t*)0x7fff001fee09 = t476;
    *(uint64_t*)0x7fff001fee08 = v4298;

    // 0x180eed79e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t477;
    *(uint8_t*)0x7fff001fee1e = t478;
    *(uint8_t*)0x7fff001fee1d = t479;
    *(uint8_t*)0x7fff001fee1c = t480;
    *(uint8_t*)0x7fff001fee1b = t481;
    *(uint8_t*)0x7fff001fee1a = t482;
    *(uint8_t*)0x7fff001fee19 = t483;
    *(uint64_t*)0x7fff001fee18 = v4358;

    // 0x180eed7b9: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4379;

    // 0x180eed840: mov dword ptr [rbp - 0x98], edx
    *(uint32_t*)0x7fff001fed98 = 0x814c0000;

    // 0x180eed874: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180eed8ac: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v4512;

    // 0x180eed8bc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180eed8c5: mov dword ptr [rbp - 0xe4], ebx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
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
    *(uint8_t*)0x7fff001fedd7 = t484;
    *(uint8_t*)0x7fff001fedd6 = t485;
    *(uint8_t*)0x7fff001fedd5 = t486;
    *(uint8_t*)0x7fff001fedd4 = t487;
    *(uint8_t*)0x7fff001fedd3 = t488;
    *(uint8_t*)0x7fff001fedd2 = t489;
    *(uint8_t*)0x7fff001fedd1 = t490;
    *(uint64_t*)0x7fff001fedd0 = v4885;

    // 0x180eeda00: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t491;
    *(uint8_t*)0x7fff001fedb6 = t492;
    *(uint8_t*)0x7fff001fedb5 = t493;
    *(uint8_t*)0x7fff001fedb4 = t494;
    *(uint8_t*)0x7fff001fedb3 = t495;
    *(uint8_t*)0x7fff001fedb2 = t496;
    *(uint8_t*)0x7fff001fedb1 = t497;
    *(uint64_t*)0x7fff001fedb0 = v4981;

    // 0x180eeda3f: mov r11d, ecx
    *(bytes<0>*)<sym> = t498;

    // 0x180eeda42: mov dword ptr [rbp - 0xe0], ecx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = t499;
    *(uint32_t*)0x7fff001fed50 = t498;

    // 0x180eeda83: cmp r10, rax
    *(bytes<0>*)<sym> = t500;

    // 0x180eeda89: mov esi, ecx
    *(bytes<0>*)<sym> = t501;

    // 0x180eeda8b: mov dword ptr [rbp - 0xdc], ecx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = t502;
    *(uint32_t*)0x7fff001fed54 = t501;

    // 0x180eedab0: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t503;
    *(uint8_t*)0x7fff001fec9e = t504;
    *(uint8_t*)0x7fff001fec9d = t505;
    *(uint8_t*)0x7fff001fec9c = t506;
    *(uint8_t*)0x7fff001fec9b = t507;
    *(uint8_t*)0x7fff001fec9a = t508;
    *(uint8_t*)0x7fff001fec99 = t509;
    *(uint64_t*)0x7fff001fec98 = v5252;

    // 0x180eedae2: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x10;
    *(uint64_t*)0x7fff001fecc0 = v5301;

    // 0x180eedb45: and ecx, esi
    *(bytes<0>*)<sym> = t510;

    // 0x180eedb47: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t511;
    *(uint8_t*)0x7fff001fedfe = t512;
    *(uint8_t*)0x7fff001fedfd = t513;
    *(uint8_t*)0x7fff001fedfc = t514;
    *(uint8_t*)0x7fff001fedfb = t515;
    *(uint8_t*)0x7fff001fedfa = t516;
    *(uint8_t*)0x7fff001fedf9 = t517;
    *(uint64_t*)0x7fff001fedf8 = v5411;

    // 0x180eedb6a: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xec;
    *(uint64_t*)0x7fff001fecc8 = v5465;

    // 0x180eedb78: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xec;
    *(uint64_t*)0x7fff001fecd0 = v5482;

    // 0x180eedc05: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xf0;
    *(uint64_t*)0x7fff001fecd8 = v5624;

    // 0x180eedc8f: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5774;

    // 0x180eedcea: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5887;

    // 0x180eedcf5: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5902;

    // 0x180eedd16: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5931;

    // 0x180eedd5b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd2384489196c0b57;

    // 0x180eedd69: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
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

    // 0x180eeddf1: mov byte ptr [rbp - 2], dil
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180eede2f: mov word ptr [rcx + r10], r11w
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint16_t*)0x14 = 0x0;

    // 0x180eede4b: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0xb4;
    *(uint8_t*)0x7fff001fecae = 0xe0;
    *(uint8_t*)0x7fff001fecad = 0xd4;
    *(uint8_t*)0x7fff001fecac = 0x67;
    *(uint8_t*)0x7fff001fecab = 0x98;
    *(uint8_t*)0x7fff001fecaa = 0xf;
    *(uint8_t*)0x7fff001feca9 = 0x3;
    *(uint64_t*)0x7fff001feca8 = v6285;

    // 0x180eede56: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180eede89: mov eax, r10d
    *(bytes<0>*)<sym> = t518;

    // 0x180eede9c: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0xd;
    *(uint8_t*)0x7fff001fecb6 = 0xbd;
    *(uint8_t*)0x7fff001fecb5 = 0x27;
    *(uint8_t*)0x7fff001fecb4 = 0x87;
    *(uint8_t*)0x7fff001fecb3 = 0x79;
    *(uint8_t*)0x7fff001fecb2 = 0xa1;
    *(uint8_t*)0x7fff001fecb1 = 0x26;
    *(uint64_t*)0x7fff001fecb0 = v6379;

    // 0x180eedea7: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180eeded8: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0xe8;
    *(uint8_t*)0x7fff001fed9e = 0xb7;
    *(uint8_t*)0x7fff001fed9d = 0x2c;
    *(uint8_t*)0x7fff001fed9c = 0x6e;
    *(uint8_t*)0x7fff001fed9b = 0xa8;
    *(uint8_t*)0x7fff001fed9a = 0x77;
    *(uint8_t*)0x7fff001fed99 = 0x26;
    *(uint64_t*)0x7fff001fed98 = v6452;

    // 0x180eedeee: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6481;

    // 0x180eedf20: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6543;

    // 0x180eedf2c: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x48;
    *(uint8_t*)0x7fff001fecf6 = 0xe0;
    *(uint8_t*)0x7fff001fecf5 = 0x11;
    *(uint8_t*)0x7fff001fecf4 = 0xb3;
    *(uint8_t*)0x7fff001fecf3 = 0x3a;
    *(uint8_t*)0x7fff001fecf2 = 0xd;
    *(uint8_t*)0x7fff001fecf1 = 0x62;
    *(uint64_t*)0x7fff001fecf0 = v6565;

    // 0x180eedfb4: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6706;

    // 0x180eedfbc: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6724;

    // 0x180eedfd7: cmp rdx, rax
    *(bytes<0>*)<sym> = t519;

    // 0x180eedfde: mov dword ptr [rbp - 0xd8], r14d
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = t520;
    *(uint32_t*)0x7fff001fed58 = t521;

    // 0x180eee024: cmp rdi, rax
    *(bytes<0>*)<sym> = t522;

    // 0x180eee02b: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v6853;

    // 0x180eee06c: mov byte ptr [rcx + r15], r12b
    *(uint8_t*)0x16 = 0x0;

    // 0x180eee077: mov eax, r14d
    *(bytes<0>*)<sym> = t521;

    // 0x180eee094: cmp rdi, rax
    *(bytes<0>*)<sym> = t523;

    // 0x180eee09a: mov r14d, ecx
    *(bytes<0>*)<sym> = t524;

    // 0x180eee09d: mov dword ptr [rbp - 0xd4], ecx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = t525;
    *(uint32_t*)0x7fff001fed5c = t524;

    // 0x180eee0dd: mov qword ptr [r15 + r9], rcx
    *(uint64_t*)0x7fff001fec58 = v7024;

    // 0x180eee0f6: mov qword ptr [r15 + rcx], r9
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x7f;
    *(uint8_t*)0x7fff001fec5c = 0xff;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x1f;
    *(uint8_t*)0x7fff001fec59 = 0xf0;
    *(uint64_t*)0x7fff001fec58 = v7043;

    // 0x180eee155: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t526;
    *(uint8_t*)0x7fff001feda6 = t527;
    *(uint8_t*)0x7fff001feda5 = t528;
    *(uint8_t*)0x7fff001feda4 = t529;
    *(uint8_t*)0x7fff001feda3 = t530;
    *(uint8_t*)0x7fff001feda2 = t531;
    *(uint8_t*)0x7fff001feda1 = t532;
    *(uint64_t*)0x7fff001feda0 = v7171;

    // 0x180eee16b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7215;

    // 0x180eee1c0: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0xe9;
    *(uint8_t*)0x7fff001fee06 = 0xf5;
    *(uint8_t*)0x7fff001fee05 = 0x4c;
    *(uint8_t*)0x7fff001fee04 = 0x85;
    *(uint8_t*)0x7fff001fee03 = 0x90;
    *(uint8_t*)0x7fff001fee02 = 0xc2;
    *(uint8_t*)0x7fff001fee01 = 0x4b;
    *(uint64_t*)0x7fff001fee00 = v7330;

    // 0x180eee1e9: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x1e;
    *(uint8_t*)0x7fff001fedb6 = 0xac;
    *(uint8_t*)0x7fff001fedb5 = 0x36;
    *(uint8_t*)0x7fff001fedb4 = 0xa2;
    *(uint8_t*)0x7fff001fedb3 = 0x46;
    *(uint8_t*)0x7fff001fedb2 = 0x9;
    *(uint8_t*)0x7fff001fedb1 = 0x4;
    *(uint64_t*)0x7fff001fedb0 = v7363;

    // 0x180eee1f4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t533;
    *(uint8_t*)0x7fff001fedf6 = t534;
    *(uint8_t*)0x7fff001fedf5 = t535;
    *(uint8_t*)0x7fff001fedf4 = t536;
    *(uint8_t*)0x7fff001fedf3 = t537;
    *(uint8_t*)0x7fff001fedf2 = t538;
    *(uint8_t*)0x7fff001fedf1 = t539;
    *(uint64_t*)0x7fff001fedf0 = v7383;

    // 0x180eee200: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7404;

    // 0x180eee21a: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x1e;
    *(uint8_t*)0x7fff001fedae = 0xac;
    *(uint8_t*)0x7fff001fedad = 0x36;
    *(uint8_t*)0x7fff001fedac = 0xa2;
    *(uint8_t*)0x7fff001fedab = 0x46;
    *(uint8_t*)0x7fff001fedaa = 0x9;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v7430;

    // 0x180eee22f: mov esi, ecx
    *(bytes<0>*)<sym> = t540;

    // 0x180eee231: shr esi, 6
    *(bytes<0>*)<sym> = t541;

    // 0x180eee234: mov eax, ecx
    *(bytes<0>*)<sym> = t540;

    // 0x180eee236: shr eax, 0x13
    *(bytes<0>*)<sym> = t542;

    // 0x180eee239: xor eax, esi
    *(bytes<0>*)<sym> = t543;

    // 0x180eee23b: mov edi, ecx
    *(bytes<0>*)<sym> = t540;

    // 0x180eee23d: shr edi, 0xb
    *(bytes<0>*)<sym> = t544;

    // 0x180eee240: mov esi, ecx
    *(bytes<0>*)<sym> = t540;

    // 0x180eee242: shr esi, 0x18
    *(bytes<0>*)<sym> = t545;

    // 0x180eee245: xor esi, edi
    *(bytes<0>*)<sym> = t546;

    // 0x180eee247: xor eax, esi
    *(bytes<0>*)<sym> = t547;

    // 0x180eee249: mov esi, ecx
    *(bytes<0>*)<sym> = t540;

    // 0x180eee24b: shr esi, 3
    *(bytes<0>*)<sym> = t548;

    // 0x180eee24e: xor edi, esi
    *(bytes<0>*)<sym> = t549;

    // 0x180eee250: mov ebx, ecx
    *(bytes<0>*)<sym> = t540;

    // 0x180eee252: shr ebx, 0x10
    *(bytes<0>*)<sym> = t550;

    // 0x180eee255: xor ebx, edi
    *(bytes<0>*)<sym> = t551;

    // 0x180eee257: mov edi, ecx
    *(bytes<0>*)<sym> = t540;

    // 0x180eee259: shr edi, 0xf
    *(bytes<0>*)<sym> = t552;

    // 0x180eee260: mov r8d, ecx
    *(bytes<0>*)<sym> = t540;

    // 0x180eee266: shr r8d, 0x1c
    *(bytes<0>*)<sym> = t553;

    // 0x180eee27c: lea edi, [r11*4]
    *(bytes<0>*)<sym> = t554;

    // 0x180eee28a: movzx edi, cl
    *(bytes<0>*)<sym> = t555;
    *(bytes<0>*)<sym> = t556;

    // 0x180eee28d: shl edi, 8
    *(bytes<0>*)<sym> = t557;

    // 0x180eee290: movzx r13d, al
    *(bytes<0>*)<sym> = t558;
    *(bytes<0>*)<sym> = t559;

    // 0x180eee294: or r13d, edi
    *(bytes<0>*)<sym> = t560;

    // 0x180eee297: mov eax, r11d
    *(bytes<0>*)<sym> = t561;

    // 0x180eee29a: shr eax, 0x14
    *(bytes<0>*)<sym> = t562;

    // 0x180eee29d: xor eax, esi
    *(bytes<0>*)<sym> = t563;

    // 0x180eee29f: mov esi, r11d
    *(bytes<0>*)<sym> = t561;

    // 0x180eee2a2: shr esi, 8
    *(bytes<0>*)<sym> = t564;

    // 0x180eee2a5: mov edi, r11d
    *(bytes<0>*)<sym> = t561;

    // 0x180eee2a8: shr edi, 7
    *(bytes<0>*)<sym> = t565;

    // 0x180eee2ab: xor edi, esi
    *(bytes<0>*)<sym> = t566;

    // 0x180eee2ad: xor edi, eax
    *(bytes<0>*)<sym> = t567;

    // 0x180eee2fe: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x79;
    *(uint8_t*)0x7fff001fed86 = 0x86;
    *(uint8_t*)0x7fff001fed85 = 0xd7;
    *(uint8_t*)0x7fff001fed84 = 0x42;
    *(uint8_t*)0x7fff001fed83 = 0xd2;
    *(uint8_t*)0x7fff001fed82 = 0x36;
    *(uint8_t*)0x7fff001fed81 = 0xd8;
    *(uint64_t*)0x7fff001fed80 = v7792;

    // 0x180eee312: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x75;
    *(uint8_t*)0x7fff001fed8e = 0x52;
    *(uint8_t*)0x7fff001fed8d = 0xff;
    *(uint8_t*)0x7fff001fed8c = 0x49;
    *(uint8_t*)0x7fff001fed8b = 0x38;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x2e;
    *(uint64_t*)0x7fff001fed88 = v7812;

    // 0x180eee326: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0xd9;
    *(uint8_t*)0x7fff001fed96 = 0xcf;
    *(uint8_t*)0x7fff001fed95 = 0x84;
    *(uint8_t*)0x7fff001fed94 = 0x2f;
    *(uint8_t*)0x7fff001fed93 = 0xeb;
    *(uint8_t*)0x7fff001fed92 = 0x8f;
    *(uint8_t*)0x7fff001fed91 = 0x62;
    *(uint64_t*)0x7fff001fed90 = v7832;

    // 0x180eee345: movzx r11d, r11b
    *(bytes<0>*)<sym> = t568;
    *(bytes<0>*)<sym> = t569;

    // 0x180eee349: shl r11d, 0x10
    *(bytes<0>*)<sym> = t570;

    // 0x180eee34d: movzx r13d, r13w
    *(bytes<0>*)<sym> = t571;
    *(bytes<0>*)<sym> = t572;

    // 0x180eee351: or r13d, r11d
    *(bytes<0>*)<sym> = t573;

    // 0x180eee35b: mov ecx, r11d
    *(bytes<0>*)<sym> = t574;

    // 0x180eee35e: xor ecx, edi
    *(bytes<0>*)<sym> = t575;

    // 0x180eee367: mov edx, eax
    *(bytes<0>*)<sym> = t576;

    // 0x180eee36b: xor eax, edi
    *(bytes<0>*)<sym> = t577;

    // 0x180eee37a: movzx eax, r11b
    *(bytes<0>*)<sym> = t578;
    *(bytes<0>*)<sym> = t579;

    // 0x180eee37e: shl eax, 0x18
    *(bytes<0>*)<sym> = t580;

    // 0x180eee381: and r13d, 0xffffff
    *(bytes<0>*)<sym> = t581;

    // 0x180eee388: or r13d, eax
    *(bytes<0>*)<sym> = t582;

    // 0x180eee3f2: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7318;

    // 0x180eee3fd: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t583;
    *(uint8_t*)0x7fff001fedf6 = t584;
    *(uint8_t*)0x7fff001fedf5 = t585;
    *(uint8_t*)0x7fff001fedf4 = t586;
    *(uint8_t*)0x7fff001fedf3 = t587;
    *(uint8_t*)0x7fff001fedf2 = t588;
    *(uint8_t*)0x7fff001fedf1 = t589;
    *(uint64_t*)0x7fff001fedf0 = v8192;

    // 0x180eee57a: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v8659;

    // 0x180eee622: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = 0xe9;
    *(uint8_t*)0x7fff001fee46 = 0xf5;
    *(uint8_t*)0x7fff001fee45 = 0x4c;
    *(uint8_t*)0x7fff001fee44 = 0x85;
    *(uint8_t*)0x7fff001fee43 = 0x90;
    *(uint8_t*)0x7fff001fee42 = 0xc2;
    *(uint8_t*)0x7fff001fee41 = 0x4b;
    *(uint64_t*)0x7fff001fee40 = v8884;

    // 0x180eee62a: mov qword ptr [r12 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t590;
    *(uint8_t*)0x7fff001fee7e = t591;
    *(uint8_t*)0x7fff001fee7d = t592;
    *(uint8_t*)0x7fff001fee7c = t593;
    *(uint8_t*)0x7fff001fee7b = t594;
    *(uint8_t*)0x7fff001fee7a = t595;
    *(uint8_t*)0x7fff001fee79 = t596;
    *(uint64_t*)0x7fff001fee78 = v8897;

    // 0x180eee62f: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0xea;
    *(uint8_t*)0x7fff001feeba = 0xc0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v8613;

    // 0x180eee634: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t597;
    *(uint8_t*)0x7fff001feec6 = t598;
    *(uint8_t*)0x7fff001feec5 = t599;
    *(uint8_t*)0x7fff001feec4 = t600;
    *(uint8_t*)0x7fff001feec3 = t601;
    *(uint8_t*)0x7fff001feec2 = t602;
    *(uint8_t*)0x7fff001feec1 = t603;
    *(uint64_t*)0x7fff001feec0 = v8836;

    // 0x180eee6dc: mov qword ptr [r12 + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v9077;

    // 0x180eee767: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t604;
    *(uint8_t*)0x7fff001fef0e = t605;
    *(uint8_t*)0x7fff001fef0d = t606;
    *(uint8_t*)0x7fff001fef0c = t607;
    *(uint8_t*)0x7fff001fef0b = t608;
    *(uint8_t*)0x7fff001fef0a = t609;
    *(uint8_t*)0x7fff001fef09 = t610;
    *(uint64_t*)0x7fff001fef08 = v8987;

    // 0x180eee784: and r9d, dword ptr [rbp - 0xd4]
    *(bytes<0>*)<sym> = t611;

    // 0x180eee792: mov ebx, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t521;

    // 0x180eee7b8: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9045;

    // 0x180eee7db: mov qword ptr [r12 + 0x188], rcx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v9393;

    // 0x180eee7e3: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v9385;

    // 0x180eee813: xor esi, eax
    *(bytes<0>*)<sym> = t612;

    // 0x180eee837: imul edx, esi
    *(bytes<0>*)<sym> = t613;

    // 0x180eee83a: xor r8d, edi
    *(bytes<0>*)<sym> = t614;

    // 0x180eee83d: imul eax, r8d
    *(bytes<0>*)<sym> = t615;

    // 0x180eee841: xor eax, edx
    *(bytes<0>*)<sym> = t616;

    // 0x180eee84f: mov edx, esi
    *(bytes<0>*)<sym> = t617;

    // 0x180eee851: shl edx, cl
    *(bytes<0>*)<sym> = t618;

    // 0x180eee853: xor edx, esi
    *(bytes<0>*)<sym> = t619;

    // 0x180eee85b: mov ecx, eax
    *(bytes<0>*)<sym> = t620;

    // 0x180eee85d: shr esi, cl
    *(bytes<0>*)<sym> = t621;

    // 0x180eee85f: xor esi, edx
    *(bytes<0>*)<sym> = t622;

    // 0x180eee884: mov qword ptr [r12 + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v9633;

    // 0x180eee8fb: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x80;
    *(uint8_t*)0x7fff001fefda = 0x40;
    *(uint8_t*)0x7fff001fefd9 = 0x33;
    *(uint64_t*)0x7fff001fefd8 = v9752;
```
