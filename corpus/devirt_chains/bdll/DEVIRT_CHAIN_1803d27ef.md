# Devirtualized pseudocode — chain bdll_1803d27ef

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d27ef` |
| seed | `0x3c3efb5471c8058f` |
| insns_emulated | `3937` |
| expected_insns | `1307` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd019f262c5cd9dfb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1290 |
| raw mem_writes | 6336 |
| stmts after lifting | 2704 |
| constant-only writes before fold | 1343 |
| constant-only writes after fold  | 1343 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 798 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.72 |

## Final register state (meta.final_regs)

```
   rax = 0xd019f262c5cd8a6d
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0xd34dfc384ff81fc3
   rsp = 0x7fff001fef68
   rip = 0xd019f262c5cd9dfd
```

## CSE common sub-expressions

```
    t1 = (v3058 ^ v3028)
    t2 = (v3421 * v3045)
    t3 = (v3524 * v2989)
    t4 = zext<?>(v3618)
    t5 = zext<?>(v3621)
    t6 = zext<?>(v3629)
    t7 = zext<?>(v3638)
    t8 = zext<?>(v3643)
    t9 = zext<?>(v3651)
   t10 = zext<?>(v3660)
   t11 = zext<?>(v3669)
   t12 = zext<?>(v3678)
   t13 = (v3686 >> 0x17)
   t14 = (v3695 >> 0x16)
   t15 = zext<?>(v3704)
   t16 = concat(0x0, ((v3721 == 1) ? 0x1 : 0x0))
   t17 = concat(0x0, (((~(v3738) & ~(v3742)) == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v3746)
   t19 = zext<?>(v3757)
   t20 = zext<?>(v3762)
   t21 = zext<?>(v3770)
   t22 = zext<?>(v3779)
   t23 = zext<?>(v3788)
   t24 = (v3780 << 0x17)
   t25 = (v3679 | v3796)
   t26 = (v3832 >> 0x2e)
   t27 = (v3616 >> 0x2d)
   t28 = zext<?>(v3848)
   t29 = concat(0x0, ((v3865 == 1) ? 0x1 : 0x0))
   t30 = concat(0x0, ((v3885 == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v3889)
   t32 = zext<?>(v3897)
   t33 = concat(0x0, (((~(v3914) & ~(v3918)) == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v3929)
   t35 = concat(0x0, ((v3935 == 1) ? 0x1 : 0x0))
   t36 = zext<?>(v3939)
   t37 = zext<?>(v3947)
   t38 = zext<?>(v3955)
   t39 = zext<?>(v3964)
   t40 = zext<?>(v3973)
   t41 = (v3982 & v3803)
   t42 = zext<?>(v3991)
   t43 = (v3992 << 0x2e)
   t44 = (v3984 | v4000)
   t45 = (v5205 ^ v5201)
   t46 = (v5207 * v5201)
   t47 = (v5218 >> 0x3c)
   t48 = (v5227 >> 0x20)
   t49 = (v5229 >> (zext<64>(extract<7:0>(v5220)) & 0x3f))
   t50 = (v5236 ^ v5214)
   t51 = (v5252 ^ v5250)
   t52 = (v5256 * v5250)
   t53 = (v5267 >> 0x3c)
   t54 = (v5276 >> 0x20)
   t55 = (v5278 >> (zext<64>(extract<7:0>(v5269)) & 0x3f))
   t56 = (v5243 * v5201)
   t57 = (v5285 ^ v5263)
   t58 = (v5296 * v5250)
   t59 = (v5303 ^ v5292)
   t60 = (v5316 ^ v5314)
   t61 = (v5318 * v5314)
   t62 = (v5329 >> 0x3c)
   t63 = (v5338 >> 0x20)
   t64 = (v5340 >> (zext<64>(extract<7:0>(v5331)) & 0x3f))
   t65 = (v5354 ^ v5307)
   t66 = (v5347 ^ v5325)
   t67 = (v5363 * v5314)
   t68 = (v5370 ^ v5292)
   t69 = (v5381 ^ v5374)
   t70 = (v5383 | v5356)
   t71 = (v5399 ^ v5397)
   t72 = (v5401 * v5397)
   t73 = (v5412 >> 0x3c)
   t74 = (v5421 >> 0x20)
   t75 = (v5423 >> (zext<64>(extract<7:0>(v5414)) & 0x3f))
   t76 = (v5430 ^ v5408)
   t77 = (v5437 * v5397)
   t78 = (v5444 ^ v5292)
   t79 = (v5455 ^ v5448)
   t80 = (v5457 | v5390)
   t81 = concat(0x0, ((v5476 == 0) ? 0x1 : 0x0))
   t82 = zext<?>(v5624)
   t83 = (v5754 ^ v5750)
   t84 = (v5756 * v5750)
   t85 = (v5767 >> 0x3c)
   t86 = (v5776 >> 0x20)
   t87 = (v5778 >> (zext<64>(extract<7:0>(v5769)) & 0x3f))
   t88 = (v5785 ^ v5763)
   t89 = (v5808 * v5750)
   t90 = (v5821 ^ v5819)
   t91 = (v5825 * v5819)
   t92 = (v5836 >> 0x3c)
   t93 = (v5845 >> 0x20)
   t94 = (v5847 >> (zext<64>(extract<7:0>(v5838)) & 0x3f))
   t95 = (v5854 ^ v5832)
   t96 = (v5861 * v5819)
   t97 = (v5868 ^ v5815)
   t98 = (v5879 ^ v5872)
   t99 = (v5890 ^ v5888)
  t100 = (v5894 * v5888)
  t101 = (v5905 >> 0x3c)
  t102 = (v5914 >> 0x20)
  t103 = (v5916 >> (zext<64>(extract<7:0>(v5907)) & 0x3f))
  t104 = (v5923 ^ v5901)
  t105 = (v5930 * v5888)
  t106 = (v5937 ^ v5815)
  t107 = (v5948 ^ v5941)
  t108 = zext<?>(v5959)
  t109 = (v5193 * v5960)
  t110 = (v6017 - v5978)
  t111 = (v5957 | v5881)
  t112 = concat(0x8e841b, ((v6036 == 1) ? 0x1 : 0x0))
  t113 = (v6053 ^ v6051)
  t114 = (v6055 * v6051)
  t115 = (v6066 >> 0x3c)
  t116 = (v6075 >> 0x20)
  t117 = (v6077 >> (zext<64>(extract<7:0>(v6068)) & 0x3f))
  t118 = (v6084 ^ v6062)
  t119 = (v6091 * v6051)
  t120 = (v6098 ^ v5815)
  t121 = (v6116 ^ v6109)
  t122 = concat(0x0, ((v6130 == 1) ? 0x1 : 0x0))
  t123 = (v6149 ^ v6147)
  t124 = (v6151 * v6147)
  t125 = (v6162 >> 0x3c)
  t126 = (v6171 >> 0x20)
  t127 = (v6173 >> (zext<64>(extract<7:0>(v6164)) & 0x3f))
  t128 = (v6180 ^ v6158)
  t129 = (v6207 * v6147)
  t130 = (v6214 ^ v5815)
  t131 = (v6218 - v6225)
  t132 = (v6241 + v6233)
  t133 = (v6265 ^ v6263)
  t134 = (v6267 * v6263)
  t135 = (v6278 >> 0x3c)
  t136 = (v6287 >> 0x20)
  t137 = (v6289 >> (zext<64>(extract<7:0>(v6280)) & 0x3f))
  t138 = (v6296 ^ v6274)
  t139 = (v6312 ^ v6310)
  t140 = (v6314 * v6310)
  t141 = (v6325 >> 0x3c)
  t142 = (v6334 >> 0x20)
  t143 = (v6336 >> (zext<64>(extract<7:0>(v6327)) & 0x3f))
  t144 = (v6303 * v6263)
  t145 = (v6343 ^ v6321)
  t146 = (v6354 * v6310)
  t147 = (v6361 ^ v6350)
  t148 = (v6374 ^ v6372)
  t149 = (v6376 * v6372)
  t150 = (v6387 >> 0x3c)
  t151 = (v6396 >> 0x20)
  t152 = (v6398 >> (zext<64>(extract<7:0>(v6389)) & 0x3f))
  t153 = (v6412 ^ v6365)
  t154 = (v6405 ^ v6383)
  t155 = (v6421 * v6372)
  t156 = (v6428 ^ v6350)
  t157 = (v6439 ^ v6432)
  t158 = (v6441 | v6414)
  t159 = (v6457 ^ v6455)
  t160 = (v6461 * v6455)
  t161 = (v6472 >> 0x3c)
  t162 = (v6481 >> 0x20)
  t163 = (v6483 >> (zext<64>(extract<7:0>(v6474)) & 0x3f))
  t164 = (v6490 ^ v6468)
  t165 = (v6497 * v6455)
  t166 = (v6504 ^ v6350)
  t167 = (v6515 ^ v6508)
  t168 = (v6535 - v6255)
  t169 = (v6517 | v6448)
  t170 = concat(0x0, ((v6574 == 1) ? 0x1 : 0x0))
  t171 = (v6602 ^ v6600)
  t172 = (v6604 * v6600)
  t173 = (v6615 >> 0x3c)
  t174 = (v6624 >> 0x20)
  t175 = (v6626 >> (zext<64>(extract<7:0>(v6617)) & 0x3f))
  t176 = (v6633 ^ v6611)
  t177 = (v6640 * v6600)
  t178 = (v6647 ^ v6350)
  t179 = (v6669 - v6255)
  t180 = (v6687 + v6679)
  t181 = concat(extract<63:8>(v5892), 0x0)
  t182 = (v6880 - v6872)
  t183 = (v7103 ^ v7099)
  t184 = (v7105 * v7099)
  t185 = (v7116 >> 0x3c)
  t186 = (v7125 >> 0x20)
  t187 = (v7127 >> (zext<64>(extract<7:0>(v7118)) & 0x3f))
  t188 = (v7134 ^ v7112)
  t189 = (v7150 ^ v7148)
  t190 = (v7152 * v7148)
  t191 = (v7163 >> 0x3c)
  t192 = (v7172 >> 0x20)
  t193 = (v7174 >> (zext<64>(extract<7:0>(v7165)) & 0x3f))
  t194 = (v7141 * v7099)
  t195 = (v7181 ^ v7159)
  t196 = (v7192 * v7148)
  t197 = (v7199 ^ v7188)
  t198 = (v7212 ^ v7210)
  t199 = (v7214 * v7210)
  t200 = (v7225 >> 0x3c)
  t201 = (v7234 >> 0x20)
  t202 = (v7236 >> (zext<64>(extract<7:0>(v7227)) & 0x3f))
  t203 = (v7250 ^ v7203)
  t204 = (v7243 ^ v7221)
  t205 = (v7259 * v7210)
  t206 = (v7266 ^ v7188)
  t207 = (v7277 ^ v7270)
  t208 = (v7279 | v7252)
  t209 = (v7101 ^ v7293)
  t210 = (v7295 * v7293)
  t211 = (v7306 >> 0x3c)
  t212 = (v7315 >> 0x20)
  t213 = (v7317 >> (zext<64>(extract<7:0>(v7308)) & 0x3f))
  t214 = (v7324 ^ v7302)
  t215 = (v7331 * v7293)
  t216 = (v7338 ^ v7188)
  t217 = (v7349 ^ v7342)
  t218 = (v7351 | v7286)
  t219 = concat(extract<63:8>(v7286), ((v7363 == 0) ? 0x1 : 0x0))
  t220 = (v7450 - v6255)
  t221 = (v7489 + v7481)
  t222 = (v6872 + v2792)
  t223 = (v7515 + v7507)
  t224 = (v7563 + v7570)
  t225 = (v7589 - v7572)
  t226 = (v7591 + v7582)
  t227 = (v7607 - v7572)
  t228 = (v7609 + v7617)
  t229 = (v7629 * v7619)
  t230 = (v7599 - v7631)
  t231 = (v7643 + v7635)
  t232 = (v7664 ^ v3616)
  t233 = (v7678 - v7572)
  t234 = (v7685 - v7631)
  t235 = (v7619 - v7701)
  t236 = (v7752 + v7617)
  t237 = (v7572 + v7701)
  t238 = (v7814 + v7806)
  t239 = (v8003 - v7996)
  t240 = (v8013 * v8005)
  t241 = (v7996 + v8015)
  t242 = (v8021 - v8028)
  t243 = (v8044 + v8036)
  t244 = (v8005 - v8058)
  t245 = (v8074 - v8028)
  t246 = (v8094 - v8028)
  t247 = (v8186 - v8092)
  t248 = (v8198 * v8190)
  t249 = (v8188 + v8200)
  t250 = (v8214 - v8204)
  t251 = (v8216 + v3398)
  t252 = (v8236 - v8204)
  t253 = (v8190 - v8258)
  t254 = -(v8204)
  t255 = (v8396 | v6031)
  t256 = concat(extract<63:8>(v8348), ((v8403 == 0) ? 0x1 : 0x0))
  t257 = concat(extract<63:8>(v8348), (((v8403 == 0) ? 0x1 : 0x0) | 0x1))
  t258 = zext<?>(v8463)
  t259 = zext<?>(v8468)
  t260 = (v8476 * v2989)
  t261 = (v8478 * v8504)
  t262 = (v8511 + v3526)
  t263 = (v8554 * v8504)
  t264 = (v8558 + v8212)
  t265 = (v8594 ^ v3616)
  t266 = (v8609 - v8602)
  t267 = (v8619 * v8621)
  t268 = (v8638 * v8621)
  t269 = (v8621 * v8611)
  t270 = (v8648 - v8602)
  t271 = (v8644 + v8602)
  t272 = (v8650 - v8644)
  t273 = (v8611 - v8644)
  t274 = (v8750 - v8743)
  t275 = (v8760 + v8752)
  t276 = (v8792 - v8788)
  t277 = (v8808 + v8800)
  t278 = concat(extract<63:8>(v8800), 0x1)
  t279 = concat(extract<63:8>(v8800), 0xad)
  t280 = zext<?>(v8829)
  t281 = concat(extract<63:8>(v8684), 0x1)
  t282 = zext<?>(v8848)
  t283 = zext<?>(v8856)
  t284 = concat(0x0, ((v6574 == 0) ? 0x1 : 0x0))
  t285 = concat(0x0, (((v6574 == 0) ? 0x1 : 0x0) | 0x1))
  t286 = zext<?>(v8874)
  t287 = zext<?>(v8877)
  t288 = zext<?>(v8885)
  t289 = zext<?>(v8893)
  t290 = (v8901 + v8640)
  t291 = (v8923 + v8915)
  t292 = (v8945 + v8937)
  t293 = (v8969 + v8961)
  t294 = (v8993 + v8985)
  t295 = (v8762 - v8788)
  t296 = (v8788 + v8743)
  t297 = (v9074 + v9066)
  t298 = (v9105 - v9107)
  t299 = (v9013 * v9109)
  t300 = (v9117 + v9107)
  t301 = (v9167 - v9169)
  t302 = (v9179 + v9169)
  t303 = (v9260 * v3045)
  t304 = (v9262 * v8504)
  t305 = (v9266 + v3423)
  t306 = (v9289 + v6651)
  t307 = (v9334 + v2831)
  t308 = (v9384 + v9376)
  t309 = (v9386 + v7540)
  t310 = (v9628 * v9626)
  t311 = (v9634 >> 0x20)
  t312 = (v9643 >> 0x3c)
  t313 = (v9636 >> (zext<64>(extract<7:0>(v9645)) & 0x3f))
  t314 = (v9652 ^ v9630)
  t315 = (v9663 * v9626)
  t316 = (v9672 ^ v9610)
  t317 = (v9670 * v9676)
  t318 = (v9661 ^ v9610)
  t319 = (v9706 ^ v9702)
  t320 = (v9659 * v9676)
  t321 = (v9618 ^ v9610)
  t322 = (v9724 ^ v9720)
  t323 = (v9616 * v9676)
  t324 = (v9738 ^ v9614)
  t325 = (v9624 * v9676)
  t326 = -(v9749)
  t327 = (v9765 * v9676)
  t328 = -(v9767)
  t329 = (v9783 * v9676)
  t330 = -(v9785)
  t331 = (v9622 * v9676)
  t332 = -(v9801)
  t333 = (v9620 * v9676)
  t334 = (v9821 - v9817)
  t335 = extract<63:56>(v2059)
  t336 = extract<55:48>(v2059)
  t337 = extract<47:40>(v2059)
  t338 = extract<39:32>(v2059)
  t339 = extract<31:24>(v2059)
  t340 = extract<23:16>(v2059)
  t341 = extract<15:8>(v2059)
  t342 = extract<63:56>(v2050)
  t343 = extract<55:48>(v2050)
  t344 = extract<47:40>(v2050)
  t345 = extract<39:32>(v2050)
  t346 = extract<31:24>(v2050)
  t347 = extract<23:16>(v2050)
  t348 = extract<15:8>(v2050)
  t349 = extract<63:56>(v2056)
  t350 = extract<55:48>(v2056)
  t351 = extract<47:40>(v2056)
  t352 = extract<39:32>(v2056)
  t353 = extract<31:24>(v2056)
  t354 = extract<23:16>(v2056)
  t355 = extract<15:8>(v2056)
  t356 = extract<63:56>(v2048)
  t357 = extract<55:48>(v2048)
  t358 = extract<47:40>(v2048)
  t359 = extract<39:32>(v2048)
  t360 = extract<31:24>(v2048)
  t361 = extract<23:16>(v2048)
  t362 = extract<15:8>(v2048)
  t363 = extract<63:56>(v2049)
  t364 = extract<55:48>(v2049)
  t365 = extract<47:40>(v2049)
  t366 = extract<39:32>(v2049)
  t367 = extract<31:24>(v2049)
  t368 = extract<23:16>(v2049)
  t369 = extract<15:8>(v2049)
  t370 = extract<63:56>(v2055)
  t371 = extract<55:48>(v2055)
  t372 = extract<47:40>(v2055)
  t373 = extract<39:32>(v2055)
  t374 = extract<31:24>(v2055)
  t375 = extract<23:16>(v2055)
  t376 = extract<15:8>(v2055)
  t377 = extract<63:56>(v2054)
  t378 = extract<55:48>(v2054)
  t379 = extract<47:40>(v2054)
  t380 = extract<39:32>(v2054)
  t381 = extract<31:24>(v2054)
  t382 = extract<23:16>(v2054)
  t383 = extract<15:8>(v2054)
  t384 = extract<63:56>(v2051)
  t385 = extract<55:48>(v2051)
  t386 = extract<47:40>(v2051)
  t387 = extract<39:32>(v2051)
  t388 = extract<31:24>(v2051)
  t389 = extract<23:16>(v2051)
  t390 = extract<15:8>(v2051)
  t391 = extract<63:56>(v2247)
  t392 = extract<55:48>(v2247)
  t393 = extract<47:40>(v2247)
  t394 = extract<39:32>(v2247)
  t395 = extract<31:24>(v2247)
  t396 = extract<23:16>(v2247)
  t397 = extract<15:8>(v2247)
  t398 = extract<63:56>(v2058)
  t399 = extract<55:48>(v2058)
  t400 = extract<47:40>(v2058)
  t401 = extract<39:32>(v2058)
  t402 = extract<31:24>(v2058)
  t403 = extract<23:16>(v2058)
  t404 = extract<15:8>(v2058)
  t405 = extract<63:56>(v2053)
  t406 = extract<55:48>(v2053)
  t407 = extract<47:40>(v2053)
  t408 = extract<39:32>(v2053)
  t409 = extract<31:24>(v2053)
  t410 = extract<23:16>(v2053)
  t411 = extract<15:8>(v2053)
  t412 = extract<63:56>(v2057)
  t413 = extract<55:48>(v2057)
  t414 = extract<47:40>(v2057)
  t415 = extract<39:32>(v2057)
  t416 = extract<31:24>(v2057)
  t417 = extract<23:16>(v2057)
  t418 = extract<15:8>(v2057)
  t419 = extract<63:56>(v2805)
  t420 = extract<55:48>(v2805)
  t421 = extract<47:40>(v2805)
  t422 = extract<39:32>(v2805)
  t423 = extract<31:24>(v2805)
  t424 = extract<23:16>(v2805)
  t425 = extract<15:8>(v2805)
  t426 = extract<63:56>(v2818)
  t427 = extract<55:48>(v2818)
  t428 = extract<47:40>(v2818)
  t429 = extract<39:32>(v2818)
  t430 = extract<31:24>(v2818)
  t431 = extract<23:16>(v2818)
  t432 = extract<15:8>(v2818)
  t433 = extract<63:56>(v2951)
  t434 = extract<55:48>(v2951)
  t435 = extract<47:40>(v2951)
  t436 = extract<39:32>(v2951)
  t437 = extract<31:24>(v2951)
  t438 = extract<23:16>(v2951)
  t439 = extract<15:8>(v2951)
  t440 = extract<63:56>(v2976)
  t441 = extract<55:48>(v2976)
  t442 = extract<47:40>(v2976)
  t443 = extract<39:32>(v2976)
  t444 = extract<31:24>(v2976)
  t445 = extract<23:16>(v2976)
  t446 = extract<15:8>(v2976)
  t447 = extract<63:56>(v2989)
  t448 = extract<55:48>(v2989)
  t449 = extract<47:40>(v2989)
  t450 = extract<39:32>(v2989)
  t451 = extract<31:24>(v2989)
  t452 = extract<23:16>(v2989)
  t453 = extract<15:8>(v2989)
  t454 = extract<63:56>(v3002)
  t455 = extract<55:48>(v3002)
  t456 = extract<47:40>(v3002)
  t457 = extract<39:32>(v3002)
  t458 = extract<31:24>(v3002)
  t459 = extract<23:16>(v3002)
  t460 = extract<15:8>(v3002)
  t461 = extract<63:56>(v3015)
  t462 = extract<55:48>(v3015)
  t463 = extract<47:40>(v3015)
  t464 = extract<39:32>(v3015)
  t465 = extract<31:24>(v3015)
  t466 = extract<23:16>(v3015)
  t467 = extract<15:8>(v3015)
  t468 = extract<63:56>(v3030)
  t469 = extract<55:48>(v3030)
  t470 = extract<47:40>(v3030)
  t471 = extract<39:32>(v3030)
  t472 = extract<31:24>(v3030)
  t473 = extract<23:16>(v3030)
  t474 = extract<15:8>(v3030)
  t475 = extract<63:56>(v3045)
  t476 = extract<55:48>(v3045)
  t477 = extract<47:40>(v3045)
  t478 = extract<39:32>(v3045)
  t479 = extract<31:24>(v3045)
  t480 = extract<23:16>(v3045)
  t481 = extract<15:8>(v3045)
  t482 = extract<63:56>(v3075)
  t483 = extract<55:48>(v3075)
  t484 = extract<47:40>(v3075)
  t485 = extract<39:32>(v3075)
  t486 = extract<31:24>(v3075)
  t487 = extract<23:16>(v3075)
  t488 = extract<15:8>(v3075)
  t489 = extract<63:56>(v3423)
  t490 = extract<55:48>(v3423)
  t491 = extract<47:40>(v3423)
  t492 = extract<39:32>(v3423)
  t493 = extract<31:24>(v3423)
  t494 = extract<23:16>(v3423)
  t495 = extract<15:8>(v3423)
  t496 = extract<31:0>(v3423)
  t497 = extract<63:56>(v3526)
  t498 = extract<55:48>(v3526)
  t499 = extract<47:40>(v3526)
  t500 = extract<39:32>(v3526)
  t501 = extract<31:24>(v3526)
  t502 = extract<23:16>(v3526)
  t503 = extract<15:8>(v3526)
  t504 = extract<31:0>(v3616)
  t505 = (v3618 & 0x11107e)
  t506 = (v3621 + v3621)
  t507 = extract<31:0>((v3028 + v3614))
  t508 = (v3638 & 0x7fffff)
  t509 = -(v3629)
  t510 = (v3651 + extract<31:0>(v3028))
  t511 = (v3660 + 0x11107e)
  t512 = (v3669 & 0x7fffff)
  t513 = (extract<31:0>(v3697) & 0x3616a)
  t514 = (v3643 - 0x11107e)
  t515 = (v3678 - v3643)
  t516 = (extract<31:0>(v3688) + extract<31:0>(v3727))
  t517 = extract<31:0>((v3747 + v3755))
  t518 = (v3757 & 0x7fffff)
  t519 = (v3757 - v3704)
  t520 = (v3770 - extract<31:0>(v3744))
  t521 = (0x7fffff & v3779)
  t522 = extract<63:56>(v3616)
  t523 = extract<55:48>(v3616)
  t524 = extract<47:40>(v3616)
  t525 = extract<39:32>(v3616)
  t526 = extract<31:24>(v3616)
  t527 = extract<23:16>(v3616)
  t528 = extract<15:8>(v3616)
  t529 = (extract<31:0>(v3841) & 0x2711f)
  t530 = (v3762 - 0x41b0b5)
  t531 = (v3746 & 0x7fffff)
  t532 = (extract<31:0>(v3887) & extract<31:0>(v3727))
  t533 = (v3889 | extract<31:0>(v3871))
  t534 = (v3788 - v3762)
  t535 = (v3704 | extract<31:0>(v3744))
  t536 = (extract<31:0>(v3937) & extract<31:0>(v3744))
  t537 = (v3939 | extract<31:0>(v3920))
  t538 = (v3947 + v3848)
  t539 = (v3897 + extract<31:0>(v3834))
  t540 = (v3964 - v3955)
  t541 = (v3973 + 0x3388f)
  t542 = extract<63:56>(v4007)
  t543 = extract<55:48>(v4007)
  t544 = extract<47:40>(v4007)
  t545 = extract<39:32>(v4007)
  t546 = extract<31:24>(v4007)
  t547 = extract<23:16>(v4007)
  t548 = extract<15:8>(v4007)
  t549 = ((v5476 == 0) ? 0x1 : 0x0)
  t550 = extract<31:0>(v5478)
  t551 = (0x1 & extract<31:0>(v5478))
  t552 = extract<63:56>(v4014)
  t553 = extract<55:48>(v4014)
  t554 = extract<47:40>(v4014)
  t555 = extract<39:32>(v4014)
  t556 = extract<31:24>(v4014)
  t557 = extract<23:16>(v4014)
  t558 = extract<15:8>(v4014)
  t559 = (v5624 & 0x1)
  t560 = extract<63:56>(v5960)
  t561 = extract<55:48>(v5960)
  t562 = extract<47:40>(v5960)
  t563 = extract<39:32>(v5960)
  t564 = extract<31:24>(v5959)
  t565 = extract<23:16>(v5959)
  t566 = extract<15:8>(v5959)
  t567 = extract<63:56>(v6031)
  t568 = extract<55:48>(v6031)
  t569 = extract<47:40>(v6031)
  t570 = extract<39:32>(v6031)
  t571 = extract<31:24>(v6031)
  t572 = extract<23:16>(v6031)
  t573 = extract<15:8>(v6031)
  t574 = extract<63:56>(v6125)
  t575 = extract<55:48>(v6125)
  t576 = extract<47:40>(v6125)
  t577 = extract<39:32>(v6125)
  t578 = extract<31:24>(v6125)
  t579 = extract<23:16>(v6125)
  t580 = extract<15:8>(v6125)
  t581 = ((v6574 == 0) ? 0x1 : 0x0)
  t582 = extract<63:56>(v6651)
  t583 = extract<55:48>(v6651)
  t584 = extract<47:40>(v6651)
  t585 = extract<39:32>(v6651)
  t586 = extract<31:24>(v6651)
  t587 = extract<23:16>(v6651)
  t588 = extract<15:8>(v6651)
  t589 = extract<63:56>(v7540)
  t590 = extract<55:48>(v7540)
  t591 = extract<47:40>(v7540)
  t592 = extract<39:32>(v7540)
  t593 = extract<31:24>(v7540)
  t594 = extract<23:16>(v7540)
  t595 = extract<15:8>(v7540)
  t596 = extract<63:56>(v8407)
  t597 = extract<55:48>(v8407)
  t598 = extract<47:40>(v8407)
  t599 = extract<39:32>(v8407)
  t600 = extract<31:24>(v8407)
  t601 = extract<23:16>(v8407)
  t602 = extract<15:8>(v8407)
  t603 = extract<63:56>(v7828)
  t604 = extract<55:48>(v7828)
  t605 = extract<47:40>(v7828)
  t606 = extract<39:32>(v7828)
  t607 = extract<31:24>(v7828)
  t608 = extract<23:16>(v7828)
  t609 = extract<15:8>(v7828)
  t610 = extract<63:56>(v8178)
  t611 = extract<55:48>(v8178)
  t612 = extract<47:40>(v8178)
  t613 = extract<39:32>(v8178)
  t614 = extract<31:24>(v8178)
  t615 = extract<23:16>(v8178)
  t616 = extract<15:8>(v8178)
  t617 = extract<63:56>(v8348)
  t618 = extract<55:48>(v8348)
  t619 = extract<47:40>(v8348)
  t620 = extract<39:32>(v8348)
  t621 = extract<31:24>(v8348)
  t622 = extract<23:16>(v8348)
  t623 = extract<15:8>(v8348)
  t624 = (((v8403 == 0) ? 0x1 : 0x0) | 0x1)
  t625 = zext<?>(v8462)
  t626 = (0x1 & v8463)
  t627 = extract<63:56>(v8504)
  t628 = extract<55:48>(v8504)
  t629 = extract<47:40>(v8504)
  t630 = extract<39:32>(v8504)
  t631 = extract<31:24>(v8468)
  t632 = extract<23:16>(v8468)
  t633 = extract<15:8>(v8468)
  t634 = extract<63:56>(v8526)
  t635 = extract<55:48>(v8526)
  t636 = extract<47:40>(v8526)
  t637 = extract<39:32>(v8526)
  t638 = extract<31:24>(v8526)
  t639 = extract<23:16>(v8526)
  t640 = extract<15:8>(v8526)
  t641 = extract<63:56>(v8562)
  t642 = extract<55:48>(v8562)
  t643 = extract<47:40>(v8562)
  t644 = extract<39:32>(v8562)
  t645 = extract<31:24>(v8562)
  t646 = extract<23:16>(v8562)
  t647 = extract<15:8>(v8562)
  t648 = extract<63:56>(v8623)
  t649 = extract<55:48>(v8623)
  t650 = extract<47:40>(v8623)
  t651 = extract<39:32>(v8623)
  t652 = extract<31:24>(v8623)
  t653 = extract<23:16>(v8623)
  t654 = extract<15:8>(v8623)
  t655 = extract<63:56>(v8722)
  t656 = extract<55:48>(v8722)
  t657 = extract<47:40>(v8722)
  t658 = extract<39:32>(v8722)
  t659 = extract<31:24>(v8722)
  t660 = extract<23:16>(v8722)
  t661 = extract<15:8>(v8722)
  t662 = (0xad & extract<31:0>(v5478))
  t663 = (v8829 & 0xad)
  t664 = (v8848 & v8468)
  t665 = (((v6574 == 0) ? 0x1 : 0x0) | 0x1)
  t666 = zext<?>(v8873)
  t667 = (v8874 & v8856)
  t668 = (v8877 & 0x1)
  t669 = (v8885 & 0x1)
  t670 = extract<63:56>(v9084)
  t671 = extract<55:48>(v9084)
  t672 = extract<47:40>(v9084)
  t673 = extract<39:32>(v9084)
  t674 = extract<31:24>(v9084)
  t675 = extract<23:16>(v9084)
  t676 = extract<15:8>(v9084)
  t677 = extract<63:56>(v9121)
  t678 = extract<55:48>(v9121)
  t679 = extract<47:40>(v9121)
  t680 = extract<39:32>(v9121)
  t681 = extract<31:24>(v9121)
  t682 = extract<23:16>(v9121)
  t683 = extract<15:8>(v9121)
  t684 = extract<63:56>(v9183)
  t685 = extract<55:48>(v9183)
  t686 = extract<47:40>(v9183)
  t687 = extract<39:32>(v9183)
  t688 = extract<31:24>(v9183)
  t689 = extract<23:16>(v9183)
  t690 = extract<15:8>(v9183)
  t691 = extract<63:56>(v9270)
  t692 = extract<55:48>(v9270)
  t693 = extract<47:40>(v9270)
  t694 = extract<39:32>(v9270)
  t695 = extract<31:24>(v9270)
  t696 = extract<23:16>(v9270)
  t697 = extract<15:8>(v9270)
  t698 = extract<63:56>(v9450)
  t699 = extract<55:48>(v9450)
  t700 = extract<47:40>(v9450)
  t701 = extract<39:32>(v9450)
  t702 = extract<31:24>(v9450)
  t703 = extract<23:16>(v9450)
  t704 = extract<15:8>(v9450)
  t705 = extract<63:56>(v9454)
  t706 = extract<55:48>(v9454)
  t707 = extract<47:40>(v9454)
  t708 = extract<39:32>(v9454)
  t709 = extract<31:24>(v9454)
  t710 = extract<23:16>(v9454)
  t711 = extract<15:8>(v9454)
  t712 = extract<63:56>(v9474)
  t713 = extract<55:48>(v9474)
  t714 = extract<47:40>(v9474)
  t715 = extract<39:32>(v9474)
  t716 = extract<31:24>(v9474)
  t717 = extract<23:16>(v9474)
  t718 = extract<15:8>(v9474)
  t719 = extract<63:56>(v9470)
  t720 = extract<55:48>(v9470)
  t721 = extract<47:40>(v9470)
  t722 = extract<39:32>(v9470)
  t723 = extract<31:24>(v9470)
  t724 = extract<23:16>(v9470)
  t725 = extract<15:8>(v9470)
  t726 = extract<63:56>(v9428)
  t727 = extract<55:48>(v9428)
  t728 = extract<47:40>(v9428)
  t729 = extract<39:32>(v9428)
  t730 = extract<31:24>(v9428)
  t731 = extract<23:16>(v9428)
  t732 = extract<15:8>(v9428)
  t733 = extract<63:56>(v9484)
  t734 = extract<55:48>(v9484)
  t735 = extract<47:40>(v9484)
  t736 = extract<39:32>(v9484)
  t737 = extract<31:24>(v9484)
  t738 = extract<23:16>(v9484)
  t739 = extract<15:8>(v9484)
  t740 = extract<63:56>(v9462)
  t741 = extract<55:48>(v9462)
  t742 = extract<47:40>(v9462)
  t743 = extract<39:32>(v9462)
  t744 = extract<31:24>(v9462)
  t745 = extract<23:16>(v9462)
  t746 = extract<15:8>(v9462)
  t747 = extract<63:56>(v9612)
  t748 = extract<55:48>(v9612)
  t749 = extract<47:40>(v9612)
  t750 = extract<39:32>(v9612)
  t751 = extract<31:24>(v9612)
  t752 = extract<23:16>(v9612)
  t753 = extract<15:8>(v9612)
  t754 = extract<7:0>(v9823)
  t755 = (0x2 * extract<7:0>(v9823))
  t756 = (0x3 * extract<7:0>(v9823))
  t757 = (0x4 * extract<7:0>(v9823))
  t758 = (0x5 * extract<7:0>(v9823))
  t759 = (0x6 * extract<7:0>(v9823))
  t760 = (0x7 * extract<7:0>(v9823))
  t761 = (0x8 * extract<7:0>(v9823))
  t762 = (0x9 * extract<7:0>(v9823))
  t763 = (0xa * extract<7:0>(v9823))
  t764 = (0xb * extract<7:0>(v9823))
  t765 = (0xc * extract<7:0>(v9823))
  t766 = (0xd * extract<7:0>(v9823))
  t767 = (0xe * extract<7:0>(v9823))
  t768 = (0xf * extract<7:0>(v9823))
  t769 = (0x10 * extract<7:0>(v9823))
  t770 = (0x11 * extract<7:0>(v9823))
  t771 = (0x12 * extract<7:0>(v9823))
  t772 = (0x13 * extract<7:0>(v9823))
  t773 = (0x14 * extract<7:0>(v9823))
  t774 = (0x15 * extract<7:0>(v9823))
  t775 = (0x16 * extract<7:0>(v9823))
  t776 = (0x17 * extract<7:0>(v9823))
  t777 = (0x18 * extract<7:0>(v9823))
  t778 = (0x19 * extract<7:0>(v9823))
  t779 = (0x1a * extract<7:0>(v9823))
  t780 = (0x1b * extract<7:0>(v9823))
  t781 = (0x1c * extract<7:0>(v9823))
  t782 = (0x1d * extract<7:0>(v9823))
  t783 = (0x1e * extract<7:0>(v9823))
  t784 = (0x1f * extract<7:0>(v9823))
  t785 = (0x20 * extract<7:0>(v9823))
  t786 = (0x21 * extract<7:0>(v9823))
  t787 = (0x22 * extract<7:0>(v9823))
  t788 = (0x23 * extract<7:0>(v9823))
  t789 = (0x24 * extract<7:0>(v9823))
  t790 = (0x25 * extract<7:0>(v9823))
  t791 = (0x26 * extract<7:0>(v9823))
  t792 = (0x27 * extract<7:0>(v9823))
  t793 = (0x28 * extract<7:0>(v9823))
  t794 = (0x29 * extract<7:0>(v9823))
  t795 = (0x2a * extract<7:0>(v9823))
  t796 = (0x2b * extract<7:0>(v9823))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800546af: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181418aeb: mov rbp, rsp
    rbp = v2770;

    // 0x181418af5: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181418b00: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x181418b09: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x181418b12: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x181418b1e: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x181418b46: mov r8, rsi
    r8 = v2872;

    // 0x181418b63: mov r9, rsi
    r9 = v2904;

    // 0x181418b6a: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x181418b7c: mov rdx, rax
    rdx = v2929;

    // 0x181418b8f: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x181418b9f: add rsi, rcx
    rsi = v2921;

    // 0x181418ba2: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x181418bb1: mov rbx, qword ptr [r12 + 0xb8]
    rbx = v2054;

    // 0x181418bc0: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x181418bcf: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x181418bde: mov r11, qword ptr [r12 + 0x120]
    r11 = v2058;

    // 0x181418be6: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x181418bf5: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x181418bfd: mov r9, qword ptr [r12 + 0x178]
    r9 = v2057;

    // 0x181418c25: xor rdx, r11
    rdx = t1;

    // 0x181418c2f: mov rdx, rax
    rdx = v2929;

    // 0x181418c32: sub rdx, r14
    rdx = v3093;

    // 0x181418c59: mov r13, r15
    r13 = v2844;

    // 0x181418c6e: imul rdx, r10
    rdx = v3095;

    // 0x181418c90: mov rcx, rdi
    rcx = v2919;

    // 0x181418c9a: mov rdx, rdi
    rdx = v2919;

    // 0x181418cb1: mov rdi, rdx
    rdi = v3218;

    // 0x181418cd2: imul r8, r10
    r8 = v3247;

    // 0x181418cd9: mov r15, rdi
    r15 = v3257;

    // 0x181418cf7: mov r14, r13
    r14 = v3145;

    // 0x181418cfd: mov rsi, rdx
    rsi = v3218;

    // 0x181418d10: imul rdi, r10
    rdi = v3313;

    // 0x181418d43: mov rsi, rdx
    rsi = v3218;

    // 0x181418d6a: imul rdi, r10
    rdi = v3388;

    // 0x181418d78: imul rax, r9
    rax = t2;

    // 0x181418d9d: mov rsi, rdx
    rsi = v3218;

    // 0x181418db0: imul rdi, r10
    rdi = v3485;

    // 0x181418dc8: imul rcx, rbx
    rcx = t3;

    // 0x181418dee: mov rax, rdx
    rax = v3218;

    // 0x181418e01: imul rsi, r10
    rsi = v3575;

    // 0x181418e14: mov rcx, r11
    rcx = v3028;

    // 0x181418e17: mov esi, ecx
    rsi = t4;

    // 0x181418e19: and esi, eax
    rsi = t5;

    // 0x181418e1b: add esi, esi
    rsi = t6;

    // 0x181418e1d: lea r15d, [r11 + rax]
    r15 = t7;

    // 0x181418e26: and r15d, edi
    r15 = t8;

    // 0x181418e29: neg esi
    rsi = t9;

    // 0x181418e2b: add esi, r11d
    rsi = t10;

    // 0x181418e2e: add esi, 0x11107e
    rsi = t11;

    // 0x181418e34: and esi, edi
    rsi = t12;

    // 0x181418e36: mov r9, r11
    r9 = v3028;

    // 0x181418e39: shr r9, 0x17
    r9 = t13;

    // 0x181418e3d: mov r8, r11
    r8 = v3028;

    // 0x181418e40: shr r8, 0x16
    r8 = t14;

    // 0x181418e44: and r8d, 0x3616a
    r8 = t15;

    // 0x181418e51: setb r11b
    r11 = t16;

    // 0x181418e5a: seta bl
    rbx = t17;

    // 0x181418e5d: add r9d, r11d
    r9 = t18;

    // 0x181418e66: lea eax, [r9 + r15]
    rax = t19;

    // 0x181418e6a: mov r13d, eax
    r13 = t19;

    // 0x181418e6d: and r13d, edi
    r13 = t20;

    // 0x181418e70: sub eax, r8d
    rax = t21;

    // 0x181418e73: sub eax, ebx
    rax = t22;

    // 0x181418e75: and edi, eax
    rdi = t23;

    // 0x181418e77: shl rax, 0x17
    rax = t24;

    // 0x181418e7b: or rsi, rax
    rsi = t25;

    // 0x181418e89: mov r12, rcx
    r12 = v3616;

    // 0x181418e8c: shr r12, 0x2e
    r12 = t26;

    // 0x181418e90: shr rcx, 0x2d
    rcx = t27;

    // 0x181418e94: and ecx, 0x2711f
    rcx = t28;

    // 0x181418e9f: setb al
    rax = t29;

    // 0x181418eac: sete r15b
    r15 = t30;

    // 0x181418eb0: and r15d, r11d
    r15 = t31;

    // 0x181418eb3: or r15d, eax
    r15 = t32;

    // 0x181418ebb: seta al
    rax = t33;

    // 0x181418ec0: or r8d, ebx
    r8 = t34;

    // 0x181418ec3: sete dil
    rdi = t35;

    // 0x181418ec7: and edi, ebx
    rdi = t36;

    // 0x181418ec9: or edi, eax
    rdi = t37;

    // 0x181418ecb: add edi, ecx
    rdi = t38;

    // 0x181418ecd: add r15d, r12d
    r15 = t39;

    // 0x181418ed0: sub r15d, edi
    r15 = t40;

    // 0x181418edd: and rax, rsi
    rax = t41;

    // 0x181418ee0: add r15d, 0x3388f
    r15 = t42;

    // 0x181418ee7: shl r15, 0x2e
    r15 = t43;

    // 0x181418eeb: or rax, r15
    rax = t44;

    // 0x181418eee: mov r15, rax
    r15 = v4007;

    // 0x181418f02: mov r12, r14
    r12 = v3292;

    // 0x181418f08: mov rax, rdx
    rax = v3218;

    // 0x181418f1b: imul rcx, r10
    rcx = v4050;

    // 0x181418f1f: mov r14, qword ptr [rbp - 0x30]
    r14 = v3273;

    // 0x181418f4a: imul rax, r10
    rax = v4110;

    // 0x181418f5b: mov r8, rdx
    r8 = v4122;

    // 0x181418f5e: xor r8, rdi
    r8 = v4124;

    // 0x181418f65: mov rcx, r8
    rcx = v4135;

    // 0x181418f6c: mov rsi, r8
    rsi = v4135;

    // 0x181418f94: mov r8, rdx
    r8 = v4122;

    // 0x181418f97: xor r8, rax
    r8 = v4202;

    // 0x181418f9e: mov rcx, r8
    rcx = v4213;

    // 0x181418fa5: mov rdi, r8
    rdi = v4213;

    // 0x181418fc3: mov r9, rdx
    r9 = v4122;

    // 0x181418fc6: xor r9, r8
    r9 = v4260;

    // 0x181418fcd: mov rcx, r9
    rcx = v4271;

    // 0x181418fd4: mov rax, r9
    rax = v4271;

    // 0x181418fff: xor rdx, rdi
    rdx = v4327;

    // 0x181419006: mov rcx, rdx
    rcx = v4336;

    // 0x18141900d: mov r8, rdx
    r8 = v4336;

    // 0x181419024: or rcx, r10
    rcx = v4302;

    // 0x181419062: or rax, rcx
    rax = v4374;

    // 0x181419072: mov r14, qword ptr [rbp - 0x60]
    r14 = v3062;

    // 0x181419076: mov rsi, r14
    rsi = v4467;

    // 0x181419079: xor rsi, rax
    rsi = v4465;

    // 0x181419080: mov rcx, rsi
    rcx = v4478;

    // 0x181419087: mov rdi, rsi
    rdi = v4478;

    // 0x18141909e: mov r9, r14
    r9 = v4467;

    // 0x1814190a1: xor r9, r8
    r9 = v4514;

    // 0x1814190a8: mov rcx, r9
    rcx = v4525;

    // 0x1814190af: mov rsi, r9
    rsi = v4525;

    // 0x1814190d1: mov r8, r14
    r8 = v4467;

    // 0x1814190d4: xor r8, rax
    r8 = v4576;

    // 0x1814190db: mov rcx, r8
    rcx = v4587;

    // 0x1814190e2: mov r9, r8
    r9 = v4587;

    // 0x18141911d: mov r8, r14
    r8 = v4467;

    // 0x181419120: xor r8, rdi
    r8 = v4659;

    // 0x181419127: mov rcx, r8
    rcx = v4670;

    // 0x18141912e: mov r9, r8
    r9 = v4670;

    // 0x181419213: mov r8, rsi
    r8 = v5080;

    // 0x18141921d: mov rcx, r8
    rcx = v5093;

    // 0x181419224: mov rax, r8
    rax = v5093;

    // 0x181419238: mov r10, rsi
    r10 = v5080;

    // 0x181419242: mov rcx, r10
    rcx = v5133;

    // 0x181419249: mov rdi, r10
    rdi = v5133;

    // 0x18141927b: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2805;

    // 0x18141927f: mov r9, rbx
    r9 = v5203;

    // 0x181419282: xor r9, rax
    r9 = t45;

    // 0x181419285: imul r9, rax
    r9 = t46;

    // 0x181419289: mov rcx, r9
    rcx = v5214;

    // 0x18141928c: shr rcx, 0x3c
    rcx = t47;

    // 0x181419290: mov r8, r9
    r8 = v5214;

    // 0x181419293: shr r8, 0x20
    r8 = t48;

    // 0x181419297: shr r8, cl
    r8 = t49;

    // 0x18141929a: xor r8, r9
    r8 = t50;

    // 0x1814192a7: mov r11, rbx
    r11 = v5203;

    // 0x1814192aa: mov r13, rbx
    r13 = v5203;

    // 0x1814192ad: xor r11, r10
    r11 = t51;

    // 0x1814192b0: imul r11, r10
    r11 = t52;

    // 0x1814192b4: mov rcx, r11
    rcx = v5263;

    // 0x1814192b7: shr rcx, 0x3c
    rcx = t53;

    // 0x1814192bb: mov r9, r11
    r9 = v5263;

    // 0x1814192be: shr r9, 0x20
    r9 = t54;

    // 0x1814192c2: shr r9, cl
    r9 = t55;

    // 0x1814192c5: imul r8, rax
    r8 = t56;

    // 0x1814192c9: xor r9, r11
    r9 = t57;

    // 0x1814192cc: imul r9, r10
    r9 = t58;

    // 0x1814192d0: xor r9, r8
    r9 = t59;

    // 0x1814192dd: mov r10, rbx
    r10 = v5203;

    // 0x1814192e0: xor r10, rax
    r10 = t60;

    // 0x1814192e3: imul r10, rax
    r10 = t61;

    // 0x1814192e7: mov rcx, r10
    rcx = v5325;

    // 0x1814192ea: shr rcx, 0x3c
    rcx = t62;

    // 0x1814192ee: mov r11, r10
    r11 = v5325;

    // 0x1814192f1: shr r11, 0x20
    r11 = t63;

    // 0x1814192f5: shr r11, cl
    r11 = t64;

    // 0x181419302: xor rcx, r9
    rcx = t65;

    // 0x181419305: xor r11, r10
    r11 = t66;

    // 0x181419308: imul r11, rax
    r11 = t67;

    // 0x18141930c: xor r11, r8
    r11 = t68;

    // 0x181419319: xor rax, r11
    rax = t69;

    // 0x18141931c: or rax, rcx
    rax = t70;

    // 0x181419329: mov r10, rbx
    r10 = v5203;

    // 0x18141932c: xor r10, r9
    r10 = t71;

    // 0x18141932f: imul r10, r9
    r10 = t72;

    // 0x181419333: mov rcx, r10
    rcx = v5408;

    // 0x181419336: shr rcx, 0x3c
    rcx = t73;

    // 0x18141933a: mov r11, r10
    r11 = v5408;

    // 0x18141933d: shr r11, 0x20
    r11 = t74;

    // 0x181419341: shr r11, cl
    r11 = t75;

    // 0x181419344: xor r11, r10
    r11 = t76;

    // 0x181419347: imul r11, r9
    r11 = t77;

    // 0x18141934b: xor r11, r8
    r11 = t78;

    // 0x181419358: xor rcx, r11
    rcx = t79;

    // 0x18141935d: or rcx, rax
    rcx = t80;

    // 0x181419360: setne bl
    rbx = t81;

    // 0x181419370: mov r8, rsi
    r8 = v5080;

    // 0x18141937a: mov rcx, r8
    rcx = v5498;

    // 0x181419381: mov r9, r8
    r9 = v5498;

    // 0x1814193b7: mov r8, rsi
    r8 = v5080;

    // 0x1814193c1: mov rcx, r8
    rcx = v5584;

    // 0x1814193c8: mov r9, r8
    r9 = v5584;

    // 0x1814193d9: and r10d, ebx
    r10 = t82;

    // 0x181419402: mov rcx, rsi
    rcx = v5667;

    // 0x181419409: mov r8, rsi
    r8 = v5667;

    // 0x18141941d: mov r9, qword ptr [rbp - 0x10]
    r9 = v3595;

    // 0x18141944e: mov r8, qword ptr [rbp - 0x50]
    r8 = v3616;

    // 0x181419452: mov rdi, r8
    rdi = v5752;

    // 0x181419455: xor rdi, rsi
    rdi = t83;

    // 0x181419458: imul rdi, rsi
    rdi = t84;

    // 0x18141945c: mov rcx, rdi
    rcx = v5763;

    // 0x18141945f: shr rcx, 0x3c
    rcx = t85;

    // 0x181419463: mov rax, rdi
    rax = v5763;

    // 0x181419466: shr rax, 0x20
    rax = t86;

    // 0x18141946a: shr rax, cl
    rax = t87;

    // 0x181419477: xor rax, rdi
    rax = t88;

    // 0x18141947a: imul rax, rsi
    rax = t89;

    // 0x181419488: mov rdi, r8
    rdi = v5752;

    // 0x18141948b: mov r9, r8
    r9 = v5752;

    // 0x18141948e: xor rdi, rsi
    rdi = t90;

    // 0x181419491: imul rdi, rsi
    rdi = t91;

    // 0x181419495: mov rcx, rdi
    rcx = v5832;

    // 0x181419498: shr rcx, 0x3c
    rcx = t92;

    // 0x18141949c: mov r8, rdi
    r8 = v5832;

    // 0x18141949f: shr r8, 0x20
    r8 = t93;

    // 0x1814194a3: shr r8, cl
    r8 = t94;

    // 0x1814194a6: xor r8, rdi
    r8 = t95;

    // 0x1814194a9: imul r8, rsi
    r8 = t96;

    // 0x1814194ad: xor r8, rax
    r8 = t97;

    // 0x1814194ba: xor rdi, r8
    rdi = t98;

    // 0x1814194c7: mov r8, r9
    r8 = v5823;

    // 0x1814194ca: mov r11, r9
    r11 = v5823;

    // 0x1814194cd: xor r8, rsi
    r8 = t99;

    // 0x1814194d0: imul r8, rsi
    r8 = t100;

    // 0x1814194d4: mov rcx, r8
    rcx = v5901;

    // 0x1814194d7: shr rcx, 0x3c
    rcx = t101;

    // 0x1814194db: mov r9, r8
    r9 = v5901;

    // 0x1814194de: shr r9, 0x20
    r9 = t102;

    // 0x1814194e2: shr r9, cl
    r9 = t103;

    // 0x1814194e5: xor r9, r8
    r9 = t104;

    // 0x1814194e8: imul r9, rsi
    r9 = t105;

    // 0x1814194ec: xor r9, rax
    r9 = t106;

    // 0x1814194f9: xor rcx, r9
    rcx = t107;

    // 0x1814194fc: mov r9, rcx
    r9 = v5950;

    // 0x1814194ff: and r10d, ebx
    r10 = t108;

    // 0x181419509: imul rdx, r10
    rdx = t109;

    // 0x181419519: mov r14, qword ptr [rbp - 0x48]
    r14 = v2904;

    // 0x181419531: sub rsi, rdx
    rsi = t110;

    // 0x181419538: or r9, rdi
    r9 = t111;

    // 0x181419542: sete bl
    rbx = t112;

    // 0x18141954f: mov r8, r11
    r8 = v5892;

    // 0x181419552: xor r8, rdi
    r8 = t113;

    // 0x181419555: imul r8, rdi
    r8 = t114;

    // 0x181419559: mov rcx, r8
    rcx = v6062;

    // 0x18141955c: shr rcx, 0x3c
    rcx = t115;

    // 0x181419560: mov r9, r8
    r9 = v6062;

    // 0x181419563: shr r9, 0x20
    r9 = t116;

    // 0x181419567: shr r9, cl
    r9 = t117;

    // 0x18141956a: xor r9, r8
    r9 = t118;

    // 0x18141956d: imul r9, rdi
    r9 = t119;

    // 0x181419574: xor r9, rax
    r9 = t120;

    // 0x181419583: xor rdi, r9
    rdi = t121;

    // 0x18141958d: sete cl
    rcx = t122;

    // 0x181419590: mov rbx, rcx
    rbx = v6143;

    // 0x18141959d: mov r8, r11
    r8 = v5892;

    // 0x1814195a0: xor r8, rdi
    r8 = t123;

    // 0x1814195a3: imul r8, rdi
    r8 = t124;

    // 0x1814195a7: mov rcx, r8
    rcx = v6158;

    // 0x1814195aa: shr rcx, 0x3c
    rcx = t125;

    // 0x1814195ae: mov r9, r8
    r9 = v6158;

    // 0x1814195b1: shr r9, 0x20
    r9 = t126;

    // 0x1814195b5: shr r9, cl
    r9 = t127;

    // 0x1814195c2: xor r9, r8
    r9 = t128;

    // 0x1814195c5: imul r9, rdi
    r9 = t129;

    // 0x1814195c9: xor r9, rax
    r9 = t130;

    // 0x1814195cc: add rsi, rdx
    rsi = v5978;

    // 0x1814195cf: sub r9, rsi
    r9 = t131;

    // 0x1814195dc: add r15, r9
    r15 = t132;

    // 0x1814195e3: add r15, rsi
    r15 = v6225;

    // 0x1814195f0: mov rsi, r13
    rsi = v5254;

    // 0x1814195f3: xor rsi, rdx
    rsi = t133;

    // 0x1814195f6: imul rsi, rdx
    rsi = t134;

    // 0x1814195fa: mov rcx, rsi
    rcx = v6274;

    // 0x1814195fd: shr rcx, 0x3c
    rcx = t135;

    // 0x181419601: mov rax, rsi
    rax = v6274;

    // 0x181419604: shr rax, 0x20
    rax = t136;

    // 0x181419608: shr rax, cl
    rax = t137;

    // 0x18141960b: xor rax, rsi
    rax = t138;

    // 0x181419618: mov r9, r13
    r9 = v5254;

    // 0x18141961b: xor r9, rdi
    r9 = t139;

    // 0x18141961e: imul r9, rdi
    r9 = t140;

    // 0x181419622: mov rcx, r9
    rcx = v6321;

    // 0x181419625: shr rcx, 0x3c
    rcx = t141;

    // 0x181419629: mov rsi, r9
    rsi = v6321;

    // 0x18141962c: shr rsi, 0x20
    rsi = t142;

    // 0x181419630: shr rsi, cl
    rsi = t143;

    // 0x181419633: imul rax, rdx
    rax = t144;

    // 0x181419637: xor rsi, r9
    rsi = t145;

    // 0x18141963a: imul rsi, rdi
    rsi = t146;

    // 0x18141963e: xor rsi, rax
    rsi = t147;

    // 0x18141964b: mov rdi, r13
    rdi = v5254;

    // 0x18141964e: xor rdi, rdx
    rdi = t148;

    // 0x181419651: imul rdi, rdx
    rdi = t149;

    // 0x181419655: mov rcx, rdi
    rcx = v6383;

    // 0x181419658: shr rcx, 0x3c
    rcx = t150;

    // 0x18141965c: mov r9, rdi
    r9 = v6383;

    // 0x18141965f: shr r9, 0x20
    r9 = t151;

    // 0x181419663: shr r9, cl
    r9 = t152;

    // 0x181419670: xor rcx, rsi
    rcx = t153;

    // 0x181419673: xor r9, rdi
    r9 = t154;

    // 0x181419676: imul r9, rdx
    r9 = t155;

    // 0x18141967a: xor r9, rax
    r9 = t156;

    // 0x181419687: xor rdx, r9
    rdx = t157;

    // 0x18141968a: or rdx, rcx
    rdx = t158;

    // 0x181419697: mov rdi, r13
    rdi = v5254;

    // 0x18141969a: mov r8, r13
    r8 = v5254;

    // 0x18141969d: xor rdi, rsi
    rdi = t159;

    // 0x1814196a0: imul rdi, rsi
    rdi = t160;

    // 0x1814196a4: mov rcx, rdi
    rcx = v6468;

    // 0x1814196a7: shr rcx, 0x3c
    rcx = t161;

    // 0x1814196ab: mov r9, rdi
    r9 = v6468;

    // 0x1814196ae: shr r9, 0x20
    r9 = t162;

    // 0x1814196b2: shr r9, cl
    r9 = t163;

    // 0x1814196b5: xor r9, rdi
    r9 = t164;

    // 0x1814196b8: imul r9, rsi
    r9 = t165;

    // 0x1814196bc: xor r9, rax
    r9 = t166;

    // 0x1814196c9: xor rcx, r9
    rcx = t167;

    // 0x1814196cf: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3147;

    // 0x1814196e0: sub r13, r15
    r13 = t168;

    // 0x1814196f0: or rcx, rdx
    rcx = t169;

    // 0x1814196f3: sete sil
    rsi = t170;

    // 0x18141970b: mov rsi, r8
    rsi = v6459;

    // 0x18141970e: xor rsi, rdx
    rsi = t171;

    // 0x181419711: imul rsi, rdx
    rsi = t172;

    // 0x181419715: mov rcx, rsi
    rcx = v6611;

    // 0x181419718: shr rcx, 0x3c
    rcx = t173;

    // 0x18141971c: mov r8, rsi
    r8 = v6611;

    // 0x18141971f: shr r8, 0x20
    r8 = t174;

    // 0x181419723: shr r8, cl
    r8 = t175;

    // 0x181419726: xor r8, rsi
    r8 = t176;

    // 0x181419729: imul r8, rdx
    r8 = t177;

    // 0x18141972d: xor r8, rax
    r8 = t178;

    // 0x181419737: mov rax, r8
    rax = v6651;

    // 0x18141973a: sub rax, r15
    rax = t179;

    // 0x18141973d: sub rax, r13
    rax = v6671;

    // 0x18141974a: add rcx, rax
    rcx = t180;

    // 0x181419751: mov r14, rcx
    r14 = v6697;

    // 0x181419779: mov rdi, r12
    rdi = v4029;

    // 0x181419780: seta r11b
    r11 = t181;

    // 0x181419792: mov r8, qword ptr [rbp - 0x38]
    r8 = v3043;

    // 0x181419796: mov rsi, r8
    rsi = v6759;

    // 0x181419799: xor rsi, rax
    rsi = v6757;

    // 0x1814197a0: mov rcx, rsi
    rcx = v6770;

    // 0x1814197a7: mov r9, rsi
    r9 = v6770;

    // 0x1814197ae: shr r9, cl
    r9 = v6785;

    // 0x1814197bb: mov r10, r8
    r10 = v6759;

    // 0x1814197be: xor r10, rdx
    r10 = v6799;

    // 0x1814197c5: mov rcx, r10
    rcx = v6810;

    // 0x1814197cc: mov rbx, r10
    rbx = v6810;

    // 0x1814197ed: add r11, r15
    r11 = v6255;

    // 0x1814197fa: sub r14, r11
    r14 = t182;

    // 0x181419825: mov r10, r8
    r10 = v6759;

    // 0x181419828: mov rdi, r8
    rdi = v6759;

    // 0x18141982b: xor r10, rax
    r10 = v6926;

    // 0x181419832: mov rcx, r10
    rcx = v6939;

    // 0x181419839: mov r12, r10
    r12 = v6939;

    // 0x18141984d: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4072;

    // 0x18141987c: xor rdi, rax
    rdi = v7013;

    // 0x181419883: mov rcx, rdi
    rcx = v7022;

    // 0x18141988a: mov r12, rdi
    r12 = v7022;

    // 0x1814198be: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2805;

    // 0x1814198c2: mov r12, rdi
    r12 = v7101;

    // 0x1814198c5: xor r12, r10
    r12 = t183;

    // 0x1814198c8: imul r12, r10
    r12 = t184;

    // 0x1814198cc: mov rcx, r12
    rcx = v7112;

    // 0x1814198cf: shr rcx, 0x3c
    rcx = t185;

    // 0x1814198d3: mov rdx, r12
    rdx = v7112;

    // 0x1814198d6: shr rdx, 0x20
    rdx = t186;

    // 0x1814198da: shr rdx, cl
    rdx = t187;

    // 0x1814198dd: xor rdx, r12
    rdx = t188;

    // 0x1814198ea: mov rax, rdi
    rax = v7101;

    // 0x1814198ed: xor rax, r8
    rax = t189;

    // 0x1814198f0: imul rax, r8
    rax = t190;

    // 0x1814198f4: mov rcx, rax
    rcx = v7159;

    // 0x1814198f7: shr rcx, 0x3c
    rcx = t191;

    // 0x1814198fb: mov r12, rax
    r12 = v7159;

    // 0x1814198fe: shr r12, 0x20
    r12 = t192;

    // 0x181419902: shr r12, cl
    r12 = t193;

    // 0x181419905: imul rdx, r10
    rdx = t194;

    // 0x181419909: xor r12, rax
    r12 = t195;

    // 0x18141990c: imul r12, r8
    r12 = t196;

    // 0x181419910: xor r12, rdx
    r12 = t197;

    // 0x18141991d: mov rsi, rdi
    rsi = v7101;

    // 0x181419920: xor rsi, rax
    rsi = t198;

    // 0x181419923: imul rsi, rax
    rsi = t199;

    // 0x181419927: mov rcx, rsi
    rcx = v7221;

    // 0x18141992a: shr rcx, 0x3c
    rcx = t200;

    // 0x18141992e: mov r10, rsi
    r10 = v7221;

    // 0x181419931: shr r10, 0x20
    r10 = t201;

    // 0x181419935: shr r10, cl
    r10 = t202;

    // 0x181419942: xor rcx, r12
    rcx = t203;

    // 0x181419945: xor r10, rsi
    r10 = t204;

    // 0x181419948: imul r10, rax
    r10 = t205;

    // 0x18141994c: xor r10, rdx
    r10 = t206;

    // 0x181419959: xor rax, r10
    rax = t207;

    // 0x18141995c: or rax, rcx
    rax = t208;

    // 0x181419969: xor rdi, rsi
    rdi = t209;

    // 0x18141996c: imul rdi, rsi
    rdi = t210;

    // 0x181419970: mov rcx, rdi
    rcx = v7302;

    // 0x181419973: shr rcx, 0x3c
    rcx = t211;

    // 0x181419977: mov r12, rdi
    r12 = v7302;

    // 0x18141997a: shr r12, 0x20
    r12 = t212;

    // 0x18141997e: shr r12, cl
    r12 = t213;

    // 0x181419981: xor r12, rdi
    r12 = t214;

    // 0x181419984: imul r12, rsi
    r12 = t215;

    // 0x181419988: xor r12, rdx
    r12 = t216;

    // 0x181419995: xor rcx, r12
    rcx = t217;

    // 0x181419998: or rcx, rax
    rcx = t218;

    // 0x18141999b: setne al
    rax = t219;

    // 0x1814199a9: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7086;

    // 0x1814199b9: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3043;

    // 0x1814199bd: xor rdx, rax
    rdx = v7399;

    // 0x1814199c4: mov rcx, rdx
    rcx = v7410;

    // 0x1814199cb: mov rsi, rdx
    rsi = v7410;

    // 0x1814199df: sub rsi, r15
    rsi = t220;

    // 0x1814199e2: sub rsi, r13
    rsi = v7457;

    // 0x1814199e5: sub rsi, qword ptr [rbp - 0xb8]
    rsi = v7465;

    // 0x1814199ec: sub rsi, r14
    rsi = v7473;

    // 0x1814199f9: add rax, rsi
    rax = t221;

    // 0x1814199fc: add r11, qword ptr [rbp - 0xb0]
    r11 = t222;

    // 0x181419a03: add r11, r14
    r11 = v7499;

    // 0x181419a10: add rcx, r11
    rcx = t223;

    // 0x181419a1b: add rcx, rax
    rcx = v7517;

    // 0x181419a2c: mov r10, qword ptr [rbp - 0x78]
    r10 = v4029;

    // 0x181419a33: mov r11, qword ptr [rbp - 0x98]
    r11 = v3015;

    // 0x181419a3a: add rcx, r11
    rcx = t224;

    // 0x181419a4a: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3273;

    // 0x181419a4e: sub rsi, rcx
    rsi = t225;

    // 0x181419a51: add rsi, rax
    rsi = t226;

    // 0x181419a54: mov r9, qword ptr [rbp - 0x58]
    r9 = v2818;

    // 0x181419a58: sub r9, rcx
    r9 = t227;

    // 0x181419a65: add r9, r14
    r9 = t228;

    // 0x181419a68: mov r13, qword ptr [rbp - 0x88]
    r13 = v5960;

    // 0x181419a6f: mov rax, r13
    rax = v7627;

    // 0x181419a72: imul rax, r9
    rax = t229;

    // 0x181419a76: sub rsi, rax
    rsi = t230;

    // 0x181419a83: add rdi, rsi
    rdi = t231;

    // 0x181419aa0: mov r12, qword ptr [rbp - 0x90]
    r12 = v5999;

    // 0x181419aab: xor rsi, qword ptr [rbp - 0x50]
    rsi = t232;

    // 0x181419aaf: sub rsi, rcx
    rsi = t233;

    // 0x181419ab2: sub rsi, rax
    rsi = t234;

    // 0x181419ab5: lea r8, [rax + rdi]
    r8 = v7631;

    // 0x181419ab9: sub rsi, rdi
    rsi = v7693;

    // 0x181419abc: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6582;

    // 0x181419ac0: or rdx, qword ptr [rbp - 0x10]
    rdx = v6545;

    // 0x181419ac8: or rdx, qword ptr [rbp - 0x48]
    rdx = v6189;

    // 0x181419acc: sub r9, r8
    r9 = t235;

    // 0x181419acf: mov rdi, r9
    rdi = v7738;

    // 0x181419ad6: sub rsi, rdi
    rsi = v7703;

    // 0x181419ad9: add rsi, r14
    rsi = t236;

    // 0x181419adc: add rcx, r8
    rcx = t237;

    // 0x181419adf: sub r9, rdi
    r9 = v7738;

    // 0x181419ae2: add rcx, rdi
    rcx = v7768;

    // 0x181419ae5: mov r15, qword ptr [rbp - 0x80]
    r15 = v6890;

    // 0x181419aed: sub r9, rsi
    r9 = v7776;

    // 0x181419af0: add rcx, rsi
    rcx = v7784;

    // 0x181419afd: add r14, rcx
    r14 = t238;

    // 0x181419b04: add r14, r9
    r14 = v7816;

    // 0x181419b0a: mov rax, r10
    rax = v7561;

    // 0x181419b18: mov r9, qword ptr [rbp - 0x60]
    r9 = v3062;

    // 0x181419b5b: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4172;

    // 0x181419b8b: mov rcx, r11
    rcx = v7570;

    // 0x181419b8e: sub rcx, rsi
    rcx = t239;

    // 0x181419b91: mov r8, r13
    r8 = v7627;

    // 0x181419b94: imul r8, rcx
    r8 = t240;

    // 0x181419ba5: add rsi, r8
    rsi = t241;

    // 0x181419ba8: sub r9, rsi
    r9 = t242;

    // 0x181419bb5: add rdi, r9
    rdi = t243;

    // 0x181419bbc: add r8, rdi
    r8 = v8015;

    // 0x181419bbf: sub rcx, r8
    rcx = t244;

    // 0x181419bc2: mov r9, qword ptr [rbp - 0x100]
    r9 = v2951;

    // 0x181419bc9: sub r9, rsi
    r9 = t245;

    // 0x181419bcc: sub r9, rdi
    r9 = v8076;

    // 0x181419bcf: mov rax, qword ptr [rbp - 0x20]
    rax = v2805;

    // 0x181419bd3: mov r8, rax
    r8 = v8092;

    // 0x181419bd6: sub r8, rsi
    r8 = t246;

    // 0x181419bd9: sub r8, rdi
    r8 = v8096;

    // 0x181419bdc: add rdi, rsi
    rdi = v8028;

    // 0x181419bdf: mov rsi, r9
    rsi = v8084;

    // 0x181419be6: sub r8, rsi
    r8 = v8104;

    // 0x181419be9: sub rcx, rsi
    rcx = v8066;

    // 0x181419bec: add rdi, rsi
    rdi = v8112;

    // 0x181419bef: mov rbx, r15
    rbx = v7792;

    // 0x181419bf6: sub rcx, r8
    rcx = v8134;

    // 0x181419bf9: add rdi, r8
    rdi = v8142;

    // 0x181419bfc: mov r15, qword ptr [rbp - 0x28]
    r15 = v7392;

    // 0x181419c04: add rdi, rcx
    rdi = v8164;

    // 0x181419c07: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3075;

    // 0x181419c0e: mov r9, rax
    r9 = v8092;

    // 0x181419c11: sub rsi, rax
    rsi = t247;

    // 0x181419c14: mov r8, r13
    r8 = v7627;

    // 0x181419c17: imul r8, rsi
    r8 = t248;

    // 0x181419c1b: add r9, r8
    r9 = t249;

    // 0x181419c1e: mov r10, qword ptr [rbp - 0x30]
    r10 = v3273;

    // 0x181419c22: mov rcx, r10
    rcx = v8212;

    // 0x181419c25: sub rcx, r9
    rcx = t250;

    // 0x181419c28: add rcx, qword ptr [rbp - 0xe8]
    rcx = t251;

    // 0x181419c33: mov r11, qword ptr [rbp - 0x108]
    r11 = v2976;

    // 0x181419c3a: sub r11, r9
    r11 = t252;

    // 0x181419c3d: sub r11, rcx
    r11 = v8238;

    // 0x181419c44: add r8, rcx
    r8 = v8200;

    // 0x181419c47: sub rsi, r8
    rsi = t253;

    // 0x181419c4a: mov rax, qword ptr [rbp - 0x38]
    rax = v3043;

    // 0x181419c4e: sub rax, r9
    rax = t254;

    // 0x181419c51: sub rax, rcx
    rax = v8276;

    // 0x181419c54: add rcx, r9
    rcx = v8204;

    // 0x181419c57: sub rax, r11
    rax = v8284;

    // 0x181419c5a: sub rsi, r11
    rsi = v8266;

    // 0x181419c5d: add rcx, r11
    rcx = v8292;

    // 0x181419c64: sub rsi, rax
    rsi = v8308;

    // 0x181419c67: add rcx, rax
    rcx = v8316;

    // 0x181419c6e: add rcx, rsi
    rcx = v8336;

    // 0x181419c71: mov r13, qword ptr [rbp - 0x10]
    r13 = v6545;

    // 0x181419c75: or r13, rbx
    r13 = v8150;

    // 0x181419c81: mov r8, qword ptr [rbp - 0x110]
    r8 = v2872;

    // 0x181419c88: or rdx, r8
    rdx = v8376;

    // 0x181419c8f: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v6125;

    // 0x181419c96: or rsi, qword ptr [rbp - 0xc8]
    rsi = t255;

    // 0x181419c9d: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2673;

    // 0x181419ca4: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7540;

    // 0x181419cba: setne cl
    rcx = t256;

    // 0x181419cbd: or cl, r8b
    rcx = t257;

    // 0x181419cc0: movzx ecx, cl
    rcx = t258;

    // 0x181419cc5: and ebx, ecx
    rbx = t259;

    // 0x181419cd1: imul rcx, qword ptr [rbp - 0xf0]
    rcx = t260;

    // 0x181419cd9: mov rdx, r13
    rdx = v8358;

    // 0x181419cdc: or rdx, qword ptr [rbp - 0x40]
    rdx = v6582;

    // 0x181419ce0: mov rsi, r15
    rsi = v8172;

    // 0x181419ce3: mov r13, r15
    r13 = v8172;

    // 0x181419ce6: or rsi, rdx
    rsi = v8484;

    // 0x181419ce9: mov r15, rdx
    r15 = v8484;

    // 0x181419cec: or rsi, rbx
    rsi = v8469;

    // 0x181419cef: imul rcx, rsi
    rcx = t261;

    // 0x181419cf7: add rcx, qword ptr [rbp - 0xf8]
    rcx = t262;

    // 0x181419d1a: imul rcx, rsi
    rcx = t263;

    // 0x181419d1e: add rcx, r10
    rcx = t264;

    // 0x181419d32: mov r10, qword ptr [rbp - 0x78]
    r10 = v4029;

    // 0x181419d46: xor rdi, qword ptr [rbp - 0x50]
    rdi = t265;

    // 0x181419d4a: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3002;

    // 0x181419d51: sub rsi, rdi
    rsi = t266;

    // 0x181419d5e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5960;

    // 0x181419d65: imul rdx, rcx
    rdx = t267;

    // 0x181419d77: imul r9, rcx
    r9 = t268;

    // 0x181419d7b: imul rcx, rsi
    rcx = t269;

    // 0x181419d7f: mov r8, qword ptr [rbp - 0x128]
    r8 = v3438;

    // 0x181419d86: sub r8, rdi
    r8 = t270;

    // 0x181419d89: lea rdx, [rcx + rdi]
    rdx = t271;

    // 0x181419d8d: sub r8, rcx
    r8 = t272;

    // 0x181419d90: sub rsi, rcx
    rsi = t273;

    // 0x181419d93: mov rcx, rsi
    rcx = v8668;

    // 0x181419d96: mov r14, r12
    r14 = v7672;

    // 0x181419d9d: add rdx, r8
    rdx = v8658;

    // 0x181419da0: sub rcx, r8
    rcx = v8676;

    // 0x181419da3: mov r12, qword ptr [rbp - 0x48]
    r12 = v6189;

    // 0x181419da7: mov rsi, r15
    rsi = v8502;

    // 0x181419daa: or rsi, r12
    rsi = v8700;

    // 0x181419dad: or rsi, r13
    rsi = v8493;

    // 0x181419db4: add rcx, rdx
    rcx = v8684;

    // 0x181419dcb: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3015;

    // 0x181419dd2: sub rcx, r13
    rcx = t274;

    // 0x181419ddf: add r15, rcx
    r15 = t275;

    // 0x181419def: mov rsi, r12
    rsi = v8700;

    // 0x181419df2: or rsi, qword ptr [rbp - 0x20]
    rsi = v8378;

    // 0x181419df6: imul rsi, r15
    rsi = v8762;

    // 0x181419dfd: sub rcx, rsi
    rcx = t276;

    // 0x181419e0a: add rdi, rcx
    rdi = t277;

    // 0x181419e0d: mov cl, byte ptr [rbp - 3]
    rcx = t278;

    // 0x181419e10: or cl, al
    rcx = t279;

    // 0x181419e15: and ecx, dword ptr [rbp - 0x68]
    rcx = t280;

    // 0x181419e18: mov dl, byte ptr [rbp - 5]
    rdx = t281;

    // 0x181419e20: and ecx, eax
    rcx = t282;

    // 0x181419e22: and ecx, ebx
    rcx = t283;

    // 0x181419e24: mov al, byte ptr [rbp - 4]
    rax = t284;

    // 0x181419e27: or al, dl
    rax = t285;

    // 0x181419e29: movzx eax, al
    rax = t286;

    // 0x181419e2c: and eax, ecx
    rax = t287;

    // 0x181419e2e: and eax, dword ptr [rbp - 0x70]
    rax = t288;

    // 0x181419e31: and eax, dword ptr [rbp - 0x64]
    rax = t289;

    // 0x181419e3e: add rcx, r9
    rcx = t290;

    // 0x181419e45: sub r9, rcx
    r9 = v8640;

    // 0x181419e52: add r10, r9
    r10 = t291;

    // 0x181419e59: sub r9, r10
    r9 = v8915;

    // 0x181419e66: add rbx, r9
    rbx = t292;

    // 0x181419e69: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7713;

    // 0x181419e71: sub r9, rbx
    r9 = v8937;

    // 0x181419e7e: add r14, r9
    r14 = t293;

    // 0x181419e81: mov r11, qword ptr [rbp - 0x80]
    r11 = v6890;

    // 0x181419e89: sub r9, r14
    r9 = v8961;

    // 0x181419e96: add r8, r9
    r8 = t294;

    // 0x181419e99: mov r9, r12
    r9 = v8700;

    // 0x181419ea0: mov r12, rdx
    r12 = v8955;

    // 0x181419ea3: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7392;

    // 0x181419ea7: or eax, edx
    rax = t289;

    // 0x181419ea9: or r9, rdx
    r9 = v9011;

    // 0x181419eb0: or rdx, r11
    rdx = v8979;

    // 0x181419eb3: sub r15, rsi
    r15 = t295;

    // 0x181419eb6: sub r15, rdi
    r15 = v9038;

    // 0x181419ebd: add rsi, r13
    rsi = t296;

    // 0x181419ec0: add rsi, rdi
    rsi = v9058;

    // 0x181419ecd: add rdx, rsi
    rdx = t297;

    // 0x181419ed0: add rdx, r15
    rdx = v9076;

    // 0x181419ed3: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2673;

    // 0x181419ee1: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3075;

    // 0x181419ee8: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3616;

    // 0x181419eec: sub rdx, rsi
    rdx = t298;

    // 0x181419eef: imul rax, rdx
    rax = t299;

    // 0x181419ef3: add rax, rsi
    rax = t300;

    // 0x181419efd: mov rsi, r11
    rsi = v8979;

    // 0x181419f00: mov rax, qword ptr [rbp - 0x20]
    rax = v8378;

    // 0x181419f04: or rax, r11
    rax = v9142;

    // 0x181419f07: or rax, r12
    rax = v9144;

    // 0x181419f0a: or rax, r9
    rax = v9151;

    // 0x181419f0d: mov r11, rax
    r11 = v9158;

    // 0x181419f10: mov rax, qword ptr [rbp - 0x140]
    rax = v3030;

    // 0x181419f17: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4007;

    // 0x181419f1e: sub rax, rdx
    rax = t301;

    // 0x181419f21: imul rax, r11
    rax = v9171;

    // 0x181419f25: add rax, rdx
    rax = t302;

    // 0x181419f2f: mov rax, rsi
    rax = v9140;

    // 0x181419f32: or rax, qword ptr [rbp - 0x90]
    rax = v5999;

    // 0x181419f39: or rax, r12
    rax = v9009;

    // 0x181419f3c: or rax, r9
    rax = v9020;

    // 0x181419f3f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3043;

    // 0x181419f43: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3062;

    // 0x181419f47: sub rdx, rsi
    rdx = v9225;

    // 0x181419f4e: add rax, rsi
    rax = v9227;

    // 0x181419f62: imul rax, qword ptr [rbp - 0x138]
    rax = t303;

    // 0x181419f6a: imul rax, qword ptr [rbp - 0x10]
    rax = t304;

    // 0x181419f6f: add rax, qword ptr [rbp - 0x130]
    rax = t305;

    // 0x181419f87: add rax, qword ptr [rbp - 0xd0]
    rax = t306;

    // 0x181419fa4: add rdx, rax
    rdx = v9305;

    // 0x181419fae: mov r12, rdi
    r12 = v9092;

    // 0x181419fb1: mov rax, qword ptr [rbp - 0x30]
    rax = v8623;

    // 0x181419fb5: add rax, qword ptr [rbp - 0x148]
    rax = t307;

    // 0x181419fbc: add rcx, rax
    rcx = v9336;

    // 0x181419fbf: add rcx, r10
    rcx = v9344;

    // 0x181419fc2: add rcx, rbx
    rcx = v9352;

    // 0x181419fc5: add rcx, r14
    rcx = v9360;

    // 0x181419fc8: add rcx, r8
    rcx = v9368;

    // 0x181419fd5: add rax, rcx
    rax = t308;

    // 0x181419fd8: add rax, qword ptr [rbp - 0x18]
    rax = t309;

    // 0x181419fe3: pop rbp
    rbp = v2057;

    // 0x1803cbed6: mov rsp, r12
    rsp = v9332;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7828;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8178;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8348;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8526;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8722;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9084;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9121;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9183;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9241;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9270;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180185c29: mov r15, rdx
    r15 = v9444;

    // 0x180185c2c: mov r8, rcx
    r8 = v9442;

    // 0x180185c2f: movabs r10, 0xf384325fc887ed70
    r10 = 0xf384325fc887ed70;

    // 0x180185c75: mov rax, r15
    rax = v9610;

    // 0x180185c78: imul rax, rdx
    rax = t310;

    // 0x180185c7c: mov rbp, rax
    rbp = v9630;

    // 0x180185c7f: shr rbp, 0x20
    rbp = t311;

    // 0x180185c83: mov rcx, rax
    rcx = v9630;

    // 0x180185c86: shr rcx, 0x3c
    rcx = t312;

    // 0x180185c8a: shr rbp, cl
    rbp = t313;

    // 0x180185ca1: xor rbp, rax
    rbp = t314;

    // 0x180185cae: imul rbp, rdx
    rbp = t315;

    // 0x180185cb2: xor rbp, r15
    rbp = t316;

    // 0x180185e2a: imul rax, rbp
    rax = t317;

    // 0x180185e2e: xor r14, r15
    r14 = t318;

    // 0x180185e31: xor r14, rax
    r14 = t319;

    // 0x180185e34: imul rsi, rbp
    rsi = t320;

    // 0x180185e38: xor rbx, r15
    rbx = t321;

    // 0x180185e3b: xor rbx, rsi
    rbx = t322;

    // 0x180185e3e: imul rdi, rbp
    rdi = t323;

    // 0x180185e42: xor rdi, r10
    rdi = t324;

    // 0x180185e45: imul r12, rbp
    r12 = t325;

    // 0x180185e50: neg r12
    r12 = t326;

    // 0x180185e53: mov r15, qword ptr [rax + r12]
    r15 = 0x0;

    // 0x180185e61: imul rax, rbp
    rax = t327;

    // 0x180185e6c: neg rax
    rax = t328;

    // 0x180185e6f: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185e7d: imul rax, rbp
    rax = t329;

    // 0x180185e88: neg rax
    rax = t330;

    // 0x180185e8b: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x180185e8f: imul r13, rbp
    r13 = t331;

    // 0x180185e9a: neg r13
    r13 = t332;

    // 0x180185e9d: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x180185ea1: imul r9, rbp
    r9 = t333;

    // 0x180185eac: sub rax, r9
    rax = t334;

    // 0x180185eaf: mov r8, r14
    r8 = v9713;

    // 0x180185eb2: call rax
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t335;
    *(uint8_t*)0x7fff001fee4e = t336;
    *(uint8_t*)0x7fff001fee4d = t337;
    *(uint8_t*)0x7fff001fee4c = t338;
    *(uint8_t*)0x7fff001fee4b = t339;
    *(uint8_t*)0x7fff001fee4a = t340;
    *(uint8_t*)0x7fff001fee49 = t341;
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
    *(uint8_t*)0x7fff001fee7f = t342;
    *(uint8_t*)0x7fff001fee7e = t343;
    *(uint8_t*)0x7fff001fee7d = t344;
    *(uint8_t*)0x7fff001fee7c = t345;
    *(uint8_t*)0x7fff001fee7b = t346;
    *(uint8_t*)0x7fff001fee7a = t347;
    *(uint8_t*)0x7fff001fee79 = t348;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t349;
    *(uint8_t*)0x7fff001fee26 = t350;
    *(uint8_t*)0x7fff001fee25 = t351;
    *(uint8_t*)0x7fff001fee24 = t352;
    *(uint8_t*)0x7fff001fee23 = t353;
    *(uint8_t*)0x7fff001fee22 = t354;
    *(uint8_t*)0x7fff001fee21 = t355;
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
    *(uint8_t*)0x7fff001feebf = t356;
    *(uint8_t*)0x7fff001feebe = t357;
    *(uint8_t*)0x7fff001feebd = t358;
    *(uint8_t*)0x7fff001feebc = t359;
    *(uint8_t*)0x7fff001feebb = t360;
    *(uint8_t*)0x7fff001feeba = t361;
    *(uint8_t*)0x7fff001feeb9 = t362;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t363;
    *(uint8_t*)0x7fff001feec6 = t364;
    *(uint8_t*)0x7fff001feec5 = t365;
    *(uint8_t*)0x7fff001feec4 = t366;
    *(uint8_t*)0x7fff001feec3 = t367;
    *(uint8_t*)0x7fff001feec2 = t368;
    *(uint8_t*)0x7fff001feec1 = t369;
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
    *(uint8_t*)0x7fff001feee7 = t370;
    *(uint8_t*)0x7fff001feee6 = t371;
    *(uint8_t*)0x7fff001feee5 = t372;
    *(uint8_t*)0x7fff001feee4 = t373;
    *(uint8_t*)0x7fff001feee3 = t374;
    *(uint8_t*)0x7fff001feee2 = t375;
    *(uint8_t*)0x7fff001feee1 = t376;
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
    *(uint8_t*)0x7fff001feeff = t377;
    *(uint8_t*)0x7fff001feefe = t378;
    *(uint8_t*)0x7fff001feefd = t379;
    *(uint8_t*)0x7fff001feefc = t380;
    *(uint8_t*)0x7fff001feefb = t381;
    *(uint8_t*)0x7fff001feefa = t382;
    *(uint8_t*)0x7fff001feef9 = t383;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t384;
    *(uint8_t*)0x7fff001fef0e = t385;
    *(uint8_t*)0x7fff001fef0d = t386;
    *(uint8_t*)0x7fff001fef0c = t387;
    *(uint8_t*)0x7fff001fef0b = t388;
    *(uint8_t*)0x7fff001fef0a = t389;
    *(uint8_t*)0x7fff001fef09 = t390;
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
    *(uint8_t*)0x7fff001fef37 = t391;
    *(uint8_t*)0x7fff001fef36 = t392;
    *(uint8_t*)0x7fff001fef35 = t393;
    *(uint8_t*)0x7fff001fef34 = t394;
    *(uint8_t*)0x7fff001fef33 = t395;
    *(uint8_t*)0x7fff001fef32 = t396;
    *(uint8_t*)0x7fff001fef31 = t397;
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
    *(uint8_t*)0x7fff001fef67 = t398;
    *(uint8_t*)0x7fff001fef66 = t399;
    *(uint8_t*)0x7fff001fef65 = t400;
    *(uint8_t*)0x7fff001fef64 = t401;
    *(uint8_t*)0x7fff001fef63 = t402;
    *(uint8_t*)0x7fff001fef62 = t403;
    *(uint8_t*)0x7fff001fef61 = t404;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t405;
    *(uint8_t*)0x7fff001fef7e = t406;
    *(uint8_t*)0x7fff001fef7d = t407;
    *(uint8_t*)0x7fff001fef7c = t408;
    *(uint8_t*)0x7fff001fef7b = t409;
    *(uint8_t*)0x7fff001fef7a = t410;
    *(uint8_t*)0x7fff001fef79 = t411;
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
    *(uint8_t*)0x7fff001fefbf = t412;
    *(uint8_t*)0x7fff001fefbe = t413;
    *(uint8_t*)0x7fff001fefbd = t414;
    *(uint8_t*)0x7fff001fefbc = t415;
    *(uint8_t*)0x7fff001fefbb = t416;
    *(uint8_t*)0x7fff001fefba = t417;
    *(uint8_t*)0x7fff001fefb9 = t418;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d2806: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800546c0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800546d1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181418aea: push rbp
    *(uint8_t*)0x7fff001fee37 = t412;
    *(uint8_t*)0x7fff001fee36 = t413;
    *(uint8_t*)0x7fff001fee35 = t414;
    *(uint8_t*)0x7fff001fee34 = t415;
    *(uint8_t*)0x7fff001fee33 = t416;
    *(uint8_t*)0x7fff001fee32 = t417;
    *(uint8_t*)0x7fff001fee31 = t418;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181418af9: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xcb;
    *(uint8_t*)0x7fff001fed86 = 0xea;
    *(uint8_t*)0x7fff001fed85 = 0xdb;
    *(uint8_t*)0x7fff001fed84 = 0xcf;
    *(uint8_t*)0x7fff001fed83 = 0x22;
    *(uint8_t*)0x7fff001fed82 = 0x20;
    *(uint8_t*)0x7fff001fed81 = 0xa1;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x181418b05: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t419;
    *(uint8_t*)0x7fff001fee16 = t420;
    *(uint8_t*)0x7fff001fee15 = t421;
    *(uint8_t*)0x7fff001fee14 = t422;
    *(uint8_t*)0x7fff001fee13 = t423;
    *(uint8_t*)0x7fff001fee12 = t424;
    *(uint8_t*)0x7fff001fee11 = t425;
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x181418b0e: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t426;
    *(uint8_t*)0x7fff001fedde = t427;
    *(uint8_t*)0x7fff001feddd = t428;
    *(uint8_t*)0x7fff001feddc = t429;
    *(uint8_t*)0x7fff001feddb = t430;
    *(uint8_t*)0x7fff001fedda = t431;
    *(uint8_t*)0x7fff001fedd9 = t432;
    *(uint64_t*)0x7fff001fedd8 = v2818;

    // 0x181418b17: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x7f;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xb6;
    *(uint64_t*)0x7fff001fece8 = v2831;

    // 0x181418b3f: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf4a7d27671d9cb0d;

    // 0x181418b49: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2872;

    // 0x181418b5c: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf4a7d27671d9cb0e;

    // 0x181418b66: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2904;

    // 0x181418b94: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t433;
    *(uint8_t*)0x7fff001fed36 = t434;
    *(uint8_t*)0x7fff001fed35 = t435;
    *(uint8_t*)0x7fff001fed34 = t436;
    *(uint8_t*)0x7fff001fed33 = t437;
    *(uint8_t*)0x7fff001fed32 = t438;
    *(uint8_t*)0x7fff001fed31 = t439;
    *(uint64_t*)0x7fff001fed30 = v2951;

    // 0x181418baa: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t440;
    *(uint8_t*)0x7fff001fed2e = t441;
    *(uint8_t*)0x7fff001fed2d = t442;
    *(uint8_t*)0x7fff001fed2c = t443;
    *(uint8_t*)0x7fff001fed2b = t444;
    *(uint8_t*)0x7fff001fed2a = t445;
    *(uint8_t*)0x7fff001fed29 = t446;
    *(uint64_t*)0x7fff001fed28 = v2976;

    // 0x181418bb9: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t447;
    *(uint8_t*)0x7fff001fed46 = t448;
    *(uint8_t*)0x7fff001fed45 = t449;
    *(uint8_t*)0x7fff001fed44 = t450;
    *(uint8_t*)0x7fff001fed43 = t451;
    *(uint8_t*)0x7fff001fed42 = t452;
    *(uint8_t*)0x7fff001fed41 = t453;
    *(uint64_t*)0x7fff001fed40 = v2989;

    // 0x181418bc8: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t454;
    *(uint8_t*)0x7fff001fed16 = t455;
    *(uint8_t*)0x7fff001fed15 = t456;
    *(uint8_t*)0x7fff001fed14 = t457;
    *(uint8_t*)0x7fff001fed13 = t458;
    *(uint8_t*)0x7fff001fed12 = t459;
    *(uint8_t*)0x7fff001fed11 = t460;
    *(uint64_t*)0x7fff001fed10 = v3002;

    // 0x181418bd7: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t461;
    *(uint8_t*)0x7fff001fed9e = t462;
    *(uint8_t*)0x7fff001fed9d = t463;
    *(uint8_t*)0x7fff001fed9c = t464;
    *(uint8_t*)0x7fff001fed9b = t465;
    *(uint8_t*)0x7fff001fed9a = t466;
    *(uint8_t*)0x7fff001fed99 = t467;
    *(uint64_t*)0x7fff001fed98 = v3015;

    // 0x181418bee: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t468;
    *(uint8_t*)0x7fff001fecf6 = t469;
    *(uint8_t*)0x7fff001fecf5 = t470;
    *(uint8_t*)0x7fff001fecf4 = t471;
    *(uint8_t*)0x7fff001fecf3 = t472;
    *(uint8_t*)0x7fff001fecf2 = t473;
    *(uint8_t*)0x7fff001fecf1 = t474;
    *(uint64_t*)0x7fff001fecf0 = v3030;

    // 0x181418c05: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t475;
    *(uint8_t*)0x7fff001fecfe = t476;
    *(uint8_t*)0x7fff001fecfd = t477;
    *(uint8_t*)0x7fff001fecfc = t478;
    *(uint8_t*)0x7fff001fecfb = t479;
    *(uint8_t*)0x7fff001fecfa = t480;
    *(uint8_t*)0x7fff001fecf9 = t481;
    *(uint64_t*)0x7fff001fecf8 = v3045;

    // 0x181418c21: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3062;

    // 0x181418c28: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t482;
    *(uint8_t*)0x7fff001fed8e = t483;
    *(uint8_t*)0x7fff001fed8d = t484;
    *(uint8_t*)0x7fff001fed8c = t485;
    *(uint8_t*)0x7fff001fed8b = t486;
    *(uint8_t*)0x7fff001fed8a = t487;
    *(uint8_t*)0x7fff001fed89 = t488;
    *(uint64_t*)0x7fff001fed88 = v3075;

    // 0x181418c35: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3043;

    // 0x181418c43: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xcbd7a759b9b57985;

    // 0x181418c46: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x181418c56: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xcbd7a759b9b57986;

    // 0x181418c60: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3147;

    // 0x181418c93: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v2919;

    // 0x181418ce9: mov word ptr [rdi + rax], si
    *(uint16_t*)0x7fff001fece0 = 0xe9ec;

    // 0x181418d63: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xe0;
    *(uint8_t*)0x7fff001fed4e = 0x2f;
    *(uint8_t*)0x7fff001fed4d = 0x26;
    *(uint8_t*)0x7fff001fed4c = 0xd3;
    *(uint8_t*)0x7fff001fed4b = 0x9c;
    *(uint8_t*)0x7fff001fed4a = 0x46;
    *(uint8_t*)0x7fff001fed49 = 0xa5;
    *(uint64_t*)0x7fff001fed48 = v3398;

    // 0x181418d7c: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t489;
    *(uint8_t*)0x7fff001fed06 = t490;
    *(uint8_t*)0x7fff001fed05 = t491;
    *(uint8_t*)0x7fff001fed04 = t492;
    *(uint8_t*)0x7fff001fed03 = t493;
    *(uint8_t*)0x7fff001fed02 = t494;
    *(uint8_t*)0x7fff001fed01 = t495;
    *(uint64_t*)0x7fff001fed00 = v3423;

    // 0x181418d86: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x65;
    *(uint8_t*)0x7fff001fed0e = 0x7f;
    *(uint8_t*)0x7fff001fed0d = 0xc4;
    *(uint8_t*)0x7fff001fed0c = 0xa1;
    *(uint8_t*)0x7fff001fed0b = 0x7;
    *(uint8_t*)0x7fff001fed0a = 0xa0;
    *(uint8_t*)0x7fff001fed09 = 0x95;
    *(uint64_t*)0x7fff001fed08 = v3438;

    // 0x181418d8d: mov dword ptr [rdi + rcx], eax
    *(uint8_t*)0x7fff001fece3 = t493;
    *(uint8_t*)0x7fff001fece2 = t494;
    *(uint8_t*)0x7fff001fece1 = t495;
    *(uint32_t*)0x7fff001fece0 = t496;

    // 0x181418db4: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3273;

    // 0x181418dcc: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t497;
    *(uint8_t*)0x7fff001fed3e = t498;
    *(uint8_t*)0x7fff001fed3d = t499;
    *(uint8_t*)0x7fff001fed3c = t500;
    *(uint8_t*)0x7fff001fed3b = t501;
    *(uint8_t*)0x7fff001fed3a = t502;
    *(uint8_t*)0x7fff001fed39 = t503;
    *(uint64_t*)0x7fff001fed38 = v3526;

    // 0x181418ddd: mov qword ptr [rsi + rax], rcx
    *(uint8_t*)0x7fff001fece7 = t497;
    *(uint8_t*)0x7fff001fece6 = t498;
    *(uint8_t*)0x7fff001fece5 = t499;
    *(uint8_t*)0x7fff001fece4 = t500;
    *(uint8_t*)0x7fff001fece3 = t501;
    *(uint8_t*)0x7fff001fece2 = t502;
    *(uint8_t*)0x7fff001fece1 = t503;
    *(uint64_t*)0x7fff001fece0 = v3526;

    // 0x181418e0b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3595;

    // 0x181418e17: mov esi, ecx
    *(bytes<0>*)<sym> = t504;

    // 0x181418e19: and esi, eax
    *(bytes<0>*)<sym> = t505;

    // 0x181418e1b: add esi, esi
    *(bytes<0>*)<sym> = t506;

    // 0x181418e1d: lea r15d, [r11 + rax]
    *(bytes<0>*)<sym> = t507;

    // 0x181418e26: and r15d, edi
    *(bytes<0>*)<sym> = t508;

    // 0x181418e29: neg esi
    *(bytes<0>*)<sym> = t509;

    // 0x181418e2b: add esi, r11d
    *(bytes<0>*)<sym> = t510;

    // 0x181418e2e: add esi, 0x11107e
    *(bytes<0>*)<sym> = t511;

    // 0x181418e34: and esi, edi
    *(bytes<0>*)<sym> = t512;

    // 0x181418e44: and r8d, 0x3616a
    *(bytes<0>*)<sym> = t513;

    // 0x181418e4e: cmp r15d, eax
    *(bytes<0>*)<sym> = t514;

    // 0x181418e57: cmp esi, r15d
    *(bytes<0>*)<sym> = t515;

    // 0x181418e5d: add r9d, r11d
    *(bytes<0>*)<sym> = t516;

    // 0x181418e66: lea eax, [r9 + r15]
    *(bytes<0>*)<sym> = t517;

    // 0x181418e6d: and r13d, edi
    *(bytes<0>*)<sym> = t518;

    // 0x181418e70: sub eax, r8d
    *(bytes<0>*)<sym> = t519;

    // 0x181418e73: sub eax, ebx
    *(bytes<0>*)<sym> = t520;

    // 0x181418e75: and edi, eax
    *(bytes<0>*)<sym> = t521;

    // 0x181418e7e: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x181418e85: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t522;
    *(uint8_t*)0x7fff001fede6 = t523;
    *(uint8_t*)0x7fff001fede5 = t524;
    *(uint8_t*)0x7fff001fede4 = t525;
    *(uint8_t*)0x7fff001fede3 = t526;
    *(uint8_t*)0x7fff001fede2 = t527;
    *(uint8_t*)0x7fff001fede1 = t528;
    *(uint64_t*)0x7fff001fede0 = v3616;

    // 0x181418e94: and ecx, 0x2711f
    *(bytes<0>*)<sym> = t529;

    // 0x181418e9c: cmp r13d, r15d
    *(bytes<0>*)<sym> = t530;

    // 0x181418ea5: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t531;

    // 0x181418eb0: and r15d, r11d
    *(bytes<0>*)<sym> = t532;

    // 0x181418eb3: or r15d, eax
    *(bytes<0>*)<sym> = t533;

    // 0x181418eb8: cmp edi, r13d
    *(bytes<0>*)<sym> = t534;

    // 0x181418ec0: or r8d, ebx
    *(bytes<0>*)<sym> = t535;

    // 0x181418ec7: and edi, ebx
    *(bytes<0>*)<sym> = t536;

    // 0x181418ec9: or edi, eax
    *(bytes<0>*)<sym> = t537;

    // 0x181418ecb: add edi, ecx
    *(bytes<0>*)<sym> = t538;

    // 0x181418ecd: add r15d, r12d
    *(bytes<0>*)<sym> = t539;

    // 0x181418ed0: sub r15d, edi
    *(bytes<0>*)<sym> = t540;

    // 0x181418ee0: add r15d, 0x3388f
    *(bytes<0>*)<sym> = t541;

    // 0x181418ef1: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t542;
    *(uint8_t*)0x7fff001fed5e = t543;
    *(uint8_t*)0x7fff001fed5d = t544;
    *(uint8_t*)0x7fff001fed5c = t545;
    *(uint8_t*)0x7fff001fed5b = t546;
    *(uint8_t*)0x7fff001fed5a = t547;
    *(uint8_t*)0x7fff001fed59 = t548;
    *(uint64_t*)0x7fff001fed58 = v4007;

    // 0x181418f29: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4072;

    // 0x181418f7c: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x28;
    *(uint8_t*)0x7fff001fed56 = 0x3c;
    *(uint8_t*)0x7fff001fed55 = 0x78;
    *(uint8_t*)0x7fff001fed54 = 0x2f;
    *(uint8_t*)0x7fff001fed53 = 0x1d;
    *(uint8_t*)0x7fff001fed52 = 0x57;
    *(uint8_t*)0x7fff001fed51 = 0xfb;
    *(uint64_t*)0x7fff001fed50 = v4172;

    // 0x18141904d: mov dword ptr [rbp - 0x18], edx
    *(uint32_t*)0x7fff001fee18 = 0x9c66aa30;

    // 0x18141905f: mov dword ptr [rbp - 0x6c], edx
    *(uint8_t*)0x7fff001fedc7 = 0x63;
    *(uint8_t*)0x7fff001fedc6 = 0xb8;
    *(uint8_t*)0x7fff001fedc5 = 0xb6;
    *(uint8_t*)0x7fff001fedc4 = 0x6e;
    *(uint32_t*)0x7fff001fedc4 = 0x63b8b66e;

    // 0x18141917d: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18141918f: cmp r9w, r8w
    *(bytes<0>*)<sym> = 0x9;

    // 0x18141919b: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814191ae: cmp bx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814191e1: cmp al, cl
    *(bytes<0>*)<sym> = 0xff;

    // 0x1814191e9: cmp cl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1814191f9: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x181419363: mov dword ptr [rbp - 0x68], ebx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = t549;
    *(uint32_t*)0x7fff001fedc8 = t550;

    // 0x1814193a1: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814193aa: mov dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = 0x1;
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x1814193d9: and r10d, ebx
    *(bytes<0>*)<sym> = t551;

    // 0x1814193eb: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181419421: mov qword ptr [rcx + r9], r15
    *(uint8_t*)0x7fff001fece7 = t552;
    *(uint8_t*)0x7fff001fece6 = t553;
    *(uint8_t*)0x7fff001fece5 = t554;
    *(uint8_t*)0x7fff001fece4 = t555;
    *(uint8_t*)0x7fff001fece3 = t556;
    *(uint8_t*)0x7fff001fece2 = t557;
    *(uint8_t*)0x7fff001fece1 = t558;
    *(uint64_t*)0x7fff001fece0 = v4014;

    // 0x18141943b: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181419473: mov dword ptr [rbp - 0x64], r9d
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint32_t*)0x7fff001fedcc = 0x1;

    // 0x1814194ff: and r10d, ebx
    *(bytes<0>*)<sym> = t559;

    // 0x181419502: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t560;
    *(uint8_t*)0x7fff001fedae = t561;
    *(uint8_t*)0x7fff001fedad = t562;
    *(uint8_t*)0x7fff001fedac = t563;
    *(uint8_t*)0x7fff001fedab = t564;
    *(uint8_t*)0x7fff001fedaa = t565;
    *(uint8_t*)0x7fff001feda9 = t566;
    *(uint64_t*)0x7fff001feda8 = v5960;

    // 0x181419513: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0xac;

    // 0x181419520: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5999;

    // 0x18141953b: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t567;
    *(uint8_t*)0x7fff001fed6e = t568;
    *(uint8_t*)0x7fff001fed6d = t569;
    *(uint8_t*)0x7fff001fed6c = t570;
    *(uint8_t*)0x7fff001fed6b = t571;
    *(uint8_t*)0x7fff001fed6a = t572;
    *(uint8_t*)0x7fff001fed69 = t573;
    *(uint64_t*)0x7fff001fed68 = v6031;

    // 0x181419586: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t574;
    *(uint8_t*)0x7fff001fed76 = t575;
    *(uint8_t*)0x7fff001fed75 = t576;
    *(uint8_t*)0x7fff001fed74 = t577;
    *(uint8_t*)0x7fff001fed73 = t578;
    *(uint8_t*)0x7fff001fed72 = t579;
    *(uint8_t*)0x7fff001fed71 = t580;
    *(uint64_t*)0x7fff001fed70 = v6125;

    // 0x1814195be: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6189;

    // 0x1814196e6: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6545;

    // 0x1814196f7: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = t581;
    *(uint8_t*)0x7fff001fee2c = t581;

    // 0x1814196fd: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6582;

    // 0x181419730: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t582;
    *(uint8_t*)0x7fff001fed66 = t583;
    *(uint8_t*)0x7fff001fed65 = t584;
    *(uint8_t*)0x7fff001fed64 = t585;
    *(uint8_t*)0x7fff001fed63 = t586;
    *(uint8_t*)0x7fff001fed62 = t587;
    *(uint8_t*)0x7fff001fed61 = t588;
    *(uint64_t*)0x7fff001fed60 = v6651;

    // 0x181419754: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6697;

    // 0x181419765: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4b9b8b2d08c88cb9;

    // 0x181419768: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x181419776: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4b9b8b2d08c88cba;

    // 0x18141977c: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x1b;
    *(uint8_t*)0x7fff001fedbe = 0xa9;
    *(uint8_t*)0x7fff001fedbd = 0x64;
    *(uint8_t*)0x7fff001fedbc = 0x30;
    *(uint8_t*)0x7fff001fedbb = 0x8e;
    *(uint8_t*)0x7fff001fedba = 0x84;
    *(uint8_t*)0x7fff001fedb9 = 0x1b;
    *(uint64_t*)0x7fff001fedb8 = v4029;

    // 0x181419784: mov byte ptr [rbp - 1], r11b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x181419800: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6890;

    // 0x181419815: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xadfe40b45aab1bc2;

    // 0x18141986b: cmp r12, rax
    *(bytes<0>*)<sym> = 0x5127fdabc0ce6cf9;

    // 0x1814198aa: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd76c8016504793de;

    // 0x1814198b0: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v7086;

    // 0x181419a17: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7392;

    // 0x181419a1e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t589;
    *(uint8_t*)0x7fff001fee1e = t590;
    *(uint8_t*)0x7fff001fee1d = t591;
    *(uint8_t*)0x7fff001fee1c = t592;
    *(uint8_t*)0x7fff001fee1b = t593;
    *(uint8_t*)0x7fff001fee1a = t594;
    *(uint8_t*)0x7fff001fee19 = t595;
    *(uint64_t*)0x7fff001fee18 = v7540;

    // 0x181419ac4: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7713;

    // 0x181419b31: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xc0000008;

    // 0x181419b4b: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x181419b66: mov dword ptr [rsi + r8], r9d
    *(uint8_t*)0x7fff001fece3 = 0x63;
    *(uint8_t*)0x7fff001fece2 = 0xb8;
    *(uint8_t*)0x7fff001fece1 = 0xb6;
    *(uint32_t*)0x7fff001fece0 = 0x63b8b66e;

    // 0x181419c8b: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8378;

    // 0x181419ca8: mov qword ptr [r11], rbx
    *(uint8_t*)0x7fff001fee47 = t596;
    *(uint8_t*)0x7fff001fee46 = t597;
    *(uint8_t*)0x7fff001fee45 = t598;
    *(uint8_t*)0x7fff001fee44 = t599;
    *(uint8_t*)0x7fff001fee43 = t600;
    *(uint8_t*)0x7fff001fee42 = t601;
    *(uint8_t*)0x7fff001fee41 = t602;
    *(uint64_t*)0x7fff001fee40 = v8407;

    // 0x181419cab: mov qword ptr [r11 + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = t603;
    *(uint8_t*)0x7fff001fee7e = t604;
    *(uint8_t*)0x7fff001fee7d = t605;
    *(uint8_t*)0x7fff001fee7c = t606;
    *(uint8_t*)0x7fff001fee7b = t607;
    *(uint8_t*)0x7fff001fee7a = t608;
    *(uint8_t*)0x7fff001fee79 = t609;
    *(uint64_t*)0x7fff001fee78 = v7828;

    // 0x181419caf: mov qword ptr [r11 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t610;
    *(uint8_t*)0x7fff001feebe = t611;
    *(uint8_t*)0x7fff001feebd = t612;
    *(uint8_t*)0x7fff001feebc = t613;
    *(uint8_t*)0x7fff001feebb = t614;
    *(uint8_t*)0x7fff001feeba = t615;
    *(uint8_t*)0x7fff001feeb9 = t616;
    *(uint64_t*)0x7fff001feeb8 = v8178;

    // 0x181419cb3: mov qword ptr [r11 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t617;
    *(uint8_t*)0x7fff001feec6 = t618;
    *(uint8_t*)0x7fff001feec5 = t619;
    *(uint8_t*)0x7fff001feec4 = t620;
    *(uint8_t*)0x7fff001feec3 = t621;
    *(uint8_t*)0x7fff001feec2 = t622;
    *(uint8_t*)0x7fff001feec1 = t623;
    *(uint64_t*)0x7fff001feec0 = v8348;

    // 0x181419cc0: movzx ecx, cl
    *(bytes<0>*)<sym> = t624;
    *(bytes<0>*)<sym> = t625;

    // 0x181419cc5: and ebx, ecx
    *(bytes<0>*)<sym> = t626;

    // 0x181419cf3: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t627;
    *(uint8_t*)0x7fff001fee26 = t628;
    *(uint8_t*)0x7fff001fee25 = t629;
    *(uint8_t*)0x7fff001fee24 = t630;
    *(uint8_t*)0x7fff001fee23 = t631;
    *(uint8_t*)0x7fff001fee22 = t632;
    *(uint8_t*)0x7fff001fee21 = t633;
    *(uint64_t*)0x7fff001fee20 = v8504;

    // 0x181419cfe: mov qword ptr [r11 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t634;
    *(uint8_t*)0x7fff001feefe = t635;
    *(uint8_t*)0x7fff001feefd = t636;
    *(uint8_t*)0x7fff001feefc = t637;
    *(uint8_t*)0x7fff001feefb = t638;
    *(uint8_t*)0x7fff001feefa = t639;
    *(uint8_t*)0x7fff001feef9 = t640;
    *(uint64_t*)0x7fff001feef8 = v8526;

    // 0x181419d21: mov qword ptr [r11 + 0xc0], rcx
    *(uint8_t*)0x7fff001fef07 = t641;
    *(uint8_t*)0x7fff001fef06 = t642;
    *(uint8_t*)0x7fff001fef05 = t643;
    *(uint8_t*)0x7fff001fef04 = t644;
    *(uint8_t*)0x7fff001fef03 = t645;
    *(uint8_t*)0x7fff001fef02 = t646;
    *(uint8_t*)0x7fff001fef01 = t647;
    *(uint64_t*)0x7fff001fef00 = v8562;

    // 0x181419d69: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t648;
    *(uint8_t*)0x7fff001fee06 = t649;
    *(uint8_t*)0x7fff001fee05 = t650;
    *(uint8_t*)0x7fff001fee04 = t651;
    *(uint8_t*)0x7fff001fee03 = t652;
    *(uint8_t*)0x7fff001fee02 = t653;
    *(uint8_t*)0x7fff001fee01 = t654;
    *(uint64_t*)0x7fff001fee00 = v8623;

    // 0x181419db7: mov qword ptr [r11 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t655;
    *(uint8_t*)0x7fff001fef0e = t656;
    *(uint8_t*)0x7fff001fef0d = t657;
    *(uint8_t*)0x7fff001fef0c = t658;
    *(uint8_t*)0x7fff001fef0b = t659;
    *(uint8_t*)0x7fff001fef0a = t660;
    *(uint8_t*)0x7fff001fef09 = t661;
    *(uint64_t*)0x7fff001fef08 = v8722;

    // 0x181419e15: and ecx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t662;

    // 0x181419e20: and ecx, eax
    *(bytes<0>*)<sym> = t663;

    // 0x181419e22: and ecx, ebx
    *(bytes<0>*)<sym> = t664;

    // 0x181419e29: movzx eax, al
    *(bytes<0>*)<sym> = t665;
    *(bytes<0>*)<sym> = t666;

    // 0x181419e2c: and eax, ecx
    *(bytes<0>*)<sym> = t667;

    // 0x181419e2e: and eax, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t668;

    // 0x181419e31: and eax, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = t669;

    // 0x181419eda: mov qword ptr [rdi + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t670;
    *(uint8_t*)0x7fff001fef36 = t671;
    *(uint8_t*)0x7fff001fef35 = t672;
    *(uint8_t*)0x7fff001fef34 = t673;
    *(uint8_t*)0x7fff001fef33 = t674;
    *(uint8_t*)0x7fff001fef32 = t675;
    *(uint8_t*)0x7fff001fef31 = t676;
    *(uint64_t*)0x7fff001fef30 = v9084;

    // 0x181419ef6: mov qword ptr [rdi + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t677;
    *(uint8_t*)0x7fff001fef66 = t678;
    *(uint8_t*)0x7fff001fef65 = t679;
    *(uint8_t*)0x7fff001fef64 = t680;
    *(uint8_t*)0x7fff001fef63 = t681;
    *(uint8_t*)0x7fff001fef62 = t682;
    *(uint8_t*)0x7fff001fef61 = t683;
    *(uint64_t*)0x7fff001fef60 = v9121;

    // 0x181419f28: mov qword ptr [rdi + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t684;
    *(uint8_t*)0x7fff001fef7e = t685;
    *(uint8_t*)0x7fff001fef7d = t686;
    *(uint8_t*)0x7fff001fef7c = t687;
    *(uint8_t*)0x7fff001fef7b = t688;
    *(uint8_t*)0x7fff001fef7a = t689;
    *(uint8_t*)0x7fff001fef79 = t690;
    *(uint64_t*)0x7fff001fef78 = v9183;

    // 0x181419f51: mov qword ptr [rdi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9241;

    // 0x181419f76: mov qword ptr [rdi + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t691;
    *(uint8_t*)0x7fff001fefbe = t692;
    *(uint8_t*)0x7fff001fefbd = t693;
    *(uint8_t*)0x7fff001fefbc = t694;
    *(uint8_t*)0x7fff001fefbb = t695;
    *(uint8_t*)0x7fff001fefba = t696;
    *(uint8_t*)0x7fff001fefb9 = t697;
    *(uint64_t*)0x7fff001fefb8 = v9270;

    // 0x181419fa7: mov qword ptr [rdi + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9313;

    // 0x1803cbed9: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xbe;
    *(uint64_t*)0x7fff001fee38 = 0x1803cbede;

    // 0x1803cbee6: call 0x180185c19
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xbe;
    *(uint64_t*)0x7fff001feff8 = 0x1803cbeeb;

    // 0x180185c19: push r15
    *(uint8_t*)0x7fff001feff7 = t698;
    *(uint8_t*)0x7fff001feff6 = t699;
    *(uint8_t*)0x7fff001feff5 = t700;
    *(uint8_t*)0x7fff001feff4 = t701;
    *(uint8_t*)0x7fff001feff3 = t702;
    *(uint8_t*)0x7fff001feff2 = t703;
    *(uint8_t*)0x7fff001feff1 = t704;
    *(uint64_t*)0x7fff001feff0 = v9450;

    // 0x180185c1b: push r14
    *(uint8_t*)0x7fff001fefef = t705;
    *(uint8_t*)0x7fff001fefee = t706;
    *(uint8_t*)0x7fff001fefed = t707;
    *(uint8_t*)0x7fff001fefec = t708;
    *(uint8_t*)0x7fff001fefeb = t709;
    *(uint8_t*)0x7fff001fefea = t710;
    *(uint8_t*)0x7fff001fefe9 = t711;
    *(uint64_t*)0x7fff001fefe8 = v9454;

    // 0x180185c1d: push r13
    *(uint8_t*)0x7fff001fefe7 = t712;
    *(uint8_t*)0x7fff001fefe6 = t713;
    *(uint8_t*)0x7fff001fefe5 = t714;
    *(uint8_t*)0x7fff001fefe4 = t715;
    *(uint8_t*)0x7fff001fefe3 = t716;
    *(uint8_t*)0x7fff001fefe2 = t717;
    *(uint8_t*)0x7fff001fefe1 = t718;
    *(uint64_t*)0x7fff001fefe0 = v9474;

    // 0x180185c1f: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9464;

    // 0x180185c21: push rsi
    *(uint8_t*)0x7fff001fefd7 = t719;
    *(uint8_t*)0x7fff001fefd6 = t720;
    *(uint8_t*)0x7fff001fefd5 = t721;
    *(uint8_t*)0x7fff001fefd4 = t722;
    *(uint8_t*)0x7fff001fefd3 = t723;
    *(uint8_t*)0x7fff001fefd2 = t724;
    *(uint8_t*)0x7fff001fefd1 = t725;
    *(uint64_t*)0x7fff001fefd0 = v9470;

    // 0x180185c22: push rdi
    *(uint8_t*)0x7fff001fefcf = t726;
    *(uint8_t*)0x7fff001fefce = t727;
    *(uint8_t*)0x7fff001fefcd = t728;
    *(uint8_t*)0x7fff001fefcc = t729;
    *(uint8_t*)0x7fff001fefcb = t730;
    *(uint8_t*)0x7fff001fefca = t731;
    *(uint8_t*)0x7fff001fefc9 = t732;
    *(uint64_t*)0x7fff001fefc8 = v9428;

    // 0x180185c23: push rbp
    *(uint8_t*)0x7fff001fefc7 = t733;
    *(uint8_t*)0x7fff001fefc6 = t734;
    *(uint8_t*)0x7fff001fefc5 = t735;
    *(uint8_t*)0x7fff001fefc4 = t736;
    *(uint8_t*)0x7fff001fefc3 = t737;
    *(uint8_t*)0x7fff001fefc2 = t738;
    *(uint8_t*)0x7fff001fefc1 = t739;
    *(uint64_t*)0x7fff001fefc0 = v9484;

    // 0x180185c24: push rbx
    *(uint8_t*)0x7fff001fefbf = t740;
    *(uint8_t*)0x7fff001fefbe = t741;
    *(uint8_t*)0x7fff001fefbd = t742;
    *(uint8_t*)0x7fff001fefbc = t743;
    *(uint8_t*)0x7fff001fefbb = t744;
    *(uint8_t*)0x7fff001fefba = t745;
    *(uint8_t*)0x7fff001fefb9 = t746;
    *(uint64_t*)0x7fff001fefb8 = v9462;

    // 0x180185cb5: test r8, r8
    *(bytes<0>*)<sym> = v9612;

    // 0x180185cb8: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef9f = t747;
    *(uint8_t*)0x7fff001fef9e = t748;
    *(uint8_t*)0x7fff001fef9d = t749;
    *(uint8_t*)0x7fff001fef9c = t750;
    *(uint8_t*)0x7fff001fef9b = t751;
    *(uint8_t*)0x7fff001fef9a = t752;
    *(uint8_t*)0x7fff001fef99 = t753;
    *(uint64_t*)0x7fff001fef98 = v9612;

    // 0x180185eb2: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x18;
    *(uint8_t*)0x7fff001fef69 = 0x5e;
    *(uint64_t*)0x7fff001fef68 = 0x180185eb4;

    // 0xd019f262c5cd8a6d: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t754;
    *(uint8_t*)0xd019f262c5cd8a6d = t754;

    // 0xd019f262c5cd8a6f: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t755;
    *(uint8_t*)0xd019f262c5cd8a6d = t755;

    // 0xd019f262c5cd8a71: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t756;
    *(uint8_t*)0xd019f262c5cd8a6d = t756;

    // 0xd019f262c5cd8a73: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t757;
    *(uint8_t*)0xd019f262c5cd8a6d = t757;

    // 0xd019f262c5cd8a75: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t758;
    *(uint8_t*)0xd019f262c5cd8a6d = t758;

    // 0xd019f262c5cd8a77: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t759;
    *(uint8_t*)0xd019f262c5cd8a6d = t759;

    // 0xd019f262c5cd8a79: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t760;
    *(uint8_t*)0xd019f262c5cd8a6d = t760;

    // 0xd019f262c5cd8a7b: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t761;
    *(uint8_t*)0xd019f262c5cd8a6d = t761;

    // 0xd019f262c5cd8a7d: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t762;
    *(uint8_t*)0xd019f262c5cd8a6d = t762;

    // 0xd019f262c5cd8a7f: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t763;
    *(uint8_t*)0xd019f262c5cd8a6d = t763;

    // 0xd019f262c5cd8a81: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t764;
    *(uint8_t*)0xd019f262c5cd8a6d = t764;

    // 0xd019f262c5cd8a83: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t765;
    *(uint8_t*)0xd019f262c5cd8a6d = t765;

    // 0xd019f262c5cd8a85: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t766;
    *(uint8_t*)0xd019f262c5cd8a6d = t766;

    // 0xd019f262c5cd8a87: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t767;
    *(uint8_t*)0xd019f262c5cd8a6d = t767;

    // 0xd019f262c5cd8a89: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t768;
    *(uint8_t*)0xd019f262c5cd8a6d = t768;

    // 0xd019f262c5cd8a8b: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t769;
    *(uint8_t*)0xd019f262c5cd8a6d = t769;

    // 0xd019f262c5cd8a8d: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t770;
    *(uint8_t*)0xd019f262c5cd8a6d = t770;

    // 0xd019f262c5cd8a8f: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t771;
    *(uint8_t*)0xd019f262c5cd8a6d = t771;

    // 0xd019f262c5cd8a91: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t772;
    *(uint8_t*)0xd019f262c5cd8a6d = t772;

    // 0xd019f262c5cd8a93: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t773;
    *(uint8_t*)0xd019f262c5cd8a6d = t773;

    // 0xd019f262c5cd8a95: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t774;
    *(uint8_t*)0xd019f262c5cd8a6d = t774;

    // 0xd019f262c5cd8a97: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t775;
    *(uint8_t*)0xd019f262c5cd8a6d = t775;

    // 0xd019f262c5cd8a99: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t776;
    *(uint8_t*)0xd019f262c5cd8a6d = t776;

    // 0xd019f262c5cd8a9b: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t777;
    *(uint8_t*)0xd019f262c5cd8a6d = t777;

    // 0xd019f262c5cd8a9d: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t778;
    *(uint8_t*)0xd019f262c5cd8a6d = t778;

    // 0xd019f262c5cd8a9f: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t779;
    *(uint8_t*)0xd019f262c5cd8a6d = t779;

    // 0xd019f262c5cd8aa1: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t780;
    *(uint8_t*)0xd019f262c5cd8a6d = t780;

    // 0xd019f262c5cd8aa3: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t781;
    *(uint8_t*)0xd019f262c5cd8a6d = t781;

    // 0xd019f262c5cd8aa5: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t782;
    *(uint8_t*)0xd019f262c5cd8a6d = t782;

    // 0xd019f262c5cd8aa7: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t783;
    *(uint8_t*)0xd019f262c5cd8a6d = t783;

    // 0xd019f262c5cd8aa9: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t784;
    *(uint8_t*)0xd019f262c5cd8a6d = t784;

    // 0xd019f262c5cd8aab: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t785;
    *(uint8_t*)0xd019f262c5cd8a6d = t785;

    // 0xd019f262c5cd8aad: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t786;
    *(uint8_t*)0xd019f262c5cd8a6d = t786;

    // 0xd019f262c5cd8aaf: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t787;
    *(uint8_t*)0xd019f262c5cd8a6d = t787;

    // 0xd019f262c5cd8ab1: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t788;
    *(uint8_t*)0xd019f262c5cd8a6d = t788;

    // 0xd019f262c5cd8ab3: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t789;
    *(uint8_t*)0xd019f262c5cd8a6d = t789;

    // 0xd019f262c5cd8ab5: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t790;
    *(uint8_t*)0xd019f262c5cd8a6d = t790;

    // 0xd019f262c5cd8ab7: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t791;
    *(uint8_t*)0xd019f262c5cd8a6d = t791;

    // 0xd019f262c5cd8ab9: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t792;
    *(uint8_t*)0xd019f262c5cd8a6d = t792;

    // 0xd019f262c5cd8abb: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t793;
    *(uint8_t*)0xd019f262c5cd8a6d = t793;

    // 0xd019f262c5cd8abd: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t794;
    *(uint8_t*)0xd019f262c5cd8a6d = t794;

    // 0xd019f262c5cd8abf: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t795;
    *(uint8_t*)0xd019f262c5cd8a6d = t795;

    // 0xd019f262c5cd8ac1: add byte ptr [rax], al
    *(uint8_t*)0xd019f262c5cd8a6d = t796;
    *(uint8_t*)0xd019f262c5cd8a6d = t796;
```
