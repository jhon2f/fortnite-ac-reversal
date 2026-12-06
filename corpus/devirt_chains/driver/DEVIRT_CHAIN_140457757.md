# Devirtualized pseudocode — chain driver_140457757

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140457757` |
| seed | `0x349847d33e79711e` |
| insns_emulated | `2834` |
| expected_insns | `993` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403d4558` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2500 |
| raw mem_writes | 2846 |
| stmts after lifting | 5345 |
| constant-only writes before fold | 3105 |
| constant-only writes after fold  | 3105 |
| byte-stores coalesced | 291 |
| stmts killed by DCE | 2247 |
| CSE duplicate RHS avoided | 26 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff100
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3720 * v3328)
    t2 = zext<?>(v3737)
    t3 = zext<?>(v3740)
    t4 = (v3748 >> 0x18)
    t5 = concat(0x0, (((~(v3795) & ~(v3799)) == 1) ? 0x1 : 0x0))
    t6 = zext<?>(v3803)
    t7 = zext<?>(v3820)
    t8 = (v3812 << 0x18)
    t9 = (v3741 | v3828)
   t10 = (v3842 >> 0x30)
   t11 = zext<?>(v3858)
   t12 = concat(0x0, (((~(v3876) & ~(v3880)) == 1) ? 0x1 : 0x0))
   t13 = concat(0x0, ((v3896 == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v3900)
   t15 = zext<?>(v3908)
   t16 = zext<?>(v3916)
   t17 = (v3925 & v3835)
   t18 = (v3917 << 0x30)
   t19 = (v3927 - v3941)
   t20 = (v3943 + v3934)
   t21 = zext<?>(v5311)
   t22 = (v5316 ^ v5314)
   t23 = (v5318 * v5314)
   t24 = (v5329 >> 0x3c)
   t25 = (v5338 >> 0x20)
   t26 = (v5340 >> (zext<64>(extract<7:0>(v5331)) & 0x3f))
   t27 = (v5347 ^ v5325)
   t28 = (v5364 * v5314)
   t29 = (v5377 ^ v5375)
   t30 = (v5379 * v5375)
   t31 = (v5390 >> 0x3c)
   t32 = (v5399 >> 0x20)
   t33 = (v5401 >> (zext<64>(extract<7:0>(v5392)) & 0x3f))
   t34 = (v5408 ^ v5386)
   t35 = (v5415 * v5375)
   t36 = (v5371 ^ v5422)
   t37 = concat(0x0, ((v5452 == 1) ? 0x1 : 0x0))
   t38 = (v5458 ^ v5456)
   t39 = (v5460 * v5456)
   t40 = (v5471 >> 0x3c)
   t41 = (v5480 >> 0x20)
   t42 = (v5482 >> (zext<64>(extract<7:0>(v5473)) & 0x3f))
   t43 = (v5489 ^ v5467)
   t44 = (v5496 * v5456)
   t45 = (v5503 ^ v5422)
   t46 = concat(0x0, ((v5529 == 1) ? 0x1 : 0x0))
   t47 = (v5535 ^ v5533)
   t48 = (v5537 * v5533)
   t49 = (v5548 >> 0x3c)
   t50 = (v5557 >> 0x20)
   t51 = (v5559 >> (zext<64>(extract<7:0>(v5550)) & 0x3f))
   t52 = (v5566 ^ v5544)
   t53 = (v5573 * v5533)
   t54 = (v5580 ^ v5422)
   t55 = concat(0x0, ((v5606 == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v5610)
   t57 = (v5312 ^ v5618)
   t58 = (v5620 * v5618)
   t59 = (v5631 >> 0x3c)
   t60 = (v5640 >> 0x20)
   t61 = (v5642 >> (zext<64>(extract<7:0>(v5633)) & 0x3f))
   t62 = (v5649 ^ v5627)
   t63 = (v5656 * v5618)
   t64 = (v5663 ^ v5422)
   t65 = (v5674 - v4478)
   t66 = (v5721 + v5713)
   t67 = zext<?>(v5785)
   t68 = (v5285 + v5770)
   t69 = (v5850 + v5842)
   t70 = (v5981 ^ v3393)
   t71 = (v5996 * v5998)
   t72 = (v6000 - v5989)
   t73 = (v5998 - v5989)
   t74 = (v6054 - v6014)
   t75 = (v6014 + v5989)
   t76 = (v6099 - v6092)
   t77 = (v6109 + v6101)
   t78 = (v6121 + v6149)
   t79 = (v6302 + v6294)
   t80 = (v6294 + v3722)
   t81 = (v6312 - v6332)
   t82 = (v6332 + v6322)
   t83 = (v6501 - v6494)
   t84 = (v6513 + v6494)
   t85 = (v6536 - v5989)
   t86 = (v6546 + v5989)
   t87 = (v6569 * v6571)
   t88 = (v6663 * v6659)
   t89 = (v6711 * v6659)
   t90 = (v6805 - v6657)
   t91 = (v6665 + v6657)
   t92 = (v6807 & 0xffffffffffffff00)
   t93 = (v6832 + v6825)
   t94 = (v6857 | v6825)
   t95 = (v6834 + v6809)
   t96 = (v6859 * v6899)
   t97 = (v6901 + v6905)
   t98 = (v6868 + v6905)
   t99 = (v6997 + v6949)
  t100 = (v7085 + v6905)
  t101 = (v7127 + v7119)
  t102 = (v7378 - v7312)
  t103 = (v7410 + v7402)
  t104 = (v7344 + v5770)
  t105 = (v7456 + v7448)
  t106 = zext<?>(v8990)
  t107 = zext<?>(v8993)
  t108 = zext<?>(v9001)
  t109 = zext<?>(v9024)
  t110 = (v9032 >> 0x1b)
  t111 = zext<?>(v9063)
  t112 = zext<?>(v9066)
  t113 = zext<?>(v9124)
  t114 = zext<?>(v9141)
  t115 = (v9133 << 0x1b)
  t116 = (v9025 | v9149)
  t117 = (v8986 >> 0x36)
  t118 = zext<?>(v9291)
  t119 = (v9308 & v9156)
  t120 = (v9300 << 0x36)
  t121 = (v9310 | v9317)
  t122 = (v9333 ^ v9331)
  t123 = (v9335 * v9331)
  t124 = (v9346 >> 0x3c)
  t125 = (v9355 >> 0x20)
  t126 = (v9357 >> (zext<64>(extract<7:0>(v9348)) & 0x3f))
  t127 = (v9364 ^ v9342)
  t128 = (v9371 * v9331)
  t129 = (v9384 ^ v9382)
  t130 = (v9386 * v9382)
  t131 = (v9397 >> 0x3c)
  t132 = (v9406 >> 0x20)
  t133 = (v9408 >> (zext<64>(extract<7:0>(v9399)) & 0x3f))
  t134 = (v9415 ^ v9393)
  t135 = (v9422 * v9382)
  t136 = (v9429 ^ v9378)
  t137 = (v9440 ^ v9433)
  t138 = (v9451 ^ v9449)
  t139 = (v9453 * v9449)
  t140 = (v9464 >> 0x3c)
  t141 = (v9473 >> 0x20)
  t142 = (v9475 >> (zext<64>(extract<7:0>(v9466)) & 0x3f))
  t143 = (v9482 ^ v9460)
  t144 = (v9489 * v9449)
  t145 = (v9496 ^ v9378)
  t146 = (v9507 ^ v9500)
  t147 = (v9509 | v9442)
  t148 = concat(0x0, ((v9528 == 1) ? 0x1 : 0x0))
  t149 = (v9534 ^ v9532)
  t150 = (v9536 * v9532)
  t151 = (v9547 >> 0x3c)
  t152 = (v9556 >> 0x20)
  t153 = (v9558 >> (zext<64>(extract<7:0>(v9549)) & 0x3f))
  t154 = (v9565 ^ v9543)
  t155 = (v9572 * v9532)
  t156 = (v9579 ^ v9378)
  t157 = concat(0x0, ((v9598 == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v9604)
  t159 = (v8953 * v9612)
  t160 = (v9638 + v9646)
  t161 = (v9685 * v9650)
  t162 = (v9703 + v9711)
  t163 = (v9831 * v9650)
  t164 = (v9901 + v9920)
  t165 = (v9968 * v9650)
  t166 = (v9986 + v9994)
  t167 = (v9324 ^ v11078)
  t168 = (v11080 * v11078)
  t169 = (v11091 >> 0x3c)
  t170 = (v11100 >> 0x20)
  t171 = (v11102 >> (zext<64>(extract<7:0>(v11093)) & 0x3f))
  t172 = (v11109 ^ v11087)
  t173 = (v11126 * v11078)
  t174 = (v11133 ^ v9378)
  t175 = (v11227 ^ v11223)
  t176 = (v11229 * v11223)
  t177 = (v11240 >> 0x3c)
  t178 = (v11249 >> 0x20)
  t179 = (v11251 >> (zext<64>(extract<7:0>(v11242)) & 0x3f))
  t180 = (v11265 + v11215)
  t181 = (v11258 ^ v11236)
  t182 = (v11275 * v11223)
  t183 = (v11288 ^ v11286)
  t184 = (v11290 * v11286)
  t185 = (v11301 >> 0x3c)
  t186 = (v11310 >> 0x20)
  t187 = (v11312 >> (zext<64>(extract<7:0>(v11303)) & 0x3f))
  t188 = (v11319 ^ v11297)
  t189 = (v11326 * v11286)
  t190 = (v11333 ^ v11282)
  t191 = (v11346 ^ v11344)
  t192 = (v11348 * v11344)
  t193 = (v11359 >> 0x3c)
  t194 = (v11368 >> 0x20)
  t195 = (v11370 >> (zext<64>(extract<7:0>(v11361)) & 0x3f))
  t196 = (v11384 ^ v11337)
  t197 = (v11377 ^ v11355)
  t198 = (v11393 * v11344)
  t199 = (v11400 ^ v11282)
  t200 = (v11411 ^ v11404)
  t201 = (v11413 | v11386)
  t202 = (v11429 ^ v11427)
  t203 = (v11431 * v11427)
  t204 = (v11442 >> 0x3c)
  t205 = (v11451 >> 0x20)
  t206 = (v11453 >> (zext<64>(extract<7:0>(v11444)) & 0x3f))
  t207 = (v11460 ^ v11438)
  t208 = (v11467 * v11427)
  t209 = (v11474 ^ v11282)
  t210 = (v11485 ^ v11478)
  t211 = (v11487 | v11420)
  t212 = concat(0x0, ((v11530 == 1) ? 0x1 : 0x0))
  t213 = (v11710 ^ v11708)
  t214 = (v11712 * v11708)
  t215 = (v11723 >> 0x3c)
  t216 = (v11732 >> 0x20)
  t217 = (v11734 >> (zext<64>(extract<7:0>(v11725)) & 0x3f))
  t218 = (v11741 ^ v11719)
  t219 = (v11783 * v11708)
  t220 = (v11790 ^ v11282)
  t221 = (v11838 + v11830)
  t222 = (v11913 * v11915)
  t223 = (v11925 * v11923)
  t224 = (v11931 * v11915)
  t225 = (v11942 + v11927)
  t226 = zext<?>(v12004)
  t227 = (v12009 - v12005)
  t228 = (v12052 * v12054)
  t229 = (v12089 * v12091)
  t230 = -(v12023)
  t231 = (v12310 + v11676)
  t232 = (v12455 - v12453)
  t233 = (v12472 + v12453)
  t234 = -(v12704)
  t235 = (v12882 * v12884)
  t236 = (v12983 - v12985)
  t237 = (v12995 + v12985)
  t238 = (v13036 + v11137)
  t239 = (v13038 + v13028)
  t240 = (v11794 + v12229)
  t241 = (v13101 - v13103)
  t242 = (v13113 + v13105)
  t243 = zext<?>(v13417)
  t244 = zext<?>(v13628)
  t245 = zext<?>(v13659)
  t246 = zext<?>(v13690)
  t247 = zext<?>(v14021)
  t248 = zext<?>(v14112)
  t249 = concat(v13671, v13672, v13673, v13674, v13675, v13676, v13677, v13678)
  t250 = (v14477 & v14251)
  t251 = (v14486 >> 0x25)
  t252 = (v14497 * v14495)
  t253 = extract<127:64>((zext<?>(v14497) * 0xd4ef54a000000000))
  t254 = zext<?>(v14506)
  t255 = zext<?>(v14511)
  t256 = zext<?>(v14533)
  t257 = zext<?>(v14541)
  t258 = (v14552 * v14550)
  t259 = extract<127:64>((zext<?>(v14552) * 0x8d5d40be4ea77aa5))
  t260 = zext<?>(v14559)
  t261 = (v14554 + v14504)
  t262 = zext<?>(v14576)
  t263 = zext<?>(v14585)
  t264 = zext<?>(v14595)
  t265 = zext<?>(v14598)
  t266 = zext<?>(v14606)
  t267 = zext<?>(v14615)
  t268 = zext<?>(v14620)
  t269 = zext<?>(v14628)
  t270 = zext<?>(v14637)
  t271 = zext<?>(v14646)
  t272 = zext<?>(v14655)
  t273 = (v14663 >> 0x17)
  t274 = (v14672 >> 0x16)
  t275 = zext<?>(v14681)
  t276 = concat(0x0, ((v14698 == 1) ? 0x1 : 0x0))
  t277 = concat(0x0, (((~(v14715) & ~(v14719)) == 1) ? 0x1 : 0x0))
  t278 = zext<?>(v14723)
  t279 = zext<?>(v14734)
  t280 = zext<?>(v14739)
  t281 = zext<?>(v14747)
  t282 = zext<?>(v14756)
  t283 = zext<?>(v14765)
  t284 = (v14757 << 0x17)
  t285 = (v14656 | v14773)
  t286 = zext<?>(v14787)
  t287 = (v14795 >> 0x2e)
  t288 = zext<?>(v14804)
  t289 = (v14568 >> 0x2d)
  t290 = zext<?>(v14819)
  t291 = concat(0x0, ((v14838 == 1) ? 0x1 : 0x0))
  t292 = concat(0x0, ((v14858 == 1) ? 0x1 : 0x0))
  t293 = zext<?>(v14862)
  t294 = zext<?>(v14870)
  t295 = zext<?>(v14878)
  t296 = zext<?>(v14886)
  t297 = concat(0x0, ((v14907 == 1) ? 0x1 : 0x0))
  t298 = zext<?>(v14911)
  t299 = concat(0x0, (((~(v14928) & ~(v14932)) == 1) ? 0x1 : 0x0))
  t300 = zext<?>(v14936)
  t301 = zext<?>(v14944)
  t302 = zext<?>(v14956)
  t303 = zext<?>(v14965)
  t304 = zext<?>(v14974)
  t305 = (v14975 << 0x2e)
  t306 = (v14990 & v14780)
  t307 = (v15003 ^ v15001)
  t308 = (v15005 * v15001)
  t309 = (v15016 >> 0x3c)
  t310 = (v15025 >> 0x20)
  t311 = (v15027 >> (zext<64>(extract<7:0>(v15018)) & 0x3f))
  t312 = (v14999 | v14983)
  t313 = (v15034 ^ v15012)
  t314 = (v15059 * v15001)
  t315 = (v15072 ^ v15070)
  t316 = (v15074 * v15070)
  t317 = (v15085 >> 0x3c)
  t318 = (v15094 >> 0x20)
  t319 = (v15096 >> (zext<64>(extract<7:0>(v15087)) & 0x3f))
  t320 = (v15103 ^ v15081)
  t321 = (v15110 * v15070)
  t322 = (v15117 ^ v15066)
  t323 = (v15128 + v15121)
  t324 = (v15140 ^ v15138)
  t325 = (v15142 * v15138)
  t326 = (v15153 >> 0x3c)
  t327 = (v15162 >> 0x20)
  t328 = (v15164 >> (zext<64>(extract<7:0>(v15155)) & 0x3f))
  t329 = (v15171 ^ v15149)
  t330 = (v15178 * v15138)
  t331 = (v15185 ^ v15066)
  t332 = (v15198 ^ v15196)
  t333 = (v15200 * v15196)
  t334 = (v15211 >> 0x3c)
  t335 = (v15220 >> 0x20)
  t336 = (v15222 >> (zext<64>(extract<7:0>(v15213)) & 0x3f))
  t337 = (v15236 ^ v15189)
  t338 = (v15229 ^ v15207)
  t339 = (v15245 * v15196)
  t340 = (v15252 ^ v15066)
  t341 = (v15263 ^ v15256)
  t342 = (v15265 | v15238)
  t343 = concat(0x0, ((v15284 == 1) ? 0x1 : 0x0))
  t344 = (v14952 ^ v15288)
  t345 = (v15290 * v15288)
  t346 = (v15301 >> 0x3c)
  t347 = (v15310 >> 0x20)
  t348 = (v15312 >> (zext<64>(extract<7:0>(v15303)) & 0x3f))
  t349 = (v15319 ^ v15297)
  t350 = (v15326 * v15288)
  t351 = (v15333 ^ v15066)
  t352 = concat(0x0, ((v15359 == 1) ? 0x1 : 0x0))
  t353 = zext<?>(v15418)
  t354 = (v15419 * v15130)
  t355 = (v15599 - v15426)
  t356 = (v15601 + 0x5543a)
  t357 = (v15789 + v15426)
  t358 = (v15426 + v15617)
  t359 = (v15782 - v15821)
  t360 = (v15841 ^ v15837)
  t361 = (v15843 * v15837)
  t362 = (v15854 >> 0x3c)
  t363 = (v15863 >> 0x20)
  t364 = (v15865 >> (zext<64>(extract<7:0>(v15856)) & 0x3f))
  t365 = (v15879 + v15829)
  t366 = (v15872 ^ v15850)
  t367 = (v15889 * v15837)
  t368 = (v15902 ^ v15900)
  t369 = (v15904 * v15900)
  t370 = (v15915 >> 0x3c)
  t371 = (v15924 >> 0x20)
  t372 = (v15926 >> (zext<64>(extract<7:0>(v15917)) & 0x3f))
  t373 = (v15933 ^ v15911)
  t374 = (v15940 * v15900)
  t375 = (v15947 ^ v15896)
  t376 = (v15958 ^ v15951)
  t377 = (v15982 ^ v15980)
  t378 = (v15984 * v15980)
  t379 = (v15995 >> 0x3c)
  t380 = (v16004 >> 0x20)
  t381 = (v16006 >> (zext<64>(extract<7:0>(v15997)) & 0x3f))
  t382 = (v16013 ^ v15991)
  t383 = (v16020 * v15980)
  t384 = (v16027 ^ v15896)
  t385 = (v16038 ^ v16031)
  t386 = concat(extract<63:8>(v15881), 0x1)
  t387 = zext<?>(v16079)
  t388 = concat(extract<63:8>(v16080), 0x1)
  t389 = (v16097 - v16089)
  t390 = (v16124 | v16047)
  t391 = concat(extract<63:8>(v16047), ((v16131 == 1) ? 0x1 : 0x0))
  t392 = (v16139 ^ v16135)
  t393 = (v16141 * v16135)
  t394 = (v16152 >> 0x3c)
  t395 = (v16161 >> 0x20)
  t396 = (v16163 >> (zext<64>(extract<7:0>(v16154)) & 0x3f))
  t397 = (v16170 ^ v16148)
  t398 = (v16177 * v16135)
  t399 = concat(extract<63:8>(v16047), (((v16131 == 1) ? 0x1 : 0x0) & 0x1))
  t400 = (v16184 ^ v15896)
  t401 = (v16202 ^ v16195)
  t402 = concat(0x0, ((v16209 == 1) ? 0x1 : 0x0))
  t403 = zext<?>(v16227)
  t404 = zext<?>(v16230)
  t405 = (v16253 ^ v16251)
  t406 = (v16255 * v16251)
  t407 = (v16266 >> 0x3c)
  t408 = (v16275 >> 0x20)
  t409 = (v16277 >> (zext<64>(extract<7:0>(v16268)) & 0x3f))
  t410 = (v16284 ^ v16262)
  t411 = (v16291 * v16251)
  t412 = (v16298 ^ v15896)
  t413 = (v16302 - v16089)
  t414 = (v16309 - v16120)
  t415 = (v16336 + v16328)
  t416 = (v16338 * v16238)
  t417 = concat(extract<63:8>(v16137), 0x0)
  t418 = (v16120 + v16346)
  t419 = (v16406 + v16089)
  t420 = (v16427 - v16419)
  t421 = (v16856 - v16089)
  t422 = (v16858 - v16120)
  t423 = (v16866 - v16346)
  t424 = (v16890 + v16882)
  t425 = (v15617 + v15802)
  t426 = (v16908 + v16406)
  t427 = (v16932 + v16924)
  t428 = (v17007 | v17014)
  t429 = (v16974 * v17016)
  t430 = (v17035 - v17037)
  t431 = (v17039 * v17016)
  t432 = (v17047 + v17037)
  t433 = (v17059 | v16040)
  t434 = concat(extract<63:8>(v16734), 0x0)
  t435 = (v17061 | v15960)
  t436 = concat(extract<63:8>(v17027), ((v17094 == 0) ? 0x1 : 0x0))
  t437 = concat(extract<63:8>(v17027), (((v17094 == 0) ? 0x1 : 0x0) & 0x3c))
  t438 = zext<?>(v17148)
  t439 = (v17151 * v17072)
  t440 = (v17287 + v15802)
  t441 = (v17342 | v16107)
  t442 = (v17361 * v17344)
  t443 = (v17351 - v17369)
  t444 = (v17381 + v17373)
  t445 = (v17405 + v17403)
  t446 = (v17427 + v17369)
  t447 = (v17459 + v17451)
  t448 = (v17461 + v16946)
  t449 = extract<63:56>(v2048)
  t450 = extract<55:48>(v2048)
  t451 = extract<47:40>(v2048)
  t452 = extract<39:32>(v2048)
  t453 = extract<31:24>(v2048)
  t454 = extract<23:16>(v2048)
  t455 = extract<15:8>(v2048)
  t456 = extract<63:56>(v2050)
  t457 = extract<55:48>(v2050)
  t458 = extract<47:40>(v2050)
  t459 = extract<39:32>(v2050)
  t460 = extract<31:24>(v2050)
  t461 = extract<23:16>(v2050)
  t462 = extract<15:8>(v2050)
  t463 = extract<63:56>(v2054)
  t464 = extract<55:48>(v2054)
  t465 = extract<47:40>(v2054)
  t466 = extract<39:32>(v2054)
  t467 = extract<31:24>(v2054)
  t468 = extract<23:16>(v2054)
  t469 = extract<15:8>(v2054)
  t470 = extract<63:56>(v2058)
  t471 = extract<55:48>(v2058)
  t472 = extract<47:40>(v2058)
  t473 = extract<39:32>(v2058)
  t474 = extract<31:24>(v2058)
  t475 = extract<23:16>(v2058)
  t476 = extract<15:8>(v2058)
  t477 = extract<63:56>(v2056)
  t478 = extract<55:48>(v2056)
  t479 = extract<47:40>(v2056)
  t480 = extract<39:32>(v2056)
  t481 = extract<31:24>(v2056)
  t482 = extract<23:16>(v2056)
  t483 = extract<15:8>(v2056)
  t484 = extract<63:56>(v2051)
  t485 = extract<55:48>(v2051)
  t486 = extract<47:40>(v2051)
  t487 = extract<39:32>(v2051)
  t488 = extract<31:24>(v2051)
  t489 = extract<23:16>(v2051)
  t490 = extract<15:8>(v2051)
  t491 = extract<63:56>(v2053)
  t492 = extract<55:48>(v2053)
  t493 = extract<47:40>(v2053)
  t494 = extract<39:32>(v2053)
  t495 = extract<31:24>(v2053)
  t496 = extract<23:16>(v2053)
  t497 = extract<15:8>(v2053)
  t498 = extract<63:56>(v2055)
  t499 = extract<55:48>(v2055)
  t500 = extract<47:40>(v2055)
  t501 = extract<39:32>(v2055)
  t502 = extract<31:24>(v2055)
  t503 = extract<23:16>(v2055)
  t504 = extract<15:8>(v2055)
  t505 = extract<63:56>(v2057)
  t506 = extract<55:48>(v2057)
  t507 = extract<47:40>(v2057)
  t508 = extract<39:32>(v2057)
  t509 = extract<31:24>(v2057)
  t510 = extract<23:16>(v2057)
  t511 = extract<15:8>(v2057)
  t512 = extract<63:56>(v2403)
  t513 = extract<55:48>(v2403)
  t514 = extract<47:40>(v2403)
  t515 = extract<39:32>(v2403)
  t516 = extract<31:24>(v2403)
  t517 = extract<23:16>(v2403)
  t518 = extract<15:8>(v2403)
  t519 = extract<63:56>(v2059)
  t520 = extract<55:48>(v2059)
  t521 = extract<47:40>(v2059)
  t522 = extract<39:32>(v2059)
  t523 = extract<31:24>(v2059)
  t524 = extract<23:16>(v2059)
  t525 = extract<15:8>(v2059)
  t526 = extract<63:56>(v2049)
  t527 = extract<55:48>(v2049)
  t528 = extract<47:40>(v2049)
  t529 = extract<39:32>(v2049)
  t530 = extract<31:24>(v2049)
  t531 = extract<23:16>(v2049)
  t532 = extract<15:8>(v2049)
  t533 = extract<63:56>(v3289)
  t534 = extract<55:48>(v3289)
  t535 = extract<47:40>(v3289)
  t536 = extract<39:32>(v3289)
  t537 = extract<31:24>(v3289)
  t538 = extract<23:16>(v3289)
  t539 = extract<15:8>(v3289)
  t540 = extract<63:56>(v3302)
  t541 = extract<55:48>(v3302)
  t542 = extract<47:40>(v3302)
  t543 = extract<39:32>(v3302)
  t544 = extract<31:24>(v3302)
  t545 = extract<23:16>(v3302)
  t546 = extract<15:8>(v3302)
  t547 = extract<63:56>(v3328)
  t548 = extract<55:48>(v3328)
  t549 = extract<47:40>(v3328)
  t550 = extract<39:32>(v3328)
  t551 = extract<31:24>(v3328)
  t552 = extract<23:16>(v3328)
  t553 = extract<15:8>(v3328)
  t554 = extract<63:56>(v3354)
  t555 = extract<55:48>(v3354)
  t556 = extract<47:40>(v3354)
  t557 = extract<39:32>(v3354)
  t558 = extract<31:24>(v3354)
  t559 = extract<23:16>(v3354)
  t560 = extract<15:8>(v3354)
  t561 = extract<63:56>(v3367)
  t562 = extract<55:48>(v3367)
  t563 = extract<47:40>(v3367)
  t564 = extract<39:32>(v3367)
  t565 = extract<31:24>(v3367)
  t566 = extract<23:16>(v3367)
  t567 = extract<15:8>(v3367)
  t568 = extract<63:56>(v3380)
  t569 = extract<55:48>(v3380)
  t570 = extract<47:40>(v3380)
  t571 = extract<39:32>(v3380)
  t572 = extract<31:24>(v3380)
  t573 = extract<23:16>(v3380)
  t574 = extract<15:8>(v3380)
  t575 = extract<63:56>(v3393)
  t576 = extract<55:48>(v3393)
  t577 = extract<47:40>(v3393)
  t578 = extract<39:32>(v3393)
  t579 = extract<31:24>(v3393)
  t580 = extract<23:16>(v3393)
  t581 = extract<15:8>(v3393)
  t582 = extract<63:56>(v3406)
  t583 = extract<55:48>(v3406)
  t584 = extract<47:40>(v3406)
  t585 = extract<39:32>(v3406)
  t586 = extract<31:24>(v3406)
  t587 = extract<23:16>(v3406)
  t588 = extract<15:8>(v3406)
  t589 = extract<63:56>(v3419)
  t590 = extract<55:48>(v3419)
  t591 = extract<47:40>(v3419)
  t592 = extract<39:32>(v3419)
  t593 = extract<31:24>(v3419)
  t594 = extract<23:16>(v3419)
  t595 = extract<15:8>(v3419)
  t596 = extract<31:0>(v3722)
  t597 = (v3737 & 0xffffff)
  t598 = extract<63:56>(v3722)
  t599 = extract<55:48>(v3722)
  t600 = extract<47:40>(v3722)
  t601 = extract<39:32>(v3722)
  t602 = extract<31:24>(v3722)
  t603 = extract<23:16>(v3722)
  t604 = extract<15:8>(v3722)
  t605 = -(v3740)
  t606 = (extract<31:0>(v3761) + extract<31:0>(v3801))
  t607 = (0xffffff & v3803)
  t608 = extract<31:0>(v3844)
  t609 = -(v3820)
  t610 = (v3803 & 0xffffff)
  t611 = (extract<31:0>(v3898) & extract<31:0>(v3801))
  t612 = (v3900 | extract<31:0>(v3882))
  t613 = (v3908 + v3858)
  t614 = zext<?>(v3416)
  t615 = (v5430 - v5437)
  t616 = (v5507 - v5514)
  t617 = (v5584 - v5591)
  t618 = (extract<31:0>(v5531) & extract<31:0>(v5454))
  t619 = extract<63:56>(v5667)
  t620 = extract<55:48>(v5667)
  t621 = extract<47:40>(v5667)
  t622 = extract<39:32>(v5667)
  t623 = extract<31:24>(v5667)
  t624 = extract<23:16>(v5667)
  t625 = extract<15:8>(v5667)
  t626 = extract<63:56>(v5770)
  t627 = extract<55:48>(v5770)
  t628 = extract<47:40>(v5770)
  t629 = extract<39:32>(v5770)
  t630 = extract<31:24>(v5770)
  t631 = extract<23:16>(v5770)
  t632 = extract<15:8>(v5770)
  t633 = (v5610 & extract<31:0>(v5608))
  t634 = extract<63:56>(v6082)
  t635 = extract<55:48>(v6082)
  t636 = extract<47:40>(v6082)
  t637 = extract<39:32>(v6082)
  t638 = extract<31:24>(v6082)
  t639 = extract<23:16>(v6082)
  t640 = extract<15:8>(v6082)
  t641 = extract<63:56>(v6153)
  t642 = extract<55:48>(v6153)
  t643 = extract<47:40>(v6153)
  t644 = extract<39:32>(v6153)
  t645 = extract<31:24>(v6153)
  t646 = extract<23:16>(v6153)
  t647 = extract<15:8>(v6153)
  t648 = extract<63:56>(v6358)
  t649 = extract<55:48>(v6358)
  t650 = extract<47:40>(v6358)
  t651 = extract<39:32>(v6358)
  t652 = extract<31:24>(v6358)
  t653 = extract<23:16>(v6358)
  t654 = extract<15:8>(v6358)
  t655 = extract<63:56>(v6517)
  t656 = extract<55:48>(v6517)
  t657 = extract<47:40>(v6517)
  t658 = extract<39:32>(v6517)
  t659 = extract<31:24>(v6517)
  t660 = extract<23:16>(v6517)
  t661 = extract<15:8>(v6517)
  t662 = extract<63:56>(v6550)
  t663 = extract<55:48>(v6550)
  t664 = extract<47:40>(v6550)
  t665 = extract<39:32>(v6550)
  t666 = extract<31:24>(v6550)
  t667 = extract<23:16>(v6550)
  t668 = extract<15:8>(v6550)
  t669 = extract<63:56>(v6581)
  t670 = extract<55:48>(v6581)
  t671 = extract<47:40>(v6581)
  t672 = extract<39:32>(v6581)
  t673 = extract<31:24>(v6581)
  t674 = extract<23:16>(v6581)
  t675 = extract<15:8>(v6581)
  t676 = extract<63:56>(v7175)
  t677 = extract<55:48>(v7175)
  t678 = extract<47:40>(v7175)
  t679 = extract<39:32>(v7175)
  t680 = extract<31:24>(v7175)
  t681 = extract<23:16>(v7175)
  t682 = extract<15:8>(v7175)
  t683 = extract<63:56>(v7247)
  t684 = extract<55:48>(v7247)
  t685 = extract<47:40>(v7247)
  t686 = extract<39:32>(v7247)
  t687 = extract<31:24>(v7247)
  t688 = extract<23:16>(v7247)
  t689 = extract<15:8>(v7247)
  t690 = extract<63:56>(v7762)
  t691 = extract<55:48>(v7762)
  t692 = extract<47:40>(v7762)
  t693 = extract<39:32>(v7762)
  t694 = extract<31:24>(v7762)
  t695 = extract<23:16>(v7762)
  t696 = extract<15:8>(v7762)
  t697 = extract<31:0>(v8986)
  t698 = (v8990 & 0x7ffffff)
  t699 = (v9001 & 0x7ffffff)
  t700 = extract<63:56>(v8986)
  t701 = extract<55:48>(v8986)
  t702 = extract<47:40>(v8986)
  t703 = extract<39:32>(v8986)
  t704 = extract<31:24>(v8986)
  t705 = extract<23:16>(v8986)
  t706 = extract<15:8>(v8986)
  t707 = extract<31:0>(v9045)
  t708 = (v9063 & 0x7ffffff)
  t709 = (0x7ffffff & v9124)
  t710 = extract<31:0>(v9173)
  t711 = (v9583 - v9590)
  t712 = (extract<31:0>(v9602) & extract<31:0>(v9530))
  t713 = extract<63:56>(v9650)
  t714 = extract<55:48>(v9650)
  t715 = extract<47:40>(v9650)
  t716 = extract<39:32>(v9650)
  t717 = extract<31:24>(v9604)
  t718 = extract<23:16>(v9604)
  t719 = extract<15:8>(v9604)
  t720 = extract<63:56>(v10427)
  t721 = extract<55:48>(v10427)
  t722 = extract<47:40>(v10427)
  t723 = extract<39:32>(v10427)
  t724 = extract<31:24>(v10427)
  t725 = extract<23:16>(v10427)
  t726 = extract<15:8>(v10427)
  t727 = extract<63:56>(v10440)
  t728 = extract<55:48>(v10440)
  t729 = extract<47:40>(v10440)
  t730 = extract<39:32>(v10440)
  t731 = extract<31:24>(v10440)
  t732 = extract<23:16>(v10440)
  t733 = extract<15:8>(v10440)
  t734 = extract<63:56>(v10466)
  t735 = extract<55:48>(v10466)
  t736 = extract<47:40>(v10466)
  t737 = extract<39:32>(v10466)
  t738 = extract<31:24>(v10466)
  t739 = extract<23:16>(v10466)
  t740 = extract<15:8>(v10466)
  t741 = extract<63:56>(v10479)
  t742 = extract<55:48>(v10479)
  t743 = extract<47:40>(v10479)
  t744 = extract<39:32>(v10479)
  t745 = extract<31:24>(v10479)
  t746 = extract<23:16>(v10479)
  t747 = extract<15:8>(v10479)
  t748 = extract<63:56>(v10492)
  t749 = extract<55:48>(v10492)
  t750 = extract<47:40>(v10492)
  t751 = extract<39:32>(v10492)
  t752 = extract<31:24>(v10492)
  t753 = extract<23:16>(v10492)
  t754 = extract<15:8>(v10492)
  t755 = extract<63:56>(v10505)
  t756 = extract<55:48>(v10505)
  t757 = extract<47:40>(v10505)
  t758 = extract<39:32>(v10505)
  t759 = extract<31:24>(v10505)
  t760 = extract<23:16>(v10505)
  t761 = extract<15:8>(v10505)
  t762 = extract<63:56>(v10518)
  t763 = extract<55:48>(v10518)
  t764 = extract<47:40>(v10518)
  t765 = extract<39:32>(v10518)
  t766 = extract<31:24>(v10518)
  t767 = extract<23:16>(v10518)
  t768 = extract<15:8>(v10518)
  t769 = extract<63:56>(v10531)
  t770 = extract<55:48>(v10531)
  t771 = extract<47:40>(v10531)
  t772 = extract<39:32>(v10531)
  t773 = extract<31:24>(v10531)
  t774 = extract<23:16>(v10531)
  t775 = extract<15:8>(v10531)
  t776 = extract<63:56>(v10544)
  t777 = extract<55:48>(v10544)
  t778 = extract<47:40>(v10544)
  t779 = extract<39:32>(v10544)
  t780 = extract<31:24>(v10544)
  t781 = extract<23:16>(v10544)
  t782 = extract<15:8>(v10544)
  t783 = extract<63:56>(v11137)
  t784 = extract<55:48>(v11137)
  t785 = extract<47:40>(v11137)
  t786 = extract<39:32>(v11137)
  t787 = extract<31:24>(v11137)
  t788 = extract<23:16>(v11137)
  t789 = extract<15:8>(v11137)
  t790 = extract<63:56>(v11794)
  t791 = extract<55:48>(v11794)
  t792 = extract<47:40>(v11794)
  t793 = extract<39:32>(v11794)
  t794 = extract<31:24>(v11794)
  t795 = extract<23:16>(v11794)
  t796 = extract<15:8>(v11794)
  t797 = extract<63:56>(v11958)
  t798 = extract<55:48>(v11958)
  t799 = extract<47:40>(v11958)
  t800 = extract<39:32>(v11958)
  t801 = extract<31:24>(v11958)
  t802 = extract<23:16>(v11958)
  t803 = extract<15:8>(v11958)
  t804 = extract<63:56>(v11985)
  t805 = extract<55:48>(v11985)
  t806 = extract<47:40>(v11985)
  t807 = extract<39:32>(v11985)
  t808 = extract<31:24>(v11985)
  t809 = extract<23:16>(v11985)
  t810 = extract<15:8>(v11985)
  t811 = (extract<31:0>(v10531) * 0x769b6b77)
  t812 = extract<63:56>(v12023)
  t813 = extract<55:48>(v12023)
  t814 = extract<47:40>(v12023)
  t815 = extract<39:32>(v12023)
  t816 = extract<31:24>(v12004)
  t817 = extract<23:16>(v12004)
  t818 = extract<15:8>(v12004)
  t819 = extract<63:56>((v11794 + v12229))
  t820 = extract<55:48>((v11794 + v12229))
  t821 = extract<47:40>((v11794 + v12229))
  t822 = extract<39:32>((v11794 + v12229))
  t823 = extract<31:24>((v11794 + v12229))
  t824 = extract<23:16>((v11794 + v12229))
  t825 = extract<15:8>((v11794 + v12229))
  t826 = extract<63:56>(v12377)
  t827 = extract<55:48>(v12377)
  t828 = extract<47:40>(v12377)
  t829 = extract<39:32>(v12377)
  t830 = extract<31:24>(v12377)
  t831 = extract<23:16>(v12377)
  t832 = extract<15:8>(v12377)
  t833 = extract<63:56>(v12476)
  t834 = extract<55:48>(v12476)
  t835 = extract<47:40>(v12476)
  t836 = extract<39:32>(v12476)
  t837 = extract<31:24>(v12476)
  t838 = extract<23:16>(v12476)
  t839 = extract<15:8>(v12476)
  t840 = extract<63:56>(v12683)
  t841 = extract<55:48>(v12683)
  t842 = extract<47:40>(v12683)
  t843 = extract<39:32>(v12683)
  t844 = extract<31:24>(v12683)
  t845 = extract<23:16>(v12683)
  t846 = extract<15:8>(v12683)
  t847 = extract<63:56>(v12734)
  t848 = extract<55:48>(v12734)
  t849 = extract<47:40>(v12734)
  t850 = extract<39:32>(v12734)
  t851 = extract<63:56>(v12999)
  t852 = extract<55:48>(v12999)
  t853 = extract<47:40>(v12999)
  t854 = extract<39:32>(v12999)
  t855 = extract<31:24>(v12999)
  t856 = extract<23:16>(v12999)
  t857 = extract<15:8>(v12999)
  t858 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v13008, v13009, v13010, v13011, v13012, v13013, v13014, v13015)
  t859 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v6559, v6560, v6561, v6562, v6563, v6564, v6565, v6566)
  t860 = concat(v12778, v12779, v12780, v12781, v12782, v12783, v12784, v12785, v12743, v12744, v12745, v12746, v12747, v12748, v12749, v12750)
  t861 = concat(v12692, v12693, v12694, v12695, v12696, v12697, v12698, v12699, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t862 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v12485, v12486, v12487, v12488, v12489, v12490, v12491, v12492)
  t863 = concat(v12401, v12402, v12403, v12404, v12405, v12406, v12407, v12408, v12390, v12391, v12392, v12393, v12394, v12395, v12396, v12397)
  t864 = extract<63:56>(v13327)
  t865 = extract<55:48>(v13327)
  t866 = extract<47:40>(v13327)
  t867 = extract<39:32>(v13327)
  t868 = extract<31:24>(v13327)
  t869 = extract<23:16>(v13327)
  t870 = extract<15:8>(v13327)
  t871 = (extract<31:0>(v14488) * 0x3c9)
  t872 = (v14506 + extract<95:64>((zext<?>(v14497) * 0xd4ef54a000000000)))
  t873 = (extract<31:0>(v14251) << 0xa)
  t874 = (v14533 - extract<31:0>(v14520))
  t875 = (extract<95:64>((zext<?>(v14552) * 0x8d5d40be4ea77aa5)) + v14541)
  t876 = ((v14559 + v14511) + zext<?>(v14570))
  t877 = (v14576 & 0x3ff)
  t878 = extract<31:0>(v14568)
  t879 = (v14595 & 0x1f5952)
  t880 = (v14598 + v14598)
  t881 = extract<31:0>((v14568 + v14593))
  t882 = (v14615 & 0x7fffff)
  t883 = -(v14606)
  t884 = (v14628 + extract<31:0>(v14568))
  t885 = (v14637 + 0x1f5952)
  t886 = (v14646 & 0x7fffff)
  t887 = (extract<31:0>(v14674) & 0x790908)
  t888 = (v14620 - 0x1f5952)
  t889 = (v14655 - v14620)
  t890 = (extract<31:0>(v14665) + extract<31:0>(v14704))
  t891 = extract<31:0>((v14724 + v14732))
  t892 = (v14734 & 0x7fffff)
  t893 = (v14734 - v14681)
  t894 = (v14747 - extract<31:0>(v14721))
  t895 = (0x7fffff & v14756)
  t896 = (v14585 << 0x12)
  t897 = (extract<31:0>(v14797) | v14787)
  t898 = (extract<31:0>(v14812) & 0x23a4)
  t899 = (v14739 - 0x3c8484)
  t900 = (v14723 & 0x7fffff)
  t901 = (extract<31:0>(v14860) & extract<31:0>(v14704))
  t902 = (v14862 | extract<31:0>(v14844))
  t903 = (v14681 | extract<31:0>(v14721))
  t904 = -(v14878)
  t905 = (v14886 & 0x7fffff)
  t906 = (extract<31:0>(v14909) & extract<31:0>(v14721))
  t907 = (v14765 - v14739)
  t908 = (extract<31:0>(v14934) | v14911)
  t909 = (v14936 | v14819)
  t910 = (v14870 + v14804)
  t911 = (v14956 - v14944)
  t912 = (v14965 + 0x11d2)
  t913 = extract<63:56>(v15041)
  t914 = extract<55:48>(v15041)
  t915 = extract<47:40>(v15041)
  t916 = extract<39:32>(v15041)
  t917 = extract<31:24>(v15041)
  t918 = extract<23:16>(v15041)
  t919 = extract<15:8>(v15041)
  t920 = (v15337 - v15344)
  t921 = (extract<31:0>(v15376) & extract<31:0>(v15286))
  t922 = extract<63:56>(v15802)
  t923 = extract<55:48>(v15802)
  t924 = extract<47:40>(v15802)
  t925 = extract<39:32>(v15802)
  t926 = extract<31:24>(v15802)
  t927 = extract<23:16>(v15802)
  t928 = extract<15:8>(v15802)
  t929 = extract<63:56>(v15960)
  t930 = extract<55:48>(v15960)
  t931 = extract<47:40>(v15960)
  t932 = extract<39:32>(v15960)
  t933 = extract<31:24>(v15960)
  t934 = extract<23:16>(v15960)
  t935 = extract<15:8>(v15960)
  t936 = extract<63:56>(v16040)
  t937 = extract<55:48>(v16040)
  t938 = extract<47:40>(v16040)
  t939 = extract<39:32>(v16040)
  t940 = extract<31:24>(v16040)
  t941 = extract<23:16>(v16040)
  t942 = extract<15:8>(v16040)
  t943 = extract<31:0>(v16077)
  t944 = extract<63:56>(v16204)
  t945 = extract<55:48>(v16204)
  t946 = extract<47:40>(v16204)
  t947 = extract<39:32>(v16204)
  t948 = extract<31:24>(v16204)
  t949 = extract<23:16>(v16204)
  t950 = extract<15:8>(v16204)
  t951 = (((v16131 == 1) ? 0x1 : 0x0) & 0x1)
  t952 = zext<?>(v16226)
  t953 = (extract<31:0>(v16224) & v16227)
  t954 = extract<63:56>(v16231)
  t955 = extract<55:48>(v16231)
  t956 = extract<47:40>(v16231)
  t957 = extract<39:32>(v16231)
  t958 = extract<31:24>(v16230)
  t959 = extract<23:16>(v16230)
  t960 = extract<15:8>(v16230)
  t961 = extract<63:56>(v16120)
  t962 = extract<55:48>(v16120)
  t963 = extract<47:40>(v16120)
  t964 = extract<39:32>(v16120)
  t965 = extract<31:24>(v16120)
  t966 = extract<23:16>(v16120)
  t967 = extract<15:8>(v16120)
  t968 = extract<63:56>(v16406)
  t969 = extract<55:48>(v16406)
  t970 = extract<47:40>(v16406)
  t971 = extract<39:32>(v16406)
  t972 = extract<31:24>(v16406)
  t973 = extract<23:16>(v16406)
  t974 = extract<15:8>(v16406)
  t975 = extract<63:56>(v16645)
  t976 = extract<55:48>(v16645)
  t977 = extract<47:40>(v16645)
  t978 = extract<39:32>(v16645)
  t979 = extract<31:24>(v16645)
  t980 = extract<23:16>(v16645)
  t981 = extract<15:8>(v16645)
  t982 = extract<63:56>(v16734)
  t983 = extract<55:48>(v16734)
  t984 = extract<47:40>(v16734)
  t985 = extract<39:32>(v16734)
  t986 = extract<31:24>(v16734)
  t987 = extract<23:16>(v16734)
  t988 = extract<15:8>(v16734)
  t989 = extract<63:56>(v16946)
  t990 = extract<55:48>(v16946)
  t991 = extract<47:40>(v16946)
  t992 = extract<39:32>(v16946)
  t993 = extract<31:24>(v16946)
  t994 = extract<23:16>(v16946)
  t995 = extract<15:8>(v16946)
  t996 = extract<63:56>(v17027)
  t997 = extract<55:48>(v17027)
  t998 = extract<47:40>(v17027)
  t999 = extract<39:32>(v17027)
  t1000 = extract<31:24>(v17027)
  t1001 = extract<23:16>(v17027)
  t1002 = extract<15:8>(v17027)
  t1003 = extract<63:56>(v17051)
  t1004 = extract<55:48>(v17051)
  t1005 = extract<47:40>(v17051)
  t1006 = extract<39:32>(v17051)
  t1007 = extract<31:24>(v17051)
  t1008 = extract<23:16>(v17051)
  t1009 = extract<15:8>(v17051)
  t1010 = (((v17094 == 0) ? 0x1 : 0x0) & 0x3c)
  t1011 = zext<?>(v17147)
  t1012 = extract<63:56>(v17162)
  t1013 = extract<55:48>(v17162)
  t1014 = extract<47:40>(v17162)
  t1015 = extract<39:32>(v17162)
  t1016 = extract<31:24>(v17162)
  t1017 = extract<23:16>(v17162)
  t1018 = extract<15:8>(v17162)
  t1019 = extract<63:56>(v17295)
  t1020 = extract<55:48>(v17295)
  t1021 = extract<47:40>(v17295)
  t1022 = extract<39:32>(v17295)
  t1023 = extract<31:24>(v17295)
  t1024 = extract<23:16>(v17295)
  t1025 = extract<15:8>(v17295)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fd58a1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c6b1bc: mov rbp, rsp
    rbp = v2770;

    // 0x140c6b1c6: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x140c6b1ce: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x140c6b1da: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x140c6b217: mov rax, rsi
    rax = v2860;

    // 0x140c6b228: mov rcx, r9
    rcx = v2877;

    // 0x140c6b252: mov r11, rax
    r11 = v2928;

    // 0x140c6b255: xor r11, r10
    r11 = v2930;

    // 0x140c6b25c: mov rcx, r11
    rcx = v2941;

    // 0x140c6b263: mov r14, r11
    r14 = v2941;

    // 0x140c6b26d: add r8, rsi
    r8 = v2909;

    // 0x140c6b281: mov r11, rax
    r11 = v2928;

    // 0x140c6b284: mov rdx, rax
    rdx = v2928;

    // 0x140c6b287: xor r11, r10
    r11 = v2989;

    // 0x140c6b28e: mov rcx, r11
    rcx = v3002;

    // 0x140c6b295: mov rsi, r11
    rsi = v3002;

    // 0x140c6b2f0: mov rdi, r12
    rdi = v2673;

    // 0x140c6b2f3: mov r12, rdx
    r12 = v2993;

    // 0x140c6b2f6: mov rax, rdx
    rax = v2993;

    // 0x140c6b2fd: xor r12, r14
    r12 = v3107;

    // 0x140c6b304: mov rcx, r12
    rcx = v3133;

    // 0x140c6b30b: mov r13, r12
    r13 = v3133;

    // 0x140c6b33b: or rcx, r15
    rcx = v3087;

    // 0x140c6b34c: mov r13, rax
    r13 = v3113;

    // 0x140c6b34f: xor r13, r15
    r13 = v3225;

    // 0x140c6b356: mov rcx, r13
    rcx = v3236;

    // 0x140c6b35d: mov r12, r13
    r12 = v3236;

    // 0x140c6b36b: mov rcx, qword ptr [rdi]
    rcx = v2710;

    // 0x140c6b375: mov rcx, qword ptr [rdi + 8]
    rcx = v2048;

    // 0x140c6b380: mov rcx, qword ptr [rdi + 0x30]
    rcx = v2050;

    // 0x140c6b390: mov rcx, qword ptr [rdi + 0x88]
    rcx = v2058;

    // 0x140c6b39b: mov rcx, qword ptr [rdi + 0xc0]
    rcx = v2390;

    // 0x140c6b3a9: mov rcx, qword ptr [rdi + 0xe8]
    rcx = v2051;

    // 0x140c6b3b7: mov rcx, qword ptr [rdi + 0x100]
    rcx = v2055;

    // 0x140c6b3c5: mov rcx, qword ptr [rdi + 0x120]
    rcx = v2057;

    // 0x140c6b3d3: mov rdx, qword ptr [rdi + 0x150]
    rdx = v2403;

    // 0x140c6b3e1: mov rcx, qword ptr [rdi + 0x158]
    rcx = v2059;

    // 0x140c6b3ec: mov rcx, qword ptr [rdi + 0x170]
    rcx = v2049;

    // 0x140c6b404: mov rax, qword ptr [rbp - 0x10]
    rax = v2794;

    // 0x140c6b43e: imul rcx, rax
    rcx = v3502;

    // 0x140c6b44c: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2792;

    // 0x140c6b456: mov r12, qword ptr [rbp - 0x38]
    r12 = v2860;

    // 0x140c6b45e: add r11, rbx
    r11 = v3545;

    // 0x140c6b479: mov r13, qword ptr [rbp - 0x40]
    r13 = v2807;

    // 0x140c6b493: imul r10, rax
    r10 = v3601;

    // 0x140c6b4a4: add rcx, r8
    rcx = v3637;

    // 0x140c6b4ff: imul rax, qword ptr [rbp - 0x30]
    rax = t1;

    // 0x140c6b50f: lea r8d, [rax + rcx]
    r8 = t2;

    // 0x140c6b513: and r8d, edi
    r8 = t3;

    // 0x140c6b516: mov r9, rax
    r9 = v3722;

    // 0x140c6b520: shr r9, 0x18
    r9 = t4;

    // 0x140c6b524: mov r11, rcx
    r11 = v3716;

    // 0x140c6b536: seta bl
    rbx = t5;

    // 0x140c6b539: add r9d, ebx
    r9 = t6;

    // 0x140c6b53c: add r11d, r9d
    r11 = t6;

    // 0x140c6b53f: and edi, r11d
    rdi = t7;

    // 0x140c6b542: shl r11, 0x18
    r11 = t8;

    // 0x140c6b546: or r8, r11
    r8 = t9;

    // 0x140c6b549: mov r10, rax
    r10 = v3722;

    // 0x140c6b54c: shr r10, 0x30
    r10 = t10;

    // 0x140c6b554: add ecx, r10d
    rcx = t11;

    // 0x140c6b55d: seta r10b
    r10 = t12;

    // 0x140c6b56b: sete r11b
    r11 = t13;

    // 0x140c6b56f: and r11d, ebx
    r11 = t14;

    // 0x140c6b572: or r11d, r10d
    r11 = t15;

    // 0x140c6b575: add r11d, ecx
    r11 = t16;

    // 0x140c6b582: and rdi, r8
    rdi = t17;

    // 0x140c6b585: shl r11, 0x30
    r11 = t18;

    // 0x140c6b590: sub rdi, r15
    rdi = t19;

    // 0x140c6b593: add rdi, r11
    rdi = t20;

    // 0x140c6b5a0: mov rax, qword ptr [rbp - 0x68]
    rax = v3315;

    // 0x140c6b5a4: mov r10, rax
    r10 = v3961;

    // 0x140c6b5ae: mov rcx, r10
    rcx = v3972;

    // 0x140c6b5b5: mov r8, r10
    r8 = v3972;

    // 0x140c6b5cc: mov r11, rax
    r11 = v3961;

    // 0x140c6b5cf: mov rdx, rax
    rdx = v3961;

    // 0x140c6b5d9: mov rcx, r11
    rcx = v4021;

    // 0x140c6b5e0: mov rax, r11
    rax = v4021;

    // 0x140c6b5ff: mov r10, rdx
    r10 = v4012;

    // 0x140c6b609: mov rcx, r10
    rcx = v4076;

    // 0x140c6b610: mov r11, r10
    r11 = v4076;

    // 0x140c6b63b: mov r11, rdx
    r11 = v4012;

    // 0x140c6b645: mov rcx, r11
    rcx = v4143;

    // 0x140c6b64c: mov rbx, r11
    rbx = v4143;

    // 0x140c6b697: mov r11, rdx
    r11 = v4012;

    // 0x140c6b6a1: mov rcx, r11
    rcx = v4258;

    // 0x140c6b6a8: mov r14, r11
    r14 = v4258;

    // 0x140c6b6d7: mov rdx, rax
    rdx = v4321;

    // 0x140c6b6e8: mov r8, qword ptr [rbp - 0x18]
    r8 = v2993;

    // 0x140c6b6ec: xor r8, rax
    r8 = v4341;

    // 0x140c6b6f3: mov rcx, r8
    rcx = v4352;

    // 0x140c6b6fa: mov rdi, r8
    rdi = v4352;

    // 0x140c6b719: mov rax, rdi
    rax = v4392;

    // 0x140c6b71c: sub rax, r9
    rax = v4414;

    // 0x140c6b736: mov rsi, r10
    rsi = v4315;

    // 0x140c6b739: xor rsi, rdx
    rsi = v4434;

    // 0x140c6b740: mov rcx, rsi
    rcx = v4445;

    // 0x140c6b747: mov rax, rsi
    rax = v4445;

    // 0x140c6b751: imul rbx, qword ptr [rbp - 0x58]
    rbx = v4426;

    // 0x140c6b756: add rbx, r9
    rbx = v4474;

    // 0x140c6b76a: mov rdi, r10
    rdi = v4315;

    // 0x140c6b76d: xor rdi, rsi
    rdi = v4497;

    // 0x140c6b774: mov rcx, rdi
    rcx = v4508;

    // 0x140c6b77b: mov rdx, rdi
    rdx = v4508;

    // 0x140c6b799: mov rdi, r10
    rdi = v4315;

    // 0x140c6b79c: xor rdi, rsi
    rdi = v4555;

    // 0x140c6b7a3: mov rcx, rdi
    rcx = v4566;

    // 0x140c6b7aa: mov r8, rdi
    r8 = v4566;

    // 0x140c6b7c1: mov rdx, rcx
    rdx = v4597;

    // 0x140c6b807: mov rcx, rdx
    rcx = v4604;

    // 0x140c6b81a: mov rdi, r10
    rdi = v4315;

    // 0x140c6b81d: xor rdi, rsi
    rdi = v4702;

    // 0x140c6b824: mov rcx, rdi
    rcx = v4713;

    // 0x140c6b82b: mov r8, rdi
    r8 = v4713;

    // 0x140c6b85b: mov r8, rcx
    r8 = v4794;

    // 0x140c6b868: mov rdi, r10
    rdi = v4315;

    // 0x140c6b86b: xor rdi, rsi
    rdi = v4798;

    // 0x140c6b872: mov rcx, rdi
    rcx = v4809;

    // 0x140c6b879: mov r9, rdi
    r9 = v4809;

    // 0x140c6b889: mov r11, r8
    r11 = v4840;

    // 0x140c6b8a1: mov rdx, r9
    rdx = v4871;

    // 0x140c6b8a7: sub rdx, r14
    rdx = v4891;

    // 0x140c6b8b4: mov rdi, r10
    rdi = v4315;

    // 0x140c6b8b7: mov r8, r10
    r8 = v4315;

    // 0x140c6b8ba: xor r8, rsi
    r8 = v4907;

    // 0x140c6b8c1: mov rcx, r8
    rcx = v4920;

    // 0x140c6b8c8: mov rax, r8
    rax = v4920;

    // 0x140c6b8f0: mov rsi, rdi
    rsi = v4909;

    // 0x140c6b8f3: xor rsi, rdx
    rsi = v4970;

    // 0x140c6b8fa: mov rcx, rsi
    rcx = v4981;

    // 0x140c6b901: mov r8, rsi
    r8 = v4981;

    // 0x140c6b92c: mov r8, rdi
    r8 = v4909;

    // 0x140c6b92f: xor r8, rsi
    r8 = v5037;

    // 0x140c6b936: mov rcx, r8
    rcx = v5048;

    // 0x140c6b93d: mov r9, r8
    r9 = v5048;

    // 0x140c6b962: or rcx, rdx
    rcx = v5030;

    // 0x140c6b972: mov r8, rdi
    r8 = v4909;

    // 0x140c6b979: xor r8, rsi
    r8 = v5117;

    // 0x140c6b980: mov rcx, r8
    rcx = v5139;

    // 0x140c6b987: mov r9, r8
    r9 = v5139;

    // 0x140c6b9c5: mov rsi, rdi
    rsi = v4909;

    // 0x140c6b9c8: xor rsi, rdx
    rsi = v5216;

    // 0x140c6b9cf: mov rcx, rsi
    rcx = v5227;

    // 0x140c6b9d6: mov r8, rsi
    r8 = v5227;

    // 0x140c6b9f4: mov rax, r8
    rax = v5285;

    // 0x140c6b9f7: sub rax, r14
    rax = v5293;

    // 0x140c6b9fa: sub rax, r10
    rax = v5295;

    // 0x140c6b9fd: movzx r9d, byte ptr [rbp - 0x70]
    r9 = t21;

    // 0x140c6ba0c: mov r15, r9
    r15 = v5312;

    // 0x140c6ba0f: xor r15, r11
    r15 = t22;

    // 0x140c6ba12: imul r15, r11
    r15 = t23;

    // 0x140c6ba16: mov rcx, r15
    rcx = v5325;

    // 0x140c6ba19: shr rcx, 0x3c
    rcx = t24;

    // 0x140c6ba1d: mov rdx, r15
    rdx = v5325;

    // 0x140c6ba20: shr rdx, 0x20
    rdx = t25;

    // 0x140c6ba24: shr rdx, cl
    rdx = t26;

    // 0x140c6ba34: xor rdx, r15
    rdx = t27;

    // 0x140c6ba37: imul rdx, r11
    rdx = t28;

    // 0x140c6ba45: mov r15, r9
    r15 = v5312;

    // 0x140c6ba48: xor r15, r11
    r15 = t29;

    // 0x140c6ba4b: imul r15, r11
    r15 = t30;

    // 0x140c6ba4f: mov rcx, r15
    rcx = v5386;

    // 0x140c6ba52: shr rcx, 0x3c
    rcx = t31;

    // 0x140c6ba56: mov rax, r15
    rax = v5386;

    // 0x140c6ba59: shr rax, 0x20
    rax = t32;

    // 0x140c6ba5d: shr rax, cl
    rax = t33;

    // 0x140c6ba60: xor rax, r15
    rax = t34;

    // 0x140c6ba63: imul rax, r11
    rax = t35;

    // 0x140c6ba6b: xor rdx, rax
    rdx = t36;

    // 0x140c6ba7e: sete r11b
    r11 = t37;

    // 0x140c6ba8c: mov r15, r9
    r15 = v5312;

    // 0x140c6ba8f: xor r15, rdx
    r15 = t38;

    // 0x140c6ba92: imul r15, rdx
    r15 = t39;

    // 0x140c6ba96: mov rcx, r15
    rcx = v5467;

    // 0x140c6ba99: shr rcx, 0x3c
    rcx = t40;

    // 0x140c6ba9d: mov r12, r15
    r12 = v5467;

    // 0x140c6baa0: shr r12, 0x20
    r12 = t41;

    // 0x140c6baa4: shr r12, cl
    r12 = t42;

    // 0x140c6baa7: xor r12, r15
    r12 = t43;

    // 0x140c6baaa: imul r12, rdx
    r12 = t44;

    // 0x140c6baae: xor r12, rax
    r12 = t45;

    // 0x140c6bac0: sete dl
    rdx = t46;

    // 0x140c6bacd: mov r15, r9
    r15 = v5312;

    // 0x140c6bad0: xor r15, rsi
    r15 = t47;

    // 0x140c6bad3: imul r15, rsi
    r15 = t48;

    // 0x140c6bad7: mov rcx, r15
    rcx = v5544;

    // 0x140c6bada: shr rcx, 0x3c
    rcx = t49;

    // 0x140c6bade: mov r12, r15
    r12 = v5544;

    // 0x140c6bae1: shr r12, 0x20
    r12 = t50;

    // 0x140c6bae5: shr r12, cl
    r12 = t51;

    // 0x140c6bae8: xor r12, r15
    r12 = t52;

    // 0x140c6baeb: imul r12, rsi
    r12 = t53;

    // 0x140c6baef: xor r12, rax
    r12 = t54;

    // 0x140c6bb02: sete r15b
    r15 = t55;

    // 0x140c6bb06: and edx, r11d
    rdx = t56;

    // 0x140c6bb13: xor r9, r11
    r9 = t57;

    // 0x140c6bb16: imul r9, r11
    r9 = t58;

    // 0x140c6bb1a: mov rcx, r9
    rcx = v5627;

    // 0x140c6bb1d: shr rcx, 0x3c
    rcx = t59;

    // 0x140c6bb21: mov rsi, r9
    rsi = v5627;

    // 0x140c6bb24: shr rsi, 0x20
    rsi = t60;

    // 0x140c6bb28: shr rsi, cl
    rsi = t61;

    // 0x140c6bb2b: xor rsi, r9
    rsi = t62;

    // 0x140c6bb2e: imul rsi, r11
    rsi = t63;

    // 0x140c6bb32: xor rsi, rax
    rsi = t64;

    // 0x140c6bb35: mov rcx, rsi
    rcx = v5667;

    // 0x140c6bb38: mov r11, rsi
    r11 = v5667;

    // 0x140c6bb42: sub rcx, rbx
    rcx = t65;

    // 0x140c6bb45: sub rcx, r14
    rcx = v5689;

    // 0x140c6bb48: sub rcx, r10
    rcx = v5697;

    // 0x140c6bb4b: sub rcx, rdi
    rcx = v5705;

    // 0x140c6bb58: add rax, rcx
    rax = t66;

    // 0x140c6bb5b: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2860;

    // 0x140c6bb64: mov r9, rcx
    r9 = v5740;

    // 0x140c6bb67: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2807;

    // 0x140c6bb76: mov r12, r11
    r12 = v5676;

    // 0x140c6bb83: and edx, r15d
    rdx = t67;

    // 0x140c6bb8a: mov r15, r9
    r15 = v5747;

    // 0x140c6bb91: add r8, r12
    r8 = t68;

    // 0x140c6bb94: sub r8, r14
    r8 = v5810;

    // 0x140c6bb97: sub r8, r10
    r8 = v5818;

    // 0x140c6bb9a: sub r8, rdi
    r8 = v5826;

    // 0x140c6bb9d: sub r8, rax
    r8 = v5834;

    // 0x140c6bbaa: add rcx, r8
    rcx = t69;

    // 0x140c6bbb4: add rbx, r14
    rbx = v5860;

    // 0x140c6bbb7: add rbx, r10
    rbx = v5868;

    // 0x140c6bbba: add rbx, rdi
    rbx = v5876;

    // 0x140c6bbbd: add rbx, rax
    rbx = v5884;

    // 0x140c6bbcd: mov r8, r13
    r8 = v5209;

    // 0x140c6bbdb: mov r10, rdx
    r10 = v5923;

    // 0x140c6bbe5: add rax, rcx
    rax = v5902;

    // 0x140c6bbe8: mov rbx, rax
    rbx = v5947;

    // 0x140c6bbfc: mov r12, rsi
    r12 = v5749;

    // 0x140c6bc0f: xor rcx, qword ptr [rbp - 0xd0]
    rcx = t70;

    // 0x140c6bc20: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3289;

    // 0x140c6bc27: imul rsi, r11
    rsi = t71;

    // 0x140c6bc2b: sub rsi, rcx
    rsi = t72;

    // 0x140c6bc2e: mov r9, qword ptr [rbp - 0x58]
    r9 = v3495;

    // 0x140c6bc32: imul rsi, r9
    rsi = v6004;

    // 0x140c6bc36: mov r13, qword ptr [rbp - 0x18]
    r13 = v4840;

    // 0x140c6bc3a: mov rdx, r13
    rdx = v6018;

    // 0x140c6bc3d: mov r14, qword ptr [rbp - 0x48]
    r14 = v4674;

    // 0x140c6bc41: or rdx, r14
    rdx = v6022;

    // 0x140c6bc44: or rdx, r8
    rdx = v5910;

    // 0x140c6bc47: mov rax, r10
    rax = v5934;

    // 0x140c6bc4a: or rax, r15
    rax = v5797;

    // 0x140c6bc4d: or rdx, rax
    rdx = v6040;

    // 0x140c6bc50: sub r11, rcx
    r11 = t73;

    // 0x140c6bc53: sub r11, rsi
    r11 = t74;

    // 0x140c6bc56: add rsi, rcx
    rsi = t75;

    // 0x140c6bc5d: add r11, rsi
    r11 = v6070;

    // 0x140c6bc6d: mov r8, qword ptr [rbp - 0x20]
    r8 = v3302;

    // 0x140c6bc71: sub r8, rsi
    r8 = t76;

    // 0x140c6bc7e: add rdi, r8
    rdi = t77;

    // 0x140c6bc8e: mov rsi, rdx
    rsi = v6047;

    // 0x140c6bc91: or rsi, r9
    rsi = v6012;

    // 0x140c6bc98: imul rdi, rsi
    rdi = v6111;

    // 0x140c6bc9c: add r8, rdi
    r8 = t78;

    // 0x140c6bc9f: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4776;

    // 0x140c6bcad: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4909;

    // 0x140c6bcb1: mov r10, qword ptr [rbp - 0x68]
    r10 = v3315;

    // 0x140c6bcbf: mov r15, qword ptr [rbp - 0x50]
    r15 = v3109;

    // 0x140c6bcd7: mov r11, r14
    r11 = v6022;

    // 0x140c6bcdd: mov r14, qword ptr [rbp - 0x10]
    r14 = v5209;

    // 0x140c6bce1: or rdi, r14
    rdi = v6244;

    // 0x140c6bce4: or rdi, rax
    rdi = v6040;

    // 0x140c6bceb: add rdi, r10
    rdi = v6172;

    // 0x140c6bd0c: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3328;

    // 0x140c6bd10: add rbx, r8
    rbx = t79;

    // 0x140c6bd13: add r8, qword ptr [rbp - 0xd8]
    r8 = t80;

    // 0x140c6bd27: mov rdi, rbx
    rdi = v6304;

    // 0x140c6bd2a: imul rdi, r9
    rdi = v6330;

    // 0x140c6bd2e: mov r10, r9
    r10 = v6012;

    // 0x140c6bd31: sub r8, rdi
    r8 = t81;

    // 0x140c6bd38: add rdi, rsi
    rdi = t82;

    // 0x140c6bd3b: add rdi, r8
    rdi = v6350;

    // 0x140c6bd45: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3478;

    // 0x140c6bd4c: or rdi, r11
    rdi = v6235;

    // 0x140c6bd4f: or rdi, qword ptr [rbp - 0x108]
    rdi = v3196;

    // 0x140c6bd56: or rdi, qword ptr [rbp - 0x128]
    rdi = v3094;

    // 0x140c6bd5d: or rdi, r13
    rdi = v6018;

    // 0x140c6bd60: or rdi, r14
    rdi = v6244;

    // 0x140c6bd63: or rdi, rax
    rdi = v6040;

    // 0x140c6bd7e: add rdi, rax
    rdi = v6427;

    // 0x140c6bd81: mov rax, qword ptr [rbp - 0x28]
    rax = v2792;

    // 0x140c6bdaa: mov rdi, r12
    rdi = v5970;

    // 0x140c6bdb7: mov rax, qword ptr [rbp - 0x110]
    rax = v3354;

    // 0x140c6bdbe: sub rax, rsi
    rax = t83;

    // 0x140c6bdc1: mov r9, qword ptr [rbp - 0x20]
    r9 = v6131;

    // 0x140c6bdc5: imul rax, r9
    rax = v6503;

    // 0x140c6bdc9: add rax, rsi
    rax = t84;

    // 0x140c6bdd3: mov rax, qword ptr [rbp - 0x118]
    rax = v3367;

    // 0x140c6bdda: sub rax, rcx
    rax = t85;

    // 0x140c6bddd: imul rax, r9
    rax = v6538;

    // 0x140c6bde1: add rax, rcx
    rax = t86;

    // 0x140c6bdf5: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3380;

    // 0x140c6bdfc: imul rax, rcx
    rax = t87;

    // 0x140c6be04: add rax, rcx
    rax = v6571;

    // 0x140c6be0e: mov rax, qword ptr [rbp - 0xf0]
    rax = v4392;

    // 0x140c6be26: mov rax, r10
    rax = v6336;

    // 0x140c6be29: imul r15, r10
    r15 = v6612;

    // 0x140c6be46: add rcx, r11
    rcx = v6632;

    // 0x140c6be49: imul rcx, r10
    rcx = v6634;

    // 0x140c6be51: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3406;

    // 0x140c6be55: imul rax, rsi
    rax = v6657;

    // 0x140c6be63: imul r8, rax
    r8 = t88;

    // 0x140c6be71: mov r12, qword ptr [rbp - 0x60]
    r12 = v4909;

    // 0x140c6be75: mov rbx, r12
    rbx = v6671;

    // 0x140c6be78: xor rbx, r9
    rbx = v6669;

    // 0x140c6be7f: mov rcx, rbx
    rcx = v6682;

    // 0x140c6be86: mov r14, rbx
    r14 = v6682;

    // 0x140c6be9a: imul r10, rax
    r10 = t89;

    // 0x140c6beaf: mov rbx, r12
    rbx = v6671;

    // 0x140c6beb2: xor rbx, rax
    rbx = v6728;

    // 0x140c6beb9: mov rcx, rbx
    rcx = v6739;

    // 0x140c6bec0: mov r14, rbx
    r14 = v6739;

    // 0x140c6bed3: mov rdx, rdi
    rdx = v6473;

    // 0x140c6bede: mov r9, r10
    r9 = v6713;

    // 0x140c6bee1: mov rbx, rsi
    rbx = v6657;

    // 0x140c6bee4: sub r9, rsi
    r9 = t90;

    // 0x140c6bee7: add r8, rsi
    r8 = t91;

    // 0x140c6beea: and rbx, 0xffffffffffffff00
    rbx = t92;

    // 0x140c6bef5: add r14, rbx
    r14 = t93;

    // 0x140c6bf00: or r13, rbx
    r13 = t94;

    // 0x140c6bf10: add r14, r9
    r14 = t95;

    // 0x140c6bf18: sub r10, r14
    r10 = v6713;

    // 0x140c6bf2a: imul r13, rax
    r13 = t96;

    // 0x140c6bf2e: sub r9, r14
    r9 = v6809;

    // 0x140c6bf31: add r13, r9
    r13 = t97;

    // 0x140c6bf34: sub r13, r10
    r13 = v6913;

    // 0x140c6bf3c: add rsi, r9
    rsi = t98;

    // 0x140c6bf3f: sub rsi, r10
    rsi = v6933;

    // 0x140c6bf42: sub rsi, r13
    rsi = v6941;

    // 0x140c6bf4f: mov rdx, r12
    rdx = v6671;

    // 0x140c6bf52: xor rdx, rbx
    rdx = v6957;

    // 0x140c6bf59: mov rcx, rdx
    rcx = v6968;

    // 0x140c6bf60: mov rax, rdx
    rax = v6968;

    // 0x140c6bf74: add rdi, rsi
    rdi = t99;

    // 0x140c6bf88: xor r12, rdx
    r12 = v7018;

    // 0x140c6bf8f: mov rcx, r12
    rcx = v7027;

    // 0x140c6bf96: mov rsi, r12
    rsi = v7027;

    // 0x140c6bfc5: add rax, r9
    rax = t100;

    // 0x140c6bfc8: mov r12, qword ptr [rbp - 0x38]
    r12 = v5747;

    // 0x140c6bfd0: sub rax, r10
    rax = v7089;

    // 0x140c6bfd3: sub rax, r13
    rax = v7103;

    // 0x140c6bfd6: sub rax, rdi
    rax = v7111;

    // 0x140c6bfe3: add rcx, rax
    rcx = t101;

    // 0x140c6bfe6: add r8, r14
    r8 = v6817;

    // 0x140c6bfe9: add r8, r10
    r8 = v7137;

    // 0x140c6bfec: add r8, r13
    r8 = v7145;

    // 0x140c6bfef: add r8, rdi
    r8 = v7153;

    // 0x140c6bff2: mov r14, qword ptr [rbp - 0xb0]
    r14 = v5923;

    // 0x140c6bffd: add r8, rcx
    r8 = v7161;

    // 0x140c6c000: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3109;

    // 0x140c6c015: mov rax, qword ptr [rbp - 0x40]
    rax = v2807;

    // 0x140c6c024: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6475;

    // 0x140c6c02b: mov rax, qword ptr [rbp - 0x130]
    rax = v3419;

    // 0x140c6c032: sub rax, rdi
    rax = v7233;

    // 0x140c6c035: imul rax, qword ptr [rbp - 0x20]
    rax = v7235;

    // 0x140c6c03a: add rax, rdi
    rax = v7243;

    // 0x140c6c044: mov r10, qword ptr [rbp - 0x90]
    r10 = v3276;

    // 0x140c6c04b: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4203;

    // 0x140c6c066: mov r13, qword ptr [rbp - 0x48]
    r13 = v4674;

    // 0x140c6c06e: add r15, rax
    r15 = v6622;

    // 0x140c6c075: mov r8, qword ptr [rbp - 0x100]
    r8 = v4871;

    // 0x140c6c08c: mov r9, qword ptr [rbp - 0xe0]
    r9 = v5267;

    // 0x140c6c099: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4840;

    // 0x140c6c0a1: mov rdi, r9
    rdi = v7344;

    // 0x140c6c0a4: sub rdi, rsi
    rdi = v7358;

    // 0x140c6c0b4: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v5667;

    // 0x140c6c0bb: sub rdi, rdx
    rdi = t102;

    // 0x140c6c0be: mov r15, qword ptr [rbp - 0x10]
    r15 = v5209;

    // 0x140c6c0c6: sub rdi, rsi
    rdi = v7380;

    // 0x140c6c0c9: sub rdi, r8
    rdi = v7394;

    // 0x140c6c0d6: add rdx, rdi
    rdx = t103;

    // 0x140c6c0d9: add r9, qword ptr [rbp - 0xc8]
    r9 = t104;

    // 0x140c6c0e4: sub r9, rsi
    r9 = v7420;

    // 0x140c6c0e7: sub r9, r8
    r9 = v7432;

    // 0x140c6c0ea: sub r9, rdx
    r9 = v7440;

    // 0x140c6c0f7: add rdi, r9
    rdi = t105;

    // 0x140c6c0fa: add rax, rcx
    rax = v7272;

    // 0x140c6c0fd: add rax, rsi
    rax = v7466;

    // 0x140c6c100: add rax, r8
    rax = v7474;

    // 0x140c6c103: add rax, rdx
    rax = v7482;

    // 0x140c6c117: add rcx, rdi
    rcx = v7500;

    // 0x140c6c11a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3109;

    // 0x140c6c125: mov r9, qword ptr [rbp - 0x88]
    r9 = v3341;

    // 0x140c6c12c: mov rcx, r10
    rcx = v7266;

    // 0x140c6c146: mov r10, rdx
    r10 = v7520;

    // 0x140c6c149: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6642;

    // 0x140c6c161: sub r11, rax
    r11 = v7570;

    // 0x140c6c175: sub r11, rcx
    r11 = v7592;

    // 0x140c6c194: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4321;

    // 0x140c6c19c: sub r11, rdi
    r11 = v7614;

    // 0x140c6c1a6: sub r11, r8
    r11 = v7638;

    // 0x140c6c1b0: add rdx, r9
    rdx = v7533;

    // 0x140c6c1b6: add rdx, rax
    rdx = v7686;

    // 0x140c6c1b9: add rdx, rcx
    rdx = v7694;

    // 0x140c6c1bc: add rdx, rdi
    rdx = v7702;

    // 0x140c6c1bf: add rdx, r8
    rdx = v7710;

    // 0x140c6c1c2: add rdx, r11
    rdx = v7718;

    // 0x140c6c1d9: mov r12, r10
    r12 = v7566;

    // 0x140c6c1e3: pop rbp
    rbp = v2057;

    // 0x141475d67: mov rbp, rsp
    rbp = v7767;

    // 0x141475d71: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v6439;

    // 0x141475d79: mov r9, qword ptr [r12 + 0x198]
    r9 = v7512;

    // 0x141475da0: mov r14, r15
    r14 = v7795;

    // 0x141475db0: mov rdi, r15
    rdi = v7795;

    // 0x141475dca: mov rdi, rcx
    rdi = v7875;

    // 0x141475ddf: mov r13, rcx
    r13 = v7901;

    // 0x141475df5: mov r10, rdi
    r10 = v7882;

    // 0x141475e0d: mov r11, rcx
    r11 = v7953;

    // 0x141475e3d: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141475e4d: mov rcx, rsi
    rcx = v8017;

    // 0x141475e62: mov rax, rcx
    rax = v8045;

    // 0x141475e68: mov rbx, rax
    rbx = v8056;

    // 0x141475e7d: sub rcx, r11
    rcx = v8077;

    // 0x141475e95: mov r8, r9
    r8 = v7791;

    // 0x141475eb2: add rax, rbx
    rax = v8061;

    // 0x141475ec4: add rsi, rsi
    rsi = v8153;

    // 0x141475ed1: lea r11, [rax + rdi]
    r11 = v8168;

    // 0x141475ed5: mov r10, r11
    r10 = v8170;

    // 0x141475ed8: sub r11, rsi
    r11 = v8170;

    // 0x141475edb: mov rsi, rax
    rsi = v8135;

    // 0x141475f1f: mov rax, rdx
    rax = v8282;

    // 0x141475f43: add rax, rdx
    rax = v8330;

    // 0x141475f4a: mov r9, r15
    r9 = v7795;

    // 0x141475f64: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7832;

    // 0x141475f7f: mov rax, r15
    rax = v8411;

    // 0x141475faa: mov rax, r15
    rax = v8411;

    // 0x141475fda: mov rcx, r15
    rcx = v8411;

    // 0x14147600d: mov rcx, r15
    rcx = v8411;

    // 0x14147602d: mov rdi, rsi
    rdi = v8374;

    // 0x141476041: mov rax, r15
    rax = v8411;

    // 0x141476062: mov rsi, rdx
    rsi = v8357;

    // 0x14147607b: mov rcx, r15
    rcx = v8411;

    // 0x141476085: mov rdx, r13
    rdx = v7903;

    // 0x1414760a2: mov r14, rdi
    r14 = v8692;

    // 0x1414760c3: mov r9, r8
    r9 = v8117;

    // 0x1414760e8: mov rax, r15
    rax = v8411;

    // 0x1414760f9: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x141476107: mov edx, edi
    rdx = t106;

    // 0x141476109: and edx, r8d
    rdx = t107;

    // 0x14147610c: mov ecx, edi
    rcx = t108;

    // 0x14147610e: mov rsi, qword ptr [rbp - 0x80]
    rsi = v8017;

    // 0x141476112: sub ecx, esi
    rcx = t108;

    // 0x14147611a: and ecx, r8d
    rcx = t109;

    // 0x14147611d: mov rax, rdi
    rax = v8986;

    // 0x141476127: shr rax, 0x1b
    rax = t110;

    // 0x141476132: mov r12d, eax
    r12 = t111;

    // 0x141476135: and r12d, r8d
    r12 = t112;

    // 0x141476138: mov r10, rsi
    r10 = v9004;

    // 0x141476157: sub eax, r10d
    rax = t113;

    // 0x14147615a: add eax, r15d
    rax = t113;

    // 0x14147615d: and r8d, eax
    r8 = t114;

    // 0x141476160: shl rax, 0x1b
    rax = t115;

    // 0x141476164: or rcx, rax
    rcx = t116;

    // 0x14147616c: shr rdi, 0x36
    rdi = t117;

    // 0x1414761b1: add r8d, edi
    r8 = t118;

    // 0x1414761b4: sub r8d, r10d
    r8 = t118;

    // 0x1414761c1: and r10, rcx
    r10 = t119;

    // 0x1414761c4: shl r8, 0x36
    r8 = t120;

    // 0x1414761c8: or r10, r8
    r10 = t121;

    // 0x1414761d5: mov rdx, r10
    rdx = v9324;

    // 0x1414761d8: xor rdx, rax
    rdx = t122;

    // 0x1414761db: imul rdx, rax
    rdx = t123;

    // 0x1414761df: mov rcx, rdx
    rcx = v9342;

    // 0x1414761e2: shr rcx, 0x3c
    rcx = t124;

    // 0x1414761e6: mov r12, rdx
    r12 = v9342;

    // 0x1414761e9: shr r12, 0x20
    r12 = t125;

    // 0x1414761ed: shr r12, cl
    r12 = t126;

    // 0x1414761f0: xor r12, rdx
    r12 = t127;

    // 0x1414761f3: imul r12, rax
    r12 = t128;

    // 0x141476201: mov rdx, r10
    rdx = v9324;

    // 0x141476204: xor rdx, rax
    rdx = t129;

    // 0x141476207: imul rdx, rax
    rdx = t130;

    // 0x14147620b: mov rcx, rdx
    rcx = v9393;

    // 0x14147620e: shr rcx, 0x3c
    rcx = t131;

    // 0x141476212: mov rsi, rdx
    rsi = v9393;

    // 0x141476215: shr rsi, 0x20
    rsi = t132;

    // 0x141476219: shr rsi, cl
    rsi = t133;

    // 0x14147621c: xor rsi, rdx
    rsi = t134;

    // 0x14147621f: imul rsi, rax
    rsi = t135;

    // 0x141476223: xor rsi, r12
    rsi = t136;

    // 0x141476230: xor rdx, rsi
    rdx = t137;

    // 0x14147623d: mov rsi, r10
    rsi = v9324;

    // 0x141476240: xor rsi, rax
    rsi = t138;

    // 0x141476243: imul rsi, rax
    rsi = t139;

    // 0x141476247: mov rcx, rsi
    rcx = v9460;

    // 0x14147624a: shr rcx, 0x3c
    rcx = t140;

    // 0x14147624e: mov rdi, rsi
    rdi = v9460;

    // 0x141476251: shr rdi, 0x20
    rdi = t141;

    // 0x141476255: shr rdi, cl
    rdi = t142;

    // 0x141476258: xor rdi, rsi
    rdi = t143;

    // 0x14147625b: imul rdi, rax
    rdi = t144;

    // 0x14147625f: xor rdi, r12
    rdi = t145;

    // 0x14147626c: xor rcx, rdi
    rcx = t146;

    // 0x141476271: or rcx, rdx
    rcx = t147;

    // 0x141476274: sete al
    rax = t148;

    // 0x141476281: mov rsi, r10
    rsi = v9324;

    // 0x141476284: xor rsi, rdx
    rsi = t149;

    // 0x141476287: imul rsi, rdx
    rsi = t150;

    // 0x14147628b: mov rcx, rsi
    rcx = v9543;

    // 0x14147628e: shr rcx, 0x3c
    rcx = t151;

    // 0x141476292: mov rdi, rsi
    rdi = v9543;

    // 0x141476295: shr rdi, 0x20
    rdi = t152;

    // 0x141476299: shr rdi, cl
    rdi = t153;

    // 0x14147629c: xor rdi, rsi
    rdi = t154;

    // 0x14147629f: imul rdi, rdx
    rdi = t155;

    // 0x1414762a3: xor rdi, r12
    rdi = t156;

    // 0x1414762b8: sete cl
    rcx = t157;

    // 0x1414762bb: and ecx, eax
    rcx = t158;

    // 0x1414762bd: mov rdx, rcx
    rdx = v9605;

    // 0x1414762c0: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v7789;

    // 0x1414762c7: mov rcx, rdi
    rcx = v9614;

    // 0x1414762e4: imul r13, rdx
    r13 = t159;

    // 0x1414762e8: mov r15, rdx
    r15 = v9612;

    // 0x1414762eb: add rax, r13
    rax = t160;

    // 0x1414762ee: mov r8, rax
    r8 = v9652;

    // 0x1414762fe: mov r11, qword ptr [rbp - 8]
    r11 = v8924;

    // 0x141476302: mov rdx, r11
    rdx = v9671;

    // 0x141476325: imul rsi, r15
    rsi = t161;

    // 0x141476329: add rdx, rsi
    rdx = t162;

    // 0x14147632c: mov r13, rdx
    r13 = v9715;

    // 0x141476334: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v8353;

    // 0x14147634b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8019;

    // 0x141476365: mov r8, rsi
    r8 = v9746;

    // 0x141476383: mov rdx, r11
    rdx = v9671;

    // 0x141476396: mov rdx, rbx
    rdx = v9618;

    // 0x1414763b2: sub rax, rdx
    rax = v9883;

    // 0x1414763c6: imul rsi, r15
    rsi = t163;

    // 0x1414763ca: add rdx, rsi
    rdx = t164;

    // 0x1414763cd: mov rbx, rdx
    rbx = v9924;

    // 0x1414763da: mov rsi, r9
    rsi = v8920;

    // 0x1414763e7: mov rdi, r11
    rdi = v9671;

    // 0x14147640a: imul rdx, r15
    rdx = t165;

    // 0x14147640e: add rcx, rdx
    rcx = t166;

    // 0x141476411: mov r15, rcx
    r15 = v9998;

    // 0x14147641e: mov r13, qword ptr [rbp - 0x80]
    r13 = v8017;

    // 0x141476422: mov rdx, r13
    rdx = v10010;

    // 0x141476425: xor rdx, rax
    rdx = v10008;

    // 0x14147642c: mov rcx, rdx
    rcx = v10021;

    // 0x141476433: mov r9, rdx
    r9 = v10021;

    // 0x14147644a: mov r14, qword ptr [rbp - 0xf0]
    r14 = v7752;

    // 0x141476451: mov rsi, qword ptr [r14 + 0xc0]
    rsi = v2390;

    // 0x141476487: mov rsi, r13
    rsi = v10010;

    // 0x14147648a: xor rsi, rax
    rsi = v10114;

    // 0x141476491: mov rcx, rsi
    rcx = v10125;

    // 0x141476498: mov rdx, rsi
    rdx = v10125;

    // 0x1414764b6: mov r11, r13
    r11 = v10010;

    // 0x1414764b9: xor r11, rdi
    r11 = v10172;

    // 0x1414764c0: mov rcx, r11
    rcx = v10183;

    // 0x1414764c7: mov rax, r11
    rax = v10183;

    // 0x1414764f2: mov r9, r13
    r9 = v10010;

    // 0x1414764f5: xor r9, rdi
    r9 = v10240;

    // 0x1414764fc: mov rcx, r9
    rcx = v10251;

    // 0x141476503: mov r11, r9
    r11 = v10251;

    // 0x141476559: mov rdi, r13
    rdi = v10010;

    // 0x14147655c: xor rdi, rax
    rdi = v10362;

    // 0x141476563: mov rcx, rdi
    rcx = v10373;

    // 0x14147656a: mov r9, rdi
    r9 = v10373;

    // 0x141476574: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7882;

    // 0x141476578: mov r8, qword ptr [rbp - 0x68]
    r8 = v7953;

    // 0x14147657c: add rcx, r8
    rcx = v10402;

    // 0x14147657f: mov r15, qword ptr [r14]
    r15 = v5955;

    // 0x141476586: mov r8, qword ptr [r14 + 8]
    r8 = v6082;

    // 0x141476591: mov r15, qword ptr [r14 + 0x30]
    r15 = v6153;

    // 0x14147659c: mov r15, qword ptr [r14 + 0x48]
    r15 = v6264;

    // 0x1414765a4: mov r15, qword ptr [r14 + 0x50]
    r15 = v2054;

    // 0x1414765af: mov r8, qword ptr [r14 + 0x88]
    r8 = v6358;

    // 0x1414765ba: mov r15, qword ptr [r14 + 0xe8]
    r15 = v6517;

    // 0x1414765c8: mov r15, qword ptr [r14 + 0xf8]
    r15 = v2053;

    // 0x1414765d6: mov r8, qword ptr [r14 + 0x120]
    r8 = v6581;

    // 0x1414765e4: mov r15, qword ptr [r14 + 0x158]
    r15 = v7175;

    // 0x1414765ef: mov r15, qword ptr [r14 + 0x170]
    r15 = v7247;

    // 0x1414765fd: mov r8, qword ptr [rbp - 0x38]
    r8 = v8093;

    // 0x141476601: mov r11, qword ptr [rbp - 0x60]
    r11 = v8334;

    // 0x141476635: mov rbx, r13
    rbx = v10010;

    // 0x141476638: mov rsi, r13
    rsi = v10010;

    // 0x14147663b: xor rsi, rdi
    rsi = v10620;

    // 0x141476642: mov rcx, rsi
    rcx = v10633;

    // 0x141476649: mov rax, rsi
    rax = v10633;

    // 0x141476660: mov r11, r13
    r11 = v10010;

    // 0x141476663: xor r11, r9
    r11 = v10669;

    // 0x14147666a: mov rcx, r11
    rcx = v10680;

    // 0x141476671: mov rsi, r11
    rsi = v10680;

    // 0x141476693: mov r9, r13
    r9 = v10010;

    // 0x141476696: xor r9, rdi
    r9 = v10731;

    // 0x14147669d: mov rcx, r9
    rcx = v10742;

    // 0x1414766a4: mov r11, r9
    r11 = v10742;

    // 0x1414766d2: mov r14, qword ptr [rbp - 0xe8]
    r14 = v8920;

    // 0x1414766dc: mov r15, qword ptr [rbp - 0x10]
    r15 = v7903;

    // 0x1414766f1: sub r13, rdx
    r13 = v10831;

    // 0x141476710: mov r9, rbx
    r9 = v10622;

    // 0x141476713: xor r9, rdi
    r9 = v10862;

    // 0x14147671a: mov rcx, r9
    rcx = v10873;

    // 0x141476721: mov r11, r9
    r11 = v10873;

    // 0x14147674b: mov r8, rdi
    r8 = v10944;

    // 0x141476758: mov r11, rbx
    r11 = v10622;

    // 0x14147675b: xor r11, rdi
    r11 = v10948;

    // 0x141476762: mov rcx, r11
    rcx = v10959;

    // 0x141476769: mov rax, r11
    rax = v10959;

    // 0x14147677a: mov rbx, r8
    rbx = v10990;

    // 0x141476795: mov rcx, qword ptr [rbp - 8]
    rcx = v10414;

    // 0x141476799: add rcx, rdx
    rcx = v11039;

    // 0x1414767a0: add rdx, r13
    rdx = v10849;

    // 0x1414767a3: mov rsi, rax
    rsi = v11021;

    // 0x1414767a6: sub rsi, rdx
    rsi = v11068;

    // 0x1414767b3: xor r10, r11
    r10 = t167;

    // 0x1414767b6: imul r10, r11
    r10 = t168;

    // 0x1414767ba: mov rcx, r10
    rcx = v11087;

    // 0x1414767bd: shr rcx, 0x3c
    rcx = t169;

    // 0x1414767c1: mov r8, r10
    r8 = v11087;

    // 0x1414767c4: shr r8, 0x20
    r8 = t170;

    // 0x1414767c8: shr r8, cl
    r8 = t171;

    // 0x1414767d8: xor r8, r10
    r8 = t172;

    // 0x1414767db: imul r8, r11
    r8 = t173;

    // 0x1414767df: xor r8, r12
    r8 = t174;

    // 0x1414767e2: mov r11, r8
    r11 = v11137;

    // 0x1414767f0: mov r12, qword ptr [rbp - 0x30]
    r12 = v8019;

    // 0x1414767fa: add rdx, r9
    rdx = v11157;

    // 0x141476807: sub rdi, rdx
    rdi = v11180;

    // 0x141476815: sub r11, rdx
    r11 = v11144;

    // 0x141476818: sub r11, rdi
    r11 = v11207;

    // 0x141476825: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10479;

    // 0x141476829: mov r14, rsi
    r14 = v11225;

    // 0x14147682c: xor r14, rbx
    r14 = t175;

    // 0x14147682f: imul r14, rbx
    r14 = t176;

    // 0x141476833: mov rcx, r14
    rcx = v11236;

    // 0x141476836: shr rcx, 0x3c
    rcx = t177;

    // 0x14147683a: mov r10, r14
    r10 = v11236;

    // 0x14147683d: shr r10, 0x20
    r10 = t178;

    // 0x141476841: shr r10, cl
    r10 = t179;

    // 0x14147684e: add r8, r11
    r8 = t180;

    // 0x141476851: xor r10, r14
    r10 = t181;

    // 0x141476854: imul r10, rbx
    r10 = t182;

    // 0x141476862: mov r14, rsi
    r14 = v11225;

    // 0x141476865: xor r14, rbx
    r14 = t183;

    // 0x141476868: imul r14, rbx
    r14 = t184;

    // 0x14147686c: mov rcx, r14
    rcx = v11297;

    // 0x14147686f: shr rcx, 0x3c
    rcx = t185;

    // 0x141476873: mov r11, r14
    r11 = v11297;

    // 0x141476876: shr r11, 0x20
    r11 = t186;

    // 0x14147687a: shr r11, cl
    r11 = t187;

    // 0x14147687d: xor r11, r14
    r11 = t188;

    // 0x141476880: imul r11, rbx
    r11 = t189;

    // 0x141476884: xor r11, r10
    r11 = t190;

    // 0x141476891: mov r14, rsi
    r14 = v11225;

    // 0x141476894: xor r14, rbx
    r14 = t191;

    // 0x141476897: imul r14, rbx
    r14 = t192;

    // 0x14147689b: mov rcx, r14
    rcx = v11355;

    // 0x14147689e: shr rcx, 0x3c
    rcx = t193;

    // 0x1414768a2: mov r15, r14
    r15 = v11355;

    // 0x1414768a5: shr r15, 0x20
    r15 = t194;

    // 0x1414768a9: shr r15, cl
    r15 = t195;

    // 0x1414768b6: xor rcx, r11
    rcx = t196;

    // 0x1414768b9: xor r15, r14
    r15 = t197;

    // 0x1414768bc: imul r15, rbx
    r15 = t198;

    // 0x1414768c0: xor r15, r10
    r15 = t199;

    // 0x1414768cd: xor r11, r15
    r11 = t200;

    // 0x1414768d0: or r11, rcx
    r11 = t201;

    // 0x1414768dd: mov r14, rsi
    r14 = v11225;

    // 0x1414768e0: xor r14, rbx
    r14 = t202;

    // 0x1414768e3: imul r14, rbx
    r14 = t203;

    // 0x1414768e7: mov rcx, r14
    rcx = v11438;

    // 0x1414768ea: shr rcx, 0x3c
    rcx = t204;

    // 0x1414768ee: mov r15, r14
    r15 = v11438;

    // 0x1414768f1: shr r15, 0x20
    r15 = t205;

    // 0x1414768f5: shr r15, cl
    r15 = t206;

    // 0x1414768f8: xor r15, r14
    r15 = t207;

    // 0x1414768fb: imul r15, rbx
    r15 = t208;

    // 0x1414768ff: xor r15, r10
    r15 = t209;

    // 0x14147690c: xor rcx, r15
    rcx = t210;

    // 0x14147690f: mov rax, qword ptr [rbp - 0x78]
    rax = v9650;

    // 0x141476921: or rcx, r11
    rcx = t211;

    // 0x141476924: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8393;

    // 0x141476928: mov r11, qword ptr [rbp - 0x50]
    r11 = v8423;

    // 0x141476937: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8472;

    // 0x14147693b: mov r11, qword ptr [rbp - 0x40]
    r11 = v8500;

    // 0x141476947: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v8551;

    // 0x14147694e: mov r11, qword ptr [rbp - 0xd0]
    r11 = v8579;

    // 0x141476960: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8630;

    // 0x141476967: mov r11, qword ptr [rbp - 0xc0]
    r11 = v8658;

    // 0x141476976: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8709;

    // 0x14147697d: mov r11, qword ptr [rbp - 0x20]
    r11 = v8737;

    // 0x14147698c: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8801;

    // 0x141476993: mov r11, qword ptr [rbp - 0xa8]
    r11 = v8829;

    // 0x1414769a5: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8893;

    // 0x1414769ac: mov r11, qword ptr [rbp - 0x98]
    r11 = v8971;

    // 0x1414769be: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9803;

    // 0x1414769c2: mov r11, qword ptr [rbp - 0x138]
    r11 = v9860;

    // 0x1414769c9: lea rcx, [r11 + rcx]
    rcx = v11651;

    // 0x1414769d4: mov rbx, qword ptr [rbp - 0x140]
    rbx = v9748;

    // 0x1414769e5: mov rbx, qword ptr [rbp - 0x148]
    rbx = v9763;

    // 0x1414769f3: mov rax, qword ptr [rbp - 0x108]
    rax = v10316;

    // 0x141476a02: sete r15b
    r15 = t212;

    // 0x141476a06: mov rax, r15
    rax = v11704;

    // 0x141476a13: mov rbx, rsi
    rbx = v11225;

    // 0x141476a16: xor rbx, r11
    rbx = t213;

    // 0x141476a19: imul rbx, r11
    rbx = t214;

    // 0x141476a1d: mov rcx, rbx
    rcx = v11719;

    // 0x141476a20: shr rcx, 0x3c
    rcx = t215;

    // 0x141476a24: mov r15, rbx
    r15 = v11719;

    // 0x141476a27: shr r15, 0x20
    r15 = t216;

    // 0x141476a2b: shr r15, cl
    r15 = t217;

    // 0x141476a2e: mov rcx, qword ptr [rbp - 0x128]
    rcx = v10084;

    // 0x141476a35: mov r14, qword ptr [rbp - 0x110]
    r14 = v10331;

    // 0x141476a4e: xor r15, rbx
    r15 = t218;

    // 0x141476a51: imul r15, r11
    r15 = t219;

    // 0x141476a55: xor r15, r10
    r15 = t220;

    // 0x141476a5c: mov rcx, r15
    rcx = v11794;

    // 0x141476a5f: sub rcx, rdx
    rcx = v11812;

    // 0x141476a62: sub rcx, rdi
    rcx = v11814;

    // 0x141476a65: sub rcx, r8
    rcx = v11822;

    // 0x141476a72: add rdx, rcx
    rdx = t221;

    // 0x141476a75: add r13, qword ptr [rbp - 0x60]
    r13 = v11041;

    // 0x141476a79: add r13, r9
    r13 = v11848;

    // 0x141476a7c: add r13, rdi
    r13 = v11856;

    // 0x141476a7f: add r13, r8
    r13 = v11864;

    // 0x141476a93: add rcx, rdx
    rcx = v11882;

    // 0x141476aa4: mov rcx, qword ptr [rbp - 0x118]
    rcx = v10427;

    // 0x141476aab: imul rax, rcx
    rax = t222;

    // 0x141476aaf: mov rdx, rax
    rdx = v11917;

    // 0x141476abc: mov rax, rcx
    rax = v11915;

    // 0x141476abf: imul rax, r13
    rax = t223;

    // 0x141476ac6: imul r13, rcx
    r13 = t224;

    // 0x141476aca: mov rcx, qword ptr [rbp - 0x68]
    rcx = v10453;

    // 0x141476ace: add rcx, rax
    rcx = t225;

    // 0x141476ad1: mov rdi, qword ptr [rbp - 0x38]
    rdi = v10813;

    // 0x141476ad9: add rdx, rcx
    rdx = v11921;

    // 0x141476ae3: sub r13, rcx
    r13 = v11938;

    // 0x141476ae6: sub rax, rcx
    rax = v11927;

    // 0x141476af0: imul ecx, dword ptr [rbp - 0x70], 0x769b6b77
    rcx = t226;

    // 0x141476af7: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8282;

    // 0x141476afe: sub rdx, rcx
    rdx = t227;

    // 0x141476b05: add rdx, rcx
    rdx = v12005;

    // 0x141476b2a: mov r10, qword ptr [rbp - 0x28]
    r10 = v10479;

    // 0x141476b2e: imul r8, r10
    r8 = t228;

    // 0x141476b32: mov rsi, qword ptr [rbp - 0x40]
    rsi = v11587;

    // 0x141476b36: sub r10, rsi
    r10 = v12054;

    // 0x141476b39: mov rax, r10
    rax = v12062;

    // 0x141476b3c: mov rcx, rdi
    rcx = v11952;

    // 0x141476b51: mov r9, qword ptr [rbp - 0x158]
    r9 = v10518;

    // 0x141476b58: imul r14, r9
    r14 = t229;

    // 0x141476b5c: mov rbx, qword ptr [rbp - 0x48]
    rbx = v11553;

    // 0x141476b60: sub r9, rbx
    r9 = v12091;

    // 0x141476b63: mov rdx, r9
    rdx = v12099;

    // 0x141476b6a: mov rdi, rdx
    rdi = v12109;

    // 0x141476b74: mov rax, rcx
    rax = v12072;

    // 0x141476b85: mov r15, rcx
    r15 = v12072;

    // 0x141476b9a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11190;

    // 0x141476b9e: or r15, rcx
    r15 = v12153;

    // 0x141476ba1: mov rdx, qword ptr [rbp - 0x130]
    rdx = v10990;

    // 0x141476ba8: or r15, rdx
    r15 = v12162;

    // 0x141476bab: sub r8, rsi
    r8 = v12056;

    // 0x141476bae: sub r8, qword ptr [rbp - 0x28]
    r8 = v12171;

    // 0x141476bc5: sub rsi, qword ptr [rbp - 0x88]
    rsi = t230;

    // 0x141476bd0: sub r14, rbx
    r14 = v12093;

    // 0x141476bd3: sub r14, rdi
    r14 = v12209;

    // 0x141476bda: mov rbx, qword ptr [rbp - 8]
    rbx = v10414;

    // 0x141476be2: sub rbx, qword ptr [rbp - 0x58]
    rbx = v12229;

    // 0x141476bfe: add rdi, rax
    rdi = v12279;

    // 0x141476c0d: mov rax, qword ptr [rbp - 0xa8]
    rax = v11985;

    // 0x141476c14: sub rax, rdx
    rax = v12308;

    // 0x141476c17: add rax, qword ptr [rbp - 0x20]
    rax = t231;

    // 0x141476c1b: mov r12, qword ptr [rbp - 0xb0]
    r12 = v11958;

    // 0x141476c22: add r12, rdx
    r12 = v12326;

    // 0x141476c25: sub r13, rdx
    r13 = v11977;

    // 0x141476c2c: add r12, rax
    r12 = v12328;

    // 0x141476c2f: sub r13, rax
    r13 = v12336;

    // 0x141476c32: mov rax, qword ptr [rbp - 0x78]
    rax = v11496;

    // 0x141476c36: or rax, qword ptr [rbp - 0x30]
    rax = v11765;

    // 0x141476c3e: add r13, r12
    r13 = v12348;

    // 0x141476c41: mov r12, qword ptr [rbp - 0xf0]
    r12 = v7752;

    // 0x141476c48: mov rcx, qword ptr [rbp - 0x18]
    rcx = v11894;

    // 0x141476c5f: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v8920;

    // 0x141476c79: or r13, qword ptr [rbp - 0x198]
    r13 = v7987;

    // 0x141476c80: mov rcx, qword ptr [rbp - 0x68]
    rcx = v10453;

    // 0x141476c84: mov rdx, qword ptr [rbp - 0x160]
    rdx = v10440;

    // 0x141476c8b: sub rdx, rcx
    rdx = t232;

    // 0x141476c8e: or r13, rax
    r13 = v12446;

    // 0x141476c91: imul rdx, r13
    rdx = v12457;

    // 0x141476c95: add rdx, rcx
    rdx = t233;

    // 0x141476c9d: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v11604;

    // 0x141476ca4: sub rcx, rdi
    rcx = v12453;

    // 0x141476ca7: mov rdx, rax
    rdx = v12366;

    // 0x141476caa: or rdx, r15
    rdx = v12164;

    // 0x141476cb1: add rcx, rdi
    rcx = v12495;

    // 0x141476cb9: mov rcx, qword ptr [rbp - 0x168]
    rcx = v10466;

    // 0x141476cc0: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v11638;

    // 0x141476cc7: sub rcx, rdi
    rcx = v12537;

    // 0x141476cce: add rcx, rdi
    rcx = v12539;

    // 0x141476cd6: mov rdi, qword ptr [rbp - 0x28]
    rdi = v12074;

    // 0x141476cda: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11587;

    // 0x141476cde: add rcx, rdi
    rcx = v12572;

    // 0x141476ce1: sub r10, rdi
    r10 = v12062;

    // 0x141476ce4: add rcx, r8
    rcx = v12187;

    // 0x141476ce7: sub r10, r8
    r10 = v12584;

    // 0x141476cea: or rax, qword ptr [rbp - 0x10]
    rax = v11190;

    // 0x141476cf2: add r10, rcx
    r10 = v12592;

    // 0x141476d13: add rcx, qword ptr [rbp - 0xf8]
    rcx = v8353;

    // 0x141476d22: mov rcx, qword ptr [rbp - 0x170]
    rcx = v10492;

    // 0x141476d29: mov r8, qword ptr [rbp - 0x58]
    r8 = v11691;

    // 0x141476d2d: sub rcx, r8
    rcx = v12667;

    // 0x141476d30: imul rcx, r13
    rcx = v12671;

    // 0x141476d34: add rcx, r8
    rcx = v12679;

    // 0x141476d3f: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8017;

    // 0x141476d43: mov rdi, qword ptr [rbp - 0x88]
    rdi = v12023;

    // 0x141476d4a: sub rcx, rdi
    rcx = t234;

    // 0x141476d4d: sub rcx, rsi
    rcx = v12706;

    // 0x141476d50: add rsi, rdi
    rsi = v12704;

    // 0x141476d57: add rsi, rcx
    rsi = v12722;

    // 0x141476d62: mov rcx, qword ptr [rbp - 0x178]
    rcx = v10505;

    // 0x141476d69: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v11621;

    // 0x141476d70: sub rcx, rsi
    rcx = v12753;

    // 0x141476d77: add rcx, rsi
    rcx = v12755;

    // 0x141476d82: mov rsi, qword ptr [rbp - 0x98]
    rsi = v12109;

    // 0x141476d89: mov rcx, qword ptr [rbp - 0x48]
    rcx = v11553;

    // 0x141476d8d: add rcx, rsi
    rcx = v12788;

    // 0x141476d90: sub r9, rsi
    r9 = v12099;

    // 0x141476d93: add rcx, r14
    rcx = v12225;

    // 0x141476d96: sub r9, r14
    r9 = v12800;

    // 0x141476d9d: add r9, rcx
    r9 = v12808;

    // 0x141476da8: mov rax, qword ptr [rbp - 0x190]
    rax = v8986;

    // 0x141476daf: mov rcx, qword ptr [rbp - 0x120]
    rcx = v11536;

    // 0x141476db6: sub rax, rcx
    rax = v12847;

    // 0x141476dbd: add rax, rcx
    rax = v12849;

    // 0x141476dd2: mov rcx, qword ptr [rbp - 0x70]
    rcx = v10531;

    // 0x141476dd6: imul rax, rcx
    rax = t235;

    // 0x141476dda: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v11570;

    // 0x141476de1: sub rcx, rdx
    rcx = v12884;

    // 0x141476de8: sub rax, rdx
    rax = v12886;

    // 0x141476deb: add rdx, r15
    rdx = v12900;

    // 0x141476dee: sub rax, r15
    rax = v12904;

    // 0x141476df1: sub rcx, r15
    rcx = v12892;

    // 0x141476df4: mov rdi, qword ptr [rbp - 0x78]
    rdi = v11496;

    // 0x141476dfc: add rdx, rax
    rdx = v12938;

    // 0x141476dff: sub rcx, rax
    rcx = v12928;

    // 0x141476e02: mov rsi, qword ptr [rbp - 0x30]
    rsi = v11765;

    // 0x141476e0a: add rcx, rdx
    rcx = v12942;

    // 0x141476e15: mov rax, qword ptr [rbp - 0x180]
    rax = v10544;

    // 0x141476e1c: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v11661;

    // 0x141476e23: sub rax, rcx
    rax = t236;

    // 0x141476e26: imul rax, r13
    rax = v12987;

    // 0x141476e2a: add rax, rcx
    rax = t237;

    // 0x141476e35: mov rax, qword ptr [rbp - 0xa0]
    rax = v12264;

    // 0x141476e3c: add r8, rax
    r8 = v13018;

    // 0x141476e3f: sub rbx, rax
    rbx = v12248;

    // 0x141476e4c: add rax, qword ptr [rbp - 0x150]
    rax = t238;

    // 0x141476e53: add rax, rbx
    rax = t239;

    // 0x141476e5a: add rax, r8
    rax = v13020;

    // 0x141476e67: sub rcx, rax
    rcx = v13066;

    // 0x141476e6a: mov rdx, rsi
    rdx = v12958;

    // 0x141476e71: add rcx, rax
    rcx = v13058;

    // 0x141476e7c: mov rcx, qword ptr [rbp - 0x50]
    rcx = t240;

    // 0x141476e80: mov rsi, qword ptr [rbp - 0x20]
    rsi = v12415;

    // 0x141476e84: sub rcx, rsi
    rcx = t241;

    // 0x141476e91: add rax, rcx
    rax = t242;

    // 0x141476ea5: mov r8, rdx
    r8 = v13076;

    // 0x141476ea8: add rcx, rax
    rcx = v13125;

    // 0x141476ebd: mov rsi, qword ptr [rbp - 0x188]
    rsi = v10061;

    // 0x141476ed3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v12138;

    // 0x141476ed7: mov r9, qword ptr [rbp - 8]
    r9 = v12289;

    // 0x141476edb: sub rdx, r9
    rdx = v13189;

    // 0x141476ee8: add rax, rdx
    rax = v13201;

    // 0x141476ef0: sub rdx, rax
    rdx = v13193;

    // 0x141476efd: add rcx, rdx
    rcx = v13223;

    // 0x141476f04: sub rdx, rcx
    rdx = v13215;

    // 0x141476f07: mov rdi, rdx
    rdi = v13237;

    // 0x141476f14: add rdx, rdi
    rdx = v13247;

    // 0x141476f1b: add r11, rsi
    r11 = v13160;

    // 0x141476f1e: add r11, r9
    r11 = v13261;

    // 0x141476f21: add r11, rax
    r11 = v13269;

    // 0x141476f24: add r11, rcx
    r11 = v13277;

    // 0x141476f27: add r11, rdx
    r11 = v13285;

    // 0x141476f42: pop rbp
    rbp = v7762;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v13139;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v13170;

    // 0x14038d65a: mov rsp, r12
    rsp = v12385;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t243;
    zmm0 = t244;
    zmm0 = t245;
    zmm0 = t246;
    zmm0 = t247;
    zmm0 = t248;

    // 0x14038d691: mov r12, rsp
    r12 = v14135;

    // 0x14169714b: mov rbp, rsp
    rbp = v14227;

    // 0x14169715d: mov r8, qword ptr [r12 + 0xf0]
    r8 = t249;

    // 0x141697165: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v14188;

    // 0x1416971e2: mov rsi, rdx
    rsi = v14360;

    // 0x1416971f5: imul rdi, rcx
    rdi = v14380;

    // 0x141697220: imul rsi, rcx
    rsi = v14438;

    // 0x14169723b: and rcx, r8
    rcx = t250;

    // 0x14169723e: mov rsi, r8
    rsi = v14251;

    // 0x141697241: shr rsi, 0x25
    rsi = t251;

    // 0x14169724f: mov rax, rsi
    rax = v14488;

    // 0x141697252: mul rdx
    rax = t252;
    rdx = t253;

    // 0x141697255: mov rdi, rax
    rdi = v14499;

    // 0x141697258: imul esi, esi, 0x3c9
    rsi = t254;

    // 0x14169725e: add esi, edx
    rsi = t255;

    // 0x141697260: mov rax, r8
    rax = v14251;

    // 0x141697267: shl r8d, 0xa
    r8 = t256;

    // 0x14169726b: sub r8d, eax
    r8 = t257;

    // 0x141697278: mov rax, rcx
    rax = v14479;

    // 0x14169727b: mul rdx
    rax = t258;
    rdx = t259;

    // 0x14169727e: add edx, r8d
    rdx = t260;

    // 0x141697281: add rax, rdi
    rax = t261;

    // 0x141697284: adc edx, esi
    rdx = t262;

    // 0x141697286: and edx, 0x3ff
    rdx = t263;

    // 0x141697292: mov ecx, eax
    rcx = t264;

    // 0x141697294: and ecx, r8d
    rcx = t265;

    // 0x141697297: add ecx, ecx
    rcx = t266;

    // 0x141697299: lea r11d, [rax + r8]
    r11 = t267;

    // 0x1416972a2: and r11d, esi
    r11 = t268;

    // 0x1416972a5: neg ecx
    rcx = t269;

    // 0x1416972a7: add ecx, eax
    rcx = t270;

    // 0x1416972a9: add ecx, 0x1f5952
    rcx = t271;

    // 0x1416972af: and ecx, esi
    rcx = t272;

    // 0x1416972b1: mov r9, rax
    r9 = v14568;

    // 0x1416972b4: shr r9, 0x17
    r9 = t273;

    // 0x1416972b8: mov rdi, rax
    rdi = v14568;

    // 0x1416972bb: shr rdi, 0x16
    rdi = t274;

    // 0x1416972bf: and edi, 0x790908
    rdi = t275;

    // 0x1416972cb: setb r10b
    r10 = t276;

    // 0x1416972d5: seta r8b
    r8 = t277;

    // 0x1416972d9: add r9d, r10d
    r9 = t278;

    // 0x1416972e2: lea r14d, [r9 + r15]
    r14 = t279;

    // 0x1416972e6: mov r11d, r14d
    r11 = t279;

    // 0x1416972e9: and r11d, esi
    r11 = t280;

    // 0x1416972ec: sub r14d, edi
    r14 = t281;

    // 0x1416972ef: sub r14d, r8d
    r14 = t282;

    // 0x1416972f2: and esi, r14d
    rsi = t283;

    // 0x1416972f5: shl r14, 0x17
    r14 = t284;

    // 0x1416972f9: or rcx, r14
    rcx = t285;

    // 0x1416972fc: shl edx, 0x12
    rdx = t286;

    // 0x1416972ff: mov r14, rax
    r14 = v14568;

    // 0x141697302: shr r14, 0x2e
    r14 = t287;

    // 0x141697306: or r14d, edx
    r14 = t288;

    // 0x141697309: shr rax, 0x2d
    rax = t289;

    // 0x14169730d: and eax, 0x23a4
    rax = t290;

    // 0x141697312: mov r13, r12
    r13 = v14144;

    // 0x14169731b: setb r12b
    r12 = t291;

    // 0x141697328: sete dl
    rdx = t292;

    // 0x14169732b: and edx, r10d
    rdx = t293;

    // 0x14169732e: or edx, r12d
    rdx = t294;

    // 0x141697331: or edi, r8d
    rdi = t295;

    // 0x141697334: neg edi
    rdi = t296;

    // 0x14169733f: sete r9b
    r9 = t297;

    // 0x141697343: and r9d, r8d
    r9 = t298;

    // 0x14169734b: seta dil
    rdi = t299;

    // 0x14169734f: or edi, r9d
    rdi = t300;

    // 0x141697352: or edi, eax
    rdi = t301;

    // 0x141697354: mov rax, qword ptr [r13 + 0xe8]
    rax = v12683;

    // 0x14169735b: mov r11, r13
    r11 = v14827;

    // 0x14169735e: add edx, r14d
    rdx = t302;

    // 0x141697361: sub edx, edi
    rdx = t303;

    // 0x141697363: add edx, 0x11d2
    rdx = t304;

    // 0x141697369: shl rdx, 0x2e
    rdx = t305;

    // 0x141697377: and rsi, rcx
    rsi = t306;

    // 0x14169737a: mov r9, rsi
    r9 = v14992;

    // 0x141697387: mov r8, rax
    r8 = v14952;

    // 0x14169738a: xor r8, rdi
    r8 = t307;

    // 0x14169738d: imul r8, rdi
    r8 = t308;

    // 0x141697391: mov rcx, r8
    rcx = v15012;

    // 0x141697394: shr rcx, 0x3c
    rcx = t309;

    // 0x141697398: mov rsi, r8
    rsi = v15012;

    // 0x14169739b: shr rsi, 0x20
    rsi = t310;

    // 0x14169739f: shr rsi, cl
    rsi = t311;

    // 0x1416973a2: or r9, rdx
    r9 = t312;

    // 0x1416973a9: xor rsi, r8
    rsi = t313;

    // 0x1416973ac: imul rsi, rdi
    rsi = t314;

    // 0x1416973ba: mov rdi, rax
    rdi = v14952;

    // 0x1416973bd: xor rdi, rdx
    rdi = t315;

    // 0x1416973c0: imul rdi, rdx
    rdi = t316;

    // 0x1416973c4: mov rcx, rdi
    rcx = v15081;

    // 0x1416973c7: shr rcx, 0x3c
    rcx = t317;

    // 0x1416973cb: mov r8, rdi
    r8 = v15081;

    // 0x1416973ce: shr r8, 0x20
    r8 = t318;

    // 0x1416973d2: shr r8, cl
    r8 = t319;

    // 0x1416973d5: xor r8, rdi
    r8 = t320;

    // 0x1416973d8: imul r8, rdx
    r8 = t321;

    // 0x1416973dc: xor r8, rsi
    r8 = t322;

    // 0x1416973e9: add rdx, r8
    rdx = t323;

    // 0x1416973f6: mov r9, rax
    r9 = v14952;

    // 0x1416973f9: xor r9, r8
    r9 = t324;

    // 0x1416973fc: imul r9, r8
    r9 = t325;

    // 0x141697400: mov rcx, r9
    rcx = v15149;

    // 0x141697403: shr rcx, 0x3c
    rcx = t326;

    // 0x141697407: mov rdi, r9
    rdi = v15149;

    // 0x14169740a: shr rdi, 0x20
    rdi = t327;

    // 0x14169740e: shr rdi, cl
    rdi = t328;

    // 0x141697411: xor rdi, r9
    rdi = t329;

    // 0x141697414: imul rdi, r8
    rdi = t330;

    // 0x141697418: xor rdi, rsi
    rdi = t331;

    // 0x141697425: mov r9, rax
    r9 = v14952;

    // 0x141697428: xor r9, r8
    r9 = t332;

    // 0x14169742b: imul r9, r8
    r9 = t333;

    // 0x14169742f: mov rcx, r9
    rcx = v15207;

    // 0x141697432: shr rcx, 0x3c
    rcx = t334;

    // 0x141697436: mov r10, r9
    r10 = v15207;

    // 0x141697439: shr r10, 0x20
    r10 = t335;

    // 0x14169743d: shr r10, cl
    r10 = t336;

    // 0x14169744a: xor rcx, rdi
    rcx = t337;

    // 0x14169744d: xor r10, r9
    r10 = t338;

    // 0x141697450: imul r10, r8
    r10 = t339;

    // 0x141697454: xor r10, rsi
    r10 = t340;

    // 0x141697461: xor r8, r10
    r8 = t341;

    // 0x141697466: or r8, rcx
    r8 = t342;

    // 0x141697469: sete dil
    rdi = t343;

    // 0x141697477: xor rax, r8
    rax = t344;

    // 0x14169747a: imul rax, r8
    rax = t345;

    // 0x14169747e: mov rcx, rax
    rcx = v15297;

    // 0x141697481: shr rcx, 0x3c
    rcx = t346;

    // 0x141697485: mov r9, rax
    r9 = v15297;

    // 0x141697488: shr r9, 0x20
    r9 = t347;

    // 0x14169748c: shr r9, cl
    r9 = t348;

    // 0x14169748f: xor r9, rax
    r9 = t349;

    // 0x141697492: imul r9, r8
    r9 = t350;

    // 0x141697496: xor r9, rsi
    r9 = t351;

    // 0x1416974a9: mov r14, r11
    r14 = v14954;

    // 0x1416974b4: sete r13b
    r13 = t352;

    // 0x1416974c2: mov r8, r12
    r8 = v15374;

    // 0x1416974c5: xor r8, rax
    r8 = v15378;

    // 0x1416974cc: mov rcx, r8
    rcx = v15389;

    // 0x1416974d3: mov rsi, r8
    rsi = v15389;

    // 0x1416974dd: and r13d, edi
    r13 = t353;

    // 0x1416974e0: imul r13, rdx
    r13 = t354;

    // 0x1416974f5: mov rdi, r12
    rdi = v15374;

    // 0x1416974f8: xor rdi, rdx
    rdi = v15441;

    // 0x1416974ff: mov rcx, rdi
    rcx = v15452;

    // 0x141697506: mov rax, rdi
    rax = v15452;

    // 0x141697524: mov rdi, r12
    rdi = v15374;

    // 0x141697527: xor rdi, rdx
    rdi = v15499;

    // 0x14169752e: mov rcx, rdi
    rcx = v15510;

    // 0x141697535: mov r8, rdi
    r8 = v15510;

    // 0x141697563: mov r15, qword ptr [rbp - 0x40]
    r15 = v14253;

    // 0x141697581: sub r8, r13
    r8 = t355;

    // 0x141697584: add r8, 0x5543a
    r8 = t356;

    // 0x14169758b: imul r8, rsi
    r8 = v15609;

    // 0x14169759f: mov rdi, r12
    rdi = v15374;

    // 0x1416975a2: xor rdi, rsi
    rdi = v15630;

    // 0x1416975a9: mov rcx, rdi
    rcx = v15641;

    // 0x1416975b0: mov r9, rdi
    r9 = v15641;

    // 0x1416975e0: mov r11, rdx
    r11 = v15711;

    // 0x1416975f1: mov rdi, r12
    rdi = v15374;

    // 0x1416975f4: xor rdi, rsi
    rdi = v15731;

    // 0x1416975fb: mov rcx, rdi
    rcx = v15742;

    // 0x141697602: mov rdx, rdi
    rdx = v15742;

    // 0x141697616: mov rax, qword ptr [r14]
    rax = v14167;

    // 0x141697620: add rax, r13
    rax = t357;

    // 0x141697627: add r13, r8
    r13 = t358;

    // 0x14169762a: sub rdx, r13
    rdx = t359;

    // 0x141697637: mov r9, qword ptr [rbp - 0x48]
    r9 = v14251;

    // 0x14169763b: mov rdi, r9
    rdi = v15839;

    // 0x14169763e: xor rdi, rsi
    rdi = t360;

    // 0x141697641: imul rdi, rsi
    rdi = t361;

    // 0x141697645: mov rcx, rdi
    rcx = v15850;

    // 0x141697648: shr rcx, 0x3c
    rcx = t362;

    // 0x14169764c: mov rax, rdi
    rax = v15850;

    // 0x14169764f: shr rax, 0x20
    rax = t363;

    // 0x141697653: shr rax, cl
    rax = t364;

    // 0x141697660: add rbx, rdx
    rbx = t365;

    // 0x141697663: xor rax, rdi
    rax = t366;

    // 0x141697666: imul rax, rsi
    rax = t367;

    // 0x141697674: mov rsi, r9
    rsi = v15839;

    // 0x141697677: xor rsi, rdx
    rsi = t368;

    // 0x14169767a: imul rsi, rdx
    rsi = t369;

    // 0x14169767e: mov rcx, rsi
    rcx = v15911;

    // 0x141697681: shr rcx, 0x3c
    rcx = t370;

    // 0x141697685: mov rdi, rsi
    rdi = v15911;

    // 0x141697688: shr rdi, 0x20
    rdi = t371;

    // 0x14169768c: shr rdi, cl
    rdi = t372;

    // 0x14169768f: xor rdi, rsi
    rdi = t373;

    // 0x141697692: imul rdi, rdx
    rdi = t374;

    // 0x141697696: xor rdi, rax
    rdi = t375;

    // 0x1416976a3: xor rcx, rdi
    rcx = t376;

    // 0x1416976a6: mov r14, rcx
    r14 = v15960;

    // 0x1416976ba: mov rsi, r9
    rsi = v15839;

    // 0x1416976bd: xor rsi, rdx
    rsi = t377;

    // 0x1416976c0: imul rsi, rdx
    rsi = t378;

    // 0x1416976c4: mov rcx, rsi
    rcx = v15991;

    // 0x1416976c7: shr rcx, 0x3c
    rcx = t379;

    // 0x1416976cb: mov rdi, rsi
    rdi = v15991;

    // 0x1416976ce: shr rdi, 0x20
    rdi = t380;

    // 0x1416976d2: shr rdi, cl
    rdi = t381;

    // 0x1416976d5: xor rdi, rsi
    rdi = t382;

    // 0x1416976d8: imul rdi, rdx
    rdi = t383;

    // 0x1416976dc: xor rdi, rax
    rdi = t384;

    // 0x1416976e9: xor rcx, rdi
    rcx = t385;

    // 0x1416976ec: mov rdx, rcx
    rdx = v16040;

    // 0x1416976f6: mov rsi, rbx
    rsi = v15881;

    // 0x141697704: mov bl, byte ptr [rbp - 0x10]
    rbx = t386;

    // 0x141697707: mov ecx, ebx
    rcx = t387;

    // 0x141697709: and cl, r15b
    rcx = t388;

    // 0x14169770c: add r13, rsi
    r13 = v15821;

    // 0x141697719: sub r10, r13
    r10 = t389;

    // 0x141697723: imul r10, rcx
    r10 = v16099;

    // 0x141697727: mov rcx, r14
    rcx = v15967;

    // 0x14169772a: or rcx, rdx
    rcx = t390;

    // 0x14169772d: sete dl
    rdx = t391;

    // 0x14169773a: mov r14, r9
    r14 = v15839;

    // 0x14169773d: mov rdi, r9
    rdi = v15839;

    // 0x141697740: xor rdi, rsi
    rdi = t392;

    // 0x141697743: imul rdi, rsi
    rdi = t393;

    // 0x141697747: mov rcx, rdi
    rcx = v16148;

    // 0x14169774a: shr rcx, 0x3c
    rcx = t394;

    // 0x14169774e: mov r9, rdi
    r9 = v16148;

    // 0x141697751: shr r9, 0x20
    r9 = t395;

    // 0x141697755: shr r9, cl
    r9 = t396;

    // 0x141697758: xor r9, rdi
    r9 = t397;

    // 0x14169775b: imul r9, rsi
    r9 = t398;

    // 0x14169775f: and dl, bl
    rdx = t399;

    // 0x141697761: xor r9, rax
    r9 = t400;

    // 0x14169776e: xor rcx, r9
    rcx = t401;

    // 0x14169777a: sete sil
    rsi = t402;

    // 0x14169777e: movzx ecx, dl
    rcx = t403;

    // 0x141697781: and esi, ecx
    rsi = t404;

    // 0x141697783: mov r11, rsi
    r11 = v16231;

    // 0x141697797: mov rsi, r14
    rsi = v16137;

    // 0x14169779a: xor rsi, rdx
    rsi = t405;

    // 0x14169779d: imul rsi, rdx
    rsi = t406;

    // 0x1416977a1: mov rcx, rsi
    rcx = v16262;

    // 0x1416977a4: shr rcx, 0x3c
    rcx = t407;

    // 0x1416977a8: mov rdi, rsi
    rdi = v16262;

    // 0x1416977ab: shr rdi, 0x20
    rdi = t408;

    // 0x1416977af: shr rdi, cl
    rdi = t409;

    // 0x1416977b2: xor rdi, rsi
    rdi = t410;

    // 0x1416977b5: imul rdi, rdx
    rdi = t411;

    // 0x1416977b9: xor rdi, rax
    rdi = t412;

    // 0x1416977bc: sub rdi, r13
    rdi = t413;

    // 0x1416977c3: sub rdi, r10
    rdi = t414;

    // 0x1416977d0: add r9, rdi
    r9 = t415;

    // 0x1416977d3: imul r9, r11
    r9 = t416;

    // 0x1416977e4: seta r14b
    r14 = t417;

    // 0x1416977f6: mov r11, r12
    r11 = v15374;

    // 0x1416977f9: xor r11, rdx
    r11 = v16366;

    // 0x141697800: mov rcx, r11
    rcx = v16377;

    // 0x141697807: mov rax, r11
    rax = v16377;

    // 0x141697811: lea rcx, [r10 + r9]
    rcx = t418;

    // 0x141697819: add rcx, r13
    rcx = t419;

    // 0x141697826: sub rdi, rcx
    rdi = t420;

    // 0x14169783a: mov rbx, r12
    rbx = v15374;

    // 0x14169783d: xor rbx, r11
    rbx = v16448;

    // 0x141697844: mov rcx, rbx
    rcx = v16459;

    // 0x14169784b: mov rdx, rbx
    rdx = v16459;

    // 0x141697869: mov r10, r12
    r10 = v15374;

    // 0x14169786c: xor r10, r11
    r10 = v16506;

    // 0x141697873: mov rcx, r10
    rcx = v16517;

    // 0x14169787a: mov rbx, r10
    rbx = v16517;

    // 0x1416978c6: mov rcx, qword ptr [rbp - 0x20]
    rcx = v14954;

    // 0x1416978ca: mov rdx, qword ptr [rcx + 8]
    rdx = v12377;

    // 0x1416978d9: mov rsi, qword ptr [rcx + 0x100]
    rsi = v6550;

    // 0x1416978f9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v14400;

    // 0x141697913: mov r15, r12
    r15 = v15374;

    // 0x141697916: xor r15, r10
    r15 = v16690;

    // 0x14169791d: mov rcx, r15
    rcx = v16701;

    // 0x141697924: mov r14, r15
    r14 = v16701;

    // 0x141697938: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v14458;

    // 0x14169793f: mov rbx, qword ptr [rbp - 0x50]
    rbx = v15041;

    // 0x141697978: xor r12, r10
    r12 = v16800;

    // 0x14169797f: mov rcx, r12
    rcx = v16809;

    // 0x141697986: mov r11, r12
    r11 = v16809;

    // 0x14169799a: mov rax, r11
    rax = v16849;

    // 0x14169799d: sub rax, r13
    rax = t421;

    // 0x1416979a0: sub rax, qword ptr [rbp - 0x68]
    rax = t422;

    // 0x1416979a4: sub rax, r9
    rax = t423;

    // 0x1416979a7: sub rax, rdi
    rax = v16874;

    // 0x1416979b4: add r9, rax
    r9 = t424;

    // 0x1416979b7: add r8, qword ptr [rbp - 0x38]
    r8 = t425;

    // 0x1416979bb: add r8, qword ptr [rbp - 0x90]
    r8 = v16900;

    // 0x1416979c2: add r8, qword ptr [rbp - 0x78]
    r8 = t426;

    // 0x1416979c6: add r8, rdi
    r8 = v16916;

    // 0x1416979d3: add r14, r8
    r14 = t427;

    // 0x1416979da: add r14, r9
    r14 = v16934;

    // 0x1416979e8: or r8, qword ptr [rbp - 0xc0]
    r8 = v14336;

    // 0x1416979ef: mov rcx, qword ptr [rbp - 0x18]
    rcx = v16675;

    // 0x1416979f3: sub rdx, rcx
    rdx = v16630;

    // 0x1416979f6: mov rdi, rsi
    rdi = v16793;

    // 0x1416979f9: mov r15, qword ptr [rbp - 0x58]
    r15 = v16604;

    // 0x1416979fd: or rdi, r15
    rdi = v16984;

    // 0x141697a00: or r8, qword ptr [rbp - 0x28]
    r8 = v16107;

    // 0x141697a04: or r8, qword ptr [rbp - 0x30]
    r8 = v16993;

    // 0x141697a08: or r8, rdi
    r8 = v17000;

    // 0x141697a0b: mov r13, qword ptr [rbp - 0x88]
    r13 = v16231;

    // 0x141697a12: or r8, r13
    r8 = t428;

    // 0x141697a15: imul rdx, r8
    rdx = t429;

    // 0x141697a19: add rdx, rcx
    rdx = v17023;

    // 0x141697a1c: mov r9, qword ptr [rbp - 0x48]
    r9 = v14251;

    // 0x141697a20: mov r10, qword ptr [rbp - 0x50]
    r10 = v15041;

    // 0x141697a24: sub r9, r10
    r9 = t430;

    // 0x141697a27: imul r9, r8
    r9 = t431;

    // 0x141697a2b: add r9, r10
    r9 = t432;

    // 0x141697a2e: mov r8, qword ptr [rbp - 0x10]
    r8 = v16204;

    // 0x141697a32: or r8, qword ptr [rbp - 0x98]
    r8 = t433;

    // 0x141697a39: mov r10, qword ptr [rbp - 0x60]
    r10 = v16658;

    // 0x141697a3d: mov rcx, qword ptr [rbp - 0x70]
    rcx = v16645;

    // 0x141697a41: sub rcx, r10
    rcx = v17070;

    // 0x141697a44: mov bl, byte ptr [rbp - 3]
    rbx = t434;

    // 0x141697a49: or r8, qword ptr [rbp - 0xa0]
    r8 = t435;

    // 0x141697a50: mov r12, qword ptr [rbp - 0x20]
    r12 = v14954;

    // 0x141697a65: setne dl
    rdx = t436;

    // 0x141697a68: or dl, bl
    rdx = t436;

    // 0x141697a6a: and dl, al
    rdx = t437;

    // 0x141697a6c: movzx eax, dl
    rax = t438;

    // 0x141697a6f: or rax, rdi
    rax = v17149;

    // 0x141697a72: imul rax, rcx
    rax = t439;

    // 0x141697a76: add rax, r10
    rax = v17158;

    // 0x141697a8f: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v15789;

    // 0x141697aad: sub rdi, rdx
    rdi = v17210;

    // 0x141697ab0: mov r8, rdi
    r8 = v17222;

    // 0x141697ac0: add rdx, rax
    rdx = v17183;

    // 0x141697ad4: add rax, rdi
    rax = v17252;

    // 0x141697ae9: mov r11, qword ptr [rbp - 0x80]
    r11 = v16632;

    // 0x141697af0: add rax, qword ptr [rbp - 0x38]
    rax = t440;

    // 0x141697b06: mov r9, qword ptr [rbp - 0xb0]
    r9 = v15586;

    // 0x141697b0d: imul rax, r9
    rax = v17314;

    // 0x141697b1b: imul r9, rdx
    r9 = v17322;

    // 0x141697b31: mov r8, r13
    r8 = v17014;

    // 0x141697b34: or r8, qword ptr [rbp - 0x28]
    r8 = t441;

    // 0x141697b38: sub r9, rdx
    r9 = v17324;

    // 0x141697b48: imul rdi, r8
    rdi = t442;

    // 0x141697b4c: sub r9, rdi
    r9 = t443;

    // 0x141697b59: add r8, r9
    r8 = t444;

    // 0x141697b60: sub r9, r8
    r9 = v17373;

    // 0x141697b63: mov r10, r9
    r10 = v17395;

    // 0x141697b70: add r9, r10
    r9 = t445;

    // 0x141697b7a: add rax, rdx
    rax = v17419;

    // 0x141697b7d: add rax, rdi
    rax = t446;

    // 0x141697b80: add rax, r8
    rax = v17435;

    // 0x141697b83: add rax, r9
    rax = v17443;

    // 0x141697b90: add rdx, rax
    rdx = t447;

    // 0x141697b93: add rdx, r14
    rdx = t448;

    // 0x141697b9d: pop rbp
    rbp = v13327;

    // 0x1403d4548: mov rsp, r12
    rsp = v17096;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v17027;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12476;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = 0x0;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12683;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v17051;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = 0x0;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v17162;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = 0x0;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = 0x0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12999;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d4558: ret
    rsp = 0x7fff001ff100;

    // 0x14045775f: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x77;
    *(uint64_t*)0x7fff001fee38 = 0x140457764;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t449;
    *(uint8_t*)0x7fff001fee4e = t450;
    *(uint8_t*)0x7fff001fee4d = t451;
    *(uint8_t*)0x7fff001fee4c = t452;
    *(uint8_t*)0x7fff001fee4b = t453;
    *(uint8_t*)0x7fff001fee4a = t454;
    *(uint8_t*)0x7fff001fee49 = t455;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t456;
    *(uint8_t*)0x7fff001fee76 = t457;
    *(uint8_t*)0x7fff001fee75 = t458;
    *(uint8_t*)0x7fff001fee74 = t459;
    *(uint8_t*)0x7fff001fee73 = t460;
    *(uint8_t*)0x7fff001fee72 = t461;
    *(uint8_t*)0x7fff001fee71 = t462;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t463;
    *(uint8_t*)0x7fff001fee96 = t464;
    *(uint8_t*)0x7fff001fee95 = t465;
    *(uint8_t*)0x7fff001fee94 = t466;
    *(uint8_t*)0x7fff001fee93 = t467;
    *(uint8_t*)0x7fff001fee92 = t468;
    *(uint8_t*)0x7fff001fee91 = t469;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t470;
    *(uint8_t*)0x7fff001feece = t471;
    *(uint8_t*)0x7fff001feecd = t472;
    *(uint8_t*)0x7fff001feecc = t473;
    *(uint8_t*)0x7fff001feecb = t474;
    *(uint8_t*)0x7fff001feeca = t475;
    *(uint8_t*)0x7fff001feec9 = t476;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t477;
    *(uint8_t*)0x7fff001fee26 = t478;
    *(uint8_t*)0x7fff001fee25 = t479;
    *(uint8_t*)0x7fff001fee24 = t480;
    *(uint8_t*)0x7fff001fee23 = t481;
    *(uint8_t*)0x7fff001fee22 = t482;
    *(uint8_t*)0x7fff001fee21 = t483;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t484;
    *(uint8_t*)0x7fff001fef2e = t485;
    *(uint8_t*)0x7fff001fef2d = t486;
    *(uint8_t*)0x7fff001fef2c = t487;
    *(uint8_t*)0x7fff001fef2b = t488;
    *(uint8_t*)0x7fff001fef2a = t489;
    *(uint8_t*)0x7fff001fef29 = t490;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t491;
    *(uint8_t*)0x7fff001fef3e = t492;
    *(uint8_t*)0x7fff001fef3d = t493;
    *(uint8_t*)0x7fff001fef3c = t494;
    *(uint8_t*)0x7fff001fef3b = t495;
    *(uint8_t*)0x7fff001fef3a = t496;
    *(uint8_t*)0x7fff001fef39 = t497;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t498;
    *(uint8_t*)0x7fff001fef46 = t499;
    *(uint8_t*)0x7fff001fef45 = t500;
    *(uint8_t*)0x7fff001fef44 = t501;
    *(uint8_t*)0x7fff001fef43 = t502;
    *(uint8_t*)0x7fff001fef42 = t503;
    *(uint8_t*)0x7fff001fef41 = t504;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t505;
    *(uint8_t*)0x7fff001fef66 = t506;
    *(uint8_t*)0x7fff001fef65 = t507;
    *(uint8_t*)0x7fff001fef64 = t508;
    *(uint8_t*)0x7fff001fef63 = t509;
    *(uint8_t*)0x7fff001fef62 = t510;
    *(uint8_t*)0x7fff001fef61 = t511;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t512;
    *(uint8_t*)0x7fff001fef96 = t513;
    *(uint8_t*)0x7fff001fef95 = t514;
    *(uint8_t*)0x7fff001fef94 = t515;
    *(uint8_t*)0x7fff001fef93 = t516;
    *(uint8_t*)0x7fff001fef92 = t517;
    *(uint8_t*)0x7fff001fef91 = t518;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t519;
    *(uint8_t*)0x7fff001fef9e = t520;
    *(uint8_t*)0x7fff001fef9d = t521;
    *(uint8_t*)0x7fff001fef9c = t522;
    *(uint8_t*)0x7fff001fef9b = t523;
    *(uint8_t*)0x7fff001fef9a = t524;
    *(uint8_t*)0x7fff001fef99 = t525;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t526;
    *(uint8_t*)0x7fff001fefb6 = t527;
    *(uint8_t*)0x7fff001fefb5 = t528;
    *(uint8_t*)0x7fff001fefb4 = t529;
    *(uint8_t*)0x7fff001fefb3 = t530;
    *(uint8_t*)0x7fff001fefb2 = t531;
    *(uint8_t*)0x7fff001fefb1 = t532;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14045776e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fd58b2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fd58c3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c6b1bb: push rbp
    *(uint8_t*)0x7fff001fee37 = t505;
    *(uint8_t*)0x7fff001fee36 = t506;
    *(uint8_t*)0x7fff001fee35 = t507;
    *(uint8_t*)0x7fff001fee34 = t508;
    *(uint8_t*)0x7fff001fee33 = t509;
    *(uint8_t*)0x7fff001fee32 = t510;
    *(uint8_t*)0x7fff001fee31 = t511;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c6b1d6: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x140c6b1f9: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x99bc639834d1b3fd;

    // 0x140c6b20c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x99bc639834d1b3fe;

    // 0x140c6b20f: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x140c6b21a: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2860;

    // 0x140c6b242: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x140c6b2df: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v3094;

    // 0x140c6b2f9: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2993;

    // 0x140c6b331: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v3196;

    // 0x140c6b367: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3109;

    // 0x140c6b36e: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3276;

    // 0x140c6b379: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t533;
    *(uint8_t*)0x7fff001fed4e = t534;
    *(uint8_t*)0x7fff001fed4d = t535;
    *(uint8_t*)0x7fff001fed4c = t536;
    *(uint8_t*)0x7fff001fed4b = t537;
    *(uint8_t*)0x7fff001fed4a = t538;
    *(uint8_t*)0x7fff001fed49 = t539;
    *(uint64_t*)0x7fff001fed48 = v3289;

    // 0x140c6b384: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t540;
    *(uint8_t*)0x7fff001fee16 = t541;
    *(uint8_t*)0x7fff001fee15 = t542;
    *(uint8_t*)0x7fff001fee14 = t543;
    *(uint8_t*)0x7fff001fee13 = t544;
    *(uint8_t*)0x7fff001fee12 = t545;
    *(uint8_t*)0x7fff001fee11 = t546;
    *(uint64_t*)0x7fff001fee10 = v3302;

    // 0x140c6b38c: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3315;

    // 0x140c6b397: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t547;
    *(uint8_t*)0x7fff001fee06 = t548;
    *(uint8_t*)0x7fff001fee05 = t549;
    *(uint8_t*)0x7fff001fee04 = t550;
    *(uint8_t*)0x7fff001fee03 = t551;
    *(uint8_t*)0x7fff001fee02 = t552;
    *(uint8_t*)0x7fff001fee01 = t553;
    *(uint64_t*)0x7fff001fee00 = v3328;

    // 0x140c6b3a2: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3341;

    // 0x140c6b3b0: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t554;
    *(uint8_t*)0x7fff001fed26 = t555;
    *(uint8_t*)0x7fff001fed25 = t556;
    *(uint8_t*)0x7fff001fed24 = t557;
    *(uint8_t*)0x7fff001fed23 = t558;
    *(uint8_t*)0x7fff001fed22 = t559;
    *(uint8_t*)0x7fff001fed21 = t560;
    *(uint64_t*)0x7fff001fed20 = v3354;

    // 0x140c6b3be: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t561;
    *(uint8_t*)0x7fff001fed1e = t562;
    *(uint8_t*)0x7fff001fed1d = t563;
    *(uint8_t*)0x7fff001fed1c = t564;
    *(uint8_t*)0x7fff001fed1b = t565;
    *(uint8_t*)0x7fff001fed1a = t566;
    *(uint8_t*)0x7fff001fed19 = t567;
    *(uint64_t*)0x7fff001fed18 = v3367;

    // 0x140c6b3cc: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t568;
    *(uint8_t*)0x7fff001fed16 = t569;
    *(uint8_t*)0x7fff001fed15 = t570;
    *(uint8_t*)0x7fff001fed14 = t571;
    *(uint8_t*)0x7fff001fed13 = t572;
    *(uint8_t*)0x7fff001fed12 = t573;
    *(uint8_t*)0x7fff001fed11 = t574;
    *(uint64_t*)0x7fff001fed10 = v3380;

    // 0x140c6b3da: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t575;
    *(uint8_t*)0x7fff001fed66 = t576;
    *(uint8_t*)0x7fff001fed65 = t577;
    *(uint8_t*)0x7fff001fed64 = t578;
    *(uint8_t*)0x7fff001fed63 = t579;
    *(uint8_t*)0x7fff001fed62 = t580;
    *(uint8_t*)0x7fff001fed61 = t581;
    *(uint64_t*)0x7fff001fed60 = v3393;

    // 0x140c6b3e8: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t582;
    *(uint8_t*)0x7fff001fedc6 = t583;
    *(uint8_t*)0x7fff001fedc5 = t584;
    *(uint8_t*)0x7fff001fedc4 = t585;
    *(uint8_t*)0x7fff001fedc3 = t586;
    *(uint8_t*)0x7fff001fedc2 = t587;
    *(uint8_t*)0x7fff001fedc1 = t588;
    *(uint64_t*)0x7fff001fedc0 = v3406;

    // 0x140c6b3f3: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t589;
    *(uint8_t*)0x7fff001fed06 = t590;
    *(uint8_t*)0x7fff001fed05 = t591;
    *(uint8_t*)0x7fff001fed04 = t592;
    *(uint8_t*)0x7fff001fed03 = t593;
    *(uint8_t*)0x7fff001fed02 = t594;
    *(uint8_t*)0x7fff001fed01 = t595;
    *(uint64_t*)0x7fff001fed00 = v3419;

    // 0x140c6b408: mov dword ptr [rcx + r8], eax
    *(uint32_t*)0x7fff001ff02c = 0x0;

    // 0x140c6b422: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c6b428: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v3478;

    // 0x140c6b442: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3495;

    // 0x140c6b46b: mov qword ptr [rcx + r11], rdx
    *(uint8_t*)0x7fff001fecf7 = t575;
    *(uint8_t*)0x7fff001fecf6 = t576;
    *(uint8_t*)0x7fff001fecf5 = t577;
    *(uint8_t*)0x7fff001fecf4 = t578;
    *(uint8_t*)0x7fff001fecf3 = t579;
    *(uint8_t*)0x7fff001fecf2 = t580;
    *(uint8_t*)0x7fff001fecf1 = t581;
    *(uint64_t*)0x7fff001fecf0 = v3393;

    // 0x140c6b4d2: mov qword ptr [r8 + rcx], r9
    *(uint64_t*)0x7fff001fecf0 = v3676;

    // 0x140c6b50f: lea r8d, [rax + rcx]
    *(bytes<0>*)<sym> = t596;

    // 0x140c6b513: and r8d, edi
    *(bytes<0>*)<sym> = t597;

    // 0x140c6b519: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t598;
    *(uint8_t*)0x7fff001fed5e = t599;
    *(uint8_t*)0x7fff001fed5d = t600;
    *(uint8_t*)0x7fff001fed5c = t601;
    *(uint8_t*)0x7fff001fed5b = t602;
    *(uint8_t*)0x7fff001fed5a = t603;
    *(uint8_t*)0x7fff001fed59 = t604;
    *(uint64_t*)0x7fff001fed58 = v3722;

    // 0x140c6b533: cmp r10d, r8d
    *(bytes<0>*)<sym> = t605;

    // 0x140c6b539: add r9d, ebx
    *(bytes<0>*)<sym> = t606;

    // 0x140c6b53f: and edi, r11d
    *(bytes<0>*)<sym> = t607;

    // 0x140c6b554: add ecx, r10d
    *(bytes<0>*)<sym> = t608;

    // 0x140c6b55a: cmp r14d, edi
    *(bytes<0>*)<sym> = t609;

    // 0x140c6b564: test r9d, 0xffffff
    *(bytes<0>*)<sym> = t610;

    // 0x140c6b56f: and r11d, ebx
    *(bytes<0>*)<sym> = t611;

    // 0x140c6b572: or r11d, r10d
    *(bytes<0>*)<sym> = t612;

    // 0x140c6b575: add r11d, ecx
    *(bytes<0>*)<sym> = t613;

    // 0x140c6b674: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4203;

    // 0x140c6b6c6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xde300de8c988adcd;

    // 0x140c6b6da: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4321;

    // 0x140c6b70e: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v4392;

    // 0x140c6b7c4: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4597;

    // 0x140c6b7e2: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v4637;

    // 0x140c6b7ff: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4674;

    // 0x140c6b851: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v4776;

    // 0x140c6b88c: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4840;

    // 0x140c6b89a: mov qword ptr [rbp - 0x100], r9
    *(uint64_t*)0x7fff001fed30 = v4871;

    // 0x140c6b975: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v4909;

    // 0x140c6b9a8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c6b9ea: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v5267;

    // 0x140c6b9fd: movzx r9d, byte ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t614;

    // 0x140c6ba7b: cmp rdx, rcx
    *(bytes<0>*)<sym> = t615;

    // 0x140c6babd: cmp r12, rcx
    *(bytes<0>*)<sym> = t616;

    // 0x140c6baff: cmp r12, rcx
    *(bytes<0>*)<sym> = t617;

    // 0x140c6bb06: and edx, r11d
    *(bytes<0>*)<sym> = t618;

    // 0x140c6bb3b: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t619;
    *(uint8_t*)0x7fff001fed76 = t620;
    *(uint8_t*)0x7fff001fed75 = t621;
    *(uint8_t*)0x7fff001fed74 = t622;
    *(uint8_t*)0x7fff001fed73 = t623;
    *(uint8_t*)0x7fff001fed72 = t624;
    *(uint8_t*)0x7fff001fed71 = t625;
    *(uint64_t*)0x7fff001fed70 = v5667;

    // 0x140c6bb7c: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = t626;
    *(uint8_t*)0x7fff001fed6e = t627;
    *(uint8_t*)0x7fff001fed6d = t628;
    *(uint8_t*)0x7fff001fed6c = t629;
    *(uint8_t*)0x7fff001fed6b = t630;
    *(uint8_t*)0x7fff001fed6a = t631;
    *(uint8_t*)0x7fff001fed69 = t632;
    *(uint64_t*)0x7fff001fed68 = v5770;

    // 0x140c6bb83: and edx, r15d
    *(bytes<0>*)<sym> = t633;

    // 0x140c6bb8d: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v5747;

    // 0x140c6bbd0: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v5209;

    // 0x140c6bbde: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v5923;

    // 0x140c6bbeb: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v5947;

    // 0x140c6bc94: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6131;

    // 0x140c6bcc3: mov qword ptr [r15], rbx
    *(uint64_t*)0x7fff001fee40 = v5955;

    // 0x140c6bcc6: mov qword ptr [r15 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t634;
    *(uint8_t*)0x7fff001fee4e = t635;
    *(uint8_t*)0x7fff001fee4d = t636;
    *(uint8_t*)0x7fff001fee4c = t637;
    *(uint8_t*)0x7fff001fee4b = t638;
    *(uint8_t*)0x7fff001fee4a = t639;
    *(uint8_t*)0x7fff001fee49 = t640;
    *(uint64_t*)0x7fff001fee48 = v6082;

    // 0x140c6bcca: mov qword ptr [r15 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t641;
    *(uint8_t*)0x7fff001fee76 = t642;
    *(uint8_t*)0x7fff001fee75 = t643;
    *(uint8_t*)0x7fff001fee74 = t644;
    *(uint8_t*)0x7fff001fee73 = t645;
    *(uint8_t*)0x7fff001fee72 = t646;
    *(uint8_t*)0x7fff001fee71 = t647;
    *(uint64_t*)0x7fff001fee70 = v6153;

    // 0x140c6bcee: mov qword ptr [r15 + 0x48], rdi
    *(uint64_t*)0x7fff001fee88 = v6264;

    // 0x140c6bd3e: mov qword ptr [r15 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t648;
    *(uint8_t*)0x7fff001feece = t649;
    *(uint8_t*)0x7fff001feecd = t650;
    *(uint8_t*)0x7fff001feecc = t651;
    *(uint8_t*)0x7fff001feecb = t652;
    *(uint8_t*)0x7fff001feeca = t653;
    *(uint8_t*)0x7fff001feec9 = t654;
    *(uint64_t*)0x7fff001feec8 = v6358;

    // 0x140c6bd89: mov qword ptr [r15 + 0xa8], rdi
    *(uint64_t*)0x7fff001feee8 = v6439;

    // 0x140c6bdb0: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v6475;

    // 0x140c6bdcc: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t655;
    *(uint8_t*)0x7fff001fef2e = t656;
    *(uint8_t*)0x7fff001fef2d = t657;
    *(uint8_t*)0x7fff001fef2c = t658;
    *(uint8_t*)0x7fff001fef2b = t659;
    *(uint8_t*)0x7fff001fef2a = t660;
    *(uint8_t*)0x7fff001fef29 = t661;
    *(uint64_t*)0x7fff001fef28 = v6517;

    // 0x140c6bde4: mov qword ptr [r15 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t662;
    *(uint8_t*)0x7fff001fef46 = t663;
    *(uint8_t*)0x7fff001fef45 = t664;
    *(uint8_t*)0x7fff001fef44 = t665;
    *(uint8_t*)0x7fff001fef43 = t666;
    *(uint8_t*)0x7fff001fef42 = t667;
    *(uint8_t*)0x7fff001fef41 = t668;
    *(uint64_t*)0x7fff001fef40 = v6550;

    // 0x140c6be07: mov qword ptr [r15 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t669;
    *(uint8_t*)0x7fff001fef66 = t670;
    *(uint8_t*)0x7fff001fef65 = t671;
    *(uint8_t*)0x7fff001fef64 = t672;
    *(uint8_t*)0x7fff001fef63 = t673;
    *(uint8_t*)0x7fff001fef62 = t674;
    *(uint8_t*)0x7fff001fef61 = t675;
    *(uint64_t*)0x7fff001fef60 = v6581;

    // 0x140c6be4d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6642;

    // 0x140c6c004: mov qword ptr [rsi + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t676;
    *(uint8_t*)0x7fff001fef9e = t677;
    *(uint8_t*)0x7fff001fef9d = t678;
    *(uint8_t*)0x7fff001fef9c = t679;
    *(uint8_t*)0x7fff001fef9b = t680;
    *(uint8_t*)0x7fff001fef9a = t681;
    *(uint8_t*)0x7fff001fef99 = t682;
    *(uint64_t*)0x7fff001fef98 = v7175;

    // 0x140c6c03d: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t683;
    *(uint8_t*)0x7fff001fefb6 = t684;
    *(uint8_t*)0x7fff001fefb5 = t685;
    *(uint8_t*)0x7fff001fefb4 = t686;
    *(uint8_t*)0x7fff001fefb3 = t687;
    *(uint8_t*)0x7fff001fefb2 = t688;
    *(uint8_t*)0x7fff001fefb1 = t689;
    *(uint64_t*)0x7fff001fefb0 = v7247;

    // 0x140c6c11e: mov qword ptr [rdx + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7512;

    // 0x140c6c13f: mov qword ptr [rdx + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7547;

    // 0x141475d66: push rbp
    *(uint8_t*)0x7fff001fee37 = t690;
    *(uint8_t*)0x7fff001fee36 = t691;
    *(uint8_t*)0x7fff001fee35 = t692;
    *(uint8_t*)0x7fff001fee34 = t693;
    *(uint8_t*)0x7fff001fee33 = t694;
    *(uint8_t*)0x7fff001fee32 = t695;
    *(uint8_t*)0x7fff001fee31 = t696;
    *(uint64_t*)0x7fff001fee30 = v7762;

    // 0x141475d8f: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x71;
    *(uint8_t*)0x7fff001fed56 = 0x99;
    *(uint8_t*)0x7fff001fed55 = 0xc;
    *(uint8_t*)0x7fff001fed54 = 0x87;
    *(uint8_t*)0x7fff001fed53 = 0xa4;
    *(uint8_t*)0x7fff001fed52 = 0x64;
    *(uint8_t*)0x7fff001fed51 = 0x10;
    *(uint64_t*)0x7fff001fed50 = v7789;

    // 0x141475db7: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v7832;

    // 0x141475dbb: cmp rax, r14
    *(bytes<0>*)<sym> = 0xb0;

    // 0x141475dd9: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd95d3a54749b3e44;

    // 0x141475df8: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v7882;

    // 0x141475e10: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v7953;

    // 0x141475e20: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6f17986f5a3a9499;

    // 0x141475e26: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v7987;

    // 0x141475e3a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6f17986f5a3a949a;

    // 0x141475e49: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v8019;

    // 0x141475e50: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8017;

    // 0x141475e84: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8093;

    // 0x141475efd: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141475f06: cmp r10, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x141475f18: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v8282;

    // 0x141475f46: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v8334;

    // 0x141475f61: cmp rax, r14
    *(bytes<0>*)<sym> = 0xb8;

    // 0x141475f74: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v8393;

    // 0x141475f89: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v8423;

    // 0x141475f97: cmp rax, r14
    *(bytes<0>*)<sym> = 0xc0;

    // 0x141475fa6: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v8472;

    // 0x141475fb4: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v8500;

    // 0x141475fc4: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf001ff000;

    // 0x141475fd3: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v8551;

    // 0x141475fe4: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v8579;

    // 0x141475ff7: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf001ff000;

    // 0x141476006: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v8630;

    // 0x141476017: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v8658;

    // 0x141476028: cmp rax, r14
    *(bytes<0>*)<sym> = 0xd8;

    // 0x14147603a: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v8709;

    // 0x14147604b: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8737;

    // 0x141476058: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf0;
    *(uint64_t*)0x7fff001fed38 = v8353;

    // 0x141476065: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf001ff000;

    // 0x141476074: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v8801;

    // 0x141476088: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v7903;

    // 0x14147608c: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v8829;

    // 0x14147609d: cmp rax, r14
    *(bytes<0>*)<sym> = 0xe8;

    // 0x1414760af: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v8893;

    // 0x1414760d4: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v8924;

    // 0x1414760f2: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v8971;

    // 0x141476107: mov edx, edi
    *(bytes<0>*)<sym> = t697;

    // 0x141476109: and edx, r8d
    *(bytes<0>*)<sym> = t698;

    // 0x14147610c: mov ecx, edi
    *(bytes<0>*)<sym> = t697;

    // 0x14147611a: and ecx, r8d
    *(bytes<0>*)<sym> = t699;

    // 0x141476120: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = t700;
    *(uint8_t*)0x7fff001feca6 = t701;
    *(uint8_t*)0x7fff001feca5 = t702;
    *(uint8_t*)0x7fff001feca4 = t703;
    *(uint8_t*)0x7fff001feca3 = t704;
    *(uint8_t*)0x7fff001feca2 = t705;
    *(uint8_t*)0x7fff001feca1 = t706;
    *(uint64_t*)0x7fff001feca0 = v8986;

    // 0x14147612b: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v7752;

    // 0x141476132: mov r12d, eax
    *(bytes<0>*)<sym> = t707;

    // 0x141476135: and r12d, r8d
    *(bytes<0>*)<sym> = t708;

    // 0x141476141: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147614e: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141476157: sub eax, r10d
    *(bytes<0>*)<sym> = t707;

    // 0x14147615d: and r8d, eax
    *(bytes<0>*)<sym> = t709;

    // 0x141476176: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141476185: test r12d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14147619b: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414761b1: add r8d, edi
    *(bytes<0>*)<sym> = t710;

    // 0x1414762b0: cmp rdi, rcx
    *(bytes<0>*)<sym> = t711;

    // 0x1414762bb: and ecx, eax
    *(bytes<0>*)<sym> = t712;

    // 0x141476353: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v9748;

    // 0x14147635e: mov qword ptr [rbp - 0x148], r13
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v9763;

    // 0x141476368: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf001ff000;

    // 0x141476399: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v9803;

    // 0x1414763a5: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v9860;

    // 0x1414763c2: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = t713;
    *(uint8_t*)0x7fff001fedbe = t714;
    *(uint8_t*)0x7fff001fedbd = t715;
    *(uint8_t*)0x7fff001fedbc = t716;
    *(uint8_t*)0x7fff001fedbb = t717;
    *(uint8_t*)0x7fff001fedba = t718;
    *(uint8_t*)0x7fff001fedb9 = t719;
    *(uint64_t*)0x7fff001fedb8 = v9650;

    // 0x1414763dd: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x41;
    *(uint8_t*)0x7fff001fed4e = 0xeb;
    *(uint8_t*)0x7fff001fed4d = 0x3b;
    *(uint8_t*)0x7fff001fed4c = 0xe4;
    *(uint8_t*)0x7fff001fed4b = 0x9b;
    *(uint8_t*)0x7fff001fed4a = 0xa7;
    *(uint8_t*)0x7fff001fed49 = 0xdc;
    *(uint64_t*)0x7fff001fed48 = v8920;

    // 0x141476458: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x40;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x3d;
    *(uint64_t*)0x7fff001feca8 = v10061;

    // 0x14147646f: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x5c;
    *(uint8_t*)0x7fff001fed0e = 0x91;
    *(uint8_t*)0x7fff001fed0d = 0x24;
    *(uint8_t*)0x7fff001fed0c = 0xf4;
    *(uint8_t*)0x7fff001fed0b = 0x57;
    *(uint8_t*)0x7fff001fed0a = 0xdc;
    *(uint8_t*)0x7fff001fed09 = 0x20;
    *(uint64_t*)0x7fff001fed08 = v10084;

    // 0x141476535: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v10316;

    // 0x141476540: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v10331;

    // 0x141476582: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v10414;

    // 0x14147658a: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t720;
    *(uint8_t*)0x7fff001fed1e = t721;
    *(uint8_t*)0x7fff001fed1d = t722;
    *(uint8_t*)0x7fff001fed1c = t723;
    *(uint8_t*)0x7fff001fed1b = t724;
    *(uint8_t*)0x7fff001fed1a = t725;
    *(uint8_t*)0x7fff001fed19 = t726;
    *(uint64_t*)0x7fff001fed18 = v10427;

    // 0x141476595: mov qword ptr [rbp - 0x160], r15
    *(uint8_t*)0x7fff001fecd7 = t727;
    *(uint8_t*)0x7fff001fecd6 = t728;
    *(uint8_t*)0x7fff001fecd5 = t729;
    *(uint8_t*)0x7fff001fecd4 = t730;
    *(uint8_t*)0x7fff001fecd3 = t731;
    *(uint8_t*)0x7fff001fecd2 = t732;
    *(uint8_t*)0x7fff001fecd1 = t733;
    *(uint64_t*)0x7fff001fecd0 = v10440;

    // 0x1414765a0: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x60;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x4;
    *(uint64_t*)0x7fff001fedc8 = v10453;

    // 0x1414765a8: mov qword ptr [rbp - 0x168], r15
    *(uint8_t*)0x7fff001feccf = t734;
    *(uint8_t*)0x7fff001fecce = t735;
    *(uint8_t*)0x7fff001feccd = t736;
    *(uint8_t*)0x7fff001feccc = t737;
    *(uint8_t*)0x7fff001feccb = t738;
    *(uint8_t*)0x7fff001fecca = t739;
    *(uint8_t*)0x7fff001fecc9 = t740;
    *(uint64_t*)0x7fff001fecc8 = v10466;

    // 0x1414765b6: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t741;
    *(uint8_t*)0x7fff001fee0e = t742;
    *(uint8_t*)0x7fff001fee0d = t743;
    *(uint8_t*)0x7fff001fee0c = t744;
    *(uint8_t*)0x7fff001fee0b = t745;
    *(uint8_t*)0x7fff001fee0a = t746;
    *(uint8_t*)0x7fff001fee09 = t747;
    *(uint64_t*)0x7fff001fee08 = v10479;

    // 0x1414765c1: mov qword ptr [rbp - 0x170], r15
    *(uint8_t*)0x7fff001fecc7 = t748;
    *(uint8_t*)0x7fff001fecc6 = t749;
    *(uint8_t*)0x7fff001fecc5 = t750;
    *(uint8_t*)0x7fff001fecc4 = t751;
    *(uint8_t*)0x7fff001fecc3 = t752;
    *(uint8_t*)0x7fff001fecc2 = t753;
    *(uint8_t*)0x7fff001fecc1 = t754;
    *(uint64_t*)0x7fff001fecc0 = v10492;

    // 0x1414765cf: mov qword ptr [rbp - 0x178], r15
    *(uint8_t*)0x7fff001fecbf = t755;
    *(uint8_t*)0x7fff001fecbe = t756;
    *(uint8_t*)0x7fff001fecbd = t757;
    *(uint8_t*)0x7fff001fecbc = t758;
    *(uint8_t*)0x7fff001fecbb = t759;
    *(uint8_t*)0x7fff001fecba = t760;
    *(uint8_t*)0x7fff001fecb9 = t761;
    *(uint64_t*)0x7fff001fecb8 = v10505;

    // 0x1414765dd: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t762;
    *(uint8_t*)0x7fff001fecde = t763;
    *(uint8_t*)0x7fff001fecdd = t764;
    *(uint8_t*)0x7fff001fecdc = t765;
    *(uint8_t*)0x7fff001fecdb = t766;
    *(uint8_t*)0x7fff001fecda = t767;
    *(uint8_t*)0x7fff001fecd9 = t768;
    *(uint64_t*)0x7fff001fecd8 = v10518;

    // 0x1414765eb: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t769;
    *(uint8_t*)0x7fff001fedc6 = t770;
    *(uint8_t*)0x7fff001fedc5 = t771;
    *(uint8_t*)0x7fff001fedc4 = t772;
    *(uint8_t*)0x7fff001fedc3 = t773;
    *(uint8_t*)0x7fff001fedc2 = t774;
    *(uint8_t*)0x7fff001fedc1 = t775;
    *(uint64_t*)0x7fff001fedc0 = v10531;

    // 0x1414765f6: mov qword ptr [rbp - 0x180], r15
    *(uint8_t*)0x7fff001fecb7 = t776;
    *(uint8_t*)0x7fff001fecb6 = t777;
    *(uint8_t*)0x7fff001fecb5 = t778;
    *(uint8_t*)0x7fff001fecb4 = t779;
    *(uint8_t*)0x7fff001fecb3 = t780;
    *(uint8_t*)0x7fff001fecb2 = t781;
    *(uint8_t*)0x7fff001fecb1 = t782;
    *(uint64_t*)0x7fff001fecb0 = v10544;

    // 0x141476605: mov qword ptr [r8 + rcx], r11
    *(uint64_t*)0x7fff001ff0b0 = v10559;

    // 0x14147661f: cmp r9, rax
    *(bytes<0>*)<sym> = 0xd06fa93d09429ac5;

    // 0x1414766e3: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v10813;

    // 0x141476744: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x93c42a9b9a7b01d1;

    // 0x14147677d: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10990;

    // 0x14147678e: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xa5;
    *(uint8_t*)0x7fff001fed36 = 0x23;
    *(uint8_t*)0x7fff001fed35 = 0x46;
    *(uint8_t*)0x7fff001fed34 = 0xe2;
    *(uint8_t*)0x7fff001fed33 = 0x55;
    *(uint8_t*)0x7fff001fed32 = 0xe3;
    *(uint8_t*)0x7fff001fed31 = 0xd9;
    *(uint64_t*)0x7fff001fed30 = v11021;

    // 0x14147679c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xad;
    *(uint8_t*)0x7fff001fedd6 = 0x2a;
    *(uint8_t*)0x7fff001fedd5 = 0x90;
    *(uint8_t*)0x7fff001fedd4 = 0x70;
    *(uint8_t*)0x7fff001fedd3 = 0x52;
    *(uint8_t*)0x7fff001fedd2 = 0xc8;
    *(uint8_t*)0x7fff001fedd1 = 0x4c;
    *(uint64_t*)0x7fff001fedd0 = v11041;

    // 0x1414767e5: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t783;
    *(uint8_t*)0x7fff001fece6 = t784;
    *(uint8_t*)0x7fff001fece5 = t785;
    *(uint8_t*)0x7fff001fece4 = t786;
    *(uint8_t*)0x7fff001fece3 = t787;
    *(uint8_t*)0x7fff001fece2 = t788;
    *(uint8_t*)0x7fff001fece1 = t789;
    *(uint64_t*)0x7fff001fece0 = v11137;

    // 0x14147680d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11190;

    // 0x141476916: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11496;

    // 0x141476930: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v11536;

    // 0x141476943: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11553;

    // 0x141476959: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v11570;

    // 0x141476972: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11587;

    // 0x141476985: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v11604;

    // 0x14147699e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v11621;

    // 0x1414769b7: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v11638;

    // 0x1414769de: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x2e;
    *(uint8_t*)0x7fff001fed5a = 0xd4;
    *(uint8_t*)0x7fff001fed59 = 0x7c;
    *(uint64_t*)0x7fff001fed58 = v11661;

    // 0x1414769ef: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v11676;

    // 0x1414769fe: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11691;

    // 0x141476a43: mov qword ptr [r14 + rsi], rcx
    *(uint8_t*)0x7fff001feda7 = 0x5c;
    *(uint8_t*)0x7fff001feda6 = 0x91;
    *(uint8_t*)0x7fff001feda5 = 0x24;
    *(uint8_t*)0x7fff001feda4 = 0xf4;
    *(uint8_t*)0x7fff001feda3 = 0x57;
    *(uint8_t*)0x7fff001feda2 = 0xdc;
    *(uint8_t*)0x7fff001feda1 = 0x20;
    *(uint64_t*)0x7fff001feda0 = v11748;

    // 0x141476a4a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11765;

    // 0x141476a58: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t790;
    *(uint8_t*)0x7fff001fede6 = t791;
    *(uint8_t*)0x7fff001fede5 = t792;
    *(uint8_t*)0x7fff001fede4 = t793;
    *(uint8_t*)0x7fff001fede3 = t794;
    *(uint8_t*)0x7fff001fede2 = t795;
    *(uint8_t*)0x7fff001fede1 = t796;
    *(uint64_t*)0x7fff001fede0 = v11794;

    // 0x141476a96: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x1a;
    *(uint8_t*)0x7fff001fee1e = 0x80;
    *(uint8_t*)0x7fff001fee1d = 0x51;
    *(uint8_t*)0x7fff001fee1c = 0xfc;
    *(uint8_t*)0x7fff001fee1b = 0x4b;
    *(uint8_t*)0x7fff001fee1a = 0xe1;
    *(uint8_t*)0x7fff001fee19 = 0xb5;
    *(uint64_t*)0x7fff001fee18 = v11894;

    // 0x141476adc: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t797;
    *(uint8_t*)0x7fff001fed86 = t798;
    *(uint8_t*)0x7fff001fed85 = t799;
    *(uint8_t*)0x7fff001fed84 = t800;
    *(uint8_t*)0x7fff001fed83 = t801;
    *(uint8_t*)0x7fff001fed82 = t802;
    *(uint8_t*)0x7fff001fed81 = t803;
    *(uint64_t*)0x7fff001fed80 = v11958;

    // 0x141476ae9: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t804;
    *(uint8_t*)0x7fff001fed8e = t805;
    *(uint8_t*)0x7fff001fed8d = t806;
    *(uint8_t*)0x7fff001fed8c = t807;
    *(uint8_t*)0x7fff001fed8b = t808;
    *(uint8_t*)0x7fff001fed8a = t809;
    *(uint8_t*)0x7fff001fed89 = t810;
    *(uint64_t*)0x7fff001fed88 = v11985;

    // 0x141476af0: imul ecx, dword ptr [rbp - 0x70], 0x769b6b77
    *(bytes<0>*)<sym> = t811;

    // 0x141476b08: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t812;
    *(uint8_t*)0x7fff001fedae = t813;
    *(uint8_t*)0x7fff001fedad = t814;
    *(uint8_t*)0x7fff001fedac = t815;
    *(uint8_t*)0x7fff001fedab = t816;
    *(uint8_t*)0x7fff001fedaa = t817;
    *(uint8_t*)0x7fff001feda9 = t818;
    *(uint64_t*)0x7fff001feda8 = v12023;

    // 0x141476b43: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12074;

    // 0x141476b6d: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v12109;

    // 0x141476b96: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12138;

    // 0x141476bde: add qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t819;
    *(uint8_t*)0x7fff001fede6 = t820;
    *(uint8_t*)0x7fff001fede5 = t821;
    *(uint8_t*)0x7fff001fede4 = t822;
    *(uint8_t*)0x7fff001fede3 = t823;
    *(uint8_t*)0x7fff001fede2 = t824;
    *(uint8_t*)0x7fff001fede1 = t825;
    *(uint64_t*)0x7fff001fede0 = t240;

    // 0x141476bed: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v12264;

    // 0x141476c05: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v12289;

    // 0x141476c4c: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x1a;
    *(uint8_t*)0x7fff001fee46 = 0x80;
    *(uint8_t*)0x7fff001fee45 = 0x51;
    *(uint8_t*)0x7fff001fee44 = 0xfc;
    *(uint8_t*)0x7fff001fee43 = 0x4b;
    *(uint8_t*)0x7fff001fee42 = 0xe1;
    *(uint8_t*)0x7fff001fee41 = 0xb5;
    *(uint64_t*)0x7fff001fee40 = v12387;

    // 0x141476c50: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t826;
    *(uint8_t*)0x7fff001fee4e = t827;
    *(uint8_t*)0x7fff001fee4d = t828;
    *(uint8_t*)0x7fff001fee4c = t829;
    *(uint8_t*)0x7fff001fee4b = t830;
    *(uint8_t*)0x7fff001fee4a = t831;
    *(uint8_t*)0x7fff001fee49 = t832;
    *(uint64_t*)0x7fff001fee48 = v12377;

    // 0x141476c69: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x80;
    *(uint8_t*)0x7fff001fee16 = 0x5b;
    *(uint8_t*)0x7fff001fee15 = 0x5b;
    *(uint8_t*)0x7fff001fee14 = 0xc0;
    *(uint8_t*)0x7fff001fee13 = 0x7c;
    *(uint8_t*)0x7fff001fee12 = 0x37;
    *(uint8_t*)0x7fff001fee11 = 0x34;
    *(uint64_t*)0x7fff001fee10 = v12415;

    // 0x141476c98: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t833;
    *(uint8_t*)0x7fff001fee76 = t834;
    *(uint8_t*)0x7fff001fee75 = t835;
    *(uint8_t*)0x7fff001fee74 = t836;
    *(uint8_t*)0x7fff001fee73 = t837;
    *(uint8_t*)0x7fff001fee72 = t838;
    *(uint8_t*)0x7fff001fee71 = t839;
    *(uint64_t*)0x7fff001fee70 = v12476;

    // 0x141476cb4: mov qword ptr [r12 + 0x48], rcx
    *(uint64_t*)0x7fff001fee88 = v12518;

    // 0x141476cd1: mov qword ptr [r12 + 0x50], rcx
    *(uint64_t*)0x7fff001fee90 = v12553;

    // 0x141476cf5: mov qword ptr [r12 + 0x88], r10
    *(uint64_t*)0x7fff001feec8 = v12619;

    // 0x141476d1a: mov qword ptr [r12 + 0xa8], rcx
    *(uint64_t*)0x7fff001feee8 = v12648;

    // 0x141476d37: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t840;
    *(uint8_t*)0x7fff001fef2e = t841;
    *(uint8_t*)0x7fff001fef2d = t842;
    *(uint8_t*)0x7fff001fef2c = t843;
    *(uint8_t*)0x7fff001fef2b = t844;
    *(uint8_t*)0x7fff001fef2a = t845;
    *(uint8_t*)0x7fff001fef29 = t846;
    *(uint64_t*)0x7fff001fef28 = v12683;

    // 0x141476d5a: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t847;
    *(uint8_t*)0x7fff001fef36 = t848;
    *(uint8_t*)0x7fff001fef35 = t849;
    *(uint8_t*)0x7fff001fef34 = t850;
    *(uint8_t*)0x7fff001fef33 = t816;
    *(uint8_t*)0x7fff001fef32 = t817;
    *(uint8_t*)0x7fff001fef31 = t818;
    *(uint64_t*)0x7fff001fef30 = v12734;

    // 0x141476d7a: mov qword ptr [r12 + 0xf8], rcx
    *(uint64_t*)0x7fff001fef38 = v12769;

    // 0x141476da0: mov qword ptr [r12 + 0x120], r9
    *(uint64_t*)0x7fff001fef60 = v12828;

    // 0x141476dc0: mov qword ptr [r12 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v12863;

    // 0x141476e0d: mov qword ptr [r12 + 0x158], rcx
    *(uint64_t*)0x7fff001fef98 = v12964;

    // 0x141476e2d: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t851;
    *(uint8_t*)0x7fff001fefb6 = t852;
    *(uint8_t*)0x7fff001fefb5 = t853;
    *(uint8_t*)0x7fff001fefb4 = t854;
    *(uint8_t*)0x7fff001fefb3 = t855;
    *(uint8_t*)0x7fff001fefb2 = t856;
    *(uint8_t*)0x7fff001fefb1 = t857;
    *(uint64_t*)0x7fff001fefb0 = v12999;

    // 0x141476e74: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v13082;

    // 0x141476eab: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v13139;

    // 0x141476ecb: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v13170;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v13331;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t858;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0b7 = v2644;
    *(uint8_t*)0x7fff001ff0b6 = v2645;
    *(uint8_t*)0x7fff001ff0b5 = v2646;
    *(uint8_t*)0x7fff001ff0b4 = v2647;
    *(uint8_t*)0x7fff001ff0b3 = v2648;
    *(uint8_t*)0x7fff001ff0b2 = v2649;
    *(uint8_t*)0x7fff001ff0b1 = v2650;
    *(uint8_t*)0x7fff001ff0af = v13008;
    *(uint8_t*)0x7fff001ff0ae = v13009;
    *(uint8_t*)0x7fff001ff0ad = v13010;
    *(uint8_t*)0x7fff001ff0ac = v13011;
    *(uint8_t*)0x7fff001ff0ab = v13012;
    *(uint8_t*)0x7fff001ff0aa = v13013;
    *(uint8_t*)0x7fff001ff0a9 = v13014;
    *(uint128_t*)0x7fff001ff0a8 = v13417;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;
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
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t859;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff047 = v2494;
    *(uint8_t*)0x7fff001ff046 = v2495;
    *(uint8_t*)0x7fff001ff045 = v2496;
    *(uint8_t*)0x7fff001ff044 = v2497;
    *(uint8_t*)0x7fff001ff043 = v2498;
    *(uint8_t*)0x7fff001ff042 = v2499;
    *(uint8_t*)0x7fff001ff041 = v2500;
    *(uint8_t*)0x7fff001ff040 = v2501;
    *(uint8_t*)0x7fff001ff03f = v6559;
    *(uint8_t*)0x7fff001ff03e = v6560;
    *(uint8_t*)0x7fff001ff03d = v6561;
    *(uint8_t*)0x7fff001ff03c = v6562;
    *(uint8_t*)0x7fff001ff03b = v6563;
    *(uint8_t*)0x7fff001ff03a = v6564;
    *(uint8_t*)0x7fff001ff039 = v6565;
    *(uint128_t*)0x7fff001ff038 = v13628;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t860;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v12778;
    *(uint8_t*)0x7fff001ff036 = v12779;
    *(uint8_t*)0x7fff001ff035 = v12780;
    *(uint8_t*)0x7fff001ff034 = v12781;
    *(uint8_t*)0x7fff001ff033 = v12782;
    *(uint8_t*)0x7fff001ff032 = v12783;
    *(uint8_t*)0x7fff001ff031 = v12784;
    *(uint8_t*)0x7fff001ff030 = v12785;
    *(uint8_t*)0x7fff001ff02f = v12743;
    *(uint8_t*)0x7fff001ff02e = v12744;
    *(uint8_t*)0x7fff001ff02d = v12745;
    *(uint8_t*)0x7fff001ff02c = v12746;
    *(uint8_t*)0x7fff001ff02b = v12747;
    *(uint8_t*)0x7fff001ff02a = v12748;
    *(uint8_t*)0x7fff001ff029 = v12749;
    *(uint128_t*)0x7fff001ff028 = v13659;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t861;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v12692;
    *(uint8_t*)0x7fff001ff026 = v12693;
    *(uint8_t*)0x7fff001ff025 = v12694;
    *(uint8_t*)0x7fff001ff024 = v12695;
    *(uint8_t*)0x7fff001ff023 = v12696;
    *(uint8_t*)0x7fff001ff022 = v12697;
    *(uint8_t*)0x7fff001ff021 = v12698;
    *(uint8_t*)0x7fff001ff020 = v12699;
    *(uint8_t*)0x7fff001ff01f = v2431;
    *(uint8_t*)0x7fff001ff01e = v2432;
    *(uint8_t*)0x7fff001ff01d = v2433;
    *(uint8_t*)0x7fff001ff01c = v2434;
    *(uint8_t*)0x7fff001ff01b = v2435;
    *(uint8_t*)0x7fff001ff01a = v2436;
    *(uint8_t*)0x7fff001ff019 = v2437;
    *(uint128_t*)0x7fff001ff018 = v13690;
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
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x3d;
    *(uint128_t*)0x7fff001feff8 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001fefe5 = 0x7f;
    *(uint8_t*)0x7fff001fefe4 = 0xff;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x1f;
    *(uint8_t*)0x7fff001fefe1 = 0xf0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fefc8 = 0x2;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t862;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2143;
    *(uint8_t*)0x7fff001fef76 = v2144;
    *(uint8_t*)0x7fff001fef75 = v2145;
    *(uint8_t*)0x7fff001fef74 = v2146;
    *(uint8_t*)0x7fff001fef73 = v2147;
    *(uint8_t*)0x7fff001fef72 = v2148;
    *(uint8_t*)0x7fff001fef71 = v2149;
    *(uint8_t*)0x7fff001fef6f = v12485;
    *(uint8_t*)0x7fff001fef6e = v12486;
    *(uint8_t*)0x7fff001fef6d = v12487;
    *(uint8_t*)0x7fff001fef6c = v12488;
    *(uint8_t*)0x7fff001fef6b = v12489;
    *(uint8_t*)0x7fff001fef6a = v12490;
    *(uint8_t*)0x7fff001fef69 = v12491;
    *(uint128_t*)0x7fff001fef68 = v14021;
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
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t863;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v12401;
    *(uint8_t*)0x7fff001fef46 = v12402;
    *(uint8_t*)0x7fff001fef45 = v12403;
    *(uint8_t*)0x7fff001fef44 = v12404;
    *(uint8_t*)0x7fff001fef43 = v12405;
    *(uint8_t*)0x7fff001fef42 = v12406;
    *(uint8_t*)0x7fff001fef41 = v12407;
    *(uint8_t*)0x7fff001fef3f = v12390;
    *(uint8_t*)0x7fff001fef3e = v12391;
    *(uint8_t*)0x7fff001fef3d = v12392;
    *(uint8_t*)0x7fff001fef3c = v12393;
    *(uint8_t*)0x7fff001fef3b = v12394;
    *(uint8_t*)0x7fff001fef3a = v12395;
    *(uint8_t*)0x7fff001fef39 = v12396;
    *(uint128_t*)0x7fff001fef38 = v14112;

    // 0x1401940f9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fef38 = v14167;

    // 0x14019410a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff0d8 = v14188;

    // 0x14169714a: push rbp
    *(uint8_t*)0x7fff001fef27 = t864;
    *(uint8_t*)0x7fff001fef26 = t865;
    *(uint8_t*)0x7fff001fef25 = t866;
    *(uint8_t*)0x7fff001fef24 = t867;
    *(uint8_t*)0x7fff001fef23 = t868;
    *(uint8_t*)0x7fff001fef22 = t869;
    *(uint8_t*)0x7fff001fef21 = t870;
    *(uint64_t*)0x7fff001fef20 = v13327;

    // 0x141697184: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x172aaf8d42b65fb9;

    // 0x141697187: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fef1d = 0x0;

    // 0x141697195: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x172aaf8d42b65fba;

    // 0x1416971ac: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6598c8c9c471e502;

    // 0x1416971bc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6598c8c9c471e501;

    // 0x1416971bf: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001feee7 = 0xc4;
    *(uint8_t*)0x7fff001feee6 = 0xa2;
    *(uint8_t*)0x7fff001feee5 = 0xfb;
    *(uint8_t*)0x7fff001feee4 = 0xa1;
    *(uint8_t*)0x7fff001feee3 = 0xc2;
    *(uint8_t*)0x7fff001feee2 = 0x6f;
    *(uint8_t*)0x7fff001feee1 = 0xb8;
    *(uint64_t*)0x7fff001feee0 = v14253;

    // 0x1416971cb: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v14336;

    // 0x1416971ff: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fef08 = v14400;

    // 0x14169722a: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fee6f = 0x23;
    *(uint8_t*)0x7fff001fee6e = 0x57;
    *(uint8_t*)0x7fff001fee6d = 0x54;
    *(uint8_t*)0x7fff001fee6c = 0x89;
    *(uint8_t*)0x7fff001fee6b = 0x7d;
    *(uint8_t*)0x7fff001fee6a = 0x55;
    *(uint8_t*)0x7fff001fee69 = 0xda;
    *(uint64_t*)0x7fff001fee68 = v14458;

    // 0x141697258: imul esi, esi, 0x3c9
    *(bytes<0>*)<sym> = t871;

    // 0x14169725e: add esi, edx
    *(bytes<0>*)<sym> = t872;

    // 0x141697263: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001feedf = v13671;
    *(uint8_t*)0x7fff001feede = v13672;
    *(uint8_t*)0x7fff001feedd = v13673;
    *(uint8_t*)0x7fff001feedc = v13674;
    *(uint8_t*)0x7fff001feedb = v13675;
    *(uint8_t*)0x7fff001feeda = v13676;
    *(uint8_t*)0x7fff001feed9 = v13677;
    *(uint64_t*)0x7fff001feed8 = v14251;

    // 0x141697267: shl r8d, 0xa
    *(bytes<0>*)<sym> = t873;

    // 0x14169726b: sub r8d, eax
    *(bytes<0>*)<sym> = t874;

    // 0x14169727e: add edx, r8d
    *(bytes<0>*)<sym> = t875;

    // 0x141697284: adc edx, esi
    *(bytes<0>*)<sym> = t876;

    // 0x141697286: and edx, 0x3ff
    *(bytes<0>*)<sym> = t877;

    // 0x141697292: mov ecx, eax
    *(bytes<0>*)<sym> = t878;

    // 0x141697294: and ecx, r8d
    *(bytes<0>*)<sym> = t879;

    // 0x141697297: add ecx, ecx
    *(bytes<0>*)<sym> = t880;

    // 0x141697299: lea r11d, [rax + r8]
    *(bytes<0>*)<sym> = t881;

    // 0x1416972a2: and r11d, esi
    *(bytes<0>*)<sym> = t882;

    // 0x1416972a5: neg ecx
    *(bytes<0>*)<sym> = t883;

    // 0x1416972a7: add ecx, eax
    *(bytes<0>*)<sym> = t884;

    // 0x1416972a9: add ecx, 0x1f5952
    *(bytes<0>*)<sym> = t885;

    // 0x1416972af: and ecx, esi
    *(bytes<0>*)<sym> = t886;

    // 0x1416972bf: and edi, 0x790908
    *(bytes<0>*)<sym> = t887;

    // 0x1416972c8: cmp r11d, r8d
    *(bytes<0>*)<sym> = t888;

    // 0x1416972d2: cmp ecx, r11d
    *(bytes<0>*)<sym> = t889;

    // 0x1416972d9: add r9d, r10d
    *(bytes<0>*)<sym> = t890;

    // 0x1416972e2: lea r14d, [r9 + r15]
    *(bytes<0>*)<sym> = t891;

    // 0x1416972e9: and r11d, esi
    *(bytes<0>*)<sym> = t892;

    // 0x1416972ec: sub r14d, edi
    *(bytes<0>*)<sym> = t893;

    // 0x1416972ef: sub r14d, r8d
    *(bytes<0>*)<sym> = t894;

    // 0x1416972f2: and esi, r14d
    *(bytes<0>*)<sym> = t895;

    // 0x1416972fc: shl edx, 0x12
    *(bytes<0>*)<sym> = t896;

    // 0x141697306: or r14d, edx
    *(bytes<0>*)<sym> = t897;

    // 0x14169730d: and eax, 0x23a4
    *(bytes<0>*)<sym> = t898;

    // 0x141697318: cmp r11d, r15d
    *(bytes<0>*)<sym> = t899;

    // 0x141697321: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t900;

    // 0x14169732b: and edx, r10d
    *(bytes<0>*)<sym> = t901;

    // 0x14169732e: or edx, r12d
    *(bytes<0>*)<sym> = t902;

    // 0x141697331: or edi, r8d
    *(bytes<0>*)<sym> = t903;

    // 0x141697334: neg edi
    *(bytes<0>*)<sym> = t904;

    // 0x141697339: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t905;

    // 0x141697343: and r9d, r8d
    *(bytes<0>*)<sym> = t906;

    // 0x141697348: cmp esi, r11d
    *(bytes<0>*)<sym> = t907;

    // 0x14169734f: or edi, r9d
    *(bytes<0>*)<sym> = t908;

    // 0x141697352: or edi, eax
    *(bytes<0>*)<sym> = t909;

    // 0x14169735e: add edx, r14d
    *(bytes<0>*)<sym> = t910;

    // 0x141697361: sub edx, edi
    *(bytes<0>*)<sym> = t911;

    // 0x141697363: add edx, 0x11d2
    *(bytes<0>*)<sym> = t912;

    // 0x1416973a5: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001feed7 = t913;
    *(uint8_t*)0x7fff001feed6 = t914;
    *(uint8_t*)0x7fff001feed5 = t915;
    *(uint8_t*)0x7fff001feed4 = t916;
    *(uint8_t*)0x7fff001feed3 = t917;
    *(uint8_t*)0x7fff001feed2 = t918;
    *(uint8_t*)0x7fff001feed1 = t919;
    *(uint64_t*)0x7fff001feed0 = v15041;

    // 0x1416974a6: cmp r9, rax
    *(bytes<0>*)<sym> = t920;

    // 0x1416974ac: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xef;
    *(uint64_t*)0x7fff001fef00 = v14954;

    // 0x1416974dd: and r13d, edi
    *(bytes<0>*)<sym> = t921;

    // 0x141697570: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v15586;

    // 0x1416975d0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe24ef314ec88d527;

    // 0x1416975e3: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v15711;

    // 0x141697619: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fee7f = 0xf4;
    *(uint8_t*)0x7fff001fee7e = 0x67;
    *(uint8_t*)0x7fff001fee7d = 0xaa;
    *(uint8_t*)0x7fff001fee7c = 0x11;
    *(uint8_t*)0x7fff001fee7b = 0x25;
    *(uint8_t*)0x7fff001fee7a = 0xf2;
    *(uint8_t*)0x7fff001fee79 = 0x61;
    *(uint64_t*)0x7fff001fee78 = v15789;

    // 0x141697623: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001feeef = t922;
    *(uint8_t*)0x7fff001feeee = t923;
    *(uint8_t*)0x7fff001feeed = t924;
    *(uint8_t*)0x7fff001feeec = t925;
    *(uint8_t*)0x7fff001feeeb = t926;
    *(uint8_t*)0x7fff001feeea = t927;
    *(uint8_t*)0x7fff001feee9 = t928;
    *(uint64_t*)0x7fff001feee8 = v15802;

    // 0x1416976a9: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fee87 = t929;
    *(uint8_t*)0x7fff001fee86 = t930;
    *(uint8_t*)0x7fff001fee85 = t931;
    *(uint8_t*)0x7fff001fee84 = t932;
    *(uint8_t*)0x7fff001fee83 = t933;
    *(uint8_t*)0x7fff001fee82 = t934;
    *(uint8_t*)0x7fff001fee81 = t935;
    *(uint64_t*)0x7fff001fee80 = v15960;

    // 0x1416976ef: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fee8f = t936;
    *(uint8_t*)0x7fff001fee8e = t937;
    *(uint8_t*)0x7fff001fee8d = t938;
    *(uint8_t*)0x7fff001fee8c = t939;
    *(uint8_t*)0x7fff001fee8b = t940;
    *(uint8_t*)0x7fff001fee8a = t941;
    *(uint8_t*)0x7fff001fee89 = t942;
    *(uint64_t*)0x7fff001fee88 = v16040;

    // 0x1416976fd: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v16062;

    // 0x141697707: mov ecx, ebx
    *(bytes<0>*)<sym> = t943;

    // 0x14169771f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v16107;

    // 0x141697771: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fef17 = t944;
    *(uint8_t*)0x7fff001fef16 = t945;
    *(uint8_t*)0x7fff001fef15 = t946;
    *(uint8_t*)0x7fff001fef14 = t947;
    *(uint8_t*)0x7fff001fef13 = t948;
    *(uint8_t*)0x7fff001fef12 = t949;
    *(uint8_t*)0x7fff001fef11 = t950;
    *(uint64_t*)0x7fff001fef10 = v16204;

    // 0x14169777e: movzx ecx, dl
    *(bytes<0>*)<sym> = t951;
    *(bytes<0>*)<sym> = t952;

    // 0x141697781: and esi, ecx
    *(bytes<0>*)<sym> = t953;

    // 0x141697786: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fee9f = t954;
    *(uint8_t*)0x7fff001fee9e = t955;
    *(uint8_t*)0x7fff001fee9d = t956;
    *(uint8_t*)0x7fff001fee9c = t957;
    *(uint8_t*)0x7fff001fee9b = t958;
    *(uint8_t*)0x7fff001fee9a = t959;
    *(uint8_t*)0x7fff001fee99 = t960;
    *(uint64_t*)0x7fff001fee98 = v16231;

    // 0x1416977bf: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001feebf = t961;
    *(uint8_t*)0x7fff001feebe = t962;
    *(uint8_t*)0x7fff001feebd = t963;
    *(uint8_t*)0x7fff001feebc = t964;
    *(uint8_t*)0x7fff001feebb = t965;
    *(uint8_t*)0x7fff001feeba = t966;
    *(uint8_t*)0x7fff001feeb9 = t967;
    *(uint64_t*)0x7fff001feeb8 = v16120;

    // 0x1416977e1: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfdcb3f8265b56d64;

    // 0x1416977e8: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fef1f = 0x0;

    // 0x141697815: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001feeaf = t968;
    *(uint8_t*)0x7fff001feeae = t969;
    *(uint8_t*)0x7fff001feead = t970;
    *(uint8_t*)0x7fff001feeac = t971;
    *(uint8_t*)0x7fff001feeab = t972;
    *(uint8_t*)0x7fff001feeaa = t973;
    *(uint8_t*)0x7fff001feea9 = t974;
    *(uint64_t*)0x7fff001feea8 = v16406;

    // 0x1416978ae: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fef1e = 0x3c;

    // 0x1416978bb: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v16604;

    // 0x1416978d5: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x1;
    *(uint8_t*)0x7fff001feea3 = 0x40;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x3d;
    *(uint64_t*)0x7fff001feea0 = v16632;

    // 0x1416978e0: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001feeb7 = t975;
    *(uint8_t*)0x7fff001feeb6 = t976;
    *(uint8_t*)0x7fff001feeb5 = t977;
    *(uint8_t*)0x7fff001feeb4 = t978;
    *(uint8_t*)0x7fff001feeb3 = t979;
    *(uint8_t*)0x7fff001feeb2 = t980;
    *(uint8_t*)0x7fff001feeb1 = t981;
    *(uint64_t*)0x7fff001feeb0 = v16645;

    // 0x1416978eb: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v16658;

    // 0x141697901: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v16675;

    // 0x141697943: mov qword ptr [rcx + rsi], rbx
    *(uint8_t*)0x7fff001fee5f = t982;
    *(uint8_t*)0x7fff001fee5e = t983;
    *(uint8_t*)0x7fff001fee5d = t984;
    *(uint8_t*)0x7fff001fee5c = t985;
    *(uint8_t*)0x7fff001fee5b = t986;
    *(uint8_t*)0x7fff001fee5a = t987;
    *(uint8_t*)0x7fff001fee59 = t988;
    *(uint64_t*)0x7fff001fee58 = v16734;

    // 0x141697961: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe9f38434af2b32b8;

    // 0x141697a54: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fef3f = t989;
    *(uint8_t*)0x7fff001fef3e = t990;
    *(uint8_t*)0x7fff001fef3d = t991;
    *(uint8_t*)0x7fff001fef3c = t992;
    *(uint8_t*)0x7fff001fef3b = t993;
    *(uint8_t*)0x7fff001fef3a = t994;
    *(uint8_t*)0x7fff001fef39 = t995;
    *(uint64_t*)0x7fff001fef38 = v16946;

    // 0x141697a58: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fef47 = t996;
    *(uint8_t*)0x7fff001fef46 = t997;
    *(uint8_t*)0x7fff001fef45 = t998;
    *(uint8_t*)0x7fff001fef44 = t999;
    *(uint8_t*)0x7fff001fef43 = t1000;
    *(uint8_t*)0x7fff001fef42 = t1001;
    *(uint8_t*)0x7fff001fef41 = t1002;
    *(uint64_t*)0x7fff001fef40 = v17027;

    // 0x141697a5d: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001ff02f = t1003;
    *(uint8_t*)0x7fff001ff02e = t1004;
    *(uint8_t*)0x7fff001ff02d = t1005;
    *(uint8_t*)0x7fff001ff02c = t1006;
    *(uint8_t*)0x7fff001ff02b = t1007;
    *(uint8_t*)0x7fff001ff02a = t1008;
    *(uint8_t*)0x7fff001ff029 = t1009;
    *(uint64_t*)0x7fff001ff028 = v17051;

    // 0x141697a6c: movzx eax, dl
    *(bytes<0>*)<sym> = t1010;
    *(bytes<0>*)<sym> = t1011;

    // 0x141697a79: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001ff03f = t1012;
    *(uint8_t*)0x7fff001ff03e = t1013;
    *(uint8_t*)0x7fff001ff03d = t1014;
    *(uint8_t*)0x7fff001ff03c = t1015;
    *(uint8_t*)0x7fff001ff03b = t1016;
    *(uint8_t*)0x7fff001ff03a = t1017;
    *(uint8_t*)0x7fff001ff039 = t1018;
    *(uint64_t*)0x7fff001ff038 = v17162;

    // 0x141697ad7: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001ff0d7 = 0xaa;
    *(uint8_t*)0x7fff001ff0d6 = 0x4b;
    *(uint8_t*)0x7fff001ff0d5 = 0x1;
    *(uint8_t*)0x7fff001ff0d4 = 0xe3;
    *(uint8_t*)0x7fff001ff0d3 = 0x83;
    *(uint8_t*)0x7fff001ff0d2 = 0xd2;
    *(uint8_t*)0x7fff001ff0d1 = 0x13;
    *(uint64_t*)0x7fff001ff0d0 = v17264;

    // 0x141697af4: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff0df = t1019;
    *(uint8_t*)0x7fff001ff0de = t1020;
    *(uint8_t*)0x7fff001ff0dd = t1021;
    *(uint8_t*)0x7fff001ff0dc = t1022;
    *(uint8_t*)0x7fff001ff0db = t1023;
    *(uint8_t*)0x7fff001ff0da = t1024;
    *(uint8_t*)0x7fff001ff0d9 = t1025;
    *(uint64_t*)0x7fff001ff0d8 = v17295;

    // 0x1403d454b: call 0x14038d18e
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x1;
    *(uint8_t*)0x7fff001fef33 = 0x40;
    *(uint8_t*)0x7fff001fef32 = 0x3d;
    *(uint8_t*)0x7fff001fef31 = 0x45;
    *(uint64_t*)0x7fff001fef30 = 0x1403d4550;
```
