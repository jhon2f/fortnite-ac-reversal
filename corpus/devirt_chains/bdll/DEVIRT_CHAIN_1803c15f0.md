# Devirtualized pseudocode — chain bdll_1803c15f0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c15f0` |
| seed | `0x685b74c38fb7ccc7` |
| insns_emulated | `4000` |
| expected_insns | `2394` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x246ad67ca4f25144` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2285 |
| raw mem_writes | 5159 |
| stmts after lifting | 4560 |
| constant-only writes before fold | 2540 |
| constant-only writes after fold  | 2540 |
| byte-stores coalesced | 223 |
| stmts killed by DCE | 1868 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.04 |

## Final register state (meta.final_regs)

```
   rax = 0x610cf6aae75c0a2
   rcx = 0x2235c6c9054ff913
   rdx = 0x0
   r12 = 0x246ad67ca4f245b0
   r13 = 0xe94519700a2f03d3
   rsp = 0x7fff001fef78
   rip = 0x246ad67ca4f25146
```

## CSE common sub-expressions

```
    t1 = (v2835 * v2829)
    t2 = (v2901 * v2899)
    t3 = (v2916 + v2931)
    t4 = (v3248 & v3244)
    t5 = (v2846 + 0x10)
    t6 = (v3257 & v3244)
    t7 = (v3283 >> 0x21)
    t8 = zext<?>(v3300)
    t9 = (v3301 << 0x21)
   t10 = (v3309 | v3276)
   t11 = (v3332 - v3316)
   t12 = (v3334 + v3325)
   t13 = (v3350 - v3316)
   t14 = (v3316 + v3360)
   t15 = (v3342 - v3360)
   t16 = (v3380 + v3372)
   t17 = (v3401 + v3058)
   t18 = (v3762 + v3045)
   t19 = (v3972 + v3401)
   t20 = (v3762 + v4126)
   t21 = (v3401 + v3019)
   t22 = (v3762 + v2978)
   t23 = zext<?>(v4879)
   t24 = zext<?>(v4882)
   t25 = zext<?>(v4890)
   t26 = zext<?>(v4893)
   t27 = (v4901 >> 0x1c)
   t28 = zext<?>(v4912)
   t29 = zext<?>(v4915)
   t30 = zext<?>(v4931)
   t31 = zext<?>(v4934)
   t32 = (v4935 << 0x1c)
   t33 = (v4894 | v4945)
   t34 = zext<?>(v4959)
   t35 = (v4967 >> 0x38)
   t36 = zext<?>(v4984)
   t37 = concat(extract<63:8>(v4985), (extract<7:0>(v4969) + zext<?>(v4978)))
   t38 = zext<?>(v4996)
   t39 = (v4997 << 0x38)
   t40 = (v4952 & v5006)
   t41 = (v5008 | v4999)
   t42 = (v5059 - v5015)
   t43 = zext<?>(v5086)
   t44 = zext<?>(v5089)
   t45 = zext<?>(v5105)
   t46 = (v5106 << 0x1c)
   t47 = (v5090 | v5137)
   t48 = zext<?>(v5151)
   t49 = concat(extract<63:8>(v4969), (extract<7:0>(v4969) + zext<?>(v5161)))
   t50 = zext<?>(v5176)
   t51 = (v5177 << 0x38)
   t52 = (v5144 & v5186)
   t53 = (v5188 | v5179)
   t54 = (v5204 - v5195)
   t55 = (v5220 >> 0x24)
   t56 = (0xc + v5218)
   t57 = (v5229 & v5231)
   t58 = zext<?>(v5248)
   t59 = (v5249 << 0x24)
   t60 = (v5233 - v5202)
   t61 = (v5285 + v5278)
   t62 = zext<?>(v5307)
   t63 = zext<?>(v5312)
   t64 = zext<?>(v5320)
   t65 = zext<?>(v5323)
   t66 = (v5331 >> 0x1c)
   t67 = zext<?>(v5342)
   t68 = zext<?>(v5345)
   t69 = zext<?>(v5361)
   t70 = (v5362 << 0x1c)
   t71 = (v5324 | v5372)
   t72 = zext<?>(v5386)
   t73 = (v5394 >> 0x38)
   t74 = concat(extract<63:8>(v5396), (extract<7:0>(v5396) + zext<?>(v5405)))
   t75 = zext<?>(v5424)
   t76 = (v5425 << 0x38)
   t77 = (v5379 & v5186)
   t78 = (v5434 | v5427)
   t79 = (v5448 - v5441)
   t80 = (v6120 + v5441)
   t81 = (v6134 - v6124)
   t82 = (v6157 - v6124)
   t83 = (v6159 + v6150)
   t84 = (v6167 - v6144)
   t85 = (v6183 + v6175)
   t86 = (v6144 + v6124)
   t87 = (v7960 ^ v7956)
   t88 = (v7962 * v7956)
   t89 = (v7973 >> 0x3c)
   t90 = (v7982 >> 0x20)
   t91 = (v7984 >> (zext<64>(extract<7:0>(v7975)) & 0x3f))
   t92 = (v7991 ^ v7969)
   t93 = (v8008 * v7956)
   t94 = (v8021 ^ v8019)
   t95 = (v8023 * v8019)
   t96 = (v8034 >> 0x3c)
   t97 = (v8043 >> 0x20)
   t98 = (v8045 >> (zext<64>(extract<7:0>(v8036)) & 0x3f))
   t99 = (v8052 ^ v8030)
  t100 = (v8059 * v8019)
  t101 = (v8015 ^ v8066)
  t102 = (v8079 ^ v8077)
  t103 = (v8081 * v8077)
  t104 = (v8092 >> 0x3c)
  t105 = (v8101 >> 0x20)
  t106 = (v8103 >> (zext<64>(extract<7:0>(v8094)) & 0x3f))
  t107 = (v8117 ^ v8070)
  t108 = (v8110 ^ v8088)
  t109 = (v8126 * v8077)
  t110 = (v8133 ^ v8066)
  t111 = (v8144 ^ v8137)
  t112 = (v8146 | v8119)
  t113 = (v8162 ^ v8160)
  t114 = (v8164 * v8160)
  t115 = (v8175 >> 0x3c)
  t116 = (v8184 >> 0x20)
  t117 = (v8186 >> (zext<64>(extract<7:0>(v8177)) & 0x3f))
  t118 = (v8193 ^ v8171)
  t119 = (v8200 * v8160)
  t120 = (v8207 ^ v8066)
  t121 = (v8218 ^ v8211)
  t122 = (v8220 | v8153)
  t123 = concat(0x0, ((v8267 == 1) ? 0x1 : 0x0))
  t124 = (v8280 ^ v8278)
  t125 = (v8282 * v8278)
  t126 = (v8293 >> 0x3c)
  t127 = (v8302 >> 0x20)
  t128 = (v8304 >> (zext<64>(extract<7:0>(v8295)) & 0x3f))
  t129 = (v8311 ^ v8289)
  t130 = (v8318 * v8278)
  t131 = (v8325 ^ v8066)
  t132 = (v8329 - v7098)
  t133 = (v8347 - v7474)
  t134 = (v8355 - v7723)
  t135 = (v8363 - v7942)
  t136 = (v8387 + v8379)
  t137 = (v8673 & v7958)
  t138 = (v8677 + v8677)
  t139 = (v8692 + v7958)
  t140 = (v8694 - v8684)
  t141 = (v8712 & v8714)
  t142 = (v8702 & v8714)
  t143 = (v8730 >> 0x24)
  t144 = (v8739 >> 0x23)
  t145 = zext<?>(v8748)
  t146 = zext<?>(v8766)
  t147 = (v8704 & v8714)
  t148 = zext<?>(v8790)
  t149 = zext<?>(v8799)
  t150 = (v8800 << 0x24)
  t151 = (v8808 | v8775)
  t152 = (v8835 - v8669)
  t153 = -(v8675)
  t154 = -(v8913)
  t155 = (v8940 + v8895)
  t156 = (v8948 - v8913)
  t157 = (v8956 - v8927)
  t158 = (v8972 + v8964)
  t159 = (v8982 + v8913)
  t160 = (v8927 + v8998)
  t161 = (v8990 + v9004)
  t162 = (v8917 - v9004)
  t163 = (v9069 - v8913)
  t164 = (v9092 - v8927)
  t165 = (v9100 - v8998)
  t166 = (v9006 + v9118)
  t167 = (v9108 - v9118)
  t168 = (v9299 + v9274)
  t169 = (v9291 ^ v3058)
  t170 = (v9274 - v9320)
  t171 = (v9324 + v9331)
  t172 = (v9301 - v9320)
  t173 = (v9351 - v9347)
  t174 = (v9369 + v9331)
  t175 = (v9376 - v9347)
  t176 = (v9388 - v9384)
  t177 = (v9404 + v9396)
  t178 = (v9320 + v9268)
  t179 = (v9414 + v9347)
  t180 = (v9422 + v9384)
  t181 = (v9980 * v9974)
  t182 = (v9987 + v3246)
  t183 = (v9974 * v10001)
  t184 = (v9778 + v2916)
  t185 = (v10015 + v10007)
  t186 = (v10017 + v10003)
  t187 = -(v10064)
  t188 = -(v10097)
  t189 = (v10144 + v3831)
  t190 = (v10146 + v9865)
  t191 = (v10154 - v9879)
  t192 = (v10203 * v10205)
  t193 = (v10226 * v10224)
  t194 = (v10228 + v10207)
  t195 = (v10220 * v10201)
  t196 = (v10244 * v10205)
  t197 = (v10205 * v10224)
  t198 = (v10246 + v10240)
  t199 = (v10250 + v10240)
  t200 = (v10232 + v10272)
  t201 = (v10262 - v10272)
  t202 = (v10317 * v10319)
  t203 = (v10333 * v10327)
  t204 = (v10335 + v10321)
  t205 = (v10319 * v10331)
  t206 = (v10347 + v2965)
  t207 = (v10327 * v10315)
  t208 = (v10359 + v10351)
  t209 = (v10493 * v10495)
  t210 = (v10507 * v10501)
  t211 = (v10509 + v10497)
  t212 = (v10495 * v10505)
  t213 = (v10521 + v9787)
  t214 = (v10501 * v10491)
  t215 = (v10537 + v10525)
  t216 = (v10539 + v10533)
  t217 = (v10821 + v8329)
  t218 = (v12349 ^ v12347)
  t219 = (v12351 * v12347)
  t220 = (v12362 >> 0x3c)
  t221 = (v12371 >> 0x20)
  t222 = (v12373 >> (zext<64>(extract<7:0>(v12364)) & 0x3f))
  t223 = (v12380 ^ v12358)
  t224 = (v12396 ^ v12394)
  t225 = (v12398 * v12394)
  t226 = (v12409 >> 0x3c)
  t227 = (v12418 >> 0x20)
  t228 = (v12420 >> (zext<64>(extract<7:0>(v12411)) & 0x3f))
  t229 = (v12387 * v12347)
  t230 = (v12427 ^ v12405)
  t231 = (v12438 * v12394)
  t232 = (v12434 ^ v12445)
  t233 = (v12458 ^ v12456)
  t234 = (v12460 * v12456)
  t235 = (v12471 >> 0x3c)
  t236 = (v12480 >> 0x20)
  t237 = (v12482 >> (zext<64>(extract<7:0>(v12473)) & 0x3f))
  t238 = (v12496 ^ v12449)
  t239 = (v12489 ^ v12467)
  t240 = (v12505 * v12456)
  t241 = (v12512 ^ v12445)
  t242 = (v12523 ^ v12516)
  t243 = (v12525 | v12498)
  t244 = concat(0x0, ((v12579 == 1) ? 0x1 : 0x0))
  t245 = (v12585 ^ v12583)
  t246 = (v12587 * v12583)
  t247 = (v12598 >> 0x3c)
  t248 = (v12607 >> 0x20)
  t249 = (v12609 >> (zext<64>(extract<7:0>(v12600)) & 0x3f))
  t250 = concat(0x0, (((v12579 == 1) ? 0x1 : 0x0) & 0x1))
  t251 = (v12616 ^ v12594)
  t252 = (v12630 * v12583)
  t253 = (v12637 ^ v12445)
  t254 = concat(0x0, ((v12663 == 1) ? 0x1 : 0x0))
  t255 = (v11298 ^ v12667)
  t256 = (v12669 * v12667)
  t257 = (v12680 >> 0x3c)
  t258 = (v12689 >> 0x20)
  t259 = (v12691 >> (zext<64>(extract<7:0>(v12682)) & 0x3f))
  t260 = zext<?>(v12706)
  t261 = zext<?>(v12709)
  t262 = (v12698 ^ v12676)
  t263 = (v12730 * v12667)
  t264 = (v12737 ^ v12445)
  t265 = (v12741 - v12748)
  t266 = (v12764 + v12756)
  t267 = (v12766 * v12717)
  t268 = (v12816 + v12748)
  t269 = (v12984 - v12820)
  t270 = (v13177 - v12820)
  t271 = (v13195 + v13187)
  t272 = (v13209 ^ v13205)
  t273 = (v13211 * v13205)
  t274 = (v13222 >> 0x3c)
  t275 = (v13231 >> 0x20)
  t276 = (v13233 >> (zext<64>(extract<7:0>(v13224)) & 0x3f))
  t277 = (v13249 ^ v13247)
  t278 = (v13251 * v13247)
  t279 = (v13262 >> 0x3c)
  t280 = (v13271 >> 0x20)
  t281 = (v13273 >> (zext<64>(extract<7:0>(v13264)) & 0x3f))
  t282 = (v13240 ^ v13218)
  t283 = (v13287 * v13205)
  t284 = (v13280 ^ v13258)
  t285 = (v13298 * v13247)
  t286 = (v13294 ^ v13305)
  t287 = (v13316 ^ v13309)
  t288 = (v13327 ^ v13325)
  t289 = (v13329 * v13325)
  t290 = (v13340 >> 0x3c)
  t291 = (v13349 >> 0x20)
  t292 = (v13351 >> (zext<64>(extract<7:0>(v13342)) & 0x3f))
  t293 = (v13358 ^ v13336)
  t294 = (v13365 * v13325)
  t295 = (v13372 ^ v13305)
  t296 = (v13383 ^ v13376)
  t297 = (v13394 ^ v13392)
  t298 = (v13396 * v13392)
  t299 = (v13407 >> 0x3c)
  t300 = (v13416 >> 0x20)
  t301 = (v13418 >> (zext<64>(extract<7:0>(v13409)) & 0x3f))
  t302 = (v13385 | v13318)
  t303 = (v13425 ^ v13403)
  t304 = (v13439 * v13392)
  t305 = (v13446 ^ v13305)
  t306 = (v13457 ^ v13450)
  t307 = (v13502 - v13494)
  t308 = (v13459 | v13432)
  t309 = concat(0x0, ((v13541 == 1) ? 0x1 : 0x0))
  t310 = (v13207 ^ v13547)
  t311 = (v13549 * v13547)
  t312 = (v13560 >> 0x3c)
  t313 = (v13569 >> 0x20)
  t314 = (v13571 >> (zext<64>(extract<7:0>(v13562)) & 0x3f))
  t315 = (v13578 ^ v13556)
  t316 = (v13592 * v13547)
  t317 = (v13599 ^ v13305)
  t318 = (v13603 - v12820)
  t319 = (v13642 + v13634)
  t320 = (v13494 + v11095)
  t321 = (v13668 + v13660)
  t322 = (v13737 | v13762)
  t323 = (v13716 * v13782)
  t324 = (v13762 | v13735)
  t325 = zext<?>(v13868)
  t326 = zext<?>(v13873)
  t327 = zext<?>(v13883)
  t328 = zext<?>(v13886)
  t329 = zext<?>(v13894)
  t330 = zext<?>(v13903)
  t331 = zext<?>(v13912)
  t332 = zext<?>(v13920)
  t333 = zext<?>(v13929)
  t334 = zext<?>(v13938)
  t335 = zext<?>(v13947)
  t336 = (v13955 >> 0x18)
  t337 = zext<?>(v13964)
  t338 = zext<?>(v13967)
  t339 = (v13977 >> 0x17)
  t340 = zext<?>(v13986)
  t341 = concat(0x0, (((~(v14003) & ~(v14007)) == 1) ? 0x1 : 0x0))
  t342 = zext<?>(v14019)
  t343 = zext<?>(v14030)
  t344 = zext<?>(v14039)
  t345 = (v14040 << 0x18)
  t346 = (v13948 | v14050)
  t347 = zext<?>(v14064)
  t348 = zext<?>(v14072)
  t349 = (v14080 >> 0x30)
  t350 = (v13866 >> 0x2f)
  t351 = zext<?>(v14096)
  t352 = concat(0x0, (((~(v14113) & ~(v14117)) == 1) ? 0x1 : 0x0))
  t353 = zext<?>(v14138)
  t354 = zext<?>(v14146)
  t355 = concat(0x0, ((v14167 == 1) ? 0x1 : 0x0))
  t356 = zext<?>(v14171)
  t357 = zext<?>(v14179)
  t358 = zext<?>(v14187)
  t359 = concat(extract<63:16>(v14082), (extract<15:0>(v14082) + zext<?>(v14198)))
  t360 = zext<?>(v14240)
  t361 = (v14057 & v14249)
  t362 = zext<?>(v14258)
  t363 = (v14259 << 0x30)
  t364 = (v14276 + v14267)
  t365 = (v14312 * v14334)
  t366 = (v14322 - v14336)
  t367 = (v14403 * v14399)
  t368 = (v14417 * v14419)
  t369 = (v14451 * v14334)
  t370 = (v14334 | v12108)
  t371 = (v14497 | v14381)
  t372 = (v14504 * v14409)
  t373 = (v14515 * v14401)
  t374 = (v14521 * v14401)
  t375 = (v14534 * v14532)
  t376 = (v14517 + v14511)
  t377 = (v14528 - v14511)
  t378 = (v14536 - v14511)
  t379 = (v14654 * v13782)
  t380 = (v14695 - v14459)
  t381 = (v13771 | v12108)
  t382 = (v15017 | v14381)
  t383 = (v15031 * v15024)
  t384 = (v15037 + v15033)
  t385 = (v15195 * v12710)
  t386 = (v15185 - v15203)
  t387 = (v15215 + v15207)
  t388 = (v15237 + v15229)
  t389 = (v15259 + v15251)
  t390 = (v15281 + v15273)
  t391 = (v15303 + v15203)
  t392 = (v15351 + v15343)
  t393 = (v15353 + v13693)
  t394 = (v15592 * v15579)
  t395 = (v15598 >> 0x20)
  t396 = (v15607 >> 0x3c)
  t397 = (v15616 >> (zext<64>(extract<7:0>(v15609)) & 0x3f))
  t398 = (v15618 ^ v15594)
  t399 = (v15636 * v15579)
  t400 = (v15600 >> (zext<64>(extract<7:0>(v15609)) & 0x3f))
  t401 = (v15643 ^ v15654)
  t402 = (v15647 ^ v15594)
  t403 = (v15663 * v15579)
  t404 = (v15670 ^ v15654)
  t405 = (v15681 * v15674)
  t406 = (v15687 ^ v15654)
  t407 = (v15689 ^ v15683)
  t408 = (v15703 * v15674)
  t409 = (v15709 ^ v15654)
  t410 = (v15711 ^ v15705)
  t411 = (v15736 * v15674)
  t412 = (v15742 ^ v15738)
  t413 = (v15751 * v15656)
  t414 = (v15757 - v15753)
  t415 = (v15767 * v15656)
  t416 = (v15773 - v15769)
  t417 = (v15783 - v15769)
  t418 = (v15793 * v15656)
  t419 = (v15799 - v15795)
  t420 = extract<63:56>(v2059)
  t421 = extract<55:48>(v2059)
  t422 = extract<47:40>(v2059)
  t423 = extract<39:32>(v2059)
  t424 = extract<31:24>(v2059)
  t425 = extract<23:16>(v2059)
  t426 = extract<15:8>(v2059)
  t427 = extract<63:56>(v2050)
  t428 = extract<55:48>(v2050)
  t429 = extract<47:40>(v2050)
  t430 = extract<39:32>(v2050)
  t431 = extract<31:24>(v2050)
  t432 = extract<23:16>(v2050)
  t433 = extract<15:8>(v2050)
  t434 = extract<63:56>(v2056)
  t435 = extract<55:48>(v2056)
  t436 = extract<47:40>(v2056)
  t437 = extract<39:32>(v2056)
  t438 = extract<31:24>(v2056)
  t439 = extract<23:16>(v2056)
  t440 = extract<15:8>(v2056)
  t441 = extract<63:56>(v2048)
  t442 = extract<55:48>(v2048)
  t443 = extract<47:40>(v2048)
  t444 = extract<39:32>(v2048)
  t445 = extract<31:24>(v2048)
  t446 = extract<23:16>(v2048)
  t447 = extract<15:8>(v2048)
  t448 = extract<63:56>(v2049)
  t449 = extract<55:48>(v2049)
  t450 = extract<47:40>(v2049)
  t451 = extract<39:32>(v2049)
  t452 = extract<31:24>(v2049)
  t453 = extract<23:16>(v2049)
  t454 = extract<15:8>(v2049)
  t455 = extract<63:56>(v2055)
  t456 = extract<55:48>(v2055)
  t457 = extract<47:40>(v2055)
  t458 = extract<39:32>(v2055)
  t459 = extract<31:24>(v2055)
  t460 = extract<23:16>(v2055)
  t461 = extract<15:8>(v2055)
  t462 = extract<63:56>(v2054)
  t463 = extract<55:48>(v2054)
  t464 = extract<47:40>(v2054)
  t465 = extract<39:32>(v2054)
  t466 = extract<31:24>(v2054)
  t467 = extract<23:16>(v2054)
  t468 = extract<15:8>(v2054)
  t469 = extract<63:56>(v2051)
  t470 = extract<55:48>(v2051)
  t471 = extract<47:40>(v2051)
  t472 = extract<39:32>(v2051)
  t473 = extract<31:24>(v2051)
  t474 = extract<23:16>(v2051)
  t475 = extract<15:8>(v2051)
  t476 = extract<63:56>(v2247)
  t477 = extract<55:48>(v2247)
  t478 = extract<47:40>(v2247)
  t479 = extract<39:32>(v2247)
  t480 = extract<31:24>(v2247)
  t481 = extract<23:16>(v2247)
  t482 = extract<15:8>(v2247)
  t483 = extract<63:56>(v2058)
  t484 = extract<55:48>(v2058)
  t485 = extract<47:40>(v2058)
  t486 = extract<39:32>(v2058)
  t487 = extract<31:24>(v2058)
  t488 = extract<23:16>(v2058)
  t489 = extract<15:8>(v2058)
  t490 = extract<63:56>(v2053)
  t491 = extract<55:48>(v2053)
  t492 = extract<47:40>(v2053)
  t493 = extract<39:32>(v2053)
  t494 = extract<31:24>(v2053)
  t495 = extract<23:16>(v2053)
  t496 = extract<15:8>(v2053)
  t497 = extract<63:56>(v2057)
  t498 = extract<55:48>(v2057)
  t499 = extract<47:40>(v2057)
  t500 = extract<39:32>(v2057)
  t501 = extract<31:24>(v2057)
  t502 = extract<23:16>(v2057)
  t503 = extract<15:8>(v2057)
  t504 = extract<63:56>(v2816)
  t505 = extract<55:48>(v2816)
  t506 = extract<47:40>(v2816)
  t507 = extract<39:32>(v2816)
  t508 = extract<31:24>(v2816)
  t509 = extract<23:16>(v2816)
  t510 = extract<15:8>(v2816)
  t511 = extract<63:56>(v2829)
  t512 = extract<55:48>(v2829)
  t513 = extract<47:40>(v2829)
  t514 = extract<39:32>(v2829)
  t515 = extract<31:24>(v2829)
  t516 = extract<23:16>(v2829)
  t517 = extract<15:8>(v2829)
  t518 = extract<63:56>(v2916)
  t519 = extract<55:48>(v2916)
  t520 = extract<47:40>(v2916)
  t521 = extract<39:32>(v2916)
  t522 = extract<31:24>(v2916)
  t523 = extract<23:16>(v2916)
  t524 = extract<15:8>(v2916)
  t525 = extract<63:56>(v2939)
  t526 = extract<55:48>(v2939)
  t527 = extract<47:40>(v2939)
  t528 = extract<39:32>(v2939)
  t529 = extract<31:24>(v2939)
  t530 = extract<23:16>(v2939)
  t531 = extract<15:8>(v2939)
  t532 = extract<63:56>(v2965)
  t533 = extract<55:48>(v2965)
  t534 = extract<47:40>(v2965)
  t535 = extract<39:32>(v2965)
  t536 = extract<31:24>(v2965)
  t537 = extract<23:16>(v2965)
  t538 = extract<15:8>(v2965)
  t539 = extract<63:56>(v2978)
  t540 = extract<55:48>(v2978)
  t541 = extract<47:40>(v2978)
  t542 = extract<39:32>(v2978)
  t543 = extract<31:24>(v2978)
  t544 = extract<23:16>(v2978)
  t545 = extract<15:8>(v2978)
  t546 = extract<63:56>(v2991)
  t547 = extract<55:48>(v2991)
  t548 = extract<47:40>(v2991)
  t549 = extract<39:32>(v2991)
  t550 = extract<31:24>(v2991)
  t551 = extract<23:16>(v2991)
  t552 = extract<15:8>(v2991)
  t553 = extract<63:56>(v3006)
  t554 = extract<55:48>(v3006)
  t555 = extract<47:40>(v3006)
  t556 = extract<39:32>(v3006)
  t557 = extract<31:24>(v3006)
  t558 = extract<23:16>(v3006)
  t559 = extract<15:8>(v3006)
  t560 = extract<63:56>(v3019)
  t561 = extract<55:48>(v3019)
  t562 = extract<47:40>(v3019)
  t563 = extract<39:32>(v3019)
  t564 = extract<31:24>(v3019)
  t565 = extract<23:16>(v3019)
  t566 = extract<15:8>(v3019)
  t567 = extract<63:56>(v3045)
  t568 = extract<55:48>(v3045)
  t569 = extract<47:40>(v3045)
  t570 = extract<39:32>(v3045)
  t571 = extract<31:24>(v3045)
  t572 = extract<23:16>(v3045)
  t573 = extract<15:8>(v3045)
  t574 = extract<63:56>(v3058)
  t575 = extract<55:48>(v3058)
  t576 = extract<47:40>(v3058)
  t577 = extract<39:32>(v3058)
  t578 = extract<31:24>(v3058)
  t579 = extract<23:16>(v3058)
  t580 = extract<15:8>(v3058)
  t581 = extract<63:56>(v3084)
  t582 = extract<55:48>(v3084)
  t583 = extract<47:40>(v3084)
  t584 = extract<39:32>(v3084)
  t585 = extract<31:24>(v3084)
  t586 = extract<23:16>(v3084)
  t587 = extract<15:8>(v3084)
  t588 = extract<63:56>(v2903)
  t589 = extract<55:48>(v2903)
  t590 = extract<47:40>(v2903)
  t591 = extract<39:32>(v2903)
  t592 = extract<31:24>(v2903)
  t593 = extract<23:16>(v2903)
  t594 = extract<15:8>(v2903)
  t595 = extract<63:56>(v3246)
  t596 = extract<55:48>(v3246)
  t597 = extract<47:40>(v3246)
  t598 = extract<39:32>(v3246)
  t599 = extract<31:24>(v3246)
  t600 = extract<23:16>(v3246)
  t601 = extract<15:8>(v3246)
  t602 = (v3276 - v3250)
  t603 = (extract<31:0>(v3285) + zext<?>(v3294))
  t604 = extract<31:0>(v4877)
  t605 = (v4879 & 0xfffffff)
  t606 = extract<31:0>((0x18 + v4877))
  t607 = (v4890 & 0xfffffff)
  t608 = extract<31:0>(v4905)
  t609 = (v4912 & 0xfffffff)
  t610 = (v4893 - v4882)
  t611 = (v4931 + zext<?>(v4925))
  t612 = (v4934 & 0xfffffff)
  t613 = (v4959 - v4915)
  t614 = extract<31:0>(v4969)
  t615 = (extract<7:0>(v4969) + zext<?>(v4978))
  t616 = zext<?>(v4995)
  t617 = extract<31:0>((0x20 + v4903))
  t618 = (v5086 & 0xfffffff)
  t619 = (v5089 - v4882)
  t620 = (extract<31:0>(v4905) + zext<?>(v5099))
  t621 = (v5105 & 0xfffffff)
  t622 = (v5151 - v4915)
  t623 = (extract<7:0>(v4969) + zext<?>(v5161))
  t624 = zext<?>(v5175)
  t625 = (v5233 - 0xc)
  t626 = (extract<31:0>(v5222) + zext<?>(v5242))
  t627 = extract<31:0>(v5305)
  t628 = (v5307 & 0xfffffff)
  t629 = extract<31:0>((0x30 + v5305))
  t630 = (v5320 & 0xfffffff)
  t631 = extract<31:0>(v5335)
  t632 = (v5342 & 0xfffffff)
  t633 = (v5323 - v5312)
  t634 = (extract<31:0>(v5335) + zext<?>(v5355))
  t635 = (v5361 & 0xfffffff)
  t636 = (v5386 - v5345)
  t637 = (extract<7:0>(v5396) + zext<?>(v5405))
  t638 = zext<?>(v5423)
  t639 = extract<63:56>(v8329)
  t640 = extract<55:48>(v8329)
  t641 = extract<47:40>(v8329)
  t642 = extract<39:32>(v8329)
  t643 = extract<31:24>(v8329)
  t644 = extract<23:16>(v8329)
  t645 = extract<15:8>(v8329)
  t646 = extract<63:56>(v8562)
  t647 = extract<55:48>(v8562)
  t648 = extract<47:40>(v8562)
  t649 = extract<39:32>(v8562)
  t650 = extract<31:24>(v8562)
  t651 = extract<23:16>(v8562)
  t652 = extract<15:8>(v8562)
  t653 = (extract<31:0>(v8741) & 0x401c259)
  t654 = (v8723 - v8716)
  t655 = (extract<31:0>(v8764) + zext<?>(v8758))
  t656 = (v8723 - v8775)
  t657 = (v8766 - (v8748 + zext<?>(v8784)))
  t658 = (v8790 + 0xa00e12c)
  t659 = extract<63:56>(v8815)
  t660 = extract<55:48>(v8815)
  t661 = extract<47:40>(v8815)
  t662 = extract<39:32>(v8815)
  t663 = extract<31:24>(v8815)
  t664 = extract<23:16>(v8815)
  t665 = extract<15:8>(v8815)
  t666 = extract<63:56>(v9481)
  t667 = extract<55:48>(v9481)
  t668 = extract<47:40>(v9481)
  t669 = extract<39:32>(v9481)
  t670 = extract<31:24>(v9481)
  t671 = extract<23:16>(v9481)
  t672 = extract<15:8>(v9481)
  t673 = extract<63:56>(v8865)
  t674 = extract<55:48>(v8865)
  t675 = extract<47:40>(v8865)
  t676 = extract<39:32>(v8865)
  t677 = extract<31:24>(v8865)
  t678 = extract<23:16>(v8865)
  t679 = extract<15:8>(v8865)
  t680 = extract<63:56>(v9153)
  t681 = extract<55:48>(v9153)
  t682 = extract<47:40>(v9153)
  t683 = extract<39:32>(v9153)
  t684 = extract<31:24>(v9153)
  t685 = extract<23:16>(v9153)
  t686 = extract<15:8>(v9153)
  t687 = extract<63:56>(v9442)
  t688 = extract<55:48>(v9442)
  t689 = extract<47:40>(v9442)
  t690 = extract<39:32>(v9442)
  t691 = extract<31:24>(v9442)
  t692 = extract<23:16>(v9442)
  t693 = extract<15:8>(v9442)
  t694 = extract<63:56>(v9585)
  t695 = extract<55:48>(v9585)
  t696 = extract<47:40>(v9585)
  t697 = extract<39:32>(v9585)
  t698 = extract<31:24>(v9585)
  t699 = extract<23:16>(v9585)
  t700 = extract<15:8>(v9585)
  t701 = extract<63:56>(v10039)
  t702 = extract<55:48>(v10039)
  t703 = extract<47:40>(v10039)
  t704 = extract<39:32>(v10039)
  t705 = extract<31:24>(v10039)
  t706 = extract<23:16>(v10039)
  t707 = extract<15:8>(v10039)
  t708 = extract<63:56>(v10078)
  t709 = extract<55:48>(v10078)
  t710 = extract<47:40>(v10078)
  t711 = extract<39:32>(v10078)
  t712 = extract<31:24>(v10078)
  t713 = extract<23:16>(v10078)
  t714 = extract<15:8>(v10078)
  t715 = extract<63:56>(v10111)
  t716 = extract<55:48>(v10111)
  t717 = extract<47:40>(v10111)
  t718 = extract<39:32>(v10111)
  t719 = extract<31:24>(v10111)
  t720 = extract<23:16>(v10111)
  t721 = extract<15:8>(v10111)
  t722 = extract<63:56>(v10296)
  t723 = extract<55:48>(v10296)
  t724 = extract<47:40>(v10296)
  t725 = extract<39:32>(v10296)
  t726 = extract<31:24>(v10296)
  t727 = extract<23:16>(v10296)
  t728 = extract<15:8>(v10296)
  t729 = extract<63:56>(v10375)
  t730 = extract<55:48>(v10375)
  t731 = extract<47:40>(v10375)
  t732 = extract<39:32>(v10375)
  t733 = extract<31:24>(v10375)
  t734 = extract<23:16>(v10375)
  t735 = extract<15:8>(v10375)
  t736 = extract<63:56>(v10559)
  t737 = extract<55:48>(v10559)
  t738 = extract<47:40>(v10559)
  t739 = extract<39:32>(v10559)
  t740 = extract<31:24>(v10559)
  t741 = extract<23:16>(v10559)
  t742 = extract<15:8>(v10559)
  t743 = extract<63:56>(v10829)
  t744 = extract<55:48>(v10829)
  t745 = extract<47:40>(v10829)
  t746 = extract<39:32>(v10829)
  t747 = extract<31:24>(v10829)
  t748 = extract<23:16>(v10829)
  t749 = extract<15:8>(v10829)
  t750 = extract<63:56>(v11068)
  t751 = extract<55:48>(v11068)
  t752 = extract<47:40>(v11068)
  t753 = extract<39:32>(v11068)
  t754 = extract<31:24>(v11068)
  t755 = extract<23:16>(v11068)
  t756 = extract<15:8>(v11068)
  t757 = extract<63:56>(v11108)
  t758 = extract<55:48>(v11108)
  t759 = extract<47:40>(v11108)
  t760 = extract<39:32>(v11108)
  t761 = extract<31:24>(v11108)
  t762 = extract<23:16>(v11108)
  t763 = extract<15:8>(v11108)
  t764 = extract<63:56>(v11121)
  t765 = extract<55:48>(v11121)
  t766 = extract<47:40>(v11121)
  t767 = extract<39:32>(v11121)
  t768 = extract<31:24>(v11121)
  t769 = extract<23:16>(v11121)
  t770 = extract<15:8>(v11121)
  t771 = extract<63:56>(v11215)
  t772 = extract<55:48>(v11215)
  t773 = extract<47:40>(v11215)
  t774 = extract<39:32>(v11215)
  t775 = extract<31:24>(v11215)
  t776 = extract<23:16>(v11215)
  t777 = extract<15:8>(v11215)
  t778 = extract<63:56>(v11272)
  t779 = extract<55:48>(v11272)
  t780 = extract<47:40>(v11272)
  t781 = extract<39:32>(v11272)
  t782 = extract<31:24>(v11272)
  t783 = extract<23:16>(v11272)
  t784 = extract<15:8>(v11272)
  t785 = extract<63:56>(v11285)
  t786 = extract<55:48>(v11285)
  t787 = extract<47:40>(v11285)
  t788 = extract<39:32>(v11285)
  t789 = extract<31:24>(v11285)
  t790 = extract<23:16>(v11285)
  t791 = extract<15:8>(v11285)
  t792 = extract<63:56>(v11300)
  t793 = extract<55:48>(v11300)
  t794 = extract<47:40>(v11300)
  t795 = extract<39:32>(v11300)
  t796 = extract<31:24>(v11300)
  t797 = extract<23:16>(v11300)
  t798 = extract<15:8>(v11300)
  t799 = extract<63:56>(v11313)
  t800 = extract<55:48>(v11313)
  t801 = extract<47:40>(v11313)
  t802 = extract<39:32>(v11313)
  t803 = extract<31:24>(v11313)
  t804 = extract<23:16>(v11313)
  t805 = extract<15:8>(v11313)
  t806 = (v12641 - v12648)
  t807 = (((v12579 == 1) ? 0x1 : 0x0) & 0x1)
  t808 = zext<?>(v12705)
  t809 = (extract<31:0>(v12665) & v12706)
  t810 = extract<63:56>(v12710)
  t811 = extract<55:48>(v12710)
  t812 = extract<47:40>(v12710)
  t813 = extract<39:32>(v12710)
  t814 = extract<31:24>(v12709)
  t815 = extract<23:16>(v12709)
  t816 = extract<15:8>(v12709)
  t817 = extract<63:56>(v13693)
  t818 = extract<55:48>(v13693)
  t819 = extract<47:40>(v13693)
  t820 = extract<39:32>(v13693)
  t821 = extract<31:24>(v13693)
  t822 = extract<23:16>(v13693)
  t823 = extract<15:8>(v13693)
  t824 = extract<63:56>(v13782)
  t825 = extract<55:48>(v13782)
  t826 = extract<47:40>(v13782)
  t827 = extract<39:32>(v13782)
  t828 = extract<31:24>(v13782)
  t829 = extract<23:16>(v13782)
  t830 = extract<15:8>(v13782)
  t831 = extract<63:56>(v13804)
  t832 = extract<55:48>(v13804)
  t833 = extract<47:40>(v13804)
  t834 = extract<39:32>(v13804)
  t835 = extract<31:24>(v13804)
  t836 = extract<23:16>(v13804)
  t837 = extract<15:8>(v13804)
  t838 = extract<63:56>(v13825)
  t839 = extract<55:48>(v13825)
  t840 = extract<47:40>(v13825)
  t841 = extract<39:32>(v13825)
  t842 = extract<31:24>(v13825)
  t843 = extract<23:16>(v13825)
  t844 = extract<15:8>(v13825)
  t845 = extract<63:56>(v13848)
  t846 = extract<55:48>(v13848)
  t847 = extract<47:40>(v13848)
  t848 = extract<39:32>(v13848)
  t849 = extract<31:24>(v13848)
  t850 = extract<23:16>(v13848)
  t851 = extract<15:8>(v13848)
  t852 = extract<31:0>(v13866)
  t853 = (v13868 & 0xffffff)
  t854 = (v13883 & 0x4ff913)
  t855 = (v13886 + v13886)
  t856 = (0x4ff913 + extract<31:0>(v13866))
  t857 = (v13903 & 0xffffff)
  t858 = -(v13894)
  t859 = (v13920 + extract<31:0>(v13866))
  t860 = (v13929 + 0x4ff913)
  t861 = (v13938 & 0xffffff)
  t862 = extract<31:0>(v13957)
  t863 = (v13964 & 0xffffff)
  t864 = (extract<31:0>(v13979) & 0xff8d920a)
  t865 = (v13947 - v13912)
  t866 = (v13912 - v13873)
  t867 = ((extract<31:0>(v13957) + 0xffc6c905) + zext<?>(v14013))
  t868 = (v14019 - v13986)
  t869 = (v14030 - extract<31:0>(v14009))
  t870 = (v14039 & 0xffffff)
  t871 = (v14019 & 0xffffff)
  t872 = (extract<31:0>(v14089) & 0x446b)
  t873 = (v14064 - v14072)
  t874 = (v13986 | extract<31:0>(v14009))
  t875 = -(v14138)
  t876 = (v14146 & 0xffffff)
  t877 = (extract<31:0>(v14169) & extract<31:0>(v14009))
  t878 = (v14171 | extract<31:0>(v14119))
  t879 = (v14179 + v14096)
  t880 = (v14072 - v13967)
  t881 = extract<63:56>(v14206)
  t882 = extract<55:48>(v14206)
  t883 = extract<47:40>(v14206)
  t884 = extract<39:32>(v14206)
  t885 = extract<31:24>(v14206)
  t886 = extract<23:16>(v14206)
  t887 = extract<15:8>(v14206)
  t888 = extract<63:56>(v14219)
  t889 = extract<55:48>(v14219)
  t890 = extract<47:40>(v14219)
  t891 = extract<39:32>(v14219)
  t892 = extract<31:24>(v14219)
  t893 = extract<23:16>(v14219)
  t894 = extract<15:8>(v14219)
  t895 = (extract<31:0>(v14232) - v14187)
  t896 = (v14240 + 0x2235)
  t897 = extract<63:56>(v14360)
  t898 = extract<55:48>(v14360)
  t899 = extract<47:40>(v14360)
  t900 = extract<39:32>(v14360)
  t901 = extract<31:24>(v14360)
  t902 = extract<23:16>(v14360)
  t903 = extract<15:8>(v14360)
  t904 = extract<63:56>(v14631)
  t905 = extract<55:48>(v14631)
  t906 = extract<47:40>(v14631)
  t907 = extract<39:32>(v14631)
  t908 = extract<31:24>(v14631)
  t909 = extract<23:16>(v14631)
  t910 = extract<15:8>(v14631)
  t911 = extract<63:56>(v14666)
  t912 = extract<55:48>(v14666)
  t913 = extract<47:40>(v14666)
  t914 = extract<39:32>(v14666)
  t915 = extract<31:24>(v14666)
  t916 = extract<23:16>(v14666)
  t917 = extract<15:8>(v14666)
  t918 = extract<63:56>(v14723)
  t919 = extract<55:48>(v14723)
  t920 = extract<47:40>(v14723)
  t921 = extract<39:32>(v14723)
  t922 = extract<31:24>(v14723)
  t923 = extract<23:16>(v14723)
  t924 = extract<15:8>(v14723)
  t925 = extract<63:56>(v15419)
  t926 = extract<55:48>(v15419)
  t927 = extract<47:40>(v15419)
  t928 = extract<39:32>(v15419)
  t929 = extract<31:24>(v15419)
  t930 = extract<23:16>(v15419)
  t931 = extract<15:8>(v15419)
  t932 = extract<63:56>(v15423)
  t933 = extract<55:48>(v15423)
  t934 = extract<47:40>(v15423)
  t935 = extract<39:32>(v15423)
  t936 = extract<31:24>(v15423)
  t937 = extract<23:16>(v15423)
  t938 = extract<15:8>(v15423)
  t939 = extract<63:56>(v15443)
  t940 = extract<55:48>(v15443)
  t941 = extract<47:40>(v15443)
  t942 = extract<39:32>(v15443)
  t943 = extract<31:24>(v15443)
  t944 = extract<23:16>(v15443)
  t945 = extract<15:8>(v15443)
  t946 = extract<63:56>(v15439)
  t947 = extract<55:48>(v15439)
  t948 = extract<47:40>(v15439)
  t949 = extract<39:32>(v15439)
  t950 = extract<31:24>(v15439)
  t951 = extract<23:16>(v15439)
  t952 = extract<15:8>(v15439)
  t953 = extract<63:56>(v15397)
  t954 = extract<55:48>(v15397)
  t955 = extract<47:40>(v15397)
  t956 = extract<39:32>(v15397)
  t957 = extract<31:24>(v15397)
  t958 = extract<23:16>(v15397)
  t959 = extract<15:8>(v15397)
  t960 = extract<63:56>(v15453)
  t961 = extract<55:48>(v15453)
  t962 = extract<47:40>(v15453)
  t963 = extract<39:32>(v15453)
  t964 = extract<31:24>(v15453)
  t965 = extract<23:16>(v15453)
  t966 = extract<15:8>(v15453)
  t967 = extract<63:56>(v15431)
  t968 = extract<55:48>(v15431)
  t969 = extract<47:40>(v15431)
  t970 = extract<39:32>(v15431)
  t971 = extract<31:24>(v15431)
  t972 = extract<23:16>(v15431)
  t973 = extract<15:8>(v15431)
  t974 = extract<63:56>(v15411)
  t975 = extract<55:48>(v15411)
  t976 = extract<47:40>(v15411)
  t977 = extract<39:32>(v15411)
  t978 = extract<31:24>(v15411)
  t979 = extract<23:16>(v15411)
  t980 = extract<15:8>(v15411)
  t981 = extract<63:56>(v15718)
  t982 = extract<55:48>(v15718)
  t983 = extract<47:40>(v15718)
  t984 = extract<39:32>(v15718)
  t985 = extract<31:24>(v15718)
  t986 = extract<23:16>(v15718)
  t987 = extract<15:8>(v15718)
  t988 = extract<7:0>(v15656)
  t989 = (0x2 * extract<7:0>(v15656))
  t990 = (0x3 * extract<7:0>(v15656))
  t991 = (0x4 * extract<7:0>(v15656))
  t992 = (0x5 * extract<7:0>(v15656))
  t993 = (0x6 * extract<7:0>(v15656))
  t994 = (0x7 * extract<7:0>(v15656))
  t995 = (0x8 * extract<7:0>(v15656))
  t996 = (0x9 * extract<7:0>(v15656))
  t997 = (0xa * extract<7:0>(v15656))
  t998 = (0xb * extract<7:0>(v15656))
  t999 = (0xc * extract<7:0>(v15656))
  t1000 = (0xd * extract<7:0>(v15656))
  t1001 = (0xe * extract<7:0>(v15656))
  t1002 = (0xf * extract<7:0>(v15656))
  t1003 = (0x10 * extract<7:0>(v15656))
  t1004 = (0x11 * extract<7:0>(v15656))
  t1005 = (0x12 * extract<7:0>(v15656))
  t1006 = (0x13 * extract<7:0>(v15656))
  t1007 = (0x14 * extract<7:0>(v15656))
  t1008 = (0x15 * extract<7:0>(v15656))
  t1009 = (0x16 * extract<7:0>(v15656))
  t1010 = (0x17 * extract<7:0>(v15656))
  t1011 = (0x18 * extract<7:0>(v15656))
  t1012 = (0x19 * extract<7:0>(v15656))
  t1013 = (0x1a * extract<7:0>(v15656))
  t1014 = (0x1b * extract<7:0>(v15656))
  t1015 = (0x1c * extract<7:0>(v15656))
  t1016 = (0x1d * extract<7:0>(v15656))
  t1017 = (0x1e * extract<7:0>(v15656))
  t1018 = (0x1f * extract<7:0>(v15656))
  t1019 = (0x20 * extract<7:0>(v15656))
  t1020 = (0x21 * extract<7:0>(v15656))
  t1021 = (0x22 * extract<7:0>(v15656))
  t1022 = (0x23 * extract<7:0>(v15656))
  t1023 = (0x24 * extract<7:0>(v15656))
  t1024 = (0x25 * extract<7:0>(v15656))
  t1025 = (0x26 * extract<7:0>(v15656))
  t1026 = (0x27 * extract<7:0>(v15656))
  t1027 = (0x28 * extract<7:0>(v15656))
  t1028 = (0x29 * extract<7:0>(v15656))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181065b7e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18078117b: mov rbp, rsp
    rbp = v2770;

    // 0x18078118c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180781197: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1807811a0: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x1807811a8: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x1807811bd: imul rax, rsi
    rax = t1;

    // 0x1807811c1: mov rdx, rax
    rdx = v2842;

    // 0x180781201: mov rcx, rsi
    rcx = v2829;

    // 0x180781204: mov r10, rsi
    r10 = v2829;

    // 0x18078120e: imul rcx, rax
    rcx = t2;

    // 0x180781220: lea rax, [rcx + r9]
    rax = t3;

    // 0x180781224: imul rax, r15
    rax = v2933;

    // 0x180781228: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180781231: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18078123d: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180781249: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180781255: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x180781264: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x18078126c: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18078127b: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180781299: mov r14, qword ptr [r12 + 0x120]
    r14 = v2058;

    // 0x1807812a8: mov rbx, qword ptr [r12 + 0x138]
    rbx = v2053;

    // 0x1807812b4: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1807812c0: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1807812e0: mov r12, rdi
    r12 = v2831;

    // 0x1807812f7: mov rcx, r11
    rcx = v3004;

    // 0x180781300: mov rdi, rcx
    rdi = v3148;

    // 0x18078134b: mov rdi, rdx
    rdi = v2846;

    // 0x18078134e: mov rcx, rdx
    rcx = v2846;

    // 0x180781351: and rcx, rax
    rcx = t4;

    // 0x180781354: add rdx, 0x10
    rdx = t5;

    // 0x18078135f: and rdx, rax
    rdx = t6;

    // 0x180781362: mov rax, rdi
    rax = v3246;

    // 0x180781365: shr rax, 0x21
    rax = t7;

    // 0x18078136c: adc eax, 0
    rax = t8;

    // 0x18078136f: shl rax, 0x21
    rax = t9;

    // 0x180781373: or rax, rdx
    rax = t10;

    // 0x180781383: mov rdx, r11
    rdx = v3004;

    // 0x180781386: sub rdx, rax
    rdx = t11;

    // 0x180781389: add rdx, rcx
    rdx = t12;

    // 0x18078138c: mov rcx, r9
    rcx = v2931;

    // 0x18078138f: sub rcx, rax
    rcx = t13;

    // 0x180781392: imul rcx, r15
    rcx = v3352;

    // 0x180781396: add rax, rcx
    rax = t14;

    // 0x180781399: sub rdx, rcx
    rdx = t15;

    // 0x1807813a6: add rcx, rdx
    rcx = t16;

    // 0x1807813d4: lea rdi, [rdx + rbx]
    rdi = t17;

    // 0x1807813dc: add rdi, r13
    rdi = v3411;

    // 0x1807813f0: mov rsi, r9
    rsi = v2931;

    // 0x1807813f3: mov rbx, r9
    rbx = v2931;

    // 0x1807813f9: mov rdi, rsi
    rdi = v3461;

    // 0x18078140c: imul r9, r15
    r9 = v3481;

    // 0x18078143a: add rax, r10
    rax = v3536;

    // 0x18078143d: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3032;

    // 0x18078144c: add rdi, r13
    rdi = v3411;

    // 0x18078146a: mov rdi, rsi
    rdi = v3461;

    // 0x18078147d: imul r9, r15
    r9 = v3606;

    // 0x1807814a2: mov rdi, rsi
    rdi = v3461;

    // 0x1807814b5: imul r9, r15
    r9 = v3676;

    // 0x1807814e3: add rax, r10
    rax = v3731;

    // 0x180781511: lea rdi, [r10 + r14]
    rdi = t18;

    // 0x180781519: add rdi, r9
    rdi = v3772;

    // 0x180781541: mov r9, rcx
    r9 = v3556;

    // 0x18078154c: mov r14, r9
    r14 = v3831;

    // 0x180781556: mov r9, rdi
    r9 = v3835;

    // 0x180781569: imul rbx, r15
    rbx = v3862;

    // 0x1807815a4: mov rcx, r9
    rcx = v3927;

    // 0x1807815b5: add rax, r14
    rax = v3952;

    // 0x1807815b8: mov r9, qword ptr [rbp - 0x40]
    r9 = v2816;

    // 0x1807815bc: add r9, rdx
    r9 = t19;

    // 0x1807815c3: add r9, r13
    r9 = v3411;

    // 0x1807815d4: imul rdi, r15
    rdi = v3835;

    // 0x1807815e9: mov rdi, rsi
    rdi = v3461;

    // 0x1807815fc: imul r9, r15
    r9 = v4051;

    // 0x18078162a: add rax, rbx
    rax = v4106;

    // 0x18078162d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3084;

    // 0x180781634: lea rdi, [r10 + rcx]
    rdi = t20;

    // 0x18078163c: mov r14, qword ptr [rbp - 8]
    r14 = v3772;

    // 0x180781640: add rdi, r14
    rdi = v4134;

    // 0x18078165e: mov rdi, rsi
    rdi = v3461;

    // 0x180781671: imul r9, r15
    r9 = v4178;

    // 0x18078169f: add rax, rbx
    rax = v4233;

    // 0x1807816a2: add rdx, qword ptr [rbp - 0xb0]
    rdx = t21;

    // 0x1807816ad: mov rcx, r8
    rcx = v3135;

    // 0x1807816b0: add rdx, r13
    rdx = v3411;

    // 0x1807816ce: mov rdx, rsi
    rdx = v3461;

    // 0x1807816e1: imul rdi, r15
    rdi = v4309;

    // 0x18078170f: add rax, r8
    rax = v4364;

    // 0x18078172d: mov rdx, rsi
    rdx = v3461;

    // 0x180781740: imul rdi, r15
    rdi = v4426;

    // 0x180781772: add rax, r8
    rax = v4481;

    // 0x180781775: add r10, qword ptr [rbp - 0x68]
    r10 = t22;

    // 0x18078177d: add r10, r14
    r10 = v4134;

    // 0x18078179b: mov rdx, rsi
    rdx = v3461;

    // 0x1807817ae: imul rdi, r15
    rdi = v4566;

    // 0x1807817d3: mov rdx, rsi
    rdx = v3461;

    // 0x1807817e6: imul rdi, r15
    rdi = v4636;

    // 0x1807817ed: mov rcx, r11
    rcx = v3004;

    // 0x18078180e: mov rdx, rsi
    rdx = v3461;

    // 0x180781821: imul rdi, r15
    rdi = v4708;

    // 0x180781846: mov rax, rsi
    rax = v3461;

    // 0x18078185d: imul rdx, r15
    rdx = v4778;

    // 0x180781888: imul rax, r15
    rax = v4847;

    // 0x180781898: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3058;

    // 0x18078189c: mov r15d, ecx
    r15 = t23;

    // 0x18078189f: and r15d, r13d
    r15 = t24;

    // 0x1807818a2: lea eax, [rcx + 0x18]
    rax = t25;

    // 0x1807818a5: and eax, r13d
    rax = t26;

    // 0x1807818a8: mov r10, rcx
    r10 = v4877;

    // 0x1807818ab: mov rsi, rcx
    rsi = v4877;

    // 0x1807818ae: shr r10, 0x1c
    r10 = t27;

    // 0x1807818b2: mov ebx, r10d
    rbx = t28;

    // 0x1807818b5: and ebx, r13d
    rbx = t29;

    // 0x1807818bb: mov ecx, r10d
    rcx = t30;

    // 0x1807818be: adc ecx, 0
    rcx = t31;

    // 0x1807818c1: mov edx, ecx
    rdx = t31;

    // 0x1807818c3: shl rcx, 0x1c
    rcx = t32;

    // 0x1807818c7: or rax, rcx
    rax = t33;

    // 0x1807818ca: and edx, r13d
    rdx = t34;

    // 0x1807818cd: mov r14, rsi
    r14 = v4903;

    // 0x1807818d0: shr r14, 0x38
    r14 = t35;

    // 0x1807818d6: mov ecx, r14d
    rcx = t36;

    // 0x1807818d9: adc cl, 0
    rcx = t37;

    // 0x1807818dc: movzx ecx, cl
    rcx = t38;

    // 0x1807818df: shl rcx, 0x38
    rcx = t39;

    // 0x1807818ed: and rax, rdx
    rax = t40;

    // 0x1807818f0: or rax, rcx
    rax = t41;

    // 0x180781909: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2865;

    // 0x180781919: sub rcx, rax
    rcx = t42;

    // 0x18078191f: imul rcx, rdx
    rcx = v5061;

    // 0x180781927: lea edi, [rsi + 0x20]
    rdi = t43;

    // 0x18078192a: and edi, r13d
    rdi = t44;

    // 0x180781930: adc r10d, 0
    r10 = t45;

    // 0x180781943: mov r9d, r10d
    r9 = t45;

    // 0x180781946: shl r10, 0x1c
    r10 = t46;

    // 0x18078194a: or rdi, r10
    rdi = t47;

    // 0x18078194d: and r9d, r13d
    r9 = t48;

    // 0x180781953: adc r14b, 0
    r14 = t49;

    // 0x180781957: movzx r9d, r14b
    r9 = t50;

    // 0x18078195b: shl r9, 0x38
    r9 = t51;

    // 0x180781969: and rdi, r13
    rdi = t52;

    // 0x18078196c: or rdi, r9
    rdi = t53;

    // 0x180781976: mov r10, r14
    r10 = v5202;

    // 0x180781979: sub r10, rdi
    r10 = t54;

    // 0x18078197c: imul r10, rdx
    r10 = v5206;

    // 0x180781980: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2978;

    // 0x180781984: mov r9, rsi
    r9 = v5218;

    // 0x180781987: shr r9, 0x24
    r9 = t55;

    // 0x18078198b: lea r11, [rsi + 0xc]
    r11 = t56;

    // 0x180781999: and r11, rdx
    r11 = t57;

    // 0x1807819a0: adc r9d, 0
    r9 = t58;

    // 0x1807819b3: shl r9, 0x24
    r9 = t59;

    // 0x1807819b7: sub r11, r14
    r11 = t60;

    // 0x1807819ba: add r11, r9
    r11 = t61;

    // 0x1807819c2: mov r9, qword ptr [rbp - 0x90]
    r9 = v2829;

    // 0x1807819c9: mov ebx, r9d
    rbx = t62;

    // 0x1807819d2: and ebx, r14d
    rbx = t63;

    // 0x1807819d5: lea r15d, [r9 + 0x30]
    r15 = t64;

    // 0x1807819d9: and r15d, r14d
    r15 = t65;

    // 0x1807819dc: mov r8, r9
    r8 = v5305;

    // 0x1807819df: mov rsi, r9
    rsi = v5305;

    // 0x1807819e2: shr r8, 0x1c
    r8 = t66;

    // 0x1807819e6: mov r9d, r8d
    r9 = t67;

    // 0x1807819e9: and r9d, r14d
    r9 = t68;

    // 0x1807819ef: adc r8d, 0
    r8 = t69;

    // 0x1807819f3: mov ebx, r8d
    rbx = t69;

    // 0x1807819f6: shl r8, 0x1c
    r8 = t70;

    // 0x1807819fa: or r15, r8
    r15 = t71;

    // 0x1807819fd: and ebx, r14d
    rbx = t72;

    // 0x180781a00: mov r8, rsi
    r8 = v5333;

    // 0x180781a03: shr r8, 0x38
    r8 = t73;

    // 0x180781a12: adc r8b, 0
    r8 = t74;

    // 0x180781a16: movzx eax, r8b
    rax = t75;

    // 0x180781a1a: shl rax, 0x38
    rax = t76;

    // 0x180781a1e: and r15, r13
    r15 = t77;

    // 0x180781a21: or r15, rax
    r15 = t78;

    // 0x180781a2b: sub r13, r15
    r13 = t79;

    // 0x180781a41: mov rax, rcx
    rax = v5411;

    // 0x180781a44: mov rdx, rcx
    rdx = v5411;

    // 0x180781a52: mov r8, rax
    r8 = v5509;

    // 0x180781a5c: mov rdi, r10
    rdi = v5413;

    // 0x180781a8c: or rsi, r8
    rsi = v5604;

    // 0x180781ad9: mov rcx, rsi
    rcx = v5611;

    // 0x180781ae9: or rcx, rax
    rcx = v5757;

    // 0x180781af6: mov r8, rcx
    r8 = v5775;

    // 0x180781af9: mov rsi, rcx
    rsi = v5775;

    // 0x180781afc: xor r8, rdi
    r8 = v5782;

    // 0x180781b03: mov rcx, r8
    rcx = v5795;

    // 0x180781b0a: mov rax, r8
    rax = v5795;

    // 0x180781b1e: mov r10, rsi
    r10 = v5786;

    // 0x180781b21: xor r10, r9
    r10 = v5824;

    // 0x180781b28: mov rcx, r10
    rcx = v5835;

    // 0x180781b2f: mov rbx, r10
    rbx = v5835;

    // 0x180781b57: mov rdx, rcx
    rdx = v5895;

    // 0x180781b6f: mov rdi, rsi
    rdi = v5786;

    // 0x180781b72: xor rdi, rax
    rdi = v5915;

    // 0x180781b79: mov rcx, rdi
    rcx = v5937;

    // 0x180781b80: mov r8, rdi
    r8 = v5937;

    // 0x180781baa: or rcx, rdx
    rcx = v5902;

    // 0x180781bba: mov r8, rsi
    r8 = v5786;

    // 0x180781bbd: xor r8, rdi
    r8 = v6020;

    // 0x180781bc4: mov rcx, r8
    rcx = v6031;

    // 0x180781bcb: mov r9, r8
    r9 = v6031;

    // 0x180781c01: imul r13, rcx
    r13 = v5450;

    // 0x180781c05: add r13, r15
    r13 = t80;

    // 0x180781c0f: mov rax, rsi
    rax = v6132;

    // 0x180781c12: sub rax, r13
    rax = t81;

    // 0x180781c15: imul rax, qword ptr [rbp - 0x30]
    rax = v6136;

    // 0x180781c27: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2952;

    // 0x180781c2e: sub rdx, r13
    rdx = t82;

    // 0x180781c31: add rdx, rcx
    rdx = t83;

    // 0x180781c34: sub rdx, rax
    rdx = t84;

    // 0x180781c41: add rcx, rdx
    rcx = t85;

    // 0x180781c44: add rax, r13
    rax = t86;

    // 0x180781c4b: mov rdi, rsi
    rdi = v6132;

    // 0x180781c55: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4265;

    // 0x180781c75: mov r8, qword ptr [rbp - 0x10]
    r8 = v3148;

    // 0x180781c96: mov rax, r9
    rax = v6222;

    // 0x180781ce0: mov r8, qword ptr [rbp - 0x48]
    r8 = v3071;

    // 0x180781ce4: mov rdx, r8
    rdx = v6381;

    // 0x180781ce7: xor rdx, rax
    rdx = v6379;

    // 0x180781cee: mov rcx, rdx
    rcx = v6392;

    // 0x180781cf5: mov rsi, rdx
    rsi = v6392;

    // 0x180781d0c: mov rdi, r8
    rdi = v6381;

    // 0x180781d0f: mov r11, r8
    r11 = v6381;

    // 0x180781d12: xor rdi, rdx
    rdi = v6428;

    // 0x180781d19: mov rcx, rdi
    rcx = v6441;

    // 0x180781d20: mov r8, rdi
    r8 = v6441;

    // 0x180781d27: shr r8, cl
    r8 = v6456;

    // 0x180781d35: mov r9, r8
    r9 = v6481;

    // 0x180781d42: mov rdx, r11
    rdx = v6432;

    // 0x180781d45: xor rdx, rax
    rdx = v6487;

    // 0x180781d4c: mov rcx, rdx
    rcx = v6498;

    // 0x180781d53: mov r8, rdx
    r8 = v6498;

    // 0x180781d5a: shr r8, cl
    r8 = v6513;

    // 0x180781d7e: mov rdx, r11
    rdx = v6432;

    // 0x180781d81: xor rdx, rax
    rdx = v6554;

    // 0x180781d88: mov rcx, rdx
    rcx = v6565;

    // 0x180781d8f: mov r8, rdx
    r8 = v6565;

    // 0x180781dd9: mov r8, r11
    r8 = v6432;

    // 0x180781ddc: xor r8, rdi
    r8 = v6665;

    // 0x180781de3: mov rcx, r8
    rcx = v6676;

    // 0x180781dea: mov r10, r8
    r10 = v6676;

    // 0x180781e15: mov r9, rcx
    r9 = v6737;

    // 0x180781e26: mov rdx, r11
    rdx = v6432;

    // 0x180781e29: xor rdx, rdi
    rdx = v6757;

    // 0x180781e30: mov rcx, rdx
    rcx = v6768;

    // 0x180781e37: mov rsi, rdx
    rsi = v6768;

    // 0x180781e3e: shr rsi, cl
    rsi = v6783;

    // 0x180781e4e: mov r10, r11
    r10 = v6432;

    // 0x180781e51: xor r10, r8
    r10 = v6804;

    // 0x180781e58: mov rcx, r10
    rcx = v6815;

    // 0x180781e5f: mov rdx, r10
    rdx = v6815;

    // 0x180781e81: mov r8, r11
    r8 = v6432;

    // 0x180781e84: xor r8, rdi
    r8 = v6866;

    // 0x180781e8b: mov rcx, r8
    rcx = v6877;

    // 0x180781e92: mov r10, r8
    r10 = v6877;

    // 0x180781ec3: mov r10, rsi
    r10 = v6942;

    // 0x180781ed7: mov rdi, r11
    rdi = v6432;

    // 0x180781eda: xor rdi, rsi
    rdi = v6962;

    // 0x180781ee1: mov rcx, rdi
    rcx = v6973;

    // 0x180781ee8: mov r8, rdi
    r8 = v6973;

    // 0x180781f21: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2895;

    // 0x180781f35: sub r13, rax
    r13 = v7084;

    // 0x180781f38: imul r13, rcx
    r13 = v7086;

    // 0x180781f3c: add r13, rax
    r13 = v7094;

    // 0x180781f49: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5786;

    // 0x180781f4d: xor rdx, rax
    rdx = v7106;

    // 0x180781f54: mov rcx, rdx
    rcx = v7117;

    // 0x180781f5b: mov rsi, rdx
    rsi = v7117;

    // 0x180781f76: mov rax, rsi
    rax = v7157;

    // 0x180781f89: mov r9, qword ptr [rbp - 8]
    r9 = v6102;

    // 0x180781f9e: mov rdi, r11
    rdi = v6432;

    // 0x180781fa1: xor rdi, rdx
    rdi = v7215;

    // 0x180781fa8: mov rcx, rdi
    rcx = v7226;

    // 0x180781faf: mov rsi, rdi
    rsi = v7226;

    // 0x180781fc3: mov r10, r11
    r10 = v6432;

    // 0x180781fc6: xor r10, r8
    r10 = v7255;

    // 0x180781fcd: mov rcx, r10
    rcx = v7266;

    // 0x180781fd4: mov rax, r10
    rax = v7266;

    // 0x180782006: mov rdi, r11
    rdi = v6432;

    // 0x180782009: xor rdi, rsi
    rdi = v7333;

    // 0x180782010: mov rcx, rdi
    rcx = v7344;

    // 0x180782017: mov r8, rdi
    r8 = v7344;

    // 0x18078201e: shr r8, cl
    r8 = v7359;

    // 0x180782042: mov r8, r11
    r8 = v6432;

    // 0x180782045: xor r8, rdi
    r8 = v7400;

    // 0x18078204c: mov rcx, r8
    rcx = v7411;

    // 0x180782053: mov r10, r8
    r10 = v7411;

    // 0x180782077: imul r14, r9
    r14 = v7187;

    // 0x180782093: mov rsi, rax
    rsi = v7494;

    // 0x180782096: xor rsi, rdx
    rsi = v7496;

    // 0x18078209d: mov rcx, rsi
    rcx = v7507;

    // 0x1807820a4: mov r11, rsi
    r11 = v7507;

    // 0x1807820bb: mov r8, rax
    r8 = v7494;

    // 0x1807820be: xor r8, rdi
    r8 = v7543;

    // 0x1807820c5: mov rcx, r8
    rcx = v7554;

    // 0x1807820cc: mov rsi, r8
    rsi = v7554;

    // 0x1807820ee: mov rdi, rax
    rdi = v7494;

    // 0x1807820f1: xor rdi, rdx
    rdi = v7605;

    // 0x1807820f8: mov rcx, rdi
    rcx = v7616;

    // 0x1807820ff: mov r8, rdi
    r8 = v7616;

    // 0x18078212d: mov rsi, r9
    rsi = v7492;

    // 0x18078214f: imul rbx, rsi
    rbx = v7707;

    // 0x180782153: or rdi, rcx
    rdi = v7647;

    // 0x180782164: mov r10, rax
    r10 = v7494;

    // 0x180782167: xor r10, r8
    r10 = v7736;

    // 0x18078216e: mov rcx, r10
    rcx = v7747;

    // 0x180782175: mov r15, r10
    r15 = v7747;

    // 0x1807821ab: mov r8, rsi
    r8 = v7819;

    // 0x1807821bc: xor rax, rdi
    rax = v7839;

    // 0x1807821c3: mov rcx, rax
    rcx = v7848;

    // 0x1807821ca: mov rsi, rax
    rsi = v7848;

    // 0x1807821e5: mov rax, rsi
    rax = v7888;

    // 0x1807821fe: imul r11, r8
    r11 = v7934;

    // 0x180782213: mov r12, qword ptr [rbp - 0x88]
    r12 = v2965;

    // 0x18078221a: mov r10, r12
    r10 = v7958;

    // 0x18078221d: xor r10, rdi
    r10 = t87;

    // 0x180782220: imul r10, rdi
    r10 = t88;

    // 0x180782224: mov rcx, r10
    rcx = v7969;

    // 0x180782227: shr rcx, 0x3c
    rcx = t89;

    // 0x18078222b: mov r8, r10
    r8 = v7969;

    // 0x18078222e: shr r8, 0x20
    r8 = t90;

    // 0x180782232: shr r8, cl
    r8 = t91;

    // 0x180782242: xor r8, r10
    r8 = t92;

    // 0x180782245: imul r8, rdi
    r8 = t93;

    // 0x180782253: mov r10, r12
    r10 = v7958;

    // 0x180782256: xor r10, rdi
    r10 = t94;

    // 0x180782259: imul r10, rdi
    r10 = t95;

    // 0x18078225d: mov rcx, r10
    rcx = v8030;

    // 0x180782260: shr rcx, 0x3c
    rcx = t96;

    // 0x180782264: mov rdx, r10
    rdx = v8030;

    // 0x180782267: shr rdx, 0x20
    rdx = t97;

    // 0x18078226b: shr rdx, cl
    rdx = t98;

    // 0x18078226e: xor rdx, r10
    rdx = t99;

    // 0x180782271: imul rdx, rdi
    rdx = t100;

    // 0x180782275: xor r8, rdx
    r8 = t101;

    // 0x180782282: mov rax, r12
    rax = v7958;

    // 0x180782285: xor rax, rdi
    rax = t102;

    // 0x180782288: imul rax, rdi
    rax = t103;

    // 0x18078228c: mov rcx, rax
    rcx = v8088;

    // 0x18078228f: shr rcx, 0x3c
    rcx = t104;

    // 0x180782293: mov r10, rax
    r10 = v8088;

    // 0x180782296: shr r10, 0x20
    r10 = t105;

    // 0x18078229a: shr r10, cl
    r10 = t106;

    // 0x1807822a7: xor rcx, r8
    rcx = t107;

    // 0x1807822aa: xor r10, rax
    r10 = t108;

    // 0x1807822ad: imul r10, rdi
    r10 = t109;

    // 0x1807822b1: xor r10, rdx
    r10 = t110;

    // 0x1807822be: xor rdi, r10
    rdi = t111;

    // 0x1807822c1: or rdi, rcx
    rdi = t112;

    // 0x1807822ce: mov r8, r12
    r8 = v7958;

    // 0x1807822d1: xor r8, rax
    r8 = t113;

    // 0x1807822d4: imul r8, rax
    r8 = t114;

    // 0x1807822d8: mov rcx, r8
    rcx = v8171;

    // 0x1807822db: shr rcx, 0x3c
    rcx = t115;

    // 0x1807822df: mov r10, r8
    r10 = v8171;

    // 0x1807822e2: shr r10, 0x20
    r10 = t116;

    // 0x1807822e6: shr r10, cl
    r10 = t117;

    // 0x1807822e9: xor r10, r8
    r10 = t118;

    // 0x1807822ec: imul r10, rax
    r10 = t119;

    // 0x1807822f0: xor r10, rdx
    r10 = t120;

    // 0x1807822fd: xor rax, r10
    rax = t121;

    // 0x180782300: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3125;

    // 0x180782304: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4265;

    // 0x18078230e: mov r10, rcx
    r10 = v8231;

    // 0x18078231b: or rax, rdi
    rax = t122;

    // 0x18078231e: sete r8b
    r8 = t123;

    // 0x18078232f: mov rax, r12
    rax = v7958;

    // 0x180782332: xor rax, rsi
    rax = t124;

    // 0x180782335: imul rax, rsi
    rax = t125;

    // 0x180782339: mov rcx, rax
    rcx = v8289;

    // 0x18078233c: shr rcx, 0x3c
    rcx = t126;

    // 0x180782340: mov rdi, rax
    rdi = v8289;

    // 0x180782343: shr rdi, 0x20
    rdi = t127;

    // 0x180782347: shr rdi, cl
    rdi = t128;

    // 0x18078234a: xor rdi, rax
    rdi = t129;

    // 0x18078234d: imul rdi, rsi
    rdi = t130;

    // 0x180782351: xor rdi, rdx
    rdi = t131;

    // 0x18078235b: sub rdi, r13
    rdi = t132;

    // 0x18078235e: sub rdi, r14
    rdi = t133;

    // 0x180782361: sub rdi, rbx
    rdi = t134;

    // 0x180782364: sub rdi, r11
    rdi = t135;

    // 0x180782367: sub rdi, r9
    rdi = v8371;

    // 0x180782374: add rcx, rdi
    rcx = t136;

    // 0x180782384: add r13, r9
    r13 = v8413;

    // 0x18078239f: add rax, rcx
    rax = v8431;

    // 0x1807823a6: mov rax, r8
    rax = v8271;

    // 0x1807823a9: or rax, r10
    rax = v8242;

    // 0x1807823ac: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7685;

    // 0x1807823b0: mov rcx, rdi
    rcx = v8482;

    // 0x1807823b3: or rcx, rax
    rcx = v8484;

    // 0x1807823b6: mov r11, rax
    r11 = v8475;

    // 0x1807823b9: mov r14, qword ptr [rbp - 8]
    r14 = v7197;

    // 0x1807823bd: mov rax, r14
    rax = v8495;

    // 0x1807823c0: mov rbx, qword ptr [rbp - 0x58]
    rbx = v7066;

    // 0x1807823ce: mov r9, qword ptr [rbp - 0x28]
    r9 = v7819;

    // 0x1807823dc: or rax, rcx
    rax = v8501;

    // 0x1807823e9: imul rcx, rax
    rcx = v8546;

    // 0x1807823fa: imul rax, qword ptr [rbp - 0x40]
    rax = v2816;

    // 0x180782406: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2939;

    // 0x18078240a: mov r8, qword ptr [rbp - 0x100]
    r8 = v6222;

    // 0x180782411: sub rcx, r8
    rcx = v8577;

    // 0x180782421: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7040;

    // 0x180782427: or rsi, qword ptr [rbp - 0x38]
    rsi = v2865;

    // 0x18078242f: mov rax, r9
    rax = v8519;

    // 0x180782439: mov r13, rdi
    r13 = v8482;

    // 0x18078243c: or rax, rsi
    rax = v8635;

    // 0x18078243f: or rax, r14
    rax = v8655;

    // 0x180782442: imul rax, rcx
    rax = v8581;

    // 0x180782450: mov rdi, r12
    rdi = v7958;

    // 0x180782453: and rdx, r12
    rdx = t137;

    // 0x180782456: add rdx, rdx
    rdx = t138;

    // 0x180782463: add rcx, r12
    rcx = t139;

    // 0x180782466: mov rsi, rcx
    rsi = v8694;

    // 0x180782469: sub rcx, rdx
    rcx = t140;

    // 0x18078246c: mov rdx, r12
    rdx = v7958;

    // 0x180782479: and rdx, r12
    rdx = t141;

    // 0x18078247c: and rsi, r12
    rsi = t142;

    // 0x18078247f: mov r10, rdi
    r10 = v8675;

    // 0x180782482: shr r10, 0x24
    r10 = t143;

    // 0x180782486: mov r9, rdi
    r9 = v8675;

    // 0x180782489: shr r9, 0x23
    r9 = t144;

    // 0x18078248d: and r9d, 0x401c259
    r9 = t145;

    // 0x180782497: mov r15, r10
    r15 = v8732;

    // 0x18078249a: adc r15d, 0
    r15 = t146;

    // 0x18078249e: and rcx, r12
    rcx = t147;

    // 0x1807824a4: sbb r15d, r9d
    r15 = t148;

    // 0x1807824a7: add r15d, 0xa00e12c
    r15 = t149;

    // 0x1807824ae: shl r15, 0x24
    r15 = t150;

    // 0x1807824b2: or r15, rcx
    r15 = t151;

    // 0x1807824b9: mov r10, r8
    r10 = v8579;

    // 0x1807824bc: sub r15, r8
    r15 = v8815;

    // 0x1807824bf: sub r15, rax
    r15 = t152;

    // 0x1807824c2: add rax, r8
    rax = v8669;

    // 0x1807824c5: mov r12, r11
    r12 = v8493;

    // 0x1807824cc: add r15, rax
    r15 = v8851;

    // 0x1807824cf: mov rax, qword ptr [rbp - 0x30]
    rax = v6737;

    // 0x1807824d3: mov r8, rdi
    r8 = v8675;

    // 0x1807824f6: mov rsi, r11
    rsi = v8889;

    // 0x1807824f9: sub rsi, rdi
    rsi = t153;

    // 0x1807824fc: mov rdi, qword ptr [rbp - 0x128]
    rdi = v5413;

    // 0x180782503: add rdi, rsi
    rdi = v8895;

    // 0x180782506: imul rdi, rbx
    rdi = v8905;

    // 0x18078250a: sub r11, rdi
    r11 = t154;

    // 0x18078250d: mov rcx, r14
    rcx = v8495;

    // 0x180782510: imul rcx, r11
    rcx = v8917;

    // 0x180782526: add r9, rsi
    r9 = t155;

    // 0x180782529: sub r9, rdi
    r9 = t156;

    // 0x18078252c: sub r9, rcx
    r9 = t157;

    // 0x180782539: add rax, r9
    rax = t158;

    // 0x18078253c: add rdx, r8
    rdx = v8875;

    // 0x18078253f: add rdx, rdi
    rdx = t159;

    // 0x180782542: imul rax, r13
    rax = v8974;

    // 0x180782546: mov r14, r13
    r14 = v8653;

    // 0x180782549: lea r9, [rcx + rax]
    r9 = t160;

    // 0x18078254d: add rdx, r9
    rdx = t161;

    // 0x180782550: sub r11, r9
    r11 = t162;

    // 0x180782553: mov r9, r10
    r9 = v8833;

    // 0x18078256b: mov r8, r10
    r8 = v8833;

    // 0x18078257b: add r8, rsi
    r8 = v8895;

    // 0x18078257e: sub r8, rdi
    r8 = t163;

    // 0x180782585: add r8, r9
    r8 = v9077;

    // 0x180782588: sub r8, rcx
    r8 = t164;

    // 0x18078258b: sub r8, rax
    r8 = t165;

    // 0x18078258e: mov r10, qword ptr [rbp - 0x28]
    r10 = v7819;

    // 0x180782592: imul r11, r10
    r11 = v9014;

    // 0x180782596: add rdx, r11
    rdx = t166;

    // 0x180782599: sub r8, r11
    r8 = t167;

    // 0x1807825a7: add r8, rdx
    r8 = v9122;

    // 0x1807825aa: mov rax, qword ptr [rbp - 0x150]
    rax = v5411;

    // 0x1807825c3: mov rsi, qword ptr [rbp - 0x158]
    rsi = v5509;

    // 0x1807825cc: mov rdx, rsi
    rdx = v9193;

    // 0x1807825d3: or rcx, rdx
    rcx = v9167;

    // 0x1807825fb: or rcx, rax
    rcx = v9243;

    // 0x180782624: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3125;

    // 0x180782638: mov r11, qword ptr [rbp - 0x68]
    r11 = v2978;

    // 0x18078263c: add r11, rsi
    r11 = t168;

    // 0x18078263f: mov rcx, qword ptr [rbp - 8]
    rcx = v7197;

    // 0x180782643: mov r13, qword ptr [rbp - 0x10]
    r13 = v8615;

    // 0x180782647: or rcx, r13
    rcx = v9309;

    // 0x18078264a: imul rcx, r11
    rcx = v9301;

    // 0x18078264e: xor rdx, qword ptr [rbp - 0x78]
    rdx = t169;

    // 0x180782652: sub rsi, rcx
    rsi = t170;

    // 0x180782655: add rdx, rsi
    rdx = t171;

    // 0x180782658: imul rdx, r14
    rdx = v9339;

    // 0x18078265c: sub r11, rcx
    r11 = t172;

    // 0x18078265f: sub r11, rdx
    r11 = t173;

    // 0x18078266f: add rdi, rsi
    rdi = t174;

    // 0x180782672: imul r11, r10
    r11 = v9359;

    // 0x180782676: sub rdi, rdx
    rdi = t175;

    // 0x180782679: sub rdi, r11
    rdi = t176;

    // 0x180782686: add rsi, rdi
    rsi = t177;

    // 0x180782689: add rcx, rax
    rcx = t178;

    // 0x18078268c: add rcx, rdx
    rcx = t179;

    // 0x18078268f: add rcx, r11
    rcx = t180;

    // 0x180782696: add rcx, rsi
    rcx = v9430;

    // 0x180782699: mov rax, qword ptr [rbp - 0x130]
    rax = v6080;

    // 0x1807826a0: or rax, qword ptr [rbp - 0x138]
    rax = v5986;

    // 0x1807826a7: or rax, qword ptr [rbp - 0x140]
    rax = v5895;

    // 0x1807826ae: mov rax, qword ptr [rbp - 0x98]
    rax = v2673;

    // 0x1807826b5: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8454;

    // 0x1807826bc: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8562;

    // 0x1807826d6: mov rdx, rax
    rdx = v9466;

    // 0x1807826e2: mov rcx, r13
    rcx = v9311;

    // 0x1807826eb: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v8521;

    // 0x1807826f2: or rsi, rcx
    rsi = v9560;

    // 0x1807826ff: imul rax, rsi
    rax = v9569;

    // 0x180782710: imul rcx, qword ptr [rbp - 0x180]
    rcx = v2991;

    // 0x18078271f: mov rax, qword ptr [rbp - 0xa0]
    rax = v3032;

    // 0x180782726: mov r12, qword ptr [rbp - 0xe8]
    r12 = v8501;

    // 0x18078272d: imul r12, rax
    r12 = v9600;

    // 0x18078274c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4656;

    // 0x180782774: sub rax, rdx
    rax = v9645;

    // 0x18078278e: mov r11, qword ptr [rbp - 0x80]
    r11 = v5786;

    // 0x180782792: mov r8, r11
    r8 = v9669;

    // 0x180782795: xor r8, rax
    r8 = v9667;

    // 0x18078279c: mov rcx, r8
    rcx = v9680;

    // 0x1807827a3: mov rdi, r8
    rdi = v9680;

    // 0x1807827ba: xor r11, rdi
    r11 = v9716;

    // 0x1807827c1: mov rcx, r11
    rcx = v9725;

    // 0x1807827c8: mov r9, r11
    r9 = v9725;

    // 0x18078280c: mov r15, qword ptr [rbp - 0x48]
    r15 = v3071;

    // 0x180782810: mov rax, r15
    rax = v9837;

    // 0x18078281d: or rdi, rax
    rdi = v9848;

    // 0x18078283f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v8635;

    // 0x180782843: imul r10, rdi
    r10 = v9869;

    // 0x180782851: mov r14, r15
    r14 = v9837;

    // 0x180782858: add r11, rsi
    r11 = v9659;

    // 0x18078285b: mov rbx, qword ptr [rbp - 0x58]
    rbx = v7066;

    // 0x18078285f: imul r11, rbx
    r11 = v9891;

    // 0x180782866: add r9, rsi
    r9 = v9859;

    // 0x180782869: mov rcx, qword ptr [rbp - 8]
    rcx = v7197;

    // 0x18078286d: imul r9, rcx
    r9 = v9913;

    // 0x180782871: add r14, rsi
    r14 = v9905;

    // 0x180782877: imul r14, rdi
    r14 = v9935;

    // 0x18078287f: or rdi, rbx
    rdi = v9877;

    // 0x180782885: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2829;

    // 0x18078288c: imul rcx, rdi
    rcx = v9972;

    // 0x18078289d: imul rbx, rcx
    rbx = t181;

    // 0x1807828a1: add rbx, qword ptr [rbp - 0x1a0]
    rbx = t182;

    // 0x1807828a8: mov r14, rbx
    r14 = v9991;

    // 0x1807828b5: imul rcx, rbx
    rcx = t183;

    // 0x1807828b9: add r8, qword ptr [rbp - 0x1b0]
    r8 = t184;

    // 0x1807828ca: add rbx, r8
    rbx = t185;

    // 0x1807828cd: add rbx, rcx
    rbx = t186;

    // 0x1807828d0: mov r15, qword ptr [rbp - 0xf0]
    r15 = v8859;

    // 0x1807828db: add rbx, r14
    rbx = v9999;

    // 0x1807828de: mov r13, qword ptr [rbp - 0x98]
    r13 = v2673;

    // 0x1807828ec: mov rbx, qword ptr [rbp - 0x170]
    rbx = v6201;

    // 0x1807828f3: mov r8, rbx
    r8 = v10060;

    // 0x1807828f6: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v3006;

    // 0x1807828fd: sub r8, rcx
    r8 = t187;

    // 0x180782904: add r8, rcx
    r8 = v10064;

    // 0x18078290e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3019;

    // 0x180782915: sub rbx, rcx
    rbx = t188;

    // 0x18078291c: add rbx, rcx
    rbx = v10097;

    // 0x18078293b: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8815;

    // 0x18078293f: add rcx, qword ptr [rbp - 0x190]
    rcx = t189;

    // 0x180782946: add rcx, rax
    rcx = t190;

    // 0x18078294c: sub rcx, r10
    rcx = t191;

    // 0x180782953: add rcx, r8
    rcx = v10162;

    // 0x18078296b: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3045;

    // 0x180782972: imul r8, rcx
    r8 = t192;

    // 0x180782976: mov r14, qword ptr [rbp - 0x10]
    r14 = v9542;

    // 0x18078297a: or r14, qword ptr [rbp - 0x20]
    r14 = v7685;

    // 0x18078297e: imul r14, rcx
    r14 = v10205;

    // 0x18078298c: mov rbx, r14
    rbx = v10220;

    // 0x18078298f: imul rbx, r10
    rbx = t193;

    // 0x180782993: add rbx, r8
    rbx = t194;

    // 0x180782996: imul r14, rax
    r14 = t195;

    // 0x1807829a4: imul rax, rcx
    rax = t196;

    // 0x1807829a8: imul rcx, r10
    rcx = t197;

    // 0x1807829ac: add rax, r14
    rax = t198;

    // 0x1807829af: add rcx, r14
    rcx = t199;

    // 0x1807829b2: mov r12, qword ptr [rbp - 0x28]
    r12 = v7819;

    // 0x1807829b6: imul rax, r12
    rax = v10254;

    // 0x1807829ba: add rbx, rax
    rbx = t200;

    // 0x1807829bd: sub rcx, rax
    rcx = t201;

    // 0x1807829c4: add rcx, rbx
    rcx = v10276;

    // 0x1807829dc: mov rax, qword ptr [rbp - 0x78]
    rax = v3058;

    // 0x1807829e0: imul r8, rax
    r8 = t202;

    // 0x1807829e4: mov r10, rdi
    r10 = v9965;

    // 0x1807829e7: imul r10, rax
    r10 = v10319;

    // 0x1807829f9: imul r14, r10
    r14 = t203;

    // 0x1807829fd: add r14, r8
    r14 = t204;

    // 0x180782a00: imul rax, rbx
    rax = t205;

    // 0x180782a04: add rax, qword ptr [rbp - 0x88]
    rax = t206;

    // 0x180782a0b: imul r10, rcx
    r10 = t207;

    // 0x180782a0f: add r10, rax
    r10 = t208;

    // 0x180782a16: add r10, r14
    r10 = v10339;

    // 0x180782a2f: add rsi, qword ptr [rbp - 0x178]
    rsi = v6287;

    // 0x180782a36: add rdx, rax
    rdx = v10396;

    // 0x180782a42: mov rax, qword ptr [rbp - 0x48]
    rax = v9943;

    // 0x180782a5d: add rax, rsi
    rax = v10468;

    // 0x180782a75: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3084;

    // 0x180782a7c: imul rdx, r9
    rdx = t209;

    // 0x180782a80: imul rdi, r9
    rdi = v10495;

    // 0x180782a92: imul r8, rdi
    r8 = t210;

    // 0x180782a96: add r8, rdx
    r8 = t211;

    // 0x180782a99: imul r9, rsi
    r9 = t212;

    // 0x180782a9d: add r9, qword ptr [rbp - 0x38]
    r9 = t213;

    // 0x180782aa1: imul rdi, rax
    rdi = t214;

    // 0x180782aaf: add rax, r9
    rax = t215;

    // 0x180782ab2: add rax, rdi
    rax = t216;

    // 0x180782ab9: add rax, r8
    rax = v10513;

    // 0x180782ad4: mov r8, qword ptr [rbp - 0x30]
    r8 = v6737;

    // 0x180782adc: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2803;

    // 0x180782ae3: lea rdx, [rdi + rcx]
    rdx = v10594;

    // 0x180782af4: mov rbx, qword ptr [rbp - 0x58]
    rbx = v7066;

    // 0x180782af8: imul rax, rbx
    rax = v10600;

    // 0x180782afc: add rcx, rax
    rcx = v10610;

    // 0x180782aff: mov r9, qword ptr [rbp - 0x160]
    r9 = v7157;

    // 0x180782b16: mov r9, qword ptr [rbp - 0x120]
    r9 = v7888;

    // 0x180782b20: mov r10, qword ptr [rbp - 8]
    r10 = v7197;

    // 0x180782b24: imul rsi, r10
    rsi = v10634;

    // 0x180782b3e: imul rcx, r12
    rcx = v10668;

    // 0x180782b5f: mov r11, qword ptr [rbp - 0x108]
    r11 = v8271;

    // 0x180782b6a: add rdx, rcx
    rdx = v10716;

    // 0x180782b8c: add rcx, rax
    rcx = v10755;

    // 0x180782bb4: add rcx, rax
    rcx = v10792;

    // 0x180782bcb: add rax, qword ptr [rbp - 0x110]
    rax = t217;

    // 0x180782bff: add rcx, rdx
    rcx = v10860;

    // 0x180782c02: imul rcx, rbx
    rcx = v10862;

    // 0x180782c16: imul rsi, r10
    rsi = v10884;

    // 0x180782c2a: imul rdi, qword ptr [rbp - 0x20]
    rdi = v10906;

    // 0x180782c3f: imul r8, r12
    r8 = v10928;

    // 0x180782c5b: sub rdx, r9
    rdx = v10940;

    // 0x180782c6f: add rax, qword ptr [rbp - 0xc0]
    rax = v2952;

    // 0x180782c82: add rax, r9
    rax = v11016;

    // 0x180782c85: add rax, r10
    rax = v11024;

    // 0x180782c99: mov r12, r13
    r12 = v10047;

    // 0x180782ca3: pop rbp
    rbp = v2057;

    // 0x1806f7936: mov rbp, rsp
    rbp = v11073;

    // 0x1806f7940: mov rax, qword ptr [r12]
    rax = v9468;

    // 0x1806f794b: mov rax, qword ptr [r12 + 8]
    rax = v9481;

    // 0x1806f7954: mov rax, qword ptr [r12 + 0x38]
    rax = v8865;

    // 0x1806f795d: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1806f7969: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x1806f7971: mov rcx, r12
    rcx = v11058;

    // 0x1806f7974: mov r12, qword ptr [r12 + 0x198]
    r12 = v10730;

    // 0x1806f799c: mov r11, rsi
    r11 = v11179;

    // 0x1806f79a6: mov r9, r10
    r9 = v11183;

    // 0x1806f79ac: mov rsi, r9
    rsi = v11187;

    // 0x1806f79bf: mov rdx, qword ptr [rcx + 0x78]
    rdx = v9153;

    // 0x1806f79c7: imul r8, r11
    r8 = v11207;

    // 0x1806f79cb: mov rsi, r11
    rsi = v11181;

    // 0x1806f79dc: mov rdx, qword ptr [rcx + 0x80]
    rdx = v9442;

    // 0x1806f79ea: mov rdx, qword ptr [rcx + 0xa0]
    rdx = v9585;

    // 0x1806f79f8: mov r15, qword ptr [rcx + 0xb8]
    r15 = v10039;

    // 0x1806f79ff: mov rdx, qword ptr [rcx + 0x120]
    rdx = v10296;

    // 0x1806f7a0d: mov rdx, qword ptr [rcx + 0x138]
    rdx = v10375;

    // 0x1806f7a1b: mov rdx, qword ptr [rcx + 0x170]
    rdx = v10472;

    // 0x1806f7a3e: mov rax, qword ptr [r8 + rax]
    rax = v8271;

    // 0x1806f7a70: imul r11, rsi
    r11 = v11395;

    // 0x1806f7a98: mov r14, r9
    r14 = v11187;

    // 0x1806f7ab8: add rax, r13
    rax = v11474;

    // 0x1806f7ae6: mov r11, rcx
    r11 = v11496;

    // 0x1806f7b04: or r13, r11
    r13 = v11520;

    // 0x1806f7b2d: mov r11, rax
    r11 = v11629;

    // 0x1806f7b3d: add r11, rcx
    r11 = v11647;

    // 0x1806f7b43: mov r13, qword ptr [rbp - 0x18]
    r13 = v11181;

    // 0x1806f7b47: imul r11, r13
    r11 = v11664;

    // 0x1806f7b64: mov rsi, rdx
    rsi = v11715;

    // 0x1806f7b7a: sub rcx, rax
    rcx = v11736;

    // 0x1806f7b8d: add r11, rax
    r11 = v11762;

    // 0x1806f7b98: add r11, rdx
    r11 = v11770;

    // 0x1806f7bd3: imul rdx, rcx
    rdx = v11832;

    // 0x1806f7bf8: mov r9, r11
    r9 = v11803;

    // 0x1806f7bfb: xor r9, rdi
    r9 = v11881;

    // 0x1806f7c02: mov rcx, r9
    rcx = v11892;

    // 0x1806f7c09: mov rdx, r9
    rdx = v11892;

    // 0x1806f7c38: mov r9, r11
    r9 = v11803;

    // 0x1806f7c3b: xor r9, rax
    r9 = v11953;

    // 0x1806f7c42: mov rcx, r9
    rcx = v11964;

    // 0x1806f7c49: mov rbx, r9
    rbx = v11964;

    // 0x1806f7c5d: mov r10, r11
    r10 = v11803;

    // 0x1806f7c60: mov r14, r11
    r14 = v11803;

    // 0x1806f7c63: xor r10, rdi
    r10 = v11993;

    // 0x1806f7c6a: mov rcx, r10
    rcx = v12006;

    // 0x1806f7c71: mov r11, r10
    r11 = v12006;

    // 0x1806f7cc6: mov r10, r14
    r10 = v11997;

    // 0x1806f7ccd: xor r10, rdi
    r10 = v12121;

    // 0x1806f7cd4: mov rcx, r10
    rcx = v12143;

    // 0x1806f7cdb: mov r11, r10
    r11 = v12143;

    // 0x1806f7d1b: mov r9, r14
    r9 = v11997;

    // 0x1806f7d1e: xor r9, rdi
    r9 = v12235;

    // 0x1806f7d25: mov rcx, r9
    rcx = v12246;

    // 0x1806f7d2c: mov r10, r9
    r10 = v12246;

    // 0x1806f7d60: mov rsi, rcx
    rsi = v12327;

    // 0x1806f7d71: mov rdx, r15
    rdx = v11298;

    // 0x1806f7d74: xor rdx, r11
    rdx = t218;

    // 0x1806f7d77: imul rdx, r11
    rdx = t219;

    // 0x1806f7d7b: mov rcx, rdx
    rcx = v12358;

    // 0x1806f7d7e: shr rcx, 0x3c
    rcx = t220;

    // 0x1806f7d82: mov r9, rdx
    r9 = v12358;

    // 0x1806f7d85: shr r9, 0x20
    r9 = t221;

    // 0x1806f7d89: shr r9, cl
    r9 = t222;

    // 0x1806f7d8c: xor r9, rdx
    r9 = t223;

    // 0x1806f7d99: mov r10, r15
    r10 = v11298;

    // 0x1806f7d9c: xor r10, rdi
    r10 = t224;

    // 0x1806f7d9f: imul r10, rdi
    r10 = t225;

    // 0x1806f7da3: mov rcx, r10
    rcx = v12405;

    // 0x1806f7da6: shr rcx, 0x3c
    rcx = t226;

    // 0x1806f7daa: mov rdx, r10
    rdx = v12405;

    // 0x1806f7dad: shr rdx, 0x20
    rdx = t227;

    // 0x1806f7db1: shr rdx, cl
    rdx = t228;

    // 0x1806f7db4: imul r9, r11
    r9 = t229;

    // 0x1806f7db8: xor rdx, r10
    rdx = t230;

    // 0x1806f7dbb: imul rdx, rdi
    rdx = t231;

    // 0x1806f7dbf: xor r9, rdx
    r9 = t232;

    // 0x1806f7dcc: mov r10, r15
    r10 = v11298;

    // 0x1806f7dcf: xor r10, rdi
    r10 = t233;

    // 0x1806f7dd2: imul r10, rdi
    r10 = t234;

    // 0x1806f7dd6: mov rcx, r10
    rcx = v12467;

    // 0x1806f7dd9: shr rcx, 0x3c
    rcx = t235;

    // 0x1806f7ddd: mov r11, r10
    r11 = v12467;

    // 0x1806f7de0: shr r11, 0x20
    r11 = t236;

    // 0x1806f7de4: shr r11, cl
    r11 = t237;

    // 0x1806f7df1: xor rcx, r9
    rcx = t238;

    // 0x1806f7df4: xor r11, r10
    r11 = t239;

    // 0x1806f7df7: imul r11, rdi
    r11 = t240;

    // 0x1806f7dfb: xor r11, rdx
    r11 = t241;

    // 0x1806f7e08: xor rdi, r11
    rdi = t242;

    // 0x1806f7e0f: mov r14, r13
    r14 = v11680;

    // 0x1806f7e22: sub r9, rax
    r9 = v12547;

    // 0x1806f7e2c: imul r9, rsi
    r9 = v12549;

    // 0x1806f7e30: or rdi, rcx
    rdi = t243;

    // 0x1806f7e33: sete bl
    rbx = t244;

    // 0x1806f7e40: mov r10, r15
    r10 = v11298;

    // 0x1806f7e43: xor r10, rdi
    r10 = t245;

    // 0x1806f7e46: imul r10, rdi
    r10 = t246;

    // 0x1806f7e4a: mov rcx, r10
    rcx = v12594;

    // 0x1806f7e4d: shr rcx, 0x3c
    rcx = t247;

    // 0x1806f7e51: mov r11, r10
    r11 = v12594;

    // 0x1806f7e54: shr r11, 0x20
    r11 = t248;

    // 0x1806f7e58: shr r11, cl
    r11 = t249;

    // 0x1806f7e5b: and bl, r14b
    rbx = t250;

    // 0x1806f7e5e: xor r11, r10
    r11 = t251;

    // 0x1806f7e61: imul r11, rdi
    r11 = t252;

    // 0x1806f7e65: xor r11, rdx
    r11 = t253;

    // 0x1806f7e77: sete sil
    rsi = t254;

    // 0x1806f7e85: xor r15, rdi
    r15 = t255;

    // 0x1806f7e88: imul r15, rdi
    r15 = t256;

    // 0x1806f7e8c: mov rcx, r15
    rcx = v12676;

    // 0x1806f7e8f: shr rcx, 0x3c
    rcx = t257;

    // 0x1806f7e93: mov r10, r15
    r10 = v12676;

    // 0x1806f7e96: shr r10, 0x20
    r10 = t258;

    // 0x1806f7e9a: shr r10, cl
    r10 = t259;

    // 0x1806f7e9d: movzx ecx, bl
    rcx = t260;

    // 0x1806f7ea0: and esi, ecx
    rsi = t261;

    // 0x1806f7ea2: mov r11, rsi
    r11 = v12710;

    // 0x1806f7ea9: xor r10, r15
    r10 = t262;

    // 0x1806f7eac: imul r10, rdi
    r10 = t263;

    // 0x1806f7eb0: xor r10, rdx
    r10 = t264;

    // 0x1806f7eb3: add r9, rax
    r9 = v12570;

    // 0x1806f7eb6: sub r10, r9
    r10 = t265;

    // 0x1806f7ec3: add rsi, r10
    rsi = t266;

    // 0x1806f7ed0: mov r10, qword ptr [rbp - 0x68]
    r10 = v11326;

    // 0x1806f7ed4: mov rdi, r10
    rdi = v12776;

    // 0x1806f7ed7: xor rdi, rdx
    rdi = v12774;

    // 0x1806f7ede: mov rcx, rdi
    rcx = v12787;

    // 0x1806f7ee5: mov rax, rdi
    rax = v12787;

    // 0x1806f7eef: imul rsi, r11
    rsi = t267;

    // 0x1806f7ef3: add rsi, r9
    rsi = t268;

    // 0x1806f7f07: mov r9, r10
    r9 = v12776;

    // 0x1806f7f0a: mov r11, r10
    r11 = v12776;

    // 0x1806f7f0d: xor r9, rdi
    r9 = v12839;

    // 0x1806f7f14: mov rcx, r9
    rcx = v12852;

    // 0x1806f7f1b: mov rdx, r9
    rdx = v12852;

    // 0x1806f7f39: mov r9, r10
    r9 = v12776;

    // 0x1806f7f3c: xor r9, rdi
    r9 = v12899;

    // 0x1806f7f43: mov rcx, r9
    rcx = v12910;

    // 0x1806f7f4a: mov r10, r9
    r10 = v12910;

    // 0x1806f7f88: sub r10, rsi
    r10 = t269;

    // 0x1806f7fa9: mov r8, r11
    r8 = v12843;

    // 0x1806f7fac: xor r8, rdi
    r8 = v13027;

    // 0x1806f7fb3: mov rcx, r8
    rcx = v13038;

    // 0x1806f7fba: mov r9, r8
    r9 = v13038;

    // 0x1806f7ff5: mov rdi, r11
    rdi = v12843;

    // 0x1806f7ff8: xor rdi, rdx
    rdi = v13108;

    // 0x1806f7fff: mov rcx, rdi
    rcx = v13119;

    // 0x1806f8006: mov r8, rdi
    r8 = v13119;

    // 0x1806f8021: mov rax, r8
    rax = v13159;

    // 0x1806f8024: sub rax, rsi
    rax = t270;

    // 0x1806f8027: sub rax, r10
    rax = v13179;

    // 0x1806f8034: add rdx, rax
    rdx = t271;

    // 0x1806f8041: mov r11, qword ptr [rbp - 8]
    r11 = v11108;

    // 0x1806f8045: mov rbx, r11
    rbx = v13207;

    // 0x1806f8048: xor rbx, r8
    rbx = t272;

    // 0x1806f804b: imul rbx, r8
    rbx = t273;

    // 0x1806f804f: mov rcx, rbx
    rcx = v13218;

    // 0x1806f8052: shr rcx, 0x3c
    rcx = t274;

    // 0x1806f8056: mov r9, rbx
    r9 = v13218;

    // 0x1806f8059: shr r9, 0x20
    r9 = t275;

    // 0x1806f805d: shr r9, cl
    r9 = t276;

    // 0x1806f806a: mov r14, r11
    r14 = v13207;

    // 0x1806f806d: xor r14, rdi
    r14 = t277;

    // 0x1806f8070: imul r14, rdi
    r14 = t278;

    // 0x1806f8074: mov rcx, r14
    rcx = v13258;

    // 0x1806f8077: shr rcx, 0x3c
    rcx = t279;

    // 0x1806f807b: mov rax, r14
    rax = v13258;

    // 0x1806f807e: shr rax, 0x20
    rax = t280;

    // 0x1806f8082: shr rax, cl
    rax = t281;

    // 0x1806f8085: xor r9, rbx
    r9 = t282;

    // 0x1806f8088: imul r9, r8
    r9 = t283;

    // 0x1806f808c: xor rax, r14
    rax = t284;

    // 0x1806f808f: imul rax, rdi
    rax = t285;

    // 0x1806f8093: xor r9, rax
    r9 = t286;

    // 0x1806f80a0: xor r8, r9
    r8 = t287;

    // 0x1806f80ad: mov r9, r11
    r9 = v13207;

    // 0x1806f80b0: xor r9, rdi
    r9 = t288;

    // 0x1806f80b3: imul r9, rdi
    r9 = t289;

    // 0x1806f80b7: mov rcx, r9
    rcx = v13336;

    // 0x1806f80ba: shr rcx, 0x3c
    rcx = t290;

    // 0x1806f80be: mov r14, r9
    r14 = v13336;

    // 0x1806f80c1: shr r14, 0x20
    r14 = t291;

    // 0x1806f80c5: shr r14, cl
    r14 = t292;

    // 0x1806f80c8: xor r14, r9
    r14 = t293;

    // 0x1806f80cb: imul r14, rdi
    r14 = t294;

    // 0x1806f80cf: xor r14, rax
    r14 = t295;

    // 0x1806f80dc: xor rbx, r14
    rbx = t296;

    // 0x1806f80e9: mov r9, r11
    r9 = v13207;

    // 0x1806f80ec: xor r9, rdi
    r9 = t297;

    // 0x1806f80ef: imul r9, rdi
    r9 = t298;

    // 0x1806f80f3: mov rcx, r9
    rcx = v13403;

    // 0x1806f80f6: shr rcx, 0x3c
    rcx = t299;

    // 0x1806f80fa: mov r14, r9
    r14 = v13403;

    // 0x1806f80fd: shr r14, 0x20
    r14 = t300;

    // 0x1806f8101: shr r14, cl
    r14 = t301;

    // 0x1806f8104: or rbx, r8
    rbx = t302;

    // 0x1806f8107: xor r14, r9
    r14 = t303;

    // 0x1806f810a: imul r14, rdi
    r14 = t304;

    // 0x1806f810e: xor r14, rax
    r14 = t305;

    // 0x1806f811b: xor rcx, r14
    rcx = t306;

    // 0x1806f8129: mov r14, qword ptr [rbp - 0x10]
    r14 = v11717;

    // 0x1806f8138: add r8, rsi
    r8 = v12820;

    // 0x1806f8145: sub r9, r8
    r9 = t307;

    // 0x1806f814c: mov r12, rdi
    r12 = v13490;

    // 0x1806f8155: or rcx, rbx
    rcx = t308;

    // 0x1806f8158: sete dil
    rdi = t309;

    // 0x1806f815c: mov r15, rdi
    r15 = v13543;

    // 0x1806f8169: xor r11, rdi
    r11 = t310;

    // 0x1806f816c: imul r11, rdi
    r11 = t311;

    // 0x1806f8170: mov rcx, r11
    rcx = v13556;

    // 0x1806f8173: shr rcx, 0x3c
    rcx = t312;

    // 0x1806f8177: mov rbx, r11
    rbx = v13556;

    // 0x1806f817a: shr rbx, 0x20
    rbx = t313;

    // 0x1806f817e: shr rbx, cl
    rbx = t314;

    // 0x1806f8184: xor rbx, r11
    rbx = t315;

    // 0x1806f8187: imul rbx, rdi
    rbx = t316;

    // 0x1806f818b: xor rbx, rax
    rbx = t317;

    // 0x1806f818e: sub rbx, rsi
    rbx = t318;

    // 0x1806f8191: sub rbx, r10
    rbx = v13610;

    // 0x1806f8194: sub rbx, rdx
    rbx = v13618;

    // 0x1806f8197: sub rbx, r9
    rbx = v13626;

    // 0x1806f81a4: add rax, rbx
    rax = t319;

    // 0x1806f81a7: add r8, qword ptr [rbp - 0x98]
    r8 = t320;

    // 0x1806f81ae: add r8, r9
    r8 = v13652;

    // 0x1806f81bb: add rcx, r8
    rcx = t321;

    // 0x1806f81c6: add rcx, rax
    rcx = v13670;

    // 0x1806f81cd: mov rdi, qword ptr [rbp - 0x30]
    rdi = v11354;

    // 0x1806f81d1: mov rax, qword ptr [rbp - 0x40]
    rax = v11121;

    // 0x1806f81d5: sub rax, rdi
    rax = v13714;

    // 0x1806f81d8: mov r11, qword ptr [rbp - 0x18]
    r11 = v12994;

    // 0x1806f81dc: or r11, r12
    r11 = v13516;

    // 0x1806f81df: mov r12, r11
    r12 = v13726;

    // 0x1806f81e2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v12557;

    // 0x1806f81e6: or r12, rcx
    r12 = v13735;

    // 0x1806f81e9: or r13, r15
    r13 = v13585;

    // 0x1806f81f0: mov rdx, qword ptr [rbp - 0x60]
    rdx = v12710;

    // 0x1806f81f4: or r12, rdx
    r12 = t322;

    // 0x1806f81f7: or r12, r13
    r12 = v13764;

    // 0x1806f81fa: mov rsi, r12
    rsi = v13771;

    // 0x1806f81fd: mov r10, qword ptr [rbp - 0x20]
    r10 = v12327;

    // 0x1806f8201: or rsi, r10
    rsi = v13778;

    // 0x1806f820b: imul rax, rsi
    rax = t323;

    // 0x1806f820f: add rax, rdi
    rax = v13800;

    // 0x1806f8216: mov rax, qword ptr [rbp - 0x38]
    rax = v11215;

    // 0x1806f821a: sub rax, qword ptr [rbp - 0x78]
    rax = v13823;

    // 0x1806f8226: or rdx, rcx
    rdx = t324;

    // 0x1806f8230: mov r9, qword ptr [rbp - 0xd8]
    r9 = v11313;

    // 0x1806f8237: mov r13d, r9d
    r13 = t325;

    // 0x1806f823f: and r13d, edx
    r13 = t326;

    // 0x1806f8247: mov ecx, r9d
    rcx = t327;

    // 0x1806f824a: and ecx, eax
    rcx = t328;

    // 0x1806f824c: add ecx, ecx
    rcx = t329;

    // 0x1806f824e: add eax, r9d
    rax = t330;

    // 0x1806f8251: and eax, edx
    rax = t331;

    // 0x1806f8253: neg ecx
    rcx = t332;

    // 0x1806f8255: add ecx, r9d
    rcx = t333;

    // 0x1806f8258: add ecx, 0x4ff913
    rcx = t334;

    // 0x1806f825e: and ecx, edx
    rcx = t335;

    // 0x1806f8260: mov rsi, r9
    rsi = v13866;

    // 0x1806f8263: shr rsi, 0x18
    rsi = t336;

    // 0x1806f8267: mov r8d, esi
    r8 = t337;

    // 0x1806f826a: and r8d, edx
    r8 = t338;

    // 0x1806f8273: mov rbx, r9
    rbx = v13866;

    // 0x1806f8276: shr rbx, 0x17
    rbx = t339;

    // 0x1806f827a: and ebx, 0xff8d920a
    rbx = t340;

    // 0x1806f8284: seta dil
    rdi = t341;

    // 0x1806f828b: adc esi, 0xffc6c905
    rsi = t342;

    // 0x1806f8291: mov eax, esi
    rax = t342;

    // 0x1806f8293: sub eax, ebx
    rax = t343;

    // 0x1806f8295: sub eax, edi
    rax = t344;

    // 0x1806f8297: mov edx, eax
    rdx = t344;

    // 0x1806f8299: shl rax, 0x18
    rax = t345;

    // 0x1806f829d: or rcx, rax
    rcx = t346;

    // 0x1806f82a0: and edx, r15d
    rdx = t347;

    // 0x1806f82a3: and esi, r15d
    rsi = t348;

    // 0x1806f82a6: mov r13, r9
    r13 = v13866;

    // 0x1806f82a9: shr r13, 0x30
    r13 = t349;

    // 0x1806f82ad: shr r9, 0x2f
    r9 = t350;

    // 0x1806f82b1: and r9d, 0x446b
    r9 = t351;

    // 0x1806f82bc: seta al
    rax = t352;

    // 0x1806f82c9: mov r15, qword ptr [rbp - 0xd0]
    r15 = v11853;

    // 0x1806f82d0: mov r14, qword ptr [rbp - 0xc8]
    r14 = v11923;

    // 0x1806f82db: or ebx, edi
    rbx = t353;

    // 0x1806f82dd: neg ebx
    rbx = t354;

    // 0x1806f82e7: sete dl
    rdx = t355;

    // 0x1806f82ea: and edx, edi
    rdx = t356;

    // 0x1806f82ec: or edx, eax
    rdx = t357;

    // 0x1806f82ee: add edx, r9d
    rdx = t358;

    // 0x1806f82f4: mov r8, qword ptr [rbp - 0x80]
    r8 = v11149;

    // 0x1806f82f8: mov rsi, qword ptr [rbp - 0x10]
    rsi = v13693;

    // 0x1806f82ff: mov rsi, qword ptr [rbp - 0x40]
    rsi = v13804;

    // 0x1806f8307: adc r13w, 0
    r13 = t359;

    // 0x1806f830c: sub r13d, edx
    r13 = t360;

    // 0x1806f8319: and rcx, rax
    rcx = t361;

    // 0x1806f831c: add r13d, 0x2235
    r13 = t362;

    // 0x1806f8323: shl r13, 0x30
    r13 = t363;

    // 0x1806f8327: mov rdx, qword ptr [rbp - 0x78]
    rdx = v11496;

    // 0x1806f832b: sub rcx, rdx
    rcx = v14251;

    // 0x1806f832e: add rcx, r13
    rcx = t364;

    // 0x1806f8331: mov rdi, qword ptr [rbp - 8]
    rdi = v13744;

    // 0x1806f8335: or rdi, r11
    rdi = v13726;

    // 0x1806f833c: sub rcx, r10
    rcx = v14284;

    // 0x1806f833f: mov rsi, qword ptr [rbp - 0x38]
    rsi = v13825;

    // 0x1806f8343: sub rsi, r10
    rsi = v14320;

    // 0x1806f834a: mov r10, rdx
    r10 = v14274;

    // 0x1806f834d: mov r14, qword ptr [rbp - 0xa0]
    r14 = v13848;

    // 0x1806f8354: imul rcx, r14
    rcx = t365;

    // 0x1806f8358: add rax, rcx
    rax = v14336;

    // 0x1806f835b: sub rsi, rcx
    rsi = t366;

    // 0x1806f8362: add rsi, rax
    rsi = v14340;

    // 0x1806f8369: mov r11, qword ptr [rbp - 0x28]
    r11 = v12310;

    // 0x1806f8382: mov r9, qword ptr [rbp - 0xe8]
    r9 = v11272;

    // 0x1806f8389: mov rcx, r9
    rcx = v14401;

    // 0x1806f838c: imul rcx, rdx
    rcx = t367;

    // 0x1806f8390: add rcx, qword ptr [rbp - 0x70]
    rcx = v14405;

    // 0x1806f839e: mov rax, qword ptr [rbp - 0xf0]
    rax = v11300;

    // 0x1806f83a5: imul r13, rax
    r13 = t368;

    // 0x1806f83a9: mov rsi, qword ptr [rbp - 0x30]
    rsi = v11354;

    // 0x1806f83ad: sub rax, rsi
    rax = v14419;

    // 0x1806f83b0: mov rdi, qword ptr [rbp - 0x20]
    rdi = v12327;

    // 0x1806f83b4: mov r8, rdi
    r8 = v14435;

    // 0x1806f83bb: sub r13, rsi
    r13 = v14421;

    // 0x1806f83be: sub r13, r8
    r13 = v14443;

    // 0x1806f83c1: imul r13, r14
    r13 = t369;

    // 0x1806f83c5: mov r15, qword ptr [rbp - 0x68]
    r15 = v11326;

    // 0x1806f83db: mov rsi, rbx
    rsi = v14471;

    // 0x1806f83de: sub rsi, r15
    rsi = v14475;

    // 0x1806f83e1: add rsi, r10
    rsi = v14332;

    // 0x1806f83e8: or r14, qword ptr [rbp - 0x88]
    r14 = t370;

    // 0x1806f83ef: or r14, r11
    r14 = t371;

    // 0x1806f83f2: imul r14, rcx
    r14 = t372;

    // 0x1806f8400: imul rcx, r9
    rcx = t373;

    // 0x1806f8407: imul rdx, r9
    rdx = t374;

    // 0x1806f840b: mov r11, r9
    r11 = v14401;

    // 0x1806f8418: imul r9, r11
    r9 = t375;

    // 0x1806f841c: add rcx, r14
    rcx = t376;

    // 0x1806f841f: sub rdx, r14
    rdx = t377;

    // 0x1806f8422: sub r9, r14
    r9 = t378;

    // 0x1806f8425: mov r11, rdx
    r11 = v14548;

    // 0x1806f8428: mov r14, qword ptr [rbp - 0x18]
    r14 = v12994;

    // 0x1806f8430: add rcx, r11
    rcx = v14540;

    // 0x1806f8433: sub r9, r11
    r9 = v14556;

    // 0x1806f8436: sub rdx, r11
    rdx = v14548;

    // 0x1806f8439: mov r11, qword ptr [rbp - 0xa8]
    r11 = v13101;

    // 0x1806f8444: add rcx, r9
    rcx = v14572;

    // 0x1806f8447: sub rdx, r9
    rdx = v14588;

    // 0x1806f844a: mov r9, qword ptr [rbp - 0x50]
    r9 = v13585;

    // 0x1806f844e: or r9, qword ptr [rbp - 0x48]
    r9 = v13490;

    // 0x1806f8456: add rdx, rcx
    rdx = v14602;

    // 0x1806f8459: mov r9, qword ptr [rbp - 0x80]
    r9 = v11149;

    // 0x1806f8464: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v11285;

    // 0x1806f846b: sub rcx, r10
    rcx = v14652;

    // 0x1806f846e: imul rcx, qword ptr [rbp - 0xb0]
    rcx = t379;

    // 0x1806f8476: add rcx, r10
    rcx = v14662;

    // 0x1806f8480: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11354;

    // 0x1806f8484: add rcx, r8
    rcx = v14439;

    // 0x1806f8487: sub rax, r8
    rax = v14427;

    // 0x1806f848a: add rcx, r13
    rcx = v14459;

    // 0x1806f848d: sub rax, r13
    rax = t380;

    // 0x1806f8495: add rax, rcx
    rax = v14703;

    // 0x1806f849f: mov r13, r9
    r13 = v14639;

    // 0x1806f84b0: sub rbx, rsi
    rbx = v14471;

    // 0x1806f84b3: mov rdx, rbx
    rdx = v14750;

    // 0x1806f84ba: mov r10, r14
    r10 = v14566;

    // 0x1806f84cb: add rax, rbx
    rax = v14750;

    // 0x1806f84ce: sub rax, rdx
    rax = v14772;

    // 0x1806f84d5: mov r14, r11
    r14 = v14596;

    // 0x1806f84e1: mov r9, rdi
    r9 = v14794;

    // 0x1806f84e4: or r9, r8
    r9 = v14796;

    // 0x1806f84ea: add r9, rdi
    r9 = v14807;

    // 0x1806f84f4: add rdi, r8
    rdi = v14796;

    // 0x1806f8519: add rdi, r11
    rdi = v14881;

    // 0x1806f851c: mov r8, rbx
    r8 = v14750;

    // 0x1806f851f: sub r8, r15
    r8 = v14896;

    // 0x1806f8522: add r8, rdi
    r8 = v14888;

    // 0x1806f8525: sub r8, rdx
    r8 = v14906;

    // 0x1806f8528: sub r8, rax
    r8 = v14914;

    // 0x1806f852b: add rax, rdx
    rax = v14760;

    // 0x1806f852e: add rcx, r15
    rcx = v14463;

    // 0x1806f8531: add rcx, rsi
    rcx = v14493;

    // 0x1806f8534: sub rbx, rax
    rbx = v14750;

    // 0x1806f8537: add rcx, rax
    rcx = v14930;

    // 0x1806f853a: mov r15, qword ptr [rbp - 0x48]
    r15 = v13490;

    // 0x1806f8542: sub rbx, r8
    rbx = v14954;

    // 0x1806f8545: add rcx, r8
    rcx = v14972;

    // 0x1806f8548: mov r11, qword ptr [rbp - 0x50]
    r11 = v13585;

    // 0x1806f8550: add rcx, rbx
    rcx = v14994;

    // 0x1806f855a: or r12, qword ptr [rbp - 0x88]
    r12 = t381;

    // 0x1806f8561: or r12, qword ptr [rbp - 0x28]
    r12 = t382;

    // 0x1806f856f: imul rax, r12
    rax = t383;

    // 0x1806f857d: add rcx, rax
    rcx = t384;

    // 0x1806f8599: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v12057;

    // 0x1806f85a7: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v13159;

    // 0x1806f85b1: sub rcx, rax
    rcx = v15080;

    // 0x1806f85b4: mov rsi, rcx
    rsi = v15088;

    // 0x1806f85cb: add rdx, rax
    rdx = v15108;

    // 0x1806f85df: add rax, rcx
    rax = v15126;

    // 0x1806f85f3: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12327;

    // 0x1806f8613: add rcx, rdx
    rcx = v15171;

    // 0x1806f8616: imul rcx, qword ptr [rbp - 0x58]
    rcx = v15173;

    // 0x1806f862b: imul rsi, qword ptr [rbp - 0x60]
    rsi = t385;

    // 0x1806f8630: sub rdx, rsi
    rdx = t386;

    // 0x1806f863d: add rdi, rdx
    rdi = t387;

    // 0x1806f8644: sub rdx, rdi
    rdx = v15207;

    // 0x1806f8651: add r8, rdx
    r8 = t388;

    // 0x1806f8658: sub rdx, r8
    rdx = v15229;

    // 0x1806f8665: add r9, rdx
    r9 = t389;

    // 0x1806f866c: sub rdx, r9
    rdx = v15251;

    // 0x1806f8679: add r10, rdx
    r10 = t390;

    // 0x1806f8680: add rax, qword ptr [rbp - 0x90]
    rax = v11134;

    // 0x1806f868a: add rax, rsi
    rax = t391;

    // 0x1806f868d: add rax, rdi
    rax = v15311;

    // 0x1806f8690: add rax, r8
    rax = v15319;

    // 0x1806f8693: add rax, r9
    rax = v15327;

    // 0x1806f8696: add rax, r10
    rax = v15335;

    // 0x1806f86a3: add rcx, rax
    rcx = t392;

    // 0x1806f86a6: add rcx, qword ptr [rbp - 0x10]
    rcx = t393;

    // 0x1806f86aa: mov r12, r13
    r12 = v14742;

    // 0x1806f86b4: pop rbp
    rbp = v11068;

    // 0x1803d1a3d: mov rsp, r12
    rsp = v15369;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9481;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v14219;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14360;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v14631;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v14666;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10039;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10078;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10111;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v10182;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v14723;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v10375;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v14998;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10559;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v15047;

    // 0x18004bf23: mov r10, rcx
    r10 = v15411;

    // 0x18004bf26: imul r10, r9
    r10 = t394;

    // 0x18004bf2a: mov r8, r10
    r8 = v15594;

    // 0x18004bf2d: shr r8, 0x20
    r8 = t395;

    // 0x18004bf31: mov rcx, r10
    rcx = v15594;

    // 0x18004bf34: shr rcx, 0x3c
    rcx = t396;

    // 0x18004bf38: mov rax, r8
    rax = v15600;

    // 0x18004bf3b: shr rax, cl
    rax = t397;

    // 0x18004bf48: mov rdi, rdx
    rdi = v15413;

    // 0x18004bf4b: xor rax, r10
    rax = t398;

    // 0x18004bf4e: imul rax, r9
    rax = t399;

    // 0x18004bf52: shr r8, cl
    r8 = t400;

    // 0x18004bf55: mov rdx, qword ptr [rsp + 0x28]
    rdx = v15411;

    // 0x18004bf5a: xor rax, rdx
    rax = t401;

    // 0x18004bf5d: xor r8, r10
    r8 = t402;

    // 0x18004bf60: imul r8, r9
    r8 = t403;

    // 0x18004bf64: xor r8, rdx
    r8 = t404;

    // 0x18004bf71: imul rcx, r8
    rcx = t405;

    // 0x18004bf7f: xor rbx, rdx
    rbx = t406;

    // 0x18004bf82: xor rbx, rcx
    rbx = t407;

    // 0x18004bf8f: imul rcx, r8
    rcx = t408;

    // 0x18004bf9d: xor r9, rdx
    r9 = t409;

    // 0x18004bfa0: xor r9, rcx
    r9 = t410;

    // 0x18004bfb2: imul rcx, r8
    rcx = t411;

    // 0x18004bfc0: xor r15, rcx
    r15 = t412;

    // 0x18004bfcd: imul rcx, rax
    rcx = t413;

    // 0x18004bfd8: sub r12, rcx
    r12 = t414;

    // 0x18004bfe5: imul rcx, rax
    rcx = t415;

    // 0x18004bff0: sub r13, rcx
    r13 = t416;

    // 0x18004bffa: sub rbp, rcx
    rbp = t417;

    // 0x18004c007: imul rcx, rax
    rcx = t418;

    // 0x18004c012: sub rsi, rcx
    rsi = t419;

    // 0x18004c015: mov rdx, qword ptr [rdi + 0x10]
    rdx = 0x0;

    // 0x18004c019: mov rcx, qword ptr [rsp + 0x28]
    rcx = v15411;

    // 0x18004c01e: call r12
    rsp = 0x7fff001fef78;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t420;
    *(uint8_t*)0x7fff001fee4e = t421;
    *(uint8_t*)0x7fff001fee4d = t422;
    *(uint8_t*)0x7fff001fee4c = t423;
    *(uint8_t*)0x7fff001fee4b = t424;
    *(uint8_t*)0x7fff001fee4a = t425;
    *(uint8_t*)0x7fff001fee49 = t426;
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
    *(uint8_t*)0x7fff001fee7f = t427;
    *(uint8_t*)0x7fff001fee7e = t428;
    *(uint8_t*)0x7fff001fee7d = t429;
    *(uint8_t*)0x7fff001fee7c = t430;
    *(uint8_t*)0x7fff001fee7b = t431;
    *(uint8_t*)0x7fff001fee7a = t432;
    *(uint8_t*)0x7fff001fee79 = t433;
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
    *(uint8_t*)0x7fff001fee27 = t434;
    *(uint8_t*)0x7fff001fee26 = t435;
    *(uint8_t*)0x7fff001fee25 = t436;
    *(uint8_t*)0x7fff001fee24 = t437;
    *(uint8_t*)0x7fff001fee23 = t438;
    *(uint8_t*)0x7fff001fee22 = t439;
    *(uint8_t*)0x7fff001fee21 = t440;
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
    *(uint8_t*)0x7fff001feebf = t441;
    *(uint8_t*)0x7fff001feebe = t442;
    *(uint8_t*)0x7fff001feebd = t443;
    *(uint8_t*)0x7fff001feebc = t444;
    *(uint8_t*)0x7fff001feebb = t445;
    *(uint8_t*)0x7fff001feeba = t446;
    *(uint8_t*)0x7fff001feeb9 = t447;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t448;
    *(uint8_t*)0x7fff001feec6 = t449;
    *(uint8_t*)0x7fff001feec5 = t450;
    *(uint8_t*)0x7fff001feec4 = t451;
    *(uint8_t*)0x7fff001feec3 = t452;
    *(uint8_t*)0x7fff001feec2 = t453;
    *(uint8_t*)0x7fff001feec1 = t454;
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
    *(uint8_t*)0x7fff001feee7 = t455;
    *(uint8_t*)0x7fff001feee6 = t456;
    *(uint8_t*)0x7fff001feee5 = t457;
    *(uint8_t*)0x7fff001feee4 = t458;
    *(uint8_t*)0x7fff001feee3 = t459;
    *(uint8_t*)0x7fff001feee2 = t460;
    *(uint8_t*)0x7fff001feee1 = t461;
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
    *(uint8_t*)0x7fff001feeff = t462;
    *(uint8_t*)0x7fff001feefe = t463;
    *(uint8_t*)0x7fff001feefd = t464;
    *(uint8_t*)0x7fff001feefc = t465;
    *(uint8_t*)0x7fff001feefb = t466;
    *(uint8_t*)0x7fff001feefa = t467;
    *(uint8_t*)0x7fff001feef9 = t468;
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
    *(uint8_t*)0x7fff001fef0f = t469;
    *(uint8_t*)0x7fff001fef0e = t470;
    *(uint8_t*)0x7fff001fef0d = t471;
    *(uint8_t*)0x7fff001fef0c = t472;
    *(uint8_t*)0x7fff001fef0b = t473;
    *(uint8_t*)0x7fff001fef0a = t474;
    *(uint8_t*)0x7fff001fef09 = t475;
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
    *(uint8_t*)0x7fff001fef37 = t476;
    *(uint8_t*)0x7fff001fef36 = t477;
    *(uint8_t*)0x7fff001fef35 = t478;
    *(uint8_t*)0x7fff001fef34 = t479;
    *(uint8_t*)0x7fff001fef33 = t480;
    *(uint8_t*)0x7fff001fef32 = t481;
    *(uint8_t*)0x7fff001fef31 = t482;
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
    *(uint8_t*)0x7fff001fef67 = t483;
    *(uint8_t*)0x7fff001fef66 = t484;
    *(uint8_t*)0x7fff001fef65 = t485;
    *(uint8_t*)0x7fff001fef64 = t486;
    *(uint8_t*)0x7fff001fef63 = t487;
    *(uint8_t*)0x7fff001fef62 = t488;
    *(uint8_t*)0x7fff001fef61 = t489;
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
    *(uint8_t*)0x7fff001fef7f = t490;
    *(uint8_t*)0x7fff001fef7e = t491;
    *(uint8_t*)0x7fff001fef7d = t492;
    *(uint8_t*)0x7fff001fef7c = t493;
    *(uint8_t*)0x7fff001fef7b = t494;
    *(uint8_t*)0x7fff001fef7a = t495;
    *(uint8_t*)0x7fff001fef79 = t496;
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
    *(uint8_t*)0x7fff001fefbf = t497;
    *(uint8_t*)0x7fff001fefbe = t498;
    *(uint8_t*)0x7fff001fefbd = t499;
    *(uint8_t*)0x7fff001fefbc = t500;
    *(uint8_t*)0x7fff001fefbb = t501;
    *(uint8_t*)0x7fff001fefba = t502;
    *(uint8_t*)0x7fff001fefb9 = t503;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c1607: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181065b8f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181065ba0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18078117a: push rbp
    *(uint8_t*)0x7fff001fee37 = t497;
    *(uint8_t*)0x7fff001fee36 = t498;
    *(uint8_t*)0x7fff001fee35 = t499;
    *(uint8_t*)0x7fff001fee34 = t500;
    *(uint8_t*)0x7fff001fee33 = t501;
    *(uint8_t*)0x7fff001fee32 = t502;
    *(uint8_t*)0x7fff001fee31 = t503;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180781185: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x180781190: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v2803;

    // 0x18078119c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t504;
    *(uint8_t*)0x7fff001fedf6 = t505;
    *(uint8_t*)0x7fff001fedf5 = t506;
    *(uint8_t*)0x7fff001fedf4 = t507;
    *(uint8_t*)0x7fff001fedf3 = t508;
    *(uint8_t*)0x7fff001fedf2 = t509;
    *(uint8_t*)0x7fff001fedf1 = t510;
    *(uint64_t*)0x7fff001fedf0 = v2816;

    // 0x1807811d0: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x614f0785d5c2b125;

    // 0x1807811d6: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2865;

    // 0x1807811e7: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x614f0785d5c2b126;

    // 0x180781207: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t511;
    *(uint8_t*)0x7fff001feda6 = t512;
    *(uint8_t*)0x7fff001feda5 = t513;
    *(uint8_t*)0x7fff001feda4 = t514;
    *(uint8_t*)0x7fff001feda3 = t515;
    *(uint8_t*)0x7fff001feda2 = t516;
    *(uint8_t*)0x7fff001feda1 = t517;
    *(uint64_t*)0x7fff001feda0 = v2829;

    // 0x180781212: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t518;
    *(uint8_t*)0x7fff001fec86 = t519;
    *(uint8_t*)0x7fff001fec85 = t520;
    *(uint8_t*)0x7fff001fec84 = t521;
    *(uint8_t*)0x7fff001fec83 = t522;
    *(uint8_t*)0x7fff001fec82 = t523;
    *(uint8_t*)0x7fff001fec81 = t524;
    *(uint64_t*)0x7fff001fec80 = v2916;

    // 0x18078122d: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t525;
    *(uint8_t*)0x7fff001fede6 = t526;
    *(uint8_t*)0x7fff001fede5 = t527;
    *(uint8_t*)0x7fff001fede4 = t528;
    *(uint8_t*)0x7fff001fede3 = t529;
    *(uint8_t*)0x7fff001fede2 = t530;
    *(uint8_t*)0x7fff001fede1 = t531;
    *(uint64_t*)0x7fff001fede0 = v2939;

    // 0x180781236: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v2952;

    // 0x180781242: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t532;
    *(uint8_t*)0x7fff001fedae = t533;
    *(uint8_t*)0x7fff001fedad = t534;
    *(uint8_t*)0x7fff001fedac = t535;
    *(uint8_t*)0x7fff001fedab = t536;
    *(uint8_t*)0x7fff001fedaa = t537;
    *(uint8_t*)0x7fff001feda9 = t538;
    *(uint64_t*)0x7fff001feda8 = v2965;

    // 0x180781251: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t539;
    *(uint8_t*)0x7fff001fedce = t540;
    *(uint8_t*)0x7fff001fedcd = t541;
    *(uint8_t*)0x7fff001fedcc = t542;
    *(uint8_t*)0x7fff001fedcb = t543;
    *(uint8_t*)0x7fff001fedca = t544;
    *(uint8_t*)0x7fff001fedc9 = t545;
    *(uint64_t*)0x7fff001fedc8 = v2978;

    // 0x18078125d: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t546;
    *(uint8_t*)0x7fff001fecb6 = t547;
    *(uint8_t*)0x7fff001fecb5 = t548;
    *(uint8_t*)0x7fff001fecb4 = t549;
    *(uint8_t*)0x7fff001fecb3 = t550;
    *(uint8_t*)0x7fff001fecb2 = t551;
    *(uint8_t*)0x7fff001fecb1 = t552;
    *(uint64_t*)0x7fff001fecb0 = v2991;

    // 0x180781274: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t553;
    *(uint8_t*)0x7fff001fec8e = t554;
    *(uint8_t*)0x7fff001fec8d = t555;
    *(uint8_t*)0x7fff001fec8c = t556;
    *(uint8_t*)0x7fff001fec8b = t557;
    *(uint8_t*)0x7fff001fec8a = t558;
    *(uint8_t*)0x7fff001fec89 = t559;
    *(uint64_t*)0x7fff001fec88 = v3006;

    // 0x180781283: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t560;
    *(uint8_t*)0x7fff001fed86 = t561;
    *(uint8_t*)0x7fff001fed85 = t562;
    *(uint8_t*)0x7fff001fed84 = t563;
    *(uint8_t*)0x7fff001fed83 = t564;
    *(uint8_t*)0x7fff001fed82 = t565;
    *(uint8_t*)0x7fff001fed81 = t566;
    *(uint64_t*)0x7fff001fed80 = v3019;

    // 0x180781292: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3032;

    // 0x1807812a1: mov qword ptr [rbp - 0x198], r14
    *(uint8_t*)0x7fff001fec9f = t567;
    *(uint8_t*)0x7fff001fec9e = t568;
    *(uint8_t*)0x7fff001fec9d = t569;
    *(uint8_t*)0x7fff001fec9c = t570;
    *(uint8_t*)0x7fff001fec9b = t571;
    *(uint8_t*)0x7fff001fec9a = t572;
    *(uint8_t*)0x7fff001fec99 = t573;
    *(uint64_t*)0x7fff001fec98 = v3045;

    // 0x1807812b0: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t574;
    *(uint8_t*)0x7fff001fedbe = t575;
    *(uint8_t*)0x7fff001fedbd = t576;
    *(uint8_t*)0x7fff001fedbc = t577;
    *(uint8_t*)0x7fff001fedbb = t578;
    *(uint8_t*)0x7fff001fedba = t579;
    *(uint8_t*)0x7fff001fedb9 = t580;
    *(uint64_t*)0x7fff001fedb8 = v3058;

    // 0x1807812bc: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3071;

    // 0x1807812c8: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t581;
    *(uint8_t*)0x7fff001fed8e = t582;
    *(uint8_t*)0x7fff001fed8d = t583;
    *(uint8_t*)0x7fff001fed8c = t584;
    *(uint8_t*)0x7fff001fed8b = t585;
    *(uint8_t*)0x7fff001fed8a = t586;
    *(uint8_t*)0x7fff001fed89 = t587;
    *(uint64_t*)0x7fff001fed88 = v3084;

    // 0x1807812e3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xd63d149b1e30090e;

    // 0x180781303: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3148;

    // 0x180781318: mov qword ptr [rcx + r9], rsi
    *(uint8_t*)0x7fff001fed67 = t546;
    *(uint8_t*)0x7fff001fed66 = t547;
    *(uint8_t*)0x7fff001fed65 = t548;
    *(uint8_t*)0x7fff001fed64 = t549;
    *(uint8_t*)0x7fff001fed63 = t550;
    *(uint8_t*)0x7fff001fed62 = t551;
    *(uint8_t*)0x7fff001fed61 = t552;
    *(uint64_t*)0x7fff001fed60 = v2991;

    // 0x18078133d: mov qword ptr [rcx + r9], r10
    *(uint8_t*)0x7fff001fed67 = t588;
    *(uint8_t*)0x7fff001fed66 = t589;
    *(uint8_t*)0x7fff001fed65 = t590;
    *(uint8_t*)0x7fff001fed64 = t591;
    *(uint8_t*)0x7fff001fed63 = t592;
    *(uint8_t*)0x7fff001fed62 = t593;
    *(uint8_t*)0x7fff001fed61 = t594;
    *(uint64_t*)0x7fff001fed60 = v2903;

    // 0x180781358: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = t595;
    *(uint8_t*)0x7fff001fec96 = t596;
    *(uint8_t*)0x7fff001fec95 = t597;
    *(uint8_t*)0x7fff001fec94 = t598;
    *(uint8_t*)0x7fff001fec93 = t599;
    *(uint8_t*)0x7fff001fec92 = t600;
    *(uint8_t*)0x7fff001fec91 = t601;
    *(uint64_t*)0x7fff001fec90 = v3246;

    // 0x180781369: cmp rdx, rcx
    *(bytes<0>*)<sym> = t602;

    // 0x18078136c: adc eax, 0
    *(bytes<0>*)<sym> = t603;

    // 0x1807813df: mov qword ptr [rcx + rax], rdi
    *(uint64_t*)0x7fff001fed60 = v3429;

    // 0x180781459: mov qword ptr [r9 + rax], rdi
    *(uint64_t*)0x7fff001fed60 = v3564;

    // 0x18078150d: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v3772;

    // 0x180781526: mov qword ptr [r9 + rax], rdi
    *(uint64_t*)0x7fff001fed60 = v3797;

    // 0x18078154f: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = 0x1f;
    *(uint8_t*)0x7fff001feca6 = 0xb6;
    *(uint8_t*)0x7fff001feca5 = 0x5;
    *(uint8_t*)0x7fff001feca4 = 0xa5;
    *(uint8_t*)0x7fff001feca3 = 0x7;
    *(uint8_t*)0x7fff001feca2 = 0x9b;
    *(uint8_t*)0x7fff001feca1 = 0x3c;
    *(uint64_t*)0x7fff001feca0 = v3831;

    // 0x1807815a7: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = 0xe0;
    *(uint8_t*)0x7fff001fecae = 0x49;
    *(uint8_t*)0x7fff001fecad = 0xfa;
    *(uint8_t*)0x7fff001fecac = 0x5a;
    *(uint8_t*)0x7fff001fecab = 0xf8;
    *(uint8_t*)0x7fff001fecaa = 0x64;
    *(uint8_t*)0x7fff001feca9 = 0xc4;
    *(uint64_t*)0x7fff001feca8 = v3927;

    // 0x1807815d0: mov qword ptr [rbx + rax], r9
    *(uint64_t*)0x7fff001fed60 = v3986;

    // 0x18078164d: mov qword ptr [r9 + rax], rdi
    *(uint64_t*)0x7fff001fed60 = v4136;

    // 0x1807816bd: mov qword ptr [rdi + rax], rdx
    *(uint64_t*)0x7fff001fed60 = v4267;

    // 0x18078176a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4265;

    // 0x18078178a: mov qword ptr [rdx + rax], r10
    *(uint64_t*)0x7fff001fed60 = v4524;

    // 0x180781859: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2895;

    // 0x180781861: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4656;

    // 0x18078189c: mov r15d, ecx
    *(bytes<0>*)<sym> = t604;

    // 0x18078189f: and r15d, r13d
    *(bytes<0>*)<sym> = t605;

    // 0x1807818a2: lea eax, [rcx + 0x18]
    *(bytes<0>*)<sym> = t606;

    // 0x1807818a5: and eax, r13d
    *(bytes<0>*)<sym> = t607;

    // 0x1807818b2: mov ebx, r10d
    *(bytes<0>*)<sym> = t608;

    // 0x1807818b5: and ebx, r13d
    *(bytes<0>*)<sym> = t609;

    // 0x1807818b8: cmp eax, r15d
    *(bytes<0>*)<sym> = t610;

    // 0x1807818bb: mov ecx, r10d
    *(bytes<0>*)<sym> = t608;

    // 0x1807818be: adc ecx, 0
    *(bytes<0>*)<sym> = t611;

    // 0x1807818ca: and edx, r13d
    *(bytes<0>*)<sym> = t612;

    // 0x1807818d4: cmp edx, ebx
    *(bytes<0>*)<sym> = t613;

    // 0x1807818d6: mov ecx, r14d
    *(bytes<0>*)<sym> = t614;

    // 0x1807818dc: movzx ecx, cl
    *(bytes<0>*)<sym> = t615;
    *(bytes<0>*)<sym> = t616;

    // 0x1807818ff: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x149b395e689f3d5a;

    // 0x180781906: mov dword ptr [rbp - 0x28], edi
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x180781923: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5069;

    // 0x180781927: lea edi, [rsi + 0x20]
    *(bytes<0>*)<sym> = t617;

    // 0x18078192a: and edi, r13d
    *(bytes<0>*)<sym> = t618;

    // 0x18078192d: cmp edi, r15d
    *(bytes<0>*)<sym> = t619;

    // 0x180781930: adc r10d, 0
    *(bytes<0>*)<sym> = t620;

    // 0x18078194d: and r9d, r13d
    *(bytes<0>*)<sym> = t621;

    // 0x180781950: cmp r9d, ebx
    *(bytes<0>*)<sym> = t622;

    // 0x180781957: movzx r9d, r14b
    *(bytes<0>*)<sym> = t623;
    *(bytes<0>*)<sym> = t624;

    // 0x18078199c: cmp r11, 0xc
    *(bytes<0>*)<sym> = t625;

    // 0x1807819a0: adc r9d, 0
    *(bytes<0>*)<sym> = t626;

    // 0x1807819ae: movups xmmword ptr [rbx + r8], xmm0
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x1807819c9: mov ebx, r9d
    *(bytes<0>*)<sym> = t627;

    // 0x1807819d2: and ebx, r14d
    *(bytes<0>*)<sym> = t628;

    // 0x1807819d5: lea r15d, [r9 + 0x30]
    *(bytes<0>*)<sym> = t629;

    // 0x1807819d9: and r15d, r14d
    *(bytes<0>*)<sym> = t630;

    // 0x1807819e6: mov r9d, r8d
    *(bytes<0>*)<sym> = t631;

    // 0x1807819e9: and r9d, r14d
    *(bytes<0>*)<sym> = t632;

    // 0x1807819ec: cmp r15d, ebx
    *(bytes<0>*)<sym> = t633;

    // 0x1807819ef: adc r8d, 0
    *(bytes<0>*)<sym> = t634;

    // 0x1807819fd: and ebx, r14d
    *(bytes<0>*)<sym> = t635;

    // 0x180781a07: cmp ebx, r9d
    *(bytes<0>*)<sym> = t636;

    // 0x180781a16: movzx eax, r8b
    *(bytes<0>*)<sym> = t637;
    *(bytes<0>*)<sym> = t638;

    // 0x180781a47: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5411;

    // 0x180781a55: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5509;

    // 0x180781a5f: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5413;

    // 0x180781a6c: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180781a73: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180781a96: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5625;

    // 0x180781aa8: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180781aaf: test ebx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180781abd: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180781b5a: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5895;

    // 0x180781b6b: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v5786;

    // 0x180781ba1: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5986;

    // 0x180781bec: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6080;

    // 0x180781bfd: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6102;

    // 0x180781c4e: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v6201;

    // 0x180781c61: mov qword ptr [rbp - 0x100], r9
    *(uint64_t*)0x7fff001fed30 = v6222;

    // 0x180781c9c: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v6287;

    // 0x180781ca3: mov qword ptr [rdx + rdi], rax
    *(uint64_t*)0x7fff001fed60 = v6287;

    // 0x180781cb1: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v3125;

    // 0x180781db3: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x1e;
    *(uint8_t*)0x7fff001fecce = 0x87;
    *(uint8_t*)0x7fff001feccd = 0x22;
    *(uint8_t*)0x7fff001feccc = 0x63;
    *(uint8_t*)0x7fff001feccb = 0xae;
    *(uint8_t*)0x7fff001fecca = 0x4e;
    *(uint8_t*)0x7fff001fecc9 = 0x2;
    *(uint64_t*)0x7fff001fecc8 = v6621;

    // 0x180781e08: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x841d35d13b5db79a;

    // 0x180781e18: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6737;

    // 0x180781ec6: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v6942;

    // 0x180781f12: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7040;

    // 0x180781f27: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v7066;

    // 0x180781f6f: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x73;
    *(uint8_t*)0x7fff001fecd6 = 0x39;
    *(uint8_t*)0x7fff001fecd5 = 0xd0;
    *(uint8_t*)0x7fff001fecd4 = 0xc0;
    *(uint8_t*)0x7fff001fecd3 = 0xff;
    *(uint8_t*)0x7fff001fecd2 = 0xd1;
    *(uint8_t*)0x7fff001fecd1 = 0x38;
    *(uint64_t*)0x7fff001fecd0 = v7157;

    // 0x180781f90: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v7197;

    // 0x180782137: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7685;

    // 0x180782199: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807821ae: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v7819;

    // 0x1807821de: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x68;
    *(uint8_t*)0x7fff001fed16 = 0xde;
    *(uint8_t*)0x7fff001fed15 = 0x84;
    *(uint8_t*)0x7fff001fed14 = 0x79;
    *(uint8_t*)0x7fff001fed13 = 0xf4;
    *(uint8_t*)0x7fff001fed12 = 0xe1;
    *(uint8_t*)0x7fff001fed11 = 0x8a;
    *(uint64_t*)0x7fff001fed10 = v7888;

    // 0x180782311: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v8231;

    // 0x180782354: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t639;
    *(uint8_t*)0x7fff001fed26 = t640;
    *(uint8_t*)0x7fff001fed25 = t641;
    *(uint8_t*)0x7fff001fed24 = t642;
    *(uint8_t*)0x7fff001fed23 = t643;
    *(uint8_t*)0x7fff001fed22 = t644;
    *(uint8_t*)0x7fff001fed21 = t645;
    *(uint64_t*)0x7fff001fed20 = v8329;

    // 0x180782394: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v8271;

    // 0x1807823a2: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8454;

    // 0x1807823c7: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v8501;

    // 0x1807823d5: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v8521;

    // 0x1807823ff: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t646;
    *(uint8_t*)0x7fff001fed5e = t647;
    *(uint8_t*)0x7fff001fed5d = t648;
    *(uint8_t*)0x7fff001fed5c = t649;
    *(uint8_t*)0x7fff001fed5b = t650;
    *(uint8_t*)0x7fff001fed5a = t651;
    *(uint8_t*)0x7fff001fed59 = t652;
    *(uint64_t*)0x7fff001fed58 = v8562;

    // 0x180782416: cmp qword ptr [rbp - 0xf8], 0
    *(bytes<0>*)<sym> = v6942;

    // 0x18078242b: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v8615;

    // 0x180782435: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v8635;

    // 0x18078248d: and r9d, 0x401c259
    *(bytes<0>*)<sym> = t653;

    // 0x180782494: cmp rsi, rdx
    *(bytes<0>*)<sym> = t654;

    // 0x18078249a: adc r15d, 0
    *(bytes<0>*)<sym> = t655;

    // 0x1807824a1: cmp rsi, rcx
    *(bytes<0>*)<sym> = t656;

    // 0x1807824a4: sbb r15d, r9d
    *(bytes<0>*)<sym> = t657;

    // 0x1807824a7: add r15d, 0xa00e12c
    *(bytes<0>*)<sym> = t658;

    // 0x1807824b5: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t659;
    *(uint8_t*)0x7fff001fede6 = t660;
    *(uint8_t*)0x7fff001fede5 = t661;
    *(uint8_t*)0x7fff001fede4 = t662;
    *(uint8_t*)0x7fff001fede3 = t663;
    *(uint8_t*)0x7fff001fede2 = t664;
    *(uint8_t*)0x7fff001fede1 = t665;
    *(uint64_t*)0x7fff001fede0 = v8815;

    // 0x1807825a0: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v8859;

    // 0x1807825bd: cmp ecx, 0x70
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807825d6: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807826b9: mov qword ptr [rax], rdx
    *(uint64_t*)0x7fff001fee40 = v9468;

    // 0x1807826c3: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t666;
    *(uint8_t*)0x7fff001fee4e = t667;
    *(uint8_t*)0x7fff001fee4d = t668;
    *(uint8_t*)0x7fff001fee4c = t669;
    *(uint8_t*)0x7fff001fee4b = t670;
    *(uint8_t*)0x7fff001fee4a = t671;
    *(uint8_t*)0x7fff001fee49 = t672;
    *(uint64_t*)0x7fff001fee48 = v9481;

    // 0x1807826c7: mov qword ptr [rax + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = t673;
    *(uint8_t*)0x7fff001fee7e = t674;
    *(uint8_t*)0x7fff001fee7d = t675;
    *(uint8_t*)0x7fff001fee7c = t676;
    *(uint8_t*)0x7fff001fee7b = t677;
    *(uint8_t*)0x7fff001fee7a = t678;
    *(uint8_t*)0x7fff001fee79 = t679;
    *(uint64_t*)0x7fff001fee78 = v8865;

    // 0x1807826cb: mov qword ptr [rax + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t680;
    *(uint8_t*)0x7fff001feebe = t681;
    *(uint8_t*)0x7fff001feebd = t682;
    *(uint8_t*)0x7fff001feebc = t683;
    *(uint8_t*)0x7fff001feebb = t684;
    *(uint8_t*)0x7fff001feeba = t685;
    *(uint8_t*)0x7fff001feeb9 = t686;
    *(uint64_t*)0x7fff001feeb8 = v9153;

    // 0x1807826cf: mov qword ptr [rax + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t687;
    *(uint8_t*)0x7fff001feec6 = t688;
    *(uint8_t*)0x7fff001feec5 = t689;
    *(uint8_t*)0x7fff001feec4 = t690;
    *(uint8_t*)0x7fff001feec3 = t691;
    *(uint8_t*)0x7fff001feec2 = t692;
    *(uint8_t*)0x7fff001feec1 = t693;
    *(uint64_t*)0x7fff001feec0 = v9442;

    // 0x1807826e7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9542;

    // 0x180782718: mov qword ptr [rdx + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t694;
    *(uint8_t*)0x7fff001feee6 = t695;
    *(uint8_t*)0x7fff001feee5 = t696;
    *(uint8_t*)0x7fff001feee4 = t697;
    *(uint8_t*)0x7fff001feee3 = t698;
    *(uint8_t*)0x7fff001feee2 = t699;
    *(uint8_t*)0x7fff001feee1 = t700;
    *(uint64_t*)0x7fff001feee0 = v9585;

    // 0x1807827f9: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v9787;

    // 0x18078287b: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v9943;

    // 0x1807828e5: mov qword ptr [r13 + 0xb8], rbx
    *(uint8_t*)0x7fff001feeff = t701;
    *(uint8_t*)0x7fff001feefe = t702;
    *(uint8_t*)0x7fff001feefd = t703;
    *(uint8_t*)0x7fff001feefc = t704;
    *(uint8_t*)0x7fff001feefb = t705;
    *(uint8_t*)0x7fff001feefa = t706;
    *(uint8_t*)0x7fff001feef9 = t707;
    *(uint64_t*)0x7fff001feef8 = v10039;

    // 0x180782907: mov qword ptr [r13 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t708;
    *(uint8_t*)0x7fff001fef0e = t709;
    *(uint8_t*)0x7fff001fef0d = t710;
    *(uint8_t*)0x7fff001fef0c = t711;
    *(uint8_t*)0x7fff001fef0b = t712;
    *(uint8_t*)0x7fff001fef0a = t713;
    *(uint8_t*)0x7fff001fef09 = t714;
    *(uint64_t*)0x7fff001fef08 = v10078;

    // 0x18078291f: mov qword ptr [r13 + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t715;
    *(uint8_t*)0x7fff001fef36 = t716;
    *(uint8_t*)0x7fff001fef35 = t717;
    *(uint8_t*)0x7fff001fef34 = t718;
    *(uint8_t*)0x7fff001fef33 = t719;
    *(uint8_t*)0x7fff001fef32 = t720;
    *(uint8_t*)0x7fff001fef31 = t721;
    *(uint64_t*)0x7fff001fef30 = v10111;

    // 0x180782956: mov qword ptr [r13 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v10182;

    // 0x1807829c7: mov qword ptr [r13 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t722;
    *(uint8_t*)0x7fff001fef66 = t723;
    *(uint8_t*)0x7fff001fef65 = t724;
    *(uint8_t*)0x7fff001fef64 = t725;
    *(uint8_t*)0x7fff001fef63 = t726;
    *(uint8_t*)0x7fff001fef62 = t727;
    *(uint8_t*)0x7fff001fef61 = t728;
    *(uint64_t*)0x7fff001fef60 = v10296;

    // 0x180782a19: mov qword ptr [r13 + 0x138], r10
    *(uint8_t*)0x7fff001fef7f = t729;
    *(uint8_t*)0x7fff001fef7e = t730;
    *(uint8_t*)0x7fff001fef7d = t731;
    *(uint8_t*)0x7fff001fef7c = t732;
    *(uint8_t*)0x7fff001fef7b = t733;
    *(uint8_t*)0x7fff001fef7a = t734;
    *(uint8_t*)0x7fff001fef79 = t735;
    *(uint64_t*)0x7fff001fef78 = v10375;

    // 0x180782a60: mov qword ptr [r13 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v10472;

    // 0x180782abc: mov qword ptr [r13 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t736;
    *(uint8_t*)0x7fff001fefbe = t737;
    *(uint8_t*)0x7fff001fefbd = t738;
    *(uint8_t*)0x7fff001fefbc = t739;
    *(uint8_t*)0x7fff001fefbb = t740;
    *(uint8_t*)0x7fff001fefba = t741;
    *(uint8_t*)0x7fff001fefb9 = t742;
    *(uint64_t*)0x7fff001fefb8 = v10559;

    // 0x180782b6d: mov qword ptr [r13 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v10730;

    // 0x180782b8f: mov qword ptr [r13 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10757;

    // 0x180782bb7: mov qword ptr [r13 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v10800;

    // 0x180782bd2: mov qword ptr [r13 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t743;
    *(uint8_t*)0x7fff001feff6 = t744;
    *(uint8_t*)0x7fff001feff5 = t745;
    *(uint8_t*)0x7fff001feff4 = t746;
    *(uint8_t*)0x7fff001feff3 = t747;
    *(uint8_t*)0x7fff001feff2 = t748;
    *(uint8_t*)0x7fff001feff1 = t749;
    *(uint64_t*)0x7fff001feff0 = v10829;

    // 0x1806f7935: push rbp
    *(uint8_t*)0x7fff001fee37 = t750;
    *(uint8_t*)0x7fff001fee36 = t751;
    *(uint8_t*)0x7fff001fee35 = t752;
    *(uint8_t*)0x7fff001fee34 = t753;
    *(uint8_t*)0x7fff001fee33 = t754;
    *(uint8_t*)0x7fff001fee32 = t755;
    *(uint8_t*)0x7fff001fee31 = t756;
    *(uint64_t*)0x7fff001fee30 = v11068;

    // 0x1806f7944: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xe0;
    *(uint8_t*)0x7fff001fed9e = 0xc8;
    *(uint8_t*)0x7fff001fed9d = 0xb6;
    *(uint8_t*)0x7fff001fed9c = 0x6c;
    *(uint8_t*)0x7fff001fed9b = 0x78;
    *(uint8_t*)0x7fff001fed9a = 0xcd;
    *(uint8_t*)0x7fff001fed99 = 0xde;
    *(uint64_t*)0x7fff001fed98 = v11095;

    // 0x1806f7950: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t757;
    *(uint8_t*)0x7fff001fee2e = t758;
    *(uint8_t*)0x7fff001fee2d = t759;
    *(uint8_t*)0x7fff001fee2c = t760;
    *(uint8_t*)0x7fff001fee2b = t761;
    *(uint8_t*)0x7fff001fee2a = t762;
    *(uint8_t*)0x7fff001fee29 = t763;
    *(uint64_t*)0x7fff001fee28 = v11108;

    // 0x1806f7959: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t764;
    *(uint8_t*)0x7fff001fedf6 = t765;
    *(uint8_t*)0x7fff001fedf5 = t766;
    *(uint8_t*)0x7fff001fedf4 = t767;
    *(uint8_t*)0x7fff001fedf3 = t768;
    *(uint8_t*)0x7fff001fedf2 = t769;
    *(uint8_t*)0x7fff001fedf1 = t770;
    *(uint64_t*)0x7fff001fedf0 = v11121;

    // 0x1806f7962: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x7f;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xb6;
    *(uint64_t*)0x7fff001feda0 = v11134;

    // 0x1806f7995: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xde6652c613bb72c;

    // 0x1806f79c3: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t771;
    *(uint8_t*)0x7fff001fedfe = t772;
    *(uint8_t*)0x7fff001fedfd = t773;
    *(uint8_t*)0x7fff001fedfc = t774;
    *(uint8_t*)0x7fff001fedfb = t775;
    *(uint8_t*)0x7fff001fedfa = t776;
    *(uint8_t*)0x7fff001fedf9 = t777;
    *(uint64_t*)0x7fff001fedf8 = v11215;

    // 0x1806f79ce: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v11181;

    // 0x1806f79d8: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v11149;

    // 0x1806f79e3: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t778;
    *(uint8_t*)0x7fff001fed4e = t779;
    *(uint8_t*)0x7fff001fed4d = t780;
    *(uint8_t*)0x7fff001fed4c = t781;
    *(uint8_t*)0x7fff001fed4b = t782;
    *(uint8_t*)0x7fff001fed4a = t783;
    *(uint8_t*)0x7fff001fed49 = t784;
    *(uint64_t*)0x7fff001fed48 = v11272;

    // 0x1806f79f1: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t785;
    *(uint8_t*)0x7fff001fed3e = t786;
    *(uint8_t*)0x7fff001fed3d = t787;
    *(uint8_t*)0x7fff001fed3c = t788;
    *(uint8_t*)0x7fff001fed3b = t789;
    *(uint8_t*)0x7fff001fed3a = t790;
    *(uint8_t*)0x7fff001fed39 = t791;
    *(uint64_t*)0x7fff001fed38 = v11285;

    // 0x1806f7a06: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t792;
    *(uint8_t*)0x7fff001fed46 = t793;
    *(uint8_t*)0x7fff001fed45 = t794;
    *(uint8_t*)0x7fff001fed44 = t795;
    *(uint8_t*)0x7fff001fed43 = t796;
    *(uint8_t*)0x7fff001fed42 = t797;
    *(uint8_t*)0x7fff001fed41 = t798;
    *(uint64_t*)0x7fff001fed40 = v11300;

    // 0x1806f7a14: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t799;
    *(uint8_t*)0x7fff001fed5e = t800;
    *(uint8_t*)0x7fff001fed5d = t801;
    *(uint8_t*)0x7fff001fed5c = t802;
    *(uint8_t*)0x7fff001fed5b = t803;
    *(uint8_t*)0x7fff001fed5a = t804;
    *(uint8_t*)0x7fff001fed59 = t805;
    *(uint64_t*)0x7fff001fed58 = v11313;

    // 0x1806f7a22: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11326;

    // 0x1806f7a2d: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v11339;

    // 0x1806f7a42: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11354;

    // 0x1806f7a7e: cmp r12, r8
    *(bytes<0>*)<sym> = 0xc147770b05e29b7f;

    // 0x1806f7a91: cmp r12, r14
    *(bytes<0>*)<sym> = 0xc147770b05e29b80;

    // 0x1806f7ae9: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11496;

    // 0x1806f7af6: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x8;

    // 0x1806f7b0d: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806f7b5e: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x8f22e07594a8c894;

    // 0x1806f7b90: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v11717;

    // 0x1806f7bda: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x9d;
    *(uint8_t*)0x7fff001fed66 = 0xee;
    *(uint8_t*)0x7fff001fed65 = 0x7d;
    *(uint8_t*)0x7fff001fed64 = 0x2c;
    *(uint8_t*)0x7fff001fed63 = 0xe0;
    *(uint8_t*)0x7fff001fed62 = 0xad;
    *(uint8_t*)0x7fff001fed61 = 0x52;
    *(uint64_t*)0x7fff001fed60 = v11853;

    // 0x1806f7c20: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x9a;
    *(uint8_t*)0x7fff001fed6e = 0x5f;
    *(uint8_t*)0x7fff001fed6d = 0x34;
    *(uint8_t*)0x7fff001fed6c = 0x6d;
    *(uint8_t*)0x7fff001fed6b = 0x6;
    *(uint8_t*)0x7fff001fed6a = 0x43;
    *(uint8_t*)0x7fff001fed69 = 0xd6;
    *(uint64_t*)0x7fff001fed68 = v11923;

    // 0x1806f7c8c: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x98;
    *(uint8_t*)0x7fff001fed56 = 0x12;
    *(uint8_t*)0x7fff001fed55 = 0xb6;
    *(uint8_t*)0x7fff001fed54 = 0x42;
    *(uint8_t*)0x7fff001fed53 = 0xa;
    *(uint8_t*)0x7fff001fed52 = 0x20;
    *(uint8_t*)0x7fff001fed51 = 0x5;
    *(uint64_t*)0x7fff001fed50 = v12057;

    // 0x1806f7cb5: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v12108;

    // 0x1806f7cc9: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11997;

    // 0x1806f7d02: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v12206;

    // 0x1806f7d4c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x33bf2094106a0b58;

    // 0x1806f7d52: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v12310;

    // 0x1806f7d63: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12327;

    // 0x1806f7e28: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12557;

    // 0x1806f7e74: cmp r11, rcx
    *(bytes<0>*)<sym> = t806;

    // 0x1806f7e9d: movzx ecx, bl
    *(bytes<0>*)<sym> = t807;
    *(bytes<0>*)<sym> = t808;

    // 0x1806f7ea0: and esi, ecx
    *(bytes<0>*)<sym> = t809;

    // 0x1806f7ea5: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t810;
    *(uint8_t*)0x7fff001fedd6 = t811;
    *(uint8_t*)0x7fff001fedd5 = t812;
    *(uint8_t*)0x7fff001fedd4 = t813;
    *(uint8_t*)0x7fff001fedd3 = t814;
    *(uint8_t*)0x7fff001fedd2 = t815;
    *(uint8_t*)0x7fff001fedd1 = t816;
    *(uint64_t*)0x7fff001fedd0 = v12710;

    // 0x1806f7f8e: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12994;

    // 0x1806f7fd8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xce739a459eb3b107;

    // 0x1806f801a: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x74;
    *(uint8_t*)0x7fff001fed7e = 0xe1;
    *(uint8_t*)0x7fff001fed7d = 0x49;
    *(uint8_t*)0x7fff001fed7c = 0x4e;
    *(uint8_t*)0x7fff001fed7b = 0x3a;
    *(uint8_t*)0x7fff001fed7a = 0x3a;
    *(uint8_t*)0x7fff001fed79 = 0x3b;
    *(uint64_t*)0x7fff001fed78 = v13159;

    // 0x1806f8122: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v13101;

    // 0x1806f814f: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v13490;

    // 0x1806f81be: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v13585;

    // 0x1806f81c9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t817;
    *(uint8_t*)0x7fff001fee26 = t818;
    *(uint8_t*)0x7fff001fee25 = t819;
    *(uint8_t*)0x7fff001fee24 = t820;
    *(uint8_t*)0x7fff001fee23 = t821;
    *(uint8_t*)0x7fff001fee22 = t822;
    *(uint8_t*)0x7fff001fee21 = t823;
    *(uint64_t*)0x7fff001fee20 = v13693;

    // 0x1806f81ec: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v13744;

    // 0x1806f8204: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t824;
    *(uint8_t*)0x7fff001fed86 = t825;
    *(uint8_t*)0x7fff001fed85 = t826;
    *(uint8_t*)0x7fff001fed84 = t827;
    *(uint8_t*)0x7fff001fed83 = t828;
    *(uint8_t*)0x7fff001fed82 = t829;
    *(uint8_t*)0x7fff001fed81 = t830;
    *(uint64_t*)0x7fff001fed80 = v13782;

    // 0x1806f8212: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t831;
    *(uint8_t*)0x7fff001fedf6 = t832;
    *(uint8_t*)0x7fff001fedf5 = t833;
    *(uint8_t*)0x7fff001fedf4 = t834;
    *(uint8_t*)0x7fff001fedf3 = t835;
    *(uint8_t*)0x7fff001fedf2 = t836;
    *(uint8_t*)0x7fff001fedf1 = t837;
    *(uint64_t*)0x7fff001fedf0 = v13804;

    // 0x1806f821e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t838;
    *(uint8_t*)0x7fff001fedfe = t839;
    *(uint8_t*)0x7fff001fedfd = t840;
    *(uint8_t*)0x7fff001fedfc = t841;
    *(uint8_t*)0x7fff001fedfb = t842;
    *(uint8_t*)0x7fff001fedfa = t843;
    *(uint8_t*)0x7fff001fedf9 = t844;
    *(uint64_t*)0x7fff001fedf8 = v13825;

    // 0x1806f8229: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t845;
    *(uint8_t*)0x7fff001fed96 = t846;
    *(uint8_t*)0x7fff001fed95 = t847;
    *(uint8_t*)0x7fff001fed94 = t848;
    *(uint8_t*)0x7fff001fed93 = t849;
    *(uint8_t*)0x7fff001fed92 = t850;
    *(uint8_t*)0x7fff001fed91 = t851;
    *(uint64_t*)0x7fff001fed90 = v13848;

    // 0x1806f8237: mov r13d, r9d
    *(bytes<0>*)<sym> = t852;

    // 0x1806f823f: and r13d, edx
    *(bytes<0>*)<sym> = t853;

    // 0x1806f8247: mov ecx, r9d
    *(bytes<0>*)<sym> = t852;

    // 0x1806f824a: and ecx, eax
    *(bytes<0>*)<sym> = t854;

    // 0x1806f824c: add ecx, ecx
    *(bytes<0>*)<sym> = t855;

    // 0x1806f824e: add eax, r9d
    *(bytes<0>*)<sym> = t856;

    // 0x1806f8251: and eax, edx
    *(bytes<0>*)<sym> = t857;

    // 0x1806f8253: neg ecx
    *(bytes<0>*)<sym> = t858;

    // 0x1806f8255: add ecx, r9d
    *(bytes<0>*)<sym> = t859;

    // 0x1806f8258: add ecx, 0x4ff913
    *(bytes<0>*)<sym> = t860;

    // 0x1806f825e: and ecx, edx
    *(bytes<0>*)<sym> = t861;

    // 0x1806f8267: mov r8d, esi
    *(bytes<0>*)<sym> = t862;

    // 0x1806f826a: and r8d, edx
    *(bytes<0>*)<sym> = t863;

    // 0x1806f827a: and ebx, 0xff8d920a
    *(bytes<0>*)<sym> = t864;

    // 0x1806f8282: cmp ecx, eax
    *(bytes<0>*)<sym> = t865;

    // 0x1806f8288: cmp eax, r13d
    *(bytes<0>*)<sym> = t866;

    // 0x1806f828b: adc esi, 0xffc6c905
    *(bytes<0>*)<sym> = t867;

    // 0x1806f8293: sub eax, ebx
    *(bytes<0>*)<sym> = t868;

    // 0x1806f8295: sub eax, edi
    *(bytes<0>*)<sym> = t869;

    // 0x1806f82a0: and edx, r15d
    *(bytes<0>*)<sym> = t870;

    // 0x1806f82a3: and esi, r15d
    *(bytes<0>*)<sym> = t871;

    // 0x1806f82b1: and r9d, 0x446b
    *(bytes<0>*)<sym> = t872;

    // 0x1806f82ba: cmp edx, esi
    *(bytes<0>*)<sym> = t873;

    // 0x1806f82d7: mov qword ptr [rdx + r15], r14
    *(uint8_t*)0x7fff001fed2f = 0x9a;
    *(uint8_t*)0x7fff001fed2e = 0x5f;
    *(uint8_t*)0x7fff001fed2d = 0x34;
    *(uint8_t*)0x7fff001fed2c = 0x6d;
    *(uint8_t*)0x7fff001fed2b = 0x6;
    *(uint8_t*)0x7fff001fed2a = 0x43;
    *(uint8_t*)0x7fff001fed29 = 0xd6;
    *(uint64_t*)0x7fff001fed28 = v14125;

    // 0x1806f82db: or ebx, edi
    *(bytes<0>*)<sym> = t874;

    // 0x1806f82dd: neg ebx
    *(bytes<0>*)<sym> = t875;

    // 0x1806f82e1: test ebx, 0xffffff
    *(bytes<0>*)<sym> = t876;

    // 0x1806f82ea: and edx, edi
    *(bytes<0>*)<sym> = t877;

    // 0x1806f82ec: or edx, eax
    *(bytes<0>*)<sym> = t878;

    // 0x1806f82ee: add edx, r9d
    *(bytes<0>*)<sym> = t879;

    // 0x1806f82f1: cmp esi, r8d
    *(bytes<0>*)<sym> = t880;

    // 0x1806f82fc: mov qword ptr [r8], rsi
    *(uint8_t*)0x7fff001fee47 = t881;
    *(uint8_t*)0x7fff001fee46 = t882;
    *(uint8_t*)0x7fff001fee45 = t883;
    *(uint8_t*)0x7fff001fee44 = t884;
    *(uint8_t*)0x7fff001fee43 = t885;
    *(uint8_t*)0x7fff001fee42 = t886;
    *(uint8_t*)0x7fff001fee41 = t887;
    *(uint64_t*)0x7fff001fee40 = v14206;

    // 0x1806f8303: mov qword ptr [r8 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t888;
    *(uint8_t*)0x7fff001fee7e = t889;
    *(uint8_t*)0x7fff001fee7d = t890;
    *(uint8_t*)0x7fff001fee7c = t891;
    *(uint8_t*)0x7fff001fee7b = t892;
    *(uint8_t*)0x7fff001fee7a = t893;
    *(uint8_t*)0x7fff001fee79 = t894;
    *(uint64_t*)0x7fff001fee78 = v14219;

    // 0x1806f830c: sub r13d, edx
    *(bytes<0>*)<sym> = t895;

    // 0x1806f831c: add r13d, 0x2235
    *(bytes<0>*)<sym> = t896;

    // 0x1806f8338: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v14294;

    // 0x1806f8365: mov qword ptr [r8 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t897;
    *(uint8_t*)0x7fff001feebe = t898;
    *(uint8_t*)0x7fff001feebd = t899;
    *(uint8_t*)0x7fff001feebc = t900;
    *(uint8_t*)0x7fff001feebb = t901;
    *(uint8_t*)0x7fff001feeba = t902;
    *(uint8_t*)0x7fff001feeb9 = t903;
    *(uint64_t*)0x7fff001feeb8 = v14360;

    // 0x1806f8374: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v14381;

    // 0x1806f845d: mov qword ptr [r9 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t904;
    *(uint8_t*)0x7fff001feec6 = t905;
    *(uint8_t*)0x7fff001feec5 = t906;
    *(uint8_t*)0x7fff001feec4 = t907;
    *(uint8_t*)0x7fff001feec3 = t908;
    *(uint8_t*)0x7fff001feec2 = t909;
    *(uint8_t*)0x7fff001feec1 = t910;
    *(uint64_t*)0x7fff001feec0 = v14631;

    // 0x1806f8479: mov qword ptr [r9 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t911;
    *(uint8_t*)0x7fff001feee6 = t912;
    *(uint8_t*)0x7fff001feee5 = t913;
    *(uint8_t*)0x7fff001feee4 = t914;
    *(uint8_t*)0x7fff001feee3 = t915;
    *(uint8_t*)0x7fff001feee2 = t916;
    *(uint8_t*)0x7fff001feee1 = t917;
    *(uint64_t*)0x7fff001feee0 = v14666;

    // 0x1806f8498: mov qword ptr [r9 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t918;
    *(uint8_t*)0x7fff001fef66 = t919;
    *(uint8_t*)0x7fff001fef65 = t920;
    *(uint8_t*)0x7fff001fef64 = t921;
    *(uint8_t*)0x7fff001fef63 = t922;
    *(uint8_t*)0x7fff001fef62 = t923;
    *(uint8_t*)0x7fff001fef61 = t924;
    *(uint64_t*)0x7fff001fef60 = v14723;

    // 0x1806f84fa: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806f8501: cmp rdi, r9
    *(bytes<0>*)<sym> = v14831;

    // 0x1806f8553: mov qword ptr [r13 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v14998;

    // 0x1806f8588: mov qword ptr [r13 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v15047;

    // 0x1806f85e2: mov qword ptr [r13 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v15138;

    // 0x1803d1a40: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x1a;
    *(uint64_t*)0x7fff001fee38 = 0x1803d1a45;

    // 0x1803d1a4d: call 0x18004bf04
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x1a;
    *(uint64_t*)0x7fff001feff8 = 0x1803d1a52;

    // 0x18004bf04: push r15
    *(uint8_t*)0x7fff001feff7 = t925;
    *(uint8_t*)0x7fff001feff6 = t926;
    *(uint8_t*)0x7fff001feff5 = t927;
    *(uint8_t*)0x7fff001feff4 = t928;
    *(uint8_t*)0x7fff001feff3 = t929;
    *(uint8_t*)0x7fff001feff2 = t930;
    *(uint8_t*)0x7fff001feff1 = t931;
    *(uint64_t*)0x7fff001feff0 = v15419;

    // 0x18004bf06: push r14
    *(uint8_t*)0x7fff001fefef = t932;
    *(uint8_t*)0x7fff001fefee = t933;
    *(uint8_t*)0x7fff001fefed = t934;
    *(uint8_t*)0x7fff001fefec = t935;
    *(uint8_t*)0x7fff001fefeb = t936;
    *(uint8_t*)0x7fff001fefea = t937;
    *(uint8_t*)0x7fff001fefe9 = t938;
    *(uint64_t*)0x7fff001fefe8 = v15423;

    // 0x18004bf08: push r13
    *(uint8_t*)0x7fff001fefe7 = t939;
    *(uint8_t*)0x7fff001fefe6 = t940;
    *(uint8_t*)0x7fff001fefe5 = t941;
    *(uint8_t*)0x7fff001fefe4 = t942;
    *(uint8_t*)0x7fff001fefe3 = t943;
    *(uint8_t*)0x7fff001fefe2 = t944;
    *(uint8_t*)0x7fff001fefe1 = t945;
    *(uint64_t*)0x7fff001fefe0 = v15443;

    // 0x18004bf0a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v15433;

    // 0x18004bf0c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t946;
    *(uint8_t*)0x7fff001fefd6 = t947;
    *(uint8_t*)0x7fff001fefd5 = t948;
    *(uint8_t*)0x7fff001fefd4 = t949;
    *(uint8_t*)0x7fff001fefd3 = t950;
    *(uint8_t*)0x7fff001fefd2 = t951;
    *(uint8_t*)0x7fff001fefd1 = t952;
    *(uint64_t*)0x7fff001fefd0 = v15439;

    // 0x18004bf0d: push rdi
    *(uint8_t*)0x7fff001fefcf = t953;
    *(uint8_t*)0x7fff001fefce = t954;
    *(uint8_t*)0x7fff001fefcd = t955;
    *(uint8_t*)0x7fff001fefcc = t956;
    *(uint8_t*)0x7fff001fefcb = t957;
    *(uint8_t*)0x7fff001fefca = t958;
    *(uint8_t*)0x7fff001fefc9 = t959;
    *(uint64_t*)0x7fff001fefc8 = v15397;

    // 0x18004bf0e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t960;
    *(uint8_t*)0x7fff001fefc6 = t961;
    *(uint8_t*)0x7fff001fefc5 = t962;
    *(uint8_t*)0x7fff001fefc4 = t963;
    *(uint8_t*)0x7fff001fefc3 = t964;
    *(uint8_t*)0x7fff001fefc2 = t965;
    *(uint8_t*)0x7fff001fefc1 = t966;
    *(uint64_t*)0x7fff001fefc0 = v15453;

    // 0x18004bf0f: push rbx
    *(uint8_t*)0x7fff001fefbf = t967;
    *(uint8_t*)0x7fff001fefbe = t968;
    *(uint8_t*)0x7fff001fefbd = t969;
    *(uint8_t*)0x7fff001fefbc = t970;
    *(uint8_t*)0x7fff001fefbb = t971;
    *(uint8_t*)0x7fff001fefba = t972;
    *(uint8_t*)0x7fff001fefb9 = t973;
    *(uint64_t*)0x7fff001fefb8 = v15431;

    // 0x18004bf1e: mov qword ptr [rsp + 0x28], rcx
    *(uint8_t*)0x7fff001fefaf = t974;
    *(uint8_t*)0x7fff001fefae = t975;
    *(uint8_t*)0x7fff001fefad = t976;
    *(uint8_t*)0x7fff001fefac = t977;
    *(uint8_t*)0x7fff001fefab = t978;
    *(uint8_t*)0x7fff001fefaa = t979;
    *(uint8_t*)0x7fff001fefa9 = t980;
    *(uint64_t*)0x7fff001fefa8 = v15411;

    // 0x18004bf3e: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x18004bfa3: mov qword ptr [rsp + 0x30], r9
    *(uint8_t*)0x7fff001fefb7 = t981;
    *(uint8_t*)0x7fff001fefb6 = t982;
    *(uint8_t*)0x7fff001fefb5 = t983;
    *(uint8_t*)0x7fff001fefb4 = t984;
    *(uint8_t*)0x7fff001fefb3 = t985;
    *(uint8_t*)0x7fff001fefb2 = t986;
    *(uint8_t*)0x7fff001fefb1 = t987;
    *(uint64_t*)0x7fff001fefb0 = v15718;

    // 0x18004c01e: call r12
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x80;
    *(uint8_t*)0x7fff001fef7a = 0x4;
    *(uint8_t*)0x7fff001fef79 = 0xc0;
    *(uint64_t*)0x7fff001fef78 = 0x18004c021;

    // 0x246ad67ca4f245b0: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t988;
    *(uint8_t*)0x610cf6aae75c0a2 = t988;

    // 0x246ad67ca4f245b2: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t989;
    *(uint8_t*)0x610cf6aae75c0a2 = t989;

    // 0x246ad67ca4f245b4: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t990;
    *(uint8_t*)0x610cf6aae75c0a2 = t990;

    // 0x246ad67ca4f245b6: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t991;
    *(uint8_t*)0x610cf6aae75c0a2 = t991;

    // 0x246ad67ca4f245b8: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t992;
    *(uint8_t*)0x610cf6aae75c0a2 = t992;

    // 0x246ad67ca4f245ba: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t993;
    *(uint8_t*)0x610cf6aae75c0a2 = t993;

    // 0x246ad67ca4f245bc: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t994;
    *(uint8_t*)0x610cf6aae75c0a2 = t994;

    // 0x246ad67ca4f245be: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t995;
    *(uint8_t*)0x610cf6aae75c0a2 = t995;

    // 0x246ad67ca4f245c0: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t996;
    *(uint8_t*)0x610cf6aae75c0a2 = t996;

    // 0x246ad67ca4f245c2: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t997;
    *(uint8_t*)0x610cf6aae75c0a2 = t997;

    // 0x246ad67ca4f245c4: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t998;
    *(uint8_t*)0x610cf6aae75c0a2 = t998;

    // 0x246ad67ca4f245c6: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t999;
    *(uint8_t*)0x610cf6aae75c0a2 = t999;

    // 0x246ad67ca4f245c8: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t1000;
    *(uint8_t*)0x610cf6aae75c0a2 = t1000;

    // 0x246ad67ca4f245ca: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t1001;
    *(uint8_t*)0x610cf6aae75c0a2 = t1001;

    // 0x246ad67ca4f245cc: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t1002;
    *(uint8_t*)0x610cf6aae75c0a2 = t1002;

    // 0x246ad67ca4f245ce: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t1003;
    *(uint8_t*)0x610cf6aae75c0a2 = t1003;

    // 0x246ad67ca4f245d0: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t1004;
    *(uint8_t*)0x610cf6aae75c0a2 = t1004;

    // 0x246ad67ca4f245d2: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t1005;
    *(uint8_t*)0x610cf6aae75c0a2 = t1005;

    // 0x246ad67ca4f245d4: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t1006;
    *(uint8_t*)0x610cf6aae75c0a2 = t1006;

    // 0x246ad67ca4f245d6: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t1007;
    *(uint8_t*)0x610cf6aae75c0a2 = t1007;

    // 0x246ad67ca4f245d8: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t1008;
    *(uint8_t*)0x610cf6aae75c0a2 = t1008;

    // 0x246ad67ca4f245da: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t1009;
    *(uint8_t*)0x610cf6aae75c0a2 = t1009;

    // 0x246ad67ca4f245dc: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t1010;
    *(uint8_t*)0x610cf6aae75c0a2 = t1010;

    // 0x246ad67ca4f245de: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t1011;
    *(uint8_t*)0x610cf6aae75c0a2 = t1011;

    // 0x246ad67ca4f245e0: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t1012;
    *(uint8_t*)0x610cf6aae75c0a2 = t1012;

    // 0x246ad67ca4f245e2: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t1013;
    *(uint8_t*)0x610cf6aae75c0a2 = t1013;

    // 0x246ad67ca4f245e4: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t1014;
    *(uint8_t*)0x610cf6aae75c0a2 = t1014;

    // 0x246ad67ca4f245e6: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t1015;
    *(uint8_t*)0x610cf6aae75c0a2 = t1015;

    // 0x246ad67ca4f245e8: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t1016;
    *(uint8_t*)0x610cf6aae75c0a2 = t1016;

    // 0x246ad67ca4f245ea: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t1017;
    *(uint8_t*)0x610cf6aae75c0a2 = t1017;

    // 0x246ad67ca4f245ec: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t1018;
    *(uint8_t*)0x610cf6aae75c0a2 = t1018;

    // 0x246ad67ca4f245ee: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t1019;
    *(uint8_t*)0x610cf6aae75c0a2 = t1019;

    // 0x246ad67ca4f245f0: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t1020;
    *(uint8_t*)0x610cf6aae75c0a2 = t1020;

    // 0x246ad67ca4f245f2: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t1021;
    *(uint8_t*)0x610cf6aae75c0a2 = t1021;

    // 0x246ad67ca4f245f4: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t1022;
    *(uint8_t*)0x610cf6aae75c0a2 = t1022;

    // 0x246ad67ca4f245f6: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t1023;
    *(uint8_t*)0x610cf6aae75c0a2 = t1023;

    // 0x246ad67ca4f245f8: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t1024;
    *(uint8_t*)0x610cf6aae75c0a2 = t1024;

    // 0x246ad67ca4f245fa: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t1025;
    *(uint8_t*)0x610cf6aae75c0a2 = t1025;

    // 0x246ad67ca4f245fc: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t1026;
    *(uint8_t*)0x610cf6aae75c0a2 = t1026;

    // 0x246ad67ca4f245fe: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t1027;
    *(uint8_t*)0x610cf6aae75c0a2 = t1027;

    // 0x246ad67ca4f24600: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t1028;
    *(uint8_t*)0x610cf6aae75c0a2 = t1028;
```
