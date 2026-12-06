# Devirtualized pseudocode — chain driver_14043966a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043966a` |
| seed | `0x57edefd75cc741ae` |
| insns_emulated | `4000` |
| expected_insns | `2656` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa04` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2445 |
| raw mem_writes | 4868 |
| stmts after lifting | 4829 |
| constant-only writes before fold | 2690 |
| constant-only writes after fold  | 2690 |
| byte-stores coalesced | 231 |
| stmts killed by DCE | 1965 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.84 |

## Final register state (meta.final_regs)

```
   rax = 0x17299c6f8ecf5a36
   rcx = 0x0
   rdx = 0x7fff001ff118
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xa06
```

## CSE common sub-expressions

```
    t1 = (v2984 * v2992)
    t2 = (v3009 + v3005)
    t3 = (v3023 + v2049)
    t4 = (v3011 + v3099)
    t5 = (v3227 >> 0x20)
    t6 = zext<?>(v3303)
    t7 = zext<?>(v3316)
    t8 = (v3392 ^ v3388)
    t9 = (v3394 * v3388)
   t10 = (v3405 >> 0x3c)
   t11 = (v3414 >> 0x20)
   t12 = (v3416 >> (zext<64>(extract<7:0>(v3407)) & 0x3f))
   t13 = (v3432 ^ v3430)
   t14 = (v3434 * v3430)
   t15 = (v3445 >> 0x3c)
   t16 = (v3454 >> 0x20)
   t17 = (v3456 >> (zext<64>(extract<7:0>(v3447)) & 0x3f))
   t18 = (v3423 ^ v3401)
   t19 = (v3470 * v3388)
   t20 = (v3463 ^ v3441)
   t21 = (v3483 * v3430)
   t22 = (v3490 ^ v3481)
   t23 = concat(0x0, ((v3560 == 0) ? 0x1 : 0x0))
   t24 = concat(0x0, ((v3560 == 1) ? 0x1 : 0x0))
   t25 = (v3586 ^ v3584)
   t26 = (v3588 * v3584)
   t27 = (v3599 >> 0x3c)
   t28 = (v3608 >> 0x20)
   t29 = (v3610 >> (zext<64>(extract<7:0>(v3601)) & 0x3f))
   t30 = (v3617 ^ v3595)
   t31 = (v3806 * v3584)
   t32 = (v3813 ^ v3536)
   t33 = concat(0x0, ((v3857 == 0) ? 0x1 : 0x0))
   t34 = concat(0x0, ((v3857 == 1) ? 0x1 : 0x0))
   t35 = (v3876 ^ v3874)
   t36 = (v3878 * v3874)
   t37 = (v3889 >> 0x3c)
   t38 = (v3898 >> 0x20)
   t39 = (v3900 >> (zext<64>(extract<7:0>(v3891)) & 0x3f))
   t40 = zext<?>(v3921)
   t41 = zext<?>(v3924)
   t42 = (v3907 ^ v3885)
   t43 = (v3939 * v3874)
   t44 = (v3946 ^ v3536)
   t45 = concat(0x0, ((v3972 == 0) ? 0x1 : 0x0))
   t46 = concat(0x0, ((v3972 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4000)
   t48 = (v3380 * v4001)
   t49 = (v4019 + v3515)
   t50 = (v4121 >> 0x30)
   t51 = zext<?>(v4141)
   t52 = zext<?>(v4150)
   t53 = zext<?>(v4163)
   t54 = (v4449 - v4451)
   t55 = (v4465 - v4451)
   t56 = (v4722 * v4761)
   t57 = (v4763 + v4753)
   t58 = (v4897 * v4761)
   t59 = (v4934 + v4926)
   t60 = (v5036 >> 0x20)
   t61 = zext<?>(v5047)
   t62 = zext<?>(v5062)
   t63 = (v5097 * v4761)
   t64 = (v5138 + v5130)
   t65 = (v5236 >> 0x30)
   t66 = zext<?>(v5247)
   t67 = (v5294 * v4761)
   t68 = (v5329 - v5304)
   t69 = (v5304 + v5319)
   t70 = (v5383 * v5302)
   t71 = (v5424 - v5420)
   t72 = (v5420 + v5319)
   t73 = (v5476 * v5302)
   t74 = (v5515 - v5511)
   t75 = (v5511 + v5319)
   t76 = (v5589 * v5302)
   t77 = (v5626 + v5618)
   t78 = (v5737 - v5351)
   t79 = (v5739 + v5730)
   t80 = (v5755 + v5747)
   t81 = (v5821 * v5302)
   t82 = (v5321 - v5829)
   t83 = (v5829 + v5801)
   t84 = (v5876 * v5833)
   t85 = (v5952 + v5944)
   t86 = (v6130 * v5833)
   t87 = (v6142 + v6138)
   t88 = (v6165 - v6138)
   t89 = (v7117 ^ v7115)
   t90 = (v7119 * v7115)
   t91 = (v7130 >> 0x3c)
   t92 = (v7139 >> 0x20)
   t93 = (v7141 >> (zext<64>(extract<7:0>(v7132)) & 0x3f))
   t94 = (v7148 ^ v7126)
   t95 = (v7159 * v7115)
   t96 = (v7166 ^ v3536)
   t97 = (v7219 + v7170)
   t98 = (v7896 ^ v7892)
   t99 = (v7898 * v7892)
  t100 = (v7909 >> 0x3c)
  t101 = (v7918 >> 0x20)
  t102 = (v7920 >> (zext<64>(extract<7:0>(v7911)) & 0x3f))
  t103 = (v7927 ^ v7905)
  t104 = (v7943 ^ v7941)
  t105 = (v7945 * v7941)
  t106 = (v7956 >> 0x3c)
  t107 = (v7965 >> 0x20)
  t108 = (v7967 >> (zext<64>(extract<7:0>(v7958)) & 0x3f))
  t109 = (v7934 * v7892)
  t110 = (v7974 ^ v7952)
  t111 = (v7985 * v7941)
  t112 = (v7981 ^ v7992)
  t113 = (v8005 ^ v8003)
  t114 = (v8007 * v8003)
  t115 = (v8018 >> 0x3c)
  t116 = (v8027 >> 0x20)
  t117 = (v8029 >> (zext<64>(extract<7:0>(v8020)) & 0x3f))
  t118 = (v8043 ^ v7996)
  t119 = (v8036 ^ v8014)
  t120 = (v8052 * v8003)
  t121 = (v8059 ^ v7992)
  t122 = (v8070 ^ v8063)
  t123 = (v8072 | v8045)
  t124 = (v8088 ^ v8086)
  t125 = (v8090 * v8086)
  t126 = (v8101 >> 0x3c)
  t127 = (v8110 >> 0x20)
  t128 = (v8112 >> (zext<64>(extract<7:0>(v8103)) & 0x3f))
  t129 = (v8119 ^ v8097)
  t130 = (v8126 * v8086)
  t131 = (v8133 ^ v7992)
  t132 = (v8144 ^ v8137)
  t133 = (v8146 | v8079)
  t134 = concat(0x0, ((v8193 == 1) ? 0x1 : 0x0))
  t135 = (v8199 ^ v8197)
  t136 = (v8201 * v8197)
  t137 = (v8212 >> 0x3c)
  t138 = (v8221 >> 0x20)
  t139 = (v8223 >> (zext<64>(extract<7:0>(v8214)) & 0x3f))
  t140 = (v8230 ^ v8208)
  t141 = (v8252 * v8197)
  t142 = (v8259 ^ v7992)
  t143 = (v8313 + v8305)
  t144 = (v8411 | v3974)
  t145 = (v8420 | v8413)
  t146 = (v8422 | v8450)
  t147 = (v8431 * v8488)
  t148 = (v8533 - v8535)
  t149 = (v8537 * v8499)
  t150 = (v8545 + v8535)
  t151 = (v8596 - v8589)
  t152 = (v8598 * v8499)
  t153 = (v8606 + v8589)
  t154 = (v8671 * v8663)
  t155 = -(v8667)
  t156 = (v8673 + v8677)
  t157 = (v8665 - v8699)
  t158 = (v8723 * v8663)
  t159 = (v8725 + v8677)
  t160 = (v8983 * v8979)
  t161 = (v8979 + v8985)
  t162 = (v8989 + 0x1)
  t163 = (v9021 >> 0x30)
  t164 = (v9023 - v8981)
  t165 = zext<?>(v9205)
  t166 = (v9357 + v3027)
  t167 = (v9755 + v8263)
  t168 = (v9793 + v9785)
  t169 = zext<?>(v10453)
  t170 = zext<?>(v10462)
  t171 = zext<?>(v10569)
  t172 = zext<?>(v10658)
  t173 = zext<?>(v11086)
  t174 = (v11295 - v11297)
  t175 = (v11313 - v11297)
  t176 = (v12953 ^ v12949)
  t177 = (v12955 * v12949)
  t178 = (v12966 >> 0x3c)
  t179 = (v12975 >> 0x20)
  t180 = (v12977 >> (zext<64>(extract<7:0>(v12968)) & 0x3f))
  t181 = (v12984 ^ v12962)
  t182 = (v13000 ^ v12998)
  t183 = (v13004 * v12998)
  t184 = (v13015 >> 0x3c)
  t185 = (v13024 >> 0x20)
  t186 = (v13026 >> (zext<64>(extract<7:0>(v13017)) & 0x3f))
  t187 = (v12991 * v12949)
  t188 = (v13033 ^ v13011)
  t189 = (v13044 * v12998)
  t190 = (v13059 ^ v13057)
  t191 = (v13061 * v13057)
  t192 = (v13072 >> 0x3c)
  t193 = (v13081 >> 0x20)
  t194 = (v13083 >> (zext<64>(extract<7:0>(v13074)) & 0x3f))
  t195 = (v13090 ^ v13068)
  t196 = (v13097 * v13057)
  t197 = (v13104 ^ v13040)
  t198 = (v13115 ^ v13108)
  t199 = (v13126 ^ v13124)
  t200 = (v13128 * v13124)
  t201 = (v13139 >> 0x3c)
  t202 = (v13148 >> 0x20)
  t203 = (v13150 >> (zext<64>(extract<7:0>(v13141)) & 0x3f))
  t204 = (v13157 ^ v13135)
  t205 = (v13164 * v13124)
  t206 = (v13171 ^ v13040)
  t207 = (v13182 ^ v13175)
  t208 = (v13055 ^ v13040)
  t209 = (v13209 + v13191)
  t210 = (v13184 | v13117)
  t211 = concat(0x0, ((v13231 == 1) ? 0x1 : 0x0))
  t212 = (v13237 ^ v13235)
  t213 = (v13239 * v13235)
  t214 = (v13250 >> 0x3c)
  t215 = (v13259 >> 0x20)
  t216 = (v13261 >> (zext<64>(extract<7:0>(v13252)) & 0x3f))
  t217 = (v13268 ^ v13246)
  t218 = (v13275 * v13235)
  t219 = (v13282 ^ v13040)
  t220 = concat(0x0, ((v13301 == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v13307)
  t222 = (v13332 ^ v13328)
  t223 = (v13334 * v13328)
  t224 = (v13345 >> 0x3c)
  t225 = (v13354 >> 0x20)
  t226 = (v13356 >> (zext<64>(extract<7:0>(v13347)) & 0x3f))
  t227 = (v13363 ^ v13341)
  t228 = (v13379 ^ v13377)
  t229 = (v13381 * v13377)
  t230 = (v13392 >> 0x3c)
  t231 = (v13401 >> 0x20)
  t232 = (v13403 >> (zext<64>(extract<7:0>(v13394)) & 0x3f))
  t233 = (v13370 * v13328)
  t234 = (v13410 ^ v13388)
  t235 = (v13421 * v13377)
  t236 = (v13428 ^ v13417)
  t237 = (v13441 ^ v13439)
  t238 = (v13443 * v13439)
  t239 = (v13454 >> 0x3c)
  t240 = (v13463 >> 0x20)
  t241 = (v13465 >> (zext<64>(extract<7:0>(v13456)) & 0x3f))
  t242 = (v13479 ^ v13432)
  t243 = (v13472 ^ v13450)
  t244 = (v13499 * v13439)
  t245 = (v13506 ^ v13417)
  t246 = (v13517 ^ v13510)
  t247 = (v13211 * v13315)
  t248 = (v13563 - v13537)
  t249 = (v13577 | v13519)
  t250 = concat(extract<63:8>(v13579), ((v13584 == 1) ? 0x1 : 0x0))
  t251 = (v13590 ^ v13588)
  t252 = (v13592 * v13588)
  t253 = (v13603 >> 0x3c)
  t254 = (v13612 >> 0x20)
  t255 = (v13614 >> (zext<64>(extract<7:0>(v13605)) & 0x3f))
  t256 = (v13621 ^ v13599)
  t257 = (v13628 * v13588)
  t258 = concat(0x0, (0x1 & ((v13584 == 1) ? 0x1 : 0x0)))
  t259 = (v13635 ^ v13417)
  t260 = (v13655 ^ v13648)
  t261 = concat(0x0, ((v13669 == 1) ? 0x1 : 0x0))
  t262 = (v13688 ^ v13686)
  t263 = (v13690 * v13686)
  t264 = (v13701 >> 0x3c)
  t265 = (v13710 >> 0x20)
  t266 = (v13712 >> (zext<64>(extract<7:0>(v13703)) & 0x3f))
  t267 = (v13719 ^ v13697)
  t268 = (v13726 * v13686)
  t269 = (v13733 ^ v13417)
  t270 = (v13573 + v13537)
  t271 = (v13763 - v13755)
  t272 = (v13773 + v13765)
  t273 = zext<?>(v13784)
  t274 = zext<?>(v13787)
  t275 = (v13775 * v13795)
  t276 = concat(extract<63:8>(v13330), 0x1)
  t277 = (v13912 + v13755)
  t278 = (v14173 - v14136)
  t279 = (v14211 - v14209)
  t280 = (v14233 - v14225)
  t281 = (v14247 ^ v14243)
  t282 = (v14249 * v14243)
  t283 = (v14260 >> 0x3c)
  t284 = (v14269 >> 0x20)
  t285 = (v14271 >> (zext<64>(extract<7:0>(v14262)) & 0x3f))
  t286 = (v14287 ^ v14285)
  t287 = (v14289 * v14285)
  t288 = (v14300 >> 0x3c)
  t289 = (v14309 >> 0x20)
  t290 = (v14311 >> (zext<64>(extract<7:0>(v14302)) & 0x3f))
  t291 = (v14278 ^ v14256)
  t292 = (v14325 * v14243)
  t293 = (v14318 ^ v14296)
  t294 = (v14336 * v14285)
  t295 = (v14343 ^ v14332)
  t296 = concat(0x62bb8a6be5c453, ((v14388 == 1) ? 0x1 : 0x0))
  t297 = (v14398 ^ v14396)
  t298 = (v14400 * v14396)
  t299 = (v14411 >> 0x3c)
  t300 = (v14420 >> 0x20)
  t301 = (v14422 >> (zext<64>(extract<7:0>(v14413)) & 0x3f))
  t302 = (v14429 ^ v14407)
  t303 = (v14436 * v14396)
  t304 = (v14443 ^ v14332)
  t305 = concat(0x0, ((v14462 == 1) ? 0x1 : 0x0))
  t306 = (v14472 ^ v14470)
  t307 = (v14474 * v14470)
  t308 = (v14485 >> 0x3c)
  t309 = (v14494 >> 0x20)
  t310 = (v14496 >> (zext<64>(extract<7:0>(v14487)) & 0x3f))
  t311 = (v14503 ^ v14481)
  t312 = (v14510 * v14470)
  t313 = (v14517 ^ v14332)
  t314 = concat(extract<63:8>(v14407), ((v14536 == 1) ? 0x1 : 0x0))
  t315 = (v14546 ^ v14544)
  t316 = (v14548 * v14544)
  t317 = (v14559 >> 0x3c)
  t318 = (v14568 >> 0x20)
  t319 = (v14570 >> (zext<64>(extract<7:0>(v14561)) & 0x3f))
  t320 = (v14577 ^ v14555)
  t321 = (v14601 * v14544)
  t322 = (v14608 ^ v14332)
  t323 = (v14630 - v14136)
  t324 = (v14664 + v14656)
  t325 = (v14136 + v10529)
  t326 = (v14706 + v14698)
  t327 = concat(0x0, (((v14462 == 1) ? 0x1 : 0x0) & ((v14388 == 1) ? 0x1 : 0x0)))
  t328 = concat(0x0, ((((v14462 == 1) ? 0x1 : 0x0) & ((v14388 == 1) ? 0x1 : 0x0)) & ((v14536 == 1) ? 0x1 : 0x0)))
  t329 = zext<?>(v14731)
  t330 = (v14766 * v14768)
  t331 = (v14776 * v14774)
  t332 = (v14782 * v14768)
  t333 = (v14803 | v13545)
  t334 = (v14795 * v14805)
  t335 = (v14770 + v14812)
  t336 = (v14778 - v14812)
  t337 = (v14789 - v14853)
  t338 = (v14837 + v14877)
  t339 = (v15015 * v14816)
  t340 = (v15023 + v14989)
  t341 = (v15044 - v15027)
  t342 = (v15054 + v15046)
  t343 = (v15068 - v15027)
  t344 = (v15088 + v15086)
  t345 = (v15106 + v15098)
  t346 = (v15179 | v13481)
  t347 = (v15190 * v14877)
  t348 = (v15181 | v13519)
  t349 = concat(extract<63:8>(v15196), ((v15201 == 0) ? 0x1 : 0x0))
  t350 = zext<?>(v15213)
  t351 = (v15216 * v14877)
  t352 = (v15229 * v15227)
  t353 = (v15231 + v15192)
  t354 = (v15223 * v15188)
  t355 = (v15259 * v15251)
  t356 = (v14877 * v15227)
  t357 = (v15261 + v15243)
  t358 = (v15265 + v15243)
  t359 = (v15339 * v11775)
  t360 = (v15346 + v11897)
  t361 = concat(0x6b1c79fe11b8c1, ((v14462 == 1) ? 0x1 : 0x0))
  t362 = concat(0x6b1c79fe11b8c1, (((v14462 == 1) ? 0x1 : 0x0) & ((v14536 == 1) ? 0x1 : 0x0)))
  t363 = concat(0x6b1c79fe11b8c1, ((((v14462 == 1) ? 0x1 : 0x0) & ((v14536 == 1) ? 0x1 : 0x0)) & ((v14388 == 1) ? 0x1 : 0x0)))
  t364 = zext<?>(v15423)
  t365 = zext<?>(v15438)
  t366 = (v15504 | v15511)
  t367 = (v15520 * v15391)
  t368 = extract<127:64>((zext<?>(v15520) * 0x47ba7d9652dc6f08))
  t369 = (v15531 + v15360)
  t370 = ((v15536 + v15377) + zext<?>(v15546))
  t371 = (v15560 + v15544)
  t372 = ((v15581 + v15552) + zext<?>(v15564))
  t373 = -(v15602)
  t374 = (v15606 * v15330)
  t375 = (v15037 - v15602)
  t376 = (v15618 - v15614)
  t377 = (v15636 + v15626)
  t378 = (v15602 + v15652)
  t379 = -(v15652)
  t380 = (v15772 * v15511)
  t381 = (v15764 - v15774)
  t382 = (v15778 + v12815)
  t383 = (v15737 + v15774)
  t384 = (v15756 - v15774)
  t385 = (v16333 * v14805)
  t386 = (v16314 + v16345)
  t387 = (v16365 - v16357)
  t388 = (v16349 + v16367)
  t389 = (v16383 - v16345)
  t390 = (v16425 + v16417)
  t391 = (v16458 + v13737)
  t392 = (v16466 * v16474)
  t393 = (v16456 - v16476)
  t394 = (v16498 + v16490)
  t395 = (v16490 + v14612)
  t396 = (v16530 + v16522)
  t397 = (v16548 + v16540)
  t398 = (v16482 + v13191)
  t399 = (v16602 * v16604)
  t400 = (v16610 * v16604)
  t401 = (v16616 + v16612)
  t402 = (v16612 - v16626)
  t403 = (v16630 + v16638)
  t404 = (v16640 * v16474)
  t405 = (v16630 - v16642)
  t406 = (v16654 + v16646)
  t407 = (v16638 + v16668)
  t408 = (v16696 + v16688)
  t409 = (v16718 + v16710)
  t410 = (v16606 + v10845)
  t411 = (v16732 + v16626)
  t412 = (v16740 + v16642)
  t413 = (v16780 + v16090)
  t414 = (v16796 + v16788)
  t415 = zext<?>(v16862)
  t416 = extract<63:56>(v2048)
  t417 = extract<55:48>(v2048)
  t418 = extract<47:40>(v2048)
  t419 = extract<39:32>(v2048)
  t420 = extract<31:24>(v2048)
  t421 = extract<23:16>(v2048)
  t422 = extract<15:8>(v2048)
  t423 = extract<63:56>(v2050)
  t424 = extract<55:48>(v2050)
  t425 = extract<47:40>(v2050)
  t426 = extract<39:32>(v2050)
  t427 = extract<31:24>(v2050)
  t428 = extract<23:16>(v2050)
  t429 = extract<15:8>(v2050)
  t430 = extract<63:56>(v2054)
  t431 = extract<55:48>(v2054)
  t432 = extract<47:40>(v2054)
  t433 = extract<39:32>(v2054)
  t434 = extract<31:24>(v2054)
  t435 = extract<23:16>(v2054)
  t436 = extract<15:8>(v2054)
  t437 = extract<63:56>(v2058)
  t438 = extract<55:48>(v2058)
  t439 = extract<47:40>(v2058)
  t440 = extract<39:32>(v2058)
  t441 = extract<31:24>(v2058)
  t442 = extract<23:16>(v2058)
  t443 = extract<15:8>(v2058)
  t444 = extract<63:56>(v2056)
  t445 = extract<55:48>(v2056)
  t446 = extract<47:40>(v2056)
  t447 = extract<39:32>(v2056)
  t448 = extract<31:24>(v2056)
  t449 = extract<23:16>(v2056)
  t450 = extract<15:8>(v2056)
  t451 = extract<63:56>(v2051)
  t452 = extract<55:48>(v2051)
  t453 = extract<47:40>(v2051)
  t454 = extract<39:32>(v2051)
  t455 = extract<31:24>(v2051)
  t456 = extract<23:16>(v2051)
  t457 = extract<15:8>(v2051)
  t458 = extract<63:56>(v2053)
  t459 = extract<55:48>(v2053)
  t460 = extract<47:40>(v2053)
  t461 = extract<39:32>(v2053)
  t462 = extract<31:24>(v2053)
  t463 = extract<23:16>(v2053)
  t464 = extract<15:8>(v2053)
  t465 = extract<63:56>(v2055)
  t466 = extract<55:48>(v2055)
  t467 = extract<47:40>(v2055)
  t468 = extract<39:32>(v2055)
  t469 = extract<31:24>(v2055)
  t470 = extract<23:16>(v2055)
  t471 = extract<15:8>(v2055)
  t472 = extract<63:56>(v2057)
  t473 = extract<55:48>(v2057)
  t474 = extract<47:40>(v2057)
  t475 = extract<39:32>(v2057)
  t476 = extract<31:24>(v2057)
  t477 = extract<23:16>(v2057)
  t478 = extract<15:8>(v2057)
  t479 = extract<63:56>(v2403)
  t480 = extract<55:48>(v2403)
  t481 = extract<47:40>(v2403)
  t482 = extract<39:32>(v2403)
  t483 = extract<31:24>(v2403)
  t484 = extract<23:16>(v2403)
  t485 = extract<15:8>(v2403)
  t486 = extract<63:56>(v2059)
  t487 = extract<55:48>(v2059)
  t488 = extract<47:40>(v2059)
  t489 = extract<39:32>(v2059)
  t490 = extract<31:24>(v2059)
  t491 = extract<23:16>(v2059)
  t492 = extract<15:8>(v2059)
  t493 = extract<63:56>(v2049)
  t494 = extract<55:48>(v2049)
  t495 = extract<47:40>(v2049)
  t496 = extract<39:32>(v2049)
  t497 = extract<31:24>(v2049)
  t498 = extract<23:16>(v2049)
  t499 = extract<15:8>(v2049)
  t500 = extract<63:56>(v2992)
  t501 = extract<55:48>(v2992)
  t502 = extract<47:40>(v2992)
  t503 = extract<39:32>(v2992)
  t504 = extract<31:24>(v2992)
  t505 = extract<23:16>(v2992)
  t506 = extract<15:8>(v2992)
  t507 = extract<63:56>(v3027)
  t508 = extract<55:48>(v3027)
  t509 = extract<47:40>(v3027)
  t510 = extract<39:32>(v3027)
  t511 = extract<31:24>(v3027)
  t512 = extract<23:16>(v3027)
  t513 = extract<15:8>(v3027)
  t514 = extract<63:56>(v3227)
  t515 = extract<55:48>(v3227)
  t516 = extract<47:40>(v3227)
  t517 = extract<39:32>(v3227)
  t518 = extract<31:24>(v3227)
  t519 = extract<23:16>(v3227)
  t520 = extract<15:8>(v3227)
  t521 = (0x61 - extract<31:0>(v3240))
  t522 = extract<31:0>(v3240)
  t523 = (v3529 - v3538)
  t524 = ((v3560 == 1) ? 0x1 : 0x0)
  t525 = extract<31:0>(v3575)
  t526 = extract<63:56>(v3639)
  t527 = extract<55:48>(v3639)
  t528 = extract<47:40>(v3639)
  t529 = extract<39:32>(v3639)
  t530 = extract<31:24>(v3639)
  t531 = extract<23:16>(v3639)
  t532 = extract<15:8>(v3639)
  t533 = extract<63:56>(v3652)
  t534 = extract<55:48>(v3652)
  t535 = extract<47:40>(v3652)
  t536 = extract<39:32>(v3652)
  t537 = extract<31:24>(v3652)
  t538 = extract<23:16>(v3652)
  t539 = extract<15:8>(v3652)
  t540 = extract<63:56>(v3678)
  t541 = extract<55:48>(v3678)
  t542 = extract<47:40>(v3678)
  t543 = extract<39:32>(v3678)
  t544 = extract<31:24>(v3678)
  t545 = extract<23:16>(v3678)
  t546 = extract<15:8>(v3678)
  t547 = extract<63:56>(v3691)
  t548 = extract<55:48>(v3691)
  t549 = extract<47:40>(v3691)
  t550 = extract<39:32>(v3691)
  t551 = extract<31:24>(v3691)
  t552 = extract<23:16>(v3691)
  t553 = extract<15:8>(v3691)
  t554 = extract<63:56>(v3717)
  t555 = extract<55:48>(v3717)
  t556 = extract<47:40>(v3717)
  t557 = extract<39:32>(v3717)
  t558 = extract<31:24>(v3717)
  t559 = extract<23:16>(v3717)
  t560 = extract<15:8>(v3717)
  t561 = extract<63:56>(v3743)
  t562 = extract<55:48>(v3743)
  t563 = extract<47:40>(v3743)
  t564 = extract<39:32>(v3743)
  t565 = extract<31:24>(v3743)
  t566 = extract<23:16>(v3743)
  t567 = extract<15:8>(v3743)
  t568 = extract<63:56>(v3756)
  t569 = extract<55:48>(v3756)
  t570 = extract<47:40>(v3756)
  t571 = extract<39:32>(v3756)
  t572 = extract<31:24>(v3756)
  t573 = extract<23:16>(v3756)
  t574 = extract<15:8>(v3756)
  t575 = extract<31:24>(v3797)
  t576 = extract<23:16>(v3797)
  t577 = extract<15:8>(v3797)
  t578 = extract<7:0>(v3797)
  t579 = extract<31:0>(v3797)
  t580 = extract<63:56>(v3536)
  t581 = extract<55:48>(v3536)
  t582 = extract<47:40>(v3536)
  t583 = extract<39:32>(v3536)
  t584 = extract<31:24>(v3536)
  t585 = extract<23:16>(v3536)
  t586 = extract<15:8>(v3536)
  t587 = (v3828 - v3835)
  t588 = extract<15:8>(v3240)
  t589 = extract<7:0>(v3240)
  t590 = extract<15:0>(v3240)
  t591 = (v3921 & extract<31:0>(v3872))
  t592 = extract<31:24>(v3924)
  t593 = extract<23:16>(v3924)
  t594 = extract<15:8>(v3924)
  t595 = extract<7:0>(v3924)
  t596 = (v3950 - v3957)
  t597 = extract<31:0>(v3989)
  t598 = (v3924 & extract<31:0>(v3989))
  t599 = extract<63:56>(v4001)
  t600 = extract<55:48>(v4001)
  t601 = extract<47:40>(v4001)
  t602 = extract<39:32>(v4001)
  t603 = extract<31:24>(v4000)
  t604 = extract<23:16>(v4000)
  t605 = extract<15:8>(v4000)
  t606 = (0x641f6148 - extract<31:0>(v4123))
  t607 = (v4141 + 0xffffaf48)
  t608 = extract<31:0>(v4123)
  t609 = extract<15:8>(v4123)
  t610 = extract<7:0>(v4123)
  t611 = extract<15:0>(v4123)
  t612 = extract<31:24>(v4869)
  t613 = extract<23:16>(v4869)
  t614 = extract<15:8>(v4869)
  t615 = extract<7:0>(v4869)
  t616 = extract<31:0>(v4869)
  t617 = (extract<31:0>(v5038) - extract<31:0>(v5045))
  t618 = extract<31:0>(v5045)
  t619 = extract<15:8>(v5045)
  t620 = extract<7:0>(v5045)
  t621 = extract<15:0>(v5045)
  t622 = (extract<31:0>(v5238) - 0x400)
  t623 = extract<63:56>(v5351)
  t624 = extract<55:48>(v5351)
  t625 = extract<47:40>(v5351)
  t626 = extract<39:32>(v5351)
  t627 = extract<31:24>(v5351)
  t628 = extract<23:16>(v5351)
  t629 = extract<15:8>(v5351)
  t630 = extract<63:56>(v5769)
  t631 = extract<55:48>(v5769)
  t632 = extract<47:40>(v5769)
  t633 = extract<39:32>(v5769)
  t634 = extract<31:24>(v5769)
  t635 = extract<23:16>(v5769)
  t636 = extract<15:8>(v5769)
  t637 = extract<63:56>(v6146)
  t638 = extract<55:48>(v6146)
  t639 = extract<47:40>(v6146)
  t640 = extract<39:32>(v6146)
  t641 = extract<31:24>(v6146)
  t642 = extract<23:16>(v6146)
  t643 = extract<15:8>(v6146)
  t644 = extract<63:56>(v6175)
  t645 = extract<55:48>(v6175)
  t646 = extract<47:40>(v6175)
  t647 = extract<39:32>(v6175)
  t648 = extract<31:24>(v6175)
  t649 = extract<23:16>(v6175)
  t650 = extract<15:8>(v6175)
  t651 = extract<63:56>(v8263)
  t652 = extract<55:48>(v8263)
  t653 = extract<47:40>(v8263)
  t654 = extract<39:32>(v8263)
  t655 = extract<31:24>(v8263)
  t656 = extract<23:16>(v8263)
  t657 = extract<15:8>(v8263)
  t658 = extract<63:56>(v8501)
  t659 = extract<55:48>(v8501)
  t660 = extract<47:40>(v8501)
  t661 = extract<39:32>(v8501)
  t662 = extract<31:24>(v8501)
  t663 = extract<23:16>(v8501)
  t664 = extract<15:8>(v8501)
  t665 = extract<63:56>(v8549)
  t666 = extract<55:48>(v8549)
  t667 = extract<47:40>(v8549)
  t668 = extract<39:32>(v8549)
  t669 = extract<31:24>(v8549)
  t670 = extract<23:16>(v8549)
  t671 = extract<15:8>(v8549)
  t672 = extract<63:56>(v8610)
  t673 = extract<55:48>(v8610)
  t674 = extract<47:40>(v8610)
  t675 = extract<39:32>(v8610)
  t676 = extract<31:24>(v8610)
  t677 = extract<23:16>(v8610)
  t678 = extract<15:8>(v8610)
  t679 = extract<63:56>(v8819)
  t680 = extract<55:48>(v8819)
  t681 = extract<47:40>(v8819)
  t682 = extract<39:32>(v8819)
  t683 = extract<31:24>(v8819)
  t684 = extract<23:16>(v8819)
  t685 = extract<15:8>(v8819)
  t686 = extract<63:56>(v9084)
  t687 = extract<55:48>(v9084)
  t688 = extract<47:40>(v9084)
  t689 = extract<39:32>(v9084)
  t690 = extract<31:24>(v9084)
  t691 = extract<23:16>(v9084)
  t692 = extract<15:8>(v9084)
  t693 = extract<63:56>(v10030)
  t694 = extract<55:48>(v10030)
  t695 = extract<47:40>(v10030)
  t696 = extract<39:32>(v10030)
  t697 = extract<31:24>(v10030)
  t698 = extract<23:16>(v10030)
  t699 = extract<15:8>(v10030)
  t700 = extract<63:56>(v10440)
  t701 = extract<55:48>(v10440)
  t702 = extract<47:40>(v10440)
  t703 = extract<39:32>(v10440)
  t704 = extract<31:24>(v10440)
  t705 = extract<23:16>(v10440)
  t706 = extract<15:8>(v10440)
  t707 = (extract<31:0>(v10440) - 0x43043026)
  t708 = (v10453 + 0x43043025)
  t709 = extract<63:56>(v10542)
  t710 = extract<55:48>(v10542)
  t711 = extract<47:40>(v10542)
  t712 = extract<39:32>(v10542)
  t713 = extract<31:24>(v10542)
  t714 = extract<23:16>(v10542)
  t715 = extract<15:8>(v10542)
  t716 = extract<63:56>(v10555)
  t717 = extract<55:48>(v10555)
  t718 = extract<47:40>(v10555)
  t719 = extract<39:32>(v10555)
  t720 = extract<31:24>(v10555)
  t721 = extract<23:16>(v10555)
  t722 = extract<15:8>(v10555)
  t723 = extract<15:0>(v8610)
  t724 = zext<?>(v10568)
  t725 = extract<63:56>(v10577)
  t726 = extract<55:48>(v10577)
  t727 = extract<47:40>(v10577)
  t728 = extract<39:32>(v10577)
  t729 = extract<31:24>(v10577)
  t730 = extract<23:16>(v10577)
  t731 = extract<15:8>(v10577)
  t732 = extract<63:56>(v10590)
  t733 = extract<55:48>(v10590)
  t734 = extract<47:40>(v10590)
  t735 = extract<39:32>(v10590)
  t736 = extract<31:24>(v10590)
  t737 = extract<23:16>(v10590)
  t738 = extract<15:8>(v10590)
  t739 = extract<63:56>(v10631)
  t740 = extract<55:48>(v10631)
  t741 = extract<47:40>(v10631)
  t742 = extract<39:32>(v10631)
  t743 = extract<31:24>(v10631)
  t744 = extract<23:16>(v10631)
  t745 = extract<15:8>(v10631)
  t746 = extract<63:56>(v10644)
  t747 = extract<55:48>(v10644)
  t748 = extract<47:40>(v10644)
  t749 = extract<39:32>(v10644)
  t750 = extract<31:24>(v10644)
  t751 = extract<23:16>(v10644)
  t752 = extract<15:8>(v10644)
  t753 = extract<15:0>(v9084)
  t754 = zext<?>(v10657)
  t755 = extract<63:56>(v10672)
  t756 = extract<55:48>(v10672)
  t757 = extract<47:40>(v10672)
  t758 = extract<39:32>(v10672)
  t759 = extract<31:24>(v10672)
  t760 = extract<23:16>(v10672)
  t761 = extract<15:8>(v10672)
  t762 = extract<63:56>(v11167)
  t763 = extract<55:48>(v11167)
  t764 = extract<47:40>(v11167)
  t765 = extract<39:32>(v11167)
  t766 = extract<31:24>(v11167)
  t767 = extract<23:16>(v11167)
  t768 = extract<15:8>(v11167)
  t769 = extract<63:56>(v13191)
  t770 = extract<55:48>(v13191)
  t771 = extract<47:40>(v13191)
  t772 = extract<39:32>(v13191)
  t773 = extract<31:24>(v13191)
  t774 = extract<23:16>(v13191)
  t775 = extract<15:8>(v13191)
  t776 = (v13286 - v13293)
  t777 = (extract<31:0>(v13305) & extract<31:0>(v13233))
  t778 = extract<63:56>(v13308)
  t779 = extract<55:48>(v13308)
  t780 = extract<47:40>(v13308)
  t781 = extract<39:32>(v13308)
  t782 = extract<31:24>(v13307)
  t783 = extract<23:16>(v13307)
  t784 = extract<15:8>(v13307)
  t785 = extract<63:56>(v13481)
  t786 = extract<55:48>(v13481)
  t787 = extract<47:40>(v13481)
  t788 = extract<39:32>(v13481)
  t789 = extract<31:24>(v13481)
  t790 = extract<23:16>(v13481)
  t791 = extract<15:8>(v13481)
  t792 = extract<63:56>(v13519)
  t793 = extract<55:48>(v13519)
  t794 = extract<47:40>(v13519)
  t795 = extract<39:32>(v13519)
  t796 = extract<31:24>(v13519)
  t797 = extract<23:16>(v13519)
  t798 = extract<15:8>(v13519)
  t799 = extract<63:56>(v13664)
  t800 = extract<55:48>(v13664)
  t801 = extract<47:40>(v13664)
  t802 = extract<39:32>(v13664)
  t803 = extract<31:24>(v13664)
  t804 = extract<23:16>(v13664)
  t805 = extract<15:8>(v13664)
  t806 = extract<63:56>(v13737)
  t807 = extract<55:48>(v13737)
  t808 = extract<47:40>(v13737)
  t809 = extract<39:32>(v13737)
  t810 = extract<31:24>(v13737)
  t811 = extract<23:16>(v13737)
  t812 = extract<15:8>(v13737)
  t813 = (0x1 & ((v13584 == 1) ? 0x1 : 0x0))
  t814 = zext<?>(v13783)
  t815 = (extract<31:0>(v13684) & v13784)
  t816 = extract<63:56>(v13788)
  t817 = extract<55:48>(v13788)
  t818 = extract<47:40>(v13788)
  t819 = extract<39:32>(v13788)
  t820 = extract<31:24>(v13787)
  t821 = extract<23:16>(v13787)
  t822 = extract<15:8>(v13787)
  t823 = (v14373 - v14380)
  t824 = ((v14388 == 1) ? 0x1 : 0x0)
  t825 = (v14447 - v14454)
  t826 = ((v14462 == 1) ? 0x1 : 0x0)
  t827 = (v14521 - v14528)
  t828 = ((v14536 == 1) ? 0x1 : 0x0)
  t829 = extract<63:56>(v14612)
  t830 = extract<55:48>(v14612)
  t831 = extract<47:40>(v14612)
  t832 = extract<39:32>(v14612)
  t833 = extract<31:24>(v14612)
  t834 = extract<23:16>(v14612)
  t835 = extract<15:8>(v14612)
  t836 = ((((v14462 == 1) ? 0x1 : 0x0) & ((v14388 == 1) ? 0x1 : 0x0)) & ((v14536 == 1) ? 0x1 : 0x0))
  t837 = zext<?>(v14730)
  t838 = extract<63:56>(v14747)
  t839 = extract<55:48>(v14747)
  t840 = extract<47:40>(v14747)
  t841 = extract<39:32>(v14747)
  t842 = extract<31:24>(v14747)
  t843 = extract<23:16>(v14747)
  t844 = extract<15:8>(v14747)
  t845 = extract<63:56>(v14805)
  t846 = extract<55:48>(v14805)
  t847 = extract<47:40>(v14805)
  t848 = extract<39:32>(v14805)
  t849 = extract<31:24>(v14805)
  t850 = extract<23:16>(v14805)
  t851 = extract<15:8>(v14805)
  t852 = extract<63:56>(v14966)
  t853 = extract<55:48>(v14966)
  t854 = extract<47:40>(v14966)
  t855 = extract<39:32>(v14966)
  t856 = extract<31:24>(v14966)
  t857 = extract<23:16>(v14966)
  t858 = extract<15:8>(v14966)
  t859 = extract<63:56>(v15160)
  t860 = extract<55:48>(v15160)
  t861 = extract<47:40>(v15160)
  t862 = extract<39:32>(v15160)
  t863 = extract<31:24>(v15160)
  t864 = extract<23:16>(v15160)
  t865 = extract<15:8>(v15160)
  t866 = ((v15201 == 0) ? 0x1 : 0x0)
  t867 = zext<?>(v15212)
  t868 = extract<63:56>(v15311)
  t869 = extract<55:48>(v15311)
  t870 = extract<47:40>(v15311)
  t871 = extract<39:32>(v15311)
  t872 = extract<31:24>(v15311)
  t873 = extract<23:16>(v15311)
  t874 = extract<15:8>(v15311)
  t875 = extract<31:0>(v15416)
  t876 = ((((v14462 == 1) ? 0x1 : 0x0) & ((v14536 == 1) ? 0x1 : 0x0)) & ((v14388 == 1) ? 0x1 : 0x0))
  t877 = zext<?>(v15437)
  t878 = extract<63:56>(v15562)
  t879 = extract<55:48>(v15562)
  t880 = extract<47:40>(v15562)
  t881 = extract<39:32>(v15562)
  t882 = extract<31:24>(v15562)
  t883 = extract<23:16>(v15562)
  t884 = extract<15:8>(v15562)
  t885 = extract<63:56>(v15583)
  t886 = extract<55:48>(v15583)
  t887 = extract<47:40>(v15583)
  t888 = extract<39:32>(v15583)
  t889 = extract<31:24>(v15583)
  t890 = extract<23:16>(v15583)
  t891 = extract<15:8>(v15583)
  t892 = extract<63:56>(v16090)
  t893 = extract<55:48>(v16090)
  t894 = extract<47:40>(v16090)
  t895 = extract<39:32>(v16090)
  t896 = extract<31:24>(v16090)
  t897 = extract<23:16>(v16090)
  t898 = extract<15:8>(v16090)
  t899 = extract<63:56>(v16103)
  t900 = extract<55:48>(v16103)
  t901 = extract<47:40>(v16103)
  t902 = extract<39:32>(v16103)
  t903 = extract<31:24>(v16103)
  t904 = extract<23:16>(v16103)
  t905 = extract<15:8>(v16103)
  t906 = extract<63:56>(v16116)
  t907 = extract<55:48>(v16116)
  t908 = extract<47:40>(v16116)
  t909 = extract<39:32>(v16116)
  t910 = extract<31:24>(v16116)
  t911 = extract<23:16>(v16116)
  t912 = extract<15:8>(v16116)
  t913 = extract<63:56>(v16129)
  t914 = extract<55:48>(v16129)
  t915 = extract<47:40>(v16129)
  t916 = extract<39:32>(v16129)
  t917 = extract<31:24>(v16129)
  t918 = extract<23:16>(v16129)
  t919 = extract<15:8>(v16129)
  t920 = extract<63:56>(v15350)
  t921 = extract<55:48>(v15350)
  t922 = extract<47:40>(v15350)
  t923 = extract<39:32>(v15350)
  t924 = extract<31:24>(v15350)
  t925 = extract<23:16>(v15350)
  t926 = extract<15:8>(v15350)
  t927 = extract<63:56>(v16153)
  t928 = extract<55:48>(v16153)
  t929 = extract<47:40>(v16153)
  t930 = extract<39:32>(v16153)
  t931 = extract<31:24>(v16153)
  t932 = extract<23:16>(v16153)
  t933 = extract<15:8>(v16153)
  t934 = extract<63:56>(v16166)
  t935 = extract<55:48>(v16166)
  t936 = extract<47:40>(v16166)
  t937 = extract<39:32>(v16166)
  t938 = extract<31:24>(v16166)
  t939 = extract<23:16>(v16166)
  t940 = extract<15:8>(v16166)
  t941 = extract<63:56>(v15682)
  t942 = extract<55:48>(v15682)
  t943 = extract<47:40>(v15682)
  t944 = extract<39:32>(v15682)
  t945 = extract<31:24>(v15682)
  t946 = extract<23:16>(v15682)
  t947 = extract<15:8>(v15682)
  t948 = extract<63:56>(v15834)
  t949 = extract<55:48>(v15834)
  t950 = extract<47:40>(v15834)
  t951 = extract<39:32>(v15834)
  t952 = extract<31:24>(v15834)
  t953 = extract<23:16>(v15834)
  t954 = extract<15:8>(v15834)
  t955 = extract<63:56>(v15885)
  t956 = extract<55:48>(v15885)
  t957 = extract<47:40>(v15885)
  t958 = extract<39:32>(v15885)
  t959 = extract<31:24>(v15885)
  t960 = extract<23:16>(v15885)
  t961 = extract<15:8>(v15885)
  t962 = extract<63:56>(v16435)
  t963 = extract<55:48>(v16435)
  t964 = extract<47:40>(v16435)
  t965 = extract<39:32>(v16435)
  t966 = extract<31:24>(v16435)
  t967 = extract<23:16>(v16435)
  t968 = extract<15:8>(v16435)
  t969 = extract<63:56>(v16564)
  t970 = extract<55:48>(v16564)
  t971 = extract<47:40>(v16564)
  t972 = extract<39:32>(v16564)
  t973 = extract<31:24>(v16564)
  t974 = extract<23:16>(v16564)
  t975 = extract<15:8>(v16564)
  t976 = extract<63:56>(v16583)
  t977 = extract<55:48>(v16583)
  t978 = extract<47:40>(v16583)
  t979 = extract<39:32>(v16583)
  t980 = extract<31:24>(v16583)
  t981 = extract<23:16>(v16583)
  t982 = extract<15:8>(v16583)
  t983 = concat(v16156, v16157, v16158, v16159, v16160, v16161, v16162, v16163, v16169, v16170, v16171, v16172, v16173, v16174, v16175, v16176)
  t984 = extract<7:0>(v16867)
  t985 = (0x2 * extract<7:0>(v16867))
  t986 = (0x3 * extract<7:0>(v16867))
  t987 = (0x4 * extract<7:0>(v16867))
  t988 = (0x5 * extract<7:0>(v16867))
  t989 = (0x6 * extract<7:0>(v16867))
  t990 = (0x7 * extract<7:0>(v16867))
  t991 = (0x8 * extract<7:0>(v16867))
  t992 = (0x9 * extract<7:0>(v16867))
  t993 = (0xa * extract<7:0>(v16867))
  t994 = (0xb * extract<7:0>(v16867))
  t995 = (0xc * extract<7:0>(v16867))
  t996 = (0xd * extract<7:0>(v16867))
  t997 = (0xe * extract<7:0>(v16867))
  t998 = (0xf * extract<7:0>(v16867))
  t999 = (0x10 * extract<7:0>(v16867))
  t1000 = (0x11 * extract<7:0>(v16867))
  t1001 = (0x12 * extract<7:0>(v16867))
  t1002 = (0x13 * extract<7:0>(v16867))
  t1003 = (0x14 * extract<7:0>(v16867))
  t1004 = (0x15 * extract<7:0>(v16867))
  t1005 = (0x16 * extract<7:0>(v16867))
  t1006 = (0x17 * extract<7:0>(v16867))
  t1007 = (0x18 * extract<7:0>(v16867))
  t1008 = (0x19 * extract<7:0>(v16867))
  t1009 = (0x1a * extract<7:0>(v16867))
  t1010 = (0x1b * extract<7:0>(v16867))
  t1011 = (0x1c * extract<7:0>(v16867))
  t1012 = (0x1d * extract<7:0>(v16867))
  t1013 = (0x1e * extract<7:0>(v16867))
  t1014 = (0x1f * extract<7:0>(v16867))
  t1015 = (0x20 * extract<7:0>(v16867))
  t1016 = (0x21 * extract<7:0>(v16867))
  t1017 = (0x22 * extract<7:0>(v16867))
  t1018 = (0x23 * extract<7:0>(v16867))
  t1019 = (0x24 * extract<7:0>(v16867))
  t1020 = (0x25 * extract<7:0>(v16867))
  t1021 = (0x26 * extract<7:0>(v16867))
  t1022 = (0x27 * extract<7:0>(v16867))
  t1023 = (0x28 * extract<7:0>(v16867))
  t1024 = (0x29 * extract<7:0>(v16867))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140ff27de: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141246dd3: mov rbp, rsp
    rbp = v2770;

    // 0x141246ddd: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x141246de5: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x141246ded: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141246e23: mov r15, rsi
    r15 = v2818;

    // 0x141246e6c: sub rax, rcx
    rax = v2914;

    // 0x141246e72: add r10, rcx
    r10 = v2941;

    // 0x141246e79: mov rdi, rsi
    rdi = v2902;

    // 0x141246e7c: add r10, rax
    r10 = v2949;

    // 0x141246e89: mov r9, r14
    r9 = v2796;

    // 0x141246e9c: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141246ea8: imul rcx, rax
    rcx = t1;

    // 0x141246eb6: add rax, rcx
    rax = t2;

    // 0x141246ec3: mov rdx, r11
    rdx = v2792;

    // 0x141246eca: add rdx, qword ptr [r12 + 0x170]
    rdx = t3;

    // 0x141246f0c: add r14, rdx
    r14 = v3048;

    // 0x141246f12: add rax, rsi
    rax = t4;

    // 0x141246f19: mov r15, rdi
    r15 = v2961;

    // 0x141246f3a: sub rcx, rdx
    rcx = v3162;

    // 0x141246f3d: sub rcx, rax
    rcx = v3170;

    // 0x141246f40: mov rsi, r11
    rsi = v2792;

    // 0x141246f4a: add r14, rax
    r14 = v3199;

    // 0x141246f51: add r14, rcx
    r14 = v3207;

    // 0x141246f54: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141246f63: shr rax, 0x20
    rax = t5;

    // 0x141246f92: sub r12d, eax
    r12 = t6;

    // 0x141246f99: add r12d, eax
    r12 = t7;

    // 0x141246fa9: mov r11, r9
    r11 = v2973;

    // 0x141246fb0: mov rcx, rsi
    rcx = v3186;

    // 0x141246fdb: mov r9, qword ptr [rbp - 0x80]
    r9 = v2992;

    // 0x141246fdf: mov rdx, r9
    rdx = v3390;

    // 0x141246fe2: xor rdx, rax
    rdx = t8;

    // 0x141246fe5: imul rdx, rax
    rdx = t9;

    // 0x141246fe9: mov rcx, rdx
    rcx = v3401;

    // 0x141246fec: shr rcx, 0x3c
    rcx = t10;

    // 0x141246ff0: mov rdi, rdx
    rdi = v3401;

    // 0x141246ff3: shr rdi, 0x20
    rdi = t11;

    // 0x141246ff7: shr rdi, cl
    rdi = t12;

    // 0x141247004: mov r13, r9
    r13 = v3390;

    // 0x141247007: xor r13, rsi
    r13 = t13;

    // 0x14124700a: imul r13, rsi
    r13 = t14;

    // 0x14124700e: mov rcx, r13
    rcx = v3441;

    // 0x141247011: shr rcx, 0x3c
    rcx = t15;

    // 0x141247015: mov r8, r13
    r8 = v3441;

    // 0x141247018: shr r8, 0x20
    r8 = t16;

    // 0x14124701c: shr r8, cl
    r8 = t17;

    // 0x14124701f: xor rdi, rdx
    rdi = t18;

    // 0x141247022: imul rdi, rax
    rdi = t19;

    // 0x141247026: mov rax, rdi
    rax = v3477;

    // 0x141247029: xor r8, r13
    r8 = t20;

    // 0x14124702c: imul r8, rsi
    r8 = t21;

    // 0x14124703d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2818;

    // 0x141247051: mov rdi, rsi
    rdi = v3515;

    // 0x141247058: xor r8, rax
    r8 = t22;

    // 0x14124705b: mov r11, rax
    r11 = v3481;

    // 0x14124706f: setne dl
    rdx = t23;

    // 0x141247079: sete cl
    rcx = t24;

    // 0x141247089: mov rdx, r9
    rdx = v3390;

    // 0x14124708c: xor rdx, r8
    rdx = t25;

    // 0x14124708f: imul rdx, r8
    rdx = t26;

    // 0x141247093: mov rcx, rdx
    rcx = v3595;

    // 0x141247096: shr rcx, 0x3c
    rcx = t27;

    // 0x14124709a: mov rax, rdx
    rax = v3595;

    // 0x14124709d: shr rax, 0x20
    rax = t28;

    // 0x1412470a1: shr rax, cl
    rax = t29;

    // 0x1412470a4: mov rbx, qword ptr [rbp - 0x100]
    rbx = v2673;

    // 0x1412470ab: mov rcx, qword ptr [rbx]
    rcx = v2710;

    // 0x1412470b5: mov rcx, qword ptr [rbx + 8]
    rcx = v2048;

    // 0x1412470c0: mov rcx, qword ptr [rbx + 0x30]
    rcx = v2050;

    // 0x1412470d3: mov rcx, qword ptr [rbx + 0x50]
    rcx = v2054;

    // 0x1412470db: mov rcx, qword ptr [rbx + 0x88]
    rcx = v2058;

    // 0x1412470e9: mov rcx, qword ptr [rbx + 0xc0]
    rcx = v2390;

    // 0x1412470f7: mov rcx, qword ptr [rbx + 0xf8]
    rcx = v2053;

    // 0x141247110: mov rcx, qword ptr [rbx + 0x150]
    rcx = v2403;

    // 0x14124711e: mov rcx, qword ptr [rbx + 0x158]
    rcx = v2059;

    // 0x141247152: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3227;

    // 0x14124715d: xor rax, rdx
    rax = t30;

    // 0x141247160: imul rax, r8
    rax = t31;

    // 0x141247168: xor rax, r11
    rax = t32;

    // 0x14124717d: setne r8b
    r8 = t33;

    // 0x141247188: sete dl
    rdx = t34;

    // 0x141247195: mov r8, r9
    r8 = v3390;

    // 0x141247198: xor r8, rax
    r8 = t35;

    // 0x14124719b: imul r8, rax
    r8 = t36;

    // 0x14124719f: mov rcx, r8
    rcx = v3885;

    // 0x1412471a2: shr rcx, 0x3c
    rcx = t37;

    // 0x1412471a6: mov r9, r8
    r9 = v3885;

    // 0x1412471a9: shr r9, 0x20
    r9 = t38;

    // 0x1412471ad: shr r9, cl
    r9 = t39;

    // 0x1412471bf: mov ecx, dword ptr [rbp - 0x1c]
    rcx = t40;

    // 0x1412471c2: and ecx, edx
    rcx = t41;

    // 0x1412471c7: xor r9, r8
    r9 = t42;

    // 0x1412471ca: imul r9, rax
    r9 = t43;

    // 0x1412471ce: xor r9, r11
    r9 = t44;

    // 0x1412471e0: setne dl
    rdx = t45;

    // 0x1412471ef: sete dl
    rdx = t46;

    // 0x1412471f8: mov eax, ecx
    rax = t41;

    // 0x1412471fa: and eax, edx
    rax = t47;

    // 0x141247200: imul r15, rax
    r15 = t48;

    // 0x141247204: add r15, rsi
    r15 = t49;

    // 0x141247207: sub r15, rdi
    r15 = v4023;

    // 0x14124720a: mov r9, qword ptr [rbp - 0x38]
    r9 = v2961;

    // 0x141247212: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2906;

    // 0x141247216: mov rax, rsi
    rax = v4045;

    // 0x141247219: sub rax, rdi
    rax = v4047;

    // 0x14124721f: sub rax, r15
    rax = v4057;

    // 0x14124722f: mov r8, qword ptr [rbp - 0x78]
    r8 = v2792;

    // 0x141247236: add r13, rdi
    r13 = v4085;

    // 0x141247239: add r13, r15
    r13 = v4093;

    // 0x141247241: add r13, rax
    r13 = v4101;

    // 0x141247244: mov rcx, rbx
    rcx = v3797;

    // 0x141247247: shr rcx, 0x30
    rcx = t50;

    // 0x14124724b: mov r10, qword ptr [rbp - 0x70]
    r10 = v2973;

    // 0x141247257: sub eax, ecx
    rax = t51;

    // 0x141247259: add eax, 0xffffaf48
    rax = t52;

    // 0x141247262: add eax, ecx
    rax = t53;

    // 0x14124728d: mov r14, qword ptr [rbp - 0x10]
    r14 = v2818;

    // 0x141247295: mov r15, rsi
    r15 = v4045;

    // 0x14124729b: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2809;

    // 0x1412472a3: sub rcx, rdx
    rcx = v4204;

    // 0x1412472a9: add rax, rdx
    rax = v4226;

    // 0x1412472b0: add rax, rcx
    rax = v4234;

    // 0x1412472e6: sub rdx, rsi
    rdx = v4279;

    // 0x1412472ec: add rcx, rsi
    rcx = v4299;

    // 0x1412472f3: add rcx, rdx
    rcx = v4307;

    // 0x141247329: sub rcx, rdx
    rcx = v4361;

    // 0x14124732f: add rax, rdx
    rax = v4381;

    // 0x141247336: add rax, rcx
    rax = v4389;

    // 0x14124736b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3678;

    // 0x14124736f: sub rax, rdx
    rax = t54;

    // 0x14124737d: sub rcx, rdx
    rcx = t55;

    // 0x141247380: add rdx, rax
    rdx = v4451;

    // 0x141247383: sub rcx, rax
    rcx = v4467;

    // 0x141247386: mov rsi, r9
    rsi = v4039;

    // 0x1412473b6: mov r9, rbx
    r9 = v4212;

    // 0x1412473b9: sub rcx, rdx
    rcx = v4520;

    // 0x1412473bf: add rax, rdx
    rax = v4542;

    // 0x1412473c6: add rax, rcx
    rax = v4550;

    // 0x1412473fc: sub rcx, rdx
    rcx = v4612;

    // 0x141247402: add rax, rdx
    rax = v4632;

    // 0x141247409: mov rdi, rsi
    rdi = v4491;

    // 0x14124740c: add rax, rcx
    rax = v4640;

    // 0x141247435: mov rbx, r10
    rbx = v4130;

    // 0x141247442: mov r12, qword ptr [rbp - 0x50]
    r12 = v3351;

    // 0x141247463: mov rdx, r14
    rdx = v4198;

    // 0x141247466: mov r10, r14
    r10 = v4198;

    // 0x141247479: mov r13, qword ptr [rbp - 0x30]
    r13 = v4001;

    // 0x14124747d: imul rcx, r13
    rcx = t56;

    // 0x141247481: add rcx, rdx
    rcx = t57;

    // 0x141247488: mov rsi, r9
    rsi = v4532;

    // 0x14124748b: sub rcx, rdx
    rcx = v4767;

    // 0x141247492: mov rdi, r15
    rdi = v4202;

    // 0x141247495: sub rdi, rdx
    rdi = v4793;

    // 0x14124749b: sub rdi, rcx
    rdi = v4803;

    // 0x1412474a4: mov r14, r8
    r14 = v4083;

    // 0x1412474a7: add rax, rdx
    rax = v4827;

    // 0x1412474aa: add rax, rcx
    rax = v4837;

    // 0x1412474ad: mov r8, qword ptr [rbp - 0x40]
    r8 = v3149;

    // 0x1412474b5: add rax, rdi
    rax = v4845;

    // 0x1412474c2: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3743;

    // 0x1412474f7: mov rdx, r10
    rdx = v4741;

    // 0x14124750a: imul rcx, r13
    rcx = t58;

    // 0x14124750e: add rcx, rdx
    rcx = t59;

    // 0x141247511: mov r11, rsi
    r11 = v4779;

    // 0x141247518: sub rcx, rdx
    rcx = v4938;

    // 0x14124751b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2961;

    // 0x141247523: mov rdi, r15
    rdi = v4202;

    // 0x141247526: sub rdi, rdx
    rdi = v4966;

    // 0x14124752c: sub rdi, rcx
    rdi = v4976;

    // 0x141247535: add rax, rdx
    rax = v5000;

    // 0x141247538: add rax, rcx
    rax = v5008;

    // 0x14124753f: add rax, rdi
    rax = v5016;

    // 0x141247542: mov rcx, r9
    rcx = v4869;

    // 0x141247545: shr rcx, 0x20
    rcx = t60;

    // 0x141247549: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2992;

    // 0x14124754d: sub ecx, edx
    rcx = t61;

    // 0x14124754f: mov rdi, rsi
    rdi = v4960;

    // 0x141247555: add ecx, edx
    rcx = t62;

    // 0x14124758f: mov r10, rbx
    r10 = v4690;

    // 0x141247592: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2818;

    // 0x141247596: mov rdx, rbx
    rdx = v5116;

    // 0x1412475a9: imul rcx, r13
    rcx = t63;

    // 0x1412475ad: add rcx, rdx
    rcx = t64;

    // 0x1412475b4: sub rcx, rdx
    rcx = v5142;

    // 0x1412475bb: mov r11, rdi
    r11 = v5056;

    // 0x1412475be: sub r15, rdx
    r15 = v4202;

    // 0x1412475c4: sub r15, rcx
    r15 = v5176;

    // 0x1412475cd: add rax, rdx
    rax = v5200;

    // 0x1412475d0: add rax, rcx
    rax = v5208;

    // 0x1412475d7: add rax, r15
    rax = v5216;

    // 0x1412475da: mov rcx, r9
    rcx = v4869;

    // 0x1412475dd: shr rcx, 0x30
    rcx = t65;

    // 0x1412475e1: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3665;

    // 0x1412475e5: sub ecx, edx
    rcx = t66;

    // 0x141247618: mov r11, r13
    r11 = v4761;

    // 0x14124761b: imul rdx, r13
    rdx = t67;

    // 0x14124761f: mov r14, qword ptr [rbp - 0x88]
    r14 = v2872;

    // 0x141247626: or r14, r8
    r14 = v5308;

    // 0x14124763a: mov rax, r9
    rax = v5321;

    // 0x14124763d: sub rax, rdx
    rax = t68;

    // 0x141247640: add rdx, r13
    rdx = t69;

    // 0x141247643: imul rax, r14
    rax = v5331;

    // 0x141247647: mov r15, qword ptr [rbp - 0x28]
    r15 = v3717;

    // 0x141247683: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3704;

    // 0x141247690: imul rdx, r11
    rdx = t70;

    // 0x141247694: mov rax, r9
    rax = v5321;

    // 0x141247697: sub rax, rdx
    rax = t71;

    // 0x14124769a: add rdx, r13
    rdx = t72;

    // 0x14124769d: imul rax, r14
    rax = v5426;

    // 0x1412476df: imul rdx, r11
    rdx = t73;

    // 0x1412476e3: mov rax, r9
    rax = v5321;

    // 0x1412476ea: sub rax, rdx
    rax = t74;

    // 0x1412476ed: add rdx, r13
    rdx = t75;

    // 0x1412476f0: imul rax, r14
    rax = v5528;

    // 0x141247729: mov rsi, rbx
    rsi = v5116;

    // 0x14124773c: imul rdx, r11
    rdx = t76;

    // 0x141247740: add rdx, rsi
    rdx = t77;

    // 0x141247748: sub rdx, rsi
    rdx = v5630;

    // 0x14124774b: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2961;

    // 0x141247753: mov r13, qword ptr [rbp - 0x48]
    r13 = v2906;

    // 0x141247757: mov r8, r13
    r8 = v5656;

    // 0x14124775a: sub r8, rsi
    r8 = v5658;

    // 0x141247760: sub r8, rdx
    r8 = v5668;

    // 0x14124776a: add rax, rsi
    rax = v5692;

    // 0x14124776d: add rax, rdx
    rax = v5700;

    // 0x141247775: add rax, r8
    rax = v5708;

    // 0x141247785: mov rsi, rcx
    rsi = v5402;

    // 0x141247788: sub rsi, r15
    rsi = t78;

    // 0x14124778b: add rsi, rdx
    rsi = t79;

    // 0x141247798: add rdx, rsi
    rdx = t80;

    // 0x14124779f: add rdx, r15
    rdx = v5351;

    // 0x1412477bd: mov rdx, rcx
    rdx = v5402;

    // 0x1412477da: imul rax, r11
    rax = t81;

    // 0x1412477de: mov r15, r11
    r15 = v5302;

    // 0x1412477e1: sub r9, rax
    r9 = t82;

    // 0x1412477e4: add rax, rsi
    rax = t83;

    // 0x1412477e7: imul r9, r14
    r9 = v5835;

    // 0x1412477eb: mov r11, qword ptr [r9 + rax]
    r11 = v5503;

    // 0x141247826: mov r12, qword ptr [rbp - 0x10]
    r12 = v2818;

    // 0x14124782a: mov rdi, r12
    rdi = v5903;

    // 0x141247840: mov r14, r10
    r14 = v5114;

    // 0x141247853: imul rax, r15
    rax = t84;

    // 0x141247857: add rax, rdi
    rax = t85;

    // 0x14124785a: mov r10, qword ptr [rbp - 0x58]
    r10 = v2809;

    // 0x141247862: sub rax, rdi
    rax = v5956;

    // 0x141247865: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2961;

    // 0x14124786d: sub r13, rdi
    r13 = v5656;

    // 0x141247873: sub r13, rax
    r13 = v5992;

    // 0x141247879: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2792;

    // 0x141247880: add r9, rdi
    r9 = v6018;

    // 0x141247883: add r9, rax
    r9 = v6026;

    // 0x14124788b: add r9, r13
    r9 = v6034;

    // 0x1412478a0: sub rsi, r12
    rsi = v5915;

    // 0x1412478a6: add rdx, r12
    rdx = v6070;

    // 0x1412478ad: mov r9, rcx
    r9 = v5978;

    // 0x1412478b0: add rdx, rsi
    rdx = v6078;

    // 0x1412478d8: imul rsi, r15
    rsi = t86;

    // 0x1412478e3: mov rbx, rax
    rbx = v6142;

    // 0x1412478e6: add rax, rsi
    rax = t87;

    // 0x1412478f0: mov rax, qword ptr [rbp - 0x18]
    rax = v5321;

    // 0x1412478f4: sub rax, rsi
    rax = t88;

    // 0x1412478f7: imul rax, qword ptr [rbp - 0xa0]
    rax = v6167;

    // 0x141247917: mov rdi, rax
    rdi = v6209;

    // 0x141247921: sub rbx, r8
    rbx = v6144;

    // 0x141247928: mov r15, r10
    r15 = v5964;

    // 0x141247932: sub rcx, r8
    rcx = v6252;

    // 0x141247935: sub rcx, rbx
    rcx = v6254;

    // 0x141247938: add rbx, r8
    rbx = v6056;

    // 0x14124794d: mov r8, r11
    r8 = v5855;

    // 0x141247956: mov rcx, r11
    rcx = v5855;

    // 0x141247995: mov r9, rcx
    r9 = v6406;

    // 0x1412479a9: mov r11, rdx
    r11 = v6438;

    // 0x1412479c1: mov r12, r8
    r12 = v6463;

    // 0x1412479f1: mov r10, rsi
    r10 = v6510;

    // 0x1412479f8: mov r12, r13
    r12 = v6493;

    // 0x141247a50: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2794;

    // 0x141247a57: mov rdx, rdi
    rdx = v6673;

    // 0x141247a5a: xor rdx, rax
    rdx = v6671;

    // 0x141247a61: mov rcx, rdx
    rcx = v6684;

    // 0x141247a68: mov r8, rdx
    r8 = v6684;

    // 0x141247a80: mov r11, r8
    r11 = v6734;

    // 0x141247a8d: mov rsi, rdi
    rsi = v6673;

    // 0x141247a90: mov r14, rdi
    r14 = v6673;

    // 0x141247a93: xor rsi, rdx
    rsi = v6740;

    // 0x141247a9a: mov rcx, rsi
    rcx = v6753;

    // 0x141247aa1: mov rax, rsi
    rax = v6753;

    // 0x141247ab5: mov r8, r14
    r8 = v6744;

    // 0x141247ab8: xor r8, rdi
    r8 = v6782;

    // 0x141247abf: mov rcx, r8
    rcx = v6793;

    // 0x141247ac6: mov r10, r8
    r10 = v6793;

    // 0x141247ae8: mov rsi, r15
    rsi = v6250;

    // 0x141247b21: add rcx, r9
    rcx = v6891;

    // 0x141247b27: mov r11, rcx
    r11 = v6901;

    // 0x141247b52: mov rsi, r14
    rsi = v6744;

    // 0x141247b55: xor rsi, rdx
    rsi = v6946;

    // 0x141247b5c: mov rcx, rsi
    rcx = v6957;

    // 0x141247b63: mov rdi, rsi
    rdi = v6957;

    // 0x141247b96: mov rsi, r14
    rsi = v6744;

    // 0x141247b99: xor rsi, rdx
    rsi = v7020;

    // 0x141247ba0: mov rcx, rsi
    rcx = v7031;

    // 0x141247ba7: mov rdi, rsi
    rdi = v7031;

    // 0x141247be6: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2992;

    // 0x141247bea: xor rdi, rsi
    rdi = t89;

    // 0x141247bed: imul rdi, rsi
    rdi = t90;

    // 0x141247bf1: mov rcx, rdi
    rcx = v7126;

    // 0x141247bf4: shr rcx, 0x3c
    rcx = t91;

    // 0x141247bf8: mov rax, rdi
    rax = v7126;

    // 0x141247bfb: shr rax, 0x20
    rax = t92;

    // 0x141247bff: shr rax, cl
    rax = t93;

    // 0x141247c02: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6278;

    // 0x141247c0b: xor rax, rdi
    rax = t94;

    // 0x141247c0e: imul rax, rsi
    rax = t95;

    // 0x141247c12: xor rax, qword ptr [rbp - 0x60]
    rax = t96;

    // 0x141247c20: mov r15, qword ptr [rbp - 0x48]
    r15 = v6056;

    // 0x141247c24: mov r10, r15
    r10 = v7179;

    // 0x141247c27: xor r10, rdi
    r10 = v7177;

    // 0x141247c2e: mov rcx, r10
    rcx = v7190;

    // 0x141247c35: mov rsi, r10
    rsi = v7190;

    // 0x141247c3c: shr rsi, cl
    rsi = v7205;

    // 0x141247c49: add rbx, rax
    rbx = t97;

    // 0x141247c5d: mov r10, r15
    r10 = v7179;

    // 0x141247c60: xor r10, rdi
    r10 = v7240;

    // 0x141247c67: mov rcx, r10
    rcx = v7251;

    // 0x141247c6e: mov rax, r10
    rax = v7251;

    // 0x141247c94: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2973;

    // 0x141247c98: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2961;

    // 0x141247ca5: sub r9, r11
    r9 = v6869;

    // 0x141247cb2: add r14, r9
    r14 = v7356;

    // 0x141247cb9: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4001;

    // 0x141247cc3: mov rdi, rcx
    rdi = v7328;

    // 0x141247cc6: mov r13, r9
    r13 = v7348;

    // 0x141247cc9: sub r13, r14
    r13 = v7392;

    // 0x141247ccc: add rbx, r13
    rbx = v7221;

    // 0x141247d0c: mov rsi, r15
    rsi = v7179;

    // 0x141247d0f: xor rsi, rdx
    rsi = v7480;

    // 0x141247d16: mov rcx, rsi
    rcx = v7491;

    // 0x141247d1d: mov r10, rsi
    r10 = v7491;

    // 0x141247d63: mov rsi, r15
    rsi = v7179;

    // 0x141247d66: xor rsi, rdx
    rsi = v7586;

    // 0x141247d6d: mov rcx, rsi
    rcx = v7597;

    // 0x141247d74: mov r10, rsi
    r10 = v7597;

    // 0x141247d88: mov r11, qword ptr [rbp - 0x90]
    r11 = v6092;

    // 0x141247dda: mov r10, r15
    r10 = v7179;

    // 0x141247ddd: xor r10, rdx
    r10 = v7733;

    // 0x141247de4: mov rcx, r10
    rcx = v7744;

    // 0x141247deb: mov rdi, r10
    rdi = v7744;

    // 0x141247dff: mov rcx, rdi
    rcx = v7784;

    // 0x141247e09: mov rax, r13
    rax = v7394;

    // 0x141247e0c: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7410;

    // 0x141247e10: sub rax, rdx
    rax = v7804;

    // 0x141247e1d: add rdi, rax
    rdi = v7816;

    // 0x141247e31: add r14, rdx
    r14 = v7806;

    // 0x141247e34: sub r9, r14
    r9 = v7348;

    // 0x141247e37: sub r9, rdi
    r9 = v7866;

    // 0x141247e44: add r11, r9
    r11 = v7882;

    // 0x141247e51: mov r15, qword ptr [rbp - 0x148]
    r15 = v3639;

    // 0x141247e58: mov rax, r15
    rax = v7894;

    // 0x141247e5b: xor rax, r10
    rax = t98;

    // 0x141247e5e: imul rax, r10
    rax = t99;

    // 0x141247e62: mov rcx, rax
    rcx = v7905;

    // 0x141247e65: shr rcx, 0x3c
    rcx = t100;

    // 0x141247e69: mov r9, rax
    r9 = v7905;

    // 0x141247e6c: shr r9, 0x20
    r9 = t101;

    // 0x141247e70: shr r9, cl
    r9 = t102;

    // 0x141247e73: xor r9, rax
    r9 = t103;

    // 0x141247e80: mov rax, r15
    rax = v7894;

    // 0x141247e83: xor rax, rbx
    rax = t104;

    // 0x141247e86: imul rax, rbx
    rax = t105;

    // 0x141247e8a: mov rcx, rax
    rcx = v7952;

    // 0x141247e8d: shr rcx, 0x3c
    rcx = t106;

    // 0x141247e91: mov rdx, rax
    rdx = v7952;

    // 0x141247e94: shr rdx, 0x20
    rdx = t107;

    // 0x141247e98: shr rdx, cl
    rdx = t108;

    // 0x141247e9b: imul r9, r10
    r9 = t109;

    // 0x141247e9f: xor rdx, rax
    rdx = t110;

    // 0x141247ea2: imul rdx, rbx
    rdx = t111;

    // 0x141247ea6: xor r9, rdx
    r9 = t112;

    // 0x141247eb3: mov r10, r15
    r10 = v7894;

    // 0x141247eb6: xor r10, rax
    r10 = t113;

    // 0x141247eb9: imul r10, rax
    r10 = t114;

    // 0x141247ebd: mov rcx, r10
    rcx = v8014;

    // 0x141247ec0: shr rcx, 0x3c
    rcx = t115;

    // 0x141247ec4: mov rbx, r10
    rbx = v8014;

    // 0x141247ec7: shr rbx, 0x20
    rbx = t116;

    // 0x141247ecb: shr rbx, cl
    rbx = t117;

    // 0x141247ed8: xor rcx, r9
    rcx = t118;

    // 0x141247edb: xor rbx, r10
    rbx = t119;

    // 0x141247ede: imul rbx, rax
    rbx = t120;

    // 0x141247ee2: xor rbx, rdx
    rbx = t121;

    // 0x141247eef: xor r9, rbx
    r9 = t122;

    // 0x141247ef2: or r9, rcx
    r9 = t123;

    // 0x141247eff: mov r10, r15
    r10 = v7894;

    // 0x141247f02: xor r10, rax
    r10 = t124;

    // 0x141247f05: imul r10, rax
    r10 = t125;

    // 0x141247f09: mov rcx, r10
    rcx = v8097;

    // 0x141247f0c: shr rcx, 0x3c
    rcx = t126;

    // 0x141247f10: mov rbx, r10
    rbx = v8097;

    // 0x141247f13: shr rbx, 0x20
    rbx = t127;

    // 0x141247f17: shr rbx, cl
    rbx = t128;

    // 0x141247f1a: xor rbx, r10
    rbx = t129;

    // 0x141247f1d: imul rbx, rax
    rbx = t130;

    // 0x141247f21: xor rbx, rdx
    rbx = t131;

    // 0x141247f2e: xor rax, rbx
    rax = t132;

    // 0x141247f31: mov r8, qword ptr [rbp - 0x40]
    r8 = v3149;

    // 0x141247f48: or rax, r9
    rax = t133;

    // 0x141247f4b: sete sil
    rsi = t134;

    // 0x141247f59: mov rbx, r15
    rbx = v7894;

    // 0x141247f5c: xor rbx, rax
    rbx = t135;

    // 0x141247f5f: imul rbx, rax
    rbx = t136;

    // 0x141247f63: mov rcx, rbx
    rcx = v8208;

    // 0x141247f66: shr rcx, 0x3c
    rcx = t137;

    // 0x141247f6a: mov r9, rbx
    r9 = v8208;

    // 0x141247f6d: shr r9, 0x20
    r9 = t138;

    // 0x141247f71: shr r9, cl
    r9 = t139;

    // 0x141247f74: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6146;

    // 0x141247f7b: mov r10, qword ptr [rbp - 0x18]
    r10 = v6175;

    // 0x141247f83: xor r9, rbx
    r9 = t140;

    // 0x141247f86: imul r9, rax
    r9 = t141;

    // 0x141247f8a: xor r9, rdx
    r9 = t142;

    // 0x141247f94: add r13, r9
    r13 = v8263;

    // 0x141247f97: sub r13, qword ptr [rbp - 0x28]
    r13 = v8281;

    // 0x141247f9b: sub r13, rdi
    r13 = v8289;

    // 0x141247f9e: sub r13, r11
    r13 = v8297;

    // 0x141247fab: add rax, r13
    rax = t143;

    // 0x141247fae: mov rcx, qword ptr [rbp - 0x130]
    rcx = v6848;

    // 0x141247fb5: add rcx, qword ptr [rbp - 0xf8]
    rcx = v3626;

    // 0x141247fbc: add rcx, qword ptr [rbp - 0x118]
    rcx = v8325;

    // 0x141247fc3: add rcx, r14
    rcx = v8333;

    // 0x141247fc6: add rcx, rdi
    rcx = v8341;

    // 0x141247fc9: add rcx, r11
    rcx = v8349;

    // 0x141247fcc: mov rdx, rcx
    rdx = v8357;

    // 0x141247fdc: mov r14, rsi
    r14 = v8195;

    // 0x141247fe6: add rcx, rax
    rcx = v8369;

    // 0x141247fe9: mov rsi, rcx
    rsi = v8390;

    // 0x141247ff0: mov rax, qword ptr [rbp - 0x168]
    rax = v3562;

    // 0x141247ff7: or rax, qword ptr [rbp - 0x150]
    rax = t144;

    // 0x141247ffe: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3859;

    // 0x141248005: or rcx, rax
    rcx = t145;

    // 0x141248008: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6056;

    // 0x14124800c: sub r15, rdi
    r15 = v7894;

    // 0x14124800f: mov r8, qword ptr [rbp - 0x88]
    r8 = v2872;

    // 0x141248016: mov r9, qword ptr [rbp - 0x50]
    r9 = v8164;

    // 0x14124801a: or r8, r9
    r8 = v8439;

    // 0x14124801d: or r8, r14
    r8 = v8443;

    // 0x14124802b: or rcx, r8
    rcx = t146;

    // 0x14124802e: mov r10, qword ptr [rbp - 0x60]
    r10 = v7828;

    // 0x141248032: or rcx, r10
    rcx = v8479;

    // 0x141248035: imul r15, rcx
    r15 = t147;

    // 0x141248039: mov rdx, rcx
    rdx = v8488;

    // 0x14124803c: add r15, rdi
    r15 = v8495;

    // 0x14124803f: mov rbx, qword ptr [rbp - 0x100]
    rbx = v2673;

    // 0x14124804d: mov rax, qword ptr [rbp - 0x170]
    rax = v3652;

    // 0x141248054: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3756;

    // 0x14124805b: sub rax, rcx
    rax = t148;

    // 0x14124805e: imul rax, rdx
    rax = t149;

    // 0x141248062: add rax, rcx
    rax = t150;

    // 0x141248069: mov r15, qword ptr [rbp - 0x70]
    r15 = v2973;

    // 0x141248076: mov rax, qword ptr [rbp - 0xb0]
    rax = v3743;

    // 0x14124807d: shr rax, cl
    rax = v8587;

    // 0x141248080: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3665;

    // 0x141248084: sub rcx, rax
    rcx = t151;

    // 0x141248087: imul rcx, rdx
    rcx = t152;

    // 0x14124808b: add rcx, rax
    rcx = t153;

    // 0x141248092: mov r8, qword ptr [rbp - 0xe8]
    r8 = v2794;

    // 0x1412480b8: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2809;

    // 0x1412480c2: or rsi, qword ptr [rbp - 0x10]
    rsi = v8654;

    // 0x1412480c6: mov r11, qword ptr [rbp - 0x178]
    r11 = v3691;

    // 0x1412480cd: lea rcx, [rdx + r11]
    rcx = v8663;

    // 0x1412480d1: imul rsi, rcx
    rsi = v8665;

    // 0x1412480df: imul rdi, r11
    rdi = t154;

    // 0x1412480e3: sub rdx, rsi
    rdx = t155;

    // 0x1412480e6: add rdi, rdx
    rdi = t156;

    // 0x1412480e9: mov r13, qword ptr [rbp - 0x120]
    r13 = v7330;

    // 0x1412480f4: add rsi, rdi
    rsi = v8667;

    // 0x1412480f7: add rax, rsi
    rax = v8699;

    // 0x1412480fa: sub rcx, rsi
    rcx = t157;

    // 0x141248107: imul rsi, r11
    rsi = t158;

    // 0x14124810b: add rsi, rdx
    rsi = t159;

    // 0x14124810e: sub rsi, rdi
    rsi = v8729;

    // 0x141248111: mov rdx, rcx
    rdx = v8715;

    // 0x141248114: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7372;

    // 0x14124811c: add rax, rdx
    rax = v8707;

    // 0x14124811f: sub rsi, rdx
    rsi = v8737;

    // 0x141248122: sub rcx, rdx
    rcx = v8715;

    // 0x141248129: add rax, rsi
    rax = v8753;

    // 0x14124812c: sub rcx, rsi
    rcx = v8769;

    // 0x14124812f: or r14, r9
    r14 = v8441;

    // 0x14124813a: add rcx, rax
    rcx = v8781;

    // 0x141248144: mov rsi, r8
    rsi = v8629;

    // 0x14124816f: mov rax, r8
    rax = v8629;

    // 0x141248172: sub rcx, r8
    rcx = v8883;

    // 0x141248179: add rax, rcx
    rax = v8897;

    // 0x14124817c: sub r12, rax
    r12 = v6720;

    // 0x141248183: mov rsi, rdi
    rsi = v8747;

    // 0x141248186: add rax, r12
    rax = v8917;

    // 0x141248189: add r12, rcx
    r12 = v8897;

    // 0x14124818c: or r10, r14
    r10 = v8797;

    // 0x141248196: add r12, rax
    r12 = v8923;

    // 0x1412481a0: mov r11, rbx
    r11 = v8509;

    // 0x1412481ad: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2992;

    // 0x1412481b1: mov rcx, rdi
    rcx = v8981;

    // 0x1412481b4: imul rcx, rax
    rcx = t160;

    // 0x1412481b8: add rax, rcx
    rax = t161;

    // 0x1412481bb: inc rax
    rax = t162;

    // 0x1412481c7: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3743;

    // 0x1412481ce: shr rdx, cl
    rdx = t163;

    // 0x1412481d5: mov rcx, rdi
    rcx = v8981;

    // 0x1412481d8: sub rdx, rdi
    rdx = t164;

    // 0x1412481db: sub rdx, rax
    rdx = v9036;

    // 0x1412481e2: add rdx, rax
    rdx = v9030;

    // 0x1412481e5: add rcx, rdx
    rcx = v9034;

    // 0x1412481ef: add rdx, rcx
    rdx = v9064;

    // 0x1412481f9: mov rax, qword ptr [rbp - 0x140]
    rax = v7456;

    // 0x141248207: mov rcx, qword ptr [rbp - 0x128]
    rcx = v7709;

    // 0x141248215: or rcx, rax
    rcx = v9114;

    // 0x141248222: imul rax, rcx
    rax = v9128;

    // 0x141248245: mov r14, qword ptr [rbp - 0x188]
    r14 = v3782;

    // 0x14124824c: sub r14, r8
    r14 = v9152;

    // 0x141248254: mov rbx, qword ptr [rbp - 0x190]
    rbx = v3769;

    // 0x14124825b: sbb rbx, rdi
    rbx = v9164;

    // 0x141248279: mov esi, dword ptr [rbp - 0xc8]
    rsi = t165;

    // 0x14124827f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2961;

    // 0x1412482a1: mov rax, qword ptr [rbp - 0x40]
    rax = v3149;

    // 0x1412482a8: mov r12, qword ptr [rbp - 0x58]
    r12 = v2809;

    // 0x1412482c2: add rdx, rbx
    rdx = v9302;

    // 0x1412482c5: add rax, r8
    rax = v9150;

    // 0x1412482e3: add rax, qword ptr [rbp - 0x198]
    rax = t166;

    // 0x1412482f4: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2792;

    // 0x141248314: mov rdx, r12
    rdx = v9258;

    // 0x141248317: or rdx, r13
    rdx = v8693;

    // 0x14124831a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7293;

    // 0x14124831e: or rdx, rsi
    rdx = v9405;

    // 0x141248325: sub rdi, rdx
    rdi = v9388;

    // 0x141248328: mov rbx, rdi
    rbx = v9418;

    // 0x14124833d: sub rax, rdx
    rax = v9359;

    // 0x141248340: sub rax, rdi
    rax = v9442;

    // 0x141248347: add rdx, rcx
    rdx = v9371;

    // 0x14124834a: add rdx, rdi
    rdx = v9462;

    // 0x14124835a: add rcx, rax
    rcx = v9480;

    // 0x141248372: mov rdx, rcx
    rdx = v9509;

    // 0x141248375: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3626;

    // 0x141248390: sub rcx, rax
    rcx = v9509;

    // 0x14124839d: add rdx, rcx
    rdx = v9547;

    // 0x1412483a4: mov rdi, rcx
    rdi = v9539;

    // 0x1412483a7: sub rdi, rdx
    rdi = v9561;

    // 0x1412483b4: add rsi, rdi
    rsi = v9571;

    // 0x1412483d1: mov r9, qword ptr [rbp - 0x60]
    r9 = v7828;

    // 0x1412483d9: sub rcx, rdx
    rcx = v9606;

    // 0x1412483dc: sub rcx, rsi
    rcx = v9620;

    // 0x1412483fa: add rcx, rbx
    rcx = v9515;

    // 0x1412483fd: add rcx, rax
    rcx = v9652;

    // 0x141248400: add rcx, rdx
    rcx = v9660;

    // 0x141248403: add rcx, rsi
    rcx = v9668;

    // 0x141248413: mov r8, qword ptr [rbp - 0x68]
    r8 = v8797;

    // 0x14124841b: add rax, rdi
    rax = v9686;

    // 0x141248437: mov rax, r12
    rax = v9258;

    // 0x14124844c: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3704;

    // 0x141248453: add rax, rcx
    rax = v9743;

    // 0x141248456: mov r15, qword ptr [rbp - 0xa0]
    r15 = v6873;

    // 0x141248472: add rcx, qword ptr [rbp - 0x98]
    rcx = t167;

    // 0x141248479: sub rcx, rdx
    rcx = v9777;

    // 0x141248486: add rsi, rcx
    rsi = t168;

    // 0x14124848e: mov rcx, r15
    rcx = v9753;

    // 0x141248494: add rcx, rdx
    rcx = v9809;

    // 0x141248497: mov rdx, rcx
    rdx = v9817;

    // 0x1412484a7: add rcx, rsi
    rcx = v9829;

    // 0x1412484bb: mov rsi, r14
    rsi = v9733;

    // 0x1412484be: add rcx, r14
    rcx = v9856;

    // 0x1412484c6: sub rsi, rcx
    rsi = v9858;

    // 0x1412484d3: add rdx, rsi
    rdx = v9880;

    // 0x1412484da: sub rsi, rdx
    rsi = v9872;

    // 0x1412484dd: mov r10, rsi
    r10 = v9894;

    // 0x1412484ea: add rsi, r10
    rsi = v9904;

    // 0x1412484f2: sub r10, rsi
    r10 = v9902;

    // 0x1412484f5: add rdi, r10
    rdi = v9737;

    // 0x1412484fc: sub r10, rdi
    r10 = v9918;

    // 0x1412484ff: mov r9, rdi
    r9 = v9934;

    // 0x14124850c: add rdi, r10
    rdi = v9948;

    // 0x141248513: add rax, rcx
    rax = v9745;

    // 0x141248516: add rax, rdx
    rax = v9962;

    // 0x141248519: add rax, rsi
    rax = v9970;

    // 0x14124851c: add rax, r9
    rax = v9978;

    // 0x14124851f: add rax, rdi
    rax = v9986;

    // 0x141248533: mov r12, r11
    r12 = v8977;

    // 0x14124853d: pop rbp
    rbp = v2057;

    // 0x1415a9ed4: mov rbp, rsp
    rbp = v10035;

    // 0x1415a9ede: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1415a9ee6: mov r10, qword ptr [r12 + 0x170]
    r10 = v9488;

    // 0x1415a9eee: mov r11, qword ptr [r12 + 0x198]
    r11 = v9700;

    // 0x1415a9f1d: mov r8, rdx
    r8 = v10096;

    // 0x1415a9f4d: mov rdx, rsi
    rdx = v10113;

    // 0x1415a9f50: mov r14, rsi
    r14 = v10113;

    // 0x1415a9f6d: imul rcx, r8
    rcx = v10172;

    // 0x1415a9f9c: mov rax, rdx
    rax = v10231;

    // 0x1415a9fd4: mov rdx, rdi
    rdx = v10057;

    // 0x1415a9fde: mov r9, qword ptr [r12 + 0xf0]
    r9 = v8958;

    // 0x1415a9ffc: add r8, rsi
    r8 = v10350;

    // 0x1415aa00f: mov rdx, rax
    rdx = v10233;

    // 0x1415aa016: add rsi, rcx
    rsi = v10180;

    // 0x1415aa047: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x1415aa053: sub r8d, ecx
    r8 = t169;

    // 0x1415aa056: add r8d, 0x43043025
    r8 = t170;

    // 0x1415aa085: mov rcx, qword ptr [r12]
    rcx = v8398;

    // 0x1415aa090: mov rcx, qword ptr [r12 + 8]
    rcx = v8501;

    // 0x1415aa09c: mov rcx, qword ptr [r12 + 0x30]
    rcx = v8549;

    // 0x1415aa0a5: movzx eax, word ptr [r12 + 0x48]
    rax = t171;

    // 0x1415aa0af: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1415aa0b8: mov rcx, qword ptr [r12 + 0x88]
    rcx = v8819;

    // 0x1415aa0c7: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1415aa0ed: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1415aa0fc: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1415aa108: movzx ecx, word ptr [r12 + 0x100]
    rcx = t172;

    // 0x1415aa118: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x1415aa127: mov r8, qword ptr [r12 + 0x128]
    r8 = v9144;

    // 0x1415aa136: mov r8, qword ptr [r12 + 0x168]
    r8 = v9327;

    // 0x1415aa145: mov r8, qword ptr [r12 + 0x160]
    r8 = v9319;

    // 0x1415aa19b: add rsi, r10
    rsi = v10793;

    // 0x1415aa1c9: mov r10, r12
    r10 = v10841;

    // 0x1415aa1cc: mov rdx, rax
    rdx = v10603;

    // 0x1415aa1e9: add rsi, rbx
    rsi = v10877;

    // 0x1415aa218: mov r8, qword ptr [rbp - 0x90]
    r8 = v10246;

    // 0x1415aa223: mov rax, qword ptr [rbp - 0x38]
    rax = v10328;

    // 0x1415aa22b: mov rbx, r12
    rbx = v10841;

    // 0x1415aa234: sub r10, r14
    r10 = v10947;

    // 0x1415aa23a: add r9, r14
    r9 = v10963;

    // 0x1415aa23d: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v10201;

    // 0x1415aa24e: imul r10, r13
    r10 = v10955;

    // 0x1415aa27e: mov rsi, r8
    rsi = v10927;

    // 0x1415aa285: mov r8, rax
    r8 = v10931;

    // 0x1415aa28f: sub r9, r10
    r9 = v11040;

    // 0x1415aa295: add rcx, r10
    rcx = v11056;

    // 0x1415aa298: imul r9, r13
    r9 = v11048;

    // 0x1415aa2a9: movzx eax, word ptr [rbp - 0x80]
    rax = t173;

    // 0x1415aa2d4: mov r14, r8
    r14 = v11034;

    // 0x1415aa2da: sub r9, r10
    r9 = v11121;

    // 0x1415aa2e0: add rcx, r10
    rcx = v11137;

    // 0x1415aa2e3: imul r9, r13
    r9 = v11129;

    // 0x1415aa2f4: mov rax, qword ptr [rbp - 0x30]
    rax = v10644;

    // 0x1415aa31a: mov r10, r14
    r10 = v11119;

    // 0x1415aa324: sub r8, r9
    r8 = v11207;

    // 0x1415aa32a: add rcx, r9
    rcx = v11223;

    // 0x1415aa32d: imul r8, r13
    r8 = v11215;

    // 0x1415aa34e: mov r14, rdi
    r14 = v10057;

    // 0x1415aa369: mov rcx, r12
    rcx = v11293;

    // 0x1415aa36c: mov rdi, qword ptr [rbp - 0x40]
    rdi = v10577;

    // 0x1415aa370: sub rcx, rdi
    rcx = t174;

    // 0x1415aa37e: mov r8, rax
    r8 = v11311;

    // 0x1415aa381: sub r8, rdi
    r8 = t175;

    // 0x1415aa384: sub r8, rcx
    r8 = v11315;

    // 0x1415aa387: add rcx, rdi
    rcx = v11297;

    // 0x1415aa38a: imul r8, r13
    r8 = v11323;

    // 0x1415aa3b9: mov rdi, r10
    rdi = v11201;

    // 0x1415aa3bc: sub r8, r9
    r8 = v11366;

    // 0x1415aa3bf: imul r8, r13
    r8 = v11380;

    // 0x1415aa3c6: add rcx, r9
    rcx = v11392;

    // 0x1415aa3dc: mov r15, rdx
    r15 = v10845;

    // 0x1415aa3e6: mov rcx, rdx
    rcx = v10845;

    // 0x1415aa3f9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v10296;

    // 0x1415aa430: mov r12, rdi
    r12 = v11378;

    // 0x1415aa437: add rcx, r10
    rcx = v11524;

    // 0x1415aa43a: mov r13, qword ptr [rbp - 0x20]
    r13 = v10096;

    // 0x1415aa43e: imul r9, r13
    r9 = v11481;

    // 0x1415aa452: mov rax, qword ptr [rbp - 0x50]
    rax = v10233;

    // 0x1415aa45a: add rdi, r9
    rdi = v11548;

    // 0x1415aa487: mov r9, rsi
    r9 = v11030;

    // 0x1415aa4a1: add r8, r10
    r8 = v11640;

    // 0x1415aa4a4: imul rcx, r13
    rcx = v11603;

    // 0x1415aa4bc: mov r10, rax
    r10 = v11570;

    // 0x1415aa4bf: add r15, rcx
    r15 = v11660;

    // 0x1415aa52d: add rdx, r8
    rdx = v11802;

    // 0x1415aa533: imul rcx, r13
    rcx = v11818;

    // 0x1415aa55e: sub rdx, r8
    rdx = v11869;

    // 0x1415aa589: add r9, r8
    r9 = v11920;

    // 0x1415aa58c: mov r13, qword ptr [rbp - 0x28]
    r13 = v10429;

    // 0x1415aa594: add r9, rax
    r9 = v11928;

    // 0x1415aa5a3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10895;

    // 0x1415aa5a7: mov r10, rcx
    r10 = v11963;

    // 0x1415aa5ad: mov rbx, rcx
    rbx = v11963;

    // 0x1415aa5b0: mov rsi, rcx
    rsi = v11963;

    // 0x1415aa5c1: mov r8, r9
    r8 = v11992;

    // 0x1415aa5d9: mov rax, r11
    rax = v12017;

    // 0x1415aa67f: mov r10, r12
    r10 = v12057;

    // 0x1415aa6b8: or r10, rax
    r10 = v12073;

    // 0x1415aa6bb: mov rdx, r10
    rdx = v12337;

    // 0x1415aa6ce: mov rcx, r11
    rcx = v12320;

    // 0x1415aa6ed: mov rax, r8
    rax = v12408;

    // 0x1415aa6fb: mov rcx, r13
    rcx = v12421;

    // 0x1415aa702: add rcx, rsi
    rcx = v12393;

    // 0x1415aa705: mov r10, rcx
    r10 = v12434;

    // 0x1415aa708: add rcx, rax
    rcx = v12414;

    // 0x1415aa715: add rax, rcx
    rax = v12452;

    // 0x1415aa718: mov r15, rax
    r15 = v12454;

    // 0x1415aa728: add rbx, rcx
    rbx = v12479;

    // 0x1415aa72b: mov r14, rbx
    r14 = v12481;

    // 0x1415aa731: mov rax, qword ptr [rbp - 0xd0]
    rax = v10845;

    // 0x1415aa738: mov rsi, qword ptr [rbp - 0x18]
    rsi = v12213;

    // 0x1415aa750: lea rsi, [rdi + rdx]
    rsi = v12524;

    // 0x1415aa754: imul rsi, qword ptr [rbp - 0x20]
    rsi = v12532;

    // 0x1415aa78d: mov rax, qword ptr [rbp - 0x10]
    rax = v12320;

    // 0x1415aa7b6: mov r11, rdx
    r11 = v12547;

    // 0x1415aa823: mov r12, qword ptr [rbp - 0x58]
    r12 = v10061;

    // 0x1415aa831: add rdi, r11
    rdi = v12815;

    // 0x1415aa834: mov r15, qword ptr [rbp - 0x50]
    r15 = v10233;

    // 0x1415aa83f: sub rax, rdi
    rax = v12874;

    // 0x1415aa853: add rsi, rdi
    rsi = v12900;

    // 0x1415aa868: add rax, rcx
    rax = v12926;

    // 0x1415aa87c: mov r8, qword ptr [rbp - 0xb8]
    r8 = v10631;

    // 0x1415aa883: mov rdx, r8
    rdx = v12951;

    // 0x1415aa886: xor rdx, rax
    rdx = t176;

    // 0x1415aa889: imul rdx, rax
    rdx = t177;

    // 0x1415aa88d: mov rcx, rdx
    rcx = v12962;

    // 0x1415aa890: shr rcx, 0x3c
    rcx = t178;

    // 0x1415aa894: mov rdi, rdx
    rdi = v12962;

    // 0x1415aa897: shr rdi, 0x20
    rdi = t179;

    // 0x1415aa89b: shr rdi, cl
    rdi = t180;

    // 0x1415aa89e: xor rdi, rdx
    rdi = t181;

    // 0x1415aa8ab: mov rsi, r8
    rsi = v12951;

    // 0x1415aa8ae: mov r10, r8
    r10 = v12951;

    // 0x1415aa8b1: xor rsi, rdx
    rsi = t182;

    // 0x1415aa8b4: imul rsi, rdx
    rsi = t183;

    // 0x1415aa8b8: mov rcx, rsi
    rcx = v13011;

    // 0x1415aa8bb: shr rcx, 0x3c
    rcx = t184;

    // 0x1415aa8bf: mov r8, rsi
    r8 = v13011;

    // 0x1415aa8c2: shr r8, 0x20
    r8 = t185;

    // 0x1415aa8c6: shr r8, cl
    r8 = t186;

    // 0x1415aa8c9: imul rdi, rax
    rdi = t187;

    // 0x1415aa8cd: xor r8, rsi
    r8 = t188;

    // 0x1415aa8d0: imul r8, rdx
    r8 = t189;

    // 0x1415aa8d4: mov r9, r8
    r9 = v13051;

    // 0x1415aa8e1: mov rdx, r10
    rdx = v13002;

    // 0x1415aa8e4: xor rdx, rax
    rdx = t190;

    // 0x1415aa8e7: imul rdx, rax
    rdx = t191;

    // 0x1415aa8eb: mov rcx, rdx
    rcx = v13068;

    // 0x1415aa8ee: shr rcx, 0x3c
    rcx = t192;

    // 0x1415aa8f2: mov r8, rdx
    r8 = v13068;

    // 0x1415aa8f5: shr r8, 0x20
    r8 = t193;

    // 0x1415aa8f9: shr r8, cl
    r8 = t194;

    // 0x1415aa8fc: xor r8, rdx
    r8 = t195;

    // 0x1415aa8ff: imul r8, rax
    r8 = t196;

    // 0x1415aa903: xor r8, rdi
    r8 = t197;

    // 0x1415aa910: xor rsi, r8
    rsi = t198;

    // 0x1415aa91d: mov rdx, r10
    rdx = v13002;

    // 0x1415aa920: xor rdx, rax
    rdx = t199;

    // 0x1415aa923: imul rdx, rax
    rdx = t200;

    // 0x1415aa927: mov rcx, rdx
    rcx = v13135;

    // 0x1415aa92a: shr rcx, 0x3c
    rcx = t201;

    // 0x1415aa92e: mov r8, rdx
    r8 = v13135;

    // 0x1415aa931: shr r8, 0x20
    r8 = t202;

    // 0x1415aa935: shr r8, cl
    r8 = t203;

    // 0x1415aa938: xor r8, rdx
    r8 = t204;

    // 0x1415aa93b: imul r8, rax
    r8 = t205;

    // 0x1415aa93f: xor r8, rdi
    r8 = t206;

    // 0x1415aa94c: xor rcx, r8
    rcx = t207;

    // 0x1415aa94f: xor r9, rdi
    r9 = t208;

    // 0x1415aa960: add rdx, r9
    rdx = t209;

    // 0x1415aa965: or rcx, rsi
    rcx = t210;

    // 0x1415aa968: sete al
    rax = t211;

    // 0x1415aa975: mov r8, r10
    r8 = v13002;

    // 0x1415aa978: xor r8, rsi
    r8 = t212;

    // 0x1415aa97b: imul r8, rsi
    r8 = t213;

    // 0x1415aa97f: mov rcx, r8
    rcx = v13246;

    // 0x1415aa982: shr rcx, 0x3c
    rcx = t214;

    // 0x1415aa986: mov r9, r8
    r9 = v13246;

    // 0x1415aa989: shr r9, 0x20
    r9 = t215;

    // 0x1415aa98d: shr r9, cl
    r9 = t216;

    // 0x1415aa990: xor r9, r8
    r9 = t217;

    // 0x1415aa993: imul r9, rsi
    r9 = t218;

    // 0x1415aa997: xor r9, rdi
    r9 = t219;

    // 0x1415aa9ac: sete cl
    rcx = t220;

    // 0x1415aa9af: and ecx, eax
    rcx = t221;

    // 0x1415aa9b1: mov r10, rcx
    r10 = v13308;

    // 0x1415aa9c5: mov rbx, qword ptr [rbp - 0x48]
    rbx = v10440;

    // 0x1415aa9c9: mov rsi, rbx
    rsi = v13330;

    // 0x1415aa9cc: xor rsi, rax
    rsi = t222;

    // 0x1415aa9cf: imul rsi, rax
    rsi = t223;

    // 0x1415aa9d3: mov rcx, rsi
    rcx = v13341;

    // 0x1415aa9d6: shr rcx, 0x3c
    rcx = t224;

    // 0x1415aa9da: mov rdi, rsi
    rdi = v13341;

    // 0x1415aa9dd: shr rdi, 0x20
    rdi = t225;

    // 0x1415aa9e1: shr rdi, cl
    rdi = t226;

    // 0x1415aa9e4: xor rdi, rsi
    rdi = t227;

    // 0x1415aa9f1: mov r9, rbx
    r9 = v13330;

    // 0x1415aa9f4: xor r9, r8
    r9 = t228;

    // 0x1415aa9f7: imul r9, r8
    r9 = t229;

    // 0x1415aa9fb: mov rcx, r9
    rcx = v13388;

    // 0x1415aa9fe: shr rcx, 0x3c
    rcx = t230;

    // 0x1415aaa02: mov rsi, r9
    rsi = v13388;

    // 0x1415aaa05: shr rsi, 0x20
    rsi = t231;

    // 0x1415aaa09: shr rsi, cl
    rsi = t232;

    // 0x1415aaa0c: imul rdi, rax
    rdi = t233;

    // 0x1415aaa10: xor rsi, r9
    rsi = t234;

    // 0x1415aaa13: imul rsi, r8
    rsi = t235;

    // 0x1415aaa17: xor rsi, rdi
    rsi = t236;

    // 0x1415aaa24: mov r8, rbx
    r8 = v13330;

    // 0x1415aaa27: xor r8, rax
    r8 = t237;

    // 0x1415aaa2a: imul r8, rax
    r8 = t238;

    // 0x1415aaa2e: mov rcx, r8
    rcx = v13450;

    // 0x1415aaa31: shr rcx, 0x3c
    rcx = t239;

    // 0x1415aaa35: mov r9, r8
    r9 = v13450;

    // 0x1415aaa38: shr r9, 0x20
    r9 = t240;

    // 0x1415aaa3c: shr r9, cl
    r9 = t241;

    // 0x1415aaa49: xor rcx, rsi
    rcx = t242;

    // 0x1415aaa53: xor r9, r8
    r9 = t243;

    // 0x1415aaa56: imul r9, rax
    r9 = t244;

    // 0x1415aaa5a: xor r9, rdi
    r9 = t245;

    // 0x1415aaa67: xor rsi, r9
    rsi = t246;

    // 0x1415aaa71: imul rdx, r10
    rdx = t247;

    // 0x1415aaa78: mov r11, qword ptr [rbp - 0x20]
    r11 = v10096;

    // 0x1415aaa8d: sub r8, rdx
    r8 = t248;

    // 0x1415aaa90: imul r8, rax
    r8 = v13565;

    // 0x1415aaa94: mov rax, rcx
    rax = v13481;

    // 0x1415aaa97: or rax, rsi
    rax = t249;

    // 0x1415aaa9a: sete al
    rax = t250;

    // 0x1415aaaa7: mov r9, rbx
    r9 = v13330;

    // 0x1415aaaaa: xor r9, rsi
    r9 = t251;

    // 0x1415aaaad: imul r9, rsi
    r9 = t252;

    // 0x1415aaab1: mov rcx, r9
    rcx = v13599;

    // 0x1415aaab4: shr rcx, 0x3c
    rcx = t253;

    // 0x1415aaab8: mov r10, r9
    r10 = v13599;

    // 0x1415aaabb: shr r10, 0x20
    r10 = t254;

    // 0x1415aaabf: shr r10, cl
    r10 = t255;

    // 0x1415aaac2: xor r10, r9
    r10 = t256;

    // 0x1415aaac5: imul r10, rsi
    r10 = t257;

    // 0x1415aaac9: and r11b, al
    r11 = t258;

    // 0x1415aaacc: mov rsi, r11
    rsi = v13639;

    // 0x1415aaacf: xor r10, rdi
    r10 = t259;

    // 0x1415aaade: xor rcx, r10
    rcx = t260;

    // 0x1415aaae8: sete al
    rax = t261;

    // 0x1415aaaeb: mov r10, rax
    r10 = v13682;

    // 0x1415aaaf8: mov r9, rbx
    r9 = v13330;

    // 0x1415aaafb: xor r9, rax
    r9 = t262;

    // 0x1415aaafe: imul r9, rax
    r9 = t263;

    // 0x1415aab02: mov rcx, r9
    rcx = v13697;

    // 0x1415aab05: shr rcx, 0x3c
    rcx = t264;

    // 0x1415aab09: mov r11, r9
    r11 = v13697;

    // 0x1415aab0c: shr r11, 0x20
    r11 = t265;

    // 0x1415aab10: shr r11, cl
    r11 = t266;

    // 0x1415aab13: xor r11, r9
    r11 = t267;

    // 0x1415aab16: imul r11, rax
    r11 = t268;

    // 0x1415aab1a: xor r11, rdi
    r11 = t269;

    // 0x1415aab24: add r8, rdx
    r8 = t270;

    // 0x1415aab27: mov rax, r11
    rax = v13737;

    // 0x1415aab2a: sub rax, r8
    rax = t271;

    // 0x1415aab37: add rdi, rax
    rdi = t272;

    // 0x1415aab3a: movzx eax, sil
    rax = t273;

    // 0x1415aab3e: and r10d, eax
    r10 = t274;

    // 0x1415aab41: mov r11, r10
    r11 = v13788;

    // 0x1415aab52: mov r14, qword ptr [rbp - 0x10]
    r14 = v12320;

    // 0x1415aab56: mov rsi, r14
    rsi = v13810;

    // 0x1415aab59: xor rsi, rdx
    rsi = v13808;

    // 0x1415aab60: mov rcx, rsi
    rcx = v13821;

    // 0x1415aab67: mov rax, rsi
    rax = v13821;

    // 0x1415aab7e: mov r9, r14
    r9 = v13810;

    // 0x1415aab81: xor r9, rsi
    r9 = v13857;

    // 0x1415aab88: mov rcx, r9
    rcx = v13868;

    // 0x1415aab8f: mov r10, r9
    r10 = v13868;

    // 0x1415aaba4: imul rdi, r11
    rdi = t275;

    // 0x1415aabbf: setne bl
    rbx = t276;

    // 0x1415aabcf: mov rsi, r14
    rsi = v13810;

    // 0x1415aabd2: xor rsi, rdx
    rsi = v13949;

    // 0x1415aabd9: mov rcx, rsi
    rcx = v13960;

    // 0x1415aabe0: mov r9, rsi
    r9 = v13960;

    // 0x1415aac1f: mov rsi, r14
    rsi = v13810;

    // 0x1415aac22: xor rsi, rdx
    rsi = v14043;

    // 0x1415aac29: mov rcx, rsi
    rcx = v14054;

    // 0x1415aac30: mov r9, rsi
    r9 = v14054;

    // 0x1415aac63: add rdi, r8
    rdi = t277;

    // 0x1415aac6b: mov rax, r15
    rax = v12868;

    // 0x1415aac7e: sub r10, rdi
    r10 = t278;

    // 0x1415aac85: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10328;

    // 0x1415aac92: lea rax, [rdi + r10]
    rax = v14136;

    // 0x1415aaca0: sub rbx, rax
    rbx = t279;

    // 0x1415aaca7: add rax, rbx
    rax = v14209;

    // 0x1415aacb4: sub r15, rax
    r15 = t280;

    // 0x1415aacc1: mov r11, qword ptr [rbp - 0x40]
    r11 = v10577;

    // 0x1415aacc5: mov rdx, r11
    rdx = v14245;

    // 0x1415aacc8: xor rdx, rax
    rdx = t281;

    // 0x1415aaccb: imul rdx, rax
    rdx = t282;

    // 0x1415aaccf: mov rcx, rdx
    rcx = v14256;

    // 0x1415aacd2: shr rcx, 0x3c
    rcx = t283;

    // 0x1415aacd6: mov r13, rdx
    r13 = v14256;

    // 0x1415aacd9: shr r13, 0x20
    r13 = t284;

    // 0x1415aacdd: shr r13, cl
    r13 = t285;

    // 0x1415aacea: mov r8, r11
    r8 = v14245;

    // 0x1415aaced: xor r8, rsi
    r8 = t286;

    // 0x1415aacf0: imul r8, rsi
    r8 = t287;

    // 0x1415aacf4: mov rcx, r8
    rcx = v14296;

    // 0x1415aacf7: shr rcx, 0x3c
    rcx = t288;

    // 0x1415aacfb: mov r9, r8
    r9 = v14296;

    // 0x1415aacfe: shr r9, 0x20
    r9 = t289;

    // 0x1415aad02: shr r9, cl
    r9 = t290;

    // 0x1415aad05: xor r13, rdx
    r13 = t291;

    // 0x1415aad08: imul r13, rax
    r13 = t292;

    // 0x1415aad0c: xor r9, r8
    r9 = t293;

    // 0x1415aad0f: imul r9, rsi
    r9 = t294;

    // 0x1415aad24: xor r9, r13
    r9 = t295;

    // 0x1415aad34: sete r12b
    r12 = t296;

    // 0x1415aad46: mov rdx, r11
    rdx = v14245;

    // 0x1415aad49: xor rdx, rax
    rdx = t297;

    // 0x1415aad4c: imul rdx, rax
    rdx = t298;

    // 0x1415aad50: mov rcx, rdx
    rcx = v14407;

    // 0x1415aad53: shr rcx, 0x3c
    rcx = t299;

    // 0x1415aad57: mov rsi, rdx
    rsi = v14407;

    // 0x1415aad5a: shr rsi, 0x20
    rsi = t300;

    // 0x1415aad5e: shr rsi, cl
    rsi = t301;

    // 0x1415aad61: xor rsi, rdx
    rsi = t302;

    // 0x1415aad64: imul rsi, rax
    rsi = t303;

    // 0x1415aad68: xor rsi, r13
    rsi = t304;

    // 0x1415aad78: sete r14b
    r14 = t305;

    // 0x1415aad8a: mov rsi, r11
    rsi = v14245;

    // 0x1415aad8d: xor rsi, rax
    rsi = t306;

    // 0x1415aad90: imul rsi, rax
    rsi = t307;

    // 0x1415aad94: mov rcx, rsi
    rcx = v14481;

    // 0x1415aad97: shr rcx, 0x3c
    rcx = t308;

    // 0x1415aad9b: mov r8, rsi
    r8 = v14481;

    // 0x1415aad9e: shr r8, 0x20
    r8 = t309;

    // 0x1415aada2: shr r8, cl
    r8 = t310;

    // 0x1415aada5: xor r8, rsi
    r8 = t311;

    // 0x1415aada8: imul r8, rax
    r8 = t312;

    // 0x1415aadac: xor r8, r13
    r8 = t313;

    // 0x1415aadbc: sete dl
    rdx = t314;

    // 0x1415aadcc: mov rsi, r11
    rsi = v14245;

    // 0x1415aadcf: xor rsi, rax
    rsi = t315;

    // 0x1415aadd2: imul rsi, rax
    rsi = t316;

    // 0x1415aadd6: mov rcx, rsi
    rcx = v14555;

    // 0x1415aadd9: shr rcx, 0x3c
    rcx = t317;

    // 0x1415aaddd: mov r9, rsi
    r9 = v14555;

    // 0x1415aade0: shr r9, 0x20
    r9 = t318;

    // 0x1415aade4: shr r9, cl
    r9 = t319;

    // 0x1415aade7: mov rcx, qword ptr [rbp - 0x70]
    rcx = v12169;

    // 0x1415aadeb: mov r8, qword ptr [rbp - 0x68]
    r8 = v12196;

    // 0x1415aadfa: xor r9, rsi
    r9 = t320;

    // 0x1415aadfd: imul r9, rax
    r9 = t321;

    // 0x1415aae01: xor r9, r13
    r9 = t322;

    // 0x1415aae08: mov rax, r9
    rax = v14612;

    // 0x1415aae0b: sub rax, rdi
    rax = t323;

    // 0x1415aae0e: sub rax, r10
    rax = v14632;

    // 0x1415aae11: sub rax, rbx
    rax = v14640;

    // 0x1415aae14: sub rax, r15
    rax = v14648;

    // 0x1415aae21: add rcx, rax
    rcx = t324;

    // 0x1415aae24: add rdi, qword ptr [rbp - 0xd8]
    rdi = t325;

    // 0x1415aae2b: add rdi, r10
    rdi = v14674;

    // 0x1415aae2e: add rdi, rbx
    rdi = v14682;

    // 0x1415aae31: add rdi, r15
    rdi = v14690;

    // 0x1415aae3e: add rsi, rdi
    rsi = t326;

    // 0x1415aae41: and r14b, r12b
    r14 = t327;

    // 0x1415aae44: and r14b, dl
    r14 = t328;

    // 0x1415aae47: movzx edi, r14b
    rdi = t329;

    // 0x1415aae52: mov r11, rdi
    r11 = v14734;

    // 0x1415aae55: add rsi, rcx
    rsi = v14708;

    // 0x1415aae66: mov rsi, qword ptr [rbp - 0x88]
    rsi = v10542;

    // 0x1415aae6d: imul rdi, rsi
    rdi = t330;

    // 0x1415aae7b: mov rcx, rsi
    rcx = v14768;

    // 0x1415aae7e: imul rcx, rax
    rcx = t331;

    // 0x1415aae85: imul rax, rsi
    rax = t332;

    // 0x1415aae89: mov rsi, qword ptr [rbp - 0x10]
    rsi = v12320;

    // 0x1415aae8d: add rsi, rcx
    rsi = v14778;

    // 0x1415aae90: mov r9, qword ptr [rbp - 0x20]
    r9 = v13788;

    // 0x1415aae94: or r9, qword ptr [rbp - 0x18]
    r9 = t333;

    // 0x1415aae98: imul rsi, r9
    rsi = t334;

    // 0x1415aae9c: mov r12, r9
    r12 = v14805;

    // 0x1415aaea3: add rdi, rsi
    rdi = t335;

    // 0x1415aaea6: sub rcx, rsi
    rcx = t336;

    // 0x1415aaea9: lea rdx, [rcx + r8]
    rdx = v14837;

    // 0x1415aaead: mov r14, qword ptr [rbp - 0x48]
    r14 = v14155;

    // 0x1415aaeb5: add rsi, rdx
    rsi = v14812;

    // 0x1415aaeb8: sub rax, rsi
    rax = t337;

    // 0x1415aaebb: mov r9, rax
    r9 = v14861;

    // 0x1415aaebe: mov rbx, qword ptr [rbp - 0x38]
    rbx = v14196;

    // 0x1415aaec6: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v10590;

    // 0x1415aaecd: add rcx, rsi
    rcx = t338;

    // 0x1415aaed0: sub rcx, r9
    rcx = v14879;

    // 0x1415aaed3: sub rcx, rdx
    rcx = v14887;

    // 0x1415aaed6: add rdx, rdi
    rdx = v14829;

    // 0x1415aaed9: sub rax, r9
    rax = v14861;

    // 0x1415aaedc: add rdx, r9
    rdx = v14903;

    // 0x1415aaedf: mov r15, qword ptr [rbp - 0x30]
    r15 = v14356;

    // 0x1415aaee7: sub rax, rcx
    rax = v14911;

    // 0x1415aaeea: add rdx, rcx
    rdx = v14919;

    // 0x1415aaef1: mov r13, r11
    r13 = v14745;

    // 0x1415aaef8: add rdx, rax
    rdx = v14941;

    // 0x1415aaf0c: mov r10, qword ptr [rbp - 0x58]
    r10 = v10061;

    // 0x1415aaf30: imul rax, r12
    rax = t339;

    // 0x1415aaf34: add rax, rcx
    rax = t340;

    // 0x1415aaf44: mov rdi, rcx
    rdi = v15037;

    // 0x1415aaf47: sub rdi, rax
    rdi = t341;

    // 0x1415aaf54: add r9, rdi
    r9 = t342;

    // 0x1415aaf5b: mov rdi, qword ptr [rbp - 0x60]
    rdi = v10555;

    // 0x1415aaf5f: sub rdi, rax
    rdi = t343;

    // 0x1415aaf62: sub rdi, r9
    rdi = v15070;

    // 0x1415aaf65: mov r11, rdi
    r11 = v15078;

    // 0x1415aaf72: add rdi, r11
    rdi = t344;

    // 0x1415aaf75: add r9, rax
    r9 = v15027;

    // 0x1415aaf82: add r8, r9
    r8 = t345;

    // 0x1415aaf85: or r13, r15
    r13 = v14927;

    // 0x1415aaf88: mov r15, r13
    r15 = v15116;

    // 0x1415aaf92: mov r12, rbx
    r12 = v14871;

    // 0x1415aaf95: or r15, rbx
    r15 = v14871;

    // 0x1415aafa0: add r8, rdi
    r8 = v15108;

    // 0x1415aafaa: mov rax, qword ptr [rbp - 0xf8]
    rax = v13664;

    // 0x1415aafb1: or rax, qword ptr [rbp - 0x100]
    rax = t346;

    // 0x1415aafc6: imul r11, rsi
    r11 = t347;

    // 0x1415aafca: or rax, qword ptr [rbp - 0x108]
    rax = t348;

    // 0x1415aafd1: setne al
    rax = t349;

    // 0x1415aafd4: or al, byte ptr [rbp - 7]
    rax = t349;

    // 0x1415aafd7: movzx edi, al
    rdi = t350;

    // 0x1415aafda: or rdi, r14
    rdi = v15214;

    // 0x1415aafdd: imul rdi, rsi
    rdi = t351;

    // 0x1415aafeb: mov rax, rdi
    rax = v15223;

    // 0x1415aafee: imul rax, rbx
    rax = t352;

    // 0x1415aaff2: add rax, r11
    rax = t353;

    // 0x1415aaff5: imul rdi, r9
    rdi = t354;

    // 0x1415ab000: mov r11, rsi
    r11 = v14877;

    // 0x1415ab003: sub r11, r9
    r11 = v15249;

    // 0x1415ab00a: imul r9, r11
    r9 = t355;

    // 0x1415ab00e: imul rsi, rbx
    rsi = t356;

    // 0x1415ab012: add r9, rdi
    r9 = t357;

    // 0x1415ab015: add rsi, rdi
    rsi = t358;

    // 0x1415ab01c: mov r8, r12
    r8 = v15136;

    // 0x1415ab01f: add rax, r9
    rax = v15235;

    // 0x1415ab022: sub rsi, r9
    rsi = v15277;

    // 0x1415ab029: add rsi, rax
    rsi = v15291;

    // 0x1415ab033: mov rdi, qword ptr [rbp - 0x10]
    rdi = v14805;

    // 0x1415ab037: or r15, rdi
    r15 = v15330;

    // 0x1415ab03a: or r15, r14
    r15 = v15332;

    // 0x1415ab03d: imul r15, qword ptr [rbp - 0x80]
    r15 = t359;

    // 0x1415ab042: add r15, qword ptr [rbp - 0x148]
    r15 = t360;

    // 0x1415ab056: mov rax, qword ptr [rbp - 0x178]
    rax = v10618;

    // 0x1415ab06a: mov rsi, qword ptr [rbp - 0x98]
    rsi = v10605;

    // 0x1415ab084: mov al, byte ptr [rbp - 2]
    rax = t361;

    // 0x1415ab087: and al, byte ptr [rbp - 1]
    rax = t362;

    // 0x1415ab08a: and al, byte ptr [rbp - 3]
    rax = t363;

    // 0x1415ab08d: mov edx, eax
    rdx = t364;

    // 0x1415ab092: mov rax, qword ptr [rbp - 0x28]
    rax = v10429;

    // 0x1415ab099: movzx edx, dl
    rdx = t365;

    // 0x1415ab09e: mov r10, rdx
    r10 = v15441;

    // 0x1415ab0b4: or r11, r8
    r11 = v15289;

    // 0x1415ab0b7: mov rax, r11
    rax = v15486;

    // 0x1415ab0ba: mov r14, qword ptr [rbp - 0x18]
    r14 = v13545;

    // 0x1415ab0be: or rax, r14
    rax = v15495;

    // 0x1415ab0c1: or rax, r10
    rax = v15497;

    // 0x1415ab0c4: mov rbx, qword ptr [rbp - 0x20]
    rbx = v13788;

    // 0x1415ab0c8: or rax, rbx
    rax = t366;

    // 0x1415ab0cb: or rax, rdx
    rax = v15513;

    // 0x1415ab0d2: mul r12
    rax = t367;
    rdx = t368;

    // 0x1415ab0d5: add rdx, rsi
    rdx = v15532;

    // 0x1415ab0d8: add rax, r9
    rax = t369;

    // 0x1415ab0db: adc rdx, r13
    rdx = t370;

    // 0x1415ab0e8: add rsi, rax
    rsi = t371;

    // 0x1415ab0f9: adc rax, rdx
    rax = t372;

    // 0x1415ab103: mov rax, qword ptr [rbp - 0xb8]
    rax = v10631;

    // 0x1415ab10a: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v14588;

    // 0x1415ab111: sub rdx, rax
    rdx = t373;

    // 0x1415ab114: imul rdx, rdi
    rdx = t374;

    // 0x1415ab118: sub rcx, rax
    rcx = t375;

    // 0x1415ab11b: sub rcx, rdx
    rcx = t376;

    // 0x1415ab11e: mov rsi, rdx
    rsi = v15614;

    // 0x1415ab12b: add rdx, rcx
    rdx = t377;

    // 0x1415ab12e: mov r10, qword ptr [rbp - 0x48]
    r10 = v14155;

    // 0x1415ab136: add rdx, rsi
    rdx = v15634;

    // 0x1415ab139: add rax, rdx
    rax = t378;

    // 0x1415ab13c: neg rdx
    rdx = t379;

    // 0x1415ab13f: mov r13, qword ptr [rbp - 0x60]
    r13 = v15138;

    // 0x1415ab147: add rdx, rax
    rdx = v15660;

    // 0x1415ab154: mov rax, qword ptr [rbp - 0xc0]
    rax = v10315;

    // 0x1415ab15b: mov r8, rax
    r8 = v15692;

    // 0x1415ab162: mov rdi, qword ptr [rbp - 0x150]
    rdi = v12276;

    // 0x1415ab16d: mov rsi, qword ptr [rbp - 0x160]
    rsi = v12057;

    // 0x1415ab174: add rsi, r8
    rsi = v15709;

    // 0x1415ab188: imul rsi, r14
    rsi = v15719;

    // 0x1415ab18c: add r9, rsi
    r9 = v15733;

    // 0x1415ab19c: mov r12, rcx
    r12 = v15756;

    // 0x1415ab19f: imul r12, rbx
    r12 = t380;

    // 0x1415ab1a3: sub r8, r12
    r8 = t381;

    // 0x1415ab1a6: add r8, qword ptr [rbp - 0x130]
    r8 = t382;

    // 0x1415ab1ad: add r9, r12
    r9 = t383;

    // 0x1415ab1b0: sub rcx, r12
    rcx = t384;

    // 0x1415ab1b7: add r9, r8
    r9 = v15794;

    // 0x1415ab1ba: sub rcx, r8
    rcx = v15802;

    // 0x1415ab1c1: add rcx, r9
    rcx = v15814;

    // 0x1415ab1c4: mov rsi, qword ptr [rbp - 0x58]
    rsi = v10061;

    // 0x1415ab1d2: mov rsi, qword ptr [rbp - 0x180]
    rsi = v10672;

    // 0x1415ab1d9: sub rsi, rax
    rsi = v15855;

    // 0x1415ab1e4: or r8, qword ptr [rbp - 0x40]
    r8 = v15867;

    // 0x1415ab1e8: imul r8, rsi
    r8 = v15857;

    // 0x1415ab1ec: add r8, rax
    r8 = v15881;

    // 0x1415ab1fd: mov r12, qword ptr [rbp - 0x158]
    r12 = v12337;

    // 0x1415ab208: mov rsi, qword ptr [rbp - 0x188]
    rsi = v10685;

    // 0x1415ab20f: sub r12, rsi
    r12 = v15897;

    // 0x1415ab216: sub r9, rsi
    r9 = v15899;

    // 0x1415ab219: sub r9, r12
    r9 = v15917;

    // 0x1415ab220: add r9, r12
    r9 = v15913;

    // 0x1415ab22b: sub rsi, r9
    rsi = v15947;

    // 0x1415ab231: mov rax, r9
    rax = v15959;

    // 0x1415ab238: add r12, rax
    r12 = v15969;

    // 0x1415ab23b: sub rsi, rax
    rsi = v15951;

    // 0x1415ab23e: sub r9, rax
    r9 = v15959;

    // 0x1415ab246: add r12, rsi
    r12 = v15997;

    // 0x1415ab249: sub r9, rsi
    r9 = v15989;

    // 0x1415ab254: add r9, r12
    r9 = v16001;

    // 0x1415ab261: mov rdi, qword ptr [rbp - 0x190]
    rdi = v10711;

    // 0x1415ab270: mov rsi, qword ptr [rbp - 0x198]
    rsi = v10698;

    // 0x1415ab284: mov rbx, qword ptr [rbp - 0x90]
    rbx = v11942;

    // 0x1415ab28b: mov r14, qword ptr [rbp - 0x140]
    r14 = v12930;

    // 0x1415ab298: mov rbx, qword ptr [rbp - 0x110]
    rbx = v14112;

    // 0x1415ab2a6: mov rbx, qword ptr [rbp - 0x168]
    rbx = v10020;

    // 0x1415ab2ad: mov r14, qword ptr [rbp - 0x68]
    r14 = v14747;

    // 0x1415ab2b4: mov r10, qword ptr [rbp - 0x88]
    r10 = v14966;

    // 0x1415ab2bf: mov r10, qword ptr [rbp - 0xf0]
    r10 = v15160;

    // 0x1415ab2ca: mov r10, qword ptr [rbp - 0xa0]
    r10 = v15311;

    // 0x1415ab2df: mov r10, qword ptr [rbp - 0x98]
    r10 = v15583;

    // 0x1415ab2ed: mov r10, qword ptr [rbp - 0x50]
    r10 = v15562;

    // 0x1415ab310: mov rcx, qword ptr [rbp - 0x118]
    rcx = v14024;

    // 0x1415ab319: mov rax, qword ptr [rbp - 0xc8]
    rax = v10201;

    // 0x1415ab320: or rax, r11
    rax = v16223;

    // 0x1415ab323: or rax, qword ptr [rbp - 0x28]
    rax = v16225;

    // 0x1415ab327: or rax, rcx
    rax = v16232;

    // 0x1415ab32a: imul rsi, rax
    rsi = v16047;

    // 0x1415ab32e: mul rdi
    rax = v16035;

    // 0x1415ab331: add rdx, rsi
    rdx = v16246;

    // 0x1415ab36a: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v10113;

    // 0x1415ab374: imul rdx, qword ptr [rbp - 0x10]
    rdx = t385;

    // 0x1415ab379: mov rdi, rdx
    rdi = v16341;

    // 0x1415ab38d: add rcx, rdi
    rcx = t386;

    // 0x1415ab390: mov rsi, qword ptr [rbp - 0x170]
    rsi = v11270;

    // 0x1415ab397: sub rsi, rcx
    rsi = t387;

    // 0x1415ab39a: add rdx, rsi
    rdx = t388;

    // 0x1415ab3a4: sub rax, rdi
    rax = t389;

    // 0x1415ab3a7: mov r10, qword ptr [rbp - 0x48]
    r10 = v14155;

    // 0x1415ab3af: sub rax, rdx
    rax = v16391;

    // 0x1415ab3b7: add rdx, rcx
    rdx = v16357;

    // 0x1415ab3c4: add rcx, rdx
    rcx = t390;

    // 0x1415ab3c7: add rcx, rax
    rcx = v16427;

    // 0x1415ab3db: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v10529;

    // 0x1415ab3e5: add rax, qword ptr [rbp - 0x128]
    rax = t391;

    // 0x1415ab3ec: mov r8, qword ptr [rbp - 0x20]
    r8 = v13788;

    // 0x1415ab3f0: imul rax, r8
    rax = t392;

    // 0x1415ab401: sub rdx, rax
    rdx = t393;

    // 0x1415ab40e: add rsi, rdx
    rsi = t394;

    // 0x1415ab411: add rdx, qword ptr [rbp - 0x70]
    rdx = t395;

    // 0x1415ab415: mov r9, qword ptr [rbp - 0x38]
    r9 = v14196;

    // 0x1415ab41d: sub rdx, rsi
    rdx = v16508;

    // 0x1415ab42a: add rdi, rdx
    rdi = t396;

    // 0x1415ab42d: add rsi, rax
    rsi = v16476;

    // 0x1415ab43a: add rax, rsi
    rax = t397;

    // 0x1415ab43d: mov r11, qword ptr [rbp - 0x40]
    r11 = v14745;

    // 0x1415ab445: add rax, rdi
    rax = v16550;

    // 0x1415ab44f: add rcx, qword ptr [rbp - 0x78]
    rcx = t398;

    // 0x1415ab464: mov rcx, qword ptr [rbp - 0x138]
    rcx = v13308;

    // 0x1415ab46b: imul rax, rcx
    rax = t399;

    // 0x1415ab479: imul rsi, rcx
    rsi = t400;

    // 0x1415ab487: add rcx, rsi
    rcx = t401;

    // 0x1415ab48a: imul rcx, qword ptr [rbp - 0x18]
    rcx = v16618;

    // 0x1415ab48f: sub rsi, rcx
    rsi = t402;

    // 0x1415ab49c: lea rdi, [rsi + rdx]
    rdi = t403;

    // 0x1415ab4a0: imul rdi, r8
    rdi = t404;

    // 0x1415ab4a4: sub rsi, rdi
    rsi = t405;

    // 0x1415ab4b1: add r8, rsi
    r8 = t406;

    // 0x1415ab4b8: sub rsi, r8
    rsi = v16646;

    // 0x1415ab4bb: add rdx, rsi
    rdx = t407;

    // 0x1415ab4c2: sub rsi, rdx
    rsi = v16668;

    // 0x1415ab4cf: add r9, rsi
    r9 = t408;

    // 0x1415ab4d7: sub rsi, r9
    rsi = v16688;

    // 0x1415ab4e4: add r10, rsi
    r10 = t409;

    // 0x1415ab4eb: add rax, qword ptr [rbp - 0xd0]
    rax = t410;

    // 0x1415ab4f2: add rax, rcx
    rax = t411;

    // 0x1415ab4f5: add rax, rdi
    rax = t412;

    // 0x1415ab4f8: add rax, r8
    rax = v16748;

    // 0x1415ab4fb: add rax, rdx
    rax = v16756;

    // 0x1415ab4fe: add rax, r9
    rax = v16764;

    // 0x1415ab501: add rax, r10
    rax = v16772;

    // 0x1415ab504: add rax, r14
    rax = t413;

    // 0x1415ab511: add rcx, rax
    rcx = t414;

    // 0x1415ab514: mov r12, rbx
    r12 = v16088;

    // 0x1415ab51e: pop rbp
    rbp = v10030;

    // 0x14049681f: mov rsp, r12
    rsp = v16806;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v16103;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v16116;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8610;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v16129;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = t415;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v15682;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15834;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9084;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v15885;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v16021;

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
    rdx = v16435;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14049682f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t416;
    *(uint8_t*)0x7fff001fee4e = t417;
    *(uint8_t*)0x7fff001fee4d = t418;
    *(uint8_t*)0x7fff001fee4c = t419;
    *(uint8_t*)0x7fff001fee4b = t420;
    *(uint8_t*)0x7fff001fee4a = t421;
    *(uint8_t*)0x7fff001fee49 = t422;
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
    *(uint8_t*)0x7fff001fee77 = t423;
    *(uint8_t*)0x7fff001fee76 = t424;
    *(uint8_t*)0x7fff001fee75 = t425;
    *(uint8_t*)0x7fff001fee74 = t426;
    *(uint8_t*)0x7fff001fee73 = t427;
    *(uint8_t*)0x7fff001fee72 = t428;
    *(uint8_t*)0x7fff001fee71 = t429;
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
    *(uint8_t*)0x7fff001fee97 = t430;
    *(uint8_t*)0x7fff001fee96 = t431;
    *(uint8_t*)0x7fff001fee95 = t432;
    *(uint8_t*)0x7fff001fee94 = t433;
    *(uint8_t*)0x7fff001fee93 = t434;
    *(uint8_t*)0x7fff001fee92 = t435;
    *(uint8_t*)0x7fff001fee91 = t436;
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
    *(uint8_t*)0x7fff001feecf = t437;
    *(uint8_t*)0x7fff001feece = t438;
    *(uint8_t*)0x7fff001feecd = t439;
    *(uint8_t*)0x7fff001feecc = t440;
    *(uint8_t*)0x7fff001feecb = t441;
    *(uint8_t*)0x7fff001feeca = t442;
    *(uint8_t*)0x7fff001feec9 = t443;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t444;
    *(uint8_t*)0x7fff001fee26 = t445;
    *(uint8_t*)0x7fff001fee25 = t446;
    *(uint8_t*)0x7fff001fee24 = t447;
    *(uint8_t*)0x7fff001fee23 = t448;
    *(uint8_t*)0x7fff001fee22 = t449;
    *(uint8_t*)0x7fff001fee21 = t450;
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
    *(uint8_t*)0x7fff001fef2f = t451;
    *(uint8_t*)0x7fff001fef2e = t452;
    *(uint8_t*)0x7fff001fef2d = t453;
    *(uint8_t*)0x7fff001fef2c = t454;
    *(uint8_t*)0x7fff001fef2b = t455;
    *(uint8_t*)0x7fff001fef2a = t456;
    *(uint8_t*)0x7fff001fef29 = t457;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t458;
    *(uint8_t*)0x7fff001fef3e = t459;
    *(uint8_t*)0x7fff001fef3d = t460;
    *(uint8_t*)0x7fff001fef3c = t461;
    *(uint8_t*)0x7fff001fef3b = t462;
    *(uint8_t*)0x7fff001fef3a = t463;
    *(uint8_t*)0x7fff001fef39 = t464;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t465;
    *(uint8_t*)0x7fff001fef46 = t466;
    *(uint8_t*)0x7fff001fef45 = t467;
    *(uint8_t*)0x7fff001fef44 = t468;
    *(uint8_t*)0x7fff001fef43 = t469;
    *(uint8_t*)0x7fff001fef42 = t470;
    *(uint8_t*)0x7fff001fef41 = t471;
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
    *(uint8_t*)0x7fff001fef67 = t472;
    *(uint8_t*)0x7fff001fef66 = t473;
    *(uint8_t*)0x7fff001fef65 = t474;
    *(uint8_t*)0x7fff001fef64 = t475;
    *(uint8_t*)0x7fff001fef63 = t476;
    *(uint8_t*)0x7fff001fef62 = t477;
    *(uint8_t*)0x7fff001fef61 = t478;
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
    *(uint8_t*)0x7fff001fef97 = t479;
    *(uint8_t*)0x7fff001fef96 = t480;
    *(uint8_t*)0x7fff001fef95 = t481;
    *(uint8_t*)0x7fff001fef94 = t482;
    *(uint8_t*)0x7fff001fef93 = t483;
    *(uint8_t*)0x7fff001fef92 = t484;
    *(uint8_t*)0x7fff001fef91 = t485;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t486;
    *(uint8_t*)0x7fff001fef9e = t487;
    *(uint8_t*)0x7fff001fef9d = t488;
    *(uint8_t*)0x7fff001fef9c = t489;
    *(uint8_t*)0x7fff001fef9b = t490;
    *(uint8_t*)0x7fff001fef9a = t491;
    *(uint8_t*)0x7fff001fef99 = t492;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t493;
    *(uint8_t*)0x7fff001fefb6 = t494;
    *(uint8_t*)0x7fff001fefb5 = t495;
    *(uint8_t*)0x7fff001fefb4 = t496;
    *(uint8_t*)0x7fff001fefb3 = t497;
    *(uint8_t*)0x7fff001fefb2 = t498;
    *(uint8_t*)0x7fff001fefb1 = t499;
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

    // 0x140439681: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140ff27ef: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140ff2800: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141246dd2: push rbp
    *(uint8_t*)0x7fff001fee37 = t472;
    *(uint8_t*)0x7fff001fee36 = t473;
    *(uint8_t*)0x7fff001fee35 = t474;
    *(uint8_t*)0x7fff001fee34 = t475;
    *(uint8_t*)0x7fff001fee33 = t476;
    *(uint8_t*)0x7fff001fee32 = t477;
    *(uint8_t*)0x7fff001fee31 = t478;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141246e26: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x141246e3a: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xf1f4f89747942da1;

    // 0x141246e41: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v2872;

    // 0x141246e54: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xf1f4f89747942da2;

    // 0x141246e68: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v2906;

    // 0x141246ea4: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t500;
    *(uint8_t*)0x7fff001fedb6 = t501;
    *(uint8_t*)0x7fff001fedb5 = t502;
    *(uint8_t*)0x7fff001fedb4 = t503;
    *(uint8_t*)0x7fff001fedb3 = t504;
    *(uint8_t*)0x7fff001fedb2 = t505;
    *(uint8_t*)0x7fff001fedb1 = t506;
    *(uint64_t*)0x7fff001fedb0 = v2992;

    // 0x141246ed2: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t507;
    *(uint8_t*)0x7fff001fec9e = t508;
    *(uint8_t*)0x7fff001fec9d = t509;
    *(uint8_t*)0x7fff001fec9c = t510;
    *(uint8_t*)0x7fff001fec9b = t511;
    *(uint8_t*)0x7fff001fec9a = t512;
    *(uint8_t*)0x7fff001fec99 = t513;
    *(uint64_t*)0x7fff001fec98 = v3027;

    // 0x141246efb: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v2809;

    // 0x141246f1c: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2961;

    // 0x141246f2c: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x90685073473ab218;

    // 0x141246f33: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3149;

    // 0x141246f43: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x141246f5c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t514;
    *(uint8_t*)0x7fff001fed8e = t515;
    *(uint8_t*)0x7fff001fed8d = t516;
    *(uint8_t*)0x7fff001fed8c = t517;
    *(uint8_t*)0x7fff001fed8b = t518;
    *(uint8_t*)0x7fff001fed8a = t519;
    *(uint8_t*)0x7fff001fed89 = t520;
    *(uint64_t*)0x7fff001fed88 = v3227;

    // 0x141246f6c: mov qword ptr [rbp - 0xe8], r13
    *(uint64_t*)0x7fff001fed48 = v2794;

    // 0x141246f78: mov dword ptr [rbp - 0xd0], edx
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x141246f7e: mov qword ptr [rbp - 0x100], r12
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x141246f8c: mov dword ptr [rbp - 0xcc], ecx
    *(uint32_t*)0x7fff001fed64 = 0x61;

    // 0x141246f92: sub r12d, eax
    *(bytes<0>*)<sym> = t521;

    // 0x141246f99: add r12d, eax
    *(bytes<0>*)<sym> = t522;

    // 0x141246fac: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v2973;

    // 0x141246fbd: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3351;

    // 0x14124706c: cmp r8, rax
    *(bytes<0>*)<sym> = t523;

    // 0x141247072: mov qword ptr [rbp - 0x168], rdx
    *(uint64_t*)0x7fff001fecc8 = v3562;

    // 0x14124707c: mov dword ptr [rbp - 0x1c], ecx
    *(uint8_t*)0x7fff001fee14 = t524;
    *(uint32_t*)0x7fff001fee14 = t525;

    // 0x1412470ae: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v3626;

    // 0x1412470b9: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t526;
    *(uint8_t*)0x7fff001fecee = t527;
    *(uint8_t*)0x7fff001feced = t528;
    *(uint8_t*)0x7fff001fecec = t529;
    *(uint8_t*)0x7fff001feceb = t530;
    *(uint8_t*)0x7fff001fecea = t531;
    *(uint8_t*)0x7fff001fece9 = t532;
    *(uint64_t*)0x7fff001fece8 = v3639;

    // 0x1412470c4: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t533;
    *(uint8_t*)0x7fff001fecc6 = t534;
    *(uint8_t*)0x7fff001fecc5 = t535;
    *(uint8_t*)0x7fff001fecc4 = t536;
    *(uint8_t*)0x7fff001fecc3 = t537;
    *(uint8_t*)0x7fff001fecc2 = t538;
    *(uint8_t*)0x7fff001fecc1 = t539;
    *(uint64_t*)0x7fff001fecc0 = v3652;

    // 0x1412470cf: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3665;

    // 0x1412470d7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t540;
    *(uint8_t*)0x7fff001fee1e = t541;
    *(uint8_t*)0x7fff001fee1d = t542;
    *(uint8_t*)0x7fff001fee1c = t543;
    *(uint8_t*)0x7fff001fee1b = t544;
    *(uint8_t*)0x7fff001fee1a = t545;
    *(uint8_t*)0x7fff001fee19 = t546;
    *(uint64_t*)0x7fff001fee18 = v3678;

    // 0x1412470e2: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t547;
    *(uint8_t*)0x7fff001fecbe = t548;
    *(uint8_t*)0x7fff001fecbd = t549;
    *(uint8_t*)0x7fff001fecbc = t550;
    *(uint8_t*)0x7fff001fecbb = t551;
    *(uint8_t*)0x7fff001fecba = t552;
    *(uint8_t*)0x7fff001fecb9 = t553;
    *(uint64_t*)0x7fff001fecb8 = v3691;

    // 0x1412470f0: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3704;

    // 0x1412470fe: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t554;
    *(uint8_t*)0x7fff001fee0e = t555;
    *(uint8_t*)0x7fff001fee0d = t556;
    *(uint8_t*)0x7fff001fee0c = t557;
    *(uint8_t*)0x7fff001fee0b = t558;
    *(uint8_t*)0x7fff001fee0a = t559;
    *(uint8_t*)0x7fff001fee09 = t560;
    *(uint64_t*)0x7fff001fee08 = v3717;

    // 0x141247109: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v3730;

    // 0x141247117: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t561;
    *(uint8_t*)0x7fff001fed86 = t562;
    *(uint8_t*)0x7fff001fed85 = t563;
    *(uint8_t*)0x7fff001fed84 = t564;
    *(uint8_t*)0x7fff001fed83 = t565;
    *(uint8_t*)0x7fff001fed82 = t566;
    *(uint8_t*)0x7fff001fed81 = t567;
    *(uint64_t*)0x7fff001fed80 = v3743;

    // 0x141247125: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t568;
    *(uint8_t*)0x7fff001fecd6 = t569;
    *(uint8_t*)0x7fff001fecd5 = t570;
    *(uint8_t*)0x7fff001fecd4 = t571;
    *(uint8_t*)0x7fff001fecd3 = t572;
    *(uint8_t*)0x7fff001fecd2 = t573;
    *(uint8_t*)0x7fff001fecd1 = t574;
    *(uint64_t*)0x7fff001fecd0 = v3756;

    // 0x141247133: mov qword ptr [rbp - 0x190], rcx
    *(uint64_t*)0x7fff001feca0 = v3769;

    // 0x141247141: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v3782;

    // 0x141247159: mov dword ptr [rcx + r10], ebx
    *(uint8_t*)0x7fff001ff11b = t575;
    *(uint8_t*)0x7fff001ff11a = t576;
    *(uint8_t*)0x7fff001ff119 = t577;
    *(uint8_t*)0x7fff001ff118 = t578;
    *(uint32_t*)0x7fff001ff118 = t579;

    // 0x141247164: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t580;
    *(uint8_t*)0x7fff001fedd6 = t581;
    *(uint8_t*)0x7fff001fedd5 = t582;
    *(uint8_t*)0x7fff001fedd4 = t583;
    *(uint8_t*)0x7fff001fedd3 = t584;
    *(uint8_t*)0x7fff001fedd2 = t585;
    *(uint8_t*)0x7fff001fedd1 = t586;
    *(uint64_t*)0x7fff001fedd0 = v3536;

    // 0x14124717a: cmp rax, rcx
    *(bytes<0>*)<sym> = t587;

    // 0x141247181: mov qword ptr [rbp - 0x158], r8
    *(uint64_t*)0x7fff001fecd8 = v3859;

    // 0x1412471ba: mov word ptr [rcx + r14], r12w
    *(uint8_t*)0x7fff001ff11d = t588;
    *(uint8_t*)0x7fff001ff11c = t589;
    *(uint16_t*)0x7fff001ff11c = t590;

    // 0x1412471bf: mov ecx, dword ptr [rbp - 0x1c]
    *(bytes<0>*)<sym> = t525;

    // 0x1412471c2: and ecx, edx
    *(bytes<0>*)<sym> = t591;

    // 0x1412471c4: mov dword ptr [rbp - 0x1c], ecx
    *(uint8_t*)0x7fff001fee17 = t592;
    *(uint8_t*)0x7fff001fee16 = t593;
    *(uint8_t*)0x7fff001fee15 = t594;
    *(uint8_t*)0x7fff001fee14 = t595;
    *(uint32_t*)0x7fff001fee14 = v3924;

    // 0x1412471dd: cmp r9, rax
    *(bytes<0>*)<sym> = t596;

    // 0x1412471e3: mov qword ptr [rbp - 0x150], rdx
    *(uint64_t*)0x7fff001fece0 = v3974;

    // 0x1412471f2: mov dword ptr [rbp - 0xc8], edx
    *(uint32_t*)0x7fff001fed68 = t597;

    // 0x1412471fa: and eax, edx
    *(bytes<0>*)<sym> = t598;

    // 0x1412471fc: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t599;
    *(uint8_t*)0x7fff001fee06 = t600;
    *(uint8_t*)0x7fff001fee05 = t601;
    *(uint8_t*)0x7fff001fee04 = t602;
    *(uint8_t*)0x7fff001fee03 = t603;
    *(uint8_t*)0x7fff001fee02 = t604;
    *(uint8_t*)0x7fff001fee01 = t605;
    *(uint64_t*)0x7fff001fee00 = v4001;

    // 0x141247257: sub eax, ecx
    *(bytes<0>*)<sym> = t606;

    // 0x141247259: add eax, 0xffffaf48
    *(bytes<0>*)<sym> = t607;

    // 0x141247262: add eax, ecx
    *(bytes<0>*)<sym> = t608;

    // 0x14124726e: mov word ptr [rcx + r13], ax
    *(uint8_t*)0x7fff001ff11f = t609;
    *(uint8_t*)0x7fff001ff11e = t610;
    *(uint16_t*)0x7fff001ff11e = t611;

    // 0x141247300: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint64_t*)0x7fff001ff120 = v4256;

    // 0x141247360: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x7f;
    *(uint8_t*)0x7fff001ff12c = 0xff;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x1f;
    *(uint8_t*)0x7fff001ff129 = 0xf0;
    *(uint64_t*)0x7fff001ff128 = v4428;

    // 0x1412473d3: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001ff167 = 0x0;
    *(uint8_t*)0x7fff001ff166 = 0x0;
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint8_t*)0x7fff001ff160 = 0x0;
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint128_t*)0x7fff001ff158 = 0x0;

    // 0x141247428: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001ff19b = 0x0;
    *(uint8_t*)0x7fff001ff19a = 0x0;
    *(uint8_t*)0x7fff001ff199 = 0x60;
    *(uint8_t*)0x7fff001ff198 = 0x4;
    *(uint32_t*)0x7fff001ff198 = 0x6004;

    // 0x14124743b: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4692;

    // 0x1412474c9: mov dword ptr [rcx + rax], r9d
    *(uint8_t*)0x7fff001ff19f = t612;
    *(uint8_t*)0x7fff001ff19e = t613;
    *(uint8_t*)0x7fff001ff19d = t614;
    *(uint8_t*)0x7fff001ff19c = t615;
    *(uint32_t*)0x7fff001ff19c = t616;

    // 0x14124754d: sub ecx, edx
    *(bytes<0>*)<sym> = t617;

    // 0x141247555: add ecx, edx
    *(bytes<0>*)<sym> = t618;

    // 0x141247561: mov word ptr [rdx + rax], cx
    *(uint8_t*)0x7fff001ff1a1 = t619;
    *(uint8_t*)0x7fff001ff1a0 = t620;
    *(uint16_t*)0x7fff001ff1a0 = t621;

    // 0x1412475e5: sub ecx, edx
    *(bytes<0>*)<sym> = t622;

    // 0x1412475f7: mov word ptr [rdx + rax], cx
    *(uint8_t*)0x7fff001ff1a3 = 0x4;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint16_t*)0x7fff001ff1a2 = 0x400;

    // 0x14124764b: mov qword ptr [rax + rdx], r15
    *(uint8_t*)0x7fff001fed27 = t623;
    *(uint8_t*)0x7fff001fed26 = t624;
    *(uint8_t*)0x7fff001fed25 = t625;
    *(uint8_t*)0x7fff001fed24 = t626;
    *(uint8_t*)0x7fff001fed23 = t627;
    *(uint8_t*)0x7fff001fed22 = t628;
    *(uint8_t*)0x7fff001fed21 = t629;
    *(uint64_t*)0x7fff001fed20 = v5351;

    // 0x1412476a1: mov qword ptr [rax + rdx], rsi
    *(uint64_t*)0x7fff001fed20 = v5412;

    // 0x1412476e6: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v5321;

    // 0x1412476f4: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v5310;

    // 0x1412476fb: mov qword ptr [rax + rdx], rsi
    *(uint64_t*)0x7fff001fed20 = v5503;

    // 0x1412477ac: mov qword ptr [rsi + rax], rdx
    *(uint8_t*)0x7fff001ff1ab = t630;
    *(uint8_t*)0x7fff001ff1aa = t631;
    *(uint8_t*)0x7fff001ff1a9 = t632;
    *(uint8_t*)0x7fff001ff1a8 = t633;
    *(uint8_t*)0x7fff001ff1a7 = t634;
    *(uint8_t*)0x7fff001ff1a6 = t635;
    *(uint8_t*)0x7fff001ff1a5 = t636;
    *(uint64_t*)0x7fff001ff1a4 = v5769;

    // 0x1412478b3: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v6092;

    // 0x1412478e9: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t637;
    *(uint8_t*)0x7fff001fed9e = t638;
    *(uint8_t*)0x7fff001fed9d = t639;
    *(uint8_t*)0x7fff001fed9c = t640;
    *(uint8_t*)0x7fff001fed9b = t641;
    *(uint8_t*)0x7fff001fed9a = t642;
    *(uint8_t*)0x7fff001fed99 = t643;
    *(uint64_t*)0x7fff001fed98 = v6146;

    // 0x1412478ff: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t644;
    *(uint8_t*)0x7fff001fee1e = t645;
    *(uint8_t*)0x7fff001fee1d = t646;
    *(uint8_t*)0x7fff001fee1c = t647;
    *(uint8_t*)0x7fff001fee1b = t648;
    *(uint8_t*)0x7fff001fee1a = t649;
    *(uint8_t*)0x7fff001fee19 = t650;
    *(uint64_t*)0x7fff001fee18 = v6175;

    // 0x14124791d: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v6056;

    // 0x14124793f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6278;

    // 0x14124796e: cmp rax, rdi
    *(bytes<0>*)<sym> = 0xfffffffffdbcff00;

    // 0x141247978: cmp rdi, r8
    *(bytes<0>*)<sym> = 0xc923c6c8;

    // 0x141247a1c: cmp r14, r11
    *(bytes<0>*)<sym> = 0xffd05b2f90000000;

    // 0x141247a2c: cmp r13, r11
    *(bytes<0>*)<sym> = 0x7f4a1f00000000;

    // 0x141247a35: cmp r10d, 0x2d357671
    *(bytes<0>*)<sym> = 0x2b4a66c7;

    // 0x141247aef: mov qword ptr [rbp - 0x130], rsi
    *(uint64_t*)0x7fff001fed00 = v6848;

    // 0x141247b10: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v6873;

    // 0x141247b39: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x16b16aa9e4235dfe;

    // 0x141247b42: mov dword ptr [rbp - 0xc4], edx
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x141247b81: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x6bc9852db6ffb563;

    // 0x141247bcd: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf4ebc1d4f7b5f632;

    // 0x141247bd6: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x141247c85: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7293;

    // 0x141247c8d: mov qword ptr [rbp - 0x118], r11
    *(uint64_t*)0x7fff001fed18 = v7311;

    // 0x141247c9e: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v7330;

    // 0x141247cbf: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v7372;

    // 0x141247cd3: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v7410;

    // 0x141247ce9: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x478db0c0813a7af9;

    // 0x141247cf0: mov qword ptr [rbp - 0x140], r8
    *(uint64_t*)0x7fff001fecf0 = v7456;

    // 0x141247cfc: mov dword ptr [rbp - 0xbc], edx
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x141247d3f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x72b39eb9bac0d57f;

    // 0x141247d46: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v7562;

    // 0x141247d53: mov dword ptr [rbp - 0xb8], edx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x141247d8f: movdqu xmmword ptr [rcx + r11], xmm0
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint8_t*)0x7fff001ff170 = 0x0;
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint128_t*)0x7fff001ff168 = 0x0;

    // 0x141247db7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x130be15b847316bd;

    // 0x141247dbe: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v7709;

    // 0x141247dca: mov dword ptr [rbp - 0xb4], edx
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x141247e02: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v7784;

    // 0x141247e26: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v7828;

    // 0x141247f3e: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v8164;

    // 0x141247f7f: mov qword ptr [r10 + rcx], r12
    *(uint64_t*)0x7fff001fed20 = v6720;

    // 0x141247f8d: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t651;
    *(uint8_t*)0x7fff001fed9e = t652;
    *(uint8_t*)0x7fff001fed9d = t653;
    *(uint8_t*)0x7fff001fed9c = t654;
    *(uint8_t*)0x7fff001fed9b = t655;
    *(uint8_t*)0x7fff001fed9a = t656;
    *(uint8_t*)0x7fff001fed99 = t657;
    *(uint64_t*)0x7fff001fed98 = v8263;

    // 0x141247fec: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8390;

    // 0x141248020: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v8450;

    // 0x141248027: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v8379;

    // 0x141248046: mov qword ptr [rbx], rsi
    *(uint64_t*)0x7fff001fee40 = v8398;

    // 0x141248049: mov qword ptr [rbx + 8], r15
    *(uint8_t*)0x7fff001fee4f = t658;
    *(uint8_t*)0x7fff001fee4e = t659;
    *(uint8_t*)0x7fff001fee4d = t660;
    *(uint8_t*)0x7fff001fee4c = t661;
    *(uint8_t*)0x7fff001fee4b = t662;
    *(uint8_t*)0x7fff001fee4a = t663;
    *(uint8_t*)0x7fff001fee49 = t664;
    *(uint64_t*)0x7fff001fee48 = v8501;

    // 0x141248065: mov qword ptr [rbx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t665;
    *(uint8_t*)0x7fff001fee76 = t666;
    *(uint8_t*)0x7fff001fee75 = t667;
    *(uint8_t*)0x7fff001fee74 = t668;
    *(uint8_t*)0x7fff001fee73 = t669;
    *(uint8_t*)0x7fff001fee72 = t670;
    *(uint8_t*)0x7fff001fee71 = t671;
    *(uint64_t*)0x7fff001fee70 = v8549;

    // 0x14124808e: mov qword ptr [rbx + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t672;
    *(uint8_t*)0x7fff001fee8e = t673;
    *(uint8_t*)0x7fff001fee8d = t674;
    *(uint8_t*)0x7fff001fee8c = t675;
    *(uint8_t*)0x7fff001fee8b = t676;
    *(uint8_t*)0x7fff001fee8a = t677;
    *(uint8_t*)0x7fff001fee89 = t678;
    *(uint64_t*)0x7fff001fee88 = v8610;

    // 0x141248136: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v8797;

    // 0x14124813d: mov qword ptr [rbx + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t679;
    *(uint8_t*)0x7fff001feece = t680;
    *(uint8_t*)0x7fff001feecd = t681;
    *(uint8_t*)0x7fff001feecc = t682;
    *(uint8_t*)0x7fff001feecb = t683;
    *(uint8_t*)0x7fff001feeca = t684;
    *(uint8_t*)0x7fff001feec9 = t685;
    *(uint64_t*)0x7fff001feec8 = v8819;

    // 0x141248152: cmp ecx, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = 0x61;

    // 0x141248199: mov qword ptr [rbx + 0xf0], r12
    *(uint64_t*)0x7fff001fef30 = v8958;

    // 0x1412481f2: mov qword ptr [rbx + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t686;
    *(uint8_t*)0x7fff001fef46 = t687;
    *(uint8_t*)0x7fff001fef45 = t688;
    *(uint8_t*)0x7fff001fef44 = t689;
    *(uint8_t*)0x7fff001fef43 = t690;
    *(uint8_t*)0x7fff001fef42 = t691;
    *(uint8_t*)0x7fff001fef41 = t692;
    *(uint64_t*)0x7fff001fef40 = v9084;

    // 0x14124825e: mov qword ptr [r11 + 0x128], rdx
    *(uint64_t*)0x7fff001fef68 = v9144;

    // 0x141248279: mov esi, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t597;

    // 0x1412482cb: mov qword ptr [r11 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v9327;

    // 0x1412482d2: mov qword ptr [r11 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v9319;

    // 0x14124835d: mov qword ptr [r11 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v9488;

    // 0x14124841e: mov qword ptr [r11 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9700;

    // 0x1412484aa: mov qword ptr [r11 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v9837;

    // 0x1415a9ed3: push rbp
    *(uint8_t*)0x7fff001fee37 = t693;
    *(uint8_t*)0x7fff001fee36 = t694;
    *(uint8_t*)0x7fff001fee35 = t695;
    *(uint8_t*)0x7fff001fee34 = t696;
    *(uint8_t*)0x7fff001fee33 = t697;
    *(uint8_t*)0x7fff001fee32 = t698;
    *(uint8_t*)0x7fff001fee31 = t699;
    *(uint64_t*)0x7fff001fee30 = v10030;

    // 0x1415a9f00: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1f539b2fddf51011;

    // 0x1415a9f07: mov byte ptr [rbp - 7], r13b
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x1415a9f17: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1f539b2fddf51012;

    // 0x1415a9f20: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v10096;

    // 0x1415a9f32: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = 0x25;
    *(uint8_t*)0x7fff001fec8e = 0x39;
    *(uint8_t*)0x7fff001fec8d = 0x5d;
    *(uint8_t*)0x7fff001fec8c = 0x9f;
    *(uint8_t*)0x7fff001fec8b = 0x7b;
    *(uint8_t*)0x7fff001fec8a = 0xc4;
    *(uint8_t*)0x7fff001fec89 = 0x66;
    *(uint64_t*)0x7fff001fec88 = v10059;

    // 0x1415a9f53: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x7f;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x1f;
    *(uint8_t*)0x7fff001fec91 = 0xf1;
    *(uint64_t*)0x7fff001fec90 = v10113;

    // 0x1415a9f7d: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd02ac0cdd62a5dd9;

    // 0x1415a9f83: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10201;

    // 0x1415a9f96: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd02ac0cdd62a5dda;

    // 0x1415a9fb6: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v10246;

    // 0x1415a9fc0: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0xa3;
    *(uint8_t*)0x7fff001fec86 = 0xdb;
    *(uint8_t*)0x7fff001fec85 = 0xbd;
    *(uint8_t*)0x7fff001fec84 = 0x8b;
    *(uint8_t*)0x7fff001fec83 = 0xe7;
    *(uint8_t*)0x7fff001fec82 = 0xf6;
    *(uint8_t*)0x7fff001fec81 = 0x9f;
    *(uint64_t*)0x7fff001fec80 = v10237;

    // 0x1415a9fda: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v10296;

    // 0x1415a9fe6: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10315;

    // 0x1415a9ff1: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v10328;

    // 0x1415aa023: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x707b3fedd559b6a9;

    // 0x1415aa037: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x707b3fedd559b6aa;

    // 0x1415aa04f: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t700;
    *(uint8_t*)0x7fff001fedee = t701;
    *(uint8_t*)0x7fff001feded = t702;
    *(uint8_t*)0x7fff001fedec = t703;
    *(uint8_t*)0x7fff001fedeb = t704;
    *(uint8_t*)0x7fff001fedea = t705;
    *(uint8_t*)0x7fff001fede9 = t706;
    *(uint64_t*)0x7fff001fede8 = v10440;

    // 0x1415aa053: sub r8d, ecx
    *(bytes<0>*)<sym> = t707;

    // 0x1415aa056: add r8d, 0x43043025
    *(bytes<0>*)<sym> = t708;

    // 0x1415aa061: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v10233;

    // 0x1415aa081: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v10429;

    // 0x1415aa089: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x26;
    *(uint8_t*)0x7fff001fed5e = 0xed;
    *(uint8_t*)0x7fff001fed5d = 0xf8;
    *(uint8_t*)0x7fff001fed5c = 0x20;
    *(uint8_t*)0x7fff001fed5b = 0x50;
    *(uint8_t*)0x7fff001fed5a = 0x90;
    *(uint8_t*)0x7fff001fed59 = 0x5e;
    *(uint64_t*)0x7fff001fed58 = v10529;

    // 0x1415aa095: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t709;
    *(uint8_t*)0x7fff001fedae = t710;
    *(uint8_t*)0x7fff001fedad = t711;
    *(uint8_t*)0x7fff001fedac = t712;
    *(uint8_t*)0x7fff001fedab = t713;
    *(uint8_t*)0x7fff001fedaa = t714;
    *(uint8_t*)0x7fff001feda9 = t715;
    *(uint64_t*)0x7fff001feda8 = v10542;

    // 0x1415aa0a1: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t716;
    *(uint8_t*)0x7fff001fedd6 = t717;
    *(uint8_t*)0x7fff001fedd5 = t718;
    *(uint8_t*)0x7fff001fedd4 = t719;
    *(uint8_t*)0x7fff001fedd3 = t720;
    *(uint8_t*)0x7fff001fedd2 = t721;
    *(uint8_t*)0x7fff001fedd1 = t722;
    *(uint64_t*)0x7fff001fedd0 = v10555;

    // 0x1415aa0a5: movzx eax, word ptr [r12 + 0x48]
    *(bytes<0>*)<sym> = t723;
    *(bytes<0>*)<sym> = t724;

    // 0x1415aa0ab: mov word ptr [rbp - 0x80], ax
    *(uint8_t*)0x7fff001fedb1 = t678;
    *(uint16_t*)0x7fff001fedb0 = v10568;

    // 0x1415aa0b4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t725;
    *(uint8_t*)0x7fff001fedf6 = t726;
    *(uint8_t*)0x7fff001fedf5 = t727;
    *(uint8_t*)0x7fff001fedf4 = t728;
    *(uint8_t*)0x7fff001fedf3 = t729;
    *(uint8_t*)0x7fff001fedf2 = t730;
    *(uint8_t*)0x7fff001fedf1 = t731;
    *(uint64_t*)0x7fff001fedf0 = v10577;

    // 0x1415aa0c0: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t732;
    *(uint8_t*)0x7fff001fed96 = t733;
    *(uint8_t*)0x7fff001fed95 = t734;
    *(uint8_t*)0x7fff001fed94 = t735;
    *(uint8_t*)0x7fff001fed93 = t736;
    *(uint8_t*)0x7fff001fed92 = t737;
    *(uint8_t*)0x7fff001fed91 = t738;
    *(uint64_t*)0x7fff001fed90 = v10590;

    // 0x1415aa0d7: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v10605;

    // 0x1415aa0e6: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v10618;

    // 0x1415aa0f5: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t739;
    *(uint8_t*)0x7fff001fed7e = t740;
    *(uint8_t*)0x7fff001fed7d = t741;
    *(uint8_t*)0x7fff001fed7c = t742;
    *(uint8_t*)0x7fff001fed7b = t743;
    *(uint8_t*)0x7fff001fed7a = t744;
    *(uint8_t*)0x7fff001fed79 = t745;
    *(uint64_t*)0x7fff001fed78 = v10631;

    // 0x1415aa104: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t746;
    *(uint8_t*)0x7fff001fee06 = t747;
    *(uint8_t*)0x7fff001fee05 = t748;
    *(uint8_t*)0x7fff001fee04 = t749;
    *(uint8_t*)0x7fff001fee03 = t750;
    *(uint8_t*)0x7fff001fee02 = t751;
    *(uint8_t*)0x7fff001fee01 = t752;
    *(uint64_t*)0x7fff001fee00 = v10644;

    // 0x1415aa108: movzx ecx, word ptr [r12 + 0x100]
    *(bytes<0>*)<sym> = t753;
    *(bytes<0>*)<sym> = t754;

    // 0x1415aa111: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xee;
    *(uint64_t*)0x7fff001fecc8 = v10020;

    // 0x1415aa120: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = t755;
    *(uint8_t*)0x7fff001fecb6 = t756;
    *(uint8_t*)0x7fff001fecb5 = t757;
    *(uint8_t*)0x7fff001fecb4 = t758;
    *(uint8_t*)0x7fff001fecb3 = t759;
    *(uint8_t*)0x7fff001fecb2 = t760;
    *(uint8_t*)0x7fff001fecb1 = t761;
    *(uint64_t*)0x7fff001fecb0 = v10672;

    // 0x1415aa12f: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v10685;

    // 0x1415aa13e: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v10698;

    // 0x1415aa14d: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v10711;

    // 0x1415aa154: mov dword ptr [rsi + r9], ebx
    *(uint8_t*)0x7fff001ff17b = 0x0;
    *(uint8_t*)0x7fff001ff17a = 0x0;
    *(uint8_t*)0x7fff001ff179 = 0x0;
    *(uint8_t*)0x7fff001ff178 = 0x1;
    *(uint32_t*)0x7fff001ff178 = 0x1;

    // 0x1415aa1b1: mov byte ptr [r10 + rsi], bl
    *(uint8_t*)0x7fff001ff180 = 0xf;

    // 0x1415aa1fa: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v10895;

    // 0x1415aa25f: mov word ptr [r10 + r9], cx
    *(uint8_t*)0x7fff001fed81 = t692;
    *(uint16_t*)0x7fff001fed80 = v10657;

    // 0x1415aa2a9: movzx eax, word ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t724;

    // 0x1415aa2ad: mov word ptr [r9 + rcx], ax
    *(uint8_t*)0x7fff001fed81 = t678;
    *(uint16_t*)0x7fff001fed80 = v10568;

    // 0x1415aa2f8: mov qword ptr [r9 + rcx], rax
    *(uint8_t*)0x7fff001fed87 = t762;
    *(uint8_t*)0x7fff001fed86 = t763;
    *(uint8_t*)0x7fff001fed85 = t764;
    *(uint8_t*)0x7fff001fed84 = t765;
    *(uint8_t*)0x7fff001fed83 = t766;
    *(uint8_t*)0x7fff001fed82 = t767;
    *(uint8_t*)0x7fff001fed81 = t768;
    *(uint64_t*)0x7fff001fed80 = v11167;

    // 0x1415aa35e: mov qword ptr [r8 + rcx], r9
    *(uint64_t*)0x7fff001fed80 = v11272;

    // 0x1415aa3d6: movdqu xmmword ptr [r8 + rcx], xmm0
    *(uint8_t*)0x7fff001fed8f = 0xff;
    *(uint8_t*)0x7fff001fed8e = 0x65;
    *(uint8_t*)0x7fff001fed8d = 0x3f;
    *(uint8_t*)0x7fff001fed8c = 0x69;
    *(uint8_t*)0x7fff001fed8b = 0x80;
    *(uint8_t*)0x7fff001fed8a = 0xcd;
    *(uint8_t*)0x7fff001fed89 = 0x13;
    *(uint8_t*)0x7fff001fed87 = 0xbc;
    *(uint8_t*)0x7fff001fed86 = 0x58;
    *(uint8_t*)0x7fff001fed85 = 0x4b;
    *(uint8_t*)0x7fff001fed84 = 0x8a;
    *(uint8_t*)0x7fff001fed83 = 0x70;
    *(uint8_t*)0x7fff001fed82 = 0xc0;
    *(uint8_t*)0x7fff001fed81 = 0x60;
    *(uint128_t*)0x7fff001fed80 = 0xff653f6980cd1362bc584b8a70c060ec;

    // 0x1415aa3df: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v10845;

    // 0x1415aa506: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x62;
    *(uint8_t*)0x7fff001fedde = 0xbb;
    *(uint8_t*)0x7fff001feddd = 0x8a;
    *(uint8_t*)0x7fff001feddc = 0x6b;
    *(uint8_t*)0x7fff001feddb = 0xe5;
    *(uint8_t*)0x7fff001fedda = 0xc4;
    *(uint8_t*)0x7fff001fedd9 = 0x53;
    *(uint64_t*)0x7fff001fedd8 = v10061;

    // 0x1415aa514: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xf0;
    *(uint64_t*)0x7fff001fecc0 = v11270;

    // 0x1415aa51f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xe3;
    *(uint8_t*)0x7fff001fedb6 = 0x53;
    *(uint8_t*)0x7fff001fedb5 = 0x6;
    *(uint8_t*)0x7fff001fedb4 = 0xc0;
    *(uint8_t*)0x7fff001fedb3 = 0x1d;
    *(uint8_t*)0x7fff001fedb2 = 0xc9;
    *(uint8_t*)0x7fff001fedb1 = 0x60;
    *(uint64_t*)0x7fff001fedb0 = v11775;

    // 0x1415aa57c: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x1c;
    *(uint8_t*)0x7fff001fecee = 0xad;
    *(uint8_t*)0x7fff001feced = 0x79;
    *(uint8_t*)0x7fff001fecec = 0x3e;
    *(uint8_t*)0x7fff001feceb = 0xe2;
    *(uint8_t*)0x7fff001fecea = 0x56;
    *(uint8_t*)0x7fff001fece9 = 0x90;
    *(uint64_t*)0x7fff001fece8 = v11897;

    // 0x1415aa597: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0xa0;
    *(uint8_t*)0x7fff001feda6 = 0x10;
    *(uint8_t*)0x7fff001feda5 = 0x2f;
    *(uint8_t*)0x7fff001feda4 = 0x2;
    *(uint8_t*)0x7fff001feda3 = 0xec;
    *(uint8_t*)0x7fff001feda2 = 0xfe;
    *(uint8_t*)0x7fff001feda1 = 0xf1;
    *(uint64_t*)0x7fff001feda0 = v11942;

    // 0x1415aa657: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v12169;

    // 0x1415aa662: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v12196;

    // 0x1415aa674: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v12213;

    // 0x1415aa678: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0xc;
    *(uint8_t*)0x7fff001fecd4 = 0x6f;
    *(uint8_t*)0x7fff001fecd3 = 0x8e;
    *(uint8_t*)0x7fff001fecd2 = 0xcf;
    *(uint8_t*)0x7fff001fecd1 = 0x5a;
    *(uint64_t*)0x7fff001fecd0 = v12057;

    // 0x1415aa689: cmp rdx, r8
    *(bytes<0>*)<sym> = 0x2f10f000000;

    // 0x1415aa690: cmp r12, r8
    *(bytes<0>*)<sym> = 0xab5d3000000;

    // 0x1415aa696: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0xd;
    *(uint8_t*)0x7fff001fece4 = 0x11;
    *(uint8_t*)0x7fff001fece3 = 0x4a;
    *(uint8_t*)0x7fff001fece2 = 0x61;
    *(uint8_t*)0x7fff001fece1 = 0x72;
    *(uint64_t*)0x7fff001fece0 = v12276;

    // 0x1415aa6a3: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xfffffffc7130a5ca;

    // 0x1415aa6be: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v12337;

    // 0x1415aa6ca: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v12320;

    // 0x1415aa6e2: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v12393;

    // 0x1415aa73f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v12503;

    // 0x1415aa77f: cmp rcx, r15
    *(bytes<0>*)<sym> = 0xfffffffe2f87bd41;

    // 0x1415aa7bf: cmp qword ptr [rbp - 0x78], r10
    *(bytes<0>*)<sym> = v12393;

    // 0x1415aa7cc: cmp r10, rdx
    *(bytes<0>*)<sym> = v12540;

    // 0x1415aa7e2: cmp rbx, r14
    *(bytes<0>*)<sym> = 0x7f8f7e96;

    // 0x1415aa7fb: cmp r14, r15
    *(bytes<0>*)<sym> = 0xfffffffec6bb45f5;

    // 0x1415aa812: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0xc5;
    *(uint8_t*)0x7fff001fed06 = 0xdf;
    *(uint8_t*)0x7fff001fed05 = 0x5d;
    *(uint8_t*)0x7fff001fed04 = 0xe9;
    *(uint8_t*)0x7fff001fed03 = 0x16;
    *(uint8_t*)0x7fff001fed02 = 0xc3;
    *(uint8_t*)0x7fff001fed01 = 0x7;
    *(uint64_t*)0x7fff001fed00 = v12815;

    // 0x1415aa86b: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v12930;

    // 0x1415aa952: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t769;
    *(uint8_t*)0x7fff001fedbe = t770;
    *(uint8_t*)0x7fff001fedbd = t771;
    *(uint8_t*)0x7fff001fedbc = t772;
    *(uint8_t*)0x7fff001fedbb = t773;
    *(uint8_t*)0x7fff001fedba = t774;
    *(uint8_t*)0x7fff001fedb9 = t775;
    *(uint64_t*)0x7fff001fedb8 = v13191;

    // 0x1415aa9a4: cmp r9, rcx
    *(bytes<0>*)<sym> = t776;

    // 0x1415aa9af: and ecx, eax
    *(bytes<0>*)<sym> = t777;

    // 0x1415aa9b4: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t778;
    *(uint8_t*)0x7fff001fecfe = t779;
    *(uint8_t*)0x7fff001fecfd = t780;
    *(uint8_t*)0x7fff001fecfc = t781;
    *(uint8_t*)0x7fff001fecfb = t782;
    *(uint8_t*)0x7fff001fecfa = t783;
    *(uint8_t*)0x7fff001fecf9 = t784;
    *(uint64_t*)0x7fff001fecf8 = v13308;

    // 0x1415aaa4c: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t785;
    *(uint8_t*)0x7fff001fed36 = t786;
    *(uint8_t*)0x7fff001fed35 = t787;
    *(uint8_t*)0x7fff001fed34 = t788;
    *(uint8_t*)0x7fff001fed33 = t789;
    *(uint8_t*)0x7fff001fed32 = t790;
    *(uint8_t*)0x7fff001fed31 = t791;
    *(uint64_t*)0x7fff001fed30 = v13481;

    // 0x1415aaa6a: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t792;
    *(uint8_t*)0x7fff001fed2e = t793;
    *(uint8_t*)0x7fff001fed2d = t794;
    *(uint8_t*)0x7fff001fed2c = t795;
    *(uint8_t*)0x7fff001fed2b = t796;
    *(uint8_t*)0x7fff001fed2a = t797;
    *(uint8_t*)0x7fff001fed29 = t798;
    *(uint64_t*)0x7fff001fed28 = v13519;

    // 0x1415aaa7f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v13545;

    // 0x1415aaae1: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t799;
    *(uint8_t*)0x7fff001fed3e = t800;
    *(uint8_t*)0x7fff001fed3d = t801;
    *(uint8_t*)0x7fff001fed3c = t802;
    *(uint8_t*)0x7fff001fed3b = t803;
    *(uint8_t*)0x7fff001fed3a = t804;
    *(uint8_t*)0x7fff001fed39 = t805;
    *(uint64_t*)0x7fff001fed38 = v13664;

    // 0x1415aab1d: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t806;
    *(uint8_t*)0x7fff001fed0e = t807;
    *(uint8_t*)0x7fff001fed0d = t808;
    *(uint8_t*)0x7fff001fed0c = t809;
    *(uint8_t*)0x7fff001fed0b = t810;
    *(uint8_t*)0x7fff001fed0a = t811;
    *(uint8_t*)0x7fff001fed09 = t812;
    *(uint64_t*)0x7fff001fed08 = v13737;

    // 0x1415aab3a: movzx eax, sil
    *(bytes<0>*)<sym> = t813;
    *(bytes<0>*)<sym> = t814;

    // 0x1415aab3e: and r10d, eax
    *(bytes<0>*)<sym> = t815;

    // 0x1415aab44: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t816;
    *(uint8_t*)0x7fff001fee16 = t817;
    *(uint8_t*)0x7fff001fee15 = t818;
    *(uint8_t*)0x7fff001fee14 = t819;
    *(uint8_t*)0x7fff001fee13 = t820;
    *(uint8_t*)0x7fff001fee12 = t821;
    *(uint8_t*)0x7fff001fee11 = t822;
    *(uint64_t*)0x7fff001fee10 = v13788;

    // 0x1415aabb8: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x7f;
    *(uint8_t*)0x7fff001fed16 = 0x27;
    *(uint8_t*)0x7fff001fed15 = 0x3d;
    *(uint8_t*)0x7fff001fed14 = 0x18;
    *(uint8_t*)0x7fff001fed13 = 0x31;
    *(uint8_t*)0x7fff001fed12 = 0xb1;
    *(uint8_t*)0x7fff001fed11 = 0x3b;
    *(uint64_t*)0x7fff001fed10 = v13925;

    // 0x1415aabc2: mov byte ptr [rbp - 6], bl
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x1415aac00: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xae3f630e3bacbcfe;

    // 0x1415aac06: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v14024;

    // 0x1415aac11: mov byte ptr [rbp - 5], r10b
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x1415aac56: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x36;
    *(uint8_t*)0x7fff001fed26 = 0x51;
    *(uint8_t*)0x7fff001fed25 = 0x4b;
    *(uint8_t*)0x7fff001fed24 = 0x84;
    *(uint8_t*)0x7fff001fed23 = 0xf1;
    *(uint8_t*)0x7fff001fed22 = 0x5c;
    *(uint8_t*)0x7fff001fed21 = 0x58;
    *(uint64_t*)0x7fff001fed20 = v14112;

    // 0x1415aac60: mov byte ptr [rbp - 4], cl
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1415aac70: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v14155;

    // 0x1415aac8e: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v14196;

    // 0x1415aad1c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v14356;

    // 0x1415aad31: cmp r9, rax
    *(bytes<0>*)<sym> = t823;

    // 0x1415aad38: mov byte ptr [rbp - 3], r12b
    *(uint8_t*)0x7fff001fee2d = t824;
    *(uint8_t*)0x7fff001fee2d = t824;

    // 0x1415aad75: cmp rsi, rax
    *(bytes<0>*)<sym> = t825;

    // 0x1415aad7c: mov byte ptr [rbp - 2], r14b
    *(uint8_t*)0x7fff001fee2e = t826;
    *(uint8_t*)0x7fff001fee2e = t826;

    // 0x1415aadb9: cmp r8, rax
    *(bytes<0>*)<sym> = t827;

    // 0x1415aadbf: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = t828;
    *(uint8_t*)0x7fff001fee2f = t828;

    // 0x1415aadf3: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v14588;

    // 0x1415aae04: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t829;
    *(uint8_t*)0x7fff001fedc6 = t830;
    *(uint8_t*)0x7fff001fedc5 = t831;
    *(uint8_t*)0x7fff001fedc4 = t832;
    *(uint8_t*)0x7fff001fedc3 = t833;
    *(uint8_t*)0x7fff001fedc2 = t834;
    *(uint8_t*)0x7fff001fedc1 = t835;
    *(uint64_t*)0x7fff001fedc0 = v14612;

    // 0x1415aae47: movzx edi, r14b
    *(bytes<0>*)<sym> = t836;
    *(bytes<0>*)<sym> = t837;

    // 0x1415aae58: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t838;
    *(uint8_t*)0x7fff001fedce = t839;
    *(uint8_t*)0x7fff001fedcd = t840;
    *(uint8_t*)0x7fff001fedcc = t841;
    *(uint8_t*)0x7fff001fedcb = t842;
    *(uint8_t*)0x7fff001fedca = t843;
    *(uint8_t*)0x7fff001fedc9 = t844;
    *(uint64_t*)0x7fff001fedc8 = v14747;

    // 0x1415aae9f: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t845;
    *(uint8_t*)0x7fff001fee26 = t846;
    *(uint8_t*)0x7fff001fee25 = t847;
    *(uint8_t*)0x7fff001fee24 = t848;
    *(uint8_t*)0x7fff001fee23 = t849;
    *(uint8_t*)0x7fff001fee22 = t850;
    *(uint8_t*)0x7fff001fee21 = t851;
    *(uint64_t*)0x7fff001fee20 = v14805;

    // 0x1415aaef4: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v14745;

    // 0x1415aaefb: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t852;
    *(uint8_t*)0x7fff001fedae = t853;
    *(uint8_t*)0x7fff001fedad = t854;
    *(uint8_t*)0x7fff001fedac = t855;
    *(uint8_t*)0x7fff001fedab = t856;
    *(uint8_t*)0x7fff001fedaa = t857;
    *(uint8_t*)0x7fff001feda9 = t858;
    *(uint64_t*)0x7fff001feda8 = v14966;

    // 0x1415aaf8b: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v15116;

    // 0x1415aaf9c: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v15138;

    // 0x1415aafa3: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t859;
    *(uint8_t*)0x7fff001fed46 = t860;
    *(uint8_t*)0x7fff001fed45 = t861;
    *(uint8_t*)0x7fff001fed44 = t862;
    *(uint8_t*)0x7fff001fed43 = t863;
    *(uint8_t*)0x7fff001fed42 = t864;
    *(uint8_t*)0x7fff001fed41 = t865;
    *(uint64_t*)0x7fff001fed40 = v15160;

    // 0x1415aafd7: movzx edi, al
    *(bytes<0>*)<sym> = t866;
    *(bytes<0>*)<sym> = t867;

    // 0x1415ab02c: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t868;
    *(uint8_t*)0x7fff001fed96 = t869;
    *(uint8_t*)0x7fff001fed95 = t870;
    *(uint8_t*)0x7fff001fed94 = t871;
    *(uint8_t*)0x7fff001fed93 = t872;
    *(uint8_t*)0x7fff001fed92 = t873;
    *(uint8_t*)0x7fff001fed91 = t874;
    *(uint64_t*)0x7fff001fed90 = v15311;

    // 0x1415ab08d: mov edx, eax
    *(bytes<0>*)<sym> = t875;

    // 0x1415ab099: movzx edx, dl
    *(bytes<0>*)<sym> = t876;
    *(bytes<0>*)<sym> = t877;

    // 0x1415ab0a1: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v15441;

    // 0x1415ab0eb: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t878;
    *(uint8_t*)0x7fff001fede6 = t879;
    *(uint8_t*)0x7fff001fede5 = t880;
    *(uint8_t*)0x7fff001fede4 = t881;
    *(uint8_t*)0x7fff001fede3 = t882;
    *(uint8_t*)0x7fff001fede2 = t883;
    *(uint8_t*)0x7fff001fede1 = t884;
    *(uint64_t*)0x7fff001fede0 = v15562;

    // 0x1415ab0fc: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t885;
    *(uint8_t*)0x7fff001fed9e = t886;
    *(uint8_t*)0x7fff001fed9d = t887;
    *(uint8_t*)0x7fff001fed9c = t888;
    *(uint8_t*)0x7fff001fed9b = t889;
    *(uint8_t*)0x7fff001fed9a = t890;
    *(uint8_t*)0x7fff001fed99 = t891;
    *(uint64_t*)0x7fff001fed98 = v15583;

    // 0x1415ab292: mov qword ptr [rax + rbx], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v16059;

    // 0x1415ab2b1: mov qword ptr [rbx], r14
    *(uint8_t*)0x7fff001fee47 = t892;
    *(uint8_t*)0x7fff001fee46 = t893;
    *(uint8_t*)0x7fff001fee45 = t894;
    *(uint8_t*)0x7fff001fee44 = t895;
    *(uint8_t*)0x7fff001fee43 = t896;
    *(uint8_t*)0x7fff001fee42 = t897;
    *(uint8_t*)0x7fff001fee41 = t898;
    *(uint64_t*)0x7fff001fee40 = v16090;

    // 0x1415ab2bb: mov qword ptr [rbx + 8], r10
    *(uint8_t*)0x7fff001fee4f = t899;
    *(uint8_t*)0x7fff001fee4e = t900;
    *(uint8_t*)0x7fff001fee4d = t901;
    *(uint8_t*)0x7fff001fee4c = t902;
    *(uint8_t*)0x7fff001fee4b = t903;
    *(uint8_t*)0x7fff001fee4a = t904;
    *(uint8_t*)0x7fff001fee49 = t905;
    *(uint64_t*)0x7fff001fee48 = v16103;

    // 0x1415ab2c6: mov qword ptr [rbx + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t906;
    *(uint8_t*)0x7fff001fee76 = t907;
    *(uint8_t*)0x7fff001fee75 = t908;
    *(uint8_t*)0x7fff001fee74 = t909;
    *(uint8_t*)0x7fff001fee73 = t910;
    *(uint8_t*)0x7fff001fee72 = t911;
    *(uint8_t*)0x7fff001fee71 = t912;
    *(uint64_t*)0x7fff001fee70 = v16116;

    // 0x1415ab2d1: mov qword ptr [rbx + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t913;
    *(uint8_t*)0x7fff001feece = t914;
    *(uint8_t*)0x7fff001feecd = t915;
    *(uint8_t*)0x7fff001feecc = t916;
    *(uint8_t*)0x7fff001feecb = t917;
    *(uint8_t*)0x7fff001feeca = t918;
    *(uint8_t*)0x7fff001feec9 = t919;
    *(uint64_t*)0x7fff001feec8 = v16129;

    // 0x1415ab2d8: mov qword ptr [rbx + 0xa8], r15
    *(uint8_t*)0x7fff001feeef = t920;
    *(uint8_t*)0x7fff001feeee = t921;
    *(uint8_t*)0x7fff001feeed = t922;
    *(uint8_t*)0x7fff001feeec = t923;
    *(uint8_t*)0x7fff001feeeb = t924;
    *(uint8_t*)0x7fff001feeea = t925;
    *(uint8_t*)0x7fff001feee9 = t926;
    *(uint64_t*)0x7fff001feee8 = v15350;

    // 0x1415ab2e6: mov qword ptr [rbx + 0xe0], r10
    *(uint8_t*)0x7fff001fef27 = t927;
    *(uint8_t*)0x7fff001fef26 = t928;
    *(uint8_t*)0x7fff001fef25 = t929;
    *(uint8_t*)0x7fff001fef24 = t930;
    *(uint8_t*)0x7fff001fef23 = t931;
    *(uint8_t*)0x7fff001fef22 = t932;
    *(uint8_t*)0x7fff001fef21 = t933;
    *(uint64_t*)0x7fff001fef20 = v16153;

    // 0x1415ab2f1: mov qword ptr [rbx + 0xd8], r10
    *(uint8_t*)0x7fff001fef1f = t934;
    *(uint8_t*)0x7fff001fef1e = t935;
    *(uint8_t*)0x7fff001fef1d = t936;
    *(uint8_t*)0x7fff001fef1c = t937;
    *(uint8_t*)0x7fff001fef1b = t938;
    *(uint8_t*)0x7fff001fef1a = t939;
    *(uint8_t*)0x7fff001fef19 = t940;
    *(uint64_t*)0x7fff001fef18 = v16166;

    // 0x1415ab2f8: mov qword ptr [rbx + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t941;
    *(uint8_t*)0x7fff001fef2e = t942;
    *(uint8_t*)0x7fff001fef2d = t943;
    *(uint8_t*)0x7fff001fef2c = t944;
    *(uint8_t*)0x7fff001fef2b = t945;
    *(uint8_t*)0x7fff001fef2a = t946;
    *(uint8_t*)0x7fff001fef29 = t947;
    *(uint64_t*)0x7fff001fef28 = v15682;

    // 0x1415ab2ff: mov qword ptr [rbx + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t948;
    *(uint8_t*)0x7fff001fef36 = t949;
    *(uint8_t*)0x7fff001fef35 = t950;
    *(uint8_t*)0x7fff001fef34 = t951;
    *(uint8_t*)0x7fff001fef33 = t952;
    *(uint8_t*)0x7fff001fef32 = t953;
    *(uint8_t*)0x7fff001fef31 = t954;
    *(uint64_t*)0x7fff001fef30 = v15834;

    // 0x1415ab306: mov qword ptr [rbx + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t955;
    *(uint8_t*)0x7fff001fef66 = t956;
    *(uint8_t*)0x7fff001fef65 = t957;
    *(uint8_t*)0x7fff001fef64 = t958;
    *(uint8_t*)0x7fff001fef63 = t959;
    *(uint8_t*)0x7fff001fef62 = t960;
    *(uint8_t*)0x7fff001fef61 = t961;
    *(uint64_t*)0x7fff001fef60 = v15885;

    // 0x1415ab33a: mov qword ptr [rbx + 0x128], r9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v16021;

    // 0x1415ab341: mov qword ptr [rbx + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v16271;

    // 0x1415ab348: mov qword ptr [rbx + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v16263;

    // 0x1415ab3ca: mov qword ptr [rbx + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t962;
    *(uint8_t*)0x7fff001fefb6 = t963;
    *(uint8_t*)0x7fff001fefb5 = t964;
    *(uint8_t*)0x7fff001fefb4 = t965;
    *(uint8_t*)0x7fff001fefb3 = t966;
    *(uint8_t*)0x7fff001fefb2 = t967;
    *(uint8_t*)0x7fff001fefb1 = t968;
    *(uint64_t*)0x7fff001fefb0 = v16435;

    // 0x1415ab448: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t969;
    *(uint8_t*)0x7fff001fefde = t970;
    *(uint8_t*)0x7fff001fefdd = t971;
    *(uint8_t*)0x7fff001fefdc = t972;
    *(uint8_t*)0x7fff001fefdb = t973;
    *(uint8_t*)0x7fff001fefda = t974;
    *(uint8_t*)0x7fff001fefd9 = t975;
    *(uint64_t*)0x7fff001fefd8 = v16564;

    // 0x1415ab453: mov qword ptr [rbx + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t976;
    *(uint8_t*)0x7fff001fefe6 = t977;
    *(uint8_t*)0x7fff001fefe5 = t978;
    *(uint8_t*)0x7fff001fefe4 = t979;
    *(uint8_t*)0x7fff001fefe3 = t980;
    *(uint8_t*)0x7fff001fefe2 = t981;
    *(uint8_t*)0x7fff001fefe1 = t982;
    *(uint64_t*)0x7fff001fefe0 = v16583;

    // 0x140496822: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x68;
    *(uint64_t*)0x7fff001fee38 = 0x140496827;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    *(bytes<0>*)<sym> = t983;

    // 0x14049682f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x68;
    *(uint64_t*)0x7fff001feff8 = 0x140496833;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t984;
    *(uint8_t*)0x17299c6f8ecf5a36 = t984;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t985;
    *(uint8_t*)0x17299c6f8ecf5a36 = t985;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t986;
    *(uint8_t*)0x17299c6f8ecf5a36 = t986;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t987;
    *(uint8_t*)0x17299c6f8ecf5a36 = t987;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t988;
    *(uint8_t*)0x17299c6f8ecf5a36 = t988;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t989;
    *(uint8_t*)0x17299c6f8ecf5a36 = t989;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t990;
    *(uint8_t*)0x17299c6f8ecf5a36 = t990;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t991;
    *(uint8_t*)0x17299c6f8ecf5a36 = t991;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t992;
    *(uint8_t*)0x17299c6f8ecf5a36 = t992;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t993;
    *(uint8_t*)0x17299c6f8ecf5a36 = t993;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t994;
    *(uint8_t*)0x17299c6f8ecf5a36 = t994;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t995;
    *(uint8_t*)0x17299c6f8ecf5a36 = t995;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t996;
    *(uint8_t*)0x17299c6f8ecf5a36 = t996;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t997;
    *(uint8_t*)0x17299c6f8ecf5a36 = t997;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t998;
    *(uint8_t*)0x17299c6f8ecf5a36 = t998;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t999;
    *(uint8_t*)0x17299c6f8ecf5a36 = t999;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t1000;
    *(uint8_t*)0x17299c6f8ecf5a36 = t1000;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t1001;
    *(uint8_t*)0x17299c6f8ecf5a36 = t1001;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t1002;
    *(uint8_t*)0x17299c6f8ecf5a36 = t1002;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t1003;
    *(uint8_t*)0x17299c6f8ecf5a36 = t1003;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t1004;
    *(uint8_t*)0x17299c6f8ecf5a36 = t1004;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t1005;
    *(uint8_t*)0x17299c6f8ecf5a36 = t1005;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t1006;
    *(uint8_t*)0x17299c6f8ecf5a36 = t1006;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t1007;
    *(uint8_t*)0x17299c6f8ecf5a36 = t1007;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t1008;
    *(uint8_t*)0x17299c6f8ecf5a36 = t1008;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t1009;
    *(uint8_t*)0x17299c6f8ecf5a36 = t1009;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t1010;
    *(uint8_t*)0x17299c6f8ecf5a36 = t1010;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t1011;
    *(uint8_t*)0x17299c6f8ecf5a36 = t1011;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t1012;
    *(uint8_t*)0x17299c6f8ecf5a36 = t1012;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t1013;
    *(uint8_t*)0x17299c6f8ecf5a36 = t1013;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t1014;
    *(uint8_t*)0x17299c6f8ecf5a36 = t1014;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t1015;
    *(uint8_t*)0x17299c6f8ecf5a36 = t1015;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t1016;
    *(uint8_t*)0x17299c6f8ecf5a36 = t1016;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t1017;
    *(uint8_t*)0x17299c6f8ecf5a36 = t1017;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t1018;
    *(uint8_t*)0x17299c6f8ecf5a36 = t1018;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t1019;
    *(uint8_t*)0x17299c6f8ecf5a36 = t1019;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t1020;
    *(uint8_t*)0x17299c6f8ecf5a36 = t1020;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t1021;
    *(uint8_t*)0x17299c6f8ecf5a36 = t1021;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t1022;
    *(uint8_t*)0x17299c6f8ecf5a36 = t1022;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t1023;
    *(uint8_t*)0x17299c6f8ecf5a36 = t1023;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x17299c6f8ecf5a36 = t1024;
    *(uint8_t*)0x17299c6f8ecf5a36 = t1024;
```
