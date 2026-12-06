# Devirtualized pseudocode — chain bdll_1803981b8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803981b8` |
| seed | `0xb3e05d0b0b508ce4` |
| insns_emulated | `4502` |
| expected_insns | `2123` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x121a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1972 |
| raw mem_writes | 6498 |
| stmts after lifting | 3916 |
| constant-only writes before fold | 2007 |
| constant-only writes after fold  | 2007 |
| byte-stores coalesced | 191 |
| stmts killed by DCE | 1455 |
| CSE duplicate RHS avoided | 79 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.66 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xa33ef24f93e6a6ed
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0xa33ef24f93e6a6ed
   rsp = 0x7fff001feff8
   rip = 0x121c
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x0)
    t2 = (v2931 + v2048)
    t3 = concat(extract<63:8>(v2247), 0x1)
    t4 = concat(v4210, v4211, v4212, v4213, v4287, v4288, v4343, v4344)
    t5 = (v4602 - v4400)
    t6 = (v5359 ^ v5355)
    t7 = (v5361 * v5355)
    t8 = (v5372 >> 0x3c)
    t9 = (v5381 >> 0x20)
   t10 = (v5383 >> (zext<64>(extract<7:0>(v5374)) & 0x3f))
   t11 = (v5390 ^ v5368)
   t12 = (v5405 * v5355)
   t13 = (v5418 ^ v5416)
   t14 = (v5420 * v5416)
   t15 = (v5431 >> 0x3c)
   t16 = (v5440 >> 0x20)
   t17 = (v5442 >> (zext<64>(extract<7:0>(v5433)) & 0x3f))
   t18 = (v5449 ^ v5427)
   t19 = (v5456 * v5416)
   t20 = (v5412 ^ v5463)
   t21 = (v5474 ^ v5467)
   t22 = (v5485 ^ v5483)
   t23 = (v5487 * v5483)
   t24 = (v5498 >> 0x3c)
   t25 = (v5507 >> 0x20)
   t26 = (v5509 >> (zext<64>(extract<7:0>(v5500)) & 0x3f))
   t27 = (v5516 ^ v5494)
   t28 = (v5523 * v5483)
   t29 = (v5530 ^ v5463)
   t30 = (v5543 ^ v5541)
   t31 = (v5545 * v5541)
   t32 = (v5556 >> 0x3c)
   t33 = (v5565 >> 0x20)
   t34 = (v5567 >> (zext<64>(extract<7:0>(v5558)) & 0x3f))
   t35 = (v5581 ^ v5534)
   t36 = (v5583 | v5476)
   t37 = (v5574 ^ v5552)
   t38 = (v5597 * v5541)
   t39 = (v5604 ^ v5463)
   t40 = (v5615 ^ v5608)
   t41 = (v5617 | v5590)
   t42 = concat(0x0, ((v5678 == 1) ? 0x1 : 0x0))
   t43 = (v5357 ^ v5682)
   t44 = (v5684 * v5682)
   t45 = (v5695 >> 0x3c)
   t46 = (v5704 >> 0x20)
   t47 = (v5706 >> (zext<64>(extract<7:0>(v5697)) & 0x3f))
   t48 = (v5713 ^ v5691)
   t49 = (v5724 * v5682)
   t50 = (v5731 ^ v5463)
   t51 = (v5742 + v5735)
   t52 = zext<?>(v5752)
   t53 = (v5770 * v5753)
   t54 = (v5662 + v5778)
   t55 = (v5639 - v5795)
   t56 = (v5822 + v5814)
   t57 = (v5834 ^ v5832)
   t58 = (v5836 * v5832)
   t59 = (v5847 >> 0x3c)
   t60 = (v5856 >> 0x20)
   t61 = (v5858 >> (zext<64>(extract<7:0>(v5849)) & 0x3f))
   t62 = (v5865 ^ v5843)
   t63 = (v5881 ^ v5879)
   t64 = (v5883 * v5879)
   t65 = (v5894 >> 0x3c)
   t66 = (v5903 >> 0x20)
   t67 = (v5905 >> (zext<64>(extract<7:0>(v5896)) & 0x3f))
   t68 = (v5872 * v5832)
   t69 = (v5912 ^ v5890)
   t70 = (v5923 * v5879)
   t71 = (v5919 ^ v5930)
   t72 = concat(0x0, ((v5984 == 1) ? 0x1 : 0x0))
   t73 = (v6003 ^ v6001)
   t74 = (v6005 * v6001)
   t75 = (v6016 >> 0x3c)
   t76 = (v6025 >> 0x20)
   t77 = (v6027 >> (zext<64>(extract<7:0>(v6018)) & 0x3f))
   t78 = (v6034 ^ v6012)
   t79 = (v6041 * v6001)
   t80 = (v6048 ^ v5930)
   t81 = concat(0x98fee5d50b988e, ((v6067 == 1) ? 0x1 : 0x0))
   t82 = (v6077 ^ v6075)
   t83 = (v6079 * v6075)
   t84 = (v6090 >> 0x3c)
   t85 = (v6099 >> 0x20)
   t86 = (v6101 >> (zext<64>(extract<7:0>(v6092)) & 0x3f))
   t87 = (v6108 ^ v6086)
   t88 = (v6115 * v6075)
   t89 = zext<?>(v6126)
   t90 = concat(extract<63:8>(v6127), (((v5984 == 1) ? 0x1 : 0x0) & ((v6067 == 1) ? 0x1 : 0x0)))
   t91 = concat(extract<63:8>(v6127), 0x0)
   t92 = (v6122 ^ v5930)
   t93 = concat(0x0, ((v6165 == 1) ? 0x1 : 0x0))
   t94 = (v6201 | v5782)
   t95 = (v6224 * v6215)
   t96 = (v6184 - v6232)
   t97 = (v6236 + v5722)
   t98 = (v6252 ^ v6254)
   t99 = (v6256 * v6254)
  t100 = (v6267 >> 0x3c)
  t101 = (v6276 >> 0x20)
  t102 = (v6278 >> (zext<64>(extract<7:0>(v6269)) & 0x3f))
  t103 = (v6285 ^ v6263)
  t104 = (v6292 * v6254)
  t105 = (v6299 ^ v5930)
  t106 = -(v5778)
  t107 = (v6310 + v6303)
  t108 = (v6334 + v6326)
  t109 = (v6344 + v5795)
  t110 = (v6368 + v6360)
  t111 = (v6416 - v6423)
  t112 = (v6433 + v6425)
  t113 = (v6492 * v6494)
  t114 = (v6509 - v6496)
  t115 = (v6525 + v6517)
  t116 = (v6494 - v6496)
  t117 = (v6563 + v6555)
  t118 = (v6609 - v6611)
  t119 = (v6648 + v6611)
  t120 = (v6673 - v6680)
  t121 = (v6690 + v6682)
  t122 = (v6737 * v6730)
  t123 = (v6743 + v6739)
  t124 = (v6745 * v2978)
  t125 = (v6232 + v6759)
  t126 = (v6775 + v6767)
  t127 = zext<?>(v6900)
  t128 = zext<?>(v6954)
  t129 = concat(extract<63:8>(v6955), (((v6165 == 1) ? 0x1 : 0x0) & ((v6067 == 1) ? 0x1 : 0x0)))
  t130 = concat(extract<63:8>(v6955), 0x0)
  t131 = (v7237 + v6303)
  t132 = (v7239 + v7263)
  t133 = (v7417 * v5753)
  t134 = -(v7425)
  t135 = (v7437 + v7429)
  t136 = (v7459 + v7451)
  t137 = (v7497 + v7425)
  t138 = (v7529 + v7521)
  t139 = (v7531 + v6391)
  t140 = (v7818 ^ v2055)
  t141 = (v7965 * v7920)
  t142 = (v7971 & v7967)
  t143 = (v7963 + v7967)
  t144 = (v7980 & v7982)
  t145 = (v7998 >> 0x27)
  t146 = zext<?>(v8015)
  t147 = (v8016 << 0x27)
  t148 = (v7984 - v7748)
  t149 = (v8031 + v8024)
  t150 = (v8475 - v8477)
  t151 = (v8479 + v8468)
  t152 = (v8495 + v8487)
  t153 = (v8509 - v8477)
  t154 = (v8563 & v8554)
  t155 = zext<?>(v8593)
  t156 = (v8594 << 0x27)
  t157 = (v8602 | v8571)
  t158 = (v8629 * v7881)
  t159 = zext<?>(v8652)
  t160 = zext<?>(v8660)
  t161 = zext<?>(v8665)
  t162 = zext<?>(v8672)
  t163 = (v8681 - v8616)
  t164 = zext<?>(v8717)
  t165 = zext<?>(v8725)
  t166 = zext<?>(v8775)
  t167 = zext<?>(v8783)
  t168 = zext<?>(v8796)
  t169 = concat(0x0, (((~(v8813) & ~(v8817)) == 1) ? 0x1 : 0x0))
  t170 = concat(0x0, (((~(v8830) & ~(v8834)) == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v8838)
  t172 = zext<?>(v8849)
  t173 = zext<?>(v8858)
  t174 = zext<?>(v8869)
  t175 = zext<?>(v8877)
  t176 = zext<?>(v8892)
  t177 = zext<?>(v8900)
  t178 = zext<?>(v8933)
  t179 = zext<?>(v8936)
  t180 = zext<?>(v8951)
  t181 = zext<?>(v8962)
  t182 = concat(0x0, (((~(v8986) & ~(v8990)) == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v8994)
  t184 = concat(0x0, ((v9015 == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v9019)
  t186 = zext<?>(v9022)
  t187 = zext<?>(v9030)
  t188 = concat(0x0, (((~(v9047) & ~(v9051)) == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v9055)
  t190 = zext<?>(v9064)
  t191 = concat(0x0, ((v9085 == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v9089)
  t193 = zext<?>(v9092)
  t194 = zext<?>(v9100)
  t195 = zext<?>(v9108)
  t196 = zext<?>(v9119)
  t197 = zext<?>(v9127)
  t198 = zext<?>(v9136)
  t199 = zext<?>(v9145)
  t200 = zext<?>(v9153)
  t201 = zext<?>(v9163)
  t202 = zext<?>(v9171)
  t203 = zext<?>(v9197)
  t204 = zext<?>(v9205)
  t205 = concat(extract<63:8>(v8963), (((~(v9215) & ~(v9219)) == 1) ? 0x1 : 0x0))
  t206 = concat(0x0, (((v9015 == 1) ? 0x1 : 0x0) & (((~(v8813) & ~(v8817)) == 1) ? 0x1 : 0x0)))
  t207 = concat(0x0, ((((~(v8986) & ~(v8990)) == 1) ? 0x1 : 0x0) | (((v9015 == 1) ? 0x1 : 0x0) & (((~(v8813) & ~(v8817)) == 1) ? 0x1 : 0x0))))
  t208 = zext<?>(v9237)
  t209 = concat(extract<63:8>(v9238), ((v9251 == 1) ? 0x1 : 0x0))
  t210 = concat(extract<63:8>(v9238), (((v9251 == 1) ? 0x1 : 0x0) & ((((~(v8986) & ~(v8990)) == 1) ? 0x1 : 0x0) | (((v9015 == 1) ? 0x1 : 0x0) & (((~(v8813) & ~(v8817)) == 1) ? 0x1 : 0x0)))))
  t211 = concat(extract<63:8>(v9238), ((((v9251 == 1) ? 0x1 : 0x0) & ((((~(v8986) & ~(v8990)) == 1) ? 0x1 : 0x0) | (((v9015 == 1) ? 0x1 : 0x0) & (((~(v8813) & ~(v8817)) == 1) ? 0x1 : 0x0)))) | (((~(v9215) & ~(v9219)) == 1) ? 0x1 : 0x0)))
  t212 = concat(0x0, (((~(v9271) & ~(v9275)) == 1) ? 0x1 : 0x0))
  t213 = concat(0x0, (((v9085 == 1) ? 0x1 : 0x0) & (((~(v8830) & ~(v8834)) == 1) ? 0x1 : 0x0)))
  t214 = concat(0x0, ((((~(v9047) & ~(v9051)) == 1) ? 0x1 : 0x0) | (((v9085 == 1) ? 0x1 : 0x0) & (((~(v8830) & ~(v8834)) == 1) ? 0x1 : 0x0))))
  t215 = zext<?>(v9293)
  t216 = zext<?>(v9302)
  t217 = concat(extract<63:8>(v9303), ((v9316 == 1) ? 0x1 : 0x0))
  t218 = concat(extract<63:8>(v9303), (((v9316 == 1) ? 0x1 : 0x0) & ((((~(v9047) & ~(v9051)) == 1) ? 0x1 : 0x0) | (((v9085 == 1) ? 0x1 : 0x0) & (((~(v8830) & ~(v8834)) == 1) ? 0x1 : 0x0)))))
  t219 = concat(extract<63:8>(v9303), ((((v9316 == 1) ? 0x1 : 0x0) & ((((~(v9047) & ~(v9051)) == 1) ? 0x1 : 0x0) | (((v9085 == 1) ? 0x1 : 0x0) & (((~(v8830) & ~(v8834)) == 1) ? 0x1 : 0x0)))) | (((~(v9271) & ~(v9275)) == 1) ? 0x1 : 0x0)))
  t220 = concat(extract<63:8>(v9303), (((((v9316 == 1) ? 0x1 : 0x0) & ((((~(v9047) & ~(v9051)) == 1) ? 0x1 : 0x0) | (((v9085 == 1) ? 0x1 : 0x0) & (((~(v8830) & ~(v8834)) == 1) ? 0x1 : 0x0)))) | (((~(v9271) & ~(v9275)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9205)))
  t221 = concat(extract<63:8>(v9198), extract<7:0>(v9197))
  t222 = concat(extract<63:8>(v9198), (extract<7:0>(v9197) + ((((v9251 == 1) ? 0x1 : 0x0) & ((((~(v8986) & ~(v8990)) == 1) ? 0x1 : 0x0) | (((v9015 == 1) ? 0x1 : 0x0) & (((~(v8813) & ~(v8817)) == 1) ? 0x1 : 0x0)))) | (((~(v9215) & ~(v9219)) == 1) ? 0x1 : 0x0))))
  t223 = concat(extract<63:8>(v9198), ((extract<7:0>(v9197) + ((((v9251 == 1) ? 0x1 : 0x0) & ((((~(v8986) & ~(v8990)) == 1) ? 0x1 : 0x0) | (((v9015 == 1) ? 0x1 : 0x0) & (((~(v8813) & ~(v8817)) == 1) ? 0x1 : 0x0)))) | (((~(v9215) & ~(v9219)) == 1) ? 0x1 : 0x0))) - (((((v9316 == 1) ? 0x1 : 0x0) & ((((~(v9047) & ~(v9051)) == 1) ? 0x1 : 0x0) | (((v9085 == 1) ? 0x1 : 0x0) & (((~(v8830) & ~(v8834)) == 1) ? 0x1 : 0x0)))) | (((~(v9271) & ~(v9275)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9205))))
  t224 = zext<?>(v9367)
  t225 = zext<?>(v9370)
  t226 = zext<?>(v9380)
  t227 = zext<?>(v9388)
  t228 = (v9438 * v7920)
  t229 = (v9451 ^ v9449)
  t230 = (v9455 * v9449)
  t231 = (v9466 >> 0x3c)
  t232 = (v9475 >> 0x20)
  t233 = (v9477 >> (zext<64>(extract<7:0>(v9468)) & 0x3f))
  t234 = (v9484 ^ v9462)
  t235 = (v9501 * v9449)
  t236 = (v9514 ^ v9512)
  t237 = (v9516 * v9512)
  t238 = (v9527 >> 0x3c)
  t239 = (v9536 >> 0x20)
  t240 = (v9538 >> (zext<64>(extract<7:0>(v9529)) & 0x3f))
  t241 = (v9545 ^ v9523)
  t242 = (v9552 * v9512)
  t243 = (v9508 ^ v9559)
  t244 = (v9570 ^ v9563)
  t245 = (v9581 ^ v9579)
  t246 = (v9596 * v9579)
  t247 = (v9607 >> 0x3c)
  t248 = (v9616 >> 0x20)
  t249 = (v9618 >> (zext<64>(extract<7:0>(v9609)) & 0x3f))
  t250 = (v9625 ^ v9603)
  t251 = (v9632 * v9579)
  t252 = (v9639 ^ v9559)
  t253 = (v9650 ^ v9643)
  t254 = (v9652 | v9572)
  t255 = concat(0x0, ((v9671 == 1) ? 0x1 : 0x0))
  t256 = (v9677 ^ v9675)
  t257 = (v9679 * v9675)
  t258 = (v9690 >> 0x3c)
  t259 = (v9699 >> 0x20)
  t260 = (v9701 >> (zext<64>(extract<7:0>(v9692)) & 0x3f))
  t261 = (v9708 ^ v9686)
  t262 = (v9715 * v9675)
  t263 = (v9722 ^ v9559)
  t264 = concat(0x0, ((v9741 == 1) ? 0x1 : 0x0))
  t265 = zext<?>(v9747)
  t266 = (v9493 * v9748)
  t267 = (v9774 - v9755)
  t268 = (v9813 * v9748)
  t269 = (v9831 + v9823)
  t270 = (v9755 + v9418)
  t271 = (v10141 * v10143)
  t272 = (v10335 ^ v10331)
  t273 = (v10337 * v10331)
  t274 = (v10348 >> 0x3c)
  t275 = (v10357 >> 0x20)
  t276 = (v10359 >> (zext<64>(extract<7:0>(v10350)) & 0x3f))
  t277 = (v10366 ^ v10344)
  t278 = (v10382 ^ v10380)
  t279 = (v10384 * v10380)
  t280 = (v10395 >> 0x3c)
  t281 = (v10404 >> 0x20)
  t282 = (v10406 >> (zext<64>(extract<7:0>(v10397)) & 0x3f))
  t283 = (v10373 * v10331)
  t284 = (v10413 ^ v10391)
  t285 = (v10424 * v10380)
  t286 = (v10437 ^ v10435)
  t287 = (v10439 * v10435)
  t288 = (v10450 >> 0x3c)
  t289 = (v10459 >> 0x20)
  t290 = (v10461 >> (zext<64>(extract<7:0>(v10452)) & 0x3f))
  t291 = (v10468 ^ v10446)
  t292 = (v10475 * v10435)
  t293 = (v10482 ^ v10431)
  t294 = (v10493 ^ v10486)
  t295 = (v10504 ^ v10502)
  t296 = (v10506 * v10502)
  t297 = (v10517 >> 0x3c)
  t298 = (v10526 >> 0x20)
  t299 = (v10528 >> (zext<64>(extract<7:0>(v10519)) & 0x3f))
  t300 = (v10535 ^ v10513)
  t301 = (v10542 * v10502)
  t302 = (v10549 ^ v10431)
  t303 = (v10560 ^ v10553)
  t304 = (v10586 * v10143)
  t305 = (v10588 + v7850)
  t306 = (v10420 ^ v10431)
  t307 = (v10632 + v10614)
  t308 = (v10562 | v10495)
  t309 = concat(0x0, ((v10654 == 1) ? 0x1 : 0x0))
  t310 = (v10333 ^ v10658)
  t311 = (v10660 * v10658)
  t312 = (v10671 >> 0x3c)
  t313 = (v10680 >> 0x20)
  t314 = (v10684 >> (zext<64>(extract<7:0>(v10673)) & 0x3f))
  t315 = (v10691 ^ v10682)
  t316 = (v10711 * v10658)
  t317 = (v10718 ^ v10431)
  t318 = concat(0x0, ((v10744 == 1) ? 0x1 : 0x0))
  t319 = (v10750 ^ v10748)
  t320 = (v10752 * v10748)
  t321 = (v10763 >> 0x3c)
  t322 = (v10772 >> 0x20)
  t323 = (v10774 >> (zext<64>(extract<7:0>(v10765)) & 0x3f))
  t324 = zext<?>(v10801)
  t325 = (v10781 ^ v10759)
  t326 = (v10820 * v10748)
  t327 = (v10827 ^ v9559)
  t328 = (v10634 * v10802)
  t329 = (v10875 - v10849)
  t330 = (v10897 - v10889)
  t331 = (v10907 + v10899)
  t332 = (v11344 - v11336)
  t333 = (v11354 + v11346)
  t334 = (v11472 - v11470)
  t335 = (v11446 - v11336)
  t336 = (v11525 + v11517)
  t337 = (v11648 * v11650)
  t338 = (v11652 + v11611)
  t339 = (v11595 - v11336)
  t340 = (v11748 + v11740)
  t341 = (v11470 + v7582)
  t342 = (v11774 + v11797)
  t343 = (v11826 - v11613)
  t344 = (v11836 + v11828)
  t345 = (v11879 + v11873)
  t346 = zext<?>(v12027)
  t347 = zext<?>(v12032)
  t348 = zext<?>(v12041)
  t349 = (v12050 * v12042)
  t350 = (v12056 - v11930)
  t351 = (v12058 + v12077)
  t352 = (v12079 * v11650)
  t353 = (v11930 + v12081)
  t354 = (v12077 - v12085)
  t355 = (v12052 + v12087)
  t356 = (v11945 - v12085)
  t357 = (v12125 + v12117)
  t358 = (v12139 ^ v12135)
  t359 = (v12141 * v12135)
  t360 = (v12152 >> 0x3c)
  t361 = (v12161 >> 0x20)
  t362 = (v12163 >> (zext<64>(extract<7:0>(v12154)) & 0x3f))
  t363 = (v12087 + v12025)
  t364 = (v12137 ^ v12185)
  t365 = (v12187 * v12185)
  t366 = (v12198 >> 0x3c)
  t367 = (v12194 >> 0x20)
  t368 = (v12209 >> (zext<64>(extract<7:0>(v12202)) & 0x3f))
  t369 = (v12170 ^ v12148)
  t370 = (v12223 * v12135)
  t371 = (v12216 ^ v12200)
  t372 = (v12234 * v12185)
  t373 = (v12241 ^ v12230)
  t374 = (v12252 ^ v12245)
  t375 = (v12261 * v12254)
  t376 = (v12267 * v12269)
  t377 = (v12289 + v12281)
  t378 = (v12291 + v12263)
  t379 = (v12307 * v12269)
  t380 = (v12309 + v11963)
  t381 = (v12323 + v12321)
  t382 = -(v12269)
  t383 = (v12357 + v11954)
  t384 = (v12373 - v12085)
  t385 = (v12423 - v12391)
  t386 = (v12441 + v12449)
  t387 = (v12493 + v12485)
  t388 = (v12391 + v12505)
  t389 = (v12611 - v12613)
  t390 = (v12623 * v12625)
  t391 = (v12658 * v12615)
  t392 = (v12669 - v12613)
  t393 = (v12613 + v12665)
  t394 = (v12671 - v12665)
  t395 = (v12615 - v12665)
  t396 = (v12818 + v12810)
  t397 = (v12893 - v11923)
  t398 = (v12895 + v12903)
  t399 = (v12931 * v12905)
  t400 = (v12938 + v12505)
  t401 = (v12631 * v12967)
  t402 = (v12987 - v12979)
  t403 = (v12967 - v13003)
  t404 = (v13019 - v12979)
  t405 = (v13031 - v12979)
  t406 = (v13166 + v13168)
  t407 = (v13172 - v13170)
  t408 = (v13194 - v13186)
  t409 = (v13204 + v13196)
  t410 = (v13218 - v13186)
  t411 = (v13238 + v13236)
  t412 = (v13186 + v13166)
  t413 = (v13256 - v13248)
  t414 = (v13328 + v13278)
  t415 = (v13409 - v13424)
  t416 = (v13462 + v13454)
  t417 = (v13488 + v13480)
  t418 = (v13533 + v13525)
  t419 = (v13568 + v12627)
  t420 = (v13570 + 0x3b790)
  t421 = (v13598 + v13590)
  t422 = (v13620 + v13612)
  t423 = (v13634 + v13642)
  t424 = (v13658 + v13650)
  t425 = (v13672 + v13642)
  t426 = (v13734 + v11807)
  t427 = (v13750 + v13742)
  t428 = extract<63:56>(v2059)
  t429 = extract<55:48>(v2059)
  t430 = extract<47:40>(v2059)
  t431 = extract<39:32>(v2059)
  t432 = extract<31:24>(v2059)
  t433 = extract<23:16>(v2059)
  t434 = extract<15:8>(v2059)
  t435 = extract<63:56>(v2050)
  t436 = extract<55:48>(v2050)
  t437 = extract<47:40>(v2050)
  t438 = extract<39:32>(v2050)
  t439 = extract<31:24>(v2050)
  t440 = extract<23:16>(v2050)
  t441 = extract<15:8>(v2050)
  t442 = extract<63:56>(v2056)
  t443 = extract<55:48>(v2056)
  t444 = extract<47:40>(v2056)
  t445 = extract<39:32>(v2056)
  t446 = extract<31:24>(v2056)
  t447 = extract<23:16>(v2056)
  t448 = extract<15:8>(v2056)
  t449 = extract<63:56>(v2048)
  t450 = extract<55:48>(v2048)
  t451 = extract<47:40>(v2048)
  t452 = extract<39:32>(v2048)
  t453 = extract<31:24>(v2048)
  t454 = extract<23:16>(v2048)
  t455 = extract<15:8>(v2048)
  t456 = extract<63:56>(v2049)
  t457 = extract<55:48>(v2049)
  t458 = extract<47:40>(v2049)
  t459 = extract<39:32>(v2049)
  t460 = extract<31:24>(v2049)
  t461 = extract<23:16>(v2049)
  t462 = extract<15:8>(v2049)
  t463 = extract<63:56>(v2055)
  t464 = extract<55:48>(v2055)
  t465 = extract<47:40>(v2055)
  t466 = extract<39:32>(v2055)
  t467 = extract<31:24>(v2055)
  t468 = extract<23:16>(v2055)
  t469 = extract<15:8>(v2055)
  t470 = extract<63:56>(v2054)
  t471 = extract<55:48>(v2054)
  t472 = extract<47:40>(v2054)
  t473 = extract<39:32>(v2054)
  t474 = extract<31:24>(v2054)
  t475 = extract<23:16>(v2054)
  t476 = extract<15:8>(v2054)
  t477 = extract<63:56>(v2051)
  t478 = extract<55:48>(v2051)
  t479 = extract<47:40>(v2051)
  t480 = extract<39:32>(v2051)
  t481 = extract<31:24>(v2051)
  t482 = extract<23:16>(v2051)
  t483 = extract<15:8>(v2051)
  t484 = extract<63:56>(v2247)
  t485 = extract<55:48>(v2247)
  t486 = extract<47:40>(v2247)
  t487 = extract<39:32>(v2247)
  t488 = extract<31:24>(v2247)
  t489 = extract<23:16>(v2247)
  t490 = extract<15:8>(v2247)
  t491 = extract<63:56>(v2058)
  t492 = extract<55:48>(v2058)
  t493 = extract<47:40>(v2058)
  t494 = extract<39:32>(v2058)
  t495 = extract<31:24>(v2058)
  t496 = extract<23:16>(v2058)
  t497 = extract<15:8>(v2058)
  t498 = extract<63:56>(v2053)
  t499 = extract<55:48>(v2053)
  t500 = extract<47:40>(v2053)
  t501 = extract<39:32>(v2053)
  t502 = extract<31:24>(v2053)
  t503 = extract<23:16>(v2053)
  t504 = extract<15:8>(v2053)
  t505 = extract<63:56>(v2057)
  t506 = extract<55:48>(v2057)
  t507 = extract<47:40>(v2057)
  t508 = extract<39:32>(v2057)
  t509 = extract<31:24>(v2057)
  t510 = extract<23:16>(v2057)
  t511 = extract<15:8>(v2057)
  t512 = extract<63:56>(v2805)
  t513 = extract<55:48>(v2805)
  t514 = extract<47:40>(v2805)
  t515 = extract<39:32>(v2805)
  t516 = extract<31:24>(v2805)
  t517 = extract<23:16>(v2805)
  t518 = extract<15:8>(v2805)
  t519 = extract<63:56>(v2818)
  t520 = extract<55:48>(v2818)
  t521 = extract<47:40>(v2818)
  t522 = extract<39:32>(v2818)
  t523 = extract<31:24>(v2818)
  t524 = extract<23:16>(v2818)
  t525 = extract<15:8>(v2818)
  t526 = extract<63:56>(v2933)
  t527 = extract<55:48>(v2933)
  t528 = extract<47:40>(v2933)
  t529 = extract<39:32>(v2933)
  t530 = extract<31:24>(v2933)
  t531 = extract<23:16>(v2933)
  t532 = extract<15:8>(v2933)
  t533 = extract<63:56>(v2952)
  t534 = extract<55:48>(v2952)
  t535 = extract<47:40>(v2952)
  t536 = extract<39:32>(v2952)
  t537 = extract<31:24>(v2952)
  t538 = extract<23:16>(v2952)
  t539 = extract<15:8>(v2952)
  t540 = extract<63:56>(v2965)
  t541 = extract<55:48>(v2965)
  t542 = extract<47:40>(v2965)
  t543 = extract<39:32>(v2965)
  t544 = extract<31:24>(v2965)
  t545 = extract<23:16>(v2965)
  t546 = extract<15:8>(v2965)
  t547 = extract<63:56>(v3006)
  t548 = extract<55:48>(v3006)
  t549 = extract<47:40>(v3006)
  t550 = extract<39:32>(v3006)
  t551 = extract<31:24>(v3006)
  t552 = extract<23:16>(v3006)
  t553 = extract<15:8>(v3006)
  t554 = extract<63:56>(v2978)
  t555 = extract<55:48>(v2978)
  t556 = extract<47:40>(v2978)
  t557 = extract<39:32>(v2978)
  t558 = extract<31:24>(v2978)
  t559 = extract<23:16>(v2978)
  t560 = extract<15:8>(v2978)
  t561 = extract<63:56>(v3071)
  t562 = extract<55:48>(v3071)
  t563 = extract<47:40>(v3071)
  t564 = extract<39:32>(v3071)
  t565 = extract<31:24>(v3071)
  t566 = extract<23:16>(v3071)
  t567 = extract<15:8>(v3071)
  t568 = extract<15:0>(v3006)
  t569 = extract<31:24>(v4284)
  t570 = extract<23:16>(v4284)
  t571 = extract<15:8>(v4284)
  t572 = extract<31:0>(v4284)
  t573 = extract<15:0>(v4284)
  t574 = (extract<31:0>(v5680) & 0x1)
  t575 = extract<63:56>(v5753)
  t576 = extract<55:48>(v5753)
  t577 = extract<47:40>(v5753)
  t578 = extract<39:32>(v5753)
  t579 = extract<31:24>(v5752)
  t580 = extract<23:16>(v5752)
  t581 = extract<15:8>(v5752)
  t582 = extract<63:56>(v5795)
  t583 = extract<55:48>(v5795)
  t584 = extract<47:40>(v5795)
  t585 = extract<39:32>(v5795)
  t586 = extract<31:24>(v5795)
  t587 = extract<23:16>(v5795)
  t588 = extract<15:8>(v5795)
  t589 = (v5962 - v5969)
  t590 = (v6052 - v6059)
  t591 = ((v6067 == 1) ? 0x1 : 0x0)
  t592 = extract<31:0>(v5988)
  t593 = (v6143 - v6150)
  t594 = extract<31:0>(v6167)
  t595 = extract<63:56>(v6391)
  t596 = extract<55:48>(v6391)
  t597 = extract<47:40>(v6391)
  t598 = extract<39:32>(v6391)
  t599 = extract<31:24>(v6391)
  t600 = extract<23:16>(v6391)
  t601 = extract<15:8>(v6391)
  t602 = extract<63:56>(v6399)
  t603 = extract<55:48>(v6399)
  t604 = extract<47:40>(v6399)
  t605 = extract<39:32>(v6399)
  t606 = extract<31:24>(v6399)
  t607 = extract<23:16>(v6399)
  t608 = extract<15:8>(v6399)
  t609 = extract<63:56>(v6460)
  t610 = extract<55:48>(v6460)
  t611 = extract<47:40>(v6460)
  t612 = extract<39:32>(v6460)
  t613 = extract<31:24>(v6460)
  t614 = extract<23:16>(v6460)
  t615 = extract<15:8>(v6460)
  t616 = extract<63:56>(v6577)
  t617 = extract<55:48>(v6577)
  t618 = extract<47:40>(v6577)
  t619 = extract<39:32>(v6577)
  t620 = extract<31:24>(v6577)
  t621 = extract<23:16>(v6577)
  t622 = extract<15:8>(v6577)
  t623 = extract<63:56>(v6652)
  t624 = extract<55:48>(v6652)
  t625 = extract<47:40>(v6652)
  t626 = extract<39:32>(v6652)
  t627 = extract<31:24>(v6652)
  t628 = extract<23:16>(v6652)
  t629 = extract<15:8>(v6652)
  t630 = extract<63:56>(v6704)
  t631 = extract<55:48>(v6704)
  t632 = extract<47:40>(v6704)
  t633 = extract<39:32>(v6704)
  t634 = extract<31:24>(v6704)
  t635 = extract<23:16>(v6704)
  t636 = extract<15:8>(v6704)
  t637 = (0x1 | v5752)
  t638 = extract<63:56>(v6753)
  t639 = extract<55:48>(v6753)
  t640 = extract<47:40>(v6753)
  t641 = extract<39:32>(v6753)
  t642 = extract<31:24>(v6753)
  t643 = extract<23:16>(v6753)
  t644 = extract<15:8>(v6753)
  t645 = extract<63:56>(v6785)
  t646 = extract<55:48>(v6785)
  t647 = extract<47:40>(v6785)
  t648 = extract<39:32>(v6785)
  t649 = extract<31:24>(v6785)
  t650 = extract<23:16>(v6785)
  t651 = extract<15:8>(v6785)
  t652 = extract<63:56>(v7555)
  t653 = extract<55:48>(v7555)
  t654 = extract<47:40>(v7555)
  t655 = extract<39:32>(v7555)
  t656 = extract<31:24>(v7555)
  t657 = extract<23:16>(v7555)
  t658 = extract<15:8>(v7555)
  t659 = extract<63:56>(v7582)
  t660 = extract<55:48>(v7582)
  t661 = extract<47:40>(v7582)
  t662 = extract<39:32>(v7582)
  t663 = extract<31:24>(v7582)
  t664 = extract<23:16>(v7582)
  t665 = extract<15:8>(v7582)
  t666 = extract<63:56>(v7595)
  t667 = extract<55:48>(v7595)
  t668 = extract<47:40>(v7595)
  t669 = extract<39:32>(v7595)
  t670 = extract<31:24>(v7595)
  t671 = extract<23:16>(v7595)
  t672 = extract<15:8>(v7595)
  t673 = extract<63:56>(v7837)
  t674 = extract<55:48>(v7837)
  t675 = extract<47:40>(v7837)
  t676 = extract<39:32>(v7837)
  t677 = extract<31:24>(v7837)
  t678 = extract<23:16>(v7837)
  t679 = extract<15:8>(v7837)
  t680 = extract<63:56>(v7850)
  t681 = extract<55:48>(v7850)
  t682 = extract<47:40>(v7850)
  t683 = extract<39:32>(v7850)
  t684 = extract<31:24>(v7850)
  t685 = extract<23:16>(v7850)
  t686 = extract<15:8>(v7850)
  t687 = extract<63:56>(v7881)
  t688 = extract<55:48>(v7881)
  t689 = extract<47:40>(v7881)
  t690 = extract<39:32>(v7881)
  t691 = extract<31:24>(v7881)
  t692 = extract<23:16>(v7881)
  t693 = extract<15:8>(v7881)
  t694 = extract<63:56>(v7894)
  t695 = extract<55:48>(v7894)
  t696 = extract<47:40>(v7894)
  t697 = extract<39:32>(v7894)
  t698 = extract<31:24>(v7894)
  t699 = extract<23:16>(v7894)
  t700 = extract<15:8>(v7894)
  t701 = extract<63:56>(v7907)
  t702 = extract<55:48>(v7907)
  t703 = extract<47:40>(v7907)
  t704 = extract<39:32>(v7907)
  t705 = extract<31:24>(v7907)
  t706 = extract<23:16>(v7907)
  t707 = extract<15:8>(v7907)
  t708 = extract<63:56>(v7920)
  t709 = extract<55:48>(v7920)
  t710 = extract<47:40>(v7920)
  t711 = extract<39:32>(v7920)
  t712 = extract<31:24>(v7920)
  t713 = extract<23:16>(v7920)
  t714 = extract<15:8>(v7920)
  t715 = extract<63:56>(v7933)
  t716 = extract<55:48>(v7933)
  t717 = extract<47:40>(v7933)
  t718 = extract<39:32>(v7933)
  t719 = extract<31:24>(v7933)
  t720 = extract<23:16>(v7933)
  t721 = extract<15:8>(v7933)
  t722 = extract<63:56>(v7946)
  t723 = extract<55:48>(v7946)
  t724 = extract<47:40>(v7946)
  t725 = extract<39:32>(v7946)
  t726 = extract<31:24>(v7946)
  t727 = extract<23:16>(v7946)
  t728 = extract<15:8>(v7946)
  t729 = (v7984 - v7973)
  t730 = ((0x1c7586c + extract<31:0>(v8000)) + zext<?>(v8009))
  t731 = (extract<31:0>(v8000) + zext<?>(v8587))
  t732 = extract<63:56>(v8609)
  t733 = extract<55:48>(v8609)
  t734 = extract<47:40>(v8609)
  t735 = extract<39:32>(v8609)
  t736 = extract<31:24>(v8609)
  t737 = extract<23:16>(v8609)
  t738 = extract<15:8>(v8609)
  t739 = (0x219ecc75 & extract<31:0>(v8631))
  t740 = extract<31:0>((v8653 * 0x2))
  t741 = extract<31:0>((v8462 + v8631))
  t742 = (v8665 - v8660)
  t743 = extract<63:56>(v8691)
  t744 = extract<55:48>(v8691)
  t745 = extract<47:40>(v8691)
  t746 = extract<39:32>(v8691)
  t747 = extract<31:24>(v8691)
  t748 = extract<23:16>(v8691)
  t749 = extract<15:8>(v8691)
  t750 = (v8665 & 0x3ff)
  t751 = (v8672 & 0x3ff)
  t752 = extract<63:56>(v8631)
  t753 = extract<55:48>(v8631)
  t754 = extract<47:40>(v8631)
  t755 = extract<39:32>(v8631)
  t756 = extract<31:24>(v8631)
  t757 = extract<23:16>(v8631)
  t758 = extract<15:8>(v8631)
  t759 = (extract<31:0>(v8631) >> 0xa)
  t760 = (0x867b3 + v8775)
  t761 = (v8652 >> 0x9)
  t762 = (0x75 - extract<15:0>(v8717))
  t763 = (extract<15:0>(v8725) - extract<15:0>(v8717))
  t764 = (v8783 + extract<31:0>(v8819))
  t765 = (v8838 - v8796)
  t766 = (v8849 - extract<31:0>(v8836))
  t767 = (v8858 << 0xa)
  t768 = (v8869 | v8725)
  t769 = extract<31:24>(v8877)
  t770 = extract<23:16>(v8877)
  t771 = extract<15:8>(v8877)
  t772 = (v8838 & 0x3ff)
  t773 = (v8858 & 0x3ff)
  t774 = extract<31:0>(v8668)
  t775 = (v8933 >> 0x14)
  t776 = extract<31:24>(v8936)
  t777 = extract<23:16>(v8936)
  t778 = extract<15:8>(v8936)
  t779 = (0x219 + v8936)
  t780 = (v8652 >> 0x13)
  t781 = extract<31:24>(v8962)
  t782 = extract<23:16>(v8962)
  t783 = extract<15:8>(v8962)
  t784 = (0x3b3 - extract<15:0>(v8892))
  t785 = (v8775 + extract<31:0>(v8819))
  t786 = (v8994 & 0x3ff)
  t787 = extract<31:0>(v9017)
  t788 = (v9019 & extract<31:0>(v8819))
  t789 = (v9022 | extract<31:0>(v8992))
  t790 = (extract<15:0>(v8900) - extract<15:0>(v8892))
  t791 = (v8796 + extract<31:0>(v8836))
  t792 = -(v9055)
  t793 = (v9064 & 0x3ff)
  t794 = extract<31:0>(v9087)
  t795 = (v9089 & extract<31:0>(v8836))
  t796 = (v9092 | extract<31:0>(v9053))
  t797 = (v8951 + v9030)
  t798 = (v9108 & 0x3ff)
  t799 = (v9108 - v8962)
  t800 = (v9127 - v9100)
  t801 = (0x3ff & v9136)
  t802 = (v9136 << 0x14)
  t803 = (v8877 & 0xfffff)
  t804 = (v9163 | v9153)
  t805 = extract<31:24>(v9171)
  t806 = extract<23:16>(v9171)
  t807 = extract<15:8>(v9171)
  t808 = (extract<31:0>(v9195) >> 0x1e)
  t809 = (v8652 >> 0x1d)
  t810 = (0x219 - extract<15:0>(v9119))
  t811 = (v9030 + v8936)
  t812 = (v9237 & 0x3ff)
  t813 = (extract<15:0>(v9145) - extract<15:0>(v9119))
  t814 = (v9100 + v8962)
  t815 = -(v9293)
  t816 = (v9302 & 0x3ff)
  t817 = ((extract<7:0>(v9197) + ((((v9251 == 1) ? 0x1 : 0x0) & ((((~(v8986) & ~(v8990)) == 1) ? 0x1 : 0x0) | (((v9015 == 1) ? 0x1 : 0x0) & (((~(v8813) & ~(v8817)) == 1) ? 0x1 : 0x0)))) | (((~(v9215) & ~(v9219)) == 1) ? 0x1 : 0x0))) - (((((v9316 == 1) ? 0x1 : 0x0) & ((((~(v9047) & ~(v9051)) == 1) ? 0x1 : 0x0) | (((v9085 == 1) ? 0x1 : 0x0) & (((~(v8830) & ~(v8834)) == 1) ? 0x1 : 0x0)))) | (((~(v9271) & ~(v9275)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9205)))
  t818 = zext<?>(v9366)
  t819 = (v9367 << 0x1e)
  t820 = (v9171 & 0x3fffffff)
  t821 = (v9380 | v9370)
  t822 = extract<31:24>(v9388)
  t823 = extract<23:16>(v9388)
  t824 = extract<15:8>(v9388)
  t825 = extract<63:56>(v9453)
  t826 = extract<55:48>(v9453)
  t827 = extract<47:40>(v9453)
  t828 = extract<39:32>(v9453)
  t829 = extract<31:24>(v9453)
  t830 = extract<23:16>(v9453)
  t831 = extract<15:8>(v9453)
  t832 = (v9726 - v9733)
  t833 = (extract<31:0>(v9745) & extract<31:0>(v9673))
  t834 = extract<63:56>(v9748)
  t835 = extract<55:48>(v9748)
  t836 = extract<47:40>(v9748)
  t837 = extract<39:32>(v9748)
  t838 = extract<31:24>(v9747)
  t839 = extract<23:16>(v9747)
  t840 = extract<15:8>(v9747)
  t841 = extract<63:56>(v9847)
  t842 = extract<55:48>(v9847)
  t843 = extract<47:40>(v9847)
  t844 = extract<39:32>(v9847)
  t845 = extract<31:24>(v9847)
  t846 = extract<23:16>(v9847)
  t847 = extract<15:8>(v9847)
  t848 = extract<63:56>(v10145)
  t849 = extract<55:48>(v10145)
  t850 = extract<47:40>(v10145)
  t851 = extract<39:32>(v10145)
  t852 = extract<31:24>(v10145)
  t853 = extract<23:16>(v10145)
  t854 = extract<15:8>(v10145)
  t855 = extract<63:56>(v10614)
  t856 = extract<55:48>(v10614)
  t857 = extract<47:40>(v10614)
  t858 = extract<39:32>(v10614)
  t859 = extract<31:24>(v10614)
  t860 = extract<23:16>(v10614)
  t861 = extract<15:8>(v10614)
  t862 = (v10722 - v10729)
  t863 = extract<63:56>(v10604)
  t864 = extract<55:48>(v10604)
  t865 = extract<47:40>(v10604)
  t866 = extract<39:32>(v10604)
  t867 = extract<31:24>(v10604)
  t868 = extract<23:16>(v10604)
  t869 = extract<15:8>(v10604)
  t870 = (extract<31:0>(v10746) & extract<31:0>(v10656))
  t871 = extract<63:56>(v10802)
  t872 = extract<55:48>(v10802)
  t873 = extract<47:40>(v10802)
  t874 = extract<39:32>(v10802)
  t875 = extract<31:24>(v10801)
  t876 = extract<23:16>(v10801)
  t877 = extract<15:8>(v10801)
  t878 = extract<63:56>(v10831)
  t879 = extract<55:48>(v10831)
  t880 = extract<47:40>(v10831)
  t881 = extract<39:32>(v10831)
  t882 = extract<31:24>(v10831)
  t883 = extract<23:16>(v10831)
  t884 = extract<15:8>(v10831)
  t885 = extract<63:56>(v10606)
  t886 = extract<55:48>(v10606)
  t887 = extract<47:40>(v10606)
  t888 = extract<39:32>(v10606)
  t889 = extract<31:24>(v10606)
  t890 = extract<23:16>(v10606)
  t891 = extract<15:8>(v10606)
  t892 = extract<63:56>(v11656)
  t893 = extract<55:48>(v11656)
  t894 = extract<47:40>(v11656)
  t895 = extract<39:32>(v11656)
  t896 = extract<31:24>(v11656)
  t897 = extract<23:16>(v11656)
  t898 = extract<15:8>(v11656)
  t899 = extract<63:56>(v11807)
  t900 = extract<55:48>(v11807)
  t901 = extract<47:40>(v11807)
  t902 = extract<39:32>(v11807)
  t903 = extract<31:24>(v11807)
  t904 = extract<23:16>(v11807)
  t905 = extract<15:8>(v11807)
  t906 = extract<63:56>(v11887)
  t907 = extract<55:48>(v11887)
  t908 = extract<47:40>(v11887)
  t909 = extract<39:32>(v11887)
  t910 = extract<31:24>(v11887)
  t911 = extract<23:16>(v11887)
  t912 = extract<15:8>(v11887)
  t913 = (0x686eb19 * extract<31:0>(v12025))
  t914 = (0x51a67d29 + v12027)
  t915 = (v12032 + 0xb4a1165d)
  t916 = extract<63:56>(v12058)
  t917 = extract<55:48>(v12058)
  t918 = extract<47:40>(v12058)
  t919 = extract<39:32>(v12058)
  t920 = extract<31:24>(v12058)
  t921 = extract<23:16>(v12058)
  t922 = extract<15:8>(v12058)
  t923 = extract<63:56>(v12590)
  t924 = extract<55:48>(v12590)
  t925 = extract<47:40>(v12590)
  t926 = extract<39:32>(v12590)
  t927 = extract<31:24>(v12590)
  t928 = extract<23:16>(v12590)
  t929 = extract<15:8>(v12590)
  t930 = extract<63:56>(v12729)
  t931 = extract<55:48>(v12729)
  t932 = extract<47:40>(v12729)
  t933 = extract<39:32>(v12729)
  t934 = extract<31:24>(v12729)
  t935 = extract<23:16>(v12729)
  t936 = extract<15:8>(v12729)
  t937 = extract<63:56>(v12872)
  t938 = extract<55:48>(v12872)
  t939 = extract<47:40>(v12872)
  t940 = extract<39:32>(v12872)
  t941 = extract<31:24>(v12872)
  t942 = extract<23:16>(v12872)
  t943 = extract<15:8>(v12872)
  t944 = extract<63:56>(v12942)
  t945 = extract<55:48>(v12942)
  t946 = extract<47:40>(v12942)
  t947 = extract<39:32>(v12942)
  t948 = extract<31:24>(v12942)
  t949 = extract<23:16>(v12942)
  t950 = extract<15:8>(v12942)
  t951 = extract<63:56>(v13147)
  t952 = extract<55:48>(v13147)
  t953 = extract<47:40>(v13147)
  t954 = extract<39:32>(v13147)
  t955 = extract<31:24>(v13147)
  t956 = extract<23:16>(v13147)
  t957 = extract<15:8>(v13147)
  t958 = extract<63:56>(v13502)
  t959 = extract<55:48>(v13502)
  t960 = extract<47:40>(v13502)
  t961 = extract<39:32>(v13502)
  t962 = extract<31:24>(v13502)
  t963 = extract<23:16>(v13502)
  t964 = extract<15:8>(v13502)
  t965 = extract<63:56>(v13549)
  t966 = extract<55:48>(v13549)
  t967 = extract<47:40>(v13549)
  t968 = extract<39:32>(v13549)
  t969 = extract<31:24>(v13549)
  t970 = extract<23:16>(v13549)
  t971 = extract<15:8>(v13549)
  t972 = extract<7:0>(v13840)
  t973 = (0x2 * extract<7:0>(v13840))
  t974 = (0x3 * extract<7:0>(v13840))
  t975 = (0x4 * extract<7:0>(v13840))
  t976 = (0x5 * extract<7:0>(v13840))
  t977 = (0x6 * extract<7:0>(v13840))
  t978 = (0x7 * extract<7:0>(v13840))
  t979 = (0x8 * extract<7:0>(v13840))
  t980 = (0x9 * extract<7:0>(v13840))
  t981 = (0xa * extract<7:0>(v13840))
  t982 = (0xb * extract<7:0>(v13840))
  t983 = (0xc * extract<7:0>(v13840))
  t984 = (0xd * extract<7:0>(v13840))
  t985 = (0xe * extract<7:0>(v13840))
  t986 = (0xf * extract<7:0>(v13840))
  t987 = (0x10 * extract<7:0>(v13840))
  t988 = (0x11 * extract<7:0>(v13840))
  t989 = (0x12 * extract<7:0>(v13840))
  t990 = (0x13 * extract<7:0>(v13840))
  t991 = (0x14 * extract<7:0>(v13840))
  t992 = (0x15 * extract<7:0>(v13840))
  t993 = (0x16 * extract<7:0>(v13840))
  t994 = (0x17 * extract<7:0>(v13840))
  t995 = (0x18 * extract<7:0>(v13840))
  t996 = (0x19 * extract<7:0>(v13840))
  t997 = (0x1a * extract<7:0>(v13840))
  t998 = (0x1b * extract<7:0>(v13840))
  t999 = (0x1c * extract<7:0>(v13840))
  t1000 = (0x1d * extract<7:0>(v13840))
  t1001 = (0x1e * extract<7:0>(v13840))
  t1002 = (0x1f * extract<7:0>(v13840))
  t1003 = (0x20 * extract<7:0>(v13840))
  t1004 = (0x21 * extract<7:0>(v13840))
  t1005 = (0x22 * extract<7:0>(v13840))
  t1006 = (0x23 * extract<7:0>(v13840))
  t1007 = (0x24 * extract<7:0>(v13840))
  t1008 = (0x25 * extract<7:0>(v13840))
  t1009 = (0x26 * extract<7:0>(v13840))
  t1010 = (0x27 * extract<7:0>(v13840))
  t1011 = (0x28 * extract<7:0>(v13840))
  t1012 = (0x29 * extract<7:0>(v13840))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180a1aa89: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181103d5f: mov rbp, rsp
    rbp = v2770;

    // 0x181103d69: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181103d74: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x181103d7d: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x181103d89: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x181103d91: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x181103db3: setb bl
    rbx = t1;

    // 0x181103dd1: mov rax, rcx
    rax = v2875;

    // 0x181103dd4: mov rdi, rcx
    rdi = v2875;

    // 0x181103dda: mov rcx, rax
    rcx = v2881;

    // 0x181103ded: mov r9, qword ptr [r12 + 0x50]
    r9 = v2234;

    // 0x181103df2: imul rdx, r10
    rdx = v2901;

    // 0x181103e06: add rcx, qword ptr [r12 + 0x78]
    rcx = t2;

    // 0x181103e12: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x181103e21: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x181103e30: mov r11, qword ptr [r12 + 0x120]
    r11 = v2058;

    // 0x181103e50: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x181103e5c: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x181103e94: mov rcx, r11
    rcx = v2978;

    // 0x181103eab: mov r8, rax
    r8 = v2881;

    // 0x181103ebe: imul r11, r10
    r11 = v3105;

    // 0x181103f14: mov rsi, rax
    rsi = v2881;

    // 0x181103f27: imul r11, r10
    r11 = v3215;

    // 0x181103f66: mov r11, rax
    r11 = v2881;

    // 0x181103f79: imul r14, r10
    r14 = v3296;

    // 0x181103f9e: mov r11, rax
    r11 = v2881;

    // 0x181103fb1: imul r14, r10
    r14 = v3358;

    // 0x181103fd8: mov r11, rax
    r11 = v2881;

    // 0x181103feb: imul r14, r10
    r14 = v3428;

    // 0x181104010: mov rsi, rdi
    rsi = v2879;

    // 0x18110401a: mov r11, rsi
    r11 = v3491;

    // 0x18110402d: imul r14, r10
    r14 = v3511;

    // 0x181104054: mov r8, rax
    r8 = v2881;

    // 0x181104079: or bl, cl
    rbx = t3;

    // 0x181104082: imul r14, rdi
    r14 = v3564;

    // 0x1811040a5: mov rdx, r15
    rdx = v2833;

    // 0x1811040c8: imul r14, r10
    r14 = v3668;

    // 0x1811040cc: mov rbx, rax
    rbx = v2881;

    // 0x1811040e8: imul r15, rcx
    r15 = v3700;

    // 0x1811040fd: mov r9, qword ptr [rbp - 0x30]
    r9 = v2993;

    // 0x181104101: mov r14, r9
    r14 = v3751;

    // 0x181104113: mov r8, qword ptr [rbp - 0x38]
    r8 = v2980;

    // 0x181104117: mov r12, r8
    r12 = v3776;

    // 0x18110411d: imul r12, r10
    r12 = v3780;

    // 0x181104121: imul r14, r10
    r14 = v3755;

    // 0x181104166: imul rbx, r10
    rbx = v3858;

    // 0x18110416a: mov r12, qword ptr [rbp - 0x48]
    r12 = v2909;

    // 0x18110419e: mov r15, rdx
    r15 = v3640;

    // 0x1811041b1: imul r11, r10
    r11 = v3922;

    // 0x1811041b5: mov rsi, rax
    rsi = v2881;

    // 0x1811041e0: imul rbx, rcx
    rbx = v3954;

    // 0x1811041f3: sub r9, rcx
    r9 = v3751;

    // 0x181104202: sbb r8, r14
    r8 = v3776;

    // 0x18110420d: add r9, rcx
    r9 = v3994;

    // 0x181104234: mov rdi, rax
    rdi = v2881;

    // 0x18110424b: imul r11, r10
    r11 = v4106;

    // 0x181104270: mov rdi, rax
    rdi = v2881;

    // 0x181104283: imul r11, r10
    r11 = v4179;

    // 0x1811042a8: mov rsi, rax
    rsi = v2881;

    // 0x1811042bb: mov r8, qword ptr [rbp - 0x20]
    r8 = v3598;

    // 0x1811042bf: imul rdi, r8
    rdi = v4241;

    // 0x1811042da: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3006;

    // 0x1811042fe: imul rsi, r8
    rsi = v4312;

    // 0x181104363: mov r13, qword ptr [rbp - 0x18]
    r13 = v3019;

    // 0x181104367: mov rdi, r13
    rdi = v4420;

    // 0x18110436a: xor rdi, rsi
    rdi = v4418;

    // 0x181104371: mov rcx, rdi
    rcx = v4431;

    // 0x181104378: mov r8, rdi
    r8 = v4431;

    // 0x181104396: mov r9, r8
    r9 = v4477;

    // 0x1811043a3: mov rdi, r13
    rdi = v4420;

    // 0x1811043a6: mov rbx, r13
    rbx = v4420;

    // 0x1811043a9: xor rdi, rsi
    rdi = v4483;

    // 0x1811043b0: mov rcx, rdi
    rcx = v4496;

    // 0x1811043b7: mov rdx, rdi
    rdx = v4496;

    // 0x1811043ce: mov r8, r13
    r8 = v4420;

    // 0x1811043d1: xor r8, rdi
    r8 = v4532;

    // 0x1811043d8: mov rcx, r8
    rcx = v4543;

    // 0x1811043df: mov r11, r8
    r11 = v4543;

    // 0x1811043fc: mov r13, qword ptr [rax + r15]
    r13 = t4;

    // 0x181104407: sub r13, r15
    r13 = t5;

    // 0x18110444c: mov rax, rbx
    rax = v4487;

    // 0x18110444f: mov r8, rbx
    r8 = v4487;

    // 0x181104452: xor r8, rdi
    r8 = v4692;

    // 0x181104459: mov rcx, r8
    rcx = v4705;

    // 0x181104460: mov r11, r8
    r11 = v4705;

    // 0x181104491: mov r8, rax
    r8 = v4694;

    // 0x181104494: xor r8, rdi
    r8 = v4768;

    // 0x18110449b: mov rcx, r8
    rcx = v4779;

    // 0x1811044a2: mov r11, r8
    r11 = v4779;

    // 0x1811044da: mov rdx, rax
    rdx = v4694;

    // 0x1811044dd: xor rdx, r8
    rdx = v4861;

    // 0x1811044e4: mov rcx, rdx
    rcx = v4872;

    // 0x1811044eb: mov rdi, rdx
    rdi = v4872;

    // 0x181104502: mov r14, rax
    r14 = v4694;

    // 0x181104505: xor r14, r11
    r14 = v4908;

    // 0x18110450c: mov rcx, r14
    rcx = v4919;

    // 0x181104513: mov rdx, r14
    rdx = v4919;

    // 0x181104535: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3910;

    // 0x18110453b: mov r12, qword ptr [rbp - 0x80]
    r12 = v2873;

    // 0x181104550: sub r8, r15
    r8 = v5011;

    // 0x181104553: imul r8, rcx
    r8 = v5013;

    // 0x18110457c: mov r11, rax
    r11 = v4694;

    // 0x18110457f: xor r11, rdi
    r11 = v5060;

    // 0x181104586: mov rcx, r11
    rcx = v5071;

    // 0x18110458d: mov rbx, r11
    rbx = v5071;

    // 0x1811045c0: mov r11, rax
    r11 = v4694;

    // 0x1811045c3: xor r11, rdi
    r11 = v5134;

    // 0x1811045ca: mov rcx, r11
    rcx = v5145;

    // 0x1811045d1: mov r14, r11
    r14 = v5145;

    // 0x181104611: xor rax, rdi
    rax = v5236;

    // 0x181104618: mov rcx, rax
    rcx = v5245;

    // 0x18110461f: mov r9, rax
    r9 = v5245;

    // 0x18110463a: add r8, r15
    r8 = v5021;

    // 0x18110463d: mov rax, r9
    rax = v5285;

    // 0x181104668: mov r9, qword ptr [rbp - 0x10]
    r9 = v2805;

    // 0x18110466c: mov rdx, r9
    rdx = v5357;

    // 0x18110466f: xor rdx, rax
    rdx = t6;

    // 0x181104672: imul rdx, rax
    rdx = t7;

    // 0x181104676: mov rcx, rdx
    rcx = v5368;

    // 0x181104679: shr rcx, 0x3c
    rcx = t8;

    // 0x18110467d: mov r11, rdx
    r11 = v5368;

    // 0x181104680: shr r11, 0x20
    r11 = t9;

    // 0x181104684: shr r11, cl
    r11 = t10;

    // 0x181104687: add r10, r8
    r10 = v5303;

    // 0x18110468a: xor r11, rdx
    r11 = t11;

    // 0x18110468d: imul r11, rax
    r11 = t12;

    // 0x18110469b: mov r8, r9
    r8 = v5357;

    // 0x18110469e: xor r8, rdx
    r8 = t13;

    // 0x1811046a1: imul r8, rdx
    r8 = t14;

    // 0x1811046a5: mov rcx, r8
    rcx = v5427;

    // 0x1811046a8: shr rcx, 0x3c
    rcx = t15;

    // 0x1811046ac: mov rax, r8
    rax = v5427;

    // 0x1811046af: shr rax, 0x20
    rax = t16;

    // 0x1811046b3: shr rax, cl
    rax = t17;

    // 0x1811046b6: xor rax, r8
    rax = t18;

    // 0x1811046b9: imul rax, rdx
    rax = t19;

    // 0x1811046bd: xor r11, rax
    r11 = t20;

    // 0x1811046ca: xor rdx, r11
    rdx = t21;

    // 0x1811046d7: mov rbx, r9
    rbx = v5357;

    // 0x1811046da: xor rbx, r11
    rbx = t22;

    // 0x1811046dd: imul rbx, r11
    rbx = t23;

    // 0x1811046e1: mov rcx, rbx
    rcx = v5494;

    // 0x1811046e4: shr rcx, 0x3c
    rcx = t24;

    // 0x1811046e8: mov r8, rbx
    r8 = v5494;

    // 0x1811046eb: shr r8, 0x20
    r8 = t25;

    // 0x1811046ef: shr r8, cl
    r8 = t26;

    // 0x1811046f2: xor r8, rbx
    r8 = t27;

    // 0x1811046f5: imul r8, r11
    r8 = t28;

    // 0x1811046f9: xor r8, rax
    r8 = t29;

    // 0x181104706: mov rbx, r9
    rbx = v5357;

    // 0x181104709: xor rbx, r11
    rbx = t30;

    // 0x18110470c: imul rbx, r11
    rbx = t31;

    // 0x181104710: mov rcx, rbx
    rcx = v5552;

    // 0x181104713: shr rcx, 0x3c
    rcx = t32;

    // 0x181104717: mov r14, rbx
    r14 = v5552;

    // 0x18110471a: shr r14, 0x20
    r14 = t33;

    // 0x18110471e: shr r14, cl
    r14 = t34;

    // 0x18110472b: xor rcx, r8
    rcx = t35;

    // 0x18110472e: or rcx, rdx
    rcx = t36;

    // 0x181104731: xor r14, rbx
    r14 = t37;

    // 0x181104734: imul r14, r11
    r14 = t38;

    // 0x181104738: xor r14, rax
    r14 = t39;

    // 0x181104745: xor r8, r14
    r8 = t40;

    // 0x18110474a: mov r11, rsi
    r11 = v4987;

    // 0x18110474d: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3589;

    // 0x181104754: mov rdx, r10
    rdx = v5397;

    // 0x181104761: mov r15, rdx
    r15 = v5639;

    // 0x181104764: imul r15, rsi
    r15 = v5660;

    // 0x18110476a: or r8, rcx
    r8 = t41;

    // 0x18110476d: sete sil
    rsi = t42;

    // 0x18110477b: xor r9, r8
    r9 = t43;

    // 0x18110477e: imul r9, r8
    r9 = t44;

    // 0x181104782: mov rcx, r9
    rcx = v5691;

    // 0x181104785: shr rcx, 0x3c
    rcx = t45;

    // 0x181104789: mov rbx, r9
    rbx = v5691;

    // 0x18110478c: shr rbx, 0x20
    rbx = t46;

    // 0x181104790: shr rbx, cl
    rbx = t47;

    // 0x18110479a: mov r13, qword ptr [r13 + rcx]
    r13 = t4;

    // 0x18110479f: xor rbx, r9
    rbx = t48;

    // 0x1811047a2: imul rbx, r8
    rbx = t49;

    // 0x1811047a6: xor rbx, rax
    rbx = t50;

    // 0x1811047b3: add r14, rbx
    r14 = t51;

    // 0x1811047b6: and esi, edi
    rsi = t52;

    // 0x1811047b8: mov r9, rdx
    r9 = v5639;

    // 0x1811047be: add r14, r9
    r14 = v5744;

    // 0x1811047c1: imul r14, rsi
    r14 = t53;

    // 0x1811047c5: mov r8, rsi
    r8 = v5753;

    // 0x1811047cc: add r15, r14
    r15 = t54;

    // 0x1811047d3: sub rdx, r15
    rdx = t55;

    // 0x1811047e0: add r12, rdx
    r12 = t56;

    // 0x1811047ed: mov rsi, r13
    rsi = v5722;

    // 0x1811047f0: xor rsi, rdx
    rsi = t57;

    // 0x1811047f3: imul rsi, rdx
    rsi = t58;

    // 0x1811047f7: mov rcx, rsi
    rcx = v5843;

    // 0x1811047fa: shr rcx, 0x3c
    rcx = t59;

    // 0x1811047fe: mov rax, rsi
    rax = v5843;

    // 0x181104801: shr rax, 0x20
    rax = t60;

    // 0x181104805: shr rax, cl
    rax = t61;

    // 0x181104808: xor rax, rsi
    rax = t62;

    // 0x181104815: mov r15, r13
    r15 = v5722;

    // 0x181104818: xor r15, rbx
    r15 = t63;

    // 0x18110481b: imul r15, rbx
    r15 = t64;

    // 0x18110481f: mov rcx, r15
    rcx = v5890;

    // 0x181104822: shr rcx, 0x3c
    rcx = t65;

    // 0x181104826: mov rdi, r15
    rdi = v5890;

    // 0x181104829: shr rdi, 0x20
    rdi = t66;

    // 0x18110482d: shr rdi, cl
    rdi = t67;

    // 0x181104830: imul rax, rdx
    rax = t68;

    // 0x181104834: xor rdi, r15
    rdi = t69;

    // 0x181104837: imul rdi, rbx
    rdi = t70;

    // 0x18110483e: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4389;

    // 0x181104850: xor rax, rdi
    rax = t71;

    // 0x181104862: sete dl
    rdx = t72;

    // 0x181104865: mov r15, rdx
    r15 = v5986;

    // 0x181104879: mov rdx, r13
    rdx = v5722;

    // 0x18110487c: xor rdx, rax
    rdx = t73;

    // 0x18110487f: imul rdx, rax
    rdx = t74;

    // 0x181104883: mov rcx, rdx
    rcx = v6012;

    // 0x181104886: shr rcx, 0x3c
    rcx = t75;

    // 0x18110488a: mov rbx, rdx
    rbx = v6012;

    // 0x18110488d: shr rbx, 0x20
    rbx = t76;

    // 0x181104891: shr rbx, cl
    rbx = t77;

    // 0x181104894: xor rbx, rdx
    rbx = t78;

    // 0x181104897: imul rbx, rax
    rbx = t79;

    // 0x18110489b: xor rbx, rdi
    rbx = t80;

    // 0x1811048ab: sete r11b
    r11 = t81;

    // 0x1811048bd: mov rbx, r13
    rbx = v5722;

    // 0x1811048c0: xor rbx, rax
    rbx = t82;

    // 0x1811048c3: imul rbx, rax
    rbx = t83;

    // 0x1811048c7: mov rcx, rbx
    rcx = v6086;

    // 0x1811048ca: shr rcx, 0x3c
    rcx = t84;

    // 0x1811048ce: mov rdx, rbx
    rdx = v6086;

    // 0x1811048d1: shr rdx, 0x20
    rdx = t85;

    // 0x1811048d5: shr rdx, cl
    rdx = t86;

    // 0x1811048d8: xor rdx, rbx
    rdx = t87;

    // 0x1811048db: imul rdx, rax
    rdx = t88;

    // 0x1811048df: mov ebx, r15d
    rbx = t89;

    // 0x1811048e2: and bl, r11b
    rbx = t90;

    // 0x1811048e5: and bl, sil
    rbx = t91;

    // 0x1811048e8: xor rdx, rdi
    rdx = t92;

    // 0x1811048fa: sete cl
    rcx = t93;

    // 0x18110491f: mov rax, qword ptr [rbp - 0x20]
    rax = v5647;

    // 0x181104927: or rax, qword ptr [rbp - 0x30]
    rax = v6194;

    // 0x18110492b: or rax, r8
    rax = t94;

    // 0x18110492e: or rax, qword ptr [rbp - 0x28]
    rax = v6208;

    // 0x181104932: mov r15, qword ptr [rbp - 0x18]
    r15 = v3019;

    // 0x181104936: add r15, rdx
    r15 = v6184;

    // 0x181104939: imul r15, rax
    r15 = t95;

    // 0x18110493d: sub rdx, r15
    rdx = t96;

    // 0x181104940: add rdx, r13
    rdx = t97;

    // 0x181104943: mov r11, r13
    r11 = v5722;

    // 0x181104950: xor r11, rsi
    r11 = t98;

    // 0x181104953: imul r11, rsi
    r11 = t99;

    // 0x181104957: mov rcx, r11
    rcx = v6263;

    // 0x18110495a: shr rcx, 0x3c
    rcx = t100;

    // 0x18110495e: mov r13, r11
    r13 = v6263;

    // 0x181104961: shr r13, 0x20
    r13 = t101;

    // 0x181104965: shr r13, cl
    r13 = t102;

    // 0x181104968: xor r13, r11
    r13 = t103;

    // 0x18110496b: imul r13, rsi
    r13 = t104;

    // 0x18110496f: xor r13, rdi
    r13 = t105;

    // 0x181104972: sub r9, r14
    r9 = t106;

    // 0x181104975: add r9, r13
    r9 = t107;

    // 0x181104978: sub r9, r12
    r9 = v6318;

    // 0x181104985: add rcx, r9
    rcx = t108;

    // 0x18110498f: add r10, qword ptr [rbp - 0x40]
    r10 = t109;

    // 0x181104993: add r10, r12
    r10 = v6352;

    // 0x1811049a0: add rsi, r10
    rsi = t110;

    // 0x1811049af: add rsi, rcx
    rsi = v6370;

    // 0x1811049b2: mov r9, rsi
    r9 = v6391;

    // 0x1811049c3: mov r11, qword ptr [rbp - 0x60]
    r11 = v3910;

    // 0x1811049ca: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2818;

    // 0x1811049d1: sub rcx, rsi
    rcx = t111;

    // 0x1811049de: add rdi, rcx
    rdi = t112;

    // 0x1811049e1: mov rcx, r10
    rcx = v6380;

    // 0x1811049e4: mov r14, r10
    r14 = v6380;

    // 0x1811049e7: mov r8, qword ptr [rbp - 0x68]
    r8 = v5945;

    // 0x1811049eb: or rcx, r8
    rcx = v6447;

    // 0x1811049f2: add rdi, rsi
    rdi = v6423;

    // 0x1811049f5: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x181104a05: mov rdi, rax
    rdi = v6215;

    // 0x181104a08: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v2933;

    // 0x181104a0f: imul rdi, rsi
    rdi = t113;

    // 0x181104a24: sub r9, rdi
    r9 = t114;

    // 0x181104a31: add r10, r9
    r10 = t115;

    // 0x181104a38: sub rsi, rdi
    rsi = t116;

    // 0x181104a3b: sub rsi, r10
    rsi = v6539;

    // 0x181104a3e: add r10, rdi
    r10 = v6496;

    // 0x181104a4b: add rdi, r10
    rdi = t117;

    // 0x181104a52: add rdi, rsi
    rdi = v6565;

    // 0x181104a5a: mov r10, r11
    r10 = v6414;

    // 0x181104a65: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2952;

    // 0x181104a6c: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4602;

    // 0x181104a73: sub rsi, r9
    rsi = t118;

    // 0x181104a7c: or rdi, r14
    rdi = v6623;

    // 0x181104a83: imul rdi, rsi
    rdi = v6613;

    // 0x181104a87: add rdi, r9
    rdi = t119;

    // 0x181104a9f: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2965;

    // 0x181104aa6: sub rdi, rsi
    rdi = t120;

    // 0x181104ab3: add r9, rdi
    r9 = t121;

    // 0x181104aba: add r9, rsi
    r9 = v6680;

    // 0x181104ac5: or rax, r8
    rax = v6215;

    // 0x181104ac8: or rax, r14
    rax = v6723;

    // 0x181104ad5: imul r9, rax
    r9 = t122;

    // 0x181104ae3: add rdi, r9
    rdi = t123;

    // 0x181104ae6: imul rdi, qword ptr [rbp - 0xe8]
    rdi = t124;

    // 0x181104b04: add r15, rax
    r15 = t125;

    // 0x181104b11: add rbx, r15
    rbx = t126;

    // 0x181104b14: add rbx, rdx
    rbx = v6777;

    // 0x181104b17: mov rax, qword ptr [rbp - 0x98]
    rax = v3045;

    // 0x181104b1e: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3994;

    // 0x181104b25: sub rax, r8
    rax = v6793;

    // 0x181104b28: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3032;

    // 0x181104b2f: mov r12, qword ptr [rbp - 0xd8]
    r12 = v4015;

    // 0x181104b36: sbb r14, r12
    r14 = v6805;

    // 0x181104b39: mov r15, qword ptr [rbp - 0x70]
    r15 = v4389;

    // 0x181104b40: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2873;

    // 0x181104b59: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4679;

    // 0x181104b77: or r9d, dword ptr [rbp - 0x10]
    r9 = t127;

    // 0x181104b7b: or r9d, edx
    r9 = t127;

    // 0x181104b85: mov rsi, rax
    rsi = v6919;

    // 0x181104b88: add r14, rdx
    r14 = v6920;

    // 0x181104b8b: mov r9, rax
    r9 = v6919;

    // 0x181104b8e: add r9, r8
    r9 = v6795;

    // 0x181104b91: mov r10, r14
    r10 = v6926;

    // 0x181104b97: mov eax, dword ptr [rbp - 8]
    rax = t128;

    // 0x181104b9a: and al, byte ptr [rbp - 1]
    rax = t129;

    // 0x181104b9d: and al, r15b
    rax = t130;

    // 0x181104ba3: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5986;

    // 0x181104bb6: mov rax, qword ptr [rbp - 0x98]
    rax = v3045;

    // 0x181104bce: add rdx, r11
    rdx = v6986;

    // 0x181104bd1: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3032;

    // 0x181104bdc: add r11, rdx
    r11 = v6997;

    // 0x181104bdf: sub rax, r8
    rax = v6992;

    // 0x181104be2: sbb r11, r12
    r11 = v7011;

    // 0x181104be5: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x181104bf4: sub rax, rsi
    rax = v7019;

    // 0x181104bf7: sbb r11, r14
    r11 = v7027;

    // 0x181104c0a: add rax, r9
    rax = v6936;

    // 0x181104c2a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2792;

    // 0x181104c4c: mov r8, qword ptr [rbp - 0x30]
    r8 = v4965;

    // 0x181104c61: sub rdi, rax
    rdi = v7123;

    // 0x181104c71: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4993;

    // 0x181104c75: imul r9, rsi
    r9 = v7177;

    // 0x181104c7c: add r9, rax
    r9 = v7187;

    // 0x181104c82: mov r10, qword ptr [rbp - 0x28]
    r10 = v5333;

    // 0x181104c8a: add r9, rcx
    r9 = v7199;

    // 0x181104c8d: sub rdi, rcx
    rdi = v7191;

    // 0x181104c9a: add rax, r13
    rax = t131;

    // 0x181104caa: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5647;

    // 0x181104cae: imul rcx, rbx
    rcx = v7249;

    // 0x181104cb5: add rax, rdi
    rax = t132;

    // 0x181104cc8: mov r14, qword ptr [rbp - 0x40]
    r14 = v6445;

    // 0x181104cd0: add rdi, rax
    rdi = v7289;

    // 0x181104ce5: imul rax, rbx
    rax = v7322;

    // 0x181104d1a: add rcx, rdx
    rcx = v7359;

    // 0x181104d1d: imul rcx, rsi
    rcx = v7361;

    // 0x181104d35: sub rdx, rdi
    rdx = v7373;

    // 0x181104d38: imul rbx, rdx
    rbx = v7395;

    // 0x181104d49: add r9, rdx
    r9 = v7415;

    // 0x181104d4c: imul r9, qword ptr [rbp - 0x10]
    r9 = t133;

    // 0x181104d51: sub rdx, r9
    rdx = t134;

    // 0x181104d5e: add r10, rdx
    r10 = t135;

    // 0x181104d66: sub rdx, r10
    rdx = v7429;

    // 0x181104d73: add r11, rdx
    r11 = t136;

    // 0x181104d7a: add rax, qword ptr [rbp - 0x48]
    rax = v2909;

    // 0x181104d81: add rax, rdi
    rax = v7481;

    // 0x181104d87: add rax, r9
    rax = t137;

    // 0x181104d8a: add rax, r10
    rax = v7505;

    // 0x181104d8d: add rax, r11
    rax = v7513;

    // 0x181104d9a: add rcx, rax
    rcx = t138;

    // 0x181104d9d: add rcx, qword ptr [rbp - 0x18]
    rcx = t139;

    // 0x181104da8: pop rbp
    rbp = v2057;

    // 0x180d2de58: mov rbp, rsp
    rbp = v7560;

    // 0x180d2de62: mov rax, qword ptr [r12]
    rax = v6399;

    // 0x180d2de6d: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180d2de79: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x180d2de81: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v7328;

    // 0x180d2debd: mov r9, rsi
    r9 = v7652;

    // 0x180d2ded7: mov rdi, rsi
    rdi = v7684;

    // 0x180d2deeb: mov rsi, rdx
    rsi = v7610;

    // 0x180d2df07: mov rcx, rdx
    rcx = v7744;

    // 0x180d2df0a: mov r11, rdx
    r11 = v7744;

    // 0x180d2df20: imul rdx, r9
    rdx = v7768;

    // 0x180d2df4c: mov rcx, qword ptr [r12 + 0x38]
    rcx = v6460;

    // 0x180d2df58: xor rdx, qword ptr [r12 + 0xa0]
    rdx = t140;

    // 0x180d2df67: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180d2df73: mov rcx, qword ptr [r12 + 0x78]
    rcx = v6577;

    // 0x180d2df7c: mov rcx, qword ptr [r12 + 0x80]
    rcx = v6652;

    // 0x180d2df8b: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180d2df9a: mov rdx, qword ptr [r12 + 0x120]
    rdx = v6753;

    // 0x180d2dfa9: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180d2dfb8: mov rcx, qword ptr [r12 + 0x170]
    rcx = v6785;

    // 0x180d2dfc7: mov r10, qword ptr [r12 + 0x198]
    r10 = v7303;

    // 0x180d2dfd9: mov rcx, qword ptr [rcx + rax]
    rcx = v5285;

    // 0x180d2dfe7: imul rax, rdx
    rax = t141;

    // 0x180d2dff5: and r8, rax
    r8 = t142;

    // 0x180d2dff8: lea rsi, [rcx + rax]
    rsi = t143;

    // 0x180d2e006: and rsi, rdx
    rsi = t144;

    // 0x180d2e00d: mov r13, rax
    r13 = v7967;

    // 0x180d2e010: shr r13, 0x27
    r13 = t145;

    // 0x180d2e017: adc ecx, r13d
    rcx = t146;

    // 0x180d2e01a: shl rcx, 0x27
    rcx = t147;

    // 0x180d2e01e: sub rsi, r11
    rsi = t148;

    // 0x180d2e021: mov r12, r11
    r12 = v7748;

    // 0x180d2e024: add rsi, rcx
    rsi = t149;

    // 0x180d2e027: mov rdx, r10
    rdx = v7959;

    // 0x180d2e03f: mov r9, r10
    r9 = v7959;

    // 0x180d2e05c: mov r11, rdx
    r11 = v8049;

    // 0x180d2e066: mov rcx, r11
    rcx = v8109;

    // 0x180d2e06d: mov rdi, r11
    rdi = v8109;

    // 0x180d2e08b: mov r10, rdx
    r10 = v8049;

    // 0x180d2e095: mov rcx, r10
    rcx = v8167;

    // 0x180d2e09c: mov r11, r10
    r11 = v8167;

    // 0x180d2e0c7: mov r11, rdx
    r11 = v8049;

    // 0x180d2e0d8: mov rcx, r11
    rcx = v8245;

    // 0x180d2e0df: mov rbx, r11
    rbx = v8245;

    // 0x180d2e0e6: shr rbx, cl
    rbx = v8260;

    // 0x180d2e12d: mov rcx, rdx
    rcx = v8355;

    // 0x180d2e134: mov r14, rdx
    r14 = v8355;

    // 0x180d2e167: add r8, r9
    r8 = v8322;

    // 0x180d2e16a: sub r8, rsi
    r8 = v8438;

    // 0x180d2e16d: lea rcx, [rsi + r12]
    rcx = v8039;

    // 0x180d2e171: mov r9, qword ptr [rbp - 0x30]
    r9 = v7652;

    // 0x180d2e187: mov r10, qword ptr [rbp - 0x60]
    r10 = v7610;

    // 0x180d2e18e: mov rsi, r15
    rsi = v7608;

    // 0x180d2e191: mov r15, qword ptr [rbp - 0xd0]
    r15 = v7595;

    // 0x180d2e198: sub rsi, r15
    rsi = t150;

    // 0x180d2e19b: add rsi, rcx
    rsi = t151;

    // 0x180d2e1a8: add rcx, rsi
    rcx = t152;

    // 0x180d2e1b0: mov rsi, r12
    rsi = v8039;

    // 0x180d2e1b3: sub rsi, r15
    rsi = t153;

    // 0x180d2e1b6: sub rsi, rcx
    rsi = v8511;

    // 0x180d2e1b9: add rcx, r15
    rcx = v8477;

    // 0x180d2e1cb: mov rcx, rsi
    rcx = v8539;

    // 0x180d2e1db: add rax, rsi
    rax = v7967;

    // 0x180d2e1de: and rax, rdx
    rax = t154;

    // 0x180d2e1e8: adc esi, r13d
    rsi = t155;

    // 0x180d2e1eb: shl rsi, 0x27
    rsi = t156;

    // 0x180d2e1ef: or rsi, rax
    rsi = t157;

    // 0x180d2e1f2: mov r8, rsi
    r8 = v8609;

    // 0x180d2e203: imul rcx, qword ptr [rbp - 0x38]
    rcx = t158;

    // 0x180d2e213: mov rsi, rdi
    rsi = v8462;

    // 0x180d2e218: and edx, ecx
    rdx = t159;

    // 0x180d2e21a: lea eax, [rax + rdx*2]
    rax = t160;

    // 0x180d2e21d: mov r10, rdx
    r10 = v8653;

    // 0x180d2e220: lea edx, [rdi + rcx]
    rdx = t161;

    // 0x180d2e223: mov r9, rcx
    r9 = v8631;

    // 0x180d2e226: mov edi, edx
    rdi = t161;

    // 0x180d2e228: sub edx, eax
    rdx = t162;

    // 0x180d2e22a: mov rax, r12
    rax = v8039;

    // 0x180d2e22d: sub rax, r8
    rax = t163;

    // 0x180d2e230: imul rax, qword ptr [rbp - 0x28]
    rax = v8683;

    // 0x180d2e244: and edi, r8d
    rdi = t164;

    // 0x180d2e247: and edx, r8d
    rdx = t165;

    // 0x180d2e24d: mov r13, rsi
    r13 = v8648;

    // 0x180d2e265: shr ecx, 0xa
    rcx = t166;

    // 0x180d2e268: add r11d, ecx
    r11 = t167;

    // 0x180d2e26b: mov eax, r10d
    rax = t159;

    // 0x180d2e26e: mov r14, r10
    r14 = v8663;

    // 0x180d2e271: shr eax, 9
    rax = t168;

    // 0x180d2e27a: seta r15b
    r15 = t169;

    // 0x180d2e284: seta r12b
    r12 = t170;

    // 0x180d2e288: add r11d, r15d
    r11 = t171;

    // 0x180d2e28b: mov edi, r11d
    rdi = t171;

    // 0x180d2e28e: sub r11d, eax
    r11 = t172;

    // 0x180d2e291: sub r11d, r12d
    r11 = t173;

    // 0x180d2e294: mov r10d, r11d
    r10 = t173;

    // 0x180d2e297: shl r11d, 0xa
    r11 = t174;

    // 0x180d2e29b: or r11d, edx
    r11 = t175;

    // 0x180d2e2a2: and edi, r8d
    rdi = t176;

    // 0x180d2e2a5: and r10d, r8d
    r10 = t177;

    // 0x180d2e2b6: mov edx, r9d
    rdx = t178;

    // 0x180d2e2b9: shr edx, 0x14
    rdx = t179;

    // 0x180d2e2bf: add ebx, edx
    rbx = t180;

    // 0x180d2e2c1: mov r11, r14
    r11 = v8794;

    // 0x180d2e2c4: shr r14d, 0x13
    r14 = t181;

    // 0x180d2e2d2: seta r13b
    r13 = t182;

    // 0x180d2e2d6: add ecx, r15d
    rcx = t183;

    // 0x180d2e2e1: sete sil
    rsi = t184;

    // 0x180d2e2e5: mov edx, esi
    rdx = t185;

    // 0x180d2e2e7: and edx, r15d
    rdx = t186;

    // 0x180d2e2ea: or edx, r13d
    rdx = t187;

    // 0x180d2e2f4: seta r9b
    r9 = t188;

    // 0x180d2e2f8: add eax, r12d
    rax = t189;

    // 0x180d2e2fb: neg eax
    rax = t190;

    // 0x180d2e304: sete cl
    rcx = t191;

    // 0x180d2e307: mov eax, ecx
    rax = t192;

    // 0x180d2e309: and eax, r12d
    rax = t193;

    // 0x180d2e30c: or eax, r9d
    rax = t194;

    // 0x180d2e30f: add ebx, edx
    rbx = t195;

    // 0x180d2e311: mov edi, ebx
    rdi = t195;

    // 0x180d2e313: and edi, r8d
    rdi = t196;

    // 0x180d2e316: sub ebx, r14d
    rbx = t197;

    // 0x180d2e319: sub ebx, eax
    rbx = t198;

    // 0x180d2e31b: and r8d, ebx
    r8 = t199;

    // 0x180d2e31e: shl ebx, 0x14
    rbx = t200;

    // 0x180d2e321: mov r10d, dword ptr [rbp - 8]
    r10 = t175;

    // 0x180d2e325: and r10d, 0xfffff
    r10 = t201;

    // 0x180d2e32c: or r10d, ebx
    r10 = t202;

    // 0x180d2e333: mov r10, qword ptr [rbp - 0x18]
    r10 = v8648;

    // 0x180d2e33b: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v8631;

    // 0x180d2e342: shr ebx, 0x1e
    rbx = t203;

    // 0x180d2e345: shr r11d, 0x1d
    r11 = t204;

    // 0x180d2e34d: seta r14b
    r14 = t205;

    // 0x180d2e351: and sil, r15b
    rsi = t206;

    // 0x180d2e354: or r13b, sil
    r13 = t207;

    // 0x180d2e357: add edx, dword ptr [rbp - 0x10]
    rdx = t208;

    // 0x180d2e360: sete dl
    rdx = t209;

    // 0x180d2e363: and dl, r13b
    rdx = t210;

    // 0x180d2e366: or dl, r14b
    rdx = t211;

    // 0x180d2e36d: seta sil
    rsi = t212;

    // 0x180d2e371: and cl, r12b
    rcx = t213;

    // 0x180d2e374: or r9b, cl
    r9 = t214;

    // 0x180d2e377: add eax, dword ptr [rbp - 0x50]
    rax = t215;

    // 0x180d2e37a: neg eax
    rax = t216;

    // 0x180d2e381: sete al
    rax = t217;

    // 0x180d2e384: and al, r9b
    rax = t218;

    // 0x180d2e387: or al, sil
    rax = t219;

    // 0x180d2e38a: add al, r11b
    rax = t220;

    // 0x180d2e38d: add bl, r10b
    rbx = t221;

    // 0x180d2e390: add bl, dl
    rbx = t222;

    // 0x180d2e392: sub bl, al
    rbx = t223;

    // 0x180d2e394: movzx eax, bl
    rax = t224;

    // 0x180d2e397: shl eax, 0x1e
    rax = t225;

    // 0x180d2e39a: mov ecx, dword ptr [rbp - 8]
    rcx = t202;

    // 0x180d2e39d: and ecx, 0x3fffffff
    rcx = t226;

    // 0x180d2e3a3: or ecx, eax
    rcx = t227;

    // 0x180d2e3b2: mov r12, qword ptr [rbp - 0x60]
    r12 = v7610;

    // 0x180d2e3b9: mov r11, qword ptr [rbp - 0x40]
    r11 = v7608;

    // 0x180d2e3bd: mov rdx, r11
    rdx = v9414;

    // 0x180d2e3da: imul rax, qword ptr [rbp - 0xb0]
    rax = t228;

    // 0x180d2e3ec: mov r8, rax
    r8 = v9445;

    // 0x180d2e3ef: mov r9, rax
    r9 = v9445;

    // 0x180d2e3f2: xor r8, rdi
    r8 = t229;

    // 0x180d2e3f5: imul r8, rdi
    r8 = t230;

    // 0x180d2e3f9: mov rcx, r8
    rcx = v9462;

    // 0x180d2e3fc: shr rcx, 0x3c
    rcx = t231;

    // 0x180d2e400: mov rax, r8
    rax = v9462;

    // 0x180d2e403: shr rax, 0x20
    rax = t232;

    // 0x180d2e407: shr rax, cl
    rax = t233;

    // 0x180d2e417: xor rax, r8
    rax = t234;

    // 0x180d2e41a: imul rax, rdi
    rax = t235;

    // 0x180d2e428: mov r8, r9
    r8 = v9453;

    // 0x180d2e42b: xor r8, rdi
    r8 = t236;

    // 0x180d2e42e: imul r8, rdi
    r8 = t237;

    // 0x180d2e432: mov rcx, r8
    rcx = v9523;

    // 0x180d2e435: shr rcx, 0x3c
    rcx = t238;

    // 0x180d2e439: mov r15, r8
    r15 = v9523;

    // 0x180d2e43c: shr r15, 0x20
    r15 = t239;

    // 0x180d2e440: shr r15, cl
    r15 = t240;

    // 0x180d2e443: xor r15, r8
    r15 = t241;

    // 0x180d2e446: imul r15, rdi
    r15 = t242;

    // 0x180d2e44a: xor rax, r15
    rax = t243;

    // 0x180d2e457: xor rdi, rax
    rdi = t244;

    // 0x180d2e464: mov r8, r9
    r8 = v9453;

    // 0x180d2e467: mov r10, r9
    r10 = v9453;

    // 0x180d2e46e: xor r8, rax
    r8 = t245;

    // 0x180d2e471: imul r8, rax
    r8 = t246;

    // 0x180d2e475: mov rcx, r8
    rcx = v9603;

    // 0x180d2e478: shr rcx, 0x3c
    rcx = t247;

    // 0x180d2e47c: mov r9, r8
    r9 = v9603;

    // 0x180d2e47f: shr r9, 0x20
    r9 = t248;

    // 0x180d2e483: shr r9, cl
    r9 = t249;

    // 0x180d2e486: xor r9, r8
    r9 = t250;

    // 0x180d2e489: imul r9, rax
    r9 = t251;

    // 0x180d2e48d: xor r9, r15
    r9 = t252;

    // 0x180d2e49a: xor rcx, r9
    rcx = t253;

    // 0x180d2e49f: or rcx, rdi
    rcx = t254;

    // 0x180d2e4a2: sete al
    rax = t255;

    // 0x180d2e4af: mov r8, r10
    r8 = v9583;

    // 0x180d2e4b2: xor r8, rdi
    r8 = t256;

    // 0x180d2e4b5: imul r8, rdi
    r8 = t257;

    // 0x180d2e4b9: mov rcx, r8
    rcx = v9686;

    // 0x180d2e4bc: shr rcx, 0x3c
    rcx = t258;

    // 0x180d2e4c0: mov r9, r8
    r9 = v9686;

    // 0x180d2e4c3: shr r9, 0x20
    r9 = t259;

    // 0x180d2e4c7: shr r9, cl
    r9 = t260;

    // 0x180d2e4ca: xor r9, r8
    r9 = t261;

    // 0x180d2e4cd: imul r9, rdi
    r9 = t262;

    // 0x180d2e4d1: xor r9, r15
    r9 = t263;

    // 0x180d2e4e6: sete cl
    rcx = t264;

    // 0x180d2e4e9: and ecx, eax
    rcx = t265;

    // 0x180d2e4eb: imul rbx, rcx
    rbx = t266;

    // 0x180d2e4fa: mov r13, rsi
    r13 = v9770;

    // 0x180d2e500: sub r13, rbx
    r13 = t267;

    // 0x180d2e503: imul r13, qword ptr [rbp - 0x28]
    r13 = v9782;

    // 0x180d2e525: mov rax, r14
    rax = v9418;

    // 0x180d2e52b: imul rdx, rcx
    rdx = t268;

    // 0x180d2e52f: add rdx, rax
    rdx = t269;

    // 0x180d2e532: mov r8, rdx
    r8 = v9835;

    // 0x180d2e535: mov rax, r14
    rax = v9418;

    // 0x180d2e538: add rbx, r14
    rbx = t270;

    // 0x180d2e555: mov r11, rax
    r11 = v9883;

    // 0x180d2e562: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8648;

    // 0x180d2e566: mov r10, rsi
    r10 = v9895;

    // 0x180d2e570: mov rcx, r10
    rcx = v9906;

    // 0x180d2e577: mov r9, r10
    r9 = v9906;

    // 0x180d2e59f: mov r10, rsi
    r10 = v9895;

    // 0x180d2e5a9: mov rcx, r10
    rcx = v9967;

    // 0x180d2e5b0: mov r11, r10
    r11 = v9967;

    // 0x180d2e5db: mov rbx, rsi
    rbx = v9895;

    // 0x180d2e5e5: mov rcx, rbx
    rcx = v10034;

    // 0x180d2e5ec: mov r10, rbx
    r10 = v10034;

    // 0x180d2e60a: mov rbx, rsi
    rbx = v9895;

    // 0x180d2e614: mov rcx, rbx
    rcx = v10092;

    // 0x180d2e61b: mov r14, rbx
    r14 = v10092;

    // 0x180d2e643: mov r12, qword ptr [rbp - 0xc0]
    r12 = v7946;

    // 0x180d2e64a: imul rsi, r12
    rsi = t271;

    // 0x180d2e69b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8416;

    // 0x180d2e69f: or rcx, rsi
    rcx = v10219;

    // 0x180d2e6a5: imul rcx, rax
    rcx = v9937;

    // 0x180d2e6a9: mov rax, qword ptr [rbp - 0x40]
    rax = v7608;

    // 0x180d2e6ba: sub rax, r8
    rax = v10295;

    // 0x180d2e6cd: mov r8, rdx
    r8 = v10321;

    // 0x180d2e6da: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7907;

    // 0x180d2e6e1: mov rax, rdi
    rax = v10333;

    // 0x180d2e6e4: xor rax, rdx
    rax = t272;

    // 0x180d2e6e7: imul rax, rdx
    rax = t273;

    // 0x180d2e6eb: mov rcx, rax
    rcx = v10344;

    // 0x180d2e6ee: shr rcx, 0x3c
    rcx = t274;

    // 0x180d2e6f2: mov rsi, rax
    rsi = v10344;

    // 0x180d2e6f5: shr rsi, 0x20
    rsi = t275;

    // 0x180d2e6f9: shr rsi, cl
    rsi = t276;

    // 0x180d2e6fc: xor rsi, rax
    rsi = t277;

    // 0x180d2e709: mov r11, rdi
    r11 = v10333;

    // 0x180d2e70c: xor r11, r10
    r11 = t278;

    // 0x180d2e70f: imul r11, r10
    r11 = t279;

    // 0x180d2e713: mov rcx, r11
    rcx = v10391;

    // 0x180d2e716: shr rcx, 0x3c
    rcx = t280;

    // 0x180d2e71a: mov rax, r11
    rax = v10391;

    // 0x180d2e71d: shr rax, 0x20
    rax = t281;

    // 0x180d2e721: shr rax, cl
    rax = t282;

    // 0x180d2e724: imul rsi, rdx
    rsi = t283;

    // 0x180d2e728: xor rax, r11
    rax = t284;

    // 0x180d2e72b: imul rax, r10
    rax = t285;

    // 0x180d2e739: mov r10, rdi
    r10 = v10333;

    // 0x180d2e73c: xor r10, rdx
    r10 = t286;

    // 0x180d2e73f: imul r10, rdx
    r10 = t287;

    // 0x180d2e743: mov rcx, r10
    rcx = v10446;

    // 0x180d2e746: shr rcx, 0x3c
    rcx = t288;

    // 0x180d2e74a: mov r11, r10
    r11 = v10446;

    // 0x180d2e74d: shr r11, 0x20
    r11 = t289;

    // 0x180d2e751: shr r11, cl
    r11 = t290;

    // 0x180d2e754: xor r11, r10
    r11 = t291;

    // 0x180d2e757: imul r11, rdx
    r11 = t292;

    // 0x180d2e75b: xor r11, rax
    r11 = t293;

    // 0x180d2e768: xor r10, r11
    r10 = t294;

    // 0x180d2e775: mov r11, rdi
    r11 = v10333;

    // 0x180d2e778: xor r11, rdx
    r11 = t295;

    // 0x180d2e77b: imul r11, rdx
    r11 = t296;

    // 0x180d2e77f: mov rcx, r11
    rcx = v10513;

    // 0x180d2e782: shr rcx, 0x3c
    rcx = t297;

    // 0x180d2e786: mov rbx, r11
    rbx = v10513;

    // 0x180d2e789: shr rbx, 0x20
    rbx = t298;

    // 0x180d2e78d: shr rbx, cl
    rbx = t299;

    // 0x180d2e790: xor rbx, r11
    rbx = t300;

    // 0x180d2e793: imul rbx, rdx
    rbx = t301;

    // 0x180d2e797: xor rbx, rax
    rbx = t302;

    // 0x180d2e7a4: xor rcx, rbx
    rcx = t303;

    // 0x180d2e7a7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7652;

    // 0x180d2e7c0: imul r14, r12
    r14 = t304;

    // 0x180d2e7c4: add r14, qword ptr [rbp - 0xe0]
    r14 = t305;

    // 0x180d2e7cf: mov r12, qword ptr [rbp - 0x50]
    r12 = v10145;

    // 0x180d2e7d3: add r14, r12
    r14 = v10604;

    // 0x180d2e7d6: xor rsi, rax
    rsi = t306;

    // 0x180d2e7ea: add rdx, rsi
    rdx = t307;

    // 0x180d2e7ef: or rcx, r10
    rcx = t308;

    // 0x180d2e7f2: sete bl
    rbx = t309;

    // 0x180d2e7ff: xor rdi, r10
    rdi = t310;

    // 0x180d2e802: imul rdi, r10
    rdi = t311;

    // 0x180d2e806: mov rcx, rdi
    rcx = v10667;

    // 0x180d2e809: shr rcx, 0x3c
    rcx = t312;

    // 0x180d2e80d: mov r11, rdi
    r11 = v10667;

    // 0x180d2e810: mov rsi, rdi
    rsi = v10667;

    // 0x180d2e813: shr r11, 0x20
    r11 = t313;

    // 0x180d2e817: shr r11, cl
    r11 = t314;

    // 0x180d2e81a: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8609;

    // 0x180d2e81e: mov rdi, qword ptr [rbp - 0x78]
    rdi = v8691;

    // 0x180d2e822: mov r8d, dword ptr [rbp - 8]
    r8 = t227;

    // 0x180d2e82a: xor r11, rsi
    r11 = t315;

    // 0x180d2e82d: imul r11, r10
    r11 = t316;

    // 0x180d2e831: xor r11, rax
    r11 = t317;

    // 0x180d2e843: sete al
    rax = t318;

    // 0x180d2e850: mov r10, qword ptr [rbp - 0x58]
    r10 = v9453;

    // 0x180d2e854: xor r10, r11
    r10 = t319;

    // 0x180d2e857: imul r10, r11
    r10 = t320;

    // 0x180d2e85b: mov rcx, r10
    rcx = v10759;

    // 0x180d2e85e: shr rcx, 0x3c
    rcx = t321;

    // 0x180d2e862: mov rsi, r10
    rsi = v10759;

    // 0x180d2e865: shr rsi, 0x20
    rsi = t322;

    // 0x180d2e869: shr rsi, cl
    rsi = t323;

    // 0x180d2e86c: mov rcx, qword ptr [rbp - 0x100]
    rcx = v9847;

    // 0x180d2e878: and eax, ebx
    rax = t324;

    // 0x180d2e87e: xor rsi, r10
    rsi = t325;

    // 0x180d2e881: imul rsi, r11
    rsi = t326;

    // 0x180d2e885: xor rsi, r15
    rsi = t327;

    // 0x180d2e88f: imul rdx, rax
    rdx = t328;

    // 0x180d2e893: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7610;

    // 0x180d2e897: mov r13, qword ptr [rbp - 0x20]
    r13 = v7684;

    // 0x180d2e8ac: sub rax, rdx
    rax = t329;

    // 0x180d2e8b3: add rax, rdx
    rax = v10849;

    // 0x180d2e8b6: mov rcx, rsi
    rcx = v10831;

    // 0x180d2e8b9: sub rcx, rax
    rcx = t330;

    // 0x180d2e8c6: add r10, rcx
    r10 = t331;

    // 0x180d2e8d3: mov r8, qword ptr [rbp - 0x18]
    r8 = v8648;

    // 0x180d2e8d7: mov rsi, r8
    rsi = v10919;

    // 0x180d2e8e1: mov rcx, rsi
    rcx = v10930;

    // 0x180d2e8e8: mov r15, rsi
    r15 = v10930;

    // 0x180d2e8fc: mov rbx, r8
    rbx = v10919;

    // 0x180d2e906: mov rcx, rbx
    rcx = v10970;

    // 0x180d2e90d: mov r12, rbx
    r12 = v10970;

    // 0x180d2e93f: mov r11, r8
    r11 = v10919;

    // 0x180d2e949: mov rcx, r11
    rcx = v11048;

    // 0x180d2e950: mov rbx, r11
    rbx = v11048;

    // 0x180d2e971: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9748;

    // 0x180d2e975: mov r12, r13
    r12 = v10855;

    // 0x180d2e993: mov r11, r8
    r11 = v10919;

    // 0x180d2e99d: mov rcx, r11
    rcx = v11150;

    // 0x180d2e9a4: mov rbx, r11
    rbx = v11150;

    // 0x180d2e9b5: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v10160;

    // 0x180d2e9bc: add rcx, rdi
    rcx = v11179;

    // 0x180d2e9bf: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v10571;

    // 0x180d2e9d1: mov rsi, r13
    rsi = v10855;

    // 0x180d2e9f5: mov r11, rdx
    r11 = v11247;

    // 0x180d2ea06: mov rsi, r8
    rsi = v10919;

    // 0x180d2ea10: mov rcx, rsi
    rcx = v11278;

    // 0x180d2ea17: mov rdi, rsi
    rdi = v11278;

    // 0x180d2ea1e: shr rdi, cl
    rdi = v11293;

    // 0x180d2ea2f: add r10, rax
    r10 = v10889;

    // 0x180d2ea32: mov rax, rdi
    rax = v11318;

    // 0x180d2ea35: sub rax, r10
    rax = t332;

    // 0x180d2ea42: add rdi, rax
    rdi = t333;

    // 0x180d2ea48: mov r14, qword ptr [rbp - 0x30]
    r14 = v7652;

    // 0x180d2ea60: mov rcx, r8
    rcx = v11384;

    // 0x180d2ea67: mov rax, r8
    rax = v11384;

    // 0x180d2ea74: mov r12, qword ptr [rbp - 0x28]
    r12 = v10206;

    // 0x180d2ea8d: mov rbx, qword ptr [rbp - 0x60]
    rbx = v7610;

    // 0x180d2ea96: mov rdx, r14
    rdx = v11366;

    // 0x180d2ea99: lea r15, [r10 + rdi]
    r15 = v11336;

    // 0x180d2eaa7: sub r11, r15
    r11 = t334;

    // 0x180d2eab1: mov r9, rcx
    r9 = v11482;

    // 0x180d2eab8: sub rax, r10
    rax = t335;

    // 0x180d2eabb: sub rax, rdi
    rax = v11501;

    // 0x180d2eabe: sub rax, r11
    rax = v11509;

    // 0x180d2eacb: add r13, rax
    r13 = t336;

    // 0x180d2eace: mov r8, qword ptr [rbp - 0x48]
    r8 = v8416;

    // 0x180d2eadf: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v8049;

    // 0x180d2eaed: mov rcx, rsi
    rcx = v11555;

    // 0x180d2eaf4: mov rax, rsi
    rax = v11555;

    // 0x180d2eb19: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7868;

    // 0x180d2eb34: mov r9, rsi
    r9 = v11631;

    // 0x180d2eb45: mov r14, qword ptr [rbp - 0x40]
    r14 = v10802;

    // 0x180d2eb49: imul rsi, r14
    rsi = t337;

    // 0x180d2eb4d: add rsi, rdx
    rsi = t338;

    // 0x180d2eb57: sub rdx, r9
    rdx = v11611;

    // 0x180d2eb6e: sub rax, r10
    rax = t339;

    // 0x180d2eb71: sub rax, rdi
    rax = v11712;

    // 0x180d2eb78: sub rax, r11
    rax = v11720;

    // 0x180d2eb7b: sub rax, r13
    rax = v11732;

    // 0x180d2eb88: add rdx, rax
    rdx = t340;

    // 0x180d2eb8b: add r15, qword ptr [rbp - 0xe8]
    r15 = t341;

    // 0x180d2eb92: add r15, r11
    r15 = v11758;

    // 0x180d2eb95: add r15, r13
    r15 = v11766;

    // 0x180d2ebaa: add r15, rax
    r15 = t342;

    // 0x180d2ebad: add r15, rdx
    r15 = v11799;

    // 0x180d2ebb7: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7837;

    // 0x180d2ebbe: sub rdx, rcx
    rdx = t343;

    // 0x180d2ebcb: add rax, rdx
    rax = t344;

    // 0x180d2ebce: mov rdx, qword ptr [rbp - 0x108]
    rdx = v10246;

    // 0x180d2ebde: mov rdi, qword ptr [rbp - 0x110]
    rdi = v10219;

    // 0x180d2ebe5: or rdi, r8
    rdi = v11857;

    // 0x180d2ebeb: imul rdi, rax
    rdi = v11838;

    // 0x180d2ebfc: add rax, rdi
    rax = t345;

    // 0x180d2ebff: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7035;

    // 0x180d2ec14: mov rsi, rbx
    rsi = v11457;

    // 0x180d2ec1a: mov rdx, rax
    rdx = v11923;

    // 0x180d2ec76: mov r11, qword ptr [rbp - 0xc8]
    r11 = v8631;

    // 0x180d2ec7d: imul esi, r11d
    rsi = t346;

    // 0x180d2ec81: add eax, esi
    rax = t347;

    // 0x180d2ec83: add eax, 0xb4a1165d
    rax = t348;

    // 0x180d2ec92: imul rsi, rax
    rsi = t349;

    // 0x180d2ec96: mov rax, qword ptr [rbp - 0x38]
    rax = v7881;

    // 0x180d2ec9a: sub rax, rdx
    rax = t350;

    // 0x180d2ecab: lea r8, [rax + r9]
    r8 = t351;

    // 0x180d2ecaf: imul r8, r14
    r8 = t352;

    // 0x180d2ecb3: lea r13, [rdx + r8]
    r13 = t353;

    // 0x180d2ecb7: sub r9, r13
    r9 = t354;

    // 0x180d2ecba: add rsi, r9
    rsi = t355;

    // 0x180d2ecbd: mov rbx, qword ptr [rbp - 8]
    rbx = v10857;

    // 0x180d2ecc5: sub rcx, r13
    rcx = t356;

    // 0x180d2ecc8: sub rcx, rsi
    rcx = v12109;

    // 0x180d2ecd5: add rdi, rcx
    rdi = t357;

    // 0x180d2ece2: mov rax, qword ptr [rbp - 0x58]
    rax = v9453;

    // 0x180d2ece6: mov rdx, rax
    rdx = v12137;

    // 0x180d2ece9: xor rdx, r12
    rdx = t358;

    // 0x180d2ecec: imul rdx, r12
    rdx = t359;

    // 0x180d2ecf0: mov rcx, rdx
    rcx = v12148;

    // 0x180d2ecf3: shr rcx, 0x3c
    rcx = t360;

    // 0x180d2ecf7: mov r10, rdx
    r10 = v12148;

    // 0x180d2ecfa: shr r10, 0x20
    r10 = t361;

    // 0x180d2ecfe: shr r10, cl
    r10 = t362;

    // 0x180d2ed01: add r9, r11
    r9 = t363;

    // 0x180d2ed0e: xor rax, r14
    rax = t364;

    // 0x180d2ed11: imul rax, r14
    rax = t365;

    // 0x180d2ed15: mov rcx, rax
    rcx = v12194;

    // 0x180d2ed18: mov r11, rax
    r11 = v12194;

    // 0x180d2ed1b: shr rcx, 0x3c
    rcx = t366;

    // 0x180d2ed1f: shr rax, 0x20
    rax = t367;

    // 0x180d2ed23: shr rax, cl
    rax = t368;

    // 0x180d2ed26: xor r10, rdx
    r10 = t369;

    // 0x180d2ed29: imul r10, r12
    r10 = t370;

    // 0x180d2ed2d: xor rax, r11
    rax = t371;

    // 0x180d2ed30: imul rax, r14
    rax = t372;

    // 0x180d2ed34: xor rax, r10
    rax = t373;

    // 0x180d2ed41: xor rcx, rax
    rcx = t374;

    // 0x180d2ed4e: imul rax, rcx
    rax = t375;

    // 0x180d2ed5c: mov r11, qword ptr [rbp - 0xb0]
    r11 = v7920;

    // 0x180d2ed63: imul rdx, r11
    rdx = t376;

    // 0x180d2ed75: add rdx, rcx
    rdx = v12271;

    // 0x180d2ed82: add r12, rdx
    r12 = t377;

    // 0x180d2ed85: add r12, rax
    r12 = t378;

    // 0x180d2ed92: imul rax, r11
    rax = t379;

    // 0x180d2ed96: add rax, qword ptr [rbp - 0xa0]
    rax = t380;

    // 0x180d2ed9d: mov rdx, rax
    rdx = v12313;

    // 0x180d2edaa: add rax, rdx
    rax = t381;

    // 0x180d2edad: mov rdx, qword ptr [rbp - 0x10]
    rdx = v11108;

    // 0x180d2edb5: sub rcx, r12
    rcx = v12277;

    // 0x180d2edb8: add rax, rcx
    rax = v12325;

    // 0x180d2edbb: mov r10, rcx
    r10 = v12339;

    // 0x180d2edbe: sub rcx, r11
    rcx = t382;

    // 0x180d2edc1: add rcx, r15
    rcx = t383;

    // 0x180d2edc4: mov rbx, r15
    rbx = v11954;

    // 0x180d2edc7: sub rbx, r13
    rbx = t384;

    // 0x180d2edca: sub r9, rsi
    r9 = v12177;

    // 0x180d2edcd: add r8, rsi
    r8 = v12081;

    // 0x180d2edd0: sub rbx, rsi
    rbx = v12375;

    // 0x180d2edd7: sub r9, rdi
    r9 = v12383;

    // 0x180d2eddf: mov rdx, qword ptr [rbp - 0x38]
    rdx = v12058;

    // 0x180d2ede3: sub rdx, r8
    rdx = t385;

    // 0x180d2ede6: sub rdx, rdi
    rdx = v12425;

    // 0x180d2ede9: sub rdx, r9
    rdx = v12433;

    // 0x180d2edf6: add rdx, rsi
    rdx = t386;

    // 0x180d2edf9: mov rsi, rdx
    rsi = v12451;

    // 0x180d2edfc: mov r15, rdx
    r15 = v12451;

    // 0x180d2edff: mov r14, qword ptr [rbp - 0x18]
    r14 = v11482;

    // 0x180d2ee07: sub rbx, rdi
    rbx = v12399;

    // 0x180d2ee0a: sub rbx, r9
    rbx = v12469;

    // 0x180d2ee0d: sub rbx, rsi
    rbx = v12477;

    // 0x180d2ee1a: add r11, rbx
    r11 = t387;

    // 0x180d2ee2f: add r8, rdx
    r8 = t388;

    // 0x180d2ee32: add r8, rdi
    r8 = v12524;

    // 0x180d2ee35: add r8, r9
    r8 = v12532;

    // 0x180d2ee38: sub r15, rsi
    r15 = v12461;

    // 0x180d2ee3b: add r8, rsi
    r8 = v12540;

    // 0x180d2ee3e: mov r13, qword ptr [rbp - 0x28]
    r13 = v11417;

    // 0x180d2ee46: sub r15, r11
    r15 = v12548;

    // 0x180d2ee49: add r8, r11
    r8 = v12556;

    // 0x180d2ee51: add r8, r15
    r8 = v12578;

    // 0x180d2ee54: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7035;

    // 0x180d2ee5c: mov r15, qword ptr [rbp - 0x128]
    r15 = v7894;

    // 0x180d2ee63: mov r11, qword ptr [rbp - 0xd0]
    r11 = v7595;

    // 0x180d2ee6a: sub r15, r11
    r15 = t389;

    // 0x180d2ee77: mov rdi, qword ptr [rbp - 0x40]
    rdi = v10802;

    // 0x180d2ee7b: imul r9, rdi
    r9 = t390;

    // 0x180d2ee7f: or rdi, qword ptr [rbp - 8]
    rdi = v12625;

    // 0x180d2ee83: mov r8, rdi
    r8 = v12631;

    // 0x180d2ee86: or r8, r14
    r8 = v12638;

    // 0x180d2ee89: or r8, qword ptr [rbp - 0x10]
    r8 = v12640;

    // 0x180d2ee8d: mov rsi, r8
    rsi = v12647;

    // 0x180d2ee90: mov rdx, qword ptr [rbp - 0x20]
    rdx = v11247;

    // 0x180d2ee94: or rsi, rdx
    rsi = v12654;

    // 0x180d2ee97: imul rsi, r15
    rsi = t391;

    // 0x180d2ee9b: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v7850;

    // 0x180d2eea2: sub rbx, r11
    rbx = t392;

    // 0x180d2eea5: add r11, rsi
    r11 = t393;

    // 0x180d2eea8: sub rbx, rsi
    rbx = t394;

    // 0x180d2eeab: sub r15, rsi
    r15 = t395;

    // 0x180d2eeb2: add r11, rbx
    r11 = v12679;

    // 0x180d2eeb5: sub r15, rbx
    r15 = v12695;

    // 0x180d2eeb8: mov r14, qword ptr [rbp - 0x48]
    r14 = v11537;

    // 0x180d2eec0: add r15, r11
    r15 = v12707;

    // 0x180d2eec3: mov rbx, qword ptr [rbp - 0x68]
    rbx = v7035;

    // 0x180d2eedd: add rsi, qword ptr [rbp - 0xb0]
    rsi = v7920;

    // 0x180d2eee4: add rsi, r12
    rsi = v12756;

    // 0x180d2eee7: mov r15, rdx
    r15 = v12656;

    // 0x180d2eeee: add rsi, rax
    rsi = v12764;

    // 0x180d2eef1: sub r10, rax
    r10 = v12355;

    // 0x180d2eef4: sub rcx, rax
    rcx = v12365;

    // 0x180d2eef7: mov rax, r10
    rax = v12786;

    // 0x180d2eefa: mov r12, qword ptr [rbp - 0x18]
    r12 = v11482;

    // 0x180d2ef02: sub rcx, rax
    rcx = v12794;

    // 0x180d2ef0f: add r11, rcx
    r11 = t396;

    // 0x180d2ef12: add rsi, rax
    rsi = v12778;

    // 0x180d2ef15: sub r10, rax
    r10 = v12786;

    // 0x180d2ef18: mov rcx, r13
    rcx = v12564;

    // 0x180d2ef1f: add rsi, r11
    rsi = v12828;

    // 0x180d2ef22: sub r10, r11
    r10 = v12836;

    // 0x180d2ef25: mov r13, r14
    r13 = v12723;

    // 0x180d2ef2c: add r10, rsi
    r10 = v12850;

    // 0x180d2ef2f: mov rdx, rbx
    rdx = v12737;

    // 0x180d2ef39: mov rax, qword ptr [rbp - 0x130]
    rax = v7933;

    // 0x180d2ef40: sub rax, qword ptr [rbp - 0x30]
    rax = t397;

    // 0x180d2ef4e: add rax, rsi
    rax = t398;

    // 0x180d2ef51: or r8, r14
    r8 = v12647;

    // 0x180d2ef54: or r8, rcx
    r8 = v12913;

    // 0x180d2ef57: mov rbx, rcx
    rbx = v12844;

    // 0x180d2ef5a: mov r10, r15
    r10 = v12772;

    // 0x180d2ef5d: or r8, r15
    r8 = v12920;

    // 0x180d2ef60: imul r8, rax
    r8 = t399;

    // 0x180d2ef64: add r8, qword ptr [rbp - 0x38]
    r8 = t400;

    // 0x180d2ef6f: mov r14, rdx
    r14 = v12880;

    // 0x180d2ef72: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v7946;

    // 0x180d2ef79: mov rdx, qword ptr [rbp - 0x120]
    rdx = v8539;

    // 0x180d2ef80: sub rsi, rdx
    rsi = v12963;

    // 0x180d2ef83: imul rdi, rsi
    rdi = t401;

    // 0x180d2ef87: add rdx, rdi
    rdx = v12975;

    // 0x180d2ef94: sub rax, rdx
    rax = t402;

    // 0x180d2ef97: mov r8, qword ptr [rbp - 0x10]
    r8 = v11108;

    // 0x180d2ef9f: add rdi, rax
    rdi = v12975;

    // 0x180d2efa2: sub rsi, rdi
    rsi = t403;

    // 0x180d2efa5: mov rdi, qword ptr [rbp - 0x50]
    rdi = v10145;

    // 0x180d2efa9: sub rdi, rdx
    rdi = t404;

    // 0x180d2efac: mov r11, qword ptr [rbp - 0xd8]
    r11 = v8049;

    // 0x180d2efb3: mov rcx, r11
    rcx = v13029;

    // 0x180d2efb6: sub rcx, rdx
    rcx = t405;

    // 0x180d2efb9: add rdx, rax
    rdx = v12979;

    // 0x180d2efbc: sub rdi, rax
    rdi = v13021;

    // 0x180d2efbf: sub rcx, rax
    rcx = v13033;

    // 0x180d2efc6: add rdx, rdi
    rdx = v13041;

    // 0x180d2efc9: sub rsi, rdi
    rsi = v13011;

    // 0x180d2efcc: sub rcx, rdi
    rcx = v13057;

    // 0x180d2efcf: mov rax, rsi
    rax = v13077;

    // 0x180d2efd6: add rdx, rax
    rdx = v13069;

    // 0x180d2efd9: sub rcx, rax
    rcx = v13085;

    // 0x180d2efdc: sub rsi, rax
    rsi = v13077;

    // 0x180d2efe3: add rdx, rcx
    rdx = v13099;

    // 0x180d2efe6: sub rsi, rcx
    rsi = v13115;

    // 0x180d2efed: add rsi, rdx
    rsi = v13127;

    // 0x180d2eff7: mov r15, qword ptr [rbp - 0xe8]
    r15 = v7582;

    // 0x180d2effe: mov rcx, qword ptr [rbp - 0x118]
    rcx = v10614;

    // 0x180d2f005: lea r14, [r15 + rcx]
    r14 = t406;

    // 0x180d2f013: sub rax, r14
    rax = t407;

    // 0x180d2f01b: add rcx, rax
    rcx = v13168;

    // 0x180d2f01e: mov rsi, qword ptr [rbp - 0x90]
    rsi = v10831;

    // 0x180d2f025: sub rsi, rcx
    rsi = t408;

    // 0x180d2f032: add rdi, rsi
    rdi = t409;

    // 0x180d2f039: mov rsi, qword ptr [rbp - 0x80]
    rsi = v11318;

    // 0x180d2f03d: sub rsi, rcx
    rsi = t410;

    // 0x180d2f040: sub rsi, rdi
    rsi = v13220;

    // 0x180d2f043: mov r8, rsi
    r8 = v13228;

    // 0x180d2f050: add rsi, r8
    rsi = t411;

    // 0x180d2f053: add rcx, r15
    rcx = t412;

    // 0x180d2f056: mov r8, qword ptr [rbp - 0xa8]
    r8 = v11983;

    // 0x180d2f05d: sub r8, rcx
    r8 = t413;

    // 0x180d2f064: sub r8, rdi
    r8 = v13258;

    // 0x180d2f067: sub r8, rsi
    r8 = v13270;

    // 0x180d2f074: mov r10, r11
    r10 = v13029;

    // 0x180d2f077: mov r12, r11
    r12 = v13029;

    // 0x180d2f081: mov rcx, r10
    rcx = v13299;

    // 0x180d2f088: mov r11, r10
    r11 = v13299;

    // 0x180d2f09c: add rbx, r8
    rbx = t414;

    // 0x180d2f0b0: mov r10, r12
    r10 = v13290;

    // 0x180d2f0ba: mov rcx, r10
    rcx = v13360;

    // 0x180d2f0bd: mov r12, r10
    r12 = v13360;

    // 0x180d2f0e2: add rax, r14
    rax = v13170;

    // 0x180d2f0e5: add rax, rdi
    rax = v13416;

    // 0x180d2f0e8: mov r8, qword ptr [rbp - 0x18]
    r8 = v11482;

    // 0x180d2f0f0: sub rcx, rax
    rcx = t415;

    // 0x180d2f0f3: sub rcx, rsi
    rcx = v13438;

    // 0x180d2f0f6: sub rcx, rbx
    rcx = v13446;

    // 0x180d2f103: add rdx, rcx
    rdx = t416;

    // 0x180d2f106: add rax, rsi
    rax = v13424;

    // 0x180d2f109: add rax, rbx
    rax = v13472;

    // 0x180d2f116: add rcx, rax
    rcx = t417;

    // 0x180d2f11d: add rcx, rdx
    rcx = v13490;

    // 0x180d2f120: mov r12, qword ptr [rbp - 0x68]
    r12 = v7035;

    // 0x180d2f12c: mov rcx, qword ptr [rbp - 0x78]
    rcx = v11631;

    // 0x180d2f130: add rcx, r15
    rcx = v13166;

    // 0x180d2f13d: add rax, rcx
    rax = t418;

    // 0x180d2f140: mov rcx, qword ptr [rbp - 0x70]
    rcx = v11693;

    // 0x180d2f148: add rax, rcx
    rax = v13535;

    // 0x180d2f15d: add rax, r9
    rax = t419;

    // 0x180d2f160: add rax, 0x3b790
    rax = t420;

    // 0x180d2f16b: sub r9, rax
    r9 = v12627;

    // 0x180d2f178: add rcx, r9
    rcx = t421;

    // 0x180d2f180: sub r9, rcx
    r9 = v13590;

    // 0x180d2f18d: add rdx, r9
    rdx = t422;

    // 0x180d2f195: sub r9, rdx
    r9 = v13612;

    // 0x180d2f1a2: lea rdi, [r9 + rsi]
    rdi = t423;

    // 0x180d2f1aa: sub r9, rdi
    r9 = v13634;

    // 0x180d2f1b7: add r8, r9
    r8 = t424;

    // 0x180d2f1bf: sub r9, r8
    r9 = v13650;

    // 0x180d2f1c2: add r9, rsi
    r9 = t425;

    // 0x180d2f1c9: mov rsi, qword ptr [rbp - 0x88]
    rsi = v11656;

    // 0x180d2f1d0: add rsi, rax
    rsi = v13692;

    // 0x180d2f1d3: add rsi, rcx
    rsi = v13694;

    // 0x180d2f1d6: add rsi, rdx
    rsi = v13702;

    // 0x180d2f1d9: add rsi, rdi
    rsi = v13710;

    // 0x180d2f1dc: add rsi, r8
    rsi = v13718;

    // 0x180d2f1df: add rsi, r9
    rsi = v13726;

    // 0x180d2f1e2: add rsi, qword ptr [rbp - 0x98]
    rsi = t426;

    // 0x180d2f1f3: add rax, rsi
    rax = t427;

    // 0x180d2f1fd: pop rbp
    rbp = v7555;

    // 0x1803907f7: mov rsp, r12
    rsp = v13510;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11887;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12590;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12729;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6704;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v12872;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v12942;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13147;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180390807: call qword ptr [rax + 0xf8]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t428;
    *(uint8_t*)0x7fff001fee4e = t429;
    *(uint8_t*)0x7fff001fee4d = t430;
    *(uint8_t*)0x7fff001fee4c = t431;
    *(uint8_t*)0x7fff001fee4b = t432;
    *(uint8_t*)0x7fff001fee4a = t433;
    *(uint8_t*)0x7fff001fee49 = t434;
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
    *(uint8_t*)0x7fff001fee7f = t435;
    *(uint8_t*)0x7fff001fee7e = t436;
    *(uint8_t*)0x7fff001fee7d = t437;
    *(uint8_t*)0x7fff001fee7c = t438;
    *(uint8_t*)0x7fff001fee7b = t439;
    *(uint8_t*)0x7fff001fee7a = t440;
    *(uint8_t*)0x7fff001fee79 = t441;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t442;
    *(uint8_t*)0x7fff001fee26 = t443;
    *(uint8_t*)0x7fff001fee25 = t444;
    *(uint8_t*)0x7fff001fee24 = t445;
    *(uint8_t*)0x7fff001fee23 = t446;
    *(uint8_t*)0x7fff001fee22 = t447;
    *(uint8_t*)0x7fff001fee21 = t448;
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
    *(uint8_t*)0x7fff001feebf = t449;
    *(uint8_t*)0x7fff001feebe = t450;
    *(uint8_t*)0x7fff001feebd = t451;
    *(uint8_t*)0x7fff001feebc = t452;
    *(uint8_t*)0x7fff001feebb = t453;
    *(uint8_t*)0x7fff001feeba = t454;
    *(uint8_t*)0x7fff001feeb9 = t455;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t456;
    *(uint8_t*)0x7fff001feec6 = t457;
    *(uint8_t*)0x7fff001feec5 = t458;
    *(uint8_t*)0x7fff001feec4 = t459;
    *(uint8_t*)0x7fff001feec3 = t460;
    *(uint8_t*)0x7fff001feec2 = t461;
    *(uint8_t*)0x7fff001feec1 = t462;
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
    *(uint8_t*)0x7fff001feee7 = t463;
    *(uint8_t*)0x7fff001feee6 = t464;
    *(uint8_t*)0x7fff001feee5 = t465;
    *(uint8_t*)0x7fff001feee4 = t466;
    *(uint8_t*)0x7fff001feee3 = t467;
    *(uint8_t*)0x7fff001feee2 = t468;
    *(uint8_t*)0x7fff001feee1 = t469;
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
    *(uint8_t*)0x7fff001feeff = t470;
    *(uint8_t*)0x7fff001feefe = t471;
    *(uint8_t*)0x7fff001feefd = t472;
    *(uint8_t*)0x7fff001feefc = t473;
    *(uint8_t*)0x7fff001feefb = t474;
    *(uint8_t*)0x7fff001feefa = t475;
    *(uint8_t*)0x7fff001feef9 = t476;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t477;
    *(uint8_t*)0x7fff001fef0e = t478;
    *(uint8_t*)0x7fff001fef0d = t479;
    *(uint8_t*)0x7fff001fef0c = t480;
    *(uint8_t*)0x7fff001fef0b = t481;
    *(uint8_t*)0x7fff001fef0a = t482;
    *(uint8_t*)0x7fff001fef09 = t483;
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
    *(uint8_t*)0x7fff001fef37 = t484;
    *(uint8_t*)0x7fff001fef36 = t485;
    *(uint8_t*)0x7fff001fef35 = t486;
    *(uint8_t*)0x7fff001fef34 = t487;
    *(uint8_t*)0x7fff001fef33 = t488;
    *(uint8_t*)0x7fff001fef32 = t489;
    *(uint8_t*)0x7fff001fef31 = t490;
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
    *(uint8_t*)0x7fff001fef67 = t491;
    *(uint8_t*)0x7fff001fef66 = t492;
    *(uint8_t*)0x7fff001fef65 = t493;
    *(uint8_t*)0x7fff001fef64 = t494;
    *(uint8_t*)0x7fff001fef63 = t495;
    *(uint8_t*)0x7fff001fef62 = t496;
    *(uint8_t*)0x7fff001fef61 = t497;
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
    *(uint8_t*)0x7fff001fef7f = t498;
    *(uint8_t*)0x7fff001fef7e = t499;
    *(uint8_t*)0x7fff001fef7d = t500;
    *(uint8_t*)0x7fff001fef7c = t501;
    *(uint8_t*)0x7fff001fef7b = t502;
    *(uint8_t*)0x7fff001fef7a = t503;
    *(uint8_t*)0x7fff001fef79 = t504;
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
    *(uint8_t*)0x7fff001fefbf = t505;
    *(uint8_t*)0x7fff001fefbe = t506;
    *(uint8_t*)0x7fff001fefbd = t507;
    *(uint8_t*)0x7fff001fefbc = t508;
    *(uint8_t*)0x7fff001fefbb = t509;
    *(uint8_t*)0x7fff001fefba = t510;
    *(uint8_t*)0x7fff001fefb9 = t511;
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

    // 0x1803981cf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180a1aa9a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180a1aaab: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181103d5e: push rbp
    *(uint8_t*)0x7fff001fee37 = t505;
    *(uint8_t*)0x7fff001fee36 = t506;
    *(uint8_t*)0x7fff001fee35 = t507;
    *(uint8_t*)0x7fff001fee34 = t508;
    *(uint8_t*)0x7fff001fee33 = t509;
    *(uint8_t*)0x7fff001fee32 = t510;
    *(uint8_t*)0x7fff001fee31 = t511;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181103d6d: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x181103d79: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t512;
    *(uint8_t*)0x7fff001fee26 = t513;
    *(uint8_t*)0x7fff001fee25 = t514;
    *(uint8_t*)0x7fff001fee24 = t515;
    *(uint8_t*)0x7fff001fee23 = t516;
    *(uint8_t*)0x7fff001fee22 = t517;
    *(uint8_t*)0x7fff001fee21 = t518;
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x181103d82: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t519;
    *(uint8_t*)0x7fff001fed2e = t520;
    *(uint8_t*)0x7fff001fed2d = t521;
    *(uint8_t*)0x7fff001fed2c = t522;
    *(uint8_t*)0x7fff001fed2b = t523;
    *(uint8_t*)0x7fff001fed2a = t524;
    *(uint8_t*)0x7fff001fed29 = t525;
    *(uint64_t*)0x7fff001fed28 = v2818;

    // 0x181103db0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x3769df4356334487;

    // 0x181103dc3: cmp r15, rax
    *(bytes<0>*)<sym> = 0x3769df4356334488;

    // 0x181103e0b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t526;
    *(uint8_t*)0x7fff001fed46 = t527;
    *(uint8_t*)0x7fff001fed45 = t528;
    *(uint8_t*)0x7fff001fed44 = t529;
    *(uint8_t*)0x7fff001fed43 = t530;
    *(uint8_t*)0x7fff001fed42 = t531;
    *(uint8_t*)0x7fff001fed41 = t532;
    *(uint64_t*)0x7fff001fed40 = v2933;

    // 0x181103e1a: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t533;
    *(uint8_t*)0x7fff001fed3e = t534;
    *(uint8_t*)0x7fff001fed3d = t535;
    *(uint8_t*)0x7fff001fed3c = t536;
    *(uint8_t*)0x7fff001fed3b = t537;
    *(uint8_t*)0x7fff001fed3a = t538;
    *(uint8_t*)0x7fff001fed39 = t539;
    *(uint64_t*)0x7fff001fed38 = v2952;

    // 0x181103e29: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t540;
    *(uint8_t*)0x7fff001fed36 = t541;
    *(uint8_t*)0x7fff001fed35 = t542;
    *(uint8_t*)0x7fff001fed34 = t543;
    *(uint8_t*)0x7fff001fed33 = t544;
    *(uint8_t*)0x7fff001fed32 = t545;
    *(uint8_t*)0x7fff001fed31 = t546;
    *(uint64_t*)0x7fff001fed30 = v2965;

    // 0x181103e40: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2980;

    // 0x181103e4c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2993;

    // 0x181103e58: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t547;
    *(uint8_t*)0x7fff001fee0e = t548;
    *(uint8_t*)0x7fff001fee0d = t549;
    *(uint8_t*)0x7fff001fee0c = t550;
    *(uint8_t*)0x7fff001fee0b = t551;
    *(uint8_t*)0x7fff001fee0a = t552;
    *(uint8_t*)0x7fff001fee09 = t553;
    *(uint64_t*)0x7fff001fee08 = v3006;

    // 0x181103e64: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3019;

    // 0x181103e70: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v3032;

    // 0x181103e7f: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v3045;

    // 0x181103e90: mov qword ptr [r8 + rsi], r11
    *(uint8_t*)0x7fff001fed17 = t554;
    *(uint8_t*)0x7fff001fed16 = t555;
    *(uint8_t*)0x7fff001fed15 = t556;
    *(uint8_t*)0x7fff001fed14 = t557;
    *(uint8_t*)0x7fff001fed13 = t558;
    *(uint8_t*)0x7fff001fed12 = t559;
    *(uint8_t*)0x7fff001fed11 = t560;
    *(uint64_t*)0x7fff001fed10 = v2978;

    // 0x181103e97: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t554;
    *(uint8_t*)0x7fff001fed4e = t555;
    *(uint8_t*)0x7fff001fed4d = t556;
    *(uint8_t*)0x7fff001fed4c = t557;
    *(uint8_t*)0x7fff001fed4b = t558;
    *(uint8_t*)0x7fff001fed4a = t559;
    *(uint8_t*)0x7fff001fed49 = t560;
    *(uint64_t*)0x7fff001fed48 = v2978;

    // 0x181103f55: mov qword ptr [r11 + r8], rsi
    *(uint64_t*)0x7fff001fed10 = v3254;

    // 0x181103f8d: mov qword ptr [r11 + r8], rcx
    *(uint8_t*)0x7fff001fed17 = t561;
    *(uint8_t*)0x7fff001fed16 = t562;
    *(uint8_t*)0x7fff001fed15 = t563;
    *(uint8_t*)0x7fff001fed14 = t564;
    *(uint8_t*)0x7fff001fed13 = t565;
    *(uint8_t*)0x7fff001fed12 = t566;
    *(uint8_t*)0x7fff001fed11 = t567;
    *(uint64_t*)0x7fff001fed10 = v3071;

    // 0x181103fff: mov qword ptr [r11 + r8], rsi
    *(uint64_t*)0x7fff001fed10 = v3254;

    // 0x181104013: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v2909;

    // 0x181104073: cmp r15, r8
    *(bytes<0>*)<sym> = 0xaccf38d7fea05a4;

    // 0x18110407e: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3598;

    // 0x181104096: mov word ptr [rbx + r11], dx
    *(uint8_t*)0x7fff001fed11 = t553;
    *(uint16_t*)0x7fff001fed10 = t568;

    // 0x1811040ec: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3589;

    // 0x18110410c: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x1811041ec: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3994;

    // 0x1811041fb: mov qword ptr [rbp - 0xd8], r14
    *(uint64_t*)0x7fff001fed58 = v4015;

    // 0x181104221: movdqu xmmword ptr [rbx + r11], xmm1
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x181104247: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v2873;

    // 0x18110425f: mov qword ptr [rdi + rdx], rsi
    *(uint64_t*)0x7fff001fed10 = v3972;

    // 0x181104297: mov qword ptr [rdi + rdx], rsi
    *(uint64_t*)0x7fff001fed10 = v3972;

    // 0x1811042c3: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v2831;

    // 0x1811042de: mov dword ptr [rsi + rdx], ecx
    *(uint8_t*)0x7fff001fed13 = t569;
    *(uint8_t*)0x7fff001fed12 = t570;
    *(uint8_t*)0x7fff001fed11 = t571;
    *(uint32_t*)0x7fff001fed10 = t572;

    // 0x181104312: mov word ptr [rax + rdx], cx
    *(uint8_t*)0x7fff001fed11 = t571;
    *(uint16_t*)0x7fff001fed10 = t573;

    // 0x181104320: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v3910;

    // 0x181104324: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfc82e4aabf04a7b9;

    // 0x181104338: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfc82e4aabf04a7ba;

    // 0x1811043f4: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v4389;

    // 0x181104400: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = v4210;
    *(uint8_t*)0x7fff001fed6e = v4211;
    *(uint8_t*)0x7fff001fed6d = v4212;
    *(uint8_t*)0x7fff001fed6c = v4213;
    *(uint8_t*)0x7fff001fed6b = v4287;
    *(uint8_t*)0x7fff001fed6a = v4288;
    *(uint8_t*)0x7fff001fed69 = v4343;
    *(uint64_t*)0x7fff001fed68 = v4602;

    // 0x181104411: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v4627;

    // 0x181104434: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xee5a503e7d00ce06;

    // 0x18110443b: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v4679;

    // 0x18110447e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4bf7c1bedcc3aa62;

    // 0x1811044c5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe5ab2eb6fe63ebd4;

    // 0x1811044cd: mov dword ptr [rbp - 0x54], edx
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x18110452d: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4965;

    // 0x181104542: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4993;

    // 0x181104566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x399cb1c340a0120b;

    // 0x1811045ab: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x14c2125b63ceb1ed;

    // 0x1811045fa: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd3c829c63f7341e7;

    // 0x181104604: mov dword ptr [rbp - 0x4c], edi
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x181104633: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v5285;

    // 0x181104656: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5333;

    // 0x18110475d: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5647;

    // 0x1811047b6: and esi, edi
    *(bytes<0>*)<sym> = t574;

    // 0x1811047c8: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t575;
    *(uint8_t*)0x7fff001fee26 = t576;
    *(uint8_t*)0x7fff001fee25 = t577;
    *(uint8_t*)0x7fff001fee24 = t578;
    *(uint8_t*)0x7fff001fee23 = t579;
    *(uint8_t*)0x7fff001fee22 = t580;
    *(uint8_t*)0x7fff001fee21 = t581;
    *(uint64_t*)0x7fff001fee20 = v5753;

    // 0x1811047cf: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t582;
    *(uint8_t*)0x7fff001fedf6 = t583;
    *(uint8_t*)0x7fff001fedf5 = t584;
    *(uint8_t*)0x7fff001fedf4 = t585;
    *(uint8_t*)0x7fff001fedf3 = t586;
    *(uint8_t*)0x7fff001fedf2 = t587;
    *(uint8_t*)0x7fff001fedf1 = t588;
    *(uint64_t*)0x7fff001fedf0 = v5795;

    // 0x181104848: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5945;

    // 0x18110485f: cmp rax, rcx
    *(bytes<0>*)<sym> = t589;

    // 0x181104868: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v5986;

    // 0x1811048a8: cmp rbx, rax
    *(bytes<0>*)<sym> = t590;

    // 0x1811048af: mov byte ptr [rbp - 1], r11b
    *(uint8_t*)0x7fff001fee2f = t591;
    *(uint8_t*)0x7fff001fee2f = t591;

    // 0x1811048df: mov ebx, r15d
    *(bytes<0>*)<sym> = t592;

    // 0x1811048f7: cmp rdx, rax
    *(bytes<0>*)<sym> = t593;

    // 0x1811048fd: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = t594;

    // 0x1811049b5: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t595;
    *(uint8_t*)0x7fff001fee1e = t596;
    *(uint8_t*)0x7fff001fee1d = t597;
    *(uint8_t*)0x7fff001fee1c = t598;
    *(uint8_t*)0x7fff001fee1b = t599;
    *(uint8_t*)0x7fff001fee1a = t600;
    *(uint8_t*)0x7fff001fee19 = t601;
    *(uint64_t*)0x7fff001fee18 = v6391;

    // 0x1811049fc: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t602;
    *(uint8_t*)0x7fff001fee46 = t603;
    *(uint8_t*)0x7fff001fee45 = t604;
    *(uint8_t*)0x7fff001fee44 = t605;
    *(uint8_t*)0x7fff001fee43 = t606;
    *(uint8_t*)0x7fff001fee42 = t607;
    *(uint8_t*)0x7fff001fee41 = t608;
    *(uint64_t*)0x7fff001fee40 = v6399;

    // 0x181104a00: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t609;
    *(uint8_t*)0x7fff001fee7e = t610;
    *(uint8_t*)0x7fff001fee7d = t611;
    *(uint8_t*)0x7fff001fee7c = t612;
    *(uint8_t*)0x7fff001fee7b = t613;
    *(uint8_t*)0x7fff001fee7a = t614;
    *(uint8_t*)0x7fff001fee79 = t615;
    *(uint64_t*)0x7fff001fee78 = v6460;

    // 0x181104a55: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t616;
    *(uint8_t*)0x7fff001feebe = t617;
    *(uint8_t*)0x7fff001feebd = t618;
    *(uint8_t*)0x7fff001feebc = t619;
    *(uint8_t*)0x7fff001feebb = t620;
    *(uint8_t*)0x7fff001feeba = t621;
    *(uint8_t*)0x7fff001feeb9 = t622;
    *(uint64_t*)0x7fff001feeb8 = v6577;

    // 0x181104a7f: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v6445;

    // 0x181104a8a: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t623;
    *(uint8_t*)0x7fff001feec6 = t624;
    *(uint8_t*)0x7fff001feec5 = t625;
    *(uint8_t*)0x7fff001feec4 = t626;
    *(uint8_t*)0x7fff001feec3 = t627;
    *(uint8_t*)0x7fff001feec2 = t628;
    *(uint8_t*)0x7fff001feec1 = t629;
    *(uint64_t*)0x7fff001feec0 = v6652;

    // 0x181104abd: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t630;
    *(uint8_t*)0x7fff001fef0e = t631;
    *(uint8_t*)0x7fff001fef0d = t632;
    *(uint8_t*)0x7fff001fef0c = t633;
    *(uint8_t*)0x7fff001fef0b = t634;
    *(uint8_t*)0x7fff001fef0a = t635;
    *(uint8_t*)0x7fff001fef09 = t636;
    *(uint64_t*)0x7fff001fef08 = v6704;

    // 0x181104b77: or r9d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t637;

    // 0x181104b97: mov eax, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t594;

    // 0x181104bec: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t638;
    *(uint8_t*)0x7fff001fef66 = t639;
    *(uint8_t*)0x7fff001fef65 = t640;
    *(uint8_t*)0x7fff001fef64 = t641;
    *(uint8_t*)0x7fff001fef63 = t642;
    *(uint8_t*)0x7fff001fef62 = t643;
    *(uint8_t*)0x7fff001fef61 = t644;
    *(uint64_t*)0x7fff001fef60 = v6753;

    // 0x181104bfa: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t645;
    *(uint8_t*)0x7fff001fefb6 = t646;
    *(uint8_t*)0x7fff001fefb5 = t647;
    *(uint8_t*)0x7fff001fefb4 = t648;
    *(uint8_t*)0x7fff001fefb3 = t649;
    *(uint8_t*)0x7fff001fefb2 = t650;
    *(uint8_t*)0x7fff001fefb1 = t651;
    *(uint64_t*)0x7fff001fefb0 = v6785;

    // 0x181104c10: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7083;

    // 0x181104c18: mov qword ptr [r12 + 0x188], r11
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v7091;

    // 0x181104cd3: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v7303;

    // 0x181104cec: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v7328;

    // 0x180d2de57: push rbp
    *(uint8_t*)0x7fff001fee37 = t652;
    *(uint8_t*)0x7fff001fee36 = t653;
    *(uint8_t*)0x7fff001fee35 = t654;
    *(uint8_t*)0x7fff001fee34 = t655;
    *(uint8_t*)0x7fff001fee33 = t656;
    *(uint8_t*)0x7fff001fee32 = t657;
    *(uint8_t*)0x7fff001fee31 = t658;
    *(uint64_t*)0x7fff001fee30 = v7555;

    // 0x180d2de66: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t659;
    *(uint8_t*)0x7fff001fed4e = t660;
    *(uint8_t*)0x7fff001fed4d = t661;
    *(uint8_t*)0x7fff001fed4c = t662;
    *(uint8_t*)0x7fff001fed4b = t663;
    *(uint8_t*)0x7fff001fed4a = t664;
    *(uint8_t*)0x7fff001fed49 = t665;
    *(uint64_t*)0x7fff001fed48 = v7582;

    // 0x180d2de72: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t666;
    *(uint8_t*)0x7fff001fed66 = t667;
    *(uint8_t*)0x7fff001fed65 = t668;
    *(uint8_t*)0x7fff001fed64 = t669;
    *(uint8_t*)0x7fff001fed63 = t670;
    *(uint8_t*)0x7fff001fed62 = t671;
    *(uint8_t*)0x7fff001fed61 = t672;
    *(uint64_t*)0x7fff001fed60 = v7595;

    // 0x180d2dea0: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xd3e9c54a0d816455;

    // 0x180d2deb6: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xd3e9c54a0d816456;

    // 0x180d2dec0: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v7652;

    // 0x180d2ded0: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xfaf94d6b9d3afbac;

    // 0x180d2deda: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7684;

    // 0x180d2dee8: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xfaf94d6b9d3afbab;

    // 0x180d2deee: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x9d;
    *(uint8_t*)0x7fff001fedd6 = 0x3b;
    *(uint8_t*)0x7fff001fedd5 = 0x3c;
    *(uint8_t*)0x7fff001fedd4 = 0xd3;
    *(uint8_t*)0x7fff001fedd3 = 0xcf;
    *(uint8_t*)0x7fff001fedd2 = 0x91;
    *(uint8_t*)0x7fff001fedd1 = 0xd3;
    *(uint64_t*)0x7fff001fedd0 = v7610;

    // 0x180d2defc: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v7731;

    // 0x180d2df27: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v7608;

    // 0x180d2df48: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v7035;

    // 0x180d2df51: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t673;
    *(uint8_t*)0x7fff001fed96 = t674;
    *(uint8_t*)0x7fff001fed95 = t675;
    *(uint8_t*)0x7fff001fed94 = t676;
    *(uint8_t*)0x7fff001fed93 = t677;
    *(uint8_t*)0x7fff001fed92 = t678;
    *(uint8_t*)0x7fff001fed91 = t679;
    *(uint64_t*)0x7fff001fed90 = v7837;

    // 0x180d2df60: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t680;
    *(uint8_t*)0x7fff001fed56 = t681;
    *(uint8_t*)0x7fff001fed55 = t682;
    *(uint8_t*)0x7fff001fed54 = t683;
    *(uint8_t*)0x7fff001fed53 = t684;
    *(uint8_t*)0x7fff001fed52 = t685;
    *(uint8_t*)0x7fff001fed51 = t686;
    *(uint64_t*)0x7fff001fed50 = v7850;

    // 0x180d2df6c: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v7868;

    // 0x180d2df78: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t687;
    *(uint8_t*)0x7fff001fedfe = t688;
    *(uint8_t*)0x7fff001fedfd = t689;
    *(uint8_t*)0x7fff001fedfc = t690;
    *(uint8_t*)0x7fff001fedfb = t691;
    *(uint8_t*)0x7fff001fedfa = t692;
    *(uint8_t*)0x7fff001fedf9 = t693;
    *(uint64_t*)0x7fff001fedf8 = v7881;

    // 0x180d2df84: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t694;
    *(uint8_t*)0x7fff001fed0e = t695;
    *(uint8_t*)0x7fff001fed0d = t696;
    *(uint8_t*)0x7fff001fed0c = t697;
    *(uint8_t*)0x7fff001fed0b = t698;
    *(uint8_t*)0x7fff001fed0a = t699;
    *(uint8_t*)0x7fff001fed09 = t700;
    *(uint64_t*)0x7fff001fed08 = v7894;

    // 0x180d2df93: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t701;
    *(uint8_t*)0x7fff001feda6 = t702;
    *(uint8_t*)0x7fff001feda5 = t703;
    *(uint8_t*)0x7fff001feda4 = t704;
    *(uint8_t*)0x7fff001feda3 = t705;
    *(uint8_t*)0x7fff001feda2 = t706;
    *(uint8_t*)0x7fff001feda1 = t707;
    *(uint64_t*)0x7fff001feda0 = v7907;

    // 0x180d2dfa2: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t708;
    *(uint8_t*)0x7fff001fed86 = t709;
    *(uint8_t*)0x7fff001fed85 = t710;
    *(uint8_t*)0x7fff001fed84 = t711;
    *(uint8_t*)0x7fff001fed83 = t712;
    *(uint8_t*)0x7fff001fed82 = t713;
    *(uint8_t*)0x7fff001fed81 = t714;
    *(uint64_t*)0x7fff001fed80 = v7920;

    // 0x180d2dfb1: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t715;
    *(uint8_t*)0x7fff001fed06 = t716;
    *(uint8_t*)0x7fff001fed05 = t717;
    *(uint8_t*)0x7fff001fed04 = t718;
    *(uint8_t*)0x7fff001fed03 = t719;
    *(uint8_t*)0x7fff001fed02 = t720;
    *(uint8_t*)0x7fff001fed01 = t721;
    *(uint64_t*)0x7fff001fed00 = v7933;

    // 0x180d2dfc0: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t722;
    *(uint8_t*)0x7fff001fed76 = t723;
    *(uint8_t*)0x7fff001fed75 = t724;
    *(uint8_t*)0x7fff001fed74 = t725;
    *(uint8_t*)0x7fff001fed73 = t726;
    *(uint8_t*)0x7fff001fed72 = t727;
    *(uint8_t*)0x7fff001fed71 = t728;
    *(uint64_t*)0x7fff001fed70 = v7946;

    // 0x180d2e014: cmp rsi, r8
    *(bytes<0>*)<sym> = t729;

    // 0x180d2e017: adc ecx, r13d
    *(bytes<0>*)<sym> = t730;

    // 0x180d2e046: cmp r8, 0x68
    *(bytes<0>*)<sym> = 0xe5df62590;

    // 0x180d2e0ca: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0xfe;
    *(uint8_t*)0x7fff001fed5e = 0xe9;
    *(uint8_t*)0x7fff001fed5d = 0xc1;
    *(uint8_t*)0x7fff001fed5c = 0xee;
    *(uint8_t*)0x7fff001fed5b = 0x5d;
    *(uint8_t*)0x7fff001fed5a = 0xf6;
    *(uint8_t*)0x7fff001fed59 = 0x25;
    *(uint64_t*)0x7fff001fed58 = v8049;

    // 0x180d2e0f3: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v8152;

    // 0x180d2e152: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5f18cc4cc8d5fc61;

    // 0x180d2e15f: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v8416;

    // 0x180d2e1c4: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8539;

    // 0x180d2e1e5: cmp rax, rcx
    *(bytes<0>*)<sym> = v8571;

    // 0x180d2e1e8: adc esi, r13d
    *(bytes<0>*)<sym> = t731;

    // 0x180d2e1f5: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t732;
    *(uint8_t*)0x7fff001fedb6 = t733;
    *(uint8_t*)0x7fff001fedb5 = t734;
    *(uint8_t*)0x7fff001fedb4 = t735;
    *(uint8_t*)0x7fff001fedb3 = t736;
    *(uint8_t*)0x7fff001fedb2 = t737;
    *(uint8_t*)0x7fff001fedb1 = t738;
    *(uint64_t*)0x7fff001fedb0 = v8609;

    // 0x180d2e218: and edx, ecx
    *(bytes<0>*)<sym> = t739;

    // 0x180d2e21a: lea eax, [rax + rdx*2]
    *(bytes<0>*)<sym> = t740;

    // 0x180d2e220: lea edx, [rdi + rcx]
    *(bytes<0>*)<sym> = t741;

    // 0x180d2e228: sub edx, eax
    *(bytes<0>*)<sym> = t742;

    // 0x180d2e235: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t743;
    *(uint8_t*)0x7fff001fedbe = t744;
    *(uint8_t*)0x7fff001fedbd = t745;
    *(uint8_t*)0x7fff001fedbc = t746;
    *(uint8_t*)0x7fff001fedbb = t747;
    *(uint8_t*)0x7fff001fedba = t748;
    *(uint8_t*)0x7fff001fedb9 = t749;
    *(uint64_t*)0x7fff001fedb8 = v8691;

    // 0x180d2e244: and edi, r8d
    *(bytes<0>*)<sym> = t750;

    // 0x180d2e247: and edx, r8d
    *(bytes<0>*)<sym> = t751;

    // 0x180d2e250: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v8648;

    // 0x180d2e25e: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t752;
    *(uint8_t*)0x7fff001fed6e = t753;
    *(uint8_t*)0x7fff001fed6d = t754;
    *(uint8_t*)0x7fff001fed6c = t755;
    *(uint8_t*)0x7fff001fed6b = t756;
    *(uint8_t*)0x7fff001fed6a = t757;
    *(uint8_t*)0x7fff001fed69 = t758;
    *(uint64_t*)0x7fff001fed68 = v8631;

    // 0x180d2e265: shr ecx, 0xa
    *(bytes<0>*)<sym> = t759;

    // 0x180d2e268: add r11d, ecx
    *(bytes<0>*)<sym> = t760;

    // 0x180d2e271: shr eax, 9
    *(bytes<0>*)<sym> = t761;

    // 0x180d2e277: cmp bx, di
    *(bytes<0>*)<sym> = t762;

    // 0x180d2e281: cmp dx, di
    *(bytes<0>*)<sym> = t763;

    // 0x180d2e288: add r11d, r15d
    *(bytes<0>*)<sym> = t764;

    // 0x180d2e28e: sub r11d, eax
    *(bytes<0>*)<sym> = t765;

    // 0x180d2e291: sub r11d, r12d
    *(bytes<0>*)<sym> = t766;

    // 0x180d2e297: shl r11d, 0xa
    *(bytes<0>*)<sym> = t767;

    // 0x180d2e29b: or r11d, edx
    *(bytes<0>*)<sym> = t768;

    // 0x180d2e29e: mov dword ptr [rbp - 8], r11d
    *(uint8_t*)0x7fff001fee2b = t769;
    *(uint8_t*)0x7fff001fee2a = t770;
    *(uint8_t*)0x7fff001fee29 = t771;
    *(uint32_t*)0x7fff001fee28 = v8877;

    // 0x180d2e2a2: and edi, r8d
    *(bytes<0>*)<sym> = t772;

    // 0x180d2e2a5: and r10d, r8d
    *(bytes<0>*)<sym> = t773;

    // 0x180d2e2b3: mov dword ptr [rbp - 0x58], edx
    *(uint32_t*)0x7fff001fedd8 = 0x219;

    // 0x180d2e2b6: mov edx, r9d
    *(bytes<0>*)<sym> = t774;

    // 0x180d2e2b9: shr edx, 0x14
    *(bytes<0>*)<sym> = t775;

    // 0x180d2e2bc: mov dword ptr [rbp - 0x10], edx
    *(uint8_t*)0x7fff001fee23 = t776;
    *(uint8_t*)0x7fff001fee22 = t777;
    *(uint8_t*)0x7fff001fee21 = t778;
    *(uint32_t*)0x7fff001fee20 = v8936;

    // 0x180d2e2bf: add ebx, edx
    *(bytes<0>*)<sym> = t779;

    // 0x180d2e2c4: shr r14d, 0x13
    *(bytes<0>*)<sym> = t780;

    // 0x180d2e2c8: mov dword ptr [rbp - 0x50], r14d
    *(uint8_t*)0x7fff001fede3 = t781;
    *(uint8_t*)0x7fff001fede2 = t782;
    *(uint8_t*)0x7fff001fede1 = t783;
    *(uint32_t*)0x7fff001fede0 = v8962;

    // 0x180d2e2cf: cmp si, di
    *(bytes<0>*)<sym> = t784;

    // 0x180d2e2d6: add ecx, r15d
    *(bytes<0>*)<sym> = t785;

    // 0x180d2e2db: test ecx, 0x3ff
    *(bytes<0>*)<sym> = t786;

    // 0x180d2e2e5: mov edx, esi
    *(bytes<0>*)<sym> = t787;

    // 0x180d2e2e7: and edx, r15d
    *(bytes<0>*)<sym> = t788;

    // 0x180d2e2ea: or edx, r13d
    *(bytes<0>*)<sym> = t789;

    // 0x180d2e2f0: cmp r10w, di
    *(bytes<0>*)<sym> = t790;

    // 0x180d2e2f8: add eax, r12d
    *(bytes<0>*)<sym> = t791;

    // 0x180d2e2fb: neg eax
    *(bytes<0>*)<sym> = t792;

    // 0x180d2e2ff: test eax, 0x3ff
    *(bytes<0>*)<sym> = t793;

    // 0x180d2e307: mov eax, ecx
    *(bytes<0>*)<sym> = t794;

    // 0x180d2e309: and eax, r12d
    *(bytes<0>*)<sym> = t795;

    // 0x180d2e30c: or eax, r9d
    *(bytes<0>*)<sym> = t796;

    // 0x180d2e30f: add ebx, edx
    *(bytes<0>*)<sym> = t797;

    // 0x180d2e313: and edi, r8d
    *(bytes<0>*)<sym> = t798;

    // 0x180d2e316: sub ebx, r14d
    *(bytes<0>*)<sym> = t799;

    // 0x180d2e319: sub ebx, eax
    *(bytes<0>*)<sym> = t800;

    // 0x180d2e31b: and r8d, ebx
    *(bytes<0>*)<sym> = t801;

    // 0x180d2e31e: shl ebx, 0x14
    *(bytes<0>*)<sym> = t802;

    // 0x180d2e325: and r10d, 0xfffff
    *(bytes<0>*)<sym> = t803;

    // 0x180d2e32c: or r10d, ebx
    *(bytes<0>*)<sym> = t804;

    // 0x180d2e32f: mov dword ptr [rbp - 8], r10d
    *(uint8_t*)0x7fff001fee2b = t805;
    *(uint8_t*)0x7fff001fee2a = t806;
    *(uint8_t*)0x7fff001fee29 = t807;
    *(uint32_t*)0x7fff001fee28 = v9171;

    // 0x180d2e342: shr ebx, 0x1e
    *(bytes<0>*)<sym> = t808;

    // 0x180d2e345: shr r11d, 0x1d
    *(bytes<0>*)<sym> = t809;

    // 0x180d2e349: cmp word ptr [rbp - 0x58], di
    *(bytes<0>*)<sym> = t810;

    // 0x180d2e357: add edx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t811;

    // 0x180d2e35a: test edx, 0x3ff
    *(bytes<0>*)<sym> = t812;

    // 0x180d2e369: cmp r8w, di
    *(bytes<0>*)<sym> = t813;

    // 0x180d2e377: add eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t814;

    // 0x180d2e37a: neg eax
    *(bytes<0>*)<sym> = t815;

    // 0x180d2e37c: test eax, 0x3ff
    *(bytes<0>*)<sym> = t816;

    // 0x180d2e394: movzx eax, bl
    *(bytes<0>*)<sym> = t817;
    *(bytes<0>*)<sym> = t818;

    // 0x180d2e397: shl eax, 0x1e
    *(bytes<0>*)<sym> = t819;

    // 0x180d2e39d: and ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t820;

    // 0x180d2e3a3: or ecx, eax
    *(bytes<0>*)<sym> = t821;

    // 0x180d2e3a5: mov dword ptr [rbp - 8], ecx
    *(uint8_t*)0x7fff001fee2b = t822;
    *(uint8_t*)0x7fff001fee2a = t823;
    *(uint8_t*)0x7fff001fee29 = t824;
    *(uint32_t*)0x7fff001fee28 = v9388;

    // 0x180d2e46a: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t825;
    *(uint8_t*)0x7fff001fedde = t826;
    *(uint8_t*)0x7fff001feddd = t827;
    *(uint8_t*)0x7fff001feddc = t828;
    *(uint8_t*)0x7fff001feddb = t829;
    *(uint8_t*)0x7fff001fedda = t830;
    *(uint8_t*)0x7fff001fedd9 = t831;
    *(uint64_t*)0x7fff001fedd8 = v9453;

    // 0x180d2e4de: cmp r9, rcx
    *(bytes<0>*)<sym> = t832;

    // 0x180d2e4e9: and ecx, eax
    *(bytes<0>*)<sym> = t833;

    // 0x180d2e4ef: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t834;
    *(uint8_t*)0x7fff001fee26 = t835;
    *(uint8_t*)0x7fff001fee25 = t836;
    *(uint8_t*)0x7fff001fee24 = t837;
    *(uint8_t*)0x7fff001fee23 = t838;
    *(uint8_t*)0x7fff001fee22 = t839;
    *(uint8_t*)0x7fff001fee21 = t840;
    *(uint64_t*)0x7fff001fee20 = v9748;

    // 0x180d2e53b: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t841;
    *(uint8_t*)0x7fff001fed36 = t842;
    *(uint8_t*)0x7fff001fed35 = t843;
    *(uint8_t*)0x7fff001fed34 = t844;
    *(uint8_t*)0x7fff001fed33 = t845;
    *(uint8_t*)0x7fff001fed32 = t846;
    *(uint8_t*)0x7fff001fed31 = t847;
    *(uint64_t*)0x7fff001fed30 = v9847;

    // 0x180d2e64e: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t848;
    *(uint8_t*)0x7fff001fede6 = t849;
    *(uint8_t*)0x7fff001fede5 = t850;
    *(uint8_t*)0x7fff001fede4 = t851;
    *(uint8_t*)0x7fff001fede3 = t852;
    *(uint8_t*)0x7fff001fede2 = t853;
    *(uint8_t*)0x7fff001fede1 = t854;
    *(uint64_t*)0x7fff001fede0 = v10145;

    // 0x180d2e657: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v10160;

    // 0x180d2e670: cmp r14, r10
    *(bytes<0>*)<sym> = 0x1f130256374fb82e;

    // 0x180d2e677: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v10206;

    // 0x180d2e67f: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v10219;

    // 0x180d2e690: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v10246;

    // 0x180d2e7af: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v10571;

    // 0x180d2e7d9: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t855;
    *(uint8_t*)0x7fff001fed1e = t856;
    *(uint8_t*)0x7fff001fed1d = t857;
    *(uint8_t*)0x7fff001fed1c = t858;
    *(uint8_t*)0x7fff001fed1b = t859;
    *(uint8_t*)0x7fff001fed1a = t860;
    *(uint8_t*)0x7fff001fed19 = t861;
    *(uint64_t*)0x7fff001fed18 = v10614;

    // 0x180d2e826: mov dword ptr [rdi + rcx], r8d
    *(uint8_t*)0x7fff001fed7b = t822;
    *(uint8_t*)0x7fff001fed7a = t823;
    *(uint8_t*)0x7fff001fed79 = t824;
    *(uint32_t*)0x7fff001fed78 = v9388;

    // 0x180d2e840: cmp r11, rcx
    *(bytes<0>*)<sym> = t862;

    // 0x180d2e873: mov qword ptr [r13 + rcx], r12
    *(uint8_t*)0x7fff001fed7f = t863;
    *(uint8_t*)0x7fff001fed7e = t864;
    *(uint8_t*)0x7fff001fed7d = t865;
    *(uint8_t*)0x7fff001fed7c = t866;
    *(uint8_t*)0x7fff001fed7b = t867;
    *(uint8_t*)0x7fff001fed7a = t868;
    *(uint8_t*)0x7fff001fed79 = t869;
    *(uint64_t*)0x7fff001fed78 = v10604;

    // 0x180d2e878: and eax, ebx
    *(bytes<0>*)<sym> = t870;

    // 0x180d2e87a: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t871;
    *(uint8_t*)0x7fff001fedf6 = t872;
    *(uint8_t*)0x7fff001fedf5 = t873;
    *(uint8_t*)0x7fff001fedf4 = t874;
    *(uint8_t*)0x7fff001fedf3 = t875;
    *(uint8_t*)0x7fff001fedf2 = t876;
    *(uint8_t*)0x7fff001fedf1 = t877;
    *(uint64_t*)0x7fff001fedf0 = v10802;

    // 0x180d2e888: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t878;
    *(uint8_t*)0x7fff001feda6 = t879;
    *(uint8_t*)0x7fff001feda5 = t880;
    *(uint8_t*)0x7fff001feda4 = t881;
    *(uint8_t*)0x7fff001feda3 = t882;
    *(uint8_t*)0x7fff001feda2 = t883;
    *(uint8_t*)0x7fff001feda1 = t884;
    *(uint64_t*)0x7fff001feda0 = v10831;

    // 0x180d2e89e: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v10857;

    // 0x180d2e97b: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11108;

    // 0x180d2e9c6: mov qword ptr [rdi + rcx], r14
    *(uint8_t*)0x7fff001fed7f = t885;
    *(uint8_t*)0x7fff001fed7e = t886;
    *(uint8_t*)0x7fff001fed7d = t887;
    *(uint8_t*)0x7fff001fed7c = t888;
    *(uint8_t*)0x7fff001fed7b = t889;
    *(uint8_t*)0x7fff001fed7a = t890;
    *(uint8_t*)0x7fff001fed79 = t891;
    *(uint64_t*)0x7fff001fed78 = v10606;

    // 0x180d2e9e4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x81cf137cc94c08a8;

    // 0x180d2e9f8: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11247;

    // 0x180d2ea2b: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0xda;
    *(uint8_t*)0x7fff001fedb6 = 0x71;
    *(uint8_t*)0x7fff001fedb5 = 0x7a;
    *(uint8_t*)0x7fff001fedb4 = 0x11;
    *(uint8_t*)0x7fff001fedb3 = 0x4a;
    *(uint8_t*)0x7fff001fedb2 = 0x8a;
    *(uint8_t*)0x7fff001fedb1 = 0x6a;
    *(uint64_t*)0x7fff001fedb0 = v11318;

    // 0x180d2ea7b: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11417;

    // 0x180d2eab4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11482;

    // 0x180d2eb37: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11631;

    // 0x180d2eb50: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t892;
    *(uint8_t*)0x7fff001fedae = t893;
    *(uint8_t*)0x7fff001fedad = t894;
    *(uint8_t*)0x7fff001fedac = t895;
    *(uint8_t*)0x7fff001fedab = t896;
    *(uint8_t*)0x7fff001fedaa = t897;
    *(uint8_t*)0x7fff001feda9 = t898;
    *(uint64_t*)0x7fff001feda8 = v11656;

    // 0x180d2eb6a: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x2b;
    *(uint8_t*)0x7fff001fedc6 = 0x46;
    *(uint8_t*)0x7fff001fedc5 = 0x4b;
    *(uint8_t*)0x7fff001fedc4 = 0x5f;
    *(uint8_t*)0x7fff001fedc3 = 0x86;
    *(uint8_t*)0x7fff001fedc2 = 0x25;
    *(uint8_t*)0x7fff001fedc1 = 0x4f;
    *(uint64_t*)0x7fff001fedc0 = v11693;

    // 0x180d2eb98: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11537;

    // 0x180d2ebb0: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t899;
    *(uint8_t*)0x7fff001fed9e = t900;
    *(uint8_t*)0x7fff001fed9d = t901;
    *(uint8_t*)0x7fff001fed9c = t902;
    *(uint8_t*)0x7fff001fed9b = t903;
    *(uint8_t*)0x7fff001fed9a = t904;
    *(uint8_t*)0x7fff001fed99 = t905;
    *(uint64_t*)0x7fff001fed98 = v11807;

    // 0x180d2ec03: mov qword ptr [rcx], r15
    *(uint8_t*)0x7fff001fee47 = t899;
    *(uint8_t*)0x7fff001fee46 = t900;
    *(uint8_t*)0x7fff001fee45 = t901;
    *(uint8_t*)0x7fff001fee44 = t902;
    *(uint8_t*)0x7fff001fee43 = t903;
    *(uint8_t*)0x7fff001fee42 = t904;
    *(uint8_t*)0x7fff001fee41 = t905;
    *(uint64_t*)0x7fff001fee40 = v11807;

    // 0x180d2ec06: mov qword ptr [rcx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t906;
    *(uint8_t*)0x7fff001fee7e = t907;
    *(uint8_t*)0x7fff001fee7d = t908;
    *(uint8_t*)0x7fff001fee7c = t909;
    *(uint8_t*)0x7fff001fee7b = t910;
    *(uint8_t*)0x7fff001fee7a = t911;
    *(uint8_t*)0x7fff001fee79 = t912;
    *(uint64_t*)0x7fff001fee78 = v11887;

    // 0x180d2ec1d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xb0;
    *(uint8_t*)0x7fff001fee06 = 0x42;
    *(uint8_t*)0x7fff001fee05 = 0xe7;
    *(uint8_t*)0x7fff001fee04 = 0x79;
    *(uint8_t*)0x7fff001fee03 = 0xa9;
    *(uint8_t*)0x7fff001fee02 = 0xfe;
    *(uint8_t*)0x7fff001fee01 = 0x16;
    *(uint64_t*)0x7fff001fee00 = v11923;

    // 0x180d2ec48: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x4c;
    *(uint8_t*)0x7fff001fed96 = 0x3e;
    *(uint8_t*)0x7fff001fed95 = 0xdb;
    *(uint8_t*)0x7fff001fed94 = 0xc6;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x91;
    *(uint8_t*)0x7fff001fed91 = 0x5b;
    *(uint64_t*)0x7fff001fed90 = v11963;

    // 0x180d2ec5c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x31;
    *(uint8_t*)0x7fff001fed8e = 0xe8;
    *(uint8_t*)0x7fff001fed8d = 0x93;
    *(uint8_t*)0x7fff001fed8c = 0x28;
    *(uint8_t*)0x7fff001fed8b = 0xb3;
    *(uint8_t*)0x7fff001fed8a = 0x86;
    *(uint8_t*)0x7fff001fed89 = 0x4f;
    *(uint64_t*)0x7fff001fed88 = v11983;

    // 0x180d2ec7d: imul esi, r11d
    *(bytes<0>*)<sym> = t913;

    // 0x180d2ec81: add eax, esi
    *(bytes<0>*)<sym> = t914;

    // 0x180d2ec83: add eax, 0xb4a1165d
    *(bytes<0>*)<sym> = t915;

    // 0x180d2ec9d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t916;
    *(uint8_t*)0x7fff001fedfe = t917;
    *(uint8_t*)0x7fff001fedfd = t918;
    *(uint8_t*)0x7fff001fedfc = t919;
    *(uint8_t*)0x7fff001fedfb = t920;
    *(uint8_t*)0x7fff001fedfa = t921;
    *(uint8_t*)0x7fff001fedf9 = t922;
    *(uint64_t*)0x7fff001fedf8 = v12058;

    // 0x180d2ee2b: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0xa3;
    *(uint8_t*)0x7fff001fedfe = 0x3e;
    *(uint8_t*)0x7fff001fedfd = 0xf2;
    *(uint8_t*)0x7fff001fedfc = 0x4f;
    *(uint8_t*)0x7fff001fedfb = 0x93;
    *(uint8_t*)0x7fff001fedfa = 0xe6;
    *(uint8_t*)0x7fff001fedf9 = 0xa6;
    *(uint64_t*)0x7fff001fedf8 = v12505;

    // 0x180d2ee58: mov qword ptr [rdx + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t923;
    *(uint8_t*)0x7fff001feebe = t924;
    *(uint8_t*)0x7fff001feebd = t925;
    *(uint8_t*)0x7fff001feebc = t926;
    *(uint8_t*)0x7fff001feebb = t927;
    *(uint8_t*)0x7fff001feeba = t928;
    *(uint8_t*)0x7fff001feeb9 = t929;
    *(uint64_t*)0x7fff001feeb8 = v12590;

    // 0x180d2eec7: mov qword ptr [rbx + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = t930;
    *(uint8_t*)0x7fff001feec6 = t931;
    *(uint8_t*)0x7fff001feec5 = t932;
    *(uint8_t*)0x7fff001feec4 = t933;
    *(uint8_t*)0x7fff001feec3 = t934;
    *(uint8_t*)0x7fff001feec2 = t935;
    *(uint8_t*)0x7fff001feec1 = t936;
    *(uint64_t*)0x7fff001feec0 = v12729;

    // 0x180d2ef32: mov qword ptr [rbx + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t937;
    *(uint8_t*)0x7fff001fef66 = t938;
    *(uint8_t*)0x7fff001fef65 = t939;
    *(uint8_t*)0x7fff001fef64 = t940;
    *(uint8_t*)0x7fff001fef63 = t941;
    *(uint8_t*)0x7fff001fef62 = t942;
    *(uint8_t*)0x7fff001fef61 = t943;
    *(uint64_t*)0x7fff001fef60 = v12872;

    // 0x180d2ef68: mov qword ptr [rdx + 0x138], r8
    *(uint8_t*)0x7fff001fef7f = t944;
    *(uint8_t*)0x7fff001fef7e = t945;
    *(uint8_t*)0x7fff001fef7d = t946;
    *(uint8_t*)0x7fff001fef7c = t947;
    *(uint8_t*)0x7fff001fef7b = t948;
    *(uint8_t*)0x7fff001fef7a = t949;
    *(uint8_t*)0x7fff001fef79 = t950;
    *(uint64_t*)0x7fff001fef78 = v12942;

    // 0x180d2eff0: mov qword ptr [r14 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t951;
    *(uint8_t*)0x7fff001fefb6 = t952;
    *(uint8_t*)0x7fff001fefb5 = t953;
    *(uint8_t*)0x7fff001fefb4 = t954;
    *(uint8_t*)0x7fff001fefb3 = t955;
    *(uint8_t*)0x7fff001fefb2 = t956;
    *(uint8_t*)0x7fff001fefb1 = t957;
    *(uint64_t*)0x7fff001fefb0 = v13147;

    // 0x180d2f124: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t958;
    *(uint8_t*)0x7fff001fefde = t959;
    *(uint8_t*)0x7fff001fefdd = t960;
    *(uint8_t*)0x7fff001fefdc = t961;
    *(uint8_t*)0x7fff001fefdb = t962;
    *(uint8_t*)0x7fff001fefda = t963;
    *(uint8_t*)0x7fff001fefd9 = t964;
    *(uint64_t*)0x7fff001fefd8 = v13502;

    // 0x180d2f14b: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t965;
    *(uint8_t*)0x7fff001fefe6 = t966;
    *(uint8_t*)0x7fff001fefe5 = t967;
    *(uint8_t*)0x7fff001fefe4 = t968;
    *(uint8_t*)0x7fff001fefe3 = t969;
    *(uint8_t*)0x7fff001fefe2 = t970;
    *(uint8_t*)0x7fff001fefe1 = t971;
    *(uint64_t*)0x7fff001fefe0 = v13549;

    // 0x1803907fa: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x7;
    *(uint64_t*)0x7fff001fee38 = 0x1803907ff;

    // 0x180390807: call qword ptr [rax + 0xf8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x8;
    *(uint64_t*)0x7fff001feff8 = 0x18039080d;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t978;
    *(uint8_t*)0x0 = t978;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t979;
    *(uint8_t*)0x0 = t979;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t980;
    *(uint8_t*)0x0 = t980;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t981;
    *(uint8_t*)0x0 = t981;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t982;
    *(uint8_t*)0x0 = t982;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t983;
    *(uint8_t*)0x0 = t983;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t984;
    *(uint8_t*)0x0 = t984;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t985;
    *(uint8_t*)0x0 = t985;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t986;
    *(uint8_t*)0x0 = t986;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t987;
    *(uint8_t*)0x0 = t987;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t988;
    *(uint8_t*)0x0 = t988;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t989;
    *(uint8_t*)0x0 = t989;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t990;
    *(uint8_t*)0x0 = t990;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t992;
    *(uint8_t*)0x0 = t992;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t993;
    *(uint8_t*)0x0 = t993;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t994;
    *(uint8_t*)0x0 = t994;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t995;
    *(uint8_t*)0x0 = t995;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t996;
    *(uint8_t*)0x0 = t996;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t997;
    *(uint8_t*)0x0 = t997;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t998;
    *(uint8_t*)0x0 = t998;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t999;
    *(uint8_t*)0x0 = t999;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1000;
    *(uint8_t*)0x0 = t1000;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1001;
    *(uint8_t*)0x0 = t1001;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1002;
    *(uint8_t*)0x0 = t1002;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1003;
    *(uint8_t*)0x0 = t1003;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1004;
    *(uint8_t*)0x0 = t1004;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1005;
    *(uint8_t*)0x0 = t1005;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1006;
    *(uint8_t*)0x0 = t1006;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1007;
    *(uint8_t*)0x0 = t1007;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1008;
    *(uint8_t*)0x0 = t1008;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1009;
    *(uint8_t*)0x0 = t1009;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1010;
    *(uint8_t*)0x0 = t1010;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1011;
    *(uint8_t*)0x0 = t1011;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1012;
    *(uint8_t*)0x0 = t1012;
```
