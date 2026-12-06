# Devirtualized pseudocode — chain bdll_1803bdd69

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bdd69` |
| seed | `0xcd6728f0ebe64699` |
| insns_emulated | `4000` |
| expected_insns | `1582` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1268` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1468 |
| raw mem_writes | 6314 |
| stmts after lifting | 7782 |
| constant-only writes before fold | 6505 |
| constant-only writes after fold  | 6505 |
| byte-stores coalesced | 156 |
| stmts killed by DCE | 5825 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x3e8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x126a
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2051), 0x0)
    t2 = (v2981 + v2892)
    t3 = (v2974 + v2994)
    t4 = (v3002 - v2837)
    t5 = (v3010 - v2935)
    t6 = (v3026 + v3018)
    t7 = (v3044 + v3063)
    t8 = concat(extract<63:8>(v2051), 0x4e)
    t9 = (v3509 * v2054)
   t10 = (v3842 + v2994)
   t11 = (v3849 - v3759)
   t12 = (v3857 - v3788)
   t13 = (v3873 + v3865)
   t14 = -(v3907)
   t15 = (v3899 + v3907)
   t16 = (v3919 + v3927)
   t17 = (v3965 + v2994)
   t18 = (v3972 - v3956)
   t19 = (v3988 + v3980)
   t20 = (v3998 + v3956)
   t21 = (v2994 - v4002)
   t22 = (v4021 + v4029)
   t23 = (v3647 - v4002)
   t24 = (v4084 - v4045)
   t25 = (v4100 + v4092)
   t26 = (v4002 + v3675)
   t27 = (v4110 + v4045)
   t28 = (v4118 + v4126)
   t29 = concat(extract<63:8>(v5849), 0x1)
   t30 = concat(extract<63:8>(v5849), 0x0)
   t31 = zext<?>(v6392)
   t32 = -(v6393)
   t33 = (v6393 + v6411)
   t34 = (v6417 - v6411)
   t35 = (v6401 - v6411)
   t36 = (v6467 + v6463)
   t37 = (v6475 - v6463)
   t38 = (v6499 + v6483)
   t39 = (v6522 * v6390)
   t40 = (v6546 - v6542)
   t41 = (v6532 - v6542)
   t42 = (v6554 + v6574)
   t43 = (v6564 - v6574)
   t44 = (v7140 ^ v7138)
   t45 = (v7142 * v7138)
   t46 = (v7153 >> 0x3c)
   t47 = (v7162 >> 0x20)
   t48 = (v7164 >> (zext<64>(extract<7:0>(v7155)) & 0x3f))
   t49 = (v7171 ^ v7149)
   t50 = (v7178 * v7138)
   t51 = (v7191 ^ v7189)
   t52 = (v7193 * v7189)
   t53 = (v7204 >> 0x3c)
   t54 = (v7213 >> 0x20)
   t55 = (v7215 >> (zext<64>(extract<7:0>(v7206)) & 0x3f))
   t56 = (v7222 ^ v7200)
   t57 = (v7229 * v7189)
   t58 = (v7236 ^ v7185)
   t59 = (v7247 ^ v7240)
   t60 = (v7258 ^ v7256)
   t61 = (v7271 * v7256)
   t62 = (v7282 >> 0x3c)
   t63 = (v7291 >> 0x20)
   t64 = (v7293 >> (zext<64>(extract<7:0>(v7284)) & 0x3f))
   t65 = (v7300 ^ v7278)
   t66 = (v7307 * v7256)
   t67 = (v7314 ^ v7185)
   t68 = (v7325 ^ v7318)
   t69 = (v7327 | v7249)
   t70 = concat(0x0, ((v7346 == 1) ? 0x1 : 0x0))
   t71 = (v7136 ^ v7350)
   t72 = (v7352 * v7350)
   t73 = (v7363 >> 0x3c)
   t74 = (v7372 >> 0x20)
   t75 = (v7374 >> (zext<64>(extract<7:0>(v7365)) & 0x3f))
   t76 = (v7381 ^ v7359)
   t77 = (v7388 * v7350)
   t78 = (v7395 ^ v7185)
   t79 = concat(0x0, ((v7414 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v7420)
   t81 = (v7454 ^ v6336)
   t82 = (v7495 * v7508)
   t83 = (v7510 + v2051)
   t84 = (v7533 * v7428)
   t85 = (v7535 + v2234)
   t86 = (0x18 + v7643)
   t87 = (v7817 & v7564)
   t88 = (v7842 >> 0x28)
   t89 = zext<?>(v7872)
   t90 = (v7873 << 0x28)
   t91 = (v7900 | v7819)
   t92 = (v7914 - v7907)
   t93 = (v7990 + v7844)
   t94 = (v7997 - v7907)
   t95 = (v8021 + v8013)
   t96 = (v8146 ^ v8144)
   t97 = (v8148 * v8144)
   t98 = (v8159 >> 0x3c)
   t99 = (v8168 >> 0x20)
  t100 = (v8170 >> (zext<64>(extract<7:0>(v8161)) & 0x3f))
  t101 = (v8177 ^ v8155)
  t102 = (v8184 * v8144)
  t103 = (v8191 ^ v7185)
  t104 = (v8219 ^ v8215)
  t105 = (v8221 * v8215)
  t106 = (v8232 >> 0x3c)
  t107 = (v8241 >> 0x20)
  t108 = (v8243 >> (zext<64>(extract<7:0>(v8234)) & 0x3f))
  t109 = (v8250 ^ v8228)
  t110 = (v8266 ^ v8264)
  t111 = (v8268 * v8264)
  t112 = (v8279 >> 0x3c)
  t113 = (v8288 >> 0x20)
  t114 = (v8290 >> (zext<64>(extract<7:0>(v8281)) & 0x3f))
  t115 = (v8257 * v8215)
  t116 = (v8297 ^ v8275)
  t117 = (v8308 * v8264)
  t118 = (v8319 + v8202)
  t119 = (v8321 * v7421)
  t120 = (v8344 - v8329)
  t121 = (v8315 ^ v8304)
  t122 = concat(0x7fff001fec, ((v8386 == 1) ? 0x1 : 0x0))
  t123 = (v8396 ^ v8394)
  t124 = (v8398 * v8394)
  t125 = (v8409 >> 0x3c)
  t126 = (v8418 >> 0x20)
  t127 = (v8420 >> (zext<64>(extract<7:0>(v8411)) & 0x3f))
  t128 = (v8427 ^ v8405)
  t129 = (v8434 * v8394)
  t130 = (v8441 ^ v8304)
  t131 = concat(0x0, ((v8460 == 1) ? 0x1 : 0x0))
  t132 = (v8470 ^ v8468)
  t133 = (v8472 * v8468)
  t134 = (v8483 >> 0x3c)
  t135 = (v8492 >> 0x20)
  t136 = (v8494 >> (zext<64>(extract<7:0>(v8485)) & 0x3f))
  t137 = (v8501 ^ v8479)
  t138 = (v8508 * v8468)
  t139 = (v8515 ^ v8304)
  t140 = concat(0x5080db4986c73b, ((v8534 == 1) ? 0x1 : 0x0))
  t141 = (v8544 ^ v8542)
  t142 = (v8546 * v8542)
  t143 = (v8557 >> 0x3c)
  t144 = (v8566 >> 0x20)
  t145 = (v8568 >> (zext<64>(extract<7:0>(v8559)) & 0x3f))
  t146 = (v8575 ^ v8553)
  t147 = (v8582 * v8542)
  t148 = (v8589 ^ v8304)
  t149 = (v8619 - v8611)
  t150 = (v8629 + v8621)
  t151 = zext<?>(v8639)
  t152 = concat(extract<63:8>(v8640), (((v8460 == 1) ? 0x1 : 0x0) & ((v8386 == 1) ? 0x1 : 0x0)))
  t153 = concat(extract<63:8>(v8640), ((((v8460 == 1) ? 0x1 : 0x0) & ((v8386 == 1) ? 0x1 : 0x0)) & ((v8534 == 1) ? 0x1 : 0x0)))
  t154 = zext<?>(v8657)
  t155 = (v8818 - v8722)
  t156 = (v9120 - v8722)
  t157 = (v9145 ^ v9143)
  t158 = (v9147 * v9143)
  t159 = (v9158 >> 0x3c)
  t160 = (v9167 >> 0x20)
  t161 = (v9169 >> (zext<64>(extract<7:0>(v9160)) & 0x3f))
  t162 = (v9183 + v9135)
  t163 = (v9176 ^ v9154)
  t164 = (v9193 * v9143)
  t165 = (v9206 ^ v9204)
  t166 = (v9208 * v9204)
  t167 = (v9219 >> 0x3c)
  t168 = (v9228 >> 0x20)
  t169 = (v9230 >> (zext<64>(extract<7:0>(v9221)) & 0x3f))
  t170 = (v9237 ^ v9215)
  t171 = (v9244 * v9204)
  t172 = (v9251 ^ v9200)
  t173 = (v9262 ^ v9255)
  t174 = (v9273 ^ v9271)
  t175 = (v9275 * v9271)
  t176 = (v9286 >> 0x3c)
  t177 = (v9295 >> 0x20)
  t178 = (v9297 >> (zext<64>(extract<7:0>(v9288)) & 0x3f))
  t179 = (v9304 ^ v9282)
  t180 = (v9311 * v9271)
  t181 = (v9318 ^ v9200)
  t182 = (v9331 ^ v9329)
  t183 = (v9333 * v9329)
  t184 = (v9344 >> 0x3c)
  t185 = (v9353 >> 0x20)
  t186 = (v9355 >> (zext<64>(extract<7:0>(v9346)) & 0x3f))
  t187 = (v9369 ^ v9322)
  t188 = (v9371 | v9264)
  t189 = (v9362 ^ v9340)
  t190 = (v9385 * v9329)
  t191 = (v9392 ^ v9200)
  t192 = (v9403 ^ v9396)
  t193 = (v9448 - v9440)
  t194 = (v9405 | v9378)
  t195 = concat(0x0, ((v9487 == 1) ? 0x1 : 0x0))
  t196 = (v9493 ^ v9491)
  t197 = (v9495 * v9491)
  t198 = (v9506 >> 0x3c)
  t199 = (v9502 >> 0x20)
  t200 = (v9517 >> (zext<64>(extract<7:0>(v9510)) & 0x3f))
  t201 = (v9524 ^ v9508)
  t202 = (v9531 * v9491)
  t203 = (v9538 ^ v9200)
  t204 = (v9560 - v8722)
  t205 = (v9594 + v9586)
  t206 = (v9440 + v7591)
  t207 = (v9620 + v9612)
  t208 = (v9675 - v9677)
  t209 = zext<?>(v9837)
  t210 = (v9845 * v9811)
  t211 = (v9860 - v9854)
  t212 = (v9811 - v9854)
  t213 = (v9944 - v9937)
  t214 = (v9946 + v9954)
  t215 = (v9992 - v9984)
  t216 = (v9994 + v9954)
  t217 = (v10071 * v10073)
  t218 = (v10081 * v10073)
  t219 = (v10268 * v10270)
  t220 = (v10278 * v10276)
  t221 = (v10303 * v10270)
  t222 = (v10309 * v10270)
  t223 = (v10270 & 0xffffffffffffff00)
  t224 = (v10327 | v10320)
  t225 = (v10336 * v10329)
  t226 = (v10338 + v10280)
  t227 = concat(0x455e76f1e04d4d, ((v8534 == 1) ? 0x1 : 0x0))
  t228 = concat(0x455e76f1e04d4d, (((v8534 == 1) ? 0x1 : 0x0) & ((v8460 == 1) ? 0x1 : 0x0)))
  t229 = concat(0x455e76f1e04d4d, ((((v8534 == 1) ? 0x1 : 0x0) & ((v8460 == 1) ? 0x1 : 0x0)) & ((v8386 == 1) ? 0x1 : 0x0)))
  t230 = zext<?>(v10487)
  t231 = (v10645 - v10647)
  t232 = (v10669 - v10661)
  t233 = (v10679 + v10671)
  t234 = (v10693 - v10661)
  t235 = (v10713 + v10711)
  t236 = (v10661 + v7591)
  t237 = (v10739 + v10731)
  t238 = (v10774 * v7421)
  t239 = (v10776 + v10780)
  t240 = (v10796 + v10788)
  t241 = (v10818 + v10810)
  t242 = (v10832 + v10780)
  t243 = (v10876 + v9654)
  t244 = (v10892 + v10884)
  t245 = extract<63:56>(v2059)
  t246 = extract<55:48>(v2059)
  t247 = extract<47:40>(v2059)
  t248 = extract<39:32>(v2059)
  t249 = extract<31:24>(v2059)
  t250 = extract<23:16>(v2059)
  t251 = extract<15:8>(v2059)
  t252 = extract<63:56>(v2050)
  t253 = extract<55:48>(v2050)
  t254 = extract<47:40>(v2050)
  t255 = extract<39:32>(v2050)
  t256 = extract<31:24>(v2050)
  t257 = extract<23:16>(v2050)
  t258 = extract<15:8>(v2050)
  t259 = extract<63:56>(v2056)
  t260 = extract<55:48>(v2056)
  t261 = extract<47:40>(v2056)
  t262 = extract<39:32>(v2056)
  t263 = extract<31:24>(v2056)
  t264 = extract<23:16>(v2056)
  t265 = extract<15:8>(v2056)
  t266 = extract<63:56>(v2048)
  t267 = extract<55:48>(v2048)
  t268 = extract<47:40>(v2048)
  t269 = extract<39:32>(v2048)
  t270 = extract<31:24>(v2048)
  t271 = extract<23:16>(v2048)
  t272 = extract<15:8>(v2048)
  t273 = extract<63:56>(v2049)
  t274 = extract<55:48>(v2049)
  t275 = extract<47:40>(v2049)
  t276 = extract<39:32>(v2049)
  t277 = extract<31:24>(v2049)
  t278 = extract<23:16>(v2049)
  t279 = extract<15:8>(v2049)
  t280 = extract<63:56>(v2055)
  t281 = extract<55:48>(v2055)
  t282 = extract<47:40>(v2055)
  t283 = extract<39:32>(v2055)
  t284 = extract<31:24>(v2055)
  t285 = extract<23:16>(v2055)
  t286 = extract<15:8>(v2055)
  t287 = extract<63:56>(v2054)
  t288 = extract<55:48>(v2054)
  t289 = extract<47:40>(v2054)
  t290 = extract<39:32>(v2054)
  t291 = extract<31:24>(v2054)
  t292 = extract<23:16>(v2054)
  t293 = extract<15:8>(v2054)
  t294 = extract<63:56>(v2051)
  t295 = extract<55:48>(v2051)
  t296 = extract<47:40>(v2051)
  t297 = extract<39:32>(v2051)
  t298 = extract<31:24>(v2051)
  t299 = extract<23:16>(v2051)
  t300 = extract<15:8>(v2051)
  t301 = extract<63:56>(v2247)
  t302 = extract<55:48>(v2247)
  t303 = extract<47:40>(v2247)
  t304 = extract<39:32>(v2247)
  t305 = extract<31:24>(v2247)
  t306 = extract<23:16>(v2247)
  t307 = extract<15:8>(v2247)
  t308 = extract<63:56>(v2058)
  t309 = extract<55:48>(v2058)
  t310 = extract<47:40>(v2058)
  t311 = extract<39:32>(v2058)
  t312 = extract<31:24>(v2058)
  t313 = extract<23:16>(v2058)
  t314 = extract<15:8>(v2058)
  t315 = extract<63:56>(v2053)
  t316 = extract<55:48>(v2053)
  t317 = extract<47:40>(v2053)
  t318 = extract<39:32>(v2053)
  t319 = extract<31:24>(v2053)
  t320 = extract<23:16>(v2053)
  t321 = extract<15:8>(v2053)
  t322 = extract<63:56>(v2057)
  t323 = extract<55:48>(v2057)
  t324 = extract<47:40>(v2057)
  t325 = extract<39:32>(v2057)
  t326 = extract<31:24>(v2057)
  t327 = extract<23:16>(v2057)
  t328 = extract<15:8>(v2057)
  t329 = extract<63:56>(v2981)
  t330 = extract<55:48>(v2981)
  t331 = extract<47:40>(v2981)
  t332 = extract<39:32>(v2981)
  t333 = extract<31:24>(v2981)
  t334 = extract<23:16>(v2981)
  t335 = extract<15:8>(v2981)
  t336 = extract<63:56>(v3519)
  t337 = extract<55:48>(v3519)
  t338 = extract<47:40>(v3519)
  t339 = extract<39:32>(v3519)
  t340 = extract<31:24>(v3519)
  t341 = extract<23:16>(v3519)
  t342 = extract<15:8>(v3519)
  t343 = extract<63:56>(v3547)
  t344 = extract<55:48>(v3547)
  t345 = extract<47:40>(v3547)
  t346 = extract<39:32>(v3547)
  t347 = extract<31:24>(v3547)
  t348 = extract<23:16>(v3547)
  t349 = extract<15:8>(v3547)
  t350 = extract<63:56>(v3560)
  t351 = extract<55:48>(v3560)
  t352 = extract<47:40>(v3560)
  t353 = extract<39:32>(v3560)
  t354 = extract<31:24>(v3560)
  t355 = extract<23:16>(v3560)
  t356 = extract<15:8>(v3560)
  t357 = extract<63:56>(v3586)
  t358 = extract<55:48>(v3586)
  t359 = extract<47:40>(v3586)
  t360 = extract<39:32>(v3586)
  t361 = extract<31:24>(v3586)
  t362 = extract<23:16>(v3586)
  t363 = extract<15:8>(v3586)
  t364 = extract<63:56>(v3599)
  t365 = extract<55:48>(v3599)
  t366 = extract<47:40>(v3599)
  t367 = extract<39:32>(v3599)
  t368 = extract<31:24>(v3599)
  t369 = extract<23:16>(v3599)
  t370 = extract<15:8>(v3599)
  t371 = extract<63:56>(v3612)
  t372 = extract<55:48>(v3612)
  t373 = extract<47:40>(v3612)
  t374 = extract<39:32>(v3612)
  t375 = extract<31:24>(v3612)
  t376 = extract<23:16>(v3612)
  t377 = extract<15:8>(v3612)
  t378 = extract<63:56>(v5849)
  t379 = extract<55:48>(v5849)
  t380 = extract<47:40>(v5849)
  t381 = extract<39:32>(v5849)
  t382 = extract<31:24>(v5849)
  t383 = extract<23:16>(v5849)
  t384 = extract<15:8>(v5849)
  t385 = extract<63:56>(v5949)
  t386 = extract<55:48>(v5949)
  t387 = extract<47:40>(v5949)
  t388 = extract<39:32>(v5949)
  t389 = extract<31:24>(v5949)
  t390 = extract<23:16>(v5949)
  t391 = extract<15:8>(v5949)
  t392 = extract<63:56>(v6187)
  t393 = extract<55:48>(v6187)
  t394 = extract<47:40>(v6187)
  t395 = extract<39:32>(v6187)
  t396 = extract<31:24>(v6187)
  t397 = extract<23:16>(v6187)
  t398 = extract<15:8>(v6187)
  t399 = extract<63:56>(v6206)
  t400 = extract<55:48>(v6206)
  t401 = extract<47:40>(v6206)
  t402 = extract<39:32>(v6206)
  t403 = extract<31:24>(v6206)
  t404 = extract<23:16>(v6206)
  t405 = extract<15:8>(v6206)
  t406 = extract<63:56>(v6336)
  t407 = extract<55:48>(v6336)
  t408 = extract<47:40>(v6336)
  t409 = extract<39:32>(v6336)
  t410 = extract<31:24>(v6336)
  t411 = extract<23:16>(v6336)
  t412 = extract<15:8>(v6336)
  t413 = extract<63:56>(v6369)
  t414 = extract<55:48>(v6369)
  t415 = extract<47:40>(v6369)
  t416 = extract<39:32>(v6369)
  t417 = extract<31:24>(v6369)
  t418 = extract<23:16>(v6369)
  t419 = extract<15:8>(v6369)
  t420 = (extract<31:0>(v6390) * 0xb538d833)
  t421 = extract<63:56>(v6503)
  t422 = extract<55:48>(v6503)
  t423 = extract<47:40>(v6503)
  t424 = extract<39:32>(v6503)
  t425 = extract<31:24>(v6503)
  t426 = extract<23:16>(v6503)
  t427 = extract<15:8>(v6503)
  t428 = extract<63:56>(v6600)
  t429 = extract<55:48>(v6600)
  t430 = extract<47:40>(v6600)
  t431 = extract<39:32>(v6600)
  t432 = extract<31:24>(v6600)
  t433 = extract<23:16>(v6600)
  t434 = extract<15:8>(v6600)
  t435 = extract<63:56>(v6905)
  t436 = extract<55:48>(v6905)
  t437 = extract<47:40>(v6905)
  t438 = extract<39:32>(v6905)
  t439 = extract<31:24>(v6905)
  t440 = extract<23:16>(v6905)
  t441 = extract<15:8>(v6905)
  t442 = extract<63:56>(v7136)
  t443 = extract<55:48>(v7136)
  t444 = extract<47:40>(v7136)
  t445 = extract<39:32>(v7136)
  t446 = extract<31:24>(v7136)
  t447 = extract<23:16>(v7136)
  t448 = extract<15:8>(v7136)
  t449 = (v7399 - v7406)
  t450 = (extract<31:0>(v7418) & extract<31:0>(v7348))
  t451 = extract<63:56>(v7421)
  t452 = extract<55:48>(v7421)
  t453 = extract<47:40>(v7421)
  t454 = extract<39:32>(v7421)
  t455 = extract<31:24>(v7420)
  t456 = extract<23:16>(v7420)
  t457 = extract<15:8>(v7420)
  t458 = extract<63:56>(v7477)
  t459 = extract<55:48>(v7477)
  t460 = extract<47:40>(v7477)
  t461 = extract<39:32>(v7477)
  t462 = extract<31:24>(v7477)
  t463 = extract<23:16>(v7477)
  t464 = extract<15:8>(v7477)
  t465 = extract<63:56>(v7495)
  t466 = extract<55:48>(v7495)
  t467 = extract<47:40>(v7495)
  t468 = extract<39:32>(v7495)
  t469 = extract<31:24>(v7495)
  t470 = extract<23:16>(v7495)
  t471 = extract<15:8>(v7495)
  t472 = extract<63:56>(v7514)
  t473 = extract<55:48>(v7514)
  t474 = extract<47:40>(v7514)
  t475 = extract<39:32>(v7514)
  t476 = extract<31:24>(v7514)
  t477 = extract<23:16>(v7514)
  t478 = extract<15:8>(v7514)
  t479 = extract<63:56>(v7539)
  t480 = extract<55:48>(v7539)
  t481 = extract<47:40>(v7539)
  t482 = extract<39:32>(v7539)
  t483 = extract<31:24>(v7539)
  t484 = extract<23:16>(v7539)
  t485 = extract<15:8>(v7539)
  t486 = extract<63:56>(v7604)
  t487 = extract<55:48>(v7604)
  t488 = extract<47:40>(v7604)
  t489 = extract<39:32>(v7604)
  t490 = extract<31:24>(v7604)
  t491 = extract<23:16>(v7604)
  t492 = extract<15:8>(v7604)
  t493 = extract<63:56>(v7617)
  t494 = extract<55:48>(v7617)
  t495 = extract<47:40>(v7617)
  t496 = extract<39:32>(v7617)
  t497 = extract<31:24>(v7617)
  t498 = extract<23:16>(v7617)
  t499 = extract<15:8>(v7617)
  t500 = extract<63:56>(v7630)
  t501 = extract<55:48>(v7630)
  t502 = extract<47:40>(v7630)
  t503 = extract<39:32>(v7630)
  t504 = extract<31:24>(v7630)
  t505 = extract<23:16>(v7630)
  t506 = extract<15:8>(v7630)
  t507 = extract<63:56>(v7645)
  t508 = extract<55:48>(v7645)
  t509 = extract<47:40>(v7645)
  t510 = extract<39:32>(v7645)
  t511 = extract<31:24>(v7645)
  t512 = extract<23:16>(v7645)
  t513 = extract<15:8>(v7645)
  t514 = extract<63:56>(v7658)
  t515 = extract<55:48>(v7658)
  t516 = extract<47:40>(v7658)
  t517 = extract<39:32>(v7658)
  t518 = extract<31:24>(v7658)
  t519 = extract<23:16>(v7658)
  t520 = extract<15:8>(v7658)
  t521 = extract<63:56>(v7643)
  t522 = extract<55:48>(v7643)
  t523 = extract<47:40>(v7643)
  t524 = extract<39:32>(v7643)
  t525 = extract<31:24>(v7643)
  t526 = extract<23:16>(v7643)
  t527 = extract<15:8>(v7643)
  t528 = (v7819 - 0x18)
  t529 = (extract<31:0>(v7857) + zext<?>(v7866))
  t530 = extract<63:56>(v8195)
  t531 = extract<55:48>(v8195)
  t532 = extract<47:40>(v8195)
  t533 = extract<39:32>(v8195)
  t534 = extract<31:24>(v8195)
  t535 = extract<23:16>(v8195)
  t536 = extract<15:8>(v8195)
  t537 = (v8371 - v8378)
  t538 = ((v8386 == 1) ? 0x1 : 0x0)
  t539 = (v8445 - v8452)
  t540 = ((v8460 == 1) ? 0x1 : 0x0)
  t541 = (v8519 - v8526)
  t542 = ((v8534 == 1) ? 0x1 : 0x0)
  t543 = extract<63:56>(v8593)
  t544 = extract<55:48>(v8593)
  t545 = extract<47:40>(v8593)
  t546 = extract<39:32>(v8593)
  t547 = extract<31:24>(v8593)
  t548 = extract<23:16>(v8593)
  t549 = extract<15:8>(v8593)
  t550 = extract<31:0>(v8462)
  t551 = ((((v8460 == 1) ? 0x1 : 0x0) & ((v8386 == 1) ? 0x1 : 0x0)) & ((v8534 == 1) ? 0x1 : 0x0))
  t552 = zext<?>(v8656)
  t553 = extract<63:56>(v9542)
  t554 = extract<55:48>(v9542)
  t555 = extract<47:40>(v9542)
  t556 = extract<39:32>(v9542)
  t557 = extract<31:24>(v9542)
  t558 = extract<23:16>(v9542)
  t559 = extract<15:8>(v9542)
  t560 = extract<63:56>(v9654)
  t561 = extract<55:48>(v9654)
  t562 = extract<47:40>(v9654)
  t563 = extract<39:32>(v9654)
  t564 = extract<31:24>(v9654)
  t565 = extract<23:16>(v9654)
  t566 = extract<15:8>(v9654)
  t567 = extract<63:56>(v9662)
  t568 = extract<55:48>(v9662)
  t569 = extract<47:40>(v9662)
  t570 = extract<39:32>(v9662)
  t571 = extract<31:24>(v9662)
  t572 = extract<23:16>(v9662)
  t573 = extract<15:8>(v9662)
  t574 = (v7420 & 0x1)
  t575 = extract<63:56>(v9916)
  t576 = extract<55:48>(v9916)
  t577 = extract<47:40>(v9916)
  t578 = extract<39:32>(v9916)
  t579 = extract<31:24>(v9916)
  t580 = extract<23:16>(v9916)
  t581 = extract<15:8>(v9916)
  t582 = extract<63:56>(v10096)
  t583 = extract<55:48>(v10096)
  t584 = extract<47:40>(v10096)
  t585 = extract<39:32>(v10096)
  t586 = extract<31:24>(v10096)
  t587 = extract<23:16>(v10096)
  t588 = extract<15:8>(v10096)
  t589 = extract<63:56>(v10191)
  t590 = extract<55:48>(v10191)
  t591 = extract<47:40>(v10191)
  t592 = extract<39:32>(v10191)
  t593 = extract<31:24>(v10191)
  t594 = extract<23:16>(v10191)
  t595 = extract<15:8>(v10191)
  t596 = extract<63:56>(v10411)
  t597 = extract<55:48>(v10411)
  t598 = extract<47:40>(v10411)
  t599 = extract<39:32>(v10411)
  t600 = extract<31:24>(v10411)
  t601 = extract<23:16>(v10411)
  t602 = extract<15:8>(v10411)
  t603 = ((((v8534 == 1) ? 0x1 : 0x0) & ((v8460 == 1) ? 0x1 : 0x0)) & ((v8386 == 1) ? 0x1 : 0x0))
  t604 = zext<?>(v10486)
  t605 = extract<63:56>(v10755)
  t606 = extract<55:48>(v10755)
  t607 = extract<47:40>(v10755)
  t608 = extract<39:32>(v10755)
  t609 = extract<31:24>(v10755)
  t610 = extract<23:16>(v10755)
  t611 = extract<15:8>(v10755)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1808f2c69: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1812a1f1d: mov rbp, rsp
    rbp = v2770;

    // 0x1812a1f27: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1812a1f2f: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1812a1f48: mov rbx, rcx
    rbx = v2805;

    // 0x1812a1f52: mov rcx, rax
    rcx = v2792;

    // 0x1812a1fc0: imul rcx, rdx
    rcx = v2927;

    // 0x1812a1fd1: setb r9b
    r9 = t1;

    // 0x1812a1fe9: mov rax, r10
    rax = v2968;

    // 0x1812a1ff9: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x1812a2008: add rdi, rsi
    rdi = t2;

    // 0x1812a200b: add r10, rdi
    r10 = t3;

    // 0x1812a200e: sub r10, r8
    r10 = t4;

    // 0x1812a2011: sub r10, rcx
    r10 = t5;

    // 0x1812a201e: add r11, r10
    r11 = t6;

    // 0x1812a202b: imul r11, rax
    r11 = v3028;

    // 0x1812a202f: add r8, r11
    r8 = t7;

    // 0x1812a2069: imul r11, rax
    r11 = v3103;

    // 0x1812a2070: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1812a2082: mov r14, rdx
    r14 = v3133;

    // 0x1812a2085: xor r14, rbx
    r14 = v3135;

    // 0x1812a208c: mov rcx, r14
    rcx = v3146;

    // 0x1812a2093: mov r11, r14
    r11 = v3146;

    // 0x1812a20ae: mov r12, rdx
    r12 = v3133;

    // 0x1812a20b1: xor r12, r15
    r12 = v3175;

    // 0x1812a20b8: mov rcx, r12
    rcx = v3197;

    // 0x1812a20bf: mov rax, r12
    rax = v3197;

    // 0x1812a20f1: mov r14, rdx
    r14 = v3133;

    // 0x1812a20f8: xor r14, r11
    r14 = v3264;

    // 0x1812a20ff: mov rcx, r14
    rcx = v3286;

    // 0x1812a2106: mov r15, r14
    r15 = v3286;

    // 0x1812a211a: mov r12, rax
    r12 = v3244;

    // 0x1812a214c: xor rdx, r11
    rdx = v3379;

    // 0x1812a2153: mov rcx, rdx
    rcx = v3388;

    // 0x1812a215a: mov r15, rdx
    r15 = v3388;

    // 0x1812a216b: mov r14, qword ptr [rbp - 0x10]
    r14 = v2970;

    // 0x1812a2196: or r9b, al
    r9 = t8;

    // 0x1812a21a0: or rcx, r11
    rcx = v3460;

    // 0x1812a21bb: add r11, r9
    r11 = v3507;

    // 0x1812a21be: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2673;

    // 0x1812a21c5: imul r11, qword ptr [rcx + 0xb8]
    r11 = t9;

    // 0x1812a21d4: mov rax, qword ptr [rcx]
    rax = v2710;

    // 0x1812a21db: mov rax, qword ptr [rcx + 8]
    rax = v2059;

    // 0x1812a21e3: mov rax, qword ptr [rcx + 0x38]
    rax = v2050;

    // 0x1812a21eb: mov r9, qword ptr [rcx + 0x50]
    r9 = v2234;

    // 0x1812a21f6: mov r9, qword ptr [rcx + 0x78]
    r9 = v2048;

    // 0x1812a2201: mov r9, qword ptr [rcx + 0xf0]
    r9 = v2247;

    // 0x1812a220f: mov r9, qword ptr [rcx + 0x178]
    r9 = v2057;

    // 0x1812a2238: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2898;

    // 0x1812a223c: mov r8, rdx
    r8 = v3647;

    // 0x1812a224f: mov r15, qword ptr [rbp - 0x20]
    r15 = v2875;

    // 0x1812a2253: imul r9, r15
    r9 = v3661;

    // 0x1812a2257: mov r12, qword ptr [rbp - 0x98]
    r12 = v2805;

    // 0x1812a2286: mov rcx, rdx
    rcx = v3647;

    // 0x1812a2299: imul r8, r15
    r8 = v3729;

    // 0x1812a22b0: mov r9, rdx
    r9 = v3647;

    // 0x1812a22c3: mov r9, r8
    r9 = v3778;

    // 0x1812a22c6: imul r9, r15
    r9 = v3786;

    // 0x1812a2311: add r11, rdi
    r11 = t10;

    // 0x1812a2314: sub r11, rcx
    r11 = t11;

    // 0x1812a2317: sub r11, r9
    r11 = t12;

    // 0x1812a2324: add rbx, r11
    rbx = t13;

    // 0x1812a2330: imul rbx, r10
    rbx = v3875;

    // 0x1812a2334: sub r8, rbx
    r8 = t14;

    // 0x1812a2337: add rcx, rbx
    rcx = t15;

    // 0x1812a233a: imul r8, r14
    r8 = v3911;

    // 0x1812a233e: add rcx, r8
    rcx = t16;

    // 0x1812a236d: add r9, rdi
    r9 = t17;

    // 0x1812a2370: sub r9, r8
    r9 = t18;

    // 0x1812a237d: add rcx, r9
    rcx = t19;

    // 0x1812a2380: imul rcx, r15
    rcx = v3990;

    // 0x1812a2384: add rcx, r8
    rcx = t20;

    // 0x1812a23a1: sub rdi, rcx
    rdi = t21;

    // 0x1812a23a4: add r8, rdi
    r8 = t22;

    // 0x1812a23a7: imul r8, r10
    r8 = v4037;

    // 0x1812a23cb: sub rdx, rcx
    rdx = t23;

    // 0x1812a23ce: sub rdx, r8
    rdx = t24;

    // 0x1812a23db: add rdi, rdx
    rdi = t25;

    // 0x1812a23de: add rcx, r12
    rcx = t26;

    // 0x1812a23e1: add rcx, r8
    rcx = t27;

    // 0x1812a23e4: imul rdi, r14
    rdi = v4102;

    // 0x1812a23e8: add rcx, rdi
    rcx = t28;

    // 0x1812a2400: add rcx, rsi
    rcx = v4068;

    // 0x1812a2403: imul rcx, r15
    rcx = v4153;

    // 0x1812a2407: add rsi, rax
    rsi = v4068;

    // 0x1812a241a: sub r9, rsi
    r9 = v4181;

    // 0x1812a241d: add r11, rsi
    r11 = v4197;

    // 0x1812a2420: imul r9, r14
    r9 = v4209;

    // 0x1812a2431: mov rax, qword ptr [rbp - 0x88]
    rax = v3695;

    // 0x1812a2438: mov r8, rax
    r8 = v4239;

    // 0x1812a243b: xor r8, rdx
    r8 = v4237;

    // 0x1812a2442: mov rcx, r8
    rcx = v4250;

    // 0x1812a2449: mov rdi, r8
    rdi = v4250;

    // 0x1812a245d: mov rbx, rax
    rbx = v4239;

    // 0x1812a2460: mov r14, rax
    r14 = v4239;

    // 0x1812a2463: xor rbx, r9
    rbx = v4279;

    // 0x1812a246a: mov rcx, rbx
    rcx = v4292;

    // 0x1812a2471: mov rax, rbx
    rax = v4292;

    // 0x1812a24a3: mov r8, r14
    r8 = v4283;

    // 0x1812a24a6: xor r8, rdi
    r8 = v4360;

    // 0x1812a24ad: mov rcx, r8
    rcx = v4371;

    // 0x1812a24b4: mov r9, r8
    r9 = v4371;

    // 0x1812a24df: mov r9, r14
    r9 = v4283;

    // 0x1812a24e2: xor r9, r8
    r9 = v4427;

    // 0x1812a24e9: mov rcx, r9
    rcx = v4438;

    // 0x1812a24f0: mov rbx, r9
    rbx = v4438;

    // 0x1812a2523: mov r8, r14
    r8 = v4283;

    // 0x1812a2526: xor r8, rdi
    r8 = v4510;

    // 0x1812a252d: mov rcx, r8
    rcx = v4521;

    // 0x1812a2534: mov r9, r8
    r9 = v4521;

    // 0x1812a256b: mov r14, qword ptr [rbp - 0x40]
    r14 = v3133;

    // 0x1812a256f: mov rdx, r14
    rdx = v4600;

    // 0x1812a2572: xor rdx, rax
    rdx = v4598;

    // 0x1812a2579: mov rcx, rdx
    rcx = v4611;

    // 0x1812a2580: mov r8, rdx
    r8 = v4611;

    // 0x1812a2597: mov rbx, r14
    rbx = v4600;

    // 0x1812a259a: xor rbx, r9
    rbx = v4647;

    // 0x1812a25a1: mov rcx, rbx
    rcx = v4658;

    // 0x1812a25a8: mov rdx, rbx
    rdx = v4658;

    // 0x1812a25ca: mov r9, r14
    r9 = v4600;

    // 0x1812a25cd: mov rsi, r14
    rsi = v4600;

    // 0x1812a25d0: xor r9, rax
    r9 = v4709;

    // 0x1812a25d7: mov rcx, r9
    rcx = v4722;

    // 0x1812a25de: mov rbx, r9
    rbx = v4722;

    // 0x1812a2624: sub r14, rdi
    r14 = v4818;

    // 0x1812a262e: imul r14, r8
    r14 = v4828;

    // 0x1812a2642: mov r9, rsi
    r9 = v4713;

    // 0x1812a2645: xor r9, r8
    r9 = v4849;

    // 0x1812a264c: mov rcx, r9
    rcx = v4860;

    // 0x1812a2653: mov rbx, r9
    rbx = v4860;

    // 0x1812a268a: mov rbx, rcx
    rbx = v4935;

    // 0x1812a269b: mov r9, rsi
    r9 = v4713;

    // 0x1812a269e: xor r9, r8
    r9 = v4941;

    // 0x1812a26a5: mov rcx, r9
    rcx = v4952;

    // 0x1812a26ac: mov rsi, r9
    rsi = v4952;

    // 0x1812a26c6: mov rax, qword ptr [rbp - 0x48]
    rax = v3534;

    // 0x1812a26ca: add rax, rdi
    rax = v5017;

    // 0x1812a26d1: add rdi, r14
    rdi = v4836;

    // 0x1812a26e1: mov r8, r11
    r8 = v4933;

    // 0x1812a26e4: xor r8, rdx
    r8 = v5054;

    // 0x1812a26eb: mov rcx, r8
    rcx = v5065;

    // 0x1812a26f2: mov rax, r8
    rax = v5065;

    // 0x1812a271a: mov r8, r11
    r8 = v4933;

    // 0x1812a271d: mov rsi, r11
    rsi = v4933;

    // 0x1812a2720: xor rsi, rdx
    rsi = v5115;

    // 0x1812a2727: mov rcx, rsi
    rcx = v5128;

    // 0x1812a272e: mov r11, rsi
    r11 = v5128;

    // 0x1812a2759: mov rdx, r8
    rdx = v5117;

    // 0x1812a275c: xor rdx, rax
    rdx = v5184;

    // 0x1812a2763: mov rcx, rdx
    rcx = v5195;

    // 0x1812a276a: mov rsi, rdx
    rsi = v5195;

    // 0x1812a279c: add rdi, r9
    rdi = v5038;

    // 0x1812a27b3: imul rbx, rax
    rbx = v5285;

    // 0x1812a27b7: mov rax, r15
    rax = v5177;

    // 0x1812a27cb: mov rdx, r8
    rdx = v5117;

    // 0x1812a27d2: xor rdx, rax
    rdx = v5321;

    // 0x1812a27d9: mov rcx, rdx
    rcx = v5343;

    // 0x1812a27e0: mov rsi, rdx
    rsi = v5343;

    // 0x1812a2809: mov rsi, rax
    rsi = v5413;

    // 0x1812a2816: xor r8, rax
    r8 = v5417;

    // 0x1812a281d: mov rcx, r8
    rcx = v5426;

    // 0x1812a2824: mov r10, r8
    r10 = v5426;

    // 0x1812a2842: mov rcx, r10
    rcx = v5486;

    // 0x1812a285c: lea r13, [rbx + rax]
    r13 = v5306;

    // 0x1812a287a: mov r11, qword ptr [rbp - 0x40]
    r11 = v3133;

    // 0x1812a287e: xor r11, rsi
    r11 = v5545;

    // 0x1812a2885: mov rcx, r11
    rcx = v5556;

    // 0x1812a288c: mov r8, r11
    r8 = v5556;

    // 0x1812a28a8: mov rcx, r8
    rcx = v5596;

    // 0x1812a28b1: sub rcx, rax
    rcx = v5624;

    // 0x1812a28b4: mov rax, qword ptr [rbp - 0x10]
    rax = v2970;

    // 0x1812a28bf: imul rdx, r11
    rdx = v5537;

    // 0x1812a28db: add r14, r9
    r14 = v5684;

    // 0x1812a28f1: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3460;

    // 0x1812a28f9: add rdx, rax
    rdx = v5718;

    // 0x1812a28fc: mov r8, rdx
    r8 = v5732;

    // 0x1812a2909: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3941;

    // 0x1812a290d: mov rax, qword ptr [rbp - 0x30]
    rax = v3547;

    // 0x1812a2911: sub rax, rdi
    rax = v5762;

    // 0x1812a2914: mov r13, qword ptr [rbp - 0x50]
    r13 = v4981;

    // 0x1812a2918: mov r15, r13
    r15 = v5772;

    // 0x1812a291b: or r15, qword ptr [rbp - 0x28]
    r15 = v4800;

    // 0x1812a291f: mov rdx, r15
    rdx = v5776;

    // 0x1812a292a: or r11, rcx
    r11 = v5649;

    // 0x1812a292d: mov rcx, rdx
    rcx = v5785;

    // 0x1812a2930: or rcx, r11
    rcx = v5810;

    // 0x1812a2933: or rcx, qword ptr [rbp - 0x60]
    rcx = v5812;

    // 0x1812a293b: imul rax, rcx
    rax = v5764;

    // 0x1812a293f: add rax, rdi
    rax = v5837;

    // 0x1812a2942: mov rdx, rax
    rdx = v5841;

    // 0x1812a2945: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4140;

    // 0x1812a294c: mov r9, qword ptr [rbp - 0x38]
    r9 = v3560;

    // 0x1812a2950: sub r9, rdi
    r9 = v5853;

    // 0x1812a2965: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2673;

    // 0x1812a2973: mov r8, rcx
    r8 = v5883;

    // 0x1812a2976: setne dl
    rdx = t29;

    // 0x1812a2979: or dl, bl
    rdx = t29;

    // 0x1812a297b: and dl, al
    rdx = t30;

    // 0x1812a2980: or rax, r11
    rax = v5803;

    // 0x1812a298a: imul rax, r9
    rax = v5855;

    // 0x1812a298e: add rax, rdi
    rax = v5945;

    // 0x1812a2995: mov rax, qword ptr [rbp - 0x48]
    rax = v3534;

    // 0x1812a2999: sub rax, qword ptr [rbp - 0x58]
    rax = v5968;

    // 0x1812a29bb: imul r9, r15
    r9 = v6007;

    // 0x1812a29c9: imul r15, rax
    r15 = v6013;

    // 0x1812a29cd: mov r10, qword ptr [rbp - 0x60]
    r10 = v5457;

    // 0x1812a29d1: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5785;

    // 0x1812a29d5: or rdx, r10
    rdx = v6021;

    // 0x1812a29ed: mov rax, qword ptr [rbp - 0x70]
    rax = v5293;

    // 0x1812a29f1: imul r12, rax
    r12 = v6047;

    // 0x1812a2a09: or r10, rax
    r10 = v6055;

    // 0x1812a2a11: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3586;

    // 0x1812a2a18: sub rcx, rdi
    rcx = v6099;

    // 0x1812a2a21: or rsi, r13
    rsi = v5772;

    // 0x1812a2a28: mov rax, qword ptr [rbp - 0x78]
    rax = v3941;

    // 0x1812a2a2c: sub rax, rdi
    rax = v6129;

    // 0x1812a2a2f: sub rax, rsi
    rax = v6131;

    // 0x1812a2a32: sub rcx, rsi
    rcx = v6101;

    // 0x1812a2a35: add rsi, rdi
    rsi = v5851;

    // 0x1812a2a3c: add rsi, rax
    rsi = v6163;

    // 0x1812a2a3f: sub rcx, rax
    rcx = v6147;

    // 0x1812a2a42: imul rcx, r11
    rcx = v6175;

    // 0x1812a2a46: add rcx, rsi
    rcx = v6183;

    // 0x1812a2a4d: mov rax, qword ptr [rbp - 0xd8]
    rax = v3519;

    // 0x1812a2a5b: mov rax, qword ptr [rbp - 0x100]
    rax = v2792;

    // 0x1812a2a62: imul rdx, rax
    rdx = v6219;

    // 0x1812a2a66: mov r11, rdx
    r11 = v6221;

    // 0x1812a2aa4: imul r13, qword ptr [rbp - 0x18]
    r13 = v6257;

    // 0x1812a2aaf: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3460;

    // 0x1812a2ab7: add rax, r11
    rax = v6277;

    // 0x1812a2ac1: mov rax, qword ptr [rbp - 0xe0]
    rax = v3599;

    // 0x1812a2ac8: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3695;

    // 0x1812a2acf: sub rax, rcx
    rax = v6318;

    // 0x1812a2ad2: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5819;

    // 0x1812a2ad6: imul rax, rsi
    rax = v6322;

    // 0x1812a2ada: add rax, rcx
    rax = v6332;

    // 0x1812a2ae4: mov rax, qword ptr [rbp - 0xf8]
    rax = v2981;

    // 0x1812a2aeb: sub rax, rdi
    rax = v6355;

    // 0x1812a2aee: imul rax, rsi
    rax = v6357;

    // 0x1812a2af2: add rax, rdi
    rax = v6365;

    // 0x1812a2afc: mov r11, r8
    r11 = v5907;

    // 0x1812a2aff: mov r13, qword ptr [rbp - 0xe8]
    r13 = v3612;

    // 0x1812a2b06: imul ecx, r13d, 0xb538d833
    rcx = t31;

    // 0x1812a2b0d: mov r8, qword ptr [rbp - 0x58]
    r8 = v5117;

    // 0x1812a2b11: mov rsi, r8
    rsi = v6397;

    // 0x1812a2b14: sub rsi, rcx
    rsi = t32;

    // 0x1812a2b17: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4800;

    // 0x1812a2b1b: imul rdi, rsi
    rdi = v6401;

    // 0x1812a2b1f: mov rax, qword ptr [rbp - 0x40]
    rax = v3133;

    // 0x1812a2b23: sub rax, rcx
    rax = t32;

    // 0x1812a2b26: add rcx, rdi
    rcx = t33;

    // 0x1812a2b29: sub rax, rdi
    rax = t34;

    // 0x1812a2b2c: sub rsi, rdi
    rsi = t35;

    // 0x1812a2b2f: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4981;

    // 0x1812a2b37: sub rsi, rdi
    rsi = v6441;

    // 0x1812a2b3a: imul rsi, r10
    rsi = v6455;

    // 0x1812a2b3e: add rcx, rdi
    rcx = v6425;

    // 0x1812a2b41: sub rax, rdi
    rax = v6433;

    // 0x1812a2b44: add rcx, rsi
    rcx = t36;

    // 0x1812a2b47: sub rax, rsi
    rax = t37;

    // 0x1812a2b4a: imul rax, qword ptr [rbp - 0xa0]
    rax = v6491;

    // 0x1812a2b52: add rax, rcx
    rax = t38;

    // 0x1812a2b66: mov rsi, r13
    rsi = v6390;

    // 0x1812a2b69: imul rcx, r13
    rcx = t39;

    // 0x1812a2b6d: mov rax, qword ptr [rbp - 0xd0]
    rax = v3827;

    // 0x1812a2b74: sub rsi, rax
    rsi = v6524;

    // 0x1812a2b77: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6023;

    // 0x1812a2b7b: imul rdi, rsi
    rdi = v6532;

    // 0x1812a2b7f: sub rcx, rax
    rcx = v6526;

    // 0x1812a2b82: lea r10, [rdi + rax]
    r10 = v6542;

    // 0x1812a2b86: sub rcx, rdi
    rcx = t40;

    // 0x1812a2b89: sub rsi, rdi
    rsi = t41;

    // 0x1812a2b8c: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5649;

    // 0x1812a2b90: imul rcx, rdi
    rcx = v6556;

    // 0x1812a2b94: add r10, rcx
    r10 = t42;

    // 0x1812a2b97: sub rsi, rcx
    rsi = t43;

    // 0x1812a2b9a: mov rax, rdx
    rax = v6293;

    // 0x1812a2ba1: add rsi, r10
    rsi = v6578;

    // 0x1812a2bab: add r8, rbx
    r8 = v6041;

    // 0x1812a2bae: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5970;

    // 0x1812a2bb2: sub rdx, rbx
    rdx = v6627;

    // 0x1812a2bc2: imul rcx, rdi
    rcx = v6639;

    // 0x1812a2bc6: add rcx, r8
    rcx = v6647;

    // 0x1812a2bda: add rsi, rcx
    rsi = v6651;

    // 0x1812a2bf2: mov r8, qword ptr [rbp - 0x48]
    r8 = v3534;

    // 0x1812a2c1e: add r8, rsi
    r8 = v6731;

    // 0x1812a2c32: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3573;

    // 0x1812a2c47: sub r15, r14
    r15 = v6061;

    // 0x1812a2c57: imul rcx, rdi
    rcx = v6803;

    // 0x1812a2c75: add r9, r14
    r9 = v6845;

    // 0x1812a2c7b: add r9, rsi
    r9 = v6861;

    // 0x1812a2c92: mov r12, r11
    r12 = v6388;

    // 0x1812a2c9c: pop rbp
    rbp = v2057;

    // 0x1816f22ed: mov rbp, rsp
    rbp = v6910;

    // 0x1816f22f7: mov rax, qword ptr [r12 + 0xc0]
    rax = v6299;

    // 0x1816f2322: mov rax, r14
    rax = v6947;

    // 0x1816f2343: mov r9, qword ptr [r12 + 0x198]
    r9 = v6673;

    // 0x1816f239d: mov r15, rcx
    r15 = v7115;

    // 0x1816f23a7: mov r13, qword ptr [r12 + 0x80]
    r13 = v2049;

    // 0x1816f23b9: mov r10, r13
    r10 = v7136;

    // 0x1816f23bc: xor r10, r8
    r10 = t44;

    // 0x1816f23bf: imul r10, r8
    r10 = t45;

    // 0x1816f23c3: mov rcx, r10
    rcx = v7149;

    // 0x1816f23c6: shr rcx, 0x3c
    rcx = t46;

    // 0x1816f23ca: mov rsi, r10
    rsi = v7149;

    // 0x1816f23cd: shr rsi, 0x20
    rsi = t47;

    // 0x1816f23d1: shr rsi, cl
    rsi = t48;

    // 0x1816f23d4: xor rsi, r10
    rsi = t49;

    // 0x1816f23d7: imul rsi, r8
    rsi = t50;

    // 0x1816f23e5: mov r10, r13
    r10 = v7136;

    // 0x1816f23e8: xor r10, r8
    r10 = t51;

    // 0x1816f23eb: imul r10, r8
    r10 = t52;

    // 0x1816f23ef: mov rcx, r10
    rcx = v7200;

    // 0x1816f23f2: shr rcx, 0x3c
    rcx = t53;

    // 0x1816f23f6: mov r11, r10
    r11 = v7200;

    // 0x1816f23f9: shr r11, 0x20
    r11 = t54;

    // 0x1816f23fd: shr r11, cl
    r11 = t55;

    // 0x1816f2400: xor r11, r10
    r11 = t56;

    // 0x1816f2403: imul r11, r8
    r11 = t57;

    // 0x1816f2407: xor r11, rsi
    r11 = t58;

    // 0x1816f2414: xor r8, r11
    r8 = t59;

    // 0x1816f2421: mov r11, r13
    r11 = v7136;

    // 0x1816f2428: xor r11, r10
    r11 = t60;

    // 0x1816f242b: imul r11, r10
    r11 = t61;

    // 0x1816f242f: mov rcx, r11
    rcx = v7278;

    // 0x1816f2432: shr rcx, 0x3c
    rcx = t62;

    // 0x1816f2436: mov rbx, r11
    rbx = v7278;

    // 0x1816f2439: shr rbx, 0x20
    rbx = t63;

    // 0x1816f243d: shr rbx, cl
    rbx = t64;

    // 0x1816f2440: xor rbx, r11
    rbx = t65;

    // 0x1816f2443: imul rbx, r10
    rbx = t66;

    // 0x1816f2447: xor rbx, rsi
    rbx = t67;

    // 0x1816f2454: xor rcx, rbx
    rcx = t68;

    // 0x1816f2459: or rcx, r8
    rcx = t69;

    // 0x1816f245c: sete bl
    rbx = t70;

    // 0x1816f2469: xor r13, r8
    r13 = t71;

    // 0x1816f246c: imul r13, r8
    r13 = t72;

    // 0x1816f2470: mov rcx, r13
    rcx = v7359;

    // 0x1816f2473: shr rcx, 0x3c
    rcx = t73;

    // 0x1816f2477: mov r11, r13
    r11 = v7359;

    // 0x1816f247a: shr r11, 0x20
    r11 = t74;

    // 0x1816f247e: shr r11, cl
    r11 = t75;

    // 0x1816f2481: xor r11, r13
    r11 = t76;

    // 0x1816f2484: imul r11, r8
    r11 = t77;

    // 0x1816f2488: xor r11, rsi
    r11 = t78;

    // 0x1816f249d: sete cl
    rcx = t79;

    // 0x1816f24a0: and ecx, ebx
    rcx = t80;

    // 0x1816f24a2: mov r8, rcx
    r8 = v7421;

    // 0x1816f24b6: mov r13, r9
    r13 = v7021;

    // 0x1816f24d7: xor r10, qword ptr [r12 + 0xf0]
    r10 = t81;

    // 0x1816f24e6: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v6206;

    // 0x1816f24ff: imul rcx, r10
    rcx = t82;

    // 0x1816f2503: add rcx, qword ptr [r12 + 0xc8]
    rcx = t83;

    // 0x1816f251c: imul rcx, r8
    rcx = t84;

    // 0x1816f2520: add rcx, qword ptr [r12 + 0x50]
    rcx = t85;

    // 0x1816f2530: mov rbx, qword ptr [rbp - 0x80]
    rbx = v6947;

    // 0x1816f2550: mov r11, qword ptr [r12]
    r11 = v5740;

    // 0x1816f255b: mov rdx, qword ptr [r12 + 8]
    rdx = v5849;

    // 0x1816f2564: mov rdx, qword ptr [r12 + 0x38]
    rdx = v5949;

    // 0x1816f256d: mov rdx, qword ptr [r12 + 0x78]
    rdx = v6187;

    // 0x1816f2579: mov r9, qword ptr [r12 + 0x120]
    r9 = v6369;

    // 0x1816f2581: mov rdx, qword ptr [r12 + 0x170]
    rdx = v6503;

    // 0x1816f2590: mov rdx, qword ptr [r12 + 0x178]
    rdx = v6600;

    // 0x1816f25d0: mov rcx, rax
    rcx = v7730;

    // 0x1816f25d6: mov r15, qword ptr [rbp - 0x70]
    r15 = v7040;

    // 0x1816f25fe: lea rcx, [r9 + 0x18]
    rcx = t86;

    // 0x1816f2602: and rcx, r10
    rcx = t87;

    // 0x1816f2605: mov r10, rax
    r10 = v7730;

    // 0x1816f2608: mov rdi, rax
    rdi = v7730;

    // 0x1816f2612: mov rdx, r9
    rdx = v7643;

    // 0x1816f2615: mov rax, r9
    rax = v7643;

    // 0x1816f261f: shr rdx, 0x28
    rdx = t88;

    // 0x1816f2627: adc edx, 0
    rdx = t89;

    // 0x1816f2630: shl rdx, 0x28
    rdx = t90;

    // 0x1816f2634: or rdx, rcx
    rdx = t91;

    // 0x1816f2637: mov rcx, r10
    rcx = v7826;

    // 0x1816f263a: sub rcx, rdx
    rcx = t92;

    // 0x1816f263d: mov rdi, rcx
    rdi = v7916;

    // 0x1816f2670: mov rbx, r9
    rbx = v7973;

    // 0x1816f2684: add r8, rax
    r8 = t93;

    // 0x1816f2687: sub r8, rdx
    r8 = t94;

    // 0x1816f268a: sub r8, rdi
    r8 = v8005;

    // 0x1816f2697: add r9, r8
    r9 = t95;

    // 0x1816f269a: add rdx, rdi
    rdx = v7907;

    // 0x1816f26a1: add rdx, r9
    rdx = v8031;

    // 0x1816f26bc: sub rcx, rdi
    rcx = v7916;

    // 0x1816f26bf: sub rcx, r9
    rcx = v8081;

    // 0x1816f26ca: sub r10, rbx
    r10 = v7826;

    // 0x1816f26d3: mov r11, r15
    r11 = v7742;

    // 0x1816f26d6: or rax, r14
    rax = v8068;

    // 0x1816f26ee: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7136;

    // 0x1816f26f2: xor rdx, rax
    rdx = t96;

    // 0x1816f26f5: imul rdx, rax
    rdx = t97;

    // 0x1816f26f9: mov rcx, rdx
    rcx = v8155;

    // 0x1816f26fc: shr rcx, 0x3c
    rcx = t98;

    // 0x1816f2700: mov rdi, rdx
    rdi = v8155;

    // 0x1816f2703: shr rdi, 0x20
    rdi = t99;

    // 0x1816f2707: shr rdi, cl
    rdi = t100;

    // 0x1816f270a: xor rdi, rdx
    rdi = t101;

    // 0x1816f270d: imul rdi, rax
    rdi = t102;

    // 0x1816f2711: xor rdi, rsi
    rdi = t103;

    // 0x1816f2714: mov r9, rdi
    r9 = v8195;

    // 0x1816f2728: mov r15, qword ptr [rbp - 0x10]
    r15 = v7604;

    // 0x1816f272c: mov rsi, r15
    rsi = v8217;

    // 0x1816f272f: xor rsi, rax
    rsi = t104;

    // 0x1816f2732: imul rsi, rax
    rsi = t105;

    // 0x1816f2736: mov rcx, rsi
    rcx = v8228;

    // 0x1816f2739: shr rcx, 0x3c
    rcx = t106;

    // 0x1816f273d: mov rdx, rsi
    rdx = v8228;

    // 0x1816f2740: shr rdx, 0x20
    rdx = t107;

    // 0x1816f2744: shr rdx, cl
    rdx = t108;

    // 0x1816f2747: xor rdx, rsi
    rdx = t109;

    // 0x1816f2754: mov rdi, r15
    rdi = v8217;

    // 0x1816f2757: xor rdi, rsi
    rdi = t110;

    // 0x1816f275a: imul rdi, rsi
    rdi = t111;

    // 0x1816f275e: mov rcx, rdi
    rcx = v8275;

    // 0x1816f2761: shr rcx, 0x3c
    rcx = t112;

    // 0x1816f2765: mov r8, rdi
    r8 = v8275;

    // 0x1816f2768: shr r8, 0x20
    r8 = t113;

    // 0x1816f276c: shr r8, cl
    r8 = t114;

    // 0x1816f276f: imul rdx, rax
    rdx = t115;

    // 0x1816f2773: xor r8, rdi
    r8 = t116;

    // 0x1816f2776: imul r8, rsi
    r8 = t117;

    // 0x1816f2784: add rsi, r9
    rsi = t118;

    // 0x1816f2787: imul rsi, qword ptr [rbp - 0x28]
    rsi = t119;

    // 0x1816f2792: mov r12, r13
    r12 = v7450;

    // 0x1816f279f: sub rax, rsi
    rax = t120;

    // 0x1816f27b0: xor r8, rdx
    r8 = t121;

    // 0x1816f27c0: sete r10b
    r10 = t122;

    // 0x1816f27d2: mov r8, r15
    r8 = v8217;

    // 0x1816f27d5: xor r8, rdi
    r8 = t123;

    // 0x1816f27d8: imul r8, rdi
    r8 = t124;

    // 0x1816f27dc: mov rcx, r8
    rcx = v8405;

    // 0x1816f27df: shr rcx, 0x3c
    rcx = t125;

    // 0x1816f27e3: mov r9, r8
    r9 = v8405;

    // 0x1816f27e6: shr r9, 0x20
    r9 = t126;

    // 0x1816f27ea: shr r9, cl
    r9 = t127;

    // 0x1816f27ed: xor r9, r8
    r9 = t128;

    // 0x1816f27f0: imul r9, rdi
    r9 = t129;

    // 0x1816f27f4: xor r9, rdx
    r9 = t130;

    // 0x1816f2804: sete r14b
    r14 = t131;

    // 0x1816f2816: mov r8, r15
    r8 = v8217;

    // 0x1816f2819: xor r8, rdi
    r8 = t132;

    // 0x1816f281c: imul r8, rdi
    r8 = t133;

    // 0x1816f2820: mov rcx, r8
    rcx = v8479;

    // 0x1816f2823: shr rcx, 0x3c
    rcx = t134;

    // 0x1816f2827: mov r9, r8
    r9 = v8479;

    // 0x1816f282a: shr r9, 0x20
    r9 = t135;

    // 0x1816f282e: shr r9, cl
    r9 = t136;

    // 0x1816f2831: xor r9, r8
    r9 = t137;

    // 0x1816f2834: imul r9, rdi
    r9 = t138;

    // 0x1816f2838: xor r9, rdx
    r9 = t139;

    // 0x1816f2848: sete r13b
    r13 = t140;

    // 0x1816f285a: mov r8, r15
    r8 = v8217;

    // 0x1816f285d: xor r8, rdi
    r8 = t141;

    // 0x1816f2860: imul r8, rdi
    r8 = t142;

    // 0x1816f2864: mov rcx, r8
    rcx = v8553;

    // 0x1816f2867: shr rcx, 0x3c
    rcx = t143;

    // 0x1816f286b: mov r9, r8
    r9 = v8553;

    // 0x1816f286e: shr r9, 0x20
    r9 = t144;

    // 0x1816f2872: shr r9, cl
    r9 = t145;

    // 0x1816f2875: xor r9, r8
    r9 = t146;

    // 0x1816f2878: imul r9, rdi
    r9 = t147;

    // 0x1816f287c: xor r9, rdx
    r9 = t148;

    // 0x1816f2886: add rax, rsi
    rax = v8329;

    // 0x1816f2889: mov rcx, r9
    rcx = v8593;

    // 0x1816f288c: sub rcx, rax
    rcx = t149;

    // 0x1816f2899: add r9, rcx
    r9 = t150;

    // 0x1816f289c: mov ecx, r14d
    rcx = t151;

    // 0x1816f289f: and cl, r10b
    rcx = t152;

    // 0x1816f28a2: and cl, r13b
    rcx = t153;

    // 0x1816f28a5: movzx ecx, cl
    rcx = t154;

    // 0x1816f28bd: mov rdi, rbx
    rdi = v8101;

    // 0x1816f28c0: xor rdi, rsi
    rdi = v8682;

    // 0x1816f28c7: mov rcx, rdi
    rcx = v8693;

    // 0x1816f28ce: mov rdx, rdi
    rdx = v8693;

    // 0x1816f28d8: add r9, rax
    r9 = v8611;

    // 0x1816f28ec: mov rsi, rbx
    rsi = v8101;

    // 0x1816f28ef: mov r10, rbx
    r10 = v8101;

    // 0x1816f28f2: xor rsi, rax
    rsi = v8741;

    // 0x1816f28f9: mov rcx, rsi
    rcx = v8754;

    // 0x1816f2900: mov rdi, rsi
    rdi = v8754;

    // 0x1816f2914: mov r11, r12
    r11 = v8342;

    // 0x1816f291b: mov rbx, qword ptr [rbp - 0x60]
    rbx = v7973;

    // 0x1816f292b: sub r13, r9
    r13 = t155;

    // 0x1816f295e: mov rsi, r10
    rsi = v8745;

    // 0x1816f2961: mov r14, r10
    r14 = v8745;

    // 0x1816f2964: xor rsi, rax
    rsi = v8880;

    // 0x1816f296b: mov rcx, rsi
    rcx = v8893;

    // 0x1816f2972: mov rdi, rsi
    rdi = v8893;

    // 0x1816f29a5: mov rsi, r14
    rsi = v8884;

    // 0x1816f29af: xor rsi, rax
    rsi = v8956;

    // 0x1816f29b6: mov rcx, rsi
    rcx = v8978;

    // 0x1816f29bd: mov rdi, rsi
    rdi = v8978;

    // 0x1816f29fc: mov r8, r14
    r8 = v8884;

    // 0x1816f29ff: xor r8, rsi
    r8 = v9069;

    // 0x1816f2a06: mov rcx, r8
    rcx = v9080;

    // 0x1816f2a0d: mov rdi, r8
    rdi = v9080;

    // 0x1816f2a21: sub rdi, r9
    rdi = t156;

    // 0x1816f2a24: sub rdi, r13
    rdi = v9127;

    // 0x1816f2a31: mov r10, r15
    r10 = v8217;

    // 0x1816f2a34: xor r10, rdx
    r10 = t157;

    // 0x1816f2a37: imul r10, rdx
    r10 = t158;

    // 0x1816f2a3b: mov rcx, r10
    rcx = v9154;

    // 0x1816f2a3e: shr rcx, 0x3c
    rcx = t159;

    // 0x1816f2a42: mov rsi, r10
    rsi = v9154;

    // 0x1816f2a45: shr rsi, 0x20
    rsi = t160;

    // 0x1816f2a49: shr rsi, cl
    rsi = t161;

    // 0x1816f2a56: add r8, rdi
    r8 = t162;

    // 0x1816f2a59: xor rsi, r10
    rsi = t163;

    // 0x1816f2a5c: imul rsi, rdx
    rsi = t164;

    // 0x1816f2a6a: mov rdi, r15
    rdi = v8217;

    // 0x1816f2a6d: xor rdi, rdx
    rdi = t165;

    // 0x1816f2a70: imul rdi, rdx
    rdi = t166;

    // 0x1816f2a74: mov rcx, rdi
    rcx = v9215;

    // 0x1816f2a77: shr rcx, 0x3c
    rcx = t167;

    // 0x1816f2a7b: mov r10, rdi
    r10 = v9215;

    // 0x1816f2a7e: shr r10, 0x20
    r10 = t168;

    // 0x1816f2a82: shr r10, cl
    r10 = t169;

    // 0x1816f2a85: xor r10, rdi
    r10 = t170;

    // 0x1816f2a88: imul r10, rdx
    r10 = t171;

    // 0x1816f2a8c: xor r10, rsi
    r10 = t172;

    // 0x1816f2a99: xor rdx, r10
    rdx = t173;

    // 0x1816f2aa6: mov r14, r15
    r14 = v8217;

    // 0x1816f2aa9: xor r14, r10
    r14 = t174;

    // 0x1816f2aac: imul r14, r10
    r14 = t175;

    // 0x1816f2ab0: mov rcx, r14
    rcx = v9282;

    // 0x1816f2ab3: shr rcx, 0x3c
    rcx = t176;

    // 0x1816f2ab7: mov rdi, r14
    rdi = v9282;

    // 0x1816f2aba: shr rdi, 0x20
    rdi = t177;

    // 0x1816f2abe: shr rdi, cl
    rdi = t178;

    // 0x1816f2ac1: xor rdi, r14
    rdi = t179;

    // 0x1816f2ac4: imul rdi, r10
    rdi = t180;

    // 0x1816f2ac8: xor rdi, rsi
    rdi = t181;

    // 0x1816f2ad5: mov rbx, r15
    rbx = v8217;

    // 0x1816f2ad8: xor rbx, r10
    rbx = t182;

    // 0x1816f2adb: imul rbx, r10
    rbx = t183;

    // 0x1816f2adf: mov rcx, rbx
    rcx = v9340;

    // 0x1816f2ae2: shr rcx, 0x3c
    rcx = t184;

    // 0x1816f2ae6: mov r14, rbx
    r14 = v9340;

    // 0x1816f2ae9: shr r14, 0x20
    r14 = t185;

    // 0x1816f2aed: shr r14, cl
    r14 = t186;

    // 0x1816f2afa: xor rcx, rdi
    rcx = t187;

    // 0x1816f2afd: or rcx, rdx
    rcx = t188;

    // 0x1816f2b00: xor r14, rbx
    r14 = t189;

    // 0x1816f2b03: imul r14, r10
    r14 = t190;

    // 0x1816f2b07: xor r14, rsi
    r14 = t191;

    // 0x1816f2b14: xor r10, r14
    r10 = t192;

    // 0x1816f2b21: mov r12, rax
    r12 = v9414;

    // 0x1816f2b24: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8068;

    // 0x1816f2b31: add rax, r9
    rax = v8722;

    // 0x1816f2b3e: sub rdx, rax
    rdx = t193;

    // 0x1816f2b50: or r10, rcx
    r10 = t194;

    // 0x1816f2b53: sete r14b
    r14 = t195;

    // 0x1816f2b61: mov r10, r15
    r10 = v8217;

    // 0x1816f2b64: xor r10, rbx
    r10 = t196;

    // 0x1816f2b67: imul r10, rbx
    r10 = t197;

    // 0x1816f2b6b: mov rcx, r10
    rcx = v9502;

    // 0x1816f2b6e: mov r15, r10
    r15 = v9502;

    // 0x1816f2b71: shr rcx, 0x3c
    rcx = t198;

    // 0x1816f2b75: shr r10, 0x20
    r10 = t199;

    // 0x1816f2b79: shr r10, cl
    r10 = t200;

    // 0x1816f2b7c: xor r10, r15
    r10 = t201;

    // 0x1816f2b7f: imul r10, rbx
    r10 = t202;

    // 0x1816f2b83: xor r10, rsi
    r10 = t203;

    // 0x1816f2b8d: mov rcx, r10
    rcx = v9542;

    // 0x1816f2b90: sub rcx, r9
    rcx = t204;

    // 0x1816f2b93: sub rcx, r13
    rcx = v9562;

    // 0x1816f2b96: sub rcx, r8
    rcx = v9570;

    // 0x1816f2b99: sub rcx, rdx
    rcx = v9578;

    // 0x1816f2ba6: add rsi, rcx
    rsi = t205;

    // 0x1816f2ba9: add rax, qword ptr [rbp - 0x90]
    rax = t206;

    // 0x1816f2bb0: add rax, rdx
    rax = v9604;

    // 0x1816f2bbd: add rcx, rax
    rcx = t207;

    // 0x1816f2bc0: mov r13, r14
    r13 = v9489;

    // 0x1816f2bd1: add rcx, rsi
    rcx = v9622;

    // 0x1816f2bd4: mov r9, rcx
    r9 = v9654;

    // 0x1816f2bdb: mov rax, qword ptr [rbp - 0x20]
    rax = v7617;

    // 0x1816f2bdf: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7799;

    // 0x1816f2be3: sub rax, rdx
    rax = t208;

    // 0x1816f2be6: or r13, r11
    r13 = v9458;

    // 0x1816f2bed: mov r14, qword ptr [rbp - 0x50]
    r14 = v8828;

    // 0x1816f2bf1: or r13, r14
    r13 = v9705;

    // 0x1816f2bf4: mov r10, qword ptr [rbp - 0x88]
    r10 = v8354;

    // 0x1816f2bfb: or r10, qword ptr [rbp - 0x78]
    r10 = v8660;

    // 0x1816f2bff: mov r8, r13
    r8 = v9707;

    // 0x1816f2c02: or r8, r10
    r8 = v9716;

    // 0x1816f2c05: mov rsi, r12
    rsi = v9425;

    // 0x1816f2c08: or r8, r12
    r8 = v9425;

    // 0x1816f2c0f: add rax, rdx
    rax = v9677;

    // 0x1816f2c12: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8884;

    // 0x1816f2c19: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v8129;

    // 0x1816f2c28: mov r12, qword ptr [rbp - 0xc0]
    r12 = v6895;

    // 0x1816f2c38: mov rax, qword ptr [rbp - 0x40]
    rax = v8342;

    // 0x1816f2c47: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v7630;

    // 0x1816f2c4e: sub rbx, rcx
    rbx = v9809;

    // 0x1816f2c51: mov r9, qword ptr [rbp - 0x28]
    r9 = v7421;

    // 0x1816f2c55: or r9d, r10d
    r9 = t80;

    // 0x1816f2c5f: and r9d, edx
    r9 = t209;

    // 0x1816f2c62: or r9d, esi
    r9 = t209;

    // 0x1816f2c65: mov rdi, rsi
    rdi = v9732;

    // 0x1816f2c68: imul r9, rbx
    r9 = t210;

    // 0x1816f2c6c: mov r15, qword ptr [rbp - 0xb8]
    r15 = v7643;

    // 0x1816f2c73: sub r15, rcx
    r15 = v9858;

    // 0x1816f2c76: lea r11, [r9 + rcx]
    r11 = v9854;

    // 0x1816f2c7a: sub r15, r9
    r15 = t211;

    // 0x1816f2c7d: sub rbx, r9
    rbx = t212;

    // 0x1816f2c80: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9458;

    // 0x1816f2c88: add r11, r15
    r11 = v9868;

    // 0x1816f2c8b: mov r9, rbx
    r9 = v9878;

    // 0x1816f2c8e: sub r9, r15
    r9 = v9900;

    // 0x1816f2c91: mov rsi, qword ptr [rbp - 0x98]
    rsi = v9632;

    // 0x1816f2c9c: add r9, r11
    r9 = v9892;

    // 0x1816f2cb1: mov rax, qword ptr [rbp - 0x68]
    rax = v7136;

    // 0x1816f2cb5: sub rax, r9
    rax = t213;

    // 0x1816f2cc2: add rax, r11
    rax = t214;

    // 0x1816f2cc5: mov rbx, r10
    rbx = v9716;

    // 0x1816f2cc8: or rbx, r14
    rbx = v9705;

    // 0x1816f2ccb: or rbx, rdi
    rbx = v9852;

    // 0x1816f2cd2: add r9, rbx
    r9 = v9937;

    // 0x1816f2cd5: mov r15, qword ptr [rbp - 0xd8]
    r15 = v7477;

    // 0x1816f2cdc: sub r15, r9
    r15 = t215;

    // 0x1816f2cdf: add r15, r11
    r15 = t216;

    // 0x1816f2ce6: sub rax, r15
    rax = v9956;

    // 0x1816f2ce9: sub rax, rbx
    rax = v10014;

    // 0x1816f2cec: add r15, r9
    r15 = v9984;

    // 0x1816f2d00: add r9, rax
    r9 = v10040;

    // 0x1816f2d15: mov r11, qword ptr [rbp - 0xe8]
    r11 = v7495;

    // 0x1816f2d1c: imul r9, r11
    r9 = t217;

    // 0x1816f2d2d: imul rax, r11
    rax = t218;

    // 0x1816f2d35: add rax, r9
    rax = v10075;

    // 0x1816f2d40: mov r11, r10
    r11 = v9716;

    // 0x1816f2d43: mov rax, qword ptr [rbp - 0x118]
    rax = v6932;

    // 0x1816f2d5c: add rbx, qword ptr [rbp - 0x80]
    rbx = v6947;

    // 0x1816f2d7c: add rax, r15
    rax = v10139;

    // 0x1816f2d7f: or r13, rdi
    r13 = v9852;

    // 0x1816f2d86: add rax, rbx
    rax = v10129;

    // 0x1816f2d99: add r8, r9
    r8 = v10075;

    // 0x1816f2da4: mov rax, qword ptr [rbp - 0xf0]
    rax = v7645;

    // 0x1816f2dab: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9757;

    // 0x1816f2daf: sub rax, rcx
    rax = v10210;

    // 0x1816f2db5: mov r15, qword ptr [rbp - 0x20]
    r15 = v9687;

    // 0x1816f2db9: or rdx, r15
    rdx = v10229;

    // 0x1816f2dbc: or rdx, rdi
    rdx = v9852;

    // 0x1816f2dc3: add rdx, rcx
    rdx = v10212;

    // 0x1816f2dd8: mov rax, qword ptr [rbp - 0x100]
    rax = v7658;

    // 0x1816f2ddf: imul rcx, rax
    rcx = t219;

    // 0x1816f2ded: mov r8, rax
    r8 = v10270;

    // 0x1816f2df0: imul r8, rdx
    r8 = t220;

    // 0x1816f2df4: mov r13, qword ptr [rbp - 0x40]
    r13 = v8342;

    // 0x1816f2e0b: imul r9, rax
    r9 = t221;

    // 0x1816f2e12: imul rdx, rax
    rdx = t222;

    // 0x1816f2e16: and rax, 0xffffffffffffff00
    rax = t223;

    // 0x1816f2e20: or r11, rax
    r11 = t224;

    // 0x1816f2e2d: imul rax, r11
    rax = t225;

    // 0x1816f2e31: add rax, r8
    rax = t226;

    // 0x1816f2e34: mov r11, qword ptr [rbp - 0x50]
    r11 = v8828;

    // 0x1816f2e38: or r11, rdi
    r11 = v9852;

    // 0x1816f2e3f: add rcx, rax
    rcx = v10272;

    // 0x1816f2e42: sub r9, rax
    r9 = v10305;

    // 0x1816f2e45: sub rdx, rax
    rdx = v10316;

    // 0x1816f2e4c: add rcx, r9
    rcx = v10363;

    // 0x1816f2e4f: sub rdx, r9
    rdx = v10379;

    // 0x1816f2e56: add rdx, rcx
    rdx = v10391;

    // 0x1816f2e61: mov rcx, qword ptr [rbp - 0x108]
    rcx = v7684;

    // 0x1816f2e79: mov r8, qword ptr [rbp - 0x110]
    r8 = v7671;

    // 0x1816f2e93: mov al, byte ptr [rbp - 2]
    rax = t227;

    // 0x1816f2e96: and al, byte ptr [rbp - 3]
    rax = t228;

    // 0x1816f2e99: and al, byte ptr [rbp - 4]
    rax = t229;

    // 0x1816f2e9c: movzx ecx, al
    rcx = t230;

    // 0x1816f2e9f: mov rax, qword ptr [rbp - 0x70]
    rax = v7040;

    // 0x1816f2ea8: mov rdi, r13
    rdi = v10284;

    // 0x1816f2eb3: mov r9, qword ptr [rbp - 0x60]
    r9 = v7973;

    // 0x1816f2ed3: mov rax, rcx
    rax = v10581;

    // 0x1816f2edd: add rdx, r8
    rdx = v10595;

    // 0x1816f2ee0: add rax, qword ptr [rbp - 0x120]
    rax = v7096;

    // 0x1816f2f08: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v8195;

    // 0x1816f2f0f: sub rax, rcx
    rax = t231;

    // 0x1816f2f1a: add rax, rcx
    rax = v10647;

    // 0x1816f2f1d: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v8593;

    // 0x1816f2f24: sub rdx, rax
    rdx = t232;

    // 0x1816f2f31: add rcx, rdx
    rcx = t233;

    // 0x1816f2f39: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v9542;

    // 0x1816f2f40: sub rdx, rax
    rdx = t234;

    // 0x1816f2f43: sub rdx, rcx
    rdx = v10695;

    // 0x1816f2f46: mov rdi, rdx
    rdi = v10703;

    // 0x1816f2f53: add rdx, rdi
    rdx = t235;

    // 0x1816f2f56: add rax, qword ptr [rbp - 0x90]
    rax = t236;

    // 0x1816f2f5d: add rax, rcx
    rax = v10723;

    // 0x1816f2f6a: add rcx, rax
    rcx = t237;

    // 0x1816f2f6d: mov r8, rsi
    r8 = v9910;

    // 0x1816f2f74: add rcx, rdx
    rcx = v10741;

    // 0x1816f2f89: imul rcx, qword ptr [rbp - 0x28]
    rcx = t238;

    // 0x1816f2f98: lea rax, [rcx + rdx]
    rax = t239;

    // 0x1816f2fa0: sub rcx, rax
    rcx = v10776;

    // 0x1816f2fad: add rsi, rcx
    rsi = t240;

    // 0x1816f2fb4: sub rcx, rsi
    rcx = v10788;

    // 0x1816f2fc1: add rdi, rcx
    rdi = t241;

    // 0x1816f2fc9: sub rcx, rdi
    rcx = v10810;

    // 0x1816f2fcc: add rcx, rdx
    rcx = t242;

    // 0x1816f2fd3: add rax, qword ptr [rbp - 0x138]
    rax = v7539;

    // 0x1816f2fda: add rax, rsi
    rax = v10852;

    // 0x1816f2fdd: add rax, rdi
    rax = v10860;

    // 0x1816f2fe0: add rax, rcx
    rax = v10868;

    // 0x1816f2fe3: add rax, qword ptr [rbp - 0x10]
    rax = t243;

    // 0x1816f2ff1: add rcx, rax
    rcx = t244;

    // 0x1816f2ffb: pop rbp
    rbp = v6905;

    // 0x180407a69: mov rsp, r12
    rsp = v9770;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5849;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9745;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9916;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10052;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10096;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10191;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6336;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6369;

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
    rax = v10249;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10411;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180407a79: call qword ptr [rax + 0x40]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t245;
    *(uint8_t*)0x7fff001fee4e = t246;
    *(uint8_t*)0x7fff001fee4d = t247;
    *(uint8_t*)0x7fff001fee4c = t248;
    *(uint8_t*)0x7fff001fee4b = t249;
    *(uint8_t*)0x7fff001fee4a = t250;
    *(uint8_t*)0x7fff001fee49 = t251;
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
    *(uint8_t*)0x7fff001fee7f = t252;
    *(uint8_t*)0x7fff001fee7e = t253;
    *(uint8_t*)0x7fff001fee7d = t254;
    *(uint8_t*)0x7fff001fee7c = t255;
    *(uint8_t*)0x7fff001fee7b = t256;
    *(uint8_t*)0x7fff001fee7a = t257;
    *(uint8_t*)0x7fff001fee79 = t258;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t259;
    *(uint8_t*)0x7fff001fee26 = t260;
    *(uint8_t*)0x7fff001fee25 = t261;
    *(uint8_t*)0x7fff001fee24 = t262;
    *(uint8_t*)0x7fff001fee23 = t263;
    *(uint8_t*)0x7fff001fee22 = t264;
    *(uint8_t*)0x7fff001fee21 = t265;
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
    *(uint8_t*)0x7fff001feebf = t266;
    *(uint8_t*)0x7fff001feebe = t267;
    *(uint8_t*)0x7fff001feebd = t268;
    *(uint8_t*)0x7fff001feebc = t269;
    *(uint8_t*)0x7fff001feebb = t270;
    *(uint8_t*)0x7fff001feeba = t271;
    *(uint8_t*)0x7fff001feeb9 = t272;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t273;
    *(uint8_t*)0x7fff001feec6 = t274;
    *(uint8_t*)0x7fff001feec5 = t275;
    *(uint8_t*)0x7fff001feec4 = t276;
    *(uint8_t*)0x7fff001feec3 = t277;
    *(uint8_t*)0x7fff001feec2 = t278;
    *(uint8_t*)0x7fff001feec1 = t279;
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
    *(uint8_t*)0x7fff001feee7 = t280;
    *(uint8_t*)0x7fff001feee6 = t281;
    *(uint8_t*)0x7fff001feee5 = t282;
    *(uint8_t*)0x7fff001feee4 = t283;
    *(uint8_t*)0x7fff001feee3 = t284;
    *(uint8_t*)0x7fff001feee2 = t285;
    *(uint8_t*)0x7fff001feee1 = t286;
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
    *(uint8_t*)0x7fff001feeff = t287;
    *(uint8_t*)0x7fff001feefe = t288;
    *(uint8_t*)0x7fff001feefd = t289;
    *(uint8_t*)0x7fff001feefc = t290;
    *(uint8_t*)0x7fff001feefb = t291;
    *(uint8_t*)0x7fff001feefa = t292;
    *(uint8_t*)0x7fff001feef9 = t293;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t294;
    *(uint8_t*)0x7fff001fef0e = t295;
    *(uint8_t*)0x7fff001fef0d = t296;
    *(uint8_t*)0x7fff001fef0c = t297;
    *(uint8_t*)0x7fff001fef0b = t298;
    *(uint8_t*)0x7fff001fef0a = t299;
    *(uint8_t*)0x7fff001fef09 = t300;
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
    *(uint8_t*)0x7fff001fef37 = t301;
    *(uint8_t*)0x7fff001fef36 = t302;
    *(uint8_t*)0x7fff001fef35 = t303;
    *(uint8_t*)0x7fff001fef34 = t304;
    *(uint8_t*)0x7fff001fef33 = t305;
    *(uint8_t*)0x7fff001fef32 = t306;
    *(uint8_t*)0x7fff001fef31 = t307;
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
    *(uint8_t*)0x7fff001fef67 = t308;
    *(uint8_t*)0x7fff001fef66 = t309;
    *(uint8_t*)0x7fff001fef65 = t310;
    *(uint8_t*)0x7fff001fef64 = t311;
    *(uint8_t*)0x7fff001fef63 = t312;
    *(uint8_t*)0x7fff001fef62 = t313;
    *(uint8_t*)0x7fff001fef61 = t314;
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
    *(uint8_t*)0x7fff001fef7f = t315;
    *(uint8_t*)0x7fff001fef7e = t316;
    *(uint8_t*)0x7fff001fef7d = t317;
    *(uint8_t*)0x7fff001fef7c = t318;
    *(uint8_t*)0x7fff001fef7b = t319;
    *(uint8_t*)0x7fff001fef7a = t320;
    *(uint8_t*)0x7fff001fef79 = t321;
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
    *(uint8_t*)0x7fff001fefbf = t322;
    *(uint8_t*)0x7fff001fefbe = t323;
    *(uint8_t*)0x7fff001fefbd = t324;
    *(uint8_t*)0x7fff001fefbc = t325;
    *(uint8_t*)0x7fff001fefbb = t326;
    *(uint8_t*)0x7fff001fefba = t327;
    *(uint8_t*)0x7fff001fefb9 = t328;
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

    // 0x1803bdd80: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1808f2c7a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1808f2c8b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1812a1f1c: push rbp
    *(uint8_t*)0x7fff001fee37 = t322;
    *(uint8_t*)0x7fff001fee36 = t323;
    *(uint8_t*)0x7fff001fee35 = t324;
    *(uint8_t*)0x7fff001fee34 = t325;
    *(uint8_t*)0x7fff001fee33 = t326;
    *(uint8_t*)0x7fff001fee32 = t327;
    *(uint8_t*)0x7fff001fee31 = t328;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1812a1f4b: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v2805;

    // 0x1812a1f55: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x1812a1f73: cmp r13, rax
    *(bytes<0>*)<sym> = 0x75ee2183bc50dabd;

    // 0x1812a1f86: cmp r13, rax
    *(bytes<0>*)<sym> = 0x75ee2183bc50dabe;

    // 0x1812a1f8c: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2875;

    // 0x1812a1fac: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2898;

    // 0x1812a1fce: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xbddce7c5dc861cb;

    // 0x1812a1fe2: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xbddce7c5dc861cc;

    // 0x1812a2001: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t329;
    *(uint8_t*)0x7fff001fed3e = t330;
    *(uint8_t*)0x7fff001fed3d = t331;
    *(uint8_t*)0x7fff001fed3c = t332;
    *(uint8_t*)0x7fff001fed3b = t333;
    *(uint8_t*)0x7fff001fed3a = t334;
    *(uint8_t*)0x7fff001fed39 = t335;
    *(uint64_t*)0x7fff001fed38 = v2981;

    // 0x1812a2027: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2970;

    // 0x1812a20a7: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x1812a20f4: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3133;

    // 0x1812a211d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3244;

    // 0x1812a217f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa01cf53ea87dc81;

    // 0x1812a2192: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v3460;

    // 0x1812a21cd: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t336;
    *(uint8_t*)0x7fff001fed5e = t337;
    *(uint8_t*)0x7fff001fed5d = t338;
    *(uint8_t*)0x7fff001fed5c = t339;
    *(uint8_t*)0x7fff001fed5b = t340;
    *(uint8_t*)0x7fff001fed5a = t341;
    *(uint8_t*)0x7fff001fed59 = t342;
    *(uint64_t*)0x7fff001fed58 = v3519;

    // 0x1812a21d7: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3534;

    // 0x1812a21df: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t343;
    *(uint8_t*)0x7fff001fee06 = t344;
    *(uint8_t*)0x7fff001fee05 = t345;
    *(uint8_t*)0x7fff001fee04 = t346;
    *(uint8_t*)0x7fff001fee03 = t347;
    *(uint8_t*)0x7fff001fee02 = t348;
    *(uint8_t*)0x7fff001fee01 = t349;
    *(uint64_t*)0x7fff001fee00 = v3547;

    // 0x1812a21e7: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t350;
    *(uint8_t*)0x7fff001fedfe = t351;
    *(uint8_t*)0x7fff001fedfd = t352;
    *(uint8_t*)0x7fff001fedfc = t353;
    *(uint8_t*)0x7fff001fedfb = t354;
    *(uint8_t*)0x7fff001fedfa = t355;
    *(uint8_t*)0x7fff001fedf9 = t356;
    *(uint64_t*)0x7fff001fedf8 = v3560;

    // 0x1812a21ef: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed40 = v3573;

    // 0x1812a21fa: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t357;
    *(uint8_t*)0x7fff001fed6e = t358;
    *(uint8_t*)0x7fff001fed6d = t359;
    *(uint8_t*)0x7fff001fed6c = t360;
    *(uint8_t*)0x7fff001fed6b = t361;
    *(uint8_t*)0x7fff001fed6a = t362;
    *(uint8_t*)0x7fff001fed69 = t363;
    *(uint64_t*)0x7fff001fed68 = v3586;

    // 0x1812a2208: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t364;
    *(uint8_t*)0x7fff001fed56 = t365;
    *(uint8_t*)0x7fff001fed55 = t366;
    *(uint8_t*)0x7fff001fed54 = t367;
    *(uint8_t*)0x7fff001fed53 = t368;
    *(uint8_t*)0x7fff001fed52 = t369;
    *(uint8_t*)0x7fff001fed51 = t370;
    *(uint64_t*)0x7fff001fed50 = v3599;

    // 0x1812a2216: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t371;
    *(uint8_t*)0x7fff001fed4e = t372;
    *(uint8_t*)0x7fff001fed4d = t373;
    *(uint8_t*)0x7fff001fed4c = t374;
    *(uint8_t*)0x7fff001fed4b = t375;
    *(uint8_t*)0x7fff001fed4a = t376;
    *(uint8_t*)0x7fff001fed49 = t377;
    *(uint64_t*)0x7fff001fed48 = v3612;

    // 0x1812a2227: mov qword ptr [rcx + r8], r10
    *(uint8_t*)0x37 = 0x0;
    *(uint8_t*)0x36 = 0x0;
    *(uint8_t*)0x35 = 0x0;
    *(uint8_t*)0x34 = 0x0;
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint64_t*)0x30 = v3125;

    // 0x1812a2272: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3695;

    // 0x1812a22d4: cmp r13, r10
    *(bytes<0>*)<sym> = 0x1bee7fd0eea787d7;

    // 0x1812a22e8: cmp r13, rbx
    *(bytes<0>*)<sym> = 0x1bee7fd0eea787d8;

    // 0x1812a22fd: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v3827;

    // 0x1812a234f: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3941;

    // 0x1812a23f9: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4140;

    // 0x1812a2554: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6a44cca5fd728c07;

    // 0x1812a260c: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x1812a2616: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4800;

    // 0x1812a2676: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x11a2be0df20e086b;

    // 0x1812a26b8: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v4981;

    // 0x1812a26cd: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5019;

    // 0x1812a278b: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v5244;

    // 0x1812a27af: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5293;

    // 0x1812a27ce: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v5117;

    // 0x1812a2834: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v5457;

    // 0x1812a28a1: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v5596;

    // 0x1812a28c3: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v5649;

    // 0x1812a28ff: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v5732;

    // 0x1812a2926: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5785;

    // 0x1812a2937: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5819;

    // 0x1812a296c: mov qword ptr [rcx], r8
    *(uint64_t*)0x7fff001fee40 = v5740;

    // 0x1812a296f: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t378;
    *(uint8_t*)0x7fff001fee4e = t379;
    *(uint8_t*)0x7fff001fee4d = t380;
    *(uint8_t*)0x7fff001fee4c = t381;
    *(uint8_t*)0x7fff001fee4b = t382;
    *(uint8_t*)0x7fff001fee4a = t383;
    *(uint8_t*)0x7fff001fee49 = t384;
    *(uint64_t*)0x7fff001fee48 = v5849;

    // 0x1812a2983: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v5803;

    // 0x1812a2991: mov qword ptr [rcx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t385;
    *(uint8_t*)0x7fff001fee7e = t386;
    *(uint8_t*)0x7fff001fee7d = t387;
    *(uint8_t*)0x7fff001fee7c = t388;
    *(uint8_t*)0x7fff001fee7b = t389;
    *(uint8_t*)0x7fff001fee7a = t390;
    *(uint8_t*)0x7fff001fee79 = t391;
    *(uint64_t*)0x7fff001fee78 = v5949;

    // 0x1812a299d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedfb = 0x4a;
    *(uint8_t*)0x7fff001fedfa = 0xb7;
    *(uint8_t*)0x7fff001fedf9 = 0xca;
    *(uint64_t*)0x7fff001fedf8 = v5970;

    // 0x1812a29d8: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6023;

    // 0x1812a2a49: mov qword ptr [r8 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t392;
    *(uint8_t*)0x7fff001feebe = t393;
    *(uint8_t*)0x7fff001feebd = t394;
    *(uint8_t*)0x7fff001feebc = t395;
    *(uint8_t*)0x7fff001feebb = t396;
    *(uint8_t*)0x7fff001feeba = t397;
    *(uint8_t*)0x7fff001feeb9 = t398;
    *(uint64_t*)0x7fff001feeb8 = v6187;

    // 0x1812a2a54: mov qword ptr [r8 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t399;
    *(uint8_t*)0x7fff001feefe = t400;
    *(uint8_t*)0x7fff001feefd = t401;
    *(uint8_t*)0x7fff001feefc = t402;
    *(uint8_t*)0x7fff001feefb = t403;
    *(uint8_t*)0x7fff001feefa = t404;
    *(uint8_t*)0x7fff001feef9 = t405;
    *(uint64_t*)0x7fff001feef8 = v6206;

    // 0x1812a2aba: mov qword ptr [r8 + 0xc0], rax
    *(uint64_t*)0x7fff001fef00 = v6299;

    // 0x1812a2add: mov qword ptr [r8 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t406;
    *(uint8_t*)0x7fff001fef36 = t407;
    *(uint8_t*)0x7fff001fef35 = t408;
    *(uint8_t*)0x7fff001fef34 = t409;
    *(uint8_t*)0x7fff001fef33 = t410;
    *(uint8_t*)0x7fff001fef32 = t411;
    *(uint8_t*)0x7fff001fef31 = t412;
    *(uint64_t*)0x7fff001fef30 = v6336;

    // 0x1812a2af5: mov qword ptr [r8 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t413;
    *(uint8_t*)0x7fff001fef66 = t414;
    *(uint8_t*)0x7fff001fef65 = t415;
    *(uint8_t*)0x7fff001fef64 = t416;
    *(uint8_t*)0x7fff001fef63 = t417;
    *(uint8_t*)0x7fff001fef62 = t418;
    *(uint8_t*)0x7fff001fef61 = t419;
    *(uint64_t*)0x7fff001fef60 = v6369;

    // 0x1812a2b06: imul ecx, r13d, 0xb538d833
    *(bytes<0>*)<sym> = t420;

    // 0x1812a2b55: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t421;
    *(uint8_t*)0x7fff001fefb6 = t422;
    *(uint8_t*)0x7fff001fefb5 = t423;
    *(uint8_t*)0x7fff001fefb4 = t424;
    *(uint8_t*)0x7fff001fefb3 = t425;
    *(uint8_t*)0x7fff001fefb2 = t426;
    *(uint8_t*)0x7fff001fefb1 = t427;
    *(uint64_t*)0x7fff001fefb0 = v6503;

    // 0x1812a2ba4: mov qword ptr [r11 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t428;
    *(uint8_t*)0x7fff001fefbe = t429;
    *(uint8_t*)0x7fff001fefbd = t430;
    *(uint8_t*)0x7fff001fefbc = t431;
    *(uint8_t*)0x7fff001fefbb = t432;
    *(uint8_t*)0x7fff001fefba = t433;
    *(uint8_t*)0x7fff001fefb9 = t434;
    *(uint64_t*)0x7fff001fefb8 = v6600;

    // 0x1812a2bdd: mov qword ptr [r11 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v6673;

    // 0x1812a2c21: mov qword ptr [r11 + 0x1a0], r8
    *(uint8_t*)0x7fff001fefe7 = 0xf9;
    *(uint8_t*)0x7fff001fefe6 = 0x9;
    *(uint8_t*)0x7fff001fefe5 = 0x9e;
    *(uint8_t*)0x7fff001fefe4 = 0x11;
    *(uint8_t*)0x7fff001fefe3 = 0xca;
    *(uint8_t*)0x7fff001fefe2 = 0x76;
    *(uint8_t*)0x7fff001fefe1 = 0x1;
    *(uint64_t*)0x7fff001fefe0 = v6743;

    // 0x1812a2c40: mov qword ptr [r11 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x3f;
    *(uint8_t*)0x7fff001fefe9 = 0x2e;
    *(uint64_t*)0x7fff001fefe8 = v6774;

    // 0x1816f22ec: push rbp
    *(uint8_t*)0x7fff001fee37 = t435;
    *(uint8_t*)0x7fff001fee36 = t436;
    *(uint8_t*)0x7fff001fee35 = t437;
    *(uint8_t*)0x7fff001fee34 = t438;
    *(uint8_t*)0x7fff001fee33 = t439;
    *(uint8_t*)0x7fff001fee32 = t440;
    *(uint8_t*)0x7fff001fee31 = t441;
    *(uint64_t*)0x7fff001fee30 = v6905;

    // 0x1816f22ff: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xd1;
    *(uint8_t*)0x7fff001fed1e = 0x5f;
    *(uint8_t*)0x7fff001fed1d = 0xdc;
    *(uint8_t*)0x7fff001fed1c = 0x28;
    *(uint8_t*)0x7fff001fed1b = 0x7c;
    *(uint8_t*)0x7fff001fed1a = 0xe;
    *(uint8_t*)0x7fff001fed19 = 0x50;
    *(uint64_t*)0x7fff001fed18 = v6932;

    // 0x1816f2314: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v6947;

    // 0x1816f2333: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x50;

    // 0x1816f2357: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd5fb74eecb9b011c;

    // 0x1816f235d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7040;

    // 0x1816f237c: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x91;
    *(uint8_t*)0x7fff001fed06 = 0x57;
    *(uint8_t*)0x7fff001fed05 = 0x15;
    *(uint8_t*)0x7fff001fed04 = 0x47;
    *(uint8_t*)0x7fff001fed03 = 0x27;
    *(uint8_t*)0x7fff001fed02 = 0xc3;
    *(uint8_t*)0x7fff001fed01 = 0x42;
    *(uint64_t*)0x7fff001fed00 = v7069;

    // 0x1816f2392: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7096;

    // 0x1816f23a0: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7115;

    // 0x1816f2424: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t442;
    *(uint8_t*)0x7fff001fedce = t443;
    *(uint8_t*)0x7fff001fedcd = t444;
    *(uint8_t*)0x7fff001fedcc = t445;
    *(uint8_t*)0x7fff001fedcb = t446;
    *(uint8_t*)0x7fff001fedca = t447;
    *(uint8_t*)0x7fff001fedc9 = t448;
    *(uint64_t*)0x7fff001fedc8 = v7136;

    // 0x1816f2495: cmp r11, rcx
    *(bytes<0>*)<sym> = t449;

    // 0x1816f24a0: and ecx, ebx
    *(bytes<0>*)<sym> = t450;

    // 0x1816f24a5: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t451;
    *(uint8_t*)0x7fff001fee0e = t452;
    *(uint8_t*)0x7fff001fee0d = t453;
    *(uint8_t*)0x7fff001fee0c = t454;
    *(uint8_t*)0x7fff001fee0b = t455;
    *(uint8_t*)0x7fff001fee0a = t456;
    *(uint8_t*)0x7fff001fee09 = t457;
    *(uint64_t*)0x7fff001fee08 = v7421;

    // 0x1816f24d0: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v6895;

    // 0x1816f24df: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t458;
    *(uint8_t*)0x7fff001fed5e = t459;
    *(uint8_t*)0x7fff001fed5d = t460;
    *(uint8_t*)0x7fff001fed5c = t461;
    *(uint8_t*)0x7fff001fed5b = t462;
    *(uint8_t*)0x7fff001fed5a = t463;
    *(uint8_t*)0x7fff001fed59 = t464;
    *(uint64_t*)0x7fff001fed58 = v7477;

    // 0x1816f24ee: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t465;
    *(uint8_t*)0x7fff001fed4e = t466;
    *(uint8_t*)0x7fff001fed4d = t467;
    *(uint8_t*)0x7fff001fed4c = t468;
    *(uint8_t*)0x7fff001fed4b = t469;
    *(uint8_t*)0x7fff001fed4a = t470;
    *(uint8_t*)0x7fff001fed49 = t471;
    *(uint64_t*)0x7fff001fed48 = v7495;

    // 0x1816f250b: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t472;
    *(uint8_t*)0x7fff001fed3e = t473;
    *(uint8_t*)0x7fff001fed3d = t474;
    *(uint8_t*)0x7fff001fed3c = t475;
    *(uint8_t*)0x7fff001fed3b = t476;
    *(uint8_t*)0x7fff001fed3a = t477;
    *(uint8_t*)0x7fff001fed39 = t478;
    *(uint64_t*)0x7fff001fed38 = v7514;

    // 0x1816f2525: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t479;
    *(uint8_t*)0x7fff001fecfe = t480;
    *(uint8_t*)0x7fff001fecfd = t481;
    *(uint8_t*)0x7fff001fecfc = t482;
    *(uint8_t*)0x7fff001fecfb = t483;
    *(uint8_t*)0x7fff001fecfa = t484;
    *(uint8_t*)0x7fff001fecf9 = t485;
    *(uint64_t*)0x7fff001fecf8 = v7539;

    // 0x1816f2545: cmp rcx, 0x40
    *(bytes<0>*)<sym> = 0xff001ff000;

    // 0x1816f2554: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x65;
    *(uint8_t*)0x7fff001feda6 = 0xc3;
    *(uint8_t*)0x7fff001feda5 = 0x7a;
    *(uint8_t*)0x7fff001feda4 = 0x5f;
    *(uint8_t*)0x7fff001feda3 = 0x1f;
    *(uint8_t*)0x7fff001feda2 = 0x23;
    *(uint8_t*)0x7fff001feda1 = 0x57;
    *(uint64_t*)0x7fff001feda0 = v7591;

    // 0x1816f2560: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t486;
    *(uint8_t*)0x7fff001fee26 = t487;
    *(uint8_t*)0x7fff001fee25 = t488;
    *(uint8_t*)0x7fff001fee24 = t489;
    *(uint8_t*)0x7fff001fee23 = t490;
    *(uint8_t*)0x7fff001fee22 = t491;
    *(uint8_t*)0x7fff001fee21 = t492;
    *(uint64_t*)0x7fff001fee20 = v7604;

    // 0x1816f2569: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t493;
    *(uint8_t*)0x7fff001fee16 = t494;
    *(uint8_t*)0x7fff001fee15 = t495;
    *(uint8_t*)0x7fff001fee14 = t496;
    *(uint8_t*)0x7fff001fee13 = t497;
    *(uint8_t*)0x7fff001fee12 = t498;
    *(uint8_t*)0x7fff001fee11 = t499;
    *(uint64_t*)0x7fff001fee10 = v7617;

    // 0x1816f2572: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t500;
    *(uint8_t*)0x7fff001fed6e = t501;
    *(uint8_t*)0x7fff001fed6d = t502;
    *(uint8_t*)0x7fff001fed6c = t503;
    *(uint8_t*)0x7fff001fed6b = t504;
    *(uint8_t*)0x7fff001fed6a = t505;
    *(uint8_t*)0x7fff001fed69 = t506;
    *(uint64_t*)0x7fff001fed68 = v7630;

    // 0x1816f2589: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t507;
    *(uint8_t*)0x7fff001fed46 = t508;
    *(uint8_t*)0x7fff001fed45 = t509;
    *(uint8_t*)0x7fff001fed44 = t510;
    *(uint8_t*)0x7fff001fed43 = t511;
    *(uint8_t*)0x7fff001fed42 = t512;
    *(uint8_t*)0x7fff001fed41 = t513;
    *(uint64_t*)0x7fff001fed40 = v7645;

    // 0x1816f2598: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t514;
    *(uint8_t*)0x7fff001fed36 = t515;
    *(uint8_t*)0x7fff001fed35 = t516;
    *(uint8_t*)0x7fff001fed34 = t517;
    *(uint8_t*)0x7fff001fed33 = t518;
    *(uint8_t*)0x7fff001fed32 = t519;
    *(uint8_t*)0x7fff001fed31 = t520;
    *(uint64_t*)0x7fff001fed30 = v7658;

    // 0x1816f25a7: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7671;

    // 0x1816f25b6: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7684;

    // 0x1816f25bd: movdqu xmmword ptr [rax + rdi], xmm0
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint8_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint128_t*)0x7fff001ff050 = 0x0;

    // 0x1816f25de: movdqu xmmword ptr [rcx + r8], xmm0
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint8_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint128_t*)0x7fff001ff040 = 0x0;

    // 0x1816f25eb: cmp rcx, 0x30
    *(bytes<0>*)<sym> = 0xff001ff000;

    // 0x1816f25fa: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v7799;

    // 0x1816f2618: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t521;
    *(uint8_t*)0x7fff001fed7e = t522;
    *(uint8_t*)0x7fff001fed7d = t523;
    *(uint8_t*)0x7fff001fed7c = t524;
    *(uint8_t*)0x7fff001fed7b = t525;
    *(uint8_t*)0x7fff001fed7a = t526;
    *(uint8_t*)0x7fff001fed79 = t527;
    *(uint64_t*)0x7fff001fed78 = v7643;

    // 0x1816f2623: cmp rcx, 0x18
    *(bytes<0>*)<sym> = t528;

    // 0x1816f2627: adc edx, 0
    *(bytes<0>*)<sym> = t529;

    // 0x1816f262a: movdqu xmmword ptr [rdi + r14], xmm0
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint128_t*)0x7fff001ff030 = 0x0;

    // 0x1816f2651: cmp r13, r8
    *(bytes<0>*)<sym> = 0xa1abd438445900b5;

    // 0x1816f2658: mov dword ptr [rbp - 0x34], r11d
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint32_t*)0x7fff001fedfc = 0x1;

    // 0x1816f2669: cmp r13, r8
    *(bytes<0>*)<sym> = 0xa1abd438445900b6;

    // 0x1816f2673: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7973;

    // 0x1816f26b1: cmp r13, r8
    *(bytes<0>*)<sym> = 0x8a48d827ca90366e;

    // 0x1816f26b8: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8068;

    // 0x1816f26dd: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8129;

    // 0x1816f2717: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t530;
    *(uint8_t*)0x7fff001fed56 = t531;
    *(uint8_t*)0x7fff001fed55 = t532;
    *(uint8_t*)0x7fff001fed54 = t533;
    *(uint8_t*)0x7fff001fed53 = t534;
    *(uint8_t*)0x7fff001fed52 = t535;
    *(uint8_t*)0x7fff001fed51 = t536;
    *(uint64_t*)0x7fff001fed50 = v8195;

    // 0x1816f27a5: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8354;

    // 0x1816f27bd: cmp r8, rcx
    *(bytes<0>*)<sym> = t537;

    // 0x1816f27c4: mov byte ptr [rbp - 4], r10b
    *(uint8_t*)0x7fff001fee2c = t538;
    *(uint8_t*)0x7fff001fee2c = t538;

    // 0x1816f2801: cmp r9, rcx
    *(bytes<0>*)<sym> = t539;

    // 0x1816f2808: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = t540;
    *(uint8_t*)0x7fff001fee2d = t540;

    // 0x1816f2845: cmp r9, rcx
    *(bytes<0>*)<sym> = t541;

    // 0x1816f284c: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = t542;
    *(uint8_t*)0x7fff001fee2e = t542;

    // 0x1816f287f: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t543;
    *(uint8_t*)0x7fff001fed66 = t544;
    *(uint8_t*)0x7fff001fed65 = t545;
    *(uint8_t*)0x7fff001fed64 = t546;
    *(uint8_t*)0x7fff001fed63 = t547;
    *(uint8_t*)0x7fff001fed62 = t548;
    *(uint8_t*)0x7fff001fed61 = t549;
    *(uint64_t*)0x7fff001fed60 = v8593;

    // 0x1816f289c: mov ecx, r14d
    *(bytes<0>*)<sym> = t550;

    // 0x1816f28a5: movzx ecx, cl
    *(bytes<0>*)<sym> = t551;
    *(bytes<0>*)<sym> = t552;

    // 0x1816f28ab: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8660;

    // 0x1816f2917: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x50;
    *(uint8_t*)0x7fff001fedf6 = 0x80;
    *(uint8_t*)0x7fff001fedf5 = 0xdb;
    *(uint8_t*)0x7fff001fedf4 = 0x49;
    *(uint8_t*)0x7fff001fedf3 = 0x86;
    *(uint8_t*)0x7fff001fedf2 = 0xc7;
    *(uint8_t*)0x7fff001fedf1 = 0x3b;
    *(uint64_t*)0x7fff001fedf0 = v8342;

    // 0x1816f2931: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8828;

    // 0x1816f2948: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xb4cee76e7e8175ce;

    // 0x1816f2951: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1816f2990: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xd24e87716b200d6a;

    // 0x1816f2997: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1816f29a8: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8884;

    // 0x1816f29e5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd629ecbb86b27b97;

    // 0x1816f29ef: mov dword ptr [rbp - 0x2c], esi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x1816f2b49: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9458;

    // 0x1816f2b86: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t553;
    *(uint8_t*)0x7fff001fed96 = t554;
    *(uint8_t*)0x7fff001fed95 = t555;
    *(uint8_t*)0x7fff001fed94 = t556;
    *(uint8_t*)0x7fff001fed93 = t557;
    *(uint8_t*)0x7fff001fed92 = t558;
    *(uint8_t*)0x7fff001fed91 = t559;
    *(uint64_t*)0x7fff001fed90 = v9542;

    // 0x1816f2bc6: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9632;

    // 0x1816f2bd7: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t560;
    *(uint8_t*)0x7fff001fee26 = t561;
    *(uint8_t*)0x7fff001fee25 = t562;
    *(uint8_t*)0x7fff001fee24 = t563;
    *(uint8_t*)0x7fff001fee23 = t564;
    *(uint8_t*)0x7fff001fee22 = t565;
    *(uint8_t*)0x7fff001fee21 = t566;
    *(uint64_t*)0x7fff001fee20 = v9654;

    // 0x1816f2be9: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9687;

    // 0x1816f2c24: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9757;

    // 0x1816f2c2f: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t567;
    *(uint8_t*)0x7fff001fee46 = t568;
    *(uint8_t*)0x7fff001fee45 = t569;
    *(uint8_t*)0x7fff001fee44 = t570;
    *(uint8_t*)0x7fff001fee43 = t571;
    *(uint8_t*)0x7fff001fee42 = t572;
    *(uint8_t*)0x7fff001fee41 = t573;
    *(uint64_t*)0x7fff001fee40 = v9662;

    // 0x1816f2c33: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x7f;
    *(uint8_t*)0x7fff001fee7c = 0xff;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x1f;
    *(uint8_t*)0x7fff001fee79 = 0xf0;
    *(uint64_t*)0x7fff001fee78 = v9745;

    // 0x1816f2c5f: and r9d, edx
    *(bytes<0>*)<sym> = t574;

    // 0x1816f2c9f: mov qword ptr [r12 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t575;
    *(uint8_t*)0x7fff001feebe = t576;
    *(uint8_t*)0x7fff001feebd = t577;
    *(uint8_t*)0x7fff001feebc = t578;
    *(uint8_t*)0x7fff001feebb = t579;
    *(uint8_t*)0x7fff001feeba = t580;
    *(uint8_t*)0x7fff001feeb9 = t581;
    *(uint64_t*)0x7fff001feeb8 = v9916;

    // 0x1816f2d03: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x3;
    *(uint64_t*)0x7fff001feec0 = v10052;

    // 0x1816f2d38: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t582;
    *(uint8_t*)0x7fff001feefe = t583;
    *(uint8_t*)0x7fff001feefd = t584;
    *(uint8_t*)0x7fff001feefc = t585;
    *(uint8_t*)0x7fff001feefb = t586;
    *(uint8_t*)0x7fff001feefa = t587;
    *(uint8_t*)0x7fff001feef9 = t588;
    *(uint64_t*)0x7fff001feef8 = v10096;

    // 0x1816f2d89: mov qword ptr [r12 + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v10168;

    // 0x1816f2d9c: mov qword ptr [r12 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t589;
    *(uint8_t*)0x7fff001fef0e = t590;
    *(uint8_t*)0x7fff001fef0d = t591;
    *(uint8_t*)0x7fff001fef0c = t592;
    *(uint8_t*)0x7fff001fef0b = t593;
    *(uint8_t*)0x7fff001fef0a = t594;
    *(uint8_t*)0x7fff001fef09 = t595;
    *(uint64_t*)0x7fff001fef08 = v10191;

    // 0x1816f2dc6: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10249;

    // 0x1816f2e59: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t596;
    *(uint8_t*)0x7fff001fefbe = t597;
    *(uint8_t*)0x7fff001fefbd = t598;
    *(uint8_t*)0x7fff001fefbc = t599;
    *(uint8_t*)0x7fff001fefbb = t600;
    *(uint8_t*)0x7fff001fefba = t601;
    *(uint8_t*)0x7fff001fefb9 = t602;
    *(uint64_t*)0x7fff001fefb8 = v10411;

    // 0x1816f2e9c: movzx ecx, al
    *(bytes<0>*)<sym> = t603;
    *(bytes<0>*)<sym> = t604;

    // 0x1816f2eee: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v10607;

    // 0x1816f2ef6: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v10615;

    // 0x1816f2f77: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t605;
    *(uint8_t*)0x7fff001fefde = t606;
    *(uint8_t*)0x7fff001fefdd = t607;
    *(uint8_t*)0x7fff001fefdc = t608;
    *(uint8_t*)0x7fff001fefdb = t609;
    *(uint8_t*)0x7fff001fefda = t610;
    *(uint8_t*)0x7fff001fefd9 = t611;
    *(uint64_t*)0x7fff001fefd8 = v10755;

    // 0x180407a6c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x7a;
    *(uint64_t*)0x7fff001fee38 = 0x180407a71;

    // 0x180407a79: call qword ptr [rax + 0x40]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x7a;
    *(uint64_t*)0x7fff001feff8 = 0x180407a7c;

    // 0x1268: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
