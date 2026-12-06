# Devirtualized pseudocode — chain driver_140497c20

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140497c20` |
| seed | `0xfcf1d413b5099a9a` |
| insns_emulated | `4000` |
| expected_insns | `1395` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x88601ab30712a8f1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1303 |
| raw mem_writes | 6559 |
| stmts after lifting | 7862 |
| constant-only writes before fold | 6671 |
| constant-only writes after fold  | 6671 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 5913 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x88601ab307129513
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x88601ab30712a8f3
```

## CSE common sub-expressions

```
    t1 = (v2827 + v2805)
    t2 = (v2829 + v2820)
    t3 = (v2837 >> 0x3f)
    t4 = (v2852 >> 0x3f)
    t5 = zext<?>(v2861)
    t6 = concat(extract<63:8>(v2862), (extract<7:0>(v2854) ^ 0x65))
    t7 = zext<?>(v2871)
    t8 = concat(extract<63:8>(v2872), (extract<7:0>(v2854) ^ extract<7:0>(v2845)))
    t9 = (v2883 ^ v2881)
   t10 = (v2887 * v2881)
   t11 = (v2898 >> 0x3c)
   t12 = (v2907 >> 0x20)
   t13 = (v2909 >> (zext<64>(extract<7:0>(v2900)) & 0x3f))
   t14 = concat(extract<63:8>(v2872), ((extract<7:0>(v2854) ^ extract<7:0>(v2845)) & (extract<7:0>(v2854) ^ 0x65)))
   t15 = concat(extract<63:8>(v2872), (((extract<7:0>(v2854) ^ extract<7:0>(v2845)) & (extract<7:0>(v2854) ^ 0x65)) ^ extract<7:0>(v2845)))
   t16 = (v2916 ^ v2894)
   t17 = (v2937 * v2881)
   t18 = (v2950 ^ v2948)
   t19 = (v2952 * v2948)
   t20 = (v2963 >> 0x3c)
   t21 = (v2972 >> 0x20)
   t22 = (v2974 >> (zext<64>(extract<7:0>(v2965)) & 0x3f))
   t23 = (v2981 ^ v2959)
   t24 = (v2988 * v2948)
   t25 = (v2944 ^ v2995)
   t26 = (v3008 ^ v3006)
   t27 = (v3023 * v3006)
   t28 = (v3034 >> 0x3c)
   t29 = (v3043 >> 0x20)
   t30 = (v3045 >> (zext<64>(extract<7:0>(v3036)) & 0x3f))
   t31 = (v3052 ^ v2999)
   t32 = (v3054 ^ v3030)
   t33 = (v3068 * v3006)
   t34 = (v3075 ^ v2995)
   t35 = (v3086 ^ v3079)
   t36 = (v3088 | v3061)
   t37 = (v3104 ^ v3102)
   t38 = (v3106 * v3102)
   t39 = (v3117 >> 0x3c)
   t40 = (v3126 >> 0x20)
   t41 = (v3128 >> (zext<64>(extract<7:0>(v3119)) & 0x3f))
   t42 = (v3137 ^ v3113)
   t43 = (v3144 * v3102)
   t44 = (v3161 ^ v2995)
   t45 = (v3182 ^ v3175)
   t46 = concat(extract<63:8>(v2872), ((((extract<7:0>(v2854) ^ extract<7:0>(v2845)) & (extract<7:0>(v2854) ^ 0x65)) ^ extract<7:0>(v2845)) ^ 0x1))
   t47 = (v3184 | v3095)
   t48 = concat(extract<63:8>(v3095), ((v3205 == 0) ? 0x1 : 0x0))
   t49 = concat(extract<63:8>(v3095), (((v3205 == 0) ? 0x1 : 0x0) & ((((extract<7:0>(v2854) ^ extract<7:0>(v2845)) & (extract<7:0>(v2854) ^ 0x65)) ^ extract<7:0>(v2845)) ^ 0x1)))
   t50 = concat(extract<63:8>(v2854), (extract<7:0>(v2854) ^ (((v3205 == 0) ? 0x1 : 0x0) & ((((extract<7:0>(v2854) ^ extract<7:0>(v2845)) & (extract<7:0>(v2854) ^ 0x65)) ^ extract<7:0>(v2845)) ^ 0x1))))
   t51 = concat(extract<63:8>(v2854), ((extract<7:0>(v2854) ^ (((v3205 == 0) ? 0x1 : 0x0) & ((((extract<7:0>(v2854) ^ extract<7:0>(v2845)) & (extract<7:0>(v2854) ^ 0x65)) ^ extract<7:0>(v2845)) ^ 0x1))) & (extract<7:0>(v2854) ^ 0x65)))
   t52 = concat(extract<63:8>(v2854), (((extract<7:0>(v2854) ^ (((v3205 == 0) ? 0x1 : 0x0) & ((((extract<7:0>(v2854) ^ extract<7:0>(v2845)) & (extract<7:0>(v2854) ^ 0x65)) ^ extract<7:0>(v2845)) ^ 0x1))) & (extract<7:0>(v2854) ^ 0x65)) ^ (((v3205 == 0) ? 0x1 : 0x0) & ((((extract<7:0>(v2854) ^ extract<7:0>(v2845)) & (extract<7:0>(v2854) ^ 0x65)) ^ extract<7:0>(v2845)) ^ 0x1))))
   t53 = zext<?>(v3238)
   t54 = (v3191 * v3239)
   t55 = (v3356 - v3241)
   t56 = (v3372 + v3241)
   t57 = (v3382 + v3399)
   t58 = (v3618 * v3245)
   t59 = (v3626 - v3645)
   t60 = (v3668 + v3645)
   t61 = (v3676 + v3684)
   t62 = (v3738 * v3245)
   t63 = (v3754 - v3740)
   t64 = (v3774 + v3740)
   t65 = (v3793 + v3770)
   t66 = (v4621 * v3245)
   t67 = (v4648 + v4656)
   t68 = zext<?>(v4704)
   t69 = (v4711 ^ v4709)
   t70 = (v4713 * v4709)
   t71 = (v4724 >> 0x3c)
   t72 = (v4733 >> 0x20)
   t73 = (v4735 >> (zext<64>(extract<7:0>(v4726)) & 0x3f))
   t74 = (v4742 ^ v4720)
   t75 = (v4758 ^ v4756)
   t76 = (v4760 * v4756)
   t77 = (v4771 >> 0x3c)
   t78 = (v4780 >> 0x20)
   t79 = (v4782 >> (zext<64>(extract<7:0>(v4773)) & 0x3f))
   t80 = (v4749 * v4709)
   t81 = (v4800 ^ v4767)
   t82 = (v4802 * v4756)
   t83 = (v4796 ^ v4809)
   t84 = (v4840 ^ v4831)
   t85 = concat(0x0, ((v4854 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v4869)
   t87 = (v4881 ^ v4879)
   t88 = (v4894 * v4879)
   t89 = (v4905 >> 0x3c)
   t90 = (v4914 >> 0x20)
   t91 = (v4916 >> (zext<64>(extract<7:0>(v4907)) & 0x3f))
   t92 = (v4923 ^ v4901)
   t93 = (v4951 * v4879)
   t94 = (v4958 ^ v4838)
   t95 = (v4980 ^ v4962)
   t96 = concat(0x0, ((v4994 == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v5009)
   t98 = (v5021 ^ v5019)
   t99 = (v5023 * v5019)
  t100 = (v5034 >> 0x3c)
  t101 = (v5043 >> 0x20)
  t102 = (v5045 >> (zext<64>(extract<7:0>(v5036)) & 0x3f))
  t103 = (v5052 ^ v5030)
  t104 = (v5087 * v5019)
  t105 = zext<?>(v5100)
  t106 = (v5094 ^ v4838)
  t107 = (v5115 ^ v5108)
  t108 = concat(0x0, ((v5122 == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v5150)
  t110 = (v4696 * v5151)
  t111 = (v5175 - v5169)
  t112 = (v5193 + v5191)
  t113 = (v5203 + v5169)
  t114 = (v5227 + v5219)
  t115 = (v5229 + v5237)
  t116 = (v5867 & v5863)
  t117 = (v5869 + v5869)
  t118 = (v5863 + v5865)
  t119 = (v5884 - v5876)
  t120 = (v5910 & v5908)
  t121 = (v5892 & v5908)
  t122 = (v5939 >> 0x23)
  t123 = (v5961 >> 0x22)
  t124 = zext<?>(v5981)
  t125 = (v5894 & v5908)
  t126 = concat(0x0, (((~(v6005) & ~(v6009)) == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v6013)
  t128 = zext<?>(v6029)
  t129 = zext<?>(v6032)
  t130 = zext<?>(v6041)
  t131 = zext<?>(v6050)
  t132 = (v6051 << 0x23)
  t133 = (v6059 | v5989)
  t134 = (v6084 - v6066)
  t135 = (v6100 + v6092)
  t136 = (v6102 * v5151)
  t137 = (v6110 + v6066)
  t138 = (v6114 - v5851)
  t139 = concat(extract<63:8>(v6819), 0x0)
  t140 = (v7071 ^ v7069)
  t141 = (v7073 * v7069)
  t142 = (v7084 >> 0x3c)
  t143 = (v7093 >> 0x20)
  t144 = (v7095 >> (zext<64>(extract<7:0>(v7086)) & 0x3f))
  t145 = (v7102 ^ v7080)
  t146 = (v7119 * v7069)
  t147 = (v7126 ^ v4838)
  t148 = (v7274 + v7226)
  t149 = (v7584 ^ v7580)
  t150 = (v7586 * v7580)
  t151 = (v7597 >> 0x3c)
  t152 = (v7606 >> 0x20)
  t153 = (v7608 >> (zext<64>(extract<7:0>(v7599)) & 0x3f))
  t154 = (v7615 ^ v7593)
  t155 = (v7638 * v7580)
  t156 = (v7651 ^ v7649)
  t157 = (v7653 * v7649)
  t158 = (v7664 >> 0x3c)
  t159 = (v7660 >> 0x20)
  t160 = (v7675 >> (zext<64>(extract<7:0>(v7668)) & 0x3f))
  t161 = (v7682 ^ v7666)
  t162 = (v7689 * v7649)
  t163 = (v7696 ^ v7645)
  t164 = (v7707 ^ v7700)
  t165 = (v7716 + v7709)
  t166 = (v7726 & v7728)
  t167 = (v7730 + v7730)
  t168 = (v7728 + v7718)
  t169 = (v7745 - v7737)
  t170 = (v7753 & v7782)
  t171 = (v7791 >> 0x23)
  t172 = (v7718 >> 0x22)
  t173 = zext<?>(v7807)
  t174 = zext<?>(v7823)
  t175 = (v7755 & v7782)
  t176 = zext<?>(v7847)
  t177 = (v7848 << 0x23)
  t178 = (v7873 | v7832)
  t179 = (v7903 * v7540)
  t180 = (v8172 & v8170)
  t181 = (v8160 & v8170)
  t182 = (v8149 >> 0x26)
  t183 = zext<?>(v8204)
  t184 = zext<?>(v8220)
  t185 = zext<?>(v8244)
  t186 = (v8245 << 0x26)
  t187 = (v8267 - v8260)
  t188 = (v8277 + v8260)
  t189 = (v8466 + v2885)
  t190 = concat(extract<63:8>(v8485), (v3237 ^ 0x1))
  t191 = zext<?>(v8495)
  t192 = (v8509 | v8496)
  t193 = (v8518 * v8468)
  t194 = (v8526 - v8520)
  t195 = (v8541 + v8533)
  t196 = (v8468 - v8520)
  t197 = (v8581 + v8573)
  t198 = (v8605 * v8607)
  t199 = (v8511 * v8607)
  t200 = (v8617 * v8613)
  t201 = (v8619 + v8609)
  t202 = (v8613 * v8603)
  t203 = (v8635 * v8607)
  t204 = (v8641 * v8607)
  t205 = (v8637 + v8631)
  t206 = (v8643 + v8631)
  t207 = (v8706 | v8496)
  t208 = (v8722 * v8724)
  t209 = (v8713 * v8724)
  t210 = (v8734 * v8730)
  t211 = (v8736 + v8726)
  t212 = (v8748 * v8724)
  t213 = (v8730 * v8720)
  t214 = (v8754 + v8750)
  t215 = (v8791 - v8784)
  t216 = (v8801 + v8793)
  t217 = (v8811 | v4849)
  t218 = concat(extract<63:8>(v8750), 0x1)
  t219 = (v8813 | v4989)
  t220 = concat(0x88601ab3071295, ((v8836 == 0) ? 0x1 : 0x0))
  t221 = concat(0x88601ab3071295, (((v8836 == 0) ? 0x1 : 0x0) | 0x1))
  t222 = concat(0x88601ab3071295, ((((v8836 == 0) ? 0x1 : 0x0) | 0x1) & 0x65))
  t223 = zext<?>(v8964)
  t224 = (v8967 * v8803)
  t225 = (v8980 + v8974)
  t226 = (v8996 & v8998)
  t227 = (v9007 + v8998)
  t228 = (v9000 + v9000)
  t229 = (v9009 - v9017)
  t230 = (v9025 & v9035)
  t231 = zext<?>(v9046)
  t232 = zext<?>(v9064)
  t233 = (v9027 & v9035)
  t234 = zext<?>(v9088)
  t235 = zext<?>(v9097)
  t236 = (v9098 << 0x23)
  t237 = (v9106 | v9073)
  t238 = (v9122 * v9120)
  t239 = (v9124 - v9128)
  t240 = (v7880 - v9144)
  t241 = zext<?>(v9237)
  t242 = zext<?>(v9247)
  t243 = (v9478 - v9474)
  t244 = (v9494 + v9486)
  t245 = (v9457 - v9474)
  t246 = extract<63:56>(v2048)
  t247 = extract<55:48>(v2048)
  t248 = extract<47:40>(v2048)
  t249 = extract<39:32>(v2048)
  t250 = extract<31:24>(v2048)
  t251 = extract<23:16>(v2048)
  t252 = extract<15:8>(v2048)
  t253 = extract<63:56>(v2050)
  t254 = extract<55:48>(v2050)
  t255 = extract<47:40>(v2050)
  t256 = extract<39:32>(v2050)
  t257 = extract<31:24>(v2050)
  t258 = extract<23:16>(v2050)
  t259 = extract<15:8>(v2050)
  t260 = extract<63:56>(v2054)
  t261 = extract<55:48>(v2054)
  t262 = extract<47:40>(v2054)
  t263 = extract<39:32>(v2054)
  t264 = extract<31:24>(v2054)
  t265 = extract<23:16>(v2054)
  t266 = extract<15:8>(v2054)
  t267 = extract<63:56>(v2058)
  t268 = extract<55:48>(v2058)
  t269 = extract<47:40>(v2058)
  t270 = extract<39:32>(v2058)
  t271 = extract<31:24>(v2058)
  t272 = extract<23:16>(v2058)
  t273 = extract<15:8>(v2058)
  t274 = extract<63:56>(v2056)
  t275 = extract<55:48>(v2056)
  t276 = extract<47:40>(v2056)
  t277 = extract<39:32>(v2056)
  t278 = extract<31:24>(v2056)
  t279 = extract<23:16>(v2056)
  t280 = extract<15:8>(v2056)
  t281 = extract<63:56>(v2051)
  t282 = extract<55:48>(v2051)
  t283 = extract<47:40>(v2051)
  t284 = extract<39:32>(v2051)
  t285 = extract<31:24>(v2051)
  t286 = extract<23:16>(v2051)
  t287 = extract<15:8>(v2051)
  t288 = extract<63:56>(v2053)
  t289 = extract<55:48>(v2053)
  t290 = extract<47:40>(v2053)
  t291 = extract<39:32>(v2053)
  t292 = extract<31:24>(v2053)
  t293 = extract<23:16>(v2053)
  t294 = extract<15:8>(v2053)
  t295 = extract<63:56>(v2055)
  t296 = extract<55:48>(v2055)
  t297 = extract<47:40>(v2055)
  t298 = extract<39:32>(v2055)
  t299 = extract<31:24>(v2055)
  t300 = extract<23:16>(v2055)
  t301 = extract<15:8>(v2055)
  t302 = extract<63:56>(v2057)
  t303 = extract<55:48>(v2057)
  t304 = extract<47:40>(v2057)
  t305 = extract<39:32>(v2057)
  t306 = extract<31:24>(v2057)
  t307 = extract<23:16>(v2057)
  t308 = extract<15:8>(v2057)
  t309 = extract<63:56>(v2403)
  t310 = extract<55:48>(v2403)
  t311 = extract<47:40>(v2403)
  t312 = extract<39:32>(v2403)
  t313 = extract<31:24>(v2403)
  t314 = extract<23:16>(v2403)
  t315 = extract<15:8>(v2403)
  t316 = extract<63:56>(v2059)
  t317 = extract<55:48>(v2059)
  t318 = extract<47:40>(v2059)
  t319 = extract<39:32>(v2059)
  t320 = extract<31:24>(v2059)
  t321 = extract<23:16>(v2059)
  t322 = extract<15:8>(v2059)
  t323 = extract<63:56>(v2049)
  t324 = extract<55:48>(v2049)
  t325 = extract<47:40>(v2049)
  t326 = extract<39:32>(v2049)
  t327 = extract<31:24>(v2049)
  t328 = extract<23:16>(v2049)
  t329 = extract<15:8>(v2049)
  t330 = extract<31:0>(v2854)
  t331 = extract<63:56>(v2885)
  t332 = extract<55:48>(v2885)
  t333 = extract<47:40>(v2885)
  t334 = extract<39:32>(v2885)
  t335 = extract<31:24>(v2885)
  t336 = extract<23:16>(v2885)
  t337 = extract<15:8>(v2885)
  t338 = (((extract<7:0>(v2854) ^ (((v3205 == 0) ? 0x1 : 0x0) & ((((extract<7:0>(v2854) ^ extract<7:0>(v2845)) & (extract<7:0>(v2854) ^ 0x65)) ^ extract<7:0>(v2845)) ^ 0x1))) & (extract<7:0>(v2854) ^ 0x65)) ^ (((v3205 == 0) ? 0x1 : 0x0) & ((((extract<7:0>(v2854) ^ extract<7:0>(v2845)) & (extract<7:0>(v2854) ^ 0x65)) ^ extract<7:0>(v2845)) ^ 0x1)))
  t339 = zext<?>(v3237)
  t340 = extract<63:56>(v3426)
  t341 = extract<55:48>(v3426)
  t342 = extract<47:40>(v3426)
  t343 = extract<39:32>(v3426)
  t344 = extract<31:24>(v3426)
  t345 = extract<23:16>(v3426)
  t346 = extract<15:8>(v3426)
  t347 = extract<63:56>(v3439)
  t348 = extract<55:48>(v3439)
  t349 = extract<47:40>(v3439)
  t350 = extract<39:32>(v3439)
  t351 = extract<31:24>(v3439)
  t352 = extract<23:16>(v3439)
  t353 = extract<15:8>(v3439)
  t354 = extract<63:56>(v3452)
  t355 = extract<55:48>(v3452)
  t356 = extract<47:40>(v3452)
  t357 = extract<39:32>(v3452)
  t358 = extract<31:24>(v3452)
  t359 = extract<23:16>(v3452)
  t360 = extract<15:8>(v3452)
  t361 = extract<63:56>(v3467)
  t362 = extract<55:48>(v3467)
  t363 = extract<47:40>(v3467)
  t364 = extract<39:32>(v3467)
  t365 = extract<31:24>(v3467)
  t366 = extract<23:16>(v3467)
  t367 = extract<15:8>(v3467)
  t368 = extract<63:56>(v3493)
  t369 = extract<55:48>(v3493)
  t370 = extract<47:40>(v3493)
  t371 = extract<39:32>(v3493)
  t372 = extract<31:24>(v3493)
  t373 = extract<23:16>(v3493)
  t374 = extract<15:8>(v3493)
  t375 = extract<63:56>(v3506)
  t376 = extract<55:48>(v3506)
  t377 = extract<47:40>(v3506)
  t378 = extract<39:32>(v3506)
  t379 = extract<31:24>(v3506)
  t380 = extract<23:16>(v3506)
  t381 = extract<15:8>(v3506)
  t382 = extract<63:56>(v3519)
  t383 = extract<55:48>(v3519)
  t384 = extract<47:40>(v3519)
  t385 = extract<39:32>(v3519)
  t386 = extract<31:24>(v3519)
  t387 = extract<23:16>(v3519)
  t388 = extract<15:8>(v3519)
  t389 = extract<63:56>(v3532)
  t390 = extract<55:48>(v3532)
  t391 = extract<47:40>(v3532)
  t392 = extract<39:32>(v3532)
  t393 = extract<31:24>(v3532)
  t394 = extract<23:16>(v3532)
  t395 = extract<15:8>(v3532)
  t396 = extract<63:56>(v3571)
  t397 = extract<55:48>(v3571)
  t398 = extract<47:40>(v3571)
  t399 = extract<39:32>(v3571)
  t400 = extract<31:24>(v3571)
  t401 = extract<23:16>(v3571)
  t402 = extract<15:8>(v3571)
  t403 = extract<63:56>(v3245)
  t404 = extract<55:48>(v3245)
  t405 = extract<47:40>(v3245)
  t406 = extract<39:32>(v3245)
  t407 = extract<31:24>(v3238)
  t408 = extract<23:16>(v3238)
  t409 = extract<15:8>(v3238)
  t410 = (extract<31:0>(v3493) * 0xbfc76cbf)
  t411 = extract<63:56>(v4849)
  t412 = extract<55:48>(v4849)
  t413 = extract<47:40>(v4849)
  t414 = extract<39:32>(v4849)
  t415 = extract<31:24>(v4849)
  t416 = extract<23:16>(v4849)
  t417 = extract<15:8>(v4849)
  t418 = extract<31:0>(v4867)
  t419 = ((v4854 == 1) ? 0x1 : 0x0)
  t420 = extract<63:56>(v4705)
  t421 = extract<55:48>(v4705)
  t422 = extract<47:40>(v4705)
  t423 = extract<39:32>(v4705)
  t424 = extract<31:24>(v4704)
  t425 = extract<23:16>(v4704)
  t426 = extract<15:8>(v4704)
  t427 = extract<63:56>(v4838)
  t428 = extract<55:48>(v4838)
  t429 = extract<47:40>(v4838)
  t430 = extract<39:32>(v4838)
  t431 = extract<31:24>(v4838)
  t432 = extract<23:16>(v4838)
  t433 = extract<15:8>(v4838)
  t434 = extract<63:56>(v4989)
  t435 = extract<55:48>(v4989)
  t436 = extract<47:40>(v4989)
  t437 = extract<39:32>(v4989)
  t438 = extract<31:24>(v4989)
  t439 = extract<23:16>(v4989)
  t440 = extract<15:8>(v4989)
  t441 = extract<31:0>(v5007)
  t442 = ((v4994 == 1) ? 0x1 : 0x0)
  t443 = extract<63:56>(v5074)
  t444 = extract<55:48>(v5074)
  t445 = extract<47:40>(v5074)
  t446 = extract<39:32>(v5074)
  t447 = extract<31:24>(v5074)
  t448 = extract<23:16>(v5074)
  t449 = extract<15:8>(v5074)
  t450 = (v5009 & v4869)
  t451 = extract<63:56>(v5117)
  t452 = extract<55:48>(v5117)
  t453 = extract<47:40>(v5117)
  t454 = extract<39:32>(v5117)
  t455 = extract<31:24>(v5117)
  t456 = extract<23:16>(v5117)
  t457 = extract<15:8>(v5117)
  t458 = (v5100 & extract<31:0>(v5137))
  t459 = extract<63:56>(v5151)
  t460 = extract<55:48>(v5151)
  t461 = extract<47:40>(v5151)
  t462 = extract<39:32>(v5151)
  t463 = extract<31:24>(v5150)
  t464 = extract<23:16>(v5150)
  t465 = extract<15:8>(v5150)
  t466 = extract<63:56>(v5912)
  t467 = extract<55:48>(v5912)
  t468 = extract<47:40>(v5912)
  t469 = extract<39:32>(v5912)
  t470 = extract<31:24>(v5912)
  t471 = extract<23:16>(v5912)
  t472 = extract<15:8>(v5912)
  t473 = extract<63:56>(v5941)
  t474 = extract<55:48>(v5941)
  t475 = extract<47:40>(v5941)
  t476 = extract<39:32>(v5941)
  t477 = extract<31:24>(v5941)
  t478 = extract<23:16>(v5941)
  t479 = extract<15:8>(v5941)
  t480 = extract<63:56>(v5963)
  t481 = extract<55:48>(v5963)
  t482 = extract<47:40>(v5963)
  t483 = extract<39:32>(v5963)
  t484 = extract<31:24>(v5963)
  t485 = extract<23:16>(v5963)
  t486 = extract<15:8>(v5963)
  t487 = (extract<31:0>(v5963) & 0x1b8e6f1c)
  t488 = (v5989 - v5932)
  t489 = (extract<31:0>(v6011) | v5981)
  t490 = (v5932 - v5919)
  t491 = extract<31:0>(v5948)
  t492 = (v6029 + zext<?>(v6023))
  t493 = (v6032 - v6013)
  t494 = (v6041 + 0xdc7378e)
  t495 = (extract<31:0>(v7800) & extract<31:0>(v5963))
  t496 = (v7784 - v5912)
  t497 = ((extract<31:0>(v7793) + extract<31:0>(v5941)) + zext<?>(v7817))
  t498 = (v7784 - v7832)
  t499 = (v7823 - (v7807 + zext<?>(v7841)))
  t500 = extract<63:56>(v8106)
  t501 = extract<55:48>(v8106)
  t502 = extract<47:40>(v8106)
  t503 = extract<39:32>(v8106)
  t504 = extract<31:24>(v8106)
  t505 = extract<23:16>(v8106)
  t506 = extract<15:8>(v8106)
  t507 = extract<31:0>(v8195)
  t508 = (v8181 - v8174)
  t509 = (extract<31:0>(v8195) + zext<?>(v8214))
  t510 = (v8220 - (v8204 + zext<?>(v8238)))
  t511 = extract<63:56>(v8281)
  t512 = extract<55:48>(v8281)
  t513 = extract<47:40>(v8281)
  t514 = extract<39:32>(v8281)
  t515 = extract<31:24>(v8281)
  t516 = extract<23:16>(v8281)
  t517 = extract<15:8>(v8281)
  t518 = (v3237 ^ 0x1)
  t519 = zext<?>(v8494)
  t520 = extract<63:56>(v8496)
  t521 = extract<55:48>(v8496)
  t522 = extract<47:40>(v8496)
  t523 = extract<39:32>(v8496)
  t524 = extract<31:24>(v8495)
  t525 = extract<23:16>(v8495)
  t526 = extract<15:8>(v8495)
  t527 = extract<63:56>(v8864)
  t528 = extract<55:48>(v8864)
  t529 = extract<47:40>(v8864)
  t530 = extract<39:32>(v8864)
  t531 = extract<31:24>(v8864)
  t532 = extract<23:16>(v8864)
  t533 = extract<15:8>(v8864)
  t534 = extract<63:56>(v8888)
  t535 = extract<55:48>(v8888)
  t536 = extract<47:40>(v8888)
  t537 = extract<39:32>(v8888)
  t538 = extract<31:24>(v8888)
  t539 = extract<23:16>(v8888)
  t540 = extract<15:8>(v8888)
  t541 = extract<63:56>(v8595)
  t542 = extract<55:48>(v8595)
  t543 = extract<47:40>(v8595)
  t544 = extract<39:32>(v8595)
  t545 = extract<31:24>(v8595)
  t546 = extract<23:16>(v8595)
  t547 = extract<15:8>(v8595)
  t548 = extract<63:56>(v8698)
  t549 = extract<55:48>(v8698)
  t550 = extract<47:40>(v8698)
  t551 = extract<39:32>(v8698)
  t552 = extract<31:24>(v8698)
  t553 = extract<23:16>(v8698)
  t554 = extract<15:8>(v8698)
  t555 = extract<63:56>(v8772)
  t556 = extract<55:48>(v8772)
  t557 = extract<47:40>(v8772)
  t558 = extract<39:32>(v8772)
  t559 = extract<31:24>(v8772)
  t560 = extract<23:16>(v8772)
  t561 = extract<15:8>(v8772)
  t562 = ((((v8836 == 0) ? 0x1 : 0x0) | 0x1) & 0x65)
  t563 = zext<?>(v8963)
  t564 = (extract<31:0>(v9044) & 0x1ae7ee31)
  t565 = (v9037 - v5912)
  t566 = (extract<31:0>(v9062) + zext<?>(v9056))
  t567 = (v9037 - v9073)
  t568 = (v9064 - (v9046 + zext<?>(v9082)))
  t569 = (v9088 + 0xd73f718)
  t570 = extract<63:56>(v8988)
  t571 = extract<55:48>(v8988)
  t572 = extract<47:40>(v8988)
  t573 = extract<39:32>(v8988)
  t574 = extract<31:24>(v8988)
  t575 = extract<23:16>(v8988)
  t576 = extract<15:8>(v8988)
  t577 = (extract<31:0>(v9235) & extract<31:0>(v4867))
  t578 = extract<63:56>(v9192)
  t579 = extract<55:48>(v9192)
  t580 = extract<47:40>(v9192)
  t581 = extract<39:32>(v9192)
  t582 = extract<31:24>(v9192)
  t583 = extract<23:16>(v9192)
  t584 = extract<15:8>(v9192)
  t585 = extract<63:56>(v9542)
  t586 = extract<55:48>(v9542)
  t587 = extract<47:40>(v9542)
  t588 = extract<39:32>(v9542)
  t589 = extract<31:24>(v9542)
  t590 = extract<23:16>(v9542)
  t591 = extract<15:8>(v9542)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b08cbe: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c8dcd2: mov rbp, rsp
    rbp = v2770;

    // 0x140c8dce3: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x140c8dceb: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140c8dcf3: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x140c8dd1f: add r8, rcx
    r8 = t1;

    // 0x140c8dd22: add r8, rax
    r8 = t2;

    // 0x140c8dd25: shr r8, 0x3f
    r8 = t3;

    // 0x140c8dd29: mov rdx, rcx
    rdx = v2805;

    // 0x140c8dd2c: shr rdx, 0x3f
    rdx = t4;

    // 0x140c8dd30: mov r15d, edx
    r15 = t5;

    // 0x140c8dd33: xor r15b, r12b
    r15 = t6;

    // 0x140c8dd36: mov edi, edx
    rdi = t7;

    // 0x140c8dd38: xor dil, r8b
    rdi = t8;

    // 0x140c8dd45: mov r10, rcx
    r10 = v2805;

    // 0x140c8dd48: mov r11, rcx
    r11 = v2805;

    // 0x140c8dd4b: xor r10, r9
    r10 = t9;

    // 0x140c8dd4e: imul r10, r9
    r10 = t10;

    // 0x140c8dd52: mov rcx, r10
    rcx = v2894;

    // 0x140c8dd55: shr rcx, 0x3c
    rcx = t11;

    // 0x140c8dd59: mov rax, r10
    rax = v2894;

    // 0x140c8dd5c: shr rax, 0x20
    rax = t12;

    // 0x140c8dd60: shr rax, cl
    rax = t13;

    // 0x140c8dd63: and dil, r15b
    rdi = t14;

    // 0x140c8dd66: xor dil, r8b
    rdi = t15;

    // 0x140c8dd69: xor rax, r10
    rax = t16;

    // 0x140c8dd6c: imul rax, r9
    rax = t17;

    // 0x140c8dd7a: mov r10, r11
    r10 = v2885;

    // 0x140c8dd7d: xor r10, r9
    r10 = t18;

    // 0x140c8dd80: imul r10, r9
    r10 = t19;

    // 0x140c8dd84: mov rcx, r10
    rcx = v2959;

    // 0x140c8dd87: shr rcx, 0x3c
    rcx = t20;

    // 0x140c8dd8b: mov r8, r10
    r8 = v2959;

    // 0x140c8dd8e: shr r8, 0x20
    r8 = t21;

    // 0x140c8dd92: shr r8, cl
    r8 = t22;

    // 0x140c8dd95: xor r8, r10
    r8 = t23;

    // 0x140c8dd98: imul r8, r9
    r8 = t24;

    // 0x140c8dd9c: xor rax, r8
    rax = t25;

    // 0x140c8dda9: mov r10, r11
    r10 = v2885;

    // 0x140c8ddac: mov r13, r11
    r13 = v2885;

    // 0x140c8ddb6: xor r10, r9
    r10 = t26;

    // 0x140c8ddb9: imul r10, r9
    r10 = t27;

    // 0x140c8ddbd: mov rcx, r10
    rcx = v3030;

    // 0x140c8ddc0: shr rcx, 0x3c
    rcx = t28;

    // 0x140c8ddc4: mov r11, r10
    r11 = v3030;

    // 0x140c8ddc7: shr r11, 0x20
    r11 = t29;

    // 0x140c8ddd5: shr r11, cl
    r11 = t30;

    // 0x140c8ddd8: xor r14, rax
    r14 = t31;

    // 0x140c8dddb: xor r11, r10
    r11 = t32;

    // 0x140c8ddde: imul r11, r9
    r11 = t33;

    // 0x140c8dde2: xor r11, r8
    r11 = t34;

    // 0x140c8ddef: xor r10, r11
    r10 = t35;

    // 0x140c8ddf2: or r10, r14
    r10 = t36;

    // 0x140c8ddff: mov r11, r13
    r11 = v3010;

    // 0x140c8de02: xor r11, r9
    r11 = t37;

    // 0x140c8de05: imul r11, r9
    r11 = t38;

    // 0x140c8de09: mov rcx, r11
    rcx = v3113;

    // 0x140c8de0c: shr rcx, 0x3c
    rcx = t39;

    // 0x140c8de10: mov r14, r11
    r14 = v3113;

    // 0x140c8de13: shr r14, 0x20
    r14 = t40;

    // 0x140c8de1e: shr r14, cl
    r14 = t41;

    // 0x140c8de21: xor r14, r11
    r14 = t42;

    // 0x140c8de24: mov rcx, r13
    rcx = v3135;

    // 0x140c8de2a: imul r14, r9
    r14 = t43;

    // 0x140c8de3b: xor r14, r8
    r14 = t44;

    // 0x140c8de48: xor r11, r14
    r11 = t45;

    // 0x140c8de4f: xor dil, 1
    rdi = t46;

    // 0x140c8de53: or r11, r10
    r11 = t47;

    // 0x140c8de56: setne r10b
    r10 = t48;

    // 0x140c8de5a: and r10b, dil
    r10 = t49;

    // 0x140c8de5d: xor dl, r10b
    rdx = t50;

    // 0x140c8de60: and dl, r15b
    rdx = t51;

    // 0x140c8de63: xor dl, r10b
    rdx = t52;

    // 0x140c8de66: movzx eax, dl
    rax = t53;

    // 0x140c8de69: imul r8, rax
    r8 = t54;

    // 0x140c8de6d: mov r11, rax
    r11 = v3239;

    // 0x140c8de93: mov rdx, rax
    rdx = v3278;

    // 0x140c8debb: mov r14, r12
    r14 = v2807;

    // 0x140c8dec1: mov rdi, rax
    rdi = v3331;

    // 0x140c8ded8: sub r9, r8
    r9 = t55;

    // 0x140c8dede: mov r15, rbx
    r15 = v2803;

    // 0x140c8dee1: add rsi, r8
    rsi = t56;

    // 0x140c8dee4: or rdi, rdx
    rdi = v3333;

    // 0x140c8dee7: mov rbx, rdx
    rbx = v3280;

    // 0x140c8deea: imul r9, rdi
    r9 = v3364;

    // 0x140c8deee: add rsi, r9
    rsi = t57;

    // 0x140c8def1: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x140c8def8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140c8df03: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140c8df0c: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140c8df15: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140c8df21: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140c8df29: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140c8df35: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140c8df41: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140c8df50: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140c8df5f: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140c8df6e: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140c8df9b: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140c8dfe3: imul rcx, r11
    rcx = t58;

    // 0x140c8dfe7: sub r8, rcx
    r8 = t59;

    // 0x140c8dff4: add rsi, rcx
    rsi = t60;

    // 0x140c8dff7: imul r8, rdi
    r8 = v3649;

    // 0x140c8dffb: add rsi, r8
    rsi = t61;

    // 0x140c8e034: imul r8, r11
    r8 = t62;

    // 0x140c8e045: sub rsi, r8
    rsi = t63;

    // 0x140c8e048: imul rsi, rdi
    rsi = v3762;

    // 0x140c8e056: add rcx, r8
    rcx = t64;

    // 0x140c8e059: add rcx, rsi
    rcx = t65;

    // 0x140c8e07e: mov rsi, r15
    rsi = v3380;

    // 0x140c8e094: mov r12, rbx
    r12 = v3397;

    // 0x140c8e0b0: mov r8, r13
    r8 = v3720;

    // 0x140c8e0c0: mov r10, rax
    r10 = v3878;

    // 0x140c8e0c3: mov r11, rax
    r11 = v3878;

    // 0x140c8e0c6: xor r10, r9
    r10 = v3899;

    // 0x140c8e0cd: mov rcx, r10
    rcx = v3912;

    // 0x140c8e0d4: mov rax, r10
    rax = v3912;

    // 0x140c8e0fc: mov r9, r11
    r9 = v3903;

    // 0x140c8e0ff: xor r9, r8
    r9 = v3962;

    // 0x140c8e106: mov rcx, r9
    rcx = v3973;

    // 0x140c8e10d: mov r10, r9
    r10 = v3973;

    // 0x140c8e138: mov r10, r11
    r10 = v3903;

    // 0x140c8e13b: mov r15, r11
    r15 = v3903;

    // 0x140c8e142: xor r10, r9
    r10 = v4029;

    // 0x140c8e149: mov rcx, r10
    rcx = v4053;

    // 0x140c8e150: mov r11, r10
    r11 = v4053;

    // 0x140c8e164: mov rbx, rax
    rbx = v3958;

    // 0x140c8e17a: or rcx, r8
    rcx = v4022;

    // 0x140c8e190: mov r9, r15
    r9 = v4033;

    // 0x140c8e193: xor r9, r8
    r9 = v4145;

    // 0x140c8e19a: mov rcx, r9
    rcx = v4156;

    // 0x140c8e1a1: mov r10, r9
    r10 = v4156;

    // 0x140c8e1a8: shr r10, cl
    r10 = v4171;

    // 0x140c8e1cd: mov rcx, rdx
    rcx = v3465;

    // 0x140c8e1ec: imul rdi, rax
    rdi = v3943;

    // 0x140c8e1f0: mov rdx, rax
    rdx = v4259;

    // 0x140c8e24c: mov rdi, r13
    rdi = v3720;

    // 0x140c8e26f: imul r9, rdx
    r9 = v4381;

    // 0x140c8e283: mov rsi, r13
    rsi = v3720;

    // 0x140c8e2a6: imul r9, rdx
    r9 = v4440;

    // 0x140c8e2e0: mov r10, r13
    r10 = v3720;

    // 0x140c8e303: imul rbx, rdx
    rbx = v4551;

    // 0x140c8e31b: mov rdi, r13
    rdi = v3720;

    // 0x140c8e34b: imul r10, qword ptr [rbp - 0x38]
    r10 = t66;

    // 0x140c8e350: add rdi, r10
    rdi = t67;

    // 0x140c8e37d: imul edx, dword ptr [rbp - 0xf8], 0xbfc76cbf
    rdx = t68;

    // 0x140c8e391: mov rbx, rdx
    rbx = v4705;

    // 0x140c8e394: xor rbx, r9
    rbx = t69;

    // 0x140c8e397: imul rbx, r9
    rbx = t70;

    // 0x140c8e39b: mov rcx, rbx
    rcx = v4720;

    // 0x140c8e39e: shr rcx, 0x3c
    rcx = t71;

    // 0x140c8e3a2: mov r15, rbx
    r15 = v4720;

    // 0x140c8e3a5: shr r15, 0x20
    r15 = t72;

    // 0x140c8e3a9: shr r15, cl
    r15 = t73;

    // 0x140c8e3ac: xor r15, rbx
    r15 = t74;

    // 0x140c8e3b9: mov rbx, rdx
    rbx = v4705;

    // 0x140c8e3bc: xor rbx, rsi
    rbx = t75;

    // 0x140c8e3bf: imul rbx, rsi
    rbx = t76;

    // 0x140c8e3c3: mov rcx, rbx
    rcx = v4767;

    // 0x140c8e3c6: shr rcx, 0x3c
    rcx = t77;

    // 0x140c8e3ca: mov rax, rbx
    rax = v4767;

    // 0x140c8e3cd: shr rax, 0x20
    rax = t78;

    // 0x140c8e3d1: shr rax, cl
    rax = t79;

    // 0x140c8e3d4: imul r15, r9
    r15 = t80;

    // 0x140c8e3d8: mov rcx, rax
    rcx = v4789;

    // 0x140c8e3db: xor rcx, rbx
    rcx = t81;

    // 0x140c8e3de: imul rcx, rsi
    rcx = t82;

    // 0x140c8e3e2: mov rax, qword ptr [rbp - 0x40]
    rax = v3397;

    // 0x140c8e3f7: xor r15, rcx
    r15 = t83;

    // 0x140c8e3fa: mov r9, rcx
    r9 = v4809;

    // 0x140c8e409: xor rcx, r15
    rcx = t84;

    // 0x140c8e413: sete al
    rax = t85;

    // 0x140c8e416: mov esi, eax
    rsi = t86;

    // 0x140c8e428: mov rbx, rdx
    rbx = v4705;

    // 0x140c8e42f: xor rbx, rax
    rbx = t87;

    // 0x140c8e432: imul rbx, rax
    rbx = t88;

    // 0x140c8e436: mov rcx, rbx
    rcx = v4901;

    // 0x140c8e439: shr rcx, 0x3c
    rcx = t89;

    // 0x140c8e43d: mov r15, rbx
    r15 = v4901;

    // 0x140c8e440: shr r15, 0x20
    r15 = t90;

    // 0x140c8e444: shr r15, cl
    r15 = t91;

    // 0x140c8e454: xor r15, rbx
    r15 = t92;

    // 0x140c8e457: imul r15, rax
    r15 = t93;

    // 0x140c8e45b: xor r15, r9
    r15 = t94;

    // 0x140c8e471: xor rcx, r15
    rcx = t95;

    // 0x140c8e47b: sete al
    rax = t96;

    // 0x140c8e47e: mov r15d, eax
    r15 = t97;

    // 0x140c8e491: mov r8, rdx
    r8 = v4705;

    // 0x140c8e494: xor r8, rax
    r8 = t98;

    // 0x140c8e497: imul r8, rax
    r8 = t99;

    // 0x140c8e49b: mov rcx, r8
    rcx = v5030;

    // 0x140c8e49e: shr rcx, 0x3c
    rcx = t100;

    // 0x140c8e4a2: mov rbx, r8
    rbx = v5030;

    // 0x140c8e4a5: shr rbx, 0x20
    rbx = t101;

    // 0x140c8e4a9: shr rbx, cl
    rbx = t102;

    // 0x140c8e4b3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4500;

    // 0x140c8e4bb: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3452;

    // 0x140c8e4c3: xor rbx, r8
    rbx = t103;

    // 0x140c8e4c6: imul rbx, rax
    rbx = t104;

    // 0x140c8e4ca: mov ecx, r15d
    rcx = t97;

    // 0x140c8e4cd: and ecx, esi
    rcx = t105;

    // 0x140c8e4cf: xor rbx, r9
    rbx = t106;

    // 0x140c8e4dc: xor rax, rbx
    rax = t107;

    // 0x140c8e4eb: sete al
    rax = t108;

    // 0x140c8e4f5: and ecx, eax
    rcx = t109;

    // 0x140c8e4fb: imul r14, rcx
    r14 = t110;

    // 0x140c8e4ff: mov rax, qword ptr [rbp - 0x10]
    rax = v3720;

    // 0x140c8e506: sub rax, r14
    rax = t111;

    // 0x140c8e509: mov rcx, rax
    rcx = v5183;

    // 0x140c8e516: add rax, rcx
    rax = t112;

    // 0x140c8e51c: add r10, r14
    r10 = t113;

    // 0x140c8e51f: sub r10, rdi
    r10 = v5211;

    // 0x140c8e52c: add rcx, r10
    rcx = t114;

    // 0x140c8e52f: imul rax, qword ptr [rbp - 0x30]
    rax = v5195;

    // 0x140c8e534: add rcx, rax
    rcx = t115;

    // 0x140c8e53e: add r13, rdi
    r13 = v5249;

    // 0x140c8e546: add r13, rcx
    r13 = v5257;

    // 0x140c8e555: mov r11, qword ptr [rbp - 0x28]
    r11 = v3480;

    // 0x140c8e559: mov rdi, r11
    rdi = v5290;

    // 0x140c8e56d: mov rsi, rdx
    rsi = v5315;

    // 0x140c8e57f: add rsi, rax
    rsi = v5328;

    // 0x140c8e589: mov rcx, r9
    rcx = v5351;

    // 0x140c8e590: add rcx, rsi
    rcx = v5343;

    // 0x140c8e5a0: mov r13, rcx
    r13 = v5364;

    // 0x140c8e5d5: mov r10, r13
    r10 = v5383;

    // 0x140c8e61f: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3480;

    // 0x140c8e62e: add rbx, rdi
    rbx = v5577;

    // 0x140c8e638: add rbx, rdi
    rbx = v5602;

    // 0x140c8e63f: add r9, rbx
    r9 = v5606;

    // 0x140c8e646: add rdx, r9
    rdx = v5621;

    // 0x140c8e65b: mov r9, rdi
    r9 = v5669;

    // 0x140c8e695: mov rax, r8
    rax = v5556;

    // 0x140c8e6bc: mov r9, qword ptr [rbp - 0x58]
    r9 = v3329;

    // 0x140c8e6c3: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3380;

    // 0x140c8e6d0: mov r15, rax
    r15 = v5815;

    // 0x140c8e6ea: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3452;

    // 0x140c8e6ee: mov rdx, rdi
    rdx = v5865;

    // 0x140c8e6f1: and rdx, rcx
    rdx = t116;

    // 0x140c8e6f4: add rdx, rdx
    rdx = t117;

    // 0x140c8e6f7: add rcx, rdi
    rcx = t118;

    // 0x140c8e6fa: mov rsi, rcx
    rsi = v5884;

    // 0x140c8e6fd: sub rcx, rdx
    rcx = t119;

    // 0x140c8e700: mov r11, qword ptr [rbp - 0x20]
    r11 = v3299;

    // 0x140c8e712: mov r10, rdi
    r10 = v5865;

    // 0x140c8e715: and r10, r14
    r10 = t120;

    // 0x140c8e718: mov rbx, r10
    rbx = v5912;

    // 0x140c8e722: and rsi, r14
    rsi = t121;

    // 0x140c8e725: mov rdx, rdi
    rdx = v5865;

    // 0x140c8e728: shr rdx, 0x23
    rdx = t122;

    // 0x140c8e72c: mov r10, rdx
    r10 = v5941;

    // 0x140c8e736: mov rdx, rdi
    rdx = v5865;

    // 0x140c8e739: shr rdx, 0x22
    rdx = t123;

    // 0x140c8e744: and edx, 0x1b8e6f1c
    rdx = t124;

    // 0x140c8e74a: and rcx, r14
    rcx = t125;

    // 0x140c8e752: seta dil
    rdi = t126;

    // 0x140c8e756: or edi, edx
    rdi = t127;

    // 0x140c8e75b: mov edx, r10d
    rdx = t128;

    // 0x140c8e75e: adc edx, 0
    rdx = t129;

    // 0x140c8e761: sub edx, edi
    rdx = t130;

    // 0x140c8e763: add edx, 0xdc7378e
    rdx = t131;

    // 0x140c8e769: shl rdx, 0x23
    rdx = t132;

    // 0x140c8e76d: or rdx, rcx
    rdx = t133;

    // 0x140c8e77d: mov r10, r9
    r10 = v5824;

    // 0x140c8e783: sub rcx, rdx
    rcx = t134;

    // 0x140c8e790: add rsi, rcx
    rsi = t135;

    // 0x140c8e793: imul rsi, qword ptr [rbp - 0x18]
    rsi = t136;

    // 0x140c8e798: add rsi, rdx
    rsi = t137;

    // 0x140c8e7a2: sub rsi, r15
    rsi = t138;

    // 0x140c8e7a5: sub rsi, rax
    rsi = v6133;

    // 0x140c8e7a8: add rax, r15
    rax = v5851;

    // 0x140c8e7b0: add rsi, rax
    rsi = v6149;

    // 0x140c8e7c4: mov r13, qword ptr [rbp - 0x28]
    r13 = v3480;

    // 0x140c8e7c8: mov rsi, r13
    rsi = v6182;

    // 0x140c8e7cb: xor rsi, rdx
    rsi = v6180;

    // 0x140c8e7d2: mov rcx, rsi
    rcx = v6193;

    // 0x140c8e7d9: mov rax, rsi
    rax = v6193;

    // 0x140c8e7ed: mov r8, r13
    r8 = v6182;

    // 0x140c8e7f0: xor r8, rdi
    r8 = v6222;

    // 0x140c8e7f7: mov rcx, r8
    rcx = v6233;

    // 0x140c8e7fe: mov r9, r8
    r9 = v6233;

    // 0x140c8e820: mov rdi, r13
    rdi = v6182;

    // 0x140c8e823: xor rdi, rsi
    rdi = v6284;

    // 0x140c8e82a: mov rcx, rdi
    rcx = v6295;

    // 0x140c8e831: mov rdx, rdi
    rdx = v6295;

    // 0x140c8e84f: mov rdi, r13
    rdi = v6182;

    // 0x140c8e852: xor rdi, rsi
    rdi = v6342;

    // 0x140c8e859: mov rcx, rdi
    rcx = v6353;

    // 0x140c8e860: mov r8, rdi
    r8 = v6353;

    // 0x140c8e8b7: mov rdi, r13
    rdi = v6182;

    // 0x140c8e8ba: xor rdi, rsi
    rdi = v6462;

    // 0x140c8e8c1: mov rcx, rdi
    rcx = v6473;

    // 0x140c8e8c8: mov r9, rdi
    r9 = v6473;

    // 0x140c8e8cf: shr r9, cl
    r9 = v6488;

    // 0x140c8e90e: sub r9, r8
    r9 = v6565;

    // 0x140c8e929: mov rbx, rax
    rbx = v6577;

    // 0x140c8e92c: mov rdi, rax
    rdi = v6577;

    // 0x140c8e92f: xor rbx, rsi
    rbx = v6581;

    // 0x140c8e936: mov rcx, rbx
    rcx = v6594;

    // 0x140c8e93d: mov rax, rbx
    rax = v6594;

    // 0x140c8e956: add r9, r8
    r9 = v6552;

    // 0x140c8e96a: mov rsi, rdi
    rsi = v6585;

    // 0x140c8e96d: xor rsi, rdx
    rsi = v6659;

    // 0x140c8e974: mov rcx, rsi
    rcx = v6670;

    // 0x140c8e97b: mov r8, rsi
    r8 = v6670;

    // 0x140c8e999: mov rsi, rdi
    rsi = v6585;

    // 0x140c8e99c: mov r10, rdi
    r10 = v6585;

    // 0x140c8e99f: xor rsi, rdx
    rsi = v6717;

    // 0x140c8e9a6: mov rcx, rsi
    rcx = v6730;

    // 0x140c8e9ad: mov rbx, rsi
    rbx = v6730;

    // 0x140c8e9c4: mov r15, rcx
    r15 = v6761;

    // 0x140c8e9ec: mov rax, qword ptr [rbp - 0x38]
    rax = v3245;

    // 0x140c8e9f0: mov rcx, r11
    rcx = v5902;

    // 0x140c8e9f3: and al, cl
    rax = t139;

    // 0x140c8e9ff: sub rdi, r9
    rdi = v6830;

    // 0x140c8ea10: mov rax, r15
    rax = v6768;

    // 0x140c8ea2c: mov rbx, r10
    rbx = v6721;

    // 0x140c8ea2f: xor rbx, rdx
    rbx = v6875;

    // 0x140c8ea36: mov rcx, rbx
    rcx = v6897;

    // 0x140c8ea3d: mov r15, rbx
    r15 = v6897;

    // 0x140c8ea76: mov rbx, r10
    rbx = v6721;

    // 0x140c8ea79: xor rbx, rdx
    rbx = v6973;

    // 0x140c8ea80: mov rcx, rbx
    rcx = v6984;

    // 0x140c8ea87: mov r15, rbx
    r15 = v6984;

    // 0x140c8eaa8: mov rsi, r15
    rsi = v7033;

    // 0x140c8eaab: sub rsi, r9
    rsi = v7051;

    // 0x140c8eaae: sub rsi, rdi
    rsi = v7053;

    // 0x140c8eabb: mov r15, qword ptr [rbp - 0x48]
    r15 = v4705;

    // 0x140c8eabf: xor r15, rbx
    r15 = t140;

    // 0x140c8eac2: imul r15, rbx
    r15 = t141;

    // 0x140c8eac6: mov rcx, r15
    rcx = v7080;

    // 0x140c8eac9: shr rcx, 0x3c
    rcx = t142;

    // 0x140c8eacd: mov rax, r15
    rax = v7080;

    // 0x140c8ead0: shr rax, 0x20
    rax = t143;

    // 0x140c8ead4: shr rax, cl
    rax = t144;

    // 0x140c8eae4: xor rax, r15
    rax = t145;

    // 0x140c8eae7: imul rax, rbx
    rax = t146;

    // 0x140c8eaeb: xor rax, qword ptr [rbp - 0x148]
    rax = t147;

    // 0x140c8eafd: mov r10, qword ptr [rbp - 0x58]
    r10 = v3329;

    // 0x140c8eb04: mov r11, qword ptr [rbp - 0x40]
    r11 = v3397;

    // 0x140c8eb0f: add rbx, r9
    rbx = v6640;

    // 0x140c8eb1c: sub rsi, rbx
    rsi = v7175;

    // 0x140c8eb2a: sub rax, r9
    rax = v7130;

    // 0x140c8eb2d: sub rax, rdi
    rax = v7202;

    // 0x140c8eb30: sub rax, rdx
    rax = v7210;

    // 0x140c8eb33: sub rax, rsi
    rax = v7218;

    // 0x140c8eb40: mov r15, qword ptr [rbp - 0x68]
    r15 = v3903;

    // 0x140c8eb44: xor r15, r13
    r15 = v7234;

    // 0x140c8eb4b: mov rcx, r15
    rcx = v7245;

    // 0x140c8eb52: mov r8, r15
    r8 = v7245;

    // 0x140c8eb66: add rcx, rax
    rcx = t148;

    // 0x140c8eb78: sub r8, r9
    r8 = v7295;

    // 0x140c8eb7b: sub r8, rdi
    r8 = v7313;

    // 0x140c8eb7e: sub r8, rdx
    r8 = v7321;

    // 0x140c8eb81: mov rax, qword ptr [rbp - 0x18]
    rax = v5151;

    // 0x140c8eb90: sub r8, rsi
    r8 = v7329;

    // 0x140c8eb93: sub r8, rcx
    r8 = v7361;

    // 0x140c8eba3: add rbx, qword ptr [rbp - 0x100]
    rbx = v3413;

    // 0x140c8ebaa: add rbx, rsi
    rbx = v7387;

    // 0x140c8ebad: add rbx, rcx
    rbx = v7395;

    // 0x140c8ebbd: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4270;

    // 0x140c8ebcc: add rdx, rax
    rdx = v7413;

    // 0x140c8ebd3: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5669;

    // 0x140c8ebe4: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v3586;

    // 0x140c8ebee: add rsi, qword ptr [rbp - 0x140]
    rsi = v5383;

    // 0x140c8ebf5: sub rbx, rsi
    rbx = v7492;

    // 0x140c8ebf8: mov rcx, rbx
    rcx = v7507;

    // 0x140c8ebff: add rsi, rcx
    rsi = v7517;

    // 0x140c8ec06: mov rax, qword ptr [rbp - 0x70]
    rax = v3426;

    // 0x140c8ec0a: mov rdx, rax
    rdx = v7540;

    // 0x140c8ec0d: sub rdx, rsi
    rdx = v7542;

    // 0x140c8ec10: mov r13, qword ptr [rbp - 0xa0]
    r13 = v6840;

    // 0x140c8ec17: mov r15, r13
    r15 = v7552;

    // 0x140c8ec1e: add rcx, r15
    rcx = v7556;

    // 0x140c8ec21: sub rbx, rcx
    rbx = v7507;

    // 0x140c8ec32: mov r11, qword ptr [rbp - 0x48]
    r11 = v4705;

    // 0x140c8ec36: mov r8, r11
    r8 = v7582;

    // 0x140c8ec39: xor r8, rdi
    r8 = t149;

    // 0x140c8ec3c: imul r8, rdi
    r8 = t150;

    // 0x140c8ec40: mov rcx, r8
    rcx = v7593;

    // 0x140c8ec43: shr rcx, 0x3c
    rcx = t151;

    // 0x140c8ec47: mov rsi, r8
    rsi = v7593;

    // 0x140c8ec4a: shr rsi, 0x20
    rsi = t152;

    // 0x140c8ec4e: shr rsi, cl
    rsi = t153;

    // 0x140c8ec51: sub rdx, r15
    rdx = v7544;

    // 0x140c8ec54: sub rdx, rbx
    rdx = v7622;

    // 0x140c8ec57: xor rsi, r8
    rsi = t154;

    // 0x140c8ec5a: imul rsi, rdi
    rsi = t155;

    // 0x140c8ec68: mov r8, r11
    r8 = v7582;

    // 0x140c8ec6b: xor r8, rdi
    r8 = t156;

    // 0x140c8ec6e: imul r8, rdi
    r8 = t157;

    // 0x140c8ec72: mov rcx, r8
    rcx = v7660;

    // 0x140c8ec75: mov r11, r8
    r11 = v7660;

    // 0x140c8ec78: shr rcx, 0x3c
    rcx = t158;

    // 0x140c8ec7c: shr r8, 0x20
    r8 = t159;

    // 0x140c8ec80: shr r8, cl
    r8 = t160;

    // 0x140c8ec83: xor r8, r11
    r8 = t161;

    // 0x140c8ec86: imul r8, rdi
    r8 = t162;

    // 0x140c8ec8a: xor r8, rsi
    r8 = t163;

    // 0x140c8ec97: xor rcx, r8
    rcx = t164;

    // 0x140c8eca4: add rsi, rcx
    rsi = t165;

    // 0x140c8eca7: mov rcx, rsi
    rcx = v7718;

    // 0x140c8ecaa: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3452;

    // 0x140c8ecae: and rcx, rdi
    rcx = t166;

    // 0x140c8ecb1: add rcx, rcx
    rcx = t167;

    // 0x140c8ecb4: add rdi, rsi
    rdi = t168;

    // 0x140c8ecb7: mov r8, rdi
    r8 = v7745;

    // 0x140c8ecba: sub rdi, rcx
    rdi = t169;

    // 0x140c8ecc8: mov r9, qword ptr [rbp - 0x20]
    r9 = v7185;

    // 0x140c8ecda: and r8, rcx
    r8 = t170;

    // 0x140c8ecdd: mov r11, rsi
    r11 = v7718;

    // 0x140c8ece0: shr r11, 0x23
    r11 = t171;

    // 0x140c8ece4: shr rsi, 0x22
    rsi = t172;

    // 0x140c8ece8: and esi, dword ptr [rbp - 0xc0]
    rsi = t173;

    // 0x140c8ecf5: adc r11d, dword ptr [rbp - 0xb8]
    r11 = t174;

    // 0x140c8ecfc: and rdi, rcx
    rdi = t175;

    // 0x140c8ed02: sbb r11d, esi
    r11 = t176;

    // 0x140c8ed0f: mov rcx, qword ptr [rbp - 0x160]
    rcx = v5269;

    // 0x140c8ed16: mov r8, qword ptr [rbp - 0x120]
    r8 = v6161;

    // 0x140c8ed21: shl r11, 0x23
    r11 = t177;

    // 0x140c8ed25: or r11, rdi
    r11 = t178;

    // 0x140c8ed28: add r15, qword ptr [rbp - 0x10]
    r15 = v7521;

    // 0x140c8ed2c: add r15, rbx
    r15 = v7576;

    // 0x140c8ed39: imul rsi, rax
    rsi = t179;

    // 0x140c8ed3d: mov rdi, r11
    rdi = v7880;

    // 0x140c8ed40: sub rdi, r15
    rdi = v7909;

    // 0x140c8ed43: sub rdi, rdx
    rdi = v7911;

    // 0x140c8ed46: sub rsi, r15
    rsi = v7905;

    // 0x140c8ed49: sub rsi, rdx
    rsi = v7927;

    // 0x140c8ed4c: add r15, rdx
    r15 = v7778;

    // 0x140c8ed4f: mov r10, qword ptr [rbp - 0x18]
    r10 = v7339;

    // 0x140c8ed57: sub rsi, rdi
    rsi = v7935;

    // 0x140c8ed5a: add r15, rdi
    r15 = v7953;

    // 0x140c8ed5d: mov r8, qword ptr [rbp - 0x30]
    r8 = v7423;

    // 0x140c8ed65: add r15, rsi
    r15 = v7975;

    // 0x140c8ed68: mov rax, qword ptr [rbp - 0x118]
    rax = v6953;

    // 0x140c8ed76: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3439;

    // 0x140c8ed7a: mov rdi, qword ptr [rbp - 0x198]
    rdi = v3811;

    // 0x140c8ed81: sub rcx, rdi
    rcx = v7996;

    // 0x140c8ed8e: mov rax, qword ptr [rbp - 0xe0]
    rax = v3331;

    // 0x140c8edaf: mov rsi, r10
    rsi = v7951;

    // 0x140c8edb2: or rsi, r9
    rsi = v7776;

    // 0x140c8edb9: or rsi, rax
    rsi = v8048;

    // 0x140c8edbc: or rsi, r8
    rsi = v8086;

    // 0x140c8edbf: mov rax, rcx
    rax = v8000;

    // 0x140c8edc2: imul rax, rsi
    rax = v8100;

    // 0x140c8edc6: add rax, rdi
    rax = v8102;

    // 0x140c8edd7: mov rax, qword ptr [rbp - 0xc8]
    rax = v3465;

    // 0x140c8ede6: add r12, rax
    r12 = v8127;

    // 0x140c8ede9: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3586;

    // 0x140c8edf0: mov rdi, rdx
    rdi = v8145;

    // 0x140c8edf3: mov rax, qword ptr [rbp - 0xf0]
    rax = v3519;

    // 0x140c8edfa: or rdi, rax
    rdi = v8149;

    // 0x140c8edfd: lea r10, [rdx + rax]
    r10 = v8149;

    // 0x140c8ee01: mov rbx, r10
    rbx = v8158;

    // 0x140c8ee11: mov r14, rax
    r14 = v8149;

    // 0x140c8ee14: and r14, rdi
    r14 = t180;

    // 0x140c8ee17: and rbx, rdi
    rbx = t181;

    // 0x140c8ee1e: shr rax, 0x26
    rax = t182;

    // 0x140c8ee24: or ecx, eax
    rcx = t183;

    // 0x140c8ee29: adc edx, eax
    rdx = t184;

    // 0x140c8ee31: sbb edx, ecx
    rdx = t185;

    // 0x140c8ee33: shl rdx, 0x26
    rdx = t186;

    // 0x140c8ee37: or rdx, r10
    rdx = v8253;

    // 0x140c8ee3a: mov rax, qword ptr [rbp - 0x80]
    rax = v3467;

    // 0x140c8ee3e: sub rax, rdx
    rax = t187;

    // 0x140c8ee41: imul rax, rsi
    rax = v8269;

    // 0x140c8ee45: add rax, rdx
    rax = t188;

    // 0x140c8ee4c: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7015;

    // 0x140c8ee53: mov rax, rdi
    rax = v8300;

    // 0x140c8ee56: or rax, qword ptr [rbp - 0xa8]
    rax = v6623;

    // 0x140c8ee5d: or rax, r13
    rax = v7552;

    // 0x140c8ee60: mov rcx, qword ptr [rbp - 0x150]
    rcx = v5851;

    // 0x140c8ee67: mov rdx, qword ptr [rbp - 0x138]
    rdx = v6721;

    // 0x140c8ee75: add rdx, rcx
    rdx = v8318;

    // 0x140c8ee78: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3480;

    // 0x140c8ee7f: mov r9, rdx
    r9 = v8334;

    // 0x140c8ee82: mov rax, rcx
    rax = v8344;

    // 0x140c8ee85: mov rdx, rcx
    rdx = v8344;

    // 0x140c8ee88: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7185;

    // 0x140c8ee9a: mov r10, qword ptr [rbp - 0x58]
    r10 = v3329;

    // 0x140c8eea4: sub rcx, rax
    rcx = v8375;

    // 0x140c8eeb4: add r9, rax
    r9 = v8352;

    // 0x140c8eeb7: mov rcx, rdx
    rcx = v8356;

    // 0x140c8eeba: sub rcx, rax
    rcx = v8409;

    // 0x140c8eebd: mov r13, qword ptr [rbp - 0x18]
    r13 = v7339;

    // 0x140c8eec5: add r9, rsi
    r9 = v8401;

    // 0x140c8eec8: sub rcx, rsi
    rcx = v8411;

    // 0x140c8eecb: mov rdx, r8
    rdx = v7973;

    // 0x140c8eed2: add rcx, r9
    rcx = v8425;

    // 0x140c8eee3: add r9, qword ptr [rbp - 0x1b8]
    r9 = t189;

    // 0x140c8eeea: mov rsi, rdi
    rsi = v8300;

    // 0x140c8eeed: or rsi, qword ptr [rbp - 0xe0]
    rsi = v3331;

    // 0x140c8eef4: mov rax, qword ptr [rbp - 0x38]
    rax = v3245;

    // 0x140c8eef8: xor al, 1
    rax = t190;

    // 0x140c8eefa: movzx eax, al
    rax = t191;

    // 0x140c8ef01: mov rdi, rsi
    rdi = v8478;

    // 0x140c8ef04: or rdi, rax
    rdi = t192;

    // 0x140c8ef07: mov rax, rdi
    rax = v8511;

    // 0x140c8ef0a: imul rax, r9
    rax = t193;

    // 0x140c8ef1b: sub rcx, rax
    rcx = t194;

    // 0x140c8ef28: add r14, rcx
    r14 = t195;

    // 0x140c8ef2b: mov r8, qword ptr [rbp - 0x70]
    r8 = v8068;

    // 0x140c8ef33: sub r9, rax
    r9 = t196;

    // 0x140c8ef36: sub r9, r14
    r9 = v8557;

    // 0x140c8ef39: add r14, rax
    r14 = v8520;

    // 0x140c8ef46: add r10, r14
    r10 = t197;

    // 0x140c8ef4d: add r10, r9
    r10 = v8583;

    // 0x140c8ef5e: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3493;

    // 0x140c8ef65: imul rcx, rdx
    rcx = t198;

    // 0x140c8ef69: imul rdi, rdx
    rdi = t199;

    // 0x140c8ef77: imul r9, rdi
    r9 = t200;

    // 0x140c8ef7b: add r9, rcx
    r9 = t201;

    // 0x140c8ef7e: imul rdi, rax
    rdi = t202;

    // 0x140c8ef8c: imul rax, rdx
    rax = t203;

    // 0x140c8ef9a: imul r14, rdx
    r14 = t204;

    // 0x140c8ef9e: add rax, rdi
    rax = t205;

    // 0x140c8efa1: add r14, rdi
    r14 = t206;

    // 0x140c8efa8: add r9, rax
    r9 = v8623;

    // 0x140c8efab: sub r14, rax
    r14 = v8655;

    // 0x140c8efae: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7423;

    // 0x140c8efb2: mov rax, rdx
    rax = v8683;

    // 0x140c8efb5: or rax, r13
    rax = v8419;

    // 0x140c8efbc: add r14, r9
    r14 = v8667;

    // 0x140c8efbf: or rsi, r8
    rsi = v8478;

    // 0x140c8efc2: or rsi, qword ptr [rbp - 0x38]
    rsi = t207;

    // 0x140c8efd4: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v3506;

    // 0x140c8efdb: imul rcx, r8
    rcx = t208;

    // 0x140c8efdf: imul rsi, r8
    rsi = t209;

    // 0x140c8efed: imul rdi, rsi
    rdi = t210;

    // 0x140c8eff1: add rdi, rcx
    rdi = t211;

    // 0x140c8effe: imul rcx, r8
    rcx = t212;

    // 0x140c8f002: imul rsi, rax
    rsi = t213;

    // 0x140c8f006: add rsi, rcx
    rsi = t214;

    // 0x140c8f00d: mov r9, rdx
    r9 = v8683;

    // 0x140c8f010: add rsi, rdi
    rsi = v8740;

    // 0x140c8f01d: mov r13, qword ptr [rbp - 0x58]
    r13 = v3329;

    // 0x140c8f024: mov rax, qword ptr [rbp - 0xf0]
    rax = v3519;

    // 0x140c8f02b: sub rax, rdi
    rax = t215;

    // 0x140c8f038: add r8, rax
    r8 = t216;

    // 0x140c8f03b: mov rax, qword ptr [rbp - 0x178]
    rax = v5117;

    // 0x140c8f042: or rax, qword ptr [rbp - 0x188]
    rax = t217;

    // 0x140c8f049: mov cl, byte ptr [rbp - 1]
    rcx = t218;

    // 0x140c8f051: or rax, qword ptr [rbp - 0x180]
    rax = t219;

    // 0x140c8f058: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v2673;

    // 0x140c8f05f: mov rax, qword ptr [rbp - 0x50]
    rax = v7445;

    // 0x140c8f06a: mov rax, qword ptr [rbp - 0x78]
    rax = v8106;

    // 0x140c8f079: mov rax, qword ptr [rbp - 0x80]
    rax = v8281;

    // 0x140c8f084: mov rax, qword ptr [rbp - 0x28]
    rax = v8447;

    // 0x140c8f0a4: setne al
    rax = t220;

    // 0x140c8f0a7: or al, cl
    rax = t221;

    // 0x140c8f0a9: and al, dl
    rax = t222;

    // 0x140c8f0ab: movzx ecx, al
    rcx = t223;

    // 0x140c8f0ae: or ecx, r9d
    rcx = t223;

    // 0x140c8f0b1: imul rcx, r8
    rcx = t224;

    // 0x140c8f0c2: add rax, rcx
    rax = t225;

    // 0x140c8f0cf: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3452;

    // 0x140c8f0d3: and rcx, rsi
    rcx = t226;

    // 0x140c8f0e0: add rdx, rsi
    rdx = t227;

    // 0x140c8f0e3: add rcx, rcx
    rcx = t228;

    // 0x140c8f0e6: mov rsi, rdx
    rsi = v9009;

    // 0x140c8f0e9: sub rdx, rcx
    rdx = t229;

    // 0x140c8f0f6: and rsi, r8
    rsi = t230;

    // 0x140c8f0f9: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v5963;

    // 0x140c8f100: and edi, 0x1ae7ee31
    rdi = t231;

    // 0x140c8f10d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5941;

    // 0x140c8f114: adc ecx, 0
    rcx = t232;

    // 0x140c8f117: and rdx, r8
    rdx = t233;

    // 0x140c8f11d: sbb ecx, edi
    rcx = t234;

    // 0x140c8f11f: add ecx, 0xd73f718
    rcx = t235;

    // 0x140c8f125: shl rcx, 0x23
    rcx = t236;

    // 0x140c8f129: or rcx, rdx
    rcx = t237;

    // 0x140c8f12c: mov rdx, rcx
    rdx = v9113;

    // 0x140c8f139: imul rcx, rdx
    rcx = t238;

    // 0x140c8f13d: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v3532;

    // 0x140c8f144: sub rcx, rdx
    rcx = t239;

    // 0x140c8f147: mov r12, qword ptr [rbp - 0x20]
    r12 = v7185;

    // 0x140c8f14f: add rdx, rcx
    rdx = v9128;

    // 0x140c8f152: sub r11, rdx
    r11 = t240;

    // 0x140c8f15a: add rdx, r11
    rdx = v9144;

    // 0x140c8f15d: add r11, rcx
    r11 = v9140;

    // 0x140c8f167: add r11, rdx
    r11 = v9164;

    // 0x140c8f16a: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v3558;

    // 0x140c8f171: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v4295;

    // 0x140c8f178: sub rsi, rcx
    rsi = v9202;

    // 0x140c8f17b: mov r10, qword ptr [rbp - 0x1d0]
    r10 = v3545;

    // 0x140c8f182: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v4316;

    // 0x140c8f189: sbb rdx, r10
    rdx = v9214;

    // 0x140c8f193: mov r9, qword ptr [rbp - 0x190]
    r9 = v5137;

    // 0x140c8f19a: and r9d, dword ptr [rbp - 0x84]
    r9 = t241;

    // 0x140c8f1a1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3397;

    // 0x140c8f1a5: mov eax, dword ptr [rbp - 0x88]
    rax = t242;

    // 0x140c8f1b5: mov r8, rdi
    r8 = v9245;

    // 0x140c8f1bf: mov rax, rsi
    rax = v9204;

    // 0x140c8f1c6: mov rsi, rax
    rsi = v9288;

    // 0x140c8f1c9: mov r14, rax
    r14 = v9288;

    // 0x140c8f1cc: mov rax, rcx
    rax = v9200;

    // 0x140c8f1cf: add rsi, rcx
    rsi = v9200;

    // 0x140c8f1d2: mov rdi, rdx
    rdi = v9282;

    // 0x140c8f1d5: mov r15, rdx
    r15 = v9282;

    // 0x140c8f208: add rdx, r8
    rdx = v9338;

    // 0x140c8f20b: mov r8, r10
    r8 = v9212;

    // 0x140c8f212: add r8, rdx
    r8 = v9349;

    // 0x140c8f215: sub rax, r14
    rax = v9344;

    // 0x140c8f218: sbb r8, r15
    r8 = v9363;

    // 0x140c8f223: add rax, rsi
    rax = v9298;

    // 0x140c8f24b: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v3571;

    // 0x140c8f252: mov rsi, qword ptr [rbp - 0x1d8]
    rsi = v3698;

    // 0x140c8f259: sub rdx, rsi
    rdx = v9453;

    // 0x140c8f25c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8048;

    // 0x140c8f260: or rdi, r12
    rdi = v9465;

    // 0x140c8f263: imul rdi, rdx
    rdi = v9457;

    // 0x140c8f267: sub rax, rsi
    rax = v9446;

    // 0x140c8f26a: sub rax, rdi
    rax = t243;

    // 0x140c8f277: add rcx, rax
    rcx = t244;

    // 0x140c8f27a: lea rax, [rdi + rsi]
    rax = v9474;

    // 0x140c8f27e: sub rdx, rdi
    rdx = t245;

    // 0x140c8f281: mov r11, qword ptr [rbp - 0x18]
    r11 = v7339;

    // 0x140c8f289: add rax, rcx
    rax = v9504;

    // 0x140c8f28c: sub rdx, rcx
    rdx = v9506;

    // 0x140c8f28f: mov r15, qword ptr [rbp - 0x30]
    r15 = v7423;

    // 0x140c8f297: add rdx, rax
    rdx = v9520;

    // 0x140c8f2a1: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3413;

    // 0x140c8f2a8: mov rdx, qword ptr [rbp - 0x168]
    rdx = v6418;

    // 0x140c8f2c0: mov r8, qword ptr [rbp - 0xa0]
    r8 = v6840;

    // 0x140c8f2cb: add rdx, rax
    rdx = v9563;

    // 0x140c8f2ce: mov r9, qword ptr [rbp - 0x158]
    r9 = v7033;

    // 0x140c8f2d8: mov rdi, rdx
    rdi = v9583;

    // 0x140c8f2e8: add rax, rcx
    rax = v9565;

    // 0x140c8f2eb: mov r14, qword ptr [rbp - 0x98]
    r14 = v7015;

    // 0x140c8f2f6: add rax, rdx
    rax = v9613;

    // 0x140c8f2f9: add rdx, rdi
    rdx = v9601;

    // 0x140c8f2fc: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7295;

    // 0x140c8f314: sub rdi, rcx
    rdi = v9645;

    // 0x140c8f324: add rcx, rax
    rcx = v9627;

    // 0x140c8f338: add rax, rdx
    rax = v9695;

    // 0x140c8f35d: add rcx, rax
    rcx = v9740;

    // 0x140c8f385: mov rcx, qword ptr [rbp - 0x170]
    rcx = v6534;

    // 0x140c8f3a8: add rcx, rdx
    rcx = v9796;

    // 0x140c8f3b3: sub rdx, rcx
    rdx = v9792;

    // 0x140c8f3c0: add rsi, rdx
    rsi = v9818;

    // 0x140c8f3c7: sub rdx, rsi
    rdx = v9810;

    // 0x140c8f3d4: add rdi, rdx
    rdi = v9840;

    // 0x140c8f3db: sub rdx, rdi
    rdx = v9832;

    // 0x140c8f3e8: add r8, rdx
    r8 = v9862;

    // 0x140c8f3ef: sub rdx, r8
    rdx = v9854;

    // 0x140c8f3fc: add r9, rdx
    r9 = v9884;

    // 0x140c8f403: sub rdx, r9
    rdx = v9876;

    // 0x140c8f410: add r10, rdx
    r10 = v9906;

    // 0x140c8f417: add rax, qword ptr [rbp - 0xd0]
    rax = v3380;

    // 0x140c8f41e: add rax, rcx
    rax = v9920;

    // 0x140c8f421: add rax, rsi
    rax = v9928;

    // 0x140c8f424: add rax, rdi
    rax = v9936;

    // 0x140c8f427: add rax, r8
    rax = v9944;

    // 0x140c8f42a: add rax, r9
    rax = v9952;

    // 0x140c8f42d: add rax, r10
    rax = v9960;

    // 0x140c8f441: mov r12, rbx
    r12 = v8838;

    // 0x140c8f44b: pop rbp
    rbp = v2057;

    // 0x140448eb1: mov rsp, r12
    rsp = v9994;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7979;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8864;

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
    r9 = v8888;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8901;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8595;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8698;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8772;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8988;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9192;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9542;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140448ec1: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t246;
    *(uint8_t*)0x7fff001fee4e = t247;
    *(uint8_t*)0x7fff001fee4d = t248;
    *(uint8_t*)0x7fff001fee4c = t249;
    *(uint8_t*)0x7fff001fee4b = t250;
    *(uint8_t*)0x7fff001fee4a = t251;
    *(uint8_t*)0x7fff001fee49 = t252;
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
    *(uint8_t*)0x7fff001fee77 = t253;
    *(uint8_t*)0x7fff001fee76 = t254;
    *(uint8_t*)0x7fff001fee75 = t255;
    *(uint8_t*)0x7fff001fee74 = t256;
    *(uint8_t*)0x7fff001fee73 = t257;
    *(uint8_t*)0x7fff001fee72 = t258;
    *(uint8_t*)0x7fff001fee71 = t259;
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
    *(uint8_t*)0x7fff001fee97 = t260;
    *(uint8_t*)0x7fff001fee96 = t261;
    *(uint8_t*)0x7fff001fee95 = t262;
    *(uint8_t*)0x7fff001fee94 = t263;
    *(uint8_t*)0x7fff001fee93 = t264;
    *(uint8_t*)0x7fff001fee92 = t265;
    *(uint8_t*)0x7fff001fee91 = t266;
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
    *(uint8_t*)0x7fff001feecf = t267;
    *(uint8_t*)0x7fff001feece = t268;
    *(uint8_t*)0x7fff001feecd = t269;
    *(uint8_t*)0x7fff001feecc = t270;
    *(uint8_t*)0x7fff001feecb = t271;
    *(uint8_t*)0x7fff001feeca = t272;
    *(uint8_t*)0x7fff001feec9 = t273;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t274;
    *(uint8_t*)0x7fff001fee26 = t275;
    *(uint8_t*)0x7fff001fee25 = t276;
    *(uint8_t*)0x7fff001fee24 = t277;
    *(uint8_t*)0x7fff001fee23 = t278;
    *(uint8_t*)0x7fff001fee22 = t279;
    *(uint8_t*)0x7fff001fee21 = t280;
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
    *(uint8_t*)0x7fff001fef2f = t281;
    *(uint8_t*)0x7fff001fef2e = t282;
    *(uint8_t*)0x7fff001fef2d = t283;
    *(uint8_t*)0x7fff001fef2c = t284;
    *(uint8_t*)0x7fff001fef2b = t285;
    *(uint8_t*)0x7fff001fef2a = t286;
    *(uint8_t*)0x7fff001fef29 = t287;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t288;
    *(uint8_t*)0x7fff001fef3e = t289;
    *(uint8_t*)0x7fff001fef3d = t290;
    *(uint8_t*)0x7fff001fef3c = t291;
    *(uint8_t*)0x7fff001fef3b = t292;
    *(uint8_t*)0x7fff001fef3a = t293;
    *(uint8_t*)0x7fff001fef39 = t294;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t295;
    *(uint8_t*)0x7fff001fef46 = t296;
    *(uint8_t*)0x7fff001fef45 = t297;
    *(uint8_t*)0x7fff001fef44 = t298;
    *(uint8_t*)0x7fff001fef43 = t299;
    *(uint8_t*)0x7fff001fef42 = t300;
    *(uint8_t*)0x7fff001fef41 = t301;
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
    *(uint8_t*)0x7fff001fef67 = t302;
    *(uint8_t*)0x7fff001fef66 = t303;
    *(uint8_t*)0x7fff001fef65 = t304;
    *(uint8_t*)0x7fff001fef64 = t305;
    *(uint8_t*)0x7fff001fef63 = t306;
    *(uint8_t*)0x7fff001fef62 = t307;
    *(uint8_t*)0x7fff001fef61 = t308;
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
    *(uint8_t*)0x7fff001fef97 = t309;
    *(uint8_t*)0x7fff001fef96 = t310;
    *(uint8_t*)0x7fff001fef95 = t311;
    *(uint8_t*)0x7fff001fef94 = t312;
    *(uint8_t*)0x7fff001fef93 = t313;
    *(uint8_t*)0x7fff001fef92 = t314;
    *(uint8_t*)0x7fff001fef91 = t315;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t316;
    *(uint8_t*)0x7fff001fef9e = t317;
    *(uint8_t*)0x7fff001fef9d = t318;
    *(uint8_t*)0x7fff001fef9c = t319;
    *(uint8_t*)0x7fff001fef9b = t320;
    *(uint8_t*)0x7fff001fef9a = t321;
    *(uint8_t*)0x7fff001fef99 = t322;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t323;
    *(uint8_t*)0x7fff001fefb6 = t324;
    *(uint8_t*)0x7fff001fefb5 = t325;
    *(uint8_t*)0x7fff001fefb4 = t326;
    *(uint8_t*)0x7fff001fefb3 = t327;
    *(uint8_t*)0x7fff001fefb2 = t328;
    *(uint8_t*)0x7fff001fefb1 = t329;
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

    // 0x140497c37: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b08ccf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b08ce0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c8dcd1: push rbp
    *(uint8_t*)0x7fff001fee37 = t302;
    *(uint8_t*)0x7fff001fee36 = t303;
    *(uint8_t*)0x7fff001fee35 = t304;
    *(uint8_t*)0x7fff001fee34 = t305;
    *(uint8_t*)0x7fff001fee33 = t306;
    *(uint8_t*)0x7fff001fee32 = t307;
    *(uint8_t*)0x7fff001fee31 = t308;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c8dcdc: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x140c8dd30: mov r15d, edx
    *(bytes<0>*)<sym> = t330;

    // 0x140c8dd36: mov edi, edx
    *(bytes<0>*)<sym> = t330;

    // 0x140c8ddaf: mov qword ptr [rbp - 0x1b8], r11
    *(uint8_t*)0x7fff001fec7f = t331;
    *(uint8_t*)0x7fff001fec7e = t332;
    *(uint8_t*)0x7fff001fec7d = t333;
    *(uint8_t*)0x7fff001fec7c = t334;
    *(uint8_t*)0x7fff001fec7b = t335;
    *(uint8_t*)0x7fff001fec7a = t336;
    *(uint8_t*)0x7fff001fec79 = t337;
    *(uint64_t*)0x7fff001fec78 = v2885;

    // 0x140c8de66: movzx eax, dl
    *(bytes<0>*)<sym> = t338;
    *(bytes<0>*)<sym> = t339;

    // 0x140c8de7a: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x9deaecd059d8b9cb;

    // 0x140c8de7d: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140c8de8d: cmp r12, rdx
    *(bytes<0>*)<sym> = 0x9deaecd059d8b9cc;

    // 0x140c8dea2: cmp r12, rdi
    *(bytes<0>*)<sym> = 0xae4e45a302a2fdac;

    // 0x140c8dea8: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3299;

    // 0x140c8deb8: cmp r12, rdi
    *(bytes<0>*)<sym> = 0xae4e45a302a2fdab;

    // 0x140c8dec4: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3331;

    // 0x140c8defc: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xfc;
    *(uint8_t*)0x7fff001fed36 = 0x51;
    *(uint8_t*)0x7fff001fed35 = 0x92;
    *(uint8_t*)0x7fff001fed34 = 0xfa;
    *(uint8_t*)0x7fff001fed33 = 0x89;
    *(uint8_t*)0x7fff001fed32 = 0xe0;
    *(uint8_t*)0x7fff001fed31 = 0x2b;
    *(uint64_t*)0x7fff001fed30 = v3413;

    // 0x140c8df08: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t340;
    *(uint8_t*)0x7fff001fedc6 = t341;
    *(uint8_t*)0x7fff001fedc5 = t342;
    *(uint8_t*)0x7fff001fedc4 = t343;
    *(uint8_t*)0x7fff001fedc3 = t344;
    *(uint8_t*)0x7fff001fedc2 = t345;
    *(uint8_t*)0x7fff001fedc1 = t346;
    *(uint64_t*)0x7fff001fedc0 = v3426;

    // 0x140c8df11: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t347;
    *(uint8_t*)0x7fff001fedbe = t348;
    *(uint8_t*)0x7fff001fedbd = t349;
    *(uint8_t*)0x7fff001fedbc = t350;
    *(uint8_t*)0x7fff001fedbb = t351;
    *(uint8_t*)0x7fff001fedba = t352;
    *(uint8_t*)0x7fff001fedb9 = t353;
    *(uint64_t*)0x7fff001fedb8 = v3439;

    // 0x140c8df1d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t354;
    *(uint8_t*)0x7fff001fedd6 = t355;
    *(uint8_t*)0x7fff001fedd5 = t356;
    *(uint8_t*)0x7fff001fedd4 = t357;
    *(uint8_t*)0x7fff001fedd3 = t358;
    *(uint8_t*)0x7fff001fedd2 = t359;
    *(uint8_t*)0x7fff001fedd1 = t360;
    *(uint64_t*)0x7fff001fedd0 = v3452;

    // 0x140c8df31: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t361;
    *(uint8_t*)0x7fff001fedb6 = t362;
    *(uint8_t*)0x7fff001fedb5 = t363;
    *(uint8_t*)0x7fff001fedb4 = t364;
    *(uint8_t*)0x7fff001fedb3 = t365;
    *(uint8_t*)0x7fff001fedb2 = t366;
    *(uint8_t*)0x7fff001fedb1 = t367;
    *(uint64_t*)0x7fff001fedb0 = v3467;

    // 0x140c8df3d: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3480;

    // 0x140c8df49: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t368;
    *(uint8_t*)0x7fff001fed3e = t369;
    *(uint8_t*)0x7fff001fed3d = t370;
    *(uint8_t*)0x7fff001fed3c = t371;
    *(uint8_t*)0x7fff001fed3b = t372;
    *(uint8_t*)0x7fff001fed3a = t373;
    *(uint8_t*)0x7fff001fed39 = t374;
    *(uint64_t*)0x7fff001fed38 = v3493;

    // 0x140c8df58: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t375;
    *(uint8_t*)0x7fff001fec86 = t376;
    *(uint8_t*)0x7fff001fec85 = t377;
    *(uint8_t*)0x7fff001fec84 = t378;
    *(uint8_t*)0x7fff001fec83 = t379;
    *(uint8_t*)0x7fff001fec82 = t380;
    *(uint8_t*)0x7fff001fec81 = t381;
    *(uint64_t*)0x7fff001fec80 = v3506;

    // 0x140c8df67: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t382;
    *(uint8_t*)0x7fff001fed46 = t383;
    *(uint8_t*)0x7fff001fed45 = t384;
    *(uint8_t*)0x7fff001fed44 = t385;
    *(uint8_t*)0x7fff001fed43 = t386;
    *(uint8_t*)0x7fff001fed42 = t387;
    *(uint8_t*)0x7fff001fed41 = t388;
    *(uint64_t*)0x7fff001fed40 = v3519;

    // 0x140c8df76: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t389;
    *(uint8_t*)0x7fff001fec76 = t390;
    *(uint8_t*)0x7fff001fec75 = t391;
    *(uint8_t*)0x7fff001fec74 = t392;
    *(uint8_t*)0x7fff001fec73 = t393;
    *(uint8_t*)0x7fff001fec72 = t394;
    *(uint8_t*)0x7fff001fec71 = t395;
    *(uint64_t*)0x7fff001fec70 = v3532;

    // 0x140c8df85: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3545;

    // 0x140c8df94: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3558;

    // 0x140c8dfa3: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = t396;
    *(uint8_t*)0x7fff001fec56 = t397;
    *(uint8_t*)0x7fff001fec55 = t398;
    *(uint8_t*)0x7fff001fec54 = t399;
    *(uint8_t*)0x7fff001fec53 = t400;
    *(uint8_t*)0x7fff001fec52 = t401;
    *(uint8_t*)0x7fff001fec51 = t402;
    *(uint64_t*)0x7fff001fec50 = v3571;

    // 0x140c8dfb8: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3586;

    // 0x140c8dfdf: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t403;
    *(uint8_t*)0x7fff001fedfe = t404;
    *(uint8_t*)0x7fff001fedfd = t405;
    *(uint8_t*)0x7fff001fedfc = t406;
    *(uint8_t*)0x7fff001fedfb = t407;
    *(uint8_t*)0x7fff001fedfa = t408;
    *(uint8_t*)0x7fff001fedf9 = t409;
    *(uint64_t*)0x7fff001fedf8 = v3245;

    // 0x140c8dfea: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v3380;

    // 0x140c8e00c: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3698;

    // 0x140c8e04f: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v3465;

    // 0x140c8e06a: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3811;

    // 0x140c8e097: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3397;

    // 0x140c8e13e: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v3903;

    // 0x140c8e167: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3958;

    // 0x140c8e180: mov dword ptr [rbp - 0x8c], eax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint32_t*)0x7fff001feda4 = 0x1;

    // 0x140c8e1c1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c8e1c7: mov dword ptr [rbp - 0x90], ebx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x1;
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x140c8e214: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0x8e;
    *(uint8_t*)0x7fff001fec96 = 0xa4;
    *(uint8_t*)0x7fff001fec95 = 0x22;
    *(uint8_t*)0x7fff001fec94 = 0x69;
    *(uint8_t*)0x7fff001fec93 = 0x66;
    *(uint8_t*)0x7fff001fec92 = 0xbf;
    *(uint8_t*)0x7fff001fec91 = 0x54;
    *(uint64_t*)0x7fff001fec90 = v4295;

    // 0x140c8e224: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4316;

    // 0x140c8e2aa: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4270;

    // 0x140c8e2cb: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4500;

    // 0x140c8e2dc: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3720;

    // 0x140c8e314: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x34;
    *(uint8_t*)0x7fff001fedde = 0x97;
    *(uint8_t*)0x7fff001feddd = 0xff;
    *(uint8_t*)0x7fff001feddc = 0xf5;
    *(uint8_t*)0x7fff001feddb = 0x7b;
    *(uint8_t*)0x7fff001fedda = 0xc8;
    *(uint8_t*)0x7fff001fedd9 = 0x4f;
    *(uint64_t*)0x7fff001fedd8 = v3329;

    // 0x140c8e37d: imul edx, dword ptr [rbp - 0xf8], 0xbfc76cbf
    *(bytes<0>*)<sym> = t410;

    // 0x140c8e40c: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t411;
    *(uint8_t*)0x7fff001fecae = t412;
    *(uint8_t*)0x7fff001fecad = t413;
    *(uint8_t*)0x7fff001fecac = t414;
    *(uint8_t*)0x7fff001fecab = t415;
    *(uint8_t*)0x7fff001fecaa = t416;
    *(uint8_t*)0x7fff001feca9 = t417;
    *(uint64_t*)0x7fff001feca8 = v4849;

    // 0x140c8e416: mov esi, eax
    *(bytes<0>*)<sym> = t418;

    // 0x140c8e418: mov dword ptr [rbp - 0x84], eax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = t419;
    *(uint32_t*)0x7fff001fedac = t418;

    // 0x140c8e42b: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t420;
    *(uint8_t*)0x7fff001fedee = t421;
    *(uint8_t*)0x7fff001feded = t422;
    *(uint8_t*)0x7fff001fedec = t423;
    *(uint8_t*)0x7fff001fedeb = t424;
    *(uint8_t*)0x7fff001fedea = t425;
    *(uint8_t*)0x7fff001fede9 = t426;
    *(uint64_t*)0x7fff001fede8 = v4705;

    // 0x140c8e44e: movdqu xmmword ptr [r8 + rcx], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x8ea4226966bf5460;

    // 0x140c8e45e: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t427;
    *(uint8_t*)0x7fff001fecee = t428;
    *(uint8_t*)0x7fff001feced = t429;
    *(uint8_t*)0x7fff001fecec = t430;
    *(uint8_t*)0x7fff001feceb = t431;
    *(uint8_t*)0x7fff001fecea = t432;
    *(uint8_t*)0x7fff001fece9 = t433;
    *(uint64_t*)0x7fff001fece8 = v4838;

    // 0x140c8e474: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t434;
    *(uint8_t*)0x7fff001fecb6 = t435;
    *(uint8_t*)0x7fff001fecb5 = t436;
    *(uint8_t*)0x7fff001fecb4 = t437;
    *(uint8_t*)0x7fff001fecb3 = t438;
    *(uint8_t*)0x7fff001fecb2 = t439;
    *(uint8_t*)0x7fff001fecb1 = t440;
    *(uint64_t*)0x7fff001fecb0 = v4989;

    // 0x140c8e47e: mov r15d, eax
    *(bytes<0>*)<sym> = t441;

    // 0x140c8e481: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = t442;
    *(uint32_t*)0x7fff001feda8 = t441;

    // 0x140c8e4b7: mov qword ptr [r12 + rdx], rcx
    *(uint64_t*)0x7fff001fed20 = v5061;

    // 0x140c8e4bf: mov qword ptr [r11 + rdx], rcx
    *(uint8_t*)0x7fff001fed27 = t443;
    *(uint8_t*)0x7fff001fed26 = t444;
    *(uint8_t*)0x7fff001fed25 = t445;
    *(uint8_t*)0x7fff001fed24 = t446;
    *(uint8_t*)0x7fff001fed23 = t447;
    *(uint8_t*)0x7fff001fed22 = t448;
    *(uint8_t*)0x7fff001fed21 = t449;
    *(uint64_t*)0x7fff001fed20 = v5074;

    // 0x140c8e4cd: and ecx, esi
    *(bytes<0>*)<sym> = t450;

    // 0x140c8e4df: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t451;
    *(uint8_t*)0x7fff001fecbe = t452;
    *(uint8_t*)0x7fff001fecbd = t453;
    *(uint8_t*)0x7fff001fecbc = t454;
    *(uint8_t*)0x7fff001fecbb = t455;
    *(uint8_t*)0x7fff001fecba = t456;
    *(uint8_t*)0x7fff001fecb9 = t457;
    *(uint64_t*)0x7fff001fecb8 = v5117;

    // 0x140c8e4ee: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5137;

    // 0x140c8e4f5: and ecx, eax
    *(bytes<0>*)<sym> = t458;

    // 0x140c8e4f7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t459;
    *(uint8_t*)0x7fff001fee1e = t460;
    *(uint8_t*)0x7fff001fee1d = t461;
    *(uint8_t*)0x7fff001fee1c = t462;
    *(uint8_t*)0x7fff001fee1b = t463;
    *(uint8_t*)0x7fff001fee1a = t464;
    *(uint8_t*)0x7fff001fee19 = t465;
    *(uint64_t*)0x7fff001fee18 = v5151;

    // 0x140c8e549: mov qword ptr [rbp - 0x160], r13
    *(uint8_t*)0x7fff001fecd7 = 0x62;
    *(uint8_t*)0x7fff001fecd6 = 0xa4;
    *(uint8_t*)0x7fff001fecd5 = 0xbc;
    *(uint8_t*)0x7fff001fecd4 = 0xd6;
    *(uint8_t*)0x7fff001fecd3 = 0x8f;
    *(uint8_t*)0x7fff001fecd2 = 0x4;
    *(uint8_t*)0x7fff001fecd1 = 0x90;
    *(uint64_t*)0x7fff001fecd0 = v5269;

    // 0x140c8e57b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5328;

    // 0x140c8e5d8: mov qword ptr [rbp - 0x140], r13
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5383;

    // 0x140c8e5f0: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c8e5f7: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x129513;

    // 0x140c8e64b: cmp qword ptr [rbp - 0x10], rsi
    *(bytes<0>*)<sym> = v5328;

    // 0x140c8e653: cmp r13, rsi
    *(bytes<0>*)<sym> = v5383;

    // 0x140c8e65e: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5669;

    // 0x140c8e66a: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c8e678: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c8e687: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x35660e;

    // 0x140c8e71b: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t466;
    *(uint8_t*)0x7fff001fed86 = t467;
    *(uint8_t*)0x7fff001fed85 = t468;
    *(uint8_t*)0x7fff001fed84 = t469;
    *(uint8_t*)0x7fff001fed83 = t470;
    *(uint8_t*)0x7fff001fed82 = t471;
    *(uint8_t*)0x7fff001fed81 = t472;
    *(uint64_t*)0x7fff001fed80 = v5912;

    // 0x140c8e72f: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t473;
    *(uint8_t*)0x7fff001fed7e = t474;
    *(uint8_t*)0x7fff001fed7d = t475;
    *(uint8_t*)0x7fff001fed7c = t476;
    *(uint8_t*)0x7fff001fed7b = t477;
    *(uint8_t*)0x7fff001fed7a = t478;
    *(uint8_t*)0x7fff001fed79 = t479;
    *(uint64_t*)0x7fff001fed78 = v5941;

    // 0x140c8e73d: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t480;
    *(uint8_t*)0x7fff001fed76 = t481;
    *(uint8_t*)0x7fff001fed75 = t482;
    *(uint8_t*)0x7fff001fed74 = t483;
    *(uint8_t*)0x7fff001fed73 = t484;
    *(uint8_t*)0x7fff001fed72 = t485;
    *(uint8_t*)0x7fff001fed71 = t486;
    *(uint64_t*)0x7fff001fed70 = v5963;

    // 0x140c8e744: and edx, 0x1b8e6f1c
    *(bytes<0>*)<sym> = t487;

    // 0x140c8e74f: cmp rcx, rsi
    *(bytes<0>*)<sym> = t488;

    // 0x140c8e756: or edi, edx
    *(bytes<0>*)<sym> = t489;

    // 0x140c8e758: cmp rsi, rbx
    *(bytes<0>*)<sym> = t490;

    // 0x140c8e75b: mov edx, r10d
    *(bytes<0>*)<sym> = t491;

    // 0x140c8e75e: adc edx, 0
    *(bytes<0>*)<sym> = t492;

    // 0x140c8e761: sub edx, edi
    *(bytes<0>*)<sym> = t493;

    // 0x140c8e763: add edx, 0xdc7378e
    *(bytes<0>*)<sym> = t494;

    // 0x140c8e79b: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = 0x88;
    *(uint8_t*)0x7fff001fece6 = 0x60;
    *(uint8_t*)0x7fff001fece5 = 0x1a;
    *(uint8_t*)0x7fff001fece4 = 0xb3;
    *(uint8_t*)0x7fff001fece3 = 0x7;
    *(uint8_t*)0x7fff001fece2 = 0x12;
    *(uint8_t*)0x7fff001fece1 = 0x95;
    *(uint64_t*)0x7fff001fece0 = v5851;

    // 0x140c8e7b3: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x88;
    *(uint8_t*)0x7fff001fed16 = 0x60;
    *(uint8_t*)0x7fff001fed15 = 0x1a;
    *(uint8_t*)0x7fff001fed14 = 0xb3;
    *(uint8_t*)0x7fff001fed13 = 0x7;
    *(uint8_t*)0x7fff001fed12 = 0x12;
    *(uint8_t*)0x7fff001fed11 = 0x95;
    *(uint64_t*)0x7fff001fed10 = v6161;

    // 0x140c8e891: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x6;
    *(uint8_t*)0x7fff001fecce = 0x69;
    *(uint8_t*)0x7fff001feccd = 0x54;
    *(uint8_t*)0x7fff001feccc = 0x1d;
    *(uint8_t*)0x7fff001feccb = 0xac;
    *(uint8_t*)0x7fff001fecca = 0xb3;
    *(uint8_t*)0x7fff001fecc9 = 0x14;
    *(uint64_t*)0x7fff001fecc8 = v6418;

    // 0x140c8e8e6: cmp r9, rax
    *(bytes<0>*)<sym> = 0x4c21ddcc653f730d;

    // 0x140c8e8f3: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v6534;

    // 0x140c8e94f: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6623;

    // 0x140c8e9c7: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0xb;
    *(uint8_t*)0x7fff001fed06 = 0xbe;
    *(uint8_t*)0x7fff001fed05 = 0x86;
    *(uint8_t*)0x7fff001fed04 = 0x2d;
    *(uint8_t*)0x7fff001fed03 = 0xfa;
    *(uint8_t*)0x7fff001fed02 = 0xa2;
    *(uint8_t*)0x7fff001fed01 = 0xd5;
    *(uint64_t*)0x7fff001fed00 = v6761;

    // 0x140c8e9e5: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x9c;
    *(uint8_t*)0x7fff001fed0e = 0x66;
    *(uint8_t*)0x7fff001fed0d = 0x70;
    *(uint8_t*)0x7fff001fed0c = 0x16;
    *(uint8_t*)0x7fff001fed0b = 0x8;
    *(uint8_t*)0x7fff001fed0a = 0x26;
    *(uint8_t*)0x7fff001fed09 = 0xb5;
    *(uint64_t*)0x7fff001fed08 = v6801;

    // 0x140c8ea05: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6840;

    // 0x140c8ea25: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6721;

    // 0x140c8ea61: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x3f;
    *(uint8_t*)0x7fff001fed1e = 0xfa;
    *(uint8_t*)0x7fff001fed1d = 0xff;
    *(uint8_t*)0x7fff001fed1c = 0x6a;
    *(uint8_t*)0x7fff001fed1b = 0x63;
    *(uint8_t*)0x7fff001fed1a = 0x4d;
    *(uint8_t*)0x7fff001fed19 = 0xd7;
    *(uint64_t*)0x7fff001fed18 = v6953;

    // 0x140c8eaa1: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = 0x53;
    *(uint8_t*)0x7fff001fecde = 0x80;
    *(uint8_t*)0x7fff001fecdd = 0xa4;
    *(uint8_t*)0x7fff001fecdc = 0x4;
    *(uint8_t*)0x7fff001fecdb = 0xf4;
    *(uint8_t*)0x7fff001fecda = 0x7d;
    *(uint8_t*)0x7fff001fecd9 = 0x76;
    *(uint64_t*)0x7fff001fecd8 = v7033;

    // 0x140c8eaf6: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7015;

    // 0x140c8eb22: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7185;

    // 0x140c8eb74: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x1c;
    *(uint8_t*)0x7fff001fedce = 0xbe;
    *(uint8_t*)0x7fff001fedcd = 0xd1;
    *(uint8_t*)0x7fff001fedcc = 0xae;
    *(uint8_t*)0x7fff001fedcb = 0x6b;
    *(uint8_t*)0x7fff001fedca = 0xfc;
    *(uint8_t*)0x7fff001fedc9 = 0x52;
    *(uint64_t*)0x7fff001fedc8 = v7295;

    // 0x140c8eb88: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7339;

    // 0x140c8ebc4: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7423;

    // 0x140c8ebcf: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0xe3;
    *(uint8_t*)0x7fff001fede6 = 0x71;
    *(uint8_t*)0x7fff001fede5 = 0xc7;
    *(uint8_t*)0x7fff001fede4 = 0xe2;
    *(uint8_t*)0x7fff001fede3 = 0x7a;
    *(uint8_t*)0x7fff001fede2 = 0x9f;
    *(uint8_t*)0x7fff001fede1 = 0x2a;
    *(uint64_t*)0x7fff001fede0 = v7445;

    // 0x140c8ec02: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v7521;

    // 0x140c8ece8: and esi, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t495;

    // 0x140c8ecee: cmp r8, qword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t496;

    // 0x140c8ecf5: adc r11d, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t497;

    // 0x140c8ecff: cmp r8, rdi
    *(bytes<0>*)<sym> = t498;

    // 0x140c8ed02: sbb r11d, esi
    *(bytes<0>*)<sym> = t499;

    // 0x140c8ed1d: mov qword ptr [rsi + rcx], r8
    *(uint8_t*)0x7fff001ff00f = 0x88;
    *(uint8_t*)0x7fff001ff00e = 0x60;
    *(uint8_t*)0x7fff001ff00d = 0x1a;
    *(uint8_t*)0x7fff001ff00c = 0xb3;
    *(uint8_t*)0x7fff001ff00b = 0x7;
    *(uint8_t*)0x7fff001ff00a = 0x12;
    *(uint8_t*)0x7fff001ff009 = 0x95;
    *(uint64_t*)0x7fff001ff008 = v7860;

    // 0x140c8edab: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8048;

    // 0x140c8edb5: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8068;

    // 0x140c8edc9: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t500;
    *(uint8_t*)0x7fff001fedbe = t501;
    *(uint8_t*)0x7fff001fedbd = t502;
    *(uint8_t*)0x7fff001fedbc = t503;
    *(uint8_t*)0x7fff001fedbb = t504;
    *(uint8_t*)0x7fff001fedba = t505;
    *(uint8_t*)0x7fff001fedb9 = t506;
    *(uint64_t*)0x7fff001fedb8 = v8106;

    // 0x140c8ee24: or ecx, eax
    *(bytes<0>*)<sym> = t507;

    // 0x140c8ee26: cmp rbx, r14
    *(bytes<0>*)<sym> = t508;

    // 0x140c8ee29: adc edx, eax
    *(bytes<0>*)<sym> = t509;

    // 0x140c8ee2e: cmp rbx, r10
    *(bytes<0>*)<sym> = v8181;

    // 0x140c8ee31: sbb edx, ecx
    *(bytes<0>*)<sym> = t510;

    // 0x140c8ee48: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t511;
    *(uint8_t*)0x7fff001fedb6 = t512;
    *(uint8_t*)0x7fff001fedb5 = t513;
    *(uint8_t*)0x7fff001fedb4 = t514;
    *(uint8_t*)0x7fff001fedb3 = t515;
    *(uint8_t*)0x7fff001fedb2 = t516;
    *(uint8_t*)0x7fff001fedb1 = t517;
    *(uint64_t*)0x7fff001fedb0 = v8281;

    // 0x140c8eed5: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x88;
    *(uint8_t*)0x7fff001fee0e = 0x60;
    *(uint8_t*)0x7fff001fee0d = 0x1a;
    *(uint8_t*)0x7fff001fee0c = 0xb3;
    *(uint8_t*)0x7fff001fee0b = 0x7;
    *(uint8_t*)0x7fff001fee0a = 0x12;
    *(uint8_t*)0x7fff001fee09 = 0x95;
    *(uint64_t*)0x7fff001fee08 = v8447;

    // 0x140c8eefa: movzx eax, al
    *(bytes<0>*)<sym> = t518;
    *(bytes<0>*)<sym> = t519;

    // 0x140c8eefd: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t520;
    *(uint8_t*)0x7fff001fedfe = t521;
    *(uint8_t*)0x7fff001fedfd = t522;
    *(uint8_t*)0x7fff001fedfc = t523;
    *(uint8_t*)0x7fff001fedfb = t524;
    *(uint8_t*)0x7fff001fedfa = t525;
    *(uint8_t*)0x7fff001fedf9 = t526;
    *(uint64_t*)0x7fff001fedf8 = v8496;

    // 0x140c8f063: mov qword ptr [rbx], rax
    *(uint8_t*)0x7fff001fee47 = 0xe3;
    *(uint8_t*)0x7fff001fee46 = 0x71;
    *(uint8_t*)0x7fff001fee45 = 0xc7;
    *(uint8_t*)0x7fff001fee44 = 0xe2;
    *(uint8_t*)0x7fff001fee43 = 0x7a;
    *(uint8_t*)0x7fff001fee42 = 0x9f;
    *(uint8_t*)0x7fff001fee41 = 0x2a;
    *(uint64_t*)0x7fff001fee40 = v8840;

    // 0x140c8f066: mov qword ptr [rbx + 8], r15
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7979;

    // 0x140c8f06e: mov qword ptr [rbx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t527;
    *(uint8_t*)0x7fff001fee76 = t528;
    *(uint8_t*)0x7fff001fee75 = t529;
    *(uint8_t*)0x7fff001fee74 = t530;
    *(uint8_t*)0x7fff001fee73 = t531;
    *(uint8_t*)0x7fff001fee72 = t532;
    *(uint8_t*)0x7fff001fee71 = t533;
    *(uint64_t*)0x7fff001fee70 = v8864;

    // 0x140c8f072: mov qword ptr [rbx + 0xa8], r12
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8137;

    // 0x140c8f07d: mov qword ptr [rbx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t534;
    *(uint8_t*)0x7fff001fef2e = t535;
    *(uint8_t*)0x7fff001fef2d = t536;
    *(uint8_t*)0x7fff001fef2c = t537;
    *(uint8_t*)0x7fff001fef2b = t538;
    *(uint8_t*)0x7fff001fef2a = t539;
    *(uint8_t*)0x7fff001fef29 = t540;
    *(uint64_t*)0x7fff001fef28 = v8888;

    // 0x140c8f088: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x88;
    *(uint8_t*)0x7fff001fef36 = 0x60;
    *(uint8_t*)0x7fff001fef35 = 0x1a;
    *(uint8_t*)0x7fff001fef34 = 0xb3;
    *(uint8_t*)0x7fff001fef33 = 0x7;
    *(uint8_t*)0x7fff001fef32 = 0x12;
    *(uint8_t*)0x7fff001fef31 = 0x95;
    *(uint64_t*)0x7fff001fef30 = v8901;

    // 0x140c8f08f: mov qword ptr [rbx + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = t541;
    *(uint8_t*)0x7fff001fef3e = t542;
    *(uint8_t*)0x7fff001fef3d = t543;
    *(uint8_t*)0x7fff001fef3c = t544;
    *(uint8_t*)0x7fff001fef3b = t545;
    *(uint8_t*)0x7fff001fef3a = t546;
    *(uint8_t*)0x7fff001fef39 = t547;
    *(uint64_t*)0x7fff001fef38 = v8595;

    // 0x140c8f096: mov qword ptr [rbx + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t548;
    *(uint8_t*)0x7fff001fef46 = t549;
    *(uint8_t*)0x7fff001fef45 = t550;
    *(uint8_t*)0x7fff001fef44 = t551;
    *(uint8_t*)0x7fff001fef43 = t552;
    *(uint8_t*)0x7fff001fef42 = t553;
    *(uint8_t*)0x7fff001fef41 = t554;
    *(uint64_t*)0x7fff001fef40 = v8698;

    // 0x140c8f09d: mov qword ptr [rbx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t555;
    *(uint8_t*)0x7fff001fef66 = t556;
    *(uint8_t*)0x7fff001fef65 = t557;
    *(uint8_t*)0x7fff001fef64 = t558;
    *(uint8_t*)0x7fff001fef63 = t559;
    *(uint8_t*)0x7fff001fef62 = t560;
    *(uint8_t*)0x7fff001fef61 = t561;
    *(uint64_t*)0x7fff001fef60 = v8772;

    // 0x140c8f0ab: movzx ecx, al
    *(bytes<0>*)<sym> = t562;
    *(bytes<0>*)<sym> = t563;

    // 0x140c8f100: and edi, 0x1ae7ee31
    *(bytes<0>*)<sym> = t564;

    // 0x140c8f106: cmp rsi, qword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t565;

    // 0x140c8f114: adc ecx, 0
    *(bytes<0>*)<sym> = t566;

    // 0x140c8f11a: cmp rsi, rdx
    *(bytes<0>*)<sym> = t567;

    // 0x140c8f11d: sbb ecx, edi
    *(bytes<0>*)<sym> = t568;

    // 0x140c8f11f: add ecx, 0xd73f718
    *(bytes<0>*)<sym> = t569;

    // 0x140c8f18c: mov qword ptr [rbx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t570;
    *(uint8_t*)0x7fff001fef96 = t571;
    *(uint8_t*)0x7fff001fef95 = t572;
    *(uint8_t*)0x7fff001fef94 = t573;
    *(uint8_t*)0x7fff001fef93 = t574;
    *(uint8_t*)0x7fff001fef92 = t575;
    *(uint8_t*)0x7fff001fef91 = t576;
    *(uint64_t*)0x7fff001fef90 = v8988;

    // 0x140c8f19a: and r9d, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = t577;

    // 0x140c8f1a5: mov eax, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t441;

    // 0x140c8f229: mov qword ptr [rbx + 0x158], r11
    *(uint8_t*)0x7fff001fef9f = t578;
    *(uint8_t*)0x7fff001fef9e = t579;
    *(uint8_t*)0x7fff001fef9d = t580;
    *(uint8_t*)0x7fff001fef9c = t581;
    *(uint8_t*)0x7fff001fef9b = t582;
    *(uint8_t*)0x7fff001fef9a = t583;
    *(uint8_t*)0x7fff001fef99 = t584;
    *(uint64_t*)0x7fff001fef98 = v9192;

    // 0x140c8f230: mov qword ptr [rbx + 0x168], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9403;

    // 0x140c8f237: mov qword ptr [rbx + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9395;

    // 0x140c8f29a: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t585;
    *(uint8_t*)0x7fff001fefb6 = t586;
    *(uint8_t*)0x7fff001fefb5 = t587;
    *(uint8_t*)0x7fff001fefb4 = t588;
    *(uint8_t*)0x7fff001fefb3 = t589;
    *(uint8_t*)0x7fff001fefb2 = t590;
    *(uint8_t*)0x7fff001fefb1 = t591;
    *(uint64_t*)0x7fff001fefb0 = v9542;

    // 0x140c8f33b: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x92;
    *(uint8_t*)0x7fff001fefde = 0x4;
    *(uint8_t*)0x7fff001fefdd = 0x26;
    *(uint8_t*)0x7fff001fefdc = 0x8;
    *(uint8_t*)0x7fff001fefdb = 0x2;
    *(uint8_t*)0x7fff001fefda = 0xd7;
    *(uint8_t*)0x7fff001fefd9 = 0xf0;
    *(uint64_t*)0x7fff001fefd8 = v9707;

    // 0x140c8f360: mov qword ptr [rbx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xdd;
    *(uint8_t*)0x7fff001fefe6 = 0xf0;
    *(uint8_t*)0x7fff001fefe5 = 0x82;
    *(uint8_t*)0x7fff001fefe4 = 0xbf;
    *(uint8_t*)0x7fff001fefe3 = 0xcc;
    *(uint8_t*)0x7fff001fefe2 = 0x81;
    *(uint8_t*)0x7fff001fefe1 = 0xa4;
    *(uint64_t*)0x7fff001fefe0 = v9742;

    // 0x140c8f374: mov qword ptr [rbx + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xd3;
    *(uint8_t*)0x7fff001fefee = 0x87;
    *(uint8_t*)0x7fff001fefed = 0xb8;
    *(uint8_t*)0x7fff001fefec = 0xef;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x97;
    *(uint8_t*)0x7fff001fefe9 = 0x85;
    *(uint64_t*)0x7fff001fefe8 = v9763;

    // 0x140448eb4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x8e;
    *(uint64_t*)0x7fff001fee38 = 0x140448eb9;

    // 0x140448ec1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x8e;
    *(uint64_t*)0x7fff001feff8 = 0x140448ec5;

    // 0x88601ab30712a8f1: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = 0xd0;
```
