# Devirtualized pseudocode — chain driver_140427927

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140427927` |
| seed | `0x79ad47b89a2414d3` |
| insns_emulated | `1289` |
| expected_insns | `1073` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1163 |
| raw mem_writes | 1377 |
| stmts after lifting | 2540 |
| constant-only writes before fold | 1372 |
| constant-only writes after fold  | 1372 |
| byte-stores coalesced | 143 |
| stmts killed by DCE | 880 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feea0
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2835 & v2833)
    t2 = (0xd4 + v2805)
    t3 = (v2844 & v2833)
    t4 = (v2853 >> 0x22)
    t5 = zext<?>(v2870)
    t6 = (v2871 << 0x22)
    t7 = (v2879 | v2846)
    t8 = (v2904 - v2886)
    t9 = (v3013 - v2886)
   t10 = (v3206 - v3130)
   t11 = (v3208 + v2902)
   t12 = (v3227 - v3199)
   t13 = (v3208 + v3015)
   t14 = (v3241 - v3199)
   t15 = (v3199 + v3130)
   t16 = (v3273 + v3281)
   t17 = (v3408 - v3015)
   t18 = (v3501 - v3534)
   t19 = (v3526 + v3538)
   t20 = (v3556 + v3534)
   t21 = (v3560 + v2795)
   t22 = (v3568 + 0xfffffffffffffee0)
   t23 = -(v3560)
   t24 = (v3925 ^ v3921)
   t25 = (v3927 * v3921)
   t26 = (v3938 >> 0x3c)
   t27 = (v3947 >> 0x20)
   t28 = (v3949 >> (zext<64>(extract<7:0>(v3940)) & 0x3f))
   t29 = (v3956 ^ v3934)
   t30 = (v3970 ^ v3974)
   t31 = (v3976 * v3974)
   t32 = (v3987 >> 0x3c)
   t33 = (v3996 >> 0x20)
   t34 = (v3998 >> (zext<64>(extract<7:0>(v3989)) & 0x3f))
   t35 = (v3963 * v3921)
   t36 = (v4005 ^ v3983)
   t37 = (v4016 * v3974)
   t38 = (v4023 ^ v4012)
   t39 = (v4034 ^ v4036)
   t40 = (v4038 * v4036)
   t41 = (v4049 >> 0x3c)
   t42 = (v4058 >> 0x20)
   t43 = (v4060 >> (zext<64>(extract<7:0>(v4051)) & 0x3f))
   t44 = (v4074 + v4027)
   t45 = (v4067 ^ v4045)
   t46 = (v4084 * v4036)
   t47 = (v4091 ^ v4012)
   t48 = (v4102 ^ v4095)
   t49 = (v4111 ^ v4113)
   t50 = (v4115 * v4113)
   t51 = (v4126 >> 0x3c)
   t52 = (v4135 >> 0x20)
   t53 = (v4137 >> (zext<64>(extract<7:0>(v4128)) & 0x3f))
   t54 = (v4144 ^ v4122)
   t55 = (v4151 * v4113)
   t56 = (v4158 ^ v4012)
   t57 = (v4169 ^ v4162)
   t58 = (v4171 | v4104)
   t59 = concat(0x0, ((v4207 == 1) ? 0x1 : 0x0))
   t60 = (v4211 ^ v4213)
   t61 = (v4215 * v4213)
   t62 = (v4226 >> 0x3c)
   t63 = (v4235 >> 0x20)
   t64 = (v4237 >> (zext<64>(extract<7:0>(v4228)) & 0x3f))
   t65 = (v4244 ^ v4222)
   t66 = (v4251 * v4213)
   t67 = (v4258 ^ v4012)
   t68 = concat(0x0, ((v4284 == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v4288)
   t70 = (v4289 * v4076)
   t71 = (v4531 - v4338)
   t72 = (v4541 + v4338)
   t73 = (v4748 - v4740)
   t74 = (v4800 + v4750)
   t75 = (v5138 - v5103)
   t76 = (v5103 + v5148)
   t77 = (v5167 - v5165)
   t78 = (v5189 - v5181)
   t79 = (v5203 ^ v5199)
   t80 = (v5205 * v5199)
   t81 = (v5216 >> 0x3c)
   t82 = (v5225 >> 0x20)
   t83 = (v5227 >> (zext<64>(extract<7:0>(v5218)) & 0x3f))
   t84 = (v5243 ^ v5241)
   t85 = (v5245 * v5241)
   t86 = (v5256 >> 0x3c)
   t87 = (v5265 >> 0x20)
   t88 = (v5267 >> (zext<64>(extract<7:0>(v5258)) & 0x3f))
   t89 = (v5234 ^ v5212)
   t90 = (v5281 * v5199)
   t91 = (v5274 ^ v5252)
   t92 = (v5292 * v5241)
   t93 = (v5288 ^ v5299)
   t94 = (v5310 ^ v5303)
   t95 = (v5321 ^ v5319)
   t96 = (v5323 * v5319)
   t97 = (v5334 >> 0x3c)
   t98 = (v5343 >> 0x20)
   t99 = (v5345 >> (zext<64>(extract<7:0>(v5336)) & 0x3f))
  t100 = (v5352 ^ v5330)
  t101 = (v5359 * v5319)
  t102 = (v5366 ^ v5299)
  t103 = (v5377 ^ v5370)
  t104 = (v5388 ^ v5386)
  t105 = (v5390 * v5386)
  t106 = (v5401 >> 0x3c)
  t107 = (v5410 >> 0x20)
  t108 = (v5412 >> (zext<64>(extract<7:0>(v5403)) & 0x3f))
  t109 = (v5379 | v5312)
  t110 = (v5419 ^ v5397)
  t111 = (v5433 * v5386)
  t112 = (v5440 ^ v5299)
  t113 = (v5451 ^ v5444)
  t114 = (v5453 | v5426)
  t115 = concat(0x0, ((v5502 == 1) ? 0x1 : 0x0))
  t116 = (v5510 ^ v5508)
  t117 = (v5512 * v5508)
  t118 = (v5523 >> 0x3c)
  t119 = (v5532 >> 0x20)
  t120 = (v5534 >> (zext<64>(extract<7:0>(v5525)) & 0x3f))
  t121 = zext<?>(v5548)
  t122 = (v5541 ^ v5519)
  t123 = (v5556 * v5508)
  t124 = (v5563 ^ v5299)
  t125 = (v5567 - v5103)
  t126 = (v5574 - v5148)
  t127 = (v5590 - v5475)
  t128 = (v5606 + v5598)
  t129 = (v5103 + v3048)
  t130 = (v5616 + v5148)
  t131 = (v5632 + v5475)
  t132 = (v5648 + v5640)
  t133 = (v5608 * v5549)
  t134 = (v5650 + v5658)
  t135 = (v5694 - v5692)
  t136 = concat(extract<63:8>(v5658), 0x0)
  t137 = concat(extract<63:8>(v5658), 0x50)
  t138 = -(v5774)
  t139 = (v5696 - v5788)
  t140 = (v5814 - v5774)
  t141 = (v5829 - v5784)
  t142 = (v5845 + v5837)
  t143 = (v5784 + v5774)
  t144 = (v5865 - v5881)
  t145 = (v5873 + v5881)
  t146 = (v5885 * v5549)
  t147 = (v5893 + v5901)
  t148 = (v5944 - v5926)
  t149 = (v5946 + v5954)
  t150 = (v6683 - v6693)
  t151 = (v6697 * v6723)
  t152 = (v6715 + v6725)
  t153 = (v6748 | v6691)
  t154 = (v6779 * v6768)
  t155 = (v6848 & v6850)
  t156 = (v6838 & v6850)
  t157 = (v6827 >> 0x22)
  t158 = zext<?>(v6882)
  t159 = zext<?>(v6898)
  t160 = zext<?>(v6922)
  t161 = (v6923 << 0x22)
  t162 = (v6945 - v6938)
  t163 = (v6947 * v6791)
  t164 = (v6955 + v6938)
  t165 = (v7109 - v7107)
  t166 = (v7111 - v7100)
  t167 = (v7129 + v7127)
  t168 = concat(extract<63:8>(v7127), 0x50)
  t169 = (v7157 * v7131)
  t170 = (v7168 + v7107)
  t171 = (v7170 + v7100)
  t172 = (v7197 | v6752)
  t173 = (v7178 - v7211)
  t174 = (v7204 | v7032)
  t175 = (v7221 * v7213)
  t176 = (v7228 + v7211)
  t177 = (v7164 + v7180)
  t178 = concat(extract<63:8>(v7746), 0x1)
  t179 = (v7841 - v7831)
  t180 = (v7843 * v6768)
  t181 = (v7851 + v7831)
  t182 = zext<?>(v7874)
  t183 = (v7877 - v7875)
  t184 = -(v7893)
  t185 = (v7911 - v7907)
  t186 = (v7180 - v7875)
  t187 = (v7951 - v7907)
  t188 = (v7907 + v7893)
  t189 = (v7975 - v7993)
  t190 = (v7983 + v7993)
  t191 = (v7997 * v8013)
  t192 = (v8005 + v8015)
  t193 = (v8201 * v8013)
  t194 = (v8245 + v8209)
  t195 = (v8253 + v7694)
  t196 = (v8269 + v8261)
  t197 = (v8447 * v8445)
  t198 = (v8453 >> 0x20)
  t199 = (v8462 >> 0x3c)
  t200 = (v8455 >> (zext<64>(extract<7:0>(v8464)) & 0x3f))
  t201 = (v8471 ^ v8449)
  t202 = (v8478 * v8445)
  t203 = (v8485 ^ v8441)
  t204 = (v8509 * v8489)
  t205 = (v8515 ^ v8441)
  t206 = (v8517 ^ v8511)
  t207 = (v8489 * v8443)
  t208 = (v8535 - v8531)
  t209 = (v8667 * v8665)
  t210 = (v8673 >> 0x20)
  t211 = (v8682 >> 0x3c)
  t212 = (v8675 >> (zext<64>(extract<7:0>(v8684)) & 0x3f))
  t213 = (v8691 ^ v8669)
  t214 = (v8700 * v8665)
  t215 = (v8707 ^ v8663)
  t216 = (v8698 * v8711)
  t217 = -(v8718)
  t218 = zext<?>(v8734)
  t219 = zext<?>(v8741)
  t220 = (v8758 * v8711)
  t221 = -(v8760)
  t222 = (v8776 * v8711)
  t223 = -(v8778)
  t224 = (v8794 * v8711)
  t225 = (v8800 ^ v8663)
  t226 = (v8802 ^ v8796)
  t227 = (v8832 * v8711)
  t228 = (v8838 - v8834)
  t229 = (v8922 * v8920)
  t230 = (v8928 >> 0x20)
  t231 = (v8937 >> 0x3c)
  t232 = (v8930 >> (zext<64>(extract<7:0>(v8939)) & 0x3f))
  t233 = (v8946 ^ v8924)
  t234 = (v8955 * v8920)
  t235 = (v8962 ^ v8916)
  t236 = (v8987 * v8966)
  t237 = -(v8989)
  t238 = (v9005 * v8966)
  t239 = (v9011 ^ v8916)
  t240 = (v9013 ^ v9007)
  t241 = (v9027 * v8966)
  t242 = (v9033 - v9029)
  t243 = (v9099 * v9097)
  t244 = (v9105 >> 0x20)
  t245 = (v9114 >> 0x3c)
  t246 = (v9107 >> (zext<64>(extract<7:0>(v9116)) & 0x3f))
  t247 = (v9123 ^ v9101)
  t248 = (v9130 * v9097)
  t249 = (v9137 ^ v9095)
  t250 = (v9148 * v9141)
  t251 = (v9154 ^ v9150)
  t252 = (v9163 * v9141)
  t253 = (v9169 ^ v9165)
  t254 = (v9178 * v9141)
  t255 = (v9184 ^ v9180)
  t256 = extract<63:56>(v2048)
  t257 = extract<55:48>(v2048)
  t258 = extract<47:40>(v2048)
  t259 = extract<39:32>(v2048)
  t260 = extract<31:24>(v2048)
  t261 = extract<23:16>(v2048)
  t262 = extract<15:8>(v2048)
  t263 = extract<63:56>(v2050)
  t264 = extract<55:48>(v2050)
  t265 = extract<47:40>(v2050)
  t266 = extract<39:32>(v2050)
  t267 = extract<31:24>(v2050)
  t268 = extract<23:16>(v2050)
  t269 = extract<15:8>(v2050)
  t270 = extract<63:56>(v2054)
  t271 = extract<55:48>(v2054)
  t272 = extract<47:40>(v2054)
  t273 = extract<39:32>(v2054)
  t274 = extract<31:24>(v2054)
  t275 = extract<23:16>(v2054)
  t276 = extract<15:8>(v2054)
  t277 = extract<63:56>(v2058)
  t278 = extract<55:48>(v2058)
  t279 = extract<47:40>(v2058)
  t280 = extract<39:32>(v2058)
  t281 = extract<31:24>(v2058)
  t282 = extract<23:16>(v2058)
  t283 = extract<15:8>(v2058)
  t284 = extract<63:56>(v2056)
  t285 = extract<55:48>(v2056)
  t286 = extract<47:40>(v2056)
  t287 = extract<39:32>(v2056)
  t288 = extract<31:24>(v2056)
  t289 = extract<23:16>(v2056)
  t290 = extract<15:8>(v2056)
  t291 = extract<63:56>(v2051)
  t292 = extract<55:48>(v2051)
  t293 = extract<47:40>(v2051)
  t294 = extract<39:32>(v2051)
  t295 = extract<31:24>(v2051)
  t296 = extract<23:16>(v2051)
  t297 = extract<15:8>(v2051)
  t298 = extract<63:56>(v2053)
  t299 = extract<55:48>(v2053)
  t300 = extract<47:40>(v2053)
  t301 = extract<39:32>(v2053)
  t302 = extract<31:24>(v2053)
  t303 = extract<23:16>(v2053)
  t304 = extract<15:8>(v2053)
  t305 = extract<63:56>(v2055)
  t306 = extract<55:48>(v2055)
  t307 = extract<47:40>(v2055)
  t308 = extract<39:32>(v2055)
  t309 = extract<31:24>(v2055)
  t310 = extract<23:16>(v2055)
  t311 = extract<15:8>(v2055)
  t312 = extract<63:56>(v2057)
  t313 = extract<55:48>(v2057)
  t314 = extract<47:40>(v2057)
  t315 = extract<39:32>(v2057)
  t316 = extract<31:24>(v2057)
  t317 = extract<23:16>(v2057)
  t318 = extract<15:8>(v2057)
  t319 = extract<63:56>(v2403)
  t320 = extract<55:48>(v2403)
  t321 = extract<47:40>(v2403)
  t322 = extract<39:32>(v2403)
  t323 = extract<31:24>(v2403)
  t324 = extract<23:16>(v2403)
  t325 = extract<15:8>(v2403)
  t326 = extract<63:56>(v2059)
  t327 = extract<55:48>(v2059)
  t328 = extract<47:40>(v2059)
  t329 = extract<39:32>(v2059)
  t330 = extract<31:24>(v2059)
  t331 = extract<23:16>(v2059)
  t332 = extract<15:8>(v2059)
  t333 = extract<63:56>(v2049)
  t334 = extract<55:48>(v2049)
  t335 = extract<47:40>(v2049)
  t336 = extract<39:32>(v2049)
  t337 = extract<31:24>(v2049)
  t338 = extract<23:16>(v2049)
  t339 = extract<15:8>(v2049)
  t340 = extract<63:56>(v2805)
  t341 = extract<55:48>(v2805)
  t342 = extract<47:40>(v2805)
  t343 = extract<39:32>(v2805)
  t344 = extract<31:24>(v2805)
  t345 = extract<23:16>(v2805)
  t346 = extract<15:8>(v2805)
  t347 = (v2846 - v2837)
  t348 = (extract<31:0>(v2855) + zext<?>(v2864))
  t349 = extract<63:56>(v3061)
  t350 = extract<55:48>(v3061)
  t351 = extract<47:40>(v3061)
  t352 = extract<39:32>(v3061)
  t353 = extract<31:24>(v3061)
  t354 = extract<23:16>(v3061)
  t355 = extract<15:8>(v3061)
  t356 = extract<63:56>(v3074)
  t357 = extract<55:48>(v3074)
  t358 = extract<47:40>(v3074)
  t359 = extract<39:32>(v3074)
  t360 = extract<31:24>(v3074)
  t361 = extract<23:16>(v3074)
  t362 = extract<15:8>(v3074)
  t363 = extract<63:56>(v3087)
  t364 = extract<55:48>(v3087)
  t365 = extract<47:40>(v3087)
  t366 = extract<39:32>(v3087)
  t367 = extract<31:24>(v3087)
  t368 = extract<23:16>(v3087)
  t369 = extract<15:8>(v3087)
  t370 = extract<63:56>(v3104)
  t371 = extract<55:48>(v3104)
  t372 = extract<47:40>(v3104)
  t373 = extract<39:32>(v3104)
  t374 = extract<31:24>(v3104)
  t375 = extract<23:16>(v3104)
  t376 = extract<15:8>(v3104)
  t377 = extract<63:56>(v3117)
  t378 = extract<55:48>(v3117)
  t379 = extract<47:40>(v3117)
  t380 = extract<39:32>(v3117)
  t381 = extract<31:24>(v3117)
  t382 = extract<23:16>(v3117)
  t383 = extract<15:8>(v3117)
  t384 = extract<63:56>(v3132)
  t385 = extract<55:48>(v3132)
  t386 = extract<47:40>(v3132)
  t387 = extract<39:32>(v3132)
  t388 = extract<31:24>(v3132)
  t389 = extract<23:16>(v3132)
  t390 = extract<15:8>(v3132)
  t391 = extract<63:56>(v3145)
  t392 = extract<55:48>(v3145)
  t393 = extract<47:40>(v3145)
  t394 = extract<39:32>(v3145)
  t395 = extract<31:24>(v3145)
  t396 = extract<23:16>(v3145)
  t397 = extract<15:8>(v3145)
  t398 = extract<63:56>(v3158)
  t399 = extract<55:48>(v3158)
  t400 = extract<47:40>(v3158)
  t401 = extract<39:32>(v3158)
  t402 = extract<31:24>(v3158)
  t403 = extract<23:16>(v3158)
  t404 = extract<15:8>(v3158)
  t405 = extract<63:56>(v3130)
  t406 = extract<55:48>(v3130)
  t407 = extract<47:40>(v3130)
  t408 = extract<39:32>(v3130)
  t409 = extract<31:24>(v3130)
  t410 = extract<23:16>(v3130)
  t411 = extract<15:8>(v3130)
  t412 = (v4262 - v4269)
  t413 = (extract<31:0>(v4286) & extract<31:0>(v4209))
  t414 = (extract<31:0>(v5506) & 0x1)
  t415 = extract<63:56>(v5549)
  t416 = extract<55:48>(v5549)
  t417 = extract<47:40>(v5549)
  t418 = extract<39:32>(v5549)
  t419 = extract<31:24>(v5548)
  t420 = extract<23:16>(v5548)
  t421 = extract<15:8>(v5548)
  t422 = extract<63:56>(v5673)
  t423 = extract<55:48>(v5673)
  t424 = extract<47:40>(v5673)
  t425 = extract<39:32>(v5673)
  t426 = extract<31:24>(v5673)
  t427 = extract<23:16>(v5673)
  t428 = extract<15:8>(v5673)
  t429 = extract<63:56>(v5905)
  t430 = extract<55:48>(v5905)
  t431 = extract<47:40>(v5905)
  t432 = extract<39:32>(v5905)
  t433 = extract<31:24>(v5905)
  t434 = extract<23:16>(v5905)
  t435 = extract<15:8>(v5905)
  t436 = extract<63:56>(v5956)
  t437 = extract<55:48>(v5956)
  t438 = extract<47:40>(v5956)
  t439 = extract<39:32>(v5956)
  t440 = extract<31:24>(v5956)
  t441 = extract<23:16>(v5956)
  t442 = extract<15:8>(v5956)
  t443 = extract<63:56>(v6729)
  t444 = extract<55:48>(v6729)
  t445 = extract<47:40>(v6729)
  t446 = extract<39:32>(v6729)
  t447 = extract<31:24>(v6729)
  t448 = extract<23:16>(v6729)
  t449 = extract<15:8>(v6729)
  t450 = extract<63:56>(v6768)
  t451 = extract<55:48>(v6768)
  t452 = extract<47:40>(v6768)
  t453 = extract<39:32>(v6768)
  t454 = extract<31:24>(v6768)
  t455 = extract<23:16>(v6768)
  t456 = extract<15:8>(v6768)
  t457 = extract<63:56>(v6804)
  t458 = extract<55:48>(v6804)
  t459 = extract<47:40>(v6804)
  t460 = extract<39:32>(v6804)
  t461 = extract<31:24>(v6804)
  t462 = extract<23:16>(v6804)
  t463 = extract<15:8>(v6804)
  t464 = extract<31:0>(v6873)
  t465 = (v6859 - v6852)
  t466 = (extract<31:0>(v6873) + zext<?>(v6892))
  t467 = (v6898 - (v6882 + zext<?>(v6916)))
  t468 = extract<63:56>(v6959)
  t469 = extract<55:48>(v6959)
  t470 = extract<47:40>(v6959)
  t471 = extract<39:32>(v6959)
  t472 = extract<31:24>(v6959)
  t473 = extract<23:16>(v6959)
  t474 = extract<15:8>(v6959)
  t475 = extract<63:56>(v7694)
  t476 = extract<55:48>(v7694)
  t477 = extract<47:40>(v7694)
  t478 = extract<39:32>(v7694)
  t479 = extract<31:24>(v7694)
  t480 = extract<23:16>(v7694)
  t481 = extract<15:8>(v7694)
  t482 = extract<63:56>(v7707)
  t483 = extract<55:48>(v7707)
  t484 = extract<47:40>(v7707)
  t485 = extract<39:32>(v7707)
  t486 = extract<31:24>(v7707)
  t487 = extract<23:16>(v7707)
  t488 = extract<15:8>(v7707)
  t489 = extract<63:56>(v7720)
  t490 = extract<55:48>(v7720)
  t491 = extract<47:40>(v7720)
  t492 = extract<39:32>(v7720)
  t493 = extract<31:24>(v7720)
  t494 = extract<23:16>(v7720)
  t495 = extract<15:8>(v7720)
  t496 = extract<63:56>(v7733)
  t497 = extract<55:48>(v7733)
  t498 = extract<47:40>(v7733)
  t499 = extract<39:32>(v7733)
  t500 = extract<31:24>(v7733)
  t501 = extract<23:16>(v7733)
  t502 = extract<15:8>(v7733)
  t503 = extract<63:56>(v7746)
  t504 = extract<55:48>(v7746)
  t505 = extract<47:40>(v7746)
  t506 = extract<39:32>(v7746)
  t507 = extract<31:24>(v7746)
  t508 = extract<23:16>(v7746)
  t509 = extract<15:8>(v7746)
  t510 = extract<63:56>(v7278)
  t511 = extract<55:48>(v7278)
  t512 = extract<47:40>(v7278)
  t513 = extract<39:32>(v7278)
  t514 = extract<31:24>(v7278)
  t515 = extract<23:16>(v7278)
  t516 = extract<15:8>(v7278)
  t517 = extract<63:56>(v7232)
  t518 = extract<55:48>(v7232)
  t519 = extract<47:40>(v7232)
  t520 = extract<39:32>(v7232)
  t521 = extract<31:24>(v7232)
  t522 = extract<23:16>(v7232)
  t523 = extract<15:8>(v7232)
  t524 = extract<63:56>(v7855)
  t525 = extract<55:48>(v7855)
  t526 = extract<47:40>(v7855)
  t527 = extract<39:32>(v7855)
  t528 = extract<31:24>(v7855)
  t529 = extract<23:16>(v7855)
  t530 = extract<15:8>(v7855)
  t531 = extract<31:0>(v7839)
  t532 = extract<63:56>(v8019)
  t533 = extract<55:48>(v8019)
  t534 = extract<47:40>(v8019)
  t535 = extract<39:32>(v8019)
  t536 = extract<31:24>(v8019)
  t537 = extract<23:16>(v8019)
  t538 = extract<15:8>(v8019)
  t539 = extract<63:56>(v8317)
  t540 = extract<55:48>(v8317)
  t541 = extract<47:40>(v8317)
  t542 = extract<39:32>(v8317)
  t543 = extract<31:24>(v8317)
  t544 = extract<23:16>(v8317)
  t545 = extract<15:8>(v8317)
  t546 = extract<63:56>(v8325)
  t547 = extract<55:48>(v8325)
  t548 = extract<47:40>(v8325)
  t549 = extract<39:32>(v8325)
  t550 = extract<31:24>(v8325)
  t551 = extract<23:16>(v8325)
  t552 = extract<15:8>(v8325)
  t553 = extract<63:56>(v8357)
  t554 = extract<55:48>(v8357)
  t555 = extract<47:40>(v8357)
  t556 = extract<39:32>(v8357)
  t557 = extract<31:24>(v8357)
  t558 = extract<23:16>(v8357)
  t559 = extract<15:8>(v8357)
  t560 = extract<63:56>(v8355)
  t561 = extract<55:48>(v8355)
  t562 = extract<47:40>(v8355)
  t563 = extract<39:32>(v8355)
  t564 = extract<31:24>(v8355)
  t565 = extract<23:16>(v8355)
  t566 = extract<15:8>(v8355)
  t567 = extract<63:56>(v8311)
  t568 = extract<55:48>(v8311)
  t569 = extract<47:40>(v8311)
  t570 = extract<39:32>(v8311)
  t571 = extract<31:24>(v8311)
  t572 = extract<23:16>(v8311)
  t573 = extract<15:8>(v8311)
  t574 = extract<63:56>(v8341)
  t575 = extract<55:48>(v8341)
  t576 = extract<47:40>(v8341)
  t577 = extract<39:32>(v8341)
  t578 = extract<31:24>(v8341)
  t579 = extract<23:16>(v8341)
  t580 = extract<15:8>(v8341)
  t581 = extract<63:56>(v8339)
  t582 = extract<55:48>(v8339)
  t583 = extract<47:40>(v8339)
  t584 = extract<39:32>(v8339)
  t585 = extract<31:24>(v8339)
  t586 = extract<23:16>(v8339)
  t587 = extract<15:8>(v8339)
  t588 = extract<63:56>(v8439)
  t589 = extract<55:48>(v8439)
  t590 = extract<47:40>(v8439)
  t591 = extract<39:32>(v8439)
  t592 = extract<31:24>(v8439)
  t593 = extract<23:16>(v8439)
  t594 = extract<15:8>(v8439)
  t595 = extract<63:56>(v8524)
  t596 = extract<55:48>(v8524)
  t597 = extract<47:40>(v8524)
  t598 = extract<39:32>(v8524)
  t599 = extract<31:24>(v8524)
  t600 = extract<23:16>(v8524)
  t601 = extract<15:8>(v8524)
  t602 = extract<63:56>(v8347)
  t603 = extract<55:48>(v8347)
  t604 = extract<47:40>(v8347)
  t605 = extract<39:32>(v8347)
  t606 = extract<31:24>(v8347)
  t607 = extract<23:16>(v8347)
  t608 = extract<15:8>(v8347)
  t609 = extract<63:56>(v8531)
  t610 = extract<55:48>(v8531)
  t611 = extract<47:40>(v8531)
  t612 = extract<39:32>(v8531)
  t613 = extract<31:24>(v8531)
  t614 = extract<23:16>(v8531)
  t615 = extract<15:8>(v8531)
  t616 = (extract<31:0>(v8711) * 0xcdddc476)
  t617 = (v8734 ^ 0xffffffff)
  t618 = (v8741 - 0xe2eaae55)
  t619 = extract<63:56>(v8724)
  t620 = extract<55:48>(v8724)
  t621 = extract<47:40>(v8724)
  t622 = extract<39:32>(v8724)
  t623 = extract<31:24>(v8724)
  t624 = extract<23:16>(v8724)
  t625 = extract<15:8>(v8724)
  t626 = extract<63:56>(v8663)
  t627 = extract<55:48>(v8663)
  t628 = extract<47:40>(v8663)
  t629 = extract<39:32>(v8663)
  t630 = extract<31:24>(v8663)
  t631 = extract<23:16>(v8663)
  t632 = extract<15:8>(v8663)
  t633 = extract<63:56>(v8735)
  t634 = extract<55:48>(v8735)
  t635 = extract<47:40>(v8735)
  t636 = extract<39:32>(v8735)
  t637 = extract<31:24>(v8734)
  t638 = extract<23:16>(v8734)
  t639 = extract<15:8>(v8734)
  t640 = extract<63:56>(v8916)
  t641 = extract<55:48>(v8916)
  t642 = extract<47:40>(v8916)
  t643 = extract<39:32>(v8916)
  t644 = extract<31:24>(v8916)
  t645 = extract<23:16>(v8916)
  t646 = extract<15:8>(v8916)
  t647 = extract<63:56>(v8966)
  t648 = extract<55:48>(v8966)
  t649 = extract<47:40>(v8966)
  t650 = extract<39:32>(v8966)
  t651 = extract<31:24>(v8966)
  t652 = extract<23:16>(v8966)
  t653 = extract<15:8>(v8966)
  t654 = (v9171 & v9156)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140019c1a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1412eb9ef: mov rbp, rsp
    rbp = v2783;

    // 0x1412eb9f9: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1412eba05: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1412eba11: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x1412eba23: mov rcx, rsi
    rcx = v2805;

    // 0x1412eba26: and rcx, rax
    rcx = t1;

    // 0x1412eba29: lea rdx, [rsi + 0xd4]
    rdx = t2;

    // 0x1412eba30: and rdx, rax
    rdx = t3;

    // 0x1412eba33: mov rax, rsi
    rax = v2805;

    // 0x1412eba36: shr rax, 0x22
    rax = t4;

    // 0x1412eba3d: adc eax, 0
    rax = t5;

    // 0x1412eba40: shl rax, 0x22
    rax = t6;

    // 0x1412eba44: or rax, rdx
    rax = t7;

    // 0x1412eba55: mov rdx, rcx
    rdx = v2902;

    // 0x1412eba58: sub rdx, rax
    rdx = t8;

    // 0x1412ebab9: mov rdi, r8
    rdi = v3011;

    // 0x1412ebabc: mov r13, r8
    r13 = v3011;

    // 0x1412ebabf: sub rdi, rax
    rdi = t9;

    // 0x1412ebac2: lea r8, [rdx + rax]
    r8 = v2886;

    // 0x1412ebac6: sub rdi, rdx
    rdi = v3017;

    // 0x1412ebac9: mov rdx, rsi
    rdx = v2998;

    // 0x1412ebacc: or rdx, r14
    rdx = v2949;

    // 0x1412ebacf: imul rdi, rdx
    rdi = v3027;

    // 0x1412ebad3: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1412ebade: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1412ebae7: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1412ebaf0: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1412ebaf9: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1412ebb01: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x1412ebb09: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1412ebb18: mov r15, qword ptr [r12 + 0x100]
    r15 = v2055;

    // 0x1412ebb27: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1412ebb2f: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x1412ebb3e: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x1412ebb4d: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x1412ebb5c: mov r10, qword ptr [r12 + 0x198]
    r10 = v2729;

    // 0x1412ebb8d: sub r8, rax
    r8 = t10;

    // 0x1412ebb97: lea r10, [r8 + rcx]
    r10 = t11;

    // 0x1412ebb9b: sub r10, rdi
    r10 = t12;

    // 0x1412ebba2: add r8, r13
    r8 = t13;

    // 0x1412ebba5: sub r8, rdi
    r8 = t14;

    // 0x1412ebba8: sub r8, r10
    r8 = v3249;

    // 0x1412ebbab: add rdi, rax
    rdi = t15;

    // 0x1412ebbae: add rdi, r10
    rdi = v3265;

    // 0x1412ebbb1: imul r8, rdx
    r8 = v3257;

    // 0x1412ebbb5: add rdi, r8
    rdi = t16;

    // 0x1412ebbf8: sub r8, r10
    r8 = v3349;

    // 0x1412ebbfb: imul r8, rdx
    r8 = v3357;

    // 0x1412ebc02: add rdi, r10
    rdi = v3369;

    // 0x1412ebc1d: mov rdx, r15
    rdx = v3117;

    // 0x1412ebc20: mov rax, r13
    rax = v3015;

    // 0x1412ebc23: sub rdx, r13
    rdx = t17;

    // 0x1412ebc68: mov rcx, rbx
    rcx = v3102;

    // 0x1412ebc8a: add rdi, r10
    rdi = v3524;

    // 0x1412ebc8d: imul rdx, r13
    rdx = v3412;

    // 0x1412ebc91: sub rcx, rdx
    rcx = t18;

    // 0x1412ebc94: add rdi, rcx
    rdi = t19;

    // 0x1412ebc97: mov r8, qword ptr [rbp - 0x18]
    r8 = v2968;

    // 0x1412ebc9b: imul rdi, r8
    rdi = v3546;

    // 0x1412ebc9f: add rdi, rdx
    rdi = t20;

    // 0x1412ebca2: lea rcx, [rdi + rbp]
    rcx = t21;

    // 0x1412ebca6: add rcx, -0x120
    rcx = t22;

    // 0x1412ebcad: neg rdi
    rdi = t23;

    // 0x1412ebcb0: imul rdi, r14
    rdi = v3578;

    // 0x1412ebcb8: mov rcx, rsi
    rcx = v3100;

    // 0x1412ebd05: imul rdi, r13
    rdi = v3621;

    // 0x1412ebd0c: mov rsi, rax
    rsi = v3684;

    // 0x1412ebd20: add rax, r10
    rax = v3706;

    // 0x1412ebd39: imul rax, r8
    rax = v3724;

    // 0x1412ebd72: mov rax, rbx
    rax = v3102;

    // 0x1412ebd7c: sub rax, r15
    rax = v3820;

    // 0x1412ebd92: imul rcx, r8
    rcx = v3841;

    // 0x1412ebda6: add rcx, r15
    rcx = v3866;

    // 0x1412ebda9: imul r11, r14
    r11 = v3880;

    // 0x1412ebdad: mov rdx, r14
    rdx = v2949;

    // 0x1412ebdc1: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3132;

    // 0x1412ebdc8: mov r10, r14
    r10 = v3923;

    // 0x1412ebdcb: xor r10, rdi
    r10 = t24;

    // 0x1412ebdce: imul r10, rdi
    r10 = t25;

    // 0x1412ebdd2: mov rcx, r10
    rcx = v3934;

    // 0x1412ebdd5: shr rcx, 0x3c
    rcx = t26;

    // 0x1412ebdd9: mov rax, r10
    rax = v3934;

    // 0x1412ebddc: shr rax, 0x20
    rax = t27;

    // 0x1412ebde0: shr rax, cl
    rax = t28;

    // 0x1412ebde3: xor rax, r10
    rax = t29;

    // 0x1412ebde6: mov rbx, r14
    rbx = v3923;

    // 0x1412ebde9: mov rsi, r14
    rsi = v3923;

    // 0x1412ebdf6: xor rbx, r14
    rbx = t30;

    // 0x1412ebdf9: imul rbx, r14
    rbx = t31;

    // 0x1412ebdfd: mov rcx, rbx
    rcx = v3983;

    // 0x1412ebe00: shr rcx, 0x3c
    rcx = t32;

    // 0x1412ebe04: mov r10, rbx
    r10 = v3983;

    // 0x1412ebe07: shr r10, 0x20
    r10 = t33;

    // 0x1412ebe0b: shr r10, cl
    r10 = t34;

    // 0x1412ebe0e: imul rax, rdi
    rax = t35;

    // 0x1412ebe12: xor r10, rbx
    r10 = t36;

    // 0x1412ebe15: imul r10, r14
    r10 = t37;

    // 0x1412ebe19: xor r10, rax
    r10 = t38;

    // 0x1412ebe1c: mov rbx, rsi
    rbx = v3972;

    // 0x1412ebe29: xor rbx, r14
    rbx = t39;

    // 0x1412ebe2c: imul rbx, r14
    rbx = t40;

    // 0x1412ebe30: mov rcx, rbx
    rcx = v4045;

    // 0x1412ebe33: shr rcx, 0x3c
    rcx = t41;

    // 0x1412ebe37: mov r15, rbx
    r15 = v4045;

    // 0x1412ebe3a: shr r15, 0x20
    r15 = t42;

    // 0x1412ebe3e: shr r15, cl
    r15 = t43;

    // 0x1412ebe4b: add rdi, r10
    rdi = t44;

    // 0x1412ebe4e: xor r15, rbx
    r15 = t45;

    // 0x1412ebe51: imul r15, r14
    r15 = t46;

    // 0x1412ebe55: xor r15, rax
    r15 = t47;

    // 0x1412ebe62: xor r10, r15
    r10 = t48;

    // 0x1412ebe65: mov rbx, rsi
    rbx = v3972;

    // 0x1412ebe72: xor rbx, r14
    rbx = t49;

    // 0x1412ebe75: imul rbx, r14
    rbx = t50;

    // 0x1412ebe79: mov rcx, rbx
    rcx = v4122;

    // 0x1412ebe7c: shr rcx, 0x3c
    rcx = t51;

    // 0x1412ebe80: mov r15, rbx
    r15 = v4122;

    // 0x1412ebe83: shr r15, 0x20
    r15 = t52;

    // 0x1412ebe87: shr r15, cl
    r15 = t53;

    // 0x1412ebe8a: xor r15, rbx
    r15 = t54;

    // 0x1412ebe8d: imul r15, r14
    r15 = t55;

    // 0x1412ebe91: xor r15, rax
    r15 = t56;

    // 0x1412ebe9e: xor rcx, r15
    rcx = t57;

    // 0x1412ebea1: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3782;

    // 0x1412ebea5: imul rbx, rdx
    rbx = v4178;

    // 0x1412ebeaf: or rcx, r10
    rcx = t58;

    // 0x1412ebeb2: sete bl
    rbx = t59;

    // 0x1412ebeb5: mov r10, rsi
    r10 = v3972;

    // 0x1412ebec2: xor r10, r14
    r10 = t60;

    // 0x1412ebec5: imul r10, r14
    r10 = t61;

    // 0x1412ebec9: mov rcx, r10
    rcx = v4222;

    // 0x1412ebecc: shr rcx, 0x3c
    rcx = t62;

    // 0x1412ebed0: mov r15, r10
    r15 = v4222;

    // 0x1412ebed3: shr r15, 0x20
    r15 = t63;

    // 0x1412ebed7: shr r15, cl
    r15 = t64;

    // 0x1412ebeda: xor r15, r10
    r15 = t65;

    // 0x1412ebedd: imul r15, r14
    r15 = t66;

    // 0x1412ebee1: xor r15, rax
    r15 = t67;

    // 0x1412ebef3: sete al
    rax = t68;

    // 0x1412ebef6: and eax, ebx
    rax = t69;

    // 0x1412ebf02: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2818;

    // 0x1412ebf06: mov rbx, rsi
    rbx = v4298;

    // 0x1412ebf09: xor rbx, r10
    rbx = v4296;

    // 0x1412ebf10: mov rcx, rbx
    rcx = v4309;

    // 0x1412ebf17: mov r14, rbx
    r14 = v4309;

    // 0x1412ebf21: imul rax, rdi
    rax = t70;

    // 0x1412ebf36: mov rbx, rsi
    rbx = v4298;

    // 0x1412ebf39: mov rdx, rsi
    rdx = v4298;

    // 0x1412ebf3c: xor rbx, rdi
    rbx = v4353;

    // 0x1412ebf43: mov rcx, rbx
    rcx = v4366;

    // 0x1412ebf4a: mov r10, rbx
    r10 = v4366;

    // 0x1412ebf75: mov r14, rsi
    r14 = v4298;

    // 0x1412ebf78: xor r14, rdi
    r14 = v4422;

    // 0x1412ebf7f: mov rcx, r14
    rcx = v4433;

    // 0x1412ebf86: mov r15, r14
    r15 = v4433;

    // 0x1412ebfca: sub rdi, rax
    rdi = t71;

    // 0x1412ebfcd: imul rdi, r9
    rdi = v4533;

    // 0x1412ebfe1: mov r15, rsi
    r15 = v4298;

    // 0x1412ebfe4: xor r15, r14
    r15 = v4554;

    // 0x1412ebfeb: mov rcx, r15
    rcx = v4565;

    // 0x1412ebff9: mov r12, r15
    r12 = v4565;

    // 0x1412ec031: mov r14, rdx
    r14 = v4357;

    // 0x1412ec034: xor r14, r8
    r14 = v4651;

    // 0x1412ec03b: mov rcx, r14
    rcx = v4662;

    // 0x1412ec042: mov r9, r14
    r9 = v4662;

    // 0x1412ec04e: mov r15, rsi
    r15 = v4691;

    // 0x1412ec069: add rdi, rax
    rdi = t72;

    // 0x1412ec06c: mov rax, r9
    rax = v4722;

    // 0x1412ec06f: sub rax, rdi
    rax = t73;

    // 0x1412ec07c: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3590;

    // 0x1412ec083: mov r14, rsi
    r14 = v4760;

    // 0x1412ec086: xor r14, rbx
    r14 = v4758;

    // 0x1412ec08d: mov rcx, r14
    rcx = v4771;

    // 0x1412ec094: mov r10, r14
    r10 = v4771;

    // 0x1412ec0a8: add r8, rax
    r8 = t74;

    // 0x1412ec0bc: mov r14, rsi
    r14 = v4760;

    // 0x1412ec0bf: xor r14, rbx
    r14 = v4821;

    // 0x1412ec0c6: mov rcx, r14
    rcx = v4832;

    // 0x1412ec0cd: mov rax, r14
    rax = v4832;

    // 0x1412ec0d4: shr rax, cl
    rax = v4847;

    // 0x1412ec0ee: mov rdx, rcx
    rdx = v4881;

    // 0x1412ec0ff: mov rbx, rsi
    rbx = v4760;

    // 0x1412ec102: xor rbx, r10
    rbx = v4901;

    // 0x1412ec109: mov rcx, rbx
    rcx = v4912;

    // 0x1412ec110: mov r14, rbx
    r14 = v4912;

    // 0x1412ec148: mov r14, rsi
    r14 = v4760;

    // 0x1412ec14b: xor r14, rbx
    r14 = v4992;

    // 0x1412ec152: mov rcx, r14
    rcx = v5003;

    // 0x1412ec159: mov r15, r14
    r15 = v5003;

    // 0x1412ec163: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4180;

    // 0x1412ec167: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3753;

    // 0x1412ec198: add r8, rdi
    r8 = v4740;

    // 0x1412ec19b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2968;

    // 0x1412ec1b2: sub rdi, r8
    rdi = t75;

    // 0x1412ec1b5: imul rdi, rcx
    rdi = v5140;

    // 0x1412ec1c0: lea rcx, [r8 + rdi]
    rcx = t76;

    // 0x1412ec1ce: sub r11, rcx
    r11 = t77;

    // 0x1412ec1d5: add rcx, r11
    rcx = v5165;

    // 0x1412ec1e2: sub rdx, rcx
    rdx = t78;

    // 0x1412ec1ef: mov r9, qword ptr [rbp - 0x40]
    r9 = v2805;

    // 0x1412ec1f3: mov r15, r9
    r15 = v5201;

    // 0x1412ec1f6: xor r15, rbx
    r15 = t79;

    // 0x1412ec1f9: imul r15, rbx
    r15 = t80;

    // 0x1412ec1fd: mov rcx, r15
    rcx = v5212;

    // 0x1412ec200: shr rcx, 0x3c
    rcx = t81;

    // 0x1412ec204: mov r14, r15
    r14 = v5212;

    // 0x1412ec207: shr r14, 0x20
    r14 = t82;

    // 0x1412ec20b: shr r14, cl
    r14 = t83;

    // 0x1412ec218: mov r13, r9
    r13 = v5201;

    // 0x1412ec21b: xor r13, r12
    r13 = t84;

    // 0x1412ec21e: imul r13, r12
    r13 = t85;

    // 0x1412ec222: mov rcx, r13
    rcx = v5252;

    // 0x1412ec225: shr rcx, 0x3c
    rcx = t86;

    // 0x1412ec229: mov r10, r13
    r10 = v5252;

    // 0x1412ec22c: shr r10, 0x20
    r10 = t87;

    // 0x1412ec230: shr r10, cl
    r10 = t88;

    // 0x1412ec233: xor r14, r15
    r14 = t89;

    // 0x1412ec236: imul r14, rbx
    r14 = t90;

    // 0x1412ec23a: xor r10, r13
    r10 = t91;

    // 0x1412ec23d: imul r10, r12
    r10 = t92;

    // 0x1412ec241: xor r14, r10
    r14 = t93;

    // 0x1412ec24e: xor rbx, r14
    rbx = t94;

    // 0x1412ec25b: mov r15, r9
    r15 = v5201;

    // 0x1412ec25e: xor r15, r14
    r15 = t95;

    // 0x1412ec261: imul r15, r14
    r15 = t96;

    // 0x1412ec265: mov rcx, r15
    rcx = v5330;

    // 0x1412ec268: shr rcx, 0x3c
    rcx = t97;

    // 0x1412ec26c: mov r12, r15
    r12 = v5330;

    // 0x1412ec26f: shr r12, 0x20
    r12 = t98;

    // 0x1412ec273: shr r12, cl
    r12 = t99;

    // 0x1412ec276: xor r12, r15
    r12 = t100;

    // 0x1412ec279: imul r12, r14
    r12 = t101;

    // 0x1412ec27d: xor r12, r10
    r12 = t102;

    // 0x1412ec28a: xor r14, r12
    r14 = t103;

    // 0x1412ec297: mov r12, r9
    r12 = v5201;

    // 0x1412ec29a: xor r12, r15
    r12 = t104;

    // 0x1412ec29d: imul r12, r15
    r12 = t105;

    // 0x1412ec2a1: mov rcx, r12
    rcx = v5397;

    // 0x1412ec2a4: shr rcx, 0x3c
    rcx = t106;

    // 0x1412ec2a8: mov r13, r12
    r13 = v5397;

    // 0x1412ec2ab: shr r13, 0x20
    r13 = t107;

    // 0x1412ec2af: shr r13, cl
    r13 = t108;

    // 0x1412ec2b2: or r14, rbx
    r14 = t109;

    // 0x1412ec2b5: xor r13, r12
    r13 = t110;

    // 0x1412ec2b8: imul r13, r15
    r13 = t111;

    // 0x1412ec2bc: xor r13, r10
    r13 = t112;

    // 0x1412ec2c9: xor rcx, r13
    rcx = t113;

    // 0x1412ec2cc: mov r15, qword ptr [rbp - 0x68]
    r15 = v2949;

    // 0x1412ec2d3: mov r12, qword ptr [rbp - 0x50]
    r12 = v2831;

    // 0x1412ec2dd: imul rdx, rax
    rdx = v5191;

    // 0x1412ec2e7: or rcx, r14
    rcx = t114;

    // 0x1412ec2ea: sete sil
    rsi = t115;

    // 0x1412ec2ee: mov r13, rsi
    r13 = v5504;

    // 0x1412ec2fb: mov rsi, r9
    rsi = v5201;

    // 0x1412ec2fe: xor rsi, rbx
    rsi = t116;

    // 0x1412ec301: imul rsi, rbx
    rsi = t117;

    // 0x1412ec305: mov rcx, rsi
    rcx = v5519;

    // 0x1412ec308: shr rcx, 0x3c
    rcx = t118;

    // 0x1412ec30c: mov r14, rsi
    r14 = v5519;

    // 0x1412ec30f: shr r14, 0x20
    r14 = t119;

    // 0x1412ec313: shr r14, cl
    r14 = t120;

    // 0x1412ec316: and r13d, r15d
    r13 = t121;

    // 0x1412ec319: xor r14, rsi
    r14 = t122;

    // 0x1412ec31c: imul r14, rbx
    r14 = t123;

    // 0x1412ec320: xor r14, r10
    r14 = t124;

    // 0x1412ec323: sub r14, r8
    r14 = t125;

    // 0x1412ec326: sub r14, rdi
    r14 = t126;

    // 0x1412ec329: sub r14, r11
    r14 = v5582;

    // 0x1412ec32c: sub r14, rdx
    r14 = t127;

    // 0x1412ec339: add rcx, r14
    rcx = t128;

    // 0x1412ec33c: add r8, qword ptr [rbp - 0xb8]
    r8 = t129;

    // 0x1412ec343: add r8, rdi
    r8 = t130;

    // 0x1412ec346: add r8, r11
    r8 = v5624;

    // 0x1412ec349: add r8, rdx
    r8 = t131;

    // 0x1412ec356: add rdx, r8
    rdx = t132;

    // 0x1412ec359: imul rcx, r13
    rcx = t133;

    // 0x1412ec361: add rdx, rcx
    rdx = t134;

    // 0x1412ec368: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3087;

    // 0x1412ec36c: mov r8, qword ptr [rbp - 0x78]
    r8 = v3061;

    // 0x1412ec370: sub r8, rsi
    r8 = t135;

    // 0x1412ec373: mov cl, byte ptr [rbp - 0x70]
    rcx = t136;

    // 0x1412ec376: or cl, byte ptr [rbp - 1]
    rcx = t137;

    // 0x1412ec37f: or rcx, qword ptr [rbp - 0x88]
    rcx = v4691;

    // 0x1412ec386: mov rdx, rcx
    rdx = v5722;

    // 0x1412ec38d: mov rdi, r12
    rdi = v5464;

    // 0x1412ec398: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3395;

    // 0x1412ec3a6: lea rcx, [rdx + rsi]
    rcx = v5692;

    // 0x1412ec3aa: sub r9, rcx
    r9 = t138;

    // 0x1412ec3ad: imul r9, qword ptr [rbp - 0x10]
    r9 = v5776;

    // 0x1412ec3b2: add rdx, r9
    rdx = v5784;

    // 0x1412ec3b5: sub r8, rdx
    r8 = t139;

    // 0x1412ec3b8: mov rdx, r8
    rdx = v5796;

    // 0x1412ec3bb: mov r10, qword ptr [rbp - 0x18]
    r10 = v5152;

    // 0x1412ec3d0: sub rsi, rcx
    rsi = t140;

    // 0x1412ec3d3: sub rsi, rdx
    rsi = v5821;

    // 0x1412ec3d6: sub rsi, r9
    rsi = t141;

    // 0x1412ec3e3: add rdi, rsi
    rdi = t142;

    // 0x1412ec3e6: add r9, rcx
    r9 = t143;

    // 0x1412ec3e9: mov rcx, r8
    rcx = v5796;

    // 0x1412ec3ec: sub rcx, rdx
    rcx = v5863;

    // 0x1412ec3ef: add r9, rdx
    r9 = v5855;

    // 0x1412ec3f2: imul rdi, rax
    rdi = v5847;

    // 0x1412ec3f6: sub rcx, rdi
    rcx = t144;

    // 0x1412ec3f9: add r9, rdi
    r9 = t145;

    // 0x1412ec3fc: imul rcx, r13
    rcx = t146;

    // 0x1412ec400: add r9, rcx
    r9 = t147;

    // 0x1412ec41b: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3074;

    // 0x1412ec41f: sub rcx, rax
    rcx = t148;

    // 0x1412ec42c: add rcx, rax
    rcx = t149;

    // 0x1412ec42f: mov r11, rcx
    r11 = v5956;

    // 0x1412ec436: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2998;

    // 0x1412ec43a: or rsi, r10
    rsi = v5806;

    // 0x1412ec443: mov rax, qword ptr [rbp - 0x28]
    rax = v5067;

    // 0x1412ec44e: mov r9, qword ptr [rbp - 0x80]
    r9 = v4979;

    // 0x1412ec45e: mov r8, qword ptr [rbp - 0x20]
    r8 = v2818;

    // 0x1412ec462: mov rcx, r8
    rcx = v6037;

    // 0x1412ec481: mov rax, r12
    rax = v6077;

    // 0x1412ec48f: mov rdi, r10
    rdi = v6090;

    // 0x1412ec496: add rdi, rdx
    rdi = v6062;

    // 0x1412ec499: mov r13, rdi
    r13 = v6103;

    // 0x1412ec49c: add rdi, rax
    rdi = v6083;

    // 0x1412ec49f: or r9, rsi
    r9 = v5979;

    // 0x1412ec4e6: mov rcx, rdi
    rcx = v6113;

    // 0x1412ec53f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2818;

    // 0x1412ec55a: mov rax, rdx
    rax = v6376;

    // 0x1412ec573: mov rax, rsi
    rax = v6152;

    // 0x1412ec5e6: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5926;

    // 0x1412ec5ed: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6128;

    // 0x1412ec5f1: add rdx, rdi
    rdx = v6651;

    // 0x1412ec5f7: mov rsi, rdx
    rsi = v6655;

    // 0x1412ec5fd: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5956;

    // 0x1412ec601: sub rcx, rdi
    rcx = v6681;

    // 0x1412ec604: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5473;

    // 0x1412ec608: imul rax, rdx
    rax = v6673;

    // 0x1412ec60c: sub rcx, rax
    rcx = t150;

    // 0x1412ec61f: mov rax, qword ptr [rbp - 0x40]
    rax = v5549;

    // 0x1412ec623: imul rcx, rax
    rcx = t151;

    // 0x1412ec627: add rsi, rcx
    rsi = t152;

    // 0x1412ec62e: mov rcx, rax
    rcx = v6723;

    // 0x1412ec631: mov r12, rax
    r12 = v6723;

    // 0x1412ec634: or rcx, rdx
    rcx = t153;

    // 0x1412ec637: mov rax, qword ptr [rbp - 0x38]
    rax = v5979;

    // 0x1412ec63b: or rax, rcx
    rax = v6752;

    // 0x1412ec63e: or rax, qword ptr [rbp - 0x80]
    rax = v6761;

    // 0x1412ec642: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3087;

    // 0x1412ec646: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3295;

    // 0x1412ec64d: sub rdx, rsi
    rdx = v6775;

    // 0x1412ec650: imul rdx, rax
    rdx = t154;

    // 0x1412ec654: mov r10, rax
    r10 = v6768;

    // 0x1412ec65b: add rdx, rsi
    rdx = v6787;

    // 0x1412ec662: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3395;

    // 0x1412ec669: mov rax, r9
    rax = v6823;

    // 0x1412ec66c: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3145;

    // 0x1412ec673: or rax, r8
    rax = v6827;

    // 0x1412ec676: lea rsi, [r9 + r8]
    rsi = v6827;

    // 0x1412ec67a: mov rdi, rsi
    rdi = v6836;

    // 0x1412ec680: mov rax, r8
    rax = v6827;

    // 0x1412ec68d: and rax, rdx
    rax = t155;

    // 0x1412ec690: and rdi, rdx
    rdi = t156;

    // 0x1412ec697: shr r8, 0x22
    r8 = t157;

    // 0x1412ec69e: or ebx, r8d
    rbx = t158;

    // 0x1412ec6a4: adc r9d, r8d
    r9 = t159;

    // 0x1412ec6ad: sbb r9d, ebx
    r9 = t160;

    // 0x1412ec6b0: shl r9, 0x22
    r9 = t161;

    // 0x1412ec6b4: or r9, rsi
    r9 = v6931;

    // 0x1412ec6b7: mov rax, qword ptr [rbp - 0x90]
    rax = v3104;

    // 0x1412ec6be: sub rax, r9
    rax = t162;

    // 0x1412ec6c1: imul rax, r10
    rax = t163;

    // 0x1412ec6c5: add rax, r9
    rax = t164;

    // 0x1412ec6cf: mov r10, qword ptr [rbp - 0x88]
    r10 = v4691;

    // 0x1412ec6d6: mov rsi, r10
    rsi = v6978;

    // 0x1412ec6d9: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2818;

    // 0x1412ec6fd: add rsi, rdx
    rsi = v6982;

    // 0x1412ec700: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3184;

    // 0x1412ec707: mov r9, r8
    r9 = v7008;

    // 0x1412ec70a: sub r9, rdx
    r9 = v7010;

    // 0x1412ec711: add r9, rax
    r9 = v6990;

    // 0x1412ec714: mov r11, qword ptr [rbp - 0x10]
    r11 = v5113;

    // 0x1412ec71c: sub rax, r9
    rax = v6990;

    // 0x1412ec71f: add r9, rsi
    r9 = v7000;

    // 0x1412ec722: add rdx, rax
    rdx = v7038;

    // 0x1412ec725: mov r14, qword ptr [rbp - 0x18]
    r14 = v5152;

    // 0x1412ec72d: sub rax, rdx
    rax = v7038;

    // 0x1412ec730: add r9, rdx
    r9 = v7064;

    // 0x1412ec737: add r9, rax
    r9 = v7084;

    // 0x1412ec744: mov r15, qword ptr [rbp - 0x50]
    r15 = v2831;

    // 0x1412ec74b: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3130;

    // 0x1412ec752: mov rax, qword ptr [rbp - 0xe8]
    rax = v3117;

    // 0x1412ec759: sub rax, rdi
    rax = t165;

    // 0x1412ec75c: sub rax, rsi
    rax = t166;

    // 0x1412ec75f: mov rdx, rax
    rdx = v7119;

    // 0x1412ec76c: add rax, rdx
    rax = t167;

    // 0x1412ec76f: mov dl, byte ptr [rbp - 1]
    rdx = t168;

    // 0x1412ec772: or dl, byte ptr [rbp - 2]
    rdx = t168;

    // 0x1412ec77b: or rbx, r12
    rbx = v6750;

    // 0x1412ec77e: imul rbx, rax
    rbx = t169;

    // 0x1412ec78c: add rdx, rdi
    rdx = t170;

    // 0x1412ec78f: mov rax, rdi
    rax = v7107;

    // 0x1412ec792: add rdx, rsi
    rdx = t171;

    // 0x1412ec795: mov rdi, r14
    rdi = v7062;

    // 0x1412ec798: or rdi, qword ptr [rbp - 0xa8]
    rdi = v4513;

    // 0x1412ec79f: or rdi, r10
    rdi = v7190;

    // 0x1412ec7a2: or rdi, rcx
    rdi = t172;

    // 0x1412ec7a5: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3171;

    // 0x1412ec7ac: sub rax, rcx
    rax = t173;

    // 0x1412ec7af: or rdi, r11
    rdi = t174;

    // 0x1412ec7b2: imul rdi, rax
    rdi = t175;

    // 0x1412ec7b6: add rdi, rcx
    rdi = t176;

    // 0x1412ec7b9: mov rax, r8
    rax = v7008;

    // 0x1412ec7d3: add rbx, rdx
    rbx = t177;

    // 0x1412ec7d6: mov rsi, r15
    rsi = v7098;

    // 0x1412ec7f7: mov rsi, rax
    rsi = v7240;

    // 0x1412ec82a: mov r12, rax
    r12 = v7240;

    // 0x1412ec82d: xor r12, r15
    r12 = v7405;

    // 0x1412ec834: mov rcx, r12
    rcx = v7416;

    // 0x1412ec83b: mov r14, r12
    r14 = v7416;

    // 0x1412ec85f: mov r12, rax
    r12 = v7240;

    // 0x1412ec862: xor r12, r15
    r12 = v7472;

    // 0x1412ec869: mov rcx, r12
    rcx = v7483;

    // 0x1412ec870: mov r11, r12
    r11 = v7483;

    // 0x1412ec88e: mov r13, rax
    r13 = v7240;

    // 0x1412ec891: xor r13, r12
    r13 = v7530;

    // 0x1412ec898: mov rcx, r13
    rcx = v7541;

    // 0x1412ec89f: mov r15, r13
    r15 = v7541;

    // 0x1412ec8ca: xor rsi, r14
    rsi = v7597;

    // 0x1412ec8d1: mov rcx, rsi
    rcx = v7606;

    // 0x1412ec8d8: mov r12, rsi
    r12 = v7606;

    // 0x1412ec910: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2673;

    // 0x1412ec917: mov r11, qword ptr [rbp - 0x68]
    r11 = v5673;

    // 0x1412ec91f: mov rax, qword ptr [rbp - 0x70]
    rax = v5905;

    // 0x1412ec928: mov rax, qword ptr [rbp - 0x30]
    rax = v6729;

    // 0x1412ec931: mov rax, qword ptr [rbp - 0x58]
    rax = v6804;

    // 0x1412ec93a: mov rax, qword ptr [rbp - 0x90]
    rax = v6959;

    // 0x1412ec961: setne al
    rax = t178;

    // 0x1412ec964: and al, r10b
    rax = t178;

    // 0x1412ec975: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7288;

    // 0x1412ec980: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3132;

    // 0x1412ec987: mov rcx, rsi
    rcx = v7839;

    // 0x1412ec98a: sub rcx, rax
    rcx = t179;

    // 0x1412ec98d: imul rcx, qword ptr [rbp - 0x38]
    rcx = t180;

    // 0x1412ec992: add rcx, rax
    rcx = t181;

    // 0x1412ec99d: mov eax, esi
    rax = t182;

    // 0x1412ec99f: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3158;

    // 0x1412ec9a6: sub rdi, rax
    rdi = t183;

    // 0x1412ec9a9: mov r9, qword ptr [rbp - 0x78]
    r9 = v5722;

    // 0x1412ec9b1: lea rcx, [r9 + rax]
    rcx = v7875;

    // 0x1412ec9b5: mov r8, qword ptr [rbp - 0x98]
    r8 = v3590;

    // 0x1412ec9bc: sub r8, rcx
    r8 = t184;

    // 0x1412ec9bf: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5113;

    // 0x1412ec9c3: imul r8, rbx
    r8 = v7897;

    // 0x1412ec9c7: sub rdi, r9
    rdi = v7879;

    // 0x1412ec9ca: sub rdi, r8
    rdi = t185;

    // 0x1412ec9cd: sub rdx, rax
    rdx = t186;

    // 0x1412ec9d0: sub rdx, r9
    rdx = v7927;

    // 0x1412ec9d3: mov rax, rdi
    rax = v7919;

    // 0x1412ec9d6: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5152;

    // 0x1412ec9de: sub rdx, rax
    rdx = v7935;

    // 0x1412ec9e1: sub rdx, r8
    rdx = t187;

    // 0x1412ec9e4: add r8, rcx
    r8 = t188;

    // 0x1412ec9e7: sub rdi, rax
    rdi = v7919;

    // 0x1412ec9ea: add r8, rax
    r8 = v7967;

    // 0x1412ec9ed: mov r9, qword ptr [rbp - 0x48]
    r9 = v5473;

    // 0x1412ec9f1: imul rdx, r9
    rdx = v7959;

    // 0x1412ec9f5: sub rdi, rdx
    rdi = t189;

    // 0x1412ec9f8: add r8, rdx
    r8 = t190;

    // 0x1412ec9fb: mov r10, qword ptr [rbp - 0x40]
    r10 = v5549;

    // 0x1412ec9ff: imul rdi, r10
    rdi = t191;

    // 0x1412eca03: add r8, rdi
    r8 = t192;

    // 0x1412eca18: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4722;

    // 0x1412eca29: mov rdx, rcx
    rdx = v8050;

    // 0x1412eca3d: mov rdi, rsi
    rdi = v7945;

    // 0x1412eca40: add rcx, rax
    rcx = v8062;

    // 0x1412eca55: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4513;

    // 0x1412eca5c: imul rax, rcx
    rax = v8095;

    // 0x1412eca71: imul r8, rcx
    r8 = v8105;

    // 0x1412eca8b: sub r8, rdx
    r8 = v8113;

    // 0x1412eca9b: imul rsi, rbx
    rsi = v8135;

    // 0x1412ecaa9: sub r8, rcx
    r8 = v8147;

    // 0x1412ecab9: imul rdi, r9
    rdi = v8177;

    // 0x1412ecac0: mov r9, r8
    r9 = v8189;

    // 0x1412ecad0: imul r8, r10
    r8 = t193;

    // 0x1412ecadb: add rax, rdx
    rax = v8213;

    // 0x1412ecae1: add rax, rcx
    rax = v8229;

    // 0x1412ecae7: add rax, r8
    rax = t194;

    // 0x1412ecaea: add rax, r11
    rax = t195;

    // 0x1412ecaf7: add rcx, rax
    rcx = t196;

    // 0x1412ecb01: pop rbp
    rbp = v2057;

    // 0x14042e413: mov rsp, r12
    rsp = v7692;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7707;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7720;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7733;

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
    r9 = v7746;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7088;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7278;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7232;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7855;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8019;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14018a5c1: mov rsi, rdx
    rsi = v8361;

    // 0x14018a5c4: mov rax, rcx
    rax = v8305;

    // 0x14018a5db: mov r10, rcx
    r10 = v8305;

    // 0x14018a5de: imul r10, r9
    r10 = t197;

    // 0x14018a5e2: mov rbx, r10
    rbx = v8449;

    // 0x14018a5e5: shr rbx, 0x20
    rbx = t198;

    // 0x14018a5e9: mov rcx, r10
    rcx = v8449;

    // 0x14018a5ec: shr rcx, 0x3c
    rcx = t199;

    // 0x14018a5f0: shr rbx, cl
    rbx = t200;

    // 0x14018a5f3: xor rbx, r10
    rbx = t201;

    // 0x14018a5f6: imul rbx, r9
    rbx = t202;

    // 0x14018a5fa: xor rbx, rax
    rbx = t203;

    // 0x14018a613: imul rcx, rbx
    rcx = t204;

    // 0x14018a621: xor rdi, rax
    rdi = t205;

    // 0x14018a624: xor rdi, rcx
    rdi = t206;

    // 0x14018a627: imul rbx, rdx
    rbx = t207;

    // 0x14018a632: sub rax, rbx
    rax = t208;

    // 0x14018a635: mov rcx, rdi
    rcx = v8524;

    // 0x1400bd968: mov rsi, rcx
    rsi = v8545;

    // 0x1400bd975: mov rdx, rcx
    rdx = v8545;

    // 0x1400bd978: imul rdx, rax
    rdx = t209;

    // 0x1400bd97c: mov r15, rdx
    r15 = v8669;

    // 0x1400bd97f: shr r15, 0x20
    r15 = t210;

    // 0x1400bd983: mov rcx, rdx
    rcx = v8669;

    // 0x1400bd986: shr rcx, 0x3c
    rcx = t211;

    // 0x1400bd98a: shr r15, cl
    r15 = t212;

    // 0x1400bd997: xor r15, rdx
    r15 = t213;

    // 0x1400bd99a: imul r15, rax
    r15 = t214;

    // 0x1400bd99e: xor r15, rsi
    r15 = t215;

    // 0x1400bd9a1: imul r14, r15
    r14 = t216;

    // 0x1400bd9ac: neg r14
    r14 = t217;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    rbx = t218;

    // 0x1400bd9ba: mov ecx, ebx
    rcx = t218;

    // 0x1400bd9bc: xor ecx, eax
    rcx = t219;

    // 0x1400bd9d4: imul rax, r15
    rax = t220;

    // 0x1400bd9df: neg rax
    rax = t221;

    // 0x1400bd9f0: imul rax, r15
    rax = t222;

    // 0x1400bd9fb: neg rax
    rax = t223;

    // 0x1400bda0c: imul rax, r15
    rax = t224;

    // 0x1400bda1a: xor r8, rsi
    r8 = t225;

    // 0x1400bda1d: xor r8, rax
    r8 = t226;

    // 0x1400bda3b: imul rax, r15
    rax = t227;

    // 0x1400bda46: sub r10, rax
    r10 = t228;

    // 0x14014ff78: mov rsi, r8
    rsi = v8809;

    // 0x14014ff7b: mov rax, rcx
    rax = v8825;

    // 0x14014ff88: mov r10, rsi
    r10 = v8916;

    // 0x14014ff8b: imul r10, r8
    r10 = t229;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8924;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t230;

    // 0x14014ff96: mov rcx, r10
    rcx = v8924;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t231;

    // 0x14014ff9d: shr rbx, cl
    rbx = t232;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8792;

    // 0x14014ffa3: xor rbx, r10
    rbx = t233;

    // 0x14014ffa6: imul rbx, r8
    rbx = t234;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t235;

    // 0x14014ffb1: or rax, r9
    rax = v8818;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t236;

    // 0x14014ffc9: neg rcx
    rcx = t237;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t238;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t239;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t240;

    // 0x14014fff8: imul rdx, rbx
    rdx = t241;

    // 0x140150003: sub r9, rdx
    r9 = t242;

    // 0x140150006: mov rdx, rax
    rdx = v8980;

    // 0x140097d90: push rbx
    rsp = 0x7fff001feea0;

    // 0x140097d91: mov r9, rdx
    r9 = v9043;

    // 0x140097d94: mov rax, rcx
    rax = v9020;

    // 0x140097da1: mov r10, rcx
    r10 = v9020;

    // 0x140097da4: imul r10, rdx
    r10 = t243;

    // 0x140097da8: mov rsi, r10
    rsi = v9101;

    // 0x140097dab: shr rsi, 0x20
    rsi = t244;

    // 0x140097daf: mov rcx, r10
    rcx = v9101;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t245;

    // 0x140097db6: shr rsi, cl
    rsi = t246;

    // 0x140097db9: xor rsi, r10
    rsi = t247;

    // 0x140097dbc: imul rsi, rdx
    rsi = t248;

    // 0x140097dc0: xor rsi, rax
    rsi = t249;

    // 0x140097dcd: imul rax, rsi
    rax = t250;

    // 0x140097ddb: xor rcx, rax
    rcx = t251;

    // 0x140097de8: imul rax, rsi
    rax = t252;

    // 0x140097df6: xor r11, rax
    r11 = t253;

    // 0x140097e03: imul rax, rsi
    rax = t254;

    // 0x140097e11: xor rsi, rax
    rsi = t255;

    // 0x140097e14: mov r10, rcx
    r10 = v9156;

    // 0x140097e1c: mov rax, r10
    rax = v9193;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t256;
    *(uint8_t*)0x7fff001fee4e = t257;
    *(uint8_t*)0x7fff001fee4d = t258;
    *(uint8_t*)0x7fff001fee4c = t259;
    *(uint8_t*)0x7fff001fee4b = t260;
    *(uint8_t*)0x7fff001fee4a = t261;
    *(uint8_t*)0x7fff001fee49 = t262;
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
    *(uint8_t*)0x7fff001fee77 = t263;
    *(uint8_t*)0x7fff001fee76 = t264;
    *(uint8_t*)0x7fff001fee75 = t265;
    *(uint8_t*)0x7fff001fee74 = t266;
    *(uint8_t*)0x7fff001fee73 = t267;
    *(uint8_t*)0x7fff001fee72 = t268;
    *(uint8_t*)0x7fff001fee71 = t269;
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
    *(uint8_t*)0x7fff001fee97 = t270;
    *(uint8_t*)0x7fff001fee96 = t271;
    *(uint8_t*)0x7fff001fee95 = t272;
    *(uint8_t*)0x7fff001fee94 = t273;
    *(uint8_t*)0x7fff001fee93 = t274;
    *(uint8_t*)0x7fff001fee92 = t275;
    *(uint8_t*)0x7fff001fee91 = t276;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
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
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t277;
    *(uint8_t*)0x7fff001feece = t278;
    *(uint8_t*)0x7fff001feecd = t279;
    *(uint8_t*)0x7fff001feecc = t280;
    *(uint8_t*)0x7fff001feecb = t281;
    *(uint8_t*)0x7fff001feeca = t282;
    *(uint8_t*)0x7fff001feec9 = t283;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t284;
    *(uint8_t*)0x7fff001fee26 = t285;
    *(uint8_t*)0x7fff001fee25 = t286;
    *(uint8_t*)0x7fff001fee24 = t287;
    *(uint8_t*)0x7fff001fee23 = t288;
    *(uint8_t*)0x7fff001fee22 = t289;
    *(uint8_t*)0x7fff001fee21 = t290;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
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
    *(uint8_t*)0x7fff001fef2f = t291;
    *(uint8_t*)0x7fff001fef2e = t292;
    *(uint8_t*)0x7fff001fef2d = t293;
    *(uint8_t*)0x7fff001fef2c = t294;
    *(uint8_t*)0x7fff001fef2b = t295;
    *(uint8_t*)0x7fff001fef2a = t296;
    *(uint8_t*)0x7fff001fef29 = t297;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t298;
    *(uint8_t*)0x7fff001fef3e = t299;
    *(uint8_t*)0x7fff001fef3d = t300;
    *(uint8_t*)0x7fff001fef3c = t301;
    *(uint8_t*)0x7fff001fef3b = t302;
    *(uint8_t*)0x7fff001fef3a = t303;
    *(uint8_t*)0x7fff001fef39 = t304;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t305;
    *(uint8_t*)0x7fff001fef46 = t306;
    *(uint8_t*)0x7fff001fef45 = t307;
    *(uint8_t*)0x7fff001fef44 = t308;
    *(uint8_t*)0x7fff001fef43 = t309;
    *(uint8_t*)0x7fff001fef42 = t310;
    *(uint8_t*)0x7fff001fef41 = t311;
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
    *(uint8_t*)0x7fff001fef67 = t312;
    *(uint8_t*)0x7fff001fef66 = t313;
    *(uint8_t*)0x7fff001fef65 = t314;
    *(uint8_t*)0x7fff001fef64 = t315;
    *(uint8_t*)0x7fff001fef63 = t316;
    *(uint8_t*)0x7fff001fef62 = t317;
    *(uint8_t*)0x7fff001fef61 = t318;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t319;
    *(uint8_t*)0x7fff001fef96 = t320;
    *(uint8_t*)0x7fff001fef95 = t321;
    *(uint8_t*)0x7fff001fef94 = t322;
    *(uint8_t*)0x7fff001fef93 = t323;
    *(uint8_t*)0x7fff001fef92 = t324;
    *(uint8_t*)0x7fff001fef91 = t325;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t326;
    *(uint8_t*)0x7fff001fef9e = t327;
    *(uint8_t*)0x7fff001fef9d = t328;
    *(uint8_t*)0x7fff001fef9c = t329;
    *(uint8_t*)0x7fff001fef9b = t330;
    *(uint8_t*)0x7fff001fef9a = t331;
    *(uint8_t*)0x7fff001fef99 = t332;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t333;
    *(uint8_t*)0x7fff001fefb6 = t334;
    *(uint8_t*)0x7fff001fefb5 = t335;
    *(uint8_t*)0x7fff001fefb4 = t336;
    *(uint8_t*)0x7fff001fefb3 = t337;
    *(uint8_t*)0x7fff001fefb2 = t338;
    *(uint8_t*)0x7fff001fefb1 = t339;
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

    // 0x14042793e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140019c2b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140019c39: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140019c4e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1412eb9ee: push rbp
    *(uint8_t*)0x7fff001fee37 = t312;
    *(uint8_t*)0x7fff001fee36 = t313;
    *(uint8_t*)0x7fff001fee35 = t314;
    *(uint8_t*)0x7fff001fee34 = t315;
    *(uint8_t*)0x7fff001fee33 = t316;
    *(uint8_t*)0x7fff001fee32 = t317;
    *(uint8_t*)0x7fff001fee31 = t318;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1412eba01: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t340;
    *(uint8_t*)0x7fff001fedf6 = t341;
    *(uint8_t*)0x7fff001fedf5 = t342;
    *(uint8_t*)0x7fff001fedf4 = t343;
    *(uint8_t*)0x7fff001fedf3 = t344;
    *(uint8_t*)0x7fff001fedf2 = t345;
    *(uint8_t*)0x7fff001fedf1 = t346;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x1412eba0d: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v2818;

    // 0x1412eba3a: cmp rdx, rcx
    *(bytes<0>*)<sym> = t347;

    // 0x1412eba3d: adc eax, 0
    *(bytes<0>*)<sym> = t348;

    // 0x1412eba69: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x224f8c592b08a3a9;

    // 0x1412eba6c: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1412eba7d: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x224f8c592b08a3aa;

    // 0x1412eba90: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x71a49e3c5cdef9b4;

    // 0x1412eba97: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2968;

    // 0x1412ebaa7: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x71a49e3c5cdef9b3;

    // 0x1412ebaae: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2998;

    // 0x1412ebad7: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x5b;
    *(uint8_t*)0x7fff001fed7e = 0x30;
    *(uint8_t*)0x7fff001fed7d = 0xd3;
    *(uint8_t*)0x7fff001fed7c = 0xc0;
    *(uint8_t*)0x7fff001fed7b = 0xc1;
    *(uint8_t*)0x7fff001fed7a = 0xa2;
    *(uint8_t*)0x7fff001fed79 = 0x8a;
    *(uint64_t*)0x7fff001fed78 = v3048;

    // 0x1412ebae3: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t349;
    *(uint8_t*)0x7fff001fedbe = t350;
    *(uint8_t*)0x7fff001fedbd = t351;
    *(uint8_t*)0x7fff001fedbc = t352;
    *(uint8_t*)0x7fff001fedbb = t353;
    *(uint8_t*)0x7fff001fedba = t354;
    *(uint8_t*)0x7fff001fedb9 = t355;
    *(uint64_t*)0x7fff001fedb8 = v3061;

    // 0x1412ebaec: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t356;
    *(uint8_t*)0x7fff001fee06 = t357;
    *(uint8_t*)0x7fff001fee05 = t358;
    *(uint8_t*)0x7fff001fee04 = t359;
    *(uint8_t*)0x7fff001fee03 = t360;
    *(uint8_t*)0x7fff001fee02 = t361;
    *(uint8_t*)0x7fff001fee01 = t362;
    *(uint64_t*)0x7fff001fee00 = v3074;

    // 0x1412ebaf5: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t363;
    *(uint8_t*)0x7fff001fedde = t364;
    *(uint8_t*)0x7fff001feddd = t365;
    *(uint8_t*)0x7fff001feddc = t366;
    *(uint8_t*)0x7fff001feddb = t367;
    *(uint8_t*)0x7fff001fedda = t368;
    *(uint8_t*)0x7fff001fedd9 = t369;
    *(uint64_t*)0x7fff001fedd8 = v3087;

    // 0x1412ebb11: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t370;
    *(uint8_t*)0x7fff001feda6 = t371;
    *(uint8_t*)0x7fff001feda5 = t372;
    *(uint8_t*)0x7fff001feda4 = t373;
    *(uint8_t*)0x7fff001feda3 = t374;
    *(uint8_t*)0x7fff001feda2 = t375;
    *(uint8_t*)0x7fff001feda1 = t376;
    *(uint64_t*)0x7fff001feda0 = v3104;

    // 0x1412ebb20: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = t377;
    *(uint8_t*)0x7fff001fed4e = t378;
    *(uint8_t*)0x7fff001fed4d = t379;
    *(uint8_t*)0x7fff001fed4c = t380;
    *(uint8_t*)0x7fff001fed4b = t381;
    *(uint8_t*)0x7fff001fed4a = t382;
    *(uint8_t*)0x7fff001fed49 = t383;
    *(uint64_t*)0x7fff001fed48 = v3117;

    // 0x1412ebb37: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t384;
    *(uint8_t*)0x7fff001fed86 = t385;
    *(uint8_t*)0x7fff001fed85 = t386;
    *(uint8_t*)0x7fff001fed84 = t387;
    *(uint8_t*)0x7fff001fed83 = t388;
    *(uint8_t*)0x7fff001fed82 = t389;
    *(uint8_t*)0x7fff001fed81 = t390;
    *(uint64_t*)0x7fff001fed80 = v3132;

    // 0x1412ebb46: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t391;
    *(uint8_t*)0x7fff001fed56 = t392;
    *(uint8_t*)0x7fff001fed55 = t393;
    *(uint8_t*)0x7fff001fed54 = t394;
    *(uint8_t*)0x7fff001fed53 = t395;
    *(uint8_t*)0x7fff001fed52 = t396;
    *(uint8_t*)0x7fff001fed51 = t397;
    *(uint64_t*)0x7fff001fed50 = v3145;

    // 0x1412ebb55: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t398;
    *(uint8_t*)0x7fff001fed26 = t399;
    *(uint8_t*)0x7fff001fed25 = t400;
    *(uint8_t*)0x7fff001fed24 = t401;
    *(uint8_t*)0x7fff001fed23 = t402;
    *(uint8_t*)0x7fff001fed22 = t403;
    *(uint8_t*)0x7fff001fed21 = t404;
    *(uint64_t*)0x7fff001fed20 = v3158;

    // 0x1412ebb64: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x11;
    *(uint8_t*)0x7fff001fed36 = 0xc;
    *(uint8_t*)0x7fff001fed35 = 0x20;
    *(uint8_t*)0x7fff001fed34 = 0x39;
    *(uint8_t*)0x7fff001fed33 = 0x1f;
    *(uint8_t*)0x7fff001fed32 = 0x5c;
    *(uint8_t*)0x7fff001fed31 = 0xea;
    *(uint64_t*)0x7fff001fed30 = v3171;

    // 0x1412ebb6f: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3184;

    // 0x1412ebb90: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t405;
    *(uint8_t*)0x7fff001fed3e = t406;
    *(uint8_t*)0x7fff001fed3d = t407;
    *(uint8_t*)0x7fff001fed3c = t408;
    *(uint8_t*)0x7fff001fed3b = t409;
    *(uint8_t*)0x7fff001fed3a = t410;
    *(uint8_t*)0x7fff001fed39 = t411;
    *(uint64_t*)0x7fff001fed38 = v3130;

    // 0x1412ebbc6: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3295;

    // 0x1412ebc16: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3395;

    // 0x1412ebc30: cmp r9, rdi
    *(bytes<0>*)<sym> = 0xad3bb10387ed7f45;

    // 0x1412ebc44: cmp r9, rdi
    *(bytes<0>*)<sym> = 0xad3bb10387ed7f46;

    // 0x1412ebc6b: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v3102;

    // 0x1412ebc7c: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v2895;

    // 0x1412ebd40: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3753;

    // 0x1412ebd54: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3782;

    // 0x1412ebd75: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3590;

    // 0x1412ebdb0: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v2949;

    // 0x1412ebea9: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v4180;

    // 0x1412ebef0: cmp r15, rcx
    *(bytes<0>*)<sym> = t412;

    // 0x1412ebef6: and eax, ebx
    *(bytes<0>*)<sym> = t413;

    // 0x1412ebfa7: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v2831;

    // 0x1412ebfb2: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0x50;

    // 0x1412ebfb9: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4513;

    // 0x1412ebff2: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1412ec01c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x88fccaab76cbb54c;

    // 0x1412ec051: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4691;

    // 0x1412ec062: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0xb2;
    *(uint8_t*)0x7fff001fed66 = 0xbf;
    *(uint8_t*)0x7fff001fed65 = 0x4e;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x8b;
    *(uint8_t*)0x7fff001fed62 = 0xf4;
    *(uint8_t*)0x7fff001fed61 = 0x36;
    *(uint64_t*)0x7fff001fed60 = v4722;

    // 0x1412ec0f1: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4881;

    // 0x1412ec13a: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4979;

    // 0x1412ec16b: mov qword ptr [rcx + rsi], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x18;
    *(uint8_t*)0x7fff001ff009 = 0xa5;
    *(uint64_t*)0x7fff001ff008 = v3913;

    // 0x1412ec186: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5067;

    // 0x1412ec1a1: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5113;

    // 0x1412ec1bc: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5152;

    // 0x1412ec2e1: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5473;

    // 0x1412ec316: and r13d, r15d
    *(bytes<0>*)<sym> = t414;

    // 0x1412ec35d: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t415;
    *(uint8_t*)0x7fff001fedf6 = t416;
    *(uint8_t*)0x7fff001fedf5 = t417;
    *(uint8_t*)0x7fff001fedf4 = t418;
    *(uint8_t*)0x7fff001fedf3 = t419;
    *(uint8_t*)0x7fff001fedf2 = t420;
    *(uint8_t*)0x7fff001fedf1 = t421;
    *(uint64_t*)0x7fff001fedf0 = v5549;

    // 0x1412ec364: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t422;
    *(uint8_t*)0x7fff001fedce = t423;
    *(uint8_t*)0x7fff001fedcd = t424;
    *(uint8_t*)0x7fff001fedcc = t425;
    *(uint8_t*)0x7fff001fedcb = t426;
    *(uint8_t*)0x7fff001fedca = t427;
    *(uint8_t*)0x7fff001fedc9 = t428;
    *(uint64_t*)0x7fff001fedc8 = v5673;

    // 0x1412ec389: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5722;

    // 0x1412ec403: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t429;
    *(uint8_t*)0x7fff001fedc6 = t430;
    *(uint8_t*)0x7fff001fedc5 = t431;
    *(uint8_t*)0x7fff001fedc4 = t432;
    *(uint8_t*)0x7fff001fedc3 = t433;
    *(uint8_t*)0x7fff001fedc2 = t434;
    *(uint8_t*)0x7fff001fedc1 = t435;
    *(uint64_t*)0x7fff001fedc0 = v5905;

    // 0x1412ec414: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x56;
    *(uint8_t*)0x7fff001fed76 = 0x6f;
    *(uint8_t*)0x7fff001fed75 = 0xcf;
    *(uint8_t*)0x7fff001fed74 = 0xb3;
    *(uint8_t*)0x7fff001fed73 = 0x35;
    *(uint8_t*)0x7fff001fed72 = 0x9f;
    *(uint8_t*)0x7fff001fed71 = 0xe2;
    *(uint64_t*)0x7fff001fed70 = v5926;

    // 0x1412ec432: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t436;
    *(uint8_t*)0x7fff001fee06 = t437;
    *(uint8_t*)0x7fff001fee05 = t438;
    *(uint8_t*)0x7fff001fee04 = t439;
    *(uint8_t*)0x7fff001fee03 = t440;
    *(uint8_t*)0x7fff001fee02 = t441;
    *(uint8_t*)0x7fff001fee01 = t442;
    *(uint64_t*)0x7fff001fee00 = v5956;

    // 0x1412ec43d: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v5979;

    // 0x1412ec455: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6017;

    // 0x1412ec476: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6062;

    // 0x1412ec4a6: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6128;

    // 0x1412ec4f9: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412ec502: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412ec52a: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412ec532: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412ec57c: cmp qword ptr [rbp - 0x28], r13
    *(bytes<0>*)<sym> = v6062;

    // 0x1412ec583: cmp rsi, r13
    *(bytes<0>*)<sym> = v6152;

    // 0x1412ec5a4: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412ec5b2: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412ec62a: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t443;
    *(uint8_t*)0x7fff001fee06 = t444;
    *(uint8_t*)0x7fff001fee05 = t445;
    *(uint8_t*)0x7fff001fee04 = t446;
    *(uint8_t*)0x7fff001fee03 = t447;
    *(uint8_t*)0x7fff001fee02 = t448;
    *(uint8_t*)0x7fff001fee01 = t449;
    *(uint64_t*)0x7fff001fee00 = v6729;

    // 0x1412ec657: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t450;
    *(uint8_t*)0x7fff001fedfe = t451;
    *(uint8_t*)0x7fff001fedfd = t452;
    *(uint8_t*)0x7fff001fedfc = t453;
    *(uint8_t*)0x7fff001fedfb = t454;
    *(uint8_t*)0x7fff001fedfa = t455;
    *(uint8_t*)0x7fff001fedf9 = t456;
    *(uint64_t*)0x7fff001fedf8 = v6768;

    // 0x1412ec65e: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t457;
    *(uint8_t*)0x7fff001fedde = t458;
    *(uint8_t*)0x7fff001feddd = t459;
    *(uint8_t*)0x7fff001feddc = t460;
    *(uint8_t*)0x7fff001feddb = t461;
    *(uint8_t*)0x7fff001fedda = t462;
    *(uint8_t*)0x7fff001fedd9 = t463;
    *(uint64_t*)0x7fff001fedd8 = v6804;

    // 0x1412ec69e: or ebx, r8d
    *(bytes<0>*)<sym> = t464;

    // 0x1412ec6a1: cmp rdi, rax
    *(bytes<0>*)<sym> = t465;

    // 0x1412ec6a4: adc r9d, r8d
    *(bytes<0>*)<sym> = t466;

    // 0x1412ec6aa: cmp rdi, rsi
    *(bytes<0>*)<sym> = v6859;

    // 0x1412ec6ad: sbb r9d, ebx
    *(bytes<0>*)<sym> = t467;

    // 0x1412ec6c8: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t468;
    *(uint8_t*)0x7fff001feda6 = t469;
    *(uint8_t*)0x7fff001feda5 = t470;
    *(uint8_t*)0x7fff001feda4 = t471;
    *(uint8_t*)0x7fff001feda3 = t472;
    *(uint8_t*)0x7fff001feda2 = t473;
    *(uint8_t*)0x7fff001feda1 = t474;
    *(uint64_t*)0x7fff001feda0 = v6959;

    // 0x1412ec7df: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0xa5;
    *(uint8_t*)0x7fff001fede2 = 0x1a;
    *(uint8_t*)0x7fff001fede1 = 0x70;
    *(uint64_t*)0x7fff001fede0 = v7288;

    // 0x1412ec7f0: mov dword ptr [rbp - 0x20], r10d
    *(uint8_t*)0x7fff001fee13 = 0xca;
    *(uint8_t*)0x7fff001fee12 = 0xd2;
    *(uint8_t*)0x7fff001fee11 = 0x3f;
    *(uint32_t*)0x7fff001fee10 = 0xcad23f36;

    // 0x1412ec7fe: cmp ecx, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1412ec806: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x4000;

    // 0x1412ec91b: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t475;
    *(uint8_t*)0x7fff001fee46 = t476;
    *(uint8_t*)0x7fff001fee45 = t477;
    *(uint8_t*)0x7fff001fee44 = t478;
    *(uint8_t*)0x7fff001fee43 = t479;
    *(uint8_t*)0x7fff001fee42 = t480;
    *(uint8_t*)0x7fff001fee41 = t481;
    *(uint64_t*)0x7fff001fee40 = v7694;

    // 0x1412ec923: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t482;
    *(uint8_t*)0x7fff001fee4e = t483;
    *(uint8_t*)0x7fff001fee4d = t484;
    *(uint8_t*)0x7fff001fee4c = t485;
    *(uint8_t*)0x7fff001fee4b = t486;
    *(uint8_t*)0x7fff001fee4a = t487;
    *(uint8_t*)0x7fff001fee49 = t488;
    *(uint64_t*)0x7fff001fee48 = v7707;

    // 0x1412ec92c: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t489;
    *(uint8_t*)0x7fff001fee76 = t490;
    *(uint8_t*)0x7fff001fee75 = t491;
    *(uint8_t*)0x7fff001fee74 = t492;
    *(uint8_t*)0x7fff001fee73 = t493;
    *(uint8_t*)0x7fff001fee72 = t494;
    *(uint8_t*)0x7fff001fee71 = t495;
    *(uint64_t*)0x7fff001fee70 = v7720;

    // 0x1412ec935: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t496;
    *(uint8_t*)0x7fff001fee96 = t497;
    *(uint8_t*)0x7fff001fee95 = t498;
    *(uint8_t*)0x7fff001fee94 = t499;
    *(uint8_t*)0x7fff001fee93 = t500;
    *(uint8_t*)0x7fff001fee92 = t501;
    *(uint8_t*)0x7fff001fee91 = t502;
    *(uint64_t*)0x7fff001fee90 = v7733;

    // 0x1412ec941: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t503;
    *(uint8_t*)0x7fff001fef2e = t504;
    *(uint8_t*)0x7fff001fef2d = t505;
    *(uint8_t*)0x7fff001fef2c = t506;
    *(uint8_t*)0x7fff001fef2b = t507;
    *(uint8_t*)0x7fff001fef2a = t508;
    *(uint8_t*)0x7fff001fef29 = t509;
    *(uint64_t*)0x7fff001fef28 = v7746;

    // 0x1412ec949: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7088;

    // 0x1412ec951: mov qword ptr [r12 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t510;
    *(uint8_t*)0x7fff001fef46 = t511;
    *(uint8_t*)0x7fff001fef45 = t512;
    *(uint8_t*)0x7fff001fef44 = t513;
    *(uint8_t*)0x7fff001fef43 = t514;
    *(uint8_t*)0x7fff001fef42 = t515;
    *(uint8_t*)0x7fff001fef41 = t516;
    *(uint64_t*)0x7fff001fef40 = v7278;

    // 0x1412ec959: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t517;
    *(uint8_t*)0x7fff001fef66 = t518;
    *(uint8_t*)0x7fff001fef65 = t519;
    *(uint8_t*)0x7fff001fef64 = t520;
    *(uint8_t*)0x7fff001fef63 = t521;
    *(uint8_t*)0x7fff001fef62 = t522;
    *(uint8_t*)0x7fff001fef61 = t523;
    *(uint64_t*)0x7fff001fef60 = v7232;

    // 0x1412ec995: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t524;
    *(uint8_t*)0x7fff001fef96 = t525;
    *(uint8_t*)0x7fff001fef95 = t526;
    *(uint8_t*)0x7fff001fef94 = t527;
    *(uint8_t*)0x7fff001fef93 = t528;
    *(uint8_t*)0x7fff001fef92 = t529;
    *(uint8_t*)0x7fff001fef91 = t530;
    *(uint64_t*)0x7fff001fef90 = v7855;

    // 0x1412ec99d: mov eax, esi
    *(bytes<0>*)<sym> = t531;

    // 0x1412eca06: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t532;
    *(uint8_t*)0x7fff001fefb6 = t533;
    *(uint8_t*)0x7fff001fefb5 = t534;
    *(uint8_t*)0x7fff001fefb4 = t535;
    *(uint8_t*)0x7fff001fefb3 = t536;
    *(uint8_t*)0x7fff001fefb2 = t537;
    *(uint8_t*)0x7fff001fefb1 = t538;
    *(uint64_t*)0x7fff001fefb0 = v8019;

    // 0x1412eca43: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8076;

    // 0x14042e416: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xe4;
    *(uint64_t*)0x7fff001fee38 = 0x14042e41b;

    // 0x14042e423: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xe4;
    *(uint64_t*)0x7fff001feff8 = 0x14042e427;

    // 0x14018a5b8: push r14
    *(uint8_t*)0x7fff001feff7 = t539;
    *(uint8_t*)0x7fff001feff6 = t540;
    *(uint8_t*)0x7fff001feff5 = t541;
    *(uint8_t*)0x7fff001feff4 = t542;
    *(uint8_t*)0x7fff001feff3 = t543;
    *(uint8_t*)0x7fff001feff2 = t544;
    *(uint8_t*)0x7fff001feff1 = t545;
    *(uint64_t*)0x7fff001feff0 = v8317;

    // 0x14018a5ba: push rsi
    *(uint8_t*)0x7fff001fefef = t546;
    *(uint8_t*)0x7fff001fefee = t547;
    *(uint8_t*)0x7fff001fefed = t548;
    *(uint8_t*)0x7fff001fefec = t549;
    *(uint8_t*)0x7fff001fefeb = t550;
    *(uint8_t*)0x7fff001fefea = t551;
    *(uint8_t*)0x7fff001fefe9 = t552;
    *(uint64_t*)0x7fff001fefe8 = v8325;

    // 0x14018a5bb: push rdi
    *(uint8_t*)0x7fff001fefe7 = t553;
    *(uint8_t*)0x7fff001fefe6 = t554;
    *(uint8_t*)0x7fff001fefe5 = t555;
    *(uint8_t*)0x7fff001fefe4 = t556;
    *(uint8_t*)0x7fff001fefe3 = t557;
    *(uint8_t*)0x7fff001fefe2 = t558;
    *(uint8_t*)0x7fff001fefe1 = t559;
    *(uint64_t*)0x7fff001fefe0 = v8357;

    // 0x14018a5bc: push rbx
    *(uint8_t*)0x7fff001fefdf = t560;
    *(uint8_t*)0x7fff001fefde = t561;
    *(uint8_t*)0x7fff001fefdd = t562;
    *(uint8_t*)0x7fff001fefdc = t563;
    *(uint8_t*)0x7fff001fefdb = t564;
    *(uint8_t*)0x7fff001fefda = t565;
    *(uint8_t*)0x7fff001fefd9 = t566;
    *(uint64_t*)0x7fff001fefd8 = v8355;

    // 0x14018a5fd: mov qword ptr [rsi], r8
    *(uint8_t*)0x1f = t567;
    *(uint8_t*)0x1e = t568;
    *(uint8_t*)0x1d = t569;
    *(uint8_t*)0x1c = t570;
    *(uint8_t*)0x1b = t571;
    *(uint8_t*)0x1a = t572;
    *(uint8_t*)0x19 = t573;
    *(uint64_t*)0x18 = v8311;

    // 0x14018a638: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x18;
    *(uint8_t*)0x7fff001fefa9 = 0xa6;
    *(uint64_t*)0x7fff001fefa8 = 0x14018a63a;

    // 0x1400bd958: push r15
    *(uint8_t*)0x7fff001fefa7 = t574;
    *(uint8_t*)0x7fff001fefa6 = t575;
    *(uint8_t*)0x7fff001fefa5 = t576;
    *(uint8_t*)0x7fff001fefa4 = t577;
    *(uint8_t*)0x7fff001fefa3 = t578;
    *(uint8_t*)0x7fff001fefa2 = t579;
    *(uint8_t*)0x7fff001fefa1 = t580;
    *(uint64_t*)0x7fff001fefa0 = v8341;

    // 0x1400bd95a: push r14
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v8507;

    // 0x1400bd95c: push r13
    *(uint8_t*)0x7fff001fef97 = t581;
    *(uint8_t*)0x7fff001fef96 = t582;
    *(uint8_t*)0x7fff001fef95 = t583;
    *(uint8_t*)0x7fff001fef94 = t584;
    *(uint8_t*)0x7fff001fef93 = t585;
    *(uint8_t*)0x7fff001fef92 = t586;
    *(uint8_t*)0x7fff001fef91 = t587;
    *(uint64_t*)0x7fff001fef90 = v8339;

    // 0x1400bd95e: push r12
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x60;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x4;
    *(uint64_t*)0x7fff001fef88 = v8315;

    // 0x1400bd960: push rsi
    *(uint8_t*)0x7fff001fef87 = t588;
    *(uint8_t*)0x7fff001fef86 = t589;
    *(uint8_t*)0x7fff001fef85 = t590;
    *(uint8_t*)0x7fff001fef84 = t591;
    *(uint8_t*)0x7fff001fef83 = t592;
    *(uint8_t*)0x7fff001fef82 = t593;
    *(uint8_t*)0x7fff001fef81 = t594;
    *(uint64_t*)0x7fff001fef80 = v8439;

    // 0x1400bd961: push rdi
    *(uint8_t*)0x7fff001fef7f = t595;
    *(uint8_t*)0x7fff001fef7e = t596;
    *(uint8_t*)0x7fff001fef7d = t597;
    *(uint8_t*)0x7fff001fef7c = t598;
    *(uint8_t*)0x7fff001fef7b = t599;
    *(uint8_t*)0x7fff001fef7a = t600;
    *(uint8_t*)0x7fff001fef79 = t601;
    *(uint64_t*)0x7fff001fef78 = v8524;

    // 0x1400bd962: push rbp
    *(uint8_t*)0x7fff001fef77 = t602;
    *(uint8_t*)0x7fff001fef76 = t603;
    *(uint8_t*)0x7fff001fef75 = t604;
    *(uint8_t*)0x7fff001fef74 = t605;
    *(uint8_t*)0x7fff001fef73 = t606;
    *(uint8_t*)0x7fff001fef72 = t607;
    *(uint8_t*)0x7fff001fef71 = t608;
    *(uint64_t*)0x7fff001fef70 = v8347;

    // 0x1400bd963: push rbx
    *(uint8_t*)0x7fff001fef6f = t609;
    *(uint8_t*)0x7fff001fef6e = t610;
    *(uint8_t*)0x7fff001fef6d = t611;
    *(uint8_t*)0x7fff001fef6c = t612;
    *(uint8_t*)0x7fff001fef6b = t613;
    *(uint8_t*)0x7fff001fef6a = t614;
    *(uint8_t*)0x7fff001fef69 = t615;
    *(uint64_t*)0x7fff001fef68 = v8531;

    // 0x1400bd9b3: imul ebx, r15d, 0xcdddc476
    *(bytes<0>*)<sym> = t616;

    // 0x1400bd9bc: xor ecx, eax
    *(bytes<0>*)<sym> = t617;

    // 0x1400bd9be: cmp ecx, 0xe2eaae55
    *(bytes<0>*)<sym> = t618;

    // 0x1400bda49: call r10
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x40;
    *(uint8_t*)0x7fff001fef0a = 0xb;
    *(uint8_t*)0x7fff001fef09 = 0xda;
    *(uint64_t*)0x7fff001fef08 = 0x1400bda4c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef07 = t619;
    *(uint8_t*)0x7fff001fef06 = t620;
    *(uint8_t*)0x7fff001fef05 = t621;
    *(uint8_t*)0x7fff001fef04 = t622;
    *(uint8_t*)0x7fff001fef03 = t623;
    *(uint8_t*)0x7fff001fef02 = t624;
    *(uint8_t*)0x7fff001fef01 = t625;
    *(uint64_t*)0x7fff001fef00 = v8724;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001feeff = t626;
    *(uint8_t*)0x7fff001feefe = t627;
    *(uint8_t*)0x7fff001feefd = t628;
    *(uint8_t*)0x7fff001feefc = t629;
    *(uint8_t*)0x7fff001feefb = t630;
    *(uint8_t*)0x7fff001feefa = t631;
    *(uint8_t*)0x7fff001feef9 = t632;
    *(uint64_t*)0x7fff001feef8 = v8663;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001feef7 = t595;
    *(uint8_t*)0x7fff001feef6 = t596;
    *(uint8_t*)0x7fff001feef5 = t597;
    *(uint8_t*)0x7fff001feef4 = t598;
    *(uint8_t*)0x7fff001feef3 = t599;
    *(uint8_t*)0x7fff001feef2 = t600;
    *(uint8_t*)0x7fff001feef1 = t601;
    *(uint64_t*)0x7fff001feef0 = v8524;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feeef = t633;
    *(uint8_t*)0x7fff001feeee = t634;
    *(uint8_t*)0x7fff001feeed = t635;
    *(uint8_t*)0x7fff001feeec = t636;
    *(uint8_t*)0x7fff001feeeb = t637;
    *(uint8_t*)0x7fff001feeea = t638;
    *(uint8_t*)0x7fff001feee9 = t639;
    *(uint64_t*)0x7fff001feee8 = v8735;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x1;
    *(uint8_t*)0x7fff001feebb = 0x40;
    *(uint8_t*)0x7fff001feeba = 0x15;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001feeb7 = t640;
    *(uint8_t*)0x7fff001feeb6 = t641;
    *(uint8_t*)0x7fff001feeb5 = t642;
    *(uint8_t*)0x7fff001feeb4 = t643;
    *(uint8_t*)0x7fff001feeb3 = t644;
    *(uint8_t*)0x7fff001feeb2 = t645;
    *(uint8_t*)0x7fff001feeb1 = t646;
    *(uint64_t*)0x7fff001feeb0 = v8916;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v8953;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001feea7 = t647;
    *(uint8_t*)0x7fff001feea6 = t648;
    *(uint8_t*)0x7fff001feea5 = t649;
    *(uint8_t*)0x7fff001feea4 = t650;
    *(uint8_t*)0x7fff001feea3 = t651;
    *(uint8_t*)0x7fff001feea2 = t652;
    *(uint8_t*)0x7fff001feea1 = t653;
    *(uint64_t*)0x7fff001feea0 = v8966;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t654;
```
