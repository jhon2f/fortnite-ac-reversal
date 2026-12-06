# Devirtualized pseudocode — chain driver_1403c62af

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c62af` |
| seed | `0xb5329d04469541be` |
| insns_emulated | `4000` |
| expected_insns | `2051` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60cdfa8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3127 |
| raw mem_writes | 3447 |
| stmts after lifting | 5512 |
| constant-only writes before fold | 3246 |
| constant-only writes after fold  | 3246 |
| byte-stores coalesced | 231 |
| stmts killed by DCE | 2539 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.07 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60cdfaa
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3016)
    t2 = (v4018 - v3827)
    t3 = (v4039 - v4016)
    t4 = (v4194 + v4022)
    t5 = (v4053 + v4049)
    t6 = (v4247 + v4202)
    t7 = (v4586 + v4022)
    t8 = (v4632 - v4625)
    t9 = (v4682 + v4634)
   t10 = (v4625 + v4590)
   t11 = (v4950 + v4942)
   t12 = (v4952 + v4960)
   t13 = (v5418 ^ v5414)
   t14 = (v5420 * v5414)
   t15 = (v5431 >> 0x3c)
   t16 = (v5440 >> 0x20)
   t17 = (v5442 >> (zext<64>(extract<7:0>(v5433)) & 0x3f))
   t18 = (v5449 ^ v5427)
   t19 = (v5468 * v5414)
   t20 = (v5481 ^ v5479)
   t21 = (v5485 * v5479)
   t22 = (v5496 >> 0x3c)
   t23 = (v5505 >> 0x20)
   t24 = (v5507 >> (zext<64>(extract<7:0>(v5498)) & 0x3f))
   t25 = (v5514 ^ v5492)
   t26 = (v5521 * v5479)
   t27 = (v5528 ^ v5475)
   t28 = (v5416 ^ v5539)
   t29 = (v5541 * v5539)
   t30 = (v5552 >> 0x3c)
   t31 = (v5561 >> 0x20)
   t32 = (v5563 >> (zext<64>(extract<7:0>(v5554)) & 0x3f))
   t33 = (v5577 ^ v5532)
   t34 = (v5570 ^ v5548)
   t35 = (v5586 * v5539)
   t36 = (v5593 ^ v5475)
   t37 = (v5606 ^ v5604)
   t38 = (v5608 * v5604)
   t39 = (v5619 >> 0x3c)
   t40 = (v5628 >> 0x20)
   t41 = (v5630 >> (zext<64>(extract<7:0>(v5621)) & 0x3f))
   t42 = (v5644 ^ v5597)
   t43 = (v5646 | v5579)
   t44 = (v5637 ^ v5615)
   t45 = (v5660 * v5604)
   t46 = (v5667 ^ v5475)
   t47 = (v5678 ^ v5671)
   t48 = (v5680 | v5653)
   t49 = concat(extract<63:8>(v5693), ((v5698 == 1) ? 0x1 : 0x0))
   t50 = (v5900 + v4022)
   t51 = (v5916 + v4202)
   t52 = concat(extract<63:8>(v5693), (((v5698 == 1) ? 0x1 : 0x0) - extract<7:0>(v5930)))
   t53 = concat(extract<63:16>(v5693), 0x0)
   t54 = concat(extract<63:8>(v5942), extract<7:0>(v5930))
   t55 = (v6358 + v6326)
   t56 = (v6503 - v6501)
   t57 = (v6505 + v6345)
   t58 = (v6523 + v6521)
   t59 = (v6525 + v6533)
   t60 = (v6587 - v6597)
   t61 = (v6609 + v6601)
   t62 = (v6611 + v6621)
   t63 = (v6597 + v6501)
   t64 = (v8871 - v8067)
   t65 = (v8067 + v8906)
   t66 = (v8912 - v8910)
   t67 = (v8906 + v8922)
   t68 = (v8873 - v8926)
   t69 = (v8922 + v8910)
   t70 = (v9267 + v8942)
   t71 = (v9302 - v9275)
   t72 = (v9309 + v9293)
   t73 = (v9325 * v2805)
   t74 = (v9327 - v9275)
   t75 = zext<?>(v9386)
   t76 = zext<?>(v9389)
   t77 = zext<?>(v9397)
   t78 = zext<?>(v9406)
   t79 = zext<?>(v9411)
   t80 = zext<?>(v9419)
   t81 = zext<?>(v9428)
   t82 = zext<?>(v9431)
   t83 = zext<?>(v9440)
   t84 = (v9448 >> 0x1d)
   t85 = (v9457 >> 0x1c)
   t86 = zext<?>(v9466)
   t87 = concat(0x0, ((v9483 == 1) ? 0x1 : 0x0))
   t88 = concat(0x0, (((~(v9500) & ~(v9504)) == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v9508)
   t90 = zext<?>(v9519)
   t91 = zext<?>(v9524)
   t92 = zext<?>(v9533)
   t93 = (v9534 << 0x1d)
   t94 = (v9441 | v9544)
   t95 = zext<?>(v9560)
   t96 = zext<?>(v9568)
   t97 = (v9578 >> 0x3a)
   t98 = (v9587 >> 0x39)
   t99 = concat(extract<63:8>(v9589), (extract<7:0>(v9589) & 0x34))
  t100 = concat(0x9e81f, ((v9605 == 1) ? 0x1 : 0x0))
  t101 = concat(extract<63:8>(v9509), ((v9618 == 1) ? 0x1 : 0x0))
  t102 = concat(0x0, (((v9483 == 1) ? 0x1 : 0x0) & ((v9618 == 1) ? 0x1 : 0x0)))
  t103 = concat(0x0, ((((v9483 == 1) ? 0x1 : 0x0) & ((v9618 == 1) ? 0x1 : 0x0)) | ((v9605 == 1) ? 0x1 : 0x0)))
  t104 = concat(extract<63:8>(v9569), (((~(v9638) & ~(v9642)) == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v9657)
  t106 = zext<?>(v9665)
  t107 = concat(extract<63:8>(v9666), ((v9679 == 1) ? 0x1 : 0x0))
  t108 = concat(0x0, ((((~(v9500) & ~(v9504)) == 1) ? 0x1 : 0x0) & ((v9679 == 1) ? 0x1 : 0x0)))
  t109 = concat(0x0, (((((~(v9500) & ~(v9504)) == 1) ? 0x1 : 0x0) & ((v9679 == 1) ? 0x1 : 0x0)) | (((~(v9638) & ~(v9642)) == 1) ? 0x1 : 0x0)))
  t110 = concat(0x0, ((((((~(v9500) & ~(v9504)) == 1) ? 0x1 : 0x0) & ((v9679 == 1) ? 0x1 : 0x0)) | (((~(v9638) & ~(v9642)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v9589) & 0x34)))
  t111 = concat(0x0, (((((v9483 == 1) ? 0x1 : 0x0) & ((v9618 == 1) ? 0x1 : 0x0)) | ((v9605 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9580)))
  t112 = concat(0x0, ((((((v9483 == 1) ? 0x1 : 0x0) & ((v9618 == 1) ? 0x1 : 0x0)) | ((v9605 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9580)) - ((((((~(v9500) & ~(v9504)) == 1) ? 0x1 : 0x0) & ((v9679 == 1) ? 0x1 : 0x0)) | (((~(v9638) & ~(v9642)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v9589) & 0x34))))
  t113 = concat(0x0, (((((((v9483 == 1) ? 0x1 : 0x0) & ((v9618 == 1) ? 0x1 : 0x0)) | ((v9605 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9580)) - ((((((~(v9500) & ~(v9504)) == 1) ? 0x1 : 0x0) & ((v9679 == 1) ? 0x1 : 0x0)) | (((~(v9638) & ~(v9642)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v9589) & 0x34))) + 0x3a))
  t114 = zext<?>(v9729)
  t115 = (v9730 << 0x3a)
  t116 = (v9551 & v9300)
  t117 = (v9739 | v9732)
  t118 = (v9782 - v9746)
  t119 = (v9746 + v9792)
  t120 = -(v9798)
  t121 = (v10040 - v9792)
  t122 = (v10230 * v10226)
  t123 = (v10236 * v10226)
  t124 = (v10232 + v9384)
  t125 = (v10250 * v9384)
  t126 = (v10252 + v10238)
  t127 = (v10284 - v9384)
  t128 = (v10286 - v10305)
  t129 = (v10268 + v10305)
  t130 = (v10276 - v10305)
  t131 = (v10401 * v10403)
  t132 = (v10460 * v10458)
  t133 = (v10462 + v10405)
  t134 = (v10454 * v10399)
  t135 = (v10478 * v10403)
  t136 = (v10480 + v10474)
  t137 = (v10524 * v10458)
  t138 = (v10526 + v10474)
  t139 = concat(extract<63:8>(v10403), 0x0)
  t140 = concat(extract<63:8>(v10403), 0x1)
  t141 = (v11015 * v11017)
  t142 = (v11031 * v11029)
  t143 = (v11033 + v11019)
  t144 = (v11171 * v11017)
  t145 = (v11165 + v11173)
  t146 = (v11025 * v11013)
  t147 = (v11189 + v11177)
  t148 = (v11199 * v11169)
  t149 = (v11191 + v11185)
  t150 = (v11201 + v11185)
  t151 = (v11037 + v11221)
  t152 = (v11213 - v11221)
  t153 = (v12383 & 0xffffffffffffff00)
  t154 = (v12392 - v12423)
  t155 = (v12425 + v12433)
  t156 = (v11320 - v12423)
  t157 = (v12511 ^ v12538)
  t158 = (v12547 - v12540)
  t159 = (v12540 + v12559)
  t160 = (v12573 - v12565)
  t161 = (v12530 + v12575)
  t162 = (v12559 + v12593)
  t163 = (v12563 - v12597)
  t164 = (v12656 - v12565)
  t165 = (v12666 + v12641)
  t166 = (v12674 - v12605)
  t167 = (v12688 - v12684)
  t168 = (v12704 + v12696)
  t169 = (v12846 * v12826)
  t170 = (v12565 + v12893)
  t171 = (v12895 + v12684)
  t172 = (v12911 - v12684)
  t173 = (v13360 ^ v13358)
  t174 = (v13362 * v13358)
  t175 = (v13373 >> 0x3c)
  t176 = (v13382 >> 0x20)
  t177 = (v13384 >> (zext<64>(extract<7:0>(v13375)) & 0x3f))
  t178 = (v13391 ^ v13369)
  t179 = (v13406 * v13358)
  t180 = (v13419 ^ v13417)
  t181 = (v13421 * v13417)
  t182 = (v13432 >> 0x3c)
  t183 = (v13441 >> 0x20)
  t184 = (v13443 >> (zext<64>(extract<7:0>(v13434)) & 0x3f))
  t185 = (v13450 ^ v13428)
  t186 = (v13457 * v13417)
  t187 = (v13464 ^ v13413)
  t188 = (v13475 + v13468)
  t189 = (v13487 ^ v13485)
  t190 = (v13489 * v13485)
  t191 = (v13500 >> 0x3c)
  t192 = (v13509 >> 0x20)
  t193 = (v13511 >> (zext<64>(extract<7:0>(v13502)) & 0x3f))
  t194 = (v13518 ^ v13496)
  t195 = (v13525 * v13485)
  t196 = (v13532 ^ v13413)
  t197 = (v13545 ^ v13543)
  t198 = (v13547 * v13543)
  t199 = (v13558 >> 0x3c)
  t200 = (v13567 >> 0x20)
  t201 = (v13569 >> (zext<64>(extract<7:0>(v13560)) & 0x3f))
  t202 = (v13583 ^ v13536)
  t203 = (v13576 ^ v13554)
  t204 = (v13592 * v13543)
  t205 = (v13599 ^ v13413)
  t206 = (v13610 ^ v13603)
  t207 = (v13612 | v13585)
  t208 = concat(0x0, ((v13648 == 1) ? 0x1 : 0x0))
  t209 = (v13224 ^ v13652)
  t210 = (v13654 * v13652)
  t211 = (v13665 >> 0x3c)
  t212 = (v13674 >> 0x20)
  t213 = (v13676 >> (zext<64>(extract<7:0>(v13667)) & 0x3f))
  t214 = (v13683 ^ v13661)
  t215 = (v13690 * v13652)
  t216 = (v13697 ^ v13413)
  t217 = concat(0x0, ((v13716 == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v13746)
  t219 = (v13747 * v13477)
  t220 = (v13769 + v13754)
  t221 = (v13965 & v13963)
  t222 = (0x58 + v13848)
  t223 = (v13974 & v13963)
  t224 = (v13983 >> 0x24)
  t225 = zext<?>(v14013)
  t226 = zext<?>(v14016)
  t227 = (v14017 << 0x24)
  t228 = (v13976 - v13303)
  t229 = (v14032 + v14025)
  t230 = (0x48 + v13985)
  t231 = (v14115 & v13963)
  t232 = zext<?>(v14134)
  t233 = zext<?>(v14137)
  t234 = (v14138 << 0x24)
  t235 = (v14146 | v14117)
  t236 = (v14421 - v14193)
  t237 = (v14193 - v14641)
  t238 = (v14643 - v14111)
  t239 = (0x38 + v15250)
  t240 = (v15252 & v15254)
  t241 = zext<?>(v15271)
  t242 = zext<?>(v15274)
  t243 = (v15275 << 0x24)
  t244 = (v15283 | v15256)
  t245 = (v15299 - v15290)
  t246 = (v15290 - v15143)
  t247 = (v15325 - v15246)
  t248 = (0x40 + v15250)
  t249 = (v15362 & v15254)
  t250 = zext<?>(v15379)
  t251 = (v15380 << 0x24)
  t252 = (v15388 | v15364)
  t253 = (v15402 - v15395)
  t254 = (v15395 - v15309)
  t255 = -(v16934)
  t256 = (v16955 - v16932)
  t257 = (v16957 + 0x8b061)
  t258 = (v16936 - v16975)
  t259 = (v16987 + v16979)
  t260 = (v17318 - v16965)
  t261 = (v17344 - v16975)
  t262 = (v17362 + v17354)
  t263 = (v17376 ^ v17372)
  t264 = (v17378 * v17372)
  t265 = (v17389 >> 0x3c)
  t266 = (v17398 >> 0x20)
  t267 = (v17400 >> (zext<64>(extract<7:0>(v17391)) & 0x3f))
  t268 = (v17416 ^ v17414)
  t269 = (v17418 * v17414)
  t270 = (v17429 >> 0x3c)
  t271 = (v17438 >> 0x20)
  t272 = (v17440 >> (zext<64>(extract<7:0>(v17431)) & 0x3f))
  t273 = (v17407 ^ v17385)
  t274 = (v17454 * v17372)
  t275 = (v17447 ^ v17425)
  t276 = (v17465 * v17414)
  t277 = (v17472 ^ v17461)
  t278 = (v17483 ^ v17476)
  t279 = (v17494 ^ v17492)
  t280 = (v17496 * v17492)
  t281 = (v17507 >> 0x3c)
  t282 = (v17516 >> 0x20)
  t283 = (v17518 >> (zext<64>(extract<7:0>(v17509)) & 0x3f))
  t284 = (v17525 ^ v17503)
  t285 = (v17532 * v17492)
  t286 = (v17539 ^ v17461)
  t287 = (v17550 ^ v17543)
  t288 = (v17561 ^ v17559)
  t289 = (v17563 * v17559)
  t290 = (v17574 >> 0x3c)
  t291 = (v17583 >> 0x20)
  t292 = (v17585 >> (zext<64>(extract<7:0>(v17576)) & 0x3f))
  t293 = (v17552 | v17485)
  t294 = (v17592 ^ v17570)
  t295 = (v17606 * v17559)
  t296 = (v17613 ^ v17461)
  t297 = (v17624 ^ v17617)
  t298 = (v17626 | v17599)
  t299 = concat(0x0, ((v17655 == 0) ? 0x1 : 0x0))
  t300 = zext<?>(v17680)
  t301 = (v17722 + v17714)
  t302 = (v17724 * v17681)
  t303 = (v17714 - v17732)
  t304 = (v17744 + v17736)
  t305 = (v17770 + v17762)
  t306 = (v16975 + v13771)
  t307 = (v17796 + v17732)
  t308 = (v17820 + v17812)
  t309 = (v17857 * v17859)
  t310 = (v17867 * v17865)
  t311 = (v17873 * v17859)
  t312 = (v17861 + v17922)
  t313 = (v17880 - v17922)
  t314 = (v17942 - v17922)
  t315 = (v17994 * v17688)
  t316 = (v17986 + v18010)
  t317 = (v18002 - v18010)
  t318 = (v18062 * v18064)
  t319 = (v18072 * v18070)
  t320 = (v18078 * v18064)
  t321 = (v18074 + v13902)
  t322 = (v18066 + v18097)
  t323 = (v18085 - v18097)
  t324 = (v18111 * v18139)
  t325 = (v18159 + v18103)
  t326 = (v18188 * v17688)
  t327 = (v18219 - v18196)
  t328 = (v18186 + v18252)
  t329 = -(v18252)
  t330 = (v18315 | v18146)
  t331 = (v18340 * v18333)
  t332 = (v18346 + v18342)
  t333 = (v18348 * v13848)
  t334 = -(v17374)
  t335 = (v18462 * v18200)
  t336 = (v18474 - v18470)
  t337 = (v18460 + v18494)
  t338 = -(v18494)
  t339 = (v18530 | v18101)
  t340 = (v18539 * v18532)
  t341 = (v18545 + v18541)
  t342 = (v18547 * v13305)
  t343 = (v18889 * v18898)
  t344 = (v19013 * v19015)
  t345 = (v19015 - v19021)
  t346 = (v19023 * v19031)
  t347 = (v19044 * v19046)
  t348 = (v19048 * v19037)
  t349 = (v19052 + v19046)
  t350 = (v19017 - v19021)
  t351 = (v19064 - v19033)
  t352 = (v19084 + v19021)
  t353 = (v19398 * v19394)
  t354 = (v19400 - v19416)
  t355 = (v19420 + v19371)
  t356 = (v19436 * v19444)
  t357 = (v19458 - v19450)
  t358 = -(v19446)
  t359 = (v19539 * v19396)
  t360 = (v19545 * v19396)
  t361 = (v19541 + v19416)
  t362 = (v19552 - v19416)
  t363 = (v19586 * v19444)
  t364 = (v19578 + v19602)
  t365 = (v19594 - v19602)
  t366 = (v19645 - v13754)
  t367 = (v19671 + v19663)
  t368 = (v19705 + v19697)
  t369 = (v19729 + v19727)
  t370 = (v19763 + v19755)
  t371 = (v19856 * v19444)
  t372 = (v19846 - v19864)
  t373 = (v19876 + v19868)
  t374 = (v19900 + v19898)
  t375 = (v19930 + v19864)
  t376 = (v19954 + v17838)
  t377 = (v19970 + v19962)
  t378 = (v20134 * v20132)
  t379 = (v20140 >> 0x20)
  t380 = (v20149 >> 0x3c)
  t381 = (v20142 >> (zext<64>(extract<7:0>(v20151)) & 0x3f))
  t382 = (v20158 ^ v20136)
  t383 = (v20165 * v20132)
  t384 = (v20172 ^ v20130)
  t385 = (v20183 * v20176)
  t386 = (v20189 ^ v20130)
  t387 = (v20191 ^ v20185)
  t388 = (v20205 * v20176)
  t389 = (v20211 ^ v20207)
  t390 = (v20220 * v20176)
  t391 = (v20226 - v20222)
  t392 = extract<63:56>(v2048)
  t393 = extract<55:48>(v2048)
  t394 = extract<47:40>(v2048)
  t395 = extract<39:32>(v2048)
  t396 = extract<31:24>(v2048)
  t397 = extract<23:16>(v2048)
  t398 = extract<15:8>(v2048)
  t399 = extract<63:56>(v2050)
  t400 = extract<55:48>(v2050)
  t401 = extract<47:40>(v2050)
  t402 = extract<39:32>(v2050)
  t403 = extract<31:24>(v2050)
  t404 = extract<23:16>(v2050)
  t405 = extract<15:8>(v2050)
  t406 = extract<63:56>(v2054)
  t407 = extract<55:48>(v2054)
  t408 = extract<47:40>(v2054)
  t409 = extract<39:32>(v2054)
  t410 = extract<31:24>(v2054)
  t411 = extract<23:16>(v2054)
  t412 = extract<15:8>(v2054)
  t413 = extract<63:56>(v2058)
  t414 = extract<55:48>(v2058)
  t415 = extract<47:40>(v2058)
  t416 = extract<39:32>(v2058)
  t417 = extract<31:24>(v2058)
  t418 = extract<23:16>(v2058)
  t419 = extract<15:8>(v2058)
  t420 = extract<63:56>(v2056)
  t421 = extract<55:48>(v2056)
  t422 = extract<47:40>(v2056)
  t423 = extract<39:32>(v2056)
  t424 = extract<31:24>(v2056)
  t425 = extract<23:16>(v2056)
  t426 = extract<15:8>(v2056)
  t427 = extract<63:56>(v2051)
  t428 = extract<55:48>(v2051)
  t429 = extract<47:40>(v2051)
  t430 = extract<39:32>(v2051)
  t431 = extract<31:24>(v2051)
  t432 = extract<23:16>(v2051)
  t433 = extract<15:8>(v2051)
  t434 = extract<63:56>(v2053)
  t435 = extract<55:48>(v2053)
  t436 = extract<47:40>(v2053)
  t437 = extract<39:32>(v2053)
  t438 = extract<31:24>(v2053)
  t439 = extract<23:16>(v2053)
  t440 = extract<15:8>(v2053)
  t441 = extract<63:56>(v2055)
  t442 = extract<55:48>(v2055)
  t443 = extract<47:40>(v2055)
  t444 = extract<39:32>(v2055)
  t445 = extract<31:24>(v2055)
  t446 = extract<23:16>(v2055)
  t447 = extract<15:8>(v2055)
  t448 = extract<63:56>(v2057)
  t449 = extract<55:48>(v2057)
  t450 = extract<47:40>(v2057)
  t451 = extract<39:32>(v2057)
  t452 = extract<31:24>(v2057)
  t453 = extract<23:16>(v2057)
  t454 = extract<15:8>(v2057)
  t455 = extract<63:56>(v2403)
  t456 = extract<55:48>(v2403)
  t457 = extract<47:40>(v2403)
  t458 = extract<39:32>(v2403)
  t459 = extract<31:24>(v2403)
  t460 = extract<23:16>(v2403)
  t461 = extract<15:8>(v2403)
  t462 = extract<63:56>(v2059)
  t463 = extract<55:48>(v2059)
  t464 = extract<47:40>(v2059)
  t465 = extract<39:32>(v2059)
  t466 = extract<31:24>(v2059)
  t467 = extract<23:16>(v2059)
  t468 = extract<15:8>(v2059)
  t469 = extract<63:56>(v2049)
  t470 = extract<55:48>(v2049)
  t471 = extract<47:40>(v2049)
  t472 = extract<39:32>(v2049)
  t473 = extract<31:24>(v2049)
  t474 = extract<23:16>(v2049)
  t475 = extract<15:8>(v2049)
  t476 = extract<63:56>(v2805)
  t477 = extract<55:48>(v2805)
  t478 = extract<47:40>(v2805)
  t479 = extract<39:32>(v2805)
  t480 = extract<31:24>(v2805)
  t481 = extract<23:16>(v2805)
  t482 = extract<15:8>(v2805)
  t483 = extract<63:56>(v2818)
  t484 = extract<55:48>(v2818)
  t485 = extract<47:40>(v2818)
  t486 = extract<39:32>(v2818)
  t487 = extract<31:24>(v2818)
  t488 = extract<23:16>(v2818)
  t489 = extract<15:8>(v2818)
  t490 = extract<63:56>(v2844)
  t491 = extract<55:48>(v2844)
  t492 = extract<47:40>(v2844)
  t493 = extract<39:32>(v2844)
  t494 = extract<31:24>(v2844)
  t495 = extract<23:16>(v2844)
  t496 = extract<15:8>(v2844)
  t497 = extract<63:56>(v2964)
  t498 = extract<55:48>(v2964)
  t499 = extract<47:40>(v2964)
  t500 = extract<39:32>(v2964)
  t501 = extract<31:24>(v2964)
  t502 = extract<23:16>(v2964)
  t503 = extract<15:8>(v2964)
  t504 = extract<63:56>(v2990)
  t505 = extract<55:48>(v2990)
  t506 = extract<47:40>(v2990)
  t507 = extract<39:32>(v2990)
  t508 = extract<31:24>(v2990)
  t509 = extract<23:16>(v2990)
  t510 = extract<15:8>(v2990)
  t511 = extract<63:56>(v3003)
  t512 = extract<55:48>(v3003)
  t513 = extract<47:40>(v3003)
  t514 = extract<39:32>(v3003)
  t515 = extract<31:24>(v3003)
  t516 = extract<23:16>(v3003)
  t517 = extract<15:8>(v3003)
  t518 = zext<?>(v2531)
  t519 = extract<63:56>(v3017)
  t520 = extract<55:48>(v3017)
  t521 = extract<47:40>(v3017)
  t522 = extract<39:32>(v3017)
  t523 = extract<31:24>(v3016)
  t524 = extract<23:16>(v3016)
  t525 = extract<15:8>(v3016)
  t526 = extract<63:56>(v3030)
  t527 = extract<55:48>(v3030)
  t528 = extract<47:40>(v3030)
  t529 = extract<39:32>(v3030)
  t530 = extract<31:24>(v3030)
  t531 = extract<23:16>(v3030)
  t532 = extract<15:8>(v3030)
  t533 = extract<63:56>(v3043)
  t534 = extract<55:48>(v3043)
  t535 = extract<47:40>(v3043)
  t536 = extract<39:32>(v3043)
  t537 = extract<31:24>(v3043)
  t538 = extract<23:16>(v3043)
  t539 = extract<15:8>(v3043)
  t540 = extract<63:56>(v3056)
  t541 = extract<55:48>(v3056)
  t542 = extract<47:40>(v3056)
  t543 = extract<39:32>(v3056)
  t544 = extract<31:24>(v3056)
  t545 = extract<23:16>(v3056)
  t546 = extract<15:8>(v3056)
  t547 = extract<63:56>(v4202)
  t548 = extract<55:48>(v4202)
  t549 = extract<47:40>(v4202)
  t550 = extract<39:32>(v4202)
  t551 = extract<31:24>(v4202)
  t552 = extract<23:16>(v4202)
  t553 = extract<15:8>(v4202)
  t554 = extract<63:56>(v4228)
  t555 = extract<55:48>(v4228)
  t556 = extract<47:40>(v4228)
  t557 = extract<39:32>(v4228)
  t558 = extract<31:24>(v4228)
  t559 = extract<23:16>(v4228)
  t560 = extract<15:8>(v4228)
  t561 = extract<63:56>(v4049)
  t562 = extract<55:48>(v4049)
  t563 = extract<47:40>(v4049)
  t564 = extract<39:32>(v4049)
  t565 = extract<31:24>(v4049)
  t566 = extract<23:16>(v4049)
  t567 = extract<15:8>(v4049)
  t568 = extract<63:56>(v4022)
  t569 = extract<55:48>(v4022)
  t570 = extract<47:40>(v4022)
  t571 = extract<39:32>(v4022)
  t572 = extract<31:24>(v4022)
  t573 = extract<23:16>(v4022)
  t574 = extract<15:8>(v4022)
  t575 = extract<7:0>(v5930)
  t576 = extract<63:56>(v9363)
  t577 = extract<55:48>(v9363)
  t578 = extract<47:40>(v9363)
  t579 = extract<39:32>(v9363)
  t580 = extract<31:24>(v9363)
  t581 = extract<23:16>(v9363)
  t582 = extract<15:8>(v9363)
  t583 = extract<31:0>(v9384)
  t584 = (v9386 & 0xc1b624f)
  t585 = (v9389 + v9389)
  t586 = extract<31:0>((v9384 + v9382))
  t587 = (v9406 & 0x1fffffff)
  t588 = -(v9397)
  t589 = extract<31:0>((v9384 + v9420))
  t590 = (v9428 + 0xc1b624f)
  t591 = (v9431 & 0x1fffffff)
  t592 = (extract<31:0>(v9459) & 0x13d03fd0)
  t593 = (v9411 - 0xc1b624f)
  t594 = (v9440 - v9411)
  t595 = (extract<31:0>(v9450) + extract<31:0>(v9489))
  t596 = extract<31:0>((v9509 + v9517))
  t597 = (v9519 - v9466)
  t598 = (v9524 - extract<31:0>(v9506))
  t599 = (v9519 & 0x1fffffff)
  t600 = (v9533 & 0x1fffffff)
  t601 = (v9560 - 0x9e81fe8)
  t602 = (v9508 & 0x1fffffff)
  t603 = (v9568 - v9560)
  t604 = (v9466 | extract<31:0>(v9506))
  t605 = -(v9657)
  t606 = (v9665 & 0x1fffffff)
  t607 = (((((((v9483 == 1) ? 0x1 : 0x0) & ((v9618 == 1) ? 0x1 : 0x0)) | ((v9605 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9580)) - ((((((~(v9500) & ~(v9504)) == 1) ? 0x1 : 0x0) & ((v9679 == 1) ? 0x1 : 0x0)) | (((~(v9638) & ~(v9642)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v9589) & 0x34))) + 0x3a)
  t608 = zext<?>(v9728)
  t609 = extract<63:56>(v10078)
  t610 = extract<55:48>(v10078)
  t611 = extract<47:40>(v10078)
  t612 = extract<39:32>(v10078)
  t613 = extract<31:24>(v10078)
  t614 = extract<23:16>(v10078)
  t615 = extract<15:8>(v10078)
  t616 = extract<63:56>(v10371)
  t617 = extract<55:48>(v10371)
  t618 = extract<47:40>(v10371)
  t619 = extract<39:32>(v10371)
  t620 = extract<31:24>(v10371)
  t621 = extract<23:16>(v10371)
  t622 = extract<15:8>(v10371)
  t623 = extract<63:56>(v10562)
  t624 = extract<55:48>(v10562)
  t625 = extract<47:40>(v10562)
  t626 = extract<39:32>(v10562)
  t627 = extract<31:24>(v10562)
  t628 = extract<23:16>(v10562)
  t629 = extract<15:8>(v10562)
  t630 = extract<63:56>(v11252)
  t631 = extract<55:48>(v11252)
  t632 = extract<47:40>(v11252)
  t633 = extract<39:32>(v11252)
  t634 = extract<31:24>(v11252)
  t635 = extract<23:16>(v11252)
  t636 = extract<15:8>(v11252)
  t637 = extract<63:56>(v11324)
  t638 = extract<55:48>(v11324)
  t639 = extract<47:40>(v11324)
  t640 = extract<39:32>(v11324)
  t641 = extract<31:24>(v11324)
  t642 = extract<23:16>(v11324)
  t643 = extract<15:8>(v11324)
  t644 = extract<63:56>(v11339)
  t645 = extract<55:48>(v11339)
  t646 = extract<47:40>(v11339)
  t647 = extract<39:32>(v11339)
  t648 = extract<31:24>(v11339)
  t649 = extract<23:16>(v11339)
  t650 = extract<15:8>(v11339)
  t651 = extract<63:56>(v12292)
  t652 = extract<55:48>(v12292)
  t653 = extract<47:40>(v12292)
  t654 = extract<39:32>(v12292)
  t655 = extract<31:24>(v12292)
  t656 = extract<23:16>(v12292)
  t657 = extract<15:8>(v12292)
  t658 = extract<63:56>(v12305)
  t659 = extract<55:48>(v12305)
  t660 = extract<47:40>(v12305)
  t661 = extract<39:32>(v12305)
  t662 = extract<31:24>(v12305)
  t663 = extract<23:16>(v12305)
  t664 = extract<15:8>(v12305)
  t665 = extract<63:56>(v12331)
  t666 = extract<55:48>(v12331)
  t667 = extract<47:40>(v12331)
  t668 = extract<39:32>(v12331)
  t669 = extract<31:24>(v12331)
  t670 = extract<23:16>(v12331)
  t671 = extract<15:8>(v12331)
  t672 = extract<63:56>(v12344)
  t673 = extract<55:48>(v12344)
  t674 = extract<47:40>(v12344)
  t675 = extract<39:32>(v12344)
  t676 = extract<31:24>(v12344)
  t677 = extract<23:16>(v12344)
  t678 = extract<15:8>(v12344)
  t679 = extract<63:56>(v12368)
  t680 = extract<55:48>(v12368)
  t681 = extract<47:40>(v12368)
  t682 = extract<39:32>(v12368)
  t683 = extract<31:24>(v12368)
  t684 = extract<23:16>(v12368)
  t685 = extract<15:8>(v12368)
  t686 = extract<63:56>(v12479)
  t687 = extract<55:48>(v12479)
  t688 = extract<47:40>(v12479)
  t689 = extract<39:32>(v12479)
  t690 = extract<31:24>(v12479)
  t691 = extract<23:16>(v12479)
  t692 = extract<15:8>(v12479)
  t693 = extract<63:56>(v12593)
  t694 = extract<55:48>(v12593)
  t695 = extract<47:40>(v12593)
  t696 = extract<39:32>(v12593)
  t697 = extract<31:24>(v12593)
  t698 = extract<23:16>(v12593)
  t699 = extract<15:8>(v12593)
  t700 = extract<63:56>(v12618)
  t701 = extract<55:48>(v12618)
  t702 = extract<47:40>(v12618)
  t703 = extract<39:32>(v12618)
  t704 = extract<31:24>(v12618)
  t705 = extract<23:16>(v12618)
  t706 = extract<15:8>(v12618)
  t707 = extract<63:56>(v12872)
  t708 = extract<55:48>(v12872)
  t709 = extract<47:40>(v12872)
  t710 = extract<39:32>(v12872)
  t711 = extract<31:24>(v12872)
  t712 = extract<23:16>(v12872)
  t713 = extract<15:8>(v12872)
  t714 = extract<63:56>(v12941)
  t715 = extract<55:48>(v12941)
  t716 = extract<47:40>(v12941)
  t717 = extract<39:32>(v12941)
  t718 = extract<31:24>(v12941)
  t719 = extract<23:16>(v12941)
  t720 = extract<15:8>(v12941)
  t721 = extract<63:56>(v13195)
  t722 = extract<55:48>(v13195)
  t723 = extract<47:40>(v13195)
  t724 = extract<39:32>(v13195)
  t725 = extract<31:24>(v13195)
  t726 = extract<23:16>(v13195)
  t727 = extract<15:8>(v13195)
  t728 = (v13701 - v13708)
  t729 = extract<63:56>(v13729)
  t730 = extract<55:48>(v13729)
  t731 = extract<47:40>(v13729)
  t732 = extract<39:32>(v13729)
  t733 = extract<31:24>(v13729)
  t734 = extract<23:16>(v13729)
  t735 = extract<15:8>(v13729)
  t736 = (extract<31:0>(v13744) & extract<31:0>(v13650))
  t737 = extract<63:56>(v13754)
  t738 = extract<55:48>(v13754)
  t739 = extract<47:40>(v13754)
  t740 = extract<39:32>(v13754)
  t741 = extract<31:24>(v13754)
  t742 = extract<23:16>(v13754)
  t743 = extract<15:8>(v13754)
  t744 = extract<63:56>(v13771)
  t745 = extract<55:48>(v13771)
  t746 = extract<47:40>(v13771)
  t747 = extract<39:32>(v13771)
  t748 = extract<31:24>(v13771)
  t749 = extract<23:16>(v13771)
  t750 = extract<15:8>(v13771)
  t751 = extract<63:56>(v13822)
  t752 = extract<55:48>(v13822)
  t753 = extract<47:40>(v13822)
  t754 = extract<39:32>(v13822)
  t755 = extract<31:24>(v13822)
  t756 = extract<23:16>(v13822)
  t757 = extract<15:8>(v13822)
  t758 = extract<63:56>(v13850)
  t759 = extract<55:48>(v13850)
  t760 = extract<47:40>(v13850)
  t761 = extract<39:32>(v13850)
  t762 = extract<31:24>(v13850)
  t763 = extract<23:16>(v13850)
  t764 = extract<15:8>(v13850)
  t765 = extract<63:56>(v13876)
  t766 = extract<55:48>(v13876)
  t767 = extract<47:40>(v13876)
  t768 = extract<39:32>(v13876)
  t769 = extract<31:24>(v13876)
  t770 = extract<23:16>(v13876)
  t771 = extract<15:8>(v13876)
  t772 = extract<63:56>(v13902)
  t773 = extract<55:48>(v13902)
  t774 = extract<47:40>(v13902)
  t775 = extract<39:32>(v13902)
  t776 = extract<31:24>(v13902)
  t777 = extract<23:16>(v13902)
  t778 = extract<15:8>(v13902)
  t779 = extract<63:56>(v13915)
  t780 = extract<55:48>(v13915)
  t781 = extract<47:40>(v13915)
  t782 = extract<39:32>(v13915)
  t783 = extract<31:24>(v13915)
  t784 = extract<23:16>(v13915)
  t785 = extract<15:8>(v13915)
  t786 = extract<63:56>(v13928)
  t787 = extract<55:48>(v13928)
  t788 = extract<47:40>(v13928)
  t789 = extract<39:32>(v13928)
  t790 = extract<31:24>(v13928)
  t791 = extract<23:16>(v13928)
  t792 = extract<15:8>(v13928)
  t793 = extract<63:56>(v13941)
  t794 = extract<55:48>(v13941)
  t795 = extract<47:40>(v13941)
  t796 = extract<39:32>(v13941)
  t797 = extract<31:24>(v13941)
  t798 = extract<23:16>(v13941)
  t799 = extract<15:8>(v13941)
  t800 = extract<63:56>(v13848)
  t801 = extract<55:48>(v13848)
  t802 = extract<47:40>(v13848)
  t803 = extract<39:32>(v13848)
  t804 = extract<31:24>(v13848)
  t805 = extract<23:16>(v13848)
  t806 = extract<15:8>(v13848)
  t807 = (v13976 - v13967)
  t808 = extract<31:0>(v13998)
  t809 = (v14013 + zext<?>(v14007))
  t810 = (v14117 - v13967)
  t811 = (v14134 + zext<?>(v14126))
  t812 = (v15256 - 0x38)
  t813 = (v15271 + zext<?>(v15265))
  t814 = (v15364 - 0x40)
  t815 = (extract<31:0>(v13998) + zext<?>(v15373))
  t816 = extract<63:56>(v16936)
  t817 = extract<55:48>(v16936)
  t818 = extract<47:40>(v16936)
  t819 = extract<39:32>(v16936)
  t820 = extract<31:24>(v16936)
  t821 = extract<23:16>(v16936)
  t822 = extract<15:8>(v16936)
  t823 = extract<63:56>(v17325)
  t824 = extract<55:48>(v17325)
  t825 = extract<47:40>(v17325)
  t826 = extract<39:32>(v17325)
  t827 = extract<31:24>(v17325)
  t828 = extract<23:16>(v17325)
  t829 = extract<15:8>(v17325)
  t830 = (extract<31:0>(v17676) & 0x1)
  t831 = extract<63:56>(v17838)
  t832 = extract<55:48>(v17838)
  t833 = extract<47:40>(v17838)
  t834 = extract<39:32>(v17838)
  t835 = extract<31:24>(v17838)
  t836 = extract<23:16>(v17838)
  t837 = extract<15:8>(v17838)
  t838 = extract<63:56>(v18123)
  t839 = extract<55:48>(v18123)
  t840 = extract<47:40>(v18123)
  t841 = extract<39:32>(v18123)
  t842 = extract<31:24>(v17680)
  t843 = extract<23:16>(v17680)
  t844 = extract<15:8>(v17680)
  t845 = extract<63:56>(v18163)
  t846 = extract<55:48>(v18163)
  t847 = extract<47:40>(v18163)
  t848 = extract<39:32>(v18163)
  t849 = extract<31:24>(v18163)
  t850 = extract<23:16>(v18163)
  t851 = extract<15:8>(v18163)
  t852 = extract<63:56>(v17688)
  t853 = extract<55:48>(v17688)
  t854 = extract<47:40>(v17688)
  t855 = extract<39:32>(v17688)
  t856 = extract<63:56>(v18367)
  t857 = extract<55:48>(v18367)
  t858 = extract<47:40>(v18367)
  t859 = extract<39:32>(v18367)
  t860 = extract<31:24>(v18367)
  t861 = extract<23:16>(v18367)
  t862 = extract<15:8>(v18367)
  t863 = extract<63:56>(v18555)
  t864 = extract<55:48>(v18555)
  t865 = extract<47:40>(v18555)
  t866 = extract<39:32>(v18555)
  t867 = extract<31:24>(v18555)
  t868 = extract<23:16>(v18555)
  t869 = extract<15:8>(v18555)
  t870 = extract<63:56>(v19212)
  t871 = extract<55:48>(v19212)
  t872 = extract<47:40>(v19212)
  t873 = extract<39:32>(v19212)
  t874 = extract<31:24>(v19212)
  t875 = extract<23:16>(v19212)
  t876 = extract<15:8>(v19212)
  t877 = extract<63:56>(v18054)
  t878 = extract<55:48>(v18054)
  t879 = extract<47:40>(v18054)
  t880 = extract<39:32>(v18054)
  t881 = extract<31:24>(v18054)
  t882 = extract<23:16>(v18054)
  t883 = extract<15:8>(v18054)
  t884 = extract<63:56>(v19236)
  t885 = extract<55:48>(v19236)
  t886 = extract<47:40>(v19236)
  t887 = extract<39:32>(v19236)
  t888 = extract<31:24>(v19236)
  t889 = extract<23:16>(v19236)
  t890 = extract<15:8>(v19236)
  t891 = extract<63:56>(v18280)
  t892 = extract<55:48>(v18280)
  t893 = extract<47:40>(v18280)
  t894 = extract<39:32>(v18280)
  t895 = extract<31:24>(v18280)
  t896 = extract<23:16>(v18280)
  t897 = extract<15:8>(v18280)
  t898 = extract<63:56>(v19260)
  t899 = extract<55:48>(v19260)
  t900 = extract<47:40>(v19260)
  t901 = extract<39:32>(v19260)
  t902 = extract<31:24>(v19260)
  t903 = extract<23:16>(v19260)
  t904 = extract<15:8>(v19260)
  t905 = extract<63:56>(v18522)
  t906 = extract<55:48>(v18522)
  t907 = extract<47:40>(v18522)
  t908 = extract<39:32>(v18522)
  t909 = extract<31:24>(v18522)
  t910 = extract<23:16>(v18522)
  t911 = extract<15:8>(v18522)
  t912 = extract<63:56>(v19284)
  t913 = extract<55:48>(v19284)
  t914 = extract<47:40>(v19284)
  t915 = extract<39:32>(v19284)
  t916 = extract<31:24>(v19284)
  t917 = extract<23:16>(v19284)
  t918 = extract<15:8>(v19284)
  t919 = extract<63:56>(v18910)
  t920 = extract<55:48>(v18910)
  t921 = extract<47:40>(v18910)
  t922 = extract<39:32>(v18910)
  t923 = extract<31:24>(v18910)
  t924 = extract<23:16>(v18910)
  t925 = extract<15:8>(v18910)
  t926 = extract<63:56>(v19056)
  t927 = extract<55:48>(v19056)
  t928 = extract<47:40>(v19056)
  t929 = extract<39:32>(v19056)
  t930 = extract<31:24>(v19056)
  t931 = extract<23:16>(v19056)
  t932 = extract<15:8>(v19056)
  t933 = extract<63:56>(v19092)
  t934 = extract<55:48>(v19092)
  t935 = extract<47:40>(v19092)
  t936 = extract<39:32>(v19092)
  t937 = extract<31:24>(v19092)
  t938 = extract<23:16>(v19092)
  t939 = extract<15:8>(v19092)
  t940 = extract<63:56>(v19520)
  t941 = extract<55:48>(v19520)
  t942 = extract<47:40>(v19520)
  t943 = extract<39:32>(v19520)
  t944 = extract<31:24>(v19520)
  t945 = extract<23:16>(v19520)
  t946 = extract<15:8>(v19520)
  t947 = extract<63:56>(v19626)
  t948 = extract<55:48>(v19626)
  t949 = extract<47:40>(v19626)
  t950 = extract<39:32>(v19626)
  t951 = extract<31:24>(v19626)
  t952 = extract<23:16>(v19626)
  t953 = extract<15:8>(v19626)
  t954 = extract<63:56>(v19777)
  t955 = extract<55:48>(v19777)
  t956 = extract<47:40>(v19777)
  t957 = extract<39:32>(v19777)
  t958 = extract<31:24>(v19777)
  t959 = extract<23:16>(v19777)
  t960 = extract<15:8>(v19777)
  t961 = extract<63:56>(v20026)
  t962 = extract<55:48>(v20026)
  t963 = extract<47:40>(v20026)
  t964 = extract<39:32>(v20026)
  t965 = extract<31:24>(v20026)
  t966 = extract<23:16>(v20026)
  t967 = extract<15:8>(v20026)
  t968 = extract<63:56>(v20058)
  t969 = extract<55:48>(v20058)
  t970 = extract<47:40>(v20058)
  t971 = extract<39:32>(v20058)
  t972 = extract<31:24>(v20058)
  t973 = extract<23:16>(v20058)
  t974 = extract<15:8>(v20058)
  t975 = extract<63:56>(v20056)
  t976 = extract<55:48>(v20056)
  t977 = extract<47:40>(v20056)
  t978 = extract<39:32>(v20056)
  t979 = extract<31:24>(v20056)
  t980 = extract<23:16>(v20056)
  t981 = extract<15:8>(v20056)
  t982 = extract<7:0>(v20222)
  t983 = (0x2 * extract<7:0>(v20222))
  t984 = (0x3 * extract<7:0>(v20222))
  t985 = (0x4 * extract<7:0>(v20222))
  t986 = (0x5 * extract<7:0>(v20222))
  t987 = (0x6 * extract<7:0>(v20222))
  t988 = (0x7 * extract<7:0>(v20222))
  t989 = (0x8 * extract<7:0>(v20222))
  t990 = (0x9 * extract<7:0>(v20222))
  t991 = (0xa * extract<7:0>(v20222))
  t992 = (0xb * extract<7:0>(v20222))
  t993 = (0xc * extract<7:0>(v20222))
  t994 = (0xd * extract<7:0>(v20222))
  t995 = (0xe * extract<7:0>(v20222))
  t996 = (0xf * extract<7:0>(v20222))
  t997 = (0x10 * extract<7:0>(v20222))
  t998 = (0x11 * extract<7:0>(v20222))
  t999 = (0x12 * extract<7:0>(v20222))
  t1000 = (0x13 * extract<7:0>(v20222))
  t1001 = (0x14 * extract<7:0>(v20222))
  t1002 = (0x15 * extract<7:0>(v20222))
  t1003 = (0x16 * extract<7:0>(v20222))
  t1004 = (0x17 * extract<7:0>(v20222))
  t1005 = (0x18 * extract<7:0>(v20222))
  t1006 = (0x19 * extract<7:0>(v20222))
  t1007 = (0x1a * extract<7:0>(v20222))
  t1008 = (0x1b * extract<7:0>(v20222))
  t1009 = (0x1c * extract<7:0>(v20222))
  t1010 = (0x1d * extract<7:0>(v20222))
  t1011 = (0x1e * extract<7:0>(v20222))
  t1012 = (0x1f * extract<7:0>(v20222))
  t1013 = (0x20 * extract<7:0>(v20222))
  t1014 = (0x21 * extract<7:0>(v20222))
  t1015 = (0x22 * extract<7:0>(v20222))
  t1016 = (0x23 * extract<7:0>(v20222))
  t1017 = (0x24 * extract<7:0>(v20222))
  t1018 = (0x25 * extract<7:0>(v20222))
  t1019 = (0x26 * extract<7:0>(v20222))
  t1020 = (0x27 * extract<7:0>(v20222))
  t1021 = (0x28 * extract<7:0>(v20222))
  t1022 = (0x29 * extract<7:0>(v20222))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1402280ef: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1426ae2c5: mov rbp, rsp
    rbp = v2770;

    // 0x1426ae2cf: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1426ae2da: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1426ae2e3: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1426ae2fb: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1426ae30a: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1426ae312: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1426ae32c: mov rsi, rdx
    rsi = v2878;

    // 0x1426ae33a: mov rdx, rcx
    rdx = v2857;

    // 0x1426ae33d: mov rdi, rcx
    rdi = v2857;

    // 0x1426ae35a: mov r15, rdx
    r15 = v2910;

    // 0x1426ae36a: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1426ae37d: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1426ae38c: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1426ae398: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1426ae3a7: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1426ae3b3: movzx eax, byte ptr [r12 + 0x120]
    rax = t1;

    // 0x1426ae3c0: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1426ae3cf: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1426ae3de: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1426ae40c: mov r9, rax
    r9 = v3093;

    // 0x1426ae420: mov rbx, rsi
    rbx = v3069;

    // 0x1426ae423: xor rbx, r10
    rbx = v3122;

    // 0x1426ae42a: mov rcx, rbx
    rcx = v3133;

    // 0x1426ae431: mov r8, rbx
    r8 = v3133;

    // 0x1426ae459: mov rbx, rsi
    rbx = v3069;

    // 0x1426ae45c: xor rbx, r10
    rbx = v3183;

    // 0x1426ae463: mov rcx, rbx
    rcx = v3194;

    // 0x1426ae46a: mov r9, rbx
    r9 = v3194;

    // 0x1426ae488: mov rbx, rsi
    rbx = v3069;

    // 0x1426ae48b: xor rbx, r10
    rbx = v3241;

    // 0x1426ae492: mov rcx, rbx
    rcx = v3252;

    // 0x1426ae499: mov r14, rbx
    r14 = v3252;

    // 0x1426ae4c9: or r9, rcx
    r9 = v3283;

    // 0x1426ae4d9: xor rsi, r9
    rsi = v3333;

    // 0x1426ae4e0: mov rcx, rsi
    rcx = v3342;

    // 0x1426ae4e7: mov r14, rsi
    r14 = v3342;

    // 0x1426ae518: mov r10, r15
    r10 = v2935;

    // 0x1426ae52c: imul rdi, r11
    rdi = v3164;

    // 0x1426ae554: mov r8, rax
    r8 = v3093;

    // 0x1426ae564: mov r14, rdi
    r14 = v3470;

    // 0x1426ae567: xor r14, rbx
    r14 = v3491;

    // 0x1426ae56e: mov rcx, r14
    rcx = v3502;

    // 0x1426ae575: mov r9, r14
    r9 = v3502;

    // 0x1426ae59d: mov r14, rdi
    r14 = v3470;

    // 0x1426ae5a0: xor r14, rbx
    r14 = v3552;

    // 0x1426ae5a7: mov rcx, r14
    rcx = v3563;

    // 0x1426ae5ae: mov r8, r14
    r8 = v3563;

    // 0x1426ae5d9: mov r14, rdi
    r14 = v3470;

    // 0x1426ae5dc: xor r14, r9
    r14 = v3619;

    // 0x1426ae5e3: mov rcx, r14
    rcx = v3630;

    // 0x1426ae5ea: mov r15, r14
    r15 = v3630;

    // 0x1426ae60e: or rcx, rbx
    rcx = v3612;

    // 0x1426ae61f: xor rdi, rbx
    rdi = v3702;

    // 0x1426ae626: mov rcx, rdi
    rcx = v3711;

    // 0x1426ae62d: mov r14, rdi
    r14 = v3711;

    // 0x1426ae666: mov rdx, rbx
    rdx = v3777;

    // 0x1426ae66c: imul rsi, rdx
    rsi = v3533;

    // 0x1426ae68e: mov r9, rsi
    r9 = v3829;

    // 0x1426ae691: xor r9, r8
    r9 = v3831;

    // 0x1426ae698: mov rcx, r9
    rcx = v3842;

    // 0x1426ae69f: mov rdi, r9
    rdi = v3842;

    // 0x1426ae6ba: mov r14, rsi
    r14 = v3829;

    // 0x1426ae6bd: xor r14, r9
    r14 = v3882;

    // 0x1426ae6c4: mov rcx, r14
    rcx = v3893;

    // 0x1426ae6cb: mov r8, r14
    r8 = v3893;

    // 0x1426ae6f6: mov r9, rsi
    r9 = v3829;

    // 0x1426ae6f9: xor r9, rdi
    r9 = v3949;

    // 0x1426ae700: mov rcx, r9
    rcx = v3960;

    // 0x1426ae707: mov r14, r9
    r14 = v3960;

    // 0x1426ae728: mov r11, qword ptr [rbp - 0x38]
    r11 = v3003;

    // 0x1426ae72c: mov r10, r11
    r10 = v4016;

    // 0x1426ae72f: mov r14, r13
    r14 = v3827;

    // 0x1426ae732: sub r10, r13
    r10 = t2;

    // 0x1426ae74a: sub rax, r11
    rax = t3;

    // 0x1426ae74d: mov r11, rax
    r11 = v4041;

    // 0x1426ae76e: or rcx, r15
    rcx = v3942;

    // 0x1426ae77f: xor rsi, r15
    rsi = v4099;

    // 0x1426ae786: mov rcx, rsi
    rcx = v4108;

    // 0x1426ae794: mov r12, rsi
    r12 = v4108;

    // 0x1426ae7cc: add rsi, r10
    rsi = t4;

    // 0x1426ae7d3: or rdx, r13
    rdx = v3804;

    // 0x1426ae7d6: add rax, r11
    rax = t5;

    // 0x1426ae7dd: imul rdx, rax
    rdx = v4228;

    // 0x1426ae7e1: add rdx, rsi
    rdx = t6;

    // 0x1426ae7e4: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2878;

    // 0x1426ae7fa: mov r9, rax
    r9 = v4265;

    // 0x1426ae7fd: xor r9, rsi
    r9 = v4267;

    // 0x1426ae804: mov rcx, r9
    rcx = v4278;

    // 0x1426ae80b: mov r8, r9
    r8 = v4278;

    // 0x1426ae826: mov r15, rax
    r15 = v4265;

    // 0x1426ae829: xor r15, r9
    r15 = v4318;

    // 0x1426ae830: mov rcx, r15
    rcx = v4329;

    // 0x1426ae837: mov rsi, r15
    rsi = v4329;

    // 0x1426ae855: mov rdx, rax
    rdx = v4265;

    // 0x1426ae858: xor rdx, r9
    rdx = v4376;

    // 0x1426ae85f: mov rcx, rdx
    rcx = v4387;

    // 0x1426ae866: mov r15, rdx
    r15 = v4387;

    // 0x1426ae897: or rdx, rcx
    rdx = v4418;

    // 0x1426ae8a8: xor rax, rdx
    rax = v4468;

    // 0x1426ae8af: mov rcx, rax
    rcx = v4477;

    // 0x1426ae8b6: mov r9, rax
    r9 = v4477;

    // 0x1426ae8df: or r13, qword ptr [rbp - 0x18]
    r13 = v4185;

    // 0x1426ae8e6: or r13, rcx
    r13 = v4557;

    // 0x1426ae8e9: mov rax, r13
    rax = v4564;

    // 0x1426ae8ec: mov rcx, r11
    rcx = v4049;

    // 0x1426ae8f3: imul rax, r11
    rax = v4049;

    // 0x1426ae8f7: mov r11, r10
    r11 = v4022;

    // 0x1426ae8fe: add rax, r10
    rax = t7;

    // 0x1426ae905: mov r14, rdi
    r14 = v4259;

    // 0x1426ae91d: mov r12, qword ptr [rbp - 0x80]
    r12 = v2859;

    // 0x1426ae924: mov rax, rcx
    rax = v4573;

    // 0x1426ae927: sub rax, rsi
    rax = t8;

    // 0x1426ae934: mov rbx, rdx
    rbx = v4619;

    // 0x1426ae937: xor rbx, r9
    rbx = v4642;

    // 0x1426ae93e: mov rcx, rbx
    rcx = v4653;

    // 0x1426ae945: mov r10, rbx
    r10 = v4653;

    // 0x1426ae959: add r8, rax
    r8 = t9;

    // 0x1426ae96d: mov rbx, rdx
    rbx = v4619;

    // 0x1426ae970: xor rbx, rax
    rbx = v4703;

    // 0x1426ae977: mov rcx, rbx
    rcx = v4714;

    // 0x1426ae97e: mov r9, rbx
    r9 = v4714;

    // 0x1426ae99c: mov rbx, rdx
    rbx = v4619;

    // 0x1426ae99f: xor rbx, rax
    rbx = v4761;

    // 0x1426ae9a6: mov rcx, rbx
    rcx = v4772;

    // 0x1426ae9ad: mov r15, rbx
    r15 = v4772;

    // 0x1426ae9b4: shr r15, cl
    r15 = v4787;

    // 0x1426ae9dd: or rax, rcx
    rax = v4803;

    // 0x1426ae9ed: xor rdx, rax
    rdx = v4853;

    // 0x1426ae9f4: mov rcx, rdx
    rcx = v4862;

    // 0x1426ae9fb: mov r9, rdx
    r9 = v4862;

    // 0x1426aea27: add rsi, r11
    rsi = t10;

    // 0x1426aea34: add rcx, rsi
    rcx = t11;

    // 0x1426aea37: imul r8, rdi
    r8 = v4684;

    // 0x1426aea3b: add rcx, r8
    rcx = t12;

    // 0x1426aea7b: mov rsi, r12
    rsi = v4623;

    // 0x1426aea7e: mov r14, qword ptr [rbp - 0x78]
    r14 = v2935;

    // 0x1426aea9f: mov rax, qword ptr [rbp - 0x40]
    rax = v3093;

    // 0x1426aeac8: mov r13, rdx
    r13 = v5082;

    // 0x1426aeacb: xor r13, r9
    r13 = v5084;

    // 0x1426aead2: mov rcx, r13
    rcx = v5095;

    // 0x1426aead9: mov rbx, r13
    rbx = v5095;

    // 0x1426aeaed: mov rax, rdx
    rax = v5082;

    // 0x1426aeaf0: xor rax, rsi
    rax = v5124;

    // 0x1426aeaf7: mov rcx, rax
    rcx = v5135;

    // 0x1426aeafe: mov r8, rax
    r8 = v5135;

    // 0x1426aeb30: mov r8, rdx
    r8 = v5082;

    // 0x1426aeb33: xor r8, rsi
    r8 = v5202;

    // 0x1426aeb3a: mov rcx, r8
    rcx = v5213;

    // 0x1426aeb41: mov r9, r8
    r9 = v5213;

    // 0x1426aeb62: imul r12, r15
    r12 = v5043;

    // 0x1426aeb6d: or rcx, rax
    rcx = v5195;

    // 0x1426aeb7e: xor rdx, rax
    rdx = v5300;

    // 0x1426aeb85: mov rcx, rdx
    rcx = v5309;

    // 0x1426aeb8c: mov rsi, rdx
    rsi = v5309;

    // 0x1426aebb8: or rax, rdi
    rax = v5370;

    // 0x1426aebbb: mov r13, rax
    r13 = v5377;

    // 0x1426aebc1: mov rbx, r14
    rbx = v5031;

    // 0x1426aebde: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3017;

    // 0x1426aebe2: mov rsi, rdi
    rsi = v5416;

    // 0x1426aebe5: xor rsi, rax
    rsi = t13;

    // 0x1426aebe8: imul rsi, rax
    rsi = t14;

    // 0x1426aebec: mov rcx, rsi
    rcx = v5427;

    // 0x1426aebef: shr rcx, 0x3c
    rcx = t15;

    // 0x1426aebf3: mov rdx, rsi
    rdx = v5427;

    // 0x1426aebf6: shr rdx, 0x20
    rdx = t16;

    // 0x1426aebfa: shr rdx, cl
    rdx = t17;

    // 0x1426aebfd: imul r11, r13
    r11 = v5072;

    // 0x1426aec04: xor rdx, rsi
    rdx = t18;

    // 0x1426aec07: imul rdx, rax
    rdx = t19;

    // 0x1426aec15: mov rsi, rdi
    rsi = v5416;

    // 0x1426aec18: mov r11, rdi
    r11 = v5416;

    // 0x1426aec1b: xor rsi, rax
    rsi = t20;

    // 0x1426aec1e: imul rsi, rax
    rsi = t21;

    // 0x1426aec22: mov rcx, rsi
    rcx = v5492;

    // 0x1426aec25: shr rcx, 0x3c
    rcx = t22;

    // 0x1426aec29: mov r9, rsi
    r9 = v5492;

    // 0x1426aec2c: shr r9, 0x20
    r9 = t23;

    // 0x1426aec30: shr r9, cl
    r9 = t24;

    // 0x1426aec33: xor r9, rsi
    r9 = t25;

    // 0x1426aec36: imul r9, rax
    r9 = t26;

    // 0x1426aec3a: xor r9, rdx
    r9 = t27;

    // 0x1426aec47: xor rdi, rax
    rdi = t28;

    // 0x1426aec4a: imul rdi, rax
    rdi = t29;

    // 0x1426aec4e: mov rcx, rdi
    rcx = v5548;

    // 0x1426aec51: shr rcx, 0x3c
    rcx = t30;

    // 0x1426aec55: mov rsi, rdi
    rsi = v5548;

    // 0x1426aec58: shr rsi, 0x20
    rsi = t31;

    // 0x1426aec5c: shr rsi, cl
    rsi = t32;

    // 0x1426aec69: xor r10, r9
    r10 = t33;

    // 0x1426aec6c: xor rsi, rdi
    rsi = t34;

    // 0x1426aec6f: imul rsi, rax
    rsi = t35;

    // 0x1426aec73: xor rsi, rdx
    rsi = t36;

    // 0x1426aec80: mov r9, r11
    r9 = v5483;

    // 0x1426aec83: xor r9, rax
    r9 = t37;

    // 0x1426aec86: imul r9, rax
    r9 = t38;

    // 0x1426aec8a: mov rcx, r9
    rcx = v5615;

    // 0x1426aec8d: shr rcx, 0x3c
    rcx = t39;

    // 0x1426aec91: mov rdi, r9
    rdi = v5615;

    // 0x1426aec94: shr rdi, 0x20
    rdi = t40;

    // 0x1426aec98: shr rdi, cl
    rdi = t41;

    // 0x1426aeca5: xor rcx, rsi
    rcx = t42;

    // 0x1426aeca8: or rcx, r10
    rcx = t43;

    // 0x1426aecab: xor rdi, r9
    rdi = t44;

    // 0x1426aecae: imul rdi, rax
    rdi = t45;

    // 0x1426aecb2: xor rdi, rdx
    rdi = t46;

    // 0x1426aecbf: xor rax, rdi
    rax = t47;

    // 0x1426aecc2: mov r15, qword ptr [rbp - 0x10]
    r15 = v2878;

    // 0x1426aecca: or rax, rcx
    rax = t48;

    // 0x1426aeccd: sete al
    rax = t49;

    // 0x1426aecda: mov r11, qword ptr [rbp - 0x80]
    r11 = v2859;

    // 0x1426aed0f: imul rdx, r13
    rdx = v5725;

    // 0x1426aed23: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3093;

    // 0x1426aed27: mov rdx, rsi
    rdx = v5774;

    // 0x1426aed4a: imul rdi, r13
    rdi = v5788;

    // 0x1426aed5e: mov rdi, rsi
    rdi = v5774;

    // 0x1426aed85: imul r9, r13
    r9 = v5847;

    // 0x1426aed8c: mov rsi, rdx
    rsi = v5888;

    // 0x1426aed8f: mov rcx, r13
    rcx = v5384;

    // 0x1426aed92: imul rcx, qword ptr [rbp - 0x20]
    rcx = v4049;

    // 0x1426aed97: add rcx, qword ptr [rbp - 0x30]
    rcx = t50;

    // 0x1426aed9b: mov r9, rcx
    r9 = v5904;

    // 0x1426aed9e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4228;

    // 0x1426aeda2: imul rcx, r13
    rcx = v5914;

    // 0x1426aeda6: add rcx, qword ptr [rbp - 0x48]
    rcx = t51;

    // 0x1426aedaa: mov rdi, rcx
    rdi = v5920;

    // 0x1426aedad: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3030;

    // 0x1426aedb4: sub al, cl
    rax = t52;

    // 0x1426aedb6: mov rdx, r15
    rdx = v5687;

    // 0x1426aedb9: mul dl
    rax = t53;

    // 0x1426aedbb: add al, cl
    rax = t54;

    // 0x1426aede7: mov rbx, r11
    rbx = v5704;

    // 0x1426aee0d: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5269;

    // 0x1426aee49: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2977;

    // 0x1426aee4d: mov r8, rdx
    r8 = v6109;

    // 0x1426aee50: xor r8, rdi
    r8 = v6107;

    // 0x1426aee57: mov rcx, r8
    rcx = v6120;

    // 0x1426aee5e: mov rax, r8
    rax = v6120;

    // 0x1426aee75: mov r11, rdx
    r11 = v6109;

    // 0x1426aee78: mov r9, rdx
    r9 = v6109;

    // 0x1426aee7b: xor r11, r8
    r11 = v6156;

    // 0x1426aee82: mov rcx, r11
    rcx = v6169;

    // 0x1426aee89: mov rdx, r11
    rdx = v6169;

    // 0x1426aeeab: mov r8, r9
    r8 = v6160;

    // 0x1426aeeae: mov r12, r9
    r12 = v6160;

    // 0x1426aeeb1: xor r8, rdi
    r8 = v6220;

    // 0x1426aeeb8: mov rcx, r8
    rcx = v6233;

    // 0x1426aeebf: mov r11, r8
    r11 = v6233;

    // 0x1426aeee0: mov r9, rdx
    r9 = v6209;

    // 0x1426aeef7: imul r15, rsi
    r15 = v6099;

    // 0x1426aef1c: mov r11, rax
    r11 = v6317;

    // 0x1426aef26: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4049;

    // 0x1426aef2a: add rdi, rdx
    rdi = t55;

    // 0x1426aef2f: or r8, rcx
    r8 = v6264;

    // 0x1426aef40: mov rdx, r12
    rdx = v6224;

    // 0x1426aef43: xor rdx, r8
    rdx = v6384;

    // 0x1426aef4a: mov rcx, rdx
    rcx = v6395;

    // 0x1426aef51: mov rax, rdx
    rax = v6395;

    // 0x1426aef88: mov r14, rcx
    r14 = v6452;

    // 0x1426aef9b: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2857;

    // 0x1426aefa6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3003;

    // 0x1426aefaa: sub rcx, rdx
    rcx = t56;

    // 0x1426aefad: add rcx, r11
    rcx = t57;

    // 0x1426aefb0: mov rsi, rcx
    rsi = v6513;

    // 0x1426aefbd: add rcx, rsi
    rcx = t58;

    // 0x1426aefc0: imul rdi, r9
    rdi = v6360;

    // 0x1426aefc8: add rcx, rdi
    rcx = t59;

    // 0x1426aefd8: mov r12, qword ptr [rbp - 0x40]
    r12 = v3093;

    // 0x1426aefdc: mov rsi, r12
    rsi = v6565;

    // 0x1426aeff2: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5007;

    // 0x1426aeff6: imul rcx, rdi
    rcx = v6548;

    // 0x1426aeffa: sub rax, rcx
    rax = t60;

    // 0x1426af007: add rsi, rax
    rsi = t61;

    // 0x1426af00a: mov r13, qword ptr [rbp - 0x18]
    r13 = v5384;

    // 0x1426af00e: imul r8, r13
    r8 = v6579;

    // 0x1426af012: add rsi, r8
    rsi = t62;

    // 0x1426af015: add rcx, rdx
    rcx = t63;

    // 0x1426af018: mov r11, qword ptr [rbp - 0x10]
    r11 = v2878;

    // 0x1426af020: add rcx, rsi
    rcx = v6633;

    // 0x1426af023: mov r15, r14
    r15 = v6478;

    // 0x1426af026: mov rax, qword ptr [rbp - 0x68]
    rax = v5962;

    // 0x1426af02a: mov rax, qword ptr [rax + r14]
    rax = v6454;

    // 0x1426af032: mov rax, qword ptr [rbp - 0x30]
    rax = v5977;

    // 0x1426af03f: mov rax, qword ptr [rbp - 0x58]
    rax = v5992;

    // 0x1426af043: mov rax, qword ptr [rax + r14]
    rax = v6454;

    // 0x1426af069: mov rcx, r12
    rcx = v6565;

    // 0x1426af07c: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2935;

    // 0x1426af090: imul rdx, r9
    rdx = v6727;

    // 0x1426af0a4: mov rdx, r12
    rdx = v6565;

    // 0x1426af0ba: imul rcx, rdi
    rcx = v6759;

    // 0x1426af0d1: imul r8, r13
    r8 = v6788;

    // 0x1426af0e2: mov r13, rbx
    r13 = v6009;

    // 0x1426af10c: mov rsi, r11
    rsi = v6641;

    // 0x1426af11c: mov r10, qword ptr [rbp - 0x38]
    r10 = v6674;

    // 0x1426af127: sub r10, r14
    r10 = v6921;

    // 0x1426af12e: add r10, r14
    r10 = v6704;

    // 0x1426af131: mov r11, r12
    r11 = v6565;

    // 0x1426af138: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6484;

    // 0x1426af13c: imul rcx, rbx
    rcx = v6961;

    // 0x1426af149: mov r9, qword ptr [rbp - 0xb8]
    r9 = v6070;

    // 0x1426af16f: mov rsi, r14
    rsi = v6704;

    // 0x1426af181: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2977;

    // 0x1426af226: imul rsi, rbx
    rsi = v7310;

    // 0x1426af234: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2857;

    // 0x1426af241: add rcx, rax
    rcx = v7346;

    // 0x1426af268: imul rcx, qword ptr [rbp - 0x48]
    rcx = v7392;

    // 0x1426af270: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v6317;

    // 0x1426af27a: mov rsi, rcx
    rsi = v7404;

    // 0x1426af28a: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v6326;

    // 0x1426af294: imul rdi, rbx
    rdi = v7436;

    // 0x1426af29b: mov r9, qword ptr [rbp - 0xd0]
    r9 = v4053;

    // 0x1426af2a5: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5007;

    // 0x1426af2a9: imul rax, rdi
    rax = v7448;

    // 0x1426af2ad: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4032;

    // 0x1426af2ba: mov r8, rcx
    r8 = v7482;

    // 0x1426af2ca: imul r9, qword ptr [rbp - 0x18]
    r9 = v7458;

    // 0x1426af2d8: mov r8, qword ptr [rbp - 0x10]
    r8 = v2878;

    // 0x1426af2e0: add rsi, rcx
    rsi = v7522;

    // 0x1426af314: imul rsi, rdi
    rsi = v7583;

    // 0x1426af325: mov r15, r13
    r15 = v6848;

    // 0x1426af356: add rcx, rdi
    rcx = v7650;

    // 0x1426af36a: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2977;

    // 0x1426af36e: mov rdi, rdx
    rdi = v7683;

    // 0x1426af371: xor rdi, rax
    rdi = v7681;

    // 0x1426af378: mov rcx, rdi
    rcx = v7694;

    // 0x1426af37f: mov rsi, rdi
    rsi = v7694;

    // 0x1426af393: mov r9, rdx
    r9 = v7683;

    // 0x1426af396: mov r10, rdx
    r10 = v7683;

    // 0x1426af399: xor r9, r8
    r9 = v7723;

    // 0x1426af3a0: mov rcx, r9
    rcx = v7736;

    // 0x1426af3a7: mov rdx, r9
    rdx = v7736;

    // 0x1426af3c9: mov r8, r10
    r8 = v7727;

    // 0x1426af3cc: xor r8, rdi
    r8 = v7787;

    // 0x1426af3d3: mov rcx, r8
    rcx = v7798;

    // 0x1426af3da: mov rax, r8
    rax = v7798;

    // 0x1426af3f8: mov r8, r10
    r8 = v7727;

    // 0x1426af3fb: xor r8, rdi
    r8 = v7845;

    // 0x1426af402: mov rcx, r8
    rcx = v7856;

    // 0x1426af409: mov r9, r8
    r9 = v7856;

    // 0x1426af468: mov r9, r10
    r9 = v7727;

    // 0x1426af46b: xor r9, r8
    r9 = v7976;

    // 0x1426af472: mov rcx, r9
    rcx = v7987;

    // 0x1426af479: mov r11, r9
    r11 = v7987;

    // 0x1426af4b8: mov r10, qword ptr [rbp - 0x98]
    r10 = v2831;

    // 0x1426af4bf: mov r8, r10
    r8 = v8067;

    // 0x1426af4c9: mov rcx, r8
    rcx = v8078;

    // 0x1426af4d0: mov rdi, r8
    rdi = v8078;

    // 0x1426af4e4: mov r11, r10
    r11 = v8067;

    // 0x1426af4ee: mov rcx, r11
    rcx = v8118;

    // 0x1426af4f5: mov r14, r11
    r14 = v8118;

    // 0x1426af51d: mov r13, rcx
    r13 = v8178;

    // 0x1426af531: mov r8, r10
    r8 = v8067;

    // 0x1426af53b: mov rcx, r8
    rcx = v8209;

    // 0x1426af542: mov r9, r8
    r9 = v8209;

    // 0x1426af574: mov r8, r10
    r8 = v8067;

    // 0x1426af57e: mov rcx, r8
    rcx = v8287;

    // 0x1426af585: mov r9, r8
    r9 = v8287;

    // 0x1426af5b8: mov r9, qword ptr [rbp - 0x48]
    r9 = v6053;

    // 0x1426af5c9: sub r14, rbx
    r14 = v8380;

    // 0x1426af5cc: imul r14, r11
    r14 = v8382;

    // 0x1426af5df: mov r13, rdx
    r13 = v8426;

    // 0x1426af5ec: mov r8, r10
    r8 = v8067;

    // 0x1426af5f6: mov rcx, r8
    rcx = v8441;

    // 0x1426af5fd: mov rdx, r8
    rdx = v8441;

    // 0x1426af61b: add r14, rbx
    r14 = v8390;

    // 0x1426af61e: mov rcx, rdx
    rcx = v8488;

    // 0x1426af635: mov rbx, r13
    rbx = v8470;

    // 0x1426af63c: add rax, r14
    rax = v8506;

    // 0x1426af649: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2977;

    // 0x1426af64d: xor rdi, rsi
    rdi = v8559;

    // 0x1426af654: mov rcx, rdi
    rcx = v8570;

    // 0x1426af65b: mov rdx, rdi
    rdx = v8570;

    // 0x1426af67a: mov r13, qword ptr [rbp - 0x20]
    r13 = v6484;

    // 0x1426af67e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5007;

    // 0x1426af69b: imul rcx, rsi
    rcx = v8650;

    // 0x1426af69f: mov r14, rsi
    r14 = v8658;

    // 0x1426af6a6: mov rsi, rdx
    rsi = v8610;

    // 0x1426af6bf: mov r8, qword ptr [rbp - 0x10]
    r8 = v2878;

    // 0x1426af6c6: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5384;

    // 0x1426af6d1: imul rdi, r13
    rdi = v8697;

    // 0x1426af6f9: add r8, r9
    r8 = v8753;

    // 0x1426af716: add rax, r9
    rax = v8822;

    // 0x1426af72a: add rcx, rsi
    rcx = v8840;

    // 0x1426af731: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2805;

    // 0x1426af735: sub rdx, r10
    rdx = t64;

    // 0x1426af738: or r12, r11
    r12 = v8373;

    // 0x1426af73b: or r12, rbx
    r12 = v8881;

    // 0x1426af745: imul r12, rdx
    r12 = v8873;

    // 0x1426af749: lea r15, [r10 + r12]
    r15 = t65;

    // 0x1426af74d: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v6877;

    // 0x1426af754: sub rbx, r15
    rbx = t66;

    // 0x1426af757: imul rbx, r14
    rbx = v8914;

    // 0x1426af75b: add r12, rbx
    r12 = t67;

    // 0x1426af75e: sub rdx, r12
    rdx = t68;

    // 0x1426af761: imul rdx, r13
    rdx = v8934;

    // 0x1426af76a: mov r12, qword ptr [rbp - 0x60]
    r12 = v6704;

    // 0x1426af791: mov r14, r12
    r14 = v8948;

    // 0x1426af798: mov rax, r12
    rax = v8948;

    // 0x1426af7ec: mov rax, r12
    rax = v8948;

    // 0x1426af7ef: mov r13, r12
    r13 = v8948;

    // 0x1426af83a: add rbx, r15
    rbx = t69;

    // 0x1426af83d: add rbx, rdx
    rbx = t70;

    // 0x1426af859: sub r10, rbx
    r10 = t71;

    // 0x1426af85c: add r10, rax
    r10 = t72;

    // 0x1426af869: imul rax, qword ptr [rbp - 0x70]
    rax = t73;

    // 0x1426af873: sub rax, rbx
    rax = t74;

    // 0x1426af876: sub rax, r10
    rax = v9335;

    // 0x1426af879: add r10, rbx
    r10 = v9275;

    // 0x1426af881: add r10, rax
    r10 = v9351;

    // 0x1426af890: mov r15, qword ptr [rbp - 0x1a0]
    r15 = v2844;

    // 0x1426af897: mov eax, r15d
    rax = t75;

    // 0x1426af89a: and eax, edx
    rax = t76;

    // 0x1426af89c: add eax, eax
    rax = t77;

    // 0x1426af89e: lea esi, [r15 + rdx]
    rsi = t78;

    // 0x1426af8a7: and esi, edi
    rsi = t79;

    // 0x1426af8a9: neg eax
    rax = t80;

    // 0x1426af8ab: lea ecx, [r15 + rax]
    rcx = t81;

    // 0x1426af8af: add ecx, 0xc1b624f
    rcx = t82;

    // 0x1426af8b5: and ecx, edi
    rcx = t83;

    // 0x1426af8b7: mov r8, r15
    r8 = v9384;

    // 0x1426af8ba: shr r8, 0x1d
    r8 = t84;

    // 0x1426af8be: mov rdi, r15
    rdi = v9384;

    // 0x1426af8c1: shr rdi, 0x1c
    rdi = t85;

    // 0x1426af8c5: and edi, 0x13d03fd0
    rdi = t86;

    // 0x1426af8cf: setb al
    rax = t87;

    // 0x1426af8d6: seta dl
    rdx = t88;

    // 0x1426af8d9: add r8d, eax
    r8 = t89;

    // 0x1426af8e2: lea esi, [r8 + r10]
    rsi = t90;

    // 0x1426af8e6: mov r11d, esi
    r11 = t90;

    // 0x1426af8e9: sub esi, edi
    rsi = t91;

    // 0x1426af8eb: sub esi, edx
    rsi = t92;

    // 0x1426af8ed: mov ebx, esi
    rbx = t92;

    // 0x1426af8ef: shl rsi, 0x1d
    rsi = t93;

    // 0x1426af8f3: or rcx, rsi
    rcx = t94;

    // 0x1426af8fb: and r11d, esi
    r11 = t95;

    // 0x1426af8fe: and ebx, esi
    rbx = t96;

    // 0x1426af906: mov r9, r15
    r9 = v9384;

    // 0x1426af909: shr r9, 0x3a
    r9 = t97;

    // 0x1426af90d: mov rsi, r15
    rsi = v9384;

    // 0x1426af910: shr rsi, 0x39
    rsi = t98;

    // 0x1426af914: and sil, 0x34
    rsi = t99;

    // 0x1426af91b: setb r10b
    r10 = t100;

    // 0x1426af926: sete r8b
    r8 = t101;

    // 0x1426af92a: and al, r8b
    rax = t102;

    // 0x1426af92d: or al, r10b
    rax = t103;

    // 0x1426af933: seta bl
    rbx = t104;

    // 0x1426af936: mov r8, qword ptr [rbp - 0x30]
    r8 = v7273;

    // 0x1426af93a: mov r10, qword ptr [rbp - 0x178]
    r10 = v6998;

    // 0x1426af941: mov r11, qword ptr [rbp - 0x170]
    r11 = v7013;

    // 0x1426af94d: or edi, edx
    rdi = t105;

    // 0x1426af94f: neg edi
    rdi = t106;

    // 0x1426af957: sete dil
    rdi = t107;

    // 0x1426af95b: and dl, dil
    rdx = t108;

    // 0x1426af95e: or dl, bl
    rdx = t109;

    // 0x1426af960: or dl, sil
    rdx = t110;

    // 0x1426af963: add al, r9b
    rax = t111;

    // 0x1426af966: sub al, dl
    rax = t112;

    // 0x1426af968: add al, 0x3a
    rax = t113;

    // 0x1426af96a: movzx eax, al
    rax = t114;

    // 0x1426af96d: shl rax, 0x3a
    rax = t115;

    // 0x1426af971: and rcx, r12
    rcx = t116;

    // 0x1426af974: or rcx, rax
    rcx = t117;

    // 0x1426af977: mov rax, qword ptr [rbp - 0x80]
    rax = v2859;

    // 0x1426af989: mov r12, qword ptr [rbp - 0x20]
    r12 = v8632;

    // 0x1426af98d: or rax, r12
    rax = v9773;

    // 0x1426af990: mov r13, qword ptr [rbp - 0xe8]
    r13 = v2818;

    // 0x1426af997: sub r13, rcx
    r13 = t118;

    // 0x1426af99a: imul rax, r13
    rax = v9784;

    // 0x1426af99e: mov r11, r13
    r11 = v9784;

    // 0x1426af9a1: add rcx, rax
    rcx = t119;

    // 0x1426af9a9: mov r13, qword ptr [rbp - 0x190]
    r13 = v6689;

    // 0x1426af9e9: mov r9, qword ptr [rbp - 0x168]
    r9 = v7354;

    // 0x1426af9f9: mov r8, rsi
    r8 = v9912;

    // 0x1426afa00: or rdx, r8
    rdx = v9922;

    // 0x1426afa43: sub rdx, rcx
    rdx = t120;

    // 0x1426afa46: add rdx, rsi
    rdx = v10024;

    // 0x1426afa49: mov rsi, r11
    rsi = v9796;

    // 0x1426afa4c: sub rsi, rax
    rsi = t121;

    // 0x1426afa4f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8771;

    // 0x1426afa57: add rcx, rdx
    rcx = v9798;

    // 0x1426afa5a: sub rsi, rdx
    rsi = v10042;

    // 0x1426afa5d: mov r8, qword ptr [rbp - 0x18]
    r8 = v8718;

    // 0x1426afa65: add rsi, rcx
    rsi = v10056;

    // 0x1426afa6f: mov r14, qword ptr [rbp - 0x60]
    r14 = v6704;

    // 0x1426afa73: mov rax, r14
    rax = v10097;

    // 0x1426afa97: mov rax, qword ptr [rbp - 0x98]
    rax = v2831;

    // 0x1426afa9e: sub rax, r14
    rax = v10117;

    // 0x1426afaa1: add rdx, rax
    rdx = v10119;

    // 0x1426afaa4: mov r11, qword ptr [rbp - 0x50]
    r11 = v8658;

    // 0x1426afaa8: mov r10, r11
    r10 = v10135;

    // 0x1426afaab: mov rax, qword ptr [rbp - 0x58]
    rax = v8373;

    // 0x1426afab5: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8470;

    // 0x1426afab9: or r10, rsi
    r10 = v10148;

    // 0x1426afac0: mov rbx, r10
    rbx = v10157;

    // 0x1426afac3: or rbx, rdi
    rbx = v10175;

    // 0x1426afac6: or rbx, r8
    rbx = v10177;

    // 0x1426afac9: imul rbx, rdx
    rbx = v10127;

    // 0x1426afacd: add rcx, r14
    rcx = v10097;

    // 0x1426afad0: add rbx, rcx
    rbx = v10191;

    // 0x1426afada: mov rcx, rax
    rcx = v10139;

    // 0x1426afadd: mov r10, rax
    r10 = v10139;

    // 0x1426afae0: imul rcx, r15
    rcx = v9384;

    // 0x1426afaee: imul rax, rcx
    rax = t122;

    // 0x1426afafc: imul rbx, rcx
    rbx = t123;

    // 0x1426afb00: add rax, r15
    rax = t124;

    // 0x1426afb0d: imul rcx, r15
    rcx = t125;

    // 0x1426afb11: add rcx, rbx
    rcx = t126;

    // 0x1426afb18: add rax, rcx
    rax = v10242;

    // 0x1426afb1b: sub rbx, rcx
    rbx = v10238;

    // 0x1426afb1e: mov rcx, rbx
    rcx = v10276;

    // 0x1426afb21: sub rcx, r15
    rcx = t127;

    // 0x1426afb24: mov rdx, r12
    rdx = v9773;

    // 0x1426afb27: mov rsi, r11
    rsi = v10135;

    // 0x1426afb2d: imul rdx, rbx
    rdx = v10276;

    // 0x1426afb31: sub rcx, rdx
    rcx = t128;

    // 0x1426afb34: add rcx, r14
    rcx = v10309;

    // 0x1426afb37: add rax, rdx
    rax = t129;

    // 0x1426afb3a: sub rbx, rdx
    rbx = t130;

    // 0x1426afb41: mov r11, rdi
    r11 = v10050;

    // 0x1426afb44: add rax, rcx
    rax = v10325;

    // 0x1426afb47: mov rdx, rbx
    rdx = v10333;

    // 0x1426afb4a: sub rdx, rcx
    rdx = v10355;

    // 0x1426afb4d: mov rdi, r8
    rdi = v10072;

    // 0x1426afb54: add rdx, rax
    rdx = v10347;

    // 0x1426afb5e: mov rax, qword ptr [rbp - 0x150]
    rax = v8336;

    // 0x1426afb7a: mov r9, qword ptr [rbp - 0xf0]
    r9 = v2964;

    // 0x1426afb81: imul r8, r9
    r8 = t131;

    // 0x1426afba0: imul rdx, r9
    rdx = v10403;

    // 0x1426afbae: mov rax, rdx
    rax = v10454;

    // 0x1426afbb1: imul rax, rsi
    rax = t132;

    // 0x1426afbb5: add rax, r8
    rax = t133;

    // 0x1426afbb8: imul rdx, rcx
    rdx = t134;

    // 0x1426afbc0: imul r8, r9
    r8 = t135;

    // 0x1426afbc4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2859;

    // 0x1426afbd1: add r8, rdx
    r8 = t136;

    // 0x1426afbd4: add r8, r13
    r8 = v10508;

    // 0x1426afbd7: mov rcx, r9
    rcx = v10403;

    // 0x1426afbda: imul rcx, rsi
    rcx = t137;

    // 0x1426afbde: add rcx, rdx
    rcx = t138;

    // 0x1426afbe5: add rax, r8
    rax = v10466;

    // 0x1426afbe8: sub rcx, r8
    rcx = v10530;

    // 0x1426afbef: add rcx, rax
    rcx = v10542;

    // 0x1426afc07: mov r12, qword ptr [rbp - 0x28]
    r12 = v2977;

    // 0x1426afc11: mov rax, qword ptr [rbp - 0x180]
    rax = v8036;

    // 0x1426afc33: mov rax, rcx
    rax = v10616;

    // 0x1426afc3a: add rax, r8
    rax = v10587;

    // 0x1426afc6b: add r8, rcx
    r8 = v10636;

    // 0x1426afc73: add rax, r8
    rax = v10685;

    // 0x1426afc8c: seta r9b
    r9 = t139;

    // 0x1426afcae: setne r9b
    r9 = t139;

    // 0x1426afcc9: sete r9b
    r9 = t140;

    // 0x1426afce7: mov r9, qword ptr [rbp - 0x30]
    r9 = v7273;

    // 0x1426afcfd: sub rcx, r8
    rcx = v10636;

    // 0x1426afd00: add rsi, rcx
    rsi = v10851;

    // 0x1426afd03: add r9, rsi
    r9 = v10844;

    // 0x1426afd06: mov r8, r9
    r8 = v10867;

    // 0x1426afd09: add rsi, qword ptr [rbp - 0x38]
    rsi = v6921;

    // 0x1426afd11: add rdx, rcx
    rdx = v10851;

    // 0x1426afd22: add r9, rcx
    r9 = v10851;

    // 0x1426afd25: mov rcx, r8
    rcx = v10875;

    // 0x1426afd28: imul rcx, qword ptr [rbp - 0x50]
    rcx = v10911;

    // 0x1426afd2d: add rax, rcx
    rax = v10913;

    // 0x1426afd39: mov r13, qword ptr [rbp - 0x20]
    r13 = v8632;

    // 0x1426afd3d: imul rdx, r13
    rdx = v10925;

    // 0x1426afd4f: add rax, rsi
    rax = v10979;

    // 0x1426afd52: sub r9, rsi
    r9 = v10971;

    // 0x1426afd55: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8718;

    // 0x1426afd5d: add r9, rax
    r9 = v10983;

    // 0x1426afd6e: mov r15, qword ptr [rbp - 0xf8]
    r15 = v2990;

    // 0x1426afd75: imul rcx, r15
    rcx = t141;

    // 0x1426afd79: mov rdx, qword ptr [rbp - 0x60]
    rdx = v10434;

    // 0x1426afd7d: imul rdx, r15
    rdx = v11017;

    // 0x1426afd8b: mov rax, rdx
    rax = v11025;

    // 0x1426afd8e: imul rax, r10
    rax = t142;

    // 0x1426afd92: add rax, rcx
    rax = t143;

    // 0x1426afd9f: mov r11, r12
    r11 = v10585;

    // 0x1426afda2: xor r11, r8
    r11 = v11045;

    // 0x1426afda9: mov rcx, r11
    rcx = v11056;

    // 0x1426afdb0: mov r10, r11
    r10 = v11056;

    // 0x1426afdb7: shr r10, cl
    r10 = v11071;

    // 0x1426afdbd: mov r11, r12
    r11 = v10585;

    // 0x1426afdca: xor r11, rbx
    r11 = v11094;

    // 0x1426afdd1: mov rcx, r11
    rcx = v11103;

    // 0x1426afdd8: mov r14, r11
    r14 = v11103;

    // 0x1426afe19: imul rcx, r15
    rcx = t144;

    // 0x1426afe1d: add r8, rcx
    r8 = t145;

    // 0x1426afe20: imul rdx, rsi
    rdx = t146;

    // 0x1426afe2e: add rcx, r8
    rcx = t147;

    // 0x1426afe31: mov rsi, r15
    rsi = v11017;

    // 0x1426afe34: imul rsi, r10
    rsi = t148;

    // 0x1426afe38: add rcx, rdx
    rcx = t149;

    // 0x1426afe3b: add rsi, rdx
    rsi = t150;

    // 0x1426afe3e: imul rcx, r13
    rcx = v11205;

    // 0x1426afe42: add rax, rcx
    rax = t151;

    // 0x1426afe45: sub rsi, rcx
    rsi = t152;

    // 0x1426afe48: or rdi, qword ptr [rbp - 0x10]
    rdi = v8771;

    // 0x1426afe50: add rsi, rax
    rsi = v11225;

    // 0x1426afe5d: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8058;

    // 0x1426afe81: add rdx, rax
    rdx = v11271;

    // 0x1426afe84: sub rsi, rax
    rsi = v11287;

    // 0x1426afe8b: mov rax, qword ptr [rbp - 0xe0]
    rax = v3030;

    // 0x1426afe92: lea r11, [rsi + rax]
    r11 = v11318;

    // 0x1426afe96: mov rax, qword ptr [rbp - 0x70]
    rax = v10157;

    // 0x1426afe9a: imul rax, r11
    rax = v11320;

    // 0x1426afea2: add rdx, rax
    rdx = v11324;

    // 0x1426afea9: mov rax, qword ptr [rbp - 0x68]
    rax = v6659;

    // 0x1426afead: mov r14, rax
    r14 = v11358;

    // 0x1426afeb4: mov r8, qword ptr [rbp - 0x198]
    r8 = v6454;

    // 0x1426afebb: mov rcx, r8
    rcx = v11369;

    // 0x1426afec6: mov rdx, rax
    rdx = v11358;

    // 0x1426afecd: mov r12, r8
    r12 = v11369;

    // 0x1426afefc: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v7536;

    // 0x1426aff03: mov r15, qword ptr [rbp - 0xb8]
    r15 = v7662;

    // 0x1426aff5a: mov r13, qword ptr [rbp - 0x30]
    r13 = v11373;

    // 0x1426affa7: mov rax, qword ptr [rbp - 0x68]
    rax = v6659;

    // 0x1426affbf: mov r8, rax
    r8 = v11759;

    // 0x1426b0009: or r10, rdi
    r10 = v11928;

    // 0x1426b0021: or r10, rcx
    r10 = v11953;

    // 0x1426b002e: mov rdi, r10
    rdi = v11960;

    // 0x1426b0031: xor rdi, rsi
    rdi = v11967;

    // 0x1426b0038: mov rcx, rdi
    rcx = v11978;

    // 0x1426b003f: mov rdx, rdi
    rdx = v11978;

    // 0x1426b0060: mov rdi, r10
    rdi = v11960;

    // 0x1426b0063: xor rdi, rsi
    rdi = v12034;

    // 0x1426b006a: mov rcx, rdi
    rcx = v12045;

    // 0x1426b0071: mov rax, rdi
    rax = v12045;

    // 0x1426b008f: mov r8, r10
    r8 = v11960;

    // 0x1426b0092: xor r8, rdi
    r8 = v12092;

    // 0x1426b0099: mov rcx, r8
    rcx = v12103;

    // 0x1426b00a0: mov rsi, r8
    rsi = v12103;

    // 0x1426b00cb: xor r10, rdx
    r10 = v12159;

    // 0x1426b00d2: mov rcx, r10
    rcx = v12168;

    // 0x1426b00d9: mov rdi, r10
    rdi = v12168;

    // 0x1426b011c: mov rsi, qword ptr [rbp - 0x128]
    rsi = v2673;

    // 0x1426b0123: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8852;

    // 0x1426b012a: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v9363;

    // 0x1426b0135: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v10078;

    // 0x1426b0140: mov rcx, qword ptr [rbp - 0x98]
    rcx = v10203;

    // 0x1426b014b: mov rcx, qword ptr [rbp - 0x90]
    rcx = v10371;

    // 0x1426b0159: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v10562;

    // 0x1426b016e: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v11252;

    // 0x1426b017f: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3030;

    // 0x1426b0186: and rcx, 0xffffffffffffff00
    rcx = t153;

    // 0x1426b018d: add rcx, qword ptr [rbp - 0x38]
    rcx = v12385;

    // 0x1426b019b: mov rdx, qword ptr [rbp - 0x70]
    rdx = v11324;

    // 0x1426b019f: sub rcx, rdx
    rcx = t154;

    // 0x1426b01a6: add rcx, rax
    rcx = t155;

    // 0x1426b01a9: sub r11, rdx
    r11 = t156;

    // 0x1426b01ac: mov r15, qword ptr [rbp - 0x10]
    r15 = v8771;

    // 0x1426b01b4: mov rax, qword ptr [rbp - 0x28]
    rax = v11339;

    // 0x1426b01b8: add rax, rcx
    rax = v12457;

    // 0x1426b01bb: sub r11, rcx
    r11 = v12443;

    // 0x1426b01c3: add r11, rax
    r11 = v12459;

    // 0x1426b01d7: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2859;

    // 0x1426b0205: mov r12, qword ptr [rbp - 0x1a8]
    r12 = v3043;

    // 0x1426b020c: xor rax, r12
    rax = t157;

    // 0x1426b020f: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3056;

    // 0x1426b0216: sub rcx, rax
    rcx = t158;

    // 0x1426b0219: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v8888;

    // 0x1426b0220: imul rdx, rcx
    rdx = v12549;

    // 0x1426b0224: mov r8, rcx
    r8 = v12549;

    // 0x1426b0227: add rax, rdx
    rax = t159;

    // 0x1426b022a: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2857;

    // 0x1426b0231: sub rcx, rax
    rcx = t160;

    // 0x1426b0234: add rsi, rcx
    rsi = t161;

    // 0x1426b0237: mov r10, qword ptr [rbp - 0x50]
    r10 = v8658;

    // 0x1426b023b: imul rsi, r10
    rsi = v12583;

    // 0x1426b023f: add rdx, rsi
    rdx = t162;

    // 0x1426b0242: mov r9, rsi
    r9 = v12593;

    // 0x1426b0249: sub r8, rdx
    r8 = t163;

    // 0x1426b024c: mov rbx, r8
    rbx = v12618;

    // 0x1426b026d: mov r8, qword ptr [rbp - 0x78]
    r8 = v8058;

    // 0x1426b0275: mov rdi, qword ptr [rbp - 0x130]
    rdi = v2947;

    // 0x1426b027c: add rdx, rdi
    rdx = v12656;

    // 0x1426b027f: sub rdi, rax
    rdi = t164;

    // 0x1426b0282: add rdi, rsi
    rdi = t165;

    // 0x1426b0285: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8632;

    // 0x1426b0289: imul rbx, rcx
    rbx = v12626;

    // 0x1426b028d: sub rdi, r9
    rdi = t166;

    // 0x1426b0290: sub rdi, rbx
    rdi = t167;

    // 0x1426b029d: add r14, rdi
    r14 = t168;

    // 0x1426b02b8: add rsi, rdi
    rsi = v12720;

    // 0x1426b02bb: imul rsi, qword ptr [rbp - 0x58]
    rsi = v12722;

    // 0x1426b02d5: sub rdi, r8
    rdi = v12734;

    // 0x1426b02e5: imul r9, r10
    r9 = v12766;

    // 0x1426b02fd: imul r10, rcx
    r10 = v12792;

    // 0x1426b0315: mov rcx, r12
    rcx = v12538;

    // 0x1426b032a: add r12, rcx
    r12 = v12826;

    // 0x1426b0337: imul r13, rcx
    r13 = t169;

    // 0x1426b0349: add rcx, r13
    rcx = v12848;

    // 0x1426b034c: mov r15, qword ptr [rbp - 0x18]
    r15 = v8718;

    // 0x1426b0354: add rcx, r12
    rcx = v12838;

    // 0x1426b0357: mov r12, qword ptr [rbp - 0x128]
    r12 = v2673;

    // 0x1426b0366: mov rcx, qword ptr [rbp - 0x28]
    rcx = v12593;

    // 0x1426b036a: add rax, rcx
    rax = t170;

    // 0x1426b036d: add rax, rbx
    rax = t171;

    // 0x1426b0370: mov rcx, qword ptr [rbp - 0x100]
    rcx = v12618;

    // 0x1426b0377: sub rcx, rbx
    rcx = t172;

    // 0x1426b037a: add rax, r14
    rax = v12903;

    // 0x1426b037d: sub rcx, r14
    rcx = v12913;

    // 0x1426b0384: add rcx, rax
    rcx = v12921;

    // 0x1426b0399: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v7921;

    // 0x1426b03a3: imul rax, qword ptr [rbp - 0x58]
    rax = v12964;

    // 0x1426b03ab: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v8488;

    // 0x1426b03c7: add rcx, rax
    rcx = v12976;

    // 0x1426b03ca: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v8610;

    // 0x1426b03e1: imul rax, qword ptr [rbp - 0x20]
    rax = v13028;

    // 0x1426b040e: add rbx, rcx
    rbx = v13068;

    // 0x1426b0419: sub rdi, r11
    rdi = v12804;

    // 0x1426b0430: add rdx, r8
    rdx = v13121;

    // 0x1426b0439: add rdx, r11
    rdx = v13145;

    // 0x1426b043c: add rdx, rax
    rdx = v13153;

    // 0x1426b0457: pop rbp
    rbp = v2057;

    // 0x1414ddde4: mov rbp, rsp
    rbp = v13200;

    // 0x1414dddee: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1414dddf6: mov rdx, qword ptr [r12 + 0x158]
    rdx = v12872;

    // 0x1414dddfe: mov r15, qword ptr [r12 + 0x198]
    r15 = v13080;

    // 0x1414dde40: mov r8, rsi
    r8 = v13284;

    // 0x1414dde4e: mov rcx, rsi
    rcx = v13299;

    // 0x1414dde51: mov r13, rsi
    r13 = v13299;

    // 0x1414dde54: mov rsi, rdi
    rsi = v13222;

    // 0x1414dde6a: imul rdi, r8
    rdi = v13325;

    // 0x1414dde71: mov r14, rsi
    r14 = v13305;

    // 0x1414dde82: mov r9, rdx
    r9 = v13224;

    // 0x1414dde85: xor r9, r8
    r9 = t173;

    // 0x1414dde88: imul r9, r8
    r9 = t174;

    // 0x1414dde8c: mov rcx, r9
    rcx = v13369;

    // 0x1414dde8f: shr rcx, 0x3c
    rcx = t175;

    // 0x1414dde93: mov rsi, r9
    rsi = v13369;

    // 0x1414dde96: shr rsi, 0x20
    rsi = t176;

    // 0x1414dde9a: shr rsi, cl
    rsi = t177;

    // 0x1414ddea0: xor rsi, r9
    rsi = t178;

    // 0x1414ddea3: imul rsi, r8
    rsi = t179;

    // 0x1414ddeb1: mov r8, rdx
    r8 = v13224;

    // 0x1414ddeb4: xor r8, rdi
    r8 = t180;

    // 0x1414ddeb7: imul r8, rdi
    r8 = t181;

    // 0x1414ddebb: mov rcx, r8
    rcx = v13428;

    // 0x1414ddebe: shr rcx, 0x3c
    rcx = t182;

    // 0x1414ddec2: mov r9, r8
    r9 = v13428;

    // 0x1414ddec5: shr r9, 0x20
    r9 = t183;

    // 0x1414ddec9: shr r9, cl
    r9 = t184;

    // 0x1414ddecc: xor r9, r8
    r9 = t185;

    // 0x1414ddecf: imul r9, rdi
    r9 = t186;

    // 0x1414dded3: xor r9, rsi
    r9 = t187;

    // 0x1414ddee0: add rdi, r9
    rdi = t188;

    // 0x1414ddeed: mov r10, rdx
    r10 = v13224;

    // 0x1414ddef0: xor r10, r9
    r10 = t189;

    // 0x1414ddef3: imul r10, r9
    r10 = t190;

    // 0x1414ddef7: mov rcx, r10
    rcx = v13496;

    // 0x1414ddefa: shr rcx, 0x3c
    rcx = t191;

    // 0x1414ddefe: mov r8, r10
    r8 = v13496;

    // 0x1414ddf01: shr r8, 0x20
    r8 = t192;

    // 0x1414ddf05: shr r8, cl
    r8 = t193;

    // 0x1414ddf08: xor r8, r10
    r8 = t194;

    // 0x1414ddf0b: imul r8, r9
    r8 = t195;

    // 0x1414ddf0f: xor r8, rsi
    r8 = t196;

    // 0x1414ddf1c: mov r10, rdx
    r10 = v13224;

    // 0x1414ddf1f: xor r10, r9
    r10 = t197;

    // 0x1414ddf22: imul r10, r9
    r10 = t198;

    // 0x1414ddf26: mov rcx, r10
    rcx = v13554;

    // 0x1414ddf29: shr rcx, 0x3c
    rcx = t199;

    // 0x1414ddf2d: mov r11, r10
    r11 = v13554;

    // 0x1414ddf30: shr r11, 0x20
    r11 = t200;

    // 0x1414ddf34: shr r11, cl
    r11 = t201;

    // 0x1414ddf41: xor rcx, r8
    rcx = t202;

    // 0x1414ddf44: xor r11, r10
    r11 = t203;

    // 0x1414ddf47: imul r11, r9
    r11 = t204;

    // 0x1414ddf4b: xor r11, rsi
    r11 = t205;

    // 0x1414ddf58: xor r9, r11
    r9 = t206;

    // 0x1414ddf6d: or r9, rcx
    r9 = t207;

    // 0x1414ddf70: sete r8b
    r8 = t208;

    // 0x1414ddf7e: xor rdx, r9
    rdx = t209;

    // 0x1414ddf81: imul rdx, r9
    rdx = t210;

    // 0x1414ddf85: mov rcx, rdx
    rcx = v13661;

    // 0x1414ddf88: shr rcx, 0x3c
    rcx = t211;

    // 0x1414ddf8c: mov r10, rdx
    r10 = v13661;

    // 0x1414ddf8f: shr r10, 0x20
    r10 = t212;

    // 0x1414ddf93: shr r10, cl
    r10 = t213;

    // 0x1414ddf96: xor r10, rdx
    r10 = t214;

    // 0x1414ddf99: imul r10, r9
    r10 = t215;

    // 0x1414ddf9d: xor r10, rsi
    r10 = t216;

    // 0x1414ddfb4: mov rcx, qword ptr [r12 + 8]
    rcx = v12292;

    // 0x1414ddfc2: sete dl
    rdx = t217;

    // 0x1414ddfc5: and edx, r8d
    rdx = t218;

    // 0x1414ddfc8: imul rdx, rdi
    rdx = t219;

    // 0x1414ddfd3: mov rcx, qword ptr [r12]
    rcx = v12279;

    // 0x1414ddfd7: add rcx, rdx
    rcx = t220;

    // 0x1414ddff7: mov r8, rdx
    r8 = v13818;

    // 0x1414ddffa: mov rcx, qword ptr [r12 + 0x30]
    rcx = v12305;

    // 0x1414de003: mov rcx, qword ptr [r12 + 0x48]
    rcx = v12318;

    // 0x1414de00c: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1414de011: mov rcx, qword ptr [r12 + 0x88]
    rcx = v12331;

    // 0x1414de020: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1414de02c: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v12344;

    // 0x1414de03b: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v11005;

    // 0x1414de04a: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v12368;

    // 0x1414de059: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1414de068: mov rcx, qword ptr [r12 + 0x150]
    rcx = v12479;

    // 0x1414de077: mov rcx, qword ptr [r12 + 0x170]
    rcx = v12941;

    // 0x1414de09d: mov rax, rdx
    rax = v13848;

    // 0x1414de0a0: and rax, rsi
    rax = t221;

    // 0x1414de0a3: lea rcx, [rdx + 0x58]
    rcx = t222;

    // 0x1414de0a7: and rcx, rsi
    rcx = t223;

    // 0x1414de0aa: mov rdi, rdx
    rdi = v13848;

    // 0x1414de0ad: mov r9, rdx
    r9 = v13848;

    // 0x1414de0b4: shr rdi, 0x24
    rdi = t224;

    // 0x1414de0bb: mov edx, edi
    rdx = t225;

    // 0x1414de0bd: adc edx, 0
    rdx = t226;

    // 0x1414de0c0: shl rdx, 0x24
    rdx = t227;

    // 0x1414de0c4: sub rcx, r13
    rcx = t228;

    // 0x1414de0c7: add rcx, rdx
    rcx = t229;

    // 0x1414de0ee: imul rcx, r8
    rcx = v14040;

    // 0x1414de0f2: mov r12, r8
    r12 = v13820;

    // 0x1414de0f9: imul r14, qword ptr [rbp - 0x20]
    r14 = v14086;

    // 0x1414de0fe: lea rdx, [r9 + 0x48]
    rdx = t230;

    // 0x1414de102: and rdx, rsi
    rdx = t231;

    // 0x1414de10d: mov r8d, edi
    r8 = t232;

    // 0x1414de110: adc r8d, 0
    r8 = t233;

    // 0x1414de114: shl r8, 0x24
    r8 = t234;

    // 0x1414de122: mov r10, rsi
    r10 = v14132;

    // 0x1414de125: xor r10, r9
    r10 = v14153;

    // 0x1414de12c: mov rcx, r10
    rcx = v14164;

    // 0x1414de133: mov rax, r10
    rax = v14164;

    // 0x1414de13d: or r8, rdx
    r8 = t235;

    // 0x1414de151: mov r10, rsi
    r10 = v14132;

    // 0x1414de154: xor r10, r9
    r10 = v14211;

    // 0x1414de15b: mov rcx, r10
    rcx = v14222;

    // 0x1414de162: mov rdx, r10
    rdx = v14222;

    // 0x1414de169: shr rdx, cl
    rdx = v14237;

    // 0x1414de18d: mov r11, rsi
    r11 = v14132;

    // 0x1414de190: xor r11, r10
    r11 = v14278;

    // 0x1414de197: mov rcx, r11
    rcx = v14289;

    // 0x1414de19e: mov rax, r11
    rax = v14289;

    // 0x1414de1bc: mov r11, rsi
    r11 = v14132;

    // 0x1414de1bf: xor r11, r10
    r11 = v14336;

    // 0x1414de1c6: mov rcx, r11
    rcx = v14347;

    // 0x1414de1cd: mov rbx, r11
    rbx = v14347;

    // 0x1414de205: mov rcx, r13
    rcx = v14419;

    // 0x1414de208: sub rcx, r8
    rcx = t236;

    // 0x1414de289: sub r8, rdx
    r8 = t237;

    // 0x1414de28c: sub r8, r14
    r8 = t238;

    // 0x1414de28f: add r8, rcx
    r8 = v14651;

    // 0x1414de296: mov r14, rdx
    r14 = v14641;

    // 0x1414de299: imul r8, r12
    r8 = v14659;

    // 0x1414de2ab: mov rsi, qword ptr [rbp - 0x30]
    rsi = v13226;

    // 0x1414de2b2: mov r12, r13
    r12 = v14419;

    // 0x1414de2b5: mov r13, qword ptr [rbp - 0x80]
    r13 = v13863;

    // 0x1414de2bc: mov rax, r12
    rax = v14692;

    // 0x1414de2cc: mov rbx, rdx
    rbx = v14675;

    // 0x1414de2cf: xor rbx, r11
    rbx = v14710;

    // 0x1414de2d6: mov rcx, rbx
    rcx = v14721;

    // 0x1414de2dd: mov r9, rbx
    r9 = v14721;

    // 0x1414de305: mov rbx, rdx
    rbx = v14675;

    // 0x1414de308: xor rbx, r11
    rbx = v14771;

    // 0x1414de30f: mov rcx, rbx
    rcx = v14782;

    // 0x1414de316: mov rax, rbx
    rax = v14782;

    // 0x1414de334: mov rbx, rdx
    rbx = v14675;

    // 0x1414de337: xor rbx, r11
    rbx = v14829;

    // 0x1414de33e: mov rcx, rbx
    rcx = v14840;

    // 0x1414de345: mov r15, rbx
    r15 = v14840;

    // 0x1414de380: mov rbx, rdx
    rbx = v14675;

    // 0x1414de383: xor rbx, r11
    rbx = v14912;

    // 0x1414de38a: mov rcx, rbx
    rcx = v14923;

    // 0x1414de391: mov r15, rbx
    r15 = v14923;

    // 0x1414de3b8: mov rax, rdx
    rax = v14675;

    // 0x1414de3bf: mov rcx, rdx
    rcx = v14675;

    // 0x1414de400: mov rax, rdx
    rax = v14675;

    // 0x1414de407: mov rdx, rsi
    rdx = v14679;

    // 0x1414de41c: mov rcx, r13
    rcx = v14690;

    // 0x1414de41f: mov r13, r14
    r13 = v14669;

    // 0x1414de454: add r9, r10
    r9 = v15163;

    // 0x1414de45e: mov r14, qword ptr [rbp - 0x20]
    r14 = v13284;

    // 0x1414de462: imul r9, r14
    r9 = v15223;

    // 0x1414de466: mov r10, qword ptr [rbp - 0x78]
    r10 = v13848;

    // 0x1414de46a: lea rax, [r10 + 0x38]
    rax = t239;

    // 0x1414de478: and rax, rdx
    rax = t240;

    // 0x1414de47f: mov r8d, edi
    r8 = t241;

    // 0x1414de482: adc r8d, 0
    r8 = t242;

    // 0x1414de486: shl r8, 0x24
    r8 = t243;

    // 0x1414de48a: or r8, rax
    r8 = t244;

    // 0x1414de494: mov rax, rsi
    rax = v15297;

    // 0x1414de497: sub rax, r8
    rax = t245;

    // 0x1414de49a: mov r11, r13
    r11 = v15143;

    // 0x1414de49d: sub r8, r13
    r8 = t246;

    // 0x1414de4a0: mov rbx, qword ptr [rbp - 0x28]
    rbx = v14624;

    // 0x1414de4a8: add rax, r8
    rax = v15311;

    // 0x1414de4ab: sub rax, r9
    rax = t247;

    // 0x1414de4b2: mov r13, qword ptr [rbp - 0x18]
    r13 = v13820;

    // 0x1414de4b6: imul rax, r13
    rax = v15333;

    // 0x1414de4c5: lea rax, [r10 + 0x40]
    rax = t248;

    // 0x1414de4c9: and rax, rdx
    rax = t249;

    // 0x1414de4d0: adc edi, 0
    rdi = t250;

    // 0x1414de4d3: shl rdi, 0x24
    rdi = t251;

    // 0x1414de4d7: or rdi, rax
    rdi = t252;

    // 0x1414de4da: mov r9, rsi
    r9 = v15297;

    // 0x1414de4dd: mov rdx, rsi
    rdx = v15297;

    // 0x1414de4e0: sub r9, rdi
    r9 = t253;

    // 0x1414de4e3: sub rdi, r11
    rdi = t254;

    // 0x1414de4ea: add r9, rdi
    r9 = v15414;

    // 0x1414de4f7: mov r10, qword ptr [rbp - 0x30]
    r10 = v13226;

    // 0x1414de522: add rsi, rdi
    rsi = v15473;

    // 0x1414de532: mov rax, rdx
    rax = v15404;

    // 0x1414de551: imul r9, r13
    r9 = v15426;

    // 0x1414de559: imul rsi, r14
    rsi = v15485;

    // 0x1414de572: mov rdx, qword ptr [rbp - 0x70]
    rdx = v14675;

    // 0x1414de576: mov rcx, rdx
    rcx = v15599;

    // 0x1414de58d: mov r15, qword ptr [rbp - 0xa0]
    r15 = v15349;

    // 0x1414de594: mov rcx, r15
    rcx = v15623;

    // 0x1414de5a4: mov rcx, rdx
    rcx = v15599;

    // 0x1414de5a7: sub rcx, r15
    rcx = v15653;

    // 0x1414de5aa: mov r9, rcx
    r9 = v15655;

    // 0x1414de5ba: mov rdx, rcx
    rdx = v15655;

    // 0x1414de5fe: mov r13, rcx
    r13 = v15776;

    // 0x1414de6ca: mov r12, r11
    r12 = v16066;

    // 0x1414de6cd: xor r12, rax
    r12 = v16117;

    // 0x1414de6d4: mov rcx, r12
    rcx = v16128;

    // 0x1414de6db: mov r9, r12
    r9 = v16128;

    // 0x1414de6f9: mov r15, r11
    r15 = v16066;

    // 0x1414de6fc: xor r15, rax
    r15 = v16175;

    // 0x1414de703: mov rcx, r15
    rcx = v16186;

    // 0x1414de70a: mov r12, r15
    r12 = v16186;

    // 0x1414de735: mov r12, r11
    r12 = v16066;

    // 0x1414de738: xor r12, r15
    r12 = v16242;

    // 0x1414de73f: mov rcx, r12
    rcx = v16253;

    // 0x1414de746: mov r13, r12
    r13 = v16253;

    // 0x1414de771: xor r11, r12
    r11 = v16309;

    // 0x1414de778: mov rcx, r11
    rcx = v16318;

    // 0x1414de77f: mov r13, r11
    r13 = v16318;

    // 0x1414de7d6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v15533;

    // 0x1414de7de: add rcx, rdx
    rcx = v16408;

    // 0x1414de7e1: mov r15, rcx
    r15 = v16465;

    // 0x1414de7ee: mov rbx, qword ptr [rbp - 0x30]
    rbx = v13226;

    // 0x1414de7f5: mov r9, qword ptr [rbp - 0x40]
    r9 = v15504;

    // 0x1414de7f9: mov rcx, r9
    rcx = v16486;

    // 0x1414de829: mov r8, qword ptr [rbp - 0x98]
    r8 = v15206;

    // 0x1414de834: add rcx, rdi
    rcx = v16527;

    // 0x1414de858: mov r10, qword ptr [rbp - 0x20]
    r10 = v13284;

    // 0x1414de85c: imul rcx, r10
    rcx = v16541;

    // 0x1414de873: add rax, rdi
    rax = v16604;

    // 0x1414de87d: mov r13, qword ptr [rbp - 0x18]
    r13 = v13820;

    // 0x1414de881: imul rax, r13
    rax = v16612;

    // 0x1414de8b6: mov rax, qword ptr [rbp - 0x80]
    rax = v13863;

    // 0x1414de8d0: imul rcx, r10
    rcx = v16699;

    // 0x1414de8f4: mov r11, rdx
    r11 = v16756;

    // 0x1414de8f7: imul rax, r13
    rax = v16738;

    // 0x1414de905: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v13889;

    // 0x1414de90c: mov rsi, rdi
    rsi = v16772;

    // 0x1414de90f: xor rsi, rdx
    rsi = v16770;

    // 0x1414de916: mov rcx, rsi
    rcx = v16783;

    // 0x1414de91d: mov r9, rsi
    r9 = v16783;

    // 0x1414de942: mov rdx, rdi
    rdx = v16772;

    // 0x1414de945: mov r12, rdi
    r12 = v16772;

    // 0x1414de948: xor rdx, rax
    rdx = v16842;

    // 0x1414de94f: mov rcx, rdx
    rcx = v16855;

    // 0x1414de956: mov rsi, rdx
    rsi = v16855;

    // 0x1414de967: imul r15, r13
    r15 = v16473;

    // 0x1414de971: mov rdx, r10
    rdx = v16580;

    // 0x1414de97a: mov rax, qword ptr [rbp - 0xb0]
    rax = v13754;

    // 0x1414de981: mov r10, rax
    r10 = v16932;

    // 0x1414de984: neg r10
    r10 = t255;

    // 0x1414de998: sub rdi, rax
    rdi = t256;

    // 0x1414de99b: mov r11, rax
    r11 = v16932;

    // 0x1414de99e: add rdi, 0x8b061
    rdi = t257;

    // 0x1414de9a5: imul rdi, rcx
    rdi = v16967;

    // 0x1414de9a9: sub r10, rdi
    r10 = t258;

    // 0x1414de9b6: add rbx, r10
    rbx = t259;

    // 0x1414de9ef: mov r9, r12
    r9 = v16846;

    // 0x1414de9f2: xor r9, r8
    r9 = v17059;

    // 0x1414de9f9: mov rcx, r9
    rcx = v17070;

    // 0x1414dea00: mov r15, r9
    r15 = v17070;

    // 0x1414dea41: mov rdx, r12
    rdx = v16846;

    // 0x1414dea44: mov r15, r12
    r15 = v16846;

    // 0x1414dea47: xor r15, r8
    r15 = v17162;

    // 0x1414dea4e: mov rcx, r15
    rcx = v17175;

    // 0x1414dea55: mov r13, r15
    r13 = v17175;

    // 0x1414dea5c: shr r13, cl
    r13 = v17190;

    // 0x1414dea91: mov r12, rcx
    r12 = v17258;

    // 0x1414dea9e: mov r8, rdx
    r8 = v17164;

    // 0x1414deaa1: xor r8, rax
    r8 = v17267;

    // 0x1414deaa8: mov rcx, r8
    rcx = v17278;

    // 0x1414deaaf: mov rdx, r8
    rdx = v17278;

    // 0x1414deac3: sub rdx, r11
    rdx = t260;

    // 0x1414deacd: mov rax, rdx
    rax = v17325;

    // 0x1414dead0: sub rax, rdi
    rax = t261;

    // 0x1414dead3: sub rax, rbx
    rax = v17346;

    // 0x1414deae0: add r9, rax
    r9 = t262;

    // 0x1414deaed: mov r13, qword ptr [rbp - 0x130]
    r13 = v13850;

    // 0x1414deaf4: mov rsi, r13
    rsi = v17374;

    // 0x1414deaf7: xor rsi, r11
    rsi = t263;

    // 0x1414deafa: imul rsi, r11
    rsi = t264;

    // 0x1414deafe: mov rcx, rsi
    rcx = v17385;

    // 0x1414deb01: shr rcx, 0x3c
    rcx = t265;

    // 0x1414deb05: mov r15, rsi
    r15 = v17385;

    // 0x1414deb08: shr r15, 0x20
    r15 = t266;

    // 0x1414deb0c: shr r15, cl
    r15 = t267;

    // 0x1414deb19: mov rdx, r13
    rdx = v17374;

    // 0x1414deb1c: xor rdx, r8
    rdx = t268;

    // 0x1414deb1f: imul rdx, r8
    rdx = t269;

    // 0x1414deb23: mov rcx, rdx
    rcx = v17425;

    // 0x1414deb26: shr rcx, 0x3c
    rcx = t270;

    // 0x1414deb2a: mov rax, rdx
    rax = v17425;

    // 0x1414deb2d: shr rax, 0x20
    rax = t271;

    // 0x1414deb31: shr rax, cl
    rax = t272;

    // 0x1414deb34: xor r15, rsi
    r15 = t273;

    // 0x1414deb37: imul r15, r11
    r15 = t274;

    // 0x1414deb3b: xor rax, rdx
    rax = t275;

    // 0x1414deb3e: imul rax, r8
    rax = t276;

    // 0x1414deb42: xor rax, r15
    rax = t277;

    // 0x1414deb4f: xor rsi, rax
    rsi = t278;

    // 0x1414deb5c: mov rdx, r13
    rdx = v17374;

    // 0x1414deb5f: xor rdx, rax
    rdx = t279;

    // 0x1414deb62: imul rdx, rax
    rdx = t280;

    // 0x1414deb66: mov rcx, rdx
    rcx = v17503;

    // 0x1414deb69: shr rcx, 0x3c
    rcx = t281;

    // 0x1414deb6d: mov r8, rdx
    r8 = v17503;

    // 0x1414deb70: shr r8, 0x20
    r8 = t282;

    // 0x1414deb74: shr r8, cl
    r8 = t283;

    // 0x1414deb77: xor r8, rdx
    r8 = t284;

    // 0x1414deb7a: imul r8, rax
    r8 = t285;

    // 0x1414deb7e: xor r8, r15
    r8 = t286;

    // 0x1414deb8b: xor rax, r8
    rax = t287;

    // 0x1414deb98: mov r8, r13
    r8 = v17374;

    // 0x1414deb9b: xor r8, rdx
    r8 = t288;

    // 0x1414deb9e: imul r8, rdx
    r8 = t289;

    // 0x1414deba2: mov rcx, r8
    rcx = v17570;

    // 0x1414deba5: shr rcx, 0x3c
    rcx = t290;

    // 0x1414deba9: mov r11, r8
    r11 = v17570;

    // 0x1414debac: shr r11, 0x20
    r11 = t291;

    // 0x1414debb0: shr r11, cl
    r11 = t292;

    // 0x1414debb3: or rax, rsi
    rax = t293;

    // 0x1414debb6: xor r11, r8
    r11 = t294;

    // 0x1414debb9: imul r11, rdx
    r11 = t295;

    // 0x1414debbd: xor r11, r15
    r11 = t296;

    // 0x1414debca: xor rcx, r11
    rcx = t297;

    // 0x1414debcd: mov r11, r12
    r11 = v17265;

    // 0x1414debd8: or rcx, rax
    rcx = t298;

    // 0x1414debdb: mov rax, qword ptr [rbp - 0x48]
    rax = v15562;

    // 0x1414debdf: mov rcx, qword ptr [rbp - 0x10]
    rcx = v16895;

    // 0x1414debf3: setne cl
    rcx = t299;

    // 0x1414debf6: mov rax, qword ptr [rbp - 0x18]
    rax = v13820;

    // 0x1414debfa: and ecx, eax
    rcx = t300;

    // 0x1414debfc: mov r15, rcx
    r15 = v17681;

    // 0x1414dec02: mov rsi, qword ptr [rbp - 0x28]
    rsi = v14624;

    // 0x1414dec09: sub r10, rbx
    r10 = v16979;

    // 0x1414dec0c: sub r10, r9
    r10 = v17706;

    // 0x1414dec19: add rax, r10
    rax = t301;

    // 0x1414dec1c: imul rax, rcx
    rax = t302;

    // 0x1414dec20: sub r10, rax
    r10 = t303;

    // 0x1414dec2d: add rcx, r10
    rcx = t304;

    // 0x1414dec38: mov r14, rdx
    r14 = v17754;

    // 0x1414dec3b: sub r10, rcx
    r10 = v17736;

    // 0x1414dec48: add rdx, r10
    rdx = t305;

    // 0x1414dec4b: add rdi, qword ptr [rbp - 0xc8]
    rdi = t306;

    // 0x1414dec52: add rdi, rbx
    rdi = v17780;

    // 0x1414dec55: add rdi, r9
    rdi = v17788;

    // 0x1414dec58: add rdi, rax
    rdi = t307;

    // 0x1414dec5b: add rdi, rcx
    rdi = v17804;

    // 0x1414dec68: add rax, rdi
    rax = t308;

    // 0x1414dec73: mov r9, rcx
    r9 = v17830;

    // 0x1414dec76: add rax, rdx
    rax = v17822;

    // 0x1414dec87: mov rcx, qword ptr [rbp - 0x58]
    rcx = v13729;

    // 0x1414dec8b: imul rax, rcx
    rax = t309;

    // 0x1414dec99: mov rdx, rcx
    rdx = v17859;

    // 0x1414dec9c: imul rdx, r12
    rdx = t310;

    // 0x1414deca3: imul r12, rcx
    r12 = t311;

    // 0x1414deca7: mov rcx, qword ptr [rbp - 0x30]
    rcx = v13226;

    // 0x1414decb1: mov r10, qword ptr [rbp - 0xa0]
    r10 = v15349;

    // 0x1414decb8: mov rsi, r10
    rsi = v17901;

    // 0x1414decbe: add rsi, rdx
    rsi = v17869;

    // 0x1414decc1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v16914;

    // 0x1414decc5: imul rsi, rdi
    rsi = v17912;

    // 0x1414decc9: add rax, rsi
    rax = t312;

    // 0x1414deccc: sub r12, rsi
    r12 = t313;

    // 0x1414deccf: add rdx, r8
    rdx = v17869;

    // 0x1414decd2: sub rdx, rsi
    rdx = t314;

    // 0x1414decd5: mov rsi, qword ptr [rbp - 0x50]
    rsi = v17006;

    // 0x1414decd9: or rsi, r11
    rsi = v17633;

    // 0x1414decdc: mov rcx, rsi
    rcx = v17960;

    // 0x1414decdf: mov r8, rsi
    r8 = v17960;

    // 0x1414decea: add rax, rcx
    rax = v17926;

    // 0x1414deced: sub rdx, rcx
    rdx = v17950;

    // 0x1414decf0: sub r12, rcx
    r12 = v17934;

    // 0x1414decf3: imul rdx, r15
    rdx = t315;

    // 0x1414decf7: add rax, rdx
    rax = t316;

    // 0x1414decfa: sub r12, rdx
    r12 = t317;

    // 0x1414decfd: mov rcx, r14
    rcx = v17760;

    // 0x1414ded00: or rcx, r9
    rcx = v17836;

    // 0x1414ded0b: add r12, rax
    r12 = v18014;

    // 0x1414ded18: mov rdx, qword ptr [rbp - 0x60]
    rdx = v13822;

    // 0x1414ded1c: imul rax, rdx
    rax = t318;

    // 0x1414ded2a: mov rcx, rdx
    rcx = v18064;

    // 0x1414ded2d: imul rcx, rbx
    rcx = t319;

    // 0x1414ded34: imul rbx, rdx
    rbx = t320;

    // 0x1414ded38: add rcx, qword ptr [rbp - 0xb8]
    rcx = t321;

    // 0x1414ded3f: imul rcx, rdi
    rcx = v18089;

    // 0x1414ded43: mov r11, rdi
    r11 = v17920;

    // 0x1414ded46: add rax, rcx
    rax = t322;

    // 0x1414ded49: sub rbx, rcx
    rbx = t323;

    // 0x1414ded4c: mov rcx, r14
    rcx = v17760;

    // 0x1414ded4f: mov rsi, r14
    rsi = v17760;

    // 0x1414ded52: or rcx, r15
    rcx = v17688;

    // 0x1414ded55: mov r14, r8
    r14 = v17969;

    // 0x1414ded58: or r14, r9
    r14 = v17836;

    // 0x1414ded5b: or r14, rcx
    r14 = v18123;

    // 0x1414ded5e: mov r8, rcx
    r8 = v18123;

    // 0x1414ded68: imul rbx, r14
    rbx = t324;

    // 0x1414ded6c: add rbx, rax
    rbx = t325;

    // 0x1414ded73: mov rdx, qword ptr [rbp - 0x70]
    rdx = v14675;

    // 0x1414ded77: mov rax, rdx
    rax = v18182;

    // 0x1414ded7a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v13835;

    // 0x1414ded81: imul rax, r15
    rax = t326;

    // 0x1414ded85: mov rdi, r15
    rdi = v17688;

    // 0x1414ded9d: sub r15, rax
    r15 = t327;

    // 0x1414deda4: mov rbx, rsi
    rbx = v18121;

    // 0x1414dedab: add r15, rax
    r15 = v18196;

    // 0x1414dedae: add rcx, r15
    rcx = t328;

    // 0x1414dedb1: neg r15
    r15 = t329;

    // 0x1414dedb8: add r15, rcx
    r15 = v18260;

    // 0x1414dedbb: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v17239;

    // 0x1414dedc2: or rcx, qword ptr [rbp - 0xc0]
    rcx = v18288;

    // 0x1414dedc9: mov rax, qword ptr [rbp - 0xe8]
    rax = v17046;

    // 0x1414dedd3: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v17133;

    // 0x1414deddd: or rcx, r9
    rcx = v18308;

    // 0x1414dede4: or rcx, r8
    rcx = t330;

    // 0x1414dedf1: imul rax, rcx
    rax = t331;

    // 0x1414dedff: add rcx, rax
    rcx = t332;

    // 0x1414dee02: mov rsi, qword ptr [rbp - 0x110]
    rsi = v15655;

    // 0x1414dee16: imul rcx, qword ptr [rbp - 0x78]
    rcx = t333;

    // 0x1414dee1f: mov rax, rdx
    rax = v18182;

    // 0x1414dee26: mov rcx, r10
    rcx = v17901;

    // 0x1414dee48: or rax, rsi
    rax = v18360;

    // 0x1414dee59: mov rcx, r13
    rcx = v17374;

    // 0x1414dee5c: sub rax, r13
    rax = t334;

    // 0x1414dee5f: imul rax, rdi
    rax = t335;

    // 0x1414dee63: sub r8, r13
    r8 = t334;

    // 0x1414dee66: sub r8, rax
    r8 = t336;

    // 0x1414dee6d: add r8, rax
    r8 = v18470;

    // 0x1414dee70: add rcx, r8
    rcx = t337;

    // 0x1414dee73: neg r8
    r8 = t338;

    // 0x1414dee7a: add r8, rcx
    r8 = v18502;

    // 0x1414dee7d: mov rax, r14
    rax = v18139;

    // 0x1414dee80: or rax, r11
    rax = t339;

    // 0x1414dee8d: imul rcx, rax
    rcx = t340;

    // 0x1414dee9b: add rax, rcx
    rax = t341;

    // 0x1414dee9e: imul rax, qword ptr [rbp - 0x38]
    rax = t342;

    // 0x1414deeb1: mov rdx, r10
    rdx = v17901;

    // 0x1414deee9: mov rcx, qword ptr [rbp - 0x100]
    rcx = v16642;

    // 0x1414deef0: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v16812;

    // 0x1414def19: or r10, rax
    r10 = v18705;

    // 0x1414def63: or rcx, rax
    rcx = v18853;

    // 0x1414def66: mov r13, qword ptr [rbp - 0xc0]
    r13 = v13254;

    // 0x1414def7e: or r9, r14
    r9 = v18139;

    // 0x1414def81: mov rax, qword ptr [rbp - 0x158]
    rax = v13876;

    // 0x1414def88: sub rax, rcx
    rax = v18896;

    // 0x1414def8b: imul r9, rax
    r9 = t343;

    // 0x1414def8f: add r9, rcx
    r9 = v18906;

    // 0x1414def92: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v13889;

    // 0x1414def99: mov rax, rcx
    rax = v18918;

    // 0x1414defa2: add rax, qword ptr [rbp - 0x150]
    rax = v14132;

    // 0x1414defb7: sub rax, rcx
    rax = v18929;

    // 0x1414defbf: sub r14, rcx
    r14 = v18939;

    // 0x1414defc2: sub r14, rax
    r14 = v18955;

    // 0x1414defca: add r14, rax
    r14 = v18951;

    // 0x1414defcd: add rcx, r14
    rcx = v18975;

    // 0x1414defd3: mov r10, qword ptr [rbp - 0x10]
    r10 = v17836;

    // 0x1414defdb: add r14, rcx
    r14 = v18983;

    // 0x1414defe8: mov rdx, qword ptr [rbp - 0x78]
    rdx = v13848;

    // 0x1414defec: imul rax, rdx
    rax = t344;

    // 0x1414deff0: mov rbx, qword ptr [rbp - 0x160]
    rbx = v13915;

    // 0x1414deff7: sub rdx, rbx
    rdx = t345;

    // 0x1414deffa: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v18123;

    // 0x1414df001: imul rdx, rsi
    rdx = t346;

    // 0x1414df005: or rsi, r10
    rsi = v19031;

    // 0x1414df012: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v13902;

    // 0x1414df019: imul rdi, rcx
    rdi = t347;

    // 0x1414df01d: imul rdi, rsi
    rdi = t348;

    // 0x1414df021: add rdi, rcx
    rdi = t349;

    // 0x1414df024: sub rax, rbx
    rax = t350;

    // 0x1414df027: sub rax, rdx
    rax = t351;

    // 0x1414df02e: add rax, rdx
    rax = v19033;

    // 0x1414df031: add rax, rbx
    rax = t352;

    // 0x1414df034: mov rcx, qword ptr [rbp - 0x98]
    rcx = v15206;

    // 0x1414df043: mov rbx, qword ptr [rbp - 0x168]
    rbx = v13928;

    // 0x1414df04a: mov r10, qword ptr [rbp - 0x70]
    r10 = v14675;

    // 0x1414df04e: sub rbx, r10
    rbx = v19118;

    // 0x1414df061: mov r13, qword ptr [rbp - 0x148]
    r13 = v15556;

    // 0x1414df07d: mov rsi, qword ptr [rbp - 0x138]
    rsi = v15776;

    // 0x1414df096: mov rcx, qword ptr [rbp - 0x140]
    rcx = v12880;

    // 0x1414df09d: mov rdx, qword ptr [rbp - 0x28]
    rdx = v17838;

    // 0x1414df0a8: mov rdx, qword ptr [rbp - 0x60]
    rdx = v18163;

    // 0x1414df0b4: mov rdx, qword ptr [rbp - 0x68]
    rdx = v18367;

    // 0x1414df0c3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v18555;

    // 0x1414df0f3: mov r12, rcx
    r12 = v19210;

    // 0x1414df113: mov r15, r10
    r15 = v19120;

    // 0x1414df116: add r15, r11
    r15 = v19146;

    // 0x1414df123: mov rdi, qword ptr [rbp - 0x170]
    rdi = v13941;

    // 0x1414df12a: mov rdx, rdi
    rdx = v19396;

    // 0x1414df12d: imul rdx, rcx
    rdx = t353;

    // 0x1414df131: mov r9, qword ptr [rbp - 0xf0]
    r9 = v17661;

    // 0x1414df138: add r9, rdx
    r9 = v19400;

    // 0x1414df13b: mov r14, qword ptr [rbp - 0x40]
    r14 = v16914;

    // 0x1414df13f: imul r9, r14
    r9 = v19406;

    // 0x1414df143: sub rdx, r9
    rdx = t354;

    // 0x1414df146: add rdx, rsi
    rdx = t355;

    // 0x1414df149: sub rsi, r15
    rsi = v19371;

    // 0x1414df14c: mov r10, qword ptr [rbp - 0x48]
    r10 = v17688;

    // 0x1414df150: imul rsi, r10
    rsi = t356;

    // 0x1414df154: add r11, rsi
    r11 = v19446;

    // 0x1414df157: mov r8, rbx
    r8 = v19122;

    // 0x1414df15a: sub r8, r11
    r8 = t357;

    // 0x1414df15d: sub rax, r15
    rax = v19380;

    // 0x1414df160: sub rax, rsi
    rax = t358;

    // 0x1414df163: add rsi, r15
    rsi = v19446;

    // 0x1414df166: mov r11, qword ptr [rbp - 0x18]
    r11 = v18121;

    // 0x1414df16e: sub r8, rax
    r8 = v19460;

    // 0x1414df171: add rsi, rax
    rsi = v19484;

    // 0x1414df174: mov rbx, qword ptr [rbp - 0x10]
    rbx = v17836;

    // 0x1414df17c: add rsi, r8
    rsi = v19506;

    // 0x1414df191: imul rax, rdi
    rax = t359;

    // 0x1414df198: imul rcx, rdi
    rcx = t360;

    // 0x1414df19c: add rax, r9
    rax = t361;

    // 0x1414df19f: sub rcx, r9
    rcx = t362;

    // 0x1414df1a2: mov rsi, qword ptr [rbp - 0x58]
    rsi = v17960;

    // 0x1414df1aa: add rax, rsi
    rax = v19556;

    // 0x1414df1ad: sub rdx, rsi
    rdx = v19428;

    // 0x1414df1b0: sub rcx, rsi
    rcx = v19564;

    // 0x1414df1b3: imul rdx, r10
    rdx = t363;

    // 0x1414df1b7: add rax, rdx
    rax = t364;

    // 0x1414df1ba: sub rcx, rdx
    rcx = t365;

    // 0x1414df1c2: add rcx, rax
    rcx = v19606;

    // 0x1414df1d7: sub rax, qword ptr [rbp - 0xb0]
    rax = t366;

    // 0x1414df1de: mov rdi, qword ptr [rbp - 0x50]
    rdi = v17006;

    // 0x1414df1e6: mov rdx, qword ptr [rbp - 0x108]
    rdx = v17325;

    // 0x1414df1ed: sub rdx, rax
    rdx = v19661;

    // 0x1414df1fa: add rcx, rdx
    rcx = t367;

    // 0x1414df1fd: mov r9, qword ptr [rbp - 0x20]
    r9 = v17265;

    // 0x1414df205: mov rsi, qword ptr [rbp - 0x118]
    rsi = v16936;

    // 0x1414df20c: sub rsi, rax
    rsi = v19687;

    // 0x1414df20f: sub rsi, rcx
    rsi = v19689;

    // 0x1414df21c: add rdx, rsi
    rdx = t368;

    // 0x1414df223: sub rsi, rdx
    rsi = v19697;

    // 0x1414df226: mov r8, rsi
    r8 = v19719;

    // 0x1414df233: add rsi, r8
    rsi = t369;

    // 0x1414df236: add rax, qword ptr [rbp - 0xc8]
    rax = v13771;

    // 0x1414df23d: add rax, rcx
    rax = v19739;

    // 0x1414df240: add rax, rdx
    rax = v19747;

    // 0x1414df24d: add rcx, rax
    rcx = t370;

    // 0x1414df254: add rcx, rsi
    rcx = v19765;

    // 0x1414df269: mov r8, r14
    r8 = v19414;

    // 0x1414df26c: imul rax, r14
    rax = v19796;

    // 0x1414df27a: imul r8, rcx
    r8 = v19804;

    // 0x1414df28f: sub r8, rcx
    r8 = v19806;

    // 0x1414df2a3: sub r8, rdx
    r8 = v19824;

    // 0x1414df2b3: imul rsi, r10
    rsi = t371;

    // 0x1414df2b7: sub r8, rsi
    r8 = t372;

    // 0x1414df2c4: add rdi, r8
    rdi = t373;

    // 0x1414df2cb: sub r8, rdi
    r8 = v19868;

    // 0x1414df2ce: mov r9, r8
    r9 = v19890;

    // 0x1414df2db: add r8, r9
    r8 = t374;

    // 0x1414df2e6: add rax, rcx
    rax = v19914;

    // 0x1414df2e9: add rax, rdx
    rax = v19922;

    // 0x1414df2ec: add rax, rsi
    rax = t375;

    // 0x1414df2ef: add rax, rdi
    rax = v19938;

    // 0x1414df2f2: add rax, r8
    rax = v19946;

    // 0x1414df2f5: add rax, qword ptr [rbp - 0x28]
    rax = t376;

    // 0x1414df303: add rcx, rax
    rcx = t377;

    // 0x1414df30d: pop rbp
    rbp = v13195;

    // 0x14039bbd6: mov rsp, r12
    rsp = v19351;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v18054;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v19236;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v18280;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v19260;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v18522;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v18910;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v19005;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v19056;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v19092;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v19520;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12872;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v19626;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v20062;

    // 0x1401b0888: mov rdi, rcx
    rdi = v20006;

    // 0x1401b0895: mov rdx, rcx
    rdx = v20006;

    // 0x1401b0898: imul rdx, rax
    rdx = t378;

    // 0x1401b089c: mov rbx, rdx
    rbx = v20136;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t379;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v20136;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t380;

    // 0x1401b08aa: shr rbx, cl
    rbx = t381;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t382;

    // 0x1401b08b0: imul rbx, rax
    rbx = t383;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t384;

    // 0x1401b08c1: imul rax, rbx
    rax = t385;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t386;

    // 0x1401b08d2: xor rcx, rax
    rcx = t387;

    // 0x1401b08df: imul rax, rbx
    rax = t388;

    // 0x1401b08ed: xor r8, rax
    r8 = t389;

    // 0x1401b08fa: imul rax, rbx
    rax = t390;

    // 0x1401b0905: sub r9, rax
    r9 = t391;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t392;
    *(uint8_t*)0x7fff001fee4e = t393;
    *(uint8_t*)0x7fff001fee4d = t394;
    *(uint8_t*)0x7fff001fee4c = t395;
    *(uint8_t*)0x7fff001fee4b = t396;
    *(uint8_t*)0x7fff001fee4a = t397;
    *(uint8_t*)0x7fff001fee49 = t398;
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
    *(uint8_t*)0x7fff001fee77 = t399;
    *(uint8_t*)0x7fff001fee76 = t400;
    *(uint8_t*)0x7fff001fee75 = t401;
    *(uint8_t*)0x7fff001fee74 = t402;
    *(uint8_t*)0x7fff001fee73 = t403;
    *(uint8_t*)0x7fff001fee72 = t404;
    *(uint8_t*)0x7fff001fee71 = t405;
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
    *(uint8_t*)0x7fff001fee97 = t406;
    *(uint8_t*)0x7fff001fee96 = t407;
    *(uint8_t*)0x7fff001fee95 = t408;
    *(uint8_t*)0x7fff001fee94 = t409;
    *(uint8_t*)0x7fff001fee93 = t410;
    *(uint8_t*)0x7fff001fee92 = t411;
    *(uint8_t*)0x7fff001fee91 = t412;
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
    *(uint8_t*)0x7fff001feecf = t413;
    *(uint8_t*)0x7fff001feece = t414;
    *(uint8_t*)0x7fff001feecd = t415;
    *(uint8_t*)0x7fff001feecc = t416;
    *(uint8_t*)0x7fff001feecb = t417;
    *(uint8_t*)0x7fff001feeca = t418;
    *(uint8_t*)0x7fff001feec9 = t419;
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
    *(uint8_t*)0x7fff001fee27 = t420;
    *(uint8_t*)0x7fff001fee26 = t421;
    *(uint8_t*)0x7fff001fee25 = t422;
    *(uint8_t*)0x7fff001fee24 = t423;
    *(uint8_t*)0x7fff001fee23 = t424;
    *(uint8_t*)0x7fff001fee22 = t425;
    *(uint8_t*)0x7fff001fee21 = t426;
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
    *(uint8_t*)0x7fff001fef2f = t427;
    *(uint8_t*)0x7fff001fef2e = t428;
    *(uint8_t*)0x7fff001fef2d = t429;
    *(uint8_t*)0x7fff001fef2c = t430;
    *(uint8_t*)0x7fff001fef2b = t431;
    *(uint8_t*)0x7fff001fef2a = t432;
    *(uint8_t*)0x7fff001fef29 = t433;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t434;
    *(uint8_t*)0x7fff001fef3e = t435;
    *(uint8_t*)0x7fff001fef3d = t436;
    *(uint8_t*)0x7fff001fef3c = t437;
    *(uint8_t*)0x7fff001fef3b = t438;
    *(uint8_t*)0x7fff001fef3a = t439;
    *(uint8_t*)0x7fff001fef39 = t440;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t441;
    *(uint8_t*)0x7fff001fef46 = t442;
    *(uint8_t*)0x7fff001fef45 = t443;
    *(uint8_t*)0x7fff001fef44 = t444;
    *(uint8_t*)0x7fff001fef43 = t445;
    *(uint8_t*)0x7fff001fef42 = t446;
    *(uint8_t*)0x7fff001fef41 = t447;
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
    *(uint8_t*)0x7fff001fef67 = t448;
    *(uint8_t*)0x7fff001fef66 = t449;
    *(uint8_t*)0x7fff001fef65 = t450;
    *(uint8_t*)0x7fff001fef64 = t451;
    *(uint8_t*)0x7fff001fef63 = t452;
    *(uint8_t*)0x7fff001fef62 = t453;
    *(uint8_t*)0x7fff001fef61 = t454;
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
    *(uint8_t*)0x7fff001fef97 = t455;
    *(uint8_t*)0x7fff001fef96 = t456;
    *(uint8_t*)0x7fff001fef95 = t457;
    *(uint8_t*)0x7fff001fef94 = t458;
    *(uint8_t*)0x7fff001fef93 = t459;
    *(uint8_t*)0x7fff001fef92 = t460;
    *(uint8_t*)0x7fff001fef91 = t461;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t462;
    *(uint8_t*)0x7fff001fef9e = t463;
    *(uint8_t*)0x7fff001fef9d = t464;
    *(uint8_t*)0x7fff001fef9c = t465;
    *(uint8_t*)0x7fff001fef9b = t466;
    *(uint8_t*)0x7fff001fef9a = t467;
    *(uint8_t*)0x7fff001fef99 = t468;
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
    *(uint8_t*)0x7fff001fefb7 = t469;
    *(uint8_t*)0x7fff001fefb6 = t470;
    *(uint8_t*)0x7fff001fefb5 = t471;
    *(uint8_t*)0x7fff001fefb4 = t472;
    *(uint8_t*)0x7fff001fefb3 = t473;
    *(uint8_t*)0x7fff001fefb2 = t474;
    *(uint8_t*)0x7fff001fefb1 = t475;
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

    // 0x1403c62c6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140228100: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140228111: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1426ae2c4: push rbp
    *(uint8_t*)0x7fff001fee37 = t448;
    *(uint8_t*)0x7fff001fee36 = t449;
    *(uint8_t*)0x7fff001fee35 = t450;
    *(uint8_t*)0x7fff001fee34 = t451;
    *(uint8_t*)0x7fff001fee33 = t452;
    *(uint8_t*)0x7fff001fee32 = t453;
    *(uint8_t*)0x7fff001fee31 = t454;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1426ae2d3: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v2792;

    // 0x1426ae2df: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t476;
    *(uint8_t*)0x7fff001fedc6 = t477;
    *(uint8_t*)0x7fff001fedc5 = t478;
    *(uint8_t*)0x7fff001fedc4 = t479;
    *(uint8_t*)0x7fff001fedc3 = t480;
    *(uint8_t*)0x7fff001fedc2 = t481;
    *(uint8_t*)0x7fff001fedc1 = t482;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x1426ae2e8: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t483;
    *(uint8_t*)0x7fff001fed4e = t484;
    *(uint8_t*)0x7fff001fed4d = t485;
    *(uint8_t*)0x7fff001fed4c = t486;
    *(uint8_t*)0x7fff001fed4b = t487;
    *(uint8_t*)0x7fff001fed4a = t488;
    *(uint8_t*)0x7fff001fed49 = t489;
    *(uint64_t*)0x7fff001fed48 = v2818;

    // 0x1426ae2f4: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v2831;

    // 0x1426ae303: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t490;
    *(uint8_t*)0x7fff001fec96 = t491;
    *(uint8_t*)0x7fff001fec95 = t492;
    *(uint8_t*)0x7fff001fec94 = t493;
    *(uint8_t*)0x7fff001fec93 = t494;
    *(uint8_t*)0x7fff001fec92 = t495;
    *(uint8_t*)0x7fff001fec91 = t496;
    *(uint64_t*)0x7fff001fec90 = v2844;

    // 0x1426ae326: cmp r13, rax
    *(bytes<0>*)<sym> = 0xfceecb07217bced6;

    // 0x1426ae32f: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2878;

    // 0x1426ae340: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v2857;

    // 0x1426ae372: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v2947;

    // 0x1426ae385: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t497;
    *(uint8_t*)0x7fff001fed46 = t498;
    *(uint8_t*)0x7fff001fed45 = t499;
    *(uint8_t*)0x7fff001fed44 = t500;
    *(uint8_t*)0x7fff001fed43 = t501;
    *(uint8_t*)0x7fff001fed42 = t502;
    *(uint8_t*)0x7fff001fed41 = t503;
    *(uint64_t*)0x7fff001fed40 = v2964;

    // 0x1426ae394: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2977;

    // 0x1426ae3a0: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t504;
    *(uint8_t*)0x7fff001fed3e = t505;
    *(uint8_t*)0x7fff001fed3d = t506;
    *(uint8_t*)0x7fff001fed3c = t507;
    *(uint8_t*)0x7fff001fed3b = t508;
    *(uint8_t*)0x7fff001fed3a = t509;
    *(uint8_t*)0x7fff001fed39 = t510;
    *(uint64_t*)0x7fff001fed38 = v2990;

    // 0x1426ae3af: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t511;
    *(uint8_t*)0x7fff001fedfe = t512;
    *(uint8_t*)0x7fff001fedfd = t513;
    *(uint8_t*)0x7fff001fedfc = t514;
    *(uint8_t*)0x7fff001fedfb = t515;
    *(uint8_t*)0x7fff001fedfa = t516;
    *(uint8_t*)0x7fff001fedf9 = t517;
    *(uint64_t*)0x7fff001fedf8 = v3003;

    // 0x1426ae3b3: movzx eax, byte ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t518;

    // 0x1426ae3bc: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t519;
    *(uint8_t*)0x7fff001fedce = t520;
    *(uint8_t*)0x7fff001fedcd = t521;
    *(uint8_t*)0x7fff001fedcc = t522;
    *(uint8_t*)0x7fff001fedcb = t523;
    *(uint8_t*)0x7fff001fedca = t524;
    *(uint8_t*)0x7fff001fedc9 = t525;
    *(uint64_t*)0x7fff001fedc8 = v3017;

    // 0x1426ae3c8: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t526;
    *(uint8_t*)0x7fff001fed56 = t527;
    *(uint8_t*)0x7fff001fed55 = t528;
    *(uint8_t*)0x7fff001fed54 = t529;
    *(uint8_t*)0x7fff001fed53 = t530;
    *(uint8_t*)0x7fff001fed52 = t531;
    *(uint8_t*)0x7fff001fed51 = t532;
    *(uint64_t*)0x7fff001fed50 = v3030;

    // 0x1426ae3d7: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t533;
    *(uint8_t*)0x7fff001fec8e = t534;
    *(uint8_t*)0x7fff001fec8d = t535;
    *(uint8_t*)0x7fff001fec8c = t536;
    *(uint8_t*)0x7fff001fec8b = t537;
    *(uint8_t*)0x7fff001fec8a = t538;
    *(uint8_t*)0x7fff001fec89 = t539;
    *(uint64_t*)0x7fff001fec88 = v3043;

    // 0x1426ae3e6: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t540;
    *(uint8_t*)0x7fff001fed36 = t541;
    *(uint8_t*)0x7fff001fed35 = t542;
    *(uint8_t*)0x7fff001fed34 = t543;
    *(uint8_t*)0x7fff001fed33 = t544;
    *(uint8_t*)0x7fff001fed32 = t545;
    *(uint8_t*)0x7fff001fed31 = t546;
    *(uint64_t*)0x7fff001fed30 = v3056;

    // 0x1426ae3fe: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v2859;

    // 0x1426ae40f: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3093;

    // 0x1426ae505: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426ae51b: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v2935;

    // 0x1426ae530: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3403;

    // 0x1426ae64d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426ae75d: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v4032;

    // 0x1426ae764: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4053;

    // 0x1426ae78d: mov qword ptr [rbp - 0x128], r12
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x1426ae7b5: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426ae7cf: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t547;
    *(uint8_t*)0x7fff001fedee = t548;
    *(uint8_t*)0x7fff001feded = t549;
    *(uint8_t*)0x7fff001fedec = t550;
    *(uint8_t*)0x7fff001fedeb = t551;
    *(uint8_t*)0x7fff001fedea = t552;
    *(uint8_t*)0x7fff001fede9 = t553;
    *(uint64_t*)0x7fff001fede8 = v4202;

    // 0x1426ae7d9: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t554;
    *(uint8_t*)0x7fff001fedde = t555;
    *(uint8_t*)0x7fff001feddd = t556;
    *(uint8_t*)0x7fff001feddc = t557;
    *(uint8_t*)0x7fff001feddb = t558;
    *(uint8_t*)0x7fff001fedda = t559;
    *(uint8_t*)0x7fff001fedd9 = t560;
    *(uint64_t*)0x7fff001fedd8 = v4228;

    // 0x1426ae8d6: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426ae8ef: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t561;
    *(uint8_t*)0x7fff001fee16 = t562;
    *(uint8_t*)0x7fff001fee15 = t563;
    *(uint8_t*)0x7fff001fee14 = t564;
    *(uint8_t*)0x7fff001fee13 = t565;
    *(uint8_t*)0x7fff001fee12 = t566;
    *(uint8_t*)0x7fff001fee11 = t567;
    *(uint64_t*)0x7fff001fee10 = v4049;

    // 0x1426ae8fa: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t568;
    *(uint8_t*)0x7fff001fee06 = t569;
    *(uint8_t*)0x7fff001fee05 = t570;
    *(uint8_t*)0x7fff001fee04 = t571;
    *(uint8_t*)0x7fff001fee03 = t572;
    *(uint8_t*)0x7fff001fee02 = t573;
    *(uint8_t*)0x7fff001fee01 = t574;
    *(uint64_t*)0x7fff001fee00 = v4022;

    // 0x1426aea1b: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426aea4c: cmp r12, rax
    *(bytes<0>*)<sym> = 0x196c9b72dbefc3c3;

    // 0x1426aea63: cmp r12, rax
    *(bytes<0>*)<sym> = 0x196c9b72dbefc3c4;

    // 0x1426aea6a: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v5007;

    // 0x1426aeb66: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v5269;

    // 0x1426aebaa: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426aed81: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v5384;

    // 0x1426aedc9: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v5962;

    // 0x1426aedd1: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v5977;

    // 0x1426aedd9: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v5992;

    // 0x1426aedf7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6d60b989ea144de1;

    // 0x1426aee0a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6d60b989ea144de2;

    // 0x1426aee19: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v6053;

    // 0x1426aee1d: mov byte ptr [r8 + rcx], al
    *(uint8_t*)0x7fff001ff0b0 = t575;
    *(uint8_t*)0x7fff001ff0b0 = t575;

    // 0x1426aee28: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v6070;

    // 0x1426aeee3: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v6209;

    // 0x1426aef15: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v6326;

    // 0x1426aef1f: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v6317;

    // 0x1426aef6f: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426aef7d: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v6454;

    // 0x1426aef84: mov qword ptr [r10 + rcx], rax
    *(uint64_t*)0x7fff001feda8 = v6454;

    // 0x1426aefc4: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v6484;

    // 0x1426af02e: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v6659;

    // 0x1426af03b: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6674;

    // 0x1426af047: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v6689;

    // 0x1426af105: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v6877;

    // 0x1426af123: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v6921;

    // 0x1426af15e: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v6998;

    // 0x1426af168: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v7013;

    // 0x1426af172: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v6704;

    // 0x1426af19d: mov dword ptr [rbp - 0x108], esi
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x1426af1a5: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426af1aa: mov dword ptr [rbp - 0x104], edx
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x1426af1b0: cmp ax, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426af1bc: mov dword ptr [rbp - 0x118], eax
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x1426af1c2: mov qword ptr [rdi + r15], r10
    *(uint64_t*)0x7fff001fecf0 = v6951;

    // 0x1426af1c8: mov dword ptr [rbp - 0x114], ecx
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x1426af1db: mov dword ptr [rbp - 0x10c], edx
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x1426af1e6: cmp r14w, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426af1ee: mov dword ptr [rbp - 0x11c], eax
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x1426af1f6: mov dword ptr [rbp - 0x110], ecx
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x1426af204: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7273;

    // 0x1426af244: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v7354;

    // 0x1426af2e3: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v7536;

    // 0x1426af359: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v7662;

    // 0x1426af43a: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v7921;

    // 0x1426af453: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0xa7;
    *(uint8_t*)0x7fff001fecae = 0xfe;
    *(uint8_t*)0x7fff001fecad = 0xf6;
    *(uint8_t*)0x7fff001fecac = 0xde;
    *(uint8_t*)0x7fff001fecab = 0xf7;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xf5;
    *(uint64_t*)0x7fff001feca8 = v7956;

    // 0x1426af49a: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x93;
    *(uint8_t*)0x7fff001fecb6 = 0x7f;
    *(uint8_t*)0x7fff001fecb5 = 0x93;
    *(uint8_t*)0x7fff001fecb4 = 0xe8;
    *(uint64_t*)0x7fff001fecb0 = v8036;

    // 0x1426af520: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v8178;

    // 0x1426af563: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v8258;

    // 0x1426af5a6: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v8336;

    // 0x1426af5b1: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v8058;

    // 0x1426af5d0: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v8373;

    // 0x1426af614: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v8488;

    // 0x1426af638: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v8470;

    // 0x1426af673: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v8610;

    // 0x1426af6a2: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v8658;

    // 0x1426af6cd: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v8718;

    // 0x1426af6d5: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v8632;

    // 0x1426af6f1: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v8771;

    // 0x1426af72d: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v8852;

    // 0x1426af73e: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v8888;

    // 0x1426af79f: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v9014;

    // 0x1426af7b3: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426af7bc: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426af7fc: test r14d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426af80a: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426af814: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426af820: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426af884: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t576;
    *(uint8_t*)0x7fff001fed8e = t577;
    *(uint8_t*)0x7fff001fed8d = t578;
    *(uint8_t*)0x7fff001fed8c = t579;
    *(uint8_t*)0x7fff001fed8b = t580;
    *(uint8_t*)0x7fff001fed8a = t581;
    *(uint8_t*)0x7fff001fed89 = t582;
    *(uint64_t*)0x7fff001fed88 = v9363;

    // 0x1426af897: mov eax, r15d
    *(bytes<0>*)<sym> = t583;

    // 0x1426af89a: and eax, edx
    *(bytes<0>*)<sym> = t584;

    // 0x1426af89c: add eax, eax
    *(bytes<0>*)<sym> = t585;

    // 0x1426af89e: lea esi, [r15 + rdx]
    *(bytes<0>*)<sym> = t586;

    // 0x1426af8a7: and esi, edi
    *(bytes<0>*)<sym> = t587;

    // 0x1426af8a9: neg eax
    *(bytes<0>*)<sym> = t588;

    // 0x1426af8ab: lea ecx, [r15 + rax]
    *(bytes<0>*)<sym> = t589;

    // 0x1426af8af: add ecx, 0xc1b624f
    *(bytes<0>*)<sym> = t590;

    // 0x1426af8b5: and ecx, edi
    *(bytes<0>*)<sym> = t591;

    // 0x1426af8c5: and edi, 0x13d03fd0
    *(bytes<0>*)<sym> = t592;

    // 0x1426af8cd: cmp esi, edx
    *(bytes<0>*)<sym> = t593;

    // 0x1426af8d4: cmp ecx, esi
    *(bytes<0>*)<sym> = t594;

    // 0x1426af8d9: add r8d, eax
    *(bytes<0>*)<sym> = t595;

    // 0x1426af8e2: lea esi, [r8 + r10]
    *(bytes<0>*)<sym> = t596;

    // 0x1426af8e9: sub esi, edi
    *(bytes<0>*)<sym> = t597;

    // 0x1426af8eb: sub esi, edx
    *(bytes<0>*)<sym> = t598;

    // 0x1426af8fb: and r11d, esi
    *(bytes<0>*)<sym> = t599;

    // 0x1426af8fe: and ebx, esi
    *(bytes<0>*)<sym> = t600;

    // 0x1426af918: cmp r11d, r10d
    *(bytes<0>*)<sym> = t601;

    // 0x1426af91f: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = t602;

    // 0x1426af930: cmp ebx, r11d
    *(bytes<0>*)<sym> = t603;

    // 0x1426af94d: or edi, edx
    *(bytes<0>*)<sym> = t604;

    // 0x1426af94f: neg edi
    *(bytes<0>*)<sym> = t605;

    // 0x1426af951: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = t606;

    // 0x1426af96a: movzx eax, al
    *(bytes<0>*)<sym> = t607;
    *(bytes<0>*)<sym> = t608;

    // 0x1426af9d1: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426af9da: cmp edx, esi
    *(bytes<0>*)<sym> = 0xf0000001;

    // 0x1426af9f0: mov word ptr [rsi + r9], r8w
    *(uint16_t*)0x7fff001fecf0 = 0x4;

    // 0x1426afa17: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426afa68: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t609;
    *(uint8_t*)0x7fff001fed4e = t610;
    *(uint8_t*)0x7fff001fed4d = t611;
    *(uint8_t*)0x7fff001fed4c = t612;
    *(uint8_t*)0x7fff001fed4b = t613;
    *(uint8_t*)0x7fff001fed4a = t614;
    *(uint8_t*)0x7fff001fed49 = t615;
    *(uint64_t*)0x7fff001fed48 = v10078;

    // 0x1426afabc: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v10157;

    // 0x1426afad3: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v10203;

    // 0x1426afb57: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t616;
    *(uint8_t*)0x7fff001feda6 = t617;
    *(uint8_t*)0x7fff001feda5 = t618;
    *(uint8_t*)0x7fff001feda4 = t619;
    *(uint8_t*)0x7fff001feda3 = t620;
    *(uint8_t*)0x7fff001feda2 = t621;
    *(uint8_t*)0x7fff001feda1 = t622;
    *(uint64_t*)0x7fff001feda0 = v10371;

    // 0x1426afb99: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v10434;

    // 0x1426afbf2: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t623;
    *(uint8_t*)0x7fff001fed46 = t624;
    *(uint8_t*)0x7fff001fed45 = t625;
    *(uint8_t*)0x7fff001fed44 = t626;
    *(uint8_t*)0x7fff001fed43 = t627;
    *(uint8_t*)0x7fff001fed42 = t628;
    *(uint8_t*)0x7fff001fed41 = t629;
    *(uint64_t*)0x7fff001fed40 = v10562;

    // 0x1426afc84: cmp r14w, word ptr [rbp - 0x10c]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426afc90: test dword ptr [rbp - 0x114], 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426afcab: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426afcbf: test dword ptr [rbp - 0x110], 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426afe53: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t630;
    *(uint8_t*)0x7fff001fed3e = t631;
    *(uint8_t*)0x7fff001fed3d = t632;
    *(uint8_t*)0x7fff001fed3c = t633;
    *(uint8_t*)0x7fff001fed3b = t634;
    *(uint8_t*)0x7fff001fed3a = t635;
    *(uint8_t*)0x7fff001fed39 = t636;
    *(uint64_t*)0x7fff001fed38 = v11252;

    // 0x1426afe87: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v11299;

    // 0x1426afe9e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t637;
    *(uint8_t*)0x7fff001fedc6 = t638;
    *(uint8_t*)0x7fff001fedc5 = t639;
    *(uint8_t*)0x7fff001fedc4 = t640;
    *(uint8_t*)0x7fff001fedc3 = t641;
    *(uint8_t*)0x7fff001fedc2 = t642;
    *(uint8_t*)0x7fff001fedc1 = t643;
    *(uint64_t*)0x7fff001fedc0 = v11324;

    // 0x1426afea5: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t644;
    *(uint8_t*)0x7fff001fee0e = t645;
    *(uint8_t*)0x7fff001fee0d = t646;
    *(uint8_t*)0x7fff001fee0c = t647;
    *(uint8_t*)0x7fff001fee0b = t648;
    *(uint8_t*)0x7fff001fee0a = t649;
    *(uint8_t*)0x7fff001fee09 = t650;
    *(uint64_t*)0x7fff001fee08 = v11339;

    // 0x1426afec2: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v11373;

    // 0x1426afeeb: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426aff0a: mov qword ptr [rdi + rbx], r15
    *(uint64_t*)0x7fff001fecf0 = v11466;

    // 0x1426aff10: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426aff30: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426aff3b: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426aff4c: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426aff79: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426aff81: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426aff96: cmp eax, 0xb
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426affbc: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426affc8: test r12d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426affd6: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426affec: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426afff6: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426b0127: mov qword ptr [rsi], rcx
    *(uint64_t*)0x7fff001fee40 = v12279;

    // 0x1426b0131: mov qword ptr [rsi + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t651;
    *(uint8_t*)0x7fff001fee4e = t652;
    *(uint8_t*)0x7fff001fee4d = t653;
    *(uint8_t*)0x7fff001fee4c = t654;
    *(uint8_t*)0x7fff001fee4b = t655;
    *(uint8_t*)0x7fff001fee4a = t656;
    *(uint8_t*)0x7fff001fee49 = t657;
    *(uint64_t*)0x7fff001fee48 = v12292;

    // 0x1426b013c: mov qword ptr [rsi + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t658;
    *(uint8_t*)0x7fff001fee76 = t659;
    *(uint8_t*)0x7fff001fee75 = t660;
    *(uint8_t*)0x7fff001fee74 = t661;
    *(uint8_t*)0x7fff001fee73 = t662;
    *(uint8_t*)0x7fff001fee72 = t663;
    *(uint8_t*)0x7fff001fee71 = t664;
    *(uint64_t*)0x7fff001fee70 = v12305;

    // 0x1426b0147: mov qword ptr [rsi + 0x48], rcx
    *(uint64_t*)0x7fff001fee88 = v12318;

    // 0x1426b0152: mov qword ptr [rsi + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t665;
    *(uint8_t*)0x7fff001feece = t666;
    *(uint8_t*)0x7fff001feecd = t667;
    *(uint8_t*)0x7fff001feecc = t668;
    *(uint8_t*)0x7fff001feecb = t669;
    *(uint8_t*)0x7fff001feeca = t670;
    *(uint8_t*)0x7fff001feec9 = t671;
    *(uint64_t*)0x7fff001feec8 = v12331;

    // 0x1426b0160: mov qword ptr [rsi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t672;
    *(uint8_t*)0x7fff001fef2e = t673;
    *(uint8_t*)0x7fff001fef2d = t674;
    *(uint8_t*)0x7fff001fef2c = t675;
    *(uint8_t*)0x7fff001fef2b = t676;
    *(uint8_t*)0x7fff001fef2a = t677;
    *(uint8_t*)0x7fff001fef29 = t678;
    *(uint64_t*)0x7fff001fef28 = v12344;

    // 0x1426b0167: mov qword ptr [rsi + 0xf0], r9
    *(uint64_t*)0x7fff001fef30 = v11005;

    // 0x1426b0175: mov qword ptr [rsi + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t679;
    *(uint8_t*)0x7fff001fef3e = t680;
    *(uint8_t*)0x7fff001fef3d = t681;
    *(uint8_t*)0x7fff001fef3c = t682;
    *(uint8_t*)0x7fff001fef3b = t683;
    *(uint8_t*)0x7fff001fef3a = t684;
    *(uint8_t*)0x7fff001fef39 = t685;
    *(uint64_t*)0x7fff001fef38 = v12368;

    // 0x1426b01c6: mov qword ptr [rsi + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t686;
    *(uint8_t*)0x7fff001fef96 = t687;
    *(uint8_t*)0x7fff001fef95 = t688;
    *(uint8_t*)0x7fff001fef94 = t689;
    *(uint8_t*)0x7fff001fef93 = t690;
    *(uint8_t*)0x7fff001fef92 = t691;
    *(uint8_t*)0x7fff001fef91 = t692;
    *(uint64_t*)0x7fff001fef90 = v12479;

    // 0x1426b0245: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t693;
    *(uint8_t*)0x7fff001fee0e = t694;
    *(uint8_t*)0x7fff001fee0d = t695;
    *(uint8_t*)0x7fff001fee0c = t696;
    *(uint8_t*)0x7fff001fee0b = t697;
    *(uint8_t*)0x7fff001fee0a = t698;
    *(uint8_t*)0x7fff001fee09 = t699;
    *(uint64_t*)0x7fff001fee08 = v12593;

    // 0x1426b024f: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t700;
    *(uint8_t*)0x7fff001fed36 = t701;
    *(uint8_t*)0x7fff001fed35 = t702;
    *(uint8_t*)0x7fff001fed34 = t703;
    *(uint8_t*)0x7fff001fed33 = t704;
    *(uint8_t*)0x7fff001fed32 = t705;
    *(uint8_t*)0x7fff001fed31 = t706;
    *(uint64_t*)0x7fff001fed30 = v12618;

    // 0x1426b035e: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t707;
    *(uint8_t*)0x7fff001fef9e = t708;
    *(uint8_t*)0x7fff001fef9d = t709;
    *(uint8_t*)0x7fff001fef9c = t710;
    *(uint8_t*)0x7fff001fef9b = t711;
    *(uint8_t*)0x7fff001fef9a = t712;
    *(uint8_t*)0x7fff001fef99 = t713;
    *(uint64_t*)0x7fff001fef98 = v12872;

    // 0x1426b0387: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t714;
    *(uint8_t*)0x7fff001fefb6 = t715;
    *(uint8_t*)0x7fff001fefb5 = t716;
    *(uint8_t*)0x7fff001fefb4 = t717;
    *(uint8_t*)0x7fff001fefb3 = t718;
    *(uint8_t*)0x7fff001fefb2 = t719;
    *(uint8_t*)0x7fff001fefb1 = t720;
    *(uint64_t*)0x7fff001fefb0 = v12941;

    // 0x1426b0411: mov qword ptr [r12 + 0x198], rbx
    *(uint64_t*)0x7fff001fefd8 = v13080;

    // 0x1414ddde3: push rbp
    *(uint8_t*)0x7fff001fee37 = t721;
    *(uint8_t*)0x7fff001fee36 = t722;
    *(uint8_t*)0x7fff001fee35 = t723;
    *(uint8_t*)0x7fff001fee34 = t724;
    *(uint8_t*)0x7fff001fee33 = t725;
    *(uint8_t*)0x7fff001fee32 = t726;
    *(uint8_t*)0x7fff001fee31 = t727;
    *(uint64_t*)0x7fff001fee30 = v13195;

    // 0x1414dde1f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x794948adc076192f;

    // 0x1414dde26: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v13254;

    // 0x1414dde39: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x794948adc0761930;

    // 0x1414dde43: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v13284;

    // 0x1414dde74: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v13305;

    // 0x1414ddfaa: cmp r10, rcx
    *(bytes<0>*)<sym> = t728;

    // 0x1414ddfad: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v12880;

    // 0x1414ddfb9: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t729;
    *(uint8_t*)0x7fff001fedde = t730;
    *(uint8_t*)0x7fff001feddd = t731;
    *(uint8_t*)0x7fff001feddc = t732;
    *(uint8_t*)0x7fff001feddb = t733;
    *(uint8_t*)0x7fff001fedda = t734;
    *(uint8_t*)0x7fff001fedd9 = t735;
    *(uint64_t*)0x7fff001fedd8 = v13729;

    // 0x1414ddfc5: and edx, r8d
    *(bytes<0>*)<sym> = t736;

    // 0x1414ddfcc: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t737;
    *(uint8_t*)0x7fff001fed86 = t738;
    *(uint8_t*)0x7fff001fed85 = t739;
    *(uint8_t*)0x7fff001fed84 = t740;
    *(uint8_t*)0x7fff001fed83 = t741;
    *(uint8_t*)0x7fff001fed82 = t742;
    *(uint8_t*)0x7fff001fed81 = t743;
    *(uint64_t*)0x7fff001fed80 = v13754;

    // 0x1414ddfda: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t744;
    *(uint8_t*)0x7fff001fed6e = t745;
    *(uint8_t*)0x7fff001fed6d = t746;
    *(uint8_t*)0x7fff001fed6c = t747;
    *(uint8_t*)0x7fff001fed6b = t748;
    *(uint8_t*)0x7fff001fed6a = t749;
    *(uint8_t*)0x7fff001fed69 = t750;
    *(uint64_t*)0x7fff001fed68 = v13771;

    // 0x1414ddfed: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v13226;

    // 0x1414ddff1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1eca5e370d642f3a;

    // 0x1414ddfff: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t751;
    *(uint8_t*)0x7fff001fedd6 = t752;
    *(uint8_t*)0x7fff001fedd5 = t753;
    *(uint8_t*)0x7fff001fedd4 = t754;
    *(uint8_t*)0x7fff001fedd3 = t755;
    *(uint8_t*)0x7fff001fedd2 = t756;
    *(uint8_t*)0x7fff001fedd1 = t757;
    *(uint64_t*)0x7fff001fedd0 = v13822;

    // 0x1414de008: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v13835;

    // 0x1414de019: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t758;
    *(uint8_t*)0x7fff001fed06 = t759;
    *(uint8_t*)0x7fff001fed05 = t760;
    *(uint8_t*)0x7fff001fed04 = t761;
    *(uint8_t*)0x7fff001fed03 = t762;
    *(uint8_t*)0x7fff001fed02 = t763;
    *(uint8_t*)0x7fff001fed01 = t764;
    *(uint64_t*)0x7fff001fed00 = v13850;

    // 0x1414de028: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v13863;

    // 0x1414de034: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t765;
    *(uint8_t*)0x7fff001fecde = t766;
    *(uint8_t*)0x7fff001fecdd = t767;
    *(uint8_t*)0x7fff001fecdc = t768;
    *(uint8_t*)0x7fff001fecdb = t769;
    *(uint8_t*)0x7fff001fecda = t770;
    *(uint8_t*)0x7fff001fecd9 = t771;
    *(uint64_t*)0x7fff001fecd8 = v13876;

    // 0x1414de043: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v13889;

    // 0x1414de052: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t772;
    *(uint8_t*)0x7fff001fed7e = t773;
    *(uint8_t*)0x7fff001fed7d = t774;
    *(uint8_t*)0x7fff001fed7c = t775;
    *(uint8_t*)0x7fff001fed7b = t776;
    *(uint8_t*)0x7fff001fed7a = t777;
    *(uint8_t*)0x7fff001fed79 = t778;
    *(uint64_t*)0x7fff001fed78 = v13902;

    // 0x1414de061: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t779;
    *(uint8_t*)0x7fff001fecd6 = t780;
    *(uint8_t*)0x7fff001fecd5 = t781;
    *(uint8_t*)0x7fff001fecd4 = t782;
    *(uint8_t*)0x7fff001fecd3 = t783;
    *(uint8_t*)0x7fff001fecd2 = t784;
    *(uint8_t*)0x7fff001fecd1 = t785;
    *(uint64_t*)0x7fff001fecd0 = v13915;

    // 0x1414de070: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t786;
    *(uint8_t*)0x7fff001fecce = t787;
    *(uint8_t*)0x7fff001feccd = t788;
    *(uint8_t*)0x7fff001feccc = t789;
    *(uint8_t*)0x7fff001feccb = t790;
    *(uint8_t*)0x7fff001fecca = t791;
    *(uint8_t*)0x7fff001fecc9 = t792;
    *(uint64_t*)0x7fff001fecc8 = v13928;

    // 0x1414de07f: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t793;
    *(uint8_t*)0x7fff001fecc6 = t794;
    *(uint8_t*)0x7fff001fecc5 = t795;
    *(uint8_t*)0x7fff001fecc4 = t796;
    *(uint8_t*)0x7fff001fecc3 = t797;
    *(uint8_t*)0x7fff001fecc2 = t798;
    *(uint8_t*)0x7fff001fecc1 = t799;
    *(uint64_t*)0x7fff001fecc0 = v13941;

    // 0x1414de090: mov dword ptr [rcx + rax], ebx
    *(uint8_t*)0x7fff001fecb3 = 0x18;
    *(uint8_t*)0x7fff001fecb2 = 0x49;
    *(uint8_t*)0x7fff001fecb1 = 0x10;
    *(uint32_t*)0x7fff001fecb0 = 0x184910ca;

    // 0x1414de0b0: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t800;
    *(uint8_t*)0x7fff001fedbe = t801;
    *(uint8_t*)0x7fff001fedbd = t802;
    *(uint8_t*)0x7fff001fedbc = t803;
    *(uint8_t*)0x7fff001fedbb = t804;
    *(uint8_t*)0x7fff001fedba = t805;
    *(uint8_t*)0x7fff001fedb9 = t806;
    *(uint64_t*)0x7fff001fedb8 = v13848;

    // 0x1414de0b8: cmp rcx, rax
    *(bytes<0>*)<sym> = t807;

    // 0x1414de0bb: mov edx, edi
    *(bytes<0>*)<sym> = t808;

    // 0x1414de0bd: adc edx, 0
    *(bytes<0>*)<sym> = t809;

    // 0x1414de0da: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v14057;

    // 0x1414de0f5: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v13820;

    // 0x1414de105: cmp rdx, rax
    *(bytes<0>*)<sym> = t810;

    // 0x1414de10d: mov r8d, edi
    *(bytes<0>*)<sym> = t808;

    // 0x1414de110: adc r8d, 0
    *(bytes<0>*)<sym> = t811;

    // 0x1414de21d: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414de221: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v14132;

    // 0x1414de233: cmp r9b, 7
    *(bytes<0>*)<sym> = 0xf9;

    // 0x1414de23b: test r9b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414de27a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v14624;

    // 0x1414de3ca: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v14675;

    // 0x1414de3da: cmp r9d, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414de3e8: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414de44d: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v15206;

    // 0x1414de45b: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x22;

    // 0x1414de47b: cmp rax, 0x38
    *(bytes<0>*)<sym> = t812;

    // 0x1414de47f: mov r8d, edi
    *(bytes<0>*)<sym> = t808;

    // 0x1414de482: adc r8d, 0
    *(bytes<0>*)<sym> = t813;

    // 0x1414de4be: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v15349;

    // 0x1414de4cc: cmp rax, 0x40
    *(bytes<0>*)<sym> = t814;

    // 0x1414de4d0: adc edi, 0
    *(bytes<0>*)<sym> = t815;

    // 0x1414de539: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v15504;

    // 0x1414de54d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v15533;

    // 0x1414de560: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v15562;

    // 0x1414de56c: mov dword ptr [rbp - 0x84], eax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x1414de586: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v15605;

    // 0x1414de59d: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v15635;

    // 0x1414de5bd: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v15655;

    // 0x1414de5c9: test eax, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414de5da: test eax, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414de5eb: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v15556;

    // 0x1414de601: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v15776;

    // 0x1414de60a: mov dword ptr [rbp - 0x8c], eax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x1414de616: mov dword ptr [rbp - 0x88], r15d
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1414de627: cmp r15w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414de640: cmp ax, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414de648: test r15d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414de674: cmp dx, cx
    *(bytes<0>*)<sym> = 0xefff;

    // 0x1414de683: cmp r13w, cx
    *(bytes<0>*)<sym> = 0xe001;

    // 0x1414de888: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0xc2;
    *(uint8_t*)0x7fff001fed36 = 0x4d;
    *(uint8_t*)0x7fff001fed35 = 0x8b;
    *(uint8_t*)0x7fff001fed34 = 0x7b;
    *(uint8_t*)0x7fff001fed33 = 0xde;
    *(uint8_t*)0x7fff001fed32 = 0xfa;
    *(uint8_t*)0x7fff001fed31 = 0xaf;
    *(uint64_t*)0x7fff001fed30 = v16642;

    // 0x1414de92a: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x1b;
    *(uint8_t*)0x7fff001fed39 = 0x8;
    *(uint64_t*)0x7fff001fed38 = v16812;

    // 0x1414de96b: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v16895;

    // 0x1414de976: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v16914;

    // 0x1414de987: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t816;
    *(uint8_t*)0x7fff001fed1e = t817;
    *(uint8_t*)0x7fff001fed1d = t818;
    *(uint8_t*)0x7fff001fed1c = t819;
    *(uint8_t*)0x7fff001fed1b = t820;
    *(uint8_t*)0x7fff001fed1a = t821;
    *(uint8_t*)0x7fff001fed19 = t822;
    *(uint64_t*)0x7fff001fed18 = v16936;

    // 0x1414de9c1: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v17006;

    // 0x1414de9de: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v17046;

    // 0x1414dea28: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v17133;

    // 0x1414dea76: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xbbc8903896ac8e39;

    // 0x1414dea7d: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v17239;

    // 0x1414deac6: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t823;
    *(uint8_t*)0x7fff001fed2e = t824;
    *(uint8_t*)0x7fff001fed2d = t825;
    *(uint8_t*)0x7fff001fed2c = t826;
    *(uint8_t*)0x7fff001fed2b = t827;
    *(uint8_t*)0x7fff001fed2a = t828;
    *(uint8_t*)0x7fff001fed29 = t829;
    *(uint64_t*)0x7fff001fed28 = v17325;

    // 0x1414debd0: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v17265;

    // 0x1414debe7: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v17661;

    // 0x1414debfa: and ecx, eax
    *(bytes<0>*)<sym> = t830;

    // 0x1414dec79: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t831;
    *(uint8_t*)0x7fff001fee0e = t832;
    *(uint8_t*)0x7fff001fee0d = t833;
    *(uint8_t*)0x7fff001fee0c = t834;
    *(uint8_t*)0x7fff001fee0b = t835;
    *(uint8_t*)0x7fff001fee0a = t836;
    *(uint8_t*)0x7fff001fee09 = t837;
    *(uint64_t*)0x7fff001fee08 = v17838;

    // 0x1414dece2: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v17960;

    // 0x1414ded03: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v18032;

    // 0x1414ded61: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t838;
    *(uint8_t*)0x7fff001fed66 = t839;
    *(uint8_t*)0x7fff001fed65 = t840;
    *(uint8_t*)0x7fff001fed64 = t841;
    *(uint8_t*)0x7fff001fed63 = t842;
    *(uint8_t*)0x7fff001fed62 = t843;
    *(uint8_t*)0x7fff001fed61 = t844;
    *(uint64_t*)0x7fff001fed60 = v18123;

    // 0x1414ded6f: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t845;
    *(uint8_t*)0x7fff001fedd6 = t846;
    *(uint8_t*)0x7fff001fedd5 = t847;
    *(uint8_t*)0x7fff001fedd4 = t848;
    *(uint8_t*)0x7fff001fedd3 = t849;
    *(uint8_t*)0x7fff001fedd2 = t850;
    *(uint8_t*)0x7fff001fedd1 = t851;
    *(uint64_t*)0x7fff001fedd0 = v18163;

    // 0x1414ded88: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t852;
    *(uint8_t*)0x7fff001fedee = t853;
    *(uint8_t*)0x7fff001feded = t854;
    *(uint8_t*)0x7fff001fedec = t855;
    *(uint8_t*)0x7fff001fedeb = t842;
    *(uint8_t*)0x7fff001fedea = t843;
    *(uint8_t*)0x7fff001fede9 = t844;
    *(uint64_t*)0x7fff001fede8 = v17688;

    // 0x1414deda7: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v18121;

    // 0x1414dede0: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v17836;

    // 0x1414dee1b: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t856;
    *(uint8_t*)0x7fff001fedce = t857;
    *(uint8_t*)0x7fff001fedcd = t858;
    *(uint8_t*)0x7fff001fedcc = t859;
    *(uint8_t*)0x7fff001fedcb = t860;
    *(uint8_t*)0x7fff001fedca = t861;
    *(uint8_t*)0x7fff001fedc9 = t862;
    *(uint64_t*)0x7fff001fedc8 = v18367;

    // 0x1414dee2d: cmp rsi, qword ptr [rbp - 0x128]
    *(bytes<0>*)<sym> = v18360;

    // 0x1414dee37: cmp qword ptr [rbp - 0x120], 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1414deea3: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t863;
    *(uint8_t*)0x7fff001fedfe = t864;
    *(uint8_t*)0x7fff001fedfd = t865;
    *(uint8_t*)0x7fff001fedfc = t866;
    *(uint8_t*)0x7fff001fedfb = t867;
    *(uint8_t*)0x7fff001fedfa = t868;
    *(uint8_t*)0x7fff001fedf9 = t869;
    *(uint64_t*)0x7fff001fedf8 = v18555;

    // 0x1414deecb: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414deed9: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xfe000001;

    // 0x1414deef7: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v18650;

    // 0x1414def1e: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414def2b: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414def35: cmp r13d, edi
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x1414def42: test esi, 0x1800001
    *(bytes<0>*)<sym> = 0x1800001;

    // 0x1414df076: cmp dx, word ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = 0x1000;

    // 0x1414df08f: cmp cx, word ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414df0a1: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t870;
    *(uint8_t*)0x7fff001fee46 = t871;
    *(uint8_t*)0x7fff001fee45 = t872;
    *(uint8_t*)0x7fff001fee44 = t873;
    *(uint8_t*)0x7fff001fee43 = t874;
    *(uint8_t*)0x7fff001fee42 = t875;
    *(uint8_t*)0x7fff001fee41 = t876;
    *(uint64_t*)0x7fff001fee40 = v19212;

    // 0x1414df0a4: mov qword ptr [rcx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t877;
    *(uint8_t*)0x7fff001fee4e = t878;
    *(uint8_t*)0x7fff001fee4d = t879;
    *(uint8_t*)0x7fff001fee4c = t880;
    *(uint8_t*)0x7fff001fee4b = t881;
    *(uint8_t*)0x7fff001fee4a = t882;
    *(uint8_t*)0x7fff001fee49 = t883;
    *(uint64_t*)0x7fff001fee48 = v18054;

    // 0x1414df0ac: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t884;
    *(uint8_t*)0x7fff001fee76 = t885;
    *(uint8_t*)0x7fff001fee75 = t886;
    *(uint8_t*)0x7fff001fee74 = t887;
    *(uint8_t*)0x7fff001fee73 = t888;
    *(uint8_t*)0x7fff001fee72 = t889;
    *(uint8_t*)0x7fff001fee71 = t890;
    *(uint64_t*)0x7fff001fee70 = v19236;

    // 0x1414df0b0: mov qword ptr [rcx + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = t891;
    *(uint8_t*)0x7fff001fee8e = t892;
    *(uint8_t*)0x7fff001fee8d = t893;
    *(uint8_t*)0x7fff001fee8c = t894;
    *(uint8_t*)0x7fff001fee8b = t895;
    *(uint8_t*)0x7fff001fee8a = t896;
    *(uint8_t*)0x7fff001fee89 = t897;
    *(uint64_t*)0x7fff001fee88 = v18280;

    // 0x1414df0b8: mov qword ptr [rcx + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t898;
    *(uint8_t*)0x7fff001fee96 = t899;
    *(uint8_t*)0x7fff001fee95 = t900;
    *(uint8_t*)0x7fff001fee94 = t901;
    *(uint8_t*)0x7fff001fee93 = t902;
    *(uint8_t*)0x7fff001fee92 = t903;
    *(uint8_t*)0x7fff001fee91 = t904;
    *(uint64_t*)0x7fff001fee90 = v19260;

    // 0x1414df0bc: mov qword ptr [rcx + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t905;
    *(uint8_t*)0x7fff001feece = t906;
    *(uint8_t*)0x7fff001feecd = t907;
    *(uint8_t*)0x7fff001feecc = t908;
    *(uint8_t*)0x7fff001feecb = t909;
    *(uint8_t*)0x7fff001feeca = t910;
    *(uint8_t*)0x7fff001feec9 = t911;
    *(uint64_t*)0x7fff001feec8 = v18522;

    // 0x1414df0c7: mov qword ptr [rcx + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t912;
    *(uint8_t*)0x7fff001feeee = t913;
    *(uint8_t*)0x7fff001feeed = t914;
    *(uint8_t*)0x7fff001feeec = t915;
    *(uint8_t*)0x7fff001feeeb = t916;
    *(uint8_t*)0x7fff001feeea = t917;
    *(uint8_t*)0x7fff001feee9 = t918;
    *(uint64_t*)0x7fff001feee8 = v19284;

    // 0x1414df0ce: mov qword ptr [rcx + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t919;
    *(uint8_t*)0x7fff001fef2e = t920;
    *(uint8_t*)0x7fff001fef2d = t921;
    *(uint8_t*)0x7fff001fef2c = t922;
    *(uint8_t*)0x7fff001fef2b = t923;
    *(uint8_t*)0x7fff001fef2a = t924;
    *(uint8_t*)0x7fff001fef29 = t925;
    *(uint64_t*)0x7fff001fef28 = v18910;

    // 0x1414df0d5: mov qword ptr [rcx + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v19005;

    // 0x1414df0dc: mov qword ptr [rcx + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t926;
    *(uint8_t*)0x7fff001fef3e = t927;
    *(uint8_t*)0x7fff001fef3d = t928;
    *(uint8_t*)0x7fff001fef3c = t929;
    *(uint8_t*)0x7fff001fef3b = t930;
    *(uint8_t*)0x7fff001fef3a = t931;
    *(uint8_t*)0x7fff001fef39 = t932;
    *(uint64_t*)0x7fff001fef38 = v19056;

    // 0x1414df0ec: mov qword ptr [rcx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t933;
    *(uint8_t*)0x7fff001fef66 = t934;
    *(uint8_t*)0x7fff001fef65 = t935;
    *(uint8_t*)0x7fff001fef64 = t936;
    *(uint8_t*)0x7fff001fef63 = t937;
    *(uint8_t*)0x7fff001fef62 = t938;
    *(uint8_t*)0x7fff001fef61 = t939;
    *(uint64_t*)0x7fff001fef60 = v19092;

    // 0x1414df17f: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t940;
    *(uint8_t*)0x7fff001fef96 = t941;
    *(uint8_t*)0x7fff001fef95 = t942;
    *(uint8_t*)0x7fff001fef94 = t943;
    *(uint8_t*)0x7fff001fef93 = t944;
    *(uint8_t*)0x7fff001fef92 = t945;
    *(uint8_t*)0x7fff001fef91 = t946;
    *(uint64_t*)0x7fff001fef90 = v19520;

    // 0x1414df1c5: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t947;
    *(uint8_t*)0x7fff001fefb6 = t948;
    *(uint8_t*)0x7fff001fefb5 = t949;
    *(uint8_t*)0x7fff001fefb4 = t950;
    *(uint8_t*)0x7fff001fefb3 = t951;
    *(uint8_t*)0x7fff001fefb2 = t952;
    *(uint8_t*)0x7fff001fefb1 = t953;
    *(uint64_t*)0x7fff001fefb0 = v19626;

    // 0x1414df257: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t954;
    *(uint8_t*)0x7fff001fefde = t955;
    *(uint8_t*)0x7fff001fefdd = t956;
    *(uint8_t*)0x7fff001fefdc = t957;
    *(uint8_t*)0x7fff001fefdb = t958;
    *(uint8_t*)0x7fff001fefda = t959;
    *(uint8_t*)0x7fff001fefd9 = t960;
    *(uint64_t*)0x7fff001fefd8 = v19777;

    // 0x14039bbd9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xbb;
    *(uint64_t*)0x7fff001fee38 = 0x14039bbde;

    // 0x14039bbe6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xbb;
    *(uint64_t*)0x7fff001feff8 = 0x14039bbea;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t961;
    *(uint8_t*)0x7fff001feff6 = t962;
    *(uint8_t*)0x7fff001feff5 = t963;
    *(uint8_t*)0x7fff001feff4 = t964;
    *(uint8_t*)0x7fff001feff3 = t965;
    *(uint8_t*)0x7fff001feff2 = t966;
    *(uint8_t*)0x7fff001feff1 = t967;
    *(uint64_t*)0x7fff001feff0 = v20026;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t968;
    *(uint8_t*)0x7fff001fefee = t969;
    *(uint8_t*)0x7fff001fefed = t970;
    *(uint8_t*)0x7fff001fefec = t971;
    *(uint8_t*)0x7fff001fefeb = t972;
    *(uint8_t*)0x7fff001fefea = t973;
    *(uint8_t*)0x7fff001fefe9 = t974;
    *(uint64_t*)0x7fff001fefe8 = v20058;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t975;
    *(uint8_t*)0x7fff001fefe6 = t976;
    *(uint8_t*)0x7fff001fefe5 = t977;
    *(uint8_t*)0x7fff001fefe4 = t978;
    *(uint8_t*)0x7fff001fefe3 = t979;
    *(uint8_t*)0x7fff001fefe2 = t980;
    *(uint8_t*)0x7fff001fefe1 = t981;
    *(uint64_t*)0x7fff001fefe0 = v20056;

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
    *(uint8_t*)0x0 = t982;
    *(uint8_t*)0x0 = t982;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t983;
    *(uint8_t*)0x0 = t983;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t984;
    *(uint8_t*)0x0 = t984;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t985;
    *(uint8_t*)0x0 = t985;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t986;
    *(uint8_t*)0x0 = t986;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t987;
    *(uint8_t*)0x0 = t987;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t988;
    *(uint8_t*)0x0 = t988;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t989;
    *(uint8_t*)0x0 = t989;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t990;
    *(uint8_t*)0x0 = t990;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t992;
    *(uint8_t*)0x0 = t992;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t993;
    *(uint8_t*)0x0 = t993;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t994;
    *(uint8_t*)0x0 = t994;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t995;
    *(uint8_t*)0x0 = t995;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t996;
    *(uint8_t*)0x0 = t996;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t997;
    *(uint8_t*)0x0 = t997;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t998;
    *(uint8_t*)0x0 = t998;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t999;
    *(uint8_t*)0x0 = t999;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1000;
    *(uint8_t*)0x0 = t1000;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1001;
    *(uint8_t*)0x0 = t1001;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1002;
    *(uint8_t*)0x0 = t1002;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1003;
    *(uint8_t*)0x0 = t1003;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1004;
    *(uint8_t*)0x0 = t1004;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1005;
    *(uint8_t*)0x0 = t1005;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1006;
    *(uint8_t*)0x0 = t1006;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1007;
    *(uint8_t*)0x0 = t1007;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1008;
    *(uint8_t*)0x0 = t1008;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1009;
    *(uint8_t*)0x0 = t1009;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1010;
    *(uint8_t*)0x0 = t1010;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1011;
    *(uint8_t*)0x0 = t1011;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1012;
    *(uint8_t*)0x0 = t1012;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1013;
    *(uint8_t*)0x0 = t1013;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1014;
    *(uint8_t*)0x0 = t1014;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1015;
    *(uint8_t*)0x0 = t1015;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1016;
    *(uint8_t*)0x0 = t1016;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1017;
    *(uint8_t*)0x0 = t1017;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1018;
    *(uint8_t*)0x0 = t1018;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1019;
    *(uint8_t*)0x0 = t1019;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1020;
    *(uint8_t*)0x0 = t1020;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1021;
    *(uint8_t*)0x0 = t1021;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1022;
    *(uint8_t*)0x0 = t1022;
```
