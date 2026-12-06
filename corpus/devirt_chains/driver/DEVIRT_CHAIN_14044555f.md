# Devirtualized pseudocode — chain driver_14044555f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044555f` |
| seed | `0xdbf9476c12c4adb4` |
| insns_emulated | `4000` |
| expected_insns | `1201` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25b2a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1163 |
| raw mem_writes | 6699 |
| stmts after lifting | 7862 |
| constant-only writes before fold | 6829 |
| constant-only writes after fold  | 6829 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 6126 |
| CSE duplicate RHS avoided | 14 |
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
   rip = 0x17d7a31d5cd25b2c
```

## CSE common sub-expressions

```
    t1 = (0x10 + v2792)
    t2 = (v2792 >> 0x29)
    t3 = (v2921 & v2930)
    t4 = zext<?>(v2947)
    t5 = (v2948 << 0x29)
    t6 = (v2956 | v2932)
    t7 = (v3211 - v2963)
    t8 = (v3225 - v3238)
    t9 = (v3545 + v3248)
   t10 = zext<?>(v4035)
   t11 = zext<?>(v4038)
   t12 = zext<?>(v4055)
   t13 = zext<?>(v4058)
   t14 = (v4066 >> 0x15)
   t15 = zext<?>(v4075)
   t16 = zext<?>(v4091)
   t17 = concat(0x0, ((v4115 == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v4123)
   t19 = (v4132 << 0x15)
   t20 = (v4059 | v4134)
   t21 = (v4148 >> 0x2a)
   t22 = zext<?>(v4157)
   t23 = zext<?>(v4173)
   t24 = concat(0x0, ((v4200 == 1) ? 0x1 : 0x0))
   t25 = zext<?>(v4204)
   t26 = zext<?>(v4212)
   t27 = zext<?>(v4221)
   t28 = (v4213 << 0x2a)
   t29 = (v4141 & v4236)
   t30 = (v4238 | v4229)
   t31 = (v4252 >> 0x3f)
   t32 = concat(extract<63:8>(v4229), ((v4277 == 1) ? 0x1 : 0x0))
   t33 = concat(0x0, (((v4115 == 1) ? 0x1 : 0x0) & ((v4277 == 1) ? 0x1 : 0x0)))
   t34 = concat(0x0, ((((v4115 == 1) ? 0x1 : 0x0) & ((v4277 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4254)))
   t35 = zext<?>(v4296)
   t36 = (v4297 << 0x3f)
   t37 = ((extract<0:0>((v4245 >> 0x3f)) == 0) ? v4245 : (v4245 & (v4245 - 0x8000000000000000)))
   t38 = (v4307 | v4299)
   t39 = concat(extract<63:8>(v4254), 0x1)
   t40 = (v3209 - v4309)
   t41 = (v4033 ^ v5017)
   t42 = (v5021 * v5017)
   t43 = (v5032 >> 0x3c)
   t44 = (v5041 >> 0x20)
   t45 = (v5043 >> (zext<64>(extract<7:0>(v5034)) & 0x3f))
   t46 = (v5059 ^ v5057)
   t47 = (v5063 * v5057)
   t48 = (v5074 >> 0x3c)
   t49 = (v5083 >> 0x20)
   t50 = (v5085 >> (zext<64>(extract<7:0>(v5076)) & 0x3f))
   t51 = (v5050 ^ v5028)
   t52 = (v5099 * v5017)
   t53 = (v5092 ^ v5070)
   t54 = (v5110 * v5057)
   t55 = (v5123 ^ v5121)
   t56 = (v5125 * v5121)
   t57 = (v5136 >> 0x3c)
   t58 = (v5145 >> 0x20)
   t59 = (v5147 >> (zext<64>(extract<7:0>(v5138)) & 0x3f))
   t60 = (v5154 ^ v5132)
   t61 = (v5161 * v5121)
   t62 = (v5168 ^ v5106)
   t63 = (v5181 ^ v5179)
   t64 = (v5183 * v5179)
   t65 = (v5194 >> 0x3c)
   t66 = (v5203 >> 0x20)
   t67 = (v5205 >> (zext<64>(extract<7:0>(v5196)) & 0x3f))
   t68 = (v5219 ^ v5172)
   t69 = (v5212 ^ v5190)
   t70 = (v5228 * v5179)
   t71 = (v5235 ^ v5106)
   t72 = (v5246 ^ v5239)
   t73 = (v5117 ^ v5106)
   t74 = (v5273 + v5255)
   t75 = (v5248 | v5221)
   t76 = concat(0x0, ((v5295 == 1) ? 0x1 : 0x0))
   t77 = (v5301 ^ v5299)
   t78 = (v5303 * v5299)
   t79 = (v5314 >> 0x3c)
   t80 = (v5323 >> 0x20)
   t81 = (v5325 >> (zext<64>(extract<7:0>(v5316)) & 0x3f))
   t82 = (v5332 ^ v5310)
   t83 = (v5339 * v5299)
   t84 = (v5346 ^ v5106)
   t85 = concat(0x0, ((v5372 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v5416)
   t87 = (v5275 * v5417)
   t88 = (v5479 - v5453)
   t89 = (v5446 - v5493)
   t90 = (v5509 + v5501)
   t91 = (v5914 - v5906)
   t92 = (v5924 + v5916)
   t93 = (v6020 - v6018)
   t94 = (v6047 - v5906)
   t95 = (v6073 + v6065)
   t96 = (v6523 - v5906)
   t97 = (v6557 + v6549)
   t98 = (v6018 + v3327)
   t99 = (v6583 + v6595)
  t100 = (v6816 * v3340)
  t101 = zext<?>(v6864)
  t102 = zext<?>(v6867)
  t103 = concat(0x0, (((~(v6902) & ~(v6906)) == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v6912)
  t105 = zext<?>(v6915)
  t106 = (v6916 << 0x15)
  t107 = (v6868 | v6926)
  t108 = zext<?>(v6942)
  t109 = concat(0x0, (((~(v6977) & ~(v6981)) == 1) ? 0x1 : 0x0))
  t110 = concat(0x0, ((v6997 == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v7001)
  t112 = zext<?>(v7004)
  t113 = zext<?>(v7012)
  t114 = zext<?>(v7020)
  t115 = zext<?>(v7029)
  t116 = (v7030 << 0x2a)
  t117 = (v6933 & v7047)
  t118 = (v7049 | v7040)
  t119 = zext<?>(v7072)
  t120 = zext<?>(v7082)
  t121 = concat(0x1fff, (((~(v7092) & ~(v7096)) == 1) ? 0x1 : 0x0))
  t122 = concat(0x0, (((v6997 == 1) ? 0x1 : 0x0) & (((~(v6902) & ~(v6906)) == 1) ? 0x1 : 0x0)))
  t123 = concat(0x0, ((((~(v6977) & ~(v6981)) == 1) ? 0x1 : 0x0) | (((v6997 == 1) ? 0x1 : 0x0) & (((~(v6902) & ~(v6906)) == 1) ? 0x1 : 0x0))))
  t124 = concat(0x0, ((v7119 == 1) ? 0x1 : 0x0))
  t125 = concat(0x0, (((v7119 == 1) ? 0x1 : 0x0) & ((((~(v6977) & ~(v6981)) == 1) ? 0x1 : 0x0) | (((v6997 == 1) ? 0x1 : 0x0) & (((~(v6902) & ~(v6906)) == 1) ? 0x1 : 0x0)))))
  t126 = concat(0x0, ((((v7119 == 1) ? 0x1 : 0x0) & ((((~(v6977) & ~(v6981)) == 1) ? 0x1 : 0x0) | (((v6997 == 1) ? 0x1 : 0x0) & (((~(v6902) & ~(v6906)) == 1) ? 0x1 : 0x0)))) | (((~(v7092) & ~(v7096)) == 1) ? 0x1 : 0x0)))
  t127 = concat(0x0, (((((v7119 == 1) ? 0x1 : 0x0) & ((((~(v6977) & ~(v6981)) == 1) ? 0x1 : 0x0) | (((v6997 == 1) ? 0x1 : 0x0) & (((~(v6902) & ~(v6906)) == 1) ? 0x1 : 0x0)))) | (((~(v7092) & ~(v7096)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7072)))
  t128 = zext<?>(v7145)
  t129 = (v7146 << 0x3f)
  t130 = ((extract<0:0>((v7056 >> 0x3f)) == 0) ? v7056 : (v7056 & (v7056 - 0x8000000000000000)))
  t131 = (v7156 | v7148)
  t132 = (v7276 - v7278)
  t133 = (v7300 - v7278)
  t134 = (v7323 + v7315)
  t135 = (v7569 * v7576)
  t136 = (v7745 * v7747)
  t137 = (v7755 * v7753)
  t138 = (v7757 + v7747)
  t139 = zext<?>(v7771)
  t140 = zext<?>(v7776)
  t141 = zext<?>(v7794)
  t142 = (v7795 << 0x15)
  t143 = (v7777 | v7805)
  t144 = zext<?>(v7819)
  t145 = zext<?>(v7839)
  t146 = (v7812 & v7865)
  t147 = zext<?>(v7874)
  t148 = (v7840 << 0x2a)
  t149 = (v7867 | v7882)
  t150 = concat(0x0, (((~(v7898) & ~(v7902)) == 1) ? 0x1 : 0x0))
  t151 = concat(0x0, ((((~(v7898) & ~(v7902)) == 1) ? 0x1 : 0x0) ^ v4269))
  t152 = zext<?>(v7977)
  t153 = (v7978 << 0x3f)
  t154 = ((extract<0:0>((v7889 >> 0x3f)) == 0) ? v7889 : (v7889 & (v7889 - 0x8000000000000000)))
  t155 = (v7988 | v7980)
  t156 = (v7997 * v7749)
  t157 = (v8005 * v7990)
  t158 = (v8011 - v7747)
  t159 = (v8013 + v8007)
  t160 = (v8051 - v7747)
  t161 = (v7158 + v8053)
  t162 = (v8053 + v7990)
  t163 = (v8129 * v8003)
  t164 = (v8131 + v8121)
  t165 = (v8254 * v8205)
  t166 = (v8516 - v8518)
  t167 = (v8540 - v8532)
  t168 = (v8550 + v8542)
  t169 = (v8572 - v8564)
  t170 = (v8594 - v8586)
  t171 = (v8604 + v8596)
  t172 = (v8618 - v8586)
  t173 = (v8636 + v8628)
  t174 = (v8586 + v3327)
  t175 = (v8662 + v8654)
  t176 = (v8699 * v8707)
  t177 = (v8713 + v8709)
  t178 = (v8735 + v8727)
  t179 = (v8749 + v8757)
  t180 = (v8759 + 0x6156b)
  t181 = (v8707 * v8773)
  t182 = (v8779 + v8773)
  t183 = (v8775 + v3392)
  t184 = (v8839 + v8831)
  t185 = (v8841 + v6605)
  t186 = (v9025 * v9023)
  t187 = (v9031 >> 0x20)
  t188 = (v9040 >> 0x3c)
  t189 = (v9033 >> (zext<64>(extract<7:0>(v9042)) & 0x3f))
  t190 = (v9049 ^ v9027)
  t191 = (v9058 * v9023)
  t192 = (v9065 ^ v9019)
  t193 = (v9090 * v9069)
  t194 = -(v9092)
  t195 = (v9108 * v9069)
  t196 = (v9114 ^ v9019)
  t197 = (v9116 ^ v9110)
  t198 = (v9130 * v9069)
  t199 = (v9136 - v9132)
  t200 = extract<63:56>(v2048)
  t201 = extract<55:48>(v2048)
  t202 = extract<47:40>(v2048)
  t203 = extract<39:32>(v2048)
  t204 = extract<31:24>(v2048)
  t205 = extract<23:16>(v2048)
  t206 = extract<15:8>(v2048)
  t207 = extract<63:56>(v2050)
  t208 = extract<55:48>(v2050)
  t209 = extract<47:40>(v2050)
  t210 = extract<39:32>(v2050)
  t211 = extract<31:24>(v2050)
  t212 = extract<23:16>(v2050)
  t213 = extract<15:8>(v2050)
  t214 = extract<63:56>(v2054)
  t215 = extract<55:48>(v2054)
  t216 = extract<47:40>(v2054)
  t217 = extract<39:32>(v2054)
  t218 = extract<31:24>(v2054)
  t219 = extract<23:16>(v2054)
  t220 = extract<15:8>(v2054)
  t221 = extract<63:56>(v2058)
  t222 = extract<55:48>(v2058)
  t223 = extract<47:40>(v2058)
  t224 = extract<39:32>(v2058)
  t225 = extract<31:24>(v2058)
  t226 = extract<23:16>(v2058)
  t227 = extract<15:8>(v2058)
  t228 = extract<63:56>(v2056)
  t229 = extract<55:48>(v2056)
  t230 = extract<47:40>(v2056)
  t231 = extract<39:32>(v2056)
  t232 = extract<31:24>(v2056)
  t233 = extract<23:16>(v2056)
  t234 = extract<15:8>(v2056)
  t235 = extract<63:56>(v2051)
  t236 = extract<55:48>(v2051)
  t237 = extract<47:40>(v2051)
  t238 = extract<39:32>(v2051)
  t239 = extract<31:24>(v2051)
  t240 = extract<23:16>(v2051)
  t241 = extract<15:8>(v2051)
  t242 = extract<63:56>(v2053)
  t243 = extract<55:48>(v2053)
  t244 = extract<47:40>(v2053)
  t245 = extract<39:32>(v2053)
  t246 = extract<31:24>(v2053)
  t247 = extract<23:16>(v2053)
  t248 = extract<15:8>(v2053)
  t249 = extract<63:56>(v2055)
  t250 = extract<55:48>(v2055)
  t251 = extract<47:40>(v2055)
  t252 = extract<39:32>(v2055)
  t253 = extract<31:24>(v2055)
  t254 = extract<23:16>(v2055)
  t255 = extract<15:8>(v2055)
  t256 = extract<63:56>(v2057)
  t257 = extract<55:48>(v2057)
  t258 = extract<47:40>(v2057)
  t259 = extract<39:32>(v2057)
  t260 = extract<31:24>(v2057)
  t261 = extract<23:16>(v2057)
  t262 = extract<15:8>(v2057)
  t263 = extract<63:56>(v2403)
  t264 = extract<55:48>(v2403)
  t265 = extract<47:40>(v2403)
  t266 = extract<39:32>(v2403)
  t267 = extract<31:24>(v2403)
  t268 = extract<23:16>(v2403)
  t269 = extract<15:8>(v2403)
  t270 = extract<63:56>(v2059)
  t271 = extract<55:48>(v2059)
  t272 = extract<47:40>(v2059)
  t273 = extract<39:32>(v2059)
  t274 = extract<31:24>(v2059)
  t275 = extract<23:16>(v2059)
  t276 = extract<15:8>(v2059)
  t277 = extract<63:56>(v2049)
  t278 = extract<55:48>(v2049)
  t279 = extract<47:40>(v2049)
  t280 = extract<39:32>(v2049)
  t281 = extract<31:24>(v2049)
  t282 = extract<23:16>(v2049)
  t283 = extract<15:8>(v2049)
  t284 = extract<63:56>(v2792)
  t285 = extract<55:48>(v2792)
  t286 = extract<47:40>(v2792)
  t287 = extract<39:32>(v2792)
  t288 = extract<31:24>(v2792)
  t289 = extract<23:16>(v2792)
  t290 = extract<15:8>(v2792)
  t291 = (v2932 - 0x10)
  t292 = (extract<31:0>(v2923) + zext<?>(v2941))
  t293 = extract<63:56>(v3225)
  t294 = extract<55:48>(v3225)
  t295 = extract<47:40>(v3225)
  t296 = extract<39:32>(v3225)
  t297 = extract<31:24>(v3225)
  t298 = extract<23:16>(v3225)
  t299 = extract<15:8>(v3225)
  t300 = extract<63:56>(v3340)
  t301 = extract<55:48>(v3340)
  t302 = extract<47:40>(v3340)
  t303 = extract<39:32>(v3340)
  t304 = extract<31:24>(v3340)
  t305 = extract<23:16>(v3340)
  t306 = extract<15:8>(v3340)
  t307 = extract<63:56>(v3353)
  t308 = extract<55:48>(v3353)
  t309 = extract<47:40>(v3353)
  t310 = extract<39:32>(v3353)
  t311 = extract<31:24>(v3353)
  t312 = extract<23:16>(v3353)
  t313 = extract<15:8>(v3353)
  t314 = extract<63:56>(v3394)
  t315 = extract<55:48>(v3394)
  t316 = extract<47:40>(v3394)
  t317 = extract<39:32>(v3394)
  t318 = extract<31:24>(v3394)
  t319 = extract<23:16>(v3394)
  t320 = extract<15:8>(v3394)
  t321 = extract<63:56>(v3407)
  t322 = extract<55:48>(v3407)
  t323 = extract<47:40>(v3407)
  t324 = extract<39:32>(v3407)
  t325 = extract<31:24>(v3407)
  t326 = extract<23:16>(v3407)
  t327 = extract<15:8>(v3407)
  t328 = extract<63:56>(v3420)
  t329 = extract<55:48>(v3420)
  t330 = extract<47:40>(v3420)
  t331 = extract<39:32>(v3420)
  t332 = extract<31:24>(v3420)
  t333 = extract<23:16>(v3420)
  t334 = extract<15:8>(v3420)
  t335 = extract<63:56>(v3459)
  t336 = extract<55:48>(v3459)
  t337 = extract<47:40>(v3459)
  t338 = extract<39:32>(v3459)
  t339 = extract<31:24>(v3459)
  t340 = extract<23:16>(v3459)
  t341 = extract<15:8>(v3459)
  t342 = extract<31:0>(v4033)
  t343 = (v4035 & 0x1fffff)
  t344 = extract<31:24>(v4038)
  t345 = extract<23:16>(v4038)
  t346 = extract<15:8>(v4038)
  t347 = extract<7:0>(v4038)
  t348 = extract<31:0>((v4033 + v4053))
  t349 = (v4055 & 0x1fffff)
  t350 = extract<31:0>(v4068)
  t351 = extract<63:56>(v4068)
  t352 = extract<55:48>(v4068)
  t353 = extract<47:40>(v4068)
  t354 = extract<39:32>(v4068)
  t355 = extract<31:24>(v4068)
  t356 = extract<23:16>(v4068)
  t357 = extract<15:8>(v4068)
  t358 = (v4075 & 0x1fffff)
  t359 = extract<31:24>(v4091)
  t360 = extract<23:16>(v4091)
  t361 = extract<15:8>(v4091)
  t362 = extract<7:0>(v4091)
  t363 = (v4058 - 0xc8)
  t364 = (extract<31:0>(v4078) + extract<31:0>(v4121))
  t365 = extract<31:0>(v4150)
  t366 = extract<63:56>(v4150)
  t367 = extract<55:48>(v4150)
  t368 = extract<47:40>(v4150)
  t369 = extract<39:32>(v4150)
  t370 = extract<31:24>(v4150)
  t371 = extract<23:16>(v4150)
  t372 = extract<15:8>(v4150)
  t373 = (v4157 & 0x1fffff)
  t374 = extract<31:24>(v4173)
  t375 = extract<23:16>(v4173)
  t376 = extract<15:8>(v4173)
  t377 = extract<7:0>(v4173)
  t378 = (v4123 & 0x1fffff)
  t379 = (extract<31:0>(v4202) & extract<31:0>(v4121))
  t380 = (v4204 + extract<31:0>(v4160))
  t381 = (v4123 | v4212)
  t382 = extract<63:56>(v4254)
  t383 = extract<55:48>(v4254)
  t384 = extract<47:40>(v4254)
  t385 = extract<39:32>(v4254)
  t386 = extract<31:24>(v4254)
  t387 = extract<23:16>(v4254)
  t388 = extract<15:8>(v4254)
  t389 = (v4221 & 0x1fffff)
  t390 = ((((v4115 == 1) ? 0x1 : 0x0) & ((v4277 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4254))
  t391 = zext<?>(v4295)
  t392 = extract<63:56>(v5255)
  t393 = extract<55:48>(v5255)
  t394 = extract<47:40>(v5255)
  t395 = extract<39:32>(v5255)
  t396 = extract<31:24>(v5255)
  t397 = extract<23:16>(v5255)
  t398 = extract<15:8>(v5255)
  t399 = (v5350 - v5357)
  t400 = (extract<31:0>(v5374) & extract<31:0>(v5297))
  t401 = extract<63:56>(v5417)
  t402 = extract<55:48>(v5417)
  t403 = extract<47:40>(v5417)
  t404 = extract<39:32>(v5417)
  t405 = extract<31:24>(v5416)
  t406 = extract<23:16>(v5416)
  t407 = extract<15:8>(v5416)
  t408 = extract<63:56>(v6605)
  t409 = extract<55:48>(v6605)
  t410 = extract<47:40>(v6605)
  t411 = extract<39:32>(v6605)
  t412 = extract<31:24>(v6605)
  t413 = extract<23:16>(v6605)
  t414 = extract<15:8>(v6605)
  t415 = extract<31:0>((v6806 + v6862))
  t416 = (v6864 & 0x1fffff)
  t417 = (0x731e1 - v6867)
  t418 = extract<31:0>((v6908 + v6910))
  t419 = (0xed184ce1 + v6912)
  t420 = (v6915 & 0x1fffff)
  t421 = (0x184ce1 - v6942)
  t422 = (v6912 & 0x1fffff)
  t423 = extract<31:0>(v6999)
  t424 = (v7001 & extract<31:0>(v6908))
  t425 = (v7004 | extract<31:0>(v6983))
  t426 = (v7012 + extract<31:0>(v4150))
  t427 = (0x2e6768 + v7020)
  t428 = (extract<31:0>(v7070) ^ 0x1)
  t429 = (v7029 & 0x1fffff)
  t430 = (0xe6768 - v7082)
  t431 = (v7020 & 0x1fffff)
  t432 = (((((v7119 == 1) ? 0x1 : 0x0) & ((((~(v6977) & ~(v6981)) == 1) ? 0x1 : 0x0) | (((v6997 == 1) ? 0x1 : 0x0) & (((~(v6902) & ~(v6906)) == 1) ? 0x1 : 0x0)))) | (((~(v7092) & ~(v7096)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7072))
  t433 = zext<?>(v7144)
  t434 = extract<63:56>(v7391)
  t435 = extract<55:48>(v7391)
  t436 = extract<47:40>(v7391)
  t437 = extract<39:32>(v7391)
  t438 = extract<31:24>(v7391)
  t439 = extract<23:16>(v7391)
  t440 = extract<15:8>(v7391)
  t441 = extract<31:0>((0x28 + v7769))
  t442 = (v7771 & 0x1fffff)
  t443 = (v7776 - v4038)
  t444 = (extract<31:0>(v7792) + zext<?>(v7786))
  t445 = (v7794 & 0x1fffff)
  t446 = (v7819 - v4091)
  t447 = (extract<31:0>(v7837) + zext<?>(v7831))
  t448 = (0x1fffff & v7839)
  t449 = (v4173 - v7874)
  t450 = extract<63:56>(v7906)
  t451 = extract<55:48>(v7906)
  t452 = extract<47:40>(v7906)
  t453 = extract<39:32>(v7906)
  t454 = extract<31:24>(v7906)
  t455 = extract<23:16>(v7906)
  t456 = extract<15:8>(v7906)
  t457 = extract<63:56>(v7932)
  t458 = extract<55:48>(v7932)
  t459 = extract<47:40>(v7932)
  t460 = extract<39:32>(v7932)
  t461 = extract<31:24>(v7932)
  t462 = extract<23:16>(v7932)
  t463 = extract<15:8>(v7932)
  t464 = ((((~(v7898) & ~(v7902)) == 1) ? 0x1 : 0x0) ^ v4269)
  t465 = zext<?>(v7976)
  t466 = extract<63:56>(v8182)
  t467 = extract<55:48>(v8182)
  t468 = extract<47:40>(v8182)
  t469 = extract<39:32>(v8182)
  t470 = extract<31:24>(v8182)
  t471 = extract<23:16>(v8182)
  t472 = extract<15:8>(v8182)
  t473 = extract<63:56>(v8215)
  t474 = extract<55:48>(v8215)
  t475 = extract<47:40>(v8215)
  t476 = extract<39:32>(v8215)
  t477 = extract<63:56>(v8265)
  t478 = extract<55:48>(v8265)
  t479 = extract<47:40>(v8265)
  t480 = extract<39:32>(v8265)
  t481 = extract<31:24>(v8265)
  t482 = extract<23:16>(v8265)
  t483 = extract<15:8>(v8265)
  t484 = extract<63:56>(v8678)
  t485 = extract<55:48>(v8678)
  t486 = extract<47:40>(v8678)
  t487 = extract<39:32>(v8678)
  t488 = extract<31:24>(v8678)
  t489 = extract<23:16>(v8678)
  t490 = extract<15:8>(v8678)
  t491 = extract<63:56>(v8897)
  t492 = extract<55:48>(v8897)
  t493 = extract<47:40>(v8897)
  t494 = extract<39:32>(v8897)
  t495 = extract<31:24>(v8897)
  t496 = extract<23:16>(v8897)
  t497 = extract<15:8>(v8897)
  t498 = extract<63:56>(v8905)
  t499 = extract<55:48>(v8905)
  t500 = extract<47:40>(v8905)
  t501 = extract<39:32>(v8905)
  t502 = extract<31:24>(v8905)
  t503 = extract<23:16>(v8905)
  t504 = extract<15:8>(v8905)
  t505 = extract<63:56>(v8937)
  t506 = extract<55:48>(v8937)
  t507 = extract<47:40>(v8937)
  t508 = extract<39:32>(v8937)
  t509 = extract<31:24>(v8937)
  t510 = extract<23:16>(v8937)
  t511 = extract<15:8>(v8937)
  t512 = extract<63:56>(v8935)
  t513 = extract<55:48>(v8935)
  t514 = extract<47:40>(v8935)
  t515 = extract<39:32>(v8935)
  t516 = extract<31:24>(v8935)
  t517 = extract<23:16>(v8935)
  t518 = extract<15:8>(v8935)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1415985e4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1416b9b8a: mov rbp, rsp
    rbp = v2770;

    // 0x1416b9b94: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x1416b9b99: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1416b9ba5: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1416b9bfb: mov rbx, rax
    rbx = v2895;

    // 0x1416b9c06: lea rcx, [r9 + 0x10]
    rcx = t1;

    // 0x1416b9c0a: shr r9, 0x29
    r9 = t2;

    // 0x1416b9c18: and rcx, rax
    rcx = t3;

    // 0x1416b9c1f: adc r9d, 0
    r9 = t4;

    // 0x1416b9c23: shl r9, 0x29
    r9 = t5;

    // 0x1416b9c27: or r9, rcx
    r9 = t6;

    // 0x1416b9c38: mov r8, rax
    r8 = v2970;

    // 0x1416b9c3b: xor r8, rdi
    r8 = v2972;

    // 0x1416b9c42: mov rcx, r8
    rcx = v2983;

    // 0x1416b9c49: mov rsi, r8
    rsi = v2983;

    // 0x1416b9c60: mov r11, rax
    r11 = v2970;

    // 0x1416b9c63: xor r11, r10
    r11 = v3019;

    // 0x1416b9c6a: mov rcx, r11
    rcx = v3030;

    // 0x1416b9c71: mov rdx, r11
    rdx = v3030;

    // 0x1416b9c89: mov r8, rdx
    r8 = v3070;

    // 0x1416b9c96: mov r10, rax
    r10 = v2970;

    // 0x1416b9c99: mov r13, rax
    r13 = v2970;

    // 0x1416b9ca0: xor r10, rdi
    r10 = v3083;

    // 0x1416b9ca7: mov rcx, r10
    rcx = v3107;

    // 0x1416b9cae: mov r11, r10
    r11 = v3107;

    // 0x1416b9cc5: mov rdx, rax
    rdx = v3138;

    // 0x1416b9cea: mov rcx, rax
    rcx = v3189;

    // 0x1416b9cfb: mov r14, rdi
    r14 = v3209;

    // 0x1416b9cfe: sub r14, r9
    r14 = t7;

    // 0x1416b9d05: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x1416b9d1b: sub r10, r11
    r10 = t8;

    // 0x1416b9d23: or rcx, rdx
    rcx = v3145;

    // 0x1416b9d29: mov rsi, r12
    rsi = v2673;

    // 0x1416b9d36: mov rdx, r13
    rdx = v3087;

    // 0x1416b9d39: xor rdx, r12
    rdx = v3274;

    // 0x1416b9d40: mov rcx, rdx
    rcx = v3285;

    // 0x1416b9d47: mov r13, rdx
    r13 = v3285;

    // 0x1416b9d51: mov rcx, rsi
    rcx = v3272;

    // 0x1416b9d5b: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x1416b9d65: mov rax, qword ptr [rsi + 8]
    rax = v2048;

    // 0x1416b9d6d: mov rax, qword ptr [rsi + 0x30]
    rax = v2050;

    // 0x1416b9d80: mov rax, qword ptr [rsi + 0xa8]
    rax = v2315;

    // 0x1416b9d8b: mov r15, qword ptr [rsi + 0xc0]
    r15 = v2390;

    // 0x1416b9d92: mov rsi, qword ptr [rsi + 0xe8]
    rsi = v2051;

    // 0x1416b9da0: mov rsi, qword ptr [rcx + 0xf8]
    rsi = v2053;

    // 0x1416b9dae: mov rsi, qword ptr [rcx + 0x100]
    rsi = v2055;

    // 0x1416b9dd8: mov rsi, qword ptr [rcx + 0x170]
    rsi = v2049;

    // 0x1416b9de6: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2794;

    // 0x1416b9e1a: imul r10, rcx
    r10 = v3240;

    // 0x1416b9e1e: add r10, r11
    r10 = t9;

    // 0x1416b9e21: mov r8, qword ptr [rbp - 0x58]
    r8 = v2865;

    // 0x1416b9e33: mov r11, qword ptr [rbp - 0x50]
    r11 = v2807;

    // 0x1416b9e83: mov rcx, rdi
    rcx = v3209;

    // 0x1416b9e89: mov rdx, rcx
    rdx = v3668;

    // 0x1416b9eaf: mov r14, qword ptr [rbp - 0x10]
    r14 = v2895;

    // 0x1416b9eba: sub rax, r10
    rax = v3727;

    // 0x1416b9ecd: add r9, r10
    r9 = v3753;

    // 0x1416b9ed4: add r9, rdx
    r9 = v3761;

    // 0x1416b9f12: mov rdx, rsi
    rdx = v3783;

    // 0x1416b9f2e: mov r12, rdx
    r12 = v3864;

    // 0x1416b9f35: or r14, r12
    r14 = v3820;

    // 0x1416b9f38: mov r12, rsi
    r12 = v3783;

    // 0x1416b9f63: or r14, r13
    r14 = v3937;

    // 0x1416b9f70: sub rbx, rcx
    rbx = v3962;

    // 0x1416b9f76: add r10, rcx
    r10 = v3978;

    // 0x1416b9f7c: mov rsi, r8
    rsi = v3557;

    // 0x1416b9f83: add r10, rbx
    r10 = v3986;

    // 0x1416b9fa1: mov r9, qword ptr [rbp - 0x60]
    r9 = v2792;

    // 0x1416b9fa5: mov ecx, r9d
    rcx = t10;

    // 0x1416b9fa8: and ecx, r8d
    rcx = t11;

    // 0x1416b9fb6: lea ecx, [r9 + rdx]
    rcx = t12;

    // 0x1416b9fba: and ecx, r8d
    rcx = t13;

    // 0x1416b9fbd: mov r10, r9
    r10 = v4033;

    // 0x1416b9fc0: shr r10, 0x15
    r10 = t14;

    // 0x1416b9fc4: mov eax, r10d
    rax = t15;

    // 0x1416b9fc7: mov rbx, r10
    rbx = v4068;

    // 0x1416b9fd1: and eax, r8d
    rax = t16;

    // 0x1416b9fdf: setb r10b
    r10 = t17;

    // 0x1416b9fe3: add ebx, r10d
    rbx = t18;

    // 0x1416b9fe6: mov rdx, rbx
    rdx = v4124;

    // 0x1416b9fe9: shl rdx, 0x15
    rdx = t19;

    // 0x1416b9fed: or rcx, rdx
    rcx = t20;

    // 0x1416b9ff0: mov rdx, r9
    rdx = v4033;

    // 0x1416b9ff3: shr rdx, 0x2a
    rdx = t21;

    // 0x1416b9ff7: mov eax, edx
    rax = t22;

    // 0x1416b9ff9: mov r15, rdx
    r15 = v4150;

    // 0x1416ba003: and eax, r8d
    rax = t23;

    // 0x1416ba011: sete dl
    rdx = t24;

    // 0x1416ba014: and edx, r10d
    rdx = t25;

    // 0x1416ba017: add edx, r15d
    rdx = t26;

    // 0x1416ba01a: or ebx, edx
    rbx = t27;

    // 0x1416ba01c: shl rdx, 0x2a
    rdx = t28;

    // 0x1416ba02a: and rcx, rax
    rcx = t29;

    // 0x1416ba02d: or rcx, rdx
    rcx = t30;

    // 0x1416ba030: mov rax, r9
    rax = v4033;

    // 0x1416ba033: shr rax, 0x3f
    rax = t31;

    // 0x1416ba044: sete dl
    rdx = t32;

    // 0x1416ba047: and r10b, dl
    r10 = t33;

    // 0x1416ba04a: xor r10b, al
    r10 = t34;

    // 0x1416ba04d: movzx edx, r10b
    rdx = t35;

    // 0x1416ba051: shl rdx, 0x3f
    rdx = t36;

    // 0x1416ba055: btr rcx, 0x3f
    rcx = t37;

    // 0x1416ba05a: or rcx, rdx
    rcx = t38;

    // 0x1416ba05d: mov al, byte ptr [rbp - 0x18]
    rax = t39;

    // 0x1416ba060: or al, sil
    rax = t39;

    // 0x1416ba063: sub rdi, rcx
    rdi = t40;

    // 0x1416ba069: imul rdi, rax
    rdi = v4325;

    // 0x1416ba085: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3379;

    // 0x1416ba089: mov rcx, rsi
    rcx = v4352;

    // 0x1416ba0a9: mov rdx, rbx
    rdx = v4339;

    // 0x1416ba0b3: mov rcx, rdx
    rcx = v4393;

    // 0x1416ba0ba: mov r10, rdx
    r10 = v4393;

    // 0x1416ba0d1: mov r13, rbx
    r13 = v4339;

    // 0x1416ba0db: mov rcx, r13
    rcx = v4440;

    // 0x1416ba0e2: mov rdi, r13
    rdi = v4440;

    // 0x1416ba104: mov r12, rbx
    r12 = v4339;

    // 0x1416ba112: mov rcx, r12
    rcx = v4513;

    // 0x1416ba119: mov r13, r12
    r13 = v4513;

    // 0x1416ba16f: mov rcx, rbx
    rcx = v4612;

    // 0x1416ba176: mov r13, rbx
    r13 = v4612;

    // 0x1416ba1b8: add r15, rax
    r15 = v4707;

    // 0x1416ba1be: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2895;

    // 0x1416ba1c6: sub rcx, r15
    rcx = v4723;

    // 0x1416ba1c9: add r15, r10
    r15 = v4685;

    // 0x1416ba1cc: mov r13, qword ptr [rbp - 0x58]
    r13 = v2865;

    // 0x1416ba1d4: add r15, rcx
    r15 = v4745;

    // 0x1416ba1f8: mov r12, r11
    r12 = v3565;

    // 0x1416ba20b: mov r10, qword ptr [rbp - 0x98]
    r10 = v4018;

    // 0x1416ba221: mov r15, rbx
    r15 = v4731;

    // 0x1416ba224: mov rdx, r10
    rdx = v4816;

    // 0x1416ba227: mov r14, r10
    r14 = v4816;

    // 0x1416ba237: mov r10, rdx
    r10 = v4862;

    // 0x1416ba23e: or rsi, r10
    rsi = v4822;

    // 0x1416ba241: mov r10, r14
    r10 = v4837;

    // 0x1416ba26f: add rax, rcx
    rax = v4935;

    // 0x1416ba286: add rcx, r11
    rcx = v4961;

    // 0x1416ba29a: add rdx, rcx
    rdx = v4986;

    // 0x1416ba2ae: mov r11, r9
    r11 = v4033;

    // 0x1416ba2b1: xor r9, rsi
    r9 = t41;

    // 0x1416ba2b4: imul r9, rsi
    r9 = t42;

    // 0x1416ba2b8: mov rcx, r9
    rcx = v5028;

    // 0x1416ba2bb: shr rcx, 0x3c
    rcx = t43;

    // 0x1416ba2bf: mov rax, r9
    rax = v5028;

    // 0x1416ba2c2: shr rax, 0x20
    rax = t44;

    // 0x1416ba2c6: shr rax, cl
    rax = t45;

    // 0x1416ba2d3: mov r10, r11
    r10 = v5019;

    // 0x1416ba2d6: mov rbx, r11
    rbx = v5019;

    // 0x1416ba2d9: xor r10, rdx
    r10 = t46;

    // 0x1416ba2dc: imul r10, rdx
    r10 = t47;

    // 0x1416ba2e0: mov rcx, r10
    rcx = v5070;

    // 0x1416ba2e3: shr rcx, 0x3c
    rcx = t48;

    // 0x1416ba2e7: mov r11, r10
    r11 = v5070;

    // 0x1416ba2ea: shr r11, 0x20
    r11 = t49;

    // 0x1416ba2ee: shr r11, cl
    r11 = t50;

    // 0x1416ba2f1: xor rax, r9
    rax = t51;

    // 0x1416ba2f4: imul rax, rsi
    rax = t52;

    // 0x1416ba2f8: xor r11, r10
    r11 = t53;

    // 0x1416ba2fb: imul r11, rdx
    r11 = t54;

    // 0x1416ba309: mov r9, rbx
    r9 = v5061;

    // 0x1416ba30c: xor r9, rdx
    r9 = t55;

    // 0x1416ba30f: imul r9, rdx
    r9 = t56;

    // 0x1416ba313: mov rcx, r9
    rcx = v5132;

    // 0x1416ba316: shr rcx, 0x3c
    rcx = t57;

    // 0x1416ba31a: mov rsi, r9
    rsi = v5132;

    // 0x1416ba31d: shr rsi, 0x20
    rsi = t58;

    // 0x1416ba321: shr rsi, cl
    rsi = t59;

    // 0x1416ba324: xor rsi, r9
    rsi = t60;

    // 0x1416ba327: imul rsi, rdx
    rsi = t61;

    // 0x1416ba32b: xor rsi, rax
    rsi = t62;

    // 0x1416ba338: mov r9, rbx
    r9 = v5061;

    // 0x1416ba33b: xor r9, rdx
    r9 = t63;

    // 0x1416ba33e: imul r9, rdx
    r9 = t64;

    // 0x1416ba342: mov rcx, r9
    rcx = v5190;

    // 0x1416ba345: shr rcx, 0x3c
    rcx = t65;

    // 0x1416ba349: mov r10, r9
    r10 = v5190;

    // 0x1416ba34c: shr r10, 0x20
    r10 = t66;

    // 0x1416ba350: shr r10, cl
    r10 = t67;

    // 0x1416ba35d: xor rcx, rsi
    rcx = t68;

    // 0x1416ba360: xor r10, r9
    r10 = t69;

    // 0x1416ba363: imul r10, rdx
    r10 = t70;

    // 0x1416ba367: xor r10, rax
    r10 = t71;

    // 0x1416ba374: xor rdx, r10
    rdx = t72;

    // 0x1416ba377: xor r11, rax
    r11 = t73;

    // 0x1416ba38b: add r9, r11
    r9 = t74;

    // 0x1416ba390: or rdx, rcx
    rdx = t75;

    // 0x1416ba393: sete sil
    rsi = t76;

    // 0x1416ba3a1: mov r10, rbx
    r10 = v5061;

    // 0x1416ba3a4: xor r10, rdx
    r10 = t77;

    // 0x1416ba3a7: imul r10, rdx
    r10 = t78;

    // 0x1416ba3ab: mov rcx, r10
    rcx = v5310;

    // 0x1416ba3ae: shr rcx, 0x3c
    rcx = t79;

    // 0x1416ba3b2: mov r11, r10
    r11 = v5310;

    // 0x1416ba3b5: shr r11, 0x20
    r11 = t80;

    // 0x1416ba3b9: shr r11, cl
    r11 = t81;

    // 0x1416ba3bc: xor r11, r10
    r11 = t82;

    // 0x1416ba3bf: imul r11, rdx
    r11 = t83;

    // 0x1416ba3c3: xor r11, rax
    r11 = t84;

    // 0x1416ba3d5: sete bl
    rbx = t85;

    // 0x1416ba3e2: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4339;

    // 0x1416ba3ed: mov rcx, rdx
    rcx = v5387;

    // 0x1416ba3f4: mov r10, rdx
    r10 = v5387;

    // 0x1416ba3fe: and ebx, esi
    rbx = t86;

    // 0x1416ba40e: imul r9, rbx
    r9 = t87;

    // 0x1416ba415: mov r13, r12
    r13 = v4796;

    // 0x1416ba429: sub rsi, r9
    rsi = t88;

    // 0x1416ba430: add rsi, r9
    rsi = v5453;

    // 0x1416ba433: sub r10, rsi
    r10 = t89;

    // 0x1416ba440: add rdi, r10
    rdi = t90;

    // 0x1416ba44d: mov rax, qword ptr [rbp - 0xa0]
    rax = v3366;

    // 0x1416ba454: mov r11, rax
    r11 = v5521;

    // 0x1416ba45e: mov rcx, r11
    rcx = v5532;

    // 0x1416ba465: mov r10, r11
    r10 = v5532;

    // 0x1416ba479: mov rbx, rax
    rbx = v5521;

    // 0x1416ba47c: mov r12, rax
    r12 = v5521;

    // 0x1416ba486: mov rcx, rbx
    rcx = v5574;

    // 0x1416ba48d: mov rax, rbx
    rax = v5574;

    // 0x1416ba4bf: mov r10, r12
    r10 = v5565;

    // 0x1416ba4c9: mov rcx, r10
    rcx = v5652;

    // 0x1416ba4d0: mov r11, r10
    r11 = v5652;

    // 0x1416ba4fb: mov r11, r12
    r11 = v5565;

    // 0x1416ba505: mov rcx, r11
    rcx = v5719;

    // 0x1416ba50c: mov rbx, r11
    rbx = v5719;

    // 0x1416ba530: mov rdx, r15
    rdx = v4833;

    // 0x1416ba54e: mov r8, rcx
    r8 = v5817;

    // 0x1416ba562: mov r9, r12
    r9 = v5565;

    // 0x1416ba56c: mov rcx, r9
    rcx = v5848;

    // 0x1416ba573: mov r10, r9
    r10 = v5848;

    // 0x1416ba58e: add rdi, rsi
    rdi = v5493;

    // 0x1416ba591: mov rax, r10
    rax = v5888;

    // 0x1416ba594: sub rax, rdi
    rax = t91;

    // 0x1416ba5a1: add rsi, rax
    rsi = t92;

    // 0x1416ba5ae: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2970;

    // 0x1416ba5b2: xor rdx, rax
    rdx = v5934;

    // 0x1416ba5b9: mov rcx, rdx
    rcx = v5945;

    // 0x1416ba5c0: mov r9, rdx
    r9 = v5945;

    // 0x1416ba5e3: mov r12, qword ptr [rbp - 0x58]
    r12 = v2865;

    // 0x1416ba5ea: lea r15, [rdi + rsi]
    r15 = v5906;

    // 0x1416ba5f8: sub rdx, r15
    rdx = t93;

    // 0x1416ba606: mov rax, r9
    rax = v5985;

    // 0x1416ba609: sub rax, rdi
    rax = t94;

    // 0x1416ba60c: sub rax, rsi
    rax = v6049;

    // 0x1416ba60f: sub rax, rdx
    rax = v6057;

    // 0x1416ba61c: add r13, rax
    r13 = t95;

    // 0x1416ba629: mov r9, r14
    r9 = v4837;

    // 0x1416ba62c: xor r9, r8
    r9 = v6083;

    // 0x1416ba633: mov rcx, r9
    rcx = v6094;

    // 0x1416ba63a: mov rax, r9
    rax = v6094;

    // 0x1416ba64e: mov r11, r14
    r11 = v4837;

    // 0x1416ba651: xor r11, r10
    r11 = v6123;

    // 0x1416ba658: mov rcx, r11
    rcx = v6134;

    // 0x1416ba65f: mov rbx, r11
    rbx = v6134;

    // 0x1416ba677: mov r11, r12
    r11 = v6009;

    // 0x1416ba67a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3527;

    // 0x1416ba6b1: mov r9, r14
    r9 = v4837;

    // 0x1416ba6b4: xor r9, r8
    r9 = v6246;

    // 0x1416ba6bb: mov rcx, r9
    rcx = v6257;

    // 0x1416ba6c2: mov r10, r9
    r10 = v6257;

    // 0x1416ba6fb: mov r10, r14
    r10 = v4837;

    // 0x1416ba6fe: xor r10, r9
    r10 = v6339;

    // 0x1416ba705: mov rcx, r10
    rcx = v6350;

    // 0x1416ba70c: mov r11, r10
    r11 = v6350;

    // 0x1416ba745: mov r10, r14
    r10 = v4837;

    // 0x1416ba748: xor r10, r9
    r10 = v6425;

    // 0x1416ba74f: mov rcx, r10
    rcx = v6436;

    // 0x1416ba756: mov r11, r10
    r11 = v6436;

    // 0x1416ba768: mov r8, rcx
    r8 = v6474;

    // 0x1416ba780: mov rax, r11
    rax = v6505;

    // 0x1416ba783: sub rax, rdi
    rax = t96;

    // 0x1416ba786: sub rax, rsi
    rax = v6525;

    // 0x1416ba789: sub rax, rdx
    rax = v6533;

    // 0x1416ba78c: sub rax, r13
    rax = v6541;

    // 0x1416ba799: add rcx, rax
    rcx = t97;

    // 0x1416ba79c: add r15, qword ptr [rbp - 0xd8]
    r15 = t98;

    // 0x1416ba7a3: add r15, rdx
    r15 = v6567;

    // 0x1416ba7a6: add r15, r13
    r15 = v6575;

    // 0x1416ba7b7: add r15, rax
    r15 = t99;

    // 0x1416ba7ba: add r15, rcx
    r15 = v6597;

    // 0x1416ba7c1: mov rax, qword ptr [rbp - 0x50]
    rax = v2807;

    // 0x1416ba7cd: mov rax, qword ptr [rbp - 0xb0]
    rax = v3783;

    // 0x1416ba7d7: mov r13, rax
    r13 = v6645;

    // 0x1416ba7fb: add r13, rax
    r13 = v6645;

    // 0x1416ba7fe: sub r8, rax
    r8 = v6660;

    // 0x1416ba80b: mov r9, qword ptr [rbp - 0x38]
    r9 = v4339;

    // 0x1416ba80f: mov rsi, r9
    rsi = v6688;

    // 0x1416ba819: mov rcx, rsi
    rcx = v6699;

    // 0x1416ba820: mov rdx, rsi
    rdx = v6699;

    // 0x1416ba83e: mov rcx, r9
    rcx = v6744;

    // 0x1416ba845: mov rdi, r9
    rdi = v6744;

    // 0x1416ba877: mov rax, r10
    rax = v6664;

    // 0x1416ba87d: imul rax, qword ptr [rbp - 0x48]
    rax = t100;

    // 0x1416ba882: add rax, r8
    rax = v6823;

    // 0x1416ba885: mov r14, rax
    r14 = v6827;

    // 0x1416ba888: mov r11, rax
    r11 = v6827;

    // 0x1416ba890: sub r8, r14
    r8 = v6678;

    // 0x1416ba89c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2792;

    // 0x1416ba8a0: lea r15d, [rcx + rdx]
    r15 = t101;

    // 0x1416ba8a4: and r15d, edi
    r15 = t102;

    // 0x1416ba8a7: mov rdx, rcx
    rdx = v6806;

    // 0x1416ba8b8: seta r9b
    r9 = t103;

    // 0x1416ba8bc: mov rax, qword ptr [rbp - 0xc8]
    rax = v4068;

    // 0x1416ba8c3: lea ebx, [r9 + rax]
    rbx = t104;

    // 0x1416ba8c7: add edx, ebx
    rdx = t105;

    // 0x1416ba8c9: mov eax, edx
    rax = t105;

    // 0x1416ba8cb: shl rdx, 0x15
    rdx = t106;

    // 0x1416ba8cf: or r15, rdx
    r15 = t107;

    // 0x1416ba8d7: and eax, edx
    rax = t108;

    // 0x1416ba8d9: mov rdi, rcx
    rdi = v6806;

    // 0x1416ba8ea: seta dl
    rdx = t109;

    // 0x1416ba8f5: sete al
    rax = t110;

    // 0x1416ba8f8: mov esi, eax
    rsi = t111;

    // 0x1416ba8fa: and esi, r9d
    rsi = t112;

    // 0x1416ba8fd: or esi, edx
    rsi = t113;

    // 0x1416ba8ff: add esi, dword ptr [rbp - 0xb8]
    rsi = t114;

    // 0x1416ba905: add edi, esi
    rdi = t115;

    // 0x1416ba907: mov ebx, edi
    rbx = t115;

    // 0x1416ba909: shl rdi, 0x2a
    rdi = t116;

    // 0x1416ba917: and r15, r12
    r15 = t117;

    // 0x1416ba91a: or r15, rdi
    r15 = t118;

    // 0x1416ba921: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4254;

    // 0x1416ba928: xor edi, ecx
    rdi = t119;

    // 0x1416ba92f: and ebx, ecx
    rbx = t120;

    // 0x1416ba934: seta cl
    rcx = t121;

    // 0x1416ba937: and al, r9b
    rax = t122;

    // 0x1416ba93a: or dl, al
    rdx = t123;

    // 0x1416ba942: sete al
    rax = t124;

    // 0x1416ba945: and al, dl
    rax = t125;

    // 0x1416ba947: or al, cl
    rax = t126;

    // 0x1416ba949: xor al, dil
    rax = t127;

    // 0x1416ba94c: movzx eax, al
    rax = t128;

    // 0x1416ba94f: shl rax, 0x3f
    rax = t129;

    // 0x1416ba953: btr r15, 0x3f
    r15 = t130;

    // 0x1416ba958: or r15, rax
    r15 = t131;

    // 0x1416ba95b: lea rax, [r8 + r15]
    rax = v7158;

    // 0x1416ba95f: add r8, qword ptr [rbp - 0x48]
    r8 = v3340;

    // 0x1416ba963: mov r9, qword ptr [rbp - 0x90]
    r9 = v5784;

    // 0x1416ba96e: add r14, rax
    r14 = v7177;

    // 0x1416ba971: sub r8, rax
    r8 = v7167;

    // 0x1416ba974: add r13, r14
    r13 = v7181;

    // 0x1416ba977: sub r11, r14
    r11 = v6837;

    // 0x1416ba97a: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v5817;

    // 0x1416ba981: or rbx, qword ptr [rbp - 0x30]
    rbx = v6030;

    // 0x1416ba985: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6189;

    // 0x1416ba989: or rdi, rbx
    rdi = v7215;

    // 0x1416ba990: add r13, r8
    r13 = v7231;

    // 0x1416ba993: sub r11, r8
    r11 = v7205;

    // 0x1416ba996: mov r10, qword ptr [rbp - 0x10]
    r10 = v6474;

    // 0x1416ba99e: add r11, r13
    r11 = v7235;

    // 0x1416ba9a5: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3353;

    // 0x1416ba9a9: mov r8, qword ptr [rbp - 0x110]
    r8 = v3407;

    // 0x1416ba9b0: sub rsi, r8
    rsi = t132;

    // 0x1416ba9b3: mov r13, qword ptr [rbp - 0x20]
    r13 = v5461;

    // 0x1416ba9b7: mov rax, r13
    rax = v7288;

    // 0x1416ba9c8: mov r12, qword ptr [rbp - 0x50]
    r12 = v2807;

    // 0x1416ba9cf: sub rcx, r8
    rcx = t133;

    // 0x1416ba9d2: sub rcx, rax
    rcx = v7307;

    // 0x1416ba9df: add rdx, rcx
    rdx = t134;

    // 0x1416ba9e2: lea rcx, [rax + r8]
    rcx = v7278;

    // 0x1416ba9e6: sub rsi, rax
    rsi = v7280;

    // 0x1416ba9ed: mov r11, r9
    r11 = v7175;

    // 0x1416ba9f0: add rcx, rdx
    rcx = v7333;

    // 0x1416ba9f3: mov rax, rsi
    rax = v7335;

    // 0x1416ba9f6: sub rax, rdx
    rax = v7357;

    // 0x1416ba9f9: mov rdx, rdi
    rdx = v7224;

    // 0x1416ba9fc: or rdx, r10
    rdx = v7251;

    // 0x1416baa07: add rax, rcx
    rax = v7349;

    // 0x1416baa0e: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3783;

    // 0x1416baa15: mov rax, r8
    rax = v7410;

    // 0x1416baa18: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3366;

    // 0x1416baa1f: or rax, r10
    rax = v7414;

    // 0x1416baa22: lea rcx, [r8 + r10]
    rcx = v7414;

    // 0x1416baa26: mov rdx, rcx
    rdx = v7423;

    // 0x1416baa2c: mov rsi, r8
    rsi = v7410;

    // 0x1416baa43: mov rax, r8
    rax = v7410;

    // 0x1416baa46: mov r14, r8
    r14 = v7410;

    // 0x1416baa66: or rax, rcx
    rax = v7496;

    // 0x1416baa69: mov rdx, rax
    rdx = v7526;

    // 0x1416baa6c: mov r8, qword ptr [rbp - 0x18]
    r8 = v5417;

    // 0x1416baa90: add rdx, rax
    rdx = v7526;

    // 0x1416baa93: sub rsi, rax
    rsi = v7543;

    // 0x1416baa99: mov rax, qword ptr [rbp - 0x118]
    rax = v3394;

    // 0x1416baaa0: imul rcx, rax
    rcx = t135;

    // 0x1416baaa4: add rcx, rsi
    rcx = v7578;

    // 0x1416baaa7: add rsi, rax
    rsi = v7576;

    // 0x1416baaaa: mov rax, rcx
    rax = v7582;

    // 0x1416baab1: or rdi, r11
    rdi = v7347;

    // 0x1416baab4: sub rsi, rax
    rsi = v7590;

    // 0x1416baabb: add rdx, rax
    rdx = v7600;

    // 0x1416baabe: sub rcx, rax
    rcx = v7582;

    // 0x1416baac1: add rdx, rsi
    rdx = v7619;

    // 0x1416baac4: sub rcx, rsi
    rcx = v7631;

    // 0x1416baac7: mov r9, qword ptr [rbp - 0x10]
    r9 = v6474;

    // 0x1416baacf: add rcx, rdx
    rcx = v7639;

    // 0x1416baad2: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3505;

    // 0x1416baad9: or rdi, qword ptr [rbp - 0x130]
    rdi = v3138;

    // 0x1416baae0: mov rax, qword ptr [rbp - 0x70]
    rax = v2794;

    // 0x1416baae4: sub rax, r14
    rax = v7678;

    // 0x1416baaf3: or rdi, qword ptr [rbp - 0x138]
    rdi = v3189;

    // 0x1416bab0e: add rdx, r14
    rdx = v7462;

    // 0x1416bab11: mov r11, r8
    r11 = v7535;

    // 0x1416bab14: mov r14, qword ptr [rbp - 0x128]
    r14 = v3420;

    // 0x1416bab1b: imul r11, r14
    r11 = t136;

    // 0x1416bab29: mov r9, r11
    r9 = v7749;

    // 0x1416bab2c: imul r9, rax
    r9 = t137;

    // 0x1416bab30: add r9, r14
    r9 = t138;

    // 0x1416bab33: mov rax, qword ptr [rbp - 0x60]
    rax = v2792;

    // 0x1416bab37: lea edi, [rax + 0x28]
    rdi = t139;

    // 0x1416bab40: and edi, r10d
    rdi = t140;

    // 0x1416bab49: mov rax, qword ptr [rbp - 0xc8]
    rax = v4068;

    // 0x1416bab50: adc eax, 0
    rax = t141;

    // 0x1416bab53: mov r8d, eax
    r8 = t141;

    // 0x1416bab56: shl rax, 0x15
    rax = t142;

    // 0x1416bab5a: or rdi, rax
    rdi = t143;

    // 0x1416bab5d: and r8d, r10d
    r8 = t144;

    // 0x1416bab6c: mov rax, qword ptr [rbp - 0xb8]
    rax = v4150;

    // 0x1416bab73: adc eax, 0
    rax = t145;

    // 0x1416bab80: mov r13, qword ptr [rbp - 0x100]
    r13 = v4759;

    // 0x1416bab87: mov r10, qword ptr [rbp - 0xf8]
    r10 = v4998;

    // 0x1416bab9c: and rdi, r8
    rdi = t146;

    // 0x1416bab9f: and esi, eax
    rsi = t147;

    // 0x1416baba1: shl rax, 0x2a
    rax = t148;

    // 0x1416baba5: or rdi, rax
    rdi = t149;

    // 0x1416babab: mov r8, qword ptr [rbp - 0x140]
    r8 = v3272;

    // 0x1416babb2: mov rax, qword ptr [rbp - 0x40]
    rax = v6605;

    // 0x1416babb9: mov rax, qword ptr [rbp - 0x38]
    rax = v7257;

    // 0x1416babc1: mov rax, qword ptr [rbp - 0x68]
    rax = v7391;

    // 0x1416babd0: seta cl
    rcx = t150;

    // 0x1416babda: xor cl, byte ptr [rbp - 0xc0]
    rcx = t151;

    // 0x1416babe0: movzx ecx, cl
    rcx = t152;

    // 0x1416babe3: shl rcx, 0x3f
    rcx = t153;

    // 0x1416babe7: btr rdi, 0x3f
    rdi = t154;

    // 0x1416babec: or rdi, rcx
    rdi = t155;

    // 0x1416babf9: imul rcx, r11
    rcx = t156;

    // 0x1416bac0b: imul rdx, rdi
    rdx = t157;

    // 0x1416bac0f: mov rsi, rcx
    rsi = v7999;

    // 0x1416bac12: sub rsi, r14
    rsi = t158;

    // 0x1416bac15: add rsi, rdx
    rsi = t159;

    // 0x1416bac18: mov r10, qword ptr [rbp - 0x20]
    r10 = v5461;

    // 0x1416bac20: add r9, rsi
    r9 = v7761;

    // 0x1416bac23: sub rcx, rsi
    rcx = v7999;

    // 0x1416bac26: mov rdx, rcx
    rdx = v8043;

    // 0x1416bac29: sub rdx, r14
    rdx = t160;

    // 0x1416bac2c: add r15, rdx
    r15 = t161;

    // 0x1416bac2f: add rdx, rdi
    rdx = t162;

    // 0x1416bac32: mov r11, qword ptr [rbp - 0x90]
    r11 = v5784;

    // 0x1416bac3d: add r9, r15
    r9 = v8035;

    // 0x1416bac40: sub rdx, r15
    rdx = v8069;

    // 0x1416bac43: sub rcx, r15
    rcx = v8043;

    // 0x1416bac46: mov r13, qword ptr [rbp - 0xa8]
    r13 = v5817;

    // 0x1416bac51: add r9, rdx
    r9 = v8083;

    // 0x1416bac54: sub rcx, rdx
    rcx = v8099;

    // 0x1416bac57: mov rdx, r14
    rdx = v7747;

    // 0x1416bac5a: imul rdx, rax
    rdx = t163;

    // 0x1416bac5e: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6189;

    // 0x1416bac62: mov r14, rdi
    r14 = v8135;

    // 0x1416bac65: mov r15, qword ptr [rbp - 0x30]
    r15 = v6030;

    // 0x1416bac69: or r14, r15
    r14 = v8139;

    // 0x1416bac6c: add rdx, rcx
    rdx = t164;

    // 0x1416bac73: add r9, rcx
    r9 = v8113;

    // 0x1416bac76: sub rdx, rcx
    rdx = v8148;

    // 0x1416bac79: mov rax, qword ptr [rbp - 0x10]
    rax = v6474;

    // 0x1416bac81: add rdx, r9
    rdx = v8160;

    // 0x1416bac8b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2794;

    // 0x1416bac8f: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3225;

    // 0x1416bac96: sub rdx, rcx
    rdx = v8203;

    // 0x1416bac99: mov r9, qword ptr [rbp - 0x18]
    r9 = v5417;

    // 0x1416bac9d: or r9, r10
    r9 = v8213;

    // 0x1416baca4: or rbx, r9
    rbx = v8215;

    // 0x1416baca7: or rbx, rdi
    rbx = v8233;

    // 0x1416bacaa: or rbx, r11
    rbx = v8240;

    // 0x1416bacad: or rbx, rax
    rbx = v8247;

    // 0x1416bacb0: imul rbx, rdx
    rbx = t165;

    // 0x1416bacb4: add rbx, rcx
    rbx = v8261;

    // 0x1416bacbe: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3446;

    // 0x1416bacd6: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3433;

    // 0x1416bacf0: mov rdi, rsi
    rdi = v8316;

    // 0x1416bad06: or rsi, rcx
    rsi = v8351;

    // 0x1416bad09: imul rdi, rsi
    rdi = v8324;

    // 0x1416bad0d: imul rsi, rdx
    rsi = v8308;

    // 0x1416bad3b: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3459;

    // 0x1416bad42: mov r9, qword ptr [rbp - 0x98]
    r9 = v4018;

    // 0x1416bad49: sub rsi, r9
    rsi = v8415;

    // 0x1416bad4c: mov rdx, rsi
    rdx = v8419;

    // 0x1416bad4f: mov rdi, rsi
    rdi = v8419;

    // 0x1416bad56: sub rcx, r9
    rcx = v8408;

    // 0x1416bad59: sub rcx, rdx
    rcx = v8435;

    // 0x1416bad6d: sub rdi, rdx
    rdi = v8429;

    // 0x1416bad74: add rcx, rsi
    rcx = v8471;

    // 0x1416bad77: mov rdx, rdi
    rdx = v8463;

    // 0x1416bad7a: sub rdx, rsi
    rdx = v8483;

    // 0x1416bad82: add rdx, rcx
    rdx = v8475;

    // 0x1416bad96: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5255;

    // 0x1416bad9d: sub rcx, rdx
    rcx = t166;

    // 0x1416bada4: add rcx, rdx
    rcx = v8518;

    // 0x1416bada7: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5888;

    // 0x1416badae: sub rsi, rcx
    rsi = t167;

    // 0x1416badbb: add rdx, rsi
    rdx = t168;

    // 0x1416badc2: add rdx, rcx
    rdx = v8532;

    // 0x1416badcf: sub rcx, rdx
    rcx = t169;

    // 0x1416badd6: add rcx, rdx
    rcx = v8564;

    // 0x1416badd9: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5985;

    // 0x1416bade0: sub rsi, rcx
    rsi = t170;

    // 0x1416baded: add rdx, rsi
    rdx = t171;

    // 0x1416badf5: mov rax, qword ptr [rbp - 0xe0]
    rax = v6505;

    // 0x1416badfc: sub rax, rcx
    rax = t172;

    // 0x1416badff: sub rax, rdx
    rax = v8620;

    // 0x1416bae0c: add rsi, rax
    rsi = t173;

    // 0x1416bae0f: add rcx, qword ptr [rbp - 0xd8]
    rcx = t174;

    // 0x1416bae16: add rcx, rdx
    rcx = v8646;

    // 0x1416bae23: add rdx, rcx
    rdx = t175;

    // 0x1416bae26: mov r10, qword ptr [rbp - 0x10]
    r10 = v6474;

    // 0x1416bae2e: add rdx, rsi
    rdx = v8664;

    // 0x1416bae49: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8215;

    // 0x1416bae4d: imul r9, rdi
    r9 = t176;

    // 0x1416bae5b: add rcx, r9
    rcx = t177;

    // 0x1416bae62: sub r9, rcx
    r9 = v8709;

    // 0x1416bae6f: add rdx, r9
    rdx = t178;

    // 0x1416bae76: sub r9, rdx
    r9 = v8727;

    // 0x1416bae83: lea rsi, [r9 + rax]
    rsi = t179;

    // 0x1416bae87: add rsi, 0x6156b
    rsi = t180;

    // 0x1416bae9c: imul rdi, rax
    rdi = t181;

    // 0x1416baea0: sub r9, rsi
    r9 = v8749;

    // 0x1416baea3: add r9, rax
    r9 = t182;

    // 0x1416baeaa: add rdi, qword ptr [rbp - 0xd0]
    rdi = t183;

    // 0x1416baeb1: add rdi, rcx
    rdi = v8799;

    // 0x1416baeb4: add rdi, rdx
    rdi = v8807;

    // 0x1416baeb7: add rdi, rsi
    rdi = v8815;

    // 0x1416baeba: add rdi, r9
    rdi = v8823;

    // 0x1416baec7: add rax, rdi
    rax = t184;

    // 0x1416baeca: add rax, qword ptr [rbp - 0x40]
    rax = t185;

    // 0x1416baece: mov r12, r8
    r12 = v7904;

    // 0x1416baed8: pop rbp
    rbp = v2057;

    // 0x1403b11bd: mov rsp, r12
    rsp = v8857;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7919;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7932;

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
    r9 = v7661;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7737;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8182;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8265;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8497;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8891;

    // 0x14014ff7b: mov rax, rcx
    rax = v8885;

    // 0x14014ff88: mov r10, rsi
    r10 = v9019;

    // 0x14014ff8b: imul r10, r8
    r10 = t186;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9027;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t187;

    // 0x14014ff96: mov rcx, r10
    rcx = v9027;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t188;

    // 0x14014ff9d: shr rbx, cl
    rbx = t189;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8941;

    // 0x14014ffa3: xor rbx, r10
    rbx = t190;

    // 0x14014ffa6: imul rbx, r8
    rbx = t191;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t192;

    // 0x14014ffb1: or rax, r9
    rax = v8915;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t193;

    // 0x14014ffc9: neg rcx
    rcx = t194;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t195;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t196;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t197;

    // 0x14014fff8: imul rdx, rbx
    rdx = t198;

    // 0x140150003: sub r9, rdx
    r9 = t199;

    // 0x140150006: mov rdx, rax
    rdx = v9083;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t200;
    *(uint8_t*)0x7fff001fee4e = t201;
    *(uint8_t*)0x7fff001fee4d = t202;
    *(uint8_t*)0x7fff001fee4c = t203;
    *(uint8_t*)0x7fff001fee4b = t204;
    *(uint8_t*)0x7fff001fee4a = t205;
    *(uint8_t*)0x7fff001fee49 = t206;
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
    *(uint8_t*)0x7fff001fee77 = t207;
    *(uint8_t*)0x7fff001fee76 = t208;
    *(uint8_t*)0x7fff001fee75 = t209;
    *(uint8_t*)0x7fff001fee74 = t210;
    *(uint8_t*)0x7fff001fee73 = t211;
    *(uint8_t*)0x7fff001fee72 = t212;
    *(uint8_t*)0x7fff001fee71 = t213;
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
    *(uint8_t*)0x7fff001fee97 = t214;
    *(uint8_t*)0x7fff001fee96 = t215;
    *(uint8_t*)0x7fff001fee95 = t216;
    *(uint8_t*)0x7fff001fee94 = t217;
    *(uint8_t*)0x7fff001fee93 = t218;
    *(uint8_t*)0x7fff001fee92 = t219;
    *(uint8_t*)0x7fff001fee91 = t220;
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
    *(uint8_t*)0x7fff001feecf = t221;
    *(uint8_t*)0x7fff001feece = t222;
    *(uint8_t*)0x7fff001feecd = t223;
    *(uint8_t*)0x7fff001feecc = t224;
    *(uint8_t*)0x7fff001feecb = t225;
    *(uint8_t*)0x7fff001feeca = t226;
    *(uint8_t*)0x7fff001feec9 = t227;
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
    *(uint8_t*)0x7fff001fee27 = t228;
    *(uint8_t*)0x7fff001fee26 = t229;
    *(uint8_t*)0x7fff001fee25 = t230;
    *(uint8_t*)0x7fff001fee24 = t231;
    *(uint8_t*)0x7fff001fee23 = t232;
    *(uint8_t*)0x7fff001fee22 = t233;
    *(uint8_t*)0x7fff001fee21 = t234;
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
    *(uint8_t*)0x7fff001fef2f = t235;
    *(uint8_t*)0x7fff001fef2e = t236;
    *(uint8_t*)0x7fff001fef2d = t237;
    *(uint8_t*)0x7fff001fef2c = t238;
    *(uint8_t*)0x7fff001fef2b = t239;
    *(uint8_t*)0x7fff001fef2a = t240;
    *(uint8_t*)0x7fff001fef29 = t241;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t242;
    *(uint8_t*)0x7fff001fef3e = t243;
    *(uint8_t*)0x7fff001fef3d = t244;
    *(uint8_t*)0x7fff001fef3c = t245;
    *(uint8_t*)0x7fff001fef3b = t246;
    *(uint8_t*)0x7fff001fef3a = t247;
    *(uint8_t*)0x7fff001fef39 = t248;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t249;
    *(uint8_t*)0x7fff001fef46 = t250;
    *(uint8_t*)0x7fff001fef45 = t251;
    *(uint8_t*)0x7fff001fef44 = t252;
    *(uint8_t*)0x7fff001fef43 = t253;
    *(uint8_t*)0x7fff001fef42 = t254;
    *(uint8_t*)0x7fff001fef41 = t255;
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
    *(uint8_t*)0x7fff001fef67 = t256;
    *(uint8_t*)0x7fff001fef66 = t257;
    *(uint8_t*)0x7fff001fef65 = t258;
    *(uint8_t*)0x7fff001fef64 = t259;
    *(uint8_t*)0x7fff001fef63 = t260;
    *(uint8_t*)0x7fff001fef62 = t261;
    *(uint8_t*)0x7fff001fef61 = t262;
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
    *(uint8_t*)0x7fff001fef97 = t263;
    *(uint8_t*)0x7fff001fef96 = t264;
    *(uint8_t*)0x7fff001fef95 = t265;
    *(uint8_t*)0x7fff001fef94 = t266;
    *(uint8_t*)0x7fff001fef93 = t267;
    *(uint8_t*)0x7fff001fef92 = t268;
    *(uint8_t*)0x7fff001fef91 = t269;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t270;
    *(uint8_t*)0x7fff001fef9e = t271;
    *(uint8_t*)0x7fff001fef9d = t272;
    *(uint8_t*)0x7fff001fef9c = t273;
    *(uint8_t*)0x7fff001fef9b = t274;
    *(uint8_t*)0x7fff001fef9a = t275;
    *(uint8_t*)0x7fff001fef99 = t276;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t277;
    *(uint8_t*)0x7fff001fefb6 = t278;
    *(uint8_t*)0x7fff001fefb5 = t279;
    *(uint8_t*)0x7fff001fefb4 = t280;
    *(uint8_t*)0x7fff001fefb3 = t281;
    *(uint8_t*)0x7fff001fefb2 = t282;
    *(uint8_t*)0x7fff001fefb1 = t283;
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

    // 0x140445576: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1415985f5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141598606: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1416b9b89: push rbp
    *(uint8_t*)0x7fff001fee37 = t256;
    *(uint8_t*)0x7fff001fee36 = t257;
    *(uint8_t*)0x7fff001fee35 = t258;
    *(uint8_t*)0x7fff001fee34 = t259;
    *(uint8_t*)0x7fff001fee33 = t260;
    *(uint8_t*)0x7fff001fee32 = t261;
    *(uint8_t*)0x7fff001fee31 = t262;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1416b9ba1: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x1416b9bad: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x45;
    *(uint8_t*)0x7fff001fede6 = 0x5b;
    *(uint8_t*)0x7fff001fede5 = 0xbf;
    *(uint8_t*)0x7fff001fede4 = 0x70;
    *(uint8_t*)0x7fff001fede3 = 0xde;
    *(uint8_t*)0x7fff001fede2 = 0xcd;
    *(uint8_t*)0x7fff001fede1 = 0xc5;
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x1416b9bbb: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xa6d2a50015b0e981;

    // 0x1416b9bbe: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1416b9bcc: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe66ff5c8783c606d;

    // 0x1416b9bdf: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xa6d2a50015b0e982;

    // 0x1416b9be5: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2865;

    // 0x1416b9bf5: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xe66ff5c8783c606e;

    // 0x1416b9bfe: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2895;

    // 0x1416b9c02: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t284;
    *(uint8_t*)0x7fff001fedd6 = t285;
    *(uint8_t*)0x7fff001fedd5 = t286;
    *(uint8_t*)0x7fff001fedd4 = t287;
    *(uint8_t*)0x7fff001fedd3 = t288;
    *(uint8_t*)0x7fff001fedd2 = t289;
    *(uint8_t*)0x7fff001fedd1 = t290;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x1416b9c1b: cmp rcx, 0x10
    *(bytes<0>*)<sym> = t291;

    // 0x1416b9c1f: adc r9d, 0
    *(bytes<0>*)<sym> = t292;

    // 0x1416b9c9c: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2970;

    // 0x1416b9cc8: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3138;

    // 0x1416b9cd9: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3081;

    // 0x1416b9ced: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3189;

    // 0x1416b9d0d: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = t293;
    *(uint8_t*)0x7fff001fecc6 = t294;
    *(uint8_t*)0x7fff001fecc5 = t295;
    *(uint8_t*)0x7fff001fecc4 = t296;
    *(uint8_t*)0x7fff001fecc3 = t297;
    *(uint8_t*)0x7fff001fecc2 = t298;
    *(uint8_t*)0x7fff001fecc1 = t299;
    *(uint64_t*)0x7fff001fecc0 = v3225;

    // 0x1416b9d54: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v3272;

    // 0x1416b9d5e: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xeb;
    *(uint8_t*)0x7fff001fed5e = 0xa4;
    *(uint8_t*)0x7fff001fed5d = 0x4e;
    *(uint8_t*)0x7fff001fed5c = 0x7e;
    *(uint8_t*)0x7fff001fed5b = 0xc8;
    *(uint8_t*)0x7fff001fed5a = 0x95;
    *(uint8_t*)0x7fff001fed59 = 0xf;
    *(uint64_t*)0x7fff001fed58 = v3327;

    // 0x1416b9d69: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t300;
    *(uint8_t*)0x7fff001fedee = t301;
    *(uint8_t*)0x7fff001feded = t302;
    *(uint8_t*)0x7fff001fedec = t303;
    *(uint8_t*)0x7fff001fedeb = t304;
    *(uint8_t*)0x7fff001fedea = t305;
    *(uint8_t*)0x7fff001fede9 = t306;
    *(uint64_t*)0x7fff001fede8 = v3340;

    // 0x1416b9d71: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t307;
    *(uint8_t*)0x7fff001fedce = t308;
    *(uint8_t*)0x7fff001fedcd = t309;
    *(uint8_t*)0x7fff001fedcc = t310;
    *(uint8_t*)0x7fff001fedcb = t311;
    *(uint8_t*)0x7fff001fedca = t312;
    *(uint8_t*)0x7fff001fedc9 = t313;
    *(uint64_t*)0x7fff001fedc8 = v3353;

    // 0x1416b9d79: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v3366;

    // 0x1416b9d87: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3379;

    // 0x1416b9d99: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t314;
    *(uint8_t*)0x7fff001fed1e = t315;
    *(uint8_t*)0x7fff001fed1d = t316;
    *(uint8_t*)0x7fff001fed1c = t317;
    *(uint8_t*)0x7fff001fed1b = t318;
    *(uint8_t*)0x7fff001fed1a = t319;
    *(uint8_t*)0x7fff001fed19 = t320;
    *(uint64_t*)0x7fff001fed18 = v3394;

    // 0x1416b9da7: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t321;
    *(uint8_t*)0x7fff001fed26 = t322;
    *(uint8_t*)0x7fff001fed25 = t323;
    *(uint8_t*)0x7fff001fed24 = t324;
    *(uint8_t*)0x7fff001fed23 = t325;
    *(uint8_t*)0x7fff001fed22 = t326;
    *(uint8_t*)0x7fff001fed21 = t327;
    *(uint64_t*)0x7fff001fed20 = v3407;

    // 0x1416b9db5: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t328;
    *(uint8_t*)0x7fff001fed0e = t329;
    *(uint8_t*)0x7fff001fed0d = t330;
    *(uint8_t*)0x7fff001fed0c = t331;
    *(uint8_t*)0x7fff001fed0b = t332;
    *(uint8_t*)0x7fff001fed0a = t333;
    *(uint8_t*)0x7fff001fed09 = t334;
    *(uint64_t*)0x7fff001fed08 = v3420;

    // 0x1416b9dc3: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3433;

    // 0x1416b9dd1: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3446;

    // 0x1416b9ddf: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t335;
    *(uint8_t*)0x7fff001fecbe = t336;
    *(uint8_t*)0x7fff001fecbd = t337;
    *(uint8_t*)0x7fff001fecbc = t338;
    *(uint8_t*)0x7fff001fecbb = t339;
    *(uint8_t*)0x7fff001fecba = t340;
    *(uint8_t*)0x7fff001fecb9 = t341;
    *(uint64_t*)0x7fff001fecb8 = v3459;

    // 0x1416b9dea: mov qword ptr [r14 + r9], rcx
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v3472;

    // 0x1416b9e05: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3505;

    // 0x1416b9e16: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3527;

    // 0x1416b9e3a: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0xd1;
    *(uint8_t*)0x7fff001fecee = 0x74;
    *(uint8_t*)0x7fff001feced = 0xa3;
    *(uint8_t*)0x7fff001fecec = 0xaf;
    *(uint8_t*)0x7fff001feceb = 0x4;
    *(uint8_t*)0x7fff001fecea = 0xee;
    *(uint8_t*)0x7fff001fece9 = 0xa7;
    *(uint64_t*)0x7fff001fece8 = v3567;

    // 0x1416b9e50: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0xa5;
    *(uint8_t*)0x7fff001fece6 = 0xf9;
    *(uint8_t*)0x7fff001fece5 = 0x94;
    *(uint8_t*)0x7fff001fece4 = 0xcb;
    *(uint8_t*)0x7fff001fece3 = 0xf7;
    *(uint8_t*)0x7fff001fece2 = 0x19;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3594;

    // 0x1416b9e5b: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3613;

    // 0x1416b9e70: movdqu xmmword ptr [r10 + rdi], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint8_t*)0x7fff001fec97 = 0xa5;
    *(uint8_t*)0x7fff001fec96 = 0xf9;
    *(uint8_t*)0x7fff001fec95 = 0x94;
    *(uint8_t*)0x7fff001fec94 = 0xcb;
    *(uint8_t*)0x7fff001fec93 = 0xf7;
    *(uint8_t*)0x7fff001fec92 = 0x19;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint128_t*)0x7fff001fec90 = 0xa5f994cbf7190070;

    // 0x1416b9f15: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3783;

    // 0x1416b9f23: cmp r14d, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416b9f42: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416b9f66: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v3392;

    // 0x1416b9f94: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4018;

    // 0x1416b9fa5: mov ecx, r9d
    *(bytes<0>*)<sym> = t342;

    // 0x1416b9fa8: and ecx, r8d
    *(bytes<0>*)<sym> = t343;

    // 0x1416b9fab: mov dword ptr [rbp - 0x84], ecx
    *(uint8_t*)0x7fff001fedaf = t344;
    *(uint8_t*)0x7fff001fedae = t345;
    *(uint8_t*)0x7fff001fedad = t346;
    *(uint8_t*)0x7fff001fedac = t347;
    *(uint32_t*)0x7fff001fedac = v4038;

    // 0x1416b9fb6: lea ecx, [r9 + rdx]
    *(bytes<0>*)<sym> = t348;

    // 0x1416b9fba: and ecx, r8d
    *(bytes<0>*)<sym> = t349;

    // 0x1416b9fc4: mov eax, r10d
    *(bytes<0>*)<sym> = t350;

    // 0x1416b9fca: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t351;
    *(uint8_t*)0x7fff001fed6e = t352;
    *(uint8_t*)0x7fff001fed6d = t353;
    *(uint8_t*)0x7fff001fed6c = t354;
    *(uint8_t*)0x7fff001fed6b = t355;
    *(uint8_t*)0x7fff001fed6a = t356;
    *(uint8_t*)0x7fff001fed69 = t357;
    *(uint64_t*)0x7fff001fed68 = v4068;

    // 0x1416b9fd1: and eax, r8d
    *(bytes<0>*)<sym> = t358;

    // 0x1416b9fd4: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = t359;
    *(uint8_t*)0x7fff001fedaa = t360;
    *(uint8_t*)0x7fff001feda9 = t361;
    *(uint8_t*)0x7fff001feda8 = t362;
    *(uint32_t*)0x7fff001feda8 = v4091;

    // 0x1416b9fdd: cmp ecx, edx
    *(bytes<0>*)<sym> = t363;

    // 0x1416b9fe3: add ebx, r10d
    *(bytes<0>*)<sym> = t364;

    // 0x1416b9ff7: mov eax, edx
    *(bytes<0>*)<sym> = t365;

    // 0x1416b9ffc: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t366;
    *(uint8_t*)0x7fff001fed7e = t367;
    *(uint8_t*)0x7fff001fed7d = t368;
    *(uint8_t*)0x7fff001fed7c = t369;
    *(uint8_t*)0x7fff001fed7b = t370;
    *(uint8_t*)0x7fff001fed7a = t371;
    *(uint8_t*)0x7fff001fed79 = t372;
    *(uint64_t*)0x7fff001fed78 = v4150;

    // 0x1416ba003: and eax, r8d
    *(bytes<0>*)<sym> = t373;

    // 0x1416ba006: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = t374;
    *(uint8_t*)0x7fff001fedb2 = t375;
    *(uint8_t*)0x7fff001fedb1 = t376;
    *(uint8_t*)0x7fff001fedb0 = t377;
    *(uint32_t*)0x7fff001fedb0 = v4173;

    // 0x1416ba00b: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = t378;

    // 0x1416ba014: and edx, r10d
    *(bytes<0>*)<sym> = t379;

    // 0x1416ba017: add edx, r15d
    *(bytes<0>*)<sym> = t380;

    // 0x1416ba01a: or ebx, edx
    *(bytes<0>*)<sym> = t381;

    // 0x1416ba037: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t382;
    *(uint8_t*)0x7fff001fed76 = t383;
    *(uint8_t*)0x7fff001fed75 = t384;
    *(uint8_t*)0x7fff001fed74 = t385;
    *(uint8_t*)0x7fff001fed73 = t386;
    *(uint8_t*)0x7fff001fed72 = t387;
    *(uint8_t*)0x7fff001fed71 = t388;
    *(uint64_t*)0x7fff001fed70 = v4254;

    // 0x1416ba03e: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = t389;

    // 0x1416ba04d: movzx edx, r10b
    *(bytes<0>*)<sym> = t390;
    *(bytes<0>*)<sym> = t391;

    // 0x1416ba107: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v4339;

    // 0x1416ba197: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x3c5ff30c5aa65c03;

    // 0x1416ba1d7: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = 0x2a;
    *(uint8_t*)0x7fff001fed36 = 0xf5;
    *(uint8_t*)0x7fff001fed35 = 0x6f;
    *(uint8_t*)0x7fff001fed34 = 0xb9;
    *(uint8_t*)0x7fff001fed33 = 0xbf;
    *(uint8_t*)0x7fff001fed32 = 0x53;
    *(uint8_t*)0x7fff001fed31 = 0x7e;
    *(uint64_t*)0x7fff001fed30 = v4759;

    // 0x1416ba230: test esi, esi
    *(bytes<0>*)<sym> = 0x1;

    // 0x1416ba24b: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416ba29d: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x14;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint64_t*)0x7fff001fed38 = v4998;

    // 0x1416ba37a: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t392;
    *(uint8_t*)0x7fff001fed2e = t393;
    *(uint8_t*)0x7fff001fed2d = t394;
    *(uint8_t*)0x7fff001fed2c = t395;
    *(uint8_t*)0x7fff001fed2b = t396;
    *(uint8_t*)0x7fff001fed2a = t397;
    *(uint8_t*)0x7fff001fed29 = t398;
    *(uint64_t*)0x7fff001fed28 = v5255;

    // 0x1416ba3d2: cmp r11, rax
    *(bytes<0>*)<sym> = t399;

    // 0x1416ba3fe: and ebx, esi
    *(bytes<0>*)<sym> = t400;

    // 0x1416ba400: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t401;
    *(uint8_t*)0x7fff001fee1e = t402;
    *(uint8_t*)0x7fff001fee1d = t403;
    *(uint8_t*)0x7fff001fee1c = t404;
    *(uint8_t*)0x7fff001fee1b = t405;
    *(uint8_t*)0x7fff001fee1a = t406;
    *(uint8_t*)0x7fff001fee19 = t407;
    *(uint64_t*)0x7fff001fee18 = v5417;

    // 0x1416ba41b: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5461;

    // 0x1416ba536: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5784;

    // 0x1416ba551: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5817;

    // 0x1416ba587: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x48;
    *(uint8_t*)0x7fff001fed46 = 0x4d;
    *(uint8_t*)0x7fff001fed45 = 0x76;
    *(uint8_t*)0x7fff001fed44 = 0xc4;
    *(uint8_t*)0x7fff001fed43 = 0x1b;
    *(uint8_t*)0x7fff001fed42 = 0xbf;
    *(uint8_t*)0x7fff001fed41 = 0x15;
    *(uint64_t*)0x7fff001fed40 = v5888;

    // 0x1416ba5d5: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x70;
    *(uint8_t*)0x7fff001fed4e = 0x60;
    *(uint8_t*)0x7fff001fed4d = 0xe4;
    *(uint8_t*)0x7fff001fed4c = 0x39;
    *(uint8_t*)0x7fff001fed4b = 0xf1;
    *(uint8_t*)0x7fff001fed4a = 0xc6;
    *(uint8_t*)0x7fff001fed49 = 0xd2;
    *(uint64_t*)0x7fff001fed48 = v5985;

    // 0x1416ba5fe: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6030;

    // 0x1416ba681: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6189;

    // 0x1416ba699: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc1caeca3aac0c875;

    // 0x1416ba6a3: mov dword ptr [rbp - 0x7c], r8d
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x1416ba6e8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3692ad0ef89b3b2d;

    // 0x1416ba6ee: mov dword ptr [rbp - 0x78], ebx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1416ba72d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfd804446fe8b1666;

    // 0x1416ba737: mov dword ptr [rbp - 0x74], r9d
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x1416ba76b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6474;

    // 0x1416ba779: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x40;
    *(uint8_t*)0x7fff001fed56 = 0x7c;
    *(uint8_t*)0x7fff001fed55 = 0x3c;
    *(uint8_t*)0x7fff001fed54 = 0x8;
    *(uint8_t*)0x7fff001fed53 = 0x65;
    *(uint8_t*)0x7fff001fed52 = 0x9;
    *(uint8_t*)0x7fff001fed51 = 0x8d;
    *(uint64_t*)0x7fff001fed50 = v6505;

    // 0x1416ba7bd: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t408;
    *(uint8_t*)0x7fff001fedf6 = t409;
    *(uint8_t*)0x7fff001fedf5 = t410;
    *(uint8_t*)0x7fff001fedf4 = t411;
    *(uint8_t*)0x7fff001fedf3 = t412;
    *(uint8_t*)0x7fff001fedf2 = t413;
    *(uint8_t*)0x7fff001fedf1 = t414;
    *(uint64_t*)0x7fff001fedf0 = v6605;

    // 0x1416ba8a0: lea r15d, [rcx + rdx]
    *(bytes<0>*)<sym> = t415;

    // 0x1416ba8a4: and r15d, edi
    *(bytes<0>*)<sym> = t416;

    // 0x1416ba8b5: cmp eax, r15d
    *(bytes<0>*)<sym> = t417;

    // 0x1416ba8c3: lea ebx, [r9 + rax]
    *(bytes<0>*)<sym> = t418;

    // 0x1416ba8c7: add edx, ebx
    *(bytes<0>*)<sym> = t419;

    // 0x1416ba8d7: and eax, edx
    *(bytes<0>*)<sym> = t420;

    // 0x1416ba8e8: cmp esi, eax
    *(bytes<0>*)<sym> = t421;

    // 0x1416ba8ef: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = t422;

    // 0x1416ba8f8: mov esi, eax
    *(bytes<0>*)<sym> = t423;

    // 0x1416ba8fa: and esi, r9d
    *(bytes<0>*)<sym> = t424;

    // 0x1416ba8fd: or esi, edx
    *(bytes<0>*)<sym> = t425;

    // 0x1416ba8ff: add esi, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t426;

    // 0x1416ba905: add edi, esi
    *(bytes<0>*)<sym> = t427;

    // 0x1416ba928: xor edi, ecx
    *(bytes<0>*)<sym> = t428;

    // 0x1416ba92f: and ebx, ecx
    *(bytes<0>*)<sym> = t429;

    // 0x1416ba931: cmp r10d, ebx
    *(bytes<0>*)<sym> = t430;

    // 0x1416ba93c: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t431;

    // 0x1416ba94c: movzx eax, al
    *(bytes<0>*)<sym> = t432;
    *(bytes<0>*)<sym> = t433;

    // 0x1416ba9a1: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7257;

    // 0x1416ba9ff: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7369;

    // 0x1416baa0a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t434;
    *(uint8_t*)0x7fff001fedce = t435;
    *(uint8_t*)0x7fff001fedcd = t436;
    *(uint8_t*)0x7fff001fedcc = t437;
    *(uint8_t*)0x7fff001fedcb = t438;
    *(uint8_t*)0x7fff001fedca = t439;
    *(uint8_t*)0x7fff001fedc9 = t440;
    *(uint64_t*)0x7fff001fedc8 = v7391;

    // 0x1416baa53: cmp rdx, rsi
    *(bytes<0>*)<sym> = v7446;

    // 0x1416baa5c: cmp rdx, rcx
    *(bytes<0>*)<sym> = v7446;

    // 0x1416bab37: lea edi, [rax + 0x28]
    *(bytes<0>*)<sym> = t441;

    // 0x1416bab40: and edi, r10d
    *(bytes<0>*)<sym> = t442;

    // 0x1416bab43: cmp edi, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = t443;

    // 0x1416bab50: adc eax, 0
    *(bytes<0>*)<sym> = t444;

    // 0x1416bab5d: and r8d, r10d
    *(bytes<0>*)<sym> = t445;

    // 0x1416bab65: cmp r8d, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t446;

    // 0x1416bab73: adc eax, 0
    *(bytes<0>*)<sym> = t447;

    // 0x1416bab8e: mov qword ptr [r8 + r13], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7852;

    // 0x1416bab9f: and esi, eax
    *(bytes<0>*)<sym> = t448;

    // 0x1416baba8: cmp dword ptr [rbp - 0x80], esi
    *(bytes<0>*)<sym> = t449;

    // 0x1416babb6: mov qword ptr [r8], rax
    *(uint8_t*)0x7fff001fee47 = t450;
    *(uint8_t*)0x7fff001fee46 = t451;
    *(uint8_t*)0x7fff001fee45 = t452;
    *(uint8_t*)0x7fff001fee44 = t453;
    *(uint8_t*)0x7fff001fee43 = t454;
    *(uint8_t*)0x7fff001fee42 = t455;
    *(uint8_t*)0x7fff001fee41 = t456;
    *(uint64_t*)0x7fff001fee40 = v7906;

    // 0x1416babbd: mov qword ptr [r8 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7919;

    // 0x1416babc5: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t457;
    *(uint8_t*)0x7fff001fee76 = t458;
    *(uint8_t*)0x7fff001fee75 = t459;
    *(uint8_t*)0x7fff001fee74 = t460;
    *(uint8_t*)0x7fff001fee73 = t461;
    *(uint8_t*)0x7fff001fee72 = t462;
    *(uint8_t*)0x7fff001fee71 = t463;
    *(uint64_t*)0x7fff001fee70 = v7932;

    // 0x1416babc9: mov qword ptr [r8 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v7661;

    // 0x1416babd3: mov qword ptr [r8 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7737;

    // 0x1416babe0: movzx ecx, cl
    *(bytes<0>*)<sym> = t464;
    *(bytes<0>*)<sym> = t465;

    // 0x1416bac84: mov qword ptr [r8 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t466;
    *(uint8_t*)0x7fff001fef46 = t467;
    *(uint8_t*)0x7fff001fef45 = t468;
    *(uint8_t*)0x7fff001fef44 = t469;
    *(uint8_t*)0x7fff001fef43 = t470;
    *(uint8_t*)0x7fff001fef42 = t471;
    *(uint8_t*)0x7fff001fef41 = t472;
    *(uint64_t*)0x7fff001fef40 = v8182;

    // 0x1416baca0: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t473;
    *(uint8_t*)0x7fff001fee1e = t474;
    *(uint8_t*)0x7fff001fee1d = t475;
    *(uint8_t*)0x7fff001fee1c = t476;
    *(uint8_t*)0x7fff001fee1b = t405;
    *(uint8_t*)0x7fff001fee1a = t406;
    *(uint8_t*)0x7fff001fee19 = t407;
    *(uint64_t*)0x7fff001fee18 = v8215;

    // 0x1416bacb7: mov qword ptr [r8 + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t477;
    *(uint8_t*)0x7fff001fef66 = t478;
    *(uint8_t*)0x7fff001fef65 = t479;
    *(uint8_t*)0x7fff001fef64 = t480;
    *(uint8_t*)0x7fff001fef63 = t481;
    *(uint8_t*)0x7fff001fef62 = t482;
    *(uint8_t*)0x7fff001fef61 = t483;
    *(uint64_t*)0x7fff001fef60 = v8265;

    // 0x1416bad1f: mov qword ptr [r8 + 0x168], rdi
    *(uint64_t*)0x7fff001fefa8 = v8376;

    // 0x1416bad26: mov qword ptr [r8 + 0x160], rsi
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8368;

    // 0x1416bad85: mov qword ptr [r8 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8497;

    // 0x1416bae31: mov qword ptr [r8 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t484;
    *(uint8_t*)0x7fff001fefde = t485;
    *(uint8_t*)0x7fff001fefdd = t486;
    *(uint8_t*)0x7fff001fefdc = t487;
    *(uint8_t*)0x7fff001fefdb = t488;
    *(uint8_t*)0x7fff001fefda = t489;
    *(uint8_t*)0x7fff001fefd9 = t490;
    *(uint64_t*)0x7fff001fefd8 = v8678;

    // 0x1403b11c0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x11;
    *(uint64_t*)0x7fff001fee38 = 0x1403b11c5;

    // 0x1403b11cd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x11;
    *(uint64_t*)0x7fff001feff8 = 0x1403b11d1;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t491;
    *(uint8_t*)0x7fff001feff6 = t492;
    *(uint8_t*)0x7fff001feff5 = t493;
    *(uint8_t*)0x7fff001feff4 = t494;
    *(uint8_t*)0x7fff001feff3 = t495;
    *(uint8_t*)0x7fff001feff2 = t496;
    *(uint8_t*)0x7fff001feff1 = t497;
    *(uint64_t*)0x7fff001feff0 = v8897;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t498;
    *(uint8_t*)0x7fff001fefee = t499;
    *(uint8_t*)0x7fff001fefed = t500;
    *(uint8_t*)0x7fff001fefec = t501;
    *(uint8_t*)0x7fff001fefeb = t502;
    *(uint8_t*)0x7fff001fefea = t503;
    *(uint8_t*)0x7fff001fefe9 = t504;
    *(uint64_t*)0x7fff001fefe8 = v8905;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t505;
    *(uint8_t*)0x7fff001fefe6 = t506;
    *(uint8_t*)0x7fff001fefe5 = t507;
    *(uint8_t*)0x7fff001fefe4 = t508;
    *(uint8_t*)0x7fff001fefe3 = t509;
    *(uint8_t*)0x7fff001fefe2 = t510;
    *(uint8_t*)0x7fff001fefe1 = t511;
    *(uint64_t*)0x7fff001fefe0 = v8937;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t512;
    *(uint8_t*)0x7fff001fefde = t513;
    *(uint8_t*)0x7fff001fefdd = t514;
    *(uint8_t*)0x7fff001fefdc = t515;
    *(uint8_t*)0x7fff001fefdb = t516;
    *(uint8_t*)0x7fff001fefda = t517;
    *(uint8_t*)0x7fff001fefd9 = t518;
    *(uint64_t*)0x7fff001fefd8 = v8935;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd25b2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
