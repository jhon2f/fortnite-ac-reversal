# Devirtualized pseudocode — chain driver_1404663eb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404663eb` |
| seed | `0xf734dfd03a79e126` |
| insns_emulated | `4000` |
| expected_insns | `2254` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd252f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2052 |
| raw mem_writes | 5761 |
| stmts after lifting | 4598 |
| constant-only writes before fold | 2100 |
| constant-only writes after fold  | 2100 |
| byte-stores coalesced | 233 |
| stmts killed by DCE | 1310 |
| CSE duplicate RHS avoided | 205 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.29 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd252f2
```

## CSE common sub-expressions

```
    t1 = (v3047 - v2953)
    t2 = (v3049 - v3089)
    t3 = (v3104 + v3096)
    t4 = (v3141 >> 0x25)
    t5 = zext<?>(v3397)
    t6 = zext<?>(v3400)
    t7 = zext<?>(v3442)
    t8 = zext<?>(v3447)
    t9 = zext<?>(v3462)
   t10 = zext<?>(v3465)
   t11 = (v3126 + v3480)
   t12 = (v3553 & v3544)
   t13 = zext<?>(v3640)
   t14 = zext<?>(v3648)
   t15 = zext<?>(v3690)
   t16 = zext<?>(v3701)
   t17 = zext<?>(v3710)
   t18 = zext<?>(v3761)
   t19 = zext<?>(v3770)
   t20 = zext<?>(v3781)
   t21 = zext<?>(v3789)
   t22 = zext<?>(v3800)
   t23 = zext<?>(v3811)
   t24 = zext<?>(v3851)
   t25 = zext<?>(v3859)
   t26 = zext<?>(v3878)
   t27 = zext<?>(v3893)
   t28 = (v3950 >> 0x19)
   t29 = zext<?>(v3970)
   t30 = zext<?>(v3973)
   t31 = (v3988 >> 0x19)
   t32 = zext<?>(v4008)
   t33 = concat(0x0, (((~(v4098) & ~(v4102)) == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v4169)
   t35 = concat(0x0, (((~(v4186) & ~(v4190)) == 1) ? 0x1 : 0x0))
   t36 = zext<?>(v4275)
   t37 = zext<?>(v4278)
   t38 = zext<?>(v4289)
   t39 = concat(0x0, (((~(v4308) & ~(v4312)) == 1) ? 0x1 : 0x0))
   t40 = concat(0x0, (((~(v4325) & ~(v4329)) == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v4340)
   t42 = zext<?>(v4349)
   t43 = concat(0x0, (((~(v4366) & ~(v4370)) == 1) ? 0x1 : 0x0))
   t44 = (v4262 >> 0x18)
   t45 = zext<?>(v4476)
   t46 = concat(0x0, (((~(v4500) & ~(v4504)) == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4512)
   t48 = zext<?>(v4528)
   t49 = zext<?>(v4557)
   t50 = zext<?>(v4560)
   t51 = zext<?>(v4589)
   t52 = zext<?>(v4625)
   t53 = zext<?>(v4634)
   t54 = zext<?>(v4643)
   t55 = zext<?>(v4652)
   t56 = zext<?>(v4661)
   t57 = zext<?>(v4673)
   t58 = concat(0x0, (((~(v4693) & ~(v4697)) == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v4708)
   t60 = zext<?>(v4711)
   t61 = zext<?>(v4746)
   t62 = zext<?>(v4771)
   t63 = zext<?>(v4798)
   t64 = zext<?>(v4806)
   t65 = zext<?>(v4815)
   t66 = zext<?>(v4826)
   t67 = zext<?>(v4851)
   t68 = zext<?>(v4854)
   t69 = zext<?>(v4863)
   t70 = zext<?>(v4866)
   t71 = zext<?>(v4883)
   t72 = zext<?>(v4894)
   t73 = zext<?>(v4903)
   t74 = (v4904 << 0x19)
   t75 = (v4689 | v4914)
   t76 = zext<?>(v4975)
   t77 = zext<?>(v4993)
   t78 = zext<?>(v5012)
   t79 = zext<?>(v5027)
   t80 = (v5064 >> 0x32)
   t81 = (v5124 >> 0x32)
   t82 = zext<?>(v5150)
   t83 = concat(0x0, (((~(v5167) & ~(v5171)) == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v5208)
   t85 = zext<?>(v5239)
   t86 = zext<?>(v5242)
   t87 = zext<?>(v5263)
   t88 = concat(0x0, (((~(v5297) & ~(v5301)) == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v5305)
   t90 = concat(0x0, ((v5326 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v5330)
   t92 = zext<?>(v5338)
   t93 = zext<?>(v5458)
   t94 = zext<?>(v5477)
   t95 = zext<?>(v5490)
   t96 = concat(0x0, (((~(v5507) & ~(v5511)) == 1) ? 0x1 : 0x0))
   t97 = concat(0x0, ((v5527 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v5531)
   t99 = zext<?>(v5539)
  t100 = zext<?>(v5585)
  t101 = zext<?>(v5590)
  t102 = concat(0x0, ((v5613 == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v5619)
  t104 = zext<?>(v5627)
  t105 = zext<?>(v5646)
  t106 = zext<?>(v5655)
  t107 = concat(0x0, (((~(v5674) & ~(v5678)) == 1) ? 0x1 : 0x0))
  t108 = zext<?>(v5682)
  t109 = (v5718 >> 0x31)
  t110 = zext<?>(v5759)
  t111 = zext<?>(v5776)
  t112 = concat(0x0, ((v5797 == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v5801)
  t114 = zext<?>(v5810)
  t115 = zext<?>(v5820)
  t116 = concat(0x0, (((~(v5839) & ~(v5843)) == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v5847)
  t118 = concat(0x0, (((~(v5871) & ~(v5875)) == 1) ? 0x1 : 0x0))
  t119 = concat(0x0, ((v5891 == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v5895)
  t121 = zext<?>(v5903)
  t122 = concat(0x0, (((~(v5922) & ~(v5926)) == 1) ? 0x1 : 0x0))
  t123 = zext<?>(v5930)
  t124 = zext<?>(v5939)
  t125 = zext<?>(v5942)
  t126 = zext<?>(v5951)
  t127 = zext<?>(v5960)
  t128 = concat(0x0, ((v5981 == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v5985)
  t130 = zext<?>(v5993)
  t131 = zext<?>(v6001)
  t132 = zext<?>(v6006)
  t133 = zext<?>(v6015)
  t134 = concat(0x0, ((v6038 == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v6042)
  t136 = concat(0x0, (((~(v6059) & ~(v6063)) == 1) ? 0x1 : 0x0))
  t137 = zext<?>(v6067)
  t138 = zext<?>(v6077)
  t139 = zext<?>(v6089)
  t140 = zext<?>(v6094)
  t141 = zext<?>(v6125)
  t142 = zext<?>(v6134)
  t143 = zext<?>(v6145)
  t144 = zext<?>(v6172)
  t145 = zext<?>(v6189)
  t146 = zext<?>(v6198)
  t147 = zext<?>(v6207)
  t148 = zext<?>(v6216)
  t149 = zext<?>(v6225)
  t150 = zext<?>(v6228)
  t151 = zext<?>(v6236)
  t152 = zext<?>(v6245)
  t153 = zext<?>(v6248)
  t154 = zext<?>(v6273)
  t155 = zext<?>(v6282)
  t156 = zext<?>(v6291)
  t157 = zext<?>(v6316)
  t158 = zext<?>(v6333)
  t159 = zext<?>(v6342)
  t160 = zext<?>(v6351)
  t161 = zext<?>(v6360)
  t162 = zext<?>(v6369)
  t163 = zext<?>(v6378)
  t164 = (v6379 << 0x32)
  t165 = (v6396 & v6394)
  t166 = (v6398 | v6387)
  t167 = (v6405 >> 0x25)
  t168 = (v6414 * v6421)
  t169 = extract<127:64>((zext<?>(v6414) * 0xfeda78e000000000))
  t170 = (v6423 * 0x119)
  t171 = (v6432 + v6426)
  t172 = (v6412 & v6444)
  t173 = (v6455 * v6453)
  t174 = extract<127:64>((zext<?>(v6455) * 0x50845428cff6d3c7))
  t175 = (v6457 + v6430)
  t176 = ((v6458 + v6436) + zext<?>(v6464))
  t177 = zext<?>(v6480)
  t178 = zext<?>(v6485)
  t179 = (v6493 >> 0x19)
  t180 = concat(0x0, ((v6511 == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v6519)
  t182 = zext<?>(v6530)
  t183 = (v6531 << 0x19)
  t184 = (v6486 | v6543)
  t185 = zext<?>(v6557)
  t186 = (v6462 >> 0x32)
  t187 = zext<?>(v6572)
  t188 = zext<?>(v6580)
  t189 = concat(0x0, ((v6600 == 1) ? 0x1 : 0x0))
  t190 = zext<?>(v6604)
  t191 = concat(0x0, ((v6621 == 1) ? 0x1 : 0x0))
  t192 = zext<?>(v6629)
  t193 = zext<?>(v6639)
  t194 = zext<?>(v6648)
  t195 = (v6649 << 0x32)
  t196 = (v6550 & v6394)
  t197 = (v6664 | v6657)
  t198 = (v6808 & v6444)
  t199 = (v6810 * v3555)
  t200 = extract<127:64>((zext<?>(v6810) * zext<?>(v3555)))
  t201 = (v6826 >> 0x25)
  t202 = (v6828 * v3139)
  t203 = extract<127:64>((zext<?>(v6828) * zext<?>(v3139)))
  t204 = (v6844 * v3143)
  t205 = extract<127:64>((zext<?>(v6844) * zext<?>(v3143)))
  t206 = (v6846 + v6842)
  t207 = ((v6847 + v6840) + zext<?>(v6853))
  t208 = (v6851 << 0x25)
  t209 = (v6874 + v6822)
  t210 = ((v6867 + v6824) + zext<?>(v6883))
  t211 = zext<?>(v6910)
  t212 = zext<?>(v7000)
  t213 = zext<?>(v7023)
  t214 = zext<?>(v7028)
  t215 = zext<?>(v7036)
  t216 = zext<?>(v7047)
  t217 = zext<?>(v7060)
  t218 = (v7069 >> 0x18)
  t219 = zext<?>(v7098)
  t220 = zext<?>(v7106)
  t221 = zext<?>(v7114)
  t222 = zext<?>(v7122)
  t223 = zext<?>(v7130)
  t224 = zext<?>(v7138)
  t225 = zext<?>(v7146)
  t226 = zext<?>(v7154)
  t227 = zext<?>(v7169)
  t228 = concat(0x0, (((~(v7197) & ~(v7201)) == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v7205)
  t230 = concat(0x0, (((~(v7217) & ~(v7221)) == 1) ? 0x1 : 0x0))
  t231 = zext<?>(v7263)
  t232 = zext<?>(v7281)
  t233 = (v7292 >> 0x19)
  t234 = concat(0x0, ((v7338 == 1) ? 0x1 : 0x0))
  t235 = concat(0x0, (((~(v7366) & ~(v7370)) == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v7394)
  t237 = zext<?>(v7404)
  t238 = zext<?>(v7413)
  t239 = zext<?>(v7449)
  t240 = zext<?>(v7463)
  t241 = concat(0x0, (((~(v7536) & ~(v7540)) == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v7562)
  t243 = zext<?>(v7621)
  t244 = zext<?>(v7653)
  t245 = zext<?>(v7656)
  t246 = zext<?>(v7665)
  t247 = zext<?>(v7674)
  t248 = zext<?>(v7682)
  t249 = zext<?>(v7691)
  t250 = zext<?>(v7694)
  t251 = zext<?>(v7703)
  t252 = zext<?>(v7711)
  t253 = zext<?>(v7745)
  t254 = zext<?>(v7748)
  t255 = zext<?>(v7767)
  t256 = zext<?>(v7775)
  t257 = zext<?>(v7802)
  t258 = zext<?>(v7821)
  t259 = zext<?>(v7824)
  t260 = zext<?>(v7843)
  t261 = zext<?>(v7860)
  t262 = concat(0x0, (((~(v7890) & ~(v7894)) == 1) ? 0x1 : 0x0))
  t263 = zext<?>(v7905)
  t264 = zext<?>(v7916)
  t265 = zext<?>(v7925)
  t266 = (v7926 << 0x19)
  t267 = (v7886 | v7936)
  t268 = (v7961 >> 0x31)
  t269 = zext<?>(v7988)
  t270 = zext<?>(v8018)
  t271 = (v8026 >> 0x32)
  t272 = zext<?>(v8035)
  t273 = zext<?>(v8056)
  t274 = zext<?>(v8071)
  t275 = zext<?>(v8119)
  t276 = concat(0x0, (((~(v8136) & ~(v8140)) == 1) ? 0x1 : 0x0))
  t277 = concat(0x0, ((v8168 == 1) ? 0x1 : 0x0))
  t278 = zext<?>(v8172)
  t279 = zext<?>(v8180)
  t280 = concat(0x0, (((~(v8197) & ~(v8201)) == 1) ? 0x1 : 0x0))
  t281 = zext<?>(v8207)
  t282 = zext<?>(v8210)
  t283 = concat(0x0, ((v8231 == 1) ? 0x1 : 0x0))
  t284 = zext<?>(v8235)
  t285 = zext<?>(v8243)
  t286 = concat(0x0, ((v8333 == 1) ? 0x1 : 0x0))
  t287 = concat(0x0, ((v8353 == 1) ? 0x1 : 0x0))
  t288 = zext<?>(v8357)
  t289 = zext<?>(v8365)
  t290 = zext<?>(v8377)
  t291 = concat(0x0, ((v8398 == 1) ? 0x1 : 0x0))
  t292 = zext<?>(v8402)
  t293 = concat(0x0, (((~(v8423) & ~(v8427)) == 1) ? 0x1 : 0x0))
  t294 = zext<?>(v8431)
  t295 = zext<?>(v8495)
  t296 = zext<?>(v8505)
  t297 = zext<?>(v8522)
  t298 = zext<?>(v8548)
  t299 = zext<?>(v8551)
  t300 = concat(0x0, ((v8572 == 1) ? 0x1 : 0x0))
  t301 = zext<?>(v8576)
  t302 = concat(0x0, (((~(v8595) & ~(v8599)) == 1) ? 0x1 : 0x0))
  t303 = zext<?>(v8603)
  t304 = zext<?>(v8678)
  t305 = zext<?>(v8686)
  t306 = zext<?>(v8695)
  t307 = zext<?>(v8730)
  t308 = zext<?>(v8749)
  t309 = zext<?>(v8759)
  t310 = zext<?>(v8762)
  t311 = zext<?>(v8771)
  t312 = zext<?>(v8776)
  t313 = zext<?>(v8796)
  t314 = zext<?>(v8805)
  t315 = zext<?>(v8816)
  t316 = zext<?>(v8857)
  t317 = zext<?>(v8860)
  t318 = zext<?>(v8870)
  t319 = zext<?>(v8873)
  t320 = zext<?>(v8882)
  t321 = concat(0x0, ((v8905 == 1) ? 0x1 : 0x0))
  t322 = zext<?>(v8909)
  t323 = concat(0x0, (((~(v8928) & ~(v8932)) == 1) ? 0x1 : 0x0))
  t324 = zext<?>(v8936)
  t325 = zext<?>(v8944)
  t326 = zext<?>(v8953)
  t327 = zext<?>(v8964)
  t328 = zext<?>(v8973)
  t329 = zext<?>(v8982)
  t330 = zext<?>(v8999)
  t331 = zext<?>(v9008)
  t332 = zext<?>(v9033)
  t333 = zext<?>(v9058)
  t334 = (v9059 << 0x32)
  t335 = (v9076 & v9074)
  t336 = (v9078 | v9067)
  t337 = (v9085 >> 0x25)
  t338 = (v9094 * v9103)
  t339 = extract<127:64>((zext<?>(v9094) * 0xfeda78e000000000))
  t340 = (v9101 * 0x119)
  t341 = (v9112 + v9106)
  t342 = (v9092 & v9124)
  t343 = (v9133 * v9135)
  t344 = extract<127:64>((zext<?>(v9133) * 0x50845428cff6d3c7))
  t345 = (v9137 + v9110)
  t346 = ((v9138 + v9116) + zext<?>(v9144))
  t347 = zext<?>(v9160)
  t348 = zext<?>(v9165)
  t349 = (v9173 >> 0x19)
  t350 = concat(0x0, ((v9191 == 1) ? 0x1 : 0x0))
  t351 = zext<?>(v9199)
  t352 = zext<?>(v9210)
  t353 = (v9211 << 0x19)
  t354 = (v9166 | v9215)
  t355 = zext<?>(v9229)
  t356 = (v9142 >> 0x32)
  t357 = zext<?>(v9244)
  t358 = zext<?>(v9252)
  t359 = concat(0x0, ((v9272 == 1) ? 0x1 : 0x0))
  t360 = zext<?>(v9276)
  t361 = concat(0x0, ((v9293 == 1) ? 0x1 : 0x0))
  t362 = zext<?>(v9301)
  t363 = zext<?>(v9311)
  t364 = zext<?>(v9320)
  t365 = (v9321 << 0x32)
  t366 = (v9222 & v9074)
  t367 = (v9336 | v9329)
  t368 = (v10398 ^ v10394)
  t369 = (v10400 * v10394)
  t370 = (v10411 >> 0x3c)
  t371 = (v10420 >> 0x20)
  t372 = (v10422 >> (zext<64>(extract<7:0>(v10413)) & 0x3f))
  t373 = (v10429 ^ v10407)
  t374 = (v10455 * v10394)
  t375 = (v10468 ^ v10466)
  t376 = (v10470 * v10466)
  t377 = (v10481 >> 0x3c)
  t378 = (v10490 >> 0x20)
  t379 = (v10492 >> (zext<64>(extract<7:0>(v10483)) & 0x3f))
  t380 = (v10499 ^ v10477)
  t381 = (v10506 * v10466)
  t382 = (v10462 ^ v10513)
  t383 = (v10524 + v10517)
  t384 = (v10396 ^ v10534)
  t385 = (v10538 * v10534)
  t386 = (v10549 >> 0x3c)
  t387 = (v10558 >> 0x20)
  t388 = (v10560 >> (zext<64>(extract<7:0>(v10551)) & 0x3f))
  t389 = (v10567 ^ v10545)
  t390 = (v10574 * v10534)
  t391 = (v10581 ^ v10513)
  t392 = (v10594 ^ v10592)
  t393 = (v10596 * v10592)
  t394 = (v10607 >> 0x3c)
  t395 = (v10616 >> 0x20)
  t396 = (v10618 >> (zext<64>(extract<7:0>(v10609)) & 0x3f))
  t397 = (v10632 ^ v10585)
  t398 = (v10625 ^ v10603)
  t399 = (v10641 * v10592)
  t400 = (v10648 ^ v10513)
  t401 = (v10659 ^ v10652)
  t402 = (v10661 | v10634)
  t403 = concat(0x0, ((v10707 == 1) ? 0x1 : 0x0))
  t404 = (v10713 ^ v10711)
  t405 = (v10715 * v10711)
  t406 = (v10726 >> 0x3c)
  t407 = (v10735 >> 0x20)
  t408 = (v10737 >> (zext<64>(extract<7:0>(v10728)) & 0x3f))
  t409 = (v10744 ^ v10722)
  t410 = (v10785 * v10711)
  t411 = (v10792 ^ v10513)
  t412 = concat(0x0, ((v10818 == 1) ? 0x1 : 0x0))
  t413 = zext<?>(v10839)
  t414 = (v10526 * v10847)
  t415 = (v11140 - v11123)
  t416 = (v11163 + v11123)
  t417 = (v11285 - v11292)
  t418 = (v11308 + v11300)
  t419 = (v11604 - v11364)
  t420 = (v11736 - v11364)
  t421 = (v11738 - v11627)
  t422 = (v11794 + v11746)
  t423 = (v11977 + v11364)
  t424 = (v11987 - v11979)
  t425 = (v12215 - v11364)
  t426 = (v12217 - v11627)
  t427 = (v12233 - v12010)
  t428 = (v12249 + v12241)
  t429 = (v11979 + v3163)
  t430 = (v12259 + v12010)
  t431 = (v12275 + v12267)
  t432 = (v12387 - v12394)
  t433 = -(v12436)
  t434 = (v12496 - v12452)
  t435 = (v12512 - v12452)
  t436 = (v12452 + v12436)
  t437 = -(v12482)
  t438 = (v12556 - v12572)
  t439 = (v12564 + v12572)
  t440 = (v13057 - v13059)
  t441 = (v13221 - v13172)
  t442 = (v13249 + v13172)
  t443 = (v13172 - v13255)
  t444 = (v13223 - v13255)
  t445 = (v13304 - v13292)
  t446 = (v13292 + v13255)
  t447 = -(v13296)
  t448 = (v13348 + v13378)
  t449 = (v13506 - v13499)
  t450 = (v13516 + v13508)
  t451 = (v13740 + v13671)
  t452 = (v13778 - v13769)
  t453 = (v13788 - v13795)
  t454 = (v13817 & v13819)
  t455 = (v13828 & v13819)
  t456 = (v13837 >> 0x25)
  t457 = zext<?>(v13857)
  t458 = zext<?>(v13873)
  t459 = (v13819 & v13780)
  t460 = zext<?>(v13897)
  t461 = (v13898 << 0x25)
  t462 = (v13882 - v13809)
  t463 = (v13913 + v13906)
  t464 = -(v13944)
  t465 = (v13929 + v13809)
  t466 = (v13976 & v13974)
  t467 = (v13776 & v13974)
  t468 = (v13999 >> 0x21)
  t469 = zext<?>(v14012)
  t470 = zext<?>(v14028)
  t471 = (v13780 & v13974)
  t472 = zext<?>(v14054)
  t473 = (v14055 << 0x21)
  t474 = (v14063 | v14037)
  t475 = (v14077 * v14070)
  t476 = (v14001 + v14124)
  t477 = (v14126 + v14116)
  t478 = (v14116 + v14070)
  t479 = (v14070 - v13809)
  t480 = (v14079 - v13809)
  t481 = (v14161 - v14177)
  t482 = (v14169 - v14177)
  t483 = (v13966 + v14211)
  t484 = (v14203 - v14211)
  t485 = (v14301 * v14303)
  t486 = (v14303 + v14309)
  t487 = (v14311 + v14293)
  t488 = (v14305 + v14293)
  t489 = (v14327 - v14346)
  t490 = (v14350 + v14309)
  t491 = (v14319 - v14346)
  t492 = (v14346 + v12368)
  t493 = (v14396 + v14404)
  t494 = (v14598 * v14600)
  t495 = (v14600 - v14606)
  t496 = (v14602 - v14606)
  t497 = (v14620 - v14616)
  t498 = (v14640 + v14606)
  t499 = (v14153 - v14676)
  t500 = (v14680 + v14688)
  t501 = (v14674 - v14676)
  t502 = (v14712 - v14708)
  t503 = (v14676 + v14698)
  t504 = (v14728 + v14708)
  t505 = (v14698 - v14767)
  t506 = -(v14767)
  t507 = (v14793 - v14805)
  t508 = (v14825 + v14809)
  t509 = -(v14809)
  t510 = (v14863 + v14847)
  t511 = (v15005 * v15007)
  t512 = (v15013 * v15007)
  t513 = (v15019 + v15015)
  t514 = (v15015 - v15029)
  t515 = (v15041 + v15033)
  t516 = (v15063 + v15055)
  t517 = (v15055 - v15073)
  t518 = (v15085 + v15077)
  t519 = (v15107 + v15099)
  t520 = (v15099 - v15117)
  t521 = (v15129 + v15121)
  t522 = (v15009 + v14888)
  t523 = (v15143 + v15029)
  t524 = (v15159 + v15073)
  t525 = (v15175 + v15117)
  t526 = (v15199 + v15191)
  t527 = (v15201 + v12302)
  t528 = (v15383 * v15381)
  t529 = (v15389 >> 0x20)
  t530 = (v15398 >> 0x3c)
  t531 = (v15391 >> (zext<64>(extract<7:0>(v15400)) & 0x3f))
  t532 = (v15407 ^ v15385)
  t533 = (v15416 * v15381)
  t534 = (v15423 ^ v15377)
  t535 = (v15379 << 0x30)
  t536 = (v15434 | v15273)
  t537 = (v15448 * v15427)
  t538 = -(v15450)
  t539 = (v15466 * v15427)
  t540 = (v15472 ^ v15377)
  t541 = (v15474 ^ v15468)
  t542 = (v15488 * v15427)
  t543 = (v15494 - v15490)
  t544 = extract<63:56>(v2048)
  t545 = extract<55:48>(v2048)
  t546 = extract<47:40>(v2048)
  t547 = extract<39:32>(v2048)
  t548 = extract<31:24>(v2048)
  t549 = extract<23:16>(v2048)
  t550 = extract<15:8>(v2048)
  t551 = extract<63:56>(v2050)
  t552 = extract<55:48>(v2050)
  t553 = extract<47:40>(v2050)
  t554 = extract<39:32>(v2050)
  t555 = extract<31:24>(v2050)
  t556 = extract<23:16>(v2050)
  t557 = extract<15:8>(v2050)
  t558 = extract<63:56>(v2054)
  t559 = extract<55:48>(v2054)
  t560 = extract<47:40>(v2054)
  t561 = extract<39:32>(v2054)
  t562 = extract<31:24>(v2054)
  t563 = extract<23:16>(v2054)
  t564 = extract<15:8>(v2054)
  t565 = extract<63:56>(v2058)
  t566 = extract<55:48>(v2058)
  t567 = extract<47:40>(v2058)
  t568 = extract<39:32>(v2058)
  t569 = extract<31:24>(v2058)
  t570 = extract<23:16>(v2058)
  t571 = extract<15:8>(v2058)
  t572 = extract<63:56>(v2056)
  t573 = extract<55:48>(v2056)
  t574 = extract<47:40>(v2056)
  t575 = extract<39:32>(v2056)
  t576 = extract<31:24>(v2056)
  t577 = extract<23:16>(v2056)
  t578 = extract<15:8>(v2056)
  t579 = extract<63:56>(v2051)
  t580 = extract<55:48>(v2051)
  t581 = extract<47:40>(v2051)
  t582 = extract<39:32>(v2051)
  t583 = extract<31:24>(v2051)
  t584 = extract<23:16>(v2051)
  t585 = extract<15:8>(v2051)
  t586 = extract<63:56>(v2053)
  t587 = extract<55:48>(v2053)
  t588 = extract<47:40>(v2053)
  t589 = extract<39:32>(v2053)
  t590 = extract<31:24>(v2053)
  t591 = extract<23:16>(v2053)
  t592 = extract<15:8>(v2053)
  t593 = extract<63:56>(v2055)
  t594 = extract<55:48>(v2055)
  t595 = extract<47:40>(v2055)
  t596 = extract<39:32>(v2055)
  t597 = extract<31:24>(v2055)
  t598 = extract<23:16>(v2055)
  t599 = extract<15:8>(v2055)
  t600 = extract<63:56>(v2057)
  t601 = extract<55:48>(v2057)
  t602 = extract<47:40>(v2057)
  t603 = extract<39:32>(v2057)
  t604 = extract<31:24>(v2057)
  t605 = extract<23:16>(v2057)
  t606 = extract<15:8>(v2057)
  t607 = extract<63:56>(v2403)
  t608 = extract<55:48>(v2403)
  t609 = extract<47:40>(v2403)
  t610 = extract<39:32>(v2403)
  t611 = extract<31:24>(v2403)
  t612 = extract<23:16>(v2403)
  t613 = extract<15:8>(v2403)
  t614 = extract<63:56>(v2059)
  t615 = extract<55:48>(v2059)
  t616 = extract<47:40>(v2059)
  t617 = extract<39:32>(v2059)
  t618 = extract<31:24>(v2059)
  t619 = extract<23:16>(v2059)
  t620 = extract<15:8>(v2059)
  t621 = extract<63:56>(v2049)
  t622 = extract<55:48>(v2049)
  t623 = extract<47:40>(v2049)
  t624 = extract<39:32>(v2049)
  t625 = extract<31:24>(v2049)
  t626 = extract<23:16>(v2049)
  t627 = extract<15:8>(v2049)
  t628 = extract<63:56>(v2953)
  t629 = extract<55:48>(v2953)
  t630 = extract<47:40>(v2953)
  t631 = extract<39:32>(v2953)
  t632 = extract<31:24>(v2953)
  t633 = extract<23:16>(v2953)
  t634 = extract<15:8>(v2953)
  t635 = extract<63:56>(v3072)
  t636 = extract<55:48>(v3072)
  t637 = extract<47:40>(v3072)
  t638 = extract<39:32>(v3072)
  t639 = extract<31:24>(v3072)
  t640 = extract<23:16>(v3072)
  t641 = extract<15:8>(v3072)
  t642 = extract<63:56>(v3143)
  t643 = extract<55:48>(v3143)
  t644 = extract<47:40>(v3143)
  t645 = extract<39:32>(v3143)
  t646 = extract<31:24>(v3143)
  t647 = extract<23:16>(v3143)
  t648 = extract<15:8>(v3143)
  t649 = extract<63:56>(v3176)
  t650 = extract<55:48>(v3176)
  t651 = extract<47:40>(v3176)
  t652 = extract<39:32>(v3176)
  t653 = extract<31:24>(v3176)
  t654 = extract<23:16>(v3176)
  t655 = extract<15:8>(v3176)
  t656 = extract<63:56>(v3189)
  t657 = extract<55:48>(v3189)
  t658 = extract<47:40>(v3189)
  t659 = extract<39:32>(v3189)
  t660 = extract<31:24>(v3189)
  t661 = extract<23:16>(v3189)
  t662 = extract<15:8>(v3189)
  t663 = extract<63:56>(v3217)
  t664 = extract<55:48>(v3217)
  t665 = extract<47:40>(v3217)
  t666 = extract<39:32>(v3217)
  t667 = extract<31:24>(v3217)
  t668 = extract<23:16>(v3217)
  t669 = extract<15:8>(v3217)
  t670 = extract<63:56>(v3243)
  t671 = extract<55:48>(v3243)
  t672 = extract<47:40>(v3243)
  t673 = extract<39:32>(v3243)
  t674 = extract<31:24>(v3243)
  t675 = extract<23:16>(v3243)
  t676 = extract<15:8>(v3243)
  t677 = extract<63:56>(v3258)
  t678 = extract<55:48>(v3258)
  t679 = extract<47:40>(v3258)
  t680 = extract<39:32>(v3258)
  t681 = extract<31:24>(v3258)
  t682 = extract<23:16>(v3258)
  t683 = extract<15:8>(v3258)
  t684 = extract<63:56>(v3297)
  t685 = extract<55:48>(v3297)
  t686 = extract<47:40>(v3297)
  t687 = extract<39:32>(v3297)
  t688 = extract<31:24>(v3297)
  t689 = extract<23:16>(v3297)
  t690 = extract<15:8>(v3297)
  t691 = extract<63:56>(v3312)
  t692 = extract<55:48>(v3312)
  t693 = extract<47:40>(v3312)
  t694 = extract<39:32>(v3312)
  t695 = extract<31:24>(v3312)
  t696 = extract<23:16>(v3312)
  t697 = extract<15:8>(v3312)
  t698 = extract<63:56>(v3139)
  t699 = extract<55:48>(v3139)
  t700 = extract<47:40>(v3139)
  t701 = extract<39:32>(v3139)
  t702 = extract<31:24>(v3139)
  t703 = extract<23:16>(v3139)
  t704 = extract<15:8>(v3139)
  t705 = extract<63:56>(v3369)
  t706 = extract<55:48>(v3369)
  t707 = extract<47:40>(v3369)
  t708 = extract<39:32>(v3369)
  t709 = extract<31:24>(v3369)
  t710 = extract<23:16>(v3369)
  t711 = extract<15:8>(v3369)
  t712 = extract<63:56>(v3310)
  t713 = extract<55:48>(v3310)
  t714 = extract<47:40>(v3310)
  t715 = extract<39:32>(v3310)
  t716 = extract<31:24>(v3310)
  t717 = extract<23:16>(v3310)
  t718 = extract<15:8>(v3310)
  t719 = extract<31:0>(v3310)
  t720 = (v3397 & 0x1ffffff)
  t721 = extract<31:24>(v3400)
  t722 = extract<23:16>(v3400)
  t723 = extract<15:8>(v3400)
  t724 = (v3442 & 0x1ffffff)
  t725 = extract<31:24>(v3447)
  t726 = extract<23:16>(v3447)
  t727 = extract<15:8>(v3447)
  t728 = extract<31:0>(v3215)
  t729 = (v3462 & 0x1ffffff)
  t730 = extract<31:24>(v3465)
  t731 = extract<23:16>(v3465)
  t732 = extract<15:8>(v3465)
  t733 = extract<63:56>(v3486)
  t734 = extract<55:48>(v3486)
  t735 = extract<47:40>(v3486)
  t736 = extract<39:32>(v3486)
  t737 = extract<31:24>(v3486)
  t738 = extract<23:16>(v3486)
  t739 = extract<15:8>(v3486)
  t740 = extract<63:56>(v3555)
  t741 = extract<55:48>(v3555)
  t742 = extract<47:40>(v3555)
  t743 = extract<39:32>(v3555)
  t744 = extract<31:24>(v3555)
  t745 = extract<23:16>(v3555)
  t746 = extract<15:8>(v3555)
  t747 = (0x7842bf & extract<31:0>(v3215))
  t748 = (v3640 + v3640)
  t749 = extract<63:56>(v3443)
  t750 = extract<55:48>(v3443)
  t751 = extract<47:40>(v3443)
  t752 = extract<39:32>(v3443)
  t753 = extract<31:0>((v3682 + (v3215 * 0x2)))
  t754 = (v3690 - v3648)
  t755 = extract<31:0>((v3443 + v3215))
  t756 = (v3710 + 0x7842bf)
  t757 = (v3761 - v3648)
  t758 = (v3770 & extract<31:0>(v3713))
  t759 = (v3781 + v3781)
  t760 = (v3701 + 0x7842bf)
  t761 = (v3800 - v3789)
  t762 = (v3770 & 0x1ffffff)
  t763 = extract<63:56>(v3860)
  t764 = extract<55:48>(v3860)
  t765 = extract<47:40>(v3860)
  t766 = extract<39:32>(v3860)
  t767 = extract<31:24>(v3859)
  t768 = extract<23:16>(v3859)
  t769 = extract<15:8>(v3859)
  t770 = (v3800 & 0x1ffffff)
  t771 = extract<31:24>(v3878)
  t772 = extract<23:16>(v3878)
  t773 = extract<15:8>(v3878)
  t774 = (v3811 & 0x1ffffff)
  t775 = extract<63:56>(v3894)
  t776 = extract<55:48>(v3894)
  t777 = extract<47:40>(v3894)
  t778 = extract<39:32>(v3894)
  t779 = extract<31:24>(v3893)
  t780 = extract<23:16>(v3893)
  t781 = extract<15:8>(v3893)
  t782 = extract<63:56>(v3952)
  t783 = extract<55:48>(v3952)
  t784 = extract<47:40>(v3952)
  t785 = extract<39:32>(v3952)
  t786 = extract<31:24>(v3952)
  t787 = extract<23:16>(v3952)
  t788 = extract<15:8>(v3952)
  t789 = extract<31:0>(v3952)
  t790 = (v3970 & 0x1ffffff)
  t791 = extract<31:24>(v3973)
  t792 = extract<23:16>(v3973)
  t793 = extract<15:8>(v3973)
  t794 = extract<63:56>(v3990)
  t795 = extract<55:48>(v3990)
  t796 = extract<47:40>(v3990)
  t797 = extract<39:32>(v3990)
  t798 = extract<31:24>(v3990)
  t799 = extract<23:16>(v3990)
  t800 = extract<15:8>(v3990)
  t801 = (extract<31:0>(v3990) & 0x1ffffff)
  t802 = extract<31:24>(v4008)
  t803 = extract<23:16>(v4008)
  t804 = extract<15:8>(v4008)
  t805 = -(v3851)
  t806 = (((~(v4098) & ~(v4102)) == 1) ? 0x1 : 0x0)
  t807 = extract<31:0>(v4104)
  t808 = -(v4169)
  t809 = extract<63:56>(v3713)
  t810 = extract<55:48>(v3713)
  t811 = extract<47:40>(v3713)
  t812 = extract<39:32>(v3713)
  t813 = extract<31:24>(v3713)
  t814 = extract<23:16>(v3713)
  t815 = extract<15:8>(v3713)
  t816 = extract<31:0>(v3713)
  t817 = (v4275 + 0x7842bf)
  t818 = (v4278 & 0x1ffffff)
  t819 = (v3465 - v4289)
  t820 = (v3465 - v3878)
  t821 = extract<31:0>(v4331)
  t822 = (v4278 - v3648)
  t823 = (v4340 & 0x1ffffff)
  t824 = (v4349 - v3859)
  t825 = extract<63:56>(v4385)
  t826 = extract<55:48>(v4385)
  t827 = extract<47:40>(v4385)
  t828 = extract<39:32>(v4385)
  t829 = extract<31:24>(v4385)
  t830 = extract<23:16>(v4385)
  t831 = extract<15:8>(v4385)
  t832 = (0x7de9d0 & extract<31:0>(v4392))
  t833 = extract<31:24>(v4476)
  t834 = extract<23:16>(v4476)
  t835 = extract<15:8>(v4476)
  t836 = (v4349 - v4289)
  t837 = extract<31:0>(v4508)
  t838 = extract<63:56>(v4513)
  t839 = extract<55:48>(v4513)
  t840 = extract<47:40>(v4513)
  t841 = extract<39:32>(v4513)
  t842 = extract<31:24>(v4508)
  t843 = extract<23:16>(v4508)
  t844 = extract<15:8>(v4508)
  t845 = extract<31:0>((v4513 + (v4526 * 0x2)))
  t846 = (v4528 + v4557)
  t847 = (v4560 + extract<31:0>(v4587))
  t848 = (v4589 + extract<31:0>(v4314))
  t849 = (v4625 + extract<31:0>(v4372))
  t850 = (v4634 + extract<31:0>(v4331))
  t851 = (v4643 - extract<31:0>(v4506))
  t852 = extract<31:0>(v4506)
  t853 = (((~(v4500) & ~(v4504)) == 1) ? 0x1 : 0x0)
  t854 = (v4652 - v4476)
  t855 = (v3893 - v3878)
  t856 = extract<31:0>(v4699)
  t857 = extract<31:0>(v4526)
  t858 = (v4708 + extract<31:0>(v4508))
  t859 = (v4711 + v4557)
  t860 = (v4746 + extract<31:0>(v4587))
  t861 = (v3859 >> 0x18)
  t862 = (v4771 + extract<31:0>(v4314))
  t863 = (v4476 + v4661)
  t864 = (0x3ef4e8 - v4815)
  t865 = extract<31:24>(v4826)
  t866 = extract<23:16>(v4826)
  t867 = extract<15:8>(v4826)
  t868 = extract<7:0>(v4826)
  t869 = extract<31:24>(v4815)
  t870 = extract<23:16>(v4815)
  t871 = extract<15:8>(v4815)
  t872 = extract<31:0>((v4807 + v4849))
  t873 = (v4851 + v4826)
  t874 = extract<31:0>((v4799 + (v4855 * 0x2)))
  t875 = (v4863 & extract<31:0>(v4385))
  t876 = extract<31:24>(v4866)
  t877 = extract<23:16>(v4866)
  t878 = extract<15:8>(v4866)
  t879 = (v4673 + 0x3ef4e8)
  t880 = (v4883 - extract<31:0>(v4699))
  t881 = (v4894 - v4866)
  t882 = extract<63:56>(v4921)
  t883 = extract<55:48>(v4921)
  t884 = extract<47:40>(v4921)
  t885 = extract<39:32>(v4921)
  t886 = extract<31:24>(v4921)
  t887 = extract<23:16>(v4921)
  t888 = extract<15:8>(v4921)
  t889 = -(v4815)
  t890 = extract<31:24>(v4975)
  t891 = extract<23:16>(v4975)
  t892 = extract<15:8>(v4975)
  t893 = extract<7:0>(v4975)
  t894 = (v4854 & 0x1ffffff)
  t895 = extract<63:56>(v4994)
  t896 = extract<55:48>(v4994)
  t897 = extract<47:40>(v4994)
  t898 = extract<39:32>(v4994)
  t899 = extract<31:24>(v4993)
  t900 = extract<23:16>(v4993)
  t901 = extract<15:8>(v4993)
  t902 = (v4883 & 0x1ffffff)
  t903 = extract<31:24>(v5012)
  t904 = extract<23:16>(v5012)
  t905 = extract<15:8>(v5012)
  t906 = extract<7:0>(v5012)
  t907 = (v4903 & 0x1ffffff)
  t908 = extract<31:24>(v5027)
  t909 = extract<23:16>(v5027)
  t910 = extract<15:8>(v5027)
  t911 = extract<7:0>(v5027)
  t912 = extract<63:56>(v5066)
  t913 = extract<55:48>(v5066)
  t914 = extract<47:40>(v5066)
  t915 = extract<39:32>(v5066)
  t916 = extract<31:24>(v5066)
  t917 = extract<23:16>(v5066)
  t918 = extract<15:8>(v5066)
  t919 = extract<63:56>(v5126)
  t920 = extract<55:48>(v5126)
  t921 = extract<47:40>(v5126)
  t922 = extract<39:32>(v5126)
  t923 = extract<31:24>(v5126)
  t924 = extract<23:16>(v5126)
  t925 = extract<15:8>(v5126)
  t926 = (v4512 & 0x1ffffff)
  t927 = (v3973 - v5150)
  t928 = extract<31:0>(v5173)
  t929 = (v4512 + v5239)
  t930 = (v5242 & 0x1ffffff)
  t931 = -(v5263)
  t932 = (v5305 & 0x1ffffff)
  t933 = (extract<31:0>(v5328) & v5239)
  t934 = (v5330 | extract<31:0>(v5303))
  t935 = extract<31:24>(v5338)
  t936 = extract<23:16>(v5338)
  t937 = extract<15:8>(v5338)
  t938 = extract<7:0>(v5338)
  t939 = extract<31:0>((v5456 + v5253))
  t940 = (v5242 + extract<31:0>(v5456))
  t941 = (v5477 & 0x1ffffff)
  t942 = -(v5490)
  t943 = (v5458 & 0x1ffffff)
  t944 = (extract<31:0>(v5529) & extract<31:0>(v5486))
  t945 = (v5531 | extract<31:0>(v5513))
  t946 = extract<31:0>(v5583)
  t947 = (v5585 & 0x1ffffff)
  t948 = (v5590 - 0x1c10b18)
  t949 = (extract<31:0>(v5617) & extract<31:0>(v5583))
  t950 = (extract<31:0>(v5583) + extract<31:0>(v3990))
  t951 = (0x3ef4e8 + v5627)
  t952 = (v5646 & 0x1ffffff)
  t953 = (v4008 - v5655)
  t954 = (extract<31:0>(v5680) | v5619)
  t955 = extract<31:24>(v5682)
  t956 = extract<23:16>(v5682)
  t957 = extract<15:8>(v5682)
  t958 = extract<63:56>(v5720)
  t959 = extract<55:48>(v5720)
  t960 = extract<47:40>(v5720)
  t961 = extract<39:32>(v5720)
  t962 = extract<31:24>(v5720)
  t963 = extract<23:16>(v5720)
  t964 = extract<15:8>(v5720)
  t965 = (0x325c & extract<31:0>(v5720))
  t966 = extract<31:24>(v5759)
  t967 = extract<23:16>(v5759)
  t968 = extract<15:8>(v5759)
  t969 = (v5477 + extract<31:0>(v5774))
  t970 = (v5776 & 0x1ffffff)
  t971 = (v5627 + v4826)
  t972 = (extract<31:0>(v5799) & extract<31:0>(v5774))
  t973 = (v5801 & 0x1ffffff)
  t974 = (v5820 - v4993)
  t975 = (extract<31:0>(v5845) | v5810)
  t976 = extract<31:24>(v5847)
  t977 = extract<23:16>(v5847)
  t978 = extract<15:8>(v5847)
  t979 = (v5820 - v5655)
  t980 = (v4975 & 0x1ffffff)
  t981 = (extract<31:0>(v5893) & extract<31:0>(v4506))
  t982 = (v5895 | extract<31:0>(v5877))
  t983 = (v4008 - v5012)
  t984 = (v4806 - v4815)
  t985 = (extract<31:0>(v5774) + v5939)
  t986 = (v5942 + v5930)
  t987 = (v5951 & 0x1ffffff)
  t988 = (v5960 - 0x1c10b18)
  t989 = (extract<31:0>(v5983) & v5939)
  t990 = (v5985 | extract<31:0>(v5928))
  t991 = (v4866 + v6001)
  t992 = -(v6006)
  t993 = (v6015 & 0x1ffffff)
  t994 = (extract<31:0>(v6040) & v6001)
  t995 = (v5027 - v5012)
  t996 = (extract<31:0>(v6065) | v6042)
  t997 = (v4993 >> 0x18)
  t998 = extract<31:0>(v6087)
  t999 = (v6089 + extract<31:0>(v6092))
  t1000 = (v6094 + v5208)
  t1001 = (v6125 + 0x192e)
  t1002 = (v6134 + v5338)
  t1003 = (v6145 + v5539)
  t1004 = (v6172 + v5682)
  t1005 = (v6189 - v5759)
  t1006 = (v6198 + v5847)
  t1007 = (v6207 - v5903)
  t1008 = extract<31:0>((v6078 + (v6217 * 0x2)))
  t1009 = (v6225 & extract<31:0>(v5720))
  t1010 = (v6228 + v6067)
  t1011 = extract<31:0>((v6087 * 0x2))
  t1012 = (v6245 + extract<31:0>(v6092))
  t1013 = (v6248 + v5208)
  t1014 = (v6273 + 0x192e)
  t1015 = (v6282 + v5338)
  t1016 = (v6291 + v5539)
  t1017 = (v6316 + v5682)
  t1018 = (v6333 - v5759)
  t1019 = (v6342 + v5847)
  t1020 = (v6351 - v5903)
  t1021 = (v6360 + v5993)
  t1022 = (v6369 - v6236)
  t1023 = extract<31:0>((v6462 + v6478))
  t1024 = (v6480 & 0x1ffffff)
  t1025 = (v6485 - 0xf6b087)
  t1026 = (extract<31:0>(v6495) + extract<31:0>(v6517))
  t1027 = (0xde859f + v6519)
  t1028 = (extract<31:0>(v6470) << 0xe)
  t1029 = (extract<31:0>(v6565) | v6557)
  t1030 = (v6530 & 0x1ffffff)
  t1031 = (v6519 & 0x1ffffff)
  t1032 = (extract<31:0>(v6602) & extract<31:0>(v6517))
  t1033 = (v6580 - 0xde859f)
  t1034 = (extract<31:0>(v6627) | v6604)
  t1035 = (v6572 + 0x1cd8)
  t1036 = (v6639 + v6629)
  t1037 = extract<63:56>(v6671)
  t1038 = extract<55:48>(v6671)
  t1039 = extract<47:40>(v6671)
  t1040 = extract<39:32>(v6671)
  t1041 = extract<31:24>(v6671)
  t1042 = extract<23:16>(v6671)
  t1043 = extract<15:8>(v6671)
  t1044 = extract<63:56>(v6891)
  t1045 = extract<55:48>(v6891)
  t1046 = extract<47:40>(v6891)
  t1047 = extract<39:32>(v6891)
  t1048 = extract<31:24>(v6891)
  t1049 = extract<23:16>(v6891)
  t1050 = extract<15:8>(v6891)
  t1051 = extract<31:0>(v6757)
  t1052 = extract<63:56>(v6889)
  t1053 = extract<55:48>(v6889)
  t1054 = extract<47:40>(v6889)
  t1055 = extract<39:32>(v6889)
  t1056 = extract<31:24>(v6889)
  t1057 = extract<23:16>(v6889)
  t1058 = extract<15:8>(v6889)
  t1059 = extract<31:0>((v6964 + v6889))
  t1060 = extract<31:0>((v6889 + v7021))
  t1061 = (v3442 & v7023)
  t1062 = (v7028 + v7028)
  t1063 = (v7000 + 0x7842bf)
  t1064 = (v7047 - v7036)
  t1065 = (v6910 & 0x1ffffff)
  t1066 = (v7023 & 0x1ffffff)
  t1067 = (v7047 & 0x1ffffff)
  t1068 = extract<31:24>(v7154)
  t1069 = extract<23:16>(v7154)
  t1070 = extract<15:8>(v7154)
  t1071 = (v7060 & 0x1ffffff)
  t1072 = extract<63:56>(v7170)
  t1073 = extract<55:48>(v7170)
  t1074 = extract<47:40>(v7170)
  t1075 = extract<39:32>(v7170)
  t1076 = extract<31:24>(v7169)
  t1077 = extract<23:16>(v7169)
  t1078 = extract<15:8>(v7169)
  t1079 = (v3400 - v7098)
  t1080 = extract<31:0>(v7203)
  t1081 = -(v7114)
  t1082 = extract<31:0>(v7223)
  t1083 = (v4512 + v7205)
  t1084 = (v7263 + extract<31:0>(v7223))
  t1085 = extract<63:56>(v7294)
  t1086 = extract<55:48>(v7294)
  t1087 = extract<47:40>(v7294)
  t1088 = extract<39:32>(v7294)
  t1089 = extract<31:24>(v7294)
  t1090 = extract<23:16>(v7294)
  t1091 = extract<15:8>(v7294)
  t1092 = (v7146 - 0x7842bf)
  t1093 = (v7122 - v7130)
  t1094 = (v7106 >> 0x18)
  t1095 = extract<31:0>(v7402)
  t1096 = (v7404 + v7205)
  t1097 = extract<63:56>(v7414)
  t1098 = extract<55:48>(v7414)
  t1099 = extract<47:40>(v7414)
  t1100 = extract<39:32>(v7414)
  t1101 = extract<31:24>(v7413)
  t1102 = extract<23:16>(v7413)
  t1103 = extract<15:8>(v7413)
  t1104 = extract<31:0>((v7395 + (v7441 * 0x2)))
  t1105 = (v7413 & 0x1ffffff)
  t1106 = extract<63:56>(v7464)
  t1107 = extract<55:48>(v7464)
  t1108 = extract<47:40>(v7464)
  t1109 = extract<39:32>(v7464)
  t1110 = extract<31:24>(v7463)
  t1111 = extract<23:16>(v7463)
  t1112 = extract<15:8>(v7463)
  t1113 = (v7146 - v7154)
  t1114 = extract<31:0>(v7544)
  t1115 = (v7122 >> 0x18)
  t1116 = extract<31:24>(v7281)
  t1117 = extract<23:16>(v7281)
  t1118 = extract<15:8>(v7281)
  t1119 = extract<31:0>((v7563 + (v7604 * 0x2)))
  t1120 = extract<31:0>((v7649 + v7651))
  t1121 = (v7653 + v7281)
  t1122 = (v7656 + extract<31:0>(v7647))
  t1123 = (v7146 >> 0x18)
  t1124 = (extract<31:0>(v7647) + extract<31:0>(v7649))
  t1125 = extract<31:0>((v7675 + (v7683 * 0x2)))
  t1126 = (v7691 + 0x7de9d0)
  t1127 = (v7138 >> 0x18)
  t1128 = (v7281 + extract<31:0>(v7651))
  t1129 = extract<31:0>((v7704 + (v7737 * 0x2)))
  t1130 = (v7745 & v7694)
  t1131 = extract<31:24>(v7748)
  t1132 = extract<23:16>(v7748)
  t1133 = extract<15:8>(v7748)
  t1134 = (v7281 & 0x1ffffff)
  t1135 = extract<63:56>(v7776)
  t1136 = extract<55:48>(v7776)
  t1137 = extract<47:40>(v7776)
  t1138 = extract<39:32>(v7776)
  t1139 = extract<31:24>(v7775)
  t1140 = extract<23:16>(v7775)
  t1141 = extract<15:8>(v7775)
  t1142 = (v7665 + extract<31:0>(v7544))
  t1143 = extract<31:0>((v7683 + v7819))
  t1144 = (v7821 & 0x1ffffff)
  t1145 = extract<63:56>(v7825)
  t1146 = extract<55:48>(v7825)
  t1147 = extract<47:40>(v7825)
  t1148 = extract<39:32>(v7825)
  t1149 = extract<31:24>(v7824)
  t1150 = extract<23:16>(v7824)
  t1151 = extract<15:8>(v7824)
  t1152 = (v7711 & 0x1ffffff)
  t1153 = extract<31:24>(v7843)
  t1154 = extract<23:16>(v7843)
  t1155 = extract<15:8>(v7843)
  t1156 = extract<63:56>(v7861)
  t1157 = extract<55:48>(v7861)
  t1158 = extract<47:40>(v7861)
  t1159 = extract<39:32>(v7861)
  t1160 = extract<31:24>(v7860)
  t1161 = extract<23:16>(v7860)
  t1162 = extract<15:8>(v7860)
  t1163 = (v7169 - v7154)
  t1164 = extract<31:0>(v7896)
  t1165 = (v7802 + 0x3ef4e8)
  t1166 = (v7905 - extract<31:0>(v7896))
  t1167 = (v7916 - v7748)
  t1168 = extract<63:56>(v7943)
  t1169 = extract<55:48>(v7943)
  t1170 = extract<47:40>(v7943)
  t1171 = extract<39:32>(v7943)
  t1172 = extract<31:24>(v7943)
  t1173 = extract<23:16>(v7943)
  t1174 = extract<15:8>(v7943)
  t1175 = extract<31:0>(v5066)
  t1176 = extract<63:56>(v7997)
  t1177 = extract<55:48>(v7997)
  t1178 = extract<47:40>(v7997)
  t1179 = extract<39:32>(v7997)
  t1180 = (extract<31:0>(v8016) << 0xe)
  t1181 = (extract<31:0>(v8028) | v8018)
  t1182 = extract<63:56>(v8036)
  t1183 = extract<55:48>(v8036)
  t1184 = extract<47:40>(v8036)
  t1185 = extract<39:32>(v8036)
  t1186 = extract<31:24>(v8035)
  t1187 = extract<23:16>(v8035)
  t1188 = extract<15:8>(v8035)
  t1189 = (v7905 & 0x1ffffff)
  t1190 = extract<31:24>(v8056)
  t1191 = extract<23:16>(v8056)
  t1192 = extract<15:8>(v8056)
  t1193 = (v7925 & 0x1ffffff)
  t1194 = extract<31:24>(v8071)
  t1195 = extract<23:16>(v8071)
  t1196 = extract<15:8>(v8071)
  t1197 = extract<63:56>(v8098)
  t1198 = extract<55:48>(v8098)
  t1199 = extract<47:40>(v8098)
  t1200 = extract<39:32>(v8098)
  t1201 = (v3973 - v8119)
  t1202 = (v7205 & 0x1ffffff)
  t1203 = (extract<31:0>(v8170) & v7205)
  t1204 = (v8172 | extract<31:0>(v8142))
  t1205 = -(v7767)
  t1206 = (v7413 + v8207)
  t1207 = (v8210 & 0x1ffffff)
  t1208 = (extract<31:0>(v8233) & v8207)
  t1209 = (v8235 | extract<31:0>(v8205))
  t1210 = (v7824 - 0x3ef4e8)
  t1211 = (v7682 & 0x1ffffff)
  t1212 = (extract<31:0>(v8355) & concat(v7351, v7352, v7353, v7354))
  t1213 = (v8357 | extract<31:0>(v8339))
  t1214 = extract<31:0>(v8375)
  t1215 = (v8377 & 0x1ffffff)
  t1216 = (extract<31:0>(v8400) & extract<31:0>(v8375))
  t1217 = (v7775 - v7843)
  t1218 = (extract<31:0>(v8429) | v8402)
  t1219 = extract<31:24>(v8431)
  t1220 = extract<23:16>(v8431)
  t1221 = extract<15:8>(v8431)
  t1222 = (v7463 >> 0x18)
  t1223 = (v7988 + v8180)
  t1224 = extract<31:0>((v8496 + (v8514 * 0x2)))
  t1225 = (v7711 + v8548)
  t1226 = (v8551 & 0x1ffffff)
  t1227 = (extract<31:0>(v8574) & v8548)
  t1228 = (v7824 - v8056)
  t1229 = (extract<31:0>(v8601) | v8576)
  t1230 = (v7775 >> 0x18)
  t1231 = (v8686 + v8243)
  t1232 = extract<31:0>((v8679 + (v8722 * 0x2)))
  t1233 = (v7824 >> 0x18)
  t1234 = extract<31:0>((v8366 + v8757))
  t1235 = (v8759 + 0x192e)
  t1236 = extract<31:0>((v8750 + (v8763 * 0x2)))
  t1237 = (v7860 >> 0x18)
  t1238 = (v8180 + v7988)
  t1239 = (v8796 + v8243)
  t1240 = (v8805 + v8431)
  t1241 = extract<31:0>((v8777 + (v8849 * 0x2)))
  t1242 = (v8857 & v8771)
  t1243 = (v7748 + v8870)
  t1244 = -(v8873)
  t1245 = (v8882 & 0x1ffffff)
  t1246 = (extract<31:0>(v8907) & v8870)
  t1247 = (v8071 - v8056)
  t1248 = (extract<31:0>(v8934) | v8909)
  t1249 = (v8936 + v8860)
  t1250 = (v8953 + 0x192e)
  t1251 = (v8964 + v8035)
  t1252 = (v8973 + v8243)
  t1253 = (v8982 + v8365)
  t1254 = (v8999 + v8431)
  t1255 = (v9008 + v8603)
  t1256 = (v9033 - v8944)
  t1257 = extract<31:0>((v9142 + v9158))
  t1258 = (v9160 & 0x1ffffff)
  t1259 = (v9165 - 0xf6b087)
  t1260 = (extract<31:0>(v9175) + extract<31:0>(v9197))
  t1261 = extract<31:0>((v9200 + v9208))
  t1262 = (extract<31:0>(v9150) << 0xe)
  t1263 = (extract<31:0>(v9237) | v9229)
  t1264 = (v9210 & 0x1ffffff)
  t1265 = (v9199 & 0x1ffffff)
  t1266 = (extract<31:0>(v9274) & extract<31:0>(v9197))
  t1267 = (v9252 - 0xde859f)
  t1268 = (extract<31:0>(v9299) | v9276)
  t1269 = (v9244 + 0x1cd8)
  t1270 = (v9311 + v9301)
  t1271 = extract<63:56>(v9343)
  t1272 = extract<55:48>(v9343)
  t1273 = extract<47:40>(v9343)
  t1274 = extract<39:32>(v9343)
  t1275 = extract<31:24>(v9343)
  t1276 = extract<23:16>(v9343)
  t1277 = extract<15:8>(v9343)
  t1278 = extract<63:56>(v10755)
  t1279 = extract<55:48>(v10755)
  t1280 = extract<47:40>(v10755)
  t1281 = extract<39:32>(v10755)
  t1282 = extract<31:24>(v10755)
  t1283 = extract<23:16>(v10755)
  t1284 = extract<15:8>(v10755)
  t1285 = (v10796 - v10803)
  t1286 = (extract<31:0>(v10837) & extract<31:0>(v10709))
  t1287 = extract<63:56>(v10840)
  t1288 = extract<55:48>(v10840)
  t1289 = extract<47:40>(v10840)
  t1290 = extract<39:32>(v10840)
  t1291 = extract<31:24>(v10839)
  t1292 = extract<23:16>(v10839)
  t1293 = extract<15:8>(v10839)
  t1294 = extract<63:56>(v12302)
  t1295 = extract<55:48>(v12302)
  t1296 = extract<47:40>(v12302)
  t1297 = extract<39:32>(v12302)
  t1298 = extract<31:24>(v12302)
  t1299 = extract<23:16>(v12302)
  t1300 = extract<15:8>(v12302)
  t1301 = extract<63:56>(v13263)
  t1302 = extract<55:48>(v13263)
  t1303 = extract<47:40>(v13263)
  t1304 = extract<39:32>(v13263)
  t1305 = extract<31:24>(v13263)
  t1306 = extract<23:16>(v13263)
  t1307 = extract<15:8>(v13263)
  t1308 = extract<63:56>(v13595)
  t1309 = extract<55:48>(v13595)
  t1310 = extract<47:40>(v13595)
  t1311 = extract<39:32>(v13595)
  t1312 = extract<31:24>(v13595)
  t1313 = extract<23:16>(v13595)
  t1314 = extract<15:8>(v13595)
  t1315 = extract<63:56>(v12596)
  t1316 = extract<55:48>(v12596)
  t1317 = extract<47:40>(v12596)
  t1318 = extract<39:32>(v12596)
  t1319 = extract<31:24>(v12596)
  t1320 = extract<23:16>(v12596)
  t1321 = extract<15:8>(v12596)
  t1322 = extract<63:56>(v13382)
  t1323 = extract<55:48>(v13382)
  t1324 = extract<47:40>(v13382)
  t1325 = extract<39:32>(v13382)
  t1326 = extract<31:24>(v13382)
  t1327 = extract<23:16>(v13382)
  t1328 = extract<15:8>(v13382)
  t1329 = extract<63:56>(v13641)
  t1330 = extract<55:48>(v13641)
  t1331 = extract<47:40>(v13641)
  t1332 = extract<39:32>(v13641)
  t1333 = extract<31:24>(v13641)
  t1334 = extract<23:16>(v13641)
  t1335 = extract<15:8>(v13641)
  t1336 = extract<63:56>(v13744)
  t1337 = extract<55:48>(v13744)
  t1338 = extract<47:40>(v13744)
  t1339 = extract<39:32>(v13744)
  t1340 = extract<31:24>(v13744)
  t1341 = extract<23:16>(v13744)
  t1342 = extract<15:8>(v13744)
  t1343 = extract<31:0>(v13839)
  t1344 = (v13830 - v13821)
  t1345 = (extract<31:0>(v13839) + zext<?>(v13867))
  t1346 = (v13830 - v13882)
  t1347 = (v13873 - (v13857 + zext<?>(v13891)))
  t1348 = extract<63:56>(v13929)
  t1349 = extract<55:48>(v13929)
  t1350 = extract<47:40>(v13929)
  t1351 = extract<39:32>(v13929)
  t1352 = extract<31:24>(v13929)
  t1353 = extract<23:16>(v13929)
  t1354 = extract<15:8>(v13929)
  t1355 = extract<31:0>(v14003)
  t1356 = (v13985 - v14037)
  t1357 = (v14028 - (v14012 + zext<?>(v14046)))
  t1358 = extract<63:56>(v14134)
  t1359 = extract<55:48>(v14134)
  t1360 = extract<47:40>(v14134)
  t1361 = extract<39:32>(v14134)
  t1362 = extract<31:24>(v14134)
  t1363 = extract<23:16>(v14134)
  t1364 = extract<15:8>(v14134)
  t1365 = extract<63:56>(v14237)
  t1366 = extract<55:48>(v14237)
  t1367 = extract<47:40>(v14237)
  t1368 = extract<39:32>(v14237)
  t1369 = extract<31:24>(v14237)
  t1370 = extract<23:16>(v14237)
  t1371 = extract<15:8>(v14237)
  t1372 = extract<63:56>(v14408)
  t1373 = extract<55:48>(v14408)
  t1374 = extract<47:40>(v14408)
  t1375 = extract<39:32>(v14408)
  t1376 = extract<31:24>(v14408)
  t1377 = extract<23:16>(v14408)
  t1378 = extract<15:8>(v14408)
  t1379 = extract<63:56>(v14648)
  t1380 = extract<55:48>(v14648)
  t1381 = extract<47:40>(v14648)
  t1382 = extract<39:32>(v14648)
  t1383 = extract<31:24>(v14648)
  t1384 = extract<23:16>(v14648)
  t1385 = extract<15:8>(v14648)
  t1386 = extract<63:56>(v14748)
  t1387 = extract<55:48>(v14748)
  t1388 = extract<47:40>(v14748)
  t1389 = extract<39:32>(v14748)
  t1390 = extract<31:24>(v14748)
  t1391 = extract<23:16>(v14748)
  t1392 = extract<15:8>(v14748)
  t1393 = extract<63:56>(v14867)
  t1394 = extract<55:48>(v14867)
  t1395 = extract<47:40>(v14867)
  t1396 = extract<39:32>(v14867)
  t1397 = extract<31:24>(v14867)
  t1398 = extract<23:16>(v14867)
  t1399 = extract<15:8>(v14867)
  t1400 = extract<63:56>(v15255)
  t1401 = extract<55:48>(v15255)
  t1402 = extract<47:40>(v15255)
  t1403 = extract<39:32>(v15255)
  t1404 = extract<31:24>(v15255)
  t1405 = extract<23:16>(v15255)
  t1406 = extract<15:8>(v15255)
  t1407 = extract<63:56>(v15263)
  t1408 = extract<55:48>(v15263)
  t1409 = extract<47:40>(v15263)
  t1410 = extract<39:32>(v15263)
  t1411 = extract<31:24>(v15263)
  t1412 = extract<23:16>(v15263)
  t1413 = extract<15:8>(v15263)
  t1414 = extract<63:56>(v15295)
  t1415 = extract<55:48>(v15295)
  t1416 = extract<47:40>(v15295)
  t1417 = extract<39:32>(v15295)
  t1418 = extract<31:24>(v15295)
  t1419 = extract<23:16>(v15295)
  t1420 = extract<15:8>(v15295)
  t1421 = extract<63:56>(v15293)
  t1422 = extract<55:48>(v15293)
  t1423 = extract<47:40>(v15293)
  t1424 = extract<39:32>(v15293)
  t1425 = extract<31:24>(v15293)
  t1426 = extract<23:16>(v15293)
  t1427 = extract<15:8>(v15293)
  t1428 = extract<7:0>(v15441)
  t1429 = (0x2 * extract<7:0>(v15441))
  t1430 = (0x3 * extract<7:0>(v15441))
  t1431 = (0x4 * extract<7:0>(v15441))
  t1432 = (0x5 * extract<7:0>(v15441))
  t1433 = (0x6 * extract<7:0>(v15441))
  t1434 = (0x7 * extract<7:0>(v15441))
  t1435 = (0x8 * extract<7:0>(v15441))
  t1436 = (0x9 * extract<7:0>(v15441))
  t1437 = (0xa * extract<7:0>(v15441))
  t1438 = (0xb * extract<7:0>(v15441))
  t1439 = (0xc * extract<7:0>(v15441))
  t1440 = (0xd * extract<7:0>(v15441))
  t1441 = (0xe * extract<7:0>(v15441))
  t1442 = (0xf * extract<7:0>(v15441))
  t1443 = (0x10 * extract<7:0>(v15441))
  t1444 = (0x11 * extract<7:0>(v15441))
  t1445 = (0x12 * extract<7:0>(v15441))
  t1446 = (0x13 * extract<7:0>(v15441))
  t1447 = (0x14 * extract<7:0>(v15441))
  t1448 = (0x15 * extract<7:0>(v15441))
  t1449 = (0x16 * extract<7:0>(v15441))
  t1450 = (0x17 * extract<7:0>(v15441))
  t1451 = (0x18 * extract<7:0>(v15441))
  t1452 = (0x19 * extract<7:0>(v15441))
  t1453 = (0x1a * extract<7:0>(v15441))
  t1454 = (0x1b * extract<7:0>(v15441))
  t1455 = (0x1c * extract<7:0>(v15441))
  t1456 = (0x1d * extract<7:0>(v15441))
  t1457 = (0x1e * extract<7:0>(v15441))
  t1458 = (0x1f * extract<7:0>(v15441))
  t1459 = (0x20 * extract<7:0>(v15441))
  t1460 = (0x21 * extract<7:0>(v15441))
  t1461 = (0x22 * extract<7:0>(v15441))
  t1462 = (0x23 * extract<7:0>(v15441))
  t1463 = (0x24 * extract<7:0>(v15441))
  t1464 = (0x25 * extract<7:0>(v15441))
  t1465 = (0x26 * extract<7:0>(v15441))
  t1466 = (0x27 * extract<7:0>(v15441))
  t1467 = (0x28 * extract<7:0>(v15441))
  t1468 = (0x29 * extract<7:0>(v15441))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14171f6fd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d7e234: mov rbp, rsp
    rbp = v2770;

    // 0x141d7e23e: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141d7e246: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141d7e262: mov rsi, rcx
    rsi = v2805;

    // 0x141d7e265: mov r10, rcx
    r10 = v2805;

    // 0x141d7e279: mov rcx, rsi
    rcx = v2811;

    // 0x141d7e2b9: mov r9, rsi
    r9 = v2908;

    // 0x141d7e2dd: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x141d7e30d: or rsi, r9
    rsi = v2910;

    // 0x141d7e310: imul rax, rsi
    rax = v2853;

    // 0x141d7e31a: mov r14, r11
    r14 = v3026;

    // 0x141d7e324: mov rax, r10
    rax = v2809;

    // 0x141d7e327: sub rax, r8
    rax = t1;

    // 0x141d7e32a: mov rcx, rsi
    rcx = v3007;

    // 0x141d7e32d: mov r11, rsi
    r11 = v3007;

    // 0x141d7e337: imul rcx, rax
    rcx = v3049;

    // 0x141d7e34f: sub rax, rcx
    rax = t2;

    // 0x141d7e35c: add rdx, rax
    rdx = t3;

    // 0x141d7e35f: mov r10, rdx
    r10 = v3106;

    // 0x141d7e36f: mov r15, rax
    r15 = v3118;

    // 0x141d7e379: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x141d7e381: mov rcx, r8
    rcx = v3139;

    // 0x141d7e384: shr rcx, 0x25
    rcx = t4;

    // 0x141d7e388: mov r9, rcx
    r9 = v3143;

    // 0x141d7e392: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141d7e39d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141d7e3a9: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141d7e3c1: mov r13, qword ptr [r12 + 0x50]
    r13 = v2054;

    // 0x141d7e3c6: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141d7e3d5: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141d7e3e4: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141d7e3f3: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141d7e3fb: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141d7e428: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141d7e437: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x141d7e43f: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141d7e45c: mov rcx, rsi
    rcx = v3327;

    // 0x141d7e463: mov r9, rsi
    r9 = v3327;

    // 0x141d7e46a: mov rax, r8
    rax = v3139;

    // 0x141d7e478: add rsi, rcx
    rsi = v3331;

    // 0x141d7e47b: imul r10, r11
    r10 = v3114;

    // 0x141d7e492: mov ecx, edi
    rcx = t5;

    // 0x141d7e494: and ecx, ebx
    rcx = t6;

    // 0x141d7e4aa: lea r11d, [rdi + rdx]
    r11 = t7;

    // 0x141d7e4ae: mov edx, r11d
    rdx = t7;

    // 0x141d7e4b1: and edx, ebx
    rdx = t8;

    // 0x141d7e4b6: mov ecx, r13d
    rcx = t9;

    // 0x141d7e4b9: and ecx, ebx
    rcx = t10;

    // 0x141d7e4be: mov r8, qword ptr [rbp - 0x120]
    r8 = v2953;

    // 0x141d7e4c5: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3072;

    // 0x141d7e4d0: lea rcx, [r15 + r8]
    rcx = t11;

    // 0x141d7e4ec: mov rdi, rdx
    rdi = v3484;

    // 0x141d7e502: mov r8, rax
    r8 = v3344;

    // 0x141d7e505: and r8, rdx
    r8 = t12;

    // 0x141d7e50f: mov rax, r9
    rax = v3546;

    // 0x141d7e51c: mov r9, rsi
    r9 = v3361;

    // 0x141d7e527: add r9, rax
    r9 = v3575;

    // 0x141d7e53e: and ebx, r13d
    rbx = t13;

    // 0x141d7e541: add ebx, ebx
    rbx = t14;

    // 0x141d7e54a: mov edx, r11d
    rdx = t7;

    // 0x141d7e54d: mov rsi, rdi
    rsi = v3527;

    // 0x141d7e550: sub edx, esi
    rdx = t7;

    // 0x141d7e552: mov r12d, edx
    r12 = t7;

    // 0x141d7e555: sub edx, r15d
    rdx = t7;

    // 0x141d7e558: lea eax, [rdx + r13*2]
    rax = t15;

    // 0x141d7e55c: add eax, r9d
    rax = t15;

    // 0x141d7e55f: sub eax, ebx
    rax = t16;

    // 0x141d7e561: lea edi, [r11 + r13]
    rdi = t17;

    // 0x141d7e565: mov r8, r13
    r8 = v3215;

    // 0x141d7e568: sub edi, esi
    rdi = t17;

    // 0x141d7e56e: sub edi, r15d
    rdi = t17;

    // 0x141d7e575: add edi, r9d
    rdi = t17;

    // 0x141d7e578: add edi, 0x7842bf
    rdi = t18;

    // 0x141d7e57e: sub edi, ebx
    rdi = t19;

    // 0x141d7e580: mov r11d, edi
    r11 = t19;

    // 0x141d7e583: and edi, r8d
    rdi = t20;

    // 0x141d7e586: add edi, edi
    rdi = t21;

    // 0x141d7e58e: add eax, r10d
    rax = t22;

    // 0x141d7e591: mov r13d, eax
    r13 = t22;

    // 0x141d7e594: sub eax, edi
    rax = t23;

    // 0x141d7e596: mov r10, rax
    r10 = v3812;

    // 0x141d7e5a9: and r12d, eax
    r12 = t24;

    // 0x141d7e5ac: and r11d, eax
    r11 = t25;

    // 0x141d7e5b3: and r13d, eax
    r13 = t26;

    // 0x141d7e5ba: and r10d, eax
    r10 = t27;

    // 0x141d7e5c7: mov rax, qword ptr [rbp - 0x98]
    rax = v3256;

    // 0x141d7e5e6: mov rax, qword ptr [rbp - 0xa0]
    rax = v3310;

    // 0x141d7e5ed: shr rax, 0x19
    rax = t28;

    // 0x141d7e5f8: mov r10d, eax
    r10 = t29;

    // 0x141d7e5fb: and r10d, r11d
    r10 = t30;

    // 0x141d7e605: mov rax, r8
    rax = v3713;

    // 0x141d7e608: shr rax, 0x19
    rax = t31;

    // 0x141d7e610: and eax, r11d
    rax = t32;

    // 0x141d7e62b: mov esi, dword ptr [rbp - 0x18]
    rsi = t8;

    // 0x141d7e640: seta al
    rax = t33;

    // 0x141d7e663: and edx, r11d
    rdx = t34;

    // 0x141d7e66a: seta al
    rax = t35;

    // 0x141d7e678: mov r13, r9
    r13 = v3607;

    // 0x141d7e68d: mov r10, qword ptr [rbp - 0x78]
    r10 = v3833;

    // 0x141d7e697: mov r15, rax
    r15 = v4258;

    // 0x141d7e69a: mov rsi, r8
    rsi = v3713;

    // 0x141d7e6a4: lea ecx, [r9 + r8]
    rcx = t36;

    // 0x141d7e6a8: add ecx, 0x7842bf
    rcx = t37;

    // 0x141d7e6ae: mov edi, ecx
    rdi = t37;

    // 0x141d7e6b0: and edi, r11d
    rdi = t38;

    // 0x141d7e6b6: mov edx, dword ptr [rbp - 0x38]
    rdx = t10;

    // 0x141d7e6bb: seta r9b
    r9 = t39;

    // 0x141d7e6c4: seta al
    rax = t40;

    // 0x141d7e6cd: sub ecx, ebx
    rcx = t41;

    // 0x141d7e6cf: and ecx, r11d
    rcx = t42;

    // 0x141d7e6d8: seta r14b
    r14 = t43;

    // 0x141d7e6e3: shr rsi, 0x18
    rsi = t44;

    // 0x141d7e6e7: mov r8, rsi
    r8 = v4385;

    // 0x141d7e6ee: mov rsi, r10
    rsi = v4248;

    // 0x141d7e71f: and eax, r8d
    rax = t45;

    // 0x141d7e72a: seta r11b
    r11 = t46;

    // 0x141d7e72e: mov r10, qword ptr [rbp - 0x90]
    r10 = v3952;

    // 0x141d7e735: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3916;

    // 0x141d7e73c: lea eax, [r10 + rdx]
    rax = t47;

    // 0x141d7e744: mov r12, qword ptr [rbp - 0x70]
    r12 = v3990;

    // 0x141d7e748: lea ebx, [rax + r12*2]
    rbx = t48;

    // 0x141d7e74c: mov r8, qword ptr [rbp - 0x138]
    r8 = v4076;

    // 0x141d7e753: add ebx, r8d
    rbx = t48;

    // 0x141d7e756: sub ebx, dword ptr [rbp - 0x20]
    rbx = t48;

    // 0x141d7e759: sub ebx, dword ptr [rbp - 0x10]
    rbx = t48;

    // 0x141d7e75c: mov edi, dword ptr [rbp - 0x24]
    rdi = t49;

    // 0x141d7e75f: add ebx, edi
    rbx = t50;

    // 0x141d7e761: sub ebx, dword ptr [rbp - 0x18]
    rbx = t50;

    // 0x141d7e764: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4129;

    // 0x141d7e76b: sub ebx, ecx
    rbx = t50;

    // 0x141d7e76d: mov rax, qword ptr [rbp - 0xa8]
    rax = v4192;

    // 0x141d7e774: add ebx, eax
    rbx = t51;

    // 0x141d7e776: add ebx, r13d
    rbx = t51;

    // 0x141d7e779: add ebx, r15d
    rbx = t51;

    // 0x141d7e783: add ebx, r9d
    rbx = t52;

    // 0x141d7e786: add ebx, r14d
    rbx = t53;

    // 0x141d7e789: add ebx, dword ptr [rbp - 0xb0]
    rbx = t54;

    // 0x141d7e78f: sub ebx, r11d
    rbx = t55;

    // 0x141d7e792: mov r15d, r11d
    r15 = t56;

    // 0x141d7e79c: mov r11d, dword ptr [rbp - 0x38]
    r11 = t45;

    // 0x141d7e7a0: sub ebx, r11d
    rbx = t57;

    // 0x141d7e7a5: mov r14, qword ptr [rbp - 8]
    r14 = v3894;

    // 0x141d7e7ad: seta sil
    rsi = t58;

    // 0x141d7e7b4: lea esi, [rdx + r12]
    rsi = t59;

    // 0x141d7e7b8: add esi, r10d
    rsi = t60;

    // 0x141d7e7bb: add esi, r8d
    rsi = t60;

    // 0x141d7e7be: mov r12, qword ptr [rbp - 0x20]
    r12 = v4023;

    // 0x141d7e7c2: sub esi, r12d
    rsi = t60;

    // 0x141d7e7c5: sub esi, dword ptr [rbp - 0x10]
    rsi = t60;

    // 0x141d7e7c8: add esi, edi
    rsi = t61;

    // 0x141d7e7ca: sub esi, dword ptr [rbp - 0x18]
    rsi = t61;

    // 0x141d7e7cd: sub esi, ecx
    rsi = t61;

    // 0x141d7e7cf: add esi, eax
    rsi = t62;

    // 0x141d7e7d1: add esi, r13d
    rsi = t62;

    // 0x141d7e7d4: add esi, dword ptr [rbp - 0x140]
    rsi = t62;

    // 0x141d7e7da: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3860;

    // 0x141d7e7de: shr edi, 0x18
    rdi = t63;

    // 0x141d7e7e1: add esi, r9d
    rsi = t64;

    // 0x141d7e7e4: add r11d, r15d
    r11 = t65;

    // 0x141d7e7ec: sub eax, r11d
    rax = t66;

    // 0x141d7e7f9: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4372;

    // 0x141d7e800: lea edx, [rsi + rcx]
    rdx = t67;

    // 0x141d7e803: add edx, eax
    rdx = t68;

    // 0x141d7e805: lea ecx, [rdi + rdx*2]
    rcx = t69;

    // 0x141d7e808: and ecx, dword ptr [rbp - 0x80]
    rcx = t70;

    // 0x141d7e816: add ebx, eax
    rbx = t71;

    // 0x141d7e818: mov edi, ebx
    rdi = t71;

    // 0x141d7e81a: sub ebx, dword ptr [rbp - 0x78]
    rbx = t72;

    // 0x141d7e81d: sub ebx, ecx
    rbx = t73;

    // 0x141d7e81f: mov r9d, ebx
    r9 = t73;

    // 0x141d7e822: shl rbx, 0x19
    rbx = t74;

    // 0x141d7e826: or r14, rbx
    r14 = t75;

    // 0x141d7e82d: mov rax, qword ptr [rbp - 0x88]
    rax = v3615;

    // 0x141d7e837: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3607;

    // 0x141d7e845: neg r11d
    r11 = t76;

    // 0x141d7e854: and edx, eax
    rdx = t77;

    // 0x141d7e85d: and edi, eax
    rdi = t78;

    // 0x141d7e865: and r9d, eax
    r9 = t79;

    // 0x141d7e875: mov rax, qword ptr [rbp - 0x98]
    rax = v3256;

    // 0x141d7e887: mov rax, qword ptr [rbp - 0xa0]
    rax = v3310;

    // 0x141d7e88e: shr rax, 0x32
    rax = t80;

    // 0x141d7e896: mov rax, qword ptr [rbp - 0x60]
    rax = v3670;

    // 0x141d7e8a2: mov rax, qword ptr [rbp - 0x68]
    rax = v3499;

    // 0x141d7e8ae: mov rax, qword ptr [rbp - 0xb8]
    rax = v3713;

    // 0x141d7e8b5: shr rax, 0x32
    rax = t81;

    // 0x141d7e8c0: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4513;

    // 0x141d7e8c4: lea edx, [r8 + rcx]
    rdx = t47;

    // 0x141d7e8c8: mov eax, edx
    rax = t47;

    // 0x141d7e8ca: and eax, r9d
    rax = t82;

    // 0x141d7e8d5: seta dil
    rdi = t83;

    // 0x141d7e8d9: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3916;

    // 0x141d7e8f2: or eax, edi
    rax = t84;

    // 0x141d7e8fa: sub ecx, r12d
    rcx = t47;

    // 0x141d7e8fd: add ecx, r8d
    rcx = t47;

    // 0x141d7e900: mov eax, dword ptr [rbp - 0x24]
    rax = t85;

    // 0x141d7e903: add ecx, eax
    rcx = t86;

    // 0x141d7e905: mov r13, qword ptr [rbp - 0x18]
    r13 = v4156;

    // 0x141d7e909: sub ecx, r13d
    rcx = t86;

    // 0x141d7e90c: mov ebx, ecx
    rbx = t86;

    // 0x141d7e90e: and ebx, r9d
    rbx = t87;

    // 0x141d7e91f: seta r10b
    r10 = t88;

    // 0x141d7e923: add edx, eax
    rdx = t89;

    // 0x141d7e92d: sete bl
    rbx = t90;

    // 0x141d7e930: and ebx, eax
    rbx = t91;

    // 0x141d7e932: or ebx, r10d
    rbx = t92;

    // 0x141d7e938: mov rax, qword ptr [rbp - 0x10]
    rax = v4041;

    // 0x141d7e93c: mov r11, qword ptr [rbp - 0xd0]
    r11 = v4129;

    // 0x141d7e95d: mov rbx, r11
    rbx = v5355;

    // 0x141d7e98a: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4192;

    // 0x141d7e991: lea edi, [r11 + rcx]
    rdi = t93;

    // 0x141d7e995: sub ecx, eax
    rcx = t86;

    // 0x141d7e997: sub ecx, ebx
    rcx = t86;

    // 0x141d7e999: add ecx, r11d
    rcx = t94;

    // 0x141d7e99c: mov rax, r11
    rax = v5456;

    // 0x141d7e99f: mov r11d, ecx
    r11 = t94;

    // 0x141d7e9a2: and r11d, r9d
    r11 = t95;

    // 0x141d7e9ab: seta r13b
    r13 = t96;

    // 0x141d7e9b7: sete dl
    rdx = t97;

    // 0x141d7e9ba: and edx, eax
    rdx = t98;

    // 0x141d7e9bc: or edx, r13d
    rdx = t99;

    // 0x141d7e9bf: mov r13d, edx
    r13 = t99;

    // 0x141d7e9c4: mov rbx, qword ptr [rbp - 0x1e0]
    rbx = v4448;

    // 0x141d7e9d4: mov r10, rax
    r10 = v5566;

    // 0x141d7e9de: mov r9, qword ptr [rbp - 0x1e8]
    r9 = v4425;

    // 0x141d7e9e5: mov r8, qword ptr [rbp - 0x1c8]
    r8 = v4314;

    // 0x141d7e9ec: lea edx, [r8 + r9]
    rdx = t100;

    // 0x141d7e9f5: and edx, eax
    rdx = t101;

    // 0x141d7ea08: sete dil
    rdi = t102;

    // 0x141d7ea0c: and edi, r8d
    rdi = t103;

    // 0x141d7ea0f: add r8d, dword ptr [rbp - 0x70]
    r8 = t104;

    // 0x141d7ea13: add r8d, r9d
    r8 = t104;

    // 0x141d7ea1b: add edx, r8d
    rdx = t105;

    // 0x141d7ea1e: and edx, eax
    rdx = t106;

    // 0x141d7ea22: mov r12d, dword ptr [rbp - 0x148]
    r12 = t32;

    // 0x141d7ea2c: seta al
    rax = t107;

    // 0x141d7ea2f: or eax, edi
    rax = t108;

    // 0x141d7ea37: mov rax, qword ptr [rbp - 0x30]
    rax = v4957;

    // 0x141d7ea48: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3713;

    // 0x141d7ea4f: shr r9, 0x31
    r9 = t109;

    // 0x141d7ea6c: and edi, r9d
    rdi = t110;

    // 0x141d7ea72: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4372;

    // 0x141d7ea79: add ecx, r9d
    rcx = t111;

    // 0x141d7ea84: sete al
    rax = t112;

    // 0x141d7ea87: add r8d, dword ptr [rbp - 0x194]
    r8 = t113;

    // 0x141d7ea8e: and eax, r9d
    rax = t114;

    // 0x141d7ea96: and r8d, ecx
    r8 = t115;

    // 0x141d7ea9b: mov r10, qword ptr [rbp - 0x1d0]
    r10 = v4994;

    // 0x141d7eaa5: seta dil
    rdi = t116;

    // 0x141d7eaa9: or edi, eax
    rdi = t117;

    // 0x141d7eab3: seta al
    rax = t118;

    // 0x141d7eac2: sete bl
    rbx = t119;

    // 0x141d7eac5: and ebx, dword ptr [rbp - 0x198]
    rbx = t120;

    // 0x141d7eacb: or ebx, eax
    rbx = t121;

    // 0x141d7eacf: mov edi, dword ptr [rbp - 0x190]
    rdi = t78;

    // 0x141d7ead8: seta al
    rax = t122;

    // 0x141d7eadb: sub esi, dword ptr [rbp - 0x38]
    rsi = t123;

    // 0x141d7eade: mov edx, dword ptr [rbp - 0xb0]
    rdx = t124;

    // 0x141d7eae4: add r9d, edx
    r9 = t125;

    // 0x141d7eae7: add r9d, esi
    r9 = t126;

    // 0x141d7eaea: and r9d, ecx
    r9 = t127;

    // 0x141d7eaf2: sete cl
    rcx = t128;

    // 0x141d7eaf5: and ecx, edx
    rcx = t129;

    // 0x141d7eaf7: or ecx, eax
    rcx = t130;

    // 0x141d7eaf9: mov edx, dword ptr [rbp - 0x78]
    rdx = t131;

    // 0x141d7eafc: mov eax, dword ptr [rbp - 0x140]
    rax = t70;

    // 0x141d7eb02: add eax, edx
    rax = t132;

    // 0x141d7eb04: neg eax
    rax = t133;

    // 0x141d7eb06: mov esi, eax
    rsi = t133;

    // 0x141d7eb10: sete al
    rax = t134;

    // 0x141d7eb13: and eax, edx
    rax = t135;

    // 0x141d7eb1d: seta sil
    rsi = t136;

    // 0x141d7eb21: or esi, eax
    rsi = t137;

    // 0x141d7eb23: mov r12, r10
    r12 = v5835;

    // 0x141d7eb26: shr r12d, 0x18
    r12 = t138;

    // 0x141d7eb2a: mov r8, qword ptr [rbp - 0x88]
    r8 = v5046;

    // 0x141d7eb31: mov r9, qword ptr [rbp - 0x1d8]
    r9 = v5126;

    // 0x141d7eb38: lea r15d, [r9 + r8]
    r15 = t139;

    // 0x141d7eb3c: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5066;

    // 0x141d7eb40: add r15d, edx
    r15 = t140;

    // 0x141d7eb43: mov rax, qword ptr [rbp - 0x48]
    rax = v5086;

    // 0x141d7eb47: sub r15d, eax
    r15 = t140;

    // 0x141d7eb4a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5106;

    // 0x141d7eb4e: sub r15d, edi
    r15 = t140;

    // 0x141d7eb51: mov r10d, dword ptr [rbp - 0xc8]
    r10 = t84;

    // 0x141d7eb58: add r15d, r10d
    r15 = t141;

    // 0x141d7eb5b: add r15d, r11d
    r15 = t142;

    // 0x141d7eb5e: mov r11d, dword ptr [rbp - 0x24]
    r11 = t92;

    // 0x141d7eb62: add r15d, r11d
    r15 = t143;

    // 0x141d7eb65: sub r15d, r14d
    r15 = t143;

    // 0x141d7eb6f: sub r15d, r14d
    r15 = t143;

    // 0x141d7eb72: add r15d, r13d
    r15 = t144;

    // 0x141d7eb75: add r15d, dword ptr [rbp - 0xa8]
    r15 = t144;

    // 0x141d7eb7c: add r15d, dword ptr [rbp - 0x18]
    r15 = t145;

    // 0x141d7eb80: sub r15d, dword ptr [rbp - 0x30]
    r15 = t146;

    // 0x141d7eb84: add r15d, dword ptr [rbp - 0x70]
    r15 = t147;

    // 0x141d7eb88: sub r15d, ebx
    r15 = t148;

    // 0x141d7eb8b: lea r15d, [r12 + r15*2]
    r15 = t149;

    // 0x141d7eb8f: and r15d, dword ptr [rbp - 0xd0]
    r15 = t150;

    // 0x141d7eb96: add r15d, esi
    r15 = t151;

    // 0x141d7eb99: lea esi, [r8 + r9*2]
    rsi = t152;

    // 0x141d7eb9d: add esi, edx
    rsi = t153;

    // 0x141d7eb9f: sub esi, eax
    rsi = t153;

    // 0x141d7eba1: sub esi, edi
    rsi = t153;

    // 0x141d7eba3: add esi, r10d
    rsi = t154;

    // 0x141d7eba6: add esi, dword ptr [rbp - 0xbc]
    rsi = t155;

    // 0x141d7ebac: add esi, r11d
    rsi = t156;

    // 0x141d7ebaf: sub esi, dword ptr [rbp - 0x184]
    rsi = t156;

    // 0x141d7ebb5: sub esi, r14d
    rsi = t156;

    // 0x141d7ebb8: add esi, r13d
    rsi = t157;

    // 0x141d7ebbb: add esi, dword ptr [rbp - 0xa8]
    rsi = t157;

    // 0x141d7ebc1: add esi, dword ptr [rbp - 0x18]
    rsi = t158;

    // 0x141d7ebc4: sub esi, dword ptr [rbp - 0x30]
    rsi = t159;

    // 0x141d7ebc7: add esi, dword ptr [rbp - 0x70]
    rsi = t160;

    // 0x141d7ebca: sub esi, ebx
    rsi = t161;

    // 0x141d7ebcc: add esi, ecx
    rsi = t162;

    // 0x141d7ebce: sub esi, r15d
    rsi = t163;

    // 0x141d7ebd1: shl rsi, 0x32
    rsi = t164;

    // 0x141d7ebdf: mov rax, qword ptr [rbp - 8]
    rax = v4921;

    // 0x141d7ebe3: and rax, r11
    rax = t165;

    // 0x141d7ebe6: or rax, rsi
    rax = t166;

    // 0x141d7ebe9: mov rsi, rax
    rsi = v6405;

    // 0x141d7ebec: shr rax, 0x25
    rax = t167;

    // 0x141d7ebfa: mov r8, rax
    r8 = v6414;

    // 0x141d7ebfd: mul rcx
    rax = t168;
    rdx = t169;

    // 0x141d7ec00: mov rdi, rax
    rdi = v6425;

    // 0x141d7ec03: imul rcx, r8, 0x119
    rcx = t170;

    // 0x141d7ec0a: add rcx, rdx
    rcx = t171;

    // 0x141d7ec17: and rsi, r9
    rsi = t172;

    // 0x141d7ec24: mov rax, rsi
    rax = v6446;

    // 0x141d7ec27: mul rdx
    rax = t173;
    rdx = t174;

    // 0x141d7ec2a: add rax, rdi
    rax = t175;

    // 0x141d7ec2d: adc rdx, rcx
    rdx = t176;

    // 0x141d7ec36: lea ecx, [rax + r8]
    rcx = t177;

    // 0x141d7ec40: and ecx, r14d
    rcx = t178;

    // 0x141d7ec43: mov rdi, rax
    rdi = v6462;

    // 0x141d7ec46: shr rdi, 0x19
    rdi = t179;

    // 0x141d7ec4f: setb sil
    rsi = t180;

    // 0x141d7ec53: add edi, esi
    rdi = t181;

    // 0x141d7ec5b: add r8d, edi
    r8 = t182;

    // 0x141d7ec64: mov ebx, r8d
    rbx = t182;

    // 0x141d7ec67: shl r8, 0x19
    r8 = t183;

    // 0x141d7ec6b: or rcx, r8
    rcx = t184;

    // 0x141d7ec6e: shl edx, 0xe
    rdx = t185;

    // 0x141d7ec71: shr rax, 0x32
    rax = t186;

    // 0x141d7ec75: or eax, edx
    rax = t187;

    // 0x141d7ec77: and ebx, r14d
    rbx = t188;

    // 0x141d7ec82: sete dl
    rdx = t189;

    // 0x141d7ec85: and edx, esi
    rdx = t190;

    // 0x141d7ec8c: setb sil
    rsi = t191;

    // 0x141d7ec90: or esi, edx
    rsi = t192;

    // 0x141d7ec97: add eax, edx
    rax = t193;

    // 0x141d7ec99: add eax, esi
    rax = t194;

    // 0x141d7ec9b: shl rax, 0x32
    rax = t195;

    // 0x141d7ec9f: and rcx, r11
    rcx = t196;

    // 0x141d7eca2: or rcx, rax
    rcx = t197;

    // 0x141d7ecaf: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3026;

    // 0x141d7eccb: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2811;

    // 0x141d7ece2: imul rax, qword ptr [rbp - 0x118]
    rax = v6714;

    // 0x141d7ecf8: mov rax, qword ptr [rbp - 0x68]
    rax = v3499;

    // 0x141d7ecfe: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3310;

    // 0x141d7ed0a: mov r15, qword ptr [rbp - 0x60]
    r15 = v3670;

    // 0x141d7ed0e: mov r12, qword ptr [rbp - 0x150]
    r12 = v3443;

    // 0x141d7ed15: add r12d, r15d
    r12 = t7;

    // 0x141d7ed18: add r12d, eax
    r12 = t7;

    // 0x141d7ed1b: mov r11, rax
    r11 = v6753;

    // 0x141d7ed1e: sub r12d, ebx
    r12 = t7;

    // 0x141d7ed2b: mov rdi, qword ptr [rax + rdx]
    rdi = v6671;

    // 0x141d7ed2f: mov rax, rdi
    rax = v6806;

    // 0x141d7ed32: and rax, r9
    rax = t198;

    // 0x141d7ed35: mul qword ptr [rbp - 0x158]
    rax = t199;
    rdx = t200;

    // 0x141d7ed3c: mov rsi, rax
    rsi = v6817;

    // 0x141d7ed3f: mov rcx, rdx
    rcx = v6818;

    // 0x141d7ed42: mov rax, rdi
    rax = v6806;

    // 0x141d7ed45: shr rax, 0x25
    rax = t201;

    // 0x141d7ed49: mul qword ptr [rbp - 0x168]
    rax = t202;
    rdx = t203;

    // 0x141d7ed50: mov r8, rdx
    r8 = v6836;

    // 0x141d7ed53: mov r9, rax
    r9 = v6835;

    // 0x141d7ed56: mov rax, rdi
    rax = v6806;

    // 0x141d7ed59: mul qword ptr [rbp - 0x170]
    rax = t204;
    rdx = t205;

    // 0x141d7ed60: add rax, r9
    rax = t206;

    // 0x141d7ed63: adc rdx, r8
    rdx = t207;

    // 0x141d7ed6b: shl rax, 0x25
    rax = t208;

    // 0x141d7ed6f: add rax, rsi
    rax = t209;

    // 0x141d7ed72: mov rsi, rax
    rsi = v6881;

    // 0x141d7ed75: adc rdx, rcx
    rdx = t210;

    // 0x141d7ed7f: lea eax, [r10 + r11]
    rax = t211;

    // 0x141d7ed83: mov r13d, eax
    r13 = t211;

    // 0x141d7ed86: sub eax, ebx
    rax = t211;

    // 0x141d7ed88: mov ecx, eax
    rcx = t211;

    // 0x141d7ed8a: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3256;

    // 0x141d7ed95: mov r14d, eax
    r14 = t211;

    // 0x141d7ed98: add eax, edx
    rax = t211;

    // 0x141d7ed9a: mov edx, eax
    rdx = t211;

    // 0x141d7ed9c: sub eax, ecx
    rax = t211;

    // 0x141d7ed9e: mov r8, r12
    r8 = v6796;

    // 0x141d7eda1: sub r8d, ecx
    r8 = t7;

    // 0x141d7eda4: mov r9d, eax
    r9 = t211;

    // 0x141d7edb0: lea r15d, [r8 + rsi]
    r15 = t212;

    // 0x141d7edb4: sub r15d, eax
    r15 = t212;

    // 0x141d7edb7: mov r12d, r8d
    r12 = t7;

    // 0x141d7edba: sub r8d, eax
    r8 = t7;

    // 0x141d7edc2: lea r11d, [rsi + rcx]
    r11 = t213;

    // 0x141d7edc6: mov esi, r8d
    rsi = t7;

    // 0x141d7edc9: and r8d, r11d
    r8 = t214;

    // 0x141d7edcc: add r8d, r8d
    r8 = t215;

    // 0x141d7edcf: mov rbx, r8
    rbx = v7037;

    // 0x141d7edd2: add r15d, ecx
    r15 = t216;

    // 0x141d7eddb: mov edi, r15d
    rdi = t216;

    // 0x141d7edde: sub r15d, ebx
    r15 = t217;

    // 0x141d7ede1: mov rax, r10
    rax = v6757;

    // 0x141d7ede4: shr rax, 0x18
    rax = t218;

    // 0x141d7ede8: mov r10, qword ptr [rbp - 0x68]
    r10 = v3499;

    // 0x141d7edf3: mov rbx, rax
    rbx = v7087;

    // 0x141d7edfb: and r13d, ecx
    r13 = t219;

    // 0x141d7edfe: and r14d, ecx
    r14 = t220;

    // 0x141d7ee01: and edx, ecx
    rdx = t221;

    // 0x141d7ee03: and r9d, ecx
    r9 = t222;

    // 0x141d7ee06: and r12d, ecx
    r12 = t223;

    // 0x141d7ee09: and esi, ecx
    rsi = t224;

    // 0x141d7ee0b: and r11d, ecx
    r11 = t225;

    // 0x141d7ee0e: and edi, ecx
    rdi = t226;

    // 0x141d7ee16: and r15d, ecx
    r15 = t227;

    // 0x141d7ee23: seta al
    rax = t228;

    // 0x141d7ee26: mov r10d, eax
    r10 = t229;

    // 0x141d7ee31: seta dil
    rdi = t230;

    // 0x141d7ee38: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4513;

    // 0x141d7ee3c: mov rax, qword ptr [rbp - 0x10]
    rax = v4041;

    // 0x141d7ee40: add ecx, eax
    rcx = t47;

    // 0x141d7ee42: sub ecx, ebx
    rcx = t47;

    // 0x141d7ee4b: add ecx, r10d
    rcx = t231;

    // 0x141d7ee4e: mov r15d, r10d
    r15 = t229;

    // 0x141d7ee58: add ecx, edi
    rcx = t232;

    // 0x141d7ee5a: mov rdi, rcx
    rdi = v7282;

    // 0x141d7ee5d: mov rcx, qword ptr [rbp - 8]
    rcx = v6889;

    // 0x141d7ee61: shr rcx, 0x19
    rcx = t233;

    // 0x141d7ee78: setb cl
    rcx = t234;

    // 0x141d7ee84: seta cl
    rcx = t235;

    // 0x141d7ee8b: mov r13, qword ptr [rbp - 0x98]
    r13 = v3256;

    // 0x141d7ee96: shr r14d, 0x18
    r14 = t236;

    // 0x141d7ee9a: mov r8, qword ptr [rbp - 0x90]
    r8 = v3952;

    // 0x141d7eea1: add r8d, eax
    r8 = t237;

    // 0x141d7eea4: add r8d, r15d
    r8 = t238;

    // 0x141d7eeae: sub r8d, ebx
    r8 = t238;

    // 0x141d7eeb1: sub r8d, r10d
    r8 = t238;

    // 0x141d7eeb4: lea r14d, [r14 + r8*2]
    r14 = t239;

    // 0x141d7eebb: mov eax, r8d
    rax = t238;

    // 0x141d7eec3: and eax, ecx
    rax = t240;

    // 0x141d7eedc: mov rdx, rsi
    rdx = v7139;

    // 0x141d7eef2: mov rbx, r11
    rbx = v7147;

    // 0x141d7eef5: seta r15b
    r15 = t241;

    // 0x141d7ef00: mov r11, qword ptr [rbp - 0x60]
    r11 = v3670;

    // 0x141d7ef08: shr r9d, 0x18
    r9 = t242;

    // 0x141d7ef0c: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4023;

    // 0x141d7ef10: lea r12d, [rdi + rsi]
    r12 = t232;

    // 0x141d7ef1b: sub edi, r10d
    rdi = t232;

    // 0x141d7ef27: sub edi, r14d
    rdi = t232;

    // 0x141d7ef31: lea r14d, [r9 + rdi*2]
    r14 = t243;

    // 0x141d7ef38: sub r12d, eax
    r12 = t232;

    // 0x141d7ef3b: sub r12d, r10d
    r12 = t232;

    // 0x141d7ef3e: mov r10, qword ptr [rbp - 0x58]
    r10 = v7294;

    // 0x141d7ef42: mov rax, qword ptr [rbp - 0x30]
    rax = v7344;

    // 0x141d7ef46: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7372;

    // 0x141d7ef4a: lea r9d, [rax + rsi]
    r9 = t244;

    // 0x141d7ef4e: add r9d, r12d
    r9 = t245;

    // 0x141d7ef51: add r9d, r10d
    r9 = t246;

    // 0x141d7ef54: shr ebx, 0x18
    rbx = t247;

    // 0x141d7ef57: add r10d, eax
    r10 = t248;

    // 0x141d7ef5a: lea eax, [rbx + r10*2]
    rax = t249;

    // 0x141d7ef5e: add eax, 0x7de9d0
    rax = t250;

    // 0x141d7ef63: shr edx, 0x18
    rdx = t251;

    // 0x141d7ef66: add r12d, esi
    r12 = t252;

    // 0x141d7ef69: mov ecx, r12d
    rcx = t252;

    // 0x141d7ef73: sub r12d, r13d
    r12 = t252;

    // 0x141d7ef76: sub r12d, r14d
    r12 = t252;

    // 0x141d7ef79: lea edx, [rdx + r12*2]
    rdx = t253;

    // 0x141d7ef7d: and edx, eax
    rdx = t254;

    // 0x141d7ef87: mov ebx, dword ptr [rbp - 0xf0]
    rbx = t232;

    // 0x141d7ef8d: and ebx, eax
    rbx = t255;

    // 0x141d7ef8f: and edi, eax
    rdi = t256;

    // 0x141d7ef98: sub r9d, r13d
    r9 = t246;

    // 0x141d7ef9b: add r9d, r15d
    r9 = t257;

    // 0x141d7ef9e: sub r9d, r14d
    r9 = t257;

    // 0x141d7efa6: lea edi, [r10 + rsi]
    rdi = t258;

    // 0x141d7efaa: and edi, eax
    rdi = t259;

    // 0x141d7efb3: and ecx, eax
    rcx = t260;

    // 0x141d7efbb: mov ecx, r12d
    rcx = t252;

    // 0x141d7efbe: and ecx, eax
    rcx = t261;

    // 0x141d7efc9: mov rax, qword ptr [rbp - 0x38]
    rax = v7170;

    // 0x141d7efd3: seta cl
    rcx = t262;

    // 0x141d7efd9: add r9d, esi
    r9 = t263;

    // 0x141d7efdc: mov edi, r9d
    rdi = t263;

    // 0x141d7efdf: sub r9d, ecx
    r9 = t264;

    // 0x141d7efe2: sub r9d, edx
    r9 = t265;

    // 0x141d7efe5: mov edx, r9d
    rdx = t265;

    // 0x141d7efe8: shl r9, 0x19
    r9 = t266;

    // 0x141d7efec: or rax, r9
    rax = t267;

    // 0x141d7eff3: mov rax, qword ptr [rbp - 0xa0]
    rax = v3310;

    // 0x141d7effa: shr rax, 0x31
    rax = t268;

    // 0x141d7effe: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3499;

    // 0x141d7f008: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5106;

    // 0x141d7f00c: add esi, dword ptr [rbp - 0x80]
    rsi = t269;

    // 0x141d7f00f: sub esi, eax
    rsi = t269;

    // 0x141d7f015: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v6891;

    // 0x141d7f01c: shl ecx, 0xe
    rcx = t270;

    // 0x141d7f01f: mov rax, qword ptr [rbp - 8]
    rax = v6889;

    // 0x141d7f023: shr rax, 0x32
    rax = t271;

    // 0x141d7f027: or eax, ecx
    rax = t272;

    // 0x141d7f032: and edi, eax
    rdi = t273;

    // 0x141d7f037: and edx, eax
    rdx = t274;

    // 0x141d7f03c: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5046;

    // 0x141d7f043: add esi, ecx
    rsi = t269;

    // 0x141d7f045: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5086;

    // 0x141d7f049: add ecx, esi
    rcx = t269;

    // 0x141d7f04f: mov r9, qword ptr [rbp - 0x90]
    r9 = v7414;

    // 0x141d7f056: and r9d, eax
    r9 = t275;

    // 0x141d7f062: seta al
    rax = t276;

    // 0x141d7f065: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4041;

    // 0x141d7f069: mov ecx, dword ptr [rbp - 0x168]
    rcx = t229;

    // 0x141d7f06f: add edi, ecx
    rdi = t229;

    // 0x141d7f079: sete dl
    rdx = t277;

    // 0x141d7f07c: and edx, ecx
    rdx = t278;

    // 0x141d7f07e: or edx, eax
    rdx = t279;

    // 0x141d7f088: mov r11d, ebx
    r11 = t255;

    // 0x141d7f08b: seta al
    rax = t280;

    // 0x141d7f08e: mov ecx, dword ptr [rbp - 0x70]
    rcx = t281;

    // 0x141d7f091: add r8d, ecx
    r8 = t282;

    // 0x141d7f09e: sete r15b
    r15 = t283;

    // 0x141d7f0a2: and r15d, ecx
    r15 = t284;

    // 0x141d7f0a5: or r15d, eax
    r15 = t285;

    // 0x141d7f0aa: mov r13, qword ptr [rbp - 0x178]
    r13 = v7464;

    // 0x141d7f0b7: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7094;

    // 0x141d7f0da: mov r9, qword ptr [rbp - 0x148]
    r9 = v7825;

    // 0x141d7f0e9: setb al
    rax = t286;

    // 0x141d7f0f6: sete r8b
    r8 = t287;

    // 0x141d7f0fa: and r8d, dword ptr [rbp - 0x30]
    r8 = t288;

    // 0x141d7f0fe: or r8d, eax
    r8 = t289;

    // 0x141d7f101: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4023;

    // 0x141d7f105: mov r10, qword ptr [rbp - 0x18]
    r10 = v7372;

    // 0x141d7f109: add ecx, r10d
    rcx = t290;

    // 0x141d7f114: sete al
    rax = t291;

    // 0x141d7f117: and eax, r10d
    rax = t292;

    // 0x141d7f11d: mov rcx, qword ptr [rbp - 0x158]
    rcx = v7776;

    // 0x141d7f124: mov ebx, dword ptr [rbp - 0x150]
    rbx = t260;

    // 0x141d7f12c: seta r10b
    r10 = t293;

    // 0x141d7f130: or r10d, eax
    r10 = t294;

    // 0x141d7f13c: mov r11, rcx
    r11 = v8417;

    // 0x141d7f15a: shr r13d, 0x18
    r13 = t295;

    // 0x141d7f15e: mov rax, qword ptr [rbp - 0x40]
    rax = v7997;

    // 0x141d7f162: add eax, edx
    rax = t296;

    // 0x141d7f164: sub eax, edi
    rax = t296;

    // 0x141d7f166: lea ecx, [r13 + rax*2]
    rcx = t297;

    // 0x141d7f16b: mov rax, qword ptr [rbp - 0x98]
    rax = v3256;

    // 0x141d7f17b: mov ecx, dword ptr [rbp - 0x170]
    rcx = t298;

    // 0x141d7f181: add r12d, ecx
    r12 = t299;

    // 0x141d7f18d: sete al
    rax = t300;

    // 0x141d7f190: and eax, ecx
    rax = t301;

    // 0x141d7f195: mov r13, r9
    r13 = v8327;

    // 0x141d7f19c: seta r12b
    r12 = t302;

    // 0x141d7f1a0: or r12d, eax
    r12 = t303;

    // 0x141d7f1a5: mov r9, qword ptr [rbp - 0xf0]
    r9 = v7861;

    // 0x141d7f1ce: shr r11d, 0x18
    r11 = t304;

    // 0x141d7f1d2: add esi, edx
    rsi = t305;

    // 0x141d7f1d4: add esi, r15d
    rsi = t306;

    // 0x141d7f1d7: sub esi, edi
    rsi = t306;

    // 0x141d7f1d9: sub esi, r10d
    rsi = t306;

    // 0x141d7f1e0: sub esi, r14d
    rsi = t306;

    // 0x141d7f1e3: lea ebx, [r11 + rsi*2]
    rbx = t307;

    // 0x141d7f1e7: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3670;

    // 0x141d7f1f1: shr r13d, 0x18
    r13 = t308;

    // 0x141d7f1f5: mov rax, qword ptr [rbp - 8]
    rax = v8036;

    // 0x141d7f1f9: lea esi, [r8 + rax]
    rsi = t309;

    // 0x141d7f1fd: add esi, 0x192e
    rsi = t310;

    // 0x141d7f203: lea esi, [r13 + rsi*2]
    rsi = t311;

    // 0x141d7f208: mov rax, r9
    rax = v8618;

    // 0x141d7f20b: shr eax, 0x18
    rax = t312;

    // 0x141d7f20e: mov r11d, edx
    r11 = t279;

    // 0x141d7f211: sub r11d, edi
    r11 = t279;

    // 0x141d7f214: mov r13, qword ptr [rbp - 0x48]
    r13 = v8098;

    // 0x141d7f218: add r11d, r13d
    r11 = t313;

    // 0x141d7f21b: add r11d, r15d
    r11 = t314;

    // 0x141d7f21e: mov r9d, dword ptr [rbp - 0x20]
    r9 = t294;

    // 0x141d7f222: add r11d, r9d
    r11 = t315;

    // 0x141d7f225: sub r11d, r10d
    r11 = t315;

    // 0x141d7f228: sub r11d, r14d
    r11 = t315;

    // 0x141d7f22b: sub r11d, ecx
    r11 = t315;

    // 0x141d7f22e: sub r11d, ebx
    r11 = t315;

    // 0x141d7f231: lea r14d, [rax + r11*2]
    r14 = t316;

    // 0x141d7f235: and r14d, esi
    r14 = t317;

    // 0x141d7f238: mov esi, dword ptr [rbp - 0x50]
    rsi = t254;

    // 0x141d7f23b: mov eax, dword ptr [rbp - 0x58]
    rax = t318;

    // 0x141d7f23e: add esi, eax
    rsi = t319;

    // 0x141d7f240: neg esi
    rsi = t320;

    // 0x141d7f242: mov r11d, esi
    r11 = t320;

    // 0x141d7f24e: sete sil
    rsi = t321;

    // 0x141d7f252: and esi, eax
    rsi = t322;

    // 0x141d7f257: mov eax, dword ptr [rbp - 0x80]
    rax = t274;

    // 0x141d7f25d: seta r11b
    r11 = t323;

    // 0x141d7f261: or r11d, esi
    r11 = t324;

    // 0x141d7f264: add r11d, r14d
    r11 = t325;

    // 0x141d7f267: add edx, r13d
    rdx = t326;

    // 0x141d7f26f: add edx, esi
    rdx = t327;

    // 0x141d7f271: add edx, dword ptr [rbp - 8]
    rdx = t328;

    // 0x141d7f274: add edx, r15d
    rdx = t329;

    // 0x141d7f277: sub edx, edi
    rdx = t329;

    // 0x141d7f279: add edx, r8d
    rdx = t330;

    // 0x141d7f27c: add edx, r9d
    rdx = t331;

    // 0x141d7f27f: sub edx, r10d
    rdx = t331;

    // 0x141d7f282: sub edx, dword ptr [rbp - 0x10]
    rdx = t331;

    // 0x141d7f285: add edx, r12d
    rdx = t332;

    // 0x141d7f288: sub edx, ecx
    rdx = t332;

    // 0x141d7f28a: sub edx, ebx
    rdx = t332;

    // 0x141d7f28c: sub edx, r11d
    rdx = t333;

    // 0x141d7f28f: shl rdx, 0x32
    rdx = t334;

    // 0x141d7f29d: mov rax, qword ptr [rbp - 0x38]
    rax = v7943;

    // 0x141d7f2a1: and rax, r9
    rax = t335;

    // 0x141d7f2a4: or rax, rdx
    rax = t336;

    // 0x141d7f2a7: mov rsi, rax
    rsi = v9085;

    // 0x141d7f2aa: shr rax, 0x25
    rax = t337;

    // 0x141d7f2ae: mov r8, rax
    r8 = v9094;

    // 0x141d7f2bb: mul rcx
    rax = t338;
    rdx = t339;

    // 0x141d7f2be: mov rdi, rax
    rdi = v9105;

    // 0x141d7f2c1: imul rcx, r8, 0x119
    rcx = t340;

    // 0x141d7f2c8: add rcx, rdx
    rcx = t341;

    // 0x141d7f2d5: and rsi, rax
    rsi = t342;

    // 0x141d7f2d8: mov rax, rsi
    rax = v9126;

    // 0x141d7f2e5: mul rdx
    rax = t343;
    rdx = t344;

    // 0x141d7f2e8: add rax, rdi
    rax = t345;

    // 0x141d7f2eb: adc rdx, rcx
    rdx = t346;

    // 0x141d7f2f4: lea ecx, [rax + r8]
    rcx = t347;

    // 0x141d7f2fe: and ecx, r11d
    rcx = t348;

    // 0x141d7f301: mov rdi, rax
    rdi = v9142;

    // 0x141d7f304: shr rdi, 0x19
    rdi = t349;

    // 0x141d7f30d: setb sil
    rsi = t350;

    // 0x141d7f311: add edi, esi
    rdi = t351;

    // 0x141d7f319: lea r8d, [rdi + r10]
    r8 = t352;

    // 0x141d7f31d: mov ebx, r8d
    rbx = t352;

    // 0x141d7f320: shl r8, 0x19
    r8 = t353;

    // 0x141d7f324: or rcx, r8
    rcx = t354;

    // 0x141d7f327: shl edx, 0xe
    rdx = t355;

    // 0x141d7f32a: shr rax, 0x32
    rax = t356;

    // 0x141d7f32e: or eax, edx
    rax = t357;

    // 0x141d7f330: and ebx, r11d
    rbx = t358;

    // 0x141d7f33b: sete dl
    rdx = t359;

    // 0x141d7f33e: and edx, esi
    rdx = t360;

    // 0x141d7f345: setb sil
    rsi = t361;

    // 0x141d7f349: or esi, edx
    rsi = t362;

    // 0x141d7f350: add eax, edx
    rax = t363;

    // 0x141d7f352: add eax, esi
    rax = t364;

    // 0x141d7f354: shl rax, 0x32
    rax = t365;

    // 0x141d7f358: and rcx, r9
    rcx = t366;

    // 0x141d7f35b: or rcx, rax
    rcx = t367;

    // 0x141d7f368: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6734;

    // 0x141d7f377: mov r10, qword ptr [rbp - 0x130]
    r10 = v3230;

    // 0x141d7f38b: mov r15, qword ptr [rbp - 0x108]
    r15 = v2794;

    // 0x141d7f3a2: mov rax, qword ptr [rbp - 0xf8]
    rax = v3202;

    // 0x141d7f3a9: mov r8, rax
    r8 = v9398;

    // 0x141d7f3b3: mov rcx, r8
    rcx = v9409;

    // 0x141d7f3ba: mov r9, r8
    r9 = v9409;

    // 0x141d7f3e2: mov r8, rax
    r8 = v9398;

    // 0x141d7f3ec: mov rcx, r8
    rcx = v9470;

    // 0x141d7f3f3: mov rdx, r8
    rdx = v9470;

    // 0x141d7f407: mov r14, r9
    r14 = v9455;

    // 0x141d7f414: mov r8, rax
    r8 = v9398;

    // 0x141d7f417: mov r11, rax
    r11 = v9398;

    // 0x141d7f421: mov rcx, r8
    rcx = v9532;

    // 0x141d7f428: mov r9, r8
    r9 = v9532;

    // 0x141d7f44d: mov rsi, r14
    rsi = v9517;

    // 0x141d7f468: mov r14, rbx
    r14 = v9365;

    // 0x141d7f487: mov r9, r11
    r9 = v9523;

    // 0x141d7f491: mov rcx, r9
    rcx = v9671;

    // 0x141d7f498: mov r11, r9
    r11 = v9671;

    // 0x141d7f4e3: add r13, r14
    r13 = v9636;

    // 0x141d7f4e6: mov rbx, qword ptr [rbp - 0x110]
    rbx = v2940;

    // 0x141d7f4ed: imul r13, rbx
    r13 = v9777;

    // 0x141d7f4f1: mov r11, qword ptr [rbp - 0x180]
    r11 = v2792;

    // 0x141d7f4f8: mov rcx, r11
    rcx = v9791;

    // 0x141d7f4fe: mov r8, rcx
    r8 = v9795;

    // 0x141d7f50a: mov rax, qword ptr [rbp - 0xe8]
    rax = v2908;

    // 0x141d7f511: imul rdx, rax
    rdx = v9821;

    // 0x141d7f55d: mov rdx, r15
    rdx = v9379;

    // 0x141d7f577: add r8, r14
    r8 = v9636;

    // 0x141d7f57a: imul r8, rbx
    r8 = v9952;

    // 0x141d7f57e: mov rsi, rbx
    rsi = v9785;

    // 0x141d7f5b8: imul rbx, rax
    rbx = v9993;

    // 0x141d7f5fb: add r10, r14
    r10 = v9636;

    // 0x141d7f602: mov r14, rdi
    r14 = v9747;

    // 0x141d7f609: imul r10, rsi
    r10 = v10108;

    // 0x141d7f60d: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3230;

    // 0x141d7f627: sub r12, r8
    r12 = v10165;

    // 0x141d7f62a: imul r12, qword ptr [rbp - 0x118]
    r12 = v10173;

    // 0x141d7f663: mov rbx, rax
    rbx = v9829;

    // 0x141d7f666: imul r8, rax
    r8 = v10215;

    // 0x141d7f67a: mov r15, rax
    r15 = v10256;

    // 0x141d7f6b1: imul r8, rbx
    r8 = v10313;

    // 0x141d7f6e8: mov rdx, rax
    rdx = v10378;

    // 0x141d7f6eb: mov rdi, qword ptr [rbp - 0x60]
    rdi = v9860;

    // 0x141d7f6ef: imul rsi, rdi
    rsi = v10352;

    // 0x141d7f6fd: mov rax, qword ptr [rbp - 0xb8]
    rax = v3713;

    // 0x141d7f704: mov r12, rax
    r12 = v10396;

    // 0x141d7f707: xor r12, rbx
    r12 = t368;

    // 0x141d7f70a: imul r12, rbx
    r12 = t369;

    // 0x141d7f70e: mov rcx, r12
    rcx = v10407;

    // 0x141d7f711: shr rcx, 0x3c
    rcx = t370;

    // 0x141d7f715: mov r8, r12
    r8 = v10407;

    // 0x141d7f718: shr r8, 0x20
    r8 = t371;

    // 0x141d7f71c: shr r8, cl
    r8 = t372;

    // 0x141d7f729: xor r8, r12
    r8 = t373;

    // 0x141d7f72c: imul r8, rbx
    r8 = t374;

    // 0x141d7f73a: mov r12, rax
    r12 = v10396;

    // 0x141d7f73d: xor r12, rbx
    r12 = t375;

    // 0x141d7f740: imul r12, rbx
    r12 = t376;

    // 0x141d7f744: mov rcx, r12
    rcx = v10477;

    // 0x141d7f747: shr rcx, 0x3c
    rcx = t377;

    // 0x141d7f74b: mov rsi, r12
    rsi = v10477;

    // 0x141d7f74e: shr rsi, 0x20
    rsi = t378;

    // 0x141d7f752: shr rsi, cl
    rsi = t379;

    // 0x141d7f755: xor rsi, r12
    rsi = t380;

    // 0x141d7f758: imul rsi, rbx
    rsi = t381;

    // 0x141d7f75c: xor r8, rsi
    r8 = t382;

    // 0x141d7f769: add r12, r8
    r12 = t383;

    // 0x141d7f776: mov r10, rax
    r10 = v10396;

    // 0x141d7f779: xor rax, rbx
    rax = t384;

    // 0x141d7f77c: imul rax, rbx
    rax = t385;

    // 0x141d7f780: mov rcx, rax
    rcx = v10545;

    // 0x141d7f783: shr rcx, 0x3c
    rcx = t386;

    // 0x141d7f787: mov r8, rax
    r8 = v10545;

    // 0x141d7f78a: shr r8, 0x20
    r8 = t387;

    // 0x141d7f78e: shr r8, cl
    r8 = t388;

    // 0x141d7f791: xor r8, rax
    r8 = t389;

    // 0x141d7f794: imul r8, rbx
    r8 = t390;

    // 0x141d7f798: xor r8, rsi
    r8 = t391;

    // 0x141d7f7a5: mov rax, r10
    rax = v10536;

    // 0x141d7f7a8: xor rax, rdx
    rax = t392;

    // 0x141d7f7ab: imul rax, rdx
    rax = t393;

    // 0x141d7f7af: mov rcx, rax
    rcx = v10603;

    // 0x141d7f7b2: shr rcx, 0x3c
    rcx = t394;

    // 0x141d7f7b6: mov rbx, rax
    rbx = v10603;

    // 0x141d7f7b9: shr rbx, 0x20
    rbx = t395;

    // 0x141d7f7bd: shr rbx, cl
    rbx = t396;

    // 0x141d7f7ca: xor rcx, r8
    rcx = t397;

    // 0x141d7f7cd: xor rbx, rax
    rbx = t398;

    // 0x141d7f7d0: imul rbx, rdx
    rbx = t399;

    // 0x141d7f7d4: xor rbx, rsi
    rbx = t400;

    // 0x141d7f7e1: xor rax, rbx
    rax = t401;

    // 0x141d7f7e4: mov rdx, rdi
    rdx = v10388;

    // 0x141d7f7e7: mov rdi, qword ptr [rbp - 8]
    rdi = v9900;

    // 0x141d7f7eb: imul rdi, rdx
    rdi = v10670;

    // 0x141d7f7ef: imul r9, rdx
    r9 = v10061;

    // 0x141d7f7f3: imul r15, rdx
    r15 = v10264;

    // 0x141d7f801: or rax, rcx
    rax = t402;

    // 0x141d7f804: sete r8b
    r8 = t403;

    // 0x141d7f812: mov rdx, r10
    rdx = v10536;

    // 0x141d7f815: xor rdx, rax
    rdx = t404;

    // 0x141d7f818: imul rdx, rax
    rdx = t405;

    // 0x141d7f81c: mov rcx, rdx
    rcx = v10722;

    // 0x141d7f81f: shr rcx, 0x3c
    rcx = t406;

    // 0x141d7f823: mov rbx, rdx
    rbx = v10722;

    // 0x141d7f826: shr rbx, 0x20
    rbx = t407;

    // 0x141d7f82a: shr rbx, cl
    rbx = t408;

    // 0x141d7f82d: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3072;

    // 0x141d7f834: mov r15, qword ptr [rbp - 0x120]
    r15 = v2953;

    // 0x141d7f83b: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3310;

    // 0x141d7f846: mov rcx, qword ptr [rbp - 0x200]
    rcx = v3486;

    // 0x141d7f84d: mov r15, qword ptr [rbp - 0x1f8]
    r15 = v3369;

    // 0x141d7f854: mov r11, qword ptr [rbp - 0x98]
    r11 = v3256;

    // 0x141d7f85f: xor rbx, rdx
    rbx = t409;

    // 0x141d7f862: imul rbx, rax
    rbx = t410;

    // 0x141d7f866: xor rbx, rsi
    rbx = t411;

    // 0x141d7f880: mov rax, qword ptr [rbp - 0x20]
    rax = v10032;

    // 0x141d7f888: sete cl
    rcx = t412;

    // 0x141d7f88b: and ecx, r8d
    rcx = t413;

    // 0x141d7f88e: mov r11, rcx
    r11 = v10840;

    // 0x141d7f8a2: mov rsi, r15
    rsi = v10835;

    // 0x141d7f8a5: xor rsi, rdx
    rsi = v10860;

    // 0x141d7f8ac: mov rcx, rsi
    rcx = v10871;

    // 0x141d7f8b3: mov rax, rsi
    rax = v10871;

    // 0x141d7f8c7: mov r8, r15
    r8 = v10835;

    // 0x141d7f8ca: xor r8, rdi
    r8 = v10900;

    // 0x141d7f8d1: mov rcx, r8
    rcx = v10911;

    // 0x141d7f8d8: mov r9, r8
    r9 = v10911;

    // 0x141d7f90a: mov rdi, r15
    rdi = v10835;

    // 0x141d7f90d: xor rdi, rsi
    rdi = v10978;

    // 0x141d7f914: mov rcx, rdi
    rcx = v10989;

    // 0x141d7f91b: mov r8, rdi
    r8 = v10989;

    // 0x141d7f93c: mov r9, rcx
    r9 = v11038;

    // 0x141d7f949: mov rdi, r15
    rdi = v10835;

    // 0x141d7f94c: xor rdi, rsi
    rdi = v11047;

    // 0x141d7f953: mov rcx, rdi
    rcx = v11058;

    // 0x141d7f95a: mov r8, rdi
    r8 = v11058;

    // 0x141d7f975: imul r12, r11
    r12 = t414;

    // 0x141d7f979: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2940;

    // 0x141d7f982: mov rbx, qword ptr [rbp - 0x108]
    rbx = v2794;

    // 0x141d7f995: sub rsi, r12
    rsi = t415;

    // 0x141d7f99f: imul rsi, rax
    rsi = v11142;

    // 0x141d7f9cd: mov r9, rax
    r9 = v11214;

    // 0x141d7f9de: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3202;

    // 0x141d7f9ec: mov rcx, rdx
    rcx = v11245;

    // 0x141d7f9f3: mov rdi, rdx
    rdi = v11245;

    // 0x141d7fa08: add rsi, r12
    rsi = t416;

    // 0x141d7fa0b: sub rdi, rsi
    rdi = t417;

    // 0x141d7fa18: add r8, rdi
    r8 = t418;

    // 0x141d7fa29: mov r9, qword ptr [rbp - 0x98]
    r9 = v3256;

    // 0x141d7fa30: mov rdi, r9
    rdi = v11324;

    // 0x141d7fa33: xor rdi, rax
    rdi = v11322;

    // 0x141d7fa3a: mov rcx, rdi
    rcx = v11335;

    // 0x141d7fa41: mov rdx, rdi
    rdx = v11335;

    // 0x141d7fa4b: add r8, rsi
    r8 = v11292;

    // 0x141d7fa5f: mov rsi, r9
    rsi = v11324;

    // 0x141d7fa62: mov r10, r9
    r10 = v11324;

    // 0x141d7fa65: xor rsi, rax
    rsi = v11383;

    // 0x141d7fa6c: mov rcx, rsi
    rcx = v11396;

    // 0x141d7fa73: mov rdi, rsi
    rdi = v11396;

    // 0x141d7fa7a: shr rdi, cl
    rdi = v11411;

    // 0x141d7fa9e: xor r9, rdi
    r9 = v11452;

    // 0x141d7faa5: mov rcx, r9
    rcx = v11461;

    // 0x141d7faac: mov rsi, r9
    rsi = v11461;

    // 0x141d7faca: mov r9, r10
    r9 = v11387;

    // 0x141d7facd: mov r11, r10
    r11 = v11387;

    // 0x141d7fad0: xor r9, rdi
    r9 = v11508;

    // 0x141d7fad7: mov rcx, r9
    rcx = v11521;

    // 0x141d7fade: mov r10, r9
    r10 = v11521;

    // 0x141d7fae5: shr r10, cl
    r10 = v11536;

    // 0x141d7fb0f: mov r14, qword ptr [rbp - 0xe8]
    r14 = v2908;

    // 0x141d7fb26: sub rdi, r8
    rdi = t419;

    // 0x141d7fb31: imul rdi, rsi
    rdi = v11606;

    // 0x141d7fb3e: mov r10, rsi
    r10 = v11645;

    // 0x141d7fb4b: mov rsi, r11
    rsi = v11512;

    // 0x141d7fb4e: xor rsi, rax
    rsi = v11649;

    // 0x141d7fb55: mov rcx, rsi
    rcx = v11660;

    // 0x141d7fb5c: mov r9, rsi
    r9 = v11660;

    // 0x141d7fb63: shr r9, cl
    r9 = v11675;

    // 0x141d7fb7e: mov rax, r9
    rax = v11718;

    // 0x141d7fb81: sub rax, r8
    rax = t420;

    // 0x141d7fb84: sub rax, rdi
    rax = t421;

    // 0x141d7fb91: mov rsi, r15
    rsi = v10835;

    // 0x141d7fb94: xor rsi, rdx
    rsi = v11754;

    // 0x141d7fb9b: mov rcx, rsi
    rcx = v11765;

    // 0x141d7fba2: mov r13, rsi
    r13 = v11765;

    // 0x141d7fbb6: add r14, rax
    r14 = t422;

    // 0x141d7fbca: mov rsi, r15
    rsi = v10835;

    // 0x141d7fbcd: xor rsi, rdx
    rsi = v11815;

    // 0x141d7fbd4: mov rcx, rsi
    rcx = v11826;

    // 0x141d7fbdb: mov rax, rsi
    rax = v11826;

    // 0x141d7fbf9: mov rsi, r15
    rsi = v10835;

    // 0x141d7fbfc: xor rsi, rdx
    rsi = v11873;

    // 0x141d7fc03: mov rcx, rsi
    rcx = v11884;

    // 0x141d7fc0a: mov r9, rsi
    r9 = v11884;

    // 0x141d7fc49: mov r10, qword ptr [rbp - 0x60]
    r10 = v9860;

    // 0x141d7fc50: lea r12, [rdi + r14]
    r12 = v11627;

    // 0x141d7fc54: add r12, r8
    r12 = t423;

    // 0x141d7fc61: sub rdx, r12
    rdx = t424;

    // 0x141d7fc6c: imul rdx, r9
    rdx = v11989;

    // 0x141d7fc83: mov r10, r15
    r10 = v10835;

    // 0x141d7fc86: xor r10, r9
    r10 = v12030;

    // 0x141d7fc8d: mov rcx, r10
    rcx = v12041;

    // 0x141d7fc94: mov r11, r10
    r11 = v12041;

    // 0x141d7fcbf: mov r10, qword ptr [rbp - 0x40]
    r10 = v10116;

    // 0x141d7fcc3: lea rcx, [r10 + rcx]
    rcx = v12105;

    // 0x141d7fcdc: mov r10, r15
    r10 = v10835;

    // 0x141d7fcdf: mov r11, r15
    r11 = v10835;

    // 0x141d7fce6: xor r10, rsi
    r10 = v12124;

    // 0x141d7fced: mov rcx, r10
    rcx = v12148;

    // 0x141d7fcf4: mov r15, r10
    r15 = v12148;

    // 0x141d7fd15: mov rax, r15
    rax = v12197;

    // 0x141d7fd18: sub rax, r8
    rax = t425;

    // 0x141d7fd1b: sub rax, rdi
    rax = t426;

    // 0x141d7fd1e: sub rax, r14
    rax = v12225;

    // 0x141d7fd21: sub rax, rdx
    rax = t427;

    // 0x141d7fd2e: add rcx, rax
    rcx = t428;

    // 0x141d7fd31: add r12, qword ptr [rbp - 0x1b8]
    r12 = t429;

    // 0x141d7fd38: add r12, rdx
    r12 = t430;

    // 0x141d7fd45: add rax, r12
    rax = t431;

    // 0x141d7fd4c: mov r10, r9
    r10 = v12179;

    // 0x141d7fd53: add rax, rcx
    rax = v12277;

    // 0x141d7fd91: mov r8, qword ptr [rbp - 0x208]
    r8 = v3176;

    // 0x141d7fd98: sub rdx, r8
    rdx = t432;

    // 0x141d7fda3: mov r9, qword ptr [rbp - 0x30]
    r9 = v10820;

    // 0x141d7fda7: mov rax, r9
    rax = v12421;

    // 0x141d7fdb2: add r8, rdx
    r8 = v12394;

    // 0x141d7fdb5: sub rax, r8
    rax = t433;

    // 0x141d7fdb8: imul rax, qword ptr [rbp - 0x10]
    rax = v12444;

    // 0x141d7fdc5: mov rdi, r9
    rdi = v12421;

    // 0x141d7fdcb: add rdx, rax
    rdx = v12452;

    // 0x141d7fddc: sub rdi, r8
    rdi = t433;

    // 0x141d7fddf: sub rdi, rax
    rdi = t434;

    // 0x141d7fde2: sub rcx, r8
    rcx = t433;

    // 0x141d7fde5: sub rcx, rax
    rcx = t435;

    // 0x141d7fde8: add rax, r8
    rax = t436;

    // 0x141d7fdeb: neg rdx
    rdx = t437;

    // 0x141d7fdf3: sub rdi, rdx
    rdi = v12504;

    // 0x141d7fdf6: sub rcx, rdx
    rcx = v12520;

    // 0x141d7fdf9: add rax, rdx
    rax = v12528;

    // 0x141d7fdfc: imul rdi, qword ptr [rbp - 8]
    rdi = v12548;

    // 0x141d7fe01: sub rcx, rdi
    rcx = t438;

    // 0x141d7fe04: add rax, rdi
    rax = t439;

    // 0x141d7fe0b: add rax, rcx
    rax = v12584;

    // 0x141d7fe13: mov rbx, r9
    rbx = v12421;

    // 0x141d7fe3d: mov rdi, rbx
    rdi = v12606;

    // 0x141d7fe44: mov rcx, rbx
    rcx = v12606;

    // 0x141d7fe63: mov rsi, qword ptr [rbp - 0x80]
    rsi = v10181;

    // 0x141d7fe67: mov r9, qword ptr [rbp - 0xe8]
    r9 = v12109;

    // 0x141d7fe95: mov r11, rbx
    r11 = v12606;

    // 0x141d7fe9c: mov r15, rbx
    r15 = v12606;

    // 0x141d7fed0: mov rsi, qword ptr [rbp - 0x88]
    rsi = v10266;

    // 0x141d7fed7: mov r9, qword ptr [rbp - 0xb0]
    r9 = v10436;

    // 0x141d7fede: mov r10, qword ptr [rbp - 0xd8]
    r10 = v10680;

    // 0x141d7ff34: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3202;

    // 0x141d7ff3e: add rcx, rcx
    rcx = v13022;

    // 0x141d7ff4e: mov r8, rdi
    r8 = v13039;

    // 0x141d7ff51: sub rdi, rcx
    rdi = v13039;

    // 0x141d7ff54: mov rcx, r14
    rcx = v13000;

    // 0x141d7ff57: mov r14, qword ptr [rbp - 0x210]
    r14 = v3189;

    // 0x141d7ff5e: sub rcx, r14
    rcx = t440;

    // 0x141d7ff61: mov r15, qword ptr [rbp - 0x48]
    r15 = v11214;

    // 0x141d7ff69: mov r9, r11
    r9 = v13020;

    // 0x141d7ff7c: mov rdx, r11
    rdx = v13020;

    // 0x141d7ff83: mov r10, r11
    r10 = v13020;

    // 0x141d7ffbb: mov r9, qword ptr [rbp - 0x100]
    r9 = v2878;

    // 0x141d7ffc2: or r9, rsi
    r9 = v13192;

    // 0x141d7ffc5: mov r8, qword ptr [rbp - 0x20]
    r8 = v11689;

    // 0x141d7ffc9: mov r12, r8
    r12 = v13208;

    // 0x141d7ffcc: mov r10, qword ptr [rbp - 8]
    r10 = v11997;

    // 0x141d7ffd0: or r12, r10
    r12 = v13212;

    // 0x141d7ffd3: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3713;

    // 0x141d7ffda: mov rsi, rdi
    rsi = v13221;

    // 0x141d7ffdd: sub rdi, rdx
    rdi = t441;

    // 0x141d7ffe0: or r9, r12
    r9 = v13214;

    // 0x141d7ffe3: mov r13, qword ptr [rbp - 0x18]
    r13 = v12179;

    // 0x141d7ffe7: or r9, r13
    r9 = v13233;

    // 0x141d7ffea: imul r9, rdi
    r9 = v13225;

    // 0x141d7ffee: mov rdi, r14
    rdi = v13059;

    // 0x141d7fff1: add rdi, rcx
    rdi = v13253;

    // 0x141d7fff4: add r9, rdx
    r9 = t442;

    // 0x141d7fffe: sub rdx, rdi
    rdx = t443;

    // 0x141d80001: mov r14, qword ptr [rbp - 0x10]
    r14 = v11614;

    // 0x141d80005: imul rdx, r14
    rdx = v13282;

    // 0x141d80009: add rcx, rdx
    rcx = v13292;

    // 0x141d8000c: sub rsi, rdi
    rsi = t444;

    // 0x141d8000f: sub rsi, rdx
    rsi = t445;

    // 0x141d80012: add rdx, rdi
    rdx = t446;

    // 0x141d80015: neg rcx
    rcx = t447;

    // 0x141d8001c: sub rsi, rcx
    rsi = v13312;

    // 0x141d8001f: add rdx, rcx
    rdx = v13320;

    // 0x141d80022: mov rcx, r13
    rcx = v13240;

    // 0x141d80025: or rcx, r10
    rcx = v13212;

    // 0x141d8002f: mov r9, r10
    r9 = v13212;

    // 0x141d80032: imul rsi, rcx
    rsi = v13340;

    // 0x141d80036: add rdx, rsi
    rdx = t448;

    // 0x141d80043: mov r8, r11
    r8 = v13020;

    // 0x141d80057: imul rdi, qword ptr [rbp - 0x68]
    rdi = v13400;

    // 0x141d8005f: mov rsi, rbx
    rsi = v12606;

    // 0x141d80069: add r8, rsi
    r8 = v13412;

    // 0x141d8006c: add rsi, rdi
    rsi = v13408;

    // 0x141d8006f: mov r11, r14
    r11 = v13290;

    // 0x141d80075: or r12, r13
    r12 = v13452;

    // 0x141d80082: imul rsi, r12
    rsi = v13477;

    // 0x141d8009a: mov r8, qword ptr [rbp - 0x218]
    r8 = v3217;

    // 0x141d800a1: sub r8, rdi
    r8 = t449;

    // 0x141d800ae: add rcx, r8
    rcx = t450;

    // 0x141d800b1: or r11, qword ptr [rbp - 0x1b0]
    r11 = v13450;

    // 0x141d800c4: mov r14, qword ptr [rbp - 0x90]
    r14 = v11183;

    // 0x141d800d5: mov r8, qword ptr [rbp - 0x50]
    r8 = v9727;

    // 0x141d800e7: mov r12, qword ptr [rbp - 0x1a8]
    r12 = v2673;

    // 0x141d800ee: mov r8, qword ptr [rbp - 0x60]
    r8 = v12302;

    // 0x141d80105: mov rax, qword ptr [rbp - 0x100]
    rax = v13263;

    // 0x141d80115: mov rax, r10
    rax = v13654;

    // 0x141d8012f: mov rax, r11
    rax = v13679;

    // 0x141d80135: mov rbx, qword ptr [rbp - 0x20]
    rbx = v11689;

    // 0x141d80139: or rax, rbx
    rax = v13688;

    // 0x141d8013c: or rax, r14
    rax = v13697;

    // 0x141d80146: or rax, r13
    rax = v13704;

    // 0x141d8014d: imul rcx, rax
    rcx = v13518;

    // 0x141d80151: add rcx, r10
    rcx = t451;

    // 0x141d8015c: mov r12, qword ptr [rbp - 0x30]
    r12 = v10820;

    // 0x141d80160: mov rdx, r12
    rdx = v13763;

    // 0x141d80163: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3310;

    // 0x141d8016a: or rdx, r14
    rdx = v13767;

    // 0x141d8016d: lea r8, [r12 + r14]
    r8 = v13767;

    // 0x141d80171: mov rcx, r8
    rcx = v13776;

    // 0x141d80174: sub rcx, rdx
    rcx = t452;

    // 0x141d8017b: mov r13, qword ptr [rbp - 0x220]
    r13 = v3243;

    // 0x141d80182: sub r10, r13
    r10 = t453;

    // 0x141d80189: add r13, r10
    r13 = v13795;

    // 0x141d8018c: mov rdx, r14
    rdx = v13767;

    // 0x141d80199: and rdx, r15
    rdx = t454;

    // 0x141d8019c: mov rsi, r8
    rsi = v13776;

    // 0x141d8019f: and rsi, r15
    rsi = t455;

    // 0x141d801a2: mov rdi, r14
    rdi = v13767;

    // 0x141d801a5: shr rdi, 0x25
    rdi = t456;

    // 0x141d801a9: mov r9, r12
    r9 = v13763;

    // 0x141d801b3: or eax, edi
    rax = t457;

    // 0x141d801b8: adc r9d, edi
    r9 = t458;

    // 0x141d801bb: and r15, rcx
    r15 = t459;

    // 0x141d801c1: sbb r9d, eax
    r9 = t460;

    // 0x141d801c4: shl r9, 0x25
    r9 = t461;

    // 0x141d801c8: sub r15, r13
    r15 = t462;

    // 0x141d801cb: add r15, r9
    r15 = t463;

    // 0x141d801ce: imul r15, qword ptr [rbp - 0x10]
    r15 = v13921;

    // 0x141d801d7: add r10, r15
    r10 = v13929;

    // 0x141d801da: neg r10
    r10 = t464;

    // 0x141d801e1: lea r9, [r15 + r13]
    r9 = t465;

    // 0x141d801e5: add r9, r10
    r9 = v13964;

    // 0x141d801f2: mov rdx, r14
    rdx = v13767;

    // 0x141d801f5: and rdx, rax
    rdx = t466;

    // 0x141d801f8: and r8, rax
    r8 = t467;

    // 0x141d801ff: mov rsi, r14
    rsi = v13767;

    // 0x141d80202: mov r15, r14
    r15 = v13767;

    // 0x141d80205: shr rsi, 0x21
    rsi = t468;

    // 0x141d8020c: or edi, esi
    rdi = t469;

    // 0x141d80211: adc r12d, esi
    r12 = t470;

    // 0x141d80214: and rcx, rax
    rcx = t471;

    // 0x141d8021a: mov rbx, r12
    rbx = v14029;

    // 0x141d8021d: sbb ebx, edi
    rbx = t472;

    // 0x141d8021f: shl rbx, 0x21
    rbx = t473;

    // 0x141d80223: or rbx, rcx
    rbx = t474;

    // 0x141d80230: imul rsi, rbx
    rsi = t475;

    // 0x141d8023e: mov rax, qword ptr [rbp - 0x130]
    rax = v3230;

    // 0x141d80255: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2794;

    // 0x141d8025f: mov rdx, rax
    rdx = v14095;

    // 0x141d8026f: add r15, r8
    r15 = t476;

    // 0x141d80272: add r15, rax
    r15 = t477;

    // 0x141d8027c: add rax, rbx
    rax = t478;

    // 0x141d8027f: sub rbx, r13
    rbx = t479;

    // 0x141d80282: sub rsi, r13
    rsi = t480;

    // 0x141d80285: mov r8, qword ptr [rbp - 0x50]
    r8 = v13929;

    // 0x141d80289: sub rbx, r8
    rbx = t481;

    // 0x141d8028c: sub rsi, r8
    rsi = t482;

    // 0x141d8028f: sub rbx, r10
    rbx = v14179;

    // 0x141d80292: sub rsi, r10
    rsi = v14187;

    // 0x141d80295: imul rbx, qword ptr [rbp - 8]
    rbx = v14195;

    // 0x141d8029a: add r9, rbx
    r9 = t483;

    // 0x141d8029d: sub rsi, rbx
    rsi = t484;

    // 0x141d802a0: mov r13, qword ptr [rbp - 0x18]
    r13 = v12179;

    // 0x141d802a8: add rsi, r9
    rsi = v14215;

    // 0x141d802ab: mov r12, qword ptr [rbp - 0x1a8]
    r12 = v2673;

    // 0x141d802ba: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3256;

    // 0x141d802c1: mov r8, qword ptr [rbp - 0x38]
    r8 = v10835;

    // 0x141d802c5: sub rsi, r8
    rsi = v14258;

    // 0x141d802cd: add rsi, r8
    rsi = v14260;

    // 0x141d802e9: mov r9, qword ptr [rbp - 0x228]
    r9 = v3258;

    // 0x141d802f0: imul rsi, r9
    rsi = t485;

    // 0x141d802fe: add r9, r8
    r9 = t486;

    // 0x141d80301: add r9, rdx
    r9 = t487;

    // 0x141d80304: add rsi, rdx
    rsi = t488;

    // 0x141d80307: mov r10, qword ptr [rbp - 0x90]
    r10 = v13552;

    // 0x141d8030e: or r11, r10
    r11 = v13679;

    // 0x141d80311: mov rdx, r11
    rdx = v14337;

    // 0x141d80314: imul rdx, r9
    rdx = v14319;

    // 0x141d80318: sub rsi, rdx
    rsi = t489;

    // 0x141d8031b: add rsi, r8
    rsi = t490;

    // 0x141d8031e: sub r9, rdx
    r9 = t491;

    // 0x141d80321: add rdx, qword ptr [rbp - 0x40]
    rdx = t492;

    // 0x141d80325: mov r15, qword ptr [rbp - 0x20]
    r15 = v11689;

    // 0x141d8032d: sub r9, rsi
    r9 = v14366;

    // 0x141d80330: add rdx, rsi
    rdx = v14374;

    // 0x141d80333: imul r9, qword ptr [rbp - 0xb8]
    r9 = v14388;

    // 0x141d8033b: add rdx, r9
    rdx = t493;

    // 0x141d80353: mov r8, qword ptr [rbp - 0x230]
    r8 = v3271;

    // 0x141d8036a: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v2994;

    // 0x141d80371: mov r9, qword ptr [rbp - 0x88]
    r9 = v13179;

    // 0x141d8037b: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v13654;

    // 0x141d80396: or r8, qword ptr [rbp - 0xf8]
    r8 = v13459;

    // 0x141d803aa: imul rsi, r8
    rsi = v14448;

    // 0x141d803c6: mov r9, qword ptr [rbp - 0x238]
    r9 = v3284;

    // 0x141d803dd: imul rsi, r8
    rsi = v14557;

    // 0x141d80403: mov rsi, qword ptr [rbp - 0x240]
    rsi = v3297;

    // 0x141d8040a: imul rdx, rsi
    rdx = t494;

    // 0x141d8040e: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v13000;

    // 0x141d80415: sub rsi, rdi
    rsi = t495;

    // 0x141d80418: imul rsi, qword ptr [rbp - 0x100]
    rsi = v14608;

    // 0x141d80420: sub rdx, rdi
    rdx = t496;

    // 0x141d80423: sub rdx, rsi
    rdx = t497;

    // 0x141d8042a: add rdx, rsi
    rdx = v14616;

    // 0x141d8042d: add rdx, rdi
    rdx = t498;

    // 0x141d80438: or r11, r15
    r11 = v14337;

    // 0x141d8043b: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v14134;

    // 0x141d80442: imul r11, rdx
    r11 = v14674;

    // 0x141d80446: sub rax, r11
    rax = t499;

    // 0x141d80453: add rax, rsi
    rax = t500;

    // 0x141d80459: mov r14, qword ptr [rbp - 8]
    r14 = v11997;

    // 0x141d8045d: imul rax, r14
    rax = v14690;

    // 0x141d80461: sub rdx, r11
    rdx = t501;

    // 0x141d80464: sub rdx, rax
    rdx = t502;

    // 0x141d80467: add r11, rcx
    r11 = t503;

    // 0x141d8046a: add r11, rax
    r11 = t504;

    // 0x141d80471: add r11, rdx
    r11 = v14736;

    // 0x141d8047c: mov rdx, qword ptr [rbp - 0x248]
    rdx = v3312;

    // 0x141d80483: sub rcx, rdx
    rcx = t505;

    // 0x141d80486: mov rdi, qword ptr [rbp - 0x48]
    rdi = v11214;

    // 0x141d8048e: mov rsi, qword ptr [rbp - 0x38]
    rsi = v10835;

    // 0x141d80492: sub rsi, rdx
    rsi = t506;

    // 0x141d80495: sub rsi, rcx
    rsi = v14785;

    // 0x141d80498: mov rax, rsi
    rax = v14793;

    // 0x141d8049b: mov r8, qword ptr [rbp - 0x10]
    r8 = v11614;

    // 0x141d8049f: imul rax, r8
    rax = v14801;

    // 0x141d804a3: add rcx, rax
    rcx = v14805;

    // 0x141d804a6: sub rsi, rax
    rsi = t507;

    // 0x141d804a9: mov rax, rdx
    rax = v14767;

    // 0x141d804ac: add rax, rcx
    rax = t508;

    // 0x141d804af: neg rcx
    rcx = t509;

    // 0x141d804b6: add rax, rcx
    rax = v14827;

    // 0x141d804b9: sub rsi, rcx
    rsi = v14817;

    // 0x141d804bc: imul rsi, qword ptr [rbp - 0xb8]
    rsi = v14855;

    // 0x141d804c4: add rsi, rax
    rsi = t510;

    // 0x141d804d9: mov r11, qword ptr [rbp - 0x180]
    r11 = v2792;

    // 0x141d804e3: mov rsi, qword ptr [rbp - 0x68]
    rsi = v11150;

    // 0x141d804e7: imul rax, rsi
    rax = v14890;

    // 0x141d804ee: mov rdx, qword ptr [rbp - 0x120]
    rdx = v11718;

    // 0x141d80509: add rcx, rax
    rcx = v14904;

    // 0x141d8050c: mov rdx, qword ptr [rbp - 0x118]
    rdx = v12197;

    // 0x141d8053b: add rdx, rax
    rdx = v14974;

    // 0x141d80550: mov rcx, qword ptr [rbp - 0x128]
    rcx = v10840;

    // 0x141d80557: imul rax, rcx
    rax = t511;

    // 0x141d80565: imul rdx, rcx
    rdx = t512;

    // 0x141d80573: add rcx, rdx
    rcx = t513;

    // 0x141d80576: imul rcx, rsi
    rcx = v15021;

    // 0x141d8057a: sub rdx, rcx
    rdx = t514;

    // 0x141d80587: add rsi, rdx
    rsi = t515;

    // 0x141d8058e: sub rdx, rsi
    rdx = v15033;

    // 0x141d8059b: add rdi, rdx
    rdi = t516;

    // 0x141d8059e: imul rdi, r8
    rdi = v15065;

    // 0x141d805a2: sub rdx, rdi
    rdx = t517;

    // 0x141d805af: add r8, rdx
    r8 = t518;

    // 0x141d805b6: sub rdx, r8
    rdx = v15077;

    // 0x141d805c3: add r9, rdx
    r9 = t519;

    // 0x141d805c6: imul r9, r14
    r9 = v15109;

    // 0x141d805ca: sub rdx, r9
    rdx = t520;

    // 0x141d805d7: add r10, rdx
    r10 = t521;

    // 0x141d805de: add rax, r11
    rax = t522;

    // 0x141d805e1: add rax, rcx
    rax = t523;

    // 0x141d805e4: add rax, rsi
    rax = v15151;

    // 0x141d805e7: add rax, rdi
    rax = t524;

    // 0x141d805ea: add rax, r8
    rax = v15167;

    // 0x141d805ed: add rax, r9
    rax = t525;

    // 0x141d805f0: add rax, r10
    rax = v15183;

    // 0x141d805fd: add rcx, rax
    rcx = t526;

    // 0x141d80600: add rcx, qword ptr [rbp - 0x60]
    rcx = t527;

    // 0x141d8060b: pop rbp
    rbp = v2057;

    // 0x140462900: mov rsp, r12
    rsp = v14245;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12596;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13382;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v13489;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v13641;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v13744;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v14237;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14274;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v14408;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v14517;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v14579;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v14648;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v14748;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14867;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v15249;

    // 0x14014ff7b: mov rax, rcx
    rax = v15243;

    // 0x14014ff88: mov r10, rsi
    r10 = v15377;

    // 0x14014ff8b: imul r10, r8
    r10 = t528;

    // 0x14014ff8f: mov rbx, r10
    rbx = v15385;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t529;

    // 0x14014ff96: mov rcx, r10
    rcx = v15385;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t530;

    // 0x14014ff9d: shr rbx, cl
    rbx = t531;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v15299;

    // 0x14014ffa3: xor rbx, r10
    rbx = t532;

    // 0x14014ffa6: imul rbx, r8
    rbx = t533;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t534;

    // 0x14014ffad: shl rax, 0x30
    rax = t535;

    // 0x14014ffb1: or rax, r9
    rax = t536;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t537;

    // 0x14014ffc9: neg rcx
    rcx = t538;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t539;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t540;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t541;

    // 0x14014fff8: imul rdx, rbx
    rdx = t542;

    // 0x140150003: sub r9, rdx
    r9 = t543;

    // 0x140150006: mov rdx, rax
    rdx = v15441;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t544;
    *(uint8_t*)0x7fff001fee4e = t545;
    *(uint8_t*)0x7fff001fee4d = t546;
    *(uint8_t*)0x7fff001fee4c = t547;
    *(uint8_t*)0x7fff001fee4b = t548;
    *(uint8_t*)0x7fff001fee4a = t549;
    *(uint8_t*)0x7fff001fee49 = t550;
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
    *(uint8_t*)0x7fff001fee77 = t551;
    *(uint8_t*)0x7fff001fee76 = t552;
    *(uint8_t*)0x7fff001fee75 = t553;
    *(uint8_t*)0x7fff001fee74 = t554;
    *(uint8_t*)0x7fff001fee73 = t555;
    *(uint8_t*)0x7fff001fee72 = t556;
    *(uint8_t*)0x7fff001fee71 = t557;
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
    *(uint8_t*)0x7fff001fee97 = t558;
    *(uint8_t*)0x7fff001fee96 = t559;
    *(uint8_t*)0x7fff001fee95 = t560;
    *(uint8_t*)0x7fff001fee94 = t561;
    *(uint8_t*)0x7fff001fee93 = t562;
    *(uint8_t*)0x7fff001fee92 = t563;
    *(uint8_t*)0x7fff001fee91 = t564;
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
    *(uint8_t*)0x7fff001feecf = t565;
    *(uint8_t*)0x7fff001feece = t566;
    *(uint8_t*)0x7fff001feecd = t567;
    *(uint8_t*)0x7fff001feecc = t568;
    *(uint8_t*)0x7fff001feecb = t569;
    *(uint8_t*)0x7fff001feeca = t570;
    *(uint8_t*)0x7fff001feec9 = t571;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t572;
    *(uint8_t*)0x7fff001fee26 = t573;
    *(uint8_t*)0x7fff001fee25 = t574;
    *(uint8_t*)0x7fff001fee24 = t575;
    *(uint8_t*)0x7fff001fee23 = t576;
    *(uint8_t*)0x7fff001fee22 = t577;
    *(uint8_t*)0x7fff001fee21 = t578;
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
    *(uint8_t*)0x7fff001fef2f = t579;
    *(uint8_t*)0x7fff001fef2e = t580;
    *(uint8_t*)0x7fff001fef2d = t581;
    *(uint8_t*)0x7fff001fef2c = t582;
    *(uint8_t*)0x7fff001fef2b = t583;
    *(uint8_t*)0x7fff001fef2a = t584;
    *(uint8_t*)0x7fff001fef29 = t585;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t586;
    *(uint8_t*)0x7fff001fef3e = t587;
    *(uint8_t*)0x7fff001fef3d = t588;
    *(uint8_t*)0x7fff001fef3c = t589;
    *(uint8_t*)0x7fff001fef3b = t590;
    *(uint8_t*)0x7fff001fef3a = t591;
    *(uint8_t*)0x7fff001fef39 = t592;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t593;
    *(uint8_t*)0x7fff001fef46 = t594;
    *(uint8_t*)0x7fff001fef45 = t595;
    *(uint8_t*)0x7fff001fef44 = t596;
    *(uint8_t*)0x7fff001fef43 = t597;
    *(uint8_t*)0x7fff001fef42 = t598;
    *(uint8_t*)0x7fff001fef41 = t599;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t600;
    *(uint8_t*)0x7fff001fef66 = t601;
    *(uint8_t*)0x7fff001fef65 = t602;
    *(uint8_t*)0x7fff001fef64 = t603;
    *(uint8_t*)0x7fff001fef63 = t604;
    *(uint8_t*)0x7fff001fef62 = t605;
    *(uint8_t*)0x7fff001fef61 = t606;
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
    *(uint8_t*)0x7fff001fef97 = t607;
    *(uint8_t*)0x7fff001fef96 = t608;
    *(uint8_t*)0x7fff001fef95 = t609;
    *(uint8_t*)0x7fff001fef94 = t610;
    *(uint8_t*)0x7fff001fef93 = t611;
    *(uint8_t*)0x7fff001fef92 = t612;
    *(uint8_t*)0x7fff001fef91 = t613;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t614;
    *(uint8_t*)0x7fff001fef9e = t615;
    *(uint8_t*)0x7fff001fef9d = t616;
    *(uint8_t*)0x7fff001fef9c = t617;
    *(uint8_t*)0x7fff001fef9b = t618;
    *(uint8_t*)0x7fff001fef9a = t619;
    *(uint8_t*)0x7fff001fef99 = t620;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t621;
    *(uint8_t*)0x7fff001fefb6 = t622;
    *(uint8_t*)0x7fff001fefb5 = t623;
    *(uint8_t*)0x7fff001fefb4 = t624;
    *(uint8_t*)0x7fff001fefb3 = t625;
    *(uint8_t*)0x7fff001fefb2 = t626;
    *(uint8_t*)0x7fff001fefb1 = t627;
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

    // 0x140466402: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14171f70e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14171f71f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d7e233: push rbp
    *(uint8_t*)0x7fff001fee37 = t600;
    *(uint8_t*)0x7fff001fee36 = t601;
    *(uint8_t*)0x7fff001fee35 = t602;
    *(uint8_t*)0x7fff001fee34 = t603;
    *(uint8_t*)0x7fff001fee33 = t604;
    *(uint8_t*)0x7fff001fee32 = t605;
    *(uint8_t*)0x7fff001fee31 = t606;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d7e26b: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v2811;

    // 0x141d7e272: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x40;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x3d;
    *(uint64_t*)0x7fff001fecb0 = v2792;

    // 0x141d7e298: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x63562f4c3dc5438f;

    // 0x141d7e29f: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v2878;

    // 0x141d7e2b2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x63562f4c3dc54390;

    // 0x141d7e2bc: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v2908;

    // 0x141d7e2cf: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xa7df20c39655f506;

    // 0x141d7e2d6: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v2940;

    // 0x141d7e2e5: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t628;
    *(uint8_t*)0x7fff001fed16 = t629;
    *(uint8_t*)0x7fff001fed15 = t630;
    *(uint8_t*)0x7fff001fed14 = t631;
    *(uint8_t*)0x7fff001fed13 = t632;
    *(uint8_t*)0x7fff001fed12 = t633;
    *(uint8_t*)0x7fff001fed11 = t634;
    *(uint64_t*)0x7fff001fed10 = v2953;

    // 0x141d7e2f8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xa7df20c39655f505;

    // 0x141d7e2fb: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0xd0;
    *(uint8_t*)0x7fff001fed2e = 0xde;
    *(uint8_t*)0x7fff001fed2d = 0x68;
    *(uint8_t*)0x7fff001fed2c = 0x15;
    *(uint8_t*)0x7fff001fed2b = 0x7e;
    *(uint8_t*)0x7fff001fed2a = 0x42;
    *(uint8_t*)0x7fff001fed29 = 0xe8;
    *(uint64_t*)0x7fff001fed28 = v2794;

    // 0x141d7e306: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v2994;

    // 0x141d7e31d: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = 0x93;
    *(uint8_t*)0x7fff001fecd6 = 0xa2;
    *(uint8_t*)0x7fff001fecd5 = 0x3;
    *(uint8_t*)0x7fff001fecd4 = 0xe6;
    *(uint64_t*)0x7fff001fecd0 = v3026;

    // 0x141d7e330: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v3007;

    // 0x141d7e33b: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t635;
    *(uint8_t*)0x7fff001fed0e = t636;
    *(uint8_t*)0x7fff001fed0d = t637;
    *(uint8_t*)0x7fff001fed0c = t638;
    *(uint8_t*)0x7fff001fed0b = t639;
    *(uint8_t*)0x7fff001fed0a = t640;
    *(uint8_t*)0x7fff001fed09 = t641;
    *(uint64_t*)0x7fff001fed08 = v3072;

    // 0x141d7e372: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x82;
    *(uint8_t*)0x7fff001fec46 = 0x60;
    *(uint8_t*)0x7fff001fec45 = 0x97;
    *(uint8_t*)0x7fff001fec44 = 0x9e;
    *(uint8_t*)0x7fff001fec43 = 0xcc;
    *(uint8_t*)0x7fff001fec42 = 0x87;
    *(uint8_t*)0x7fff001fec41 = 0x80;
    *(uint64_t*)0x7fff001fec40 = v3118;

    // 0x141d7e38b: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t642;
    *(uint8_t*)0x7fff001fecc6 = t643;
    *(uint8_t*)0x7fff001fecc5 = t644;
    *(uint8_t*)0x7fff001fecc4 = t645;
    *(uint8_t*)0x7fff001fecc3 = t646;
    *(uint8_t*)0x7fff001fecc2 = t647;
    *(uint8_t*)0x7fff001fecc1 = t648;
    *(uint64_t*)0x7fff001fecc0 = v3143;

    // 0x141d7e396: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x7;
    *(uint8_t*)0x7fff001fec7e = 0x12;
    *(uint8_t*)0x7fff001fec7d = 0x6a;
    *(uint8_t*)0x7fff001fec7c = 0x52;
    *(uint8_t*)0x7fff001fec7b = 0x42;
    *(uint8_t*)0x7fff001fec7a = 0xcc;
    *(uint8_t*)0x7fff001fec79 = 0x7e;
    *(uint64_t*)0x7fff001fec78 = v3163;

    // 0x141d7e3a2: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = t649;
    *(uint8_t*)0x7fff001fec2e = t650;
    *(uint8_t*)0x7fff001fec2d = t651;
    *(uint8_t*)0x7fff001fec2c = t652;
    *(uint8_t*)0x7fff001fec2b = t653;
    *(uint8_t*)0x7fff001fec2a = t654;
    *(uint8_t*)0x7fff001fec29 = t655;
    *(uint64_t*)0x7fff001fec28 = v3176;

    // 0x141d7e3ae: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = t656;
    *(uint8_t*)0x7fff001fec26 = t657;
    *(uint8_t*)0x7fff001fec25 = t658;
    *(uint8_t*)0x7fff001fec24 = t659;
    *(uint8_t*)0x7fff001fec23 = t660;
    *(uint8_t*)0x7fff001fec22 = t661;
    *(uint8_t*)0x7fff001fec21 = t662;
    *(uint64_t*)0x7fff001fec20 = v3189;

    // 0x141d7e3ba: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v3202;

    // 0x141d7e3ce: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = t663;
    *(uint8_t*)0x7fff001fec1e = t664;
    *(uint8_t*)0x7fff001fec1d = t665;
    *(uint8_t*)0x7fff001fec1c = t666;
    *(uint8_t*)0x7fff001fec1b = t667;
    *(uint8_t*)0x7fff001fec1a = t668;
    *(uint8_t*)0x7fff001fec19 = t669;
    *(uint64_t*)0x7fff001fec18 = v3217;

    // 0x141d7e3dd: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xf0;
    *(uint64_t*)0x7fff001fed00 = v3230;

    // 0x141d7e3ec: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = t670;
    *(uint8_t*)0x7fff001fec16 = t671;
    *(uint8_t*)0x7fff001fec15 = t672;
    *(uint8_t*)0x7fff001fec14 = t673;
    *(uint8_t*)0x7fff001fec13 = t674;
    *(uint8_t*)0x7fff001fec12 = t675;
    *(uint8_t*)0x7fff001fec11 = t676;
    *(uint64_t*)0x7fff001fec10 = v3243;

    // 0x141d7e403: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = t677;
    *(uint8_t*)0x7fff001fec0e = t678;
    *(uint8_t*)0x7fff001fec0d = t679;
    *(uint8_t*)0x7fff001fec0c = t680;
    *(uint8_t*)0x7fff001fec0b = t681;
    *(uint8_t*)0x7fff001fec0a = t682;
    *(uint8_t*)0x7fff001fec09 = t683;
    *(uint64_t*)0x7fff001fec08 = v3258;

    // 0x141d7e412: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v3271;

    // 0x141d7e421: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v3284;

    // 0x141d7e430: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = t684;
    *(uint8_t*)0x7fff001febf6 = t685;
    *(uint8_t*)0x7fff001febf5 = t686;
    *(uint8_t*)0x7fff001febf4 = t687;
    *(uint8_t*)0x7fff001febf3 = t688;
    *(uint8_t*)0x7fff001febf2 = t689;
    *(uint8_t*)0x7fff001febf1 = t690;
    *(uint64_t*)0x7fff001febf0 = v3297;

    // 0x141d7e447: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = t691;
    *(uint8_t*)0x7fff001febee = t692;
    *(uint8_t*)0x7fff001febed = t693;
    *(uint8_t*)0x7fff001febec = t694;
    *(uint8_t*)0x7fff001febeb = t695;
    *(uint8_t*)0x7fff001febea = t696;
    *(uint8_t*)0x7fff001febe9 = t697;
    *(uint64_t*)0x7fff001febe8 = v3312;

    // 0x141d7e46d: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t698;
    *(uint8_t*)0x7fff001fecce = t699;
    *(uint8_t*)0x7fff001feccd = t700;
    *(uint8_t*)0x7fff001feccc = t701;
    *(uint8_t*)0x7fff001feccb = t702;
    *(uint8_t*)0x7fff001fecca = t703;
    *(uint8_t*)0x7fff001fecc9 = t704;
    *(uint64_t*)0x7fff001fecc8 = v3139;

    // 0x141d7e47f: mov qword ptr [rbp - 0x1f8], r10
    *(uint8_t*)0x7fff001fec3f = t705;
    *(uint8_t*)0x7fff001fec3e = t706;
    *(uint8_t*)0x7fff001fec3d = t707;
    *(uint8_t*)0x7fff001fec3c = t708;
    *(uint8_t*)0x7fff001fec3b = t709;
    *(uint8_t*)0x7fff001fec3a = t710;
    *(uint8_t*)0x7fff001fec39 = t711;
    *(uint64_t*)0x7fff001fec38 = v3369;

    // 0x141d7e48b: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t712;
    *(uint8_t*)0x7fff001fed96 = t713;
    *(uint8_t*)0x7fff001fed95 = t714;
    *(uint8_t*)0x7fff001fed94 = t715;
    *(uint8_t*)0x7fff001fed93 = t716;
    *(uint8_t*)0x7fff001fed92 = t717;
    *(uint8_t*)0x7fff001fed91 = t718;
    *(uint64_t*)0x7fff001fed90 = v3310;

    // 0x141d7e492: mov ecx, edi
    *(bytes<0>*)<sym> = t719;

    // 0x141d7e494: and ecx, ebx
    *(bytes<0>*)<sym> = t720;

    // 0x141d7e496: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = t721;
    *(uint8_t*)0x7fff001fedda = t722;
    *(uint8_t*)0x7fff001fedd9 = t723;
    *(uint32_t*)0x7fff001fedd8 = v3400;

    // 0x141d7e499: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3256;

    // 0x141d7e4a4: mov dword ptr [rbp - 0x178], ecx
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x141d7e4aa: lea r11d, [rdi + rdx]
    *(bytes<0>*)<sym> = t719;

    // 0x141d7e4b1: and edx, ebx
    *(bytes<0>*)<sym> = t724;

    // 0x141d7e4b3: mov dword ptr [rbp - 0x18], edx
    *(uint8_t*)0x7fff001fee1b = t725;
    *(uint8_t*)0x7fff001fee1a = t726;
    *(uint8_t*)0x7fff001fee19 = t727;
    *(uint32_t*)0x7fff001fee18 = v3447;

    // 0x141d7e4b6: mov ecx, r13d
    *(bytes<0>*)<sym> = t728;

    // 0x141d7e4b9: and ecx, ebx
    *(bytes<0>*)<sym> = t729;

    // 0x141d7e4bb: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = t730;
    *(uint8_t*)0x7fff001fedfa = t731;
    *(uint8_t*)0x7fff001fedf9 = t732;
    *(uint32_t*)0x7fff001fedf8 = v3465;

    // 0x141d7e4d4: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = t733;
    *(uint8_t*)0x7fff001fec36 = t734;
    *(uint8_t*)0x7fff001fec35 = t735;
    *(uint8_t*)0x7fff001fec34 = t736;
    *(uint8_t*)0x7fff001fec33 = t737;
    *(uint8_t*)0x7fff001fec32 = t738;
    *(uint8_t*)0x7fff001fec31 = t739;
    *(uint64_t*)0x7fff001fec30 = v3486;

    // 0x141d7e508: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t740;
    *(uint8_t*)0x7fff001fecde = t741;
    *(uint8_t*)0x7fff001fecdd = t742;
    *(uint8_t*)0x7fff001fecdc = t743;
    *(uint8_t*)0x7fff001fecdb = t744;
    *(uint8_t*)0x7fff001fecda = t745;
    *(uint8_t*)0x7fff001fecd9 = t746;
    *(uint64_t*)0x7fff001fecd8 = v3555;

    // 0x141d7e515: mov qword ptr [rbp - 0x1a8], r12
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x7f;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x1f;
    *(uint8_t*)0x7fff001fec89 = 0xee;
    *(uint64_t*)0x7fff001fec88 = v2673;

    // 0x141d7e52c: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3615;

    // 0x141d7e53e: and ebx, r13d
    *(bytes<0>*)<sym> = t747;

    // 0x141d7e541: add ebx, ebx
    *(bytes<0>*)<sym> = t748;

    // 0x141d7e543: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = t749;
    *(uint8_t*)0x7fff001fece6 = t750;
    *(uint8_t*)0x7fff001fece5 = t751;
    *(uint8_t*)0x7fff001fece4 = t752;
    *(uint8_t*)0x7fff001fece3 = t716;
    *(uint8_t*)0x7fff001fece2 = t717;
    *(uint8_t*)0x7fff001fece1 = t718;
    *(uint64_t*)0x7fff001fece0 = v3443;

    // 0x141d7e558: lea eax, [rdx + r13*2]
    *(bytes<0>*)<sym> = t753;

    // 0x141d7e55f: sub eax, ebx
    *(bytes<0>*)<sym> = t754;

    // 0x141d7e561: lea edi, [r11 + r13]
    *(bytes<0>*)<sym> = t755;

    // 0x141d7e56a: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3670;

    // 0x141d7e571: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v3499;

    // 0x141d7e578: add edi, 0x7842bf
    *(bytes<0>*)<sym> = t756;

    // 0x141d7e57e: sub edi, ebx
    *(bytes<0>*)<sym> = t757;

    // 0x141d7e583: and edi, r8d
    *(bytes<0>*)<sym> = t758;

    // 0x141d7e586: add edi, edi
    *(bytes<0>*)<sym> = t759;

    // 0x141d7e58e: add eax, r10d
    *(bytes<0>*)<sym> = t760;

    // 0x141d7e594: sub eax, edi
    *(bytes<0>*)<sym> = t761;

    // 0x141d7e5a5: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3833;

    // 0x141d7e5a9: and r12d, eax
    *(bytes<0>*)<sym> = t724;

    // 0x141d7e5ac: and r11d, eax
    *(bytes<0>*)<sym> = t762;

    // 0x141d7e5af: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t763;
    *(uint8_t*)0x7fff001fedee = t764;
    *(uint8_t*)0x7fff001feded = t765;
    *(uint8_t*)0x7fff001fedec = t766;
    *(uint8_t*)0x7fff001fedeb = t767;
    *(uint8_t*)0x7fff001fedea = t768;
    *(uint8_t*)0x7fff001fede9 = t769;
    *(uint64_t*)0x7fff001fede8 = v3860;

    // 0x141d7e5b3: and r13d, eax
    *(bytes<0>*)<sym> = t770;

    // 0x141d7e5b6: mov dword ptr [rbp - 0x40], r13d
    *(uint8_t*)0x7fff001fedf3 = t771;
    *(uint8_t*)0x7fff001fedf2 = t772;
    *(uint8_t*)0x7fff001fedf1 = t773;
    *(uint32_t*)0x7fff001fedf0 = v3878;

    // 0x141d7e5ba: and r10d, eax
    *(bytes<0>*)<sym> = t774;

    // 0x141d7e5bd: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t775;
    *(uint8_t*)0x7fff001fee2e = t776;
    *(uint8_t*)0x7fff001fee2d = t777;
    *(uint8_t*)0x7fff001fee2c = t778;
    *(uint8_t*)0x7fff001fee2b = t779;
    *(uint8_t*)0x7fff001fee2a = t780;
    *(uint8_t*)0x7fff001fee29 = t781;
    *(uint64_t*)0x7fff001fee28 = v3894;

    // 0x141d7e5d2: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3916;

    // 0x141d7e5df: mov dword ptr [rbp - 0x19c], r10d
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint32_t*)0x7fff001fec94 = 0x0;

    // 0x141d7e5f1: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t782;
    *(uint8_t*)0x7fff001feda6 = t783;
    *(uint8_t*)0x7fff001feda5 = t784;
    *(uint8_t*)0x7fff001feda4 = t785;
    *(uint8_t*)0x7fff001feda3 = t786;
    *(uint8_t*)0x7fff001feda2 = t787;
    *(uint8_t*)0x7fff001feda1 = t788;
    *(uint64_t*)0x7fff001feda0 = v3952;

    // 0x141d7e5f8: mov r10d, eax
    *(bytes<0>*)<sym> = t789;

    // 0x141d7e5fb: and r10d, r11d
    *(bytes<0>*)<sym> = t790;

    // 0x141d7e5fe: mov dword ptr [rbp - 0xe0], r10d
    *(uint8_t*)0x7fff001fed53 = t791;
    *(uint8_t*)0x7fff001fed52 = t792;
    *(uint8_t*)0x7fff001fed51 = t793;
    *(uint32_t*)0x7fff001fed50 = v3973;

    // 0x141d7e60c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t794;
    *(uint8_t*)0x7fff001fedc6 = t795;
    *(uint8_t*)0x7fff001fedc5 = t796;
    *(uint8_t*)0x7fff001fedc4 = t797;
    *(uint8_t*)0x7fff001fedc3 = t798;
    *(uint8_t*)0x7fff001fedc2 = t799;
    *(uint8_t*)0x7fff001fedc1 = t800;
    *(uint64_t*)0x7fff001fedc0 = v3990;

    // 0x141d7e610: and eax, r11d
    *(bytes<0>*)<sym> = t801;

    // 0x141d7e613: mov dword ptr [rbp - 0x148], eax
    *(uint8_t*)0x7fff001feceb = t802;
    *(uint8_t*)0x7fff001fecea = t803;
    *(uint8_t*)0x7fff001fece9 = t804;
    *(uint32_t*)0x7fff001fece8 = v4008;

    // 0x141d7e61d: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4023;

    // 0x141d7e625: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v4041;

    // 0x141d7e62e: cmp dword ptr [rbp - 0x58], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7e634: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4076;

    // 0x141d7e63d: cmp r14d, r12d
    *(bytes<0>*)<sym> = t805;

    // 0x141d7e643: mov dword ptr [rbp - 0x24], eax
    *(uint8_t*)0x7fff001fee0c = t806;
    *(uint32_t*)0x7fff001fee0c = t807;

    // 0x141d7e64b: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7e650: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4129;

    // 0x141d7e659: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7e65f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4156;

    // 0x141d7e663: and edx, r11d
    *(bytes<0>*)<sym> = t724;

    // 0x141d7e668: cmp ecx, edx
    *(bytes<0>*)<sym> = t808;

    // 0x141d7e66d: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4192;

    // 0x141d7e674: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3607;

    // 0x141d7e691: cmp edi, r10d
    *(bytes<0>*)<sym> = 0xff87bd41;

    // 0x141d7e69d: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t809;
    *(uint8_t*)0x7fff001fed7e = t810;
    *(uint8_t*)0x7fff001fed7d = t811;
    *(uint8_t*)0x7fff001fed7c = t812;
    *(uint8_t*)0x7fff001fed7b = t813;
    *(uint8_t*)0x7fff001fed7a = t814;
    *(uint8_t*)0x7fff001fed79 = t815;
    *(uint64_t*)0x7fff001fed78 = v3713;

    // 0x141d7e6a4: lea ecx, [r9 + r8]
    *(bytes<0>*)<sym> = t816;

    // 0x141d7e6a8: add ecx, 0x7842bf
    *(bytes<0>*)<sym> = t817;

    // 0x141d7e6b0: and edi, r11d
    *(bytes<0>*)<sym> = t818;

    // 0x141d7e6b9: cmp edx, edi
    *(bytes<0>*)<sym> = t819;

    // 0x141d7e6c1: cmp edx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t820;

    // 0x141d7e6c7: mov dword ptr [rbp - 0xb0], eax
    *(uint32_t*)0x7fff001fed80 = t821;

    // 0x141d7e6cd: sub ecx, ebx
    *(bytes<0>*)<sym> = t822;

    // 0x141d7e6cf: and ecx, r11d
    *(bytes<0>*)<sym> = t823;

    // 0x141d7e6d5: cmp ecx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t824;

    // 0x141d7e6dc: mov qword ptr [rbp - 0xd8], r14
    *(uint64_t*)0x7fff001fed58 = v4372;

    // 0x141d7e6ea: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t825;
    *(uint8_t*)0x7fff001fedb6 = t826;
    *(uint8_t*)0x7fff001fedb5 = t827;
    *(uint8_t*)0x7fff001fedb4 = t828;
    *(uint8_t*)0x7fff001fedb3 = t829;
    *(uint8_t*)0x7fff001fedb2 = t830;
    *(uint8_t*)0x7fff001fedb1 = t831;
    *(uint64_t*)0x7fff001fedb0 = v4385;

    // 0x141d7e6f4: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4260;

    // 0x141d7e6ff: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v4425;

    // 0x141d7e710: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x3e;
    *(uint8_t*)0x7fff001fec51 = 0xf4;
    *(uint64_t*)0x7fff001fec50 = v4448;

    // 0x141d7e71f: and eax, r8d
    *(bytes<0>*)<sym> = t832;

    // 0x141d7e722: mov dword ptr [rbp - 0x38], eax
    *(uint8_t*)0x7fff001fedfb = t833;
    *(uint8_t*)0x7fff001fedfa = t834;
    *(uint8_t*)0x7fff001fedf9 = t835;
    *(uint32_t*)0x7fff001fedf8 = v4476;

    // 0x141d7e728: cmp ecx, edi
    *(bytes<0>*)<sym> = t836;

    // 0x141d7e73c: lea eax, [r10 + rdx]
    *(bytes<0>*)<sym> = t837;

    // 0x141d7e740: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t838;
    *(uint8_t*)0x7fff001fede6 = t839;
    *(uint8_t*)0x7fff001fede5 = t840;
    *(uint8_t*)0x7fff001fede4 = t841;
    *(uint8_t*)0x7fff001fede3 = t842;
    *(uint8_t*)0x7fff001fede2 = t843;
    *(uint8_t*)0x7fff001fede1 = t844;
    *(uint64_t*)0x7fff001fede0 = v4513;

    // 0x141d7e748: lea ebx, [rax + r12*2]
    *(bytes<0>*)<sym> = t845;

    // 0x141d7e75c: mov edi, dword ptr [rbp - 0x24]
    *(bytes<0>*)<sym> = t807;

    // 0x141d7e75f: add ebx, edi
    *(bytes<0>*)<sym> = t846;

    // 0x141d7e774: add ebx, eax
    *(bytes<0>*)<sym> = t847;

    // 0x141d7e77c: mov qword ptr [rbp - 0x1c8], r9
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v4314;

    // 0x141d7e783: add ebx, r9d
    *(bytes<0>*)<sym> = t848;

    // 0x141d7e786: add ebx, r14d
    *(bytes<0>*)<sym> = t849;

    // 0x141d7e789: add ebx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t850;

    // 0x141d7e78f: sub ebx, r11d
    *(bytes<0>*)<sym> = t851;

    // 0x141d7e792: mov r15d, r11d
    *(bytes<0>*)<sym> = t852;

    // 0x141d7e795: mov dword ptr [rbp - 0x198], r11d
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = t853;
    *(uint32_t*)0x7fff001fec98 = t852;

    // 0x141d7e7a0: sub ebx, r11d
    *(bytes<0>*)<sym> = t854;

    // 0x141d7e7a9: cmp r14d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t855;

    // 0x141d7e7b1: mov dword ptr [rbp - 0x78], esi
    *(uint32_t*)0x7fff001fedb8 = t856;

    // 0x141d7e7b4: lea esi, [rdx + r12]
    *(bytes<0>*)<sym> = t857;

    // 0x141d7e7b8: add esi, r10d
    *(bytes<0>*)<sym> = t858;

    // 0x141d7e7c8: add esi, edi
    *(bytes<0>*)<sym> = t859;

    // 0x141d7e7cf: add esi, eax
    *(bytes<0>*)<sym> = t860;

    // 0x141d7e7de: shr edi, 0x18
    *(bytes<0>*)<sym> = t861;

    // 0x141d7e7e1: add esi, r9d
    *(bytes<0>*)<sym> = t862;

    // 0x141d7e7e4: add r11d, r15d
    *(bytes<0>*)<sym> = t863;

    // 0x141d7e7ec: sub eax, r11d
    *(bytes<0>*)<sym> = t864;

    // 0x141d7e7ef: mov dword ptr [rbp - 0x194], eax
    *(uint8_t*)0x7fff001fec9f = t865;
    *(uint8_t*)0x7fff001fec9e = t866;
    *(uint8_t*)0x7fff001fec9d = t867;
    *(uint8_t*)0x7fff001fec9c = t868;
    *(uint32_t*)0x7fff001fec9c = v4826;

    // 0x141d7e7f5: mov dword ptr [rbp - 0x38], r11d
    *(uint8_t*)0x7fff001fedfb = t869;
    *(uint8_t*)0x7fff001fedfa = t870;
    *(uint8_t*)0x7fff001fedf9 = t871;
    *(uint32_t*)0x7fff001fedf8 = v4815;

    // 0x141d7e800: lea edx, [rsi + rcx]
    *(bytes<0>*)<sym> = t872;

    // 0x141d7e803: add edx, eax
    *(bytes<0>*)<sym> = t873;

    // 0x141d7e805: lea ecx, [rdi + rdx*2]
    *(bytes<0>*)<sym> = t874;

    // 0x141d7e808: and ecx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t875;

    // 0x141d7e80b: mov dword ptr [rbp - 0x140], ecx
    *(uint8_t*)0x7fff001fecf3 = t876;
    *(uint8_t*)0x7fff001fecf2 = t877;
    *(uint8_t*)0x7fff001fecf1 = t878;
    *(uint32_t*)0x7fff001fecf0 = v4866;

    // 0x141d7e816: add ebx, eax
    *(bytes<0>*)<sym> = t879;

    // 0x141d7e81a: sub ebx, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t880;

    // 0x141d7e81d: sub ebx, ecx
    *(bytes<0>*)<sym> = t881;

    // 0x141d7e829: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = t882;
    *(uint8_t*)0x7fff001fee2e = t883;
    *(uint8_t*)0x7fff001fee2d = t884;
    *(uint8_t*)0x7fff001fee2c = t885;
    *(uint8_t*)0x7fff001fee2b = t886;
    *(uint8_t*)0x7fff001fee2a = t887;
    *(uint8_t*)0x7fff001fee29 = t888;
    *(uint64_t*)0x7fff001fee28 = v4921;

    // 0x141d7e841: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4957;

    // 0x141d7e845: neg r11d
    *(bytes<0>*)<sym> = t889;

    // 0x141d7e848: mov dword ptr [rbp - 0x18c], r11d
    *(uint8_t*)0x7fff001feca7 = t890;
    *(uint8_t*)0x7fff001feca6 = t891;
    *(uint8_t*)0x7fff001feca5 = t892;
    *(uint8_t*)0x7fff001feca4 = t893;
    *(uint32_t*)0x7fff001feca4 = v4975;

    // 0x141d7e854: and edx, eax
    *(bytes<0>*)<sym> = t894;

    // 0x141d7e856: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = t895;
    *(uint8_t*)0x7fff001fec66 = t896;
    *(uint8_t*)0x7fff001fec65 = t897;
    *(uint8_t*)0x7fff001fec64 = t898;
    *(uint8_t*)0x7fff001fec63 = t899;
    *(uint8_t*)0x7fff001fec62 = t900;
    *(uint8_t*)0x7fff001fec61 = t901;
    *(uint64_t*)0x7fff001fec60 = v4994;

    // 0x141d7e85d: and edi, eax
    *(bytes<0>*)<sym> = t902;

    // 0x141d7e85f: mov dword ptr [rbp - 0x190], edi
    *(uint8_t*)0x7fff001feca3 = t903;
    *(uint8_t*)0x7fff001feca2 = t904;
    *(uint8_t*)0x7fff001feca1 = t905;
    *(uint8_t*)0x7fff001feca0 = t906;
    *(uint32_t*)0x7fff001feca0 = v5012;

    // 0x141d7e865: and r9d, eax
    *(bytes<0>*)<sym> = t907;

    // 0x141d7e868: mov dword ptr [rbp - 0x188], r9d
    *(uint8_t*)0x7fff001fecab = t908;
    *(uint8_t*)0x7fff001fecaa = t909;
    *(uint8_t*)0x7fff001feca9 = t910;
    *(uint8_t*)0x7fff001feca8 = t911;
    *(uint32_t*)0x7fff001feca8 = v5027;

    // 0x141d7e880: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v5046;

    // 0x141d7e892: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t912;
    *(uint8_t*)0x7fff001fedb6 = t913;
    *(uint8_t*)0x7fff001fedb5 = t914;
    *(uint8_t*)0x7fff001fedb4 = t915;
    *(uint8_t*)0x7fff001fedb3 = t916;
    *(uint8_t*)0x7fff001fedb2 = t917;
    *(uint8_t*)0x7fff001fedb1 = t918;
    *(uint64_t*)0x7fff001fedb0 = v5066;

    // 0x141d7e89e: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5086;

    // 0x141d7e8aa: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5106;

    // 0x141d7e8b9: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t919;
    *(uint8_t*)0x7fff001fec5e = t920;
    *(uint8_t*)0x7fff001fec5d = t921;
    *(uint8_t*)0x7fff001fec5c = t922;
    *(uint8_t*)0x7fff001fec5b = t923;
    *(uint8_t*)0x7fff001fec5a = t924;
    *(uint8_t*)0x7fff001fec59 = t925;
    *(uint64_t*)0x7fff001fec58 = v5126;

    // 0x141d7e8ca: and eax, r9d
    *(bytes<0>*)<sym> = t926;

    // 0x141d7e8cf: cmp dword ptr [rbp - 0xe0], eax
    *(bytes<0>*)<sym> = t927;

    // 0x141d7e8e5: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7e8f2: or eax, edi
    *(bytes<0>*)<sym> = t928;

    // 0x141d7e8f4: mov dword ptr [rbp - 0xc8], eax
    *(uint32_t*)0x7fff001fed68 = v5208;

    // 0x141d7e900: mov eax, dword ptr [rbp - 0x24]
    *(bytes<0>*)<sym> = t807;

    // 0x141d7e903: add ecx, eax
    *(bytes<0>*)<sym> = t929;

    // 0x141d7e90e: and ebx, r9d
    *(bytes<0>*)<sym> = t930;

    // 0x141d7e91d: cmp edi, ebx
    *(bytes<0>*)<sym> = t931;

    // 0x141d7e923: add edx, eax
    *(bytes<0>*)<sym> = t929;

    // 0x141d7e927: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = t932;

    // 0x141d7e930: and ebx, eax
    *(bytes<0>*)<sym> = t933;

    // 0x141d7e932: or ebx, r10d
    *(bytes<0>*)<sym> = t934;

    // 0x141d7e935: mov dword ptr [rbp - 0x24], ebx
    *(uint8_t*)0x7fff001fee0f = t935;
    *(uint8_t*)0x7fff001fee0e = t936;
    *(uint8_t*)0x7fff001fee0d = t937;
    *(uint8_t*)0x7fff001fee0c = t938;
    *(uint32_t*)0x7fff001fee0c = v5338;

    // 0x141d7e963: mov dword ptr [rbp - 0x138], r8d
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x141d7e96d: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7e983: mov dword ptr [rbp - 0x184], r14d
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint32_t*)0x7fff001fecac = 0x0;

    // 0x141d7e991: lea edi, [r11 + rcx]
    *(bytes<0>*)<sym> = t939;

    // 0x141d7e999: add ecx, r11d
    *(bytes<0>*)<sym> = t940;

    // 0x141d7e9a2: and r11d, r9d
    *(bytes<0>*)<sym> = t941;

    // 0x141d7e9a8: cmp edx, r11d
    *(bytes<0>*)<sym> = t942;

    // 0x141d7e9b1: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t943;

    // 0x141d7e9ba: and edx, eax
    *(bytes<0>*)<sym> = t944;

    // 0x141d7e9bc: or edx, r13d
    *(bytes<0>*)<sym> = t945;

    // 0x141d7e9cb: cmp dword ptr [rbp - 0xbc], ebx
    *(bytes<0>*)<sym> = 0xffc10b18;

    // 0x141d7e9d7: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5566;

    // 0x141d7e9ec: lea edx, [r8 + r9]
    *(bytes<0>*)<sym> = t946;

    // 0x141d7e9f5: and edx, eax
    *(bytes<0>*)<sym> = t947;

    // 0x141d7e9ff: cmp edx, r11d
    *(bytes<0>*)<sym> = t948;

    // 0x141d7ea0c: and edi, r8d
    *(bytes<0>*)<sym> = t949;

    // 0x141d7ea0f: add r8d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t950;

    // 0x141d7ea1b: add edx, r8d
    *(bytes<0>*)<sym> = t951;

    // 0x141d7ea1e: and edx, eax
    *(bytes<0>*)<sym> = t952;

    // 0x141d7ea29: cmp r12d, edx
    *(bytes<0>*)<sym> = t953;

    // 0x141d7ea2f: or eax, edi
    *(bytes<0>*)<sym> = t954;

    // 0x141d7ea31: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = t955;
    *(uint8_t*)0x7fff001fee1a = t956;
    *(uint8_t*)0x7fff001fee19 = t957;
    *(uint32_t*)0x7fff001fee18 = v5682;

    // 0x141d7ea53: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t958;
    *(uint8_t*)0x7fff001fed66 = t959;
    *(uint8_t*)0x7fff001fed65 = t960;
    *(uint8_t*)0x7fff001fed64 = t961;
    *(uint8_t*)0x7fff001fed63 = t962;
    *(uint8_t*)0x7fff001fed62 = t963;
    *(uint8_t*)0x7fff001fed61 = t964;
    *(uint64_t*)0x7fff001fed60 = v5720;

    // 0x141d7ea66: mov dword ptr [rbp - 0xbc], ebx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x19;
    *(uint8_t*)0x7fff001fed74 = 0x2e;
    *(uint32_t*)0x7fff001fed74 = 0x192e;

    // 0x141d7ea6c: and edi, r9d
    *(bytes<0>*)<sym> = t965;

    // 0x141d7ea6f: mov dword ptr [rbp - 0x30], edi
    *(uint8_t*)0x7fff001fee03 = t966;
    *(uint8_t*)0x7fff001fee02 = t967;
    *(uint8_t*)0x7fff001fee01 = t968;
    *(uint32_t*)0x7fff001fee00 = v5759;

    // 0x141d7ea79: add ecx, r9d
    *(bytes<0>*)<sym> = t969;

    // 0x141d7ea7e: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t970;

    // 0x141d7ea87: add r8d, dword ptr [rbp - 0x194]
    *(bytes<0>*)<sym> = t971;

    // 0x141d7ea8e: and eax, r9d
    *(bytes<0>*)<sym> = t972;

    // 0x141d7ea96: and r8d, ecx
    *(bytes<0>*)<sym> = t973;

    // 0x141d7eaa2: cmp r8d, r10d
    *(bytes<0>*)<sym> = t974;

    // 0x141d7eaa9: or edi, eax
    *(bytes<0>*)<sym> = t975;

    // 0x141d7eaab: mov dword ptr [rbp - 0x70], edi
    *(uint8_t*)0x7fff001fedc3 = t976;
    *(uint8_t*)0x7fff001fedc2 = t977;
    *(uint8_t*)0x7fff001fedc1 = t978;
    *(uint32_t*)0x7fff001fedc0 = v5847;

    // 0x141d7eab0: cmp r8d, edx
    *(bytes<0>*)<sym> = t979;

    // 0x141d7eab8: test dword ptr [rbp - 0x18c], 0x1ffffff
    *(bytes<0>*)<sym> = t980;

    // 0x141d7eac5: and ebx, dword ptr [rbp - 0x198]
    *(bytes<0>*)<sym> = t981;

    // 0x141d7eacb: or ebx, eax
    *(bytes<0>*)<sym> = t982;

    // 0x141d7ead5: cmp r12d, edi
    *(bytes<0>*)<sym> = t983;

    // 0x141d7eadb: sub esi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t984;

    // 0x141d7eade: mov edx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t821;

    // 0x141d7eae4: add r9d, edx
    *(bytes<0>*)<sym> = t985;

    // 0x141d7eae7: add r9d, esi
    *(bytes<0>*)<sym> = t986;

    // 0x141d7eaea: and r9d, ecx
    *(bytes<0>*)<sym> = t987;

    // 0x141d7eaef: cmp r9d, r15d
    *(bytes<0>*)<sym> = t988;

    // 0x141d7eaf5: and ecx, edx
    *(bytes<0>*)<sym> = t989;

    // 0x141d7eaf7: or ecx, eax
    *(bytes<0>*)<sym> = t990;

    // 0x141d7eaf9: mov edx, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t856;

    // 0x141d7eb02: add eax, edx
    *(bytes<0>*)<sym> = t991;

    // 0x141d7eb04: neg eax
    *(bytes<0>*)<sym> = t992;

    // 0x141d7eb0a: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t993;

    // 0x141d7eb13: and eax, edx
    *(bytes<0>*)<sym> = t994;

    // 0x141d7eb17: cmp dword ptr [rbp - 0x188], edi
    *(bytes<0>*)<sym> = t995;

    // 0x141d7eb21: or esi, eax
    *(bytes<0>*)<sym> = t996;

    // 0x141d7eb26: shr r12d, 0x18
    *(bytes<0>*)<sym> = t997;

    // 0x141d7eb38: lea r15d, [r9 + r8]
    *(bytes<0>*)<sym> = t998;

    // 0x141d7eb40: add r15d, edx
    *(bytes<0>*)<sym> = t999;

    // 0x141d7eb58: add r15d, r10d
    *(bytes<0>*)<sym> = t1000;

    // 0x141d7eb5b: add r15d, r11d
    *(bytes<0>*)<sym> = t1001;

    // 0x141d7eb62: add r15d, r11d
    *(bytes<0>*)<sym> = t1002;

    // 0x141d7eb72: add r15d, r13d
    *(bytes<0>*)<sym> = t1003;

    // 0x141d7eb7c: add r15d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t1004;

    // 0x141d7eb80: sub r15d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t1005;

    // 0x141d7eb84: add r15d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t1006;

    // 0x141d7eb88: sub r15d, ebx
    *(bytes<0>*)<sym> = t1007;

    // 0x141d7eb8b: lea r15d, [r12 + r15*2]
    *(bytes<0>*)<sym> = t1008;

    // 0x141d7eb8f: and r15d, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t1009;

    // 0x141d7eb96: add r15d, esi
    *(bytes<0>*)<sym> = t1010;

    // 0x141d7eb99: lea esi, [r8 + r9*2]
    *(bytes<0>*)<sym> = t1011;

    // 0x141d7eb9d: add esi, edx
    *(bytes<0>*)<sym> = t1012;

    // 0x141d7eba3: add esi, r10d
    *(bytes<0>*)<sym> = t1013;

    // 0x141d7eba6: add esi, dword ptr [rbp - 0xbc]
    *(bytes<0>*)<sym> = t1014;

    // 0x141d7ebac: add esi, r11d
    *(bytes<0>*)<sym> = t1015;

    // 0x141d7ebb8: add esi, r13d
    *(bytes<0>*)<sym> = t1016;

    // 0x141d7ebc1: add esi, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t1017;

    // 0x141d7ebc4: sub esi, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t1018;

    // 0x141d7ebc7: add esi, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t1019;

    // 0x141d7ebca: sub esi, ebx
    *(bytes<0>*)<sym> = t1020;

    // 0x141d7ebcc: add esi, ecx
    *(bytes<0>*)<sym> = t1021;

    // 0x141d7ebce: sub esi, r15d
    *(bytes<0>*)<sym> = t1022;

    // 0x141d7ec36: lea ecx, [rax + r8]
    *(bytes<0>*)<sym> = t1023;

    // 0x141d7ec40: and ecx, r14d
    *(bytes<0>*)<sym> = t1024;

    // 0x141d7ec4c: cmp ecx, r8d
    *(bytes<0>*)<sym> = t1025;

    // 0x141d7ec53: add edi, esi
    *(bytes<0>*)<sym> = t1026;

    // 0x141d7ec5b: add r8d, edi
    *(bytes<0>*)<sym> = t1027;

    // 0x141d7ec6e: shl edx, 0xe
    *(bytes<0>*)<sym> = t1028;

    // 0x141d7ec75: or eax, edx
    *(bytes<0>*)<sym> = t1029;

    // 0x141d7ec77: and ebx, r14d
    *(bytes<0>*)<sym> = t1030;

    // 0x141d7ec7c: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t1031;

    // 0x141d7ec85: and edx, esi
    *(bytes<0>*)<sym> = t1032;

    // 0x141d7ec89: cmp ebx, r10d
    *(bytes<0>*)<sym> = t1033;

    // 0x141d7ec90: or esi, edx
    *(bytes<0>*)<sym> = t1034;

    // 0x141d7ec97: add eax, edx
    *(bytes<0>*)<sym> = t1035;

    // 0x141d7ec99: add eax, esi
    *(bytes<0>*)<sym> = t1036;

    // 0x141d7ecb6: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7fff001febe7 = t1037;
    *(uint8_t*)0x7fff001febe6 = t1038;
    *(uint8_t*)0x7fff001febe5 = t1039;
    *(uint8_t*)0x7fff001febe4 = t1040;
    *(uint8_t*)0x7fff001febe3 = t1041;
    *(uint8_t*)0x7fff001febe2 = t1042;
    *(uint8_t*)0x7fff001febe1 = t1043;
    *(uint64_t*)0x7fff001febe0 = v6671;

    // 0x141d7ecf4: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v6734;

    // 0x141d7ed78: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t1044;
    *(uint8_t*)0x7fff001fed5e = t1045;
    *(uint8_t*)0x7fff001fed5d = t1046;
    *(uint8_t*)0x7fff001fed5c = t1047;
    *(uint8_t*)0x7fff001fed5b = t1048;
    *(uint8_t*)0x7fff001fed5a = t1049;
    *(uint8_t*)0x7fff001fed59 = t1050;
    *(uint64_t*)0x7fff001fed58 = v6891;

    // 0x141d7ed7f: lea eax, [r10 + r11]
    *(bytes<0>*)<sym> = t1051;

    // 0x141d7edac: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t1052;
    *(uint8_t*)0x7fff001fee2e = t1053;
    *(uint8_t*)0x7fff001fee2d = t1054;
    *(uint8_t*)0x7fff001fee2c = t1055;
    *(uint8_t*)0x7fff001fee2b = t1056;
    *(uint8_t*)0x7fff001fee2a = t1057;
    *(uint8_t*)0x7fff001fee29 = t1058;
    *(uint64_t*)0x7fff001fee28 = v6889;

    // 0x141d7edb0: lea r15d, [r8 + rsi]
    *(bytes<0>*)<sym> = t1059;

    // 0x141d7edc2: lea r11d, [rsi + rcx]
    *(bytes<0>*)<sym> = t1060;

    // 0x141d7edc9: and r8d, r11d
    *(bytes<0>*)<sym> = t1061;

    // 0x141d7edcc: add r8d, r8d
    *(bytes<0>*)<sym> = t1062;

    // 0x141d7edd2: add r15d, ecx
    *(bytes<0>*)<sym> = t1063;

    // 0x141d7edde: sub r15d, ebx
    *(bytes<0>*)<sym> = t1064;

    // 0x141d7edfb: and r13d, ecx
    *(bytes<0>*)<sym> = t1065;

    // 0x141d7edfe: and r14d, ecx
    *(bytes<0>*)<sym> = t1065;

    // 0x141d7ee01: and edx, ecx
    *(bytes<0>*)<sym> = t1065;

    // 0x141d7ee03: and r9d, ecx
    *(bytes<0>*)<sym> = t1065;

    // 0x141d7ee06: and r12d, ecx
    *(bytes<0>*)<sym> = t724;

    // 0x141d7ee09: and esi, ecx
    *(bytes<0>*)<sym> = t724;

    // 0x141d7ee0b: and r11d, ecx
    *(bytes<0>*)<sym> = t1066;

    // 0x141d7ee0e: and edi, ecx
    *(bytes<0>*)<sym> = t1067;

    // 0x141d7ee10: mov dword ptr [rbp - 0xb0], edi
    *(uint8_t*)0x7fff001fed83 = t1068;
    *(uint8_t*)0x7fff001fed82 = t1069;
    *(uint8_t*)0x7fff001fed81 = t1070;
    *(uint32_t*)0x7fff001fed80 = v7154;

    // 0x141d7ee16: and r15d, ecx
    *(bytes<0>*)<sym> = t1071;

    // 0x141d7ee19: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t1072;
    *(uint8_t*)0x7fff001fedfe = t1073;
    *(uint8_t*)0x7fff001fedfd = t1074;
    *(uint8_t*)0x7fff001fedfc = t1075;
    *(uint8_t*)0x7fff001fedfb = t1076;
    *(uint8_t*)0x7fff001fedfa = t1077;
    *(uint8_t*)0x7fff001fedf9 = t1078;
    *(uint64_t*)0x7fff001fedf8 = v7170;

    // 0x141d7ee1f: cmp dword ptr [rbp - 0x58], r13d
    *(bytes<0>*)<sym> = t1079;

    // 0x141d7ee26: mov r10d, eax
    *(bytes<0>*)<sym> = t1080;

    // 0x141d7ee2b: cmp dword ptr [rbp - 0x178], edx
    *(bytes<0>*)<sym> = t1081;

    // 0x141d7ee35: mov dword ptr [rbp - 0x70], edi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = t1082;

    // 0x141d7ee44: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7094;

    // 0x141d7ee4b: add ecx, r10d
    *(bytes<0>*)<sym> = t1083;

    // 0x141d7ee51: mov dword ptr [rbp - 0x168], r10d
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = v7205;

    // 0x141d7ee58: add ecx, edi
    *(bytes<0>*)<sym> = t1084;

    // 0x141d7ee65: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t1085;
    *(uint8_t*)0x7fff001fedde = t1086;
    *(uint8_t*)0x7fff001feddd = t1087;
    *(uint8_t*)0x7fff001feddc = t1088;
    *(uint8_t*)0x7fff001feddb = t1089;
    *(uint8_t*)0x7fff001fedda = t1090;
    *(uint8_t*)0x7fff001fedd9 = t1091;
    *(uint64_t*)0x7fff001fedd8 = v7294;

    // 0x141d7ee6c: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7ee75: cmp r11d, r8d
    *(bytes<0>*)<sym> = t1092;

    // 0x141d7ee7b: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7344;

    // 0x141d7ee81: cmp r9d, r12d
    *(bytes<0>*)<sym> = t1093;

    // 0x141d7ee87: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7372;

    // 0x141d7ee96: shr r14d, 0x18
    *(bytes<0>*)<sym> = t1094;

    // 0x141d7eea1: add r8d, eax
    *(bytes<0>*)<sym> = t1095;

    // 0x141d7eea4: add r8d, r15d
    *(bytes<0>*)<sym> = t1096;

    // 0x141d7eea7: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t1097;
    *(uint8_t*)0x7fff001feda6 = t1098;
    *(uint8_t*)0x7fff001feda5 = t1099;
    *(uint8_t*)0x7fff001feda4 = t1100;
    *(uint8_t*)0x7fff001feda3 = t1101;
    *(uint8_t*)0x7fff001feda2 = t1102;
    *(uint8_t*)0x7fff001feda1 = t1103;
    *(uint64_t*)0x7fff001feda0 = v7414;

    // 0x141d7eeb4: lea r14d, [r14 + r8*2]
    *(bytes<0>*)<sym> = t1104;

    // 0x141d7eec3: and eax, ecx
    *(bytes<0>*)<sym> = t1105;

    // 0x141d7eec5: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t1106;
    *(uint8_t*)0x7fff001fecbe = t1107;
    *(uint8_t*)0x7fff001fecbd = t1108;
    *(uint8_t*)0x7fff001fecbc = t1109;
    *(uint8_t*)0x7fff001fecbb = t1110;
    *(uint8_t*)0x7fff001fecba = t1111;
    *(uint8_t*)0x7fff001fecb9 = t1112;
    *(uint64_t*)0x7fff001fecb8 = v7464;

    // 0x141d7eece: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7eed4: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x141d7eedf: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7eeeb: cmp r11d, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t1113;

    // 0x141d7eef9: mov dword ptr [rbp - 0x170], r15d
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = t1114;

    // 0x141d7ef08: shr r9d, 0x18
    *(bytes<0>*)<sym> = t1115;

    // 0x141d7ef14: mov dword ptr [rbp - 0x160], r10d
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x141d7ef21: mov dword ptr [rbp - 0xf0], edi
    *(uint8_t*)0x7fff001fed43 = t1116;
    *(uint8_t*)0x7fff001fed42 = t1117;
    *(uint8_t*)0x7fff001fed41 = t1118;
    *(uint32_t*)0x7fff001fed40 = v7281;

    // 0x141d7ef2d: mov dword ptr [rbp - 0x24], r14d
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x141d7ef31: lea r14d, [r9 + rdi*2]
    *(bytes<0>*)<sym> = t1119;

    // 0x141d7ef4a: lea r9d, [rax + rsi]
    *(bytes<0>*)<sym> = t1120;

    // 0x141d7ef4e: add r9d, r12d
    *(bytes<0>*)<sym> = t1121;

    // 0x141d7ef51: add r9d, r10d
    *(bytes<0>*)<sym> = t1122;

    // 0x141d7ef54: shr ebx, 0x18
    *(bytes<0>*)<sym> = t1123;

    // 0x141d7ef57: add r10d, eax
    *(bytes<0>*)<sym> = t1124;

    // 0x141d7ef5a: lea eax, [rbx + r10*2]
    *(bytes<0>*)<sym> = t1125;

    // 0x141d7ef5e: add eax, 0x7de9d0
    *(bytes<0>*)<sym> = t1126;

    // 0x141d7ef63: shr edx, 0x18
    *(bytes<0>*)<sym> = t1127;

    // 0x141d7ef66: add r12d, esi
    *(bytes<0>*)<sym> = t1128;

    // 0x141d7ef6c: mov dword ptr [rbp - 0xc8], r13d
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x141d7ef79: lea edx, [rdx + r12*2]
    *(bytes<0>*)<sym> = t1129;

    // 0x141d7ef7d: and edx, eax
    *(bytes<0>*)<sym> = t1130;

    // 0x141d7ef7f: mov dword ptr [rbp - 0x50], edx
    *(uint8_t*)0x7fff001fede3 = t1131;
    *(uint8_t*)0x7fff001fede2 = t1132;
    *(uint8_t*)0x7fff001fede1 = t1133;
    *(uint32_t*)0x7fff001fede0 = v7748;

    // 0x141d7ef8d: and ebx, eax
    *(bytes<0>*)<sym> = t1134;

    // 0x141d7ef8f: and edi, eax
    *(bytes<0>*)<sym> = t1134;

    // 0x141d7ef91: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t1135;
    *(uint8_t*)0x7fff001fecde = t1136;
    *(uint8_t*)0x7fff001fecdd = t1137;
    *(uint8_t*)0x7fff001fecdc = t1138;
    *(uint8_t*)0x7fff001fecdb = t1139;
    *(uint8_t*)0x7fff001fecda = t1140;
    *(uint8_t*)0x7fff001fecd9 = t1141;
    *(uint64_t*)0x7fff001fecd8 = v7776;

    // 0x141d7ef9b: add r9d, r15d
    *(bytes<0>*)<sym> = t1142;

    // 0x141d7efa6: lea edi, [r10 + rsi]
    *(bytes<0>*)<sym> = t1143;

    // 0x141d7efaa: and edi, eax
    *(bytes<0>*)<sym> = t1144;

    // 0x141d7efac: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t1145;
    *(uint8_t*)0x7fff001fecee = t1146;
    *(uint8_t*)0x7fff001feced = t1147;
    *(uint8_t*)0x7fff001fecec = t1148;
    *(uint8_t*)0x7fff001feceb = t1149;
    *(uint8_t*)0x7fff001fecea = t1150;
    *(uint8_t*)0x7fff001fece9 = t1151;
    *(uint64_t*)0x7fff001fece8 = v7825;

    // 0x141d7efb3: and ecx, eax
    *(bytes<0>*)<sym> = t1152;

    // 0x141d7efb5: mov dword ptr [rbp - 0x150], ecx
    *(uint8_t*)0x7fff001fece3 = t1153;
    *(uint8_t*)0x7fff001fece2 = t1154;
    *(uint8_t*)0x7fff001fece1 = t1155;
    *(uint32_t*)0x7fff001fece0 = v7843;

    // 0x141d7efbe: and ecx, eax
    *(bytes<0>*)<sym> = t1152;

    // 0x141d7efc0: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t1156;
    *(uint8_t*)0x7fff001fed46 = t1157;
    *(uint8_t*)0x7fff001fed45 = t1158;
    *(uint8_t*)0x7fff001fed44 = t1159;
    *(uint8_t*)0x7fff001fed43 = t1160;
    *(uint8_t*)0x7fff001fed42 = t1161;
    *(uint8_t*)0x7fff001fed41 = t1162;
    *(uint64_t*)0x7fff001fed40 = v7861;

    // 0x141d7efcd: cmp eax, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t1163;

    // 0x141d7efd6: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fedd8 = t1164;

    // 0x141d7efd9: add r9d, esi
    *(bytes<0>*)<sym> = t1165;

    // 0x141d7efdf: sub r9d, ecx
    *(bytes<0>*)<sym> = t1166;

    // 0x141d7efe2: sub r9d, edx
    *(bytes<0>*)<sym> = t1167;

    // 0x141d7efef: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t1168;
    *(uint8_t*)0x7fff001fedfe = t1169;
    *(uint8_t*)0x7fff001fedfd = t1170;
    *(uint8_t*)0x7fff001fedfc = t1171;
    *(uint8_t*)0x7fff001fedfb = t1172;
    *(uint8_t*)0x7fff001fedfa = t1173;
    *(uint8_t*)0x7fff001fedf9 = t1174;
    *(uint64_t*)0x7fff001fedf8 = v7943;

    // 0x141d7f00c: add esi, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t1175;

    // 0x141d7f011: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t1176;
    *(uint8_t*)0x7fff001fedf6 = t1177;
    *(uint8_t*)0x7fff001fedf5 = t1178;
    *(uint8_t*)0x7fff001fedf4 = t1179;
    *(uint8_t*)0x7fff001fedf3 = t916;
    *(uint8_t*)0x7fff001fedf2 = t917;
    *(uint8_t*)0x7fff001fedf1 = t918;
    *(uint64_t*)0x7fff001fedf0 = v7997;

    // 0x141d7f01c: shl ecx, 0xe
    *(bytes<0>*)<sym> = t1180;

    // 0x141d7f027: or eax, ecx
    *(bytes<0>*)<sym> = t1181;

    // 0x141d7f029: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t1182;
    *(uint8_t*)0x7fff001fee2e = t1183;
    *(uint8_t*)0x7fff001fee2d = t1184;
    *(uint8_t*)0x7fff001fee2c = t1185;
    *(uint8_t*)0x7fff001fee2b = t1186;
    *(uint8_t*)0x7fff001fee2a = t1187;
    *(uint8_t*)0x7fff001fee29 = t1188;
    *(uint64_t*)0x7fff001fee28 = v8036;

    // 0x141d7f032: and edi, eax
    *(bytes<0>*)<sym> = t1189;

    // 0x141d7f034: mov dword ptr [rbp - 0x68], edi
    *(uint8_t*)0x7fff001fedcb = t1190;
    *(uint8_t*)0x7fff001fedca = t1191;
    *(uint8_t*)0x7fff001fedc9 = t1192;
    *(uint32_t*)0x7fff001fedc8 = v8056;

    // 0x141d7f037: and edx, eax
    *(bytes<0>*)<sym> = t1193;

    // 0x141d7f039: mov dword ptr [rbp - 0x80], edx
    *(uint8_t*)0x7fff001fedb3 = t1194;
    *(uint8_t*)0x7fff001fedb2 = t1195;
    *(uint8_t*)0x7fff001fedb1 = t1196;
    *(uint32_t*)0x7fff001fedb0 = v8071;

    // 0x141d7f04b: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t1197;
    *(uint8_t*)0x7fff001fedee = t1198;
    *(uint8_t*)0x7fff001feded = t1199;
    *(uint8_t*)0x7fff001fedec = t1200;
    *(uint8_t*)0x7fff001fedeb = t916;
    *(uint8_t*)0x7fff001fedea = t917;
    *(uint8_t*)0x7fff001fede9 = t918;
    *(uint64_t*)0x7fff001fede8 = v8098;

    // 0x141d7f056: and r9d, eax
    *(bytes<0>*)<sym> = t1105;

    // 0x141d7f05b: cmp dword ptr [rbp - 0xe0], r9d
    *(bytes<0>*)<sym> = t1201;

    // 0x141d7f073: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t1202;

    // 0x141d7f07c: and edx, ecx
    *(bytes<0>*)<sym> = t1203;

    // 0x141d7f07e: or edx, eax
    *(bytes<0>*)<sym> = t1204;

    // 0x141d7f082: cmp dword ptr [rbp - 0x19c], ebx
    *(bytes<0>*)<sym> = t1205;

    // 0x141d7f08e: mov ecx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t1082;

    // 0x141d7f091: add r8d, ecx
    *(bytes<0>*)<sym> = t1206;

    // 0x141d7f097: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t1207;

    // 0x141d7f0a2: and r15d, ecx
    *(bytes<0>*)<sym> = t1208;

    // 0x141d7f0a5: or r15d, eax
    *(bytes<0>*)<sym> = t1209;

    // 0x141d7f0b1: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7f0ca: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7f0e6: cmp r9d, ecx
    *(bytes<0>*)<sym> = t1210;

    // 0x141d7f0ef: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = t1211;

    // 0x141d7f0fa: and r8d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t1212;

    // 0x141d7f0fe: or r8d, eax
    *(bytes<0>*)<sym> = t1213;

    // 0x141d7f109: add ecx, r10d
    *(bytes<0>*)<sym> = t1214;

    // 0x141d7f10e: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t1215;

    // 0x141d7f117: and eax, r10d
    *(bytes<0>*)<sym> = t1216;

    // 0x141d7f12a: cmp ecx, ebx
    *(bytes<0>*)<sym> = t1217;

    // 0x141d7f130: or r10d, eax
    *(bytes<0>*)<sym> = t1218;

    // 0x141d7f133: mov dword ptr [rbp - 0x20], r10d
    *(uint8_t*)0x7fff001fee13 = t1219;
    *(uint8_t*)0x7fff001fee12 = t1220;
    *(uint8_t*)0x7fff001fee11 = t1221;
    *(uint32_t*)0x7fff001fee10 = v8431;

    // 0x141d7f139: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7f145: test dword ptr [rbp - 0x24], 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7f15a: shr r13d, 0x18
    *(bytes<0>*)<sym> = t1222;

    // 0x141d7f162: add eax, edx
    *(bytes<0>*)<sym> = t1223;

    // 0x141d7f166: lea ecx, [r13 + rax*2]
    *(bytes<0>*)<sym> = t1224;

    // 0x141d7f178: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x141d7f17b: mov ecx, dword ptr [rbp - 0x170]
    *(bytes<0>*)<sym> = t1114;

    // 0x141d7f181: add r12d, ecx
    *(bytes<0>*)<sym> = t1225;

    // 0x141d7f186: test r12d, 0x1ffffff
    *(bytes<0>*)<sym> = t1226;

    // 0x141d7f190: and eax, ecx
    *(bytes<0>*)<sym> = t1227;

    // 0x141d7f198: cmp r13d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t1228;

    // 0x141d7f1a0: or r12d, eax
    *(bytes<0>*)<sym> = t1229;

    // 0x141d7f1ac: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7f1c0: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7f1ce: shr r11d, 0x18
    *(bytes<0>*)<sym> = t1230;

    // 0x141d7f1d2: add esi, edx
    *(bytes<0>*)<sym> = t1223;

    // 0x141d7f1d4: add esi, r15d
    *(bytes<0>*)<sym> = t1231;

    // 0x141d7f1e3: lea ebx, [r11 + rsi*2]
    *(bytes<0>*)<sym> = t1232;

    // 0x141d7f1f1: shr r13d, 0x18
    *(bytes<0>*)<sym> = t1233;

    // 0x141d7f1f9: lea esi, [r8 + rax]
    *(bytes<0>*)<sym> = t1234;

    // 0x141d7f1fd: add esi, 0x192e
    *(bytes<0>*)<sym> = t1235;

    // 0x141d7f203: lea esi, [r13 + rsi*2]
    *(bytes<0>*)<sym> = t1236;

    // 0x141d7f20b: shr eax, 0x18
    *(bytes<0>*)<sym> = t1237;

    // 0x141d7f218: add r11d, r13d
    *(bytes<0>*)<sym> = t1238;

    // 0x141d7f21b: add r11d, r15d
    *(bytes<0>*)<sym> = t1239;

    // 0x141d7f222: add r11d, r9d
    *(bytes<0>*)<sym> = t1240;

    // 0x141d7f231: lea r14d, [rax + r11*2]
    *(bytes<0>*)<sym> = t1241;

    // 0x141d7f235: and r14d, esi
    *(bytes<0>*)<sym> = t1242;

    // 0x141d7f23b: mov eax, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t1164;

    // 0x141d7f23e: add esi, eax
    *(bytes<0>*)<sym> = t1243;

    // 0x141d7f240: neg esi
    *(bytes<0>*)<sym> = t1244;

    // 0x141d7f247: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = t1245;

    // 0x141d7f252: and esi, eax
    *(bytes<0>*)<sym> = t1246;

    // 0x141d7f25a: cmp eax, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t1247;

    // 0x141d7f261: or r11d, esi
    *(bytes<0>*)<sym> = t1248;

    // 0x141d7f264: add r11d, r14d
    *(bytes<0>*)<sym> = t1249;

    // 0x141d7f267: add edx, r13d
    *(bytes<0>*)<sym> = t1238;

    // 0x141d7f26f: add edx, esi
    *(bytes<0>*)<sym> = t1250;

    // 0x141d7f271: add edx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t1251;

    // 0x141d7f274: add edx, r15d
    *(bytes<0>*)<sym> = t1252;

    // 0x141d7f279: add edx, r8d
    *(bytes<0>*)<sym> = t1253;

    // 0x141d7f27c: add edx, r9d
    *(bytes<0>*)<sym> = t1254;

    // 0x141d7f285: add edx, r12d
    *(bytes<0>*)<sym> = t1255;

    // 0x141d7f28c: sub edx, r11d
    *(bytes<0>*)<sym> = t1256;

    // 0x141d7f2f4: lea ecx, [rax + r8]
    *(bytes<0>*)<sym> = t1257;

    // 0x141d7f2fe: and ecx, r11d
    *(bytes<0>*)<sym> = t1258;

    // 0x141d7f30a: cmp ecx, r8d
    *(bytes<0>*)<sym> = t1259;

    // 0x141d7f311: add edi, esi
    *(bytes<0>*)<sym> = t1260;

    // 0x141d7f319: lea r8d, [rdi + r10]
    *(bytes<0>*)<sym> = t1261;

    // 0x141d7f327: shl edx, 0xe
    *(bytes<0>*)<sym> = t1262;

    // 0x141d7f32e: or eax, edx
    *(bytes<0>*)<sym> = t1263;

    // 0x141d7f330: and ebx, r11d
    *(bytes<0>*)<sym> = t1264;

    // 0x141d7f335: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t1265;

    // 0x141d7f33e: and edx, esi
    *(bytes<0>*)<sym> = t1266;

    // 0x141d7f342: cmp ebx, r10d
    *(bytes<0>*)<sym> = t1267;

    // 0x141d7f349: or esi, edx
    *(bytes<0>*)<sym> = t1268;

    // 0x141d7f350: add eax, edx
    *(bytes<0>*)<sym> = t1269;

    // 0x141d7f352: add eax, esi
    *(bytes<0>*)<sym> = t1270;

    // 0x141d7f36c: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7fff001febe7 = t1271;
    *(uint8_t*)0x7fff001febe6 = t1272;
    *(uint8_t*)0x7fff001febe5 = t1273;
    *(uint8_t*)0x7fff001febe4 = t1274;
    *(uint8_t*)0x7fff001febe3 = t1275;
    *(uint8_t*)0x7fff001febe2 = t1276;
    *(uint8_t*)0x7fff001febe1 = t1277;
    *(uint64_t*)0x7fff001febe0 = v9343;

    // 0x141d7f43f: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v9563;

    // 0x141d7f450: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v9517;

    // 0x141d7f461: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v9614;

    // 0x141d7f4bb: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v9727;

    // 0x141d7f524: cmp r15, r9
    *(bytes<0>*)<sym> = 0xf27a527fde2b4fc;

    // 0x141d7f52b: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v9860;

    // 0x141d7f54f: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v9900;

    // 0x141d7f5bf: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v10032;

    // 0x141d7f605: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v10116;

    // 0x141d7f632: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0xff;
    *(uint8_t*)0x7fff001fedb6 = 0xff;
    *(uint8_t*)0x7fff001fedb5 = 0xff;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0xff;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xff;
    *(uint64_t*)0x7fff001fedb0 = v10181;

    // 0x141d7f680: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v10266;

    // 0x141d7f722: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x14;
    *(uint8_t*)0x7fff001fed81 = 0xff;
    *(uint64_t*)0x7fff001fed80 = v10436;

    // 0x141d7f7f7: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0xba;
    *(uint8_t*)0x7fff001fed5e = 0xdd;
    *(uint8_t*)0x7fff001fed5d = 0x23;
    *(uint8_t*)0x7fff001fed5c = 0x26;
    *(uint8_t*)0x7fff001fed5b = 0x55;
    *(uint8_t*)0x7fff001fed5a = 0xde;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v10680;

    // 0x141d7f842: mov qword ptr [rcx + r15], r11
    *(uint8_t*)0x7fff001febe7 = t1278;
    *(uint8_t*)0x7fff001febe6 = t1279;
    *(uint8_t*)0x7fff001febe5 = t1280;
    *(uint8_t*)0x7fff001febe4 = t1281;
    *(uint8_t*)0x7fff001febe3 = t1282;
    *(uint8_t*)0x7fff001febe2 = t1283;
    *(uint8_t*)0x7fff001febe1 = t1284;
    *(uint64_t*)0x7fff001febe0 = v10755;

    // 0x141d7f85b: mov qword ptr [r15 + rcx], r11
    *(uint64_t*)0x7fff001febe0 = v10772;

    // 0x141d7f875: cmp rbx, rax
    *(bytes<0>*)<sym> = t1285;

    // 0x141d7f87c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10820;

    // 0x141d7f88b: and ecx, r8d
    *(bytes<0>*)<sym> = t1286;

    // 0x141d7f891: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t1287;
    *(uint8_t*)0x7fff001fed0e = t1288;
    *(uint8_t*)0x7fff001fed0d = t1289;
    *(uint8_t*)0x7fff001fed0c = t1290;
    *(uint8_t*)0x7fff001fed0b = t1291;
    *(uint8_t*)0x7fff001fed0a = t1292;
    *(uint8_t*)0x7fff001fed09 = t1293;
    *(uint64_t*)0x7fff001fed08 = v10840;

    // 0x141d7f967: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x7e;
    *(uint8_t*)0x7fff001fedbe = 0xa7;
    *(uint8_t*)0x7fff001fedbd = 0xf3;
    *(uint8_t*)0x7fff001fedbc = 0xf3;
    *(uint8_t*)0x7fff001fedbb = 0xd3;
    *(uint8_t*)0x7fff001fedba = 0xdf;
    *(uint8_t*)0x7fff001fedb9 = 0xf5;
    *(uint64_t*)0x7fff001fedb8 = v11087;

    // 0x141d7f99b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11150;

    // 0x141d7f9b5: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v11183;

    // 0x141d7f9d0: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11214;

    // 0x141d7fb2d: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11614;

    // 0x141d7fb69: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11689;

    // 0x141d7fb77: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0xdc;
    *(uint8_t*)0x7fff001fed16 = 0x88;
    *(uint8_t*)0x7fff001fed15 = 0xd2;
    *(uint8_t*)0x7fff001fed14 = 0x46;
    *(uint8_t*)0x7fff001fed13 = 0xd3;
    *(uint8_t*)0x7fff001fed12 = 0x78;
    *(uint8_t*)0x7fff001fed11 = 0x81;
    *(uint64_t*)0x7fff001fed10 = v11718;

    // 0x141d7fc68: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v11997;

    // 0x141d7fcb5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7067c3da2ed951a4;

    // 0x141d7fcc7: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v12109;

    // 0x141d7fce2: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10835;

    // 0x141d7fd0e: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0xda;
    *(uint8_t*)0x7fff001fed1e = 0x4b;
    *(uint8_t*)0x7fff001fed1d = 0x1a;
    *(uint8_t*)0x7fff001fed1c = 0x61;
    *(uint8_t*)0x7fff001fed1b = 0x47;
    *(uint8_t*)0x7fff001fed1a = 0xe2;
    *(uint8_t*)0x7fff001fed19 = 0xda;
    *(uint64_t*)0x7fff001fed18 = v12197;

    // 0x141d7fd4f: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12179;

    // 0x141d7fd56: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t1294;
    *(uint8_t*)0x7fff001fedd6 = t1295;
    *(uint8_t*)0x7fff001fedd5 = t1296;
    *(uint8_t*)0x7fff001fedd4 = t1297;
    *(uint8_t*)0x7fff001fedd3 = t1298;
    *(uint8_t*)0x7fff001fedd2 = t1299;
    *(uint8_t*)0x7fff001fedd1 = t1300;
    *(uint64_t*)0x7fff001fedd0 = v12302;

    // 0x141d7fd6f: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xfe;
    *(uint8_t*)0x7fff001fed26 = 0xad;
    *(uint8_t*)0x7fff001fed25 = 0x29;
    *(uint8_t*)0x7fff001fed24 = 0x5e;
    *(uint8_t*)0x7fff001fed23 = 0x9b;
    *(uint8_t*)0x7fff001fed22 = 0x4f;
    *(uint8_t*)0x7fff001fed21 = 0xd0;
    *(uint64_t*)0x7fff001fed20 = v12340;

    // 0x141d7fd8a: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x8e;
    *(uint8_t*)0x7fff001fedf6 = 0x9f;
    *(uint8_t*)0x7fff001fedf5 = 0xf8;
    *(uint8_t*)0x7fff001fedf4 = 0x9d;
    *(uint8_t*)0x7fff001fedf3 = 0x4b;
    *(uint8_t*)0x7fff001fedf2 = 0x98;
    *(uint8_t*)0x7fff001fedf1 = 0x68;
    *(uint64_t*)0x7fff001fedf0 = v12368;

    // 0x141d7fe54: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7fe5d: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7fe6e: mov qword ptr [rsi + r9], r11
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v12128;

    // 0x141d7fead: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7febc: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7fec9: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7fee5: mov qword ptr [r10 + rsi], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v12892;

    // 0x141d7fef0: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7ff23: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0xd9;
    *(uint8_t*)0x7fff001fed4e = 0x47;
    *(uint8_t*)0x7fff001fed4d = 0xce;
    *(uint8_t*)0x7fff001fed4c = 0xd;
    *(uint8_t*)0x7fff001fed4b = 0x12;
    *(uint8_t*)0x7fff001fed4a = 0xac;
    *(uint8_t*)0x7fff001fed49 = 0x98;
    *(uint64_t*)0x7fff001fed48 = v13000;

    // 0x141d7ff91: cmp r8, r9
    *(bytes<0>*)<sym> = 0x1a5c659225;

    // 0x141d7ff9a: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7ffb1: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v13179;

    // 0x141d7fff7: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t1301;
    *(uint8_t*)0x7fff001fed36 = t1302;
    *(uint8_t*)0x7fff001fed35 = t1303;
    *(uint8_t*)0x7fff001fed34 = t1304;
    *(uint8_t*)0x7fff001fed33 = t1305;
    *(uint8_t*)0x7fff001fed32 = t1306;
    *(uint8_t*)0x7fff001fed31 = t1307;
    *(uint64_t*)0x7fff001fed30 = v13263;

    // 0x141d80028: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v13358;

    // 0x141d80078: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v13459;

    // 0x141d800bb: cmp qword ptr [rbp - 0x78], 0
    *(bytes<0>*)<sym> = v11087;

    // 0x141d800ce: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v13552;

    // 0x141d800f2: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = t1308;
    *(uint8_t*)0x7fff001fee46 = t1309;
    *(uint8_t*)0x7fff001fee45 = t1310;
    *(uint8_t*)0x7fff001fee44 = t1311;
    *(uint8_t*)0x7fff001fee43 = t1312;
    *(uint8_t*)0x7fff001fee42 = t1313;
    *(uint8_t*)0x7fff001fee41 = t1314;
    *(uint64_t*)0x7fff001fee40 = v13595;

    // 0x141d800f6: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t1315;
    *(uint8_t*)0x7fff001fee4e = t1316;
    *(uint8_t*)0x7fff001fee4d = t1317;
    *(uint8_t*)0x7fff001fee4c = t1318;
    *(uint8_t*)0x7fff001fee4b = t1319;
    *(uint8_t*)0x7fff001fee4a = t1320;
    *(uint8_t*)0x7fff001fee49 = t1321;
    *(uint64_t*)0x7fff001fee48 = v12596;

    // 0x141d800fb: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t1322;
    *(uint8_t*)0x7fff001fee76 = t1323;
    *(uint8_t*)0x7fff001fee75 = t1324;
    *(uint8_t*)0x7fff001fee74 = t1325;
    *(uint8_t*)0x7fff001fee73 = t1326;
    *(uint8_t*)0x7fff001fee72 = t1327;
    *(uint8_t*)0x7fff001fee71 = t1328;
    *(uint64_t*)0x7fff001fee70 = v13382;

    // 0x141d80100: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v13489;

    // 0x141d8010c: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t1329;
    *(uint8_t*)0x7fff001fee96 = t1330;
    *(uint8_t*)0x7fff001fee95 = t1331;
    *(uint8_t*)0x7fff001fee94 = t1332;
    *(uint8_t*)0x7fff001fee93 = t1333;
    *(uint8_t*)0x7fff001fee92 = t1334;
    *(uint8_t*)0x7fff001fee91 = t1335;
    *(uint64_t*)0x7fff001fee90 = v13641;

    // 0x141d80118: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v13654;

    // 0x141d8013f: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v13704;

    // 0x141d80149: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v13722;

    // 0x141d80154: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t1336;
    *(uint8_t*)0x7fff001feece = t1337;
    *(uint8_t*)0x7fff001feecd = t1338;
    *(uint8_t*)0x7fff001feecc = t1339;
    *(uint8_t*)0x7fff001feecb = t1340;
    *(uint8_t*)0x7fff001feeca = t1341;
    *(uint8_t*)0x7fff001feec9 = t1342;
    *(uint64_t*)0x7fff001feec8 = v13744;

    // 0x141d801b3: or eax, edi
    *(bytes<0>*)<sym> = t1343;

    // 0x141d801b5: cmp rsi, rdx
    *(bytes<0>*)<sym> = t1344;

    // 0x141d801b8: adc r9d, edi
    *(bytes<0>*)<sym> = t1345;

    // 0x141d801be: cmp rsi, r15
    *(bytes<0>*)<sym> = t1346;

    // 0x141d801c1: sbb r9d, eax
    *(bytes<0>*)<sym> = t1347;

    // 0x141d801d3: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t1348;
    *(uint8_t*)0x7fff001fede6 = t1349;
    *(uint8_t*)0x7fff001fede5 = t1350;
    *(uint8_t*)0x7fff001fede4 = t1351;
    *(uint8_t*)0x7fff001fede3 = t1352;
    *(uint8_t*)0x7fff001fede2 = t1353;
    *(uint8_t*)0x7fff001fede1 = t1354;
    *(uint64_t*)0x7fff001fede0 = v13929;

    // 0x141d8020c: or edi, esi
    *(bytes<0>*)<sym> = t1355;

    // 0x141d8020e: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d80211: adc r12d, esi
    *(bytes<0>*)<sym> = t1355;

    // 0x141d80217: cmp r8, rcx
    *(bytes<0>*)<sym> = t1356;

    // 0x141d8021d: sbb ebx, edi
    *(bytes<0>*)<sym> = t1357;

    // 0x141d80275: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t1358;
    *(uint8_t*)0x7fff001fed96 = t1359;
    *(uint8_t*)0x7fff001fed95 = t1360;
    *(uint8_t*)0x7fff001fed94 = t1361;
    *(uint8_t*)0x7fff001fed93 = t1362;
    *(uint8_t*)0x7fff001fed92 = t1363;
    *(uint8_t*)0x7fff001fed91 = t1364;
    *(uint64_t*)0x7fff001fed90 = v14134;

    // 0x141d802b2: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t1365;
    *(uint8_t*)0x7fff001fef2e = t1366;
    *(uint8_t*)0x7fff001fef2d = t1367;
    *(uint8_t*)0x7fff001fef2c = t1368;
    *(uint8_t*)0x7fff001fef2b = t1369;
    *(uint8_t*)0x7fff001fef2a = t1370;
    *(uint8_t*)0x7fff001fef29 = t1371;
    *(uint64_t*)0x7fff001fef28 = v14237;

    // 0x141d802d0: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v14274;

    // 0x141d8033e: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t1372;
    *(uint8_t*)0x7fff001fef46 = t1373;
    *(uint8_t*)0x7fff001fef45 = t1374;
    *(uint8_t*)0x7fff001fef44 = t1375;
    *(uint8_t*)0x7fff001fef43 = t1376;
    *(uint8_t*)0x7fff001fef42 = t1377;
    *(uint8_t*)0x7fff001fef41 = t1378;
    *(uint64_t*)0x7fff001fef40 = v14408;

    // 0x141d803b1: mov qword ptr [r12 + 0x108], r9
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v14517;

    // 0x141d803f1: mov qword ptr [r12 + 0x128], r8
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v14579;

    // 0x141d80430: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t1379;
    *(uint8_t*)0x7fff001fef96 = t1380;
    *(uint8_t*)0x7fff001fef95 = t1381;
    *(uint8_t*)0x7fff001fef94 = t1382;
    *(uint8_t*)0x7fff001fef93 = t1383;
    *(uint8_t*)0x7fff001fef92 = t1384;
    *(uint8_t*)0x7fff001fef91 = t1385;
    *(uint64_t*)0x7fff001fef90 = v14648;

    // 0x141d80474: mov qword ptr [r12 + 0x158], r11
    *(uint8_t*)0x7fff001fef9f = t1386;
    *(uint8_t*)0x7fff001fef9e = t1387;
    *(uint8_t*)0x7fff001fef9d = t1388;
    *(uint8_t*)0x7fff001fef9c = t1389;
    *(uint8_t*)0x7fff001fef9b = t1390;
    *(uint8_t*)0x7fff001fef9a = t1391;
    *(uint8_t*)0x7fff001fef99 = t1392;
    *(uint64_t*)0x7fff001fef98 = v14748;

    // 0x141d804c7: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t1393;
    *(uint8_t*)0x7fff001fefb6 = t1394;
    *(uint8_t*)0x7fff001fefb5 = t1395;
    *(uint8_t*)0x7fff001fefb4 = t1396;
    *(uint8_t*)0x7fff001fefb3 = t1397;
    *(uint8_t*)0x7fff001fefb2 = t1398;
    *(uint8_t*)0x7fff001fefb1 = t1399;
    *(uint64_t*)0x7fff001fefb0 = v14867;

    // 0x141d8053e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v14986;

    // 0x140462903: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x29;
    *(uint64_t*)0x7fff001fee38 = 0x140462908;

    // 0x140462910: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x29;
    *(uint64_t*)0x7fff001feff8 = 0x140462914;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1400;
    *(uint8_t*)0x7fff001feff6 = t1401;
    *(uint8_t*)0x7fff001feff5 = t1402;
    *(uint8_t*)0x7fff001feff4 = t1403;
    *(uint8_t*)0x7fff001feff3 = t1404;
    *(uint8_t*)0x7fff001feff2 = t1405;
    *(uint8_t*)0x7fff001feff1 = t1406;
    *(uint64_t*)0x7fff001feff0 = v15255;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1407;
    *(uint8_t*)0x7fff001fefee = t1408;
    *(uint8_t*)0x7fff001fefed = t1409;
    *(uint8_t*)0x7fff001fefec = t1410;
    *(uint8_t*)0x7fff001fefeb = t1411;
    *(uint8_t*)0x7fff001fefea = t1412;
    *(uint8_t*)0x7fff001fefe9 = t1413;
    *(uint64_t*)0x7fff001fefe8 = v15263;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1414;
    *(uint8_t*)0x7fff001fefe6 = t1415;
    *(uint8_t*)0x7fff001fefe5 = t1416;
    *(uint8_t*)0x7fff001fefe4 = t1417;
    *(uint8_t*)0x7fff001fefe3 = t1418;
    *(uint8_t*)0x7fff001fefe2 = t1419;
    *(uint8_t*)0x7fff001fefe1 = t1420;
    *(uint64_t*)0x7fff001fefe0 = v15295;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1421;
    *(uint8_t*)0x7fff001fefde = t1422;
    *(uint8_t*)0x7fff001fefdd = t1423;
    *(uint8_t*)0x7fff001fefdc = t1424;
    *(uint8_t*)0x7fff001fefdb = t1425;
    *(uint8_t*)0x7fff001fefda = t1426;
    *(uint8_t*)0x7fff001fefd9 = t1427;
    *(uint64_t*)0x7fff001fefd8 = v15293;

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
    *(uint8_t*)0x0 = t1428;
    *(uint8_t*)0x0 = t1428;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1429;
    *(uint8_t*)0x0 = t1429;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1430;
    *(uint8_t*)0x0 = t1430;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1431;
    *(uint8_t*)0x0 = t1431;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1432;
    *(uint8_t*)0x0 = t1432;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1433;
    *(uint8_t*)0x0 = t1433;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1434;
    *(uint8_t*)0x0 = t1434;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1435;
    *(uint8_t*)0x0 = t1435;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1436;
    *(uint8_t*)0x0 = t1436;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1437;
    *(uint8_t*)0x0 = t1437;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1438;
    *(uint8_t*)0x0 = t1438;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1439;
    *(uint8_t*)0x0 = t1439;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1440;
    *(uint8_t*)0x0 = t1440;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1441;
    *(uint8_t*)0x0 = t1441;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1442;
    *(uint8_t*)0x0 = t1442;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1443;
    *(uint8_t*)0x0 = t1443;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1444;
    *(uint8_t*)0x0 = t1444;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1445;
    *(uint8_t*)0x0 = t1445;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1446;
    *(uint8_t*)0x0 = t1446;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1447;
    *(uint8_t*)0x0 = t1447;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1448;
    *(uint8_t*)0x0 = t1448;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1449;
    *(uint8_t*)0x0 = t1449;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1450;
    *(uint8_t*)0x0 = t1450;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1451;
    *(uint8_t*)0x0 = t1451;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1452;
    *(uint8_t*)0x0 = t1452;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1453;
    *(uint8_t*)0x0 = t1453;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1454;
    *(uint8_t*)0x0 = t1454;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1455;
    *(uint8_t*)0x0 = t1455;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1456;
    *(uint8_t*)0x0 = t1456;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1457;
    *(uint8_t*)0x0 = t1457;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1458;
    *(uint8_t*)0x0 = t1458;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1459;
    *(uint8_t*)0x0 = t1459;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1460;
    *(uint8_t*)0x0 = t1460;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1461;
    *(uint8_t*)0x0 = t1461;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1462;
    *(uint8_t*)0x0 = t1462;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1463;
    *(uint8_t*)0x0 = t1463;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1464;
    *(uint8_t*)0x0 = t1464;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1465;
    *(uint8_t*)0x0 = t1465;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1466;
    *(uint8_t*)0x0 = t1466;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1467;
    *(uint8_t*)0x0 = t1467;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1468;
    *(uint8_t*)0x0 = t1468;
```
