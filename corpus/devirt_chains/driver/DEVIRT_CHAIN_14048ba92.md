# Devirtualized pseudocode — chain driver_14048ba92

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048ba92` |
| seed | `0x73a2b0d4a410f473` |
| insns_emulated | `4000` |
| expected_insns | `2130` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd253e8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2005 |
| raw mem_writes | 5553 |
| stmts after lifting | 4096 |
| constant-only writes before fold | 2163 |
| constant-only writes after fold  | 2163 |
| byte-stores coalesced | 202 |
| stmts killed by DCE | 1536 |
| CSE duplicate RHS avoided | 101 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.59 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd253ea
```

## CSE common sub-expressions

```
    t1 = (v2967 ^ v2053)
    t2 = (v5175 ^ v5171)
    t3 = (v5177 * v5171)
    t4 = (v5188 >> 0x3c)
    t5 = (v5197 >> 0x20)
    t6 = (v5199 >> (zext<64>(extract<7:0>(v5190)) & 0x3f))
    t7 = (v5215 ^ v5213)
    t8 = (v5217 * v5213)
    t9 = (v5228 >> 0x3c)
   t10 = (v5237 >> 0x20)
   t11 = (v5239 >> (zext<64>(extract<7:0>(v5230)) & 0x3f))
   t12 = (v5206 ^ v5184)
   t13 = (v5253 * v5171)
   t14 = (v5246 ^ v5224)
   t15 = (v5264 * v5213)
   t16 = (v5271 ^ v5260)
   t17 = (v5324 ^ v5322)
   t18 = (v5326 * v5322)
   t19 = (v5337 >> 0x3c)
   t20 = (v5346 >> 0x20)
   t21 = (v5348 >> (zext<64>(extract<7:0>(v5339)) & 0x3f))
   t22 = (v5355 ^ v5333)
   t23 = (v5362 * v5322)
   t24 = (v5369 ^ v5260)
   t25 = (v5396 ^ v5394)
   t26 = (v5398 * v5394)
   t27 = (v5409 >> 0x3c)
   t28 = (v5418 >> 0x20)
   t29 = (v5420 >> (zext<64>(extract<7:0>(v5411)) & 0x3f))
   t30 = (v5427 ^ v5405)
   t31 = (v5434 * v5394)
   t32 = (v5441 ^ v5260)
   t33 = concat(0xa35daa76d3958c, ((v5460 == 1) ? 0x1 : 0x0))
   t34 = (v5173 ^ v5485)
   t35 = (v5487 * v5485)
   t36 = (v5498 >> 0x3c)
   t37 = (v5507 >> 0x20)
   t38 = (v5511 >> (zext<64>(extract<7:0>(v5500)) & 0x3f))
   t39 = (v5518 ^ v5509)
   t40 = (v5542 * v5485)
   t41 = (v5549 ^ v5260)
   t42 = (v5600 + v5592)
   t43 = concat(0xf9061c3c371413, ((v5388 == 1) ? 0x1 : 0x0))
   t44 = concat(0xf9061c3c371413, (((v5388 == 1) ? 0x1 : 0x0) & ((v5316 == 1) ? 0x1 : 0x0)))
   t45 = concat(0xf9061c3c371413, ((((v5388 == 1) ? 0x1 : 0x0) & ((v5316 == 1) ? 0x1 : 0x0)) & ((v5460 == 1) ? 0x1 : 0x0)))
   t46 = zext<?>(v5677)
   t47 = -(v5785)
   t48 = (v5753 - v5785)
   t49 = (v5906 - v5904)
   t50 = (v5908 + v3153)
   t51 = (v5924 - v5904)
   t52 = (v5936 + v5904)
   t53 = (v5916 - v5936)
   t54 = (v5926 - v5936)
   t55 = zext<?>(v5996)
   t56 = zext<?>(v6004)
   t57 = zext<?>(v6026)
   t58 = (v6041 >> 0x1d)
   t59 = zext<?>(v6068)
   t60 = zext<?>(v6071)
   t61 = concat(0x0, (((~(v6088) & ~(v6092)) == 1) ? 0x1 : 0x0))
   t62 = concat(0x0, (((~(v6105) & ~(v6109)) == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v6113)
   t64 = zext<?>(v6124)
   t65 = zext<?>(v6132)
   t66 = zext<?>(v6141)
   t67 = zext<?>(v6150)
   t68 = (v6142 << 0x1d)
   t69 = (v5994 >> 0x3a)
   t70 = concat(0x0, extract<7:0>(v6179))
   t71 = concat(0x0, (((~(v6197) & ~(v6201)) == 1) ? 0x1 : 0x0))
   t72 = zext<?>(v6205)
   t73 = concat(extract<63:8>(v6206), ((v6219 == 1) ? 0x1 : 0x0))
   t74 = concat(0x0, ((((~(v6088) & ~(v6092)) == 1) ? 0x1 : 0x0) & ((v6219 == 1) ? 0x1 : 0x0)))
   t75 = concat(0x0, (((((~(v6088) & ~(v6092)) == 1) ? 0x1 : 0x0) & ((v6219 == 1) ? 0x1 : 0x0)) | (((~(v6197) & ~(v6201)) == 1) ? 0x1 : 0x0)))
   t76 = concat(extract<63:8>(v6260), (((~(v6239) & ~(v6243)) == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v6286)
   t78 = zext<?>(v6295)
   t79 = concat(extract<63:8>(v6296), ((v6309 == 1) ? 0x1 : 0x0))
   t80 = concat(0x0, (extract<7:0>(v6179) + (((((~(v6088) & ~(v6092)) == 1) ? 0x1 : 0x0) & ((v6219 == 1) ? 0x1 : 0x0)) | (((~(v6197) & ~(v6201)) == 1) ? 0x1 : 0x0))))
   t81 = concat(0x0, ((((~(v6105) & ~(v6109)) == 1) ? 0x1 : 0x0) & ((v6309 == 1) ? 0x1 : 0x0)))
   t82 = concat(0x0, (((((~(v6105) & ~(v6109)) == 1) ? 0x1 : 0x0) & ((v6309 == 1) ? 0x1 : 0x0)) | (((~(v6239) & ~(v6243)) == 1) ? 0x1 : 0x0)))
   t83 = concat(0x0, ((((((~(v6105) & ~(v6109)) == 1) ? 0x1 : 0x0) & ((v6309 == 1) ? 0x1 : 0x0)) | (((~(v6239) & ~(v6243)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6179)))
   t84 = concat(0x0, ((extract<7:0>(v6179) + (((((~(v6088) & ~(v6092)) == 1) ? 0x1 : 0x0) & ((v6219 == 1) ? 0x1 : 0x0)) | (((~(v6197) & ~(v6201)) == 1) ? 0x1 : 0x0))) - ((((((~(v6105) & ~(v6109)) == 1) ? 0x1 : 0x0) & ((v6309 == 1) ? 0x1 : 0x0)) | (((~(v6239) & ~(v6243)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6179))))
   t85 = (v6165 & v6359)
   t86 = zext<?>(v6369)
   t87 = (v6370 << 0x3a)
   t88 = (v6361 | v6372)
   t89 = (v6413 - v6379)
   t90 = (v6423 + v6379)
   t91 = (v6497 & 0xffffffffffffff00)
   t92 = (v6692 * v6506)
   t93 = (v6506 - v6495)
   t94 = (v6694 - v6495)
   t95 = concat(0x0, ((v5460 == 1) ? 0x1 : 0x0))
   t96 = concat(0x0, (((v5460 == 1) ? 0x1 : 0x0) & ((v5388 == 1) ? 0x1 : 0x0)))
   t97 = concat(0x0, ((((v5460 == 1) ? 0x1 : 0x0) & ((v5388 == 1) ? 0x1 : 0x0)) & ((v5316 == 1) ? 0x1 : 0x0)))
   t98 = zext<?>(v6998)
   t99 = (v7143 - v7137)
  t100 = (v7127 - v7137)
  t101 = (v9491 ^ v9487)
  t102 = (v9493 * v9487)
  t103 = (v9504 >> 0x3c)
  t104 = (v9513 >> 0x20)
  t105 = (v9515 >> (zext<64>(extract<7:0>(v9506)) & 0x3f))
  t106 = (v9522 ^ v9500)
  t107 = (v9552 * v9487)
  t108 = (v9565 ^ v9563)
  t109 = (v9567 * v9563)
  t110 = (v9578 >> 0x3c)
  t111 = (v9587 >> 0x20)
  t112 = (v9589 >> (zext<64>(extract<7:0>(v9580)) & 0x3f))
  t113 = (v9596 ^ v9574)
  t114 = (v9603 * v9563)
  t115 = (v9610 ^ v9559)
  t116 = (v9623 ^ v9621)
  t117 = (v9625 * v9621)
  t118 = (v9636 >> 0x3c)
  t119 = (v9645 >> 0x20)
  t120 = (v9647 >> (zext<64>(extract<7:0>(v9638)) & 0x3f))
  t121 = (v9661 + v9614)
  t122 = (v9654 ^ v9632)
  t123 = (v9671 * v9621)
  t124 = (v9678 ^ v9559)
  t125 = (v9691 ^ v9689)
  t126 = (v9693 * v9689)
  t127 = (v9704 >> 0x3c)
  t128 = (v9713 >> 0x20)
  t129 = (v9715 >> (zext<64>(extract<7:0>(v9706)) & 0x3f))
  t130 = (v9729 ^ v9682)
  t131 = (v9722 ^ v9700)
  t132 = (v9738 * v9689)
  t133 = (v9745 ^ v9559)
  t134 = (v9756 ^ v9749)
  t135 = (v9758 | v9731)
  t136 = concat(0x0, ((v9818 == 1) ? 0x1 : 0x0))
  t137 = (v9824 ^ v9822)
  t138 = (v9826 * v9822)
  t139 = (v9837 >> 0x3c)
  t140 = (v9846 >> 0x20)
  t141 = (v9848 >> (zext<64>(extract<7:0>(v9839)) & 0x3f))
  t142 = (v9855 ^ v9833)
  t143 = (v9862 * v9822)
  t144 = (v9869 ^ v9559)
  t145 = concat(0x0, ((v9895 == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v9943)
  t147 = (v9663 * v9944)
  t148 = (v10209 - v10181)
  t149 = (v10219 + v10181)
  t150 = (v10336 - v10328)
  t151 = (v10346 + v10338)
  t152 = (v10374 ^ v10370)
  t153 = (v10376 * v10370)
  t154 = (v10387 >> 0x3c)
  t155 = (v10396 >> 0x20)
  t156 = (v10398 >> (zext<64>(extract<7:0>(v10389)) & 0x3f))
  t157 = (v10414 ^ v10412)
  t158 = (v10416 * v10412)
  t159 = (v10427 >> 0x3c)
  t160 = (v10436 >> 0x20)
  t161 = (v10438 >> (zext<64>(extract<7:0>(v10429)) & 0x3f))
  t162 = (v10405 ^ v10383)
  t163 = (v10452 * v10370)
  t164 = (v10445 ^ v10423)
  t165 = (v10463 * v10412)
  t166 = (v10470 ^ v10459)
  t167 = (v10481 ^ v10474)
  t168 = (v10492 ^ v10490)
  t169 = (v10494 * v10490)
  t170 = (v10505 >> 0x3c)
  t171 = (v10514 >> 0x20)
  t172 = (v10516 >> (zext<64>(extract<7:0>(v10507)) & 0x3f))
  t173 = (v10523 ^ v10501)
  t174 = (v10530 * v10490)
  t175 = (v10537 ^ v10459)
  t176 = (v10548 ^ v10541)
  t177 = (v10566 - v10368)
  t178 = (v10550 | v10483)
  t179 = concat(0x0, ((v10598 == 1) ? 0x1 : 0x0))
  t180 = (v10604 ^ v10602)
  t181 = (v10606 * v10602)
  t182 = (v10617 >> 0x3c)
  t183 = (v10626 >> 0x20)
  t184 = (v10628 >> (zext<64>(extract<7:0>(v10619)) & 0x3f))
  t185 = concat(0x0, (((v10598 == 1) ? 0x1 : 0x0) & 0x1))
  t186 = (v10635 ^ v10613)
  t187 = (v10649 * v10602)
  t188 = (v10656 ^ v10459)
  t189 = concat(0x0, ((v10675 == 1) ? 0x1 : 0x0))
  t190 = zext<?>(v10682)
  t191 = zext<?>(v10685)
  t192 = (v10372 ^ v10706)
  t193 = (v10708 * v10706)
  t194 = (v10719 >> 0x3c)
  t195 = (v10728 >> 0x20)
  t196 = (v10730 >> (zext<64>(extract<7:0>(v10721)) & 0x3f))
  t197 = (v10737 ^ v10715)
  t198 = (v10744 * v10706)
  t199 = (v10751 ^ v10459)
  t200 = (v10773 - v10368)
  t201 = (v10788 - v10589)
  t202 = (v10804 + v10796)
  t203 = (v10806 * v10693)
  t204 = (v10589 + v10916)
  t205 = (v10929 + v10775)
  t206 = (v10939 - v10931)
  t207 = concat(extract<63:8>(v10755), 0x0)
  t208 = (v11253 - v10368)
  t209 = (v11255 - v10589)
  t210 = (v11263 - v10916)
  t211 = (v11287 + v11279)
  t212 = (v10931 + v7554)
  t213 = (v11313 + v11305)
  t214 = zext<?>(v11384)
  t215 = zext<?>(v11387)
  t216 = (v11395 >> 0x1b)
  t217 = concat(0x0, ((v11413 == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v11421)
  t219 = (v11430 << 0x1b)
  t220 = (v11388 | v11432)
  t221 = (v11446 >> 0x36)
  t222 = concat(0x0, ((v11467 == 1) ? 0x1 : 0x0))
  t223 = zext<?>(v11471)
  t224 = zext<?>(v11479)
  t225 = (v11488 & v11439)
  t226 = (v11480 << 0x36)
  t227 = (v11490 | v11497)
  t228 = (v11524 ^ v7744)
  t229 = (v11539 - v11504)
  t230 = (v11549 * v11551)
  t231 = (v11504 + v11553)
  t232 = (v11532 - v11557)
  t233 = (v11557 + v11575)
  t234 = (v11575 + v11553)
  t235 = (v11541 - v11587)
  t236 = -(v11641)
  t237 = (v11687 | v11689)
  t238 = (v11643 * v11691)
  t239 = (v11679 - v11709)
  t240 = (v11579 + v11713)
  t241 = (v11737 - v11713)
  t242 = (v11878 - v11871)
  t243 = (v11880 + v11888)
  t244 = (v11890 * v11551)
  t245 = (v11888 - v11892)
  t246 = (v12091 - v11871)
  t247 = (v12075 + v12093)
  t248 = (v12093 + v7796)
  t249 = (v12083 + v11880)
  t250 = (v11892 + v11871)
  t251 = (v12109 - v12133)
  t252 = (v12117 - v12133)
  t253 = (v12125 + v12133)
  t254 = (v12161 | v10686)
  t255 = (v12137 * v12168)
  t256 = (v12145 - v12175)
  t257 = (v12153 + v12175)
  t258 = (v12206 + v12198)
  t259 = (v12241 - v12243)
  t260 = (v12255 * v12245)
  t261 = (v12270 - v12243)
  t262 = (v12289 - v12257)
  t263 = (v12305 + v12297)
  t264 = (v12257 + v12243)
  t265 = (v12245 - v12257)
  t266 = (v12315 + v12325)
  t267 = (v12317 - v12325)
  t268 = (v12337 * v12345)
  t269 = (v12352 + v12329)
  t270 = zext<?>(v12370)
  t271 = zext<?>(v12378)
  t272 = (v12391 - v7835)
  t273 = (v11898 | v12253)
  t274 = (v12401 * v12393)
  t275 = zext<?>(v12445)
  t276 = (v12480 >> 0x18)
  t277 = zext<?>(v12489)
  t278 = zext<?>(v12492)
  t279 = concat(0x0, (((~(v12509) & ~(v12513)) == 1) ? 0x1 : 0x0))
  t280 = concat(0x0, (((~(v12526) & ~(v12530)) == 1) ? 0x1 : 0x0))
  t281 = zext<?>(v12534)
  t282 = zext<?>(v12545)
  t283 = zext<?>(v12553)
  t284 = zext<?>(v12562)
  t285 = zext<?>(v12571)
  t286 = (v12563 << 0x18)
  t287 = (v12593 >> 0x30)
  t288 = zext<?>(v12613)
  t289 = concat(0x0, (((~(v12630) & ~(v12634)) == 1) ? 0x1 : 0x0))
  t290 = zext<?>(v12638)
  t291 = concat(0x0, ((v12659 == 1) ? 0x1 : 0x0))
  t292 = zext<?>(v12663)
  t293 = zext<?>(v12671)
  t294 = concat(0x0, (((~(v12688) & ~(v12692)) == 1) ? 0x1 : 0x0))
  t295 = zext<?>(v12750)
  t296 = zext<?>(v12759)
  t297 = concat(0x0, ((v12780 == 1) ? 0x1 : 0x0))
  t298 = zext<?>(v12784)
  t299 = zext<?>(v12792)
  t300 = zext<?>(v12800)
  t301 = zext<?>(v12809)
  t302 = zext<?>(v12818)
  t303 = zext<?>(v12827)
  t304 = (v12836 & v12586)
  t305 = (v12828 << 0x30)
  t306 = (v12838 | v12845)
  t307 = (v12393 - v12859)
  t308 = (v12869 + v12859)
  t309 = (v12879 - v12871)
  t310 = (v12871 + v12889)
  t311 = (v12861 - v12889)
  t312 = (v12901 * v12922)
  t313 = (v12929 + v12893)
  t314 = (v12852 - v12966)
  t315 = (v12968 * v12976)
  t316 = (v12982 & v12984)
  t317 = (v12956 & v12984)
  t318 = (v12945 >> 0x24)
  t319 = zext<?>(v13016)
  t320 = zext<?>(v13032)
  t321 = zext<?>(v13056)
  t322 = (v13057 << 0x24)
  t323 = -(v12966)
  t324 = (v13083 + v13076)
  t325 = (v13091 - v12978)
  t326 = (v13111 + v12966)
  t327 = -(v13111)
  t328 = (v13174 | v12976)
  t329 = -(v13201)
  t330 = (v13203 * v13176)
  t331 = zext<?>(v13215)
  t332 = (v13218 * v13220)
  t333 = (v13220 - v13216)
  t334 = (v13226 * v13176)
  t335 = (v13176 * v13166)
  t336 = (v13185 - v13238)
  t337 = (v13242 + v8869)
  t338 = (v13166 - v13238)
  t339 = (v13238 + v8401)
  t340 = (v13211 + v13201)
  t341 = (v13325 - v13317)
  t342 = -(v13317)
  t343 = (v13234 + v13216)
  t344 = (v13396 - v13388)
  t345 = (v13222 - v13388)
  t346 = (v13580 - v13573)
  t347 = (v13582 + v13590)
  t348 = (v13600 * v13602)
  t349 = (v13610 - v13604)
  t350 = (v13628 + v13626)
  t351 = (v13640 + v13604)
  t352 = (v13592 - v13644)
  t353 = (v13644 + v13573)
  t354 = -(v13676)
  t355 = (v13686 + v13590)
  t356 = (v13694 * v12168)
  t357 = (v13706 - v13702)
  t358 = (v13702 + v13676)
  t359 = (v13730 + v13722)
  t360 = (v13767 + v10755)
  t361 = (v13775 * v13783)
  t362 = (v13791 - v13785)
  t363 = (v13807 + v13799)
  t364 = (v13817 + v13785)
  t365 = (v13879 * v13602)
  t366 = (v13885 * v13602)
  t367 = (v13891 + v13887)
  t368 = (v13887 - v13901)
  t369 = (v13913 + v13905)
  t370 = (v13935 + v13927)
  t371 = (v13927 - v13945)
  t372 = (v13957 + v13949)
  t373 = (v13959 * v13783)
  t374 = (v13949 - v13967)
  t375 = (v13979 + v13971)
  t376 = (v14001 + v13993)
  t377 = (v13881 + v7705)
  t378 = (v14015 + v13901)
  t379 = (v14031 + v13945)
  t380 = (v14039 + v13967)
  t381 = (v14071 + v14063)
  t382 = (v14073 + v11363)
  t383 = (v14255 * v14253)
  t384 = (v14261 >> 0x20)
  t385 = (v14270 >> 0x3c)
  t386 = (v14263 >> (zext<64>(extract<7:0>(v14272)) & 0x3f))
  t387 = (v14279 ^ v14257)
  t388 = (v14288 * v14253)
  t389 = (v14295 ^ v14249)
  t390 = (v14251 << 0x30)
  t391 = (v14306 | v14145)
  t392 = (v14320 * v14299)
  t393 = -(v14322)
  t394 = (v14338 * v14299)
  t395 = (v14344 ^ v14249)
  t396 = (v14346 ^ v14340)
  t397 = (v14360 * v14299)
  t398 = (v14366 - v14362)
  t399 = extract<63:56>(v2048)
  t400 = extract<55:48>(v2048)
  t401 = extract<47:40>(v2048)
  t402 = extract<39:32>(v2048)
  t403 = extract<31:24>(v2048)
  t404 = extract<23:16>(v2048)
  t405 = extract<15:8>(v2048)
  t406 = extract<63:56>(v2050)
  t407 = extract<55:48>(v2050)
  t408 = extract<47:40>(v2050)
  t409 = extract<39:32>(v2050)
  t410 = extract<31:24>(v2050)
  t411 = extract<23:16>(v2050)
  t412 = extract<15:8>(v2050)
  t413 = extract<63:56>(v2054)
  t414 = extract<55:48>(v2054)
  t415 = extract<47:40>(v2054)
  t416 = extract<39:32>(v2054)
  t417 = extract<31:24>(v2054)
  t418 = extract<23:16>(v2054)
  t419 = extract<15:8>(v2054)
  t420 = extract<63:56>(v2058)
  t421 = extract<55:48>(v2058)
  t422 = extract<47:40>(v2058)
  t423 = extract<39:32>(v2058)
  t424 = extract<31:24>(v2058)
  t425 = extract<23:16>(v2058)
  t426 = extract<15:8>(v2058)
  t427 = extract<63:56>(v2056)
  t428 = extract<55:48>(v2056)
  t429 = extract<47:40>(v2056)
  t430 = extract<39:32>(v2056)
  t431 = extract<31:24>(v2056)
  t432 = extract<23:16>(v2056)
  t433 = extract<15:8>(v2056)
  t434 = extract<63:56>(v2051)
  t435 = extract<55:48>(v2051)
  t436 = extract<47:40>(v2051)
  t437 = extract<39:32>(v2051)
  t438 = extract<31:24>(v2051)
  t439 = extract<23:16>(v2051)
  t440 = extract<15:8>(v2051)
  t441 = extract<63:56>(v2053)
  t442 = extract<55:48>(v2053)
  t443 = extract<47:40>(v2053)
  t444 = extract<39:32>(v2053)
  t445 = extract<31:24>(v2053)
  t446 = extract<23:16>(v2053)
  t447 = extract<15:8>(v2053)
  t448 = extract<63:56>(v2055)
  t449 = extract<55:48>(v2055)
  t450 = extract<47:40>(v2055)
  t451 = extract<39:32>(v2055)
  t452 = extract<31:24>(v2055)
  t453 = extract<23:16>(v2055)
  t454 = extract<15:8>(v2055)
  t455 = extract<63:56>(v2057)
  t456 = extract<55:48>(v2057)
  t457 = extract<47:40>(v2057)
  t458 = extract<39:32>(v2057)
  t459 = extract<31:24>(v2057)
  t460 = extract<23:16>(v2057)
  t461 = extract<15:8>(v2057)
  t462 = extract<63:56>(v2403)
  t463 = extract<55:48>(v2403)
  t464 = extract<47:40>(v2403)
  t465 = extract<39:32>(v2403)
  t466 = extract<31:24>(v2403)
  t467 = extract<23:16>(v2403)
  t468 = extract<15:8>(v2403)
  t469 = extract<63:56>(v2059)
  t470 = extract<55:48>(v2059)
  t471 = extract<47:40>(v2059)
  t472 = extract<39:32>(v2059)
  t473 = extract<31:24>(v2059)
  t474 = extract<23:16>(v2059)
  t475 = extract<15:8>(v2059)
  t476 = extract<63:56>(v2049)
  t477 = extract<55:48>(v2049)
  t478 = extract<47:40>(v2049)
  t479 = extract<39:32>(v2049)
  t480 = extract<31:24>(v2049)
  t481 = extract<23:16>(v2049)
  t482 = extract<15:8>(v2049)
  t483 = extract<63:56>(v2807)
  t484 = extract<55:48>(v2807)
  t485 = extract<47:40>(v2807)
  t486 = extract<39:32>(v2807)
  t487 = extract<31:24>(v2807)
  t488 = extract<23:16>(v2807)
  t489 = extract<15:8>(v2807)
  t490 = extract<63:56>(v2986)
  t491 = extract<55:48>(v2986)
  t492 = extract<47:40>(v2986)
  t493 = extract<39:32>(v2986)
  t494 = extract<31:24>(v2986)
  t495 = extract<23:16>(v2986)
  t496 = extract<15:8>(v2986)
  t497 = extract<63:56>(v2999)
  t498 = extract<55:48>(v2999)
  t499 = extract<47:40>(v2999)
  t500 = extract<39:32>(v2999)
  t501 = extract<31:24>(v2999)
  t502 = extract<23:16>(v2999)
  t503 = extract<15:8>(v2999)
  t504 = extract<63:56>(v3017)
  t505 = extract<55:48>(v3017)
  t506 = extract<47:40>(v3017)
  t507 = extract<39:32>(v3017)
  t508 = extract<31:24>(v3017)
  t509 = extract<23:16>(v3017)
  t510 = extract<15:8>(v3017)
  t511 = extract<63:56>(v3030)
  t512 = extract<55:48>(v3030)
  t513 = extract<47:40>(v3030)
  t514 = extract<39:32>(v3030)
  t515 = extract<31:24>(v3030)
  t516 = extract<23:16>(v3030)
  t517 = extract<15:8>(v3030)
  t518 = extract<63:56>(v3056)
  t519 = extract<55:48>(v3056)
  t520 = extract<47:40>(v3056)
  t521 = extract<39:32>(v3056)
  t522 = extract<31:24>(v3056)
  t523 = extract<23:16>(v3056)
  t524 = extract<15:8>(v3056)
  t525 = extract<63:56>(v3069)
  t526 = extract<55:48>(v3069)
  t527 = extract<47:40>(v3069)
  t528 = extract<39:32>(v3069)
  t529 = extract<31:24>(v3069)
  t530 = extract<23:16>(v3069)
  t531 = extract<15:8>(v3069)
  t532 = extract<63:56>(v3082)
  t533 = extract<55:48>(v3082)
  t534 = extract<47:40>(v3082)
  t535 = extract<39:32>(v3082)
  t536 = extract<31:24>(v3082)
  t537 = extract<23:16>(v3082)
  t538 = extract<15:8>(v3082)
  t539 = extract<63:56>(v3095)
  t540 = extract<55:48>(v3095)
  t541 = extract<47:40>(v3095)
  t542 = extract<39:32>(v3095)
  t543 = extract<31:24>(v3095)
  t544 = extract<23:16>(v3095)
  t545 = extract<15:8>(v3095)
  t546 = extract<63:56>(v3134)
  t547 = extract<55:48>(v3134)
  t548 = extract<47:40>(v3134)
  t549 = extract<39:32>(v3134)
  t550 = extract<31:24>(v3134)
  t551 = extract<23:16>(v3134)
  t552 = extract<15:8>(v3134)
  t553 = (v5301 - v5308)
  t554 = ((v5316 == 1) ? 0x1 : 0x0)
  t555 = (v5373 - v5380)
  t556 = ((v5388 == 1) ? 0x1 : 0x0)
  t557 = (v5445 - v5452)
  t558 = ((v5460 == 1) ? 0x1 : 0x0)
  t559 = ((((v5388 == 1) ? 0x1 : 0x0) & ((v5316 == 1) ? 0x1 : 0x0)) & ((v5460 == 1) ? 0x1 : 0x0))
  t560 = zext<?>(v5676)
  t561 = extract<63:56>(v5885)
  t562 = extract<55:48>(v5885)
  t563 = extract<47:40>(v5885)
  t564 = extract<39:32>(v5885)
  t565 = extract<31:24>(v5885)
  t566 = extract<23:16>(v5885)
  t567 = extract<15:8>(v5885)
  t568 = extract<31:0>(v5994)
  t569 = (v6004 & 0x1fffffff)
  t570 = extract<31:0>(v6043)
  t571 = -(v6026)
  t572 = (v6068 + extract<31:0>(v6094))
  t573 = (v6113 & 0x1fffffff)
  t574 = (v6113 - v6071)
  t575 = (v6132 - extract<31:0>(v6111))
  t576 = (0x1fffffff & v6141)
  t577 = -(v6124)
  t578 = (extract<31:0>(v6043) + extract<31:0>(v6094))
  t579 = (v6205 & 0x1fffffff)
  t580 = (v6150 - v6124)
  t581 = extract<63:56>(v6260)
  t582 = extract<55:48>(v6260)
  t583 = extract<47:40>(v6260)
  t584 = extract<39:32>(v6260)
  t585 = extract<31:24>(v6260)
  t586 = extract<23:16>(v6260)
  t587 = extract<15:8>(v6260)
  t588 = extract<63:56>(v5982)
  t589 = extract<55:48>(v5982)
  t590 = extract<47:40>(v5982)
  t591 = extract<39:32>(v5982)
  t592 = extract<31:24>(v5982)
  t593 = extract<23:16>(v5982)
  t594 = extract<15:8>(v5982)
  t595 = (v6071 + extract<31:0>(v6111))
  t596 = -(v6286)
  t597 = (v6295 & 0x1fffffff)
  t598 = ((extract<7:0>(v6179) + (((((~(v6088) & ~(v6092)) == 1) ? 0x1 : 0x0) & ((v6219 == 1) ? 0x1 : 0x0)) | (((~(v6197) & ~(v6201)) == 1) ? 0x1 : 0x0))) - ((((((~(v6105) & ~(v6109)) == 1) ? 0x1 : 0x0) & ((v6309 == 1) ? 0x1 : 0x0)) | (((~(v6239) & ~(v6243)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6179)))
  t599 = zext<?>(v6368)
  t600 = extract<63:56>(v6427)
  t601 = extract<55:48>(v6427)
  t602 = extract<47:40>(v6427)
  t603 = extract<39:32>(v6427)
  t604 = extract<31:24>(v6427)
  t605 = extract<23:16>(v6427)
  t606 = extract<15:8>(v6427)
  t607 = ((((v5460 == 1) ? 0x1 : 0x0) & ((v5388 == 1) ? 0x1 : 0x0)) & ((v5316 == 1) ? 0x1 : 0x0))
  t608 = zext<?>(v6997)
  t609 = extract<63:56>(v6760)
  t610 = extract<55:48>(v6760)
  t611 = extract<47:40>(v6760)
  t612 = extract<39:32>(v6760)
  t613 = extract<31:24>(v6760)
  t614 = extract<23:16>(v6760)
  t615 = extract<15:8>(v6760)
  t616 = extract<63:56>(v7199)
  t617 = extract<55:48>(v7199)
  t618 = extract<47:40>(v7199)
  t619 = extract<39:32>(v7199)
  t620 = extract<31:24>(v7199)
  t621 = extract<23:16>(v7199)
  t622 = extract<15:8>(v7199)
  t623 = extract<63:56>(v7527)
  t624 = extract<55:48>(v7527)
  t625 = extract<47:40>(v7527)
  t626 = extract<39:32>(v7527)
  t627 = extract<31:24>(v7527)
  t628 = extract<23:16>(v7527)
  t629 = extract<15:8>(v7527)
  t630 = extract<63:56>(v7567)
  t631 = extract<55:48>(v7567)
  t632 = extract<47:40>(v7567)
  t633 = extract<39:32>(v7567)
  t634 = extract<31:24>(v7567)
  t635 = extract<23:16>(v7567)
  t636 = extract<15:8>(v7567)
  t637 = extract<63:56>(v7580)
  t638 = extract<55:48>(v7580)
  t639 = extract<47:40>(v7580)
  t640 = extract<39:32>(v7580)
  t641 = extract<31:24>(v7580)
  t642 = extract<23:16>(v7580)
  t643 = extract<15:8>(v7580)
  t644 = extract<63:56>(v7659)
  t645 = extract<55:48>(v7659)
  t646 = extract<47:40>(v7659)
  t647 = extract<39:32>(v7659)
  t648 = extract<31:24>(v7659)
  t649 = extract<23:16>(v7659)
  t650 = extract<15:8>(v7659)
  t651 = extract<63:56>(v7692)
  t652 = extract<55:48>(v7692)
  t653 = extract<47:40>(v7692)
  t654 = extract<39:32>(v7692)
  t655 = extract<31:24>(v7692)
  t656 = extract<23:16>(v7692)
  t657 = extract<15:8>(v7692)
  t658 = extract<63:56>(v7718)
  t659 = extract<55:48>(v7718)
  t660 = extract<47:40>(v7718)
  t661 = extract<39:32>(v7718)
  t662 = extract<31:24>(v7718)
  t663 = extract<23:16>(v7718)
  t664 = extract<15:8>(v7718)
  t665 = extract<63:56>(v7744)
  t666 = extract<55:48>(v7744)
  t667 = extract<47:40>(v7744)
  t668 = extract<39:32>(v7744)
  t669 = extract<31:24>(v7744)
  t670 = extract<23:16>(v7744)
  t671 = extract<15:8>(v7744)
  t672 = extract<63:56>(v7770)
  t673 = extract<55:48>(v7770)
  t674 = extract<47:40>(v7770)
  t675 = extract<39:32>(v7770)
  t676 = extract<31:24>(v7770)
  t677 = extract<23:16>(v7770)
  t678 = extract<15:8>(v7770)
  t679 = extract<63:56>(v7783)
  t680 = extract<55:48>(v7783)
  t681 = extract<47:40>(v7783)
  t682 = extract<39:32>(v7783)
  t683 = extract<31:24>(v7783)
  t684 = extract<23:16>(v7783)
  t685 = extract<15:8>(v7783)
  t686 = extract<63:56>(v7796)
  t687 = extract<55:48>(v7796)
  t688 = extract<47:40>(v7796)
  t689 = extract<39:32>(v7796)
  t690 = extract<31:24>(v7796)
  t691 = extract<23:16>(v7796)
  t692 = extract<15:8>(v7796)
  t693 = extract<63:56>(v7835)
  t694 = extract<55:48>(v7835)
  t695 = extract<47:40>(v7835)
  t696 = extract<39:32>(v7835)
  t697 = extract<31:24>(v7835)
  t698 = extract<23:16>(v7835)
  t699 = extract<15:8>(v7835)
  t700 = extract<63:56>(v8222)
  t701 = extract<55:48>(v8222)
  t702 = extract<47:40>(v8222)
  t703 = extract<39:32>(v8222)
  t704 = extract<31:24>(v8222)
  t705 = extract<23:16>(v8222)
  t706 = extract<15:8>(v8222)
  t707 = (v9873 - v9880)
  t708 = (extract<31:0>(v9899) & extract<31:0>(v9820))
  t709 = extract<63:56>(v9944)
  t710 = extract<55:48>(v9944)
  t711 = extract<47:40>(v9944)
  t712 = extract<39:32>(v9944)
  t713 = extract<31:24>(v9943)
  t714 = extract<23:16>(v9943)
  t715 = extract<15:8>(v9943)
  t716 = (v10660 - v10667)
  t717 = (((v10598 == 1) ? 0x1 : 0x0) & 0x1)
  t718 = zext<?>(v10681)
  t719 = (extract<31:0>(v10679) & v10682)
  t720 = extract<63:56>(v10686)
  t721 = extract<55:48>(v10686)
  t722 = extract<47:40>(v10686)
  t723 = extract<39:32>(v10686)
  t724 = extract<31:24>(v10685)
  t725 = extract<23:16>(v10685)
  t726 = extract<15:8>(v10685)
  t727 = extract<63:56>(v10755)
  t728 = extract<55:48>(v10755)
  t729 = extract<47:40>(v10755)
  t730 = extract<39:32>(v10755)
  t731 = extract<31:24>(v10755)
  t732 = extract<23:16>(v10755)
  t733 = extract<15:8>(v10755)
  t734 = extract<63:56>(v10368)
  t735 = extract<55:48>(v10368)
  t736 = extract<47:40>(v10368)
  t737 = extract<39:32>(v10368)
  t738 = extract<31:24>(v10368)
  t739 = extract<23:16>(v10368)
  t740 = extract<15:8>(v10368)
  t741 = extract<63:56>(v11363)
  t742 = extract<55:48>(v11363)
  t743 = extract<47:40>(v11363)
  t744 = extract<39:32>(v11363)
  t745 = extract<31:24>(v11363)
  t746 = extract<23:16>(v11363)
  t747 = extract<15:8>(v11363)
  t748 = extract<31:0>((0x4 + v11382))
  t749 = (v11384 & 0x7ffffff)
  t750 = (v11387 - 0x4)
  t751 = (extract<31:0>(v11397) + extract<31:0>(v11419))
  t752 = (v11421 & 0x7ffffff)
  t753 = (extract<31:0>(v11469) & extract<31:0>(v11419))
  t754 = (v11471 + extract<31:0>(v11448))
  t755 = extract<63:56>(v11691)
  t756 = extract<55:48>(v11691)
  t757 = extract<47:40>(v11691)
  t758 = extract<39:32>(v11691)
  t759 = extract<31:24>(v11691)
  t760 = extract<23:16>(v11691)
  t761 = extract<15:8>(v11691)
  t762 = extract<63:56>(v11773)
  t763 = extract<55:48>(v11773)
  t764 = extract<47:40>(v11773)
  t765 = extract<39:32>(v11773)
  t766 = extract<31:24>(v11773)
  t767 = extract<23:16>(v11773)
  t768 = extract<15:8>(v11773)
  t769 = extract<63:56>(v12168)
  t770 = extract<55:48>(v12168)
  t771 = extract<47:40>(v12168)
  t772 = extract<39:32>(v12168)
  t773 = extract<31:24>(v12168)
  t774 = extract<23:16>(v12168)
  t775 = extract<15:8>(v12168)
  t776 = extract<63:56>(v12222)
  t777 = extract<55:48>(v12222)
  t778 = extract<47:40>(v12222)
  t779 = extract<39:32>(v12222)
  t780 = extract<31:24>(v12222)
  t781 = extract<23:16>(v12222)
  t782 = extract<15:8>(v12222)
  t783 = extract<31:0>(v12368)
  t784 = extract<63:56>(v12401)
  t785 = extract<55:48>(v12401)
  t786 = extract<47:40>(v12401)
  t787 = extract<39:32>(v12401)
  t788 = extract<31:24>(v12401)
  t789 = extract<23:16>(v12401)
  t790 = extract<15:8>(v12401)
  t791 = extract<63:56>(v12419)
  t792 = extract<55:48>(v12419)
  t793 = extract<47:40>(v12419)
  t794 = extract<39:32>(v12419)
  t795 = extract<31:24>(v12419)
  t796 = extract<23:16>(v12419)
  t797 = extract<15:8>(v12419)
  t798 = (v12378 & 0xffffff)
  t799 = extract<31:0>(v12482)
  t800 = -(v12445)
  t801 = (v12489 + extract<31:0>(v12515))
  t802 = (v12534 & 0xffffff)
  t803 = (v12534 - v12492)
  t804 = (v12553 - extract<31:0>(v12532))
  t805 = (0xffffff & v12562)
  t806 = extract<31:0>(v12595)
  t807 = -(v12545)
  t808 = (extract<31:0>(v12482) + extract<31:0>(v12515))
  t809 = (v12638 & 0xffffff)
  t810 = (extract<31:0>(v12661) & extract<31:0>(v12515))
  t811 = (v12663 | extract<31:0>(v12636))
  t812 = (v12571 - v12545)
  t813 = extract<63:56>(v12696)
  t814 = extract<55:48>(v12696)
  t815 = extract<47:40>(v12696)
  t816 = extract<39:32>(v12696)
  t817 = extract<31:24>(v12696)
  t818 = extract<23:16>(v12696)
  t819 = extract<15:8>(v12696)
  t820 = extract<63:56>(v12709)
  t821 = extract<55:48>(v12709)
  t822 = extract<47:40>(v12709)
  t823 = extract<39:32>(v12709)
  t824 = extract<31:24>(v12709)
  t825 = extract<23:16>(v12709)
  t826 = extract<15:8>(v12709)
  t827 = extract<63:56>(v12722)
  t828 = extract<55:48>(v12722)
  t829 = extract<47:40>(v12722)
  t830 = extract<39:32>(v12722)
  t831 = extract<31:24>(v12722)
  t832 = extract<23:16>(v12722)
  t833 = extract<15:8>(v12722)
  t834 = extract<63:56>(v12356)
  t835 = extract<55:48>(v12356)
  t836 = extract<47:40>(v12356)
  t837 = extract<39:32>(v12356)
  t838 = extract<31:24>(v12356)
  t839 = extract<23:16>(v12356)
  t840 = extract<15:8>(v12356)
  t841 = (v12492 + extract<31:0>(v12532))
  t842 = -(v12750)
  t843 = (v12759 & 0xffffff)
  t844 = (extract<31:0>(v12782) & extract<31:0>(v12532))
  t845 = (v12784 | extract<31:0>(v12748))
  t846 = (v12792 + v12613)
  t847 = (v12809 + v12671)
  t848 = (v12818 - v12800)
  t849 = extract<31:0>(v13000)
  t850 = (v12993 - v12986)
  t851 = (extract<31:0>(v13000) + zext<?>(v13026))
  t852 = (v13032 - (v13016 + zext<?>(v13050)))
  t853 = extract<63:56>(v12933)
  t854 = extract<55:48>(v12933)
  t855 = extract<47:40>(v12933)
  t856 = extract<39:32>(v12933)
  t857 = extract<31:24>(v12933)
  t858 = extract<23:16>(v12933)
  t859 = extract<15:8>(v12933)
  t860 = extract<63:56>(v13135)
  t861 = extract<55:48>(v13135)
  t862 = extract<47:40>(v13135)
  t863 = extract<39:32>(v13135)
  t864 = extract<31:24>(v13135)
  t865 = extract<23:16>(v13135)
  t866 = extract<15:8>(v13135)
  t867 = extract<31:0>(v13121)
  t868 = extract<63:56>(v13298)
  t869 = extract<55:48>(v13298)
  t870 = extract<47:40>(v13298)
  t871 = extract<39:32>(v13298)
  t872 = extract<31:24>(v13298)
  t873 = extract<23:16>(v13298)
  t874 = extract<15:8>(v13298)
  t875 = extract<63:56>(v13369)
  t876 = extract<55:48>(v13369)
  t877 = extract<47:40>(v13369)
  t878 = extract<39:32>(v13369)
  t879 = extract<31:24>(v13369)
  t880 = extract<23:16>(v13369)
  t881 = extract<15:8>(v13369)
  t882 = extract<63:56>(v13440)
  t883 = extract<55:48>(v13440)
  t884 = extract<47:40>(v13440)
  t885 = extract<39:32>(v13440)
  t886 = extract<31:24>(v13440)
  t887 = extract<23:16>(v13440)
  t888 = extract<15:8>(v13440)
  t889 = extract<63:56>(v13744)
  t890 = extract<55:48>(v13744)
  t891 = extract<47:40>(v13744)
  t892 = extract<39:32>(v13744)
  t893 = extract<31:24>(v13744)
  t894 = extract<23:16>(v13744)
  t895 = extract<15:8>(v13744)
  t896 = extract<63:56>(v13831)
  t897 = extract<55:48>(v13831)
  t898 = extract<47:40>(v13831)
  t899 = extract<39:32>(v13831)
  t900 = extract<31:24>(v13831)
  t901 = extract<23:16>(v13831)
  t902 = extract<15:8>(v13831)
  t903 = extract<63:56>(v14127)
  t904 = extract<55:48>(v14127)
  t905 = extract<47:40>(v14127)
  t906 = extract<39:32>(v14127)
  t907 = extract<31:24>(v14127)
  t908 = extract<23:16>(v14127)
  t909 = extract<15:8>(v14127)
  t910 = extract<63:56>(v14135)
  t911 = extract<55:48>(v14135)
  t912 = extract<47:40>(v14135)
  t913 = extract<39:32>(v14135)
  t914 = extract<31:24>(v14135)
  t915 = extract<23:16>(v14135)
  t916 = extract<15:8>(v14135)
  t917 = extract<63:56>(v14167)
  t918 = extract<55:48>(v14167)
  t919 = extract<47:40>(v14167)
  t920 = extract<39:32>(v14167)
  t921 = extract<31:24>(v14167)
  t922 = extract<23:16>(v14167)
  t923 = extract<15:8>(v14167)
  t924 = extract<63:56>(v14165)
  t925 = extract<55:48>(v14165)
  t926 = extract<47:40>(v14165)
  t927 = extract<39:32>(v14165)
  t928 = extract<31:24>(v14165)
  t929 = extract<23:16>(v14165)
  t930 = extract<15:8>(v14165)
  t931 = extract<7:0>(v14313)
  t932 = (0x2 * extract<7:0>(v14313))
  t933 = (0x3 * extract<7:0>(v14313))
  t934 = (0x4 * extract<7:0>(v14313))
  t935 = (0x5 * extract<7:0>(v14313))
  t936 = (0x6 * extract<7:0>(v14313))
  t937 = (0x7 * extract<7:0>(v14313))
  t938 = (0x8 * extract<7:0>(v14313))
  t939 = (0x9 * extract<7:0>(v14313))
  t940 = (0xa * extract<7:0>(v14313))
  t941 = (0xb * extract<7:0>(v14313))
  t942 = (0xc * extract<7:0>(v14313))
  t943 = (0xd * extract<7:0>(v14313))
  t944 = (0xe * extract<7:0>(v14313))
  t945 = (0xf * extract<7:0>(v14313))
  t946 = (0x10 * extract<7:0>(v14313))
  t947 = (0x11 * extract<7:0>(v14313))
  t948 = (0x12 * extract<7:0>(v14313))
  t949 = (0x13 * extract<7:0>(v14313))
  t950 = (0x14 * extract<7:0>(v14313))
  t951 = (0x15 * extract<7:0>(v14313))
  t952 = (0x16 * extract<7:0>(v14313))
  t953 = (0x17 * extract<7:0>(v14313))
  t954 = (0x18 * extract<7:0>(v14313))
  t955 = (0x19 * extract<7:0>(v14313))
  t956 = (0x1a * extract<7:0>(v14313))
  t957 = (0x1b * extract<7:0>(v14313))
  t958 = (0x1c * extract<7:0>(v14313))
  t959 = (0x1d * extract<7:0>(v14313))
  t960 = (0x1e * extract<7:0>(v14313))
  t961 = (0x1f * extract<7:0>(v14313))
  t962 = (0x20 * extract<7:0>(v14313))
  t963 = (0x21 * extract<7:0>(v14313))
  t964 = (0x22 * extract<7:0>(v14313))
  t965 = (0x23 * extract<7:0>(v14313))
  t966 = (0x24 * extract<7:0>(v14313))
  t967 = (0x25 * extract<7:0>(v14313))
  t968 = (0x26 * extract<7:0>(v14313))
  t969 = (0x27 * extract<7:0>(v14313))
  t970 = (0x28 * extract<7:0>(v14313))
  t971 = (0x29 * extract<7:0>(v14313))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426bb651: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14096dd82: mov rbp, rsp
    rbp = v2770;

    // 0x14096dd8c: mov rcx, r12
    rcx = v2673;

    // 0x14096dd8f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14096dd9a: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14096dda3: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14096ddb3: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x14096ddd3: mov rdx, r15
    rdx = v2842;

    // 0x14096de10: mov rsi, rax
    rsi = v2820;

    // 0x14096de16: sub r8, r9
    r8 = v2912;

    // 0x14096de20: add rdi, r9
    rdi = v2932;

    // 0x14096de23: add rdi, r8
    rdi = v2940;

    // 0x14096de47: mov rax, qword ptr [rcx + 0x30]
    rax = v2050;

    // 0x14096de52: xor r9, qword ptr [rcx + 0xf8]
    r9 = t1;

    // 0x14096de60: mov rax, qword ptr [rcx + 0x50]
    rax = v2054;

    // 0x14096de68: mov rax, qword ptr [rcx + 0x88]
    rax = v2058;

    // 0x14096de76: mov rax, qword ptr [rcx + 0xc0]
    rax = v2390;

    // 0x14096de81: mov rax, qword ptr [rcx + 0xe8]
    rax = v2051;

    // 0x14096de8f: mov rax, qword ptr [rcx + 0x100]
    rax = v2055;

    // 0x14096de9a: mov rax, qword ptr [rcx + 0x150]
    rax = v2403;

    // 0x14096dea8: mov rax, qword ptr [rcx + 0x158]
    rax = v2059;

    // 0x14096ded2: mov r8, qword ptr [rcx + 0x170]
    r8 = v2049;

    // 0x14096defb: mov rdi, rdx
    rdi = v2846;

    // 0x14096df37: add r8, r9
    r8 = v3235;

    // 0x14096df58: mov r13, r9
    r13 = v3266;

    // 0x14096df77: mov rax, r10
    rax = v3149;

    // 0x14096df84: mov r9, r10
    r9 = v3149;

    // 0x14096dfa5: or rdi, r9
    rdi = v3323;

    // 0x14096dfe3: or rdi, r8
    rdi = v3459;

    // 0x14096dff3: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2846;

    // 0x14096dff7: mov r9, rdx
    r9 = v3482;

    // 0x14096e011: add r8, r10
    r8 = v3508;

    // 0x14096e014: mov r9, r15
    r9 = v2842;

    // 0x14096e025: add rdi, r9
    rdi = v3466;

    // 0x14096e028: sub r8, r9
    r8 = v3549;

    // 0x14096e038: mov rsi, r14
    rsi = v2898;

    // 0x14096e055: mov r14, qword ptr [rbp - 0x68]
    r14 = v3043;

    // 0x14096e082: imul r10, rdi
    r10 = v3631;

    // 0x14096e09a: add r8, r9
    r8 = v3711;

    // 0x14096e0cf: mov r10, rdx
    r10 = v3482;

    // 0x14096e0d2: mov r12, rdx
    r12 = v3482;

    // 0x14096e0e2: mov rbx, rax
    rbx = v3600;

    // 0x14096e0e5: xor rbx, r11
    rbx = v3801;

    // 0x14096e0ec: mov rcx, rbx
    rcx = v3812;

    // 0x14096e0f3: mov r13, rbx
    r13 = v3812;

    // 0x14096e11b: mov r11, rax
    r11 = v3600;

    // 0x14096e11e: mov rdx, rax
    rdx = v3600;

    // 0x14096e121: xor r11, r10
    r11 = v3862;

    // 0x14096e128: mov rcx, r11
    rcx = v3875;

    // 0x14096e12f: mov rbx, r11
    rbx = v3875;

    // 0x14096e140: imul rsi, rdi
    rsi = v3772;

    // 0x14096e166: mov r11, rdx
    r11 = v3866;

    // 0x14096e169: mov rdi, rdx
    rdi = v3866;

    // 0x14096e173: xor r11, r10
    r11 = v3952;

    // 0x14096e17a: mov rcx, r11
    rcx = v3976;

    // 0x14096e181: mov rbx, r11
    rbx = v3976;

    // 0x14096e1b8: mov r11, rdi
    r11 = v3956;

    // 0x14096e1bb: xor r11, r10
    r11 = v4053;

    // 0x14096e1c2: mov rcx, r11
    rcx = v4064;

    // 0x14096e1c9: mov rbx, r11
    rbx = v4064;

    // 0x14096e1dc: mov r15, rdx
    r15 = v4104;

    // 0x14096e219: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2824;

    // 0x14096e220: mov rdx, r12
    rdx = v3791;

    // 0x14096e223: mov rcx, r12
    rcx = v3791;

    // 0x14096e229: mov r12, rax
    r12 = v4167;

    // 0x14096e23f: mov rax, qword ptr [rbp - 0x10]
    rax = v2910;

    // 0x14096e246: mov r10, qword ptr [rbp - 0x68]
    r10 = v3043;

    // 0x14096e250: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3744;

    // 0x14096e26e: mov rax, qword ptr [rbp - 0x28]
    rax = v2835;

    // 0x14096e275: imul r14, rax
    r14 = v3843;

    // 0x14096e282: mov r15, qword ptr [rbp - 0x50]
    r15 = v2898;

    // 0x14096e28a: add rbx, r9
    rbx = v4316;

    // 0x14096e2ab: imul rcx, rax
    rcx = v4361;

    // 0x14096e2af: imul rsi, qword ptr [rbp - 0x20]
    rsi = v4351;

    // 0x14096e2ce: add r12, rax
    r12 = v4403;

    // 0x14096e2ef: mov r12, rdi
    r12 = v4165;

    // 0x14096e312: mov r9, rdx
    r9 = v4482;

    // 0x14096e31f: mov r11, qword ptr [rbp - 0x88]
    r11 = v4139;

    // 0x14096e326: mov rsi, r11
    rsi = v4494;

    // 0x14096e329: xor rsi, rdx
    rsi = v4492;

    // 0x14096e330: mov rcx, rsi
    rcx = v4505;

    // 0x14096e337: mov r8, rsi
    r8 = v4505;

    // 0x14096e345: add r9, rax
    r9 = v4490;

    // 0x14096e356: mov rbx, r8
    rbx = v4564;

    // 0x14096e363: mov rsi, r11
    rsi = v4494;

    // 0x14096e366: xor rsi, rdx
    rsi = v4570;

    // 0x14096e36d: mov rcx, rsi
    rcx = v4581;

    // 0x14096e374: mov rax, rsi
    rax = v4581;

    // 0x14096e388: mov r9, r11
    r9 = v4494;

    // 0x14096e38b: xor r9, r8
    r9 = v4610;

    // 0x14096e392: mov rcx, r9
    rcx = v4621;

    // 0x14096e399: mov r10, r9
    r10 = v4621;

    // 0x14096e3cb: mov rsi, r11
    rsi = v4494;

    // 0x14096e3ce: xor rsi, rdx
    rsi = v4688;

    // 0x14096e3d5: mov rcx, rsi
    rcx = v4699;

    // 0x14096e3dc: mov r9, rsi
    r9 = v4699;

    // 0x14096e415: mov r10, rsi
    r10 = v4757;

    // 0x14096e447: add rdx, r14
    rdx = v4811;

    // 0x14096e45f: xor r11, rdi
    r11 = v4845;

    // 0x14096e466: mov rcx, r11
    rcx = v4854;

    // 0x14096e46d: mov r9, r11
    r9 = v4854;

    // 0x14096e49e: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3866;

    // 0x14096e4a5: xor rdi, rax
    rdi = v4920;

    // 0x14096e4ac: mov rcx, rdi
    rcx = v4931;

    // 0x14096e4b3: mov r8, rdi
    r8 = v4931;

    // 0x14096e4df: sub r14, rdx
    r14 = v4789;

    // 0x14096e4ec: add r9, r14
    r9 = v5030;

    // 0x14096e4fe: mov rax, r14
    rax = v5022;

    // 0x14096e501: sub rax, r9
    rax = v5064;

    // 0x14096e50e: add r11, rax
    r11 = v5074;

    // 0x14096e515: lea rcx, [r14 + r8]
    rcx = v4989;

    // 0x14096e519: sub rcx, r9
    rcx = v5088;

    // 0x14096e51c: sub rcx, r11
    rcx = v5090;

    // 0x14096e52c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4269;

    // 0x14096e546: sub rax, rcx
    rax = v5066;

    // 0x14096e553: add r13, rax
    r13 = v5161;

    // 0x14096e560: mov r15, qword ptr [rbp - 0x38]
    r15 = v3017;

    // 0x14096e564: mov rsi, r15
    rsi = v5173;

    // 0x14096e567: xor rsi, r12
    rsi = t2;

    // 0x14096e56a: imul rsi, r12
    rsi = t3;

    // 0x14096e56e: mov rcx, rsi
    rcx = v5184;

    // 0x14096e571: shr rcx, 0x3c
    rcx = t4;

    // 0x14096e575: mov rdi, rsi
    rdi = v5184;

    // 0x14096e578: shr rdi, 0x20
    rdi = t5;

    // 0x14096e57c: shr rdi, cl
    rdi = t6;

    // 0x14096e589: mov rdx, r15
    rdx = v5173;

    // 0x14096e58c: xor rdx, r8
    rdx = t7;

    // 0x14096e58f: imul rdx, r8
    rdx = t8;

    // 0x14096e593: mov rcx, rdx
    rcx = v5224;

    // 0x14096e596: shr rcx, 0x3c
    rcx = t9;

    // 0x14096e59a: mov rax, rdx
    rax = v5224;

    // 0x14096e59d: shr rax, 0x20
    rax = t10;

    // 0x14096e5a1: shr rax, cl
    rax = t11;

    // 0x14096e5a4: xor rdi, rsi
    rdi = t12;

    // 0x14096e5a7: imul rdi, r12
    rdi = t13;

    // 0x14096e5ab: xor rax, rdx
    rax = t14;

    // 0x14096e5ae: imul rax, r8
    rax = t15;

    // 0x14096e5b2: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2898;

    // 0x14096e5c4: xor rax, rdi
    rax = t16;

    // 0x14096e5e2: mov rdx, r15
    rdx = v5173;

    // 0x14096e5e5: xor rdx, rax
    rdx = t17;

    // 0x14096e5e8: imul rdx, rax
    rdx = t18;

    // 0x14096e5ec: mov rcx, rdx
    rcx = v5333;

    // 0x14096e5ef: shr rcx, 0x3c
    rcx = t19;

    // 0x14096e5f3: mov rsi, rdx
    rsi = v5333;

    // 0x14096e5f6: shr rsi, 0x20
    rsi = t20;

    // 0x14096e5fa: shr rsi, cl
    rsi = t21;

    // 0x14096e5fd: xor rsi, rdx
    rsi = t22;

    // 0x14096e600: imul rsi, rax
    rsi = t23;

    // 0x14096e604: xor rsi, rdi
    rsi = t24;

    // 0x14096e622: mov rdx, r15
    rdx = v5173;

    // 0x14096e625: xor rdx, rax
    rdx = t25;

    // 0x14096e628: imul rdx, rax
    rdx = t26;

    // 0x14096e62c: mov rcx, rdx
    rcx = v5405;

    // 0x14096e62f: shr rcx, 0x3c
    rcx = t27;

    // 0x14096e633: mov rsi, rdx
    rsi = v5405;

    // 0x14096e636: shr rsi, 0x20
    rsi = t28;

    // 0x14096e63a: shr rsi, cl
    rsi = t29;

    // 0x14096e63d: xor rsi, rdx
    rsi = t30;

    // 0x14096e640: imul rsi, rax
    rsi = t31;

    // 0x14096e644: xor rsi, rdi
    rsi = t32;

    // 0x14096e65e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4330;

    // 0x14096e66d: sete r8b
    r8 = t33;

    // 0x14096e67f: xor r15, rax
    r15 = t34;

    // 0x14096e682: imul r15, rax
    r15 = t35;

    // 0x14096e686: mov rcx, r15
    rcx = v5494;

    // 0x14096e689: shr rcx, 0x3c
    rcx = t36;

    // 0x14096e68d: mov rdx, r15
    rdx = v5494;

    // 0x14096e690: mov rsi, r15
    rsi = v5494;

    // 0x14096e693: shr rdx, 0x20
    rdx = t37;

    // 0x14096e697: shr rdx, cl
    rdx = t38;

    // 0x14096e6a4: mov r15, qword ptr [rbp - 0x58]
    r15 = v4415;

    // 0x14096e6a8: mov r12, qword ptr [rbp - 0xc0]
    r12 = v4538;

    // 0x14096e6b3: xor rdx, rsi
    rdx = t39;

    // 0x14096e6b6: imul rdx, rax
    rdx = t40;

    // 0x14096e6ba: xor rdx, rdi
    rdx = t41;

    // 0x14096e6bd: add rdx, r14
    rdx = v5553;

    // 0x14096e6c0: sub rdx, r9
    rdx = v5560;

    // 0x14096e6c3: sub rdx, r11
    rdx = v5568;

    // 0x14096e6c6: sub rdx, rbx
    rdx = v5576;

    // 0x14096e6c9: sub rdx, r13
    rdx = v5584;

    // 0x14096e6d6: add rax, rdx
    rax = t42;

    // 0x14096e6d9: add r10, qword ptr [rbp - 0xa8]
    r10 = v2794;

    // 0x14096e6e0: add r10, qword ptr [rbp - 0xb8]
    r10 = v5610;

    // 0x14096e6e7: add r10, r9
    r10 = v5618;

    // 0x14096e6ea: add r10, qword ptr [rbp - 0xb0]
    r10 = v5626;

    // 0x14096e6f1: add r10, r13
    r10 = v5634;

    // 0x14096e701: mov cl, byte ptr [rbp - 1]
    rcx = t43;

    // 0x14096e704: and cl, byte ptr [rbp - 2]
    rcx = t44;

    // 0x14096e707: and cl, r8b
    rcx = t45;

    // 0x14096e70a: movzx ecx, cl
    rcx = t46;

    // 0x14096e714: mov rsi, rcx
    rsi = v5680;

    // 0x14096e71b: add rdx, rax
    rdx = v5652;

    // 0x14096e722: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2824;

    // 0x14096e72c: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4139;

    // 0x14096e733: mov rax, rbx
    rax = v5740;

    // 0x14096e739: mov r12, qword ptr [rbp - 0x60]
    r12 = v2807;

    // 0x14096e73d: sub r12, rax
    r12 = v5751;

    // 0x14096e740: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3665;

    // 0x14096e744: or rdx, qword ptr [rbp - 0x48]
    rdx = v5761;

    // 0x14096e748: mov rcx, rdx
    rcx = v5763;

    // 0x14096e74b: mov r10, rdx
    r10 = v5763;

    // 0x14096e752: imul rcx, r12
    rcx = v5753;

    // 0x14096e756: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5466;

    // 0x14096e75d: sub rdx, rax
    rdx = v5789;

    // 0x14096e760: lea r8, [rcx + rax]
    r8 = v5785;

    // 0x14096e764: sub rdx, rcx
    rdx = t47;

    // 0x14096e767: sub r12, rcx
    r12 = t48;

    // 0x14096e76a: mov r9, qword ptr [rbp - 0x80]
    r9 = v5046;

    // 0x14096e772: add r8, rdx
    r8 = v5799;

    // 0x14096e775: mov rcx, r12
    rcx = v5809;

    // 0x14096e778: sub rcx, rdx
    rcx = v5831;

    // 0x14096e77b: or rsi, qword ptr [rbp - 0x40]
    rsi = v5284;

    // 0x14096e783: mov rax, qword ptr [rbp - 0x10]
    rax = v5118;

    // 0x14096e787: or rax, rsi
    rax = v5841;

    // 0x14096e78e: mov r11, rax
    r11 = v5861;

    // 0x14096e795: add rcx, r8
    rcx = v5823;

    // 0x14096e79c: mov rax, qword ptr [rbp - 0xf0]
    rax = v3095;

    // 0x14096e7a3: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3197;

    // 0x14096e7aa: sub rsi, rax
    rsi = t49;

    // 0x14096e7ad: add rsi, qword ptr [rbp - 0xe0]
    rsi = t50;

    // 0x14096e7b4: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2986;

    // 0x14096e7bb: sub r12, rax
    r12 = t51;

    // 0x14096e7be: mov rcx, r10
    rcx = v5772;

    // 0x14096e7c1: imul rcx, r12
    rcx = v5926;

    // 0x14096e7c5: lea rdx, [rcx + rax]
    rdx = t52;

    // 0x14096e7c9: sub rsi, rcx
    rsi = t53;

    // 0x14096e7cc: sub r12, rcx
    r12 = t54;

    // 0x14096e7d3: add rdx, rsi
    rdx = v5940;

    // 0x14096e7d6: sub r12, rsi
    r12 = v5950;

    // 0x14096e7dd: add r12, rdx
    r12 = v5962;

    // 0x14096e7e0: mov rsi, rbx
    rsi = v5740;

    // 0x14096e7e5: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3030;

    // 0x14096e7ec: or edx, edi
    rdx = t55;

    // 0x14096e7ee: lea ecx, [rbx + rdi]
    rcx = t56;

    // 0x14096e7f1: mov r11d, ecx
    r11 = t56;

    // 0x14096e7fd: and r11d, eax
    r11 = t57;

    // 0x14096e802: mov r9, rdi
    r9 = v5994;

    // 0x14096e805: shr r9, 0x1d
    r9 = t58;

    // 0x14096e809: mov r8, rsi
    r8 = v5990;

    // 0x14096e816: lea r14d, [r8 + r9]
    r14 = t59;

    // 0x14096e81a: or r8d, r9d
    r8 = t60;

    // 0x14096e822: seta dl
    rdx = t61;

    // 0x14096e82a: seta bl
    rbx = t62;

    // 0x14096e82d: add r14d, edx
    r14 = t63;

    // 0x14096e830: mov r13d, r14d
    r13 = t63;

    // 0x14096e833: and r13d, eax
    r13 = t64;

    // 0x14096e836: sub r14d, r8d
    r14 = t65;

    // 0x14096e839: sub r14d, ebx
    r14 = t66;

    // 0x14096e83c: and eax, r14d
    rax = t67;

    // 0x14096e83f: shl r14, 0x1d
    r14 = t68;

    // 0x14096e843: or rcx, r14
    rcx = v6158;

    // 0x14096e84a: shr rdi, 0x3a
    rdi = t69;

    // 0x14096e851: or r15b, dil
    r15 = t70;

    // 0x14096e857: seta r10b
    r10 = t71;

    // 0x14096e85b: add r9d, edx
    r9 = t72;

    // 0x14096e865: sete r9b
    r9 = t73;

    // 0x14096e869: and dl, r9b
    rdx = t74;

    // 0x14096e86c: or dl, r10b
    rdx = t75;

    // 0x14096e872: mov r10, qword ptr [rbp - 0x90]
    r10 = v2792;

    // 0x14096e879: mov r9, qword ptr [rbp - 0x18]
    r9 = v5704;

    // 0x14096e880: mov r9, qword ptr [rbp - 0x60]
    r9 = v5885;

    // 0x14096e88c: seta r9b
    r9 = t76;

    // 0x14096e890: add r8d, ebx
    r8 = t77;

    // 0x14096e893: neg r8d
    r8 = t78;

    // 0x14096e89d: sete r8b
    r8 = t79;

    // 0x14096e8a1: add sil, dil
    rsi = t70;

    // 0x14096e8a4: add sil, dl
    rsi = t80;

    // 0x14096e8a7: and bl, r8b
    rbx = t81;

    // 0x14096e8aa: or bl, r9b
    rbx = t82;

    // 0x14096e8ad: add bl, r15b
    rbx = t83;

    // 0x14096e8b0: sub sil, bl
    rsi = t84;

    // 0x14096e8bd: and rcx, rax
    rcx = t85;

    // 0x14096e8c0: movzx edx, sil
    rdx = t86;

    // 0x14096e8c4: shl rdx, 0x3a
    rdx = t87;

    // 0x14096e8c8: or rcx, rdx
    rcx = t88;

    // 0x14096e8cb: mov r15, qword ptr [rbp - 0x80]
    r15 = v5046;

    // 0x14096e8cf: mov rdx, r15
    rdx = v6386;

    // 0x14096e8d2: or rdx, qword ptr [rbp - 0x38]
    rdx = v5680;

    // 0x14096e8d6: mov rax, qword ptr [rbp - 0x10]
    rax = v5118;

    // 0x14096e8da: or rdx, rax
    rdx = v6397;

    // 0x14096e8dd: or rdx, qword ptr [rbp - 0x20]
    rdx = v5763;

    // 0x14096e8e1: mov r8, qword ptr [rbp - 0x110]
    r8 = v3056;

    // 0x14096e8e8: sub r8, rcx
    r8 = t89;

    // 0x14096e8eb: imul r8, rdx
    r8 = v6415;

    // 0x14096e8ef: add r8, rcx
    r8 = t90;

    // 0x14096e903: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3866;

    // 0x14096e90a: mov rdx, r11
    rdx = v6448;

    // 0x14096e90d: xor rdx, r8
    rdx = v6446;

    // 0x14096e914: mov rcx, rdx
    rcx = v6459;

    // 0x14096e91b: mov r9, rdx
    r9 = v6459;

    // 0x14096e928: mov r14, qword ptr [rbp - 0x130]
    r14 = v3082;

    // 0x14096e92f: mov r10, r14
    r10 = v6495;

    // 0x14096e932: and r10, 0xffffffffffffff00
    r10 = t91;

    // 0x14096e939: or r10, r11
    r10 = v6499;

    // 0x14096e946: xor r11, rbx
    r11 = v6513;

    // 0x14096e94d: mov rcx, r11
    rcx = v6522;

    // 0x14096e954: mov rdx, r11
    rdx = v6522;

    // 0x14096e987: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3069;

    // 0x14096e98b: mov r11, qword ptr [rbp - 0x118]
    r11 = v3149;

    // 0x14096e992: sub rbx, r11
    rbx = v6588;

    // 0x14096e995: mov rcx, r15
    rcx = v6386;

    // 0x14096e998: or rcx, qword ptr [rbp - 0x28]
    rcx = v2835;

    // 0x14096e9a0: add r11, rcx
    r11 = v6609;

    // 0x14096e9a3: sub r8, r11
    r8 = v6584;

    // 0x14096e9b3: sub rbx, rcx
    rbx = v6592;

    // 0x14096e9ba: add r11, r9
    r11 = v6647;

    // 0x14096e9bd: sub rbx, r9
    rbx = v6639;

    // 0x14096e9c0: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5841;

    // 0x14096e9c8: add rbx, r11
    rbx = v6651;

    // 0x14096e9d9: imul rcx, r10
    rcx = t92;

    // 0x14096e9dd: mov r8, r14
    r8 = v6495;

    // 0x14096e9e0: sub r10, r14
    r10 = t93;

    // 0x14096e9e7: sub rcx, r14
    rcx = t94;

    // 0x14096e9ea: sub rcx, r10
    rcx = v6712;

    // 0x14096e9f1: add rcx, r10
    rcx = v6708;

    // 0x14096e9f4: add r8, rcx
    r8 = v6698;

    // 0x14096e9fe: add rcx, r8
    rcx = v6740;

    // 0x14096ea01: mov rax, qword ptr [rbp - 0x138]
    rax = v3121;

    // 0x14096ea08: mov r9, rax
    r9 = v6768;

    // 0x14096ea14: mov rbx, qword ptr [rbp - 0x140]
    rbx = v3108;

    // 0x14096ea1b: sbb r8, rbx
    r8 = v6780;

    // 0x14096ea1e: mov r12, qword ptr [rbp - 0x120]
    r12 = v3266;

    // 0x14096ea25: sub r12, rax
    r12 = v6792;

    // 0x14096ea28: mov r13, qword ptr [rbp - 0x128]
    r13 = v3289;

    // 0x14096ea2f: sbb r13, rbx
    r13 = v6802;

    // 0x14096ea3a: add rax, r12
    rax = v6816;

    // 0x14096ea3d: mov r14, rax
    r14 = v6820;

    // 0x14096ea43: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4040;

    // 0x14096ea50: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2898;

    // 0x14096ea90: sub r9, r12
    r9 = v6772;

    // 0x14096ea93: sbb r8, r13
    r8 = v6784;

    // 0x14096ea96: add r9, rax
    r9 = v6882;

    // 0x14096ea99: adc r8, r11
    r8 = v6897;

    // 0x14096eabe: add r14, rax
    r14 = v6961;

    // 0x14096eac4: mov sil, byte ptr [rbp - 3]
    rsi = t95;

    // 0x14096eac8: and sil, byte ptr [rbp - 1]
    rsi = t96;

    // 0x14096eacc: and sil, byte ptr [rbp - 2]
    rsi = t97;

    // 0x14096ead0: movzx r8d, sil
    r8 = t98;

    // 0x14096ead7: mov r10, qword ptr [rbp - 0x40]
    r10 = v5284;

    // 0x14096eadb: or r8, r10
    r8 = v7008;

    // 0x14096eade: add rax, r12
    rax = v6816;

    // 0x14096eae4: mov r12, qword ptr [rbp - 0x90]
    r12 = v2792;

    // 0x14096eaeb: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6673;

    // 0x14096eb00: sbb r9, rdx
    r9 = v7056;

    // 0x14096eb13: add rax, r14
    rax = v6965;

    // 0x14096eb29: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3134;

    // 0x14096eb30: mov rax, qword ptr [rbp - 0x98]
    rax = v5466;

    // 0x14096eb37: sub rdx, rax
    rdx = v7123;

    // 0x14096eb3a: mov r8, qword ptr [rbp - 0x20]
    r8 = v5763;

    // 0x14096eb3e: imul r8, rdx
    r8 = v7127;

    // 0x14096eb42: mov rcx, qword ptr [rbp - 0x150]
    rcx = v2999;

    // 0x14096eb49: sub rcx, rax
    rcx = v7141;

    // 0x14096eb4c: add rax, r8
    rax = v7137;

    // 0x14096eb4f: sub rcx, r8
    rcx = t99;

    // 0x14096eb52: sub rdx, r8
    rdx = t100;

    // 0x14096eb59: add rax, rcx
    rax = v7151;

    // 0x14096eb5c: sub rdx, rcx
    rdx = v7167;

    // 0x14096eb64: add rdx, rax
    rdx = v7179;

    // 0x14096eb80: mov r9, qword ptr [rbp - 0x48]
    r9 = v4960;

    // 0x14096eb92: sub rcx, rax
    rcx = v7234;

    // 0x14096eb95: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2835;

    // 0x14096eb9d: add rcx, rax
    rcx = v7230;

    // 0x14096eba0: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4989;

    // 0x14096eba7: sub rdx, rcx
    rdx = v7258;

    // 0x14096ebb7: mov r11, qword ptr [rbp - 0x10]
    r11 = v5118;

    // 0x14096ebbf: add rax, rcx
    rax = v7250;

    // 0x14096ebcc: sub rcx, rax
    rcx = v7292;

    // 0x14096ebcf: add rax, qword ptr [rbp - 0xa8]
    rax = v2794;

    // 0x14096ebe7: add rdx, rcx
    rdx = v7312;

    // 0x14096ec0e: mov rax, qword ptr [rbp - 0xd8]
    rax = v4757;

    // 0x14096ec27: add rax, rsi
    rax = v7367;

    // 0x14096ec2a: mov rcx, r9
    rcx = v7228;

    // 0x14096ec2d: or rcx, rdi
    rcx = v7244;

    // 0x14096ec34: sub rsi, rcx
    rsi = v7363;

    // 0x14096ec37: mov rdi, rcx
    rdi = v7386;

    // 0x14096ec44: lea rcx, [rsi + rax]
    rcx = v7400;

    // 0x14096ec4c: or r11, r10
    r11 = v7008;

    // 0x14096ec4f: sub rsi, rcx
    rsi = v7390;

    // 0x14096ec5c: add rdx, rsi
    rdx = v7423;

    // 0x14096ec63: sub rsi, rdx
    rsi = v7415;

    // 0x14096ec66: add rsi, rax
    rsi = v7400;

    // 0x14096ec6e: mov rax, r8
    rax = v7359;

    // 0x14096ec71: add rax, qword ptr [rbp - 0x68]
    rax = v3043;

    // 0x14096ec75: add rax, rdi
    rax = v7459;

    // 0x14096ec78: add rax, rcx
    rax = v7467;

    // 0x14096ec7b: add rax, rdx
    rax = v7475;

    // 0x14096ec7e: add rax, rsi
    rax = v7483;

    // 0x14096ec81: mov rcx, rax
    rcx = v7491;

    // 0x14096ec9c: pop rbp
    rbp = v2057;

    // 0x142b9fd27: mov rbp, rsp
    rbp = v7532;

    // 0x142b9fd31: mov rax, qword ptr [r12]
    rax = v6247;

    // 0x142b9fd3c: mov rax, qword ptr [r12 + 8]
    rax = v6260;

    // 0x142b9fd48: mov rax, qword ptr [r12 + 0x30]
    rax = v5982;

    // 0x142b9fd56: mov rsi, qword ptr [r12 + 0x198]
    rsi = v7324;

    // 0x142b9fd7d: mov r11, rdx
    r11 = v7623;

    // 0x142b9fd80: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x142b9fd92: mov rdx, rax
    rdx = v7631;

    // 0x142b9fda5: mov r15, qword ptr [r12 + 0x50]
    r15 = v2054;

    // 0x142b9fdae: imul r8, r11
    r8 = v7651;

    // 0x142b9fdb8: mov r14, qword ptr [r12 + 0x88]
    r14 = v2058;

    // 0x142b9fdc7: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x142b9fdd6: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v6427;

    // 0x142b9fde5: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x142b9fdf1: mov r13, qword ptr [r12 + 0xf8]
    r13 = v2053;

    // 0x142b9fdfd: mov r9, qword ptr [r12 + 0x100]
    r9 = v7035;

    // 0x142b9fe0c: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x142b9fe18: mov r10, qword ptr [r12 + 0x150]
    r10 = v6760;

    // 0x142b9fe27: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x142b9fe33: mov r8, qword ptr [r12 + 0x160]
    r8 = v7085;

    // 0x142b9fe42: mov r8, qword ptr [r12 + 0x168]
    r8 = v7093;

    // 0x142b9fe51: mov r8, qword ptr [r12 + 0x170]
    r8 = v7199;

    // 0x142b9fe7b: mov r8, rax
    r8 = v7631;

    // 0x142b9fe8e: imul r9, r11
    r9 = v7882;

    // 0x142b9feb3: mov r8, rax
    r8 = v7631;

    // 0x142b9fec6: imul r9, r11
    r9 = v7944;

    // 0x142b9feeb: mov r8, rax
    r8 = v7631;

    // 0x142b9fefe: imul r9, r11
    r9 = v8006;

    // 0x142b9ff23: mov rdi, rax
    rdi = v7631;

    // 0x142b9ff36: imul r8, r11
    r8 = v8068;

    // 0x142b9ff5b: mov rdi, rax
    rdi = v7631;

    // 0x142b9ff6e: imul r8, r11
    r8 = v8130;

    // 0x142b9ff93: mov rdi, rax
    rdi = v7631;

    // 0x142b9ffa6: imul r8, r11
    r8 = v8192;

    // 0x142b9ffba: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7770;

    // 0x142b9ffcf: mov rdx, rax
    rdx = v7631;

    // 0x142b9ffe2: imul rdi, r11
    rdi = v8256;

    // 0x142ba004d: imul rax, r11
    rax = v8376;

    // 0x142ba0094: imul rax, r11
    rax = v8460;

    // 0x142ba00b4: mov r8, qword ptr [rbp - 0x48]
    r8 = v7731;

    // 0x142ba00b8: mov r15, r8
    r15 = v8501;

    // 0x142ba00be: mov r14, r8
    r14 = v8501;

    // 0x142ba00cf: mov rcx, rbx
    rcx = v8528;

    // 0x142ba00dd: mov r10, rdx
    r10 = v8541;

    // 0x142ba00eb: add r10, r11
    r10 = v8554;

    // 0x142ba00ee: mov r9, r10
    r9 = v8558;

    // 0x142ba00f1: add r10, rcx
    r10 = v8534;

    // 0x142ba0108: add r12, r12
    r12 = v8589;

    // 0x142ba0115: add rcx, r10
    rcx = v8604;

    // 0x142ba0118: mov rdi, rcx
    rdi = v8606;

    // 0x142ba011b: sub rcx, r12
    rcx = v8606;

    // 0x142ba016a: mov r15, rbx
    r15 = v8698;

    // 0x142ba01b1: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v8401;

    // 0x142ba01ca: mov rdx, r15
    rdx = v8869;

    // 0x142ba01e1: mov r15, qword ptr [rbp - 0x98]
    r15 = v7627;

    // 0x142ba01e8: mov rcx, r15
    rcx = v8898;

    // 0x142ba0205: mov rcx, rdx
    rcx = v8876;

    // 0x142ba0227: mov r14, qword ptr [rbp - 0xa0]
    r14 = v7705;

    // 0x142ba022e: mov rdx, r14
    rdx = v8967;

    // 0x142ba0251: imul rdi, r10
    rdi = v8998;

    // 0x142ba02a2: mov rdx, r11
    rdx = v8902;

    // 0x142ba02a5: mov rcx, qword ptr [rcx + r11]
    rcx = v8841;

    // 0x142ba02b0: mov rax, qword ptr [rax + r11]
    rax = v8841;

    // 0x142ba02c2: imul rbx, r10
    rbx = v9064;

    // 0x142ba02dd: mov rdi, rax
    rdi = v9169;

    // 0x142ba030a: mov r11, qword ptr [rbp - 0x10]
    r11 = v7625;

    // 0x142ba030e: imul rdx, r11
    rdx = v9207;

    // 0x142ba0332: imul rcx, r10
    rcx = v9248;

    // 0x142ba0360: add rdx, r9
    rdx = v9303;

    // 0x142ba0391: imul rax, r11
    rax = v9362;

    // 0x142ba03b9: imul rbx, r10
    rbx = v9412;

    // 0x142ba03f0: mov rdx, rcx
    rdx = v9477;

    // 0x142ba03fd: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7580;

    // 0x142ba0401: mov r14, rsi
    r14 = v9489;

    // 0x142ba0404: xor r14, rbx
    r14 = t101;

    // 0x142ba0407: imul r14, rbx
    r14 = t102;

    // 0x142ba040b: mov rcx, r14
    rcx = v9500;

    // 0x142ba040e: shr rcx, 0x3c
    rcx = t103;

    // 0x142ba0412: mov rax, r14
    rax = v9500;

    // 0x142ba0415: shr rax, 0x20
    rax = t104;

    // 0x142ba0419: shr rax, cl
    rax = t105;

    // 0x142ba0420: add rdx, r9
    rdx = v9485;

    // 0x142ba0427: xor rax, r14
    rax = t106;

    // 0x142ba042a: imul rax, rbx
    rax = t107;

    // 0x142ba0438: mov r14, rsi
    r14 = v9489;

    // 0x142ba043b: xor r14, r9
    r14 = t108;

    // 0x142ba043e: imul r14, r9
    r14 = t109;

    // 0x142ba0442: mov rcx, r14
    rcx = v9574;

    // 0x142ba0445: shr rcx, 0x3c
    rcx = t110;

    // 0x142ba0449: mov rbx, r14
    rbx = v9574;

    // 0x142ba044c: shr rbx, 0x20
    rbx = t111;

    // 0x142ba0450: shr rbx, cl
    rbx = t112;

    // 0x142ba0453: xor rbx, r14
    rbx = t113;

    // 0x142ba0456: imul rbx, r9
    rbx = t114;

    // 0x142ba045a: xor rbx, rax
    rbx = t115;

    // 0x142ba0467: mov r12, rsi
    r12 = v9489;

    // 0x142ba046a: xor r12, r15
    r12 = t116;

    // 0x142ba046d: imul r12, r15
    r12 = t117;

    // 0x142ba0471: mov rcx, r12
    rcx = v9632;

    // 0x142ba0474: shr rcx, 0x3c
    rcx = t118;

    // 0x142ba0478: mov r9, r12
    r9 = v9632;

    // 0x142ba047b: shr r9, 0x20
    r9 = t119;

    // 0x142ba047f: shr r9, cl
    r9 = t120;

    // 0x142ba048c: add r14, rbx
    r14 = t121;

    // 0x142ba048f: xor r9, r12
    r9 = t122;

    // 0x142ba0492: imul r9, r15
    r9 = t123;

    // 0x142ba0496: xor r9, rax
    r9 = t124;

    // 0x142ba04a3: mov r15, rsi
    r15 = v9489;

    // 0x142ba04a6: xor r15, rbx
    r15 = t125;

    // 0x142ba04a9: imul r15, rbx
    r15 = t126;

    // 0x142ba04ad: mov rcx, r15
    rcx = v9700;

    // 0x142ba04b0: shr rcx, 0x3c
    rcx = t127;

    // 0x142ba04b4: mov r12, r15
    r12 = v9700;

    // 0x142ba04b7: shr r12, 0x20
    r12 = t128;

    // 0x142ba04bb: shr r12, cl
    r12 = t129;

    // 0x142ba04c8: xor rcx, r9
    rcx = t130;

    // 0x142ba04cb: xor r12, r15
    r12 = t131;

    // 0x142ba04ce: imul r12, rbx
    r12 = t132;

    // 0x142ba04d2: xor r12, rax
    r12 = t133;

    // 0x142ba04df: xor r9, r12
    r9 = t134;

    // 0x142ba04f8: or r9, rcx
    r9 = t135;

    // 0x142ba04fb: sete bl
    rbx = t136;

    // 0x142ba0508: mov r15, rsi
    r15 = v9489;

    // 0x142ba050b: xor r15, r9
    r15 = t137;

    // 0x142ba050e: imul r15, r9
    r15 = t138;

    // 0x142ba0512: mov rcx, r15
    rcx = v9833;

    // 0x142ba0515: shr rcx, 0x3c
    rcx = t139;

    // 0x142ba0519: mov r12, r15
    r12 = v9833;

    // 0x142ba051c: shr r12, 0x20
    r12 = t140;

    // 0x142ba0520: shr r12, cl
    r12 = t141;

    // 0x142ba0523: xor r12, r15
    r12 = t142;

    // 0x142ba0526: imul r12, r9
    r12 = t143;

    // 0x142ba052a: xor r12, rax
    r12 = t144;

    // 0x142ba053c: sete cl
    rcx = t145;

    // 0x142ba053f: mov rsi, rcx
    rsi = v9897;

    // 0x142ba054c: mov r8, qword ptr [rbp - 0x48]
    r8 = v7731;

    // 0x142ba0550: mov r15, r8
    r15 = v9903;

    // 0x142ba0553: xor r15, r9
    r15 = v9901;

    // 0x142ba055a: mov rcx, r15
    rcx = v9914;

    // 0x142ba0561: mov rax, r15
    rax = v9914;

    // 0x142ba056b: and esi, ebx
    rsi = t146;

    // 0x142ba0585: mov rbx, r8
    rbx = v9903;

    // 0x142ba0588: xor rbx, r9
    rbx = v9973;

    // 0x142ba058f: mov rcx, rbx
    rcx = v9984;

    // 0x142ba0596: mov r15, rbx
    r15 = v9984;

    // 0x142ba05c1: mov r12, r8
    r12 = v9903;

    // 0x142ba05c4: xor r12, r15
    r12 = v10040;

    // 0x142ba05cb: mov rcx, r12
    rcx = v10051;

    // 0x142ba05d2: mov rbx, r12
    rbx = v10051;

    // 0x142ba05f0: mov r12, r8
    r12 = v9903;

    // 0x142ba05f3: xor r12, r15
    r12 = v10098;

    // 0x142ba05fa: mov rcx, r12
    rcx = v10109;

    // 0x142ba0601: mov r13, r12
    r13 = v10109;

    // 0x142ba0632: imul r14, rsi
    r14 = t147;

    // 0x142ba0636: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7595;

    // 0x142ba063c: mov rdx, r11
    rdx = v9215;

    // 0x142ba0652: sub r9, r14
    r9 = t148;

    // 0x142ba0655: imul r9, rsi
    r9 = v10211;

    // 0x142ba066c: mov r15, r8
    r15 = v9903;

    // 0x142ba066f: xor r15, rbx
    r15 = v10239;

    // 0x142ba0676: mov rcx, r15
    rcx = v10250;

    // 0x142ba067d: mov r12, r15
    r12 = v10250;

    // 0x142ba0687: mov rcx, rsi
    rcx = v10237;

    // 0x142ba06a4: add r9, r14
    r9 = t149;

    // 0x142ba06a7: mov rax, r12
    rax = v10310;

    // 0x142ba06aa: sub rax, r9
    rax = t150;

    // 0x142ba06b7: add rdx, rax
    rdx = t151;

    // 0x142ba06be: add rdx, r9
    rdx = v10328;

    // 0x142ba06c1: mov rsi, rdx
    rsi = v10360;

    // 0x142ba06ce: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7796;

    // 0x142ba06d2: mov rbx, rdx
    rbx = v10372;

    // 0x142ba06d5: xor rbx, r9
    rbx = t152;

    // 0x142ba06d8: imul rbx, r9
    rbx = t153;

    // 0x142ba06dc: mov rcx, rbx
    rcx = v10383;

    // 0x142ba06df: shr rcx, 0x3c
    rcx = t154;

    // 0x142ba06e3: mov rax, rbx
    rax = v10383;

    // 0x142ba06e6: shr rax, 0x20
    rax = t155;

    // 0x142ba06ea: shr rax, cl
    rax = t156;

    // 0x142ba06f7: mov r15, rdx
    r15 = v10372;

    // 0x142ba06fa: xor r15, r14
    r15 = t157;

    // 0x142ba06fd: imul r15, r14
    r15 = t158;

    // 0x142ba0701: mov rcx, r15
    rcx = v10423;

    // 0x142ba0704: shr rcx, 0x3c
    rcx = t159;

    // 0x142ba0708: mov r12, r15
    r12 = v10423;

    // 0x142ba070b: shr r12, 0x20
    r12 = t160;

    // 0x142ba070f: shr r12, cl
    r12 = t161;

    // 0x142ba0712: xor rax, rbx
    rax = t162;

    // 0x142ba0715: imul rax, r9
    rax = t163;

    // 0x142ba0719: xor r12, r15
    r12 = t164;

    // 0x142ba071c: imul r12, r14
    r12 = t165;

    // 0x142ba0720: xor r12, rax
    r12 = t166;

    // 0x142ba072d: xor r9, r12
    r9 = t167;

    // 0x142ba073a: mov r14, rdx
    r14 = v10372;

    // 0x142ba073d: xor r14, rbx
    r14 = t168;

    // 0x142ba0740: imul r14, rbx
    r14 = t169;

    // 0x142ba0744: mov rcx, r14
    rcx = v10501;

    // 0x142ba0747: shr rcx, 0x3c
    rcx = t170;

    // 0x142ba074b: mov r15, r14
    r15 = v10501;

    // 0x142ba074e: shr r15, 0x20
    r15 = t171;

    // 0x142ba0752: shr r15, cl
    r15 = t172;

    // 0x142ba0755: xor r15, r14
    r15 = t173;

    // 0x142ba0758: imul r15, rbx
    r15 = t174;

    // 0x142ba075c: xor r15, rax
    r15 = t175;

    // 0x142ba0769: xor rcx, r15
    rcx = t176;

    // 0x142ba077c: sub r14, rsi
    r14 = t177;

    // 0x142ba078a: imul r14, r11
    r14 = v10568;

    // 0x142ba078e: or rcx, r9
    rcx = t178;

    // 0x142ba0791: sete bl
    rbx = t179;

    // 0x142ba079e: mov r15, rdx
    r15 = v10372;

    // 0x142ba07a1: xor r15, r9
    r15 = t180;

    // 0x142ba07a4: imul r15, r9
    r15 = t181;

    // 0x142ba07a8: mov rcx, r15
    rcx = v10613;

    // 0x142ba07ab: shr rcx, 0x3c
    rcx = t182;

    // 0x142ba07af: mov r12, r15
    r12 = v10613;

    // 0x142ba07b2: shr r12, 0x20
    r12 = t183;

    // 0x142ba07b6: shr r12, cl
    r12 = t184;

    // 0x142ba07b9: and bl, r10b
    rbx = t185;

    // 0x142ba07bc: xor r12, r15
    r12 = t186;

    // 0x142ba07bf: imul r12, r9
    r12 = t187;

    // 0x142ba07c3: xor r12, rax
    r12 = t188;

    // 0x142ba07d9: sete r9b
    r9 = t189;

    // 0x142ba07dd: movzx ecx, bl
    rcx = t190;

    // 0x142ba07e0: and r9d, ecx
    r9 = t191;

    // 0x142ba07e3: mov r13, r9
    r13 = v10686;

    // 0x142ba07f4: xor rdx, r9
    rdx = t192;

    // 0x142ba07f7: imul rdx, r9
    rdx = t193;

    // 0x142ba07fb: mov rcx, rdx
    rcx = v10715;

    // 0x142ba07fe: shr rcx, 0x3c
    rcx = t194;

    // 0x142ba0802: mov r11, rdx
    r11 = v10715;

    // 0x142ba0805: shr r11, 0x20
    r11 = t195;

    // 0x142ba0809: shr r11, cl
    r11 = t196;

    // 0x142ba080c: xor r11, rdx
    r11 = t197;

    // 0x142ba080f: imul r11, r9
    r11 = t198;

    // 0x142ba0813: xor r11, rax
    r11 = t199;

    // 0x142ba081d: mov rcx, r11
    rcx = v10755;

    // 0x142ba0820: mov rax, rsi
    rax = v10368;

    // 0x142ba0827: sub rcx, rsi
    rcx = t200;

    // 0x142ba082a: sub rcx, r14
    rcx = t201;

    // 0x142ba0837: add rsi, rcx
    rsi = t202;

    // 0x142ba0844: mov r9, r8
    r9 = v9903;

    // 0x142ba0847: xor r9, r10
    r9 = v10814;

    // 0x142ba084e: mov rcx, r9
    rcx = v10825;

    // 0x142ba0855: mov rbx, r9
    rbx = v10825;

    // 0x142ba086c: mov r12, r8
    r12 = v9903;

    // 0x142ba086f: xor r12, r15
    r12 = v10861;

    // 0x142ba0876: mov rcx, r12
    rcx = v10872;

    // 0x142ba087d: mov r9, r12
    r9 = v10872;

    // 0x142ba0892: imul rsi, r13
    rsi = t203;

    // 0x142ba0896: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8497;

    // 0x142ba089d: lea r10, [r14 + rsi]
    r10 = t204;

    // 0x142ba08a1: add r10, rax
    r10 = t205;

    // 0x142ba08ae: sub r13, r10
    r13 = t206;

    // 0x142ba08dd: mov r15, r8
    r15 = v9903;

    // 0x142ba08e0: xor r15, rbx
    r15 = v10987;

    // 0x142ba08e7: mov rcx, r15
    rcx = v10998;

    // 0x142ba08ee: mov r12, r15
    r12 = v10998;

    // 0x142ba090f: sete r11b
    r11 = t207;

    // 0x142ba0921: mov r15, r8
    r15 = v9903;

    // 0x142ba0924: xor r15, rbx
    r15 = v11061;

    // 0x142ba092b: mov rcx, r15
    rcx = v11072;

    // 0x142ba0932: mov r12, r15
    r12 = v11072;

    // 0x142ba0953: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9117;

    // 0x142ba0957: mov rdx, qword ptr [rbp - 0x60]
    rdx = v9776;

    // 0x142ba0963: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9140;

    // 0x142ba0967: mov rdx, qword ptr [rbp - 0x70]
    rdx = v9791;

    // 0x142ba0985: xor r8, rdi
    r8 = v11169;

    // 0x142ba098c: mov rcx, r8
    rcx = v11178;

    // 0x142ba0993: mov rbx, r8
    rbx = v11178;

    // 0x142ba09a7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9315;

    // 0x142ba09ab: mov r12, qword ptr [rbp - 0x68]
    r12 = v9533;

    // 0x142ba09c1: mov rcx, rbx
    rcx = v11235;

    // 0x142ba09c4: sub rcx, qword ptr [rbp - 0x58]
    rcx = t208;

    // 0x142ba09c8: sub rcx, r14
    rcx = t209;

    // 0x142ba09cb: sub rcx, rsi
    rcx = t210;

    // 0x142ba09ce: sub rcx, r13
    rcx = v11271;

    // 0x142ba09db: add rax, rcx
    rax = t211;

    // 0x142ba09de: add r10, qword ptr [rbp - 0xe0]
    r10 = t212;

    // 0x142ba09e5: add r10, r13
    r10 = v11297;

    // 0x142ba09f2: add rdx, r10
    rdx = t213;

    // 0x142ba09f5: and r11b, byte ptr [rbp - 1]
    r11 = t207;

    // 0x142ba09f9: and r11b, r15b
    r11 = t207;

    // 0x142ba0a07: mov r13, rcx
    r13 = v11339;

    // 0x142ba0a0e: add rdx, rax
    rdx = v11315;

    // 0x142ba0a15: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7580;

    // 0x142ba0a19: lea ecx, [rbx + 4]
    rcx = t214;

    // 0x142ba0a1c: and ecx, 0x7ffffff
    rcx = t215;

    // 0x142ba0a22: mov rax, rbx
    rax = v11382;

    // 0x142ba0a25: shr rax, 0x1b
    rax = t216;

    // 0x142ba0a2e: setb dl
    rdx = t217;

    // 0x142ba0a31: add eax, edx
    rax = t218;

    // 0x142ba0a33: mov rsi, rax
    rsi = v11422;

    // 0x142ba0a36: shl rsi, 0x1b
    rsi = t219;

    // 0x142ba0a3a: or rcx, rsi
    rcx = t220;

    // 0x142ba0a3d: mov rsi, rbx
    rsi = v11382;

    // 0x142ba0a40: shr rsi, 0x36
    rsi = t221;

    // 0x142ba0a4b: sete dil
    rdi = t222;

    // 0x142ba0a4f: and edi, edx
    rdi = t223;

    // 0x142ba0a51: add edi, esi
    rdi = t224;

    // 0x142ba0a5d: and rax, rcx
    rax = t225;

    // 0x142ba0a60: shl rdi, 0x36
    rdi = t226;

    // 0x142ba0a64: or rax, rdi
    rax = t227;

    // 0x142ba0a71: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7595;

    // 0x142ba0a85: xor rdx, qword ptr [rbp - 0x78]
    rdx = t228;

    // 0x142ba0a89: mov r15, qword ptr [rbp - 0xd8]
    r15 = v7567;

    // 0x142ba0a90: sub r15, rax
    r15 = t229;

    // 0x142ba0a93: mov rcx, r15
    rcx = v11541;

    // 0x142ba0a96: mov rbx, qword ptr [rbp - 0x88]
    rbx = v9944;

    // 0x142ba0a9d: imul rcx, rbx
    rcx = t230;

    // 0x142ba0aa1: add rax, rcx
    rax = t231;

    // 0x142ba0aa4: sub rdx, rax
    rdx = t232;

    // 0x142ba0aa7: mov r14, qword ptr [rbp - 0xb8]
    r14 = v10191;

    // 0x142ba0aae: imul rdx, r14
    rdx = v11565;

    // 0x142ba0ab2: add rax, rdx
    rax = t233;

    // 0x142ba0ab5: add rdx, rcx
    rdx = t234;

    // 0x142ba0ab8: sub r15, rdx
    r15 = t235;

    // 0x142ba0abd: mov r8, rsi
    r8 = v11513;

    // 0x142ba0ac6: mov r9, qword ptr [rbp - 0x20]
    r9 = v11133;

    // 0x142ba0aca: mov rsi, r9
    rsi = v11622;

    // 0x142ba0ad0: mov r11, qword ptr [rbp - 0xc0]
    r11 = v10281;

    // 0x142ba0ad7: mov rdx, r11
    rdx = v11633;

    // 0x142ba0ade: lea rdi, [rax + rdx]
    rdi = v11579;

    // 0x142ba0ae2: sub rsi, rdi
    rsi = t236;

    // 0x142ba0ae8: mov r10, r8
    r10 = v11605;

    // 0x142ba0af1: mov r8, r9
    r8 = v11622;

    // 0x142ba0af7: sub r8, rdi
    r8 = t236;

    // 0x142ba0afa: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10686;

    // 0x142ba0afe: mov r12, qword ptr [rbp - 0x90]
    r12 = v10576;

    // 0x142ba0b05: or rcx, r12
    rcx = t237;

    // 0x142ba0b0c: imul rsi, rcx
    rsi = t238;

    // 0x142ba0b10: add rdx, rsi
    rdx = v11709;

    // 0x142ba0b13: sub r8, rsi
    r8 = t239;

    // 0x142ba0b16: add rax, rdx
    rax = t240;

    // 0x142ba0b19: mov rcx, r15
    rcx = v11595;

    // 0x142ba0b1c: sub rcx, rdx
    rcx = t241;

    // 0x142ba0b1f: mov r15, qword ptr [rbp - 0xb0]
    r15 = v10949;

    // 0x142ba0b2a: add rax, r8
    rax = v11729;

    // 0x142ba0b2d: sub rcx, r8
    rcx = v11739;

    // 0x142ba0b34: add rcx, rax
    rcx = v11753;

    // 0x142ba0b3b: mov r8, qword ptr [rbp - 0x48]
    r8 = v7731;

    // 0x142ba0b3f: mov rsi, r8
    rsi = v11792;

    // 0x142ba0b50: mov rax, rsi
    rax = v11796;

    // 0x142ba0b56: mov r9, rax
    r9 = v11807;

    // 0x142ba0b6b: mov rdx, r8
    rdx = v11792;

    // 0x142ba0b94: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7580;

    // 0x142ba0b98: sub rcx, r13
    rcx = t242;

    // 0x142ba0ba5: lea r10, [rcx + rsi]
    r10 = t243;

    // 0x142ba0ba9: imul r10, rbx
    r10 = t244;

    // 0x142ba0bad: mov rbx, r11
    rbx = v11633;

    // 0x142ba0bb0: or rbx, r14
    rbx = v11573;

    // 0x142ba0bb3: add rax, r9
    rax = v11812;

    // 0x142ba0bc2: lea r8, [rax + r9]
    r8 = v11921;

    // 0x142ba0bc9: add r9, r9
    r9 = v11925;

    // 0x142ba0bcc: mov rdi, r8
    rdi = v11923;

    // 0x142ba0bcf: sub r8, r9
    r8 = v11923;

    // 0x142ba0bd5: mov r9, rax
    r9 = v11905;

    // 0x142ba0be9: mov r11, rax
    r11 = v11905;

    // 0x142ba0c20: sub rsi, r10
    rsi = t245;

    // 0x142ba0c23: mov rax, rsi
    rax = v12083;

    // 0x142ba0c26: sub rax, r13
    rax = t246;

    // 0x142ba0c29: add r9, rax
    r9 = t247;

    // 0x142ba0c2c: add rax, qword ptr [rbp - 0x38]
    rax = t248;

    // 0x142ba0c30: add rsi, rcx
    rsi = t249;

    // 0x142ba0c33: add r10, r13
    r10 = t250;

    // 0x142ba0c36: imul r9, rbx
    r9 = v12101;

    // 0x142ba0c3a: sub rax, r9
    rax = t251;

    // 0x142ba0c3d: sub rsi, r9
    rsi = t252;

    // 0x142ba0c40: add r10, r9
    r10 = t253;

    // 0x142ba0c43: or r15, r12
    r15 = v11689;

    // 0x142ba0c46: or r15, qword ptr [rbp - 0x10]
    r15 = t254;

    // 0x142ba0c4a: imul rax, r15
    rax = t255;

    // 0x142ba0c52: sub rsi, rax
    rsi = t256;

    // 0x142ba0c55: add r10, rax
    r10 = t257;

    // 0x142ba0c62: add rax, r10
    rax = t258;

    // 0x142ba0c65: mov r8, qword ptr [rbp - 0x30]
    r8 = v11339;

    // 0x142ba0c6d: add rax, rsi
    rax = v12208;

    // 0x142ba0c77: mov r12, qword ptr [rbp - 0x80]
    r12 = v7659;

    // 0x142ba0c7b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7580;

    // 0x142ba0c7f: sub r12, rsi
    r12 = t259;

    // 0x142ba0c82: mov rdi, qword ptr [rbp - 0x88]
    rdi = v9944;

    // 0x142ba0c89: mov rax, rdi
    rax = v12253;

    // 0x142ba0c8c: imul rax, r12
    rax = t260;

    // 0x142ba0ca9: sub rcx, rsi
    rcx = t261;

    // 0x142ba0cac: sub rcx, rax
    rcx = t262;

    // 0x142ba0cb9: add rdx, rcx
    rdx = t263;

    // 0x142ba0cbc: lea rcx, [rax + rsi]
    rcx = t264;

    // 0x142ba0cc0: sub r12, rax
    r12 = t265;

    // 0x142ba0cc3: imul rdx, rbx
    rdx = v12307;

    // 0x142ba0cc7: add rcx, rdx
    rcx = t266;

    // 0x142ba0cca: sub r12, rdx
    r12 = t267;

    // 0x142ba0ccd: or r15, r8
    r15 = v12168;

    // 0x142ba0cd0: imul r12, r15
    r12 = t268;

    // 0x142ba0cd4: add r12, rcx
    r12 = t269;

    // 0x142ba0cd7: mov r8, qword ptr [rbp - 0x20]
    r8 = v11133;

    // 0x142ba0cde: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7692;

    // 0x142ba0ce5: or eax, ecx
    rax = t270;

    // 0x142ba0ce7: lea r10d, [r8 + rcx]
    r10 = t271;

    // 0x142ba0ceb: mov esi, r10d
    rsi = t271;

    // 0x142ba0cf1: mov r14, rcx
    r14 = v12368;

    // 0x142ba0cf4: sub r14, qword ptr [rbp - 0xa8]
    r14 = t272;

    // 0x142ba0cfb: or rbx, rdi
    rbx = t273;

    // 0x142ba0d02: imul rbx, r14
    rbx = t274;

    // 0x142ba0d17: and esi, edx
    rsi = t275;

    // 0x142ba0d1c: mov r9, r8
    r9 = v12364;

    // 0x142ba0d1f: mov r13, r8
    r13 = v12364;

    // 0x142ba0d2c: mov rax, rcx
    rax = v12368;

    // 0x142ba0d2f: shr rax, 0x18
    rax = t276;

    // 0x142ba0d33: lea r8d, [r9 + rax]
    r8 = t277;

    // 0x142ba0d37: or r9d, eax
    r9 = t278;

    // 0x142ba0d3e: seta dil
    rdi = t279;

    // 0x142ba0d48: seta r11b
    r11 = t280;

    // 0x142ba0d4c: add r8d, edi
    r8 = t281;

    // 0x142ba0d4f: mov esi, r8d
    rsi = t281;

    // 0x142ba0d52: and esi, edx
    rsi = t282;

    // 0x142ba0d54: sub r8d, r9d
    r8 = t283;

    // 0x142ba0d57: sub r8d, r11d
    r8 = t284;

    // 0x142ba0d5a: and edx, r8d
    rdx = t285;

    // 0x142ba0d5d: shl r8, 0x18
    r8 = t286;

    // 0x142ba0d61: or r10, r8
    r10 = v12579;

    // 0x142ba0d64: mov r8, rcx
    r8 = v12368;

    // 0x142ba0d67: shr r8, 0x30
    r8 = t287;

    // 0x142ba0d6b: mov rbx, r13
    rbx = v12462;

    // 0x142ba0d75: or r13d, r8d
    r13 = t288;

    // 0x142ba0d7d: seta cl
    rcx = t289;

    // 0x142ba0d80: add eax, edi
    rax = t290;

    // 0x142ba0d8a: sete r15b
    r15 = t291;

    // 0x142ba0d8e: and r15d, edi
    r15 = t292;

    // 0x142ba0d91: or r15d, ecx
    r15 = t293;

    // 0x142ba0d98: mov rcx, qword ptr [rbp - 0x110]
    rcx = v7033;

    // 0x142ba0d9f: mov rdx, qword ptr [rbp - 0x40]
    rdx = v11363;

    // 0x142ba0da6: mov rdx, qword ptr [rbp - 0x58]
    rdx = v11773;

    // 0x142ba0dae: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v12222;

    // 0x142ba0dbd: mov r12, rcx
    r12 = v12694;

    // 0x142ba0dc0: seta al
    rax = t294;

    // 0x142ba0dc3: add r9d, r11d
    r9 = t295;

    // 0x142ba0dc6: neg r9d
    r9 = t296;

    // 0x142ba0dd2: sete cl
    rcx = t297;

    // 0x142ba0dd5: and ecx, r11d
    rcx = t298;

    // 0x142ba0dd8: or ecx, eax
    rcx = t299;

    // 0x142ba0dda: add ecx, r13d
    rcx = t300;

    // 0x142ba0ddd: add ebx, r8d
    rbx = t301;

    // 0x142ba0de0: add ebx, r15d
    rbx = t302;

    // 0x142ba0de3: sub ebx, ecx
    rbx = t303;

    // 0x142ba0def: and rdx, r10
    rdx = t304;

    // 0x142ba0df2: shl rbx, 0x30
    rbx = t305;

    // 0x142ba0df6: or rdx, rbx
    rdx = t306;

    // 0x142ba0df9: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v12419;

    // 0x142ba0e00: sub r14, rcx
    r14 = t307;

    // 0x142ba0e03: mov rax, qword ptr [rbp - 0xa8]
    rax = v7835;

    // 0x142ba0e0a: add rax, rcx
    rax = t308;

    // 0x142ba0e0d: mov rcx, rdx
    rcx = v12852;

    // 0x142ba0e10: sub rcx, rax
    rcx = t309;

    // 0x142ba0e13: imul rcx, qword ptr [rbp - 0x90]
    rcx = v12881;

    // 0x142ba0e1b: add rax, rcx
    rax = t310;

    // 0x142ba0e1e: sub r14, rcx
    r14 = t311;

    // 0x142ba0e21: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10686;

    // 0x142ba0e25: mov r9, qword ptr [rbp - 0x30]
    r9 = v11339;

    // 0x142ba0e29: or rcx, r9
    rcx = v12909;

    // 0x142ba0e2c: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v10949;

    // 0x142ba0e33: or rcx, rbx
    rcx = v12913;

    // 0x142ba0e36: imul r14, rcx
    r14 = t312;

    // 0x142ba0e3a: add r14, rax
    r14 = t313;

    // 0x142ba0e3d: mov r15, qword ptr [rbp - 0x20]
    r15 = v11133;

    // 0x142ba0e41: mov rcx, r15
    rcx = v12941;

    // 0x142ba0e44: mov r10, qword ptr [rbp - 0xc8]
    r10 = v7692;

    // 0x142ba0e4b: or rcx, r10
    rcx = v12945;

    // 0x142ba0e4e: lea rax, [r15 + r10]
    rax = v12945;

    // 0x142ba0e52: mov rsi, rax
    rsi = v12954;

    // 0x142ba0e58: mov r8, qword ptr [rbp - 0x148]
    r8 = v7718;

    // 0x142ba0e5f: sub rdx, r8
    rdx = t314;

    // 0x142ba0e62: mov r11, qword ptr [rbp - 0x78]
    r11 = v11691;

    // 0x142ba0e66: imul rdx, r11
    rdx = t315;

    // 0x142ba0e6a: mov rcx, r10
    rcx = v12945;

    // 0x142ba0e77: and rcx, r13
    rcx = t316;

    // 0x142ba0e7a: and rsi, r13
    rsi = t317;

    // 0x142ba0e7d: shr r10, 0x24
    r10 = t318;

    // 0x142ba0e88: or edi, r10d
    rdi = t319;

    // 0x142ba0e8e: adc r15d, r10d
    r15 = t320;

    // 0x142ba0e97: sbb r15d, edi
    r15 = t321;

    // 0x142ba0ea2: shl r15, 0x24
    r15 = t322;

    // 0x142ba0ea6: sub rax, r8
    rax = t323;

    // 0x142ba0ea9: add rax, r15
    rax = t324;

    // 0x142ba0eac: sub rax, rdx
    rax = t325;

    // 0x142ba0eb3: add rax, rdx
    rax = v12978;

    // 0x142ba0eb6: lea rcx, [rax + r8]
    rcx = t326;

    // 0x142ba0eba: mov rdx, r8
    rdx = v12966;

    // 0x142ba0ebd: neg rax
    rax = t327;

    // 0x142ba0ec4: add rax, rcx
    rax = v13119;

    // 0x142ba0ecf: mov r14, qword ptr [rbp - 0x48]
    r14 = v7731;

    // 0x142ba0ee7: mov r8, qword ptr [rbp - 0x18]
    r8 = v12401;

    // 0x142ba0eeb: or r8, r11
    r8 = t328;

    // 0x142ba0eee: mov r11, qword ptr [rbp - 0x138]
    r11 = v8338;

    // 0x142ba0f06: mov rcx, qword ptr [rbp - 0x150]
    rcx = v7757;

    // 0x142ba0f11: mov r10, qword ptr [rbp - 0xd8]
    r10 = v7567;

    // 0x142ba0f18: sub rcx, r10
    rcx = t329;

    // 0x142ba0f1b: imul rcx, r8
    rcx = t330;

    // 0x142ba0f1f: mov esi, edx
    rsi = t331;

    // 0x142ba0f2b: mov rdi, qword ptr [rbp - 0x140]
    rdi = v7783;

    // 0x142ba0f32: imul rdx, rdi
    rdx = t332;

    // 0x142ba0f36: sub rdi, rsi
    rdi = t333;

    // 0x142ba0f39: imul rdi, r8
    rdi = t334;

    // 0x142ba0f3d: imul r8, r14
    r8 = t335;

    // 0x142ba0f41: sub r11, r8
    r11 = t336;

    // 0x142ba0f44: add r11, qword ptr [rbp - 0x128]
    r11 = t337;

    // 0x142ba0f4b: sub r14, r8
    r14 = t338;

    // 0x142ba0f4e: add r8, qword ptr [rbp - 0xd0]
    r8 = t339;

    // 0x142ba0f59: sub r14, r11
    r14 = v13258;

    // 0x142ba0f5c: add r8, r11
    r8 = v13266;

    // 0x142ba0f63: add r8, r14
    r8 = v13286;

    // 0x142ba0f6e: add rcx, r10
    rcx = t340;

    // 0x142ba0f71: mov r8, qword ptr [rbp - 0x118]
    r8 = v9104;

    // 0x142ba0f78: sub r8, rcx
    r8 = t341;

    // 0x142ba0f7b: mov r11, rbx
    r11 = v12920;

    // 0x142ba0f82: sub rax, rcx
    rax = t342;

    // 0x142ba0f85: add rcx, r8
    rcx = v13317;

    // 0x142ba0f88: sub rax, r8
    rax = v13341;

    // 0x142ba0f8f: add rax, rcx
    rax = v13349;

    // 0x142ba0f9a: add rdi, rsi
    rdi = t343;

    // 0x142ba0f9d: mov rax, qword ptr [rbp - 0x120]
    rax = v9091;

    // 0x142ba0fa4: sub rax, rdi
    rax = t344;

    // 0x142ba0fab: sub rdx, rdi
    rdx = t345;

    // 0x142ba0fae: add rdi, rax
    rdi = v13388;

    // 0x142ba0fb1: sub rdx, rax
    rdx = v13410;

    // 0x142ba0fb8: mov rbx, r9
    rbx = v12911;

    // 0x142ba0fbb: add rdx, rdi
    rdx = v13418;

    // 0x142ba0fd5: mov r10, qword ptr [rbp - 0x158]
    r10 = v7809;

    // 0x142ba0fdc: mov rcx, r10
    rcx = v13484;

    // 0x142ba0fed: mov rax, rcx
    rax = v13488;

    // 0x142ba1001: mov rcx, qword ptr [rbp - 0x160]
    rcx = v7822;

    // 0x142ba1010: add rdi, rdx
    rdi = v13497;

    // 0x142ba1013: add rdi, r8
    rdi = v13503;

    // 0x142ba1016: add rax, r10
    rax = v13484;

    // 0x142ba103a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v7835;

    // 0x142ba1041: sub rdi, rdx
    rdi = t346;

    // 0x142ba104e: add rdi, rcx
    rdi = t347;

    // 0x142ba1051: mov rsi, rdi
    rsi = v13592;

    // 0x142ba1054: mov r14, qword ptr [rbp - 0x88]
    r14 = v9944;

    // 0x142ba105b: imul rsi, r14
    rsi = t348;

    // 0x142ba105f: mov rax, qword ptr [rbp - 0x80]
    rax = v12270;

    // 0x142ba1066: sub rax, rsi
    rax = t349;

    // 0x142ba1069: mov r8, rax
    r8 = v13618;

    // 0x142ba1076: add rax, r8
    rax = t350;

    // 0x142ba1079: mov r8, qword ptr [rbp - 0xb8]
    r8 = v10191;

    // 0x142ba1080: imul rax, r8
    rax = v13630;

    // 0x142ba1084: add rax, rsi
    rax = t351;

    // 0x142ba1087: sub rdi, rax
    rdi = t352;

    // 0x142ba108a: add rax, rdx
    rax = t353;

    // 0x142ba108d: mov rdx, rdi
    rdx = v13652;

    // 0x142ba1090: mov r10, qword ptr [rbp - 0xc0]
    r10 = v10281;

    // 0x142ba109b: add rax, rdx
    rax = v13660;

    // 0x142ba109e: mov rsi, qword ptr [rbp - 0x70]
    rsi = v11150;

    // 0x142ba10a2: sub rsi, rax
    rsi = t354;

    // 0x142ba10a5: add rsi, rcx
    rsi = t355;

    // 0x142ba10a8: imul rsi, qword ptr [rbp - 0x38]
    rsi = t356;

    // 0x142ba10ad: sub rdi, rdx
    rdi = v13652;

    // 0x142ba10b0: sub rdi, rsi
    rdi = t357;

    // 0x142ba10b3: add rsi, rax
    rsi = t358;

    // 0x142ba10c0: add rax, rsi
    rax = t359;

    // 0x142ba10c7: add rax, rdi
    rax = v13732;

    // 0x142ba10dc: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v7554;

    // 0x142ba10e6: add rax, qword ptr [rbp - 0x100]
    rax = t360;

    // 0x142ba10ed: mov r9, qword ptr [rbp - 0x10]
    r9 = v10686;

    // 0x142ba10f1: imul rax, r9
    rax = t361;

    // 0x142ba10f5: mov rdx, qword ptr [rbp - 0x68]
    rdx = v11235;

    // 0x142ba10fc: sub rdx, rax
    rdx = t362;

    // 0x142ba1109: add rcx, rdx
    rcx = t363;

    // 0x142ba1116: add rdx, rax
    rdx = t364;

    // 0x142ba111d: add rdx, rcx
    rdx = v13819;

    // 0x142ba114e: imul rax, r14
    rax = t365;

    // 0x142ba115c: imul rdx, r14
    rdx = t366;

    // 0x142ba116a: add rcx, rdx
    rcx = t367;

    // 0x142ba116d: imul rcx, r8
    rcx = v13893;

    // 0x142ba1171: sub rdx, rcx
    rdx = t368;

    // 0x142ba117e: add rsi, rdx
    rsi = t369;

    // 0x142ba1185: sub rdx, rsi
    rdx = v13905;

    // 0x142ba1192: add rdi, rdx
    rdi = t370;

    // 0x142ba1195: imul rdi, qword ptr [rbp - 0x90]
    rdi = v13937;

    // 0x142ba119d: sub rdx, rdi
    rdx = t371;

    // 0x142ba11aa: add r8, rdx
    r8 = t372;

    // 0x142ba11ad: imul r8, r9
    r8 = t373;

    // 0x142ba11b1: sub rdx, r8
    rdx = t374;

    // 0x142ba11be: add r9, rdx
    r9 = t375;

    // 0x142ba11c5: sub rdx, r9
    rdx = v13971;

    // 0x142ba11d2: add r10, rdx
    r10 = t376;

    // 0x142ba11d9: add rax, qword ptr [rbp - 0xa0]
    rax = t377;

    // 0x142ba11e0: add rax, rcx
    rax = t378;

    // 0x142ba11e3: add rax, rsi
    rax = v14023;

    // 0x142ba11e6: add rax, rdi
    rax = t379;

    // 0x142ba11e9: add rax, r8
    rax = t380;

    // 0x142ba11ec: add rax, r9
    rax = v14047;

    // 0x142ba11ef: add rax, r10
    rax = v14055;

    // 0x142ba11fc: add rcx, rax
    rcx = t381;

    // 0x142ba11ff: add rcx, qword ptr [rbp - 0x40]
    rcx = t382;

    // 0x142ba120a: pop rbp
    rbp = v7527;

    // 0x140485d7f: mov rsp, r12
    rsp = v12746;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12709;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12722;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12356;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12933;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13135;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13298;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13369;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13440;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13744;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v14121;

    // 0x14014ff7b: mov rax, rcx
    rax = v14115;

    // 0x14014ff88: mov r10, rsi
    r10 = v14249;

    // 0x14014ff8b: imul r10, r8
    r10 = t383;

    // 0x14014ff8f: mov rbx, r10
    rbx = v14257;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t384;

    // 0x14014ff96: mov rcx, r10
    rcx = v14257;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t385;

    // 0x14014ff9d: shr rbx, cl
    rbx = t386;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v14171;

    // 0x14014ffa3: xor rbx, r10
    rbx = t387;

    // 0x14014ffa6: imul rbx, r8
    rbx = t388;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t389;

    // 0x14014ffad: shl rax, 0x30
    rax = t390;

    // 0x14014ffb1: or rax, r9
    rax = t391;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t392;

    // 0x14014ffc9: neg rcx
    rcx = t393;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t394;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t395;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t396;

    // 0x14014fff8: imul rdx, rbx
    rdx = t397;

    // 0x140150003: sub r9, rdx
    r9 = t398;

    // 0x140150006: mov rdx, rax
    rdx = v14313;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t399;
    *(uint8_t*)0x7fff001fee4e = t400;
    *(uint8_t*)0x7fff001fee4d = t401;
    *(uint8_t*)0x7fff001fee4c = t402;
    *(uint8_t*)0x7fff001fee4b = t403;
    *(uint8_t*)0x7fff001fee4a = t404;
    *(uint8_t*)0x7fff001fee49 = t405;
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
    *(uint8_t*)0x7fff001fee77 = t406;
    *(uint8_t*)0x7fff001fee76 = t407;
    *(uint8_t*)0x7fff001fee75 = t408;
    *(uint8_t*)0x7fff001fee74 = t409;
    *(uint8_t*)0x7fff001fee73 = t410;
    *(uint8_t*)0x7fff001fee72 = t411;
    *(uint8_t*)0x7fff001fee71 = t412;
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
    *(uint8_t*)0x7fff001fee97 = t413;
    *(uint8_t*)0x7fff001fee96 = t414;
    *(uint8_t*)0x7fff001fee95 = t415;
    *(uint8_t*)0x7fff001fee94 = t416;
    *(uint8_t*)0x7fff001fee93 = t417;
    *(uint8_t*)0x7fff001fee92 = t418;
    *(uint8_t*)0x7fff001fee91 = t419;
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
    *(uint8_t*)0x7fff001feecf = t420;
    *(uint8_t*)0x7fff001feece = t421;
    *(uint8_t*)0x7fff001feecd = t422;
    *(uint8_t*)0x7fff001feecc = t423;
    *(uint8_t*)0x7fff001feecb = t424;
    *(uint8_t*)0x7fff001feeca = t425;
    *(uint8_t*)0x7fff001feec9 = t426;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t427;
    *(uint8_t*)0x7fff001fee26 = t428;
    *(uint8_t*)0x7fff001fee25 = t429;
    *(uint8_t*)0x7fff001fee24 = t430;
    *(uint8_t*)0x7fff001fee23 = t431;
    *(uint8_t*)0x7fff001fee22 = t432;
    *(uint8_t*)0x7fff001fee21 = t433;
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
    *(uint8_t*)0x7fff001fef2f = t434;
    *(uint8_t*)0x7fff001fef2e = t435;
    *(uint8_t*)0x7fff001fef2d = t436;
    *(uint8_t*)0x7fff001fef2c = t437;
    *(uint8_t*)0x7fff001fef2b = t438;
    *(uint8_t*)0x7fff001fef2a = t439;
    *(uint8_t*)0x7fff001fef29 = t440;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t441;
    *(uint8_t*)0x7fff001fef3e = t442;
    *(uint8_t*)0x7fff001fef3d = t443;
    *(uint8_t*)0x7fff001fef3c = t444;
    *(uint8_t*)0x7fff001fef3b = t445;
    *(uint8_t*)0x7fff001fef3a = t446;
    *(uint8_t*)0x7fff001fef39 = t447;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t448;
    *(uint8_t*)0x7fff001fef46 = t449;
    *(uint8_t*)0x7fff001fef45 = t450;
    *(uint8_t*)0x7fff001fef44 = t451;
    *(uint8_t*)0x7fff001fef43 = t452;
    *(uint8_t*)0x7fff001fef42 = t453;
    *(uint8_t*)0x7fff001fef41 = t454;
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
    *(uint8_t*)0x7fff001fef67 = t455;
    *(uint8_t*)0x7fff001fef66 = t456;
    *(uint8_t*)0x7fff001fef65 = t457;
    *(uint8_t*)0x7fff001fef64 = t458;
    *(uint8_t*)0x7fff001fef63 = t459;
    *(uint8_t*)0x7fff001fef62 = t460;
    *(uint8_t*)0x7fff001fef61 = t461;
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
    *(uint8_t*)0x7fff001fef97 = t462;
    *(uint8_t*)0x7fff001fef96 = t463;
    *(uint8_t*)0x7fff001fef95 = t464;
    *(uint8_t*)0x7fff001fef94 = t465;
    *(uint8_t*)0x7fff001fef93 = t466;
    *(uint8_t*)0x7fff001fef92 = t467;
    *(uint8_t*)0x7fff001fef91 = t468;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t469;
    *(uint8_t*)0x7fff001fef9e = t470;
    *(uint8_t*)0x7fff001fef9d = t471;
    *(uint8_t*)0x7fff001fef9c = t472;
    *(uint8_t*)0x7fff001fef9b = t473;
    *(uint8_t*)0x7fff001fef9a = t474;
    *(uint8_t*)0x7fff001fef99 = t475;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t476;
    *(uint8_t*)0x7fff001fefb6 = t477;
    *(uint8_t*)0x7fff001fefb5 = t478;
    *(uint8_t*)0x7fff001fefb4 = t479;
    *(uint8_t*)0x7fff001fefb3 = t480;
    *(uint8_t*)0x7fff001fefb2 = t481;
    *(uint8_t*)0x7fff001fefb1 = t482;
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

    // 0x14048baa9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426bb662: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426bb673: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14096dd81: push rbp
    *(uint8_t*)0x7fff001fee37 = t455;
    *(uint8_t*)0x7fff001fee36 = t456;
    *(uint8_t*)0x7fff001fee35 = t457;
    *(uint8_t*)0x7fff001fee34 = t458;
    *(uint8_t*)0x7fff001fee33 = t459;
    *(uint8_t*)0x7fff001fee32 = t460;
    *(uint8_t*)0x7fff001fee31 = t461;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14096dd93: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v2794;

    // 0x14096dd9f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t483;
    *(uint8_t*)0x7fff001fedd6 = t484;
    *(uint8_t*)0x7fff001fedd5 = t485;
    *(uint8_t*)0x7fff001fedd4 = t486;
    *(uint8_t*)0x7fff001fedd3 = t487;
    *(uint8_t*)0x7fff001fedd2 = t488;
    *(uint8_t*)0x7fff001fedd1 = t489;
    *(uint64_t*)0x7fff001fedd0 = v2807;

    // 0x14096ddea: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2846;

    // 0x14096ddff: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x9f56d17e8a31655c;

    // 0x14096de40: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x14096de4b: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t490;
    *(uint8_t*)0x7fff001fed3e = t491;
    *(uint8_t*)0x7fff001fed3d = t492;
    *(uint8_t*)0x7fff001fed3c = t493;
    *(uint8_t*)0x7fff001fed3b = t494;
    *(uint8_t*)0x7fff001fed3a = t495;
    *(uint8_t*)0x7fff001fed39 = t496;
    *(uint64_t*)0x7fff001fed38 = v2986;

    // 0x14096de59: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t497;
    *(uint8_t*)0x7fff001fece6 = t498;
    *(uint8_t*)0x7fff001fece5 = t499;
    *(uint8_t*)0x7fff001fece4 = t500;
    *(uint8_t*)0x7fff001fece3 = t501;
    *(uint8_t*)0x7fff001fece2 = t502;
    *(uint8_t*)0x7fff001fece1 = t503;
    *(uint64_t*)0x7fff001fece0 = v2999;

    // 0x14096de64: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t504;
    *(uint8_t*)0x7fff001fedfe = t505;
    *(uint8_t*)0x7fff001fedfd = t506;
    *(uint8_t*)0x7fff001fedfc = t507;
    *(uint8_t*)0x7fff001fedfb = t508;
    *(uint8_t*)0x7fff001fedfa = t509;
    *(uint8_t*)0x7fff001fedf9 = t510;
    *(uint64_t*)0x7fff001fedf8 = v3017;

    // 0x14096de6f: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t511;
    *(uint8_t*)0x7fff001fed2e = t512;
    *(uint8_t*)0x7fff001fed2d = t513;
    *(uint8_t*)0x7fff001fed2c = t514;
    *(uint8_t*)0x7fff001fed2b = t515;
    *(uint8_t*)0x7fff001fed2a = t516;
    *(uint8_t*)0x7fff001fed29 = t517;
    *(uint64_t*)0x7fff001fed28 = v3030;

    // 0x14096de7d: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3043;

    // 0x14096de88: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t518;
    *(uint8_t*)0x7fff001fed26 = t519;
    *(uint8_t*)0x7fff001fed25 = t520;
    *(uint8_t*)0x7fff001fed24 = t521;
    *(uint8_t*)0x7fff001fed23 = t522;
    *(uint8_t*)0x7fff001fed22 = t523;
    *(uint8_t*)0x7fff001fed21 = t524;
    *(uint64_t*)0x7fff001fed20 = v3056;

    // 0x14096de96: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t525;
    *(uint8_t*)0x7fff001fedc6 = t526;
    *(uint8_t*)0x7fff001fedc5 = t527;
    *(uint8_t*)0x7fff001fedc4 = t528;
    *(uint8_t*)0x7fff001fedc3 = t529;
    *(uint8_t*)0x7fff001fedc2 = t530;
    *(uint8_t*)0x7fff001fedc1 = t531;
    *(uint64_t*)0x7fff001fedc0 = v3069;

    // 0x14096dea1: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t532;
    *(uint8_t*)0x7fff001fed06 = t533;
    *(uint8_t*)0x7fff001fed05 = t534;
    *(uint8_t*)0x7fff001fed04 = t535;
    *(uint8_t*)0x7fff001fed03 = t536;
    *(uint8_t*)0x7fff001fed02 = t537;
    *(uint8_t*)0x7fff001fed01 = t538;
    *(uint64_t*)0x7fff001fed00 = v3082;

    // 0x14096deaf: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t539;
    *(uint8_t*)0x7fff001fed46 = t540;
    *(uint8_t*)0x7fff001fed45 = t541;
    *(uint8_t*)0x7fff001fed44 = t542;
    *(uint8_t*)0x7fff001fed43 = t543;
    *(uint8_t*)0x7fff001fed42 = t544;
    *(uint8_t*)0x7fff001fed41 = t545;
    *(uint64_t*)0x7fff001fed40 = v3095;

    // 0x14096debd: mov qword ptr [rbp - 0x140], r8
    *(uint64_t*)0x7fff001fecf0 = v3108;

    // 0x14096decb: mov qword ptr [rbp - 0x138], r8
    *(uint64_t*)0x7fff001fecf8 = v3121;

    // 0x14096ded9: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t546;
    *(uint8_t*)0x7fff001fecee = t547;
    *(uint8_t*)0x7fff001feced = t548;
    *(uint8_t*)0x7fff001fecec = t549;
    *(uint8_t*)0x7fff001feceb = t550;
    *(uint8_t*)0x7fff001fecea = t551;
    *(uint8_t*)0x7fff001fece9 = t552;
    *(uint64_t*)0x7fff001fece8 = v3134;

    // 0x14096df01: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v3153;

    // 0x14096df26: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2910;

    // 0x14096df2a: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v3197;

    // 0x14096df5b: mov qword ptr [rbp - 0x120], r9
    *(uint64_t*)0x7fff001fed10 = v3266;

    // 0x14096df6b: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v3289;

    // 0x14096df87: mov qword ptr [rbp - 0x118], r10
    *(uint64_t*)0x7fff001fed18 = v3149;

    // 0x14096df98: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x50;

    // 0x14096dfae: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14096dfc6: movdqu xmmword ptr [r8 + rcx], xmm0
    *(uint128_t*)0x7fff001fecd0 = 0xffffffffffffffff7bb6b62cf929c4e0;

    // 0x14096e01e: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2835;

    // 0x14096e03b: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v2898;

    // 0x14096e086: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3665;

    // 0x14096e0a7: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v2824;

    // 0x14096e0ae: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3744;

    // 0x14096e153: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14096e159: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x14096e16c: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3866;

    // 0x14096e1a1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14096e1a7: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v4040;

    // 0x14096e1ee: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14096e1ff: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4139;

    // 0x14096e20c: mov dword ptr [rbp - 0x74], eax
    *(uint32_t*)0x7fff001fedbc = 0x1;

    // 0x14096e26a: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v4269;

    // 0x14096e28d: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v4330;

    // 0x14096e2d1: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v4415;

    // 0x14096e348: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v4538;

    // 0x14096e404: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v4757;

    // 0x14096e436: mov qword ptr [rbp - 0xd0], rbx
    *(uint64_t*)0x7fff001fed60 = v4793;

    // 0x14096e48d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3d08e57f864582e8;

    // 0x14096e4bf: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4960;

    // 0x14096e4cd: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v4989;

    // 0x14096e4d8: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v5007;

    // 0x14096e4fa: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v5046;

    // 0x14096e533: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5118;

    // 0x14096e53f: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v5140;

    // 0x14096e5bc: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5284;

    // 0x14096e5d1: cmp rax, rcx
    *(bytes<0>*)<sym> = t553;

    // 0x14096e5d4: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t554;
    *(uint8_t*)0x7fff001fee2e = t554;

    // 0x14096e611: cmp rsi, rax
    *(bytes<0>*)<sym> = t555;

    // 0x14096e614: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t556;
    *(uint8_t*)0x7fff001fee2f = t556;

    // 0x14096e651: cmp rsi, rax
    *(bytes<0>*)<sym> = t557;

    // 0x14096e666: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v5466;

    // 0x14096e671: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = t558;
    *(uint8_t*)0x7fff001fee2d = t558;

    // 0x14096e6af: mov qword ptr [rcx + r15], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x40;
    *(uint8_t*)0x7fff001fecc2 = 0x14;
    *(uint8_t*)0x7fff001fecc1 = 0xff;
    *(uint64_t*)0x7fff001fecc0 = v5529;

    // 0x14096e70a: movzx ecx, cl
    *(bytes<0>*)<sym> = t559;
    *(bytes<0>*)<sym> = t560;

    // 0x14096e717: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5680;

    // 0x14096e71e: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5704;

    // 0x14096e74e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5763;

    // 0x14096e77f: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v5841;

    // 0x14096e791: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5861;

    // 0x14096e798: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t561;
    *(uint8_t*)0x7fff001fedd6 = t562;
    *(uint8_t*)0x7fff001fedd5 = t563;
    *(uint8_t*)0x7fff001fedd4 = t564;
    *(uint8_t*)0x7fff001fedd3 = t565;
    *(uint8_t*)0x7fff001fedd2 = t566;
    *(uint8_t*)0x7fff001fedd1 = t567;
    *(uint64_t*)0x7fff001fedd0 = v5885;

    // 0x14096e7ec: or edx, edi
    *(bytes<0>*)<sym> = t568;

    // 0x14096e7ee: lea ecx, [rbx + rdi]
    *(bytes<0>*)<sym> = t568;

    // 0x14096e7fd: and r11d, eax
    *(bytes<0>*)<sym> = t569;

    // 0x14096e816: lea r14d, [r8 + r9]
    *(bytes<0>*)<sym> = t570;

    // 0x14096e81a: or r8d, r9d
    *(bytes<0>*)<sym> = t570;

    // 0x14096e81f: cmp ebx, r11d
    *(bytes<0>*)<sym> = t571;

    // 0x14096e827: cmp ecx, r11d
    *(bytes<0>*)<sym> = t571;

    // 0x14096e82d: add r14d, edx
    *(bytes<0>*)<sym> = t572;

    // 0x14096e833: and r13d, eax
    *(bytes<0>*)<sym> = t573;

    // 0x14096e836: sub r14d, r8d
    *(bytes<0>*)<sym> = t574;

    // 0x14096e839: sub r14d, ebx
    *(bytes<0>*)<sym> = t575;

    // 0x14096e83c: and eax, r14d
    *(bytes<0>*)<sym> = t576;

    // 0x14096e854: cmp r10d, r13d
    *(bytes<0>*)<sym> = t577;

    // 0x14096e85b: add r9d, edx
    *(bytes<0>*)<sym> = t578;

    // 0x14096e85e: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = t579;

    // 0x14096e86f: cmp eax, r13d
    *(bytes<0>*)<sym> = t580;

    // 0x14096e87d: mov qword ptr [r10], r9
    *(uint64_t*)0x7fff001fee40 = v6247;

    // 0x14096e884: mov qword ptr [r10 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t581;
    *(uint8_t*)0x7fff001fee4e = t582;
    *(uint8_t*)0x7fff001fee4d = t583;
    *(uint8_t*)0x7fff001fee4c = t584;
    *(uint8_t*)0x7fff001fee4b = t585;
    *(uint8_t*)0x7fff001fee4a = t586;
    *(uint8_t*)0x7fff001fee49 = t587;
    *(uint64_t*)0x7fff001fee48 = v6260;

    // 0x14096e888: mov qword ptr [r10 + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t588;
    *(uint8_t*)0x7fff001fee76 = t589;
    *(uint8_t*)0x7fff001fee75 = t590;
    *(uint8_t*)0x7fff001fee74 = t591;
    *(uint8_t*)0x7fff001fee73 = t592;
    *(uint8_t*)0x7fff001fee72 = t593;
    *(uint8_t*)0x7fff001fee71 = t594;
    *(uint64_t*)0x7fff001fee70 = v5982;

    // 0x14096e890: add r8d, ebx
    *(bytes<0>*)<sym> = t595;

    // 0x14096e893: neg r8d
    *(bytes<0>*)<sym> = t596;

    // 0x14096e896: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = t597;

    // 0x14096e8c0: movzx edx, sil
    *(bytes<0>*)<sym> = t598;
    *(bytes<0>*)<sym> = t599;

    // 0x14096e8f2: mov qword ptr [r10 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t600;
    *(uint8_t*)0x7fff001fef2e = t601;
    *(uint8_t*)0x7fff001fef2d = t602;
    *(uint8_t*)0x7fff001fef2c = t603;
    *(uint8_t*)0x7fff001fef2b = t604;
    *(uint8_t*)0x7fff001fef2a = t605;
    *(uint8_t*)0x7fff001fef29 = t606;
    *(uint64_t*)0x7fff001fef28 = v6427;

    // 0x14096e9cb: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v6673;

    // 0x14096ead0: movzx r8d, sil
    *(bytes<0>*)<sym> = t607;
    *(bytes<0>*)<sym> = t608;

    // 0x14096eaef: mov qword ptr [r12 + 0x100], rsi
    *(uint64_t*)0x7fff001fef40 = v7035;

    // 0x14096eb03: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t609;
    *(uint8_t*)0x7fff001fef96 = t610;
    *(uint8_t*)0x7fff001fef95 = t611;
    *(uint8_t*)0x7fff001fef94 = t612;
    *(uint8_t*)0x7fff001fef93 = t613;
    *(uint8_t*)0x7fff001fef92 = t614;
    *(uint8_t*)0x7fff001fef91 = t615;
    *(uint64_t*)0x7fff001fef90 = v6760;

    // 0x14096eb19: mov qword ptr [r12 + 0x168], r9
    *(uint64_t*)0x7fff001fefa8 = v7093;

    // 0x14096eb21: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v7085;

    // 0x14096eb67: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t616;
    *(uint8_t*)0x7fff001fefb6 = t617;
    *(uint8_t*)0x7fff001fefb5 = t618;
    *(uint8_t*)0x7fff001fefb4 = t619;
    *(uint8_t*)0x7fff001fefb3 = t620;
    *(uint8_t*)0x7fff001fefb2 = t621;
    *(uint8_t*)0x7fff001fefb1 = t622;
    *(uint64_t*)0x7fff001fefb0 = v7199;

    // 0x14096ebea: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7324;

    // 0x142b9fd26: push rbp
    *(uint8_t*)0x7fff001fee37 = t623;
    *(uint8_t*)0x7fff001fee36 = t624;
    *(uint8_t*)0x7fff001fee35 = t625;
    *(uint8_t*)0x7fff001fee34 = t626;
    *(uint8_t*)0x7fff001fee33 = t627;
    *(uint8_t*)0x7fff001fee32 = t628;
    *(uint8_t*)0x7fff001fee31 = t629;
    *(uint64_t*)0x7fff001fee30 = v7527;

    // 0x142b9fd35: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xaf;
    *(uint8_t*)0x7fff001fed56 = 0x17;
    *(uint8_t*)0x7fff001fed55 = 0x5d;
    *(uint8_t*)0x7fff001fed54 = 0x1d;
    *(uint8_t*)0x7fff001fed53 = 0xb3;
    *(uint8_t*)0x7fff001fed52 = 0xc8;
    *(uint8_t*)0x7fff001fed51 = 0xdc;
    *(uint64_t*)0x7fff001fed50 = v7554;

    // 0x142b9fd41: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t630;
    *(uint8_t*)0x7fff001fed5e = t631;
    *(uint8_t*)0x7fff001fed5d = t632;
    *(uint8_t*)0x7fff001fed5c = t633;
    *(uint8_t*)0x7fff001fed5b = t634;
    *(uint8_t*)0x7fff001fed5a = t635;
    *(uint8_t*)0x7fff001fed59 = t636;
    *(uint64_t*)0x7fff001fed58 = v7567;

    // 0x142b9fd4d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t637;
    *(uint8_t*)0x7fff001fee1e = t638;
    *(uint8_t*)0x7fff001fee1d = t639;
    *(uint8_t*)0x7fff001fee1c = t640;
    *(uint8_t*)0x7fff001fee1b = t641;
    *(uint8_t*)0x7fff001fee1a = t642;
    *(uint8_t*)0x7fff001fee19 = t643;
    *(uint64_t*)0x7fff001fee18 = v7580;

    // 0x142b9fd77: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x64f53836201adc9a;

    // 0x142b9fdaa: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t644;
    *(uint8_t*)0x7fff001fedb6 = t645;
    *(uint8_t*)0x7fff001fedb5 = t646;
    *(uint8_t*)0x7fff001fedb4 = t647;
    *(uint8_t*)0x7fff001fedb3 = t648;
    *(uint8_t*)0x7fff001fedb2 = t649;
    *(uint8_t*)0x7fff001fedb1 = t650;
    *(uint64_t*)0x7fff001fedb0 = v7659;

    // 0x142b9fdc0: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t651;
    *(uint8_t*)0x7fff001fed6e = t652;
    *(uint8_t*)0x7fff001fed6d = t653;
    *(uint8_t*)0x7fff001fed6c = t654;
    *(uint8_t*)0x7fff001fed6b = t655;
    *(uint8_t*)0x7fff001fed6a = t656;
    *(uint8_t*)0x7fff001fed69 = t657;
    *(uint64_t*)0x7fff001fed68 = v7692;

    // 0x142b9fdcf: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v7705;

    // 0x142b9fdde: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t658;
    *(uint8_t*)0x7fff001fecee = t659;
    *(uint8_t*)0x7fff001feced = t660;
    *(uint8_t*)0x7fff001fecec = t661;
    *(uint8_t*)0x7fff001feceb = t662;
    *(uint8_t*)0x7fff001fecea = t663;
    *(uint8_t*)0x7fff001fece9 = t664;
    *(uint64_t*)0x7fff001fece8 = v7718;

    // 0x142b9fded: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7731;

    // 0x142b9fdf9: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t665;
    *(uint8_t*)0x7fff001fedbe = t666;
    *(uint8_t*)0x7fff001fedbd = t667;
    *(uint8_t*)0x7fff001fedbc = t668;
    *(uint8_t*)0x7fff001fedbb = t669;
    *(uint8_t*)0x7fff001fedba = t670;
    *(uint8_t*)0x7fff001fedb9 = t671;
    *(uint64_t*)0x7fff001fedb8 = v7744;

    // 0x142b9fe05: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v7757;

    // 0x142b9fe14: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t672;
    *(uint8_t*)0x7fff001fee0e = t673;
    *(uint8_t*)0x7fff001fee0d = t674;
    *(uint8_t*)0x7fff001fee0c = t675;
    *(uint8_t*)0x7fff001fee0b = t676;
    *(uint8_t*)0x7fff001fee0a = t677;
    *(uint8_t*)0x7fff001fee09 = t678;
    *(uint64_t*)0x7fff001fee08 = v7770;

    // 0x142b9fe20: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t679;
    *(uint8_t*)0x7fff001fecf6 = t680;
    *(uint8_t*)0x7fff001fecf5 = t681;
    *(uint8_t*)0x7fff001fecf4 = t682;
    *(uint8_t*)0x7fff001fecf3 = t683;
    *(uint8_t*)0x7fff001fecf2 = t684;
    *(uint8_t*)0x7fff001fecf1 = t685;
    *(uint64_t*)0x7fff001fecf0 = v7783;

    // 0x142b9fe2f: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t686;
    *(uint8_t*)0x7fff001fedfe = t687;
    *(uint8_t*)0x7fff001fedfd = t688;
    *(uint8_t*)0x7fff001fedfc = t689;
    *(uint8_t*)0x7fff001fedfb = t690;
    *(uint8_t*)0x7fff001fedfa = t691;
    *(uint8_t*)0x7fff001fedf9 = t692;
    *(uint64_t*)0x7fff001fedf8 = v7796;

    // 0x142b9fe3b: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v7809;

    // 0x142b9fe4a: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v7822;

    // 0x142b9fe59: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t693;
    *(uint8_t*)0x7fff001fed8e = t694;
    *(uint8_t*)0x7fff001fed8d = t695;
    *(uint8_t*)0x7fff001fed8c = t696;
    *(uint8_t*)0x7fff001fed8b = t697;
    *(uint8_t*)0x7fff001fed8a = t698;
    *(uint8_t*)0x7fff001fed89 = t699;
    *(uint64_t*)0x7fff001fed88 = v7835;

    // 0x142b9fe6a: mov qword ptr [r8 + rdi], r9
    *(uint64_t*)0x7fff001fed48 = v7757;

    // 0x142b9fea2: mov qword ptr [r8 + rdi], r15
    *(uint8_t*)0x7fff001fed4f = t644;
    *(uint8_t*)0x7fff001fed4e = t645;
    *(uint8_t*)0x7fff001fed4d = t646;
    *(uint8_t*)0x7fff001fed4c = t647;
    *(uint8_t*)0x7fff001fed4b = t648;
    *(uint8_t*)0x7fff001fed4a = t649;
    *(uint8_t*)0x7fff001fed49 = t650;
    *(uint64_t*)0x7fff001fed48 = v7659;

    // 0x142b9feda: mov qword ptr [r8 + rdi], r13
    *(uint8_t*)0x7fff001fed4f = t665;
    *(uint8_t*)0x7fff001fed4e = t666;
    *(uint8_t*)0x7fff001fed4d = t667;
    *(uint8_t*)0x7fff001fed4c = t668;
    *(uint8_t*)0x7fff001fed4b = t669;
    *(uint8_t*)0x7fff001fed4a = t670;
    *(uint8_t*)0x7fff001fed49 = t671;
    *(uint64_t*)0x7fff001fed48 = v7744;

    // 0x142b9ff12: mov qword ptr [r8 + rdi], rcx
    *(uint64_t*)0x7fff001fed48 = v7593;

    // 0x142b9ff4a: mov qword ptr [rdi + rcx], r14
    *(uint8_t*)0x7fff001fed4f = t651;
    *(uint8_t*)0x7fff001fed4e = t652;
    *(uint8_t*)0x7fff001fed4d = t653;
    *(uint8_t*)0x7fff001fed4c = t654;
    *(uint8_t*)0x7fff001fed4b = t655;
    *(uint8_t*)0x7fff001fed4a = t656;
    *(uint8_t*)0x7fff001fed49 = t657;
    *(uint64_t*)0x7fff001fed48 = v7692;

    // 0x142b9ff82: mov qword ptr [rdi + rcx], rdx
    *(uint8_t*)0x7fff001fed4f = t686;
    *(uint8_t*)0x7fff001fed4e = t687;
    *(uint8_t*)0x7fff001fed4d = t688;
    *(uint8_t*)0x7fff001fed4c = t689;
    *(uint8_t*)0x7fff001fed4b = t690;
    *(uint8_t*)0x7fff001fed4a = t691;
    *(uint8_t*)0x7fff001fed49 = t692;
    *(uint64_t*)0x7fff001fed48 = v7796;

    // 0x142b9ffbe: mov qword ptr [rdi + rcx], rdx
    *(uint8_t*)0x7fff001fed4f = t700;
    *(uint8_t*)0x7fff001fed4e = t701;
    *(uint8_t*)0x7fff001fed4d = t702;
    *(uint8_t*)0x7fff001fed4c = t703;
    *(uint8_t*)0x7fff001fed4b = t704;
    *(uint8_t*)0x7fff001fed4a = t705;
    *(uint8_t*)0x7fff001fed49 = t706;
    *(uint64_t*)0x7fff001fed48 = v8222;

    // 0x142b9ffe9: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v7627;

    // 0x142b9fffd: mov qword ptr [rdx + rcx], r10
    *(uint8_t*)0x7fff001fed4f = t679;
    *(uint8_t*)0x7fff001fed4e = t680;
    *(uint8_t*)0x7fff001fed4d = t681;
    *(uint8_t*)0x7fff001fed4c = t682;
    *(uint8_t*)0x7fff001fed4b = t683;
    *(uint8_t*)0x7fff001fed4a = t684;
    *(uint8_t*)0x7fff001fed49 = t685;
    *(uint64_t*)0x7fff001fed48 = v7783;

    // 0x142ba0035: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x8b;
    *(uint8_t*)0x7fff001fecfe = 0xa7;
    *(uint8_t*)0x7fff001fecfd = 0x74;
    *(uint8_t*)0x7fff001fecfc = 0x4a;
    *(uint8_t*)0x7fff001fecfb = 0x61;
    *(uint8_t*)0x7fff001fecfa = 0xd0;
    *(uint8_t*)0x7fff001fecf9 = 0x6d;
    *(uint64_t*)0x7fff001fecf8 = v8338;

    // 0x142ba003f: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x46;
    *(uint8_t*)0x7fff001fed06 = 0xb6;
    *(uint8_t*)0x7fff001fed05 = 0xd8;
    *(uint8_t*)0x7fff001fed04 = 0x7c;
    *(uint8_t*)0x7fff001fed03 = 0x3d;
    *(uint8_t*)0x7fff001fed02 = 0x8b;
    *(uint8_t*)0x7fff001fed01 = 0x5e;
    *(uint64_t*)0x7fff001fed00 = v8357;

    // 0x142ba0049: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v7625;

    // 0x142ba005e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x74;
    *(uint8_t*)0x7fff001fed66 = 0x59;
    *(uint8_t*)0x7fff001fed65 = 0xb;
    *(uint8_t*)0x7fff001fed64 = 0xb4;
    *(uint8_t*)0x7fff001fed63 = 0x9e;
    *(uint8_t*)0x7fff001fed62 = 0x4f;
    *(uint8_t*)0x7fff001fed61 = 0x82;
    *(uint64_t*)0x7fff001fed60 = v8401;

    // 0x142ba0065: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001fed48 = v8319;

    // 0x142ba00a8: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xe46ec90fa88e8504;

    // 0x142ba00f4: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v7033;

    // 0x142ba0174: cmp r11, r9
    *(bytes<0>*)<sym> = v8554;

    // 0x142ba017b: cmp rbx, r9
    *(bytes<0>*)<sym> = v8698;

    // 0x142ba0198: cmp rdi, r10
    *(bytes<0>*)<sym> = v8714;

    // 0x142ba01a1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ba01b8: mov qword ptr [rdx + rax], rdi
    *(uint8_t*)0x7fff001fed4f = 0x74;
    *(uint8_t*)0x7fff001fed4e = 0x59;
    *(uint8_t*)0x7fff001fed4d = 0xb;
    *(uint8_t*)0x7fff001fed4c = 0xb4;
    *(uint8_t*)0x7fff001fed4b = 0x9e;
    *(uint8_t*)0x7fff001fed4a = 0x4f;
    *(uint8_t*)0x7fff001fed49 = 0x82;
    *(uint64_t*)0x7fff001fed48 = v8841;

    // 0x142ba01cd: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x93;
    *(uint8_t*)0x7fff001fed0e = 0x8f;
    *(uint8_t*)0x7fff001fed0d = 0xf5;
    *(uint8_t*)0x7fff001fed0c = 0x1f;
    *(uint8_t*)0x7fff001fed0b = 0x43;
    *(uint8_t*)0x7fff001fed0a = 0xae;
    *(uint8_t*)0x7fff001fed09 = 0xeb;
    *(uint64_t*)0x7fff001fed08 = v8869;

    // 0x142ba0220: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x1bbc669a36673308;

    // 0x142ba02a9: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x74;
    *(uint8_t*)0x7fff001fed16 = 0x59;
    *(uint8_t*)0x7fff001fed15 = 0xb;
    *(uint8_t*)0x7fff001fed14 = 0xb4;
    *(uint8_t*)0x7fff001fed13 = 0x9e;
    *(uint8_t*)0x7fff001fed12 = 0x4f;
    *(uint8_t*)0x7fff001fed11 = 0x82;
    *(uint64_t*)0x7fff001fed10 = v9091;

    // 0x142ba02b4: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x74;
    *(uint8_t*)0x7fff001fed1e = 0x59;
    *(uint8_t*)0x7fff001fed1d = 0xb;
    *(uint8_t*)0x7fff001fed1c = 0xb4;
    *(uint8_t*)0x7fff001fed1b = 0x9e;
    *(uint8_t*)0x7fff001fed1a = 0x4f;
    *(uint8_t*)0x7fff001fed19 = 0x82;
    *(uint64_t*)0x7fff001fed18 = v9104;

    // 0x142ba02be: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v9117;

    // 0x142ba02c9: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v9140;

    // 0x142ba0363: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v9315;

    // 0x142ba03a2: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0xb6;
    *(uint8_t*)0x7fff001fede6 = 0x77;
    *(uint8_t*)0x7fff001fede5 = 0x4d;
    *(uint8_t*)0x7fff001fede4 = 0x1d;
    *(uint8_t*)0x7fff001fede3 = 0x37;
    *(uint8_t*)0x7fff001fede2 = 0x33;
    *(uint8_t*)0x7fff001fede1 = 0x71;
    *(uint64_t*)0x7fff001fede0 = v7595;

    // 0x142ba0423: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v9533;

    // 0x142ba04e2: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8497;

    // 0x142ba04ea: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9776;

    // 0x142ba04f2: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v9791;

    // 0x142ba0539: cmp r12, rax
    *(bytes<0>*)<sym> = t707;

    // 0x142ba056b: and esi, ebx
    *(bytes<0>*)<sym> = t708;

    // 0x142ba056d: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t709;
    *(uint8_t*)0x7fff001fedae = t710;
    *(uint8_t*)0x7fff001fedad = t711;
    *(uint8_t*)0x7fff001fedac = t712;
    *(uint8_t*)0x7fff001fedab = t713;
    *(uint8_t*)0x7fff001fedaa = t714;
    *(uint8_t*)0x7fff001feda9 = t715;
    *(uint64_t*)0x7fff001feda8 = v9944;

    // 0x142ba0641: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10191;

    // 0x142ba068c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10281;

    // 0x142ba069d: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x9e;
    *(uint8_t*)0x7fff001fed2e = 0xba;
    *(uint8_t*)0x7fff001fed2d = 0xcc;
    *(uint8_t*)0x7fff001fed2c = 0x25;
    *(uint8_t*)0x7fff001fed2b = 0x73;
    *(uint8_t*)0x7fff001fed2a = 0x41;
    *(uint8_t*)0x7fff001fed29 = 0x34;
    *(uint64_t*)0x7fff001fed28 = v10310;

    // 0x142ba0783: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10576;

    // 0x142ba07d0: cmp r12, rcx
    *(bytes<0>*)<sym> = t716;

    // 0x142ba07dd: movzx ecx, bl
    *(bytes<0>*)<sym> = t717;
    *(bytes<0>*)<sym> = t718;

    // 0x142ba07e0: and r9d, ecx
    *(bytes<0>*)<sym> = t719;

    // 0x142ba07e6: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t720;
    *(uint8_t*)0x7fff001fee26 = t721;
    *(uint8_t*)0x7fff001fee25 = t722;
    *(uint8_t*)0x7fff001fee24 = t723;
    *(uint8_t*)0x7fff001fee23 = t724;
    *(uint8_t*)0x7fff001fee22 = t725;
    *(uint8_t*)0x7fff001fee21 = t726;
    *(uint64_t*)0x7fff001fee20 = v10686;

    // 0x142ba0816: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t727;
    *(uint8_t*)0x7fff001fed36 = t728;
    *(uint8_t*)0x7fff001fed35 = t729;
    *(uint8_t*)0x7fff001fed34 = t730;
    *(uint8_t*)0x7fff001fed33 = t731;
    *(uint8_t*)0x7fff001fed32 = t732;
    *(uint8_t*)0x7fff001fed31 = t733;
    *(uint64_t*)0x7fff001fed30 = v10755;

    // 0x142ba0823: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t734;
    *(uint8_t*)0x7fff001fedde = t735;
    *(uint8_t*)0x7fff001feddd = t736;
    *(uint8_t*)0x7fff001feddc = t737;
    *(uint8_t*)0x7fff001feddb = t738;
    *(uint8_t*)0x7fff001fedda = t739;
    *(uint8_t*)0x7fff001fedd9 = t740;
    *(uint64_t*)0x7fff001fedd8 = v10368;

    // 0x142ba08b4: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10949;

    // 0x142ba08cc: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x747ba3dfd12df193;

    // 0x142ba08cf: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142ba090c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xfa280e5a46c2de01;

    // 0x142ba0913: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142ba0950: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x47b4378c0944dc47;

    // 0x142ba095f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11133;

    // 0x142ba096f: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11150;

    // 0x142ba09af: mov qword ptr [rcx + rdx], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v11211;

    // 0x142ba09bd: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x18;
    *(uint8_t*)0x7fff001fedce = 0x71;
    *(uint8_t*)0x7fff001fedcd = 0xe6;
    *(uint8_t*)0x7fff001fedcc = 0xcc;
    *(uint8_t*)0x7fff001fedcb = 0xd5;
    *(uint8_t*)0x7fff001fedca = 0xc7;
    *(uint8_t*)0x7fff001fedc9 = 0x29;
    *(uint64_t*)0x7fff001fedc8 = v11235;

    // 0x142ba0a0a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11339;

    // 0x142ba0a11: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t741;
    *(uint8_t*)0x7fff001fedf6 = t742;
    *(uint8_t*)0x7fff001fedf5 = t743;
    *(uint8_t*)0x7fff001fedf4 = t744;
    *(uint8_t*)0x7fff001fedf3 = t745;
    *(uint8_t*)0x7fff001fedf2 = t746;
    *(uint8_t*)0x7fff001fedf1 = t747;
    *(uint64_t*)0x7fff001fedf0 = v11363;

    // 0x142ba0a19: lea ecx, [rbx + 4]
    *(bytes<0>*)<sym> = t748;

    // 0x142ba0a1c: and ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t749;

    // 0x142ba0a2b: cmp ecx, 4
    *(bytes<0>*)<sym> = t750;

    // 0x142ba0a31: add eax, edx
    *(bytes<0>*)<sym> = t751;

    // 0x142ba0a46: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = t752;

    // 0x142ba0a4f: and edi, edx
    *(bytes<0>*)<sym> = t753;

    // 0x142ba0a51: add edi, esi
    *(bytes<0>*)<sym> = t754;

    // 0x142ba0b08: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t755;
    *(uint8_t*)0x7fff001fedbe = t756;
    *(uint8_t*)0x7fff001fedbd = t757;
    *(uint8_t*)0x7fff001fedbc = t758;
    *(uint8_t*)0x7fff001fedbb = t759;
    *(uint8_t*)0x7fff001fedba = t760;
    *(uint8_t*)0x7fff001fedb9 = t761;
    *(uint64_t*)0x7fff001fedb8 = v11691;

    // 0x142ba0b37: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t762;
    *(uint8_t*)0x7fff001fedde = t763;
    *(uint8_t*)0x7fff001feddd = t764;
    *(uint8_t*)0x7fff001feddc = t765;
    *(uint8_t*)0x7fff001feddb = t766;
    *(uint8_t*)0x7fff001fedda = t767;
    *(uint8_t*)0x7fff001fedd9 = t768;
    *(uint64_t*)0x7fff001fedd8 = v11773;

    // 0x142ba0c00: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ba0c08: cmp rdi, r11
    *(bytes<0>*)<sym> = v11984;

    // 0x142ba0c4e: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t769;
    *(uint8_t*)0x7fff001fedfe = t770;
    *(uint8_t*)0x7fff001fedfd = t771;
    *(uint8_t*)0x7fff001fedfc = t772;
    *(uint8_t*)0x7fff001fedfb = t773;
    *(uint8_t*)0x7fff001fedfa = t774;
    *(uint8_t*)0x7fff001fedf9 = t775;
    *(uint64_t*)0x7fff001fedf8 = v12168;

    // 0x142ba0c70: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t776;
    *(uint8_t*)0x7fff001fed3e = t777;
    *(uint8_t*)0x7fff001fed3d = t778;
    *(uint8_t*)0x7fff001fed3c = t779;
    *(uint8_t*)0x7fff001fed3b = t780;
    *(uint8_t*)0x7fff001fed3a = t781;
    *(uint8_t*)0x7fff001fed39 = t782;
    *(uint64_t*)0x7fff001fed38 = v12222;

    // 0x142ba0ca5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xa7;
    *(uint8_t*)0x7fff001fedb6 = 0xc5;
    *(uint8_t*)0x7fff001fedb5 = 0xc9;
    *(uint8_t*)0x7fff001fedb4 = 0xfc;
    *(uint8_t*)0x7fff001fedb3 = 0xe7;
    *(uint8_t*)0x7fff001fedb2 = 0x4c;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v12270;

    // 0x142ba0ce5: or eax, ecx
    *(bytes<0>*)<sym> = t783;

    // 0x142ba0ce7: lea r10d, [r8 + rcx]
    *(bytes<0>*)<sym> = t783;

    // 0x142ba0cfe: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t784;
    *(uint8_t*)0x7fff001fee1e = t785;
    *(uint8_t*)0x7fff001fee1d = t786;
    *(uint8_t*)0x7fff001fee1c = t787;
    *(uint8_t*)0x7fff001fee1b = t788;
    *(uint8_t*)0x7fff001fee1a = t789;
    *(uint8_t*)0x7fff001fee19 = t790;
    *(uint64_t*)0x7fff001fee18 = v12401;

    // 0x142ba0d06: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t791;
    *(uint8_t*)0x7fff001fed46 = t792;
    *(uint8_t*)0x7fff001fed45 = t793;
    *(uint8_t*)0x7fff001fed44 = t794;
    *(uint8_t*)0x7fff001fed43 = t795;
    *(uint8_t*)0x7fff001fed42 = t796;
    *(uint8_t*)0x7fff001fed41 = t797;
    *(uint64_t*)0x7fff001fed40 = v12419;

    // 0x142ba0d17: and esi, edx
    *(bytes<0>*)<sym> = t798;

    // 0x142ba0d33: lea r8d, [r9 + rax]
    *(bytes<0>*)<sym> = t799;

    // 0x142ba0d37: or r9d, eax
    *(bytes<0>*)<sym> = t799;

    // 0x142ba0d3c: cmp ebx, esi
    *(bytes<0>*)<sym> = t800;

    // 0x142ba0d45: cmp r10d, esi
    *(bytes<0>*)<sym> = t800;

    // 0x142ba0d4c: add r8d, edi
    *(bytes<0>*)<sym> = t801;

    // 0x142ba0d52: and esi, edx
    *(bytes<0>*)<sym> = t802;

    // 0x142ba0d54: sub r8d, r9d
    *(bytes<0>*)<sym> = t803;

    // 0x142ba0d57: sub r8d, r11d
    *(bytes<0>*)<sym> = t804;

    // 0x142ba0d5a: and edx, r8d
    *(bytes<0>*)<sym> = t805;

    // 0x142ba0d75: or r13d, r8d
    *(bytes<0>*)<sym> = t806;

    // 0x142ba0d7a: cmp r15d, esi
    *(bytes<0>*)<sym> = t807;

    // 0x142ba0d80: add eax, edi
    *(bytes<0>*)<sym> = t808;

    // 0x142ba0d85: test eax, 0xffffff
    *(bytes<0>*)<sym> = t809;

    // 0x142ba0d8e: and r15d, edi
    *(bytes<0>*)<sym> = t810;

    // 0x142ba0d91: or r15d, ecx
    *(bytes<0>*)<sym> = t811;

    // 0x142ba0d96: cmp edx, esi
    *(bytes<0>*)<sym> = t812;

    // 0x142ba0da3: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t813;
    *(uint8_t*)0x7fff001fee46 = t814;
    *(uint8_t*)0x7fff001fee45 = t815;
    *(uint8_t*)0x7fff001fee44 = t816;
    *(uint8_t*)0x7fff001fee43 = t817;
    *(uint8_t*)0x7fff001fee42 = t818;
    *(uint8_t*)0x7fff001fee41 = t819;
    *(uint64_t*)0x7fff001fee40 = v12696;

    // 0x142ba0daa: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t820;
    *(uint8_t*)0x7fff001fee4e = t821;
    *(uint8_t*)0x7fff001fee4d = t822;
    *(uint8_t*)0x7fff001fee4c = t823;
    *(uint8_t*)0x7fff001fee4b = t824;
    *(uint8_t*)0x7fff001fee4a = t825;
    *(uint8_t*)0x7fff001fee49 = t826;
    *(uint64_t*)0x7fff001fee48 = v12709;

    // 0x142ba0db5: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t827;
    *(uint8_t*)0x7fff001fee76 = t828;
    *(uint8_t*)0x7fff001fee75 = t829;
    *(uint8_t*)0x7fff001fee74 = t830;
    *(uint8_t*)0x7fff001fee73 = t831;
    *(uint8_t*)0x7fff001fee72 = t832;
    *(uint8_t*)0x7fff001fee71 = t833;
    *(uint64_t*)0x7fff001fee70 = v12722;

    // 0x142ba0db9: mov qword ptr [rcx + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t834;
    *(uint8_t*)0x7fff001fee96 = t835;
    *(uint8_t*)0x7fff001fee95 = t836;
    *(uint8_t*)0x7fff001fee94 = t837;
    *(uint8_t*)0x7fff001fee93 = t838;
    *(uint8_t*)0x7fff001fee92 = t839;
    *(uint8_t*)0x7fff001fee91 = t840;
    *(uint64_t*)0x7fff001fee90 = v12356;

    // 0x142ba0dc3: add r9d, r11d
    *(bytes<0>*)<sym> = t841;

    // 0x142ba0dc6: neg r9d
    *(bytes<0>*)<sym> = t842;

    // 0x142ba0dcb: test r9d, 0xffffff
    *(bytes<0>*)<sym> = t843;

    // 0x142ba0dd5: and ecx, r11d
    *(bytes<0>*)<sym> = t844;

    // 0x142ba0dd8: or ecx, eax
    *(bytes<0>*)<sym> = t845;

    // 0x142ba0dda: add ecx, r13d
    *(bytes<0>*)<sym> = t846;

    // 0x142ba0ddd: add ebx, r8d
    *(bytes<0>*)<sym> = t806;

    // 0x142ba0de0: add ebx, r15d
    *(bytes<0>*)<sym> = t847;

    // 0x142ba0de3: sub ebx, ecx
    *(bytes<0>*)<sym> = t848;

    // 0x142ba0e88: or edi, r10d
    *(bytes<0>*)<sym> = t849;

    // 0x142ba0e8b: cmp rsi, rcx
    *(bytes<0>*)<sym> = t850;

    // 0x142ba0e8e: adc r15d, r10d
    *(bytes<0>*)<sym> = t851;

    // 0x142ba0e94: cmp rsi, rax
    *(bytes<0>*)<sym> = v12993;

    // 0x142ba0e97: sbb r15d, edi
    *(bytes<0>*)<sym> = t852;

    // 0x142ba0e9a: mov qword ptr [r12 + 0x88], r14
    *(uint8_t*)0x7fff001feecf = t853;
    *(uint8_t*)0x7fff001feece = t854;
    *(uint8_t*)0x7fff001feecd = t855;
    *(uint8_t*)0x7fff001feecc = t856;
    *(uint8_t*)0x7fff001feecb = t857;
    *(uint8_t*)0x7fff001feeca = t858;
    *(uint8_t*)0x7fff001feec9 = t859;
    *(uint64_t*)0x7fff001feec8 = v12933;

    // 0x142ba0ec7: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t860;
    *(uint8_t*)0x7fff001fef2e = t861;
    *(uint8_t*)0x7fff001fef2d = t862;
    *(uint8_t*)0x7fff001fef2c = t863;
    *(uint8_t*)0x7fff001fef2b = t864;
    *(uint8_t*)0x7fff001fef2a = t865;
    *(uint8_t*)0x7fff001fef29 = t866;
    *(uint64_t*)0x7fff001fef28 = v13135;

    // 0x142ba0f1f: mov esi, edx
    *(bytes<0>*)<sym> = t867;

    // 0x142ba0f66: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t868;
    *(uint8_t*)0x7fff001fef36 = t869;
    *(uint8_t*)0x7fff001fef35 = t870;
    *(uint8_t*)0x7fff001fef34 = t871;
    *(uint8_t*)0x7fff001fef33 = t872;
    *(uint8_t*)0x7fff001fef32 = t873;
    *(uint8_t*)0x7fff001fef31 = t874;
    *(uint64_t*)0x7fff001fef30 = v13298;

    // 0x142ba0f92: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t875;
    *(uint8_t*)0x7fff001fef46 = t876;
    *(uint8_t*)0x7fff001fef45 = t877;
    *(uint8_t*)0x7fff001fef44 = t878;
    *(uint8_t*)0x7fff001fef43 = t879;
    *(uint8_t*)0x7fff001fef42 = t880;
    *(uint8_t*)0x7fff001fef41 = t881;
    *(uint64_t*)0x7fff001fef40 = v13369;

    // 0x142ba0fbe: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t882;
    *(uint8_t*)0x7fff001fef96 = t883;
    *(uint8_t*)0x7fff001fef95 = t884;
    *(uint8_t*)0x7fff001fef94 = t885;
    *(uint8_t*)0x7fff001fef93 = t886;
    *(uint8_t*)0x7fff001fef92 = t887;
    *(uint8_t*)0x7fff001fef91 = t888;
    *(uint64_t*)0x7fff001fef90 = v13440;

    // 0x142ba101c: mov qword ptr [r12 + 0x168], rdi
    *(uint64_t*)0x7fff001fefa8 = v13541;

    // 0x142ba1024: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v13533;

    // 0x142ba10ca: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t889;
    *(uint8_t*)0x7fff001fefb6 = t890;
    *(uint8_t*)0x7fff001fefb5 = t891;
    *(uint8_t*)0x7fff001fefb4 = t892;
    *(uint8_t*)0x7fff001fefb3 = t893;
    *(uint8_t*)0x7fff001fefb2 = t894;
    *(uint8_t*)0x7fff001fefb1 = t895;
    *(uint64_t*)0x7fff001fefb0 = v13744;

    // 0x142ba1120: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t896;
    *(uint8_t*)0x7fff001fefde = t897;
    *(uint8_t*)0x7fff001fefdd = t898;
    *(uint8_t*)0x7fff001fefdc = t899;
    *(uint8_t*)0x7fff001fefdb = t900;
    *(uint8_t*)0x7fff001fefda = t901;
    *(uint8_t*)0x7fff001fefd9 = t902;
    *(uint64_t*)0x7fff001fefd8 = v13831;

    // 0x142ba113c: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v13860;

    // 0x140485d82: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x5d;
    *(uint64_t*)0x7fff001fee38 = 0x140485d87;

    // 0x140485d8f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x5d;
    *(uint64_t*)0x7fff001feff8 = 0x140485d93;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t903;
    *(uint8_t*)0x7fff001feff6 = t904;
    *(uint8_t*)0x7fff001feff5 = t905;
    *(uint8_t*)0x7fff001feff4 = t906;
    *(uint8_t*)0x7fff001feff3 = t907;
    *(uint8_t*)0x7fff001feff2 = t908;
    *(uint8_t*)0x7fff001feff1 = t909;
    *(uint64_t*)0x7fff001feff0 = v14127;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t910;
    *(uint8_t*)0x7fff001fefee = t911;
    *(uint8_t*)0x7fff001fefed = t912;
    *(uint8_t*)0x7fff001fefec = t913;
    *(uint8_t*)0x7fff001fefeb = t914;
    *(uint8_t*)0x7fff001fefea = t915;
    *(uint8_t*)0x7fff001fefe9 = t916;
    *(uint64_t*)0x7fff001fefe8 = v14135;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t917;
    *(uint8_t*)0x7fff001fefe6 = t918;
    *(uint8_t*)0x7fff001fefe5 = t919;
    *(uint8_t*)0x7fff001fefe4 = t920;
    *(uint8_t*)0x7fff001fefe3 = t921;
    *(uint8_t*)0x7fff001fefe2 = t922;
    *(uint8_t*)0x7fff001fefe1 = t923;
    *(uint64_t*)0x7fff001fefe0 = v14167;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t924;
    *(uint8_t*)0x7fff001fefde = t925;
    *(uint8_t*)0x7fff001fefdd = t926;
    *(uint8_t*)0x7fff001fefdc = t927;
    *(uint8_t*)0x7fff001fefdb = t928;
    *(uint8_t*)0x7fff001fefda = t929;
    *(uint8_t*)0x7fff001fefd9 = t930;
    *(uint64_t*)0x7fff001fefd8 = v14165;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t933;
    *(uint8_t*)0x0 = t933;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t934;
    *(uint8_t*)0x0 = t934;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t935;
    *(uint8_t*)0x0 = t935;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t936;
    *(uint8_t*)0x0 = t936;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t937;
    *(uint8_t*)0x0 = t937;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t938;
    *(uint8_t*)0x0 = t938;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t939;
    *(uint8_t*)0x0 = t939;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t940;
    *(uint8_t*)0x0 = t940;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t941;
    *(uint8_t*)0x0 = t941;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t942;
    *(uint8_t*)0x0 = t942;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t943;
    *(uint8_t*)0x0 = t943;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t945;
    *(uint8_t*)0x0 = t945;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t946;
    *(uint8_t*)0x0 = t946;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;
```
