# Devirtualized pseudocode — chain driver_1403d5d4c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d5d4c` |
| seed | `0x90d24970f7e155ff` |
| insns_emulated | `4000` |
| expected_insns | `1995` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc9c9b9521ca78cc8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1855 |
| raw mem_writes | 5530 |
| stmts after lifting | 3641 |
| constant-only writes before fold | 2440 |
| constant-only writes after fold  | 2440 |
| byte-stores coalesced | 174 |
| stmts killed by DCE | 1583 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0xc9c9b9521ca77dd8
   rcx = 0xad1681d30e5b5919
   rdx = 0xc9d87022f00c6780
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xc9c9b9521ca78cca
```

## CSE common sub-expressions

```
    t1 = (v2851 - v2805)
    t2 = (v2853 - v2811)
    t3 = (v2891 + v2883)
    t4 = (v2811 + v2805)
    t5 = (v2953 + v2901)
    t6 = (v3634 - v3636)
    t7 = (v3648 + v3638)
    t8 = (v3648 + v3675)
    t9 = (v3054 + v3636)
   t10 = (v3701 + v3709)
   t11 = (v3989 - v3982)
   t12 = (v3991 + v3999)
   t13 = (v3675 - v3982)
   t14 = (v4140 + v3999)
   t15 = (v4167 + v4169)
   t16 = (v4171 + v3982)
   t17 = (v3638 + v4563)
   t18 = (v4563 + v2853)
   t19 = (v4554 + v4169)
   t20 = (v4803 + v4811)
   t21 = (v8562 - v8555)
   t22 = (v8572 + v8564)
   t23 = (v8555 + v8586)
   t24 = (v8588 + v8582)
   t25 = (v8586 - v8267)
   t26 = (v8618 + v8608)
   t27 = (v8633 + v8625)
   t28 = concat(extract<63:8>(v8596), 0x98)
   t29 = zext<?>(v8671)
   t30 = zext<?>(v8723)
   t31 = zext<?>(v8819)
   t32 = zext<?>(v8916)
   t33 = (v8987 + v8608)
   t34 = (v9002 + v8994)
   t35 = (v9014 + v8608)
   t36 = (v9045 + v9035)
   t37 = (v9427 ^ v9423)
   t38 = (v9429 * v9423)
   t39 = (v9440 >> 0x3c)
   t40 = (v9449 >> 0x18)
   t41 = zext<?>(v9460)
   t42 = (v9453 >> (zext<64>(extract<7:0>(v9442)) & 0x3f))
   t43 = (v9463 ^ v9436)
   t44 = (v9470 * v9423)
   t45 = (v9483 ^ v9481)
   t46 = (v9485 * v9481)
   t47 = (v9496 >> 0x3c)
   t48 = (v9505 >> 0x18)
   t49 = zext<?>(v9516)
   t50 = (v9509 >> (zext<64>(extract<7:0>(v9498)) & 0x3f))
   t51 = (v9519 ^ v9492)
   t52 = (v9526 * v9481)
   t53 = (v9533 ^ v9477)
   t54 = (v9652 ^ v9645)
   t55 = (v9667 ^ v9665)
   t56 = (v9669 * v9665)
   t57 = (v9680 >> 0x3c)
   t58 = (v9689 >> 0x18)
   t59 = zext<?>(v9700)
   t60 = (v9693 >> (zext<64>(extract<7:0>(v9682)) & 0x3f))
   t61 = (v9703 ^ v9676)
   t62 = (v9710 * v9665)
   t63 = (v9717 ^ v9477)
   t64 = (v9728 ^ v9721)
   t65 = (v9730 | v9654)
   t66 = concat(0x0, ((v9753 == 1) ? 0x1 : 0x0))
   t67 = (v9759 ^ v9757)
   t68 = (v9761 * v9757)
   t69 = (v9772 >> 0x3c)
   t70 = (v9781 >> 0x18)
   t71 = zext<?>(v9792)
   t72 = (v9785 >> (zext<64>(extract<7:0>(v9774)) & 0x3f))
   t73 = (v9795 ^ v9768)
   t74 = (v9802 * v9757)
   t75 = (v9809 ^ v9477)
   t76 = concat(0x0, ((v9828 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v9842)
   t78 = (v9865 ^ v9863)
   t79 = (v9867 * v9863)
   t80 = (v9878 >> 0x3c)
   t81 = (v9887 >> 0x18)
   t82 = zext<?>(v9900)
   t83 = (v9893 >> (zext<64>(extract<7:0>(v9880)) & 0x3f))
   t84 = (v9903 ^ v9889)
   t85 = (v9910 * v9863)
   t86 = (v9917 ^ v9477)
   t87 = (v9943 - v9941)
   t88 = (v9953 + v9945)
   t89 = (v9955 * v9850)
   t90 = (v9939 + v9963)
   t91 = -(v9989)
   t92 = (v9941 + v9963)
   t93 = (v9600 - v10013)
   t94 = (v10123 - v10013)
   t95 = (v10152 - v10013)
   t96 = (v10186 - v10194)
   t97 = (v10206 + v10198)
   t98 = (v10224 + v9963)
   t99 = (v10248 + v10194)
  t100 = (v10264 + v10256)
  t101 = -(v3495)
  t102 = concat(extract<63:8>(v10194), ((v9828 == 0) ? 0x1 : 0x0))
  t103 = concat(extract<63:8>(v10194), (((v9828 == 0) ? 0x1 : 0x0) | ((v9735 == 0) ? 0x1 : 0x0)))
  t104 = concat(extract<63:8>(v10194), ((((v9828 == 0) ? 0x1 : 0x0) | ((v9735 == 0) ? 0x1 : 0x0)) | ((v9659 == 0) ? 0x1 : 0x0)))
  t105 = concat(extract<63:8>(v10194), (((((v9828 == 0) ? 0x1 : 0x0) | ((v9735 == 0) ? 0x1 : 0x0)) | ((v9659 == 0) ? 0x1 : 0x0)) & 0x1))
  t106 = zext<?>(v10381)
  t107 = (v10907 - v10909)
  t108 = (v10909 + v10931)
  t109 = -(v10931)
  t110 = (v11017 * v11019)
  t111 = (v11021 + v11025)
  t112 = (v11055 * v9843)
  t113 = (v10995 + v11067)
  t114 = (v11033 - v11067)
  t115 = (v11085 * v11019)
  t116 = (v11087 + v11025)
  t117 = (v11099 - v11063)
  t118 = (v11025 + v11019)
  t119 = (v11169 - v11063)
  t120 = (v11177 - v11063)
  t121 = (v11237 + v11261)
  t122 = (v11253 - v11261)
  t123 = (v11656 * v11658)
  t124 = (v11728 * v11658)
  t125 = (v11889 * v3599)
  t126 = (v12020 * v11704)
  t127 = (v12014 - v12028)
  t128 = (v12146 + v12152)
  t129 = (v12332 - v12334)
  t130 = (v12336 - v12325)
  t131 = (v12352 + v12344)
  t132 = (v12391 + v12334)
  t133 = (v12393 + v12325)
  t134 = (v12579 - v12595)
  t135 = (v12642 + v9921)
  t136 = concat(0x0, ((v9828 == 0) ? 0x1 : 0x0))
  t137 = concat(extract<63:8>(v12409), ((v9659 == 0) ? 0x1 : 0x0))
  t138 = concat(extract<63:8>(v12409), (((v9659 == 0) ? 0x1 : 0x0) | ((v9735 == 0) ? 0x1 : 0x0)))
  t139 = concat(extract<63:8>(v12409), ((((v9659 == 0) ? 0x1 : 0x0) | ((v9735 == 0) ? 0x1 : 0x0)) | ((v9828 == 0) ? 0x1 : 0x0)))
  t140 = concat(0xcbff77, (0x47 - extract<7:0>(v12650)))
  t141 = zext<?>(v12703)
  t142 = concat(extract<63:8>(v12704), (((((v9659 == 0) ? 0x1 : 0x0) | ((v9735 == 0) ? 0x1 : 0x0)) | ((v9828 == 0) ? 0x1 : 0x0)) & 0x1))
  t143 = concat(extract<63:16>(v12704), (zext<16>((((((v9659 == 0) ? 0x1 : 0x0) | ((v9735 == 0) ? 0x1 : 0x0)) | ((v9828 == 0) ? 0x1 : 0x0)) & 0x1)) * zext<16>((0x47 - extract<7:0>(v12650)))))
  t144 = zext<?>(v12717)
  t145 = concat(extract<63:8>(v12718), (extract<7:0>((zext<16>((((((v9659 == 0) ? 0x1 : 0x0) | ((v9735 == 0) ? 0x1 : 0x0)) | ((v9828 == 0) ? 0x1 : 0x0)) & 0x1)) * zext<16>((0x47 - extract<7:0>(v12650))))) + extract<7:0>(v12650)))
  t146 = concat(0x0, (0x2 - (extract<7:0>((zext<16>((((((v9659 == 0) ? 0x1 : 0x0) | ((v9735 == 0) ? 0x1 : 0x0)) | ((v9828 == 0) ? 0x1 : 0x0)) & 0x1)) * zext<16>((0x47 - extract<7:0>(v12650))))) + extract<7:0>(v12650))))
  t147 = (v12650 >> 0x8)
  t148 = (v12782 - v12775)
  t149 = zext<?>(v12798)
  t150 = zext<?>(v12801)
  t151 = (v12802 * v12789)
  t152 = (v12809 + v12775)
  t153 = (v12846 - v12813)
  t154 = concat(0x0, (extract<7:0>((zext<16>((((((v9659 == 0) ? 0x1 : 0x0) | ((v9735 == 0) ? 0x1 : 0x0)) | ((v9828 == 0) ? 0x1 : 0x0)) & 0x1)) * zext<16>((0x47 - extract<7:0>(v12650))))) + extract<7:0>(v12650)))
  t155 = (v12880 >> 0x30)
  t156 = (v12860 >> 0x20)
  t157 = (v12968 + v12960)
  t158 = (v12960 - v12978)
  t159 = (v12990 + v12982)
  t160 = (v13004 + v12028)
  t161 = (v13036 + v12978)
  t162 = (v13060 + v13052)
  t163 = (v13062 + v10278)
  t164 = (v13248 * v13246)
  t165 = (v13254 >> 0x20)
  t166 = (v13263 >> 0x3c)
  t167 = (v13256 >> (zext<64>(extract<7:0>(v13265)) & 0x3f))
  t168 = (v13272 ^ v13250)
  t169 = (v13279 * v13246)
  t170 = (v13286 ^ v13112)
  t171 = (v13310 * v13290)
  t172 = (v13316 ^ v13112)
  t173 = (v13318 ^ v13312)
  t174 = (v13290 * v13244)
  t175 = (v13336 - v13332)
  t176 = extract<63:56>(v2048)
  t177 = extract<55:48>(v2048)
  t178 = extract<47:40>(v2048)
  t179 = extract<39:32>(v2048)
  t180 = extract<31:24>(v2048)
  t181 = extract<23:16>(v2048)
  t182 = extract<15:8>(v2048)
  t183 = extract<63:56>(v2050)
  t184 = extract<55:48>(v2050)
  t185 = extract<47:40>(v2050)
  t186 = extract<39:32>(v2050)
  t187 = extract<31:24>(v2050)
  t188 = extract<23:16>(v2050)
  t189 = extract<15:8>(v2050)
  t190 = extract<63:56>(v2054)
  t191 = extract<55:48>(v2054)
  t192 = extract<47:40>(v2054)
  t193 = extract<39:32>(v2054)
  t194 = extract<31:24>(v2054)
  t195 = extract<23:16>(v2054)
  t196 = extract<15:8>(v2054)
  t197 = extract<63:56>(v2058)
  t198 = extract<55:48>(v2058)
  t199 = extract<47:40>(v2058)
  t200 = extract<39:32>(v2058)
  t201 = extract<31:24>(v2058)
  t202 = extract<23:16>(v2058)
  t203 = extract<15:8>(v2058)
  t204 = extract<63:56>(v2056)
  t205 = extract<55:48>(v2056)
  t206 = extract<47:40>(v2056)
  t207 = extract<39:32>(v2056)
  t208 = extract<31:24>(v2056)
  t209 = extract<23:16>(v2056)
  t210 = extract<15:8>(v2056)
  t211 = extract<63:56>(v2051)
  t212 = extract<55:48>(v2051)
  t213 = extract<47:40>(v2051)
  t214 = extract<39:32>(v2051)
  t215 = extract<31:24>(v2051)
  t216 = extract<23:16>(v2051)
  t217 = extract<15:8>(v2051)
  t218 = extract<63:56>(v2053)
  t219 = extract<55:48>(v2053)
  t220 = extract<47:40>(v2053)
  t221 = extract<39:32>(v2053)
  t222 = extract<31:24>(v2053)
  t223 = extract<23:16>(v2053)
  t224 = extract<15:8>(v2053)
  t225 = extract<63:56>(v2055)
  t226 = extract<55:48>(v2055)
  t227 = extract<47:40>(v2055)
  t228 = extract<39:32>(v2055)
  t229 = extract<31:24>(v2055)
  t230 = extract<23:16>(v2055)
  t231 = extract<15:8>(v2055)
  t232 = extract<63:56>(v2057)
  t233 = extract<55:48>(v2057)
  t234 = extract<47:40>(v2057)
  t235 = extract<39:32>(v2057)
  t236 = extract<31:24>(v2057)
  t237 = extract<23:16>(v2057)
  t238 = extract<15:8>(v2057)
  t239 = extract<63:56>(v2403)
  t240 = extract<55:48>(v2403)
  t241 = extract<47:40>(v2403)
  t242 = extract<39:32>(v2403)
  t243 = extract<31:24>(v2403)
  t244 = extract<23:16>(v2403)
  t245 = extract<15:8>(v2403)
  t246 = extract<63:56>(v2059)
  t247 = extract<55:48>(v2059)
  t248 = extract<47:40>(v2059)
  t249 = extract<39:32>(v2059)
  t250 = extract<31:24>(v2059)
  t251 = extract<23:16>(v2059)
  t252 = extract<15:8>(v2059)
  t253 = extract<63:56>(v2049)
  t254 = extract<55:48>(v2049)
  t255 = extract<47:40>(v2049)
  t256 = extract<39:32>(v2049)
  t257 = extract<31:24>(v2049)
  t258 = extract<23:16>(v2049)
  t259 = extract<15:8>(v2049)
  t260 = extract<63:56>(v2853)
  t261 = extract<55:48>(v2853)
  t262 = extract<47:40>(v2853)
  t263 = extract<39:32>(v2853)
  t264 = extract<31:24>(v2853)
  t265 = extract<23:16>(v2853)
  t266 = extract<15:8>(v2853)
  t267 = extract<63:56>(v2805)
  t268 = extract<55:48>(v2805)
  t269 = extract<47:40>(v2805)
  t270 = extract<39:32>(v2805)
  t271 = extract<31:24>(v2805)
  t272 = extract<23:16>(v2805)
  t273 = extract<15:8>(v2805)
  t274 = extract<63:56>(v3467)
  t275 = extract<55:48>(v3467)
  t276 = extract<47:40>(v3467)
  t277 = extract<39:32>(v3467)
  t278 = extract<31:24>(v3467)
  t279 = extract<23:16>(v3467)
  t280 = extract<15:8>(v3467)
  t281 = extract<63:56>(v3495)
  t282 = extract<55:48>(v3495)
  t283 = extract<47:40>(v3495)
  t284 = extract<39:32>(v3495)
  t285 = extract<31:24>(v3495)
  t286 = extract<23:16>(v3495)
  t287 = extract<15:8>(v3495)
  t288 = extract<63:56>(v3508)
  t289 = extract<55:48>(v3508)
  t290 = extract<47:40>(v3508)
  t291 = extract<39:32>(v3508)
  t292 = extract<31:24>(v3508)
  t293 = extract<23:16>(v3508)
  t294 = extract<15:8>(v3508)
  t295 = extract<63:56>(v3547)
  t296 = extract<55:48>(v3547)
  t297 = extract<47:40>(v3547)
  t298 = extract<39:32>(v3547)
  t299 = extract<31:24>(v3547)
  t300 = extract<23:16>(v3547)
  t301 = extract<15:8>(v3547)
  t302 = extract<63:56>(v3573)
  t303 = extract<55:48>(v3573)
  t304 = extract<47:40>(v3573)
  t305 = extract<39:32>(v3573)
  t306 = extract<31:24>(v3573)
  t307 = extract<23:16>(v3573)
  t308 = extract<15:8>(v3573)
  t309 = extract<63:56>(v3586)
  t310 = extract<55:48>(v3586)
  t311 = extract<47:40>(v3586)
  t312 = extract<39:32>(v3586)
  t313 = extract<31:24>(v3586)
  t314 = extract<23:16>(v3586)
  t315 = extract<15:8>(v3586)
  t316 = extract<63:56>(v3599)
  t317 = extract<55:48>(v3599)
  t318 = extract<47:40>(v3599)
  t319 = extract<39:32>(v3599)
  t320 = extract<31:24>(v3599)
  t321 = extract<23:16>(v3599)
  t322 = extract<15:8>(v3599)
  t323 = extract<63:56>(v4001)
  t324 = extract<55:48>(v4001)
  t325 = extract<47:40>(v4001)
  t326 = extract<39:32>(v4001)
  t327 = extract<31:24>(v4001)
  t328 = extract<23:16>(v4001)
  t329 = extract<15:8>(v4001)
  t330 = extract<63:56>(v4148)
  t331 = extract<55:48>(v4148)
  t332 = extract<47:40>(v4148)
  t333 = extract<39:32>(v4148)
  t334 = extract<31:24>(v4148)
  t335 = extract<23:16>(v4148)
  t336 = extract<15:8>(v4148)
  t337 = extract<63:56>(v4179)
  t338 = extract<55:48>(v4179)
  t339 = extract<47:40>(v4179)
  t340 = extract<39:32>(v4179)
  t341 = extract<31:24>(v4179)
  t342 = extract<23:16>(v4179)
  t343 = extract<15:8>(v4179)
  t344 = extract<63:56>(v4815)
  t345 = extract<55:48>(v4815)
  t346 = extract<47:40>(v4815)
  t347 = extract<39:32>(v4815)
  t348 = extract<31:24>(v4815)
  t349 = extract<23:16>(v4815)
  t350 = extract<15:8>(v4815)
  t351 = extract<31:0>(v8669)
  t352 = extract<63:56>(v9047)
  t353 = extract<55:48>(v9047)
  t354 = extract<47:40>(v9047)
  t355 = extract<39:32>(v9047)
  t356 = extract<31:24>(v9047)
  t357 = extract<23:16>(v9047)
  t358 = extract<15:8>(v9047)
  t359 = extract<31:0>(v9442)
  t360 = extract<31:0>(v9498)
  t361 = extract<31:0>(v9682)
  t362 = extract<31:0>(v9774)
  t363 = (v9813 - v9820)
  t364 = (extract<31:0>(v9836) & extract<31:0>(v9755))
  t365 = extract<63:56>(v9843)
  t366 = extract<55:48>(v9843)
  t367 = extract<47:40>(v9843)
  t368 = extract<39:32>(v9843)
  t369 = extract<31:24>(v9842)
  t370 = extract<23:16>(v9842)
  t371 = extract<15:8>(v9842)
  t372 = extract<31:0>(v9880)
  t373 = extract<63:56>(v9921)
  t374 = extract<55:48>(v9921)
  t375 = extract<47:40>(v9921)
  t376 = extract<39:32>(v9921)
  t377 = extract<31:24>(v9921)
  t378 = extract<23:16>(v9921)
  t379 = extract<15:8>(v9921)
  t380 = extract<63:56>(v10278)
  t381 = extract<55:48>(v10278)
  t382 = extract<47:40>(v10278)
  t383 = extract<39:32>(v10278)
  t384 = extract<31:24>(v10278)
  t385 = extract<23:16>(v10278)
  t386 = extract<15:8>(v10278)
  t387 = (((((v9828 == 0) ? 0x1 : 0x0) | ((v9735 == 0) ? 0x1 : 0x0)) | ((v9659 == 0) ? 0x1 : 0x0)) & 0x1)
  t388 = zext<?>(v10380)
  t389 = extract<63:56>(v11510)
  t390 = extract<55:48>(v11510)
  t391 = extract<47:40>(v11510)
  t392 = extract<39:32>(v11510)
  t393 = extract<31:24>(v11510)
  t394 = extract<23:16>(v11510)
  t395 = extract<15:8>(v11510)
  t396 = extract<63:56>(v10961)
  t397 = extract<55:48>(v10961)
  t398 = extract<47:40>(v10961)
  t399 = extract<39:32>(v10961)
  t400 = extract<31:24>(v10961)
  t401 = extract<23:16>(v10961)
  t402 = extract<15:8>(v10961)
  t403 = extract<63:56>(v11285)
  t404 = extract<55:48>(v11285)
  t405 = extract<47:40>(v11285)
  t406 = extract<39:32>(v11285)
  t407 = extract<31:24>(v11285)
  t408 = extract<23:16>(v11285)
  t409 = extract<15:8>(v11285)
  t410 = extract<63:56>(v11862)
  t411 = extract<55:48>(v11862)
  t412 = extract<47:40>(v11862)
  t413 = extract<39:32>(v11862)
  t414 = extract<31:24>(v11862)
  t415 = extract<23:16>(v11862)
  t416 = extract<15:8>(v11862)
  t417 = extract<63:56>(v12028)
  t418 = extract<55:48>(v12028)
  t419 = extract<47:40>(v12028)
  t420 = extract<39:32>(v12028)
  t421 = extract<31:24>(v12028)
  t422 = extract<23:16>(v12028)
  t423 = extract<15:8>(v12028)
  t424 = extract<63:56>(v12409)
  t425 = extract<55:48>(v12409)
  t426 = extract<47:40>(v12409)
  t427 = extract<39:32>(v12409)
  t428 = extract<31:24>(v12409)
  t429 = extract<23:16>(v12409)
  t430 = extract<15:8>(v12409)
  t431 = extract<63:56>(v12428)
  t432 = extract<55:48>(v12428)
  t433 = extract<47:40>(v12428)
  t434 = extract<39:32>(v12428)
  t435 = extract<31:24>(v12428)
  t436 = extract<23:16>(v12428)
  t437 = extract<15:8>(v12428)
  t438 = extract<63:56>(v12619)
  t439 = extract<55:48>(v12619)
  t440 = extract<47:40>(v12619)
  t441 = extract<39:32>(v12619)
  t442 = extract<31:24>(v12619)
  t443 = extract<23:16>(v12619)
  t444 = extract<15:8>(v12619)
  t445 = extract<31:0>(v12676)
  t446 = extract<31:0>(v12713)
  t447 = ((((v9659 == 0) ? 0x1 : 0x0) | ((v9735 == 0) ? 0x1 : 0x0)) | ((v9828 == 0) ? 0x1 : 0x0))
  t448 = zext<?>(v12797)
  t449 = (v12798 & 0x1)
  t450 = extract<7:0>(v12882)
  t451 = extract<31:24>(v12860)
  t452 = extract<23:16>(v12860)
  t453 = extract<15:8>(v12860)
  t454 = extract<7:0>(v12860)
  t455 = extract<31:0>(v12860)
  t456 = extract<15:8>(v12900)
  t457 = extract<7:0>(v12900)
  t458 = extract<15:0>(v12900)
  t459 = extract<63:56>(v13118)
  t460 = extract<55:48>(v13118)
  t461 = extract<47:40>(v13118)
  t462 = extract<39:32>(v13118)
  t463 = extract<31:24>(v13118)
  t464 = extract<23:16>(v13118)
  t465 = extract<15:8>(v13118)
  t466 = extract<63:56>(v13126)
  t467 = extract<55:48>(v13126)
  t468 = extract<47:40>(v13126)
  t469 = extract<39:32>(v13126)
  t470 = extract<31:24>(v13126)
  t471 = extract<23:16>(v13126)
  t472 = extract<63:56>(v13158)
  t473 = extract<55:48>(v13158)
  t474 = extract<47:40>(v13158)
  t475 = extract<39:32>(v13158)
  t476 = extract<31:24>(v13158)
  t477 = extract<23:16>(v13158)
  t478 = extract<63:56>(v13156)
  t479 = extract<55:48>(v13156)
  t480 = extract<47:40>(v13156)
  t481 = extract<39:32>(v13156)
  t482 = extract<31:24>(v13156)
  t483 = extract<23:16>(v13156)
  t484 = extract<15:8>(v13156)
  t485 = extract<63:56>(v13242)
  t486 = extract<55:48>(v13242)
  t487 = extract<47:40>(v13242)
  t488 = extract<39:32>(v13242)
  t489 = extract<31:24>(v13242)
  t490 = extract<23:16>(v13242)
  t491 = extract<15:8>(v13242)
  t492 = extract<7:0>(v13338)
  t493 = (0x2 * extract<7:0>(v13338))
  t494 = (0x3 * extract<7:0>(v13338))
  t495 = (0x4 * extract<7:0>(v13338))
  t496 = (0x5 * extract<7:0>(v13338))
  t497 = (0x6 * extract<7:0>(v13338))
  t498 = (0x7 * extract<7:0>(v13338))
  t499 = (0x8 * extract<7:0>(v13338))
  t500 = (0x9 * extract<7:0>(v13338))
  t501 = (0xa * extract<7:0>(v13338))
  t502 = (0xb * extract<7:0>(v13338))
  t503 = (0xc * extract<7:0>(v13338))
  t504 = (0xd * extract<7:0>(v13338))
  t505 = (0xe * extract<7:0>(v13338))
  t506 = (0xf * extract<7:0>(v13338))
  t507 = (0x10 * extract<7:0>(v13338))
  t508 = (0x11 * extract<7:0>(v13338))
  t509 = (0x12 * extract<7:0>(v13338))
  t510 = (0x13 * extract<7:0>(v13338))
  t511 = (0x14 * extract<7:0>(v13338))
  t512 = (0x15 * extract<7:0>(v13338))
  t513 = (0x16 * extract<7:0>(v13338))
  t514 = (0x17 * extract<7:0>(v13338))
  t515 = (0x18 * extract<7:0>(v13338))
  t516 = (0x19 * extract<7:0>(v13338))
  t517 = (0x1a * extract<7:0>(v13338))
  t518 = (0x1b * extract<7:0>(v13338))
  t519 = (0x1c * extract<7:0>(v13338))
  t520 = (0x1d * extract<7:0>(v13338))
  t521 = (0x1e * extract<7:0>(v13338))
  t522 = (0x1f * extract<7:0>(v13338))
  t523 = (0x20 * extract<7:0>(v13338))
  t524 = (0x21 * extract<7:0>(v13338))
  t525 = (0x22 * extract<7:0>(v13338))
  t526 = (0x23 * extract<7:0>(v13338))
  t527 = (0x24 * extract<7:0>(v13338))
  t528 = (0x25 * extract<7:0>(v13338))
  t529 = (0x26 * extract<7:0>(v13338))
  t530 = (0x27 * extract<7:0>(v13338))
  t531 = (0x28 * extract<7:0>(v13338))
  t532 = (0x29 * extract<7:0>(v13338))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14003bdec: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1426fd16c: mov rbp, rsp
    rbp = v2770;

    // 0x1426fd182: mov r14, qword ptr [r12 + 0x120]
    r14 = v2057;

    // 0x1426fd18a: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1426fd1cb: sub rcx, r14
    rcx = t1;

    // 0x1426fd1d9: sub rcx, rax
    rcx = t2;

    // 0x1426fd1e6: add rsi, rcx
    rsi = t3;

    // 0x1426fd1e9: imul rsi, r12
    rsi = v2893;

    // 0x1426fd1f7: mov r8, r10
    r8 = v2803;

    // 0x1426fd1fa: mov r11, r10
    r11 = v2803;

    // 0x1426fd204: mov rdx, r8
    rdx = v2918;

    // 0x1426fd20f: mov r10, r8
    r10 = v2918;

    // 0x1426fd21c: add rax, r14
    rax = t4;

    // 0x1426fd21f: add rax, rsi
    rax = t5;

    // 0x1426fd233: mov rdi, r11
    rdi = v2909;

    // 0x1426fd236: mov r14, r11
    r14 = v2909;

    // 0x1426fd240: mov rdx, rdi
    rdx = v2993;

    // 0x1426fd247: mov r8, rdi
    r8 = v2993;

    // 0x1426fd254: shr r8, cl
    r8 = v3012;

    // 0x1426fd268: mov rcx, r9
    rcx = v2807;

    // 0x1426fd278: mov r11, rcx
    r11 = v3061;

    // 0x1426fd29f: mov r8, r14
    r8 = v2984;

    // 0x1426fd2a2: mov r13, r14
    r13 = v2984;

    // 0x1426fd2b3: mov rdx, r8
    rdx = v3128;

    // 0x1426fd2ba: mov r9, r8
    r9 = v3128;

    // 0x1426fd2dc: mov r15, r10
    r15 = v2976;

    // 0x1426fd2f8: mov r10, rdx
    r10 = v3218;

    // 0x1426fd30c: mov r8, r13
    r8 = v3108;

    // 0x1426fd316: mov rdx, r8
    rdx = v3244;

    // 0x1426fd31d: mov r9, r8
    r9 = v3244;

    // 0x1426fd337: mov r10, r12
    r10 = v2849;

    // 0x1426fd36b: mov r9, rcx
    r9 = v3347;

    // 0x1426fd36e: or r9, r11
    r9 = v3068;

    // 0x1426fd382: imul rcx, r9
    rcx = v3385;

    // 0x1426fd393: mov rdi, rdx
    rdi = v3393;

    // 0x1426fd3a0: imul rcx, r9
    rcx = v3403;

    // 0x1426fd3bb: imul rcx, r9
    rcx = v3419;

    // 0x1426fd3cc: mov r12, qword ptr [rbp - 0x110]
    r12 = v2673;

    // 0x1426fd3f3: imul rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1426fd403: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1426fd40e: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1426fd41a: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1426fd426: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1426fd435: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1426fd444: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1426fd453: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1426fd462: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1426fd471: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1426fd480: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1426fd4a5: mov rdx, rcx
    rdx = v3625;

    // 0x1426fd4af: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v2805;

    // 0x1426fd4b6: sub r8, rdi
    r8 = t6;

    // 0x1426fd4c6: lea rcx, [rax + r8]
    rcx = t7;

    // 0x1426fd4ce: mov r12, rdx
    r12 = v3632;

    // 0x1426fd4d8: mov r15, qword ptr [rbp - 0x30]
    r15 = v2853;

    // 0x1426fd4dc: add rax, r15
    rax = t8;

    // 0x1426fd4df: sub rax, rcx
    rax = v3677;

    // 0x1426fd4e2: add rsi, rdi
    rsi = t9;

    // 0x1426fd4e5: add rsi, rcx
    rsi = v3693;

    // 0x1426fd4e8: imul rax, r10
    rax = v3685;

    // 0x1426fd4ec: add rsi, rax
    rsi = t10;

    // 0x1426fd507: mov r9, rax
    r9 = v3723;

    // 0x1426fd50a: mov r13, rax
    r13 = v3723;

    // 0x1426fd50d: xor r9, rdi
    r9 = v3725;

    // 0x1426fd514: mov rsi, r9
    rsi = v3738;

    // 0x1426fd51b: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v2807;

    // 0x1426fd52d: mov rdx, r9
    rdx = v3738;

    // 0x1426fd545: mov r11, rax
    r11 = v3723;

    // 0x1426fd548: xor r11, r10
    r11 = v3790;

    // 0x1426fd54f: mov rsi, r11
    rsi = v3801;

    // 0x1426fd556: mov rax, r11
    rax = v3801;

    // 0x1426fd57f: mov r11, r13
    r11 = v3729;

    // 0x1426fd589: mov r9, r13
    r9 = v3729;

    // 0x1426fd58c: xor r9, rdi
    r9 = v3863;

    // 0x1426fd593: mov rsi, r9
    rsi = v3887;

    // 0x1426fd59a: mov r10, r9
    r10 = v3887;

    // 0x1426fd5b5: mov rsi, rcx
    rsi = v3922;

    // 0x1426fd5ea: mov rdi, r8
    rdi = v3638;

    // 0x1426fd5ed: sub rdi, rdx
    rdi = t11;

    // 0x1426fd5fa: add rdi, r13
    rdi = t12;

    // 0x1426fd613: mov r10, r11
    r10 = v3865;

    // 0x1426fd616: xor r10, r9
    r10 = v4036;

    // 0x1426fd61d: mov rsi, r10
    rsi = v4047;

    // 0x1426fd624: mov r11, r10
    r11 = v4047;

    // 0x1426fd661: sub r15, rdx
    r15 = t13;

    // 0x1426fd664: add r15, r13
    r15 = t14;

    // 0x1426fd678: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2805;

    // 0x1426fd67f: add rcx, r13
    rcx = t15;

    // 0x1426fd682: add rcx, rdx
    rcx = t16;

    // 0x1426fd685: mov rdx, rcx
    rdx = v4179;

    // 0x1426fd68f: mov rcx, rax
    rcx = v4122;

    // 0x1426fd692: or rcx, r12
    rcx = v3662;

    // 0x1426fd695: mov rax, rcx
    rax = v4202;

    // 0x1426fd698: mov r12, rcx
    r12 = v4202;

    // 0x1426fd69f: mov rcx, r15
    rcx = v4148;

    // 0x1426fd6a2: sub rcx, rax
    rcx = v4217;

    // 0x1426fd6a5: mov r15, qword ptr [rbp - 0x70]
    r15 = v2849;

    // 0x1426fd6a9: imul rcx, r15
    rcx = v4219;

    // 0x1426fd6ad: add rax, rdx
    rax = v4187;

    // 0x1426fd6be: mov rdi, r10
    rdi = v4241;

    // 0x1426fd6c1: xor rdi, rdx
    rdi = v4243;

    // 0x1426fd6c8: mov rsi, rdi
    rsi = v4254;

    // 0x1426fd6cf: mov rax, rdi
    rax = v4254;

    // 0x1426fd6ee: mov rdi, r10
    rdi = v4241;

    // 0x1426fd6f1: xor rdi, rdx
    rdi = v4298;

    // 0x1426fd6f8: mov rsi, rdi
    rsi = v4309;

    // 0x1426fd6ff: mov r9, rdi
    r9 = v4309;

    // 0x1426fd724: mov r11, rcx
    r11 = v4362;

    // 0x1426fd738: mov rdi, r10
    rdi = v4241;

    // 0x1426fd73b: xor rdi, rdx
    rdi = v4382;

    // 0x1426fd742: mov rsi, rdi
    rsi = v4393;

    // 0x1426fd749: mov r9, rdi
    r9 = v4393;

    // 0x1426fd772: mov rbx, rcx
    rbx = v4450;

    // 0x1426fd786: mov rdi, r10
    rdi = v4241;

    // 0x1426fd789: xor rdi, rdx
    rdi = v4470;

    // 0x1426fd790: mov rsi, rdi
    rsi = v4481;

    // 0x1426fd797: mov r9, rdi
    r9 = v4481;

    // 0x1426fd7e1: add r8, rax
    r8 = t17;

    // 0x1426fd7e4: mov rdx, rbx
    rdx = v4457;

    // 0x1426fd853: mov rcx, r12
    rcx = v4211;

    // 0x1426fd856: or rcx, rdx
    rcx = v4737;

    // 0x1426fd861: add rax, qword ptr [rbp - 0x30]
    rax = t18;

    // 0x1426fd865: sub rax, r8
    rax = v4779;

    // 0x1426fd868: add r14, r13
    r14 = t19;

    // 0x1426fd86b: add r14, r8
    r14 = v4795;

    // 0x1426fd86e: imul rax, r15
    rax = v4787;

    // 0x1426fd872: add r14, rax
    r14 = t20;

    // 0x1426fd898: mov rcx, rax
    rcx = v4836;

    // 0x1426fd8a8: mov r11, rdx
    r11 = v4857;

    // 0x1426fd8ab: mov rbx, rsi
    rbx = v4868;

    // 0x1426fd8cd: mov rax, rcx
    rax = v4866;

    // 0x1426fd8de: mov r13, rax
    r13 = v4935;

    // 0x1426fd902: mov r15, rbx
    r15 = v4886;

    // 0x1426fdb6f: mov rax, qword ptr [rbp - 0xd0]
    rax = v5446;

    // 0x1426fdb83: mov rax, qword ptr [rbp - 0x28]
    rax = v5653;

    // 0x1426fdbbd: mov rax, qword ptr [rbp - 0x20]
    rax = v5692;

    // 0x1426fdbe3: mov r11, qword ptr [rbp - 0xd8]
    r11 = v5560;

    // 0x1426fdbea: mov rax, qword ptr [rbp - 0x10]
    rax = v5603;

    // 0x1426fdc2e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5692;

    // 0x1426fdc9b: mov rax, qword ptr [rbp - 0x28]
    rax = v5653;

    // 0x1426fdd90: mov rax, qword ptr [rbp - 0x10]
    rax = v6202;

    // 0x1426fddfb: mov rdx, rcx
    rdx = v6986;

    // 0x1426fe089: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4815;

    // 0x1426fe094: mov r14, r9
    r14 = v8082;

    // 0x1426fe097: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3729;

    // 0x1426fe09e: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4241;

    // 0x1426fe0b0: mov rdx, rcx
    rdx = v8102;

    // 0x1426fe0b3: mov r9, rcx
    r9 = v8102;

    // 0x1426fe0c7: mov r10, qword ptr [rbp - 0xe8]
    r10 = v4663;

    // 0x1426fe0d8: or rax, rsi
    rax = v8159;

    // 0x1426fe0dd: mov rsi, r9
    rsi = v8119;

    // 0x1426fe10f: or rax, rdi
    rax = v8244;

    // 0x1426fe119: mov rsi, r12
    rsi = v8267;

    // 0x1426fe11c: sub rsi, rax
    rsi = v8269;

    // 0x1426fe11f: mov r9, qword ptr [rbp - 0x68]
    r9 = v4757;

    // 0x1426fe12e: sub rdx, rax
    rdx = v8285;

    // 0x1426fe131: sub rdx, rsi
    rdx = v8287;

    // 0x1426fe134: mov r15, qword ptr [rbp - 0x70]
    r15 = v2849;

    // 0x1426fe138: imul rdx, r15
    rdx = v8295;

    // 0x1426fe15a: add rax, rsi
    rax = v8281;

    // 0x1426fe176: mov r8, qword ptr [rbp - 0x88]
    r8 = v4148;

    // 0x1426fe17d: sub r8, r9
    r8 = v8401;

    // 0x1426fe180: add r9, qword ptr [rbp - 0x90]
    r9 = v4179;

    // 0x1426fe187: imul r8, r15
    r8 = v8403;

    // 0x1426fe1d4: mov r13, qword ptr [rbp - 0xb8]
    r13 = v2807;

    // 0x1426fe1de: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2853;

    // 0x1426fe1e2: sub rdx, rax
    rdx = t21;

    // 0x1426fe1ef: add rcx, rdx
    rcx = t22;

    // 0x1426fe1f2: imul rcx, r15
    rcx = v8574;

    // 0x1426fe1f6: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2805;

    // 0x1426fe1fd: add rax, rbx
    rax = t23;

    // 0x1426fe200: add rax, rcx
    rax = t24;

    // 0x1426fe212: sub rbx, r12
    rbx = t25;

    // 0x1426fe222: add rcx, rbx
    rcx = t26;

    // 0x1426fe22f: add rdx, rcx
    rdx = t27;

    // 0x1426fe23c: mov r9, r15
    r9 = v8606;

    // 0x1426fe246: mov rsi, r9
    rsi = v8654;

    // 0x1426fe24d: mov rdi, r9
    rdi = v8654;

    // 0x1426fe250: mov al, byte ptr [rbp - 0x38]
    rax = t28;

    // 0x1426fe253: mov ecx, eax
    rcx = t29;

    // 0x1426fe26a: mov r11, r15
    r11 = v8606;

    // 0x1426fe274: mov rsi, r11
    rsi = v8708;

    // 0x1426fe27b: mov r9, r11
    r9 = v8708;

    // 0x1426fe27e: mov ecx, eax
    rcx = t30;

    // 0x1426fe2b6: mov r8, r15
    r8 = v8606;

    // 0x1426fe2c0: mov rsi, r8
    rsi = v8804;

    // 0x1426fe2c7: mov r14, r8
    r14 = v8804;

    // 0x1426fe2ca: mov ecx, eax
    rcx = t31;

    // 0x1426fe306: mov r10, r15
    r10 = v8606;

    // 0x1426fe310: mov rsi, r10
    rsi = v8901;

    // 0x1426fe317: mov r14, r10
    r14 = v8901;

    // 0x1426fe31a: mov ecx, eax
    rcx = t32;

    // 0x1426fe34d: mov r14, rcx
    r14 = v8976;

    // 0x1426fe35d: add rcx, rbx
    rcx = t33;

    // 0x1426fe36a: add rax, rcx
    rax = t34;

    // 0x1426fe37a: mov r8, r13
    r8 = v8553;

    // 0x1426fe37d: add rcx, rbx
    rcx = t35;

    // 0x1426fe384: sub rcx, rax
    rcx = v9023;

    // 0x1426fe387: mov r13, rax
    r13 = v9031;

    // 0x1426fe394: add rax, rcx
    rax = t36;

    // 0x1426fe39f: mov rbx, r14
    rbx = v8983;

    // 0x1426fe3b0: sub rsi, rdx
    rsi = v9085;

    // 0x1426fe3b3: add rdx, r12
    rdx = v8267;

    // 0x1426fe3b6: mov r14, r12
    r14 = v8267;

    // 0x1426fe3b9: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2849;

    // 0x1426fe3bd: imul rsi, rdi
    rsi = v9093;

    // 0x1426fe3d2: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3521;

    // 0x1426fe3df: mov rsi, rcx
    rsi = v9130;

    // 0x1426fe3ff: add r13, r14
    r13 = v9109;

    // 0x1426fe40a: add r14, rcx
    r14 = v9109;

    // 0x1426fe414: sub rax, rcx
    rax = v9167;

    // 0x1426fe466: mov r13, rcx
    r13 = v9292;

    // 0x1426fe47a: mov rsi, r15
    rsi = v9311;

    // 0x1426fe481: mov rax, r15
    rax = v9311;

    // 0x1426fe491: imul r8, rdi
    r8 = v9274;

    // 0x1426fe4a9: or r10, r11
    r10 = v8970;

    // 0x1426fe4ac: mov r15, qword ptr [rbp - 0x28]
    r15 = v8780;

    // 0x1426fe4b0: or r15, r10
    r15 = v9394;

    // 0x1426fe4b3: mov r9, qword ptr [rbp - 0x48]
    r9 = v4737;

    // 0x1426fe4b7: or r9, qword ptr [rbp - 0x98]
    r9 = v4122;

    // 0x1426fe4cc: mov r13, qword ptr [rbp - 0xf8]
    r13 = v3573;

    // 0x1426fe4d3: mov r8, r13
    r8 = v9425;

    // 0x1426fe4d6: xor r8, rdi
    r8 = t37;

    // 0x1426fe4d9: imul r8, rdi
    r8 = t38;

    // 0x1426fe4dd: mov rsi, r8
    rsi = v9436;

    // 0x1426fe4e0: shr rsi, 0x3c
    rsi = t39;

    // 0x1426fe4e4: mov rdx, r8
    rdx = v9436;

    // 0x1426fe4e9: shr rdx, cl
    rdx = t40;

    // 0x1426fe4ec: mov ecx, esi
    rcx = t41;

    // 0x1426fe4ee: shr rdx, cl
    rdx = t42;

    // 0x1426fe4f1: xor rdx, r8
    rdx = t43;

    // 0x1426fe4f4: imul rdx, rdi
    rdx = t44;

    // 0x1426fe502: mov r8, r13
    r8 = v9425;

    // 0x1426fe505: xor r8, rdi
    r8 = t45;

    // 0x1426fe508: imul r8, rdi
    r8 = t46;

    // 0x1426fe50c: mov rsi, r8
    rsi = v9492;

    // 0x1426fe50f: shr rsi, 0x3c
    rsi = t47;

    // 0x1426fe513: mov r11, r8
    r11 = v9492;

    // 0x1426fe518: shr r11, cl
    r11 = t48;

    // 0x1426fe51b: mov ecx, esi
    rcx = t49;

    // 0x1426fe51d: shr r11, cl
    r11 = t50;

    // 0x1426fe520: xor r11, r8
    r11 = t51;

    // 0x1426fe523: imul r11, rdi
    r11 = t52;

    // 0x1426fe527: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2849;

    // 0x1426fe52b: mov r8, qword ptr [rbp - 0x18]
    r8 = v9047;

    // 0x1426fe52f: imul r8, rcx
    r8 = v9539;

    // 0x1426fe53d: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4241;

    // 0x1426fe54f: add r12, rsi
    r12 = v9117;

    // 0x1426fe556: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9227;

    // 0x1426fe55a: imul rsi, rcx
    rsi = v9583;

    // 0x1426fe56c: mov rcx, r12
    rcx = v9600;

    // 0x1426fe572: or r15, r9
    r15 = v9396;

    // 0x1426fe579: imul rcx, r15
    rcx = v9604;

    // 0x1426fe581: xor r11, rdx
    r11 = t53;

    // 0x1426fe58e: xor r9, r11
    r9 = t54;

    // 0x1426fe5a2: mov r11, r13
    r11 = v9425;

    // 0x1426fe5a5: xor r11, rdi
    r11 = t55;

    // 0x1426fe5a8: imul r11, rdi
    r11 = t56;

    // 0x1426fe5ac: mov rsi, r11
    rsi = v9676;

    // 0x1426fe5af: shr rsi, 0x3c
    rsi = t57;

    // 0x1426fe5b3: mov r14, r11
    r14 = v9676;

    // 0x1426fe5b8: shr r14, cl
    r14 = t58;

    // 0x1426fe5bb: mov ecx, esi
    rcx = t59;

    // 0x1426fe5bd: shr r14, cl
    r14 = t60;

    // 0x1426fe5c0: xor r14, r11
    r14 = t61;

    // 0x1426fe5c3: imul r14, rdi
    r14 = t62;

    // 0x1426fe5c7: xor r14, rdx
    r14 = t63;

    // 0x1426fe5d4: xor rcx, r14
    rcx = t64;

    // 0x1426fe5e0: or rcx, r9
    rcx = t65;

    // 0x1426fe5e3: sete dil
    rdi = t66;

    // 0x1426fe5f1: mov r11, r13
    r11 = v9425;

    // 0x1426fe5f4: xor r11, r9
    r11 = t67;

    // 0x1426fe5f7: imul r11, r9
    r11 = t68;

    // 0x1426fe5fb: mov rsi, r11
    rsi = v9768;

    // 0x1426fe5fe: shr rsi, 0x3c
    rsi = t69;

    // 0x1426fe602: mov r14, r11
    r14 = v9768;

    // 0x1426fe607: shr r14, cl
    r14 = t70;

    // 0x1426fe60a: mov ecx, esi
    rcx = t71;

    // 0x1426fe60c: shr r14, cl
    r14 = t72;

    // 0x1426fe60f: xor r14, r11
    r14 = t73;

    // 0x1426fe612: imul r14, r9
    r14 = t74;

    // 0x1426fe616: xor r14, rdx
    r14 = t75;

    // 0x1426fe626: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9175;

    // 0x1426fe633: sete cl
    rcx = t76;

    // 0x1426fe63d: and ecx, edi
    rcx = t77;

    // 0x1426fe63f: mov r10, rcx
    r10 = v9843;

    // 0x1426fe650: mov rcx, r13
    rcx = v9425;

    // 0x1426fe653: xor rcx, rdi
    rcx = t78;

    // 0x1426fe656: imul rcx, rdi
    rcx = t79;

    // 0x1426fe65a: mov rsi, rcx
    rsi = v9874;

    // 0x1426fe65d: shr rsi, 0x3c
    rsi = t80;

    // 0x1426fe661: mov r8, rcx
    r8 = v9874;

    // 0x1426fe664: mov r9, rcx
    r9 = v9874;

    // 0x1426fe669: shr r8, cl
    r8 = t81;

    // 0x1426fe66c: mov ecx, esi
    rcx = t82;

    // 0x1426fe66e: shr r8, cl
    r8 = t83;

    // 0x1426fe671: xor r8, r9
    r8 = t84;

    // 0x1426fe674: imul r8, rdi
    r8 = t85;

    // 0x1426fe678: xor r8, rdx
    r8 = t86;

    // 0x1426fe682: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9630;

    // 0x1426fe68a: mov rcx, r8
    rcx = v9921;

    // 0x1426fe68d: sub rcx, rdi
    rcx = t87;

    // 0x1426fe69a: add rsi, rcx
    rsi = t88;

    // 0x1426fe69d: imul rsi, r10
    rsi = t89;

    // 0x1426fe6a1: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9405;

    // 0x1426fe6a5: mov rbx, qword ptr [rbp - 0x30]
    rbx = v8983;

    // 0x1426fe6af: lea r11, [rdx + rsi]
    r11 = t90;

    // 0x1426fe6b3: neg r11
    r11 = t91;

    // 0x1426fe6b6: mov r9, r11
    r9 = v9991;

    // 0x1426fe6bd: add rdi, rsi
    rdi = t92;

    // 0x1426fe6c0: add rdi, r9
    rdi = v10005;

    // 0x1426fe6c3: sub r12, rdi
    r12 = t93;

    // 0x1426fe6ce: sub r11, r9
    r11 = v9991;

    // 0x1426fe6d1: sub r11, r12
    r11 = v10033;

    // 0x1426fe6de: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v2984;

    // 0x1426fe6ec: mov rdx, rcx
    rdx = v10060;

    // 0x1426fe6f3: mov r10, rcx
    r10 = v10060;

    // 0x1426fe6f6: mov r13, rcx
    r13 = v10060;

    // 0x1426fe726: sub rdx, rdi
    rdx = t94;

    // 0x1426fe729: sub rdx, rcx
    rdx = v10125;

    // 0x1426fe741: sub r10, rdi
    r10 = t95;

    // 0x1426fe744: sub r10, r12
    r10 = v10170;

    // 0x1426fe747: sub r10, r11
    r10 = v10178;

    // 0x1426fe74a: imul rdx, qword ptr [rbp - 0x78]
    rdx = v10133;

    // 0x1426fe74f: sub r10, rdx
    r10 = t96;

    // 0x1426fe75c: add rdi, r10
    rdi = t97;

    // 0x1426fe76a: add rax, rsi
    rax = t98;

    // 0x1426fe76d: add rax, r9
    rax = v10232;

    // 0x1426fe770: add rax, rcx
    rax = v10240;

    // 0x1426fe773: add rax, rdx
    rax = t99;

    // 0x1426fe780: add rcx, rax
    rcx = t100;

    // 0x1426fe78b: add rcx, rdi
    rcx = v10266;

    // 0x1426fe792: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4534;

    // 0x1426fe7a0: mov rdi, r15
    rdi = v9832;

    // 0x1426fe7a3: sub rdi, qword ptr [rbp - 0xa8]
    rdi = t101;

    // 0x1426fe7bc: mov rcx, qword ptr [rbp - 0x188]
    rcx = v4100;

    // 0x1426fe7d4: mov dl, byte ptr [rbp - 0x88]
    rdx = t102;

    // 0x1426fe7da: or dl, byte ptr [rbp - 0x90]
    rdx = t103;

    // 0x1426fe7e0: or dl, byte ptr [rbp - 0xa0]
    rdx = t104;

    // 0x1426fe7e6: and dl, cl
    rdx = t105;

    // 0x1426fe7e8: movzx ecx, dl
    rcx = t106;

    // 0x1426fe7eb: mov r13, qword ptr [rbp - 0x30]
    r13 = v8983;

    // 0x1426fe807: mov r8, qword ptr [rbp - 0x140]
    r8 = v3560;

    // 0x1426fe80e: mov rsi, r8
    rsi = v10427;

    // 0x1426fe81f: mov rax, rsi
    rax = v10431;

    // 0x1426fe825: mov rcx, rax
    rcx = v10442;

    // 0x1426fe83b: mov rdx, r8
    rdx = v10427;

    // 0x1426fe855: mov r11, rax
    r11 = v10495;

    // 0x1426fe85a: add r11, rcx
    r11 = v10447;

    // 0x1426fe88b: mov rsi, r11
    rsi = v10510;

    // 0x1426fe892: mov rdi, r11
    rdi = v10510;

    // 0x1426fe8d3: mov rcx, r11
    rcx = v10510;

    // 0x1426fe942: mov rcx, r11
    rcx = v10900;

    // 0x1426fe945: mov rax, qword ptr [rbp - 0xa8]
    rax = v3495;

    // 0x1426fe94c: sub rcx, rax
    rcx = t107;

    // 0x1426fe94f: sub rcx, r12
    rcx = v10911;

    // 0x1426fe952: imul rcx, qword ptr [rbp - 0x78]
    rcx = v10919;

    // 0x1426fe957: add rcx, r12
    rcx = v10927;

    // 0x1426fe95a: add rax, rcx
    rax = t108;

    // 0x1426fe95d: neg rcx
    rcx = t109;

    // 0x1426fe960: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3347;

    // 0x1426fe96b: add rcx, rax
    rcx = v10939;

    // 0x1426fe97c: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v8375;

    // 0x1426fe987: mov rdi, rsi
    rdi = v10973;

    // 0x1426fe98a: mov r10, rsi
    r10 = v10973;

    // 0x1426fe99b: mov rsi, rdi
    rsi = v10983;

    // 0x1426fe9a2: add rsi, rdx
    rsi = v10975;

    // 0x1426fe9bf: mov r13, qword ptr [rbp - 0x1c8]
    r13 = v3508;

    // 0x1426fe9c6: imul r9, r13
    r9 = t110;

    // 0x1426fe9ca: add rdx, rdi
    rdx = v11009;

    // 0x1426fe9cd: add r9, rdx
    r9 = t111;

    // 0x1426fe9d0: mov rax, r9
    rax = v11033;

    // 0x1426fe9d8: sub rdi, rax
    rdi = v11003;

    // 0x1426fe9db: add rdi, r10
    rdi = v11013;

    // 0x1426fe9de: imul rdi, qword ptr [rbp - 0x68]
    rdi = t112;

    // 0x1426fe9e3: lea r8, [rax + rdi]
    r8 = v11063;

    // 0x1426fe9e7: add rsi, r8
    rsi = t113;

    // 0x1426fe9ea: sub r9, r8
    r9 = t114;

    // 0x1426fe9f7: imul r8, r13
    r8 = t115;

    // 0x1426fe9fb: add r8, rdx
    r8 = t116;

    // 0x1426fe9fe: sub r8, rax
    r8 = v11091;

    // 0x1426fea01: sub r8, rdi
    r8 = t117;

    // 0x1426fea04: mov r10, r8
    r10 = v11107;

    // 0x1426fea0c: sub r9, r10
    r9 = v11077;

    // 0x1426fea0f: mov r12, qword ptr [rbp - 0x148]
    r12 = v3632;

    // 0x1426fea1e: add rsi, rbx
    rsi = v11069;

    // 0x1426fea21: sub r8, rbx
    r8 = v11107;

    // 0x1426fea24: add r15, rdx
    r15 = v11025;

    // 0x1426fea27: add rdx, r13
    rdx = t118;

    // 0x1426fea2a: sub r15, rax
    r15 = v11153;

    // 0x1426fea2d: sub rdx, rax
    rdx = v11161;

    // 0x1426fea30: sub r15, rdi
    r15 = t119;

    // 0x1426fea33: sub rdx, rdi
    rdx = t120;

    // 0x1426fea36: sub r15, r10
    r15 = v11185;

    // 0x1426fea39: sub rdx, r10
    rdx = v11193;

    // 0x1426fea3c: sub r15, r9
    r15 = v11201;

    // 0x1426fea3f: sub rdx, r9
    rdx = v11209;

    // 0x1426fea47: add rsi, r8
    rsi = v11137;

    // 0x1426fea4a: sub r15, r8
    r15 = v11217;

    // 0x1426fea4d: sub rdx, r8
    rdx = v11225;

    // 0x1426fea50: imul r15, qword ptr [rbp - 0x78]
    r15 = v11245;

    // 0x1426fea55: add rsi, r15
    rsi = t121;

    // 0x1426fea58: sub rdx, r15
    rdx = t122;

    // 0x1426fea5f: add rdx, rsi
    rdx = v11265;

    // 0x1426fea62: mov r15, qword ptr [rbp - 0x1a0]
    r15 = v4884;

    // 0x1426fea7b: mov r14, qword ptr [rbp - 0x1b8]
    r14 = v4898;

    // 0x1426fea85: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v4935;

    // 0x1426fea9d: mov r13, rdi
    r13 = v11357;

    // 0x1426feaa0: mov r10, qword ptr [rbp - 0x1b0]
    r10 = v4886;

    // 0x1426feab3: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v9198;

    // 0x1426feaba: mov r8, qword ptr [rbp - 0x10]
    r8 = v9585;

    // 0x1426feabe: mov r9, qword ptr [rbp - 0xe0]
    r9 = v9350;

    // 0x1426fead6: mov rdi, r8
    rdi = v11422;

    // 0x1426feadd: or r14, rdi
    r14 = v11432;

    // 0x1426feafd: mov rbx, qword ptr [rbp - 0x110]
    rbx = v2673;

    // 0x1426feb04: mov r9, qword ptr [rbp - 0x40]
    r9 = v10278;

    // 0x1426feb25: mov rcx, r14
    rcx = v11439;

    // 0x1426feb39: or rcx, rdi
    rcx = v11596;

    // 0x1426feb4e: mov rdx, rcx
    rdx = v11603;

    // 0x1426feb51: mov r8, rcx
    r8 = v11603;

    // 0x1426feb63: mov rcx, rdx
    rcx = v11622;

    // 0x1426feb6a: add rcx, rsi
    rcx = v11614;

    // 0x1426feb87: mov r14, qword ptr [rbp - 0x1d0]
    r14 = v3547;

    // 0x1426feb8e: imul rax, r14
    rax = t123;

    // 0x1426feb92: add rsi, rdx
    rsi = v11642;

    // 0x1426feb95: add rax, rsi
    rax = v11660;

    // 0x1426feb98: mov rdi, rax
    rdi = v11672;

    // 0x1426feb9b: mov r13, qword ptr [rbp - 0x48]
    r13 = v9405;

    // 0x1426feba3: sub rdx, rdi
    rdx = v11642;

    // 0x1426feba6: add rdx, r8
    rdx = v11652;

    // 0x1426feba9: mov r15, qword ptr [rbp - 0x68]
    r15 = v9843;

    // 0x1426febb5: add rcx, r8
    rcx = v11710;

    // 0x1426febb8: sub rax, r8
    rax = v11672;

    // 0x1426febc5: imul r8, r14
    r8 = t124;

    // 0x1426febc9: add r8, rsi
    r8 = v11730;

    // 0x1426febcc: sub r8, rdi
    r8 = v11734;

    // 0x1426febcf: sub r8, rdx
    r8 = v11742;

    // 0x1426febd2: mov r9, r8
    r9 = v11750;

    // 0x1426febd5: mov r10, qword ptr [rbp - 0x38]
    r10 = v9971;

    // 0x1426febdd: sub rax, r9
    rax = v11720;

    // 0x1426febe8: add rcx, r10
    rcx = v11778;

    // 0x1426febeb: sub r8, r10
    r8 = v11750;

    // 0x1426febee: add rsi, r14
    rsi = v11658;

    // 0x1426febf1: sub rsi, rdi
    rsi = v11796;

    // 0x1426febf4: sub rsi, rdx
    rsi = v11804;

    // 0x1426febf7: sub rsi, r9
    rsi = v11812;

    // 0x1426febfa: sub rsi, rax
    rsi = v11820;

    // 0x1426febfd: mov r9, qword ptr [rbp - 0x20]
    r9 = v10099;

    // 0x1426fec05: add rcx, r8
    rcx = v11838;

    // 0x1426fec08: sub rsi, r8
    rsi = v11828;

    // 0x1426fec0b: imul rsi, qword ptr [rbp - 0x108]
    rsi = v11850;

    // 0x1426fec13: add rsi, rcx
    rsi = v11858;

    // 0x1426fec1d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8983;

    // 0x1426fec21: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9564;

    // 0x1426fec33: imul rax, qword ptr [rbp - 0x150]
    rax = t125;

    // 0x1426fec3b: mov r10, qword ptr [rbp - 0x98]
    r10 = v9549;

    // 0x1426fec42: sub r10, rcx
    r10 = v11895;

    // 0x1426fec45: mov rsi, rcx
    rsi = v11885;

    // 0x1426fec4c: add r10, rax
    r10 = v11891;

    // 0x1426fec4f: mov rax, r13
    rax = v11682;

    // 0x1426fec73: sub rcx, rbx
    rcx = v11941;

    // 0x1426fec81: add rax, rcx
    rax = v11977;

    // 0x1426fec84: mov r14, rcx
    r14 = v11977;

    // 0x1426fec8e: sub r10, rax
    r10 = v11918;

    // 0x1426fec9b: mov r8, qword ptr [rbp - 0x28]
    r8 = v9612;

    // 0x1426fec9f: imul rdi, r8
    rdi = v12010;

    // 0x1426fecb0: imul r13, r15
    r13 = t126;

    // 0x1426fecb8: mov rcx, rdx
    rcx = v11883;

    // 0x1426fecbb: sub rcx, rbx
    rcx = v12043;

    // 0x1426fecbe: sub rcx, r14
    rcx = v12045;

    // 0x1426fecc1: mov r15, rcx
    r15 = v12053;

    // 0x1426fecc4: mov rax, qword ptr [rbp - 0x38]
    rax = v9971;

    // 0x1426feccc: sub rdi, r13
    rdi = t127;

    // 0x1426feccf: mov rdx, rdi
    rdx = v12069;

    // 0x1426fecda: sub r10, r15
    r10 = v12002;

    // 0x1426fecdd: mov rax, r12
    rax = v11129;

    // 0x1426fecec: sub rcx, rsi
    rcx = v12053;

    // 0x1426fecef: mov rbx, r9
    rbx = v11836;

    // 0x1426fed04: imul r8, r12
    r8 = v12146;

    // 0x1426fed08: sub rdi, rdx
    rdi = v12069;

    // 0x1426fed0b: add r12, rdi
    r12 = t128;

    // 0x1426fed12: sub rdi, r12
    rdi = v12152;

    // 0x1426fed15: mov rcx, rdi
    rcx = v12172;

    // 0x1426fed20: or rbx, rax
    rbx = v12102;

    // 0x1426fed23: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3560;

    // 0x1426fed2a: mov rax, qword ptr [rbp - 0x138]
    rax = v3729;

    // 0x1426fed31: sub rcx, rax
    rcx = v12204;

    // 0x1426fed38: sub r11, rax
    r11 = v10900;

    // 0x1426fed3f: sub r11, rbx
    r11 = v12220;

    // 0x1426fed42: sub rcx, rbx
    rcx = v12208;

    // 0x1426fed45: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3061;

    // 0x1426fed49: imul r11, rsi
    r11 = v12230;

    // 0x1426fed4d: add r14, r11
    r14 = v12248;

    // 0x1426fed53: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3347;

    // 0x1426fed5e: add rcx, r14
    rcx = v12252;

    // 0x1426fed61: mov r13, qword ptr [rbp - 0x110]
    r13 = v2673;

    // 0x1426fed6f: mov r11, qword ptr [rbp - 0x1e8]
    r11 = v3437;

    // 0x1426fed7d: mov r11, qword ptr [rbp - 0x1e0]
    r11 = v3452;

    // 0x1426fed95: mov r14, qword ptr [rbp - 0xb8]
    r14 = v2807;

    // 0x1426fed9f: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v3586;

    // 0x1426feda6: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2805;

    // 0x1426fedad: sub rdx, rcx
    rdx = t129;

    // 0x1426fedb0: sub rdx, r11
    rdx = t130;

    // 0x1426fedbd: add rbx, rdx
    rbx = t131;

    // 0x1426fedcf: or r14, r9
    r14 = v12268;

    // 0x1426fede0: add rbx, rcx
    rbx = t132;

    // 0x1426fede3: add rbx, r11
    rbx = t133;

    // 0x1426fede6: add r14, rbx
    r14 = v12401;

    // 0x1426fedf0: mov rax, qword ptr [rbp - 0x1f0]
    rax = v3467;

    // 0x1426fee10: mov rcx, qword ptr [rbp - 0x108]
    rcx = v11945;

    // 0x1426fee17: sub rbx, rcx
    rbx = v12401;

    // 0x1426fee1a: mov rax, qword ptr [rbp - 0x150]
    rax = v3599;

    // 0x1426fee21: sub rax, rcx
    rax = v12457;

    // 0x1426fee24: mov rcx, qword ptr [rbp - 0x98]
    rcx = v9549;

    // 0x1426fee2b: add rbx, rcx
    rbx = v12449;

    // 0x1426fee2e: add rax, rcx
    rax = v12459;

    // 0x1426fee31: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v11977;

    // 0x1426fee38: sub rbx, rdx
    rbx = v12469;

    // 0x1426fee3b: sub rbx, r15
    rbx = v12487;

    // 0x1426fee3e: sub rax, rdx
    rax = v12477;

    // 0x1426fee41: sub rax, r15
    rax = v12503;

    // 0x1426fee44: sub rbx, r10
    rbx = v12495;

    // 0x1426fee47: sub rax, r10
    rax = v12511;

    // 0x1426fee4a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11885;

    // 0x1426fee4e: add rcx, r11
    rcx = v12443;

    // 0x1426fee51: add rcx, qword ptr [rbp - 0x48]
    rcx = v11928;

    // 0x1426fee55: add rcx, rdx
    rcx = v12485;

    // 0x1426fee58: add rcx, qword ptr [rbp - 0x68]
    rcx = v12108;

    // 0x1426fee5c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v12131;

    // 0x1426fee60: sub rbx, rdx
    rbx = v12519;

    // 0x1426fee63: sub rax, rdx
    rax = v12527;

    // 0x1426fee66: add rcx, rdx
    rcx = v12569;

    // 0x1426fee69: imul rbx, rsi
    rbx = v12571;

    // 0x1426fee6d: sub rax, rbx
    rax = t134;

    // 0x1426fee70: add rcx, rbx
    rcx = v12595;

    // 0x1426fee77: add rcx, rax
    rcx = v12607;

    // 0x1426fee8b: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3482;

    // 0x1426fee95: add r9, qword ptr [rbp - 0xf8]
    r9 = t135;

    // 0x1426fee9c: mov al, byte ptr [rbp - 0x88]
    rax = t136;

    // 0x1426feea2: or al, byte ptr [rbp - 0x7c]
    rax = t136;

    // 0x1426feea5: mov r14b, byte ptr [rbp - 0xa0]
    r14 = t137;

    // 0x1426feeac: or r14b, byte ptr [rbp - 0x90]
    r14 = t138;

    // 0x1426feeb3: or r14b, al
    r14 = t139;

    // 0x1426feec6: sub cl, r9b
    rcx = t140;

    // 0x1426feec9: mov eax, r14d
    rax = t141;

    // 0x1426feecc: and al, 1
    rax = t142;

    // 0x1426feece: mul cl
    rax = t143;

    // 0x1426feed0: mov ecx, eax
    rcx = t144;

    // 0x1426feed2: mov r15, qword ptr [rbp - 0x1f8]
    r15 = v3218;

    // 0x1426feee5: mov r10, qword ptr [rbp - 0x70]
    r10 = v2849;

    // 0x1426feef3: add cl, r9b
    rcx = t145;

    // 0x1426feef8: sub al, cl
    rax = t146;

    // 0x1426feefc: shr r9, 8
    r9 = t147;

    // 0x1426fef04: sub r11, r9
    r11 = t148;

    // 0x1426fef07: movzx ebx, r14b
    rbx = t149;

    // 0x1426fef0b: and ebx, 1
    rbx = t150;

    // 0x1426fef0e: imul rbx, r11
    rbx = t151;

    // 0x1426fef12: add rbx, r9
    rbx = t152;

    // 0x1426fef1f: mov rdx, r15
    rdx = v12720;

    // 0x1426fef2f: sub r9, rbx
    r9 = t153;

    // 0x1426fef36: add r9, rbx
    r9 = v12813;

    // 0x1426fef39: add al, cl
    rax = t154;

    // 0x1426fef42: mov rax, r9
    rax = v12860;

    // 0x1426fef45: shr rax, 0x30
    rax = t155;

    // 0x1426fef57: shr r9, 0x20
    r9 = t156;

    // 0x1426fef9b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v12182;

    // 0x1426fef9f: sub rdi, rsi
    rdi = v12172;

    // 0x1426fefac: add rax, rdi
    rax = t157;

    // 0x1426fefaf: imul rax, qword ptr [rbp - 0x78]
    rax = v12970;

    // 0x1426fefb4: sub rdi, rax
    rdi = t158;

    // 0x1426fefc1: add rcx, rdi
    rcx = t159;

    // 0x1426fefd3: add r8, qword ptr [rbp - 0x10]
    r8 = t160;

    // 0x1426fefd7: add r8, qword ptr [rbp - 0x38]
    r8 = v13012;

    // 0x1426fefdb: add r8, r12
    r8 = v13020;

    // 0x1426fefde: add r8, rsi
    r8 = v13028;

    // 0x1426fefe1: add r8, rax
    r8 = t161;

    // 0x1426fefe4: add r8, rcx
    r8 = v13044;

    // 0x1426feff1: add rax, r8
    rax = t162;

    // 0x1426feff4: add rax, qword ptr [rbp - 0x40]
    rax = t163;

    // 0x1426feff8: mov r12, r13
    r12 = v12282;

    // 0x1426ff002: pop rbp
    rbp = v2057;

    // 0x14041fd7f: mov rsp, r12
    rsp = v13078;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10961;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11285;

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
    r9 = v11862;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12274;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v12295;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v12308;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12409;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12428;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12619;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14005582b: mov rsi, rdx
    rsi = v13162;

    // 0x14005582e: mov rax, rcx
    rax = v13106;

    // 0x140055831: movabs rdx, 0xc9d87022f00c6780
    rdx = 0xc9d87022f00c6780;

    // 0x14005583b: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140055845: mov r10, r8
    r10 = v13112;

    // 0x140055848: imul r10, r9
    r10 = t164;

    // 0x14005584c: mov rbx, r10
    rbx = v13250;

    // 0x14005584f: shr rbx, 0x20
    rbx = t165;

    // 0x140055853: mov rcx, r10
    rcx = v13250;

    // 0x140055856: shr rcx, 0x3c
    rcx = t166;

    // 0x14005585a: shr rbx, cl
    rbx = t167;

    // 0x14005585d: xor rbx, r10
    rbx = t168;

    // 0x140055860: imul rbx, r9
    rbx = t169;

    // 0x140055864: xor rbx, r8
    rbx = t170;

    // 0x14005586a: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14005587d: imul rax, rbx
    rax = t171;

    // 0x14005588b: xor rdi, r8
    rdi = t172;

    // 0x14005588e: xor rdi, rax
    rdi = t173;

    // 0x140055891: imul rbx, rdx
    rbx = t174;

    // 0x14005589c: sub rax, rbx
    rax = t175;

    // 0x14005589f: mov rcx, rdi
    rcx = v13325;

    // 0x1400558a2: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t176;
    *(uint8_t*)0x7fff001fee4e = t177;
    *(uint8_t*)0x7fff001fee4d = t178;
    *(uint8_t*)0x7fff001fee4c = t179;
    *(uint8_t*)0x7fff001fee4b = t180;
    *(uint8_t*)0x7fff001fee4a = t181;
    *(uint8_t*)0x7fff001fee49 = t182;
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
    *(uint8_t*)0x7fff001fee77 = t183;
    *(uint8_t*)0x7fff001fee76 = t184;
    *(uint8_t*)0x7fff001fee75 = t185;
    *(uint8_t*)0x7fff001fee74 = t186;
    *(uint8_t*)0x7fff001fee73 = t187;
    *(uint8_t*)0x7fff001fee72 = t188;
    *(uint8_t*)0x7fff001fee71 = t189;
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
    *(uint8_t*)0x7fff001fee97 = t190;
    *(uint8_t*)0x7fff001fee96 = t191;
    *(uint8_t*)0x7fff001fee95 = t192;
    *(uint8_t*)0x7fff001fee94 = t193;
    *(uint8_t*)0x7fff001fee93 = t194;
    *(uint8_t*)0x7fff001fee92 = t195;
    *(uint8_t*)0x7fff001fee91 = t196;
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
    *(uint8_t*)0x7fff001feecf = t197;
    *(uint8_t*)0x7fff001feece = t198;
    *(uint8_t*)0x7fff001feecd = t199;
    *(uint8_t*)0x7fff001feecc = t200;
    *(uint8_t*)0x7fff001feecb = t201;
    *(uint8_t*)0x7fff001feeca = t202;
    *(uint8_t*)0x7fff001feec9 = t203;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t204;
    *(uint8_t*)0x7fff001fee26 = t205;
    *(uint8_t*)0x7fff001fee25 = t206;
    *(uint8_t*)0x7fff001fee24 = t207;
    *(uint8_t*)0x7fff001fee23 = t208;
    *(uint8_t*)0x7fff001fee22 = t209;
    *(uint8_t*)0x7fff001fee21 = t210;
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
    *(uint8_t*)0x7fff001fef2f = t211;
    *(uint8_t*)0x7fff001fef2e = t212;
    *(uint8_t*)0x7fff001fef2d = t213;
    *(uint8_t*)0x7fff001fef2c = t214;
    *(uint8_t*)0x7fff001fef2b = t215;
    *(uint8_t*)0x7fff001fef2a = t216;
    *(uint8_t*)0x7fff001fef29 = t217;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t218;
    *(uint8_t*)0x7fff001fef3e = t219;
    *(uint8_t*)0x7fff001fef3d = t220;
    *(uint8_t*)0x7fff001fef3c = t221;
    *(uint8_t*)0x7fff001fef3b = t222;
    *(uint8_t*)0x7fff001fef3a = t223;
    *(uint8_t*)0x7fff001fef39 = t224;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t225;
    *(uint8_t*)0x7fff001fef46 = t226;
    *(uint8_t*)0x7fff001fef45 = t227;
    *(uint8_t*)0x7fff001fef44 = t228;
    *(uint8_t*)0x7fff001fef43 = t229;
    *(uint8_t*)0x7fff001fef42 = t230;
    *(uint8_t*)0x7fff001fef41 = t231;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t232;
    *(uint8_t*)0x7fff001fef66 = t233;
    *(uint8_t*)0x7fff001fef65 = t234;
    *(uint8_t*)0x7fff001fef64 = t235;
    *(uint8_t*)0x7fff001fef63 = t236;
    *(uint8_t*)0x7fff001fef62 = t237;
    *(uint8_t*)0x7fff001fef61 = t238;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t239;
    *(uint8_t*)0x7fff001fef96 = t240;
    *(uint8_t*)0x7fff001fef95 = t241;
    *(uint8_t*)0x7fff001fef94 = t242;
    *(uint8_t*)0x7fff001fef93 = t243;
    *(uint8_t*)0x7fff001fef92 = t244;
    *(uint8_t*)0x7fff001fef91 = t245;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t246;
    *(uint8_t*)0x7fff001fef9e = t247;
    *(uint8_t*)0x7fff001fef9d = t248;
    *(uint8_t*)0x7fff001fef9c = t249;
    *(uint8_t*)0x7fff001fef9b = t250;
    *(uint8_t*)0x7fff001fef9a = t251;
    *(uint8_t*)0x7fff001fef99 = t252;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t253;
    *(uint8_t*)0x7fff001fefb6 = t254;
    *(uint8_t*)0x7fff001fefb5 = t255;
    *(uint8_t*)0x7fff001fefb4 = t256;
    *(uint8_t*)0x7fff001fefb3 = t257;
    *(uint8_t*)0x7fff001fefb2 = t258;
    *(uint8_t*)0x7fff001fefb1 = t259;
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

    // 0x1403d5d63: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14003bdfd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14003be0e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1426fd16b: push rbp
    *(uint8_t*)0x7fff001fee37 = t232;
    *(uint8_t*)0x7fff001fee36 = t233;
    *(uint8_t*)0x7fff001fee35 = t234;
    *(uint8_t*)0x7fff001fee34 = t235;
    *(uint8_t*)0x7fff001fee33 = t236;
    *(uint8_t*)0x7fff001fee32 = t237;
    *(uint8_t*)0x7fff001fee31 = t238;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1426fd176: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x1426fd1a9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4f78b86bd82ab457;

    // 0x1426fd1ac: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1426fd1bd: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4f78b86bd82ab458;

    // 0x1426fd1ce: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t260;
    *(uint8_t*)0x7fff001fee06 = t261;
    *(uint8_t*)0x7fff001fee05 = t262;
    *(uint8_t*)0x7fff001fee04 = t263;
    *(uint8_t*)0x7fff001fee03 = t264;
    *(uint8_t*)0x7fff001fee02 = t265;
    *(uint8_t*)0x7fff001fee01 = t266;
    *(uint64_t*)0x7fff001fee00 = v2853;

    // 0x1426fd1d2: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t267;
    *(uint8_t*)0x7fff001fed86 = t268;
    *(uint8_t*)0x7fff001fed85 = t269;
    *(uint8_t*)0x7fff001fed84 = t270;
    *(uint8_t*)0x7fff001fed83 = t271;
    *(uint8_t*)0x7fff001fed82 = t272;
    *(uint8_t*)0x7fff001fed81 = t273;
    *(uint64_t*)0x7fff001fed80 = v2805;

    // 0x1426fd26b: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0xfb;
    *(uint8_t*)0x7fff001fed7e = 0xff;
    *(uint8_t*)0x7fff001fed7d = 0xed;
    *(uint8_t*)0x7fff001fed7c = 0x91;
    *(uint8_t*)0x7fff001fed7b = 0x63;
    *(uint8_t*)0x7fff001fed7a = 0xf7;
    *(uint8_t*)0x7fff001fed79 = 0xb3;
    *(uint64_t*)0x7fff001fed78 = v2807;

    // 0x1426fd27b: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3061;

    // 0x1426fd28c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7938ab3aec344984;

    // 0x1426fd292: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1426fd2a5: mov qword ptr [rbp - 0x1c0], r14
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x60;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x4;
    *(uint64_t*)0x7fff001fec70 = v2984;

    // 0x1426fd2c0: mov dword ptr [rbp - 0x128], r15d
    *(uint8_t*)0x7fff001fed0b = 0x63;
    *(uint8_t*)0x7fff001fed0a = 0xf7;
    *(uint8_t*)0x7fff001fed09 = 0xb4;
    *(uint8_t*)0x7fff001fed08 = 0x20;
    *(uint32_t*)0x7fff001fed08 = 0x63f7b420;

    // 0x1426fd2df: mov qword ptr [rbp - 0x100], r10
    *(uint64_t*)0x7fff001fed30 = v2976;

    // 0x1426fd2f2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa2bf890316da47c7;

    // 0x1426fd2fb: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3218;

    // 0x1426fd33a: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2849;

    // 0x1426fd34e: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x3a609b630200080e;

    // 0x1426fd359: mov dword ptr [rbp - 0x12c], edx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint32_t*)0x7fff001fed04 = 0x0;

    // 0x1426fd364: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3347;

    // 0x1426fd371: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v3367;

    // 0x1426fd3dc: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3437;

    // 0x1426fd3ec: mov qword ptr [rbp - 0x1e0], r8
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3452;

    // 0x1426fd3fc: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = t274;
    *(uint8_t*)0x7fff001fec46 = t275;
    *(uint8_t*)0x7fff001fec45 = t276;
    *(uint8_t*)0x7fff001fec44 = t277;
    *(uint8_t*)0x7fff001fec43 = t278;
    *(uint8_t*)0x7fff001fec42 = t279;
    *(uint8_t*)0x7fff001fec41 = t280;
    *(uint64_t*)0x7fff001fec40 = v3467;

    // 0x1426fd407: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x21;
    *(uint8_t*)0x7fff001fed1e = 0x9d;
    *(uint8_t*)0x7fff001fed1d = 0x63;
    *(uint8_t*)0x7fff001fed1c = 0xa0;
    *(uint8_t*)0x7fff001fed1b = 0x89;
    *(uint8_t*)0x7fff001fed1a = 0xd7;
    *(uint8_t*)0x7fff001fed19 = 0xb0;
    *(uint64_t*)0x7fff001fed18 = v3482;

    // 0x1426fd413: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t281;
    *(uint8_t*)0x7fff001fed8e = t282;
    *(uint8_t*)0x7fff001fed8d = t283;
    *(uint8_t*)0x7fff001fed8c = t284;
    *(uint8_t*)0x7fff001fed8b = t285;
    *(uint8_t*)0x7fff001fed8a = t286;
    *(uint8_t*)0x7fff001fed89 = t287;
    *(uint64_t*)0x7fff001fed88 = v3495;

    // 0x1426fd41f: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t288;
    *(uint8_t*)0x7fff001fec6e = t289;
    *(uint8_t*)0x7fff001fec6d = t290;
    *(uint8_t*)0x7fff001fec6c = t291;
    *(uint8_t*)0x7fff001fec6b = t292;
    *(uint8_t*)0x7fff001fec6a = t293;
    *(uint8_t*)0x7fff001fec69 = t294;
    *(uint64_t*)0x7fff001fec68 = v3508;

    // 0x1426fd42e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v3521;

    // 0x1426fd43d: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x3d;
    *(uint64_t*)0x7fff001fecd8 = v3534;

    // 0x1426fd44c: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t295;
    *(uint8_t*)0x7fff001fec66 = t296;
    *(uint8_t*)0x7fff001fec65 = t297;
    *(uint8_t*)0x7fff001fec64 = t298;
    *(uint8_t*)0x7fff001fec63 = t299;
    *(uint8_t*)0x7fff001fec62 = t300;
    *(uint8_t*)0x7fff001fec61 = t301;
    *(uint64_t*)0x7fff001fec60 = v3547;

    // 0x1426fd45b: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3560;

    // 0x1426fd46a: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t302;
    *(uint8_t*)0x7fff001fed3e = t303;
    *(uint8_t*)0x7fff001fed3d = t304;
    *(uint8_t*)0x7fff001fed3c = t305;
    *(uint8_t*)0x7fff001fed3b = t306;
    *(uint8_t*)0x7fff001fed3a = t307;
    *(uint8_t*)0x7fff001fed39 = t308;
    *(uint64_t*)0x7fff001fed38 = v3573;

    // 0x1426fd479: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t309;
    *(uint8_t*)0x7fff001fec5e = t310;
    *(uint8_t*)0x7fff001fec5d = t311;
    *(uint8_t*)0x7fff001fec5c = t312;
    *(uint8_t*)0x7fff001fec5b = t313;
    *(uint8_t*)0x7fff001fec5a = t314;
    *(uint8_t*)0x7fff001fec59 = t315;
    *(uint64_t*)0x7fff001fec58 = v3586;

    // 0x1426fd488: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t316;
    *(uint8_t*)0x7fff001fece6 = t317;
    *(uint8_t*)0x7fff001fece5 = t318;
    *(uint8_t*)0x7fff001fece4 = t319;
    *(uint8_t*)0x7fff001fece3 = t320;
    *(uint8_t*)0x7fff001fece2 = t321;
    *(uint8_t*)0x7fff001fece1 = t322;
    *(uint64_t*)0x7fff001fece0 = v3599;

    // 0x1426fd49d: mov dword ptr [rbp - 0x7c], eax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x1426fd4d1: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3632;

    // 0x1426fd582: mov qword ptr [rbp - 0x138], r13
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3729;

    // 0x1426fd5b8: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x31;
    *(uint8_t*)0x7fff001feca6 = 0xc7;
    *(uint8_t*)0x7fff001feca5 = 0x74;
    *(uint8_t*)0x7fff001feca4 = 0x71;
    *(uint8_t*)0x7fff001feca3 = 0xea;
    *(uint8_t*)0x7fff001feca2 = 0x99;
    *(uint8_t*)0x7fff001feca1 = 0x3e;
    *(uint64_t*)0x7fff001feca0 = v3922;

    // 0x1426fd5d6: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0xd2;
    *(uint8_t*)0x7fff001fec9e = 0xe1;
    *(uint8_t*)0x7fff001fec9d = 0x52;
    *(uint8_t*)0x7fff001fec9c = 0x1c;
    *(uint8_t*)0x7fff001fec9b = 0x97;
    *(uint8_t*)0x7fff001fec9a = 0x2;
    *(uint8_t*)0x7fff001fec99 = 0xbf;
    *(uint64_t*)0x7fff001fec98 = v3962;

    // 0x1426fd5fd: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t323;
    *(uint8_t*)0x7fff001fedf6 = t324;
    *(uint8_t*)0x7fff001fedf5 = t325;
    *(uint8_t*)0x7fff001fedf4 = t326;
    *(uint8_t*)0x7fff001fedf3 = t327;
    *(uint8_t*)0x7fff001fedf2 = t328;
    *(uint8_t*)0x7fff001fedf1 = t329;
    *(uint64_t*)0x7fff001fedf0 = v4001;

    // 0x1426fd649: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0xbd;
    *(uint8_t*)0x7fff001fecae = 0x74;
    *(uint8_t*)0x7fff001fecad = 0x81;
    *(uint8_t*)0x7fff001fecac = 0xeb;
    *(uint8_t*)0x7fff001fecab = 0xfd;
    *(uint8_t*)0x7fff001fecaa = 0xab;
    *(uint8_t*)0x7fff001feca9 = 0xc3;
    *(uint64_t*)0x7fff001feca8 = v4100;

    // 0x1426fd65a: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4122;

    // 0x1426fd667: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t330;
    *(uint8_t*)0x7fff001fedae = t331;
    *(uint8_t*)0x7fff001fedad = t332;
    *(uint8_t*)0x7fff001fedac = t333;
    *(uint8_t*)0x7fff001fedab = t334;
    *(uint8_t*)0x7fff001fedaa = t335;
    *(uint8_t*)0x7fff001feda9 = t336;
    *(uint64_t*)0x7fff001feda8 = v4148;

    // 0x1426fd688: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t337;
    *(uint8_t*)0x7fff001feda6 = t338;
    *(uint8_t*)0x7fff001feda5 = t339;
    *(uint8_t*)0x7fff001feda4 = t340;
    *(uint8_t*)0x7fff001feda3 = t341;
    *(uint8_t*)0x7fff001feda2 = t342;
    *(uint8_t*)0x7fff001feda1 = t343;
    *(uint64_t*)0x7fff001feda0 = v4179;

    // 0x1426fd727: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x87;
    *(uint8_t*)0x7fff001fecbe = 0xe8;
    *(uint8_t*)0x7fff001fecbd = 0x24;
    *(uint8_t*)0x7fff001fecbc = 0x60;
    *(uint8_t*)0x7fff001fecbb = 0x62;
    *(uint8_t*)0x7fff001fecba = 0xf2;
    *(uint8_t*)0x7fff001fecb9 = 0xdb;
    *(uint64_t*)0x7fff001fecb8 = v4362;

    // 0x1426fd775: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0xbb;
    *(uint8_t*)0x7fff001fecb6 = 0xdc;
    *(uint8_t*)0x7fff001fecb5 = 0x5c;
    *(uint8_t*)0x7fff001fecb4 = 0xde;
    *(uint8_t*)0x7fff001fecb3 = 0xfb;
    *(uint8_t*)0x7fff001fecb2 = 0x70;
    *(uint8_t*)0x7fff001fecb1 = 0x5e;
    *(uint64_t*)0x7fff001fecb0 = v4450;

    // 0x1426fd7bc: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0xe0;
    *(uint8_t*)0x7fff001fecc6 = 0x6f;
    *(uint8_t*)0x7fff001fecc5 = 0x64;
    *(uint8_t*)0x7fff001fecc4 = 0x74;
    *(uint8_t*)0x7fff001fecc3 = 0x6f;
    *(uint8_t*)0x7fff001fecc2 = 0xcd;
    *(uint8_t*)0x7fff001fecc1 = 0x76;
    *(uint64_t*)0x7fff001fecc0 = v4534;

    // 0x1426fd7f7: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4241;

    // 0x1426fd803: mov dword ptr [rbp - 0xf0], edx
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1426fd816: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426fd823: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v4663;

    // 0x1426fd84f: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4737;

    // 0x1426fd859: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4757;

    // 0x1426fd875: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t344;
    *(uint8_t*)0x7fff001fed56 = t345;
    *(uint8_t*)0x7fff001fed55 = t346;
    *(uint8_t*)0x7fff001fed54 = t347;
    *(uint8_t*)0x7fff001fed53 = t348;
    *(uint8_t*)0x7fff001fed52 = t349;
    *(uint8_t*)0x7fff001fed51 = t350;
    *(uint64_t*)0x7fff001fed50 = v4815;

    // 0x1426fd8a1: mov dword ptr [rbp - 0x124], r9d
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint32_t*)0x7fff001fed0c = 0x0;

    // 0x1426fd8b5: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4898;

    // 0x1426fd8bf: mov dword ptr [rbp - 0x120], edi
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint8_t*)0x7fff001fed10 = 0x1;
    *(uint32_t*)0x7fff001fed10 = 0x1;

    // 0x1426fd8e1: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4935;

    // 0x1426fd8ef: mov qword ptr [rbp - 0x1a0], r11
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4884;

    // 0x1426fd905: mov qword ptr [rbp - 0x1b0], rbx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4886;

    // 0x1426fd911: cmp si, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426fd91a: cmp cx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426fd952: cmp r8w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426fd95f: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426fd971: cmp r14w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426fd97f: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426fda06: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v5446;

    // 0x1426fda1d: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426fda4b: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5560;

    // 0x1426fda6d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5603;

    // 0x1426fda8d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5653;

    // 0x1426fda9f: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v5692;

    // 0x1426fdab6: cmp r8w, si
    *(bytes<0>*)<sym> = 0x33b;

    // 0x1426fdabe: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5744;

    // 0x1426fdad0: mov dword ptr [rbp - 0x11c], r8d
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint32_t*)0x7fff001fed14 = 0x1;

    // 0x1426fdae1: test r14d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426fdaf7: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426fdb41: cmp dword ptr [rbp - 0x18], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426fdb48: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426fdbac: mov dword ptr [rbp - 0x5c], ebx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7;
    *(uint8_t*)0x7fff001fedd4 = 0xe;
    *(uint32_t*)0x7fff001fedd4 = 0x70e;

    // 0x1426fdbb1: cmp word ptr [rbp - 0x50], si
    *(bytes<0>*)<sym> = 0xff7e;

    // 0x1426fdbba: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1426fdc0c: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v6202;

    // 0x1426fdc2a: cmp dx, r12w
    *(bytes<0>*)<sym> = 0xfc54;

    // 0x1426fdc39: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x50;
    *(uint8_t*)0x7fff001fede0 = 0xf0;
    *(uint32_t*)0x7fff001fede0 = 0x50f0;

    // 0x1426fdc44: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6277;

    // 0x1426fdc61: mov dword ptr [rbp - 0x54], eax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x8;
    *(uint8_t*)0x7fff001feddd = 0x6b;
    *(uint8_t*)0x7fff001feddc = 0xac;
    *(uint32_t*)0x7fff001feddc = 0x86bac;

    // 0x1426fdc66: mov dword ptr [rbp - 0xd8], eax
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3;
    *(uint32_t*)0x7fff001fed58 = 0x3ac;

    // 0x1426fdc6e: cmp ax, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426fdc75: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1426fdc7a: mov dword ptr [rbp - 0x4c], ebx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x1;
    *(uint8_t*)0x7fff001fede4 = 0xd6;
    *(uint32_t*)0x7fff001fede4 = 0x1d6;

    // 0x1426fdc8b: cmp ax, r10w
    *(bytes<0>*)<sym> = 0x1d6;

    // 0x1426fdcbb: cmp dword ptr [rbp - 0x11c], eax
    *(bytes<0>*)<sym> = 0xffffff77;

    // 0x1426fdcdc: cmp word ptr [rbp - 0x5c], di
    *(bytes<0>*)<sym> = 0x89;

    // 0x1426fdce9: test r15d, 0x7ff
    *(bytes<0>*)<sym> = 0x60d;

    // 0x1426fdcfb: cmp word ptr [rbp - 0x10], di
    *(bytes<0>*)<sym> = 0xf9f3;

    // 0x1426fdd6d: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x78;

    // 0x1426fdd7f: cmp ax, dx
    *(bytes<0>*)<sym> = 0xff88;

    // 0x1426fdda3: cmp r13w, word ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x78;

    // 0x1426fddc2: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x730;

    // 0x1426fddd0: cmp r11w, dx
    *(bytes<0>*)<sym> = 0xff30;

    // 0x1426fde47: cmp si, dx
    *(bytes<0>*)<sym> = 0x1dc;

    // 0x1426fde50: cmp r8w, dx
    *(bytes<0>*)<sym> = 0x3b8;

    // 0x1426fde75: cmp r11w, dx
    *(bytes<0>*)<sym> = 0xffc5;

    // 0x1426fde93: cmp si, dx
    *(bytes<0>*)<sym> = 0xffdb;

    // 0x1426fdede: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x14d9622;

    // 0x1426fdeea: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0xcba7e8;

    // 0x1426fdf2b: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x53c;

    // 0x1426fdf43: cmp r13w, r12w
    *(bytes<0>*)<sym> = 0xfd51;

    // 0x1426fdf88: cmp dword ptr [rbp - 0x28], r14d
    *(bytes<0>*)<sym> = 0xfd3bc000;

    // 0x1426fdf9a: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x1a0000;

    // 0x1426fdfa5: cmp bx, word ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0xff00;

    // 0x1426fe00b: cmp ax, r8w
    *(bytes<0>*)<sym> = 0xff00;

    // 0x1426fe01a: cmp bx, si
    *(bytes<0>*)<sym> = 0x4e;

    // 0x1426fe043: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x4a7;

    // 0x1426fe059: cmp r11w, di
    *(bytes<0>*)<sym> = 0xffe2;

    // 0x1426fe0bc: cmp dword ptr [rbp - 0xf0], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426fe0e6: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426fe0ee: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426fe14a: cmp bl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426fe154: cmp bl, dil
    *(bytes<0>*)<sym> = 0x1f;

    // 0x1426fe166: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x61;
    *(uint8_t*)0x7fff001fed42 = 0xe5;
    *(uint8_t*)0x7fff001fed41 = 0x39;
    *(uint64_t*)0x7fff001fed40 = v8375;

    // 0x1426fe1a6: cmp si, dx
    *(bytes<0>*)<sym> = 0x1;

    // 0x1426fe1b7: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426fe1c6: mov dword ptr [r8 + r9], ecx
    *(uint8_t*)0x7fff001fecd3 = 0x61;
    *(uint8_t*)0x7fff001fecd2 = 0xe5;
    *(uint8_t*)0x7fff001fecd1 = 0x39;
    *(uint8_t*)0x7fff001fecd0 = 0xa4;
    *(uint32_t*)0x7fff001fecd0 = 0x61e539a4;

    // 0x1426fe253: mov ecx, eax
    *(bytes<0>*)<sym> = t351;

    // 0x1426fe27e: mov ecx, eax
    *(bytes<0>*)<sym> = t351;

    // 0x1426fe2a8: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8780;

    // 0x1426fe2ca: mov ecx, eax
    *(bytes<0>*)<sym> = t351;

    // 0x1426fe31a: mov ecx, eax
    *(bytes<0>*)<sym> = t351;

    // 0x1426fe33b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4a4905d280c9813e;

    // 0x1426fe397: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t352;
    *(uint8_t*)0x7fff001fee1e = t353;
    *(uint8_t*)0x7fff001fee1d = t354;
    *(uint8_t*)0x7fff001fee1c = t355;
    *(uint8_t*)0x7fff001fee1b = t356;
    *(uint8_t*)0x7fff001fee1a = t357;
    *(uint8_t*)0x7fff001fee19 = t358;
    *(uint64_t*)0x7fff001fee18 = v9047;

    // 0x1426fe3a2: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v8983;

    // 0x1426fe402: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v9175;

    // 0x1426fe40d: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xec;
    *(uint64_t*)0x7fff001fed48 = v9198;

    // 0x1426fe424: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9227;

    // 0x1426fe498: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x5;
    *(uint8_t*)0x7fff001fed51 = 0x58;
    *(uint64_t*)0x7fff001fed50 = v9350;

    // 0x1426fe4be: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v9405;

    // 0x1426fe4ec: mov ecx, esi
    *(bytes<0>*)<sym> = t359;

    // 0x1426fe51b: mov ecx, esi
    *(bytes<0>*)<sym> = t360;

    // 0x1426fe548: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9549;

    // 0x1426fe552: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v9564;

    // 0x1426fe55e: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v9585;

    // 0x1426fe575: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v9612;

    // 0x1426fe57d: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v9630;

    // 0x1426fe5bb: mov ecx, esi
    *(bytes<0>*)<sym> = t361;

    // 0x1426fe60a: mov ecx, esi
    *(bytes<0>*)<sym> = t362;

    // 0x1426fe623: cmp r14, rcx
    *(bytes<0>*)<sym> = t363;

    // 0x1426fe63d: and ecx, edi
    *(bytes<0>*)<sym> = t364;

    // 0x1426fe642: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t365;
    *(uint8_t*)0x7fff001fedce = t366;
    *(uint8_t*)0x7fff001fedcd = t367;
    *(uint8_t*)0x7fff001fedcc = t368;
    *(uint8_t*)0x7fff001fedcb = t369;
    *(uint8_t*)0x7fff001fedca = t370;
    *(uint8_t*)0x7fff001fedc9 = t371;
    *(uint64_t*)0x7fff001fedc8 = v9843;

    // 0x1426fe66c: mov ecx, esi
    *(bytes<0>*)<sym> = t372;

    // 0x1426fe67b: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t373;
    *(uint8_t*)0x7fff001fed3e = t374;
    *(uint8_t*)0x7fff001fed3d = t375;
    *(uint8_t*)0x7fff001fed3c = t376;
    *(uint8_t*)0x7fff001fed3b = t377;
    *(uint8_t*)0x7fff001fed3a = t378;
    *(uint8_t*)0x7fff001fed39 = t379;
    *(uint64_t*)0x7fff001fed38 = v9921;

    // 0x1426fe6ab: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v9971;

    // 0x1426fe710: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10099;

    // 0x1426fe73a: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0xdb;
    *(uint8_t*)0x7fff001fed36 = 0x16;
    *(uint8_t*)0x7fff001fed35 = 0x4b;
    *(uint8_t*)0x7fff001fed34 = 0xf;
    *(uint8_t*)0x7fff001fed33 = 0x3c;
    *(uint8_t*)0x7fff001fed32 = 0x9e;
    *(uint8_t*)0x7fff001fed31 = 0xed;
    *(uint64_t*)0x7fff001fed30 = v10152;

    // 0x1426fe78e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t380;
    *(uint8_t*)0x7fff001fedf6 = t381;
    *(uint8_t*)0x7fff001fedf5 = t382;
    *(uint8_t*)0x7fff001fedf4 = t383;
    *(uint8_t*)0x7fff001fedf3 = t384;
    *(uint8_t*)0x7fff001fedf2 = t385;
    *(uint8_t*)0x7fff001fedf1 = t386;
    *(uint64_t*)0x7fff001fedf0 = v10278;

    // 0x1426fe7e8: movzx ecx, dl
    *(bytes<0>*)<sym> = t387;
    *(bytes<0>*)<sym> = t388;

    // 0x1426fe8a1: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426fe8aa: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426fe8e9: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426fe8fb: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426fe90a: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426fe918: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426fea95: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426feaad: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426feac5: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x5;
    *(uint8_t*)0x7fff001ff009 = 0x58;
    *(uint64_t*)0x7fff001ff008 = v11397;

    // 0x1426feae3: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426feaec: test r13d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426feafa: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426feb08: mov qword ptr [rbx], r9
    *(uint8_t*)0x7fff001fee47 = t389;
    *(uint8_t*)0x7fff001fee46 = t390;
    *(uint8_t*)0x7fff001fee45 = t391;
    *(uint8_t*)0x7fff001fee44 = t392;
    *(uint8_t*)0x7fff001fee43 = t393;
    *(uint8_t*)0x7fff001fee42 = t394;
    *(uint8_t*)0x7fff001fee41 = t395;
    *(uint64_t*)0x7fff001fee40 = v11510;

    // 0x1426feb0b: mov qword ptr [rbx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t396;
    *(uint8_t*)0x7fff001fee4e = t397;
    *(uint8_t*)0x7fff001fee4d = t398;
    *(uint8_t*)0x7fff001fee4c = t399;
    *(uint8_t*)0x7fff001fee4b = t400;
    *(uint8_t*)0x7fff001fee4a = t401;
    *(uint8_t*)0x7fff001fee49 = t402;
    *(uint64_t*)0x7fff001fee48 = v10961;

    // 0x1426feb0f: mov qword ptr [rbx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t403;
    *(uint8_t*)0x7fff001fee76 = t404;
    *(uint8_t*)0x7fff001fee75 = t405;
    *(uint8_t*)0x7fff001fee74 = t406;
    *(uint8_t*)0x7fff001fee73 = t407;
    *(uint8_t*)0x7fff001fee72 = t408;
    *(uint8_t*)0x7fff001fee71 = t409;
    *(uint64_t*)0x7fff001fee70 = v11285;

    // 0x1426feb19: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426fec16: mov qword ptr [rbx + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t410;
    *(uint8_t*)0x7fff001fef2e = t411;
    *(uint8_t*)0x7fff001fef2d = t412;
    *(uint8_t*)0x7fff001fef2c = t413;
    *(uint8_t*)0x7fff001fef2b = t414;
    *(uint8_t*)0x7fff001fef2a = t415;
    *(uint8_t*)0x7fff001fef29 = t416;
    *(uint64_t*)0x7fff001fef28 = v11862;

    // 0x1426fec48: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11885;

    // 0x1426fec6f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11928;

    // 0x1426fec76: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v11945;

    // 0x1426fec87: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11977;

    // 0x1426fecb4: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t417;
    *(uint8_t*)0x7fff001fee26 = t418;
    *(uint8_t*)0x7fff001fee25 = t419;
    *(uint8_t*)0x7fff001fee24 = t420;
    *(uint8_t*)0x7fff001fee23 = t421;
    *(uint8_t*)0x7fff001fee22 = t422;
    *(uint8_t*)0x7fff001fee21 = t423;
    *(uint64_t*)0x7fff001fee20 = v12028;

    // 0x1426fecd6: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12079;

    // 0x1426fece8: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v12108;

    // 0x1426fecf6: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12131;

    // 0x1426fed1c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12182;

    // 0x1426fed68: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x84;
    *(uint8_t*)0x7fff001fef36 = 0xb;
    *(uint8_t*)0x7fff001fef35 = 0x1d;
    *(uint8_t*)0x7fff001fef34 = 0x2d;
    *(uint8_t*)0x7fff001fef33 = 0x3;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0x9c;
    *(uint64_t*)0x7fff001fef30 = v12274;

    // 0x1426fed76: mov qword ptr [r13 + 0x108], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v12295;

    // 0x1426fed84: mov qword ptr [r13 + 0x128], r11
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v12308;

    // 0x1426fede9: mov qword ptr [r13 + 0x150], r14
    *(uint8_t*)0x7fff001fef97 = t424;
    *(uint8_t*)0x7fff001fef96 = t425;
    *(uint8_t*)0x7fff001fef95 = t426;
    *(uint8_t*)0x7fff001fef94 = t427;
    *(uint8_t*)0x7fff001fef93 = t428;
    *(uint8_t*)0x7fff001fef92 = t429;
    *(uint8_t*)0x7fff001fef91 = t430;
    *(uint64_t*)0x7fff001fef90 = v12409;

    // 0x1426fedf7: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t431;
    *(uint8_t*)0x7fff001fef9e = t432;
    *(uint8_t*)0x7fff001fef9d = t433;
    *(uint8_t*)0x7fff001fef9c = t434;
    *(uint8_t*)0x7fff001fef9b = t435;
    *(uint8_t*)0x7fff001fef9a = t436;
    *(uint8_t*)0x7fff001fef99 = t437;
    *(uint64_t*)0x7fff001fef98 = v12428;

    // 0x1426fee7a: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t438;
    *(uint8_t*)0x7fff001fefb6 = t439;
    *(uint8_t*)0x7fff001fefb5 = t440;
    *(uint8_t*)0x7fff001fefb4 = t441;
    *(uint8_t*)0x7fff001fefb3 = t442;
    *(uint8_t*)0x7fff001fefb2 = t443;
    *(uint8_t*)0x7fff001fefb1 = t444;
    *(uint64_t*)0x7fff001fefb0 = v12619;

    // 0x1426feec9: mov eax, r14d
    *(bytes<0>*)<sym> = t445;

    // 0x1426feed0: mov ecx, eax
    *(bytes<0>*)<sym> = t446;

    // 0x1426fef07: movzx ebx, r14b
    *(bytes<0>*)<sym> = t447;
    *(bytes<0>*)<sym> = t448;

    // 0x1426fef0b: and ebx, 1
    *(bytes<0>*)<sym> = t449;

    // 0x1426fef49: mov byte ptr [r13 + 0x19f], al
    *(uint8_t*)0x7fff001fefdf = t450;
    *(uint8_t*)0x7fff001fefdf = t450;

    // 0x1426fef50: mov dword ptr [r13 + 0x199], r9d
    *(uint8_t*)0x7fff001fefdc = t451;
    *(uint8_t*)0x7fff001fefdb = t452;
    *(uint8_t*)0x7fff001fefda = t453;
    *(uint8_t*)0x7fff001fefd9 = t454;
    *(uint32_t*)0x7fff001fefd9 = t455;

    // 0x1426fef5b: mov word ptr [r13 + 0x19d], r9w
    *(uint8_t*)0x7fff001fefde = t456;
    *(uint8_t*)0x7fff001fefdd = t457;
    *(uint16_t*)0x7fff001fefdd = t458;

    // 0x1426fef75: mov qword ptr [r13 + 0x1a1], rax
    *(uint64_t*)0x7fff001fefe1 = v12916;

    // 0x1426fef94: mov qword ptr [r13 + 0x1a9], rax
    *(uint64_t*)0x7fff001fefe9 = v12939;

    // 0x14041fd82: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xfd;
    *(uint64_t*)0x7fff001fee38 = 0x14041fd87;

    // 0x14041fd8f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xfd;
    *(uint64_t*)0x7fff001feff8 = 0x14041fd93;

    // 0x140055822: push r14
    *(uint8_t*)0x7fff001feff7 = t459;
    *(uint8_t*)0x7fff001feff6 = t460;
    *(uint8_t*)0x7fff001feff5 = t461;
    *(uint8_t*)0x7fff001feff4 = t462;
    *(uint8_t*)0x7fff001feff3 = t463;
    *(uint8_t*)0x7fff001feff2 = t464;
    *(uint8_t*)0x7fff001feff1 = t465;
    *(uint64_t*)0x7fff001feff0 = v13118;

    // 0x140055824: push rsi
    *(uint8_t*)0x7fff001fefef = t466;
    *(uint8_t*)0x7fff001fefee = t467;
    *(uint8_t*)0x7fff001fefed = t468;
    *(uint8_t*)0x7fff001fefec = t469;
    *(uint8_t*)0x7fff001fefeb = t470;
    *(uint8_t*)0x7fff001fefea = t471;
    *(uint64_t*)0x7fff001fefe8 = v13126;

    // 0x140055825: push rdi
    *(uint8_t*)0x7fff001fefe7 = t472;
    *(uint8_t*)0x7fff001fefe6 = t473;
    *(uint8_t*)0x7fff001fefe5 = t474;
    *(uint8_t*)0x7fff001fefe4 = t475;
    *(uint8_t*)0x7fff001fefe3 = t476;
    *(uint8_t*)0x7fff001fefe2 = t477;
    *(uint64_t*)0x7fff001fefe0 = v13158;

    // 0x140055826: push rbx
    *(uint8_t*)0x7fff001fefdf = t478;
    *(uint8_t*)0x7fff001fefde = t479;
    *(uint8_t*)0x7fff001fefdd = t480;
    *(uint8_t*)0x7fff001fefdc = t481;
    *(uint8_t*)0x7fff001fefdb = t482;
    *(uint8_t*)0x7fff001fefda = t483;
    *(uint8_t*)0x7fff001fefd9 = t484;
    *(uint64_t*)0x7fff001fefd8 = v13156;

    // 0x140055867: mov qword ptr [rsi], rax
    *(uint8_t*)0x457 = t485;
    *(uint8_t*)0x456 = t486;
    *(uint8_t*)0x455 = t487;
    *(uint8_t*)0x454 = t488;
    *(uint8_t*)0x453 = t489;
    *(uint8_t*)0x452 = t490;
    *(uint8_t*)0x451 = t491;
    *(uint64_t*)0x450 = v13242;

    // 0x1400558a2: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x5;
    *(uint8_t*)0x7fff001fefa9 = 0x58;
    *(uint64_t*)0x7fff001fefa8 = 0x1400558a4;

    // 0xc9c9b9521ca77dd8: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t492;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t492;

    // 0xc9c9b9521ca77dda: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t493;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t493;

    // 0xc9c9b9521ca77ddc: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t494;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t494;

    // 0xc9c9b9521ca77dde: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t495;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t495;

    // 0xc9c9b9521ca77de0: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t496;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t496;

    // 0xc9c9b9521ca77de2: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t497;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t497;

    // 0xc9c9b9521ca77de4: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t498;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t498;

    // 0xc9c9b9521ca77de6: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t499;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t499;

    // 0xc9c9b9521ca77de8: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t500;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t500;

    // 0xc9c9b9521ca77dea: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t501;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t501;

    // 0xc9c9b9521ca77dec: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t502;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t502;

    // 0xc9c9b9521ca77dee: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t503;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t503;

    // 0xc9c9b9521ca77df0: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t504;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t504;

    // 0xc9c9b9521ca77df2: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t505;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t505;

    // 0xc9c9b9521ca77df4: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t506;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t506;

    // 0xc9c9b9521ca77df6: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t507;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t507;

    // 0xc9c9b9521ca77df8: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t508;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t508;

    // 0xc9c9b9521ca77dfa: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t509;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t509;

    // 0xc9c9b9521ca77dfc: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t510;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t510;

    // 0xc9c9b9521ca77dfe: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t511;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t511;

    // 0xc9c9b9521ca77e00: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t512;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t512;

    // 0xc9c9b9521ca77e02: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t513;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t513;

    // 0xc9c9b9521ca77e04: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t514;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t514;

    // 0xc9c9b9521ca77e06: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t515;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t515;

    // 0xc9c9b9521ca77e08: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t516;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t516;

    // 0xc9c9b9521ca77e0a: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t517;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t517;

    // 0xc9c9b9521ca77e0c: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t518;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t518;

    // 0xc9c9b9521ca77e0e: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t519;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t519;

    // 0xc9c9b9521ca77e10: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t520;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t520;

    // 0xc9c9b9521ca77e12: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t521;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t521;

    // 0xc9c9b9521ca77e14: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t522;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t522;

    // 0xc9c9b9521ca77e16: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t523;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t523;

    // 0xc9c9b9521ca77e18: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t524;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t524;

    // 0xc9c9b9521ca77e1a: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t525;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t525;

    // 0xc9c9b9521ca77e1c: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t526;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t526;

    // 0xc9c9b9521ca77e1e: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t527;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t527;

    // 0xc9c9b9521ca77e20: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t528;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t528;

    // 0xc9c9b9521ca77e22: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t529;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t529;

    // 0xc9c9b9521ca77e24: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t530;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t530;

    // 0xc9c9b9521ca77e26: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t531;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t531;

    // 0xc9c9b9521ca77e28: add byte ptr [rax], al
    *(uint8_t*)0xc9c9b9521ca77dd8 = t532;
    *(uint8_t*)0xc9c9b9521ca77dd8 = t532;
```
