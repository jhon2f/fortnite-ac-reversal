# Devirtualized pseudocode — chain driver_14039323f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039323f` |
| seed | `0xab04bdbf83bb3358` |
| insns_emulated | `4542` |
| expected_insns | `3299` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60cedec` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1915 |
| raw mem_writes | 6879 |
| stmts after lifting | 4080 |
| constant-only writes before fold | 2294 |
| constant-only writes after fold  | 2294 |
| byte-stores coalesced | 212 |
| stmts killed by DCE | 1564 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.61 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x1402dc5a0
   r13 = 0xe356fbdd2440862d
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60cedee
```

## CSE common sub-expressions

```
    t1 = (v2949 + v2059)
    t2 = (v5123 - v4529)
    t3 = (v5172 + v4529)
    t4 = (v5340 * v5342)
    t5 = (v5344 - v5348)
    t6 = (v5342 - v5348)
    t7 = (v5364 - v5360)
    t8 = (v5360 + v5348)
    t9 = (v5429 + v5380)
   t10 = (v5507 - v5505)
   t11 = (v5524 + v5505)
   t12 = (v5755 * v5348)
   t13 = (v5794 * v5348)
   t14 = (v5800 + v5796)
   t15 = (v5348 * v5774)
   t16 = (v5782 + v5830)
   t17 = (v5822 - v5830)
   t18 = (v5928 + v5924)
   t19 = (v6422 * v6424)
   t20 = (v6426 - v6430)
   t21 = (v6424 - v6430)
   t22 = (v6430 + v6442)
   t23 = (v6446 - v6442)
   t24 = (v6470 + v6454)
   t25 = (v7236 * v7223)
   t26 = concat(0x0, (0xe6 - extract<7:0>(v7238)))
   t27 = concat(0x0, zext<16>((0xe6 - extract<7:0>(v7238))))
   t28 = concat(extract<63:8>(v7403), ((0xe6 - extract<7:0>(v7238)) + extract<7:0>(v7238)))
   t29 = (v7697 ^ v7519)
   t30 = (v7772 * v7532)
   t31 = (v7774 + v7766)
   t32 = (v7805 - v7090)
   t33 = (v7797 + v7807)
   t34 = zext<?>(v7853)
   t35 = zext<?>(v7856)
   t36 = zext<?>(v7913)
   t37 = zext<?>(v7930)
   t38 = (v7938 >> 0x1b)
   t39 = zext<?>(v7947)
   t40 = zext<?>(v7950)
   t41 = concat(0x0, (((v7974 | v7978) == 1) ? 0x1 : 0x0))
   t42 = concat(0x0, (((~(v7974) & ~(v7978)) == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v7984)
   t44 = zext<?>(v7993)
   t45 = (v7985 << 0x1b)
   t46 = (v7931 | v8001)
   t47 = (v7558 >> 0x36)
   t48 = concat(0x0, (((~(v8031) & ~(v8035)) == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v8039)
   t50 = zext<?>(v8047)
   t51 = zext<?>(v8055)
   t52 = (v8064 & v8008)
   t53 = (v8056 << 0x36)
   t54 = (v8066 - v7090)
   t55 = (v8080 + v8073)
   t56 = (v7778 - v8212)
   t57 = (v8479 + v8224)
   t58 = (v8498 + v8224)
   t59 = (v8517 + v8224)
   t60 = (v8534 + v8216)
   t61 = (v8620 + v8216)
   t62 = (v8632 + v8216)
   t63 = (v8655 + v8216)
   t64 = (v10092 ^ v10088)
   t65 = (v10094 * v10088)
   t66 = (v10105 >> 0x3c)
   t67 = (v10114 >> 0x20)
   t68 = (v10116 >> (zext<64>(extract<7:0>(v10107)) & 0x3f))
   t69 = (v10132 ^ v10130)
   t70 = (v10136 * v10130)
   t71 = (v10147 >> 0x3c)
   t72 = (v10156 >> 0x20)
   t73 = (v10158 >> (zext<64>(extract<7:0>(v10149)) & 0x3f))
   t74 = (v10123 ^ v10101)
   t75 = (v10172 * v10088)
   t76 = (v10165 ^ v10143)
   t77 = (v10183 * v10130)
   t78 = (v10179 ^ v10190)
   t79 = (v10201 ^ v10194)
   t80 = (v10227 ^ v10223)
   t81 = (v10229 * v10223)
   t82 = (v10240 >> 0x3c)
   t83 = (v10249 >> 0x20)
   t84 = (v10251 >> (zext<64>(extract<7:0>(v10242)) & 0x3f))
   t85 = (v10258 ^ v10236)
   t86 = (v10265 * v10223)
   t87 = (v10272 ^ v10190)
   t88 = (v10283 ^ v10276)
   t89 = (v10307 ^ v10305)
   t90 = (v10311 * v10305)
   t91 = (v10322 >> 0x3c)
   t92 = (v10331 >> 0x20)
   t93 = (v10333 >> (zext<64>(extract<7:0>(v10324)) & 0x3f))
   t94 = (v10340 ^ v10318)
   t95 = (v10347 * v10305)
   t96 = (v10354 ^ v10190)
   t97 = (v10365 ^ v10358)
   t98 = (v10427 | v10210)
   t99 = (v10429 | v10374)
  t100 = concat(0x0, ((v10448 == 1) ? 0x1 : 0x0))
  t101 = (v10454 ^ v10452)
  t102 = (v10456 * v10452)
  t103 = (v10467 >> 0x3c)
  t104 = (v10476 >> 0x20)
  t105 = (v10478 >> (zext<64>(extract<7:0>(v10469)) & 0x3f))
  t106 = zext<?>(v10492)
  t107 = (v10485 ^ v10463)
  t108 = (v10511 * v10452)
  t109 = (v10518 ^ v10190)
  t110 = (v10522 - v10080)
  t111 = (v10529 - v10423)
  t112 = (v10545 + v10537)
  t113 = (v10547 * v10493)
  t114 = (v10423 + v10613)
  t115 = (v10617 + v10080)
  t116 = (v10635 - v10613)
  t117 = (v10662 - v10619)
  t118 = (v10643 - v10685)
  t119 = (v10697 + v10689)
  t120 = (v10619 + v7415)
  t121 = (v10707 + v10685)
  t122 = (v10723 + v10715)
  t123 = (v10725 + v10742)
  t124 = zext<?>(v10769)
  t125 = zext<?>(v10772)
  t126 = zext<?>(v10780)
  t127 = zext<?>(v10791)
  t128 = zext<?>(v10796)
  t129 = zext<?>(v10804)
  t130 = zext<?>(v10813)
  t131 = zext<?>(v10816)
  t132 = zext<?>(v10825)
  t133 = (v10833 >> 0x17)
  t134 = (v10842 >> 0x16)
  t135 = zext<?>(v10851)
  t136 = concat(0x0, ((v10868 == 1) ? 0x1 : 0x0))
  t137 = concat(0x0, (((~(v10885) & ~(v10889)) == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v10893)
  t139 = zext<?>(v10904)
  t140 = zext<?>(v10909)
  t141 = zext<?>(v10917)
  t142 = zext<?>(v10926)
  t143 = zext<?>(v10935)
  t144 = (v10927 << 0x17)
  t145 = (v10826 | v10943)
  t146 = (v10959 >> 0x2e)
  t147 = (v10957 >> 0x2d)
  t148 = zext<?>(v10975)
  t149 = concat(0x0, ((v10995 == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v10999)
  t151 = concat(0x0, ((v11016 == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v11024)
  t153 = zext<?>(v11039)
  t154 = concat(0x0, ((v11046 == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v11050)
  t156 = concat(0x0, (((~(v11067) & ~(v11071)) == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v11119)
  t158 = zext<?>(v11127)
  t159 = zext<?>(v11135)
  t160 = zext<?>(v11144)
  t161 = (v11153 & v10950)
  t162 = zext<?>(v11162)
  t163 = (v11163 << 0x2e)
  t164 = (v11155 | v11171)
  t165 = (v11185 - v11178)
  t166 = (v11235 - v11203)
  t167 = (v11187 - v11249)
  t168 = (v11265 - v11203)
  t169 = -(v11203)
  t170 = (v11203 + v11245)
  t171 = (v11267 - v11245)
  t172 = (v11275 - v11245)
  t173 = (v11307 | v10410)
  t174 = (v11291 * v11309)
  t175 = (v11283 + v11316)
  t176 = (v11257 - v11316)
  t177 = (v11299 - v11316)
  t178 = (v11322 + v11348)
  t179 = (v11338 - v11348)
  t180 = (v11368 + v11352)
  t181 = (v11391 * v7223)
  t182 = (v11423 | v11320)
  t183 = (v11459 | v11430)
  t184 = (v11393 * v11461)
  t185 = (v11468 + v7238)
  t186 = (v11111 - v11544)
  t187 = (v11554 + v11544)
  t188 = (v11592 | v11320)
  t189 = (v11615 | v11599)
  t190 = (v11633 * v11629)
  t191 = (v11622 * v11631)
  t192 = (v11645 * v11639)
  t193 = (v11647 + v11635)
  t194 = (v11631 * v11643)
  t195 = (v11671 * v11639)
  t196 = (v11678 + v11659)
  t197 = (v11667 + v11682)
  t198 = (v11682 + v11663)
  t199 = (v11698 - v11706)
  t200 = (v11706 + v11651)
  t201 = (v11718 + v11726)
  t202 = (v12260 * v11320)
  t203 = (v12244 - v12262)
  t204 = (v12236 - v12262)
  t205 = (v12252 + v12262)
  t206 = (v12274 - v12290)
  t207 = (v12282 + v12290)
  t208 = (v12302 + v12312)
  t209 = (v12326 * v12324)
  t210 = (v12332 + v12324)
  t211 = (v12353 - v12355)
  t212 = (v12365 + v12355)
  t213 = concat(extract<63:8>(v12262), 0xb4)
  t214 = zext<?>(v12401)
  t215 = concat(extract<63:8>(v12262), 0x1)
  t216 = (v12413 | v10285)
  t217 = (v12415 | v10203)
  t218 = concat(extract<63:8>(v12316), ((v12434 == 0) ? 0x1 : 0x0))
  t219 = zext<?>(v12603)
  t220 = (v12637 * v12633)
  t221 = (v12639 + v12631)
  t222 = -(v12631)
  t223 = (v12661 * v12633)
  t224 = (v12663 + v12653)
  t225 = (v12675 + v12643)
  t226 = (v12719 + v12711)
  t227 = (v12721 * v11430)
  t228 = (v12733 - v12729)
  t229 = (v12729 + v12702)
  t230 = (v12757 + v12749)
  t231 = (v12759 + v12767)
  t232 = (v12907 * v12903)
  t233 = (v12895 + v12909)
  t234 = (v12936 ^ v12355)
  t235 = (v12909 - v12921)
  t236 = (v12944 + v12951)
  t237 = (v12959 * v11320)
  t238 = (v12971 * v12905)
  t239 = (v12977 * v12905)
  t240 = (v12921 + v12967)
  t241 = (v12973 + v12988)
  t242 = (v12984 - v12988)
  t243 = (v13014 + v12951)
  t244 = (v13021 - v12967)
  t245 = (v12996 + v13037)
  t246 = (v13029 - v13037)
  t247 = (v13057 + v13049)
  t248 = (v13067 + v13041)
  t249 = (v13295 * v13287)
  t250 = (v13287 - v13297)
  t251 = (v13281 + v13301)
  t252 = (v13301 - v13319)
  t253 = (v13331 + v13323)
  t254 = (v13369 + v13309)
  t255 = (v13377 + v13319)
  t256 = (v13385 + v13341)
  t257 = (v13393 + v10748)
  t258 = (v13409 + v13401)
  t259 = (v13573 * v13571)
  t260 = (v13579 >> 0x20)
  t261 = (v13588 >> 0x3c)
  t262 = (v13581 >> (zext<64>(extract<7:0>(v13590)) & 0x3f))
  t263 = (v13597 ^ v13575)
  t264 = (v13604 * v13571)
  t265 = (v13611 ^ v13569)
  t266 = (v13622 * v13615)
  t267 = (v13628 ^ v13569)
  t268 = (v13630 ^ v13624)
  t269 = (v13644 * v13615)
  t270 = (v13650 ^ v13646)
  t271 = (v13659 * v13615)
  t272 = (v13665 - v13661)
  t273 = extract<63:56>(v2048)
  t274 = extract<55:48>(v2048)
  t275 = extract<47:40>(v2048)
  t276 = extract<39:32>(v2048)
  t277 = extract<31:24>(v2048)
  t278 = extract<23:16>(v2048)
  t279 = extract<15:8>(v2048)
  t280 = extract<63:56>(v2050)
  t281 = extract<55:48>(v2050)
  t282 = extract<47:40>(v2050)
  t283 = extract<39:32>(v2050)
  t284 = extract<31:24>(v2050)
  t285 = extract<23:16>(v2050)
  t286 = extract<15:8>(v2050)
  t287 = extract<63:56>(v2054)
  t288 = extract<55:48>(v2054)
  t289 = extract<47:40>(v2054)
  t290 = extract<39:32>(v2054)
  t291 = extract<31:24>(v2054)
  t292 = extract<23:16>(v2054)
  t293 = extract<15:8>(v2054)
  t294 = extract<63:56>(v2058)
  t295 = extract<55:48>(v2058)
  t296 = extract<47:40>(v2058)
  t297 = extract<39:32>(v2058)
  t298 = extract<31:24>(v2058)
  t299 = extract<23:16>(v2058)
  t300 = extract<15:8>(v2058)
  t301 = extract<63:56>(v2056)
  t302 = extract<55:48>(v2056)
  t303 = extract<47:40>(v2056)
  t304 = extract<39:32>(v2056)
  t305 = extract<31:24>(v2056)
  t306 = extract<23:16>(v2056)
  t307 = extract<15:8>(v2056)
  t308 = extract<63:56>(v2051)
  t309 = extract<55:48>(v2051)
  t310 = extract<47:40>(v2051)
  t311 = extract<39:32>(v2051)
  t312 = extract<31:24>(v2051)
  t313 = extract<23:16>(v2051)
  t314 = extract<15:8>(v2051)
  t315 = extract<63:56>(v2053)
  t316 = extract<55:48>(v2053)
  t317 = extract<47:40>(v2053)
  t318 = extract<39:32>(v2053)
  t319 = extract<31:24>(v2053)
  t320 = extract<23:16>(v2053)
  t321 = extract<15:8>(v2053)
  t322 = extract<63:56>(v2055)
  t323 = extract<55:48>(v2055)
  t324 = extract<47:40>(v2055)
  t325 = extract<39:32>(v2055)
  t326 = extract<31:24>(v2055)
  t327 = extract<23:16>(v2055)
  t328 = extract<15:8>(v2055)
  t329 = extract<63:56>(v2057)
  t330 = extract<55:48>(v2057)
  t331 = extract<47:40>(v2057)
  t332 = extract<39:32>(v2057)
  t333 = extract<31:24>(v2057)
  t334 = extract<23:16>(v2057)
  t335 = extract<15:8>(v2057)
  t336 = extract<63:56>(v2403)
  t337 = extract<55:48>(v2403)
  t338 = extract<47:40>(v2403)
  t339 = extract<39:32>(v2403)
  t340 = extract<31:24>(v2403)
  t341 = extract<23:16>(v2403)
  t342 = extract<15:8>(v2403)
  t343 = extract<63:56>(v2059)
  t344 = extract<55:48>(v2059)
  t345 = extract<47:40>(v2059)
  t346 = extract<39:32>(v2059)
  t347 = extract<31:24>(v2059)
  t348 = extract<23:16>(v2059)
  t349 = extract<15:8>(v2059)
  t350 = extract<63:56>(v2049)
  t351 = extract<55:48>(v2049)
  t352 = extract<47:40>(v2049)
  t353 = extract<39:32>(v2049)
  t354 = extract<31:24>(v2049)
  t355 = extract<23:16>(v2049)
  t356 = extract<15:8>(v2049)
  t357 = extract<63:56>(v2951)
  t358 = extract<55:48>(v2951)
  t359 = extract<47:40>(v2951)
  t360 = extract<39:32>(v2951)
  t361 = extract<31:24>(v2951)
  t362 = extract<23:16>(v2951)
  t363 = extract<15:8>(v2951)
  t364 = extract<63:56>(v3523)
  t365 = extract<55:48>(v3523)
  t366 = extract<47:40>(v3523)
  t367 = extract<39:32>(v3523)
  t368 = extract<31:24>(v3523)
  t369 = extract<23:16>(v3523)
  t370 = extract<15:8>(v3523)
  t371 = extract<63:56>(v3536)
  t372 = extract<55:48>(v3536)
  t373 = extract<47:40>(v3536)
  t374 = extract<39:32>(v3536)
  t375 = extract<31:24>(v3536)
  t376 = extract<23:16>(v3536)
  t377 = extract<15:8>(v3536)
  t378 = extract<63:56>(v3551)
  t379 = extract<55:48>(v3551)
  t380 = extract<47:40>(v3551)
  t381 = extract<39:32>(v3551)
  t382 = extract<31:24>(v3551)
  t383 = extract<23:16>(v3551)
  t384 = extract<15:8>(v3551)
  t385 = extract<63:56>(v3564)
  t386 = extract<55:48>(v3564)
  t387 = extract<47:40>(v3564)
  t388 = extract<39:32>(v3564)
  t389 = extract<31:24>(v3564)
  t390 = extract<23:16>(v3564)
  t391 = extract<15:8>(v3564)
  t392 = extract<63:56>(v3577)
  t393 = extract<55:48>(v3577)
  t394 = extract<47:40>(v3577)
  t395 = extract<39:32>(v3577)
  t396 = extract<31:24>(v3577)
  t397 = extract<23:16>(v3577)
  t398 = extract<15:8>(v3577)
  t399 = extract<63:56>(v3590)
  t400 = extract<55:48>(v3590)
  t401 = extract<47:40>(v3590)
  t402 = extract<39:32>(v3590)
  t403 = extract<31:24>(v3590)
  t404 = extract<23:16>(v3590)
  t405 = extract<15:8>(v3590)
  t406 = extract<63:56>(v3603)
  t407 = extract<55:48>(v3603)
  t408 = extract<47:40>(v3603)
  t409 = extract<39:32>(v3603)
  t410 = extract<31:24>(v3603)
  t411 = extract<23:16>(v3603)
  t412 = extract<15:8>(v3603)
  t413 = extract<63:56>(v3616)
  t414 = extract<55:48>(v3616)
  t415 = extract<47:40>(v3616)
  t416 = extract<39:32>(v3616)
  t417 = extract<31:24>(v3616)
  t418 = extract<23:16>(v3616)
  t419 = extract<15:8>(v3616)
  t420 = extract<63:56>(v3655)
  t421 = extract<55:48>(v3655)
  t422 = extract<47:40>(v3655)
  t423 = extract<39:32>(v3655)
  t424 = extract<31:24>(v3655)
  t425 = extract<23:16>(v3655)
  t426 = extract<15:8>(v3655)
  t427 = extract<63:56>(v5176)
  t428 = extract<55:48>(v5176)
  t429 = extract<47:40>(v5176)
  t430 = extract<39:32>(v5176)
  t431 = extract<31:24>(v5176)
  t432 = extract<23:16>(v5176)
  t433 = extract<15:8>(v5176)
  t434 = extract<63:56>(v5444)
  t435 = extract<55:48>(v5444)
  t436 = extract<47:40>(v5444)
  t437 = extract<39:32>(v5444)
  t438 = extract<31:24>(v5444)
  t439 = extract<23:16>(v5444)
  t440 = extract<15:8>(v5444)
  t441 = extract<63:56>(v5528)
  t442 = extract<55:48>(v5528)
  t443 = extract<47:40>(v5528)
  t444 = extract<39:32>(v5528)
  t445 = extract<31:24>(v5528)
  t446 = extract<23:16>(v5528)
  t447 = extract<15:8>(v5528)
  t448 = extract<63:56>(v5614)
  t449 = extract<55:48>(v5614)
  t450 = extract<47:40>(v5614)
  t451 = extract<39:32>(v5614)
  t452 = extract<31:24>(v5614)
  t453 = extract<23:16>(v5614)
  t454 = extract<15:8>(v5614)
  t455 = extract<63:56>(v5643)
  t456 = extract<55:48>(v5643)
  t457 = extract<47:40>(v5643)
  t458 = extract<39:32>(v5643)
  t459 = extract<31:24>(v5643)
  t460 = extract<23:16>(v5643)
  t461 = extract<15:8>(v5643)
  t462 = extract<63:56>(v5854)
  t463 = extract<55:48>(v5854)
  t464 = extract<47:40>(v5854)
  t465 = extract<39:32>(v5854)
  t466 = extract<31:24>(v5854)
  t467 = extract<23:16>(v5854)
  t468 = extract<15:8>(v5854)
  t469 = extract<63:56>(v5909)
  t470 = extract<55:48>(v5909)
  t471 = extract<47:40>(v5909)
  t472 = extract<39:32>(v5909)
  t473 = extract<31:24>(v5909)
  t474 = extract<23:16>(v5909)
  t475 = extract<15:8>(v5909)
  t476 = extract<63:56>(v5930)
  t477 = extract<55:48>(v5930)
  t478 = extract<47:40>(v5930)
  t479 = extract<39:32>(v5930)
  t480 = extract<31:24>(v5930)
  t481 = extract<23:16>(v5930)
  t482 = extract<15:8>(v5930)
  t483 = extract<63:56>(v5889)
  t484 = extract<55:48>(v5889)
  t485 = extract<47:40>(v5889)
  t486 = extract<39:32>(v5889)
  t487 = extract<31:24>(v5889)
  t488 = extract<23:16>(v5889)
  t489 = extract<15:8>(v5889)
  t490 = extract<63:56>(v6334)
  t491 = extract<55:48>(v6334)
  t492 = extract<47:40>(v6334)
  t493 = extract<39:32>(v6334)
  t494 = extract<31:24>(v6334)
  t495 = extract<23:16>(v6334)
  t496 = extract<15:8>(v6334)
  t497 = extract<63:56>(v6363)
  t498 = extract<55:48>(v6363)
  t499 = extract<47:40>(v6363)
  t500 = extract<39:32>(v6363)
  t501 = extract<31:24>(v6363)
  t502 = extract<23:16>(v6363)
  t503 = extract<15:8>(v6363)
  t504 = extract<63:56>(v6474)
  t505 = extract<55:48>(v6474)
  t506 = extract<47:40>(v6474)
  t507 = extract<39:32>(v6474)
  t508 = extract<31:24>(v6474)
  t509 = extract<23:16>(v6474)
  t510 = extract<15:8>(v6474)
  t511 = extract<63:56>(v6910)
  t512 = extract<55:48>(v6910)
  t513 = extract<47:40>(v6910)
  t514 = extract<39:32>(v6910)
  t515 = extract<31:24>(v6910)
  t516 = extract<23:16>(v6910)
  t517 = extract<15:8>(v6910)
  t518 = extract<63:56>(v7223)
  t519 = extract<55:48>(v7223)
  t520 = extract<47:40>(v7223)
  t521 = extract<39:32>(v7223)
  t522 = extract<31:24>(v7223)
  t523 = extract<23:16>(v7223)
  t524 = extract<15:8>(v7223)
  t525 = extract<63:56>(v7238)
  t526 = extract<55:48>(v7238)
  t527 = extract<47:40>(v7238)
  t528 = extract<39:32>(v7238)
  t529 = extract<31:24>(v7238)
  t530 = extract<23:16>(v7238)
  t531 = extract<15:8>(v7238)
  t532 = extract<63:56>(v7428)
  t533 = extract<55:48>(v7428)
  t534 = extract<47:40>(v7428)
  t535 = extract<39:32>(v7428)
  t536 = extract<31:24>(v7428)
  t537 = extract<23:16>(v7428)
  t538 = extract<15:8>(v7428)
  t539 = extract<63:56>(v7454)
  t540 = extract<55:48>(v7454)
  t541 = extract<47:40>(v7454)
  t542 = extract<39:32>(v7454)
  t543 = extract<31:24>(v7454)
  t544 = extract<23:16>(v7454)
  t545 = extract<15:8>(v7454)
  t546 = extract<63:56>(v7467)
  t547 = extract<55:48>(v7467)
  t548 = extract<47:40>(v7467)
  t549 = extract<39:32>(v7467)
  t550 = extract<31:24>(v7467)
  t551 = extract<23:16>(v7467)
  t552 = extract<15:8>(v7467)
  t553 = extract<63:56>(v7519)
  t554 = extract<55:48>(v7519)
  t555 = extract<47:40>(v7519)
  t556 = extract<39:32>(v7519)
  t557 = extract<31:24>(v7519)
  t558 = extract<23:16>(v7519)
  t559 = extract<15:8>(v7519)
  t560 = extract<63:56>(v7532)
  t561 = extract<55:48>(v7532)
  t562 = extract<47:40>(v7532)
  t563 = extract<39:32>(v7532)
  t564 = extract<31:24>(v7532)
  t565 = extract<23:16>(v7532)
  t566 = extract<15:8>(v7532)
  t567 = extract<63:56>(v7545)
  t568 = extract<55:48>(v7545)
  t569 = extract<47:40>(v7545)
  t570 = extract<39:32>(v7545)
  t571 = extract<31:24>(v7545)
  t572 = extract<23:16>(v7545)
  t573 = extract<15:8>(v7545)
  t574 = extract<63:56>(v7560)
  t575 = extract<55:48>(v7560)
  t576 = extract<47:40>(v7560)
  t577 = extract<39:32>(v7560)
  t578 = extract<31:24>(v7560)
  t579 = extract<23:16>(v7560)
  t580 = extract<15:8>(v7560)
  t581 = extract<63:56>(v7599)
  t582 = extract<55:48>(v7599)
  t583 = extract<47:40>(v7599)
  t584 = extract<39:32>(v7599)
  t585 = extract<31:24>(v7599)
  t586 = extract<23:16>(v7599)
  t587 = extract<15:8>(v7599)
  t588 = extract<63:56>(v7705)
  t589 = extract<55:48>(v7705)
  t590 = extract<47:40>(v7705)
  t591 = extract<39:32>(v7705)
  t592 = extract<31:24>(v7705)
  t593 = extract<23:16>(v7705)
  t594 = extract<15:8>(v7705)
  t595 = extract<31:0>(v7558)
  t596 = (v7853 & 0x7ffffff)
  t597 = (0x43168 + extract<31:0>(v7558))
  t598 = (v7913 & 0x7ffffff)
  t599 = extract<31:0>(v7940)
  t600 = (v7947 & 0x7ffffff)
  t601 = (v7856 - v7930)
  t602 = (extract<31:0>(v7940) + extract<31:0>(v7982))
  t603 = (0x7ffffff & v7984)
  t604 = (v7950 - v7993)
  t605 = (extract<31:0>(v7980) & extract<31:0>(v7982))
  t606 = (v8039 | extract<31:0>(v8037))
  t607 = (v8047 + extract<31:0>(v8015))
  t608 = extract<63:56>(v8601)
  t609 = extract<55:48>(v8601)
  t610 = extract<47:40>(v8601)
  t611 = extract<39:32>(v8601)
  t612 = extract<31:24>(v8601)
  t613 = extract<23:16>(v8601)
  t614 = extract<15:8>(v8601)
  t615 = extract<63:56>(v8636)
  t616 = extract<55:48>(v8636)
  t617 = extract<47:40>(v8636)
  t618 = extract<39:32>(v8636)
  t619 = extract<31:24>(v8636)
  t620 = extract<23:16>(v8636)
  t621 = extract<15:8>(v8636)
  t622 = extract<63:56>(v9215)
  t623 = extract<55:48>(v9215)
  t624 = extract<47:40>(v9215)
  t625 = extract<39:32>(v9215)
  t626 = extract<31:24>(v9215)
  t627 = extract<23:16>(v9215)
  t628 = extract<15:8>(v9215)
  t629 = extract<63:56>(v9230)
  t630 = extract<55:48>(v9230)
  t631 = extract<47:40>(v9230)
  t632 = extract<39:32>(v9230)
  t633 = extract<31:24>(v9230)
  t634 = extract<23:16>(v9230)
  t635 = extract<15:8>(v9230)
  t636 = extract<63:56>(v9247)
  t637 = extract<55:48>(v9247)
  t638 = extract<47:40>(v9247)
  t639 = extract<39:32>(v9247)
  t640 = extract<31:24>(v9247)
  t641 = extract<23:16>(v9247)
  t642 = extract<15:8>(v9247)
  t643 = extract<63:56>(v9262)
  t644 = extract<55:48>(v9262)
  t645 = extract<47:40>(v9262)
  t646 = extract<39:32>(v9262)
  t647 = extract<31:24>(v9262)
  t648 = extract<23:16>(v9262)
  t649 = extract<15:8>(v9262)
  t650 = extract<63:56>(v10203)
  t651 = extract<55:48>(v10203)
  t652 = extract<47:40>(v10203)
  t653 = extract<39:32>(v10203)
  t654 = extract<31:24>(v10203)
  t655 = extract<23:16>(v10203)
  t656 = extract<15:8>(v10203)
  t657 = extract<63:56>(v10285)
  t658 = extract<55:48>(v10285)
  t659 = extract<47:40>(v10285)
  t660 = extract<39:32>(v10285)
  t661 = extract<31:24>(v10285)
  t662 = extract<23:16>(v10285)
  t663 = extract<15:8>(v10285)
  t664 = extract<63:56>(v10367)
  t665 = extract<55:48>(v10367)
  t666 = extract<47:40>(v10367)
  t667 = extract<39:32>(v10367)
  t668 = extract<31:24>(v10367)
  t669 = extract<23:16>(v10367)
  t670 = extract<15:8>(v10367)
  t671 = (extract<31:0>(v10450) & 0x1)
  t672 = extract<63:56>(v10493)
  t673 = extract<55:48>(v10493)
  t674 = extract<47:40>(v10493)
  t675 = extract<39:32>(v10493)
  t676 = extract<31:24>(v10492)
  t677 = extract<23:16>(v10492)
  t678 = extract<15:8>(v10492)
  t679 = extract<63:56>(v10748)
  t680 = extract<55:48>(v10748)
  t681 = extract<47:40>(v10748)
  t682 = extract<39:32>(v10748)
  t683 = extract<31:24>(v10748)
  t684 = extract<23:16>(v10748)
  t685 = extract<15:8>(v10748)
  t686 = extract<31:0>(v10767)
  t687 = (v10769 & 0x6dee9)
  t688 = (v10772 + v10772)
  t689 = extract<31:0>((v10767 + v10789))
  t690 = (v10791 & 0x7fffff)
  t691 = -(v10780)
  t692 = extract<31:0>((v10767 + v10805))
  t693 = (v10813 + 0x46dee9)
  t694 = (v10816 & 0x7fffff)
  t695 = (extract<31:0>(v10844) & 0xdd729)
  t696 = (v10796 - 0x46dee9)
  t697 = (v10825 - v10796)
  t698 = (extract<31:0>(v10835) + extract<31:0>(v10874))
  t699 = extract<31:0>((v10894 + v10902))
  t700 = (v10904 & 0x7fffff)
  t701 = (v10904 - v10851)
  t702 = (v10917 - extract<31:0>(v10891))
  t703 = (0x7fffff & v10926)
  t704 = (extract<31:0>(v10968) & 0x17aac)
  t705 = (v10893 & 0x7fffff)
  t706 = (extract<31:0>(v10997) & extract<31:0>(v10874))
  t707 = (v10909 - 0x6eb94)
  t708 = (extract<31:0>(v11022) | v10999)
  t709 = (v10851 + extract<31:0>(v10891))
  t710 = (extract<31:0>(v11048) & extract<31:0>(v10891))
  t711 = (v10935 - v10909)
  t712 = (extract<31:0>(v11113) | v11050)
  t713 = (v11119 | v10975)
  t714 = (v11024 + extract<31:0>(v10961))
  t715 = (v11135 - v11127)
  t716 = (v11144 + 0xbd56)
  t717 = extract<63:56>(v11372)
  t718 = extract<55:48>(v11372)
  t719 = extract<47:40>(v11372)
  t720 = extract<39:32>(v11372)
  t721 = extract<31:24>(v11372)
  t722 = extract<23:16>(v11372)
  t723 = extract<15:8>(v11372)
  t724 = extract<63:56>(v11430)
  t725 = extract<55:48>(v11430)
  t726 = extract<47:40>(v11430)
  t727 = extract<39:32>(v11430)
  t728 = extract<31:24>(v11430)
  t729 = extract<23:16>(v11430)
  t730 = extract<15:8>(v11430)
  t731 = extract<63:56>(v11320)
  t732 = extract<55:48>(v11320)
  t733 = extract<47:40>(v11320)
  t734 = extract<39:32>(v11320)
  t735 = extract<31:24>(v11320)
  t736 = extract<23:16>(v11320)
  t737 = extract<15:8>(v11320)
  t738 = extract<63:56>(v11472)
  t739 = extract<55:48>(v11472)
  t740 = extract<47:40>(v11472)
  t741 = extract<39:32>(v11472)
  t742 = extract<31:24>(v11472)
  t743 = extract<23:16>(v11472)
  t744 = extract<15:8>(v11472)
  t745 = extract<63:56>(v11571)
  t746 = extract<55:48>(v11571)
  t747 = extract<47:40>(v11571)
  t748 = extract<39:32>(v11571)
  t749 = extract<31:24>(v11571)
  t750 = extract<23:16>(v11571)
  t751 = extract<15:8>(v11571)
  t752 = extract<31:0>(v12394)
  t753 = extract<63:56>(v12438)
  t754 = extract<55:48>(v12438)
  t755 = extract<47:40>(v12438)
  t756 = extract<39:32>(v12438)
  t757 = extract<31:24>(v12438)
  t758 = extract<23:16>(v12438)
  t759 = extract<15:8>(v12438)
  t760 = extract<63:56>(v12451)
  t761 = extract<55:48>(v12451)
  t762 = extract<47:40>(v12451)
  t763 = extract<39:32>(v12451)
  t764 = extract<31:24>(v12451)
  t765 = extract<23:16>(v12451)
  t766 = extract<15:8>(v12451)
  t767 = extract<63:56>(v12464)
  t768 = extract<55:48>(v12464)
  t769 = extract<47:40>(v12464)
  t770 = extract<39:32>(v12464)
  t771 = extract<31:24>(v12464)
  t772 = extract<23:16>(v12464)
  t773 = extract<15:8>(v12464)
  t774 = extract<63:56>(v12490)
  t775 = extract<55:48>(v12490)
  t776 = extract<47:40>(v12490)
  t777 = extract<39:32>(v12490)
  t778 = extract<31:24>(v12490)
  t779 = extract<23:16>(v12490)
  t780 = extract<15:8>(v12490)
  t781 = extract<63:56>(v11730)
  t782 = extract<55:48>(v11730)
  t783 = extract<47:40>(v11730)
  t784 = extract<39:32>(v11730)
  t785 = extract<31:24>(v11730)
  t786 = extract<23:16>(v11730)
  t787 = extract<15:8>(v11730)
  t788 = extract<63:56>(v12316)
  t789 = extract<55:48>(v12316)
  t790 = extract<47:40>(v12316)
  t791 = extract<39:32>(v12316)
  t792 = extract<31:24>(v12316)
  t793 = extract<23:16>(v12316)
  t794 = extract<15:8>(v12316)
  t795 = extract<63:56>(v12377)
  t796 = extract<55:48>(v12377)
  t797 = extract<47:40>(v12377)
  t798 = extract<39:32>(v12377)
  t799 = extract<31:24>(v12377)
  t800 = extract<23:16>(v12377)
  t801 = extract<15:8>(v12377)
  t802 = extract<63:56>(v12336)
  t803 = extract<55:48>(v12336)
  t804 = extract<47:40>(v12336)
  t805 = extract<39:32>(v12336)
  t806 = extract<31:24>(v12336)
  t807 = extract<23:16>(v12336)
  t808 = extract<15:8>(v12336)
  t809 = ((v12434 == 0) ? 0x1 : 0x0)
  t810 = zext<?>(v12602)
  t811 = extract<63:56>(v12679)
  t812 = extract<55:48>(v12679)
  t813 = extract<47:40>(v12679)
  t814 = extract<39:32>(v12679)
  t815 = extract<31:24>(v12679)
  t816 = extract<23:16>(v12679)
  t817 = extract<15:8>(v12679)
  t818 = extract<63:56>(v12771)
  t819 = extract<55:48>(v12771)
  t820 = extract<47:40>(v12771)
  t821 = extract<39:32>(v12771)
  t822 = extract<31:24>(v12771)
  t823 = extract<23:16>(v12771)
  t824 = extract<15:8>(v12771)
  t825 = extract<63:56>(v13071)
  t826 = extract<55:48>(v13071)
  t827 = extract<47:40>(v13071)
  t828 = extract<39:32>(v13071)
  t829 = extract<31:24>(v13071)
  t830 = extract<23:16>(v13071)
  t831 = extract<15:8>(v13071)
  t832 = extract<63:56>(v13465)
  t833 = extract<55:48>(v13465)
  t834 = extract<47:40>(v13465)
  t835 = extract<39:32>(v13465)
  t836 = extract<31:24>(v13465)
  t837 = extract<23:16>(v13465)
  t838 = extract<15:8>(v13465)
  t839 = extract<63:56>(v13497)
  t840 = extract<55:48>(v13497)
  t841 = extract<47:40>(v13497)
  t842 = extract<39:32>(v13497)
  t843 = extract<31:24>(v13497)
  t844 = extract<23:16>(v13497)
  t845 = extract<15:8>(v13497)
  t846 = extract<63:56>(v13495)
  t847 = extract<55:48>(v13495)
  t848 = extract<47:40>(v13495)
  t849 = extract<39:32>(v13495)
  t850 = extract<31:24>(v13495)
  t851 = extract<23:16>(v13495)
  t852 = extract<15:8>(v13495)
  t853 = extract<7:0>(v13661)
  t854 = (0x2 * extract<7:0>(v13661))
  t855 = (0x3 * extract<7:0>(v13661))
  t856 = (0x4 * extract<7:0>(v13661))
  t857 = (0x5 * extract<7:0>(v13661))
  t858 = (0x6 * extract<7:0>(v13661))
  t859 = (0x7 * extract<7:0>(v13661))
  t860 = (0x8 * extract<7:0>(v13661))
  t861 = (0x9 * extract<7:0>(v13661))
  t862 = (0xa * extract<7:0>(v13661))
  t863 = (0xb * extract<7:0>(v13661))
  t864 = (0xc * extract<7:0>(v13661))
  t865 = (0xd * extract<7:0>(v13661))
  t866 = (0xe * extract<7:0>(v13661))
  t867 = (0xf * extract<7:0>(v13661))
  t868 = (0x10 * extract<7:0>(v13661))
  t869 = (0x11 * extract<7:0>(v13661))
  t870 = (0x12 * extract<7:0>(v13661))
  t871 = (0x13 * extract<7:0>(v13661))
  t872 = (0x14 * extract<7:0>(v13661))
  t873 = (0x15 * extract<7:0>(v13661))
  t874 = (0x16 * extract<7:0>(v13661))
  t875 = (0x17 * extract<7:0>(v13661))
  t876 = (0x18 * extract<7:0>(v13661))
  t877 = (0x19 * extract<7:0>(v13661))
  t878 = (0x1a * extract<7:0>(v13661))
  t879 = (0x1b * extract<7:0>(v13661))
  t880 = (0x1c * extract<7:0>(v13661))
  t881 = (0x1d * extract<7:0>(v13661))
  t882 = (0x1e * extract<7:0>(v13661))
  t883 = (0x1f * extract<7:0>(v13661))
  t884 = (0x20 * extract<7:0>(v13661))
  t885 = (0x21 * extract<7:0>(v13661))
  t886 = (0x22 * extract<7:0>(v13661))
  t887 = (0x23 * extract<7:0>(v13661))
  t888 = (0x24 * extract<7:0>(v13661))
  t889 = (0x25 * extract<7:0>(v13661))
  t890 = (0x26 * extract<7:0>(v13661))
  t891 = (0x27 * extract<7:0>(v13661))
  t892 = (0x28 * extract<7:0>(v13661))
  t893 = (0x29 * extract<7:0>(v13661))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1424c0a8f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1423b2ae6: mov rbp, rsp
    rbp = v2770;

    // 0x1423b2af0: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1423b2af8: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1423b2b07: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1423b2b2f: mov r11, rsi
    r11 = v2835;

    // 0x1423b2b59: mov rsi, rdi
    rsi = v2882;

    // 0x1423b2b6c: imul r8, rax
    r8 = v2902;

    // 0x1423b2b9a: add r9, qword ptr [r12 + 0x158]
    r9 = t1;

    // 0x1423b2bfc: imul rdi, r9
    rdi = v2997;

    // 0x1423b2c14: mov rax, r10
    rax = v3097;

    // 0x1423b2c45: add rsi, r10
    rsi = v3155;

    // 0x1423b2c48: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1423b2c5a: mov r10, rcx
    r10 = v3175;

    // 0x1423b2c5d: mov r13, rcx
    r13 = v3175;

    // 0x1423b2c60: xor r10, rdi
    r10 = v3177;

    // 0x1423b2c67: mov rcx, r10
    rcx = v3190;

    // 0x1423b2c6e: mov r9, r10
    r9 = v3190;

    // 0x1423b2c82: mov rbx, r13
    rbx = v3181;

    // 0x1423b2c85: xor rbx, r11
    rbx = v3219;

    // 0x1423b2c8c: mov rcx, rbx
    rcx = v3230;

    // 0x1423b2c93: mov r14, rbx
    r14 = v3230;

    // 0x1423b2cb5: mov r11, r13
    r11 = v3181;

    // 0x1423b2cb8: xor r11, r10
    r11 = v3281;

    // 0x1423b2cbf: mov rcx, r11
    rcx = v3292;

    // 0x1423b2cc6: mov rdi, r11
    rdi = v3292;

    // 0x1423b2ce4: mov r11, r13
    r11 = v3181;

    // 0x1423b2ce7: xor r11, r10
    r11 = v3339;

    // 0x1423b2cee: mov rcx, r11
    rcx = v3350;

    // 0x1423b2cf5: mov rbx, r11
    rbx = v3350;

    // 0x1423b2d4c: mov r14, r13
    r14 = v3181;

    // 0x1423b2d4f: xor r14, r10
    r14 = v3459;

    // 0x1423b2d56: mov rcx, r14
    rcx = v3470;

    // 0x1423b2d5d: mov r11, r14
    r11 = v3470;

    // 0x1423b2d6e: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1423b2d79: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1423b2d82: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1423b2d93: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1423b2d9f: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1423b2dab: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1423b2dba: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1423b2dc9: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1423b2dd8: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1423b2e02: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1423b2e3b: mov r10, rdx
    r10 = v3716;

    // 0x1423b2e48: mov r8, rax
    r8 = v3549;

    // 0x1423b2e52: mov rcx, r8
    rcx = v3731;

    // 0x1423b2e59: mov r9, r8
    r9 = v3731;

    // 0x1423b2e60: shr r9, cl
    r9 = v3746;

    // 0x1423b2e66: mov r14, r10
    r14 = v3760;

    // 0x1423b2e81: mov r10, rax
    r10 = v3549;

    // 0x1423b2e8b: mov rcx, r10
    rcx = v3802;

    // 0x1423b2e92: mov rdx, r10
    rdx = v3802;

    // 0x1423b2ebd: mov r11, rax
    r11 = v3549;

    // 0x1423b2ec7: mov rcx, r11
    rcx = v3869;

    // 0x1423b2ece: mov r9, r11
    r9 = v3869;

    // 0x1423b2eec: mov r11, rax
    r11 = v3549;

    // 0x1423b2eef: mov r12, rax
    r12 = v3549;

    // 0x1423b2f00: mov rcx, r11
    rcx = v3940;

    // 0x1423b2f07: mov rbx, r11
    rbx = v3940;

    // 0x1423b2f47: mov rax, r8
    rax = v4029;

    // 0x1423b2f4a: mov r10, qword ptr [rbp - 0x10]
    r10 = v2867;

    // 0x1423b2f5f: sub r8, rdi
    r8 = v4053;

    // 0x1423b2f62: imul r8, rax
    r8 = v4055;

    // 0x1423b2f74: mov r11, rcx
    r11 = v4078;

    // 0x1423b2f85: mov r9, r12
    r9 = v3920;

    // 0x1423b2f8f: mov rcx, r9
    rcx = v4109;

    // 0x1423b2f96: mov r10, r9
    r10 = v4109;

    // 0x1423b2faa: add r8, rdi
    r8 = v4063;

    // 0x1423b2fc1: add rax, r8
    rax = v4156;

    // 0x1423b2fc4: mov r11, rax
    r11 = v4186;

    // 0x1423b2fd1: mov rdi, r13
    rdi = v3181;

    // 0x1423b2fd4: xor rdi, rdx
    rdi = v4196;

    // 0x1423b2fdb: mov rcx, rdi
    rcx = v4207;

    // 0x1423b2fe2: mov rax, rdi
    rax = v4207;

    // 0x1423b2ff6: mov r9, r13
    r9 = v3181;

    // 0x1423b2ff9: xor r9, r8
    r9 = v4236;

    // 0x1423b3000: mov rcx, r9
    rcx = v4247;

    // 0x1423b3007: mov r10, r9
    r10 = v4247;

    // 0x1423b3039: mov r8, r13
    r8 = v3181;

    // 0x1423b303c: xor r8, rdi
    r8 = v4314;

    // 0x1423b3043: mov rcx, r8
    rcx = v4325;

    // 0x1423b304a: mov r9, r8
    r9 = v4325;

    // 0x1423b306b: mov r10, qword ptr [rbp - 0x80]
    r10 = v3052;

    // 0x1423b3090: imul r8, rdi
    r8 = v4405;

    // 0x1423b3094: mov rbx, r8
    rbx = v4426;

    // 0x1423b30ae: mov r8, r13
    r8 = v3181;

    // 0x1423b30b1: xor r8, rdi
    r8 = v4441;

    // 0x1423b30b8: mov rcx, r8
    rcx = v4463;

    // 0x1423b30bf: mov r9, r8
    r9 = v4463;

    // 0x1423b30ed: mov r12, qword ptr [rcx + rsi]
    r12 = v2970;

    // 0x1423b30ff: mov r8, rsi
    r8 = v4537;

    // 0x1423b310c: mov rsi, r13
    rsi = v3181;

    // 0x1423b310f: xor rsi, rdx
    rsi = v4546;

    // 0x1423b3116: mov rcx, rsi
    rcx = v4557;

    // 0x1423b311d: mov rdi, rsi
    rdi = v4557;

    // 0x1423b3138: mov rax, rdi
    rax = v4597;

    // 0x1423b313b: mov r10, r11
    r10 = v4194;

    // 0x1423b3148: mov r14, rbx
    r14 = v4430;

    // 0x1423b316c: mov rdx, r12
    rdx = v4529;

    // 0x1423b3176: mov rcx, rdx
    rcx = v4680;

    // 0x1423b317d: mov r11, rdx
    r11 = v4680;

    // 0x1423b3184: shr r11, cl
    r11 = v4695;

    // 0x1423b3191: mov rdi, r12
    rdi = v4529;

    // 0x1423b319b: mov rcx, rdi
    rcx = v4720;

    // 0x1423b31a2: mov r9, rdi
    r9 = v4720;

    // 0x1423b31ba: mov rcx, rbx
    rcx = v4661;

    // 0x1423b31c8: mov rbx, r8
    rbx = v4544;

    // 0x1423b31d2: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3097;

    // 0x1423b31d9: lea r8, [r14 + rcx]
    r8 = v4638;

    // 0x1423b31fb: mov r15, rax
    r15 = v4840;

    // 0x1423b3217: mov r9, rcx
    r9 = v4883;

    // 0x1423b322b: mov rdx, r12
    rdx = v4529;

    // 0x1423b3235: mov rcx, rdx
    rcx = v4909;

    // 0x1423b323c: mov rsi, rdx
    rsi = v4909;

    // 0x1423b326f: mov rdx, r12
    rdx = v4529;

    // 0x1423b3279: mov rcx, rdx
    rcx = v4983;

    // 0x1423b3280: mov rsi, rdx
    rsi = v4983;

    // 0x1423b32c0: or r13, rbx
    r13 = v4788;

    // 0x1423b32d1: mov r14, qword ptr [rbp - 0x38]
    r14 = v3022;

    // 0x1423b32d5: or r14, rdx
    r14 = v5107;

    // 0x1423b32d8: mov rax, qword ptr [rbp - 0x18]
    rax = v3564;

    // 0x1423b32dc: sub rax, r12
    rax = t2;

    // 0x1423b32df: mov r9, r15
    r9 = v4846;

    // 0x1423b32e2: or r9, qword ptr [rbp - 0x10]
    r9 = v4413;

    // 0x1423b32e6: or rdx, qword ptr [rbp - 0xa8]
    rdx = v2835;

    // 0x1423b32ed: or r9, rdx
    r9 = v5135;

    // 0x1423b32f0: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4078;

    // 0x1423b32f4: or rdi, r9
    rdi = v5149;

    // 0x1423b32f7: or rdi, r13
    rdi = v5158;

    // 0x1423b32fa: imul rax, rdi
    rax = v5125;

    // 0x1423b32fe: add rax, r12
    rax = t3;

    // 0x1423b330f: mov rbx, r12
    rbx = v4529;

    // 0x1423b3319: mov rcx, rbx
    rcx = v5206;

    // 0x1423b3320: mov rax, rbx
    rax = v5206;

    // 0x1423b3354: sub rax, qword ptr [rbp - 0xd0]
    rax = v5278;

    // 0x1423b335b: sub rax, r10
    rax = v5286;

    // 0x1423b3372: add r8, r10
    r8 = v5312;

    // 0x1423b337a: add r8, rbx
    r8 = v5320;

    // 0x1423b3387: mov rax, qword ptr [rbp - 0x30]
    rax = v3523;

    // 0x1423b338b: imul r10, rax
    r10 = t4;

    // 0x1423b338f: mov r12, qword ptr [rbp - 0xf8]
    r12 = v3590;

    // 0x1423b3396: sub r10, r12
    r10 = t5;

    // 0x1423b3399: mov r15, qword ptr [rbp - 0x78]
    r15 = v4035;

    // 0x1423b339d: imul r10, r15
    r10 = v5350;

    // 0x1423b33a1: sub rax, r12
    rax = t6;

    // 0x1423b33a4: sub rax, r10
    rax = t7;

    // 0x1423b33a7: add r10, r12
    r10 = t8;

    // 0x1423b33aa: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4840;

    // 0x1423b33ae: or r14, rbx
    r14 = v5388;

    // 0x1423b33b1: or r14, r13
    r14 = v5087;

    // 0x1423b33b4: or r13, rbx
    r13 = v5388;

    // 0x1423b33b7: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4413;

    // 0x1423b33bb: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4078;

    // 0x1423b33bf: or rcx, rbx
    rcx = v5411;

    // 0x1423b33c2: or rcx, r13
    rcx = v5415;

    // 0x1423b33c5: imul rax, rcx
    rax = v5372;

    // 0x1423b33cd: add rax, r10
    rax = t9;

    // 0x1423b33e8: mov r11, qword ptr [rbp - 0x88]
    r11 = v2673;

    // 0x1423b33f6: mov r10, qword ptr [rbp - 0x20]
    r10 = v3616;

    // 0x1423b33fa: mov rax, qword ptr [rbp - 0x108]
    rax = v3536;

    // 0x1423b3401: sub rax, r10
    rax = t10;

    // 0x1423b3407: imul rcx, rax
    rcx = v5509;

    // 0x1423b340b: add rcx, r10
    rcx = t11;

    // 0x1423b3412: mov r15, r11
    r15 = v5481;

    // 0x1423b3430: mov rax, qword ptr [rbp - 0xa0]
    rax = v2794;

    // 0x1423b345d: add r10, r14
    r10 = v5587;

    // 0x1423b3464: mov rax, qword ptr [rbp - 0x18]
    rax = v5176;

    // 0x1423b3479: imul r8, rdi
    r8 = v5627;

    // 0x1423b348a: imul r10, qword ptr [rbp - 0x110]
    r10 = v3577;

    // 0x1423b3499: mov r8, rbx
    r8 = v5413;

    // 0x1423b349c: mov rax, rbx
    rax = v5413;

    // 0x1423b349f: or r8, qword ptr [rbp - 0x68]
    r8 = v4544;

    // 0x1423b34a3: or r8, r9
    r8 = v5149;

    // 0x1423b34b4: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3181;

    // 0x1423b34d5: add rbx, r10
    rbx = v5682;

    // 0x1423b34dc: add rsi, r14
    rsi = v5237;

    // 0x1423b34e3: add r8, rsi
    r8 = v5710;

    // 0x1423b34eb: add r8, rbx
    r8 = v5698;

    // 0x1423b3503: imul r8, r12
    r8 = t12;

    // 0x1423b3507: or rdx, rax
    rdx = v5660;

    // 0x1423b350a: mov r11, rax
    r11 = v5660;

    // 0x1423b351b: mov rcx, rdx
    rcx = v5770;

    // 0x1423b3522: add rcx, r8
    rcx = v5757;

    // 0x1423b352d: imul rsi, r12
    rsi = t13;

    // 0x1423b353b: add r8, rsi
    r8 = t14;

    // 0x1423b353e: imul r12, r10
    r12 = t15;

    // 0x1423b3542: add r8, rdx
    r8 = v5802;

    // 0x1423b3545: add r12, rdx
    r12 = v5810;

    // 0x1423b3548: imul r8, qword ptr [rbp - 0x10]
    r8 = v5814;

    // 0x1423b354d: add rcx, r8
    rcx = t16;

    // 0x1423b3550: sub r12, r8
    r12 = t17;

    // 0x1423b3557: add r12, rcx
    r12 = v5834;

    // 0x1423b356b: imul rax, rdi
    rax = v5873;

    // 0x1423b357c: imul r14, qword ptr [rbp - 0x118]
    r14 = v3603;

    // 0x1423b358e: imul rax, rdi
    rax = v5893;

    // 0x1423b359f: imul rcx, qword ptr [rbp - 0x20]
    rcx = v3616;

    // 0x1423b35a8: imul rdi, qword ptr [rbp - 0x40]
    rdi = v2951;

    // 0x1423b35b7: add rax, rdi
    rax = t18;

    // 0x1423b35c8: mov rax, qword ptr [rbp - 0x90]
    rax = v3642;

    // 0x1423b35cf: mov rcx, rax
    rcx = v5951;

    // 0x1423b35e0: mov r12, rax
    r12 = v5951;

    // 0x1423b35ea: add rdx, rcx
    rdx = v5955;

    // 0x1423b35ed: mov r9, qword ptr [rbp - 0x98]
    r9 = v3629;

    // 0x1423b35f8: add rsi, rdx
    rsi = v5979;

    // 0x1423b35fb: mov rax, qword ptr [rbp - 0xc0]
    rax = v5094;

    // 0x1423b3610: or r8, r11
    r8 = v5768;

    // 0x1423b3613: mov r13, r8
    r13 = v6019;

    // 0x1423b3624: mov rbx, r8
    rbx = v6028;

    // 0x1423b3635: mov rax, r8
    rax = v6028;

    // 0x1423b363b: mov r11, rax
    r11 = v6044;

    // 0x1423b363e: add rdx, rbx
    rdx = v6036;

    // 0x1423b3645: mov rbx, r13
    rbx = v6059;

    // 0x1423b364c: add rbx, rdx
    rbx = v6051;

    // 0x1423b364f: add r11, qword ptr [rbp - 0x40]
    r11 = v5963;

    // 0x1423b3660: mov rax, r12
    rax = v5961;

    // 0x1423b3674: mov rdi, rax
    rdi = v6103;

    // 0x1423b3677: add rdx, rcx
    rdx = v6097;

    // 0x1423b367e: add rsi, rdx
    rsi = v6110;

    // 0x1423b368f: mov rax, r8
    rax = v6028;

    // 0x1423b3695: mov r8, rax
    r8 = v6138;

    // 0x1423b3698: add rdx, r10
    rdx = v6130;

    // 0x1423b369f: add r13, rdx
    r13 = v6145;

    // 0x1423b36a2: mov rax, qword ptr [rbp - 0x80]
    rax = v3052;

    // 0x1423b36a6: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2807;

    // 0x1423b36af: add rdi, r8
    rdi = v6143;

    // 0x1423b36bd: add r11, rdi
    r11 = v6196;

    // 0x1423b36c3: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x1423b36d8: mov rax, qword ptr [rbp - 0x70]
    rax = v3097;

    // 0x1423b36e3: mov r14, qword ptr [rbp - 0xe0]
    r14 = v4883;

    // 0x1423b36ed: mov rax, rcx
    rax = v6240;

    // 0x1423b36f0: mov r10, qword ptr [rbp - 0x68]
    r10 = v4544;

    // 0x1423b36fa: mov rax, qword ptr [rbp - 0x90]
    rax = v3642;

    // 0x1423b3712: add rdx, r15
    rdx = v6285;

    // 0x1423b3715: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3629;

    // 0x1423b3720: add rcx, rdx
    rcx = v6296;

    // 0x1423b3723: add rax, r8
    rax = v6143;

    // 0x1423b3729: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5909;

    // 0x1423b3735: sub rax, rdi
    rax = v6318;

    // 0x1423b3738: sbb rcx, rsi
    rcx = v6326;

    // 0x1423b373b: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5930;

    // 0x1423b374f: add rax, r11
    rax = v6200;

    // 0x1423b376f: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3655;

    // 0x1423b3776: imul rax, rdx
    rax = t19;

    // 0x1423b377a: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3551;

    // 0x1423b3781: sub rax, rcx
    rax = t20;

    // 0x1423b3784: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4035;

    // 0x1423b3788: imul rax, rdi
    rax = v6432;

    // 0x1423b378c: sub rdx, rcx
    rdx = t21;

    // 0x1423b378f: add rcx, rax
    rcx = t22;

    // 0x1423b3792: sub rdx, rax
    rdx = t23;

    // 0x1423b3795: imul rdx, qword ptr [rbp - 0x30]
    rdx = v6462;

    // 0x1423b379a: add rdx, rcx
    rdx = t24;

    // 0x1423b37af: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3415;

    // 0x1423b37b9: imul rax, rdi
    rax = v6497;

    // 0x1423b37cd: mov r9, qword ptr [rbp - 0x10]
    r9 = v4413;

    // 0x1423b37d1: imul rdx, r9
    rdx = v6519;

    // 0x1423b37d5: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4597;

    // 0x1423b37f3: lea rcx, [rdx + rsi]
    rcx = v6529;

    // 0x1423b37fa: mov r8, qword ptr [rbp - 0x28]
    r8 = v5252;

    // 0x1423b3804: sub r8, rsi
    r8 = v6585;

    // 0x1423b3814: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4840;

    // 0x1423b381c: sub r8, rax
    r8 = v6593;

    // 0x1423b3833: add rcx, rax
    rcx = v6635;

    // 0x1423b3843: mov r11, qword ptr [rbp - 0x48]
    r11 = v5069;

    // 0x1423b384b: add rax, rdx
    rax = v6653;

    // 0x1423b3856: mov r8, qword ptr [rbp - 0x120]
    r8 = v3760;

    // 0x1423b385d: mov rax, r8
    rax = v6686;

    // 0x1423b3878: add rcx, r8
    rcx = v6696;

    // 0x1423b387b: imul rcx, rdi
    rcx = v6698;

    // 0x1423b3894: sub r8, rdx
    r8 = v6710;

    // 0x1423b38a4: imul rsi, r9
    rsi = v6742;

    // 0x1423b38ca: sub r8, rdi
    r8 = v6754;

    // 0x1423b38d4: sub r8, r9
    r8 = v6782;

    // 0x1423b38d7: mov r10, r9
    r10 = v6798;

    // 0x1423b38da: mov r9, r8
    r9 = v6802;

    // 0x1423b38ee: add rax, qword ptr [rbp - 0xa0]
    rax = v2794;

    // 0x1423b38f8: add rax, rdx
    rax = v6836;

    // 0x1423b38fe: add rax, rdi
    rax = v6852;

    // 0x1423b3901: add rax, r10
    rax = v6860;

    // 0x1423b3904: add rax, r8
    rax = v6868;

    // 0x1423b391f: pop rbp
    rbp = v2057;

    // 0x1411df6a3: mov rbp, rsp
    rbp = v6915;

    // 0x1411df6ad: mov r13, r12
    r13 = v6216;

    // 0x1411df6b0: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1411df6bf: mov r10, qword ptr [r12 + 0xf0]
    r10 = v5734;

    // 0x1411df6cb: mov r15, qword ptr [r12 + 0x198]
    r15 = v6667;

    // 0x1411df707: mov r9, rdx
    r9 = v7009;

    // 0x1411df727: imul rax, r9
    rax = v7032;

    // 0x1411df72b: mov r11, r9
    r11 = v7011;

    // 0x1411df75e: mov rsi, r14
    rsi = v7090;

    // 0x1411df777: imul rdx, r9
    rdx = v7120;

    // 0x1411df77b: mov r12, r9
    r12 = v7088;

    // 0x1411df7b5: mov rsi, qword ptr [r13 + 0x30]
    rsi = v5528;

    // 0x1411df7ca: imul r10, rsi
    r10 = t25;

    // 0x1411df82b: sub al, r10b
    rax = t26;

    // 0x1411df82e: mul r11b
    rax = t27;

    // 0x1411df831: add al, r10b
    rax = t28;

    // 0x1411df834: mov rdx, qword ptr [r13]
    rdx = v5462;

    // 0x1411df83f: mov rdx, qword ptr [r13 + 8]
    rdx = v5444;

    // 0x1411df847: mov r10, qword ptr [r13 + 0x48]
    r10 = v5595;

    // 0x1411df84f: mov rdx, qword ptr [r13 + 0x50]
    rdx = v2054;

    // 0x1411df857: mov rdx, qword ptr [r13 + 0x88]
    rdx = v5614;

    // 0x1411df862: mov rsi, qword ptr [r13 + 0xa8]
    rsi = v2315;

    // 0x1411df889: mov r11, qword ptr [r13 + 0xf8]
    r11 = v2053;

    // 0x1411df897: mov r9, qword ptr [r13 + 0x100]
    r9 = v5854;

    // 0x1411df8a5: mov rdx, qword ptr [r13 + 0x120]
    rdx = v5889;

    // 0x1411df8b3: mov rdx, qword ptr [r13 + 0x150]
    rdx = v6334;

    // 0x1411df8ba: mov rdi, qword ptr [r13 + 0x158]
    rdi = v6363;

    // 0x1411df8c8: mov rdi, qword ptr [r13 + 0x160]
    rdi = v6384;

    // 0x1411df8d6: mov rdi, qword ptr [r13 + 0x168]
    rdi = v6392;

    // 0x1411df8e4: mov rdi, qword ptr [r13 + 0x170]
    rdi = v6474;

    // 0x1411df90c: mov rcx, r14
    rcx = v7090;

    // 0x1411df92b: imul rdi, rcx
    rdi = v7647;

    // 0x1411df94f: xor rdi, r11
    rdi = t29;

    // 0x1411df976: mov rsi, rcx
    rsi = v7753;

    // 0x1411df998: imul r8, r9
    r8 = t30;

    // 0x1411df99c: add r8, rax
    r8 = t31;

    // 0x1411df9b9: mov rax, r8
    rax = v7778;

    // 0x1411df9bc: sub rax, r14
    rax = t32;

    // 0x1411df9bf: add rcx, rax
    rcx = t33;

    // 0x1411df9c2: imul rcx, rsi
    rcx = v7815;

    // 0x1411df9da: mov ebx, edx
    rbx = t34;

    // 0x1411df9dc: and ebx, ecx
    rbx = t35;

    // 0x1411df9fe: add eax, edx
    rax = t36;

    // 0x1411dfa00: add eax, r9d
    rax = t36;

    // 0x1411dfa03: and eax, ecx
    rax = t37;

    // 0x1411dfa05: mov r9, rdx
    r9 = v7558;

    // 0x1411dfa08: shr r9, 0x1b
    r9 = t38;

    // 0x1411dfa0c: mov r10d, r9d
    r10 = t39;

    // 0x1411dfa0f: and r10d, ecx
    r10 = t40;

    // 0x1411dfa19: setbe dil
    rdi = t41;

    // 0x1411dfa1d: seta r11b
    r11 = t42;

    // 0x1411dfa21: add r9d, r11d
    r9 = t43;

    // 0x1411dfa24: and ecx, r9d
    rcx = t44;

    // 0x1411dfa27: shl r9, 0x1b
    r9 = t45;

    // 0x1411dfa2b: or rax, r9
    rax = t46;

    // 0x1411dfa2e: shr rdx, 0x36
    rdx = t47;

    // 0x1411dfa37: seta bl
    rbx = t48;

    // 0x1411dfa3a: and edi, r11d
    rdi = t49;

    // 0x1411dfa3d: or edi, ebx
    rdi = t50;

    // 0x1411dfa3f: add edi, edx
    rdi = t51;

    // 0x1411dfa4b: and rcx, rax
    rcx = t52;

    // 0x1411dfa4e: shl rdi, 0x36
    rdi = t53;

    // 0x1411dfa52: sub rcx, r14
    rcx = t54;

    // 0x1411dfa55: add rcx, rdi
    rcx = t55;

    // 0x1411dfa58: imul rcx, rsi
    rcx = v8088;

    // 0x1411dfa60: mov rbx, r14
    rbx = v7090;

    // 0x1411dfa6d: mov rdi, rcx
    rdi = v8100;

    // 0x1411dfa70: mov r10, rcx
    r10 = v8100;

    // 0x1411dfa73: xor rdi, rdx
    rdi = v8104;

    // 0x1411dfa7a: mov rcx, rdi
    rcx = v8117;

    // 0x1411dfa81: mov rax, rdi
    rax = v8117;

    // 0x1411dfa88: shr rax, cl
    rax = v8132;

    // 0x1411dfa8e: mov r11, rax
    r11 = v8146;

    // 0x1411dfa9b: mov r9, r10
    r9 = v8108;

    // 0x1411dfa9e: mov rax, r10
    rax = v8108;

    // 0x1411dfaa1: xor r9, rdi
    r9 = v8155;

    // 0x1411dfaa8: mov rcx, r9
    rcx = v8168;

    // 0x1411dfaaf: mov r10, r9
    r10 = v8168;

    // 0x1411dfacb: mov r14, rdi
    r14 = v8212;

    // 0x1411dfad1: sub r8, rdi
    r8 = t56;

    // 0x1411dfafb: mov r9, rax
    r9 = v8159;

    // 0x1411dfafe: mov r12, rax
    r12 = v8159;

    // 0x1411dfb05: xor r9, rdx
    r9 = v8267;

    // 0x1411dfb0c: mov rcx, r9
    rcx = v8291;

    // 0x1411dfb13: mov r10, r9
    r10 = v8291;

    // 0x1411dfb4d: mov r9, r12
    r9 = v8271;

    // 0x1411dfb50: xor r9, rdx
    r9 = v8375;

    // 0x1411dfb57: mov rcx, r9
    rcx = v8386;

    // 0x1411dfb5e: mov r10, r9
    r10 = v8386;

    // 0x1411dfbde: mov rax, rsi
    rax = v8525;

    // 0x1411dfbe1: imul rax, r8
    rax = v8224;

    // 0x1411dfbe5: add r9, r8
    r9 = t57;

    // 0x1411dfbe8: add r10, r8
    r10 = t58;

    // 0x1411dfbeb: add rbx, r8
    rbx = t59;

    // 0x1411dfbfb: mov r11, qword ptr [rbp - 0x48]
    r11 = v7480;

    // 0x1411dfbff: mov rcx, r11
    rcx = v8571;

    // 0x1411dfc15: add rax, r14
    rax = t60;

    // 0x1411dfc1c: imul r9, rsi
    r9 = v8538;

    // 0x1411dfc20: add r9, r14
    r9 = t61;

    // 0x1411dfc23: imul r10, rsi
    r10 = v8546;

    // 0x1411dfc27: add r10, r14
    r10 = t62;

    // 0x1411dfc2e: imul rbx, rsi
    rbx = v8554;

    // 0x1411dfc32: add rbx, r14
    rbx = t63;

    // 0x1411dfc35: imul r12, rsi
    r12 = v8593;

    // 0x1411dfc4d: mov r14, r15
    r14 = v6965;

    // 0x1411dfc70: mov rax, qword ptr [rbp - 0x28]
    rax = v7011;

    // 0x1411dfc74: imul rdx, rax
    rdx = v8720;

    // 0x1411dfcb5: mov r15, qword ptr [rbp - 0x10]
    r15 = v7088;

    // 0x1411dfcb9: imul r8, r15
    r8 = v8761;

    // 0x1411dfcd3: imul rcx, rsi
    rcx = v8788;

    // 0x1411dfce0: mov r11, qword ptr [rbp - 0x30]
    r11 = v7755;

    // 0x1411dfce4: imul r10, r11
    r10 = v8840;

    // 0x1411dfd1c: imul rcx, rax
    rcx = v8917;

    // 0x1411dfd40: imul rdi, r15
    rdi = v8956;

    // 0x1411dfd7b: mov rdx, rax
    rdx = v9021;

    // 0x1411dfd7e: imul rsi, r11
    rsi = v8995;

    // 0x1411dfd9b: mov r10, rax
    r10 = v9037;

    // 0x1411dfd9e: xor r10, r8
    r10 = v9041;

    // 0x1411dfda5: mov rcx, r10
    rcx = v9052;

    // 0x1411dfdac: mov rdi, r10
    rdi = v9052;

    // 0x1411dfdd1: mov r8, rax
    r8 = v9037;

    // 0x1411dfdd4: xor r8, rsi
    r8 = v9111;

    // 0x1411dfddb: mov rcx, r8
    rcx = v9122;

    // 0x1411dfde2: mov rdx, r8
    rdx = v9122;

    // 0x1411dfdf9: mov r10, rax
    r10 = v9037;

    // 0x1411dfdfc: xor r10, r8
    r10 = v9158;

    // 0x1411dfe03: mov rcx, r10
    rcx = v9169;

    // 0x1411dfe0a: mov r15, r10
    r15 = v9169;

    // 0x1411dfe1f: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8601;

    // 0x1411dfe23: imul rsi, r11
    rsi = v9213;

    // 0x1411dfe2b: imul r9, r11
    r9 = v8624;

    // 0x1411dfe36: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8636;

    // 0x1411dfe3a: imul rsi, r11
    rsi = v9245;

    // 0x1411dfe42: imul rbx, r11
    rbx = v8659;

    // 0x1411dfe4d: imul r12, r11
    r12 = v8682;

    // 0x1411dfe9c: mov r10, rax
    r10 = v9037;

    // 0x1411dfe9f: xor r10, r8
    r10 = v9356;

    // 0x1411dfea6: mov rcx, r10
    rcx = v9378;

    // 0x1411dfead: mov r15, r10
    r15 = v9378;

    // 0x1411dfeee: mov r15, rax
    r15 = v9037;

    // 0x1411dfef1: xor r15, rbx
    r15 = v9470;

    // 0x1411dfef8: mov rcx, r15
    rcx = v9481;

    // 0x1411dff06: mov r12, r15
    r12 = v9481;

    // 0x1411dff38: mov r10, rdx
    r10 = v9576;

    // 0x1411dff45: mov r9, qword ptr [rbp - 0x50]
    r9 = v6952;

    // 0x1411dff49: mov r15, r9
    r15 = v9582;

    // 0x1411dff4c: xor r15, rdi
    r15 = v9580;

    // 0x1411dff53: mov rcx, r15
    rcx = v9593;

    // 0x1411dff5a: mov rbx, r15
    rbx = v9593;

    // 0x1411dff7f: mov r15, r9
    r15 = v9582;

    // 0x1411dff82: xor r15, r8
    r15 = v9651;

    // 0x1411dff89: mov rcx, r15
    rcx = v9662;

    // 0x1411dff90: mov rdi, r15
    rdi = v9662;

    // 0x1411dffae: mov r12, r9
    r12 = v9582;

    // 0x1411dffb1: xor r12, r15
    r12 = v9709;

    // 0x1411dffb8: mov rcx, r12
    rcx = v9720;

    // 0x1411dffbf: mov r8, r12
    r8 = v9720;

    // 0x1411dfff1: mov r15, r9
    r15 = v9582;

    // 0x1411dfff4: xor r15, rbx
    r15 = v9787;

    // 0x1411dfffb: mov rcx, r15
    rcx = v9798;

    // 0x1411e0002: mov r12, r15
    r12 = v9798;

    // 0x1411e0037: mov rsi, rax
    rsi = v9867;

    // 0x1411e0057: mov r10, qword ptr [rbp - 0x28]
    r10 = v7011;

    // 0x1411e006f: sub r8, r11
    r8 = v9937;

    // 0x1411e0072: imul r8, rax
    r8 = v9939;

    // 0x1411e008d: xor r9, rbx
    r9 = v9974;

    // 0x1411e0094: mov rcx, r9
    rcx = v9983;

    // 0x1411e009b: mov rdx, r9
    rdx = v9983;

    // 0x1411e00b9: add r8, r11
    r8 = v9947;

    // 0x1411e00bc: mov rcx, rdx
    rcx = v10030;

    // 0x1411e00d3: add rsi, r8
    rsi = v10048;

    // 0x1411e00e0: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7467;

    // 0x1411e00e4: mov r15, rdx
    r15 = v10090;

    // 0x1411e00e7: xor r15, rbx
    r15 = t64;

    // 0x1411e00ea: imul r15, rbx
    r15 = t65;

    // 0x1411e00ee: mov rcx, r15
    rcx = v10101;

    // 0x1411e00f1: shr rcx, 0x3c
    rcx = t66;

    // 0x1411e00f5: mov r8, r15
    r8 = v10101;

    // 0x1411e00f8: shr r8, 0x20
    r8 = t67;

    // 0x1411e00fc: shr r8, cl
    r8 = t68;

    // 0x1411e0109: mov r13, rdx
    r13 = v10090;

    // 0x1411e010c: mov r9, rdx
    r9 = v10090;

    // 0x1411e010f: xor r13, r12
    r13 = t69;

    // 0x1411e0112: imul r13, r12
    r13 = t70;

    // 0x1411e0116: mov rcx, r13
    rcx = v10143;

    // 0x1411e0119: shr rcx, 0x3c
    rcx = t71;

    // 0x1411e011d: mov rdi, r13
    rdi = v10143;

    // 0x1411e0120: shr rdi, 0x20
    rdi = t72;

    // 0x1411e0124: shr rdi, cl
    rdi = t73;

    // 0x1411e0127: xor r8, r15
    r8 = t74;

    // 0x1411e012a: imul r8, rbx
    r8 = t75;

    // 0x1411e012e: xor rdi, r13
    rdi = t76;

    // 0x1411e0131: imul rdi, r12
    rdi = t77;

    // 0x1411e0135: xor r8, rdi
    r8 = t78;

    // 0x1411e0142: xor rax, r8
    rax = t79;

    // 0x1411e0145: mov rdx, rax
    rdx = v10203;

    // 0x1411e0159: mov r10, r9
    r10 = v10134;

    // 0x1411e015c: mov rbx, r9
    rbx = v10134;

    // 0x1411e015f: xor rbx, r8
    rbx = t80;

    // 0x1411e0162: imul rbx, r8
    rbx = t81;

    // 0x1411e0166: mov rcx, rbx
    rcx = v10236;

    // 0x1411e0169: shr rcx, 0x3c
    rcx = t82;

    // 0x1411e016d: mov r15, rbx
    r15 = v10236;

    // 0x1411e0170: shr r15, 0x20
    r15 = t83;

    // 0x1411e0174: shr r15, cl
    r15 = t84;

    // 0x1411e0177: xor r15, rbx
    r15 = t85;

    // 0x1411e017a: imul r15, r8
    r15 = t86;

    // 0x1411e017e: xor r15, rdi
    r15 = t87;

    // 0x1411e018b: xor rax, r15
    rax = t88;

    // 0x1411e018e: mov r9, rax
    r9 = v10285;

    // 0x1411e01a2: mov rbx, r10
    rbx = v10225;

    // 0x1411e01a5: mov r12, r10
    r12 = v10225;

    // 0x1411e01a8: xor rbx, r8
    rbx = t89;

    // 0x1411e01ab: imul rbx, r8
    rbx = t90;

    // 0x1411e01af: mov rcx, rbx
    rcx = v10318;

    // 0x1411e01b2: shr rcx, 0x3c
    rcx = t91;

    // 0x1411e01b6: mov r15, rbx
    r15 = v10318;

    // 0x1411e01b9: shr r15, 0x20
    r15 = t92;

    // 0x1411e01bd: shr r15, cl
    r15 = t93;

    // 0x1411e01c0: xor r15, rbx
    r15 = t94;

    // 0x1411e01c3: imul r15, r8
    r15 = t95;

    // 0x1411e01c7: xor r15, rdi
    r15 = t96;

    // 0x1411e01d4: xor rax, r15
    rax = t97;

    // 0x1411e01d7: mov r11, rax
    r11 = v10367;

    // 0x1411e01e1: mov r10, qword ptr [rbp - 0xc8]
    r10 = v8692;

    // 0x1411e01eb: mov rax, qword ptr [rbp - 0x10]
    rax = v7088;

    // 0x1411e0205: imul r8, rcx
    r8 = v10402;

    // 0x1411e0209: mov rcx, r9
    rcx = v10292;

    // 0x1411e020c: or rcx, rdx
    rcx = t98;

    // 0x1411e0211: or rcx, r11
    rcx = t99;

    // 0x1411e0214: sete dl
    rdx = t100;

    // 0x1411e0221: mov r15, r12
    r15 = v10309;

    // 0x1411e0224: xor r15, rbx
    r15 = t101;

    // 0x1411e0227: imul r15, rbx
    r15 = t102;

    // 0x1411e022b: mov rcx, r15
    rcx = v10463;

    // 0x1411e022e: shr rcx, 0x3c
    rcx = t103;

    // 0x1411e0232: mov r12, r15
    r12 = v10463;

    // 0x1411e0235: shr r12, 0x20
    r12 = t104;

    // 0x1411e0239: shr r12, cl
    r12 = t105;

    // 0x1411e023c: and edx, eax
    rdx = t106;

    // 0x1411e0242: xor r12, r15
    r12 = t107;

    // 0x1411e0245: imul r12, rbx
    r12 = t108;

    // 0x1411e0249: xor r12, rdi
    r12 = t109;

    // 0x1411e024c: sub r12, rsi
    r12 = t110;

    // 0x1411e024f: sub r12, r8
    r12 = t111;

    // 0x1411e025c: add rdi, r12
    rdi = t112;

    // 0x1411e0269: mov rax, qword ptr [rbp - 0x38]
    rax = v8159;

    // 0x1411e026d: xor rax, r15
    rax = v10555;

    // 0x1411e0274: mov rcx, rax
    rcx = v10566;

    // 0x1411e027b: mov rbx, rax
    rbx = v10566;

    // 0x1411e0290: imul rdi, rdx
    rdi = t113;

    // 0x1411e0294: lea rax, [r8 + rdi]
    rax = t114;

    // 0x1411e0298: add rax, rsi
    rax = t115;

    // 0x1411e02a1: sub rbx, rdi
    rbx = t116;

    // 0x1411e02a4: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7755;

    // 0x1411e02b7: sub rsi, rax
    rsi = t117;

    // 0x1411e02c1: imul rsi, rcx
    rsi = v10664;

    // 0x1411e02c5: sub rbx, rsi
    rbx = t118;

    // 0x1411e02d2: add rcx, rbx
    rcx = t119;

    // 0x1411e02d5: add rax, qword ptr [rbp - 0xf0]
    rax = t120;

    // 0x1411e02dc: add rax, rsi
    rax = t121;

    // 0x1411e02e9: add rdx, rax
    rdx = t122;

    // 0x1411e02ec: mov rax, qword ptr [rbp - 0x98]
    rax = v8525;

    // 0x1411e02f5: imul rcx, rax
    rcx = v10699;

    // 0x1411e02f9: mov r9, rax
    r9 = v10735;

    // 0x1411e02fc: add rdx, rcx
    rdx = t123;

    // 0x1411e0303: mov r10, qword ptr [rbp - 0xd0]
    r10 = v7519;

    // 0x1411e030a: mov eax, r10d
    rax = t124;

    // 0x1411e030d: and eax, 0x6dee9
    rax = t125;

    // 0x1411e0312: add eax, eax
    rax = t126;

    // 0x1411e0319: lea ebx, [r10 + rdi]
    rbx = t127;

    // 0x1411e0322: and ebx, ecx
    rbx = t128;

    // 0x1411e0324: neg eax
    rax = t129;

    // 0x1411e0326: lea edx, [r10 + rax]
    rdx = t130;

    // 0x1411e032a: add edx, 0x46dee9
    rdx = t131;

    // 0x1411e0330: and edx, ecx
    rdx = t132;

    // 0x1411e0332: mov r8, r10
    r8 = v10767;

    // 0x1411e0335: shr r8, 0x17
    r8 = t133;

    // 0x1411e0339: mov rsi, r10
    rsi = v10767;

    // 0x1411e033c: shr rsi, 0x16
    rsi = t134;

    // 0x1411e0340: and esi, 0xdd729
    rsi = t135;

    // 0x1411e034b: setb r13b
    r13 = t136;

    // 0x1411e0353: seta dil
    rdi = t137;

    // 0x1411e0357: add r8d, r13d
    r8 = t138;

    // 0x1411e0360: lea ebx, [r8 + r15]
    rbx = t139;

    // 0x1411e0364: mov r11d, ebx
    r11 = t139;

    // 0x1411e0367: and r11d, ecx
    r11 = t140;

    // 0x1411e036a: sub ebx, esi
    rbx = t141;

    // 0x1411e036c: sub ebx, edi
    rbx = t142;

    // 0x1411e036e: and ecx, ebx
    rcx = t143;

    // 0x1411e0370: shl rbx, 0x17
    rbx = t144;

    // 0x1411e0374: or rdx, rbx
    rdx = t145;

    // 0x1411e0377: mov rbx, r10
    rbx = v10767;

    // 0x1411e037a: mov r12, r10
    r12 = v10767;

    // 0x1411e037d: shr r12, 0x2e
    r12 = t146;

    // 0x1411e0381: shr rbx, 0x2d
    rbx = t147;

    // 0x1411e0385: and ebx, 0x17aac
    rbx = t148;

    // 0x1411e0394: sete al
    rax = t149;

    // 0x1411e0397: and eax, r13d
    rax = t150;

    // 0x1411e03a0: setb r8b
    r8 = t151;

    // 0x1411e03a4: or r8d, eax
    r8 = t152;

    // 0x1411e03a9: add esi, edi
    rsi = t153;

    // 0x1411e03ab: sete al
    rax = t154;

    // 0x1411e03ae: and eax, edi
    rax = t155;

    // 0x1411e03bc: mov rdi, qword ptr [rbp - 0x20]
    rdi = v9215;

    // 0x1411e03cb: mov rdi, qword ptr [rbp - 0x110]
    rdi = v9230;

    // 0x1411e03d9: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9247;

    // 0x1411e03e1: mov rdi, qword ptr [rbp - 0x108]
    rdi = v9262;

    // 0x1411e03ec: seta sil
    rsi = t156;

    // 0x1411e03f0: mov rdi, qword ptr [rbp - 0x118]
    rdi = v9277;

    // 0x1411e03fb: or esi, eax
    rsi = t157;

    // 0x1411e03fd: or esi, ebx
    rsi = t158;

    // 0x1411e03ff: add r8d, r12d
    r8 = t159;

    // 0x1411e0402: sub r8d, esi
    r8 = t160;

    // 0x1411e040f: and rcx, rdx
    rcx = t161;

    // 0x1411e0412: add r8d, 0xbd56
    r8 = t162;

    // 0x1411e0419: shl r8, 0x2e
    r8 = t163;

    // 0x1411e041d: or rcx, r8
    rcx = t164;

    // 0x1411e0420: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7428;

    // 0x1411e0424: sub rdx, rcx
    rdx = t165;

    // 0x1411e0427: mov rax, rdx
    rax = v11187;

    // 0x1411e042a: mov r8, qword ptr [rbp - 0xb8]
    r8 = v9622;

    // 0x1411e0435: add rcx, rax
    rcx = v11178;

    // 0x1411e0438: mov rbx, r14
    rbx = v10012;

    // 0x1411e043b: mov rdi, r14
    rdi = v10012;

    // 0x1411e043e: mov r14, qword ptr [rbp - 0xc0]
    r14 = v9919;

    // 0x1411e0445: or rdi, r14
    rdi = v11215;

    // 0x1411e044c: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7705;

    // 0x1411e0450: sub rsi, rcx
    rsi = t166;

    // 0x1411e0453: imul rsi, rdi
    rsi = v11237;

    // 0x1411e0457: add rax, rsi
    rax = v11245;

    // 0x1411e045a: sub rdx, rax
    rdx = t167;

    // 0x1411e045d: mov rax, qword ptr [rbp - 0xe8]
    rax = v7560;

    // 0x1411e0464: sub rax, rcx
    rax = t168;

    // 0x1411e0467: sub r15, rcx
    r15 = t169;

    // 0x1411e046a: add rcx, rsi
    rcx = t170;

    // 0x1411e046d: sub rax, rsi
    rax = t171;

    // 0x1411e0470: sub r15, rsi
    r15 = t172;

    // 0x1411e0473: mov rsi, qword ptr [rbp - 0x48]
    rsi = v10493;

    // 0x1411e0477: or rsi, qword ptr [rbp - 0x28]
    rsi = t173;

    // 0x1411e047b: imul rax, rsi
    rax = t174;

    // 0x1411e047f: mov rdi, rsi
    rdi = v11309;

    // 0x1411e0482: add rcx, rax
    rcx = t175;

    // 0x1411e0485: sub rdx, rax
    rdx = t176;

    // 0x1411e0488: sub r15, rax
    r15 = t177;

    // 0x1411e048b: mov rax, qword ptr [rbp - 0x10]
    rax = v10672;

    // 0x1411e048f: imul rdx, rax
    rdx = v11330;

    // 0x1411e0493: add rcx, rdx
    rcx = t178;

    // 0x1411e0496: sub r15, rdx
    r15 = t179;

    // 0x1411e0499: imul r15, r9
    r15 = v11360;

    // 0x1411e049d: add r15, rcx
    r15 = t180;

    // 0x1411e04ae: imul r12, qword ptr [rbp - 0x88]
    r12 = t181;

    // 0x1411e04b6: mov rcx, rax
    rcx = v11346;

    // 0x1411e04b9: mov r15, rax
    r15 = v11346;

    // 0x1411e04bc: mov rdx, r14
    rdx = v11215;

    // 0x1411e04c2: mov rsi, rbx
    rsi = v11211;

    // 0x1411e04cc: or r15, rbx
    r15 = v11403;

    // 0x1411e04cf: or r15, rdi
    r15 = t182;

    // 0x1411e04dd: mov rax, r9
    rax = v10746;

    // 0x1411e04e0: or rax, r15
    rax = t183;

    // 0x1411e04e3: imul r12, rax
    r12 = t184;

    // 0x1411e04e7: add r12, qword ptr [rbp - 0x78]
    r12 = t185;

    // 0x1411e04ef: mov r14, r9
    r14 = v10746;

    // 0x1411e04f2: or r14, rcx
    r14 = v11491;

    // 0x1411e04f9: mov rbx, rcx
    rbx = v11397;

    // 0x1411e0506: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7441;

    // 0x1411e050e: imul rax, r14
    rax = v11517;

    // 0x1411e0519: mov rax, qword ptr [rbp - 0x80]
    rax = v7454;

    // 0x1411e051d: sub r11, rax
    r11 = t186;

    // 0x1411e0520: imul r11, r9
    r11 = v11546;

    // 0x1411e0524: mov r14, r9
    r14 = v10746;

    // 0x1411e052e: add r11, rax
    r11 = t187;

    // 0x1411e0535: mov rax, qword ptr [rbp - 0x128]
    rax = v9563;

    // 0x1411e0543: or rax, rdi
    rax = t188;

    // 0x1411e0546: mov r9, qword ptr [rbp - 0x120]
    r9 = v9441;

    // 0x1411e0550: or r9, rsi
    r9 = v11608;

    // 0x1411e0553: or r9, rax
    r9 = t189;

    // 0x1411e0560: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7467;

    // 0x1411e0564: mov rdx, rdi
    rdx = v11631;

    // 0x1411e0567: imul rdx, rax
    rdx = t190;

    // 0x1411e056b: imul r9, rdi
    r9 = t191;

    // 0x1411e057d: imul rcx, r9
    rcx = t192;

    // 0x1411e0581: add rcx, rdx
    rcx = t193;

    // 0x1411e0584: imul rdi, rsi
    rdi = t194;

    // 0x1411e058f: mov r11, rdx
    r11 = v11663;

    // 0x1411e0599: imul rax, r9
    rax = t195;

    // 0x1411e059d: add rax, rdi
    rax = t196;

    // 0x1411e05a0: add r11, rax
    r11 = t197;

    // 0x1411e05a3: add rax, rdx
    rax = t198;

    // 0x1411e05a6: imul r11, rbx
    r11 = v11690;

    // 0x1411e05aa: sub rax, r11
    rax = t199;

    // 0x1411e05ad: add r11, rcx
    r11 = t200;

    // 0x1411e05b0: imul rax, r14
    rax = v11710;

    // 0x1411e05b4: add r11, rax
    r11 = t201;

    // 0x1411e05b9: mov rcx, qword ptr [rbp - 0x198]
    rcx = v7506;

    // 0x1411e05c0: sub r10, rcx
    r10 = v11107;

    // 0x1411e05c3: mov rax, qword ptr [rbp - 0x90]
    rax = v7493;

    // 0x1411e05ca: sbb rsi, rax
    rsi = v11738;

    // 0x1411e05ed: imul r10, rdx
    r10 = v11747;

    // 0x1411e05f1: add r10, rcx
    r10 = v11805;

    // 0x1411e060c: mov rcx, qword ptr [rbp - 0x178]
    rcx = v9081;

    // 0x1411e0613: mov rdx, qword ptr [rbp - 0x170]
    rdx = v8870;

    // 0x1411e061e: mov rax, r8
    rax = v11197;

    // 0x1411e0621: mov r12, qword ptr [rbp - 0x50]
    r12 = v6952;

    // 0x1411e0637: add r15, qword ptr [rbp - 0x150]
    r15 = v9037;

    // 0x1411e0665: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v7169;

    // 0x1411e0706: add rax, r12
    rax = v12179;

    // 0x1411e0709: add rax, rsi
    rax = v12181;

    // 0x1411e070f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6952;

    // 0x1411e0725: add rax, r9
    rax = v12189;

    // 0x1411e0728: imul rax, qword ptr [rbp - 0x20]
    rax = v12216;

    // 0x1411e0730: add r14, r9
    r14 = v12228;

    // 0x1411e0733: add rcx, r9
    rcx = v12228;

    // 0x1411e0736: add rax, r15
    rax = v12224;

    // 0x1411e0739: mov rdx, r14
    rdx = v12236;

    // 0x1411e073c: imul rdx, qword ptr [rbp - 0x18]
    rdx = t202;

    // 0x1411e0741: sub rcx, rdx
    rcx = t203;

    // 0x1411e0744: sub r14, rdx
    r14 = t204;

    // 0x1411e0747: add rax, rdx
    rax = t205;

    // 0x1411e074a: imul rcx, qword ptr [rbp - 0x10]
    rcx = v12266;

    // 0x1411e074f: sub r14, rcx
    r14 = t206;

    // 0x1411e0752: add rax, rcx
    rax = t207;

    // 0x1411e0755: mov r13, qword ptr [rbp - 0x98]
    r13 = v10746;

    // 0x1411e075c: imul r14, r13
    r14 = v12294;

    // 0x1411e0760: add rax, r14
    rax = t208;

    // 0x1411e0763: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v7532;

    // 0x1411e0774: imul rdi, rcx
    rdi = t209;

    // 0x1411e0778: imul rdi, qword ptr [rbp - 0x60]
    rdi = v12328;

    // 0x1411e077d: add rdi, rcx
    rdi = t210;

    // 0x1411e0780: mov r10, qword ptr [rbp - 0x158]
    r10 = v9867;

    // 0x1411e078e: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v7838;

    // 0x1411e0795: mov r15, qword ptr [rbp - 0xd0]
    r15 = v7519;

    // 0x1411e079c: sub rcx, r15
    rcx = t211;

    // 0x1411e079f: imul rcx, r13
    rcx = v12357;

    // 0x1411e07a3: add rcx, r15
    rcx = t212;

    // 0x1411e07a6: mov r8, rcx
    r8 = v12369;

    // 0x1411e07ae: mov dl, byte ptr [rbp - 1]
    rdx = t213;

    // 0x1411e07b7: or dl, sil
    rdx = t213;

    // 0x1411e07ba: mov r9d, edx
    r9 = t214;

    // 0x1411e07c4: setne dl
    rdx = t215;

    // 0x1411e07c7: mov r10, qword ptr [rbp - 0x130]
    r10 = v10367;

    // 0x1411e07ce: or r10, qword ptr [rbp - 0x138]
    r10 = t216;

    // 0x1411e07d5: or dl, sil
    rdx = t215;

    // 0x1411e07d8: or r10, qword ptr [rbp - 0x140]
    r10 = t217;

    // 0x1411e07df: mov r12, qword ptr [rbp - 0x180]
    r12 = v6937;

    // 0x1411e07e6: mov rsi, qword ptr [rbp - 0x38]
    rsi = v10748;

    // 0x1411e07ee: mov rsi, qword ptr [rbp - 0x68]
    rsi = v11372;

    // 0x1411e07f7: mov rsi, qword ptr [rbp - 0x78]
    rsi = v11472;

    // 0x1411e0800: mov rsi, qword ptr [rbp - 0x70]
    rsi = v11525;

    // 0x1411e0809: mov rsi, qword ptr [rbp - 0x80]
    rsi = v11571;

    // 0x1411e081a: mov rsi, qword ptr [rbp - 0x90]
    rsi = v11828;

    // 0x1411e0829: mov rsi, qword ptr [rbp - 0x40]
    rsi = v11809;

    // 0x1411e084d: setne al
    rax = t218;

    // 0x1411e0859: or al, bl
    rax = t218;

    // 0x1411e0860: movzx eax, al
    rax = t219;

    // 0x1411e0865: mov r14, qword ptr [rbp - 0xb8]
    r14 = v9622;

    // 0x1411e086f: mov r11, qword ptr [rbp - 0x10]
    r11 = v10672;

    // 0x1411e0873: or rax, r11
    rax = v12622;

    // 0x1411e0876: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v7545;

    // 0x1411e087d: imul rax, rsi
    rax = v12631;

    // 0x1411e088b: imul rdx, rax
    rdx = t220;

    // 0x1411e088f: add rdx, rsi
    rdx = t221;

    // 0x1411e0892: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v11077;

    // 0x1411e0899: sub rdi, rsi
    rdi = t222;

    // 0x1411e08a6: imul rsi, rax
    rsi = t223;

    // 0x1411e08aa: add rsi, rdi
    rsi = t224;

    // 0x1411e08ad: imul rsi, r13
    rsi = v12667;

    // 0x1411e08b1: add rsi, rdx
    rsi = t225;

    // 0x1411e08c6: mov r10, qword ptr [rbp - 0xc8]
    r10 = v8692;

    // 0x1411e08dd: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v7560;

    // 0x1411e08e4: add rsi, rdx
    rsi = t226;

    // 0x1411e08e7: imul rsi, qword ptr [rbp - 0x88]
    rsi = t227;

    // 0x1411e08f3: sub rdx, rsi
    rdx = t228;

    // 0x1411e08f6: add rsi, rax
    rsi = t229;

    // 0x1411e0903: add rax, rsi
    rax = t230;

    // 0x1411e0906: imul rdx, r13
    rdx = v12741;

    // 0x1411e090a: add rax, rdx
    rax = t231;

    // 0x1411e0915: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11783;

    // 0x1411e0919: or rcx, r11
    rcx = v12790;

    // 0x1411e091c: mov r9, qword ptr [rbp - 0x1b8]
    r9 = v7573;

    // 0x1411e0923: mov rax, r9
    rax = v12799;

    // 0x1411e0945: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v7586;

    // 0x1411e0954: add rdi, rdx
    rdi = v12816;

    // 0x1411e0957: add rdi, rsi
    rdi = v12809;

    // 0x1411e095a: add rax, r9
    rax = v12799;

    // 0x1411e0994: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v7599;

    // 0x1411e099b: mov rdx, r9
    rdx = v12905;

    // 0x1411e099e: imul rdx, rax
    rdx = t232;

    // 0x1411e09a2: add rsi, rdx
    rsi = t233;

    // 0x1411e09a5: imul rsi, qword ptr [rbp - 0x20]
    rsi = v12913;

    // 0x1411e09c4: xor rdi, r15
    rdi = t234;

    // 0x1411e09c7: sub rdx, rsi
    rdx = t235;

    // 0x1411e09ca: add rdi, rdx
    rdi = t236;

    // 0x1411e09cd: imul rdi, qword ptr [rbp - 0x18]
    rdi = t237;

    // 0x1411e09dc: imul r8, r9
    r8 = t238;

    // 0x1411e09e3: imul rax, r9
    rax = t239;

    // 0x1411e09e7: add rsi, rdi
    rsi = t240;

    // 0x1411e09ea: add r8, rsi
    r8 = t241;

    // 0x1411e09ed: sub rax, rsi
    rax = t242;

    // 0x1411e09fd: add rsi, rdx
    rsi = t243;

    // 0x1411e0a00: sub rsi, rdi
    rsi = t244;

    // 0x1411e0a03: imul rax, r11
    rax = v13004;

    // 0x1411e0a07: add r8, rax
    r8 = t245;

    // 0x1411e0a0a: sub rsi, rax
    rsi = t246;

    // 0x1411e0a17: add rax, rsi
    rax = t247;

    // 0x1411e0a1a: imul rax, r13
    rax = v13059;

    // 0x1411e0a1e: add rax, r8
    rax = t248;

    // 0x1411e0a29: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v7415;

    // 0x1411e0a30: mov rsi, qword ptr [rbp - 0x188]
    rsi = v10030;

    // 0x1411e0a4d: imul rcx, rax
    rcx = v13104;

    // 0x1411e0a73: mov rcx, qword ptr [rbp - 0x190]
    rcx = v9292;

    // 0x1411e0a80: mov rdx, rcx
    rdx = v13166;

    // 0x1411e0a90: imul rax, r11
    rax = v13158;

    // 0x1411e0abe: add rax, r10
    rax = v13223;

    // 0x1411e0ac1: imul rax, qword ptr [rbp - 0xc0]
    rax = v13225;

    // 0x1411e0ae1: sub r10, rcx
    r10 = v13237;

    // 0x1411e0af1: imul rsi, qword ptr [rbp - 0x28]
    rsi = v13269;

    // 0x1411e0b07: mov r8, qword ptr [rbp - 0x48]
    r8 = v10493;

    // 0x1411e0b0b: imul r8, r10
    r8 = t249;

    // 0x1411e0b0f: sub r10, r8
    r10 = t250;

    // 0x1411e0b12: mov r9, r8
    r9 = v13297;

    // 0x1411e0b15: add rdi, r10
    rdi = t251;

    // 0x1411e0b18: imul rdi, r11
    rdi = v13311;

    // 0x1411e0b1c: sub r10, rdi
    r10 = t252;

    // 0x1411e0b29: add r8, r10
    r8 = t253;

    // 0x1411e0b2c: imul r8, r13
    r8 = v13333;

    // 0x1411e0b30: add r14, qword ptr [rbp - 0xd8]
    r14 = v6939;

    // 0x1411e0b3a: add r14, rcx
    r14 = v13353;

    // 0x1411e0b40: add r14, r9
    r14 = t254;

    // 0x1411e0b43: add r14, rdi
    r14 = t255;

    // 0x1411e0b46: add r14, r8
    r14 = t256;

    // 0x1411e0b49: add r14, qword ptr [rbp - 0x38]
    r14 = t257;

    // 0x1411e0b57: add rax, r14
    rax = t258;

    // 0x1411e0b61: pop rbp
    rbp = v6910;

    // 0x1403e2e92: mov rsp, r12
    rsp = v12436;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12451;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12464;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12477;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12490;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11730;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x100000003;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v5643;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12316;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12377;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v12336;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12679;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6334;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12771;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13071;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v13501;

    // 0x1401b0888: mov rdi, rcx
    rdi = v13445;

    // 0x1401b0895: mov rdx, rcx
    rdx = v13445;

    // 0x1401b0898: imul rdx, rax
    rdx = t259;

    // 0x1401b089c: mov rbx, rdx
    rbx = v13575;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t260;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v13575;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t261;

    // 0x1401b08aa: shr rbx, cl
    rbx = t262;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t263;

    // 0x1401b08b0: imul rbx, rax
    rbx = t264;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t265;

    // 0x1401b08c1: imul rax, rbx
    rax = t266;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t267;

    // 0x1401b08d2: xor rcx, rax
    rcx = t268;

    // 0x1401b08df: imul rax, rbx
    rax = t269;

    // 0x1401b08ed: xor r8, rax
    r8 = t270;

    // 0x1401b08fa: imul rax, rbx
    rax = t271;

    // 0x1401b0905: sub r9, rax
    r9 = t272;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t273;
    *(uint8_t*)0x7fff001fee4e = t274;
    *(uint8_t*)0x7fff001fee4d = t275;
    *(uint8_t*)0x7fff001fee4c = t276;
    *(uint8_t*)0x7fff001fee4b = t277;
    *(uint8_t*)0x7fff001fee4a = t278;
    *(uint8_t*)0x7fff001fee49 = t279;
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
    *(uint8_t*)0x7fff001fee77 = t280;
    *(uint8_t*)0x7fff001fee76 = t281;
    *(uint8_t*)0x7fff001fee75 = t282;
    *(uint8_t*)0x7fff001fee74 = t283;
    *(uint8_t*)0x7fff001fee73 = t284;
    *(uint8_t*)0x7fff001fee72 = t285;
    *(uint8_t*)0x7fff001fee71 = t286;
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
    *(uint8_t*)0x7fff001fee97 = t287;
    *(uint8_t*)0x7fff001fee96 = t288;
    *(uint8_t*)0x7fff001fee95 = t289;
    *(uint8_t*)0x7fff001fee94 = t290;
    *(uint8_t*)0x7fff001fee93 = t291;
    *(uint8_t*)0x7fff001fee92 = t292;
    *(uint8_t*)0x7fff001fee91 = t293;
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
    *(uint8_t*)0x7fff001feecf = t294;
    *(uint8_t*)0x7fff001feece = t295;
    *(uint8_t*)0x7fff001feecd = t296;
    *(uint8_t*)0x7fff001feecc = t297;
    *(uint8_t*)0x7fff001feecb = t298;
    *(uint8_t*)0x7fff001feeca = t299;
    *(uint8_t*)0x7fff001feec9 = t300;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t301;
    *(uint8_t*)0x7fff001fee26 = t302;
    *(uint8_t*)0x7fff001fee25 = t303;
    *(uint8_t*)0x7fff001fee24 = t304;
    *(uint8_t*)0x7fff001fee23 = t305;
    *(uint8_t*)0x7fff001fee22 = t306;
    *(uint8_t*)0x7fff001fee21 = t307;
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
    *(uint8_t*)0x7fff001fef2f = t308;
    *(uint8_t*)0x7fff001fef2e = t309;
    *(uint8_t*)0x7fff001fef2d = t310;
    *(uint8_t*)0x7fff001fef2c = t311;
    *(uint8_t*)0x7fff001fef2b = t312;
    *(uint8_t*)0x7fff001fef2a = t313;
    *(uint8_t*)0x7fff001fef29 = t314;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t315;
    *(uint8_t*)0x7fff001fef3e = t316;
    *(uint8_t*)0x7fff001fef3d = t317;
    *(uint8_t*)0x7fff001fef3c = t318;
    *(uint8_t*)0x7fff001fef3b = t319;
    *(uint8_t*)0x7fff001fef3a = t320;
    *(uint8_t*)0x7fff001fef39 = t321;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t322;
    *(uint8_t*)0x7fff001fef46 = t323;
    *(uint8_t*)0x7fff001fef45 = t324;
    *(uint8_t*)0x7fff001fef44 = t325;
    *(uint8_t*)0x7fff001fef43 = t326;
    *(uint8_t*)0x7fff001fef42 = t327;
    *(uint8_t*)0x7fff001fef41 = t328;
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
    *(uint8_t*)0x7fff001fef67 = t329;
    *(uint8_t*)0x7fff001fef66 = t330;
    *(uint8_t*)0x7fff001fef65 = t331;
    *(uint8_t*)0x7fff001fef64 = t332;
    *(uint8_t*)0x7fff001fef63 = t333;
    *(uint8_t*)0x7fff001fef62 = t334;
    *(uint8_t*)0x7fff001fef61 = t335;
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
    *(uint8_t*)0x7fff001fef97 = t336;
    *(uint8_t*)0x7fff001fef96 = t337;
    *(uint8_t*)0x7fff001fef95 = t338;
    *(uint8_t*)0x7fff001fef94 = t339;
    *(uint8_t*)0x7fff001fef93 = t340;
    *(uint8_t*)0x7fff001fef92 = t341;
    *(uint8_t*)0x7fff001fef91 = t342;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t343;
    *(uint8_t*)0x7fff001fef9e = t344;
    *(uint8_t*)0x7fff001fef9d = t345;
    *(uint8_t*)0x7fff001fef9c = t346;
    *(uint8_t*)0x7fff001fef9b = t347;
    *(uint8_t*)0x7fff001fef9a = t348;
    *(uint8_t*)0x7fff001fef99 = t349;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t350;
    *(uint8_t*)0x7fff001fefb6 = t351;
    *(uint8_t*)0x7fff001fefb5 = t352;
    *(uint8_t*)0x7fff001fefb4 = t353;
    *(uint8_t*)0x7fff001fefb3 = t354;
    *(uint8_t*)0x7fff001fefb2 = t355;
    *(uint8_t*)0x7fff001fefb1 = t356;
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

    // 0x140393256: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1424c0aa0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1424c0ab1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1423b2ae5: push rbp
    *(uint8_t*)0x7fff001fee37 = t329;
    *(uint8_t*)0x7fff001fee36 = t330;
    *(uint8_t*)0x7fff001fee35 = t331;
    *(uint8_t*)0x7fff001fee34 = t332;
    *(uint8_t*)0x7fff001fee33 = t333;
    *(uint8_t*)0x7fff001fee32 = t334;
    *(uint8_t*)0x7fff001fee31 = t335;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1423b2b00: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x1423b2b28: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5bc1964aee8f948d;

    // 0x1423b2b32: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v2835;

    // 0x1423b2b45: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x5bc1964aee8f948e;

    // 0x1423b2b4b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2867;

    // 0x1423b2ba2: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t357;
    *(uint8_t*)0x7fff001fedf6 = t358;
    *(uint8_t*)0x7fff001fedf5 = t359;
    *(uint8_t*)0x7fff001fedf4 = t360;
    *(uint8_t*)0x7fff001fedf3 = t361;
    *(uint8_t*)0x7fff001fedf2 = t362;
    *(uint8_t*)0x7fff001fedf1 = t363;
    *(uint64_t*)0x7fff001fedf0 = v2951;

    // 0x1423b2bd3: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x2a1d0eedb3c1b17;

    // 0x1423b2bda: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3022;

    // 0x1423b2bea: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x2a1d0eedb3c1b18;

    // 0x1423b2bf0: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3052;

    // 0x1423b2c0d: cmp r15, r9
    *(bytes<0>*)<sym> = 0xea8175b20d5bf68c;

    // 0x1423b2c17: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v3097;

    // 0x1423b2d26: mov qword ptr [rbp - 0x138], r14
    *(uint64_t*)0x7fff001fecf8 = v3415;

    // 0x1423b2d67: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x1423b2d72: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed83 = 0xaa;
    *(uint8_t*)0x7fff001fed82 = 0x63;
    *(uint8_t*)0x7fff001fed81 = 0xb1;
    *(uint64_t*)0x7fff001fed80 = v3510;

    // 0x1423b2d7e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t364;
    *(uint8_t*)0x7fff001fee06 = t365;
    *(uint8_t*)0x7fff001fee05 = t366;
    *(uint8_t*)0x7fff001fee04 = t367;
    *(uint8_t*)0x7fff001fee03 = t368;
    *(uint8_t*)0x7fff001fee02 = t369;
    *(uint8_t*)0x7fff001fee01 = t370;
    *(uint64_t*)0x7fff001fee00 = v3523;

    // 0x1423b2d87: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t371;
    *(uint8_t*)0x7fff001fed2e = t372;
    *(uint8_t*)0x7fff001fed2d = t373;
    *(uint8_t*)0x7fff001fed2c = t374;
    *(uint8_t*)0x7fff001fed2b = t375;
    *(uint8_t*)0x7fff001fed2a = t376;
    *(uint8_t*)0x7fff001fed29 = t377;
    *(uint64_t*)0x7fff001fed28 = v3536;

    // 0x1423b2d98: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t378;
    *(uint8_t*)0x7fff001fed06 = t379;
    *(uint8_t*)0x7fff001fed05 = t380;
    *(uint8_t*)0x7fff001fed04 = t381;
    *(uint8_t*)0x7fff001fed03 = t382;
    *(uint8_t*)0x7fff001fed02 = t383;
    *(uint8_t*)0x7fff001fed01 = t384;
    *(uint64_t*)0x7fff001fed00 = v3551;

    // 0x1423b2da7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t385;
    *(uint8_t*)0x7fff001fee1e = t386;
    *(uint8_t*)0x7fff001fee1d = t387;
    *(uint8_t*)0x7fff001fee1c = t388;
    *(uint8_t*)0x7fff001fee1b = t389;
    *(uint8_t*)0x7fff001fee1a = t390;
    *(uint8_t*)0x7fff001fee19 = t391;
    *(uint64_t*)0x7fff001fee18 = v3564;

    // 0x1423b2db3: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t392;
    *(uint8_t*)0x7fff001fed26 = t393;
    *(uint8_t*)0x7fff001fed25 = t394;
    *(uint8_t*)0x7fff001fed24 = t395;
    *(uint8_t*)0x7fff001fed23 = t396;
    *(uint8_t*)0x7fff001fed22 = t397;
    *(uint8_t*)0x7fff001fed21 = t398;
    *(uint64_t*)0x7fff001fed20 = v3577;

    // 0x1423b2dc2: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t399;
    *(uint8_t*)0x7fff001fed3e = t400;
    *(uint8_t*)0x7fff001fed3d = t401;
    *(uint8_t*)0x7fff001fed3c = t402;
    *(uint8_t*)0x7fff001fed3b = t403;
    *(uint8_t*)0x7fff001fed3a = t404;
    *(uint8_t*)0x7fff001fed39 = t405;
    *(uint64_t*)0x7fff001fed38 = v3590;

    // 0x1423b2dd1: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t406;
    *(uint8_t*)0x7fff001fed1e = t407;
    *(uint8_t*)0x7fff001fed1d = t408;
    *(uint8_t*)0x7fff001fed1c = t409;
    *(uint8_t*)0x7fff001fed1b = t410;
    *(uint8_t*)0x7fff001fed1a = t411;
    *(uint8_t*)0x7fff001fed19 = t412;
    *(uint64_t*)0x7fff001fed18 = v3603;

    // 0x1423b2de0: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t413;
    *(uint8_t*)0x7fff001fee16 = t414;
    *(uint8_t*)0x7fff001fee15 = t415;
    *(uint8_t*)0x7fff001fee14 = t416;
    *(uint8_t*)0x7fff001fee13 = t417;
    *(uint8_t*)0x7fff001fee12 = t418;
    *(uint8_t*)0x7fff001fee11 = t419;
    *(uint64_t*)0x7fff001fee10 = v3616;

    // 0x1423b2dec: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3629;

    // 0x1423b2dfb: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3642;

    // 0x1423b2e0a: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t420;
    *(uint8_t*)0x7fff001fed0e = t421;
    *(uint8_t*)0x7fff001fed0d = t422;
    *(uint8_t*)0x7fff001fed0c = t423;
    *(uint8_t*)0x7fff001fed0b = t424;
    *(uint8_t*)0x7fff001fed0a = t425;
    *(uint8_t*)0x7fff001fed09 = t426;
    *(uint64_t*)0x7fff001fed08 = v3655;

    // 0x1423b2e1b: mov qword ptr [rcx + rdx], r8
    *(uint64_t*)0x7fff001fecf0 = v2970;

    // 0x1423b2e35: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9f3c4f4efe2c44de;

    // 0x1423b2e69: mov qword ptr [rbp - 0x120], r10
    *(uint64_t*)0x7fff001fed10 = v3760;

    // 0x1423b2ef2: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v3549;

    // 0x1423b2f51: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4035;

    // 0x1423b2f77: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4078;

    // 0x1423b3075: mov qword ptr [rbp - 0xe8], r15
    *(uint64_t*)0x7fff001fed48 = v2807;

    // 0x1423b308c: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4413;

    // 0x1423b30a7: mov qword ptr [rbp - 0xd8], r13
    *(uint64_t*)0x7fff001fed58 = v3181;

    // 0x1423b30e0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb0e70558d01ed04;

    // 0x1423b3131: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v4597;

    // 0x1423b313e: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v4194;

    // 0x1423b314b: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fed68 = v4430;

    // 0x1423b31c1: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v4773;

    // 0x1423b31cb: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v4544;

    // 0x1423b31fe: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4840;

    // 0x1423b3211: cmp r9, rax
    *(bytes<0>*)<sym> = 0x4ccc4241e8bf3a9e;

    // 0x1423b321a: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v4883;

    // 0x1423b325a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf4f4612d2ae51bd3;

    // 0x1423b32a7: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xc77e28e7f11acabf;

    // 0x1423b32b2: mov dword ptr [rbp - 0x54], ecx
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x1423b32bc: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v5069;

    // 0x1423b32c7: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v5094;

    // 0x1423b3301: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t427;
    *(uint8_t*)0x7fff001fee1e = t428;
    *(uint8_t*)0x7fff001fee1d = t429;
    *(uint8_t*)0x7fff001fee1c = t430;
    *(uint8_t*)0x7fff001fee1b = t431;
    *(uint8_t*)0x7fff001fee1a = t432;
    *(uint8_t*)0x7fff001fee19 = t433;
    *(uint64_t*)0x7fff001fee18 = v5176;

    // 0x1423b3342: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5252;

    // 0x1423b33c9: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5422;

    // 0x1423b33e4: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v5462;

    // 0x1423b33ef: mov qword ptr [r11], r8
    *(uint64_t*)0x7fff001fee40 = v5462;

    // 0x1423b33f2: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t434;
    *(uint8_t*)0x7fff001fee4e = t435;
    *(uint8_t*)0x7fff001fee4d = t436;
    *(uint8_t*)0x7fff001fee4c = t437;
    *(uint8_t*)0x7fff001fee4b = t438;
    *(uint8_t*)0x7fff001fee4a = t439;
    *(uint8_t*)0x7fff001fee49 = t440;
    *(uint64_t*)0x7fff001fee48 = v5444;

    // 0x1423b340e: mov qword ptr [r11 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t441;
    *(uint8_t*)0x7fff001fee76 = t442;
    *(uint8_t*)0x7fff001fee75 = t443;
    *(uint8_t*)0x7fff001fee74 = t444;
    *(uint8_t*)0x7fff001fee73 = t445;
    *(uint8_t*)0x7fff001fee72 = t446;
    *(uint8_t*)0x7fff001fee71 = t447;
    *(uint64_t*)0x7fff001fee70 = v5528;

    // 0x1423b3460: mov qword ptr [r11 + 0x48], r10
    *(uint64_t*)0x7fff001fee88 = v5595;

    // 0x1423b3468: mov qword ptr [r11 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t448;
    *(uint8_t*)0x7fff001feece = t449;
    *(uint8_t*)0x7fff001feecd = t450;
    *(uint8_t*)0x7fff001feecc = t451;
    *(uint8_t*)0x7fff001feecb = t452;
    *(uint8_t*)0x7fff001feeca = t453;
    *(uint8_t*)0x7fff001feec9 = t454;
    *(uint64_t*)0x7fff001feec8 = v5614;

    // 0x1423b3492: mov qword ptr [r11 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t455;
    *(uint8_t*)0x7fff001fef2e = t456;
    *(uint8_t*)0x7fff001fef2d = t457;
    *(uint8_t*)0x7fff001fef2c = t458;
    *(uint8_t*)0x7fff001fef2b = t459;
    *(uint8_t*)0x7fff001fef2a = t460;
    *(uint8_t*)0x7fff001fef29 = t461;
    *(uint64_t*)0x7fff001fef28 = v5643;

    // 0x1423b34ee: mov qword ptr [r15 + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v5734;

    // 0x1423b355a: mov qword ptr [r15 + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = t462;
    *(uint8_t*)0x7fff001fef46 = t463;
    *(uint8_t*)0x7fff001fef45 = t464;
    *(uint8_t*)0x7fff001fef44 = t465;
    *(uint8_t*)0x7fff001fef43 = t466;
    *(uint8_t*)0x7fff001fef42 = t467;
    *(uint8_t*)0x7fff001fef41 = t468;
    *(uint64_t*)0x7fff001fef40 = v5854;

    // 0x1423b35a4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t469;
    *(uint8_t*)0x7fff001fee1e = t470;
    *(uint8_t*)0x7fff001fee1d = t471;
    *(uint8_t*)0x7fff001fee1c = t472;
    *(uint8_t*)0x7fff001fee1b = t473;
    *(uint8_t*)0x7fff001fee1a = t474;
    *(uint8_t*)0x7fff001fee19 = t475;
    *(uint64_t*)0x7fff001fee18 = v5909;

    // 0x1423b35ba: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t476;
    *(uint8_t*)0x7fff001fee16 = t477;
    *(uint8_t*)0x7fff001fee15 = t478;
    *(uint8_t*)0x7fff001fee14 = t479;
    *(uint8_t*)0x7fff001fee13 = t480;
    *(uint8_t*)0x7fff001fee12 = t481;
    *(uint8_t*)0x7fff001fee11 = t482;
    *(uint64_t*)0x7fff001fee10 = v5930;

    // 0x1423b35e6: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5963;

    // 0x1423b36ca: mov qword ptr [r12 + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t483;
    *(uint8_t*)0x7fff001fef66 = t484;
    *(uint8_t*)0x7fff001fef65 = t485;
    *(uint8_t*)0x7fff001fef64 = t486;
    *(uint8_t*)0x7fff001fef63 = t487;
    *(uint8_t*)0x7fff001fef62 = t488;
    *(uint8_t*)0x7fff001fef61 = t489;
    *(uint64_t*)0x7fff001fef60 = v5889;

    // 0x1423b372d: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t490;
    *(uint8_t*)0x7fff001fef96 = t491;
    *(uint8_t*)0x7fff001fef95 = t492;
    *(uint8_t*)0x7fff001fef94 = t493;
    *(uint8_t*)0x7fff001fef93 = t494;
    *(uint8_t*)0x7fff001fef92 = t495;
    *(uint8_t*)0x7fff001fef91 = t496;
    *(uint64_t*)0x7fff001fef90 = v6334;

    // 0x1423b373f: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t497;
    *(uint8_t*)0x7fff001fef9e = t498;
    *(uint8_t*)0x7fff001fef9d = t499;
    *(uint8_t*)0x7fff001fef9c = t500;
    *(uint8_t*)0x7fff001fef9b = t501;
    *(uint8_t*)0x7fff001fef9a = t502;
    *(uint8_t*)0x7fff001fef99 = t503;
    *(uint64_t*)0x7fff001fef98 = v6363;

    // 0x1423b3755: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v6384;

    // 0x1423b375d: mov qword ptr [r12 + 0x168], rcx
    *(uint64_t*)0x7fff001fefa8 = v6392;

    // 0x1423b379d: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t504;
    *(uint8_t*)0x7fff001fefb6 = t505;
    *(uint8_t*)0x7fff001fefb5 = t506;
    *(uint8_t*)0x7fff001fefb4 = t507;
    *(uint8_t*)0x7fff001fefb3 = t508;
    *(uint8_t*)0x7fff001fefb2 = t509;
    *(uint8_t*)0x7fff001fefb1 = t510;
    *(uint64_t*)0x7fff001fefb0 = v6474;

    // 0x1423b384e: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6667;

    // 0x1411df6a2: push rbp
    *(uint8_t*)0x7fff001fee37 = t511;
    *(uint8_t*)0x7fff001fee36 = t512;
    *(uint8_t*)0x7fff001fee35 = t513;
    *(uint8_t*)0x7fff001fee34 = t514;
    *(uint8_t*)0x7fff001fee33 = t515;
    *(uint8_t*)0x7fff001fee32 = t516;
    *(uint8_t*)0x7fff001fee31 = t517;
    *(uint64_t*)0x7fff001fee30 = v6910;

    // 0x1411df6b8: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v6939;

    // 0x1411df6c7: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6952;

    // 0x1411df6ea: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7e6774f54e3f9649;

    // 0x1411df6f1: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1411df701: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7e6774f54e3f964a;

    // 0x1411df72e: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v7011;

    // 0x1411df73c: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x540ac54b2445b69d;

    // 0x1411df73f: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1411df750: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x540ac54b2445b69e;

    // 0x1411df77e: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v7088;

    // 0x1411df78f: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v7169;

    // 0x1411df7b9: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t518;
    *(uint8_t*)0x7fff001fedae = t519;
    *(uint8_t*)0x7fff001fedad = t520;
    *(uint8_t*)0x7fff001fedac = t521;
    *(uint8_t*)0x7fff001fedab = t522;
    *(uint8_t*)0x7fff001fedaa = t523;
    *(uint8_t*)0x7fff001feda9 = t524;
    *(uint64_t*)0x7fff001feda8 = v7223;

    // 0x1411df7d1: mov dword ptr [rbp - 0xac], r9d
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x1411df7e3: mov dword ptr [rbp - 0xa8], r9d
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1411df7f4: cmp dil, 0x17
    *(bytes<0>*)<sym> = 0xf1;

    // 0x1411df806: cmp dil, dl
    *(bytes<0>*)<sym> = 0x2;

    // 0x1411df80d: cmp bl, 0x11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411df820: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = 0xe6;

    // 0x1411df827: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t525;
    *(uint8_t*)0x7fff001fedbe = t526;
    *(uint8_t*)0x7fff001fedbd = t527;
    *(uint8_t*)0x7fff001fedbc = t528;
    *(uint8_t*)0x7fff001fedbb = t529;
    *(uint8_t*)0x7fff001fedba = t530;
    *(uint8_t*)0x7fff001fedb9 = t531;
    *(uint64_t*)0x7fff001fedb8 = v7238;

    // 0x1411df838: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x21;
    *(uint8_t*)0x7fff001fed46 = 0xfb;
    *(uint8_t*)0x7fff001fed45 = 0x2e;
    *(uint8_t*)0x7fff001fed44 = 0x54;
    *(uint8_t*)0x7fff001fed43 = 0xe7;
    *(uint8_t*)0x7fff001fed42 = 0x75;
    *(uint8_t*)0x7fff001fed41 = 0x1c;
    *(uint64_t*)0x7fff001fed40 = v7415;

    // 0x1411df843: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t532;
    *(uint8_t*)0x7fff001fedce = t533;
    *(uint8_t*)0x7fff001fedcd = t534;
    *(uint8_t*)0x7fff001fedcc = t535;
    *(uint8_t*)0x7fff001fedcb = t536;
    *(uint8_t*)0x7fff001fedca = t537;
    *(uint8_t*)0x7fff001fedc9 = t538;
    *(uint64_t*)0x7fff001fedc8 = v7428;

    // 0x1411df84b: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v7441;

    // 0x1411df853: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t539;
    *(uint8_t*)0x7fff001fedb6 = t540;
    *(uint8_t*)0x7fff001fedb5 = t541;
    *(uint8_t*)0x7fff001fedb4 = t542;
    *(uint8_t*)0x7fff001fedb3 = t543;
    *(uint8_t*)0x7fff001fedb2 = t544;
    *(uint8_t*)0x7fff001fedb1 = t545;
    *(uint64_t*)0x7fff001fedb0 = v7454;

    // 0x1411df85e: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t546;
    *(uint8_t*)0x7fff001fedf6 = t547;
    *(uint8_t*)0x7fff001fedf5 = t548;
    *(uint8_t*)0x7fff001fedf4 = t549;
    *(uint8_t*)0x7fff001fedf3 = t550;
    *(uint8_t*)0x7fff001fedf2 = t551;
    *(uint8_t*)0x7fff001fedf1 = t552;
    *(uint64_t*)0x7fff001fedf0 = v7467;

    // 0x1411df869: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v7480;

    // 0x1411df874: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v7493;

    // 0x1411df882: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v7506;

    // 0x1411df890: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t553;
    *(uint8_t*)0x7fff001fed66 = t554;
    *(uint8_t*)0x7fff001fed65 = t555;
    *(uint8_t*)0x7fff001fed64 = t556;
    *(uint8_t*)0x7fff001fed63 = t557;
    *(uint8_t*)0x7fff001fed62 = t558;
    *(uint8_t*)0x7fff001fed61 = t559;
    *(uint64_t*)0x7fff001fed60 = v7519;

    // 0x1411df89e: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = t560;
    *(uint8_t*)0x7fff001fec8e = t561;
    *(uint8_t*)0x7fff001fec8d = t562;
    *(uint8_t*)0x7fff001fec8c = t563;
    *(uint8_t*)0x7fff001fec8b = t564;
    *(uint8_t*)0x7fff001fec8a = t565;
    *(uint8_t*)0x7fff001fec89 = t566;
    *(uint64_t*)0x7fff001fec88 = v7532;

    // 0x1411df8ac: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = t567;
    *(uint8_t*)0x7fff001fec86 = t568;
    *(uint8_t*)0x7fff001fec85 = t569;
    *(uint8_t*)0x7fff001fec84 = t570;
    *(uint8_t*)0x7fff001fec83 = t571;
    *(uint8_t*)0x7fff001fec82 = t572;
    *(uint8_t*)0x7fff001fec81 = t573;
    *(uint64_t*)0x7fff001fec80 = v7545;

    // 0x1411df8c1: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t574;
    *(uint8_t*)0x7fff001fed4e = t575;
    *(uint8_t*)0x7fff001fed4d = t576;
    *(uint8_t*)0x7fff001fed4c = t577;
    *(uint8_t*)0x7fff001fed4b = t578;
    *(uint8_t*)0x7fff001fed4a = t579;
    *(uint8_t*)0x7fff001fed49 = t580;
    *(uint64_t*)0x7fff001fed48 = v7560;

    // 0x1411df8cf: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v7573;

    // 0x1411df8dd: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v7586;

    // 0x1411df8eb: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = t581;
    *(uint8_t*)0x7fff001fec6e = t582;
    *(uint8_t*)0x7fff001fec6d = t583;
    *(uint8_t*)0x7fff001fec6c = t584;
    *(uint8_t*)0x7fff001fec6b = t585;
    *(uint8_t*)0x7fff001fec6a = t586;
    *(uint8_t*)0x7fff001fec69 = t587;
    *(uint64_t*)0x7fff001fec68 = v7599;

    // 0x1411df952: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t588;
    *(uint8_t*)0x7fff001fedd6 = t589;
    *(uint8_t*)0x7fff001fedd5 = t590;
    *(uint8_t*)0x7fff001fedd4 = t591;
    *(uint8_t*)0x7fff001fedd3 = t592;
    *(uint8_t*)0x7fff001fedd2 = t593;
    *(uint8_t*)0x7fff001fedd1 = t594;
    *(uint64_t*)0x7fff001fedd0 = v7705;

    // 0x1411df960: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001fec67 = t588;
    *(uint8_t*)0x7fff001fec66 = t589;
    *(uint8_t*)0x7fff001fec65 = t590;
    *(uint8_t*)0x7fff001fec64 = t591;
    *(uint8_t*)0x7fff001fec63 = t592;
    *(uint8_t*)0x7fff001fec62 = t593;
    *(uint8_t*)0x7fff001fec61 = t594;
    *(uint64_t*)0x7fff001fec60 = v7705;

    // 0x1411df970: cmp r15, rax
    *(bytes<0>*)<sym> = 0x366a3db37d1411dc;

    // 0x1411df9c6: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v7755;

    // 0x1411df9ce: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xe3;
    *(uint8_t*)0x7fff001fed56 = 0x56;
    *(uint8_t*)0x7fff001fed55 = 0xfb;
    *(uint8_t*)0x7fff001fed54 = 0xdd;
    *(uint8_t*)0x7fff001fed53 = 0x24;
    *(uint8_t*)0x7fff001fed52 = 0x40;
    *(uint8_t*)0x7fff001fed51 = 0x86;
    *(uint64_t*)0x7fff001fed50 = v7838;

    // 0x1411df9da: mov ebx, edx
    *(bytes<0>*)<sym> = t595;

    // 0x1411df9dc: and ebx, ecx
    *(bytes<0>*)<sym> = t596;

    // 0x1411df9f4: cmp edi, eax
    *(bytes<0>*)<sym> = 0xfffc0000;

    // 0x1411df9fe: add eax, edx
    *(bytes<0>*)<sym> = t597;

    // 0x1411dfa03: and eax, ecx
    *(bytes<0>*)<sym> = t598;

    // 0x1411dfa0c: mov r10d, r9d
    *(bytes<0>*)<sym> = t599;

    // 0x1411dfa0f: and r10d, ecx
    *(bytes<0>*)<sym> = t600;

    // 0x1411dfa17: cmp ebx, eax
    *(bytes<0>*)<sym> = t601;

    // 0x1411dfa21: add r9d, r11d
    *(bytes<0>*)<sym> = t602;

    // 0x1411dfa24: and ecx, r9d
    *(bytes<0>*)<sym> = t603;

    // 0x1411dfa34: cmp r10d, ecx
    *(bytes<0>*)<sym> = t604;

    // 0x1411dfa3a: and edi, r11d
    *(bytes<0>*)<sym> = t605;

    // 0x1411dfa3d: or edi, ebx
    *(bytes<0>*)<sym> = t606;

    // 0x1411dfa3f: add edi, edx
    *(bytes<0>*)<sym> = t607;

    // 0x1411dfae3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411dfaeb: mov dword ptr [rbp - 0xa4], edx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint32_t*)0x7fff001fed8c = 0x1;

    // 0x1411dfb01: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v8159;

    // 0x1411dfb27: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v8197;

    // 0x1411dfb37: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411dfb3d: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x1;

    // 0x1411dfb82: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411dfb88: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint32_t*)0x7fff001fed94 = 0x1;

    // 0x1411dfc18: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t608;
    *(uint8_t*)0x7fff001fee16 = t609;
    *(uint8_t*)0x7fff001fee15 = t610;
    *(uint8_t*)0x7fff001fee14 = t611;
    *(uint8_t*)0x7fff001fee13 = t612;
    *(uint8_t*)0x7fff001fee12 = t613;
    *(uint8_t*)0x7fff001fee11 = t614;
    *(uint64_t*)0x7fff001fee10 = v8601;

    // 0x1411dfc2a: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t615;
    *(uint8_t*)0x7fff001fee1e = t616;
    *(uint8_t*)0x7fff001fee1d = t617;
    *(uint8_t*)0x7fff001fee1c = t618;
    *(uint8_t*)0x7fff001fee1b = t619;
    *(uint8_t*)0x7fff001fee1a = t620;
    *(uint8_t*)0x7fff001fee19 = t621;
    *(uint64_t*)0x7fff001fee18 = v8636;

    // 0x1411dfc39: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v8525;

    // 0x1411dfceb: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x1d;
    *(uint8_t*)0x7fff001fecc6 = 0xd8;
    *(uint8_t*)0x7fff001fecc5 = 0xe;
    *(uint8_t*)0x7fff001fecc4 = 0x2d;
    *(uint8_t*)0x7fff001fecc3 = 0x58;
    *(uint8_t*)0x7fff001fecc2 = 0xf3;
    *(uint8_t*)0x7fff001fecc1 = 0xdd;
    *(uint64_t*)0x7fff001fecc0 = v8870;

    // 0x1411dfdb9: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x40;
    *(uint8_t*)0x7fff001fecba = 0x1b;
    *(uint8_t*)0x7fff001fecb9 = 0x8;
    *(uint64_t*)0x7fff001fecb8 = v9081;

    // 0x1411dfe27: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t622;
    *(uint8_t*)0x7fff001fee16 = t623;
    *(uint8_t*)0x7fff001fee15 = t624;
    *(uint8_t*)0x7fff001fee14 = t625;
    *(uint8_t*)0x7fff001fee13 = t626;
    *(uint8_t*)0x7fff001fee12 = t627;
    *(uint8_t*)0x7fff001fee11 = t628;
    *(uint64_t*)0x7fff001fee10 = v9215;

    // 0x1411dfe2f: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t629;
    *(uint8_t*)0x7fff001fed26 = t630;
    *(uint8_t*)0x7fff001fed25 = t631;
    *(uint8_t*)0x7fff001fed24 = t632;
    *(uint8_t*)0x7fff001fed23 = t633;
    *(uint8_t*)0x7fff001fed22 = t634;
    *(uint8_t*)0x7fff001fed21 = t635;
    *(uint64_t*)0x7fff001fed20 = v9230;

    // 0x1411dfe3e: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t636;
    *(uint8_t*)0x7fff001fee1e = t637;
    *(uint8_t*)0x7fff001fee1d = t638;
    *(uint8_t*)0x7fff001fee1c = t639;
    *(uint8_t*)0x7fff001fee1b = t640;
    *(uint8_t*)0x7fff001fee1a = t641;
    *(uint8_t*)0x7fff001fee19 = t642;
    *(uint64_t*)0x7fff001fee18 = v9247;

    // 0x1411dfe46: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t643;
    *(uint8_t*)0x7fff001fed2e = t644;
    *(uint8_t*)0x7fff001fed2d = t645;
    *(uint8_t*)0x7fff001fed2c = t646;
    *(uint8_t*)0x7fff001fed2b = t647;
    *(uint8_t*)0x7fff001fed2a = t648;
    *(uint8_t*)0x7fff001fed29 = t649;
    *(uint64_t*)0x7fff001fed28 = v9262;

    // 0x1411dfe51: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3;
    *(uint64_t*)0x7fff001fed18 = v9277;

    // 0x1411dfe5b: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0xad;
    *(uint8_t*)0x7fff001feca6 = 0xa6;
    *(uint8_t*)0x7fff001feca5 = 0x56;
    *(uint8_t*)0x7fff001feca4 = 0x25;
    *(uint8_t*)0x7fff001feca3 = 0x46;
    *(uint8_t*)0x7fff001feca2 = 0x3d;
    *(uint8_t*)0x7fff001feca1 = 0xb5;
    *(uint64_t*)0x7fff001feca0 = v9292;

    // 0x1411dfe84: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v9343;

    // 0x1411dfe95: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v9037;

    // 0x1411dfed3: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v9441;

    // 0x1411dfeff: mov qword ptr [rbp - 0x180], r13
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x7f;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x1f;
    *(uint8_t*)0x7fff001fecb1 = 0xee;
    *(uint64_t*)0x7fff001fecb0 = v6937;

    // 0x1411dff28: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x883b89980b697e20;

    // 0x1411dff2e: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v9563;

    // 0x1411dff67: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9622;

    // 0x1411dffd6: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0xf7;
    *(uint8_t*)0x7fff001fecd6 = 0xac;
    *(uint8_t*)0x7fff001fecd5 = 0xa1;
    *(uint8_t*)0x7fff001fecd4 = 0x8c;
    *(uint8_t*)0x7fff001fecd3 = 0xbf;
    *(uint8_t*)0x7fff001fecd2 = 0x44;
    *(uint8_t*)0x7fff001fecd1 = 0x73;
    *(uint64_t*)0x7fff001fecd0 = v9751;

    // 0x1411e0019: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x5a;
    *(uint8_t*)0x7fff001fecce = 0xbf;
    *(uint8_t*)0x7fff001feccd = 0x24;
    *(uint8_t*)0x7fff001feccc = 0x14;
    *(uint8_t*)0x7fff001feccb = 0x73;
    *(uint8_t*)0x7fff001fecca = 0x25;
    *(uint8_t*)0x7fff001fecc9 = 0xfd;
    *(uint64_t*)0x7fff001fecc8 = v9829;

    // 0x1411e003a: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0xaf;
    *(uint8_t*)0x7fff001fecde = 0x6a;
    *(uint8_t*)0x7fff001fecdd = 0xbc;
    *(uint8_t*)0x7fff001fecdc = 0xcd;
    *(uint8_t*)0x7fff001fecdb = 0xfc;
    *(uint8_t*)0x7fff001fecda = 0x2f;
    *(uint8_t*)0x7fff001fecd9 = 0x49;
    *(uint64_t*)0x7fff001fecd8 = v9867;

    // 0x1411e0045: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0xca;
    *(uint8_t*)0x7fff001fed6e = 0xd1;
    *(uint8_t*)0x7fff001fed6d = 0x4;
    *(uint8_t*)0x7fff001fed6c = 0xf2;
    *(uint8_t*)0x7fff001fed6b = 0x7c;
    *(uint8_t*)0x7fff001fed6a = 0x3f;
    *(uint8_t*)0x7fff001fed69 = 0x40;
    *(uint64_t*)0x7fff001fed68 = v8692;

    // 0x1411e0051: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xb4;

    // 0x1411e005e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9919;

    // 0x1411e00b2: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0xe6;
    *(uint8_t*)0x7fff001fecae = 0x5c;
    *(uint8_t*)0x7fff001fecad = 0x46;
    *(uint8_t*)0x7fff001fecac = 0xdb;
    *(uint8_t*)0x7fff001fecab = 0xd5;
    *(uint8_t*)0x7fff001fecaa = 0xc8;
    *(uint8_t*)0x7fff001feca9 = 0x8a;
    *(uint64_t*)0x7fff001feca8 = v10030;

    // 0x1411e0148: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t650;
    *(uint8_t*)0x7fff001fecf6 = t651;
    *(uint8_t*)0x7fff001fecf5 = t652;
    *(uint8_t*)0x7fff001fecf4 = t653;
    *(uint8_t*)0x7fff001fecf3 = t654;
    *(uint8_t*)0x7fff001fecf2 = t655;
    *(uint8_t*)0x7fff001fecf1 = t656;
    *(uint64_t*)0x7fff001fecf0 = v10203;

    // 0x1411e0191: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t657;
    *(uint8_t*)0x7fff001fecfe = t658;
    *(uint8_t*)0x7fff001fecfd = t659;
    *(uint8_t*)0x7fff001fecfc = t660;
    *(uint8_t*)0x7fff001fecfb = t661;
    *(uint8_t*)0x7fff001fecfa = t662;
    *(uint8_t*)0x7fff001fecf9 = t663;
    *(uint64_t*)0x7fff001fecf8 = v10285;

    // 0x1411e01da: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t664;
    *(uint8_t*)0x7fff001fed06 = t665;
    *(uint8_t*)0x7fff001fed05 = t666;
    *(uint8_t*)0x7fff001fed04 = t667;
    *(uint8_t*)0x7fff001fed03 = t668;
    *(uint8_t*)0x7fff001fed02 = t669;
    *(uint8_t*)0x7fff001fed01 = t670;
    *(uint64_t*)0x7fff001fed00 = v10367;

    // 0x1411e0201: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10410;

    // 0x1411e023c: and edx, eax
    *(bytes<0>*)<sym> = t671;

    // 0x1411e023e: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t672;
    *(uint8_t*)0x7fff001fedee = t673;
    *(uint8_t*)0x7fff001feded = t674;
    *(uint8_t*)0x7fff001fedec = t675;
    *(uint8_t*)0x7fff001fedeb = t676;
    *(uint8_t*)0x7fff001fedea = t677;
    *(uint8_t*)0x7fff001fede9 = t678;
    *(uint64_t*)0x7fff001fede8 = v10493;

    // 0x1411e02bd: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10672;

    // 0x1411e02ff: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t679;
    *(uint8_t*)0x7fff001fedfe = t680;
    *(uint8_t*)0x7fff001fedfd = t681;
    *(uint8_t*)0x7fff001fedfc = t682;
    *(uint8_t*)0x7fff001fedfb = t683;
    *(uint8_t*)0x7fff001fedfa = t684;
    *(uint8_t*)0x7fff001fedf9 = t685;
    *(uint64_t*)0x7fff001fedf8 = v10748;

    // 0x1411e030a: mov eax, r10d
    *(bytes<0>*)<sym> = t686;

    // 0x1411e030d: and eax, 0x6dee9
    *(bytes<0>*)<sym> = t687;

    // 0x1411e0312: add eax, eax
    *(bytes<0>*)<sym> = t688;

    // 0x1411e0319: lea ebx, [r10 + rdi]
    *(bytes<0>*)<sym> = t689;

    // 0x1411e0322: and ebx, ecx
    *(bytes<0>*)<sym> = t690;

    // 0x1411e0324: neg eax
    *(bytes<0>*)<sym> = t691;

    // 0x1411e0326: lea edx, [r10 + rax]
    *(bytes<0>*)<sym> = t692;

    // 0x1411e032a: add edx, 0x46dee9
    *(bytes<0>*)<sym> = t693;

    // 0x1411e0330: and edx, ecx
    *(bytes<0>*)<sym> = t694;

    // 0x1411e0340: and esi, 0xdd729
    *(bytes<0>*)<sym> = t695;

    // 0x1411e0349: cmp ebx, edi
    *(bytes<0>*)<sym> = t696;

    // 0x1411e0351: cmp edx, ebx
    *(bytes<0>*)<sym> = t697;

    // 0x1411e0357: add r8d, r13d
    *(bytes<0>*)<sym> = t698;

    // 0x1411e0360: lea ebx, [r8 + r15]
    *(bytes<0>*)<sym> = t699;

    // 0x1411e0367: and r11d, ecx
    *(bytes<0>*)<sym> = t700;

    // 0x1411e036a: sub ebx, esi
    *(bytes<0>*)<sym> = t701;

    // 0x1411e036c: sub ebx, edi
    *(bytes<0>*)<sym> = t702;

    // 0x1411e036e: and ecx, ebx
    *(bytes<0>*)<sym> = t703;

    // 0x1411e0385: and ebx, 0x17aac
    *(bytes<0>*)<sym> = t704;

    // 0x1411e038d: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t705;

    // 0x1411e0397: and eax, r13d
    *(bytes<0>*)<sym> = t706;

    // 0x1411e039d: cmp r11d, r15d
    *(bytes<0>*)<sym> = t707;

    // 0x1411e03a4: or r8d, eax
    *(bytes<0>*)<sym> = t708;

    // 0x1411e03a9: add esi, edi
    *(bytes<0>*)<sym> = t709;

    // 0x1411e03ae: and eax, edi
    *(bytes<0>*)<sym> = t710;

    // 0x1411e03b2: cmp ecx, r11d
    *(bytes<0>*)<sym> = t711;

    // 0x1411e03c4: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v11077;

    // 0x1411e03d5: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11092;

    // 0x1411e03fb: or esi, eax
    *(bytes<0>*)<sym> = t712;

    // 0x1411e03fd: or esi, ebx
    *(bytes<0>*)<sym> = t713;

    // 0x1411e03ff: add r8d, r12d
    *(bytes<0>*)<sym> = t714;

    // 0x1411e0402: sub r8d, esi
    *(bytes<0>*)<sym> = t715;

    // 0x1411e0412: add r8d, 0xbd56
    *(bytes<0>*)<sym> = t716;

    // 0x1411e0448: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11217;

    // 0x1411e04a0: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t717;
    *(uint8_t*)0x7fff001fedce = t718;
    *(uint8_t*)0x7fff001fedcd = t719;
    *(uint8_t*)0x7fff001fedcc = t720;
    *(uint8_t*)0x7fff001fedcb = t721;
    *(uint8_t*)0x7fff001fedca = t722;
    *(uint8_t*)0x7fff001fedc9 = t723;
    *(uint64_t*)0x7fff001fedc8 = v11372;

    // 0x1411e04c5: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v11211;

    // 0x1411e04d2: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t724;
    *(uint8_t*)0x7fff001fedae = t725;
    *(uint8_t*)0x7fff001fedad = t726;
    *(uint8_t*)0x7fff001fedac = t727;
    *(uint8_t*)0x7fff001fedab = t728;
    *(uint8_t*)0x7fff001fedaa = t729;
    *(uint8_t*)0x7fff001feda9 = t730;
    *(uint64_t*)0x7fff001feda8 = v11430;

    // 0x1411e04d9: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t731;
    *(uint8_t*)0x7fff001fee1e = t732;
    *(uint8_t*)0x7fff001fee1d = t733;
    *(uint8_t*)0x7fff001fee1c = t734;
    *(uint8_t*)0x7fff001fee1b = t735;
    *(uint8_t*)0x7fff001fee1a = t736;
    *(uint8_t*)0x7fff001fee19 = t737;
    *(uint64_t*)0x7fff001fee18 = v11320;

    // 0x1411e04eb: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = t738;
    *(uint8_t*)0x7fff001fedbe = t739;
    *(uint8_t*)0x7fff001fedbd = t740;
    *(uint8_t*)0x7fff001fedbc = t741;
    *(uint8_t*)0x7fff001fedbb = t742;
    *(uint8_t*)0x7fff001fedba = t743;
    *(uint8_t*)0x7fff001fedb9 = t744;
    *(uint64_t*)0x7fff001fedb8 = v11472;

    // 0x1411e04f5: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11493;

    // 0x1411e0515: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x2d;
    *(uint8_t*)0x7fff001fedc1 = 0xc5;
    *(uint64_t*)0x7fff001fedc0 = v11525;

    // 0x1411e0527: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10746;

    // 0x1411e0531: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t745;
    *(uint8_t*)0x7fff001fedb6 = t746;
    *(uint8_t*)0x7fff001fedb5 = t747;
    *(uint8_t*)0x7fff001fedb4 = t748;
    *(uint8_t*)0x7fff001fedb3 = t749;
    *(uint8_t*)0x7fff001fedb2 = t750;
    *(uint8_t*)0x7fff001fedb1 = t751;
    *(uint64_t*)0x7fff001fedb0 = v11571;

    // 0x1411e05e5: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11783;

    // 0x1411e05f4: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11809;

    // 0x1411e05fb: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v11828;

    // 0x1411e061a: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v11849;

    // 0x1411e0673: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411e067c: test dword ptr [rbp - 0xac], 0x3f8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411e06a4: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411e06bb: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411e07ba: mov r9d, edx
    *(bytes<0>*)<sym> = t752;

    // 0x1411e07ea: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t753;
    *(uint8_t*)0x7fff001fee46 = t754;
    *(uint8_t*)0x7fff001fee45 = t755;
    *(uint8_t*)0x7fff001fee44 = t756;
    *(uint8_t*)0x7fff001fee43 = t757;
    *(uint8_t*)0x7fff001fee42 = t758;
    *(uint8_t*)0x7fff001fee41 = t759;
    *(uint64_t*)0x7fff001fee40 = v12438;

    // 0x1411e07f2: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t760;
    *(uint8_t*)0x7fff001fee4e = t761;
    *(uint8_t*)0x7fff001fee4d = t762;
    *(uint8_t*)0x7fff001fee4c = t763;
    *(uint8_t*)0x7fff001fee4b = t764;
    *(uint8_t*)0x7fff001fee4a = t765;
    *(uint8_t*)0x7fff001fee49 = t766;
    *(uint64_t*)0x7fff001fee48 = v12451;

    // 0x1411e07fb: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t767;
    *(uint8_t*)0x7fff001fee76 = t768;
    *(uint8_t*)0x7fff001fee75 = t769;
    *(uint8_t*)0x7fff001fee74 = t770;
    *(uint8_t*)0x7fff001fee73 = t771;
    *(uint8_t*)0x7fff001fee72 = t772;
    *(uint8_t*)0x7fff001fee71 = t773;
    *(uint64_t*)0x7fff001fee70 = v12464;

    // 0x1411e0804: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x2d;
    *(uint8_t*)0x7fff001fee89 = 0xc5;
    *(uint64_t*)0x7fff001fee88 = v12477;

    // 0x1411e080d: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t774;
    *(uint8_t*)0x7fff001fee96 = t775;
    *(uint8_t*)0x7fff001fee95 = t776;
    *(uint8_t*)0x7fff001fee94 = t777;
    *(uint8_t*)0x7fff001fee93 = t778;
    *(uint8_t*)0x7fff001fee92 = t779;
    *(uint8_t*)0x7fff001fee91 = t780;
    *(uint64_t*)0x7fff001fee90 = v12490;

    // 0x1411e0812: mov qword ptr [r12 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t781;
    *(uint8_t*)0x7fff001feece = t782;
    *(uint8_t*)0x7fff001feecd = t783;
    *(uint8_t*)0x7fff001feecc = t784;
    *(uint8_t*)0x7fff001feecb = t785;
    *(uint8_t*)0x7fff001feeca = t786;
    *(uint8_t*)0x7fff001feec9 = t787;
    *(uint64_t*)0x7fff001feec8 = v11730;

    // 0x1411e0821: mov qword ptr [r12 + 0xe0], rsi
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v12514;

    // 0x1411e082d: mov qword ptr [r12 + 0xd8], rsi
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v12527;

    // 0x1411e0835: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t788;
    *(uint8_t*)0x7fff001fef36 = t789;
    *(uint8_t*)0x7fff001fef35 = t790;
    *(uint8_t*)0x7fff001fef34 = t791;
    *(uint8_t*)0x7fff001fef33 = t792;
    *(uint8_t*)0x7fff001fef32 = t793;
    *(uint8_t*)0x7fff001fef31 = t794;
    *(uint64_t*)0x7fff001fef30 = v12316;

    // 0x1411e083d: mov qword ptr [r12 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t795;
    *(uint8_t*)0x7fff001fef3e = t796;
    *(uint8_t*)0x7fff001fef3d = t797;
    *(uint8_t*)0x7fff001fef3c = t798;
    *(uint8_t*)0x7fff001fef3b = t799;
    *(uint8_t*)0x7fff001fef3a = t800;
    *(uint8_t*)0x7fff001fef39 = t801;
    *(uint64_t*)0x7fff001fef38 = v12377;

    // 0x1411e0845: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t802;
    *(uint8_t*)0x7fff001fef46 = t803;
    *(uint8_t*)0x7fff001fef45 = t804;
    *(uint8_t*)0x7fff001fef44 = t805;
    *(uint8_t*)0x7fff001fef43 = t806;
    *(uint8_t*)0x7fff001fef42 = t807;
    *(uint8_t*)0x7fff001fef41 = t808;
    *(uint64_t*)0x7fff001fef40 = v12336;

    // 0x1411e0860: movzx eax, al
    *(bytes<0>*)<sym> = t809;
    *(bytes<0>*)<sym> = t810;

    // 0x1411e08b4: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t811;
    *(uint8_t*)0x7fff001fef66 = t812;
    *(uint8_t*)0x7fff001fef65 = t813;
    *(uint8_t*)0x7fff001fef64 = t814;
    *(uint8_t*)0x7fff001fef63 = t815;
    *(uint8_t*)0x7fff001fef62 = t816;
    *(uint8_t*)0x7fff001fef61 = t817;
    *(uint64_t*)0x7fff001fef60 = v12679;

    // 0x1411e090d: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t818;
    *(uint8_t*)0x7fff001fef9e = t819;
    *(uint8_t*)0x7fff001fef9d = t820;
    *(uint8_t*)0x7fff001fef9c = t821;
    *(uint8_t*)0x7fff001fef9b = t822;
    *(uint8_t*)0x7fff001fef9a = t823;
    *(uint8_t*)0x7fff001fef99 = t824;
    *(uint64_t*)0x7fff001fef98 = v12771;

    // 0x1411e0960: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v12854;

    // 0x1411e0968: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v12846;

    // 0x1411e0a21: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t825;
    *(uint8_t*)0x7fff001fefb6 = t826;
    *(uint8_t*)0x7fff001fefb5 = t827;
    *(uint8_t*)0x7fff001fefb4 = t828;
    *(uint8_t*)0x7fff001fefb3 = t829;
    *(uint8_t*)0x7fff001fefb2 = t830;
    *(uint8_t*)0x7fff001fefb1 = t831;
    *(uint64_t*)0x7fff001fefb0 = v13071;

    // 0x1411e0a61: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x6f;
    *(uint8_t*)0x7fff001fefde = 0xa5;
    *(uint8_t*)0x7fff001fefdd = 0xeb;
    *(uint8_t*)0x7fff001fefdc = 0x72;
    *(uint8_t*)0x7fff001fefdb = 0x91;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0xb5;
    *(uint64_t*)0x7fff001fefd8 = v13135;

    // 0x1411e0a97: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v13190;

    // 0x1403e2e95: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x2e;
    *(uint64_t*)0x7fff001fee38 = 0x1403e2e9a;

    // 0x1403e2ea2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x2e;
    *(uint64_t*)0x7fff001feff8 = 0x1403e2ea6;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t832;
    *(uint8_t*)0x7fff001feff6 = t833;
    *(uint8_t*)0x7fff001feff5 = t834;
    *(uint8_t*)0x7fff001feff4 = t835;
    *(uint8_t*)0x7fff001feff3 = t836;
    *(uint8_t*)0x7fff001feff2 = t837;
    *(uint8_t*)0x7fff001feff1 = t838;
    *(uint64_t*)0x7fff001feff0 = v13465;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t839;
    *(uint8_t*)0x7fff001fefee = t840;
    *(uint8_t*)0x7fff001fefed = t841;
    *(uint8_t*)0x7fff001fefec = t842;
    *(uint8_t*)0x7fff001fefeb = t843;
    *(uint8_t*)0x7fff001fefea = t844;
    *(uint8_t*)0x7fff001fefe9 = t845;
    *(uint64_t*)0x7fff001fefe8 = v13497;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t846;
    *(uint8_t*)0x7fff001fefe6 = t847;
    *(uint8_t*)0x7fff001fefe5 = t848;
    *(uint8_t*)0x7fff001fefe4 = t849;
    *(uint8_t*)0x7fff001fefe3 = t850;
    *(uint8_t*)0x7fff001fefe2 = t851;
    *(uint8_t*)0x7fff001fefe1 = t852;
    *(uint64_t*)0x7fff001fefe0 = v13495;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;
```
