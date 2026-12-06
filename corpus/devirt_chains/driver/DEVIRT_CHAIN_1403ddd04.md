# Devirtualized pseudocode — chain driver_1403ddd04

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ddd04` |
| seed | `0xac02a83519968c0f` |
| insns_emulated | `3946` |
| expected_insns | `1325` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc255d063594a0a30` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1242 |
| raw mem_writes | 6578 |
| stmts after lifting | 2840 |
| constant-only writes before fold | 1519 |
| constant-only writes after fold  | 1519 |
| byte-stores coalesced | 151 |
| stmts killed by DCE | 885 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x590a58b1401dbed
   rdx = 0xc255d0635949f668
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xc255d063594a0a32
```

## CSE common sub-expressions

```
    t1 = (v2833 * v2831)
    t2 = zext<?>(v2852)
    t3 = zext<?>(v2855)
    t4 = zext<?>(v2865)
    t5 = zext<?>(v2868)
    t6 = (v2876 >> 0x1d)
    t7 = zext<?>(v2887)
    t8 = zext<?>(v2890)
    t9 = concat(0x0, ((v2909 == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v2917)
   t11 = zext<?>(v2920)
   t12 = (v2929 << 0x1d)
   t13 = (v2869 | v2931)
   t14 = (v2945 >> 0x3a)
   t15 = zext<?>(v2967)
   t16 = concat(extract<63:8>(v2403), ((v2975 == 0) ? 0x1 : 0x0))
   t17 = concat(extract<63:8>(v2918), ((v2984 == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, (((v2909 == 1) ? 0x1 : 0x0) & ((v2984 == 1) ? 0x1 : 0x0)))
   t19 = concat(0x0, ((((v2909 == 1) ? 0x1 : 0x0) & ((v2984 == 1) ? 0x1 : 0x0)) | ((v2975 == 0) ? 0x1 : 0x0)))
   t20 = concat(0x0, (((((v2909 == 1) ? 0x1 : 0x0) & ((v2984 == 1) ? 0x1 : 0x0)) | ((v2975 == 0) ? 0x1 : 0x0)) + extract<7:0>(v2960)))
   t21 = concat(0x0, ((((((v2909 == 1) ? 0x1 : 0x0) & ((v2984 == 1) ? 0x1 : 0x0)) | ((v2975 == 0) ? 0x1 : 0x0)) + extract<7:0>(v2960)) - 0x1))
   t22 = zext<?>(v3018)
   t23 = (v3019 << 0x3a)
   t24 = (v2938 & v3028)
   t25 = (v3030 | v3021)
   t26 = (v3129 - v3037)
   t27 = (v3166 + v2831)
   t28 = (v3184 - v3037)
   t29 = (v3192 - v3141)
   t30 = (v3208 + v3200)
   t31 = (v3229 - v3222)
   t32 = (v3250 + v3242)
   t33 = zext<?>(v3308)
   t34 = zext<?>(v3313)
   t35 = zext<?>(v3329)
   t36 = (v3330 << 0x1d)
   t37 = (v3314 | v3340)
   t38 = zext<?>(v3354)
   t39 = (v3141 + v3037)
   t40 = concat(extract<63:8>(v2960), (extract<7:0>(v2960) + zext<?>(v3364)))
   t41 = zext<?>(v3392)
   t42 = (v3393 << 0x3a)
   t43 = (v3347 & v3402)
   t44 = (v3404 | v3395)
   t45 = (v3431 - v3411)
   t46 = (v5259 - v5261)
   t47 = (v5263 + v4805)
   t48 = (v5271 - v5252)
   t49 = (v5354 + v5263)
   t50 = (v5370 + v5363)
   t51 = (v5378 - v5252)
   t52 = (v5417 - v5402)
   t53 = (v5433 + v5425)
   t54 = (v5263 + v5443)
   t55 = (v5445 - v5252)
   t56 = (v5461 - v5402)
   t57 = (v5415 + v5261)
   t58 = (v5477 + v5402)
   t59 = (v5469 - v5495)
   t60 = (v5485 + v5495)
   t61 = (v6227 ^ v6223)
   t62 = (v6229 * v6223)
   t63 = (v6240 >> 0x3c)
   t64 = (v6249 >> 0x20)
   t65 = (v6251 >> (zext<64>(extract<7:0>(v6242)) & 0x3f))
   t66 = (v6258 ^ v6236)
   t67 = (v6285 * v6223)
   t68 = (v6298 ^ v6296)
   t69 = (v6302 * v6296)
   t70 = (v6313 >> 0x3c)
   t71 = (v6322 >> 0x20)
   t72 = (v6324 >> (zext<64>(extract<7:0>(v6315)) & 0x3f))
   t73 = (v6331 ^ v6309)
   t74 = (v6338 * v6296)
   t75 = (v6292 ^ v6345)
   t76 = (v6396 ^ v6389)
   t77 = (v6225 ^ v6409)
   t78 = (v6411 * v6409)
   t79 = (v6422 >> 0x3c)
   t80 = (v6431 >> 0x20)
   t81 = (v6433 >> (zext<64>(extract<7:0>(v6424)) & 0x3f))
   t82 = (v6440 ^ v6418)
   t83 = (v6447 * v6409)
   t84 = (v6454 ^ v6345)
   t85 = (v6465 ^ v6458)
   t86 = (v6467 | v6398)
   t87 = concat(0x0, ((v6483 == 1) ? 0x1 : 0x0))
   t88 = (v6489 ^ v6487)
   t89 = (v6491 * v6487)
   t90 = (v6502 >> 0x3c)
   t91 = (v6511 >> 0x20)
   t92 = (v6513 >> (zext<64>(extract<7:0>(v6504)) & 0x3f))
   t93 = concat(0x0, (((v6483 == 1) ? 0x1 : 0x0) & 0x1))
   t94 = (v6520 ^ v6498)
   t95 = (v6534 * v6487)
   t96 = (v6541 ^ v6345)
   t97 = concat(0x0, ((v6567 == 1) ? 0x1 : 0x0))
   t98 = (v6583 ^ v6581)
   t99 = (v6585 * v6581)
  t100 = (v6596 >> 0x3c)
  t101 = (v6605 >> 0x20)
  t102 = (v6607 >> (zext<64>(extract<7:0>(v6598)) & 0x3f))
  t103 = zext<?>(v6622)
  t104 = zext<?>(v6625)
  t105 = (v6614 ^ v6592)
  t106 = (v6644 * v6581)
  t107 = (v6651 ^ v6345)
  t108 = (v6681 - v6673)
  t109 = (v6691 + v6683)
  t110 = (v6693 * v6626)
  t111 = (v6701 + v6673)
  t112 = (v6837 - v6705)
  t113 = (v7141 - v6705)
  t114 = (v7148 - v6860)
  t115 = (v7164 + v7156)
  t116 = (v7178 ^ v7174)
  t117 = (v7180 * v7174)
  t118 = (v7191 >> 0x3c)
  t119 = (v7200 >> 0x20)
  t120 = (v7202 >> (zext<64>(extract<7:0>(v7193)) & 0x3f))
  t121 = (v7218 ^ v7216)
  t122 = (v7222 * v7216)
  t123 = (v7233 >> 0x3c)
  t124 = (v7242 >> 0x20)
  t125 = (v7244 >> (zext<64>(extract<7:0>(v7235)) & 0x3f))
  t126 = (v7209 ^ v7187)
  t127 = (v7258 * v7174)
  t128 = (v7251 ^ v7229)
  t129 = (v7269 * v7216)
  t130 = (v7315 + v6705)
  t131 = (v7325 - v7317)
  t132 = (v7265 ^ v7276)
  t133 = concat(0x0, ((v7374 == 1) ? 0x1 : 0x0))
  t134 = (v7393 ^ v7391)
  t135 = (v7395 * v7391)
  t136 = (v7406 >> 0x3c)
  t137 = (v7415 >> 0x20)
  t138 = (v7417 >> (zext<64>(extract<7:0>(v7408)) & 0x3f))
  t139 = (v7424 ^ v7402)
  t140 = (v7431 * v7391)
  t141 = (v7438 ^ v7276)
  t142 = concat(extract<63:8>(v7442), ((v7457 == 1) ? 0x1 : 0x0))
  t143 = (v7467 ^ v7465)
  t144 = (v7469 * v7465)
  t145 = (v7480 >> 0x3c)
  t146 = (v7489 >> 0x20)
  t147 = (v7491 >> (zext<64>(extract<7:0>(v7482)) & 0x3f))
  t148 = (v7498 ^ v7476)
  t149 = (v7505 * v7465)
  t150 = zext<?>(v7516)
  t151 = concat(extract<63:8>(v7517), (((v7374 == 1) ? 0x1 : 0x0) & ((v7457 == 1) ? 0x1 : 0x0)))
  t152 = concat(extract<63:8>(v7517), 0x0)
  t153 = (v7512 ^ v7276)
  t154 = concat(0x0, ((v7555 == 1) ? 0x1 : 0x0))
  t155 = (v7561 ^ v7559)
  t156 = (v7563 * v7559)
  t157 = (v7574 >> 0x3c)
  t158 = (v7583 >> 0x20)
  t159 = (v7585 >> (zext<64>(extract<7:0>(v7576)) & 0x3f))
  t160 = (v7592 ^ v7570)
  t161 = (v7616 * v7559)
  t162 = (v7623 ^ v7276)
  t163 = (v7645 - v6705)
  t164 = (v7647 - v6860)
  t165 = (v7679 + v7671)
  t166 = (v7317 + v4019)
  t167 = (v7705 + v7697)
  t168 = (v7790 * v7792)
  t169 = (v7792 - v7783)
  t170 = (v7814 | v6626)
  t171 = (v7794 - v7823)
  t172 = (v7831 * v7816)
  t173 = (v7798 - v7854)
  t174 = (v7870 - v7823)
  t175 = (v7872 - v7839)
  t176 = (v7839 + v7823)
  t177 = (v7862 - v7900)
  t178 = (v7880 - v7900)
  t179 = (v7888 + v7900)
  t180 = (v7997 * v7999)
  t181 = (v8029 * v7816)
  t182 = (v8037 - v8053)
  t183 = (v8100 + v8057)
  t184 = concat(extract<63:8>(v8057), ((v6567 == 0) ? 0x1 : 0x0))
  t185 = concat(extract<63:8>(v8057), (((v6567 == 0) ? 0x1 : 0x0) | ((v6403 == 0) ? 0x1 : 0x0)))
  t186 = concat(extract<63:8>(v8104), 0x0)
  t187 = concat(extract<63:8>(v8053), ((v6472 == 0) ? 0x1 : 0x0))
  t188 = concat(extract<63:8>(v8057), ((((v6567 == 0) ? 0x1 : 0x0) | ((v6403 == 0) ? 0x1 : 0x0)) | ((v6472 == 0) ? 0x1 : 0x0)))
  t189 = concat(extract<63:8>(v8053), 0xfc)
  t190 = concat(extract<63:8>(v8053), (0xfc & ((((v6567 == 0) ? 0x1 : 0x0) | ((v6403 == 0) ? 0x1 : 0x0)) | ((v6472 == 0) ? 0x1 : 0x0))))
  t191 = zext<?>(v8166)
  t192 = zext<?>(v8202)
  t193 = (v8205 | v8203)
  t194 = (v8207 * v8173)
  t195 = (v8229 ^ v3229)
  t196 = (v8244 - v8171)
  t197 = (v8246 - v8214)
  t198 = (v8266 + v8171)
  t199 = (v8293 - v8295)
  t200 = (v8305 | v8203)
  t201 = (v8297 * v8307)
  t202 = (v8314 + v8295)
  t203 = (v8337 - v8339)
  t204 = (v8341 * v8307)
  t205 = (v8349 + v8339)
  t206 = (v8374 * v8307)
  t207 = (v8378 + v3580)
  t208 = concat(0x0, (((v7555 == 1) ? 0x1 : 0x0) & ((v7457 == 1) ? 0x1 : 0x0)))
  t209 = (v8203 | v8490)
  t210 = (v8522 * v8407)
  t211 = extract<127:64>((zext<?>(v8522) * 0x2ebf8c4c07015b1e))
  t212 = (v8419 * v8515)
  t213 = (v8525 + v8529)
  t214 = (v8524 + v8403)
  t215 = (v8533 + zext<?>(v8543))
  t216 = (v8638 * v8640)
  t217 = (v8640 - v8631)
  t218 = (v8642 - v8631)
  t219 = (v8678 * v8694)
  t220 = (v8670 + v8696)
  t221 = (v8686 - v8696)
  t222 = (v8716 + v8700)
  t223 = zext<?>(v8778)
  t224 = (v8783 - v8741)
  t225 = (v8791 + v8760)
  t226 = (v8799 * v8694)
  t227 = (v8762 - v8807)
  t228 = (v8831 + v8807)
  t229 = (v8847 + v8839)
  t230 = (v8849 + v8827)
  t231 = (v8876 - v8878)
  t232 = (v8880 * v8307)
  t233 = (v8888 + v8878)
  t234 = (v8911 - v8913)
  t235 = (v8915 * v8307)
  t236 = (v8923 + v8913)
  t237 = (v8946 * v2831)
  t238 = (v8948 * v8307)
  t239 = (v8952 + v2878)
  t240 = (v8975 - v8977)
  t241 = (v8979 * v8307)
  t242 = (v8987 + v8977)
  t243 = (v9010 - v9012)
  t244 = (v9014 * v8307)
  t245 = (v9022 + v9012)
  t246 = (v9059 - v8913)
  t247 = (v9069 * v9061)
  t248 = (v8913 + v9076)
  t249 = -(v9080)
  t250 = (v9076 + v9108)
  t251 = (v9061 - v9112)
  t252 = (v8237 - v9080)
  t253 = (v9132 - v9108)
  t254 = (v9108 + v9080)
  t255 = (v9092 * v8694)
  t256 = (v9201 + v9199)
  t257 = (v9203 - v9195)
  t258 = (v9221 + v9219)
  t259 = (v9231 + v9195)
  t260 = (v9297 * v8694)
  t261 = (v9307 + v9315)
  t262 = (v9338 + v6655)
  t263 = (v9340 * v6626)
  t264 = (v9364 + v9348)
  t265 = (v9393 * v8694)
  t266 = -(v9401)
  t267 = (v9413 + v9405)
  t268 = (v9405 - v9423)
  t269 = (v9435 + v9427)
  t270 = (v9457 + v9449)
  t271 = (v9471 + v9401)
  t272 = (v9479 + v9423)
  t273 = (v9511 + v9503)
  t274 = (v9513 + v7741)
  t275 = zext<?>(v9585)
  t276 = (v9672 * v9670)
  t277 = (v9678 >> 0x20)
  t278 = (v9687 >> 0x3c)
  t279 = (v9680 >> (zext<64>(extract<7:0>(v9689)) & 0x3f))
  t280 = (v9696 ^ v9674)
  t281 = (v9703 * v9670)
  t282 = (v9710 ^ v9614)
  t283 = concat(extract<63:8>(v9608), 0x0)
  t284 = (v9725 * v9714)
  t285 = (v9731 ^ v9614)
  t286 = (v9733 ^ v9727)
  t287 = (v9747 * v9714)
  t288 = (v9753 - v9749)
  t289 = extract<63:56>(v2048)
  t290 = extract<55:48>(v2048)
  t291 = extract<47:40>(v2048)
  t292 = extract<39:32>(v2048)
  t293 = extract<31:24>(v2048)
  t294 = extract<23:16>(v2048)
  t295 = extract<15:8>(v2048)
  t296 = extract<63:56>(v2050)
  t297 = extract<55:48>(v2050)
  t298 = extract<47:40>(v2050)
  t299 = extract<39:32>(v2050)
  t300 = extract<31:24>(v2050)
  t301 = extract<23:16>(v2050)
  t302 = extract<15:8>(v2050)
  t303 = extract<63:56>(v2054)
  t304 = extract<55:48>(v2054)
  t305 = extract<47:40>(v2054)
  t306 = extract<39:32>(v2054)
  t307 = extract<31:24>(v2054)
  t308 = extract<23:16>(v2054)
  t309 = extract<15:8>(v2054)
  t310 = extract<63:56>(v2058)
  t311 = extract<55:48>(v2058)
  t312 = extract<47:40>(v2058)
  t313 = extract<39:32>(v2058)
  t314 = extract<31:24>(v2058)
  t315 = extract<23:16>(v2058)
  t316 = extract<15:8>(v2058)
  t317 = extract<63:56>(v2056)
  t318 = extract<55:48>(v2056)
  t319 = extract<47:40>(v2056)
  t320 = extract<39:32>(v2056)
  t321 = extract<31:24>(v2056)
  t322 = extract<23:16>(v2056)
  t323 = extract<15:8>(v2056)
  t324 = extract<63:56>(v2051)
  t325 = extract<55:48>(v2051)
  t326 = extract<47:40>(v2051)
  t327 = extract<39:32>(v2051)
  t328 = extract<31:24>(v2051)
  t329 = extract<23:16>(v2051)
  t330 = extract<15:8>(v2051)
  t331 = extract<63:56>(v2053)
  t332 = extract<55:48>(v2053)
  t333 = extract<47:40>(v2053)
  t334 = extract<39:32>(v2053)
  t335 = extract<31:24>(v2053)
  t336 = extract<23:16>(v2053)
  t337 = extract<15:8>(v2053)
  t338 = extract<63:56>(v2055)
  t339 = extract<55:48>(v2055)
  t340 = extract<47:40>(v2055)
  t341 = extract<39:32>(v2055)
  t342 = extract<31:24>(v2055)
  t343 = extract<23:16>(v2055)
  t344 = extract<15:8>(v2055)
  t345 = extract<63:56>(v2057)
  t346 = extract<55:48>(v2057)
  t347 = extract<47:40>(v2057)
  t348 = extract<39:32>(v2057)
  t349 = extract<31:24>(v2057)
  t350 = extract<23:16>(v2057)
  t351 = extract<15:8>(v2057)
  t352 = extract<63:56>(v2403)
  t353 = extract<55:48>(v2403)
  t354 = extract<47:40>(v2403)
  t355 = extract<39:32>(v2403)
  t356 = extract<31:24>(v2403)
  t357 = extract<23:16>(v2403)
  t358 = extract<15:8>(v2403)
  t359 = extract<63:56>(v2059)
  t360 = extract<55:48>(v2059)
  t361 = extract<47:40>(v2059)
  t362 = extract<39:32>(v2059)
  t363 = extract<31:24>(v2059)
  t364 = extract<23:16>(v2059)
  t365 = extract<15:8>(v2059)
  t366 = extract<63:56>(v2049)
  t367 = extract<55:48>(v2049)
  t368 = extract<47:40>(v2049)
  t369 = extract<39:32>(v2049)
  t370 = extract<31:24>(v2049)
  t371 = extract<23:16>(v2049)
  t372 = extract<15:8>(v2049)
  t373 = extract<63:56>(v2831)
  t374 = extract<55:48>(v2831)
  t375 = extract<47:40>(v2831)
  t376 = extract<39:32>(v2831)
  t377 = extract<31:24>(v2831)
  t378 = extract<23:16>(v2831)
  t379 = extract<15:8>(v2831)
  t380 = extract<31:0>(v2835)
  t381 = (v2852 & 0x1fffffff)
  t382 = extract<31:0>((v2835 + v2863))
  t383 = (v2865 & 0x1fffffff)
  t384 = extract<31:0>(v2880)
  t385 = (v2887 & 0x1fffffff)
  t386 = (v2868 - 0x1fffffd8)
  t387 = extract<31:0>((v2915 + v2880))
  t388 = (0x1fffffff + v2917)
  t389 = extract<63:56>(v2878)
  t390 = extract<55:48>(v2878)
  t391 = extract<47:40>(v2878)
  t392 = extract<39:32>(v2878)
  t393 = extract<31:24>(v2878)
  t394 = extract<23:16>(v2878)
  t395 = extract<15:8>(v2878)
  t396 = ~(v2920)
  t397 = (v2967 & 0x1fffffff)
  t398 = (v2917 & 0x1fffffff)
  t399 = ((((((v2909 == 1) ? 0x1 : 0x0) & ((v2984 == 1) ? 0x1 : 0x0)) | ((v2975 == 0) ? 0x1 : 0x0)) + extract<7:0>(v2960)) - 0x1)
  t400 = zext<?>(v3017)
  t401 = extract<63:56>(v3229)
  t402 = extract<55:48>(v3229)
  t403 = extract<47:40>(v3229)
  t404 = extract<39:32>(v3229)
  t405 = extract<31:24>(v3229)
  t406 = extract<23:16>(v3229)
  t407 = extract<15:8>(v3229)
  t408 = extract<31:0>((0xf0 + v2947))
  t409 = (v3308 & 0x1fffffff)
  t410 = (v3313 - v2855)
  t411 = (extract<31:0>(v2880) + zext<?>(v3323))
  t412 = (v3329 & 0x1fffffff)
  t413 = (v3354 - v2890)
  t414 = extract<63:56>(v3370)
  t415 = extract<55:48>(v3370)
  t416 = extract<47:40>(v3370)
  t417 = extract<39:32>(v3370)
  t418 = extract<31:24>(v3370)
  t419 = extract<23:16>(v3370)
  t420 = extract<15:8>(v3370)
  t421 = (extract<7:0>(v2960) + zext<?>(v3364))
  t422 = zext<?>(v3391)
  t423 = extract<63:56>(v3411)
  t424 = extract<55:48>(v3411)
  t425 = extract<47:40>(v3411)
  t426 = extract<39:32>(v3411)
  t427 = extract<31:24>(v3411)
  t428 = extract<23:16>(v3411)
  t429 = extract<15:8>(v3411)
  t430 = extract<63:56>(v3441)
  t431 = extract<55:48>(v3441)
  t432 = extract<47:40>(v3441)
  t433 = extract<39:32>(v3441)
  t434 = extract<31:24>(v3441)
  t435 = extract<23:16>(v3441)
  t436 = extract<15:8>(v3441)
  t437 = extract<63:56>(v4032)
  t438 = extract<55:48>(v4032)
  t439 = extract<47:40>(v4032)
  t440 = extract<39:32>(v4032)
  t441 = extract<31:24>(v4032)
  t442 = extract<23:16>(v4032)
  t443 = extract<15:8>(v4032)
  t444 = extract<63:56>(v4045)
  t445 = extract<55:48>(v4045)
  t446 = extract<47:40>(v4045)
  t447 = extract<39:32>(v4045)
  t448 = extract<31:24>(v4045)
  t449 = extract<23:16>(v4045)
  t450 = extract<15:8>(v4045)
  t451 = extract<63:56>(v4071)
  t452 = extract<55:48>(v4071)
  t453 = extract<47:40>(v4071)
  t454 = extract<39:32>(v4071)
  t455 = extract<31:24>(v4071)
  t456 = extract<23:16>(v4071)
  t457 = extract<15:8>(v4071)
  t458 = extract<63:56>(v4084)
  t459 = extract<55:48>(v4084)
  t460 = extract<47:40>(v4084)
  t461 = extract<39:32>(v4084)
  t462 = extract<31:24>(v4084)
  t463 = extract<23:16>(v4084)
  t464 = extract<15:8>(v4084)
  t465 = extract<63:56>(v4136)
  t466 = extract<55:48>(v4136)
  t467 = extract<47:40>(v4136)
  t468 = extract<39:32>(v4136)
  t469 = extract<31:24>(v4136)
  t470 = extract<23:16>(v4136)
  t471 = extract<15:8>(v4136)
  t472 = extract<63:56>(v4162)
  t473 = extract<55:48>(v4162)
  t474 = extract<47:40>(v4162)
  t475 = extract<39:32>(v4162)
  t476 = extract<31:24>(v4162)
  t477 = extract<23:16>(v4162)
  t478 = extract<15:8>(v4162)
  t479 = extract<63:56>(v4175)
  t480 = extract<55:48>(v4175)
  t481 = extract<47:40>(v4175)
  t482 = extract<39:32>(v4175)
  t483 = extract<31:24>(v4175)
  t484 = extract<23:16>(v4175)
  t485 = extract<15:8>(v4175)
  t486 = extract<63:56>(v4188)
  t487 = extract<55:48>(v4188)
  t488 = extract<47:40>(v4188)
  t489 = extract<39:32>(v4188)
  t490 = extract<31:24>(v4188)
  t491 = extract<23:16>(v4188)
  t492 = extract<15:8>(v4188)
  t493 = extract<63:56>(v4201)
  t494 = extract<55:48>(v4201)
  t495 = extract<47:40>(v4201)
  t496 = extract<39:32>(v4201)
  t497 = extract<31:24>(v4201)
  t498 = extract<23:16>(v4201)
  t499 = extract<15:8>(v4201)
  t500 = ((v6472 == 0) ? 0x1 : 0x0)
  t501 = (v6545 - v6552)
  t502 = ((v6567 == 0) ? 0x1 : 0x0)
  t503 = (((v6483 == 1) ? 0x1 : 0x0) & 0x1)
  t504 = zext<?>(v6621)
  t505 = (extract<31:0>(v6575) & v6622)
  t506 = extract<63:56>(v6626)
  t507 = extract<55:48>(v6626)
  t508 = extract<47:40>(v6626)
  t509 = extract<39:32>(v6626)
  t510 = extract<31:24>(v6625)
  t511 = extract<23:16>(v6625)
  t512 = extract<15:8>(v6625)
  t513 = extract<63:56>(v6655)
  t514 = extract<55:48>(v6655)
  t515 = extract<47:40>(v6655)
  t516 = extract<39:32>(v6655)
  t517 = extract<31:24>(v6655)
  t518 = extract<23:16>(v6655)
  t519 = extract<15:8>(v6655)
  t520 = (v7352 - v7359)
  t521 = (v7442 - v7449)
  t522 = ((v7457 == 1) ? 0x1 : 0x0)
  t523 = extract<31:0>(v7378)
  t524 = (v7533 - v7540)
  t525 = extract<63:56>(v7627)
  t526 = extract<55:48>(v7627)
  t527 = extract<47:40>(v7627)
  t528 = extract<39:32>(v7627)
  t529 = extract<31:24>(v7627)
  t530 = extract<23:16>(v7627)
  t531 = extract<15:8>(v7627)
  t532 = extract<63:56>(v7741)
  t533 = extract<55:48>(v7741)
  t534 = extract<47:40>(v7741)
  t535 = extract<39:32>(v7741)
  t536 = extract<31:24>(v7741)
  t537 = extract<23:16>(v7741)
  t538 = extract<15:8>(v7741)
  t539 = extract<63:56>(v7816)
  t540 = extract<55:48>(v7816)
  t541 = extract<47:40>(v7816)
  t542 = extract<39:32>(v7816)
  t543 = extract<31:24>(v7816)
  t544 = extract<23:16>(v7816)
  t545 = extract<15:8>(v7816)
  t546 = extract<63:56>(v7749)
  t547 = extract<55:48>(v7749)
  t548 = extract<47:40>(v7749)
  t549 = extract<39:32>(v7749)
  t550 = extract<31:24>(v7749)
  t551 = extract<23:16>(v7749)
  t552 = extract<15:8>(v7749)
  t553 = extract<63:56>(v7963)
  t554 = extract<55:48>(v7963)
  t555 = extract<47:40>(v7963)
  t556 = extract<39:32>(v7963)
  t557 = extract<31:24>(v7963)
  t558 = extract<23:16>(v7963)
  t559 = extract<15:8>(v7963)
  t560 = extract<63:56>(v8104)
  t561 = extract<55:48>(v8104)
  t562 = extract<47:40>(v8104)
  t563 = extract<39:32>(v8104)
  t564 = extract<31:24>(v8104)
  t565 = extract<23:16>(v8104)
  t566 = extract<15:8>(v8104)
  t567 = extract<31:0>(v8159)
  t568 = (0xfc & ((((v6567 == 0) ? 0x1 : 0x0) | ((v6403 == 0) ? 0x1 : 0x0)) | ((v6472 == 0) ? 0x1 : 0x0)))
  t569 = zext<?>(v8201)
  t570 = extract<63:56>(v8274)
  t571 = extract<55:48>(v8274)
  t572 = extract<47:40>(v8274)
  t573 = extract<39:32>(v8274)
  t574 = extract<31:24>(v8274)
  t575 = extract<23:16>(v8274)
  t576 = extract<15:8>(v8274)
  t577 = extract<63:56>(v8318)
  t578 = extract<55:48>(v8318)
  t579 = extract<47:40>(v8318)
  t580 = extract<39:32>(v8318)
  t581 = extract<31:24>(v8318)
  t582 = extract<23:16>(v8318)
  t583 = extract<15:8>(v8318)
  t584 = extract<63:56>(v8353)
  t585 = extract<55:48>(v8353)
  t586 = extract<47:40>(v8353)
  t587 = extract<39:32>(v8353)
  t588 = extract<31:24>(v8353)
  t589 = extract<23:16>(v8353)
  t590 = extract<15:8>(v8353)
  t591 = extract<63:56>(v8382)
  t592 = extract<55:48>(v8382)
  t593 = extract<47:40>(v8382)
  t594 = extract<39:32>(v8382)
  t595 = extract<31:24>(v8382)
  t596 = extract<23:16>(v8382)
  t597 = extract<15:8>(v8382)
  t598 = extract<63:56>(v8541)
  t599 = extract<55:48>(v8541)
  t600 = extract<47:40>(v8541)
  t601 = extract<39:32>(v8541)
  t602 = extract<31:24>(v8541)
  t603 = extract<23:16>(v8541)
  t604 = extract<15:8>(v8541)
  t605 = extract<63:56>(v8549)
  t606 = extract<55:48>(v8549)
  t607 = extract<47:40>(v8549)
  t608 = extract<39:32>(v8549)
  t609 = extract<31:24>(v8549)
  t610 = extract<23:16>(v8549)
  t611 = extract<15:8>(v8549)
  t612 = extract<63:56>(v8720)
  t613 = extract<55:48>(v8720)
  t614 = extract<47:40>(v8720)
  t615 = extract<39:32>(v8720)
  t616 = extract<31:24>(v8720)
  t617 = extract<23:16>(v8720)
  t618 = extract<15:8>(v8720)
  t619 = (extract<31:0>(v8776) * 0x2d1fac81)
  t620 = extract<63:56>(v8857)
  t621 = extract<55:48>(v8857)
  t622 = extract<47:40>(v8857)
  t623 = extract<39:32>(v8857)
  t624 = extract<31:24>(v8857)
  t625 = extract<23:16>(v8857)
  t626 = extract<15:8>(v8857)
  t627 = extract<63:56>(v8892)
  t628 = extract<55:48>(v8892)
  t629 = extract<47:40>(v8892)
  t630 = extract<39:32>(v8892)
  t631 = extract<31:24>(v8892)
  t632 = extract<23:16>(v8892)
  t633 = extract<15:8>(v8892)
  t634 = extract<63:56>(v8927)
  t635 = extract<55:48>(v8927)
  t636 = extract<47:40>(v8927)
  t637 = extract<39:32>(v8927)
  t638 = extract<31:24>(v8927)
  t639 = extract<23:16>(v8927)
  t640 = extract<15:8>(v8927)
  t641 = extract<63:56>(v8956)
  t642 = extract<55:48>(v8956)
  t643 = extract<47:40>(v8956)
  t644 = extract<39:32>(v8956)
  t645 = extract<31:24>(v8956)
  t646 = extract<23:16>(v8956)
  t647 = extract<15:8>(v8956)
  t648 = extract<63:56>(v8991)
  t649 = extract<55:48>(v8991)
  t650 = extract<47:40>(v8991)
  t651 = extract<39:32>(v8991)
  t652 = extract<31:24>(v8991)
  t653 = extract<23:16>(v8991)
  t654 = extract<15:8>(v8991)
  t655 = extract<63:56>(v9026)
  t656 = extract<55:48>(v9026)
  t657 = extract<47:40>(v9026)
  t658 = extract<39:32>(v9026)
  t659 = extract<31:24>(v9026)
  t660 = extract<23:16>(v9026)
  t661 = extract<15:8>(v9026)
  t662 = extract<63:56>(v9176)
  t663 = extract<55:48>(v9176)
  t664 = extract<47:40>(v9176)
  t665 = extract<39:32>(v9176)
  t666 = extract<31:24>(v9176)
  t667 = extract<23:16>(v9176)
  t668 = extract<15:8>(v9176)
  t669 = extract<63:56>(v9247)
  t670 = extract<55:48>(v9247)
  t671 = extract<47:40>(v9247)
  t672 = extract<39:32>(v9247)
  t673 = extract<31:24>(v9247)
  t674 = extract<23:16>(v9247)
  t675 = extract<15:8>(v9247)
  t676 = extract<63:56>(v9319)
  t677 = extract<55:48>(v9319)
  t678 = extract<47:40>(v9319)
  t679 = extract<39:32>(v9319)
  t680 = extract<31:24>(v9319)
  t681 = extract<23:16>(v9319)
  t682 = extract<15:8>(v9319)
  t683 = extract<63:56>(v9372)
  t684 = extract<55:48>(v9372)
  t685 = extract<47:40>(v9372)
  t686 = extract<39:32>(v9372)
  t687 = extract<31:24>(v9372)
  t688 = extract<23:16>(v9372)
  t689 = extract<15:8>(v9372)
  t690 = concat(v8569, v8570, v8571, v8572, v8573, v8574, v8575, v8576, v8558, v8559, v8560, v8561, v8562, v8563, v8564, v8565)
  t691 = extract<63:56>(v9577)
  t692 = extract<55:48>(v9577)
  t693 = extract<47:40>(v9577)
  t694 = extract<39:32>(v9577)
  t695 = extract<31:24>(v9577)
  t696 = extract<23:16>(v9577)
  t697 = extract<15:8>(v9577)
  t698 = extract<63:56>(v9608)
  t699 = extract<55:48>(v9608)
  t700 = extract<47:40>(v9608)
  t701 = extract<39:32>(v9608)
  t702 = extract<31:24>(v9608)
  t703 = extract<23:16>(v9608)
  t704 = extract<15:8>(v9608)
  t705 = extract<7:0>(v9749)
  t706 = (0x2 * extract<7:0>(v9749))
  t707 = (0x3 * extract<7:0>(v9749))
  t708 = (0x4 * extract<7:0>(v9749))
  t709 = (0x5 * extract<7:0>(v9749))
  t710 = (0x6 * extract<7:0>(v9749))
  t711 = (0x7 * extract<7:0>(v9749))
  t712 = (0x8 * extract<7:0>(v9749))
  t713 = (0x9 * extract<7:0>(v9749))
  t714 = (0xa * extract<7:0>(v9749))
  t715 = (0xb * extract<7:0>(v9749))
  t716 = (0xc * extract<7:0>(v9749))
  t717 = (0xd * extract<7:0>(v9749))
  t718 = (0xe * extract<7:0>(v9749))
  t719 = (0xf * extract<7:0>(v9749))
  t720 = (0x10 * extract<7:0>(v9749))
  t721 = (0x11 * extract<7:0>(v9749))
  t722 = (0x12 * extract<7:0>(v9749))
  t723 = (0x13 * extract<7:0>(v9749))
  t724 = (0x14 * extract<7:0>(v9749))
  t725 = (0x15 * extract<7:0>(v9749))
  t726 = (0x16 * extract<7:0>(v9749))
  t727 = (0x17 * extract<7:0>(v9749))
  t728 = (0x18 * extract<7:0>(v9749))
  t729 = (0x19 * extract<7:0>(v9749))
  t730 = (0x1a * extract<7:0>(v9749))
  t731 = (0x1b * extract<7:0>(v9749))
  t732 = (0x1c * extract<7:0>(v9749))
  t733 = (0x1d * extract<7:0>(v9749))
  t734 = (0x1e * extract<7:0>(v9749))
  t735 = (0x1f * extract<7:0>(v9749))
  t736 = (0x20 * extract<7:0>(v9749))
  t737 = (0x21 * extract<7:0>(v9749))
  t738 = (0x22 * extract<7:0>(v9749))
  t739 = (0x23 * extract<7:0>(v9749))
  t740 = (0x24 * extract<7:0>(v9749))
  t741 = (0x25 * extract<7:0>(v9749))
  t742 = (0x26 * extract<7:0>(v9749))
  t743 = (0x27 * extract<7:0>(v9749))
  t744 = (0x28 * extract<7:0>(v9749))
  t745 = (0x29 * extract<7:0>(v9749))
  t746 = (0x2a * extract<7:0>(v9749))
  t747 = (0x2b * extract<7:0>(v9749))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a916dc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14183b393: mov rbp, rsp
    rbp = v2809;

    // 0x14183b39d: mov r13, qword ptr [r12 + 0x120]
    r13 = v2057;

    // 0x14183b3af: imul rdi, r13
    rdi = t1;

    // 0x14183b3bf: mov r9d, edi
    r9 = t2;

    // 0x14183b3c2: and r9d, eax
    r9 = t3;

    // 0x14183b3ca: lea edx, [rdi + rcx]
    rdx = t4;

    // 0x14183b3cd: and edx, eax
    rdx = t5;

    // 0x14183b3cf: mov rsi, rdi
    rsi = v2835;

    // 0x14183b3d2: mov r11, rdi
    r11 = v2835;

    // 0x14183b3d5: shr rsi, 0x1d
    rsi = t6;

    // 0x14183b3d9: mov edi, esi
    rdi = t7;

    // 0x14183b3db: and edi, eax
    rdi = t8;

    // 0x14183b3e7: setb al
    rax = t9;

    // 0x14183b3ea: lea ecx, [rax + rsi]
    rcx = t10;

    // 0x14183b3ed: add r8d, ecx
    r8 = t11;

    // 0x14183b3f0: mov r10, r8
    r10 = v2921;

    // 0x14183b3f3: shl r10, 0x1d
    r10 = t12;

    // 0x14183b3f7: or rdx, r10
    rdx = t13;

    // 0x14183b3fa: mov r10, r11
    r10 = v2878;

    // 0x14183b3fd: mov r15, r11
    r15 = v2878;

    // 0x14183b407: shr r10, 0x3a
    r10 = t14;

    // 0x14183b40b: not r8d
    r8 = t15;

    // 0x14183b415: setne bl
    rbx = t16;

    // 0x14183b41e: sete cl
    rcx = t17;

    // 0x14183b421: and al, cl
    rax = t18;

    // 0x14183b423: or al, bl
    rax = t19;

    // 0x14183b425: add al, r10b
    rax = t20;

    // 0x14183b428: dec al
    rax = t21;

    // 0x14183b42a: movzx eax, al
    rax = t22;

    // 0x14183b42d: shl rax, 0x3a
    rax = t23;

    // 0x14183b43b: and rdx, rcx
    rdx = t24;

    // 0x14183b43e: or rdx, rax
    rdx = t25;

    // 0x14183b441: mov rbx, qword ptr [r12 + 0x1b0]
    rbx = v2770;

    // 0x14183b499: sub r8, rdx
    r8 = t26;

    // 0x14183b49f: imul r8, rcx
    r8 = v3131;

    // 0x14183b4c8: add rax, r13
    rax = t27;

    // 0x14183b4cb: sub rax, rdx
    rax = t28;

    // 0x14183b4ce: sub rax, r8
    rax = t29;

    // 0x14183b4db: add r11, rax
    r11 = t30;

    // 0x14183b4de: mov r13, r11
    r13 = v3210;

    // 0x14183b4ee: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14183b4fd: sub rax, r11
    rax = t31;

    // 0x14183b50a: add rbx, rax
    rbx = t32;

    // 0x14183b525: add rax, rbx
    rax = v3262;

    // 0x14183b533: lea r11d, [r15 + 0xf0]
    r11 = t33;

    // 0x14183b540: and r11d, r14d
    r11 = t34;

    // 0x14183b546: adc esi, 0
    rsi = t35;

    // 0x14183b549: mov ebx, esi
    rbx = t35;

    // 0x14183b54b: shl rsi, 0x1d
    rsi = t36;

    // 0x14183b54f: or r11, rsi
    r11 = t37;

    // 0x14183b552: and ebx, r14d
    rbx = t38;

    // 0x14183b557: lea rdx, [r8 + rdx]
    rdx = t39;

    // 0x14183b55f: adc r10b, 0
    r10 = t40;

    // 0x14183b563: movzx esi, r10b
    rsi = t41;

    // 0x14183b567: shl rsi, 0x3a
    rsi = t42;

    // 0x14183b575: and r11, r15
    r11 = t43;

    // 0x14183b578: or r11, rsi
    r11 = t44;

    // 0x14183b586: mov rdx, r13
    rdx = v3429;

    // 0x14183b589: sub rdx, r11
    rdx = t45;

    // 0x14183b58c: imul rdx, rcx
    rdx = v3433;

    // 0x14183b594: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14183b5ca: mov r9, rdi
    r9 = v3471;

    // 0x14183b5cd: mov r8, rdi
    r8 = v3471;

    // 0x14183b5e9: mov r10, r9
    r10 = v3508;

    // 0x14183b5fa: mov rsi, r8
    rsi = v3506;

    // 0x14183b5fd: mov r9, r8
    r9 = v3506;

    // 0x14183b608: mov r11, rsi
    r11 = v3582;

    // 0x14183b61f: mov r15, r13
    r15 = v3429;

    // 0x14183b622: mov rsi, r13
    rsi = v3429;

    // 0x14183b628: mov r13, rcx
    r13 = v3139;

    // 0x14183b62b: imul rsi, rcx
    rsi = v3647;

    // 0x14183b64d: mov r8, rsi
    r8 = v3700;

    // 0x14183b685: mov rsi, r15
    rsi = v3643;

    // 0x14183b68b: imul rsi, r13
    rsi = v3780;

    // 0x14183b6e2: mov rsi, r15
    rsi = v3643;

    // 0x14183b6e8: imul rsi, r13
    rsi = v3924;

    // 0x14183b721: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x14183b72c: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x14183b738: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x14183b750: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x14183b75c: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x14183b76b: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14183b795: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x14183b7a4: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14183b7b3: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x14183b7c2: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x14183b7d1: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x14183b7e0: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x14183b7ef: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x14183b7fe: mov rdx, qword ptr [r12 + 0x1a8]
    rdx = v2755;

    // 0x14183b80a: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3293;

    // 0x14183b811: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3370;

    // 0x14183b820: mov rdi, r14
    rdi = v3751;

    // 0x14183b830: mov rax, rsi
    rax = v4280;

    // 0x14183b836: mov r10, r13
    r10 = v3655;

    // 0x14183b839: imul rax, r13
    rax = v4284;

    // 0x14183b841: mov rdx, r9
    rdx = v3580;

    // 0x14183b85e: mov r13, qword ptr [rbp - 0x10]
    r13 = v3545;

    // 0x14183b892: mov rax, rsi
    rax = v4280;

    // 0x14183b895: mov r8, rsi
    r8 = v4280;

    // 0x14183b89b: imul rax, r10
    rax = v4434;

    // 0x14183b8bb: mov rdx, rax
    rdx = v4485;

    // 0x14183b8e9: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4227;

    // 0x14183b8ed: mov rdx, rdi
    rdx = v4552;

    // 0x14183b8f7: mov rcx, rdx
    rcx = v4563;

    // 0x14183b8fe: mov rsi, rdx
    rsi = v4563;

    // 0x14183b90b: imul r8, r10
    r8 = v4592;

    // 0x14183b91a: mov r10, rsi
    r10 = v4622;

    // 0x14183b927: mov rsi, rdi
    rsi = v4552;

    // 0x14183b931: mov rcx, rsi
    rcx = v4639;

    // 0x14183b938: mov rax, rsi
    rax = v4639;

    // 0x14183b956: mov rsi, rdi
    rsi = v4552;

    // 0x14183b959: mov r13, rdi
    r13 = v4552;

    // 0x14183b963: mov rcx, rsi
    rcx = v4699;

    // 0x14183b96a: mov rdi, rsi
    rdi = v4699;

    // 0x14183b9df: mov rdx, r13
    rdx = v4690;

    // 0x14183b9e9: mov rcx, rdx
    rcx = v4844;

    // 0x14183b9f0: mov rax, rdx
    rax = v4844;

    // 0x14183b9fa: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3411;

    // 0x14183b9fe: mov r13, qword ptr [rbp - 0x50]
    r13 = v3441;

    // 0x14183ba31: mov rbx, qword ptr [rbp - 0x108]
    rbx = v3580;

    // 0x14183ba4a: mov rax, qword ptr [rbp - 0x10]
    rax = v3545;

    // 0x14183ba66: mov rax, qword ptr [rbp - 0x48]
    rax = v3625;

    // 0x14183ba6a: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3657;

    // 0x14183ba71: mov rax, qword ptr [rdx + rax]
    rax = v3285;

    // 0x14183ba7c: mov rax, qword ptr [rbp - 0xa8]
    rax = v3760;

    // 0x14183ba83: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3788;

    // 0x14183ba8a: mov rax, qword ptr [rdx + rax]
    rax = v3285;

    // 0x14183ba95: mov rax, qword ptr [rbp - 0x90]
    rax = v3904;

    // 0x14183ba9c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3932;

    // 0x14183baa3: mov rax, qword ptr [rdx + rax]
    rax = v3285;

    // 0x14183baae: mov rax, qword ptr [rbp - 0x80]
    rax = v4294;

    // 0x14183bab2: mov rax, qword ptr [rax + r15]
    rax = v3285;

    // 0x14183babd: mov rax, qword ptr [rbp - 0x20]
    rax = v4442;

    // 0x14183bac1: mov rax, qword ptr [rax + r14]
    rax = v3285;

    // 0x14183bacc: mov rax, qword ptr [rbp - 0x78]
    rax = v4600;

    // 0x14183bad0: mov rax, qword ptr [rax + r9]
    rax = v3285;

    // 0x14183badb: mov r9, qword ptr [rbp - 0x18]
    r9 = v3599;

    // 0x14183bb01: sub rcx, r8
    rcx = v5128;

    // 0x14183bb11: sub rsi, r8
    rsi = v5154;

    // 0x14183bb18: add rdi, r8
    rdi = v5170;

    // 0x14183bb1b: mov r13, qword ptr [rbp - 0x58]
    r13 = v3093;

    // 0x14183bb1f: imul rcx, r13
    rcx = v5136;

    // 0x14183bb29: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3063;

    // 0x14183bb30: imul rsi, r14
    rsi = v5192;

    // 0x14183bb41: mov rax, qword ptr [rax + rdi]
    rax = v3285;

    // 0x14183bb5e: mov r15, qword ptr [rbp - 0x68]
    r15 = v3044;

    // 0x14183bb6f: mov r10, qword ptr [rbp - 0x110]
    r10 = v2831;

    // 0x14183bb76: sub rcx, r10
    rcx = t46;

    // 0x14183bb79: lea rdi, [rcx + r12]
    rdi = t47;

    // 0x14183bb7d: sub rdi, rsi
    rdi = t48;

    // 0x14183bb8b: mov r8, qword ptr [rbp - 0x10]
    r8 = v3545;

    // 0x14183bb92: mov rax, r8
    rax = v5304;

    // 0x14183bbbf: add rdx, rcx
    rdx = t49;

    // 0x14183bbc2: add rdx, rax
    rdx = t50;

    // 0x14183bbc5: sub rdx, rsi
    rdx = t51;

    // 0x14183bbc8: sub rdx, rdi
    rdx = v5386;

    // 0x14183bbcb: imul rdx, r13
    rdx = v5394;

    // 0x14183bbdc: lea rax, [rsi + rdi]
    rax = v5252;

    // 0x14183bbe3: sub r8, rdx
    r8 = t52;

    // 0x14183bbf0: add r9, r8
    r9 = t53;

    // 0x14183bbfa: add rcx, r8
    rcx = t54;

    // 0x14183bbfd: sub rcx, rsi
    rcx = t55;

    // 0x14183bc00: sub rcx, rdi
    rcx = v5453;

    // 0x14183bc03: sub rcx, rdx
    rcx = t56;

    // 0x14183bc06: add rax, r10
    rax = t57;

    // 0x14183bc09: add rax, rdx
    rax = t58;

    // 0x14183bc0c: mov rdi, r14
    rdi = v5208;

    // 0x14183bc0f: imul r9, r14
    r9 = v5435;

    // 0x14183bc13: sub rcx, r9
    rcx = t59;

    // 0x14183bc16: add rax, r9
    rax = t60;

    // 0x14183bc19: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3162;

    // 0x14183bc24: add rax, rcx
    rax = v5507;

    // 0x14183bc3e: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3456;

    // 0x14183bc52: mov r14, r11
    r14 = v4911;

    // 0x14183bc55: lea rdx, [r10 + r12]
    rdx = v5531;

    // 0x14183bc66: imul r9, r13
    r9 = v5584;

    // 0x14183bc9a: imul rsi, rdi
    rsi = v5623;

    // 0x14183bcb4: add r10, r12
    r10 = v5678;

    // 0x14183bcc1: add r10, rdx
    r10 = v5702;

    // 0x14183bcf2: imul rsi, rdi
    rsi = v5761;

    // 0x14183bcf6: mov r12, rdi
    r12 = v5493;

    // 0x14183bd2d: mov r9, rsi
    r9 = v5828;

    // 0x14183bd3a: mov r10, qword ptr [rbp - 0x38]
    r10 = v4227;

    // 0x14183bd45: mov rcx, r10
    rcx = v5849;

    // 0x14183bd4c: mov rdi, r10
    rdi = v5849;

    // 0x14183bd5a: add r9, rdx
    r9 = v5836;

    // 0x14183bd68: mov r8, rdi
    r8 = v5908;

    // 0x14183bd75: mov r9, qword ptr [rbp - 0x40]
    r9 = v5224;

    // 0x14183bd79: mov rsi, r9
    rsi = v5916;

    // 0x14183bd83: mov rcx, rsi
    rcx = v5927;

    // 0x14183bd8a: mov rdi, rsi
    rdi = v5927;

    // 0x14183bd98: mov r11, r8
    r11 = v5956;

    // 0x14183bdb0: mov r8, r9
    r8 = v5916;

    // 0x14183bdb3: mov r10, r9
    r10 = v5916;

    // 0x14183bdbd: mov rcx, r8
    rcx = v6000;

    // 0x14183bdc4: mov rdx, r8
    rdx = v6000;

    // 0x14183bdf6: mov rcx, r9
    rcx = v6065;

    // 0x14183bdfd: mov rdi, r9
    rdi = v6065;

    // 0x14183be1b: mov r9, r10
    r9 = v5991;

    // 0x14183be25: mov rcx, r9
    rcx = v6123;

    // 0x14183be2c: mov r10, r9
    r10 = v6123;

    // 0x14183be73: mov r9, rdi
    r9 = v6219;

    // 0x14183be80: mov r10, qword ptr [rbp - 0xf0]
    r10 = v2878;

    // 0x14183be87: mov rdi, r10
    rdi = v6225;

    // 0x14183be8a: xor rdi, rsi
    rdi = t61;

    // 0x14183be8d: imul rdi, rsi
    rdi = t62;

    // 0x14183be91: mov rcx, rdi
    rcx = v6236;

    // 0x14183be94: shr rcx, 0x3c
    rcx = t63;

    // 0x14183be98: mov r8, rdi
    r8 = v6236;

    // 0x14183be9b: shr r8, 0x20
    r8 = t64;

    // 0x14183be9f: shr r8, cl
    r8 = t65;

    // 0x14183bea5: mov r11, r9
    r11 = v6265;

    // 0x14183beac: xor r8, rdi
    r8 = t66;

    // 0x14183beaf: imul r8, rsi
    r8 = t67;

    // 0x14183bebd: mov r9, r10
    r9 = v6225;

    // 0x14183bec0: mov r14, r10
    r14 = v6225;

    // 0x14183bec3: xor r9, rsi
    r9 = t68;

    // 0x14183bec6: imul r9, rsi
    r9 = t69;

    // 0x14183beca: mov rcx, r9
    rcx = v6309;

    // 0x14183becd: shr rcx, 0x3c
    rcx = t70;

    // 0x14183bed1: mov rdi, r9
    rdi = v6309;

    // 0x14183bed4: shr rdi, 0x20
    rdi = t71;

    // 0x14183bed8: shr rdi, cl
    rdi = t72;

    // 0x14183bedb: xor rdi, r9
    rdi = t73;

    // 0x14183bede: imul rdi, rsi
    rdi = t74;

    // 0x14183bef6: sub rsi, rdx
    rsi = v6362;

    // 0x14183bf00: imul rsi, rcx
    rsi = v6364;

    // 0x14183bf04: xor r8, rdi
    r8 = t75;

    // 0x14183bf11: xor r9, r8
    r9 = t76;

    // 0x14183bf22: xor r10, r8
    r10 = t77;

    // 0x14183bf25: imul r10, r8
    r10 = t78;

    // 0x14183bf29: mov rcx, r10
    rcx = v6418;

    // 0x14183bf2c: shr rcx, 0x3c
    rcx = t79;

    // 0x14183bf30: mov r11, r10
    r11 = v6418;

    // 0x14183bf33: shr r11, 0x20
    r11 = t80;

    // 0x14183bf37: shr r11, cl
    r11 = t81;

    // 0x14183bf3a: xor r11, r10
    r11 = t82;

    // 0x14183bf3d: imul r11, r8
    r11 = t83;

    // 0x14183bf41: xor r11, rdi
    r11 = t84;

    // 0x14183bf4e: xor rcx, r11
    rcx = t85;

    // 0x14183bf55: or rcx, r9
    rcx = t86;

    // 0x14183bf58: sete bl
    rbx = t87;

    // 0x14183bf65: mov r9, r14
    r9 = v6300;

    // 0x14183bf68: xor r9, r8
    r9 = t88;

    // 0x14183bf6b: imul r9, r8
    r9 = t89;

    // 0x14183bf6f: mov rcx, r9
    rcx = v6498;

    // 0x14183bf72: shr rcx, 0x3c
    rcx = t90;

    // 0x14183bf76: mov r10, r9
    r10 = v6498;

    // 0x14183bf79: shr r10, 0x20
    r10 = t91;

    // 0x14183bf7d: shr r10, cl
    r10 = t92;

    // 0x14183bf80: and bl, r13b
    rbx = t93;

    // 0x14183bf83: xor r10, r9
    r10 = t94;

    // 0x14183bf86: imul r10, r8
    r10 = t95;

    // 0x14183bf8a: xor r10, rdi
    r10 = t96;

    // 0x14183bfab: sete r8b
    r8 = t97;

    // 0x14183bfaf: mov r9, r8
    r9 = v6573;

    // 0x14183bfc0: mov r8, r14
    r8 = v6300;

    // 0x14183bfc3: xor r8, rax
    r8 = t98;

    // 0x14183bfc6: imul r8, rax
    r8 = t99;

    // 0x14183bfca: mov rcx, r8
    rcx = v6592;

    // 0x14183bfcd: shr rcx, 0x3c
    rcx = t100;

    // 0x14183bfd1: mov r10, r8
    r10 = v6592;

    // 0x14183bfd4: shr r10, 0x20
    r10 = t101;

    // 0x14183bfd8: shr r10, cl
    r10 = t102;

    // 0x14183bfdb: movzx ecx, bl
    rcx = t103;

    // 0x14183bfde: and r9d, ecx
    r9 = t104;

    // 0x14183bfe5: xor r10, r8
    r10 = t105;

    // 0x14183bfe8: imul r10, rax
    r10 = t106;

    // 0x14183bfec: xor r10, rdi
    r10 = t107;

    // 0x14183bff3: add rsi, rdx
    rsi = v6385;

    // 0x14183bff6: mov rax, r10
    rax = v6655;

    // 0x14183bff9: sub rax, rsi
    rax = t108;

    // 0x14183c006: add r13, rax
    r13 = t109;

    // 0x14183c009: imul r13, r9
    r13 = t110;

    // 0x14183c00d: add r13, rsi
    r13 = t111;

    // 0x14183c01a: mov rsi, r11
    rsi = v6571;

    // 0x14183c01d: xor rsi, rdx
    rsi = v6713;

    // 0x14183c024: mov rcx, rsi
    rcx = v6724;

    // 0x14183c02b: mov rax, rsi
    rax = v6724;

    // 0x14183c03f: mov r8, r11
    r8 = v6571;

    // 0x14183c042: xor r8, rdi
    r8 = v6753;

    // 0x14183c049: mov rcx, r8
    rcx = v6764;

    // 0x14183c050: mov r9, r8
    r9 = v6764;

    // 0x14183c081: sub rbx, r13
    rbx = t112;

    // 0x14183c08b: imul rbx, rcx
    rbx = v6839;

    // 0x14183c0b1: mov rsi, r11
    rsi = v6571;

    // 0x14183c0b4: xor rsi, rdx
    rsi = v6887;

    // 0x14183c0bb: mov rcx, rsi
    rcx = v6898;

    // 0x14183c0c2: mov rdi, rsi
    rdi = v6898;

    // 0x14183c0e8: mov r9, rdx
    r9 = v6962;

    // 0x14183c0fc: mov rsi, r11
    rsi = v6571;

    // 0x14183c103: xor rsi, rdx
    rsi = v6977;

    // 0x14183c10a: mov rcx, rsi
    rcx = v6999;

    // 0x14183c111: mov rdi, rsi
    rdi = v6999;

    // 0x14183c154: mov rdi, r11
    rdi = v6571;

    // 0x14183c157: xor rdi, rsi
    rdi = v7090;

    // 0x14183c15e: mov rcx, rdi
    rcx = v7101;

    // 0x14183c165: mov r8, rdi
    r8 = v7101;

    // 0x14183c179: sub r8, r13
    r8 = t113;

    // 0x14183c17c: sub r8, rbx
    r8 = t114;

    // 0x14183c189: add r12, r8
    r12 = t115;

    // 0x14183c196: mov rax, qword ptr [rbp - 0x100]
    rax = v4188;

    // 0x14183c19d: mov rdi, rax
    rdi = v7176;

    // 0x14183c1a0: xor rdi, rsi
    rdi = t116;

    // 0x14183c1a3: imul rdi, rsi
    rdi = t117;

    // 0x14183c1a7: mov rcx, rdi
    rcx = v7187;

    // 0x14183c1aa: shr rcx, 0x3c
    rcx = t118;

    // 0x14183c1ae: mov r8, rdi
    r8 = v7187;

    // 0x14183c1b1: shr r8, 0x20
    r8 = t119;

    // 0x14183c1b5: shr r8, cl
    r8 = t120;

    // 0x14183c1c2: mov r11, rax
    r11 = v7176;

    // 0x14183c1c5: mov r10, rax
    r10 = v7176;

    // 0x14183c1c8: xor r11, r9
    r11 = t121;

    // 0x14183c1cb: imul r11, r9
    r11 = t122;

    // 0x14183c1cf: mov rcx, r11
    rcx = v7229;

    // 0x14183c1d2: shr rcx, 0x3c
    rcx = t123;

    // 0x14183c1d6: mov rax, r11
    rax = v7229;

    // 0x14183c1d9: shr rax, 0x20
    rax = t124;

    // 0x14183c1dd: shr rax, cl
    rax = t125;

    // 0x14183c1e0: xor r8, rdi
    r8 = t126;

    // 0x14183c1e3: imul r8, rsi
    r8 = t127;

    // 0x14183c1e7: xor rax, r11
    rax = t128;

    // 0x14183c1ea: imul rax, r9
    rax = t129;

    // 0x14183c1ff: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3162;

    // 0x14183c209: lea rsi, [rbx + r12]
    rsi = v6860;

    // 0x14183c20d: add rsi, r13
    rsi = t130;

    // 0x14183c21a: sub rdi, rsi
    rdi = t131;

    // 0x14183c228: xor r8, rax
    r8 = t132;

    // 0x14183c23a: sete dl
    rdx = t133;

    // 0x14183c23d: mov r14, rdx
    r14 = v7376;

    // 0x14183c251: mov r8, r10
    r8 = v7220;

    // 0x14183c254: xor r8, rdx
    r8 = t134;

    // 0x14183c257: imul r8, rdx
    r8 = t135;

    // 0x14183c25b: mov rcx, r8
    rcx = v7402;

    // 0x14183c25e: shr rcx, 0x3c
    rcx = t136;

    // 0x14183c262: mov r9, r8
    r9 = v7402;

    // 0x14183c265: shr r9, 0x20
    r9 = t137;

    // 0x14183c269: shr r9, cl
    r9 = t138;

    // 0x14183c26c: xor r9, r8
    r9 = t139;

    // 0x14183c26f: imul r9, rdx
    r9 = t140;

    // 0x14183c273: xor r9, rax
    r9 = t141;

    // 0x14183c283: sete r9b
    r9 = t142;

    // 0x14183c295: mov r8, r10
    r8 = v7220;

    // 0x14183c298: xor r8, rdx
    r8 = t143;

    // 0x14183c29b: imul r8, rdx
    r8 = t144;

    // 0x14183c29f: mov rcx, r8
    rcx = v7476;

    // 0x14183c2a2: shr rcx, 0x3c
    rcx = t145;

    // 0x14183c2a6: mov r15, r8
    r15 = v7476;

    // 0x14183c2a9: shr r15, 0x20
    r15 = t146;

    // 0x14183c2ad: shr r15, cl
    r15 = t147;

    // 0x14183c2b0: xor r15, r8
    r15 = t148;

    // 0x14183c2b3: imul r15, rdx
    r15 = t149;

    // 0x14183c2b7: mov edx, r14d
    rdx = t150;

    // 0x14183c2ba: and dl, r9b
    rdx = t151;

    // 0x14183c2bd: and dl, r11b
    rdx = t152;

    // 0x14183c2c0: xor r15, rax
    r15 = t153;

    // 0x14183c2d3: sete r11b
    r11 = t154;

    // 0x14183c2e1: mov r8, r10
    r8 = v7220;

    // 0x14183c2e4: xor r8, r15
    r8 = t155;

    // 0x14183c2e7: imul r8, r15
    r8 = t156;

    // 0x14183c2eb: mov rcx, r8
    rcx = v7570;

    // 0x14183c2ee: shr rcx, 0x3c
    rcx = t157;

    // 0x14183c2f2: mov r9, r8
    r9 = v7570;

    // 0x14183c2f5: shr r9, 0x20
    r9 = t158;

    // 0x14183c2f9: shr r9, cl
    r9 = t159;

    // 0x14183c306: mov r10, qword ptr [rbp - 0x20]
    r10 = v5714;

    // 0x14183c30a: mov r14, qword ptr [rbp - 0x18]
    r14 = v5882;

    // 0x14183c312: xor r9, r8
    r9 = t160;

    // 0x14183c315: imul r9, r15
    r9 = t161;

    // 0x14183c319: xor r9, rax
    r9 = t162;

    // 0x14183c323: mov rax, r9
    rax = v7627;

    // 0x14183c326: sub rax, r13
    rax = t163;

    // 0x14183c329: sub rax, rbx
    rax = t164;

    // 0x14183c32c: sub rax, r12
    rax = v7655;

    // 0x14183c32f: sub rax, rdi
    rax = v7663;

    // 0x14183c33c: add rcx, rax
    rcx = t165;

    // 0x14183c33f: add rsi, qword ptr [rbp - 0x130]
    rsi = t166;

    // 0x14183c346: add rsi, rdi
    rsi = v7689;

    // 0x14183c353: add rax, rsi
    rax = t167;

    // 0x14183c360: mov r10, rdx
    r10 = v7717;

    // 0x14183c367: add rax, rcx
    rax = v7707;

    // 0x14183c36a: mov r15, rax
    r15 = v7741;

    // 0x14183c371: mov r14, qword ptr [rbp - 0x68]
    r14 = v3044;

    // 0x14183c37e: mov rdx, qword ptr [rbp - 0x120]
    rdx = v4214;

    // 0x14183c385: shr rdx, cl
    rdx = v7781;

    // 0x14183c392: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4032;

    // 0x14183c399: imul rax, rcx
    rax = t168;

    // 0x14183c39d: sub rcx, rdx
    rcx = t169;

    // 0x14183c3a0: mov r8, qword ptr [rbp - 0x60]
    r8 = v6265;

    // 0x14183c3a4: mov rsi, r8
    rsi = v7806;

    // 0x14183c3ab: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6372;

    // 0x14183c3af: or rdi, qword ptr [rbp - 0x38]
    rdi = t170;

    // 0x14183c3b3: add rdx, rsi
    rdx = v7783;

    // 0x14183c3b6: sub rax, rdx
    rax = t171;

    // 0x14183c3b9: imul rax, rdi
    rax = t172;

    // 0x14183c3c1: add rsi, rax
    rsi = v7839;

    // 0x14183c3c4: sub rcx, rsi
    rcx = t173;

    // 0x14183c3c7: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4071;

    // 0x14183c3ce: sub rsi, rdx
    rsi = t174;

    // 0x14183c3d1: sub rsi, rax
    rsi = t175;

    // 0x14183c3d4: add rax, rdx
    rax = t176;

    // 0x14183c3d7: mov rdx, rsi
    rdx = v7880;

    // 0x14183c3da: mov r12, qword ptr [rbp - 0x48]
    r12 = v6847;

    // 0x14183c3de: imul rdx, r12
    rdx = v7896;

    // 0x14183c3e2: sub rcx, rdx
    rcx = t177;

    // 0x14183c3e5: sub rsi, rdx
    rsi = t178;

    // 0x14183c3e8: add rax, rdx
    rax = t179;

    // 0x14183c3eb: mov rbx, qword ptr [rbp - 0x50]
    rbx = v7282;

    // 0x14183c3f3: sub rsi, rcx
    rsi = v7912;

    // 0x14183c3f6: add rax, rcx
    rax = v7920;

    // 0x14183c3f9: or r10, qword ptr [rbp - 0x30]
    r10 = v7335;

    // 0x14183c401: mov r9, r10
    r9 = v7950;

    // 0x14183c404: add rax, rsi
    rax = v7942;

    // 0x14183c407: mov r10, qword ptr [rbp - 0x150]
    r10 = v2673;

    // 0x14183c415: mov r15, r10
    r15 = v7971;

    // 0x14183c422: mov rax, qword ptr [rbp - 0x158]
    rax = v4045;

    // 0x14183c429: imul rcx, rax
    rcx = t180;

    // 0x14183c42d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6571;

    // 0x14183c431: sub rax, rsi
    rax = v7999;

    // 0x14183c434: mov rdx, r8
    rdx = v7806;

    // 0x14183c43b: sub rcx, rsi
    rcx = v8001;

    // 0x14183c43e: sub rcx, rdx
    rcx = v8021;

    // 0x14183c441: sub rax, rdx
    rax = v8007;

    // 0x14183c444: add rdx, rsi
    rdx = v8005;

    // 0x14183c447: imul rcx, rdi
    rcx = t181;

    // 0x14183c44b: add rdx, rcx
    rdx = v8053;

    // 0x14183c44e: sub rax, rcx
    rax = t182;

    // 0x14183c451: mov r13, r9
    r13 = v7961;

    // 0x14183c45b: or r13, r12
    r13 = v7898;

    // 0x14183c45e: or r13, rbx
    r13 = v8086;

    // 0x14183c461: imul rax, r13
    rax = v8065;

    // 0x14183c465: add rax, rdx
    rax = t183;

    // 0x14183c46c: mov dl, byte ptr [rbp - 4]
    rdx = t184;

    // 0x14183c46f: or dl, byte ptr [rbp - 0x78]
    rdx = t185;

    // 0x14183c472: mov al, byte ptr [rbp - 0xc0]
    rax = t186;

    // 0x14183c478: mov cl, byte ptr [rbp - 5]
    rcx = t187;

    // 0x14183c47b: or cl, al
    rcx = t187;

    // 0x14183c47d: or dl, cl
    rdx = t188;

    // 0x14183c47f: mov cl, byte ptr [rbp - 2]
    rcx = t189;

    // 0x14183c482: or cl, al
    rcx = t189;

    // 0x14183c484: and cl, dl
    rcx = t190;

    // 0x14183c486: mov eax, ecx
    rax = t191;

    // 0x14183c488: mov rcx, qword ptr [rbp - 0x160]
    rcx = v4058;

    // 0x14183c48f: mov r8, qword ptr [rbp - 0x88]
    r8 = v5039;

    // 0x14183c499: mov rdx, rbx
    rdx = v7928;

    // 0x14183c49c: or rdx, r12
    rdx = v7898;

    // 0x14183c4a6: movzx edi, al
    rdi = t192;

    // 0x14183c4a9: mov rax, rdx
    rax = v8183;

    // 0x14183c4ac: or rax, rdi
    rax = t193;

    // 0x14183c4af: imul rax, rcx
    rax = t194;

    // 0x14183c4cd: xor r10, qword ptr [rbp - 0x128]
    r10 = t195;

    // 0x14183c4d4: mov rdx, r10
    rdx = v8237;

    // 0x14183c4d7: sub rdx, r8
    rdx = t196;

    // 0x14183c4da: sub rdx, rax
    rdx = t197;

    // 0x14183c4e1: add rdx, rax
    rdx = v8214;

    // 0x14183c4e4: add rdx, r8
    rdx = t198;

    // 0x14183c4eb: mov rax, qword ptr [rbp - 0x118]
    rax = v4071;

    // 0x14183c4f2: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5069;

    // 0x14183c4f9: sub rax, rcx
    rax = t199;

    // 0x14183c4fc: mov r12, r13
    r12 = v8093;

    // 0x14183c4ff: or r12, rdi
    r12 = t200;

    // 0x14183c502: imul rax, r12
    rax = t201;

    // 0x14183c506: add rax, rcx
    rax = t202;

    // 0x14183c50d: mov rax, qword ptr [rbp - 0x168]
    rax = v4084;

    // 0x14183c514: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5024;

    // 0x14183c51b: sub rax, rcx
    rax = t203;

    // 0x14183c51e: imul rax, r12
    rax = t204;

    // 0x14183c522: add rax, rcx
    rax = t205;

    // 0x14183c53e: imul rax, r12
    rax = t206;

    // 0x14183c542: add rax, qword ptr [rbp - 0x108]
    rax = t207;

    // 0x14183c55a: mov r8, qword ptr [rbp - 0x170]
    r8 = v4123;

    // 0x14183c569: mov rsi, qword ptr [rbp - 0x178]
    rsi = v4110;

    // 0x14183c57c: mov rax, qword ptr [rbp - 0xe8]
    rax = v3063;

    // 0x14183c585: and r11b, byte ptr [rbp - 1]
    r11 = t208;

    // 0x14183c589: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3162;

    // 0x14183c599: mov rcx, qword ptr [rbp - 0x138]
    rcx = v7376;

    // 0x14183c5a5: mov r11, qword ptr [rbp - 0x68]
    r11 = v3044;

    // 0x14183c5b1: mov rdx, qword ptr [rbp - 0x148]
    rdx = v6962;

    // 0x14183c5ba: or rdi, rcx
    rdi = t209;

    // 0x14183c5bd: or rdi, rdx
    rdi = v8508;

    // 0x14183c5c0: mov rax, rdi
    rax = v8515;

    // 0x14183c5c3: mul r8
    rax = t210;
    rdx = t211;

    // 0x14183c5c6: imul rsi, rdi
    rsi = t212;

    // 0x14183c5ca: add rdx, rsi
    rdx = t213;

    // 0x14183c5cd: add rax, r14
    rax = t214;

    // 0x14183c5d0: adc rdx, r9
    rdx = t215;

    // 0x14183c5eb: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4214;

    // 0x14183c617: mov rdx, qword ptr [rbp - 0x180]
    rdx = v4136;

    // 0x14183c61e: imul rcx, rdx
    rcx = t216;

    // 0x14183c622: sub rdx, rax
    rdx = t217;

    // 0x14183c625: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6265;

    // 0x14183c629: mov rsi, rdi
    rsi = v8654;

    // 0x14183c630: sub rcx, rax
    rcx = t218;

    // 0x14183c633: add rax, rsi
    rax = v8631;

    // 0x14183c636: sub rcx, rsi
    rcx = v8662;

    // 0x14183c639: sub rdx, rsi
    rdx = v8646;

    // 0x14183c63c: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7816;

    // 0x14183c640: imul rcx, rbx
    rcx = t219;

    // 0x14183c644: add rax, rcx
    rax = t220;

    // 0x14183c647: sub rdx, rcx
    rdx = t221;

    // 0x14183c64a: imul rdx, r13
    rdx = v8708;

    // 0x14183c64e: add rdx, rax
    rdx = t222;

    // 0x14183c665: mov r9, r11
    r9 = v8481;

    // 0x14183c668: mov r11, qword ptr [rbp - 0x188]
    r11 = v4149;

    // 0x14183c67f: mov rdx, rdi
    rdx = v8654;

    // 0x14183c686: mov r8, qword ptr [rbp - 0x100]
    r8 = v4188;

    // 0x14183c68d: imul esi, r8d, 0x2d1fac81
    rsi = t223;

    // 0x14183c694: sub rsi, rdx
    rsi = v8779;

    // 0x14183c697: sub rsi, rax
    rsi = t224;

    // 0x14183c69a: add rsi, rcx
    rsi = t225;

    // 0x14183c69d: imul rsi, rbx
    rsi = t226;

    // 0x14183c6a1: sub r11, rsi
    r11 = t227;

    // 0x14183c6a4: sub r11, rdx
    r11 = v8811;

    // 0x14183c6a7: imul r11, r13
    r11 = v8819;

    // 0x14183c6ab: add rdx, rax
    rdx = v8741;

    // 0x14183c6ae: add rdx, rsi
    rdx = t228;

    // 0x14183c6bb: add rax, rdx
    rax = t229;

    // 0x14183c6be: add rax, r11
    rax = t230;

    // 0x14183c6c8: mov rax, qword ptr [rbp - 0x190]
    rax = v4162;

    // 0x14183c6cf: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5054;

    // 0x14183c6d6: sub rax, rcx
    rax = t231;

    // 0x14183c6d9: imul rax, r12
    rax = t232;

    // 0x14183c6dd: add rax, rcx
    rax = t233;

    // 0x14183c6e7: mov rax, qword ptr [rbp - 0x198]
    rax = v4175;

    // 0x14183c6ee: mov r11, qword ptr [rbp - 0x40]
    r11 = v5224;

    // 0x14183c6f2: sub rax, r11
    rax = t234;

    // 0x14183c6f5: imul rax, r12
    rax = t235;

    // 0x14183c6f9: add rax, r11
    rax = t236;

    // 0x14183c70d: imul rax, qword ptr [rbp - 0x110]
    rax = t237;

    // 0x14183c715: imul rax, r12
    rax = t238;

    // 0x14183c719: add rax, qword ptr [rbp - 0xf0]
    rax = t239;

    // 0x14183c727: mov rax, qword ptr [rbp - 0x128]
    rax = v3229;

    // 0x14183c72e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4990;

    // 0x14183c735: sub rax, rcx
    rax = t240;

    // 0x14183c738: imul rax, r12
    rax = t241;

    // 0x14183c73c: add rax, rcx
    rax = t242;

    // 0x14183c746: mov rax, r8
    rax = v8776;

    // 0x14183c749: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5007;

    // 0x14183c750: sub rax, rcx
    rax = t243;

    // 0x14183c753: imul rax, r12
    rax = t244;

    // 0x14183c757: add rax, rcx
    rax = t245;

    // 0x14183c76b: mov rdx, rdi
    rdx = v8654;

    // 0x14183c780: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v4201;

    // 0x14183c787: sub r8, r11
    r8 = t246;

    // 0x14183c78a: or rdx, rbx
    rdx = v8694;

    // 0x14183c78d: imul rdx, r8
    rdx = t247;

    // 0x14183c791: add r11, rdx
    r11 = t248;

    // 0x14183c79e: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6571;

    // 0x14183c7a2: add rsi, rdi
    rsi = v9088;

    // 0x14183c7a5: sub rdi, r11
    rdi = t249;

    // 0x14183c7a8: imul rdi, qword ptr [rbp - 0x48]
    rdi = v9100;

    // 0x14183c7ad: add rdx, rdi
    rdx = t250;

    // 0x14183c7b0: sub r8, rdx
    r8 = t251;

    // 0x14183c7b8: sub r10, r11
    r10 = t252;

    // 0x14183c7bb: sub r10, rdi
    r10 = t253;

    // 0x14183c7be: sub r10, r8
    r10 = v9140;

    // 0x14183c7c9: add rdi, r11
    rdi = t254;

    // 0x14183c7cc: add rdi, r8
    rdi = v9160;

    // 0x14183c7cf: add rdi, r10
    rdi = v9168;

    // 0x14183c7d9: imul rsi, rbx
    rsi = t255;

    // 0x14183c7dd: mov r8, qword ptr [rbp - 0x130]
    r8 = v4019;

    // 0x14183c7e4: mov rdx, qword ptr [rbp - 0x140]
    rdx = v7627;

    // 0x14183c7eb: add rdx, r8
    rdx = t256;

    // 0x14183c7ee: sub rdx, rsi
    rdx = t257;

    // 0x14183c7f1: mov rdi, rdx
    rdi = v9211;

    // 0x14183c7fe: add rdx, rdi
    rdx = t258;

    // 0x14183c80b: add rdi, rsi
    rdi = t259;

    // 0x14183c80e: mov r11, qword ptr [rbp - 0x18]
    r11 = v7717;

    // 0x14183c816: add rdi, rdx
    rdi = v9233;

    // 0x14183c82d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5956;

    // 0x14183c837: mov rdi, rsi
    rdi = v9277;

    // 0x14183c854: imul rsi, rbx
    rsi = t260;

    // 0x14183c858: add rdx, rsi
    rdx = t261;

    // 0x14183c86c: add rdx, qword ptr [rbp - 0x80]
    rdx = t262;

    // 0x14183c870: imul rdx, qword ptr [rbp - 0x38]
    rdx = t263;

    // 0x14183c875: mov r9, qword ptr [rbp - 0x70]
    r9 = v4097;

    // 0x14183c889: add rsi, rdx
    rsi = t264;

    // 0x14183c89d: add rdx, rcx
    rdx = v9391;

    // 0x14183c8a0: imul rdx, rbx
    rdx = t265;

    // 0x14183c8a4: sub rcx, rdx
    rcx = t266;

    // 0x14183c8b1: add rsi, rcx
    rsi = t267;

    // 0x14183c8b4: imul rsi, qword ptr [rbp - 0xc0]
    rsi = v9415;

    // 0x14183c8bc: sub rcx, rsi
    rcx = t268;

    // 0x14183c8c9: add rdi, rcx
    rdi = t269;

    // 0x14183c8d1: sub rcx, rdi
    rcx = v9427;

    // 0x14183c8de: add r8, rcx
    r8 = t270;

    // 0x14183c8e5: add rax, r9
    rax = v9352;

    // 0x14183c8e8: add rax, rdx
    rax = t271;

    // 0x14183c8eb: add rax, rsi
    rax = t272;

    // 0x14183c8ee: add rax, rdi
    rax = v9487;

    // 0x14183c8f1: add rax, r8
    rax = v9495;

    // 0x14183c8fe: add rcx, rax
    rcx = t273;

    // 0x14183c901: add rcx, qword ptr [rbp - 0x20]
    rcx = t274;

    // 0x14183c905: mov r12, r15
    r12 = v7995;

    // 0x14183c90f: pop rbp
    rbp = v2057;

    // 0x1403ff4e6: mov rsp, r12
    rsp = v9529;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7963;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8104;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8274;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8318;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8353;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = t275;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8720;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8857;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8892;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8927;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8956;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8991;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9026;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9176;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000b682: mov rax, rcx
    rax = v9557;

    // 0x14000b685: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000b68f: mov r9, rdx
    r9 = v9614;

    // 0x14000b692: imul r9, r8
    r9 = t276;

    // 0x14000b696: mov r10, r9
    r10 = v9674;

    // 0x14000b699: shr r10, 0x20
    r10 = t277;

    // 0x14000b69d: mov rcx, r9
    rcx = v9674;

    // 0x14000b6a0: shr rcx, 0x3c
    rcx = t278;

    // 0x14000b6a4: shr r10, cl
    r10 = t279;

    // 0x14000b6a7: xor r10, r9
    r10 = t280;

    // 0x14000b6aa: imul r10, r8
    r10 = t281;

    // 0x14000b6ae: xor r10, rdx
    r10 = t282;

    // 0x14000b6b1: mov bl, byte ptr [rax + 8]
    rbx = t283;

    // 0x14000b6b4: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14000b6c7: imul rax, r10
    rax = t284;

    // 0x14000b6d5: xor rcx, rdx
    rcx = t285;

    // 0x14000b6d8: xor rcx, rax
    rcx = t286;

    // 0x14000b6e5: imul rax, r10
    rax = t287;

    // 0x14000b6f0: sub rdx, rax
    rdx = t288;

    // 0x14000b6f3: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t289;
    *(uint8_t*)0x7fff001fee4e = t290;
    *(uint8_t*)0x7fff001fee4d = t291;
    *(uint8_t*)0x7fff001fee4c = t292;
    *(uint8_t*)0x7fff001fee4b = t293;
    *(uint8_t*)0x7fff001fee4a = t294;
    *(uint8_t*)0x7fff001fee49 = t295;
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
    *(uint8_t*)0x7fff001fee77 = t296;
    *(uint8_t*)0x7fff001fee76 = t297;
    *(uint8_t*)0x7fff001fee75 = t298;
    *(uint8_t*)0x7fff001fee74 = t299;
    *(uint8_t*)0x7fff001fee73 = t300;
    *(uint8_t*)0x7fff001fee72 = t301;
    *(uint8_t*)0x7fff001fee71 = t302;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t303;
    *(uint8_t*)0x7fff001fee96 = t304;
    *(uint8_t*)0x7fff001fee95 = t305;
    *(uint8_t*)0x7fff001fee94 = t306;
    *(uint8_t*)0x7fff001fee93 = t307;
    *(uint8_t*)0x7fff001fee92 = t308;
    *(uint8_t*)0x7fff001fee91 = t309;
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
    *(uint8_t*)0x7fff001feecf = t310;
    *(uint8_t*)0x7fff001feece = t311;
    *(uint8_t*)0x7fff001feecd = t312;
    *(uint8_t*)0x7fff001feecc = t313;
    *(uint8_t*)0x7fff001feecb = t314;
    *(uint8_t*)0x7fff001feeca = t315;
    *(uint8_t*)0x7fff001feec9 = t316;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t317;
    *(uint8_t*)0x7fff001fee26 = t318;
    *(uint8_t*)0x7fff001fee25 = t319;
    *(uint8_t*)0x7fff001fee24 = t320;
    *(uint8_t*)0x7fff001fee23 = t321;
    *(uint8_t*)0x7fff001fee22 = t322;
    *(uint8_t*)0x7fff001fee21 = t323;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t324;
    *(uint8_t*)0x7fff001fef2e = t325;
    *(uint8_t*)0x7fff001fef2d = t326;
    *(uint8_t*)0x7fff001fef2c = t327;
    *(uint8_t*)0x7fff001fef2b = t328;
    *(uint8_t*)0x7fff001fef2a = t329;
    *(uint8_t*)0x7fff001fef29 = t330;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t331;
    *(uint8_t*)0x7fff001fef3e = t332;
    *(uint8_t*)0x7fff001fef3d = t333;
    *(uint8_t*)0x7fff001fef3c = t334;
    *(uint8_t*)0x7fff001fef3b = t335;
    *(uint8_t*)0x7fff001fef3a = t336;
    *(uint8_t*)0x7fff001fef39 = t337;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t338;
    *(uint8_t*)0x7fff001fef46 = t339;
    *(uint8_t*)0x7fff001fef45 = t340;
    *(uint8_t*)0x7fff001fef44 = t341;
    *(uint8_t*)0x7fff001fef43 = t342;
    *(uint8_t*)0x7fff001fef42 = t343;
    *(uint8_t*)0x7fff001fef41 = t344;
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
    *(uint8_t*)0x7fff001fef67 = t345;
    *(uint8_t*)0x7fff001fef66 = t346;
    *(uint8_t*)0x7fff001fef65 = t347;
    *(uint8_t*)0x7fff001fef64 = t348;
    *(uint8_t*)0x7fff001fef63 = t349;
    *(uint8_t*)0x7fff001fef62 = t350;
    *(uint8_t*)0x7fff001fef61 = t351;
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
    *(uint8_t*)0x7fff001fef97 = t352;
    *(uint8_t*)0x7fff001fef96 = t353;
    *(uint8_t*)0x7fff001fef95 = t354;
    *(uint8_t*)0x7fff001fef94 = t355;
    *(uint8_t*)0x7fff001fef93 = t356;
    *(uint8_t*)0x7fff001fef92 = t357;
    *(uint8_t*)0x7fff001fef91 = t358;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t359;
    *(uint8_t*)0x7fff001fef9e = t360;
    *(uint8_t*)0x7fff001fef9d = t361;
    *(uint8_t*)0x7fff001fef9c = t362;
    *(uint8_t*)0x7fff001fef9b = t363;
    *(uint8_t*)0x7fff001fef9a = t364;
    *(uint8_t*)0x7fff001fef99 = t365;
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
    *(uint8_t*)0x7fff001fefb7 = t366;
    *(uint8_t*)0x7fff001fefb6 = t367;
    *(uint8_t*)0x7fff001fefb5 = t368;
    *(uint8_t*)0x7fff001fefb4 = t369;
    *(uint8_t*)0x7fff001fefb3 = t370;
    *(uint8_t*)0x7fff001fefb2 = t371;
    *(uint8_t*)0x7fff001fefb1 = t372;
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

    // 0x1403ddd1b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a916ed: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a916fb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142a9170d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x142a9171f: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x142a91734: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x14183b392: push rbp
    *(uint8_t*)0x7fff001fee37 = t345;
    *(uint8_t*)0x7fff001fee36 = t346;
    *(uint8_t*)0x7fff001fee35 = t347;
    *(uint8_t*)0x7fff001fee34 = t348;
    *(uint8_t*)0x7fff001fee33 = t349;
    *(uint8_t*)0x7fff001fee32 = t350;
    *(uint8_t*)0x7fff001fee31 = t351;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14183b3b3: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = t373;
    *(uint8_t*)0x7fff001fed26 = t374;
    *(uint8_t*)0x7fff001fed25 = t375;
    *(uint8_t*)0x7fff001fed24 = t376;
    *(uint8_t*)0x7fff001fed23 = t377;
    *(uint8_t*)0x7fff001fed22 = t378;
    *(uint8_t*)0x7fff001fed21 = t379;
    *(uint64_t*)0x7fff001fed20 = v2831;

    // 0x14183b3bf: mov r9d, edi
    *(bytes<0>*)<sym> = t380;

    // 0x14183b3c2: and r9d, eax
    *(bytes<0>*)<sym> = t381;

    // 0x14183b3ca: lea edx, [rdi + rcx]
    *(bytes<0>*)<sym> = t382;

    // 0x14183b3cd: and edx, eax
    *(bytes<0>*)<sym> = t383;

    // 0x14183b3d9: mov edi, esi
    *(bytes<0>*)<sym> = t384;

    // 0x14183b3db: and edi, eax
    *(bytes<0>*)<sym> = t385;

    // 0x14183b3e5: cmp edx, ecx
    *(bytes<0>*)<sym> = t386;

    // 0x14183b3ea: lea ecx, [rax + rsi]
    *(bytes<0>*)<sym> = t387;

    // 0x14183b3ed: add r8d, ecx
    *(bytes<0>*)<sym> = t388;

    // 0x14183b400: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t389;
    *(uint8_t*)0x7fff001fed46 = t390;
    *(uint8_t*)0x7fff001fed45 = t391;
    *(uint8_t*)0x7fff001fed44 = t392;
    *(uint8_t*)0x7fff001fed43 = t393;
    *(uint8_t*)0x7fff001fed42 = t394;
    *(uint8_t*)0x7fff001fed41 = t395;
    *(uint64_t*)0x7fff001fed40 = v2878;

    // 0x14183b40b: not r8d
    *(bytes<0>*)<sym> = t396;

    // 0x14183b40e: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = t397;

    // 0x14183b418: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t398;

    // 0x14183b42a: movzx eax, al
    *(bytes<0>*)<sym> = t399;
    *(bytes<0>*)<sym> = t400;

    // 0x14183b455: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x79077d09ef50374;

    // 0x14183b45b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3063;

    // 0x14183b46f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x4616bb2223389c38;

    // 0x14183b476: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3093;

    // 0x14183b484: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x4616bb2223389c37;

    // 0x14183b4b0: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xefbff241eab318e0;

    // 0x14183b4c4: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0xc6;
    *(uint8_t*)0x7fff001fedce = 0x12;
    *(uint8_t*)0x7fff001fedcd = 0x75;
    *(uint8_t*)0x7fff001fedcc = 0x18;
    *(uint8_t*)0x7fff001fedcb = 0x25;
    *(uint8_t*)0x7fff001fedca = 0xfd;
    *(uint8_t*)0x7fff001fedc9 = 0xf;
    *(uint64_t*)0x7fff001fedc8 = v3044;

    // 0x14183b4f6: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t401;
    *(uint8_t*)0x7fff001fed0e = t402;
    *(uint8_t*)0x7fff001fed0d = t403;
    *(uint8_t*)0x7fff001fed0c = t404;
    *(uint8_t*)0x7fff001fed0b = t405;
    *(uint8_t*)0x7fff001fed0a = t406;
    *(uint8_t*)0x7fff001fed09 = t407;
    *(uint64_t*)0x7fff001fed08 = v3229;

    // 0x14183b51a: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3162;

    // 0x14183b52c: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v3293;

    // 0x14183b533: lea r11d, [r15 + 0xf0]
    *(bytes<0>*)<sym> = t408;

    // 0x14183b540: and r11d, r14d
    *(bytes<0>*)<sym> = t409;

    // 0x14183b543: cmp r11d, r9d
    *(bytes<0>*)<sym> = t410;

    // 0x14183b546: adc esi, 0
    *(bytes<0>*)<sym> = t411;

    // 0x14183b552: and ebx, r14d
    *(bytes<0>*)<sym> = t412;

    // 0x14183b555: cmp ebx, edi
    *(bytes<0>*)<sym> = t413;

    // 0x14183b55b: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t414;
    *(uint8_t*)0x7fff001fee0e = t415;
    *(uint8_t*)0x7fff001fee0d = t416;
    *(uint8_t*)0x7fff001fee0c = t417;
    *(uint8_t*)0x7fff001fee0b = t418;
    *(uint8_t*)0x7fff001fee0a = t419;
    *(uint8_t*)0x7fff001fee09 = t420;
    *(uint64_t*)0x7fff001fee08 = v3370;

    // 0x14183b563: movzx esi, r10b
    *(bytes<0>*)<sym> = t421;
    *(bytes<0>*)<sym> = t422;

    // 0x14183b57b: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t423;
    *(uint8_t*)0x7fff001fedd6 = t424;
    *(uint8_t*)0x7fff001fedd5 = t425;
    *(uint8_t*)0x7fff001fedd4 = t426;
    *(uint8_t*)0x7fff001fedd3 = t427;
    *(uint8_t*)0x7fff001fedd2 = t428;
    *(uint8_t*)0x7fff001fedd1 = t429;
    *(uint64_t*)0x7fff001fedd0 = v3411;

    // 0x14183b590: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t430;
    *(uint8_t*)0x7fff001fede6 = t431;
    *(uint8_t*)0x7fff001fede5 = t432;
    *(uint8_t*)0x7fff001fede4 = t433;
    *(uint8_t*)0x7fff001fede3 = t434;
    *(uint8_t*)0x7fff001fede2 = t435;
    *(uint8_t*)0x7fff001fede1 = t436;
    *(uint64_t*)0x7fff001fede0 = v3441;

    // 0x14183b59c: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v3456;

    // 0x14183b5bd: mov dword ptr [rbp - 0x40], ebx
    *(uint32_t*)0x7fff001fedf0 = 0x167a3000;

    // 0x14183b5db: mov dword ptr [rbp - 0x30], edi
    *(uint32_t*)0x7fff001fee00 = 0x157f09b2;

    // 0x14183b5e3: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x188;

    // 0x14183b604: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14183b61b: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v3625;

    // 0x14183b62f: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3657;

    // 0x14183b643: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x167a3000;

    // 0x14183b657: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x157f09b2;

    // 0x14183b67e: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3760;

    // 0x14183b68f: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v3788;

    // 0x14183b6a9: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x198;

    // 0x14183b6ab: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3545;

    // 0x14183b6c5: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14183b6db: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3904;

    // 0x14183b6ec: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3932;

    // 0x14183b702: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x1a0;

    // 0x14183b718: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14183b725: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x7d;
    *(uint8_t*)0x7fff001fed06 = 0xa2;
    *(uint8_t*)0x7fff001fed05 = 0x3f;
    *(uint8_t*)0x7fff001fed04 = 0x30;
    *(uint8_t*)0x7fff001fed03 = 0x9b;
    *(uint8_t*)0x7fff001fed02 = 0x18;
    *(uint8_t*)0x7fff001fed01 = 0x8b;
    *(uint64_t*)0x7fff001fed00 = v4019;

    // 0x14183b731: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t437;
    *(uint8_t*)0x7fff001fed96 = t438;
    *(uint8_t*)0x7fff001fed95 = t439;
    *(uint8_t*)0x7fff001fed94 = t440;
    *(uint8_t*)0x7fff001fed93 = t441;
    *(uint8_t*)0x7fff001fed92 = t442;
    *(uint8_t*)0x7fff001fed91 = t443;
    *(uint64_t*)0x7fff001fed90 = v4032;

    // 0x14183b73d: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t444;
    *(uint8_t*)0x7fff001fecde = t445;
    *(uint8_t*)0x7fff001fecdd = t446;
    *(uint8_t*)0x7fff001fecdc = t447;
    *(uint8_t*)0x7fff001fecdb = t448;
    *(uint8_t*)0x7fff001fecda = t449;
    *(uint8_t*)0x7fff001fecd9 = t450;
    *(uint64_t*)0x7fff001fecd8 = v4045;

    // 0x14183b749: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x60;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x4;
    *(uint64_t*)0x7fff001fecd0 = v4058;

    // 0x14183b755: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t451;
    *(uint8_t*)0x7fff001fed1e = t452;
    *(uint8_t*)0x7fff001fed1d = t453;
    *(uint8_t*)0x7fff001fed1c = t454;
    *(uint8_t*)0x7fff001fed1b = t455;
    *(uint8_t*)0x7fff001fed1a = t456;
    *(uint8_t*)0x7fff001fed19 = t457;
    *(uint64_t*)0x7fff001fed18 = v4071;

    // 0x14183b764: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t458;
    *(uint8_t*)0x7fff001fecce = t459;
    *(uint8_t*)0x7fff001feccd = t460;
    *(uint8_t*)0x7fff001feccc = t461;
    *(uint8_t*)0x7fff001feccb = t462;
    *(uint8_t*)0x7fff001fecca = t463;
    *(uint8_t*)0x7fff001fecc9 = t464;
    *(uint64_t*)0x7fff001fecc8 = v4084;

    // 0x14183b773: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v4097;

    // 0x14183b77f: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4110;

    // 0x14183b78e: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4123;

    // 0x14183b79d: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t465;
    *(uint8_t*)0x7fff001fecb6 = t466;
    *(uint8_t*)0x7fff001fecb5 = t467;
    *(uint8_t*)0x7fff001fecb4 = t468;
    *(uint8_t*)0x7fff001fecb3 = t469;
    *(uint8_t*)0x7fff001fecb2 = t470;
    *(uint8_t*)0x7fff001fecb1 = t471;
    *(uint64_t*)0x7fff001fecb0 = v4136;

    // 0x14183b7ac: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4149;

    // 0x14183b7bb: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t472;
    *(uint8_t*)0x7fff001feca6 = t473;
    *(uint8_t*)0x7fff001feca5 = t474;
    *(uint8_t*)0x7fff001feca4 = t475;
    *(uint8_t*)0x7fff001feca3 = t476;
    *(uint8_t*)0x7fff001feca2 = t477;
    *(uint8_t*)0x7fff001feca1 = t478;
    *(uint64_t*)0x7fff001feca0 = v4162;

    // 0x14183b7ca: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t479;
    *(uint8_t*)0x7fff001fec9e = t480;
    *(uint8_t*)0x7fff001fec9d = t481;
    *(uint8_t*)0x7fff001fec9c = t482;
    *(uint8_t*)0x7fff001fec9b = t483;
    *(uint8_t*)0x7fff001fec9a = t484;
    *(uint8_t*)0x7fff001fec99 = t485;
    *(uint64_t*)0x7fff001fec98 = v4175;

    // 0x14183b7d9: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t486;
    *(uint8_t*)0x7fff001fed36 = t487;
    *(uint8_t*)0x7fff001fed35 = t488;
    *(uint8_t*)0x7fff001fed34 = t489;
    *(uint8_t*)0x7fff001fed33 = t490;
    *(uint8_t*)0x7fff001fed32 = t491;
    *(uint8_t*)0x7fff001fed31 = t492;
    *(uint64_t*)0x7fff001fed30 = v4188;

    // 0x14183b7e8: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = t493;
    *(uint8_t*)0x7fff001fec96 = t494;
    *(uint8_t*)0x7fff001fec95 = t495;
    *(uint8_t*)0x7fff001fec94 = t496;
    *(uint8_t*)0x7fff001fec93 = t497;
    *(uint8_t*)0x7fff001fec92 = t498;
    *(uint8_t*)0x7fff001fec91 = t499;
    *(uint64_t*)0x7fff001fec90 = v4201;

    // 0x14183b7f7: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0xd9;
    *(uint8_t*)0x7fff001fed16 = 0x13;
    *(uint8_t*)0x7fff001fed15 = 0x96;
    *(uint8_t*)0x7fff001fed14 = 0x3a;
    *(uint8_t*)0x7fff001fed13 = 0x1a;
    *(uint8_t*)0x7fff001fed12 = 0x7f;
    *(uint8_t*)0x7fff001fed11 = 0x54;
    *(uint64_t*)0x7fff001fed10 = v4214;

    // 0x14183b806: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4227;

    // 0x14183b815: mov qword ptr [rdx + rsi], rax
    *(uint8_t*)0x7fff001fed57 = 0xd1;
    *(uint8_t*)0x7fff001fed56 = 0x40;
    *(uint8_t*)0x7fff001fed55 = 0x73;
    *(uint8_t*)0x7fff001fed54 = 0xb3;
    *(uint8_t*)0x7fff001fed53 = 0xf8;
    *(uint8_t*)0x7fff001fed52 = 0xfe;
    *(uint8_t*)0x7fff001fed51 = 0xa4;
    *(uint64_t*)0x7fff001fed50 = v3285;

    // 0x14183b83d: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4294;

    // 0x14183b844: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x9e;
    *(uint8_t*)0x7fff001fed2e = 0xaf;
    *(uint8_t*)0x7fff001fed2d = 0xe1;
    *(uint8_t*)0x7fff001fed2c = 0x36;
    *(uint8_t*)0x7fff001fed2b = 0x56;
    *(uint8_t*)0x7fff001fed2a = 0x7a;
    *(uint8_t*)0x7fff001fed29 = 0x30;
    *(uint64_t*)0x7fff001fed28 = v3580;

    // 0x14183b85b: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x1a8;

    // 0x14183b879: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14183b87c: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3599;

    // 0x14183b89f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4442;

    // 0x14183b8b1: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x167a3000;

    // 0x14183b8c5: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x157f09b2;

    // 0x14183b90f: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x61;
    *(uint8_t*)0x7fff001fedbe = 0x50;
    *(uint8_t*)0x7fff001fedbd = 0x9e;
    *(uint8_t*)0x7fff001fedbc = 0xc8;
    *(uint8_t*)0x7fff001fedbb = 0xa9;
    *(uint8_t*)0x7fff001fedba = 0xa5;
    *(uint8_t*)0x7fff001fedb9 = 0xbb;
    *(uint64_t*)0x7fff001fedb8 = v4600;

    // 0x14183b98b: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v4626;

    // 0x14183b9b8: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v2673;

    // 0x14183ba1d: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x1581e6beb90bad77;

    // 0x14183ba47: cmp ecx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x1b8;

    // 0x14183ba63: cmp edx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14183ba75: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xd1;
    *(uint8_t*)0x7fff001fed86 = 0x40;
    *(uint8_t*)0x7fff001fed85 = 0x73;
    *(uint8_t*)0x7fff001fed84 = 0xb3;
    *(uint8_t*)0x7fff001fed83 = 0xf8;
    *(uint8_t*)0x7fff001fed82 = 0xfe;
    *(uint8_t*)0x7fff001fed81 = 0xa4;
    *(uint64_t*)0x7fff001fed80 = v4990;

    // 0x14183ba8e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xd1;
    *(uint8_t*)0x7fff001fed7e = 0x40;
    *(uint8_t*)0x7fff001fed7d = 0x73;
    *(uint8_t*)0x7fff001fed7c = 0xb3;
    *(uint8_t*)0x7fff001fed7b = 0xf8;
    *(uint8_t*)0x7fff001fed7a = 0xfe;
    *(uint8_t*)0x7fff001fed79 = 0xa4;
    *(uint64_t*)0x7fff001fed78 = v5007;

    // 0x14183baa7: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xd1;
    *(uint8_t*)0x7fff001fed9e = 0x40;
    *(uint8_t*)0x7fff001fed9d = 0x73;
    *(uint8_t*)0x7fff001fed9c = 0xb3;
    *(uint8_t*)0x7fff001fed9b = 0xf8;
    *(uint8_t*)0x7fff001fed9a = 0xfe;
    *(uint8_t*)0x7fff001fed99 = 0xa4;
    *(uint64_t*)0x7fff001fed98 = v5024;

    // 0x14183bab6: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xd1;
    *(uint8_t*)0x7fff001fedae = 0x40;
    *(uint8_t*)0x7fff001fedad = 0x73;
    *(uint8_t*)0x7fff001fedac = 0xb3;
    *(uint8_t*)0x7fff001fedab = 0xf8;
    *(uint8_t*)0x7fff001fedaa = 0xfe;
    *(uint8_t*)0x7fff001feda9 = 0xa4;
    *(uint64_t*)0x7fff001feda8 = v5039;

    // 0x14183bac5: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xd1;
    *(uint8_t*)0x7fff001fed8e = 0x40;
    *(uint8_t*)0x7fff001fed8d = 0x73;
    *(uint8_t*)0x7fff001fed8c = 0xb3;
    *(uint8_t*)0x7fff001fed8b = 0xf8;
    *(uint8_t*)0x7fff001fed8a = 0xfe;
    *(uint8_t*)0x7fff001fed89 = 0xa4;
    *(uint64_t*)0x7fff001fed88 = v5054;

    // 0x14183bad4: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xd1;
    *(uint8_t*)0x7fff001feda6 = 0x40;
    *(uint8_t*)0x7fff001feda5 = 0x73;
    *(uint8_t*)0x7fff001feda4 = 0xb3;
    *(uint8_t*)0x7fff001feda3 = 0xf8;
    *(uint8_t*)0x7fff001feda2 = 0xfe;
    *(uint8_t*)0x7fff001feda1 = 0xa4;
    *(uint64_t*)0x7fff001feda0 = v5069;

    // 0x14183bb45: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xd1;
    *(uint8_t*)0x7fff001fedf6 = 0x40;
    *(uint8_t*)0x7fff001fedf5 = 0x73;
    *(uint8_t*)0x7fff001fedf4 = 0xb3;
    *(uint8_t*)0x7fff001fedf3 = 0xf8;
    *(uint8_t*)0x7fff001fedf2 = 0xfe;
    *(uint8_t*)0x7fff001fedf1 = 0xa4;
    *(uint64_t*)0x7fff001fedf0 = v5224;

    // 0x14183bb86: cmp edx, eax
    *(bytes<0>*)<sym> = 0x167a3000;

    // 0x14183bb9c: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x157f09b2;

    // 0x14183bcc4: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v5714;

    // 0x14183bd5d: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v5882;

    // 0x14183bd9b: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0xa3;
    *(uint8_t*)0x7fff001fee0e = 0x71;
    *(uint8_t*)0x7fff001fee0d = 0xc8;
    *(uint8_t*)0x7fff001fee0c = 0xa7;
    *(uint8_t*)0x7fff001fee0b = 0x7e;
    *(uint8_t*)0x7fff001fee0a = 0x5e;
    *(uint8_t*)0x7fff001fee09 = 0x81;
    *(uint64_t*)0x7fff001fee08 = v5956;

    // 0x14183bea8: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6265;

    // 0x14183befc: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6372;

    // 0x14183bf51: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = t500;
    *(uint8_t*)0x7fff001fee2b = t500;

    // 0x14183bf9a: cmp r10, rcx
    *(bytes<0>*)<sym> = t501;

    // 0x14183bfb2: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = t502;
    *(uint8_t*)0x7fff001fee2c = t502;

    // 0x14183bfdb: movzx ecx, bl
    *(bytes<0>*)<sym> = t503;
    *(bytes<0>*)<sym> = t504;

    // 0x14183bfde: and r9d, ecx
    *(bytes<0>*)<sym> = t505;

    // 0x14183bfe1: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t506;
    *(uint8_t*)0x7fff001fedfe = t507;
    *(uint8_t*)0x7fff001fedfd = t508;
    *(uint8_t*)0x7fff001fedfc = t509;
    *(uint8_t*)0x7fff001fedfb = t510;
    *(uint8_t*)0x7fff001fedfa = t511;
    *(uint8_t*)0x7fff001fedf9 = t512;
    *(uint64_t*)0x7fff001fedf8 = v6626;

    // 0x14183bfef: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t513;
    *(uint8_t*)0x7fff001fedb6 = t514;
    *(uint8_t*)0x7fff001fedb5 = t515;
    *(uint8_t*)0x7fff001fedb4 = t516;
    *(uint8_t*)0x7fff001fedb3 = t517;
    *(uint8_t*)0x7fff001fedb2 = t518;
    *(uint8_t*)0x7fff001fedb1 = t519;
    *(uint64_t*)0x7fff001fedb0 = v6655;

    // 0x14183c06e: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0xfc;

    // 0x14183c087: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6847;

    // 0x14183c09c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3dd1e6b2cbe16848;

    // 0x14183c0a3: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14183c0e2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x6216beb7e22df3f9;

    // 0x14183c0eb: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v6962;

    // 0x14183c0ff: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6571;

    // 0x14183c13a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xbaa06f22d498728d;

    // 0x14183c144: mov dword ptr [rbp - 0xcc], esi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x14183c1f4: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7282;

    // 0x14183c220: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7335;

    // 0x14183c237: cmp r8, rcx
    *(bytes<0>*)<sym> = t520;

    // 0x14183c240: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v7376;

    // 0x14183c280: cmp r9, rcx
    *(bytes<0>*)<sym> = t521;

    // 0x14183c287: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = t522;
    *(uint8_t*)0x7fff001fee2f = t522;

    // 0x14183c2b7: mov edx, r14d
    *(bytes<0>*)<sym> = t523;

    // 0x14183c2d0: cmp r15, rcx
    *(bytes<0>*)<sym> = t524;

    // 0x14183c30e: mov qword ptr [rcx + r10], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xb6;
    *(uint64_t*)0x7fff001ff008 = v7603;

    // 0x14183c31c: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t525;
    *(uint8_t*)0x7fff001fecf6 = t526;
    *(uint8_t*)0x7fff001fecf5 = t527;
    *(uint8_t*)0x7fff001fecf4 = t528;
    *(uint8_t*)0x7fff001fecf3 = t529;
    *(uint8_t*)0x7fff001fecf2 = t530;
    *(uint8_t*)0x7fff001fecf1 = t531;
    *(uint64_t*)0x7fff001fecf0 = v7627;

    // 0x14183c363: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7717;

    // 0x14183c36d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t532;
    *(uint8_t*)0x7fff001fee16 = t533;
    *(uint8_t*)0x7fff001fee15 = t534;
    *(uint8_t*)0x7fff001fee14 = t535;
    *(uint8_t*)0x7fff001fee13 = t536;
    *(uint8_t*)0x7fff001fee12 = t537;
    *(uint8_t*)0x7fff001fee11 = t538;
    *(uint64_t*)0x7fff001fee10 = v7741;

    // 0x14183c3bd: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t539;
    *(uint8_t*)0x7fff001fee26 = t540;
    *(uint8_t*)0x7fff001fee25 = t541;
    *(uint8_t*)0x7fff001fee24 = t542;
    *(uint8_t*)0x7fff001fee23 = t543;
    *(uint8_t*)0x7fff001fee22 = t544;
    *(uint8_t*)0x7fff001fee21 = t545;
    *(uint64_t*)0x7fff001fee20 = v7816;

    // 0x14183c40e: mov qword ptr [r10], r15
    *(uint8_t*)0x7fff001fee47 = t546;
    *(uint8_t*)0x7fff001fee46 = t547;
    *(uint8_t*)0x7fff001fee45 = t548;
    *(uint8_t*)0x7fff001fee44 = t549;
    *(uint8_t*)0x7fff001fee43 = t550;
    *(uint8_t*)0x7fff001fee42 = t551;
    *(uint8_t*)0x7fff001fee41 = t552;
    *(uint64_t*)0x7fff001fee40 = v7749;

    // 0x14183c411: mov qword ptr [r10 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t553;
    *(uint8_t*)0x7fff001fee4e = t554;
    *(uint8_t*)0x7fff001fee4d = t555;
    *(uint8_t*)0x7fff001fee4c = t556;
    *(uint8_t*)0x7fff001fee4b = t557;
    *(uint8_t*)0x7fff001fee4a = t558;
    *(uint8_t*)0x7fff001fee49 = t559;
    *(uint64_t*)0x7fff001fee48 = v7963;

    // 0x14183c454: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7961;

    // 0x14183c468: mov qword ptr [r10 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t560;
    *(uint8_t*)0x7fff001fee76 = t561;
    *(uint8_t*)0x7fff001fee75 = t562;
    *(uint8_t*)0x7fff001fee74 = t563;
    *(uint8_t*)0x7fff001fee73 = t564;
    *(uint8_t*)0x7fff001fee72 = t565;
    *(uint8_t*)0x7fff001fee71 = t566;
    *(uint64_t*)0x7fff001fee70 = v8104;

    // 0x14183c486: mov eax, ecx
    *(bytes<0>*)<sym> = t567;

    // 0x14183c49f: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8183;

    // 0x14183c4a6: movzx edi, al
    *(bytes<0>*)<sym> = t568;
    *(bytes<0>*)<sym> = t569;

    // 0x14183c4e7: mov qword ptr [r15 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t570;
    *(uint8_t*)0x7fff001fee8e = t571;
    *(uint8_t*)0x7fff001fee8d = t572;
    *(uint8_t*)0x7fff001fee8c = t573;
    *(uint8_t*)0x7fff001fee8b = t574;
    *(uint8_t*)0x7fff001fee8a = t575;
    *(uint8_t*)0x7fff001fee89 = t576;
    *(uint64_t*)0x7fff001fee88 = v8274;

    // 0x14183c509: mov qword ptr [r15 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t577;
    *(uint8_t*)0x7fff001fee96 = t578;
    *(uint8_t*)0x7fff001fee95 = t579;
    *(uint8_t*)0x7fff001fee94 = t580;
    *(uint8_t*)0x7fff001fee93 = t581;
    *(uint8_t*)0x7fff001fee92 = t582;
    *(uint8_t*)0x7fff001fee91 = t583;
    *(uint64_t*)0x7fff001fee90 = v8318;

    // 0x14183c525: mov qword ptr [r15 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t584;
    *(uint8_t*)0x7fff001feece = t585;
    *(uint8_t*)0x7fff001feecd = t586;
    *(uint8_t*)0x7fff001feecc = t587;
    *(uint8_t*)0x7fff001feecb = t588;
    *(uint8_t*)0x7fff001feeca = t589;
    *(uint8_t*)0x7fff001feec9 = t590;
    *(uint64_t*)0x7fff001feec8 = v8353;

    // 0x14183c549: mov qword ptr [r15 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t591;
    *(uint8_t*)0x7fff001feeee = t592;
    *(uint8_t*)0x7fff001feeed = t593;
    *(uint8_t*)0x7fff001feeec = t594;
    *(uint8_t*)0x7fff001feeeb = t595;
    *(uint8_t*)0x7fff001feeea = t596;
    *(uint8_t*)0x7fff001feee9 = t597;
    *(uint64_t*)0x7fff001feee8 = v8382;

    // 0x14183c5d3: mov qword ptr [r15 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = t598;
    *(uint8_t*)0x7fff001fef1e = t599;
    *(uint8_t*)0x7fff001fef1d = t600;
    *(uint8_t*)0x7fff001fef1c = t601;
    *(uint8_t*)0x7fff001fef1b = t602;
    *(uint8_t*)0x7fff001fef1a = t603;
    *(uint8_t*)0x7fff001fef19 = t604;
    *(uint64_t*)0x7fff001fef18 = v8541;

    // 0x14183c5da: mov qword ptr [r15 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = t605;
    *(uint8_t*)0x7fff001fef26 = t606;
    *(uint8_t*)0x7fff001fef25 = t607;
    *(uint8_t*)0x7fff001fef24 = t608;
    *(uint8_t*)0x7fff001fef23 = t609;
    *(uint8_t*)0x7fff001fef22 = t610;
    *(uint8_t*)0x7fff001fef21 = t611;
    *(uint64_t*)0x7fff001fef20 = v8549;

    // 0x14183c651: mov qword ptr [r15 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t612;
    *(uint8_t*)0x7fff001fef2e = t613;
    *(uint8_t*)0x7fff001fef2d = t614;
    *(uint8_t*)0x7fff001fef2c = t615;
    *(uint8_t*)0x7fff001fef2b = t616;
    *(uint8_t*)0x7fff001fef2a = t617;
    *(uint8_t*)0x7fff001fef29 = t618;
    *(uint64_t*)0x7fff001fef28 = v8720;

    // 0x14183c68d: imul esi, r8d, 0x2d1fac81
    *(bytes<0>*)<sym> = t619;

    // 0x14183c6c1: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t620;
    *(uint8_t*)0x7fff001fef36 = t621;
    *(uint8_t*)0x7fff001fef35 = t622;
    *(uint8_t*)0x7fff001fef34 = t623;
    *(uint8_t*)0x7fff001fef33 = t624;
    *(uint8_t*)0x7fff001fef32 = t625;
    *(uint8_t*)0x7fff001fef31 = t626;
    *(uint64_t*)0x7fff001fef30 = v8857;

    // 0x14183c6e0: mov qword ptr [r15 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t627;
    *(uint8_t*)0x7fff001fef3e = t628;
    *(uint8_t*)0x7fff001fef3d = t629;
    *(uint8_t*)0x7fff001fef3c = t630;
    *(uint8_t*)0x7fff001fef3b = t631;
    *(uint8_t*)0x7fff001fef3a = t632;
    *(uint8_t*)0x7fff001fef39 = t633;
    *(uint64_t*)0x7fff001fef38 = v8892;

    // 0x14183c6fc: mov qword ptr [r15 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t634;
    *(uint8_t*)0x7fff001fef46 = t635;
    *(uint8_t*)0x7fff001fef45 = t636;
    *(uint8_t*)0x7fff001fef44 = t637;
    *(uint8_t*)0x7fff001fef43 = t638;
    *(uint8_t*)0x7fff001fef42 = t639;
    *(uint8_t*)0x7fff001fef41 = t640;
    *(uint64_t*)0x7fff001fef40 = v8927;

    // 0x14183c720: mov qword ptr [r15 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t641;
    *(uint8_t*)0x7fff001fef66 = t642;
    *(uint8_t*)0x7fff001fef65 = t643;
    *(uint8_t*)0x7fff001fef64 = t644;
    *(uint8_t*)0x7fff001fef63 = t645;
    *(uint8_t*)0x7fff001fef62 = t646;
    *(uint8_t*)0x7fff001fef61 = t647;
    *(uint64_t*)0x7fff001fef60 = v8956;

    // 0x14183c73f: mov qword ptr [r15 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t648;
    *(uint8_t*)0x7fff001fef96 = t649;
    *(uint8_t*)0x7fff001fef95 = t650;
    *(uint8_t*)0x7fff001fef94 = t651;
    *(uint8_t*)0x7fff001fef93 = t652;
    *(uint8_t*)0x7fff001fef92 = t653;
    *(uint8_t*)0x7fff001fef91 = t654;
    *(uint64_t*)0x7fff001fef90 = v8991;

    // 0x14183c75a: mov qword ptr [r15 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t655;
    *(uint8_t*)0x7fff001fef9e = t656;
    *(uint8_t*)0x7fff001fef9d = t657;
    *(uint8_t*)0x7fff001fef9c = t658;
    *(uint8_t*)0x7fff001fef9b = t659;
    *(uint8_t*)0x7fff001fef9a = t660;
    *(uint8_t*)0x7fff001fef99 = t661;
    *(uint64_t*)0x7fff001fef98 = v9026;

    // 0x14183c7d2: mov qword ptr [r15 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t662;
    *(uint8_t*)0x7fff001fefb6 = t663;
    *(uint8_t*)0x7fff001fefb5 = t664;
    *(uint8_t*)0x7fff001fefb4 = t665;
    *(uint8_t*)0x7fff001fefb3 = t666;
    *(uint8_t*)0x7fff001fefb2 = t667;
    *(uint8_t*)0x7fff001fefb1 = t668;
    *(uint64_t*)0x7fff001fefb0 = v9176;

    // 0x14183c819: mov qword ptr [r15 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t669;
    *(uint8_t*)0x7fff001fefde = t670;
    *(uint8_t*)0x7fff001fefdd = t671;
    *(uint8_t*)0x7fff001fefdc = t672;
    *(uint8_t*)0x7fff001fefdb = t673;
    *(uint8_t*)0x7fff001fefda = t674;
    *(uint8_t*)0x7fff001fefd9 = t675;
    *(uint64_t*)0x7fff001fefd8 = v9247;

    // 0x14183c85b: mov qword ptr [r15 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t676;
    *(uint8_t*)0x7fff001fefe6 = t677;
    *(uint8_t*)0x7fff001fefe5 = t678;
    *(uint8_t*)0x7fff001fefe4 = t679;
    *(uint8_t*)0x7fff001fefe3 = t680;
    *(uint8_t*)0x7fff001fefe2 = t681;
    *(uint8_t*)0x7fff001fefe1 = t682;
    *(uint64_t*)0x7fff001fefe0 = v9319;

    // 0x14183c88c: mov qword ptr [r15 + 0x1a8], rsi
    *(uint8_t*)0x7fff001fefef = t683;
    *(uint8_t*)0x7fff001fefee = t684;
    *(uint8_t*)0x7fff001fefed = t685;
    *(uint8_t*)0x7fff001fefec = t686;
    *(uint8_t*)0x7fff001fefeb = t687;
    *(uint8_t*)0x7fff001fefea = t688;
    *(uint8_t*)0x7fff001fefe9 = t689;
    *(uint64_t*)0x7fff001fefe8 = v9372;

    // 0x1403ff4e9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xf4;
    *(uint64_t*)0x7fff001fee38 = 0x1403ff4ee;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    *(bytes<0>*)<sym> = t690;

    // 0x1403ff4f6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xf4;
    *(uint64_t*)0x7fff001feff8 = 0x1403ff4fa;

    // 0x14000b67c: push rsi
    *(uint8_t*)0x7fff001feff7 = t691;
    *(uint8_t*)0x7fff001feff6 = t692;
    *(uint8_t*)0x7fff001feff5 = t693;
    *(uint8_t*)0x7fff001feff4 = t694;
    *(uint8_t*)0x7fff001feff3 = t695;
    *(uint8_t*)0x7fff001feff2 = t696;
    *(uint8_t*)0x7fff001feff1 = t697;
    *(uint64_t*)0x7fff001feff0 = v9577;

    // 0x14000b67d: push rbx
    *(uint8_t*)0x7fff001fefef = t698;
    *(uint8_t*)0x7fff001fefee = t699;
    *(uint8_t*)0x7fff001fefed = t700;
    *(uint8_t*)0x7fff001fefec = t701;
    *(uint8_t*)0x7fff001fefeb = t702;
    *(uint8_t*)0x7fff001fefea = t703;
    *(uint8_t*)0x7fff001fefe9 = t704;
    *(uint64_t*)0x7fff001fefe8 = v9608;

    // 0x14000b6f3: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0xb6;
    *(uint64_t*)0x7fff001fefb8 = 0x14000b6f5;

    // 0xc255d0635949f668: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0xc255d0635949f66a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0xc255d0635949f66c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0xc255d0635949f66e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0xc255d0635949f670: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0xc255d0635949f672: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0xc255d0635949f674: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0xc255d0635949f676: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0xc255d0635949f678: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0xc255d0635949f67a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0xc255d0635949f67c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0xc255d0635949f67e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0xc255d0635949f680: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0xc255d0635949f682: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0xc255d0635949f684: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0xc255d0635949f686: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0xc255d0635949f688: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0xc255d0635949f68a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0xc255d0635949f68c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0xc255d0635949f68e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0xc255d0635949f690: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0xc255d0635949f692: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0xc255d0635949f694: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0xc255d0635949f696: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0xc255d0635949f698: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0xc255d0635949f69a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0xc255d0635949f69c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0xc255d0635949f69e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0xc255d0635949f6a0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0xc255d0635949f6a2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0xc255d0635949f6a4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0xc255d0635949f6a6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0xc255d0635949f6a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0xc255d0635949f6aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0xc255d0635949f6ac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0xc255d0635949f6ae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0xc255d0635949f6b0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0xc255d0635949f6b2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0xc255d0635949f6b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0xc255d0635949f6b6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0xc255d0635949f6b8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0xc255d0635949f6ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0xc255d0635949f6bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;
```
