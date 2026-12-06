# Devirtualized pseudocode — chain driver_14043eac4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043eac4` |
| seed | `0x58053f5e33419759` |
| insns_emulated | `3823` |
| expected_insns | `1283` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x135c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1209 |
| raw mem_writes | 6310 |
| stmts after lifting | 2647 |
| constant-only writes before fold | 1303 |
| constant-only writes after fold  | 1303 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 728 |
| CSE duplicate RHS avoided | 84 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.65 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff0f0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x135e
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2818)
    t2 = (v2848 * v2826)
    t3 = (v2945 - v2850)
    t4 = (v2961 + v2850)
    t5 = (v2969 + v2984)
    t6 = (v3196 * v2854)
    t7 = (v3206 - v3200)
    t8 = (v3224 + v3200)
    t9 = (v3232 + v3240)
   t10 = (v3441 * v3204)
   t11 = (v3459 + v3467)
   t12 = (v3492 - v3479)
   t13 = (v3508 + v3500)
   t14 = (v3128 - v3520)
   t15 = (v3535 + v3527)
   t16 = (v3547 + v3566)
   t17 = (v3479 + v3578)
   t18 = (v3622 * v3204)
   t19 = (v3628 - v3624)
   t20 = (v3648 + v3624)
   t21 = (v3656 + v3644)
   t22 = (v3726 * v3204)
   t23 = (v3793 + v3801)
   t24 = (v3834 - v3828)
   t25 = (v3850 + v3842)
   t26 = (v3860 + v3828)
   t27 = (v3868 + v3876)
   t28 = (v3903 - v3905)
   t29 = (v3943 * v3905)
   t30 = (v3949 & v3945)
   t31 = (v3958 & v3960)
   t32 = (v3976 >> 0x22)
   t33 = zext<?>(v3993)
   t34 = (v3994 << 0x22)
   t35 = (v4002 | v3962)
   t36 = (v4016 - v4009)
   t37 = (v4053 * v3805)
   t38 = (v4088 + v4096)
   t39 = (v4114 - v4108)
   t40 = (v4130 + v4122)
   t41 = (v4142 + v4108)
   t42 = (v4150 + v4160)
   t43 = (v4278 & v4286)
   t44 = zext<?>(v4346)
   t45 = (v4347 << 0x22)
   t46 = (v4364 | v4288)
   t47 = (v4355 - v4371)
   t48 = (v4399 - v4371)
   t49 = (v4407 - v4386)
   t50 = (v4423 + v4415)
   t51 = (v4433 * v3130)
   t52 = zext<?>(v4448)
   t53 = zext<?>(v4497)
   t54 = zext<?>(v4505)
   t55 = zext<?>(v4531)
   t56 = zext<?>(v4547)
   t57 = concat(0x0, (((~(v4581) & ~(v4585)) == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v4606)
   t59 = zext<?>(v4617)
   t60 = zext<?>(v4641)
   t61 = zext<?>(v4649)
   t62 = zext<?>(v4657)
   t63 = zext<?>(v4672)
   t64 = zext<?>(v4675)
   t65 = concat(0x0, (((~(v4692) & ~(v4696)) == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v4700)
   t67 = concat(extract<63:8>(v4701), ((v4714 == 1) ? 0x1 : 0x0))
   t68 = concat(0x0, ((((~(v4581) & ~(v4585)) == 1) ? 0x1 : 0x0) & ((v4714 == 1) ? 0x1 : 0x0)))
   t69 = concat(0x0, (((((~(v4581) & ~(v4585)) == 1) ? 0x1 : 0x0) & ((v4714 == 1) ? 0x1 : 0x0)) | (((~(v4692) & ~(v4696)) == 1) ? 0x1 : 0x0)))
   t70 = concat(extract<63:8>(v4701), 0x0)
   t71 = concat(extract<63:8>(v4618), 0x1)
   t72 = concat(extract<63:8>(v4676), extract<7:0>(v4675))
   t73 = concat(extract<63:8>(v4676), (extract<7:0>(v4675) + (((((~(v4581) & ~(v4585)) == 1) ? 0x1 : 0x0) & ((v4714 == 1) ? 0x1 : 0x0)) | (((~(v4692) & ~(v4696)) == 1) ? 0x1 : 0x0))))
   t74 = zext<?>(v4814)
   t75 = zext<?>(v4817)
   t76 = zext<?>(v4825)
   t77 = zext<?>(v4833)
   t78 = zext<?>(v4852)
   t79 = zext<?>(v4861)
   t80 = zext<?>(v4874)
   t81 = (v4925 * v3011)
   t82 = (v4933 ^ v4931)
   t83 = (v4937 * v4931)
   t84 = (v4948 >> 0x3c)
   t85 = (v4974 >> 0x8)
   t86 = zext<?>(v4985)
   t87 = (v4978 >> (zext<64>(extract<7:0>(v4950)) & 0x3f))
   t88 = (v5007 ^ v5005)
   t89 = (v5011 * v5005)
   t90 = (v5022 >> 0x3c)
   t91 = (v5031 >> 0x8)
   t92 = zext<?>(v5042)
   t93 = (v5035 >> (zext<64>(extract<7:0>(v5024)) & 0x3f))
   t94 = (v4988 ^ v4944)
   t95 = (v5052 * v4931)
   t96 = (v5045 ^ v5018)
   t97 = (v5063 * v5005)
   t98 = (v5070 ^ v5059)
   t99 = (v5081 ^ v5074)
  t100 = concat(0x0, ((v5095 == 0) ? 0x1 : 0x0))
  t101 = (v5112 ^ v5110)
  t102 = (v5114 * v5110)
  t103 = (v5125 >> 0x3c)
  t104 = (v5134 >> 0x8)
  t105 = zext<?>(v5145)
  t106 = (v5138 >> (zext<64>(extract<7:0>(v5127)) & 0x3f))
  t107 = (v4386 + v4371)
  t108 = (v5148 ^ v5121)
  t109 = (v5166 * v5110)
  t110 = (v5173 ^ v5059)
  t111 = (v5184 ^ v5177)
  t112 = concat(0x0, ((v5198 == 0) ? 0x1 : 0x0))
  t113 = (v5193 | v5090)
  t114 = concat(0x0, ((v5225 == 1) ? 0x1 : 0x0))
  t115 = (v5231 ^ v5229)
  t116 = (v5246 * v5229)
  t117 = (v5257 >> 0x3c)
  t118 = (v5266 >> 0x8)
  t119 = zext<?>(v5277)
  t120 = (v5270 >> (zext<64>(extract<7:0>(v5259)) & 0x3f))
  t121 = (v5280 ^ v5253)
  t122 = (v5287 * v5229)
  t123 = (v5294 ^ v5059)
  t124 = concat(0x0, ((v5320 == 0) ? 0x1 : 0x0))
  t125 = concat(0x0, ((v5320 == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v5339)
  t127 = (v4997 * v5340)
  t128 = (v5370 - v5347)
  t129 = (v5347 + v5368)
  t130 = (v5417 - v5364)
  t131 = (v5487 * v3204)
  t132 = (v5499 + v5495)
  t133 = (v5458 * v5351)
  t134 = (v5507 - v5515)
  t135 = (v5527 + v5519)
  t136 = (v5554 + v5515)
  t137 = (v5546 - v5515)
  t138 = (v5556 + v5574)
  t139 = (v5564 - v5574)
  t140 = (v5605 + v5597)
  t141 = (v5626 - v5628)
  t142 = (v5630 + v5617)
  t143 = (v5646 + v5638)
  t144 = (v5656 + v5628)
  t145 = -(v5660)
  t146 = (v5676 + v5660)
  t147 = (v5703 ^ v5701)
  t148 = (v5705 * v5701)
  t149 = (v5716 >> 0x3c)
  t150 = (v5725 >> 0x8)
  t151 = zext<?>(v5736)
  t152 = (v5729 >> (zext<64>(extract<7:0>(v5718)) & 0x3f))
  t153 = (v5739 ^ v5712)
  t154 = (v5746 * v5701)
  t155 = (v5757 ^ v5059)
  t156 = (v5908 + v5812)
  t157 = zext<?>(v6137)
  t158 = (v5910 * v6145)
  t159 = (v6404 - v6378)
  t160 = (v6414 + v6378)
  t161 = (v6618 - v6610)
  t162 = (v6628 + v6620)
  t163 = concat(extract<63:8>(v6650), (extract<7:0>(v2818) & 0x1))
  t164 = zext<?>(v6660)
  t165 = (v6674 - v6642)
  t166 = (v6676 * v6661)
  t167 = (v6747 - v6642)
  t168 = (v6749 - v6688)
  t169 = (v6642 + v6831)
  t170 = (v6833 + v6688)
  t171 = (v6835 + v6867)
  t172 = (v7175 - v6642)
  t173 = (v7177 - v6688)
  t174 = (v7185 - v6867)
  t175 = (v7201 + v7193)
  t176 = (v7238 - v7245)
  t177 = (v7255 + v7247)
  t178 = (v7257 * v7303)
  t179 = (v7295 - v7305)
  t180 = (v3143 + v3907)
  t181 = (v7321 - v7305)
  t182 = (v7305 + v7317)
  t183 = (v7323 - v7317)
  t184 = (v7349 - v7331)
  t185 = (v7331 + v7245)
  t186 = (v7376 * v7369)
  t187 = (v7347 - v7378)
  t188 = (v7351 - v7378)
  t189 = (v7359 + v7378)
  t190 = (v7401 - v7419)
  t191 = (v7409 + v7419)
  t192 = (v7439 + v7431)
  t193 = (v7481 - v7474)
  t194 = (v7491 + v7483)
  t195 = (v7521 * v7493)
  t196 = (v7551 - v7528)
  t197 = (v7567 + v7559)
  t198 = (v7493 - v7528)
  t199 = (v7528 + v7474)
  t200 = (v7577 - v7593)
  t201 = (v7585 + v7593)
  t202 = (v7613 + v7605)
  t203 = (v7693 ^ v7689)
  t204 = (v7695 * v7689)
  t205 = (v7706 >> 0x3c)
  t206 = (v7715 >> 0x8)
  t207 = zext<?>(v7728)
  t208 = (v7721 >> (zext<64>(extract<7:0>(v7708)) & 0x3f))
  t209 = (v7763 ^ v7761)
  t210 = (v7765 * v7761)
  t211 = (v7776 >> 0x3c)
  t212 = (v7785 >> 0x8)
  t213 = zext<?>(v7798)
  t214 = (v7791 >> (zext<64>(extract<7:0>(v7778)) & 0x3f))
  t215 = zext<?>(v7808)
  t216 = zext<?>(v7816)
  t217 = zext<?>(v7821)
  t218 = zext<?>(v7829)
  t219 = zext<?>(v7834)
  t220 = zext<?>(v7844)
  t221 = zext<?>(v7854)
  t222 = zext<?>(v7862)
  t223 = zext<?>(v7871)
  t224 = zext<?>(v7876)
  t225 = zext<?>(v7885)
  t226 = concat(extract<63:8>(v7852), (extract<7:0>(v7834) ^ 0x69))
  t227 = concat(extract<63:8>(v7852), ((extract<7:0>(v7834) ^ 0x69) + 0x29))
  t228 = zext<?>(v7910)
  t229 = zext<?>(v7915)
  t230 = zext<?>(v7925)
  t231 = zext<?>(v7936)
  t232 = zext<?>(v7946)
  t233 = zext<?>(v7954)
  t234 = (v7962 * v7955)
  t235 = zext<?>(v7972)
  t236 = zext<?>(v7980)
  t237 = (v7964 - v3089)
  t238 = (v7993 * v7303)
  t239 = zext<?>(v8016)
  t240 = (v8049 >> 0x16)
  t241 = zext<?>(v8058)
  t242 = zext<?>(v8061)
  t243 = concat(0x0, (((~(v8078) & ~(v8082)) == 1) ? 0x1 : 0x0))
  t244 = concat(0x0, (((~(v8095) & ~(v8099)) == 1) ? 0x1 : 0x0))
  t245 = zext<?>(v8103)
  t246 = zext<?>(v8114)
  t247 = zext<?>(v8122)
  t248 = zext<?>(v8131)
  t249 = zext<?>(v8140)
  t250 = (v8132 << 0x16)
  t251 = (v7970 >> 0x2c)
  t252 = zext<?>(v8178)
  t253 = concat(0x0, (((~(v8195) & ~(v8199)) == 1) ? 0x1 : 0x0))
  t254 = zext<?>(v8203)
  t255 = concat(0x0, ((v8224 == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v8228)
  t257 = zext<?>(v8236)
  t258 = concat(0x0, (((~(v8253) & ~(v8257)) == 1) ? 0x1 : 0x0))
  t259 = zext<?>(v8315)
  t260 = zext<?>(v8324)
  t261 = concat(0x0, ((v8345 == 1) ? 0x1 : 0x0))
  t262 = zext<?>(v8349)
  t263 = zext<?>(v8357)
  t264 = zext<?>(v8365)
  t265 = zext<?>(v8374)
  t266 = zext<?>(v8383)
  t267 = zext<?>(v8392)
  t268 = (v8401 & v8155)
  t269 = (v8393 << 0x2c)
  t270 = (v8001 + v8417)
  t271 = (v8403 - v8419)
  t272 = (v8421 + v8410)
  t273 = -(v8417)
  t274 = (v8419 + v8449)
  t275 = (v8439 - v8001)
  t276 = (v8001 + v8449)
  t277 = (v8461 - v8449)
  t278 = -(v8469)
  t279 = (v8479 * v8487)
  t280 = (v8453 + v8489)
  t281 = (v8471 - v8489)
  t282 = (v8511 + v8493)
  t283 = (v8546 | v8447)
  t284 = (v8555 | v8548)
  t285 = (v8564 | v5097)
  t286 = (v8566 | v8557)
  t287 = (v8617 * v8536)
  t288 = (v8630 - v8626)
  t289 = (v8640 + v8632)
  t290 = (v8650 + v8626)
  t291 = (v8652 + v8662)
  t292 = (v8685 | v8573)
  t293 = (v8706 * v8699)
  t294 = (v8712 + v8708)
  t295 = (v8714 * v3115)
  t296 = zext<?>(v8756)
  t297 = zext<?>(v8761)
  t298 = zext<?>(v8764)
  t299 = zext<?>(v8792)
  t300 = zext<?>(v8811)
  t301 = zext<?>(v8819)
  t302 = (v8827 * v8820)
  t303 = (v8833 * v8820)
  t304 = (v8839 + v8835)
  t305 = (v8841 * v8849)
  t306 = (v8835 - v8851)
  t307 = (v8863 + v3130)
  t308 = (v8855 - v8889)
  t309 = (v8893 - v8851)
  t310 = (v8851 + v8829)
  t311 = (v8881 - v8889)
  t312 = (v8909 + v8889)
  t313 = (v8933 * v8917)
  t314 = (v8901 - v8935)
  t315 = (v8917 - v8935)
  t316 = (v8925 + v8935)
  t317 = (v8947 - v8965)
  t318 = (v8955 + v8965)
  t319 = (v9010 + v5805)
  t320 = (v9012 * v8849)
  t321 = (v9026 - v9020)
  t322 = (v9036 + v9028)
  t323 = (v9058 - v9050)
  t324 = (v9060 * v8544)
  t325 = (v9072 - v9050)
  t326 = (v9074 - v9068)
  t327 = (v9092 + v9090)
  t328 = (v9050 + v2998)
  t329 = (v9102 + v9068)
  t330 = (v9118 + v9110)
  t331 = (v9151 * v9024)
  t332 = (v9157 * v9024)
  t333 = (v9163 + v9159)
  t334 = (v9159 - v9173)
  t335 = (v9185 + v9177)
  t336 = (v9207 + v9199)
  t337 = (v9209 * v8544)
  t338 = (v9199 - v9217)
  t339 = (v9229 + v9221)
  t340 = (v9221 - v9239)
  t341 = (v9251 + v9243)
  t342 = (v9153 + v3076)
  t343 = (v9265 + v9173)
  t344 = (v9281 + v9217)
  t345 = (v9289 + v9239)
  t346 = (v9313 + v9305)
  t347 = (v9315 + v7215)
  t348 = extract<63:56>(v2048)
  t349 = extract<55:48>(v2048)
  t350 = extract<47:40>(v2048)
  t351 = extract<39:32>(v2048)
  t352 = extract<31:24>(v2048)
  t353 = extract<23:16>(v2048)
  t354 = extract<15:8>(v2048)
  t355 = extract<63:56>(v2050)
  t356 = extract<55:48>(v2050)
  t357 = extract<47:40>(v2050)
  t358 = extract<39:32>(v2050)
  t359 = extract<31:24>(v2050)
  t360 = extract<23:16>(v2050)
  t361 = extract<15:8>(v2050)
  t362 = extract<63:56>(v2054)
  t363 = extract<55:48>(v2054)
  t364 = extract<47:40>(v2054)
  t365 = extract<39:32>(v2054)
  t366 = extract<31:24>(v2054)
  t367 = extract<23:16>(v2054)
  t368 = extract<15:8>(v2054)
  t369 = extract<63:56>(v2058)
  t370 = extract<55:48>(v2058)
  t371 = extract<47:40>(v2058)
  t372 = extract<39:32>(v2058)
  t373 = extract<31:24>(v2058)
  t374 = extract<23:16>(v2058)
  t375 = extract<15:8>(v2058)
  t376 = extract<63:56>(v2056)
  t377 = extract<55:48>(v2056)
  t378 = extract<47:40>(v2056)
  t379 = extract<39:32>(v2056)
  t380 = extract<31:24>(v2056)
  t381 = extract<23:16>(v2056)
  t382 = extract<15:8>(v2056)
  t383 = extract<63:56>(v2051)
  t384 = extract<55:48>(v2051)
  t385 = extract<47:40>(v2051)
  t386 = extract<39:32>(v2051)
  t387 = extract<31:24>(v2051)
  t388 = extract<23:16>(v2051)
  t389 = extract<15:8>(v2051)
  t390 = extract<63:56>(v2053)
  t391 = extract<55:48>(v2053)
  t392 = extract<47:40>(v2053)
  t393 = extract<39:32>(v2053)
  t394 = extract<31:24>(v2053)
  t395 = extract<23:16>(v2053)
  t396 = extract<15:8>(v2053)
  t397 = extract<63:56>(v2055)
  t398 = extract<55:48>(v2055)
  t399 = extract<47:40>(v2055)
  t400 = extract<39:32>(v2055)
  t401 = extract<31:24>(v2055)
  t402 = extract<23:16>(v2055)
  t403 = extract<15:8>(v2055)
  t404 = extract<63:56>(v2057)
  t405 = extract<55:48>(v2057)
  t406 = extract<47:40>(v2057)
  t407 = extract<39:32>(v2057)
  t408 = extract<31:24>(v2057)
  t409 = extract<23:16>(v2057)
  t410 = extract<15:8>(v2057)
  t411 = extract<63:56>(v2403)
  t412 = extract<55:48>(v2403)
  t413 = extract<47:40>(v2403)
  t414 = extract<39:32>(v2403)
  t415 = extract<31:24>(v2403)
  t416 = extract<23:16>(v2403)
  t417 = extract<15:8>(v2403)
  t418 = extract<63:56>(v2059)
  t419 = extract<55:48>(v2059)
  t420 = extract<47:40>(v2059)
  t421 = extract<39:32>(v2059)
  t422 = extract<31:24>(v2059)
  t423 = extract<23:16>(v2059)
  t424 = extract<15:8>(v2059)
  t425 = extract<63:56>(v2049)
  t426 = extract<55:48>(v2049)
  t427 = extract<47:40>(v2049)
  t428 = extract<39:32>(v2049)
  t429 = extract<31:24>(v2049)
  t430 = extract<23:16>(v2049)
  t431 = extract<15:8>(v2049)
  t432 = extract<63:56>(v2794)
  t433 = extract<55:48>(v2794)
  t434 = extract<47:40>(v2794)
  t435 = extract<39:32>(v2794)
  t436 = extract<31:24>(v2794)
  t437 = extract<23:16>(v2794)
  t438 = extract<15:8>(v2794)
  t439 = (extract<31:0>(v2794) >> 0x1f)
  t440 = extract<63:56>(v3011)
  t441 = extract<55:48>(v3011)
  t442 = extract<47:40>(v3011)
  t443 = extract<39:32>(v3011)
  t444 = extract<31:24>(v3011)
  t445 = extract<23:16>(v3011)
  t446 = extract<15:8>(v3011)
  t447 = extract<63:56>(v3024)
  t448 = extract<55:48>(v3024)
  t449 = extract<47:40>(v3024)
  t450 = extract<39:32>(v3024)
  t451 = extract<31:24>(v3024)
  t452 = extract<23:16>(v3024)
  t453 = extract<15:8>(v3024)
  t454 = extract<63:56>(v3050)
  t455 = extract<55:48>(v3050)
  t456 = extract<47:40>(v3050)
  t457 = extract<39:32>(v3050)
  t458 = extract<31:24>(v3050)
  t459 = extract<23:16>(v3050)
  t460 = extract<15:8>(v3050)
  t461 = extract<63:56>(v3063)
  t462 = extract<55:48>(v3063)
  t463 = extract<47:40>(v3063)
  t464 = extract<39:32>(v3063)
  t465 = extract<31:24>(v3063)
  t466 = extract<23:16>(v3063)
  t467 = extract<15:8>(v3063)
  t468 = extract<63:56>(v3089)
  t469 = extract<55:48>(v3089)
  t470 = extract<47:40>(v3089)
  t471 = extract<39:32>(v3089)
  t472 = extract<31:24>(v3089)
  t473 = extract<23:16>(v3089)
  t474 = extract<15:8>(v3089)
  t475 = extract<63:56>(v3115)
  t476 = extract<55:48>(v3115)
  t477 = extract<47:40>(v3115)
  t478 = extract<39:32>(v3115)
  t479 = extract<31:24>(v3115)
  t480 = extract<23:16>(v3115)
  t481 = extract<15:8>(v3115)
  t482 = extract<63:56>(v3130)
  t483 = extract<55:48>(v3130)
  t484 = extract<47:40>(v3130)
  t485 = extract<39:32>(v3130)
  t486 = extract<31:24>(v3130)
  t487 = extract<23:16>(v3130)
  t488 = extract<15:8>(v3130)
  t489 = extract<63:56>(v3143)
  t490 = extract<55:48>(v3143)
  t491 = extract<47:40>(v3143)
  t492 = extract<39:32>(v3143)
  t493 = extract<31:24>(v3143)
  t494 = extract<23:16>(v3143)
  t495 = extract<15:8>(v3143)
  t496 = extract<63:56>(v3570)
  t497 = extract<55:48>(v3570)
  t498 = extract<47:40>(v3570)
  t499 = extract<39:32>(v3570)
  t500 = extract<31:24>(v3570)
  t501 = extract<23:16>(v3570)
  t502 = extract<15:8>(v3570)
  t503 = extract<63:56>(v3204)
  t504 = extract<55:48>(v3204)
  t505 = extract<47:40>(v3204)
  t506 = extract<39:32>(v3204)
  t507 = extract<31:24>(v2818)
  t508 = extract<23:16>(v2818)
  t509 = extract<15:8>(v2818)
  t510 = extract<63:56>(v3907)
  t511 = extract<55:48>(v3907)
  t512 = extract<47:40>(v3907)
  t513 = extract<39:32>(v3907)
  t514 = extract<31:24>(v3907)
  t515 = extract<23:16>(v3907)
  t516 = extract<15:8>(v3907)
  t517 = extract<63:56>((v3143 + v3907))
  t518 = extract<55:48>((v3143 + v3907))
  t519 = extract<47:40>((v3143 + v3907))
  t520 = extract<39:32>((v3143 + v3907))
  t521 = extract<31:24>((v3143 + v3907))
  t522 = extract<23:16>((v3143 + v3907))
  t523 = extract<15:8>((v3143 + v3907))
  t524 = (v3962 - v3951)
  t525 = (extract<31:0>(v3978) + zext<?>(v3987))
  t526 = (v4288 - v3951)
  t527 = (extract<31:0>(v3978) + zext<?>(v4340))
  t528 = extract<31:0>(v4435)
  t529 = extract<63:56>(v4471)
  t530 = extract<55:48>(v4471)
  t531 = extract<47:40>(v4471)
  t532 = extract<39:32>(v4471)
  t533 = extract<31:24>(v4471)
  t534 = extract<23:16>(v4471)
  t535 = extract<15:8>(v4471)
  t536 = (v4448 & 0x7fff)
  t537 = extract<31:0>(v4451)
  t538 = extract<63:56>(v4451)
  t539 = extract<55:48>(v4451)
  t540 = extract<47:40>(v4451)
  t541 = extract<39:32>(v4451)
  t542 = extract<31:24>(v4451)
  t543 = extract<23:16>(v4451)
  t544 = extract<15:8>(v4451)
  t545 = (v4531 >> 0xf)
  t546 = -(extract<15:0>(v4497))
  t547 = (v4547 + extract<31:0>(v4587))
  t548 = (v4606 & 0x7fff)
  t549 = (0x7fff & v4606)
  t550 = (v4606 << 0xf)
  t551 = (v4649 | v4505)
  t552 = extract<31:0>(v4534)
  t553 = (v4672 >> 0x1e)
  t554 = -(extract<15:0>(v4617))
  t555 = (v4700 & 0x7fff)
  t556 = (extract<7:0>(v4675) + (((((~(v4581) & ~(v4585)) == 1) ? 0x1 : 0x0) & ((v4714 == 1) ? 0x1 : 0x0)) | (((~(v4692) & ~(v4696)) == 1) ? 0x1 : 0x0)))
  t557 = zext<?>(v4813)
  t558 = (v4814 << 0x1e)
  t559 = (v4657 & 0x3fffffff)
  t560 = (v4825 | v4817)
  t561 = (0xa1b22b1f - v4833)
  t562 = (v4852 + 0x5e56d554)
  t563 = (v4861 + v4833)
  t564 = extract<31:0>(v4950)
  t565 = extract<31:0>(v5024)
  t566 = extract<31:0>(v5127)
  t567 = extract<31:24>(v4874)
  t568 = extract<23:16>(v4874)
  t569 = extract<15:8>(v4874)
  t570 = extract<7:0>(v4874)
  t571 = extract<63:56>(v5009)
  t572 = extract<55:48>(v5009)
  t573 = extract<47:40>(v5009)
  t574 = extract<39:32>(v5009)
  t575 = extract<31:24>(v5009)
  t576 = extract<23:16>(v5009)
  t577 = extract<15:8>(v5009)
  t578 = extract<31:0>(v5259)
  t579 = (v5298 - v5305)
  t580 = (extract<31:0>(v5337) & extract<31:0>(v5227))
  t581 = extract<63:56>(v5340)
  t582 = extract<55:48>(v5340)
  t583 = extract<47:40>(v5340)
  t584 = extract<39:32>(v5340)
  t585 = extract<31:24>(v5339)
  t586 = extract<23:16>(v5339)
  t587 = extract<15:8>(v5339)
  t588 = extract<63:56>(v5578)
  t589 = extract<55:48>(v5578)
  t590 = extract<47:40>(v5578)
  t591 = extract<39:32>(v5578)
  t592 = extract<31:24>(v5578)
  t593 = extract<23:16>(v5578)
  t594 = extract<15:8>(v5578)
  t595 = extract<63:56>(v5682)
  t596 = extract<55:48>(v5682)
  t597 = extract<47:40>(v5682)
  t598 = extract<39:32>(v5682)
  t599 = extract<31:24>(v5682)
  t600 = extract<23:16>(v5682)
  t601 = extract<15:8>(v5682)
  t602 = extract<31:0>(v5718)
  t603 = extract<63:56>(v5805)
  t604 = extract<55:48>(v5805)
  t605 = extract<47:40>(v5805)
  t606 = extract<39:32>(v5805)
  t607 = extract<31:24>(v5805)
  t608 = extract<23:16>(v5805)
  t609 = extract<15:8>(v5805)
  t610 = extract<63:56>(v5893)
  t611 = extract<55:48>(v5893)
  t612 = extract<47:40>(v5893)
  t613 = extract<39:32>(v5893)
  t614 = extract<31:24>(v5893)
  t615 = extract<23:16>(v5893)
  t616 = extract<15:8>(v5893)
  t617 = (0x1 & v5339)
  t618 = extract<63:56>(v6138)
  t619 = extract<55:48>(v6138)
  t620 = extract<47:40>(v6138)
  t621 = extract<39:32>(v6138)
  t622 = extract<31:24>(v6137)
  t623 = extract<23:16>(v6137)
  t624 = extract<15:8>(v6137)
  t625 = (extract<7:0>(v2818) & 0x1)
  t626 = zext<?>(v6659)
  t627 = extract<63:56>(v6661)
  t628 = extract<55:48>(v6661)
  t629 = extract<47:40>(v6661)
  t630 = extract<39:32>(v6661)
  t631 = extract<31:24>(v6660)
  t632 = extract<23:16>(v6660)
  t633 = extract<15:8>(v6660)
  t634 = extract<63:56>(v6688)
  t635 = extract<55:48>(v6688)
  t636 = extract<47:40>(v6688)
  t637 = extract<39:32>(v6688)
  t638 = extract<31:24>(v6688)
  t639 = extract<23:16>(v6688)
  t640 = extract<15:8>(v6688)
  t641 = extract<63:56>(v6951)
  t642 = extract<55:48>(v6951)
  t643 = extract<47:40>(v6951)
  t644 = extract<39:32>(v6951)
  t645 = extract<31:24>(v6951)
  t646 = extract<23:16>(v6951)
  t647 = extract<15:8>(v6951)
  t648 = extract<63:56>(v7215)
  t649 = extract<55:48>(v7215)
  t650 = extract<47:40>(v7215)
  t651 = extract<39:32>(v7215)
  t652 = extract<31:24>(v7215)
  t653 = extract<23:16>(v7215)
  t654 = extract<15:8>(v7215)
  t655 = extract<63:56>(v7369)
  t656 = extract<55:48>(v7369)
  t657 = extract<47:40>(v7369)
  t658 = extract<39:32>(v7369)
  t659 = extract<63:56>(v7453)
  t660 = extract<55:48>(v7453)
  t661 = extract<47:40>(v7453)
  t662 = extract<39:32>(v7453)
  t663 = extract<31:24>(v7453)
  t664 = extract<23:16>(v7453)
  t665 = extract<15:8>(v7453)
  t666 = extract<63:56>(v7638)
  t667 = extract<55:48>(v7638)
  t668 = extract<47:40>(v7638)
  t669 = extract<39:32>(v7638)
  t670 = extract<31:24>(v7638)
  t671 = extract<23:16>(v7638)
  t672 = extract<15:8>(v7638)
  t673 = extract<31:0>(v7708)
  t674 = extract<31:0>(v7778)
  t675 = (extract<31:0>(v7702) ^ extract<31:0>(v7731))
  t676 = (0x5d48aeab * v7808)
  t677 = (extract<31:0>(v7787) ^ extract<31:0>(v7801))
  t678 = (0x72453b3b * v7821)
  t679 = (v7829 ^ v7816)
  t680 = (v7834 ^ 0xfd2eabbb)
  t681 = (v7834 ^ 0xb133fbcd)
  t682 = (v7854 + 0x5d9f6cef)
  t683 = (v7862 * extract<31:0>(v4451))
  t684 = (v7844 + v7871)
  t685 = (v7876 + 0x57c47f31)
  t686 = ((extract<7:0>(v7834) ^ 0x69) + 0x29)
  t687 = zext<?>(v7909)
  t688 = (v7910 & 0x1f)
  t689 = (0x77238388 - v7915)
  t690 = (v7885 << (zext<?>(v7909) & 0x1f))
  t691 = (v7885 >> (zext<32>(extract<7:0>(v7925)) & 0x1f))
  t692 = (v7946 | v7936)
  t693 = extract<31:0>(v7970)
  t694 = (v7980 & 0x3fffff)
  t695 = extract<31:0>(v8051)
  t696 = -(v8016)
  t697 = (v8058 + extract<31:0>(v8084))
  t698 = (v8103 & 0x3fffff)
  t699 = (v8103 - v8061)
  t700 = (v8122 - extract<31:0>(v8101))
  t701 = (0x3fffff & v8131)
  t702 = extract<31:0>(v8162)
  t703 = -(v8114)
  t704 = (extract<31:0>(v8051) + extract<31:0>(v8084))
  t705 = (v8203 & 0x3fffff)
  t706 = (extract<31:0>(v8226) & extract<31:0>(v8084))
  t707 = (v8228 | extract<31:0>(v8201))
  t708 = (v8140 - v8114)
  t709 = extract<63:56>(v8261)
  t710 = extract<55:48>(v8261)
  t711 = extract<47:40>(v8261)
  t712 = extract<39:32>(v8261)
  t713 = extract<31:24>(v8261)
  t714 = extract<23:16>(v8261)
  t715 = extract<15:8>(v8261)
  t716 = extract<63:56>(v8274)
  t717 = extract<55:48>(v8274)
  t718 = extract<47:40>(v8274)
  t719 = extract<39:32>(v8274)
  t720 = extract<31:24>(v8274)
  t721 = extract<23:16>(v8274)
  t722 = extract<15:8>(v8274)
  t723 = extract<63:56>(v8287)
  t724 = extract<55:48>(v8287)
  t725 = extract<47:40>(v8287)
  t726 = extract<39:32>(v8287)
  t727 = extract<31:24>(v8287)
  t728 = extract<23:16>(v8287)
  t729 = extract<15:8>(v8287)
  t730 = (v8061 + extract<31:0>(v8101))
  t731 = -(v8315)
  t732 = (v8324 & 0x3fffff)
  t733 = (extract<31:0>(v8347) & extract<31:0>(v8101))
  t734 = (v8349 | extract<31:0>(v8313))
  t735 = (v8357 + v8178)
  t736 = (v8374 + v8236)
  t737 = (v8383 - v8365)
  t738 = extract<63:56>(v8515)
  t739 = extract<55:48>(v8515)
  t740 = extract<47:40>(v8515)
  t741 = extract<39:32>(v8515)
  t742 = extract<31:24>(v8515)
  t743 = extract<23:16>(v8515)
  t744 = extract<15:8>(v8515)
  t745 = extract<63:56>(v8666)
  t746 = extract<55:48>(v8666)
  t747 = extract<47:40>(v8666)
  t748 = extract<39:32>(v8666)
  t749 = extract<31:24>(v8666)
  t750 = extract<23:16>(v8666)
  t751 = extract<15:8>(v8666)
  t752 = (0xccb2c7c5 * extract<31:0>(v8754))
  t753 = extract<31:0>((v8730 + v8757))
  t754 = (v8761 + 0x7ffa8c77)
  t755 = (v8764 << 0xb)
  t756 = extract<63:56>(v8722)
  t757 = extract<55:48>(v8722)
  t758 = extract<47:40>(v8722)
  t759 = extract<39:32>(v8722)
  t760 = extract<31:24>(v8722)
  t761 = extract<23:16>(v8722)
  t762 = extract<15:8>(v8722)
  t763 = (v8764 >> 0x1d)
  t764 = (v8811 | v8792)
  t765 = extract<63:56>(v8991)
  t766 = extract<55:48>(v8991)
  t767 = extract<47:40>(v8991)
  t768 = extract<39:32>(v8991)
  t769 = extract<31:24>(v8991)
  t770 = extract<23:16>(v8991)
  t771 = extract<15:8>(v8991)
  t772 = extract<63:56>(v9132)
  t773 = extract<55:48>(v9132)
  t774 = extract<47:40>(v9132)
  t775 = extract<39:32>(v9132)
  t776 = extract<31:24>(v9132)
  t777 = extract<23:16>(v9132)
  t778 = extract<15:8>(v9132)
  t779 = extract<7:0>(v9391)
  t780 = (0x2 * extract<7:0>(v9391))
  t781 = (0x3 * extract<7:0>(v9391))
  t782 = (0x4 * extract<7:0>(v9391))
  t783 = (0x5 * extract<7:0>(v9391))
  t784 = (0x6 * extract<7:0>(v9391))
  t785 = (0x7 * extract<7:0>(v9391))
  t786 = (0x8 * extract<7:0>(v9391))
  t787 = (0x9 * extract<7:0>(v9391))
  t788 = (0xa * extract<7:0>(v9391))
  t789 = (0xb * extract<7:0>(v9391))
  t790 = (0xc * extract<7:0>(v9391))
  t791 = (0xd * extract<7:0>(v9391))
  t792 = (0xe * extract<7:0>(v9391))
  t793 = (0xf * extract<7:0>(v9391))
  t794 = (0x10 * extract<7:0>(v9391))
  t795 = (0x11 * extract<7:0>(v9391))
  t796 = (0x12 * extract<7:0>(v9391))
  t797 = (0x13 * extract<7:0>(v9391))
  t798 = (0x14 * extract<7:0>(v9391))
  t799 = (0x15 * extract<7:0>(v9391))
  t800 = (0x16 * extract<7:0>(v9391))
  t801 = (0x17 * extract<7:0>(v9391))
  t802 = (0x18 * extract<7:0>(v9391))
  t803 = (0x19 * extract<7:0>(v9391))
  t804 = (0x1a * extract<7:0>(v9391))
  t805 = (0x1b * extract<7:0>(v9391))
  t806 = (0x1c * extract<7:0>(v9391))
  t807 = (0x1d * extract<7:0>(v9391))
  t808 = (0x1e * extract<7:0>(v9391))
  t809 = (0x1f * extract<7:0>(v9391))
  t810 = (0x20 * extract<7:0>(v9391))
  t811 = (0x21 * extract<7:0>(v9391))
  t812 = (0x22 * extract<7:0>(v9391))
  t813 = (0x23 * extract<7:0>(v9391))
  t814 = (0x24 * extract<7:0>(v9391))
  t815 = (0x25 * extract<7:0>(v9391))
  t816 = (0x26 * extract<7:0>(v9391))
  t817 = (0x27 * extract<7:0>(v9391))
  t818 = (0x28 * extract<7:0>(v9391))
  t819 = (0x29 * extract<7:0>(v9391))
  t820 = (0x2a * extract<7:0>(v9391))
  t821 = (0x2b * extract<7:0>(v9391))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401983f5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14289030b: mov rbp, rsp
    rbp = v2770;

    // 0x142890315: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14289031d: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x142890329: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x14289033e: shr eax, 0x1f
    rax = t1;

    // 0x142890341: mov rcx, rax
    rcx = v2819;

    // 0x14289035f: imul rax, rcx
    rax = t2;

    // 0x142890363: mov r13, rcx
    r13 = v2826;

    // 0x1428903b6: sub rsi, rax
    rsi = t3;

    // 0x1428903bc: add rdx, rax
    rdx = t4;

    // 0x1428903bf: or r15, r11
    r15 = v2873;

    // 0x1428903c2: imul rsi, r15
    rsi = v2953;

    // 0x1428903c6: add rdx, rsi
    rdx = t5;

    // 0x1428903d2: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1428903dd: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1428903e6: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1428903fb: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x142890407: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x142890413: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x142890422: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x142890431: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142890440: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x14289044f: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x142890457: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x142890466: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14289049e: mov rax, rbx
    rax = v2830;

    // 0x1428904a1: imul r8, r13
    r8 = t6;

    // 0x1428904a5: mov rbx, r13
    rbx = v2854;

    // 0x1428904ab: sub rdi, r8
    rdi = t7;

    // 0x1428904ae: mov r13, r9
    r13 = v2792;

    // 0x1428904b4: add rdx, r8
    rdx = t8;

    // 0x1428904b7: imul rdi, r15
    rdi = v3214;

    // 0x1428904bb: add rdx, rdi
    rdx = t9;

    // 0x1428904cc: mov rdx, r9
    rdx = v2792;

    // 0x1428904f6: imul r8, r11
    r8 = v3304;

    // 0x1428904fe: mov r10, r9
    r10 = v3275;

    // 0x14289051e: imul r8, r11
    r8 = v3348;

    // 0x142890557: mov rdi, rax
    rdi = v3198;

    // 0x14289057e: imul r9, rbx
    r9 = t10;

    // 0x142890582: add rdi, r9
    rdi = t11;

    // 0x142890585: imul rdi, qword ptr [rbp - 0x18]
    rdi = v3471;

    // 0x14289059a: sub r8, rdi
    r8 = t12;

    // 0x1428905a7: add r9, r8
    r9 = t13;

    // 0x1428905b7: sub rsi, r8
    rsi = t14;

    // 0x1428905c4: add r10, rsi
    r10 = t15;

    // 0x1428905d8: imul r10, r11
    r10 = v3537;

    // 0x1428905dc: add rsi, r10
    rsi = t16;

    // 0x1428905e6: add rdi, r8
    rdi = t17;

    // 0x1428905e9: imul r9, r11
    r9 = v3510;

    // 0x14289060f: imul r8, rbx
    r8 = t18;

    // 0x142890616: sub rdi, r8
    rdi = t19;

    // 0x142890619: imul rdi, r15
    rdi = v3636;

    // 0x142890620: add rsi, r8
    rsi = t20;

    // 0x142890623: add rsi, rdi
    rsi = t21;

    // 0x142890648: mov r11, qword ptr [rbp - 0x98]
    r11 = v3076;

    // 0x142890652: mov rax, r8
    rax = v3706;

    // 0x142890679: mov r12, r11
    r12 = v3704;

    // 0x142890696: imul rdi, rbx
    rdi = t22;

    // 0x14289069a: mov r15, rbx
    r15 = v3204;

    // 0x1428906a1: add r9, rdi
    r9 = t23;

    // 0x1428906a4: mov r10, qword ptr [rbp - 0x18]
    r10 = v2892;

    // 0x1428906a8: imul r9, r10
    r9 = v3818;

    // 0x1428906ac: mov rsi, rcx
    rsi = v2937;

    // 0x1428906b2: sub rsi, r9
    rsi = t24;

    // 0x1428906bf: add rdi, rsi
    rdi = t25;

    // 0x1428906c5: add rax, r9
    rax = t26;

    // 0x1428906c8: imul rdi, qword ptr [rbp - 8]
    rdi = v3852;

    // 0x1428906cd: add rax, rdi
    rax = t27;

    // 0x1428906ef: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3011;

    // 0x1428906f3: sub rax, rsi
    rax = t28;

    // 0x14289070b: imul rax, rsi
    rax = t29;

    // 0x142890719: and rdi, rax
    rdi = t30;

    // 0x14289071c: lea rsi, [r9 + rax]
    rsi = v3945;

    // 0x14289072a: and rsi, r11
    rsi = t31;

    // 0x142890731: mov r11, rax
    r11 = v3945;

    // 0x142890734: shr r11, 0x22
    r11 = t32;

    // 0x14289073b: adc r9d, r11d
    r9 = t33;

    // 0x14289073e: shl r9, 0x22
    r9 = t34;

    // 0x142890742: or r9, rsi
    r9 = t35;

    // 0x14289074c: sub rsi, r9
    rsi = t36;

    // 0x14289074f: imul rsi, r10
    rsi = v4018;

    // 0x142890753: mov r13, r10
    r13 = v3826;

    // 0x142890797: imul rbx, r15
    rbx = t37;

    // 0x14289079b: add r8, rbx
    r8 = t38;

    // 0x14289079e: imul r8, r13
    r8 = v4100;

    // 0x1428907a2: mov rbx, r13
    rbx = v4030;

    // 0x1428907a8: sub rcx, r8
    rcx = t39;

    // 0x1428907b5: add r9, rcx
    r9 = t40;

    // 0x1428907b8: mov r15, qword ptr [rbp - 0x10]
    r15 = v3222;

    // 0x1428907bf: add rsi, r8
    rsi = t41;

    // 0x1428907c2: mov r13, qword ptr [rbp - 8]
    r13 = v2873;

    // 0x1428907c6: imul r9, r13
    r9 = v4132;

    // 0x1428907ca: add rsi, r9
    rsi = t42;

    // 0x1428907f8: imul rsi, r13
    rsi = v4195;

    // 0x14289083d: add rax, r8
    rax = v3945;

    // 0x14289084a: and rax, rcx
    rax = t43;

    // 0x14289084d: imul rdx, r13
    rdx = v4259;

    // 0x142890851: mov rsi, r13
    rsi = v4158;

    // 0x142890857: mov r12, r14
    r12 = v2807;

    // 0x142890871: adc r8d, r11d
    r8 = t44;

    // 0x142890874: mov r14, r9
    r14 = v4231;

    // 0x14289087b: shl r8, 0x22
    r8 = t45;

    // 0x14289087f: or r8, rax
    r8 = t46;

    // 0x142890882: sub r14, r8
    r14 = t47;

    // 0x142890885: imul r14, rbx
    r14 = v4378;

    // 0x142890899: sub rax, r8
    rax = t48;

    // 0x14289089c: sub rax, r14
    rax = t49;

    // 0x1428908a9: add rcx, rax
    rcx = t50;

    // 0x1428908b6: imul rax, qword ptr [rbp - 0xc8]
    rax = t51;

    // 0x1428908c3: lea r13d, [r10 + rax]
    r13 = t52;

    // 0x1428908c7: mov r11, rax
    r11 = v4435;

    // 0x1428908ca: mov edx, r13d
    rdx = t52;

    // 0x1428908cd: sub r13d, edi
    r13 = t52;

    // 0x1428908d0: sub r13d, edi
    r13 = t52;

    // 0x1428908d3: imul rcx, rsi
    rcx = v4425;

    // 0x1428908e7: and edx, r15d
    rdx = t53;

    // 0x1428908ea: and r13d, r15d
    r13 = t54;

    // 0x1428908f8: mov eax, r11d
    rax = t55;

    // 0x1428908fb: mov rbx, r11
    rbx = v4451;

    // 0x142890905: shr eax, 0xf
    rax = t56;

    // 0x142890908: add ecx, eax
    rcx = t56;

    // 0x142890918: seta r11b
    r11 = t57;

    // 0x142890927: add ecx, r11d
    rcx = t58;

    // 0x14289092a: mov edx, ecx
    rdx = t58;

    // 0x14289092c: and edx, r15d
    rdx = t59;

    // 0x14289092f: sub ecx, r12d
    rcx = t58;

    // 0x142890932: sub ecx, r9d
    rcx = t58;

    // 0x142890935: and r15d, ecx
    r15 = t60;

    // 0x142890938: shl ecx, 0xf
    rcx = t61;

    // 0x14289093b: or ecx, r13d
    rcx = t62;

    // 0x142890942: mov r13d, ebx
    r13 = t63;

    // 0x142890945: shr r13d, 0x1e
    r13 = t64;

    // 0x14289094f: seta sil
    rsi = t65;

    // 0x142890953: add eax, r11d
    rax = t66;

    // 0x14289095b: sete al
    rax = t67;

    // 0x14289095e: and r11b, al
    r11 = t68;

    // 0x142890961: or r11b, sil
    r11 = t69;

    // 0x142890968: seta al
    rax = t70;

    // 0x142890978: sete dl
    rdx = t71;

    // 0x142890984: add r13b, r10b
    r13 = t72;

    // 0x142890987: add r13b, r11b
    r13 = t73;

    // 0x14289098a: sub r13b, r9b
    r13 = t73;

    // 0x14289098d: movzx eax, r13b
    rax = t74;

    // 0x142890991: shl eax, 0x1e
    rax = t75;

    // 0x142890994: and ecx, 0x3fffffff
    rcx = t76;

    // 0x14289099a: or ecx, eax
    rcx = t77;

    // 0x14289099c: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2807;

    // 0x1428909a7: sub eax, ecx
    rax = t78;

    // 0x1428909a9: add eax, 0x5e56d554
    rax = t79;

    // 0x1428909ae: imul eax, dword ptr [rbp - 8]
    rax = t79;

    // 0x1428909b2: add eax, ecx
    rax = t80;

    // 0x1428909c1: mov r10, rdx
    r10 = v4841;

    // 0x1428909c4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3222;

    // 0x1428909e3: imul rcx, qword ptr [rbp - 0x28]
    rcx = t81;

    // 0x1428909f2: mov r9, rcx
    r9 = v4927;

    // 0x1428909f5: mov rdx, rcx
    rdx = v4927;

    // 0x1428909f8: xor r9, rbx
    r9 = t82;

    // 0x1428909fb: imul r9, rbx
    r9 = t83;

    // 0x1428909ff: mov rdi, r9
    rdi = v4944;

    // 0x142890a02: shr rdi, 0x3c
    rdi = t84;

    // 0x142890a17: mov r11, r9
    r11 = v4944;

    // 0x142890a1d: shr r11, cl
    r11 = t85;

    // 0x142890a20: mov ecx, edi
    rcx = t86;

    // 0x142890a22: shr r11, cl
    r11 = t87;

    // 0x142890a3c: mov rdi, rdx
    rdi = v4935;

    // 0x142890a3f: mov r15, rdx
    r15 = v4935;

    // 0x142890a42: xor rdi, rsi
    rdi = t88;

    // 0x142890a45: imul rdi, rsi
    rdi = t89;

    // 0x142890a49: mov rdx, rdi
    rdx = v5018;

    // 0x142890a4c: shr rdx, 0x3c
    rdx = t90;

    // 0x142890a50: mov r10, rdi
    r10 = v5018;

    // 0x142890a56: shr r10, cl
    r10 = t91;

    // 0x142890a59: mov ecx, edx
    rcx = t92;

    // 0x142890a5b: shr r10, cl
    r10 = t93;

    // 0x142890a5e: xor r11, r9
    r11 = t94;

    // 0x142890a61: imul r11, rbx
    r11 = t95;

    // 0x142890a65: xor r10, rdi
    r10 = t96;

    // 0x142890a68: imul r10, rsi
    r10 = t97;

    // 0x142890a6c: xor r10, r11
    r10 = t98;

    // 0x142890a7b: xor rdx, r10
    rdx = t99;

    // 0x142890a7e: setne cl
    rcx = t100;

    // 0x142890a92: mov r9, r15
    r9 = v5009;

    // 0x142890a95: xor r9, rsi
    r9 = t101;

    // 0x142890a98: imul r9, rsi
    r9 = t102;

    // 0x142890a9c: mov rdi, r9
    rdi = v5121;

    // 0x142890a9f: shr rdi, 0x3c
    rdi = t103;

    // 0x142890aa3: mov r10, r9
    r10 = v5121;

    // 0x142890aa9: shr r10, cl
    r10 = t104;

    // 0x142890aac: mov ecx, edi
    rcx = t105;

    // 0x142890aae: shr r10, cl
    r10 = t106;

    // 0x142890ab1: lea rcx, [r14 + r8]
    rcx = t107;

    // 0x142890ab5: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4471;

    // 0x142890abc: xor r10, r9
    r10 = t108;

    // 0x142890abf: imul r10, rsi
    r10 = t109;

    // 0x142890ac3: xor r10, r11
    r10 = t110;

    // 0x142890ad2: xor rcx, r10
    rcx = t111;

    // 0x142890ad5: setne al
    rax = t112;

    // 0x142890ade: or rcx, rdx
    rcx = t113;

    // 0x142890ae1: sete al
    rax = t114;

    // 0x142890aee: mov rsi, r15
    rsi = v5009;

    // 0x142890af1: mov r9, r15
    r9 = v5009;

    // 0x142890afb: xor rsi, rdx
    rsi = t115;

    // 0x142890afe: imul rsi, rdx
    rsi = t116;

    // 0x142890b02: mov rdi, rsi
    rdi = v5253;

    // 0x142890b05: shr rdi, 0x3c
    rdi = t117;

    // 0x142890b09: mov r8, rsi
    r8 = v5253;

    // 0x142890b0f: shr r8, cl
    r8 = t118;

    // 0x142890b12: mov ecx, edi
    rcx = t119;

    // 0x142890b14: shr r8, cl
    r8 = t120;

    // 0x142890b17: xor r8, rsi
    r8 = t121;

    // 0x142890b1a: imul r8, rdx
    r8 = t122;

    // 0x142890b1e: xor r8, r11
    r8 = t123;

    // 0x142890b30: setne sil
    rsi = t124;

    // 0x142890b40: sete cl
    rcx = t125;

    // 0x142890b43: and ecx, eax
    rcx = t126;

    // 0x142890b45: imul r12, rcx
    r12 = t127;

    // 0x142890b49: mov r15, rcx
    r15 = v5340;

    // 0x142890b57: mov rax, rsi
    rax = v5364;

    // 0x142890b64: sub rax, r12
    rax = t128;

    // 0x142890b67: add r12, r8
    r12 = t129;

    // 0x142890b6a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2892;

    // 0x142890b6e: imul rax, rdx
    rax = v5378;

    // 0x142890b88: mov rax, qword ptr [rbp - 0x40]
    rax = v2794;

    // 0x142890b8c: sub rax, rsi
    rax = t130;

    // 0x142890b8f: mov rdi, qword ptr [rbp - 8]
    rdi = v2873;

    // 0x142890b93: imul rax, rdi
    rax = v5419;

    // 0x142890ba5: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2807;

    // 0x142890bac: mov r12, qword ptr [rbp - 0x10]
    r12 = v4898;

    // 0x142890bcd: mov r10, qword ptr [rbp - 0x68]
    r10 = v3198;

    // 0x142890be1: imul rsi, qword ptr [rbp - 0x20]
    rsi = t131;

    // 0x142890be9: add rcx, rsi
    rcx = t132;

    // 0x142890bec: imul rax, r15
    rax = t133;

    // 0x142890bf0: sub rcx, rax
    rcx = t134;

    // 0x142890bfd: add rsi, rcx
    rsi = t135;

    // 0x142890c10: mov r10, r8
    r10 = v5368;

    // 0x142890c13: add r10, rax
    r10 = t136;

    // 0x142890c16: sub rcx, rax
    rcx = t137;

    // 0x142890c19: mov r8, rdx
    r8 = v5394;

    // 0x142890c1c: imul rsi, rdx
    rsi = v5529;

    // 0x142890c20: add r10, rsi
    r10 = t138;

    // 0x142890c27: sub rcx, rsi
    rcx = t139;

    // 0x142890c34: add rdx, rcx
    rdx = t140;

    // 0x142890c44: mov r12, rbx
    r12 = v5437;

    // 0x142890c47: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3076;

    // 0x142890c4e: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3063;

    // 0x142890c52: sub rcx, rsi
    rcx = t141;

    // 0x142890c55: add rcx, rax
    rcx = t142;

    // 0x142890c62: add rax, rcx
    rax = t143;

    // 0x142890c65: imul rax, r8
    rax = v5648;

    // 0x142890c69: add rax, rsi
    rax = t144;

    // 0x142890c6c: sub r14, rax
    r14 = t145;

    // 0x142890c6f: imul r14, rdi
    r14 = v5668;

    // 0x142890c73: mov r15, rdi
    r15 = v5427;

    // 0x142890c76: add r14, rax
    r14 = t146;

    // 0x142890c8a: mov rsi, r9
    rsi = v5233;

    // 0x142890c8d: xor rsi, rax
    rsi = t147;

    // 0x142890c90: imul rsi, rax
    rsi = t148;

    // 0x142890c94: mov rdi, rsi
    rdi = v5712;

    // 0x142890c97: shr rdi, 0x3c
    rdi = t149;

    // 0x142890c9b: mov r8, rsi
    r8 = v5712;

    // 0x142890ca1: shr r8, cl
    r8 = t150;

    // 0x142890ca4: mov ecx, edi
    rcx = t151;

    // 0x142890ca6: shr r8, cl
    r8 = t152;

    // 0x142890ca9: xor r8, rsi
    r8 = t153;

    // 0x142890cac: imul r8, rax
    r8 = t154;

    // 0x142890cb0: mov r10, r8
    r10 = v5753;

    // 0x142890cbd: mov rax, qword ptr [rbp - 0xb8]
    rax = v4174;

    // 0x142890cc4: mov r9, rax
    r9 = v5761;

    // 0x142890cc7: xor r9, rsi
    r9 = v5759;

    // 0x142890cce: mov rdi, r9
    rdi = v5772;

    // 0x142890cd5: mov r8, r9
    r8 = v5772;

    // 0x142890ce3: xor r10, r11
    r10 = t155;

    // 0x142890ce6: mov rbx, r10
    rbx = v5805;

    // 0x142890cf7: mov r11, rax
    r11 = v5761;

    // 0x142890cfa: mov r14, rax
    r14 = v5761;

    // 0x142890cfd: xor r11, r10
    r11 = v5825;

    // 0x142890d04: mov rdi, r11
    rdi = v5838;

    // 0x142890d0b: mov rax, r11
    rax = v5838;

    // 0x142890d27: imul rdx, r15
    rdx = v5607;

    // 0x142890d3c: add r10, rbx
    r10 = t156;

    // 0x142890d65: mov r9, r14
    r9 = v5829;

    // 0x142890d68: xor r9, r8
    r9 = v5954;

    // 0x142890d6f: mov rdi, r9
    rdi = v5965;

    // 0x142890d76: mov r11, r9
    r11 = v5965;

    // 0x142890dac: mov r11, r14
    r11 = v5829;

    // 0x142890daf: xor r11, r9
    r11 = v6032;

    // 0x142890db6: mov rdi, r11
    rdi = v6043;

    // 0x142890dbd: mov rbx, r11
    rbx = v6043;

    // 0x142890df4: and eax, dword ptr [rbp - 0x60]
    rax = t157;

    // 0x142890df7: mov r11, rax
    r11 = v6138;

    // 0x142890e08: mov r9, qword ptr [rbp - 0x90]
    r9 = v3102;

    // 0x142890e0f: mov rsi, r9
    rsi = v6160;

    // 0x142890e12: xor rsi, rax
    rsi = v6158;

    // 0x142890e19: mov rdi, rsi
    rdi = v6171;

    // 0x142890e20: mov r14, r12
    r14 = v5624;

    // 0x142890e2c: mov rdx, rsi
    rdx = v6171;

    // 0x142890e4a: mov r8, r9
    r8 = v6160;

    // 0x142890e4d: mov r12, r9
    r12 = v6160;

    // 0x142890e50: xor r8, rsi
    r8 = v6234;

    // 0x142890e57: mov rdi, r8
    rdi = v6247;

    // 0x142890e5e: mov rax, r8
    rax = v6247;

    // 0x142890e8c: mov rsi, r9
    rsi = v6160;

    // 0x142890e8f: xor rsi, rdx
    rsi = v6307;

    // 0x142890e96: mov rdi, rsi
    rdi = v6318;

    // 0x142890e9d: mov r9, rsi
    r9 = v6318;

    // 0x142890ec1: imul r10, r11
    r10 = t158;

    // 0x142890ec8: mov r14, qword ptr [rbp - 0x18]
    r14 = v2892;

    // 0x142890edd: sub rsi, r10
    rsi = t159;

    // 0x142890ee0: imul rsi, rdx
    rsi = v6406;

    // 0x142890ef4: mov r9, r12
    r9 = v6238;

    // 0x142890ef7: xor r9, r8
    r9 = v6427;

    // 0x142890efe: mov rdi, r9
    rdi = v6438;

    // 0x142890f05: mov r11, r9
    r11 = v6438;

    // 0x142890f32: mov r11, rdi
    r11 = v6513;

    // 0x142890f3f: mov r9, r12
    r9 = v6238;

    // 0x142890f42: xor r9, r8
    r9 = v6517;

    // 0x142890f49: mov rdi, r9
    rdi = v6528;

    // 0x142890f50: mov r15, r9
    r15 = v6528;

    // 0x142890f75: add rsi, r10
    rsi = t160;

    // 0x142890f78: mov rax, r15
    rax = v6592;

    // 0x142890f7b: sub rax, rsi
    rax = t161;

    // 0x142890f88: add rdx, rax
    rdx = t162;

    // 0x142890f8f: add rdx, rsi
    rdx = v6610;

    // 0x142890f92: mov rax, qword ptr [rbp - 0x20]
    rax = v3204;

    // 0x142890f96: and al, r14b
    rax = t163;

    // 0x142890f99: movzx eax, al
    rax = t164;

    // 0x142890faa: sub rcx, rdx
    rcx = t165;

    // 0x142890fad: imul rcx, rax
    rcx = t166;

    // 0x142890fb1: mov rax, rcx
    rax = v6684;

    // 0x142890fbe: mov r8, r12
    r8 = v6238;

    // 0x142890fc1: xor r8, rsi
    r8 = v6690;

    // 0x142890fc8: mov rdi, r8
    rdi = v6701;

    // 0x142890fcf: mov rbx, r8
    rbx = v6701;

    // 0x142890ff2: sub r10, rdx
    r10 = t167;

    // 0x142890ff5: sub r10, rax
    r10 = t168;

    // 0x142891009: mov r8, r12
    r8 = v6238;

    // 0x14289100c: xor r8, rsi
    r8 = v6776;

    // 0x142891013: mov rdi, r8
    rdi = v6787;

    // 0x14289101a: mov r9, r8
    r9 = v6787;

    // 0x14289102f: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2998;

    // 0x142891036: lea r13, [rdx + rcx]
    r13 = t169;

    // 0x14289103a: add r13, rax
    r13 = t170;

    // 0x14289103d: mov rsi, qword ptr [rbp - 8]
    rsi = v2873;

    // 0x14289104d: imul r10, rax
    r10 = v6757;

    // 0x142891051: add r13, r10
    r13 = t171;

    // 0x142891075: mov r11, r12
    r11 = v6238;

    // 0x142891078: xor r11, r9
    r11 = v6905;

    // 0x14289107f: mov rdi, r11
    rdi = v6916;

    // 0x142891086: mov r14, r11
    r14 = v6916;

    // 0x142891094: mov rax, qword ptr [rbp - 0x50]
    rax = v5578;

    // 0x142891098: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5682;

    // 0x14289109f: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5893;

    // 0x1428910d5: mov r14, r12
    r14 = v6238;

    // 0x1428910d8: mov rax, r12
    rax = v6238;

    // 0x1428910db: xor r14, r11
    r14 = v7010;

    // 0x1428910e2: mov rdi, r14
    rdi = v7023;

    // 0x1428910e9: mov r12, r14
    r12 = v7023;

    // 0x14289111c: mov r11, rcx
    r11 = v7095;

    // 0x142891129: xor rax, r8
    rax = v7104;

    // 0x142891130: mov rdi, rax
    rdi = v7113;

    // 0x142891137: mov r14, rax
    r14 = v7113;

    // 0x142891153: mov rcx, r14
    rcx = v7157;

    // 0x142891156: sub rcx, rdx
    rcx = t172;

    // 0x142891159: sub rcx, qword ptr [rbp - 0xf8]
    rcx = t173;

    // 0x142891160: sub rcx, r10
    rcx = t174;

    // 0x14289116d: add rax, rcx
    rax = t175;

    // 0x142891174: add rax, r13
    rax = v6871;

    // 0x142891185: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2807;

    // 0x14289118c: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3011;

    // 0x142891190: sub rcx, rdi
    rcx = t176;

    // 0x14289119d: add rax, rcx
    rax = t177;

    // 0x1428911a2: mov r8, rdx
    r8 = v7236;

    // 0x1428911ab: mov r14, qword ptr [rbp - 0x128]
    r14 = v3890;

    // 0x1428911b2: mov rdx, r14
    rdx = v7284;

    // 0x1428911b8: add rdx, qword ptr [rbp - 0x130]
    rdx = v3907;

    // 0x1428911bf: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6138;

    // 0x1428911c3: imul rax, rbx
    rax = t178;

    // 0x1428911c7: sub rdx, rax
    rdx = t179;

    // 0x1428911ca: imul rdx, qword ptr [rbp - 0x10]
    rdx = v7309;

    // 0x1428911cf: mov rcx, qword ptr [rbp - 0x48]
    rcx = t180;

    // 0x1428911d3: sub rcx, rax
    rcx = t181;

    // 0x1428911d6: add rax, rdx
    rax = t182;

    // 0x1428911d9: sub rcx, rdx
    rcx = t183;

    // 0x1428911dc: mov rdx, rcx
    rdx = v7339;

    // 0x1428911e9: sub rsi, rax
    rsi = t184;

    // 0x1428911ec: add rax, rdi
    rax = t185;

    // 0x1428911ef: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6563;

    // 0x1428911f3: or rdi, qword ptr [rbp - 0x18]
    rdi = v6661;

    // 0x1428911f7: mov rcx, rsi
    rcx = v7351;

    // 0x1428911fa: imul rcx, rdi
    rcx = t186;

    // 0x142891202: sub rdx, rcx
    rdx = t187;

    // 0x142891205: sub rsi, rcx
    rsi = t188;

    // 0x142891208: add rax, rcx
    rax = t189;

    // 0x14289120b: mov r9, qword ptr [rbp - 0x20]
    r9 = v6854;

    // 0x14289120f: imul rdx, r9
    rdx = v7393;

    // 0x142891213: sub rsi, rdx
    rsi = t190;

    // 0x142891216: add rax, rdx
    rax = t191;

    // 0x142891223: add rcx, rax
    rcx = t192;

    // 0x14289122a: add rcx, rsi
    rcx = v7441;

    // 0x14289123e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3024;

    // 0x142891242: sub rdx, rcx
    rdx = t193;

    // 0x14289124f: add rax, rdx
    rax = t194;

    // 0x14289125d: or rsi, qword ptr [rbp - 0x80]
    rsi = v2922;

    // 0x142891261: or rsi, rdi
    rsi = v7369;

    // 0x142891264: imul rsi, rax
    rsi = t195;

    // 0x142891285: sub rdx, rsi
    rdx = t196;

    // 0x142891292: add rdi, rdx
    rdi = t197;

    // 0x142891295: sub rax, rsi
    rax = t198;

    // 0x142891298: add rsi, rcx
    rsi = t199;

    // 0x14289129b: imul rdi, r9
    rdi = v7569;

    // 0x14289129f: sub rax, rdi
    rax = t200;

    // 0x1428912a2: add rsi, rdi
    rsi = t201;

    // 0x1428912af: add rdx, rsi
    rdx = t202;

    // 0x1428912ba: add rdx, rax
    rdx = v7615;

    // 0x1428912c1: mov r15, r12
    r15 = v7543;

    // 0x1428912c4: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3037;

    // 0x1428912ce: or r11, r9
    r11 = v7417;

    // 0x1428912d1: mov r10, r11
    r10 = v7669;

    // 0x1428912e2: mov r9, qword ptr [rbp - 0x110]
    r9 = v5009;

    // 0x1428912e9: mov rdi, r9
    rdi = v7691;

    // 0x1428912ec: xor rdi, rax
    rdi = t203;

    // 0x1428912ef: imul rdi, rax
    rdi = t204;

    // 0x1428912f3: mov rsi, rdi
    rsi = v7702;

    // 0x1428912f6: shr rsi, 0x3c
    rsi = t205;

    // 0x1428912fa: mov r8, rdi
    r8 = v7702;

    // 0x142891307: shr r8, cl
    r8 = t206;

    // 0x14289130a: mov ecx, esi
    rcx = t207;

    // 0x14289130c: shr r8, cl
    r8 = t208;

    // 0x14289130f: imul r15, r10
    r15 = v7661;

    // 0x142891327: mov rcx, r9
    rcx = v7691;

    // 0x14289132a: xor rcx, rdx
    rcx = t209;

    // 0x14289132d: imul rcx, rdx
    rcx = t210;

    // 0x142891331: mov rsi, rcx
    rsi = v7772;

    // 0x142891334: shr rsi, 0x3c
    rsi = t211;

    // 0x142891338: mov r9, rcx
    r9 = v7772;

    // 0x14289133b: mov r10, rcx
    r10 = v7772;

    // 0x142891341: shr r9, cl
    r9 = t212;

    // 0x142891344: mov ecx, esi
    rcx = t213;

    // 0x142891346: shr r9, cl
    r9 = t214;

    // 0x142891349: xor edi, r8d
    rdi = t215;

    // 0x14289134c: imul eax, edi
    rax = t216;

    // 0x14289134f: xor r10d, r9d
    r10 = t217;

    // 0x142891352: imul edx, r10d
    rdx = t218;

    // 0x142891356: xor edx, eax
    rdx = t219;

    // 0x142891358: mov eax, edx
    rax = t219;

    // 0x14289135a: xor eax, 0xfd2eabbb
    rax = t220;

    // 0x14289135f: mov ecx, edx
    rcx = t219;

    // 0x142891361: xor edx, 0xb133fbcd
    rdx = t221;

    // 0x142891367: add edx, 0x5d9f6cef
    rdx = t222;

    // 0x14289136d: imul edx, dword ptr [rbp - 0xc0]
    rdx = t223;

    // 0x142891374: add eax, edx
    rax = t224;

    // 0x142891376: add eax, 0x57c47f31
    rax = t225;

    // 0x14289137b: xor cl, 0x69
    rcx = t226;

    // 0x14289137e: add cl, 0x29
    rcx = t227;

    // 0x142891381: movzx ecx, cl
    rcx = t228;

    // 0x142891384: mov edx, ecx
    rdx = t228;

    // 0x142891386: and edx, 0x1f
    rdx = t229;

    // 0x14289138c: sub esi, edx
    rsi = t230;

    // 0x14289138e: mov edx, eax
    rdx = t225;

    // 0x142891390: shl edx, cl
    rdx = t231;

    // 0x142891392: mov ecx, esi
    rcx = t230;

    // 0x142891394: shr eax, cl
    rax = t232;

    // 0x142891396: or eax, edx
    rax = t233;

    // 0x1428913a2: imul r10, rax
    r10 = t234;

    // 0x1428913a9: mov r11, qword ptr [rbp - 0x150]
    r11 = v3050;

    // 0x1428913b0: or eax, r11d
    rax = t235;

    // 0x1428913b3: lea r9d, [r14 + r11]
    r9 = t236;

    // 0x1428913b7: mov edx, r9d
    rdx = t236;

    // 0x1428913bd: sub r10, qword ptr [rbp - 0xd0]
    r10 = t237;

    // 0x1428913c4: imul r10, rbx
    r10 = t238;

    // 0x1428913d4: and edx, r13d
    rdx = t239;

    // 0x1428913da: mov r15, r14
    r15 = v7284;

    // 0x1428913e7: mov rax, r11
    rax = v7970;

    // 0x1428913ea: shr rax, 0x16
    rax = t240;

    // 0x1428913ee: lea ebx, [r15 + rax]
    rbx = t241;

    // 0x1428913f2: or r15d, eax
    r15 = t242;

    // 0x1428913f9: seta sil
    rsi = t243;

    // 0x142891402: seta dil
    rdi = t244;

    // 0x142891406: add ebx, esi
    rbx = t245;

    // 0x142891408: mov edx, ebx
    rdx = t245;

    // 0x14289140a: and edx, r13d
    rdx = t246;

    // 0x14289140d: sub ebx, r15d
    rbx = t247;

    // 0x142891410: sub ebx, edi
    rbx = t248;

    // 0x142891412: and r13d, ebx
    r13 = t249;

    // 0x142891415: shl rbx, 0x16
    rbx = t250;

    // 0x142891419: or r9, rbx
    r9 = v8148;

    // 0x14289141c: shr r11, 0x2c
    r11 = t251;

    // 0x142891427: or ebx, r11d
    rbx = t252;

    // 0x14289142f: seta cl
    rcx = t253;

    // 0x142891432: add eax, esi
    rax = t254;

    // 0x14289143c: sete r8b
    r8 = t255;

    // 0x142891440: and r8d, esi
    r8 = t256;

    // 0x142891443: or r8d, ecx
    r8 = t257;

    // 0x14289144b: mov r13, qword ptr [rbp - 0x148]
    r13 = v2673;

    // 0x142891452: mov rdx, qword ptr [rbp - 8]
    rdx = v7215;

    // 0x14289145a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7453;

    // 0x142891462: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7638;

    // 0x14289146a: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7742;

    // 0x142891475: seta al
    rax = t258;

    // 0x142891478: add r15d, edi
    r15 = t259;

    // 0x14289147b: neg r15d
    r15 = t260;

    // 0x142891487: sete cl
    rcx = t261;

    // 0x14289148a: and ecx, edi
    rcx = t262;

    // 0x14289148c: or ecx, eax
    rcx = t263;

    // 0x14289148e: add ecx, ebx
    rcx = t264;

    // 0x142891490: add r14d, r11d
    r14 = t265;

    // 0x142891493: add r14d, r8d
    r14 = t266;

    // 0x142891496: sub r14d, ecx
    r14 = t267;

    // 0x1428914a3: and rcx, r9
    rcx = t268;

    // 0x1428914a6: shl r14, 0x2c
    r14 = t269;

    // 0x1428914aa: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3089;

    // 0x1428914b1: lea rax, [r10 + rsi]
    rax = t270;

    // 0x1428914b5: sub rcx, rax
    rcx = t271;

    // 0x1428914b8: add rcx, r14
    rcx = t272;

    // 0x1428914bb: mov rdx, r12
    rdx = v7543;

    // 0x1428914be: sub rdx, rsi
    rdx = t273;

    // 0x1428914c1: mov r9, qword ptr [rbp - 0x10]
    r9 = v6386;

    // 0x1428914c5: imul rcx, r9
    rcx = v8429;

    // 0x1428914c9: add rax, rcx
    rax = t274;

    // 0x1428914cc: sub rdx, r10
    rdx = t275;

    // 0x1428914cf: lea rsi, [r10 + rcx]
    rsi = t276;

    // 0x1428914d3: sub rdx, rcx
    rdx = t277;

    // 0x1428914d6: neg rsi
    rsi = t278;

    // 0x1428914d9: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7369;

    // 0x1428914dd: imul rsi, rbx
    rsi = t279;

    // 0x1428914e1: add rax, rsi
    rax = t280;

    // 0x1428914e4: sub rdx, rsi
    rdx = t281;

    // 0x1428914e7: mov r8, qword ptr [rbp - 0x80]
    r8 = v7669;

    // 0x1428914eb: imul rdx, r8
    rdx = v8501;

    // 0x1428914ef: add rdx, rax
    rdx = t282;

    // 0x142891503: add rax, qword ptr [rbp - 0x90]
    rax = v8534;

    // 0x14289150a: mov r11, qword ptr [rbp - 0x18]
    r11 = v6661;

    // 0x14289150e: mov rcx, r11
    rcx = v8544;

    // 0x142891511: or rcx, r9
    rcx = t283;

    // 0x142891514: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5200;

    // 0x142891518: or rdx, rcx
    rdx = t284;

    // 0x14289151b: mov rsi, qword ptr [rbp - 0x138]
    rsi = v5322;

    // 0x142891522: or rsi, qword ptr [rbp - 0x140]
    rsi = t285;

    // 0x142891529: or rsi, rdx
    rsi = t286;

    // 0x142891539: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5941;

    // 0x142891542: mov rcx, rsi
    rcx = v8573;

    // 0x142891545: mov r10, qword ptr [rbp - 0x40]
    r10 = v6563;

    // 0x142891549: or rcx, r10
    rcx = v8606;

    // 0x14289154c: or rcx, rdx
    rcx = v8610;

    // 0x14289154f: mov rdi, rdx
    rdi = v8599;

    // 0x142891552: imul rcx, rax
    rcx = t287;

    // 0x142891556: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3369;

    // 0x14289155d: sub rdx, rcx
    rdx = t288;

    // 0x14289156a: add rax, rdx
    rax = t289;

    // 0x142891577: add rdx, rcx
    rdx = t290;

    // 0x14289157a: mov rcx, r8
    rcx = v8509;

    // 0x14289157d: imul rax, r8
    rax = v8642;

    // 0x142891581: add rdx, rax
    rdx = t291;

    // 0x14289158b: or rcx, r10
    rcx = v8660;

    // 0x14289158e: or rcx, rsi
    rcx = t292;

    // 0x142891591: or rcx, rdi
    rcx = v8692;

    // 0x14289159e: imul rax, rcx
    rax = t293;

    // 0x1428915ac: add rdx, rax
    rdx = t294;

    // 0x1428915af: imul rdx, qword ptr [rbp - 0x160]
    rdx = t295;

    // 0x1428915b7: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2807;

    // 0x1428915d0: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4451;

    // 0x1428915d7: imul ecx, r8d
    rcx = t296;

    // 0x1428915db: lea esi, [rax + rcx]
    rsi = t297;

    // 0x1428915de: add esi, 0x7ffa8c77
    rsi = t298;

    // 0x1428915ec: mov rcx, rdi
    rcx = v8780;

    // 0x1428915ef: mov eax, esi
    rax = t298;

    // 0x1428915f1: shl eax, cl
    rax = t299;

    // 0x1428915fa: shr esi, 0x1d
    rsi = t300;

    // 0x1428915fd: or esi, eax
    rsi = t301;

    // 0x142891609: imul rcx, rsi
    rcx = t302;

    // 0x142891617: imul rax, rsi
    rax = t303;

    // 0x14289161b: mov rsi, r8
    rsi = v8754;

    // 0x14289161e: add rsi, rax
    rsi = t304;

    // 0x142891621: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6138;

    // 0x142891625: imul rsi, rdi
    rsi = t305;

    // 0x142891629: add r12, rax
    r12 = v8835;

    // 0x14289162c: sub rax, rsi
    rax = t306;

    // 0x14289162f: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4174;

    // 0x142891636: add rdx, rax
    rdx = v8863;

    // 0x142891639: add rax, qword ptr [rbp - 0xc8]
    rax = t307;

    // 0x142891640: imul rdx, r9
    rdx = v8873;

    // 0x142891644: sub r12, rdx
    r12 = t308;

    // 0x142891647: sub r12, rsi
    r12 = t309;

    // 0x14289164a: add rsi, rcx
    rsi = t310;

    // 0x14289164d: sub rax, rdx
    rax = t311;

    // 0x142891650: add rsi, rdx
    rsi = t312;

    // 0x142891653: mov rcx, rbx
    rcx = v8487;

    // 0x142891656: imul rcx, rax
    rcx = t313;

    // 0x14289165a: sub r12, rcx
    r12 = t314;

    // 0x14289165d: sub rax, rcx
    rax = t315;

    // 0x142891660: add rsi, rcx
    rsi = t316;

    // 0x142891663: mov r14, qword ptr [rbp - 0x20]
    r14 = v6854;

    // 0x142891667: imul r12, r14
    r12 = v8939;

    // 0x14289166b: sub rax, r12
    rax = t317;

    // 0x14289166e: add rsi, r12
    rsi = t318;

    // 0x142891671: mov rbx, qword ptr [rbp - 0x50]
    rbx = v7102;

    // 0x142891679: add rsi, rax
    rsi = v8977;

    // 0x14289168d: add rax, qword ptr [rbp - 0x68]
    rax = t319;

    // 0x142891691: imul rax, rdi
    rax = t320;

    // 0x142891695: mov rsi, rdi
    rsi = v8849;

    // 0x142891698: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6592;

    // 0x14289169c: sub rdx, rax
    rdx = t321;

    // 0x1428916a9: add rcx, rdx
    rcx = t322;

    // 0x1428916b0: add rcx, rax
    rcx = v9020;

    // 0x1428916bd: sub rax, rcx
    rax = t323;

    // 0x1428916c0: imul rax, r11
    rax = t324;

    // 0x1428916c4: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7157;

    // 0x1428916c8: sub rdx, rcx
    rdx = t325;

    // 0x1428916cb: sub rdx, rax
    rdx = t326;

    // 0x1428916ce: mov rdi, rdx
    rdi = v9082;

    // 0x1428916db: add rdx, rdi
    rdx = t327;

    // 0x1428916de: add rcx, qword ptr [rbp - 0xd8]
    rcx = t328;

    // 0x1428916e5: add rcx, rax
    rcx = t329;

    // 0x1428916f2: add rax, rcx
    rax = t330;

    // 0x1428916f9: add rax, rdx
    rax = v9120;

    // 0x14289170d: imul rax, rsi
    rax = t331;

    // 0x14289171b: imul rdx, rsi
    rdx = t332;

    // 0x142891729: add rcx, rdx
    rcx = t333;

    // 0x14289172c: imul rcx, r9
    rcx = v9165;

    // 0x142891730: sub rdx, rcx
    rdx = t334;

    // 0x14289173d: add rsi, rdx
    rsi = t335;

    // 0x142891744: sub rdx, rsi
    rdx = v9177;

    // 0x142891751: add rdi, rdx
    rdi = t336;

    // 0x142891754: imul rdi, r11
    rdi = t337;

    // 0x142891758: sub rdx, rdi
    rdx = t338;

    // 0x142891765: add r8, rdx
    r8 = t339;

    // 0x142891768: imul r8, r14
    r8 = v9231;

    // 0x14289176c: sub rdx, r8
    rdx = t340;

    // 0x142891779: add r9, rdx
    r9 = t341;

    // 0x142891780: add rax, qword ptr [rbp - 0x98]
    rax = t342;

    // 0x142891787: add rax, rcx
    rax = t343;

    // 0x14289178a: add rax, rsi
    rax = v9273;

    // 0x14289178d: add rax, rdi
    rax = t344;

    // 0x142891790: add rax, r8
    rax = t345;

    // 0x142891793: add rax, r9
    rax = v9297;

    // 0x1428917a0: add rcx, rax
    rcx = t346;

    // 0x1428917a3: add rcx, qword ptr [rbp - 8]
    rcx = t347;

    // 0x1428917a7: mov r12, r13
    r12 = v8259;

    // 0x1428917b1: pop rbp
    rbp = v2057;

    // 0x140406541: mov rsp, r12
    rsp = v9331;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8274;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8287;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8300;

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
    r9 = v8515;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8666;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8722;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8991;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140406551: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t348;
    *(uint8_t*)0x7fff001fee4e = t349;
    *(uint8_t*)0x7fff001fee4d = t350;
    *(uint8_t*)0x7fff001fee4c = t351;
    *(uint8_t*)0x7fff001fee4b = t352;
    *(uint8_t*)0x7fff001fee4a = t353;
    *(uint8_t*)0x7fff001fee49 = t354;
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
    *(uint8_t*)0x7fff001fee77 = t355;
    *(uint8_t*)0x7fff001fee76 = t356;
    *(uint8_t*)0x7fff001fee75 = t357;
    *(uint8_t*)0x7fff001fee74 = t358;
    *(uint8_t*)0x7fff001fee73 = t359;
    *(uint8_t*)0x7fff001fee72 = t360;
    *(uint8_t*)0x7fff001fee71 = t361;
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
    *(uint8_t*)0x7fff001fee97 = t362;
    *(uint8_t*)0x7fff001fee96 = t363;
    *(uint8_t*)0x7fff001fee95 = t364;
    *(uint8_t*)0x7fff001fee94 = t365;
    *(uint8_t*)0x7fff001fee93 = t366;
    *(uint8_t*)0x7fff001fee92 = t367;
    *(uint8_t*)0x7fff001fee91 = t368;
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
    *(uint8_t*)0x7fff001feecf = t369;
    *(uint8_t*)0x7fff001feece = t370;
    *(uint8_t*)0x7fff001feecd = t371;
    *(uint8_t*)0x7fff001feecc = t372;
    *(uint8_t*)0x7fff001feecb = t373;
    *(uint8_t*)0x7fff001feeca = t374;
    *(uint8_t*)0x7fff001feec9 = t375;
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
    *(uint8_t*)0x7fff001fee27 = t376;
    *(uint8_t*)0x7fff001fee26 = t377;
    *(uint8_t*)0x7fff001fee25 = t378;
    *(uint8_t*)0x7fff001fee24 = t379;
    *(uint8_t*)0x7fff001fee23 = t380;
    *(uint8_t*)0x7fff001fee22 = t381;
    *(uint8_t*)0x7fff001fee21 = t382;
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
    *(uint8_t*)0x7fff001fef2f = t383;
    *(uint8_t*)0x7fff001fef2e = t384;
    *(uint8_t*)0x7fff001fef2d = t385;
    *(uint8_t*)0x7fff001fef2c = t386;
    *(uint8_t*)0x7fff001fef2b = t387;
    *(uint8_t*)0x7fff001fef2a = t388;
    *(uint8_t*)0x7fff001fef29 = t389;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t390;
    *(uint8_t*)0x7fff001fef3e = t391;
    *(uint8_t*)0x7fff001fef3d = t392;
    *(uint8_t*)0x7fff001fef3c = t393;
    *(uint8_t*)0x7fff001fef3b = t394;
    *(uint8_t*)0x7fff001fef3a = t395;
    *(uint8_t*)0x7fff001fef39 = t396;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t397;
    *(uint8_t*)0x7fff001fef46 = t398;
    *(uint8_t*)0x7fff001fef45 = t399;
    *(uint8_t*)0x7fff001fef44 = t400;
    *(uint8_t*)0x7fff001fef43 = t401;
    *(uint8_t*)0x7fff001fef42 = t402;
    *(uint8_t*)0x7fff001fef41 = t403;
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
    *(uint8_t*)0x7fff001fef67 = t404;
    *(uint8_t*)0x7fff001fef66 = t405;
    *(uint8_t*)0x7fff001fef65 = t406;
    *(uint8_t*)0x7fff001fef64 = t407;
    *(uint8_t*)0x7fff001fef63 = t408;
    *(uint8_t*)0x7fff001fef62 = t409;
    *(uint8_t*)0x7fff001fef61 = t410;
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
    *(uint8_t*)0x7fff001fef97 = t411;
    *(uint8_t*)0x7fff001fef96 = t412;
    *(uint8_t*)0x7fff001fef95 = t413;
    *(uint8_t*)0x7fff001fef94 = t414;
    *(uint8_t*)0x7fff001fef93 = t415;
    *(uint8_t*)0x7fff001fef92 = t416;
    *(uint8_t*)0x7fff001fef91 = t417;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t418;
    *(uint8_t*)0x7fff001fef9e = t419;
    *(uint8_t*)0x7fff001fef9d = t420;
    *(uint8_t*)0x7fff001fef9c = t421;
    *(uint8_t*)0x7fff001fef9b = t422;
    *(uint8_t*)0x7fff001fef9a = t423;
    *(uint8_t*)0x7fff001fef99 = t424;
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
    *(uint8_t*)0x7fff001fefb7 = t425;
    *(uint8_t*)0x7fff001fefb6 = t426;
    *(uint8_t*)0x7fff001fefb5 = t427;
    *(uint8_t*)0x7fff001fefb4 = t428;
    *(uint8_t*)0x7fff001fefb3 = t429;
    *(uint8_t*)0x7fff001fefb2 = t430;
    *(uint8_t*)0x7fff001fefb1 = t431;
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

    // 0x14043eadb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140198406: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140198417: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14289030a: push rbp
    *(uint8_t*)0x7fff001fee37 = t404;
    *(uint8_t*)0x7fff001fee36 = t405;
    *(uint8_t*)0x7fff001fee35 = t406;
    *(uint8_t*)0x7fff001fee34 = t407;
    *(uint8_t*)0x7fff001fee33 = t408;
    *(uint8_t*)0x7fff001fee32 = t409;
    *(uint8_t*)0x7fff001fee31 = t410;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142890325: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t432;
    *(uint8_t*)0x7fff001fedf6 = t433;
    *(uint8_t*)0x7fff001fedf5 = t434;
    *(uint8_t*)0x7fff001fedf4 = t435;
    *(uint8_t*)0x7fff001fedf3 = t436;
    *(uint8_t*)0x7fff001fedf2 = t437;
    *(uint8_t*)0x7fff001fedf1 = t438;
    *(uint64_t*)0x7fff001fedf0 = v2794;

    // 0x14289033e: shr eax, 0x1f
    *(bytes<0>*)<sym> = t439;

    // 0x142890373: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6594d902ce5fe0ae;

    // 0x142890386: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x94a8d0580986eeca;

    // 0x14289038d: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2892;

    // 0x14289039e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x94a8d0580986eec9;

    // 0x1428903a5: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v2922;

    // 0x1428903d6: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0xc9;
    *(uint8_t*)0x7fff001fed5e = 0xb8;
    *(uint8_t*)0x7fff001fed5d = 0x39;
    *(uint8_t*)0x7fff001fed5c = 0xee;
    *(uint8_t*)0x7fff001fed5b = 0xed;
    *(uint8_t*)0x7fff001fed5a = 0x87;
    *(uint8_t*)0x7fff001fed59 = 0x6e;
    *(uint64_t*)0x7fff001fed58 = v2998;

    // 0x1428903e2: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t440;
    *(uint8_t*)0x7fff001fee0e = t441;
    *(uint8_t*)0x7fff001fee0d = t442;
    *(uint8_t*)0x7fff001fee0c = t443;
    *(uint8_t*)0x7fff001fee0b = t444;
    *(uint8_t*)0x7fff001fee0a = t445;
    *(uint8_t*)0x7fff001fee09 = t446;
    *(uint64_t*)0x7fff001fee08 = v3011;

    // 0x1428903eb: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t447;
    *(uint8_t*)0x7fff001fedbe = t448;
    *(uint8_t*)0x7fff001fedbd = t449;
    *(uint8_t*)0x7fff001fedbc = t450;
    *(uint8_t*)0x7fff001fedbb = t451;
    *(uint8_t*)0x7fff001fedba = t452;
    *(uint8_t*)0x7fff001fedb9 = t453;
    *(uint64_t*)0x7fff001fedb8 = v3024;

    // 0x1428903f4: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3037;

    // 0x142890400: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t454;
    *(uint8_t*)0x7fff001fece6 = t455;
    *(uint8_t*)0x7fff001fece5 = t456;
    *(uint8_t*)0x7fff001fece4 = t457;
    *(uint8_t*)0x7fff001fece3 = t458;
    *(uint8_t*)0x7fff001fece2 = t459;
    *(uint8_t*)0x7fff001fece1 = t460;
    *(uint64_t*)0x7fff001fece0 = v3050;

    // 0x14289040f: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t461;
    *(uint8_t*)0x7fff001fedfe = t462;
    *(uint8_t*)0x7fff001fedfd = t463;
    *(uint8_t*)0x7fff001fedfc = t464;
    *(uint8_t*)0x7fff001fedfb = t465;
    *(uint8_t*)0x7fff001fedfa = t466;
    *(uint8_t*)0x7fff001fedf9 = t467;
    *(uint64_t*)0x7fff001fedf8 = v3063;

    // 0x14289041b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3076;

    // 0x14289042a: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t468;
    *(uint8_t*)0x7fff001fed66 = t469;
    *(uint8_t*)0x7fff001fed65 = t470;
    *(uint8_t*)0x7fff001fed64 = t471;
    *(uint8_t*)0x7fff001fed63 = t472;
    *(uint8_t*)0x7fff001fed62 = t473;
    *(uint8_t*)0x7fff001fed61 = t474;
    *(uint64_t*)0x7fff001fed60 = v3089;

    // 0x142890439: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3102;

    // 0x142890448: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t475;
    *(uint8_t*)0x7fff001fecd6 = t476;
    *(uint8_t*)0x7fff001fecd5 = t477;
    *(uint8_t*)0x7fff001fecd4 = t478;
    *(uint8_t*)0x7fff001fecd3 = t479;
    *(uint8_t*)0x7fff001fecd2 = t480;
    *(uint8_t*)0x7fff001fecd1 = t481;
    *(uint64_t*)0x7fff001fecd0 = v3115;

    // 0x14289045f: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t482;
    *(uint8_t*)0x7fff001fed6e = t483;
    *(uint8_t*)0x7fff001fed6d = t484;
    *(uint8_t*)0x7fff001fed6c = t485;
    *(uint8_t*)0x7fff001fed6b = t486;
    *(uint8_t*)0x7fff001fed6a = t487;
    *(uint8_t*)0x7fff001fed69 = t488;
    *(uint64_t*)0x7fff001fed68 = v3130;

    // 0x14289046e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t489;
    *(uint8_t*)0x7fff001fedee = t490;
    *(uint8_t*)0x7fff001feded = t491;
    *(uint8_t*)0x7fff001fedec = t492;
    *(uint8_t*)0x7fff001fedeb = t493;
    *(uint8_t*)0x7fff001fedea = t494;
    *(uint8_t*)0x7fff001fede9 = t495;
    *(uint64_t*)0x7fff001fede8 = v3143;

    // 0x1428904fa: mov qword ptr [r8 + r9], r10
    *(uint8_t*)0x7fff001ff047 = t461;
    *(uint8_t*)0x7fff001ff046 = t462;
    *(uint8_t*)0x7fff001ff045 = t463;
    *(uint8_t*)0x7fff001ff044 = t464;
    *(uint8_t*)0x7fff001ff043 = t465;
    *(uint8_t*)0x7fff001ff042 = t466;
    *(uint8_t*)0x7fff001ff041 = t467;
    *(uint64_t*)0x7fff001ff040 = v3063;

    // 0x142890532: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0x60;
    *(uint8_t*)0x7fff001fecde = 0x38;
    *(uint8_t*)0x7fff001fecdd = 0xa9;
    *(uint8_t*)0x7fff001fecdc = 0x19;
    *(uint8_t*)0x7fff001fecdb = 0xda;
    *(uint8_t*)0x7fff001fecda = 0xd4;
    *(uint8_t*)0x7fff001fecd9 = 0x8d;
    *(uint64_t*)0x7fff001fecd8 = v3369;

    // 0x142890546: mov qword ptr [r8 + r10], rdi
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x7f;
    *(uint8_t*)0x7fff001ff034 = 0xff;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x1f;
    *(uint8_t*)0x7fff001ff031 = 0xf0;
    *(uint64_t*)0x7fff001ff030 = v3390;

    // 0x14289055a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3198;

    // 0x1428905d4: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v2873;

    // 0x1428905ed: mov qword ptr [r9 + rdi], rsi
    *(uint8_t*)0x7fff001ff027 = t496;
    *(uint8_t*)0x7fff001ff026 = t497;
    *(uint8_t*)0x7fff001ff025 = t498;
    *(uint8_t*)0x7fff001ff024 = t499;
    *(uint8_t*)0x7fff001ff023 = t500;
    *(uint8_t*)0x7fff001ff022 = t501;
    *(uint8_t*)0x7fff001ff021 = t502;
    *(uint64_t*)0x7fff001ff020 = v3570;

    // 0x142890630: movups xmmword ptr [rax + rsi], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x142890672: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x14289067c: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v3222;

    // 0x14289069d: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t503;
    *(uint8_t*)0x7fff001fee16 = t504;
    *(uint8_t*)0x7fff001fee15 = t505;
    *(uint8_t*)0x7fff001fee14 = t506;
    *(uint8_t*)0x7fff001fee13 = t507;
    *(uint8_t*)0x7fff001fee12 = t508;
    *(uint8_t*)0x7fff001fee11 = t509;
    *(uint64_t*)0x7fff001fee10 = v3204;

    // 0x1428906de: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3890;

    // 0x1428906f6: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t510;
    *(uint8_t*)0x7fff001fed06 = t511;
    *(uint8_t*)0x7fff001fed05 = t512;
    *(uint8_t*)0x7fff001fed04 = t513;
    *(uint8_t*)0x7fff001fed03 = t514;
    *(uint8_t*)0x7fff001fed02 = t515;
    *(uint8_t*)0x7fff001fed01 = t516;
    *(uint64_t*)0x7fff001fed00 = v3907;

    // 0x1428906fd: add qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t517;
    *(uint8_t*)0x7fff001fedee = t518;
    *(uint8_t*)0x7fff001feded = t519;
    *(uint8_t*)0x7fff001fedec = t520;
    *(uint8_t*)0x7fff001fedeb = t521;
    *(uint8_t*)0x7fff001fedea = t522;
    *(uint8_t*)0x7fff001fede9 = t523;
    *(uint64_t*)0x7fff001fede8 = t180;

    // 0x142890738: cmp rsi, rdi
    *(bytes<0>*)<sym> = t524;

    // 0x14289073b: adc r9d, r11d
    *(bytes<0>*)<sym> = t525;

    // 0x14289080b: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fedd8 = 0x20;

    // 0x142890815: mov dword ptr [rsi + r9], ecx
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint8_t*)0x7fff001ff048 = 0x20;
    *(uint32_t*)0x7fff001ff048 = 0x20;

    // 0x142890836: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4174;

    // 0x14289085a: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0xf6;
    *(uint8_t*)0x7fff001fee06 = 0x4d;
    *(uint8_t*)0x7fff001fee05 = 0x49;
    *(uint8_t*)0x7fff001fee04 = 0x38;
    *(uint8_t*)0x7fff001fee03 = 0x38;
    *(uint8_t*)0x7fff001fee02 = 0x4;
    *(uint8_t*)0x7fff001fee01 = 0x82;
    *(uint64_t*)0x7fff001fee00 = v2807;

    // 0x14289086e: cmp rax, rdi
    *(bytes<0>*)<sym> = t526;

    // 0x142890871: adc r8d, r11d
    *(bytes<0>*)<sym> = t527;

    // 0x142890877: mov dword ptr [rdx + r9], ecx
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x8;
    *(uint32_t*)0x7fff001ff038 = 0x8;

    // 0x1428908c3: lea r13d, [r10 + rax]
    *(bytes<0>*)<sym> = t528;

    // 0x1428908d7: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t529;
    *(uint8_t*)0x7fff001fedc6 = t530;
    *(uint8_t*)0x7fff001fedc5 = t531;
    *(uint8_t*)0x7fff001fedc4 = t532;
    *(uint8_t*)0x7fff001fedc3 = t533;
    *(uint8_t*)0x7fff001fedc2 = t534;
    *(uint8_t*)0x7fff001fedc1 = t535;
    *(uint64_t*)0x7fff001fedc0 = v4471;

    // 0x1428908e7: and edx, r15d
    *(bytes<0>*)<sym> = t536;

    // 0x1428908ea: and r13d, r15d
    *(bytes<0>*)<sym> = t536;

    // 0x1428908f8: mov eax, r11d
    *(bytes<0>*)<sym> = t537;

    // 0x1428908fe: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t538;
    *(uint8_t*)0x7fff001fed76 = t539;
    *(uint8_t*)0x7fff001fed75 = t540;
    *(uint8_t*)0x7fff001fed74 = t541;
    *(uint8_t*)0x7fff001fed73 = t542;
    *(uint8_t*)0x7fff001fed72 = t543;
    *(uint8_t*)0x7fff001fed71 = t544;
    *(uint64_t*)0x7fff001fed70 = v4451;

    // 0x142890905: shr eax, 0xf
    *(bytes<0>*)<sym> = t545;

    // 0x142890914: cmp r9w, dx
    *(bytes<0>*)<sym> = t546;

    // 0x14289091f: cmp r13w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142890927: add ecx, r11d
    *(bytes<0>*)<sym> = t547;

    // 0x14289092c: and edx, r15d
    *(bytes<0>*)<sym> = t548;

    // 0x142890935: and r15d, ecx
    *(bytes<0>*)<sym> = t549;

    // 0x142890938: shl ecx, 0xf
    *(bytes<0>*)<sym> = t550;

    // 0x14289093b: or ecx, r13d
    *(bytes<0>*)<sym> = t551;

    // 0x142890942: mov r13d, ebx
    *(bytes<0>*)<sym> = t552;

    // 0x142890945: shr r13d, 0x1e
    *(bytes<0>*)<sym> = t553;

    // 0x14289094c: cmp si, dx
    *(bytes<0>*)<sym> = t554;

    // 0x142890953: add eax, r11d
    *(bytes<0>*)<sym> = t547;

    // 0x142890956: test eax, 0x7fff
    *(bytes<0>*)<sym> = t555;

    // 0x142890964: cmp r15w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142890971: test r12d, 0x7fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14289098d: movzx eax, r13b
    *(bytes<0>*)<sym> = t556;
    *(bytes<0>*)<sym> = t557;

    // 0x142890991: shl eax, 0x1e
    *(bytes<0>*)<sym> = t558;

    // 0x142890994: and ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t559;

    // 0x14289099a: or ecx, eax
    *(bytes<0>*)<sym> = t560;

    // 0x1428909a7: sub eax, ecx
    *(bytes<0>*)<sym> = t561;

    // 0x1428909a9: add eax, 0x5e56d554
    *(bytes<0>*)<sym> = t562;

    // 0x1428909b2: add eax, ecx
    *(bytes<0>*)<sym> = t563;

    // 0x1428909d2: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4898;

    // 0x142890a20: mov ecx, edi
    *(bytes<0>*)<sym> = t564;

    // 0x142890a59: mov ecx, edx
    *(bytes<0>*)<sym> = t565;

    // 0x142890a81: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5097;

    // 0x142890aac: mov ecx, edi
    *(bytes<0>*)<sym> = t566;

    // 0x142890ab9: mov dword ptr [rdi + rcx], eax
    *(uint8_t*)0x7fff001ff02b = t567;
    *(uint8_t*)0x7fff001ff02a = t568;
    *(uint8_t*)0x7fff001ff029 = t569;
    *(uint8_t*)0x7fff001ff028 = t570;
    *(uint32_t*)0x7fff001ff028 = v4874;

    // 0x142890ad8: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5200;

    // 0x142890af4: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = t571;
    *(uint8_t*)0x7fff001fed26 = t572;
    *(uint8_t*)0x7fff001fed25 = t573;
    *(uint8_t*)0x7fff001fed24 = t574;
    *(uint8_t*)0x7fff001fed23 = t575;
    *(uint8_t*)0x7fff001fed22 = t576;
    *(uint8_t*)0x7fff001fed21 = t577;
    *(uint64_t*)0x7fff001fed20 = v5009;

    // 0x142890b12: mov ecx, edi
    *(bytes<0>*)<sym> = t578;

    // 0x142890b2d: cmp r8, rcx
    *(bytes<0>*)<sym> = t579;

    // 0x142890b34: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5322;

    // 0x142890b43: and ecx, eax
    *(bytes<0>*)<sym> = t580;

    // 0x142890b4c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t581;
    *(uint8_t*)0x7fff001fedd6 = t582;
    *(uint8_t*)0x7fff001fedd5 = t583;
    *(uint8_t*)0x7fff001fedd4 = t584;
    *(uint8_t*)0x7fff001fedd3 = t585;
    *(uint8_t*)0x7fff001fedd2 = t586;
    *(uint8_t*)0x7fff001fedd1 = t587;
    *(uint64_t*)0x7fff001fedd0 = v5340;

    // 0x142890b84: mov qword ptr [rax + r12], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5402;

    // 0x142890c23: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t588;
    *(uint8_t*)0x7fff001fede6 = t589;
    *(uint8_t*)0x7fff001fede5 = t590;
    *(uint8_t*)0x7fff001fede4 = t591;
    *(uint8_t*)0x7fff001fede3 = t592;
    *(uint8_t*)0x7fff001fede2 = t593;
    *(uint8_t*)0x7fff001fede1 = t594;
    *(uint64_t*)0x7fff001fede0 = v5578;

    // 0x142890c79: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t595;
    *(uint8_t*)0x7fff001fed2e = t596;
    *(uint8_t*)0x7fff001fed2d = t597;
    *(uint8_t*)0x7fff001fed2c = t598;
    *(uint8_t*)0x7fff001fed2b = t599;
    *(uint8_t*)0x7fff001fed2a = t600;
    *(uint8_t*)0x7fff001fed29 = t601;
    *(uint64_t*)0x7fff001fed28 = v5682;

    // 0x142890ca4: mov ecx, edi
    *(bytes<0>*)<sym> = t602;

    // 0x142890ce9: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t603;
    *(uint8_t*)0x7fff001fedce = t604;
    *(uint8_t*)0x7fff001fedcd = t605;
    *(uint8_t*)0x7fff001fedcc = t606;
    *(uint8_t*)0x7fff001fedcb = t607;
    *(uint8_t*)0x7fff001fedca = t608;
    *(uint8_t*)0x7fff001fedc9 = t609;
    *(uint64_t*)0x7fff001fedc8 = v5805;

    // 0x142890d2b: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t610;
    *(uint8_t*)0x7fff001fed36 = t611;
    *(uint8_t*)0x7fff001fed35 = t612;
    *(uint8_t*)0x7fff001fed34 = t613;
    *(uint8_t*)0x7fff001fed33 = t614;
    *(uint8_t*)0x7fff001fed32 = t615;
    *(uint8_t*)0x7fff001fed31 = t616;
    *(uint64_t*)0x7fff001fed30 = v5893;

    // 0x142890d54: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5941;

    // 0x142890d7c: mov dword ptr [rbp - 0x9c], r13d
    *(uint8_t*)0x7fff001fed97 = 0x77;
    *(uint8_t*)0x7fff001fed96 = 0x23;
    *(uint8_t*)0x7fff001fed95 = 0x83;
    *(uint8_t*)0x7fff001fed94 = 0x88;
    *(uint32_t*)0x7fff001fed94 = 0x77238388;

    // 0x142890de5: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x43;
    *(uint8_t*)0x7fff001fed1e = 0xbb;
    *(uint8_t*)0x7fff001fed1d = 0xfc;
    *(uint8_t*)0x7fff001fed1c = 0xfe;
    *(uint8_t*)0x7fff001fed1b = 0xb9;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0x9f;
    *(uint64_t*)0x7fff001fed18 = v6103;

    // 0x142890df4: and eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t617;

    // 0x142890dfa: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t618;
    *(uint8_t*)0x7fff001fedfe = t619;
    *(uint8_t*)0x7fff001fedfd = t620;
    *(uint8_t*)0x7fff001fedfc = t621;
    *(uint8_t*)0x7fff001fedfb = t622;
    *(uint8_t*)0x7fff001fedfa = t623;
    *(uint8_t*)0x7fff001fedf9 = t624;
    *(uint64_t*)0x7fff001fedf8 = v6138;

    // 0x142890ecf: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6386;

    // 0x142890f2b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xffd8f328b6528c2e;

    // 0x142890f63: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6563;

    // 0x142890f71: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x23;
    *(uint8_t*)0x7fff001fedd6 = 0xe8;
    *(uint8_t*)0x7fff001fedd5 = 0x58;
    *(uint8_t*)0x7fff001fedd4 = 0xb;
    *(uint8_t*)0x7fff001fedd3 = 0x2a;
    *(uint8_t*)0x7fff001fedd2 = 0xcd;
    *(uint8_t*)0x7fff001fedd1 = 0x7a;
    *(uint64_t*)0x7fff001fedd0 = v6592;

    // 0x142890f99: movzx eax, al
    *(bytes<0>*)<sym> = t625;
    *(bytes<0>*)<sym> = t626;

    // 0x142890f9c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t627;
    *(uint8_t*)0x7fff001fee1e = t628;
    *(uint8_t*)0x7fff001fee1d = t629;
    *(uint8_t*)0x7fff001fee1c = t630;
    *(uint8_t*)0x7fff001fee1b = t631;
    *(uint8_t*)0x7fff001fee1a = t632;
    *(uint8_t*)0x7fff001fee19 = t633;
    *(uint64_t*)0x7fff001fee18 = v6661;

    // 0x142890fe1: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t634;
    *(uint8_t*)0x7fff001fed3e = t635;
    *(uint8_t*)0x7fff001fed3d = t636;
    *(uint8_t*)0x7fff001fed3c = t637;
    *(uint8_t*)0x7fff001fed3b = t638;
    *(uint8_t*)0x7fff001fed3a = t639;
    *(uint8_t*)0x7fff001fed39 = t640;
    *(uint64_t*)0x7fff001fed38 = v6688;

    // 0x142891049: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6854;

    // 0x142891064: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xae975ffc3f081a02;

    // 0x1428910a6: mov qword ptr [rdi + rax], rcx
    *(uint8_t*)0x7fff001ff00f = t641;
    *(uint8_t*)0x7fff001ff00e = t642;
    *(uint8_t*)0x7fff001ff00d = t643;
    *(uint8_t*)0x7fff001ff00c = t644;
    *(uint8_t*)0x7fff001ff00b = t645;
    *(uint8_t*)0x7fff001ff00a = t646;
    *(uint8_t*)0x7fff001ff009 = t647;
    *(uint64_t*)0x7fff001ff008 = v6951;

    // 0x1428910c4: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7e624e59d298aded;

    // 0x14289110b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7d7357dbbb6f98a8;

    // 0x14289114f: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x9f;
    *(uint8_t*)0x7fff001fedde = 0xbc;
    *(uint8_t*)0x7fff001feddd = 0xea;
    *(uint8_t*)0x7fff001feddc = 0x14;
    *(uint8_t*)0x7fff001feddb = 0xea;
    *(uint8_t*)0x7fff001fedda = 0x8c;
    *(uint8_t*)0x7fff001fedd9 = 0x4f;
    *(uint64_t*)0x7fff001fedd8 = v7157;

    // 0x142891177: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t648;
    *(uint8_t*)0x7fff001fee2e = t649;
    *(uint8_t*)0x7fff001fee2d = t650;
    *(uint8_t*)0x7fff001fee2c = t651;
    *(uint8_t*)0x7fff001fee2b = t652;
    *(uint8_t*)0x7fff001fee2a = t653;
    *(uint8_t*)0x7fff001fee29 = t654;
    *(uint64_t*)0x7fff001fee28 = v7215;

    // 0x1428911fe: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t655;
    *(uint8_t*)0x7fff001fee0e = t656;
    *(uint8_t*)0x7fff001fee0d = t657;
    *(uint8_t*)0x7fff001fee0c = t658;
    *(uint8_t*)0x7fff001fee0b = t631;
    *(uint8_t*)0x7fff001fee0a = t632;
    *(uint8_t*)0x7fff001fee09 = t633;
    *(uint64_t*)0x7fff001fee08 = v7369;

    // 0x14289122d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t659;
    *(uint8_t*)0x7fff001fedee = t660;
    *(uint8_t*)0x7fff001feded = t661;
    *(uint8_t*)0x7fff001fedec = t662;
    *(uint8_t*)0x7fff001fedeb = t663;
    *(uint8_t*)0x7fff001fedea = t664;
    *(uint8_t*)0x7fff001fede9 = t665;
    *(uint64_t*)0x7fff001fede8 = v7453;

    // 0x1428912b2: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7102;

    // 0x1428912bd: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t666;
    *(uint8_t*)0x7fff001fedbe = t667;
    *(uint8_t*)0x7fff001fedbd = t668;
    *(uint8_t*)0x7fff001fedbc = t669;
    *(uint8_t*)0x7fff001fedbb = t670;
    *(uint8_t*)0x7fff001fedba = t671;
    *(uint8_t*)0x7fff001fedb9 = t672;
    *(uint64_t*)0x7fff001fedb8 = v7638;

    // 0x1428912d4: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7669;

    // 0x14289130a: mov ecx, esi
    *(bytes<0>*)<sym> = t673;

    // 0x142891316: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7742;

    // 0x142891344: mov ecx, esi
    *(bytes<0>*)<sym> = t674;

    // 0x142891349: xor edi, r8d
    *(bytes<0>*)<sym> = t675;

    // 0x14289134c: imul eax, edi
    *(bytes<0>*)<sym> = t676;

    // 0x14289134f: xor r10d, r9d
    *(bytes<0>*)<sym> = t677;

    // 0x142891352: imul edx, r10d
    *(bytes<0>*)<sym> = t678;

    // 0x142891356: xor edx, eax
    *(bytes<0>*)<sym> = t679;

    // 0x14289135a: xor eax, 0xfd2eabbb
    *(bytes<0>*)<sym> = t680;

    // 0x142891361: xor edx, 0xb133fbcd
    *(bytes<0>*)<sym> = t681;

    // 0x142891367: add edx, 0x5d9f6cef
    *(bytes<0>*)<sym> = t682;

    // 0x14289136d: imul edx, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t683;

    // 0x142891374: add eax, edx
    *(bytes<0>*)<sym> = t684;

    // 0x142891376: add eax, 0x57c47f31
    *(bytes<0>*)<sym> = t685;

    // 0x142891381: movzx ecx, cl
    *(bytes<0>*)<sym> = t686;
    *(bytes<0>*)<sym> = t687;

    // 0x142891386: and edx, 0x1f
    *(bytes<0>*)<sym> = t688;

    // 0x14289138c: sub esi, edx
    *(bytes<0>*)<sym> = t689;

    // 0x142891390: shl edx, cl
    *(bytes<0>*)<sym> = t690;

    // 0x142891394: shr eax, cl
    *(bytes<0>*)<sym> = t691;

    // 0x142891396: or eax, edx
    *(bytes<0>*)<sym> = t692;

    // 0x1428913b0: or eax, r11d
    *(bytes<0>*)<sym> = t693;

    // 0x1428913b3: lea r9d, [r14 + r11]
    *(bytes<0>*)<sym> = t693;

    // 0x1428913d4: and edx, r13d
    *(bytes<0>*)<sym> = t694;

    // 0x1428913ee: lea ebx, [r15 + rax]
    *(bytes<0>*)<sym> = t695;

    // 0x1428913f2: or r15d, eax
    *(bytes<0>*)<sym> = t695;

    // 0x1428913f7: cmp edi, edx
    *(bytes<0>*)<sym> = t696;

    // 0x1428913ff: cmp r9d, edx
    *(bytes<0>*)<sym> = t696;

    // 0x142891406: add ebx, esi
    *(bytes<0>*)<sym> = t697;

    // 0x14289140a: and edx, r13d
    *(bytes<0>*)<sym> = t698;

    // 0x14289140d: sub ebx, r15d
    *(bytes<0>*)<sym> = t699;

    // 0x142891410: sub ebx, edi
    *(bytes<0>*)<sym> = t700;

    // 0x142891412: and r13d, ebx
    *(bytes<0>*)<sym> = t701;

    // 0x142891427: or ebx, r11d
    *(bytes<0>*)<sym> = t702;

    // 0x14289142c: cmp r8d, edx
    *(bytes<0>*)<sym> = t703;

    // 0x142891432: add eax, esi
    *(bytes<0>*)<sym> = t704;

    // 0x142891437: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t705;

    // 0x142891440: and r8d, esi
    *(bytes<0>*)<sym> = t706;

    // 0x142891443: or r8d, ecx
    *(bytes<0>*)<sym> = t707;

    // 0x142891448: cmp r13d, edx
    *(bytes<0>*)<sym> = t708;

    // 0x142891456: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001fee47 = t709;
    *(uint8_t*)0x7fff001fee46 = t710;
    *(uint8_t*)0x7fff001fee45 = t711;
    *(uint8_t*)0x7fff001fee44 = t712;
    *(uint8_t*)0x7fff001fee43 = t713;
    *(uint8_t*)0x7fff001fee42 = t714;
    *(uint8_t*)0x7fff001fee41 = t715;
    *(uint64_t*)0x7fff001fee40 = v8261;

    // 0x14289145e: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t716;
    *(uint8_t*)0x7fff001fee4e = t717;
    *(uint8_t*)0x7fff001fee4d = t718;
    *(uint8_t*)0x7fff001fee4c = t719;
    *(uint8_t*)0x7fff001fee4b = t720;
    *(uint8_t*)0x7fff001fee4a = t721;
    *(uint8_t*)0x7fff001fee49 = t722;
    *(uint64_t*)0x7fff001fee48 = v8274;

    // 0x142891466: mov qword ptr [r13 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t723;
    *(uint8_t*)0x7fff001fee76 = t724;
    *(uint8_t*)0x7fff001fee75 = t725;
    *(uint8_t*)0x7fff001fee74 = t726;
    *(uint8_t*)0x7fff001fee73 = t727;
    *(uint8_t*)0x7fff001fee72 = t728;
    *(uint8_t*)0x7fff001fee71 = t729;
    *(uint64_t*)0x7fff001fee70 = v8287;

    // 0x142891471: mov qword ptr [r13 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v8300;

    // 0x142891478: add r15d, edi
    *(bytes<0>*)<sym> = t730;

    // 0x14289147b: neg r15d
    *(bytes<0>*)<sym> = t731;

    // 0x142891480: test r15d, 0x3fffff
    *(bytes<0>*)<sym> = t732;

    // 0x14289148a: and ecx, edi
    *(bytes<0>*)<sym> = t733;

    // 0x14289148c: or ecx, eax
    *(bytes<0>*)<sym> = t734;

    // 0x14289148e: add ecx, ebx
    *(bytes<0>*)<sym> = t735;

    // 0x142891490: add r14d, r11d
    *(bytes<0>*)<sym> = t702;

    // 0x142891493: add r14d, r8d
    *(bytes<0>*)<sym> = t736;

    // 0x142891496: sub r14d, ecx
    *(bytes<0>*)<sym> = t737;

    // 0x1428914f2: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t738;
    *(uint8_t*)0x7fff001fef2e = t739;
    *(uint8_t*)0x7fff001fef2d = t740;
    *(uint8_t*)0x7fff001fef2c = t741;
    *(uint8_t*)0x7fff001fef2b = t742;
    *(uint8_t*)0x7fff001fef2a = t743;
    *(uint8_t*)0x7fff001fef29 = t744;
    *(uint64_t*)0x7fff001fef28 = v8515;

    // 0x14289152e: cmp qword ptr [rbp - 0x118], 0
    *(bytes<0>*)<sym> = v6103;

    // 0x142891584: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t745;
    *(uint8_t*)0x7fff001fef36 = t746;
    *(uint8_t*)0x7fff001fef35 = t747;
    *(uint8_t*)0x7fff001fef34 = t748;
    *(uint8_t*)0x7fff001fef33 = t749;
    *(uint8_t*)0x7fff001fef32 = t750;
    *(uint8_t*)0x7fff001fef31 = t751;
    *(uint64_t*)0x7fff001fef30 = v8666;

    // 0x1428915d7: imul ecx, r8d
    *(bytes<0>*)<sym> = t752;

    // 0x1428915db: lea esi, [rax + rcx]
    *(bytes<0>*)<sym> = t753;

    // 0x1428915de: add esi, 0x7ffa8c77
    *(bytes<0>*)<sym> = t754;

    // 0x1428915f1: shl eax, cl
    *(bytes<0>*)<sym> = t755;

    // 0x1428915f3: mov qword ptr [r13 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t756;
    *(uint8_t*)0x7fff001fef3e = t757;
    *(uint8_t*)0x7fff001fef3d = t758;
    *(uint8_t*)0x7fff001fef3c = t759;
    *(uint8_t*)0x7fff001fef3b = t760;
    *(uint8_t*)0x7fff001fef3a = t761;
    *(uint8_t*)0x7fff001fef39 = t762;
    *(uint64_t*)0x7fff001fef38 = v8722;

    // 0x1428915fa: shr esi, 0x1d
    *(bytes<0>*)<sym> = t763;

    // 0x1428915fd: or esi, eax
    *(bytes<0>*)<sym> = t764;

    // 0x14289167c: mov qword ptr [r13 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t765;
    *(uint8_t*)0x7fff001fefb6 = t766;
    *(uint8_t*)0x7fff001fefb5 = t767;
    *(uint8_t*)0x7fff001fefb4 = t768;
    *(uint8_t*)0x7fff001fefb3 = t769;
    *(uint8_t*)0x7fff001fefb2 = t770;
    *(uint8_t*)0x7fff001fefb1 = t771;
    *(uint64_t*)0x7fff001fefb0 = v8991;

    // 0x1428916fc: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t772;
    *(uint8_t*)0x7fff001fefde = t773;
    *(uint8_t*)0x7fff001fefdd = t774;
    *(uint8_t*)0x7fff001fefdc = t775;
    *(uint8_t*)0x7fff001fefdb = t776;
    *(uint8_t*)0x7fff001fefda = t777;
    *(uint8_t*)0x7fff001fefd9 = t778;
    *(uint64_t*)0x7fff001fefd8 = v9132;

    // 0x140406544: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x65;
    *(uint64_t*)0x7fff001fee38 = 0x140406549;

    // 0x140406551: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x65;
    *(uint64_t*)0x7fff001feff8 = 0x140406555;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t779;
    *(uint8_t*)0x7fff001ff0f0 = t779;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t780;
    *(uint8_t*)0x7fff001ff0f0 = t780;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t781;
    *(uint8_t*)0x7fff001ff0f0 = t781;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t782;
    *(uint8_t*)0x7fff001ff0f0 = t782;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t783;
    *(uint8_t*)0x7fff001ff0f0 = t783;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t784;
    *(uint8_t*)0x7fff001ff0f0 = t784;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t785;
    *(uint8_t*)0x7fff001ff0f0 = t785;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t786;
    *(uint8_t*)0x7fff001ff0f0 = t786;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t787;
    *(uint8_t*)0x7fff001ff0f0 = t787;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t788;
    *(uint8_t*)0x7fff001ff0f0 = t788;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t789;
    *(uint8_t*)0x7fff001ff0f0 = t789;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t790;
    *(uint8_t*)0x7fff001ff0f0 = t790;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t791;
    *(uint8_t*)0x7fff001ff0f0 = t791;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t792;
    *(uint8_t*)0x7fff001ff0f0 = t792;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t793;
    *(uint8_t*)0x7fff001ff0f0 = t793;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t794;
    *(uint8_t*)0x7fff001ff0f0 = t794;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t795;
    *(uint8_t*)0x7fff001ff0f0 = t795;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t796;
    *(uint8_t*)0x7fff001ff0f0 = t796;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t797;
    *(uint8_t*)0x7fff001ff0f0 = t797;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t798;
    *(uint8_t*)0x7fff001ff0f0 = t798;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t799;
    *(uint8_t*)0x7fff001ff0f0 = t799;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t800;
    *(uint8_t*)0x7fff001ff0f0 = t800;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t801;
    *(uint8_t*)0x7fff001ff0f0 = t801;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t802;
    *(uint8_t*)0x7fff001ff0f0 = t802;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t803;
    *(uint8_t*)0x7fff001ff0f0 = t803;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t804;
    *(uint8_t*)0x7fff001ff0f0 = t804;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t805;
    *(uint8_t*)0x7fff001ff0f0 = t805;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t806;
    *(uint8_t*)0x7fff001ff0f0 = t806;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t807;
    *(uint8_t*)0x7fff001ff0f0 = t807;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t808;
    *(uint8_t*)0x7fff001ff0f0 = t808;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t809;
    *(uint8_t*)0x7fff001ff0f0 = t809;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t810;
    *(uint8_t*)0x7fff001ff0f0 = t810;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t811;
    *(uint8_t*)0x7fff001ff0f0 = t811;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t812;
    *(uint8_t*)0x7fff001ff0f0 = t812;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t813;
    *(uint8_t*)0x7fff001ff0f0 = t813;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t814;
    *(uint8_t*)0x7fff001ff0f0 = t814;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t815;
    *(uint8_t*)0x7fff001ff0f0 = t815;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t816;
    *(uint8_t*)0x7fff001ff0f0 = t816;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t817;
    *(uint8_t*)0x7fff001ff0f0 = t817;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t818;
    *(uint8_t*)0x7fff001ff0f0 = t818;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t819;
    *(uint8_t*)0x7fff001ff0f0 = t819;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t820;
    *(uint8_t*)0x7fff001ff0f0 = t820;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff0f0 = t821;
    *(uint8_t*)0x7fff001ff0f0 = t821;
```
