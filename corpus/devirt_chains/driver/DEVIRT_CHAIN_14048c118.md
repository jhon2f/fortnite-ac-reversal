# Devirtualized pseudocode — chain driver_14048c118

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048c118` |
| seed | `0x3fcd5ffc86d8902b` |
| insns_emulated | `3720` |
| expected_insns | `1271` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x95376691a760ec86` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1184 |
| raw mem_writes | 6069 |
| stmts after lifting | 2563 |
| constant-only writes before fold | 1426 |
| constant-only writes after fold  | 1426 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 784 |
| CSE duplicate RHS avoided | 72 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x95376691a760d9e0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x95376691a760ec88
```

## CSE common sub-expressions

```
    t1 = (v3238 + v2999)
    t2 = (v3253 - v3245)
    t3 = (v3064 + v3255)
    t4 = (v3255 + v3325)
    t5 = (v3581 - v2982)
    t6 = (v3583 - v3297)
    t7 = (v3599 + v3591)
    t8 = (v3601 + v3618)
    t9 = (v3680 - v3632)
   t10 = (v3696 + v3688)
   t11 = (v3706 + v3632)
   t12 = (v3716 + v3724)
   t13 = (v5937 ^ v5933)
   t14 = (v5939 * v5933)
   t15 = (v5950 >> 0x3c)
   t16 = (v5959 >> 0x20)
   t17 = (v5961 >> (zext<64>(extract<7:0>(v5952)) & 0x3f))
   t18 = (v5968 ^ v5946)
   t19 = (v5985 * v5933)
   t20 = (v5998 ^ v5996)
   t21 = (v6000 * v5996)
   t22 = (v6011 >> 0x3c)
   t23 = (v6020 >> 0x20)
   t24 = (v6022 >> (zext<64>(extract<7:0>(v6013)) & 0x3f))
   t25 = (v6029 ^ v6007)
   t26 = (v6036 * v5996)
   t27 = (v6043 ^ v5992)
   t28 = (v6054 ^ v6047)
   t29 = (v6065 ^ v6063)
   t30 = (v6069 * v6063)
   t31 = (v6080 >> 0x3c)
   t32 = (v6089 >> 0x20)
   t33 = (v6091 >> (zext<64>(extract<7:0>(v6082)) & 0x3f))
   t34 = (v6098 ^ v6076)
   t35 = (v6105 * v6063)
   t36 = (v6112 ^ v5992)
   t37 = (v6123 ^ v6116)
   t38 = (v6125 | v6056)
   t39 = concat(0xd70efc, ((v6200 == 1) ? 0x1 : 0x0))
   t40 = (v6206 ^ v6204)
   t41 = (v6210 * v6204)
   t42 = (v6221 >> 0x3c)
   t43 = (v6230 >> 0x20)
   t44 = (v6232 >> (zext<64>(extract<7:0>(v6223)) & 0x3f))
   t45 = concat(0xd70efc, (((v6200 == 1) ? 0x1 : 0x0) & 0x1))
   t46 = (v6239 ^ v6217)
   t47 = (v6253 * v6204)
   t48 = (v6260 ^ v5992)
   t49 = concat(0x0, ((v6286 == 1) ? 0x1 : 0x0))
   t50 = (v6208 ^ v6292)
   t51 = (v6294 * v6292)
   t52 = (v6305 >> 0x3c)
   t53 = (v6314 >> 0x20)
   t54 = (v6316 >> (zext<64>(extract<7:0>(v6307)) & 0x3f))
   t55 = zext<?>(v6331)
   t56 = zext<?>(v6334)
   t57 = (v6323 ^ v6301)
   t58 = (v6342 * v6292)
   t59 = (v6349 ^ v5992)
   t60 = (v6371 - v5507)
   t61 = (v6373 - v6158)
   t62 = (v6389 - v6191)
   t63 = (v6405 + v6397)
   t64 = (v6407 * v6335)
   t65 = (v6441 + v6485)
   t66 = -(v6626)
   t67 = (v6568 - v6626)
   t68 = (v6630 + v6654)
   t69 = (v6666 - v6654)
   t70 = (v6668 * v6335)
   t71 = (v6676 + v6658)
   t72 = (v6710 >> 0x14)
   t73 = (v6726 - v6728)
   t74 = zext<?>(v6794)
   t75 = zext<?>(v6801)
   t76 = zext<?>(v6809)
   t77 = zext<?>(v6820)
   t78 = (v6828 >> 0x15)
   t79 = zext<?>(v6862)
   t80 = (v6728 >> 0x15)
   t81 = concat(0x0, (((~(v6887) & ~(v6891)) == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v6903)
   t83 = concat(0x0, (((~(v6920) & ~(v6924)) == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v6952)
   t85 = zext<?>(v6971)
   t86 = zext<?>(v6974)
   t87 = (v6983 << 0x15)
   t88 = (v6821 | v6993)
   t89 = (v7018 >> 0x29)
   t90 = zext<?>(v7056)
   t91 = zext<?>(v7064)
   t92 = (v7099 >> 0x2a)
   t93 = zext<?>(v7121)
   t94 = (v7130 >> 0x2a)
   t95 = concat(0x0, (((~(v7159) & ~(v7163)) == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v7181)
   t97 = concat(0x0, ((v7202 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v7206)
   t99 = zext<?>(v7209)
  t100 = zext<?>(v7217)
  t101 = zext<?>(v7235)
  t102 = concat(0x0, (((~(v7252) & ~(v7256)) == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v7274)
  t104 = concat(0x0, ((v7295 == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v7306)
  t106 = zext<?>(v7309)
  t107 = zext<?>(v7317)
  t108 = (v7381 & v7000)
  t109 = zext<?>(v7406)
  t110 = zext<?>(v7427)
  t111 = zext<?>(v7436)
  t112 = (v7445 << 0x2a)
  t113 = (v7383 | v7455)
  t114 = (v7469 >> 0x3f)
  t115 = (v7478 >> 0x3f)
  t116 = zext<?>(v7502)
  t117 = concat(0x0, extract<7:0>(v7502))
  t118 = (v7101 >> 0x3e)
  t119 = zext<?>(v7562)
  t120 = zext<?>(v7570)
  t121 = concat(0x0, (((~(v7582) & ~(v7586)) == 1) ? 0x1 : 0x0))
  t122 = concat(0x0, (((v7202 == 1) ? 0x1 : 0x0) & v7178))
  t123 = zext<?>(v7597)
  t124 = concat(extract<63:8>(v7598), ((((~(v7159) & ~(v7163)) == 1) ? 0x1 : 0x0) | (((v7202 == 1) ? 0x1 : 0x0) & v7178)))
  t125 = zext<?>(v7607)
  t126 = concat(0x0, ((v7621 == 1) ? 0x1 : 0x0))
  t127 = concat(0x0, (((v7621 == 1) ? 0x1 : 0x0) & ((((~(v7159) & ~(v7163)) == 1) ? 0x1 : 0x0) | (((v7202 == 1) ? 0x1 : 0x0) & v7178))))
  t128 = concat(0x0, ((((v7621 == 1) ? 0x1 : 0x0) & ((((~(v7159) & ~(v7163)) == 1) ? 0x1 : 0x0) | (((v7202 == 1) ? 0x1 : 0x0) & v7178))) | (((~(v7582) & ~(v7586)) == 1) ? 0x1 : 0x0)))
  t129 = concat(0x0, (((((v7621 == 1) ? 0x1 : 0x0) & ((((~(v7159) & ~(v7163)) == 1) ? 0x1 : 0x0) | (((v7202 == 1) ? 0x1 : 0x0) & v7178))) | (((~(v7582) & ~(v7586)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7502)))
  t130 = zext<?>(v7654)
  t131 = concat(extract<63:8>(v7598), (((~(v7664) & ~(v7668)) == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v7672)
  t133 = concat(extract<63:8>(v7673), (((v7295 == 1) ? 0x1 : 0x0) & v7271))
  t134 = zext<?>(v7682)
  t135 = concat(extract<63:8>(v7683), ((((~(v7252) & ~(v7256)) == 1) ? 0x1 : 0x0) | (((v7295 == 1) ? 0x1 : 0x0) & v7271)))
  t136 = zext<?>(v7692)
  t137 = concat(extract<63:8>(v7673), ((v7706 == 1) ? 0x1 : 0x0))
  t138 = concat(extract<63:8>(v7673), (((v7706 == 1) ? 0x1 : 0x0) & ((((~(v7252) & ~(v7256)) == 1) ? 0x1 : 0x0) | (((v7295 == 1) ? 0x1 : 0x0) & v7271))))
  t139 = concat(extract<63:8>(v7673), ((((v7706 == 1) ? 0x1 : 0x0) & ((((~(v7252) & ~(v7256)) == 1) ? 0x1 : 0x0) | (((v7295 == 1) ? 0x1 : 0x0) & v7271))) | (((~(v7664) & ~(v7668)) == 1) ? 0x1 : 0x0)))
  t140 = concat(extract<63:8>(v7598), 0x0)
  t141 = concat(extract<63:8>(v7693), 0x1)
  t142 = concat(extract<63:8>(v7693), 0x0)
  t143 = concat(extract<63:8>(v7693), (((((v7621 == 1) ? 0x1 : 0x0) & ((((~(v7159) & ~(v7163)) == 1) ? 0x1 : 0x0) | (((v7202 == 1) ? 0x1 : 0x0) & v7178))) | (((~(v7582) & ~(v7586)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7502)))
  t144 = concat(extract<63:8>(v7693), ((((((v7621 == 1) ? 0x1 : 0x0) & ((((~(v7159) & ~(v7163)) == 1) ? 0x1 : 0x0) | (((v7202 == 1) ? 0x1 : 0x0) & v7178))) | (((~(v7582) & ~(v7586)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7502)) ^ ((((v7706 == 1) ? 0x1 : 0x0) & ((((~(v7252) & ~(v7256)) == 1) ? 0x1 : 0x0) | (((v7295 == 1) ? 0x1 : 0x0) & v7271))) | (((~(v7664) & ~(v7668)) == 1) ? 0x1 : 0x0))))
  t145 = zext<?>(v7804)
  t146 = (v7805 << 0x3f)
  t147 = ((extract<0:0>((v7462 >> 0x3f)) == 0) ? v7462 : (v7462 & (v7462 - 0x8000000000000000)))
  t148 = (v7815 - v7817)
  t149 = (v7819 + v7807)
  t150 = (v7817 + v7845)
  t151 = (v7837 - v7845)
  t152 = (v7873 | v7889)
  t153 = (v7898 | v7891)
  t154 = (v7859 * v7911)
  t155 = (v7918 + v7857)
  t156 = (v7977 - v7984)
  t157 = (v7986 - v7971)
  t158 = (v8002 + v7994)
  t159 = (v7971 + v7984)
  t160 = (v8020 + v8012)
  t161 = (v7889 | v7871)
  t162 = (v8004 * v8030)
  t163 = (v8022 + v8048)
  t164 = (v8471 | v8462)
  t165 = (v8487 * v8478)
  t166 = (v8549 * v8565)
  t167 = (v8791 - v8784)
  t168 = (v8793 * v8478)
  t169 = (v8801 + v8784)
  t170 = (v8828 - v8835)
  t171 = (v8845 + v8837)
  t172 = (v8847 * v8565)
  t173 = (v8855 + v8835)
  t174 = (v8893 - v8949)
  t175 = (v8965 & 0xffffffffffffff00)
  t176 = (v8982 - v8945)
  t177 = (v8990 - v9008)
  t178 = (v8957 - v9008)
  t179 = (v8998 + v9008)
  t180 = (v9020 - v9038)
  t181 = (v9028 + v9038)
  t182 = (v9042 * v9058)
  t183 = (v9050 + v9060)
  t184 = (v9097 + v6353)
  t185 = (v9113 - v9123)
  t186 = (v9137 + v9135)
  t187 = (v9139 * v9058)
  t188 = (v9177 + v9185)
  t189 = (v9298 * v9058)
  t190 = (v9342 + v9306)
  t191 = (v9358 + v9350)
  t192 = (v9360 + v6489)
  t193 = extract<63:56>(v2048)
  t194 = extract<55:48>(v2048)
  t195 = extract<47:40>(v2048)
  t196 = extract<39:32>(v2048)
  t197 = extract<31:24>(v2048)
  t198 = extract<23:16>(v2048)
  t199 = extract<15:8>(v2048)
  t200 = extract<63:56>(v2050)
  t201 = extract<55:48>(v2050)
  t202 = extract<47:40>(v2050)
  t203 = extract<39:32>(v2050)
  t204 = extract<31:24>(v2050)
  t205 = extract<23:16>(v2050)
  t206 = extract<15:8>(v2050)
  t207 = extract<63:56>(v2054)
  t208 = extract<55:48>(v2054)
  t209 = extract<47:40>(v2054)
  t210 = extract<39:32>(v2054)
  t211 = extract<31:24>(v2054)
  t212 = extract<23:16>(v2054)
  t213 = extract<15:8>(v2054)
  t214 = extract<63:56>(v2058)
  t215 = extract<55:48>(v2058)
  t216 = extract<47:40>(v2058)
  t217 = extract<39:32>(v2058)
  t218 = extract<31:24>(v2058)
  t219 = extract<23:16>(v2058)
  t220 = extract<15:8>(v2058)
  t221 = extract<63:56>(v2056)
  t222 = extract<55:48>(v2056)
  t223 = extract<47:40>(v2056)
  t224 = extract<39:32>(v2056)
  t225 = extract<31:24>(v2056)
  t226 = extract<23:16>(v2056)
  t227 = extract<15:8>(v2056)
  t228 = extract<63:56>(v2051)
  t229 = extract<55:48>(v2051)
  t230 = extract<47:40>(v2051)
  t231 = extract<39:32>(v2051)
  t232 = extract<31:24>(v2051)
  t233 = extract<23:16>(v2051)
  t234 = extract<15:8>(v2051)
  t235 = extract<63:56>(v2053)
  t236 = extract<55:48>(v2053)
  t237 = extract<47:40>(v2053)
  t238 = extract<39:32>(v2053)
  t239 = extract<31:24>(v2053)
  t240 = extract<23:16>(v2053)
  t241 = extract<15:8>(v2053)
  t242 = extract<63:56>(v2055)
  t243 = extract<55:48>(v2055)
  t244 = extract<47:40>(v2055)
  t245 = extract<39:32>(v2055)
  t246 = extract<31:24>(v2055)
  t247 = extract<23:16>(v2055)
  t248 = extract<15:8>(v2055)
  t249 = extract<63:56>(v2057)
  t250 = extract<55:48>(v2057)
  t251 = extract<47:40>(v2057)
  t252 = extract<39:32>(v2057)
  t253 = extract<31:24>(v2057)
  t254 = extract<23:16>(v2057)
  t255 = extract<15:8>(v2057)
  t256 = extract<63:56>(v2403)
  t257 = extract<55:48>(v2403)
  t258 = extract<47:40>(v2403)
  t259 = extract<39:32>(v2403)
  t260 = extract<31:24>(v2403)
  t261 = extract<23:16>(v2403)
  t262 = extract<15:8>(v2403)
  t263 = extract<63:56>(v2059)
  t264 = extract<55:48>(v2059)
  t265 = extract<47:40>(v2059)
  t266 = extract<39:32>(v2059)
  t267 = extract<31:24>(v2059)
  t268 = extract<23:16>(v2059)
  t269 = extract<15:8>(v2059)
  t270 = extract<63:56>(v2049)
  t271 = extract<55:48>(v2049)
  t272 = extract<47:40>(v2049)
  t273 = extract<39:32>(v2049)
  t274 = extract<31:24>(v2049)
  t275 = extract<23:16>(v2049)
  t276 = extract<15:8>(v2049)
  t277 = extract<63:56>(v2805)
  t278 = extract<55:48>(v2805)
  t279 = extract<47:40>(v2805)
  t280 = extract<39:32>(v2805)
  t281 = extract<31:24>(v2805)
  t282 = extract<23:16>(v2805)
  t283 = extract<15:8>(v2805)
  t284 = extract<63:56>(v2818)
  t285 = extract<55:48>(v2818)
  t286 = extract<47:40>(v2818)
  t287 = extract<39:32>(v2818)
  t288 = extract<31:24>(v2818)
  t289 = extract<23:16>(v2818)
  t290 = extract<15:8>(v2818)
  t291 = extract<63:56>(v2984)
  t292 = extract<55:48>(v2984)
  t293 = extract<47:40>(v2984)
  t294 = extract<39:32>(v2984)
  t295 = extract<31:24>(v2984)
  t296 = extract<23:16>(v2984)
  t297 = extract<15:8>(v2984)
  t298 = extract<63:56>(v2999)
  t299 = extract<55:48>(v2999)
  t300 = extract<47:40>(v2999)
  t301 = extract<39:32>(v2999)
  t302 = extract<31:24>(v2999)
  t303 = extract<23:16>(v2999)
  t304 = extract<15:8>(v2999)
  t305 = extract<63:56>(v3012)
  t306 = extract<55:48>(v3012)
  t307 = extract<47:40>(v3012)
  t308 = extract<39:32>(v3012)
  t309 = extract<31:24>(v3012)
  t310 = extract<23:16>(v3012)
  t311 = extract<15:8>(v3012)
  t312 = extract<63:56>(v3025)
  t313 = extract<55:48>(v3025)
  t314 = extract<47:40>(v3025)
  t315 = extract<39:32>(v3025)
  t316 = extract<31:24>(v3025)
  t317 = extract<23:16>(v3025)
  t318 = extract<15:8>(v3025)
  t319 = extract<63:56>(v3038)
  t320 = extract<55:48>(v3038)
  t321 = extract<47:40>(v3038)
  t322 = extract<39:32>(v3038)
  t323 = extract<31:24>(v3038)
  t324 = extract<23:16>(v3038)
  t325 = extract<15:8>(v3038)
  t326 = extract<63:56>(v3051)
  t327 = extract<55:48>(v3051)
  t328 = extract<47:40>(v3051)
  t329 = extract<39:32>(v3051)
  t330 = extract<31:24>(v3051)
  t331 = extract<23:16>(v3051)
  t332 = extract<15:8>(v3051)
  t333 = extract<63:56>(v3245)
  t334 = extract<55:48>(v3245)
  t335 = extract<47:40>(v3245)
  t336 = extract<39:32>(v3245)
  t337 = extract<31:24>(v3245)
  t338 = extract<23:16>(v3245)
  t339 = extract<15:8>(v3245)
  t340 = extract<63:56>(v3276)
  t341 = extract<55:48>(v3276)
  t342 = extract<47:40>(v3276)
  t343 = extract<39:32>(v3276)
  t344 = extract<31:24>(v3276)
  t345 = extract<23:16>(v3276)
  t346 = extract<15:8>(v3276)
  t347 = (v6264 - v6271)
  t348 = (((v6200 == 1) ? 0x1 : 0x0) & 0x1)
  t349 = zext<?>(v6330)
  t350 = (extract<31:0>(v6290) & v6331)
  t351 = extract<63:56>(v6353)
  t352 = extract<55:48>(v6353)
  t353 = extract<47:40>(v6353)
  t354 = extract<39:32>(v6353)
  t355 = extract<31:24>(v6353)
  t356 = extract<23:16>(v6353)
  t357 = extract<15:8>(v6353)
  t358 = extract<63:56>(v6335)
  t359 = extract<55:48>(v6335)
  t360 = extract<47:40>(v6335)
  t361 = extract<39:32>(v6335)
  t362 = extract<31:24>(v6334)
  t363 = extract<23:16>(v6334)
  t364 = extract<15:8>(v6334)
  t365 = extract<63:56>(v6489)
  t366 = extract<55:48>(v6489)
  t367 = extract<47:40>(v6489)
  t368 = extract<39:32>(v6489)
  t369 = extract<31:24>(v6489)
  t370 = extract<23:16>(v6489)
  t371 = extract<15:8>(v6489)
  t372 = extract<63:56>(v6680)
  t373 = extract<55:48>(v6680)
  t374 = extract<47:40>(v6680)
  t375 = extract<39:32>(v6680)
  t376 = extract<31:24>(v6680)
  t377 = extract<23:16>(v6680)
  t378 = extract<15:8>(v6680)
  t379 = extract<63:56>(v6730)
  t380 = extract<55:48>(v6730)
  t381 = extract<47:40>(v6730)
  t382 = extract<39:32>(v6730)
  t383 = extract<31:24>(v6730)
  t384 = extract<23:16>(v6730)
  t385 = extract<15:8>(v6730)
  t386 = extract<31:0>(v6708)
  t387 = (v6794 & 0x1fffff)
  t388 = extract<31:0>((v6728 + v6795))
  t389 = (v6809 & 0x1fffff)
  t390 = extract<31:0>(v6830)
  t391 = -(v6801)
  t392 = (v6903 - v6820)
  t393 = (v6862 + extract<31:0>(v6893))
  t394 = extract<31:0>((v6963 + v6871))
  t395 = (v6971 + extract<31:0>(v6926))
  t396 = extract<63:56>(v7000)
  t397 = extract<55:48>(v7000)
  t398 = extract<47:40>(v7000)
  t399 = extract<39:32>(v7000)
  t400 = extract<31:24>(v7000)
  t401 = extract<23:16>(v7000)
  t402 = extract<15:8>(v7000)
  t403 = (v6952 & 0x1fffff)
  t404 = (v6974 & 0x1fffff)
  t405 = extract<63:56>(v7103)
  t406 = extract<55:48>(v7103)
  t407 = extract<47:40>(v7103)
  t408 = extract<39:32>(v7103)
  t409 = extract<31:24>(v7103)
  t410 = extract<23:16>(v7103)
  t411 = extract<15:8>(v7103)
  t412 = extract<31:0>(v7103)
  t413 = extract<63:56>(v7132)
  t414 = extract<55:48>(v7132)
  t415 = extract<47:40>(v7132)
  t416 = extract<39:32>(v7132)
  t417 = extract<31:24>(v7132)
  t418 = extract<23:16>(v7132)
  t419 = extract<15:8>(v7132)
  t420 = -(v7056)
  t421 = (((~(v7159) & ~(v7163)) == 1) ? 0x1 : 0x0)
  t422 = extract<31:0>(v7165)
  t423 = (((~(v6887) & ~(v6891)) == 1) ? 0x1 : 0x0)
  t424 = extract<31:0>(v6893)
  t425 = (extract<31:0>(v6830) + extract<31:0>(v6893))
  t426 = (v7181 & 0x1fffff)
  t427 = extract<31:0>(v7204)
  t428 = (v7206 & extract<31:0>(v6893))
  t429 = (v7209 | extract<31:0>(v7165))
  t430 = (v7235 - v7064)
  t431 = (((~(v7252) & ~(v7256)) == 1) ? 0x1 : 0x0)
  t432 = extract<31:0>(v7258)
  t433 = (((~(v6920) & ~(v6924)) == 1) ? 0x1 : 0x0)
  t434 = extract<31:0>(v6926)
  t435 = (extract<31:0>(v6871) + extract<31:0>(v6926))
  t436 = (v7274 & 0x1fffff)
  t437 = ((v7295 == 1) ? 0x1 : 0x0)
  t438 = extract<31:0>(v7297)
  t439 = (v7306 & extract<31:0>(v6926))
  t440 = (v7309 | extract<31:0>(v7258))
  t441 = (v7121 + v7217)
  t442 = (extract<31:0>(v7425) + v7406)
  t443 = (v7427 + v7317)
  t444 = extract<63:56>(v7482)
  t445 = extract<55:48>(v7482)
  t446 = extract<47:40>(v7482)
  t447 = extract<39:32>(v7482)
  t448 = extract<31:24>(v7482)
  t449 = extract<23:16>(v7482)
  t450 = extract<15:8>(v7482)
  t451 = (extract<31:0>(v7471) ^ extract<31:0>(v7495))
  t452 = (v7406 & 0x1fffff)
  t453 = (v7436 & 0x1fffff)
  t454 = -(v7562)
  t455 = (v7217 + extract<31:0>(v7103))
  t456 = (v7607 & 0x1fffff)
  t457 = (v7654 - v7570)
  t458 = (v7317 + extract<31:0>(v7132))
  t459 = (v7692 & 0x1fffff)
  t460 = ((((((v7621 == 1) ? 0x1 : 0x0) & ((((~(v7159) & ~(v7163)) == 1) ? 0x1 : 0x0) | (((v7202 == 1) ? 0x1 : 0x0) & v7178))) | (((~(v7582) & ~(v7586)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7502)) ^ ((((v7706 == 1) ? 0x1 : 0x0) & ((((~(v7252) & ~(v7256)) == 1) ? 0x1 : 0x0) | (((v7295 == 1) ? 0x1 : 0x0) & v7271))) | (((~(v7664) & ~(v7668)) == 1) ? 0x1 : 0x0)))
  t461 = zext<?>(v7803)
  t462 = extract<63:56>(v7922)
  t463 = extract<55:48>(v7922)
  t464 = extract<47:40>(v7922)
  t465 = extract<39:32>(v7922)
  t466 = extract<31:24>(v7922)
  t467 = extract<23:16>(v7922)
  t468 = extract<15:8>(v7922)
  t469 = extract<63:56>(v8030)
  t470 = extract<55:48>(v8030)
  t471 = extract<47:40>(v8030)
  t472 = extract<39:32>(v8030)
  t473 = extract<31:24>(v8030)
  t474 = extract<23:16>(v8030)
  t475 = extract<15:8>(v8030)
  t476 = extract<63:56>(v8052)
  t477 = extract<55:48>(v8052)
  t478 = extract<47:40>(v8052)
  t479 = extract<39:32>(v8052)
  t480 = extract<31:24>(v8052)
  t481 = extract<23:16>(v8052)
  t482 = extract<15:8>(v8052)
  t483 = extract<63:56>(v8686)
  t484 = extract<55:48>(v8686)
  t485 = extract<47:40>(v8686)
  t486 = extract<39:32>(v8686)
  t487 = extract<31:24>(v8686)
  t488 = extract<23:16>(v8686)
  t489 = extract<15:8>(v8686)
  t490 = extract<63:56>(v8699)
  t491 = extract<55:48>(v8699)
  t492 = extract<47:40>(v8699)
  t493 = extract<39:32>(v8699)
  t494 = extract<31:24>(v8699)
  t495 = extract<23:16>(v8699)
  t496 = extract<15:8>(v8699)
  t497 = extract<63:56>(v8712)
  t498 = extract<55:48>(v8712)
  t499 = extract<47:40>(v8712)
  t500 = extract<39:32>(v8712)
  t501 = extract<31:24>(v8712)
  t502 = extract<23:16>(v8712)
  t503 = extract<15:8>(v8712)
  t504 = extract<63:56>(v8725)
  t505 = extract<55:48>(v8725)
  t506 = extract<47:40>(v8725)
  t507 = extract<39:32>(v8725)
  t508 = extract<31:24>(v8725)
  t509 = extract<23:16>(v8725)
  t510 = extract<15:8>(v8725)
  t511 = extract<63:56>(v8499)
  t512 = extract<55:48>(v8499)
  t513 = extract<47:40>(v8499)
  t514 = extract<39:32>(v8499)
  t515 = extract<31:24>(v8499)
  t516 = extract<23:16>(v8499)
  t517 = extract<15:8>(v8499)
  t518 = extract<63:56>(v8571)
  t519 = extract<55:48>(v8571)
  t520 = extract<47:40>(v8571)
  t521 = extract<39:32>(v8571)
  t522 = extract<31:24>(v8571)
  t523 = extract<23:16>(v8571)
  t524 = extract<15:8>(v8571)
  t525 = extract<63:56>(v8805)
  t526 = extract<55:48>(v8805)
  t527 = extract<47:40>(v8805)
  t528 = extract<39:32>(v8805)
  t529 = extract<31:24>(v8805)
  t530 = extract<23:16>(v8805)
  t531 = extract<15:8>(v8805)
  t532 = extract<63:56>(v8859)
  t533 = extract<55:48>(v8859)
  t534 = extract<47:40>(v8859)
  t535 = extract<39:32>(v8859)
  t536 = extract<31:24>(v8859)
  t537 = extract<23:16>(v8859)
  t538 = extract<15:8>(v8859)
  t539 = extract<63:56>(v9064)
  t540 = extract<55:48>(v9064)
  t541 = extract<47:40>(v9064)
  t542 = extract<39:32>(v9064)
  t543 = extract<31:24>(v9064)
  t544 = extract<23:16>(v9064)
  t545 = extract<15:8>(v9064)
  t546 = extract<63:56>(v9189)
  t547 = extract<55:48>(v9189)
  t548 = extract<47:40>(v9189)
  t549 = extract<39:32>(v9189)
  t550 = extract<31:24>(v9189)
  t551 = extract<23:16>(v9189)
  t552 = extract<15:8>(v9189)
  t553 = extract<7:0>(v9434)
  t554 = (0x2 * extract<7:0>(v9434))
  t555 = (0x3 * extract<7:0>(v9434))
  t556 = (0x4 * extract<7:0>(v9434))
  t557 = (0x5 * extract<7:0>(v9434))
  t558 = (0x6 * extract<7:0>(v9434))
  t559 = (0x7 * extract<7:0>(v9434))
  t560 = (0x8 * extract<7:0>(v9434))
  t561 = (0x9 * extract<7:0>(v9434))
  t562 = (0xa * extract<7:0>(v9434))
  t563 = (0xb * extract<7:0>(v9434))
  t564 = (0xc * extract<7:0>(v9434))
  t565 = (0xd * extract<7:0>(v9434))
  t566 = (0xe * extract<7:0>(v9434))
  t567 = (0xf * extract<7:0>(v9434))
  t568 = (0x10 * extract<7:0>(v9434))
  t569 = (0x11 * extract<7:0>(v9434))
  t570 = (0x12 * extract<7:0>(v9434))
  t571 = (0x13 * extract<7:0>(v9434))
  t572 = (0x14 * extract<7:0>(v9434))
  t573 = (0x15 * extract<7:0>(v9434))
  t574 = (0x16 * extract<7:0>(v9434))
  t575 = (0x17 * extract<7:0>(v9434))
  t576 = (0x18 * extract<7:0>(v9434))
  t577 = (0x19 * extract<7:0>(v9434))
  t578 = (0x1a * extract<7:0>(v9434))
  t579 = (0x1b * extract<7:0>(v9434))
  t580 = (0x1c * extract<7:0>(v9434))
  t581 = (0x1d * extract<7:0>(v9434))
  t582 = (0x1e * extract<7:0>(v9434))
  t583 = (0x1f * extract<7:0>(v9434))
  t584 = (0x20 * extract<7:0>(v9434))
  t585 = (0x21 * extract<7:0>(v9434))
  t586 = (0x22 * extract<7:0>(v9434))
  t587 = (0x23 * extract<7:0>(v9434))
  t588 = (0x24 * extract<7:0>(v9434))
  t589 = (0x25 * extract<7:0>(v9434))
  t590 = (0x26 * extract<7:0>(v9434))
  t591 = (0x27 * extract<7:0>(v9434))
  t592 = (0x28 * extract<7:0>(v9434))
  t593 = (0x29 * extract<7:0>(v9434))
  t594 = (0x2a * extract<7:0>(v9434))
  t595 = (0x2b * extract<7:0>(v9434))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fa963d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141171743: mov rbp, rsp
    rbp = v2770;

    // 0x14117174d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141171758: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141171764: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14117176d: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141171775: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1411717b7: mov rdi, rsi
    rdi = v2891;

    // 0x1411717c4: mov rax, rdx
    rax = v2897;

    // 0x1411717e3: imul rsi, rdi
    rsi = v2917;

    // 0x1411717e7: mov r11, rdi
    r11 = v2893;

    // 0x1411717f8: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x141171800: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14117180f: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141171817: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x141171826: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141171835: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141171844: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141171850: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14117185f: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x141171896: imul rax, r11
    rax = v3102;

    // 0x1411718ae: mov rdx, r10
    rdx = v3130;

    // 0x1411718b1: xor rdx, rax
    rdx = v3132;

    // 0x1411718b8: mov rcx, rdx
    rcx = v3143;

    // 0x1411718bf: mov rsi, rdx
    rsi = v3143;

    // 0x1411718cc: mov r11, rsi
    r11 = v3172;

    // 0x1411718d9: mov rsi, r10
    rsi = v3130;

    // 0x1411718dc: xor rsi, rdx
    rsi = v3181;

    // 0x1411718e3: mov rcx, rsi
    rcx = v3192;

    // 0x1411718ea: mov r14, rsi
    r14 = v3192;

    // 0x1411718f1: shr r14, cl
    r14 = v3207;

    // 0x14117190c: add rax, r8
    rax = t1;

    // 0x141171919: sub rbx, rax
    rbx = t2;

    // 0x14117191c: mov rdx, rax
    rdx = v3245;

    // 0x141171926: add r15, rbx
    r15 = t3;

    // 0x14117193d: mov rax, r13
    rax = v2982;

    // 0x141171951: add rbx, rax
    rbx = t4;

    // 0x141171977: mov r15, r10
    r15 = v3130;

    // 0x14117197a: xor r15, r14
    r15 = v3361;

    // 0x141171981: mov rcx, r15
    rcx = v3383;

    // 0x14117198f: mov r12, r15
    r12 = v3383;

    // 0x1411719ce: xor r10, rax
    r10 = v3482;

    // 0x1411719d5: mov rcx, r10
    rcx = v3491;

    // 0x1411719dc: mov r15, r10
    r15 = v3491;

    // 0x141171a1c: mov rcx, rdx
    rcx = v3263;

    // 0x141171a1f: sub rcx, r13
    rcx = t5;

    // 0x141171a22: sub rcx, rsi
    rcx = t6;

    // 0x141171a2f: add rax, rcx
    rax = t7;

    // 0x141171a38: imul rbx, r8
    rbx = v3327;

    // 0x141171a3c: add rax, rbx
    rax = t8;

    // 0x141171a3f: mov rdx, qword ptr [rbp - 8]
    rdx = v2893;

    // 0x141171a43: imul rax, rdx
    rax = v3622;

    // 0x141171a59: mov r10, rcx
    r10 = v3653;

    // 0x141171a6a: mov rdi, rbx
    rdi = v3670;

    // 0x141171a70: sub rdi, rax
    rdi = t9;

    // 0x141171a7d: add r15, rdi
    r15 = t10;

    // 0x141171a83: mov rcx, r13
    rcx = v2982;

    // 0x141171a86: add rsi, rax
    rsi = t11;

    // 0x141171a89: imul r15, r10
    r15 = v3698;

    // 0x141171a8d: add rsi, r15
    rsi = t12;

    // 0x141171a9d: mov r12, qword ptr [rbp - 0x10]
    r12 = v2831;

    // 0x141171aab: mov rdi, r11
    rdi = v3749;

    // 0x141171ace: mov rdi, rcx
    rdi = v3714;

    // 0x141171ae4: imul r13, r8
    r13 = v3769;

    // 0x141171aeb: imul r15, rdx
    r15 = v3826;

    // 0x141171aef: mov r10, rdx
    r10 = v3630;

    // 0x141171b05: mov r13, qword ptr [rbp - 0x20]
    r13 = v3653;

    // 0x141171b09: imul rax, r13
    rax = v3858;

    // 0x141171b5a: mov r12, rdi
    r12 = v3794;

    // 0x141171b6a: imul rbx, rcx
    rbx = v3949;

    // 0x141171b6e: mov r15, rcx
    r15 = v3889;

    // 0x141171b91: imul rsi, r8
    rsi = v4027;

    // 0x141171bc2: mov rdi, r10
    rdi = v3838;

    // 0x141171bc5: imul rcx, r10
    rcx = v4066;

    // 0x141171bcd: mov r8, qword ptr [rbp - 0x10]
    r8 = v2831;

    // 0x141171bee: mov r10, rdx
    r10 = v4121;

    // 0x141171c1e: mov r11, r13
    r11 = v3866;

    // 0x141171c21: imul rsi, r13
    rsi = v4150;

    // 0x141171c3b: mov r13, r15
    r13 = v3998;

    // 0x141171c3e: imul rax, r15
    rax = v4191;

    // 0x141171c76: imul rbx, rdi
    rbx = v4268;

    // 0x141171c9a: mov r8, qword ptr [rbp - 0x80]
    r8 = v2997;

    // 0x141171c9e: mov rax, r8
    rax = v4315;

    // 0x141171cb9: mov rdi, rax
    rdi = v4332;

    // 0x141171cbc: mov rsi, rdx
    rsi = v4333;

    // 0x141171cc1: imul r10, r13
    r10 = v4129;

    // 0x141171ce6: imul r15, r11
    r15 = v4307;

    // 0x141171cea: add rax, rdi
    rax = v4337;

    // 0x141171cf9: lea rcx, [rax + rsi]
    rcx = v4400;

    // 0x141171d00: add rsi, rsi
    rsi = v4404;

    // 0x141171d03: mov r8, rcx
    r8 = v4402;

    // 0x141171d06: sub rcx, rsi
    rcx = v4402;

    // 0x141171d0c: mov r10, rax
    r10 = v4384;

    // 0x141171d2f: mov rdx, r8
    rdx = v4454;

    // 0x141171d63: mov rax, qword ptr [rbp - 0xd0]
    rax = v3306;

    // 0x141171d93: imul rcx, r13
    rcx = v4626;

    // 0x141171dab: mov r12, qword ptr [rbp - 0x70]
    r12 = v3893;

    // 0x141171daf: mov rsi, r12
    rsi = v4659;

    // 0x141171db2: xor rsi, rax
    rsi = v4657;

    // 0x141171db9: mov rcx, rsi
    rcx = v4670;

    // 0x141171dc0: mov rdx, rsi
    rdx = v4670;

    // 0x141171dd7: mov r8, r12
    r8 = v4659;

    // 0x141171dda: xor r8, rsi
    r8 = v4706;

    // 0x141171de1: mov rcx, r8
    rcx = v4717;

    // 0x141171de8: mov r10, r8
    r10 = v4717;

    // 0x141171e07: mov rsi, r12
    rsi = v4659;

    // 0x141171e0a: xor rsi, rax
    rsi = v4761;

    // 0x141171e11: mov rcx, rsi
    rcx = v4772;

    // 0x141171e18: mov rbx, rsi
    rbx = v4772;

    // 0x141171e43: mov rsi, r12
    rsi = v4659;

    // 0x141171e46: xor rsi, rax
    rsi = v4828;

    // 0x141171e4d: mov rcx, rsi
    rcx = v4839;

    // 0x141171e54: mov rbx, rsi
    rbx = v4839;

    // 0x141171e9f: mov rbx, r12
    rbx = v4659;

    // 0x141171ea2: xor rbx, r8
    rbx = v4939;

    // 0x141171ea9: mov rcx, rbx
    rcx = v4950;

    // 0x141171eb0: mov r15, rbx
    r15 = v4950;

    // 0x141171ee4: mov rbx, rdx
    rbx = v5018;

    // 0x141171ef1: mov r8, rcx
    r8 = v5016;

    // 0x141171ef4: mov r10, rcx
    r10 = v5016;

    // 0x141171ef7: xor r8, rdi
    r8 = v5022;

    // 0x141171efe: mov rcx, r8
    rcx = v5035;

    // 0x141171f05: mov rdx, r8
    rdx = v5035;

    // 0x141171f11: mov r11, rbx
    r11 = v5064;

    // 0x141171f2c: mov rdi, r10
    rdi = v5026;

    // 0x141171f2f: xor rdi, rsi
    rdi = v5095;

    // 0x141171f36: mov rcx, rdi
    rcx = v5106;

    // 0x141171f3d: mov r8, rdi
    r8 = v5106;

    // 0x141171f68: mov rbx, r10
    rbx = v5026;

    // 0x141171f72: xor rbx, r8
    rbx = v5162;

    // 0x141171f79: mov rcx, rbx
    rcx = v5184;

    // 0x141171f80: mov rdi, rbx
    rdi = v5184;

    // 0x141171f9e: mov rbx, r10
    rbx = v5026;

    // 0x141171fa1: xor rbx, r8
    rbx = v5231;

    // 0x141171fa8: mov rcx, rbx
    rcx = v5242;

    // 0x141171faf: mov r15, rbx
    r15 = v5242;

    // 0x141171fe4: mov r12, r9
    r12 = v2833;

    // 0x141171fea: mov r8, qword ptr [rbp - 8]
    r8 = v2893;

    // 0x141171fff: sub rdx, rax
    rdx = v5342;

    // 0x141172002: imul rdx, rdi
    rdx = v5344;

    // 0x141172013: mov r9, r8
    r9 = v5372;

    // 0x141172020: mov r10, qword ptr [rbp - 0x38]
    r10 = v3130;

    // 0x141172024: xor r10, rsi
    r10 = v5381;

    // 0x14117202b: mov rcx, r10
    rcx = v5392;

    // 0x141172032: mov r8, r10
    r8 = v5392;

    // 0x141172059: add rdx, rax
    rdx = v5352;

    // 0x14117205c: mov rax, r8
    rax = v5457;

    // 0x14117206f: imul r11, rdi
    r11 = v5495;

    // 0x141172080: mov r15, qword ptr [rbp - 0x80]
    r15 = v2997;

    // 0x141172084: mov rsi, r15
    rsi = v5517;

    // 0x141172087: xor rsi, rdx
    rsi = v5515;

    // 0x14117208e: mov rcx, rsi
    rcx = v5528;

    // 0x141172095: mov rax, rsi
    rax = v5528;

    // 0x1411720a9: mov r8, r15
    r8 = v5517;

    // 0x1411720ac: xor r8, rdi
    r8 = v5557;

    // 0x1411720b3: mov rcx, r8
    rcx = v5568;

    // 0x1411720ba: mov r9, r8
    r9 = v5568;

    // 0x1411720ec: mov rdi, r15
    rdi = v5517;

    // 0x1411720ef: xor rdi, rsi
    rdi = v5635;

    // 0x1411720f6: mov rcx, rdi
    rcx = v5646;

    // 0x1411720fd: mov r8, rdi
    r8 = v5646;

    // 0x141172104: shr r8, cl
    r8 = v5661;

    // 0x14117211e: mov r9, qword ptr [rbp - 0x20]
    r9 = v3653;

    // 0x14117213c: imul rdi, rsi
    rdi = v5715;

    // 0x141172140: mov r10, rdi
    r10 = v5736;

    // 0x141172153: mov rdi, r15
    rdi = v5517;

    // 0x141172156: xor rdi, rsi
    rdi = v5751;

    // 0x14117215d: mov rcx, rdi
    rcx = v5762;

    // 0x141172164: mov r8, rdi
    r8 = v5762;

    // 0x14117218e: mov r9, rsi
    r9 = v5833;

    // 0x14117219b: xor r15, rdi
    r15 = v5837;

    // 0x1411721a2: mov rcx, r15
    rcx = v5846;

    // 0x1411721a9: mov rsi, r15
    rsi = v5846;

    // 0x1411721b9: mov rbx, r9
    rbx = v5877;

    // 0x1411721cd: mov rax, r10
    rax = v5740;

    // 0x1411721dd: mov r15, qword ptr [rbp - 0x28]
    r15 = v3038;

    // 0x1411721e1: mov r8, r15
    r8 = v5935;

    // 0x1411721e4: xor r8, rdi
    r8 = t13;

    // 0x1411721e7: imul r8, rdi
    r8 = t14;

    // 0x1411721eb: mov rcx, r8
    rcx = v5946;

    // 0x1411721ee: shr rcx, 0x3c
    rcx = t15;

    // 0x1411721f2: mov rdx, r8
    rdx = v5946;

    // 0x1411721f5: shr rdx, 0x20
    rdx = t16;

    // 0x1411721f9: shr rdx, cl
    rdx = t17;

    // 0x141172209: xor rdx, r8
    rdx = t18;

    // 0x14117220c: imul rdx, rdi
    rdx = t19;

    // 0x14117221a: mov rdi, r15
    rdi = v5935;

    // 0x14117221d: xor rdi, rsi
    rdi = t20;

    // 0x141172220: imul rdi, rsi
    rdi = t21;

    // 0x141172224: mov rcx, rdi
    rcx = v6007;

    // 0x141172227: shr rcx, 0x3c
    rcx = t22;

    // 0x14117222b: mov r9, rdi
    r9 = v6007;

    // 0x14117222e: shr r9, 0x20
    r9 = t23;

    // 0x141172232: shr r9, cl
    r9 = t24;

    // 0x141172235: xor r9, rdi
    r9 = t25;

    // 0x141172238: imul r9, rsi
    r9 = t26;

    // 0x14117223c: xor r9, rdx
    r9 = t27;

    // 0x141172249: xor r8, r9
    r8 = t28;

    // 0x141172256: mov rdi, r15
    rdi = v5935;

    // 0x141172259: mov r14, r15
    r14 = v5935;

    // 0x14117225c: xor rdi, rsi
    rdi = t29;

    // 0x14117225f: imul rdi, rsi
    rdi = t30;

    // 0x141172263: mov rcx, rdi
    rcx = v6076;

    // 0x141172266: shr rcx, 0x3c
    rcx = t31;

    // 0x14117226a: mov r9, rdi
    r9 = v6076;

    // 0x14117226d: shr r9, 0x20
    r9 = t32;

    // 0x141172271: shr r9, cl
    r9 = t33;

    // 0x141172274: xor r9, rdi
    r9 = t34;

    // 0x141172277: imul r9, rsi
    r9 = t35;

    // 0x14117227b: xor r9, rdx
    r9 = t36;

    // 0x141172288: xor rcx, r9
    rcx = t37;

    // 0x14117229c: lea rsi, [rax + r10]
    rsi = v5923;

    // 0x1411722a0: mov r15, rax
    r15 = v5923;

    // 0x1411722bb: imul rdi, r9
    rdi = v6170;

    // 0x1411722bf: or rcx, r8
    rcx = t38;

    // 0x1411722c2: sete bl
    rbx = t39;

    // 0x1411722cf: mov r9, r14
    r9 = v6067;

    // 0x1411722d2: mov rax, r14
    rax = v6067;

    // 0x1411722d5: xor r9, r8
    r9 = t40;

    // 0x1411722d8: imul r9, r8
    r9 = t41;

    // 0x1411722dc: mov rcx, r9
    rcx = v6217;

    // 0x1411722df: shr rcx, 0x3c
    rcx = t42;

    // 0x1411722e3: mov r14, r9
    r14 = v6217;

    // 0x1411722e6: shr r14, 0x20
    r14 = t43;

    // 0x1411722ea: shr r14, cl
    r14 = t44;

    // 0x1411722ed: and bl, r13b
    rbx = t45;

    // 0x1411722f0: xor r14, r9
    r14 = t46;

    // 0x1411722f3: imul r14, r8
    r14 = t47;

    // 0x1411722f7: xor r14, rdx
    r14 = t48;

    // 0x14117230a: sete r8b
    r8 = t49;

    // 0x14117230e: mov r14, r8
    r14 = v6288;

    // 0x14117231b: xor rax, r8
    rax = t50;

    // 0x14117231e: imul rax, r8
    rax = t51;

    // 0x141172322: mov rcx, rax
    rcx = v6301;

    // 0x141172325: shr rcx, 0x3c
    rcx = t52;

    // 0x141172329: mov r13, rax
    r13 = v6301;

    // 0x14117232c: shr r13, 0x20
    r13 = t53;

    // 0x141172330: shr r13, cl
    r13 = t54;

    // 0x141172333: movzx ecx, bl
    rcx = t55;

    // 0x141172336: and r14d, ecx
    r14 = t56;

    // 0x141172339: xor r13, rax
    r13 = t57;

    // 0x14117233c: imul r13, r8
    r13 = t58;

    // 0x141172340: xor r13, rdx
    r13 = t59;

    // 0x14117234a: mov rcx, r13
    rcx = v6353;

    // 0x14117234d: sub rcx, r11
    rcx = t60;

    // 0x141172350: sub rcx, r15
    rcx = t61;

    // 0x141172353: sub rcx, r10
    rcx = v6381;

    // 0x141172356: sub rcx, rdi
    rcx = t62;

    // 0x141172363: add rax, rcx
    rax = t63;

    // 0x14117237d: mov rsi, rcx
    rsi = v6433;

    // 0x141172390: mov r9, qword ptr [rbp - 0x70]
    r9 = v3893;

    // 0x141172394: mov rdx, r9
    rdx = v6463;

    // 0x14117239e: imul rax, r14
    rax = t64;

    // 0x1411723a2: add rsi, rax
    rsi = t65;

    // 0x1411723a9: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2805;

    // 0x1411723b0: sub rdi, rdx
    rdi = v6508;

    // 0x1411723b3: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5064;

    // 0x1411723ba: mov rsi, r8
    rsi = v6518;

    // 0x1411723c1: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5026;

    // 0x1411723c8: sub rcx, rdx
    rcx = v6526;

    // 0x1411723cf: sub rcx, rsi
    rcx = v6528;

    // 0x1411723d2: sub rdi, rsi
    rdi = v6510;

    // 0x1411723d5: mov rdx, rcx
    rdx = v6538;

    // 0x1411723dd: add rax, rdx
    rax = v6556;

    // 0x1411723e0: sub rdi, rdx
    rdi = v6546;

    // 0x1411723e3: sub rcx, rdx
    rcx = v6538;

    // 0x1411723e6: mov rdx, qword ptr [rbp - 8]
    rdx = v5877;

    // 0x1411723ea: or rdx, qword ptr [rbp - 0x30]
    rdx = v5723;

    // 0x1411723f5: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5428;

    // 0x1411723f9: or rsi, rdx
    rsi = v6604;

    // 0x141172403: mov rdx, rdi
    rdx = v6568;

    // 0x141172406: imul rdx, rsi
    rdx = v6624;

    // 0x14117240a: add rax, rdx
    rax = v6626;

    // 0x14117240d: sub rcx, rdx
    rcx = t66;

    // 0x141172410: sub rdi, rdx
    rdi = t67;

    // 0x141172413: imul rcx, qword ptr [rbp - 0x20]
    rcx = v6638;

    // 0x141172418: add rax, rcx
    rax = t68;

    // 0x14117241b: mov rdx, rdi
    rdx = v6646;

    // 0x14117241e: sub rdx, rcx
    rdx = t69;

    // 0x141172421: imul rdx, r14
    rdx = t70;

    // 0x141172425: add rdx, rax
    rdx = t71;

    // 0x14117242f: mov rcx, r9
    rcx = v6463;

    // 0x141172436: mov r14, qword ptr [rbp - 0x110]
    r14 = v3012;

    // 0x14117243d: mov rax, r14
    rax = v6708;

    // 0x141172440: shr rax, 0x14
    rax = t72;

    // 0x141172446: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2818;

    // 0x14117244a: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3038;

    // 0x14117244e: sub rcx, rsi
    rcx = t73;

    // 0x141172463: mov rcx, r9
    rcx = v6463;

    // 0x141172475: lea edx, [r9 + r14]
    rdx = t74;

    // 0x141172479: mov r15, r9
    r15 = v6463;

    // 0x14117247c: mov r8d, edx
    r8 = t74;

    // 0x14117247f: and r8d, r12d
    r8 = t75;

    // 0x141172482: lea r9d, [rsi + rdx]
    r9 = t76;

    // 0x141172486: sub r9d, r11d
    r9 = t76;

    // 0x141172489: and r9d, r12d
    r9 = t77;

    // 0x14117248c: mov rcx, r14
    rcx = v6708;

    // 0x14117248f: shr rcx, 0x15
    rcx = t78;

    // 0x141172493: mov rdi, r15
    rdi = v6797;

    // 0x1411724a2: add edi, ecx
    rdi = t79;

    // 0x1411724a4: shr rsi, 0x15
    rsi = t80;

    // 0x1411724ad: seta bl
    rbx = t81;

    // 0x1411724b0: sub edx, r11d
    rdx = t74;

    // 0x1411724b3: and edx, r12d
    rdx = t82;

    // 0x1411724bc: seta r13b
    r13 = t83;

    // 0x1411724ce: add edi, ebx
    rdi = t84;

    // 0x1411724d0: mov r12d, edi
    r12 = t84;

    // 0x1411724d3: sub edi, eax
    rdi = t84;

    // 0x1411724d5: lea r8d, [rdi + rsi]
    r8 = t85;

    // 0x1411724d9: add r8d, r13d
    r8 = t86;

    // 0x1411724dc: sub r8d, r10d
    r8 = t86;

    // 0x1411724df: mov edx, r8d
    rdx = t86;

    // 0x1411724e2: shl r8, 0x15
    r8 = t87;

    // 0x1411724e6: or r9, r8
    r9 = t88;

    // 0x1411724ed: mov r10, r14
    r10 = v6708;

    // 0x1411724f0: shr r10, 0x29
    r10 = t89;

    // 0x1411724f4: mov r8, r15
    r8 = v6797;

    // 0x141172508: and r12d, r10d
    r12 = t90;

    // 0x14117250b: and edx, r10d
    rdx = t91;

    // 0x14117250e: mov r8, r15
    r8 = v6797;

    // 0x141172528: mov r9, r14
    r9 = v6708;

    // 0x14117252b: mov r10, r14
    r10 = v6708;

    // 0x14117252e: shr r9, 0x2a
    r9 = t92;

    // 0x141172539: add r8d, r9d
    r8 = t93;

    // 0x14117253c: mov r9, qword ptr [rbp - 0x28]
    r9 = v3038;

    // 0x141172540: shr r9, 0x2a
    r9 = t94;

    // 0x141172552: seta r9b
    r9 = t95;

    // 0x141172563: add ecx, ebx
    rcx = t96;

    // 0x14117256e: sete r14b
    r14 = t97;

    // 0x141172572: mov r11d, r14d
    r11 = t98;

    // 0x141172575: and r11d, ebx
    r11 = t99;

    // 0x141172578: or r11d, r9d
    r11 = t100;

    // 0x14117257e: sub edi, ecx
    rdi = t84;

    // 0x141172580: and edi, r15d
    rdi = t101;

    // 0x141172587: seta bl
    rbx = t102;

    // 0x141172594: add esi, r13d
    rsi = t103;

    // 0x14117259f: sete dl
    rdx = t104;

    // 0x1411725a8: mov esi, edx
    rsi = t105;

    // 0x1411725aa: and esi, r13d
    rsi = t106;

    // 0x1411725ad: or esi, ebx
    rsi = t107;

    // 0x1411725d7: and rdx, qword ptr [rbp - 0x78]
    rdx = t108;

    // 0x1411725e2: add r8d, r11d
    r8 = t109;

    // 0x1411725e5: mov r12d, r8d
    r12 = t109;

    // 0x1411725e8: sub r8d, dword ptr [rbp - 0x50]
    r8 = t109;

    // 0x1411725ec: mov rax, qword ptr [rbp - 0xb0]
    rax = v7132;

    // 0x1411725f3: add eax, r8d
    rax = t110;

    // 0x1411725f6: add eax, esi
    rax = t111;

    // 0x1411725f8: sub eax, edi
    rax = t111;

    // 0x1411725fa: mov ebx, eax
    rbx = t111;

    // 0x1411725fc: shl rax, 0x2a
    rax = t112;

    // 0x141172600: or rdx, rax
    rdx = t113;

    // 0x141172603: mov rax, r10
    rax = v7101;

    // 0x141172606: shr rax, 0x3f
    rax = t114;

    // 0x14117260a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3038;

    // 0x14117260e: mov r13, qword ptr [rbp - 0x58]
    r13 = v6749;

    // 0x141172612: lea r9, [rcx + r13]
    r9 = v7478;

    // 0x14117261a: shr rcx, 0x3f
    rcx = t115;

    // 0x14117261e: xor eax, ecx
    rax = t116;

    // 0x141172620: mov r13, qword ptr [rbp - 0x70]
    r13 = v3893;

    // 0x141172624: mov rcx, r13
    rcx = v7510;

    // 0x14117262b: xor cl, al
    rcx = t117;

    // 0x14117262d: mov rax, r13
    rax = v7510;

    // 0x141172634: shr r10, 0x3e
    r10 = t118;

    // 0x14117263b: xor r10b, cl
    r10 = t117;

    // 0x14117263e: mov r9, r10
    r9 = v7551;

    // 0x141172646: and r12d, eax
    r12 = t119;

    // 0x141172649: and ebx, eax
    rbx = t120;

    // 0x141172658: seta r10b
    r10 = t121;

    // 0x14117265c: and r14b, byte ptr [rbp - 0x98]
    r14 = t122;

    // 0x141172663: mov eax, dword ptr [rbp - 0x9c]
    rax = t123;

    // 0x141172669: or al, r14b
    rax = t124;

    // 0x14117266c: add r11d, dword ptr [rbp - 0xe0]
    r11 = t125;

    // 0x14117267a: sete cl
    rcx = t126;

    // 0x14117267d: and cl, al
    rcx = t127;

    // 0x14117267f: or cl, r10b
    rcx = t128;

    // 0x141172682: xor cl, r9b
    rcx = t129;

    // 0x141172685: sub r8d, edi
    r8 = t109;

    // 0x141172688: and r8d, r13d
    r8 = t130;

    // 0x14117268e: seta al
    rax = t131;

    // 0x141172691: mov ebx, dword ptr [rbp - 0xa4]
    rbx = t132;

    // 0x141172697: and bl, byte ptr [rbp - 0xa0]
    rbx = t133;

    // 0x14117269d: mov r9d, dword ptr [rbp - 0x14]
    r9 = t134;

    // 0x1411726a1: or r9b, bl
    r9 = t135;

    // 0x1411726a4: add esi, dword ptr [rbp - 0xb0]
    rsi = t136;

    // 0x1411726b0: sete bl
    rbx = t137;

    // 0x1411726b3: and bl, r9b
    rbx = t138;

    // 0x1411726b6: or bl, al
    rbx = t139;

    // 0x1411726bb: seta al
    rax = t140;

    // 0x1411726d7: sete sil
    rsi = t141;

    // 0x1411726db: and sil, r8b
    rsi = t142;

    // 0x1411726de: or sil, al
    rsi = t142;

    // 0x1411726e1: xor sil, cl
    rsi = t143;

    // 0x1411726e4: xor sil, bl
    rsi = t144;

    // 0x1411726e7: movzx eax, sil
    rax = t145;

    // 0x1411726eb: shl rax, 0x3f
    rax = t146;

    // 0x1411726ef: btr rdx, 0x3f
    rdx = t147;

    // 0x1411726f4: mov rsi, qword ptr [rbp - 0x78]
    rsi = v7482;

    // 0x1411726f8: sub rdx, rsi
    rdx = t148;

    // 0x1411726fb: add rdx, rax
    rdx = t149;

    // 0x1411726fe: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6730;

    // 0x141172702: sub rcx, qword ptr [rbp - 0x58]
    rcx = v7835;

    // 0x141172706: imul rdx, qword ptr [rbp - 0x10]
    rdx = v7827;

    // 0x14117270b: add rsi, rdx
    rsi = t150;

    // 0x14117270e: mov r9, rsi
    r9 = v7849;

    // 0x141172711: sub rcx, rdx
    rcx = t151;

    // 0x141172714: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5723;

    // 0x141172718: mov r14, rdx
    r14 = v7867;

    // 0x14117271b: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6178;

    // 0x141172722: mov rsi, qword ptr [rbp - 8]
    rsi = v5877;

    // 0x141172726: or rsi, qword ptr [rbp - 0x38]
    rsi = v5428;

    // 0x14117272a: mov r8, qword ptr [rbp - 0x60]
    r8 = v6335;

    // 0x14117272e: or r14, r8
    r14 = t152;

    // 0x141172731: mov rax, rsi
    rax = v7882;

    // 0x141172738: or rax, r14
    rax = t153;

    // 0x14117273b: imul rcx, rax
    rcx = t154;

    // 0x14117273f: add rcx, r9
    rcx = t155;

    // 0x141172750: or rcx, qword ptr [rbp - 0x160]
    rcx = v2861;

    // 0x141172757: or rcx, rdx
    rcx = v7867;

    // 0x14117275d: imul rcx, qword ptr [rbp - 0x150]
    rcx = v3276;

    // 0x141172776: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3245;

    // 0x14117277d: sub rax, rsi
    rax = t156;

    // 0x141172780: sub rax, rcx
    rax = t157;

    // 0x14117278d: add rdx, rax
    rdx = t158;

    // 0x141172790: add rcx, rsi
    rcx = t159;

    // 0x14117279d: add rax, rcx
    rax = t160;

    // 0x1411727a0: or r8, rdi
    r8 = t161;

    // 0x1411727a7: imul rdx, r8
    rdx = t162;

    // 0x1411727ab: add rax, rdx
    rax = t163;

    // 0x1411727b2: mov r10, qword ptr [rbp - 0x70]
    r10 = v3893;

    // 0x1411727b9: mov rax, qword ptr [rbp - 0x168]
    rax = v2925;

    // 0x1411727d9: mov rcx, r10
    rcx = v8071;

    // 0x1411727e0: mov rdi, rax
    rdi = v8075;

    // 0x141172818: or rsi, r15
    rsi = v8219;

    // 0x14117285c: mov r11, qword ptr [rbp - 0x128]
    r11 = v4349;

    // 0x1411728a4: or rsi, r10
    rsi = v8437;

    // 0x1411728a7: mov rax, qword ptr [rbp - 8]
    rax = v7882;

    // 0x1411728af: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5064;

    // 0x1411728b6: or r14, rcx
    r14 = v7891;

    // 0x1411728b9: or r14, rax
    r14 = t164;

    // 0x1411728bc: mov r15, qword ptr [rbp - 0x180]
    r15 = v2984;

    // 0x1411728c3: sub r15, rsi
    r15 = v8485;

    // 0x1411728c6: imul r15, r14
    r15 = t165;

    // 0x1411728ca: add r15, rsi
    r15 = v8495;

    // 0x1411728cd: mov r8, qword ptr [rbp - 0x30]
    r8 = v5723;

    // 0x1411728d1: or r8, rcx
    r8 = v8507;

    // 0x1411728d7: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2997;

    // 0x1411728db: mov rax, qword ptr [rbp - 0x158]
    rax = v3557;

    // 0x1411728e2: sub rsi, rax
    rsi = v8523;

    // 0x1411728e9: mov r13, qword ptr [rbp - 0x118]
    r13 = v4554;

    // 0x1411728f0: sub r13, rax
    r13 = v8539;

    // 0x1411728f3: sub r13, r8
    r13 = v8541;

    // 0x1411728f6: add r8, rax
    r8 = v8525;

    // 0x1411728f9: mov r10, qword ptr [rbp - 0x50]
    r10 = v8030;

    // 0x1411728fd: imul r13, r10
    r13 = t166;

    // 0x141172901: add r13, r8
    r13 = v8567;

    // 0x14117290d: mov r8, rax
    r8 = v8525;

    // 0x14117292a: mov rbx, qword ptr [rbp - 0x138]
    rbx = v4221;

    // 0x141172931: mov r12, qword ptr [rbp - 0x120]
    r12 = v4638;

    // 0x141172943: or rsi, r8
    rsi = v8590;

    // 0x14117294d: mov r12, qword ptr [rbp - 0x170]
    r12 = v2673;

    // 0x141172954: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6489;

    // 0x14117295c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6680;

    // 0x141172968: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7922;

    // 0x141172971: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8052;

    // 0x14117299b: or rsi, rax
    rsi = v8768;

    // 0x14117299e: mov rax, qword ptr [rbp - 0x178]
    rax = v2999;

    // 0x1411729a5: sub rax, rsi
    rax = t167;

    // 0x1411729a8: imul rax, r14
    rax = t168;

    // 0x1411729ac: add rax, rsi
    rax = t169;

    // 0x1411729c1: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v5318;

    // 0x1411729cb: mov rsi, qword ptr [rbp - 0x188]
    rsi = v3025;

    // 0x1411729d2: sub rax, rsi
    rax = t170;

    // 0x1411729df: add rdx, rax
    rdx = t171;

    // 0x1411729e2: imul rdx, r10
    rdx = t172;

    // 0x1411729e6: add rdx, rsi
    rdx = t173;

    // 0x1411729fe: mov r10, qword ptr [rbp - 0x190]
    r10 = v3051;

    // 0x141172a05: mov rax, r10
    rax = v8887;

    // 0x141172a08: mov r11, qword ptr [rbp - 0xc8]
    r11 = v5026;

    // 0x141172a0f: sub rax, r11
    rax = v8889;

    // 0x141172a32: add r11, rcx
    r11 = v8913;

    // 0x141172a35: sub rsi, r11
    rsi = v8880;

    // 0x141172a45: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5324;

    // 0x141172a49: imul r9, rbx
    r9 = v8935;

    // 0x141172a4d: add rcx, r9
    rcx = v8945;

    // 0x141172a50: sub rax, rcx
    rax = t174;

    // 0x141172a53: mov rsi, r10
    rsi = v8887;

    // 0x141172a56: and rsi, 0xffffffffffffff00
    rsi = t175;

    // 0x141172a5d: sub rsi, r11
    rsi = v8967;

    // 0x141172a60: add rsi, qword ptr [rbp - 0x28]
    rsi = v8974;

    // 0x141172a64: sub rsi, r9
    rsi = t176;

    // 0x141172a67: add r9, r11
    r9 = v8945;

    // 0x141172a6a: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v6606;

    // 0x141172a71: imul rcx, rax
    rcx = v8957;

    // 0x141172a75: sub rsi, rcx
    rsi = t177;

    // 0x141172a78: sub rax, rcx
    rax = t178;

    // 0x141172a7b: add r9, rcx
    r9 = t179;

    // 0x141172a7e: mov r14, qword ptr [rbp - 0x20]
    r14 = v6178;

    // 0x141172a82: imul rsi, r14
    rsi = v9012;

    // 0x141172a86: sub rax, rsi
    rax = t180;

    // 0x141172a89: add r9, rsi
    r9 = t181;

    // 0x141172a8c: mov r11, qword ptr [rbp - 0x60]
    r11 = v6335;

    // 0x141172a90: imul rax, r11
    rax = t182;

    // 0x141172a94: add r9, rax
    r9 = t183;

    // 0x141172ab0: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3306;

    // 0x141172ab7: mov r8, qword ptr [rbp - 0x130]
    r8 = v4895;

    // 0x141172ac4: add rcx, qword ptr [rbp - 0x100]
    rcx = t184;

    // 0x141172acb: mov r9, qword ptr [rbp - 0x38]
    r9 = v5428;

    // 0x141172acf: imul rax, r9
    rax = v9105;

    // 0x141172ad3: sub rcx, rax
    rcx = t185;

    // 0x141172ad6: mov rsi, rcx
    rsi = v9127;

    // 0x141172ae3: add rcx, rsi
    rcx = t186;

    // 0x141172ae6: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2792;

    // 0x141172aed: mov r10, qword ptr [rbp - 0x148]
    r10 = v3794;

    // 0x141172b0a: imul rcx, r11
    rcx = t187;

    // 0x141172b0e: add rax, rcx
    rax = t188;

    // 0x141172b23: add rax, rdi
    rax = v9208;

    // 0x141172b26: imul rax, rbx
    rax = v9210;

    // 0x141172b3a: imul rcx, r9
    rcx = v9232;

    // 0x141172b4e: imul rsi, qword ptr [rbp - 0xf8]
    rsi = v9254;

    // 0x141172b66: imul r8, r14
    r8 = v9276;

    // 0x141172b7a: imul r9, r11
    r9 = t189;

    // 0x141172b7e: add rdx, r10
    rdx = v9149;

    // 0x141172b8d: add rdx, r9
    rdx = t190;

    // 0x141172b9a: add rax, rdx
    rax = t191;

    // 0x141172b9d: add rax, qword ptr [rbp - 0x68]
    rax = t192;

    // 0x141172ba8: pop rbp
    rbp = v2057;

    // 0x1403f1b48: mov rsp, r12
    rsp = v8684;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8699;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8712;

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
    rsi = v8725;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8499;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8571;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8805;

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
    rbx = v8859;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9064;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f1b58: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t193;
    *(uint8_t*)0x7fff001fee4e = t194;
    *(uint8_t*)0x7fff001fee4d = t195;
    *(uint8_t*)0x7fff001fee4c = t196;
    *(uint8_t*)0x7fff001fee4b = t197;
    *(uint8_t*)0x7fff001fee4a = t198;
    *(uint8_t*)0x7fff001fee49 = t199;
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
    *(uint8_t*)0x7fff001fee77 = t200;
    *(uint8_t*)0x7fff001fee76 = t201;
    *(uint8_t*)0x7fff001fee75 = t202;
    *(uint8_t*)0x7fff001fee74 = t203;
    *(uint8_t*)0x7fff001fee73 = t204;
    *(uint8_t*)0x7fff001fee72 = t205;
    *(uint8_t*)0x7fff001fee71 = t206;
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
    *(uint8_t*)0x7fff001fee97 = t207;
    *(uint8_t*)0x7fff001fee96 = t208;
    *(uint8_t*)0x7fff001fee95 = t209;
    *(uint8_t*)0x7fff001fee94 = t210;
    *(uint8_t*)0x7fff001fee93 = t211;
    *(uint8_t*)0x7fff001fee92 = t212;
    *(uint8_t*)0x7fff001fee91 = t213;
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
    *(uint8_t*)0x7fff001feecf = t214;
    *(uint8_t*)0x7fff001feece = t215;
    *(uint8_t*)0x7fff001feecd = t216;
    *(uint8_t*)0x7fff001feecc = t217;
    *(uint8_t*)0x7fff001feecb = t218;
    *(uint8_t*)0x7fff001feeca = t219;
    *(uint8_t*)0x7fff001feec9 = t220;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t221;
    *(uint8_t*)0x7fff001fee26 = t222;
    *(uint8_t*)0x7fff001fee25 = t223;
    *(uint8_t*)0x7fff001fee24 = t224;
    *(uint8_t*)0x7fff001fee23 = t225;
    *(uint8_t*)0x7fff001fee22 = t226;
    *(uint8_t*)0x7fff001fee21 = t227;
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
    *(uint8_t*)0x7fff001fef2f = t228;
    *(uint8_t*)0x7fff001fef2e = t229;
    *(uint8_t*)0x7fff001fef2d = t230;
    *(uint8_t*)0x7fff001fef2c = t231;
    *(uint8_t*)0x7fff001fef2b = t232;
    *(uint8_t*)0x7fff001fef2a = t233;
    *(uint8_t*)0x7fff001fef29 = t234;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t235;
    *(uint8_t*)0x7fff001fef3e = t236;
    *(uint8_t*)0x7fff001fef3d = t237;
    *(uint8_t*)0x7fff001fef3c = t238;
    *(uint8_t*)0x7fff001fef3b = t239;
    *(uint8_t*)0x7fff001fef3a = t240;
    *(uint8_t*)0x7fff001fef39 = t241;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t242;
    *(uint8_t*)0x7fff001fef46 = t243;
    *(uint8_t*)0x7fff001fef45 = t244;
    *(uint8_t*)0x7fff001fef44 = t245;
    *(uint8_t*)0x7fff001fef43 = t246;
    *(uint8_t*)0x7fff001fef42 = t247;
    *(uint8_t*)0x7fff001fef41 = t248;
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
    *(uint8_t*)0x7fff001fef67 = t249;
    *(uint8_t*)0x7fff001fef66 = t250;
    *(uint8_t*)0x7fff001fef65 = t251;
    *(uint8_t*)0x7fff001fef64 = t252;
    *(uint8_t*)0x7fff001fef63 = t253;
    *(uint8_t*)0x7fff001fef62 = t254;
    *(uint8_t*)0x7fff001fef61 = t255;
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
    *(uint8_t*)0x7fff001fef97 = t256;
    *(uint8_t*)0x7fff001fef96 = t257;
    *(uint8_t*)0x7fff001fef95 = t258;
    *(uint8_t*)0x7fff001fef94 = t259;
    *(uint8_t*)0x7fff001fef93 = t260;
    *(uint8_t*)0x7fff001fef92 = t261;
    *(uint8_t*)0x7fff001fef91 = t262;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t263;
    *(uint8_t*)0x7fff001fef9e = t264;
    *(uint8_t*)0x7fff001fef9d = t265;
    *(uint8_t*)0x7fff001fef9c = t266;
    *(uint8_t*)0x7fff001fef9b = t267;
    *(uint8_t*)0x7fff001fef9a = t268;
    *(uint8_t*)0x7fff001fef99 = t269;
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
    *(uint8_t*)0x7fff001fefb7 = t270;
    *(uint8_t*)0x7fff001fefb6 = t271;
    *(uint8_t*)0x7fff001fefb5 = t272;
    *(uint8_t*)0x7fff001fefb4 = t273;
    *(uint8_t*)0x7fff001fefb3 = t274;
    *(uint8_t*)0x7fff001fefb2 = t275;
    *(uint8_t*)0x7fff001fefb1 = t276;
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

    // 0x14048c12f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fa964e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fa965f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141171742: push rbp
    *(uint8_t*)0x7fff001fee37 = t249;
    *(uint8_t*)0x7fff001fee36 = t250;
    *(uint8_t*)0x7fff001fee35 = t251;
    *(uint8_t*)0x7fff001fee34 = t252;
    *(uint8_t*)0x7fff001fee33 = t253;
    *(uint8_t*)0x7fff001fee32 = t254;
    *(uint8_t*)0x7fff001fee31 = t255;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141171751: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x52;
    *(uint8_t*)0x7fff001fed5e = 0x25;
    *(uint8_t*)0x7fff001fed5d = 0x2c;
    *(uint8_t*)0x7fff001fed5c = 0x23;
    *(uint8_t*)0x7fff001fed5b = 0xe8;
    *(uint8_t*)0x7fff001fed5a = 0x1c;
    *(uint8_t*)0x7fff001fed59 = 0x9b;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x14117175d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t277;
    *(uint8_t*)0x7fff001fedae = t278;
    *(uint8_t*)0x7fff001fedad = t279;
    *(uint8_t*)0x7fff001fedac = t280;
    *(uint8_t*)0x7fff001fedab = t281;
    *(uint8_t*)0x7fff001fedaa = t282;
    *(uint8_t*)0x7fff001feda9 = t283;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x141171769: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t284;
    *(uint8_t*)0x7fff001fedf6 = t285;
    *(uint8_t*)0x7fff001fedf5 = t286;
    *(uint8_t*)0x7fff001fedf4 = t287;
    *(uint8_t*)0x7fff001fedf3 = t288;
    *(uint8_t*)0x7fff001fedf2 = t289;
    *(uint8_t*)0x7fff001fedf1 = t290;
    *(uint64_t*)0x7fff001fedf0 = v2818;

    // 0x141171796: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc59a808999aebeb9;

    // 0x14117179d: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v2861;

    // 0x1411717b0: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc59a808999aebeba;

    // 0x1411717dc: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x60;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x4;
    *(uint64_t*)0x7fff001fecc8 = v2925;

    // 0x1411717ea: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2893;

    // 0x1411717f1: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2831;

    // 0x141171808: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t291;
    *(uint8_t*)0x7fff001fecb6 = t292;
    *(uint8_t*)0x7fff001fecb5 = t293;
    *(uint8_t*)0x7fff001fecb4 = t294;
    *(uint8_t*)0x7fff001fecb3 = t295;
    *(uint8_t*)0x7fff001fecb2 = t296;
    *(uint8_t*)0x7fff001fecb1 = t297;
    *(uint64_t*)0x7fff001fecb0 = v2984;

    // 0x14117181f: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = t298;
    *(uint8_t*)0x7fff001fecbe = t299;
    *(uint8_t*)0x7fff001fecbd = t300;
    *(uint8_t*)0x7fff001fecbc = t301;
    *(uint8_t*)0x7fff001fecbb = t302;
    *(uint8_t*)0x7fff001fecba = t303;
    *(uint8_t*)0x7fff001fecb9 = t304;
    *(uint64_t*)0x7fff001fecb8 = v2999;

    // 0x14117182e: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t305;
    *(uint8_t*)0x7fff001fed26 = t306;
    *(uint8_t*)0x7fff001fed25 = t307;
    *(uint8_t*)0x7fff001fed24 = t308;
    *(uint8_t*)0x7fff001fed23 = t309;
    *(uint8_t*)0x7fff001fed22 = t310;
    *(uint8_t*)0x7fff001fed21 = t311;
    *(uint64_t*)0x7fff001fed20 = v3012;

    // 0x14117183d: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t312;
    *(uint8_t*)0x7fff001fecae = t313;
    *(uint8_t*)0x7fff001fecad = t314;
    *(uint8_t*)0x7fff001fecac = t315;
    *(uint8_t*)0x7fff001fecab = t316;
    *(uint8_t*)0x7fff001fecaa = t317;
    *(uint8_t*)0x7fff001feca9 = t318;
    *(uint64_t*)0x7fff001feca8 = v3025;

    // 0x14117184c: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t319;
    *(uint8_t*)0x7fff001fee0e = t320;
    *(uint8_t*)0x7fff001fee0d = t321;
    *(uint8_t*)0x7fff001fee0c = t322;
    *(uint8_t*)0x7fff001fee0b = t323;
    *(uint8_t*)0x7fff001fee0a = t324;
    *(uint8_t*)0x7fff001fee09 = t325;
    *(uint64_t*)0x7fff001fee08 = v3038;

    // 0x141171858: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t326;
    *(uint8_t*)0x7fff001feca6 = t327;
    *(uint8_t*)0x7fff001feca5 = t328;
    *(uint8_t*)0x7fff001feca4 = t329;
    *(uint8_t*)0x7fff001feca3 = t330;
    *(uint8_t*)0x7fff001feca2 = t331;
    *(uint8_t*)0x7fff001feca1 = t332;
    *(uint64_t*)0x7fff001feca0 = v3051;

    // 0x141171871: mov byte ptr [rax + rcx], sil
    *(uint8_t*)0x7fff001feda0 = 0x0;

    // 0x141171875: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2997;

    // 0x14117191f: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t333;
    *(uint8_t*)0x7fff001fecf6 = t334;
    *(uint8_t*)0x7fff001fecf5 = t335;
    *(uint8_t*)0x7fff001fecf4 = t336;
    *(uint8_t*)0x7fff001fecf3 = t337;
    *(uint8_t*)0x7fff001fecf2 = t338;
    *(uint8_t*)0x7fff001fecf1 = t339;
    *(uint64_t*)0x7fff001fecf0 = v3245;

    // 0x141171929: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = t340;
    *(uint8_t*)0x7fff001fece6 = t341;
    *(uint8_t*)0x7fff001fece5 = t342;
    *(uint8_t*)0x7fff001fece4 = t343;
    *(uint8_t*)0x7fff001fece3 = t344;
    *(uint8_t*)0x7fff001fece2 = t345;
    *(uint8_t*)0x7fff001fece1 = t346;
    *(uint64_t*)0x7fff001fece0 = v3276;

    // 0x141171943: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xff;
    *(uint8_t*)0x7fff001fed66 = 0xff;
    *(uint8_t*)0x7fff001fed65 = 0xff;
    *(uint8_t*)0x7fff001fed64 = 0xfe;
    *(uint8_t*)0x7fff001fed63 = 0xbf;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xc2;
    *(uint64_t*)0x7fff001fed60 = v3306;

    // 0x141171963: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141171973: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3130;

    // 0x141171988: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x1411719a3: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v3221;

    // 0x1411719b1: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411719c1: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x1411719fc: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141171a0d: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3557;

    // 0x141171a19: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x141171a53: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x9c9c88e754919ef4;

    // 0x141171a5c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3653;

    // 0x141171b19: cmp r9, rbx
    *(bytes<0>*)<sym> = 0x600310ed4af4b98a;

    // 0x141171b2d: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3893;

    // 0x141171b5d: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x3d;
    *(uint64_t*)0x7fff001fece8 = v3794;

    // 0x141171c45: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0x8f;
    *(uint8_t*)0x7fff001fecfe = 0xc6;
    *(uint8_t*)0x7fff001fecfd = 0x49;
    *(uint8_t*)0x7fff001fecfc = 0x9a;
    *(uint8_t*)0x7fff001fecfb = 0x7e;
    *(uint8_t*)0x7fff001fecfa = 0x7f;
    *(uint8_t*)0x7fff001fecf9 = 0xc5;
    *(uint64_t*)0x7fff001fecf8 = v4221;

    // 0x141171cc5: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x2;
    *(uint64_t*)0x7fff001fed08 = v4349;

    // 0x141171d38: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141171d41: cmp edx, 0xd3b06cf
    *(bytes<0>*)<sym> = 0x0;

    // 0x141171d5c: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x95;
    *(uint8_t*)0x7fff001fed1e = 0x37;
    *(uint8_t*)0x7fff001fed1d = 0x66;
    *(uint8_t*)0x7fff001fed1c = 0x91;
    *(uint8_t*)0x7fff001fed1b = 0xa7;
    *(uint8_t*)0x7fff001fed1a = 0x60;
    *(uint8_t*)0x7fff001fed19 = 0xd9;
    *(uint64_t*)0x7fff001fed18 = v4554;

    // 0x141171d9a: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x95;
    *(uint8_t*)0x7fff001fed16 = 0x37;
    *(uint8_t*)0x7fff001fed15 = 0x66;
    *(uint8_t*)0x7fff001fed14 = 0x91;
    *(uint8_t*)0x7fff001fed13 = 0xa7;
    *(uint8_t*)0x7fff001fed12 = 0x60;
    *(uint8_t*)0x7fff001fed11 = 0xd9;
    *(uint64_t*)0x7fff001fed10 = v4638;

    // 0x141171e78: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x8a;
    *(uint8_t*)0x7fff001fed06 = 0x73;
    *(uint8_t*)0x7fff001fed05 = 0x59;
    *(uint8_t*)0x7fff001fed04 = 0x7e;
    *(uint8_t*)0x7fff001fed03 = 0xc;
    *(uint8_t*)0x7fff001fed02 = 0x3f;
    *(uint8_t*)0x7fff001fed01 = 0x67;
    *(uint64_t*)0x7fff001fed00 = v4895;

    // 0x141171ed0: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc1bd4a38771a4866;

    // 0x141171f14: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5064;

    // 0x141171f6b: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5026;

    // 0x141171ff1: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5324;

    // 0x141172043: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5428;

    // 0x141172052: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0xae;
    *(uint8_t*)0x7fff001fed2e = 0x60;
    *(uint8_t*)0x7fff001fed2d = 0x11;
    *(uint8_t*)0x7fff001fed2c = 0xec;
    *(uint8_t*)0x7fff001fed2b = 0x6d;
    *(uint8_t*)0x7fff001fed2a = 0x35;
    *(uint8_t*)0x7fff001fed29 = 0x65;
    *(uint64_t*)0x7fff001fed28 = v5457;

    // 0x141172138: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5723;

    // 0x141172187: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x5eade3cd8072cd86;

    // 0x1411721bc: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v5877;

    // 0x14117228f: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0xf8;
    *(uint8_t*)0x7fff001fed76 = 0xe1;
    *(uint8_t*)0x7fff001fed75 = 0xaf;
    *(uint8_t*)0x7fff001fed74 = 0xef;
    *(uint8_t*)0x7fff001fed73 = 0xd7;
    *(uint8_t*)0x7fff001fed72 = 0xe;
    *(uint8_t*)0x7fff001fed71 = 0xfc;
    *(uint64_t*)0x7fff001fed70 = v5318;

    // 0x1411722b7: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6178;

    // 0x141172307: cmp r14, rcx
    *(bytes<0>*)<sym> = t347;

    // 0x141172333: movzx ecx, bl
    *(bytes<0>*)<sym> = t348;
    *(bytes<0>*)<sym> = t349;

    // 0x141172336: and r14d, ecx
    *(bytes<0>*)<sym> = t350;

    // 0x141172343: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = t351;
    *(uint8_t*)0x7fff001fed36 = t352;
    *(uint8_t*)0x7fff001fed35 = t353;
    *(uint8_t*)0x7fff001fed34 = t354;
    *(uint8_t*)0x7fff001fed33 = t355;
    *(uint8_t*)0x7fff001fed32 = t356;
    *(uint8_t*)0x7fff001fed31 = t357;
    *(uint64_t*)0x7fff001fed30 = v6353;

    // 0x141172384: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0xf8;
    *(uint8_t*)0x7fff001fed4e = 0xe1;
    *(uint8_t*)0x7fff001fed4d = 0xaf;
    *(uint8_t*)0x7fff001fed4c = 0xef;
    *(uint8_t*)0x7fff001fed4b = 0xd7;
    *(uint8_t*)0x7fff001fed4a = 0xe;
    *(uint8_t*)0x7fff001fed49 = 0xfc;
    *(uint64_t*)0x7fff001fed48 = v6443;

    // 0x14117239a: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t358;
    *(uint8_t*)0x7fff001fedd6 = t359;
    *(uint8_t*)0x7fff001fedd5 = t360;
    *(uint8_t*)0x7fff001fedd4 = t361;
    *(uint8_t*)0x7fff001fedd3 = t362;
    *(uint8_t*)0x7fff001fedd2 = t363;
    *(uint8_t*)0x7fff001fedd1 = t364;
    *(uint64_t*)0x7fff001fedd0 = v6335;

    // 0x1411723a5: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t365;
    *(uint8_t*)0x7fff001fedce = t366;
    *(uint8_t*)0x7fff001fedcd = t367;
    *(uint8_t*)0x7fff001fedcc = t368;
    *(uint8_t*)0x7fff001fedcb = t369;
    *(uint8_t*)0x7fff001fedca = t370;
    *(uint8_t*)0x7fff001fedc9 = t371;
    *(uint64_t*)0x7fff001fedc8 = v6489;

    // 0x1411723ee: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6586;

    // 0x1411723fc: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6606;

    // 0x141172428: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t372;
    *(uint8_t*)0x7fff001fedae = t373;
    *(uint8_t*)0x7fff001fedad = t374;
    *(uint8_t*)0x7fff001fedac = t375;
    *(uint8_t*)0x7fff001fedab = t376;
    *(uint8_t*)0x7fff001fedaa = t377;
    *(uint8_t*)0x7fff001feda9 = t378;
    *(uint64_t*)0x7fff001feda8 = v6680;

    // 0x141172451: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t379;
    *(uint8_t*)0x7fff001fedf6 = t380;
    *(uint8_t*)0x7fff001fedf5 = t381;
    *(uint8_t*)0x7fff001fedf4 = t382;
    *(uint8_t*)0x7fff001fedf3 = t383;
    *(uint8_t*)0x7fff001fedf2 = t384;
    *(uint8_t*)0x7fff001fedf1 = t385;
    *(uint64_t*)0x7fff001fedf0 = v6730;

    // 0x141172459: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v6749;

    // 0x141172475: lea edx, [r9 + r14]
    *(bytes<0>*)<sym> = t386;

    // 0x14117247f: and r8d, r12d
    *(bytes<0>*)<sym> = t387;

    // 0x141172482: lea r9d, [rsi + rdx]
    *(bytes<0>*)<sym> = t388;

    // 0x141172489: and r9d, r12d
    *(bytes<0>*)<sym> = t389;

    // 0x1411724a2: add edi, ecx
    *(bytes<0>*)<sym> = t390;

    // 0x1411724aa: cmp r10d, r8d
    *(bytes<0>*)<sym> = t391;

    // 0x1411724b3: and edx, r12d
    *(bytes<0>*)<sym> = t387;

    // 0x1411724b9: cmp edx, r9d
    *(bytes<0>*)<sym> = t392;

    // 0x1411724c3: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411724ca: mov dword ptr [rbp - 0x44], r10d
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x1411724ce: add edi, ebx
    *(bytes<0>*)<sym> = t393;

    // 0x1411724d5: lea r8d, [rdi + rsi]
    *(bytes<0>*)<sym> = t394;

    // 0x1411724d9: add r8d, r13d
    *(bytes<0>*)<sym> = t395;

    // 0x1411724e9: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t396;
    *(uint8_t*)0x7fff001fedbe = t397;
    *(uint8_t*)0x7fff001fedbd = t398;
    *(uint8_t*)0x7fff001fedbc = t399;
    *(uint8_t*)0x7fff001fedbb = t400;
    *(uint8_t*)0x7fff001fedba = t401;
    *(uint8_t*)0x7fff001fedb9 = t402;
    *(uint64_t*)0x7fff001fedb8 = v7000;

    // 0x1411724fe: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v7036;

    // 0x141172508: and r12d, r10d
    *(bytes<0>*)<sym> = t403;

    // 0x14117250b: and edx, r10d
    *(bytes<0>*)<sym> = t404;

    // 0x14117251b: mov dword ptr [rbp - 0xa8], r9d
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x141172532: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t405;
    *(uint8_t*)0x7fff001fed56 = t406;
    *(uint8_t*)0x7fff001fed55 = t407;
    *(uint8_t*)0x7fff001fed54 = t408;
    *(uint8_t*)0x7fff001fed53 = t409;
    *(uint8_t*)0x7fff001fed52 = t410;
    *(uint8_t*)0x7fff001fed51 = t411;
    *(uint64_t*)0x7fff001fed50 = v7103;

    // 0x141172539: add r8d, r9d
    *(bytes<0>*)<sym> = t412;

    // 0x141172544: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t413;
    *(uint8_t*)0x7fff001fed86 = t414;
    *(uint8_t*)0x7fff001fed85 = t415;
    *(uint8_t*)0x7fff001fed84 = t416;
    *(uint8_t*)0x7fff001fed83 = t417;
    *(uint8_t*)0x7fff001fed82 = t418;
    *(uint8_t*)0x7fff001fed81 = t419;
    *(uint64_t*)0x7fff001fed80 = v7132;

    // 0x14117254e: cmp dword ptr [rbp - 0x14], r12d
    *(bytes<0>*)<sym> = t420;

    // 0x141172556: mov dword ptr [rbp - 0x9c], r9d
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = t421;
    *(uint32_t*)0x7fff001fed94 = t422;

    // 0x14117255d: mov dword ptr [rbp - 0x98], ebx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = t423;
    *(uint32_t*)0x7fff001fed98 = t424;

    // 0x141172563: add ecx, ebx
    *(bytes<0>*)<sym> = t425;

    // 0x141172568: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t426;

    // 0x141172572: mov r11d, r14d
    *(bytes<0>*)<sym> = t427;

    // 0x141172575: and r11d, ebx
    *(bytes<0>*)<sym> = t428;

    // 0x141172578: or r11d, r9d
    *(bytes<0>*)<sym> = t429;

    // 0x141172580: and edi, r15d
    *(bytes<0>*)<sym> = t403;

    // 0x141172585: cmp edi, edx
    *(bytes<0>*)<sym> = t430;

    // 0x14117258a: mov dword ptr [rbp - 0x14], ebx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = t431;
    *(uint32_t*)0x7fff001fee1c = t432;

    // 0x14117258d: mov dword ptr [rbp - 0xa0], r13d
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = t433;
    *(uint32_t*)0x7fff001fed90 = t434;

    // 0x141172594: add esi, r13d
    *(bytes<0>*)<sym> = t435;

    // 0x141172599: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t436;

    // 0x1411725a2: mov dword ptr [rbp - 0xa4], edx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = t437;
    *(uint32_t*)0x7fff001fed8c = t438;

    // 0x1411725a8: mov esi, edx
    *(bytes<0>*)<sym> = t438;

    // 0x1411725aa: and esi, r13d
    *(bytes<0>*)<sym> = t439;

    // 0x1411725ad: or esi, ebx
    *(bytes<0>*)<sym> = t440;

    // 0x1411725b1: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411725b7: mov dword ptr [rbp - 0x94], ebx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x1411725c4: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411725e2: add r8d, r11d
    *(bytes<0>*)<sym> = t441;

    // 0x1411725f3: add eax, r8d
    *(bytes<0>*)<sym> = t442;

    // 0x1411725f6: add eax, esi
    *(bytes<0>*)<sym> = t443;

    // 0x141172616: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t444;
    *(uint8_t*)0x7fff001fedbe = t445;
    *(uint8_t*)0x7fff001fedbd = t446;
    *(uint8_t*)0x7fff001fedbc = t447;
    *(uint8_t*)0x7fff001fedbb = t448;
    *(uint8_t*)0x7fff001fedba = t449;
    *(uint8_t*)0x7fff001fedb9 = t450;
    *(uint64_t*)0x7fff001fedb8 = v7482;

    // 0x14117261e: xor eax, ecx
    *(bytes<0>*)<sym> = t451;

    // 0x141172646: and r12d, eax
    *(bytes<0>*)<sym> = t452;

    // 0x141172649: and ebx, eax
    *(bytes<0>*)<sym> = t453;

    // 0x141172651: cmp dword ptr [rbp - 0xa8], r12d
    *(bytes<0>*)<sym> = t454;

    // 0x141172663: mov eax, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t422;

    // 0x14117266c: add r11d, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t455;

    // 0x141172673: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = t456;

    // 0x141172688: and r8d, r13d
    *(bytes<0>*)<sym> = t452;

    // 0x14117268b: cmp r8d, ebx
    *(bytes<0>*)<sym> = t457;

    // 0x141172691: mov ebx, dword ptr [rbp - 0xa4]
    *(bytes<0>*)<sym> = t438;

    // 0x14117269d: mov r9d, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t432;

    // 0x1411726a4: add esi, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t458;

    // 0x1411726aa: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t459;

    // 0x1411726b8: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411726d1: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411726e7: movzx eax, sil
    *(bytes<0>*)<sym> = t460;
    *(bytes<0>*)<sym> = t461;

    // 0x141172734: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7882;

    // 0x141172742: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t462;
    *(uint8_t*)0x7fff001fedf6 = t463;
    *(uint8_t*)0x7fff001fedf5 = t464;
    *(uint8_t*)0x7fff001fedf4 = t465;
    *(uint8_t*)0x7fff001fedf3 = t466;
    *(uint8_t*)0x7fff001fedf2 = t467;
    *(uint8_t*)0x7fff001fedf1 = t468;
    *(uint64_t*)0x7fff001fedf0 = v7922;

    // 0x1411727a3: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t469;
    *(uint8_t*)0x7fff001fede6 = t470;
    *(uint8_t*)0x7fff001fede5 = t471;
    *(uint8_t*)0x7fff001fede4 = t472;
    *(uint8_t*)0x7fff001fede3 = t473;
    *(uint8_t*)0x7fff001fede2 = t474;
    *(uint8_t*)0x7fff001fede1 = t475;
    *(uint64_t*)0x7fff001fede0 = v8030;

    // 0x1411727ae: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t476;
    *(uint8_t*)0x7fff001fedde = t477;
    *(uint8_t*)0x7fff001feddd = t478;
    *(uint8_t*)0x7fff001feddc = t479;
    *(uint8_t*)0x7fff001feddb = t480;
    *(uint8_t*)0x7fff001fedda = t481;
    *(uint8_t*)0x7fff001fedd9 = t482;
    *(uint64_t*)0x7fff001fedd8 = v8052;

    // 0x1411727f6: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411727ff: cmp esi, r11d
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x141172832: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14117283f: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141172852: cmp r12d, r11d
    *(bytes<0>*)<sym> = 0xffe80000;

    // 0x141172868: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8344;

    // 0x141172877: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x3e80000;

    // 0x14117291a: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x58;

    // 0x141172938: mov qword ptr [r11 + rbx], r12
    *(uint8_t*)0x7fff001ff00f = 0x95;
    *(uint8_t*)0x7fff001ff00e = 0x37;
    *(uint8_t*)0x7fff001ff00d = 0x66;
    *(uint8_t*)0x7fff001ff00c = 0x91;
    *(uint8_t*)0x7fff001ff00b = 0xa7;
    *(uint8_t*)0x7fff001ff00a = 0x60;
    *(uint8_t*)0x7fff001ff009 = 0xd9;
    *(uint64_t*)0x7fff001ff008 = v8635;

    // 0x14117294a: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141172958: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t483;
    *(uint8_t*)0x7fff001fee46 = t484;
    *(uint8_t*)0x7fff001fee45 = t485;
    *(uint8_t*)0x7fff001fee44 = t486;
    *(uint8_t*)0x7fff001fee43 = t487;
    *(uint8_t*)0x7fff001fee42 = t488;
    *(uint8_t*)0x7fff001fee41 = t489;
    *(uint64_t*)0x7fff001fee40 = v8686;

    // 0x141172963: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t490;
    *(uint8_t*)0x7fff001fee4e = t491;
    *(uint8_t*)0x7fff001fee4d = t492;
    *(uint8_t*)0x7fff001fee4c = t493;
    *(uint8_t*)0x7fff001fee4b = t494;
    *(uint8_t*)0x7fff001fee4a = t495;
    *(uint8_t*)0x7fff001fee49 = t496;
    *(uint64_t*)0x7fff001fee48 = v8699;

    // 0x14117296c: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t497;
    *(uint8_t*)0x7fff001fee76 = t498;
    *(uint8_t*)0x7fff001fee75 = t499;
    *(uint8_t*)0x7fff001fee74 = t500;
    *(uint8_t*)0x7fff001fee73 = t501;
    *(uint8_t*)0x7fff001fee72 = t502;
    *(uint8_t*)0x7fff001fee71 = t503;
    *(uint64_t*)0x7fff001fee70 = v8712;

    // 0x141172975: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t504;
    *(uint8_t*)0x7fff001feece = t505;
    *(uint8_t*)0x7fff001feecd = t506;
    *(uint8_t*)0x7fff001feecc = t507;
    *(uint8_t*)0x7fff001feecb = t508;
    *(uint8_t*)0x7fff001feeca = t509;
    *(uint8_t*)0x7fff001feec9 = t510;
    *(uint64_t*)0x7fff001feec8 = v8725;

    // 0x14117297d: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t511;
    *(uint8_t*)0x7fff001fef2e = t512;
    *(uint8_t*)0x7fff001fef2d = t513;
    *(uint8_t*)0x7fff001fef2c = t514;
    *(uint8_t*)0x7fff001fef2b = t515;
    *(uint8_t*)0x7fff001fef2a = t516;
    *(uint8_t*)0x7fff001fef29 = t517;
    *(uint64_t*)0x7fff001fef28 = v8499;

    // 0x141172985: mov qword ptr [r12 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t518;
    *(uint8_t*)0x7fff001fef36 = t519;
    *(uint8_t*)0x7fff001fef35 = t520;
    *(uint8_t*)0x7fff001fef34 = t521;
    *(uint8_t*)0x7fff001fef33 = t522;
    *(uint8_t*)0x7fff001fef32 = t523;
    *(uint8_t*)0x7fff001fef31 = t524;
    *(uint64_t*)0x7fff001fef30 = v8571;

    // 0x1411729af: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t525;
    *(uint8_t*)0x7fff001fef3e = t526;
    *(uint8_t*)0x7fff001fef3d = t527;
    *(uint8_t*)0x7fff001fef3c = t528;
    *(uint8_t*)0x7fff001fef3b = t529;
    *(uint8_t*)0x7fff001fef3a = t530;
    *(uint8_t*)0x7fff001fef39 = t531;
    *(uint64_t*)0x7fff001fef38 = v8805;

    // 0x1411729e9: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t532;
    *(uint8_t*)0x7fff001fef96 = t533;
    *(uint8_t*)0x7fff001fef95 = t534;
    *(uint8_t*)0x7fff001fef94 = t535;
    *(uint8_t*)0x7fff001fef93 = t536;
    *(uint8_t*)0x7fff001fef92 = t537;
    *(uint8_t*)0x7fff001fef91 = t538;
    *(uint64_t*)0x7fff001fef90 = v8859;

    // 0x141172a97: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t539;
    *(uint8_t*)0x7fff001fefb6 = t540;
    *(uint8_t*)0x7fff001fefb5 = t541;
    *(uint8_t*)0x7fff001fefb4 = t542;
    *(uint8_t*)0x7fff001fefb3 = t543;
    *(uint8_t*)0x7fff001fefb2 = t544;
    *(uint8_t*)0x7fff001fefb1 = t545;
    *(uint64_t*)0x7fff001fefb0 = v9064;

    // 0x141172b11: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t546;
    *(uint8_t*)0x7fff001fefde = t547;
    *(uint8_t*)0x7fff001fefdd = t548;
    *(uint8_t*)0x7fff001fefdc = t549;
    *(uint8_t*)0x7fff001fefdb = t550;
    *(uint8_t*)0x7fff001fefda = t551;
    *(uint8_t*)0x7fff001fefd9 = t552;
    *(uint64_t*)0x7fff001fefd8 = v9189;

    // 0x1403f1b4b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x1b;
    *(uint64_t*)0x7fff001fee38 = 0x1403f1b50;

    // 0x1403f1b58: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x1b;
    *(uint64_t*)0x7fff001feff8 = 0x1403f1b5c;

    // 0x95376691a760d9e0: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t553;
    *(uint8_t*)0x95376691a760d9e0 = t553;

    // 0x95376691a760d9e2: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t554;
    *(uint8_t*)0x95376691a760d9e0 = t554;

    // 0x95376691a760d9e4: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t555;
    *(uint8_t*)0x95376691a760d9e0 = t555;

    // 0x95376691a760d9e6: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t556;
    *(uint8_t*)0x95376691a760d9e0 = t556;

    // 0x95376691a760d9e8: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t557;
    *(uint8_t*)0x95376691a760d9e0 = t557;

    // 0x95376691a760d9ea: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t558;
    *(uint8_t*)0x95376691a760d9e0 = t558;

    // 0x95376691a760d9ec: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t559;
    *(uint8_t*)0x95376691a760d9e0 = t559;

    // 0x95376691a760d9ee: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t560;
    *(uint8_t*)0x95376691a760d9e0 = t560;

    // 0x95376691a760d9f0: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t561;
    *(uint8_t*)0x95376691a760d9e0 = t561;

    // 0x95376691a760d9f2: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t562;
    *(uint8_t*)0x95376691a760d9e0 = t562;

    // 0x95376691a760d9f4: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t563;
    *(uint8_t*)0x95376691a760d9e0 = t563;

    // 0x95376691a760d9f6: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t564;
    *(uint8_t*)0x95376691a760d9e0 = t564;

    // 0x95376691a760d9f8: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t565;
    *(uint8_t*)0x95376691a760d9e0 = t565;

    // 0x95376691a760d9fa: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t566;
    *(uint8_t*)0x95376691a760d9e0 = t566;

    // 0x95376691a760d9fc: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t567;
    *(uint8_t*)0x95376691a760d9e0 = t567;

    // 0x95376691a760d9fe: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t568;
    *(uint8_t*)0x95376691a760d9e0 = t568;

    // 0x95376691a760da00: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t569;
    *(uint8_t*)0x95376691a760d9e0 = t569;

    // 0x95376691a760da02: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t570;
    *(uint8_t*)0x95376691a760d9e0 = t570;

    // 0x95376691a760da04: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t571;
    *(uint8_t*)0x95376691a760d9e0 = t571;

    // 0x95376691a760da06: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t572;
    *(uint8_t*)0x95376691a760d9e0 = t572;

    // 0x95376691a760da08: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t573;
    *(uint8_t*)0x95376691a760d9e0 = t573;

    // 0x95376691a760da0a: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t574;
    *(uint8_t*)0x95376691a760d9e0 = t574;

    // 0x95376691a760da0c: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t575;
    *(uint8_t*)0x95376691a760d9e0 = t575;

    // 0x95376691a760da0e: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t576;
    *(uint8_t*)0x95376691a760d9e0 = t576;

    // 0x95376691a760da10: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t577;
    *(uint8_t*)0x95376691a760d9e0 = t577;

    // 0x95376691a760da12: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t578;
    *(uint8_t*)0x95376691a760d9e0 = t578;

    // 0x95376691a760da14: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t579;
    *(uint8_t*)0x95376691a760d9e0 = t579;

    // 0x95376691a760da16: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t580;
    *(uint8_t*)0x95376691a760d9e0 = t580;

    // 0x95376691a760da18: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t581;
    *(uint8_t*)0x95376691a760d9e0 = t581;

    // 0x95376691a760da1a: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t582;
    *(uint8_t*)0x95376691a760d9e0 = t582;

    // 0x95376691a760da1c: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t583;
    *(uint8_t*)0x95376691a760d9e0 = t583;

    // 0x95376691a760da1e: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t584;
    *(uint8_t*)0x95376691a760d9e0 = t584;

    // 0x95376691a760da20: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t585;
    *(uint8_t*)0x95376691a760d9e0 = t585;

    // 0x95376691a760da22: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t586;
    *(uint8_t*)0x95376691a760d9e0 = t586;

    // 0x95376691a760da24: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t587;
    *(uint8_t*)0x95376691a760d9e0 = t587;

    // 0x95376691a760da26: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t588;
    *(uint8_t*)0x95376691a760d9e0 = t588;

    // 0x95376691a760da28: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t589;
    *(uint8_t*)0x95376691a760d9e0 = t589;

    // 0x95376691a760da2a: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t590;
    *(uint8_t*)0x95376691a760d9e0 = t590;

    // 0x95376691a760da2c: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t591;
    *(uint8_t*)0x95376691a760d9e0 = t591;

    // 0x95376691a760da2e: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t592;
    *(uint8_t*)0x95376691a760d9e0 = t592;

    // 0x95376691a760da30: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t593;
    *(uint8_t*)0x95376691a760d9e0 = t593;

    // 0x95376691a760da32: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t594;
    *(uint8_t*)0x95376691a760d9e0 = t594;

    // 0x95376691a760da34: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = t595;
    *(uint8_t*)0x95376691a760d9e0 = t595;
```
