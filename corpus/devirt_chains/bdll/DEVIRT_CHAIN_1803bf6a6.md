# Devirtualized pseudocode — chain bdll_1803bf6a6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bf6a6` |
| seed | `0xf5329fc98248fa8f` |
| insns_emulated | `1374` |
| expected_insns | `1220` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1219 |
| raw mem_writes | 1554 |
| stmts after lifting | 2773 |
| constant-only writes before fold | 1716 |
| constant-only writes after fold  | 1716 |
| byte-stores coalesced | 162 |
| stmts killed by DCE | 1020 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x9c6089b48d0c46af
   r13 = 0x5ccad2647c1e8892
   rsp = 0x7fff001fef20
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v2882 - v2818)
    t2 = (v2892 - v2873)
    t3 = (v2915 + v2907)
    t4 = (v2873 + v2818)
    t5 = (v2929 + v2925)
    t6 = (v3121 - v3114)
    t7 = (v3123 + v3144)
    t8 = (v3158 + v2818)
    t9 = (v3160 + v3131)
   t10 = zext<?>(v3191)
   t11 = zext<?>(v3194)
   t12 = zext<?>(v3209)
   t13 = zext<?>(v3212)
   t14 = (v3220 >> 0x1f)
   t15 = zext<?>(v3242)
   t16 = zext<?>(v3256)
   t17 = concat(0x0, ((v3280 == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v3288)
   t19 = (v3291 << 0x1f)
   t20 = (v3213 | v3293)
   t21 = (v3307 >> 0x3e)
   t22 = concat(extract<63:8>(v3289), ((v3332 == 1) ? 0x1 : 0x0))
   t23 = concat(0x0, (((v3280 == 1) ? 0x1 : 0x0) & ((v3332 == 1) ? 0x1 : 0x0)))
   t24 = concat(0x0, ((((v3280 == 1) ? 0x1 : 0x0) & ((v3332 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3309)))
   t25 = zext<?>(v3352)
   t26 = (v3353 << 0x3e)
   t27 = (v3300 & v3362)
   t28 = (v3364 - v2880)
   t29 = (v3371 + v3355)
   t30 = (v4376 - v4093)
   t31 = (v4378 - v3114)
   t32 = (v4397 + v4405)
   t33 = (v5097 + v3168)
   t34 = (v5181 - v5172)
   t35 = (v5191 + v5183)
   t36 = (v5172 + v5205)
   t37 = (v5207 + v5201)
   t38 = (v5290 - v5283)
   t39 = (v5300 + v5205)
   t40 = (v5302 + v5283)
   t41 = (v5318 - v5283)
   t42 = (v5292 + v5328)
   t43 = (v5320 + v5328)
   t44 = (v6149 + v5310)
   t45 = (v7203 ^ v7199)
   t46 = (v7205 * v7199)
   t47 = (v7216 >> 0x3c)
   t48 = (v7225 >> 0x20)
   t49 = (v7227 >> (zext<64>(extract<7:0>(v7218)) & 0x3f))
   t50 = (v7234 ^ v7212)
   t51 = (v7250 ^ v7248)
   t52 = (v7252 * v7248)
   t53 = (v7263 >> 0x3c)
   t54 = (v7272 >> 0x20)
   t55 = (v7274 >> (zext<64>(extract<7:0>(v7265)) & 0x3f))
   t56 = (v7241 * v7199)
   t57 = (v7281 ^ v7259)
   t58 = (v7292 * v7248)
   t59 = (v7288 ^ v7299)
   t60 = concat(0x0, ((v7362 == 1) ? 0x1 : 0x0))
   t61 = (v7379 ^ v7377)
   t62 = (v7383 * v7377)
   t63 = (v7394 >> 0x3c)
   t64 = (v7403 >> 0x20)
   t65 = (v7405 >> (zext<64>(extract<7:0>(v7396)) & 0x3f))
   t66 = concat(extract<63:8>(v7396), 0x0)
   t67 = (v7412 ^ v7390)
   t68 = (v7446 * v7377)
   t69 = (v7453 ^ v7299)
   t70 = concat(0xf6465295b123b9, ((v7472 == 1) ? 0x1 : 0x0))
   t71 = (v7482 ^ v7480)
   t72 = (v7484 * v7480)
   t73 = (v7495 >> 0x3c)
   t74 = (v7504 >> 0x20)
   t75 = (v7506 >> (zext<64>(extract<7:0>(v7497)) & 0x3f))
   t76 = (v7513 ^ v7491)
   t77 = (v7533 * v7480)
   t78 = zext<?>(v7544)
   t79 = concat(extract<63:8>(v7545), (((v7362 == 1) ? 0x1 : 0x0) & ((v7472 == 1) ? 0x1 : 0x0)))
   t80 = concat(extract<63:8>(v7545), ((((v7362 == 1) ? 0x1 : 0x0) & ((v7472 == 1) ? 0x1 : 0x0)) & v5365))
   t81 = (v7540 ^ v7299)
   t82 = concat(0x0, ((v7583 == 1) ? 0x1 : 0x0))
   t83 = (v7589 ^ v7587)
   t84 = (v7591 * v7587)
   t85 = (v7602 >> 0x3c)
   t86 = (v7611 >> 0x20)
   t87 = (v7613 >> (zext<64>(extract<7:0>(v7604)) & 0x3f))
   t88 = (v7620 ^ v7598)
   t89 = (v7627 * v7587)
   t90 = (v7634 ^ v7299)
   t91 = (v7645 - v7038)
   t92 = (v7653 - v7661)
   t93 = (v7679 + v7671)
   t94 = zext<?>(v7732)
   t95 = zext<?>(v7735)
   t96 = (v7681 * v7736)
   t97 = (v7723 + v7743)
   t98 = (v7791 | v7736)
   t99 = (v7811 * v7804)
  t100 = zext<?>(v7838)
  t101 = zext<?>(v7843)
  t102 = zext<?>(v7861)
  t103 = (v7862 << 0x1f)
  t104 = (v7844 | v7872)
  t105 = zext<?>(v7886)
  t106 = zext<?>(v7906)
  t107 = concat(extract<63:8>(v7907), (extract<7:0>(v7904) + zext<?>(v7898)))
  t108 = zext<?>(v7918)
  t109 = (v7919 << 0x3e)
  t110 = (v7879 & v7928)
  t111 = (v7930 | v7921)
  t112 = (v7944 - v7946)
  t113 = (v7962 - v7946)
  t114 = (v7964 - v7958)
  t115 = (v7946 + v7986)
  t116 = -(v7986)
  t117 = (v8002 * v7736)
  t118 = (v8010 + v7994)
  t119 = (v8042 - v8035)
  t120 = (v8052 + v8044)
  t121 = (v8054 * v7804)
  t122 = (v8064 + v8072)
  t123 = (v7804 * v2985)
  t124 = (v7937 - v8224)
  t125 = (v8224 + v8234)
  t126 = zext<?>(v8248)
  t127 = zext<?>(v8257)
  t128 = concat(0x0, (((~(v8283) & ~(v8287)) == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v8291)
  t130 = zext<?>(v8302)
  t131 = zext<?>(v8311)
  t132 = (v8303 << 0x1f)
  t133 = (v8258 | v8319)
  t134 = concat(0x0, (0x1 + v3324))
  t135 = concat(extract<63:8>(v8076), (((~(v8350) & ~(v8354)) == 1) ? 0x1 : 0x0))
  t136 = concat(extract<63:8>(v8292), ((v8426 == 1) ? 0x1 : 0x0))
  t137 = concat(0x0, ((((~(v8283) & ~(v8287)) == 1) ? 0x1 : 0x0) & ((v8426 == 1) ? 0x1 : 0x0)))
  t138 = concat(0x0, (((((~(v8283) & ~(v8287)) == 1) ? 0x1 : 0x0) & ((v8426 == 1) ? 0x1 : 0x0)) | (((~(v8350) & ~(v8354)) == 1) ? 0x1 : 0x0)))
  t139 = concat(0x0, ((((((~(v8283) & ~(v8287)) == 1) ? 0x1 : 0x0) & ((v8426 == 1) ? 0x1 : 0x0)) | (((~(v8350) & ~(v8354)) == 1) ? 0x1 : 0x0)) + (0x1 + v3324)))
  t140 = (v8326 & v8452)
  t141 = zext<?>(v8462)
  t142 = (v8463 << 0x3e)
  t143 = (v8454 - v8238)
  t144 = (v8472 + v8465)
  t145 = -(v8500)
  t146 = (v8508 * v7736)
  t147 = (v8516 + v8492)
  t148 = (v8711 & 0xffffffffffffff00)
  t149 = (v8709 - v8720)
  t150 = (v8758 * v8748)
  t151 = (v8765 + v8720)
  t152 = concat(0x0, (((v7583 == 1) ? 0x1 : 0x0) & ((v7472 == 1) ? 0x1 : 0x0)))
  t153 = concat(0x0, ((((v7583 == 1) ? 0x1 : 0x0) & ((v7472 == 1) ? 0x1 : 0x0)) & v5365))
  t154 = zext<?>(v8852)
  t155 = zext<?>(v8857)
  t156 = (v8865 | v3719)
  t157 = (v8872 | v8830)
  t158 = (v9054 * v7736)
  t159 = (v9074 + v9062)
  t160 = (v9090 + v9082)
  t161 = (v9092 + v7747)
  t162 = extract<63:56>(v2059)
  t163 = extract<55:48>(v2059)
  t164 = extract<47:40>(v2059)
  t165 = extract<39:32>(v2059)
  t166 = extract<31:24>(v2059)
  t167 = extract<23:16>(v2059)
  t168 = extract<15:8>(v2059)
  t169 = extract<63:56>(v2050)
  t170 = extract<55:48>(v2050)
  t171 = extract<47:40>(v2050)
  t172 = extract<39:32>(v2050)
  t173 = extract<31:24>(v2050)
  t174 = extract<23:16>(v2050)
  t175 = extract<15:8>(v2050)
  t176 = extract<63:56>(v2056)
  t177 = extract<55:48>(v2056)
  t178 = extract<47:40>(v2056)
  t179 = extract<39:32>(v2056)
  t180 = extract<31:24>(v2056)
  t181 = extract<23:16>(v2056)
  t182 = extract<15:8>(v2056)
  t183 = extract<63:56>(v2048)
  t184 = extract<55:48>(v2048)
  t185 = extract<47:40>(v2048)
  t186 = extract<39:32>(v2048)
  t187 = extract<31:24>(v2048)
  t188 = extract<23:16>(v2048)
  t189 = extract<15:8>(v2048)
  t190 = extract<63:56>(v2049)
  t191 = extract<55:48>(v2049)
  t192 = extract<47:40>(v2049)
  t193 = extract<39:32>(v2049)
  t194 = extract<31:24>(v2049)
  t195 = extract<23:16>(v2049)
  t196 = extract<15:8>(v2049)
  t197 = extract<63:56>(v2055)
  t198 = extract<55:48>(v2055)
  t199 = extract<47:40>(v2055)
  t200 = extract<39:32>(v2055)
  t201 = extract<31:24>(v2055)
  t202 = extract<23:16>(v2055)
  t203 = extract<15:8>(v2055)
  t204 = extract<63:56>(v2054)
  t205 = extract<55:48>(v2054)
  t206 = extract<47:40>(v2054)
  t207 = extract<39:32>(v2054)
  t208 = extract<31:24>(v2054)
  t209 = extract<23:16>(v2054)
  t210 = extract<15:8>(v2054)
  t211 = extract<63:56>(v2051)
  t212 = extract<55:48>(v2051)
  t213 = extract<47:40>(v2051)
  t214 = extract<39:32>(v2051)
  t215 = extract<31:24>(v2051)
  t216 = extract<23:16>(v2051)
  t217 = extract<15:8>(v2051)
  t218 = extract<63:56>(v2247)
  t219 = extract<55:48>(v2247)
  t220 = extract<47:40>(v2247)
  t221 = extract<39:32>(v2247)
  t222 = extract<31:24>(v2247)
  t223 = extract<23:16>(v2247)
  t224 = extract<15:8>(v2247)
  t225 = extract<63:56>(v2058)
  t226 = extract<55:48>(v2058)
  t227 = extract<47:40>(v2058)
  t228 = extract<39:32>(v2058)
  t229 = extract<31:24>(v2058)
  t230 = extract<23:16>(v2058)
  t231 = extract<15:8>(v2058)
  t232 = extract<63:56>(v2053)
  t233 = extract<55:48>(v2053)
  t234 = extract<47:40>(v2053)
  t235 = extract<39:32>(v2053)
  t236 = extract<31:24>(v2053)
  t237 = extract<23:16>(v2053)
  t238 = extract<15:8>(v2053)
  t239 = extract<63:56>(v2057)
  t240 = extract<55:48>(v2057)
  t241 = extract<47:40>(v2057)
  t242 = extract<39:32>(v2057)
  t243 = extract<31:24>(v2057)
  t244 = extract<23:16>(v2057)
  t245 = extract<15:8>(v2057)
  t246 = extract<63:56>(v2884)
  t247 = extract<55:48>(v2884)
  t248 = extract<47:40>(v2884)
  t249 = extract<39:32>(v2884)
  t250 = extract<31:24>(v2884)
  t251 = extract<23:16>(v2884)
  t252 = extract<15:8>(v2884)
  t253 = extract<63:56>(v2966)
  t254 = extract<55:48>(v2966)
  t255 = extract<47:40>(v2966)
  t256 = extract<39:32>(v2966)
  t257 = extract<31:24>(v2966)
  t258 = extract<23:16>(v2966)
  t259 = extract<15:8>(v2966)
  t260 = extract<63:56>(v2985)
  t261 = extract<55:48>(v2985)
  t262 = extract<47:40>(v2985)
  t263 = extract<39:32>(v2985)
  t264 = extract<31:24>(v2985)
  t265 = extract<23:16>(v2985)
  t266 = extract<15:8>(v2985)
  t267 = extract<63:56>(v3004)
  t268 = extract<55:48>(v3004)
  t269 = extract<47:40>(v3004)
  t270 = extract<39:32>(v3004)
  t271 = extract<31:24>(v3004)
  t272 = extract<23:16>(v3004)
  t273 = extract<15:8>(v3004)
  t274 = extract<63:56>(v3017)
  t275 = extract<55:48>(v3017)
  t276 = extract<47:40>(v3017)
  t277 = extract<39:32>(v3017)
  t278 = extract<31:24>(v3017)
  t279 = extract<23:16>(v3017)
  t280 = extract<15:8>(v3017)
  t281 = extract<63:56>(v3032)
  t282 = extract<55:48>(v3032)
  t283 = extract<47:40>(v3032)
  t284 = extract<39:32>(v3032)
  t285 = extract<31:24>(v3032)
  t286 = extract<23:16>(v3032)
  t287 = extract<15:8>(v3032)
  t288 = extract<63:56>(v3058)
  t289 = extract<55:48>(v3058)
  t290 = extract<47:40>(v3058)
  t291 = extract<39:32>(v3058)
  t292 = extract<31:24>(v3058)
  t293 = extract<23:16>(v3058)
  t294 = extract<15:8>(v3058)
  t295 = extract<63:56>(v3168)
  t296 = extract<55:48>(v3168)
  t297 = extract<47:40>(v3168)
  t298 = extract<39:32>(v3168)
  t299 = extract<31:24>(v3168)
  t300 = extract<23:16>(v3168)
  t301 = extract<15:8>(v3168)
  t302 = extract<31:0>(v2818)
  t303 = (v3191 & 0x7fffffff)
  t304 = extract<31:24>(v3194)
  t305 = extract<23:16>(v3194)
  t306 = extract<15:8>(v3194)
  t307 = extract<7:0>(v3194)
  t308 = extract<31:0>((0x10 + v2818))
  t309 = (v3209 & 0x7fffffff)
  t310 = extract<63:56>(v2818)
  t311 = extract<55:48>(v2818)
  t312 = extract<47:40>(v2818)
  t313 = extract<39:32>(v2818)
  t314 = extract<31:24>(v2818)
  t315 = extract<23:16>(v2818)
  t316 = extract<15:8>(v2818)
  t317 = extract<31:0>(v3235)
  t318 = extract<63:56>(v3235)
  t319 = extract<55:48>(v3235)
  t320 = extract<47:40>(v3235)
  t321 = extract<39:32>(v3235)
  t322 = extract<31:24>(v3235)
  t323 = extract<23:16>(v3235)
  t324 = extract<15:8>(v3235)
  t325 = (v3242 & 0x7fffffff)
  t326 = extract<31:24>(v3256)
  t327 = extract<23:16>(v3256)
  t328 = extract<15:8>(v3256)
  t329 = extract<7:0>(v3256)
  t330 = (v3212 - 0x10)
  t331 = extract<31:0>((v3286 + v3235))
  t332 = extract<63:56>(v3309)
  t333 = extract<55:48>(v3309)
  t334 = extract<47:40>(v3309)
  t335 = extract<39:32>(v3309)
  t336 = extract<31:24>(v3309)
  t337 = extract<23:16>(v3309)
  t338 = extract<15:8>(v3309)
  t339 = (v3288 & 0x7fffffff)
  t340 = ((((v3280 == 1) ? 0x1 : 0x0) & ((v3332 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3309))
  t341 = zext<?>(v3351)
  t342 = extract<63:56>(v4093)
  t343 = extract<55:48>(v4093)
  t344 = extract<47:40>(v4093)
  t345 = extract<39:32>(v4093)
  t346 = extract<31:24>(v4093)
  t347 = extract<23:16>(v4093)
  t348 = extract<15:8>(v4093)
  t349 = extract<63:56>(v4378)
  t350 = extract<55:48>(v4378)
  t351 = extract<47:40>(v4378)
  t352 = extract<39:32>(v4378)
  t353 = extract<31:24>(v4378)
  t354 = extract<23:16>(v4378)
  t355 = extract<15:8>(v4378)
  t356 = extract<63:56>(v5338)
  t357 = extract<55:48>(v5338)
  t358 = extract<47:40>(v5338)
  t359 = extract<39:32>(v5338)
  t360 = extract<31:24>(v5338)
  t361 = extract<23:16>(v5338)
  t362 = extract<15:8>(v5338)
  t363 = extract<63:56>(v6186)
  t364 = extract<55:48>(v6186)
  t365 = extract<47:40>(v6186)
  t366 = extract<39:32>(v6186)
  t367 = extract<31:24>(v6186)
  t368 = extract<23:16>(v6186)
  t369 = extract<15:8>(v6186)
  t370 = (v7340 - v7347)
  t371 = (v7457 - v7464)
  t372 = ((v7472 == 1) ? 0x1 : 0x0)
  t373 = extract<31:0>(v7364)
  t374 = (v7561 - v7568)
  t375 = ((((v7362 == 1) ? 0x1 : 0x0) & ((v7472 == 1) ? 0x1 : 0x0)) & v5365)
  t376 = zext<?>(v7731)
  t377 = (v7732 & extract<31:0>(v7585))
  t378 = extract<63:56>(v7747)
  t379 = extract<55:48>(v7747)
  t380 = extract<47:40>(v7747)
  t381 = extract<39:32>(v7747)
  t382 = extract<31:24>(v7747)
  t383 = extract<23:16>(v7747)
  t384 = extract<15:8>(v7747)
  t385 = extract<63:56>(v7819)
  t386 = extract<55:48>(v7819)
  t387 = extract<47:40>(v7819)
  t388 = extract<39:32>(v7819)
  t389 = extract<31:24>(v7819)
  t390 = extract<23:16>(v7819)
  t391 = extract<15:8>(v7819)
  t392 = extract<31:0>((0x50 + v7381))
  t393 = (v7838 & 0x7fffffff)
  t394 = (v7843 - v3194)
  t395 = (extract<31:0>(v7859) + zext<?>(v7853))
  t396 = (v7861 & 0x7fffffff)
  t397 = (v7886 - v3256)
  t398 = extract<31:0>(v7904)
  t399 = (extract<7:0>(v7904) + zext<?>(v7898))
  t400 = zext<?>(v7917)
  t401 = extract<63:56>(v8014)
  t402 = extract<55:48>(v8014)
  t403 = extract<47:40>(v8014)
  t404 = extract<39:32>(v8014)
  t405 = extract<31:24>(v8014)
  t406 = extract<23:16>(v8014)
  t407 = extract<15:8>(v8014)
  t408 = (extract<31:0>(v8246) + 0xdb7d13f7)
  t409 = (v8248 & 0x7fffffff)
  t410 = (v3194 - v8257)
  t411 = (0x90555d6b + extract<31:0>(v8289))
  t412 = (extract<31:0>(v8300) + v8291)
  t413 = (0x7fffffff & v8302)
  t414 = (v3256 - v8311)
  t415 = extract<63:56>(v8358)
  t416 = extract<55:48>(v8358)
  t417 = extract<47:40>(v8358)
  t418 = extract<39:32>(v8358)
  t419 = extract<31:24>(v8358)
  t420 = extract<23:16>(v8358)
  t421 = extract<15:8>(v8358)
  t422 = extract<63:56>(v8371)
  t423 = extract<55:48>(v8371)
  t424 = extract<47:40>(v8371)
  t425 = extract<39:32>(v8371)
  t426 = extract<31:24>(v8371)
  t427 = extract<23:16>(v8371)
  t428 = extract<15:8>(v8371)
  t429 = extract<63:56>(v8384)
  t430 = extract<55:48>(v8384)
  t431 = extract<47:40>(v8384)
  t432 = extract<39:32>(v8384)
  t433 = extract<31:24>(v8384)
  t434 = extract<23:16>(v8384)
  t435 = extract<15:8>(v8384)
  t436 = extract<63:56>(v8076)
  t437 = extract<55:48>(v8076)
  t438 = extract<47:40>(v8076)
  t439 = extract<39:32>(v8076)
  t440 = extract<31:24>(v8076)
  t441 = extract<23:16>(v8076)
  t442 = extract<15:8>(v8076)
  t443 = extract<63:56>(v8088)
  t444 = extract<55:48>(v8088)
  t445 = extract<47:40>(v8088)
  t446 = extract<39:32>(v8088)
  t447 = extract<31:24>(v8088)
  t448 = extract<23:16>(v8088)
  t449 = extract<15:8>(v8088)
  t450 = (v8291 & 0x7fffffff)
  t451 = ((((((~(v8283) & ~(v8287)) == 1) ? 0x1 : 0x0) & ((v8426 == 1) ? 0x1 : 0x0)) | (((~(v8350) & ~(v8354)) == 1) ? 0x1 : 0x0)) + (0x1 + v3324))
  t452 = zext<?>(v8461)
  t453 = extract<63:56>(v8520)
  t454 = extract<55:48>(v8520)
  t455 = extract<47:40>(v8520)
  t456 = extract<39:32>(v8520)
  t457 = extract<31:24>(v8520)
  t458 = extract<23:16>(v8520)
  t459 = extract<15:8>(v8520)
  t460 = extract<63:56>(v8769)
  t461 = extract<55:48>(v8769)
  t462 = extract<47:40>(v8769)
  t463 = extract<39:32>(v8769)
  t464 = extract<31:24>(v8769)
  t465 = extract<23:16>(v8769)
  t466 = extract<15:8>(v8769)
  t467 = ((((v7583 == 1) ? 0x1 : 0x0) & ((v7472 == 1) ? 0x1 : 0x0)) & v5365)
  t468 = zext<?>(v8851)
  t469 = (extract<31:0>(v8855) & v8852)
  t470 = extract<63:56>(v9178)
  t471 = extract<55:48>(v9178)
  t472 = extract<47:40>(v9178)
  t473 = extract<39:32>(v9178)
  t474 = extract<31:24>(v9178)
  t475 = extract<23:16>(v9178)
  t476 = extract<15:8>(v9178)
  t477 = extract<63:56>(v9136)
  t478 = extract<55:48>(v9136)
  t479 = extract<47:40>(v9136)
  t480 = extract<39:32>(v9136)
  t481 = extract<31:24>(v9136)
  t482 = extract<23:16>(v9136)
  t483 = extract<15:8>(v9136)
  t484 = extract<63:56>(v9158)
  t485 = extract<55:48>(v9158)
  t486 = extract<47:40>(v9158)
  t487 = extract<39:32>(v9158)
  t488 = extract<31:24>(v9158)
  t489 = extract<23:16>(v9158)
  t490 = extract<15:8>(v9158)
  t491 = extract<63:56>(v9162)
  t492 = extract<55:48>(v9162)
  t493 = extract<47:40>(v9162)
  t494 = extract<39:32>(v9162)
  t495 = extract<31:24>(v9162)
  t496 = extract<23:16>(v9162)
  t497 = extract<15:8>(v9162)
  t498 = extract<63:56>(v9182)
  t499 = extract<55:48>(v9182)
  t500 = extract<47:40>(v9182)
  t501 = extract<39:32>(v9182)
  t502 = extract<31:24>(v9182)
  t503 = extract<23:16>(v9182)
  t504 = extract<15:8>(v9182)
  t505 = extract<63:56>(v9246)
  t506 = extract<55:48>(v9246)
  t507 = extract<47:40>(v9246)
  t508 = extract<39:32>(v9246)
  t509 = extract<31:24>(v9246)
  t510 = extract<23:16>(v9246)
  t511 = extract<15:8>(v9246)
  t512 = extract<63:56>(v9192)
  t513 = extract<55:48>(v9192)
  t514 = extract<47:40>(v9192)
  t515 = extract<39:32>(v9192)
  t516 = extract<31:24>(v9192)
  t517 = extract<23:16>(v9192)
  t518 = extract<15:8>(v9192)
  t519 = extract<63:56>(v9170)
  t520 = extract<55:48>(v9170)
  t521 = extract<47:40>(v9170)
  t522 = extract<39:32>(v9170)
  t523 = extract<31:24>(v9170)
  t524 = extract<23:16>(v9170)
  t525 = extract<15:8>(v9170)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18021b919: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f37197: mov rbp, rsp
    rbp = v2770;

    // 0x180f371a1: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180f371ac: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180f371b8: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x180f371c0: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180f37209: mov rdx, r14
    rdx = v2880;

    // 0x180f3720c: sub rdx, rdi
    rdx = t1;

    // 0x180f3720f: mov rcx, rdx
    rcx = v2884;

    // 0x180f37212: mov r8, rdx
    r8 = v2884;

    // 0x180f37219: sub rcx, rax
    rcx = t2;

    // 0x180f37226: add rdx, rcx
    rdx = t3;

    // 0x180f37229: imul rdx, r15
    rdx = v2917;

    // 0x180f3722d: add rax, rdi
    rax = t4;

    // 0x180f37230: add rax, rdx
    rax = t5;

    // 0x180f3724d: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x180f37252: add rdx, rcx
    rdx = v2964;

    // 0x180f3725c: add rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180f3726b: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180f37277: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180f37286: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180f3728e: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180f3729d: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180f372ac: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180f372fb: mov rcx, r8
    rcx = v2894;

    // 0x180f372fe: sub rcx, rax
    rcx = t6;

    // 0x180f37301: mov rdx, rax
    rdx = v3114;

    // 0x180f37312: add rcx, rax
    rcx = t7;

    // 0x180f37315: imul rcx, r15
    rcx = v3146;

    // 0x180f37323: add rax, rdi
    rax = t8;

    // 0x180f37326: add rax, rdx
    rax = t9;

    // 0x180f37329: mov r10, rax
    r10 = v3168;

    // 0x180f37336: mov edx, edi
    rdx = t10;

    // 0x180f37338: and edx, r8d
    rdx = t11;

    // 0x180f3733e: lea edx, [rdi + 0x10]
    rdx = t12;

    // 0x180f37341: and edx, r8d
    rdx = t13;

    // 0x180f37344: mov r9, rdi
    r9 = v2818;

    // 0x180f37347: mov rax, rdi
    rax = v2818;

    // 0x180f3734e: shr r9, 0x1f
    r9 = t14;

    // 0x180f37352: mov edi, r9d
    rdi = t15;

    // 0x180f3735c: and edi, r8d
    rdi = t16;

    // 0x180f37367: setb dil
    rdi = t17;

    // 0x180f3736b: lea r8d, [rdi + r9]
    r8 = t18;

    // 0x180f3736f: mov r9, r8
    r9 = v3289;

    // 0x180f37372: shl r9, 0x1f
    r9 = t19;

    // 0x180f37376: or rdx, r9
    rdx = t20;

    // 0x180f37379: mov r9, rax
    r9 = v3222;

    // 0x180f3737c: shr r9, 0x3e
    r9 = t21;

    // 0x180f3738e: sete r8b
    r8 = t22;

    // 0x180f37392: and dil, r8b
    rdi = t23;

    // 0x180f37395: add dil, r9b
    rdi = t24;

    // 0x180f37398: movzx edi, dil
    rdi = t25;

    // 0x180f3739c: shl rdi, 0x3e
    rdi = t26;

    // 0x180f373aa: and rdx, r8
    rdx = t27;

    // 0x180f373ad: sub rdx, r14
    rdx = t28;

    // 0x180f373b0: add rdx, rdi
    rdx = t29;

    // 0x180f373bb: imul rdx, r15
    rdx = v3379;

    // 0x180f373c4: mov r11, r14
    r11 = v2880;

    // 0x180f373de: mov r9, rcx
    r9 = v3404;

    // 0x180f373e1: mov rdi, rcx
    rdi = v3404;

    // 0x180f373e4: xor r9, r8
    r9 = v3417;

    // 0x180f373eb: mov rcx, r9
    rcx = v3430;

    // 0x180f373f2: mov r10, r9
    r10 = v3430;

    // 0x180f37424: mov r8, rdi
    r8 = v3421;

    // 0x180f37427: xor r8, rdx
    r8 = v3499;

    // 0x180f3742e: mov rcx, r8
    rcx = v3510;

    // 0x180f37435: mov r14, r8
    r14 = v3510;

    // 0x180f3744d: mov rcx, r8
    rcx = v3550;

    // 0x180f37453: mov r11, rcx
    r11 = v3554;

    // 0x180f37456: mov rdx, rax
    rdx = v3469;

    // 0x180f37482: mov r14, rdi
    r14 = v3421;

    // 0x180f37485: mov rax, rdi
    rax = v3421;

    // 0x180f3748f: xor r14, r8
    r14 = v3610;

    // 0x180f37496: mov rcx, r14
    rcx = v3634;

    // 0x180f374a4: mov r12, r14
    r12 = v3634;

    // 0x180f374ab: shr r12, cl
    r12 = v3660;

    // 0x180f374ed: xor rax, r9
    rax = v3748;

    // 0x180f374f4: mov rcx, rax
    rcx = v3757;

    // 0x180f374fb: mov r12, rax
    r12 = v3757;

    // 0x180f37534: mov r9, rax
    r9 = v3838;

    // 0x180f3755c: add rdx, r11
    rdx = v3562;

    // 0x180f3755f: imul rdx, r15
    rdx = v3878;

    // 0x180f37588: mov r8, rsi
    r8 = v3914;

    // 0x180f3759c: add rdx, r11
    rdx = v3562;

    // 0x180f3759f: imul rdx, r15
    rdx = v3946;

    // 0x180f3760c: add rdx, r11
    rdx = v3562;

    // 0x180f3760f: imul rdx, r15
    rdx = v4081;

    // 0x180f37613: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2818;

    // 0x180f3761b: mov rsi, rax
    rsi = v3890;

    // 0x180f3763f: add rdx, r11
    rdx = v3562;

    // 0x180f37642: imul rdx, r15
    rdx = v4139;

    // 0x180f37681: add rdx, r11
    rdx = v3562;

    // 0x180f37684: imul rdx, r15
    rdx = v4217;

    // 0x180f376bc: add rdx, r11
    rdx = v3562;

    // 0x180f376c3: imul rdx, r15
    rdx = v4304;

    // 0x180f376ec: mov rbx, r10
    rbx = v3912;

    // 0x180f376ef: sub rbx, rdi
    rbx = t30;

    // 0x180f376f6: sub rbx, qword ptr [rbp - 0x18]
    rbx = t31;

    // 0x180f37704: add rbx, rax
    rbx = t32;

    // 0x180f3770b: add rcx, r11
    rcx = v3562;

    // 0x180f3770e: imul rcx, r15
    rcx = v4419;

    // 0x180f37723: mov rax, qword ptr [rbp - 0x90]
    rax = v3099;

    // 0x180f3772d: mov r8, qword ptr [rbp - 0x78]
    r8 = v3387;

    // 0x180f37749: mov r12, rax
    r12 = v4448;

    // 0x180f37750: mov r14, r8
    r14 = v4452;

    // 0x180f3777a: or r11, rdx
    r11 = v4569;

    // 0x180f37780: mov rdx, rax
    rdx = v4448;

    // 0x180f377e2: or r11, rcx
    r11 = v4748;

    // 0x180f377ef: mov rdx, r11
    rdx = v4764;

    // 0x180f377f2: xor rdx, r9
    rdx = v4771;

    // 0x180f377f9: mov rcx, rdx
    rcx = v4782;

    // 0x180f37800: mov rax, rdx
    rax = v4782;

    // 0x180f37814: mov rdi, r11
    rdi = v4764;

    // 0x180f37817: xor rdi, rsi
    rdi = v4811;

    // 0x180f3781e: mov rcx, rdi
    rcx = v4822;

    // 0x180f37825: mov r13, rdi
    r13 = v4822;

    // 0x180f37857: mov rsi, r11
    rsi = v4764;

    // 0x180f3785a: xor rsi, rax
    rsi = v4889;

    // 0x180f37861: mov rcx, rsi
    rcx = v4900;

    // 0x180f37868: mov rdi, rsi
    rdi = v4900;

    // 0x180f3788b: or rcx, rdx
    rcx = v4882;

    // 0x180f3789b: mov rsi, r11
    rsi = v4764;

    // 0x180f3789e: xor rsi, rdx
    rsi = v4972;

    // 0x180f378a5: mov rcx, rsi
    rcx = v4983;

    // 0x180f378ac: mov rdi, rsi
    rdi = v4983;

    // 0x180f378d7: mov rdx, rcx
    rdx = v5044;

    // 0x180f378e8: mov r10, qword ptr [rbp - 0x48]
    r10 = v2820;

    // 0x180f378ef: mov r14, qword ptr [rbp - 0x30]
    r14 = v3930;

    // 0x180f37903: mov rax, rdx
    rax = v5051;

    // 0x180f37906: imul rax, rbx
    rax = v4407;

    // 0x180f3790a: mov r8, qword ptr [rbp - 0x20]
    r8 = v3845;

    // 0x180f37912: add rcx, rbx
    rcx = v4407;

    // 0x180f37918: add rax, qword ptr [rbp - 0x40]
    rax = t33;

    // 0x180f37920: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4205;

    // 0x180f37927: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3099;

    // 0x180f3792e: sub rdx, rsi
    rdx = v5135;

    // 0x180f37935: add rdx, rsi
    rdx = v5137;

    // 0x180f37949: mov r9, qword ptr [rbp - 0x80]
    r9 = v2884;

    // 0x180f3794d: mov rcx, r9
    rcx = v5179;

    // 0x180f37950: sub rcx, rax
    rcx = t34;

    // 0x180f3795d: add rdx, rcx
    rdx = t35;

    // 0x180f37960: imul rdx, r15
    rdx = v5193;

    // 0x180f37964: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2818;

    // 0x180f37968: add rax, rsi
    rax = t36;

    // 0x180f3796b: add rax, rdx
    rax = t37;

    // 0x180f379c3: mov rcx, r9
    rcx = v5179;

    // 0x180f379c6: sub rcx, rax
    rcx = t38;

    // 0x180f379d3: add rbx, rsi
    rbx = t39;

    // 0x180f379d6: add rbx, rax
    rbx = t40;

    // 0x180f379d9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4378;

    // 0x180f379dd: sub rdx, rax
    rdx = t41;

    // 0x180f379ea: add rcx, rax
    rcx = t42;

    // 0x180f379ed: add rdx, rax
    rdx = t43;

    // 0x180f379f8: imul rcx, r15
    rcx = v5330;

    // 0x180f37a04: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3562;

    // 0x180f37a08: add r12, rdx
    r12 = v5378;

    // 0x180f37a0b: imul r12, r15
    r12 = v5380;

    // 0x180f37a29: add r14, rdx
    r14 = v5378;

    // 0x180f37a2c: imul r14, r15
    r14 = v5431;

    // 0x180f37a4a: mov r12, rdi
    r12 = v5225;

    // 0x180f37a4d: mov r15, rdi
    r15 = v5225;

    // 0x180f37a5e: mov r10, rcx
    r10 = v5372;

    // 0x180f37a8c: or rsi, r12
    rsi = v5598;

    // 0x180f37a92: mov r12, r15
    r12 = v5494;

    // 0x180f37aec: or rsi, r9
    rsi = v5755;

    // 0x180f37af9: mov rdx, rsi
    rdx = v5762;

    // 0x180f37afc: xor rdx, rax
    rdx = v5769;

    // 0x180f37b03: mov rcx, rdx
    rcx = v5780;

    // 0x180f37b0a: mov rdi, rdx
    rdi = v5780;

    // 0x180f37b21: mov r9, rsi
    r9 = v5762;

    // 0x180f37b24: xor r9, rdx
    r9 = v5816;

    // 0x180f37b2b: mov rcx, r9
    rcx = v5827;

    // 0x180f37b32: mov r10, r9
    r10 = v5827;

    // 0x180f37b6a: mov r9, rsi
    r9 = v5762;

    // 0x180f37b6d: xor r9, rdx
    r9 = v5907;

    // 0x180f37b74: mov rcx, r9
    rcx = v5918;

    // 0x180f37b7b: mov r10, r9
    r10 = v5918;

    // 0x180f37ba7: or rcx, rax
    rcx = v5887;

    // 0x180f37bb7: mov r9, rsi
    r9 = v5762;

    // 0x180f37bba: xor r9, rax
    r9 = v6010;

    // 0x180f37bc1: mov rcx, r9
    rcx = v6021;

    // 0x180f37bc8: mov r10, r9
    r10 = v6021;

    // 0x180f37c09: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2820;

    // 0x180f37c10: mov r8, qword ptr [rbp - 0x30]
    r8 = v3930;

    // 0x180f37c24: mov rax, r15
    rax = v6107;

    // 0x180f37c27: mov r10, qword ptr [rbp - 0x10]
    r10 = v5338;

    // 0x180f37c2b: imul rax, r10
    rax = v6147;

    // 0x180f37c2f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3845;

    // 0x180f37c37: add r9, r10
    r9 = v6147;

    // 0x180f37c41: add rax, rbx
    rax = t44;

    // 0x180f37c58: mov r9, rcx
    r9 = v6116;

    // 0x180f37c68: mov r12, rcx
    r12 = v6218;

    // 0x180f37c9d: xor rsi, rax
    rsi = v6270;

    // 0x180f37ca4: mov rcx, rsi
    rcx = v6279;

    // 0x180f37cab: mov r10, rsi
    r10 = v6279;

    // 0x180f37cb5: add r8, qword ptr [rbp - 0x38]
    r8 = v3562;

    // 0x180f37ccd: xor r11, rdx
    r11 = v6334;

    // 0x180f37cd4: mov rcx, r11
    rcx = v6343;

    // 0x180f37cdb: mov rax, r11
    rax = v6343;

    // 0x180f37d00: mov rdx, rax
    rdx = v6383;

    // 0x180f37d03: sub rdx, rcx
    rdx = v6404;

    // 0x180f37d18: add r14, rcx
    r14 = v6400;

    // 0x180f37d25: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5225;

    // 0x180f37d29: mov rsi, rbx
    rsi = v6438;

    // 0x180f37d2c: xor rsi, rdx
    rsi = v6436;

    // 0x180f37d33: mov rcx, rsi
    rcx = v6449;

    // 0x180f37d3a: mov rdi, rsi
    rdi = v6449;

    // 0x180f37d51: mov r11, rbx
    r11 = v6438;

    // 0x180f37d54: xor r11, r9
    r11 = v6485;

    // 0x180f37d5b: mov rcx, r11
    rcx = v6496;

    // 0x180f37d62: mov rsi, r11
    rsi = v6496;

    // 0x180f37d84: mov r9, rbx
    r9 = v6438;

    // 0x180f37d87: xor r9, rdx
    r9 = v6547;

    // 0x180f37d8e: mov rcx, r9
    rcx = v6558;

    // 0x180f37d95: mov r11, r9
    r11 = v6558;

    // 0x180f37dc3: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2869;

    // 0x180f37dc7: mov r9, qword ptr [rbp - 0x10]
    r9 = v6167;

    // 0x180f37dd3: sub r12, rbx
    r12 = v6226;

    // 0x180f37dd6: imul r12, rdx
    r12 = v6642;

    // 0x180f37dda: add r12, rbx
    r12 = v6650;

    // 0x180f37de4: mov r9, rbx
    r9 = v6438;

    // 0x180f37de7: imul r8, rdx
    r8 = v6308;

    // 0x180f37df2: mov r8, qword ptr [rbp - 0x48]
    r8 = v2820;

    // 0x180f37e24: mov r11, rbx
    r11 = v6438;

    // 0x180f37e27: xor r11, rsi
    r11 = v6749;

    // 0x180f37e2e: mov rcx, r11
    rcx = v6760;

    // 0x180f37e35: mov rbx, r11
    rbx = v6760;

    // 0x180f37e46: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5388;

    // 0x180f37e6f: mov rbx, rsi
    rbx = v6837;

    // 0x180f37e7c: mov r11, r9
    r11 = v6673;

    // 0x180f37e7f: xor r11, rsi
    r11 = v6841;

    // 0x180f37e86: mov rcx, r11
    rcx = v6852;

    // 0x180f37e8d: mov r9, r11
    r9 = v6852;

    // 0x180f37ea7: mov rsi, r8
    rsi = v6690;

    // 0x180f37ec5: sub rax, r14
    rax = v6936;

    // 0x180f37ecf: sub r9, r14
    r9 = v6910;

    // 0x180f37eef: mov rbx, rcx
    rbx = v6958;

    // 0x180f37ef2: sub rbx, rdi
    rbx = v7028;

    // 0x180f37ef5: imul rbx, r15
    rbx = v7030;

    // 0x180f37ef9: add r14, rdi
    r14 = v7006;

    // 0x180f37f06: sub r15, r14
    r15 = v7050;

    // 0x180f37f16: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3421;

    // 0x180f37f1d: xor rdx, rax
    rdx = v7068;

    // 0x180f37f24: mov rcx, rdx
    rcx = v7079;

    // 0x180f37f2b: mov r11, rdx
    r11 = v7079;

    // 0x180f37f45: mov r13, r8
    r13 = v6690;

    // 0x180f37f48: mov r8, qword ptr [rbp - 0x50]
    r8 = v2869;

    // 0x180f37f56: imul r15, rax
    r15 = v7060;

    // 0x180f37f61: sub r11, r14
    r11 = v7119;

    // 0x180f37f81: mov r9, qword ptr [rbp - 0x58]
    r9 = v2818;

    // 0x180f37f85: mov rdx, r9
    rdx = v7201;

    // 0x180f37f88: xor rdx, r11
    rdx = t45;

    // 0x180f37f8b: imul rdx, r11
    rdx = t46;

    // 0x180f37f8f: mov rcx, rdx
    rcx = v7212;

    // 0x180f37f92: shr rcx, 0x3c
    rcx = t47;

    // 0x180f37f96: mov rax, rdx
    rax = v7212;

    // 0x180f37f99: shr rax, 0x20
    rax = t48;

    // 0x180f37f9d: shr rax, cl
    rax = t49;

    // 0x180f37fa0: xor rax, rdx
    rax = t50;

    // 0x180f37fad: mov rdx, r9
    rdx = v7201;

    // 0x180f37fb0: xor rdx, r10
    rdx = t51;

    // 0x180f37fb3: imul rdx, r10
    rdx = t52;

    // 0x180f37fb7: mov rcx, rdx
    rcx = v7259;

    // 0x180f37fba: shr rcx, 0x3c
    rcx = t53;

    // 0x180f37fbe: mov rsi, rdx
    rsi = v7259;

    // 0x180f37fc1: shr rsi, 0x20
    rsi = t54;

    // 0x180f37fc5: shr rsi, cl
    rsi = t55;

    // 0x180f37fc8: imul rax, r11
    rax = t56;

    // 0x180f37fcc: xor rsi, rdx
    rsi = t57;

    // 0x180f37fcf: imul rsi, r10
    rsi = t58;

    // 0x180f37fdf: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3845;

    // 0x180f37fee: xor rax, rsi
    rax = t59;

    // 0x180f38001: sete r11b
    r11 = t60;

    // 0x180f38016: mov rdx, r9
    rdx = v7201;

    // 0x180f38019: mov r10, r9
    r10 = v7201;

    // 0x180f3801c: xor rdx, rax
    rdx = t61;

    // 0x180f3801f: imul rdx, rax
    rdx = t62;

    // 0x180f38023: mov rcx, rdx
    rcx = v7390;

    // 0x180f38026: shr rcx, 0x3c
    rcx = t63;

    // 0x180f3802a: mov r8, rdx
    r8 = v7390;

    // 0x180f3802d: shr r8, 0x20
    r8 = t64;

    // 0x180f38031: shr r8, cl
    r8 = t65;

    // 0x180f38034: mov cl, byte ptr [rbp - 1]
    rcx = t66;

    // 0x180f3803e: mov r9, qword ptr [rbp - 0x70]
    r9 = v5439;

    // 0x180f38046: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6627;

    // 0x180f3804a: mov r9, qword ptr [rbp - 0x138]
    r9 = v6186;

    // 0x180f38051: mov r13, qword ptr [rbp - 0x120]
    r13 = v6654;

    // 0x180f3805c: xor r8, rdx
    r8 = t67;

    // 0x180f3805f: imul r8, rax
    r8 = t68;

    // 0x180f38063: xor r8, rsi
    r8 = t69;

    // 0x180f38073: sete al
    rax = t70;

    // 0x180f38083: mov rdx, r10
    rdx = v7381;

    // 0x180f38086: xor rdx, r9
    rdx = t71;

    // 0x180f38089: imul rdx, r9
    rdx = t72;

    // 0x180f3808d: mov rcx, rdx
    rcx = v7491;

    // 0x180f38090: shr rcx, 0x3c
    rcx = t73;

    // 0x180f38094: mov r8, rdx
    r8 = v7491;

    // 0x180f38097: shr r8, 0x20
    r8 = t74;

    // 0x180f3809b: shr r8, cl
    r8 = t75;

    // 0x180f3809e: mov rcx, qword ptr [rbp - 0x130]
    rcx = v6675;

    // 0x180f380b7: xor r8, rdx
    r8 = t76;

    // 0x180f380ba: imul r8, r9
    r8 = t77;

    // 0x180f380be: mov r9d, r11d
    r9 = t78;

    // 0x180f380c1: and r9b, al
    r9 = t79;

    // 0x180f380c4: and r9b, byte ptr [rbp - 0x50]
    r9 = t80;

    // 0x180f380c8: xor r8, rsi
    r8 = t81;

    // 0x180f380db: sete r11b
    r11 = t82;

    // 0x180f380e9: mov rdx, r10
    rdx = v7381;

    // 0x180f380ec: xor rdx, rax
    rdx = t83;

    // 0x180f380ef: imul rdx, rax
    rdx = t84;

    // 0x180f380f3: mov rcx, rdx
    rcx = v7598;

    // 0x180f380f6: shr rcx, 0x3c
    rcx = t85;

    // 0x180f380fa: mov r8, rdx
    r8 = v7598;

    // 0x180f380fd: shr r8, 0x20
    r8 = t86;

    // 0x180f38101: shr r8, cl
    r8 = t87;

    // 0x180f38104: xor r8, rdx
    r8 = t88;

    // 0x180f38107: imul r8, rax
    r8 = t89;

    // 0x180f3810b: xor r8, rsi
    r8 = t90;

    // 0x180f3810e: sub r8, r14
    r8 = v7638;

    // 0x180f38111: sub r8, rbx
    r8 = t91;

    // 0x180f38114: mov rcx, qword ptr [rbp - 0x118]
    rcx = v7150;

    // 0x180f3811b: sub r8, rcx
    r8 = t92;

    // 0x180f3811e: sub r8, r15
    r8 = v7663;

    // 0x180f3812b: add rax, r8
    rax = t93;

    // 0x180f3812e: add rdi, qword ptr [rbp - 0xb0]
    rdi = v2792;

    // 0x180f3813b: add rdi, r15
    rdi = v7705;

    // 0x180f3814b: movzx r14d, r9b
    r14 = t94;

    // 0x180f3814f: and r14d, r11d
    r14 = t95;

    // 0x180f38152: imul rax, r14
    rax = t96;

    // 0x180f38156: add rcx, rax
    rcx = t97;

    // 0x180f3815d: mov rax, qword ptr [rbp - 0xf8]
    rax = v3719;

    // 0x180f3816a: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2839;

    // 0x180f38181: or r9, r14
    r9 = t98;

    // 0x180f38184: mov rax, qword ptr [rbp - 0xa8]
    rax = v2966;

    // 0x180f3818b: imul rax, r9
    rax = t99;

    // 0x180f3818f: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4205;

    // 0x180f38196: add rax, r8
    rax = v7813;

    // 0x180f381a0: lea edx, [r10 + 0x50]
    rdx = t100;

    // 0x180f381a9: and edx, eax
    rdx = t101;

    // 0x180f381ae: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3235;

    // 0x180f381b5: adc ecx, 0
    rcx = t102;

    // 0x180f381b8: mov esi, ecx
    rsi = t102;

    // 0x180f381ba: shl rcx, 0x1f
    rcx = t103;

    // 0x180f381be: or rdx, rcx
    rdx = t104;

    // 0x180f381c1: and esi, eax
    rsi = t105;

    // 0x180f381cc: mov rax, qword ptr [rbp - 0xe0]
    rax = v3309;

    // 0x180f381d3: mov ecx, eax
    rcx = t106;

    // 0x180f381d5: adc cl, 0
    rcx = t107;

    // 0x180f381d8: movzx ecx, cl
    rcx = t108;

    // 0x180f381db: shl rcx, 0x3e
    rcx = t109;

    // 0x180f381e9: and rdx, rax
    rdx = t110;

    // 0x180f381ec: or rdx, rcx
    rdx = t111;

    // 0x180f381ef: mov rcx, rdx
    rcx = v7937;

    // 0x180f381f2: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3004;

    // 0x180f381f9: sub rcx, rsi
    rcx = t112;

    // 0x180f381fc: mov r13, qword ptr [rbp - 0x128]
    r13 = v7132;

    // 0x180f38203: imul rcx, r13
    rcx = v7948;

    // 0x180f38207: mov rax, qword ptr [rbp - 0x98]
    rax = v3469;

    // 0x180f3820e: sub rax, rsi
    rax = t113;

    // 0x180f38211: sub rax, rcx
    rax = t114;

    // 0x180f38214: mov r12, qword ptr [rbp - 0x20]
    r12 = v7318;

    // 0x180f3821c: add rax, rcx
    rax = v7958;

    // 0x180f3821f: add rsi, rax
    rsi = t115;

    // 0x180f38222: neg rax
    rax = t116;

    // 0x180f38225: imul rax, r14
    rax = t117;

    // 0x180f38229: add rax, rsi
    rax = t118;

    // 0x180f38241: mov rax, qword ptr [rbp - 0x170]
    rax = v3017;

    // 0x180f38248: sub rax, rcx
    rax = t119;

    // 0x180f38255: add rsi, rax
    rsi = t120;

    // 0x180f38265: imul rsi, r9
    rsi = t121;

    // 0x180f38269: add rdi, rsi
    rdi = t122;

    // 0x180f3826c: imul r9, qword ptr [rbp - 0x178]
    r9 = t123;

    // 0x180f38274: add r9, r8
    r9 = v8084;

    // 0x180f38277: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3421;

    // 0x180f3827e: mov r8, rbx
    r8 = v8096;

    // 0x180f3828b: xor r8, rax
    r8 = v8100;

    // 0x180f38292: mov rcx, r8
    rcx = v8109;

    // 0x180f38299: mov rsi, r8
    rsi = v8109;

    // 0x180f382b0: xor rbx, r8
    rbx = v8145;

    // 0x180f382b7: mov rcx, rbx
    rcx = v8154;

    // 0x180f382be: mov r15, rbx
    r15 = v8154;

    // 0x180f382f0: mov rax, qword ptr [rbp - 0x190]
    rax = v3032;

    // 0x180f382f7: sub rdx, rax
    rdx = t124;

    // 0x180f382fa: imul rdx, r13
    rdx = v8226;

    // 0x180f382fe: add rax, rdx
    rax = t125;

    // 0x180f38301: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2818;

    // 0x180f38305: add ecx, r8d
    rcx = t126;

    // 0x180f38308: and ecx, r10d
    rcx = t127;

    // 0x180f3830b: mov rsi, r8
    rsi = v8216;

    // 0x180f38317: seta bl
    rbx = t128;

    // 0x180f3831a: add esi, ebx
    rsi = t129;

    // 0x180f3831c: mov r15, qword ptr [rbp - 0xe8]
    r15 = v3235;

    // 0x180f38323: add r15d, esi
    r15 = t130;

    // 0x180f38326: and r10d, r15d
    r10 = t131;

    // 0x180f38329: shl r15, 0x1f
    r15 = t132;

    // 0x180f3832d: or rcx, r15
    rcx = t133;

    // 0x180f38334: add r8b, byte ptr [rbp - 0xe0]
    r8 = t134;

    // 0x180f3833f: mov r15, qword ptr [rbp - 0x158]
    r15 = v2673;

    // 0x180f38346: mov r10, qword ptr [rbp - 0x10]
    r10 = v7747;

    // 0x180f3834d: mov r10, qword ptr [rbp - 0xa8]
    r10 = v7819;

    // 0x180f38358: mov r10, qword ptr [rbp - 0x98]
    r10 = v8014;

    // 0x180f38371: seta dil
    rdi = t135;

    // 0x180f3837b: sete sil
    rsi = t136;

    // 0x180f3837f: and bl, sil
    rbx = t137;

    // 0x180f38382: or bl, dil
    rbx = t138;

    // 0x180f38385: add bl, r8b
    rbx = t139;

    // 0x180f38392: and rcx, rsi
    rcx = t140;

    // 0x180f38395: movzx esi, bl
    rsi = t141;

    // 0x180f38398: shl rsi, 0x3e
    rsi = t142;

    // 0x180f3839c: sub rcx, rax
    rcx = t143;

    // 0x180f3839f: add rcx, rsi
    rcx = t144;

    // 0x180f383a6: add rax, rcx
    rax = v8238;

    // 0x180f383a9: add rcx, rdx
    rcx = v8234;

    // 0x180f383ac: neg rcx
    rcx = t145;

    // 0x180f383af: imul rcx, r14
    rcx = t146;

    // 0x180f383b3: add rcx, rax
    rcx = t147;

    // 0x180f383bd: mov rax, qword ptr [rbp - 0x78]
    rax = v5981;

    // 0x180f383c1: or rax, qword ptr [rbp - 0x150]
    rax = v6092;

    // 0x180f383c8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5894;

    // 0x180f383cc: or rcx, rax
    rcx = v8541;

    // 0x180f383cf: or rcx, qword ptr [rbp - 0x18]
    rcx = v5044;

    // 0x180f383d3: mov rax, qword ptr [rbp - 0x90]
    rax = v3099;

    // 0x180f383da: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5225;

    // 0x180f383de: sub rdx, rax
    rdx = v8566;

    // 0x180f383e5: mov rdx, rcx
    rdx = v8576;

    // 0x180f383e8: mov rdi, qword ptr [rbp - 0x148]
    rdi = v6218;

    // 0x180f383ef: sub rdi, rax
    rdi = v8582;

    // 0x180f383f2: add rcx, rax
    rcx = v8564;

    // 0x180f383f5: sub rdi, rdx
    rdi = v8584;

    // 0x180f383f8: mov r8, qword ptr [rbp - 0x68]
    r8 = v6881;

    // 0x180f383fc: mov rdx, r8
    rdx = v8608;

    // 0x180f383ff: or rdx, r13
    rdx = v7956;

    // 0x180f38402: mov r10, qword ptr [rbp - 0x60]
    r10 = v7010;

    // 0x180f38409: mov rsi, qword ptr [rbp - 0x198]
    rsi = v3045;

    // 0x180f38410: sub rsi, rcx
    rsi = v8628;

    // 0x180f38417: add rcx, rdx
    rcx = v8638;

    // 0x180f3841a: sub rdi, rdx
    rdi = v8600;

    // 0x180f3841d: sub rsi, rdx
    rsi = v8630;

    // 0x180f38424: add rcx, rdi
    rcx = v8666;

    // 0x180f38427: sub rsi, rdi
    rsi = v8658;

    // 0x180f3842e: add rsi, rcx
    rsi = v8670;

    // 0x180f38438: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v3058;

    // 0x180f3843f: mov rcx, rsi
    rcx = v8709;

    // 0x180f38442: and rcx, 0xffffffffffffff00
    rcx = t148;

    // 0x180f38449: add rcx, qword ptr [rbp - 0xa0]
    rcx = v8713;

    // 0x180f38450: mov rdx, qword ptr [rbp - 0x110]
    rdx = v2839;

    // 0x180f3845f: mov rdi, qword ptr [rbp - 0x70]
    rdi = v7791;

    // 0x180f38466: sub rsi, rcx
    rsi = t149;

    // 0x180f3846d: or rax, r14
    rax = v7736;

    // 0x180f38470: imul rax, rsi
    rax = t150;

    // 0x180f38474: add rax, rcx
    rax = t151;

    // 0x180f3847e: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v3084;

    // 0x180f38496: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v3071;

    // 0x180f384b0: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3597;

    // 0x180f384be: and r11b, byte ptr [rbp - 1]
    r11 = t152;

    // 0x180f384c2: and r11b, byte ptr [rbp - 0x50]
    r11 = t153;

    // 0x180f384c6: movzx r11d, r11b
    r11 = t154;

    // 0x180f384ca: mov rax, qword ptr [rbp - 0x140]
    rax = v7364;

    // 0x180f384d1: and eax, r11d
    rax = t155;

    // 0x180f384d4: or rax, rdx
    rax = v8858;

    // 0x180f384d7: or rax, qword ptr [rbp - 0xf8]
    rax = t156;

    // 0x180f384de: or rax, rdi
    rax = t157;

    // 0x180f384e8: add rdx, rsi
    rdx = v8886;

    // 0x180f384eb: add rax, qword ptr [rbp - 0x180]
    rax = v3987;

    // 0x180f38519: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6958;

    // 0x180f3851d: sub rcx, rax
    rcx = v8955;

    // 0x180f38520: imul rcx, r10
    rcx = v8957;

    // 0x180f38524: mov rdx, rcx
    rdx = v8965;

    // 0x180f38527: add rax, qword ptr [rbp - 0xb0]
    rax = v2792;

    // 0x180f3854f: imul rax, r13
    rax = v9008;

    // 0x180f38564: imul rdx, r13
    rdx = v9016;

    // 0x180f38579: sub rdx, rcx
    rdx = v9024;

    // 0x180f3857c: mov rsi, rdx
    rsi = v9042;

    // 0x180f3858c: imul rdx, r14
    rdx = t158;

    // 0x180f38597: add rax, rcx
    rax = v9066;

    // 0x180f3859a: add rax, rdx
    rax = t159;

    // 0x180f385a7: add rcx, rax
    rcx = t160;

    // 0x180f385aa: add rcx, qword ptr [rbp - 0x10]
    rcx = t161;

    // 0x180f385ae: mov r12, r15
    r12 = v8356;

    // 0x180f385b8: pop rbp
    rbp = v2057;

    // 0x1803b65c9: mov rsp, r12
    rsp = v9108;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8371;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8384;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8076;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8088;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8520;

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

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8690;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8769;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18002d762: mov rsi, rcx
    rsi = v9150;

    // 0x18002d778: mov rcx, rdi
    rcx = v9257;

    // 0x180198c48: mov r14, rcx
    r14 = v9259;

    // 0x180198c73: mov rdx, rcx
    rdx = v9259;

    // 0x180198c7a: mov r12, rdx
    r12 = v9400;

    // 0x180198c81: mov rcx, rdx
    rcx = v9400;

    // 0x180198c92: xor r12, r14
    r12 = 0x9c6089b48d0c46af;

    // 0x180198cc9: mov r15, qword ptr [rdx + rax]
    r15 = 0x0;

    // 0x180198cd8: neg r13
    r13 = 0x5ccad2647c1e8892;

    // 0x180198cfa: xor rdi, rax
    rdi = 0x8b9895ff4e87db2b;

    // 0x180198d10: mov r8, rdi
    r8 = v9514;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef20;

    // 0x18000fb79: mov r11, rdx
    r11 = v9497;

    // 0x18000fb7c: mov r9, rcx
    r9 = v9463;

    // 0x18000fb89: mov rdx, r8
    rdx = v9546;

    // 0x18000fb90: mov r10, rdx
    r10 = v9604;

    // 0x18000fb97: mov rcx, rdx
    rcx = v9604;

    // 0x18000fbc3: xor rcx, rax
    rcx = 0x1;

    // 0x18000fbde: xor r8, rax
    r8 = 0x3;

    // 0x18000fbf9: xor rsi, rax
    rsi = 0x2;

    // 0x18000fbfc: mov r10, rcx
    r10 = v9659;

    // 0x18000fc04: mov rax, r10
    rax = v9696;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t162;
    *(uint8_t*)0x7fff001fee4e = t163;
    *(uint8_t*)0x7fff001fee4d = t164;
    *(uint8_t*)0x7fff001fee4c = t165;
    *(uint8_t*)0x7fff001fee4b = t166;
    *(uint8_t*)0x7fff001fee4a = t167;
    *(uint8_t*)0x7fff001fee49 = t168;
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
    *(uint8_t*)0x7fff001fee7f = t169;
    *(uint8_t*)0x7fff001fee7e = t170;
    *(uint8_t*)0x7fff001fee7d = t171;
    *(uint8_t*)0x7fff001fee7c = t172;
    *(uint8_t*)0x7fff001fee7b = t173;
    *(uint8_t*)0x7fff001fee7a = t174;
    *(uint8_t*)0x7fff001fee79 = t175;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t176;
    *(uint8_t*)0x7fff001fee26 = t177;
    *(uint8_t*)0x7fff001fee25 = t178;
    *(uint8_t*)0x7fff001fee24 = t179;
    *(uint8_t*)0x7fff001fee23 = t180;
    *(uint8_t*)0x7fff001fee22 = t181;
    *(uint8_t*)0x7fff001fee21 = t182;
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
    *(uint8_t*)0x7fff001feebf = t183;
    *(uint8_t*)0x7fff001feebe = t184;
    *(uint8_t*)0x7fff001feebd = t185;
    *(uint8_t*)0x7fff001feebc = t186;
    *(uint8_t*)0x7fff001feebb = t187;
    *(uint8_t*)0x7fff001feeba = t188;
    *(uint8_t*)0x7fff001feeb9 = t189;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t190;
    *(uint8_t*)0x7fff001feec6 = t191;
    *(uint8_t*)0x7fff001feec5 = t192;
    *(uint8_t*)0x7fff001feec4 = t193;
    *(uint8_t*)0x7fff001feec3 = t194;
    *(uint8_t*)0x7fff001feec2 = t195;
    *(uint8_t*)0x7fff001feec1 = t196;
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
    *(uint8_t*)0x7fff001feee7 = t197;
    *(uint8_t*)0x7fff001feee6 = t198;
    *(uint8_t*)0x7fff001feee5 = t199;
    *(uint8_t*)0x7fff001feee4 = t200;
    *(uint8_t*)0x7fff001feee3 = t201;
    *(uint8_t*)0x7fff001feee2 = t202;
    *(uint8_t*)0x7fff001feee1 = t203;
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
    *(uint8_t*)0x7fff001feeff = t204;
    *(uint8_t*)0x7fff001feefe = t205;
    *(uint8_t*)0x7fff001feefd = t206;
    *(uint8_t*)0x7fff001feefc = t207;
    *(uint8_t*)0x7fff001feefb = t208;
    *(uint8_t*)0x7fff001feefa = t209;
    *(uint8_t*)0x7fff001feef9 = t210;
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
    *(uint8_t*)0x7fff001fef0f = t211;
    *(uint8_t*)0x7fff001fef0e = t212;
    *(uint8_t*)0x7fff001fef0d = t213;
    *(uint8_t*)0x7fff001fef0c = t214;
    *(uint8_t*)0x7fff001fef0b = t215;
    *(uint8_t*)0x7fff001fef0a = t216;
    *(uint8_t*)0x7fff001fef09 = t217;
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
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t218;
    *(uint8_t*)0x7fff001fef36 = t219;
    *(uint8_t*)0x7fff001fef35 = t220;
    *(uint8_t*)0x7fff001fef34 = t221;
    *(uint8_t*)0x7fff001fef33 = t222;
    *(uint8_t*)0x7fff001fef32 = t223;
    *(uint8_t*)0x7fff001fef31 = t224;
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
    *(uint8_t*)0x7fff001fef67 = t225;
    *(uint8_t*)0x7fff001fef66 = t226;
    *(uint8_t*)0x7fff001fef65 = t227;
    *(uint8_t*)0x7fff001fef64 = t228;
    *(uint8_t*)0x7fff001fef63 = t229;
    *(uint8_t*)0x7fff001fef62 = t230;
    *(uint8_t*)0x7fff001fef61 = t231;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t232;
    *(uint8_t*)0x7fff001fef7e = t233;
    *(uint8_t*)0x7fff001fef7d = t234;
    *(uint8_t*)0x7fff001fef7c = t235;
    *(uint8_t*)0x7fff001fef7b = t236;
    *(uint8_t*)0x7fff001fef7a = t237;
    *(uint8_t*)0x7fff001fef79 = t238;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t239;
    *(uint8_t*)0x7fff001fefbe = t240;
    *(uint8_t*)0x7fff001fefbd = t241;
    *(uint8_t*)0x7fff001fefbc = t242;
    *(uint8_t*)0x7fff001fefbb = t243;
    *(uint8_t*)0x7fff001fefba = t244;
    *(uint8_t*)0x7fff001fefb9 = t245;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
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

    // 0x1803bf6bd: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18021b92a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18021b93b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180f37196: push rbp
    *(uint8_t*)0x7fff001fee37 = t239;
    *(uint8_t*)0x7fff001fee36 = t240;
    *(uint8_t*)0x7fff001fee35 = t241;
    *(uint8_t*)0x7fff001fee34 = t242;
    *(uint8_t*)0x7fff001fee33 = t243;
    *(uint8_t*)0x7fff001fee32 = t244;
    *(uint8_t*)0x7fff001fee31 = t245;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f371a5: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x180f371b1: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xb6;
    *(uint64_t*)0x7fff001fed28 = v2805;

    // 0x180f371d4: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb6a519a2fc0e30d;

    // 0x180f371da: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2839;

    // 0x180f371ee: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb6a519a2fc0e30e;

    // 0x180f37215: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t246;
    *(uint8_t*)0x7fff001fedb6 = t247;
    *(uint8_t*)0x7fff001fedb5 = t248;
    *(uint8_t*)0x7fff001fedb4 = t249;
    *(uint8_t*)0x7fff001fedb3 = t250;
    *(uint8_t*)0x7fff001fedb2 = t251;
    *(uint8_t*)0x7fff001fedb1 = t252;
    *(uint64_t*)0x7fff001fedb0 = v2884;

    // 0x180f37255: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t253;
    *(uint8_t*)0x7fff001fed8e = t254;
    *(uint8_t*)0x7fff001fed8d = t255;
    *(uint8_t*)0x7fff001fed8c = t256;
    *(uint8_t*)0x7fff001fed8b = t257;
    *(uint8_t*)0x7fff001fed8a = t258;
    *(uint8_t*)0x7fff001fed89 = t259;
    *(uint64_t*)0x7fff001fed88 = v2966;

    // 0x180f37264: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t260;
    *(uint8_t*)0x7fff001fecbe = t261;
    *(uint8_t*)0x7fff001fecbd = t262;
    *(uint8_t*)0x7fff001fecbc = t263;
    *(uint8_t*)0x7fff001fecbb = t264;
    *(uint8_t*)0x7fff001fecba = t265;
    *(uint8_t*)0x7fff001fecb9 = t266;
    *(uint64_t*)0x7fff001fecb8 = v2985;

    // 0x180f37270: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t267;
    *(uint8_t*)0x7fff001fecd6 = t268;
    *(uint8_t*)0x7fff001fecd5 = t269;
    *(uint8_t*)0x7fff001fecd4 = t270;
    *(uint8_t*)0x7fff001fecd3 = t271;
    *(uint8_t*)0x7fff001fecd2 = t272;
    *(uint8_t*)0x7fff001fecd1 = t273;
    *(uint64_t*)0x7fff001fecd0 = v3004;

    // 0x180f3727f: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t274;
    *(uint8_t*)0x7fff001fecc6 = t275;
    *(uint8_t*)0x7fff001fecc5 = t276;
    *(uint8_t*)0x7fff001fecc4 = t277;
    *(uint8_t*)0x7fff001fecc3 = t278;
    *(uint8_t*)0x7fff001fecc2 = t279;
    *(uint8_t*)0x7fff001fecc1 = t280;
    *(uint64_t*)0x7fff001fecc0 = v3017;

    // 0x180f37296: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t281;
    *(uint8_t*)0x7fff001feca6 = t282;
    *(uint8_t*)0x7fff001feca5 = t283;
    *(uint8_t*)0x7fff001feca4 = t284;
    *(uint8_t*)0x7fff001feca3 = t285;
    *(uint8_t*)0x7fff001feca2 = t286;
    *(uint8_t*)0x7fff001feca1 = t287;
    *(uint64_t*)0x7fff001feca0 = v3032;

    // 0x180f372a5: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3045;

    // 0x180f372b4: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t288;
    *(uint8_t*)0x7fff001fec96 = t289;
    *(uint8_t*)0x7fff001fec95 = t290;
    *(uint8_t*)0x7fff001fec94 = t291;
    *(uint8_t*)0x7fff001fec93 = t292;
    *(uint8_t*)0x7fff001fec92 = t293;
    *(uint8_t*)0x7fff001fec91 = t294;
    *(uint64_t*)0x7fff001fec90 = v3058;

    // 0x180f372c3: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3071;

    // 0x180f372d2: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3084;

    // 0x180f372e7: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3099;

    // 0x180f37304: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3114;

    // 0x180f3732c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t295;
    *(uint8_t*)0x7fff001fedf6 = t296;
    *(uint8_t*)0x7fff001fedf5 = t297;
    *(uint8_t*)0x7fff001fedf4 = t298;
    *(uint8_t*)0x7fff001fedf3 = t299;
    *(uint8_t*)0x7fff001fedf2 = t300;
    *(uint8_t*)0x7fff001fedf1 = t301;
    *(uint64_t*)0x7fff001fedf0 = v3168;

    // 0x180f37336: mov edx, edi
    *(bytes<0>*)<sym> = t302;

    // 0x180f37338: and edx, r8d
    *(bytes<0>*)<sym> = t303;

    // 0x180f3733b: mov dword ptr [rbp - 0x24], edx
    *(uint8_t*)0x7fff001fee0f = t304;
    *(uint8_t*)0x7fff001fee0e = t305;
    *(uint8_t*)0x7fff001fee0d = t306;
    *(uint8_t*)0x7fff001fee0c = t307;
    *(uint32_t*)0x7fff001fee0c = v3194;

    // 0x180f3733e: lea edx, [rdi + 0x10]
    *(bytes<0>*)<sym> = t308;

    // 0x180f37341: and edx, r8d
    *(bytes<0>*)<sym> = t309;

    // 0x180f3734a: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t310;
    *(uint8_t*)0x7fff001fedde = t311;
    *(uint8_t*)0x7fff001feddd = t312;
    *(uint8_t*)0x7fff001feddc = t313;
    *(uint8_t*)0x7fff001feddb = t314;
    *(uint8_t*)0x7fff001fedda = t315;
    *(uint8_t*)0x7fff001fedd9 = t316;
    *(uint64_t*)0x7fff001fedd8 = v2818;

    // 0x180f37352: mov edi, r9d
    *(bytes<0>*)<sym> = t317;

    // 0x180f37355: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t318;
    *(uint8_t*)0x7fff001fed4e = t319;
    *(uint8_t*)0x7fff001fed4d = t320;
    *(uint8_t*)0x7fff001fed4c = t321;
    *(uint8_t*)0x7fff001fed4b = t322;
    *(uint8_t*)0x7fff001fed4a = t323;
    *(uint8_t*)0x7fff001fed49 = t324;
    *(uint64_t*)0x7fff001fed48 = v3235;

    // 0x180f3735c: and edi, r8d
    *(bytes<0>*)<sym> = t325;

    // 0x180f3735f: mov dword ptr [rbp - 0x28], edi
    *(uint8_t*)0x7fff001fee0b = t326;
    *(uint8_t*)0x7fff001fee0a = t327;
    *(uint8_t*)0x7fff001fee09 = t328;
    *(uint8_t*)0x7fff001fee08 = t329;
    *(uint32_t*)0x7fff001fee08 = v3256;

    // 0x180f37364: cmp edx, 0x10
    *(bytes<0>*)<sym> = t330;

    // 0x180f3736b: lea r8d, [rdi + r9]
    *(bytes<0>*)<sym> = t331;

    // 0x180f37380: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t332;
    *(uint8_t*)0x7fff001fed56 = t333;
    *(uint8_t*)0x7fff001fed55 = t334;
    *(uint8_t*)0x7fff001fed54 = t335;
    *(uint8_t*)0x7fff001fed53 = t336;
    *(uint8_t*)0x7fff001fed52 = t337;
    *(uint8_t*)0x7fff001fed51 = t338;
    *(uint64_t*)0x7fff001fed50 = v3309;

    // 0x180f37387: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t339;

    // 0x180f37398: movzx edi, dil
    *(bytes<0>*)<sym> = t340;
    *(bytes<0>*)<sym> = t341;

    // 0x180f373b7: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3387;

    // 0x180f3740c: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3469;

    // 0x180f37471: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3597;

    // 0x180f37488: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3421;

    // 0x180f3749d: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x180f374b8: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x89;
    *(uint8_t*)0x7fff001fedae = 0x71;
    *(uint8_t*)0x7fff001fedad = 0xf8;
    *(uint8_t*)0x7fff001fedac = 0xd4;
    *(uint8_t*)0x7fff001fedab = 0x14;
    *(uint8_t*)0x7fff001fedaa = 0xb7;
    *(uint8_t*)0x7fff001feda9 = 0xf3;
    *(uint64_t*)0x7fff001feda8 = v3495;

    // 0x180f374d2: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3719;

    // 0x180f3751b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2a2ad9733261ba70;

    // 0x180f37522: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3821;

    // 0x180f3756a: mov qword ptr [rdx + rax], r8
    *(uint64_t*)0x7fff001fec70 = v3866;

    // 0x180f375b0: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x7;
    *(uint8_t*)0x7fff001fecce = 0xed;
    *(uint8_t*)0x7fff001feccd = 0xf9;
    *(uint8_t*)0x7fff001feccc = 0x93;
    *(uint8_t*)0x7fff001feccb = 0x13;
    *(uint8_t*)0x7fff001fecca = 0x16;
    *(uint8_t*)0x7fff001fecc9 = 0xa1;
    *(uint64_t*)0x7fff001fecc8 = v3960;

    // 0x180f375c6: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3987;

    // 0x180f375d1: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4006;

    // 0x180f375e6: movdqu xmmword ptr [rdx + rax], xmm0
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint128_t*)0x7fff001fec70 = 0x0;

    // 0x180f37617: mov qword ptr [rdx + rax], rdi
    *(uint8_t*)0x7fff001fec77 = t342;
    *(uint8_t*)0x7fff001fec76 = t343;
    *(uint8_t*)0x7fff001fec75 = t344;
    *(uint8_t*)0x7fff001fec74 = t345;
    *(uint8_t*)0x7fff001fec73 = t346;
    *(uint8_t*)0x7fff001fec72 = t347;
    *(uint8_t*)0x7fff001fec71 = t348;
    *(uint64_t*)0x7fff001fec70 = v4093;

    // 0x180f37688: mov qword ptr [rdx + rsi], rax
    *(uint64_t*)0x7fff001fec70 = v4205;

    // 0x180f3768c: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4205;

    // 0x180f376a3: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3930;

    // 0x180f376b8: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3845;

    // 0x180f376bf: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3562;

    // 0x180f376c7: mov qword ptr [rdx + rsi], rax
    *(uint64_t*)0x7fff001fec70 = v4205;

    // 0x180f376d8: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0xcb;
    *(uint8_t*)0x7fff001fedee = 0xb3;
    *(uint8_t*)0x7fff001feded = 0xdc;
    *(uint8_t*)0x7fff001fedec = 0x86;
    *(uint8_t*)0x7fff001fedeb = 0xc1;
    *(uint8_t*)0x7fff001fedea = 0xef;
    *(uint8_t*)0x7fff001fede9 = 0xe5;
    *(uint64_t*)0x7fff001fede8 = v2820;

    // 0x180f376f2: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t349;
    *(uint8_t*)0x7fff001fee26 = t350;
    *(uint8_t*)0x7fff001fee25 = t351;
    *(uint8_t*)0x7fff001fee24 = t352;
    *(uint8_t*)0x7fff001fee23 = t353;
    *(uint8_t*)0x7fff001fee22 = t354;
    *(uint8_t*)0x7fff001fee21 = t355;
    *(uint64_t*)0x7fff001fee20 = v4378;

    // 0x180f37759: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f37762: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f37796: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f377a9: test r12d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f377bc: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f378ca: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f378da: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5044;

    // 0x180f37938: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fec70 = v5151;

    // 0x180f379f0: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t356;
    *(uint8_t*)0x7fff001fee26 = t357;
    *(uint8_t*)0x7fff001fee25 = t358;
    *(uint8_t*)0x7fff001fee24 = t359;
    *(uint8_t*)0x7fff001fee23 = t360;
    *(uint8_t*)0x7fff001fee22 = t361;
    *(uint8_t*)0x7fff001fee21 = t362;
    *(uint64_t*)0x7fff001fee20 = v5338;

    // 0x180f379f4: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2869;

    // 0x180f37a0f: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v5388;

    // 0x180f37a22: mov dword ptr [rbp - 0x60], esi
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x180f37a30: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v5439;

    // 0x180f37a50: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5225;

    // 0x180f37a67: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f37a70: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f37aa2: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f37ab9: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f37ac3: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f37b5c: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5894;

    // 0x180f37ba1: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5981;

    // 0x180f37beb: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f37bf1: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6092;

    // 0x180f37c3d: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v6167;

    // 0x180f37c44: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t363;
    *(uint8_t*)0x7fff001fecfe = t364;
    *(uint8_t*)0x7fff001fecfd = t365;
    *(uint8_t*)0x7fff001fecfc = t366;
    *(uint8_t*)0x7fff001fecfb = t367;
    *(uint8_t*)0x7fff001fecfa = t368;
    *(uint8_t*)0x7fff001fecf9 = t369;
    *(uint64_t*)0x7fff001fecf8 = v6186;

    // 0x180f37c6b: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0xc;
    *(uint8_t*)0x7fff001fecee = 0x4a;
    *(uint8_t*)0x7fff001feced = 0xcb;
    *(uint8_t*)0x7fff001fecec = 0x3e;
    *(uint8_t*)0x7fff001feceb = 0xbf;
    *(uint8_t*)0x7fff001fecea = 0xc7;
    *(uint8_t*)0x7fff001fece9 = 0xef;
    *(uint64_t*)0x7fff001fece8 = v6218;

    // 0x180f37dcf: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v6627;

    // 0x180f37ddd: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0xc;
    *(uint8_t*)0x7fff001fed16 = 0x4a;
    *(uint8_t*)0x7fff001fed15 = 0xcb;
    *(uint8_t*)0x7fff001fed14 = 0x3e;
    *(uint8_t*)0x7fff001fed13 = 0xbf;
    *(uint8_t*)0x7fff001fed12 = 0xc7;
    *(uint8_t*)0x7fff001fed11 = 0xef;
    *(uint64_t*)0x7fff001fed10 = v6654;

    // 0x180f37deb: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0xff;
    *(uint8_t*)0x7fff001fed06 = 0xff;
    *(uint8_t*)0x7fff001fed05 = 0xff;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0xff;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xff;
    *(uint64_t*)0x7fff001fed00 = v6675;

    // 0x180f37e05: mov dword ptr [rbp - 0xb4], edx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0xc8;
    *(uint32_t*)0x7fff001fed7c = 0xc8;

    // 0x180f37e0b: add qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x29;
    *(uint8_t*)0x7fff001fed86 = 0xcf;
    *(uint8_t*)0x7fff001fed85 = 0xc;
    *(uint8_t*)0x7fff001fed84 = 0x61;
    *(uint8_t*)0x7fff001fed83 = 0x4a;
    *(uint8_t*)0x7fff001fed82 = 0x90;
    *(uint8_t*)0x7fff001fed81 = 0x31;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x180f37e68: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x81eb07b5d3656792;

    // 0x180f37e99: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6881;

    // 0x180f37ecb: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x22;
    *(uint8_t*)0x7fff001fedfe = 0xd0;
    *(uint8_t*)0x7fff001fedfd = 0xfb;
    *(uint8_t*)0x7fff001fedfc = 0x58;
    *(uint8_t*)0x7fff001fedfb = 0xef;
    *(uint8_t*)0x7fff001fedfa = 0xe;
    *(uint8_t*)0x7fff001fedf9 = 0x41;
    *(uint64_t*)0x7fff001fedf8 = v6958;

    // 0x180f37ed2: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x69;
    *(uint8_t*)0x7fff001fee06 = 0xc;
    *(uint8_t*)0x7fff001fee05 = 0x27;
    *(uint8_t*)0x7fff001fee04 = 0xd2;
    *(uint8_t*)0x7fff001fee03 = 0xdd;
    *(uint8_t*)0x7fff001fee02 = 0xf2;
    *(uint8_t*)0x7fff001fee01 = 0xd8;
    *(uint64_t*)0x7fff001fee00 = v6977;

    // 0x180f37eeb: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7010;

    // 0x180f37f4f: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7132;

    // 0x180f37f5a: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0xfe;
    *(uint8_t*)0x7fff001fed1e = 0x6d;
    *(uint8_t*)0x7fff001fed1d = 0xb9;
    *(uint8_t*)0x7fff001fed1c = 0xa8;
    *(uint8_t*)0x7fff001fed1b = 0x5d;
    *(uint8_t*)0x7fff001fed1a = 0x69;
    *(uint8_t*)0x7fff001fed19 = 0x50;
    *(uint64_t*)0x7fff001fed18 = v7150;

    // 0x180f37fe6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7318;

    // 0x180f37ffe: cmp rax, rcx
    *(bytes<0>*)<sym> = t370;

    // 0x180f38005: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v7364;

    // 0x180f38058: mov qword ptr [rcx + r9], r13
    *(uint8_t*)0x7fff001fec77 = 0xc;
    *(uint8_t*)0x7fff001fec76 = 0x4a;
    *(uint8_t*)0x7fff001fec75 = 0xcb;
    *(uint8_t*)0x7fff001fec74 = 0x3e;
    *(uint64_t*)0x7fff001fec70 = v7433;

    // 0x180f38070: cmp r8, rax
    *(bytes<0>*)<sym> = t371;

    // 0x180f38076: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = t372;
    *(uint8_t*)0x7fff001fee2f = t372;

    // 0x180f380b3: mov dword ptr [rcx + r12], r13d
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0xc8;

    // 0x180f380be: mov r9d, r11d
    *(bytes<0>*)<sym> = t373;

    // 0x180f380d8: cmp r8, rax
    *(bytes<0>*)<sym> = t374;

    // 0x180f3814b: movzx r14d, r9b
    *(bytes<0>*)<sym> = t375;
    *(bytes<0>*)<sym> = t376;

    // 0x180f3814f: and r14d, r11d
    *(bytes<0>*)<sym> = t377;

    // 0x180f38159: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t378;
    *(uint8_t*)0x7fff001fee26 = t379;
    *(uint8_t*)0x7fff001fee25 = t380;
    *(uint8_t*)0x7fff001fee24 = t381;
    *(uint8_t*)0x7fff001fee23 = t382;
    *(uint8_t*)0x7fff001fee22 = t383;
    *(uint8_t*)0x7fff001fee21 = t384;
    *(uint64_t*)0x7fff001fee20 = v7747;

    // 0x180f3817d: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7791;

    // 0x180f38199: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t385;
    *(uint8_t*)0x7fff001fed8e = t386;
    *(uint8_t*)0x7fff001fed8d = t387;
    *(uint8_t*)0x7fff001fed8c = t388;
    *(uint8_t*)0x7fff001fed8b = t389;
    *(uint8_t*)0x7fff001fed8a = t390;
    *(uint8_t*)0x7fff001fed89 = t391;
    *(uint64_t*)0x7fff001fed88 = v7819;

    // 0x180f381a0: lea edx, [r10 + 0x50]
    *(bytes<0>*)<sym> = t392;

    // 0x180f381a9: and edx, eax
    *(bytes<0>*)<sym> = t393;

    // 0x180f381ab: cmp edx, dword ptr [rbp - 0x24]
    *(bytes<0>*)<sym> = t394;

    // 0x180f381b5: adc ecx, 0
    *(bytes<0>*)<sym> = t395;

    // 0x180f381c1: and esi, eax
    *(bytes<0>*)<sym> = t396;

    // 0x180f381c9: cmp esi, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t397;

    // 0x180f381d3: mov ecx, eax
    *(bytes<0>*)<sym> = t398;

    // 0x180f381d8: movzx ecx, cl
    *(bytes<0>*)<sym> = t399;
    *(bytes<0>*)<sym> = t400;

    // 0x180f3822c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t401;
    *(uint8_t*)0x7fff001fed9e = t402;
    *(uint8_t*)0x7fff001fed9d = t403;
    *(uint8_t*)0x7fff001fed9c = t404;
    *(uint8_t*)0x7fff001fed9b = t405;
    *(uint8_t*)0x7fff001fed9a = t406;
    *(uint8_t*)0x7fff001fed99 = t407;
    *(uint64_t*)0x7fff001fed98 = v8014;

    // 0x180f38305: add ecx, r8d
    *(bytes<0>*)<sym> = t408;

    // 0x180f38308: and ecx, r10d
    *(bytes<0>*)<sym> = t409;

    // 0x180f38314: cmp dword ptr [rbp - 0x24], ecx
    *(bytes<0>*)<sym> = t410;

    // 0x180f3831a: add esi, ebx
    *(bytes<0>*)<sym> = t411;

    // 0x180f38323: add r15d, esi
    *(bytes<0>*)<sym> = t412;

    // 0x180f38326: and r10d, r15d
    *(bytes<0>*)<sym> = t413;

    // 0x180f3833b: cmp dword ptr [rbp - 0x28], r10d
    *(bytes<0>*)<sym> = t414;

    // 0x180f3834a: mov qword ptr [r15], r10
    *(uint8_t*)0x7fff001fee47 = t415;
    *(uint8_t*)0x7fff001fee46 = t416;
    *(uint8_t*)0x7fff001fee45 = t417;
    *(uint8_t*)0x7fff001fee44 = t418;
    *(uint8_t*)0x7fff001fee43 = t419;
    *(uint8_t*)0x7fff001fee42 = t420;
    *(uint8_t*)0x7fff001fee41 = t421;
    *(uint64_t*)0x7fff001fee40 = v8358;

    // 0x180f38354: mov qword ptr [r15 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t422;
    *(uint8_t*)0x7fff001fee7e = t423;
    *(uint8_t*)0x7fff001fee7d = t424;
    *(uint8_t*)0x7fff001fee7c = t425;
    *(uint8_t*)0x7fff001fee7b = t426;
    *(uint8_t*)0x7fff001fee7a = t427;
    *(uint8_t*)0x7fff001fee79 = t428;
    *(uint64_t*)0x7fff001fee78 = v8371;

    // 0x180f3835f: mov qword ptr [r15 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t429;
    *(uint8_t*)0x7fff001feebe = t430;
    *(uint8_t*)0x7fff001feebd = t431;
    *(uint8_t*)0x7fff001feebc = t432;
    *(uint8_t*)0x7fff001feebb = t433;
    *(uint8_t*)0x7fff001feeba = t434;
    *(uint8_t*)0x7fff001feeb9 = t435;
    *(uint64_t*)0x7fff001feeb8 = v8384;

    // 0x180f38363: mov qword ptr [r15 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t436;
    *(uint8_t*)0x7fff001feec6 = t437;
    *(uint8_t*)0x7fff001feec5 = t438;
    *(uint8_t*)0x7fff001feec4 = t439;
    *(uint8_t*)0x7fff001feec3 = t440;
    *(uint8_t*)0x7fff001feec2 = t441;
    *(uint8_t*)0x7fff001feec1 = t442;
    *(uint64_t*)0x7fff001feec0 = v8076;

    // 0x180f3836a: mov qword ptr [r15 + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = t443;
    *(uint8_t*)0x7fff001feee6 = t444;
    *(uint8_t*)0x7fff001feee5 = t445;
    *(uint8_t*)0x7fff001feee4 = t446;
    *(uint8_t*)0x7fff001feee3 = t447;
    *(uint8_t*)0x7fff001feee2 = t448;
    *(uint8_t*)0x7fff001feee1 = t449;
    *(uint64_t*)0x7fff001feee0 = v8088;

    // 0x180f38375: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = t450;

    // 0x180f38395: movzx esi, bl
    *(bytes<0>*)<sym> = t451;
    *(bytes<0>*)<sym> = t452;

    // 0x180f383b6: mov qword ptr [r15 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t453;
    *(uint8_t*)0x7fff001fef0e = t454;
    *(uint8_t*)0x7fff001fef0d = t455;
    *(uint8_t*)0x7fff001fef0c = t456;
    *(uint8_t*)0x7fff001fef0b = t457;
    *(uint8_t*)0x7fff001fef0a = t458;
    *(uint8_t*)0x7fff001fef09 = t459;
    *(uint64_t*)0x7fff001fef08 = v8520;

    // 0x180f38431: mov qword ptr [r15 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v8690;

    // 0x180f38477: mov qword ptr [r15 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t460;
    *(uint8_t*)0x7fff001fefbe = t461;
    *(uint8_t*)0x7fff001fefbd = t462;
    *(uint8_t*)0x7fff001fefbc = t463;
    *(uint8_t*)0x7fff001fefbb = t464;
    *(uint8_t*)0x7fff001fefba = t465;
    *(uint8_t*)0x7fff001fefb9 = t466;
    *(uint64_t*)0x7fff001fefb8 = v8769;

    // 0x180f384c6: movzx r11d, r11b
    *(bytes<0>*)<sym> = t467;
    *(bytes<0>*)<sym> = t468;

    // 0x180f384d1: and eax, r11d
    *(bytes<0>*)<sym> = t469;

    // 0x180f384f9: mov qword ptr [r15 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v8911;

    // 0x180f38500: mov qword ptr [r15 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8903;

    // 0x180f3853e: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x44;
    *(uint8_t*)0x7fff001fefde = 0x75;
    *(uint8_t*)0x7fff001fefdd = 0xfc;
    *(uint8_t*)0x7fff001fefdc = 0xd8;
    *(uint8_t*)0x7fff001fefdb = 0xf3;
    *(uint8_t*)0x7fff001fefda = 0x82;
    *(uint8_t*)0x7fff001fefd9 = 0x3d;
    *(uint64_t*)0x7fff001fefd8 = v8989;

    // 0x1803b65cc: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x65;
    *(uint64_t*)0x7fff001fee38 = 0x1803b65d1;

    // 0x1803b65d9: call 0x18002d75c
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x65;
    *(uint64_t*)0x7fff001feff8 = 0x1803b65de;

    // 0x18002d75c: push rsi
    *(uint8_t*)0x7fff001feff7 = t470;
    *(uint8_t*)0x7fff001feff6 = t471;
    *(uint8_t*)0x7fff001feff5 = t472;
    *(uint8_t*)0x7fff001feff4 = t473;
    *(uint8_t*)0x7fff001feff3 = t474;
    *(uint8_t*)0x7fff001feff2 = t475;
    *(uint8_t*)0x7fff001feff1 = t476;
    *(uint64_t*)0x7fff001feff0 = v9178;

    // 0x18002d75d: push rdi
    *(uint8_t*)0x7fff001fefef = t477;
    *(uint8_t*)0x7fff001fefee = t478;
    *(uint8_t*)0x7fff001fefed = t479;
    *(uint8_t*)0x7fff001fefec = t480;
    *(uint8_t*)0x7fff001fefeb = t481;
    *(uint8_t*)0x7fff001fefea = t482;
    *(uint8_t*)0x7fff001fefe9 = t483;
    *(uint64_t*)0x7fff001fefe8 = v9136;

    // 0x18002d767: xchg byte ptr [rcx + 0x20], al
    *(uint8_t*)0x70 = 0x1;

    // 0x18002d77b: call 0x180198c33
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x80;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0xd7;
    *(uint64_t*)0x7fff001fefb8 = 0x18002d780;

    // 0x180198c33: push r15
    *(uint8_t*)0x7fff001fefb7 = t484;
    *(uint8_t*)0x7fff001fefb6 = t485;
    *(uint8_t*)0x7fff001fefb5 = t486;
    *(uint8_t*)0x7fff001fefb4 = t487;
    *(uint8_t*)0x7fff001fefb3 = t488;
    *(uint8_t*)0x7fff001fefb2 = t489;
    *(uint8_t*)0x7fff001fefb1 = t490;
    *(uint64_t*)0x7fff001fefb0 = v9158;

    // 0x180198c35: push r14
    *(uint8_t*)0x7fff001fefaf = t491;
    *(uint8_t*)0x7fff001fefae = t492;
    *(uint8_t*)0x7fff001fefad = t493;
    *(uint8_t*)0x7fff001fefac = t494;
    *(uint8_t*)0x7fff001fefab = t495;
    *(uint8_t*)0x7fff001fefaa = t496;
    *(uint8_t*)0x7fff001fefa9 = t497;
    *(uint64_t*)0x7fff001fefa8 = v9162;

    // 0x180198c37: push r13
    *(uint8_t*)0x7fff001fefa7 = t498;
    *(uint8_t*)0x7fff001fefa6 = t499;
    *(uint8_t*)0x7fff001fefa5 = t500;
    *(uint8_t*)0x7fff001fefa4 = t501;
    *(uint8_t*)0x7fff001fefa3 = t502;
    *(uint8_t*)0x7fff001fefa2 = t503;
    *(uint8_t*)0x7fff001fefa1 = t504;
    *(uint64_t*)0x7fff001fefa0 = v9182;

    // 0x180198c39: push r12
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x60;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x4;
    *(uint64_t*)0x7fff001fef98 = v9172;

    // 0x180198c3b: push rsi
    *(uint8_t*)0x7fff001fef97 = t505;
    *(uint8_t*)0x7fff001fef96 = t506;
    *(uint8_t*)0x7fff001fef95 = t507;
    *(uint8_t*)0x7fff001fef94 = t508;
    *(uint8_t*)0x7fff001fef93 = t509;
    *(uint8_t*)0x7fff001fef92 = t510;
    *(uint8_t*)0x7fff001fef91 = t511;
    *(uint64_t*)0x7fff001fef90 = v9246;

    // 0x180198c3c: push rdi
    *(uint8_t*)0x7fff001fef8f = 0xe0;
    *(uint8_t*)0x7fff001fef8e = 0xde;
    *(uint8_t*)0x7fff001fef8d = 0x1b;
    *(uint8_t*)0x7fff001fef8c = 0x10;
    *(uint8_t*)0x7fff001fef8b = 0x85;
    *(uint8_t*)0x7fff001fef8a = 0x82;
    *(uint8_t*)0x7fff001fef89 = 0x33;
    *(uint64_t*)0x7fff001fef88 = v9257;

    // 0x180198c3d: push rbp
    *(uint8_t*)0x7fff001fef87 = t512;
    *(uint8_t*)0x7fff001fef86 = t513;
    *(uint8_t*)0x7fff001fef85 = t514;
    *(uint8_t*)0x7fff001fef84 = t515;
    *(uint8_t*)0x7fff001fef83 = t516;
    *(uint8_t*)0x7fff001fef82 = t517;
    *(uint8_t*)0x7fff001fef81 = t518;
    *(uint64_t*)0x7fff001fef80 = v9192;

    // 0x180198c3e: push rbx
    *(uint8_t*)0x7fff001fef7f = t519;
    *(uint8_t*)0x7fff001fef7e = t520;
    *(uint8_t*)0x7fff001fef7d = t521;
    *(uint8_t*)0x7fff001fef7c = t522;
    *(uint8_t*)0x7fff001fef7b = t523;
    *(uint8_t*)0x7fff001fef7a = t524;
    *(uint8_t*)0x7fff001fef79 = t525;
    *(uint64_t*)0x7fff001fef78 = v9170;

    // 0x180198c43: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint64_t*)0x7fff001fef70 = v9255;

    // 0x180198d08: mov qword ptr [rsp + 0x20], r8
    *(uint8_t*)0x7fff001fef67 = 0x2d;
    *(uint8_t*)0x7fff001fef66 = 0x69;
    *(uint8_t*)0x7fff001fef65 = 0x3c;
    *(uint8_t*)0x7fff001fef64 = 0x41;
    *(uint8_t*)0x7fff001fef63 = 0xb2;
    *(uint8_t*)0x7fff001fef62 = 0x86;
    *(uint8_t*)0x7fff001fef61 = 0x15;
    *(uint64_t*)0x7fff001fef60 = v9521;

    // 0x180198d13: call rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x80;
    *(uint8_t*)0x7fff001fef3a = 0x19;
    *(uint8_t*)0x7fff001fef39 = 0x8d;
    *(uint64_t*)0x7fff001fef38 = 0x180198d15;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0xda;
    *(uint8_t*)0x7fff001fef35 = 0x8f;
    *(uint8_t*)0x7fff001fef34 = 0x4f;
    *(uint8_t*)0x7fff001fef33 = 0xd2;
    *(uint8_t*)0x7fff001fef32 = 0xbb;
    *(uint8_t*)0x7fff001fef31 = 0x61;
    *(uint64_t*)0x7fff001fef30 = v9394;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef2f = 0x8b;
    *(uint8_t*)0x7fff001fef2e = 0x98;
    *(uint8_t*)0x7fff001fef2d = 0x95;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint8_t*)0x7fff001fef2b = 0x4e;
    *(uint8_t*)0x7fff001fef2a = 0x87;
    *(uint8_t*)0x7fff001fef29 = 0xdb;
    *(uint64_t*)0x7fff001fef28 = v9514;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef27 = t519;
    *(uint8_t*)0x7fff001fef26 = t520;
    *(uint8_t*)0x7fff001fef25 = t521;
    *(uint8_t*)0x7fff001fef24 = t522;
    *(uint8_t*)0x7fff001fef23 = t523;
    *(uint8_t*)0x7fff001fef22 = t524;
    *(uint8_t*)0x7fff001fef21 = t525;
    *(uint64_t*)0x7fff001fef20 = v9170;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = 0x1;
```
