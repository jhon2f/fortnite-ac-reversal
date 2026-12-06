# Devirtualized pseudocode — chain bdll_1803d8f82

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d8f82` |
| seed | `0xd0cf12b8710e300` |
| insns_emulated | `4000` |
| expected_insns | `2604` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa8851602342779e7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2419 |
| raw mem_writes | 4811 |
| stmts after lifting | 4722 |
| constant-only writes before fold | 2766 |
| constant-only writes after fold  | 2766 |
| byte-stores coalesced | 219 |
| stmts killed by DCE | 2059 |
| CSE duplicate RHS avoided | 90 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.85 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7c7a23010986480e
   rdx = 0x23e0
   r12 = 0x600000000400
   r13 = 0x23e0
   rsp = 0x7fff001feef8
   rip = 0xa8851602342779e9
```

## CSE common sub-expressions

```
    t1 = -(v3503)
    t2 = (v3505 - v3485)
    t3 = (v3532 + v3524)
    t4 = (v3329 + v3542)
    t5 = zext<?>(v4944)
    t6 = zext<?>(v4949)
    t7 = zext<?>(v4958)
    t8 = zext<?>(v4961)
    t9 = zext<?>(v4972)
   t10 = zext<?>(v4980)
   t11 = (v4990 >> 0x15)
   t12 = (v4999 >> 0x15)
   t13 = concat(0x0, (((~(v5017) & ~(v5021)) == 1) ? 0x1 : 0x0))
   t14 = concat(0x0, ((v5037 == 0) ? 0x1 : 0x0))
   t15 = zext<?>(v5041)
   t16 = zext<?>(v5052)
   t17 = zext<?>(v5061)
   t18 = (v5062 << 0x15)
   t19 = (v4981 | v5072)
   t20 = zext<?>(v5086)
   t21 = (v4942 >> 0x2a)
   t22 = (v4947 >> 0x2a)
   t23 = zext<?>(v5108)
   t24 = zext<?>(v5117)
   t25 = zext<?>(v5126)
   t26 = concat(0x0, (((~(v5143) & ~(v5147)) == 1) ? 0x1 : 0x0))
   t27 = concat(0x0, ((v5163 == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v5167)
   t29 = zext<?>(v5170)
   t30 = zext<?>(v5178)
   t31 = concat(0x0, ((v5205 == 0) ? 0x1 : 0x0))
   t32 = concat(0x0, ((v5205 == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v5211)
   t34 = zext<?>(v5214)
   t35 = zext<?>(v5222)
   t36 = zext<?>(v5230)
   t37 = zext<?>(v5239)
   t38 = zext<?>(v5242)
   t39 = zext<?>(v5251)
   t40 = (v5252 << 0x2a)
   t41 = (v5079 & v5269)
   t42 = (v5271 | v5262)
   t43 = (v5285 >> 0x3f)
   t44 = (v5294 >> 0x3f)
   t45 = zext<?>(v5303)
   t46 = concat(0x0, (((v5205 == 1) ? 0x1 : 0x0) & ((v5037 == 0) ? 0x1 : 0x0)))
   t47 = concat(0x0, (((v5205 == 0) ? 0x1 : 0x0) | (((v5205 == 1) ? 0x1 : 0x0) & ((v5037 == 0) ? 0x1 : 0x0))))
   t48 = zext<?>(v5325)
   t49 = zext<?>(v5336)
   t50 = zext<?>(v5344)
   t51 = concat(0x1fff, ((v5357 == 0) ? 0x1 : 0x0))
   t52 = concat(0x0, ((v5357 == 1) ? 0x1 : 0x0))
   t53 = concat(0x0, (((v5357 == 1) ? 0x1 : 0x0) & (((v5205 == 0) ? 0x1 : 0x0) | (((v5205 == 1) ? 0x1 : 0x0) & ((v5037 == 0) ? 0x1 : 0x0)))))
   t54 = concat(0x0, ((((v5357 == 1) ? 0x1 : 0x0) & (((v5205 == 0) ? 0x1 : 0x0) | (((v5205 == 1) ? 0x1 : 0x0) & ((v5037 == 0) ? 0x1 : 0x0)))) | ((v5357 == 0) ? 0x1 : 0x0)))
   t55 = concat(0x0, (((((v5357 == 1) ? 0x1 : 0x0) & (((v5205 == 0) ? 0x1 : 0x0) | (((v5205 == 1) ? 0x1 : 0x0) & ((v5037 == 0) ? 0x1 : 0x0)))) | ((v5357 == 0) ? 0x1 : 0x0)) ^ extract<7:0>(v5303)))
   t56 = concat(extract<63:8>(v5337), (((~(v5386) & ~(v5390)) == 1) ? 0x1 : 0x0))
   t57 = concat(0x0, (((v5163 == 1) ? 0x1 : 0x0) & (((~(v5017) & ~(v5021)) == 1) ? 0x1 : 0x0)))
   t58 = concat(0x0, ((((~(v5143) & ~(v5147)) == 1) ? 0x1 : 0x0) | (((v5163 == 1) ? 0x1 : 0x0) & (((~(v5017) & ~(v5021)) == 1) ? 0x1 : 0x0))))
   t59 = zext<?>(v5408)
   t60 = concat(0x1fff, ((v5422 == 1) ? 0x1 : 0x0))
   t61 = concat(0x1fff, (((v5422 == 1) ? 0x1 : 0x0) & ((((~(v5143) & ~(v5147)) == 1) ? 0x1 : 0x0) | (((v5163 == 1) ? 0x1 : 0x0) & (((~(v5017) & ~(v5021)) == 1) ? 0x1 : 0x0)))))
   t62 = concat(0x1fff, ((((v5422 == 1) ? 0x1 : 0x0) & ((((~(v5143) & ~(v5147)) == 1) ? 0x1 : 0x0) | (((v5163 == 1) ? 0x1 : 0x0) & (((~(v5017) & ~(v5021)) == 1) ? 0x1 : 0x0)))) | (((~(v5386) & ~(v5390)) == 1) ? 0x1 : 0x0)))
   t63 = concat(0x1fff, (((((v5422 == 1) ? 0x1 : 0x0) & ((((~(v5143) & ~(v5147)) == 1) ? 0x1 : 0x0) | (((v5163 == 1) ? 0x1 : 0x0) & (((~(v5017) & ~(v5021)) == 1) ? 0x1 : 0x0)))) | (((~(v5386) & ~(v5390)) == 1) ? 0x1 : 0x0)) ^ (((((v5357 == 1) ? 0x1 : 0x0) & (((v5205 == 0) ? 0x1 : 0x0) | (((v5205 == 1) ? 0x1 : 0x0) & ((v5037 == 0) ? 0x1 : 0x0)))) | ((v5357 == 0) ? 0x1 : 0x0)) ^ extract<7:0>(v5303))))
   t64 = zext<?>(v5448)
   t65 = (v5449 << 0x3f)
   t66 = ((extract<0:0>((v5458 >> 0x3f)) == 0) ? v5458 : (v5458 & (v5458 - 0x8000000000000000)))
   t67 = (v5461 | v5451)
   t68 = (v5472 ^ v5470)
   t69 = (v5476 * v5470)
   t70 = (v5487 >> 0x3c)
   t71 = (v5496 >> 0x20)
   t72 = (v5498 >> (zext<64>(extract<7:0>(v5489)) & 0x3f))
   t73 = (v5505 ^ v5483)
   t74 = (v5512 * v5470)
   t75 = (v5525 ^ v5523)
   t76 = (v5529 * v5523)
   t77 = (v5540 >> 0x3c)
   t78 = (v5549 >> 0x20)
   t79 = (v5551 >> (zext<64>(extract<7:0>(v5542)) & 0x3f))
   t80 = (v5558 ^ v5536)
   t81 = (v5565 * v5523)
   t82 = (v5519 ^ v5572)
   t83 = (v5585 ^ v5576)
   t84 = (v5596 ^ v5594)
   t85 = (v5609 * v5594)
   t86 = (v5620 >> 0x3c)
   t87 = (v5629 >> 0x20)
   t88 = (v5631 >> (zext<64>(extract<7:0>(v5622)) & 0x3f))
   t89 = (v5638 ^ v5616)
   t90 = (v5645 * v5594)
   t91 = (v5652 ^ v5583)
   t92 = (v5674 ^ v5656)
   t93 = (v5676 | v5587)
   t94 = concat(0x0, ((v5695 == 1) ? 0x1 : 0x0))
   t95 = (v5701 ^ v5699)
   t96 = (v5703 * v5699)
   t97 = (v5714 >> 0x3c)
   t98 = (v5723 >> 0x20)
   t99 = (v5725 >> (zext<64>(extract<7:0>(v5716)) & 0x3f))
  t100 = (v5732 ^ v5710)
  t101 = (v5739 * v5699)
  t102 = (v5746 ^ v5583)
  t103 = concat(0x0, ((v5765 == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v5803)
  t105 = (v4934 * v5811)
  t106 = (v5855 + v5859)
  t107 = (v9051 ^ v9047)
  t108 = (v9053 * v9047)
  t109 = (v9064 >> 0x3c)
  t110 = (v9073 >> 0x20)
  t111 = (v9075 >> (zext<64>(extract<7:0>(v9066)) & 0x3f))
  t112 = (v9099 ^ v9101)
  t113 = (v9103 * v9101)
  t114 = (v9114 >> 0x3c)
  t115 = (v9123 >> 0x20)
  t116 = (v9125 >> (zext<64>(extract<7:0>(v9116)) & 0x3f))
  t117 = (v9082 ^ v9060)
  t118 = (v9139 * v9047)
  t119 = (v9132 ^ v9110)
  t120 = (v9150 * v9101)
  t121 = (v9146 ^ v9157)
  t122 = (v9168 ^ v9161)
  t123 = (v9179 ^ v9177)
  t124 = (v9181 * v9177)
  t125 = (v9192 >> 0x3c)
  t126 = (v9201 >> 0x20)
  t127 = (v9203 >> (zext<64>(extract<7:0>(v9194)) & 0x3f))
  t128 = (v9210 ^ v9188)
  t129 = (v9217 * v9177)
  t130 = (v9224 ^ v9157)
  t131 = (v9235 ^ v9228)
  t132 = (v9237 | v9170)
  t133 = concat(0x0, ((v9291 == 1) ? 0x1 : 0x0))
  t134 = (v9297 ^ v9295)
  t135 = (v9299 * v9295)
  t136 = (v9310 >> 0x3c)
  t137 = (v9319 >> 0x20)
  t138 = (v9321 >> (zext<64>(extract<7:0>(v9312)) & 0x3f))
  t139 = (v9328 ^ v9306)
  t140 = (v9365 * v9295)
  t141 = (v9372 ^ v9157)
  t142 = concat(0x0, ((v9400 == 1) ? 0x1 : 0x0))
  t143 = (v9430 ^ v9428)
  t144 = (v9432 * v9428)
  t145 = (v9443 >> 0x3c)
  t146 = (v9452 >> 0x20)
  t147 = (v9454 >> (zext<64>(extract<7:0>(v9445)) & 0x3f))
  t148 = (v9461 ^ v9439)
  t149 = (v9468 * v9428)
  t150 = (v9475 ^ v9157)
  t151 = (v9515 + v9507)
  t152 = (v9531 ^ v9529)
  t153 = (v9533 * v9529)
  t154 = (v9544 >> 0x3c)
  t155 = (v9553 >> 0x20)
  t156 = (v9555 >> (zext<64>(extract<7:0>(v9546)) & 0x3f))
  t157 = (v9562 ^ v9540)
  t158 = (v9577 * v9529)
  t159 = (v9584 ^ v5583)
  t160 = (v9616 + v9608)
  t161 = -(v10236)
  t162 = concat(extract<63:8>(v10236), 0x86)
  t163 = concat(extract<63:8>(v10236), 0x87)
  t164 = (v10307 - v10303)
  t165 = (v10342 + v10352)
  t166 = (v10352 - v10250)
  t167 = (v10410 - v10408)
  t168 = (v10408 + v10427)
  t169 = (v10442 - v10427)
  t170 = (v10466 + v10458)
  t171 = (v10510 + v10512)
  t172 = (v10514 + v10303)
  t173 = (v10540 + v10538)
  t174 = (v10592 + v9479)
  t175 = (v10801 - v10799)
  t176 = -(v10831)
  t177 = -(v10908)
  t178 = (v10993 + v10985)
  t179 = (v11260 + v10868)
  t180 = (v11288 - v11280)
  t181 = (v11298 + v11290)
  t182 = (v11323 + v11280)
  t183 = (v11486 >> 0x2e)
  t184 = zext<?>(v11504)
  t185 = zext<?>(v11507)
  t186 = (v11541 * v11443)
  t187 = (v11574 >> 0x2e)
  t188 = (v11603 >> 0x17)
  t189 = zext<?>(v11614)
  t190 = zext<?>(v11617)
  t191 = zext<?>(v11625)
  t192 = zext<?>(v11628)
  t193 = zext<?>(v11636)
  t194 = zext<?>(v11641)
  t195 = zext<?>(v11666)
  t196 = zext<?>(v11679)
  t197 = zext<?>(v11736)
  t198 = zext<?>(v11754)
  t199 = zext<?>(v11766)
  t200 = concat(0x0, (((~(v11783) & ~(v11787)) == 1) ? 0x1 : 0x0))
  t201 = (v11570 >> 0x17)
  t202 = zext<?>(v11811)
  t203 = concat(0x0, ((v11832 == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v11836)
  t205 = zext<?>(v11844)
  t206 = concat(0x0, (((~(v11869) & ~(v11873)) == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v11885)
  t208 = zext<?>(v11898)
  t209 = zext<?>(v11906)
  t210 = zext<?>(v11926)
  t211 = concat(0x0, (((~(v11943) & ~(v11947)) == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v11951)
  t213 = concat(0x0, (((~(v11968) & ~(v11972)) == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v11976)
  t215 = zext<?>(v11985)
  t216 = concat(0x0, ((v12006 == 1) ? 0x1 : 0x0))
  t217 = zext<?>(v12010)
  t218 = zext<?>(v12018)
  t219 = zext<?>(v12052)
  t220 = zext<?>(v12061)
  t221 = (v11456 >> 0x3f)
  t222 = (v11886 << 0x17)
  t223 = (v11767 | v12091)
  t224 = zext<?>(v12105)
  t225 = (v12106 << 0x2e)
  t226 = (v12098 & v12123)
  t227 = (v12125 | v12116)
  t228 = zext<?>(v12139)
  t229 = zext<?>(v12147)
  t230 = (v12155 >> 0x3f)
  t231 = concat(0x0, extract<7:0>(v12147))
  t232 = (v12182 ^ v12180)
  t233 = (v12184 * v12180)
  t234 = (v12195 >> 0x3c)
  t235 = (v12204 >> 0x20)
  t236 = (v12206 >> (zext<64>(extract<7:0>(v12197)) & 0x3f))
  t237 = concat(0x0, (extract<7:0>(v12147) & extract<7:0>(v12164)))
  t238 = concat(0x0, ((extract<7:0>(v12147) & extract<7:0>(v12164)) ^ extract<7:0>(v12147)))
  t239 = (v12213 ^ v12191)
  t240 = (v12234 * v12180)
  t241 = (v12247 ^ v12245)
  t242 = (v12249 * v12245)
  t243 = (v12260 >> 0x3c)
  t244 = (v12269 >> 0x20)
  t245 = (v12271 >> (zext<64>(extract<7:0>(v12262)) & 0x3f))
  t246 = (v12278 ^ v12256)
  t247 = (v12285 * v12245)
  t248 = (v12292 ^ v12241)
  t249 = (v12305 ^ v12303)
  t250 = (v12307 * v12303)
  t251 = (v12318 >> 0x3c)
  t252 = (v12327 >> 0x20)
  t253 = (v12329 >> (zext<64>(extract<7:0>(v12320)) & 0x3f))
  t254 = (v12343 ^ v12296)
  t255 = (v12336 ^ v12314)
  t256 = (v12352 * v12303)
  t257 = (v12359 ^ v12241)
  t258 = (v12132 ^ v12370)
  t259 = (v12372 * v12370)
  t260 = (v12383 >> 0x3c)
  t261 = (v12392 >> 0x20)
  t262 = (v12394 >> (zext<64>(extract<7:0>(v12385)) & 0x3f))
  t263 = (v12408 ^ v12363)
  t264 = (v12410 | v12345)
  t265 = (v12401 ^ v12379)
  t266 = (v12424 * v12370)
  t267 = (v12431 ^ v12241)
  t268 = (v12442 ^ v12435)
  t269 = (v12444 | v12417)
  t270 = concat(0x0, ~(((extract<7:0>(v12147) & extract<7:0>(v12164)) ^ extract<7:0>(v12147))))
  t271 = concat(0x4c26c0da98e02f, ((v12456 == 0) ? 0x1 : 0x0))
  t272 = concat(0x4c26c0da98e02f, (((v12456 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v12147) & extract<7:0>(v12164)) ^ extract<7:0>(v12147)))))
  t273 = concat(0x0, (((v12456 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v12147) & extract<7:0>(v12164)) ^ extract<7:0>(v12147)))))
  t274 = concat(0x0, ((((v12456 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v12147) & extract<7:0>(v12164)) ^ extract<7:0>(v12147)))) & extract<7:0>(v12164)))
  t275 = concat(0x0, (((((v12456 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v12147) & extract<7:0>(v12164)) ^ extract<7:0>(v12147)))) & extract<7:0>(v12164)) ^ (((v12456 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v12147) & extract<7:0>(v12164)) ^ extract<7:0>(v12147))))))
  t276 = zext<?>(v12504)
  t277 = concat(extract<63:8>(v12505), v12503)
  t278 = zext<?>(v12516)
  t279 = zext<?>(v12519)
  t280 = (v12520 * v11551)
  t281 = (v12550 - v12527)
  t282 = (v12566 + v12558)
  t283 = (v12527 + v11193)
  t284 = zext<?>(v12887)
  t285 = (v14135 * v14181)
  t286 = -(v14199)
  t287 = (v14251 + v14203)
  t288 = (v14627 - v14199)
  t289 = (v14635 - v14430)
  t290 = (v14651 + v14643)
  t291 = (v14669 + v14199)
  t292 = (v14677 + v14430)
  t293 = (v14693 + v14685)
  t294 = zext<?>(v14730)
  t295 = zext<?>(v14738)
  t296 = zext<?>(v14762)
  t297 = (v14797 >> 0x18)
  t298 = zext<?>(v14806)
  t299 = zext<?>(v14809)
  t300 = concat(0x0, (((~(v14826) & ~(v14830)) == 1) ? 0x1 : 0x0))
  t301 = concat(0x0, (((~(v14843) & ~(v14847)) == 1) ? 0x1 : 0x0))
  t302 = zext<?>(v14851)
  t303 = zext<?>(v14862)
  t304 = zext<?>(v14870)
  t305 = zext<?>(v14879)
  t306 = zext<?>(v14888)
  t307 = (v14880 << 0x18)
  t308 = (v14910 >> 0x30)
  t309 = zext<?>(v14930)
  t310 = concat(0x0, (((~(v14947) & ~(v14951)) == 1) ? 0x1 : 0x0))
  t311 = zext<?>(v14955)
  t312 = concat(0x0, ((v14976 == 1) ? 0x1 : 0x0))
  t313 = zext<?>(v14980)
  t314 = zext<?>(v14988)
  t315 = concat(0x0, (((~(v15005) & ~(v15009)) == 1) ? 0x1 : 0x0))
  t316 = zext<?>(v15013)
  t317 = zext<?>(v15022)
  t318 = concat(0x0, ((v15043 == 1) ? 0x1 : 0x0))
  t319 = zext<?>(v15047)
  t320 = zext<?>(v15055)
  t321 = zext<?>(v15063)
  t322 = zext<?>(v15072)
  t323 = zext<?>(v15081)
  t324 = zext<?>(v15090)
  t325 = (v15099 & v14903)
  t326 = (v15091 << 0x30)
  t327 = (v15101 | v15108)
  t328 = (v14728 - v15115)
  t329 = (v15191 - v15184)
  t330 = (v15193 + v15201)
  t331 = (v15286 | v15277)
  t332 = (v15300 * v15203)
  t333 = (v15306 - v15302)
  t334 = (v15308 - v15184)
  t335 = (v15316 + v15201)
  t336 = (v15203 - v15334)
  t337 = (v15338 - v15302)
  t338 = (v15302 + v15184)
  t339 = (v15354 + v15334)
  t340 = (v15370 + v15362)
  t341 = (v15403 << 0x17)
  t342 = zext<?>(v15423)
  t343 = (v15424 << 0x2e)
  t344 = (v15414 & v15441)
  t345 = (v15443 | v15439)
  t346 = (v15457 - v15450)
  t347 = (v15467 * v15459)
  t348 = (v15115 - v15450)
  t349 = (v15473 - v15469)
  t350 = (v15459 - v15469)
  t351 = (v15469 + v15450)
  t352 = (v15497 + v15505)
  t353 = (v15489 - v15505)
  t354 = (v15557 - v15550)
  t355 = (v15567 + v15559)
  t356 = (v15586 * v15569)
  t357 = (v15592 - v15588)
  t358 = (v15608 + v15600)
  t359 = (v15569 - v15588)
  t360 = (v15588 + v15550)
  t361 = (v15618 - v15634)
  t362 = (v15626 + v15634)
  t363 = (v15654 + v15646)
  t364 = zext<?>(v15678)
  t365 = (v15681 - v15679)
  t366 = (v15800 | v15791)
  t367 = (v15814 - v15450)
  t368 = (v15807 * v15816)
  t369 = (v15824 + v15450)
  t370 = (v16313 * v16339)
  t371 = (v16331 + v16341)
  t372 = (v16385 * v16339)
  t373 = (v16379 - v16393)
  t374 = (v16405 + v16397)
  t375 = (v16419 + v16393)
  t376 = (v16427 + v16415)
  t377 = (v16443 + v16435)
  t378 = (v16445 + v16156)
  t379 = concat(extract<63:8>(v16521), 0x1)
  t380 = (v16493 * v16679)
  t381 = (v16685 >> 0x20)
  t382 = (v16694 >> 0x3c)
  t383 = (v16687 >> (zext<64>(extract<7:0>(v16696)) & 0x3f))
  t384 = (v16703 ^ v16681)
  t385 = (v16710 * v16679)
  t386 = (v16717 ^ v16669)
  t387 = (0x23e0 + v16735)
  t388 = (v16758 * v16721)
  t389 = (v16764 ^ v16669)
  t390 = (v16766 ^ v16760)
  t391 = (v16780 * v16721)
  t392 = (v16786 - v16782)
  t393 = extract<63:56>(v2059)
  t394 = extract<55:48>(v2059)
  t395 = extract<47:40>(v2059)
  t396 = extract<39:32>(v2059)
  t397 = extract<31:24>(v2059)
  t398 = extract<23:16>(v2059)
  t399 = extract<15:8>(v2059)
  t400 = extract<63:56>(v2050)
  t401 = extract<55:48>(v2050)
  t402 = extract<47:40>(v2050)
  t403 = extract<39:32>(v2050)
  t404 = extract<31:24>(v2050)
  t405 = extract<23:16>(v2050)
  t406 = extract<15:8>(v2050)
  t407 = extract<63:56>(v2056)
  t408 = extract<55:48>(v2056)
  t409 = extract<47:40>(v2056)
  t410 = extract<39:32>(v2056)
  t411 = extract<31:24>(v2056)
  t412 = extract<23:16>(v2056)
  t413 = extract<15:8>(v2056)
  t414 = extract<63:56>(v2048)
  t415 = extract<55:48>(v2048)
  t416 = extract<47:40>(v2048)
  t417 = extract<39:32>(v2048)
  t418 = extract<31:24>(v2048)
  t419 = extract<23:16>(v2048)
  t420 = extract<15:8>(v2048)
  t421 = extract<63:56>(v2049)
  t422 = extract<55:48>(v2049)
  t423 = extract<47:40>(v2049)
  t424 = extract<39:32>(v2049)
  t425 = extract<31:24>(v2049)
  t426 = extract<23:16>(v2049)
  t427 = extract<15:8>(v2049)
  t428 = extract<63:56>(v2055)
  t429 = extract<55:48>(v2055)
  t430 = extract<47:40>(v2055)
  t431 = extract<39:32>(v2055)
  t432 = extract<31:24>(v2055)
  t433 = extract<23:16>(v2055)
  t434 = extract<15:8>(v2055)
  t435 = extract<63:56>(v2054)
  t436 = extract<55:48>(v2054)
  t437 = extract<47:40>(v2054)
  t438 = extract<39:32>(v2054)
  t439 = extract<31:24>(v2054)
  t440 = extract<23:16>(v2054)
  t441 = extract<15:8>(v2054)
  t442 = extract<63:56>(v2051)
  t443 = extract<55:48>(v2051)
  t444 = extract<47:40>(v2051)
  t445 = extract<39:32>(v2051)
  t446 = extract<31:24>(v2051)
  t447 = extract<23:16>(v2051)
  t448 = extract<15:8>(v2051)
  t449 = extract<63:56>(v2247)
  t450 = extract<55:48>(v2247)
  t451 = extract<47:40>(v2247)
  t452 = extract<39:32>(v2247)
  t453 = extract<31:24>(v2247)
  t454 = extract<23:16>(v2247)
  t455 = extract<15:8>(v2247)
  t456 = extract<63:56>(v2058)
  t457 = extract<55:48>(v2058)
  t458 = extract<47:40>(v2058)
  t459 = extract<39:32>(v2058)
  t460 = extract<31:24>(v2058)
  t461 = extract<23:16>(v2058)
  t462 = extract<15:8>(v2058)
  t463 = extract<63:56>(v2053)
  t464 = extract<55:48>(v2053)
  t465 = extract<47:40>(v2053)
  t466 = extract<39:32>(v2053)
  t467 = extract<31:24>(v2053)
  t468 = extract<23:16>(v2053)
  t469 = extract<15:8>(v2053)
  t470 = extract<63:56>(v2057)
  t471 = extract<55:48>(v2057)
  t472 = extract<47:40>(v2057)
  t473 = extract<39:32>(v2057)
  t474 = extract<31:24>(v2057)
  t475 = extract<23:16>(v2057)
  t476 = extract<15:8>(v2057)
  t477 = extract<63:56>(v3238)
  t478 = extract<55:48>(v3238)
  t479 = extract<47:40>(v3238)
  t480 = extract<39:32>(v3238)
  t481 = extract<31:24>(v3238)
  t482 = extract<23:16>(v3238)
  t483 = extract<15:8>(v3238)
  t484 = extract<63:56>(v3251)
  t485 = extract<55:48>(v3251)
  t486 = extract<47:40>(v3251)
  t487 = extract<39:32>(v3251)
  t488 = extract<31:24>(v3251)
  t489 = extract<23:16>(v3251)
  t490 = extract<15:8>(v3251)
  t491 = extract<63:56>(v3264)
  t492 = extract<55:48>(v3264)
  t493 = extract<47:40>(v3264)
  t494 = extract<39:32>(v3264)
  t495 = extract<31:24>(v3264)
  t496 = extract<23:16>(v3264)
  t497 = extract<15:8>(v3264)
  t498 = extract<63:56>(v3277)
  t499 = extract<55:48>(v3277)
  t500 = extract<47:40>(v3277)
  t501 = extract<39:32>(v3277)
  t502 = extract<31:24>(v3277)
  t503 = extract<23:16>(v3277)
  t504 = extract<15:8>(v3277)
  t505 = extract<63:56>(v3290)
  t506 = extract<55:48>(v3290)
  t507 = extract<47:40>(v3290)
  t508 = extract<39:32>(v3290)
  t509 = extract<31:24>(v3290)
  t510 = extract<23:16>(v3290)
  t511 = extract<15:8>(v3290)
  t512 = extract<63:56>(v3303)
  t513 = extract<55:48>(v3303)
  t514 = extract<47:40>(v3303)
  t515 = extract<39:32>(v3303)
  t516 = extract<31:24>(v3303)
  t517 = extract<23:16>(v3303)
  t518 = extract<15:8>(v3303)
  t519 = extract<63:56>(v3316)
  t520 = extract<55:48>(v3316)
  t521 = extract<47:40>(v3316)
  t522 = extract<39:32>(v3316)
  t523 = extract<31:24>(v3316)
  t524 = extract<23:16>(v3316)
  t525 = extract<15:8>(v3316)
  t526 = extract<63:56>(v3505)
  t527 = extract<55:48>(v3505)
  t528 = extract<47:40>(v3505)
  t529 = extract<39:32>(v3505)
  t530 = extract<31:24>(v3505)
  t531 = extract<23:16>(v3505)
  t532 = extract<15:8>(v3505)
  t533 = extract<63:56>(v3534)
  t534 = extract<55:48>(v3534)
  t535 = extract<47:40>(v3534)
  t536 = extract<39:32>(v3534)
  t537 = extract<31:24>(v3534)
  t538 = extract<23:16>(v3534)
  t539 = extract<15:8>(v3534)
  t540 = extract<63:56>(v3805)
  t541 = extract<55:48>(v3805)
  t542 = extract<47:40>(v3805)
  t543 = extract<39:32>(v3805)
  t544 = extract<31:24>(v3805)
  t545 = extract<23:16>(v3805)
  t546 = extract<15:8>(v3805)
  t547 = extract<31:0>(v4942)
  t548 = (v4944 - extract<31:0>(v4947))
  t549 = extract<31:0>(v4947)
  t550 = -(v4958)
  t551 = (v4961 & 0x1fffff)
  t552 = (v4949 & 0x1fffff)
  t553 = (v4972 - v4980)
  t554 = (extract<31:0>(v4992) + extract<31:0>(v5023))
  t555 = (v5041 - extract<31:0>(v5001))
  t556 = (v5052 - extract<31:0>(v5039))
  t557 = (v5061 & 0x1fffff)
  t558 = (extract<31:0>(v5001) + extract<31:0>(v5039))
  t559 = -(v5108)
  t560 = (v5117 & 0x1fffff)
  t561 = (v5126 - v5086)
  t562 = (v5041 & 0x1fffff)
  t563 = extract<31:0>(v5165)
  t564 = (v5167 & extract<31:0>(v5023))
  t565 = (v5170 | extract<31:0>(v5149))
  t566 = extract<31:0>(v5209)
  t567 = (v5211 & extract<31:0>(v5039))
  t568 = (v5214 | extract<31:0>(v5207))
  t569 = (v5222 + extract<31:0>(v5101))
  t570 = extract<31:0>(v5094)
  t571 = (v5239 - v5230)
  t572 = (v5242 + v5178)
  t573 = (extract<31:0>(v5287) ^ extract<31:0>(v5296))
  t574 = -(v5230)
  t575 = (v5325 & 0x1fffff)
  t576 = (v5251 & 0x1fffff)
  t577 = (v5336 - v5344)
  t578 = (v5178 + extract<31:0>(v5094))
  t579 = (v5408 & 0x1fffff)
  t580 = (((((v5422 == 1) ? 0x1 : 0x0) & ((((~(v5143) & ~(v5147)) == 1) ? 0x1 : 0x0) | (((v5163 == 1) ? 0x1 : 0x0) & (((~(v5017) & ~(v5021)) == 1) ? 0x1 : 0x0)))) | (((~(v5386) & ~(v5390)) == 1) ? 0x1 : 0x0)) ^ (((((v5357 == 1) ? 0x1 : 0x0) & (((v5205 == 0) ? 0x1 : 0x0) | (((v5205 == 1) ? 0x1 : 0x0) & ((v5037 == 0) ? 0x1 : 0x0)))) | ((v5357 == 0) ? 0x1 : 0x0)) ^ extract<7:0>(v5303)))
  t581 = zext<?>(v5447)
  t582 = extract<63:56>(v5527)
  t583 = extract<55:48>(v5527)
  t584 = extract<47:40>(v5527)
  t585 = extract<39:32>(v5527)
  t586 = extract<31:24>(v5527)
  t587 = extract<23:16>(v5527)
  t588 = extract<15:8>(v5527)
  t589 = extract<63:56>(v5583)
  t590 = extract<55:48>(v5583)
  t591 = extract<47:40>(v5583)
  t592 = extract<39:32>(v5583)
  t593 = extract<31:24>(v5583)
  t594 = extract<23:16>(v5583)
  t595 = extract<15:8>(v5583)
  t596 = (v5750 - v5757)
  t597 = (extract<31:0>(v5801) & extract<31:0>(v5697))
  t598 = extract<63:56>(v5804)
  t599 = extract<55:48>(v5804)
  t600 = extract<47:40>(v5804)
  t601 = extract<39:32>(v5804)
  t602 = extract<31:24>(v5803)
  t603 = extract<23:16>(v5803)
  t604 = extract<15:8>(v5803)
  t605 = (v9385 - v9392)
  t606 = extract<63:56>(v9479)
  t607 = extract<55:48>(v9479)
  t608 = extract<47:40>(v9479)
  t609 = extract<39:32>(v9479)
  t610 = extract<31:24>(v9479)
  t611 = extract<23:16>(v9479)
  t612 = extract<15:8>(v9479)
  t613 = extract<63:56>(v9588)
  t614 = extract<55:48>(v9588)
  t615 = extract<47:40>(v9588)
  t616 = extract<39:32>(v9588)
  t617 = extract<31:24>(v9588)
  t618 = extract<23:16>(v9588)
  t619 = extract<15:8>(v9588)
  t620 = extract<63:56>(v10376)
  t621 = extract<55:48>(v10376)
  t622 = extract<47:40>(v10376)
  t623 = extract<39:32>(v10376)
  t624 = extract<31:24>(v10376)
  t625 = extract<23:16>(v10376)
  t626 = extract<15:8>(v10376)
  t627 = extract<63:56>(v10491)
  t628 = extract<55:48>(v10491)
  t629 = extract<47:40>(v10491)
  t630 = extract<39:32>(v10491)
  t631 = extract<31:24>(v10491)
  t632 = extract<23:16>(v10491)
  t633 = extract<15:8>(v10491)
  t634 = extract<63:56>(v10554)
  t635 = extract<55:48>(v10554)
  t636 = extract<47:40>(v10554)
  t637 = extract<39:32>(v10554)
  t638 = extract<31:24>(v10554)
  t639 = extract<23:16>(v10554)
  t640 = extract<15:8>(v10554)
  t641 = extract<63:56>(v10868)
  t642 = extract<55:48>(v10868)
  t643 = extract<47:40>(v10868)
  t644 = extract<39:32>(v10868)
  t645 = extract<31:24>(v10868)
  t646 = extract<23:16>(v10868)
  t647 = extract<15:8>(v10868)
  t648 = extract<63:56>(v10887)
  t649 = extract<55:48>(v10887)
  t650 = extract<47:40>(v10887)
  t651 = extract<39:32>(v10887)
  t652 = extract<31:24>(v10887)
  t653 = extract<23:16>(v10887)
  t654 = extract<15:8>(v10887)
  t655 = extract<63:56>(v10924)
  t656 = extract<55:48>(v10924)
  t657 = extract<47:40>(v10924)
  t658 = extract<39:32>(v10924)
  t659 = extract<31:24>(v10924)
  t660 = extract<23:16>(v10924)
  t661 = extract<15:8>(v10924)
  t662 = extract<63:56>(v10962)
  t663 = extract<55:48>(v10962)
  t664 = extract<47:40>(v10962)
  t665 = extract<39:32>(v10962)
  t666 = extract<31:24>(v10962)
  t667 = extract<23:16>(v10962)
  t668 = extract<15:8>(v10962)
  t669 = extract<63:56>(v11134)
  t670 = extract<55:48>(v11134)
  t671 = extract<47:40>(v11134)
  t672 = extract<39:32>(v11134)
  t673 = extract<31:24>(v11134)
  t674 = extract<23:16>(v11134)
  t675 = extract<15:8>(v11134)
  t676 = extract<63:56>(v11174)
  t677 = extract<55:48>(v11174)
  t678 = extract<47:40>(v11174)
  t679 = extract<39:32>(v11174)
  t680 = extract<31:24>(v11174)
  t681 = extract<23:16>(v11174)
  t682 = extract<15:8>(v11174)
  t683 = extract<63:56>(v11327)
  t684 = extract<55:48>(v11327)
  t685 = extract<47:40>(v11327)
  t686 = extract<39:32>(v11327)
  t687 = extract<31:24>(v11327)
  t688 = extract<23:16>(v11327)
  t689 = extract<15:8>(v11327)
  t690 = extract<63:56>(v11365)
  t691 = extract<55:48>(v11365)
  t692 = extract<47:40>(v11365)
  t693 = extract<39:32>(v11365)
  t694 = extract<31:24>(v11365)
  t695 = extract<23:16>(v11365)
  t696 = extract<15:8>(v11365)
  t697 = extract<63:56>(v11391)
  t698 = extract<55:48>(v11391)
  t699 = extract<47:40>(v11391)
  t700 = extract<39:32>(v11391)
  t701 = extract<31:24>(v11391)
  t702 = extract<23:16>(v11391)
  t703 = extract<15:8>(v11391)
  t704 = extract<63:56>(v11404)
  t705 = extract<55:48>(v11404)
  t706 = extract<47:40>(v11404)
  t707 = extract<39:32>(v11404)
  t708 = extract<31:24>(v11404)
  t709 = extract<23:16>(v11404)
  t710 = extract<15:8>(v11404)
  t711 = extract<63:56>(v11430)
  t712 = extract<55:48>(v11430)
  t713 = extract<47:40>(v11430)
  t714 = extract<39:32>(v11430)
  t715 = extract<31:24>(v11430)
  t716 = extract<23:16>(v11430)
  t717 = extract<15:8>(v11430)
  t718 = extract<63:56>(v11443)
  t719 = extract<55:48>(v11443)
  t720 = extract<47:40>(v11443)
  t721 = extract<39:32>(v11443)
  t722 = extract<31:24>(v11443)
  t723 = extract<23:16>(v11443)
  t724 = extract<15:8>(v11443)
  t725 = extract<63:56>(v11458)
  t726 = extract<55:48>(v11458)
  t727 = extract<47:40>(v11458)
  t728 = extract<39:32>(v11458)
  t729 = extract<31:24>(v11458)
  t730 = extract<23:16>(v11458)
  t731 = extract<15:8>(v11458)
  t732 = extract<31:0>(v11488)
  t733 = extract<31:0>(v11605)
  t734 = (v11614 & 0x7fffff)
  t735 = extract<31:0>(v11456)
  t736 = (v11625 & 0x7fffff)
  t737 = (v11636 & 0x7fffff)
  t738 = (v11666 & 0x7fffff)
  t739 = extract<31:0>(v11570)
  t740 = (v11754 & 0x7fffff)
  t741 = -(v11766)
  t742 = (extract<31:0>(v11804) + extract<31:0>(v11802))
  t743 = (v11811 & 0x7fffff)
  t744 = (extract<31:0>(v11834) & extract<31:0>(v11802))
  t745 = -(v11641)
  t746 = (v11811 - extract<31:0>(v11875))
  t747 = (v11885 & 0x7fffff)
  t748 = -(extract<31:0>(v11875))
  t749 = extract<63:56>(v11907)
  t750 = extract<55:48>(v11907)
  t751 = extract<47:40>(v11907)
  t752 = extract<39:32>(v11907)
  t753 = extract<31:24>(v11906)
  t754 = extract<23:16>(v11906)
  t755 = extract<15:8>(v11906)
  t756 = (v11906 & 0x7fffff)
  t757 = (v11926 - v11898)
  t758 = (extract<31:0>(v11949) | v11836)
  t759 = (v11926 - v11679)
  t760 = (v11844 + extract<31:0>(v11875))
  t761 = -(v11976)
  t762 = (v11985 & 0x7fffff)
  t763 = (extract<31:0>(v12008) & extract<31:0>(v11875))
  t764 = (v12010 | extract<31:0>(v11974))
  t765 = extract<31:24>(v12018)
  t766 = extract<23:16>(v12018)
  t767 = extract<15:8>(v12018)
  t768 = extract<7:0>(v12018)
  t769 = extract<31:0>(v11576)
  t770 = (v12052 + v11951)
  t771 = (v12061 - v12018)
  t772 = (v12105 >> 0x11)
  t773 = (v12139 & 0x1)
  t774 = (((((v12456 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v12147) & extract<7:0>(v12164)) ^ extract<7:0>(v12147)))) & extract<7:0>(v12164)) ^ (((v12456 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v12147) & extract<7:0>(v12164)) ^ extract<7:0>(v12147)))))
  t775 = zext<?>(v12503)
  t776 = (v12516 & 0x1)
  t777 = (v12504 & 0x1)
  t778 = extract<63:56>(v12888)
  t779 = extract<55:48>(v12888)
  t780 = extract<47:40>(v12888)
  t781 = extract<39:32>(v12888)
  t782 = extract<31:24>(v12887)
  t783 = extract<23:16>(v12887)
  t784 = extract<15:8>(v12887)
  t785 = extract<63:56>(v14181)
  t786 = extract<55:48>(v14181)
  t787 = extract<47:40>(v14181)
  t788 = extract<39:32>(v14181)
  t789 = extract<63:56>(v14707)
  t790 = extract<55:48>(v14707)
  t791 = extract<47:40>(v14707)
  t792 = extract<39:32>(v14707)
  t793 = extract<31:24>(v14707)
  t794 = extract<23:16>(v14707)
  t795 = extract<15:8>(v14707)
  t796 = extract<31:0>(v14728)
  t797 = (v14738 & 0xffffff)
  t798 = extract<31:0>(v14799)
  t799 = -(v14762)
  t800 = (v14806 + extract<31:0>(v14832))
  t801 = (v14851 & 0xffffff)
  t802 = (v14851 - v14809)
  t803 = (v14870 - extract<31:0>(v14849))
  t804 = (0xffffff & v14879)
  t805 = extract<31:0>(v14912)
  t806 = -(v14862)
  t807 = (extract<31:0>(v14799) + extract<31:0>(v14832))
  t808 = (v14955 & 0xffffff)
  t809 = (extract<31:0>(v14978) & extract<31:0>(v14832))
  t810 = (v14980 | extract<31:0>(v14953))
  t811 = (v14888 - v14862)
  t812 = (v14809 + extract<31:0>(v14849))
  t813 = -(v15013)
  t814 = (v15022 & 0xffffff)
  t815 = (extract<31:0>(v15045) & extract<31:0>(v14849))
  t816 = (v15047 | extract<31:0>(v15011))
  t817 = (v15055 + v14930)
  t818 = (v15072 + v14988)
  t819 = (v15081 - v15063)
  t820 = extract<63:56>(v15163)
  t821 = extract<55:48>(v15163)
  t822 = extract<47:40>(v15163)
  t823 = extract<39:32>(v15163)
  t824 = extract<31:24>(v15163)
  t825 = extract<23:16>(v15163)
  t826 = extract<15:8>(v15163)
  t827 = extract<63:56>(v15384)
  t828 = extract<55:48>(v15384)
  t829 = extract<47:40>(v15384)
  t830 = extract<39:32>(v15384)
  t831 = extract<31:24>(v15384)
  t832 = extract<23:16>(v15384)
  t833 = extract<15:8>(v15384)
  t834 = -(v12018)
  t835 = extract<63:56>(v15529)
  t836 = extract<55:48>(v15529)
  t837 = extract<47:40>(v15529)
  t838 = extract<39:32>(v15529)
  t839 = extract<31:24>(v15529)
  t840 = extract<23:16>(v15529)
  t841 = extract<15:8>(v15529)
  t842 = extract<31:0>(v15676)
  t843 = extract<63:56>(v15695)
  t844 = extract<55:48>(v15695)
  t845 = extract<47:40>(v15695)
  t846 = extract<39:32>(v15695)
  t847 = extract<31:24>(v15676)
  t848 = extract<23:16>(v15676)
  t849 = extract<15:8>(v15676)
  t850 = extract<63:56>(v16156)
  t851 = extract<55:48>(v16156)
  t852 = extract<47:40>(v16156)
  t853 = extract<39:32>(v16156)
  t854 = extract<31:24>(v16156)
  t855 = extract<23:16>(v16156)
  t856 = extract<15:8>(v16156)
  t857 = extract<63:56>(v16169)
  t858 = extract<55:48>(v16169)
  t859 = extract<47:40>(v16169)
  t860 = extract<39:32>(v16169)
  t861 = extract<31:24>(v16169)
  t862 = extract<23:16>(v16169)
  t863 = extract<15:8>(v16169)
  t864 = extract<63:56>(v16182)
  t865 = extract<55:48>(v16182)
  t866 = extract<47:40>(v16182)
  t867 = extract<39:32>(v16182)
  t868 = extract<31:24>(v16182)
  t869 = extract<23:16>(v16182)
  t870 = extract<15:8>(v16182)
  t871 = extract<63:56>(v16195)
  t872 = extract<55:48>(v16195)
  t873 = extract<47:40>(v16195)
  t874 = extract<39:32>(v16195)
  t875 = extract<31:24>(v16195)
  t876 = extract<23:16>(v16195)
  t877 = extract<15:8>(v16195)
  t878 = extract<63:56>(v15668)
  t879 = extract<55:48>(v15668)
  t880 = extract<47:40>(v15668)
  t881 = extract<39:32>(v15668)
  t882 = extract<31:24>(v15668)
  t883 = extract<23:16>(v15668)
  t884 = extract<15:8>(v15668)
  t885 = extract<63:56>(v16219)
  t886 = extract<55:48>(v16219)
  t887 = extract<47:40>(v16219)
  t888 = extract<39:32>(v16219)
  t889 = extract<63:56>(v15828)
  t890 = extract<55:48>(v15828)
  t891 = extract<47:40>(v15828)
  t892 = extract<39:32>(v15828)
  t893 = extract<31:24>(v15828)
  t894 = extract<23:16>(v15828)
  t895 = extract<15:8>(v15828)
  t896 = extract<63:56>(v16345)
  t897 = extract<55:48>(v16345)
  t898 = extract<47:40>(v16345)
  t899 = extract<39:32>(v16345)
  t900 = extract<31:24>(v16345)
  t901 = extract<23:16>(v16345)
  t902 = extract<15:8>(v16345)
  t903 = extract<63:56>(v16509)
  t904 = extract<55:48>(v16509)
  t905 = extract<47:40>(v16509)
  t906 = extract<39:32>(v16509)
  t907 = extract<31:24>(v16509)
  t908 = extract<23:16>(v16509)
  t909 = extract<15:8>(v16509)
  t910 = extract<63:56>(v16513)
  t911 = extract<55:48>(v16513)
  t912 = extract<47:40>(v16513)
  t913 = extract<39:32>(v16513)
  t914 = extract<31:24>(v16513)
  t915 = extract<23:16>(v16513)
  t916 = extract<15:8>(v16513)
  t917 = extract<63:56>(v16533)
  t918 = extract<55:48>(v16533)
  t919 = extract<47:40>(v16533)
  t920 = extract<39:32>(v16533)
  t921 = extract<31:24>(v16533)
  t922 = extract<23:16>(v16533)
  t923 = extract<15:8>(v16533)
  t924 = extract<63:56>(v16529)
  t925 = extract<55:48>(v16529)
  t926 = extract<47:40>(v16529)
  t927 = extract<39:32>(v16529)
  t928 = extract<31:24>(v16529)
  t929 = extract<23:16>(v16529)
  t930 = extract<15:8>(v16529)
  t931 = extract<63:56>(v16487)
  t932 = extract<55:48>(v16487)
  t933 = extract<47:40>(v16487)
  t934 = extract<39:32>(v16487)
  t935 = extract<31:24>(v16487)
  t936 = extract<23:16>(v16487)
  t937 = extract<15:8>(v16487)
  t938 = extract<63:56>(v16543)
  t939 = extract<55:48>(v16543)
  t940 = extract<47:40>(v16543)
  t941 = extract<39:32>(v16543)
  t942 = extract<31:24>(v16543)
  t943 = extract<23:16>(v16543)
  t944 = extract<15:8>(v16543)
  t945 = extract<63:56>(v16521)
  t946 = extract<55:48>(v16521)
  t947 = extract<47:40>(v16521)
  t948 = extract<39:32>(v16521)
  t949 = extract<31:24>(v16521)
  t950 = extract<23:16>(v16521)
  t951 = extract<15:8>(v16521)
  t952 = extract<7:0>(v15676)
  t953 = extract<7:0>(v16782)
  t954 = (0x2 * extract<7:0>(v16782))
  t955 = (0x3 * extract<7:0>(v16782))
  t956 = (0x4 * extract<7:0>(v16782))
  t957 = (0x5 * extract<7:0>(v16782))
  t958 = (0x6 * extract<7:0>(v16782))
  t959 = (0x7 * extract<7:0>(v16782))
  t960 = (0x8 * extract<7:0>(v16782))
  t961 = (0x9 * extract<7:0>(v16782))
  t962 = (0xa * extract<7:0>(v16782))
  t963 = (0xb * extract<7:0>(v16782))
  t964 = (0xc * extract<7:0>(v16782))
  t965 = (0xd * extract<7:0>(v16782))
  t966 = (0xe * extract<7:0>(v16782))
  t967 = (0xf * extract<7:0>(v16782))
  t968 = (0x10 * extract<7:0>(v16782))
  t969 = (0x11 * extract<7:0>(v16782))
  t970 = (0x12 * extract<7:0>(v16782))
  t971 = (0x13 * extract<7:0>(v16782))
  t972 = (0x14 * extract<7:0>(v16782))
  t973 = (0x15 * extract<7:0>(v16782))
  t974 = (0x16 * extract<7:0>(v16782))
  t975 = (0x17 * extract<7:0>(v16782))
  t976 = (0x18 * extract<7:0>(v16782))
  t977 = (0x19 * extract<7:0>(v16782))
  t978 = (0x1a * extract<7:0>(v16782))
  t979 = (0x1b * extract<7:0>(v16782))
  t980 = (0x1c * extract<7:0>(v16782))
  t981 = (0x1d * extract<7:0>(v16782))
  t982 = (0x1e * extract<7:0>(v16782))
  t983 = (0x1f * extract<7:0>(v16782))
  t984 = (0x20 * extract<7:0>(v16782))
  t985 = (0x21 * extract<7:0>(v16782))
  t986 = (0x22 * extract<7:0>(v16782))
  t987 = (0x23 * extract<7:0>(v16782))
  t988 = (0x24 * extract<7:0>(v16782))
  t989 = (0x25 * extract<7:0>(v16782))
  t990 = (0x26 * extract<7:0>(v16782))
  t991 = (0x27 * extract<7:0>(v16782))
  t992 = (0x28 * extract<7:0>(v16782))
  t993 = (0x29 * extract<7:0>(v16782))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180fd1b26: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181261014: mov rbp, rsp
    rbp = v2770;

    // 0x181261036: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x18126103e: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x18126105f: mov rax, rcx
    rax = v2792;

    // 0x181261073: mov rsi, r10
    rsi = v2807;

    // 0x181261076: xor rsi, rdx
    rsi = v2846;

    // 0x18126107d: mov rcx, rsi
    rcx = v2857;

    // 0x181261084: mov r14, rsi
    r14 = v2857;

    // 0x181261098: mov r8, r10
    r8 = v2807;

    // 0x18126109b: xor r8, rdi
    r8 = v2886;

    // 0x1812610a2: mov rcx, r8
    rcx = v2897;

    // 0x1812610a9: mov r9, r8
    r9 = v2897;

    // 0x1812610db: mov rdi, r10
    rdi = v2807;

    // 0x1812610de: xor rdi, rdx
    rdi = v2964;

    // 0x1812610e5: mov rcx, rdi
    rcx = v2975;

    // 0x1812610ec: mov r8, rdi
    r8 = v2975;

    // 0x181261126: mov rdi, r10
    rdi = v2807;

    // 0x181261130: xor rdi, rsi
    rdi = v3058;

    // 0x181261137: mov rcx, rdi
    rcx = v3080;

    // 0x18126113e: mov r8, rdi
    r8 = v3080;

    // 0x181261145: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x181261171: mov rdi, rcx
    rdi = v3143;

    // 0x18126117b: mov rcx, r11
    rcx = v3102;

    // 0x1812611ac: add rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x1812611b8: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1812611c3: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x1812611cf: mov rdi, qword ptr [r12 + 0x78]
    rdi = v2048;

    // 0x1812611db: mov r14, qword ptr [r12 + 0xa0]
    r14 = v2055;

    // 0x1812611ea: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x1812611f9: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x181261205: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x181261214: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x181261223: mov r8, qword ptr [r12 + 0x80]
    r8 = v2049;

    // 0x181261280: mov r9, qword ptr [rdx + r15]
    r9 = v3331;

    // 0x1812612c2: mov rax, r14
    rax = v3264;

    // 0x1812612c5: neg rax
    rax = t1;

    // 0x1812612cf: sub rax, rdx
    rax = t2;

    // 0x1812612dc: add rdx, rax
    rdx = t3;

    // 0x1812612df: mov rsi, rdx
    rsi = v3534;

    // 0x1812613c5: add r8, rsi
    r8 = t4;

    // 0x1812613d7: mov rdx, qword ptr [rax + r15]
    rdx = v3421;

    // 0x1812613df: mov r11, qword ptr [rcx + r15]
    r11 = v3421;

    // 0x181261404: mov rdi, rdx
    rdi = v3839;

    // 0x181261407: mov r8, rdx
    r8 = v3839;

    // 0x18126142a: mov r12, r11
    r12 = v3845;

    // 0x181261453: or rcx, rdi
    rcx = v4044;

    // 0x181261459: mov rdi, r8
    rdi = v3920;

    // 0x181261462: mov r8, rdi
    r8 = v4067;

    // 0x18126146f: mov r10, r11
    r10 = v3845;

    // 0x1812614d4: or rcx, r9
    rcx = v4253;

    // 0x1812614e7: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3839;

    // 0x181261539: btr rcx, 0x3f
    rcx = v4269;

    // 0x18126153e: or rcx, rax
    rcx = v4444;

    // 0x18126154b: mov rdx, rcx
    rdx = v4454;

    // 0x18126154e: mov r8, rcx
    r8 = v4454;

    // 0x181261551: xor rdx, r10
    rdx = v4461;

    // 0x181261558: mov rcx, rdx
    rcx = v4474;

    // 0x18126155f: mov rax, rdx
    rax = v4474;

    // 0x181261573: mov rdi, r8
    rdi = v4465;

    // 0x181261576: mov r9, r8
    r9 = v4465;

    // 0x181261579: xor rdi, rsi
    rdi = v4503;

    // 0x181261580: mov rcx, rdi
    rcx = v4516;

    // 0x181261587: mov r8, rdi
    r8 = v4516;

    // 0x1812615c0: mov rsi, r9
    rsi = v4507;

    // 0x1812615c3: xor rsi, rax
    rsi = v4583;

    // 0x1812615ca: mov rcx, rsi
    rcx = v4605;

    // 0x1812615d1: mov rdi, rsi
    rdi = v4605;

    // 0x1812615fb: or rcx, rdx
    rcx = v4576;

    // 0x18126160b: mov rsi, r9
    rsi = v4507;

    // 0x18126160e: xor rsi, rdx
    rsi = v4688;

    // 0x181261615: mov rcx, rsi
    rcx = v4699;

    // 0x18126161c: mov rdi, rsi
    rdi = v4699;

    // 0x181261623: shr rdi, cl
    rdi = v4714;

    // 0x181261647: mov rdx, rcx
    rdx = v4760;

    // 0x181261654: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2809;

    // 0x18126165b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3757;

    // 0x181261673: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3786;

    // 0x181261677: imul rdi, rdx
    rdi = v4811;

    // 0x18126167b: mov rax, qword ptr [rbp - 0x10]
    rax = v3847;

    // 0x181261682: mov r8, qword ptr [rbp - 0x38]
    r8 = v2828;

    // 0x18126168e: imul r9, rdx
    r9 = v4792;

    // 0x1812616e4: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3264;

    // 0x1812616eb: mov esi, r11d
    rsi = t5;

    // 0x1812616ee: mov r9, qword ptr [rbp - 0x50]
    r9 = v3290;

    // 0x1812616f2: sub esi, r9d
    rsi = t6;

    // 0x1812616f5: mov edx, r9d
    rdx = t7;

    // 0x1812616f8: neg edx
    rdx = t8;

    // 0x1812616ff: and edx, ecx
    rdx = t9;

    // 0x181261701: and esi, ecx
    rsi = t10;

    // 0x181261709: mov rcx, r11
    rcx = v4942;

    // 0x18126170c: shr rcx, 0x15
    rcx = t11;

    // 0x181261710: mov rax, r9
    rax = v4947;

    // 0x181261713: shr rax, 0x15
    rax = t12;

    // 0x18126171c: seta r8b
    r8 = t13;

    // 0x181261724: setne bl
    rbx = t14;

    // 0x181261727: add ecx, r8d
    rcx = t15;

    // 0x18126172a: mov edx, ecx
    rdx = t15;

    // 0x18126172c: sub edx, eax
    rdx = t16;

    // 0x18126172e: sub edx, ebx
    rdx = t17;

    // 0x181261730: mov r12d, edx
    r12 = t17;

    // 0x181261733: shl rdx, 0x15
    rdx = t18;

    // 0x181261737: or rsi, rdx
    rsi = t19;

    // 0x18126173a: and r12d, r14d
    r12 = t20;

    // 0x18126173d: shr r11, 0x2a
    r11 = t21;

    // 0x181261741: shr r9, 0x2a
    r9 = t22;

    // 0x181261745: add eax, ebx
    rax = t23;

    // 0x181261747: neg eax
    rax = t24;

    // 0x181261749: and eax, r14d
    rax = t25;

    // 0x181261752: seta r15b
    r15 = t26;

    // 0x18126175f: sete r12b
    r12 = t27;

    // 0x181261763: mov r13d, r12d
    r13 = t28;

    // 0x181261766: and r13d, r8d
    r13 = t29;

    // 0x181261769: or r13d, r15d
    r13 = t30;

    // 0x181261772: setne dl
    rdx = t31;

    // 0x181261775: sete cl
    rcx = t32;

    // 0x181261778: mov eax, ecx
    rax = t33;

    // 0x18126177a: and eax, ebx
    rax = t34;

    // 0x18126177c: or eax, edx
    rax = t35;

    // 0x18126177e: add eax, r9d
    rax = t36;

    // 0x181261781: mov r9d, r11d
    r9 = t37;

    // 0x181261784: sub r9d, eax
    r9 = t38;

    // 0x181261787: add r9d, r13d
    r9 = t39;

    // 0x18126178a: mov edi, r9d
    rdi = t39;

    // 0x18126178d: shl r9, 0x2a
    r9 = t40;

    // 0x18126179b: and rsi, r14
    rsi = t41;

    // 0x18126179e: or rsi, r9
    rsi = t42;

    // 0x1812617a1: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3264;

    // 0x1812617a8: shr r9, 0x3f
    r9 = t43;

    // 0x1812617ac: mov r14, qword ptr [rbp - 0x50]
    r14 = v3290;

    // 0x1812617b0: shr r14, 0x3f
    r14 = t44;

    // 0x1812617b4: xor r9d, r14d
    r9 = t45;

    // 0x1812617b7: and cl, bl
    rcx = t46;

    // 0x1812617b9: or dl, cl
    rdx = t47;

    // 0x1812617bb: neg eax
    rax = t48;

    // 0x1812617c2: and eax, ecx
    rax = t49;

    // 0x1812617c4: and edi, ecx
    rdi = t50;

    // 0x1812617c8: setne cl
    rcx = t51;

    // 0x1812617cb: sete bl
    rbx = t52;

    // 0x1812617ce: and bl, dl
    rbx = t53;

    // 0x1812617d0: or bl, cl
    rbx = t54;

    // 0x1812617d2: xor bl, r9b
    rbx = t55;

    // 0x1812617d7: seta al
    rax = t56;

    // 0x1812617da: and r12b, r8b
    r12 = t57;

    // 0x1812617dd: or r15b, r12b
    r15 = t58;

    // 0x1812617e0: add r13d, r11d
    r13 = t59;

    // 0x1812617ea: sete cl
    rcx = t60;

    // 0x1812617ed: and cl, r15b
    rcx = t61;

    // 0x1812617f0: or cl, al
    rcx = t62;

    // 0x1812617f2: xor cl, bl
    rcx = t63;

    // 0x1812617f4: movzx eax, cl
    rax = t64;

    // 0x1812617f7: shl rax, 0x3f
    rax = t65;

    // 0x1812617fb: mov rcx, rsi
    rcx = v5278;

    // 0x1812617fe: btr rcx, 0x3f
    rcx = t66;

    // 0x181261803: or rcx, rax
    rcx = t67;

    // 0x181261810: mov rsi, rcx
    rsi = v5463;

    // 0x181261813: mov rdi, rcx
    rdi = v5463;

    // 0x181261816: xor rsi, rdx
    rsi = t68;

    // 0x181261819: imul rsi, rdx
    rsi = t69;

    // 0x18126181d: mov rcx, rsi
    rcx = v5483;

    // 0x181261820: shr rcx, 0x3c
    rcx = t70;

    // 0x181261824: mov rax, rsi
    rax = v5483;

    // 0x181261827: shr rax, 0x20
    rax = t71;

    // 0x18126182b: shr rax, cl
    rax = t72;

    // 0x18126182e: xor rax, rsi
    rax = t73;

    // 0x181261831: imul rax, rdx
    rax = t74;

    // 0x18126183f: mov rsi, rdi
    rsi = v5474;

    // 0x181261842: mov r9, rdi
    r9 = v5474;

    // 0x181261845: xor rsi, rdx
    rsi = t75;

    // 0x181261848: imul rsi, rdx
    rsi = t76;

    // 0x18126184c: mov rcx, rsi
    rcx = v5536;

    // 0x18126184f: shr rcx, 0x3c
    rcx = t77;

    // 0x181261853: mov rdi, rsi
    rdi = v5536;

    // 0x181261856: shr rdi, 0x20
    rdi = t78;

    // 0x18126185a: shr rdi, cl
    rdi = t79;

    // 0x18126185d: xor rdi, rsi
    rdi = t80;

    // 0x181261860: imul rdi, rdx
    rdi = t81;

    // 0x181261864: xor rax, rdi
    rax = t82;

    // 0x181261867: mov r8, rdi
    r8 = v5572;

    // 0x181261874: xor rdx, rax
    rdx = t83;

    // 0x181261881: mov rsi, r9
    rsi = v5527;

    // 0x18126188b: xor rsi, rax
    rsi = t84;

    // 0x18126188e: imul rsi, rax
    rsi = t85;

    // 0x181261892: mov rcx, rsi
    rcx = v5616;

    // 0x181261895: shr rcx, 0x3c
    rcx = t86;

    // 0x181261899: mov rdi, rsi
    rdi = v5616;

    // 0x18126189c: shr rdi, 0x20
    rdi = t87;

    // 0x1812618a0: shr rdi, cl
    rdi = t88;

    // 0x1812618a3: xor rdi, rsi
    rdi = t89;

    // 0x1812618a6: imul rdi, rax
    rdi = t90;

    // 0x1812618aa: xor rdi, r8
    rdi = t91;

    // 0x1812618be: xor rcx, rdi
    rcx = t92;

    // 0x1812618c3: or rcx, rdx
    rcx = t93;

    // 0x1812618c6: sete al
    rax = t94;

    // 0x1812618d3: mov rsi, r9
    rsi = v5527;

    // 0x1812618d6: xor rsi, rdx
    rsi = t95;

    // 0x1812618d9: imul rsi, rdx
    rsi = t96;

    // 0x1812618dd: mov rcx, rsi
    rcx = v5710;

    // 0x1812618e0: shr rcx, 0x3c
    rcx = t97;

    // 0x1812618e4: mov rdi, rsi
    rdi = v5710;

    // 0x1812618e7: shr rdi, 0x20
    rdi = t98;

    // 0x1812618eb: shr rdi, cl
    rdi = t99;

    // 0x1812618ee: xor rdi, rsi
    rdi = t100;

    // 0x1812618f1: imul rdi, rdx
    rdi = t101;

    // 0x1812618f5: xor rdi, r8
    rdi = t102;

    // 0x181261905: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3331;

    // 0x181261913: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4829;

    // 0x18126191b: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3421;

    // 0x181261922: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4856;

    // 0x181261932: sete cl
    rcx = t103;

    // 0x181261935: and ecx, eax
    rcx = t104;

    // 0x181261937: mov rdx, rcx
    rdx = v5804;

    // 0x181261948: mov r9, qword ptr [rbp - 0x30]
    r9 = v2809;

    // 0x18126194f: mov r8, qword ptr [rbp - 0x20]
    r8 = v3757;

    // 0x181261963: imul r10, rdx
    r10 = t105;

    // 0x181261967: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3847;

    // 0x18126196b: add r10, rdx
    r10 = t106;

    // 0x181261973: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4767;

    // 0x181261977: imul rcx, rsi
    rcx = v5847;

    // 0x18126197b: mov rax, rdx
    rax = v5859;

    // 0x18126197e: sub rax, r10
    rax = v5879;

    // 0x181261984: add r10, rdi
    r10 = v5769;

    // 0x181261987: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2828;

    // 0x18126198f: mov r13, qword ptr [rax + r10]
    r13 = v5784;

    // 0x1812619b0: imul r12, rsi
    r12 = v5932;

    // 0x1812619bb: mov rax, qword ptr [rbp - 0x80]
    rax = v3839;

    // 0x1812619d3: mov rax, r13
    rax = v5911;

    // 0x1812619f7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3933;

    // 0x181261a04: or r15, rcx
    r15 = v6059;

    // 0x181261a0c: mov r10, r13
    r10 = v5911;

    // 0x181261a58: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4067;

    // 0x181261a73: or r15, rcx
    r15 = v6226;

    // 0x181261ac9: mov rax, r9
    rax = v6380;

    // 0x181261ad4: btr r15, 0x3f
    r15 = v6242;

    // 0x181261ad9: or r15, rax
    r15 = v6395;

    // 0x181261af1: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2809;

    // 0x181261af8: mov r10, qword ptr [rbp - 0x20]
    r10 = v3757;

    // 0x181261b0c: mov r14, qword ptr [rbp - 0x58]
    r14 = v4767;

    // 0x181261b10: imul rcx, r14
    rcx = v6448;

    // 0x181261b18: mov rax, rcx
    rax = v6462;

    // 0x181261b1d: mov r12, rdx
    r12 = v6427;

    // 0x181261b4a: mov r13, r15
    r13 = v6491;

    // 0x181261b58: mov r11, rdi
    r11 = v6535;

    // 0x181261b75: mov rdi, rax
    rdi = v6604;

    // 0x181261b84: mov rax, r8
    rax = v6583;

    // 0x181261b8b: mov r8, r15
    r8 = v6491;

    // 0x181261ba0: lea rcx, [r11 + rax]
    rcx = v6568;

    // 0x181261baf: mov rax, r8
    rax = v6674;

    // 0x181261bc3: or rcx, rax
    rcx = v6704;

    // 0x181261be1: btr rcx, 0x3f
    rcx = v6711;

    // 0x181261be6: or rcx, rax
    rcx = v6765;

    // 0x181261bf7: mov rsi, r12
    rsi = v6474;

    // 0x181261c15: mov rdx, r15
    rdx = v6491;

    // 0x181261c25: mov rdi, rdx
    rdi = v6833;

    // 0x181261c28: xor rdi, rax
    rdi = v6840;

    // 0x181261c2f: mov rcx, rdi
    rcx = v6851;

    // 0x181261c36: mov rsi, rdi
    rsi = v6851;

    // 0x181261c40: imul r8, r14
    r8 = v6806;

    // 0x181261c48: mov r12, r8
    r12 = v6884;

    // 0x181261c5c: mov r8, rdx
    r8 = v6833;

    // 0x181261c5f: xor r8, rax
    r8 = v6905;

    // 0x181261c66: mov rcx, r8
    rcx = v6916;

    // 0x181261c6d: mov rdi, r8
    rdi = v6916;

    // 0x181261c8b: mov r11, rdx
    r11 = v6833;

    // 0x181261c8e: xor r11, r8
    r11 = v6963;

    // 0x181261c95: mov rcx, r11
    rcx = v6974;

    // 0x181261c9c: mov rax, r11
    rax = v6974;

    // 0x181261cc7: xor rdx, rdi
    rdx = v7030;

    // 0x181261cce: mov rcx, rdx
    rcx = v7039;

    // 0x181261cd5: mov r8, rdx
    r8 = v7039;

    // 0x181261cdc: shr r8, cl
    r8 = v7054;

    // 0x181261d34: mov rdi, rdx
    rdi = v7152;

    // 0x181261d46: mov rax, qword ptr [rbp - 0x30]
    rax = v2809;

    // 0x181261d6a: mov r12, r15
    r12 = v6491;

    // 0x181261d8e: mov r9, r15
    r9 = v6491;

    // 0x181261de7: mov r15, qword ptr [rbp - 0x88]
    r15 = v6637;

    // 0x181261e0e: mov rdx, r15
    rdx = v7468;

    // 0x181261e20: mov r8, qword ptr [rbp - 0x40]
    r8 = v6380;

    // 0x181261e2a: mov rbx, qword ptr [rbp - 0x90]
    rbx = v6744;

    // 0x181261e3b: mov r15, rbx
    r15 = v7579;

    // 0x181261e61: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6491;

    // 0x181261e86: mov rsi, r8
    rsi = v7566;

    // 0x181261e93: mov r8, qword ptr [rbp - 0x60]
    r8 = v7152;

    // 0x181261f52: mov r9, qword ptr [rbp - 0xf0]
    r9 = v7388;

    // 0x181261f59: mov rcx, r9
    rcx = v8070;

    // 0x181261f71: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7483;

    // 0x181261f79: or rdi, rcx
    rdi = v8094;

    // 0x181261f84: btr rdi, 0x3f
    rdi = v8101;

    // 0x181261f89: or rdi, rcx
    rdi = v8110;

    // 0x181261f96: mov r11, rdi
    r11 = v8120;

    // 0x181261f99: xor r11, rdx
    r11 = v8127;

    // 0x181261fa0: mov rcx, r11
    rcx = v8138;

    // 0x181261fa7: mov r8, r11
    r8 = v8138;

    // 0x181261fae: shr r8, cl
    r8 = v8153;

    // 0x181261fc5: mov r11, rdi
    r11 = v8120;

    // 0x181261fc8: xor r11, r10
    r11 = v8185;

    // 0x181261fcf: mov rcx, r11
    rcx = v8196;

    // 0x181261fd6: mov rdx, r11
    rdx = v8196;

    // 0x181261ff4: mov r12, rdi
    r12 = v8120;

    // 0x181261ff7: xor r12, r11
    r12 = v8243;

    // 0x181261ffe: mov rcx, r12
    rcx = v8254;

    // 0x181262005: mov r10, r12
    r10 = v8254;

    // 0x181262030: xor rdi, r8
    rdi = v8310;

    // 0x181262037: mov rcx, rdi
    rcx = v8319;

    // 0x18126203e: mov r11, rdi
    r11 = v8319;

    // 0x181262074: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6380;

    // 0x18126208f: mov rcx, rsi
    rcx = v8405;

    // 0x1812620a9: mov rax, qword ptr [rbp - 0xf8]
    rax = v6535;

    // 0x1812620b3: mov rcx, qword ptr [rbp - 0x100]
    rcx = v6583;

    // 0x1812620bd: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7152;

    // 0x181262131: or rsi, r14
    rsi = v8599;

    // 0x181262134: mov r9, qword ptr [rbp - 0x110]
    r9 = v6604;

    // 0x18126213f: mov r11, qword ptr [rbp - 0x108]
    r11 = v6674;

    // 0x18126214a: mov r11, qword ptr [rbp - 0x20]
    r11 = v7401;

    // 0x181262155: mov r14, qword ptr [rbp - 0x48]
    r14 = v7483;

    // 0x1812621b9: or rcx, r8
    rcx = v8868;

    // 0x1812621e6: or rdx, rax
    rdx = v8955;

    // 0x1812621e9: mov r13, rdx
    r13 = v8969;

    // 0x1812621fa: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2807;

    // 0x181262201: xor rdi, rax
    rdi = v8989;

    // 0x181262208: mov rcx, rdi
    rcx = v9000;

    // 0x18126220f: mov rsi, rdi
    rsi = v9000;

    // 0x181262231: mov r14, qword ptr [rbp - 0x50]
    r14 = v3290;

    // 0x181262235: mov r9, r14
    r9 = v9049;

    // 0x181262238: xor r9, r8
    r9 = t107;

    // 0x18126223b: imul r9, r8
    r9 = t108;

    // 0x18126223f: mov rcx, r9
    rcx = v9060;

    // 0x181262242: shr rcx, 0x3c
    rcx = t109;

    // 0x181262246: mov rdi, r9
    rdi = v9060;

    // 0x181262249: shr rdi, 0x20
    rdi = t110;

    // 0x18126224d: shr rdi, cl
    rdi = t111;

    // 0x18126225d: mov r10, r14
    r10 = v9049;

    // 0x18126226a: xor r10, rdx
    r10 = t112;

    // 0x18126226d: imul r10, rdx
    r10 = t113;

    // 0x181262271: mov rcx, r10
    rcx = v9110;

    // 0x181262274: shr rcx, 0x3c
    rcx = t114;

    // 0x181262278: mov rsi, r10
    rsi = v9110;

    // 0x18126227b: shr rsi, 0x20
    rsi = t115;

    // 0x18126227f: shr rsi, cl
    rsi = t116;

    // 0x181262282: xor rdi, r9
    rdi = t117;

    // 0x181262285: imul rdi, r8
    rdi = t118;

    // 0x181262289: xor rsi, r10
    rsi = t119;

    // 0x18126228c: imul rsi, rdx
    rsi = t120;

    // 0x181262290: xor rdi, rsi
    rdi = t121;

    // 0x18126229d: xor r8, rdi
    r8 = t122;

    // 0x1812622aa: mov r9, r14
    r9 = v9049;

    // 0x1812622ad: xor r9, rdi
    r9 = t123;

    // 0x1812622b0: imul r9, rdi
    r9 = t124;

    // 0x1812622b4: mov rcx, r9
    rcx = v9188;

    // 0x1812622b7: shr rcx, 0x3c
    rcx = t125;

    // 0x1812622bb: mov r10, r9
    r10 = v9188;

    // 0x1812622be: shr r10, 0x20
    r10 = t126;

    // 0x1812622c2: shr r10, cl
    r10 = t127;

    // 0x1812622c5: xor r10, r9
    r10 = t128;

    // 0x1812622c8: imul r10, rdi
    r10 = t129;

    // 0x1812622cc: xor r10, rsi
    r10 = t130;

    // 0x1812622d9: xor rcx, r10
    rcx = t131;

    // 0x1812622e4: mov r12, qword ptr [rbp - 0x30]
    r12 = v2809;

    // 0x1812622eb: mov r15, qword ptr [rbp - 0x70]
    r15 = v4902;

    // 0x181262300: sub rdi, rax
    rdi = v9272;

    // 0x181262307: or rcx, r8
    rcx = t132;

    // 0x18126230a: sete bl
    rbx = t133;

    // 0x181262317: mov r10, r14
    r10 = v9049;

    // 0x18126231a: xor r10, r8
    r10 = t134;

    // 0x18126231d: imul r10, r8
    r10 = t135;

    // 0x181262321: mov rcx, r10
    rcx = v9306;

    // 0x181262324: shr rcx, 0x3c
    rcx = t136;

    // 0x181262328: mov r11, r10
    r11 = v9306;

    // 0x18126232b: shr r11, 0x20
    r11 = t137;

    // 0x18126232f: shr r11, cl
    r11 = t138;

    // 0x181262332: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6767;

    // 0x18126233d: mov r9, qword ptr [rbp - 0x120]
    r9 = v6498;

    // 0x181262348: mov rcx, qword ptr [rbp - 0x118]
    rcx = v7111;

    // 0x181262353: xor r11, r10
    r11 = t139;

    // 0x181262356: imul r11, r8
    r11 = t140;

    // 0x18126235f: xor r11, rsi
    r11 = t141;

    // 0x181262374: sete dl
    rdx = t142;

    // 0x18126237c: mov r9, rdx
    r9 = v9408;

    // 0x18126238d: mov rdx, r14
    rdx = v9049;

    // 0x181262390: xor rdx, r10
    rdx = t143;

    // 0x181262393: imul rdx, r10
    rdx = t144;

    // 0x181262397: mov rcx, rdx
    rcx = v9439;

    // 0x18126239a: shr rcx, 0x3c
    rcx = t145;

    // 0x18126239e: mov r8, rdx
    r8 = v9439;

    // 0x1812623a1: shr r8, 0x20
    r8 = t146;

    // 0x1812623a5: shr r8, cl
    r8 = t147;

    // 0x1812623a8: xor r8, rdx
    r8 = t148;

    // 0x1812623ab: imul r8, r10
    r8 = t149;

    // 0x1812623af: xor r8, rsi
    r8 = t150;

    // 0x1812623b6: add rdi, rax
    rdi = v9244;

    // 0x1812623b9: mov rcx, r8
    rcx = v9479;

    // 0x1812623bc: sub rcx, rdi
    rcx = v9505;

    // 0x1812623c9: add r8, rcx
    r8 = t151;

    // 0x1812623da: mov rax, qword ptr [rbp - 0x128]
    rax = v5527;

    // 0x1812623e1: xor rax, rsi
    rax = t152;

    // 0x1812623e4: imul rax, rsi
    rax = t153;

    // 0x1812623e8: mov rcx, rax
    rcx = v9540;

    // 0x1812623eb: shr rcx, 0x3c
    rcx = t154;

    // 0x1812623ef: mov rdx, rax
    rdx = v9540;

    // 0x1812623f2: shr rdx, 0x20
    rdx = t155;

    // 0x1812623f6: shr rdx, cl
    rdx = t156;

    // 0x1812623f9: add r8, rdi
    r8 = v9497;

    // 0x1812623fc: xor rdx, rax
    rdx = t157;

    // 0x1812623ff: imul rdx, rsi
    rdx = t158;

    // 0x181262403: xor rdx, qword ptr [rbp - 0x130]
    rdx = t159;

    // 0x18126240e: mov rcx, rdx
    rcx = v9588;

    // 0x181262411: sub rcx, r8
    rcx = v9606;

    // 0x18126241e: add r10, rcx
    r10 = t160;

    // 0x181262421: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5804;

    // 0x181262436: mov rax, qword ptr [rbp - 0x140]
    rax = v4507;

    // 0x18126243d: xor rax, rsi
    rax = v9646;

    // 0x181262444: mov rcx, rax
    rcx = v9657;

    // 0x18126244b: mov rbx, rax
    rbx = v9657;

    // 0x18126246a: mov r11, qword ptr [rbp - 0x38]
    r11 = v2828;

    // 0x18126247f: sub r9, r15
    r9 = v9721;

    // 0x18126248a: add r15, r9
    r15 = v9733;

    // 0x18126248d: sub rbx, r15
    rbx = v9697;

    // 0x1812624a7: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3839;

    // 0x1812624ab: mov r13, rdi
    r13 = v9765;

    // 0x1812624ae: xor r13, r12
    r13 = v9763;

    // 0x1812624b5: mov rcx, r13
    rcx = v9776;

    // 0x1812624bc: mov rbx, r13
    rbx = v9776;

    // 0x1812624d3: mov rax, rdi
    rax = v9765;

    // 0x1812624d6: xor rax, rdx
    rax = v9812;

    // 0x1812624dd: mov rcx, rax
    rcx = v9823;

    // 0x1812624e4: mov r13, rax
    r13 = v9823;

    // 0x1812624eb: shr r13, cl
    r13 = v9838;

    // 0x181262506: mov rdx, rdi
    rdx = v9765;

    // 0x181262509: xor rdx, rax
    rdx = v9874;

    // 0x181262510: mov rcx, rdx
    rcx = v9885;

    // 0x181262517: mov r12, rdx
    r12 = v9885;

    // 0x181262545: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4767;

    // 0x181262549: mov rsi, r11
    rsi = v9710;

    // 0x181262552: mov r11, rdx
    r11 = v9954;

    // 0x181262569: mov r13, rdi
    r13 = v9765;

    // 0x18126256c: xor r13, rax
    r13 = v9983;

    // 0x181262573: mov rcx, r13
    rcx = v9994;

    // 0x18126257a: mov rdx, r13
    rdx = v9994;

    // 0x1812625ac: xor rdi, rsi
    rdi = v10060;

    // 0x1812625b3: mov rcx, rdi
    rcx = v10069;

    // 0x1812625ba: mov rdx, rdi
    rdx = v10069;

    // 0x1812625d5: sub rdx, r8
    rdx = v10118;

    // 0x1812625d8: sub rdx, r10
    rdx = v10125;

    // 0x1812625db: sub rdx, r9
    rdx = v10133;

    // 0x1812625de: sub rdx, r15
    rdx = v10141;

    // 0x1812625ee: add r8, qword ptr [rbp - 0xc8]
    r8 = v3225;

    // 0x1812625f5: add r8, r10
    r8 = v10167;

    // 0x1812625f8: add r8, r9
    r8 = v10175;

    // 0x1812625fb: add r8, r15
    r8 = v10183;

    // 0x18126260f: add r8, rax
    r8 = v10205;

    // 0x181262612: mov rsi, r8
    rsi = v10213;

    // 0x181262619: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3421;

    // 0x181262620: mov rax, qword ptr [rbp - 0x170]
    rax = v3238;

    // 0x181262627: sub rdx, rax
    rdx = t161;

    // 0x18126262e: add rdx, rax
    rdx = v10236;

    // 0x181262631: or r11, r13
    r11 = v10100;

    // 0x181262634: mov al, byte ptr [rbp - 0x10]
    rax = t162;

    // 0x181262637: or al, byte ptr [rbp - 2]
    rax = t163;

    // 0x181262640: mov r8, qword ptr [rbp - 0x40]
    r8 = v9408;

    // 0x181262644: or rdi, r8
    rdi = v10276;

    // 0x181262647: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9628;

    // 0x18126264b: or rdi, rcx
    rdi = v10285;

    // 0x18126264e: mov r10, rdi
    r10 = v10294;

    // 0x181262651: imul rdi, qword ptr [rbp - 0x158]
    rdi = v3805;

    // 0x181262659: mov r15, qword ptr [rbp - 0x160]
    r15 = v3534;

    // 0x181262660: sub r15, rdi
    r15 = t164;

    // 0x181262663: mov rax, qword ptr [rbp - 0xc0]
    rax = v3331;

    // 0x18126266a: add rax, r15
    rax = v10309;

    // 0x181262675: sub r15, rax
    r15 = v10309;

    // 0x181262678: mov rbx, rax
    rbx = v10338;

    // 0x18126267b: mov rax, qword ptr [rbp - 0x18]
    rax = v8969;

    // 0x18126267f: add r15, rax
    r15 = t165;

    // 0x181262682: sub rax, rdx
    rax = t166;

    // 0x181262685: mov r9, r11
    r9 = v10258;

    // 0x18126268c: add rax, rdx
    rax = v10250;

    // 0x18126268f: mov r12, qword ptr [rbp - 0x150]
    r12 = v2673;

    // 0x18126269f: mov rdx, qword ptr [rbp - 0x188]
    rdx = v2792;

    // 0x1812626a6: mov rax, qword ptr [rbp - 0x168]
    rax = v3251;

    // 0x1812626ad: sub rax, rdx
    rax = t167;

    // 0x1812626b0: or r10, r14
    r10 = v10301;

    // 0x1812626b3: imul r10, rax
    r10 = v10412;

    // 0x1812626c1: mov r11, qword ptr [rbp - 0x30]
    r11 = v2809;

    // 0x1812626cb: add rdx, r10
    rdx = t168;

    // 0x1812626ce: sub rax, r10
    rax = t169;

    // 0x1812626db: add rsi, rax
    rsi = t170;

    // 0x1812626e6: add rsi, rdx
    rsi = v10450;

    // 0x1812626ee: mov rax, qword ptr [rbp - 0x178]
    rax = v3485;

    // 0x1812626f5: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3264;

    // 0x1812626fc: add rax, rsi
    rax = t171;

    // 0x1812626ff: add rax, rdi
    rax = t172;

    // 0x181262702: add rax, rbx
    rax = v10522;

    // 0x181262705: mov rdx, rax
    rdx = v10530;

    // 0x181262712: add rax, rdx
    rax = t173;

    // 0x181262719: add rax, r15
    rax = v10542;

    // 0x181262748: add rax, qword ptr [rbp - 0x48]
    rax = t174;

    // 0x18126275e: mov r9, r8
    r9 = v10283;

    // 0x181262773: add r8, rbx
    r8 = v10625;

    // 0x181262776: mov rax, qword ptr [rbp - 0x20]
    rax = v9254;

    // 0x18126277e: sub rbx, r8
    rbx = v10604;

    // 0x18126278b: add rdi, rbx
    rdi = v10649;

    // 0x18126279d: or r9, rax
    r9 = v10635;

    // 0x1812627a4: mov r13, qword ptr [rbp - 0x180]
    r13 = v3505;

    // 0x1812627ab: sub r13, r9
    r13 = v10693;

    // 0x1812627ae: mov r14, qword ptr [rbp - 0x98]
    r14 = v5911;

    // 0x1812627b5: add r13, r14
    r13 = v10695;

    // 0x1812627bc: add r13, r9
    r13 = v10689;

    // 0x1812627bf: sub rbx, rdi
    rbx = v10641;

    // 0x1812627cc: add r10, rbx
    r10 = v10733;

    // 0x1812627d3: sub rbx, r10
    rbx = v10725;

    // 0x1812627e0: add r9, rbx
    r9 = v10755;

    // 0x1812627e3: mov rdx, qword ptr [rbp - 0x70]
    rdx = v9731;

    // 0x1812627eb: sub rbx, r9
    rbx = v10747;

    // 0x1812627f8: add r11, rbx
    r11 = v10779;

    // 0x1812627fb: mov rcx, rsi
    rcx = v10512;

    // 0x1812627fe: add rcx, r13
    rcx = v10789;

    // 0x181262801: mov r15, qword ptr [rbp - 0x190]
    r15 = v3277;

    // 0x181262808: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6767;

    // 0x18126280c: sub rsi, r15
    rsi = t175;

    // 0x18126280f: mov rax, qword ptr [rbp - 0x58]
    rax = v10370;

    // 0x181262817: mov rbx, qword ptr [rbp - 0x68]
    rbx = v6491;

    // 0x18126281b: sub rbx, qword ptr [rbp - 0xa8]
    rbx = v10817;

    // 0x181262826: mov rdi, qword ptr [rbp - 0x198]
    rdi = v3316;

    // 0x18126282d: sub r14, rdi
    r14 = t176;

    // 0x181262838: or rax, rdx
    rax = v10765;

    // 0x181262842: add r13, rcx
    r13 = v10791;

    // 0x18126284d: add rsi, r15
    rsi = v10799;

    // 0x181262850: mov r13, r12
    r13 = v10384;

    // 0x18126285b: mov r15, qword ptr [rbp - 0x1a0]
    r15 = v3303;

    // 0x181262862: mov r12, qword ptr [rbp - 0x80]
    r12 = v3839;

    // 0x181262866: sub r12, r15
    r12 = t177;

    // 0x18126286d: add r12, r15
    r12 = v10908;

    // 0x181262877: add rbx, qword ptr [rbp - 0xa8]
    rbx = v2807;

    // 0x181262885: add r14, rdi
    r14 = v10831;

    // 0x18126288f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9588;

    // 0x181262893: mov rsi, qword ptr [rbp - 0x30]
    rsi = v10610;

    // 0x181262897: sub rcx, rsi
    rcx = v10981;

    // 0x1812628a4: add rax, rcx
    rax = t178;

    // 0x1812628ac: add rax, rsi
    rax = v10983;

    // 0x1812628b9: sub rsi, rax
    rsi = v11015;

    // 0x1812628c0: add rax, qword ptr [rbp - 0xc8]
    rax = v3225;

    // 0x1812628d4: add rdi, rsi
    rdi = v11039;

    // 0x1812628de: add r8, qword ptr [rbp - 0x1a8]
    r8 = v3206;

    // 0x1812628e5: add r8, qword ptr [rbp - 0x10]
    r8 = v11066;

    // 0x1812628e9: add r8, r10
    r8 = v11074;

    // 0x1812628ec: add r8, r9
    r8 = v11082;

    // 0x1812628ef: add r8, r11
    r8 = v11090;

    // 0x181262903: mov r12, r13
    r12 = v10895;

    // 0x18126290d: pop rbp
    rbp = v2057;

    // 0x180f5e78f: mov rbp, rsp
    rbp = v11139;

    // 0x180f5e799: mov rax, qword ptr [r12]
    rax = v10221;

    // 0x180f5e7a4: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180f5e7b5: mov rcx, qword ptr [r12 + 0x198]
    rcx = v11047;

    // 0x180f5e7d2: mov r9, rax
    r9 = v11193;

    // 0x180f5e81c: mov r10, rcx
    r10 = v11189;

    // 0x180f5e823: add rax, qword ptr [r12 + 0xa0]
    rax = t179;

    // 0x180f5e82b: mov rcx, rdi
    rcx = v11256;

    // 0x180f5e82e: sub rcx, rax
    rcx = t180;

    // 0x180f5e83b: add r11, rcx
    r11 = t181;

    // 0x180f5e846: imul r11, r8
    r11 = v11300;

    // 0x180f5e84a: add r11, rax
    r11 = t182;

    // 0x180f5e855: mov rsi, rdx
    rsi = v11308;

    // 0x180f5e85c: imul rax, r8
    rax = v11346;

    // 0x180f5e860: mov rcx, qword ptr [r12 + 0x38]
    rcx = v10376;

    // 0x180f5e869: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180f5e875: mov rcx, qword ptr [r12 + 0x78]
    rcx = v10491;

    // 0x180f5e87e: mov rcx, qword ptr [r12 + 0x80]
    rcx = v10554;

    // 0x180f5e88d: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180f5e899: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v10887;

    // 0x180f5e8a5: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x180f5e8b1: mov r8, qword ptr [r12 + 0x120]
    r8 = v2058;

    // 0x180f5e8b9: mov rcx, qword ptr [r12 + 0x138]
    rcx = v10924;

    // 0x180f5e8c8: mov rcx, qword ptr [r12 + 0x170]
    rcx = v10943;

    // 0x180f5e8db: mov rax, r8
    rax = v11456;

    // 0x180f5e8de: shr rax, 0x2e
    rax = t183;

    // 0x180f5e8e2: mov r9, rbx
    r9 = v11484;

    // 0x180f5e8e9: lea ecx, [r9 + rax]
    rcx = t184;

    // 0x180f5e8ed: or r9d, eax
    r9 = t185;

    // 0x180f5e91e: imul r11, rdx
    r11 = t186;

    // 0x180f5e922: mov r10, r11
    r10 = v11570;

    // 0x180f5e925: shr r10, 0x2e
    r10 = t187;

    // 0x180f5e929: mov r14, rbx
    r14 = v11484;

    // 0x180f5e937: mov r12, r8
    r12 = v11456;

    // 0x180f5e93a: shr r12, 0x17
    r12 = t188;

    // 0x180f5e943: mov r9d, r12d
    r9 = t189;

    // 0x180f5e946: and r9d, ecx
    r9 = t190;

    // 0x180f5e949: mov r15d, r8d
    r15 = t191;

    // 0x180f5e94c: and r15d, ecx
    r15 = t192;

    // 0x180f5e94f: lea r13d, [rbx + r8]
    r13 = t193;

    // 0x180f5e953: mov edi, r13d
    rdi = t193;

    // 0x180f5e956: and edi, ecx
    rdi = t194;

    // 0x180f5e960: lea edx, [r14 + r12]
    rdx = t195;

    // 0x180f5e964: add edx, eax
    rdx = t195;

    // 0x180f5e966: mov r15d, edx
    r15 = t195;

    // 0x180f5e969: and r15d, ecx
    r15 = t196;

    // 0x180f5e989: mov eax, r8d
    rax = t197;

    // 0x180f5e98c: or eax, ebx
    rax = t197;

    // 0x180f5e991: lea r9d, [r11 + r13]
    r9 = t198;

    // 0x180f5e99d: and r9d, eax
    r9 = t199;

    // 0x180f5e9a5: mov rcx, r13
    rcx = v11759;

    // 0x180f5e9af: seta al
    rax = t200;

    // 0x180f5e9b2: shr r11, 0x17
    r11 = t201;

    // 0x180f5e9b6: add r11d, eax
    r11 = t202;

    // 0x180f5e9c3: sete r13b
    r13 = t203;

    // 0x180f5e9c7: and r13d, eax
    r13 = t204;

    // 0x180f5e9ca: or r14d, r12d
    r14 = t205;

    // 0x180f5e9d5: seta r12b
    r12 = t206;

    // 0x180f5e9d9: add r11d, edx
    r11 = t202;

    // 0x180f5e9dc: sub r11d, r12d
    r11 = t207;

    // 0x180f5e9df: mov ecx, r11d
    rcx = t207;

    // 0x180f5e9e7: and ecx, eax
    rcx = t208;

    // 0x180f5e9e9: sub edx, r12d
    rdx = t209;

    // 0x180f5e9f3: and edx, eax
    rdx = t210;

    // 0x180f5e9f9: seta al
    rax = t211;

    // 0x180f5e9fc: or eax, r13d
    rax = t212;

    // 0x180f5ea04: seta cl
    rcx = t213;

    // 0x180f5ea07: add r14d, r12d
    r14 = t214;

    // 0x180f5ea0a: neg r14d
    r14 = t215;

    // 0x180f5ea16: sete dl
    rdx = t216;

    // 0x180f5ea19: and edx, r12d
    rdx = t217;

    // 0x180f5ea1c: or edx, ecx
    rdx = t218;

    // 0x180f5ea2e: add r10d, esi
    r10 = t219;

    // 0x180f5ea31: add r10d, eax
    r10 = t220;

    // 0x180f5ea34: shr r8, 0x3f
    r8 = t221;

    // 0x180f5ea3f: shl r11, 0x17
    r11 = t222;

    // 0x180f5ea43: or r9, r11
    r9 = t223;

    // 0x180f5ea46: sub r10d, edx
    r10 = t224;

    // 0x180f5ea49: mov eax, r10d
    rax = t224;

    // 0x180f5ea4c: shl r10, 0x2e
    r10 = t225;

    // 0x180f5ea5a: and r9, rcx
    r9 = t226;

    // 0x180f5ea5d: or r9, r10
    r9 = t227;

    // 0x180f5ea60: shr eax, 0x11
    rax = t228;

    // 0x180f5ea63: and eax, 1
    rax = t229;

    // 0x180f5ea66: mov r10, qword ptr [rbp - 0x48]
    r10 = v11443;

    // 0x180f5ea6a: shr r10, 0x3f
    r10 = t230;

    // 0x180f5ea6e: xor r10b, r8b
    r10 = v12157;

    // 0x180f5ea74: xor bl, al
    rbx = t231;

    // 0x180f5ea80: mov rsi, r9
    rsi = v12132;

    // 0x180f5ea83: xor rsi, rdx
    rsi = t232;

    // 0x180f5ea86: imul rsi, rdx
    rsi = t233;

    // 0x180f5ea8a: mov rcx, rsi
    rcx = v12191;

    // 0x180f5ea8d: shr rcx, 0x3c
    rcx = t234;

    // 0x180f5ea91: mov r11, rsi
    r11 = v12191;

    // 0x180f5ea94: shr r11, 0x20
    r11 = t235;

    // 0x180f5ea98: shr r11, cl
    r11 = t236;

    // 0x180f5ea9b: and bl, r10b
    rbx = t237;

    // 0x180f5ea9e: xor bl, al
    rbx = t238;

    // 0x180f5eaa0: xor r11, rsi
    r11 = t239;

    // 0x180f5eaa3: imul r11, rdx
    r11 = t240;

    // 0x180f5eab1: mov rdx, r9
    rdx = v12132;

    // 0x180f5eab4: xor rdx, rax
    rdx = t241;

    // 0x180f5eab7: imul rdx, rax
    rdx = t242;

    // 0x180f5eabb: mov rcx, rdx
    rcx = v12256;

    // 0x180f5eabe: shr rcx, 0x3c
    rcx = t243;

    // 0x180f5eac2: mov r14, rdx
    r14 = v12256;

    // 0x180f5eac5: shr r14, 0x20
    r14 = t244;

    // 0x180f5eac9: shr r14, cl
    r14 = t245;

    // 0x180f5eacc: xor r14, rdx
    r14 = t246;

    // 0x180f5eacf: imul r14, rax
    r14 = t247;

    // 0x180f5ead3: xor r14, r11
    r14 = t248;

    // 0x180f5eae0: mov rsi, r9
    rsi = v12132;

    // 0x180f5eae3: xor rsi, rdx
    rsi = t249;

    // 0x180f5eae6: imul rsi, rdx
    rsi = t250;

    // 0x180f5eaea: mov rcx, rsi
    rcx = v12314;

    // 0x180f5eaed: shr rcx, 0x3c
    rcx = t251;

    // 0x180f5eaf1: mov rax, rsi
    rax = v12314;

    // 0x180f5eaf4: shr rax, 0x20
    rax = t252;

    // 0x180f5eaf8: shr rax, cl
    rax = t253;

    // 0x180f5eb05: xor r15, r14
    r15 = t254;

    // 0x180f5eb08: xor rax, rsi
    rax = t255;

    // 0x180f5eb0b: imul rax, rdx
    rax = t256;

    // 0x180f5eb0f: xor rax, r11
    rax = t257;

    // 0x180f5eb1c: xor r9, rdx
    r9 = t258;

    // 0x180f5eb1f: imul r9, rdx
    r9 = t259;

    // 0x180f5eb23: mov rcx, r9
    rcx = v12379;

    // 0x180f5eb26: shr rcx, 0x3c
    rcx = t260;

    // 0x180f5eb2a: mov rsi, r9
    rsi = v12379;

    // 0x180f5eb2d: shr rsi, 0x20
    rsi = t261;

    // 0x180f5eb31: shr rsi, cl
    rsi = t262;

    // 0x180f5eb3e: xor rcx, rax
    rcx = t263;

    // 0x180f5eb41: or rcx, r15
    rcx = t264;

    // 0x180f5eb44: xor rsi, r9
    rsi = t265;

    // 0x180f5eb47: imul rsi, rdx
    rsi = t266;

    // 0x180f5eb4b: xor rsi, r11
    rsi = t267;

    // 0x180f5eb58: xor rax, rsi
    rax = t268;

    // 0x180f5eb5b: or rax, rcx
    rax = t269;

    // 0x180f5eb68: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11327;

    // 0x180f5eb73: not bl
    rbx = t270;

    // 0x180f5eb75: setne al
    rax = t271;

    // 0x180f5eb78: and al, bl
    rax = t272;

    // 0x180f5eb7a: xor r8b, al
    r8 = t273;

    // 0x180f5eb7d: and r8b, r10b
    r8 = t274;

    // 0x180f5eb80: xor r8b, al
    r8 = t275;

    // 0x180f5eb83: movzx eax, r8b
    rax = t276;

    // 0x180f5eb87: mov ebx, eax
    rbx = t276;

    // 0x180f5eb89: or al, cl
    rax = t277;

    // 0x180f5eb8b: movzx eax, al
    rax = t278;

    // 0x180f5eb8e: and eax, 1
    rax = t279;

    // 0x180f5eb91: imul rax, qword ptr [rbp - 0x30]
    rax = t280;

    // 0x180f5eba0: mov rsi, qword ptr [rbp - 0x58]
    rsi = v11189;

    // 0x180f5ebb2: sub rcx, rax
    rcx = t281;

    // 0x180f5ebbf: add rdx, rcx
    rdx = t282;

    // 0x180f5ebc2: add rax, qword ptr [rbp - 0x20]
    rax = t283;

    // 0x180f5ebc6: mov r15, qword ptr [rbp - 0x28]
    r15 = v11252;

    // 0x180f5ebca: imul rdx, r15
    rdx = v12568;

    // 0x180f5ebd9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v11417;

    // 0x180f5ebea: mov rdx, rsi
    rdx = v12533;

    // 0x180f5ebf3: mov rdi, rcx
    rdi = v12596;

    // 0x180f5ebfe: mov rdx, r8
    rdx = v12590;

    // 0x180f5ec1c: mov r12, rcx
    r12 = v12675;

    // 0x180f5ec2c: mov r14, rsi
    r14 = v12533;

    // 0x180f5ec45: mov rdi, rax
    rdi = v12713;

    // 0x180f5ec48: xor rdi, rsi
    rdi = v12720;

    // 0x180f5ec4f: mov rcx, rdi
    rcx = v12731;

    // 0x180f5ec56: mov r8, rdi
    r8 = v12731;

    // 0x180f5ec6d: mov r13, rcx
    r13 = v12762;

    // 0x180f5ec77: mov r11, r8
    r11 = v12779;

    // 0x180f5ec84: mov rdi, rax
    rdi = v12713;

    // 0x180f5ec87: xor rdi, rsi
    rdi = v12785;

    // 0x180f5ec8e: mov rcx, rdi
    rcx = v12796;

    // 0x180f5ec95: mov rdx, rdi
    rdx = v12796;

    // 0x180f5ec9c: shr rdx, cl
    rdx = v12811;

    // 0x180f5eca9: mov r9, rax
    r9 = v12713;

    // 0x180f5ecac: xor r9, r8
    r9 = v12825;

    // 0x180f5ecb3: mov rcx, r9
    rcx = v12836;

    // 0x180f5ecba: mov r10, r9
    r10 = v12836;

    // 0x180f5ecd2: and ebx, 1
    rbx = t284;

    // 0x180f5ecd9: imul r12, r15
    r12 = v12683;

    // 0x180f5ece4: imul r13, r15
    r13 = v12770;

    // 0x180f5ecf2: mov r12, r14
    r12 = v12694;

    // 0x180f5ed24: mov r8, rax
    r8 = v12713;

    // 0x180f5ed27: xor r8, rsi
    r8 = v13002;

    // 0x180f5ed2e: mov rcx, r8
    rcx = v13013;

    // 0x180f5ed35: mov r9, r8
    r9 = v13013;

    // 0x180f5ed5f: or rdi, rcx
    rdi = v13062;

    // 0x180f5ed70: xor rax, rdi
    rax = v13096;

    // 0x180f5ed77: mov rcx, rax
    rcx = v13105;

    // 0x180f5ed7e: mov r8, rax
    r8 = v13105;

    // 0x180f5edba: mov rdx, r11
    rdx = v12959;

    // 0x180f5edd2: mov rbx, qword ptr [rbp - 0x98]
    rbx = v12590;

    // 0x180f5ee2f: mov rsi, rdx
    rsi = v13190;

    // 0x180f5ee32: sub rsi, rdi
    rsi = v13354;

    // 0x180f5ee69: mov r12, r14
    r12 = v13410;

    // 0x180f5ee6c: xor r12, rdx
    r12 = v13417;

    // 0x180f5ee73: mov rcx, r12
    rcx = v13428;

    // 0x180f5ee7a: mov r10, r12
    r10 = v13428;

    // 0x180f5ee8e: mov r15, r14
    r15 = v13410;

    // 0x180f5ee91: xor r15, r13
    r15 = v13457;

    // 0x180f5ee98: mov rcx, r15
    rcx = v13468;

    // 0x180f5ee9f: mov rax, r15
    rax = v13468;

    // 0x180f5eec7: mov r12, rcx
    r12 = v13528;

    // 0x180f5eedb: mov r10, r14
    r10 = v13410;

    // 0x180f5eede: xor r10, rdx
    r10 = v13548;

    // 0x180f5eee5: mov rcx, r10
    rcx = v13559;

    // 0x180f5eeec: mov r15, r10
    r15 = v13559;

    // 0x180f5ef0d: mov r15, rcx
    r15 = v13608;

    // 0x180f5ef21: xor r14, rdx
    r14 = v13628;

    // 0x180f5ef28: mov rcx, r14
    rcx = v13637;

    // 0x180f5ef2f: mov r10, r14
    r10 = v13637;

    // 0x180f5ef64: mov rax, r15
    rax = v13615;

    // 0x180f5ef80: sub rsi, r11
    rsi = v13356;

    // 0x180f5ef90: add r11, rdi
    r11 = v13205;

    // 0x180f5efa1: mov r8, qword ptr [rbp - 0x20]
    r8 = v11193;

    // 0x180f5efa5: mov rdi, r8
    rdi = v13808;

    // 0x180f5efaf: mov rcx, rdi
    rcx = v13819;

    // 0x180f5efb6: mov rdx, rdi
    rdx = v13819;

    // 0x180f5efc0: add r11, rsi
    r11 = v13802;

    // 0x180f5efd4: mov rsi, r8
    rsi = v13808;

    // 0x180f5efd7: mov r9, r8
    r9 = v13808;

    // 0x180f5efe1: mov rcx, rsi
    rcx = v13880;

    // 0x180f5efe8: mov rdi, rsi
    rdi = v13880;

    // 0x180f5f01a: mov rcx, r8
    rcx = v13945;

    // 0x180f5f021: mov rdi, r8
    rdi = v13945;

    // 0x180f5f03f: mov r8, r9
    r8 = v13871;

    // 0x180f5f049: mov rcx, r8
    rcx = v14003;

    // 0x180f5f050: mov r9, r8
    r9 = v14003;

    // 0x180f5f093: mov rdi, r11
    rdi = v13848;

    // 0x180f5f099: mov r14, rdi
    r14 = v14111;

    // 0x180f5f0a0: sub rdi, r14
    rdi = v14111;

    // 0x180f5f0ad: add rdx, rdi
    rdx = v14133;

    // 0x180f5f0c7: mov rax, qword ptr [rbp - 0x38]
    rax = v12888;

    // 0x180f5f0cb: or rax, rcx
    rax = v14179;

    // 0x180f5f0d2: imul rdx, rax
    rdx = t285;

    // 0x180f5f0d6: sub rdi, rdx
    rdi = t286;

    // 0x180f5f0e3: mov r9, rbx
    r9 = v13211;

    // 0x180f5f0e6: xor r9, rax
    r9 = v14211;

    // 0x180f5f0ed: mov rcx, r9
    rcx = v14222;

    // 0x180f5f0f4: mov r8, r9
    r8 = v14222;

    // 0x180f5f108: add rsi, rdi
    rsi = t287;

    // 0x180f5f11c: mov r9, rbx
    r9 = v13211;

    // 0x180f5f11f: xor r9, rax
    r9 = v14272;

    // 0x180f5f126: mov rcx, r9
    rcx = v14283;

    // 0x180f5f12d: mov rdi, r9
    rdi = v14283;

    // 0x180f5f158: mov r8, rbx
    r8 = v13211;

    // 0x180f5f15b: xor r8, rax
    r8 = v14339;

    // 0x180f5f162: mov rcx, r8
    rcx = v14350;

    // 0x180f5f169: mov r10, r8
    r10 = v14350;

    // 0x180f5f18a: mov r12, qword ptr [rbp - 0x28]
    r12 = v11252;

    // 0x180f5f19e: imul rsi, rcx
    rsi = v14253;

    // 0x180f5f1a5: mov rax, qword ptr [rbp - 0x40]
    rax = v12655;

    // 0x180f5f1b0: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v12906;

    // 0x180f5f1c8: mov r9, rbx
    r9 = v13211;

    // 0x180f5f1cb: xor r9, r8
    r9 = v14460;

    // 0x180f5f1d2: mov rcx, r9
    rcx = v14471;

    // 0x180f5f1d9: mov r10, r9
    r10 = v14471;

    // 0x180f5f1e3: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v12921;

    // 0x180f5f223: mov r8, rbx
    r8 = v13211;

    // 0x180f5f226: xor r8, rax
    r8 = v14561;

    // 0x180f5f22d: mov rcx, r8
    rcx = v14572;

    // 0x180f5f234: mov r9, r8
    r9 = v14572;

    // 0x180f5f248: sub r9, r11
    r9 = v14612;

    // 0x180f5f24b: sub r9, r14
    r9 = v14619;

    // 0x180f5f24e: sub r9, rdx
    r9 = t288;

    // 0x180f5f251: sub r9, rsi
    r9 = t289;

    // 0x180f5f25e: add rax, r9
    rax = t290;

    // 0x180f5f261: add r11, qword ptr [rbp - 0xa8]
    r11 = v11161;

    // 0x180f5f268: add r11, r14
    r11 = v14661;

    // 0x180f5f26b: add r11, rdx
    r11 = t291;

    // 0x180f5f26e: add r11, rsi
    r11 = t292;

    // 0x180f5f27b: add rcx, r11
    rcx = t293;

    // 0x180f5f282: add rcx, rax
    rcx = v14695;

    // 0x180f5f28b: mov r15, qword ptr [rbp - 0x60]
    r15 = v11174;

    // 0x180f5f28f: or eax, r15d
    rax = t294;

    // 0x180f5f292: lea r8d, [rbx + r15]
    r8 = t295;

    // 0x180f5f296: mov esi, r8d
    rsi = t295;

    // 0x180f5f2a5: and esi, edx
    rsi = t296;

    // 0x180f5f2aa: mov rcx, rbx
    rcx = v13211;

    // 0x180f5f2ad: mov rax, rbx
    rax = v13211;

    // 0x180f5f2ba: mov r13, r15
    r13 = v14728;

    // 0x180f5f2bd: shr r13, 0x18
    r13 = t297;

    // 0x180f5f2c1: lea r9d, [rcx + r13]
    r9 = t298;

    // 0x180f5f2c5: or ecx, r13d
    rcx = t299;

    // 0x180f5f2cc: seta bl
    rbx = t300;

    // 0x180f5f2d5: seta r10b
    r10 = t301;

    // 0x180f5f2d9: add r9d, ebx
    r9 = t302;

    // 0x180f5f2dc: mov esi, r9d
    rsi = t302;

    // 0x180f5f2df: and esi, edx
    rsi = t303;

    // 0x180f5f2e1: sub r9d, ecx
    r9 = t304;

    // 0x180f5f2e4: sub r9d, r10d
    r9 = t305;

    // 0x180f5f2e7: and edx, r9d
    rdx = t306;

    // 0x180f5f2ea: shl r9, 0x18
    r9 = t307;

    // 0x180f5f2ee: or r8, r9
    r8 = v14896;

    // 0x180f5f2f1: mov r9, r15
    r9 = v14728;

    // 0x180f5f2f4: shr r9, 0x30
    r9 = t308;

    // 0x180f5f2f8: mov rdi, rax
    rdi = v14779;

    // 0x180f5f302: or r14d, r9d
    r14 = t309;

    // 0x180f5f30a: seta al
    rax = t310;

    // 0x180f5f30d: add r13d, ebx
    r13 = t311;

    // 0x180f5f31a: sete r11b
    r11 = t312;

    // 0x180f5f31e: and r11d, ebx
    r11 = t313;

    // 0x180f5f321: or r11d, eax
    r11 = t314;

    // 0x180f5f328: seta al
    rax = t315;

    // 0x180f5f32b: add ecx, r10d
    rcx = t316;

    // 0x180f5f32e: neg ecx
    rcx = t317;

    // 0x180f5f338: sete dl
    rdx = t318;

    // 0x180f5f33b: and edx, r10d
    rdx = t319;

    // 0x180f5f33e: or edx, eax
    rdx = t320;

    // 0x180f5f340: add edx, r14d
    rdx = t321;

    // 0x180f5f343: add edi, r9d
    rdi = t322;

    // 0x180f5f346: add edi, r11d
    rdi = t323;

    // 0x180f5f349: sub edi, edx
    rdi = t324;

    // 0x180f5f355: and rcx, r8
    rcx = t325;

    // 0x180f5f358: shl rdi, 0x30
    rdi = t326;

    // 0x180f5f35c: or rcx, rdi
    rcx = t327;

    // 0x180f5f35f: mov rbx, qword ptr [rbp - 0x58]
    rbx = v11189;

    // 0x180f5f370: or rdi, r12
    rdi = v14554;

    // 0x180f5f373: sub r15, rcx
    r15 = t328;

    // 0x180f5f37a: add r15, rcx
    r15 = v15115;

    // 0x180f5f38e: mov r10, qword ptr [rbp - 0x50]
    r10 = v11365;

    // 0x180f5f392: sub r10, r13
    r10 = t329;

    // 0x180f5f39f: add r10, rsi
    r10 = t330;

    // 0x180f5f3ad: mov rdx, rax
    rdx = v15217;

    // 0x180f5f3b4: mov rax, qword ptr [rbp - 0xd8]
    rax = v13161;

    // 0x180f5f3bb: or rax, qword ptr [rbp - 0xe0]
    rax = v13062;

    // 0x180f5f3d3: mov r8, qword ptr [rbp - 0x30]
    r8 = v12989;

    // 0x180f5f3d7: or r8, rdx
    r8 = v15224;

    // 0x180f5f3da: or r8, r15
    r8 = v15270;

    // 0x180f5f3dd: mov rdx, qword ptr [rbp - 0x10]
    rdx = v14181;

    // 0x180f5f3e1: or rdx, qword ptr [rbp - 0x18]
    rdx = v15284;

    // 0x180f5f3e5: or rdx, r8
    rdx = t331;

    // 0x180f5f3e8: mov r9, rdx
    r9 = v15293;

    // 0x180f5f3eb: imul r9, r10
    r9 = t332;

    // 0x180f5f3ef: mov r11, qword ptr [rbp - 0x48]
    r11 = v11443;

    // 0x180f5f3f3: sub r11, r9
    r11 = t333;

    // 0x180f5f3f6: sub r11, r13
    r11 = t334;

    // 0x180f5f3f9: add r11, rsi
    r11 = t335;

    // 0x180f5f3fc: mov rax, qword ptr [rbp - 0x90]
    rax = v14417;

    // 0x180f5f403: imul r11, rax
    r11 = v15324;

    // 0x180f5f407: sub r10, r11
    r10 = t336;

    // 0x180f5f40a: sub r10, r9
    r10 = t337;

    // 0x180f5f40d: add r9, r13
    r9 = t338;

    // 0x180f5f410: add r9, r11
    r9 = t339;

    // 0x180f5f41d: add rsi, r9
    rsi = t340;

    // 0x180f5f424: add rsi, r10
    rsi = v15372;

    // 0x180f5f42b: mov r9, qword ptr [rbp - 0x118]
    r9 = v11907;

    // 0x180f5f432: shl r9, 0x17
    r9 = t341;

    // 0x180f5f436: mov rsi, qword ptr [rbp - 0x120]
    rsi = v11759;

    // 0x180f5f43d: or rsi, r9
    rsi = v15405;

    // 0x180f5f440: mov r9, qword ptr [rbp - 0x110]
    r9 = v12033;

    // 0x180f5f447: sub r9d, dword ptr [rbp - 0x84]
    r9 = t342;

    // 0x180f5f44e: shl r9, 0x2e
    r9 = t343;

    // 0x180f5f452: mov r10, r9
    r10 = v15432;

    // 0x180f5f45f: and rsi, r9
    rsi = t344;

    // 0x180f5f462: or rsi, r10
    rsi = t345;

    // 0x180f5f465: mov r10, qword ptr [rbp - 0x68]
    r10 = v11391;

    // 0x180f5f469: sub r10, rsi
    r10 = t346;

    // 0x180f5f46c: mov r9, rdx
    r9 = v15293;

    // 0x180f5f46f: imul r9, r10
    r9 = t347;

    // 0x180f5f473: sub rcx, rsi
    rcx = t348;

    // 0x180f5f476: sub rcx, r9
    rcx = t349;

    // 0x180f5f479: sub r10, r9
    r10 = t350;

    // 0x180f5f47c: add r9, rsi
    r9 = t351;

    // 0x180f5f47f: imul rcx, rax
    rcx = v15481;

    // 0x180f5f483: add r9, rcx
    r9 = t352;

    // 0x180f5f486: sub r10, rcx
    r10 = t353;

    // 0x180f5f48d: add r10, r9
    r10 = v15509;

    // 0x180f5f4a1: mov r10, qword ptr [rbp - 0x128]
    r10 = v11404;

    // 0x180f5f4a8: sub r10, rcx
    r10 = t354;

    // 0x180f5f4b5: add r9, r10
    r9 = t355;

    // 0x180f5f4c5: mov r11, rdx
    r11 = v15293;

    // 0x180f5f4c8: imul r11, r9
    r11 = t356;

    // 0x180f5f4cf: sub r10, r11
    r10 = t357;

    // 0x180f5f4dc: add rbx, r10
    rbx = t358;

    // 0x180f5f4df: sub r9, r11
    r9 = t359;

    // 0x180f5f4e2: add r11, rcx
    r11 = t360;

    // 0x180f5f4e5: imul rbx, rax
    rbx = v15610;

    // 0x180f5f4e9: sub r9, rbx
    r9 = t361;

    // 0x180f5f4ec: add r11, rbx
    r11 = t362;

    // 0x180f5f4f9: add rcx, r11
    rcx = t363;

    // 0x180f5f500: add rcx, r9
    rcx = v15656;

    // 0x180f5f503: mov r10, qword ptr [rbp - 0x130]
    r10 = v11458;

    // 0x180f5f50a: mov r9d, r10d
    r9 = t364;

    // 0x180f5f50d: mov r11, qword ptr [rbp - 0x70]
    r11 = v11430;

    // 0x180f5f511: sub r11, r9
    r11 = t365;

    // 0x180f5f518: add r11, r9
    r11 = v15679;

    // 0x180f5f534: mov r14, r12
    r14 = v14554;

    // 0x180f5f537: or r14, rax
    r14 = v15332;

    // 0x180f5f53a: imul rdi, r14
    rdi = v15723;

    // 0x180f5f546: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v14166;

    // 0x180f5f54d: or rdi, rax
    rdi = v15332;

    // 0x180f5f550: mov r13, qword ptr [rbp - 0x30]
    r13 = v12989;

    // 0x180f5f554: or rdi, r13
    rdi = v15761;

    // 0x180f5f557: or rdi, r12
    rdi = v15770;

    // 0x180f5f55e: or rdi, r15
    rdi = v15784;

    // 0x180f5f561: mov r15, qword ptr [rbp - 0x38]
    r15 = v12888;

    // 0x180f5f565: or r15, qword ptr [rbp - 0x18]
    r15 = v15798;

    // 0x180f5f569: or r15, rdi
    r15 = t366;

    // 0x180f5f56c: mov rdi, r10
    rdi = v15676;

    // 0x180f5f56f: sub rdi, rsi
    rdi = t367;

    // 0x180f5f572: imul r15, rdi
    r15 = t368;

    // 0x180f5f576: add r15, rsi
    r15 = t369;

    // 0x180f5f579: mov rax, qword ptr [rbp - 0x100]
    rax = v13259;

    // 0x180f5f5a6: mov r9, r11
    r9 = v15900;

    // 0x180f5f5ad: or rax, r9
    rax = v15910;

    // 0x180f5f5b0: mov rsi, qword ptr [rbp - 0x98]
    rsi = v12590;

    // 0x180f5f5f3: or rax, r9
    rax = v16024;

    // 0x180f5f5f6: mov r9, qword ptr [rbp - 0x140]
    r9 = v11471;

    // 0x180f5f5fd: sub r9, rax
    r9 = v16038;

    // 0x180f5f604: mov rsi, qword ptr [rbp - 0x40]
    rsi = v12655;

    // 0x180f5f608: sub rsi, rax
    rsi = v16052;

    // 0x180f5f60b: sub rsi, rdx
    rsi = v16054;

    // 0x180f5f61a: sub r9, rdx
    r9 = v16040;

    // 0x180f5f61d: add rdi, rsi
    rdi = v16070;

    // 0x180f5f620: sub r9, rsi
    r9 = v16076;

    // 0x180f5f627: add r9, rdi
    r9 = v16084;

    // 0x180f5f62a: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v13686;

    // 0x180f5f646: mov r10, qword ptr [rbp - 0x108]
    r10 = v12959;

    // 0x180f5f659: mov r12, qword ptr [rbp - 0x148]
    r12 = v11124;

    // 0x180f5f660: mov r11, qword ptr [rbp - 0x28]
    r11 = v14707;

    // 0x180f5f668: mov rdx, qword ptr [rbp - 0x60]
    rdx = v15163;

    // 0x180f5f671: mov rdx, qword ptr [rbp - 0x48]
    rdx = v15384;

    // 0x180f5f67a: mov rdx, qword ptr [rbp - 0x68]
    rdx = v15529;

    // 0x180f5f68b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v15695;

    // 0x180f5f697: mov rcx, qword ptr [rbp - 0x20]
    rcx = v15740;

    // 0x180f5f6cb: add rax, r10
    rax = v16130;

    // 0x180f5f6ef: mov rdx, qword ptr [rbp - 0x10]
    rdx = v14181;

    // 0x180f5f6f3: imul rcx, rdx
    rcx = t370;

    // 0x180f5f6f7: add rdi, rcx
    rdi = t371;

    // 0x180f5f702: or r8, qword ptr [rbp - 0x18]
    r8 = v15277;

    // 0x180f5f710: imul rax, r8
    rax = v16371;

    // 0x180f5f71e: imul rcx, r8
    rcx = v16377;

    // 0x180f5f72f: imul rsi, rdx
    rsi = t372;

    // 0x180f5f733: sub rcx, rsi
    rcx = t373;

    // 0x180f5f740: add rdi, rcx
    rdi = t374;

    // 0x180f5f743: imul rdi, r14
    rdi = v16407;

    // 0x180f5f74e: add rax, rsi
    rax = t375;

    // 0x180f5f751: add rax, rdi
    rax = t376;

    // 0x180f5f75e: add rcx, rax
    rcx = t377;

    // 0x180f5f761: add rcx, r11
    rcx = t378;

    // 0x180f5f76b: pop rbp
    rbp = v11134;

    // 0x180397cce: mov rsp, r12
    rsp = v16154;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v16169;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v16182;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v16195;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v15668;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v10868;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v16219;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v16232;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v15828;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v16104;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10962;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801ddadf: mov r15, r8
    r15 = v16493;

    // 0x1801ddae2: mov r14, rdx
    r14 = v16503;

    // 0x1801ddae5: mov rax, rcx
    rax = v16501;

    // 0x1801ddae8: mov bl, byte ptr [rsp + 0x128]
    rbx = t379;

    // 0x1801ddaef: mov rsi, qword ptr [rsp + 0x120]
    rsi = v14441;

    // 0x1801ddb01: imul r8, rdx
    r8 = t380;

    // 0x1801ddb05: mov rdi, r8
    rdi = v16681;

    // 0x1801ddb08: shr rdi, 0x20
    rdi = t381;

    // 0x1801ddb0c: mov rcx, r8
    rcx = v16681;

    // 0x1801ddb0f: shr rcx, 0x3c
    rcx = t382;

    // 0x1801ddb13: shr rdi, cl
    rdi = t383;

    // 0x1801ddb16: xor rdi, r8
    rdi = t384;

    // 0x1801ddb19: imul rdi, rdx
    rdi = t385;

    // 0x1801ddb1d: xor rdi, r15
    rdi = t386;

    // 0x1801ddb24: or rsi, rax
    rsi = v16673;

    // 0x1801ddb31: lea r13, [rsi + 0x23e0]
    r13 = t387;

    // 0x1801ddb42: imul rax, rdi
    rax = t388;

    // 0x1801ddb50: xor rcx, r15
    rcx = t389;

    // 0x1801ddb53: xor rcx, rax
    rcx = t390;

    // 0x1801ddb60: imul rax, rdi
    rax = t391;

    // 0x1801ddb6b: sub r8, rax
    r8 = t392;

    // 0x1801ddb6e: mov rdx, r13
    rdx = v16756;

    // 0x1801ddb71: call r8
    rsp = 0x7fff001feef8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t393;
    *(uint8_t*)0x7fff001fee4e = t394;
    *(uint8_t*)0x7fff001fee4d = t395;
    *(uint8_t*)0x7fff001fee4c = t396;
    *(uint8_t*)0x7fff001fee4b = t397;
    *(uint8_t*)0x7fff001fee4a = t398;
    *(uint8_t*)0x7fff001fee49 = t399;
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
    *(uint8_t*)0x7fff001fee7f = t400;
    *(uint8_t*)0x7fff001fee7e = t401;
    *(uint8_t*)0x7fff001fee7d = t402;
    *(uint8_t*)0x7fff001fee7c = t403;
    *(uint8_t*)0x7fff001fee7b = t404;
    *(uint8_t*)0x7fff001fee7a = t405;
    *(uint8_t*)0x7fff001fee79 = t406;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t407;
    *(uint8_t*)0x7fff001fee26 = t408;
    *(uint8_t*)0x7fff001fee25 = t409;
    *(uint8_t*)0x7fff001fee24 = t410;
    *(uint8_t*)0x7fff001fee23 = t411;
    *(uint8_t*)0x7fff001fee22 = t412;
    *(uint8_t*)0x7fff001fee21 = t413;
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
    *(uint8_t*)0x7fff001feebf = t414;
    *(uint8_t*)0x7fff001feebe = t415;
    *(uint8_t*)0x7fff001feebd = t416;
    *(uint8_t*)0x7fff001feebc = t417;
    *(uint8_t*)0x7fff001feebb = t418;
    *(uint8_t*)0x7fff001feeba = t419;
    *(uint8_t*)0x7fff001feeb9 = t420;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t421;
    *(uint8_t*)0x7fff001feec6 = t422;
    *(uint8_t*)0x7fff001feec5 = t423;
    *(uint8_t*)0x7fff001feec4 = t424;
    *(uint8_t*)0x7fff001feec3 = t425;
    *(uint8_t*)0x7fff001feec2 = t426;
    *(uint8_t*)0x7fff001feec1 = t427;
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
    *(uint8_t*)0x7fff001feee7 = t428;
    *(uint8_t*)0x7fff001feee6 = t429;
    *(uint8_t*)0x7fff001feee5 = t430;
    *(uint8_t*)0x7fff001feee4 = t431;
    *(uint8_t*)0x7fff001feee3 = t432;
    *(uint8_t*)0x7fff001feee2 = t433;
    *(uint8_t*)0x7fff001feee1 = t434;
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
    *(uint8_t*)0x7fff001feeff = t435;
    *(uint8_t*)0x7fff001feefe = t436;
    *(uint8_t*)0x7fff001feefd = t437;
    *(uint8_t*)0x7fff001feefc = t438;
    *(uint8_t*)0x7fff001feefb = t439;
    *(uint8_t*)0x7fff001feefa = t440;
    *(uint8_t*)0x7fff001feef9 = t441;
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
    *(uint8_t*)0x7fff001fef0f = t442;
    *(uint8_t*)0x7fff001fef0e = t443;
    *(uint8_t*)0x7fff001fef0d = t444;
    *(uint8_t*)0x7fff001fef0c = t445;
    *(uint8_t*)0x7fff001fef0b = t446;
    *(uint8_t*)0x7fff001fef0a = t447;
    *(uint8_t*)0x7fff001fef09 = t448;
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
    *(uint8_t*)0x7fff001fef37 = t449;
    *(uint8_t*)0x7fff001fef36 = t450;
    *(uint8_t*)0x7fff001fef35 = t451;
    *(uint8_t*)0x7fff001fef34 = t452;
    *(uint8_t*)0x7fff001fef33 = t453;
    *(uint8_t*)0x7fff001fef32 = t454;
    *(uint8_t*)0x7fff001fef31 = t455;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t456;
    *(uint8_t*)0x7fff001fef66 = t457;
    *(uint8_t*)0x7fff001fef65 = t458;
    *(uint8_t*)0x7fff001fef64 = t459;
    *(uint8_t*)0x7fff001fef63 = t460;
    *(uint8_t*)0x7fff001fef62 = t461;
    *(uint8_t*)0x7fff001fef61 = t462;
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
    *(uint8_t*)0x7fff001fef7f = t463;
    *(uint8_t*)0x7fff001fef7e = t464;
    *(uint8_t*)0x7fff001fef7d = t465;
    *(uint8_t*)0x7fff001fef7c = t466;
    *(uint8_t*)0x7fff001fef7b = t467;
    *(uint8_t*)0x7fff001fef7a = t468;
    *(uint8_t*)0x7fff001fef79 = t469;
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
    *(uint8_t*)0x7fff001fefbf = t470;
    *(uint8_t*)0x7fff001fefbe = t471;
    *(uint8_t*)0x7fff001fefbd = t472;
    *(uint8_t*)0x7fff001fefbc = t473;
    *(uint8_t*)0x7fff001fefbb = t474;
    *(uint8_t*)0x7fff001fefba = t475;
    *(uint8_t*)0x7fff001fefb9 = t476;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d8f99: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180fd1b37: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180fd1b48: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181261013: push rbp
    *(uint8_t*)0x7fff001fee37 = t470;
    *(uint8_t*)0x7fff001fee36 = t471;
    *(uint8_t*)0x7fff001fee35 = t472;
    *(uint8_t*)0x7fff001fee34 = t473;
    *(uint8_t*)0x7fff001fee33 = t474;
    *(uint8_t*)0x7fff001fee32 = t475;
    *(uint8_t*)0x7fff001fee31 = t476;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181261026: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x60;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x4;
    *(uint64_t*)0x7fff001feca8 = v2792;

    // 0x181261052: cmp r13, rax
    *(bytes<0>*)<sym> = 0x7e132e4d5636510c;

    // 0x1812610fd: mov qword ptr [rbp - 0x148], r14
    *(uint64_t*)0x7fff001fece8 = v2933;

    // 0x181261129: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v2807;

    // 0x181261164: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xd713e07231945803;

    // 0x181261174: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3143;

    // 0x1812611b1: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint8_t*)0x7fff001fec8b = 0x7f;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xb6;
    *(uint64_t*)0x7fff001fec88 = v3206;

    // 0x1812611bc: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v3225;

    // 0x1812611c8: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t477;
    *(uint8_t*)0x7fff001fecc6 = t478;
    *(uint8_t*)0x7fff001fecc5 = t479;
    *(uint8_t*)0x7fff001fecc4 = t480;
    *(uint8_t*)0x7fff001fecc3 = t481;
    *(uint8_t*)0x7fff001fecc2 = t482;
    *(uint8_t*)0x7fff001fecc1 = t483;
    *(uint64_t*)0x7fff001fecc0 = v3238;

    // 0x1812611d4: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t484;
    *(uint8_t*)0x7fff001fecce = t485;
    *(uint8_t*)0x7fff001feccd = t486;
    *(uint8_t*)0x7fff001feccc = t487;
    *(uint8_t*)0x7fff001feccb = t488;
    *(uint8_t*)0x7fff001fecca = t489;
    *(uint8_t*)0x7fff001fecc9 = t490;
    *(uint64_t*)0x7fff001fecc8 = v3251;

    // 0x1812611e3: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t491;
    *(uint8_t*)0x7fff001fed96 = t492;
    *(uint8_t*)0x7fff001fed95 = t493;
    *(uint8_t*)0x7fff001fed94 = t494;
    *(uint8_t*)0x7fff001fed93 = t495;
    *(uint8_t*)0x7fff001fed92 = t496;
    *(uint8_t*)0x7fff001fed91 = t497;
    *(uint64_t*)0x7fff001fed90 = v3264;

    // 0x1812611f2: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t498;
    *(uint8_t*)0x7fff001feca6 = t499;
    *(uint8_t*)0x7fff001feca5 = t500;
    *(uint8_t*)0x7fff001feca4 = t501;
    *(uint8_t*)0x7fff001feca3 = t502;
    *(uint8_t*)0x7fff001feca2 = t503;
    *(uint8_t*)0x7fff001feca1 = t504;
    *(uint64_t*)0x7fff001feca0 = v3277;

    // 0x181261201: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t505;
    *(uint8_t*)0x7fff001fede6 = t506;
    *(uint8_t*)0x7fff001fede5 = t507;
    *(uint8_t*)0x7fff001fede4 = t508;
    *(uint8_t*)0x7fff001fede3 = t509;
    *(uint8_t*)0x7fff001fede2 = t510;
    *(uint8_t*)0x7fff001fede1 = t511;
    *(uint64_t*)0x7fff001fede0 = v3290;

    // 0x18126120d: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t512;
    *(uint8_t*)0x7fff001fec96 = t513;
    *(uint8_t*)0x7fff001fec95 = t514;
    *(uint8_t*)0x7fff001fec94 = t515;
    *(uint8_t*)0x7fff001fec93 = t516;
    *(uint8_t*)0x7fff001fec92 = t517;
    *(uint8_t*)0x7fff001fec91 = t518;
    *(uint64_t*)0x7fff001fec90 = v3303;

    // 0x18126121c: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t519;
    *(uint8_t*)0x7fff001fec9e = t520;
    *(uint8_t*)0x7fff001fec9d = t521;
    *(uint8_t*)0x7fff001fec9c = t522;
    *(uint8_t*)0x7fff001fec9b = t523;
    *(uint8_t*)0x7fff001fec9a = t524;
    *(uint8_t*)0x7fff001fec99 = t525;
    *(uint64_t*)0x7fff001fec98 = v3316;

    // 0x18126122f: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3331;

    // 0x18126123a: mov qword ptr [rsi + r15], rax
    *(uint64_t*)0x7fff001fed50 = v3331;

    // 0x181261284: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v3421;

    // 0x18126128b: movups xmmword ptr [rsi + r15], xmm0
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x1812612aa: mov qword ptr [rdx + r15], rsi
    *(uint64_t*)0x7fff001fed50 = v3464;

    // 0x1812612bb: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x78;
    *(uint8_t*)0x7fff001fecbe = 0x37;
    *(uint8_t*)0x7fff001fecbd = 0xd;
    *(uint8_t*)0x7fff001fecbc = 0x6d;
    *(uint8_t*)0x7fff001fecbb = 0xec;
    *(uint8_t*)0x7fff001fecba = 0xbe;
    *(uint8_t*)0x7fff001fecb9 = 0xfa;
    *(uint64_t*)0x7fff001fecb8 = v3485;

    // 0x1812612c8: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t526;
    *(uint8_t*)0x7fff001fecb6 = t527;
    *(uint8_t*)0x7fff001fecb5 = t528;
    *(uint8_t*)0x7fff001fecb4 = t529;
    *(uint8_t*)0x7fff001fecb3 = t530;
    *(uint8_t*)0x7fff001fecb2 = t531;
    *(uint8_t*)0x7fff001fecb1 = t532;
    *(uint64_t*)0x7fff001fecb0 = v3505;

    // 0x1812612e2: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t533;
    *(uint8_t*)0x7fff001fecd6 = t534;
    *(uint8_t*)0x7fff001fecd5 = t535;
    *(uint8_t*)0x7fff001fecd4 = t536;
    *(uint8_t*)0x7fff001fecd3 = t537;
    *(uint8_t*)0x7fff001fecd2 = t538;
    *(uint8_t*)0x7fff001fecd1 = t539;
    *(uint64_t*)0x7fff001fecd0 = v3534;

    // 0x1812612f6: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2809;

    // 0x18126130e: mov qword ptr [rdx + r15], r10
    *(uint64_t*)0x7fff001fed50 = v2807;

    // 0x181261333: mov qword ptr [rdx + r15], rdi
    *(uint8_t*)0x7fff001fed57 = t484;
    *(uint8_t*)0x7fff001fed56 = t485;
    *(uint8_t*)0x7fff001fed55 = t486;
    *(uint8_t*)0x7fff001fed54 = t487;
    *(uint8_t*)0x7fff001fed53 = t488;
    *(uint8_t*)0x7fff001fed52 = t489;
    *(uint8_t*)0x7fff001fed51 = t490;
    *(uint64_t*)0x7fff001fed50 = v3251;

    // 0x181261358: mov qword ptr [rdx + r15], r9
    *(uint64_t*)0x7fff001fed50 = v3421;

    // 0x1812613ad: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3757;

    // 0x1812613c1: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3786;

    // 0x1812613c8: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t540;
    *(uint8_t*)0x7fff001fecde = t541;
    *(uint8_t*)0x7fff001fecdd = t542;
    *(uint8_t*)0x7fff001fecdc = t543;
    *(uint8_t*)0x7fff001fecdb = t544;
    *(uint8_t*)0x7fff001fecda = t545;
    *(uint8_t*)0x7fff001fecd9 = t546;
    *(uint64_t*)0x7fff001fecd8 = v3805;

    // 0x1812613cf: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v2828;

    // 0x1812613e6: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3847;

    // 0x1812613f3: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x18126140a: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3839;

    // 0x181261414: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3933;

    // 0x18126141a: mov dword ptr [rbp - 0x68], edx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x181261423: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v2673;

    // 0x181261434: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126143c: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181261465: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4067;

    // 0x181261478: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181261494: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812614a2: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812614ef: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4302;

    // 0x1812614fc: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181261509: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126151f: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812615b9: mov qword ptr [rbp - 0x140], r9
    *(uint64_t*)0x7fff001fecf0 = v4507;

    // 0x1812615e5: mov qword ptr [rbp - 0x138], r8
    *(uint64_t*)0x7fff001fecf8 = v4559;

    // 0x18126163a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126166f: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4767;

    // 0x18126168a: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v4829;

    // 0x181261699: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v4856;

    // 0x1812616aa: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xd4589da2eba13e51;

    // 0x1812616bd: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xd4589da2eba13e52;

    // 0x1812616c3: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4902;

    // 0x1812616eb: mov esi, r11d
    *(bytes<0>*)<sym> = t547;

    // 0x1812616f2: sub esi, r9d
    *(bytes<0>*)<sym> = t548;

    // 0x1812616f5: mov edx, r9d
    *(bytes<0>*)<sym> = t549;

    // 0x1812616f8: neg edx
    *(bytes<0>*)<sym> = t550;

    // 0x1812616ff: and edx, ecx
    *(bytes<0>*)<sym> = t551;

    // 0x181261701: and esi, ecx
    *(bytes<0>*)<sym> = t552;

    // 0x18126171a: cmp edx, esi
    *(bytes<0>*)<sym> = t553;

    // 0x181261722: test edx, edx
    *(bytes<0>*)<sym> = v4972;

    // 0x181261727: add ecx, r8d
    *(bytes<0>*)<sym> = t554;

    // 0x18126172c: sub edx, eax
    *(bytes<0>*)<sym> = t555;

    // 0x18126172e: sub edx, ebx
    *(bytes<0>*)<sym> = t556;

    // 0x18126173a: and r12d, r14d
    *(bytes<0>*)<sym> = t557;

    // 0x181261745: add eax, ebx
    *(bytes<0>*)<sym> = t558;

    // 0x181261747: neg eax
    *(bytes<0>*)<sym> = t559;

    // 0x181261749: and eax, r14d
    *(bytes<0>*)<sym> = t560;

    // 0x18126174f: cmp eax, r12d
    *(bytes<0>*)<sym> = t561;

    // 0x181261759: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t562;

    // 0x181261763: mov r13d, r12d
    *(bytes<0>*)<sym> = t563;

    // 0x181261766: and r13d, r8d
    *(bytes<0>*)<sym> = t564;

    // 0x181261769: or r13d, r15d
    *(bytes<0>*)<sym> = t565;

    // 0x181261770: test eax, eax
    *(bytes<0>*)<sym> = v5126;

    // 0x181261778: mov eax, ecx
    *(bytes<0>*)<sym> = t566;

    // 0x18126177a: and eax, ebx
    *(bytes<0>*)<sym> = t567;

    // 0x18126177c: or eax, edx
    *(bytes<0>*)<sym> = t568;

    // 0x18126177e: add eax, r9d
    *(bytes<0>*)<sym> = t569;

    // 0x181261781: mov r9d, r11d
    *(bytes<0>*)<sym> = t570;

    // 0x181261784: sub r9d, eax
    *(bytes<0>*)<sym> = t571;

    // 0x181261787: add r9d, r13d
    *(bytes<0>*)<sym> = t572;

    // 0x1812617b4: xor r9d, r14d
    *(bytes<0>*)<sym> = t573;

    // 0x1812617bb: neg eax
    *(bytes<0>*)<sym> = t574;

    // 0x1812617c2: and eax, ecx
    *(bytes<0>*)<sym> = t575;

    // 0x1812617c4: and edi, ecx
    *(bytes<0>*)<sym> = t576;

    // 0x1812617c6: test eax, eax
    *(bytes<0>*)<sym> = v5336;

    // 0x1812617d5: cmp eax, edi
    *(bytes<0>*)<sym> = t577;

    // 0x1812617e0: add r13d, r11d
    *(bytes<0>*)<sym> = t578;

    // 0x1812617e3: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = t579;

    // 0x1812617f4: movzx eax, cl
    *(bytes<0>*)<sym> = t580;
    *(bytes<0>*)<sym> = t581;

    // 0x181261884: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t582;
    *(uint8_t*)0x7fff001fed0e = t583;
    *(uint8_t*)0x7fff001fed0d = t584;
    *(uint8_t*)0x7fff001fed0c = t585;
    *(uint8_t*)0x7fff001fed0b = t586;
    *(uint8_t*)0x7fff001fed0a = t587;
    *(uint8_t*)0x7fff001fed09 = t588;
    *(uint64_t*)0x7fff001fed08 = v5527;

    // 0x1812618ad: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t589;
    *(uint8_t*)0x7fff001fed06 = t590;
    *(uint8_t*)0x7fff001fed05 = t591;
    *(uint8_t*)0x7fff001fed04 = t592;
    *(uint8_t*)0x7fff001fed03 = t593;
    *(uint8_t*)0x7fff001fed02 = t594;
    *(uint8_t*)0x7fff001fed01 = t595;
    *(uint64_t*)0x7fff001fed00 = v5583;

    // 0x181261902: cmp rdi, rcx
    *(bytes<0>*)<sym> = t596;

    // 0x181261917: mov qword ptr [rsi + rdi], rcx
    *(uint64_t*)0x7fff001fed50 = v5767;

    // 0x181261929: mov qword ptr [rsi + rdi], rcx
    *(uint64_t*)0x7fff001fed50 = v5784;

    // 0x181261935: and ecx, eax
    *(bytes<0>*)<sym> = t597;

    // 0x18126193a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t598;
    *(uint8_t*)0x7fff001fee0e = t599;
    *(uint8_t*)0x7fff001fee0d = t600;
    *(uint8_t*)0x7fff001fee0c = t601;
    *(uint8_t*)0x7fff001fee0b = t602;
    *(uint8_t*)0x7fff001fee0a = t603;
    *(uint8_t*)0x7fff001fee09 = t604;
    *(uint64_t*)0x7fff001fee08 = v5804;

    // 0x1812619dc: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812619e8: cmp dword ptr [rbp - 0x48], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181261a0f: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v5911;

    // 0x181261a1f: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181261a37: cmp dword ptr [rbp - 0x68], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181261a3f: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181261a8f: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181261aa7: cmp dword ptr [rbp - 0x78], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181261ab3: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181261acc: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v6380;

    // 0x181261ae3: mov qword ptr [r12 + rax], r15
    *(uint64_t*)0x7fff001fed50 = v6405;

    // 0x181261b2e: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v6498;

    // 0x181261b43: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x181261b56: cmp edi, eax
    *(bytes<0>*)<sym> = 0x1;

    // 0x181261b5b: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v6535;

    // 0x181261b69: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v6583;

    // 0x181261b78: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v6604;

    // 0x181261b95: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v6637;

    // 0x181261b9e: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181261ba8: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v6674;

    // 0x181261bcb: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181261bd6: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v6744;

    // 0x181261be9: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v6767;

    // 0x181261d0b: mov qword ptr [rbp - 0x118], r12
    *(uint64_t*)0x7fff001fed18 = v7111;

    // 0x181261d37: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v7152;

    // 0x181261d5a: cmp r9d, eax
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x181261d60: mov dword ptr [rbp - 0xac], r9d
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x181261d6d: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v6491;

    // 0x181261d84: cmp eax, edx
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x181261d9e: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x181261db0: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181261dbd: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v7388;

    // 0x181261dc7: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v7401;

    // 0x181261dcd: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181261dd5: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181261df2: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v7470;

    // 0x181261dfb: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v7483;

    // 0x181261e02: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181261e13: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181261e57: mov dword ptr [rbp - 0x90], ecx
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x181261e6b: mov dword ptr [rbp - 0x88], esi
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x1;

    // 0x181261e97: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x1;

    // 0x181261ea0: cmp r13d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181261eb7: cmp edi, eax
    *(bytes<0>*)<sym> = 0xffe20000;

    // 0x181261ed0: cmp dword ptr [rbp - 0xac], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x181261ee6: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181261f04: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181261f1d: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181261f3e: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181261f49: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181262123: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181262199: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18126219f: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812621c2: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812621cd: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812621ec: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v8969;

    // 0x1812622f2: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v9254;

    // 0x181262344: mov qword ptr [r9 + rdx], rcx
    *(uint64_t*)0x7fff001fed50 = v9335;

    // 0x18126234f: mov qword ptr [rcx + rdx], r13
    *(uint64_t*)0x7fff001fed50 = v8976;

    // 0x18126236c: cmp r11, r8
    *(bytes<0>*)<sym> = t605;

    // 0x18126237f: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v9408;

    // 0x1812623b2: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t606;
    *(uint8_t*)0x7fff001fedee = t607;
    *(uint8_t*)0x7fff001feded = t608;
    *(uint8_t*)0x7fff001fedec = t609;
    *(uint8_t*)0x7fff001fedeb = t610;
    *(uint8_t*)0x7fff001fedea = t611;
    *(uint8_t*)0x7fff001fede9 = t612;
    *(uint64_t*)0x7fff001fede8 = v9479;

    // 0x18126240a: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t613;
    *(uint8_t*)0x7fff001fede6 = t614;
    *(uint8_t*)0x7fff001fede5 = t615;
    *(uint8_t*)0x7fff001fede4 = t616;
    *(uint8_t*)0x7fff001fede3 = t617;
    *(uint8_t*)0x7fff001fede2 = t618;
    *(uint8_t*)0x7fff001fede1 = t619;
    *(uint64_t*)0x7fff001fede0 = v9588;

    // 0x181262428: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v9628;

    // 0x18126259b: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x9fbaa701b494f434;

    // 0x181262615: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v10213;

    // 0x18126266d: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v9731;

    // 0x181262696: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fee40 = v10221;

    // 0x18126269a: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t620;
    *(uint8_t*)0x7fff001fee7e = t621;
    *(uint8_t*)0x7fff001fee7d = t622;
    *(uint8_t*)0x7fff001fee7c = t623;
    *(uint8_t*)0x7fff001fee7b = t624;
    *(uint8_t*)0x7fff001fee7a = t625;
    *(uint8_t*)0x7fff001fee79 = t626;
    *(uint64_t*)0x7fff001fee78 = v10376;

    // 0x1812626e2: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v10370;

    // 0x1812626e9: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t627;
    *(uint8_t*)0x7fff001feebe = t628;
    *(uint8_t*)0x7fff001feebd = t629;
    *(uint8_t*)0x7fff001feebc = t630;
    *(uint8_t*)0x7fff001feebb = t631;
    *(uint8_t*)0x7fff001feeba = t632;
    *(uint8_t*)0x7fff001feeb9 = t633;
    *(uint64_t*)0x7fff001feeb8 = v10491;

    // 0x18126271c: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t634;
    *(uint8_t*)0x7fff001feec6 = t635;
    *(uint8_t*)0x7fff001feec5 = t636;
    *(uint8_t*)0x7fff001feec4 = t637;
    *(uint8_t*)0x7fff001feec3 = t638;
    *(uint8_t*)0x7fff001feec2 = t639;
    *(uint8_t*)0x7fff001feec1 = t640;
    *(uint64_t*)0x7fff001feec0 = v10554;

    // 0x181262765: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v10610;

    // 0x181262799: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v10667;

    // 0x181262845: mov qword ptr [r12 + 0xa0], r13
    *(uint8_t*)0x7fff001feee7 = t641;
    *(uint8_t*)0x7fff001feee6 = t642;
    *(uint8_t*)0x7fff001feee5 = t643;
    *(uint8_t*)0x7fff001feee4 = t644;
    *(uint8_t*)0x7fff001feee3 = t645;
    *(uint8_t*)0x7fff001feee2 = t646;
    *(uint8_t*)0x7fff001feee1 = t647;
    *(uint64_t*)0x7fff001feee0 = v10868;

    // 0x181262853: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t648;
    *(uint8_t*)0x7fff001fef0e = t649;
    *(uint8_t*)0x7fff001fef0d = t650;
    *(uint8_t*)0x7fff001fef0c = t651;
    *(uint8_t*)0x7fff001fef0b = t652;
    *(uint8_t*)0x7fff001fef0a = t653;
    *(uint8_t*)0x7fff001fef09 = t654;
    *(uint64_t*)0x7fff001fef08 = v10887;

    // 0x181262870: mov qword ptr [r13 + 0x138], r12
    *(uint8_t*)0x7fff001fef7f = t655;
    *(uint8_t*)0x7fff001fef7e = t656;
    *(uint8_t*)0x7fff001fef7d = t657;
    *(uint8_t*)0x7fff001fef7c = t658;
    *(uint8_t*)0x7fff001fef7b = t659;
    *(uint8_t*)0x7fff001fef7a = t660;
    *(uint8_t*)0x7fff001fef79 = t661;
    *(uint64_t*)0x7fff001fef78 = v10924;

    // 0x18126287e: mov qword ptr [r13 + 0x170], rbx
    *(uint64_t*)0x7fff001fefb0 = v10943;

    // 0x181262888: mov qword ptr [r13 + 0x178], r14
    *(uint8_t*)0x7fff001fefbf = t662;
    *(uint8_t*)0x7fff001fefbe = t663;
    *(uint8_t*)0x7fff001fefbd = t664;
    *(uint8_t*)0x7fff001fefbc = t665;
    *(uint8_t*)0x7fff001fefbb = t666;
    *(uint8_t*)0x7fff001fefba = t667;
    *(uint8_t*)0x7fff001fefb9 = t668;
    *(uint64_t*)0x7fff001fefb8 = v10962;

    // 0x1812628d7: mov qword ptr [r13 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v11047;

    // 0x180f5e78e: push rbp
    *(uint8_t*)0x7fff001fee37 = t669;
    *(uint8_t*)0x7fff001fee36 = t670;
    *(uint8_t*)0x7fff001fee35 = t671;
    *(uint8_t*)0x7fff001fee34 = t672;
    *(uint8_t*)0x7fff001fee33 = t673;
    *(uint8_t*)0x7fff001fee32 = t674;
    *(uint8_t*)0x7fff001fee31 = t675;
    *(uint64_t*)0x7fff001fee30 = v11134;

    // 0x180f5e79d: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xb3;
    *(uint8_t*)0x7fff001fed8e = 0x59;
    *(uint8_t*)0x7fff001fed8d = 0x18;
    *(uint8_t*)0x7fff001fed8c = 0xd4;
    *(uint8_t*)0x7fff001fed8b = 0x1b;
    *(uint8_t*)0x7fff001fed8a = 0x4f;
    *(uint8_t*)0x7fff001fed89 = 0xfd;
    *(uint64_t*)0x7fff001fed88 = v11161;

    // 0x180f5e7a9: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t676;
    *(uint8_t*)0x7fff001fedd6 = t677;
    *(uint8_t*)0x7fff001fedd5 = t678;
    *(uint8_t*)0x7fff001fedd4 = t679;
    *(uint8_t*)0x7fff001fedd3 = t680;
    *(uint8_t*)0x7fff001fedd2 = t681;
    *(uint8_t*)0x7fff001fedd1 = t682;
    *(uint64_t*)0x7fff001fedd0 = v11174;

    // 0x180f5e7cb: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x60;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v11187;

    // 0x180f5e7d5: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v11193;

    // 0x180f5e7e3: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x146992d4c013427;

    // 0x180f5e7f7: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x146992d4c013428;

    // 0x180f5e81f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xfc;
    *(uint8_t*)0x7fff001fedde = 0x6d;
    *(uint8_t*)0x7fff001feddd = 0x79;
    *(uint8_t*)0x7fff001feddc = 0xd6;
    *(uint8_t*)0x7fff001feddb = 0x46;
    *(uint8_t*)0x7fff001fedda = 0x3;
    *(uint8_t*)0x7fff001fedd9 = 0xe0;
    *(uint64_t*)0x7fff001fedd8 = v11189;

    // 0x180f5e842: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v11252;

    // 0x180f5e84d: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t683;
    *(uint8_t*)0x7fff001fedf6 = t684;
    *(uint8_t*)0x7fff001fedf5 = t685;
    *(uint8_t*)0x7fff001fedf4 = t686;
    *(uint8_t*)0x7fff001fedf3 = t687;
    *(uint8_t*)0x7fff001fedf2 = t688;
    *(uint8_t*)0x7fff001fedf1 = t689;
    *(uint64_t*)0x7fff001fedf0 = v11327;

    // 0x180f5e858: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v11308;

    // 0x180f5e865: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t690;
    *(uint8_t*)0x7fff001fede6 = t691;
    *(uint8_t*)0x7fff001fede5 = t692;
    *(uint8_t*)0x7fff001fede4 = t693;
    *(uint8_t*)0x7fff001fede3 = t694;
    *(uint8_t*)0x7fff001fede2 = t695;
    *(uint8_t*)0x7fff001fede1 = t696;
    *(uint64_t*)0x7fff001fede0 = v11365;

    // 0x180f5e86e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x7f;
    *(uint8_t*)0x7fff001fed92 = 0xff;
    *(uint8_t*)0x7fff001fed91 = 0xb6;
    *(uint64_t*)0x7fff001fed90 = v11378;

    // 0x180f5e87a: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t697;
    *(uint8_t*)0x7fff001fedce = t698;
    *(uint8_t*)0x7fff001fedcd = t699;
    *(uint8_t*)0x7fff001fedcc = t700;
    *(uint8_t*)0x7fff001fedcb = t701;
    *(uint8_t*)0x7fff001fedca = t702;
    *(uint8_t*)0x7fff001fedc9 = t703;
    *(uint64_t*)0x7fff001fedc8 = v11391;

    // 0x180f5e886: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t704;
    *(uint8_t*)0x7fff001fed0e = t705;
    *(uint8_t*)0x7fff001fed0d = t706;
    *(uint8_t*)0x7fff001fed0c = t707;
    *(uint8_t*)0x7fff001fed0b = t708;
    *(uint8_t*)0x7fff001fed0a = t709;
    *(uint8_t*)0x7fff001fed09 = t710;
    *(uint64_t*)0x7fff001fed08 = v11404;

    // 0x180f5e895: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v11417;

    // 0x180f5e8a1: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t711;
    *(uint8_t*)0x7fff001fedc6 = t712;
    *(uint8_t*)0x7fff001fedc5 = t713;
    *(uint8_t*)0x7fff001fedc4 = t714;
    *(uint8_t*)0x7fff001fedc3 = t715;
    *(uint8_t*)0x7fff001fedc2 = t716;
    *(uint8_t*)0x7fff001fedc1 = t717;
    *(uint64_t*)0x7fff001fedc0 = v11430;

    // 0x180f5e8ad: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t718;
    *(uint8_t*)0x7fff001fedee = t719;
    *(uint8_t*)0x7fff001feded = t720;
    *(uint8_t*)0x7fff001fedec = t721;
    *(uint8_t*)0x7fff001fedeb = t722;
    *(uint8_t*)0x7fff001fedea = t723;
    *(uint8_t*)0x7fff001fede9 = t724;
    *(uint64_t*)0x7fff001fede8 = v11443;

    // 0x180f5e8c1: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t725;
    *(uint8_t*)0x7fff001fed06 = t726;
    *(uint8_t*)0x7fff001fed05 = t727;
    *(uint8_t*)0x7fff001fed04 = t728;
    *(uint8_t*)0x7fff001fed03 = t729;
    *(uint8_t*)0x7fff001fed02 = t730;
    *(uint8_t*)0x7fff001fed01 = t731;
    *(uint64_t*)0x7fff001fed00 = v11458;

    // 0x180f5e8d0: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v11471;

    // 0x180f5e8e9: lea ecx, [r9 + rax]
    *(bytes<0>*)<sym> = t732;

    // 0x180f5e8ed: or r9d, eax
    *(bytes<0>*)<sym> = t732;

    // 0x180f5e91a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v11551;

    // 0x180f5e930: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v11124;

    // 0x180f5e943: mov r9d, r12d
    *(bytes<0>*)<sym> = t733;

    // 0x180f5e946: and r9d, ecx
    *(bytes<0>*)<sym> = t734;

    // 0x180f5e949: mov r15d, r8d
    *(bytes<0>*)<sym> = t735;

    // 0x180f5e94c: and r15d, ecx
    *(bytes<0>*)<sym> = t736;

    // 0x180f5e94f: lea r13d, [rbx + r8]
    *(bytes<0>*)<sym> = t735;

    // 0x180f5e956: and edi, ecx
    *(bytes<0>*)<sym> = t737;

    // 0x180f5e95a: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f5e960: lea edx, [r14 + r12]
    *(bytes<0>*)<sym> = t733;

    // 0x180f5e969: and r15d, ecx
    *(bytes<0>*)<sym> = t738;

    // 0x180f5e96e: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f5e97a: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f5e989: mov eax, r8d
    *(bytes<0>*)<sym> = t735;

    // 0x180f5e991: lea r9d, [r11 + r13]
    *(bytes<0>*)<sym> = t739;

    // 0x180f5e99d: and r9d, eax
    *(bytes<0>*)<sym> = t740;

    // 0x180f5e9a2: cmp r13d, r9d
    *(bytes<0>*)<sym> = t741;

    // 0x180f5e9a8: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v11759;

    // 0x180f5e9b6: add r11d, eax
    *(bytes<0>*)<sym> = t742;

    // 0x180f5e9bc: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = t743;

    // 0x180f5e9c7: and r13d, eax
    *(bytes<0>*)<sym> = t744;

    // 0x180f5e9ca: or r14d, r12d
    *(bytes<0>*)<sym> = t733;

    // 0x180f5e9d3: cmp ecx, edi
    *(bytes<0>*)<sym> = t745;

    // 0x180f5e9dc: sub r11d, r12d
    *(bytes<0>*)<sym> = t746;

    // 0x180f5e9e7: and ecx, eax
    *(bytes<0>*)<sym> = t747;

    // 0x180f5e9e9: sub edx, r12d
    *(bytes<0>*)<sym> = t748;

    // 0x180f5e9ec: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t749;
    *(uint8_t*)0x7fff001fed1e = t750;
    *(uint8_t*)0x7fff001fed1d = t751;
    *(uint8_t*)0x7fff001fed1c = t752;
    *(uint8_t*)0x7fff001fed1b = t753;
    *(uint8_t*)0x7fff001fed1a = t754;
    *(uint8_t*)0x7fff001fed19 = t755;
    *(uint64_t*)0x7fff001fed18 = v11907;

    // 0x180f5e9f3: and edx, eax
    *(bytes<0>*)<sym> = t756;

    // 0x180f5e9f7: cmp edx, ecx
    *(bytes<0>*)<sym> = t757;

    // 0x180f5e9fc: or eax, r13d
    *(bytes<0>*)<sym> = t758;

    // 0x180f5ea01: cmp edx, r15d
    *(bytes<0>*)<sym> = t759;

    // 0x180f5ea07: add r14d, r12d
    *(bytes<0>*)<sym> = t760;

    // 0x180f5ea0a: neg r14d
    *(bytes<0>*)<sym> = t761;

    // 0x180f5ea0f: test r14d, 0x7fffff
    *(bytes<0>*)<sym> = t762;

    // 0x180f5ea19: and edx, r12d
    *(bytes<0>*)<sym> = t763;

    // 0x180f5ea1c: or edx, ecx
    *(bytes<0>*)<sym> = t764;

    // 0x180f5ea1e: mov dword ptr [rbp - 0x84], edx
    *(uint8_t*)0x7fff001fedaf = t765;
    *(uint8_t*)0x7fff001fedae = t766;
    *(uint8_t*)0x7fff001fedad = t767;
    *(uint8_t*)0x7fff001fedac = t768;
    *(uint32_t*)0x7fff001fedac = v12018;

    // 0x180f5ea27: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v12033;

    // 0x180f5ea2e: add r10d, esi
    *(bytes<0>*)<sym> = t769;

    // 0x180f5ea31: add r10d, eax
    *(bytes<0>*)<sym> = t770;

    // 0x180f5ea46: sub r10d, edx
    *(bytes<0>*)<sym> = t771;

    // 0x180f5ea60: shr eax, 0x11
    *(bytes<0>*)<sym> = t772;

    // 0x180f5ea63: and eax, 1
    *(bytes<0>*)<sym> = t773;

    // 0x180f5eb70: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x180f5eb83: movzx eax, r8b
    *(bytes<0>*)<sym> = t774;
    *(bytes<0>*)<sym> = t775;

    // 0x180f5eb8b: movzx eax, al
    *(bytes<0>*)<sym> = t775;

    // 0x180f5eb8e: and eax, 1
    *(bytes<0>*)<sym> = t776;

    // 0x180f5ec01: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v12590;

    // 0x180f5ec0b: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12655;

    // 0x180f5ecd2: and ebx, 1
    *(bytes<0>*)<sym> = t777;

    // 0x180f5ecd5: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t778;
    *(uint8_t*)0x7fff001fedfe = t779;
    *(uint8_t*)0x7fff001fedfd = t780;
    *(uint8_t*)0x7fff001fedfc = t781;
    *(uint8_t*)0x7fff001fedfb = t782;
    *(uint8_t*)0x7fff001fedfa = t783;
    *(uint8_t*)0x7fff001fedf9 = t784;
    *(uint64_t*)0x7fff001fedf8 = v12888;

    // 0x180f5ecdd: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x2;
    *(uint64_t*)0x7fff001fed78 = v12906;

    // 0x180f5ece8: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x2;
    *(uint64_t*)0x7fff001fed68 = v12921;

    // 0x180f5ecfb: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180f5ed16: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12989;

    // 0x180f5ed56: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v13062;

    // 0x180f5eda2: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v13161;

    // 0x180f5edbd: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x54;
    *(uint8_t*)0x7fff001fed2e = 0xe5;
    *(uint8_t*)0x7fff001fed2d = 0x1f;
    *(uint8_t*)0x7fff001fed2c = 0xbd;
    *(uint8_t*)0x7fff001fed2b = 0x76;
    *(uint8_t*)0x7fff001fed2a = 0xa7;
    *(uint8_t*)0x7fff001fed29 = 0xa8;
    *(uint64_t*)0x7fff001fed28 = v12959;

    // 0x180f5ede3: mov dword ptr [rbp - 0x80], ecx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x7;

    // 0x180f5edf9: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v13259;

    // 0x180f5ee09: cmp eax, r11d
    *(bytes<0>*)<sym> = 0xfffffff9;

    // 0x180f5ee10: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x7;

    // 0x180f5ee27: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = 0x97;
    *(uint8_t*)0x7fff001fedba = 0x81;
    *(uint8_t*)0x7fff001fedb9 = 0x80;
    *(uint32_t*)0x7fff001fedb8 = 0x97818074;

    // 0x180f5ee4c: cmp r10d, 0x1fffa
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f5eeca: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xc1;
    *(uint8_t*)0x7fff001fed46 = 0xe5;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0xf7;
    *(uint8_t*)0x7fff001fed43 = 0xa1;
    *(uint8_t*)0x7fff001fed42 = 0x71;
    *(uint8_t*)0x7fff001fed41 = 0x18;
    *(uint64_t*)0x7fff001fed40 = v13528;

    // 0x180f5ef10: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x5a;
    *(uint8_t*)0x7fff001fed3e = 0x3;
    *(uint8_t*)0x7fff001fed3d = 0x7c;
    *(uint8_t*)0x7fff001fed3c = 0xf;
    *(uint8_t*)0x7fff001fed3b = 0xa1;
    *(uint8_t*)0x7fff001fed3a = 0x89;
    *(uint8_t*)0x7fff001fed39 = 0x2e;
    *(uint64_t*)0x7fff001fed38 = v13608;

    // 0x180f5ef50: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x46;
    *(uint8_t*)0x7fff001fed4e = 0xe;
    *(uint8_t*)0x7fff001fed4d = 0xe5;
    *(uint8_t*)0x7fff001fed4c = 0x4;
    *(uint8_t*)0x7fff001fed4b = 0xf4;
    *(uint8_t*)0x7fff001fed4a = 0xa5;
    *(uint8_t*)0x7fff001fed49 = 0xc3;
    *(uint64_t*)0x7fff001fed48 = v13686;

    // 0x180f5ef61: mov dword ptr [rbp - 0x7c], ecx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint32_t*)0x7fff001fedb4 = 0x1;

    // 0x180f5ef7c: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v13758;

    // 0x180f5f086: mov dword ptr [rbp - 0x74], edx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x180f5f08c: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v14091;

    // 0x180f5f0c0: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v14166;

    // 0x180f5f0ce: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t785;
    *(uint8_t*)0x7fff001fee26 = t786;
    *(uint8_t*)0x7fff001fee25 = t787;
    *(uint8_t*)0x7fff001fee24 = t788;
    *(uint8_t*)0x7fff001fee23 = t782;
    *(uint8_t*)0x7fff001fee22 = t783;
    *(uint8_t*)0x7fff001fee21 = t784;
    *(uint64_t*)0x7fff001fee20 = v14181;

    // 0x180f5f197: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v14417;

    // 0x180f5f1b7: mov qword ptr [rcx + r15], rax
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v14441;

    // 0x180f5f1ee: mov byte ptr [rcx + r15], r13b
    *(uint8_t*)0x7fff001ff028 = 0x1;

    // 0x180f5f20c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4f056682740a5574;

    // 0x180f5f285: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t789;
    *(uint8_t*)0x7fff001fee0e = t790;
    *(uint8_t*)0x7fff001fee0d = t791;
    *(uint8_t*)0x7fff001fee0c = t792;
    *(uint8_t*)0x7fff001fee0b = t793;
    *(uint8_t*)0x7fff001fee0a = t794;
    *(uint8_t*)0x7fff001fee09 = t795;
    *(uint64_t*)0x7fff001fee08 = v14707;

    // 0x180f5f28f: or eax, r15d
    *(bytes<0>*)<sym> = t796;

    // 0x180f5f292: lea r8d, [rbx + r15]
    *(bytes<0>*)<sym> = t796;

    // 0x180f5f2a5: and esi, edx
    *(bytes<0>*)<sym> = t797;

    // 0x180f5f2c1: lea r9d, [rcx + r13]
    *(bytes<0>*)<sym> = t798;

    // 0x180f5f2c5: or ecx, r13d
    *(bytes<0>*)<sym> = t798;

    // 0x180f5f2ca: cmp edi, esi
    *(bytes<0>*)<sym> = t799;

    // 0x180f5f2d2: cmp r8d, esi
    *(bytes<0>*)<sym> = t799;

    // 0x180f5f2d9: add r9d, ebx
    *(bytes<0>*)<sym> = t800;

    // 0x180f5f2df: and esi, edx
    *(bytes<0>*)<sym> = t801;

    // 0x180f5f2e1: sub r9d, ecx
    *(bytes<0>*)<sym> = t802;

    // 0x180f5f2e4: sub r9d, r10d
    *(bytes<0>*)<sym> = t803;

    // 0x180f5f2e7: and edx, r9d
    *(bytes<0>*)<sym> = t804;

    // 0x180f5f302: or r14d, r9d
    *(bytes<0>*)<sym> = t805;

    // 0x180f5f307: cmp r11d, esi
    *(bytes<0>*)<sym> = t806;

    // 0x180f5f30d: add r13d, ebx
    *(bytes<0>*)<sym> = t807;

    // 0x180f5f313: test r13d, 0xffffff
    *(bytes<0>*)<sym> = t808;

    // 0x180f5f31e: and r11d, ebx
    *(bytes<0>*)<sym> = t809;

    // 0x180f5f321: or r11d, eax
    *(bytes<0>*)<sym> = t810;

    // 0x180f5f326: cmp edx, esi
    *(bytes<0>*)<sym> = t811;

    // 0x180f5f32b: add ecx, r10d
    *(bytes<0>*)<sym> = t812;

    // 0x180f5f32e: neg ecx
    *(bytes<0>*)<sym> = t813;

    // 0x180f5f332: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t814;

    // 0x180f5f33b: and edx, r10d
    *(bytes<0>*)<sym> = t815;

    // 0x180f5f33e: or edx, eax
    *(bytes<0>*)<sym> = t816;

    // 0x180f5f340: add edx, r14d
    *(bytes<0>*)<sym> = t817;

    // 0x180f5f343: add edi, r9d
    *(bytes<0>*)<sym> = t805;

    // 0x180f5f346: add edi, r11d
    *(bytes<0>*)<sym> = t818;

    // 0x180f5f349: sub edi, edx
    *(bytes<0>*)<sym> = t819;

    // 0x180f5f37d: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t820;
    *(uint8_t*)0x7fff001fedd6 = t821;
    *(uint8_t*)0x7fff001fedd5 = t822;
    *(uint8_t*)0x7fff001fedd4 = t823;
    *(uint8_t*)0x7fff001fedd3 = t824;
    *(uint8_t*)0x7fff001fedd2 = t825;
    *(uint8_t*)0x7fff001fedd1 = t826;
    *(uint64_t*)0x7fff001fedd0 = v15163;

    // 0x180f5f3b0: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v15217;

    // 0x180f5f3c5: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180f5f427: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t827;
    *(uint8_t*)0x7fff001fedee = t828;
    *(uint8_t*)0x7fff001feded = t829;
    *(uint8_t*)0x7fff001fedec = t830;
    *(uint8_t*)0x7fff001fedeb = t831;
    *(uint8_t*)0x7fff001fedea = t832;
    *(uint8_t*)0x7fff001fede9 = t833;
    *(uint64_t*)0x7fff001fede8 = v15384;

    // 0x180f5f447: sub r9d, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = t834;

    // 0x180f5f490: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t835;
    *(uint8_t*)0x7fff001fedce = t836;
    *(uint8_t*)0x7fff001fedcd = t837;
    *(uint8_t*)0x7fff001fedcc = t838;
    *(uint8_t*)0x7fff001fedcb = t839;
    *(uint8_t*)0x7fff001fedca = t840;
    *(uint8_t*)0x7fff001fedc9 = t841;
    *(uint64_t*)0x7fff001fedc8 = v15529;

    // 0x180f5f50a: mov r9d, r10d
    *(bytes<0>*)<sym> = t842;

    // 0x180f5f51b: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t843;
    *(uint8_t*)0x7fff001fedc6 = t844;
    *(uint8_t*)0x7fff001fedc5 = t845;
    *(uint8_t*)0x7fff001fedc4 = t846;
    *(uint8_t*)0x7fff001fedc3 = t847;
    *(uint8_t*)0x7fff001fedc2 = t848;
    *(uint8_t*)0x7fff001fedc1 = t849;
    *(uint64_t*)0x7fff001fedc0 = v15695;

    // 0x180f5f542: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x60;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x4;
    *(uint64_t*)0x7fff001fee10 = v15740;

    // 0x180f5f591: cmp ebx, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f5f59a: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xfffffff9;

    // 0x180f5f5cc: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f5f664: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t850;
    *(uint8_t*)0x7fff001fee46 = t851;
    *(uint8_t*)0x7fff001fee45 = t852;
    *(uint8_t*)0x7fff001fee44 = t853;
    *(uint8_t*)0x7fff001fee43 = t854;
    *(uint8_t*)0x7fff001fee42 = t855;
    *(uint8_t*)0x7fff001fee41 = t856;
    *(uint64_t*)0x7fff001fee40 = v16156;

    // 0x180f5f66c: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t857;
    *(uint8_t*)0x7fff001fee4e = t858;
    *(uint8_t*)0x7fff001fee4d = t859;
    *(uint8_t*)0x7fff001fee4c = t860;
    *(uint8_t*)0x7fff001fee4b = t861;
    *(uint8_t*)0x7fff001fee4a = t862;
    *(uint8_t*)0x7fff001fee49 = t863;
    *(uint64_t*)0x7fff001fee48 = v16169;

    // 0x180f5f675: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t864;
    *(uint8_t*)0x7fff001fee7e = t865;
    *(uint8_t*)0x7fff001fee7d = t866;
    *(uint8_t*)0x7fff001fee7c = t867;
    *(uint8_t*)0x7fff001fee7b = t868;
    *(uint8_t*)0x7fff001fee7a = t869;
    *(uint8_t*)0x7fff001fee79 = t870;
    *(uint64_t*)0x7fff001fee78 = v16182;

    // 0x180f5f67e: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t871;
    *(uint8_t*)0x7fff001feebe = t872;
    *(uint8_t*)0x7fff001feebd = t873;
    *(uint8_t*)0x7fff001feebc = t874;
    *(uint8_t*)0x7fff001feebb = t875;
    *(uint8_t*)0x7fff001feeba = t876;
    *(uint8_t*)0x7fff001feeb9 = t877;
    *(uint64_t*)0x7fff001feeb8 = v16195;

    // 0x180f5f683: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t878;
    *(uint8_t*)0x7fff001feec6 = t879;
    *(uint8_t*)0x7fff001feec5 = t880;
    *(uint8_t*)0x7fff001feec4 = t881;
    *(uint8_t*)0x7fff001feec3 = t882;
    *(uint8_t*)0x7fff001feec2 = t883;
    *(uint8_t*)0x7fff001feec1 = t884;
    *(uint64_t*)0x7fff001feec0 = v15668;

    // 0x180f5f68f: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t885;
    *(uint8_t*)0x7fff001fef0e = t886;
    *(uint8_t*)0x7fff001fef0d = t887;
    *(uint8_t*)0x7fff001fef0c = t888;
    *(uint8_t*)0x7fff001fef0b = t847;
    *(uint8_t*)0x7fff001fef0a = t848;
    *(uint8_t*)0x7fff001fef09 = t849;
    *(uint64_t*)0x7fff001fef08 = v16219;

    // 0x180f5f69b: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v16232;

    // 0x180f5f6a3: mov qword ptr [r12 + 0x138], r15
    *(uint8_t*)0x7fff001fef7f = t889;
    *(uint8_t*)0x7fff001fef7e = t890;
    *(uint8_t*)0x7fff001fef7d = t891;
    *(uint8_t*)0x7fff001fef7c = t892;
    *(uint8_t*)0x7fff001fef7b = t893;
    *(uint8_t*)0x7fff001fef7a = t894;
    *(uint8_t*)0x7fff001fef79 = t895;
    *(uint64_t*)0x7fff001fef78 = v15828;

    // 0x180f5f6ab: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v16104;

    // 0x180f5f6fa: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t896;
    *(uint8_t*)0x7fff001fefde = t897;
    *(uint8_t*)0x7fff001fefdd = t898;
    *(uint8_t*)0x7fff001fefdc = t899;
    *(uint8_t*)0x7fff001fefdb = t900;
    *(uint8_t*)0x7fff001fefda = t901;
    *(uint8_t*)0x7fff001fefd9 = t902;
    *(uint64_t*)0x7fff001fefd8 = v16345;

    // 0x180397cd1: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x7c;
    *(uint64_t*)0x7fff001fee38 = 0x180397cd6;

    // 0x180397cde: call 0x1801ddacc
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x7c;
    *(uint64_t*)0x7fff001feff8 = 0x180397ce3;

    // 0x1801ddacc: push r15
    *(uint8_t*)0x7fff001feff7 = t903;
    *(uint8_t*)0x7fff001feff6 = t904;
    *(uint8_t*)0x7fff001feff5 = t905;
    *(uint8_t*)0x7fff001feff4 = t906;
    *(uint8_t*)0x7fff001feff3 = t907;
    *(uint8_t*)0x7fff001feff2 = t908;
    *(uint8_t*)0x7fff001feff1 = t909;
    *(uint64_t*)0x7fff001feff0 = v16509;

    // 0x1801ddace: push r14
    *(uint8_t*)0x7fff001fefef = t910;
    *(uint8_t*)0x7fff001fefee = t911;
    *(uint8_t*)0x7fff001fefed = t912;
    *(uint8_t*)0x7fff001fefec = t913;
    *(uint8_t*)0x7fff001fefeb = t914;
    *(uint8_t*)0x7fff001fefea = t915;
    *(uint8_t*)0x7fff001fefe9 = t916;
    *(uint64_t*)0x7fff001fefe8 = v16513;

    // 0x1801ddad0: push r13
    *(uint8_t*)0x7fff001fefe7 = t917;
    *(uint8_t*)0x7fff001fefe6 = t918;
    *(uint8_t*)0x7fff001fefe5 = t919;
    *(uint8_t*)0x7fff001fefe4 = t920;
    *(uint8_t*)0x7fff001fefe3 = t921;
    *(uint8_t*)0x7fff001fefe2 = t922;
    *(uint8_t*)0x7fff001fefe1 = t923;
    *(uint64_t*)0x7fff001fefe0 = v16533;

    // 0x1801ddad2: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v16523;

    // 0x1801ddad4: push rsi
    *(uint8_t*)0x7fff001fefd7 = t924;
    *(uint8_t*)0x7fff001fefd6 = t925;
    *(uint8_t*)0x7fff001fefd5 = t926;
    *(uint8_t*)0x7fff001fefd4 = t927;
    *(uint8_t*)0x7fff001fefd3 = t928;
    *(uint8_t*)0x7fff001fefd2 = t929;
    *(uint8_t*)0x7fff001fefd1 = t930;
    *(uint64_t*)0x7fff001fefd0 = v16529;

    // 0x1801ddad5: push rdi
    *(uint8_t*)0x7fff001fefcf = t931;
    *(uint8_t*)0x7fff001fefce = t932;
    *(uint8_t*)0x7fff001fefcd = t933;
    *(uint8_t*)0x7fff001fefcc = t934;
    *(uint8_t*)0x7fff001fefcb = t935;
    *(uint8_t*)0x7fff001fefca = t936;
    *(uint8_t*)0x7fff001fefc9 = t937;
    *(uint64_t*)0x7fff001fefc8 = v16487;

    // 0x1801ddad6: push rbp
    *(uint8_t*)0x7fff001fefc7 = t938;
    *(uint8_t*)0x7fff001fefc6 = t939;
    *(uint8_t*)0x7fff001fefc5 = t940;
    *(uint8_t*)0x7fff001fefc4 = t941;
    *(uint8_t*)0x7fff001fefc3 = t942;
    *(uint8_t*)0x7fff001fefc2 = t943;
    *(uint8_t*)0x7fff001fefc1 = t944;
    *(uint64_t*)0x7fff001fefc0 = v16543;

    // 0x1801ddad7: push rbx
    *(uint8_t*)0x7fff001fefbf = t945;
    *(uint8_t*)0x7fff001fefbe = t946;
    *(uint8_t*)0x7fff001fefbd = t947;
    *(uint8_t*)0x7fff001fefbc = t948;
    *(uint8_t*)0x7fff001fefbb = t949;
    *(uint8_t*)0x7fff001fefba = t950;
    *(uint8_t*)0x7fff001fefb9 = t951;
    *(uint64_t*)0x7fff001fefb8 = v16521;

    // 0x1801ddb27: mov dword ptr [rsp + 0x40], r9d
    *(uint8_t*)0x7fff001fef43 = t847;
    *(uint8_t*)0x7fff001fef42 = t848;
    *(uint8_t*)0x7fff001fef41 = t849;
    *(uint32_t*)0x7fff001fef40 = v15678;

    // 0x1801ddb2c: mov dword ptr [rsp + 0x7c], r9d
    *(uint8_t*)0x7fff001fef7f = t847;
    *(uint8_t*)0x7fff001fef7e = t848;
    *(uint8_t*)0x7fff001fef7d = t849;
    *(uint8_t*)0x7fff001fef7c = t952;
    *(uint32_t*)0x7fff001fef7c = v15678;

    // 0x1801ddb71: call r8
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x80;
    *(uint8_t*)0x7fff001feefa = 0x1d;
    *(uint8_t*)0x7fff001feef9 = 0xdb;
    *(uint64_t*)0x7fff001feef8 = 0x1801ddb74;

    // 0xa885160234276fcb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0xa885160234276fcd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0xa885160234276fcf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0xa885160234276fd1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0xa885160234276fd3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0xa885160234276fd5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0xa885160234276fd7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0xa885160234276fd9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0xa885160234276fdb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0xa885160234276fdd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0xa885160234276fdf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0xa885160234276fe1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0xa885160234276fe3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0xa885160234276fe5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0xa885160234276fe7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0xa885160234276fe9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0xa885160234276feb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0xa885160234276fed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0xa885160234276fef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;

    // 0xa885160234276ff1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0xa885160234276ff3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0xa885160234276ff5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0xa885160234276ff7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;

    // 0xa885160234276ff9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0xa885160234276ffb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;

    // 0xa885160234276ffd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t978;
    *(uint8_t*)0x0 = t978;

    // 0xa885160234276fff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t979;
    *(uint8_t*)0x0 = t979;

    // 0xa885160234277001: add byte ptr [rax], al
    *(uint8_t*)0x0 = t980;
    *(uint8_t*)0x0 = t980;

    // 0xa885160234277003: add byte ptr [rax], al
    *(uint8_t*)0x0 = t981;
    *(uint8_t*)0x0 = t981;

    // 0xa885160234277005: add byte ptr [rax], al
    *(uint8_t*)0x0 = t982;
    *(uint8_t*)0x0 = t982;

    // 0xa885160234277007: add byte ptr [rax], al
    *(uint8_t*)0x0 = t983;
    *(uint8_t*)0x0 = t983;

    // 0xa885160234277009: add byte ptr [rax], al
    *(uint8_t*)0x0 = t984;
    *(uint8_t*)0x0 = t984;

    // 0xa88516023427700b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t985;
    *(uint8_t*)0x0 = t985;

    // 0xa88516023427700d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t986;
    *(uint8_t*)0x0 = t986;

    // 0xa88516023427700f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t987;
    *(uint8_t*)0x0 = t987;

    // 0xa885160234277011: add byte ptr [rax], al
    *(uint8_t*)0x0 = t988;
    *(uint8_t*)0x0 = t988;

    // 0xa885160234277013: add byte ptr [rax], al
    *(uint8_t*)0x0 = t989;
    *(uint8_t*)0x0 = t989;

    // 0xa885160234277015: add byte ptr [rax], al
    *(uint8_t*)0x0 = t990;
    *(uint8_t*)0x0 = t990;

    // 0xa885160234277017: add byte ptr [rax], al
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;

    // 0xa885160234277019: add byte ptr [rax], al
    *(uint8_t*)0x0 = t992;
    *(uint8_t*)0x0 = t992;

    // 0xa88516023427701b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t993;
    *(uint8_t*)0x0 = t993;
```
