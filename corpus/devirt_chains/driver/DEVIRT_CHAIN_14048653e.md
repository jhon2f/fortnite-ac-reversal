# Devirtualized pseudocode — chain driver_14048653e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048653e` |
| seed | `0x35606218cd844239` |
| insns_emulated | `4000` |
| expected_insns | `1541` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa788e4a9b1344192` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1442 |
| raw mem_writes | 6457 |
| stmts after lifting | 3247 |
| constant-only writes before fold | 1597 |
| constant-only writes after fold  | 1597 |
| byte-stores coalesced | 176 |
| stmts killed by DCE | 944 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.18 |

## Final register state (meta.final_regs)

```
   rax = 0xa788e4a9b1342f16
   rcx = 0x354e97698f47eedd
   rdx = 0xc20d97da491705c3
   r12 = 0x600000000400
   r13 = 0x7fff001ff0c0
   rsp = 0x7fff001fefa8
   rip = 0xa788e4a9b1344194
```

## CSE common sub-expressions

```
    t1 = (v3031 + v3012)
    t2 = (v3052 + v3012)
    t3 = (v3073 + v3012)
    t4 = zext<?>(v3500)
    t5 = (v3804 - v3529)
    t6 = (v3841 + v3833)
    t7 = (v3851 + v3529)
    t8 = (v4328 & v4324)
    t9 = (v4330 + v4330)
   t10 = (v4324 + v4326)
   t11 = (v4345 - v4337)
   t12 = (v4382 & v4380)
   t13 = (v4353 & v4380)
   t14 = (v4398 >> 0x23)
   t15 = (v4326 >> 0x22)
   t16 = zext<?>(v4414)
   t17 = (v4355 & v4380)
   t18 = concat(0x0, (((~(v4438) & ~(v4442)) == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v4446)
   t20 = zext<?>(v4462)
   t21 = zext<?>(v4471)
   t22 = zext<?>(v4480)
   t23 = (v4481 << 0x23)
   t24 = (v4489 | v4422)
   t25 = (v4524 + v4496)
   t26 = (v4558 - v4302)
   t27 = (v4560 - v4376)
   t28 = (v4584 + v4592)
   t29 = zext<?>(v5242)
   t30 = (v5841 - v5848)
   t31 = (v5850 + v5832)
   t32 = (v5872 - v5848)
   t33 = (v5874 - v5868)
   t34 = (v5868 + v5848)
   t35 = (v6060 - v5904)
   t36 = (v6076 + v6068)
   t37 = (v6101 - v5904)
   t38 = (v6109 - v6086)
   t39 = (v6125 + v6117)
   t40 = (v6086 + v5904)
   t41 = (v6143 + v6135)
   t42 = (v6168 ^ v6166)
   t43 = (v6172 * v6166)
   t44 = (v6183 >> 0x3c)
   t45 = (v6209 >> 0x32)
   t46 = zext<?>(v6220)
   t47 = (v6213 >> (zext<64>(extract<7:0>(v6185)) & 0x3f))
   t48 = (v6223 ^ v6179)
   t49 = (v6239 ^ v6237)
   t50 = (v6241 * v6237)
   t51 = (v6252 >> 0x3c)
   t52 = (v6261 >> 0x32)
   t53 = zext<?>(v6272)
   t54 = (v6265 >> (zext<64>(extract<7:0>(v6254)) & 0x3f))
   t55 = (v6230 * v6166)
   t56 = (v6288 ^ v6286)
   t57 = (v6290 * v6286)
   t58 = (v6301 >> 0x3c)
   t59 = (v6310 >> 0x32)
   t60 = zext<?>(v6321)
   t61 = (v6314 >> (zext<64>(extract<7:0>(v6303)) & 0x3f))
   t62 = (v6275 ^ v6248)
   t63 = (v6331 * v6237)
   t64 = (v6324 ^ v6297)
   t65 = (v6342 * v6286)
   t66 = (v6349 ^ v6282)
   t67 = (v6375 ^ v6360)
   t68 = (v6377 * v6360)
   t69 = (v6388 >> 0x3c)
   t70 = (v6397 >> 0x32)
   t71 = zext<?>(v6408)
   t72 = (v6401 >> (zext<64>(extract<7:0>(v6390)) & 0x3f))
   t73 = (v6418 ^ v6353)
   t74 = (v6411 ^ v6384)
   t75 = (v6427 * v6360)
   t76 = (v6434 ^ v6282)
   t77 = (v6445 ^ v6438)
   t78 = (v6338 ^ v6282)
   t79 = (v6472 + v6454)
   t80 = (v6447 | v6420)
   t81 = concat(0x0, ((v6494 == 1) ? 0x1 : 0x0))
   t82 = (v6500 ^ v6498)
   t83 = (v6502 * v6498)
   t84 = (v6513 >> 0x3c)
   t85 = (v6522 >> 0x32)
   t86 = zext<?>(v6533)
   t87 = (v6526 >> (zext<64>(extract<7:0>(v6515)) & 0x3f))
   t88 = (v6536 ^ v6509)
   t89 = (v6543 * v6498)
   t90 = (v6550 ^ v6282)
   t91 = concat(0x0, ((v6569 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v6575)
   t93 = (v6474 * v6583)
   t94 = (v6740 - v6727)
   t95 = (v6763 + v6727)
   t96 = (v7066 - v7058)
   t97 = (v7076 + v7068)
   t98 = (v7090 ^ v7086)
   t99 = (v7092 * v7086)
  t100 = (v7103 >> 0x3c)
  t101 = (v7129 >> 0x12)
  t102 = zext<?>(v7140)
  t103 = (v7133 >> (zext<64>(extract<7:0>(v7105)) & 0x3f))
  t104 = (v7143 ^ v7099)
  t105 = (v7164 * v7086)
  t106 = (v7177 ^ v7175)
  t107 = (v7181 * v7175)
  t108 = (v7192 >> 0x3c)
  t109 = (v7201 >> 0x12)
  t110 = zext<?>(v7212)
  t111 = (v7205 >> (zext<64>(extract<7:0>(v7194)) & 0x3f))
  t112 = (v7215 ^ v7188)
  t113 = (v7222 * v7175)
  t114 = (v7257 - v7162)
  t115 = (v7171 ^ v7229)
  t116 = concat(0xdbc55a473f3691, ((v7314 == 1) ? 0x1 : 0x0))
  t117 = (v7324 ^ v7322)
  t118 = (v7326 * v7322)
  t119 = (v7337 >> 0x3c)
  t120 = (v7346 >> 0x12)
  t121 = zext<?>(v7357)
  t122 = (v7350 >> (zext<64>(extract<7:0>(v7339)) & 0x3f))
  t123 = (v7360 ^ v7333)
  t124 = (v7367 * v7322)
  t125 = (v7374 ^ v7229)
  t126 = concat(0x0, ((v7400 == 1) ? 0x1 : 0x0))
  t127 = (v7419 ^ v7417)
  t128 = (v7423 * v7417)
  t129 = (v7434 >> 0x3c)
  t130 = (v7443 >> 0x12)
  t131 = zext<?>(v7454)
  t132 = (v7447 >> (zext<64>(extract<7:0>(v7436)) & 0x3f))
  t133 = (v7457 ^ v7430)
  t134 = (v7464 * v7417)
  t135 = zext<?>(v7475)
  t136 = concat(extract<63:8>(v7476), (((v7314 == 1) ? 0x1 : 0x0) & ((v7400 == 1) ? 0x1 : 0x0)))
  t137 = concat(extract<63:8>(v7476), ((((v7314 == 1) ? 0x1 : 0x0) & ((v7400 == 1) ? 0x1 : 0x0)) & 0x1))
  t138 = (v7471 ^ v7229)
  t139 = concat(0x0, ((v7514 == 1) ? 0x1 : 0x0))
  t140 = (v7527 ^ v7525)
  t141 = (v7529 * v7525)
  t142 = (v7540 >> 0x3c)
  t143 = (v7549 >> 0x12)
  t144 = zext<?>(v7560)
  t145 = (v7553 >> (zext<64>(extract<7:0>(v7542)) & 0x3f))
  t146 = (v7563 ^ v7536)
  t147 = (v7570 * v7525)
  t148 = (v7577 ^ v7229)
  t149 = (v7581 - v7267)
  t150 = (v7588 - v7297)
  t151 = (v7610 ^ v7606)
  t152 = (v7612 * v7606)
  t153 = (v7623 >> 0x3c)
  t154 = (v7651 >> 0x20)
  t155 = zext<?>(v7662)
  t156 = (v7655 >> (zext<64>(extract<7:0>(v7625)) & 0x3f))
  t157 = (v7672 + v7596)
  t158 = (v7665 ^ v7619)
  t159 = (v7682 * v7606)
  t160 = (v7695 ^ v7693)
  t161 = (v7697 * v7693)
  t162 = (v7708 >> 0x3c)
  t163 = (v7717 >> 0x20)
  t164 = zext<?>(v7728)
  t165 = (v7721 >> (zext<64>(extract<7:0>(v7710)) & 0x3f))
  t166 = (v7731 ^ v7704)
  t167 = (v7738 * v7693)
  t168 = (v7689 ^ v7745)
  t169 = (v7756 ^ v7749)
  t170 = (v7767 ^ v7765)
  t171 = (v7769 * v7765)
  t172 = (v7780 >> 0x3c)
  t173 = (v7789 >> 0x20)
  t174 = zext<?>(v7800)
  t175 = (v7793 >> (zext<64>(extract<7:0>(v7782)) & 0x3f))
  t176 = (v7803 ^ v7776)
  t177 = (v7810 * v7765)
  t178 = (v7817 ^ v7745)
  t179 = (v7828 ^ v7821)
  t180 = zext<?>(v7838)
  t181 = zext<?>(v7841)
  t182 = (v7674 * v7842)
  t183 = (v7604 + v7860)
  t184 = (v7875 + v7162)
  t185 = (v7885 - v7877)
  t186 = (v7830 | v7758)
  t187 = concat(extract<63:8>(v7476), ((v7917 == 1) ? 0x1 : 0x0))
  t188 = (v7923 ^ v7921)
  t189 = (v7925 * v7921)
  t190 = (v7936 >> 0x3c)
  t191 = (v7945 >> 0x20)
  t192 = zext<?>(v7956)
  t193 = (v7949 >> (zext<64>(extract<7:0>(v7938)) & 0x3f))
  t194 = (v7959 ^ v7932)
  t195 = (v7966 * v7921)
  t196 = concat(extract<63:8>(v7476), (((v7917 == 1) ? 0x1 : 0x0) & 0x1))
  t197 = (v7973 ^ v7745)
  t198 = concat(0x0, ((v8006 == 1) ? 0x1 : 0x0))
  t199 = (v7608 ^ v8010)
  t200 = (v8012 * v8010)
  t201 = (v8023 >> 0x3c)
  t202 = (v8032 >> 0x20)
  t203 = zext<?>(v8043)
  t204 = (v8036 >> (zext<64>(extract<7:0>(v8025)) & 0x3f))
  t205 = (v8046 ^ v8019)
  t206 = (v8053 * v8010)
  t207 = (v8060 ^ v7745)
  t208 = (v8082 - v7162)
  t209 = (v8084 - v7604)
  t210 = (v8092 - v7860)
  t211 = (v8100 - v7908)
  t212 = (v8116 + v8108)
  t213 = zext<?>(v8127)
  t214 = zext<?>(v8130)
  t215 = (v7877 + v3396)
  t216 = (v8149 + v7908)
  t217 = (v8165 + v8157)
  t218 = (v8118 * v8131)
  t219 = (v8167 + v8175)
  t220 = (v8198 * v8200)
  t221 = (v8202 - v8206)
  t222 = (v8208 * v6576)
  t223 = (v8206 + v8216)
  t224 = (v8253 - v8240)
  t225 = (v8271 - v8240)
  t226 = (v8275 - v8263)
  t227 = (v8291 + v8283)
  t228 = -(v8301)
  t229 = (v8358 & v8343)
  t230 = (v8356 >> 0x18)
  t231 = (v8381 & v8343)
  t232 = (v8547 * v7842)
  t233 = (v8564 | v7895)
  t234 = (v8618 >> 0x30)
  t235 = (v8828 - v8240)
  t236 = (v8830 - v8263)
  t237 = (v8263 + v3435)
  t238 = (v8846 + v8216)
  t239 = (v8838 - v8862)
  t240 = (v8864 - v8872)
  t241 = (v8854 + v8872)
  t242 = (v8882 + v8862)
  t243 = (v8874 * v8898)
  t244 = (v8890 + v8900)
  t245 = (v8984 | v6576)
  t246 = (v8993 * v8995)
  t247 = (v8965 - v8997)
  t248 = (v9009 + v9001)
  t249 = (v8995 - v8997)
  t250 = (v9025 - v9021)
  t251 = (v9033 * v9041)
  t252 = (v9001 + v9058)
  t253 = (v9066 - v9021)
  t254 = (v9074 - v9043)
  t255 = (v9090 + v9082)
  t256 = (v8997 + v8950)
  t257 = (v9100 + v9021)
  t258 = (v9108 + v9043)
  t259 = (v9092 * v8898)
  t260 = (v9116 + v9124)
  t261 = concat(extract<63:8>(v9128), 0x1)
  t262 = concat(extract<63:8>(v9128), 0x3e)
  t263 = (v9190 - v9192)
  t264 = (v9202 | v9019)
  t265 = (v9211 | v8898)
  t266 = (v9194 * v9224)
  t267 = (v9231 + v9192)
  t268 = (v9272 - v9274)
  t269 = (v9276 * v9254)
  t270 = (v9288 - v9274)
  t271 = (v9274 + v9284)
  t272 = (v9290 - v9284)
  t273 = (v9306 * v8898)
  t274 = (v9314 + v9298)
  t275 = (v9337 - v9339)
  t276 = (v9341 * v9224)
  t277 = (v9349 + v9339)
  t278 = (v9374 * v9224)
  t279 = (v9378 + v5158)
  t280 = zext<?>(v9390)
  t281 = extract<63:0>(v5242)
  t282 = -(v9393)
  t283 = extract<63:0>(v9390)
  t284 = -((v9416 + zext<?>(v9410)))
  t285 = zext<?>(v9450)
  t286 = concat(extract<63:8>(v9451), (((v7514 == 1) ? 0x1 : 0x0) & ((v7314 == 1) ? 0x1 : 0x0)))
  t287 = concat(extract<63:8>(v9451), ((((v7514 == 1) ? 0x1 : 0x0) & ((v7314 == 1) ? 0x1 : 0x0)) & 0x1))
  t288 = zext<?>(v9470)
  t289 = zext<?>(v9475)
  t290 = concat(extract<63:8>(v9390), 0x1)
  t291 = zext<?>(v9559)
  t292 = zext<?>(v9578)
  t293 = zext<?>(v9597)
  t294 = (v9431 * v9605)
  t295 = (v9605 * v9408)
  t296 = extract<127:64>((zext<?>(v9605) * zext<?>(v9408)))
  t297 = (v9617 + v9612)
  t298 = (v9616 + v9393)
  t299 = ((v9621 + v9416) + zext<?>(v9631))
  t300 = (v9671 | v9576)
  t301 = (v9678 | v8222)
  t302 = (v9685 | v9692)
  t303 = (v9694 | v6576)
  t304 = (v9701 * v3054)
  t305 = (v9708 + v9712)
  t306 = (v9759 * v9751)
  t307 = (v9739 - v9761)
  t308 = (v9773 + v9765)
  t309 = (v9751 - v9761)
  t310 = (v9783 - v9761)
  t311 = (v9761 + v4539)
  t312 = (v9791 - v9815)
  t313 = (v9799 - v9815)
  t314 = (v9807 + v9815)
  t315 = (v9843 * v9692)
  t316 = (v9827 - v9845)
  t317 = (v9835 + v9845)
  t318 = (v9851 * v9867)
  t319 = (v9859 + v9869)
  t320 = (v9892 - v9894)
  t321 = (v9896 * v9254)
  t322 = (v9058 - v9894)
  t323 = (v9894 + v9904)
  t324 = (v9908 - v9904)
  t325 = (v9932 + v9924)
  t326 = (v9934 * v9867)
  t327 = (v9942 + v9916)
  t328 = (v9965 - v9967)
  t329 = (v9969 * v9224)
  t330 = (v9977 + v9967)
  t331 = (v10000 - v10002)
  t332 = (v10004 * v9224)
  t333 = (v10012 + v10002)
  t334 = (v10035 - v10037)
  t335 = (v10039 * v9224)
  t336 = (v10047 + v10037)
  t337 = (v10110 | v9579)
  t338 = (v10099 * v10117)
  t339 = (v10117 * v10083)
  t340 = extract<127:64>((zext<?>(v10117) * 0xe9e206f22d1131b2))
  t341 = (v10129 + v10124)
  t342 = (v10128 + v2974)
  t343 = (v10133 + zext<?>(v10143))
  t344 = (v8986 * v10200)
  t345 = (v10206 - v10202)
  t346 = (v10192 + v10208)
  t347 = (v10224 + v3012)
  t348 = (v10200 - v10236)
  t349 = (v10240 - v10202)
  t350 = (v10248 * v9849)
  t351 = (v10226 - v10236)
  t352 = (v10262 - v10202)
  t353 = (v10270 - v10258)
  t354 = (v10278 * v9867)
  t355 = (v10202 + v9712)
  t356 = (v10290 + v10236)
  t357 = (v10298 + v10258)
  t358 = (v10306 + v10286)
  t359 = (v10335 - v10333)
  t360 = (v10337 - v10345)
  t361 = (v10357 + v10355)
  t362 = (v10369 + v10345)
  t363 = (v10381 - v10373)
  t364 = (v10395 - v10373)
  t365 = (v10397 - v10391)
  t366 = (v10415 + v10413)
  t367 = (v10373 + v10333)
  t368 = (v10425 + v10391)
  t369 = (v10441 + v10433)
  t370 = (v10417 * v10451)
  t371 = (v10443 + v10453)
  t372 = (v10561 * v10563)
  t373 = (v10569 * v10563)
  t374 = (v10575 + v10571)
  t375 = (v10571 - v10585)
  t376 = (v10597 + v10589)
  t377 = (v10589 - v10607)
  t378 = (v10619 + v10611)
  t379 = (v10621 * v10256)
  t380 = (v10611 - v10629)
  t381 = (v10641 + v10633)
  t382 = (v10633 - v10651)
  t383 = (v10663 + v10655)
  t384 = (v10665 * v10451)
  t385 = (v10565 + v10520)
  t386 = (v10677 + v10585)
  t387 = (v10685 + v10607)
  t388 = (v10693 + v10629)
  t389 = (v10701 + v10651)
  t390 = (v10709 + v10673)
  t391 = (v10725 + v10717)
  t392 = (v10727 + v8179)
  t393 = zext<?>(v10797)
  t394 = zext<?>(v10824)
  t395 = (v10913 * v10911)
  t396 = (v10919 >> 0x20)
  t397 = (v10928 >> 0x3c)
  t398 = (v10921 >> (zext<64>(extract<7:0>(v10930)) & 0x3f))
  t399 = (v10937 ^ v10915)
  t400 = (v10944 * v10911)
  t401 = (v10951 ^ v10827)
  t402 = (v10975 * v10955)
  t403 = (v10981 ^ v10827)
  t404 = (v10983 ^ v10977)
  t405 = (v10955 * v10909)
  t406 = (v11001 - v10997)
  t407 = extract<63:56>(v2048)
  t408 = extract<55:48>(v2048)
  t409 = extract<47:40>(v2048)
  t410 = extract<39:32>(v2048)
  t411 = extract<31:24>(v2048)
  t412 = extract<23:16>(v2048)
  t413 = extract<15:8>(v2048)
  t414 = extract<63:56>(v2050)
  t415 = extract<55:48>(v2050)
  t416 = extract<47:40>(v2050)
  t417 = extract<39:32>(v2050)
  t418 = extract<31:24>(v2050)
  t419 = extract<23:16>(v2050)
  t420 = extract<15:8>(v2050)
  t421 = extract<63:56>(v2054)
  t422 = extract<55:48>(v2054)
  t423 = extract<47:40>(v2054)
  t424 = extract<39:32>(v2054)
  t425 = extract<31:24>(v2054)
  t426 = extract<23:16>(v2054)
  t427 = extract<15:8>(v2054)
  t428 = extract<63:56>(v2058)
  t429 = extract<55:48>(v2058)
  t430 = extract<47:40>(v2058)
  t431 = extract<39:32>(v2058)
  t432 = extract<31:24>(v2058)
  t433 = extract<23:16>(v2058)
  t434 = extract<15:8>(v2058)
  t435 = extract<63:56>(v2056)
  t436 = extract<55:48>(v2056)
  t437 = extract<47:40>(v2056)
  t438 = extract<39:32>(v2056)
  t439 = extract<31:24>(v2056)
  t440 = extract<23:16>(v2056)
  t441 = extract<15:8>(v2056)
  t442 = extract<63:56>(v2051)
  t443 = extract<55:48>(v2051)
  t444 = extract<47:40>(v2051)
  t445 = extract<39:32>(v2051)
  t446 = extract<31:24>(v2051)
  t447 = extract<23:16>(v2051)
  t448 = extract<15:8>(v2051)
  t449 = extract<63:56>(v2053)
  t450 = extract<55:48>(v2053)
  t451 = extract<47:40>(v2053)
  t452 = extract<39:32>(v2053)
  t453 = extract<31:24>(v2053)
  t454 = extract<23:16>(v2053)
  t455 = extract<15:8>(v2053)
  t456 = extract<63:56>(v2055)
  t457 = extract<55:48>(v2055)
  t458 = extract<47:40>(v2055)
  t459 = extract<39:32>(v2055)
  t460 = extract<31:24>(v2055)
  t461 = extract<23:16>(v2055)
  t462 = extract<15:8>(v2055)
  t463 = extract<63:56>(v2057)
  t464 = extract<55:48>(v2057)
  t465 = extract<47:40>(v2057)
  t466 = extract<39:32>(v2057)
  t467 = extract<31:24>(v2057)
  t468 = extract<23:16>(v2057)
  t469 = extract<15:8>(v2057)
  t470 = extract<63:56>(v2403)
  t471 = extract<55:48>(v2403)
  t472 = extract<47:40>(v2403)
  t473 = extract<39:32>(v2403)
  t474 = extract<31:24>(v2403)
  t475 = extract<23:16>(v2403)
  t476 = extract<15:8>(v2403)
  t477 = extract<63:56>(v2059)
  t478 = extract<55:48>(v2059)
  t479 = extract<47:40>(v2059)
  t480 = extract<39:32>(v2059)
  t481 = extract<31:24>(v2059)
  t482 = extract<23:16>(v2059)
  t483 = extract<15:8>(v2059)
  t484 = extract<63:56>(v2049)
  t485 = extract<55:48>(v2049)
  t486 = extract<47:40>(v2049)
  t487 = extract<39:32>(v2049)
  t488 = extract<31:24>(v2049)
  t489 = extract<23:16>(v2049)
  t490 = extract<15:8>(v2049)
  t491 = extract<63:56>(v3033)
  t492 = extract<55:48>(v3033)
  t493 = extract<47:40>(v3033)
  t494 = extract<39:32>(v3033)
  t495 = extract<31:24>(v3033)
  t496 = extract<23:16>(v3033)
  t497 = extract<15:8>(v3033)
  t498 = extract<63:56>(v3054)
  t499 = extract<55:48>(v3054)
  t500 = extract<47:40>(v3054)
  t501 = extract<39:32>(v3054)
  t502 = extract<31:24>(v3054)
  t503 = extract<23:16>(v3054)
  t504 = extract<15:8>(v3054)
  t505 = extract<63:56>(v3075)
  t506 = extract<55:48>(v3075)
  t507 = extract<47:40>(v3075)
  t508 = extract<39:32>(v3075)
  t509 = extract<31:24>(v3075)
  t510 = extract<23:16>(v3075)
  t511 = extract<15:8>(v3075)
  t512 = extract<63:56>(v3409)
  t513 = extract<55:48>(v3409)
  t514 = extract<47:40>(v3409)
  t515 = extract<39:32>(v3409)
  t516 = extract<31:24>(v3409)
  t517 = extract<23:16>(v3409)
  t518 = extract<15:8>(v3409)
  t519 = extract<63:56>(v3435)
  t520 = extract<55:48>(v3435)
  t521 = extract<47:40>(v3435)
  t522 = extract<39:32>(v3435)
  t523 = extract<31:24>(v3435)
  t524 = extract<23:16>(v3435)
  t525 = extract<15:8>(v3435)
  t526 = extract<63:56>(v3448)
  t527 = extract<55:48>(v3448)
  t528 = extract<47:40>(v3448)
  t529 = extract<39:32>(v3448)
  t530 = extract<31:24>(v3448)
  t531 = extract<23:16>(v3448)
  t532 = extract<15:8>(v3448)
  t533 = extract<63:56>(v3487)
  t534 = extract<55:48>(v3487)
  t535 = extract<47:40>(v3487)
  t536 = extract<39:32>(v3487)
  t537 = extract<31:24>(v3487)
  t538 = extract<23:16>(v3487)
  t539 = extract<15:8>(v3487)
  t540 = extract<31:0>(v2055)
  t541 = extract<63:56>(v3503)
  t542 = extract<55:48>(v3503)
  t543 = extract<47:40>(v3503)
  t544 = extract<39:32>(v3503)
  t545 = extract<31:24>(v3503)
  t546 = extract<23:16>(v3503)
  t547 = extract<15:8>(v3503)
  t548 = extract<63:56>(v3516)
  t549 = extract<55:48>(v3516)
  t550 = extract<47:40>(v3516)
  t551 = extract<39:32>(v3516)
  t552 = extract<31:24>(v3516)
  t553 = extract<23:16>(v3516)
  t554 = extract<15:8>(v3516)
  t555 = extract<63:56>(v3529)
  t556 = extract<55:48>(v3529)
  t557 = extract<47:40>(v3529)
  t558 = extract<39:32>(v3529)
  t559 = extract<31:24>(v3529)
  t560 = extract<23:16>(v3529)
  t561 = extract<15:8>(v3529)
  t562 = extract<63:56>(v3855)
  t563 = extract<55:48>(v3855)
  t564 = extract<47:40>(v3855)
  t565 = extract<39:32>(v3855)
  t566 = extract<31:24>(v3855)
  t567 = extract<23:16>(v3855)
  t568 = extract<15:8>(v3855)
  t569 = (extract<31:0>(v4407) & 0x108365f6)
  t570 = (v4422 - v4391)
  t571 = (extract<31:0>(v4444) | v4414)
  t572 = (v4391 - v4384)
  t573 = (extract<31:0>(v4400) + zext<?>(v4456))
  t574 = (v4462 - v4446)
  t575 = (v4471 + 0x1841b2fb)
  t576 = extract<63:56>(v4496)
  t577 = extract<55:48>(v4496)
  t578 = extract<47:40>(v4496)
  t579 = extract<39:32>(v4496)
  t580 = extract<31:24>(v4496)
  t581 = extract<23:16>(v4496)
  t582 = extract<15:8>(v4496)
  t583 = extract<63:56>(v4596)
  t584 = extract<55:48>(v4596)
  t585 = extract<47:40>(v4596)
  t586 = extract<39:32>(v4596)
  t587 = extract<31:24>(v4596)
  t588 = extract<23:16>(v4596)
  t589 = extract<15:8>(v4596)
  t590 = concat(v3587, v3588, v3589, v3590, v3591, v3592, v3593, v3594, v3866, v3867, v3868, v3869, v3870, v3871, v3872, v3873)
  t591 = extract<63:56>(v5725)
  t592 = extract<55:48>(v5725)
  t593 = extract<47:40>(v5725)
  t594 = extract<39:32>(v5725)
  t595 = extract<31:24>(v5725)
  t596 = extract<23:16>(v5725)
  t597 = extract<15:8>(v5725)
  t598 = extract<63:56>(v5740)
  t599 = extract<55:48>(v5740)
  t600 = extract<47:40>(v5740)
  t601 = extract<39:32>(v5740)
  t602 = extract<31:24>(v5740)
  t603 = extract<23:16>(v5740)
  t604 = extract<15:8>(v5740)
  t605 = extract<63:56>(v5755)
  t606 = extract<55:48>(v5755)
  t607 = extract<47:40>(v5755)
  t608 = extract<39:32>(v5755)
  t609 = extract<31:24>(v5755)
  t610 = extract<23:16>(v5755)
  t611 = extract<15:8>(v5755)
  t612 = extract<63:56>(v5770)
  t613 = extract<55:48>(v5770)
  t614 = extract<47:40>(v5770)
  t615 = extract<39:32>(v5770)
  t616 = extract<31:24>(v5770)
  t617 = extract<23:16>(v5770)
  t618 = extract<15:8>(v5770)
  t619 = extract<63:56>(v5783)
  t620 = extract<55:48>(v5783)
  t621 = extract<47:40>(v5783)
  t622 = extract<39:32>(v5783)
  t623 = extract<31:24>(v5783)
  t624 = extract<23:16>(v5783)
  t625 = extract<15:8>(v5783)
  t626 = extract<63:56>(v5796)
  t627 = extract<55:48>(v5796)
  t628 = extract<47:40>(v5796)
  t629 = extract<39:32>(v5796)
  t630 = extract<31:24>(v5796)
  t631 = extract<23:16>(v5796)
  t632 = extract<15:8>(v5796)
  t633 = extract<63:56>(v5817)
  t634 = extract<55:48>(v5817)
  t635 = extract<47:40>(v5817)
  t636 = extract<39:32>(v5817)
  t637 = extract<31:24>(v5817)
  t638 = extract<23:16>(v5817)
  t639 = extract<15:8>(v5817)
  t640 = extract<63:56>(v6147)
  t641 = extract<55:48>(v6147)
  t642 = extract<47:40>(v6147)
  t643 = extract<39:32>(v6147)
  t644 = extract<31:24>(v6147)
  t645 = extract<23:16>(v6147)
  t646 = extract<15:8>(v6147)
  t647 = extract<31:0>(v6185)
  t648 = extract<31:0>(v6254)
  t649 = extract<31:0>(v6303)
  t650 = extract<63:56>(v6170)
  t651 = extract<55:48>(v6170)
  t652 = extract<47:40>(v6170)
  t653 = extract<39:32>(v6170)
  t654 = extract<31:24>(v6170)
  t655 = extract<23:16>(v6170)
  t656 = extract<15:8>(v6170)
  t657 = extract<31:0>(v6390)
  t658 = extract<63:56>(v6454)
  t659 = extract<55:48>(v6454)
  t660 = extract<47:40>(v6454)
  t661 = extract<39:32>(v6454)
  t662 = extract<31:24>(v6454)
  t663 = extract<23:16>(v6454)
  t664 = extract<15:8>(v6454)
  t665 = extract<31:0>(v6515)
  t666 = (v6554 - v6561)
  t667 = (extract<31:0>(v6573) & extract<31:0>(v6496))
  t668 = extract<63:56>(v6576)
  t669 = extract<55:48>(v6576)
  t670 = extract<47:40>(v6576)
  t671 = extract<39:32>(v6576)
  t672 = extract<31:24>(v6575)
  t673 = extract<23:16>(v6575)
  t674 = extract<15:8>(v6575)
  t675 = extract<31:0>(v7105)
  t676 = extract<31:0>(v7194)
  t677 = extract<63:56>(v7162)
  t678 = extract<55:48>(v7162)
  t679 = extract<47:40>(v7162)
  t680 = extract<39:32>(v7162)
  t681 = extract<31:24>(v7162)
  t682 = extract<23:16>(v7162)
  t683 = extract<15:8>(v7162)
  t684 = (v7299 - v7306)
  t685 = ((v7314 == 1) ? 0x1 : 0x0)
  t686 = extract<31:0>(v7339)
  t687 = (v7378 - v7385)
  t688 = extract<31:0>(v7436)
  t689 = extract<31:0>(v7316)
  t690 = (v7492 - v7499)
  t691 = ((v7514 == 1) ? 0x1 : 0x0)
  t692 = extract<31:0>(v7516)
  t693 = extract<31:0>(v7542)
  t694 = extract<31:0>(v7625)
  t695 = extract<31:0>(v7710)
  t696 = extract<31:0>(v7782)
  t697 = ((((v7314 == 1) ? 0x1 : 0x0) & ((v7400 == 1) ? 0x1 : 0x0)) & 0x1)
  t698 = zext<?>(v7837)
  t699 = (v7838 & extract<31:0>(v7516))
  t700 = extract<63:56>(v7842)
  t701 = extract<55:48>(v7842)
  t702 = extract<47:40>(v7842)
  t703 = extract<39:32>(v7842)
  t704 = extract<31:24>(v7841)
  t705 = extract<23:16>(v7841)
  t706 = extract<15:8>(v7841)
  t707 = extract<31:0>(v7938)
  t708 = (v7984 - v7991)
  t709 = extract<31:0>(v8025)
  t710 = extract<63:56>(v8064)
  t711 = extract<55:48>(v8064)
  t712 = extract<47:40>(v8064)
  t713 = extract<39:32>(v8064)
  t714 = extract<31:24>(v8064)
  t715 = extract<23:16>(v8064)
  t716 = extract<15:8>(v8064)
  t717 = (((v7917 == 1) ? 0x1 : 0x0) & 0x1)
  t718 = zext<?>(v8126)
  t719 = (extract<31:0>(v8008) & v8127)
  t720 = extract<63:56>(v8131)
  t721 = extract<55:48>(v8131)
  t722 = extract<47:40>(v8131)
  t723 = extract<39:32>(v8131)
  t724 = extract<31:24>(v8130)
  t725 = extract<23:16>(v8130)
  t726 = extract<15:8>(v8130)
  t727 = extract<63:56>(v8179)
  t728 = extract<55:48>(v8179)
  t729 = extract<47:40>(v8179)
  t730 = extract<39:32>(v8179)
  t731 = extract<31:24>(v8179)
  t732 = extract<23:16>(v8179)
  t733 = extract<15:8>(v8179)
  t734 = extract<63:56>(v8240)
  t735 = extract<55:48>(v8240)
  t736 = extract<47:40>(v8240)
  t737 = extract<39:32>(v8240)
  t738 = extract<31:24>(v8240)
  t739 = extract<23:16>(v8240)
  t740 = extract<15:8>(v8240)
  t741 = extract<63:56>(v8301)
  t742 = extract<55:48>(v8301)
  t743 = extract<47:40>(v8301)
  t744 = extract<39:32>(v8301)
  t745 = extract<31:24>(v8301)
  t746 = extract<23:16>(v8301)
  t747 = extract<15:8>(v8301)
  t748 = extract<63:56>(v8324)
  t749 = extract<55:48>(v8324)
  t750 = extract<47:40>(v8324)
  t751 = extract<39:32>(v8324)
  t752 = extract<31:24>(v8324)
  t753 = extract<23:16>(v8324)
  t754 = extract<15:8>(v8324)
  t755 = extract<63:56>(v8549)
  t756 = extract<55:48>(v8549)
  t757 = extract<47:40>(v8549)
  t758 = extract<39:32>(v8549)
  t759 = extract<31:24>(v8549)
  t760 = extract<23:16>(v8549)
  t761 = extract<15:8>(v8549)
  t762 = extract<63:56>(v8566)
  t763 = extract<55:48>(v8566)
  t764 = extract<47:40>(v8566)
  t765 = extract<39:32>(v8566)
  t766 = extract<31:24>(v8566)
  t767 = extract<23:16>(v8566)
  t768 = extract<15:8>(v8566)
  t769 = extract<63:56>(v8725)
  t770 = extract<55:48>(v8725)
  t771 = extract<47:40>(v8725)
  t772 = extract<39:32>(v8725)
  t773 = extract<31:24>(v8725)
  t774 = extract<23:16>(v8725)
  t775 = extract<15:8>(v8725)
  t776 = extract<63:56>(v8914)
  t777 = extract<55:48>(v8914)
  t778 = extract<47:40>(v8914)
  t779 = extract<39:32>(v8914)
  t780 = extract<31:24>(v8914)
  t781 = extract<23:16>(v8914)
  t782 = extract<15:8>(v8914)
  t783 = extract<63:56>(v8904)
  t784 = extract<55:48>(v8904)
  t785 = extract<47:40>(v8904)
  t786 = extract<39:32>(v8904)
  t787 = extract<31:24>(v8904)
  t788 = extract<23:16>(v8904)
  t789 = extract<15:8>(v8904)
  t790 = extract<63:56>(v9128)
  t791 = extract<55:48>(v9128)
  t792 = extract<47:40>(v9128)
  t793 = extract<39:32>(v9128)
  t794 = extract<31:24>(v9128)
  t795 = extract<23:16>(v9128)
  t796 = extract<15:8>(v9128)
  t797 = extract<63:56>(v9235)
  t798 = extract<55:48>(v9235)
  t799 = extract<47:40>(v9235)
  t800 = extract<39:32>(v9235)
  t801 = extract<31:24>(v9235)
  t802 = extract<23:16>(v9235)
  t803 = extract<15:8>(v9235)
  t804 = extract<63:56>(v9254)
  t805 = extract<55:48>(v9254)
  t806 = extract<47:40>(v9254)
  t807 = extract<39:32>(v9254)
  t808 = extract<31:24>(v9254)
  t809 = extract<23:16>(v9254)
  t810 = extract<15:8>(v9254)
  t811 = extract<63:56>(v9318)
  t812 = extract<55:48>(v9318)
  t813 = extract<47:40>(v9318)
  t814 = extract<39:32>(v9318)
  t815 = extract<31:24>(v9318)
  t816 = extract<23:16>(v9318)
  t817 = extract<15:8>(v9318)
  t818 = extract<63:56>(v9353)
  t819 = extract<55:48>(v9353)
  t820 = extract<47:40>(v9353)
  t821 = extract<39:32>(v9353)
  t822 = extract<31:24>(v9353)
  t823 = extract<23:16>(v9353)
  t824 = extract<15:8>(v9353)
  t825 = concat(extract<31:0>((v5242 >> 0x60)), extract<31:0>((v5242 >> 0x40)), extract<31:0>((v5242 >> 0x60)), extract<31:0>((v5242 >> 0x40)))
  t826 = extract<31:24>((v5242 >> 0x60))
  t827 = extract<23:16>((v5242 >> 0x60))
  t828 = extract<15:8>((v5242 >> 0x60))
  t829 = extract<7:0>((v5242 >> 0x60))
  t830 = extract<31:24>((v5242 >> 0x40))
  t831 = extract<23:16>((v5242 >> 0x40))
  t832 = extract<15:8>((v5242 >> 0x40))
  t833 = extract<63:56>(v9382)
  t834 = extract<55:48>(v9382)
  t835 = extract<47:40>(v9382)
  t836 = extract<39:32>(v9382)
  t837 = extract<31:24>(v9382)
  t838 = extract<23:16>(v9382)
  t839 = extract<15:8>(v9382)
  t840 = ((((v7514 == 1) ? 0x1 : 0x0) & ((v7314 == 1) ? 0x1 : 0x0)) & 0x1)
  t841 = zext<?>(v9469)
  t842 = (extract<31:0>(v9473) & v9470)
  t843 = extract<63:56>(v9476)
  t844 = extract<55:48>(v9476)
  t845 = extract<47:40>(v9476)
  t846 = extract<39:32>(v9476)
  t847 = extract<31:24>(v9475)
  t848 = extract<23:16>(v9475)
  t849 = extract<15:8>(v9475)
  t850 = (v9475 | 0x1)
  t851 = (0x1 | v8130)
  t852 = extract<63:56>(v9579)
  t853 = extract<55:48>(v9579)
  t854 = extract<47:40>(v9579)
  t855 = extract<39:32>(v9579)
  t856 = extract<31:24>(v9578)
  t857 = extract<23:16>(v9578)
  t858 = extract<15:8>(v9578)
  t859 = (v9559 | v9578)
  t860 = extract<63:56>(v9637)
  t861 = extract<55:48>(v9637)
  t862 = extract<47:40>(v9637)
  t863 = extract<39:32>(v9637)
  t864 = extract<31:24>(v9637)
  t865 = extract<23:16>(v9637)
  t866 = extract<15:8>(v9637)
  t867 = extract<63:56>(v9629)
  t868 = extract<55:48>(v9629)
  t869 = extract<47:40>(v9629)
  t870 = extract<39:32>(v9629)
  t871 = extract<31:24>(v9629)
  t872 = extract<23:16>(v9629)
  t873 = extract<15:8>(v9629)
  t874 = extract<63:56>(v9714)
  t875 = extract<55:48>(v9714)
  t876 = extract<47:40>(v9714)
  t877 = extract<39:32>(v9714)
  t878 = extract<31:24>(v9714)
  t879 = extract<23:16>(v9714)
  t880 = extract<15:8>(v9714)
  t881 = extract<63:56>(v9873)
  t882 = extract<55:48>(v9873)
  t883 = extract<47:40>(v9873)
  t884 = extract<39:32>(v9873)
  t885 = extract<31:24>(v9873)
  t886 = extract<23:16>(v9873)
  t887 = extract<15:8>(v9873)
  t888 = extract<63:56>(v9946)
  t889 = extract<55:48>(v9946)
  t890 = extract<47:40>(v9946)
  t891 = extract<39:32>(v9946)
  t892 = extract<31:24>(v9946)
  t893 = extract<23:16>(v9946)
  t894 = extract<15:8>(v9946)
  t895 = extract<63:56>(v9981)
  t896 = extract<55:48>(v9981)
  t897 = extract<47:40>(v9981)
  t898 = extract<39:32>(v9981)
  t899 = extract<31:24>(v9981)
  t900 = extract<23:16>(v9981)
  t901 = extract<15:8>(v9981)
  t902 = extract<63:56>(v10016)
  t903 = extract<55:48>(v10016)
  t904 = extract<47:40>(v10016)
  t905 = extract<39:32>(v10016)
  t906 = extract<31:24>(v10016)
  t907 = extract<23:16>(v10016)
  t908 = extract<15:8>(v10016)
  t909 = extract<63:56>(v10051)
  t910 = extract<55:48>(v10051)
  t911 = extract<47:40>(v10051)
  t912 = extract<39:32>(v10051)
  t913 = extract<31:24>(v10051)
  t914 = extract<23:16>(v10051)
  t915 = extract<15:8>(v10051)
  t916 = extract<63:56>(v10149)
  t917 = extract<55:48>(v10149)
  t918 = extract<47:40>(v10149)
  t919 = extract<39:32>(v10149)
  t920 = extract<31:24>(v10149)
  t921 = extract<23:16>(v10149)
  t922 = extract<15:8>(v10149)
  t923 = extract<63:56>(v10141)
  t924 = extract<55:48>(v10141)
  t925 = extract<47:40>(v10141)
  t926 = extract<39:32>(v10141)
  t927 = extract<31:24>(v10141)
  t928 = extract<23:16>(v10141)
  t929 = extract<15:8>(v10141)
  t930 = extract<63:56>(v10314)
  t931 = extract<55:48>(v10314)
  t932 = extract<47:40>(v10314)
  t933 = extract<39:32>(v10314)
  t934 = extract<31:24>(v10314)
  t935 = extract<23:16>(v10314)
  t936 = extract<15:8>(v10314)
  t937 = extract<63:56>(v10457)
  t938 = extract<55:48>(v10457)
  t939 = extract<47:40>(v10457)
  t940 = extract<39:32>(v10457)
  t941 = extract<31:24>(v10457)
  t942 = extract<23:16>(v10457)
  t943 = extract<15:8>(v10457)
  t944 = concat(v9646, v9647, v9648, v9649, v9650, v9651, v9652, v9653, v9657, v9658, v9659, v9660, v9661, v9662, v9663, v9664)
  t945 = concat(v10169, v10170, v10171, v10172, v10173, v10174, v10175, v10176, v10180, v10181, v10182, v10183, v10184, v10185, v10186, v10187)
  t946 = extract<63:56>(v10781)
  t947 = extract<55:48>(v10781)
  t948 = extract<47:40>(v10781)
  t949 = extract<39:32>(v10781)
  t950 = extract<31:24>(v10781)
  t951 = extract<23:16>(v10781)
  t952 = extract<15:8>(v10781)
  t953 = extract<63:56>(v10789)
  t954 = extract<55:48>(v10789)
  t955 = extract<47:40>(v10789)
  t956 = extract<39:32>(v10789)
  t957 = extract<31:24>(v10789)
  t958 = extract<23:16>(v10789)
  t959 = extract<15:8>(v10789)
  t960 = extract<63:56>(v10822)
  t961 = extract<55:48>(v10822)
  t962 = extract<47:40>(v10822)
  t963 = extract<39:32>(v10822)
  t964 = extract<31:24>(v10822)
  t965 = extract<23:16>(v10822)
  t966 = extract<15:8>(v10822)
  t967 = extract<63:56>(v10820)
  t968 = extract<55:48>(v10820)
  t969 = extract<47:40>(v10820)
  t970 = extract<39:32>(v10820)
  t971 = extract<31:24>(v10820)
  t972 = extract<23:16>(v10820)
  t973 = extract<15:8>(v10820)
  t974 = extract<63:56>(v10907)
  t975 = extract<55:48>(v10907)
  t976 = extract<47:40>(v10907)
  t977 = extract<39:32>(v10907)
  t978 = extract<31:24>(v10907)
  t979 = extract<23:16>(v10907)
  t980 = extract<15:8>(v10907)
  t981 = extract<7:0>(v11003)
  t982 = (0x2 * extract<7:0>(v11003))
  t983 = (0x3 * extract<7:0>(v11003))
  t984 = (0x4 * extract<7:0>(v11003))
  t985 = (0x5 * extract<7:0>(v11003))
  t986 = (0x6 * extract<7:0>(v11003))
  t987 = (0x7 * extract<7:0>(v11003))
  t988 = (0x8 * extract<7:0>(v11003))
  t989 = (0x9 * extract<7:0>(v11003))
  t990 = (0xa * extract<7:0>(v11003))
  t991 = (0xb * extract<7:0>(v11003))
  t992 = (0xc * extract<7:0>(v11003))
  t993 = (0xd * extract<7:0>(v11003))
  t994 = (0xe * extract<7:0>(v11003))
  t995 = (0xf * extract<7:0>(v11003))
  t996 = (0x10 * extract<7:0>(v11003))
  t997 = (0x11 * extract<7:0>(v11003))
  t998 = (0x12 * extract<7:0>(v11003))
  t999 = (0x13 * extract<7:0>(v11003))
  t1000 = (0x14 * extract<7:0>(v11003))
  t1001 = (0x15 * extract<7:0>(v11003))
  t1002 = (0x16 * extract<7:0>(v11003))
  t1003 = (0x17 * extract<7:0>(v11003))
  t1004 = (0x18 * extract<7:0>(v11003))
  t1005 = (0x19 * extract<7:0>(v11003))
  t1006 = (0x1a * extract<7:0>(v11003))
  t1007 = (0x1b * extract<7:0>(v11003))
  t1008 = (0x1c * extract<7:0>(v11003))
  t1009 = (0x1d * extract<7:0>(v11003))
  t1010 = (0x1e * extract<7:0>(v11003))
  t1011 = (0x1f * extract<7:0>(v11003))
  t1012 = (0x20 * extract<7:0>(v11003))
  t1013 = (0x21 * extract<7:0>(v11003))
  t1014 = (0x22 * extract<7:0>(v11003))
  t1015 = (0x23 * extract<7:0>(v11003))
  t1016 = (0x24 * extract<7:0>(v11003))
  t1017 = (0x25 * extract<7:0>(v11003))
  t1018 = (0x26 * extract<7:0>(v11003))
  t1019 = (0x27 * extract<7:0>(v11003))
  t1020 = (0x28 * extract<7:0>(v11003))
  t1021 = (0x29 * extract<7:0>(v11003))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141ad6d08: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1414d608d: mov rbp, rsp
    rbp = v2770;

    // 0x1414d6097: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x1414d609f: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1414d60be: mov rcx, r15
    rcx = v2807;

    // 0x1414d611f: imul rcx, rdx
    rcx = v2827;

    // 0x1414d6179: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1414d617e: add rdx, rcx
    rdx = t1;

    // 0x1414d6188: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1414d6190: add rdx, rcx
    rdx = t2;

    // 0x1414d619a: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1414d61a2: add rdx, rcx
    rdx = t3;

    // 0x1414d61e6: mov rsi, r15
    rsi = v2807;

    // 0x1414d61f9: mov rsi, rdx
    rsi = v3171;

    // 0x1414d61fc: imul rsi, rdi
    rsi = v3179;

    // 0x1414d622d: imul r8, r11
    r8 = v3223;

    // 0x1414d6237: imul rdx, r14
    rdx = v3259;

    // 0x1414d623e: mov rdx, r10
    rdx = v2974;

    // 0x1414d624d: mov rdi, r9
    rdi = v2982;

    // 0x1414d626b: sub rdx, r8
    rdx = v3287;

    // 0x1414d627d: sbb rdi, rsi
    rdi = v3302;

    // 0x1414d6284: imul rdx, r11
    rdx = v3330;

    // 0x1414d6288: add rdx, r8
    rdx = v3363;

    // 0x1414d6299: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1414d62a4: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1414d62b9: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1414d62c2: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1414d62ce: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1414d62dd: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1414d62ec: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x1414d62fb: mov esi, dword ptr [r12 + 0x100]
    rsi = t4;

    // 0x1414d6303: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x1414d6312: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x1414d6321: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x1414d6385: mov rcx, r15
    rcx = v2807;

    // 0x1414d6398: mov r14, qword ptr [rbp - 0x20]
    r14 = v3146;

    // 0x1414d639c: imul rdx, r14
    rdx = v3637;

    // 0x1414d63d0: mov rdx, rcx
    rdx = v3695;

    // 0x1414d63d3: imul rdx, r14
    rdx = v3703;

    // 0x1414d6400: imul rdi, r11
    rdi = v3736;

    // 0x1414d640a: mov r15, qword ptr [rbp - 0x48]
    r15 = v2852;

    // 0x1414d640e: imul rcx, r15
    rcx = v3772;

    // 0x1414d6430: sub rcx, r10
    rcx = t5;

    // 0x1414d643d: add rdx, rcx
    rdx = t6;

    // 0x1414d6440: imul rdx, r11
    rdx = v3843;

    // 0x1414d6444: add rdx, r10
    rdx = t7;

    // 0x1414d6486: mov r10, rsi
    r10 = v3887;

    // 0x1414d6489: mov r8, rsi
    r8 = v3887;

    // 0x1414d64a8: mov rdi, rax
    rdi = v3975;

    // 0x1414d64b2: mov rdi, r8
    rdi = v3922;

    // 0x1414d64b5: mov r12, r8
    r12 = v3922;

    // 0x1414d64bc: mov r8, rdi
    r8 = v3997;

    // 0x1414d64fd: imul rax, r14
    rax = v4090;

    // 0x1414d6521: imul rdx, r11
    rdx = v4129;

    // 0x1414d6552: imul rsi, r15
    rsi = v4168;

    // 0x1414d659f: mov rdi, r9
    rdi = v3461;

    // 0x1414d65a8: imul rcx, r14
    rcx = v4267;

    // 0x1414d65c6: mov r10, qword ptr [rbp - 0x58]
    r10 = v3448;

    // 0x1414d65ca: mov r8, r10
    r8 = v4326;

    // 0x1414d65cd: and r8, rdi
    r8 = t8;

    // 0x1414d65d0: add r8, r8
    r8 = t9;

    // 0x1414d65d3: add rdi, r10
    rdi = t10;

    // 0x1414d65d6: mov r9, rdi
    r9 = v4345;

    // 0x1414d65d9: sub rdi, r8
    rdi = t11;

    // 0x1414d65dc: mov r14, r11
    r14 = v2871;

    // 0x1414d65e6: imul rsi, r11
    rsi = v4316;

    // 0x1414d65f4: mov r8, r10
    r8 = v4326;

    // 0x1414d65f7: and r8, r13
    r8 = t12;

    // 0x1414d65fa: and r9, r13
    r9 = t13;

    // 0x1414d65fd: mov r11, r10
    r11 = v4326;

    // 0x1414d6600: shr r11, 0x23
    r11 = t14;

    // 0x1414d6604: shr r10, 0x22
    r10 = t15;

    // 0x1414d6608: and r10d, 0x108365f6
    r10 = t16;

    // 0x1414d660f: and rdi, r13
    rdi = t17;

    // 0x1414d6617: seta bl
    rbx = t18;

    // 0x1414d661a: or ebx, r10d
    rbx = t19;

    // 0x1414d6620: adc r11d, 0
    r11 = t20;

    // 0x1414d6624: sub r11d, ebx
    r11 = t21;

    // 0x1414d6627: add r11d, 0x1841b2fb
    r11 = t22;

    // 0x1414d662e: shl r11, 0x23
    r11 = t23;

    // 0x1414d6632: or r11, rdi
    r11 = t24;

    // 0x1414d6649: mov r8, rdi
    r8 = v4516;

    // 0x1414d6667: lea rdx, [r8 + r11]
    rdx = t25;

    // 0x1414d666b: sub rdx, rcx
    rdx = t26;

    // 0x1414d666e: sub rdx, rsi
    rdx = t27;

    // 0x1414d6677: imul rdx, r15
    rdx = v4568;

    // 0x1414d667b: add rcx, rdx
    rcx = t28;

    // 0x1414d6691: mov rdi, r12
    rdi = v3995;

    // 0x1414d66a8: mov rax, qword ptr [rbp - 0x40]
    rax = v3924;

    // 0x1414d66af: mov rsi, rcx
    rsi = v4651;

    // 0x1414d66c7: mov r12, qword ptr [rbp - 0x90]
    r12 = v3997;

    // 0x1414d66f8: imul r13, rcx
    r13 = v4736;

    // 0x1414d66fc: mov r14, rcx
    r14 = v4744;

    // 0x1414d6718: mov rsi, rcx
    rsi = v4782;

    // 0x1414d6748: mov rcx, rsi
    rcx = v4863;

    // 0x1414d674e: imul rcx, r14
    rcx = v4867;

    // 0x1414d6759: mov r10, r14
    r10 = v4750;

    // 0x1414d675c: mov r8, rdi
    r8 = v4619;

    // 0x1414d679f: mov rcx, rsi
    rcx = v4863;

    // 0x1414d67a5: imul rcx, r10
    rcx = v4993;

    // 0x1414d67a9: mov rdi, r10
    rdi = v4890;

    // 0x1414d67d3: mov r10, rax
    r10 = v4649;

    // 0x1414d67d6: mov rsi, rcx
    rsi = v5059;

    // 0x1414d680f: imul rax, rdi
    rax = v5135;

    // 0x1414d681a: mov rsi, r8
    rsi = v4892;

    // 0x1414d6848: mov r10, r12
    r10 = v4692;

    // 0x1414d6852: movdqu xmm0, xmmword ptr [r13 + r9]
    zmm0 = t29;

    // 0x1414d6877: mov rax, r9
    rax = v5270;

    // 0x1414d687d: mov r13, qword ptr [rbp - 0x38]
    r13 = v4890;

    // 0x1414d6881: imul rax, r13
    rax = v5274;

    // 0x1414d68a1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3924;

    // 0x1414d68bb: mov r15, r10
    r15 = v5230;

    // 0x1414d68cf: mov r12, r9
    r12 = v5270;

    // 0x1414d68d5: imul r12, r13
    r12 = v5409;

    // 0x1414d68ef: mov r10, rdi
    r10 = v5329;

    // 0x1414d68f5: mov rsi, rax
    rsi = v5453;

    // 0x1414d6923: mov rdi, r9
    rdi = v5270;

    // 0x1414d6929: imul rdi, r13
    rdi = v5527;

    // 0x1414d6933: mov r13, qword ptr [rbp - 0x110]
    r13 = v5158;

    // 0x1414d6951: mov r9, rsi
    r9 = v5571;

    // 0x1414d698c: imul rcx, qword ptr [rbp - 0x38]
    rcx = v5645;

    // 0x1414d69a5: mov rsi, r10
    rsi = v5451;

    // 0x1414d69b9: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4875;

    // 0x1414d69c0: mov r9, qword ptr [rbp - 0x78]
    r9 = v4845;

    // 0x1414d69c4: mov rsi, qword ptr [rsi + r9]
    rsi = v3855;

    // 0x1414d69cf: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5001;

    // 0x1414d69d6: mov rsi, qword ptr [rsi + r14]
    rsi = v3855;

    // 0x1414d69e1: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5143;

    // 0x1414d69e8: mov rsi, qword ptr [rsi + r11]
    rsi = v3855;

    // 0x1414d69f3: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5284;

    // 0x1414d69f7: mov rsi, qword ptr [rsi + r8]
    rsi = v3855;

    // 0x1414d6a02: mov rsi, qword ptr [r12 + rbx]
    rsi = v3855;

    // 0x1414d6a0d: mov rdx, qword ptr [rdi + rdx]
    rdx = v3855;

    // 0x1414d6a1d: mov rax, qword ptr [rcx + rax]
    rax = v3855;

    // 0x1414d6a3d: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3487;

    // 0x1414d6a44: sub r13, rcx
    r13 = t30;

    // 0x1414d6a47: add r13, rax
    r13 = t31;

    // 0x1414d6a4a: mov r12, qword ptr [rbp - 0x20]
    r12 = v3146;

    // 0x1414d6a4e: imul r13, r12
    r13 = v5858;

    // 0x1414d6a59: sub rax, rcx
    rax = t32;

    // 0x1414d6a5c: sub rax, r13
    rax = t33;

    // 0x1414d6a5f: add r13, rcx
    r13 = t34;

    // 0x1414d6a62: mov r8, qword ptr [rbp - 0x100]
    r8 = v2871;

    // 0x1414d6a69: imul rax, r8
    rax = v5882;

    // 0x1414d6a6d: mov rdi, qword ptr [rax + r13]
    rdi = v3855;

    // 0x1414d6a7b: mov r15, qword ptr [rbp - 0x68]
    r15 = v2794;

    // 0x1414d6a82: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2807;

    // 0x1414d6a96: imul r9, r12
    r9 = v5929;

    // 0x1414d6aba: imul rcx, r8
    rcx = v5968;

    // 0x1414d6ade: mov rax, qword ptr [rbp - 0xc0]
    rax = v2792;

    // 0x1414d6aeb: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2852;

    // 0x1414d6aef: imul rdx, rsi
    rdx = v6007;

    // 0x1414d6afd: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3187;

    // 0x1414d6b04: sub rcx, rdi
    rcx = t35;

    // 0x1414d6b11: add rax, rcx
    rax = t36;

    // 0x1414d6b14: imul rax, r8
    rax = v6078;

    // 0x1414d6b18: mov r13, r8
    r13 = v5898;

    // 0x1414d6b2f: sub rcx, rdi
    rcx = t37;

    // 0x1414d6b32: sub rcx, rax
    rcx = t38;

    // 0x1414d6b3f: add rdx, rcx
    rdx = t39;

    // 0x1414d6b42: add rax, rdi
    rax = t40;

    // 0x1414d6b45: imul rdx, rsi
    rdx = v6127;

    // 0x1414d6b49: add rdx, rax
    rdx = t41;

    // 0x1414d6b5d: mov rsi, rdi
    rsi = v5904;

    // 0x1414d6b60: mov rbx, rdi
    rbx = v5904;

    // 0x1414d6b63: xor rsi, r8
    rsi = t42;

    // 0x1414d6b66: imul rsi, r8
    rsi = t43;

    // 0x1414d6b6a: mov rdx, rsi
    rdx = v6179;

    // 0x1414d6b6d: shr rdx, 0x3c
    rdx = t44;

    // 0x1414d6b78: mov rdi, rsi
    rdi = v6179;

    // 0x1414d6b7d: shr rdi, cl
    rdi = t45;

    // 0x1414d6b80: mov ecx, edx
    rcx = t46;

    // 0x1414d6b82: shr rdi, cl
    rdi = t47;

    // 0x1414d6b85: xor rdi, rsi
    rdi = t48;

    // 0x1414d6b92: mov r9, rbx
    r9 = v6170;

    // 0x1414d6b95: xor r9, rsi
    r9 = t49;

    // 0x1414d6b98: imul r9, rsi
    r9 = t50;

    // 0x1414d6b9c: mov rdx, r9
    rdx = v6248;

    // 0x1414d6b9f: shr rdx, 0x3c
    rdx = t51;

    // 0x1414d6ba3: mov r14, r9
    r14 = v6248;

    // 0x1414d6ba8: shr r14, cl
    r14 = t52;

    // 0x1414d6bab: mov ecx, edx
    rcx = t53;

    // 0x1414d6bad: shr r14, cl
    r14 = t54;

    // 0x1414d6bb0: imul rdi, r8
    rdi = t55;

    // 0x1414d6bbe: mov r11, rbx
    r11 = v6170;

    // 0x1414d6bc1: xor r11, r10
    r11 = t56;

    // 0x1414d6bc4: imul r11, r10
    r11 = t57;

    // 0x1414d6bc8: mov rdx, r11
    rdx = v6297;

    // 0x1414d6bcb: shr rdx, 0x3c
    rdx = t58;

    // 0x1414d6bcf: mov r8, r11
    r8 = v6297;

    // 0x1414d6bd4: shr r8, cl
    r8 = t59;

    // 0x1414d6bd7: mov ecx, edx
    rcx = t60;

    // 0x1414d6bd9: shr r8, cl
    r8 = t61;

    // 0x1414d6bdc: xor r14, r9
    r14 = t62;

    // 0x1414d6bdf: imul r14, rsi
    r14 = t63;

    // 0x1414d6be3: xor r8, r11
    r8 = t64;

    // 0x1414d6be6: imul r8, r10
    r8 = t65;

    // 0x1414d6bea: xor r8, rdi
    r8 = t66;

    // 0x1414d6bf7: mov r11, rbx
    r11 = v6170;

    // 0x1414d6c01: mov r9, rbx
    r9 = v6170;

    // 0x1414d6c04: xor r9, rsi
    r9 = t67;

    // 0x1414d6c07: imul r9, rsi
    r9 = t68;

    // 0x1414d6c0b: mov rdx, r9
    rdx = v6384;

    // 0x1414d6c0e: shr rdx, 0x3c
    rdx = t69;

    // 0x1414d6c12: mov r10, r9
    r10 = v6384;

    // 0x1414d6c17: shr r10, cl
    r10 = t70;

    // 0x1414d6c1a: mov ecx, edx
    rcx = t71;

    // 0x1414d6c1c: shr r10, cl
    r10 = t72;

    // 0x1414d6c29: xor rcx, r8
    rcx = t73;

    // 0x1414d6c2c: xor r10, r9
    r10 = t74;

    // 0x1414d6c2f: imul r10, rsi
    r10 = t75;

    // 0x1414d6c33: xor r10, rdi
    r10 = t76;

    // 0x1414d6c40: xor rdx, r10
    rdx = t77;

    // 0x1414d6c43: xor r14, rdi
    r14 = t78;

    // 0x1414d6c57: add rsi, r14
    rsi = t79;

    // 0x1414d6c5c: or rdx, rcx
    rdx = t80;

    // 0x1414d6c5f: sete bl
    rbx = t81;

    // 0x1414d6c6c: mov r9, r11
    r9 = v6362;

    // 0x1414d6c6f: xor r9, r8
    r9 = t82;

    // 0x1414d6c72: imul r9, r8
    r9 = t83;

    // 0x1414d6c76: mov rdx, r9
    rdx = v6509;

    // 0x1414d6c79: shr rdx, 0x3c
    rdx = t84;

    // 0x1414d6c7d: mov r10, r9
    r10 = v6509;

    // 0x1414d6c82: shr r10, cl
    r10 = t85;

    // 0x1414d6c85: mov ecx, edx
    rcx = t86;

    // 0x1414d6c87: shr r10, cl
    r10 = t87;

    // 0x1414d6c8a: xor r10, r9
    r10 = t88;

    // 0x1414d6c8d: imul r10, r8
    r10 = t89;

    // 0x1414d6c91: xor r10, rdi
    r10 = t90;

    // 0x1414d6ca6: sete al
    rax = t91;

    // 0x1414d6ca9: and eax, ebx
    rax = t92;

    // 0x1414d6cab: mov rbx, rax
    rbx = v6576;

    // 0x1414d6cbc: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3422;

    // 0x1414d6cc3: mov r8, r11
    r8 = v6598;

    // 0x1414d6ccd: mov rdx, r8
    rdx = v6609;

    // 0x1414d6cdb: mov r9, r8
    r9 = v6609;

    // 0x1414d6cf9: mov r10, r11
    r10 = v6598;

    // 0x1414d6cfc: mov r14, r11
    r14 = v6598;

    // 0x1414d6d06: mov rdx, r10
    rdx = v6683;

    // 0x1414d6d0d: mov r8, r10
    r8 = v6683;

    // 0x1414d6d21: imul rsi, rbx
    rsi = t93;

    // 0x1414d6d35: sub rdi, rsi
    rdi = t94;

    // 0x1414d6d3f: imul rdi, rcx
    rdi = v6742;

    // 0x1414d6d6b: mov rdx, r11
    rdx = v6796;

    // 0x1414d6d72: mov rbx, r11
    rbx = v6796;

    // 0x1414d6dad: mov r10, r14
    r10 = v6674;

    // 0x1414d6db7: mov rdx, r10
    rdx = v6880;

    // 0x1414d6dbe: mov r11, r10
    r11 = v6880;

    // 0x1414d6dea: mov r11, rdx
    r11 = v6955;

    // 0x1414d6dfe: mov r10, r14
    r10 = v6674;

    // 0x1414d6e08: mov rdx, r10
    rdx = v6974;

    // 0x1414d6e0f: mov r14, r10
    r14 = v6974;

    // 0x1414d6e22: mov rbx, r11
    rbx = v7009;

    // 0x1414d6e3d: add rdi, rsi
    rdi = t95;

    // 0x1414d6e40: mov rax, r14
    rax = v7040;

    // 0x1414d6e43: sub rax, rdi
    rax = t96;

    // 0x1414d6e50: add r9, rax
    r9 = t97;

    // 0x1414d6e5d: mov r11, qword ptr [rbp - 0x108]
    r11 = v3529;

    // 0x1414d6e64: mov r10, r11
    r10 = v7088;

    // 0x1414d6e67: xor r10, rsi
    r10 = t98;

    // 0x1414d6e6a: imul r10, rsi
    r10 = t99;

    // 0x1414d6e6e: mov rdx, r10
    rdx = v7099;

    // 0x1414d6e71: shr rdx, 0x3c
    rdx = t100;

    // 0x1414d6e7c: mov r8, r10
    r8 = v7099;

    // 0x1414d6e81: shr r8, cl
    r8 = t101;

    // 0x1414d6e84: mov ecx, edx
    rcx = t102;

    // 0x1414d6e86: shr r8, cl
    r8 = t103;

    // 0x1414d6e8d: add r9, rdi
    r9 = v7058;

    // 0x1414d6e90: mov rbx, r9
    rbx = v7154;

    // 0x1414d6e93: xor r8, r10
    r8 = t104;

    // 0x1414d6e96: imul r8, rsi
    r8 = t105;

    // 0x1414d6ea4: mov r10, r11
    r10 = v7088;

    // 0x1414d6ea7: mov r9, r11
    r9 = v7088;

    // 0x1414d6eaa: xor r10, rdi
    r10 = t106;

    // 0x1414d6ead: imul r10, rdi
    r10 = t107;

    // 0x1414d6eb1: mov rdx, r10
    rdx = v7188;

    // 0x1414d6eb4: shr rdx, 0x3c
    rdx = t108;

    // 0x1414d6eb8: mov rsi, r10
    rsi = v7188;

    // 0x1414d6ebd: shr rsi, cl
    rsi = t109;

    // 0x1414d6ec0: mov ecx, edx
    rcx = t110;

    // 0x1414d6ec2: shr rsi, cl
    rsi = t111;

    // 0x1414d6ec5: xor rsi, r10
    rsi = t112;

    // 0x1414d6ec8: imul rsi, rdi
    rsi = t113;

    // 0x1414d6ed8: mov r11, r13
    r11 = v6090;

    // 0x1414d6ee8: sub rdx, rbx
    rdx = t114;

    // 0x1414d6eeb: mov r12, rbx
    r12 = v7162;

    // 0x1414d6ef9: imul rdx, rcx
    rdx = v7259;

    // 0x1414d6efd: mov r13, rdx
    r13 = v7293;

    // 0x1414d6f00: xor r8, rsi
    r8 = t115;

    // 0x1414d6f10: sete r15b
    r15 = t116;

    // 0x1414d6f22: mov r8, r9
    r8 = v7179;

    // 0x1414d6f25: xor r8, rdi
    r8 = t117;

    // 0x1414d6f28: imul r8, rdi
    r8 = t118;

    // 0x1414d6f2c: mov rdx, r8
    rdx = v7333;

    // 0x1414d6f2f: shr rdx, 0x3c
    rdx = t119;

    // 0x1414d6f33: mov r10, r8
    r10 = v7333;

    // 0x1414d6f38: shr r10, cl
    r10 = t120;

    // 0x1414d6f3b: mov ecx, edx
    rcx = t121;

    // 0x1414d6f3d: shr r10, cl
    r10 = t122;

    // 0x1414d6f40: xor r10, r8
    r10 = t123;

    // 0x1414d6f43: imul r10, rdi
    r10 = t124;

    // 0x1414d6f47: xor r10, rsi
    r10 = t125;

    // 0x1414d6f59: sete dl
    rdx = t126;

    // 0x1414d6f5c: mov rbx, rdx
    rbx = v7402;

    // 0x1414d6f6d: mov r8, r9
    r8 = v7179;

    // 0x1414d6f70: mov r14, r9
    r14 = v7179;

    // 0x1414d6f73: xor r8, rdi
    r8 = t127;

    // 0x1414d6f76: imul r8, rdi
    r8 = t128;

    // 0x1414d6f7a: mov rdx, r8
    rdx = v7430;

    // 0x1414d6f7d: shr rdx, 0x3c
    rdx = t129;

    // 0x1414d6f81: mov r10, r8
    r10 = v7430;

    // 0x1414d6f86: shr r10, cl
    r10 = t130;

    // 0x1414d6f89: mov ecx, edx
    rcx = t131;

    // 0x1414d6f8b: shr r10, cl
    r10 = t132;

    // 0x1414d6f8e: xor r10, r8
    r10 = t133;

    // 0x1414d6f91: imul r10, rdi
    r10 = t134;

    // 0x1414d6f95: mov r9d, r15d
    r9 = t135;

    // 0x1414d6f98: and r9b, bl
    r9 = t136;

    // 0x1414d6f9b: and r9b, r11b
    r9 = t137;

    // 0x1414d6f9e: xor r10, rsi
    r10 = t138;

    // 0x1414d6fb0: sete dl
    rdx = t139;

    // 0x1414d6fc0: mov r10, r14
    r10 = v7421;

    // 0x1414d6fc3: xor r10, r8
    r10 = t140;

    // 0x1414d6fc6: imul r10, r8
    r10 = t141;

    // 0x1414d6fca: mov rdx, r10
    rdx = v7536;

    // 0x1414d6fcd: shr rdx, 0x3c
    rdx = t142;

    // 0x1414d6fd1: mov rdi, r10
    rdi = v7536;

    // 0x1414d6fd6: shr rdi, cl
    rdi = t143;

    // 0x1414d6fd9: mov ecx, edx
    rcx = t144;

    // 0x1414d6fdb: shr rdi, cl
    rdi = t145;

    // 0x1414d6fde: xor rdi, r10
    rdi = t146;

    // 0x1414d6fe1: imul rdi, r8
    rdi = t147;

    // 0x1414d6fe5: xor rdi, rsi
    rdi = t148;

    // 0x1414d6fe8: sub rdi, r12
    rdi = t149;

    // 0x1414d6feb: sub rdi, r13
    rdi = t150;

    // 0x1414d6fee: mov r12, r13
    r12 = v7297;

    // 0x1414d6ffb: mov r13, qword ptr [rbp - 0x58]
    r13 = v3448;

    // 0x1414d6fff: mov r11, r13
    r11 = v7608;

    // 0x1414d7002: xor r11, r8
    r11 = t151;

    // 0x1414d7005: imul r11, r8
    r11 = t152;

    // 0x1414d7009: mov rdx, r11
    rdx = v7619;

    // 0x1414d700c: shr rdx, 0x3c
    rdx = t153;

    // 0x1414d7010: mov r15, qword ptr [rbp - 0x68]
    r15 = v2794;

    // 0x1414d701d: mov r10, r11
    r10 = v7619;

    // 0x1414d7022: shr r10, cl
    r10 = t154;

    // 0x1414d7025: mov ecx, edx
    rcx = t155;

    // 0x1414d7027: shr r10, cl
    r10 = t156;

    // 0x1414d7034: add rsi, rdi
    rsi = t157;

    // 0x1414d7037: xor r10, r11
    r10 = t158;

    // 0x1414d703a: imul r10, r8
    r10 = t159;

    // 0x1414d7048: mov r11, r13
    r11 = v7608;

    // 0x1414d704b: xor r11, r8
    r11 = t160;

    // 0x1414d704e: imul r11, r8
    r11 = t161;

    // 0x1414d7052: mov rdx, r11
    rdx = v7704;

    // 0x1414d7055: shr rdx, 0x3c
    rdx = t162;

    // 0x1414d7059: mov rdi, r11
    rdi = v7704;

    // 0x1414d705e: shr rdi, cl
    rdi = t163;

    // 0x1414d7061: mov ecx, edx
    rcx = t164;

    // 0x1414d7063: shr rdi, cl
    rdi = t165;

    // 0x1414d7066: xor rdi, r11
    rdi = t166;

    // 0x1414d7069: imul rdi, r8
    rdi = t167;

    // 0x1414d706d: xor r10, rdi
    r10 = t168;

    // 0x1414d707a: xor r8, r10
    r8 = t169;

    // 0x1414d7087: mov r11, r13
    r11 = v7608;

    // 0x1414d708a: xor r11, r10
    r11 = t170;

    // 0x1414d708d: imul r11, r10
    r11 = t171;

    // 0x1414d7091: mov rdx, r11
    rdx = v7776;

    // 0x1414d7094: shr rdx, 0x3c
    rdx = t172;

    // 0x1414d7098: mov r14, r11
    r14 = v7776;

    // 0x1414d709d: shr r14, cl
    r14 = t173;

    // 0x1414d70a0: mov ecx, edx
    rcx = t174;

    // 0x1414d70a2: shr r14, cl
    r14 = t175;

    // 0x1414d70a5: xor r14, r11
    r14 = t176;

    // 0x1414d70a8: imul r14, r10
    r14 = t177;

    // 0x1414d70ac: xor r14, rdi
    r14 = t178;

    // 0x1414d70b9: xor rcx, r14
    rcx = t179;

    // 0x1414d70bc: movzx eax, r9b
    rax = t180;

    // 0x1414d70c0: and eax, dword ptr [rbp - 0x6c]
    rax = t181;

    // 0x1414d70c7: imul rsi, rax
    rsi = t182;

    // 0x1414d70ce: mov rax, qword ptr [rbp - 0x48]
    rax = v2852;

    // 0x1414d70d4: lea r10, [r12 + rsi]
    r10 = t183;

    // 0x1414d70d8: add r10, qword ptr [rbp - 0x10]
    r10 = t184;

    // 0x1414d70e6: sub r11, r10
    r11 = t185;

    // 0x1414d70f0: imul r11, rdx
    r11 = v7887;

    // 0x1414d70f4: or rcx, r8
    rcx = t186;

    // 0x1414d70f7: sete r9b
    r9 = t187;

    // 0x1414d7105: mov r14, r13
    r14 = v7608;

    // 0x1414d7108: xor r14, r8
    r14 = t188;

    // 0x1414d710b: imul r14, r8
    r14 = t189;

    // 0x1414d710f: mov rdx, r14
    rdx = v7932;

    // 0x1414d7112: shr rdx, 0x3c
    rdx = t190;

    // 0x1414d7116: mov r15, r14
    r15 = v7932;

    // 0x1414d711b: shr r15, cl
    r15 = t191;

    // 0x1414d711e: mov ecx, edx
    rcx = t192;

    // 0x1414d7120: shr r15, cl
    r15 = t193;

    // 0x1414d7123: xor r15, r14
    r15 = t194;

    // 0x1414d7126: imul r15, r8
    r15 = t195;

    // 0x1414d712a: and r9b, al
    r9 = t196;

    // 0x1414d712d: xor r15, rdi
    r15 = t197;

    // 0x1414d7140: sete r8b
    r8 = t198;

    // 0x1414d714e: xor r13, rax
    r13 = t199;

    // 0x1414d7151: imul r13, rax
    r13 = t200;

    // 0x1414d7155: mov rdx, r13
    rdx = v8019;

    // 0x1414d7158: shr rdx, 0x3c
    rdx = t201;

    // 0x1414d715c: mov r15, r13
    r15 = v8019;

    // 0x1414d7161: shr r15, cl
    r15 = t202;

    // 0x1414d7164: mov ecx, edx
    rcx = t203;

    // 0x1414d7166: shr r15, cl
    r15 = t204;

    // 0x1414d7169: xor r15, r13
    r15 = t205;

    // 0x1414d716c: imul r15, rax
    r15 = t206;

    // 0x1414d7170: xor r15, rdi
    r15 = t207;

    // 0x1414d717a: mov rax, r15
    rax = v8064;

    // 0x1414d717d: sub rax, qword ptr [rbp - 0x10]
    rax = t208;

    // 0x1414d7181: sub rax, r12
    rax = t209;

    // 0x1414d7184: sub rax, rsi
    rax = t210;

    // 0x1414d7187: sub rax, r11
    rax = t211;

    // 0x1414d7194: add rcx, rax
    rcx = t212;

    // 0x1414d7197: movzx eax, r9b
    rax = t213;

    // 0x1414d719b: and r8d, eax
    r8 = t214;

    // 0x1414d71a2: add r10, qword ptr [rbp - 0x118]
    r10 = t215;

    // 0x1414d71a9: add r10, r11
    r10 = t216;

    // 0x1414d71b6: add rax, r10
    rax = t217;

    // 0x1414d71b9: imul rcx, r8
    rcx = t218;

    // 0x1414d71bd: add rax, rcx
    rax = t219;

    // 0x1414d71ce: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3409;

    // 0x1414d71d2: imul r15, rcx
    r15 = t220;

    // 0x1414d71d6: mov rax, qword ptr [rbp - 0x60]
    rax = v3435;

    // 0x1414d71da: sub r15, rax
    r15 = t221;

    // 0x1414d71dd: imul r15, qword ptr [rbp - 0x28]
    r15 = t222;

    // 0x1414d71e2: mov r14, qword ptr [rbp - 0x18]
    r14 = v6750;

    // 0x1414d71e6: or r14, qword ptr [rbp - 0xa8]
    r14 = v8220;

    // 0x1414d71f1: lea rsi, [rax + r15]
    rsi = t223;

    // 0x1414d71fc: mov rax, rcx
    rax = v8200;

    // 0x1414d71ff: sub rax, rsi
    rax = t224;

    // 0x1414d7202: imul r14, rax
    r14 = v8255;

    // 0x1414d7206: mov rdx, rax
    rdx = v8255;

    // 0x1414d721b: sub rax, rsi
    rax = t225;

    // 0x1414d721e: sub rax, r14
    rax = t226;

    // 0x1414d722b: add rcx, rax
    rcx = t227;

    // 0x1414d722e: imul rcx, qword ptr [rbp - 0x20]
    rcx = v8293;

    // 0x1414d723d: sub rdx, rcx
    rdx = t228;

    // 0x1414d7249: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3474;

    // 0x1414d7250: mov r10, rdx
    r10 = v8345;

    // 0x1414d7256: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3503;

    // 0x1414d725d: mov rbx, r12
    rbx = v8356;

    // 0x1414d7260: and rbx, rax
    rbx = t229;

    // 0x1414d726a: shr r12, 0x18
    r12 = t230;

    // 0x1414d726e: and r12, rax
    r12 = t231;

    // 0x1414d7271: mov r9, rbx
    r9 = v8360;

    // 0x1414d7278: mov r13, rbx
    r13 = v8360;

    // 0x1414d727f: mov rsi, r13
    rsi = v8403;

    // 0x1414d7286: add rsi, r9
    rsi = v8397;

    // 0x1414d7289: mov rcx, r12
    rcx = v8388;

    // 0x1414d7290: mov rdi, rcx
    rdi = v8426;

    // 0x1414d7297: add rdi, rsi
    rdi = v8416;

    // 0x1414d72bb: mov r11, rdi
    r11 = v8439;

    // 0x1414d72c1: mov rax, rdi
    rax = v8439;

    // 0x1414d72c4: add rdi, r8
    rdi = v8474;

    // 0x1414d72c7: add r11, r11
    r11 = v8478;

    // 0x1414d72ca: mov r8, rdi
    r8 = v8487;

    // 0x1414d72cd: sub rdi, r11
    rdi = v8487;

    // 0x1414d72ea: mov r11, qword ptr [rbp - 0x30]
    r11 = v8324;

    // 0x1414d72ee: imul r11, qword ptr [rbp - 0x50]
    r11 = t232;

    // 0x1414d72f7: mov r11, qword ptr [rbp - 0x10]
    r11 = v8131;

    // 0x1414d72fb: or r11, qword ptr [rbp - 0x40]
    r11 = t233;

    // 0x1414d7314: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3474;

    // 0x1414d7322: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3503;

    // 0x1414d7329: shr rbx, 0x30
    rbx = t234;

    // 0x1414d7344: mov r10, qword ptr [rbp - 0x120]
    r10 = v8456;

    // 0x1414d734b: mov r13, r10
    r13 = v8677;

    // 0x1414d7369: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v6039;

    // 0x1414d7370: mov r9, qword ptr [rbp - 0x148]
    r9 = v6147;

    // 0x1414d73af: mov rax, r13
    rax = v8821;

    // 0x1414d73b2: sub rax, qword ptr [rbp - 0x138]
    rax = t235;

    // 0x1414d73b9: sub rax, r14
    rax = t236;

    // 0x1414d73bc: add r14, qword ptr [rbp - 0x60]
    r14 = t237;

    // 0x1414d73c0: add r14, r15
    r14 = t238;

    // 0x1414d73c3: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8549;

    // 0x1414d73c7: sub rax, rdx
    rax = t239;

    // 0x1414d73ca: mov rcx, qword ptr [rbp - 0x130]
    rcx = v8301;

    // 0x1414d73d1: sub rax, rcx
    rax = t240;

    // 0x1414d73d4: add r14, rcx
    r14 = t241;

    // 0x1414d73d7: add r14, rdx
    r14 = t242;

    // 0x1414d73da: mov r9, qword ptr [rbp - 0xf8]
    r9 = v8566;

    // 0x1414d73e1: imul rax, r9
    rax = t243;

    // 0x1414d73e5: add r14, rax
    r14 = t244;

    // 0x1414d73e8: mov r12, qword ptr [rbp - 0x168]
    r12 = v2673;

    // 0x1414d73ef: mov rax, qword ptr [rbp - 0x80]
    rax = v8179;

    // 0x1414d7406: mov rax, qword ptr [rbp - 0x1c8]
    rax = v2992;

    // 0x1414d7410: mov r8, rcx
    r8 = v8942;

    // 0x1414d741a: mov rcx, rax
    rcx = v8940;

    // 0x1414d7424: mov r15, qword ptr [rbp - 0x18]
    r15 = v8222;

    // 0x1414d7428: or r15, qword ptr [rbp - 0x28]
    r15 = t245;

    // 0x1414d742c: mov rax, r15
    rax = v8986;

    // 0x1414d742f: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v3033;

    // 0x1414d7436: imul rax, rsi
    rax = t246;

    // 0x1414d743a: sub rcx, rax
    rcx = t247;

    // 0x1414d7447: add rdx, rcx
    rdx = t248;

    // 0x1414d744a: mov r11, qword ptr [rbp - 0x20]
    r11 = v7280;

    // 0x1414d744e: imul rdx, r11
    rdx = v9011;

    // 0x1414d7452: sub rsi, rax
    rsi = t249;

    // 0x1414d7455: sub rsi, rdx
    rsi = t250;

    // 0x1414d7458: mov r14, qword ptr [rbp - 0x50]
    r14 = v7842;

    // 0x1414d745c: imul rsi, r14
    rsi = t251;

    // 0x1414d746e: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v2792;

    // 0x1414d7478: add rcx, r10
    rcx = t252;

    // 0x1414d747b: sub rcx, rdx
    rcx = t253;

    // 0x1414d747e: sub rcx, rsi
    rcx = t254;

    // 0x1414d748b: add rdi, rcx
    rdi = t255;

    // 0x1414d748e: add rax, r8
    rax = t256;

    // 0x1414d7491: add rax, rdx
    rax = t257;

    // 0x1414d7494: add rax, rsi
    rax = t258;

    // 0x1414d7497: imul rdi, r9
    rdi = t259;

    // 0x1414d749b: add rax, rdi
    rax = t260;

    // 0x1414d74a3: mov al, byte ptr [rbp - 0x88]
    rax = t261;

    // 0x1414d74a9: or al, byte ptr [rbp - 0x98]
    rax = t261;

    // 0x1414d74be: mov al, byte ptr [rbp - 0x78]
    rax = t262;

    // 0x1414d74c1: or al, r8b
    rax = t262;

    // 0x1414d74c6: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3422;

    // 0x1414d74cd: mov rsi, qword ptr [rbp - 0x158]
    rsi = v5783;

    // 0x1414d74d4: sub rcx, rsi
    rcx = t263;

    // 0x1414d74d7: mov rax, r14
    rax = v9041;

    // 0x1414d74da: or rax, r11
    rax = t264;

    // 0x1414d74dd: mov r11, rax
    r11 = v9204;

    // 0x1414d74e0: mov r14, rax
    r14 = v9204;

    // 0x1414d74e3: or r11, r9
    r11 = t265;

    // 0x1414d74e9: or r11, rax
    r11 = v9215;

    // 0x1414d74ec: imul rcx, r11
    rcx = t266;

    // 0x1414d74f0: add rcx, rsi
    rcx = t267;

    // 0x1414d74f8: or r14, rax
    r14 = v9213;

    // 0x1414d7502: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3435;

    // 0x1414d7506: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5817;

    // 0x1414d750d: sub rcx, rdx
    rcx = t268;

    // 0x1414d7510: imul rcx, r14
    rcx = t269;

    // 0x1414d7514: mov rax, qword ptr [rbp - 0xc8]
    rax = v3487;

    // 0x1414d751b: sub rax, rdx
    rax = t270;

    // 0x1414d751e: add rdx, rcx
    rdx = t271;

    // 0x1414d7521: sub rax, rcx
    rax = t272;

    // 0x1414d7524: imul rax, r9
    rax = t273;

    // 0x1414d7528: add rax, rdx
    rax = t274;

    // 0x1414d7530: mov rax, qword ptr [rbp - 0x58]
    rax = v3448;

    // 0x1414d7534: mov rcx, qword ptr [rbp - 0x170]
    rcx = v5770;

    // 0x1414d753b: sub rax, rcx
    rax = t275;

    // 0x1414d753e: imul rax, r11
    rax = t276;

    // 0x1414d7542: add rax, rcx
    rax = t277;

    // 0x1414d755b: imul rax, r11
    rax = t278;

    // 0x1414d755f: add rax, qword ptr [rbp - 0x110]
    rax = t279;

    // 0x1414d7566: pshufd xmm1, xmm0, 0xee
    zmm1 = t280;

    // 0x1414d756b: movq rcx, xmm0
    rcx = t281;

    // 0x1414d7574: mov r9, qword ptr [rbp - 0x1d8]
    r9 = v3317;

    // 0x1414d757b: sub r9, rcx
    r9 = t282;

    // 0x1414d757e: movq rcx, xmm1
    rcx = t283;

    // 0x1414d7587: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v3338;

    // 0x1414d758e: sbb rdi, rcx
    rdi = t284;

    // 0x1414d7599: mov eax, dword ptr [rbp - 0x6c]
    rax = t285;

    // 0x1414d759c: and al, byte ptr [rbp - 1]
    rax = t286;

    // 0x1414d759f: mov r14, qword ptr [rbp - 0x100]
    r14 = v2871;

    // 0x1414d75a6: and al, r14b
    rax = t287;

    // 0x1414d75a9: movzx eax, al
    rax = t288;

    // 0x1414d75ac: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7402;

    // 0x1414d75b0: and esi, eax
    rsi = t289;

    // 0x1414d75b6: mov cl, byte ptr [rbp - 0x88]
    rcx = t290;

    // 0x1414d75bc: or cl, byte ptr [rbp - 0x90]
    rcx = t290;

    // 0x1414d75e1: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2794;

    // 0x1414d75e8: mov eax, esi
    rax = t289;

    // 0x1414d75ea: or eax, r8d
    rax = t291;

    // 0x1414d75ed: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2852;

    // 0x1414d75f3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8131;

    // 0x1414d75f7: or esi, ecx
    rsi = t292;

    // 0x1414d75fd: or eax, esi
    rax = t293;

    // 0x1414d75ff: or eax, edx
    rax = t293;

    // 0x1414d7601: imul rdi, rax
    rdi = t294;

    // 0x1414d7605: mul r9
    rax = t295;
    rdx = t296;

    // 0x1414d7608: add rdx, rdi
    rdx = t297;

    // 0x1414d760b: add rax, qword ptr [rbp - 0x60]
    rax = t298;

    // 0x1414d760f: adc rdx, qword ptr [rbp - 0x58]
    rdx = t299;

    // 0x1414d7623: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7280;

    // 0x1414d7627: mov rax, rdi
    rax = v9667;

    // 0x1414d762e: or rax, rcx
    rax = t300;

    // 0x1414d7631: or rax, qword ptr [rbp - 0x18]
    rax = t301;

    // 0x1414d7635: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7842;

    // 0x1414d7639: or rax, rsi
    rax = t302;

    // 0x1414d763c: or rax, qword ptr [rbp - 0x28]
    rax = t303;

    // 0x1414d7640: imul rax, qword ptr [rbp - 0x1f8]
    rax = t304;

    // 0x1414d7648: mov r14, qword ptr [rbp - 0xb0]
    r14 = v8942;

    // 0x1414d764f: add rax, r14
    rax = t305;

    // 0x1414d7673: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3474;

    // 0x1414d767a: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v4516;

    // 0x1414d7681: add r9, rcx
    r9 = v9749;

    // 0x1414d7684: mov rax, r15
    rax = v8986;

    // 0x1414d7687: imul rax, r9
    rax = t306;

    // 0x1414d768b: sub rdx, rax
    rdx = t307;

    // 0x1414d7698: add r8, rdx
    r8 = t308;

    // 0x1414d769e: sub r9, rax
    r9 = t309;

    // 0x1414d76a1: sub r13, rax
    r13 = t310;

    // 0x1414d76a4: add rax, qword ptr [rbp - 0x1b0]
    rax = t311;

    // 0x1414d76ab: imul r8, rdi
    r8 = v9775;

    // 0x1414d76af: sub r9, r8
    r9 = t312;

    // 0x1414d76b2: sub r13, r8
    r13 = t313;

    // 0x1414d76b5: add rax, r8
    rax = t314;

    // 0x1414d76b8: mov rdx, r9
    rdx = v9819;

    // 0x1414d76bb: imul rdx, rsi
    rdx = t315;

    // 0x1414d76bf: mov r9, rsi
    r9 = v9692;

    // 0x1414d76c2: sub r13, rdx
    r13 = t316;

    // 0x1414d76c5: add rax, rdx
    rax = t317;

    // 0x1414d76c8: mov r8, qword ptr [rbp - 0xf8]
    r8 = v8566;

    // 0x1414d76cf: imul r13, r8
    r13 = t318;

    // 0x1414d76d3: add rax, r13
    rax = t319;

    // 0x1414d76de: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3487;

    // 0x1414d76e5: mov rax, qword ptr [rbp - 0x188]
    rax = v5796;

    // 0x1414d76ec: sub rdx, rax
    rdx = t320;

    // 0x1414d76ef: imul rdx, qword ptr [rbp - 0xa0]
    rdx = t321;

    // 0x1414d76f7: sub r10, rax
    r10 = t322;

    // 0x1414d76fa: add rax, rdx
    rax = t323;

    // 0x1414d76fd: sub r10, rdx
    r10 = t324;

    // 0x1414d770a: add rdx, r10
    rdx = t325;

    // 0x1414d770d: imul rdx, r8
    rdx = t326;

    // 0x1414d7711: add rdx, rax
    rdx = t327;

    // 0x1414d771c: mov rax, qword ptr [rbp - 0xd0]
    rax = v3503;

    // 0x1414d7723: mov rcx, qword ptr [rbp - 0x190]
    rcx = v5740;

    // 0x1414d772a: sub rax, rcx
    rax = t328;

    // 0x1414d772d: imul rax, r11
    rax = t329;

    // 0x1414d7731: add rax, rcx
    rax = t330;

    // 0x1414d773c: mov rax, qword ptr [rbp - 0x1f0]
    rax = v3516;

    // 0x1414d7743: mov rcx, qword ptr [rbp - 0x198]
    rcx = v5725;

    // 0x1414d774a: sub rax, rcx
    rax = t331;

    // 0x1414d774d: imul rax, r11
    rax = t332;

    // 0x1414d7751: add rax, rcx
    rax = t333;

    // 0x1414d775c: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3529;

    // 0x1414d7763: mov rax, qword ptr [rbp - 0x1a0]
    rax = v5755;

    // 0x1414d776a: sub rsi, rax
    rsi = t334;

    // 0x1414d776d: imul rsi, r11
    rsi = t335;

    // 0x1414d7771: add rsi, rax
    rsi = t336;

    // 0x1414d7774: mov rdi, qword ptr [rbp - 0x200]
    rdi = v3544;

    // 0x1414d778c: mov rdx, qword ptr [rbp - 0x208]
    rdx = v3531;

    // 0x1414d77a6: mov rdi, rdx
    rdi = v10091;

    // 0x1414d77a9: mov rax, qword ptr [rbp - 0x230]
    rax = v2890;

    // 0x1414d77b0: or rax, rbx
    rax = v9505;

    // 0x1414d77b3: or rax, qword ptr [rbp - 0x38]
    rax = v9476;

    // 0x1414d77b7: or rax, qword ptr [rbp - 0x48]
    rax = t337;

    // 0x1414d77bb: imul rdi, rax
    rdi = t338;

    // 0x1414d77bf: mul rcx
    rax = t339;
    rdx = t340;

    // 0x1414d77c2: add rdx, rdi
    rdx = t341;

    // 0x1414d77c5: add rax, qword ptr [rbp - 0x218]
    rax = t342;

    // 0x1414d77cc: adc rdx, qword ptr [rbp - 0x210]
    rdx = t343;

    // 0x1414d77fc: mov rcx, qword ptr [rbp - 0x228]
    rcx = v3075;

    // 0x1414d7803: imul r15, rcx
    r15 = t344;

    // 0x1414d7807: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8965;

    // 0x1414d780b: sub rdx, r15
    rdx = t345;

    // 0x1414d780e: add rax, rdx
    rax = t346;

    // 0x1414d7811: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v4496;

    // 0x1414d7818: add rdx, qword ptr [rbp - 0x238]
    rdx = t347;

    // 0x1414d781f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7280;

    // 0x1414d7823: imul rax, rdi
    rax = v10216;

    // 0x1414d7827: sub rcx, rax
    rcx = t348;

    // 0x1414d782a: sub rcx, r15
    rcx = t349;

    // 0x1414d782d: mov rbx, r9
    rbx = v9849;

    // 0x1414d7830: imul rcx, r9
    rcx = t350;

    // 0x1414d7834: sub rdx, rax
    rdx = t351;

    // 0x1414d7837: sub rdx, r15
    rdx = t352;

    // 0x1414d783a: sub rdx, rcx
    rdx = t353;

    // 0x1414d783d: imul rdx, r8
    rdx = t354;

    // 0x1414d7841: add r15, r14
    r15 = t355;

    // 0x1414d7844: add r15, rax
    r15 = t356;

    // 0x1414d7847: add r15, rcx
    r15 = t357;

    // 0x1414d784a: add r15, rdx
    r15 = t358;

    // 0x1414d7855: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3396;

    // 0x1414d785c: mov rax, qword ptr [rbp - 0x178]
    rax = v6170;

    // 0x1414d7863: sub rax, rsi
    rax = t359;

    // 0x1414d7866: mov rdx, qword ptr [rbp - 0x180]
    rdx = v6454;

    // 0x1414d786d: sub rax, rdx
    rax = t360;

    // 0x1414d7870: mov rcx, rax
    rcx = v10347;

    // 0x1414d787d: add rax, rcx
    rax = t361;

    // 0x1414d7880: mov r8, qword ptr [rbp - 0x18]
    r8 = v8222;

    // 0x1414d7884: imul rax, r8
    rax = v10359;

    // 0x1414d7888: add rax, rdx
    rax = t362;

    // 0x1414d7895: sub rcx, rax
    rcx = t363;

    // 0x1414d7898: imul rcx, rdi
    rcx = v10383;

    // 0x1414d789c: mov rdx, qword ptr [rbp - 0x140]
    rdx = v8064;

    // 0x1414d78a3: sub rdx, rax
    rdx = t364;

    // 0x1414d78a6: sub rdx, rcx
    rdx = t365;

    // 0x1414d78a9: mov r9, rdx
    r9 = v10405;

    // 0x1414d78b6: add rdx, r9
    rdx = t366;

    // 0x1414d78b9: add rax, rsi
    rax = t367;

    // 0x1414d78bc: add rax, rcx
    rax = t368;

    // 0x1414d78c9: add rcx, rax
    rcx = t369;

    // 0x1414d78cc: mov r11, qword ptr [rbp - 0x10]
    r11 = v8131;

    // 0x1414d78d0: imul rdx, r11
    rdx = t370;

    // 0x1414d78d4: add rcx, rdx
    rcx = t371;

    // 0x1414d791b: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3461;

    // 0x1414d7922: mov rdx, rsi
    rdx = v10333;

    // 0x1414d7935: add rcx, rax
    rcx = v10534;

    // 0x1414d794a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6576;

    // 0x1414d794e: imul rax, rcx
    rax = t372;

    // 0x1414d795c: imul rdx, rcx
    rdx = t373;

    // 0x1414d796a: add rcx, rdx
    rcx = t374;

    // 0x1414d796d: imul rcx, r8
    rcx = v10577;

    // 0x1414d7971: sub rdx, rcx
    rdx = t375;

    // 0x1414d797e: add rsi, rdx
    rsi = t376;

    // 0x1414d7981: imul rsi, rdi
    rsi = v10599;

    // 0x1414d7985: sub rdx, rsi
    rdx = t377;

    // 0x1414d7992: add rdi, rdx
    rdi = t378;

    // 0x1414d7995: imul rdi, rbx
    rdi = t379;

    // 0x1414d7999: sub rdx, rdi
    rdx = t380;

    // 0x1414d79a6: add r8, rdx
    r8 = t381;

    // 0x1414d79a9: imul r8, qword ptr [rbp - 0x40]
    r8 = v10643;

    // 0x1414d79ae: sub rdx, r8
    rdx = t382;

    // 0x1414d79bb: add r9, rdx
    r9 = t383;

    // 0x1414d79be: imul r9, r11
    r9 = t384;

    // 0x1414d79c2: add rax, r10
    rax = t385;

    // 0x1414d79c5: add rax, rcx
    rax = t386;

    // 0x1414d79c8: add rax, rsi
    rax = t387;

    // 0x1414d79cb: add rax, rdi
    rax = t388;

    // 0x1414d79ce: add rax, r8
    rax = t389;

    // 0x1414d79d1: add rax, r9
    rax = t390;

    // 0x1414d79de: add rcx, rax
    rcx = t391;

    // 0x1414d79e1: add rcx, qword ptr [rbp - 0x80]
    rcx = t392;

    // 0x1414d79ec: pop rbp
    rbp = v2057;

    // 0x140431783: mov rsp, r12
    rsp = v8912;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8904;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9128;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9235;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9318;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9353;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = t393;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9714;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9873;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9946;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9981;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10016;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10051;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t394;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10314;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140023d33: mov rsi, r8
    rsi = v10775;

    // 0x140023d36: mov rax, rcx
    rax = v10769;

    // 0x140023d39: movabs r8, 0x21093628ef1311a5
    r8 = 0x21093628ef1311a5;

    // 0x140023d43: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140023d4d: mov r10, rdx
    r10 = v10827;

    // 0x140023d50: imul r10, r9
    r10 = t395;

    // 0x140023d54: mov rbx, r10
    rbx = v10915;

    // 0x140023d57: shr rbx, 0x20
    rbx = t396;

    // 0x140023d5b: mov rcx, r10
    rcx = v10915;

    // 0x140023d5e: shr rcx, 0x3c
    rcx = t397;

    // 0x140023d62: shr rbx, cl
    rbx = t398;

    // 0x140023d65: xor rbx, r10
    rbx = t399;

    // 0x140023d68: imul rbx, r9
    rbx = t400;

    // 0x140023d6c: xor rbx, rdx
    rbx = t401;

    // 0x140023d72: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x140023d85: imul rax, rbx
    rax = t402;

    // 0x140023d93: xor rdi, rdx
    rdi = t403;

    // 0x140023d96: xor rdi, rax
    rdi = t404;

    // 0x140023d99: imul rbx, r8
    rbx = t405;

    // 0x140023da4: sub rax, rbx
    rax = t406;

    // 0x140023da7: mov rcx, rdi
    rcx = v10990;

    // 0x140023daa: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t407;
    *(uint8_t*)0x7fff001fee4e = t408;
    *(uint8_t*)0x7fff001fee4d = t409;
    *(uint8_t*)0x7fff001fee4c = t410;
    *(uint8_t*)0x7fff001fee4b = t411;
    *(uint8_t*)0x7fff001fee4a = t412;
    *(uint8_t*)0x7fff001fee49 = t413;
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
    *(uint8_t*)0x7fff001fee77 = t414;
    *(uint8_t*)0x7fff001fee76 = t415;
    *(uint8_t*)0x7fff001fee75 = t416;
    *(uint8_t*)0x7fff001fee74 = t417;
    *(uint8_t*)0x7fff001fee73 = t418;
    *(uint8_t*)0x7fff001fee72 = t419;
    *(uint8_t*)0x7fff001fee71 = t420;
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
    *(uint8_t*)0x7fff001fee97 = t421;
    *(uint8_t*)0x7fff001fee96 = t422;
    *(uint8_t*)0x7fff001fee95 = t423;
    *(uint8_t*)0x7fff001fee94 = t424;
    *(uint8_t*)0x7fff001fee93 = t425;
    *(uint8_t*)0x7fff001fee92 = t426;
    *(uint8_t*)0x7fff001fee91 = t427;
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
    *(uint8_t*)0x7fff001feecf = t428;
    *(uint8_t*)0x7fff001feece = t429;
    *(uint8_t*)0x7fff001feecd = t430;
    *(uint8_t*)0x7fff001feecc = t431;
    *(uint8_t*)0x7fff001feecb = t432;
    *(uint8_t*)0x7fff001feeca = t433;
    *(uint8_t*)0x7fff001feec9 = t434;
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
    *(uint8_t*)0x7fff001fee27 = t435;
    *(uint8_t*)0x7fff001fee26 = t436;
    *(uint8_t*)0x7fff001fee25 = t437;
    *(uint8_t*)0x7fff001fee24 = t438;
    *(uint8_t*)0x7fff001fee23 = t439;
    *(uint8_t*)0x7fff001fee22 = t440;
    *(uint8_t*)0x7fff001fee21 = t441;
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
    *(uint8_t*)0x7fff001fef2f = t442;
    *(uint8_t*)0x7fff001fef2e = t443;
    *(uint8_t*)0x7fff001fef2d = t444;
    *(uint8_t*)0x7fff001fef2c = t445;
    *(uint8_t*)0x7fff001fef2b = t446;
    *(uint8_t*)0x7fff001fef2a = t447;
    *(uint8_t*)0x7fff001fef29 = t448;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t449;
    *(uint8_t*)0x7fff001fef3e = t450;
    *(uint8_t*)0x7fff001fef3d = t451;
    *(uint8_t*)0x7fff001fef3c = t452;
    *(uint8_t*)0x7fff001fef3b = t453;
    *(uint8_t*)0x7fff001fef3a = t454;
    *(uint8_t*)0x7fff001fef39 = t455;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t456;
    *(uint8_t*)0x7fff001fef46 = t457;
    *(uint8_t*)0x7fff001fef45 = t458;
    *(uint8_t*)0x7fff001fef44 = t459;
    *(uint8_t*)0x7fff001fef43 = t460;
    *(uint8_t*)0x7fff001fef42 = t461;
    *(uint8_t*)0x7fff001fef41 = t462;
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
    *(uint8_t*)0x7fff001fef67 = t463;
    *(uint8_t*)0x7fff001fef66 = t464;
    *(uint8_t*)0x7fff001fef65 = t465;
    *(uint8_t*)0x7fff001fef64 = t466;
    *(uint8_t*)0x7fff001fef63 = t467;
    *(uint8_t*)0x7fff001fef62 = t468;
    *(uint8_t*)0x7fff001fef61 = t469;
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
    *(uint8_t*)0x7fff001fef97 = t470;
    *(uint8_t*)0x7fff001fef96 = t471;
    *(uint8_t*)0x7fff001fef95 = t472;
    *(uint8_t*)0x7fff001fef94 = t473;
    *(uint8_t*)0x7fff001fef93 = t474;
    *(uint8_t*)0x7fff001fef92 = t475;
    *(uint8_t*)0x7fff001fef91 = t476;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t477;
    *(uint8_t*)0x7fff001fef9e = t478;
    *(uint8_t*)0x7fff001fef9d = t479;
    *(uint8_t*)0x7fff001fef9c = t480;
    *(uint8_t*)0x7fff001fef9b = t481;
    *(uint8_t*)0x7fff001fef9a = t482;
    *(uint8_t*)0x7fff001fef99 = t483;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t484;
    *(uint8_t*)0x7fff001fefb6 = t485;
    *(uint8_t*)0x7fff001fefb5 = t486;
    *(uint8_t*)0x7fff001fefb4 = t487;
    *(uint8_t*)0x7fff001fefb3 = t488;
    *(uint8_t*)0x7fff001fefb2 = t489;
    *(uint8_t*)0x7fff001fefb1 = t490;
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

    // 0x140486555: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141ad6d19: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141ad6d2a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1414d608c: push rbp
    *(uint8_t*)0x7fff001fee37 = t463;
    *(uint8_t*)0x7fff001fee36 = t464;
    *(uint8_t*)0x7fff001fee35 = t465;
    *(uint8_t*)0x7fff001fee34 = t466;
    *(uint8_t*)0x7fff001fee33 = t467;
    *(uint8_t*)0x7fff001fee32 = t468;
    *(uint8_t*)0x7fff001fee31 = t469;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1414d60de: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x23dfaa5c7fca571a;

    // 0x1414d60f2: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x51dafd43222e9bee;

    // 0x1414d6105: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x51dafd43222e9bed;

    // 0x1414d610c: mov qword ptr [rbp - 0x230], rsi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v2890;

    // 0x1414d6118: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v2852;

    // 0x1414d6136: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0xd5;
    *(uint8_t*)0x7fff001fec16 = 0x88;
    *(uint8_t*)0x7fff001fec15 = 0xd0;
    *(uint8_t*)0x7fff001fec14 = 0xe6;
    *(uint8_t*)0x7fff001fec13 = 0x74;
    *(uint8_t*)0x7fff001fec12 = 0x9c;
    *(uint8_t*)0x7fff001fec11 = 0x69;
    *(uint64_t*)0x7fff001fec10 = v2947;

    // 0x1414d615e: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0xe4;
    *(uint8_t*)0x7fff001fec6e = 0x29;
    *(uint8_t*)0x7fff001fec6d = 0x31;
    *(uint8_t*)0x7fff001fec6c = 0x91;
    *(uint8_t*)0x7fff001fec6b = 0xbf;
    *(uint8_t*)0x7fff001fec6a = 0x68;
    *(uint8_t*)0x7fff001fec69 = 0x7f;
    *(uint64_t*)0x7fff001fec68 = v2992;

    // 0x1414d6172: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0x83;
    *(uint8_t*)0x7fff001febfe = 0x1b;
    *(uint8_t*)0x7fff001febfd = 0xf3;
    *(uint8_t*)0x7fff001febfc = 0xa4;
    *(uint8_t*)0x7fff001febfb = 0x79;
    *(uint8_t*)0x7fff001febfa = 0x13;
    *(uint8_t*)0x7fff001febf9 = 0x4c;
    *(uint64_t*)0x7fff001febf8 = v3012;

    // 0x1414d6181: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = t491;
    *(uint8_t*)0x7fff001fec66 = t492;
    *(uint8_t*)0x7fff001fec65 = t493;
    *(uint8_t*)0x7fff001fec64 = t494;
    *(uint8_t*)0x7fff001fec63 = t495;
    *(uint8_t*)0x7fff001fec62 = t496;
    *(uint8_t*)0x7fff001fec61 = t497;
    *(uint64_t*)0x7fff001fec60 = v3033;

    // 0x1414d6193: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = t498;
    *(uint8_t*)0x7fff001fec3e = t499;
    *(uint8_t*)0x7fff001fec3d = t500;
    *(uint8_t*)0x7fff001fec3c = t501;
    *(uint8_t*)0x7fff001fec3b = t502;
    *(uint8_t*)0x7fff001fec3a = t503;
    *(uint8_t*)0x7fff001fec39 = t504;
    *(uint64_t*)0x7fff001fec38 = v3054;

    // 0x1414d61a5: mov qword ptr [rbp - 0x228], rdx
    *(uint8_t*)0x7fff001fec0f = t505;
    *(uint8_t*)0x7fff001fec0e = t506;
    *(uint8_t*)0x7fff001fec0d = t507;
    *(uint8_t*)0x7fff001fec0c = t508;
    *(uint8_t*)0x7fff001fec0b = t509;
    *(uint8_t*)0x7fff001fec0a = t510;
    *(uint8_t*)0x7fff001fec09 = t511;
    *(uint64_t*)0x7fff001fec08 = v3075;

    // 0x1414d61c5: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x7e86b4a7424d46d5;

    // 0x1414d61cc: mov dword ptr [rbp - 0x70], esi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint8_t*)0x7fff001fedc0 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1414d61db: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x7e86b4a7424d46d6;

    // 0x1414d61e2: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3146;

    // 0x1414d620d: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3187;

    // 0x1414d6241: mov qword ptr [rbp - 0x218], r10
    *(uint8_t*)0x7fff001fec1f = 0x16;
    *(uint8_t*)0x7fff001fec1e = 0x1d;
    *(uint8_t*)0x7fff001fec1d = 0xf9;
    *(uint8_t*)0x7fff001fec1c = 0xd;
    *(uint8_t*)0x7fff001fec1b = 0xd2;
    *(uint8_t*)0x7fff001fec1a = 0xee;
    *(uint8_t*)0x7fff001fec19 = 0xce;
    *(uint64_t*)0x7fff001fec18 = v2974;

    // 0x1414d6250: mov qword ptr [rbp - 0x210], r9
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v2982;

    // 0x1414d6264: mov qword ptr [rbp - 0x1d8], r8
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3317;

    // 0x1414d6276: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3338;

    // 0x1414d6292: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xee;
    *(uint64_t*)0x7fff001fecc8 = v2673;

    // 0x1414d629d: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0xe7;
    *(uint8_t*)0x7fff001fed1e = 0x6e;
    *(uint8_t*)0x7fff001fed1d = 0x92;
    *(uint8_t*)0x7fff001fed1c = 0x66;
    *(uint8_t*)0x7fff001fed1b = 0xdc;
    *(uint8_t*)0x7fff001fed1a = 0x80;
    *(uint8_t*)0x7fff001fed19 = 0xe4;
    *(uint64_t*)0x7fff001fed18 = v3396;

    // 0x1414d62a9: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t512;
    *(uint8_t*)0x7fff001fee06 = t513;
    *(uint8_t*)0x7fff001fee05 = t514;
    *(uint8_t*)0x7fff001fee04 = t515;
    *(uint8_t*)0x7fff001fee03 = t516;
    *(uint8_t*)0x7fff001fee02 = t517;
    *(uint8_t*)0x7fff001fee01 = t518;
    *(uint64_t*)0x7fff001fee00 = v3409;

    // 0x1414d62b2: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v3422;

    // 0x1414d62be: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t519;
    *(uint8_t*)0x7fff001fedd6 = t520;
    *(uint8_t*)0x7fff001fedd5 = t521;
    *(uint8_t*)0x7fff001fedd4 = t522;
    *(uint8_t*)0x7fff001fedd3 = t523;
    *(uint8_t*)0x7fff001fedd2 = t524;
    *(uint8_t*)0x7fff001fedd1 = t525;
    *(uint64_t*)0x7fff001fedd0 = v3435;

    // 0x1414d62ca: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t526;
    *(uint8_t*)0x7fff001fedde = t527;
    *(uint8_t*)0x7fff001feddd = t528;
    *(uint8_t*)0x7fff001feddc = t529;
    *(uint8_t*)0x7fff001feddb = t530;
    *(uint8_t*)0x7fff001fedda = t531;
    *(uint8_t*)0x7fff001fedd9 = t532;
    *(uint64_t*)0x7fff001fedd8 = v3448;

    // 0x1414d62d6: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3461;

    // 0x1414d62e5: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3474;

    // 0x1414d62f4: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t533;
    *(uint8_t*)0x7fff001fed6e = t534;
    *(uint8_t*)0x7fff001fed6d = t535;
    *(uint8_t*)0x7fff001fed6c = t536;
    *(uint8_t*)0x7fff001fed6b = t537;
    *(uint8_t*)0x7fff001fed6a = t538;
    *(uint8_t*)0x7fff001fed69 = t539;
    *(uint64_t*)0x7fff001fed68 = v3487;

    // 0x1414d62fb: mov esi, dword ptr [r12 + 0x100]
    *(bytes<0>*)<sym> = t540;

    // 0x1414d630b: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t541;
    *(uint8_t*)0x7fff001fed66 = t542;
    *(uint8_t*)0x7fff001fed65 = t543;
    *(uint8_t*)0x7fff001fed64 = t544;
    *(uint8_t*)0x7fff001fed63 = t545;
    *(uint8_t*)0x7fff001fed62 = t546;
    *(uint8_t*)0x7fff001fed61 = t547;
    *(uint64_t*)0x7fff001fed60 = v3503;

    // 0x1414d631a: mov qword ptr [rbp - 0x1f0], r8
    *(uint8_t*)0x7fff001fec47 = t548;
    *(uint8_t*)0x7fff001fec46 = t549;
    *(uint8_t*)0x7fff001fec45 = t550;
    *(uint8_t*)0x7fff001fec44 = t551;
    *(uint8_t*)0x7fff001fec43 = t552;
    *(uint8_t*)0x7fff001fec42 = t553;
    *(uint8_t*)0x7fff001fec41 = t554;
    *(uint64_t*)0x7fff001fec40 = v3516;

    // 0x1414d6331: mov qword ptr [rbp - 0x208], r8
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v3531;

    // 0x1414d6340: mov qword ptr [rbp - 0x200], r8
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3544;

    // 0x1414d636f: movdqu xmmword ptr [rax + rcx], xmm1
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x161df90dd2eece4e;

    // 0x1414d6381: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x1414d63b0: mov dword ptr [rcx + rax], esi
    *(uint8_t*)0x7fff001fed43 = t460;
    *(uint8_t*)0x7fff001fed42 = t461;
    *(uint8_t*)0x7fff001fed41 = t462;
    *(uint32_t*)0x7fff001fed40 = v3500;

    // 0x1414d6422: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x15;
    *(uint8_t*)0x7fff001fec4e = 0x56;
    *(uint8_t*)0x7fff001fec4d = 0x32;
    *(uint8_t*)0x7fff001fec4c = 0x3d;
    *(uint8_t*)0x7fff001fec4b = 0x84;
    *(uint8_t*)0x7fff001fec4a = 0xe5;
    *(uint8_t*)0x7fff001fec49 = 0x35;
    *(uint64_t*)0x7fff001fec48 = v3804;

    // 0x1414d6429: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t555;
    *(uint8_t*)0x7fff001fed2e = t556;
    *(uint8_t*)0x7fff001fed2d = t557;
    *(uint8_t*)0x7fff001fed2c = t558;
    *(uint8_t*)0x7fff001fed2b = t559;
    *(uint8_t*)0x7fff001fed2a = t560;
    *(uint8_t*)0x7fff001fed29 = t561;
    *(uint64_t*)0x7fff001fed28 = v3529;

    // 0x1414d6451: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed47 = t562;
    *(uint8_t*)0x7fff001fed46 = t563;
    *(uint8_t*)0x7fff001fed45 = t564;
    *(uint8_t*)0x7fff001fed44 = t565;
    *(uint8_t*)0x7fff001fed43 = t566;
    *(uint8_t*)0x7fff001fed42 = t567;
    *(uint8_t*)0x7fff001fed41 = t568;
    *(uint64_t*)0x7fff001fed40 = v3855;

    // 0x1414d6479: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x807000;

    // 0x1414d6493: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3924;

    // 0x1414d6499: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0x38ba26;

    // 0x1414d649e: cmp edx, eax
    *(bytes<0>*)<sym> = 0x807000;

    // 0x1414d64bf: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x2d;
    *(uint64_t*)0x7fff001feda0 = v3997;

    // 0x1414d64c8: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x38ba26;

    // 0x1414d6545: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x1414d6566: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0xcf;
    *(uint8_t*)0x7fff001fec7e = 0xd;
    *(uint8_t*)0x7fff001fec7d = 0x6c;
    *(uint8_t*)0x7fff001fec7c = 0xa5;
    *(uint8_t*)0x7fff001fec7b = 0xfc;
    *(uint8_t*)0x7fff001fec7a = 0x93;
    *(uint8_t*)0x7fff001fec79 = 0x5c;
    *(uint64_t*)0x7fff001fec78 = v4217;

    // 0x1414d657a: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0xdb;
    *(uint8_t*)0x7fff001fedce = 0xc5;
    *(uint8_t*)0x7fff001fedcd = 0x5a;
    *(uint8_t*)0x7fff001fedcc = 0x47;
    *(uint8_t*)0x7fff001fedcb = 0x3f;
    *(uint8_t*)0x7fff001fedca = 0x36;
    *(uint8_t*)0x7fff001fedc9 = 0x91;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x1414d65df: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2871;

    // 0x1414d6608: and r10d, 0x108365f6
    *(bytes<0>*)<sym> = t569;

    // 0x1414d6614: cmp rdi, r9
    *(bytes<0>*)<sym> = t570;

    // 0x1414d661a: or ebx, r10d
    *(bytes<0>*)<sym> = t571;

    // 0x1414d661d: cmp r9, r8
    *(bytes<0>*)<sym> = t572;

    // 0x1414d6620: adc r11d, 0
    *(bytes<0>*)<sym> = t573;

    // 0x1414d6624: sub r11d, ebx
    *(bytes<0>*)<sym> = t574;

    // 0x1414d6627: add r11d, 0x1841b2fb
    *(bytes<0>*)<sym> = t575;

    // 0x1414d6635: mov qword ptr [rbp - 0x1c0], r11
    *(uint8_t*)0x7fff001fec77 = t576;
    *(uint8_t*)0x7fff001fec76 = t577;
    *(uint8_t*)0x7fff001fec75 = t578;
    *(uint8_t*)0x7fff001fec74 = t579;
    *(uint8_t*)0x7fff001fec73 = t580;
    *(uint8_t*)0x7fff001fec72 = t581;
    *(uint8_t*)0x7fff001fec71 = t582;
    *(uint64_t*)0x7fff001fec70 = v4496;

    // 0x1414d664c: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x7d;
    *(uint8_t*)0x7fff001fec8e = 0x53;
    *(uint8_t*)0x7fff001fec8d = 0x8b;
    *(uint8_t*)0x7fff001fec8c = 0x5d;
    *(uint8_t*)0x7fff001fec8b = 0x7e;
    *(uint8_t*)0x7fff001fec8a = 0xcd;
    *(uint8_t*)0x7fff001fec89 = 0x9b;
    *(uint64_t*)0x7fff001fec88 = v4516;

    // 0x1414d6660: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = 0x82;
    *(uint8_t*)0x7fff001fec86 = 0xac;
    *(uint8_t*)0x7fff001fec85 = 0x74;
    *(uint8_t*)0x7fff001fec84 = 0xa2;
    *(uint8_t*)0x7fff001fec83 = 0x81;
    *(uint8_t*)0x7fff001fec82 = 0x32;
    *(uint8_t*)0x7fff001fec81 = 0x64;
    *(uint64_t*)0x7fff001fec80 = v4539;

    // 0x1414d6688: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff11f = t583;
    *(uint8_t*)0x7fff001ff11e = t584;
    *(uint8_t*)0x7fff001ff11d = t585;
    *(uint8_t*)0x7fff001ff11c = t586;
    *(uint8_t*)0x7fff001ff11b = t587;
    *(uint8_t*)0x7fff001ff11a = t588;
    *(uint8_t*)0x7fff001ff119 = t589;
    *(uint64_t*)0x7fff001ff118 = v4596;

    // 0x1414d66a2: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x807000;

    // 0x1414d66bb: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x38ba26;

    // 0x1414d6710: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x807000;

    // 0x1414d6724: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x38ba26;

    // 0x1414d673d: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x2d;
    *(uint8_t*)0x7fff001fedbe = 0x5b;
    *(uint8_t*)0x7fff001fedbd = 0x38;
    *(uint8_t*)0x7fff001fedbc = 0xba;
    *(uint8_t*)0x7fff001fedbb = 0x26;
    *(uint8_t*)0x7fff001fedba = 0x80;
    *(uint8_t*)0x7fff001fedb9 = 0x71;
    *(uint64_t*)0x7fff001fedb8 = v4845;

    // 0x1414d6752: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4875;

    // 0x1414d6771: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x170;

    // 0x1414d6788: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414d67ac: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v4890;

    // 0x1414d67b0: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xd2;
    *(uint8_t*)0x7fff001fed9e = 0xa5;
    *(uint8_t*)0x7fff001fed9d = 0x47;
    *(uint8_t*)0x7fff001fed9c = 0x44;
    *(uint8_t*)0x7fff001fed9b = 0xd9;
    *(uint8_t*)0x7fff001fed9a = 0x9f;
    *(uint8_t*)0x7fff001fed99 = 0x7b;
    *(uint64_t*)0x7fff001fed98 = v5001;

    // 0x1414d67ca: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x807000;

    // 0x1414d67e2: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x38ba26;

    // 0x1414d6813: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xd2;
    *(uint8_t*)0x7fff001fedae = 0xa5;
    *(uint8_t*)0x7fff001fedad = 0x47;
    *(uint8_t*)0x7fff001fedac = 0x44;
    *(uint8_t*)0x7fff001fedab = 0xd9;
    *(uint8_t*)0x7fff001fedaa = 0x9f;
    *(uint8_t*)0x7fff001feda9 = 0x7b;
    *(uint64_t*)0x7fff001feda8 = v5143;

    // 0x1414d682c: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x180;

    // 0x1414d6842: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414d6852: movdqu xmm0, xmmword ptr [r13 + r9]
    *(bytes<0>*)<sym> = t590;

    // 0x1414d6885: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5284;

    // 0x1414d688f: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x2d;
    *(uint8_t*)0x7fff001fed26 = 0x5b;
    *(uint8_t*)0x7fff001fed25 = 0x38;
    *(uint8_t*)0x7fff001fed24 = 0xba;
    *(uint8_t*)0x7fff001fed23 = 0x26;
    *(uint8_t*)0x7fff001fed22 = 0x80;
    *(uint8_t*)0x7fff001fed21 = 0x70;
    *(uint64_t*)0x7fff001fed20 = v5158;

    // 0x1414d689f: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x188;

    // 0x1414d68b6: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414d68ea: cmp edx, eax
    *(bytes<0>*)<sym> = 0x807000;

    // 0x1414d6901: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x38ba26;

    // 0x1414d6947: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x807000;

    // 0x1414d695e: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x38ba26;

    // 0x1414d69a1: cmp r13d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x1a0;

    // 0x1414d69b5: cmp r9d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414d69c8: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t591;
    *(uint8_t*)0x7fff001fec9e = t592;
    *(uint8_t*)0x7fff001fec9d = t593;
    *(uint8_t*)0x7fff001fec9c = t594;
    *(uint8_t*)0x7fff001fec9b = t595;
    *(uint8_t*)0x7fff001fec9a = t596;
    *(uint8_t*)0x7fff001fec99 = t597;
    *(uint64_t*)0x7fff001fec98 = v5725;

    // 0x1414d69da: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t598;
    *(uint8_t*)0x7fff001feca6 = t599;
    *(uint8_t*)0x7fff001feca5 = t600;
    *(uint8_t*)0x7fff001feca4 = t601;
    *(uint8_t*)0x7fff001feca3 = t602;
    *(uint8_t*)0x7fff001feca2 = t603;
    *(uint8_t*)0x7fff001feca1 = t604;
    *(uint64_t*)0x7fff001feca0 = v5740;

    // 0x1414d69ec: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = t605;
    *(uint8_t*)0x7fff001fec96 = t606;
    *(uint8_t*)0x7fff001fec95 = t607;
    *(uint8_t*)0x7fff001fec94 = t608;
    *(uint8_t*)0x7fff001fec93 = t609;
    *(uint8_t*)0x7fff001fec92 = t610;
    *(uint8_t*)0x7fff001fec91 = t611;
    *(uint64_t*)0x7fff001fec90 = v5755;

    // 0x1414d69fb: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t612;
    *(uint8_t*)0x7fff001fecc6 = t613;
    *(uint8_t*)0x7fff001fecc5 = t614;
    *(uint8_t*)0x7fff001fecc4 = t615;
    *(uint8_t*)0x7fff001fecc3 = t616;
    *(uint8_t*)0x7fff001fecc2 = t617;
    *(uint8_t*)0x7fff001fecc1 = t618;
    *(uint64_t*)0x7fff001fecc0 = v5770;

    // 0x1414d6a06: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t619;
    *(uint8_t*)0x7fff001fecde = t620;
    *(uint8_t*)0x7fff001fecdd = t621;
    *(uint8_t*)0x7fff001fecdc = t622;
    *(uint8_t*)0x7fff001fecdb = t623;
    *(uint8_t*)0x7fff001fecda = t624;
    *(uint8_t*)0x7fff001fecd9 = t625;
    *(uint64_t*)0x7fff001fecd8 = v5783;

    // 0x1414d6a11: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t626;
    *(uint8_t*)0x7fff001fecae = t627;
    *(uint8_t*)0x7fff001fecad = t628;
    *(uint8_t*)0x7fff001fecac = t629;
    *(uint8_t*)0x7fff001fecab = t630;
    *(uint8_t*)0x7fff001fecaa = t631;
    *(uint8_t*)0x7fff001feca9 = t632;
    *(uint64_t*)0x7fff001feca8 = v5796;

    // 0x1414d6a21: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t633;
    *(uint8_t*)0x7fff001fecd6 = t634;
    *(uint8_t*)0x7fff001fecd5 = t635;
    *(uint8_t*)0x7fff001fecd4 = t636;
    *(uint8_t*)0x7fff001fecd3 = t637;
    *(uint8_t*)0x7fff001fecd2 = t638;
    *(uint8_t*)0x7fff001fecd1 = t639;
    *(uint64_t*)0x7fff001fecd0 = v5817;

    // 0x1414d6af6: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v6039;

    // 0x1414d6b4c: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t640;
    *(uint8_t*)0x7fff001fecee = t641;
    *(uint8_t*)0x7fff001feced = t642;
    *(uint8_t*)0x7fff001fecec = t643;
    *(uint8_t*)0x7fff001feceb = t644;
    *(uint8_t*)0x7fff001fecea = t645;
    *(uint8_t*)0x7fff001fece9 = t646;
    *(uint64_t*)0x7fff001fece8 = v6147;

    // 0x1414d6b80: mov ecx, edx
    *(bytes<0>*)<sym> = t647;

    // 0x1414d6bab: mov ecx, edx
    *(bytes<0>*)<sym> = t648;

    // 0x1414d6bd7: mov ecx, edx
    *(bytes<0>*)<sym> = t649;

    // 0x1414d6bfa: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = t650;
    *(uint8_t*)0x7fff001fecbe = t651;
    *(uint8_t*)0x7fff001fecbd = t652;
    *(uint8_t*)0x7fff001fecbc = t653;
    *(uint8_t*)0x7fff001fecbb = t654;
    *(uint8_t*)0x7fff001fecba = t655;
    *(uint8_t*)0x7fff001fecb9 = t656;
    *(uint64_t*)0x7fff001fecb8 = v6170;

    // 0x1414d6c1a: mov ecx, edx
    *(bytes<0>*)<sym> = t657;

    // 0x1414d6c46: mov qword ptr [rbp - 0x180], r14
    *(uint8_t*)0x7fff001fecb7 = t658;
    *(uint8_t*)0x7fff001fecb6 = t659;
    *(uint8_t*)0x7fff001fecb5 = t660;
    *(uint8_t*)0x7fff001fecb4 = t661;
    *(uint8_t*)0x7fff001fecb3 = t662;
    *(uint8_t*)0x7fff001fecb2 = t663;
    *(uint8_t*)0x7fff001fecb1 = t664;
    *(uint64_t*)0x7fff001fecb0 = v6454;

    // 0x1414d6c85: mov ecx, edx
    *(bytes<0>*)<sym> = t665;

    // 0x1414d6c9e: cmp r10, rax
    *(bytes<0>*)<sym> = t666;

    // 0x1414d6ca9: and eax, ebx
    *(bytes<0>*)<sym> = t667;

    // 0x1414d6cae: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t668;
    *(uint8_t*)0x7fff001fee0e = t669;
    *(uint8_t*)0x7fff001fee0d = t670;
    *(uint8_t*)0x7fff001fee0c = t671;
    *(uint8_t*)0x7fff001fee0b = t672;
    *(uint8_t*)0x7fff001fee0a = t673;
    *(uint8_t*)0x7fff001fee09 = t674;
    *(uint64_t*)0x7fff001fee08 = v6576;

    // 0x1414d6d3b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6750;

    // 0x1414d6de4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x99a2bf740c606a03;

    // 0x1414d6e25: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7009;

    // 0x1414d6e36: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = 0x78;
    *(uint8_t*)0x7fff001fece6 = 0x76;
    *(uint8_t*)0x7fff001fece5 = 0xab;
    *(uint8_t*)0x7fff001fece4 = 0x8d;
    *(uint8_t*)0x7fff001fece3 = 0x70;
    *(uint8_t*)0x7fff001fece2 = 0xa5;
    *(uint8_t*)0x7fff001fece1 = 0x9a;
    *(uint64_t*)0x7fff001fece0 = v7040;

    // 0x1414d6e84: mov ecx, edx
    *(bytes<0>*)<sym> = t675;

    // 0x1414d6ec0: mov ecx, edx
    *(bytes<0>*)<sym> = t676;

    // 0x1414d6eee: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t677;
    *(uint8_t*)0x7fff001fee26 = t678;
    *(uint8_t*)0x7fff001fee25 = t679;
    *(uint8_t*)0x7fff001fee24 = t680;
    *(uint8_t*)0x7fff001fee23 = t681;
    *(uint8_t*)0x7fff001fee22 = t682;
    *(uint8_t*)0x7fff001fee21 = t683;
    *(uint64_t*)0x7fff001fee20 = v7162;

    // 0x1414d6ef5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7280;

    // 0x1414d6f0d: cmp r8, rcx
    *(bytes<0>*)<sym> = t684;

    // 0x1414d6f14: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = t685;
    *(uint8_t*)0x7fff001fee2f = t685;

    // 0x1414d6f3b: mov ecx, edx
    *(bytes<0>*)<sym> = t686;

    // 0x1414d6f56: cmp r10, rcx
    *(bytes<0>*)<sym> = t687;

    // 0x1414d6f5f: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v7402;

    // 0x1414d6f89: mov ecx, edx
    *(bytes<0>*)<sym> = t688;

    // 0x1414d6f95: mov r9d, r15d
    *(bytes<0>*)<sym> = t689;

    // 0x1414d6fad: cmp r10, rcx
    *(bytes<0>*)<sym> = t690;

    // 0x1414d6fb3: mov dword ptr [rbp - 0x6c], edx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = t691;
    *(uint32_t*)0x7fff001fedc4 = t692;

    // 0x1414d6fd9: mov ecx, edx
    *(bytes<0>*)<sym> = t693;

    // 0x1414d7025: mov ecx, edx
    *(bytes<0>*)<sym> = t694;

    // 0x1414d7061: mov ecx, edx
    *(bytes<0>*)<sym> = t695;

    // 0x1414d70a0: mov ecx, edx
    *(bytes<0>*)<sym> = t696;

    // 0x1414d70bc: movzx eax, r9b
    *(bytes<0>*)<sym> = t697;
    *(bytes<0>*)<sym> = t698;

    // 0x1414d70c0: and eax, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t699;

    // 0x1414d70c3: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t700;
    *(uint8_t*)0x7fff001fede6 = t701;
    *(uint8_t*)0x7fff001fede5 = t702;
    *(uint8_t*)0x7fff001fede4 = t703;
    *(uint8_t*)0x7fff001fede3 = t704;
    *(uint8_t*)0x7fff001fede2 = t705;
    *(uint8_t*)0x7fff001fede1 = t706;
    *(uint64_t*)0x7fff001fede0 = v7842;

    // 0x1414d70ec: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7895;

    // 0x1414d711e: mov ecx, edx
    *(bytes<0>*)<sym> = t707;

    // 0x1414d713d: cmp r15, rcx
    *(bytes<0>*)<sym> = t708;

    // 0x1414d7164: mov ecx, edx
    *(bytes<0>*)<sym> = t709;

    // 0x1414d7173: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = t710;
    *(uint8_t*)0x7fff001fecf6 = t711;
    *(uint8_t*)0x7fff001fecf5 = t712;
    *(uint8_t*)0x7fff001fecf4 = t713;
    *(uint8_t*)0x7fff001fecf3 = t714;
    *(uint8_t*)0x7fff001fecf2 = t715;
    *(uint8_t*)0x7fff001fecf1 = t716;
    *(uint64_t*)0x7fff001fecf0 = v8064;

    // 0x1414d7197: movzx eax, r9b
    *(bytes<0>*)<sym> = t717;
    *(bytes<0>*)<sym> = t718;

    // 0x1414d719b: and r8d, eax
    *(bytes<0>*)<sym> = t719;

    // 0x1414d719e: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t720;
    *(uint8_t*)0x7fff001fee26 = t721;
    *(uint8_t*)0x7fff001fee25 = t722;
    *(uint8_t*)0x7fff001fee24 = t723;
    *(uint8_t*)0x7fff001fee23 = t724;
    *(uint8_t*)0x7fff001fee22 = t725;
    *(uint8_t*)0x7fff001fee21 = t726;
    *(uint64_t*)0x7fff001fee20 = v8131;

    // 0x1414d71c0: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t727;
    *(uint8_t*)0x7fff001fedb6 = t728;
    *(uint8_t*)0x7fff001fedb5 = t729;
    *(uint8_t*)0x7fff001fedb4 = t730;
    *(uint8_t*)0x7fff001fedb3 = t731;
    *(uint8_t*)0x7fff001fedb2 = t732;
    *(uint8_t*)0x7fff001fedb1 = t733;
    *(uint64_t*)0x7fff001fedb0 = v8179;

    // 0x1414d71ed: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8222;

    // 0x1414d71f5: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t734;
    *(uint8_t*)0x7fff001fecfe = t735;
    *(uint8_t*)0x7fff001fecfd = t736;
    *(uint8_t*)0x7fff001fecfc = t737;
    *(uint8_t*)0x7fff001fecfb = t738;
    *(uint8_t*)0x7fff001fecfa = t739;
    *(uint8_t*)0x7fff001fecf9 = t740;
    *(uint64_t*)0x7fff001fecf8 = v8240;

    // 0x1414d7233: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t741;
    *(uint8_t*)0x7fff001fed06 = t742;
    *(uint8_t*)0x7fff001fed05 = t743;
    *(uint8_t*)0x7fff001fed04 = t744;
    *(uint8_t*)0x7fff001fed03 = t745;
    *(uint8_t*)0x7fff001fed02 = t746;
    *(uint8_t*)0x7fff001fed01 = t747;
    *(uint64_t*)0x7fff001fed00 = v8301;

    // 0x1414d7240: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t748;
    *(uint8_t*)0x7fff001fee06 = t749;
    *(uint8_t*)0x7fff001fee05 = t750;
    *(uint8_t*)0x7fff001fee04 = t751;
    *(uint8_t*)0x7fff001fee03 = t752;
    *(uint8_t*)0x7fff001fee02 = t753;
    *(uint8_t*)0x7fff001fee01 = t754;
    *(uint64_t*)0x7fff001fee00 = v8324;

    // 0x1414d72aa: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8456;

    // 0x1414d72dd: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8515;

    // 0x1414d72f3: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t755;
    *(uint8_t*)0x7fff001fee06 = t756;
    *(uint8_t*)0x7fff001fee05 = t757;
    *(uint8_t*)0x7fff001fee04 = t758;
    *(uint8_t*)0x7fff001fee03 = t759;
    *(uint8_t*)0x7fff001fee02 = t760;
    *(uint8_t*)0x7fff001fee01 = t761;
    *(uint64_t*)0x7fff001fee00 = v8549;

    // 0x1414d72ff: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t762;
    *(uint8_t*)0x7fff001fed3e = t763;
    *(uint8_t*)0x7fff001fed3d = t764;
    *(uint8_t*)0x7fff001fed3c = t765;
    *(uint8_t*)0x7fff001fed3b = t766;
    *(uint8_t*)0x7fff001fed3a = t767;
    *(uint8_t*)0x7fff001fed39 = t768;
    *(uint64_t*)0x7fff001fed38 = v8566;

    // 0x1414d7309: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414d7354: cmp r9, rsi
    *(bytes<0>*)<sym> = v8397;

    // 0x1414d735a: cmp r10, rsi
    *(bytes<0>*)<sym> = v8677;

    // 0x1414d7377: mov qword ptr [rax + rsi], r9
    *(uint8_t*)0x7fff001ff00f = t769;
    *(uint8_t*)0x7fff001ff00e = t770;
    *(uint8_t*)0x7fff001ff00d = t771;
    *(uint8_t*)0x7fff001ff00c = t772;
    *(uint8_t*)0x7fff001ff00b = t773;
    *(uint8_t*)0x7fff001ff00a = t774;
    *(uint8_t*)0x7fff001ff009 = t775;
    *(uint64_t*)0x7fff001ff008 = v8725;

    // 0x1414d7394: cmp r8, qword ptr [rbp - 0x128]
    *(bytes<0>*)<sym> = v8533;

    // 0x1414d73f3: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t776;
    *(uint8_t*)0x7fff001fee46 = t777;
    *(uint8_t*)0x7fff001fee45 = t778;
    *(uint8_t*)0x7fff001fee44 = t779;
    *(uint8_t*)0x7fff001fee43 = t780;
    *(uint8_t*)0x7fff001fee42 = t781;
    *(uint8_t*)0x7fff001fee41 = t782;
    *(uint64_t*)0x7fff001fee40 = v8914;

    // 0x1414d73f7: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t783;
    *(uint8_t*)0x7fff001fee4e = t784;
    *(uint8_t*)0x7fff001fee4d = t785;
    *(uint8_t*)0x7fff001fee4c = t786;
    *(uint8_t*)0x7fff001fee4b = t787;
    *(uint8_t*)0x7fff001fee4a = t788;
    *(uint8_t*)0x7fff001fee49 = t789;
    *(uint64_t*)0x7fff001fee48 = v8904;

    // 0x1414d7413: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x7c;
    *(uint8_t*)0x7fff001fed86 = 0xe4;
    *(uint8_t*)0x7fff001fed85 = 0xc;
    *(uint8_t*)0x7fff001fed84 = 0x5b;
    *(uint8_t*)0x7fff001fed83 = 0x86;
    *(uint8_t*)0x7fff001fed82 = 0xec;
    *(uint8_t*)0x7fff001fed81 = 0xb3;
    *(uint64_t*)0x7fff001fed80 = v8942;

    // 0x1414d7420: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x1b;
    *(uint8_t*)0x7fff001fee06 = 0xd6;
    *(uint8_t*)0x7fff001fee05 = 0xce;
    *(uint8_t*)0x7fff001fee04 = 0x6e;
    *(uint8_t*)0x7fff001fee03 = 0x40;
    *(uint8_t*)0x7fff001fee02 = 0x97;
    *(uint8_t*)0x7fff001fee01 = 0x80;
    *(uint64_t*)0x7fff001fee00 = v8965;

    // 0x1414d749e: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t790;
    *(uint8_t*)0x7fff001fee76 = t791;
    *(uint8_t*)0x7fff001fee75 = t792;
    *(uint8_t*)0x7fff001fee74 = t793;
    *(uint8_t*)0x7fff001fee73 = t794;
    *(uint8_t*)0x7fff001fee72 = t795;
    *(uint8_t*)0x7fff001fee71 = t796;
    *(uint64_t*)0x7fff001fee70 = v9128;

    // 0x1414d74f3: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t797;
    *(uint8_t*)0x7fff001fee8e = t798;
    *(uint8_t*)0x7fff001fee8d = t799;
    *(uint8_t*)0x7fff001fee8c = t800;
    *(uint8_t*)0x7fff001fee8b = t801;
    *(uint8_t*)0x7fff001fee8a = t802;
    *(uint8_t*)0x7fff001fee89 = t803;
    *(uint64_t*)0x7fff001fee88 = v9235;

    // 0x1414d74fb: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t804;
    *(uint8_t*)0x7fff001fed96 = t805;
    *(uint8_t*)0x7fff001fed95 = t806;
    *(uint8_t*)0x7fff001fed94 = t807;
    *(uint8_t*)0x7fff001fed93 = t808;
    *(uint8_t*)0x7fff001fed92 = t809;
    *(uint8_t*)0x7fff001fed91 = t810;
    *(uint64_t*)0x7fff001fed90 = v9254;

    // 0x1414d752b: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t811;
    *(uint8_t*)0x7fff001fee96 = t812;
    *(uint8_t*)0x7fff001fee95 = t813;
    *(uint8_t*)0x7fff001fee94 = t814;
    *(uint8_t*)0x7fff001fee93 = t815;
    *(uint8_t*)0x7fff001fee92 = t816;
    *(uint8_t*)0x7fff001fee91 = t817;
    *(uint64_t*)0x7fff001fee90 = v9318;

    // 0x1414d7545: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t818;
    *(uint8_t*)0x7fff001feece = t819;
    *(uint8_t*)0x7fff001feecd = t820;
    *(uint8_t*)0x7fff001feecc = t821;
    *(uint8_t*)0x7fff001feecb = t822;
    *(uint8_t*)0x7fff001feeca = t823;
    *(uint8_t*)0x7fff001feec9 = t824;
    *(uint64_t*)0x7fff001feec8 = v9353;

    // 0x1414d7566: pshufd xmm1, xmm0, 0xee
    *(bytes<0>*)<sym> = t825;

    // 0x1414d7570: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = v3866;
    *(uint8_t*)0x7fff001fedd6 = v3867;
    *(uint8_t*)0x7fff001fedd5 = v3868;
    *(uint8_t*)0x7fff001fedd4 = v3869;
    *(uint8_t*)0x7fff001fedd3 = v3870;
    *(uint8_t*)0x7fff001fedd2 = v3871;
    *(uint8_t*)0x7fff001fedd1 = v3872;
    *(uint64_t*)0x7fff001fedd0 = v9393;

    // 0x1414d7583: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t826;
    *(uint8_t*)0x7fff001fedde = t827;
    *(uint8_t*)0x7fff001feddd = t828;
    *(uint8_t*)0x7fff001feddc = t829;
    *(uint8_t*)0x7fff001feddb = t830;
    *(uint8_t*)0x7fff001fedda = t831;
    *(uint8_t*)0x7fff001fedd9 = t832;
    *(uint64_t*)0x7fff001fedd8 = v9416;

    // 0x1414d7591: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t833;
    *(uint8_t*)0x7fff001feeee = t834;
    *(uint8_t*)0x7fff001feeed = t835;
    *(uint8_t*)0x7fff001feeec = t836;
    *(uint8_t*)0x7fff001feeeb = t837;
    *(uint8_t*)0x7fff001feeea = t838;
    *(uint8_t*)0x7fff001feee9 = t839;
    *(uint64_t*)0x7fff001feee8 = v9382;

    // 0x1414d7599: mov eax, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t692;

    // 0x1414d75a9: movzx eax, al
    *(bytes<0>*)<sym> = t840;
    *(bytes<0>*)<sym> = t841;

    // 0x1414d75b0: and esi, eax
    *(bytes<0>*)<sym> = t842;

    // 0x1414d75b2: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t843;
    *(uint8_t*)0x7fff001fedfe = t844;
    *(uint8_t*)0x7fff001fedfd = t845;
    *(uint8_t*)0x7fff001fedfc = t846;
    *(uint8_t*)0x7fff001fedfb = t847;
    *(uint8_t*)0x7fff001fedfa = t848;
    *(uint8_t*)0x7fff001fedf9 = t849;
    *(uint64_t*)0x7fff001fedf8 = v9476;

    // 0x1414d75ea: or eax, r8d
    *(bytes<0>*)<sym> = t850;

    // 0x1414d75f7: or esi, ecx
    *(bytes<0>*)<sym> = t851;

    // 0x1414d75f9: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t852;
    *(uint8_t*)0x7fff001fedee = t853;
    *(uint8_t*)0x7fff001feded = t854;
    *(uint8_t*)0x7fff001fedec = t855;
    *(uint8_t*)0x7fff001fedeb = t856;
    *(uint8_t*)0x7fff001fedea = t857;
    *(uint8_t*)0x7fff001fede9 = t858;
    *(uint64_t*)0x7fff001fede8 = v9579;

    // 0x1414d75fd: or eax, esi
    *(bytes<0>*)<sym> = t859;

    // 0x1414d7613: mov qword ptr [r12 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = t860;
    *(uint8_t*)0x7fff001fef26 = t861;
    *(uint8_t*)0x7fff001fef25 = t862;
    *(uint8_t*)0x7fff001fef24 = t863;
    *(uint8_t*)0x7fff001fef23 = t864;
    *(uint8_t*)0x7fff001fef22 = t865;
    *(uint8_t*)0x7fff001fef21 = t866;
    *(uint64_t*)0x7fff001fef20 = v9637;

    // 0x1414d761b: mov qword ptr [r12 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = t867;
    *(uint8_t*)0x7fff001fef1e = t868;
    *(uint8_t*)0x7fff001fef1d = t869;
    *(uint8_t*)0x7fff001fef1c = t870;
    *(uint8_t*)0x7fff001fef1b = t871;
    *(uint8_t*)0x7fff001fef1a = t872;
    *(uint8_t*)0x7fff001fef19 = t873;
    *(uint64_t*)0x7fff001fef18 = v9629;

    // 0x1414d7652: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t874;
    *(uint8_t*)0x7fff001fef2e = t875;
    *(uint8_t*)0x7fff001fef2d = t876;
    *(uint8_t*)0x7fff001fef2c = t877;
    *(uint8_t*)0x7fff001fef2b = t878;
    *(uint8_t*)0x7fff001fef2a = t879;
    *(uint8_t*)0x7fff001fef29 = t880;
    *(uint64_t*)0x7fff001fef28 = v9714;

    // 0x1414d76d6: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t881;
    *(uint8_t*)0x7fff001fef36 = t882;
    *(uint8_t*)0x7fff001fef35 = t883;
    *(uint8_t*)0x7fff001fef34 = t884;
    *(uint8_t*)0x7fff001fef33 = t885;
    *(uint8_t*)0x7fff001fef32 = t886;
    *(uint8_t*)0x7fff001fef31 = t887;
    *(uint64_t*)0x7fff001fef30 = v9873;

    // 0x1414d7714: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t888;
    *(uint8_t*)0x7fff001fef3e = t889;
    *(uint8_t*)0x7fff001fef3d = t890;
    *(uint8_t*)0x7fff001fef3c = t891;
    *(uint8_t*)0x7fff001fef3b = t892;
    *(uint8_t*)0x7fff001fef3a = t893;
    *(uint8_t*)0x7fff001fef39 = t894;
    *(uint64_t*)0x7fff001fef38 = v9946;

    // 0x1414d7734: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t895;
    *(uint8_t*)0x7fff001fef66 = t896;
    *(uint8_t*)0x7fff001fef65 = t897;
    *(uint8_t*)0x7fff001fef64 = t898;
    *(uint8_t*)0x7fff001fef63 = t899;
    *(uint8_t*)0x7fff001fef62 = t900;
    *(uint8_t*)0x7fff001fef61 = t901;
    *(uint64_t*)0x7fff001fef60 = v9981;

    // 0x1414d7754: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t902;
    *(uint8_t*)0x7fff001fef96 = t903;
    *(uint8_t*)0x7fff001fef95 = t904;
    *(uint8_t*)0x7fff001fef94 = t905;
    *(uint8_t*)0x7fff001fef93 = t906;
    *(uint8_t*)0x7fff001fef92 = t907;
    *(uint8_t*)0x7fff001fef91 = t908;
    *(uint64_t*)0x7fff001fef90 = v10016;

    // 0x1414d77d3: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t909;
    *(uint8_t*)0x7fff001fef9e = t910;
    *(uint8_t*)0x7fff001fef9d = t911;
    *(uint8_t*)0x7fff001fef9c = t912;
    *(uint8_t*)0x7fff001fef9b = t913;
    *(uint8_t*)0x7fff001fef9a = t914;
    *(uint8_t*)0x7fff001fef99 = t915;
    *(uint64_t*)0x7fff001fef98 = v10051;

    // 0x1414d77db: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t916;
    *(uint8_t*)0x7fff001fefae = t917;
    *(uint8_t*)0x7fff001fefad = t918;
    *(uint8_t*)0x7fff001fefac = t919;
    *(uint8_t*)0x7fff001fefab = t920;
    *(uint8_t*)0x7fff001fefaa = t921;
    *(uint8_t*)0x7fff001fefa9 = t922;
    *(uint64_t*)0x7fff001fefa8 = v10149;

    // 0x1414d77e3: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t923;
    *(uint8_t*)0x7fff001fefa6 = t924;
    *(uint8_t*)0x7fff001fefa5 = t925;
    *(uint8_t*)0x7fff001fefa4 = t926;
    *(uint8_t*)0x7fff001fefa3 = t927;
    *(uint8_t*)0x7fff001fefa2 = t928;
    *(uint8_t*)0x7fff001fefa1 = t929;
    *(uint64_t*)0x7fff001fefa0 = v10141;

    // 0x1414d784d: mov qword ptr [r12 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t930;
    *(uint8_t*)0x7fff001fefb6 = t931;
    *(uint8_t*)0x7fff001fefb5 = t932;
    *(uint8_t*)0x7fff001fefb4 = t933;
    *(uint8_t*)0x7fff001fefb3 = t934;
    *(uint8_t*)0x7fff001fefb2 = t935;
    *(uint8_t*)0x7fff001fefb1 = t936;
    *(uint64_t*)0x7fff001fefb0 = v10314;

    // 0x1414d78d7: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t937;
    *(uint8_t*)0x7fff001fefde = t938;
    *(uint8_t*)0x7fff001fefdd = t939;
    *(uint8_t*)0x7fff001fefdc = t940;
    *(uint8_t*)0x7fff001fefdb = t941;
    *(uint8_t*)0x7fff001fefda = t942;
    *(uint8_t*)0x7fff001fefd9 = t943;
    *(uint64_t*)0x7fff001fefd8 = v10457;

    // 0x1414d78fa: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10487;

    // 0x1414d7938: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v10542;

    // 0x140431786: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x17;
    *(uint64_t*)0x7fff001fee38 = 0x14043178b;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    *(bytes<0>*)<sym> = t944;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t945;

    // 0x140431793: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x17;
    *(uint64_t*)0x7fff001feff8 = 0x140431797;

    // 0x140023d2a: push r14
    *(uint8_t*)0x7fff001feff7 = t946;
    *(uint8_t*)0x7fff001feff6 = t947;
    *(uint8_t*)0x7fff001feff5 = t948;
    *(uint8_t*)0x7fff001feff4 = t949;
    *(uint8_t*)0x7fff001feff3 = t950;
    *(uint8_t*)0x7fff001feff2 = t951;
    *(uint8_t*)0x7fff001feff1 = t952;
    *(uint64_t*)0x7fff001feff0 = v10781;

    // 0x140023d2c: push rsi
    *(uint8_t*)0x7fff001fefef = t953;
    *(uint8_t*)0x7fff001fefee = t954;
    *(uint8_t*)0x7fff001fefed = t955;
    *(uint8_t*)0x7fff001fefec = t956;
    *(uint8_t*)0x7fff001fefeb = t957;
    *(uint8_t*)0x7fff001fefea = t958;
    *(uint8_t*)0x7fff001fefe9 = t959;
    *(uint64_t*)0x7fff001fefe8 = v10789;

    // 0x140023d2d: push rdi
    *(uint8_t*)0x7fff001fefe7 = t960;
    *(uint8_t*)0x7fff001fefe6 = t961;
    *(uint8_t*)0x7fff001fefe5 = t962;
    *(uint8_t*)0x7fff001fefe4 = t963;
    *(uint8_t*)0x7fff001fefe3 = t964;
    *(uint8_t*)0x7fff001fefe2 = t965;
    *(uint8_t*)0x7fff001fefe1 = t966;
    *(uint64_t*)0x7fff001fefe0 = v10822;

    // 0x140023d2e: push rbx
    *(uint8_t*)0x7fff001fefdf = t967;
    *(uint8_t*)0x7fff001fefde = t968;
    *(uint8_t*)0x7fff001fefdd = t969;
    *(uint8_t*)0x7fff001fefdc = t970;
    *(uint8_t*)0x7fff001fefdb = t971;
    *(uint8_t*)0x7fff001fefda = t972;
    *(uint8_t*)0x7fff001fefd9 = t973;
    *(uint64_t*)0x7fff001fefd8 = v10820;

    // 0x140023d6f: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001ff0c7 = t974;
    *(uint8_t*)0x7fff001ff0c6 = t975;
    *(uint8_t*)0x7fff001ff0c5 = t976;
    *(uint8_t*)0x7fff001ff0c4 = t977;
    *(uint8_t*)0x7fff001ff0c3 = t978;
    *(uint8_t*)0x7fff001ff0c2 = t979;
    *(uint8_t*)0x7fff001ff0c1 = t980;
    *(uint64_t*)0x7fff001ff0c0 = v10907;

    // 0x140023daa: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x3d;
    *(uint64_t*)0x7fff001fefa8 = 0x140023dac;

    // 0xa788e4a9b1342f16: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t981;
    *(uint8_t*)0xa788e4a9b1342f16 = t981;

    // 0xa788e4a9b1342f18: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t982;
    *(uint8_t*)0xa788e4a9b1342f16 = t982;

    // 0xa788e4a9b1342f1a: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t983;
    *(uint8_t*)0xa788e4a9b1342f16 = t983;

    // 0xa788e4a9b1342f1c: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t984;
    *(uint8_t*)0xa788e4a9b1342f16 = t984;

    // 0xa788e4a9b1342f1e: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t985;
    *(uint8_t*)0xa788e4a9b1342f16 = t985;

    // 0xa788e4a9b1342f20: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t986;
    *(uint8_t*)0xa788e4a9b1342f16 = t986;

    // 0xa788e4a9b1342f22: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t987;
    *(uint8_t*)0xa788e4a9b1342f16 = t987;

    // 0xa788e4a9b1342f24: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t988;
    *(uint8_t*)0xa788e4a9b1342f16 = t988;

    // 0xa788e4a9b1342f26: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t989;
    *(uint8_t*)0xa788e4a9b1342f16 = t989;

    // 0xa788e4a9b1342f28: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t990;
    *(uint8_t*)0xa788e4a9b1342f16 = t990;

    // 0xa788e4a9b1342f2a: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t991;
    *(uint8_t*)0xa788e4a9b1342f16 = t991;

    // 0xa788e4a9b1342f2c: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t992;
    *(uint8_t*)0xa788e4a9b1342f16 = t992;

    // 0xa788e4a9b1342f2e: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t993;
    *(uint8_t*)0xa788e4a9b1342f16 = t993;

    // 0xa788e4a9b1342f30: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t994;
    *(uint8_t*)0xa788e4a9b1342f16 = t994;

    // 0xa788e4a9b1342f32: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t995;
    *(uint8_t*)0xa788e4a9b1342f16 = t995;

    // 0xa788e4a9b1342f34: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t996;
    *(uint8_t*)0xa788e4a9b1342f16 = t996;

    // 0xa788e4a9b1342f36: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t997;
    *(uint8_t*)0xa788e4a9b1342f16 = t997;

    // 0xa788e4a9b1342f38: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t998;
    *(uint8_t*)0xa788e4a9b1342f16 = t998;

    // 0xa788e4a9b1342f3a: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t999;
    *(uint8_t*)0xa788e4a9b1342f16 = t999;

    // 0xa788e4a9b1342f3c: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t1000;
    *(uint8_t*)0xa788e4a9b1342f16 = t1000;

    // 0xa788e4a9b1342f3e: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t1001;
    *(uint8_t*)0xa788e4a9b1342f16 = t1001;

    // 0xa788e4a9b1342f40: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t1002;
    *(uint8_t*)0xa788e4a9b1342f16 = t1002;

    // 0xa788e4a9b1342f42: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t1003;
    *(uint8_t*)0xa788e4a9b1342f16 = t1003;

    // 0xa788e4a9b1342f44: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t1004;
    *(uint8_t*)0xa788e4a9b1342f16 = t1004;

    // 0xa788e4a9b1342f46: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t1005;
    *(uint8_t*)0xa788e4a9b1342f16 = t1005;

    // 0xa788e4a9b1342f48: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t1006;
    *(uint8_t*)0xa788e4a9b1342f16 = t1006;

    // 0xa788e4a9b1342f4a: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t1007;
    *(uint8_t*)0xa788e4a9b1342f16 = t1007;

    // 0xa788e4a9b1342f4c: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t1008;
    *(uint8_t*)0xa788e4a9b1342f16 = t1008;

    // 0xa788e4a9b1342f4e: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t1009;
    *(uint8_t*)0xa788e4a9b1342f16 = t1009;

    // 0xa788e4a9b1342f50: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t1010;
    *(uint8_t*)0xa788e4a9b1342f16 = t1010;

    // 0xa788e4a9b1342f52: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t1011;
    *(uint8_t*)0xa788e4a9b1342f16 = t1011;

    // 0xa788e4a9b1342f54: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t1012;
    *(uint8_t*)0xa788e4a9b1342f16 = t1012;

    // 0xa788e4a9b1342f56: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t1013;
    *(uint8_t*)0xa788e4a9b1342f16 = t1013;

    // 0xa788e4a9b1342f58: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t1014;
    *(uint8_t*)0xa788e4a9b1342f16 = t1014;

    // 0xa788e4a9b1342f5a: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t1015;
    *(uint8_t*)0xa788e4a9b1342f16 = t1015;

    // 0xa788e4a9b1342f5c: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t1016;
    *(uint8_t*)0xa788e4a9b1342f16 = t1016;

    // 0xa788e4a9b1342f5e: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t1017;
    *(uint8_t*)0xa788e4a9b1342f16 = t1017;

    // 0xa788e4a9b1342f60: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t1018;
    *(uint8_t*)0xa788e4a9b1342f16 = t1018;

    // 0xa788e4a9b1342f62: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t1019;
    *(uint8_t*)0xa788e4a9b1342f16 = t1019;

    // 0xa788e4a9b1342f64: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t1020;
    *(uint8_t*)0xa788e4a9b1342f16 = t1020;

    // 0xa788e4a9b1342f66: add byte ptr [rax], al
    *(uint8_t*)0xa788e4a9b1342f16 = t1021;
    *(uint8_t*)0xa788e4a9b1342f16 = t1021;
```
