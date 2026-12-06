# Devirtualized pseudocode — chain driver_1403a56aa

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a56aa` |
| seed | `0x1920ee3d00b7bbc6` |
| insns_emulated | `3499` |
| expected_insns | `1533` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd254a8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1463 |
| raw mem_writes | 5399 |
| stmts after lifting | 3208 |
| constant-only writes before fold | 1475 |
| constant-only writes after fold  | 1475 |
| byte-stores coalesced | 165 |
| stmts killed by DCE | 952 |
| CSE duplicate RHS avoided | 99 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.75 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd254aa
```

## CSE common sub-expressions

```
    t1 = (v3957 ^ v3953)
    t2 = (v3959 * v3953)
    t3 = (v3970 >> 0x3c)
    t4 = (v3979 >> 0x20)
    t5 = (v3981 >> (zext<64>(extract<7:0>(v3972)) & 0x3f))
    t6 = (v3988 ^ v3966)
    t7 = (v4004 ^ v4002)
    t8 = (v4006 * v4002)
    t9 = (v4017 >> 0x3c)
   t10 = (v4037 >> 0x20)
   t11 = (v4039 >> (zext<64>(extract<7:0>(v4019)) & 0x3f))
   t12 = (v3995 * v3953)
   t13 = (v4046 ^ v4013)
   t14 = (v4057 * v4002)
   t15 = (v4068 + v3044)
   t16 = (v4064 ^ v4053)
   t17 = (v4143 ^ v4136)
   t18 = concat(extract<63:8>(v4013), ((v4150 == 1) ? 0x1 : 0x0))
   t19 = (v3955 ^ v4165)
   t20 = (v4169 * v4165)
   t21 = (v4180 >> 0x3c)
   t22 = (v4189 >> 0x20)
   t23 = (v4191 >> (zext<64>(extract<7:0>(v4182)) & 0x3f))
   t24 = (v4198 ^ v4176)
   t25 = (v4209 * v4165)
   t26 = (v4216 ^ v4053)
   t27 = (v4227 ^ v4220)
   t28 = concat(extract<63:8>(v4176), ((v4234 == 1) ? 0x1 : 0x0))
   t29 = (v4167 ^ v4249)
   t30 = (v4251 * v4249)
   t31 = (v4262 >> 0x3c)
   t32 = (v4271 >> 0x20)
   t33 = (v4273 >> (zext<64>(extract<7:0>(v4264)) & 0x3f))
   t34 = (v4280 ^ v4258)
   t35 = (v4287 * v4249)
   t36 = (v4294 ^ v4053)
   t37 = concat(extract<63:8>(v4176), (((v4234 == 1) ? 0x1 : 0x0) & ((v4150 == 1) ? 0x1 : 0x0)))
   t38 = (v4312 ^ v4298)
   t39 = concat(0x0, ((v4326 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v4341)
   t41 = (v4355 ^ v4351)
   t42 = (v4357 * v4351)
   t43 = (v4368 >> 0x3c)
   t44 = (v4377 >> 0x20)
   t45 = (v4379 >> (zext<64>(extract<7:0>(v4370)) & 0x3f))
   t46 = (v4386 ^ v4364)
   t47 = (v4410 * v4351)
   t48 = (v4423 ^ v4421)
   t49 = (v4425 * v4421)
   t50 = (v4436 >> 0x3c)
   t51 = (v4445 >> 0x20)
   t52 = (v4447 >> (zext<64>(extract<7:0>(v4438)) & 0x3f))
   t53 = (v4454 ^ v4432)
   t54 = (v4461 * v4421)
   t55 = (v4417 ^ v4468)
   t56 = (v4481 ^ v4479)
   t57 = (v4496 * v4479)
   t58 = (v4507 >> 0x3c)
   t59 = (v4516 >> 0x20)
   t60 = (v4518 >> (zext<64>(extract<7:0>(v4509)) & 0x3f))
   t61 = (v4532 ^ v4472)
   t62 = (v4525 ^ v4503)
   t63 = (v4541 * v4479)
   t64 = (v4548 ^ v4468)
   t65 = (v4559 ^ v4552)
   t66 = zext<?>(v4569)
   t67 = zext<?>(v4579)
   t68 = (v4561 | v4534)
   t69 = concat(0x0, ((v4612 == 1) ? 0x1 : 0x0))
   t70 = (v4629 ^ v4627)
   t71 = (v4631 * v4627)
   t72 = (v4642 >> 0x3c)
   t73 = (v4651 >> 0x20)
   t74 = (v4653 >> (zext<64>(extract<7:0>(v4644)) & 0x3f))
   t75 = (v4660 ^ v4638)
   t76 = (v4680 * v4627)
   t77 = (v4687 ^ v4468)
   t78 = (v4698 ^ v4691)
   t79 = concat(0x0, ((v4705 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v4722)
   t81 = (v4723 | v4587)
   t82 = (v4750 * v4741)
   t83 = (v4760 - v4752)
   t84 = (v4780 + v4752)
   t85 = (v4788 + v4798)
   t86 = (v4842 * v4756)
   t87 = (v4844 - v4883)
   t88 = (v4883 + v4825)
   t89 = (v4854 - v4895)
   t90 = (v4917 - v4925)
   t91 = (v4937 + v4929)
   t92 = (v4895 + v4778)
   t93 = (v4947 + v4925)
   t94 = (v5044 * v4756)
   t95 = (v5061 - v5057)
   t96 = (v5063 + 0xffffffffffffffc8)
   t97 = (v5034 - v5057)
   t98 = (v5083 - v5079)
   t99 = (v5099 + v5091)
  t100 = (v5057 + v5010)
  t101 = (v5109 + v5079)
  t102 = (v5129 * v4756)
  t103 = (v2879 - v5137)
  t104 = (v5141 + v5125)
  t105 = (v5190 - v5137)
  t106 = (v5202 - v5198)
  t107 = (v5218 + v5210)
  t108 = (v5137 + v5010)
  t109 = (v5228 + v5198)
  t110 = (v5314 ^ v5310)
  t111 = (v5316 * v5310)
  t112 = (v5327 >> 0x3c)
  t113 = (v5336 >> 0x20)
  t114 = (v5338 >> (zext<64>(extract<7:0>(v5329)) & 0x3f))
  t115 = (v5345 ^ v5323)
  t116 = (v5361 ^ v5359)
  t117 = (v5363 * v5359)
  t118 = (v5374 >> 0x3c)
  t119 = (v5383 >> 0x20)
  t120 = (v5385 >> (zext<64>(extract<7:0>(v5376)) & 0x3f))
  t121 = (v5352 * v5310)
  t122 = (v5392 ^ v5370)
  t123 = (v5403 * v5359)
  t124 = (v5399 ^ v5410)
  t125 = (v5423 ^ v5421)
  t126 = (v5425 * v5421)
  t127 = (v5436 >> 0x3c)
  t128 = (v5445 >> 0x20)
  t129 = (v5447 >> (zext<64>(extract<7:0>(v5438)) & 0x3f))
  t130 = (v5461 ^ v5414)
  t131 = (v5454 ^ v5432)
  t132 = (v5470 * v5421)
  t133 = (v5477 ^ v5410)
  t134 = (v5488 ^ v5481)
  t135 = (v5511 * v5507)
  t136 = (v5490 | v5463)
  t137 = concat(0x0, ((v5529 == 1) ? 0x1 : 0x0))
  t138 = (v5580 ^ v5578)
  t139 = (v5582 * v5578)
  t140 = (v5593 >> 0x3c)
  t141 = (v5602 >> 0x20)
  t142 = (v5604 >> (zext<64>(extract<7:0>(v5595)) & 0x3f))
  t143 = (v5611 ^ v5589)
  t144 = (v5629 * v5578)
  t145 = (v5636 ^ v5410)
  t146 = concat(0x0, ((v5662 == 1) ? 0x1 : 0x0))
  t147 = (v5312 ^ v5668)
  t148 = (v5670 * v5668)
  t149 = (v5681 >> 0x3c)
  t150 = (v5690 >> 0x20)
  t151 = (v5692 >> (zext<64>(extract<7:0>(v5683)) & 0x3f))
  t152 = zext<?>(v5706)
  t153 = (v5699 ^ v5677)
  t154 = (v5725 * v5668)
  t155 = (v5732 ^ v5410)
  t156 = (v5785 + v5736)
  t157 = (v5946 * v5509)
  t158 = (v5787 + v5954)
  t159 = (v5958 * v5707)
  t160 = (v5954 - v5966)
  t161 = (v6000 + v5992)
  t162 = (v6171 + v5992)
  t163 = (v6178 - v6010)
  t164 = (v6236 + v6186)
  t165 = (v5513 + v2792)
  t166 = (v6509 + v5966)
  t167 = (v5992 - v6010)
  t168 = (v6517 + v6010)
  t169 = (v6557 + v6541)
  t170 = (v6587 + v6579)
  t171 = (v6571 + v6601)
  t172 = (v6691 | v6693)
  t173 = (v6683 * v6695)
  t174 = (v6713 + v6632)
  t175 = (v6742 & v6746)
  t176 = (v6755 | v6748)
  t177 = (v6764 * v6757)
  t178 = (v6744 - v6717)
  t179 = (v6804 - v6717)
  t180 = (v6815 - v6811)
  t181 = (v6766 - v6717)
  t182 = (v6831 - v6811)
  t183 = (v6811 + v6717)
  t184 = (v6770 | v6693)
  t185 = (v7060 | v7053)
  t186 = (v7062 | v4723)
  t187 = (v7076 - v7035)
  t188 = (v7086 * v7069)
  t189 = (v7105 - v7035)
  t190 = (v7107 - v7088)
  t191 = (v7078 - v7088)
  t192 = (v7088 + v7035)
  t193 = (v7193 - v7195)
  t194 = (v7197 * v7214)
  t195 = (v7223 + v7195)
  t196 = (v7248 - v7241)
  t197 = (v7258 + v7250)
  t198 = (v7260 * v7227)
  t199 = (v7270 + v7278)
  t200 = (v7310 - v7303)
  t201 = (v7320 + v7312)
  t202 = (v7322 * v7227)
  t203 = (v7332 + v7340)
  t204 = (v7383 | v4607)
  t205 = concat(0x0, ((v7390 == 0) ? 0x1 : 0x0))
  t206 = (v7394 | v4145)
  t207 = (v7396 | v4229)
  t208 = concat(0x0, ((v7415 == 0) ? 0x1 : 0x0))
  t209 = zext<?>(v7491)
  t210 = (v7492 | v7053)
  t211 = (v7508 * v7368)
  t212 = (v7366 - v7515)
  t213 = (v7515 + v7356)
  t214 = (v7535 + v7527)
  t215 = (v7633 | v7635)
  t216 = (v7631 + v7635)
  t217 = (v7644 - v7637)
  t218 = (v7656 - v7624)
  t219 = (v7666 * v7658)
  t220 = (v7646 & v7672)
  t221 = (v7635 >> 0x22)
  t222 = zext<?>(v7706)
  t223 = zext<?>(v7722)
  t224 = (v7648 & v7672)
  t225 = zext<?>(v7746)
  t226 = (v7747 << 0x22)
  t227 = (v7731 - v7624)
  t228 = (v7762 + v7755)
  t229 = (v7668 + v7624)
  t230 = (v7770 - v7668)
  t231 = (v7658 - v7668)
  t232 = zext<?>(v7841)
  t233 = concat(extract<63:8>(v7842), (((v4326 == 1) ? 0x1 : 0x0) & v4576))
  t234 = zext<?>(v7863)
  t235 = (v7864 | v7855)
  t236 = -(v7866)
  t237 = (v7889 * v7881)
  t238 = (v7891 + v7866)
  t239 = (v7895 - v7891)
  t240 = (v7881 - v7891)
  t241 = (v7903 + v7923)
  t242 = (v7913 - v7923)
  t243 = (v7947 * v4756)
  t244 = (v7959 + v7955)
  t245 = (v7961 * v5707)
  t246 = (v7955 - v7969)
  t247 = (v7981 + v7973)
  t248 = (v7973 - v7991)
  t249 = (v8003 + v7995)
  t250 = (v8069 - v8062)
  t251 = (v8079 + v8071)
  t252 = (v8081 * v8099)
  t253 = (v8091 + v8101)
  t254 = (v8126 - v8124)
  t255 = (v8128 * v8099)
  t256 = (v8136 + v8124)
  t257 = zext<?>(v8161)
  t258 = (v8164 - v8162)
  t259 = (v8166 * v8099)
  t260 = (v8174 + v8162)
  t261 = (v8197 - v8199)
  t262 = (v8211 * v8201)
  t263 = (v8219 - v8199)
  t264 = (v8226 - v8213)
  t265 = (v8242 + v8234)
  t266 = (v8213 + v8199)
  t267 = (v8201 - v8213)
  t268 = (v8307 * v7107)
  t269 = (v8309 + v7035)
  t270 = (v8332 - v8334)
  t271 = (v8344 * v8336)
  t272 = (v8334 + v8346)
  t273 = -(v8346)
  t274 = (v8336 - v8346)
  t275 = (v8435 + v8427)
  t276 = (v8458 + v8466)
  t277 = (v8533 * v8466)
  t278 = (v8535 + v2966)
  t279 = (v8539 + v7969)
  t280 = (v8547 + v7991)
  t281 = (v8579 + v6643)
  t282 = (v8595 + v8587)
  t283 = (v8687 - v8640)
  t284 = (v8697 - v8659)
  t285 = (v8707 + v8699)
  t286 = (v8659 + v8640)
  t287 = (v8739 ^ v8737)
  t288 = (v8741 * v8737)
  t289 = (v8752 >> 0x3c)
  t290 = (v8761 >> 0x20)
  t291 = (v8763 >> (zext<64>(extract<7:0>(v8754)) & 0x3f))
  t292 = (v8779 ^ v8777)
  t293 = (v8781 * v8777)
  t294 = (v8792 >> 0x3c)
  t295 = (v8801 >> 0x20)
  t296 = (v8803 >> (zext<64>(extract<7:0>(v8794)) & 0x3f))
  t297 = (v8770 ^ v8748)
  t298 = (v8817 * v8737)
  t299 = (v8810 ^ v8788)
  t300 = (v8828 * v8777)
  t301 = (v8824 ^ v8835)
  t302 = (v8846 ^ v8839)
  t303 = (v8868 ^ v8855)
  t304 = (v8870 * v8855)
  t305 = (v8881 >> 0x3c)
  t306 = (v8890 >> 0x20)
  t307 = (v8892 >> (zext<64>(extract<7:0>(v8883)) & 0x3f))
  t308 = (v8899 ^ v8877)
  t309 = (v8906 * v8855)
  t310 = (v8935 ^ v8835)
  t311 = (v8946 ^ v8939)
  t312 = (v8948 | v8848)
  t313 = concat(0x6a8e46d8eb4559, ((v8960 == 1) ? 0x1 : 0x0))
  t314 = (v8966 ^ v8964)
  t315 = (v8968 * v8964)
  t316 = (v8979 >> 0x3c)
  t317 = (v8988 >> 0x20)
  t318 = (v8990 >> (zext<64>(extract<7:0>(v8981)) & 0x3f))
  t319 = (v8997 ^ v8975)
  t320 = (v9004 * v8964)
  t321 = (v9020 ^ v8835)
  t322 = concat(0x0, ((v9039 == 1) ? 0x1 : 0x0))
  t323 = (v9091 * v8039)
  t324 = (v8689 - v9332)
  t325 = (v9347 + v9339)
  t326 = (v9332 + v8640)
  t327 = (v9829 ^ v9827)
  t328 = (v9831 * v9827)
  t329 = (v9842 >> 0x3c)
  t330 = (v9851 >> 0x20)
  t331 = (v9853 >> (zext<64>(extract<7:0>(v9844)) & 0x3f))
  t332 = (v9860 ^ v9838)
  t333 = (v9871 * v9827)
  t334 = (v9878 ^ v8835)
  t335 = (v9907 + v9899)
  t336 = (v9933 + v9925)
  t337 = (v10043 - v9181)
  t338 = zext<?>(v10115)
  t339 = zext<?>(v10123)
  t340 = zext<?>(v10147)
  t341 = (v10180 >> 0x1f)
  t342 = zext<?>(v10189)
  t343 = zext<?>(v10192)
  t344 = concat(0x0, (((~(v10209) & ~(v10213)) == 1) ? 0x1 : 0x0))
  t345 = concat(0x0, (((~(v10226) & ~(v10230)) == 1) ? 0x1 : 0x0))
  t346 = zext<?>(v10251)
  t347 = zext<?>(v10262)
  t348 = zext<?>(v10270)
  t349 = zext<?>(v10279)
  t350 = zext<?>(v10288)
  t351 = (v10280 << 0x1f)
  t352 = (v10113 >> 0x3e)
  t353 = concat(0x0, extract<7:0>(v10310))
  t354 = concat(0x0, (((~(v10335) & ~(v10339)) == 1) ? 0x1 : 0x0))
  t355 = zext<?>(v10343)
  t356 = concat(extract<63:8>(v10344), ((v10357 == 1) ? 0x1 : 0x0))
  t357 = concat(0x0, ((((~(v10209) & ~(v10213)) == 1) ? 0x1 : 0x0) & ((v10357 == 1) ? 0x1 : 0x0)))
  t358 = concat(0x0, (((((~(v10209) & ~(v10213)) == 1) ? 0x1 : 0x0) & ((v10357 == 1) ? 0x1 : 0x0)) | (((~(v10335) & ~(v10339)) == 1) ? 0x1 : 0x0)))
  t359 = concat(0x0, (((~(v10377) & ~(v10381)) == 1) ? 0x1 : 0x0))
  t360 = zext<?>(v10439)
  t361 = zext<?>(v10448)
  t362 = concat(extract<63:8>(v10449), ((v10462 == 1) ? 0x1 : 0x0))
  t363 = concat(0x0, (extract<7:0>(v10310) + (((((~(v10209) & ~(v10213)) == 1) ? 0x1 : 0x0) & ((v10357 == 1) ? 0x1 : 0x0)) | (((~(v10335) & ~(v10339)) == 1) ? 0x1 : 0x0))))
  t364 = concat(0x0, ((((~(v10226) & ~(v10230)) == 1) ? 0x1 : 0x0) & ((v10462 == 1) ? 0x1 : 0x0)))
  t365 = concat(0x0, (((((~(v10226) & ~(v10230)) == 1) ? 0x1 : 0x0) & ((v10462 == 1) ? 0x1 : 0x0)) | (((~(v10377) & ~(v10381)) == 1) ? 0x1 : 0x0)))
  t366 = concat(0x0, ((((((~(v10226) & ~(v10230)) == 1) ? 0x1 : 0x0) & ((v10462 == 1) ? 0x1 : 0x0)) | (((~(v10377) & ~(v10381)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10310)))
  t367 = concat(0x0, ((extract<7:0>(v10310) + (((((~(v10209) & ~(v10213)) == 1) ? 0x1 : 0x0) & ((v10357 == 1) ? 0x1 : 0x0)) | (((~(v10335) & ~(v10339)) == 1) ? 0x1 : 0x0))) - ((((((~(v10226) & ~(v10230)) == 1) ? 0x1 : 0x0) & ((v10462 == 1) ? 0x1 : 0x0)) | (((~(v10377) & ~(v10381)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10310))))
  t368 = (v10512 & v10303)
  t369 = zext<?>(v10522)
  t370 = (v10523 << 0x3e)
  t371 = (v10514 | v10525)
  t372 = (v10539 - v10532)
  t373 = (v10652 + v9882)
  t374 = (v10666 + v10668)
  t375 = (v10678 + v10670)
  t376 = (v10723 + v10385)
  t377 = (v10905 * v10903)
  t378 = (v10911 >> 0x20)
  t379 = (v10920 >> 0x3c)
  t380 = (v10913 >> (zext<64>(extract<7:0>(v10922)) & 0x3f))
  t381 = (v10929 ^ v10907)
  t382 = (v10938 * v10903)
  t383 = (v10945 ^ v10899)
  t384 = (v10970 * v10949)
  t385 = -(v10972)
  t386 = (v10988 * v10949)
  t387 = (v10994 ^ v10899)
  t388 = (v10996 ^ v10990)
  t389 = (v11010 * v10949)
  t390 = (v11016 - v11012)
  t391 = extract<63:56>(v2048)
  t392 = extract<55:48>(v2048)
  t393 = extract<47:40>(v2048)
  t394 = extract<39:32>(v2048)
  t395 = extract<31:24>(v2048)
  t396 = extract<23:16>(v2048)
  t397 = extract<15:8>(v2048)
  t398 = extract<63:56>(v2050)
  t399 = extract<55:48>(v2050)
  t400 = extract<47:40>(v2050)
  t401 = extract<39:32>(v2050)
  t402 = extract<31:24>(v2050)
  t403 = extract<23:16>(v2050)
  t404 = extract<15:8>(v2050)
  t405 = extract<63:56>(v2054)
  t406 = extract<55:48>(v2054)
  t407 = extract<47:40>(v2054)
  t408 = extract<39:32>(v2054)
  t409 = extract<31:24>(v2054)
  t410 = extract<23:16>(v2054)
  t411 = extract<15:8>(v2054)
  t412 = extract<63:56>(v2058)
  t413 = extract<55:48>(v2058)
  t414 = extract<47:40>(v2058)
  t415 = extract<39:32>(v2058)
  t416 = extract<31:24>(v2058)
  t417 = extract<23:16>(v2058)
  t418 = extract<15:8>(v2058)
  t419 = extract<63:56>(v2056)
  t420 = extract<55:48>(v2056)
  t421 = extract<47:40>(v2056)
  t422 = extract<39:32>(v2056)
  t423 = extract<31:24>(v2056)
  t424 = extract<23:16>(v2056)
  t425 = extract<15:8>(v2056)
  t426 = extract<63:56>(v2051)
  t427 = extract<55:48>(v2051)
  t428 = extract<47:40>(v2051)
  t429 = extract<39:32>(v2051)
  t430 = extract<31:24>(v2051)
  t431 = extract<23:16>(v2051)
  t432 = extract<15:8>(v2051)
  t433 = extract<63:56>(v2053)
  t434 = extract<55:48>(v2053)
  t435 = extract<47:40>(v2053)
  t436 = extract<39:32>(v2053)
  t437 = extract<31:24>(v2053)
  t438 = extract<23:16>(v2053)
  t439 = extract<15:8>(v2053)
  t440 = extract<63:56>(v2055)
  t441 = extract<55:48>(v2055)
  t442 = extract<47:40>(v2055)
  t443 = extract<39:32>(v2055)
  t444 = extract<31:24>(v2055)
  t445 = extract<23:16>(v2055)
  t446 = extract<15:8>(v2055)
  t447 = extract<63:56>(v2057)
  t448 = extract<55:48>(v2057)
  t449 = extract<47:40>(v2057)
  t450 = extract<39:32>(v2057)
  t451 = extract<31:24>(v2057)
  t452 = extract<23:16>(v2057)
  t453 = extract<15:8>(v2057)
  t454 = extract<63:56>(v2403)
  t455 = extract<55:48>(v2403)
  t456 = extract<47:40>(v2403)
  t457 = extract<39:32>(v2403)
  t458 = extract<31:24>(v2403)
  t459 = extract<23:16>(v2403)
  t460 = extract<15:8>(v2403)
  t461 = extract<63:56>(v2059)
  t462 = extract<55:48>(v2059)
  t463 = extract<47:40>(v2059)
  t464 = extract<39:32>(v2059)
  t465 = extract<31:24>(v2059)
  t466 = extract<23:16>(v2059)
  t467 = extract<15:8>(v2059)
  t468 = extract<63:56>(v2049)
  t469 = extract<55:48>(v2049)
  t470 = extract<47:40>(v2049)
  t471 = extract<39:32>(v2049)
  t472 = extract<31:24>(v2049)
  t473 = extract<23:16>(v2049)
  t474 = extract<15:8>(v2049)
  t475 = extract<63:56>(v2805)
  t476 = extract<55:48>(v2805)
  t477 = extract<47:40>(v2805)
  t478 = extract<39:32>(v2805)
  t479 = extract<31:24>(v2805)
  t480 = extract<23:16>(v2805)
  t481 = extract<15:8>(v2805)
  t482 = extract<63:56>(v2818)
  t483 = extract<55:48>(v2818)
  t484 = extract<47:40>(v2818)
  t485 = extract<39:32>(v2818)
  t486 = extract<31:24>(v2818)
  t487 = extract<23:16>(v2818)
  t488 = extract<15:8>(v2818)
  t489 = extract<63:56>(v2940)
  t490 = extract<55:48>(v2940)
  t491 = extract<47:40>(v2940)
  t492 = extract<39:32>(v2940)
  t493 = extract<31:24>(v2940)
  t494 = extract<23:16>(v2940)
  t495 = extract<15:8>(v2940)
  t496 = extract<63:56>(v2953)
  t497 = extract<55:48>(v2953)
  t498 = extract<47:40>(v2953)
  t499 = extract<39:32>(v2953)
  t500 = extract<31:24>(v2953)
  t501 = extract<23:16>(v2953)
  t502 = extract<15:8>(v2953)
  t503 = extract<63:56>(v2979)
  t504 = extract<55:48>(v2979)
  t505 = extract<47:40>(v2979)
  t506 = extract<39:32>(v2979)
  t507 = extract<31:24>(v2979)
  t508 = extract<23:16>(v2979)
  t509 = extract<15:8>(v2979)
  t510 = extract<63:56>(v3005)
  t511 = extract<55:48>(v3005)
  t512 = extract<47:40>(v3005)
  t513 = extract<39:32>(v3005)
  t514 = extract<31:24>(v3005)
  t515 = extract<23:16>(v3005)
  t516 = extract<15:8>(v3005)
  t517 = extract<63:56>(v3018)
  t518 = extract<55:48>(v3018)
  t519 = extract<47:40>(v3018)
  t520 = extract<39:32>(v3018)
  t521 = extract<31:24>(v3018)
  t522 = extract<23:16>(v3018)
  t523 = extract<15:8>(v3018)
  t524 = extract<63:56>(v3031)
  t525 = extract<55:48>(v3031)
  t526 = extract<47:40>(v3031)
  t527 = extract<39:32>(v3031)
  t528 = extract<31:24>(v3031)
  t529 = extract<23:16>(v3031)
  t530 = extract<15:8>(v3031)
  t531 = extract<63:56>(v3044)
  t532 = extract<55:48>(v3044)
  t533 = extract<47:40>(v3044)
  t534 = extract<39:32>(v3044)
  t535 = extract<31:24>(v3044)
  t536 = extract<23:16>(v3044)
  t537 = extract<15:8>(v3044)
  t538 = extract<63:56>(v3057)
  t539 = extract<55:48>(v3057)
  t540 = extract<47:40>(v3057)
  t541 = extract<39:32>(v3057)
  t542 = extract<31:24>(v3057)
  t543 = extract<23:16>(v3057)
  t544 = extract<15:8>(v3057)
  t545 = extract<63:56>(v3070)
  t546 = extract<55:48>(v3070)
  t547 = extract<47:40>(v3070)
  t548 = extract<39:32>(v3070)
  t549 = extract<31:24>(v3070)
  t550 = extract<23:16>(v3070)
  t551 = extract<15:8>(v3070)
  t552 = extract<63:56>(v3519)
  t553 = extract<55:48>(v3519)
  t554 = extract<47:40>(v3519)
  t555 = extract<39:32>(v3519)
  t556 = extract<31:24>(v3519)
  t557 = extract<23:16>(v3519)
  t558 = extract<15:8>(v3519)
  t559 = extract<63:56>(v4145)
  t560 = extract<55:48>(v4145)
  t561 = extract<47:40>(v4145)
  t562 = extract<39:32>(v4145)
  t563 = extract<31:24>(v4145)
  t564 = extract<23:16>(v4145)
  t565 = extract<15:8>(v4145)
  t566 = extract<63:56>(v4229)
  t567 = extract<55:48>(v4229)
  t568 = extract<47:40>(v4229)
  t569 = extract<39:32>(v4229)
  t570 = extract<31:24>(v4229)
  t571 = extract<23:16>(v4229)
  t572 = extract<15:8>(v4229)
  t573 = extract<63:56>(v4321)
  t574 = extract<55:48>(v4321)
  t575 = extract<47:40>(v4321)
  t576 = extract<39:32>(v4321)
  t577 = extract<31:24>(v4321)
  t578 = extract<23:16>(v4321)
  t579 = extract<15:8>(v4321)
  t580 = extract<31:0>(v4339)
  t581 = ((v4326 == 1) ? 0x1 : 0x0)
  t582 = extract<63:56>(v4353)
  t583 = extract<55:48>(v4353)
  t584 = extract<47:40>(v4353)
  t585 = extract<39:32>(v4353)
  t586 = extract<31:24>(v4353)
  t587 = extract<23:16>(v4353)
  t588 = extract<15:8>(v4353)
  t589 = (((v4234 == 1) ? 0x1 : 0x0) & ((v4150 == 1) ? 0x1 : 0x0))
  t590 = zext<?>(v4568)
  t591 = extract<31:24>(v4569)
  t592 = extract<23:16>(v4569)
  t593 = extract<15:8>(v4569)
  t594 = (v4569 & v4341)
  t595 = extract<63:56>(v4580)
  t596 = extract<55:48>(v4580)
  t597 = extract<47:40>(v4580)
  t598 = extract<39:32>(v4580)
  t599 = extract<31:24>(v4579)
  t600 = extract<23:16>(v4579)
  t601 = extract<15:8>(v4579)
  t602 = extract<63:56>(v4607)
  t603 = extract<55:48>(v4607)
  t604 = extract<47:40>(v4607)
  t605 = extract<39:32>(v4607)
  t606 = extract<31:24>(v4607)
  t607 = extract<23:16>(v4607)
  t608 = extract<15:8>(v4607)
  t609 = extract<63:56>(v4700)
  t610 = extract<55:48>(v4700)
  t611 = extract<47:40>(v4700)
  t612 = extract<39:32>(v4700)
  t613 = extract<31:24>(v4700)
  t614 = extract<23:16>(v4700)
  t615 = extract<15:8>(v4700)
  t616 = (extract<31:0>(v4720) & extract<31:0>(v4625))
  t617 = extract<63:56>(v4723)
  t618 = extract<55:48>(v4723)
  t619 = extract<47:40>(v4723)
  t620 = extract<39:32>(v4723)
  t621 = extract<31:24>(v4722)
  t622 = extract<23:16>(v4722)
  t623 = extract<15:8>(v4722)
  t624 = extract<63:56>(v4802)
  t625 = extract<55:48>(v4802)
  t626 = extract<47:40>(v4802)
  t627 = extract<39:32>(v4802)
  t628 = extract<31:24>(v4802)
  t629 = extract<23:16>(v4802)
  t630 = extract<15:8>(v4802)
  t631 = extract<63:56>(v4756)
  t632 = extract<55:48>(v4756)
  t633 = extract<47:40>(v4756)
  t634 = extract<39:32>(v4756)
  t635 = extract<31:24>(v4756)
  t636 = extract<23:16>(v4756)
  t637 = extract<15:8>(v4756)
  t638 = (v5640 - v5647)
  t639 = (extract<31:0>(v5666) & extract<31:0>(v5576))
  t640 = extract<63:56>(v5707)
  t641 = extract<55:48>(v5707)
  t642 = extract<47:40>(v5707)
  t643 = extract<39:32>(v5707)
  t644 = extract<31:24>(v5706)
  t645 = extract<23:16>(v5706)
  t646 = extract<15:8>(v5706)
  t647 = extract<63:56>(v6643)
  t648 = extract<55:48>(v6643)
  t649 = extract<47:40>(v6643)
  t650 = extract<39:32>(v6643)
  t651 = extract<31:24>(v6643)
  t652 = extract<23:16>(v6643)
  t653 = extract<15:8>(v6643)
  t654 = extract<63:56>(v6695)
  t655 = extract<55:48>(v6695)
  t656 = extract<47:40>(v6695)
  t657 = extract<39:32>(v6695)
  t658 = extract<31:24>(v6695)
  t659 = extract<23:16>(v6695)
  t660 = extract<15:8>(v6695)
  t661 = extract<63:56>(v7069)
  t662 = extract<55:48>(v7069)
  t663 = extract<47:40>(v7069)
  t664 = extract<39:32>(v7069)
  t665 = extract<31:24>(v7069)
  t666 = extract<23:16>(v7069)
  t667 = extract<15:8>(v7069)
  t668 = extract<63:56>(v7107)
  t669 = extract<55:48>(v7107)
  t670 = extract<47:40>(v7107)
  t671 = extract<39:32>(v7107)
  t672 = extract<31:24>(v7107)
  t673 = extract<23:16>(v7107)
  t674 = extract<15:8>(v7107)
  t675 = extract<63:56>(v7227)
  t676 = extract<55:48>(v7227)
  t677 = extract<47:40>(v7227)
  t678 = extract<39:32>(v7227)
  t679 = extract<31:24>(v7227)
  t680 = extract<23:16>(v7227)
  t681 = extract<15:8>(v7227)
  t682 = extract<63:56>(v7419)
  t683 = extract<55:48>(v7419)
  t684 = extract<47:40>(v7419)
  t685 = extract<39:32>(v7419)
  t686 = extract<31:24>(v7419)
  t687 = extract<23:16>(v7419)
  t688 = extract<15:8>(v7419)
  t689 = extract<63:56>(v6879)
  t690 = extract<55:48>(v6879)
  t691 = extract<47:40>(v6879)
  t692 = extract<39:32>(v6879)
  t693 = extract<31:24>(v6879)
  t694 = extract<23:16>(v6879)
  t695 = extract<15:8>(v6879)
  t696 = extract<63:56>(v7185)
  t697 = extract<55:48>(v7185)
  t698 = extract<47:40>(v7185)
  t699 = extract<39:32>(v7185)
  t700 = extract<31:24>(v7185)
  t701 = extract<23:16>(v7185)
  t702 = extract<15:8>(v7185)
  t703 = extract<63:56>(v7229)
  t704 = extract<55:48>(v7229)
  t705 = extract<47:40>(v7229)
  t706 = extract<39:32>(v7229)
  t707 = extract<31:24>(v7229)
  t708 = extract<23:16>(v7229)
  t709 = extract<15:8>(v7229)
  t710 = extract<63:56>(v7293)
  t711 = extract<55:48>(v7293)
  t712 = extract<47:40>(v7293)
  t713 = extract<39:32>(v7293)
  t714 = extract<31:24>(v7293)
  t715 = extract<23:16>(v7293)
  t716 = extract<15:8>(v7293)
  t717 = extract<63:56>(v7344)
  t718 = extract<55:48>(v7344)
  t719 = extract<47:40>(v7344)
  t720 = extract<39:32>(v7344)
  t721 = extract<31:24>(v7344)
  t722 = extract<23:16>(v7344)
  t723 = extract<15:8>(v7344)
  t724 = (extract<31:0>(v7489) & extract<31:0>(v7392))
  t725 = extract<63:56>(v7551)
  t726 = extract<55:48>(v7551)
  t727 = extract<47:40>(v7551)
  t728 = extract<39:32>(v7551)
  t729 = extract<31:24>(v7551)
  t730 = extract<23:16>(v7551)
  t731 = extract<15:8>(v7551)
  t732 = (0x2601b60a | extract<31:0>(v7690))
  t733 = (v7683 - v7676)
  t734 = ((0x2601b60a + extract<31:0>(v7690)) + zext<?>(v7716))
  t735 = (v7683 - v7731)
  t736 = (v7722 - (v7706 + zext<?>(v7740)))
  t737 = extract<63:56>(v7822)
  t738 = extract<55:48>(v7822)
  t739 = extract<47:40>(v7822)
  t740 = extract<39:32>(v7822)
  t741 = extract<31:24>(v7822)
  t742 = extract<23:16>(v7822)
  t743 = extract<15:8>(v7822)
  t744 = (((v4326 == 1) ? 0x1 : 0x0) & v4576)
  t745 = zext<?>(v7862)
  t746 = extract<63:56>(v8039)
  t747 = extract<55:48>(v8039)
  t748 = extract<47:40>(v8039)
  t749 = extract<39:32>(v8039)
  t750 = extract<31:24>(v8039)
  t751 = extract<23:16>(v8039)
  t752 = extract<15:8>(v8039)
  t753 = extract<63:56>(v8105)
  t754 = extract<55:48>(v8105)
  t755 = extract<47:40>(v8105)
  t756 = extract<39:32>(v8105)
  t757 = extract<31:24>(v8105)
  t758 = extract<23:16>(v8105)
  t759 = extract<15:8>(v8105)
  t760 = extract<63:56>(v8140)
  t761 = extract<55:48>(v8140)
  t762 = extract<47:40>(v8140)
  t763 = extract<39:32>(v8140)
  t764 = extract<31:24>(v8140)
  t765 = extract<23:16>(v8140)
  t766 = extract<15:8>(v8140)
  t767 = extract<31:0>(v8159)
  t768 = extract<63:56>(v8178)
  t769 = extract<55:48>(v8178)
  t770 = extract<47:40>(v8178)
  t771 = extract<39:32>(v8178)
  t772 = extract<31:24>(v8178)
  t773 = extract<23:16>(v8178)
  t774 = extract<15:8>(v8178)
  t775 = extract<63:56>(v8288)
  t776 = extract<55:48>(v8288)
  t777 = extract<47:40>(v8288)
  t778 = extract<39:32>(v8288)
  t779 = extract<31:24>(v8288)
  t780 = extract<23:16>(v8288)
  t781 = extract<15:8>(v8288)
  t782 = extract<63:56>(v8313)
  t783 = extract<55:48>(v8313)
  t784 = extract<47:40>(v8313)
  t785 = extract<39:32>(v8313)
  t786 = extract<31:24>(v8313)
  t787 = extract<23:16>(v8313)
  t788 = extract<15:8>(v8313)
  t789 = extract<63:56>(v8408)
  t790 = extract<55:48>(v8408)
  t791 = extract<47:40>(v8408)
  t792 = extract<39:32>(v8408)
  t793 = extract<31:24>(v8408)
  t794 = extract<23:16>(v8408)
  t795 = extract<15:8>(v8408)
  t796 = extract<63:56>(v8613)
  t797 = extract<55:48>(v8613)
  t798 = extract<47:40>(v8613)
  t799 = extract<39:32>(v8613)
  t800 = extract<31:24>(v8613)
  t801 = extract<23:16>(v8613)
  t802 = extract<15:8>(v8613)
  t803 = extract<63:56>(v8640)
  t804 = extract<55:48>(v8640)
  t805 = extract<47:40>(v8640)
  t806 = extract<39:32>(v8640)
  t807 = extract<31:24>(v8640)
  t808 = extract<23:16>(v8640)
  t809 = extract<15:8>(v8640)
  t810 = extract<63:56>(v8653)
  t811 = extract<55:48>(v8653)
  t812 = extract<47:40>(v8653)
  t813 = extract<39:32>(v8653)
  t814 = extract<31:24>(v8653)
  t815 = extract<23:16>(v8653)
  t816 = extract<15:8>(v8653)
  t817 = (v9024 - v9031)
  t818 = extract<63:56>(v9099)
  t819 = extract<55:48>(v9099)
  t820 = extract<47:40>(v9099)
  t821 = extract<39:32>(v9099)
  t822 = extract<31:24>(v9099)
  t823 = extract<23:16>(v9099)
  t824 = extract<15:8>(v9099)
  t825 = extract<63:56>(v9114)
  t826 = extract<55:48>(v9114)
  t827 = extract<47:40>(v9114)
  t828 = extract<39:32>(v9114)
  t829 = extract<31:24>(v9114)
  t830 = extract<23:16>(v9114)
  t831 = extract<15:8>(v9114)
  t832 = extract<63:56>(v9127)
  t833 = extract<55:48>(v9127)
  t834 = extract<47:40>(v9127)
  t835 = extract<39:32>(v9127)
  t836 = extract<31:24>(v9127)
  t837 = extract<23:16>(v9127)
  t838 = extract<15:8>(v9127)
  t839 = extract<63:56>(v9140)
  t840 = extract<55:48>(v9140)
  t841 = extract<47:40>(v9140)
  t842 = extract<39:32>(v9140)
  t843 = extract<31:24>(v9140)
  t844 = extract<23:16>(v9140)
  t845 = extract<15:8>(v9140)
  t846 = extract<63:56>(v9153)
  t847 = extract<55:48>(v9153)
  t848 = extract<47:40>(v9153)
  t849 = extract<39:32>(v9153)
  t850 = extract<31:24>(v9153)
  t851 = extract<23:16>(v9153)
  t852 = extract<15:8>(v9153)
  t853 = extract<63:56>(v9166)
  t854 = extract<55:48>(v9166)
  t855 = extract<47:40>(v9166)
  t856 = extract<39:32>(v9166)
  t857 = extract<31:24>(v9166)
  t858 = extract<23:16>(v9166)
  t859 = extract<15:8>(v9166)
  t860 = extract<63:56>(v9183)
  t861 = extract<55:48>(v9183)
  t862 = extract<47:40>(v9183)
  t863 = extract<39:32>(v9183)
  t864 = extract<31:24>(v9183)
  t865 = extract<23:16>(v9183)
  t866 = extract<15:8>(v9183)
  t867 = extract<63:56>(v9369)
  t868 = extract<55:48>(v9369)
  t869 = extract<47:40>(v9369)
  t870 = extract<39:32>(v9369)
  t871 = extract<31:24>(v9369)
  t872 = extract<23:16>(v9369)
  t873 = extract<15:8>(v9369)
  t874 = extract<63:56>(v9947)
  t875 = extract<55:48>(v9947)
  t876 = extract<47:40>(v9947)
  t877 = extract<39:32>(v9947)
  t878 = extract<31:24>(v9947)
  t879 = extract<23:16>(v9947)
  t880 = extract<15:8>(v9947)
  t881 = extract<63:56>(v10057)
  t882 = extract<55:48>(v10057)
  t883 = extract<47:40>(v10057)
  t884 = extract<39:32>(v10057)
  t885 = extract<31:24>(v10057)
  t886 = extract<23:16>(v10057)
  t887 = extract<15:8>(v10057)
  t888 = extract<31:0>(v10113)
  t889 = (v10123 & 0x7fffffff)
  t890 = extract<31:0>(v10182)
  t891 = -(v10147)
  t892 = (v10189 + extract<31:0>(v10215))
  t893 = (v10251 & 0x7fffffff)
  t894 = (v10251 - v10192)
  t895 = (v10270 - extract<31:0>(v10232))
  t896 = (0x7fffffff & v10279)
  t897 = -(v10262)
  t898 = (extract<31:0>(v10182) + extract<31:0>(v10215))
  t899 = (v10343 & 0x7fffffff)
  t900 = (v10288 - v10262)
  t901 = extract<63:56>(v10385)
  t902 = extract<55:48>(v10385)
  t903 = extract<47:40>(v10385)
  t904 = extract<39:32>(v10385)
  t905 = extract<31:24>(v10385)
  t906 = extract<23:16>(v10385)
  t907 = extract<15:8>(v10385)
  t908 = extract<63:56>(v10411)
  t909 = extract<55:48>(v10411)
  t910 = extract<47:40>(v10411)
  t911 = extract<39:32>(v10411)
  t912 = extract<31:24>(v10411)
  t913 = extract<23:16>(v10411)
  t914 = extract<15:8>(v10411)
  t915 = (v10192 + extract<31:0>(v10232))
  t916 = -(v10439)
  t917 = (v10448 & 0x7fffffff)
  t918 = ((extract<7:0>(v10310) + (((((~(v10209) & ~(v10213)) == 1) ? 0x1 : 0x0) & ((v10357 == 1) ? 0x1 : 0x0)) | (((~(v10335) & ~(v10339)) == 1) ? 0x1 : 0x0))) - ((((((~(v10226) & ~(v10230)) == 1) ? 0x1 : 0x0) & ((v10462 == 1) ? 0x1 : 0x0)) | (((~(v10377) & ~(v10381)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10310)))
  t919 = zext<?>(v10521)
  t920 = extract<63:56>(v10555)
  t921 = extract<55:48>(v10555)
  t922 = extract<47:40>(v10555)
  t923 = extract<39:32>(v10555)
  t924 = extract<31:24>(v10555)
  t925 = extract<23:16>(v10555)
  t926 = extract<15:8>(v10555)
  t927 = extract<63:56>(v10574)
  t928 = extract<55:48>(v10574)
  t929 = extract<47:40>(v10574)
  t930 = extract<39:32>(v10574)
  t931 = extract<31:24>(v10574)
  t932 = extract<23:16>(v10574)
  t933 = extract<15:8>(v10574)
  t934 = extract<63:56>(v10688)
  t935 = extract<55:48>(v10688)
  t936 = extract<47:40>(v10688)
  t937 = extract<39:32>(v10688)
  t938 = extract<31:24>(v10688)
  t939 = extract<23:16>(v10688)
  t940 = extract<15:8>(v10688)
  t941 = extract<63:56>(v10785)
  t942 = extract<55:48>(v10785)
  t943 = extract<47:40>(v10785)
  t944 = extract<39:32>(v10785)
  t945 = extract<31:24>(v10785)
  t946 = extract<23:16>(v10785)
  t947 = extract<15:8>(v10785)
  t948 = extract<63:56>(v10817)
  t949 = extract<55:48>(v10817)
  t950 = extract<47:40>(v10817)
  t951 = extract<39:32>(v10817)
  t952 = extract<31:24>(v10817)
  t953 = extract<23:16>(v10817)
  t954 = extract<15:8>(v10817)
  t955 = extract<63:56>(v10815)
  t956 = extract<55:48>(v10815)
  t957 = extract<47:40>(v10815)
  t958 = extract<39:32>(v10815)
  t959 = extract<31:24>(v10815)
  t960 = extract<23:16>(v10815)
  t961 = extract<15:8>(v10815)
  t962 = extract<7:0>(v10963)
  t963 = (0x2 * extract<7:0>(v10963))
  t964 = (0x3 * extract<7:0>(v10963))
  t965 = (0x4 * extract<7:0>(v10963))
  t966 = (0x5 * extract<7:0>(v10963))
  t967 = (0x6 * extract<7:0>(v10963))
  t968 = (0x7 * extract<7:0>(v10963))
  t969 = (0x8 * extract<7:0>(v10963))
  t970 = (0x9 * extract<7:0>(v10963))
  t971 = (0xa * extract<7:0>(v10963))
  t972 = (0xb * extract<7:0>(v10963))
  t973 = (0xc * extract<7:0>(v10963))
  t974 = (0xd * extract<7:0>(v10963))
  t975 = (0xe * extract<7:0>(v10963))
  t976 = (0xf * extract<7:0>(v10963))
  t977 = (0x10 * extract<7:0>(v10963))
  t978 = (0x11 * extract<7:0>(v10963))
  t979 = (0x12 * extract<7:0>(v10963))
  t980 = (0x13 * extract<7:0>(v10963))
  t981 = (0x14 * extract<7:0>(v10963))
  t982 = (0x15 * extract<7:0>(v10963))
  t983 = (0x16 * extract<7:0>(v10963))
  t984 = (0x17 * extract<7:0>(v10963))
  t985 = (0x18 * extract<7:0>(v10963))
  t986 = (0x19 * extract<7:0>(v10963))
  t987 = (0x1a * extract<7:0>(v10963))
  t988 = (0x1b * extract<7:0>(v10963))
  t989 = (0x1c * extract<7:0>(v10963))
  t990 = (0x1d * extract<7:0>(v10963))
  t991 = (0x1e * extract<7:0>(v10963))
  t992 = (0x1f * extract<7:0>(v10963))
  t993 = (0x20 * extract<7:0>(v10963))
  t994 = (0x21 * extract<7:0>(v10963))
  t995 = (0x22 * extract<7:0>(v10963))
  t996 = (0x23 * extract<7:0>(v10963))
  t997 = (0x24 * extract<7:0>(v10963))
  t998 = (0x25 * extract<7:0>(v10963))
  t999 = (0x26 * extract<7:0>(v10963))
  t1000 = (0x27 * extract<7:0>(v10963))
  t1001 = (0x28 * extract<7:0>(v10963))
  t1002 = (0x29 * extract<7:0>(v10963))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140018bee: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1425d3b90: mov rbp, rsp
    rbp = v2770;

    // 0x1425d3b9a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1425d3ba5: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1425d3bae: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1425d3bba: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x1425d3bc2: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1425d3c05: mov rcx, r15
    rcx = v2879;

    // 0x1425d3c24: imul rdx, rdi
    rdx = v2899;

    // 0x1425d3c2e: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2054;

    // 0x1425d3c3a: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x1425d3c49: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1425d3c55: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1425d3c64: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1425d3c70: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x1425d3c7f: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x1425d3c8e: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x1425d3c9d: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1425d3cac: mov r13, qword ptr [r12 + 0x158]
    r13 = v2059;

    // 0x1425d3cbb: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1425d3ce5: mov rcx, r15
    rcx = v2879;

    // 0x1425d3cf8: imul rdx, rdi
    rdx = v3117;

    // 0x1425d3d1d: mov rcx, r15
    rcx = v2879;

    // 0x1425d3d30: imul rdx, rdi
    rdx = v3179;

    // 0x1425d3d55: mov rcx, r15
    rcx = v2879;

    // 0x1425d3d68: imul rdx, rdi
    rdx = v3241;

    // 0x1425d3d8d: mov rcx, r15
    rcx = v2879;

    // 0x1425d3da0: imul rdx, rdi
    rdx = v3303;

    // 0x1425d3dc5: mov rcx, r15
    rcx = v2879;

    // 0x1425d3dd8: imul rdx, rdi
    rdx = v3365;

    // 0x1425d3dfd: mov rcx, r15
    rcx = v2879;

    // 0x1425d3e10: imul rdx, rdi
    rdx = v3427;

    // 0x1425d3e35: mov rcx, r15
    rcx = v2879;

    // 0x1425d3e48: imul rdx, rdi
    rdx = v3489;

    // 0x1425d3e5c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3044;

    // 0x1425d3e74: mov rax, r15
    rax = v2879;

    // 0x1425d3e87: imul rcx, rdi
    rcx = v3553;

    // 0x1425d3eb8: mov r10, r11
    r10 = v2831;

    // 0x1425d3ef4: mov r14, qword ptr [rbp - 0x80]
    r14 = v2966;

    // 0x1425d3f17: imul rcx, rdi
    rcx = v3711;

    // 0x1425d3f1f: imul rax, rdi
    rax = v3703;

    // 0x1425d3f39: mov rdi, rdx
    rdi = v3771;

    // 0x1425d3f50: mov rdx, r9
    rdx = v3784;

    // 0x1425d3f53: mov rsi, r10
    rsi = v3610;

    // 0x1425d3f71: mov rdx, rsi
    rdx = v3788;

    // 0x1425d3f7a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2992;

    // 0x1425d3f8c: add rdx, r10
    rdx = v3880;

    // 0x1425d3fad: add r11, rcx
    r11 = v3922;

    // 0x1425d3fba: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2818;

    // 0x1425d3fc1: mov r10, rdx
    r10 = v3955;

    // 0x1425d3fc4: xor r10, rax
    r10 = t1;

    // 0x1425d3fc7: imul r10, rax
    r10 = t2;

    // 0x1425d3fcb: mov rcx, r10
    rcx = v3966;

    // 0x1425d3fce: shr rcx, 0x3c
    rcx = t3;

    // 0x1425d3fd2: mov rsi, r10
    rsi = v3966;

    // 0x1425d3fd5: shr rsi, 0x20
    rsi = t4;

    // 0x1425d3fd9: shr rsi, cl
    rsi = t5;

    // 0x1425d3fdc: xor rsi, r10
    rsi = t6;

    // 0x1425d3fe9: mov rbx, rdx
    rbx = v3955;

    // 0x1425d3fec: xor rbx, r10
    rbx = t7;

    // 0x1425d3fef: imul rbx, r10
    rbx = t8;

    // 0x1425d3ff3: mov rcx, rbx
    rcx = v4013;

    // 0x1425d3ff6: shr rcx, 0x3c
    rcx = t9;

    // 0x1425d4001: mov r12, rbx
    r12 = v4013;

    // 0x1425d4004: shr r12, 0x20
    r12 = t10;

    // 0x1425d4008: shr r12, cl
    r12 = t11;

    // 0x1425d400b: imul rsi, rax
    rsi = t12;

    // 0x1425d400f: xor r12, rbx
    r12 = t13;

    // 0x1425d4012: imul r12, r10
    r12 = t14;

    // 0x1425d401a: add r13, qword ptr [rbp - 0x98]
    r13 = t15;

    // 0x1425d4025: add r13, qword ptr [rbp - 0x78]
    r13 = v3612;

    // 0x1425d404b: mov r14, rax
    r14 = v4098;

    // 0x1425d404e: xor r12, rsi
    r12 = t16;

    // 0x1425d405b: xor rax, r12
    rax = t17;

    // 0x1425d4065: sete bl
    rbx = t18;

    // 0x1425d4072: mov rdi, rdx
    rdi = v3955;

    // 0x1425d4075: xor rdx, r12
    rdx = t19;

    // 0x1425d4078: imul rdx, r12
    rdx = t20;

    // 0x1425d407c: mov rcx, rdx
    rcx = v4176;

    // 0x1425d407f: shr rcx, 0x3c
    rcx = t21;

    // 0x1425d4083: mov rax, rdx
    rax = v4176;

    // 0x1425d4086: shr rax, 0x20
    rax = t22;

    // 0x1425d408a: shr rax, cl
    rax = t23;

    // 0x1425d4097: mov r10, qword ptr [rcx + r8]
    r10 = v3519;

    // 0x1425d409b: xor rax, rdx
    rax = t24;

    // 0x1425d409e: imul rax, r12
    rax = t25;

    // 0x1425d40a2: xor rax, rsi
    rax = t26;

    // 0x1425d40af: xor rcx, rax
    rcx = t27;

    // 0x1425d40b9: sete dl
    rdx = t28;

    // 0x1425d40c6: xor rdi, rax
    rdi = t29;

    // 0x1425d40c9: imul rdi, rax
    rdi = t30;

    // 0x1425d40cd: mov rcx, rdi
    rcx = v4258;

    // 0x1425d40d0: shr rcx, 0x3c
    rcx = t31;

    // 0x1425d40d4: mov r12, rdi
    r12 = v4258;

    // 0x1425d40d7: shr r12, 0x20
    r12 = t32;

    // 0x1425d40db: shr r12, cl
    r12 = t33;

    // 0x1425d40de: xor r12, rdi
    r12 = t34;

    // 0x1425d40e1: imul r12, rax
    r12 = t35;

    // 0x1425d40e5: xor r12, rsi
    r12 = t36;

    // 0x1425d40e8: and dl, bl
    rdx = t37;

    // 0x1425d40f6: xor rcx, r12
    rcx = t38;

    // 0x1425d4100: sete al
    rax = t39;

    // 0x1425d4103: mov edi, eax
    rdi = t40;

    // 0x1425d4115: mov r12, r10
    r12 = v4207;

    // 0x1425d4118: mov rsi, r10
    rsi = v4207;

    // 0x1425d411b: xor rsi, rax
    rsi = t41;

    // 0x1425d411e: imul rsi, rax
    rsi = t42;

    // 0x1425d4122: mov rcx, rsi
    rcx = v4364;

    // 0x1425d4125: shr rcx, 0x3c
    rcx = t43;

    // 0x1425d4129: mov rbx, rsi
    rbx = v4364;

    // 0x1425d412c: shr rbx, 0x20
    rbx = t44;

    // 0x1425d4130: shr rbx, cl
    rbx = t45;

    // 0x1425d4133: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3612;

    // 0x1425d4137: mov r8, qword ptr [rbp - 0x20]
    r8 = v3642;

    // 0x1425d413b: mov r10, qword ptr [rbp - 0x18]
    r10 = v3724;

    // 0x1425d4143: xor rbx, rsi
    rbx = t46;

    // 0x1425d4146: imul rbx, rax
    rbx = t47;

    // 0x1425d4154: mov r8, r12
    r8 = v4353;

    // 0x1425d4157: xor r8, rsi
    r8 = t48;

    // 0x1425d415a: imul r8, rsi
    r8 = t49;

    // 0x1425d415e: mov rcx, r8
    rcx = v4432;

    // 0x1425d4161: shr rcx, 0x3c
    rcx = t50;

    // 0x1425d4165: mov rax, r8
    rax = v4432;

    // 0x1425d4168: shr rax, 0x20
    rax = t51;

    // 0x1425d416c: shr rax, cl
    rax = t52;

    // 0x1425d416f: xor rax, r8
    rax = t53;

    // 0x1425d4172: imul rax, rsi
    rax = t54;

    // 0x1425d4176: xor rbx, rax
    rbx = t55;

    // 0x1425d4183: mov r8, r12
    r8 = v4353;

    // 0x1425d4186: mov r10, r12
    r10 = v4353;

    // 0x1425d4190: xor r8, rsi
    r8 = t56;

    // 0x1425d4193: imul r8, rsi
    r8 = t57;

    // 0x1425d4197: mov rcx, r8
    rcx = v4503;

    // 0x1425d419a: shr rcx, 0x3c
    rcx = t58;

    // 0x1425d419e: mov r12, r8
    r12 = v4503;

    // 0x1425d41a1: shr r12, 0x20
    r12 = t59;

    // 0x1425d41a5: shr r12, cl
    r12 = t60;

    // 0x1425d41b2: xor rcx, rbx
    rcx = t61;

    // 0x1425d41b5: xor r12, r8
    r12 = t62;

    // 0x1425d41b8: imul r12, rsi
    r12 = t63;

    // 0x1425d41bc: xor r12, rax
    r12 = t64;

    // 0x1425d41c9: xor r8, r12
    r8 = t65;

    // 0x1425d41cc: movzx edx, dl
    rdx = t66;

    // 0x1425d41d5: and edx, edi
    rdx = t67;

    // 0x1425d41d7: mov rdi, rdx
    rdi = v4580;

    // 0x1425d41e0: or r8, rcx
    r8 = t68;

    // 0x1425d41ea: sete sil
    rsi = t69;

    // 0x1425d41f8: mov r8, r10
    r8 = v4483;

    // 0x1425d41fb: xor r8, rdx
    r8 = t70;

    // 0x1425d41fe: imul r8, rdx
    r8 = t71;

    // 0x1425d4202: mov rcx, r8
    rcx = v4638;

    // 0x1425d4205: shr rcx, 0x3c
    rcx = t72;

    // 0x1425d4209: mov rbx, r8
    rbx = v4638;

    // 0x1425d420c: shr rbx, 0x20
    rbx = t73;

    // 0x1425d4210: shr rbx, cl
    rbx = t74;

    // 0x1425d4221: xor rbx, r8
    rbx = t75;

    // 0x1425d4224: imul rbx, rdx
    rbx = t76;

    // 0x1425d4228: xor rbx, rax
    rbx = t77;

    // 0x1425d4235: xor rax, rbx
    rax = t78;

    // 0x1425d4244: sete cl
    rcx = t79;

    // 0x1425d4247: and ecx, esi
    rcx = t80;

    // 0x1425d4250: or rcx, rdi
    rcx = t81;

    // 0x1425d4253: mov r8, qword ptr [rbp - 0x48]
    r8 = v4105;

    // 0x1425d425b: imul rax, rcx
    rax = t82;

    // 0x1425d425f: mov r11, rcx
    r11 = v4741;

    // 0x1425d4262: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3674;

    // 0x1425d4269: sub r9, rax
    r9 = t83;

    // 0x1425d426c: mov rcx, r14
    rcx = v4134;

    // 0x1425d426f: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2966;

    // 0x1425d4276: add rcx, rax
    rcx = t84;

    // 0x1425d4279: mov r13, qword ptr [rbp - 0x28]
    r13 = v2875;

    // 0x1425d427d: imul r9, r13
    r9 = v4768;

    // 0x1425d4281: add rcx, r9
    rcx = t85;

    // 0x1425d4292: mov rax, qword ptr [rbp - 0x40]
    rax = v2833;

    // 0x1425d42ba: mov rdi, r8
    rdi = v4748;

    // 0x1425d42bd: mov r9, r8
    r9 = v4748;

    // 0x1425d42d0: imul r14, r11
    r14 = t86;

    // 0x1425d42d4: sub rcx, r14
    rcx = t87;

    // 0x1425d42d7: add r14, rdx
    r14 = t88;

    // 0x1425d42da: mov r10, qword ptr [rbp - 0x30]
    r10 = v3858;

    // 0x1425d42e2: sub rsi, r14
    rsi = t89;

    // 0x1425d42e5: add rsi, r8
    rsi = v4909;

    // 0x1425d42e8: imul rcx, r13
    rcx = v4887;

    // 0x1425d42ec: sub rsi, rcx
    rsi = t90;

    // 0x1425d42f9: add rdx, rsi
    rdx = t91;

    // 0x1425d42fc: add r14, rbx
    r14 = t92;

    // 0x1425d42ff: add r14, rcx
    r14 = t93;

    // 0x1425d4302: mov r12, qword ptr [rbp - 0x10]
    r12 = v3773;

    // 0x1425d430a: add r14, rdx
    r14 = v4955;

    // 0x1425d431a: mov rsi, r9
    rsi = v4863;

    // 0x1425d432d: mov rsi, rbx
    rsi = v4778;

    // 0x1425d4330: mov r9, rbx
    r9 = v4778;

    // 0x1425d4333: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3610;

    // 0x1425d4341: mov r8, r10
    r8 = v4903;

    // 0x1425d4344: add rsi, rdx
    rsi = v5020;

    // 0x1425d4347: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3801;

    // 0x1425d4353: imul rdx, r11
    rdx = t94;

    // 0x1425d4357: mov rcx, r15
    rcx = v2879;

    // 0x1425d435a: sub rcx, rdx
    rcx = t95;

    // 0x1425d435d: add rcx, -0x38
    rcx = t96;

    // 0x1425d4361: imul rcx, r13
    rcx = v5071;

    // 0x1425d4365: sub rsi, rdx
    rsi = t97;

    // 0x1425d4368: sub rsi, rcx
    rsi = t98;

    // 0x1425d4375: add r10, rsi
    r10 = t99;

    // 0x1425d4378: add rdx, rdi
    rdx = t100;

    // 0x1425d437b: add rdx, rcx
    rdx = t101;

    // 0x1425d4383: mov rsi, rbx
    rsi = v5042;

    // 0x1425d4389: imul rbx, r11
    rbx = t102;

    // 0x1425d438d: sub r15, rbx
    r15 = t103;

    // 0x1425d4390: add r15, rcx
    r15 = t104;

    // 0x1425d43a3: mov r11, rsi
    r11 = v5166;

    // 0x1425d43b7: add rsi, rcx
    rsi = v5159;

    // 0x1425d43ba: imul r15, r13
    r15 = v5149;

    // 0x1425d43be: sub rsi, rbx
    rsi = t105;

    // 0x1425d43c1: sub rsi, r15
    rsi = t106;

    // 0x1425d43ce: add r8, rsi
    r8 = t107;

    // 0x1425d43d1: add rbx, rdi
    rbx = t108;

    // 0x1425d43d4: add rbx, r15
    rbx = t109;

    // 0x1425d4415: add r13, rdi
    r13 = v5290;

    // 0x1425d4422: mov r12, qword ptr [rbp - 0xb0]
    r12 = v4353;

    // 0x1425d4429: mov r9, r12
    r9 = v5312;

    // 0x1425d442c: xor r9, rdi
    r9 = t110;

    // 0x1425d442f: imul r9, rdi
    r9 = t111;

    // 0x1425d4433: mov rcx, r9
    rcx = v5323;

    // 0x1425d4436: shr rcx, 0x3c
    rcx = t112;

    // 0x1425d443a: mov rsi, r9
    rsi = v5323;

    // 0x1425d443d: shr rsi, 0x20
    rsi = t113;

    // 0x1425d4441: shr rsi, cl
    rsi = t114;

    // 0x1425d4444: xor rsi, r9
    rsi = t115;

    // 0x1425d4451: mov r11, r12
    r11 = v5312;

    // 0x1425d4454: xor r11, r9
    r11 = t116;

    // 0x1425d4457: imul r11, r9
    r11 = t117;

    // 0x1425d445b: mov rcx, r11
    rcx = v5370;

    // 0x1425d445e: shr rcx, 0x3c
    rcx = t118;

    // 0x1425d4462: mov r15, r11
    r15 = v5370;

    // 0x1425d4465: shr r15, 0x20
    r15 = t119;

    // 0x1425d4469: shr r15, cl
    r15 = t120;

    // 0x1425d446c: imul rsi, rdi
    rsi = t121;

    // 0x1425d4470: xor r15, r11
    r15 = t122;

    // 0x1425d4473: imul r15, r9
    r15 = t123;

    // 0x1425d4477: xor rsi, r15
    rsi = t124;

    // 0x1425d4484: mov r9, r12
    r9 = v5312;

    // 0x1425d4487: xor r9, rdi
    r9 = t125;

    // 0x1425d448a: imul r9, rdi
    r9 = t126;

    // 0x1425d448e: mov rcx, r9
    rcx = v5432;

    // 0x1425d4491: shr rcx, 0x3c
    rcx = t127;

    // 0x1425d4495: mov r11, r9
    r11 = v5432;

    // 0x1425d4498: shr r11, 0x20
    r11 = t128;

    // 0x1425d449c: shr r11, cl
    r11 = t129;

    // 0x1425d44a9: xor rcx, rsi
    rcx = t130;

    // 0x1425d44ac: xor r11, r9
    r11 = t131;

    // 0x1425d44af: imul r11, rdi
    r11 = t132;

    // 0x1425d44b3: xor r11, r15
    r11 = t133;

    // 0x1425d44c0: xor rsi, r11
    rsi = t134;

    // 0x1425d44c3: mov rax, qword ptr [rbp - 0x10]
    rax = v3773;

    // 0x1425d44d9: mov r9, qword ptr [rbp - 0x18]
    r9 = v4756;

    // 0x1425d44dd: mov r11, r9
    r11 = v5509;

    // 0x1425d44e0: imul r11, rdi
    r11 = t135;

    // 0x1425d44e6: or rsi, rcx
    rsi = t136;

    // 0x1425d44f3: mov rax, qword ptr [rbp - 0x50]
    rax = v4802;

    // 0x1425d44f7: mov rcx, qword ptr [rcx + rax]
    rcx = v4088;

    // 0x1425d4509: mov rax, qword ptr [rcx + r14]
    rax = v4088;

    // 0x1425d4511: mov rax, qword ptr [r10 + rdx + 0x38]
    rax = v4088;

    // 0x1425d451a: sete dil
    rdi = t137;

    // 0x1425d4528: mov rdx, r12
    rdx = v5312;

    // 0x1425d452b: xor rdx, rax
    rdx = t138;

    // 0x1425d452e: imul rdx, rax
    rdx = t139;

    // 0x1425d4532: mov rcx, rdx
    rcx = v5589;

    // 0x1425d4535: shr rcx, 0x3c
    rcx = t140;

    // 0x1425d4539: mov rsi, rdx
    rsi = v5589;

    // 0x1425d453c: shr rsi, 0x20
    rsi = t141;

    // 0x1425d4540: shr rsi, cl
    rsi = t142;

    // 0x1425d454b: xor rsi, rdx
    rsi = t143;

    // 0x1425d454e: imul rsi, rax
    rsi = t144;

    // 0x1425d4552: xor rsi, r15
    rsi = t145;

    // 0x1425d4564: sete cl
    rcx = t146;

    // 0x1425d4567: mov r8, rcx
    r8 = v5664;

    // 0x1425d4574: xor r12, rdx
    r12 = t147;

    // 0x1425d4577: imul r12, rdx
    r12 = t148;

    // 0x1425d457b: mov rcx, r12
    rcx = v5677;

    // 0x1425d457e: shr rcx, 0x3c
    rcx = t149;

    // 0x1425d4582: mov rax, r12
    rax = v5677;

    // 0x1425d4585: shr rax, 0x20
    rax = t150;

    // 0x1425d4589: shr rax, cl
    rax = t151;

    // 0x1425d458c: and r8d, edi
    r8 = t152;

    // 0x1425d4596: xor rax, r12
    rax = t153;

    // 0x1425d4599: imul rax, rdx
    rax = t154;

    // 0x1425d459d: xor rax, r15
    rax = t155;

    // 0x1425d45aa: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2992;

    // 0x1425d45ae: mov rsi, rdi
    rsi = v5745;

    // 0x1425d45b1: xor rsi, rdx
    rsi = v5743;

    // 0x1425d45b8: mov rcx, rsi
    rcx = v5756;

    // 0x1425d45bf: mov rbx, rsi
    rbx = v5756;

    // 0x1425d45d3: add r15, rax
    r15 = t156;

    // 0x1425d45e7: mov rsi, rdi
    rsi = v5745;

    // 0x1425d45ea: xor rsi, rdx
    rsi = v5806;

    // 0x1425d45f1: mov rcx, rsi
    rcx = v5817;

    // 0x1425d45f8: mov rax, rsi
    rax = v5817;

    // 0x1425d4616: mov rsi, rdi
    rsi = v5745;

    // 0x1425d4619: mov r10, rdi
    r10 = v5745;

    // 0x1425d461c: xor rsi, rdx
    rsi = v5864;

    // 0x1425d4623: mov rcx, rsi
    rcx = v5877;

    // 0x1425d462a: mov rdi, rsi
    rdi = v5877;

    // 0x1425d4631: shr rdi, cl
    rdi = v5892;

    // 0x1425d466a: imul rax, r9
    rax = t157;

    // 0x1425d466e: add r15, rax
    r15 = t158;

    // 0x1425d4671: imul r15, r8
    r15 = t159;

    // 0x1425d4675: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2833;

    // 0x1425d4679: mov r14, qword ptr [rbp - 0x28]
    r14 = v2875;

    // 0x1425d4684: sub rax, r15
    rax = t160;

    // 0x1425d4691: add rdx, rax
    rdx = t161;

    // 0x1425d4694: imul rdx, rdi
    rdx = v6002;

    // 0x1425d46a9: mov r8, r10
    r8 = v5868;

    // 0x1425d46ac: xor r8, rdi
    r8 = v6023;

    // 0x1425d46b3: mov rcx, r8
    rcx = v6034;

    // 0x1425d46ba: mov r9, r8
    r9 = v6034;

    // 0x1425d46e4: mov r9, rsi
    r9 = v6105;

    // 0x1425d46f1: mov r8, r10
    r8 = v5868;

    // 0x1425d46f4: xor r8, rdi
    r8 = v6109;

    // 0x1425d46fb: mov rcx, r8
    rcx = v6120;

    // 0x1425d4702: mov rsi, r8
    rsi = v6120;

    // 0x1425d4713: mov r10, r9
    r10 = v6151;

    // 0x1425d4720: add rsi, rax
    rsi = t162;

    // 0x1425d4723: sub rsi, rdx
    rsi = t163;

    // 0x1425d4730: mov r13, qword ptr [rbp - 0x48]
    r13 = v5563;

    // 0x1425d4734: mov r9, r13
    r9 = v6196;

    // 0x1425d473e: mov rcx, r9
    rcx = v6207;

    // 0x1425d4745: mov rdi, r9
    rdi = v6207;

    // 0x1425d4759: add rbx, rsi
    rbx = t164;

    // 0x1425d476d: mov r8, r13
    r8 = v6196;

    // 0x1425d4777: mov rcx, r8
    rcx = v6268;

    // 0x1425d477e: mov r9, r8
    r9 = v6268;

    // 0x1425d47a9: mov r14, r13
    r14 = v6196;

    // 0x1425d47b3: mov rcx, r14
    rcx = v6335;

    // 0x1425d47ba: mov r8, r14
    r8 = v6335;

    // 0x1425d47d8: mov r14, r13
    r14 = v6196;

    // 0x1425d47e2: mov rcx, r14
    rcx = v6393;

    // 0x1425d47e9: mov r12, r14
    r12 = v6393;

    // 0x1425d4830: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3773;

    // 0x1425d4836: mov r8, rcx
    r8 = v6493;

    // 0x1425d483d: add r11, qword ptr [rbp - 0xc8]
    r11 = t165;

    // 0x1425d4844: add r11, r15
    r11 = t166;

    // 0x1425d4847: sub rax, rdx
    rax = t167;

    // 0x1425d484a: add r11, rdx
    r11 = t168;

    // 0x1425d484d: sub rax, rbx
    rax = v6525;

    // 0x1425d4850: add r11, rbx
    r11 = v6533;

    // 0x1425d485d: add rcx, rax
    rcx = t169;

    // 0x1425d4864: sub rax, rcx
    rax = v6541;

    // 0x1425d4867: add r11, rcx
    r11 = v6549;

    // 0x1425d4874: add rcx, r11
    rcx = t170;

    // 0x1425d4877: mov r9, rcx
    r9 = v6589;

    // 0x1425d4888: add rax, rcx
    rax = t171;

    // 0x1425d488b: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2833;

    // 0x1425d4897: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5535;

    // 0x1425d489b: shr rdx, cl
    rdx = v6630;

    // 0x1425d48a2: add r9, rax
    r9 = v6597;

    // 0x1425d48b6: mov r9, rsi
    r9 = v6611;

    // 0x1425d48c9: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4756;

    // 0x1425d48cd: mov r15, qword ptr [rbp - 0xa8]
    r15 = v5707;

    // 0x1425d48d4: or rcx, r15
    rcx = t172;

    // 0x1425d48de: imul rax, rcx
    rax = t173;

    // 0x1425d48e2: add rax, rdx
    rax = t174;

    // 0x1425d48ee: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2805;

    // 0x1425d48f2: mov r14, rdx
    r14 = v6742;

    // 0x1425d48fc: and rdx, rsi
    rdx = t175;

    // 0x1425d4902: or rcx, rdx
    rcx = t176;

    // 0x1425d490f: imul rdx, rcx
    rdx = t177;

    // 0x1425d4913: or r10, qword ptr [rbp - 0x50]
    r10 = v5974;

    // 0x1425d4917: sub r14, rax
    r14 = t178;

    // 0x1425d4923: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5550;

    // 0x1425d492a: imul r14, r10
    r14 = v6777;

    // 0x1425d492e: sub rsi, rax
    rsi = t179;

    // 0x1425d4931: sub rsi, r14
    rsi = t180;

    // 0x1425d4934: sub rdx, rax
    rdx = t181;

    // 0x1425d4937: sub rdx, r14
    rdx = t182;

    // 0x1425d493a: add r14, rax
    r14 = t183;

    // 0x1425d4941: sub rdx, rsi
    rdx = v6839;

    // 0x1425d4944: add r14, rsi
    r14 = v6847;

    // 0x1425d494b: add r14, rdx
    r14 = v6867;

    // 0x1425d4958: mov rcx, r13
    rcx = v6196;

    // 0x1425d4964: mov rdx, rax
    rdx = v6906;

    // 0x1425d4974: mov rcx, r13
    rcx = v6196;

    // 0x1425d497d: mov rbx, r13
    rbx = v6196;

    // 0x1425d49b7: or r10, r15
    r10 = t184;

    // 0x1425d49ba: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4580;

    // 0x1425d49be: or rdx, r10
    rdx = t185;

    // 0x1425d49c1: or rdx, qword ptr [rbp - 0xe0]
    rdx = t186;

    // 0x1425d49c8: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2818;

    // 0x1425d49cf: sub rcx, rbx
    rcx = t187;

    // 0x1425d49d2: mov rax, rcx
    rax = v7078;

    // 0x1425d49d5: imul rax, rdx
    rax = t188;

    // 0x1425d49d9: mov rsi, rdx
    rsi = v7069;

    // 0x1425d49e0: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3057;

    // 0x1425d49e7: sub rdx, rbx
    rdx = t189;

    // 0x1425d49f1: sub rdx, rax
    rdx = t190;

    // 0x1425d49f4: sub rcx, rax
    rcx = t191;

    // 0x1425d49f7: add rax, rbx
    rax = t192;

    // 0x1425d49fe: add rax, rdx
    rax = v7142;

    // 0x1425d4a01: sub rcx, rdx
    rcx = v7134;

    // 0x1425d4a0c: add rcx, rax
    rcx = v7154;

    // 0x1425d4a0f: mov r15, qword ptr [rbp - 0x118]
    r15 = v2907;

    // 0x1425d4a16: mov rax, qword ptr [rbp - 0xb0]
    rax = v4353;

    // 0x1425d4a1d: sub r15, rax
    r15 = t193;

    // 0x1425d4a20: mov rdi, rsi
    rdi = v7092;

    // 0x1425d4a23: or rdi, r11
    rdi = v7205;

    // 0x1425d4a26: or rdi, r8
    rdi = v7207;

    // 0x1425d4a29: mov r11, r8
    r11 = v6500;

    // 0x1425d4a2c: imul r15, rdi
    r15 = t194;

    // 0x1425d4a30: mov r8, rdi
    r8 = v7214;

    // 0x1425d4a33: add r15, rax
    r15 = t195;

    // 0x1425d4a40: mov rdi, r9
    rdi = v6671;

    // 0x1425d4a46: mov rsi, qword ptr [rbp - 0x120]
    rsi = v2940;

    // 0x1425d4a4d: sub rsi, rax
    rsi = t196;

    // 0x1425d4a5a: add rdx, rsi
    rdx = t197;

    // 0x1425d4a6a: imul rdx, r8
    rdx = t198;

    // 0x1425d4a72: add r9, rdx
    r9 = t199;

    // 0x1425d4a82: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2953;

    // 0x1425d4a89: sub rdx, rax
    rdx = t200;

    // 0x1425d4a96: add rsi, rdx
    rsi = t201;

    // 0x1425d4aa6: imul rsi, r8
    rsi = t202;

    // 0x1425d4aaa: add rdx, rsi
    rdx = t203;

    // 0x1425d4ab7: mov rax, qword ptr [rbp - 0x68]
    rax = v3610;

    // 0x1425d4adc: mov rax, qword ptr [rbp - 0xe8]
    rax = v4700;

    // 0x1425d4ae3: or rax, qword ptr [rbp - 0xf0]
    rax = t204;

    // 0x1425d4aea: setne bl
    rbx = t205;

    // 0x1425d4aed: mov r13, qword ptr [rbp - 0xf8]
    r13 = v4321;

    // 0x1425d4af4: or r13, qword ptr [rbp - 0x108]
    r13 = t206;

    // 0x1425d4afd: or r13, qword ptr [rbp - 0x100]
    r13 = t207;

    // 0x1425d4b04: mov r13, qword ptr [rbp - 0x110]
    r13 = v2673;

    // 0x1425d4b0b: mov r12, qword ptr [rbp - 0x10]
    r12 = v6643;

    // 0x1425d4b2a: mov r12, r13
    r12 = v7417;

    // 0x1425d4b2d: setne al
    rax = t208;

    // 0x1425d4b30: and eax, ebx
    rax = t209;

    // 0x1425d4b32: or rax, r10
    rax = t210;

    // 0x1425d4b35: mov r15, r11
    r15 = v7221;

    // 0x1425d4b38: or rax, r11
    rax = v7499;

    // 0x1425d4b3b: imul rax, rdi
    rax = t211;

    // 0x1425d4b3f: sub rsi, rax
    rsi = t212;

    // 0x1425d4b42: add rax, r8
    rax = t213;

    // 0x1425d4b4f: add rcx, rax
    rcx = t214;

    // 0x1425d4b52: mov r11, qword ptr [rbp - 0x28]
    r11 = v6599;

    // 0x1425d4b5a: add rcx, rsi
    rcx = v7537;

    // 0x1425d4b64: mov r14, qword ptr [rbp - 0x58]
    r14 = v5535;

    // 0x1425d4b68: mov rax, r14
    rax = v7570;

    // 0x1425d4b90: mov r8, qword ptr [rbp - 0x38]
    r8 = v5550;

    // 0x1425d4b94: mov rax, r8
    rax = v7631;

    // 0x1425d4b97: mov r10, qword ptr [rbp - 0xb8]
    r10 = v2953;

    // 0x1425d4b9e: or rax, r10
    rax = t215;

    // 0x1425d4ba1: lea r9, [r8 + r10]
    r9 = t216;

    // 0x1425d4ba5: mov rdx, r9
    rdx = v7644;

    // 0x1425d4ba8: sub r9, rax
    r9 = t217;

    // 0x1425d4bab: mov rax, qword ptr [rbp - 0xc0]
    rax = v2979;

    // 0x1425d4bb2: sub rax, r14
    rax = t218;

    // 0x1425d4bb5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7069;

    // 0x1425d4bb9: imul rcx, rax
    rcx = t219;

    // 0x1425d4bc7: mov rdi, r8
    rdi = v7631;

    // 0x1425d4bcd: and rdx, rsi
    rdx = t220;

    // 0x1425d4bd0: shr r10, 0x22
    r10 = t221;

    // 0x1425d4bdb: or ebx, r10d
    rbx = t222;

    // 0x1425d4be1: adc r8d, r10d
    r8 = t223;

    // 0x1425d4be4: and r9, rsi
    r9 = t224;

    // 0x1425d4bea: sbb r8d, ebx
    r8 = t225;

    // 0x1425d4bed: shl r8, 0x22
    r8 = t226;

    // 0x1425d4bf1: sub r9, r14
    r9 = t227;

    // 0x1425d4bf4: add r9, r8
    r9 = t228;

    // 0x1425d4bf7: lea rdx, [rcx + r14]
    rdx = t229;

    // 0x1425d4bfb: sub r9, rcx
    r9 = t230;

    // 0x1425d4bfe: sub rax, rcx
    rax = t231;

    // 0x1425d4c05: mov rdi, r15
    rdi = v7506;

    // 0x1425d4c08: add rdx, r9
    rdx = v7778;

    // 0x1425d4c0b: sub rax, r9
    rax = v7788;

    // 0x1425d4c12: add rax, rdx
    rax = v7802;

    // 0x1425d4c1c: mov eax, dword ptr [rbp - 0x9c]
    rax = t232;

    // 0x1425d4c22: and al, byte ptr [rbp - 0xa0]
    rax = t233;

    // 0x1425d4c28: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3612;

    // 0x1425d4c36: movzx eax, al
    rax = t234;

    // 0x1425d4c39: or rax, rcx
    rax = t235;

    // 0x1425d4c46: mov r10, qword ptr [rbp - 0x70]
    r10 = v2992;

    // 0x1425d4c4e: sub r10, rax
    r10 = t236;

    // 0x1425d4c51: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v6695;

    // 0x1425d4c58: imul rsi, r10
    rsi = t237;

    // 0x1425d4c5c: sub rcx, rax
    rcx = t236;

    // 0x1425d4c5f: lea rdx, [rsi + rax]
    rdx = t238;

    // 0x1425d4c63: sub rcx, rsi
    rcx = t239;

    // 0x1425d4c66: sub r10, rsi
    r10 = t240;

    // 0x1425d4c69: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5974;

    // 0x1425d4c6d: imul rcx, rsi
    rcx = v7905;

    // 0x1425d4c71: add rdx, rcx
    rdx = t241;

    // 0x1425d4c74: sub r10, rcx
    r10 = t242;

    // 0x1425d4c89: imul rbx, qword ptr [rbp - 0x18]
    rbx = t243;

    // 0x1425d4c98: add rax, rbx
    rax = t244;

    // 0x1425d4c9b: imul rax, qword ptr [rbp - 0xa8]
    rax = t245;

    // 0x1425d4ca3: sub rbx, rax
    rbx = t246;

    // 0x1425d4cb0: add r14, rbx
    r14 = t247;

    // 0x1425d4cb3: imul r14, rsi
    r14 = v7983;

    // 0x1425d4cb7: sub rbx, r14
    rbx = t248;

    // 0x1425d4cc4: add r15, rbx
    r15 = t249;

    // 0x1425d4cc7: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v6158;

    // 0x1425d4cd2: or rcx, r11
    rcx = v7545;

    // 0x1425d4cd5: mov r11, rdi
    r11 = v7800;

    // 0x1425d4cd8: or rcx, rdi
    rcx = v7800;

    // 0x1425d4cdf: add r10, rdx
    r10 = v7927;

    // 0x1425d4cf3: mov r13, qword ptr [rbp - 0x40]
    r13 = v2833;

    // 0x1425d4cfa: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3005;

    // 0x1425d4d01: sub rsi, rcx
    rsi = t250;

    // 0x1425d4d0e: add rdx, rsi
    rdx = t251;

    // 0x1425d4d1e: mov r8, qword ptr [rbp - 0x30]
    r8 = v7227;

    // 0x1425d4d22: imul rdx, r8
    rdx = t252;

    // 0x1425d4d26: add rsi, rdx
    rsi = t253;

    // 0x1425d4d31: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2818;

    // 0x1425d4d38: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3018;

    // 0x1425d4d3f: sub rdx, rcx
    rdx = t254;

    // 0x1425d4d42: imul rdx, r8
    rdx = t255;

    // 0x1425d4d46: add rdx, rcx
    rdx = t256;

    // 0x1425d4d51: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3070;

    // 0x1425d4d58: mov ecx, edi
    rcx = t257;

    // 0x1425d4d5a: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3031;

    // 0x1425d4d61: sub rdx, rcx
    rdx = t258;

    // 0x1425d4d64: imul rdx, r8
    rdx = t259;

    // 0x1425d4d68: add rdx, rcx
    rdx = t260;

    // 0x1425d4d73: mov r8, qword ptr [rbp - 0x98]
    r8 = v3044;

    // 0x1425d4d7a: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2979;

    // 0x1425d4d81: sub r8, r9
    r8 = t261;

    // 0x1425d4d84: mov r10, qword ptr [rbp - 0x20]
    r10 = v7069;

    // 0x1425d4d88: mov rcx, r10
    rcx = v8209;

    // 0x1425d4d8b: imul rcx, r8
    rcx = t262;

    // 0x1425d4d9c: sub rdx, r9
    rdx = t263;

    // 0x1425d4d9f: sub rdx, rcx
    rdx = t264;

    // 0x1425d4dac: add rsi, rdx
    rsi = t265;

    // 0x1425d4daf: lea rdx, [rcx + r9]
    rdx = t266;

    // 0x1425d4db3: sub r8, rcx
    r8 = t267;

    // 0x1425d4dba: add rdx, rsi
    rdx = v8252;

    // 0x1425d4dbd: sub r8, rsi
    r8 = v8254;

    // 0x1425d4dc0: mov r9, qword ptr [rbp - 0x28]
    r9 = v6599;

    // 0x1425d4dc8: add r8, rdx
    r8 = v8266;

    // 0x1425d4dd3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7227;

    // 0x1425d4dd7: imul rcx, qword ptr [rbp - 0x88]
    rcx = t268;

    // 0x1425d4ddf: add rcx, qword ptr [rbp - 0x60]
    rcx = t269;

    // 0x1425d4deb: mov rdx, rdi
    rdx = v8159;

    // 0x1425d4dee: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5550;

    // 0x1425d4df2: sub rdx, rcx
    rdx = t270;

    // 0x1425d4df5: mov rsi, r10
    rsi = v8209;

    // 0x1425d4df8: imul rsi, rdx
    rsi = t271;

    // 0x1425d4dfc: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5563;

    // 0x1425d4e03: add rcx, rsi
    rcx = t272;

    // 0x1425d4e06: sub rdi, rsi
    rdi = t273;

    // 0x1425d4e09: sub rdx, rsi
    rdx = t274;

    // 0x1425d4e10: add rcx, rdi
    rcx = v8360;

    // 0x1425d4e13: sub rdx, rdi
    rdx = v8376;

    // 0x1425d4e1a: add rdx, rcx
    rdx = v8388;

    // 0x1425d4e25: sub rbx, r15
    rbx = v7995;

    // 0x1425d4e32: add rcx, rbx
    rcx = t275;

    // 0x1425d4e40: sub rbx, rcx
    rbx = v8427;

    // 0x1425d4e4d: add rbx, rdi
    rbx = t276;

    // 0x1425d4e50: mov rdx, r9
    rdx = v8282;

    // 0x1425d4e7f: add rdx, rsi
    rdx = v8506;

    // 0x1425d4e8a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4756;

    // 0x1425d4e8e: imul rdx, rdi
    rdx = t277;

    // 0x1425d4e92: add rdx, qword ptr [rbp - 0x80]
    rdx = t278;

    // 0x1425d4e96: add rdx, rax
    rdx = t279;

    // 0x1425d4e99: add rdx, r14
    rdx = t280;

    // 0x1425d4e9c: add rdx, r15
    rdx = v8555;

    // 0x1425d4e9f: add rdx, rcx
    rdx = v8563;

    // 0x1425d4ea2: add rdx, rbx
    rdx = v8571;

    // 0x1425d4ea5: add rdx, qword ptr [rbp - 0x10]
    rdx = t281;

    // 0x1425d4eb3: add rax, rdx
    rax = t282;

    // 0x1425d4ebd: pop rbp
    rbp = v2057;

    // 0x1418603c7: mov rbp, rsp
    rbp = v8618;

    // 0x1418603d1: mov r8, qword ptr [r12 + 0xa8]
    r8 = v7551;

    // 0x1418603dd: mov r13, qword ptr [r12 + 0xe8]
    r13 = v7822;

    // 0x1418603e5: mov r15, qword ptr [r12 + 0x198]
    r15 = v8514;

    // 0x141860414: mov r9, rdi
    r9 = v8685;

    // 0x141860417: sub r9, r8
    r9 = t283;

    // 0x14186041a: mov rcx, r9
    rcx = v8689;

    // 0x14186041d: sub rcx, rax
    rcx = t284;

    // 0x14186042a: add rdx, rcx
    rdx = t285;

    // 0x141860431: add rax, r8
    rax = t286;

    // 0x141860434: add rax, rdx
    rax = v8721;

    // 0x141860441: mov r11, r13
    r11 = v8653;

    // 0x141860444: xor r11, r10
    r11 = t287;

    // 0x141860447: imul r11, r10
    r11 = t288;

    // 0x14186044b: mov rcx, r11
    rcx = v8748;

    // 0x14186044e: shr rcx, 0x3c
    rcx = t289;

    // 0x141860452: mov rdx, r11
    rdx = v8748;

    // 0x141860455: shr rdx, 0x20
    rdx = t290;

    // 0x141860459: shr rdx, cl
    rdx = t291;

    // 0x141860466: mov r14, r13
    r14 = v8653;

    // 0x141860469: xor r14, rbx
    r14 = t292;

    // 0x14186046c: imul r14, rbx
    r14 = t293;

    // 0x141860470: mov rcx, r14
    rcx = v8788;

    // 0x141860473: shr rcx, 0x3c
    rcx = t294;

    // 0x141860477: mov r8, r14
    r8 = v8788;

    // 0x14186047a: shr r8, 0x20
    r8 = t295;

    // 0x14186047e: shr r8, cl
    r8 = t296;

    // 0x141860481: xor rdx, r11
    rdx = t297;

    // 0x141860484: imul rdx, r10
    rdx = t298;

    // 0x141860488: xor r8, r14
    r8 = t299;

    // 0x14186048b: imul r8, rbx
    r8 = t300;

    // 0x14186048f: xor rdx, r8
    rdx = t301;

    // 0x14186049c: xor r10, rdx
    r10 = t302;

    // 0x1418604ad: mov r11, r13
    r11 = v8653;

    // 0x1418604b0: xor r11, rdx
    r11 = t303;

    // 0x1418604b3: imul r11, rdx
    r11 = t304;

    // 0x1418604b7: mov rcx, r11
    rcx = v8877;

    // 0x1418604ba: shr rcx, 0x3c
    rcx = t305;

    // 0x1418604be: mov rbx, r11
    rbx = v8877;

    // 0x1418604c1: shr rbx, 0x20
    rbx = t306;

    // 0x1418604c5: shr rbx, cl
    rbx = t307;

    // 0x1418604c8: xor rbx, r11
    rbx = t308;

    // 0x1418604d0: mov r14, rcx
    r14 = v8915;

    // 0x1418604d7: imul rbx, rdx
    rbx = t309;

    // 0x1418604db: xor rbx, r8
    rbx = t310;

    // 0x1418604e8: xor rcx, rbx
    rcx = t311;

    // 0x1418604eb: or rcx, r10
    rcx = t312;

    // 0x1418604ee: sete dl
    rdx = t313;

    // 0x1418604fb: mov r11, r13
    r11 = v8653;

    // 0x1418604fe: xor r11, r10
    r11 = t314;

    // 0x141860501: imul r11, r10
    r11 = t315;

    // 0x141860505: mov rcx, r11
    rcx = v8975;

    // 0x141860508: shr rcx, 0x3c
    rcx = t316;

    // 0x14186050c: mov rbx, r11
    rbx = v8975;

    // 0x14186050f: shr rbx, 0x20
    rbx = t317;

    // 0x141860513: shr rbx, cl
    rbx = t318;

    // 0x141860516: xor rbx, r11
    rbx = t319;

    // 0x14186051d: imul rbx, r10
    rbx = t320;

    // 0x141860521: xor rbx, r8
    rbx = t321;

    // 0x141860536: sete dl
    rdx = t322;

    // 0x141860542: or rdx, r14
    rdx = v8922;

    // 0x141860561: add rdx, rcx
    rdx = v9089;

    // 0x141860564: imul rdx, qword ptr [r12 + 0xf0]
    rdx = t323;

    // 0x141860574: mov rbx, qword ptr [r12]
    rbx = v7419;

    // 0x14186057c: mov rcx, qword ptr [r12 + 8]
    rcx = v6879;

    // 0x141860585: mov rcx, qword ptr [r12 + 0x30]
    rcx = v7185;

    // 0x14186058e: mov rcx, qword ptr [r12 + 0x50]
    rcx = v7293;

    // 0x141860597: mov rcx, qword ptr [r12 + 0x88]
    rcx = v7344;

    // 0x1418605a3: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1418605ab: mov r13, qword ptr [r12 + 0x158]
    r13 = v8313;

    // 0x1418605b3: mov rcx, qword ptr [r12 + 0x170]
    rcx = v8408;

    // 0x1418605e4: mov rcx, rdi
    rcx = v9220;

    // 0x1418605fe: add rax, rdx
    rax = v9252;

    // 0x14186063a: add rdx, rax
    rdx = v9314;

    // 0x14186064a: sub r9, rcx
    r9 = t324;

    // 0x141860657: add rax, r9
    rax = t325;

    // 0x14186065e: add rcx, qword ptr [rbp - 0x10]
    rcx = t326;

    // 0x141860662: add rcx, rax
    rcx = v9361;

    // 0x141860698: mov rsi, r14
    rsi = v9270;

    // 0x14186069b: xor rsi, rax
    rsi = v9437;

    // 0x1418606a2: mov rcx, rsi
    rcx = v9448;

    // 0x1418606a9: mov rdi, rsi
    rdi = v9448;

    // 0x1418606c0: mov r10, r14
    r10 = v9270;

    // 0x1418606c3: xor r10, r9
    r10 = v9484;

    // 0x1418606ca: mov rcx, r10
    rcx = v9495;

    // 0x1418606d1: mov rsi, r10
    rsi = v9495;

    // 0x1418606f3: mov r10, r14
    r10 = v9270;

    // 0x1418606f6: xor r10, r9
    r10 = v9546;

    // 0x1418606fd: mov rcx, r10
    rcx = v9557;

    // 0x141860704: mov r11, r10
    r11 = v9557;

    // 0x14186073c: mov r10, r14
    r10 = v9270;

    // 0x14186073f: xor r10, rdi
    r10 = v9623;

    // 0x141860746: mov rcx, r10
    rcx = v9634;

    // 0x14186074d: mov r11, r10
    r11 = v9634;

    // 0x141860781: mov r10, r14
    r10 = v9270;

    // 0x141860784: xor r10, r9
    r10 = v9706;

    // 0x14186078b: mov rcx, r10
    rcx = v9717;

    // 0x141860792: mov r11, r10
    r11 = v9717;

    // 0x1418607d7: mov r9, rcx
    r9 = v9804;

    // 0x1418607e4: sub rdx, rax
    rdx = v9817;

    // 0x1418607f1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v8653;

    // 0x1418607f5: xor rdi, rsi
    rdi = t327;

    // 0x1418607f8: imul rdi, rsi
    rdi = t328;

    // 0x1418607fc: mov rcx, rdi
    rcx = v9838;

    // 0x1418607ff: shr rcx, 0x3c
    rcx = t329;

    // 0x141860803: mov r10, rdi
    r10 = v9838;

    // 0x141860806: shr r10, 0x20
    r10 = t330;

    // 0x14186080a: shr r10, cl
    r10 = t331;

    // 0x141860812: xor r10, rdi
    r10 = t332;

    // 0x141860815: imul r10, rsi
    r10 = t333;

    // 0x141860819: xor r10, r8
    r10 = t334;

    // 0x14186081c: mov rcx, r10
    rcx = v9882;

    // 0x14186081f: sub rcx, rax
    rcx = v9889;

    // 0x141860822: sub rcx, rdx
    rcx = v9891;

    // 0x14186082f: add rsi, rcx
    rsi = t335;

    // 0x141860832: add rax, rbx
    rax = v9114;

    // 0x141860835: add rax, rdx
    rax = v9917;

    // 0x141860842: add rcx, rax
    rcx = t336;

    // 0x14186084a: add rcx, rsi
    rcx = v9935;

    // 0x14186085a: mov rax, r14
    rax = v9270;

    // 0x141860860: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9127;

    // 0x141860864: sub rcx, rax
    rcx = v9992;

    // 0x141860867: or r9, qword ptr [rbp - 0x38]
    r9 = v9065;

    // 0x141860873: add rcx, rax
    rcx = v9985;

    // 0x14186087a: mov rax, qword ptr [rbp - 0x20]
    rax = v9140;

    // 0x14186087e: sub rax, r13
    rax = t337;

    // 0x141860885: add rax, r13
    rax = v9181;

    // 0x14186088c: mov rax, qword ptr [rbp - 0x28]
    rax = v9153;

    // 0x141860890: mov rcx, qword ptr [rbp - 0x78]
    rcx = v9198;

    // 0x141860894: sub rax, rcx
    rax = v10076;

    // 0x14186089b: add rax, rcx
    rax = v10078;

    // 0x1418608a5: mov r15, qword ptr [rbp - 0x80]
    r15 = v9166;

    // 0x1418608a9: or eax, r15d
    rax = t338;

    // 0x1418608ac: lea r8d, [r14 + r15]
    r8 = t339;

    // 0x1418608b0: mov ebx, r8d
    rbx = t339;

    // 0x1418608c0: and ebx, edi
    rbx = t340;

    // 0x1418608c5: mov rcx, r14
    rcx = v9270;

    // 0x1418608d2: mov rdx, r15
    rdx = v10113;

    // 0x1418608d5: shr rdx, 0x1f
    rdx = t341;

    // 0x1418608d9: lea r11d, [rcx + rdx]
    r11 = t342;

    // 0x1418608dd: or ecx, edx
    rcx = t343;

    // 0x1418608e3: seta sil
    rsi = t344;

    // 0x1418608ec: seta al
    rax = t345;

    // 0x1418608f9: mov r13, qword ptr [rbp - 0x10]
    r13 = v9369;

    // 0x1418608fd: mov r12, qword ptr [rbp - 0x70]
    r12 = v9418;

    // 0x141860905: add r11d, esi
    r11 = t346;

    // 0x141860908: mov ebx, r11d
    rbx = t346;

    // 0x14186090b: and ebx, edi
    rbx = t347;

    // 0x14186090d: sub r11d, ecx
    r11 = t348;

    // 0x141860910: sub r11d, eax
    r11 = t349;

    // 0x141860913: and edi, r11d
    rdi = t350;

    // 0x141860916: shl r11, 0x1f
    r11 = t351;

    // 0x14186091a: or r8, r11
    r8 = v10296;

    // 0x14186091d: shr r15, 0x3e
    r15 = t352;

    // 0x141860928: or r11b, r15b
    r11 = t353;

    // 0x14186092e: seta r9b
    r9 = t354;

    // 0x141860932: add edx, esi
    rdx = t355;

    // 0x14186093a: sete dl
    rdx = t356;

    // 0x14186093d: and sil, dl
    rsi = t357;

    // 0x141860940: or sil, r9b
    rsi = t358;

    // 0x141860945: mov r12, qword ptr [rbp - 0x58]
    r12 = v7487;

    // 0x141860949: mov r9, qword ptr [rbp - 0x48]
    r9 = v9947;

    // 0x141860951: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10024;

    // 0x14186095a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v10057;

    // 0x141860963: mov rdx, qword ptr [rbp - 0x28]
    rdx = v10092;

    // 0x14186096c: seta dl
    rdx = t359;

    // 0x14186096f: add ecx, eax
    rcx = t360;

    // 0x141860971: neg ecx
    rcx = t361;

    // 0x141860979: sete cl
    rcx = t362;

    // 0x14186097c: add r14b, r15b
    r14 = t353;

    // 0x14186097f: add r14b, sil
    r14 = t363;

    // 0x141860982: and al, cl
    rax = t364;

    // 0x141860984: or al, dl
    rax = t365;

    // 0x141860986: add al, r11b
    rax = t366;

    // 0x141860989: sub r14b, al
    r14 = t367;

    // 0x141860996: and rax, r8
    rax = t368;

    // 0x141860999: movzx ecx, r14b
    rcx = t369;

    // 0x14186099d: shl rcx, 0x3e
    rcx = t370;

    // 0x1418609a1: or rax, rcx
    rax = t371;

    // 0x1418609a4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8653;

    // 0x1418609a8: sub rcx, rax
    rcx = t372;

    // 0x1418609ab: mov rdx, qword ptr [rbp - 8]
    rdx = v10002;

    // 0x1418609b3: add rcx, rax
    rcx = v10532;

    // 0x1418609be: mov rax, qword ptr [rbp - 0x98]
    rax = v9099;

    // 0x1418609cd: mov rax, qword ptr [rbp - 0x90]
    rax = v9183;

    // 0x1418609d4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9787;

    // 0x1418609d8: sub rax, rcx
    rax = v10587;

    // 0x1418609df: add rax, rcx
    rax = v10589;

    // 0x141860a17: add rax, r10
    rax = t373;

    // 0x141860a1f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v9114;

    // 0x141860a23: mov rsi, qword ptr [rbp - 0x88]
    rsi = v9179;

    // 0x141860a2a: add rdx, rsi
    rdx = t374;

    // 0x141860a37: add rcx, rdx
    rcx = t375;

    // 0x141860a3a: add rcx, rax
    rcx = v10680;

    // 0x141860a54: add rax, rsi
    rax = v10668;

    // 0x141860a64: add rcx, r9
    rcx = t376;

    // 0x141860a6e: pop rbp
    rbp = v8613;

    // 0x1404706e8: mov rsp, r12
    rsp = v10383;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10398;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10411;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7229;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10424;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7344;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10555;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10574;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8105;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8140;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8178;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8288;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8313;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10603;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10771;

    // 0x14014ff7b: mov rax, rcx
    rax = v10765;

    // 0x14014ff88: mov r10, rsi
    r10 = v10899;

    // 0x14014ff8b: imul r10, r8
    r10 = t377;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10907;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t378;

    // 0x14014ff96: mov rcx, r10
    rcx = v10907;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t379;

    // 0x14014ff9d: shr rbx, cl
    rbx = t380;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10821;

    // 0x14014ffa3: xor rbx, r10
    rbx = t381;

    // 0x14014ffa6: imul rbx, r8
    rbx = t382;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t383;

    // 0x14014ffb1: or rax, r9
    rax = v10795;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t384;

    // 0x14014ffc9: neg rcx
    rcx = t385;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t386;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t387;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t388;

    // 0x14014fff8: imul rdx, rbx
    rdx = t389;

    // 0x140150003: sub r9, rdx
    r9 = t390;

    // 0x140150006: mov rdx, rax
    rdx = v10963;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t391;
    *(uint8_t*)0x7fff001fee4e = t392;
    *(uint8_t*)0x7fff001fee4d = t393;
    *(uint8_t*)0x7fff001fee4c = t394;
    *(uint8_t*)0x7fff001fee4b = t395;
    *(uint8_t*)0x7fff001fee4a = t396;
    *(uint8_t*)0x7fff001fee49 = t397;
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
    *(uint8_t*)0x7fff001fee77 = t398;
    *(uint8_t*)0x7fff001fee76 = t399;
    *(uint8_t*)0x7fff001fee75 = t400;
    *(uint8_t*)0x7fff001fee74 = t401;
    *(uint8_t*)0x7fff001fee73 = t402;
    *(uint8_t*)0x7fff001fee72 = t403;
    *(uint8_t*)0x7fff001fee71 = t404;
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
    *(uint8_t*)0x7fff001fee97 = t405;
    *(uint8_t*)0x7fff001fee96 = t406;
    *(uint8_t*)0x7fff001fee95 = t407;
    *(uint8_t*)0x7fff001fee94 = t408;
    *(uint8_t*)0x7fff001fee93 = t409;
    *(uint8_t*)0x7fff001fee92 = t410;
    *(uint8_t*)0x7fff001fee91 = t411;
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
    *(uint8_t*)0x7fff001feecf = t412;
    *(uint8_t*)0x7fff001feece = t413;
    *(uint8_t*)0x7fff001feecd = t414;
    *(uint8_t*)0x7fff001feecc = t415;
    *(uint8_t*)0x7fff001feecb = t416;
    *(uint8_t*)0x7fff001feeca = t417;
    *(uint8_t*)0x7fff001feec9 = t418;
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
    *(uint8_t*)0x7fff001fee27 = t419;
    *(uint8_t*)0x7fff001fee26 = t420;
    *(uint8_t*)0x7fff001fee25 = t421;
    *(uint8_t*)0x7fff001fee24 = t422;
    *(uint8_t*)0x7fff001fee23 = t423;
    *(uint8_t*)0x7fff001fee22 = t424;
    *(uint8_t*)0x7fff001fee21 = t425;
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
    *(uint8_t*)0x7fff001fef2f = t426;
    *(uint8_t*)0x7fff001fef2e = t427;
    *(uint8_t*)0x7fff001fef2d = t428;
    *(uint8_t*)0x7fff001fef2c = t429;
    *(uint8_t*)0x7fff001fef2b = t430;
    *(uint8_t*)0x7fff001fef2a = t431;
    *(uint8_t*)0x7fff001fef29 = t432;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t433;
    *(uint8_t*)0x7fff001fef3e = t434;
    *(uint8_t*)0x7fff001fef3d = t435;
    *(uint8_t*)0x7fff001fef3c = t436;
    *(uint8_t*)0x7fff001fef3b = t437;
    *(uint8_t*)0x7fff001fef3a = t438;
    *(uint8_t*)0x7fff001fef39 = t439;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t440;
    *(uint8_t*)0x7fff001fef46 = t441;
    *(uint8_t*)0x7fff001fef45 = t442;
    *(uint8_t*)0x7fff001fef44 = t443;
    *(uint8_t*)0x7fff001fef43 = t444;
    *(uint8_t*)0x7fff001fef42 = t445;
    *(uint8_t*)0x7fff001fef41 = t446;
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
    *(uint8_t*)0x7fff001fef67 = t447;
    *(uint8_t*)0x7fff001fef66 = t448;
    *(uint8_t*)0x7fff001fef65 = t449;
    *(uint8_t*)0x7fff001fef64 = t450;
    *(uint8_t*)0x7fff001fef63 = t451;
    *(uint8_t*)0x7fff001fef62 = t452;
    *(uint8_t*)0x7fff001fef61 = t453;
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
    *(uint8_t*)0x7fff001fef97 = t454;
    *(uint8_t*)0x7fff001fef96 = t455;
    *(uint8_t*)0x7fff001fef95 = t456;
    *(uint8_t*)0x7fff001fef94 = t457;
    *(uint8_t*)0x7fff001fef93 = t458;
    *(uint8_t*)0x7fff001fef92 = t459;
    *(uint8_t*)0x7fff001fef91 = t460;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t461;
    *(uint8_t*)0x7fff001fef9e = t462;
    *(uint8_t*)0x7fff001fef9d = t463;
    *(uint8_t*)0x7fff001fef9c = t464;
    *(uint8_t*)0x7fff001fef9b = t465;
    *(uint8_t*)0x7fff001fef9a = t466;
    *(uint8_t*)0x7fff001fef99 = t467;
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
    *(uint8_t*)0x7fff001fefb7 = t468;
    *(uint8_t*)0x7fff001fefb6 = t469;
    *(uint8_t*)0x7fff001fefb5 = t470;
    *(uint8_t*)0x7fff001fefb4 = t471;
    *(uint8_t*)0x7fff001fefb3 = t472;
    *(uint8_t*)0x7fff001fefb2 = t473;
    *(uint8_t*)0x7fff001fefb1 = t474;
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

    // 0x1403a56c1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140018bff: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140018c10: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1425d3b8f: push rbp
    *(uint8_t*)0x7fff001fee37 = t447;
    *(uint8_t*)0x7fff001fee36 = t448;
    *(uint8_t*)0x7fff001fee35 = t449;
    *(uint8_t*)0x7fff001fee34 = t450;
    *(uint8_t*)0x7fff001fee33 = t451;
    *(uint8_t*)0x7fff001fee32 = t452;
    *(uint8_t*)0x7fff001fee31 = t453;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1425d3b9e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x1d;
    *(uint8_t*)0x7fff001fed6e = 0x5;
    *(uint8_t*)0x7fff001fed6d = 0x87;
    *(uint8_t*)0x7fff001fed6c = 0x81;
    *(uint8_t*)0x7fff001fed6b = 0x73;
    *(uint8_t*)0x7fff001fed6a = 0x18;
    *(uint8_t*)0x7fff001fed69 = 0xd2;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x1425d3baa: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t475;
    *(uint8_t*)0x7fff001fedd6 = t476;
    *(uint8_t*)0x7fff001fedd5 = t477;
    *(uint8_t*)0x7fff001fedd4 = t478;
    *(uint8_t*)0x7fff001fedd3 = t479;
    *(uint8_t*)0x7fff001fedd2 = t480;
    *(uint8_t*)0x7fff001fedd1 = t481;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x1425d3bb3: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t482;
    *(uint8_t*)0x7fff001feda6 = t483;
    *(uint8_t*)0x7fff001feda5 = t484;
    *(uint8_t*)0x7fff001feda4 = t485;
    *(uint8_t*)0x7fff001feda3 = t486;
    *(uint8_t*)0x7fff001feda2 = t487;
    *(uint8_t*)0x7fff001feda1 = t488;
    *(uint64_t*)0x7fff001feda0 = v2818;

    // 0x1425d3be1: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x78843e82776aa33;

    // 0x1425d3bf4: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x78843e82776aa34;

    // 0x1425d3c1d: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v2907;

    // 0x1425d3c33: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = t489;
    *(uint8_t*)0x7fff001fed16 = t490;
    *(uint8_t*)0x7fff001fed15 = t491;
    *(uint8_t*)0x7fff001fed14 = t492;
    *(uint8_t*)0x7fff001fed13 = t493;
    *(uint8_t*)0x7fff001fed12 = t494;
    *(uint8_t*)0x7fff001fed11 = t495;
    *(uint64_t*)0x7fff001fed10 = v2940;

    // 0x1425d3c42: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t496;
    *(uint8_t*)0x7fff001fed7e = t497;
    *(uint8_t*)0x7fff001fed7d = t498;
    *(uint8_t*)0x7fff001fed7c = t499;
    *(uint8_t*)0x7fff001fed7b = t500;
    *(uint8_t*)0x7fff001fed7a = t501;
    *(uint8_t*)0x7fff001fed79 = t502;
    *(uint64_t*)0x7fff001fed78 = v2953;

    // 0x1425d3c51: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v2966;

    // 0x1425d3c5d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t503;
    *(uint8_t*)0x7fff001fed76 = t504;
    *(uint8_t*)0x7fff001fed75 = t505;
    *(uint8_t*)0x7fff001fed74 = t506;
    *(uint8_t*)0x7fff001fed73 = t507;
    *(uint8_t*)0x7fff001fed72 = t508;
    *(uint8_t*)0x7fff001fed71 = t509;
    *(uint64_t*)0x7fff001fed70 = v2979;

    // 0x1425d3c6c: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v2992;

    // 0x1425d3c78: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t510;
    *(uint8_t*)0x7fff001fed06 = t511;
    *(uint8_t*)0x7fff001fed05 = t512;
    *(uint8_t*)0x7fff001fed04 = t513;
    *(uint8_t*)0x7fff001fed03 = t514;
    *(uint8_t*)0x7fff001fed02 = t515;
    *(uint8_t*)0x7fff001fed01 = t516;
    *(uint64_t*)0x7fff001fed00 = v3005;

    // 0x1425d3c87: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t517;
    *(uint8_t*)0x7fff001fecfe = t518;
    *(uint8_t*)0x7fff001fecfd = t519;
    *(uint8_t*)0x7fff001fecfc = t520;
    *(uint8_t*)0x7fff001fecfb = t521;
    *(uint8_t*)0x7fff001fecfa = t522;
    *(uint8_t*)0x7fff001fecf9 = t523;
    *(uint64_t*)0x7fff001fecf8 = v3018;

    // 0x1425d3c96: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t524;
    *(uint8_t*)0x7fff001fed0e = t525;
    *(uint8_t*)0x7fff001fed0d = t526;
    *(uint8_t*)0x7fff001fed0c = t527;
    *(uint8_t*)0x7fff001fed0b = t528;
    *(uint8_t*)0x7fff001fed0a = t529;
    *(uint8_t*)0x7fff001fed09 = t530;
    *(uint64_t*)0x7fff001fed08 = v3031;

    // 0x1425d3ca5: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t531;
    *(uint8_t*)0x7fff001fed9e = t532;
    *(uint8_t*)0x7fff001fed9d = t533;
    *(uint8_t*)0x7fff001fed9c = t534;
    *(uint8_t*)0x7fff001fed9b = t535;
    *(uint8_t*)0x7fff001fed9a = t536;
    *(uint8_t*)0x7fff001fed99 = t537;
    *(uint64_t*)0x7fff001fed98 = v3044;

    // 0x1425d3cb4: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t538;
    *(uint8_t*)0x7fff001fedae = t539;
    *(uint8_t*)0x7fff001fedad = t540;
    *(uint8_t*)0x7fff001fedac = t541;
    *(uint8_t*)0x7fff001fedab = t542;
    *(uint8_t*)0x7fff001fedaa = t543;
    *(uint8_t*)0x7fff001feda9 = t544;
    *(uint64_t*)0x7fff001feda8 = v3057;

    // 0x1425d3cc3: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t545;
    *(uint8_t*)0x7fff001fecf6 = t546;
    *(uint8_t*)0x7fff001fecf5 = t547;
    *(uint8_t*)0x7fff001fecf4 = t548;
    *(uint8_t*)0x7fff001fecf3 = t549;
    *(uint8_t*)0x7fff001fecf2 = t550;
    *(uint8_t*)0x7fff001fecf1 = t551;
    *(uint64_t*)0x7fff001fecf0 = v3070;

    // 0x1425d3cd4: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fecef = t517;
    *(uint8_t*)0x7fff001fecee = t518;
    *(uint8_t*)0x7fff001feced = t519;
    *(uint8_t*)0x7fff001fecec = t520;
    *(uint8_t*)0x7fff001feceb = t521;
    *(uint8_t*)0x7fff001fecea = t522;
    *(uint8_t*)0x7fff001fece9 = t523;
    *(uint64_t*)0x7fff001fece8 = v3018;

    // 0x1425d3d0c: mov qword ptr [rcx + rax], rbx
    *(uint8_t*)0x7fff001fecef = t489;
    *(uint8_t*)0x7fff001fecee = t490;
    *(uint8_t*)0x7fff001feced = t491;
    *(uint8_t*)0x7fff001fecec = t492;
    *(uint8_t*)0x7fff001feceb = t493;
    *(uint8_t*)0x7fff001fecea = t494;
    *(uint8_t*)0x7fff001fece9 = t495;
    *(uint64_t*)0x7fff001fece8 = v2940;

    // 0x1425d3d44: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001fecef = t510;
    *(uint8_t*)0x7fff001fecee = t511;
    *(uint8_t*)0x7fff001feced = t512;
    *(uint8_t*)0x7fff001fecec = t513;
    *(uint8_t*)0x7fff001feceb = t514;
    *(uint8_t*)0x7fff001fecea = t515;
    *(uint8_t*)0x7fff001fece9 = t516;
    *(uint64_t*)0x7fff001fece8 = v3005;

    // 0x1425d3d7c: mov qword ptr [rcx + rax], r14
    *(uint64_t*)0x7fff001fece8 = v2907;

    // 0x1425d3db4: mov qword ptr [rcx + rax], r10
    *(uint8_t*)0x7fff001fecef = t496;
    *(uint8_t*)0x7fff001fecee = t497;
    *(uint8_t*)0x7fff001feced = t498;
    *(uint8_t*)0x7fff001fecec = t499;
    *(uint8_t*)0x7fff001feceb = t500;
    *(uint8_t*)0x7fff001fecea = t501;
    *(uint8_t*)0x7fff001fece9 = t502;
    *(uint64_t*)0x7fff001fece8 = v2953;

    // 0x1425d3dec: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001fecef = t538;
    *(uint8_t*)0x7fff001fecee = t539;
    *(uint8_t*)0x7fff001feced = t540;
    *(uint8_t*)0x7fff001fecec = t541;
    *(uint8_t*)0x7fff001feceb = t542;
    *(uint8_t*)0x7fff001fecea = t543;
    *(uint8_t*)0x7fff001fece9 = t544;
    *(uint64_t*)0x7fff001fece8 = v3057;

    // 0x1425d3e24: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x7fff001fecef = t524;
    *(uint8_t*)0x7fff001fecee = t525;
    *(uint8_t*)0x7fff001feced = t526;
    *(uint8_t*)0x7fff001fecec = t527;
    *(uint8_t*)0x7fff001feceb = t528;
    *(uint8_t*)0x7fff001fecea = t529;
    *(uint8_t*)0x7fff001fece9 = t530;
    *(uint64_t*)0x7fff001fece8 = v3031;

    // 0x1425d3e63: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fecef = t552;
    *(uint8_t*)0x7fff001fecee = t553;
    *(uint8_t*)0x7fff001feced = t554;
    *(uint8_t*)0x7fff001fecec = t555;
    *(uint8_t*)0x7fff001feceb = t556;
    *(uint8_t*)0x7fff001fecea = t557;
    *(uint8_t*)0x7fff001fece9 = t558;
    *(uint64_t*)0x7fff001fece8 = v3519;

    // 0x1425d3ebe: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3612;

    // 0x1425d3edc: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3642;

    // 0x1425d3efb: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3674;

    // 0x1425d3f13: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2875;

    // 0x1425d3f1b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3724;

    // 0x1425d3f2f: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2833;

    // 0x1425d3f33: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xfd032352e65ea68c;

    // 0x1425d3f56: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v3610;

    // 0x1425d3f5d: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3801;

    // 0x1425d3f81: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3858;

    // 0x1425d3fa9: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3773;

    // 0x1425d3ffa: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x1425d403a: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v4105;

    // 0x1425d405e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t559;
    *(uint8_t*)0x7fff001fed2e = t560;
    *(uint8_t*)0x7fff001fed2d = t561;
    *(uint8_t*)0x7fff001fed2c = t562;
    *(uint8_t*)0x7fff001fed2b = t563;
    *(uint8_t*)0x7fff001fed2a = t564;
    *(uint8_t*)0x7fff001fed29 = t565;
    *(uint64_t*)0x7fff001fed28 = v4145;

    // 0x1425d40b2: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t566;
    *(uint8_t*)0x7fff001fed36 = t567;
    *(uint8_t*)0x7fff001fed35 = t568;
    *(uint8_t*)0x7fff001fed34 = t569;
    *(uint8_t*)0x7fff001fed33 = t570;
    *(uint8_t*)0x7fff001fed32 = t571;
    *(uint8_t*)0x7fff001fed31 = t572;
    *(uint64_t*)0x7fff001fed30 = v4229;

    // 0x1425d40f9: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t573;
    *(uint8_t*)0x7fff001fed3e = t574;
    *(uint8_t*)0x7fff001fed3d = t575;
    *(uint8_t*)0x7fff001fed3c = t576;
    *(uint8_t*)0x7fff001fed3b = t577;
    *(uint8_t*)0x7fff001fed3a = t578;
    *(uint8_t*)0x7fff001fed39 = t579;
    *(uint64_t*)0x7fff001fed38 = v4321;

    // 0x1425d4103: mov edi, eax
    *(bytes<0>*)<sym> = t580;

    // 0x1425d4105: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = t581;
    *(uint32_t*)0x7fff001fed94 = t580;

    // 0x1425d413f: mov qword ptr [r10 + rcx], r8
    *(uint64_t*)0x7fff001fece8 = v4395;

    // 0x1425d4189: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t582;
    *(uint8_t*)0x7fff001fed86 = t583;
    *(uint8_t*)0x7fff001fed85 = t584;
    *(uint8_t*)0x7fff001fed84 = t585;
    *(uint8_t*)0x7fff001fed83 = t586;
    *(uint8_t*)0x7fff001fed82 = t587;
    *(uint8_t*)0x7fff001fed81 = t588;
    *(uint64_t*)0x7fff001fed80 = v4353;

    // 0x1425d41cc: movzx edx, dl
    *(bytes<0>*)<sym> = t589;
    *(bytes<0>*)<sym> = t590;

    // 0x1425d41cf: mov dword ptr [rbp - 0xa0], edx
    *(uint8_t*)0x7fff001fed93 = t591;
    *(uint8_t*)0x7fff001fed92 = t592;
    *(uint8_t*)0x7fff001fed91 = t593;
    *(uint8_t*)0x7fff001fed90 = v4568;
    *(uint32_t*)0x7fff001fed90 = v4569;

    // 0x1425d41d5: and edx, edi
    *(bytes<0>*)<sym> = t594;

    // 0x1425d41da: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t595;
    *(uint8_t*)0x7fff001fee16 = t596;
    *(uint8_t*)0x7fff001fee15 = t597;
    *(uint8_t*)0x7fff001fee14 = t598;
    *(uint8_t*)0x7fff001fee13 = t599;
    *(uint8_t*)0x7fff001fee12 = t600;
    *(uint8_t*)0x7fff001fee11 = t601;
    *(uint64_t*)0x7fff001fee10 = v4580;

    // 0x1425d41e3: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t602;
    *(uint8_t*)0x7fff001fed46 = t603;
    *(uint8_t*)0x7fff001fed45 = t604;
    *(uint8_t*)0x7fff001fed44 = t605;
    *(uint8_t*)0x7fff001fed43 = t606;
    *(uint8_t*)0x7fff001fed42 = t607;
    *(uint8_t*)0x7fff001fed41 = t608;
    *(uint64_t*)0x7fff001fed40 = v4607;

    // 0x1425d421d: mov qword ptr [rcx + r11], r13
    *(uint64_t*)0x7fff001fece8 = v4088;

    // 0x1425d4238: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t609;
    *(uint8_t*)0x7fff001fed4e = t610;
    *(uint8_t*)0x7fff001fed4d = t611;
    *(uint8_t*)0x7fff001fed4c = t612;
    *(uint8_t*)0x7fff001fed4b = t613;
    *(uint8_t*)0x7fff001fed4a = t614;
    *(uint8_t*)0x7fff001fed49 = t615;
    *(uint64_t*)0x7fff001fed48 = v4700;

    // 0x1425d4247: and ecx, esi
    *(bytes<0>*)<sym> = t616;

    // 0x1425d4249: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t617;
    *(uint8_t*)0x7fff001fed56 = t618;
    *(uint8_t*)0x7fff001fed55 = t619;
    *(uint8_t*)0x7fff001fed54 = t620;
    *(uint8_t*)0x7fff001fed53 = t621;
    *(uint8_t*)0x7fff001fed52 = t622;
    *(uint8_t*)0x7fff001fed51 = t623;
    *(uint64_t*)0x7fff001fed50 = v4723;

    // 0x1425d4284: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t624;
    *(uint8_t*)0x7fff001fede6 = t625;
    *(uint8_t*)0x7fff001fede5 = t626;
    *(uint8_t*)0x7fff001fede4 = t627;
    *(uint8_t*)0x7fff001fede3 = t628;
    *(uint8_t*)0x7fff001fede2 = t629;
    *(uint8_t*)0x7fff001fede1 = t630;
    *(uint64_t*)0x7fff001fede0 = v4802;

    // 0x1425d434f: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t631;
    *(uint8_t*)0x7fff001fee1e = t632;
    *(uint8_t*)0x7fff001fee1d = t633;
    *(uint8_t*)0x7fff001fee1c = t634;
    *(uint8_t*)0x7fff001fee1b = t635;
    *(uint8_t*)0x7fff001fee1a = t636;
    *(uint8_t*)0x7fff001fee19 = t637;
    *(uint64_t*)0x7fff001fee18 = v4756;

    // 0x1425d44fb: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5535;

    // 0x1425d450d: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5550;

    // 0x1425d4516: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5563;

    // 0x1425d4543: mov qword ptr [r8 + rbx - 0xf0], r13
    *(uint8_t*)0x7fff001fecef = 0x97;
    *(uint8_t*)0x7fff001fecee = 0xf5;
    *(uint8_t*)0x7fff001feced = 0xc7;
    *(uint8_t*)0x7fff001fecec = 0xcb;
    *(uint8_t*)0x7fff001feceb = 0x15;
    *(uint8_t*)0x7fff001fecea = 0xb2;
    *(uint8_t*)0x7fff001fece9 = 0xc8;
    *(uint64_t*)0x7fff001fece8 = v5302;

    // 0x1425d4561: cmp rsi, rax
    *(bytes<0>*)<sym> = t638;

    // 0x1425d458c: and r8d, edi
    *(bytes<0>*)<sym> = t639;

    // 0x1425d458f: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t640;
    *(uint8_t*)0x7fff001fed8e = t641;
    *(uint8_t*)0x7fff001fed8d = t642;
    *(uint8_t*)0x7fff001fed8c = t643;
    *(uint8_t*)0x7fff001fed8b = t644;
    *(uint8_t*)0x7fff001fed8a = t645;
    *(uint8_t*)0x7fff001fed89 = t646;
    *(uint64_t*)0x7fff001fed88 = v5707;

    // 0x1425d4680: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v5974;

    // 0x1425d46dd: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6bae60388e4b5ade;

    // 0x1425d481a: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6158;

    // 0x1425d48a5: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t647;
    *(uint8_t*)0x7fff001fee26 = t648;
    *(uint8_t*)0x7fff001fee25 = t649;
    *(uint8_t*)0x7fff001fee24 = t650;
    *(uint8_t*)0x7fff001fee23 = t651;
    *(uint8_t*)0x7fff001fee22 = t652;
    *(uint8_t*)0x7fff001fee21 = t653;
    *(uint64_t*)0x7fff001fee20 = v6643;

    // 0x1425d48d7: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t654;
    *(uint8_t*)0x7fff001fed66 = t655;
    *(uint8_t*)0x7fff001fed65 = t656;
    *(uint8_t*)0x7fff001fed64 = t657;
    *(uint8_t*)0x7fff001fed63 = t658;
    *(uint8_t*)0x7fff001fed62 = t659;
    *(uint8_t*)0x7fff001fed61 = t660;
    *(uint64_t*)0x7fff001fed60 = v6695;

    // 0x1425d4994: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x2f7efbb980;

    // 0x1425d499e: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xffffffd8719efbc1;

    // 0x1425d49b3: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v7035;

    // 0x1425d49dc: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t661;
    *(uint8_t*)0x7fff001fee16 = t662;
    *(uint8_t*)0x7fff001fee15 = t663;
    *(uint8_t*)0x7fff001fee14 = t664;
    *(uint8_t*)0x7fff001fee13 = t665;
    *(uint8_t*)0x7fff001fee12 = t666;
    *(uint8_t*)0x7fff001fee11 = t667;
    *(uint64_t*)0x7fff001fee10 = v7069;

    // 0x1425d49ea: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t668;
    *(uint8_t*)0x7fff001fedae = t669;
    *(uint8_t*)0x7fff001fedad = t670;
    *(uint8_t*)0x7fff001fedac = t671;
    *(uint8_t*)0x7fff001fedab = t672;
    *(uint8_t*)0x7fff001fedaa = t673;
    *(uint8_t*)0x7fff001feda9 = t674;
    *(uint64_t*)0x7fff001feda8 = v7107;

    // 0x1425d4a04: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v6599;

    // 0x1425d4a6e: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t675;
    *(uint8_t*)0x7fff001fee06 = t676;
    *(uint8_t*)0x7fff001fee05 = t677;
    *(uint8_t*)0x7fff001fee04 = t678;
    *(uint8_t*)0x7fff001fee03 = t679;
    *(uint8_t*)0x7fff001fee02 = t680;
    *(uint8_t*)0x7fff001fee01 = t681;
    *(uint64_t*)0x7fff001fee00 = v7227;

    // 0x1425d4b0f: mov qword ptr [r13], r12
    *(uint8_t*)0x7fff001fee47 = t682;
    *(uint8_t*)0x7fff001fee46 = t683;
    *(uint8_t*)0x7fff001fee45 = t684;
    *(uint8_t*)0x7fff001fee44 = t685;
    *(uint8_t*)0x7fff001fee43 = t686;
    *(uint8_t*)0x7fff001fee42 = t687;
    *(uint8_t*)0x7fff001fee41 = t688;
    *(uint64_t*)0x7fff001fee40 = v7419;

    // 0x1425d4b13: mov qword ptr [r13 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t689;
    *(uint8_t*)0x7fff001fee4e = t690;
    *(uint8_t*)0x7fff001fee4d = t691;
    *(uint8_t*)0x7fff001fee4c = t692;
    *(uint8_t*)0x7fff001fee4b = t693;
    *(uint8_t*)0x7fff001fee4a = t694;
    *(uint8_t*)0x7fff001fee49 = t695;
    *(uint64_t*)0x7fff001fee48 = v6879;

    // 0x1425d4b17: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t696;
    *(uint8_t*)0x7fff001fee76 = t697;
    *(uint8_t*)0x7fff001fee75 = t698;
    *(uint8_t*)0x7fff001fee74 = t699;
    *(uint8_t*)0x7fff001fee73 = t700;
    *(uint8_t*)0x7fff001fee72 = t701;
    *(uint8_t*)0x7fff001fee71 = t702;
    *(uint64_t*)0x7fff001fee70 = v7185;

    // 0x1425d4b1b: mov qword ptr [r13 + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = t703;
    *(uint8_t*)0x7fff001fee8e = t704;
    *(uint8_t*)0x7fff001fee8d = t705;
    *(uint8_t*)0x7fff001fee8c = t706;
    *(uint8_t*)0x7fff001fee8b = t707;
    *(uint8_t*)0x7fff001fee8a = t708;
    *(uint8_t*)0x7fff001fee89 = t709;
    *(uint64_t*)0x7fff001fee88 = v7229;

    // 0x1425d4b1f: mov qword ptr [r13 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t710;
    *(uint8_t*)0x7fff001fee96 = t711;
    *(uint8_t*)0x7fff001fee95 = t712;
    *(uint8_t*)0x7fff001fee94 = t713;
    *(uint8_t*)0x7fff001fee93 = t714;
    *(uint8_t*)0x7fff001fee92 = t715;
    *(uint8_t*)0x7fff001fee91 = t716;
    *(uint64_t*)0x7fff001fee90 = v7293;

    // 0x1425d4b23: mov qword ptr [r13 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t717;
    *(uint8_t*)0x7fff001feece = t718;
    *(uint8_t*)0x7fff001feecd = t719;
    *(uint8_t*)0x7fff001feecc = t720;
    *(uint8_t*)0x7fff001feecb = t721;
    *(uint8_t*)0x7fff001feeca = t722;
    *(uint8_t*)0x7fff001feec9 = t723;
    *(uint64_t*)0x7fff001feec8 = v7344;

    // 0x1425d4b30: and eax, ebx
    *(bytes<0>*)<sym> = t724;

    // 0x1425d4b5d: mov qword ptr [r13 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t725;
    *(uint8_t*)0x7fff001feeee = t726;
    *(uint8_t*)0x7fff001feeed = t727;
    *(uint8_t*)0x7fff001feeec = t728;
    *(uint8_t*)0x7fff001feeeb = t729;
    *(uint8_t*)0x7fff001feeea = t730;
    *(uint8_t*)0x7fff001feee9 = t731;
    *(uint64_t*)0x7fff001feee8 = v7551;

    // 0x1425d4bdb: or ebx, r10d
    *(bytes<0>*)<sym> = t732;

    // 0x1425d4bde: cmp rdx, rdi
    *(bytes<0>*)<sym> = t733;

    // 0x1425d4be1: adc r8d, r10d
    *(bytes<0>*)<sym> = t734;

    // 0x1425d4be7: cmp rdx, r9
    *(bytes<0>*)<sym> = t735;

    // 0x1425d4bea: sbb r8d, ebx
    *(bytes<0>*)<sym> = t736;

    // 0x1425d4c15: mov qword ptr [r13 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t737;
    *(uint8_t*)0x7fff001fef2e = t738;
    *(uint8_t*)0x7fff001fef2d = t739;
    *(uint8_t*)0x7fff001fef2c = t740;
    *(uint8_t*)0x7fff001fef2b = t741;
    *(uint8_t*)0x7fff001fef2a = t742;
    *(uint8_t*)0x7fff001fef29 = t743;
    *(uint64_t*)0x7fff001fef28 = v7822;

    // 0x1425d4c1c: mov eax, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t580;

    // 0x1425d4c36: movzx eax, al
    *(bytes<0>*)<sym> = t744;
    *(bytes<0>*)<sym> = t745;

    // 0x1425d4ce2: mov qword ptr [r13 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t746;
    *(uint8_t*)0x7fff001fef36 = t747;
    *(uint8_t*)0x7fff001fef35 = t748;
    *(uint8_t*)0x7fff001fef34 = t749;
    *(uint8_t*)0x7fff001fef33 = t750;
    *(uint8_t*)0x7fff001fef32 = t751;
    *(uint8_t*)0x7fff001fef31 = t752;
    *(uint64_t*)0x7fff001fef30 = v8039;

    // 0x1425d4d29: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t753;
    *(uint8_t*)0x7fff001fef3e = t754;
    *(uint8_t*)0x7fff001fef3d = t755;
    *(uint8_t*)0x7fff001fef3c = t756;
    *(uint8_t*)0x7fff001fef3b = t757;
    *(uint8_t*)0x7fff001fef3a = t758;
    *(uint8_t*)0x7fff001fef39 = t759;
    *(uint64_t*)0x7fff001fef38 = v8105;

    // 0x1425d4d49: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t760;
    *(uint8_t*)0x7fff001fef46 = t761;
    *(uint8_t*)0x7fff001fef45 = t762;
    *(uint8_t*)0x7fff001fef44 = t763;
    *(uint8_t*)0x7fff001fef43 = t764;
    *(uint8_t*)0x7fff001fef42 = t765;
    *(uint8_t*)0x7fff001fef41 = t766;
    *(uint64_t*)0x7fff001fef40 = v8140;

    // 0x1425d4d58: mov ecx, edi
    *(bytes<0>*)<sym> = t767;

    // 0x1425d4d6b: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t768;
    *(uint8_t*)0x7fff001fef66 = t769;
    *(uint8_t*)0x7fff001fef65 = t770;
    *(uint8_t*)0x7fff001fef64 = t771;
    *(uint8_t*)0x7fff001fef63 = t772;
    *(uint8_t*)0x7fff001fef62 = t773;
    *(uint8_t*)0x7fff001fef61 = t774;
    *(uint64_t*)0x7fff001fef60 = v8178;

    // 0x1425d4dcb: mov qword ptr [r12 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t775;
    *(uint8_t*)0x7fff001fef96 = t776;
    *(uint8_t*)0x7fff001fef95 = t777;
    *(uint8_t*)0x7fff001fef94 = t778;
    *(uint8_t*)0x7fff001fef93 = t779;
    *(uint8_t*)0x7fff001fef92 = t780;
    *(uint8_t*)0x7fff001fef91 = t781;
    *(uint64_t*)0x7fff001fef90 = v8288;

    // 0x1425d4de3: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t782;
    *(uint8_t*)0x7fff001fef9e = t783;
    *(uint8_t*)0x7fff001fef9d = t784;
    *(uint8_t*)0x7fff001fef9c = t785;
    *(uint8_t*)0x7fff001fef9b = t786;
    *(uint8_t*)0x7fff001fef9a = t787;
    *(uint8_t*)0x7fff001fef99 = t788;
    *(uint64_t*)0x7fff001fef98 = v8313;

    // 0x1425d4e1d: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t789;
    *(uint8_t*)0x7fff001fefb6 = t790;
    *(uint8_t*)0x7fff001fefb5 = t791;
    *(uint8_t*)0x7fff001fefb4 = t792;
    *(uint8_t*)0x7fff001fefb3 = t793;
    *(uint8_t*)0x7fff001fefb2 = t794;
    *(uint8_t*)0x7fff001fefb1 = t795;
    *(uint64_t*)0x7fff001fefb0 = v8408;

    // 0x1425d4e82: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8514;

    // 0x1418603c6: push rbp
    *(uint8_t*)0x7fff001fee37 = t796;
    *(uint8_t*)0x7fff001fee36 = t797;
    *(uint8_t*)0x7fff001fee35 = t798;
    *(uint8_t*)0x7fff001fee34 = t799;
    *(uint8_t*)0x7fff001fee33 = t800;
    *(uint8_t*)0x7fff001fee32 = t801;
    *(uint8_t*)0x7fff001fee31 = t802;
    *(uint64_t*)0x7fff001fee30 = v8613;

    // 0x1418603d9: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t803;
    *(uint8_t*)0x7fff001fee26 = t804;
    *(uint8_t*)0x7fff001fee25 = t805;
    *(uint8_t*)0x7fff001fee24 = t806;
    *(uint8_t*)0x7fff001fee23 = t807;
    *(uint8_t*)0x7fff001fee22 = t808;
    *(uint8_t*)0x7fff001fee21 = t809;
    *(uint64_t*)0x7fff001fee20 = v8640;

    // 0x141860406: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf96bb553ed8299a8;

    // 0x1418604a9: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t810;
    *(uint8_t*)0x7fff001fedf6 = t811;
    *(uint8_t*)0x7fff001fedf5 = t812;
    *(uint8_t*)0x7fff001fedf4 = t813;
    *(uint8_t*)0x7fff001fedf3 = t814;
    *(uint8_t*)0x7fff001fedf2 = t815;
    *(uint8_t*)0x7fff001fedf1 = t816;
    *(uint64_t*)0x7fff001fedf0 = v8653;

    // 0x1418604d3: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v8915;

    // 0x14186052e: cmp rbx, rdx
    *(bytes<0>*)<sym> = t817;

    // 0x14186053e: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9047;

    // 0x141860545: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9065;

    // 0x14186056d: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t818;
    *(uint8_t*)0x7fff001fed9e = t819;
    *(uint8_t*)0x7fff001fed9d = t820;
    *(uint8_t*)0x7fff001fed9c = t821;
    *(uint8_t*)0x7fff001fed9b = t822;
    *(uint8_t*)0x7fff001fed9a = t823;
    *(uint8_t*)0x7fff001fed99 = t824;
    *(uint64_t*)0x7fff001fed98 = v9099;

    // 0x141860578: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t825;
    *(uint8_t*)0x7fff001fedd6 = t826;
    *(uint8_t*)0x7fff001fedd5 = t827;
    *(uint8_t*)0x7fff001fedd4 = t828;
    *(uint8_t*)0x7fff001fedd3 = t829;
    *(uint8_t*)0x7fff001fedd2 = t830;
    *(uint8_t*)0x7fff001fedd1 = t831;
    *(uint64_t*)0x7fff001fedd0 = v9114;

    // 0x141860581: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t832;
    *(uint8_t*)0x7fff001fee1e = t833;
    *(uint8_t*)0x7fff001fee1d = t834;
    *(uint8_t*)0x7fff001fee1c = t835;
    *(uint8_t*)0x7fff001fee1b = t836;
    *(uint8_t*)0x7fff001fee1a = t837;
    *(uint8_t*)0x7fff001fee19 = t838;
    *(uint64_t*)0x7fff001fee18 = v9127;

    // 0x14186058a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t839;
    *(uint8_t*)0x7fff001fee16 = t840;
    *(uint8_t*)0x7fff001fee15 = t841;
    *(uint8_t*)0x7fff001fee14 = t842;
    *(uint8_t*)0x7fff001fee13 = t843;
    *(uint8_t*)0x7fff001fee12 = t844;
    *(uint8_t*)0x7fff001fee11 = t845;
    *(uint64_t*)0x7fff001fee10 = v9140;

    // 0x141860593: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t846;
    *(uint8_t*)0x7fff001fee0e = t847;
    *(uint8_t*)0x7fff001fee0d = t848;
    *(uint8_t*)0x7fff001fee0c = t849;
    *(uint8_t*)0x7fff001fee0b = t850;
    *(uint8_t*)0x7fff001fee0a = t851;
    *(uint8_t*)0x7fff001fee09 = t852;
    *(uint64_t*)0x7fff001fee08 = v9153;

    // 0x14186059f: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t853;
    *(uint8_t*)0x7fff001fedb6 = t854;
    *(uint8_t*)0x7fff001fedb5 = t855;
    *(uint8_t*)0x7fff001fedb4 = t856;
    *(uint8_t*)0x7fff001fedb3 = t857;
    *(uint8_t*)0x7fff001fedb2 = t858;
    *(uint8_t*)0x7fff001fedb1 = t859;
    *(uint64_t*)0x7fff001fedb0 = v9166;

    // 0x1418605bb: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t860;
    *(uint8_t*)0x7fff001feda6 = t861;
    *(uint8_t*)0x7fff001feda5 = t862;
    *(uint8_t*)0x7fff001feda4 = t863;
    *(uint8_t*)0x7fff001feda3 = t864;
    *(uint8_t*)0x7fff001feda2 = t865;
    *(uint8_t*)0x7fff001feda1 = t866;
    *(uint64_t*)0x7fff001feda0 = v9183;

    // 0x1418605d0: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9198;

    // 0x141860630: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v9179;

    // 0x141860665: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t867;
    *(uint8_t*)0x7fff001fee26 = t868;
    *(uint8_t*)0x7fff001fee25 = t869;
    *(uint8_t*)0x7fff001fee24 = t870;
    *(uint8_t*)0x7fff001fee23 = t871;
    *(uint8_t*)0x7fff001fee22 = t872;
    *(uint8_t*)0x7fff001fee21 = t873;
    *(uint64_t*)0x7fff001fee20 = v9369;

    // 0x141860676: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x9b;
    *(uint8_t*)0x7fff001fede6 = 0x3b;
    *(uint8_t*)0x7fff001fede5 = 0x61;
    *(uint8_t*)0x7fff001fede4 = 0xa;
    *(uint8_t*)0x7fff001fede3 = 0x5a;
    *(uint8_t*)0x7fff001fede2 = 0xbe;
    *(uint8_t*)0x7fff001fede1 = 0x9d;
    *(uint64_t*)0x7fff001fede0 = v8655;

    // 0x14186068a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x14;
    *(uint8_t*)0x7fff001fedc1 = 0xff;
    *(uint64_t*)0x7fff001fedc0 = v9418;

    // 0x1418607b0: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v7487;

    // 0x1418607b4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7e8e2d2705d0ec6c;

    // 0x1418607c5: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9787;

    // 0x14186084d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t874;
    *(uint8_t*)0x7fff001fedee = t875;
    *(uint8_t*)0x7fff001feded = t876;
    *(uint8_t*)0x7fff001fedec = t877;
    *(uint8_t*)0x7fff001fedeb = t878;
    *(uint8_t*)0x7fff001fedea = t879;
    *(uint8_t*)0x7fff001fede9 = t880;
    *(uint64_t*)0x7fff001fede8 = v9947;

    // 0x14186086b: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v10002;

    // 0x141860876: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10024;

    // 0x141860888: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t881;
    *(uint8_t*)0x7fff001fee16 = t882;
    *(uint8_t*)0x7fff001fee15 = t883;
    *(uint8_t*)0x7fff001fee14 = t884;
    *(uint8_t*)0x7fff001fee13 = t885;
    *(uint8_t*)0x7fff001fee12 = t886;
    *(uint8_t*)0x7fff001fee11 = t887;
    *(uint64_t*)0x7fff001fee10 = v10057;

    // 0x14186089e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10092;

    // 0x1418608a9: or eax, r15d
    *(bytes<0>*)<sym> = t888;

    // 0x1418608ac: lea r8d, [r14 + r15]
    *(bytes<0>*)<sym> = t888;

    // 0x1418608c0: and ebx, edi
    *(bytes<0>*)<sym> = t889;

    // 0x1418608d9: lea r11d, [rcx + rdx]
    *(bytes<0>*)<sym> = t890;

    // 0x1418608dd: or ecx, edx
    *(bytes<0>*)<sym> = t890;

    // 0x1418608e1: cmp eax, ebx
    *(bytes<0>*)<sym> = t891;

    // 0x1418608e9: cmp r8d, ebx
    *(bytes<0>*)<sym> = t891;

    // 0x141860901: mov qword ptr [rbx + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10238;

    // 0x141860905: add r11d, esi
    *(bytes<0>*)<sym> = t892;

    // 0x14186090b: and ebx, edi
    *(bytes<0>*)<sym> = t893;

    // 0x14186090d: sub r11d, ecx
    *(bytes<0>*)<sym> = t894;

    // 0x141860910: sub r11d, eax
    *(bytes<0>*)<sym> = t895;

    // 0x141860913: and edi, r11d
    *(bytes<0>*)<sym> = t896;

    // 0x14186092b: cmp r9d, ebx
    *(bytes<0>*)<sym> = t897;

    // 0x141860932: add edx, esi
    *(bytes<0>*)<sym> = t898;

    // 0x141860934: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t899;

    // 0x141860943: cmp edi, ebx
    *(bytes<0>*)<sym> = t900;

    // 0x14186094d: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t901;
    *(uint8_t*)0x7fff001fee46 = t902;
    *(uint8_t*)0x7fff001fee45 = t903;
    *(uint8_t*)0x7fff001fee44 = t904;
    *(uint8_t*)0x7fff001fee43 = t905;
    *(uint8_t*)0x7fff001fee42 = t906;
    *(uint8_t*)0x7fff001fee41 = t907;
    *(uint64_t*)0x7fff001fee40 = v10385;

    // 0x141860955: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v10398;

    // 0x14186095e: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t908;
    *(uint8_t*)0x7fff001fee76 = t909;
    *(uint8_t*)0x7fff001fee75 = t910;
    *(uint8_t*)0x7fff001fee74 = t911;
    *(uint8_t*)0x7fff001fee73 = t912;
    *(uint8_t*)0x7fff001fee72 = t913;
    *(uint8_t*)0x7fff001fee71 = t914;
    *(uint64_t*)0x7fff001fee70 = v10411;

    // 0x141860967: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v10424;

    // 0x14186096f: add ecx, eax
    *(bytes<0>*)<sym> = t915;

    // 0x141860971: neg ecx
    *(bytes<0>*)<sym> = t916;

    // 0x141860973: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t917;

    // 0x141860999: movzx ecx, r14b
    *(bytes<0>*)<sym> = t918;
    *(bytes<0>*)<sym> = t919;

    // 0x1418609b6: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t920;
    *(uint8_t*)0x7fff001fef2e = t921;
    *(uint8_t*)0x7fff001fef2d = t922;
    *(uint8_t*)0x7fff001fef2c = t923;
    *(uint8_t*)0x7fff001fef2b = t924;
    *(uint8_t*)0x7fff001fef2a = t925;
    *(uint8_t*)0x7fff001fef29 = t926;
    *(uint64_t*)0x7fff001fef28 = v10555;

    // 0x1418609c5: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t927;
    *(uint8_t*)0x7fff001fef36 = t928;
    *(uint8_t*)0x7fff001fef35 = t929;
    *(uint8_t*)0x7fff001fef34 = t930;
    *(uint8_t*)0x7fff001fef33 = t931;
    *(uint8_t*)0x7fff001fef32 = t932;
    *(uint8_t*)0x7fff001fef31 = t933;
    *(uint64_t*)0x7fff001fef30 = v10574;

    // 0x1418609e2: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10603;

    // 0x141860a05: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10633;

    // 0x141860a3d: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t934;
    *(uint8_t*)0x7fff001fefe6 = t935;
    *(uint8_t*)0x7fff001fefe5 = t936;
    *(uint8_t*)0x7fff001fefe4 = t937;
    *(uint8_t*)0x7fff001fefe3 = t938;
    *(uint8_t*)0x7fff001fefe2 = t939;
    *(uint8_t*)0x7fff001fefe1 = t940;
    *(uint64_t*)0x7fff001fefe0 = v10688;

    // 0x1404706eb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x1404706f0;

    // 0x1404706f8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x6;
    *(uint64_t*)0x7fff001feff8 = 0x1404706fc;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v10777;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t941;
    *(uint8_t*)0x7fff001fefee = t942;
    *(uint8_t*)0x7fff001fefed = t943;
    *(uint8_t*)0x7fff001fefec = t944;
    *(uint8_t*)0x7fff001fefeb = t945;
    *(uint8_t*)0x7fff001fefea = t946;
    *(uint8_t*)0x7fff001fefe9 = t947;
    *(uint64_t*)0x7fff001fefe8 = v10785;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t948;
    *(uint8_t*)0x7fff001fefe6 = t949;
    *(uint8_t*)0x7fff001fefe5 = t950;
    *(uint8_t*)0x7fff001fefe4 = t951;
    *(uint8_t*)0x7fff001fefe3 = t952;
    *(uint8_t*)0x7fff001fefe2 = t953;
    *(uint8_t*)0x7fff001fefe1 = t954;
    *(uint64_t*)0x7fff001fefe0 = v10817;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t955;
    *(uint8_t*)0x7fff001fefde = t956;
    *(uint8_t*)0x7fff001fefdd = t957;
    *(uint8_t*)0x7fff001fefdc = t958;
    *(uint8_t*)0x7fff001fefdb = t959;
    *(uint8_t*)0x7fff001fefda = t960;
    *(uint8_t*)0x7fff001fefd9 = t961;
    *(uint64_t*)0x7fff001fefd8 = v10815;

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
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t978;
    *(uint8_t*)0x0 = t978;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t979;
    *(uint8_t*)0x0 = t979;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t980;
    *(uint8_t*)0x0 = t980;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t981;
    *(uint8_t*)0x0 = t981;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t982;
    *(uint8_t*)0x0 = t982;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t983;
    *(uint8_t*)0x0 = t983;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t984;
    *(uint8_t*)0x0 = t984;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t985;
    *(uint8_t*)0x0 = t985;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t986;
    *(uint8_t*)0x0 = t986;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t987;
    *(uint8_t*)0x0 = t987;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t988;
    *(uint8_t*)0x0 = t988;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t989;
    *(uint8_t*)0x0 = t989;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t990;
    *(uint8_t*)0x0 = t990;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t992;
    *(uint8_t*)0x0 = t992;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t993;
    *(uint8_t*)0x0 = t993;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t994;
    *(uint8_t*)0x0 = t994;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t995;
    *(uint8_t*)0x0 = t995;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t996;
    *(uint8_t*)0x0 = t996;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t997;
    *(uint8_t*)0x0 = t997;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t998;
    *(uint8_t*)0x0 = t998;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t999;
    *(uint8_t*)0x0 = t999;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1000;
    *(uint8_t*)0x0 = t1000;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1001;
    *(uint8_t*)0x0 = t1001;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1002;
    *(uint8_t*)0x0 = t1002;
```
