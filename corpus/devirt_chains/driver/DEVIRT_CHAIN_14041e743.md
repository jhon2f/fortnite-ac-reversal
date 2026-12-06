# Devirtualized pseudocode — chain driver_14041e743

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041e743` |
| seed | `0xcb6d11d2b27e7dfe` |
| insns_emulated | `2459` |
| expected_insns | `2398` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14042d5d4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2157 |
| raw mem_writes | 2600 |
| stmts after lifting | 4757 |
| constant-only writes before fold | 2755 |
| constant-only writes after fold  | 2755 |
| byte-stores coalesced | 272 |
| stmts killed by DCE | 2116 |
| CSE duplicate RHS avoided | 45 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff070
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v4101 ^ v4097)
    t2 = (v4103 * v4097)
    t3 = (v4114 >> 0x3c)
    t4 = (v4123 >> 0x20)
    t5 = (v4125 >> (zext<64>(extract<7:0>(v4116)) & 0x3f))
    t6 = (v4141 ^ v4139)
    t7 = (v4143 * v4139)
    t8 = (v4154 >> 0x3c)
    t9 = (v4163 >> 0x20)
   t10 = (v4165 >> (zext<64>(extract<7:0>(v4156)) & 0x3f))
   t11 = (v4132 ^ v4110)
   t12 = (v4179 * v4097)
   t13 = (v4172 ^ v4150)
   t14 = (v4190 * v4139)
   t15 = (v4197 ^ v4186)
   t16 = (v4208 ^ v4201)
   t17 = (v4219 ^ v4217)
   t18 = (v4221 * v4217)
   t19 = (v4232 >> 0x3c)
   t20 = (v4241 >> 0x20)
   t21 = (v4243 >> (zext<64>(extract<7:0>(v4234)) & 0x3f))
   t22 = (v4250 ^ v4228)
   t23 = (v4257 * v4217)
   t24 = (v4264 ^ v4186)
   t25 = (v4275 ^ v4268)
   t26 = (v4286 ^ v4284)
   t27 = (v4288 * v4284)
   t28 = (v4299 >> 0x3c)
   t29 = (v4308 >> 0x20)
   t30 = (v4310 >> (zext<64>(extract<7:0>(v4301)) & 0x3f))
   t31 = (v4277 | v4210)
   t32 = (v4317 ^ v4295)
   t33 = (v4331 * v4284)
   t34 = (v4338 ^ v4186)
   t35 = (v4349 ^ v4342)
   t36 = (v4351 | v4324)
   t37 = concat(0x0, ((v4443 == 1) ? 0x1 : 0x0))
   t38 = (v4099 ^ v4469)
   t39 = (v4471 * v4469)
   t40 = (v4482 >> 0x3c)
   t41 = (v4491 >> 0x20)
   t42 = (v4493 >> (zext<64>(extract<7:0>(v4484)) & 0x3f))
   t43 = (v4500 ^ v4478)
   t44 = (v4507 * v4469)
   t45 = (v4514 ^ v4186)
   t46 = (v4541 + v4533)
   t47 = (v5115 ^ v5111)
   t48 = (v5117 * v5111)
   t49 = (v5128 >> 0x3c)
   t50 = (v5137 >> 0x20)
   t51 = (v5139 >> (zext<64>(extract<7:0>(v5130)) & 0x3f))
   t52 = (v5146 ^ v5124)
   t53 = (v5162 ^ v5160)
   t54 = (v5164 * v5160)
   t55 = (v5175 >> 0x3c)
   t56 = (v5184 >> 0x20)
   t57 = (v5186 >> (zext<64>(extract<7:0>(v5177)) & 0x3f))
   t58 = (v5153 * v5111)
   t59 = (v5193 ^ v5171)
   t60 = (v5204 * v5160)
   t61 = (v5200 ^ v5211)
   t62 = (v5224 ^ v5222)
   t63 = (v5226 * v5222)
   t64 = (v5237 >> 0x3c)
   t65 = (v5246 >> 0x20)
   t66 = (v5248 >> (zext<64>(extract<7:0>(v5239)) & 0x3f))
   t67 = (v5262 ^ v5215)
   t68 = (v5255 ^ v5233)
   t69 = (v5271 * v5222)
   t70 = (v5278 ^ v5211)
   t71 = (v5289 ^ v5282)
   t72 = (v5291 | v5264)
   t73 = (v5307 ^ v5305)
   t74 = (v5309 * v5305)
   t75 = (v5320 >> 0x3c)
   t76 = (v5329 >> 0x20)
   t77 = (v5331 >> (zext<64>(extract<7:0>(v5322)) & 0x3f))
   t78 = (v5338 ^ v5316)
   t79 = (v5345 * v5305)
   t80 = (v5352 ^ v5211)
   t81 = (v5363 ^ v5356)
   t82 = (v5365 | v5298)
   t83 = concat(0x0, ((v5401 == 1) ? 0x1 : 0x0))
   t84 = (v5407 ^ v5405)
   t85 = (v5409 * v5405)
   t86 = (v5420 >> 0x3c)
   t87 = (v5429 >> 0x20)
   t88 = (v5431 >> (zext<64>(extract<7:0>(v5422)) & 0x3f))
   t89 = (v5438 ^ v5416)
   t90 = (v5452 * v5405)
   t91 = (v5459 ^ v5211)
   t92 = (v5502 + v5494)
   t93 = (v5581 & v5577)
   t94 = (v5583 + v5583)
   t95 = (v5577 + v5579)
   t96 = (v5598 - v5590)
   t97 = (v5618 & v5616)
   t98 = (v5606 & v5616)
   t99 = (v5608 & v5616)
  t100 = (v5641 >> 0x25)
  t101 = (v5579 >> 0x24)
  t102 = zext<?>(v5657)
  t103 = concat(0x0, (((~(v5674) & ~(v5678)) == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v5682)
  t105 = zext<?>(v5698)
  t106 = zext<?>(v5707)
  t107 = zext<?>(v5716)
  t108 = (v5717 << 0x25)
  t109 = (v5725 | v5634)
  t110 = concat(extract<63:8>(v5627), 0x1)
  t111 = concat(extract<63:8>(v5627), 0xc5)
  t112 = (v5784 - v5732)
  t113 = (v5800 - v5732)
  t114 = (v5732 + v5796)
  t115 = (v5802 - v5796)
  t116 = (v5786 - v5796)
  t117 = zext<?>(v5890)
  t118 = zext<?>(v5893)
  t119 = zext<?>(v5903)
  t120 = zext<?>(v5906)
  t121 = zext<?>(v5914)
  t122 = zext<?>(v5923)
  t123 = zext<?>(v5932)
  t124 = zext<?>(v5940)
  t125 = zext<?>(v5949)
  t126 = zext<?>(v5952)
  t127 = zext<?>(v5961)
  t128 = (v5969 >> 0x1c)
  t129 = zext<?>(v5978)
  t130 = zext<?>(v5981)
  t131 = (v5989 >> 0x1b)
  t132 = zext<?>(v6000)
  t133 = concat(0x0, (((~(v6017) & ~(v6021)) == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v6050)
  t135 = zext<?>(v6061)
  t136 = zext<?>(v6070)
  t137 = (v6071 << 0x1c)
  t138 = (v5962 | v6081)
  t139 = zext<?>(v6095)
  t140 = zext<?>(v6103)
  t141 = (v6111 >> 0x38)
  t142 = (v6120 >> 0x37)
  t143 = concat(extract<63:8>(v6122), (extract<7:0>(v6122) & 0xfe))
  t144 = zext<?>(v6136)
  t145 = concat(extract<63:8>(v6137), ((v6142 == 1) ? 0x1 : 0x0))
  t146 = concat(0x0, ((((~(v6017) & ~(v6021)) == 1) ? 0x1 : 0x0) & ((v6142 == 1) ? 0x1 : 0x0)))
  t147 = concat(extract<63:8>(v6096), (((~(v6155) & ~(v6159)) == 1) ? 0x1 : 0x0))
  t148 = concat(extract<63:8>(v6096), ((((~(v6155) & ~(v6159)) == 1) ? 0x1 : 0x0) | ((((~(v6017) & ~(v6021)) == 1) ? 0x1 : 0x0) & ((v6142 == 1) ? 0x1 : 0x0))))
  t149 = concat(extract<63:8>(v6096), (((((~(v6155) & ~(v6159)) == 1) ? 0x1 : 0x0) | ((((~(v6017) & ~(v6021)) == 1) ? 0x1 : 0x0) & ((v6142 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6122) & 0xfe)))
  t150 = concat(extract<63:8>(v6113), (extract<7:0>(v6113) + zext<?>(v6179)))
  t151 = (v6210 & v6088)
  t152 = concat(extract<63:8>(v6113), ((extract<7:0>(v6113) + zext<?>(v6179)) - (((((~(v6155) & ~(v6159)) == 1) ? 0x1 : 0x0) | ((((~(v6017) & ~(v6021)) == 1) ? 0x1 : 0x0) & ((v6142 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6122) & 0xfe))))
  t153 = concat(extract<63:8>(v6113), (((extract<7:0>(v6113) + zext<?>(v6179)) - (((((~(v6155) & ~(v6159)) == 1) ? 0x1 : 0x0) | ((((~(v6017) & ~(v6021)) == 1) ? 0x1 : 0x0) & ((v6142 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6122) & 0xfe))) + 0x7f))
  t154 = zext<?>(v6236)
  t155 = (v6237 << 0x38)
  t156 = (v6212 | v6239)
  t157 = concat(extract<63:8>(v6113), 0xc4)
  t158 = concat(extract<63:8>(v6113), 0xc5)
  t159 = (v5991 - v6344)
  t160 = (v6374 + v6344)
  t161 = (v6386 - v6246)
  t162 = (v6396 + v6246)
  t163 = (v6421 - v6419)
  t164 = (v6442 - v6419)
  t165 = (v6419 + v6438)
  t166 = (v6444 - v6438)
  t167 = (v6545 - v6543)
  t168 = (v6555 + v6543)
  t169 = (v6543 - v6580)
  t170 = (v6587 + v6595)
  t171 = (v6609 - v6605)
  t172 = (v6611 - v6580)
  t173 = (v6619 + v6595)
  t174 = (v6597 - v6605)
  t175 = (v6605 + v6580)
  t176 = (v6671 + v6663)
  t177 = (v7983 - v7985)
  t178 = (v7976 + v7987)
  t179 = (v8003 + v7995)
  t180 = (v8040 - v8024)
  t181 = (v8024 + v7985)
  t182 = (v8028 + v8058)
  t183 = (v8032 - v8058)
  t184 = (v8583 ^ v8579)
  t185 = (v8585 * v8579)
  t186 = (v8596 >> 0x3c)
  t187 = (v8605 >> 0x20)
  t188 = (v8607 >> (zext<64>(extract<7:0>(v8598)) & 0x3f))
  t189 = (v8614 ^ v8592)
  t190 = (v8630 ^ v8628)
  t191 = (v8632 * v8628)
  t192 = (v8643 >> 0x3c)
  t193 = (v8652 >> 0x20)
  t194 = (v8654 >> (zext<64>(extract<7:0>(v8645)) & 0x3f))
  t195 = (v8621 * v8579)
  t196 = (v8661 ^ v8639)
  t197 = (v8672 * v8628)
  t198 = (v8679 ^ v8668)
  t199 = (v8690 ^ v8683)
  t200 = concat(0x0, ((v8704 == 1) ? 0x1 : 0x0))
  t201 = (v8721 ^ v8719)
  t202 = (v8723 * v8719)
  t203 = (v8734 >> 0x3c)
  t204 = (v8743 >> 0x20)
  t205 = (v8745 >> (zext<64>(extract<7:0>(v8736)) & 0x3f))
  t206 = (v8752 ^ v8730)
  t207 = (v8759 * v8719)
  t208 = (v8766 ^ v8668)
  t209 = (v8777 ^ v8770)
  t210 = (v8581 ^ v8786)
  t211 = (v8788 * v8786)
  t212 = (v8799 >> 0x3c)
  t213 = (v8808 >> 0x20)
  t214 = (v8810 >> (zext<64>(extract<7:0>(v8801)) & 0x3f))
  t215 = (v8817 ^ v8795)
  t216 = (v8824 * v8786)
  t217 = (v8831 ^ v8668)
  t218 = (v8842 ^ v8835)
  t219 = (v8844 | v8779)
  t220 = (v8699 | v8851)
  t221 = concat(0x0, ((v8870 == 0) ? 0x1 : 0x0))
  t222 = (v9027 ^ v9023)
  t223 = (v9029 * v9023)
  t224 = (v9040 >> 0x3c)
  t225 = (v9049 >> 0x20)
  t226 = (v9051 >> (zext<64>(extract<7:0>(v9042)) & 0x3f))
  t227 = (v9058 ^ v9036)
  t228 = (v9075 * v9023)
  t229 = (v9088 ^ v9086)
  t230 = (v9090 * v9086)
  t231 = (v9101 >> 0x3c)
  t232 = (v9110 >> 0x20)
  t233 = (v9112 >> (zext<64>(extract<7:0>(v9103)) & 0x3f))
  t234 = (v9119 ^ v9097)
  t235 = (v9126 * v9086)
  t236 = (v9082 ^ v9133)
  t237 = (v9146 ^ v9144)
  t238 = (v9148 * v9144)
  t239 = (v9159 >> 0x3c)
  t240 = (v9168 >> 0x20)
  t241 = (v9170 >> (zext<64>(extract<7:0>(v9161)) & 0x3f))
  t242 = (v9184 ^ v9137)
  t243 = (v9177 ^ v9155)
  t244 = (v9193 * v9144)
  t245 = (v9200 ^ v9133)
  t246 = (v9211 ^ v9204)
  t247 = (v9213 | v9186)
  t248 = concat(extract<63:8>(v9264), ((v9269 == 1) ? 0x1 : 0x0))
  t249 = (v9275 ^ v9273)
  t250 = (v9277 * v9273)
  t251 = (v9288 >> 0x3c)
  t252 = (v9297 >> 0x20)
  t253 = (v9299 >> (zext<64>(extract<7:0>(v9290)) & 0x3f))
  t254 = (v9306 ^ v9284)
  t255 = (v9313 * v9273)
  t256 = (v9320 ^ v9133)
  t257 = concat(0x0, ((v9355 == 1) ? 0x1 : 0x0))
  t258 = (v9025 ^ v9361)
  t259 = (v9363 * v9361)
  t260 = (v9374 >> 0x3c)
  t261 = (v9383 >> 0x20)
  t262 = (v9385 >> (zext<64>(extract<7:0>(v9376)) & 0x3f))
  t263 = (v9392 ^ v9370)
  t264 = (v9406 * v9361)
  t265 = (v9413 ^ v9133)
  t266 = (v9450 + v9442)
  t267 = (v9509 - v9511)
  t268 = concat(0x0, ((v9544 == 1) ? 0x1 : 0x0))
  t269 = zext<?>(v9550)
  t270 = (v9569 + v9511)
  t271 = (v9571 + v9562)
  t272 = (v9551 | v9587)
  t273 = zext<?>(v9621)
  t274 = (v9624 - v9622)
  t275 = (v9626 * v9614)
  t276 = (v9634 + v9622)
  t277 = (v9579 >> 0x2e)
  t278 = (v9745 - v9726)
  t279 = (v9747 * v9614)
  t280 = (v9755 + v9726)
  t281 = (v9883 * v9614)
  t282 = (v9885 + v9889)
  t283 = zext<?>(v9956)
  t284 = zext<?>(v9959)
  t285 = (v9960 + v9960)
  t286 = (v9975 + v9657)
  t287 = (v9977 - v9967)
  t288 = (v9997 & v9995)
  t289 = (v9985 & v9995)
  t290 = (v9987 & v9995)
  t291 = (v10020 >> 0x22)
  t292 = (v9657 >> 0x21)
  t293 = zext<?>(v10036)
  t294 = concat(0x0, (((~(v10053) & ~(v10057)) == 1) ? 0x1 : 0x0))
  t295 = zext<?>(v10061)
  t296 = zext<?>(v10177)
  t297 = zext<?>(v10186)
  t298 = zext<?>(v10195)
  t299 = (v10196 << 0x22)
  t300 = (v10204 | v10013)
  t301 = (v10218 - v10211)
  t302 = (v10220 * v9614)
  t303 = (v10228 + v10211)
  t304 = (v10392 + v9417)
  t305 = (v10430 + v10422)
  t306 = zext<?>(v10692)
  t307 = zext<?>(v10843)
  t308 = zext<?>(v10904)
  t309 = zext<?>(v10935)
  t310 = zext<?>(v10966)
  t311 = zext<?>(v11237)
  t312 = zext<?>(v11298)
  t313 = zext<?>(v11389)
  t314 = (v12822 ^ v12818)
  t315 = (v12824 * v12818)
  t316 = (v12835 >> 0x3c)
  t317 = (v12844 >> 0x20)
  t318 = (v12846 >> (zext<64>(extract<7:0>(v12837)) & 0x3f))
  t319 = (v12862 ^ v12860)
  t320 = (v12864 * v12860)
  t321 = (v12875 >> 0x3c)
  t322 = (v12884 >> 0x20)
  t323 = (v12886 >> (zext<64>(extract<7:0>(v12877)) & 0x3f))
  t324 = (v12853 ^ v12831)
  t325 = (v12900 * v12818)
  t326 = (v12893 ^ v12871)
  t327 = (v12911 * v12860)
  t328 = (v12918 ^ v12907)
  t329 = (v12929 ^ v12922)
  t330 = (v12940 ^ v12938)
  t331 = (v12942 * v12938)
  t332 = (v12953 >> 0x3c)
  t333 = (v12962 >> 0x20)
  t334 = (v12964 >> (zext<64>(extract<7:0>(v12955)) & 0x3f))
  t335 = (v12971 ^ v12949)
  t336 = (v12978 * v12938)
  t337 = (v12985 ^ v12907)
  t338 = (v12996 ^ v12989)
  t339 = (v13007 ^ v13005)
  t340 = (v13009 * v13005)
  t341 = (v13020 >> 0x3c)
  t342 = (v13029 >> 0x20)
  t343 = (v13031 >> (zext<64>(extract<7:0>(v13022)) & 0x3f))
  t344 = (v12998 | v12931)
  t345 = (v13038 ^ v13016)
  t346 = (v13052 * v13005)
  t347 = (v13059 ^ v12907)
  t348 = (v13070 ^ v13063)
  t349 = (v13072 | v13045)
  t350 = concat(0x0, ((v13164 == 1) ? 0x1 : 0x0))
  t351 = zext<?>(v13170)
  t352 = (v12820 ^ v13191)
  t353 = (v13193 * v13191)
  t354 = (v13204 >> 0x3c)
  t355 = (v13213 >> 0x20)
  t356 = (v13215 >> (zext<64>(extract<7:0>(v13206)) & 0x3f))
  t357 = (v13222 ^ v13200)
  t358 = (v13229 * v13191)
  t359 = (v13236 ^ v12907)
  t360 = (v13240 - v13247)
  t361 = (v13263 + v13255)
  t362 = (v13265 * v13178)
  t363 = (v13247 + v13486)
  t364 = (v13546 - v13538)
  t365 = (v13765 - v13556)
  t366 = (v13772 - v13571)
  t367 = (v13788 + v13780)
  t368 = (v13802 + v13556)
  t369 = (v13823 - v13815)
  t370 = (v14185 - v13556)
  t371 = (v14192 - v13571)
  t372 = (v14208 - v14107)
  t373 = (v14224 + v14216)
  t374 = (v14234 + v13486)
  t375 = (v14242 + v13802)
  t376 = (v14250 + v14107)
  t377 = (v14266 + v14258)
  t378 = (v14303 & v14299)
  t379 = (v14305 + v14305)
  t380 = (v14299 + v14301)
  t381 = (v14320 - v14312)
  t382 = (v14340 & v14338)
  t383 = (v14328 & v14338)
  t384 = (v14330 & v14338)
  t385 = (v14363 >> 0x25)
  t386 = (v14301 >> 0x24)
  t387 = zext<?>(v14379)
  t388 = concat(0x0, (((~(v14396) & ~(v14400)) == 1) ? 0x1 : 0x0))
  t389 = zext<?>(v14404)
  t390 = zext<?>(v14420)
  t391 = zext<?>(v14429)
  t392 = zext<?>(v14438)
  t393 = (v14439 << 0x25)
  t394 = (v14447 | v14356)
  t395 = concat(extract<63:8>(v14349), 0x0)
  t396 = concat(extract<63:8>(v14349), 0xe6)
  t397 = (v14506 - v14454)
  t398 = (v14516 * v14508)
  t399 = (v14522 - v14454)
  t400 = (v14454 + v14518)
  t401 = (v14524 - v14518)
  t402 = (v14508 - v14518)
  t403 = (v14532 + v14576)
  t404 = (v14548 - v14576)
  t405 = (v14596 + v14580)
  t406 = (v15033 | v15035)
  t407 = -(v15044)
  t408 = (v15060 | v15037)
  t409 = (v15046 * v15067)
  t410 = (v15074 + v15044)
  t411 = (v15086 - v14946)
  t412 = (v15096 + v14946)
  t413 = (v15121 - v15119)
  t414 = (v15131 * v15123)
  t415 = -(v15119)
  t416 = (v15119 + v15138)
  t417 = (v15144 - v15138)
  t418 = (v15168 + v15152)
  t419 = (v15212 * v15067)
  t420 = (v15220 + v12455)
  t421 = -(v15243)
  t422 = (v15247 * v15067)
  t423 = (v15255 + v15243)
  t424 = (v15243 - v15280)
  t425 = (v15287 + v15295)
  t426 = (v14499 * v15297)
  t427 = -(v15305)
  t428 = (v15311 - v15280)
  t429 = (v15319 + v15295)
  t430 = (v15297 - v15305)
  t431 = (v15305 + v15280)
  t432 = (v15339 - v15335)
  t433 = (v15347 + v15335)
  t434 = (v15371 + v15363)
  t435 = (v15373 + v15381)
  t436 = (v15449 * v13171)
  t437 = (v15443 - v15451)
  t438 = (v15463 + v15455)
  t439 = (v15455 - v15473)
  t440 = (v15447 + v15477)
  t441 = (v15507 + v15505)
  t442 = (v15521 + v15451)
  t443 = (v15529 + v15473)
  t444 = (v15545 + v15517)
  t445 = (v15561 + v15553)
  t446 = (v15563 + v14982)
  t447 = extract<63:56>(v2048)
  t448 = extract<55:48>(v2048)
  t449 = extract<47:40>(v2048)
  t450 = extract<39:32>(v2048)
  t451 = extract<31:24>(v2048)
  t452 = extract<23:16>(v2048)
  t453 = extract<15:8>(v2048)
  t454 = extract<63:56>(v2050)
  t455 = extract<55:48>(v2050)
  t456 = extract<47:40>(v2050)
  t457 = extract<39:32>(v2050)
  t458 = extract<31:24>(v2050)
  t459 = extract<23:16>(v2050)
  t460 = extract<15:8>(v2050)
  t461 = extract<63:56>(v2054)
  t462 = extract<55:48>(v2054)
  t463 = extract<47:40>(v2054)
  t464 = extract<39:32>(v2054)
  t465 = extract<31:24>(v2054)
  t466 = extract<23:16>(v2054)
  t467 = extract<15:8>(v2054)
  t468 = extract<63:56>(v2058)
  t469 = extract<55:48>(v2058)
  t470 = extract<47:40>(v2058)
  t471 = extract<39:32>(v2058)
  t472 = extract<31:24>(v2058)
  t473 = extract<23:16>(v2058)
  t474 = extract<15:8>(v2058)
  t475 = extract<63:56>(v2056)
  t476 = extract<55:48>(v2056)
  t477 = extract<47:40>(v2056)
  t478 = extract<39:32>(v2056)
  t479 = extract<31:24>(v2056)
  t480 = extract<23:16>(v2056)
  t481 = extract<15:8>(v2056)
  t482 = extract<63:56>(v2051)
  t483 = extract<55:48>(v2051)
  t484 = extract<47:40>(v2051)
  t485 = extract<39:32>(v2051)
  t486 = extract<31:24>(v2051)
  t487 = extract<23:16>(v2051)
  t488 = extract<15:8>(v2051)
  t489 = extract<63:56>(v2053)
  t490 = extract<55:48>(v2053)
  t491 = extract<47:40>(v2053)
  t492 = extract<39:32>(v2053)
  t493 = extract<31:24>(v2053)
  t494 = extract<23:16>(v2053)
  t495 = extract<15:8>(v2053)
  t496 = extract<63:56>(v2055)
  t497 = extract<55:48>(v2055)
  t498 = extract<47:40>(v2055)
  t499 = extract<39:32>(v2055)
  t500 = extract<31:24>(v2055)
  t501 = extract<23:16>(v2055)
  t502 = extract<15:8>(v2055)
  t503 = extract<63:56>(v2057)
  t504 = extract<55:48>(v2057)
  t505 = extract<47:40>(v2057)
  t506 = extract<39:32>(v2057)
  t507 = extract<31:24>(v2057)
  t508 = extract<23:16>(v2057)
  t509 = extract<15:8>(v2057)
  t510 = extract<63:56>(v2403)
  t511 = extract<55:48>(v2403)
  t512 = extract<47:40>(v2403)
  t513 = extract<39:32>(v2403)
  t514 = extract<31:24>(v2403)
  t515 = extract<23:16>(v2403)
  t516 = extract<15:8>(v2403)
  t517 = extract<63:56>(v2059)
  t518 = extract<55:48>(v2059)
  t519 = extract<47:40>(v2059)
  t520 = extract<39:32>(v2059)
  t521 = extract<31:24>(v2059)
  t522 = extract<23:16>(v2059)
  t523 = extract<15:8>(v2059)
  t524 = extract<63:56>(v2049)
  t525 = extract<55:48>(v2049)
  t526 = extract<47:40>(v2049)
  t527 = extract<39:32>(v2049)
  t528 = extract<31:24>(v2049)
  t529 = extract<23:16>(v2049)
  t530 = extract<15:8>(v2049)
  t531 = extract<63:56>(v3348)
  t532 = extract<55:48>(v3348)
  t533 = extract<47:40>(v3348)
  t534 = extract<39:32>(v3348)
  t535 = extract<31:24>(v3348)
  t536 = extract<23:16>(v3348)
  t537 = extract<15:8>(v3348)
  t538 = extract<63:56>(v3361)
  t539 = extract<55:48>(v3361)
  t540 = extract<47:40>(v3361)
  t541 = extract<39:32>(v3361)
  t542 = extract<31:24>(v3361)
  t543 = extract<23:16>(v3361)
  t544 = extract<15:8>(v3361)
  t545 = extract<63:56>(v3374)
  t546 = extract<55:48>(v3374)
  t547 = extract<47:40>(v3374)
  t548 = extract<39:32>(v3374)
  t549 = extract<31:24>(v3374)
  t550 = extract<23:16>(v3374)
  t551 = extract<15:8>(v3374)
  t552 = extract<63:56>(v3387)
  t553 = extract<55:48>(v3387)
  t554 = extract<47:40>(v3387)
  t555 = extract<39:32>(v3387)
  t556 = extract<31:24>(v3387)
  t557 = extract<23:16>(v3387)
  t558 = extract<15:8>(v3387)
  t559 = extract<63:56>(v3402)
  t560 = extract<55:48>(v3402)
  t561 = extract<47:40>(v3402)
  t562 = extract<39:32>(v3402)
  t563 = extract<31:24>(v3402)
  t564 = extract<23:16>(v3402)
  t565 = extract<15:8>(v3402)
  t566 = extract<63:56>(v3415)
  t567 = extract<55:48>(v3415)
  t568 = extract<47:40>(v3415)
  t569 = extract<39:32>(v3415)
  t570 = extract<31:24>(v3415)
  t571 = extract<23:16>(v3415)
  t572 = extract<15:8>(v3415)
  t573 = extract<63:56>(v3428)
  t574 = extract<55:48>(v3428)
  t575 = extract<47:40>(v3428)
  t576 = extract<39:32>(v3428)
  t577 = extract<31:24>(v3428)
  t578 = extract<23:16>(v3428)
  t579 = extract<15:8>(v3428)
  t580 = (extract<31:0>(v5650) & 0x57e936c)
  t581 = (v5634 - v5627)
  t582 = (extract<31:0>(v5680) | v5657)
  t583 = (v5627 - v5620)
  t584 = (extract<31:0>(v5643) + zext<?>(v5692))
  t585 = (v5698 - v5682)
  t586 = (v5707 + 0x2bf49b6)
  t587 = extract<31:0>(v5888)
  t588 = (v5890 & 0xfffffff)
  t589 = (v5903 & 0x6dabc65)
  t590 = (v5906 + v5906)
  t591 = (0x6dabc65 + extract<31:0>(v5888))
  t592 = (v5923 & 0xfffffff)
  t593 = -(v5914)
  t594 = extract<31:0>((v5113 + v5941))
  t595 = (v5949 + 0x6dabc65)
  t596 = (v5952 & 0xfffffff)
  t597 = extract<31:0>(v5971)
  t598 = (v5978 & 0xfffffff)
  t599 = (extract<31:0>(v5993) & 0x70412e)
  t600 = (v5961 - v5932)
  t601 = (v5932 - v5893)
  t602 = ((extract<31:0>(v5971) + 0x382097) + zext<?>(v6044))
  t603 = (v6050 - v6000)
  t604 = (v6061 - extract<31:0>(v6023))
  t605 = (v6070 & 0xfffffff)
  t606 = (v6050 & 0xfffffff)
  t607 = (v6000 | extract<31:0>(v6023))
  t608 = (v6095 - v6103)
  t609 = (v6103 - v5981)
  t610 = (((extract<7:0>(v6113) + zext<?>(v6179)) - (((((~(v6155) & ~(v6159)) == 1) ? 0x1 : 0x0) | ((((~(v6017) & ~(v6021)) == 1) ? 0x1 : 0x0) & ((v6142 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6122) & 0xfe))) + 0x7f)
  t611 = zext<?>(v6235)
  t612 = extract<63:56>(v5878)
  t613 = extract<55:48>(v5878)
  t614 = extract<47:40>(v5878)
  t615 = extract<39:32>(v5878)
  t616 = extract<31:24>(v5878)
  t617 = extract<23:16>(v5878)
  t618 = extract<15:8>(v5878)
  t619 = extract<63:56>(v6400)
  t620 = extract<55:48>(v6400)
  t621 = extract<47:40>(v6400)
  t622 = extract<39:32>(v6400)
  t623 = extract<31:24>(v6400)
  t624 = extract<23:16>(v6400)
  t625 = extract<15:8>(v6400)
  t626 = extract<63:56>(v6472)
  t627 = extract<55:48>(v6472)
  t628 = extract<47:40>(v6472)
  t629 = extract<39:32>(v6472)
  t630 = extract<31:24>(v6472)
  t631 = extract<23:16>(v6472)
  t632 = extract<15:8>(v6472)
  t633 = extract<63:56>(v6378)
  t634 = extract<55:48>(v6378)
  t635 = extract<47:40>(v6378)
  t636 = extract<39:32>(v6378)
  t637 = extract<31:24>(v6378)
  t638 = extract<23:16>(v6378)
  t639 = extract<15:8>(v6378)
  t640 = extract<63:56>(v6559)
  t641 = extract<55:48>(v6559)
  t642 = extract<47:40>(v6559)
  t643 = extract<39:32>(v6559)
  t644 = extract<31:24>(v6559)
  t645 = extract<23:16>(v6559)
  t646 = extract<15:8>(v6559)
  t647 = extract<63:56>(v6685)
  t648 = extract<55:48>(v6685)
  t649 = extract<47:40>(v6685)
  t650 = extract<39:32>(v6685)
  t651 = extract<31:24>(v6685)
  t652 = extract<23:16>(v6685)
  t653 = extract<15:8>(v6685)
  t654 = extract<63:56>(v6887)
  t655 = extract<55:48>(v6887)
  t656 = extract<47:40>(v6887)
  t657 = extract<39:32>(v6887)
  t658 = extract<31:24>(v6887)
  t659 = extract<23:16>(v6887)
  t660 = extract<15:8>(v6887)
  t661 = extract<63:56>(v7624)
  t662 = extract<55:48>(v7624)
  t663 = extract<47:40>(v7624)
  t664 = extract<39:32>(v7624)
  t665 = extract<31:24>(v7624)
  t666 = extract<23:16>(v7624)
  t667 = extract<15:8>(v7624)
  t668 = extract<63:56>(v7637)
  t669 = extract<55:48>(v7637)
  t670 = extract<47:40>(v7637)
  t671 = extract<39:32>(v7637)
  t672 = extract<31:24>(v7637)
  t673 = extract<23:16>(v7637)
  t674 = extract<15:8>(v7637)
  t675 = extract<63:56>(v7661)
  t676 = extract<55:48>(v7661)
  t677 = extract<47:40>(v7661)
  t678 = extract<39:32>(v7661)
  t679 = extract<31:24>(v7661)
  t680 = extract<23:16>(v7661)
  t681 = extract<15:8>(v7661)
  t682 = extract<63:56>(v7674)
  t683 = extract<55:48>(v7674)
  t684 = extract<47:40>(v7674)
  t685 = extract<39:32>(v7674)
  t686 = extract<31:24>(v7674)
  t687 = extract<23:16>(v7674)
  t688 = extract<15:8>(v7674)
  t689 = extract<63:56>(v7687)
  t690 = extract<55:48>(v7687)
  t691 = extract<47:40>(v7687)
  t692 = extract<39:32>(v7687)
  t693 = extract<31:24>(v7687)
  t694 = extract<23:16>(v7687)
  t695 = extract<15:8>(v7687)
  t696 = extract<63:56>(v7700)
  t697 = extract<55:48>(v7700)
  t698 = extract<47:40>(v7700)
  t699 = extract<39:32>(v7700)
  t700 = extract<31:24>(v7700)
  t701 = extract<23:16>(v7700)
  t702 = extract<15:8>(v7700)
  t703 = extract<63:56>(v7713)
  t704 = extract<55:48>(v7713)
  t705 = extract<47:40>(v7713)
  t706 = extract<39:32>(v7713)
  t707 = extract<31:24>(v7713)
  t708 = extract<23:16>(v7713)
  t709 = extract<15:8>(v7713)
  t710 = extract<63:56>(v7726)
  t711 = extract<55:48>(v7726)
  t712 = extract<47:40>(v7726)
  t713 = extract<39:32>(v7726)
  t714 = extract<31:24>(v7726)
  t715 = extract<23:16>(v7726)
  t716 = extract<15:8>(v7726)
  t717 = extract<63:56>(v8062)
  t718 = extract<55:48>(v8062)
  t719 = extract<47:40>(v8062)
  t720 = extract<39:32>(v8062)
  t721 = extract<31:24>(v8062)
  t722 = extract<23:16>(v8062)
  t723 = extract<15:8>(v8062)
  t724 = extract<63:56>(v8144)
  t725 = extract<55:48>(v8144)
  t726 = extract<47:40>(v8144)
  t727 = extract<39:32>(v8144)
  t728 = extract<31:24>(v8144)
  t729 = extract<23:16>(v8144)
  t730 = extract<15:8>(v8144)
  t731 = (v9333 - v9340)
  t732 = (extract<31:0>(v9548) & extract<31:0>(v9546))
  t733 = extract<31:0>(v9579)
  t734 = extract<63:56>(v9638)
  t735 = extract<55:48>(v9638)
  t736 = extract<47:40>(v9638)
  t737 = extract<39:32>(v9638)
  t738 = extract<31:24>(v9638)
  t739 = extract<23:16>(v9638)
  t740 = extract<15:8>(v9638)
  t741 = extract<63:56>(v9759)
  t742 = extract<55:48>(v9759)
  t743 = extract<47:40>(v9759)
  t744 = extract<39:32>(v9759)
  t745 = extract<31:24>(v9759)
  t746 = extract<23:16>(v9759)
  t747 = extract<15:8>(v9759)
  t748 = extract<63:56>(v9891)
  t749 = extract<55:48>(v9891)
  t750 = extract<47:40>(v9891)
  t751 = extract<39:32>(v9891)
  t752 = extract<31:24>(v9891)
  t753 = extract<23:16>(v9891)
  t754 = extract<15:8>(v9891)
  t755 = extract<31:0>(v9657)
  t756 = (v9956 & 0xf914ff4b)
  t757 = (extract<31:0>(v10029) & 0x1fd0d36a)
  t758 = (v10013 - v10006)
  t759 = (extract<31:0>(v10059) | v10036)
  t760 = (v10006 - v9999)
  t761 = extract<63:56>(v10092)
  t762 = extract<55:48>(v10092)
  t763 = extract<47:40>(v10092)
  t764 = extract<39:32>(v10092)
  t765 = extract<31:24>(v10092)
  t766 = extract<23:16>(v10092)
  t767 = extract<15:8>(v10092)
  t768 = extract<63:56>(v10105)
  t769 = extract<55:48>(v10105)
  t770 = extract<47:40>(v10105)
  t771 = extract<39:32>(v10105)
  t772 = extract<31:24>(v10105)
  t773 = extract<23:16>(v10105)
  t774 = extract<15:8>(v10105)
  t775 = extract<63:56>(v10129)
  t776 = extract<55:48>(v10129)
  t777 = extract<47:40>(v10129)
  t778 = extract<39:32>(v10129)
  t779 = extract<31:24>(v10129)
  t780 = extract<23:16>(v10129)
  t781 = extract<15:8>(v10129)
  t782 = (extract<31:0>(v10022) + zext<?>(v10071))
  t783 = (v10177 - v10061)
  t784 = (v10186 + 0xfe869b5)
  t785 = extract<63:56>(v10232)
  t786 = extract<55:48>(v10232)
  t787 = extract<47:40>(v10232)
  t788 = extract<39:32>(v10232)
  t789 = extract<31:24>(v10232)
  t790 = extract<23:16>(v10232)
  t791 = extract<15:8>(v10232)
  t792 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v10241, v10242, v10243, v10244, v10245, v10246, v10247, v10248)
  t793 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t794 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t795 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v10145, v10146, v10147, v10148, v10149, v10150, v10151, v10152)
  t796 = concat(v10132, v10133, v10134, v10135, v10136, v10137, v10138, v10139, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t797 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v6481, v6482, v6483, v6484, v6485, v6486, v6487, v6488)
  t798 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v10108, v10109, v10110, v10111, v10112, v10113, v10114, v10115)
  t799 = concat(v10095, v10096, v10097, v10098, v10099, v10100, v10101, v10102, v10082, v10083, v10084, v10085, v10086, v10087, v10088, v10089)
  t800 = extract<63:56>(v10602)
  t801 = extract<55:48>(v10602)
  t802 = extract<47:40>(v10602)
  t803 = extract<39:32>(v10602)
  t804 = extract<31:24>(v10602)
  t805 = extract<23:16>(v10602)
  t806 = extract<15:8>(v10602)
  t807 = extract<63:56>(v12069)
  t808 = extract<55:48>(v12069)
  t809 = extract<47:40>(v12069)
  t810 = extract<39:32>(v12069)
  t811 = extract<31:24>(v12069)
  t812 = extract<23:16>(v12069)
  t813 = extract<15:8>(v12069)
  t814 = extract<63:56>(v12082)
  t815 = extract<55:48>(v12082)
  t816 = extract<47:40>(v12082)
  t817 = extract<39:32>(v12082)
  t818 = extract<31:24>(v12082)
  t819 = extract<23:16>(v12082)
  t820 = extract<15:8>(v12082)
  t821 = extract<63:56>(v12095)
  t822 = extract<55:48>(v12095)
  t823 = extract<47:40>(v12095)
  t824 = extract<39:32>(v12095)
  t825 = extract<31:24>(v12095)
  t826 = extract<23:16>(v12095)
  t827 = extract<15:8>(v12095)
  t828 = extract<63:56>(v12149)
  t829 = extract<55:48>(v12149)
  t830 = extract<47:40>(v12149)
  t831 = extract<39:32>(v12149)
  t832 = extract<31:24>(v12149)
  t833 = extract<23:16>(v12149)
  t834 = extract<15:8>(v12149)
  t835 = (extract<31:0>(v13168) & 0x1)
  t836 = extract<63:56>(v13171)
  t837 = extract<55:48>(v13171)
  t838 = extract<47:40>(v13171)
  t839 = extract<39:32>(v13171)
  t840 = extract<31:24>(v13170)
  t841 = extract<23:16>(v13170)
  t842 = extract<15:8>(v13170)
  t843 = extract<63:56>(v13486)
  t844 = extract<55:48>(v13486)
  t845 = extract<47:40>(v13486)
  t846 = extract<39:32>(v13486)
  t847 = extract<31:24>(v13486)
  t848 = extract<23:16>(v13486)
  t849 = extract<15:8>(v13486)
  t850 = extract<63:56>(v13802)
  t851 = extract<55:48>(v13802)
  t852 = extract<47:40>(v13802)
  t853 = extract<39:32>(v13802)
  t854 = extract<31:24>(v13802)
  t855 = extract<23:16>(v13802)
  t856 = extract<15:8>(v13802)
  t857 = extract<63:56>(v14280)
  t858 = extract<55:48>(v14280)
  t859 = extract<47:40>(v14280)
  t860 = extract<39:32>(v14280)
  t861 = extract<31:24>(v14280)
  t862 = extract<23:16>(v14280)
  t863 = extract<15:8>(v14280)
  t864 = (extract<31:0>(v14372) & 0x57e936c)
  t865 = (v14356 - v14349)
  t866 = (extract<31:0>(v14402) | v14379)
  t867 = (v14349 - v14342)
  t868 = (extract<31:0>(v14365) + zext<?>(v14414))
  t869 = (v14420 - v14404)
  t870 = (v14429 + 0x2bf49b6)
  t871 = extract<63:56>(v14982)
  t872 = extract<55:48>(v14982)
  t873 = extract<47:40>(v14982)
  t874 = extract<39:32>(v14982)
  t875 = extract<31:24>(v14982)
  t876 = extract<23:16>(v14982)
  t877 = extract<15:8>(v14982)
  t878 = extract<63:56>(v14600)
  t879 = extract<55:48>(v14600)
  t880 = extract<47:40>(v14600)
  t881 = extract<39:32>(v14600)
  t882 = extract<31:24>(v14600)
  t883 = extract<23:16>(v14600)
  t884 = extract<15:8>(v14600)
  t885 = extract<63:56>(v15100)
  t886 = extract<55:48>(v15100)
  t887 = extract<47:40>(v15100)
  t888 = extract<39:32>(v15100)
  t889 = extract<31:24>(v15100)
  t890 = extract<23:16>(v15100)
  t891 = extract<15:8>(v15100)
  t892 = extract<63:56>(v15172)
  t893 = extract<55:48>(v15172)
  t894 = extract<47:40>(v15172)
  t895 = extract<39:32>(v15172)
  t896 = extract<31:24>(v15172)
  t897 = extract<23:16>(v15172)
  t898 = extract<15:8>(v15172)
  t899 = extract<63:56>(v15078)
  t900 = extract<55:48>(v15078)
  t901 = extract<47:40>(v15078)
  t902 = extract<39:32>(v15078)
  t903 = extract<31:24>(v15078)
  t904 = extract<23:16>(v15078)
  t905 = extract<15:8>(v15078)
  t906 = extract<63:56>(v15224)
  t907 = extract<55:48>(v15224)
  t908 = extract<47:40>(v15224)
  t909 = extract<39:32>(v15224)
  t910 = extract<31:24>(v15224)
  t911 = extract<23:16>(v15224)
  t912 = extract<15:8>(v15224)
  t913 = extract<63:56>(v15259)
  t914 = extract<55:48>(v15259)
  t915 = extract<47:40>(v15259)
  t916 = extract<39:32>(v15259)
  t917 = extract<31:24>(v15259)
  t918 = extract<23:16>(v15259)
  t919 = extract<15:8>(v15259)
  t920 = extract<63:56>(v15385)
  t921 = extract<55:48>(v15385)
  t922 = extract<47:40>(v15385)
  t923 = extract<39:32>(v15385)
  t924 = extract<31:24>(v15385)
  t925 = extract<23:16>(v15385)
  t926 = extract<15:8>(v15385)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a4133c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e157e7: mov rbp, rsp
    rbp = v2783;

    // 0x140e157f1: mov r13, r12
    r13 = v2673;

    // 0x140e157f4: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140e157fc: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x140e15804: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v2744;

    // 0x140e1588c: imul r8, r11
    r8 = v2952;

    // 0x140e158a0: mov rax, r9
    rax = v2809;

    // 0x140e158a3: xor r9, r8
    r9 = v2980;

    // 0x140e158aa: mov rcx, r9
    rcx = v2991;

    // 0x140e158b1: mov r10, r9
    r10 = v2991;

    // 0x140e158c8: mov r14, rax
    r14 = v2982;

    // 0x140e158cb: xor r14, rbx
    r14 = v3027;

    // 0x140e158d2: mov rcx, r14
    rcx = v3038;

    // 0x140e158d9: mov r9, r14
    r9 = v3038;

    // 0x140e158fb: mov r14, rax
    r14 = v2982;

    // 0x140e158fe: xor r14, rbx
    r14 = v3089;

    // 0x140e15905: mov rcx, r14
    rcx = v3100;

    // 0x140e1590c: mov r15, r14
    r15 = v3100;

    // 0x140e15948: mov r14, rax
    r14 = v2982;

    // 0x140e1594f: xor r14, r10
    r14 = v3177;

    // 0x140e15956: mov rcx, r14
    rcx = v3199;

    // 0x140e1595d: mov r15, r14
    r15 = v3199;

    // 0x140e15992: mov r14, rax
    r14 = v2982;

    // 0x140e15995: xor r14, rbx
    r14 = v3271;

    // 0x140e1599c: mov rcx, r14
    rcx = v3282;

    // 0x140e159a3: mov r15, r14
    r15 = v3282;

    // 0x140e159c7: mov r15, r13
    r15 = v2805;

    // 0x140e159ca: mov rax, qword ptr [r13 + 8]
    rax = v2048;

    // 0x140e159d2: mov rax, qword ptr [r13 + 0x30]
    rax = v2050;

    // 0x140e159da: mov rbx, qword ptr [r13 + 0x50]
    rbx = v2054;

    // 0x140e159e2: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x140e159f0: mov r14, qword ptr [r13 + 0xc0]
    r14 = v2390;

    // 0x140e159f7: mov rdx, qword ptr [r13 + 0x150]
    rdx = v2403;

    // 0x140e15a05: mov r13, qword ptr [r13 + 0x158]
    r13 = v2059;

    // 0x140e15a13: mov rcx, qword ptr [r15 + 0x170]
    rcx = v2049;

    // 0x140e15a21: mov rcx, qword ptr [r15 + 0x198]
    rcx = v2729;

    // 0x140e15a36: mov r15, qword ptr [r15]
    r15 = v2710;

    // 0x140e15a58: mov r10, qword ptr [rbp - 0x10]
    r10 = v2923;

    // 0x140e15a5c: mov rdi, r10
    rdi = v3491;

    // 0x140e15a6f: imul rbx, r11
    rbx = v3505;

    // 0x140e15a94: mov rdi, r10
    rdi = v3491;

    // 0x140e15aa7: imul rbx, r11
    rbx = v3567;

    // 0x140e15acc: mov rdi, r10
    rdi = v3491;

    // 0x140e15adf: imul rbx, r11
    rbx = v3629;

    // 0x140e15b19: mov r8, rax
    r8 = v3692;

    // 0x140e15b7d: mov rdx, rax
    rdx = v3821;

    // 0x140e15b90: imul r10, r11
    r10 = v3841;

    // 0x140e15b98: imul rax, r11
    rax = v3833;

    // 0x140e15bd3: mov r13, qword ptr [rbp - 0x30]
    r13 = v2883;

    // 0x140e15bdb: sub rax, rdx
    rax = v3923;

    // 0x140e15beb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2853;

    // 0x140e15bf3: add r11, rdx
    r11 = v3933;

    // 0x140e15bf6: add r15, r9
    r15 = v3465;

    // 0x140e15c0f: mov r15, rcx
    r15 = v4005;

    // 0x140e15c54: add rcx, rdx
    rcx = v4066;

    // 0x140e15c68: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3348;

    // 0x140e15c6c: mov rdi, rsi
    rdi = v4099;

    // 0x140e15c6f: xor rdi, rdx
    rdi = t1;

    // 0x140e15c72: imul rdi, rdx
    rdi = t2;

    // 0x140e15c76: mov rcx, rdi
    rcx = v4110;

    // 0x140e15c79: shr rcx, 0x3c
    rcx = t3;

    // 0x140e15c7d: mov rax, rdi
    rax = v4110;

    // 0x140e15c80: shr rax, 0x20
    rax = t4;

    // 0x140e15c84: shr rax, cl
    rax = t5;

    // 0x140e15c91: mov r10, rsi
    r10 = v4099;

    // 0x140e15c94: xor r10, r8
    r10 = t6;

    // 0x140e15c97: imul r10, r8
    r10 = t7;

    // 0x140e15c9b: mov rcx, r10
    rcx = v4150;

    // 0x140e15c9e: shr rcx, 0x3c
    rcx = t8;

    // 0x140e15ca2: mov rbx, r10
    rbx = v4150;

    // 0x140e15ca5: shr rbx, 0x20
    rbx = t9;

    // 0x140e15ca9: shr rbx, cl
    rbx = t10;

    // 0x140e15cac: xor rax, rdi
    rax = t11;

    // 0x140e15caf: imul rax, rdx
    rax = t12;

    // 0x140e15cb3: xor rbx, r10
    rbx = t13;

    // 0x140e15cb6: imul rbx, r8
    rbx = t14;

    // 0x140e15cba: xor rbx, rax
    rbx = t15;

    // 0x140e15cc7: xor rdx, rbx
    rdx = t16;

    // 0x140e15cd4: mov r8, rsi
    r8 = v4099;

    // 0x140e15cd7: xor r8, rdi
    r8 = t17;

    // 0x140e15cda: imul r8, rdi
    r8 = t18;

    // 0x140e15cde: mov rcx, r8
    rcx = v4228;

    // 0x140e15ce1: shr rcx, 0x3c
    rcx = t19;

    // 0x140e15ce5: mov r10, r8
    r10 = v4228;

    // 0x140e15ce8: shr r10, 0x20
    r10 = t20;

    // 0x140e15cec: shr r10, cl
    r10 = t21;

    // 0x140e15cef: xor r10, r8
    r10 = t22;

    // 0x140e15cf2: imul r10, rdi
    r10 = t23;

    // 0x140e15cf6: xor r10, rax
    r10 = t24;

    // 0x140e15d03: xor r8, r10
    r8 = t25;

    // 0x140e15d10: mov r10, rsi
    r10 = v4099;

    // 0x140e15d13: xor r10, rdi
    r10 = t26;

    // 0x140e15d16: imul r10, rdi
    r10 = t27;

    // 0x140e15d1a: mov rcx, r10
    rcx = v4295;

    // 0x140e15d1d: shr rcx, 0x3c
    rcx = t28;

    // 0x140e15d21: mov rbx, r10
    rbx = v4295;

    // 0x140e15d24: shr rbx, 0x20
    rbx = t29;

    // 0x140e15d28: shr rbx, cl
    rbx = t30;

    // 0x140e15d2b: or r8, rdx
    r8 = t31;

    // 0x140e15d2e: xor rbx, r10
    rbx = t32;

    // 0x140e15d31: imul rbx, rdi
    rbx = t33;

    // 0x140e15d35: xor rbx, rax
    rbx = t34;

    // 0x140e15d42: xor rcx, rbx
    rcx = t35;

    // 0x140e15d45: lea rdx, [r11 + rbp]
    rdx = v2795;

    // 0x140e15d72: sub rdi, r9
    rdi = v4411;

    // 0x140e15d83: or rcx, r8
    rcx = t36;

    // 0x140e15d8b: sete cl
    rcx = t37;

    // 0x140e15d91: mov r10, rcx
    r10 = v4449;

    // 0x140e15da2: xor rsi, rdx
    rsi = t38;

    // 0x140e15da5: imul rsi, rdx
    rsi = t39;

    // 0x140e15da9: mov rcx, rsi
    rcx = v4478;

    // 0x140e15dac: shr rcx, 0x3c
    rcx = t40;

    // 0x140e15db0: mov r8, rsi
    r8 = v4478;

    // 0x140e15db3: shr r8, 0x20
    r8 = t41;

    // 0x140e15db7: shr r8, cl
    r8 = t42;

    // 0x140e15dba: xor r8, rsi
    r8 = t43;

    // 0x140e15dbd: imul r8, rdx
    r8 = t44;

    // 0x140e15dc1: xor r8, rax
    r8 = t45;

    // 0x140e15dc4: add r9, rdi
    r9 = v4434;

    // 0x140e15dc7: sub r8, r9
    r8 = v4518;

    // 0x140e15dd4: add rbx, r8
    rbx = t46;

    // 0x140e15de1: mov r11, qword ptr [rbp - 0x58]
    r11 = v2982;

    // 0x140e15de5: mov rax, r11
    rax = v4553;

    // 0x140e15de8: xor rax, rsi
    rax = v4551;

    // 0x140e15def: mov rcx, rax
    rcx = v4564;

    // 0x140e15df6: mov rdx, rax
    rdx = v4564;

    // 0x140e15e0d: mov r14, r11
    r14 = v4553;

    // 0x140e15e10: xor r14, r8
    r14 = v4600;

    // 0x140e15e17: mov rcx, r14
    rcx = v4611;

    // 0x140e15e1e: mov rax, r14
    rax = v4611;

    // 0x140e15e40: mov r8, r11
    r8 = v4553;

    // 0x140e15e43: xor r8, rsi
    r8 = v4662;

    // 0x140e15e4a: mov rcx, r8
    rcx = v4673;

    // 0x140e15e51: mov r14, r8
    r14 = v4673;

    // 0x140e15e68: mov rdx, rcx
    rdx = v4704;

    // 0x140e15e89: mov rsi, rcx
    rsi = v4744;

    // 0x140e15ea7: mov r15, r12
    r15 = v2811;

    // 0x140e15eb1: mov r13, qword ptr [rbp - 0x28]
    r13 = v2853;

    // 0x140e15eb8: add r9, rbx
    r9 = v4764;

    // 0x140e15ec5: sub r8, r9
    r8 = v4824;

    // 0x140e15ec8: mov rbx, r9
    rbx = v4816;

    // 0x140e15ed6: mov rcx, rdx
    rcx = v4711;

    // 0x140e15ee9: mov r14, r11
    r14 = v4553;

    // 0x140e15eec: xor r14, rsi
    r14 = v4864;

    // 0x140e15ef3: mov rcx, r14
    rcx = v4875;

    // 0x140e15efa: mov r12, r14
    r12 = v4875;

    // 0x140e15f04: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3734;

    // 0x140e15f08: mov r9, qword ptr [rbp - 0x18]
    r9 = v3764;

    // 0x140e15f0c: mov r10, qword ptr [rbp - 0x10]
    r10 = v3849;

    // 0x140e15f40: mov r9, rsi
    r9 = v4972;

    // 0x140e15f51: mov rsi, r11
    rsi = v4553;

    // 0x140e15f54: xor rsi, rdx
    rsi = v4992;

    // 0x140e15f5b: mov rcx, rsi
    rcx = v5003;

    // 0x140e15f62: mov r11, rsi
    r11 = v5003;

    // 0x140e15f76: sub r11, rbx
    r11 = v5043;

    // 0x140e15f79: sub r11, r8
    r11 = v5050;

    // 0x140e15f95: add rax, rbx
    rax = v4834;

    // 0x140e15fa2: sub rsi, rax
    rsi = v5101;

    // 0x140e15faf: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3387;

    // 0x140e15fb6: mov rax, r10
    rax = v5113;

    // 0x140e15fb9: xor rax, r14
    rax = t47;

    // 0x140e15fbc: imul rax, r14
    rax = t48;

    // 0x140e15fc0: mov rcx, rax
    rcx = v5124;

    // 0x140e15fc3: shr rcx, 0x3c
    rcx = t49;

    // 0x140e15fc7: mov r11, rax
    r11 = v5124;

    // 0x140e15fca: shr r11, 0x20
    r11 = t50;

    // 0x140e15fce: shr r11, cl
    r11 = t51;

    // 0x140e15fd1: xor r11, rax
    r11 = t52;

    // 0x140e15fde: mov r13, r10
    r13 = v5113;

    // 0x140e15fe1: xor r13, r12
    r13 = t53;

    // 0x140e15fe4: imul r13, r12
    r13 = t54;

    // 0x140e15fe8: mov rcx, r13
    rcx = v5171;

    // 0x140e15feb: shr rcx, 0x3c
    rcx = t55;

    // 0x140e15fef: mov rax, r13
    rax = v5171;

    // 0x140e15ff2: shr rax, 0x20
    rax = t56;

    // 0x140e15ff6: shr rax, cl
    rax = t57;

    // 0x140e15ff9: imul r11, r14
    r11 = t58;

    // 0x140e15ffd: xor rax, r13
    rax = t59;

    // 0x140e16000: imul rax, r12
    rax = t60;

    // 0x140e16004: xor r11, rax
    r11 = t61;

    // 0x140e16011: mov r12, r10
    r12 = v5113;

    // 0x140e16014: xor r12, r14
    r12 = t62;

    // 0x140e16017: imul r12, r14
    r12 = t63;

    // 0x140e1601b: mov rcx, r12
    rcx = v5233;

    // 0x140e1601e: shr rcx, 0x3c
    rcx = t64;

    // 0x140e16022: mov r13, r12
    r13 = v5233;

    // 0x140e16025: shr r13, 0x20
    r13 = t65;

    // 0x140e16029: shr r13, cl
    r13 = t66;

    // 0x140e16036: xor rcx, r11
    rcx = t67;

    // 0x140e16039: xor r13, r12
    r13 = t68;

    // 0x140e1603c: imul r13, r14
    r13 = t69;

    // 0x140e16040: xor r13, rax
    r13 = t70;

    // 0x140e1604d: xor r14, r13
    r14 = t71;

    // 0x140e16050: or r14, rcx
    r14 = t72;

    // 0x140e1605d: mov r12, r10
    r12 = v5113;

    // 0x140e16060: xor r12, r11
    r12 = t73;

    // 0x140e16063: imul r12, r11
    r12 = t74;

    // 0x140e16067: mov rcx, r12
    rcx = v5316;

    // 0x140e1606a: shr rcx, 0x3c
    rcx = t75;

    // 0x140e1606e: mov r13, r12
    r13 = v5316;

    // 0x140e16071: shr r13, 0x20
    r13 = t76;

    // 0x140e16075: shr r13, cl
    r13 = t77;

    // 0x140e16078: xor r13, r12
    r13 = t78;

    // 0x140e1607b: imul r13, r11
    r13 = t79;

    // 0x140e1607f: xor r13, rax
    r13 = t80;

    // 0x140e1608c: xor rcx, r13
    rcx = t81;

    // 0x140e1608f: mov r13, qword ptr [rbp - 0x38]
    r13 = v4005;

    // 0x140e160a4: or rcx, r14
    rcx = t82;

    // 0x140e160a7: sete r9b
    r9 = t83;

    // 0x140e160b5: mov r15, r10
    r15 = v5113;

    // 0x140e160b8: xor r15, r14
    r15 = t84;

    // 0x140e160bb: imul r15, r14
    r15 = t85;

    // 0x140e160bf: mov rcx, r15
    rcx = v5416;

    // 0x140e160c2: shr rcx, 0x3c
    rcx = t86;

    // 0x140e160c6: mov r12, r15
    r12 = v5416;

    // 0x140e160c9: shr r12, 0x20
    r12 = t87;

    // 0x140e160cd: shr r12, cl
    r12 = t88;

    // 0x140e160d3: xor r12, r15
    r12 = t89;

    // 0x140e160d6: imul r12, r14
    r12 = t90;

    // 0x140e160da: xor r12, rax
    r12 = t91;

    // 0x140e160dd: sub r12, rbx
    r12 = v5463;

    // 0x140e160e0: sub r12, r8
    r12 = v5470;

    // 0x140e160e3: sub r12, rdx
    r12 = v5478;

    // 0x140e160e6: sub r12, rsi
    r12 = v5486;

    // 0x140e160f3: add rax, r12
    rax = t92;

    // 0x140e160f6: add rdi, qword ptr [rbp - 0x68]
    rdi = v3969;

    // 0x140e160fa: add rdi, qword ptr [rbp - 0x80]
    rdi = v5512;

    // 0x140e160fe: add rdi, qword ptr [rbp - 0x18]
    rdi = v5520;

    // 0x140e16102: add rdi, rsi
    rdi = v5528;

    // 0x140e16116: add rcx, rax
    rcx = v5546;

    // 0x140e16127: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3361;

    // 0x140e1612b: mov rdx, rdi
    rdx = v5579;

    // 0x140e1612e: and rdx, rcx
    rdx = t93;

    // 0x140e16131: add rdx, rdx
    rdx = t94;

    // 0x140e16134: add rcx, rdi
    rcx = t95;

    // 0x140e16137: mov rax, rcx
    rax = v5598;

    // 0x140e1613a: sub rcx, rdx
    rcx = t96;

    // 0x140e16147: mov rsi, rdi
    rsi = v5579;

    // 0x140e1614a: and rsi, rdx
    rsi = t97;

    // 0x140e1614d: and rax, rdx
    rax = t98;

    // 0x140e16150: and rcx, rdx
    rcx = t99;

    // 0x140e16153: mov rdx, rdi
    rdx = v5579;

    // 0x140e16156: shr rdx, 0x25
    rdx = t100;

    // 0x140e1615a: shr rdi, 0x24
    rdi = t101;

    // 0x140e1615e: and edi, 0x57e936c
    rdi = t102;

    // 0x140e16169: seta bl
    rbx = t103;

    // 0x140e1616c: or ebx, edi
    rbx = t104;

    // 0x140e16171: adc edx, 0
    rdx = t105;

    // 0x140e16174: sub edx, ebx
    rdx = t106;

    // 0x140e16176: add edx, 0x2bf49b6
    rdx = t107;

    // 0x140e1617c: shl rdx, 0x25
    rdx = t108;

    // 0x140e16180: or rdx, rcx
    rdx = t109;

    // 0x140e16183: mov rdi, r9
    rdi = v5445;

    // 0x140e16186: or rdi, r11
    rdi = v5383;

    // 0x140e1618d: mov al, byte ptr [rbp - 0x40]
    rax = t110;

    // 0x140e16190: or al, byte ptr [rbp - 1]
    rax = t111;

    // 0x140e1619b: or r9, qword ptr [rbp - 0x30]
    r9 = v5770;

    // 0x140e1619f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3348;

    // 0x140e161a3: sub rsi, rdx
    rsi = t112;

    // 0x140e161a6: mov rax, r9
    rax = v5777;

    // 0x140e161a9: imul rax, rsi
    rax = v5786;

    // 0x140e161ad: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3374;

    // 0x140e161b1: sub rcx, rdx
    rcx = t113;

    // 0x140e161b4: add rdx, rax
    rdx = t114;

    // 0x140e161b7: sub rcx, rax
    rcx = t115;

    // 0x140e161ba: sub rsi, rax
    rsi = t116;

    // 0x140e161bd: mov rax, qword ptr [rbp - 0x10]
    rax = v4972;

    // 0x140e161c1: or rax, qword ptr [rbp - 0x50]
    rax = v4836;

    // 0x140e161cd: add rdx, rcx
    rdx = v5810;

    // 0x140e161d0: sub rsi, rcx
    rsi = v5826;

    // 0x140e161d7: add rsi, rdx
    rsi = v5858;

    // 0x140e161df: mov r15, r10
    r15 = v5113;

    // 0x140e161e2: mov ecx, r15d
    rcx = t117;

    // 0x140e161e5: and ecx, ebx
    rcx = t118;

    // 0x140e161ec: mov edx, r15d
    rdx = t119;

    // 0x140e161ef: and edx, eax
    rdx = t120;

    // 0x140e161f1: add edx, edx
    rdx = t121;

    // 0x140e161f3: add eax, r15d
    rax = t122;

    // 0x140e161f6: and eax, ebx
    rax = t123;

    // 0x140e161f8: neg edx
    rdx = t124;

    // 0x140e161fa: lea edi, [r10 + rdx]
    rdi = t125;

    // 0x140e161fe: add edi, 0x6dabc65
    rdi = t126;

    // 0x140e16204: and edi, ebx
    rdi = t127;

    // 0x140e16206: mov r8, r10
    r8 = v5113;

    // 0x140e16209: shr r8, 0x1c
    r8 = t128;

    // 0x140e1620d: mov r10d, r8d
    r10 = t129;

    // 0x140e16210: and r10d, ebx
    r10 = t130;

    // 0x140e16213: mov r14, r15
    r14 = v5888;

    // 0x140e16216: mov rdx, r15
    rdx = v5888;

    // 0x140e16219: shr r14, 0x1b
    r14 = t131;

    // 0x140e1621d: and r14d, 0x70412e
    r14 = t132;

    // 0x140e16229: seta r13b
    r13 = t133;

    // 0x140e16237: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3868;

    // 0x140e1623e: mov r11, qword ptr [rbp - 0x20]
    r11 = v3734;

    // 0x140e16248: adc r8d, 0x382097
    r8 = t134;

    // 0x140e1624f: mov ecx, r8d
    rcx = t134;

    // 0x140e16252: sub ecx, r14d
    rcx = t135;

    // 0x140e16255: sub ecx, r13d
    rcx = t136;

    // 0x140e16258: mov eax, ecx
    rax = t136;

    // 0x140e1625a: shl rcx, 0x1c
    rcx = t137;

    // 0x140e1625e: or rdi, rcx
    rdi = t138;

    // 0x140e16261: and eax, ebx
    rax = t139;

    // 0x140e16263: and r8d, ebx
    r8 = t140;

    // 0x140e16266: mov rbx, rdx
    rbx = v5991;

    // 0x140e16269: shr rbx, 0x38
    rbx = t141;

    // 0x140e1626d: mov rcx, rdx
    rcx = v5991;

    // 0x140e16270: shr rcx, 0x37
    rcx = t142;

    // 0x140e16274: and cl, 0xfe
    rcx = t143;

    // 0x140e16277: or r14d, r13d
    r14 = t144;

    // 0x140e1627a: sete r14b
    r14 = t145;

    // 0x140e1627e: and r13b, r14b
    r13 = t146;

    // 0x140e16284: seta al
    rax = t147;

    // 0x140e16287: or al, r13b
    rax = t148;

    // 0x140e1628a: or al, cl
    rax = t149;

    // 0x140e1628f: adc bl, 0
    rbx = t150;

    // 0x140e16292: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4078;

    // 0x140e16299: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4360;

    // 0x140e162a0: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4387;

    // 0x140e162b5: and r8, rdi
    r8 = t151;

    // 0x140e162b8: sub bl, al
    rbx = t152;

    // 0x140e162ba: add bl, 0x7f
    rbx = t153;

    // 0x140e162bd: movzx eax, bl
    rax = t154;

    // 0x140e162c0: shl rax, 0x38
    rax = t155;

    // 0x140e162c4: or r8, rax
    r8 = t156;

    // 0x140e162c7: mov rax, qword ptr [rbp - 0x28]
    rax = v4948;

    // 0x140e162d5: mov bl, byte ptr [rbp - 1]
    rbx = t157;

    // 0x140e162d8: or bl, cl
    rbx = t158;

    // 0x140e162e1: mov r12, qword ptr [rbp - 0x90]
    r12 = v3346;

    // 0x140e162e8: mov r11, qword ptr [rbp - 0x18]
    r11 = v5558;

    // 0x140e162ff: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5741;

    // 0x140e16303: or rsi, rcx
    rsi = v6322;

    // 0x140e16306: mov rax, r9
    rax = v5777;

    // 0x140e16309: mov r10, qword ptr [rbp - 0x50]
    r10 = v4836;

    // 0x140e1630d: or rax, r10
    rax = v6333;

    // 0x140e16310: mov r15, qword ptr [rbp - 0x60]
    r15 = v3361;

    // 0x140e16314: sub rdx, r15
    rdx = t159;

    // 0x140e16317: mov rdi, rcx
    rdi = v6324;

    // 0x140e1631a: mov r14, rcx
    r14 = v6324;

    // 0x140e1631d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4972;

    // 0x140e16321: or rdi, rbx
    rdi = v6358;

    // 0x140e16324: or rdi, rax
    rdi = v6337;

    // 0x140e16327: imul rdx, rdi
    rdx = v6346;

    // 0x140e1632b: add rdx, r15
    rdx = t160;

    // 0x140e1632e: mov rcx, r15
    rcx = v6344;

    // 0x140e16331: sub rcx, r8
    rcx = t161;

    // 0x140e16334: imul rcx, rsi
    rcx = v6388;

    // 0x140e16338: add rcx, r8
    rcx = t162;

    // 0x140e16340: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3348;

    // 0x140e16344: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3374;

    // 0x140e16348: sub rsi, rcx
    rsi = t163;

    // 0x140e1634b: or rax, rbx
    rax = v6337;

    // 0x140e1634e: imul rax, rsi
    rax = v6423;

    // 0x140e16352: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3441;

    // 0x140e16359: sub rsi, rcx
    rsi = t164;

    // 0x140e1635c: add rcx, rax
    rcx = t165;

    // 0x140e1635f: sub rsi, rax
    rsi = t166;

    // 0x140e16366: add rsi, rcx
    rsi = v6452;

    // 0x140e16376: mov rax, qword ptr [rbp - 0xd8]
    rax = v3692;

    // 0x140e16384: add rax, qword ptr [rbp - 0x58]
    rax = v6504;

    // 0x140e16388: imul rax, rdi
    rax = v6512;

    // 0x140e16398: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3428;

    // 0x140e1639f: mov rax, qword ptr [rbp - 0xf0]
    rax = v3415;

    // 0x140e163a6: sub rax, rdx
    rax = t167;

    // 0x140e163a9: imul rax, rdi
    rax = v6547;

    // 0x140e163ad: add rax, rdx
    rax = t168;

    // 0x140e163c9: sub rdx, rax
    rdx = t169;

    // 0x140e163d6: add rdx, rcx
    rdx = t170;

    // 0x140e163d9: imul r9, rdx
    r9 = v6597;

    // 0x140e163dd: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3402;

    // 0x140e163e4: sub rsi, r9
    rsi = t171;

    // 0x140e163e7: sub rsi, rax
    rsi = t172;

    // 0x140e163ea: add rsi, rcx
    rsi = t173;

    // 0x140e163f2: sub rdx, r9
    rdx = t174;

    // 0x140e163f5: add r9, rax
    r9 = t175;

    // 0x140e163f8: sub rdx, rsi
    rdx = v6639;

    // 0x140e163fb: add r9, rsi
    r9 = v6647;

    // 0x140e16408: add rax, r9
    rax = t176;

    // 0x140e1640f: add rax, rdx
    rax = v6673;

    // 0x140e1643a: mov rax, qword ptr [rbp - 0xd0]
    rax = v4421;

    // 0x140e16464: lea rdx, [rdi + rax]
    rdx = v6747;

    // 0x140e1646d: sub rdi, rdx
    rdi = v6743;

    // 0x140e1647a: add rsi, rdi
    rsi = v6763;

    // 0x140e16481: sub rdi, rsi
    rdi = v6755;

    // 0x140e16484: add rax, rdi
    rax = v6747;

    // 0x140e1648b: sub rdi, rax
    rdi = v6777;

    // 0x140e1648e: mov r8, rdi
    r8 = v6797;

    // 0x140e1649b: add rdi, r8
    rdi = v6807;

    // 0x140e164a2: add rcx, qword ptr [rbp - 0xe8]
    rcx = v3400;

    // 0x140e164a9: add rcx, rdx
    rcx = v6821;

    // 0x140e164ac: add rcx, rsi
    rcx = v6829;

    // 0x140e164af: add rcx, rax
    rcx = v6837;

    // 0x140e164b2: add rcx, rdi
    rcx = v6845;

    // 0x140e164cc: pop rbp
    rbp = v2057;

    // 0x14249c90f: mov rbp, rsp
    rbp = v6892;

    // 0x14249c919: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x14249c921: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v6524;

    // 0x14249c930: mov rsi, qword ptr [r12 + 0x198]
    rsi = v6706;

    // 0x14249c96d: mov r13, rdx
    r13 = v6987;

    // 0x14249c9a5: mov r10, rcx
    r10 = v7028;

    // 0x14249c9a8: mov r11, rcx
    r11 = v7028;

    // 0x14249c9ab: xor r10, r9
    r10 = v7030;

    // 0x14249c9b2: mov rcx, r10
    rcx = v7043;

    // 0x14249c9b9: mov rdi, r10
    rdi = v7043;

    // 0x14249c9d0: mov r10, r11
    r10 = v7034;

    // 0x14249c9d3: mov rbx, r11
    rbx = v7034;

    // 0x14249c9d6: xor r10, r14
    r10 = v7079;

    // 0x14249c9dd: mov rcx, r10
    rcx = v7092;

    // 0x14249c9e4: mov r11, r10
    r11 = v7092;

    // 0x14249c9fc: mov r14, r11
    r14 = v7132;

    // 0x14249ca22: mov r10, rbx
    r10 = v7083;

    // 0x14249ca29: xor r10, rdi
    r10 = v7174;

    // 0x14249ca30: mov rcx, r10
    rcx = v7196;

    // 0x14249ca37: mov r11, r10
    r11 = v7196;

    // 0x14249ca68: or rcx, r9
    rcx = v7154;

    // 0x14249ca79: mov r10, rbx
    r10 = v7083;

    // 0x14249ca7c: xor r10, r9
    r10 = v7299;

    // 0x14249ca83: mov rcx, r10
    rcx = v7310;

    // 0x14249ca8a: mov r11, r10
    r11 = v7310;

    // 0x14249cac3: mov rdi, rcx
    rdi = v7391;

    // 0x14249cad6: imul rdx, rdi
    rdx = v7020;

    // 0x14249cada: mov rbx, rdi
    rbx = v7398;

    // 0x14249cb02: mov rdx, rax
    rdx = v7457;

    // 0x14249cb08: sub rdx, rcx
    rdx = v7467;

    // 0x14249cb1b: add r8, rcx
    r8 = v7493;

    // 0x14249cb26: add r8, rdi
    r8 = v7501;

    // 0x14249cb43: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14249cb76: add rdx, rdi
    rdx = v7599;

    // 0x14249cb79: mov rcx, qword ptr [r12]
    rcx = v6282;

    // 0x14249cb81: mov rcx, qword ptr [r12 + 8]
    rcx = v5878;

    // 0x14249cb8a: mov rcx, qword ptr [r12 + 0x30]
    rcx = v6400;

    // 0x14249cb9a: mov rdi, qword ptr [r12 + 0x50]
    rdi = v6472;

    // 0x14249cba3: mov rdi, qword ptr [r12 + 0x88]
    rdi = v6378;

    // 0x14249cbb2: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x14249cbbe: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x14249cbca: mov r9, qword ptr [r12 + 0x158]
    r9 = v6559;

    // 0x14249cbd9: mov rcx, qword ptr [r12 + 0x170]
    rcx = v6685;

    // 0x14249cc00: mov rdx, rax
    rdx = v7457;

    // 0x14249cc1a: add rcx, rdi
    rcx = v7785;

    // 0x14249cc38: mov rcx, rax
    rcx = v7457;

    // 0x14249cc4b: mov rdi, r13
    rdi = v6989;

    // 0x14249cc55: add r14, rdx
    r14 = v7840;

    // 0x14249cc65: mov rcx, rax
    rcx = v7457;

    // 0x14249cc86: add r13, rdx
    r13 = v7900;

    // 0x14249ccb1: add r11, rcx
    r11 = v7954;

    // 0x14249ccc1: mov rax, r9
    rax = v7713;

    // 0x14249cccb: sub rax, rdx
    rax = t177;

    // 0x14249ccce: add rcx, rax
    rcx = t178;

    // 0x14249ccdb: add rdi, rcx
    rdi = t179;

    // 0x14249cce2: imul rdi, rbx
    rdi = v8005;

    // 0x14249cce6: mov rcx, rdx
    rcx = v7985;

    // 0x14249ccf3: mov r12, r15
    r12 = v8032;

    // 0x14249ccf6: sub r12, rdi
    r12 = t180;

    // 0x14249ccf9: add rdi, rdx
    rdi = t181;

    // 0x14249ccfc: imul rax, rbx
    rax = v7987;

    // 0x14249cd00: add rcx, rax
    rcx = t182;

    // 0x14249cd07: sub r15, rax
    r15 = t183;

    // 0x14249cd0a: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6957;

    // 0x14249cd0e: or rbx, r10
    rbx = v8089;

    // 0x14249cd11: imul r12, rbx
    r12 = v8042;

    // 0x14249cd1f: mov r10, r8
    r10 = v7803;

    // 0x14249cd22: mov rsi, r8
    rsi = v7803;

    // 0x14249cd25: xor rsi, rax
    rsi = v8102;

    // 0x14249cd2c: mov rcx, rsi
    rcx = v8115;

    // 0x14249cd33: mov rdx, rsi
    rdx = v8115;

    // 0x14249cd3d: imul r15, rbx
    r15 = v8081;

    // 0x14249cd45: mov rbx, r8
    rbx = v7803;

    // 0x14249cd52: xor rbx, r9
    rbx = v8161;

    // 0x14249cd59: mov rcx, rbx
    rcx = v8170;

    // 0x14249cd60: mov r15, rbx
    r15 = v8170;

    // 0x14249cd92: mov rsi, r8
    rsi = v7803;

    // 0x14249cd95: xor rsi, rax
    rsi = v8238;

    // 0x14249cd9c: mov rcx, rsi
    rcx = v8249;

    // 0x14249cda3: mov r15, rsi
    r15 = v8249;

    // 0x14249cdce: mov rax, r8
    rax = v7803;

    // 0x14249cdd8: xor rax, r9
    rax = v8305;

    // 0x14249cddf: mov rcx, rax
    rcx = v8327;

    // 0x14249cde6: mov r15, rax
    r15 = v8327;

    // 0x14249ce07: mov r8, qword ptr [rbp - 0x20]
    r8 = v6929;

    // 0x14249ce79: mov r9, r10
    r9 = v8104;

    // 0x14249ce7c: xor r9, rsi
    r9 = v8478;

    // 0x14249ce83: mov rcx, r9
    rcx = v8489;

    // 0x14249ce8a: mov r10, r9
    r10 = v8489;

    // 0x14249ce99: mov rax, qword ptr [rbp - 0x38]
    rax = v8062;

    // 0x14249ce9d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8144;

    // 0x14249cecb: mov r11, rax
    r11 = v8573;

    // 0x14249ced8: mov r10, qword ptr [rbp - 0x10]
    r10 = v7661;

    // 0x14249cedc: mov rsi, r10
    rsi = v8581;

    // 0x14249cedf: xor rsi, rax
    rsi = t184;

    // 0x14249cee2: imul rsi, rax
    rsi = t185;

    // 0x14249cee6: mov rcx, rsi
    rcx = v8592;

    // 0x14249cee9: shr rcx, 0x3c
    rcx = t186;

    // 0x14249ceed: mov rdx, rsi
    rdx = v8592;

    // 0x14249cef0: shr rdx, 0x20
    rdx = t187;

    // 0x14249cef4: shr rdx, cl
    rdx = t188;

    // 0x14249cef7: xor rdx, rsi
    rdx = t189;

    // 0x14249cf04: mov rdi, r10
    rdi = v8581;

    // 0x14249cf07: xor rdi, rsi
    rdi = t190;

    // 0x14249cf0a: imul rdi, rsi
    rdi = t191;

    // 0x14249cf0e: mov rcx, rdi
    rcx = v8639;

    // 0x14249cf11: shr rcx, 0x3c
    rcx = t192;

    // 0x14249cf15: mov r8, rdi
    r8 = v8639;

    // 0x14249cf18: shr r8, 0x20
    r8 = t193;

    // 0x14249cf1c: shr r8, cl
    r8 = t194;

    // 0x14249cf1f: imul rdx, rax
    rdx = t195;

    // 0x14249cf23: xor r8, rdi
    r8 = t196;

    // 0x14249cf26: imul r8, rsi
    r8 = t197;

    // 0x14249cf2a: xor r8, rdx
    r8 = t198;

    // 0x14249cf39: xor rsi, r8
    rsi = t199;

    // 0x14249cf3c: sete al
    rax = t200;

    // 0x14249cf4d: mov rdi, r10
    rdi = v8581;

    // 0x14249cf50: xor rdi, rax
    rdi = t201;

    // 0x14249cf53: imul rdi, rax
    rdi = t202;

    // 0x14249cf57: mov rcx, rdi
    rcx = v8730;

    // 0x14249cf5a: shr rcx, 0x3c
    rcx = t203;

    // 0x14249cf5e: mov r8, rdi
    r8 = v8730;

    // 0x14249cf61: shr r8, 0x20
    r8 = t204;

    // 0x14249cf65: shr r8, cl
    r8 = t205;

    // 0x14249cf68: xor r8, rdi
    r8 = t206;

    // 0x14249cf6b: imul r8, rax
    r8 = t207;

    // 0x14249cf6f: xor r8, rdx
    r8 = t208;

    // 0x14249cf7c: xor rdi, r8
    rdi = t209;

    // 0x14249cf89: xor r10, r8
    r10 = t210;

    // 0x14249cf8c: imul r10, r8
    r10 = t211;

    // 0x14249cf90: mov rcx, r10
    rcx = v8795;

    // 0x14249cf93: shr rcx, 0x3c
    rcx = t212;

    // 0x14249cf97: mov r9, r10
    r9 = v8795;

    // 0x14249cf9a: shr r9, 0x20
    r9 = t213;

    // 0x14249cf9e: shr r9, cl
    r9 = t214;

    // 0x14249cfa1: xor r9, r10
    r9 = t215;

    // 0x14249cfa4: imul r9, r8
    r9 = t216;

    // 0x14249cfa8: xor r9, rdx
    r9 = t217;

    // 0x14249cfb5: xor r13, r9
    r13 = t218;

    // 0x14249cfb8: or r13, rdi
    r13 = t219;

    // 0x14249cfbd: or rsi, r13
    rsi = t220;

    // 0x14249cfc0: setne cl
    rcx = t221;

    // 0x14249cfc3: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7834;

    // 0x14249cfcc: mov rsi, rcx
    rsi = v8876;

    // 0x14249cfd3: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7083;

    // 0x14249cfd7: xor rdx, rax
    rdx = v8719;

    // 0x14249cfde: mov rcx, rdx
    rcx = v8905;

    // 0x14249cfe5: mov r8, rdx
    r8 = v8905;

    // 0x14249cfef: mov r12, qword ptr [rbp - 0x48]
    r12 = v7422;

    // 0x14249d001: mov rdx, r8
    rdx = v8954;

    // 0x14249d016: sub r9, r11
    r9 = v8974;

    // 0x14249d024: add r9, r11
    r9 = v8577;

    // 0x14249d027: sub rdx, r9
    rdx = v8961;

    // 0x14249d034: mov r8, qword ptr [rbp - 0x70]
    r8 = v7726;

    // 0x14249d038: mov rbx, r8
    rbx = v9025;

    // 0x14249d03b: xor rbx, rsi
    rbx = t222;

    // 0x14249d03e: imul rbx, rsi
    rbx = t223;

    // 0x14249d042: mov rcx, rbx
    rcx = v9036;

    // 0x14249d045: shr rcx, 0x3c
    rcx = t224;

    // 0x14249d049: mov rax, rbx
    rax = v9036;

    // 0x14249d04c: shr rax, 0x20
    rax = t225;

    // 0x14249d050: shr rax, cl
    rax = t226;

    // 0x14249d060: xor rax, rbx
    rax = t227;

    // 0x14249d063: imul rax, rsi
    rax = t228;

    // 0x14249d071: mov rsi, r8
    rsi = v9025;

    // 0x14249d074: xor rsi, rdx
    rsi = t229;

    // 0x14249d077: imul rsi, rdx
    rsi = t230;

    // 0x14249d07b: mov rcx, rsi
    rcx = v9097;

    // 0x14249d07e: shr rcx, 0x3c
    rcx = t231;

    // 0x14249d082: mov rbx, rsi
    rbx = v9097;

    // 0x14249d085: shr rbx, 0x20
    rbx = t232;

    // 0x14249d089: shr rbx, cl
    rbx = t233;

    // 0x14249d08c: xor rbx, rsi
    rbx = t234;

    // 0x14249d08f: imul rbx, rdx
    rbx = t235;

    // 0x14249d093: xor rax, rbx
    rax = t236;

    // 0x14249d0a0: mov rsi, r8
    rsi = v9025;

    // 0x14249d0a3: xor rsi, rdx
    rsi = t237;

    // 0x14249d0a6: imul rsi, rdx
    rsi = t238;

    // 0x14249d0aa: mov rcx, rsi
    rcx = v9155;

    // 0x14249d0ad: shr rcx, 0x3c
    rcx = t239;

    // 0x14249d0b1: mov r15, rsi
    r15 = v9155;

    // 0x14249d0b4: shr r15, 0x20
    r15 = t240;

    // 0x14249d0b8: shr r15, cl
    r15 = t241;

    // 0x14249d0c5: xor rcx, rax
    rcx = t242;

    // 0x14249d0c8: xor r15, rsi
    r15 = t243;

    // 0x14249d0cb: imul r15, rdx
    r15 = t244;

    // 0x14249d0cf: xor r15, rbx
    r15 = t245;

    // 0x14249d0dc: xor rsi, r15
    rsi = t246;

    // 0x14249d0e3: mov r10, r12
    r10 = v8936;

    // 0x14249d0e6: mov rax, qword ptr [rbp - 0x20]
    rax = v6929;

    // 0x14249d0ea: mov r11, qword ptr [rbp - 0x30]
    r11 = v7453;

    // 0x14249d103: sub rdx, rdi
    rdx = v9250;

    // 0x14249d10a: or rsi, rcx
    rsi = t247;

    // 0x14249d10d: sete sil
    rsi = t248;

    // 0x14249d11b: mov rax, r8
    rax = v9025;

    // 0x14249d11e: xor rax, r15
    rax = t249;

    // 0x14249d121: imul rax, r15
    rax = t250;

    // 0x14249d125: mov rcx, rax
    rcx = v9284;

    // 0x14249d128: shr rcx, 0x3c
    rcx = t251;

    // 0x14249d12c: mov r12, rax
    r12 = v9284;

    // 0x14249d12f: shr r12, 0x20
    r12 = t252;

    // 0x14249d133: shr r12, cl
    r12 = t253;

    // 0x14249d136: xor r12, rax
    r12 = t254;

    // 0x14249d139: imul r12, r15
    r12 = t255;

    // 0x14249d13d: mov rcx, r11
    rcx = v9228;

    // 0x14249d143: xor r12, rbx
    r12 = t256;

    // 0x14249d156: sete r15b
    r15 = t257;

    // 0x14249d167: xor r8, r12
    r8 = t258;

    // 0x14249d16a: imul r8, r12
    r8 = t259;

    // 0x14249d16e: mov rcx, r8
    rcx = v9370;

    // 0x14249d171: shr rcx, 0x3c
    rcx = t260;

    // 0x14249d175: mov r11, r8
    r11 = v9370;

    // 0x14249d178: shr r11, 0x20
    r11 = t261;

    // 0x14249d17c: shr r11, cl
    r11 = t262;

    // 0x14249d182: xor r11, r8
    r11 = t263;

    // 0x14249d185: imul r11, r12
    r11 = t264;

    // 0x14249d189: xor r11, rbx
    r11 = t265;

    // 0x14249d18c: mov rax, r11
    rax = v9417;

    // 0x14249d18f: sub rax, r9
    rax = v9424;

    // 0x14249d192: sub rax, r14
    rax = v9426;

    // 0x14249d195: sub rax, rdx
    rax = v9434;

    // 0x14249d1a2: add rcx, rax
    rcx = t266;

    // 0x14249d1a5: add rdi, qword ptr [rbp - 0x80]
    rdi = v7611;

    // 0x14249d1a9: add rdi, rdx
    rdi = v9460;

    // 0x14249d1bd: add rax, rcx
    rax = v9478;

    // 0x14249d1c4: mov r9, qword ptr [rbp - 0x50]
    r9 = v7624;

    // 0x14249d1c8: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7700;

    // 0x14249d1cc: sub r9, rcx
    r9 = t267;

    // 0x14249d1cf: mov r12, qword ptr [rbp - 0x18]
    r12 = v6957;

    // 0x14249d1d3: mov rbx, qword ptr [rbp - 8]
    rbx = v9230;

    // 0x14249d1d7: or r12, rbx
    r12 = v9521;

    // 0x14249d1df: sete al
    rax = t268;

    // 0x14249d1e2: mov r13, qword ptr [rbp - 0x28]
    r13 = v8706;

    // 0x14249d1e6: and r13d, eax
    r13 = t269;

    // 0x14249d1f3: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6929;

    // 0x14249d204: add r8, rcx
    r8 = t270;

    // 0x14249d207: add r8, rax
    r8 = t271;

    // 0x14249d20a: or r12, r15
    r12 = v9525;

    // 0x14249d20d: or r13, r12
    r13 = t272;

    // 0x14249d210: mov rcx, r10
    rcx = v9224;

    // 0x14249d217: or r13, r10
    r13 = v9594;

    // 0x14249d21a: mov eax, r8d
    rax = t273;

    // 0x14249d21d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7637;

    // 0x14249d221: sub rdx, rax
    rdx = t274;

    // 0x14249d224: imul rdx, r13
    rdx = t275;

    // 0x14249d228: add rdx, rax
    rdx = t276;

    // 0x14249d22f: mov r14, qword ptr [rbp - 0xb0]
    r14 = v7674;

    // 0x14249d236: mov r10, r14
    r10 = v9657;

    // 0x14249d239: mov rdi, qword ptr [rbp - 0x90]
    rdi = v8448;

    // 0x14249d240: sub r10, rdi
    r10 = v9659;

    // 0x14249d243: mov rax, r15
    rax = v9399;

    // 0x14249d246: or rax, rbx
    rax = v9523;

    // 0x14249d24d: mov rdx, rcx
    rdx = v9601;

    // 0x14249d250: or rdx, qword ptr [rbp - 0x10]
    rdx = v8876;

    // 0x14249d254: or rdx, rax
    rdx = v9673;

    // 0x14249d257: mov rax, rsi
    rax = v9560;

    // 0x14249d262: shr r8, cl
    r8 = t277;

    // 0x14249d269: add r10, rdi
    r10 = v9661;

    // 0x14249d26c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7687;

    // 0x14249d270: sub rcx, r8
    rcx = t278;

    // 0x14249d273: imul rcx, r13
    rcx = t279;

    // 0x14249d277: add rcx, r8
    rcx = t280;

    // 0x14249d286: mov r8, qword ptr [rbp - 0xe0]
    r8 = v6916;

    // 0x14249d28d: mov rsi, r8
    rsi = v9795;

    // 0x14249d29a: or rcx, rsi
    rcx = v9806;

    // 0x14249d2b9: add rdi, r8
    rdi = v9823;

    // 0x14249d2bc: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7161;

    // 0x14249d2c3: or rcx, qword ptr [rbp - 0xc8]
    rcx = v7374;

    // 0x14249d2ca: mov rax, qword ptr [rbp - 0x68]
    rax = v7270;

    // 0x14249d2ce: or rax, rcx
    rax = v9837;

    // 0x14249d2d1: or rax, r12
    rax = v9587;

    // 0x14249d2d4: imul rax, rdi
    rax = v9827;

    // 0x14249d2df: mov rax, r9
    rax = v9513;

    // 0x14249d2e2: imul rax, r13
    rax = t281;

    // 0x14249d2e6: mov rbx, qword ptr [rbp - 0x78]
    rbx = v7700;

    // 0x14249d2ea: add rax, rbx
    rax = t282;

    // 0x14249d2f1: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7803;

    // 0x14249d2f8: sub rbx, rsi
    rbx = v9889;

    // 0x14249d2ff: add rbx, rsi
    rbx = v9910;

    // 0x14249d302: mov r9, qword ptr [rbp - 0xb8]
    r9 = v7713;

    // 0x14249d309: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8433;

    // 0x14249d310: sub r9, rcx
    r9 = v9932;

    // 0x14249d317: add r9, rcx
    r9 = v9934;

    // 0x14249d31a: mov ecx, r14d
    rcx = t283;

    // 0x14249d31d: and ecx, 0xf914ff4b
    rcx = t284;

    // 0x14249d323: add rcx, rcx
    rcx = t285;

    // 0x14249d32b: add rax, r14
    rax = t286;

    // 0x14249d32e: mov r8, rax
    r8 = v9977;

    // 0x14249d331: sub rax, rcx
    rax = t287;

    // 0x14249d33e: mov rsi, r14
    rsi = v9657;

    // 0x14249d341: and rsi, rcx
    rsi = t288;

    // 0x14249d344: and r8, rcx
    r8 = t289;

    // 0x14249d347: and rax, rcx
    rax = t290;

    // 0x14249d34a: mov rcx, r14
    rcx = v9657;

    // 0x14249d34d: shr rcx, 0x22
    rcx = t291;

    // 0x14249d351: shr r14, 0x21
    r14 = t292;

    // 0x14249d355: and r14d, 0x1fd0d36a
    r14 = t293;

    // 0x14249d361: seta dil
    rdi = t294;

    // 0x14249d365: or edi, r14d
    rdi = t295;

    // 0x14249d36b: mov r12, qword ptr [rbp - 0xc0]
    r12 = v6280;

    // 0x14249d372: mov r14, qword ptr [rbp - 0x30]
    r14 = v9490;

    // 0x14249d37a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v9891;

    // 0x14249d383: mov rdx, qword ptr [rbp - 0x58]
    rdx = v9638;

    // 0x14249d394: mov rdx, qword ptr [rbp - 0x60]
    rdx = v9759;

    // 0x14249d3a0: mov rdx, qword ptr [rbp - 0x68]
    rdx = v9864;

    // 0x14249d3bc: adc ecx, 0
    rcx = t296;

    // 0x14249d3bf: sub ecx, edi
    rcx = t297;

    // 0x14249d3c1: add ecx, 0xfe869b5
    rcx = t298;

    // 0x14249d3c7: shl rcx, 0x22
    rcx = t299;

    // 0x14249d3cb: or rcx, rax
    rcx = t300;

    // 0x14249d3ce: mov rax, qword ptr [rbp - 0x70]
    rax = v7726;

    // 0x14249d3d2: sub rax, rcx
    rax = t301;

    // 0x14249d3d5: imul rax, r13
    rax = t302;

    // 0x14249d3d9: add rax, rcx
    rax = t303;

    // 0x14249d3e4: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7611;

    // 0x14249d3e8: mov rax, qword ptr [rbp - 0x40]
    rax = v8954;

    // 0x14249d3ef: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v8463;

    // 0x14249d3f6: sub rax, rdx
    rax = v10255;

    // 0x14249d3f9: mov rcx, rax
    rcx = v10265;

    // 0x14249d409: mov r10, qword ptr [rbp - 0x48]
    r10 = v9224;

    // 0x14249d41b: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6929;

    // 0x14249d422: sub rcx, rdx
    rcx = v10295;

    // 0x14249d425: add rdx, rax
    rdx = v10287;

    // 0x14249d428: sub rcx, rax
    rcx = v10302;

    // 0x14249d438: mov r9, qword ptr [rbp - 0x18]
    r9 = v9673;

    // 0x14249d440: add rax, rdx
    rax = v10310;

    // 0x14249d458: mov r8, qword ptr [rbp - 0xd8]
    r8 = v7550;

    // 0x14249d462: mov rdx, rsi
    rdx = v10372;

    // 0x14249d487: add rdx, r11
    rdx = t304;

    // 0x14249d48a: sub rdx, rsi
    rdx = v10414;

    // 0x14249d497: add rdi, rdx
    rdi = t305;

    // 0x14249d49e: add rsi, rax
    rsi = v10363;

    // 0x14249d4ae: add rax, rdi
    rax = v10454;

    // 0x14249d4b9: add rcx, qword ptr [rbp - 0x38]
    rcx = v10384;

    // 0x14249d4cf: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8876;

    // 0x14249d4ef: add rcx, rdx
    rcx = v10514;

    // 0x14249d4f6: sub rdx, rcx
    rdx = v10510;

    // 0x14249d4f9: mov rsi, rdx
    rsi = v10528;

    // 0x14249d506: add rdx, rsi
    rdx = v10538;

    // 0x14249d50d: add rax, r8
    rax = v10370;

    // 0x14249d510: add rax, rcx
    rax = v10552;

    // 0x14249d513: add rax, rdx
    rax = v10560;

    // 0x14249d52d: pop rbp
    rbp = v6887;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v10462;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v10481;

    // 0x14038d65a: mov rsp, r12
    rsp = v10077;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t306;
    zmm0 = t307;
    zmm0 = t308;
    zmm0 = t309;
    zmm0 = t310;
    zmm0 = t311;
    zmm0 = t312;
    zmm0 = t313;

    // 0x14038d691: mov r12, rsp
    r12 = v11412;

    // 0x140e157e7: mov rbp, rsp
    rbp = v11504;

    // 0x140e157f1: mov r13, r12
    r13 = v11421;

    // 0x140e15804: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v11465;

    // 0x140e1588c: imul r8, r11
    r8 = v11673;

    // 0x140e158a0: mov rax, r9
    rax = v11530;

    // 0x140e158a3: xor r9, r8
    r9 = v11701;

    // 0x140e158aa: mov rcx, r9
    rcx = v11712;

    // 0x140e158b1: mov r10, r9
    r10 = v11712;

    // 0x140e158c8: mov r14, rax
    r14 = v11703;

    // 0x140e158cb: xor r14, rbx
    r14 = v11748;

    // 0x140e158d2: mov rcx, r14
    rcx = v11759;

    // 0x140e158d9: mov r9, r14
    r9 = v11759;

    // 0x140e158fb: mov r14, rax
    r14 = v11703;

    // 0x140e158fe: xor r14, rbx
    r14 = v11810;

    // 0x140e15905: mov rcx, r14
    rcx = v11821;

    // 0x140e1590c: mov r15, r14
    r15 = v11821;

    // 0x140e15948: mov r14, rax
    r14 = v11703;

    // 0x140e1594f: xor r14, r10
    r14 = v11898;

    // 0x140e15956: mov rcx, r14
    rcx = v11920;

    // 0x140e1595d: mov r15, r14
    r15 = v11920;

    // 0x140e15992: mov r14, rax
    r14 = v11703;

    // 0x140e15995: xor r14, rbx
    r14 = v11992;

    // 0x140e1599c: mov rcx, r14
    rcx = v12003;

    // 0x140e159a3: mov r15, r14
    r15 = v12003;

    // 0x140e159c7: mov r15, r13
    r15 = v11526;

    // 0x140e159ca: mov rax, qword ptr [r13 + 8]
    rax = v10092;

    // 0x140e159d2: mov rax, qword ptr [r13 + 0x30]
    rax = v10105;

    // 0x140e159da: mov rbx, qword ptr [r13 + 0x50]
    rbx = v6472;

    // 0x140e15a13: mov rcx, qword ptr [r15 + 0x170]
    rcx = v10232;

    // 0x140e15a36: mov r15, qword ptr [r15]
    r15 = v11444;

    // 0x140e15a58: mov r10, qword ptr [rbp - 0x10]
    r10 = v11644;

    // 0x140e15a5c: mov rdi, r10
    rdi = v12212;

    // 0x140e15a6f: imul rbx, r11
    rbx = v12226;

    // 0x140e15a94: mov rdi, r10
    rdi = v12212;

    // 0x140e15aa7: imul rbx, r11
    rbx = v12288;

    // 0x140e15acc: mov rdi, r10
    rdi = v12212;

    // 0x140e15adf: imul rbx, r11
    rbx = v12350;

    // 0x140e15b19: mov r8, rax
    r8 = v12413;

    // 0x140e15b7d: mov rdx, rax
    rdx = v12542;

    // 0x140e15b90: imul r10, r11
    r10 = v12562;

    // 0x140e15b98: imul rax, r11
    rax = v12554;

    // 0x140e15bd3: mov r13, qword ptr [rbp - 0x30]
    r13 = v11604;

    // 0x140e15bd7: imul rdx, r13
    rdx = v12627;

    // 0x140e15beb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v11574;

    // 0x140e15bef: imul r11, rsi
    r11 = v12668;

    // 0x140e15bf6: add r15, r9
    r15 = v12186;

    // 0x140e15c0f: mov r15, rcx
    r15 = v12726;

    // 0x140e15c50: imul rdx, rsi
    rdx = v12769;

    // 0x140e15c68: mov rsi, qword ptr [rbp - 0x48]
    rsi = v12069;

    // 0x140e15c6c: mov rdi, rsi
    rdi = v12820;

    // 0x140e15c6f: xor rdi, rdx
    rdi = t314;

    // 0x140e15c72: imul rdi, rdx
    rdi = t315;

    // 0x140e15c76: mov rcx, rdi
    rcx = v12831;

    // 0x140e15c79: shr rcx, 0x3c
    rcx = t316;

    // 0x140e15c7d: mov rax, rdi
    rax = v12831;

    // 0x140e15c80: shr rax, 0x20
    rax = t317;

    // 0x140e15c84: shr rax, cl
    rax = t318;

    // 0x140e15c91: mov r10, rsi
    r10 = v12820;

    // 0x140e15c94: xor r10, r8
    r10 = t319;

    // 0x140e15c97: imul r10, r8
    r10 = t320;

    // 0x140e15c9b: mov rcx, r10
    rcx = v12871;

    // 0x140e15c9e: shr rcx, 0x3c
    rcx = t321;

    // 0x140e15ca2: mov rbx, r10
    rbx = v12871;

    // 0x140e15ca5: shr rbx, 0x20
    rbx = t322;

    // 0x140e15ca9: shr rbx, cl
    rbx = t323;

    // 0x140e15cac: xor rax, rdi
    rax = t324;

    // 0x140e15caf: imul rax, rdx
    rax = t325;

    // 0x140e15cb3: xor rbx, r10
    rbx = t326;

    // 0x140e15cb6: imul rbx, r8
    rbx = t327;

    // 0x140e15cba: xor rbx, rax
    rbx = t328;

    // 0x140e15cc7: xor rdx, rbx
    rdx = t329;

    // 0x140e15cd4: mov r8, rsi
    r8 = v12820;

    // 0x140e15cd7: xor r8, rdi
    r8 = t330;

    // 0x140e15cda: imul r8, rdi
    r8 = t331;

    // 0x140e15cde: mov rcx, r8
    rcx = v12949;

    // 0x140e15ce1: shr rcx, 0x3c
    rcx = t332;

    // 0x140e15ce5: mov r10, r8
    r10 = v12949;

    // 0x140e15ce8: shr r10, 0x20
    r10 = t333;

    // 0x140e15cec: shr r10, cl
    r10 = t334;

    // 0x140e15cef: xor r10, r8
    r10 = t335;

    // 0x140e15cf2: imul r10, rdi
    r10 = t336;

    // 0x140e15cf6: xor r10, rax
    r10 = t337;

    // 0x140e15d03: xor r8, r10
    r8 = t338;

    // 0x140e15d10: mov r10, rsi
    r10 = v12820;

    // 0x140e15d13: xor r10, rdi
    r10 = t339;

    // 0x140e15d16: imul r10, rdi
    r10 = t340;

    // 0x140e15d1a: mov rcx, r10
    rcx = v13016;

    // 0x140e15d1d: shr rcx, 0x3c
    rcx = t341;

    // 0x140e15d21: mov rbx, r10
    rbx = v13016;

    // 0x140e15d24: shr rbx, 0x20
    rbx = t342;

    // 0x140e15d28: shr rbx, cl
    rbx = t343;

    // 0x140e15d2b: or r8, rdx
    r8 = t344;

    // 0x140e15d2e: xor rbx, r10
    rbx = t345;

    // 0x140e15d31: imul rbx, rdi
    rbx = t346;

    // 0x140e15d35: xor rbx, rax
    rbx = t347;

    // 0x140e15d42: xor rcx, rbx
    rcx = t348;

    // 0x140e15d57: imul r11, r15
    r11 = v13100;

    // 0x140e15d72: sub rdi, r9
    rdi = v13132;

    // 0x140e15d7f: imul rdi, rdx
    rdi = v13134;

    // 0x140e15d83: or rcx, r8
    rcx = t349;

    // 0x140e15d8b: sete cl
    rcx = t350;

    // 0x140e15d8e: and ecx, r13d
    rcx = t351;

    // 0x140e15d91: mov r10, rcx
    r10 = v13171;

    // 0x140e15da2: xor rsi, rdx
    rsi = t352;

    // 0x140e15da5: imul rsi, rdx
    rsi = t353;

    // 0x140e15da9: mov rcx, rsi
    rcx = v13200;

    // 0x140e15dac: shr rcx, 0x3c
    rcx = t354;

    // 0x140e15db0: mov r8, rsi
    r8 = v13200;

    // 0x140e15db3: shr r8, 0x20
    r8 = t355;

    // 0x140e15db7: shr r8, cl
    r8 = t356;

    // 0x140e15dba: xor r8, rsi
    r8 = t357;

    // 0x140e15dbd: imul r8, rdx
    r8 = t358;

    // 0x140e15dc1: xor r8, rax
    r8 = t359;

    // 0x140e15dc4: add r9, rdi
    r9 = v13155;

    // 0x140e15dc7: sub r8, r9
    r8 = t360;

    // 0x140e15dd4: add rbx, r8
    rbx = t361;

    // 0x140e15de1: mov r11, qword ptr [rbp - 0x58]
    r11 = v11703;

    // 0x140e15de5: mov rax, r11
    rax = v13275;

    // 0x140e15de8: xor rax, rsi
    rax = v13273;

    // 0x140e15def: mov rcx, rax
    rcx = v13286;

    // 0x140e15df6: mov rdx, rax
    rdx = v13286;

    // 0x140e15e0d: mov r14, r11
    r14 = v13275;

    // 0x140e15e10: xor r14, r8
    r14 = v13322;

    // 0x140e15e17: mov rcx, r14
    rcx = v13333;

    // 0x140e15e1e: mov rax, r14
    rax = v13333;

    // 0x140e15e40: mov r8, r11
    r8 = v13275;

    // 0x140e15e43: xor r8, rsi
    r8 = v13384;

    // 0x140e15e4a: mov rcx, r8
    rcx = v13395;

    // 0x140e15e51: mov r14, r8
    r14 = v13395;

    // 0x140e15e68: mov rdx, rcx
    rdx = v13426;

    // 0x140e15e89: mov rsi, rcx
    rsi = v13466;

    // 0x140e15e93: imul rbx, r10
    rbx = t362;

    // 0x140e15ea7: mov r15, r12
    r15 = v11532;

    // 0x140e15eb1: mov r13, qword ptr [rbp - 0x28]
    r13 = v11574;

    // 0x140e15eb8: add r9, rbx
    r9 = t363;

    // 0x140e15ec5: sub r8, r9
    r8 = t364;

    // 0x140e15ec8: mov rbx, r9
    rbx = v13538;

    // 0x140e15ed2: imul r8, rcx
    r8 = v13548;

    // 0x140e15ed6: mov rcx, rdx
    rcx = v13433;

    // 0x140e15ee9: mov r14, r11
    r14 = v13275;

    // 0x140e15eec: xor r14, rsi
    r14 = v13586;

    // 0x140e15ef3: mov rcx, r14
    rcx = v13597;

    // 0x140e15efa: mov r12, r14
    r12 = v13597;

    // 0x140e15f04: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12455;

    // 0x140e15f08: mov r9, qword ptr [rbp - 0x18]
    r9 = v12485;

    // 0x140e15f0c: mov r10, qword ptr [rbp - 0x10]
    r10 = v12570;

    // 0x140e15f40: mov r9, rsi
    r9 = v13694;

    // 0x140e15f51: mov rsi, r11
    rsi = v13275;

    // 0x140e15f54: xor rsi, rdx
    rsi = v13714;

    // 0x140e15f5b: mov rcx, rsi
    rcx = v13725;

    // 0x140e15f62: mov r11, rsi
    r11 = v13725;

    // 0x140e15f76: sub r11, rbx
    r11 = t365;

    // 0x140e15f79: sub r11, r8
    r11 = t366;

    // 0x140e15f86: add rdx, r11
    rdx = t367;

    // 0x140e15f8d: lea rax, [r8 + rdx]
    rax = v13571;

    // 0x140e15f95: add rax, rbx
    rax = t368;

    // 0x140e15fa2: sub rsi, rax
    rsi = t369;

    // 0x140e15faf: mov r10, qword ptr [rbp - 0xa8]
    r10 = v12108;

    // 0x140e15fb6: mov rax, r10
    rax = v13835;

    // 0x140e15fb9: xor rax, r14
    rax = v13833;

    // 0x140e15fc0: mov rcx, rax
    rcx = v13846;

    // 0x140e15fc7: mov r11, rax
    r11 = v13846;

    // 0x140e15fde: mov r13, r10
    r13 = v13835;

    // 0x140e15fe1: xor r13, r12
    r13 = v13882;

    // 0x140e15fe8: mov rcx, r13
    rcx = v13893;

    // 0x140e15fef: mov rax, r13
    rax = v13893;

    // 0x140e16011: mov r12, r10
    r12 = v13835;

    // 0x140e16014: xor r12, r14
    r12 = v13944;

    // 0x140e1601b: mov rcx, r12
    rcx = v13955;

    // 0x140e16022: mov r13, r12
    r13 = v13955;

    // 0x140e1605d: mov r12, r10
    r12 = v13835;

    // 0x140e16060: xor r12, r11
    r12 = v14027;

    // 0x140e16067: mov rcx, r12
    rcx = v14038;

    // 0x140e1606e: mov r13, r12
    r13 = v14038;

    // 0x140e1608f: mov r13, qword ptr [rbp - 0x38]
    r13 = v12726;

    // 0x140e1609d: imul rsi, r11
    rsi = v13825;

    // 0x140e160b5: mov r15, r10
    r15 = v13835;

    // 0x140e160b8: xor r15, r14
    r15 = v14127;

    // 0x140e160bf: mov rcx, r15
    rcx = v14138;

    // 0x140e160c6: mov r12, r15
    r12 = v14138;

    // 0x140e160dd: sub r12, rbx
    r12 = t370;

    // 0x140e160e0: sub r12, r8
    r12 = t371;

    // 0x140e160e3: sub r12, rdx
    r12 = v14200;

    // 0x140e160e6: sub r12, rsi
    r12 = t372;

    // 0x140e160f3: add rax, r12
    rax = t373;

    // 0x140e160fa: add rdi, qword ptr [rbp - 0x80]
    rdi = t374;

    // 0x140e160fe: add rdi, qword ptr [rbp - 0x18]
    rdi = t375;

    // 0x140e16102: add rdi, rsi
    rdi = t376;

    // 0x140e1610f: add rcx, rdi
    rcx = t377;

    // 0x140e16116: add rcx, rax
    rcx = v14268;

    // 0x140e16127: mov rdi, qword ptr [rbp - 0x60]
    rdi = v12082;

    // 0x140e1612b: mov rdx, rdi
    rdx = v14301;

    // 0x140e1612e: and rdx, rcx
    rdx = t378;

    // 0x140e16131: add rdx, rdx
    rdx = t379;

    // 0x140e16134: add rcx, rdi
    rcx = t380;

    // 0x140e16137: mov rax, rcx
    rax = v14320;

    // 0x140e1613a: sub rcx, rdx
    rcx = t381;

    // 0x140e16147: mov rsi, rdi
    rsi = v14301;

    // 0x140e1614a: and rsi, rdx
    rsi = t382;

    // 0x140e1614d: and rax, rdx
    rax = t383;

    // 0x140e16150: and rcx, rdx
    rcx = t384;

    // 0x140e16153: mov rdx, rdi
    rdx = v14301;

    // 0x140e16156: shr rdx, 0x25
    rdx = t385;

    // 0x140e1615a: shr rdi, 0x24
    rdi = t386;

    // 0x140e1615e: and edi, 0x57e936c
    rdi = t387;

    // 0x140e16169: seta bl
    rbx = t388;

    // 0x140e1616c: or ebx, edi
    rbx = t389;

    // 0x140e16171: adc edx, 0
    rdx = t390;

    // 0x140e16174: sub edx, ebx
    rdx = t391;

    // 0x140e16176: add edx, 0x2bf49b6
    rdx = t392;

    // 0x140e1617c: shl rdx, 0x25
    rdx = t393;

    // 0x140e16180: or rdx, rcx
    rdx = t394;

    // 0x140e16183: mov rdi, r9
    rdi = v14167;

    // 0x140e16186: or rdi, r11
    rdi = v14105;

    // 0x140e1618d: mov al, byte ptr [rbp - 0x40]
    rax = t395;

    // 0x140e16190: or al, byte ptr [rbp - 1]
    rax = t396;

    // 0x140e1619b: or r9, qword ptr [rbp - 0x30]
    r9 = v13171;

    // 0x140e1619f: mov rsi, qword ptr [rbp - 0x48]
    rsi = v12069;

    // 0x140e161a3: sub rsi, rdx
    rsi = t397;

    // 0x140e161a6: mov rax, r9
    rax = v14499;

    // 0x140e161a9: imul rax, rsi
    rax = t398;

    // 0x140e161ad: mov rcx, qword ptr [rbp - 0x70]
    rcx = v12095;

    // 0x140e161b1: sub rcx, rdx
    rcx = t399;

    // 0x140e161b4: add rdx, rax
    rdx = t400;

    // 0x140e161b7: sub rcx, rax
    rcx = t401;

    // 0x140e161ba: sub rsi, rax
    rsi = t402;

    // 0x140e161bd: mov rax, qword ptr [rbp - 0x10]
    rax = v13694;

    // 0x140e161c1: or rax, qword ptr [rbp - 0x50]
    rax = v13558;

    // 0x140e161c9: imul rcx, rax
    rcx = v14540;

    // 0x140e161cd: add rdx, rcx
    rdx = t403;

    // 0x140e161d0: sub rsi, rcx
    rsi = t404;

    // 0x140e161d3: imul rsi, rdi
    rsi = v14588;

    // 0x140e161d7: add rsi, rdx
    rsi = t405;

    // 0x140e161df: mov r15, r10
    r15 = v13835;

    // 0x140e16206: mov r8, r10
    r8 = v13835;

    // 0x140e16213: mov r14, r15
    r14 = v14610;

    // 0x140e16216: mov rdx, r15
    rdx = v14610;

    // 0x140e16237: mov r12, qword ptr [rbp - 0xc8]
    r12 = v12589;

    // 0x140e1623e: mov r11, qword ptr [rbp - 0x20]
    r11 = v12455;

    // 0x140e16266: mov rbx, rdx
    rbx = v14700;

    // 0x140e1626d: mov rcx, rdx
    rcx = v14700;

    // 0x140e16292: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v12799;

    // 0x140e16299: mov r8, qword ptr [rbp - 0xb8]
    r8 = v13081;

    // 0x140e162a0: mov r10, qword ptr [rbp - 0xb0]
    r10 = v13108;

    // 0x140e162c7: mov rax, qword ptr [rbp - 0x28]
    rax = v13670;

    // 0x140e162e1: mov r12, qword ptr [rbp - 0x90]
    r12 = v12067;

    // 0x140e162e8: mov r11, qword ptr [rbp - 0x18]
    r11 = v14280;

    // 0x140e162ff: mov rcx, qword ptr [rbp - 0x38]
    rcx = v14463;

    // 0x140e16303: or rsi, rcx
    rsi = v15024;

    // 0x140e16306: mov rax, r9
    rax = v14499;

    // 0x140e16309: mov r10, qword ptr [rbp - 0x50]
    r10 = v13558;

    // 0x140e1630d: or rax, r10
    rax = t406;

    // 0x140e16310: mov r15, qword ptr [rbp - 0x60]
    r15 = v12082;

    // 0x140e16314: sub rdx, r15
    rdx = t407;

    // 0x140e16317: mov rdi, rcx
    rdi = v15024;

    // 0x140e1631a: mov r14, rcx
    r14 = v15024;

    // 0x140e1631d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v13694;

    // 0x140e16321: or rdi, rbx
    rdi = v15054;

    // 0x140e16324: or rdi, rax
    rdi = t408;

    // 0x140e16327: imul rdx, rdi
    rdx = t409;

    // 0x140e1632b: add rdx, r15
    rdx = t410;

    // 0x140e1632e: mov rcx, r15
    rcx = v15044;

    // 0x140e16331: sub rcx, r8
    rcx = t411;

    // 0x140e16334: imul rcx, rsi
    rcx = v15088;

    // 0x140e16338: add rcx, r8
    rcx = t412;

    // 0x140e16340: mov rcx, qword ptr [rbp - 0x48]
    rcx = v12069;

    // 0x140e16344: mov rsi, qword ptr [rbp - 0x70]
    rsi = v12095;

    // 0x140e16348: sub rsi, rcx
    rsi = t413;

    // 0x140e1634b: or rax, rbx
    rax = v15037;

    // 0x140e1634e: imul rax, rsi
    rax = t414;

    // 0x140e16352: mov rsi, qword ptr [rbp - 0x100]
    rsi = v12162;

    // 0x140e16359: sub rsi, rcx
    rsi = t415;

    // 0x140e1635c: add rcx, rax
    rcx = t416;

    // 0x140e1635f: sub rsi, rax
    rsi = t417;

    // 0x140e16362: imul rsi, r14
    rsi = v15160;

    // 0x140e16366: add rsi, rcx
    rsi = t418;

    // 0x140e16376: mov rax, qword ptr [rbp - 0xd8]
    rax = v12413;

    // 0x140e16384: add rax, qword ptr [rbp - 0x58]
    rax = v15204;

    // 0x140e16388: imul rax, rdi
    rax = t419;

    // 0x140e1638c: add rax, qword ptr [rbp - 0x20]
    rax = t420;

    // 0x140e16398: mov rdx, qword ptr [rbp - 0x108]
    rdx = v12149;

    // 0x140e1639f: mov rax, qword ptr [rbp - 0xf0]
    rax = v12136;

    // 0x140e163a6: sub rax, rdx
    rax = t421;

    // 0x140e163a9: imul rax, rdi
    rax = t422;

    // 0x140e163ad: add rax, rdx
    rax = t423;

    // 0x140e163c9: sub rdx, rax
    rdx = t424;

    // 0x140e163d6: add rdx, rcx
    rdx = t425;

    // 0x140e163d9: imul r9, rdx
    r9 = t426;

    // 0x140e163dd: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v12123;

    // 0x140e163e4: sub rsi, r9
    rsi = t427;

    // 0x140e163e7: sub rsi, rax
    rsi = t428;

    // 0x140e163ea: add rsi, rcx
    rsi = t429;

    // 0x140e163ed: imul rsi, qword ptr [rbp - 0x40]
    rsi = v15327;

    // 0x140e163f2: sub rdx, r9
    rdx = t430;

    // 0x140e163f5: add r9, rax
    r9 = t431;

    // 0x140e163f8: sub rdx, rsi
    rdx = t432;

    // 0x140e163fb: add r9, rsi
    r9 = t433;

    // 0x140e16408: add rax, r9
    rax = t434;

    // 0x140e1640b: imul rdx, r14
    rdx = v15355;

    // 0x140e1640f: add rax, rdx
    rax = t435;

    // 0x140e1643a: mov rax, qword ptr [rbp - 0xd0]
    rax = v13142;

    // 0x140e16441: imul rcx, rax
    rcx = v15425;

    // 0x140e16456: imul rdi, rax
    rdi = v15435;

    // 0x140e16468: imul rdx, qword ptr [rbp - 0x30]
    rdx = t436;

    // 0x140e1646d: sub rdi, rdx
    rdi = t437;

    // 0x140e1647a: add rsi, rdi
    rsi = t438;

    // 0x140e1647d: imul rsi, r10
    rsi = v15465;

    // 0x140e16481: sub rdi, rsi
    rdi = t439;

    // 0x140e16484: add rax, rdi
    rax = t440;

    // 0x140e1648b: sub rdi, rax
    rdi = v15477;

    // 0x140e1648e: mov r8, rdi
    r8 = v15497;

    // 0x140e1649b: add rdi, r8
    rdi = t441;

    // 0x140e1649e: imul rdi, r14
    rdi = v15509;

    // 0x140e164a9: add rcx, rdx
    rcx = t442;

    // 0x140e164ac: add rcx, rsi
    rcx = t443;

    // 0x140e164af: add rcx, rax
    rcx = v15537;

    // 0x140e164b2: add rcx, rdi
    rcx = t444;

    // 0x140e164bf: add rax, rcx
    rax = t445;

    // 0x140e164c2: add rax, r11
    rax = t446;

    // 0x140e164cc: pop rbp
    rbp = v10602;

    // 0x14042d5c4: mov rsp, r12
    rsp = v14980;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14600;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v15100;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v15172;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v15078;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10129;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15224;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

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
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v15259;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v15385;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14042d5d4: ret
    rsp = 0x7fff001ff070;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t447;
    *(uint8_t*)0x7fff001fee4e = t448;
    *(uint8_t*)0x7fff001fee4d = t449;
    *(uint8_t*)0x7fff001fee4c = t450;
    *(uint8_t*)0x7fff001fee4b = t451;
    *(uint8_t*)0x7fff001fee4a = t452;
    *(uint8_t*)0x7fff001fee49 = t453;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t454;
    *(uint8_t*)0x7fff001fee76 = t455;
    *(uint8_t*)0x7fff001fee75 = t456;
    *(uint8_t*)0x7fff001fee74 = t457;
    *(uint8_t*)0x7fff001fee73 = t458;
    *(uint8_t*)0x7fff001fee72 = t459;
    *(uint8_t*)0x7fff001fee71 = t460;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t461;
    *(uint8_t*)0x7fff001fee96 = t462;
    *(uint8_t*)0x7fff001fee95 = t463;
    *(uint8_t*)0x7fff001fee94 = t464;
    *(uint8_t*)0x7fff001fee93 = t465;
    *(uint8_t*)0x7fff001fee92 = t466;
    *(uint8_t*)0x7fff001fee91 = t467;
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

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t468;
    *(uint8_t*)0x7fff001feece = t469;
    *(uint8_t*)0x7fff001feecd = t470;
    *(uint8_t*)0x7fff001feecc = t471;
    *(uint8_t*)0x7fff001feecb = t472;
    *(uint8_t*)0x7fff001feeca = t473;
    *(uint8_t*)0x7fff001feec9 = t474;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t475;
    *(uint8_t*)0x7fff001fee26 = t476;
    *(uint8_t*)0x7fff001fee25 = t477;
    *(uint8_t*)0x7fff001fee24 = t478;
    *(uint8_t*)0x7fff001fee23 = t479;
    *(uint8_t*)0x7fff001fee22 = t480;
    *(uint8_t*)0x7fff001fee21 = t481;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t482;
    *(uint8_t*)0x7fff001fef2e = t483;
    *(uint8_t*)0x7fff001fef2d = t484;
    *(uint8_t*)0x7fff001fef2c = t485;
    *(uint8_t*)0x7fff001fef2b = t486;
    *(uint8_t*)0x7fff001fef2a = t487;
    *(uint8_t*)0x7fff001fef29 = t488;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t489;
    *(uint8_t*)0x7fff001fef3e = t490;
    *(uint8_t*)0x7fff001fef3d = t491;
    *(uint8_t*)0x7fff001fef3c = t492;
    *(uint8_t*)0x7fff001fef3b = t493;
    *(uint8_t*)0x7fff001fef3a = t494;
    *(uint8_t*)0x7fff001fef39 = t495;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t496;
    *(uint8_t*)0x7fff001fef46 = t497;
    *(uint8_t*)0x7fff001fef45 = t498;
    *(uint8_t*)0x7fff001fef44 = t499;
    *(uint8_t*)0x7fff001fef43 = t500;
    *(uint8_t*)0x7fff001fef42 = t501;
    *(uint8_t*)0x7fff001fef41 = t502;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t503;
    *(uint8_t*)0x7fff001fef66 = t504;
    *(uint8_t*)0x7fff001fef65 = t505;
    *(uint8_t*)0x7fff001fef64 = t506;
    *(uint8_t*)0x7fff001fef63 = t507;
    *(uint8_t*)0x7fff001fef62 = t508;
    *(uint8_t*)0x7fff001fef61 = t509;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t510;
    *(uint8_t*)0x7fff001fef96 = t511;
    *(uint8_t*)0x7fff001fef95 = t512;
    *(uint8_t*)0x7fff001fef94 = t513;
    *(uint8_t*)0x7fff001fef93 = t514;
    *(uint8_t*)0x7fff001fef92 = t515;
    *(uint8_t*)0x7fff001fef91 = t516;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t517;
    *(uint8_t*)0x7fff001fef9e = t518;
    *(uint8_t*)0x7fff001fef9d = t519;
    *(uint8_t*)0x7fff001fef9c = t520;
    *(uint8_t*)0x7fff001fef9b = t521;
    *(uint8_t*)0x7fff001fef9a = t522;
    *(uint8_t*)0x7fff001fef99 = t523;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t524;
    *(uint8_t*)0x7fff001fefb6 = t525;
    *(uint8_t*)0x7fff001fefb5 = t526;
    *(uint8_t*)0x7fff001fefb4 = t527;
    *(uint8_t*)0x7fff001fefb3 = t528;
    *(uint8_t*)0x7fff001fefb2 = t529;
    *(uint8_t*)0x7fff001fefb1 = t530;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14041e75a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a4134d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a4135b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141a41370: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140e157e6: push rbp
    *(uint8_t*)0x7fff001fee37 = t503;
    *(uint8_t*)0x7fff001fee36 = t504;
    *(uint8_t*)0x7fff001fee35 = t505;
    *(uint8_t*)0x7fff001fee34 = t506;
    *(uint8_t*)0x7fff001fee33 = t507;
    *(uint8_t*)0x7fff001fee32 = t508;
    *(uint8_t*)0x7fff001fee31 = t509;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e15823: cmp r12, rax
    *(bytes<0>*)<sym> = 0xc24289e4ce9bd4a1;

    // 0x140e15836: cmp r12, rax
    *(bytes<0>*)<sym> = 0xc24289e4ce9bd4a2;

    // 0x140e1583c: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2853;

    // 0x140e1584d: cmp r12, rax
    *(bytes<0>*)<sym> = 0xec6546943e91536e;

    // 0x140e15854: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2883;

    // 0x140e15862: cmp r12, rax
    *(bytes<0>*)<sym> = 0xec6546943e91536d;

    // 0x140e15878: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2923;

    // 0x140e15923: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3131;

    // 0x140e1594b: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2982;

    // 0x140e159c4: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5a5ebb8522751788;

    // 0x140e159ce: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t531;
    *(uint8_t*)0x7fff001fedee = t532;
    *(uint8_t*)0x7fff001feded = t533;
    *(uint8_t*)0x7fff001fedec = t534;
    *(uint8_t*)0x7fff001fedeb = t535;
    *(uint8_t*)0x7fff001fedea = t536;
    *(uint8_t*)0x7fff001fede9 = t537;
    *(uint64_t*)0x7fff001fede8 = v3348;

    // 0x140e159d6: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t538;
    *(uint8_t*)0x7fff001fedd6 = t539;
    *(uint8_t*)0x7fff001fedd5 = t540;
    *(uint8_t*)0x7fff001fedd4 = t541;
    *(uint8_t*)0x7fff001fedd3 = t542;
    *(uint8_t*)0x7fff001fedd2 = t543;
    *(uint8_t*)0x7fff001fedd1 = t544;
    *(uint64_t*)0x7fff001fedd0 = v3361;

    // 0x140e159de: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t545;
    *(uint8_t*)0x7fff001fedc6 = t546;
    *(uint8_t*)0x7fff001fedc5 = t547;
    *(uint8_t*)0x7fff001fedc4 = t548;
    *(uint8_t*)0x7fff001fedc3 = t549;
    *(uint8_t*)0x7fff001fedc2 = t550;
    *(uint8_t*)0x7fff001fedc1 = t551;
    *(uint64_t*)0x7fff001fedc0 = v3374;

    // 0x140e159e9: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t552;
    *(uint8_t*)0x7fff001fed8e = t553;
    *(uint8_t*)0x7fff001fed8d = t554;
    *(uint8_t*)0x7fff001fed8c = t555;
    *(uint8_t*)0x7fff001fed8b = t556;
    *(uint8_t*)0x7fff001fed8a = t557;
    *(uint8_t*)0x7fff001fed89 = t558;
    *(uint64_t*)0x7fff001fed88 = v3387;

    // 0x140e159fe: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t559;
    *(uint8_t*)0x7fff001fed3e = t560;
    *(uint8_t*)0x7fff001fed3d = t561;
    *(uint8_t*)0x7fff001fed3c = t562;
    *(uint8_t*)0x7fff001fed3b = t563;
    *(uint8_t*)0x7fff001fed3a = t564;
    *(uint8_t*)0x7fff001fed39 = t565;
    *(uint64_t*)0x7fff001fed38 = v3402;

    // 0x140e15a0c: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = t566;
    *(uint8_t*)0x7fff001fed46 = t567;
    *(uint8_t*)0x7fff001fed45 = t568;
    *(uint8_t*)0x7fff001fed44 = t569;
    *(uint8_t*)0x7fff001fed43 = t570;
    *(uint8_t*)0x7fff001fed42 = t571;
    *(uint8_t*)0x7fff001fed41 = t572;
    *(uint64_t*)0x7fff001fed40 = v3415;

    // 0x140e15a1a: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t573;
    *(uint8_t*)0x7fff001fed2e = t574;
    *(uint8_t*)0x7fff001fed2d = t575;
    *(uint8_t*)0x7fff001fed2c = t576;
    *(uint8_t*)0x7fff001fed2b = t577;
    *(uint8_t*)0x7fff001fed2a = t578;
    *(uint8_t*)0x7fff001fed29 = t579;
    *(uint64_t*)0x7fff001fed28 = v3428;

    // 0x140e15a28: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v3346;

    // 0x140e15a2f: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xfd;
    *(uint8_t*)0x7fff001fed36 = 0xa5;
    *(uint8_t*)0x7fff001fed35 = 0x6f;
    *(uint8_t*)0x7fff001fed34 = 0xfd;
    *(uint8_t*)0x7fff001fed33 = 0x92;
    *(uint8_t*)0x7fff001fed32 = 0xef;
    *(uint8_t*)0x7fff001fed31 = 0xce;
    *(uint64_t*)0x7fff001fed30 = v3441;

    // 0x140e15a43: mov qword ptr [rcx + rdi], rbx
    *(uint8_t*)0x7fff001fedbf = t545;
    *(uint8_t*)0x7fff001fedbe = t546;
    *(uint8_t*)0x7fff001fedbd = t547;
    *(uint8_t*)0x7fff001fedbc = t548;
    *(uint8_t*)0x7fff001fedbb = t549;
    *(uint8_t*)0x7fff001fedba = t550;
    *(uint8_t*)0x7fff001fedb9 = t551;
    *(uint64_t*)0x7fff001fedb8 = v3374;

    // 0x140e15a83: mov qword ptr [rdi + rcx], rax
    *(uint8_t*)0x7fff001fedbf = t552;
    *(uint8_t*)0x7fff001fedbe = t553;
    *(uint8_t*)0x7fff001fedbd = t554;
    *(uint8_t*)0x7fff001fedbc = t555;
    *(uint8_t*)0x7fff001fedbb = t556;
    *(uint8_t*)0x7fff001fedba = t557;
    *(uint8_t*)0x7fff001fedb9 = t558;
    *(uint64_t*)0x7fff001fedb8 = v3387;

    // 0x140e15abb: mov qword ptr [rdi + rcx], r13
    *(uint8_t*)0x7fff001fedbf = t566;
    *(uint8_t*)0x7fff001fedbe = t567;
    *(uint8_t*)0x7fff001fedbd = t568;
    *(uint8_t*)0x7fff001fedbc = t569;
    *(uint8_t*)0x7fff001fedbb = t570;
    *(uint8_t*)0x7fff001fedba = t571;
    *(uint8_t*)0x7fff001fedb9 = t572;
    *(uint64_t*)0x7fff001fedb8 = v3415;

    // 0x140e15af3: mov qword ptr [rdi + rcx], rdx
    *(uint8_t*)0x7fff001fedbf = t559;
    *(uint8_t*)0x7fff001fedbe = t560;
    *(uint8_t*)0x7fff001fedbd = t561;
    *(uint8_t*)0x7fff001fedbc = t562;
    *(uint8_t*)0x7fff001fedbb = t563;
    *(uint8_t*)0x7fff001fedba = t564;
    *(uint8_t*)0x7fff001fedb9 = t565;
    *(uint64_t*)0x7fff001fedb8 = v3402;

    // 0x140e15b1c: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3692;

    // 0x140e15b2d: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v2807;

    // 0x140e15b3a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3734;

    // 0x140e15b58: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3764;

    // 0x140e15b69: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v3400;

    // 0x140e15b94: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3849;

    // 0x140e15b9f: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3868;

    // 0x140e15bf9: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v3969;

    // 0x140e15c09: cmp r12, rax
    *(bytes<0>*)<sym> = 0x94d0264671409290;

    // 0x140e15c12: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4005;

    // 0x140e15c57: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4078;

    // 0x140e15d4d: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v4360;

    // 0x140e15d5b: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v4387;

    // 0x140e15d78: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v4421;

    // 0x140e15d94: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4449;

    // 0x140e15e6b: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4704;

    // 0x140e15e8c: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4744;

    // 0x140e15e97: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v4764;

    // 0x140e15eaa: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v2811;

    // 0x140e15ece: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4836;

    // 0x140e15f10: mov qword ptr [r10 + rcx], r9
    *(uint64_t*)0x7fff001fedb8 = v4906;

    // 0x140e15f2e: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4948;

    // 0x140e15f43: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4972;

    // 0x140e15f91: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5080;

    // 0x140e16119: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5558;

    // 0x140e1615e: and edi, 0x57e936c
    *(bytes<0>*)<sym> = t580;

    // 0x140e16166: cmp rcx, rax
    *(bytes<0>*)<sym> = t581;

    // 0x140e1616c: or ebx, edi
    *(bytes<0>*)<sym> = t582;

    // 0x140e1616e: cmp rax, rsi
    *(bytes<0>*)<sym> = t583;

    // 0x140e16171: adc edx, 0
    *(bytes<0>*)<sym> = t584;

    // 0x140e16174: sub edx, ebx
    *(bytes<0>*)<sym> = t585;

    // 0x140e16176: add edx, 0x2bf49b6
    *(bytes<0>*)<sym> = t586;

    // 0x140e16189: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v5741;

    // 0x140e161c5: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5836;

    // 0x140e161e2: mov ecx, r15d
    *(bytes<0>*)<sym> = t587;

    // 0x140e161e5: and ecx, ebx
    *(bytes<0>*)<sym> = t588;

    // 0x140e161ec: mov edx, r15d
    *(bytes<0>*)<sym> = t587;

    // 0x140e161ef: and edx, eax
    *(bytes<0>*)<sym> = t589;

    // 0x140e161f1: add edx, edx
    *(bytes<0>*)<sym> = t590;

    // 0x140e161f3: add eax, r15d
    *(bytes<0>*)<sym> = t591;

    // 0x140e161f6: and eax, ebx
    *(bytes<0>*)<sym> = t592;

    // 0x140e161f8: neg edx
    *(bytes<0>*)<sym> = t593;

    // 0x140e161fa: lea edi, [r10 + rdx]
    *(bytes<0>*)<sym> = t594;

    // 0x140e161fe: add edi, 0x6dabc65
    *(bytes<0>*)<sym> = t595;

    // 0x140e16204: and edi, ebx
    *(bytes<0>*)<sym> = t596;

    // 0x140e1620d: mov r10d, r8d
    *(bytes<0>*)<sym> = t597;

    // 0x140e16210: and r10d, ebx
    *(bytes<0>*)<sym> = t598;

    // 0x140e1621d: and r14d, 0x70412e
    *(bytes<0>*)<sym> = t599;

    // 0x140e16227: cmp edi, eax
    *(bytes<0>*)<sym> = t600;

    // 0x140e16242: mov qword ptr [r15 + r12], r11
    *(uint64_t*)0x7fff001fedb8 = v6029;

    // 0x140e16246: cmp eax, ecx
    *(bytes<0>*)<sym> = t601;

    // 0x140e16248: adc r8d, 0x382097
    *(bytes<0>*)<sym> = t602;

    // 0x140e16252: sub ecx, r14d
    *(bytes<0>*)<sym> = t603;

    // 0x140e16255: sub ecx, r13d
    *(bytes<0>*)<sym> = t604;

    // 0x140e16261: and eax, ebx
    *(bytes<0>*)<sym> = t605;

    // 0x140e16263: and r8d, ebx
    *(bytes<0>*)<sym> = t606;

    // 0x140e16277: or r14d, r13d
    *(bytes<0>*)<sym> = t607;

    // 0x140e16281: cmp eax, r8d
    *(bytes<0>*)<sym> = t608;

    // 0x140e1628c: cmp r8d, r10d
    *(bytes<0>*)<sym> = t609;

    // 0x140e162a7: mov qword ptr [r10 + r8], rcx
    *(uint64_t*)0x7fff001fedb8 = v6193;

    // 0x140e162bd: movzx eax, bl
    *(bytes<0>*)<sym> = t610;
    *(bytes<0>*)<sym> = t611;

    // 0x140e162ec: mov qword ptr [r12], r11
    *(uint64_t*)0x7fff001fee40 = v6282;

    // 0x140e162f0: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t612;
    *(uint8_t*)0x7fff001fee4e = t613;
    *(uint8_t*)0x7fff001fee4d = t614;
    *(uint8_t*)0x7fff001fee4c = t615;
    *(uint8_t*)0x7fff001fee4b = t616;
    *(uint8_t*)0x7fff001fee4a = t617;
    *(uint8_t*)0x7fff001fee49 = t618;
    *(uint64_t*)0x7fff001fee48 = v5878;

    // 0x140e1633b: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t619;
    *(uint8_t*)0x7fff001fee76 = t620;
    *(uint8_t*)0x7fff001fee75 = t621;
    *(uint8_t*)0x7fff001fee74 = t622;
    *(uint8_t*)0x7fff001fee73 = t623;
    *(uint8_t*)0x7fff001fee72 = t624;
    *(uint8_t*)0x7fff001fee71 = t625;
    *(uint64_t*)0x7fff001fee70 = v6400;

    // 0x140e16369: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t626;
    *(uint8_t*)0x7fff001fee96 = t627;
    *(uint8_t*)0x7fff001fee95 = t628;
    *(uint8_t*)0x7fff001fee94 = t629;
    *(uint8_t*)0x7fff001fee93 = t630;
    *(uint8_t*)0x7fff001fee92 = t631;
    *(uint8_t*)0x7fff001fee91 = t632;
    *(uint64_t*)0x7fff001fee90 = v6472;

    // 0x140e1636e: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t633;
    *(uint8_t*)0x7fff001feece = t634;
    *(uint8_t*)0x7fff001feecd = t635;
    *(uint8_t*)0x7fff001feecc = t636;
    *(uint8_t*)0x7fff001feecb = t637;
    *(uint8_t*)0x7fff001feeca = t638;
    *(uint8_t*)0x7fff001feec9 = t639;
    *(uint64_t*)0x7fff001feec8 = v6378;

    // 0x140e16390: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v6524;

    // 0x140e163b0: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t640;
    *(uint8_t*)0x7fff001fef9e = t641;
    *(uint8_t*)0x7fff001fef9d = t642;
    *(uint8_t*)0x7fff001fef9c = t643;
    *(uint8_t*)0x7fff001fef9b = t644;
    *(uint8_t*)0x7fff001fef9a = t645;
    *(uint8_t*)0x7fff001fef99 = t646;
    *(uint64_t*)0x7fff001fef98 = v6559;

    // 0x140e16412: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t647;
    *(uint8_t*)0x7fff001fefb6 = t648;
    *(uint8_t*)0x7fff001fefb5 = t649;
    *(uint8_t*)0x7fff001fefb4 = t650;
    *(uint8_t*)0x7fff001fefb3 = t651;
    *(uint8_t*)0x7fff001fefb2 = t652;
    *(uint8_t*)0x7fff001fefb1 = t653;
    *(uint64_t*)0x7fff001fefb0 = v6685;

    // 0x140e16428: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6706;

    // 0x14249c90e: push rbp
    *(uint8_t*)0x7fff001fee37 = t654;
    *(uint8_t*)0x7fff001fee36 = t655;
    *(uint8_t*)0x7fff001fee35 = t656;
    *(uint8_t*)0x7fff001fee34 = t657;
    *(uint8_t*)0x7fff001fee33 = t658;
    *(uint8_t*)0x7fff001fee32 = t659;
    *(uint8_t*)0x7fff001fee31 = t660;
    *(uint64_t*)0x7fff001fee30 = v6887;

    // 0x14249c929: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6916;

    // 0x14249c951: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf2b20cb7eb54ac8d;

    // 0x14249c957: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v6957;

    // 0x14249c967: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf2b20cb7eb54ac8e;

    // 0x14249ca11: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7161;

    // 0x14249ca25: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v7083;

    // 0x14249ca48: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v7143;

    // 0x14249ca62: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v7270;

    // 0x14249caab: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14249cab2: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7374;

    // 0x14249caf1: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xb42647cfe64391f6;

    // 0x14249cb22: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v7453;

    // 0x14249cb4b: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v7550;

    // 0x14249cb7d: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v7611;

    // 0x14249cb86: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t661;
    *(uint8_t*)0x7fff001fede6 = t662;
    *(uint8_t*)0x7fff001fede5 = t663;
    *(uint8_t*)0x7fff001fede4 = t664;
    *(uint8_t*)0x7fff001fede3 = t665;
    *(uint8_t*)0x7fff001fede2 = t666;
    *(uint8_t*)0x7fff001fede1 = t667;
    *(uint64_t*)0x7fff001fede0 = v7624;

    // 0x14249cb8f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t668;
    *(uint8_t*)0x7fff001fedde = t669;
    *(uint8_t*)0x7fff001feddd = t670;
    *(uint8_t*)0x7fff001feddc = t671;
    *(uint8_t*)0x7fff001feddb = t672;
    *(uint8_t*)0x7fff001fedda = t673;
    *(uint8_t*)0x7fff001fedd9 = t674;
    *(uint64_t*)0x7fff001fedd8 = v7637;

    // 0x14249cb93: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v6280;

    // 0x14249cb9f: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t675;
    *(uint8_t*)0x7fff001fee26 = t676;
    *(uint8_t*)0x7fff001fee25 = t677;
    *(uint8_t*)0x7fff001fee24 = t678;
    *(uint8_t*)0x7fff001fee23 = t679;
    *(uint8_t*)0x7fff001fee22 = t680;
    *(uint8_t*)0x7fff001fee21 = t681;
    *(uint64_t*)0x7fff001fee20 = v7661;

    // 0x14249cbab: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t682;
    *(uint8_t*)0x7fff001fed86 = t683;
    *(uint8_t*)0x7fff001fed85 = t684;
    *(uint8_t*)0x7fff001fed84 = t685;
    *(uint8_t*)0x7fff001fed83 = t686;
    *(uint8_t*)0x7fff001fed82 = t687;
    *(uint8_t*)0x7fff001fed81 = t688;
    *(uint64_t*)0x7fff001fed80 = v7674;

    // 0x14249cbba: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t689;
    *(uint8_t*)0x7fff001fedd6 = t690;
    *(uint8_t*)0x7fff001fedd5 = t691;
    *(uint8_t*)0x7fff001fedd4 = t692;
    *(uint8_t*)0x7fff001fedd3 = t693;
    *(uint8_t*)0x7fff001fedd2 = t694;
    *(uint8_t*)0x7fff001fedd1 = t695;
    *(uint64_t*)0x7fff001fedd0 = v7687;

    // 0x14249cbc6: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t696;
    *(uint8_t*)0x7fff001fedbe = t697;
    *(uint8_t*)0x7fff001fedbd = t698;
    *(uint8_t*)0x7fff001fedbc = t699;
    *(uint8_t*)0x7fff001fedbb = t700;
    *(uint8_t*)0x7fff001fedba = t701;
    *(uint8_t*)0x7fff001fedb9 = t702;
    *(uint64_t*)0x7fff001fedb8 = v7700;

    // 0x14249cbd2: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t703;
    *(uint8_t*)0x7fff001fed7e = t704;
    *(uint8_t*)0x7fff001fed7d = t705;
    *(uint8_t*)0x7fff001fed7c = t706;
    *(uint8_t*)0x7fff001fed7b = t707;
    *(uint8_t*)0x7fff001fed7a = t708;
    *(uint8_t*)0x7fff001fed79 = t709;
    *(uint64_t*)0x7fff001fed78 = v7713;

    // 0x14249cbe1: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t710;
    *(uint8_t*)0x7fff001fedc6 = t711;
    *(uint8_t*)0x7fff001fedc5 = t712;
    *(uint8_t*)0x7fff001fedc4 = t713;
    *(uint8_t*)0x7fff001fedc3 = t714;
    *(uint8_t*)0x7fff001fedc2 = t715;
    *(uint8_t*)0x7fff001fedc1 = t716;
    *(uint64_t*)0x7fff001fedc0 = v7726;

    // 0x14249cbef: mov qword ptr [rcx + r8], rdx
    *(uint64_t*)0x7fff001ff040 = v7603;

    // 0x14249cc7c: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v7834;

    // 0x14249cc93: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6929;

    // 0x14249ccde: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v7422;

    // 0x14249cd03: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t717;
    *(uint8_t*)0x7fff001fedfe = t718;
    *(uint8_t*)0x7fff001fedfd = t719;
    *(uint8_t*)0x7fff001fedfc = t720;
    *(uint8_t*)0x7fff001fedfb = t721;
    *(uint8_t*)0x7fff001fedfa = t722;
    *(uint8_t*)0x7fff001fedf9 = t723;
    *(uint64_t*)0x7fff001fedf8 = v8062;

    // 0x14249cd41: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t724;
    *(uint8_t*)0x7fff001fee0e = t725;
    *(uint8_t*)0x7fff001fee0d = t726;
    *(uint8_t*)0x7fff001fee0c = t727;
    *(uint8_t*)0x7fff001fee0b = t728;
    *(uint8_t*)0x7fff001fee0a = t729;
    *(uint8_t*)0x7fff001fee09 = t730;
    *(uint64_t*)0x7fff001fee08 = v8144;

    // 0x14249cdd1: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v7803;

    // 0x14249ce3a: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v8433;

    // 0x14249ce4f: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v8448;

    // 0x14249ce64: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v8463;

    // 0x14249ce94: mov word ptr [r12 + rdi], ax
    *(uint16_t*)0x7fff001fed40 = 0x16b5;

    // 0x14249cea1: mov dword ptr [rcx + rax], r8d
    *(uint8_t*)0x7fff001fed43 = 0xf5;
    *(uint8_t*)0x7fff001fed42 = 0xf5;
    *(uint8_t*)0x7fff001fed41 = 0x39;
    *(uint32_t*)0x7fff001fed40 = 0xf5f53945;

    // 0x14249ceb9: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe91ef50979cb7012;

    // 0x14249cf3f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8706;

    // 0x14249cfcf: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8876;

    // 0x14249d004: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v8954;

    // 0x14249d012: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v8577;

    // 0x14249d0f1: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v9230;

    // 0x14249d153: cmp r12, rax
    *(bytes<0>*)<sym> = t731;

    // 0x14249d1c0: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v9490;

    // 0x14249d1dc: test r13, r13
    *(bytes<0>*)<sym> = v8851;

    // 0x14249d1e6: and r13d, eax
    *(bytes<0>*)<sym> = t732;

    // 0x14249d213: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v9224;

    // 0x14249d21a: mov eax, r8d
    *(bytes<0>*)<sym> = t733;

    // 0x14249d22b: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t734;
    *(uint8_t*)0x7fff001fedde = t735;
    *(uint8_t*)0x7fff001feddd = t736;
    *(uint8_t*)0x7fff001feddc = t737;
    *(uint8_t*)0x7fff001feddb = t738;
    *(uint8_t*)0x7fff001fedda = t739;
    *(uint8_t*)0x7fff001fedd9 = t740;
    *(uint64_t*)0x7fff001fedd8 = v9638;

    // 0x14249d249: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v9673;

    // 0x14249d27a: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t741;
    *(uint8_t*)0x7fff001fedd6 = t742;
    *(uint8_t*)0x7fff001fedd5 = t743;
    *(uint8_t*)0x7fff001fedd4 = t744;
    *(uint8_t*)0x7fff001fedd3 = t745;
    *(uint8_t*)0x7fff001fedd2 = t746;
    *(uint8_t*)0x7fff001fedd1 = t747;
    *(uint64_t*)0x7fff001fedd0 = v9759;

    // 0x14249d2db: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v9864;

    // 0x14249d2ed: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t748;
    *(uint8_t*)0x7fff001fede6 = t749;
    *(uint8_t*)0x7fff001fede5 = t750;
    *(uint8_t*)0x7fff001fede4 = t751;
    *(uint8_t*)0x7fff001fede3 = t752;
    *(uint8_t*)0x7fff001fede2 = t753;
    *(uint8_t*)0x7fff001fede1 = t754;
    *(uint64_t*)0x7fff001fede0 = v9891;

    // 0x14249d31a: mov ecx, r14d
    *(bytes<0>*)<sym> = t755;

    // 0x14249d31d: and ecx, 0xf914ff4b
    *(bytes<0>*)<sym> = t756;

    // 0x14249d355: and r14d, 0x1fd0d36a
    *(bytes<0>*)<sym> = t757;

    // 0x14249d35e: cmp rax, r8
    *(bytes<0>*)<sym> = t758;

    // 0x14249d365: or edi, r14d
    *(bytes<0>*)<sym> = t759;

    // 0x14249d368: cmp r8, rsi
    *(bytes<0>*)<sym> = t760;

    // 0x14249d376: mov qword ptr [r12], r14
    *(uint64_t*)0x7fff001fee40 = v10079;

    // 0x14249d37e: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t761;
    *(uint8_t*)0x7fff001fee4e = t762;
    *(uint8_t*)0x7fff001fee4d = t763;
    *(uint8_t*)0x7fff001fee4c = t764;
    *(uint8_t*)0x7fff001fee4b = t765;
    *(uint8_t*)0x7fff001fee4a = t766;
    *(uint8_t*)0x7fff001fee49 = t767;
    *(uint64_t*)0x7fff001fee48 = v10092;

    // 0x14249d387: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t768;
    *(uint8_t*)0x7fff001fee76 = t769;
    *(uint8_t*)0x7fff001fee75 = t770;
    *(uint8_t*)0x7fff001fee74 = t771;
    *(uint8_t*)0x7fff001fee73 = t772;
    *(uint8_t*)0x7fff001fee72 = t773;
    *(uint8_t*)0x7fff001fee71 = t774;
    *(uint64_t*)0x7fff001fee70 = v10105;

    // 0x14249d38c: mov qword ptr [r12 + 0x88], r10
    *(uint64_t*)0x7fff001feec8 = v9737;

    // 0x14249d398: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t775;
    *(uint8_t*)0x7fff001fef2e = t776;
    *(uint8_t*)0x7fff001fef2d = t777;
    *(uint8_t*)0x7fff001fef2c = t778;
    *(uint8_t*)0x7fff001fef2b = t779;
    *(uint8_t*)0x7fff001fef2a = t780;
    *(uint8_t*)0x7fff001fef29 = t781;
    *(uint64_t*)0x7fff001fef28 = v10129;

    // 0x14249d3a4: mov qword ptr [r12 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v10142;

    // 0x14249d3ac: mov qword ptr [r12 + 0x150], rbx
    *(uint64_t*)0x7fff001fef90 = v9924;

    // 0x14249d3b4: mov qword ptr [r12 + 0x158], r9
    *(uint64_t*)0x7fff001fef98 = v9948;

    // 0x14249d3bc: adc ecx, 0
    *(bytes<0>*)<sym> = t782;

    // 0x14249d3bf: sub ecx, edi
    *(bytes<0>*)<sym> = t783;

    // 0x14249d3c1: add ecx, 0xfe869b5
    *(bytes<0>*)<sym> = t784;

    // 0x14249d3dc: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t785;
    *(uint8_t*)0x7fff001fefb6 = t786;
    *(uint8_t*)0x7fff001fefb5 = t787;
    *(uint8_t*)0x7fff001fefb4 = t788;
    *(uint8_t*)0x7fff001fefb3 = t789;
    *(uint8_t*)0x7fff001fefb2 = t790;
    *(uint8_t*)0x7fff001fefb1 = t791;
    *(uint64_t*)0x7fff001fefb0 = v10232;

    // 0x14249d443: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v10342;

    // 0x14249d4b1: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10462;

    // 0x14249d4bd: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v10481;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v10606;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t792;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v2644;
    *(uint8_t*)0x7fff001ff026 = v2645;
    *(uint8_t*)0x7fff001ff025 = v2646;
    *(uint8_t*)0x7fff001ff024 = v2647;
    *(uint8_t*)0x7fff001ff023 = v2648;
    *(uint8_t*)0x7fff001ff022 = v2649;
    *(uint8_t*)0x7fff001ff021 = v2650;
    *(uint8_t*)0x7fff001ff020 = v2651;
    *(uint8_t*)0x7fff001ff01f = v10241;
    *(uint8_t*)0x7fff001ff01e = v10242;
    *(uint8_t*)0x7fff001ff01d = v10243;
    *(uint8_t*)0x7fff001ff01c = v10244;
    *(uint8_t*)0x7fff001ff01b = v10245;
    *(uint8_t*)0x7fff001ff01a = v10246;
    *(uint8_t*)0x7fff001ff019 = v10247;
    *(uint128_t*)0x7fff001ff018 = v10692;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t793;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2535;
    *(uint8_t*)0x7fff001fefd6 = v2536;
    *(uint8_t*)0x7fff001fefd5 = v2537;
    *(uint8_t*)0x7fff001fefd4 = v2538;
    *(uint8_t*)0x7fff001fefd3 = v2539;
    *(uint8_t*)0x7fff001fefd2 = v2540;
    *(uint8_t*)0x7fff001fefd1 = v2541;
    *(uint8_t*)0x7fff001fefd0 = v2542;
    *(uint8_t*)0x7fff001fefcf = v2524;
    *(uint8_t*)0x7fff001fefce = v2525;
    *(uint8_t*)0x7fff001fefcd = v2526;
    *(uint8_t*)0x7fff001fefcc = v2527;
    *(uint8_t*)0x7fff001fefcb = v2528;
    *(uint8_t*)0x7fff001fefca = v2529;
    *(uint8_t*)0x7fff001fefc9 = v2530;
    *(uint128_t*)0x7fff001fefc8 = v10843;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t794;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2494;
    *(uint8_t*)0x7fff001fefb6 = v2495;
    *(uint8_t*)0x7fff001fefb5 = v2496;
    *(uint8_t*)0x7fff001fefb4 = v2497;
    *(uint8_t*)0x7fff001fefb3 = v2498;
    *(uint8_t*)0x7fff001fefb2 = v2499;
    *(uint8_t*)0x7fff001fefb1 = v2500;
    *(uint8_t*)0x7fff001fefaf = v2483;
    *(uint8_t*)0x7fff001fefae = v2484;
    *(uint8_t*)0x7fff001fefad = v2485;
    *(uint8_t*)0x7fff001fefac = v2486;
    *(uint8_t*)0x7fff001fefab = v2487;
    *(uint8_t*)0x7fff001fefaa = v2488;
    *(uint8_t*)0x7fff001fefa9 = v2489;
    *(uint128_t*)0x7fff001fefa8 = v10904;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t795;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2472;
    *(uint8_t*)0x7fff001fefa6 = v2473;
    *(uint8_t*)0x7fff001fefa5 = v2474;
    *(uint8_t*)0x7fff001fefa4 = v2475;
    *(uint8_t*)0x7fff001fefa3 = v2476;
    *(uint8_t*)0x7fff001fefa2 = v2477;
    *(uint8_t*)0x7fff001fefa1 = v2478;
    *(uint8_t*)0x7fff001fef9f = v10145;
    *(uint8_t*)0x7fff001fef9e = v10146;
    *(uint8_t*)0x7fff001fef9d = v10147;
    *(uint8_t*)0x7fff001fef9c = v10148;
    *(uint8_t*)0x7fff001fef9b = v10149;
    *(uint8_t*)0x7fff001fef9a = v10150;
    *(uint8_t*)0x7fff001fef99 = v10151;
    *(uint128_t*)0x7fff001fef98 = v10935;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t796;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v10132;
    *(uint8_t*)0x7fff001fef96 = v10133;
    *(uint8_t*)0x7fff001fef95 = v10134;
    *(uint8_t*)0x7fff001fef94 = v10135;
    *(uint8_t*)0x7fff001fef93 = v10136;
    *(uint8_t*)0x7fff001fef92 = v10137;
    *(uint8_t*)0x7fff001fef91 = v10138;
    *(uint8_t*)0x7fff001fef8f = v2431;
    *(uint8_t*)0x7fff001fef8e = v2432;
    *(uint8_t*)0x7fff001fef8d = v2433;
    *(uint8_t*)0x7fff001fef8c = v2434;
    *(uint8_t*)0x7fff001fef8b = v2435;
    *(uint8_t*)0x7fff001fef8a = v2436;
    *(uint8_t*)0x7fff001fef89 = v2437;
    *(uint128_t*)0x7fff001fef88 = v10966;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x40;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x3d;
    *(uint128_t*)0x7fff001fef68 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x7f;
    *(uint8_t*)0x7fff001fef54 = 0xff;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x1f;
    *(uint8_t*)0x7fff001fef51 = 0xf0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x2;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t797;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2184;
    *(uint8_t*)0x7fff001fef06 = v2185;
    *(uint8_t*)0x7fff001fef05 = v2186;
    *(uint8_t*)0x7fff001fef04 = v2187;
    *(uint8_t*)0x7fff001fef03 = v2188;
    *(uint8_t*)0x7fff001fef02 = v2189;
    *(uint8_t*)0x7fff001fef01 = v2190;
    *(uint8_t*)0x7fff001feeff = v6481;
    *(uint8_t*)0x7fff001feefe = v6482;
    *(uint8_t*)0x7fff001feefd = v6483;
    *(uint8_t*)0x7fff001feefc = v6484;
    *(uint8_t*)0x7fff001feefb = v6485;
    *(uint8_t*)0x7fff001feefa = v6486;
    *(uint8_t*)0x7fff001feef9 = v6487;
    *(uint128_t*)0x7fff001feef8 = v11237;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x60;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x4;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t798;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feee7 = v2143;
    *(uint8_t*)0x7fff001feee6 = v2144;
    *(uint8_t*)0x7fff001feee5 = v2145;
    *(uint8_t*)0x7fff001feee4 = v2146;
    *(uint8_t*)0x7fff001feee3 = v2147;
    *(uint8_t*)0x7fff001feee2 = v2148;
    *(uint8_t*)0x7fff001feee1 = v2149;
    *(uint8_t*)0x7fff001feee0 = v2150;
    *(uint8_t*)0x7fff001feedf = v10108;
    *(uint8_t*)0x7fff001feede = v10109;
    *(uint8_t*)0x7fff001feedd = v10110;
    *(uint8_t*)0x7fff001feedc = v10111;
    *(uint8_t*)0x7fff001feedb = v10112;
    *(uint8_t*)0x7fff001feeda = v10113;
    *(uint8_t*)0x7fff001feed9 = v10114;
    *(uint128_t*)0x7fff001feed8 = v11298;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t799;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v10095;
    *(uint8_t*)0x7fff001feeb6 = v10096;
    *(uint8_t*)0x7fff001feeb5 = v10097;
    *(uint8_t*)0x7fff001feeb4 = v10098;
    *(uint8_t*)0x7fff001feeb3 = v10099;
    *(uint8_t*)0x7fff001feeb2 = v10100;
    *(uint8_t*)0x7fff001feeb1 = v10101;
    *(uint8_t*)0x7fff001feeaf = v10082;
    *(uint8_t*)0x7fff001feeae = v10083;
    *(uint8_t*)0x7fff001feead = v10084;
    *(uint8_t*)0x7fff001feeac = v10085;
    *(uint8_t*)0x7fff001feeab = v10086;
    *(uint8_t*)0x7fff001feeaa = v10087;
    *(uint8_t*)0x7fff001feea9 = v10088;
    *(uint128_t*)0x7fff001feea8 = v11389;

    // 0x141a1bd18: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001feea8 = v11444;

    // 0x141a1bd29: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff04f = 0xe6;
    *(uint8_t*)0x7fff001ff04e = 0xd6;
    *(uint8_t*)0x7fff001ff04d = 0x1;
    *(uint8_t*)0x7fff001ff04c = 0x79;
    *(uint8_t*)0x7fff001ff04b = 0x7;
    *(uint8_t*)0x7fff001ff04a = 0xce;
    *(uint8_t*)0x7fff001ff049 = 0x4f;
    *(uint64_t*)0x7fff001ff048 = v11465;

    // 0x140e157e6: push rbp
    *(uint8_t*)0x7fff001fee97 = t800;
    *(uint8_t*)0x7fff001fee96 = t801;
    *(uint8_t*)0x7fff001fee95 = t802;
    *(uint8_t*)0x7fff001fee94 = t803;
    *(uint8_t*)0x7fff001fee93 = t804;
    *(uint8_t*)0x7fff001fee92 = t805;
    *(uint8_t*)0x7fff001fee91 = t806;
    *(uint64_t*)0x7fff001fee90 = v10602;

    // 0x140e15823: cmp r12, rax
    *(bytes<0>*)<sym> = 0x5ab35ab3538db2c3;

    // 0x140e15826: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee8e = 0x0;

    // 0x140e15836: cmp r12, rax
    *(bytes<0>*)<sym> = 0x5ab35ab3538db2c4;

    // 0x140e1583c: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee68 = v11574;

    // 0x140e1584d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x84d61762c3833190;

    // 0x140e15854: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee60 = v11604;

    // 0x140e15862: cmp r12, rax
    *(bytes<0>*)<sym> = 0x84d61762c383318f;

    // 0x140e15878: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee80 = v11644;

    // 0x140e15923: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee70 = v11852;

    // 0x140e1594b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v11703;

    // 0x140e159c4: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5a5ebb8522751788;

    // 0x140e159ce: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fee4f = t807;
    *(uint8_t*)0x7fff001fee4e = t808;
    *(uint8_t*)0x7fff001fee4d = t809;
    *(uint8_t*)0x7fff001fee4c = t810;
    *(uint8_t*)0x7fff001fee4b = t811;
    *(uint8_t*)0x7fff001fee4a = t812;
    *(uint8_t*)0x7fff001fee49 = t813;
    *(uint64_t*)0x7fff001fee48 = v12069;

    // 0x140e159d6: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fee37 = t814;
    *(uint8_t*)0x7fff001fee36 = t815;
    *(uint8_t*)0x7fff001fee35 = t816;
    *(uint8_t*)0x7fff001fee34 = t817;
    *(uint8_t*)0x7fff001fee33 = t818;
    *(uint8_t*)0x7fff001fee32 = t819;
    *(uint8_t*)0x7fff001fee31 = t820;
    *(uint64_t*)0x7fff001fee30 = v12082;

    // 0x140e159de: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fee27 = t821;
    *(uint8_t*)0x7fff001fee26 = t822;
    *(uint8_t*)0x7fff001fee25 = t823;
    *(uint8_t*)0x7fff001fee24 = t824;
    *(uint8_t*)0x7fff001fee23 = t825;
    *(uint8_t*)0x7fff001fee22 = t826;
    *(uint8_t*)0x7fff001fee21 = t827;
    *(uint64_t*)0x7fff001fee20 = v12095;

    // 0x140e159e9: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12108;

    // 0x140e159fe: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v12123;

    // 0x140e15a0c: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v12136;

    // 0x140e15a1a: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed8f = t828;
    *(uint8_t*)0x7fff001fed8e = t829;
    *(uint8_t*)0x7fff001fed8d = t830;
    *(uint8_t*)0x7fff001fed8c = t831;
    *(uint8_t*)0x7fff001fed8b = t832;
    *(uint8_t*)0x7fff001fed8a = t833;
    *(uint8_t*)0x7fff001fed89 = t834;
    *(uint64_t*)0x7fff001fed88 = v12149;

    // 0x140e15a28: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v12067;

    // 0x140e15a2f: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v12162;

    // 0x140e15a43: mov qword ptr [rcx + rdi], rbx
    *(uint8_t*)0x7fff001fee1f = t821;
    *(uint8_t*)0x7fff001fee1e = t822;
    *(uint8_t*)0x7fff001fee1d = t823;
    *(uint8_t*)0x7fff001fee1c = t824;
    *(uint8_t*)0x7fff001fee1b = t825;
    *(uint8_t*)0x7fff001fee1a = t826;
    *(uint8_t*)0x7fff001fee19 = t827;
    *(uint64_t*)0x7fff001fee18 = v12095;

    // 0x140e15a83: mov qword ptr [rdi + rcx], rax
    *(uint64_t*)0x7fff001fee18 = v12108;

    // 0x140e15abb: mov qword ptr [rdi + rcx], r13
    *(uint64_t*)0x7fff001fee18 = v12136;

    // 0x140e15af3: mov qword ptr [rdi + rcx], rdx
    *(uint64_t*)0x7fff001fee18 = v12123;

    // 0x140e15b1c: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fedbf = 0x7e;
    *(uint8_t*)0x7fff001fedbe = 0x70;
    *(uint8_t*)0x7fff001fedbd = 0x1a;
    *(uint8_t*)0x7fff001fedbc = 0x9f;
    *(uint8_t*)0x7fff001fedbb = 0x54;
    *(uint8_t*)0x7fff001fedba = 0x16;
    *(uint8_t*)0x7fff001fedb9 = 0x79;
    *(uint64_t*)0x7fff001fedb8 = v12413;

    // 0x140e15b2d: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v11528;

    // 0x140e15b3a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee77 = 0x81;
    *(uint8_t*)0x7fff001fee76 = 0x90;
    *(uint8_t*)0x7fff001fee75 = 0x65;
    *(uint8_t*)0x7fff001fee74 = 0x5f;
    *(uint8_t*)0x7fff001fee73 = 0xac;
    *(uint8_t*)0x7fff001fee72 = 0x9;
    *(uint8_t*)0x7fff001fee71 = 0x76;
    *(uint64_t*)0x7fff001fee70 = v12455;

    // 0x140e15b58: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee78 = v12485;

    // 0x140e15b69: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v12121;

    // 0x140e15b94: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee80 = v12570;

    // 0x140e15b9f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fedcf = 0xc3;
    *(uint8_t*)0x7fff001fedce = 0xc8;
    *(uint8_t*)0x7fff001fedcd = 0x97;
    *(uint8_t*)0x7fff001fedcc = 0x9;
    *(uint8_t*)0x7fff001fedcb = 0xe8;
    *(uint8_t*)0x7fff001fedca = 0x1a;
    *(uint8_t*)0x7fff001fedc9 = 0x7c;
    *(uint64_t*)0x7fff001fedc8 = v12589;

    // 0x140e15bf9: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fee2f = 0xfa;
    *(uint8_t*)0x7fff001fee2e = 0x8f;
    *(uint8_t*)0x7fff001fee2d = 0x7a;
    *(uint8_t*)0x7fff001fee2c = 0x1f;
    *(uint8_t*)0x7fff001fee2b = 0xdc;
    *(uint8_t*)0x7fff001fee2a = 0x98;
    *(uint8_t*)0x7fff001fee29 = 0x98;
    *(uint64_t*)0x7fff001fee28 = v12690;

    // 0x140e15c09: cmp r12, rax
    *(bytes<0>*)<sym> = 0x2d40f714f63270b2;

    // 0x140e15c12: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fee58 = v12726;

    // 0x140e15c57: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x72;
    *(uint8_t*)0x7fff001fedd6 = 0x9b;
    *(uint8_t*)0x7fff001fedd5 = 0x96;
    *(uint8_t*)0x7fff001fedd4 = 0xd4;
    *(uint8_t*)0x7fff001fedd3 = 0x1e;
    *(uint8_t*)0x7fff001fedd2 = 0x3f;
    *(uint8_t*)0x7fff001fedd1 = 0x37;
    *(uint64_t*)0x7fff001fedd0 = v12799;

    // 0x140e15d4d: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001feddf = 0x74;
    *(uint8_t*)0x7fff001fedde = 0x74;
    *(uint8_t*)0x7fff001feddd = 0xa6;
    *(uint8_t*)0x7fff001feddc = 0xed;
    *(uint8_t*)0x7fff001feddb = 0xa6;
    *(uint8_t*)0x7fff001fedda = 0x37;
    *(uint8_t*)0x7fff001fedd9 = 0x74;
    *(uint64_t*)0x7fff001fedd8 = v13081;

    // 0x140e15d5b: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fede7 = 0x8b;
    *(uint8_t*)0x7fff001fede6 = 0x8b;
    *(uint8_t*)0x7fff001fede5 = 0xd9;
    *(uint8_t*)0x7fff001fede4 = 0x11;
    *(uint8_t*)0x7fff001fede3 = 0x59;
    *(uint8_t*)0x7fff001fede2 = 0xe8;
    *(uint8_t*)0x7fff001fede1 = 0x79;
    *(uint64_t*)0x7fff001fede0 = v13108;

    // 0x140e15d78: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v13142;

    // 0x140e15d8e: and ecx, r13d
    *(bytes<0>*)<sym> = t835;

    // 0x140e15d94: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee67 = t836;
    *(uint8_t*)0x7fff001fee66 = t837;
    *(uint8_t*)0x7fff001fee65 = t838;
    *(uint8_t*)0x7fff001fee64 = t839;
    *(uint8_t*)0x7fff001fee63 = t840;
    *(uint8_t*)0x7fff001fee62 = t841;
    *(uint8_t*)0x7fff001fee61 = t842;
    *(uint64_t*)0x7fff001fee60 = v13171;

    // 0x140e15e6b: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fedff = 0xcf;
    *(uint8_t*)0x7fff001fedfe = 0x92;
    *(uint8_t*)0x7fff001fedfd = 0x2;
    *(uint8_t*)0x7fff001fedfc = 0xf2;
    *(uint8_t*)0x7fff001fedfb = 0xf0;
    *(uint8_t*)0x7fff001fedfa = 0xbd;
    *(uint8_t*)0x7fff001fedf9 = 0x14;
    *(uint64_t*)0x7fff001fedf8 = v13426;

    // 0x140e15e8c: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x41;
    *(uint8_t*)0x7fff001fedf6 = 0x53;
    *(uint8_t*)0x7fff001fedf5 = 0xca;
    *(uint8_t*)0x7fff001fedf4 = 0x1c;
    *(uint8_t*)0x7fff001fedf3 = 0x79;
    *(uint8_t*)0x7fff001fedf2 = 0x79;
    *(uint8_t*)0x7fff001fedf1 = 0x47;
    *(uint64_t*)0x7fff001fedf0 = v13466;

    // 0x140e15e97: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fee17 = t843;
    *(uint8_t*)0x7fff001fee16 = t844;
    *(uint8_t*)0x7fff001fee15 = t845;
    *(uint8_t*)0x7fff001fee14 = t846;
    *(uint8_t*)0x7fff001fee13 = t847;
    *(uint8_t*)0x7fff001fee12 = t848;
    *(uint8_t*)0x7fff001fee11 = t849;
    *(uint64_t*)0x7fff001fee10 = v13486;

    // 0x140e15ea1: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee8f = 0xe6;

    // 0x140e15eaa: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fee0f = 0xe6;
    *(uint8_t*)0x7fff001fee0e = 0xd6;
    *(uint8_t*)0x7fff001fee0d = 0x1;
    *(uint8_t*)0x7fff001fee0c = 0x79;
    *(uint8_t*)0x7fff001fee0b = 0x7;
    *(uint8_t*)0x7fff001fee0a = 0xce;
    *(uint8_t*)0x7fff001fee09 = 0x4f;
    *(uint64_t*)0x7fff001fee08 = v11532;

    // 0x140e15ece: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v13558;

    // 0x140e15f10: mov qword ptr [r10 + rcx], r9
    *(uint64_t*)0x7fff001fee18 = v13628;

    // 0x140e15f2e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee6f = 0xa2;
    *(uint8_t*)0x7fff001fee6e = 0x71;
    *(uint8_t*)0x7fff001fee6d = 0xb0;
    *(uint8_t*)0x7fff001fee6c = 0x65;
    *(uint8_t*)0x7fff001fee6b = 0x6;
    *(uint8_t*)0x7fff001fee6a = 0x39;
    *(uint8_t*)0x7fff001fee69 = 0xda;
    *(uint64_t*)0x7fff001fee68 = v13670;

    // 0x140e15f43: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v13694;

    // 0x140e15f91: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee7f = t850;
    *(uint8_t*)0x7fff001fee7e = t851;
    *(uint8_t*)0x7fff001fee7d = t852;
    *(uint8_t*)0x7fff001fee7c = t853;
    *(uint8_t*)0x7fff001fee7b = t854;
    *(uint8_t*)0x7fff001fee7a = t855;
    *(uint8_t*)0x7fff001fee79 = t856;
    *(uint64_t*)0x7fff001fee78 = v13802;

    // 0x140e16119: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee7f = t857;
    *(uint8_t*)0x7fff001fee7e = t858;
    *(uint8_t*)0x7fff001fee7d = t859;
    *(uint8_t*)0x7fff001fee7c = t860;
    *(uint8_t*)0x7fff001fee7b = t861;
    *(uint8_t*)0x7fff001fee7a = t862;
    *(uint8_t*)0x7fff001fee79 = t863;
    *(uint64_t*)0x7fff001fee78 = v14280;

    // 0x140e1615e: and edi, 0x57e936c
    *(bytes<0>*)<sym> = t864;

    // 0x140e16166: cmp rcx, rax
    *(bytes<0>*)<sym> = t865;

    // 0x140e1616c: or ebx, edi
    *(bytes<0>*)<sym> = t866;

    // 0x140e1616e: cmp rax, rsi
    *(bytes<0>*)<sym> = t867;

    // 0x140e16171: adc edx, 0
    *(bytes<0>*)<sym> = t868;

    // 0x140e16174: sub edx, ebx
    *(bytes<0>*)<sym> = t869;

    // 0x140e16176: add edx, 0x2bf49b6
    *(bytes<0>*)<sym> = t870;

    // 0x140e16189: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v14463;

    // 0x140e161c5: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v14558;

    // 0x140e16227: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e16242: mov qword ptr [r15 + r12], r11
    *(uint64_t*)0x7fff001fee18 = v14737;

    // 0x140e16246: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x6dabc65;

    // 0x140e16281: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e1628c: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x382097;

    // 0x140e162a7: mov qword ptr [r10 + r8], rcx
    *(uint8_t*)0x7fff001fee1f = 0x72;
    *(uint8_t*)0x7fff001fee1e = 0x9b;
    *(uint8_t*)0x7fff001fee1d = 0x96;
    *(uint8_t*)0x7fff001fee1c = 0xd4;
    *(uint8_t*)0x7fff001fee1b = 0x1e;
    *(uint8_t*)0x7fff001fee1a = 0x3f;
    *(uint8_t*)0x7fff001fee19 = 0x37;
    *(uint64_t*)0x7fff001fee18 = v14895;

    // 0x140e162ec: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001feeaf = t871;
    *(uint8_t*)0x7fff001feeae = t872;
    *(uint8_t*)0x7fff001feead = t873;
    *(uint8_t*)0x7fff001feeac = t874;
    *(uint8_t*)0x7fff001feeab = t875;
    *(uint8_t*)0x7fff001feeaa = t876;
    *(uint8_t*)0x7fff001feea9 = t877;
    *(uint64_t*)0x7fff001feea8 = v14982;

    // 0x140e162f0: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001feeb7 = t878;
    *(uint8_t*)0x7fff001feeb6 = t879;
    *(uint8_t*)0x7fff001feeb5 = t880;
    *(uint8_t*)0x7fff001feeb4 = t881;
    *(uint8_t*)0x7fff001feeb3 = t882;
    *(uint8_t*)0x7fff001feeb2 = t883;
    *(uint8_t*)0x7fff001feeb1 = t884;
    *(uint64_t*)0x7fff001feeb0 = v14600;

    // 0x140e1633b: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001feedf = t885;
    *(uint8_t*)0x7fff001feede = t886;
    *(uint8_t*)0x7fff001feedd = t887;
    *(uint8_t*)0x7fff001feedc = t888;
    *(uint8_t*)0x7fff001feedb = t889;
    *(uint8_t*)0x7fff001feeda = t890;
    *(uint8_t*)0x7fff001feed9 = t891;
    *(uint64_t*)0x7fff001feed8 = v15100;

    // 0x140e16369: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001feeff = t892;
    *(uint8_t*)0x7fff001feefe = t893;
    *(uint8_t*)0x7fff001feefd = t894;
    *(uint8_t*)0x7fff001feefc = t895;
    *(uint8_t*)0x7fff001feefb = t896;
    *(uint8_t*)0x7fff001feefa = t897;
    *(uint8_t*)0x7fff001feef9 = t898;
    *(uint64_t*)0x7fff001feef8 = v15172;

    // 0x140e1636e: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001fef37 = t899;
    *(uint8_t*)0x7fff001fef36 = t900;
    *(uint8_t*)0x7fff001fef35 = t901;
    *(uint8_t*)0x7fff001fef34 = t902;
    *(uint8_t*)0x7fff001fef33 = t903;
    *(uint8_t*)0x7fff001fef32 = t904;
    *(uint8_t*)0x7fff001fef31 = t905;
    *(uint64_t*)0x7fff001fef30 = v15078;

    // 0x140e16390: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef9f = t906;
    *(uint8_t*)0x7fff001fef9e = t907;
    *(uint8_t*)0x7fff001fef9d = t908;
    *(uint8_t*)0x7fff001fef9c = t909;
    *(uint8_t*)0x7fff001fef9b = t910;
    *(uint8_t*)0x7fff001fef9a = t911;
    *(uint8_t*)0x7fff001fef99 = t912;
    *(uint64_t*)0x7fff001fef98 = v15224;

    // 0x140e163b0: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001ff007 = t913;
    *(uint8_t*)0x7fff001ff006 = t914;
    *(uint8_t*)0x7fff001ff005 = t915;
    *(uint8_t*)0x7fff001ff004 = t916;
    *(uint8_t*)0x7fff001ff003 = t917;
    *(uint8_t*)0x7fff001ff002 = t918;
    *(uint8_t*)0x7fff001ff001 = t919;
    *(uint64_t*)0x7fff001ff000 = v15259;

    // 0x140e16412: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001ff01f = t920;
    *(uint8_t*)0x7fff001ff01e = t921;
    *(uint8_t*)0x7fff001ff01d = t922;
    *(uint8_t*)0x7fff001ff01c = t923;
    *(uint8_t*)0x7fff001ff01b = t924;
    *(uint8_t*)0x7fff001ff01a = t925;
    *(uint8_t*)0x7fff001ff019 = t926;
    *(uint64_t*)0x7fff001ff018 = v15385;

    // 0x140e16428: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001ff047 = 0x6c;
    *(uint8_t*)0x7fff001ff046 = 0x52;
    *(uint8_t*)0x7fff001ff045 = 0x36;
    *(uint8_t*)0x7fff001ff044 = 0xfa;
    *(uint8_t*)0x7fff001ff043 = 0xdd;
    *(uint8_t*)0x7fff001ff042 = 0x81;
    *(uint8_t*)0x7fff001ff041 = 0xab;
    *(uint64_t*)0x7fff001ff040 = v15406;

    // 0x14042d5c7: call 0x14038d18e
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x1;
    *(uint8_t*)0x7fff001feea3 = 0x40;
    *(uint8_t*)0x7fff001feea2 = 0x42;
    *(uint8_t*)0x7fff001feea1 = 0xd5;
    *(uint64_t*)0x7fff001feea0 = 0x14042d5cc;
```
