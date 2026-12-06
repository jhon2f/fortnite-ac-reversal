# Devirtualized pseudocode — chain driver_140416afc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140416afc` |
| seed | `0xd29c88db66cc6107` |
| insns_emulated | `3595` |
| expected_insns | `3534` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14045e8b8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3181 |
| raw mem_writes | 3567 |
| stmts after lifting | 6748 |
| constant-only writes before fold | 4305 |
| constant-only writes after fold  | 4305 |
| byte-stores coalesced | 360 |
| stmts killed by DCE | 3046 |
| CSE duplicate RHS avoided | 25 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff140
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v2807 - v2792)
    t2 = (v2946 + v2794)
    t3 = (v2983 - v2964)
    t4 = (v3050 + v2985)
    t5 = (v3206 + v3176)
    t6 = (v3667 - v3669)
    t7 = (v3679 + v3671)
    t8 = (v3681 + v3713)
    t9 = (v4251 * v2794)
   t10 = zext<?>(v4293)
   t11 = zext<?>(v4296)
   t12 = zext<?>(v4304)
   t13 = zext<?>(v4307)
   t14 = (v4324 >> 0x1c)
   t15 = zext<?>(v4344)
   t16 = zext<?>(v4347)
   t17 = zext<?>(v4382)
   t18 = (v4383 << 0x1c)
   t19 = (v4308 | v4393)
   t20 = (v4287 >> 0x38)
   t21 = zext<?>(v4429)
   t22 = concat(extract<63:8>(v4430), 0x0)
   t23 = concat(0x0, extract<7:0>(v4421))
   t24 = zext<?>(v4479)
   t25 = (v4480 << 0x38)
   t26 = (v4491 & v4489)
   t27 = (v4493 | v4482)
   t28 = (v4509 ^ v4507)
   t29 = (v4513 * v4507)
   t30 = (v4524 >> 0x3c)
   t31 = (v4533 >> 0x20)
   t32 = (v4535 >> (zext<64>(extract<7:0>(v4526)) & 0x3f))
   t33 = (v4542 ^ v4520)
   t34 = (v4549 * v4507)
   t35 = (v4562 ^ v4560)
   t36 = (v4566 * v4560)
   t37 = (v4577 >> 0x3c)
   t38 = (v4586 >> 0x20)
   t39 = (v4588 >> (zext<64>(extract<7:0>(v4579)) & 0x3f))
   t40 = (v4595 ^ v4573)
   t41 = (v4602 * v4560)
   t42 = (v4556 ^ v4609)
   t43 = concat(0x0, ((v4644 == 1) ? 0x1 : 0x0))
   t44 = concat(0x0, ((v4644 == 0) ? 0x1 : 0x0))
   t45 = (v4685 ^ v4670)
   t46 = (v4687 * v4670)
   t47 = (v4698 >> 0x3c)
   t48 = (v4707 >> 0x20)
   t49 = (v4709 >> (zext<64>(extract<7:0>(v4700)) & 0x3f))
   t50 = (v4716 ^ v4694)
   t51 = (v4723 * v4670)
   t52 = (v4657 | v3691)
   t53 = (v4730 ^ v4620)
   t54 = concat(0x0, ((v4781 == 1) ? 0x1 : 0x0))
   t55 = concat(0x0, ((v4781 == 0) ? 0x1 : 0x0))
   t56 = (v4813 ^ v4811)
   t57 = (v4815 * v4811)
   t58 = (v4826 >> 0x3c)
   t59 = (v4835 >> 0x20)
   t60 = (v4837 >> (zext<64>(extract<7:0>(v4828)) & 0x3f))
   t61 = (v4844 ^ v4822)
   t62 = (v4851 * v4811)
   t63 = (v4858 ^ v4620)
   t64 = concat(0x0, ((v4884 == 1) ? 0x1 : 0x0))
   t65 = concat(0x0, ((v4884 == 0) ? 0x1 : 0x0))
   t66 = (v4897 | v4798)
   t67 = (v4910 | v4734)
   t68 = (v4232 * v4917)
   t69 = (v4953 + v4961)
   t70 = (v6621 * v6629)
   t71 = (v6631 + v6609)
   t72 = (v6783 * v6629)
   t73 = (v6801 + v6791)
   t74 = (v6840 * v6799)
   t75 = (v6862 + v6842)
   t76 = (v6950 * v3052)
   t77 = (v6956 + v6952)
   t78 = (v6966 - v6049)
   t79 = (v6968 - v6919)
   t80 = (v6976 - v6946)
   t81 = (v6958 + v6984)
   t82 = zext<?>(v7728)
   t83 = zext<?>(v7733)
   t84 = (v7763 ^ v7761)
   t85 = (v7765 * v7761)
   t86 = (v7776 >> 0x3c)
   t87 = (v7785 >> 0x20)
   t88 = (v7787 >> (zext<64>(extract<7:0>(v7778)) & 0x3f))
   t89 = (v7794 ^ v7772)
   t90 = (v7801 * v7761)
   t91 = (v7808 ^ v4620)
   t92 = (v7812 - v7856)
   t93 = (v7939 + v7891)
   t94 = (v8020 ^ v8016)
   t95 = (v8022 * v8016)
   t96 = (v8033 >> 0x3c)
   t97 = (v8042 >> 0x20)
   t98 = (v8044 >> (zext<64>(extract<7:0>(v8035)) & 0x3f))
   t99 = (v8051 ^ v8029)
  t100 = (v8068 * v8016)
  t101 = (v8081 ^ v8079)
  t102 = (v8083 * v8079)
  t103 = (v8094 >> 0x3c)
  t104 = (v8103 >> 0x20)
  t105 = (v8105 >> (zext<64>(extract<7:0>(v8096)) & 0x3f))
  t106 = (v8112 ^ v8090)
  t107 = (v8119 * v8079)
  t108 = (v8075 ^ v8126)
  t109 = concat(0x0, ((v8176 == 1) ? 0x1 : 0x0))
  t110 = (v8189 ^ v8187)
  t111 = (v8191 * v8187)
  t112 = (v8202 >> 0x3c)
  t113 = (v8211 >> 0x20)
  t114 = (v8213 >> (zext<64>(extract<7:0>(v8204)) & 0x3f))
  t115 = (v8220 ^ v8198)
  t116 = (v8248 * v8187)
  t117 = zext<?>(v8259)
  t118 = (v8255 ^ v8126)
  t119 = concat(0x0, ((v8291 == 1) ? 0x1 : 0x0))
  t120 = (v8304 ^ v8302)
  t121 = (v8306 * v8302)
  t122 = (v8317 >> 0x3c)
  t123 = (v8326 >> 0x20)
  t124 = (v8328 >> (zext<64>(extract<7:0>(v8319)) & 0x3f))
  t125 = (v8335 ^ v8313)
  t126 = (v8342 * v8302)
  t127 = (v8349 ^ v8126)
  t128 = concat(0x0, ((v8368 == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v8381)
  t130 = zext<?>(v8384)
  t131 = (v8018 ^ v8401)
  t132 = (v8403 * v8401)
  t133 = (v8414 >> 0x3c)
  t134 = (v8423 >> 0x20)
  t135 = (v8425 >> (zext<64>(extract<7:0>(v8416)) & 0x3f))
  t136 = (v8432 ^ v8410)
  t137 = (v8439 * v8401)
  t138 = (v8446 ^ v8126)
  t139 = (v8450 - v7707)
  t140 = (v8497 + v8489)
  t141 = (v8572 * v8574)
  t142 = (v8574 - v8580)
  t143 = (v8582 + v8590)
  t144 = (v8576 + v8634)
  t145 = (v8636 - v8621)
  t146 = (v8609 - v8621)
  t147 = (v8658 - v8652)
  t148 = (v8674 + v8666)
  t149 = (v8688 - v8621)
  t150 = (v8696 - v8652)
  t151 = (v8592 - v8621)
  t152 = (v8712 - v8652)
  t153 = (v8621 + v5675)
  t154 = (v8728 + v8652)
  t155 = (v9049 & v9045)
  t156 = (v9051 + v9051)
  t157 = (v9047 + v9045)
  t158 = (v9066 - v9058)
  t159 = (v9068 & v9078)
  t160 = (v9070 & v9078)
  t161 = (v9094 >> 0x27)
  t162 = (v9047 >> 0x26)
  t163 = zext<?>(v9110)
  t164 = concat(0x0, (((~(v9129) & ~(v9133)) == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v9137)
  t166 = zext<?>(v9153)
  t167 = zext<?>(v9162)
  t168 = zext<?>(v9171)
  t169 = (v9172 << 0x27)
  t170 = (v9180 | v9087)
  t171 = (v9194 - v9187)
  t172 = (v9204 + v9187)
  t173 = (v9409 + v5675)
  t174 = zext<?>(v10048)
  t175 = zext<?>(v10056)
  t176 = zext<?>(v10088)
  t177 = concat(extract<63:8>(v10089), 0x0)
  t178 = zext<?>(v10098)
  t179 = concat(extract<63:8>(v10099), 0x0)
  t180 = (v10263 - v10256)
  t181 = (v10273 + v10265)
  t182 = concat(0x0, (((v4884 == 0) ? 0x1 : 0x0) | v4667))
  t183 = concat(extract<63:8>(v10414), 0x1)
  t184 = concat(0x0, (((v4781 == 0) ? 0x1 : 0x0) | 0x1))
  t185 = concat(0x0, ((((v4781 == 0) ? 0x1 : 0x0) | 0x1) | (((v4884 == 0) ? 0x1 : 0x0) | v4667)))
  t186 = concat(0x0, (((((v4781 == 0) ? 0x1 : 0x0) | 0x1) | (((v4884 == 0) ? 0x1 : 0x0) | v4667)) & 0x1))
  t187 = zext<?>(v10493)
  t188 = (v10503 * v10496)
  t189 = (v10509 * v10496)
  t190 = (v10515 + v10511)
  t191 = ((v10525 + v10505) + zext<?>(v10519))
  t192 = (v10749 - v10741)
  t193 = (v10759 + v10751)
  t194 = (v11306 ^ v11304)
  t195 = (v11310 * v11304)
  t196 = (v11321 >> 0x3c)
  t197 = (v11330 >> 0x20)
  t198 = (v11332 >> (zext<64>(extract<7:0>(v11323)) & 0x3f))
  t199 = (v11339 ^ v11317)
  t200 = (v11356 * v11304)
  t201 = (v11369 ^ v11367)
  t202 = (v11371 * v11367)
  t203 = (v11382 >> 0x3c)
  t204 = (v11391 >> 0x20)
  t205 = (v11393 >> (zext<64>(extract<7:0>(v11384)) & 0x3f))
  t206 = (v11400 ^ v11378)
  t207 = (v11407 * v11367)
  t208 = (v11363 ^ v11414)
  t209 = (v11427 ^ v11418)
  t210 = (v11438 ^ v11436)
  t211 = (v11453 * v11436)
  t212 = (v11464 >> 0x3c)
  t213 = (v11473 >> 0x20)
  t214 = (v11475 >> (zext<64>(extract<7:0>(v11466)) & 0x3f))
  t215 = (v11482 ^ v11460)
  t216 = (v11489 * v11436)
  t217 = (v11496 ^ v11425)
  t218 = (v11518 ^ v11500)
  t219 = (v11520 | v11429)
  t220 = concat(0x0, ((v11539 == 1) ? 0x1 : 0x0))
  t221 = (v11440 ^ v11550)
  t222 = (v11552 * v11550)
  t223 = (v11563 >> 0x3c)
  t224 = (v11572 >> 0x20)
  t225 = (v11574 >> (zext<64>(extract<7:0>(v11565)) & 0x3f))
  t226 = (v11581 ^ v11559)
  t227 = (v11588 * v11550)
  t228 = (v11595 ^ v11425)
  t229 = concat(0x0, ((v11614 == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v11627)
  t231 = zext<?>(v11630)
  t232 = (v11638 * v11348)
  t233 = (v11674 + v11640)
  t234 = (v12687 ^ v12683)
  t235 = (v12689 * v12683)
  t236 = (v12700 >> 0x3c)
  t237 = (v12709 >> 0x20)
  t238 = (v12711 >> (zext<64>(extract<7:0>(v12702)) & 0x3f))
  t239 = (v12727 ^ v12725)
  t240 = (v12729 * v12725)
  t241 = (v12740 >> 0x3c)
  t242 = (v12749 >> 0x20)
  t243 = (v12751 >> (zext<64>(extract<7:0>(v12742)) & 0x3f))
  t244 = (v12718 ^ v12696)
  t245 = (v12765 * v12683)
  t246 = (v12758 ^ v12736)
  t247 = (v12776 * v12725)
  t248 = (v12783 ^ v12772)
  t249 = (v12840 ^ v12833)
  t250 = concat(extract<63:8>(v12736), ((v12847 == 1) ? 0x1 : 0x0))
  t251 = (v12868 ^ v12866)
  t252 = (v12870 * v12866)
  t253 = (v12881 >> 0x3c)
  t254 = (v12890 >> 0x20)
  t255 = (v12892 >> (zext<64>(extract<7:0>(v12883)) & 0x3f))
  t256 = (v12899 ^ v12877)
  t257 = (v12906 * v12866)
  t258 = (v12913 ^ v12772)
  t259 = (v12924 ^ v12917)
  t260 = concat(extract<63:8>(v12833), ((v12931 == 1) ? 0x1 : 0x0))
  t261 = (v12952 ^ v12950)
  t262 = (v12965 * v12950)
  t263 = (v12976 >> 0x3c)
  t264 = (v12985 >> 0x20)
  t265 = (v12987 >> (zext<64>(extract<7:0>(v12978)) & 0x3f))
  t266 = (v12994 ^ v12972)
  t267 = (v13001 * v12950)
  t268 = (v13008 ^ v12772)
  t269 = (v13019 ^ v13012)
  t270 = concat(0x298133502140f8, ((v13026 == 1) ? 0x1 : 0x0))
  t271 = (v12685 ^ v13045)
  t272 = (v13047 * v13045)
  t273 = (v13058 >> 0x3c)
  t274 = (v13067 >> 0x20)
  t275 = (v13069 >> (zext<64>(extract<7:0>(v13060)) & 0x3f))
  t276 = (v13076 ^ v13054)
  t277 = (v13083 * v13045)
  t278 = (v13090 ^ v12772)
  t279 = (v13140 + v13130)
  t280 = zext<?>(v13150)
  t281 = concat(extract<63:8>(v13151), (((v12931 == 1) ? 0x1 : 0x0) & ((v12847 == 1) ? 0x1 : 0x0)))
  t282 = concat(extract<63:8>(v13151), ((((v12931 == 1) ? 0x1 : 0x0) & ((v12847 == 1) ? 0x1 : 0x0)) & ((v13026 == 1) ? 0x1 : 0x0)))
  t283 = zext<?>(v13168)
  t284 = (v13197 ^ v13193)
  t285 = (v13199 * v13193)
  t286 = (v13210 >> 0x3c)
  t287 = (v13219 >> 0x20)
  t288 = (v13221 >> (zext<64>(extract<7:0>(v13212)) & 0x3f))
  t289 = (v13228 ^ v13206)
  t290 = (v13253 * v13193)
  t291 = (v13260 ^ v11425)
  t292 = (v13345 + v13337)
  t293 = (v13357 ^ v13355)
  t294 = (v13359 * v13355)
  t295 = (v13370 >> 0x3c)
  t296 = (v13379 >> 0x20)
  t297 = (v13381 >> (zext<64>(extract<7:0>(v13372)) & 0x3f))
  t298 = (v13388 ^ v13366)
  t299 = (v13404 ^ v13402)
  t300 = (v13406 * v13402)
  t301 = (v13417 >> 0x3c)
  t302 = (v13426 >> 0x20)
  t303 = (v13428 >> (zext<64>(extract<7:0>(v13419)) & 0x3f))
  t304 = (v13395 * v13355)
  t305 = (v13435 ^ v13413)
  t306 = (v13446 * v13402)
  t307 = (v13442 ^ v13453)
  t308 = (v13466 ^ v13464)
  t309 = (v13468 * v13464)
  t310 = (v13479 >> 0x3c)
  t311 = (v13488 >> 0x20)
  t312 = (v13490 >> (zext<64>(extract<7:0>(v13481)) & 0x3f))
  t313 = (v13504 ^ v13457)
  t314 = (v13497 ^ v13475)
  t315 = (v13513 * v13464)
  t316 = (v13520 ^ v13453)
  t317 = (v13531 ^ v13524)
  t318 = (v13533 | v13506)
  t319 = (v13549 ^ v13547)
  t320 = (v13551 * v13547)
  t321 = (v13562 >> 0x3c)
  t322 = (v13571 >> 0x20)
  t323 = (v13573 >> (zext<64>(extract<7:0>(v13564)) & 0x3f))
  t324 = (v13580 ^ v13558)
  t325 = (v13587 * v13547)
  t326 = (v13594 ^ v13453)
  t327 = (v13605 ^ v13598)
  t328 = (v13607 | v13540)
  t329 = concat(0x0, ((v13663 == 1) ? 0x1 : 0x0))
  t330 = (v13676 ^ v13674)
  t331 = (v13678 * v13674)
  t332 = (v13689 >> 0x3c)
  t333 = (v13698 >> 0x20)
  t334 = (v13700 >> (zext<64>(extract<7:0>(v13691)) & 0x3f))
  t335 = (v13707 ^ v13685)
  t336 = (v13714 * v13674)
  t337 = (v13721 ^ v13453)
  t338 = (v13777 + v13769)
  t339 = zext<?>(v13819)
  t340 = (v13895 * v13897)
  t341 = (v13907 * v13897)
  t342 = zext<?>(v13933)
  t343 = zext<?>(v13936)
  t344 = zext<?>(v13944)
  t345 = zext<?>(v13955)
  t346 = zext<?>(v13960)
  t347 = zext<?>(v13968)
  t348 = zext<?>(v13977)
  t349 = zext<?>(v13980)
  t350 = zext<?>(v13989)
  t351 = (v13997 >> 0x1a)
  t352 = (v14006 >> 0x19)
  t353 = zext<?>(v14015)
  t354 = concat(0x0, ((v14032 == 1) ? 0x1 : 0x0))
  t355 = concat(0x0, (((~(v14049) & ~(v14053)) == 1) ? 0x1 : 0x0))
  t356 = zext<?>(v14057)
  t357 = zext<?>(v14068)
  t358 = zext<?>(v14073)
  t359 = zext<?>(v14081)
  t360 = zext<?>(v14090)
  t361 = zext<?>(v14099)
  t362 = (v14091 << 0x1a)
  t363 = (v13990 | v14107)
  t364 = (v14121 >> 0x34)
  t365 = (v13931 >> 0x33)
  t366 = zext<?>(v14137)
  t367 = concat(0x0, ((v14154 == 1) ? 0x1 : 0x0))
  t368 = concat(0x0, ((v14174 == 1) ? 0x1 : 0x0))
  t369 = zext<?>(v14178)
  t370 = zext<?>(v14186)
  t371 = zext<?>(v14201)
  t372 = concat(0x0, ((v14208 == 1) ? 0x1 : 0x0))
  t373 = zext<?>(v14212)
  t374 = concat(0x0, (((~(v14229) & ~(v14233)) == 1) ? 0x1 : 0x0))
  t375 = zext<?>(v14237)
  t376 = zext<?>(v14245)
  t377 = zext<?>(v14253)
  t378 = zext<?>(v14262)
  t379 = (v14271 & v14114)
  t380 = zext<?>(v14280)
  t381 = (v14281 << 0x34)
  t382 = (v14273 | v14289)
  t383 = (v14303 * v11801)
  t384 = (v13927 + v14296)
  t385 = (v14701 | v12842)
  t386 = (v14710 - v14712)
  t387 = (v14703 | v12926)
  t388 = concat(0x0, ((v14758 == 0) ? 0x1 : 0x0))
  t389 = concat(0x0, (((v14758 == 0) ? 0x1 : 0x0) | 0x1))
  t390 = concat(0x0, ((((v14758 == 0) ? 0x1 : 0x0) | 0x1) & 0x29))
  t391 = zext<?>(v14873)
  t392 = (v14876 * v14714)
  t393 = (v14883 + v14712)
  t394 = concat(0x0, ((v12931 == 1) ? 0x1 : 0x0))
  t395 = concat(0x0, (((v12931 == 1) ? 0x1 : 0x0) & ((v13026 == 1) ? 0x1 : 0x0)))
  t396 = concat(0x0, ((((v12931 == 1) ? 0x1 : 0x0) & ((v13026 == 1) ? 0x1 : 0x0)) & ((v12847 == 1) ? 0x1 : 0x0)))
  t397 = zext<?>(v15027)
  t398 = zext<?>(v15030)
  t399 = zext<?>(v15242)
  t400 = concat(extract<63:8>(v15243), (((v11614 == 1) ? 0x1 : 0x0) & v11547))
  t401 = zext<?>(v15252)
  t402 = concat(extract<63:8>(v15253), (((v13663 == 1) ? 0x1 : 0x0) | (((v11614 == 1) ? 0x1 : 0x0) & v11547)))
  t403 = zext<?>(v15263)
  t404 = (v15423 - v15421)
  t405 = (v15442 + v15421)
  t406 = (v15613 + v13264)
  t407 = (v15603 + v13725)
  t408 = (v15651 + v15649)
  t409 = zext<?>(v15931)
  t410 = zext<?>(v16082)
  t411 = zext<?>(v16143)
  t412 = zext<?>(v16174)
  t413 = zext<?>(v16205)
  t414 = zext<?>(v16536)
  t415 = zext<?>(v16627)
  t416 = (v19604 * v19606)
  t417 = (v19618 * v19612)
  t418 = (v19620 + v19608)
  t419 = (v19612 * v19602)
  t420 = (v19616 * v19606)
  t421 = (v19986 * v17514)
  t422 = (v19636 + v19979)
  t423 = (v19992 + v19632)
  t424 = (v19988 + v19632)
  t425 = extract<63:56>(v2048)
  t426 = extract<55:48>(v2048)
  t427 = extract<47:40>(v2048)
  t428 = extract<39:32>(v2048)
  t429 = extract<31:24>(v2048)
  t430 = extract<23:16>(v2048)
  t431 = extract<15:8>(v2048)
  t432 = extract<63:56>(v2050)
  t433 = extract<55:48>(v2050)
  t434 = extract<47:40>(v2050)
  t435 = extract<39:32>(v2050)
  t436 = extract<31:24>(v2050)
  t437 = extract<23:16>(v2050)
  t438 = extract<15:8>(v2050)
  t439 = extract<63:56>(v2054)
  t440 = extract<55:48>(v2054)
  t441 = extract<47:40>(v2054)
  t442 = extract<39:32>(v2054)
  t443 = extract<31:24>(v2054)
  t444 = extract<23:16>(v2054)
  t445 = extract<15:8>(v2054)
  t446 = extract<63:56>(v2058)
  t447 = extract<55:48>(v2058)
  t448 = extract<47:40>(v2058)
  t449 = extract<39:32>(v2058)
  t450 = extract<31:24>(v2058)
  t451 = extract<23:16>(v2058)
  t452 = extract<15:8>(v2058)
  t453 = extract<63:56>(v2056)
  t454 = extract<55:48>(v2056)
  t455 = extract<47:40>(v2056)
  t456 = extract<39:32>(v2056)
  t457 = extract<31:24>(v2056)
  t458 = extract<23:16>(v2056)
  t459 = extract<15:8>(v2056)
  t460 = extract<63:56>(v2051)
  t461 = extract<55:48>(v2051)
  t462 = extract<47:40>(v2051)
  t463 = extract<39:32>(v2051)
  t464 = extract<31:24>(v2051)
  t465 = extract<23:16>(v2051)
  t466 = extract<15:8>(v2051)
  t467 = extract<63:56>(v2053)
  t468 = extract<55:48>(v2053)
  t469 = extract<47:40>(v2053)
  t470 = extract<39:32>(v2053)
  t471 = extract<31:24>(v2053)
  t472 = extract<23:16>(v2053)
  t473 = extract<15:8>(v2053)
  t474 = extract<63:56>(v2055)
  t475 = extract<55:48>(v2055)
  t476 = extract<47:40>(v2055)
  t477 = extract<39:32>(v2055)
  t478 = extract<31:24>(v2055)
  t479 = extract<23:16>(v2055)
  t480 = extract<15:8>(v2055)
  t481 = extract<63:56>(v2057)
  t482 = extract<55:48>(v2057)
  t483 = extract<47:40>(v2057)
  t484 = extract<39:32>(v2057)
  t485 = extract<31:24>(v2057)
  t486 = extract<23:16>(v2057)
  t487 = extract<15:8>(v2057)
  t488 = extract<63:56>(v2403)
  t489 = extract<55:48>(v2403)
  t490 = extract<47:40>(v2403)
  t491 = extract<39:32>(v2403)
  t492 = extract<31:24>(v2403)
  t493 = extract<23:16>(v2403)
  t494 = extract<15:8>(v2403)
  t495 = extract<63:56>(v2059)
  t496 = extract<55:48>(v2059)
  t497 = extract<47:40>(v2059)
  t498 = extract<39:32>(v2059)
  t499 = extract<31:24>(v2059)
  t500 = extract<23:16>(v2059)
  t501 = extract<15:8>(v2059)
  t502 = extract<63:56>(v2049)
  t503 = extract<55:48>(v2049)
  t504 = extract<47:40>(v2049)
  t505 = extract<39:32>(v2049)
  t506 = extract<31:24>(v2049)
  t507 = extract<23:16>(v2049)
  t508 = extract<15:8>(v2049)
  t509 = extract<63:56>(v2794)
  t510 = extract<55:48>(v2794)
  t511 = extract<47:40>(v2794)
  t512 = extract<39:32>(v2794)
  t513 = extract<31:24>(v2794)
  t514 = extract<23:16>(v2794)
  t515 = extract<15:8>(v2794)
  t516 = extract<63:56>(v2792)
  t517 = extract<55:48>(v2792)
  t518 = extract<47:40>(v2792)
  t519 = extract<39:32>(v2792)
  t520 = extract<31:24>(v2792)
  t521 = extract<23:16>(v2792)
  t522 = extract<15:8>(v2792)
  t523 = extract<63:56>(v2964)
  t524 = extract<55:48>(v2964)
  t525 = extract<47:40>(v2964)
  t526 = extract<39:32>(v2964)
  t527 = extract<31:24>(v2964)
  t528 = extract<23:16>(v2964)
  t529 = extract<15:8>(v2964)
  t530 = extract<63:56>(v3052)
  t531 = extract<55:48>(v3052)
  t532 = extract<47:40>(v3052)
  t533 = extract<39:32>(v3052)
  t534 = extract<31:24>(v3052)
  t535 = extract<23:16>(v3052)
  t536 = extract<15:8>(v3052)
  t537 = extract<63:56>(v3208)
  t538 = extract<55:48>(v3208)
  t539 = extract<47:40>(v3208)
  t540 = extract<39:32>(v3208)
  t541 = extract<31:24>(v3208)
  t542 = extract<23:16>(v3208)
  t543 = extract<15:8>(v3208)
  t544 = extract<63:56>(v3333)
  t545 = extract<55:48>(v3333)
  t546 = extract<47:40>(v3333)
  t547 = extract<39:32>(v3333)
  t548 = extract<31:24>(v3333)
  t549 = extract<23:16>(v3333)
  t550 = extract<15:8>(v3333)
  t551 = extract<63:56>(v3346)
  t552 = extract<55:48>(v3346)
  t553 = extract<47:40>(v3346)
  t554 = extract<39:32>(v3346)
  t555 = extract<31:24>(v3346)
  t556 = extract<23:16>(v3346)
  t557 = extract<15:8>(v3346)
  t558 = extract<63:56>(v3359)
  t559 = extract<55:48>(v3359)
  t560 = extract<47:40>(v3359)
  t561 = extract<39:32>(v3359)
  t562 = extract<31:24>(v3359)
  t563 = extract<23:16>(v3359)
  t564 = extract<15:8>(v3359)
  t565 = extract<63:56>(v3385)
  t566 = extract<55:48>(v3385)
  t567 = extract<47:40>(v3385)
  t568 = extract<39:32>(v3385)
  t569 = extract<31:24>(v3385)
  t570 = extract<23:16>(v3385)
  t571 = extract<15:8>(v3385)
  t572 = extract<63:56>(v3398)
  t573 = extract<55:48>(v3398)
  t574 = extract<47:40>(v3398)
  t575 = extract<39:32>(v3398)
  t576 = extract<31:24>(v3398)
  t577 = extract<23:16>(v3398)
  t578 = extract<15:8>(v3398)
  t579 = extract<63:56>(v3437)
  t580 = extract<55:48>(v3437)
  t581 = extract<47:40>(v3437)
  t582 = extract<39:32>(v3437)
  t583 = extract<31:24>(v3437)
  t584 = extract<23:16>(v3437)
  t585 = extract<15:8>(v3437)
  t586 = extract<31:0>(v4287)
  t587 = (v4293 & 0xfffffff)
  t588 = (v4304 & 0xfffffff)
  t589 = extract<31:0>(v4326)
  t590 = (v4344 & 0xfffffff)
  t591 = (v4382 & 0xfffffff)
  t592 = extract<7:0>(v4421)
  t593 = zext<?>(v4478)
  t594 = (v4613 - v4622)
  t595 = extract<31:0>(v4646)
  t596 = extract<63:56>(v4564)
  t597 = extract<55:48>(v4564)
  t598 = extract<47:40>(v4564)
  t599 = extract<39:32>(v4564)
  t600 = extract<31:24>(v4564)
  t601 = extract<23:16>(v4564)
  t602 = extract<15:8>(v4564)
  t603 = extract<63:56>(v4620)
  t604 = extract<55:48>(v4620)
  t605 = extract<47:40>(v4620)
  t606 = extract<39:32>(v4620)
  t607 = extract<31:24>(v4620)
  t608 = extract<23:16>(v4620)
  t609 = extract<15:8>(v4620)
  t610 = (v4741 - v4759)
  t611 = (v4862 - v4869)
  t612 = ((v4884 == 1) ? 0x1 : 0x0)
  t613 = extract<31:0>(v4886)
  t614 = extract<63:56>(v4917)
  t615 = extract<55:48>(v4917)
  t616 = extract<47:40>(v4917)
  t617 = extract<39:32>(v4917)
  t618 = extract<31:24>(v4917)
  t619 = extract<23:16>(v4917)
  t620 = extract<15:8>(v4917)
  t621 = (v7728 & extract<31:0>(v4646))
  t622 = extract<63:56>(v7812)
  t623 = extract<55:48>(v7812)
  t624 = extract<47:40>(v7812)
  t625 = extract<39:32>(v7812)
  t626 = extract<31:24>(v7812)
  t627 = extract<23:16>(v7812)
  t628 = extract<15:8>(v7812)
  t629 = (v8154 - v8161)
  t630 = extract<31:0>(v8178)
  t631 = (v8269 - v8276)
  t632 = extract<31:0>(v8293)
  t633 = (v8353 - v8360)
  t634 = ((v8368 == 1) ? 0x1 : 0x0)
  t635 = extract<31:0>(v8372)
  t636 = (v8381 & extract<31:0>(v8372))
  t637 = extract<63:56>(v8822)
  t638 = extract<55:48>(v8822)
  t639 = extract<47:40>(v8822)
  t640 = extract<39:32>(v8822)
  t641 = extract<31:24>(v8822)
  t642 = extract<23:16>(v8822)
  t643 = extract<15:8>(v8822)
  t644 = extract<63:56>(v8912)
  t645 = extract<55:48>(v8912)
  t646 = extract<47:40>(v8912)
  t647 = extract<39:32>(v8912)
  t648 = extract<31:24>(v8912)
  t649 = extract<23:16>(v8912)
  t650 = extract<15:8>(v8912)
  t651 = extract<63:56>(v8931)
  t652 = extract<55:48>(v8931)
  t653 = extract<47:40>(v8931)
  t654 = extract<39:32>(v8931)
  t655 = extract<31:24>(v8931)
  t656 = extract<23:16>(v8931)
  t657 = extract<15:8>(v8931)
  t658 = (extract<31:0>(v9103) & 0x7db124)
  t659 = (v9087 - v9080)
  t660 = (extract<31:0>(v9135) | v9110)
  t661 = (v9080 - v9045)
  t662 = (extract<31:0>(v9096) + zext<?>(v9147))
  t663 = (v9153 - v9137)
  t664 = (v9162 + 0x13ed892)
  t665 = extract<63:56>(v9219)
  t666 = extract<55:48>(v9219)
  t667 = extract<47:40>(v9219)
  t668 = extract<39:32>(v9219)
  t669 = extract<31:24>(v9219)
  t670 = extract<23:16>(v9219)
  t671 = extract<15:8>(v9219)
  t672 = extract<63:56>(v9413)
  t673 = extract<55:48>(v9413)
  t674 = extract<47:40>(v9413)
  t675 = extract<39:32>(v9413)
  t676 = extract<31:24>(v9413)
  t677 = extract<23:16>(v9413)
  t678 = extract<15:8>(v9413)
  t679 = extract<63:56>(v9787)
  t680 = extract<55:48>(v9787)
  t681 = extract<47:40>(v9787)
  t682 = extract<39:32>(v9787)
  t683 = extract<31:24>(v9787)
  t684 = extract<23:16>(v9787)
  t685 = extract<15:8>(v9787)
  t686 = (extract<31:0>(v10046) & extract<31:0>(v4886))
  t687 = extract<63:56>(v10336)
  t688 = extract<55:48>(v10336)
  t689 = extract<47:40>(v10336)
  t690 = extract<39:32>(v10336)
  t691 = extract<31:24>(v10336)
  t692 = extract<23:16>(v10336)
  t693 = extract<15:8>(v10336)
  t694 = extract<63:56>(v10349)
  t695 = extract<55:48>(v10349)
  t696 = extract<47:40>(v10349)
  t697 = extract<39:32>(v10349)
  t698 = extract<31:24>(v10349)
  t699 = extract<23:16>(v10349)
  t700 = extract<15:8>(v10349)
  t701 = extract<63:56>(v10362)
  t702 = extract<55:48>(v10362)
  t703 = extract<47:40>(v10362)
  t704 = extract<39:32>(v10362)
  t705 = extract<31:24>(v10362)
  t706 = extract<23:16>(v10362)
  t707 = extract<15:8>(v10362)
  t708 = extract<63:56>(v10388)
  t709 = extract<55:48>(v10388)
  t710 = extract<47:40>(v10388)
  t711 = extract<39:32>(v10388)
  t712 = extract<31:24>(v10388)
  t713 = extract<23:16>(v10388)
  t714 = extract<15:8>(v10388)
  t715 = extract<63:56>(v10414)
  t716 = extract<55:48>(v10414)
  t717 = extract<47:40>(v10414)
  t718 = extract<39:32>(v10414)
  t719 = extract<31:24>(v10414)
  t720 = extract<23:16>(v10414)
  t721 = extract<15:8>(v10414)
  t722 = (((((v4781 == 0) ? 0x1 : 0x0) | 0x1) | (((v4884 == 0) ? 0x1 : 0x0) | v4667)) & 0x1)
  t723 = zext<?>(v10492)
  t724 = extract<63:56>(v10297)
  t725 = extract<55:48>(v10297)
  t726 = extract<47:40>(v10297)
  t727 = extract<39:32>(v10297)
  t728 = extract<31:24>(v10297)
  t729 = extract<23:16>(v10297)
  t730 = extract<15:8>(v10297)
  t731 = extract<63:56>(v11022)
  t732 = extract<55:48>(v11022)
  t733 = extract<47:40>(v11022)
  t734 = extract<39:32>(v11022)
  t735 = extract<31:24>(v11022)
  t736 = extract<23:16>(v11022)
  t737 = extract<15:8>(v11022)
  t738 = extract<63:56>(v11308)
  t739 = extract<55:48>(v11308)
  t740 = extract<47:40>(v11308)
  t741 = extract<39:32>(v11308)
  t742 = extract<31:24>(v11308)
  t743 = extract<23:16>(v11308)
  t744 = extract<15:8>(v11308)
  t745 = extract<63:56>(v11425)
  t746 = extract<55:48>(v11425)
  t747 = extract<47:40>(v11425)
  t748 = extract<39:32>(v11425)
  t749 = extract<31:24>(v11425)
  t750 = extract<23:16>(v11425)
  t751 = extract<15:8>(v11425)
  t752 = ((v11539 == 1) ? 0x1 : 0x0)
  t753 = extract<31:0>(v11541)
  t754 = (v11599 - v11606)
  t755 = extract<31:0>(v11618)
  t756 = (v11627 & extract<31:0>(v11618))
  t757 = extract<63:56>(v11801)
  t758 = extract<55:48>(v11801)
  t759 = extract<47:40>(v11801)
  t760 = extract<39:32>(v11801)
  t761 = extract<31:24>(v11801)
  t762 = extract<23:16>(v11801)
  t763 = extract<15:8>(v11801)
  t764 = extract<63:56>(v11829)
  t765 = extract<55:48>(v11829)
  t766 = extract<47:40>(v11829)
  t767 = extract<39:32>(v11829)
  t768 = extract<31:24>(v11829)
  t769 = extract<23:16>(v11829)
  t770 = extract<15:8>(v11829)
  t771 = extract<63:56>(v11842)
  t772 = extract<55:48>(v11842)
  t773 = extract<47:40>(v11842)
  t774 = extract<39:32>(v11842)
  t775 = extract<31:24>(v11842)
  t776 = extract<23:16>(v11842)
  t777 = extract<15:8>(v11842)
  t778 = extract<63:56>(v11855)
  t779 = extract<55:48>(v11855)
  t780 = extract<47:40>(v11855)
  t781 = extract<39:32>(v11855)
  t782 = extract<31:24>(v11855)
  t783 = extract<23:16>(v11855)
  t784 = extract<15:8>(v11855)
  t785 = extract<63:56>(v11894)
  t786 = extract<55:48>(v11894)
  t787 = extract<47:40>(v11894)
  t788 = extract<39:32>(v11894)
  t789 = extract<31:24>(v11894)
  t790 = extract<23:16>(v11894)
  t791 = extract<15:8>(v11894)
  t792 = extract<63:56>(v12842)
  t793 = extract<55:48>(v12842)
  t794 = extract<47:40>(v12842)
  t795 = extract<39:32>(v12842)
  t796 = extract<31:24>(v12842)
  t797 = extract<23:16>(v12842)
  t798 = extract<15:8>(v12842)
  t799 = ((v12847 == 1) ? 0x1 : 0x0)
  t800 = extract<63:56>(v12926)
  t801 = extract<55:48>(v12926)
  t802 = extract<47:40>(v12926)
  t803 = extract<39:32>(v12926)
  t804 = extract<31:24>(v12926)
  t805 = extract<23:16>(v12926)
  t806 = extract<15:8>(v12926)
  t807 = ((v12931 == 1) ? 0x1 : 0x0)
  t808 = extract<63:56>(v12685)
  t809 = extract<55:48>(v12685)
  t810 = extract<47:40>(v12685)
  t811 = extract<39:32>(v12685)
  t812 = extract<31:24>(v12685)
  t813 = extract<23:16>(v12685)
  t814 = extract<15:8>(v12685)
  t815 = extract<63:56>(v13021)
  t816 = extract<55:48>(v13021)
  t817 = extract<47:40>(v13021)
  t818 = extract<39:32>(v13021)
  t819 = extract<31:24>(v13021)
  t820 = extract<23:16>(v13021)
  t821 = extract<15:8>(v13021)
  t822 = ((v13026 == 1) ? 0x1 : 0x0)
  t823 = extract<31:0>(v12944)
  t824 = ((((v12931 == 1) ? 0x1 : 0x0) & ((v12847 == 1) ? 0x1 : 0x0)) & ((v13026 == 1) ? 0x1 : 0x0))
  t825 = zext<?>(v13167)
  t826 = extract<63:56>(v13264)
  t827 = extract<55:48>(v13264)
  t828 = extract<47:40>(v13264)
  t829 = extract<39:32>(v13264)
  t830 = extract<31:24>(v13264)
  t831 = extract<23:16>(v13264)
  t832 = extract<15:8>(v13264)
  t833 = ((v13663 == 1) ? 0x1 : 0x0)
  t834 = extract<31:0>(v13665)
  t835 = extract<63:56>(v13725)
  t836 = extract<55:48>(v13725)
  t837 = extract<47:40>(v13725)
  t838 = extract<39:32>(v13725)
  t839 = extract<31:24>(v13725)
  t840 = extract<23:16>(v13725)
  t841 = extract<15:8>(v13725)
  t842 = extract<31:0>(v13931)
  t843 = (v13933 & 0x2cab21)
  t844 = (v13936 + v13936)
  t845 = extract<31:0>((v13931 + v13953))
  t846 = (v13955 & 0x3ffffff)
  t847 = -(v13944)
  t848 = extract<31:0>((v13931 + v13969))
  t849 = (v13977 + 0x22cab21)
  t850 = (v13980 & 0x3ffffff)
  t851 = (extract<31:0>(v14008) & 0xdaf203)
  t852 = (v13960 - 0x22cab21)
  t853 = (v13989 - v13960)
  t854 = (extract<31:0>(v13999) + extract<31:0>(v14038))
  t855 = extract<31:0>((v14058 + v14066))
  t856 = (v14068 & 0x3ffffff)
  t857 = (v14068 - v14015)
  t858 = (v14081 - extract<31:0>(v14055))
  t859 = (0x3ffffff & v14090)
  t860 = (extract<31:0>(v14130) & 0xb18)
  t861 = (v14073 - 0x6d7901)
  t862 = (v14057 & 0x3ffffff)
  t863 = (extract<31:0>(v14176) & extract<31:0>(v14038))
  t864 = (v14178 | extract<31:0>(v14160))
  t865 = (v14015 + extract<31:0>(v14055))
  t866 = (extract<31:0>(v14210) & extract<31:0>(v14055))
  t867 = (v14099 - v14073)
  t868 = (extract<31:0>(v14235) | v14212)
  t869 = (v14237 | v14137)
  t870 = (v14186 + extract<31:0>(v14123))
  t871 = (v14253 - v14245)
  t872 = (v14262 + 0xd8c)
  t873 = extract<63:56>(v14370)
  t874 = extract<55:48>(v14370)
  t875 = extract<47:40>(v14370)
  t876 = extract<39:32>(v14370)
  t877 = extract<31:24>(v14370)
  t878 = extract<23:16>(v14370)
  t879 = extract<15:8>(v14370)
  t880 = ((((v14758 == 0) ? 0x1 : 0x0) | 0x1) & 0x29)
  t881 = zext<?>(v14872)
  t882 = ((((v12931 == 1) ? 0x1 : 0x0) & ((v13026 == 1) ? 0x1 : 0x0)) & ((v12847 == 1) ? 0x1 : 0x0))
  t883 = zext<?>(v15026)
  t884 = (v15027 | 0x2140f829)
  t885 = extract<63:56>(v14887)
  t886 = extract<55:48>(v14887)
  t887 = extract<47:40>(v14887)
  t888 = extract<39:32>(v14887)
  t889 = extract<31:24>(v14887)
  t890 = extract<23:16>(v14887)
  t891 = extract<15:8>(v14887)
  t892 = (((v13663 == 1) ? 0x1 : 0x0) | (((v11614 == 1) ? 0x1 : 0x0) & v11547))
  t893 = zext<?>(v15262)
  t894 = extract<63:56>(v15446)
  t895 = extract<55:48>(v15446)
  t896 = extract<47:40>(v15446)
  t897 = extract<39:32>(v15446)
  t898 = extract<31:24>(v15446)
  t899 = extract<23:16>(v15446)
  t900 = extract<15:8>(v15446)
  t901 = concat(v15547, v15548, v15549, v15550, v15551, v15552, v15553, v15554, v15455, v15456, v15457, v15458, v15459, v15460, v15461, v15462)
  t902 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t903 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v15208, v15209, v15210, v15211, v15212, v15213, v15214, v15215)
  t904 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v14837, v14838, v14839, v14840, v14841, v14842, v14843, v14844)
  t905 = concat(v10391, v10392, v10393, v10394, v10395, v10396, v10397, v10398, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t906 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v10352, v10353, v10354, v10355, v10356, v10357, v10358, v10359)
  t907 = concat(v14793, v14794, v14795, v14796, v14797, v14798, v14799, v14800, v14782, v14783, v14784, v14785, v14786, v14787, v14788, v14789)
  t908 = extract<63:56>(v15841)
  t909 = extract<55:48>(v15841)
  t910 = extract<47:40>(v15841)
  t911 = extract<39:32>(v15841)
  t912 = extract<31:24>(v15841)
  t913 = extract<23:16>(v15841)
  t914 = extract<15:8>(v15841)
  t915 = extract<63:56>(v17514)
  t916 = extract<55:48>(v17514)
  t917 = extract<47:40>(v17514)
  t918 = extract<39:32>(v17514)
  t919 = extract<31:24>(v17514)
  t920 = extract<23:16>(v17514)
  t921 = extract<15:8>(v17514)
  t922 = extract<63:56>(v17542)
  t923 = extract<55:48>(v17542)
  t924 = extract<47:40>(v17542)
  t925 = extract<39:32>(v17542)
  t926 = extract<31:24>(v17542)
  t927 = extract<23:16>(v17542)
  t928 = extract<15:8>(v17542)
  t929 = extract<63:56>(v17607)
  t930 = extract<55:48>(v17607)
  t931 = extract<47:40>(v17607)
  t932 = extract<39:32>(v17607)
  t933 = extract<31:24>(v17607)
  t934 = extract<23:16>(v17607)
  t935 = extract<15:8>(v17607)
  t936 = extract<63:56>(v20053)
  t937 = extract<55:48>(v20053)
  t938 = extract<47:40>(v20053)
  t939 = extract<39:32>(v20053)
  t940 = extract<31:24>(v20053)
  t941 = extract<23:16>(v20053)
  t942 = extract<15:8>(v20053)
  t943 = extract<63:56>(v21120)
  t944 = extract<55:48>(v21120)
  t945 = extract<47:40>(v21120)
  t946 = extract<39:32>(v21120)
  t947 = extract<31:24>(v21120)
  t948 = extract<23:16>(v21120)
  t949 = extract<15:8>(v21120)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f4ff5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141bb3ed9: mov rbp, rsp
    rbp = v2770;

    // 0x141bb3ee3: mov r15, qword ptr [r12 + 0x50]
    r15 = v2054;

    // 0x141bb3ee8: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x141bb3efe: sub rax, r15
    rax = t1;

    // 0x141bb3f08: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141bb3f5c: mov r8, rcx
    r8 = v2900;

    // 0x141bb3f6f: mov r9, rcx
    r9 = v2923;

    // 0x141bb3f8a: add rcx, rsi
    rcx = t2;

    // 0x141bb3f98: sub rdx, rcx
    rdx = t3;

    // 0x141bb3f9b: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141bb3fb4: mov rdi, rcx
    rdi = v3006;

    // 0x141bb3fb7: mov r14, rcx
    r14 = v3006;

    // 0x141bb3fba: xor rdi, rsi
    rdi = v3008;

    // 0x141bb3fc1: mov rcx, rdi
    rcx = v3021;

    // 0x141bb3fc8: mov rbx, rdi
    rbx = v3021;

    // 0x141bb3fdc: add r10, rdx
    r10 = t4;

    // 0x141bb3ff7: mov rsi, r14
    rsi = v3012;

    // 0x141bb3ffa: xor rsi, rdx
    rsi = v3082;

    // 0x141bb4001: mov rcx, rsi
    rcx = v3093;

    // 0x141bb4008: mov rdi, rsi
    rdi = v3093;

    // 0x141bb403b: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x141bb4051: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141bb4059: add rcx, rdx
    rcx = t5;

    // 0x141bb4066: mov r13, rbx
    r13 = v3078;

    // 0x141bb40a2: mov rsi, r14
    rsi = v3012;

    // 0x141bb40a5: xor rsi, rdx
    rsi = v3280;

    // 0x141bb40ac: mov rcx, rsi
    rcx = v3291;

    // 0x141bb40b3: mov rdi, rsi
    rdi = v3291;

    // 0x141bb40bd: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141bb40c8: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141bb40d4: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141bb40e0: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141bb40ef: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141bb40fe: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141bb410d: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141bb413a: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141bb41a9: mov rdx, r14
    rdx = v3012;

    // 0x141bb41ac: xor rdx, rax
    rdx = v3562;

    // 0x141bb41b3: mov rcx, rdx
    rcx = v3573;

    // 0x141bb41ba: mov rsi, rdx
    rsi = v3573;

    // 0x141bb41f3: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2964;

    // 0x141bb41fe: sub rcx, rdi
    rcx = t6;

    // 0x141bb420b: add rdx, rcx
    rdx = t7;

    // 0x141bb4213: mov rax, rcx
    rax = v3691;

    // 0x141bb4216: mov r9, rcx
    r9 = v3691;

    // 0x141bb421d: imul rax, r10
    rax = v3052;

    // 0x141bb4221: add rdx, rax
    rdx = t8;

    // 0x141bb4224: mov r15, qword ptr [rbp - 0x70]
    r15 = v2861;

    // 0x141bb4237: mov rax, rcx
    rax = v3731;

    // 0x141bb4244: mov rdi, rdx
    rdi = v3754;

    // 0x141bb4247: sub rdi, rcx
    rdi = v3756;

    // 0x141bb4251: imul r9, rdi
    r9 = v3758;

    // 0x141bb4266: mov rsi, rdx
    rsi = v3754;

    // 0x141bb426c: mov rcx, rsi
    rcx = v3800;

    // 0x141bb426f: mov r11, rsi
    r11 = v3800;

    // 0x141bb4290: mov r8, r14
    r8 = v3012;

    // 0x141bb4293: xor r8, rdi
    r8 = v3841;

    // 0x141bb429a: mov rcx, r8
    rcx = v3852;

    // 0x141bb42a1: mov rsi, r8
    rsi = v3852;

    // 0x141bb42b8: mov r10, r14
    r10 = v3012;

    // 0x141bb42bb: xor r10, r8
    r10 = v3888;

    // 0x141bb42c2: mov rcx, r10
    rcx = v3899;

    // 0x141bb42c9: mov rbx, r10
    rbx = v3899;

    // 0x141bb42d0: shr rbx, cl
    rbx = v3914;

    // 0x141bb430f: mov rdi, r14
    rdi = v3012;

    // 0x141bb4312: xor rdi, rsi
    rdi = v3980;

    // 0x141bb4319: mov rcx, rdi
    rcx = v4002;

    // 0x141bb4320: mov r8, rdi
    r8 = v4002;

    // 0x141bb4334: mov r13, rbx
    r13 = v3939;

    // 0x141bb4357: mov r10, rcx
    r10 = v4089;

    // 0x141bb436b: mov rdi, r14
    rdi = v3012;

    // 0x141bb436e: xor rdi, rsi
    rdi = v4104;

    // 0x141bb4375: mov rcx, rdi
    rcx = v4115;

    // 0x141bb437c: mov r8, rdi
    r8 = v4115;

    // 0x141bb43c2: mov r14, qword ptr [rbp - 0x10]
    r14 = v2828;

    // 0x141bb43c9: mov rcx, r11
    rcx = v3810;

    // 0x141bb440c: imul rdx, r8
    rdx = v3833;

    // 0x141bb4410: imul rcx, qword ptr [rbp - 0x158]
    rcx = t9;

    // 0x141bb441d: mov r8d, ecx
    r8 = t10;

    // 0x141bb4420: and r8d, ebx
    r8 = t11;

    // 0x141bb4423: lea r10d, [r9 + rcx]
    r10 = t12;

    // 0x141bb4427: and r10d, ebx
    r10 = t13;

    // 0x141bb442a: mov r14, r9
    r14 = v4261;

    // 0x141bb4431: mov r15, rcx
    r15 = v4287;

    // 0x141bb4434: shr r15, 0x1c
    r15 = t14;

    // 0x141bb443f: mov r12d, r15d
    r12 = t15;

    // 0x141bb4442: and r12d, ebx
    r12 = t16;

    // 0x141bb4456: add r15d, r14d
    r15 = t17;

    // 0x141bb4459: mov r8d, r15d
    r8 = t17;

    // 0x141bb445c: shl r15, 0x1c
    r15 = t18;

    // 0x141bb4460: or r10, r15
    r10 = t19;

    // 0x141bb4467: shr rcx, 0x38
    rcx = t20;

    // 0x141bb446b: add cl, r9b
    rcx = v4414;

    // 0x141bb446e: and r8d, r13d
    r8 = t21;

    // 0x141bb4474: seta r8b
    r8 = t22;

    // 0x141bb4489: add bl, cl
    rbx = t23;

    // 0x141bb448b: movzx ecx, bl
    rcx = t24;

    // 0x141bb448e: shl rcx, 0x38
    rcx = t25;

    // 0x141bb449c: mov r9, r10
    r9 = v4400;

    // 0x141bb449f: and r9, r8
    r9 = t26;

    // 0x141bb44a2: or r9, rcx
    r9 = t27;

    // 0x141bb44af: mov rbx, r9
    rbx = v4500;

    // 0x141bb44b2: mov r10, r9
    r10 = v4500;

    // 0x141bb44b5: xor rbx, r8
    rbx = t28;

    // 0x141bb44b8: imul rbx, r8
    rbx = t29;

    // 0x141bb44bc: mov rcx, rbx
    rcx = v4520;

    // 0x141bb44bf: shr rcx, 0x3c
    rcx = t30;

    // 0x141bb44c3: mov r9, rbx
    r9 = v4520;

    // 0x141bb44c6: shr r9, 0x20
    r9 = t31;

    // 0x141bb44ca: shr r9, cl
    r9 = t32;

    // 0x141bb44cd: xor r9, rbx
    r9 = t33;

    // 0x141bb44d0: imul r9, r8
    r9 = t34;

    // 0x141bb44de: mov rbx, r10
    rbx = v4511;

    // 0x141bb44e1: mov r14, r10
    r14 = v4511;

    // 0x141bb44e4: xor rbx, r8
    rbx = t35;

    // 0x141bb44e7: imul rbx, r8
    rbx = t36;

    // 0x141bb44eb: mov rcx, rbx
    rcx = v4573;

    // 0x141bb44ee: shr rcx, 0x3c
    rcx = t37;

    // 0x141bb44f2: mov r10, rbx
    r10 = v4573;

    // 0x141bb44f5: shr r10, 0x20
    r10 = t38;

    // 0x141bb44f9: shr r10, cl
    r10 = t39;

    // 0x141bb44fc: xor r10, rbx
    r10 = t40;

    // 0x141bb44ff: imul r10, r8
    r10 = t41;

    // 0x141bb4503: xor r9, r10
    r9 = t42;

    // 0x141bb4506: mov r15, r10
    r15 = v4609;

    // 0x141bb451b: sete bl
    rbx = t43;

    // 0x141bb4521: setne r8b
    r8 = t44;

    // 0x141bb4525: mov rbx, r8
    rbx = v4655;

    // 0x141bb4539: mov r10, r14
    r10 = v4564;

    // 0x141bb4543: mov r9, r14
    r9 = v4564;

    // 0x141bb4546: xor r9, r8
    r9 = t45;

    // 0x141bb4549: imul r9, r8
    r9 = t46;

    // 0x141bb454d: mov rcx, r9
    rcx = v4694;

    // 0x141bb4550: shr rcx, 0x3c
    rcx = t47;

    // 0x141bb4554: mov r14, r9
    r14 = v4694;

    // 0x141bb4557: shr r14, 0x20
    r14 = t48;

    // 0x141bb455b: shr r14, cl
    r14 = t49;

    // 0x141bb455e: xor r14, r9
    r14 = t50;

    // 0x141bb4561: imul r14, r8
    r14 = t51;

    // 0x141bb4565: or rbx, qword ptr [rbp - 0x58]
    rbx = t52;

    // 0x141bb4569: xor r14, r15
    r14 = t53;

    // 0x141bb4583: sete r9b
    r9 = t54;

    // 0x141bb458e: setne r8b
    r8 = t55;

    // 0x141bb4592: mov r11, r8
    r11 = v4796;

    // 0x141bb45a6: mov r9, r10
    r9 = v4672;

    // 0x141bb45a9: xor r9, r8
    r9 = t56;

    // 0x141bb45ac: imul r9, r8
    r9 = t57;

    // 0x141bb45b0: mov rcx, r9
    rcx = v4822;

    // 0x141bb45b3: shr rcx, 0x3c
    rcx = t58;

    // 0x141bb45b7: mov r14, r9
    r14 = v4822;

    // 0x141bb45ba: shr r14, 0x20
    r14 = t59;

    // 0x141bb45be: shr r14, cl
    r14 = t60;

    // 0x141bb45c1: xor r14, r9
    r14 = t61;

    // 0x141bb45c4: imul r14, r8
    r14 = t62;

    // 0x141bb45c8: xor r14, r15
    r14 = t63;

    // 0x141bb45db: sete r8b
    r8 = t64;

    // 0x141bb45e9: setne r13b
    r13 = t65;

    // 0x141bb45f4: or r13, r11
    r13 = t66;

    // 0x141bb45f7: or r13, rbx
    r13 = t67;

    // 0x141bb4614: imul rdi, r13
    rdi = t68;

    // 0x141bb4618: add rcx, rdi
    rcx = t69;

    // 0x141bb4627: add rax, rcx
    rax = v4981;

    // 0x141bb4642: mov rdx, r14
    rdx = v5003;

    // 0x141bb4645: xor rdx, rax
    rdx = v5005;

    // 0x141bb464c: mov rcx, rdx
    rcx = v5016;

    // 0x141bb4653: mov rsi, rdx
    rsi = v5016;

    // 0x141bb4660: mov r8, rsi
    r8 = v5045;

    // 0x141bb466d: mov rsi, r14
    rsi = v5003;

    // 0x141bb4670: xor rsi, rdx
    rsi = v5054;

    // 0x141bb4677: mov rcx, rsi
    rcx = v5065;

    // 0x141bb467e: mov rdi, rsi
    rdi = v5065;

    // 0x141bb46d5: mov rdx, r14
    rdx = v5003;

    // 0x141bb46d8: xor rdx, rax
    rdx = v5163;

    // 0x141bb46df: mov rcx, rdx
    rcx = v5174;

    // 0x141bb46e6: mov rsi, rdx
    rsi = v5174;

    // 0x141bb4722: mov rdx, r14
    rdx = v5003;

    // 0x141bb4725: xor rdx, rax
    rdx = v5260;

    // 0x141bb472c: mov rcx, rdx
    rcx = v5271;

    // 0x141bb4733: mov rsi, rdx
    rsi = v5271;

    // 0x141bb475e: mov r13, rbx
    r13 = v5344;

    // 0x141bb4761: mov r10, qword ptr [rbp - 0x30]
    r10 = v4265;

    // 0x141bb4765: or r13, r10
    r13 = v5351;

    // 0x141bb4768: mov r8, qword ptr [rbp - 0x18]
    r8 = v3800;

    // 0x141bb4770: imul rax, r13
    rax = v5364;

    // 0x141bb4782: mov rdx, r11
    rdx = v5381;

    // 0x141bb4785: mov r9, qword ptr [rbp - 0x28]
    r9 = v3174;

    // 0x141bb479c: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2861;

    // 0x141bb47a4: add r15, r12
    r15 = v5430;

    // 0x141bb47c7: mov r12, qword ptr [rbp - 0x10]
    r12 = v2828;

    // 0x141bb47d8: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3372;

    // 0x141bb47ef: imul r15, r13
    r15 = v5500;

    // 0x141bb4806: mov r13, rsi
    r13 = v5438;

    // 0x141bb4809: add rax, rcx
    rax = v5544;

    // 0x141bb4828: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3135;

    // 0x141bb4843: imul r15, rbx
    r15 = v5591;

    // 0x141bb484e: mov r9, qword ptr [rbp - 0x50]
    r9 = v3155;

    // 0x141bb4859: imul r12, r10
    r12 = v5637;

    // 0x141bb488f: mov rax, r14
    rax = v5003;

    // 0x141bb4892: xor rax, rsi
    rax = v5702;

    // 0x141bb4899: mov rcx, rax
    rcx = v5724;

    // 0x141bb48a0: mov rdx, rax
    rdx = v5724;

    // 0x141bb48be: xor r14, rax
    r14 = v5772;

    // 0x141bb48c5: mov rcx, r14
    rcx = v5781;

    // 0x141bb48cc: mov r12, r14
    r12 = v5781;

    // 0x141bb4915: sub rax, rcx
    rax = v5830;

    // 0x141bb4927: sbb rsi, rdx
    rsi = v5877;

    // 0x141bb4950: add r12, rcx
    r12 = v5865;

    // 0x141bb4974: mov r15, qword ptr [rbp - 0x10]
    r15 = v2828;

    // 0x141bb4998: imul rdx, rbx
    rdx = v5997;

    // 0x141bb49a9: mov r12, qword ptr [rbp - 0x18]
    r12 = v3800;

    // 0x141bb49b4: mov r11, qword ptr [rbp - 0x38]
    r11 = v5387;

    // 0x141bb49be: mov r9, qword ptr [rbp - 0x28]
    r9 = v3174;

    // 0x141bb49c8: imul rsi, qword ptr [rbp - 0x30]
    rsi = v6023;

    // 0x141bb49d7: add rcx, rax
    rcx = v6079;

    // 0x141bb49e0: mov rsi, r15
    rsi = v5969;

    // 0x141bb4a2f: mov r14, qword ptr [rbp - 0x90]
    r14 = v5355;

    // 0x141bb4a36: imul rdx, r14
    rdx = v6197;

    // 0x141bb4a4a: add rax, rcx
    rax = v6229;

    // 0x141bb4a7a: imul rdx, r14
    rdx = v6289;

    // 0x141bb4a8e: add rax, rcx
    rax = v6319;

    // 0x141bb4abe: imul rdx, r14
    rdx = v6379;

    // 0x141bb4ad2: add rax, rcx
    rax = v6409;

    // 0x141bb4b02: imul rcx, r14
    rcx = v6469;

    // 0x141bb4b16: add r15, rax
    r15 = v6499;

    // 0x141bb4b26: mov r8, rsi
    r8 = v6113;

    // 0x141bb4b3d: imul rcx, r14
    rcx = v6540;

    // 0x141bb4b4a: mov rcx, r13
    rcx = v5556;

    // 0x141bb4b51: add rdi, rax
    rdi = v6570;

    // 0x141bb4b5b: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5003;

    // 0x141bb4b62: mov rax, rsi
    rax = v6603;

    // 0x141bb4b76: mov rdx, r10
    rdx = v6617;

    // 0x141bb4b79: sub rdx, rsi
    rdx = v6619;

    // 0x141bb4b7c: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4917;

    // 0x141bb4b83: imul rdx, r13
    rdx = t70;

    // 0x141bb4b87: add rdx, rax
    rdx = t71;

    // 0x141bb4b9f: mov rbx, rcx
    rbx = v6578;

    // 0x141bb4ba2: mov rdx, rsi
    rdx = v6603;

    // 0x141bb4ba5: mov r11, rsi
    r11 = v6603;

    // 0x141bb4bb6: mov rsi, rdx
    rsi = v6699;

    // 0x141bb4bbd: or rax, rsi
    rax = v6647;

    // 0x141bb4bc0: mov rsi, r11
    rsi = v6673;

    // 0x141bb4be9: or rax, rcx
    rax = v6758;

    // 0x141bb4bec: mov rcx, r10
    rcx = v6617;

    // 0x141bb4bf5: mov r10, r13
    r10 = v6629;

    // 0x141bb4bf8: imul rcx, r13
    rcx = t72;

    // 0x141bb4bfc: add rcx, rax
    rcx = t73;

    // 0x141bb4bff: mov r13, rcx
    r13 = v6805;

    // 0x141bb4c20: imul rcx, r14
    rcx = v6834;

    // 0x141bb4c24: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3758;

    // 0x141bb4c2b: imul rsi, r10
    rsi = t74;

    // 0x141bb4c32: add rax, qword ptr [rbp - 0x108]
    rax = v6846;

    // 0x141bb4c3c: add rax, rsi
    rax = t75;

    // 0x141bb4c49: add rdx, rax
    rdx = v6886;

    // 0x141bb4c60: mov rcx, r12
    rcx = v6019;

    // 0x141bb4c73: imul rax, r14
    rax = v6938;

    // 0x141bb4c77: mov rdx, r10
    rdx = v6799;

    // 0x141bb4c7a: imul rdx, qword ptr [rbp - 0xc0]
    rdx = t76;

    // 0x141bb4c8c: add rcx, rdx
    rcx = t77;

    // 0x141bb4c8f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2964;

    // 0x141bb4c93: sub rdx, r9
    rdx = t78;

    // 0x141bb4c96: sub rdx, rsi
    rdx = t79;

    // 0x141bb4c99: sub rdx, rax
    rdx = t80;

    // 0x141bb4c9c: add rcx, rdx
    rcx = t81;

    // 0x141bb4ca5: mov r14, rbx
    r14 = v6669;

    // 0x141bb4cac: add rsi, rcx
    rsi = v7008;

    // 0x141bb4cca: mov rsi, r11
    rsi = v6673;

    // 0x141bb4ccd: mov rcx, r11
    rcx = v6673;

    // 0x141bb4ced: mov r8, rcx
    r8 = v7082;

    // 0x141bb4cfe: xor rsi, rax
    rsi = v7096;

    // 0x141bb4d05: mov rcx, rsi
    rcx = v7105;

    // 0x141bb4d0c: mov rdi, rsi
    rdi = v7105;

    // 0x141bb4d16: add r8, rdx
    r8 = v7090;

    // 0x141bb4d3c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3012;

    // 0x141bb4d40: xor rdx, rax
    rdx = v7182;

    // 0x141bb4d47: mov rcx, rdx
    rcx = v7193;

    // 0x141bb4d4e: mov rsi, rdx
    rsi = v7193;

    // 0x141bb4d7a: imul rdx, qword ptr [rbp - 0xe8]
    rdx = v7253;

    // 0x141bb4d82: mov rdi, rsi
    rdi = v7233;

    // 0x141bb4d92: mov r12, qword ptr [rbp - 0x68]
    r12 = v2993;

    // 0x141bb4d96: mov r9, r12
    r9 = v7277;

    // 0x141bb4d99: xor r9, r8
    r9 = v7275;

    // 0x141bb4da0: mov rcx, r9
    rcx = v7288;

    // 0x141bb4da7: mov rax, r9
    rax = v7288;

    // 0x141bb4dae: shr rax, cl
    rax = v7303;

    // 0x141bb4dcf: mov r9, r12
    r9 = v7277;

    // 0x141bb4dd2: xor r9, r8
    r9 = v7338;

    // 0x141bb4dd9: mov rcx, r9
    rcx = v7349;

    // 0x141bb4de0: mov rdi, r9
    rdi = v7349;

    // 0x141bb4dfe: mov r9, r12
    r9 = v7277;

    // 0x141bb4e01: xor r9, r8
    r9 = v7396;

    // 0x141bb4e08: mov rcx, r9
    rcx = v7407;

    // 0x141bb4e0f: mov r11, r9
    r11 = v7407;

    // 0x141bb4e16: shr r11, cl
    r11 = v7422;

    // 0x141bb4e45: imul rsi, qword ptr [rbp - 0x30]
    rsi = v7319;

    // 0x141bb4e63: mov r9, r12
    r9 = v7277;

    // 0x141bb4e66: xor r9, r8
    r9 = v7518;

    // 0x141bb4e6d: mov rcx, r9
    rcx = v7529;

    // 0x141bb4e74: mov r11, r9
    r11 = v7529;

    // 0x141bb4ea6: mov r10, rax
    r10 = v7600;

    // 0x141bb4eb7: mov r9, r12
    r9 = v7277;

    // 0x141bb4eba: xor r9, r8
    r9 = v7620;

    // 0x141bb4ec1: mov rcx, r9
    rcx = v7631;

    // 0x141bb4ec8: mov rax, r9
    rax = v7631;

    // 0x141bb4ecf: shr rax, cl
    rax = v7646;

    // 0x141bb4ee6: mov rcx, rax
    rcx = v7671;

    // 0x141bb4eec: mov r11, rsi
    r11 = v7689;

    // 0x141bb4efc: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4783;

    // 0x141bb4f06: mov edi, dword ptr [rbp - 0x5c]
    rdi = t82;

    // 0x141bb4f09: mov eax, edi
    rax = t82;

    // 0x141bb4f0b: and eax, dword ptr [rbp - 0x60]
    rax = t83;

    // 0x141bb4f10: mov rdx, rax
    rdx = v7741;

    // 0x141bb4f21: mov rax, qword ptr [rbp - 0x88]
    rax = v4564;

    // 0x141bb4f28: xor rax, rdi
    rax = t84;

    // 0x141bb4f2b: imul rax, rdi
    rax = t85;

    // 0x141bb4f2f: mov rcx, rax
    rcx = v7772;

    // 0x141bb4f32: shr rcx, 0x3c
    rcx = t86;

    // 0x141bb4f36: mov r8, rax
    r8 = v7772;

    // 0x141bb4f39: shr r8, 0x20
    r8 = t87;

    // 0x141bb4f3d: shr r8, cl
    r8 = t88;

    // 0x141bb4f40: xor r8, rax
    r8 = t89;

    // 0x141bb4f43: imul r8, rdi
    r8 = t90;

    // 0x141bb4f47: xor r8, qword ptr [rbp - 0x80]
    r8 = t91;

    // 0x141bb4f56: mov rax, qword ptr [rbp - 0x10]
    rax = v2828;

    // 0x141bb4f61: mov r12, r14
    r12 = v7016;

    // 0x141bb4f64: lea rdi, [r11 + rsi]
    rdi = v7707;

    // 0x141bb4f80: sub r8, rdi
    r8 = t92;

    // 0x141bb4f83: sub r8, rbx
    r8 = v7883;

    // 0x141bb4f90: mov r10, qword ptr [rbp - 0x48]
    r10 = v3012;

    // 0x141bb4f94: xor r10, r9
    r10 = v7899;

    // 0x141bb4f9b: mov rcx, r10
    rcx = v7910;

    // 0x141bb4fa2: mov rax, r10
    rax = v7910;

    // 0x141bb4fb6: add r13, r8
    r13 = t93;

    // 0x141bb4fd2: mov r8, rax
    r8 = v7960;

    // 0x141bb4fd8: sub r8, rsi
    r8 = v7984;

    // 0x141bb4fdb: sub r8, rbx
    r8 = v7992;

    // 0x141bb4fde: sub r8, r13
    r8 = v8000;

    // 0x141bb4feb: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3398;

    // 0x141bb4ff2: mov r14, rdx
    r14 = v8018;

    // 0x141bb4ff5: xor r14, r10
    r14 = t94;

    // 0x141bb4ff8: imul r14, r10
    r14 = t95;

    // 0x141bb4ffc: mov rcx, r14
    rcx = v8029;

    // 0x141bb4fff: shr rcx, 0x3c
    rcx = t96;

    // 0x141bb5003: mov r11, r14
    r11 = v8029;

    // 0x141bb5006: shr r11, 0x20
    r11 = t97;

    // 0x141bb500a: shr r11, cl
    r11 = t98;

    // 0x141bb501a: xor r11, r14
    r11 = t99;

    // 0x141bb501d: imul r11, r10
    r11 = t100;

    // 0x141bb502b: mov r14, rdx
    r14 = v8018;

    // 0x141bb502e: xor r14, r8
    r14 = t101;

    // 0x141bb5031: imul r14, r8
    r14 = t102;

    // 0x141bb5035: mov rcx, r14
    rcx = v8090;

    // 0x141bb5038: shr rcx, 0x3c
    rcx = t103;

    // 0x141bb503c: mov r10, r14
    r10 = v8090;

    // 0x141bb503f: shr r10, 0x20
    r10 = t104;

    // 0x141bb5043: shr r10, cl
    r10 = t105;

    // 0x141bb5046: xor r10, r14
    r10 = t106;

    // 0x141bb5049: imul r10, r8
    r10 = t107;

    // 0x141bb504d: mov rax, qword ptr [rbp - 0x58]
    rax = v3691;

    // 0x141bb505c: xor r11, r10
    r11 = t108;

    // 0x141bb506e: sete al
    rax = t109;

    // 0x141bb507e: mov r11, rdx
    r11 = v8018;

    // 0x141bb5081: xor r11, r8
    r11 = t110;

    // 0x141bb5084: imul r11, r8
    r11 = t111;

    // 0x141bb5088: mov rcx, r11
    rcx = v8198;

    // 0x141bb508b: shr rcx, 0x3c
    rcx = t112;

    // 0x141bb508f: mov r14, r11
    r14 = v8198;

    // 0x141bb5092: shr r14, 0x20
    r14 = t113;

    // 0x141bb5096: shr r14, cl
    r14 = t114;

    // 0x141bb50a9: xor r14, r11
    r14 = t115;

    // 0x141bb50ac: imul r14, r8
    r14 = t116;

    // 0x141bb50b0: mov r8d, eax
    r8 = t117;

    // 0x141bb50b6: xor r14, r10
    r14 = t118;

    // 0x141bb50c8: sete al
    rax = t119;

    // 0x141bb50db: mov r14, rdx
    r14 = v8018;

    // 0x141bb50de: xor r14, r11
    r14 = t120;

    // 0x141bb50e1: imul r14, r11
    r14 = t121;

    // 0x141bb50e5: mov rcx, r14
    rcx = v8313;

    // 0x141bb50e8: shr rcx, 0x3c
    rcx = t122;

    // 0x141bb50ec: mov r15, r14
    r15 = v8313;

    // 0x141bb50ef: shr r15, 0x20
    r15 = t123;

    // 0x141bb50f3: shr r15, cl
    r15 = t124;

    // 0x141bb50f6: xor r15, r14
    r15 = t125;

    // 0x141bb50f9: imul r15, r11
    r15 = t126;

    // 0x141bb50fd: xor r15, r10
    r15 = t127;

    // 0x141bb5113: sete r11b
    r11 = t128;

    // 0x141bb511e: mov ecx, eax
    rcx = t129;

    // 0x141bb5120: and ecx, r11d
    rcx = t130;

    // 0x141bb5126: mov r15, rcx
    r15 = v8392;

    // 0x141bb5133: xor rdx, r8
    rdx = t131;

    // 0x141bb5136: imul rdx, r8
    rdx = t132;

    // 0x141bb513a: mov rcx, rdx
    rcx = v8410;

    // 0x141bb513d: shr rcx, 0x3c
    rcx = t133;

    // 0x141bb5141: mov r11, rdx
    r11 = v8410;

    // 0x141bb5144: shr r11, 0x20
    r11 = t134;

    // 0x141bb5148: shr r11, cl
    r11 = t135;

    // 0x141bb514b: xor r11, rdx
    r11 = t136;

    // 0x141bb514e: imul r11, r8
    r11 = t137;

    // 0x141bb5152: xor r11, r10
    r11 = t138;

    // 0x141bb5155: sub r11, qword ptr [rbp - 0x188]
    r11 = t139;

    // 0x141bb515c: sub r11, rsi
    r11 = v8457;

    // 0x141bb515f: sub r11, rbx
    r11 = v8465;

    // 0x141bb5162: sub r11, r13
    r11 = v8473;

    // 0x141bb5165: sub r11, r9
    r11 = v8481;

    // 0x141bb5172: add rcx, r11
    rcx = t140;

    // 0x141bb517c: add rdi, rbx
    rdi = v8507;

    // 0x141bb517f: add rdi, r13
    rdi = v8515;

    // 0x141bb5182: add rdi, r9
    rdi = v8523;

    // 0x141bb5196: add rax, rcx
    rax = v8541;

    // 0x141bb51aa: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v3333;

    // 0x141bb51b1: imul rdx, rcx
    rdx = t141;

    // 0x141bb51b5: mov rax, qword ptr [rbp - 0x40]
    rax = v5599;

    // 0x141bb51b9: sub rcx, rax
    rcx = t142;

    // 0x141bb51c6: add rcx, rsi
    rcx = t143;

    // 0x141bb51da: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5344;

    // 0x141bb51e1: mov r13, r8
    r13 = v8617;

    // 0x141bb51e4: imul r13, rcx
    r13 = v8592;

    // 0x141bb51e8: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4265;

    // 0x141bb51ec: or rsi, qword ptr [rbp - 0x20]
    rsi = v8625;

    // 0x141bb51f0: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3176;

    // 0x141bb51f7: add rdx, r9
    rdx = t144;

    // 0x141bb51fa: sub rdx, r13
    rdx = t145;

    // 0x141bb51fd: imul rdx, rsi
    rdx = v8644;

    // 0x141bb5201: mov r14, rsi
    r14 = v8627;

    // 0x141bb5204: sub rdi, r13
    rdi = t146;

    // 0x141bb5207: sub rdi, rdx
    rdi = t147;

    // 0x141bb5214: add rsi, rdi
    rsi = t148;

    // 0x141bb5217: mov rdi, r9
    rdi = v8634;

    // 0x141bb521a: mov r9, qword ptr [rbp - 0xe0]
    r9 = v5003;

    // 0x141bb5221: add rdi, r9
    rdi = v8684;

    // 0x141bb5224: sub rdi, r13
    rdi = t149;

    // 0x141bb5227: sub rdi, rdx
    rdi = t150;

    // 0x141bb522a: sub rcx, r13
    rcx = t151;

    // 0x141bb522d: sub rcx, rdx
    rcx = t152;

    // 0x141bb5230: add r13, qword ptr [rbp - 0x148]
    r13 = t153;

    // 0x141bb5237: add r13, rdx
    r13 = t154;

    // 0x141bb523a: mov r11, qword ptr [rbp - 0x18]
    r11 = v7836;

    // 0x141bb5242: sub rdi, rsi
    rdi = v8704;

    // 0x141bb5245: sub rcx, rsi
    rcx = v8720;

    // 0x141bb5248: add r13, rsi
    r13 = v8736;

    // 0x141bb524b: mov r10, qword ptr [rbp - 0x38]
    r10 = v7741;

    // 0x141bb5253: sub rcx, rdi
    rcx = v8758;

    // 0x141bb5256: add r13, rdi
    r13 = v8766;

    // 0x141bb5259: mov rbx, qword ptr [rbp - 0x58]
    rbx = v8132;

    // 0x141bb525d: mov rdx, rbx
    rdx = v8796;

    // 0x141bb5260: or rdx, r15
    rdx = v8399;

    // 0x141bb526e: add r13, rcx
    r13 = v8788;

    // 0x141bb5275: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3346;

    // 0x141bb527c: mov rax, qword ptr [rbp - 0x1b0]
    rax = v5454;

    // 0x141bb5283: sub rsi, rax
    rsi = v8841;

    // 0x141bb5286: or rdx, r11
    rdx = v8744;

    // 0x141bb5289: mov r13, rdx
    r13 = v8853;

    // 0x141bb528c: or r13, r14
    r13 = v8656;

    // 0x141bb5293: or r13, r10
    r13 = v8862;

    // 0x141bb5296: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2792;

    // 0x141bb529d: sub rcx, r9
    rcx = v8887;

    // 0x141bb52a0: imul rcx, r13
    rcx = v8889;

    // 0x141bb52a7: imul rsi, r13
    rsi = v8845;

    // 0x141bb52ab: add rsi, rax
    rsi = v8908;

    // 0x141bb52b5: add rcx, r9
    rcx = v8897;

    // 0x141bb52c1: mov rax, qword ptr [rbp - 0x190]
    rax = v7578;

    // 0x141bb52d2: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v4071;

    // 0x141bb52d9: or rsi, qword ptr [rbp - 0x1c8]
    rsi = v3956;

    // 0x141bb52e2: or rsi, qword ptr [rbp - 0x1b8]
    rsi = v4180;

    // 0x141bb52ee: or rax, rdx
    rax = v8853;

    // 0x141bb52f1: or rax, r10
    rax = v8774;

    // 0x141bb530c: add rax, rcx
    rax = v9020;

    // 0x141bb5322: mov rdi, qword ptr [rbp - 0x1e8]
    rdi = v3359;

    // 0x141bb5329: mov rdx, rdi
    rdx = v9047;

    // 0x141bb532c: and rdx, rcx
    rdx = t155;

    // 0x141bb532f: add rdx, rdx
    rdx = t156;

    // 0x141bb5332: lea rax, [rdi + rcx]
    rax = t157;

    // 0x141bb5336: mov rsi, rax
    rsi = v9066;

    // 0x141bb5339: sub rax, rdx
    rax = t158;

    // 0x141bb5346: and rsi, rdx
    rsi = t159;

    // 0x141bb5349: and rax, rdx
    rax = t160;

    // 0x141bb534c: mov rdx, rdi
    rdx = v9047;

    // 0x141bb534f: shr rdx, 0x27
    rdx = t161;

    // 0x141bb5353: shr rdi, 0x26
    rdi = t162;

    // 0x141bb5357: and edi, 0x7db124
    rdi = t163;

    // 0x141bb535d: mov r8, rdi
    r8 = v9111;

    // 0x141bb5365: seta dil
    rdi = t164;

    // 0x141bb5369: or edi, r8d
    rdi = t165;

    // 0x141bb536f: adc edx, 0
    rdx = t166;

    // 0x141bb5372: sub edx, edi
    rdx = t167;

    // 0x141bb5374: add edx, 0x13ed892
    rdx = t168;

    // 0x141bb537a: shl rdx, 0x27
    rdx = t169;

    // 0x141bb537e: or rdx, rax
    rdx = t170;

    // 0x141bb5381: mov rax, qword ptr [rbp - 0x110]
    rax = v3385;

    // 0x141bb5388: sub rax, rdx
    rax = t171;

    // 0x141bb538b: imul rax, r13
    rax = v9196;

    // 0x141bb5396: add rax, rdx
    rax = t172;

    // 0x141bb53a0: mov rcx, r14
    rcx = v8656;

    // 0x141bb53a3: mov r8, qword ptr [rbp - 0x68]
    r8 = v2993;

    // 0x141bb53c7: mov rdx, rax
    rdx = v9254;

    // 0x141bb53ca: sub rdx, r8
    rdx = v9258;

    // 0x141bb53cd: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3731;

    // 0x141bb53d4: add rdx, rdi
    rdx = v9268;

    // 0x141bb53ed: sub rax, rdx
    rax = v9254;

    // 0x141bb53f0: mov rdi, rax
    rdi = v9290;

    // 0x141bb53f3: sub rdi, r8
    rdi = v9298;

    // 0x141bb53f6: add rdi, rsi
    rdi = v9286;

    // 0x141bb53fd: add r9, r8
    r9 = v9240;

    // 0x141bb5400: add r9, rdx
    r9 = v9278;

    // 0x141bb5407: sub rax, rdi
    rax = v9290;

    // 0x141bb540a: add r9, rdi
    r9 = v9336;

    // 0x141bb540d: add rcx, rax
    rcx = v9340;

    // 0x141bb5414: sub rax, rcx
    rax = v9340;

    // 0x141bb5417: add r9, rcx
    r9 = v9364;

    // 0x141bb541e: add r9, rax
    r9 = v9384;

    // 0x141bb5425: mov rax, qword ptr [rbp - 0x118]
    rax = v3208;

    // 0x141bb542c: imul rax, r13
    rax = v9407;

    // 0x141bb5430: add rax, qword ptr [rbp - 0x148]
    rax = t173;

    // 0x141bb543e: mov rax, qword ptr [rbp - 0x210]
    rax = v2880;

    // 0x141bb5445: mov r15, rax
    r15 = v9432;

    // 0x141bb545e: mov r13, qword ptr [rbp - 0x200]
    r13 = v3424;

    // 0x141bb5465: mov r14, r13
    r14 = v9456;

    // 0x141bb546b: mov r10, qword ptr [rbp - 0x160]
    r10 = v3411;

    // 0x141bb5491: mov rbx, qword ptr [rbp - 0x1d8]
    rbx = v4089;

    // 0x141bb54a4: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3012;

    // 0x141bb54a8: mov rdx, rdi
    rdx = v9518;

    // 0x141bb54ab: xor rdx, rax
    rdx = v9516;

    // 0x141bb54b2: mov rcx, rdx
    rcx = v9529;

    // 0x141bb54b9: mov rsi, rdx
    rsi = v9529;

    // 0x141bb54d4: mov rdx, rdi
    rdx = v9518;

    // 0x141bb54d7: xor rdx, rax
    rdx = v9569;

    // 0x141bb54de: mov rcx, rdx
    rcx = v9580;

    // 0x141bb54e1: mov rdi, rdx
    rdi = v9580;

    // 0x141bb5521: mov r8, rax
    r8 = v9644;

    // 0x141bb5524: mov rcx, rdx
    rcx = v9645;

    // 0x141bb5537: mov rax, qword ptr [rbp - 0x50]
    rax = v5858;

    // 0x141bb553b: mov r9, rax
    r9 = v9671;

    // 0x141bb554d: mov rdi, rax
    rdi = v9690;

    // 0x141bb555d: sbb r11, r9
    r11 = v9722;

    // 0x141bb556a: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v6584;

    // 0x141bb5576: sub r15, rax
    r15 = v9436;

    // 0x141bb5579: sbb r12, r9
    r12 = v9448;

    // 0x141bb5582: mov rcx, qword ptr [rbp - 0x158]
    rcx = v2794;

    // 0x141bb5590: mov r9, qword ptr [rbp - 0x98]
    r9 = v6654;

    // 0x141bb55bd: sub rdi, r9
    rdi = v9714;

    // 0x141bb55c0: sbb r11, rsi
    r11 = v9724;

    // 0x141bb55c3: add rdi, r14
    rdi = v9480;

    // 0x141bb55e1: mov rax, r13
    rax = v9456;

    // 0x141bb55e7: mov rcx, rax
    rcx = v9874;

    // 0x141bb55ea: add rdx, r8
    rdx = v9866;

    // 0x141bb55ed: mov rax, qword ptr [rbp - 0x160]
    rax = v3411;

    // 0x141bb55f8: add rax, rdx
    rax = v9881;

    // 0x141bb55fb: mov r13, r11
    r13 = v9856;

    // 0x141bb55fe: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7836;

    // 0x141bb5606: mov r8, rdi
    r8 = v9848;

    // 0x141bb560d: add rcx, r15
    rcx = v9755;

    // 0x141bb5610: adc rax, r12
    rax = v9763;

    // 0x141bb561a: mov r10, qword ptr [rbp - 0x78]
    r10 = v7472;

    // 0x141bb561e: mov rbx, qword ptr [rbp - 0x108]
    rbx = v3731;

    // 0x141bb5629: sub rcx, r9
    rcx = v9917;

    // 0x141bb562c: sbb rax, rsi
    rax = v9925;

    // 0x141bb562f: sub rcx, r8
    rcx = v9950;

    // 0x141bb5632: sbb rax, r13
    rax = v9958;

    // 0x141bb563f: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v6898;

    // 0x141bb5646: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v5003;

    // 0x141bb5677: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2861;

    // 0x141bb5688: mov r14, qword ptr [rbp - 0x150]
    r14 = v4783;

    // 0x141bb568f: and r14d, dword ptr [rbp - 0x5c]
    r14 = t174;

    // 0x141bb5693: mov r10d, dword ptr [rbp - 0x60]
    r10 = t175;

    // 0x141bb56a8: mov ebx, dword ptr [rbp - 0x80]
    rbx = t176;

    // 0x141bb56ab: and bl, dl
    rbx = t177;

    // 0x141bb56ad: mov edx, dword ptr [rbp - 0x11c]
    rdx = t178;

    // 0x141bb56b3: and dl, bl
    rdx = t179;

    // 0x141bb56be: sub rdi, r8
    rdi = v9848;

    // 0x141bb56c1: sbb r11, r13
    r11 = v9856;

    // 0x141bb56c4: sub rdi, rcx
    rdi = v10117;

    // 0x141bb56c7: sbb r11, rax
    r11 = v10125;

    // 0x141bb56d2: add r9, qword ptr [rbp - 0x220]
    r9 = v2900;

    // 0x141bb56e0: add r9, qword ptr [rbp - 0x50]
    r9 = v9690;

    // 0x141bb56f2: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v7022;

    // 0x141bb56f9: mov r14, qword ptr [rbp - 0x90]
    r14 = v7134;

    // 0x141bb5704: add r9, r8
    r9 = v9913;

    // 0x141bb570a: add r9, rcx
    r9 = v10084;

    // 0x141bb5710: add r9, rdi
    r9 = v10153;

    // 0x141bb5724: mov rdi, qword ptr [rbp - 0x230]
    rdi = v3437;

    // 0x141bb572b: sub rdi, rax
    rdi = t180;

    // 0x141bb5738: add r8, rdi
    r8 = t181;

    // 0x141bb573b: imul r8, qword ptr [rbp - 0xd8]
    r8 = v10275;

    // 0x141bb5750: add rdi, r8
    rdi = v10283;

    // 0x141bb5753: mov rax, qword ptr [rbp - 0x228]
    rax = v3533;

    // 0x141bb575a: or rax, qword ptr [rbp - 0x240]
    rax = v3245;

    // 0x141bb5761: or rax, qword ptr [rbp - 0x218]
    rax = v3638;

    // 0x141bb5768: mov r12, qword ptr [rbp - 0x208]
    r12 = v2673;

    // 0x141bb576f: mov r11, qword ptr [rbp - 0xd0]
    r11 = v8553;

    // 0x141bb577a: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8822;

    // 0x141bb5783: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v8912;

    // 0x141bb578f: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v8931;

    // 0x141bb579b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9030;

    // 0x141bb57a7: mov rcx, qword ptr [rbp - 0x110]
    rcx = v9219;

    // 0x141bb57b6: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9388;

    // 0x141bb57c2: mov rcx, qword ptr [rbp - 0x118]
    rcx = v9413;

    // 0x141bb57e4: mov r8, qword ptr [rbp - 0x1e0]
    r8 = v4897;

    // 0x141bb57eb: or r8b, byte ptr [rbp - 0x1f8]
    r8 = t182;

    // 0x141bb57f2: mov cl, byte ptr [rbp - 2]
    rcx = t183;

    // 0x141bb57f5: mov rsi, qword ptr [rbp - 0x1f0]
    rsi = v4796;

    // 0x141bb57fc: or sil, cl
    rsi = t184;

    // 0x141bb57ff: or sil, r8b
    rsi = t185;

    // 0x141bb5804: and sil, al
    rsi = t186;

    // 0x141bb5807: movzx eax, sil
    rax = t187;

    // 0x141bb580b: or rax, rdx
    rax = v10494;

    // 0x141bb5818: imul rcx, rax
    rcx = t188;

    // 0x141bb5826: imul rdx, rax
    rdx = t189;

    // 0x141bb5834: add rax, rdx
    rax = t190;

    // 0x141bb5841: adc rsi, rcx
    rsi = t191;

    // 0x141bb584c: mov rdx, qword ptr [rbp - 0x248]
    rdx = v3463;

    // 0x141bb5857: mov rcx, qword ptr [rbp - 0x250]
    rcx = v3450;

    // 0x141bb5865: add rdx, rcx
    rdx = v10554;

    // 0x141bb5868: add rdx, rsi
    rdx = v10548;

    // 0x141bb5885: mov r14, qword ptr [rbp - 0xe8]
    r14 = v5344;

    // 0x141bb588c: imul rax, r14
    rax = v10601;

    // 0x141bb5890: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3372;

    // 0x141bb589a: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7164;

    // 0x141bb58a4: mov r9, qword ptr [rbp - 0x168]
    r9 = v3320;

    // 0x141bb58bb: mov rbx, qword ptr [rbp - 0x30]
    rbx = v8656;

    // 0x141bb58bf: imul rsi, rbx
    rsi = v10641;

    // 0x141bb58d6: mov r15, qword ptr [rbp - 0x18]
    r15 = v7836;

    // 0x141bb58de: add rsi, rdi
    rsi = v10673;

    // 0x141bb58fb: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v7233;

    // 0x141bb5902: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7671;

    // 0x141bb591e: add rsi, rdi
    rsi = v10715;

    // 0x141bb5921: mov r8, qword ptr [rbp - 0x88]
    r8 = v7812;

    // 0x141bb5928: sub r8, rsi
    r8 = t192;

    // 0x141bb5935: add rdi, r8
    rdi = t193;

    // 0x141bb5938: mov r8, qword ptr [rbp - 0x38]
    r8 = v7741;

    // 0x141bb5940: mov r10, qword ptr [rbp - 0x58]
    r10 = v8132;

    // 0x141bb5944: or r8, r10
    r8 = v10775;

    // 0x141bb594b: add rdx, rcx
    rdx = v10707;

    // 0x141bb5956: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7960;

    // 0x141bb5960: sub rcx, rdi
    rcx = v10809;

    // 0x141bb5963: mov rdx, rcx
    rdx = v10817;

    // 0x141bb597a: add rsi, rdi
    rsi = v10841;

    // 0x141bb598a: add rdx, rcx
    rdx = v10859;

    // 0x141bb599f: imul rcx, r14
    rcx = v10886;

    // 0x141bb59b1: imul rsi, rbx
    rsi = v10894;

    // 0x141bb59c9: sub rcx, rdi
    rcx = v10900;

    // 0x141bb59d3: sub rcx, rdx
    rcx = v10922;

    // 0x141bb59ee: add rax, rdi
    rax = v10964;

    // 0x141bb59f1: add rax, rdx
    rax = v10972;

    // 0x141bb59f4: add rax, r8
    rax = v10980;

    // 0x141bb5a0e: pop rbp
    rbp = v2057;

    // 0x14278ffb9: mov rbp, rsp
    rbp = v11027;

    // 0x14278ffc3: mov r9, qword ptr [r12 + 0xa8]
    r9 = v10375;

    // 0x14278ffef: mov rcx, rsi
    rcx = v11055;

    // 0x142790018: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v10867;

    // 0x1427900a8: mov rcx, qword ptr [r12 + 0x50]
    rcx = v10362;

    // 0x1427900b7: mov r14, rcx
    r14 = v11302;

    // 0x1427900ba: mov r15, rcx
    r15 = v11302;

    // 0x1427900bd: xor r14, rbx
    r14 = t194;

    // 0x1427900c0: imul r14, rbx
    r14 = t195;

    // 0x1427900c4: mov rcx, r14
    rcx = v11317;

    // 0x1427900c7: shr rcx, 0x3c
    rcx = t196;

    // 0x1427900cb: mov r11, r14
    r11 = v11317;

    // 0x1427900ce: shr r11, 0x20
    r11 = t197;

    // 0x1427900d2: shr r11, cl
    r11 = t198;

    // 0x1427900e2: xor r11, r14
    r11 = t199;

    // 0x1427900e5: imul r11, rbx
    r11 = t200;

    // 0x1427900f3: mov r14, r15
    r14 = v11308;

    // 0x1427900f6: xor r14, rbx
    r14 = t201;

    // 0x1427900f9: imul r14, rbx
    r14 = t202;

    // 0x1427900fd: mov rcx, r14
    rcx = v11378;

    // 0x142790100: shr rcx, 0x3c
    rcx = t203;

    // 0x142790104: mov rax, r14
    rax = v11378;

    // 0x142790107: shr rax, 0x20
    rax = t204;

    // 0x14279010b: shr rax, cl
    rax = t205;

    // 0x14279010e: xor rax, r14
    rax = t206;

    // 0x142790111: imul rax, rbx
    rax = t207;

    // 0x142790115: xor r11, rax
    r11 = t208;

    // 0x142790118: mov r9, rax
    r9 = v11414;

    // 0x142790125: xor rbx, r11
    rbx = t209;

    // 0x142790132: mov r14, r15
    r14 = v11308;

    // 0x142790135: mov rax, r15
    rax = v11308;

    // 0x14279013c: xor r14, r11
    r14 = t210;

    // 0x14279013f: imul r14, r11
    r14 = t211;

    // 0x142790143: mov rcx, r14
    rcx = v11460;

    // 0x142790146: shr rcx, 0x3c
    rcx = t212;

    // 0x14279014a: mov r15, r14
    r15 = v11460;

    // 0x14279014d: shr r15, 0x20
    r15 = t213;

    // 0x142790151: shr r15, cl
    r15 = t214;

    // 0x142790154: xor r15, r14
    r15 = t215;

    // 0x142790157: imul r15, r11
    r15 = t216;

    // 0x14279015b: xor r15, r9
    r15 = t217;

    // 0x14279016c: xor rcx, r15
    rcx = t218;

    // 0x142790172: or rcx, rbx
    rcx = t219;

    // 0x142790175: sete r11b
    r11 = t220;

    // 0x142790187: xor rax, r15
    rax = t221;

    // 0x14279018a: imul rax, r15
    rax = t222;

    // 0x14279018e: mov rcx, rax
    rcx = v11559;

    // 0x142790191: shr rcx, 0x3c
    rcx = t223;

    // 0x142790195: mov r14, rax
    r14 = v11559;

    // 0x142790198: shr r14, 0x20
    r14 = t224;

    // 0x14279019c: shr r14, cl
    r14 = t225;

    // 0x14279019f: xor r14, rax
    r14 = t226;

    // 0x1427901a2: imul r14, r15
    r14 = t227;

    // 0x1427901a6: xor r14, r9
    r14 = t228;

    // 0x1427901bb: sete cl
    rcx = t229;

    // 0x1427901c1: mov r15d, r11d
    r15 = t230;

    // 0x1427901c4: and r15d, ecx
    r15 = t231;

    // 0x1427901c7: mov r11, r15
    r11 = v11631;

    // 0x1427901ca: imul r11, r10
    r11 = t232;

    // 0x1427901ce: mov r10, qword ptr [rbp - 0x30]
    r10 = v11049;

    // 0x1427901d8: lea rcx, [rdi + rdx]
    rcx = v11146;

    // 0x1427901dc: sub r10, rdi
    r10 = v11654;

    // 0x1427901ec: add rdx, r11
    rdx = t233;

    // 0x1427901f9: mov r9, r13
    r9 = v11153;

    // 0x14279020c: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x14279023b: mov rax, qword ptr [rbp - 0x40]
    rax = v11260;

    // 0x142790243: add r8, r10
    r8 = v11761;

    // 0x142790251: mov rax, qword ptr [r12]
    rax = v10323;

    // 0x14279025c: mov rax, qword ptr [r12 + 8]
    rax = v10336;

    // 0x142790265: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x14279026d: mov rax, qword ptr [r12 + 0xf0]
    rax = v10401;

    // 0x14279027c: mov rax, qword ptr [r12 + 0x100]
    rax = v10414;

    // 0x14279028b: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x142790297: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1427902a3: mov rax, qword ptr [r12 + 0x168]
    rax = v10246;

    // 0x1427902b2: mov rax, qword ptr [r12 + 0x160]
    rax = v10238;

    // 0x1427902c1: mov rax, qword ptr [r12 + 0x170]
    rax = v10297;

    // 0x1427902d0: mov rax, qword ptr [r12 + 0x178]
    rax = v10558;

    // 0x1427902df: mov rax, qword ptr [r12 + 0x180]
    rax = v10571;

    // 0x1427902ee: mov rax, qword ptr [r12 + 0x198]
    rax = v10788;

    // 0x142790306: mov r8, qword ptr [rbp - 0x28]
    r8 = v11055;

    // 0x142790331: mov rdx, r12
    rdx = v12004;

    // 0x142790337: mov rdi, qword ptr [rbp - 0x88]
    rdi = v11186;

    // 0x142790357: mov r10, qword ptr [rbp - 0x10]
    r10 = v11085;

    // 0x14279036a: mov rcx, r12
    rcx = v12004;

    // 0x142790398: mov rcx, r12
    rcx = v12004;

    // 0x1427903c6: mov rcx, r12
    rcx = v12004;

    // 0x1427903d0: mov r14, rdi
    r14 = v12016;

    // 0x1427903ed: mov r8, rsi
    r8 = v12259;

    // 0x1427903fa: mov rdi, r10
    rdi = v12230;

    // 0x1427903fd: xor rdi, rdx
    rdi = v12268;

    // 0x142790404: mov rcx, rdi
    rcx = v12279;

    // 0x14279040b: mov rsi, rdi
    rsi = v12279;

    // 0x142790418: mov r11, r8
    r11 = v12308;

    // 0x142790433: mov rdi, r10
    rdi = v12230;

    // 0x142790436: xor rdi, rax
    rdi = v12339;

    // 0x14279043d: mov rcx, rdi
    rcx = v12350;

    // 0x142790444: mov rdx, rdi
    rdx = v12350;

    // 0x14279046f: mov r8, r10
    r8 = v12230;

    // 0x142790472: xor r8, rdi
    r8 = v12407;

    // 0x142790479: mov rcx, r8
    rcx = v12418;

    // 0x142790480: mov rsi, r8
    rsi = v12418;

    // 0x14279049e: mov r8, r10
    r8 = v12230;

    // 0x1427904a1: mov rbx, r10
    rbx = v12230;

    // 0x1427904ab: xor r8, rdi
    r8 = v12465;

    // 0x1427904b2: mov rcx, r8
    rcx = v12489;

    // 0x1427904b9: mov r10, r8
    r10 = v12489;

    // 0x1427904e7: mov rdi, r12
    rdi = v12004;

    // 0x14279050b: mov r8, rbx
    r8 = v12469;

    // 0x14279050e: xor r8, rsi
    r8 = v12595;

    // 0x142790515: mov rcx, r8
    rcx = v12606;

    // 0x14279051c: mov r10, r8
    r10 = v12606;

    // 0x142790552: mov rbx, r13
    rbx = v11814;

    // 0x142790555: mov rdi, r13
    rdi = v11814;

    // 0x142790558: xor rdi, rsi
    rdi = t234;

    // 0x14279055b: imul rdi, rsi
    rdi = t235;

    // 0x14279055f: mov rcx, rdi
    rcx = v12696;

    // 0x142790562: shr rcx, 0x3c
    rcx = t236;

    // 0x142790566: mov rax, rdi
    rax = v12696;

    // 0x142790569: shr rax, 0x20
    rax = t237;

    // 0x14279056d: shr rax, cl
    rax = t238;

    // 0x14279057a: mov r10, r13
    r10 = v11814;

    // 0x14279057d: xor r10, r8
    r10 = t239;

    // 0x142790580: imul r10, r8
    r10 = t240;

    // 0x142790584: mov rcx, r10
    rcx = v12736;

    // 0x142790587: shr rcx, 0x3c
    rcx = t241;

    // 0x14279058b: mov r11, r10
    r11 = v12736;

    // 0x14279058e: shr r11, 0x20
    r11 = t242;

    // 0x142790592: shr r11, cl
    r11 = t243;

    // 0x142790595: xor rax, rdi
    rax = t244;

    // 0x142790598: imul rax, rsi
    rax = t245;

    // 0x14279059c: xor r11, r10
    r11 = t246;

    // 0x14279059f: imul r11, r8
    r11 = t247;

    // 0x1427905a6: mov r13, r9
    r13 = v11692;

    // 0x1427905b6: sub r12, rdx
    r12 = v12798;

    // 0x1427905cb: xor r11, rax
    r11 = t248;

    // 0x1427905d8: xor rcx, r11
    rcx = t249;

    // 0x1427905e2: sete r10b
    r10 = t250;

    // 0x1427905f4: mov rdi, rbx
    rdi = v12685;

    // 0x1427905f7: xor rdi, rsi
    rdi = t251;

    // 0x1427905fa: imul rdi, rsi
    rdi = t252;

    // 0x1427905fe: mov rcx, rdi
    rcx = v12877;

    // 0x142790601: shr rcx, 0x3c
    rcx = t253;

    // 0x142790605: mov r8, rdi
    r8 = v12877;

    // 0x142790608: shr r8, 0x20
    r8 = t254;

    // 0x14279060c: shr r8, cl
    r8 = t255;

    // 0x14279060f: xor r8, rdi
    r8 = t256;

    // 0x142790612: imul r8, rsi
    r8 = t257;

    // 0x142790616: xor r8, rax
    r8 = t258;

    // 0x142790623: xor rcx, r8
    rcx = t259;

    // 0x14279062d: sete r11b
    r11 = t260;

    // 0x14279063f: mov rdi, rbx
    rdi = v12685;

    // 0x142790646: xor rdi, rsi
    rdi = t261;

    // 0x142790649: imul rdi, rsi
    rdi = t262;

    // 0x14279064d: mov rcx, rdi
    rcx = v12972;

    // 0x142790650: shr rcx, 0x3c
    rcx = t263;

    // 0x142790654: mov r8, rdi
    r8 = v12972;

    // 0x142790657: shr r8, 0x20
    r8 = t264;

    // 0x14279065b: shr r8, cl
    r8 = t265;

    // 0x14279065e: xor r8, rdi
    r8 = t266;

    // 0x142790661: imul r8, rsi
    r8 = t267;

    // 0x142790665: xor r8, rax
    r8 = t268;

    // 0x142790672: xor rcx, r8
    rcx = t269;

    // 0x14279067c: sete r9b
    r9 = t270;

    // 0x14279068e: xor rbx, rsi
    rbx = t271;

    // 0x142790691: imul rbx, rsi
    rbx = t272;

    // 0x142790695: mov rcx, rbx
    rcx = v13054;

    // 0x142790698: shr rcx, 0x3c
    rcx = t273;

    // 0x14279069c: mov r8, rbx
    r8 = v13054;

    // 0x14279069f: shr r8, 0x20
    r8 = t274;

    // 0x1427906a3: shr r8, cl
    r8 = t275;

    // 0x1427906a6: xor r8, rbx
    r8 = t276;

    // 0x1427906a9: imul r8, rsi
    r8 = t277;

    // 0x1427906ad: xor r8, rax
    r8 = t278;

    // 0x1427906b0: mov rax, qword ptr [rbp - 0xa0]
    rax = v11788;

    // 0x1427906b7: add rax, rdx
    rax = v13101;

    // 0x1427906c1: add rdx, r12
    rdx = v12829;

    // 0x1427906c4: sub r8, rdx
    r8 = v13094;

    // 0x1427906c7: mov rsi, rdx
    rsi = v13122;

    // 0x1427906d4: add rdi, r8
    rdi = t279;

    // 0x1427906d7: mov eax, r11d
    rax = t280;

    // 0x1427906da: and al, r10b
    rax = t281;

    // 0x1427906dd: and al, r9b
    rax = t282;

    // 0x1427906e0: movzx eax, al
    rax = t283;

    // 0x1427906f8: mov r14, qword ptr [rbp - 0x50]
    r14 = v11308;

    // 0x1427906fc: mov r8, r14
    r8 = v13195;

    // 0x1427906ff: xor r8, rdx
    r8 = t284;

    // 0x142790702: imul r8, rdx
    r8 = t285;

    // 0x142790706: mov rcx, r8
    rcx = v13206;

    // 0x142790709: shr rcx, 0x3c
    rcx = t286;

    // 0x14279070d: mov r10, r8
    r10 = v13206;

    // 0x142790710: shr r10, 0x20
    r10 = t287;

    // 0x142790714: shr r10, cl
    r10 = t288;

    // 0x142790721: sub rax, rsi
    rax = v13235;

    // 0x142790724: sub rax, rdi
    rax = v13237;

    // 0x142790727: xor r10, r8
    r10 = t289;

    // 0x14279072a: imul r10, rdx
    r10 = t290;

    // 0x14279072e: xor r10, qword ptr [rbp - 0x20]
    r10 = t291;

    // 0x142790739: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11260;

    // 0x14279074f: mov rcx, r10
    rcx = v13264;

    // 0x142790752: sub rcx, rsi
    rcx = v13319;

    // 0x142790755: sub rcx, rdi
    rcx = v13321;

    // 0x142790758: sub rcx, rax
    rcx = v13329;

    // 0x142790765: add rdx, rcx
    rdx = t292;

    // 0x142790772: mov r9, r14
    r9 = v13195;

    // 0x142790775: xor r9, r8
    r9 = t293;

    // 0x142790778: imul r9, r8
    r9 = t294;

    // 0x14279077c: mov rcx, r9
    rcx = v13366;

    // 0x14279077f: shr rcx, 0x3c
    rcx = t295;

    // 0x142790783: mov r10, r9
    r10 = v13366;

    // 0x142790786: shr r10, 0x20
    r10 = t296;

    // 0x14279078a: shr r10, cl
    r10 = t297;

    // 0x14279078d: xor r10, r9
    r10 = t298;

    // 0x14279079a: mov rbx, r14
    rbx = v13195;

    // 0x14279079d: xor rbx, r11
    rbx = t299;

    // 0x1427907a0: imul rbx, r11
    rbx = t300;

    // 0x1427907a4: mov rcx, rbx
    rcx = v13413;

    // 0x1427907a7: shr rcx, 0x3c
    rcx = t301;

    // 0x1427907ab: mov r9, rbx
    r9 = v13413;

    // 0x1427907ae: shr r9, 0x20
    r9 = t302;

    // 0x1427907b2: shr r9, cl
    r9 = t303;

    // 0x1427907b5: imul r10, r8
    r10 = t304;

    // 0x1427907b9: xor r9, rbx
    r9 = t305;

    // 0x1427907bc: imul r9, r11
    r9 = t306;

    // 0x1427907c0: xor r10, r9
    r10 = t307;

    // 0x1427907cd: mov r11, r14
    r11 = v13195;

    // 0x1427907d0: xor r11, r8
    r11 = t308;

    // 0x1427907d3: imul r11, r8
    r11 = t309;

    // 0x1427907d7: mov rcx, r11
    rcx = v13475;

    // 0x1427907da: shr rcx, 0x3c
    rcx = t310;

    // 0x1427907de: mov rbx, r11
    rbx = v13475;

    // 0x1427907e1: shr rbx, 0x20
    rbx = t311;

    // 0x1427907e5: shr rbx, cl
    rbx = t312;

    // 0x1427907f2: xor rcx, r10
    rcx = t313;

    // 0x1427907f5: xor rbx, r11
    rbx = t314;

    // 0x1427907f8: imul rbx, r8
    rbx = t315;

    // 0x1427907fc: xor rbx, r9
    rbx = t316;

    // 0x142790809: xor r8, rbx
    r8 = t317;

    // 0x14279080c: or r8, rcx
    r8 = t318;

    // 0x142790819: mov r11, r14
    r11 = v13195;

    // 0x14279081c: xor r11, r10
    r11 = t319;

    // 0x14279081f: imul r11, r10
    r11 = t320;

    // 0x142790823: mov rcx, r11
    rcx = v13558;

    // 0x142790826: shr rcx, 0x3c
    rcx = t321;

    // 0x14279082a: mov rbx, r11
    rbx = v13558;

    // 0x14279082d: shr rbx, 0x20
    rbx = t322;

    // 0x142790831: shr rbx, cl
    rbx = t323;

    // 0x142790834: xor rbx, r11
    rbx = t324;

    // 0x142790837: imul rbx, r10
    rbx = t325;

    // 0x14279083b: xor rbx, r9
    rbx = t326;

    // 0x142790848: xor rcx, rbx
    rcx = t327;

    // 0x142790854: mov r13, qword ptr [rbp - 0x40]
    r13 = v11260;

    // 0x142790865: or rcx, r8
    rcx = t328;

    // 0x142790868: sete bl
    rbx = t329;

    // 0x142790878: mov r10, r14
    r10 = v13195;

    // 0x14279087b: xor r10, r8
    r10 = t330;

    // 0x14279087e: imul r10, r8
    r10 = t331;

    // 0x142790882: mov rcx, r10
    rcx = v13685;

    // 0x142790885: shr rcx, 0x3c
    rcx = t332;

    // 0x142790889: mov r11, r10
    r11 = v13685;

    // 0x14279088c: shr r11, 0x20
    r11 = t333;

    // 0x142790890: shr r11, cl
    r11 = t334;

    // 0x142790893: xor r11, r10
    r11 = t335;

    // 0x142790896: imul r11, r8
    r11 = t336;

    // 0x14279089a: xor r11, r9
    r11 = t337;

    // 0x1427908a4: mov rcx, r11
    rcx = v13725;

    // 0x1427908a7: sub rcx, rsi
    rcx = v13743;

    // 0x1427908aa: sub rcx, rdi
    rcx = v13745;

    // 0x1427908ad: sub rcx, rax
    rcx = v13753;

    // 0x1427908b0: sub rcx, rdx
    rcx = v13761;

    // 0x1427908bd: add rsi, rcx
    rsi = t338;

    // 0x1427908c0: add r12, qword ptr [rbp - 0xa8]
    r12 = v13103;

    // 0x1427908c7: add r12, rdi
    r12 = v13787;

    // 0x1427908ca: add r12, rax
    r12 = v13795;

    // 0x1427908cd: add r12, rdx
    r12 = v13803;

    // 0x1427908d0: mov eax, ebx
    rax = t339;

    // 0x1427908ed: add r12, rsi
    r12 = v13846;

    // 0x1427908f7: mov r14, qword ptr [rbp - 0x10]
    r14 = v13171;

    // 0x1427908fb: or r14, qword ptr [rbp - 0x48]
    r14 = v12816;

    // 0x142790911: mov rcx, qword ptr [rbp - 0x18]
    rcx = v11801;

    // 0x142790915: imul rdx, rcx
    rdx = t340;

    // 0x14279092f: add r13, rdx
    r13 = v13899;

    // 0x142790936: imul rsi, rcx
    rsi = t341;

    // 0x14279093a: mov r12, qword ptr [rbp - 0x78]
    r12 = v12685;

    // 0x14279093e: mov eax, r12d
    rax = t342;

    // 0x142790941: and eax, 0x2cab21
    rax = t343;

    // 0x142790946: add eax, eax
    rax = t344;

    // 0x14279094d: lea r15d, [r12 + rdx]
    r15 = t345;

    // 0x142790956: and r15d, edi
    r15 = t346;

    // 0x142790959: neg eax
    rax = t347;

    // 0x14279095b: lea r8d, [r12 + rax]
    r8 = t348;

    // 0x14279095f: add r8d, 0x22cab21
    r8 = t349;

    // 0x142790966: and r8d, edi
    r8 = t350;

    // 0x142790969: mov r10, r12
    r10 = v13931;

    // 0x14279096c: shr r10, 0x1a
    r10 = t351;

    // 0x142790970: mov r9, r12
    r9 = v13931;

    // 0x142790973: shr r9, 0x19
    r9 = t352;

    // 0x142790977: and r9d, 0xdaf203
    r9 = t353;

    // 0x142790984: setb r11b
    r11 = t354;

    // 0x14279098d: seta bl
    rbx = t355;

    // 0x142790990: add r10d, r11d
    r10 = t356;

    // 0x142790998: lea r15d, [r10 + rax]
    r15 = t357;

    // 0x14279099c: mov edx, r15d
    rdx = t357;

    // 0x14279099f: and edx, edi
    rdx = t358;

    // 0x1427909a1: sub r15d, r9d
    r15 = t359;

    // 0x1427909a4: sub r15d, ebx
    r15 = t360;

    // 0x1427909a7: and edi, r15d
    rdi = t361;

    // 0x1427909aa: shl r15, 0x1a
    r15 = t362;

    // 0x1427909ae: or r8, r15
    r8 = t363;

    // 0x1427909b1: mov r15, r12
    r15 = v13931;

    // 0x1427909b4: shr r15, 0x34
    r15 = t364;

    // 0x1427909b8: shr r12, 0x33
    r12 = t365;

    // 0x1427909bc: and r12d, 0xb18
    r12 = t366;

    // 0x1427909c7: setb cl
    rcx = t367;

    // 0x1427909d3: sete al
    rax = t368;

    // 0x1427909d6: and eax, r11d
    rax = t369;

    // 0x1427909d9: or eax, ecx
    rax = t370;

    // 0x1427909dd: add r9d, ebx
    r9 = t371;

    // 0x1427909e0: sete cl
    rcx = t372;

    // 0x1427909e3: and ecx, ebx
    rcx = t373;

    // 0x1427909e9: seta bl
    rbx = t374;

    // 0x1427909ec: or ebx, ecx
    rbx = t375;

    // 0x1427909ee: or ebx, r12d
    rbx = t376;

    // 0x1427909f1: add eax, r15d
    rax = t377;

    // 0x1427909f4: sub eax, ebx
    rax = t378;

    // 0x142790a00: and r9, r8
    r9 = t379;

    // 0x142790a03: add eax, 0xd8c
    rax = t380;

    // 0x142790a08: shl rax, 0x34
    rax = t381;

    // 0x142790a0c: or r9, rax
    r9 = t382;

    // 0x142790a19: imul rdi, qword ptr [rbp - 0x18]
    rdi = t383;

    // 0x142790a1e: add rsi, r9
    rsi = t384;

    // 0x142790a21: add rsi, r14
    rsi = v14309;

    // 0x142790a24: add rdi, r14
    rdi = v14305;

    // 0x142790a27: mov r12, qword ptr [rbp - 0x80]
    r12 = v13302;

    // 0x142790a2f: add r13, rsi
    r13 = v13915;

    // 0x142790a32: sub rdi, rsi
    rdi = v14325;

    // 0x142790a35: mov rcx, qword ptr [rbp - 0x20]
    rcx = v13629;

    // 0x142790a39: or rcx, qword ptr [rbp - 0x90]
    rcx = v13822;

    // 0x142790a44: mov r8, rcx
    r8 = v14357;

    // 0x142790a47: add rdi, r13
    rdi = v14339;

    // 0x142790a4a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v11308;

    // 0x142790a4e: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v12230;

    // 0x142790a55: sub rcx, rsi
    rcx = v14378;

    // 0x142790a58: mov r10, qword ptr [rbp - 0x10]
    r10 = v13875;

    // 0x142790a5c: mov rdx, r10
    rdx = v14390;

    // 0x142790a5f: or rdx, r12
    rdx = v14333;

    // 0x142790a62: mov rax, r8
    rax = v14368;

    // 0x142790a65: mov r11, r8
    r11 = v14368;

    // 0x142790a68: or rax, rdx
    rax = v14394;

    // 0x142790a73: add rcx, rsi
    rcx = v14380;

    // 0x142790a76: mov rbx, qword ptr [rbp - 0x78]
    rbx = v12685;

    // 0x142790a7a: mov r8, qword ptr [rbp - 0xf0]
    r8 = v12160;

    // 0x142790a81: sub rbx, r8
    rbx = v14435;

    // 0x142790a84: mov rsi, r10
    rsi = v14390;

    // 0x142790a87: mov rax, r10
    rax = v14390;

    // 0x142790a8e: add r8, rsi
    r8 = v14451;

    // 0x142790a91: sub rbx, rsi
    rbx = v14439;

    // 0x142790a94: sub r9, r8
    r9 = v14296;

    // 0x142790a9b: add r8, r9
    r8 = v14479;

    // 0x142790a9e: sub rbx, r9
    rbx = v14463;

    // 0x142790aa5: add rbx, r8
    rbx = v14483;

    // 0x142790aa8: mov r13, rbx
    r13 = v14503;

    // 0x142790aab: mov r9, qword ptr [rbp - 0x30]
    r9 = v11049;

    // 0x142790ac1: add rsi, qword ptr [rbp - 0x28]
    rsi = v11055;

    // 0x142790ae1: add rdx, r8
    rdx = v14535;

    // 0x142790ae8: mov rbx, r11
    rbx = v14403;

    // 0x142790aeb: add rdx, rsi
    rdx = v14525;

    // 0x142790afc: mov r14, qword ptr [rbp - 0x100]
    r14 = v11816;

    // 0x142790b07: mov r9, rax
    r9 = v14449;

    // 0x142790b20: add r8, r10
    r8 = v14573;

    // 0x142790b35: add r11, r10
    r11 = v14601;

    // 0x142790b57: add r10, r9
    r10 = v14626;

    // 0x142790b5a: add rsi, r9
    rsi = v14620;

    // 0x142790b5d: mov rax, r12
    rax = v14333;

    // 0x142790b64: add r8, r10
    r8 = v14658;

    // 0x142790b67: sub rsi, r10
    rsi = v14648;

    // 0x142790b72: add rsi, r8
    rsi = v14662;

    // 0x142790b75: mov r14, qword ptr [rbp - 0xb0]
    r14 = v13021;

    // 0x142790b7c: or r14, qword ptr [rbp - 0xc8]
    r14 = t385;

    // 0x142790b83: mov r10, qword ptr [rbp - 0x118]
    r10 = v11829;

    // 0x142790b8a: mov r11, qword ptr [rbp - 0x108]
    r11 = v11933;

    // 0x142790b91: sub r10, r11
    r10 = t386;

    // 0x142790bab: or r14, qword ptr [rbp - 0xc0]
    r14 = t387;

    // 0x142790bb2: mov r14, qword ptr [rbp - 0xe8]
    r14 = v12308;

    // 0x142790bb9: mov r15, qword ptr [rbp - 0xe0]
    r15 = v12564;

    // 0x142790bc8: mov r14, qword ptr [rbp - 0x98]
    r14 = v13854;

    // 0x142790bcf: mov r12, qword ptr [rbp - 0xd8]
    r12 = v10321;

    // 0x142790bfc: setne cl
    rcx = t388;

    // 0x142790bff: or cl, r9b
    rcx = t389;

    // 0x142790c02: and cl, r8b
    rcx = t390;

    // 0x142790c05: mov r13, rbx
    r13 = v14557;

    // 0x142790c08: or r13, rax
    r13 = v14656;

    // 0x142790c0b: movzx ecx, cl
    rcx = t391;

    // 0x142790c0e: or r13, rcx
    r13 = v14874;

    // 0x142790c11: imul r13, r10
    r13 = t392;

    // 0x142790c15: add r13, r11
    r13 = t393;

    // 0x142790c18: mov rax, qword ptr [rbp - 0x58]
    rax = v11842;

    // 0x142790c1c: mov rdx, qword ptr [rbp - 0x120]
    rdx = v12022;

    // 0x142790c23: sub rax, rdx
    rax = v14895;

    // 0x142790c26: mov rcx, qword ptr [rbp - 0x48]
    rcx = v14405;

    // 0x142790c2e: add rax, rdx
    rax = v14897;

    // 0x142790c35: mov rax, qword ptr [rbp - 0x60]
    rax = v11855;

    // 0x142790c39: mov rdx, qword ptr [rbp - 0x110]
    rdx = v12092;

    // 0x142790c40: sub rax, rdx
    rax = v14932;

    // 0x142790c47: add rax, rdx
    rax = v14934;

    // 0x142790c58: mov rax, qword ptr [rbp - 0x128]
    rax = v11881;

    // 0x142790c5f: mov rcx, rax
    rcx = v14969;

    // 0x142790c70: mov r15, rax
    r15 = v14969;

    // 0x142790c76: mov rdi, rax
    rdi = v14981;

    // 0x142790c79: add rdx, rcx
    rdx = v14973;

    // 0x142790c7c: mov rbx, qword ptr [rbp - 0x130]
    rbx = v11868;

    // 0x142790c87: add r9, rdx
    r9 = v14988;

    // 0x142790c8a: mov al, byte ptr [rbp - 3]
    rax = t394;

    // 0x142790c8d: and al, byte ptr [rbp - 2]
    rax = t395;

    // 0x142790c90: and al, byte ptr [rbp - 4]
    rax = t396;

    // 0x142790c93: movzx r8d, al
    r8 = t397;

    // 0x142790c97: or r8d, dword ptr [rbp - 0x38]
    r8 = t398;

    // 0x142790ca2: mov rsi, r8
    rsi = v15038;

    // 0x142790cb3: mov rax, r8
    rax = v15047;

    // 0x142790cb9: mov r11, rax
    r11 = v15055;

    // 0x142790cca: add rdx, rax
    rdx = v15064;

    // 0x142790cd5: add rcx, rdx
    rcx = v15068;

    // 0x142790cd8: add r11, rdi
    r11 = v14986;

    // 0x142790ce8: mov rax, r15
    rax = v14979;

    // 0x142790cfc: mov rdi, rax
    rdi = v15118;

    // 0x142790cff: add rdx, r14
    rdx = v15112;

    // 0x142790d06: add r9, rdx
    r9 = v15125;

    // 0x142790d17: mov rax, r8
    rax = v15047;

    // 0x142790d1d: mov r8, rax
    r8 = v15153;

    // 0x142790d20: add rdx, r10
    rdx = v15145;

    // 0x142790d27: add rsi, rdx
    rsi = v15160;

    // 0x142790d2a: mov r10, qword ptr [rbp - 0x38]
    r10 = v12789;

    // 0x142790d2e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v11260;

    // 0x142790d35: add rdi, rax
    rdi = v15153;

    // 0x142790d4b: add r11, rdi
    r11 = v15222;

    // 0x142790d51: mov eax, dword ptr [rbp - 0x68]
    rax = t399;

    // 0x142790d54: and al, byte ptr [rbp - 0x6c]
    rax = t400;

    // 0x142790d57: mov r14d, dword ptr [rbp - 0x64]
    r14 = t401;

    // 0x142790d5b: or r14b, al
    r14 = t402;

    // 0x142790d5e: movzx r13d, r14b
    r13 = t403;

    // 0x142790d6f: mov rax, r15
    rax = v14979;

    // 0x142790d83: add rdx, r14
    rdx = v15277;

    // 0x142790d8a: add rbx, rdx
    rbx = v15288;

    // 0x142790d8d: add rax, r8
    rax = v15158;

    // 0x142790d93: mov rdx, qword ptr [rbp - 0x58]
    rdx = v14913;

    // 0x142790d9f: sub rax, rdi
    rax = v15308;

    // 0x142790da2: sbb rbx, r9
    rbx = v15316;

    // 0x142790da5: mov rdx, qword ptr [rbp - 0x60]
    rdx = v14948;

    // 0x142790db9: add rax, r11
    rax = v15226;

    // 0x142790dcf: mov rax, qword ptr [rbp - 0x158]
    rax = v11230;

    // 0x142790dd6: or rax, qword ptr [rbp - 0x28]
    rax = v15412;

    // 0x142790dda: mov rcx, qword ptr [rbp - 0x50]
    rcx = v11308;

    // 0x142790dde: mov rdx, qword ptr [rbp - 0x138]
    rdx = v11894;

    // 0x142790de5: sub rdx, rcx
    rdx = t404;

    // 0x142790de8: mov r9, qword ptr [rbp - 0x18]
    r9 = v14557;

    // 0x142790dec: or rax, r9
    rax = v15414;

    // 0x142790def: imul rax, rdx
    rax = v15425;

    // 0x142790df3: add rax, rcx
    rax = t405;

    // 0x142790dfe: or r13, r10
    r13 = v15184;

    // 0x142790e01: mov r8, qword ptr [rbp - 0x140]
    r8 = v11907;

    // 0x142790e08: mov rax, r8
    rax = v15472;

    // 0x142790e2a: mov rdi, qword ptr [rbp - 0x148]
    rdi = v11920;

    // 0x142790e39: add rsi, rdx
    rsi = v15489;

    // 0x142790e3c: add rsi, rcx
    rsi = v15482;

    // 0x142790e3f: add rax, r8
    rax = v15472;

    // 0x142790e5f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v14764;

    // 0x142790e63: sub rax, rcx
    rax = v15557;

    // 0x142790e6a: add rax, rcx
    rax = v15559;

    // 0x142790e83: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v11788;

    // 0x142790e9a: add rcx, qword ptr [rbp - 0xf8]
    rcx = t406;

    // 0x142790ea6: add rdx, qword ptr [rbp - 0xd0]
    rdx = t407;

    // 0x142790ead: sub rdx, rcx
    rdx = v15633;

    // 0x142790eb0: mov rsi, rdx
    rsi = v15641;

    // 0x142790ebd: add rdx, rsi
    rdx = t408;

    // 0x142790ec8: add rcx, rax
    rcx = v15594;

    // 0x142790ed8: add rax, rdx
    rax = v15675;

    // 0x142790eed: mov rsi, qword ptr [rbp - 0x150]
    rsi = v11710;

    // 0x142790f10: mov rdx, qword ptr [rbp - 0x10]
    rdx = v13875;

    // 0x142790f30: add rcx, rdx
    rcx = v15747;

    // 0x142790f38: sub rdx, rcx
    rdx = v15743;

    // 0x142790f45: add rdx, rdi
    rdx = v15769;

    // 0x142790f53: add rax, rsi
    rax = v15704;

    // 0x142790f56: add rax, rcx
    rax = v15791;

    // 0x142790f59: add rax, rdx
    rax = v15799;

    // 0x142790f77: pop rbp
    rbp = v11022;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v15683;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v15714;

    // 0x14038d65a: mov rsp, r12
    rsp = v14779;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t409;
    zmm0 = t410;
    zmm0 = t411;
    zmm0 = t412;
    zmm0 = t413;
    zmm0 = t414;
    zmm0 = t415;

    // 0x14038d691: mov r12, rsp
    r12 = v16650;

    // 0x14278ffb9: mov rbp, rsp
    rbp = v16742;

    // 0x14278ffef: mov rcx, rsi
    rcx = v16770;

    // 0x142790018: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v16703;

    // 0x142790054: imul rdi, rax
    rdi = v16916;

    // 0x1427900b7: mov r14, rcx
    r14 = v17017;

    // 0x1427900ba: mov r15, rcx
    r15 = v17017;

    // 0x1427900bd: xor r14, rbx
    r14 = v17019;

    // 0x1427900c4: mov rcx, r14
    rcx = v17032;

    // 0x1427900cb: mov r11, r14
    r11 = v17032;

    // 0x1427900f3: mov r14, r15
    r14 = v17023;

    // 0x1427900f6: xor r14, rbx
    r14 = v17082;

    // 0x1427900fd: mov rcx, r14
    rcx = v17093;

    // 0x142790104: mov rax, r14
    rax = v17093;

    // 0x14279010b: shr rax, cl
    rax = v17108;

    // 0x142790118: mov r9, rax
    r9 = v17129;

    // 0x142790132: mov r14, r15
    r14 = v17023;

    // 0x142790135: mov rax, r15
    rax = v17023;

    // 0x14279013c: xor r14, r11
    r14 = v17151;

    // 0x142790143: mov rcx, r14
    rcx = v17175;

    // 0x14279014a: mov r15, r14
    r15 = v17175;

    // 0x142790172: or rcx, rbx
    rcx = v17144;

    // 0x142790187: xor rax, r15
    rax = v17265;

    // 0x14279018e: mov rcx, rax
    rcx = v17274;

    // 0x142790195: mov r14, rax
    r14 = v17274;

    // 0x1427901c7: mov r11, r15
    r11 = v17344;

    // 0x1427901ca: imul r11, r10
    r11 = v17063;

    // 0x1427901ce: mov r10, qword ptr [rbp - 0x30]
    r10 = v16764;

    // 0x1427901f9: mov r9, r13
    r9 = v16868;

    // 0x14279023b: mov rax, qword ptr [rbp - 0x40]
    rax = v16975;

    // 0x142790243: add r8, r10
    r8 = v17464;

    // 0x142790251: mov rax, qword ptr [r12]
    rax = v16682;

    // 0x14279025c: mov rax, qword ptr [r12 + 8]
    rax = v14370;

    // 0x14279027c: mov rax, qword ptr [r12 + 0x100]
    rax = v14887;

    // 0x1427902c1: mov rax, qword ptr [r12 + 0x170]
    rax = v15446;

    // 0x142790306: mov r8, qword ptr [rbp - 0x28]
    r8 = v16770;

    // 0x142790331: mov rdx, r12
    rdx = v17717;

    // 0x142790337: mov rdi, qword ptr [rbp - 0x88]
    rdi = v16901;

    // 0x14279033e: imul rdx, rdi
    rdx = v17721;

    // 0x142790342: mov rcx, qword ptr [rdx + rcx]
    rcx = v17478;

    // 0x142790357: mov r10, qword ptr [rbp - 0x10]
    r10 = v16800;

    // 0x14279036a: mov rcx, r12
    rcx = v17717;

    // 0x142790370: imul rcx, rdi
    rcx = v17793;

    // 0x142790374: mov rcx, qword ptr [rcx + rdx]
    rcx = v17478;

    // 0x142790398: mov rcx, r12
    rcx = v17717;

    // 0x14279039e: imul rcx, rdi
    rcx = v17861;

    // 0x1427903a2: mov rax, qword ptr [rcx + rdx]
    rax = v17478;

    // 0x1427903c6: mov rcx, r12
    rcx = v17717;

    // 0x1427903cc: imul rcx, rdi
    rcx = v17929;

    // 0x1427903d0: mov r14, rdi
    r14 = v17729;

    // 0x1427903d3: mov r10, qword ptr [rcx + rax]
    r10 = v17478;

    // 0x1427903ed: mov r8, rsi
    r8 = v17972;

    // 0x1427903fa: mov rdi, r10
    rdi = v17943;

    // 0x142790404: mov rcx, rdi
    rcx = v17992;

    // 0x14279040b: mov rsi, rdi
    rsi = v17992;

    // 0x142790418: mov r11, r8
    r11 = v18021;

    // 0x142790433: mov rdi, r10
    rdi = v17943;

    // 0x14279043d: mov rcx, rdi
    rcx = v18063;

    // 0x142790444: mov rdx, rdi
    rdx = v18063;

    // 0x14279046f: mov r8, r10
    r8 = v17943;

    // 0x142790479: mov rcx, r8
    rcx = v18131;

    // 0x142790480: mov rsi, r8
    rsi = v18131;

    // 0x142790487: shr rsi, cl
    rsi = v18146;

    // 0x14279049e: mov r8, r10
    r8 = v17943;

    // 0x1427904a1: mov rbx, r10
    rbx = v17943;

    // 0x1427904b2: mov rcx, r8
    rcx = v18202;

    // 0x1427904b9: mov r10, r8
    r10 = v18202;

    // 0x1427904e7: mov rdi, r12
    rdi = v17717;

    // 0x1427904ed: imul rdi, r14
    rdi = v18269;

    // 0x14279050b: mov r8, rbx
    r8 = v18182;

    // 0x142790515: mov rcx, r8
    rcx = v18319;

    // 0x14279051c: mov r10, r8
    r10 = v18319;

    // 0x142790552: mov rbx, r13
    rbx = v17527;

    // 0x142790555: mov rdi, r13
    rdi = v17527;

    // 0x142790558: xor rdi, rsi
    rdi = v18396;

    // 0x14279055f: mov rcx, rdi
    rcx = v18409;

    // 0x142790566: mov rax, rdi
    rax = v18409;

    // 0x14279057a: mov r10, r13
    r10 = v17527;

    // 0x14279057d: xor r10, r8
    r10 = v18438;

    // 0x142790584: mov rcx, r10
    rcx = v18449;

    // 0x14279058b: mov r11, r10
    r11 = v18449;

    // 0x1427905a6: mov r13, r9
    r13 = v17405;

    // 0x1427905b6: sub r12, rdx
    r12 = v18511;

    // 0x1427905c7: imul r12, rcx
    r12 = v18521;

    // 0x1427905f4: mov rdi, rbx
    rdi = v18398;

    // 0x1427905f7: xor rdi, rsi
    rdi = v18579;

    // 0x1427905fe: mov rcx, rdi
    rcx = v18590;

    // 0x142790605: mov r8, rdi
    r8 = v18590;

    // 0x14279063f: mov rdi, rbx
    rdi = v18398;

    // 0x142790646: xor rdi, rsi
    rdi = v18663;

    // 0x14279064d: mov rcx, rdi
    rcx = v18685;

    // 0x142790654: mov r8, rdi
    r8 = v18685;

    // 0x14279068e: xor rbx, rsi
    rbx = v18758;

    // 0x142790695: mov rcx, rbx
    rcx = v18767;

    // 0x14279069c: mov r8, rbx
    r8 = v18767;

    // 0x1427906b0: mov rax, qword ptr [rbp - 0xa0]
    rax = v17501;

    // 0x1427906b7: add rax, rdx
    rax = v18814;

    // 0x1427906c1: add rdx, r12
    rdx = v18542;

    // 0x1427906c7: mov rsi, rdx
    rsi = v18835;

    // 0x1427906f8: mov r14, qword ptr [rbp - 0x50]
    r14 = v17023;

    // 0x1427906fc: mov r8, r14
    r8 = v18905;

    // 0x1427906ff: xor r8, rdx
    r8 = v18903;

    // 0x142790706: mov rcx, r8
    rcx = v18916;

    // 0x14279070d: mov r10, r8
    r10 = v18916;

    // 0x142790724: sub rax, rdi
    rax = v18947;

    // 0x142790739: mov rcx, qword ptr [rbp - 0x40]
    rcx = v16975;

    // 0x14279074f: mov rcx, r10
    rcx = v18974;

    // 0x142790755: sub rcx, rdi
    rcx = v19031;

    // 0x142790758: sub rcx, rax
    rcx = v19039;

    // 0x142790772: mov r9, r14
    r9 = v18905;

    // 0x142790775: xor r9, r8
    r9 = v19065;

    // 0x14279077c: mov rcx, r9
    rcx = v19076;

    // 0x142790783: mov r10, r9
    r10 = v19076;

    // 0x14279079a: mov rbx, r14
    rbx = v18905;

    // 0x14279079d: xor rbx, r11
    rbx = v19112;

    // 0x1427907a4: mov rcx, rbx
    rcx = v19123;

    // 0x1427907ab: mov r9, rbx
    r9 = v19123;

    // 0x1427907cd: mov r11, r14
    r11 = v18905;

    // 0x1427907d0: xor r11, r8
    r11 = v19174;

    // 0x1427907d7: mov rcx, r11
    rcx = v19185;

    // 0x1427907de: mov rbx, r11
    rbx = v19185;

    // 0x142790819: mov r11, r14
    r11 = v18905;

    // 0x14279081c: xor r11, r10
    r11 = v19257;

    // 0x142790823: mov rcx, r11
    rcx = v19268;

    // 0x14279082a: mov rbx, r11
    rbx = v19268;

    // 0x142790854: mov r13, qword ptr [rbp - 0x40]
    r13 = v16975;

    // 0x142790878: mov r10, r14
    r10 = v18905;

    // 0x14279087b: xor r10, r8
    r10 = v19384;

    // 0x142790882: mov rcx, r10
    rcx = v19395;

    // 0x142790889: mov r11, r10
    r11 = v19395;

    // 0x1427908a4: mov rcx, r11
    rcx = v19435;

    // 0x1427908aa: sub rcx, rdi
    rcx = v19455;

    // 0x1427908ad: sub rcx, rax
    rcx = v19463;

    // 0x1427908b0: sub rcx, rdx
    rcx = v19471;

    // 0x1427908c7: add r12, rdi
    r12 = v19497;

    // 0x1427908ca: add r12, rax
    r12 = v19505;

    // 0x1427908cd: add r12, rdx
    r12 = v19513;

    // 0x1427908ed: add r12, rsi
    r12 = v19555;

    // 0x1427908f7: mov r14, qword ptr [rbp - 0x10]
    r14 = v18881;

    // 0x1427908fb: or r14, qword ptr [rbp - 0x48]
    r14 = v18529;

    // 0x142790911: mov rcx, qword ptr [rbp - 0x18]
    rcx = v17514;

    // 0x142790915: imul rdx, rcx
    rdx = t416;

    // 0x142790919: imul r14, rcx
    r14 = v19606;

    // 0x14279092b: imul r13, r14
    r13 = t417;

    // 0x14279092f: add r13, rdx
    r13 = t418;

    // 0x142790932: imul r14, rax
    r14 = t419;

    // 0x142790936: imul rsi, rcx
    rsi = t420;

    // 0x14279093a: mov r12, qword ptr [rbp - 0x78]
    r12 = v18398;

    // 0x142790969: mov r10, r12
    r10 = v19640;

    // 0x142790970: mov r9, r12
    r9 = v19640;

    // 0x1427909b1: mov r15, r12
    r15 = v19640;

    // 0x142790a19: imul rdi, qword ptr [rbp - 0x18]
    rdi = t421;

    // 0x142790a1e: add rsi, r9
    rsi = t422;

    // 0x142790a21: add rsi, r14
    rsi = t423;

    // 0x142790a24: add rdi, r14
    rdi = t424;

    // 0x142790a27: mov r12, qword ptr [rbp - 0x80]
    r12 = v19012;

    // 0x142790a2f: add r13, rsi
    r13 = v19624;

    // 0x142790a32: sub rdi, rsi
    rdi = v20008;

    // 0x142790a35: mov rcx, qword ptr [rbp - 0x20]
    rcx = v19339;

    // 0x142790a39: or rcx, qword ptr [rbp - 0x90]
    rcx = v19531;

    // 0x142790a44: mov r8, rcx
    r8 = v20040;

    // 0x142790a47: add rdi, r13
    rdi = v20022;

    // 0x142790a4a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v17023;

    // 0x142790a4e: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v17943;

    // 0x142790a58: mov r10, qword ptr [rbp - 0x10]
    r10 = v19584;

    // 0x142790a5c: mov rdx, r10
    rdx = v20073;

    // 0x142790a5f: or rdx, r12
    rdx = v20075;

    // 0x142790a62: mov rax, r8
    rax = v20051;

    // 0x142790a65: mov r11, r8
    r11 = v20051;

    // 0x142790a68: or rax, rdx
    rax = v20077;

    // 0x142790a6f: imul rcx, rax
    rcx = v20065;

    // 0x142790a76: mov rbx, qword ptr [rbp - 0x78]
    rbx = v18398;

    // 0x142790a7a: mov r8, qword ptr [rbp - 0xf0]
    r8 = v17873;

    // 0x142790a84: mov rsi, r10
    rsi = v20073;

    // 0x142790a87: mov rax, r10
    rax = v20073;

    // 0x142790a8a: imul rsi, rbx
    rsi = v20122;

    // 0x142790a94: sub r9, r8
    r9 = v19979;

    // 0x142790a9b: add r8, r9
    r8 = v20162;

    // 0x142790a9e: sub rbx, r9
    rbx = v20146;

    // 0x142790aa5: add rbx, r8
    rbx = v20166;

    // 0x142790aa8: mov r13, rbx
    r13 = v20186;

    // 0x142790aab: mov r9, qword ptr [rbp - 0x30]
    r9 = v16764;

    // 0x142790aaf: imul rdx, r9
    rdx = v20196;

    // 0x142790ae8: mov rbx, r11
    rbx = v20086;

    // 0x142790aeb: add rdx, rsi
    rdx = v20208;

    // 0x142790afc: mov r14, qword ptr [rbp - 0x100]
    r14 = v17529;

    // 0x142790b07: mov r9, rax
    r9 = v20132;

    // 0x142790b20: add r8, r10
    r8 = v20256;

    // 0x142790b35: add r11, r10
    r11 = v20284;

    // 0x142790b57: add r10, r9
    r10 = v20309;

    // 0x142790b5a: add rsi, r9
    rsi = v20303;

    // 0x142790b5d: mov rax, r12
    rax = v20016;

    // 0x142790b64: add r8, r10
    r8 = v20341;

    // 0x142790b67: sub rsi, r10
    rsi = v20331;

    // 0x142790b72: add rsi, r8
    rsi = v20345;

    // 0x142790b75: mov r14, qword ptr [rbp - 0xb0]
    r14 = v18734;

    // 0x142790b83: mov r10, qword ptr [rbp - 0x118]
    r10 = v17542;

    // 0x142790b8a: mov r11, qword ptr [rbp - 0x108]
    r11 = v17646;

    // 0x142790b91: sub r10, r11
    r10 = v20393;

    // 0x142790bb2: mov r14, qword ptr [rbp - 0xe8]
    r14 = v18021;

    // 0x142790bb9: mov r15, qword ptr [rbp - 0xe0]
    r15 = v18277;

    // 0x142790bc0: mov r14, qword ptr [r15 + r14]
    r14 = v17478;

    // 0x142790bc8: mov r14, qword ptr [rbp - 0x98]
    r14 = v19563;

    // 0x142790bcf: mov r12, qword ptr [rbp - 0xd8]
    r12 = v16659;

    // 0x142790c05: mov r13, rbx
    r13 = v20240;

    // 0x142790c08: or r13, rax
    r13 = v20339;

    // 0x142790c0e: or r13, rcx
    r13 = v20555;

    // 0x142790c15: add r13, r11
    r13 = v20395;

    // 0x142790c18: mov rax, qword ptr [rbp - 0x58]
    rax = v17555;

    // 0x142790c1c: mov rdx, qword ptr [rbp - 0x120]
    rdx = v17735;

    // 0x142790c26: mov rcx, qword ptr [rbp - 0x48]
    rcx = v20088;

    // 0x142790c2a: imul rax, rcx
    rax = v20580;

    // 0x142790c35: mov rax, qword ptr [rbp - 0x60]
    rax = v17568;

    // 0x142790c39: mov rdx, qword ptr [rbp - 0x110]
    rdx = v17805;

    // 0x142790c43: imul rax, rcx
    rax = v20617;

    // 0x142790c58: mov rax, qword ptr [rbp - 0x128]
    rax = v17594;

    // 0x142790c5f: mov rcx, rax
    rcx = v20650;

    // 0x142790c70: mov r15, rax
    r15 = v20650;

    // 0x142790c76: mov rdi, rax
    rdi = v20662;

    // 0x142790c79: add rdx, rcx
    rdx = v20654;

    // 0x142790c7c: mov rbx, qword ptr [rbp - 0x130]
    rbx = v17581;

    // 0x142790c87: add r9, rdx
    r9 = v20669;

    // 0x142790ca2: mov rsi, r8
    rsi = v20716;

    // 0x142790cb3: mov rax, r8
    rax = v20725;

    // 0x142790cb9: mov r11, rax
    r11 = v20733;

    // 0x142790cca: add rdx, rax
    rdx = v20742;

    // 0x142790cd5: add rcx, rdx
    rcx = v20746;

    // 0x142790cd8: add r11, rdi
    r11 = v20667;

    // 0x142790ce8: mov rax, r15
    rax = v20660;

    // 0x142790cfc: mov rdi, rax
    rdi = v20796;

    // 0x142790cff: add rdx, r14
    rdx = v20790;

    // 0x142790d06: add r9, rdx
    r9 = v20803;

    // 0x142790d17: mov rax, r8
    rax = v20725;

    // 0x142790d1d: mov r8, rax
    r8 = v20831;

    // 0x142790d20: add rdx, r10
    rdx = v20823;

    // 0x142790d27: add rsi, rdx
    rsi = v20838;

    // 0x142790d2a: mov r10, qword ptr [rbp - 0x38]
    r10 = v18502;

    // 0x142790d2e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v16975;

    // 0x142790d35: add rdi, rax
    rdi = v20831;

    // 0x142790d4b: add r11, rdi
    r11 = v20900;

    // 0x142790d6f: mov rax, r15
    rax = v20660;

    // 0x142790d83: add rdx, r14
    rdx = v20951;

    // 0x142790d8a: add rbx, rdx
    rbx = v20962;

    // 0x142790d8d: add rax, r8
    rax = v20836;

    // 0x142790d93: mov rdx, qword ptr [rbp - 0x58]
    rdx = v20594;

    // 0x142790d9f: sub rax, rdi
    rax = v20982;

    // 0x142790da2: sbb rbx, r9
    rbx = v20990;

    // 0x142790da5: mov rdx, qword ptr [rbp - 0x60]
    rdx = v20629;

    // 0x142790db9: add rax, r11
    rax = v20904;

    // 0x142790dcf: mov rax, qword ptr [rbp - 0x158]
    rax = v16945;

    // 0x142790dd6: or rax, qword ptr [rbp - 0x28]
    rax = v21086;

    // 0x142790dda: mov rcx, qword ptr [rbp - 0x50]
    rcx = v17023;

    // 0x142790dde: mov rdx, qword ptr [rbp - 0x138]
    rdx = v17607;

    // 0x142790de5: sub rdx, rcx
    rdx = v21097;

    // 0x142790de8: mov r9, qword ptr [rbp - 0x18]
    r9 = v20240;

    // 0x142790dec: or rax, r9
    rax = v21088;

    // 0x142790def: imul rax, rdx
    rax = v21099;

    // 0x142790df3: add rax, rcx
    rax = v21116;

    // 0x142790dfe: or r13, r10
    r13 = v20862;

    // 0x142790e01: mov r8, qword ptr [rbp - 0x140]
    r8 = v17620;

    // 0x142790e08: mov rax, r8
    rax = v21146;

    // 0x142790e2a: mov rdi, qword ptr [rbp - 0x148]
    rdi = v17633;

    // 0x142790e39: add rsi, rdx
    rsi = v21163;

    // 0x142790e3c: add rsi, rcx
    rsi = v21156;

    // 0x142790e3f: add rax, r8
    rax = v21146;

    // 0x142790e5f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v20447;

    // 0x142790e6a: add rax, rcx
    rax = v21233;

    // 0x142790e83: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v17501;

    // 0x142790ead: sub rdx, rcx
    rdx = v21307;

    // 0x142790eb0: mov rsi, rdx
    rsi = v21315;

    // 0x142790ec8: add rcx, rax
    rcx = v21268;

    // 0x142790ed8: add rax, rdx
    rax = v21349;

    // 0x142790eed: mov rsi, qword ptr [rbp - 0x150]
    rsi = v17423;

    // 0x142790f10: mov rdx, qword ptr [rbp - 0x10]
    rdx = v19584;

    // 0x142790f14: imul rax, rdx
    rax = v21407;

    // 0x142790f22: imul rdx, rcx
    rdx = v21415;

    // 0x142790f38: sub rdx, rcx
    rdx = v21417;

    // 0x142790f56: add rax, rcx
    rax = v21465;

    // 0x142790f59: add rax, rdx
    rax = v21473;

    // 0x142790f77: pop rbp
    rbp = v15841;

    // 0x14045e8a8: mov rsp, r12
    rsp = v20462;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v20053;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10349;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v20110;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v20194;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10388;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v20376;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v20568;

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
    rbx = v20998;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v21027;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v21120;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14045e8b8: ret
    rsp = 0x7fff001ff140;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t425;
    *(uint8_t*)0x7fff001fee4e = t426;
    *(uint8_t*)0x7fff001fee4d = t427;
    *(uint8_t*)0x7fff001fee4c = t428;
    *(uint8_t*)0x7fff001fee4b = t429;
    *(uint8_t*)0x7fff001fee4a = t430;
    *(uint8_t*)0x7fff001fee49 = t431;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t432;
    *(uint8_t*)0x7fff001fee76 = t433;
    *(uint8_t*)0x7fff001fee75 = t434;
    *(uint8_t*)0x7fff001fee74 = t435;
    *(uint8_t*)0x7fff001fee73 = t436;
    *(uint8_t*)0x7fff001fee72 = t437;
    *(uint8_t*)0x7fff001fee71 = t438;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t439;
    *(uint8_t*)0x7fff001fee96 = t440;
    *(uint8_t*)0x7fff001fee95 = t441;
    *(uint8_t*)0x7fff001fee94 = t442;
    *(uint8_t*)0x7fff001fee93 = t443;
    *(uint8_t*)0x7fff001fee92 = t444;
    *(uint8_t*)0x7fff001fee91 = t445;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t446;
    *(uint8_t*)0x7fff001feece = t447;
    *(uint8_t*)0x7fff001feecd = t448;
    *(uint8_t*)0x7fff001feecc = t449;
    *(uint8_t*)0x7fff001feecb = t450;
    *(uint8_t*)0x7fff001feeca = t451;
    *(uint8_t*)0x7fff001feec9 = t452;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t453;
    *(uint8_t*)0x7fff001fee26 = t454;
    *(uint8_t*)0x7fff001fee25 = t455;
    *(uint8_t*)0x7fff001fee24 = t456;
    *(uint8_t*)0x7fff001fee23 = t457;
    *(uint8_t*)0x7fff001fee22 = t458;
    *(uint8_t*)0x7fff001fee21 = t459;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t460;
    *(uint8_t*)0x7fff001fef2e = t461;
    *(uint8_t*)0x7fff001fef2d = t462;
    *(uint8_t*)0x7fff001fef2c = t463;
    *(uint8_t*)0x7fff001fef2b = t464;
    *(uint8_t*)0x7fff001fef2a = t465;
    *(uint8_t*)0x7fff001fef29 = t466;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t467;
    *(uint8_t*)0x7fff001fef3e = t468;
    *(uint8_t*)0x7fff001fef3d = t469;
    *(uint8_t*)0x7fff001fef3c = t470;
    *(uint8_t*)0x7fff001fef3b = t471;
    *(uint8_t*)0x7fff001fef3a = t472;
    *(uint8_t*)0x7fff001fef39 = t473;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t474;
    *(uint8_t*)0x7fff001fef46 = t475;
    *(uint8_t*)0x7fff001fef45 = t476;
    *(uint8_t*)0x7fff001fef44 = t477;
    *(uint8_t*)0x7fff001fef43 = t478;
    *(uint8_t*)0x7fff001fef42 = t479;
    *(uint8_t*)0x7fff001fef41 = t480;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t481;
    *(uint8_t*)0x7fff001fef66 = t482;
    *(uint8_t*)0x7fff001fef65 = t483;
    *(uint8_t*)0x7fff001fef64 = t484;
    *(uint8_t*)0x7fff001fef63 = t485;
    *(uint8_t*)0x7fff001fef62 = t486;
    *(uint8_t*)0x7fff001fef61 = t487;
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
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t488;
    *(uint8_t*)0x7fff001fef96 = t489;
    *(uint8_t*)0x7fff001fef95 = t490;
    *(uint8_t*)0x7fff001fef94 = t491;
    *(uint8_t*)0x7fff001fef93 = t492;
    *(uint8_t*)0x7fff001fef92 = t493;
    *(uint8_t*)0x7fff001fef91 = t494;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t495;
    *(uint8_t*)0x7fff001fef9e = t496;
    *(uint8_t*)0x7fff001fef9d = t497;
    *(uint8_t*)0x7fff001fef9c = t498;
    *(uint8_t*)0x7fff001fef9b = t499;
    *(uint8_t*)0x7fff001fef9a = t500;
    *(uint8_t*)0x7fff001fef99 = t501;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t502;
    *(uint8_t*)0x7fff001fefb6 = t503;
    *(uint8_t*)0x7fff001fefb5 = t504;
    *(uint8_t*)0x7fff001fefb4 = t505;
    *(uint8_t*)0x7fff001fefb3 = t506;
    *(uint8_t*)0x7fff001fefb2 = t507;
    *(uint8_t*)0x7fff001fefb1 = t508;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140416b13: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f5006: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f5017: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141bb3ed8: push rbp
    *(uint8_t*)0x7fff001fee37 = t481;
    *(uint8_t*)0x7fff001fee36 = t482;
    *(uint8_t*)0x7fff001fee35 = t483;
    *(uint8_t*)0x7fff001fee34 = t484;
    *(uint8_t*)0x7fff001fee33 = t485;
    *(uint8_t*)0x7fff001fee32 = t486;
    *(uint8_t*)0x7fff001fee31 = t487;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141bb3ef0: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t509;
    *(uint8_t*)0x7fff001fecde = t510;
    *(uint8_t*)0x7fff001fecdd = t511;
    *(uint8_t*)0x7fff001fecdc = t512;
    *(uint8_t*)0x7fff001fecdb = t513;
    *(uint8_t*)0x7fff001fecda = t514;
    *(uint8_t*)0x7fff001fecd9 = t515;
    *(uint64_t*)0x7fff001fecd8 = v2794;

    // 0x141bb3f01: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = t516;
    *(uint8_t*)0x7fff001fed3e = t517;
    *(uint8_t*)0x7fff001fed3d = t518;
    *(uint8_t*)0x7fff001fed3c = t519;
    *(uint8_t*)0x7fff001fed3b = t520;
    *(uint8_t*)0x7fff001fed3a = t521;
    *(uint8_t*)0x7fff001fed39 = t522;
    *(uint64_t*)0x7fff001fed38 = v2792;

    // 0x141bb3f1a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6bbb1b90bb111413;

    // 0x141bb3f2d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6bbb1b90bb111414;

    // 0x141bb3f33: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2861;

    // 0x141bb3f48: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x87;
    *(uint8_t*)0x7fff001fec26 = 0xfa;
    *(uint8_t*)0x7fff001fec25 = 0x2;
    *(uint8_t*)0x7fff001fec24 = 0xcc;
    *(uint8_t*)0x7fff001fec23 = 0x8b;
    *(uint8_t*)0x7fff001fec22 = 0x32;
    *(uint8_t*)0x7fff001fec21 = 0x20;
    *(uint64_t*)0x7fff001fec20 = v2880;

    // 0x141bb3f5f: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v2900;

    // 0x141bb3f72: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v2923;

    // 0x141bb3f86: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2828;

    // 0x141bb3f8d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t523;
    *(uint8_t*)0x7fff001fee16 = t524;
    *(uint8_t*)0x7fff001fee15 = t525;
    *(uint8_t*)0x7fff001fee14 = t526;
    *(uint8_t*)0x7fff001fee13 = t527;
    *(uint8_t*)0x7fff001fee12 = t528;
    *(uint8_t*)0x7fff001fee11 = t529;
    *(uint64_t*)0x7fff001fee10 = v2964;

    // 0x141bb3fa3: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v2993;

    // 0x141bb3fdf: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t530;
    *(uint8_t*)0x7fff001fed76 = t531;
    *(uint8_t*)0x7fff001fed75 = t532;
    *(uint8_t*)0x7fff001fed74 = t533;
    *(uint8_t*)0x7fff001fed73 = t534;
    *(uint8_t*)0x7fff001fed72 = t535;
    *(uint8_t*)0x7fff001fed71 = t536;
    *(uint64_t*)0x7fff001fed70 = v3052;

    // 0x141bb4026: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3135;

    // 0x141bb4037: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3155;

    // 0x141bb4046: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3174;

    // 0x141bb404a: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v3176;

    // 0x141bb405c: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t537;
    *(uint8_t*)0x7fff001fed1e = t538;
    *(uint8_t*)0x7fff001fed1d = t539;
    *(uint8_t*)0x7fff001fed1c = t540;
    *(uint8_t*)0x7fff001fed1b = t541;
    *(uint8_t*)0x7fff001fed1a = t542;
    *(uint8_t*)0x7fff001fed19 = t543;
    *(uint64_t*)0x7fff001fed18 = v3208;

    // 0x141bb4078: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v3245;

    // 0x141bb4092: mov dword ptr [rbp - 0x12c], edx
    *(uint32_t*)0x7fff001fed04 = 0x1;

    // 0x141bb40c1: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x7d;
    *(uint8_t*)0x7fff001fecce = 0x1;
    *(uint8_t*)0x7fff001feccd = 0xd0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0xb4;
    *(uint8_t*)0x7fff001fecca = 0xda;
    *(uint8_t*)0x7fff001fecc9 = 0xd2;
    *(uint64_t*)0x7fff001fecc8 = v3320;

    // 0x141bb40cd: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t544;
    *(uint8_t*)0x7fff001fec66 = t545;
    *(uint8_t*)0x7fff001fec65 = t546;
    *(uint8_t*)0x7fff001fec64 = t547;
    *(uint8_t*)0x7fff001fec63 = t548;
    *(uint8_t*)0x7fff001fec62 = t549;
    *(uint8_t*)0x7fff001fec61 = t550;
    *(uint64_t*)0x7fff001fec60 = v3333;

    // 0x141bb40d9: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t551;
    *(uint8_t*)0x7fff001fed46 = t552;
    *(uint8_t*)0x7fff001fed45 = t553;
    *(uint8_t*)0x7fff001fed44 = t554;
    *(uint8_t*)0x7fff001fed43 = t555;
    *(uint8_t*)0x7fff001fed42 = t556;
    *(uint8_t*)0x7fff001fed41 = t557;
    *(uint64_t*)0x7fff001fed40 = v3346;

    // 0x141bb40e8: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = t558;
    *(uint8_t*)0x7fff001fec4e = t559;
    *(uint8_t*)0x7fff001fec4d = t560;
    *(uint8_t*)0x7fff001fec4c = t561;
    *(uint8_t*)0x7fff001fec4b = t562;
    *(uint8_t*)0x7fff001fec4a = t563;
    *(uint8_t*)0x7fff001fec49 = t564;
    *(uint64_t*)0x7fff001fec48 = v3359;

    // 0x141bb40f7: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3372;

    // 0x141bb4106: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t565;
    *(uint8_t*)0x7fff001fed26 = t566;
    *(uint8_t*)0x7fff001fed25 = t567;
    *(uint8_t*)0x7fff001fed24 = t568;
    *(uint8_t*)0x7fff001fed23 = t569;
    *(uint8_t*)0x7fff001fed22 = t570;
    *(uint8_t*)0x7fff001fed21 = t571;
    *(uint64_t*)0x7fff001fed20 = v3385;

    // 0x141bb4115: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t572;
    *(uint8_t*)0x7fff001fed66 = t573;
    *(uint8_t*)0x7fff001fed65 = t574;
    *(uint8_t*)0x7fff001fed64 = t575;
    *(uint8_t*)0x7fff001fed63 = t576;
    *(uint8_t*)0x7fff001fed62 = t577;
    *(uint8_t*)0x7fff001fed61 = t578;
    *(uint64_t*)0x7fff001fed60 = v3398;

    // 0x141bb4124: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3411;

    // 0x141bb4133: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3424;

    // 0x141bb4142: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = t579;
    *(uint8_t*)0x7fff001fec06 = t580;
    *(uint8_t*)0x7fff001fec05 = t581;
    *(uint8_t*)0x7fff001fec04 = t582;
    *(uint8_t*)0x7fff001fec03 = t583;
    *(uint8_t*)0x7fff001fec02 = t584;
    *(uint8_t*)0x7fff001fec01 = t585;
    *(uint64_t*)0x7fff001fec00 = v3437;

    // 0x141bb4151: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v3450;

    // 0x141bb4160: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v3463;

    // 0x141bb4167: movdqu xmmword ptr [rax + r15], xmm0
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x141bb4177: mov qword ptr [rbp - 0xc8], r13
    *(uint64_t*)0x7fff001fed68 = v3234;

    // 0x141bb418d: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v3533;

    // 0x141bb4199: mov dword ptr [rbp - 0x130], ecx
    *(uint32_t*)0x7fff001fed00 = 0x1;

    // 0x141bb41e1: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v3638;

    // 0x141bb41ed: mov dword ptr [rbp - 0x128], edx
    *(uint32_t*)0x7fff001fed08 = 0x1;

    // 0x141bb4219: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3691;

    // 0x141bb4230: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v3731;

    // 0x141bb424a: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v3758;

    // 0x141bb4272: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3800;

    // 0x141bb42f2: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3956;

    // 0x141bb430b: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v3012;

    // 0x141bb4337: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v3939;

    // 0x141bb434d: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4071;

    // 0x141bb435a: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v4089;

    // 0x141bb43a5: mov qword ptr [rbp - 0x1b8], rsi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4180;

    // 0x141bb43b2: mov dword ptr [rbp - 0x124], ecx
    *(uint32_t*)0x7fff001fed0c = 0x1;

    // 0x141bb4408: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4265;

    // 0x141bb441d: mov r8d, ecx
    *(bytes<0>*)<sym> = t586;

    // 0x141bb4420: and r8d, ebx
    *(bytes<0>*)<sym> = t587;

    // 0x141bb4423: lea r10d, [r9 + rcx]
    *(bytes<0>*)<sym> = t586;

    // 0x141bb4427: and r10d, ebx
    *(bytes<0>*)<sym> = t588;

    // 0x141bb4438: mov qword ptr [rbp - 0x208], r12
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x7f;
    *(uint8_t*)0x7fff001fec2c = 0xff;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x1f;
    *(uint8_t*)0x7fff001fec29 = 0xee;
    *(uint64_t*)0x7fff001fec28 = v2673;

    // 0x141bb443f: mov r12d, r15d
    *(bytes<0>*)<sym> = t589;

    // 0x141bb4442: and r12d, ebx
    *(bytes<0>*)<sym> = t590;

    // 0x141bb444d: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bb4456: add r15d, r14d
    *(bytes<0>*)<sym> = t589;

    // 0x141bb446e: and r8d, r13d
    *(bytes<0>*)<sym> = t591;

    // 0x141bb4471: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bb4478: test r14d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bb448b: movzx ecx, bl
    *(bytes<0>*)<sym> = t592;
    *(bytes<0>*)<sym> = t593;

    // 0x141bb4518: cmp r9, rcx
    *(bytes<0>*)<sym> = t594;

    // 0x141bb451e: mov dword ptr [rbp - 0x60], ebx
    *(uint32_t*)0x7fff001fedd0 = t595;

    // 0x141bb4528: mov qword ptr [rbp - 0x1f8], r8
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v4655;

    // 0x141bb453c: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t596;
    *(uint8_t*)0x7fff001fedae = t597;
    *(uint8_t*)0x7fff001fedad = t598;
    *(uint8_t*)0x7fff001fedac = t599;
    *(uint8_t*)0x7fff001fedab = t600;
    *(uint8_t*)0x7fff001fedaa = t601;
    *(uint8_t*)0x7fff001feda9 = t602;
    *(uint64_t*)0x7fff001feda8 = v4564;

    // 0x141bb456c: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t603;
    *(uint8_t*)0x7fff001fedb6 = t604;
    *(uint8_t*)0x7fff001fedb5 = t605;
    *(uint8_t*)0x7fff001fedb4 = t606;
    *(uint8_t*)0x7fff001fedb3 = t607;
    *(uint8_t*)0x7fff001fedb2 = t608;
    *(uint8_t*)0x7fff001fedb1 = t609;
    *(uint64_t*)0x7fff001fedb0 = v4620;

    // 0x141bb4580: cmp r14, rcx
    *(bytes<0>*)<sym> = t610;

    // 0x141bb4587: mov qword ptr [rbp - 0x150], r9
    *(uint64_t*)0x7fff001fece0 = v4783;

    // 0x141bb4595: mov qword ptr [rbp - 0x1f0], r8
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v4796;

    // 0x141bb45d8: cmp r14, rcx
    *(bytes<0>*)<sym> = t611;

    // 0x141bb45df: mov dword ptr [rbp - 0x5c], r8d
    *(uint8_t*)0x7fff001fedd4 = t612;
    *(uint32_t*)0x7fff001fedd4 = t613;

    // 0x141bb45ed: mov qword ptr [rbp - 0x1e0], r13
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v4897;

    // 0x141bb45fa: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t614;
    *(uint8_t*)0x7fff001fed96 = t615;
    *(uint8_t*)0x7fff001fed95 = t616;
    *(uint8_t*)0x7fff001fed94 = t617;
    *(uint8_t*)0x7fff001fed93 = t618;
    *(uint8_t*)0x7fff001fed92 = t619;
    *(uint8_t*)0x7fff001fed91 = t620;
    *(uint64_t*)0x7fff001fed90 = v4917;

    // 0x141bb46bd: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bb46c5: mov dword ptr [rbp - 0xa8], ecx
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x141bb46f7: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v5094;

    // 0x141bb470a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bb4712: mov dword ptr [rbp - 0x98], ecx
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x141bb4755: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bb4774: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v5355;

    // 0x141bb478c: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v5387;

    // 0x141bb47b6: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v5454;

    // 0x141bb483f: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5599;

    // 0x141bb4847: mov qword ptr [rbp - 0xe8], rbx
    *(uint64_t*)0x7fff001fed48 = v5344;

    // 0x141bb4874: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v5675;

    // 0x141bb4888: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v5003;

    // 0x141bb4944: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v5858;

    // 0x141bb4a0e: mov dword ptr [rdx + rcx], eax
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x141bb4b54: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v6584;

    // 0x141bb4b98: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v6654;

    // 0x141bb4bae: cmp eax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bb4bc7: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bb4c4c: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x20;
    *(uint8_t*)0x7fff001fec8e = 0x1b;
    *(uint8_t*)0x7fff001fec8d = 0xb6;
    *(uint8_t*)0x7fff001fec8c = 0x3f;
    *(uint8_t*)0x7fff001fec8b = 0x2b;
    *(uint8_t*)0x7fff001fec8a = 0xf2;
    *(uint8_t*)0x7fff001fec89 = 0x27;
    *(uint64_t*)0x7fff001fec88 = v6898;

    // 0x141bb4caf: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v7022;

    // 0x141bb4d19: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v7134;

    // 0x141bb4d2b: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v7164;

    // 0x141bb4d66: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v7233;

    // 0x141bb4e41: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v7472;

    // 0x141bb4e4f: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0xad;
    *(uint8_t*)0x7fff001fec9e = 0xbe;
    *(uint8_t*)0x7fff001fec9d = 0xff;
    *(uint8_t*)0x7fff001fec9c = 0xb9;
    *(uint8_t*)0x7fff001fec9b = 0xe5;
    *(uint8_t*)0x7fff001fec9a = 0xb9;
    *(uint8_t*)0x7fff001fec99 = 0xdd;
    *(uint64_t*)0x7fff001fec98 = v7498;

    // 0x141bb4e95: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x3e;
    *(uint8_t*)0x7fff001feca6 = 0x2e;
    *(uint8_t*)0x7fff001feca5 = 0x14;
    *(uint8_t*)0x7fff001feca4 = 0x11;
    *(uint8_t*)0x7fff001feca3 = 0xa;
    *(uint8_t*)0x7fff001feca2 = 0x21;
    *(uint8_t*)0x7fff001feca1 = 0xce;
    *(uint64_t*)0x7fff001feca0 = v7578;

    // 0x141bb4ea9: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7600;

    // 0x141bb4edc: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v7671;

    // 0x141bb4f06: mov edi, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = t613;

    // 0x141bb4f0b: and eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t621;

    // 0x141bb4f13: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7741;

    // 0x141bb4f4b: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t622;
    *(uint8_t*)0x7fff001fedae = t623;
    *(uint8_t*)0x7fff001fedad = t624;
    *(uint8_t*)0x7fff001fedac = t625;
    *(uint8_t*)0x7fff001fedab = t626;
    *(uint8_t*)0x7fff001fedaa = t627;
    *(uint8_t*)0x7fff001feda9 = t628;
    *(uint64_t*)0x7fff001feda8 = v7812;

    // 0x141bb4f5d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7836;

    // 0x141bb4f68: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = 0x3;
    *(uint8_t*)0x7fff001fecae = 0x7d;
    *(uint8_t*)0x7fff001fecad = 0x9a;
    *(uint8_t*)0x7fff001fecac = 0x10;
    *(uint8_t*)0x7fff001fecab = 0x94;
    *(uint8_t*)0x7fff001fecaa = 0x1c;
    *(uint8_t*)0x7fff001feca9 = 0x9e;
    *(uint64_t*)0x7fff001feca8 = v7707;

    // 0x141bb4fc7: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v7960;

    // 0x141bb5054: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v8132;

    // 0x141bb506b: cmp r11, rcx
    *(bytes<0>*)<sym> = t629;

    // 0x141bb5071: mov dword ptr [rbp - 0x80], eax
    *(uint32_t*)0x7fff001fedb0 = t630;

    // 0x141bb50b0: mov r8d, eax
    *(bytes<0>*)<sym> = t630;

    // 0x141bb50c5: cmp r14, rcx
    *(bytes<0>*)<sym> = t631;

    // 0x141bb50cb: mov dword ptr [rbp - 0x120], eax
    *(uint32_t*)0x7fff001fed10 = t632;

    // 0x141bb510a: cmp r15, rcx
    *(bytes<0>*)<sym> = t633;

    // 0x141bb5117: mov dword ptr [rbp - 0x11c], r11d
    *(uint8_t*)0x7fff001fed14 = t634;
    *(uint32_t*)0x7fff001fed14 = t635;

    // 0x141bb511e: mov ecx, eax
    *(bytes<0>*)<sym> = t632;

    // 0x141bb5120: and ecx, r11d
    *(bytes<0>*)<sym> = t636;

    // 0x141bb5199: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v8553;

    // 0x141bb5263: mov qword ptr [rbp - 0x1a0], r15
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v8399;

    // 0x141bb5271: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t637;
    *(uint8_t*)0x7fff001fedf6 = t638;
    *(uint8_t*)0x7fff001fedf5 = t639;
    *(uint8_t*)0x7fff001fedf4 = t640;
    *(uint8_t*)0x7fff001fedf3 = t641;
    *(uint8_t*)0x7fff001fedf2 = t642;
    *(uint8_t*)0x7fff001fedf1 = t643;
    *(uint64_t*)0x7fff001fedf0 = v8822;

    // 0x141bb528f: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v8656;

    // 0x141bb52ae: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t644;
    *(uint8_t*)0x7fff001fed46 = t645;
    *(uint8_t*)0x7fff001fed45 = t646;
    *(uint8_t*)0x7fff001fed44 = t647;
    *(uint8_t*)0x7fff001fed43 = t648;
    *(uint8_t*)0x7fff001fed42 = t649;
    *(uint8_t*)0x7fff001fed41 = t650;
    *(uint64_t*)0x7fff001fed40 = v8912;

    // 0x141bb52b8: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t651;
    *(uint8_t*)0x7fff001fed3e = t652;
    *(uint8_t*)0x7fff001fed3d = t653;
    *(uint8_t*)0x7fff001fed3c = t654;
    *(uint8_t*)0x7fff001fed3b = t655;
    *(uint8_t*)0x7fff001fed3a = t656;
    *(uint8_t*)0x7fff001fed39 = t657;
    *(uint64_t*)0x7fff001fed38 = v8931;

    // 0x141bb5314: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v9030;

    // 0x141bb5357: and edi, 0x7db124
    *(bytes<0>*)<sym> = t658;

    // 0x141bb5362: cmp rax, rsi
    *(bytes<0>*)<sym> = t659;

    // 0x141bb5369: or edi, r8d
    *(bytes<0>*)<sym> = t660;

    // 0x141bb536c: cmp rsi, rcx
    *(bytes<0>*)<sym> = t661;

    // 0x141bb536f: adc edx, 0
    *(bytes<0>*)<sym> = t662;

    // 0x141bb5372: sub edx, edi
    *(bytes<0>*)<sym> = t663;

    // 0x141bb5374: add edx, 0x13ed892
    *(bytes<0>*)<sym> = t664;

    // 0x141bb538f: mov qword ptr [rbp - 0xd8], r13
    *(uint64_t*)0x7fff001fed58 = v8901;

    // 0x141bb5399: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t665;
    *(uint8_t*)0x7fff001fed26 = t666;
    *(uint8_t*)0x7fff001fed25 = t667;
    *(uint8_t*)0x7fff001fed24 = t668;
    *(uint8_t*)0x7fff001fed23 = t669;
    *(uint8_t*)0x7fff001fed22 = t670;
    *(uint8_t*)0x7fff001fed21 = t671;
    *(uint64_t*)0x7fff001fed20 = v9219;

    // 0x141bb5421: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v9388;

    // 0x141bb5437: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t672;
    *(uint8_t*)0x7fff001fed1e = t673;
    *(uint8_t*)0x7fff001fed1d = t674;
    *(uint8_t*)0x7fff001fed1c = t675;
    *(uint8_t*)0x7fff001fed1b = t676;
    *(uint8_t*)0x7fff001fed1a = t677;
    *(uint8_t*)0x7fff001fed19 = t678;
    *(uint64_t*)0x7fff001fed18 = v9413;

    // 0x141bb5542: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v9675;

    // 0x141bb5550: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v9690;

    // 0x141bb5571: movdqu xmmword ptr [rcx + rsi], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x141bb5597: mov qword ptr [r9 + rsi], rcx
    *(uint8_t*)0x7fff001fecf7 = t679;
    *(uint8_t*)0x7fff001fecf6 = t680;
    *(uint8_t*)0x7fff001fecf5 = t681;
    *(uint8_t*)0x7fff001fecf4 = t682;
    *(uint8_t*)0x7fff001fecf3 = t683;
    *(uint8_t*)0x7fff001fecf2 = t684;
    *(uint8_t*)0x7fff001fecf1 = t685;
    *(uint64_t*)0x7fff001fecf0 = v9787;

    // 0x141bb5625: mov qword ptr [r10 + rdx], rbx
    *(uint64_t*)0x7fff001fecf0 = v9937;

    // 0x141bb564d: mov qword ptr [rdx + r10], rbx
    *(uint64_t*)0x7fff001fecb0 = v9986;

    // 0x141bb568f: and r14d, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = t686;

    // 0x141bb5693: mov r10d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t595;

    // 0x141bb56a8: mov ebx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t630;

    // 0x141bb56ad: mov edx, dword ptr [rbp - 0x11c]
    *(bytes<0>*)<sym> = t635;

    // 0x141bb5700: mov qword ptr [r10 + rbx], r14
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x40;
    *(uint8_t*)0x7fff001fecb2 = 0x4;
    *(uint8_t*)0x7fff001fecb1 = 0x5d;
    *(uint64_t*)0x7fff001fecb0 = v10193;

    // 0x141bb5776: mov qword ptr [r12], r11
    *(uint64_t*)0x7fff001fee40 = v10323;

    // 0x141bb577e: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t687;
    *(uint8_t*)0x7fff001fee4e = t688;
    *(uint8_t*)0x7fff001fee4d = t689;
    *(uint8_t*)0x7fff001fee4c = t690;
    *(uint8_t*)0x7fff001fee4b = t691;
    *(uint8_t*)0x7fff001fee4a = t692;
    *(uint8_t*)0x7fff001fee49 = t693;
    *(uint64_t*)0x7fff001fee48 = v10336;

    // 0x141bb578a: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t694;
    *(uint8_t*)0x7fff001fee76 = t695;
    *(uint8_t*)0x7fff001fee75 = t696;
    *(uint8_t*)0x7fff001fee74 = t697;
    *(uint8_t*)0x7fff001fee73 = t698;
    *(uint8_t*)0x7fff001fee72 = t699;
    *(uint8_t*)0x7fff001fee71 = t700;
    *(uint64_t*)0x7fff001fee70 = v10349;

    // 0x141bb5796: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t701;
    *(uint8_t*)0x7fff001fee96 = t702;
    *(uint8_t*)0x7fff001fee95 = t703;
    *(uint8_t*)0x7fff001fee94 = t704;
    *(uint8_t*)0x7fff001fee93 = t705;
    *(uint8_t*)0x7fff001fee92 = t706;
    *(uint8_t*)0x7fff001fee91 = t707;
    *(uint64_t*)0x7fff001fee90 = v10362;

    // 0x141bb579f: mov qword ptr [r12 + 0xa8], rcx
    *(uint64_t*)0x7fff001feee8 = v10375;

    // 0x141bb57ae: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t708;
    *(uint8_t*)0x7fff001fef2e = t709;
    *(uint8_t*)0x7fff001fef2d = t710;
    *(uint8_t*)0x7fff001fef2c = t711;
    *(uint8_t*)0x7fff001fef2b = t712;
    *(uint8_t*)0x7fff001fef2a = t713;
    *(uint8_t*)0x7fff001fef29 = t714;
    *(uint64_t*)0x7fff001fef28 = v10388;

    // 0x141bb57ba: mov qword ptr [r12 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v10401;

    // 0x141bb57c9: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t715;
    *(uint8_t*)0x7fff001fef46 = t716;
    *(uint8_t*)0x7fff001fef45 = t717;
    *(uint8_t*)0x7fff001fef44 = t718;
    *(uint8_t*)0x7fff001fef43 = t719;
    *(uint8_t*)0x7fff001fef42 = t720;
    *(uint8_t*)0x7fff001fef41 = t721;
    *(uint64_t*)0x7fff001fef40 = v10414;

    // 0x141bb57d1: mov qword ptr [r12 + 0x168], rsi
    *(uint64_t*)0x7fff001fefa8 = v10246;

    // 0x141bb57d9: mov qword ptr [r12 + 0x160], r9
    *(uint64_t*)0x7fff001fefa0 = v10238;

    // 0x141bb5807: movzx eax, sil
    *(bytes<0>*)<sym> = t722;
    *(bytes<0>*)<sym> = t723;

    // 0x141bb5844: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t724;
    *(uint8_t*)0x7fff001fefb6 = t725;
    *(uint8_t*)0x7fff001fefb5 = t726;
    *(uint8_t*)0x7fff001fefb4 = t727;
    *(uint8_t*)0x7fff001fefb3 = t728;
    *(uint8_t*)0x7fff001fefb2 = t729;
    *(uint8_t*)0x7fff001fefb1 = t730;
    *(uint64_t*)0x7fff001fefb0 = v10297;

    // 0x141bb586b: mov qword ptr [r12 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v10571;

    // 0x141bb5873: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v10558;

    // 0x141bb594e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v10788;

    // 0x141bb598d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v10867;

    // 0x14278ffb8: push rbp
    *(uint8_t*)0x7fff001fee37 = t731;
    *(uint8_t*)0x7fff001fee36 = t732;
    *(uint8_t*)0x7fff001fee35 = t733;
    *(uint8_t*)0x7fff001fee34 = t734;
    *(uint8_t*)0x7fff001fee33 = t735;
    *(uint8_t*)0x7fff001fee32 = t736;
    *(uint8_t*)0x7fff001fee31 = t737;
    *(uint64_t*)0x7fff001fee30 = v11022;

    // 0x14278ffdd: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v11055;

    // 0x14278ffe1: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v11049;

    // 0x14278fff5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v11085;

    // 0x142790009: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x1001ff000;

    // 0x14279002a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x9469890444db7115;

    // 0x14279003d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x9469890444db7116;

    // 0x142790043: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11186;

    // 0x142790065: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5bfccc5d04bd7815;

    // 0x14279006c: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v11230;

    // 0x14279007f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5bfccc5d04bd7816;

    // 0x142790085: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11260;

    // 0x142790138: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t738;
    *(uint8_t*)0x7fff001fede6 = t739;
    *(uint8_t*)0x7fff001fede5 = t740;
    *(uint8_t*)0x7fff001fede4 = t741;
    *(uint8_t*)0x7fff001fede3 = t742;
    *(uint8_t*)0x7fff001fede2 = t743;
    *(uint8_t*)0x7fff001fede1 = t744;
    *(uint64_t*)0x7fff001fede0 = v11308;

    // 0x14279015e: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t745;
    *(uint8_t*)0x7fff001fee16 = t746;
    *(uint8_t*)0x7fff001fee15 = t747;
    *(uint8_t*)0x7fff001fee14 = t748;
    *(uint8_t*)0x7fff001fee13 = t749;
    *(uint8_t*)0x7fff001fee12 = t750;
    *(uint8_t*)0x7fff001fee11 = t751;
    *(uint64_t*)0x7fff001fee10 = v11425;

    // 0x142790179: mov dword ptr [rbp - 0x6c], r11d
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = t752;
    *(uint32_t*)0x7fff001fedc4 = t753;

    // 0x1427901b3: cmp r14, rcx
    *(bytes<0>*)<sym> = t754;

    // 0x1427901be: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = t755;

    // 0x1427901c1: mov r15d, r11d
    *(bytes<0>*)<sym> = t753;

    // 0x1427901c4: and r15d, ecx
    *(bytes<0>*)<sym> = t756;

    // 0x142790214: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x40;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x3d;
    *(uint64_t*)0x7fff001fece0 = v11710;

    // 0x14279024a: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v10321;

    // 0x142790255: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x5c;
    *(uint8_t*)0x7fff001fed96 = 0xd9;
    *(uint8_t*)0x7fff001fed95 = 0x66;
    *(uint8_t*)0x7fff001fed94 = 0x15;
    *(uint8_t*)0x7fff001fed93 = 0x50;
    *(uint8_t*)0x7fff001fed92 = 0x64;
    *(uint8_t*)0x7fff001fed91 = 0x9f;
    *(uint64_t*)0x7fff001fed90 = v11788;

    // 0x142790261: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t757;
    *(uint8_t*)0x7fff001fee1e = t758;
    *(uint8_t*)0x7fff001fee1d = t759;
    *(uint8_t*)0x7fff001fee1c = t760;
    *(uint8_t*)0x7fff001fee1b = t761;
    *(uint8_t*)0x7fff001fee1a = t762;
    *(uint8_t*)0x7fff001fee19 = t763;
    *(uint64_t*)0x7fff001fee18 = v11801;

    // 0x142790275: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v11816;

    // 0x142790284: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t764;
    *(uint8_t*)0x7fff001fed1e = t765;
    *(uint8_t*)0x7fff001fed1d = t766;
    *(uint8_t*)0x7fff001fed1c = t767;
    *(uint8_t*)0x7fff001fed1b = t768;
    *(uint8_t*)0x7fff001fed1a = t769;
    *(uint8_t*)0x7fff001fed19 = t770;
    *(uint64_t*)0x7fff001fed18 = v11829;

    // 0x142790293: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t771;
    *(uint8_t*)0x7fff001fedde = t772;
    *(uint8_t*)0x7fff001feddd = t773;
    *(uint8_t*)0x7fff001feddc = t774;
    *(uint8_t*)0x7fff001feddb = t775;
    *(uint8_t*)0x7fff001fedda = t776;
    *(uint8_t*)0x7fff001fedd9 = t777;
    *(uint64_t*)0x7fff001fedd8 = v11842;

    // 0x14279029f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t778;
    *(uint8_t*)0x7fff001fedd6 = t779;
    *(uint8_t*)0x7fff001fedd5 = t780;
    *(uint8_t*)0x7fff001fedd4 = t781;
    *(uint8_t*)0x7fff001fedd3 = t782;
    *(uint8_t*)0x7fff001fedd2 = t783;
    *(uint8_t*)0x7fff001fedd1 = t784;
    *(uint64_t*)0x7fff001fedd0 = v11855;

    // 0x1427902ab: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v11868;

    // 0x1427902ba: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v11881;

    // 0x1427902c9: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t785;
    *(uint8_t*)0x7fff001fecfe = t786;
    *(uint8_t*)0x7fff001fecfd = t787;
    *(uint8_t*)0x7fff001fecfc = t788;
    *(uint8_t*)0x7fff001fecfb = t789;
    *(uint8_t*)0x7fff001fecfa = t790;
    *(uint8_t*)0x7fff001fecf9 = t791;
    *(uint64_t*)0x7fff001fecf8 = v11894;

    // 0x1427902d8: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v11907;

    // 0x1427902e7: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v11920;

    // 0x1427902f6: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xbd;
    *(uint8_t*)0x7fff001fed2e = 0x45;
    *(uint8_t*)0x7fff001fed2d = 0xb;
    *(uint8_t*)0x7fff001fed2c = 0xad;
    *(uint8_t*)0x7fff001fed2b = 0xc2;
    *(uint8_t*)0x7fff001fed2a = 0x44;
    *(uint8_t*)0x7fff001fed29 = 0x13;
    *(uint64_t*)0x7fff001fed28 = v11933;

    // 0x1427902fd: mov qword ptr [rdx + rcx], r8
    *(uint64_t*)0x7fff001ff0e8 = v11765;

    // 0x14279031b: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x1001ff000;

    // 0x142790346: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v12022;

    // 0x14279035b: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x118;

    // 0x142790378: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v12092;

    // 0x142790389: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x120;

    // 0x1427903a6: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v12160;

    // 0x1427903b7: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x128;

    // 0x1427903e3: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x1001ff000;

    // 0x14279041b: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf1;
    *(uint64_t*)0x7fff001fed48 = v12308;

    // 0x1427904a4: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v12230;

    // 0x1427904f1: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v12564;

    // 0x14279053c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd69e77fd96d8f9b1;

    // 0x1427905c3: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v12816;

    // 0x1427905db: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t792;
    *(uint8_t*)0x7fff001fed6e = t793;
    *(uint8_t*)0x7fff001fed6d = t794;
    *(uint8_t*)0x7fff001fed6c = t795;
    *(uint8_t*)0x7fff001fed6b = t796;
    *(uint8_t*)0x7fff001fed6a = t797;
    *(uint8_t*)0x7fff001fed69 = t798;
    *(uint64_t*)0x7fff001fed68 = v12842;

    // 0x1427905e6: mov byte ptr [rbp - 4], r10b
    *(uint8_t*)0x7fff001fee2c = t799;
    *(uint8_t*)0x7fff001fee2c = t799;

    // 0x142790626: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t800;
    *(uint8_t*)0x7fff001fed76 = t801;
    *(uint8_t*)0x7fff001fed75 = t802;
    *(uint8_t*)0x7fff001fed74 = t803;
    *(uint8_t*)0x7fff001fed73 = t804;
    *(uint8_t*)0x7fff001fed72 = t805;
    *(uint8_t*)0x7fff001fed71 = t806;
    *(uint64_t*)0x7fff001fed70 = v12926;

    // 0x142790631: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = t807;
    *(uint8_t*)0x7fff001fee2d = t807;

    // 0x142790642: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t808;
    *(uint8_t*)0x7fff001fedbe = t809;
    *(uint8_t*)0x7fff001fedbd = t810;
    *(uint8_t*)0x7fff001fedbc = t811;
    *(uint8_t*)0x7fff001fedbb = t812;
    *(uint8_t*)0x7fff001fedba = t813;
    *(uint8_t*)0x7fff001fedb9 = t814;
    *(uint64_t*)0x7fff001fedb8 = v12685;

    // 0x142790675: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t815;
    *(uint8_t*)0x7fff001fed86 = t816;
    *(uint8_t*)0x7fff001fed85 = t817;
    *(uint8_t*)0x7fff001fed84 = t818;
    *(uint8_t*)0x7fff001fed83 = t819;
    *(uint8_t*)0x7fff001fed82 = t820;
    *(uint8_t*)0x7fff001fed81 = t821;
    *(uint64_t*)0x7fff001fed80 = v13021;

    // 0x142790680: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = t822;
    *(uint8_t*)0x7fff001fee2e = t822;

    // 0x1427906ba: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x5c;
    *(uint8_t*)0x7fff001fed8e = 0xd9;
    *(uint8_t*)0x7fff001fed8d = 0x66;
    *(uint8_t*)0x7fff001fed8c = 0x15;
    *(uint8_t*)0x7fff001fed8b = 0x50;
    *(uint8_t*)0x7fff001fed8a = 0x64;
    *(uint8_t*)0x7fff001fed89 = 0x9f;
    *(uint64_t*)0x7fff001fed88 = v13103;

    // 0x1427906d7: mov eax, r11d
    *(bytes<0>*)<sym> = t823;

    // 0x1427906e0: movzx eax, al
    *(bytes<0>*)<sym> = t824;
    *(bytes<0>*)<sym> = t825;

    // 0x1427906e6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v13171;

    // 0x142790732: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t826;
    *(uint8_t*)0x7fff001fed3e = t827;
    *(uint8_t*)0x7fff001fed3d = t828;
    *(uint8_t*)0x7fff001fed3c = t829;
    *(uint8_t*)0x7fff001fed3b = t830;
    *(uint8_t*)0x7fff001fed3a = t831;
    *(uint8_t*)0x7fff001fed39 = t832;
    *(uint64_t*)0x7fff001fed38 = v13264;

    // 0x142790740: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x29;
    *(uint8_t*)0x7fff001fedfe = 0x81;
    *(uint8_t*)0x7fff001fedfd = 0x33;
    *(uint8_t*)0x7fff001fedfc = 0x50;
    *(uint8_t*)0x7fff001fedfb = 0x21;
    *(uint8_t*)0x7fff001fedfa = 0x40;
    *(uint8_t*)0x7fff001fedf9 = 0xf8;
    *(uint64_t*)0x7fff001fedf8 = v12789;

    // 0x142790747: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v13302;

    // 0x14279085b: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v13629;

    // 0x14279086b: mov dword ptr [rbp - 0x64], ebx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = t833;
    *(uint32_t*)0x7fff001fedcc = t834;

    // 0x14279089d: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t835;
    *(uint8_t*)0x7fff001fed66 = t836;
    *(uint8_t*)0x7fff001fed65 = t837;
    *(uint8_t*)0x7fff001fed64 = t838;
    *(uint8_t*)0x7fff001fed63 = t839;
    *(uint8_t*)0x7fff001fed62 = t840;
    *(uint8_t*)0x7fff001fed61 = t841;
    *(uint64_t*)0x7fff001fed60 = v13725;

    // 0x1427908d0: mov eax, ebx
    *(bytes<0>*)<sym> = t834;

    // 0x1427908d5: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v13822;

    // 0x1427908f0: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0xef;
    *(uint8_t*)0x7fff001fed9e = 0x36;
    *(uint8_t*)0x7fff001fed9d = 0x17;
    *(uint8_t*)0x7fff001fed9c = 0x2b;
    *(uint8_t*)0x7fff001fed9b = 0xb8;
    *(uint8_t*)0x7fff001fed9a = 0xed;
    *(uint8_t*)0x7fff001fed99 = 0x18;
    *(uint64_t*)0x7fff001fed98 = v13854;

    // 0x1427908ff: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v13875;

    // 0x14279093e: mov eax, r12d
    *(bytes<0>*)<sym> = t842;

    // 0x142790941: and eax, 0x2cab21
    *(bytes<0>*)<sym> = t843;

    // 0x142790946: add eax, eax
    *(bytes<0>*)<sym> = t844;

    // 0x14279094d: lea r15d, [r12 + rdx]
    *(bytes<0>*)<sym> = t845;

    // 0x142790956: and r15d, edi
    *(bytes<0>*)<sym> = t846;

    // 0x142790959: neg eax
    *(bytes<0>*)<sym> = t847;

    // 0x14279095b: lea r8d, [r12 + rax]
    *(bytes<0>*)<sym> = t848;

    // 0x14279095f: add r8d, 0x22cab21
    *(bytes<0>*)<sym> = t849;

    // 0x142790966: and r8d, edi
    *(bytes<0>*)<sym> = t850;

    // 0x142790977: and r9d, 0xdaf203
    *(bytes<0>*)<sym> = t851;

    // 0x142790981: cmp r15d, edx
    *(bytes<0>*)<sym> = t852;

    // 0x14279098a: cmp r8d, r15d
    *(bytes<0>*)<sym> = t853;

    // 0x142790990: add r10d, r11d
    *(bytes<0>*)<sym> = t854;

    // 0x142790998: lea r15d, [r10 + rax]
    *(bytes<0>*)<sym> = t855;

    // 0x14279099f: and edx, edi
    *(bytes<0>*)<sym> = t856;

    // 0x1427909a1: sub r15d, r9d
    *(bytes<0>*)<sym> = t857;

    // 0x1427909a4: sub r15d, ebx
    *(bytes<0>*)<sym> = t858;

    // 0x1427909a7: and edi, r15d
    *(bytes<0>*)<sym> = t859;

    // 0x1427909bc: and r12d, 0xb18
    *(bytes<0>*)<sym> = t860;

    // 0x1427909c5: cmp edx, eax
    *(bytes<0>*)<sym> = t861;

    // 0x1427909cc: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = t862;

    // 0x1427909d6: and eax, r11d
    *(bytes<0>*)<sym> = t863;

    // 0x1427909d9: or eax, ecx
    *(bytes<0>*)<sym> = t864;

    // 0x1427909dd: add r9d, ebx
    *(bytes<0>*)<sym> = t865;

    // 0x1427909e3: and ecx, ebx
    *(bytes<0>*)<sym> = t866;

    // 0x1427909e7: cmp edi, edx
    *(bytes<0>*)<sym> = t867;

    // 0x1427909ec: or ebx, ecx
    *(bytes<0>*)<sym> = t868;

    // 0x1427909ee: or ebx, r12d
    *(bytes<0>*)<sym> = t869;

    // 0x1427909f1: add eax, r15d
    *(bytes<0>*)<sym> = t870;

    // 0x1427909f4: sub eax, ebx
    *(bytes<0>*)<sym> = t871;

    // 0x142790a03: add eax, 0xd8c
    *(bytes<0>*)<sym> = t872;

    // 0x142790a6b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v14405;

    // 0x142790b6e: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v14557;

    // 0x142790ba0: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v14726;

    // 0x142790bc4: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v14764;

    // 0x142790bd6: mov qword ptr [r12], r14
    *(uint64_t*)0x7fff001fee40 = v14777;

    // 0x142790bda: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t873;
    *(uint8_t*)0x7fff001fee4e = t874;
    *(uint8_t*)0x7fff001fee4d = t875;
    *(uint8_t*)0x7fff001fee4c = t876;
    *(uint8_t*)0x7fff001fee4b = t877;
    *(uint8_t*)0x7fff001fee4a = t878;
    *(uint8_t*)0x7fff001fee49 = t879;
    *(uint64_t*)0x7fff001fee48 = v14370;

    // 0x142790bdf: mov qword ptr [r12 + 0x50], rcx
    *(uint64_t*)0x7fff001fee90 = v14427;

    // 0x142790be4: mov qword ptr [r12 + 0x88], r13
    *(uint64_t*)0x7fff001feec8 = v14511;

    // 0x142790bec: mov qword ptr [r12 + 0xa8], rdx
    *(uint64_t*)0x7fff001feee8 = v14559;

    // 0x142790bf4: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v14693;

    // 0x142790c0b: movzx ecx, cl
    *(bytes<0>*)<sym> = t880;
    *(bytes<0>*)<sym> = t881;

    // 0x142790c31: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v14913;

    // 0x142790c4a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v14948;

    // 0x142790c93: movzx r8d, al
    *(bytes<0>*)<sym> = t882;
    *(bytes<0>*)<sym> = t883;

    // 0x142790c97: or r8d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t884;

    // 0x142790d3b: mov qword ptr [r12 + 0x100], r13
    *(uint8_t*)0x7fff001fef47 = t885;
    *(uint8_t*)0x7fff001fef46 = t886;
    *(uint8_t*)0x7fff001fef45 = t887;
    *(uint8_t*)0x7fff001fef44 = t888;
    *(uint8_t*)0x7fff001fef43 = t889;
    *(uint8_t*)0x7fff001fef42 = t890;
    *(uint8_t*)0x7fff001fef41 = t891;
    *(uint64_t*)0x7fff001fef40 = v14887;

    // 0x142790d51: mov eax, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t755;

    // 0x142790d57: mov r14d, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = t834;

    // 0x142790d5e: movzx r13d, r14b
    *(bytes<0>*)<sym> = t892;
    *(bytes<0>*)<sym> = t893;

    // 0x142790d97: mov qword ptr [r12 + 0x150], rdx
    *(uint64_t*)0x7fff001fef90 = v15324;

    // 0x142790da9: mov qword ptr [r12 + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v15353;

    // 0x142790dbf: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v15374;

    // 0x142790dc7: mov qword ptr [r12 + 0x168], rbx
    *(uint64_t*)0x7fff001fefa8 = v15382;

    // 0x142790df6: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t894;
    *(uint8_t*)0x7fff001fefb6 = t895;
    *(uint8_t*)0x7fff001fefb5 = t896;
    *(uint8_t*)0x7fff001fefb4 = t897;
    *(uint8_t*)0x7fff001fefb3 = t898;
    *(uint8_t*)0x7fff001fefb2 = t899;
    *(uint8_t*)0x7fff001fefb1 = t900;
    *(uint64_t*)0x7fff001fefb0 = v15446;

    // 0x142790e45: mov qword ptr [r12 + 0x180], rsi
    *(uint64_t*)0x7fff001fefc0 = v15527;

    // 0x142790e4d: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v15519;

    // 0x142790e6d: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v15573;

    // 0x142790edb: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v15683;

    // 0x142790efe: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v15714;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v15845;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint128_t*)0x7fff001ff108 = 0x0;
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint8_t*)0x7fff001ff100 = 0x0;
    *(uint128_t*)0x7fff001ff0f8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t901;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0f7 = v15547;
    *(uint8_t*)0x7fff001ff0f6 = v15548;
    *(uint8_t*)0x7fff001ff0f5 = v15549;
    *(uint8_t*)0x7fff001ff0f4 = v15550;
    *(uint8_t*)0x7fff001ff0f3 = v15551;
    *(uint8_t*)0x7fff001ff0f2 = v15552;
    *(uint8_t*)0x7fff001ff0f1 = v15553;
    *(uint8_t*)0x7fff001ff0ef = v15455;
    *(uint8_t*)0x7fff001ff0ee = v15456;
    *(uint8_t*)0x7fff001ff0ed = v15457;
    *(uint8_t*)0x7fff001ff0ec = v15458;
    *(uint8_t*)0x7fff001ff0eb = v15459;
    *(uint8_t*)0x7fff001ff0ea = v15460;
    *(uint8_t*)0x7fff001ff0e9 = v15461;
    *(uint128_t*)0x7fff001ff0e8 = v15931;
    *(uint128_t*)0x7fff001ff0d8 = 0x0;
    *(uint128_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint8_t*)0x7fff001ff0c0 = 0x0;
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t902;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0a7 = v2535;
    *(uint8_t*)0x7fff001ff0a6 = v2536;
    *(uint8_t*)0x7fff001ff0a5 = v2537;
    *(uint8_t*)0x7fff001ff0a4 = v2538;
    *(uint8_t*)0x7fff001ff0a3 = v2539;
    *(uint8_t*)0x7fff001ff0a2 = v2540;
    *(uint8_t*)0x7fff001ff0a1 = v2541;
    *(uint8_t*)0x7fff001ff0a0 = v2542;
    *(uint8_t*)0x7fff001ff09f = v2524;
    *(uint8_t*)0x7fff001ff09e = v2525;
    *(uint8_t*)0x7fff001ff09d = v2526;
    *(uint8_t*)0x7fff001ff09c = v2527;
    *(uint8_t*)0x7fff001ff09b = v2528;
    *(uint8_t*)0x7fff001ff09a = v2529;
    *(uint8_t*)0x7fff001ff099 = v2530;
    *(uint128_t*)0x7fff001ff098 = v16082;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t903;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff087 = v2494;
    *(uint8_t*)0x7fff001ff086 = v2495;
    *(uint8_t*)0x7fff001ff085 = v2496;
    *(uint8_t*)0x7fff001ff084 = v2497;
    *(uint8_t*)0x7fff001ff083 = v2498;
    *(uint8_t*)0x7fff001ff082 = v2499;
    *(uint8_t*)0x7fff001ff081 = v2500;
    *(uint8_t*)0x7fff001ff080 = v2501;
    *(uint8_t*)0x7fff001ff07f = v15208;
    *(uint8_t*)0x7fff001ff07e = v15209;
    *(uint8_t*)0x7fff001ff07d = v15210;
    *(uint8_t*)0x7fff001ff07c = v15211;
    *(uint8_t*)0x7fff001ff07b = v15212;
    *(uint8_t*)0x7fff001ff07a = v15213;
    *(uint8_t*)0x7fff001ff079 = v15214;
    *(uint128_t*)0x7fff001ff078 = v16143;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t904;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff077 = v2472;
    *(uint8_t*)0x7fff001ff076 = v2473;
    *(uint8_t*)0x7fff001ff075 = v2474;
    *(uint8_t*)0x7fff001ff074 = v2475;
    *(uint8_t*)0x7fff001ff073 = v2476;
    *(uint8_t*)0x7fff001ff072 = v2477;
    *(uint8_t*)0x7fff001ff071 = v2478;
    *(uint8_t*)0x7fff001ff070 = v2479;
    *(uint8_t*)0x7fff001ff06f = v14837;
    *(uint8_t*)0x7fff001ff06e = v14838;
    *(uint8_t*)0x7fff001ff06d = v14839;
    *(uint8_t*)0x7fff001ff06c = v14840;
    *(uint8_t*)0x7fff001ff06b = v14841;
    *(uint8_t*)0x7fff001ff06a = v14842;
    *(uint8_t*)0x7fff001ff069 = v14843;
    *(uint128_t*)0x7fff001ff068 = v16174;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t905;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff067 = v10391;
    *(uint8_t*)0x7fff001ff066 = v10392;
    *(uint8_t*)0x7fff001ff065 = v10393;
    *(uint8_t*)0x7fff001ff064 = v10394;
    *(uint8_t*)0x7fff001ff063 = v10395;
    *(uint8_t*)0x7fff001ff062 = v10396;
    *(uint8_t*)0x7fff001ff061 = v10397;
    *(uint8_t*)0x7fff001ff060 = v10398;
    *(uint8_t*)0x7fff001ff05f = v2431;
    *(uint8_t*)0x7fff001ff05e = v2432;
    *(uint8_t*)0x7fff001ff05d = v2433;
    *(uint8_t*)0x7fff001ff05c = v2434;
    *(uint8_t*)0x7fff001ff05b = v2435;
    *(uint8_t*)0x7fff001ff05a = v2436;
    *(uint8_t*)0x7fff001ff059 = v2437;
    *(uint128_t*)0x7fff001ff058 = v16205;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x1;
    *(uint8_t*)0x7fff001ff03b = 0x40;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x3d;
    *(uint128_t*)0x7fff001ff038 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001ff008 = 0x2;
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
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x60;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x4;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t906;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2143;
    *(uint8_t*)0x7fff001fefb6 = v2144;
    *(uint8_t*)0x7fff001fefb5 = v2145;
    *(uint8_t*)0x7fff001fefb4 = v2146;
    *(uint8_t*)0x7fff001fefb3 = v2147;
    *(uint8_t*)0x7fff001fefb2 = v2148;
    *(uint8_t*)0x7fff001fefb1 = v2149;
    *(uint8_t*)0x7fff001fefaf = v10352;
    *(uint8_t*)0x7fff001fefae = v10353;
    *(uint8_t*)0x7fff001fefad = v10354;
    *(uint8_t*)0x7fff001fefac = v10355;
    *(uint8_t*)0x7fff001fefab = v10356;
    *(uint8_t*)0x7fff001fefaa = v10357;
    *(uint8_t*)0x7fff001fefa9 = v10358;
    *(uint128_t*)0x7fff001fefa8 = v16536;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t907;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v14793;
    *(uint8_t*)0x7fff001fef86 = v14794;
    *(uint8_t*)0x7fff001fef85 = v14795;
    *(uint8_t*)0x7fff001fef84 = v14796;
    *(uint8_t*)0x7fff001fef83 = v14797;
    *(uint8_t*)0x7fff001fef82 = v14798;
    *(uint8_t*)0x7fff001fef81 = v14799;
    *(uint8_t*)0x7fff001fef7f = v14782;
    *(uint8_t*)0x7fff001fef7e = v14783;
    *(uint8_t*)0x7fff001fef7d = v14784;
    *(uint8_t*)0x7fff001fef7c = v14785;
    *(uint8_t*)0x7fff001fef7b = v14786;
    *(uint8_t*)0x7fff001fef7a = v14787;
    *(uint8_t*)0x7fff001fef79 = v14788;
    *(uint128_t*)0x7fff001fef78 = v16627;

    // 0x14171f8f9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fef78 = v16682;

    // 0x14171f90a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff118 = v16703;

    // 0x14278ffb8: push rbp
    *(uint8_t*)0x7fff001fef67 = t908;
    *(uint8_t*)0x7fff001fef66 = t909;
    *(uint8_t*)0x7fff001fef65 = t910;
    *(uint8_t*)0x7fff001fef64 = t911;
    *(uint8_t*)0x7fff001fef63 = t912;
    *(uint8_t*)0x7fff001fef62 = t913;
    *(uint8_t*)0x7fff001fef61 = t914;
    *(uint64_t*)0x7fff001fef60 = v15841;

    // 0x14278ffdd: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fef38 = v16770;

    // 0x14278ffe1: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fef30 = v16764;

    // 0x14278fff5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fef50 = v16800;

    // 0x142790009: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x1546dd000;

    // 0x14279002a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x3286ee713010dcc9;

    // 0x14279002d: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fef5b = 0x0;

    // 0x14279003d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x3286ee713010dcca;

    // 0x142790043: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint64_t*)0x7fff001feed8 = v16901;

    // 0x142790065: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfa1a31c9eff2e3c9;

    // 0x14279006c: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v16945;

    // 0x14279007f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfa1a31c9eff2e3ca;

    // 0x142790085: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v16975;

    // 0x142790138: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint64_t*)0x7fff001fef10 = v17023;

    // 0x14279015e: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fef40 = v17140;

    // 0x142790179: mov dword ptr [rbp - 0x6c], r11d
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x1;
    *(uint32_t*)0x7fff001feef4 = 0x1;

    // 0x1427901b3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427901be: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x1;
    *(uint32_t*)0x7fff001feef8 = 0x1;

    // 0x142790214: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x1;
    *(uint8_t*)0x7fff001fee13 = 0x40;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x3d;
    *(uint64_t*)0x7fff001fee10 = v17423;

    // 0x14279024a: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x7f;
    *(uint8_t*)0x7fff001fee8c = 0xff;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x1f;
    *(uint8_t*)0x7fff001fee89 = 0xef;
    *(uint64_t*)0x7fff001fee88 = v16659;

    // 0x142790255: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001feec7 = 0x5c;
    *(uint8_t*)0x7fff001feec6 = 0xd9;
    *(uint8_t*)0x7fff001feec5 = 0x66;
    *(uint8_t*)0x7fff001feec4 = 0x15;
    *(uint8_t*)0x7fff001feec3 = 0x50;
    *(uint8_t*)0x7fff001feec2 = 0x64;
    *(uint8_t*)0x7fff001feec1 = 0x9f;
    *(uint64_t*)0x7fff001feec0 = v17501;

    // 0x142790261: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fef4f = t915;
    *(uint8_t*)0x7fff001fef4e = t916;
    *(uint8_t*)0x7fff001fef4d = t917;
    *(uint8_t*)0x7fff001fef4c = t918;
    *(uint8_t*)0x7fff001fef4b = t919;
    *(uint8_t*)0x7fff001fef4a = t920;
    *(uint8_t*)0x7fff001fef49 = t921;
    *(uint64_t*)0x7fff001fef48 = v17514;

    // 0x142790275: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v17529;

    // 0x142790284: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fee4f = t922;
    *(uint8_t*)0x7fff001fee4e = t923;
    *(uint8_t*)0x7fff001fee4d = t924;
    *(uint8_t*)0x7fff001fee4c = t925;
    *(uint8_t*)0x7fff001fee4b = t926;
    *(uint8_t*)0x7fff001fee4a = t927;
    *(uint8_t*)0x7fff001fee49 = t928;
    *(uint64_t*)0x7fff001fee48 = v17542;

    // 0x142790293: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fef08 = v17555;

    // 0x14279029f: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fef00 = v17568;

    // 0x1427902ab: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v17581;

    // 0x1427902ba: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v17594;

    // 0x1427902c9: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fee2f = t929;
    *(uint8_t*)0x7fff001fee2e = t930;
    *(uint8_t*)0x7fff001fee2d = t931;
    *(uint8_t*)0x7fff001fee2c = t932;
    *(uint8_t*)0x7fff001fee2b = t933;
    *(uint8_t*)0x7fff001fee2a = t934;
    *(uint8_t*)0x7fff001fee29 = t935;
    *(uint64_t*)0x7fff001fee28 = v17607;

    // 0x1427902d8: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v17620;

    // 0x1427902e7: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v17633;

    // 0x1427902f6: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v17646;

    // 0x1427902fd: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001fee07 = 0xa2;
    *(uint8_t*)0x7fff001fee06 = 0x18;
    *(uint8_t*)0x7fff001fee05 = 0x67;
    *(uint8_t*)0x7fff001fee04 = 0x6b;
    *(uint8_t*)0x7fff001fee03 = 0x24;
    *(uint8_t*)0x7fff001fee02 = 0xed;
    *(uint8_t*)0x7fff001fee01 = 0x78;
    *(uint64_t*)0x7fff001fee00 = v17478;

    // 0x14279031b: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x1546dd000;

    // 0x142790346: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fee47 = 0xa2;
    *(uint8_t*)0x7fff001fee46 = 0x18;
    *(uint8_t*)0x7fff001fee45 = 0x67;
    *(uint8_t*)0x7fff001fee44 = 0x6b;
    *(uint8_t*)0x7fff001fee43 = 0x24;
    *(uint8_t*)0x7fff001fee42 = 0xed;
    *(uint8_t*)0x7fff001fee41 = 0x78;
    *(uint64_t*)0x7fff001fee40 = v17735;

    // 0x14279035b: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x118;

    // 0x142790378: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fee57 = 0xa2;
    *(uint8_t*)0x7fff001fee56 = 0x18;
    *(uint8_t*)0x7fff001fee55 = 0x67;
    *(uint8_t*)0x7fff001fee54 = 0x6b;
    *(uint8_t*)0x7fff001fee53 = 0x24;
    *(uint8_t*)0x7fff001fee52 = 0xed;
    *(uint8_t*)0x7fff001fee51 = 0x78;
    *(uint64_t*)0x7fff001fee50 = v17805;

    // 0x142790389: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x120;

    // 0x1427903a6: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fee77 = 0xa2;
    *(uint8_t*)0x7fff001fee76 = 0x18;
    *(uint8_t*)0x7fff001fee75 = 0x67;
    *(uint8_t*)0x7fff001fee74 = 0x6b;
    *(uint8_t*)0x7fff001fee73 = 0x24;
    *(uint8_t*)0x7fff001fee72 = 0xed;
    *(uint8_t*)0x7fff001fee71 = 0x78;
    *(uint64_t*)0x7fff001fee70 = v17873;

    // 0x1427903b7: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x128;

    // 0x1427903e3: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x1546dd000;

    // 0x14279041b: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fee7f = 0x57;
    *(uint8_t*)0x7fff001fee7e = 0xc2;
    *(uint8_t*)0x7fff001fee7d = 0x30;
    *(uint8_t*)0x7fff001fee7c = 0x47;
    *(uint8_t*)0x7fff001fee7b = 0x54;
    *(uint8_t*)0x7fff001fee7a = 0x6d;
    *(uint8_t*)0x7fff001fee79 = 0xd1;
    *(uint64_t*)0x7fff001fee78 = v18021;

    // 0x1427904a4: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001feeaf = 0xa2;
    *(uint8_t*)0x7fff001feeae = 0x18;
    *(uint8_t*)0x7fff001feead = 0x67;
    *(uint8_t*)0x7fff001feeac = 0x6b;
    *(uint8_t*)0x7fff001feeab = 0x24;
    *(uint8_t*)0x7fff001feeaa = 0xed;
    *(uint8_t*)0x7fff001feea9 = 0x78;
    *(uint64_t*)0x7fff001feea8 = v17943;

    // 0x1427904f1: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fee87 = 0xa8;
    *(uint8_t*)0x7fff001fee86 = 0x3e;
    *(uint8_t*)0x7fff001fee85 = 0x4f;
    *(uint8_t*)0x7fff001fee84 = 0xb7;
    *(uint8_t*)0x7fff001fee83 = 0xab;
    *(uint8_t*)0x7fff001fee82 = 0xb2;
    *(uint8_t*)0x7fff001fee81 = 0x1c;
    *(uint64_t*)0x7fff001fee80 = v18277;

    // 0x14279053c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe6fca218c13b4395;

    // 0x1427905c3: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fef18 = v18529;

    // 0x1427905db: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fee9f = 0x78;
    *(uint8_t*)0x7fff001fee9e = 0xee;
    *(uint8_t*)0x7fff001fee9d = 0xe0;
    *(uint8_t*)0x7fff001fee9c = 0x26;
    *(uint8_t*)0x7fff001fee9b = 0x53;
    *(uint8_t*)0x7fff001fee9a = 0x11;
    *(uint8_t*)0x7fff001fee99 = 0xd0;
    *(uint64_t*)0x7fff001fee98 = v18555;

    // 0x1427905e6: mov byte ptr [rbp - 4], r10b
    *(uint8_t*)0x7fff001fef5c = 0x0;

    // 0x142790626: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001feea7 = 0x97;
    *(uint8_t*)0x7fff001feea6 = 0xb9;
    *(uint8_t*)0x7fff001feea5 = 0x1d;
    *(uint8_t*)0x7fff001feea4 = 0x27;
    *(uint8_t*)0x7fff001feea3 = 0x27;
    *(uint8_t*)0x7fff001feea2 = 0x26;
    *(uint8_t*)0x7fff001feea1 = 0xda;
    *(uint64_t*)0x7fff001feea0 = v18639;

    // 0x142790631: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fef5d = 0x0;

    // 0x142790642: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint64_t*)0x7fff001feee8 = v18398;

    // 0x142790675: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001feeb7 = 0xc4;
    *(uint8_t*)0x7fff001feeb6 = 0x14;
    *(uint8_t*)0x7fff001feeb5 = 0xbd;
    *(uint8_t*)0x7fff001feeb4 = 0x94;
    *(uint8_t*)0x7fff001feeb3 = 0x9b;
    *(uint8_t*)0x7fff001feeb2 = 0x41;
    *(uint8_t*)0x7fff001feeb1 = 0x25;
    *(uint64_t*)0x7fff001feeb0 = v18734;

    // 0x142790680: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fef5e = 0x0;

    // 0x1427906ba: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001feebf = 0x5c;
    *(uint8_t*)0x7fff001feebe = 0xd9;
    *(uint8_t*)0x7fff001feebd = 0x66;
    *(uint8_t*)0x7fff001feebc = 0x15;
    *(uint8_t*)0x7fff001feebb = 0x50;
    *(uint8_t*)0x7fff001feeba = 0x64;
    *(uint8_t*)0x7fff001feeb9 = 0x9f;
    *(uint64_t*)0x7fff001feeb8 = v18816;

    // 0x1427906e6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fef50 = v18881;

    // 0x142790732: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fee6f = 0xbc;
    *(uint8_t*)0x7fff001fee6e = 0x7c;
    *(uint8_t*)0x7fff001fee6d = 0x7c;
    *(uint8_t*)0x7fff001fee6c = 0x8f;
    *(uint8_t*)0x7fff001fee6b = 0xd9;
    *(uint8_t*)0x7fff001fee6a = 0x9f;
    *(uint8_t*)0x7fff001fee69 = 0xbc;
    *(uint64_t*)0x7fff001fee68 = v18974;

    // 0x142790740: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fef2f = 0xc7;
    *(uint8_t*)0x7fff001fef2e = 0x9e;
    *(uint8_t*)0x7fff001fef2d = 0x98;
    *(uint8_t*)0x7fff001fef2c = 0xbd;
    *(uint8_t*)0x7fff001fef2b = 0xc;
    *(uint8_t*)0x7fff001fef2a = 0x76;
    *(uint8_t*)0x7fff001fef29 = 0x63;
    *(uint64_t*)0x7fff001fef28 = v18502;

    // 0x142790747: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v19012;

    // 0x142790851: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fef5f = 0xdc;

    // 0x14279085b: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v19339;

    // 0x14279086b: mov dword ptr [rbp - 0x64], ebx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint32_t*)0x7fff001feefc = 0x0;

    // 0x14279089d: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fee97 = 0xc4;
    *(uint8_t*)0x7fff001fee96 = 0xab;
    *(uint8_t*)0x7fff001fee95 = 0x86;
    *(uint8_t*)0x7fff001fee94 = 0x3c;
    *(uint8_t*)0x7fff001fee93 = 0x8f;
    *(uint8_t*)0x7fff001fee92 = 0xa3;
    *(uint8_t*)0x7fff001fee91 = 0x23;
    *(uint64_t*)0x7fff001fee90 = v19435;

    // 0x1427908d5: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v19531;

    // 0x1427908f0: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001feecf = 0xf1;
    *(uint8_t*)0x7fff001feece = 0xee;
    *(uint8_t*)0x7fff001feecd = 0xc8;
    *(uint8_t*)0x7fff001feecc = 0x81;
    *(uint8_t*)0x7fff001feecb = 0x7f;
    *(uint8_t*)0x7fff001feeca = 0x42;
    *(uint8_t*)0x7fff001feec9 = 0xc5;
    *(uint64_t*)0x7fff001feec8 = v19563;

    // 0x1427908ff: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v19584;

    // 0x142790981: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14279098a: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427909c5: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427909cc: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427909e7: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142790a6b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v20088;

    // 0x142790b6e: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v20240;

    // 0x142790ba0: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v20409;

    // 0x142790bc4: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fef37 = 0xa2;
    *(uint8_t*)0x7fff001fef36 = 0x18;
    *(uint8_t*)0x7fff001fef35 = 0x67;
    *(uint8_t*)0x7fff001fef34 = 0x6b;
    *(uint8_t*)0x7fff001fef33 = 0x24;
    *(uint8_t*)0x7fff001fef32 = 0xed;
    *(uint8_t*)0x7fff001fef31 = 0x78;
    *(uint64_t*)0x7fff001fef30 = v20447;

    // 0x142790bd6: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fef7f = 0xf1;
    *(uint8_t*)0x7fff001fef7e = 0xee;
    *(uint8_t*)0x7fff001fef7d = 0xc8;
    *(uint8_t*)0x7fff001fef7c = 0x81;
    *(uint8_t*)0x7fff001fef7b = 0x7f;
    *(uint8_t*)0x7fff001fef7a = 0x42;
    *(uint8_t*)0x7fff001fef79 = 0xc5;
    *(uint64_t*)0x7fff001fef78 = v20460;

    // 0x142790bda: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fef87 = t936;
    *(uint8_t*)0x7fff001fef86 = t937;
    *(uint8_t*)0x7fff001fef85 = t938;
    *(uint8_t*)0x7fff001fef84 = t939;
    *(uint8_t*)0x7fff001fef83 = t940;
    *(uint8_t*)0x7fff001fef82 = t941;
    *(uint8_t*)0x7fff001fef81 = t942;
    *(uint64_t*)0x7fff001fef80 = v20053;

    // 0x142790bdf: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v20110;

    // 0x142790be4: mov qword ptr [r12 + 0x88], r13
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint64_t*)0x7fff001ff000 = v20194;

    // 0x142790bec: mov qword ptr [r12 + 0xa8], rdx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v20242;

    // 0x142790bf4: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint64_t*)0x7fff001ff068 = v20376;

    // 0x142790c31: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v20594;

    // 0x142790c4a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint64_t*)0x7fff001fef00 = v20629;

    // 0x142790d3b: mov qword ptr [r12 + 0x100], r13
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint64_t*)0x7fff001ff078 = v20568;

    // 0x142790d97: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint64_t*)0x7fff001ff0c8 = v20998;

    // 0x142790da9: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint64_t*)0x7fff001ff0d0 = v21027;

    // 0x142790dbf: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint64_t*)0x7fff001ff0d8 = v21048;

    // 0x142790dc7: mov qword ptr [r12 + 0x168], rbx
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint64_t*)0x7fff001ff0e0 = v21056;

    // 0x142790df6: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001ff0ef = t943;
    *(uint8_t*)0x7fff001ff0ee = t944;
    *(uint8_t*)0x7fff001ff0ed = t945;
    *(uint8_t*)0x7fff001ff0ec = t946;
    *(uint8_t*)0x7fff001ff0eb = t947;
    *(uint8_t*)0x7fff001ff0ea = t948;
    *(uint8_t*)0x7fff001ff0e9 = t949;
    *(uint64_t*)0x7fff001ff0e8 = v21120;

    // 0x142790e45: mov qword ptr [r12 + 0x180], rsi
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint64_t*)0x7fff001ff0f8 = v21201;

    // 0x142790e4d: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint64_t*)0x7fff001ff0f0 = v21193;

    // 0x142790e6d: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001ff117 = 0xa2;
    *(uint8_t*)0x7fff001ff116 = 0x18;
    *(uint8_t*)0x7fff001ff115 = 0x67;
    *(uint8_t*)0x7fff001ff114 = 0x6b;
    *(uint8_t*)0x7fff001ff113 = 0x24;
    *(uint8_t*)0x7fff001ff112 = 0xed;
    *(uint8_t*)0x7fff001ff111 = 0x78;
    *(uint64_t*)0x7fff001ff110 = v21247;

    // 0x142790edb: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff11f = 0x26;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x9a;
    *(uint8_t*)0x7fff001ff11c = 0x14;
    *(uint8_t*)0x7fff001ff11b = 0xd3;
    *(uint8_t*)0x7fff001ff11a = 0x2e;
    *(uint8_t*)0x7fff001ff119 = 0x86;
    *(uint64_t*)0x7fff001ff118 = v21357;

    // 0x142790efe: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x1;
    *(uint8_t*)0x7fff001ff123 = 0x40;
    *(uint8_t*)0x7fff001ff122 = 0x41;
    *(uint8_t*)0x7fff001ff121 = 0x60;
    *(uint64_t*)0x7fff001ff120 = v21388;

    // 0x14045e8ab: call 0x14038d18e
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x1;
    *(uint8_t*)0x7fff001fef73 = 0x40;
    *(uint8_t*)0x7fff001fef72 = 0x45;
    *(uint8_t*)0x7fff001fef71 = 0xe8;
    *(uint64_t*)0x7fff001fef70 = 0x14045e8b0;
```
