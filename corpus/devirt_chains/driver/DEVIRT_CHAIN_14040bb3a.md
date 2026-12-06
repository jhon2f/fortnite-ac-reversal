# Devirtualized pseudocode — chain driver_14040bb3a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040bb3a` |
| seed | `0xb8463ffbf8a65585` |
| insns_emulated | `4000` |
| expected_insns | `6088` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14222211d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3554 |
| raw mem_writes | 3074 |
| stmts after lifting | 6628 |
| constant-only writes before fold | 4155 |
| constant-only writes after fold  | 4155 |
| byte-stores coalesced | 320 |
| stmts killed by DCE | 3228 |
| CSE duplicate RHS avoided | 127 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x69615c3907859f50
   rsp = 0x7fff001febd8
   rip = 0x142222121
```

## CSE common sub-expressions

```
    t1 = (v3119 * v3043)
    t2 = zext<?>(v3125)
    t3 = zext<?>(v3130)
    t4 = zext<?>(v3138)
    t5 = zext<?>(v3141)
    t6 = (v3173 >> 0x16)
    t7 = zext<?>(v3182)
    t8 = zext<?>(v3185)
    t9 = zext<?>(v3218)
   t10 = (v3219 << 0x16)
   t11 = (v3142 | v3229)
   t12 = (v3121 >> 0x2c)
   t13 = zext<?>(v3259)
   t14 = zext<?>(v3268)
   t15 = (v3236 & v2986)
   t16 = (v3372 + v3331)
   t17 = (v3323 << 0x2c)
   t18 = (v3380 + v3388)
   t19 = (v9081 & v9077)
   t20 = (v9090 | v9083)
   t21 = (v9101 * v9099)
   t22 = (v9173 | v9083)
   t23 = (v9188 * v9092)
   t24 = (v9194 * v9184)
   t25 = (v9200 * v9184)
   t26 = (v9202 + v9190)
   t27 = (v9214 * v9175)
   t28 = (v9175 * v9099)
   t29 = (v9220 + v9206)
   t30 = (v9216 + v9206)
   t31 = (v9099 * v9079)
   t32 = (v9256 + v9206)
   t33 = (v9079 + v9206)
   t34 = (v9311 - v9286)
   t35 = (v9276 - v9331)
   t36 = (v9673 * v2805)
   t37 = (v9675 + v9206)
   t38 = (v9703 - v9711)
   t39 = (v9729 - v9711)
   t40 = (v9196 + v9103)
   t41 = (v9777 + v9331)
   t42 = (v9745 - v9352)
   t43 = (v9753 - v9352)
   t44 = (v9785 + v9352)
   t45 = (v10138 * v10140)
   t46 = concat(extract<63:8>(v10140), 0x1)
   t47 = zext<?>(v10193)
   t48 = (v10499 & v10497)
   t49 = (v10508 | v10501)
   t50 = (v10510 * v10643)
   t51 = (v10687 * v10643)
   t52 = (v10761 - v10749)
   t53 = (v10737 - v10783)
   t54 = (v10835 - v10749)
   t55 = (v10843 - v10749)
   t56 = (v10785 + v10885)
   t57 = (v10793 - v10885)
   t58 = (v10875 - v10885)
   t59 = (v10889 + v10915)
   t60 = (v10905 - v10915)
   t61 = (v11046 * v11048)
   t62 = (v11060 * v11056)
   t63 = (v11062 + v11050)
   t64 = (v11074 * v11048)
   t65 = (v11056 * v11044)
   t66 = (v11080 + v11076)
   t67 = (v11272 * v11274)
   t68 = (v11745 * v11843)
   t69 = (v11845 + v11771)
   t70 = (v11897 - v11877)
   t71 = (v11835 - v11877)
   t72 = (v11865 - v11937)
   t73 = (v11939 - v11933)
   t74 = (v11771 + v11843)
   t75 = (v11985 - v11877)
   t76 = (v12009 - v11877)
   t77 = (v12051 + v11937)
   t78 = (v12033 - v11933)
   t79 = (v12035 - v11933)
   t80 = (v12059 + v11933)
   t81 = (v12091 - v11955)
   t82 = (v12075 - v11955)
   t83 = (v12083 + v11955)
   t84 = (v15233 >> 0x2)
   t85 = zext<?>(v15242)
   t86 = zext<?>(v15333)
   t87 = zext<?>(v15343)
   t88 = zext<?>(v15351)
   t89 = zext<?>(v15360)
   t90 = zext<?>(v15369)
   t91 = zext<?>(v15372)
   t92 = zext<?>(v15381)
   t93 = zext<?>(v15384)
   t94 = zext<?>(v15392)
   t95 = zext<?>(v15424)
   t96 = zext<?>(v15463)
   t97 = concat(extract<63:16>(v15509), (extract<15:0>(v15424) + zext<?>(v15503)))
   t98 = zext<?>(v15519)
   t99 = zext<?>(v15530)
  t100 = zext<?>(v15538)
  t101 = concat(0x0, (((~(v15566) & ~(v15570)) == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v15582)
  t103 = concat(extract<63:16>(v15520), ((extract<15:0>(v15424) + zext<?>(v15503)) + zext<?>(v15576)))
  t104 = zext<?>(v15593)
  t105 = zext<?>(v15602)
  t106 = zext<?>(v17148)
  t107 = concat(extract<63:8>(v17164), extract<7:0>(v17148))
  t108 = zext<?>(v17230)
  t109 = concat(extract<63:8>(v17231), 0x0)
  t110 = zext<?>(v17264)
  t111 = concat(extract<63:8>(v17265), (extract<7:0>(v17148) & 0x5))
  t112 = concat(extract<63:8>(v17265), (0x2 * (extract<7:0>(v17148) & 0x5)))
  t113 = concat(extract<63:8>(v17164), (extract<7:0>(v17148) - (0x2 * (extract<7:0>(v17148) & 0x5))))
  t114 = zext<?>(v17456)
  t115 = zext<?>(v17483)
  t116 = zext<?>(v17504)
  t117 = zext<?>(v17521)
  t118 = concat(extract<63:8>(v17522), (extract<7:0>((0xb + v17282)) & 0x1f))
  t119 = concat(extract<63:8>(v17164), ((extract<7:0>(v17148) - (0x2 * (extract<7:0>(v17148) & 0x5))) + 0xa))
  t120 = concat(extract<63:8>(v17164), (((extract<7:0>(v17148) - (0x2 * (extract<7:0>(v17148) & 0x5))) + 0xa) & 0x1f))
  t121 = concat(extract<63:8>(v17505), ((v17552 == 0) ? 0x1 : 0x0))
  t122 = concat(extract<63:8>(v17505), (((v17552 == 0) ? 0x1 : 0x0) - zext<?>(v17558)))
  t123 = concat(extract<63:8>(v17505), ((((v17552 == 0) ? 0x1 : 0x0) - zext<?>(v17558)) << 0x5))
  t124 = concat(extract<63:8>(v17505), (((((v17552 == 0) ? 0x1 : 0x0) - zext<?>(v17558)) << 0x5) | (extract<7:0>((0xb + v17282)) & 0x1f)))
  t125 = zext<?>(v17605)
  t126 = zext<?>(v17613)
  t127 = zext<?>(v17624)
  t128 = zext<?>(v17635)
  t129 = zext<?>(v17671)
  t130 = concat(0x0, (((~(v18274) & ~(v18278)) == 1) ? 0x1 : 0x0))
  t131 = concat(0x0, (((~(v18468) & ~(v18472)) == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v18628)
  t133 = zext<?>(v18631)
  t134 = concat(extract<63:16>(v18648), (extract<15:0>(v18631) + zext<?>(v18660)))
  t135 = zext<?>(v18722)
  t136 = zext<?>(v18747)
  t137 = zext<?>(v18756)
  t138 = zext<?>(v18767)
  t139 = zext<?>(v18783)
  t140 = zext<?>(v18797)
  t141 = concat(extract<63:16>(v18748), extract<15:0>(v18747))
  t142 = zext<?>(v18823)
  t143 = zext<?>(v18832)
  t144 = zext<?>(v18839)
  t145 = zext<?>(v18851)
  t146 = concat(extract<63:16>(v18840), (extract<15:0>(v18839) + zext<?>(v18863)))
  t147 = concat(extract<63:16>(v18887), (extract<15:0>(v18747) + zext<?>(v18881)))
  t148 = zext<?>(v18897)
  t149 = zext<?>(v18906)
  t150 = zext<?>(v18914)
  t151 = zext<?>(v18923)
  t152 = concat(extract<63:8>(v18907), (((((v17552 == 0) ? 0x1 : 0x0) - zext<?>(v17558)) << 0x5) | (extract<7:0>((0xb + v17282)) & 0x1f)))
  t153 = zext<?>(v18934)
  t154 = zext<?>(v18944)
  t155 = zext<?>(v18947)
  t156 = zext<?>(v18955)
  t157 = zext<?>(v18966)
  t158 = zext<?>(v18977)
  t159 = zext<?>(v18985)
  t160 = zext<?>(v18996)
  t161 = zext<?>(v19004)
  t162 = zext<?>(v19012)
  t163 = zext<?>(v19023)
  t164 = zext<?>(v19031)
  t165 = zext<?>(v19041)
  t166 = zext<?>(v19051)
  t167 = zext<?>(v19059)
  t168 = zext<?>(v19070)
  t169 = zext<?>(v19073)
  t170 = zext<?>(v19083)
  t171 = concat(extract<63:16>(v19013), (extract<15:0>(v19012) + zext<?>(v19094)))
  t172 = zext<?>(v19110)
  t173 = concat(extract<63:16>(v19013), ((extract<15:0>(v19012) + zext<?>(v19094)) - zext<?>(v19120)))
  t174 = zext<?>(v19134)
  t175 = zext<?>(v19143)
  t176 = zext<?>(v19152)
  t177 = zext<?>(v19155)
  t178 = zext<?>(v19163)
  t179 = concat(extract<63:16>(v19156), (extract<15:0>(v19155) + zext<?>(v19173)))
  t180 = concat(extract<63:16>(v19013), (((extract<15:0>(v19012) + zext<?>(v19094)) - zext<?>(v19120)) + zext<?>(v19189)))
  t181 = zext<?>(v19203)
  t182 = zext<?>(v19212)
  t183 = zext<?>(v19223)
  t184 = zext<?>(v19231)
  t185 = zext<?>(v19243)
  t186 = zext<?>(v19253)
  t187 = zext<?>(v19261)
  t188 = zext<?>(v19268)
  t189 = zext<?>(v19276)
  t190 = zext<?>(v19284)
  t191 = zext<?>(v19291)
  t192 = zext<?>(v19299)
  t193 = zext<?>(v19304)
  t194 = zext<?>(v19313)
  t195 = zext<?>(v19316)
  t196 = zext<?>(v19325)
  t197 = zext<?>(v19345)
  t198 = zext<?>(v19355)
  t199 = zext<?>(v19365)
  t200 = zext<?>(v19375)
  t201 = zext<?>(v19385)
  t202 = zext<?>(v19395)
  t203 = zext<?>(v19403)
  t204 = zext<?>(v19408)
  t205 = zext<?>(v19416)
  t206 = zext<?>(v19424)
  t207 = zext<?>(v19429)
  t208 = zext<?>(v19437)
  t209 = concat(0x0, (((~(v19454) & ~(v19458)) == 1) ? 0x1 : 0x0))
  t210 = concat(0x0, (((~(v19471) & ~(v19475)) == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v19496)
  t212 = zext<?>(v19505)
  t213 = zext<?>(v19514)
  t214 = zext<?>(v19523)
  t215 = zext<?>(v19532)
  t216 = zext<?>(v19541)
  t217 = zext<?>(v19550)
  t218 = concat(extract<63:16>(v19396), (extract<15:0>(v19395) + zext<?>(v19560)))
  t219 = zext<?>(v19574)
  t220 = zext<?>(v19585)
  t221 = zext<?>(v19590)
  t222 = zext<?>(v19598)
  t223 = zext<?>(v19608)
  t224 = zext<?>(v19616)
  t225 = zext<?>(v19624)
  t226 = zext<?>(v19627)
  t227 = zext<?>(v19638)
  t228 = zext<?>(v19646)
  t229 = zext<?>(v19658)
  t230 = zext<?>(v19668)
  t231 = zext<?>(v19677)
  t232 = zext<?>(v19688)
  t233 = zext<?>(v19699)
  t234 = zext<?>(v19707)
  t235 = zext<?>(v19715)
  t236 = zext<?>(v19725)
  t237 = concat(extract<63:16>(v19647), (extract<15:0>(v19646) + zext<?>(v19735)))
  t238 = concat(extract<63:16>(v19708), ((extract<15:0>(v19707) + extract<15:0>(v19574)) + zext<?>(v19751)))
  t239 = zext<?>(v19778)
  t240 = zext<?>(v19806)
  t241 = zext<?>(v19816)
  t242 = zext<?>(v19826)
  t243 = zext<?>(v19834)
  t244 = zext<?>(v19843)
  t245 = zext<?>(v19851)
  t246 = zext<?>(v19854)
  t247 = zext<?>(v19863)
  t248 = zext<?>(v19871)
  t249 = zext<?>(v19882)
  t250 = zext<?>(v19891)
  t251 = zext<?>(v19899)
  t252 = zext<?>(v19909)
  t253 = zext<?>(v19917)
  t254 = zext<?>(v19926)
  t255 = zext<?>(v19937)
  t256 = zext<?>(v19948)
  t257 = concat(extract<63:16>(v19872), ((extract<15:0>(v19871) + 0x632b) + zext<?>(v19958)))
  t258 = zext<?>(v19972)
  t259 = concat(extract<63:16>(v19872), (((extract<15:0>(v19871) + 0x632b) + zext<?>(v19958)) - zext<?>(v19984)))
  t260 = zext<?>(v19998)
  t261 = zext<?>(v20001)
  t262 = zext<?>(v20009)
  t263 = zext<?>(v20019)
  t264 = zext<?>(v20027)
  t265 = zext<?>(v20035)
  t266 = zext<?>(v20050)
  t267 = zext<?>(v20057)
  t268 = zext<?>(v20065)
  t269 = zext<?>(v20077)
  t270 = zext<?>(v20090)
  t271 = zext<?>(v20098)
  t272 = zext<?>(v20105)
  t273 = zext<?>(v20113)
  t274 = zext<?>(v20116)
  t275 = zext<?>(v20133)
  t276 = concat(extract<63:8>(v20142), (extract<7:0>(v20133) & 0x8))
  t277 = concat(extract<63:8>(v20142), (0x2 * (extract<7:0>(v20133) & 0x8)))
  t278 = zext<?>(v20159)
  t279 = concat(extract<63:8>(v20160), (extract<7:0>((0x8 + v20134)) + (0x2 * (extract<7:0>(v20133) & 0x8))))
  t280 = zext<?>(v20174)
  t281 = concat(extract<63:8>(v20195), (extract<7:0>(v20133) & 0x1f))
  t282 = concat(extract<63:8>(v20162), (extract<7:0>((0x8 + v20134)) & 0x1f))
  t283 = concat(extract<63:8>(v20160), ((extract<7:0>((0x8 + v20134)) + (0x2 * (extract<7:0>(v20133) & 0x8))) & 0x1f))
  t284 = concat(extract<63:8>(v20218), (extract<7:0>(v20133) >> 0x5))
  t285 = concat(extract<63:8>(v20218), ((extract<7:0>(v20133) >> 0x5) + zext<?>(v20229)))
  t286 = concat(extract<63:8>(v20218), (((extract<7:0>(v20133) >> 0x5) + zext<?>(v20229)) - zext<?>(v20258)))
  t287 = zext<?>(v20272)
  t288 = zext<?>(v20281)
  t289 = concat(extract<63:8>(v20218), ((((extract<7:0>(v20133) >> 0x5) + zext<?>(v20229)) - zext<?>(v20258)) << 0x5))
  t290 = concat(extract<63:8>(v20218), (((((extract<7:0>(v20133) >> 0x5) + zext<?>(v20229)) - zext<?>(v20258)) << 0x5) | ((extract<7:0>((0x8 + v20134)) + (0x2 * (extract<7:0>(v20133) & 0x8))) & 0x1f)))
  t291 = zext<?>(v20343)
  t292 = zext<?>(v20348)
  t293 = zext<?>(v20356)
  t294 = zext<?>(v20364)
  t295 = zext<?>(v20369)
  t296 = zext<?>(v20378)
  t297 = zext<?>(v20386)
  t298 = zext<?>(v20395)
  t299 = zext<?>(v20403)
  t300 = zext<?>(v20433)
  t301 = zext<?>(v20441)
  t302 = zext<?>(v20449)
  t303 = zext<?>(v20469)
  t304 = zext<?>(v20482)
  t305 = concat(0x0, (((~(v20499) & ~(v20503)) == 1) ? 0x1 : 0x0))
  t306 = zext<?>(v20507)
  t307 = concat(0x0, (((~(v20525) & ~(v20529)) == 1) ? 0x1 : 0x0))
  t308 = zext<?>(v20537)
  t309 = zext<?>(v20546)
  t310 = zext<?>(v20562)
  t311 = zext<?>(v20571)
  t312 = zext<?>(v20579)
  t313 = concat(extract<63:16>(v20580), (extract<15:0>(v20579) + zext<?>(v20591)))
  t314 = zext<?>(v20624)
  t315 = concat(extract<63:16>(v20625), (((extract<15:0>(v20579) + zext<?>(v20591)) + 0x27b9) + zext<?>(v20618)))
  t316 = zext<?>(v20635)
  t317 = concat(extract<63:16>(v20625), ((((extract<15:0>(v20579) + zext<?>(v20591)) + 0x27b9) + zext<?>(v20618)) - zext<?>(v20645)))
  t318 = zext<?>(v20659)
  t319 = zext<?>(v20667)
  t320 = (v21215 ^ v21211)
  t321 = (v21217 * v21211)
  t322 = (v21228 >> 0x3c)
  t323 = (v21237 >> 0x20)
  t324 = (v21239 >> (zext<64>(extract<7:0>(v21230)) & 0x3f))
  t325 = (v21246 ^ v21224)
  t326 = (v21262 ^ v21260)
  t327 = (v21264 * v21260)
  t328 = (v21275 >> 0x3c)
  t329 = (v21284 >> 0x20)
  t330 = (v21286 >> (zext<64>(extract<7:0>(v21277)) & 0x3f))
  t331 = (v21253 * v21211)
  t332 = (v21293 ^ v21271)
  t333 = (v21304 * v21260)
  t334 = (v21311 ^ v21300)
  t335 = (v21324 ^ v21322)
  t336 = (v21326 * v21322)
  t337 = (v21337 >> 0x3c)
  t338 = (v21346 >> 0x20)
  t339 = (v21348 >> (zext<64>(extract<7:0>(v21339)) & 0x3f))
  t340 = (v21362 ^ v21315)
  t341 = (v21355 ^ v21333)
  t342 = (v21384 * v21322)
  t343 = (v21391 ^ v21300)
  t344 = (v21402 ^ v21395)
  t345 = (v21462 | v21404)
  t346 = concat(extract<63:8>(v21395), ((v21469 == 1) ? 0x1 : 0x0))
  t347 = (v21475 ^ v21473)
  t348 = (v21477 * v21473)
  t349 = (v21488 >> 0x3c)
  t350 = (v21497 >> 0x20)
  t351 = (v21499 >> (zext<64>(extract<7:0>(v21490)) & 0x3f))
  t352 = (v21506 ^ v21484)
  t353 = (v21530 * v21473)
  t354 = (v21537 ^ v21300)
  t355 = (v21555 ^ v21548)
  t356 = concat(0x0, ((v21562 == 1) ? 0x1 : 0x0))
  t357 = (v21592 ^ v21590)
  t358 = (v21594 * v21590)
  t359 = (v21605 >> 0x3c)
  t360 = (v21614 >> 0x20)
  t361 = (v21616 >> (zext<64>(extract<7:0>(v21607)) & 0x3f))
  t362 = (v21623 ^ v21601)
  t363 = (v21630 * v21590)
  t364 = (v21637 ^ v21300)
  t365 = (v21664 + v21656)
  t366 = (v22609 * v22611)
  t367 = (v22613 - v22617)
  t368 = (v22663 - v22633)
  t369 = (v22677 - v22633)
  t370 = -(v22767)
  t371 = -(v22783)
  t372 = (v22905 * v22907)
  t373 = (v22943 * v22921)
  t374 = (v22949 * v22921)
  t375 = (v23016 | v21404)
  t376 = concat(extract<63:8>(v22997), 0x1)
  t377 = (v23018 | v21364)
  t378 = concat(extract<63:8>(v23036), ((v23041 == 0) ? 0x1 : 0x0))
  t379 = concat(extract<63:8>(v23036), (((v23041 == 0) ? 0x1 : 0x0) | 0x1))
  t380 = concat(extract<63:8>(v23036), ((((v23041 == 0) ? 0x1 : 0x0) | 0x1) & 0x4d))
  t381 = zext<?>(v23060)
  t382 = (v23078 * v23080)
  t383 = (v23108 * v23063)
  t384 = (v23120 - v23116)
  t385 = (v23140 + v23106)
  t386 = (v23453 * v23455)
  t387 = zext<?>(v23483)
  t388 = zext<?>(v23488)
  t389 = zext<?>(v23498)
  t390 = zext<?>(v23501)
  t391 = zext<?>(v23512)
  t392 = zext<?>(v23523)
  t393 = zext<?>(v23531)
  t394 = concat(0x0, ((v23548 == 1) ? 0x1 : 0x0))
  t395 = zext<?>(v23558)
  t396 = zext<?>(v23561)
  t397 = zext<?>(v23580)
  t398 = (v23602 << 0x1f)
  t399 = (v23524 | v23604)
  t400 = concat(extract<63:8>(v23604), ((v23623 == 1) ? 0x1 : 0x0))
  t401 = concat(0x0, (((v23548 == 1) ? 0x1 : 0x0) & ((v23623 == 1) ? 0x1 : 0x0)))
  t402 = concat(0x0, ((((v23548 == 1) ? 0x1 : 0x0) & ((v23623 == 1) ? 0x1 : 0x0)) - zext<?>(v23636)))
  t403 = (v23611 & v23759)
  t404 = zext<?>(v23769)
  t405 = (v23770 << 0x3e)
  t406 = (v23761 | v23772)
  t407 = (v23786 * v23779)
  t408 = (v23792 * v13397)
  t409 = extract<63:56>(v2048)
  t410 = extract<55:48>(v2048)
  t411 = extract<47:40>(v2048)
  t412 = extract<39:32>(v2048)
  t413 = extract<31:24>(v2048)
  t414 = extract<23:16>(v2048)
  t415 = extract<15:8>(v2048)
  t416 = extract<63:56>(v2050)
  t417 = extract<55:48>(v2050)
  t418 = extract<47:40>(v2050)
  t419 = extract<39:32>(v2050)
  t420 = extract<31:24>(v2050)
  t421 = extract<23:16>(v2050)
  t422 = extract<15:8>(v2050)
  t423 = extract<63:56>(v2054)
  t424 = extract<55:48>(v2054)
  t425 = extract<47:40>(v2054)
  t426 = extract<39:32>(v2054)
  t427 = extract<31:24>(v2054)
  t428 = extract<23:16>(v2054)
  t429 = extract<15:8>(v2054)
  t430 = extract<63:56>(v2058)
  t431 = extract<55:48>(v2058)
  t432 = extract<47:40>(v2058)
  t433 = extract<39:32>(v2058)
  t434 = extract<31:24>(v2058)
  t435 = extract<23:16>(v2058)
  t436 = extract<15:8>(v2058)
  t437 = extract<63:56>(v2056)
  t438 = extract<55:48>(v2056)
  t439 = extract<47:40>(v2056)
  t440 = extract<39:32>(v2056)
  t441 = extract<31:24>(v2056)
  t442 = extract<23:16>(v2056)
  t443 = extract<15:8>(v2056)
  t444 = extract<63:56>(v2051)
  t445 = extract<55:48>(v2051)
  t446 = extract<47:40>(v2051)
  t447 = extract<39:32>(v2051)
  t448 = extract<31:24>(v2051)
  t449 = extract<23:16>(v2051)
  t450 = extract<15:8>(v2051)
  t451 = extract<63:56>(v2053)
  t452 = extract<55:48>(v2053)
  t453 = extract<47:40>(v2053)
  t454 = extract<39:32>(v2053)
  t455 = extract<31:24>(v2053)
  t456 = extract<23:16>(v2053)
  t457 = extract<15:8>(v2053)
  t458 = extract<63:56>(v2055)
  t459 = extract<55:48>(v2055)
  t460 = extract<47:40>(v2055)
  t461 = extract<39:32>(v2055)
  t462 = extract<31:24>(v2055)
  t463 = extract<23:16>(v2055)
  t464 = extract<15:8>(v2055)
  t465 = extract<63:56>(v2057)
  t466 = extract<55:48>(v2057)
  t467 = extract<47:40>(v2057)
  t468 = extract<39:32>(v2057)
  t469 = extract<31:24>(v2057)
  t470 = extract<23:16>(v2057)
  t471 = extract<15:8>(v2057)
  t472 = extract<63:56>(v2403)
  t473 = extract<55:48>(v2403)
  t474 = extract<47:40>(v2403)
  t475 = extract<39:32>(v2403)
  t476 = extract<31:24>(v2403)
  t477 = extract<23:16>(v2403)
  t478 = extract<15:8>(v2403)
  t479 = extract<63:56>(v2059)
  t480 = extract<55:48>(v2059)
  t481 = extract<47:40>(v2059)
  t482 = extract<39:32>(v2059)
  t483 = extract<31:24>(v2059)
  t484 = extract<23:16>(v2059)
  t485 = extract<15:8>(v2059)
  t486 = extract<63:56>(v2049)
  t487 = extract<55:48>(v2049)
  t488 = extract<47:40>(v2049)
  t489 = extract<39:32>(v2049)
  t490 = extract<31:24>(v2049)
  t491 = extract<23:16>(v2049)
  t492 = extract<15:8>(v2049)
  t493 = extract<63:56>(v2805)
  t494 = extract<55:48>(v2805)
  t495 = extract<47:40>(v2805)
  t496 = extract<39:32>(v2805)
  t497 = extract<31:24>(v2805)
  t498 = extract<23:16>(v2805)
  t499 = extract<15:8>(v2805)
  t500 = extract<63:56>(v2820)
  t501 = extract<55:48>(v2820)
  t502 = extract<47:40>(v2820)
  t503 = extract<39:32>(v2820)
  t504 = extract<31:24>(v2820)
  t505 = extract<23:16>(v2820)
  t506 = extract<15:8>(v2820)
  t507 = extract<63:56>(v3013)
  t508 = extract<55:48>(v3013)
  t509 = extract<47:40>(v3013)
  t510 = extract<39:32>(v3013)
  t511 = extract<31:24>(v3013)
  t512 = extract<23:16>(v3013)
  t513 = extract<15:8>(v3013)
  t514 = extract<63:56>(v3043)
  t515 = extract<55:48>(v3043)
  t516 = extract<47:40>(v3043)
  t517 = extract<39:32>(v3043)
  t518 = extract<31:24>(v3043)
  t519 = extract<23:16>(v3043)
  t520 = extract<15:8>(v3043)
  t521 = extract<63:56>(v3069)
  t522 = extract<55:48>(v3069)
  t523 = extract<47:40>(v3069)
  t524 = extract<39:32>(v3069)
  t525 = extract<31:24>(v3069)
  t526 = extract<23:16>(v3069)
  t527 = extract<15:8>(v3069)
  t528 = extract<63:56>(v3095)
  t529 = extract<55:48>(v3095)
  t530 = extract<47:40>(v3095)
  t531 = extract<39:32>(v3095)
  t532 = extract<31:24>(v3095)
  t533 = extract<23:16>(v3095)
  t534 = extract<15:8>(v3095)
  t535 = extract<31:0>(v3121)
  t536 = (v3125 & 0x3fffff)
  t537 = (v3138 & 0x3fffff)
  t538 = extract<31:0>(v3175)
  t539 = (v3182 & 0x3fffff)
  t540 = extract<31:0>(v3252)
  t541 = (v3218 & 0x3fffff)
  t542 = extract<63:56>(v9103)
  t543 = extract<55:48>(v9103)
  t544 = extract<47:40>(v9103)
  t545 = extract<39:32>(v9103)
  t546 = extract<31:24>(v9103)
  t547 = extract<23:16>(v9103)
  t548 = extract<15:8>(v9103)
  t549 = extract<63:56>(v9286)
  t550 = extract<55:48>(v9286)
  t551 = extract<47:40>(v9286)
  t552 = extract<39:32>(v9286)
  t553 = extract<31:24>(v9286)
  t554 = extract<23:16>(v9286)
  t555 = extract<15:8>(v9286)
  t556 = extract<63:56>(v9331)
  t557 = extract<55:48>(v9331)
  t558 = extract<47:40>(v9331)
  t559 = extract<39:32>(v9331)
  t560 = extract<31:24>(v9331)
  t561 = extract<23:16>(v9331)
  t562 = extract<15:8>(v9331)
  t563 = extract<63:56>(v9845)
  t564 = extract<55:48>(v9845)
  t565 = extract<47:40>(v9845)
  t566 = extract<39:32>(v9845)
  t567 = extract<31:24>(v9845)
  t568 = extract<23:16>(v9845)
  t569 = extract<15:8>(v9845)
  t570 = extract<31:0>(v10186)
  t571 = extract<63:56>(v10150)
  t572 = extract<55:48>(v10150)
  t573 = extract<47:40>(v10150)
  t574 = extract<39:32>(v10150)
  t575 = extract<31:24>(v10150)
  t576 = extract<23:16>(v10150)
  t577 = extract<15:8>(v10150)
  t578 = extract<63:56>(v10941)
  t579 = extract<55:48>(v10941)
  t580 = extract<47:40>(v10941)
  t581 = extract<39:32>(v10941)
  t582 = extract<31:24>(v10941)
  t583 = extract<23:16>(v10941)
  t584 = extract<15:8>(v10941)
  t585 = extract<63:56>(v11096)
  t586 = extract<55:48>(v11096)
  t587 = extract<47:40>(v11096)
  t588 = extract<39:32>(v11096)
  t589 = extract<31:24>(v11096)
  t590 = extract<23:16>(v11096)
  t591 = extract<15:8>(v11096)
  t592 = extract<63:56>(v11284)
  t593 = extract<55:48>(v11284)
  t594 = extract<47:40>(v11284)
  t595 = extract<39:32>(v11284)
  t596 = extract<31:24>(v11284)
  t597 = extract<23:16>(v11284)
  t598 = extract<15:8>(v11284)
  t599 = extract<63:56>(v12145)
  t600 = extract<55:48>(v12145)
  t601 = extract<47:40>(v12145)
  t602 = extract<39:32>(v12145)
  t603 = extract<31:24>(v12145)
  t604 = extract<23:16>(v12145)
  t605 = extract<15:8>(v12145)
  t606 = extract<63:56>(v12523)
  t607 = extract<55:48>(v12523)
  t608 = extract<47:40>(v12523)
  t609 = extract<39:32>(v12523)
  t610 = extract<31:24>(v12523)
  t611 = extract<23:16>(v12523)
  t612 = extract<15:8>(v12523)
  t613 = extract<63:56>(v13215)
  t614 = extract<55:48>(v13215)
  t615 = extract<47:40>(v13215)
  t616 = extract<39:32>(v13215)
  t617 = extract<31:24>(v13215)
  t618 = extract<23:16>(v13215)
  t619 = extract<15:8>(v13215)
  t620 = extract<63:56>(v13254)
  t621 = extract<55:48>(v13254)
  t622 = extract<47:40>(v13254)
  t623 = extract<39:32>(v13254)
  t624 = extract<31:24>(v13254)
  t625 = extract<23:16>(v13254)
  t626 = extract<15:8>(v13254)
  t627 = extract<63:56>(v13267)
  t628 = extract<55:48>(v13267)
  t629 = extract<47:40>(v13267)
  t630 = extract<39:32>(v13267)
  t631 = extract<31:24>(v13267)
  t632 = extract<23:16>(v13267)
  t633 = extract<15:8>(v13267)
  t634 = extract<63:56>(v13306)
  t635 = extract<55:48>(v13306)
  t636 = extract<47:40>(v13306)
  t637 = extract<39:32>(v13306)
  t638 = extract<31:24>(v13306)
  t639 = extract<23:16>(v13306)
  t640 = extract<15:8>(v13306)
  t641 = extract<63:56>(v13319)
  t642 = extract<55:48>(v13319)
  t643 = extract<47:40>(v13319)
  t644 = extract<39:32>(v13319)
  t645 = extract<31:24>(v13319)
  t646 = extract<23:16>(v13319)
  t647 = extract<15:8>(v13319)
  t648 = extract<63:56>(v13332)
  t649 = extract<55:48>(v13332)
  t650 = extract<47:40>(v13332)
  t651 = extract<39:32>(v13332)
  t652 = extract<31:24>(v13332)
  t653 = extract<23:16>(v13332)
  t654 = extract<15:8>(v13332)
  t655 = extract<63:56>(v13371)
  t656 = extract<55:48>(v13371)
  t657 = extract<47:40>(v13371)
  t658 = extract<39:32>(v13371)
  t659 = extract<31:24>(v13371)
  t660 = extract<23:16>(v13371)
  t661 = extract<15:8>(v13371)
  t662 = extract<63:56>(v13384)
  t663 = extract<55:48>(v13384)
  t664 = extract<47:40>(v13384)
  t665 = extract<39:32>(v13384)
  t666 = extract<31:24>(v13384)
  t667 = extract<23:16>(v13384)
  t668 = extract<15:8>(v13384)
  t669 = extract<63:56>(v13397)
  t670 = extract<55:48>(v13397)
  t671 = extract<47:40>(v13397)
  t672 = extract<39:32>(v13397)
  t673 = extract<31:24>(v13397)
  t674 = extract<23:16>(v13397)
  t675 = extract<15:8>(v13397)
  t676 = (extract<31:0>(v15235) * 0x75782d29)
  t677 = extract<63:56>(v15243)
  t678 = extract<55:48>(v15243)
  t679 = extract<47:40>(v15243)
  t680 = extract<39:32>(v15243)
  t681 = extract<31:24>(v15242)
  t682 = extract<23:16>(v15242)
  t683 = extract<15:8>(v15242)
  t684 = (v15242 & 0x1ffff)
  t685 = (v15242 & 0x7fffc360)
  t686 = (v15343 + v15343)
  t687 = -(v15351)
  t688 = extract<31:0>((v15279 + v15361))
  t689 = (v15369 + 0xc360)
  t690 = extract<31:0>((0xc360 + v15279))
  t691 = (v15381 & 0x1ffff)
  t692 = (v15242 >> 0x11)
  t693 = extract<63:56>(v15425)
  t694 = extract<55:48>(v15425)
  t695 = extract<47:40>(v15425)
  t696 = extract<39:32>(v15425)
  t697 = extract<31:24>(v15424)
  t698 = extract<23:16>(v15424)
  t699 = extract<15:8>(v15424)
  t700 = (v15242 >> 0x10)
  t701 = extract<31:24>(v15463)
  t702 = extract<23:16>(v15463)
  t703 = extract<15:8>(v15463)
  t704 = extract<31:0>(v15511)
  t705 = (v15519 & 0x166f)
  t706 = (v15372 & 0x1ffff)
  t707 = extract<63:56>(v15539)
  t708 = extract<55:48>(v15539)
  t709 = extract<47:40>(v15539)
  t710 = extract<39:32>(v15539)
  t711 = extract<31:24>(v15538)
  t712 = extract<23:16>(v15538)
  t713 = extract<15:8>(v15538)
  t714 = (v15538 - v15392)
  t715 = (v15392 - v15384)
  t716 = extract<31:0>((v15572 + (v15531 * 0x2)))
  t717 = (extract<31:0>(v15585) - v15582)
  t718 = (v15593 << 0x11)
  t719 = extract<63:56>(v15603)
  t720 = extract<55:48>(v15603)
  t721 = extract<47:40>(v15603)
  t722 = extract<39:32>(v15603)
  t723 = extract<31:24>(v15602)
  t724 = extract<23:16>(v15602)
  t725 = extract<15:8>(v15602)
  t726 = (v15242 >> 0x1d)
  t727 = extract<31:0>(v17213)
  t728 = extract<31:0>(v17256)
  t729 = extract<31:24>(v17456)
  t730 = extract<23:16>(v17456)
  t731 = extract<15:8>(v17456)
  t732 = extract<7:0>(v17456)
  t733 = extract<31:24>((v15242 & 0x1ffff))
  t734 = extract<23:16>((v15242 & 0x1ffff))
  t735 = extract<15:8>((v15242 & 0x1ffff))
  t736 = extract<63:56>(v17484)
  t737 = extract<55:48>(v17484)
  t738 = extract<47:40>(v17484)
  t739 = extract<39:32>(v17484)
  t740 = extract<31:24>(v17483)
  t741 = extract<23:16>(v17483)
  t742 = extract<15:8>(v17483)
  t743 = extract<31:24>(v17504)
  t744 = extract<23:16>(v17504)
  t745 = extract<15:8>(v17504)
  t746 = extract<31:0>((0xb + v17282))
  t747 = ((((extract<7:0>(v17148) - (0x2 * (extract<7:0>(v17148) & 0x5))) + 0xa) & 0x1f) - 0x1f)
  t748 = ((((extract<7:0>(v17148) - (0x2 * (extract<7:0>(v17148) & 0x5))) + 0xa) & 0x1f) - (extract<7:0>((0xb + v17282)) & 0x1f))
  t749 = extract<63:56>(v16887)
  t750 = extract<55:48>(v16887)
  t751 = extract<47:40>(v16887)
  t752 = extract<39:32>(v16887)
  t753 = (v15242 & 0x7fffe657)
  t754 = (v17605 + v17605)
  t755 = (0x1e657 + v15242)
  t756 = (v17624 - v17613)
  t757 = extract<63:56>(v17636)
  t758 = extract<55:48>(v17636)
  t759 = extract<47:40>(v17636)
  t760 = extract<39:32>(v17636)
  t761 = extract<31:24>(v17635)
  t762 = extract<23:16>(v17635)
  t763 = extract<15:8>(v17635)
  t764 = (v17624 & 0x1ffff)
  t765 = extract<31:24>(v17671)
  t766 = extract<23:16>(v17671)
  t767 = extract<15:8>(v17671)
  t768 = extract<7:0>(v17671)
  t769 = extract<63:56>(v17944)
  t770 = extract<55:48>(v17944)
  t771 = extract<47:40>(v17944)
  t772 = extract<39:32>(v17944)
  t773 = -((v15242 & 0x1ffff))
  t774 = extract<31:0>(v18280)
  t775 = (v17483 - (v15242 & 0x1ffff))
  t776 = (v15424 + v18628)
  t777 = (extract<31:0>(v18666) - extract<31:0>(v18474))
  t778 = (v18722 - extract<31:0>(v18474))
  t779 = (v17483 >> 0x10)
  t780 = extract<31:0>((v18768 + (v18775 * 0x2)))
  t781 = (v17504 >> 0x10)
  t782 = extract<31:0>(v18815)
  t783 = extract<31:0>((v18798 + (v18824 * 0x2)))
  t784 = (v18832 & 0x23c7)
  t785 = (v17635 & 0x1ffff)
  t786 = (v17671 - v18851)
  t787 = (v17671 - v17504)
  t788 = (extract<31:0>(v18889) - extract<31:0>(v18871))
  t789 = (v18897 << 0x11)
  t790 = (v18851 + v18906)
  t791 = (v18914 + 0xa3c60000)
  t792 = (v18923 >> (zext<32>((((((v17552 == 0) ? 0x1 : 0x0) - zext<?>(v17558)) << 0x5) | (extract<7:0>((0xb + v17282)) & 0x1f))) & 0x1f))
  t793 = extract<31:0>((v18935 + v18942))
  t794 = (v15242 & v18934)
  t795 = (v18947 + v18947)
  t796 = (v18944 - v18955)
  t797 = (v18934 >> 0x11)
  t798 = (v18977 + v18823)
  t799 = (v18934 >> 0x10)
  t800 = (v18996 & v18832)
  t801 = (v18985 - v19004)
  t802 = (v18934 & 0x1ffff)
  t803 = (v18944 & 0x1ffff)
  t804 = (0x7fffe657 & v18966)
  t805 = (v18966 & 0x1ffff)
  t806 = (v19041 + v19041)
  t807 = extract<31:0>((v18967 + v19068))
  t808 = (v19070 & 0x1ffff)
  t809 = -(v19059)
  t810 = (v19031 - v19023)
  t811 = (v19051 >> 0x10)
  t812 = (v19031 - v19051)
  t813 = (v18966 + v19083)
  t814 = (v19134 + 0x1e657)
  t815 = extract<31:0>((v19111 + (v19126 * 0x2)))
  t816 = (v19152 & 0x23c7)
  t817 = (v19143 & 0x1ffff)
  t818 = (v19073 - v19163)
  t819 = (v19073 - 0x1e657)
  t820 = (extract<31:0>(v19195) - extract<31:0>(v19179))
  t821 = (v19203 + 0x51e3)
  t822 = (v19212 << 0x11)
  t823 = (v19223 | v19163)
  t824 = (v19231 & 0x3fff8000)
  t825 = (v19231 & 0x7fff)
  t826 = (v19253 * 0x1bae)
  t827 = (v19261 << 0xf)
  t828 = (v19243 >> 0xf)
  t829 = (v19276 * 0x3307)
  t830 = (v19284 << 0xf)
  t831 = (v19253 * 0x3307)
  t832 = (v19291 + v19299)
  t833 = extract<31:0>((v19305 + v19269))
  t834 = (v19268 + v19304)
  t835 = (v19316 + 0x12b05)
  t836 = extract<31:24>(v19325)
  t837 = extract<23:16>(v19325)
  t838 = extract<15:8>(v19325)
  t839 = (v19304 & 0x3fffffff)
  t840 = (v19313 & 0x3fffffff)
  t841 = (v19313 & 0x1ffff)
  t842 = (v19325 & 0x1ffff)
  t843 = (v19375 >> 0xc)
  t844 = (v19355 >> 0x11)
  t845 = (v19276 * 0x1bae)
  t846 = (v19212 >> 0xd)
  t847 = (v19408 & 0x3)
  t848 = (v19416 * 0x3307)
  t849 = (v19261 >> 0xf)
  t850 = (v19284 >> 0xf)
  t851 = (v19299 - v19345)
  t852 = (v19345 - v19355)
  t853 = (v19424 + v19253)
  t854 = (v19496 + v19403)
  t855 = (v19505 + v19429)
  t856 = (v19514 + v19437)
  t857 = (v19523 + extract<31:0>(v19460))
  t858 = (v19532 + extract<31:0>(v19483))
  t859 = (v19541 << 0xd)
  t860 = (v19375 - v19365)
  t861 = (extract<31:0>(v19566) + v19550)
  t862 = extract<31:0>((v19575 + v19583))
  t863 = (v19585 << 0x5)
  t864 = (v19590 | v19385)
  t865 = (v19585 & 0x7fff)
  t866 = (v19375 >> 0x10)
  t867 = extract<31:0>((v19617 + (v19575 * 0x2)))
  t868 = (v19624 + 0xc656)
  t869 = (v19608 >> 0xb)
  t870 = (v19638 & v19627)
  t871 = (v19598 & v19325)
  t872 = (v19598 + v19325)
  t873 = (v19658 + v19658)
  t874 = (v19668 - v19677)
  t875 = (v19598 & 0x1ffff)
  t876 = (v19608 >> 0xc)
  t877 = (v19668 & 0x1ffff)
  t878 = (v19688 & 0x1ffff)
  t879 = (v19715 - v19725)
  t880 = (v19715 - v19699)
  t881 = (extract<31:0>(v19770) - extract<31:0>(v19741))
  t882 = (v19688 << 0x9)
  t883 = (0xfc | v19806)
  t884 = (v19688 << 0x8)
  t885 = (v19826 + v19778)
  t886 = (v19725 >> 0x10)
  t887 = extract<31:0>((v19844 + (v19779 * 0x2)))
  t888 = (v19851 + 0x4656)
  t889 = (v19854 & v19816)
  t890 = (v19834 - v19863)
  t891 = (v19871 + 0x632b)
  t892 = (v19882 >> 0xa)
  t893 = (v19891 & 0x1f)
  t894 = (v19899 & v19688)
  t895 = (v19909 + v19909)
  t896 = (v19688 + v19899)
  t897 = (v19926 - v19917)
  t898 = (v19926 & 0x1ffff)
  t899 = (v19948 - v19899)
  t900 = (v19937 & 0x1ffff)
  t901 = (v19948 - v19972)
  t902 = extract<31:0>(v19990)
  t903 = (v19998 << 0x11)
  t904 = (v20001 | v19972)
  t905 = (0x3fff8000 & v20009)
  t906 = (v20009 & 0x7fff)
  t907 = (v20019 >> 0xf)
  t908 = extract<31:24>(v20035)
  t909 = extract<23:16>(v20035)
  t910 = extract<15:8>(v20035)
  t911 = (v20035 * 0x10ad)
  t912 = (v20050 << 0xf)
  t913 = (v20027 * 0x10ad)
  t914 = extract<31:24>(v20065)
  t915 = extract<23:16>(v20065)
  t916 = extract<15:8>(v20065)
  t917 = (v20057 + v20065)
  t918 = (v20077 & 0x3fffffff)
  t919 = (v20027 * 0x4842)
  t920 = (v20098 << 0xf)
  t921 = extract<31:0>((v20078 + v20106))
  t922 = (0x3fffffff & v20113)
  t923 = extract<31:24>(v20116)
  t924 = extract<23:16>(v20116)
  t925 = extract<15:8>(v20116)
  t926 = (v20113 + 0x9ad7)
  t927 = extract<31:0>((0x8 + v20134))
  t928 = (v20133 & 0x1ffff)
  t929 = extract<63:56>(v20175)
  t930 = extract<55:48>(v20175)
  t931 = extract<47:40>(v20175)
  t932 = extract<39:32>(v20175)
  t933 = extract<31:24>(v20174)
  t934 = extract<23:16>(v20174)
  t935 = extract<15:8>(v20174)
  t936 = ((extract<7:0>((0x8 + v20134)) & 0x1f) - (extract<7:0>(v20133) & 0x1f))
  t937 = ((extract<7:0>((0x8 + v20134)) & 0x1f) - ((extract<7:0>((0x8 + v20134)) + (0x2 * (extract<7:0>(v20133) & 0x8))) & 0x1f))
  t938 = (v20105 + v20077)
  t939 = (v20272 + 0x9adf)
  t940 = (v20035 * 0x4842)
  t941 = (extract<31:0>(v19990) >> 0xd)
  t942 = (v20348 & 0x3)
  t943 = (v20356 * 0x10ad)
  t944 = (v20364 + v20343)
  t945 = (v20098 >> 0xf)
  t946 = (v20378 + v20369)
  t947 = (v20050 >> 0xf)
  t948 = (v20395 + v20386)
  t949 = (v20281 & 0x1ffff)
  t950 = (v20133 & 0x8)
  t951 = (v20441 + v20441)
  t952 = extract<63:56>(v20450)
  t953 = extract<55:48>(v20450)
  t954 = extract<47:40>(v20450)
  t955 = extract<39:32>(v20450)
  t956 = extract<31:24>(v20449)
  t957 = extract<23:16>(v20449)
  t958 = extract<15:8>(v20449)
  t959 = (v20281 - v20449)
  t960 = (v20116 >> 0x11)
  t961 = (v20065 - v20090)
  t962 = (extract<31:0>(v20505) + v20403)
  t963 = (v20090 - v20116)
  t964 = (v15538 + v15602)
  t965 = (v20537 + 0x2cde0000)
  t966 = extract<31:24>(v20546)
  t967 = extract<23:16>(v20546)
  t968 = extract<15:8>(v20546)
  t969 = (extract<31:0>(v20531) + v20507)
  t970 = (v20562 << 0xd)
  t971 = (v20571 | v20482)
  t972 = (v20174 - 0x9ad7)
  t973 = extract<63:56>(v20580)
  t974 = extract<55:48>(v20580)
  t975 = extract<47:40>(v20580)
  t976 = extract<39:32>(v20580)
  t977 = extract<31:24>(v20579)
  t978 = extract<23:16>(v20579)
  t979 = extract<15:8>((extract<15:0>(v20579) + zext<?>(v20591)))
  t980 = (v20433 - 0x8)
  t981 = extract<31:0>(v20597)
  t982 = (v20469 & 0x1ffff)
  t983 = (v20433 - v20635)
  t984 = (extract<31:0>(v20651) << 0x11)
  t985 = (v20659 | v20635)
  t986 = extract<63:56>(v21364)
  t987 = extract<55:48>(v21364)
  t988 = extract<47:40>(v21364)
  t989 = extract<39:32>(v21364)
  t990 = extract<31:24>(v21364)
  t991 = extract<23:16>(v21364)
  t992 = extract<15:8>(v21364)
  t993 = extract<63:56>(v21404)
  t994 = extract<55:48>(v21404)
  t995 = extract<47:40>(v21404)
  t996 = extract<39:32>(v21404)
  t997 = extract<31:24>(v21404)
  t998 = extract<23:16>(v21404)
  t999 = extract<15:8>(v21404)
  t1000 = extract<31:24>(v20667)
  t1001 = extract<23:16>(v20667)
  t1002 = extract<15:8>(v20667)
  t1003 = extract<63:56>(v21557)
  t1004 = extract<55:48>(v21557)
  t1005 = extract<47:40>(v21557)
  t1006 = extract<39:32>(v21557)
  t1007 = extract<31:24>(v21557)
  t1008 = extract<23:16>(v21557)
  t1009 = extract<15:8>(v21557)
  t1010 = extract<63:56>(v22740)
  t1011 = extract<55:48>(v22740)
  t1012 = extract<47:40>(v22740)
  t1013 = extract<39:32>(v22740)
  t1014 = extract<31:24>(v22740)
  t1015 = extract<23:16>(v22740)
  t1016 = extract<15:8>(v22740)
  t1017 = extract<63:56>(v22886)
  t1018 = extract<55:48>(v22886)
  t1019 = extract<47:40>(v22886)
  t1020 = extract<39:32>(v22886)
  t1021 = extract<31:24>(v22886)
  t1022 = extract<23:16>(v22886)
  t1023 = extract<15:8>(v22886)
  t1024 = extract<63:56>(v22997)
  t1025 = extract<55:48>(v22997)
  t1026 = extract<47:40>(v22997)
  t1027 = extract<39:32>(v22997)
  t1028 = extract<31:24>(v22997)
  t1029 = extract<23:16>(v22997)
  t1030 = extract<15:8>(v22997)
  t1031 = ((((v23041 == 0) ? 0x1 : 0x0) | 0x1) & 0x4d)
  t1032 = zext<?>(v23059)
  t1033 = extract<31:0>((0x27b9 + v23481))
  t1034 = (v23483 << 0x11)
  t1035 = extract<31:0>((v23489 + v23496))
  t1036 = (v23498 + 0x8)
  t1037 = (v23501 - v20449)
  t1038 = (v23512 & 0x7fffffff)
  t1039 = (v23501 & 0x7fffffff)
  t1040 = (v23531 - 0x8)
  t1041 = extract<31:0>(v23554)
  t1042 = (v23558 + zext<?>(v23556))
  t1043 = (v23531 - v23523)
  t1044 = (v23561 - zext<?>(v23572))
  t1045 = (v23561 - v23580)
  t1046 = extract<63:56>(v23657)
  t1047 = extract<55:48>(v23657)
  t1048 = extract<47:40>(v23657)
  t1049 = extract<39:32>(v23657)
  t1050 = extract<31:24>(v23657)
  t1051 = extract<23:16>(v23657)
  t1052 = extract<15:8>(v23657)
  t1053 = extract<63:56>(v23670)
  t1054 = extract<55:48>(v23670)
  t1055 = extract<47:40>(v23670)
  t1056 = extract<39:32>(v23670)
  t1057 = extract<31:24>(v23670)
  t1058 = extract<23:16>(v23670)
  t1059 = extract<15:8>(v23670)
  t1060 = extract<63:56>(v23683)
  t1061 = extract<55:48>(v23683)
  t1062 = extract<47:40>(v23683)
  t1063 = extract<39:32>(v23683)
  t1064 = extract<31:24>(v23683)
  t1065 = extract<23:16>(v23683)
  t1066 = extract<15:8>(v23683)
  t1067 = extract<63:56>(v23148)
  t1068 = extract<55:48>(v23148)
  t1069 = extract<47:40>(v23148)
  t1070 = extract<39:32>(v23148)
  t1071 = extract<31:24>(v23148)
  t1072 = extract<23:16>(v23148)
  t1073 = extract<15:8>(v23148)
  t1074 = extract<63:56>(v23213)
  t1075 = extract<55:48>(v23213)
  t1076 = extract<47:40>(v23213)
  t1077 = extract<39:32>(v23213)
  t1078 = extract<31:24>(v23213)
  t1079 = extract<23:16>(v23213)
  t1080 = extract<15:8>(v23213)
  t1081 = extract<63:56>(v23465)
  t1082 = extract<55:48>(v23465)
  t1083 = extract<47:40>(v23465)
  t1084 = extract<39:32>(v23465)
  t1085 = extract<31:24>(v23465)
  t1086 = extract<23:16>(v23465)
  t1087 = extract<15:8>(v23465)
  t1088 = ((((v23548 == 1) ? 0x1 : 0x0) & ((v23623 == 1) ? 0x1 : 0x0)) - zext<?>(v23636))
  t1089 = zext<?>(v23768)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401c4480: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140686512: mov rbp, rsp
    rbp = v2770;

    // 0x14068651c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140686527: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140686538: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140686547: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140686553: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140686579: mov rdx, rcx
    rdx = v2818;

    // 0x14068658b: mov rdi, rdx
    rdi = v2904;

    // 0x1406865a1: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1406865d6: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1406865e9: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1406865f8: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x140686616: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140686634: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14068665e: imul rcx, rdx
    rcx = t1;

    // 0x140686662: mov ebx, ecx
    rbx = t2;

    // 0x140686669: and ebx, edx
    rbx = t3;

    // 0x14068666b: lea eax, [rsi + rcx]
    rax = t4;

    // 0x14068666e: and eax, edx
    rax = t5;

    // 0x140686676: mov rdx, rsi
    rdx = v3108;

    // 0x140686679: mov r9, rsi
    r9 = v3108;

    // 0x140686687: mov r8, rcx
    r8 = v3121;

    // 0x14068668a: shr r8, 0x16
    r8 = t6;

    // 0x14068668e: mov edi, r8d
    rdi = t7;

    // 0x140686691: and edi, r11d
    rdi = t8;

    // 0x14068669e: add r8d, edx
    r8 = t9;

    // 0x1406866a1: mov ebx, r8d
    rbx = t9;

    // 0x1406866a4: shl r8, 0x16
    r8 = t10;

    // 0x1406866a8: or rax, r8
    rax = t11;

    // 0x1406866ab: mov r8, r9
    r8 = v3153;

    // 0x1406866b2: shr rcx, 0x2c
    rcx = t12;

    // 0x1406866b6: add ecx, r8d
    rcx = t13;

    // 0x1406866b9: and ebx, r11d
    rbx = t14;

    // 0x1406866d6: add edi, ecx
    rdi = t13;

    // 0x1406866d8: and rax, r15
    rax = t15;

    // 0x1406866f3: mov r15, qword ptr [rbp - 0x18]
    r15 = v2833;

    // 0x1406866fa: add rcx, rax
    rcx = t16;

    // 0x1406866fd: shl rdi, 0x2c
    rdi = t17;

    // 0x140686701: add rcx, rdi
    rcx = t18;

    // 0x140686704: mov rbx, r14
    rbx = v2865;

    // 0x14068671c: mov r14, r15
    r14 = v3370;

    // 0x140686734: mov rsi, rax
    rsi = v3451;

    // 0x140686737: mov r9, rax
    r9 = v3451;

    // 0x14068673a: xor rsi, rdx
    rsi = v3453;

    // 0x140686741: mov rcx, rsi
    rcx = v3466;

    // 0x140686748: mov rax, rsi
    rax = v3466;

    // 0x14068675c: mov r8, r9
    r8 = v3457;

    // 0x14068675f: mov r10, r9
    r10 = v3457;

    // 0x140686762: xor r8, rdi
    r8 = v3495;

    // 0x140686769: mov rcx, r8
    rcx = v3508;

    // 0x140686770: mov r9, r8
    r9 = v3508;

    // 0x1406867a2: mov rdx, r10
    rdx = v3499;

    // 0x1406867a5: mov r8, r10
    r8 = v3499;

    // 0x1406867ac: xor rdx, rax
    rdx = v3575;

    // 0x1406867b3: mov rcx, rdx
    rcx = v3599;

    // 0x1406867ba: mov rdi, rdx
    rdi = v3599;

    // 0x1406867ce: mov r10, r9
    r10 = v3555;

    // 0x14068681a: or rcx, rsi
    rcx = v3568;

    // 0x14068682b: xor r8, rsi
    r8 = v3754;

    // 0x140686832: mov rcx, r8
    rcx = v3763;

    // 0x140686839: mov r9, r8
    r9 = v3763;

    // 0x140686878: mov rdi, rsi
    rdi = v3860;

    // 0x140686896: mov rax, rcx
    rax = v3824;

    // 0x140686899: mov r11, rcx
    r11 = v3824;

    // 0x1406868a0: imul rax, rdx
    rax = v3719;

    // 0x1406868a4: mov rcx, rdi
    rcx = v3868;

    // 0x1406868cb: mov r15, rcx
    r15 = v3962;

    // 0x1406868ce: mov r13, rcx
    r13 = v3962;

    // 0x1406868de: lea rdx, [rsi + rcx]
    rdx = v3976;

    // 0x1406868e2: mov rdi, rsi
    rdi = v3951;

    // 0x140686904: mov r8, rdi
    r8 = v3980;

    // 0x140686907: xor r8, rsi
    r8 = v4008;

    // 0x14068690e: mov rcx, r8
    rcx = v4019;

    // 0x140686915: mov rdx, r8
    rdx = v4019;

    // 0x14068692c: mov r10, rdi
    r10 = v3980;

    // 0x14068692f: xor r10, r9
    r10 = v4055;

    // 0x140686936: mov rcx, r10
    rcx = v4066;

    // 0x14068693d: mov r8, r10
    r8 = v4066;

    // 0x14068695f: mov r9, rdi
    r9 = v3980;

    // 0x140686969: xor r9, rsi
    r9 = v4117;

    // 0x140686970: mov rcx, r9
    rcx = v4139;

    // 0x140686977: mov r10, r9
    r10 = v4139;

    // 0x1406869a8: mov r10, rsi
    r10 = v4204;

    // 0x1406869bc: mov r8, rdi
    r8 = v3980;

    // 0x1406869bf: xor r8, rsi
    r8 = v4224;

    // 0x1406869c6: mov rcx, r8
    rcx = v4235;

    // 0x1406869cd: mov r9, r8
    r9 = v4235;

    // 0x140686a12: mov r9, qword ptr [rbp - 0x28]
    r9 = v3833;

    // 0x140686a32: or rax, r11
    rax = v3912;

    // 0x140686a39: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3690;

    // 0x140686a48: mov rcx, rax
    rcx = v4393;

    // 0x140686a4b: imul rcx, rdx
    rcx = v4413;

    // 0x140686a9d: mov rcx, rax
    rcx = v4566;

    // 0x140686aa6: mov r8, rcx
    r8 = v4573;

    // 0x140686aa9: mov r10, rsi
    r10 = v4503;

    // 0x140686ac5: mov rdx, r8
    rdx = v4592;

    // 0x140686b2f: add r10, rsi
    r10 = v4768;

    // 0x140686b51: mov r11, r10
    r11 = v4785;

    // 0x140686c3f: mov rbx, qword ptr [rbp - 8]
    rbx = v3499;

    // 0x140686c43: mov rax, rbx
    rax = v5256;

    // 0x140686c53: mov r13, qword ptr [rbp - 0x138]
    r13 = v3980;

    // 0x140686c6f: or rbx, rcx
    rbx = v5273;

    // 0x140686c7c: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3030;

    // 0x140686c83: mov rdx, rdi
    rdx = v5319;

    // 0x140686c86: xor rdx, rax
    rdx = v5317;

    // 0x140686c8d: mov rcx, rdx
    rcx = v5330;

    // 0x140686c94: mov rsi, rdx
    rsi = v5330;

    // 0x140686c9b: shr rsi, cl
    rsi = v5345;

    // 0x140686ca1: mov r14, rsi
    r14 = v5359;

    // 0x140686cae: mov rsi, rdi
    rsi = v5319;

    // 0x140686cb1: mov r12, rdi
    r12 = v5319;

    // 0x140686cb4: xor rsi, rdx
    rsi = v5368;

    // 0x140686cbb: mov rcx, rsi
    rcx = v5381;

    // 0x140686cc2: mov rdi, rsi
    rdi = v5381;

    // 0x140686cde: sub rdx, rbx
    rdx = v5425;

    // 0x140686d05: mov rsi, r12
    rsi = v5372;

    // 0x140686d08: xor rsi, r8
    rsi = v5465;

    // 0x140686d0f: mov rcx, rsi
    rcx = v5476;

    // 0x140686d16: mov rdi, rsi
    rdi = v5476;

    // 0x140686d4c: mov rdi, r12
    rdi = v5372;

    // 0x140686d4f: xor rdi, r8
    rdi = v5546;

    // 0x140686d56: mov rcx, rdi
    rcx = v5557;

    // 0x140686d5d: mov r12, rdi
    r12 = v5557;

    // 0x140686d64: shr r12, cl
    r12 = v5572;

    // 0x140686d8c: mov rax, qword ptr [rbp - 0x38]
    rax = v4484;

    // 0x140686da8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3824;

    // 0x140686dba: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4380;

    // 0x140686dbe: or rsi, rcx
    rsi = v5661;

    // 0x140686dc1: mov r9, rsi
    r9 = v5692;

    // 0x140686dc4: imul r9, rdx
    r9 = v5427;

    // 0x140686dcf: sub rax, rbx
    rax = v5705;

    // 0x140686dd5: add r9, rbx
    r9 = v5701;

    // 0x140686dd8: mov r12, qword ptr [rbp - 0x20]
    r12 = v2865;

    // 0x140686e23: mov rdx, r8
    rdx = v5795;

    // 0x140686e4b: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4413;

    // 0x140686e52: imul rcx, rsi
    rcx = v5917;

    // 0x140686e56: mov rax, qword ptr [rbp - 0xc8]
    rax = v4348;

    // 0x140686e78: add rcx, rax
    rcx = v5943;

    // 0x140686e8c: add r15, rbx
    r15 = v5967;

    // 0x140686e8f: mov r8, qword ptr [rbp - 0x48]
    r8 = v4393;

    // 0x140686e93: mov rax, qword ptr [rbp - 0xa8]
    rax = v5427;

    // 0x140686e9a: imul rax, r8
    rax = v5985;

    // 0x140686eac: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4451;

    // 0x140686eb3: sub r9, r15
    r9 = v6011;

    // 0x140686eb6: add r15, qword ptr [rbp - 0x38]
    r15 = v4484;

    // 0x140686efc: mov r15, qword ptr [rbp - 0xe8]
    r15 = v3719;

    // 0x140686f03: imul r15, r8
    r15 = v6162;

    // 0x140686f07: mov rax, qword ptr [rbp - 0x10]
    rax = v3860;

    // 0x140686f21: mov r12, r15
    r12 = v6178;

    // 0x140686f40: mov r11, rdx
    r11 = v6255;

    // 0x140686f4a: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3351;

    // 0x140686f51: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3690;

    // 0x140686f58: imul rbx, rsi
    rbx = v6279;

    // 0x140686f66: mov r15, qword ptr [rbp - 0x68]
    r15 = v2846;

    // 0x140686f6d: mov rsi, rcx
    rsi = v6277;

    // 0x140686f70: mov r14, rcx
    r14 = v6277;

    // 0x140686f80: mov r9, qword ptr [rbp - 8]
    r9 = v3499;

    // 0x140686f84: mov r8, r9
    r8 = v6316;

    // 0x140686f87: xor r8, rdi
    r8 = v6314;

    // 0x140686f8e: mov rcx, r8
    rcx = v6327;

    // 0x140686f95: mov r13, r8
    r13 = v6327;

    // 0x140686fbd: mov rdi, r9
    rdi = v6316;

    // 0x140686fc0: xor rdi, rsi
    rdi = v6377;

    // 0x140686fc7: mov rcx, rdi
    rcx = v6388;

    // 0x140686fce: mov r8, rdi
    r8 = v6388;

    // 0x140686ff9: mov r8, r9
    r8 = v6316;

    // 0x140686ffc: xor r8, rsi
    r8 = v6444;

    // 0x140687003: mov rcx, r8
    rcx = v6455;

    // 0x14068700a: mov r10, r8
    r10 = v6455;

    // 0x14068702d: or rcx, rdi
    rcx = v6437;

    // 0x14068703e: mov r8, r9
    r8 = v6316;

    // 0x140687041: xor r8, rdi
    r8 = v6527;

    // 0x140687048: mov rcx, r8
    rcx = v6538;

    // 0x14068704f: mov r10, r8
    r10 = v6538;

    // 0x140687056: shr r10, cl
    r10 = v6553;

    // 0x140687059: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6186;

    // 0x140687086: imul rdx, rcx
    rdx = v6358;

    // 0x14068708a: mov r9, rcx
    r9 = v6608;

    // 0x1406870a8: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2865;

    // 0x1406870be: mov rsi, r15
    rsi = v6293;

    // 0x1406870d9: imul rdx, qword ptr [rbp - 0x70]
    rdx = v6703;

    // 0x1406870e1: mov r8, qword ptr [rbp - 0x18]
    r8 = v2833;

    // 0x1406870ef: mov r15, rdi
    r15 = v6674;

    // 0x1406870f2: add rax, rcx
    rax = v6735;

    // 0x140687102: mov rdi, rsi
    rdi = v6684;

    // 0x14068712f: imul rdx, r9
    rdx = v6778;

    // 0x140687136: mov rbx, rcx
    rbx = v6818;

    // 0x14068716b: mov rdi, r11
    rdi = v6680;

    // 0x140687175: mov rcx, rdi
    rcx = v6877;

    // 0x14068717c: mov rdx, rdi
    rdx = v6877;

    // 0x140687193: mov r8, r11
    r8 = v6680;

    // 0x14068719d: mov rcx, r8
    rcx = v6924;

    // 0x1406871a4: mov r10, r8
    r10 = v6924;

    // 0x1406871ed: mov rdi, r11
    rdi = v6680;

    // 0x1406871f7: mov rcx, rdi
    rcx = v7028;

    // 0x1406871fe: mov r8, rdi
    r8 = v7028;

    // 0x140687234: mov rdi, r11
    rdi = v6680;

    // 0x14068723e: mov rcx, rdi
    rcx = v7102;

    // 0x140687245: mov r8, rdi
    r8 = v7102;

    // 0x140687288: mov rdi, rax
    rdi = v7161;

    // 0x14068728b: mov r11, rax
    r11 = v7161;

    // 0x140687295: mov rcx, rdi
    rcx = v7182;

    // 0x14068729c: mov rdx, rdi
    rdx = v7182;

    // 0x1406872b0: mov r10, rax
    r10 = v7161;

    // 0x1406872ba: mov rcx, r10
    rcx = v7222;

    // 0x1406872c1: mov rax, r10
    rax = v7222;

    // 0x1406872c8: shr rax, cl
    rax = v7237;

    // 0x14068730a: mov rsi, r11
    rsi = v7173;

    // 0x140687314: mov rcx, rsi
    rcx = v7328;

    // 0x14068731b: mov rdi, rsi
    rdi = v7328;

    // 0x140687358: mov rsi, r11
    rsi = v7173;

    // 0x140687362: mov rcx, rsi
    rcx = v7412;

    // 0x140687369: mov rdi, rsi
    rdi = v7412;

    // 0x1406873dd: mov rdi, rcx
    rdi = v7608;

    // 0x1406873e0: mov r10, rcx
    r10 = v7608;

    // 0x1406873ea: mov rcx, rdi
    rcx = v7623;

    // 0x1406873f1: mov rsi, rdi
    rsi = v7623;

    // 0x140687408: mov r8, r10
    r8 = v7614;

    // 0x140687412: mov rcx, r8
    rcx = v7670;

    // 0x140687419: mov r12, r8
    r12 = v7670;

    // 0x140687438: mov rdi, r10
    rdi = v7614;

    // 0x140687442: mov rcx, rdi
    rcx = v7725;

    // 0x140687449: mov r8, rdi
    r8 = v7725;

    // 0x140687464: mov r9, r12
    r9 = v7765;

    // 0x1406874a7: mov rax, r10
    rax = v7614;

    // 0x1406874b8: mov rcx, r10
    rcx = v7882;

    // 0x1406874bf: mov r11, r10
    r11 = v7882;

    // 0x1406874d0: mov r14, qword ptr [rbp - 0x40]
    r14 = v4380;

    // 0x140687506: mov rcx, rax
    rcx = v7971;

    // 0x14068750d: mov r11, rax
    r11 = v7971;

    // 0x140687545: mov r10, qword ptr [rbp - 8]
    r10 = v3499;

    // 0x140687549: xor r10, r8
    r10 = v8050;

    // 0x140687550: mov rcx, r10
    rcx = v8061;

    // 0x140687557: mov r11, r10
    r11 = v8061;

    // 0x140687590: mov rax, r9
    rax = v7791;

    // 0x140687593: sub rax, r15
    rax = v8168;

    // 0x1406875a8: mov rcx, r11
    rcx = v8101;

    // 0x1406875b9: sub rcx, rdi
    rcx = v8188;

    // 0x1406875d3: mov r12, qword ptr [rbp - 0x58]
    r12 = v6680;

    // 0x1406875d7: mov r11, r12
    r11 = v8229;

    // 0x1406875e1: mov rcx, r11
    rcx = v8240;

    // 0x1406875e8: mov r8, r11
    r8 = v8240;

    // 0x1406875fc: mov r14, r12
    r14 = v8229;

    // 0x1406875ff: mov r9, r12
    r9 = v8229;

    // 0x140687609: mov rcx, r14
    rcx = v8282;

    // 0x140687610: mov r12, r14
    r12 = v8282;

    // 0x140687642: mov rbx, r9
    rbx = v8273;

    // 0x14068764c: mov rcx, rbx
    rcx = v8360;

    // 0x140687653: mov r14, rbx
    r14 = v8360;

    // 0x140687674: imul rdx, qword ptr [rbp - 0x80]
    rdx = v8219;

    // 0x14068768b: mov r11, r9
    r11 = v8273;

    // 0x140687695: mov rcx, r11
    rcx = v8447;

    // 0x14068769c: mov r14, r11
    r14 = v8447;

    // 0x1406876c7: mov r12, rcx
    r12 = v8508;

    // 0x1406876d8: mov r11, r9
    r11 = v8273;

    // 0x1406876e2: mov rcx, r11
    rcx = v8539;

    // 0x1406876e9: mov r14, r11
    r14 = v8539;

    // 0x1406876fd: sub r14, rdi
    r14 = v8579;

    // 0x140687700: mov r9, qword ptr [rbp - 0x50]
    r9 = v7765;

    // 0x140687721: mov r10, qword ptr [rbp - 0x110]
    r10 = v3030;

    // 0x140687728: xor r10, r8
    r10 = v8622;

    // 0x14068772f: mov rcx, r10
    rcx = v8633;

    // 0x140687736: mov r11, r10
    r11 = v8633;

    // 0x14068775c: mov rcx, r11
    rcx = v8684;

    // 0x14068775f: sub rcx, rdi
    rcx = v8703;

    // 0x140687765: sub rcx, rbx
    rcx = v8713;

    // 0x140687775: mov r14, qword ptr [rbp - 0x100]
    r14 = v5652;

    // 0x140687780: add rsi, rdx
    rsi = v8416;

    // 0x140687786: sub rax, rbx
    rax = v8753;

    // 0x140687789: sub rax, r8
    rax = v8761;

    // 0x140687796: mov r11, qword ptr [rbp - 8]
    r11 = v3499;

    // 0x14068779a: xor r11, r10
    r11 = v8777;

    // 0x1406877a1: mov rcx, r11
    rcx = v8788;

    // 0x1406877a8: mov r12, r11
    r12 = v8788;

    // 0x1406877d3: mov r9, r12
    r9 = v8845;

    // 0x1406877d6: sub r9, rdi
    r9 = v8864;

    // 0x1406877dc: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2865;

    // 0x1406877e0: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6608;

    // 0x1406877ea: mov r11, qword ptr [rbp - 0x68]
    r11 = v2846;

    // 0x1406877fc: sub r9, rbx
    r9 = v8874;

    // 0x1406877ff: sub r9, r8
    r9 = v8930;

    // 0x140687802: sub r9, rcx
    r9 = v8938;

    // 0x14068781c: add r15, rbx
    r15 = v8972;

    // 0x14068781f: add r15, r8
    r15 = v8980;

    // 0x140687822: add r15, rcx
    r15 = v8988;

    // 0x140687836: add rcx, rdx
    rcx = v9006;

    // 0x140687851: mov rax, qword ptr [rbp - 0x48]
    rax = v4393;

    // 0x14068785c: mov r9, r14
    r9 = v8739;

    // 0x140687866: mov rsi, qword ptr [rbp - 0x130]
    rsi = v2805;

    // 0x14068786d: mov rcx, rsi
    rcx = v9079;

    // 0x140687870: and rcx, rax
    rcx = t19;

    // 0x140687876: or rax, rcx
    rax = t20;

    // 0x140687883: mov rdx, rax
    rdx = v9092;

    // 0x140687886: imul rdx, r10
    rdx = t21;

    // 0x140687893: mov rdi, qword ptr [rbp - 0x148]
    rdi = v7942;

    // 0x14068789a: or rdi, qword ptr [rbp - 0x150]
    rdi = v7840;

    // 0x1406878a4: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8035;

    // 0x1406878bb: or r12, rcx
    r12 = t22;

    // 0x1406878be: mov rcx, rdi
    rcx = v9138;

    // 0x1406878c1: imul rcx, rax
    rcx = v9092;

    // 0x1406878cf: imul rdx, rax
    rdx = t23;

    // 0x1406878dd: imul r8, rcx
    r8 = t24;

    // 0x1406878eb: imul r13, rcx
    r13 = t25;

    // 0x1406878ef: add r13, rdx
    r13 = t26;

    // 0x1406878fc: imul r14, r12
    r14 = t27;

    // 0x140687900: imul r12, r10
    r12 = t28;

    // 0x140687904: add r12, r13
    r12 = t29;

    // 0x14068790c: add r14, r13
    r14 = t30;

    // 0x14068790f: sub r14, r12
    r14 = v9236;

    // 0x140687917: imul r10, rsi
    r10 = t31;

    // 0x14068791b: add r10, r13
    r10 = t32;

    // 0x14068791e: sub r10, r12
    r10 = v9260;

    // 0x140687921: sub r10, r14
    r10 = v9268;

    // 0x140687924: mov rcx, r10
    rcx = v9276;

    // 0x140687927: imul rcx, qword ptr [rbp - 0x80]
    rcx = v9284;

    // 0x140687933: lea r15, [rsi + r13]
    r15 = t33;

    // 0x140687937: sub r15, r12
    r15 = v9301;

    // 0x14068793a: sub r15, r14
    r15 = v9303;

    // 0x14068793d: sub r15, rcx
    r15 = t34;

    // 0x140687945: lea rax, [rcx + r15]
    rax = v9286;

    // 0x140687950: sub r10, rax
    r10 = t35;

    // 0x140687953: imul r10, r9
    r10 = v9344;

    // 0x140687957: mov rsi, qword ptr [rbp - 8]
    rsi = v3499;

    // 0x140687964: mov rcx, rsi
    rcx = v9356;

    // 0x140687997: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6847;

    // 0x14068799e: mov rsi, qword ptr [rbp - 0x160]
    rsi = v6968;

    // 0x1406879c3: mov rdx, qword ptr [rbp - 8]
    rdx = v3499;

    // 0x1406879cd: or rdx, rax
    rdx = v9506;

    // 0x140687a1c: add rdx, rcx
    rdx = v9658;

    // 0x140687a29: imul rcx, qword ptr [rbp - 0x130]
    rcx = t36;

    // 0x140687a31: add rdx, r13
    rdx = v9206;

    // 0x140687a34: add rcx, r13
    rcx = t37;

    // 0x140687a37: sub rdx, r12
    rdx = v9679;

    // 0x140687a3a: sub rdx, r14
    rdx = v9695;

    // 0x140687a3d: mov rax, qword ptr [rbp - 0x90]
    rax = v9286;

    // 0x140687a44: sub rdx, rax
    rdx = t38;

    // 0x140687a47: sub rcx, r12
    rcx = v9687;

    // 0x140687a4a: sub rcx, r14
    rcx = v9721;

    // 0x140687a4d: sub rcx, rax
    rcx = t39;

    // 0x140687a50: sub rdx, r15
    rdx = v9713;

    // 0x140687a53: sub rcx, r15
    rcx = v9737;

    // 0x140687a56: add r8, qword ptr [rbp - 0xa0]
    r8 = t40;

    // 0x140687a5d: add r8, r12
    r8 = v9761;

    // 0x140687a60: add r8, r14
    r8 = v9769;

    // 0x140687a63: add r8, qword ptr [rbp - 0x98]
    r8 = t41;

    // 0x140687a6a: sub rdx, r10
    rdx = t42;

    // 0x140687a6d: sub rcx, r10
    rcx = t43;

    // 0x140687a70: add r8, r10
    r8 = t44;

    // 0x140687a73: mov r9, qword ptr [rbp - 0x20]
    r9 = v8913;

    // 0x140687a7b: sub rcx, rdx
    rcx = v9801;

    // 0x140687a7e: add r8, rdx
    r8 = v9809;

    // 0x140687a81: mov r10, qword ptr [rbp - 0x10]
    r10 = v8886;

    // 0x140687a89: add r8, rcx
    r8 = v9831;

    // 0x140687a96: mov rcx, qword ptr [rbp - 0x168]
    rcx = v7173;

    // 0x140687ab1: mov rsi, qword ptr [rbp - 0x170]
    rsi = v7377;

    // 0x140687abf: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x140687ac3: mov rsi, qword ptr [rbp - 0x60]
    rsi = v9018;

    // 0x140687ad0: mov r8, r12
    r8 = v9883;

    // 0x140687af3: mov r13, qword ptr [rbp - 0x118]
    r13 = v4282;

    // 0x140687b04: mov r12, r13
    r12 = v9964;

    // 0x140687b07: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2846;

    // 0x140687b11: mov rdi, qword ptr [rbp - 8]
    rdi = v3499;

    // 0x140687b15: lea rsi, [rdx + rdi]
    rsi = v9863;

    // 0x140687b1c: add rdi, rdx
    rdi = v9863;

    // 0x140687b23: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5661;

    // 0x140687b27: or rcx, qword ptr [rbp - 0x28]
    rcx = v10016;

    // 0x140687b2b: or rcx, r12
    rcx = v10018;

    // 0x140687b32: imul rcx, rsi
    rcx = v9992;

    // 0x140687b3f: mov rdx, r9
    rdx = v9817;

    // 0x140687b46: add rax, rdi
    rax = v10073;

    // 0x140687b49: sub rsi, rdi
    rsi = v10063;

    // 0x140687b50: add rsi, rax
    rsi = v10077;

    // 0x140687b53: mov r9, r8
    r9 = v9909;

    // 0x140687b5a: mov rsi, r10
    rsi = v9839;

    // 0x140687b5d: or rsi, rdx
    rsi = v10071;

    // 0x140687b6e: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v2820;

    // 0x140687b75: imul rax, rcx
    rax = t45;

    // 0x140687b7d: add rax, rcx
    rax = v10140;

    // 0x140687b80: mov r13, qword ptr [rbp - 0x178]
    r13 = v5795;

    // 0x140687b98: mov cl, byte ptr [rbp - 0xc0]
    rcx = t46;

    // 0x140687b9e: or cl, byte ptr [rbp - 0xc8]
    rcx = t46;

    // 0x140687ba4: or cl, byte ptr [rbp - 0xd0]
    rcx = t46;

    // 0x140687baa: mov edx, ecx
    rdx = t47;

    // 0x140687bb6: mov rdx, rbx
    rdx = v10198;

    // 0x140687bc0: mov rdi, r10
    rdi = v10209;

    // 0x140687bd0: mov rsi, r8
    rsi = v10169;

    // 0x140687bfd: or rdi, rdx
    rdi = v10282;

    // 0x140687c0a: mov rax, rdi
    rax = v10289;

    // 0x140687c14: mov rcx, rax
    rcx = v10307;

    // 0x140687c1b: mov r10, rax
    r10 = v10307;

    // 0x140687c22: shr r10, cl
    r10 = v10322;

    // 0x140687c39: mov rcx, rdi
    rcx = v10352;

    // 0x140687c40: mov rax, rdi
    rax = v10352;

    // 0x140687c8e: add rax, rdi
    rax = v10405;

    // 0x140687c91: imul rax, qword ptr [rbp - 0x18]
    rax = v10434;

    // 0x140687cb7: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v3013;

    // 0x140687cc5: and rcx, r11
    rcx = t48;

    // 0x140687ccc: or r14, rcx
    r14 = t49;

    // 0x140687ccf: mov r8, rbx
    r8 = v10198;

    // 0x140687cd9: mov rcx, r8
    rcx = v10526;

    // 0x140687ce0: mov r10, r8
    r10 = v10526;

    // 0x140687ce7: shr r10, cl
    r10 = v10541;

    // 0x140687cf7: mov rcx, rbx
    rcx = v10577;

    // 0x140687cfe: mov r8, rbx
    r8 = v10577;

    // 0x140687d3b: imul r14, rdx
    r14 = t50;

    // 0x140687d3f: add r14, rdi
    r14 = v10645;

    // 0x140687d47: add r8, rdi
    r8 = v10639;

    // 0x140687d4a: sub r8, r14
    r8 = v10661;

    // 0x140687d5a: mov rax, r11
    rax = v10497;

    // 0x140687d5d: imul rax, rdx
    rax = t51;

    // 0x140687d61: mov rbx, r13
    rbx = v10158;

    // 0x140687d64: lea rcx, [rdi + r13]
    rcx = v10158;

    // 0x140687d6c: add rsi, r14
    rsi = v10657;

    // 0x140687d74: add rsi, r8
    rsi = v10709;

    // 0x140687d77: add rax, rdi
    rax = v10689;

    // 0x140687d7a: sub rax, r14
    rax = v10721;

    // 0x140687d7d: sub rax, r8
    rax = v10729;

    // 0x140687d80: mov rdx, rax
    rdx = v10737;

    // 0x140687d83: mov r15, qword ptr [rbp - 0x80]
    r15 = v3824;

    // 0x140687d87: imul rdx, r15
    rdx = v10745;

    // 0x140687d8b: sub rcx, r14
    rcx = v10695;

    // 0x140687d8e: sub rcx, r8
    rcx = v10753;

    // 0x140687d91: sub rcx, rdx
    rcx = t52;

    // 0x140687d94: mov r9, qword ptr [rbp - 0x28]
    r9 = v8508;

    // 0x140687d9c: lea r10, [rdx + rcx]
    r10 = v10749;

    // 0x140687da0: add rsi, r10
    rsi = v10783;

    // 0x140687da3: sub rax, r10
    rax = t53;

    // 0x140687da6: mov r10, rbx
    r10 = v10697;

    // 0x140687da9: add r10, rdi
    r10 = v10801;

    // 0x140687dac: add rdi, r11
    rdi = v10497;

    // 0x140687daf: sub r10, r14
    r10 = v10803;

    // 0x140687db2: sub rdi, r14
    rdi = v10811;

    // 0x140687db5: sub r10, r8
    r10 = v10819;

    // 0x140687db8: sub rdi, r8
    rdi = v10827;

    // 0x140687dbb: sub r10, rdx
    r10 = t54;

    // 0x140687dbe: sub rdi, rdx
    rdi = t55;

    // 0x140687dc1: sub r10, rcx
    r10 = v10851;

    // 0x140687dc4: sub rdi, rcx
    rdi = v10859;

    // 0x140687dc7: mov r8, qword ptr [rbp - 0x100]
    r8 = v5652;

    // 0x140687dce: imul r10, r8
    r10 = v10867;

    // 0x140687dd2: add rsi, r10
    rsi = t56;

    // 0x140687dd5: sub rax, r10
    rax = t57;

    // 0x140687dd8: sub rdi, r10
    rdi = t58;

    // 0x140687ddb: mov r13, qword ptr [rbp - 0x48]
    r13 = v9057;

    // 0x140687ddf: imul rax, r13
    rax = v10897;

    // 0x140687de3: add rsi, rax
    rsi = t59;

    // 0x140687de6: sub rdi, rax
    rdi = t60;

    // 0x140687de9: mov r11, qword ptr [rbp - 8]
    r11 = v10120;

    // 0x140687df1: add rdi, rsi
    rdi = v10919;

    // 0x140687df4: mov r10, qword ptr [rbp - 0x78]
    r10 = v2673;

    // 0x140687e0d: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3030;

    // 0x140687e14: sub rax, rsi
    rax = v10964;

    // 0x140687e29: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v3108;

    // 0x140687e30: sub rdx, rsi
    rdx = v10995;

    // 0x140687e33: sub rdx, rcx
    rdx = v10997;

    // 0x140687e3b: add rdx, rcx
    rdx = v10991;

    // 0x140687e3e: add rdx, rsi
    rdx = v10971;

    // 0x140687e56: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v3043;

    // 0x140687e5d: imul rcx, rsi
    rcx = t61;

    // 0x140687e61: mov rdi, qword ptr [rbp - 0x70]
    rdi = v10025;

    // 0x140687e65: imul rdi, rsi
    rdi = v11048;

    // 0x140687e73: imul rdx, rdi
    rdx = t62;

    // 0x140687e77: add rdx, rcx
    rdx = t63;

    // 0x140687e84: imul rcx, rsi
    rcx = t64;

    // 0x140687e88: imul rdi, rax
    rdi = t65;

    // 0x140687e8c: add rdi, rcx
    rdi = t66;

    // 0x140687e93: add rdi, rdx
    rdi = v11066;

    // 0x140687ea7: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v3056;

    // 0x140687eb2: mov rax, r12
    rax = v10009;

    // 0x140687eb5: or rax, r15
    rax = v10747;

    // 0x140687ebf: mov r12, r15
    r12 = v10747;

    // 0x140687ee2: add rax, rcx
    rax = v11119;

    // 0x140687ef7: add rcx, rdx
    rcx = v11151;

    // 0x140687efa: add rdi, rdx
    rdi = v11151;

    // 0x140687efd: mov rdx, rcx
    rdx = v11179;

    // 0x140687f00: mov r15, r9
    r15 = v10777;

    // 0x140687f07: add rax, rdx
    rax = v11199;

    // 0x140687f0a: sub rdi, rdx
    rdi = v11187;

    // 0x140687f0d: sub rcx, rdx
    rcx = v11179;

    // 0x140687f10: mov rdx, rdi
    rdx = v11211;

    // 0x140687f17: add rax, rdx
    rax = v11229;

    // 0x140687f1a: sub rcx, rdx
    rcx = v11219;

    // 0x140687f21: add rcx, rax
    rcx = v11233;

    // 0x140687f35: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v3069;

    // 0x140687f3c: imul rax, rcx
    rax = t67;

    // 0x140687f44: add rax, rcx
    rax = v11274;

    // 0x140687f47: mov rdx, qword ptr [rbp - 0x190]
    rdx = v4592;

    // 0x140687f4e: mov rsi, qword ptr [rbp - 0x198]
    rsi = v4503;

    // 0x140687f55: add rdx, rsi
    rdx = v11294;

    // 0x140687f58: mov rcx, qword ptr [rbp - 0x188]
    rcx = v4577;

    // 0x140687f5f: add rcx, rcx
    rcx = v11304;

    // 0x140687f62: mov r11, rdx
    r11 = v11296;

    // 0x140687f65: sub r11, rcx
    r11 = v11314;

    // 0x140687f8e: or r11, rcx
    r11 = v11377;

    // 0x140687f91: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9138;

    // 0x140687fbf: mov rcx, r11
    rcx = v11384;

    // 0x140687fdb: mov r14, qword ptr [rbp - 0x1d0]
    r14 = v3082;

    // 0x140687fe6: add rdi, rcx
    rdi = v11413;

    // 0x140687fe9: add rdi, r8
    rdi = v11405;

    // 0x140687fec: mov rdx, rdi
    rdx = v11448;

    // 0x140687fef: mov r9, qword ptr [rbp - 0x40]
    r9 = v4380;

    // 0x140688005: sub r8, rdx
    r8 = v11405;

    // 0x140688008: add r10, rcx
    r10 = v11413;

    // 0x14068800b: add r10, r8
    r10 = v11470;

    // 0x14068800e: mov r13, qword ptr [rbp - 0x30]
    r13 = v8150;

    // 0x140688016: sub rdi, rdx
    rdi = v11448;

    // 0x140688019: sub rdi, r10
    rdi = v11500;

    // 0x14068801c: add rcx, r14
    rcx = v11434;

    // 0x14068801f: mov rbx, rdi
    rbx = v11508;

    // 0x140688026: add rcx, r8
    rcx = v11470;

    // 0x140688029: sub r8, rbx
    r8 = v11470;

    // 0x14068802c: sub r8, r10
    r8 = v11538;

    // 0x14068802f: add rsi, r8
    rsi = v11546;

    // 0x140688036: sub rdi, rbx
    rdi = v11508;

    // 0x140688039: sub rdi, rsi
    rdi = v11566;

    // 0x14068803c: sub r8, rsi
    r8 = v11546;

    // 0x14068803f: mov r15, qword ptr [rbp - 0x100]
    r15 = v5652;

    // 0x14068804a: sub rdi, r8
    rdi = v11574;

    // 0x14068804d: mov r14, qword ptr [rbp - 0x48]
    r14 = v9057;

    // 0x140688055: sub rcx, rbx
    rcx = v11530;

    // 0x140688058: sub rcx, r10
    rcx = v11610;

    // 0x14068805b: sub rcx, rsi
    rcx = v11618;

    // 0x14068805e: sub rcx, r8
    rcx = v11626;

    // 0x140688061: sub rcx, rdi
    rcx = v11634;

    // 0x140688069: add rdx, r11
    rdx = v11430;

    // 0x14068806c: add rdx, rax
    rdx = v11399;

    // 0x14068806f: add rdx, r10
    rdx = v11496;

    // 0x140688072: add rdx, rbx
    rdx = v11526;

    // 0x140688075: add rdx, rsi
    rdx = v11562;

    // 0x140688078: add rdx, r8
    rdx = v11592;

    // 0x14068807b: add rdx, rdi
    rdx = v11606;

    // 0x14068807e: add rdx, rcx
    rdx = v11650;

    // 0x140688081: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x14068808c: mov rax, qword ptr [rbp - 0xf8]
    rax = v6255;

    // 0x140688093: mov rsi, qword ptr [rbp - 0x18]
    rsi = v9138;

    // 0x140688097: imul rsi, rax
    rsi = v11731;

    // 0x1406880d9: mov rbx, qword ptr [rbp - 0x138]
    rbx = v3980;

    // 0x1406880e0: mov rsi, rbx
    rsi = v11779;

    // 0x1406880e7: add rsi, rax
    rsi = v11771;

    // 0x1406880ea: mov rdx, rsi
    rdx = v11787;

    // 0x1406880ff: add r8, rax
    r8 = v11771;

    // 0x140688102: sub r8, rdx
    r8 = v11807;

    // 0x140688109: sub rsi, rdx
    rsi = v11787;

    // 0x14068810c: sub rsi, r8
    rsi = v11827;

    // 0x14068810f: mov r11, qword ptr [rbp - 0x1d8]
    r11 = v3095;

    // 0x140688116: imul rcx, r11
    rcx = t68;

    // 0x14068811a: add rcx, rax
    rcx = t69;

    // 0x14068811d: sub rcx, rdx
    rcx = v11849;

    // 0x140688120: sub rcx, r8
    rcx = v11857;

    // 0x140688123: mov r10, rcx
    r10 = v11865;

    // 0x140688126: mov r13, r12
    r13 = v11143;

    // 0x140688129: imul r10, r12
    r10 = v11873;

    // 0x14068812d: add rbx, rax
    rbx = v11771;

    // 0x140688130: sub rbx, rdx
    rbx = v11881;

    // 0x140688133: sub rbx, r8
    rbx = v11889;

    // 0x140688136: sub rbx, r10
    rbx = t70;

    // 0x14068813e: sub rsi, r10
    rsi = t71;

    // 0x140688141: sub rsi, rbx
    rsi = v11917;

    // 0x140688144: imul rsi, r15
    rsi = v11925;

    // 0x140688148: lea r9, [r10 + rbx]
    r9 = v11877;

    // 0x14068814c: sub rcx, r9
    rcx = t72;

    // 0x14068814f: sub rcx, rsi
    rcx = t73;

    // 0x140688152: imul rcx, r14
    rcx = v11947;

    // 0x140688156: mov r14, qword ptr [rbp - 0x58]
    r14 = v6680;

    // 0x14068815d: add rax, r11
    rax = t74;

    // 0x140688160: sub r14, rdx
    r14 = v11961;

    // 0x140688163: sub r14, r8
    r14 = v11977;

    // 0x140688166: sub r14, r10
    r14 = t75;

    // 0x140688169: sub rax, rdx
    rax = v11969;

    // 0x14068816c: sub rax, r8
    rax = v12001;

    // 0x14068816f: sub rax, r10
    rax = t76;

    // 0x140688172: sub r14, rbx
    r14 = v11993;

    // 0x140688175: mov r10, r14
    r10 = v12025;

    // 0x140688178: sub rax, rbx
    rax = v12017;

    // 0x14068817b: add rdx, rdi
    rdx = v11757;

    // 0x14068817e: add rdx, r8
    rdx = v12043;

    // 0x140688181: add rdx, r9
    rdx = t77;

    // 0x140688184: sub r10, rsi
    r10 = t78;

    // 0x140688187: sub rax, rsi
    rax = t79;

    // 0x14068818a: add rdx, rsi
    rdx = t80;

    // 0x14068818d: mov rsi, r10
    rsi = v12067;

    // 0x140688190: sub rsi, rcx
    rsi = t81;

    // 0x140688193: sub rax, rcx
    rax = t82;

    // 0x140688196: add rdx, rcx
    rdx = t83;

    // 0x140688199: mov r10, qword ptr [rbp - 0x20]
    r10 = v8913;

    // 0x1406881a1: sub rax, rsi
    rax = v12101;

    // 0x1406881a4: add rdx, rsi
    rdx = v12109;

    // 0x1406881a7: mov r9, qword ptr [rbp - 0x10]
    r9 = v8886;

    // 0x1406881af: add rdx, rax
    rdx = v12131;

    // 0x1406881b2: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x1406881d1: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v7791;

    // 0x1406881d8: sub rsi, rax
    rsi = v12180;

    // 0x1406881ed: add rsi, rax
    rsi = v12176;

    // 0x1406881f0: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v8188;

    // 0x1406881f7: sub rcx, rsi
    rcx = v12212;

    // 0x140688207: imul rax, r13
    rax = v12224;

    // 0x14068820b: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v8684;

    // 0x140688212: sub rcx, rsi
    rcx = v12236;

    // 0x140688218: mov rdx, rcx
    rdx = v12246;

    // 0x14068822c: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8845;

    // 0x140688233: sub rdx, rsi
    rdx = v12270;

    // 0x140688239: sub rdx, rcx
    rdx = v12280;

    // 0x14068823c: mov r8, rdx
    r8 = v12288;

    // 0x140688256: add rsi, rcx
    rsi = v12316;

    // 0x14068826a: add rax, rdx
    rax = v12334;

    // 0x14068827f: mov rax, qword ptr [rbp - 0x118]
    rax = v11125;

    // 0x140688286: imul rdx, rax
    rdx = v12365;

    // 0x1406882a6: imul rax, rsi
    rax = v12387;

    // 0x1406882aa: sub rdx, rcx
    rdx = v12369;

    // 0x1406882b4: sub rdx, rsi
    rdx = v12393;

    // 0x1406882c8: sub rdx, rdi
    rdx = v12413;

    // 0x1406882e3: add rax, rcx
    rax = v12457;

    // 0x1406882e6: add rax, rsi
    rax = v12465;

    // 0x1406882e9: add rax, rdi
    rax = v12473;

    // 0x1406882ec: add rax, r8
    rax = v12481;

    // 0x140688307: pop rbp
    rbp = v2057;

    // 0x14222002f: mov rbp, rsp
    rbp = v12528;

    // 0x142220032: sub rsp, 0x258
    rsp = 0x7fff001febd8;

    // 0x142220039: mov r13, qword ptr [r12 + 0xf0]
    r13 = v11025;

    // 0x142220041: mov rdi, qword ptr [r12 + 0x198]
    rdi = v12346;

    // 0x14222013e: mov rsi, rdi
    rsi = v12552;

    // 0x142220159: mov rax, r13
    rax = v12550;

    // 0x142220167: mov rdx, rcx
    rdx = v12571;

    // 0x142220185: mov rcx, r13
    rcx = v12550;

    // 0x1422201a0: mov r11, rcx
    r11 = v12906;

    // 0x1422201b0: or r8, rax
    r8 = v12897;

    // 0x1422201b5: mov rdi, r13
    rdi = v12550;

    // 0x1422201c1: mov r15, rdi
    r15 = v12989;

    // 0x1422201dd: add r8, rax
    r8 = v13034;

    // 0x142220216: mov rdx, rcx
    rdx = v13117;

    // 0x14222021d: or r8, rdx
    r8 = v13093;

    // 0x14222023f: add r8, rax
    r8 = v13186;

    // 0x142220242: mov rax, qword ptr [r12]
    rax = v9885;

    // 0x14222024d: mov rax, qword ptr [r12 + 8]
    rax = v9845;

    // 0x142220259: mov rax, qword ptr [r12 + 0x30]
    rax = v10097;

    // 0x142220271: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14222027d: mov rax, qword ptr [r12 + 0x88]
    rax = v10150;

    // 0x142220289: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142220298: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1422202a7: mov rax, qword ptr [r12 + 0xe8]
    rax = v10941;

    // 0x1422202b6: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1422202c5: mov rax, qword ptr [r12 + 0x100]
    rax = v11096;

    // 0x1422202d4: mov rax, qword ptr [r12 + 0x108]
    rax = v11253;

    // 0x1422202e3: mov rax, qword ptr [r12 + 0x128]
    rax = v11710;

    // 0x1422202f2: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x142220301: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x142220310: mov rax, qword ptr [r12 + 0x170]
    rax = v12145;

    // 0x142220332: mov rsi, rcx
    rsi = v13425;

    // 0x142220337: mov rcx, rax
    rcx = v13423;

    // 0x142220340: mov r10, rsi
    r10 = v13427;

    // 0x14222034a: mov r14, rcx
    r14 = v13431;

    // 0x14222035e: mov rsi, rdx
    rsi = v13494;

    // 0x14222036e: mov rdi, rdx
    rdi = v13516;

    // 0x142220396: mov r11, qword ptr [rbp - 0x68]
    r11 = v12571;

    // 0x142220429: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12906;

    // 0x14222042f: mov rdx, rcx
    rdx = v13844;

    // 0x142220436: or rsi, rdx
    rsi = v13818;

    // 0x14222045e: add rsi, rax
    rsi = v13910;

    // 0x1422204b2: mov rcx, qword ptr [rbp - 8]
    rcx = v12695;

    // 0x142220544: mov r11, qword ptr [rbp - 0x108]
    r11 = v12550;

    // 0x14222054b: mov rdi, r11
    rdi = v14244;

    // 0x142220591: mov r14, rdi
    r14 = v14371;

    // 0x1422205ba: mov rsi, qword ptr [rbp - 0x60]
    rsi = v14154;

    // 0x142220610: mov r12, qword ptr [rbp - 0x10]
    r12 = v12906;

    // 0x142220620: or rdx, rax
    rdx = v14578;

    // 0x14222062c: mov r9, qword ptr [rbp - 0x20]
    r9 = v13006;

    // 0x142220650: add rdx, rax
    rdx = v14672;

    // 0x142220653: mov rax, qword ptr [rbp - 0x30]
    rax = v12737;

    // 0x14222065c: mov rax, qword ptr [rbp - 0xa0]
    rax = v13410;

    // 0x14222066a: mov r11, rsi
    r11 = v14690;

    // 0x142220674: mov rbx, rax
    rbx = v14694;

    // 0x1422206b6: mov r14, qword ptr [rbp - 0x68]
    r14 = v12571;

    // 0x142220753: mov rbx, qword ptr [rbp - 0x108]
    rbx = v12550;

    // 0x142220773: or rdx, rax
    rdx = v15091;

    // 0x14222077f: mov rax, qword ptr [rbp - 0x78]
    rax = v12779;

    // 0x14222078b: mov rsi, qword ptr [rbp - 0x40]
    rsi = v12818;

    // 0x14222078f: mov r8, qword ptr [rbp - 0x38]
    r8 = v12847;

    // 0x1422207ae: add rdx, rax
    rdx = v15196;

    // 0x1422207b1: mov rsi, rdx
    rsi = v15204;

    // 0x1422207b4: mov r11, qword ptr [rbp - 0xa8]
    r11 = v12552;

    // 0x1422207c8: mov r12, qword ptr [rbp - 0x58]
    r12 = v13267;

    // 0x1422207cc: shr r12, 2
    r12 = t84;

    // 0x1422207d0: imul r12d, eax
    r12 = t85;

    // 0x1422207db: lea edx, [rdi + r12]
    rdx = t85;

    // 0x1422207e3: mov eax, edx
    rax = t85;

    // 0x1422207e5: sub edx, ecx
    rdx = t85;

    // 0x1422207f4: mov r8, rdi
    r8 = v15151;

    // 0x14222080a: and eax, r15d
    rax = t86;

    // 0x14222080d: mov ecx, edx
    rcx = t85;

    // 0x14222080f: and ecx, 0x7fffc360
    rcx = t87;

    // 0x142220815: add ecx, ecx
    rcx = t88;

    // 0x142220817: neg ecx
    rcx = t89;

    // 0x142220819: lea edi, [rdx + rcx]
    rdi = t90;

    // 0x14222081c: add edi, 0xc360
    rdi = t91;

    // 0x142220822: lea ecx, [rdx + 0xc360]
    rcx = t92;

    // 0x142220828: and edx, r15d
    rdx = t93;

    // 0x14222082b: and ecx, r15d
    rcx = t94;

    // 0x142220834: mov r10, rsi
    r10 = v15402;

    // 0x14222083e: mov esi, r12d
    rsi = t85;

    // 0x142220841: shr esi, 0x11
    rsi = t95;

    // 0x142220844: mov r14, rsi
    r14 = v15425;

    // 0x142220857: mov r8d, r12d
    r8 = t85;

    // 0x14222085a: shr r8d, 0x10
    r8 = t96;

    // 0x142220871: mov r9d, r14d
    r9 = t95;

    // 0x142220874: adc r9w, r10w
    r9 = t97;

    // 0x142220878: sub r9d, esi
    r9 = t98;

    // 0x14222087b: mov eax, r9d
    rax = t98;

    // 0x14222087e: and eax, 0x166f
    rax = t99;

    // 0x142220883: and edi, r15d
    rdi = t100;

    // 0x142220891: seta sil
    rsi = t101;

    // 0x142220897: lea eax, [rsi + rax*2]
    rax = t102;

    // 0x14222089a: adc r9w, 0
    r9 = t103;

    // 0x14222089f: sub r9d, eax
    r9 = t104;

    // 0x1422208a2: shl r9d, 0x11
    r9 = t105;

    // 0x1422208b7: mov r8, r11
    r8 = v15214;

    // 0x1422208e0: mov rdx, rcx
    rdx = v15663;

    // 0x14222091d: mov rsi, rdx
    rsi = v15726;

    // 0x142220931: mov r13, qword ptr [rbp - 0x110]
    r13 = v13280;

    // 0x142220945: sub rcx, rax
    rcx = v15763;

    // 0x14222094c: mov r11, rbx
    r11 = v15085;

    // 0x14222095e: mov r15, qword ptr [rbp - 0x10]
    r15 = v12906;

    // 0x14222096f: or rdi, rsi
    rdi = v15789;

    // 0x14222097f: mov r12, qword ptr [rbp - 0x20]
    r12 = v13006;

    // 0x1422209a2: add rdi, rdx
    rdi = v15870;

    // 0x1422209a8: sub rdi, rax
    rdi = v15895;

    // 0x1422209ae: add r9, rax
    r9 = v15911;

    // 0x1422209b1: sub rdi, rcx
    rdi = v15903;

    // 0x1422209b4: add r9, rcx
    r9 = v15919;

    // 0x1422209b7: mov rbx, qword ptr [rbp - 0x68]
    rbx = v12571;

    // 0x1422209bf: mov rsi, r11
    rsi = v15783;

    // 0x1422209d0: mov rax, rsi
    rax = v15951;

    // 0x1422209d6: mov rcx, rax
    rcx = v15962;

    // 0x1422209d9: add r9, rdi
    r9 = v15935;

    // 0x142220a1d: add rax, rcx
    rax = v15967;

    // 0x142220a2c: add rcx, rax
    rcx = v16066;

    // 0x142220a3c: add rdi, rdi
    rdi = v16078;

    // 0x142220a3f: mov r14, rcx
    r14 = v16068;

    // 0x142220a42: sub rcx, rdi
    rcx = v16068;

    // 0x142220a48: mov r13, rax
    r13 = v16050;

    // 0x142220a5c: mov rdi, rax
    rdi = v16050;

    // 0x142220a9a: mov rax, r13
    rax = v16212;

    // 0x142220ac5: sub rax, rcx
    rax = v16271;

    // 0x142220ad5: add rcx, rsi
    rcx = v16230;

    // 0x142220ae9: add rax, rdx
    rax = v16307;

    // 0x142220b05: mov rcx, r15
    rcx = v16364;

    // 0x142220b0c: or rdx, rcx
    rdx = v16340;

    // 0x142220b39: add rdx, rax
    rdx = v16432;

    // 0x142220b40: mov r15, qword ptr [rbp - 0x190]
    r15 = v13427;

    // 0x142220b47: mov rbx, qword ptr [rbp - 0x188]
    rbx = v14036;

    // 0x142220b55: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v13431;

    // 0x142220b5c: mov r8, qword ptr [rbp - 0x98]
    r8 = v15151;

    // 0x142220b6d: mov rdi, rdx
    rdi = v16473;

    // 0x142220b84: mov r9, qword ptr [rbp - 0x180]
    r9 = v14690;

    // 0x142220bc9: mov r8, qword ptr [rbp - 0xa0]
    r8 = v13410;

    // 0x142220be7: mov r12, qword ptr [rbp - 0x58]
    r12 = v15243;

    // 0x142220beb: add edx, r12d
    rdx = t85;

    // 0x142220bee: sub edx, r14d
    rdx = t85;

    // 0x142220bfb: mov rdi, r8
    rdi = v16626;

    // 0x142220c0a: sub edx, r11d
    rdx = t85;

    // 0x142220c13: mov rax, r15
    rax = v16459;

    // 0x142220c22: sub edx, esi
    rdx = t85;

    // 0x142220c2d: mov r15, r12
    r15 = v16677;

    // 0x142220c32: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v14015;

    // 0x142220c39: lea r8d, [rdx + rsi]
    r8 = t85;

    // 0x142220c3d: sub r8d, ecx
    r8 = t85;

    // 0x142220c43: sub edx, ecx
    rdx = t85;

    // 0x142220c45: mov r12d, edx
    r12 = t85;

    // 0x142220c4c: mov r10, r8
    r10 = v16843;

    // 0x142220c4f: mov r14d, r10d
    r14 = t85;

    // 0x142220c52: sub r10d, edx
    r10 = t85;

    // 0x142220c60: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v13431;

    // 0x142220c9d: mov rax, rdi
    rax = v16715;

    // 0x142220ca3: mov rdx, qword ptr [rbp - 0x98]
    rdx = v15151;

    // 0x142220cb0: mov r8, rdx
    r8 = v17045;

    // 0x142220cb3: mov rdx, rax
    rdx = v17036;

    // 0x142220cd5: mov rsi, r15
    rsi = v16829;

    // 0x142220cd8: shr esi, 0x1d
    rsi = t106;

    // 0x142220cdd: lea edx, [rdi + rsi]
    rdx = t106;

    // 0x142220ceb: sub dl, cl
    rdx = t107;

    // 0x142220cf0: sub dl, dil
    rdx = t107;

    // 0x142220cf9: mov eax, edx
    rax = t108;

    // 0x142220cfb: and al, cl
    rax = t109;

    // 0x142220cfd: add dl, cl
    rdx = t107;

    // 0x142220cff: add al, al
    rax = t109;

    // 0x142220d01: sub dl, al
    rdx = t107;

    // 0x142220d03: mov eax, edx
    rax = t110;

    // 0x142220d05: and al, 5
    rax = t111;

    // 0x142220d07: add al, al
    rax = t112;

    // 0x142220d09: sub dl, al
    rdx = t113;

    // 0x142220d0b: mov rax, qword ptr [rbp - 0x48]
    rax = v16440;

    // 0x142220d25: mov rcx, qword ptr [rbp - 0x20]
    rcx = v16554;

    // 0x142220d39: mov r8, qword ptr [rbp - 0x178]
    r8 = v16592;

    // 0x142220d49: mov r15, qword ptr [rbp - 0x40]
    r15 = v16695;

    // 0x142220d5f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v16756;

    // 0x142220d6f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v16809;

    // 0x142220d79: and r14d, eax
    r14 = t114;

    // 0x142220d83: and r12d, eax
    r12 = t115;

    // 0x142220d8a: mov ecx, r10d
    rcx = t85;

    // 0x142220d8d: and ecx, eax
    rcx = t116;

    // 0x142220d9a: lea eax, [rdx + 0xb]
    rax = t117;

    // 0x142220d9d: and al, 0x1f
    rax = t118;

    // 0x142220d9f: add dl, 0xa
    rdx = t119;

    // 0x142220da2: and dl, 0x1f
    rdx = t120;

    // 0x142220da8: setne cl
    rcx = t121;

    // 0x142220dad: sbb cl, 0
    rcx = t122;

    // 0x142220db0: shl cl, 5
    rcx = t123;

    // 0x142220db3: or cl, al
    rcx = t124;

    // 0x142220dc7: mov eax, r10d
    rax = t85;

    // 0x142220dca: and eax, ecx
    rax = t125;

    // 0x142220dcc: add eax, eax
    rax = t126;

    // 0x142220dd3: add ecx, r10d
    rcx = t127;

    // 0x142220dd6: mov edx, ecx
    rdx = t127;

    // 0x142220dd8: sub ecx, eax
    rcx = t128;

    // 0x142220ded: and edx, ebx
    rdx = t129;

    // 0x142220df5: mov r12, qword ptr [rbp - 0x1a0]
    r12 = v13494;

    // 0x142220e1a: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v13050;

    // 0x142220e2f: mov r9, qword ptr [rbp - 0xf0]
    r9 = v13516;

    // 0x142220e4c: mov rbx, r9
    rbx = v17782;

    // 0x142220e5e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v17320;

    // 0x142220e83: mov r13, r8
    r13 = v17349;

    // 0x142220eab: mov r8, qword ptr [rbp - 0x78]
    r8 = v15425;

    // 0x142220eaf: add r8d, eax
    r8 = t95;

    // 0x142220eb2: sub r8d, edx
    r8 = t95;

    // 0x142220ed6: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v13735;

    // 0x142220edd: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v13796;

    // 0x142220efb: mov r8, r13
    r8 = v17862;

    // 0x142220f24: mov rdi, qword ptr [rbp - 0x10]
    rdi = v17406;

    // 0x142220f48: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v15402;

    // 0x142220f57: mov r8, qword ptr [rbp - 0x40]
    r8 = v17370;

    // 0x142220f84: mov r11, qword ptr [rbp - 0x50]
    r11 = v17438;

    // 0x142220f8c: seta r8b
    r8 = t130;

    // 0x142220fa1: mov r13, qword ptr [rbp - 0x1b8]
    r13 = v13593;

    // 0x142220fd4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v17406;

    // 0x142221006: mov rdi, qword ptr [rbp - 0x58]
    rdi = v17484;

    // 0x14222100d: seta r8b
    r8 = t131;

    // 0x14222103c: mov r10, qword ptr [rbp - 0x198]
    r10 = v14371;

    // 0x142221043: mov rdx, qword ptr [rbp - 0x78]
    rdx = v17944;

    // 0x142221047: add r10d, edx
    r10 = t95;

    // 0x14222104a: add r10d, r12d
    r10 = t95;

    // 0x14222104d: sub r10d, r9d
    r10 = t95;

    // 0x142221050: sub r10d, r15d
    r10 = t95;

    // 0x142221053: add r10d, ebx
    r10 = t95;

    // 0x142221059: sub r10d, r13d
    r10 = t95;

    // 0x14222105c: sub r10d, esi
    r10 = t95;

    // 0x14222105f: mov eax, dword ptr [rbp - 0x40]
    rax = t132;

    // 0x142221062: add r10d, eax
    r10 = t133;

    // 0x142221065: sub r10d, r14d
    r10 = t133;

    // 0x142221068: sub r10d, ecx
    r10 = t133;

    // 0x14222106b: mov ebx, dword ptr [rbp - 0x7c]
    rbx = t114;

    // 0x142221074: adc r10w, 0
    r10 = t134;

    // 0x142221079: add edx, r12d
    rdx = t95;

    // 0x14222107c: sub edx, r9d
    rdx = t95;

    // 0x14222107f: sub edx, r15d
    rdx = t95;

    // 0x142221082: add edx, r11d
    rdx = t95;

    // 0x142221085: sub edx, r13d
    rdx = t95;

    // 0x142221088: sub edx, esi
    rdx = t95;

    // 0x14222108a: add edx, eax
    rdx = t135;

    // 0x14222108c: sub edx, r14d
    rdx = t135;

    // 0x14222108f: sub edx, ecx
    rdx = t135;

    // 0x142221091: sub r10d, r8d
    r10 = t136;

    // 0x142221094: sub edx, r8d
    rdx = t137;

    // 0x142221097: mov rcx, qword ptr [rbp - 0x58]
    rcx = v17484;

    // 0x14222109b: shr ecx, 0x10
    rcx = t138;

    // 0x14222109e: sub edx, edi
    rdx = t137;

    // 0x1422210a0: lea ecx, [rcx + rdx*2]
    rcx = t139;

    // 0x1422210a9: mov esi, dword ptr [rbp - 0x98]
    rsi = t116;

    // 0x1422210af: mov edx, esi
    rdx = t116;

    // 0x1422210b1: shr edx, 0x10
    rdx = t140;

    // 0x1422210b6: mov r9d, esi
    r9 = t116;

    // 0x1422210b9: sbb r10w, di
    r10 = t141;

    // 0x1422210bd: sub r10d, ecx
    r10 = t142;

    // 0x1422210c0: lea esi, [rdx + r10*2]
    rsi = t143;

    // 0x1422210c9: mov eax, esi
    rax = t143;

    // 0x1422210cb: and eax, edx
    rax = t144;

    // 0x1422210cd: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v17636;

    // 0x1422210d9: and ecx, ebx
    rcx = t145;

    // 0x1422210db: mov ebx, dword ptr [rbp - 0x84]
    rbx = t129;

    // 0x1422210e3: mov r8, rcx
    r8 = v18852;

    // 0x1422210e6: adc ax, 0
    rax = t146;

    // 0x1422210ed: mov ecx, r10d
    rcx = t142;

    // 0x1422210f0: adc cx, 0
    rcx = t147;

    // 0x1422210f4: sub ecx, eax
    rcx = t148;

    // 0x1422210f6: shl ecx, 0x11
    rcx = t149;

    // 0x1422210f9: add r8d, ecx
    r8 = t150;

    // 0x1422210fc: add r8d, 0xa3c60000
    r8 = t151;

    // 0x142221103: mov cl, byte ptr [rbp - 0xa0]
    rcx = t152;

    // 0x142221109: shr r8d, cl
    r8 = t153;

    // 0x14222110c: mov rax, qword ptr [rbp - 0xe0]
    rax = v16887;

    // 0x142221113: lea ecx, [r8 + rax]
    rcx = t154;

    // 0x142221117: and eax, r8d
    rax = t155;

    // 0x14222111a: add eax, eax
    rax = t156;

    // 0x14222111c: mov edi, ecx
    rdi = t154;

    // 0x14222111e: sub ecx, eax
    rcx = t157;

    // 0x142221120: mov eax, r8d
    rax = t153;

    // 0x142221123: shr eax, 0x11
    rax = t158;

    // 0x142221126: add eax, r10d
    rax = t159;

    // 0x142221129: mov ebx, r8d
    rbx = t153;

    // 0x14222112c: shr r8d, 0x10
    r8 = t160;

    // 0x142221130: and r8d, esi
    r8 = t161;

    // 0x142221133: sub eax, r8d
    rax = t162;

    // 0x14222113c: and ebx, r9d
    rbx = t163;

    // 0x14222113f: and edi, r9d
    rdi = t164;

    // 0x142221148: and r11d, ecx
    r11 = t165;

    // 0x14222114b: mov esi, ecx
    rsi = t157;

    // 0x14222114d: and esi, r9d
    rsi = t166;

    // 0x142221150: add r11d, r11d
    r11 = t167;

    // 0x142221159: lea r8d, [rcx + r10]
    r8 = t168;

    // 0x14222115d: and r8d, r9d
    r8 = t169;

    // 0x142221166: neg r11d
    r11 = t170;

    // 0x14222116b: adc ax, 0
    rax = t171;

    // 0x14222116f: mov r9d, esi
    r9 = t166;

    // 0x142221172: shr r9d, 0x10
    r9 = t172;

    // 0x142221178: sbb ax, 0
    rax = t173;

    // 0x14222117c: add ecx, r11d
    rcx = t174;

    // 0x14222117f: add ecx, 0x1e657
    rcx = t175;

    // 0x142221185: lea esi, [r9 + rax*2]
    rsi = t176;

    // 0x142221189: and esi, edx
    rsi = t177;

    // 0x14222118b: and ecx, r14d
    rcx = t178;

    // 0x142221191: adc si, 0
    rsi = t179;

    // 0x142221198: adc ax, 0
    rax = t180;

    // 0x14222119c: sub eax, esi
    rax = t181;

    // 0x14222119e: add eax, 0x51e3
    rax = t182;

    // 0x1422211a3: mov edi, eax
    rdi = t182;

    // 0x1422211a5: shl edi, 0x11
    rdi = t183;

    // 0x1422211a8: or edi, ecx
    rdi = t184;

    // 0x1422211af: mov r14d, edi
    r14 = t184;

    // 0x1422211b2: and r14d, ecx
    r14 = t185;

    // 0x1422211ba: and edi, ecx
    rdi = t186;

    // 0x1422211bc: imul ebx, edi, 0x1bae
    rbx = t187;

    // 0x1422211c2: mov edx, ebx
    rdx = t187;

    // 0x1422211c4: shl edx, 0xf
    rdx = t188;

    // 0x1422211c7: shr r14d, 0xf
    r14 = t189;

    // 0x1422211cb: imul r9d, r14d, 0x3307
    r9 = t190;

    // 0x1422211d2: mov esi, r9d
    rsi = t190;

    // 0x1422211d5: shl esi, 0xf
    rsi = t191;

    // 0x1422211d8: imul r15d, edi, 0x3307
    r15 = t192;

    // 0x1422211df: add esi, r15d
    rsi = t193;

    // 0x1422211e2: lea r11d, [rsi + rdx]
    r11 = t194;

    // 0x1422211e6: add edx, esi
    rdx = t195;

    // 0x1422211e8: add edx, 0x12b05
    rdx = t196;

    // 0x1422211f1: mov r12d, esi
    r12 = t193;

    // 0x1422211f9: and r12d, ecx
    r12 = t197;

    // 0x1422211fc: mov r13d, r11d
    r13 = t194;

    // 0x1422211ff: and r13d, ecx
    r13 = t198;

    // 0x142221207: and r11d, ecx
    r11 = t199;

    // 0x14222120a: mov r8d, edx
    r8 = t196;

    // 0x14222120d: and r8d, ecx
    r8 = t200;

    // 0x142221210: mov r10d, r8d
    r10 = t200;

    // 0x142221213: shr r10d, 0xc
    r10 = t201;

    // 0x142221217: mov esi, r13d
    rsi = t198;

    // 0x14222121a: shr esi, 0x11
    rsi = t202;

    // 0x14222121d: imul r14d, r14d, 0x1bae
    r14 = t203;

    // 0x142221224: shr eax, 0xd
    rax = t204;

    // 0x142221227: and eax, 3
    rax = t205;

    // 0x14222122a: imul eax, eax, 0x3307
    rax = t206;

    // 0x142221230: shr ebx, 0xf
    rbx = t207;

    // 0x142221233: shr r9d, 0xf
    r9 = t208;

    // 0x14222123c: seta cl
    rcx = t209;

    // 0x142221245: mov r12, qword ptr [rbp - 0x60]
    r12 = v14452;

    // 0x142221249: mov r13, qword ptr [rbp - 0x1d8]
    r13 = v14556;

    // 0x142221258: seta r15b
    r15 = t210;

    // 0x14222125c: mov r13, qword ptr [rbp - 0x1f8]
    r13 = v14067;

    // 0x14222126c: add eax, edi
    rax = t211;

    // 0x14222126e: add eax, r14d
    rax = t212;

    // 0x142221271: add eax, ebx
    rax = t213;

    // 0x142221273: add eax, r9d
    rax = t214;

    // 0x142221276: add eax, ecx
    rax = t215;

    // 0x142221278: add eax, r15d
    rax = t216;

    // 0x14222127b: shl eax, 0xd
    rax = t217;

    // 0x142221281: adc si, 0
    rsi = t218;

    // 0x142221285: add esi, eax
    rsi = t219;

    // 0x14222128c: lea eax, [rsi + rdi]
    rax = t220;

    // 0x14222128f: mov ebx, eax
    rbx = t220;

    // 0x142221291: shl eax, 5
    rax = t221;

    // 0x142221294: or eax, r10d
    rax = t222;

    // 0x14222129d: and ebx, r11d
    rbx = t223;

    // 0x1422212a0: shr r8d, 0x10
    r8 = t224;

    // 0x1422212a4: lea ecx, [r8 + rsi*2]
    rcx = t225;

    // 0x1422212a8: add ecx, 0xc656
    rcx = t226;

    // 0x1422212ae: mov r8d, ebx
    r8 = t223;

    // 0x1422212b1: shr ebx, 0xb
    rbx = t227;

    // 0x1422212b4: and ebx, ecx
    rbx = t228;

    // 0x1422212b6: mov ecx, eax
    rcx = t222;

    // 0x1422212b8: mov edx, dword ptr [rbp - 8]
    rdx = t196;

    // 0x1422212bb: and ecx, edx
    rcx = t229;

    // 0x1422212bd: mov r10d, eax
    r10 = t222;

    // 0x1422212c0: add eax, edx
    rax = t230;

    // 0x1422212c2: add ecx, ecx
    rcx = t231;

    // 0x1422212c4: mov edx, eax
    rdx = t230;

    // 0x1422212c6: sub eax, ecx
    rax = t232;

    // 0x1422212cd: and r10d, ecx
    r10 = t233;

    // 0x1422212d0: shr r8d, 0xc
    r8 = t234;

    // 0x1422212d4: and edx, ecx
    rdx = t235;

    // 0x1422212d6: mov r9d, eax
    r9 = t232;

    // 0x1422212d9: and r9d, ecx
    r9 = t236;

    // 0x1422212df: adc bx, 0
    rbx = t237;

    // 0x1422212e6: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v15009;

    // 0x1422212ed: mov rdx, qword ptr [rbp - 0x1c0]
    rdx = v15067;

    // 0x1422212fe: adc r8w, si
    r8 = t238;

    // 0x142221302: sub r8d, ebx
    r8 = t239;

    // 0x142221305: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v12552;

    // 0x142221312: mov esi, eax
    rsi = t232;

    // 0x142221314: shl esi, 9
    rsi = t240;

    // 0x14222131a: or ecx, esi
    rcx = t241;

    // 0x14222131c: mov esi, eax
    rsi = t232;

    // 0x14222131e: shl esi, 8
    rsi = t242;

    // 0x142221321: add esi, r8d
    rsi = t243;

    // 0x142221324: shr r9d, 0x10
    r9 = t244;

    // 0x142221328: lea ebx, [r9 + r8*2]
    rbx = t245;

    // 0x14222132c: add ebx, 0x4656
    rbx = t246;

    // 0x142221332: and ebx, ecx
    rbx = t247;

    // 0x142221334: sub esi, ebx
    rsi = t248;

    // 0x142221336: mov ecx, esi
    rcx = t248;

    // 0x142221338: add ecx, edi
    rcx = t249;

    // 0x14222133a: shr ecx, 0xa
    rcx = t250;

    // 0x14222133d: and ecx, 0x1f
    rcx = t251;

    // 0x142221340: mov edi, ecx
    rdi = t251;

    // 0x142221342: and edi, eax
    rdi = t252;

    // 0x142221344: add edi, edi
    rdi = t253;

    // 0x142221346: add eax, ecx
    rax = t254;

    // 0x142221348: mov ebx, eax
    rbx = t254;

    // 0x14222134a: sub eax, edi
    rax = t255;

    // 0x142221351: and ebx, edx
    rbx = t256;

    // 0x142221355: adc si, 0x632b
    rsi = t257;

    // 0x14222135a: and eax, edx
    rax = t258;

    // 0x142221364: sbb si, 0
    rsi = t259;

    // 0x142221368: mov ecx, esi
    rcx = t260;

    // 0x14222136a: shl ecx, 0x11
    rcx = t261;

    // 0x14222136d: or ecx, eax
    rcx = t262;

    // 0x142221374: and eax, ecx
    rax = t263;

    // 0x142221376: and ecx, r11d
    rcx = t264;

    // 0x142221379: shr eax, 0xf
    rax = t265;

    // 0x14222137f: imul edi, eax, 0x10ad
    rdi = t266;

    // 0x142221385: mov r11d, edi
    r11 = t266;

    // 0x142221388: shl r11d, 0xf
    r11 = t267;

    // 0x14222138c: imul eax, ecx, 0x10ad
    rax = t268;

    // 0x142221395: add r11d, eax
    r11 = t269;

    // 0x142221398: mov ebx, r11d
    rbx = t269;

    // 0x1422213a0: and ebx, eax
    rbx = t270;

    // 0x1422213a2: imul r10d, ecx, 0x4842
    r10 = t271;

    // 0x1422213a9: mov r14d, r10d
    r14 = t271;

    // 0x1422213ac: shl r14d, 0xf
    r14 = t272;

    // 0x1422213b0: lea edx, [r11 + r14]
    rdx = t273;

    // 0x1422213b4: and eax, edx
    rax = t274;

    // 0x1422213be: add edx, eax
    rdx = t275;

    // 0x1422213c0: mov eax, edx
    rax = t275;

    // 0x1422213c2: and al, 8
    rax = t276;

    // 0x1422213c4: add al, al
    rax = t277;

    // 0x1422213c6: lea r15d, [rdx + 8]
    r15 = t278;

    // 0x1422213ca: mov ecx, r15d
    rcx = t278;

    // 0x1422213cd: add r15b, al
    r15 = t279;

    // 0x1422213d0: mov eax, edx
    rax = t275;

    // 0x1422213d2: and eax, r8d
    rax = t280;

    // 0x1422213d5: mov r8, rax
    r8 = v20175;

    // 0x1422213dc: mov r12d, edx
    r12 = t275;

    // 0x1422213df: and r12b, 0x1f
    r12 = t281;

    // 0x1422213e3: and cl, 0x1f
    rcx = t282;

    // 0x1422213e6: and r15b, 0x1f
    r15 = t283;

    // 0x1422213ea: mov r13d, edx
    r13 = t275;

    // 0x1422213ed: shr r13b, 5
    r13 = t284;

    // 0x1422213f4: adc r13b, 0
    r13 = t285;

    // 0x1422213fc: mov rax, qword ptr [rbp - 0x200]
    rax = v14838;

    // 0x14222140e: sbb r13b, 0
    r13 = t286;

    // 0x142221412: add r14d, r11d
    r14 = t287;

    // 0x142221415: add r14d, 0x9adf
    r14 = t288;

    // 0x14222141c: shl r13b, 5
    r13 = t289;

    // 0x142221420: or r13b, r15b
    r13 = t290;

    // 0x142221423: mov r11, qword ptr [rbp - 0x110]
    r11 = v13280;

    // 0x142221437: mov r15, qword ptr [rbp - 0xa8]
    r15 = v12552;

    // 0x142221451: imul ecx, dword ptr [rbp - 0x30], 0x4842
    rcx = t291;

    // 0x142221458: shr esi, 0xd
    rsi = t292;

    // 0x14222145b: and esi, 3
    rsi = t293;

    // 0x14222145e: imul esi, esi, 0x10ad
    rsi = t294;

    // 0x142221464: add esi, ecx
    rsi = t295;

    // 0x142221466: shr r10d, 0xf
    r10 = t296;

    // 0x14222146a: add r10d, esi
    r10 = t297;

    // 0x14222146d: shr edi, 0xf
    rdi = t298;

    // 0x142221470: add edi, r10d
    rdi = t299;

    // 0x142221473: mov r12, qword ptr [rbp - 0x68]
    r12 = v12571;

    // 0x14222147f: mov ecx, r14d
    rcx = t288;

    // 0x142221488: and ecx, r9d
    rcx = t300;

    // 0x14222148b: and edx, 8
    rdx = t301;

    // 0x14222148e: add edx, edx
    rdx = t302;

    // 0x142221494: sub r14d, edx
    r14 = t303;

    // 0x142221497: mov eax, dword ptr [rbp - 0x60]
    rax = t274;

    // 0x14222149a: mov esi, eax
    rsi = t274;

    // 0x14222149c: shr esi, 0x11
    rsi = t304;

    // 0x1422214a5: seta r10b
    r10 = t305;

    // 0x1422214a9: add r10d, edi
    r10 = t306;

    // 0x1422214b0: seta dl
    rdx = t307;

    // 0x1422214b3: mov rax, qword ptr [rbp - 0x1e8]
    rax = v15539;

    // 0x1422214ba: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v15603;

    // 0x1422214c1: add eax, edi
    rax = t308;

    // 0x1422214c3: add eax, 0x2cde0000
    rax = t309;

    // 0x1422214cb: add edx, r10d
    rdx = t310;

    // 0x1422214ce: shl edx, 0xd
    rdx = t311;

    // 0x1422214d1: or edx, esi
    rdx = t312;

    // 0x1422214db: adc dx, 0
    rdx = t313;

    // 0x1422214e6: mov esi, edx
    rsi = t314;

    // 0x1422214e8: adc si, 0x27b9
    rsi = t315;

    // 0x1422214ed: and r14d, r9d
    r14 = t316;

    // 0x1422214f3: sbb si, 0
    rsi = t317;

    // 0x1422214f7: shl esi, 0x11
    rsi = t318;

    // 0x1422214fa: or esi, r14d
    rsi = t319;

    // 0x14222150a: mov rbx, r15
    rbx = v20316;

    // 0x14222151a: mov r11, qword ptr [rbp - 0xd8]
    r11 = v13228;

    // 0x142221521: mov r10, r11
    r10 = v20696;

    // 0x142221524: xor r10, r9
    r10 = v20694;

    // 0x14222152b: mov rcx, r10
    rcx = v20707;

    // 0x142221532: mov r8, r10
    r8 = v20707;

    // 0x142221549: mov rdx, rax
    rdx = v20738;

    // 0x14222155d: mov r9, r11
    r9 = v20696;

    // 0x142221560: mov r15, r11
    r15 = v20696;

    // 0x142221563: xor r9, rdi
    r9 = v20759;

    // 0x14222156a: mov rcx, r9
    rcx = v20772;

    // 0x142221571: mov rax, r9
    rax = v20772;

    // 0x142221585: xor r11, r10
    r11 = v20801;

    // 0x14222158c: mov rcx, r11
    rcx = v20810;

    // 0x142221593: mov r14, r11
    r14 = v20810;

    // 0x1422215b3: mov r12, rbx
    r12 = v20684;

    // 0x1422215ff: mov r11, r15
    r11 = v20763;

    // 0x142221602: xor r11, r10
    r11 = v20966;

    // 0x142221609: mov rcx, r11
    rcx = v20977;

    // 0x142221610: mov r14, r11
    r14 = v20977;

    // 0x14222161a: mov rax, qword ptr [rbp - 0x208]
    rax = v15287;

    // 0x142221625: mov edx, dword ptr [rbp - 0x10]
    rdx = t309;

    // 0x142221660: mov r10, r15
    r10 = v20763;

    // 0x142221663: xor r10, r9
    r10 = v21082;

    // 0x14222166a: mov rcx, r10
    rcx = v21093;

    // 0x142221671: mov r11, r10
    r11 = v21093;

    // 0x142221685: mov rax, qword ptr [rbp - 0x1f0]
    rax = v15969;

    // 0x14222168c: mov r14, qword ptr [rbp - 0x1d0]
    r14 = v16319;

    // 0x1422216c4: mov r14, rax
    r14 = v21191;

    // 0x1422216d5: mov r15, qword ptr [rbp - 0x220]
    r15 = v13384;

    // 0x1422216dc: mov r10, r15
    r10 = v21213;

    // 0x1422216df: xor r10, r9
    r10 = t320;

    // 0x1422216e2: imul r10, r9
    r10 = t321;

    // 0x1422216e6: mov rcx, r10
    rcx = v21224;

    // 0x1422216e9: shr rcx, 0x3c
    rcx = t322;

    // 0x1422216ed: mov r8, r10
    r8 = v21224;

    // 0x1422216f0: shr r8, 0x20
    r8 = t323;

    // 0x1422216f4: shr r8, cl
    r8 = t324;

    // 0x1422216f7: xor r8, r10
    r8 = t325;

    // 0x142221704: mov rbx, r15
    rbx = v21213;

    // 0x142221707: xor rbx, r11
    rbx = t326;

    // 0x14222170a: imul rbx, r11
    rbx = t327;

    // 0x14222170e: mov rcx, rbx
    rcx = v21271;

    // 0x142221711: shr rcx, 0x3c
    rcx = t328;

    // 0x142221715: mov r10, rbx
    r10 = v21271;

    // 0x142221718: shr r10, 0x20
    r10 = t329;

    // 0x14222171c: shr r10, cl
    r10 = t330;

    // 0x14222171f: imul r8, r9
    r8 = t331;

    // 0x142221723: xor r10, rbx
    r10 = t332;

    // 0x142221726: imul r10, r11
    r10 = t333;

    // 0x14222172a: xor r10, r8
    r10 = t334;

    // 0x142221737: mov r11, r15
    r11 = v21213;

    // 0x14222173a: xor r11, r9
    r11 = t335;

    // 0x14222173d: imul r11, r9
    r11 = t336;

    // 0x142221741: mov rcx, r11
    rcx = v21333;

    // 0x142221744: shr rcx, 0x3c
    rcx = t337;

    // 0x142221748: mov rbx, r11
    rbx = v21333;

    // 0x14222174b: shr rbx, 0x20
    rbx = t338;

    // 0x14222174f: shr rbx, cl
    rbx = t339;

    // 0x14222175c: xor rax, r10
    rax = t340;

    // 0x14222175f: mov rdx, rax
    rdx = v21364;

    // 0x142221769: xor rbx, r11
    rbx = t341;

    // 0x14222176c: imul rbx, r9
    rbx = t342;

    // 0x142221770: xor rbx, r8
    rbx = t343;

    // 0x14222177d: xor r10, rbx
    r10 = t344;

    // 0x14222178e: mov rax, qword ptr [rbp - 0xd0]
    rax = v15663;

    // 0x1422217a5: sub r9, rdi
    r9 = v21448;

    // 0x1422217ac: mov rcx, rdx
    rcx = v21371;

    // 0x1422217af: or rcx, r10
    rcx = t345;

    // 0x1422217b2: sete bl
    rbx = t346;

    // 0x1422217bf: mov r11, r15
    r11 = v21213;

    // 0x1422217c2: xor r11, r10
    r11 = t347;

    // 0x1422217c5: imul r11, r10
    r11 = t348;

    // 0x1422217c9: mov rcx, r11
    rcx = v21484;

    // 0x1422217cc: shr rcx, 0x3c
    rcx = t349;

    // 0x1422217d0: mov r14, r11
    r14 = v21484;

    // 0x1422217d3: shr r14, 0x20
    r14 = t350;

    // 0x1422217d7: shr r14, cl
    r14 = t351;

    // 0x1422217de: mov rdx, qword ptr [rbp - 0x48]
    rdx = v17292;

    // 0x1422217e6: mov rdx, qword ptr [rbp - 8]
    rdx = v20414;

    // 0x1422217ed: xor r14, r11
    r14 = t352;

    // 0x1422217f0: imul r14, r10
    r14 = t353;

    // 0x1422217f6: xor r14, r8
    r14 = t354;

    // 0x142221803: xor rcx, r14
    rcx = t355;

    // 0x142221812: sete cl
    rcx = t356;

    // 0x14222181a: mov r13, rcx
    r13 = v21581;

    // 0x142221827: mov rsi, r15
    rsi = v21213;

    // 0x14222182a: xor rsi, rax
    rsi = t357;

    // 0x14222182d: imul rsi, rax
    rsi = t358;

    // 0x142221831: mov rcx, rsi
    rcx = v21601;

    // 0x142221834: shr rcx, 0x3c
    rcx = t359;

    // 0x142221838: mov rdx, rsi
    rdx = v21601;

    // 0x14222183b: shr rdx, 0x20
    rdx = t360;

    // 0x14222183f: shr rdx, cl
    rdx = t361;

    // 0x142221842: xor rdx, rsi
    rdx = t362;

    // 0x142221845: imul rdx, rax
    rdx = t363;

    // 0x142221849: xor rdx, r8
    rdx = t364;

    // 0x14222184c: add r9, rdi
    r9 = v21422;

    // 0x14222184f: sub rdx, r9
    rdx = v21641;

    // 0x14222185c: add r15, rdx
    r15 = t365;

    // 0x142221863: add r15, r9
    r15 = v21648;

    // 0x142221870: mov rax, qword ptr [rbp - 0x228]
    rax = v13241;

    // 0x142221877: mov rdi, rax
    rdi = v21688;

    // 0x142221881: mov rcx, rdi
    rcx = v21699;

    // 0x142221888: mov rsi, rdi
    rsi = v21699;

    // 0x14222189c: mov r9, rax
    r9 = v21688;

    // 0x1422218a6: mov rcx, r9
    rcx = v21739;

    // 0x1422218ad: mov r10, r9
    r10 = v21739;

    // 0x1422218b4: shr r10, cl
    r10 = v21754;

    // 0x1422218df: mov r8, rax
    r8 = v21688;

    // 0x1422218e9: mov rcx, r8
    rcx = v21817;

    // 0x1422218f0: mov r9, r8
    r9 = v21817;

    // 0x14222191b: mov r9, rax
    r9 = v21688;

    // 0x142221925: mov rcx, r9
    rcx = v21884;

    // 0x14222192c: mov r10, r9
    r10 = v21884;

    // 0x142221950: mov r8, qword ptr [rbp - 0x210]
    r8 = v15726;

    // 0x142221967: sub rdx, r15
    rdx = v21958;

    // 0x142221984: mov r14, rcx
    r14 = v21996;

    // 0x14222199c: mov rcx, rax
    rcx = v22025;

    // 0x1422219a3: mov r8, rax
    r8 = v22025;

    // 0x1422219be: mov rcx, r8
    rcx = v22065;

    // 0x1422219c1: sub rcx, r15
    rcx = v22083;

    // 0x1422219c4: sub rcx, rdx
    rcx = v22085;

    // 0x1422219de: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v13431;

    // 0x1422219e5: mov r8, rbx
    r8 = v22113;

    // 0x1422219e8: xor r8, rsi
    r8 = v22111;

    // 0x1422219ef: mov rcx, r8
    rcx = v22124;

    // 0x1422219f6: mov r10, r8
    r10 = v22124;

    // 0x1422219fd: shr r10, cl
    r10 = v22139;

    // 0x142221a0d: mov r11, rbx
    r11 = v22113;

    // 0x142221a10: xor r11, r9
    r11 = v22160;

    // 0x142221a17: mov rcx, r11
    rcx = v22171;

    // 0x142221a1e: mov r8, r11
    r8 = v22171;

    // 0x142221a40: mov r9, rbx
    r9 = v22113;

    // 0x142221a43: xor r9, rsi
    r9 = v22222;

    // 0x142221a4a: mov rcx, r9
    rcx = v22233;

    // 0x142221a51: mov r11, r9
    r11 = v22233;

    // 0x142221a83: mov r8, r12
    r8 = v20876;

    // 0x142221a86: mov rax, qword ptr [rbp - 0x68]
    rax = v12571;

    // 0x142221a99: add r8, r15
    r8 = v21678;

    // 0x142221aa6: sub r14, r8
    r14 = v22336;

    // 0x142221ac1: mov rax, rbx
    rax = v22113;

    // 0x142221ac4: xor rax, r9
    rax = v22366;

    // 0x142221acb: mov rcx, rax
    rcx = v22377;

    // 0x142221ad2: mov r11, rax
    r11 = v22377;

    // 0x142221b01: mov r11, rcx
    r11 = v22440;

    // 0x142221b0e: xor rbx, rax
    rbx = v22449;

    // 0x142221b15: mov rcx, rbx
    rcx = v22458;

    // 0x142221b1c: mov r9, rbx
    r9 = v22458;

    // 0x142221b34: mov rax, r9
    rax = v22498;

    // 0x142221b37: sub rax, r15
    rax = v22516;

    // 0x142221b3a: sub rax, rdx
    rax = v22518;

    // 0x142221b3d: sub rax, rdi
    rax = v22526;

    // 0x142221b40: sub rax, r14
    rax = v22534;

    // 0x142221b50: add r8, qword ptr [rbp - 0x168]
    r8 = v13202;

    // 0x142221b57: add r8, r14
    r8 = v22560;

    // 0x142221b6b: add rax, rcx
    rax = v22578;

    // 0x142221b7f: mov rdx, qword ptr [rbp - 0x118]
    rdx = v13215;

    // 0x142221b86: imul rcx, rdx
    rcx = t366;

    // 0x142221b8a: mov rax, qword ptr [rbp - 0x230]
    rax = v13254;

    // 0x142221b91: sub rcx, rax
    rcx = t367;

    // 0x142221b94: mov r10, qword ptr [rbp - 0x60]
    r10 = v21191;

    // 0x142221b9c: add rcx, rax
    rcx = v22617;

    // 0x142221ba6: mov rax, r13
    rax = v21588;

    // 0x142221ba9: mov r14, qword ptr [rbp - 0x10]
    r14 = v21430;

    // 0x142221bad: or rax, r14
    rax = v22654;

    // 0x142221bb0: mov rsi, qword ptr [rbp - 0x100]
    rsi = v13319;

    // 0x142221bb7: sub rsi, rcx
    rsi = t368;

    // 0x142221bbe: mov rax, rdx
    rax = v22611;

    // 0x142221bc1: sub rax, rcx
    rax = t369;

    // 0x142221bc4: add rcx, rsi
    rcx = v22633;

    // 0x142221bc7: sub rax, rsi
    rax = v22679;

    // 0x142221bca: mov rsi, rax
    rsi = v22695;

    // 0x142221bcd: mov r9, qword ptr [rbp - 8]
    r9 = v22313;

    // 0x142221bd1: mov rdx, r9
    rdx = v22705;

    // 0x142221bd4: mov r8, qword ptr [rbp - 0x30]
    r8 = v21968;

    // 0x142221bd8: or rdx, r8
    rdx = v22709;

    // 0x142221bdb: mov rdi, qword ptr [rbp - 0x48]
    rdi = v21996;

    // 0x142221bdf: or rdx, rdi
    rdx = v22718;

    // 0x142221be2: mov rax, r11
    rax = v22447;

    // 0x142221be5: or rax, rdx
    rax = v22720;

    // 0x142221bec: add rsi, rcx
    rsi = v22687;

    // 0x142221c00: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v13228;

    // 0x142221c0b: mov rax, qword ptr [rbp - 0x158]
    rax = v13371;

    // 0x142221c12: sub rcx, rax
    rcx = t370;

    // 0x142221c15: mov rsi, r10
    rsi = v22627;

    // 0x142221c1c: add rcx, rax
    rcx = v22767;

    // 0x142221c1f: or r14, r8
    r14 = v22709;

    // 0x142221c22: mov r10, r14
    r10 = v22791;

    // 0x142221c25: or r10, r9
    r10 = v22705;

    // 0x142221c28: mov r8, r13
    r8 = v21588;

    // 0x142221c2b: or r8, rdi
    r8 = v22718;

    // 0x142221c2e: mov r9, r8
    r9 = v22809;

    // 0x142221c31: or r9, r10
    r9 = v22800;

    // 0x142221c3e: mov rax, rbx
    rax = v22761;

    // 0x142221c45: sub rax, rcx
    rax = t371;

    // 0x142221c53: sub rdi, rcx
    rdi = t371;

    // 0x142221c56: add rcx, rax
    rcx = v22783;

    // 0x142221c59: sub rdi, rax
    rdi = v22856;

    // 0x142221c5c: mov rbx, r11
    rbx = v22447;

    // 0x142221c63: add rdi, rcx
    rdi = v22864;

    // 0x142221c77: mov rax, qword ptr [rbp - 0x238]
    rax = v13306;

    // 0x142221c7e: imul rcx, rax
    rcx = t372;

    // 0x142221c82: mov r11, rsi
    r11 = v22777;

    // 0x142221c85: mov r13, rsi
    r13 = v22777;

    // 0x142221c8c: mov rsi, rax
    rsi = v22907;

    // 0x142221c9d: add rax, rcx
    rax = v22909;

    // 0x142221cb8: imul r11, rsi
    r11 = t373;

    // 0x142221cc6: imul rcx, rsi
    rcx = t374;

    // 0x142221cca: add r11, r15
    r11 = v22945;

    // 0x142221ccd: add rcx, r15
    rcx = v22951;

    // 0x142221cd4: add rax, r11
    rax = v22929;

    // 0x142221cd7: sub rcx, r11
    rcx = v22963;

    // 0x142221cde: mov r9, rbx
    r9 = v22880;

    // 0x142221ce1: add rcx, rax
    rcx = v22975;

    // 0x142221ceb: mov rax, qword ptr [rbp - 0x90]
    rax = v21557;

    // 0x142221cf2: or rax, qword ptr [rbp - 0x98]
    rax = t375;

    // 0x142221cfc: mov cl, byte ptr [rbp - 0x11]
    rcx = t376;

    // 0x142221d02: or rax, qword ptr [rbp - 0xc0]
    rax = t377;

    // 0x142221d09: setne al
    rax = t378;

    // 0x142221d0c: or al, cl
    rax = t379;

    // 0x142221d0e: and al, r12b
    rax = t380;

    // 0x142221d11: movzx r12d, al
    r12 = t381;

    // 0x142221d15: or r12, rdx
    r12 = v23061;

    // 0x142221d22: mov rdx, qword ptr [rbp - 0x108]
    rdx = v12550;

    // 0x142221d37: mov rcx, qword ptr [rbp - 0x160]
    rcx = v13397;

    // 0x142221d3e: imul rsi, rcx
    rsi = t382;

    // 0x142221d42: sub rsi, rdx
    rsi = v23082;

    // 0x142221d49: add rsi, rdx
    rsi = v23072;

    // 0x142221d4c: mov rax, qword ptr [rbp - 0x218]
    rax = v16212;

    // 0x142221d56: imul rdx, r12
    rdx = t383;

    // 0x142221d5d: sub rbx, rdx
    rbx = t384;

    // 0x142221d64: add rbx, rdx
    rbx = v23116;

    // 0x142221d67: add rbx, rax
    rbx = t385;

    // 0x142221d6a: mov rax, qword ptr [rbp - 0x70]
    rax = v20953;

    // 0x142221d75: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v21053;

    // 0x142221d7f: or rdx, r10
    rdx = v23167;

    // 0x142221d82: or rdx, r8
    rdx = v23174;

    // 0x142221d85: or rdx, r9
    rdx = v23181;

    // 0x142221d88: mov rax, rdx
    rax = v23188;

    // 0x142221d95: imul rdx, rax
    rdx = v23197;

    // 0x142221da6: imul r15, qword ptr [rbp - 0x248]
    r15 = v13332;

    // 0x142221db8: mov rax, qword ptr [rbp - 0x250]
    rax = v13345;

    // 0x142221dc3: mov r11, r13
    r11 = v22915;

    // 0x142221dd8: add rdx, r10
    rdx = v23221;

    // 0x142221ddb: or r8, r14
    r8 = v22791;

    // 0x142221e15: add rax, r11
    rax = v23260;

    // 0x142221e18: add r14, r10
    r14 = v23254;

    // 0x142221e1b: add rax, r10
    rax = v23276;

    // 0x142221e1e: mov r10, rcx
    r10 = v23080;

    // 0x142221e21: sub r10, rsi
    r10 = v23300;

    // 0x142221e2c: sub rax, r8
    rax = v23292;

    // 0x142221e3c: add rdx, r8
    rdx = v23314;

    // 0x142221e3f: sub r14, r8
    r14 = v23284;

    // 0x142221e47: add rdx, r11
    rdx = v23352;

    // 0x142221e4a: sub r14, r11
    r14 = v23344;

    // 0x142221e51: add r14, rdx
    r14 = v23356;

    // 0x142221e5e: mov rcx, qword ptr [rbp - 0x258]
    rcx = v13358;

    // 0x142221e69: mov r8, r13
    r8 = v22915;

    // 0x142221e7e: add r11, rdx
    r11 = v23388;

    // 0x142221e9d: add r12, rdx
    r12 = v23414;

    // 0x142221ea0: mov rdi, qword ptr [rbp - 0x100]
    rdi = v22818;

    // 0x142221ea7: or rdi, r9
    rdi = v22995;

    // 0x142221eae: add rdi, r11
    rdi = v23404;

    // 0x142221ebb: mov rcx, qword ptr [rbp - 0x158]
    rcx = v13371;

    // 0x142221ec2: imul r8, rcx
    r8 = t386;

    // 0x142221eca: add r8, rcx
    r8 = v23455;

    // 0x142221ecd: add r10, rsi
    r10 = v23098;

    // 0x142221ed0: mov rax, qword ptr [rbp - 0x50]
    rax = v20597;

    // 0x142221ed4: lea edx, [rax + 0x27b9]
    rdx = t387;

    // 0x142221eda: mov eax, edx
    rax = t387;

    // 0x142221edc: shl eax, 0x11
    rax = t388;

    // 0x142221edf: mov rcx, qword ptr [rbp - 0x58]
    rcx = v20175;

    // 0x142221ee3: lea r11d, [rax + rcx]
    r11 = t389;

    // 0x142221ee7: add r11d, 8
    r11 = t390;

    // 0x142221eeb: mov eax, r11d
    rax = t390;

    // 0x142221eee: sub eax, dword ptr [rbp - 0x78]
    rax = t391;

    // 0x142221ef6: and eax, ecx
    rax = t392;

    // 0x142221ef8: and r11d, ecx
    r11 = t393;

    // 0x142221f02: setb r12b
    r12 = t394;

    // 0x142221f0a: mov edx, r12d
    rdx = t395;

    // 0x142221f0d: adc edx, 0
    rdx = t396;

    // 0x142221f13: mov ecx, edx
    rcx = t396;

    // 0x142221f15: sbb ecx, 0
    rcx = t397;

    // 0x142221f18: mov rsi, qword ptr [rbp - 0x40]
    rsi = v20861;

    // 0x142221f28: mov r11, rcx
    r11 = v23581;

    // 0x142221f2b: shl r11, 0x1f
    r11 = t398;

    // 0x142221f2f: or rax, r11
    rax = t399;

    // 0x142221f34: sete r11b
    r11 = t400;

    // 0x142221f38: and r12b, r11b
    r12 = t401;

    // 0x142221f3d: mov r11, qword ptr [rbp - 0x240]
    r11 = v12153;

    // 0x142221f44: mov r13, qword ptr [rbp - 0xb0]
    r13 = v22590;

    // 0x142221f4e: mov rcx, qword ptr [rbp - 0x118]
    rcx = v22740;

    // 0x142221f59: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v22886;

    // 0x142221f64: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v22997;

    // 0x142221f95: sbb r12b, 0
    r12 = t402;

    // 0x142221fa3: and rax, rcx
    rax = t403;

    // 0x142221fa6: movzx ecx, r12b
    rcx = t404;

    // 0x142221faa: shl rcx, 0x3e
    rcx = t405;

    // 0x142221fae: or rax, rcx
    rax = t406;

    // 0x142221fbb: imul rcx, rax
    rcx = t407;

    // 0x142221fc9: imul rax, qword ptr [rbp - 0x160]
    rax = t408;

    // 0x142221fd1: sub rcx, r10
    rcx = v23788;

    // 0x142221fd4: mov rsi, qword ptr [rbp - 8]
    rsi = v22313;

    // 0x142221fdc: sub rax, r10
    rax = v23794;

    // 0x142221fdf: add r10, rcx
    r10 = v23808;

    // 0x142221fe2: sub rax, rcx
    rax = v23812;

    // 0x142221fe5: mov rbx, r9
    rbx = v22995;

    // 0x142221fec: add rax, r10
    rax = v23820;

    // 0x142222000: mov rcx, qword ptr [rbp - 0x20]
    rcx = v20902;

    // 0x142222007: mov r8, qword ptr [rbp - 0x30]
    r8 = v21968;

    // 0x14222200f: add rax, rcx
    rax = v23863;

    // 0x142222012: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v22065;

    // 0x142222029: mov r9, qword ptr [rbp - 0x48]
    r9 = v21996;

    // 0x142222031: add rcx, rax
    rcx = v23879;

    // 0x142222045: mov r10, rsi
    r10 = v23806;

    // 0x142222048: mov rdx, qword ptr [rbp - 0x68]
    rdx = v22498;

    // 0x14222204f: sub rdx, rax
    rdx = v23939;

    // 0x142222052: mov rsi, rdx
    rsi = v23947;

    // 0x142222069: add rcx, rax
    rcx = v23967;

    // 0x14222207d: add rax, rdx
    rax = v23985;

    // 0x142222091: mov rcx, qword ptr [rbp - 0x60]
    rcx = v21191;

    // 0x142222095: imul rax, rcx
    rax = 0x0;

    // 0x1422220b1: add rcx, rdx
    rcx = v24030;

    // 0x1422220b4: imul rcx, qword ptr [rbp - 0x10]
    rcx = 0x0;

    // 0x1422220b9: sub rdx, rcx
    rdx = v24026;

    // 0x1422220c6: add rsi, rdx
    rsi = v24052;

    // 0x1422220c9: imul rsi, qword ptr [rbp - 0xb8]
    rsi = 0x0;

    // 0x1422220d1: sub rdx, rsi
    rdx = v24044;

    // 0x1422220de: add rdi, rdx
    rdi = v24074;

    // 0x1422220e1: imul rdi, r8
    rdi = 0x0;

    // 0x1422220e5: sub rdx, rdi
    rdx = v24066;

    // 0x1422220f2: add r8, rdx
    r8 = v24096;

    // 0x1422220f5: imul r8, r9
    r8 = 0x0;

    // 0x1422220f9: sub rdx, r8
    rdx = v24088;

    // 0x142222106: add r9, rdx
    r9 = v24118;

    // 0x142222109: imul r9, r10
    r9 = 0x0;

    // 0x14222210d: sub rdx, r9
    rdx = v24110;

    // 0x14222211a: add r10, rdx
    r10 = v24140;

    // 0x14222211d: imul r10, rbx
    r10 = 0x0;

    // 0x14040bb42: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xbb;
    *(uint64_t*)0x7fff001fee38 = 0x14040bb47;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t409;
    *(uint8_t*)0x7fff001fee4e = t410;
    *(uint8_t*)0x7fff001fee4d = t411;
    *(uint8_t*)0x7fff001fee4c = t412;
    *(uint8_t*)0x7fff001fee4b = t413;
    *(uint8_t*)0x7fff001fee4a = t414;
    *(uint8_t*)0x7fff001fee49 = t415;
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
    *(uint8_t*)0x7fff001fee77 = t416;
    *(uint8_t*)0x7fff001fee76 = t417;
    *(uint8_t*)0x7fff001fee75 = t418;
    *(uint8_t*)0x7fff001fee74 = t419;
    *(uint8_t*)0x7fff001fee73 = t420;
    *(uint8_t*)0x7fff001fee72 = t421;
    *(uint8_t*)0x7fff001fee71 = t422;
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
    *(uint8_t*)0x7fff001fee97 = t423;
    *(uint8_t*)0x7fff001fee96 = t424;
    *(uint8_t*)0x7fff001fee95 = t425;
    *(uint8_t*)0x7fff001fee94 = t426;
    *(uint8_t*)0x7fff001fee93 = t427;
    *(uint8_t*)0x7fff001fee92 = t428;
    *(uint8_t*)0x7fff001fee91 = t429;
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
    *(uint8_t*)0x7fff001feecf = t430;
    *(uint8_t*)0x7fff001feece = t431;
    *(uint8_t*)0x7fff001feecd = t432;
    *(uint8_t*)0x7fff001feecc = t433;
    *(uint8_t*)0x7fff001feecb = t434;
    *(uint8_t*)0x7fff001feeca = t435;
    *(uint8_t*)0x7fff001feec9 = t436;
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
    *(uint8_t*)0x7fff001fee27 = t437;
    *(uint8_t*)0x7fff001fee26 = t438;
    *(uint8_t*)0x7fff001fee25 = t439;
    *(uint8_t*)0x7fff001fee24 = t440;
    *(uint8_t*)0x7fff001fee23 = t441;
    *(uint8_t*)0x7fff001fee22 = t442;
    *(uint8_t*)0x7fff001fee21 = t443;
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
    *(uint8_t*)0x7fff001fef2f = t444;
    *(uint8_t*)0x7fff001fef2e = t445;
    *(uint8_t*)0x7fff001fef2d = t446;
    *(uint8_t*)0x7fff001fef2c = t447;
    *(uint8_t*)0x7fff001fef2b = t448;
    *(uint8_t*)0x7fff001fef2a = t449;
    *(uint8_t*)0x7fff001fef29 = t450;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t451;
    *(uint8_t*)0x7fff001fef3e = t452;
    *(uint8_t*)0x7fff001fef3d = t453;
    *(uint8_t*)0x7fff001fef3c = t454;
    *(uint8_t*)0x7fff001fef3b = t455;
    *(uint8_t*)0x7fff001fef3a = t456;
    *(uint8_t*)0x7fff001fef39 = t457;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t458;
    *(uint8_t*)0x7fff001fef46 = t459;
    *(uint8_t*)0x7fff001fef45 = t460;
    *(uint8_t*)0x7fff001fef44 = t461;
    *(uint8_t*)0x7fff001fef43 = t462;
    *(uint8_t*)0x7fff001fef42 = t463;
    *(uint8_t*)0x7fff001fef41 = t464;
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
    *(uint8_t*)0x7fff001fef67 = t465;
    *(uint8_t*)0x7fff001fef66 = t466;
    *(uint8_t*)0x7fff001fef65 = t467;
    *(uint8_t*)0x7fff001fef64 = t468;
    *(uint8_t*)0x7fff001fef63 = t469;
    *(uint8_t*)0x7fff001fef62 = t470;
    *(uint8_t*)0x7fff001fef61 = t471;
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
    *(uint8_t*)0x7fff001fef97 = t472;
    *(uint8_t*)0x7fff001fef96 = t473;
    *(uint8_t*)0x7fff001fef95 = t474;
    *(uint8_t*)0x7fff001fef94 = t475;
    *(uint8_t*)0x7fff001fef93 = t476;
    *(uint8_t*)0x7fff001fef92 = t477;
    *(uint8_t*)0x7fff001fef91 = t478;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t479;
    *(uint8_t*)0x7fff001fef9e = t480;
    *(uint8_t*)0x7fff001fef9d = t481;
    *(uint8_t*)0x7fff001fef9c = t482;
    *(uint8_t*)0x7fff001fef9b = t483;
    *(uint8_t*)0x7fff001fef9a = t484;
    *(uint8_t*)0x7fff001fef99 = t485;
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
    *(uint8_t*)0x7fff001fefb7 = t486;
    *(uint8_t*)0x7fff001fefb6 = t487;
    *(uint8_t*)0x7fff001fefb5 = t488;
    *(uint8_t*)0x7fff001fefb4 = t489;
    *(uint8_t*)0x7fff001fefb3 = t490;
    *(uint8_t*)0x7fff001fefb2 = t491;
    *(uint8_t*)0x7fff001fefb1 = t492;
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

    // 0x14040bb51: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401c4491: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401c44a2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140686511: push rbp
    *(uint8_t*)0x7fff001fee37 = t465;
    *(uint8_t*)0x7fff001fee36 = t466;
    *(uint8_t*)0x7fff001fee35 = t467;
    *(uint8_t*)0x7fff001fee34 = t468;
    *(uint8_t*)0x7fff001fee33 = t469;
    *(uint8_t*)0x7fff001fee32 = t470;
    *(uint8_t*)0x7fff001fee31 = t471;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140686520: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x14068652c: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t493;
    *(uint8_t*)0x7fff001fed06 = t494;
    *(uint8_t*)0x7fff001fed05 = t495;
    *(uint8_t*)0x7fff001fed04 = t496;
    *(uint8_t*)0x7fff001fed03 = t497;
    *(uint8_t*)0x7fff001fed02 = t498;
    *(uint8_t*)0x7fff001fed01 = t499;
    *(uint64_t*)0x7fff001fed00 = v2805;

    // 0x140686540: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t500;
    *(uint8_t*)0x7fff001fec96 = t501;
    *(uint8_t*)0x7fff001fec95 = t502;
    *(uint8_t*)0x7fff001fec94 = t503;
    *(uint8_t*)0x7fff001fec93 = t504;
    *(uint8_t*)0x7fff001fec92 = t505;
    *(uint8_t*)0x7fff001fec91 = t506;
    *(uint64_t*)0x7fff001fec90 = v2820;

    // 0x14068654f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2833;

    // 0x140686568: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe6af6078876528f0;

    // 0x140686582: cmp eax, 0x40
    *(bytes<0>*)<sym> = 0x400;

    // 0x14068659b: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406865a9: mov qword ptr [rbp - 0x140], rdx
    *(uint64_t*)0x7fff001fecf0 = v2949;

    // 0x1406865de: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t507;
    *(uint8_t*)0x7fff001fec8e = t508;
    *(uint8_t*)0x7fff001fec8d = t509;
    *(uint8_t*)0x7fff001fec8c = t510;
    *(uint8_t*)0x7fff001fec8b = t511;
    *(uint8_t*)0x7fff001fec8a = t512;
    *(uint8_t*)0x7fff001fec89 = t513;
    *(uint64_t*)0x7fff001fec88 = v3013;

    // 0x1406865f1: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v3030;

    // 0x140686600: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = t514;
    *(uint8_t*)0x7fff001fec7e = t515;
    *(uint8_t*)0x7fff001fec7d = t516;
    *(uint8_t*)0x7fff001fec7c = t517;
    *(uint8_t*)0x7fff001fec7b = t518;
    *(uint8_t*)0x7fff001fec7a = t519;
    *(uint8_t*)0x7fff001fec79 = t520;
    *(uint64_t*)0x7fff001fec78 = v3043;

    // 0x14068660f: mov qword ptr [rbp - 0x1c0], rcx
    *(uint64_t*)0x7fff001fec70 = v3056;

    // 0x14068661e: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t521;
    *(uint8_t*)0x7fff001fec6e = t522;
    *(uint8_t*)0x7fff001fec6d = t523;
    *(uint8_t*)0x7fff001fec6c = t524;
    *(uint8_t*)0x7fff001fec6b = t525;
    *(uint8_t*)0x7fff001fec6a = t526;
    *(uint8_t*)0x7fff001fec69 = t527;
    *(uint64_t*)0x7fff001fec68 = v3069;

    // 0x14068662d: mov qword ptr [rbp - 0x1d0], rcx
    *(uint64_t*)0x7fff001fec60 = v3082;

    // 0x14068663c: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t528;
    *(uint8_t*)0x7fff001fec5e = t529;
    *(uint8_t*)0x7fff001fec5d = t530;
    *(uint8_t*)0x7fff001fec5c = t531;
    *(uint8_t*)0x7fff001fec5b = t532;
    *(uint8_t*)0x7fff001fec5a = t533;
    *(uint8_t*)0x7fff001fec59 = t534;
    *(uint64_t*)0x7fff001fec58 = v3095;

    // 0x140686662: mov ebx, ecx
    *(bytes<0>*)<sym> = t535;

    // 0x140686669: and ebx, edx
    *(bytes<0>*)<sym> = t536;

    // 0x14068666b: lea eax, [rsi + rcx]
    *(bytes<0>*)<sym> = t535;

    // 0x14068666e: and eax, edx
    *(bytes<0>*)<sym> = t537;

    // 0x14068667c: mov qword ptr [rbp - 0x1b0], rsi
    *(uint64_t*)0x7fff001fec80 = v3108;

    // 0x14068668e: mov edi, r8d
    *(bytes<0>*)<sym> = t538;

    // 0x140686691: and edi, r11d
    *(bytes<0>*)<sym> = t539;

    // 0x140686696: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14068669e: add r8d, edx
    *(bytes<0>*)<sym> = t538;

    // 0x1406866b6: add ecx, r8d
    *(bytes<0>*)<sym> = t540;

    // 0x1406866b9: and ebx, r11d
    *(bytes<0>*)<sym> = t541;

    // 0x1406866bf: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406866c7: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406866e5: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3112;

    // 0x1406866ec: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3351;

    // 0x140686707: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2865;

    // 0x140686722: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3432;

    // 0x1406867a8: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v3499;

    // 0x1406867d1: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v3555;

    // 0x1406867ec: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v2846;

    // 0x1406867fd: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3690;

    // 0x140686811: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v3719;

    // 0x140686857: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14068686e: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3833;

    // 0x14068687b: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3860;

    // 0x14068688f: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v3891;

    // 0x14068689c: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3824;

    // 0x1406868f4: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140686962: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v3980;

    // 0x1406869ab: mov qword ptr [rbp - 0x180], rsi
    *(uint64_t*)0x7fff001fecb0 = v4204;

    // 0x1406869e7: mov qword ptr [rbp - 0x118], rbx
    *(uint64_t*)0x7fff001fed18 = v4282;

    // 0x140686a19: mov qword ptr [rbp - 0xc8], r9
    *(uint64_t*)0x7fff001fed68 = v4348;

    // 0x140686a24: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v4367;

    // 0x140686a2e: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4380;

    // 0x140686a35: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4393;

    // 0x140686a41: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v4413;

    // 0x140686a52: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v4428;

    // 0x140686a5c: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v4451;

    // 0x140686a78: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4484;

    // 0x140686a8a: cmp al, 0x1f
    *(bytes<0>*)<sym> = 0xe6;

    // 0x140686a8f: cmp al, dl
    *(bytes<0>*)<sym> = 0xff;

    // 0x140686aac: mov qword ptr [rbp - 0x198], rsi
    *(uint64_t*)0x7fff001fec98 = v4503;

    // 0x140686ab5: mov qword ptr [rbp - 0x188], rdi
    *(uint64_t*)0x7fff001feca8 = v4577;

    // 0x140686ac8: mov qword ptr [rbp - 0x190], r8
    *(uint64_t*)0x7fff001feca0 = v4592;

    // 0x140686af1: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140686af9: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140686b3c: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x140686b61: cmp ebx, edx
    *(bytes<0>*)<sym> = 0xffe8d4fb;

    // 0x140686bb4: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xffec6572;

    // 0x140686bba: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0xffe84200;

    // 0x140686bf4: cmp edx, eax
    *(bytes<0>*)<sym> = 0x1b4e77;

    // 0x140686c00: cmp edx, eax
    *(bytes<0>*)<sym> = 0xa;

    // 0x140686c33: cmp r11d, eax
    *(bytes<0>*)<sym> = 0xd230a;

    // 0x140686c65: cmp rcx, rax
    *(bytes<0>*)<sym> = v5273;

    // 0x140686ce1: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v5427;

    // 0x140686cf5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140686d2a: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v5410;

    // 0x140686d3b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140686d81: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140686d9c: mov dword ptr [rbp - 0xb0], eax
    *(uint32_t*)0x7fff001fed80 = 0x1;

    // 0x140686daf: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v5661;

    // 0x140686db3: mov qword ptr [rbp - 0x100], r10
    *(uint64_t*)0x7fff001fed30 = v5652;

    // 0x140686df0: cmp r11b, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x140686dfb: cmp r11b, dil
    *(bytes<0>*)<sym> = 0x1f;

    // 0x140686e26: mov qword ptr [rbp - 0x178], r8
    *(uint64_t*)0x7fff001fecb8 = v5795;

    // 0x140686e30: cmp r11b, 1
    *(bytes<0>*)<sym> = 0x1;

    // 0x140686e3b: cmp r11b, dil
    *(bytes<0>*)<sym> = 0x2;

    // 0x140686ed2: cmp bl, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x140686edc: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140686f19: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6186;

    // 0x140686f35: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x1;

    // 0x140686f43: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v6255;

    // 0x14068705d: mov dword ptr [rcx + r12], r11d
    *(uint32_t*)0x7fff001fec50 = 0x6ebfbde2;

    // 0x140687075: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14068708d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6608;

    // 0x14068715a: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v6847;

    // 0x1406871bd: mov qword ptr [rbp - 0x160], rbx
    *(uint64_t*)0x7fff001fecd0 = v6968;

    // 0x1406871d1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6c90ebbc4f36c8a5;

    // 0x1406871e9: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v6680;

    // 0x14068721c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x15cb0befdc8079ae;

    // 0x140687263: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x50faf92a2986035a;

    // 0x1406872e9: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v7282;

    // 0x140687303: mov qword ptr [rbp - 0x168], r11
    *(uint64_t*)0x7fff001fecc8 = v7173;

    // 0x14068733c: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v7377;

    // 0x140687389: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf49799766035e58;

    // 0x1406873ae: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v7516;

    // 0x1406873bf: cmp dl, cl
    *(bytes<0>*)<sym> = 0xff;

    // 0x1406873c4: cmp cl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x14068746a: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed40 = v7791;

    // 0x14068747e: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v7765;

    // 0x140687492: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v7840;

    // 0x1406874aa: mov qword ptr [rbp - 0x158], r10
    *(uint64_t*)0x7fff001fecd8 = v7614;

    // 0x1406874ea: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v7942;

    // 0x14068752d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140687533: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8035;

    // 0x140687576: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8122;

    // 0x14068758c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v8150;

    // 0x1406875ae: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v8188;

    // 0x1406876ba: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x554a782a0f459fa8;

    // 0x1406876ca: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8508;

    // 0x140687755: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v8684;

    // 0x1406877cc: mov qword ptr [rbp - 0xd8], r12
    *(uint64_t*)0x7fff001fed58 = v8845;

    // 0x1406877e6: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v8886;

    // 0x1406877f4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8913;

    // 0x140687839: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v9018;

    // 0x140687858: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v9057;

    // 0x14068788a: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t542;
    *(uint8_t*)0x7fff001fed96 = t543;
    *(uint8_t*)0x7fff001fed95 = t544;
    *(uint8_t*)0x7fff001fed94 = t545;
    *(uint8_t*)0x7fff001fed93 = t546;
    *(uint8_t*)0x7fff001fed92 = t547;
    *(uint8_t*)0x7fff001fed91 = t548;
    *(uint64_t*)0x7fff001fed90 = v9103;

    // 0x1406878aa: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9138;

    // 0x14068792c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t549;
    *(uint8_t*)0x7fff001feda6 = t550;
    *(uint8_t*)0x7fff001feda5 = t551;
    *(uint8_t*)0x7fff001feda4 = t552;
    *(uint8_t*)0x7fff001feda3 = t553;
    *(uint8_t*)0x7fff001feda2 = t554;
    *(uint8_t*)0x7fff001feda1 = t555;
    *(uint64_t*)0x7fff001feda0 = v9286;

    // 0x140687949: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t556;
    *(uint8_t*)0x7fff001fed9e = t557;
    *(uint8_t*)0x7fff001fed9d = t558;
    *(uint8_t*)0x7fff001fed9c = t559;
    *(uint8_t*)0x7fff001fed9b = t560;
    *(uint8_t*)0x7fff001fed9a = t561;
    *(uint8_t*)0x7fff001fed99 = t562;
    *(uint64_t*)0x7fff001fed98 = v9331;

    // 0x14068797c: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14068798a: cmp eax, esi
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x1406879a5: mov qword ptr [rsi + rax], rdx
    *(uint64_t*)0x7fff001feda8 = v9441;

    // 0x1406879d2: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406879e4: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406879ed: cmp r11d, esi
    *(bytes<0>*)<sym> = 0xfffc0001;

    // 0x1406879fa: test edi, 0x3c0001
    *(bytes<0>*)<sym> = 0x3c0001;

    // 0x140687ac7: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fee40 = v9885;

    // 0x140687acb: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t563;
    *(uint8_t*)0x7fff001fee4e = t564;
    *(uint8_t*)0x7fff001fee4d = t565;
    *(uint8_t*)0x7fff001fee4c = t566;
    *(uint8_t*)0x7fff001fee4b = t567;
    *(uint8_t*)0x7fff001fee4a = t568;
    *(uint8_t*)0x7fff001fee49 = t569;
    *(uint64_t*)0x7fff001fee48 = v9845;

    // 0x140687ae0: cmp qword ptr [rbp - 0x180], 0
    *(bytes<0>*)<sym> = v4204;

    // 0x140687b2e: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v10025;

    // 0x140687b56: mov qword ptr [r8 + 0x30], rsi
    *(uint64_t*)0x7fff001fee70 = v10097;

    // 0x140687b60: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v10120;

    // 0x140687baa: mov edx, ecx
    *(bytes<0>*)<sym> = t570;

    // 0x140687bd9: cmp rcx, r10
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x140687bdf: mov qword ptr [r9 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t571;
    *(uint8_t*)0x7fff001feece = t572;
    *(uint8_t*)0x7fff001feecd = t573;
    *(uint8_t*)0x7fff001feecc = t574;
    *(uint8_t*)0x7fff001feecb = t575;
    *(uint8_t*)0x7fff001feeca = t576;
    *(uint8_t*)0x7fff001feec9 = t577;
    *(uint64_t*)0x7fff001feec8 = v10150;

    // 0x140687be6: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x1;

    // 0x140687ca9: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x1;

    // 0x140687df8: mov qword ptr [r10 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t578;
    *(uint8_t*)0x7fff001fef2e = t579;
    *(uint8_t*)0x7fff001fef2d = t580;
    *(uint8_t*)0x7fff001fef2c = t581;
    *(uint8_t*)0x7fff001fef2b = t582;
    *(uint8_t*)0x7fff001fef2a = t583;
    *(uint8_t*)0x7fff001fef29 = t584;
    *(uint64_t*)0x7fff001fef28 = v10941;

    // 0x140687e41: mov qword ptr [r10 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v11025;

    // 0x140687e96: mov qword ptr [r10 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t585;
    *(uint8_t*)0x7fff001fef46 = t586;
    *(uint8_t*)0x7fff001fef45 = t587;
    *(uint8_t*)0x7fff001fef44 = t588;
    *(uint8_t*)0x7fff001fef43 = t589;
    *(uint8_t*)0x7fff001fef42 = t590;
    *(uint8_t*)0x7fff001fef41 = t591;
    *(uint64_t*)0x7fff001fef40 = v11096;

    // 0x140687eb8: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v11125;

    // 0x140687f24: mov qword ptr [r10 + 0x108], rcx
    *(uint64_t*)0x7fff001fef48 = v11253;

    // 0x140687f6a: cmp rsi, rdx
    *(bytes<0>*)<sym> = v11294;

    // 0x140687f70: mov qword ptr [r10 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t592;
    *(uint8_t*)0x7fff001fef66 = t593;
    *(uint8_t*)0x7fff001fef65 = t594;
    *(uint8_t*)0x7fff001fef64 = t595;
    *(uint8_t*)0x7fff001fef63 = t596;
    *(uint8_t*)0x7fff001fef62 = t597;
    *(uint8_t*)0x7fff001fef61 = t598;
    *(uint64_t*)0x7fff001fef60 = v11284;

    // 0x140687f77: cmp rdx, r11
    *(bytes<0>*)<sym> = v11296;

    // 0x140688085: mov qword ptr [rax + 0x128], rdx
    *(uint64_t*)0x7fff001fef68 = v11710;

    // 0x1406881b6: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t599;
    *(uint8_t*)0x7fff001fefb6 = t600;
    *(uint8_t*)0x7fff001fefb5 = t601;
    *(uint8_t*)0x7fff001fefb4 = t602;
    *(uint8_t*)0x7fff001fefb3 = t603;
    *(uint8_t*)0x7fff001fefb2 = t604;
    *(uint8_t*)0x7fff001fefb1 = t605;
    *(uint64_t*)0x7fff001fefb0 = v12145;

    // 0x14068826d: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v12346;

    // 0x14222002e: push rbp
    *(uint8_t*)0x7fff001fee37 = t606;
    *(uint8_t*)0x7fff001fee36 = t607;
    *(uint8_t*)0x7fff001fee35 = t608;
    *(uint8_t*)0x7fff001fee34 = t609;
    *(uint8_t*)0x7fff001fee33 = t610;
    *(uint8_t*)0x7fff001fee32 = t611;
    *(uint8_t*)0x7fff001fee31 = t612;
    *(uint64_t*)0x7fff001fee30 = v12523;

    // 0x142220055: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x8bfacc5a1cc806b6;

    // 0x1422200e3: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v12695;

    // 0x142220108: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v12737;

    // 0x14222012d: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v12779;

    // 0x142220141: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v12552;

    // 0x142220155: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v12818;

    // 0x142220163: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12847;

    // 0x14222016a: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v12571;

    // 0x14222017b: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x142220193: mov dword ptr [rbp - 0x50], edi
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x14222019b: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x8;

    // 0x1422201a3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v12906;

    // 0x1422201bc: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422201e4: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint64_t*)0x7fff001fed38 = v13050;

    // 0x14222020b: cmp r8d, 0xc
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220220: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222022e: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v13006;

    // 0x142220246: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0xd5;
    *(uint8_t*)0x7fff001fecce = 0x33;
    *(uint8_t*)0x7fff001feccd = 0xe0;
    *(uint8_t*)0x7fff001feccc = 0x90;
    *(uint8_t*)0x7fff001feccb = 0x22;
    *(uint8_t*)0x7fff001fecca = 0x6d;
    *(uint8_t*)0x7fff001fecc9 = 0xae;
    *(uint64_t*)0x7fff001fecc8 = v13202;

    // 0x142220252: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t613;
    *(uint8_t*)0x7fff001fed1e = t614;
    *(uint8_t*)0x7fff001fed1d = t615;
    *(uint8_t*)0x7fff001fed1c = t616;
    *(uint8_t*)0x7fff001fed1b = t617;
    *(uint8_t*)0x7fff001fed1a = t618;
    *(uint8_t*)0x7fff001fed19 = t619;
    *(uint64_t*)0x7fff001fed18 = v13215;

    // 0x14222025e: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v13228;

    // 0x14222026a: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x60;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x4;
    *(uint64_t*)0x7fff001fec08 = v13241;

    // 0x142220276: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = t620;
    *(uint8_t*)0x7fff001fec06 = t621;
    *(uint8_t*)0x7fff001fec05 = t622;
    *(uint8_t*)0x7fff001fec04 = t623;
    *(uint8_t*)0x7fff001fec03 = t624;
    *(uint8_t*)0x7fff001fec02 = t625;
    *(uint8_t*)0x7fff001fec01 = t626;
    *(uint64_t*)0x7fff001fec00 = v13254;

    // 0x142220285: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t627;
    *(uint8_t*)0x7fff001fedde = t628;
    *(uint8_t*)0x7fff001feddd = t629;
    *(uint8_t*)0x7fff001feddc = t630;
    *(uint8_t*)0x7fff001feddb = t631;
    *(uint8_t*)0x7fff001fedda = t632;
    *(uint8_t*)0x7fff001fedd9 = t633;
    *(uint64_t*)0x7fff001fedd8 = v13267;

    // 0x142220291: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v13280;

    // 0x1422202a0: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x40;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x3d;
    *(uint64_t*)0x7fff001fecc0 = v13293;

    // 0x1422202af: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = t634;
    *(uint8_t*)0x7fff001febfe = t635;
    *(uint8_t*)0x7fff001febfd = t636;
    *(uint8_t*)0x7fff001febfc = t637;
    *(uint8_t*)0x7fff001febfb = t638;
    *(uint8_t*)0x7fff001febfa = t639;
    *(uint8_t*)0x7fff001febf9 = t640;
    *(uint64_t*)0x7fff001febf8 = v13306;

    // 0x1422202be: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t641;
    *(uint8_t*)0x7fff001fed36 = t642;
    *(uint8_t*)0x7fff001fed35 = t643;
    *(uint8_t*)0x7fff001fed34 = t644;
    *(uint8_t*)0x7fff001fed33 = t645;
    *(uint8_t*)0x7fff001fed32 = t646;
    *(uint8_t*)0x7fff001fed31 = t647;
    *(uint64_t*)0x7fff001fed30 = v13319;

    // 0x1422202cd: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = t648;
    *(uint8_t*)0x7fff001febee = t649;
    *(uint8_t*)0x7fff001febed = t650;
    *(uint8_t*)0x7fff001febec = t651;
    *(uint8_t*)0x7fff001febeb = t652;
    *(uint8_t*)0x7fff001febea = t653;
    *(uint8_t*)0x7fff001febe9 = t654;
    *(uint64_t*)0x7fff001febe8 = v13332;

    // 0x1422202dc: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v13345;

    // 0x1422202eb: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v13358;

    // 0x1422202fa: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t655;
    *(uint8_t*)0x7fff001fecde = t656;
    *(uint8_t*)0x7fff001fecdd = t657;
    *(uint8_t*)0x7fff001fecdc = t658;
    *(uint8_t*)0x7fff001fecdb = t659;
    *(uint8_t*)0x7fff001fecda = t660;
    *(uint8_t*)0x7fff001fecd9 = t661;
    *(uint64_t*)0x7fff001fecd8 = v13371;

    // 0x142220309: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = t662;
    *(uint8_t*)0x7fff001fec16 = t663;
    *(uint8_t*)0x7fff001fec15 = t664;
    *(uint8_t*)0x7fff001fec14 = t665;
    *(uint8_t*)0x7fff001fec13 = t666;
    *(uint8_t*)0x7fff001fec12 = t667;
    *(uint8_t*)0x7fff001fec11 = t668;
    *(uint64_t*)0x7fff001fec10 = v13384;

    // 0x142220318: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t669;
    *(uint8_t*)0x7fff001fecd6 = t670;
    *(uint8_t*)0x7fff001fecd5 = t671;
    *(uint8_t*)0x7fff001fecd4 = t672;
    *(uint8_t*)0x7fff001fecd3 = t673;
    *(uint8_t*)0x7fff001fecd2 = t674;
    *(uint8_t*)0x7fff001fecd1 = t675;
    *(uint64_t*)0x7fff001fecd0 = v13397;

    // 0x142220323: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v13410;

    // 0x142220343: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v13427;

    // 0x14222034d: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v13431;

    // 0x142220361: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v13494;

    // 0x142220371: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v13516;

    // 0x14222037e: mov dword ptr [rbp - 0x14c], edx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint32_t*)0x7fff001fece4 = 0x0;

    // 0x14222039e: mov qword ptr [rbp - 0x1b8], r8
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v13593;

    // 0x1422203d4: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422203db: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422203f3: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0xe7;
    *(uint64_t*)0x7fff001fec80 = v13735;

    // 0x1422203fc: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220401: cmp ebx, edx
    *(bytes<0>*)<sym> = 0xe772;

    // 0x14222040f: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v13796;

    // 0x142220423: cmp esi, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220439: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220461: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v12550;

    // 0x14222047c: mov qword ptr [rbp - 0x240], r12
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x7f;
    *(uint8_t*)0x7fff001febf4 = 0xff;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x1f;
    *(uint8_t*)0x7fff001febf1 = 0xee;
    *(uint64_t*)0x7fff001febf0 = v12153;

    // 0x1422204ab: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v14015;

    // 0x1422204ce: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v14067;

    // 0x1422204ec: mov dword ptr [rbp - 0x148], ecx
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x142220509: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v14154;

    // 0x142220525: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v14036;

    // 0x14222052f: mov dword ptr [rbp - 0xc8], eax
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x142220535: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220577: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222057e: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220586: mov dword ptr [rbp - 0xe8], esi
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x142220594: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v14371;

    // 0x1422205a7: mov dword ptr [rbp - 0x144], edi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint32_t*)0x7fff001fecec = 0x0;

    // 0x1422205c5: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v14452;

    // 0x1422205cb: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422205d6: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422205e9: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422205f7: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v14556;

    // 0x14222060d: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x14;

    // 0x142220629: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222066d: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v14690;

    // 0x14222068c: mov dword ptr [rbp - 0x13c], ecx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint32_t*)0x7fff001fecf4 = 0x0;

    // 0x14222069d: mov dword ptr [rbp - 0x134], ecx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint32_t*)0x7fff001fecfc = 0x0;

    // 0x1422206a8: mov dword ptr [rbp - 0x140], edi
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x1422206be: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v14838;

    // 0x1422206d1: mov dword ptr [rbp - 0x12c], ecx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint32_t*)0x7fff001fed04 = 0x0;

    // 0x1422206de: mov dword ptr [rbp - 0x130], ecx
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x14222070a: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222071e: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220731: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x1;
    *(uint8_t*)0x7fff001fec69 = 0x7c;
    *(uint64_t*)0x7fff001fec68 = v15009;

    // 0x142220738: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222073e: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x17c3a;

    // 0x14222074c: mov qword ptr [rbp - 0x1c0], r10
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v15067;

    // 0x142220764: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x18;

    // 0x142220778: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220793: mov qword ptr [r8 + rcx], rsi
    *(uint8_t*)0x7fff001fee0f = 0x48;
    *(uint8_t*)0x7fff001fee0e = 0xba;
    *(uint8_t*)0x7fff001fee0d = 0x23;
    *(uint8_t*)0x7fff001fee0c = 0xd1;
    *(uint64_t*)0x7fff001fee08 = v15163;

    // 0x1422207d0: imul r12d, eax
    *(bytes<0>*)<sym> = t676;

    // 0x1422207df: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = t677;
    *(uint8_t*)0x7fff001fedde = t678;
    *(uint8_t*)0x7fff001feddd = t679;
    *(uint8_t*)0x7fff001feddc = t680;
    *(uint8_t*)0x7fff001feddb = t681;
    *(uint8_t*)0x7fff001fedda = t682;
    *(uint8_t*)0x7fff001fedd9 = t683;
    *(uint64_t*)0x7fff001fedd8 = v15243;

    // 0x1422207eb: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v15287;

    // 0x1422207f7: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v15151;

    // 0x142220804: mov dword ptr [rbp - 0x124], ecx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint32_t*)0x7fff001fed0c = 0x0;

    // 0x14222080a: and eax, r15d
    *(bytes<0>*)<sym> = t684;

    // 0x14222080f: and ecx, 0x7fffc360
    *(bytes<0>*)<sym> = t685;

    // 0x142220815: add ecx, ecx
    *(bytes<0>*)<sym> = t686;

    // 0x142220817: neg ecx
    *(bytes<0>*)<sym> = t687;

    // 0x142220819: lea edi, [rdx + rcx]
    *(bytes<0>*)<sym> = t688;

    // 0x14222081c: add edi, 0xc360
    *(bytes<0>*)<sym> = t689;

    // 0x142220822: lea ecx, [rdx + 0xc360]
    *(bytes<0>*)<sym> = t690;

    // 0x142220828: and edx, r15d
    *(bytes<0>*)<sym> = t684;

    // 0x14222082b: and ecx, r15d
    *(bytes<0>*)<sym> = t691;

    // 0x142220837: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v15402;

    // 0x142220841: shr esi, 0x11
    *(bytes<0>*)<sym> = t692;

    // 0x142220847: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t693;
    *(uint8_t*)0x7fff001fedbe = t694;
    *(uint8_t*)0x7fff001fedbd = t695;
    *(uint8_t*)0x7fff001fedbc = t696;
    *(uint8_t*)0x7fff001fedbb = t697;
    *(uint8_t*)0x7fff001fedba = t698;
    *(uint8_t*)0x7fff001fedb9 = t699;
    *(uint64_t*)0x7fff001fedb8 = v15425;

    // 0x142220851: mov dword ptr [rbp - 0x128], esi
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed08 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x14222085a: shr r8d, 0x10
    *(bytes<0>*)<sym> = t700;

    // 0x14222085e: mov dword ptr [rbp - 0x138], r8d
    *(uint8_t*)0x7fff001fecfb = t701;
    *(uint8_t*)0x7fff001fecfa = t702;
    *(uint8_t*)0x7fff001fecf9 = t703;
    *(uint32_t*)0x7fff001fecf8 = v15463;

    // 0x142220868: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222086e: cmp eax, r9d
    *(bytes<0>*)<sym> = v15333;

    // 0x142220878: sub r9d, esi
    *(bytes<0>*)<sym> = t704;

    // 0x14222087e: and eax, 0x166f
    *(bytes<0>*)<sym> = t705;

    // 0x142220883: and edi, r15d
    *(bytes<0>*)<sym> = t706;

    // 0x142220886: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = t707;
    *(uint8_t*)0x7fff001fec4e = t708;
    *(uint8_t*)0x7fff001fec4d = t709;
    *(uint8_t*)0x7fff001fec4c = t710;
    *(uint8_t*)0x7fff001fec4b = t711;
    *(uint8_t*)0x7fff001fec4a = t712;
    *(uint8_t*)0x7fff001fec49 = t713;
    *(uint64_t*)0x7fff001fec48 = v15539;

    // 0x14222088f: cmp edi, ecx
    *(bytes<0>*)<sym> = t714;

    // 0x142220895: cmp ecx, edx
    *(bytes<0>*)<sym> = t715;

    // 0x142220897: lea eax, [rsi + rax*2]
    *(bytes<0>*)<sym> = t716;

    // 0x14222089f: sub r9d, eax
    *(bytes<0>*)<sym> = t717;

    // 0x1422208a2: shl r9d, 0x11
    *(bytes<0>*)<sym> = t718;

    // 0x1422208a6: mov qword ptr [rbp - 0x1e0], r9
    *(uint8_t*)0x7fff001fec57 = t719;
    *(uint8_t*)0x7fff001fec56 = t720;
    *(uint8_t*)0x7fff001fec55 = t721;
    *(uint8_t*)0x7fff001fec54 = t722;
    *(uint8_t*)0x7fff001fec53 = t723;
    *(uint8_t*)0x7fff001fec52 = t724;
    *(uint8_t*)0x7fff001fec51 = t725;
    *(uint64_t*)0x7fff001fec50 = v15603;

    // 0x1422208c7: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf68ac8f379c63d0b;

    // 0x1422208ca: setb byte ptr [rbp - 0x11]
    *(uint8_t*)0x7fff001fee1f = 0x1;

    // 0x1422208da: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf68ac8f379c63d0c;

    // 0x1422208e3: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v15663;

    // 0x142220917: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbaaf938c00b5e758;

    // 0x142220920: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v15726;

    // 0x14222095b: cmp edi, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x1c;

    // 0x14222097b: cmp r14d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422209dc: mov qword ptr [rbp - 0x1f0], r9
    *(uint8_t*)0x7fff001fec47 = 0x74;
    *(uint8_t*)0x7fff001fec46 = 0x8f;
    *(uint8_t*)0x7fff001fec45 = 0x7c;
    *(uint8_t*)0x7fff001fec44 = 0x2f;
    *(uint8_t*)0x7fff001fec43 = 0x38;
    *(uint8_t*)0x7fff001fec42 = 0x4a;
    *(uint8_t*)0x7fff001fec41 = 0xfc;
    *(uint64_t*)0x7fff001fec40 = v15969;

    // 0x142220a6e: cmp r14, rdi
    *(bytes<0>*)<sym> = v16137;

    // 0x142220a78: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220a8c: mov qword ptr [rbp - 0x218], r13
    *(uint8_t*)0x7fff001fec1f = 0x7;
    *(uint8_t*)0x7fff001fec1e = 0x4e;
    *(uint8_t*)0x7fff001fec1d = 0xd7;
    *(uint8_t*)0x7fff001fec1c = 0x7e;
    *(uint8_t*)0x7fff001fec1b = 0xd1;
    *(uint8_t*)0x7fff001fec1a = 0x9d;
    *(uint8_t*)0x7fff001fec19 = 0x35;
    *(uint64_t*)0x7fff001fec18 = v16212;

    // 0x142220aec: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x1;
    *(uint8_t*)0x7fff001fec63 = 0x40;
    *(uint8_t*)0x7fff001fec62 = 0x4;
    *(uint8_t*)0x7fff001fec61 = 0xea;
    *(uint64_t*)0x7fff001fec60 = v16319;

    // 0x142220afc: cmp edx, 0x24
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220b0f: test r15d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220b3c: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v16440;

    // 0x142220b7b: mov dword ptr [rbp - 0x120], edi
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint8_t*)0x7fff001fed10 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x142220b9a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v16554;

    // 0x142220ba5: mov dword ptr [rbp - 0x11c], edi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x142220bb0: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v16592;

    // 0x142220bf4: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v16695;

    // 0x142220c0f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v16756;

    // 0x142220c26: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v16809;

    // 0x142220c40: mov dword ptr [rbp - 0x70], edx
    *(uint8_t*)0x7fff001fedc3 = t681;
    *(uint8_t*)0x7fff001fedc2 = t682;
    *(uint8_t*)0x7fff001fedc1 = t683;
    *(uint32_t*)0x7fff001fedc0 = v15242;

    // 0x142220cd8: shr esi, 0x1d
    *(bytes<0>*)<sym> = t726;

    // 0x142220cf9: mov eax, edx
    *(bytes<0>*)<sym> = t727;

    // 0x142220d03: mov eax, edx
    *(bytes<0>*)<sym> = t728;

    // 0x142220d14: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v17292;

    // 0x142220d2b: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v17320;

    // 0x142220d50: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v17370;

    // 0x142220d65: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v17406;

    // 0x142220d69: and dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x142220d75: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v17438;

    // 0x142220d79: and r14d, eax
    *(bytes<0>*)<sym> = t684;

    // 0x142220d7c: mov dword ptr [rbp - 0x7c], r14d
    *(uint8_t*)0x7fff001fedb7 = t729;
    *(uint8_t*)0x7fff001fedb6 = t730;
    *(uint8_t*)0x7fff001fedb5 = t731;
    *(uint8_t*)0x7fff001fedb4 = t732;
    *(uint32_t*)0x7fff001fedb4 = v17456;

    // 0x142220d80: and dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = t733;
    *(uint8_t*)0x7fff001fedc2 = t734;
    *(uint8_t*)0x7fff001fedc1 = t735;
    *(uint32_t*)0x7fff001fedc0 = t684;

    // 0x142220d83: and r12d, eax
    *(bytes<0>*)<sym> = t684;

    // 0x142220d86: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = t736;
    *(uint8_t*)0x7fff001fedde = t737;
    *(uint8_t*)0x7fff001feddd = t738;
    *(uint8_t*)0x7fff001feddc = t739;
    *(uint8_t*)0x7fff001feddb = t740;
    *(uint8_t*)0x7fff001fedda = t741;
    *(uint8_t*)0x7fff001fedd9 = t742;
    *(uint64_t*)0x7fff001fedd8 = v17484;

    // 0x142220d8d: and ecx, eax
    *(bytes<0>*)<sym> = t684;

    // 0x142220d8f: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = t743;
    *(uint8_t*)0x7fff001fed9a = t744;
    *(uint8_t*)0x7fff001fed99 = t745;
    *(uint32_t*)0x7fff001fed98 = v17504;

    // 0x142220d9a: lea eax, [rdx + 0xb]
    *(bytes<0>*)<sym> = t746;

    // 0x142220da5: cmp dl, 0x1f
    *(bytes<0>*)<sym> = t747;

    // 0x142220dab: cmp dl, al
    *(bytes<0>*)<sym> = t748;

    // 0x142220dc0: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t749;
    *(uint8_t*)0x7fff001fed56 = t750;
    *(uint8_t*)0x7fff001fed55 = t751;
    *(uint8_t*)0x7fff001fed54 = t752;
    *(uint8_t*)0x7fff001fed53 = t681;
    *(uint8_t*)0x7fff001fed52 = t682;
    *(uint8_t*)0x7fff001fed51 = t683;
    *(uint64_t*)0x7fff001fed50 = v16887;

    // 0x142220dca: and eax, ecx
    *(bytes<0>*)<sym> = t753;

    // 0x142220dcc: add eax, eax
    *(bytes<0>*)<sym> = t754;

    // 0x142220dd3: add ecx, r10d
    *(bytes<0>*)<sym> = t755;

    // 0x142220dd8: sub ecx, eax
    *(bytes<0>*)<sym> = t756;

    // 0x142220dda: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t757;
    *(uint8_t*)0x7fff001fed4e = t758;
    *(uint8_t*)0x7fff001fed4d = t759;
    *(uint8_t*)0x7fff001fed4c = t760;
    *(uint8_t*)0x7fff001fed4b = t761;
    *(uint8_t*)0x7fff001fed4a = t762;
    *(uint8_t*)0x7fff001fed49 = t763;
    *(uint64_t*)0x7fff001fed48 = v17636;

    // 0x142220ded: and edx, ebx
    *(bytes<0>*)<sym> = t764;

    // 0x142220def: mov dword ptr [rbp - 0x84], edx
    *(uint8_t*)0x7fff001fedaf = t765;
    *(uint8_t*)0x7fff001fedae = t766;
    *(uint8_t*)0x7fff001fedad = t767;
    *(uint8_t*)0x7fff001fedac = t768;
    *(uint32_t*)0x7fff001fedac = v17671;

    // 0x142220e0b: cmp dword ptr [rbp - 0x80], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220e12: mov dword ptr [rbp - 0x80], r9d
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x142220e51: cmp dword ptr [rbp - 0x12c], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220e62: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220e72: cmp dword ptr [rbp - 0x124], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220e80: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220eb5: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t769;
    *(uint8_t*)0x7fff001fedbe = t770;
    *(uint8_t*)0x7fff001fedbd = t771;
    *(uint8_t*)0x7fff001fedbc = t772;
    *(uint8_t*)0x7fff001fedbb = t697;
    *(uint8_t*)0x7fff001fedba = t698;
    *(uint8_t*)0x7fff001fedb9 = t699;
    *(uint64_t*)0x7fff001fedb8 = v17944;

    // 0x142220ebb: cmp dword ptr [rbp - 0x130], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220ec5: mov dword ptr [rbp - 0xf8], ebx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x142220ecd: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220ed3: mov dword ptr [rbp - 0x20], ebx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x142220eee: mov dword ptr [rbp - 0x88], ebx
    *(uint8_t*)0x7fff001fedab = 0xa6;
    *(uint8_t*)0x7fff001fedaa = 0xfe;
    *(uint8_t*)0x7fff001feda9 = 0xe7;
    *(uint32_t*)0x7fff001feda8 = 0xa6fee772;

    // 0x142220f08: mov dword ptr [rbp - 0xf0], edi
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x142220f2f: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220f36: mov dword ptr [rbp - 0x90], esi
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x142220f3e: cmp edi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142220f88: cmp r11d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t773;

    // 0x142220f90: mov dword ptr [rbp - 0x40], r8d
    *(uint32_t*)0x7fff001fedf0 = t774;

    // 0x142220f97: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222100a: cmp edi, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t775;

    // 0x14222105f: mov eax, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t774;

    // 0x142221062: add r10d, eax
    *(bytes<0>*)<sym> = t776;

    // 0x14222106e: cmp ebx, dword ptr [rbp - 0x148]
    *(bytes<0>*)<sym> = v17456;

    // 0x14222108a: add edx, eax
    *(bytes<0>*)<sym> = t776;

    // 0x142221091: sub r10d, r8d
    *(bytes<0>*)<sym> = t777;

    // 0x142221094: sub edx, r8d
    *(bytes<0>*)<sym> = t778;

    // 0x14222109b: shr ecx, 0x10
    *(bytes<0>*)<sym> = t779;

    // 0x1422210a0: lea ecx, [rcx + rdx*2]
    *(bytes<0>*)<sym> = t780;

    // 0x1422210b1: shr edx, 0x10
    *(bytes<0>*)<sym> = t781;

    // 0x1422210b4: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422210bd: sub r10d, ecx
    *(bytes<0>*)<sym> = t782;

    // 0x1422210c0: lea esi, [rdx + r10*2]
    *(bytes<0>*)<sym> = t783;

    // 0x1422210cb: and eax, edx
    *(bytes<0>*)<sym> = t784;

    // 0x1422210d9: and ecx, ebx
    *(bytes<0>*)<sym> = t785;

    // 0x1422210e1: cmp ebx, ecx
    *(bytes<0>*)<sym> = t786;

    // 0x1422210ea: cmp ebx, r9d
    *(bytes<0>*)<sym> = t787;

    // 0x1422210f4: sub ecx, eax
    *(bytes<0>*)<sym> = t788;

    // 0x1422210f6: shl ecx, 0x11
    *(bytes<0>*)<sym> = t789;

    // 0x1422210f9: add r8d, ecx
    *(bytes<0>*)<sym> = t790;

    // 0x1422210fc: add r8d, 0xa3c60000
    *(bytes<0>*)<sym> = t791;

    // 0x142221109: shr r8d, cl
    *(bytes<0>*)<sym> = t792;

    // 0x142221113: lea ecx, [r8 + rax]
    *(bytes<0>*)<sym> = t793;

    // 0x142221117: and eax, r8d
    *(bytes<0>*)<sym> = t794;

    // 0x14222111a: add eax, eax
    *(bytes<0>*)<sym> = t795;

    // 0x14222111e: sub ecx, eax
    *(bytes<0>*)<sym> = t796;

    // 0x142221123: shr eax, 0x11
    *(bytes<0>*)<sym> = t797;

    // 0x142221126: add eax, r10d
    *(bytes<0>*)<sym> = t798;

    // 0x14222112c: shr r8d, 0x10
    *(bytes<0>*)<sym> = t799;

    // 0x142221130: and r8d, esi
    *(bytes<0>*)<sym> = t800;

    // 0x142221133: sub eax, r8d
    *(bytes<0>*)<sym> = t801;

    // 0x14222113c: and ebx, r9d
    *(bytes<0>*)<sym> = t802;

    // 0x14222113f: and edi, r9d
    *(bytes<0>*)<sym> = t803;

    // 0x142221148: and r11d, ecx
    *(bytes<0>*)<sym> = t804;

    // 0x14222114d: and esi, r9d
    *(bytes<0>*)<sym> = t805;

    // 0x142221150: add r11d, r11d
    *(bytes<0>*)<sym> = t806;

    // 0x142221159: lea r8d, [rcx + r10]
    *(bytes<0>*)<sym> = t807;

    // 0x14222115d: and r8d, r9d
    *(bytes<0>*)<sym> = t808;

    // 0x142221166: neg r11d
    *(bytes<0>*)<sym> = t809;

    // 0x142221169: cmp edi, ebx
    *(bytes<0>*)<sym> = t810;

    // 0x142221172: shr r9d, 0x10
    *(bytes<0>*)<sym> = t811;

    // 0x142221176: cmp edi, esi
    *(bytes<0>*)<sym> = t812;

    // 0x14222117c: add ecx, r11d
    *(bytes<0>*)<sym> = t813;

    // 0x14222117f: add ecx, 0x1e657
    *(bytes<0>*)<sym> = t814;

    // 0x142221185: lea esi, [r9 + rax*2]
    *(bytes<0>*)<sym> = t815;

    // 0x142221189: and esi, edx
    *(bytes<0>*)<sym> = t816;

    // 0x14222118b: and ecx, r14d
    *(bytes<0>*)<sym> = t817;

    // 0x14222118e: cmp r8d, ecx
    *(bytes<0>*)<sym> = t818;

    // 0x142221195: cmp r8d, r10d
    *(bytes<0>*)<sym> = t819;

    // 0x14222119c: sub eax, esi
    *(bytes<0>*)<sym> = t820;

    // 0x14222119e: add eax, 0x51e3
    *(bytes<0>*)<sym> = t821;

    // 0x1422211a5: shl edi, 0x11
    *(bytes<0>*)<sym> = t822;

    // 0x1422211a8: or edi, ecx
    *(bytes<0>*)<sym> = t823;

    // 0x1422211b2: and r14d, ecx
    *(bytes<0>*)<sym> = t824;

    // 0x1422211ba: and edi, ecx
    *(bytes<0>*)<sym> = t825;

    // 0x1422211bc: imul ebx, edi, 0x1bae
    *(bytes<0>*)<sym> = t826;

    // 0x1422211c4: shl edx, 0xf
    *(bytes<0>*)<sym> = t827;

    // 0x1422211c7: shr r14d, 0xf
    *(bytes<0>*)<sym> = t828;

    // 0x1422211cb: imul r9d, r14d, 0x3307
    *(bytes<0>*)<sym> = t829;

    // 0x1422211d5: shl esi, 0xf
    *(bytes<0>*)<sym> = t830;

    // 0x1422211d8: imul r15d, edi, 0x3307
    *(bytes<0>*)<sym> = t831;

    // 0x1422211df: add esi, r15d
    *(bytes<0>*)<sym> = t832;

    // 0x1422211e2: lea r11d, [rsi + rdx]
    *(bytes<0>*)<sym> = t833;

    // 0x1422211e6: add edx, esi
    *(bytes<0>*)<sym> = t834;

    // 0x1422211e8: add edx, 0x12b05
    *(bytes<0>*)<sym> = t835;

    // 0x1422211ee: mov dword ptr [rbp - 8], edx
    *(uint8_t*)0x7fff001fee2b = t836;
    *(uint8_t*)0x7fff001fee2a = t837;
    *(uint8_t*)0x7fff001fee29 = t838;
    *(uint32_t*)0x7fff001fee28 = v19325;

    // 0x1422211f9: and r12d, ecx
    *(bytes<0>*)<sym> = t839;

    // 0x1422211ff: and r13d, ecx
    *(bytes<0>*)<sym> = t840;

    // 0x142221207: and r11d, ecx
    *(bytes<0>*)<sym> = t841;

    // 0x14222120d: and r8d, ecx
    *(bytes<0>*)<sym> = t842;

    // 0x142221213: shr r10d, 0xc
    *(bytes<0>*)<sym> = t843;

    // 0x14222121a: shr esi, 0x11
    *(bytes<0>*)<sym> = t844;

    // 0x14222121d: imul r14d, r14d, 0x1bae
    *(bytes<0>*)<sym> = t845;

    // 0x142221224: shr eax, 0xd
    *(bytes<0>*)<sym> = t846;

    // 0x142221227: and eax, 3
    *(bytes<0>*)<sym> = t847;

    // 0x14222122a: imul eax, eax, 0x3307
    *(bytes<0>*)<sym> = t848;

    // 0x142221230: shr ebx, 0xf
    *(bytes<0>*)<sym> = t849;

    // 0x142221233: shr r9d, 0xf
    *(bytes<0>*)<sym> = t850;

    // 0x142221239: cmp r15d, r12d
    *(bytes<0>*)<sym> = t851;

    // 0x142221242: cmp r12d, r13d
    *(bytes<0>*)<sym> = t852;

    // 0x14222126c: add eax, edi
    *(bytes<0>*)<sym> = t853;

    // 0x14222126e: add eax, r14d
    *(bytes<0>*)<sym> = t854;

    // 0x142221271: add eax, ebx
    *(bytes<0>*)<sym> = t855;

    // 0x142221273: add eax, r9d
    *(bytes<0>*)<sym> = t856;

    // 0x142221276: add eax, ecx
    *(bytes<0>*)<sym> = t857;

    // 0x142221278: add eax, r15d
    *(bytes<0>*)<sym> = t858;

    // 0x14222127b: shl eax, 0xd
    *(bytes<0>*)<sym> = t859;

    // 0x14222127e: cmp r8d, r11d
    *(bytes<0>*)<sym> = t860;

    // 0x142221285: add esi, eax
    *(bytes<0>*)<sym> = t861;

    // 0x14222128c: lea eax, [rsi + rdi]
    *(bytes<0>*)<sym> = t862;

    // 0x142221291: shl eax, 5
    *(bytes<0>*)<sym> = t863;

    // 0x142221294: or eax, r10d
    *(bytes<0>*)<sym> = t864;

    // 0x14222129d: and ebx, r11d
    *(bytes<0>*)<sym> = t865;

    // 0x1422212a0: shr r8d, 0x10
    *(bytes<0>*)<sym> = t866;

    // 0x1422212a4: lea ecx, [r8 + rsi*2]
    *(bytes<0>*)<sym> = t867;

    // 0x1422212a8: add ecx, 0xc656
    *(bytes<0>*)<sym> = t868;

    // 0x1422212b1: shr ebx, 0xb
    *(bytes<0>*)<sym> = t869;

    // 0x1422212b4: and ebx, ecx
    *(bytes<0>*)<sym> = t870;

    // 0x1422212bb: and ecx, edx
    *(bytes<0>*)<sym> = t871;

    // 0x1422212c0: add eax, edx
    *(bytes<0>*)<sym> = t872;

    // 0x1422212c2: add ecx, ecx
    *(bytes<0>*)<sym> = t873;

    // 0x1422212c6: sub eax, ecx
    *(bytes<0>*)<sym> = t874;

    // 0x1422212cd: and r10d, ecx
    *(bytes<0>*)<sym> = t875;

    // 0x1422212d0: shr r8d, 0xc
    *(bytes<0>*)<sym> = t876;

    // 0x1422212d4: and edx, ecx
    *(bytes<0>*)<sym> = t877;

    // 0x1422212d9: and r9d, ecx
    *(bytes<0>*)<sym> = t878;

    // 0x1422212dc: cmp edx, r9d
    *(bytes<0>*)<sym> = t879;

    // 0x1422212e3: cmp edx, r10d
    *(bytes<0>*)<sym> = t880;

    // 0x1422212fb: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = 0x80c77c3a;

    // 0x142221302: sub r8d, ebx
    *(bytes<0>*)<sym> = t881;

    // 0x142221314: shl esi, 9
    *(bytes<0>*)<sym> = t882;

    // 0x14222131a: or ecx, esi
    *(bytes<0>*)<sym> = t883;

    // 0x14222131e: shl esi, 8
    *(bytes<0>*)<sym> = t884;

    // 0x142221321: add esi, r8d
    *(bytes<0>*)<sym> = t885;

    // 0x142221324: shr r9d, 0x10
    *(bytes<0>*)<sym> = t886;

    // 0x142221328: lea ebx, [r9 + r8*2]
    *(bytes<0>*)<sym> = t887;

    // 0x14222132c: add ebx, 0x4656
    *(bytes<0>*)<sym> = t888;

    // 0x142221332: and ebx, ecx
    *(bytes<0>*)<sym> = t889;

    // 0x142221334: sub esi, ebx
    *(bytes<0>*)<sym> = t890;

    // 0x142221338: add ecx, edi
    *(bytes<0>*)<sym> = t891;

    // 0x14222133a: shr ecx, 0xa
    *(bytes<0>*)<sym> = t892;

    // 0x14222133d: and ecx, 0x1f
    *(bytes<0>*)<sym> = t893;

    // 0x142221342: and edi, eax
    *(bytes<0>*)<sym> = t894;

    // 0x142221344: add edi, edi
    *(bytes<0>*)<sym> = t895;

    // 0x142221346: add eax, ecx
    *(bytes<0>*)<sym> = t896;

    // 0x14222134a: sub eax, edi
    *(bytes<0>*)<sym> = t897;

    // 0x142221351: and ebx, edx
    *(bytes<0>*)<sym> = t898;

    // 0x142221353: cmp ebx, ecx
    *(bytes<0>*)<sym> = t899;

    // 0x14222135a: and eax, edx
    *(bytes<0>*)<sym> = t900;

    // 0x142221362: cmp ebx, eax
    *(bytes<0>*)<sym> = t901;

    // 0x142221368: mov ecx, esi
    *(bytes<0>*)<sym> = t902;

    // 0x14222136a: shl ecx, 0x11
    *(bytes<0>*)<sym> = t903;

    // 0x14222136d: or ecx, eax
    *(bytes<0>*)<sym> = t904;

    // 0x142221374: and eax, ecx
    *(bytes<0>*)<sym> = t905;

    // 0x142221376: and ecx, r11d
    *(bytes<0>*)<sym> = t906;

    // 0x142221379: shr eax, 0xf
    *(bytes<0>*)<sym> = t907;

    // 0x14222137c: mov dword ptr [rbp - 0x30], eax
    *(uint8_t*)0x7fff001fee03 = t908;
    *(uint8_t*)0x7fff001fee02 = t909;
    *(uint8_t*)0x7fff001fee01 = t910;
    *(uint32_t*)0x7fff001fee00 = v20035;

    // 0x14222137f: imul edi, eax, 0x10ad
    *(bytes<0>*)<sym> = t911;

    // 0x142221388: shl r11d, 0xf
    *(bytes<0>*)<sym> = t912;

    // 0x14222138c: imul eax, ecx, 0x10ad
    *(bytes<0>*)<sym> = t913;

    // 0x142221392: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = t914;
    *(uint8_t*)0x7fff001fee22 = t915;
    *(uint8_t*)0x7fff001fee21 = t916;
    *(uint32_t*)0x7fff001fee20 = v20065;

    // 0x142221395: add r11d, eax
    *(bytes<0>*)<sym> = t917;

    // 0x1422213a0: and ebx, eax
    *(bytes<0>*)<sym> = t918;

    // 0x1422213a2: imul r10d, ecx, 0x4842
    *(bytes<0>*)<sym> = t919;

    // 0x1422213ac: shl r14d, 0xf
    *(bytes<0>*)<sym> = t920;

    // 0x1422213b0: lea edx, [r11 + r14]
    *(bytes<0>*)<sym> = t921;

    // 0x1422213b4: and eax, edx
    *(bytes<0>*)<sym> = t922;

    // 0x1422213b6: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = t923;
    *(uint8_t*)0x7fff001fedd2 = t924;
    *(uint8_t*)0x7fff001fedd1 = t925;
    *(uint32_t*)0x7fff001fedd0 = v20116;

    // 0x1422213be: add edx, eax
    *(bytes<0>*)<sym> = t926;

    // 0x1422213c6: lea r15d, [rdx + 8]
    *(bytes<0>*)<sym> = t927;

    // 0x1422213d2: and eax, r8d
    *(bytes<0>*)<sym> = t928;

    // 0x1422213d8: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t929;
    *(uint8_t*)0x7fff001fedde = t930;
    *(uint8_t*)0x7fff001feddd = t931;
    *(uint8_t*)0x7fff001feddc = t932;
    *(uint8_t*)0x7fff001feddb = t933;
    *(uint8_t*)0x7fff001fedda = t934;
    *(uint8_t*)0x7fff001fedd9 = t935;
    *(uint64_t*)0x7fff001fedd8 = v20175;

    // 0x1422213f1: cmp cl, r12b
    *(bytes<0>*)<sym> = t936;

    // 0x14222140b: cmp cl, r15b
    *(bytes<0>*)<sym> = t937;

    // 0x142221412: add r14d, r11d
    *(bytes<0>*)<sym> = t938;

    // 0x142221415: add r14d, 0x9adf
    *(bytes<0>*)<sym> = t939;

    // 0x142221451: imul ecx, dword ptr [rbp - 0x30], 0x4842
    *(bytes<0>*)<sym> = t940;

    // 0x142221458: shr esi, 0xd
    *(bytes<0>*)<sym> = t941;

    // 0x14222145b: and esi, 3
    *(bytes<0>*)<sym> = t942;

    // 0x14222145e: imul esi, esi, 0x10ad
    *(bytes<0>*)<sym> = t943;

    // 0x142221464: add esi, ecx
    *(bytes<0>*)<sym> = t944;

    // 0x142221466: shr r10d, 0xf
    *(bytes<0>*)<sym> = t945;

    // 0x14222146a: add r10d, esi
    *(bytes<0>*)<sym> = t946;

    // 0x14222146d: shr edi, 0xf
    *(bytes<0>*)<sym> = t947;

    // 0x142221470: add edi, r10d
    *(bytes<0>*)<sym> = t948;

    // 0x14222147b: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v20414;

    // 0x142221488: and ecx, r9d
    *(bytes<0>*)<sym> = t949;

    // 0x14222148b: and edx, 8
    *(bytes<0>*)<sym> = t950;

    // 0x14222148e: add edx, edx
    *(bytes<0>*)<sym> = t951;

    // 0x142221490: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t952;
    *(uint8_t*)0x7fff001fedbe = t953;
    *(uint8_t*)0x7fff001fedbd = t954;
    *(uint8_t*)0x7fff001fedbc = t955;
    *(uint8_t*)0x7fff001fedbb = t956;
    *(uint8_t*)0x7fff001fedba = t957;
    *(uint8_t*)0x7fff001fedb9 = t958;
    *(uint64_t*)0x7fff001fedb8 = v20450;

    // 0x142221494: sub r14d, edx
    *(bytes<0>*)<sym> = t959;

    // 0x14222149c: shr esi, 0x11
    *(bytes<0>*)<sym> = t960;

    // 0x1422214a2: cmp dword ptr [rbp - 0x10], ebx
    *(bytes<0>*)<sym> = t961;

    // 0x1422214a9: add r10d, edi
    *(bytes<0>*)<sym> = t962;

    // 0x1422214ae: cmp ebx, eax
    *(bytes<0>*)<sym> = t963;

    // 0x1422214c1: add eax, edi
    *(bytes<0>*)<sym> = t964;

    // 0x1422214c3: add eax, 0x2cde0000
    *(bytes<0>*)<sym> = t965;

    // 0x1422214c8: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = t966;
    *(uint8_t*)0x7fff001fee22 = t967;
    *(uint8_t*)0x7fff001fee21 = t968;
    *(uint32_t*)0x7fff001fee20 = v20546;

    // 0x1422214cb: add edx, r10d
    *(bytes<0>*)<sym> = t969;

    // 0x1422214ce: shl edx, 0xd
    *(bytes<0>*)<sym> = t970;

    // 0x1422214d1: or edx, esi
    *(bytes<0>*)<sym> = t971;

    // 0x1422214d8: cmp r8d, eax
    *(bytes<0>*)<sym> = t972;

    // 0x1422214df: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t973;
    *(uint8_t*)0x7fff001fede6 = t974;
    *(uint8_t*)0x7fff001fede5 = t975;
    *(uint8_t*)0x7fff001fede4 = t976;
    *(uint8_t*)0x7fff001fede3 = t977;
    *(uint8_t*)0x7fff001fede2 = t978;
    *(uint8_t*)0x7fff001fede1 = t979;
    *(uint64_t*)0x7fff001fede0 = v20597;

    // 0x1422214e3: cmp ecx, 8
    *(bytes<0>*)<sym> = t980;

    // 0x1422214e6: mov esi, edx
    *(bytes<0>*)<sym> = t981;

    // 0x1422214ed: and r14d, r9d
    *(bytes<0>*)<sym> = t982;

    // 0x1422214f0: cmp ecx, r14d
    *(bytes<0>*)<sym> = t983;

    // 0x1422214f7: shl esi, 0x11
    *(bytes<0>*)<sym> = t984;

    // 0x1422214fa: or esi, r14d
    *(bytes<0>*)<sym> = t985;

    // 0x1422215af: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v20861;

    // 0x1422215c5: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = 0xae;
    *(uint8_t*)0x7fff001fedfa = 0xcf;
    *(uint8_t*)0x7fff001fedf9 = 0xea;
    *(uint32_t*)0x7fff001fedf8 = 0xaecfea09;

    // 0x1422215cb: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xe4;
    *(uint8_t*)0x7fff001fee16 = 0x3c;
    *(uint8_t*)0x7fff001fee15 = 0x88;
    *(uint8_t*)0x7fff001fee14 = 0x7;
    *(uint8_t*)0x7fff001fee13 = 0x51;
    *(uint8_t*)0x7fff001fee12 = 0xb8;
    *(uint8_t*)0x7fff001fee11 = 0xf4;
    *(uint64_t*)0x7fff001fee10 = v20902;

    // 0x1422215f1: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v20953;

    // 0x142221628: mov dword ptr [rax + rcx], edx
    *(uint8_t*)0x7fff001fee0b = t966;
    *(uint8_t*)0x7fff001fee0a = t967;
    *(uint8_t*)0x7fff001fee09 = t968;
    *(uint32_t*)0x7fff001fee08 = v20546;

    // 0x142221647: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v21053;

    // 0x142221693: mov qword ptr [rcx + rax], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x4;
    *(uint8_t*)0x7fff001ff009 = 0xea;
    *(uint64_t*)0x7fff001ff008 = v21126;

    // 0x1422216ad: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x46414ab394670ab5;

    // 0x1422216b3: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v21174;

    // 0x1422216c7: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v21191;

    // 0x142221762: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t986;
    *(uint8_t*)0x7fff001fed76 = t987;
    *(uint8_t*)0x7fff001fed75 = t988;
    *(uint8_t*)0x7fff001fed74 = t989;
    *(uint8_t*)0x7fff001fed73 = t990;
    *(uint8_t*)0x7fff001fed72 = t991;
    *(uint8_t*)0x7fff001fed71 = t992;
    *(uint64_t*)0x7fff001fed70 = v21364;

    // 0x142221780: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t993;
    *(uint8_t*)0x7fff001fed9e = t994;
    *(uint8_t*)0x7fff001fed9d = t995;
    *(uint8_t*)0x7fff001fed9c = t996;
    *(uint8_t*)0x7fff001fed9b = t997;
    *(uint8_t*)0x7fff001fed9a = t998;
    *(uint8_t*)0x7fff001fed99 = t999;
    *(uint64_t*)0x7fff001fed98 = v21404;

    // 0x142221797: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v21430;

    // 0x1422217ea: mov dword ptr [rdx + rcx], esi
    *(uint8_t*)0x7fff001fee0b = t1000;
    *(uint8_t*)0x7fff001fee0a = t1001;
    *(uint8_t*)0x7fff001fee09 = t1002;
    *(uint32_t*)0x7fff001fee08 = v20667;

    // 0x142221806: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t1003;
    *(uint8_t*)0x7fff001feda6 = t1004;
    *(uint8_t*)0x7fff001feda5 = t1005;
    *(uint8_t*)0x7fff001feda4 = t1006;
    *(uint8_t*)0x7fff001feda3 = t1007;
    *(uint8_t*)0x7fff001feda2 = t1008;
    *(uint8_t*)0x7fff001feda1 = t1009;
    *(uint64_t*)0x7fff001feda0 = v21557;

    // 0x14222196e: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v21968;

    // 0x142221987: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v21996;

    // 0x1422219b7: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0xc4;
    *(uint8_t*)0x7fff001fed66 = 0xb5;
    *(uint8_t*)0x7fff001fed65 = 0x3e;
    *(uint8_t*)0x7fff001fed64 = 0xa;
    *(uint8_t*)0x7fff001fed63 = 0x99;
    *(uint8_t*)0x7fff001fed62 = 0xeb;
    *(uint8_t*)0x7fff001fed61 = 0x6c;
    *(uint64_t*)0x7fff001fed60 = v22065;

    // 0x142221a91: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v22313;

    // 0x142221af0: cmp r11, rax
    *(bytes<0>*)<sym> = 0x10620ea418d84c07;

    // 0x142221b30: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x5f;
    *(uint8_t*)0x7fff001fedce = 0x20;
    *(uint8_t*)0x7fff001fedcd = 0xa9;
    *(uint8_t*)0x7fff001fedcc = 0x97;
    *(uint8_t*)0x7fff001fedcb = 0x1c;
    *(uint8_t*)0x7fff001fedca = 0xd1;
    *(uint8_t*)0x7fff001fedc9 = 0x9;
    *(uint64_t*)0x7fff001fedc8 = v22498;

    // 0x142221b6e: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x69;
    *(uint8_t*)0x7fff001fed86 = 0x61;
    *(uint8_t*)0x7fff001fed85 = 0x5c;
    *(uint8_t*)0x7fff001fed84 = 0x39;
    *(uint8_t*)0x7fff001fed83 = 0x7;
    *(uint8_t*)0x7fff001fed82 = 0x85;
    *(uint8_t*)0x7fff001fed81 = 0x9f;
    *(uint64_t*)0x7fff001fed80 = v22590;

    // 0x142221b9f: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v21588;

    // 0x142221bef: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t1010;
    *(uint8_t*)0x7fff001fed1e = t1011;
    *(uint8_t*)0x7fff001fed1d = t1012;
    *(uint8_t*)0x7fff001fed1c = t1013;
    *(uint8_t*)0x7fff001fed1b = t1014;
    *(uint8_t*)0x7fff001fed1a = t1015;
    *(uint8_t*)0x7fff001fed19 = t1016;
    *(uint64_t*)0x7fff001fed18 = v22740;

    // 0x142221c4c: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v22818;

    // 0x142221c66: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t1017;
    *(uint8_t*)0x7fff001fed8e = t1018;
    *(uint8_t*)0x7fff001fed8d = t1019;
    *(uint8_t*)0x7fff001fed8c = t1020;
    *(uint8_t*)0x7fff001fed8b = t1021;
    *(uint8_t*)0x7fff001fed8a = t1022;
    *(uint8_t*)0x7fff001fed89 = t1023;
    *(uint64_t*)0x7fff001fed88 = v22886;

    // 0x142221ce4: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t1024;
    *(uint8_t*)0x7fff001fed5e = t1025;
    *(uint8_t*)0x7fff001fed5d = t1026;
    *(uint8_t*)0x7fff001fed5c = t1027;
    *(uint8_t*)0x7fff001fed5b = t1028;
    *(uint8_t*)0x7fff001fed5a = t1029;
    *(uint8_t*)0x7fff001fed59 = t1030;
    *(uint64_t*)0x7fff001fed58 = v22997;

    // 0x142221d11: movzx r12d, al
    *(bytes<0>*)<sym> = t1031;
    *(bytes<0>*)<sym> = t1032;

    // 0x142221ed4: lea edx, [rax + 0x27b9]
    *(bytes<0>*)<sym> = t1033;

    // 0x142221edc: shl eax, 0x11
    *(bytes<0>*)<sym> = t1034;

    // 0x142221ee3: lea r11d, [rax + rcx]
    *(bytes<0>*)<sym> = t1035;

    // 0x142221ee7: add r11d, 8
    *(bytes<0>*)<sym> = t1036;

    // 0x142221eee: sub eax, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t1037;

    // 0x142221ef6: and eax, ecx
    *(bytes<0>*)<sym> = t1038;

    // 0x142221ef8: and r11d, ecx
    *(bytes<0>*)<sym> = t1039;

    // 0x142221efe: cmp r11d, 8
    *(bytes<0>*)<sym> = t1040;

    // 0x142221f0a: mov edx, r12d
    *(bytes<0>*)<sym> = t1041;

    // 0x142221f0d: adc edx, 0
    *(bytes<0>*)<sym> = t1042;

    // 0x142221f10: cmp r11d, eax
    *(bytes<0>*)<sym> = t1043;

    // 0x142221f15: sbb ecx, 0
    *(bytes<0>*)<sym> = t1044;

    // 0x142221f24: mov dword ptr [rsi + r13], r11d
    *(uint8_t*)0x7fff001fee0b = 0xae;
    *(uint8_t*)0x7fff001fee0a = 0xcf;
    *(uint8_t*)0x7fff001fee09 = 0xea;
    *(uint32_t*)0x7fff001fee08 = 0xaecfea09;

    // 0x142221f32: test edx, edx
    *(bytes<0>*)<sym> = v23561;

    // 0x142221f3b: cmp edx, ecx
    *(bytes<0>*)<sym> = t1045;

    // 0x142221f4b: mov qword ptr [r11], r13
    *(uint8_t*)0x7fff001fee47 = 0x69;
    *(uint8_t*)0x7fff001fee46 = 0x61;
    *(uint8_t*)0x7fff001fee45 = 0x5c;
    *(uint8_t*)0x7fff001fee44 = 0x39;
    *(uint8_t*)0x7fff001fee43 = 0x7;
    *(uint8_t*)0x7fff001fee42 = 0x85;
    *(uint8_t*)0x7fff001fee41 = 0x9f;
    *(uint64_t*)0x7fff001fee40 = v23644;

    // 0x142221f55: mov qword ptr [r11 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t1046;
    *(uint8_t*)0x7fff001fee4e = t1047;
    *(uint8_t*)0x7fff001fee4d = t1048;
    *(uint8_t*)0x7fff001fee4c = t1049;
    *(uint8_t*)0x7fff001fee4b = t1050;
    *(uint8_t*)0x7fff001fee4a = t1051;
    *(uint8_t*)0x7fff001fee49 = t1052;
    *(uint64_t*)0x7fff001fee48 = v23657;

    // 0x142221f60: mov qword ptr [r11 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t1053;
    *(uint8_t*)0x7fff001fee76 = t1054;
    *(uint8_t*)0x7fff001fee75 = t1055;
    *(uint8_t*)0x7fff001fee74 = t1056;
    *(uint8_t*)0x7fff001fee73 = t1057;
    *(uint8_t*)0x7fff001fee72 = t1058;
    *(uint8_t*)0x7fff001fee71 = t1059;
    *(uint64_t*)0x7fff001fee70 = v23670;

    // 0x142221f6b: mov qword ptr [r11 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t1060;
    *(uint8_t*)0x7fff001fef2e = t1061;
    *(uint8_t*)0x7fff001fef2d = t1062;
    *(uint8_t*)0x7fff001fef2c = t1063;
    *(uint8_t*)0x7fff001fef2b = t1064;
    *(uint8_t*)0x7fff001fef2a = t1065;
    *(uint8_t*)0x7fff001fef29 = t1066;
    *(uint64_t*)0x7fff001fef28 = v23683;

    // 0x142221f72: mov qword ptr [r11 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t1067;
    *(uint8_t*)0x7fff001fef36 = t1068;
    *(uint8_t*)0x7fff001fef35 = t1069;
    *(uint8_t*)0x7fff001fef34 = t1070;
    *(uint8_t*)0x7fff001fef33 = t1071;
    *(uint8_t*)0x7fff001fef32 = t1072;
    *(uint8_t*)0x7fff001fef31 = t1073;
    *(uint64_t*)0x7fff001fef30 = v23148;

    // 0x142221f79: mov qword ptr [r11 + 0x100], r15
    *(uint8_t*)0x7fff001fef47 = t1074;
    *(uint8_t*)0x7fff001fef46 = t1075;
    *(uint8_t*)0x7fff001fef45 = t1076;
    *(uint8_t*)0x7fff001fef44 = t1077;
    *(uint8_t*)0x7fff001fef43 = t1078;
    *(uint8_t*)0x7fff001fef42 = t1079;
    *(uint8_t*)0x7fff001fef41 = t1080;
    *(uint64_t*)0x7fff001fef40 = v23213;

    // 0x142221f80: mov qword ptr [r11 + 0x108], r14
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v23376;

    // 0x142221f87: mov qword ptr [r11 + 0x128], rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v23445;

    // 0x142221f8e: mov qword ptr [r11 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t1081;
    *(uint8_t*)0x7fff001fef96 = t1082;
    *(uint8_t*)0x7fff001fef95 = t1083;
    *(uint8_t*)0x7fff001fef94 = t1084;
    *(uint8_t*)0x7fff001fef93 = t1085;
    *(uint8_t*)0x7fff001fef92 = t1086;
    *(uint8_t*)0x7fff001fef91 = t1087;
    *(uint64_t*)0x7fff001fef90 = v23465;

    // 0x142221fa6: movzx ecx, r12b
    *(bytes<0>*)<sym> = t1088;
    *(bytes<0>*)<sym> = t1089;

    // 0x142221fef: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v23842;

    // 0x142222080: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x1f;
    *(uint8_t*)0x7fff001fefde = 0x4f;
    *(uint8_t*)0x7fff001fefdd = 0x7;
    *(uint8_t*)0x7fff001fefdc = 0x3a;
    *(uint8_t*)0x7fff001fefdb = 0xee;
    *(uint8_t*)0x7fff001fefda = 0x4f;
    *(uint8_t*)0x7fff001fefd9 = 0xff;
    *(uint64_t*)0x7fff001fefd8 = v23997;
```
