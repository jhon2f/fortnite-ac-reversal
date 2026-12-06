# Devirtualized pseudocode — chain bdll_1803ad359

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ad359` |
| seed | `0xa34dcb571b8badf4` |
| insns_emulated | `2025` |
| expected_insns | `1964` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803c7381` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1806 |
| raw mem_writes | 1927 |
| stmts after lifting | 3733 |
| constant-only writes before fold | 2007 |
| constant-only writes after fold  | 2007 |
| byte-stores coalesced | 202 |
| stmts killed by DCE | 1577 |
| CSE duplicate RHS avoided | 20 |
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
   rsp = 0x7fff001ff060
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3979 ^ v3977)
    t2 = (v3983 * v3977)
    t3 = (v3994 >> 0x3c)
    t4 = (v4003 >> 0x20)
    t5 = (v4005 >> (zext<64>(extract<7:0>(v3996)) & 0x3f))
    t6 = (v4012 ^ v3990)
    t7 = (v4031 * v3977)
    t8 = (v4044 ^ v4042)
    t9 = (v4048 * v4042)
   t10 = (v4059 >> 0x3c)
   t11 = (v4068 >> 0x20)
   t12 = (v4070 >> (zext<64>(extract<7:0>(v4061)) & 0x3f))
   t13 = (v4077 ^ v4055)
   t14 = (v4084 * v4042)
   t15 = (v4038 ^ v4091)
   t16 = (v4104 ^ v4102)
   t17 = (v4106 * v4102)
   t18 = (v4117 >> 0x3c)
   t19 = (v4126 >> 0x20)
   t20 = (v4128 >> (zext<64>(extract<7:0>(v4119)) & 0x3f))
   t21 = (v4142 + v4095)
   t22 = (v4135 ^ v4113)
   t23 = (v4152 * v4102)
   t24 = (v4159 ^ v4091)
   t25 = (v4172 ^ v4170)
   t26 = (v4185 * v4170)
   t27 = (v4196 >> 0x3c)
   t28 = (v4205 >> 0x20)
   t29 = (v4207 >> (zext<64>(extract<7:0>(v4198)) & 0x3f))
   t30 = (v4221 ^ v4163)
   t31 = (v4214 ^ v4192)
   t32 = (v4230 * v4170)
   t33 = (v4237 ^ v4091)
   t34 = (v4263 ^ v4256)
   t35 = (v4265 | v4223)
   t36 = concat(0x0, ((v4284 == 1) ? 0x1 : 0x0))
   t37 = (v4290 ^ v4288)
   t38 = (v4292 * v4288)
   t39 = (v4303 >> 0x3c)
   t40 = (v4312 >> 0x20)
   t41 = (v4314 >> (zext<64>(extract<7:0>(v4305)) & 0x3f))
   t42 = (v4321 ^ v4299)
   t43 = (v4328 * v4288)
   t44 = (v4335 ^ v4091)
   t45 = concat(0x0, ((v4361 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4365)
   t47 = (v4366 * v4144)
   t48 = (v4401 - v4373)
   t49 = (v4411 + v4373)
   t50 = (v4568 - v4560)
   t51 = (v4578 + v4570)
   t52 = (v4646 + v4560)
   t53 = (v4639 - v4650)
   t54 = (v4666 + v4658)
   t55 = (v4783 - v4650)
   t56 = (v4803 - v4793)
   t57 = (v4825 + v4817)
   t58 = (v4793 + v4424)
   t59 = (v4851 + v4843)
   t60 = -(v4873)
   t61 = (v4695 ^ v4450)
   t62 = (v4928 - v4930)
   t63 = (v4450 - v5052)
   t64 = (v4921 - v5052)
   t65 = (v5052 + v5062)
   t66 = (v5066 - v5062)
   t67 = (v5054 - v5062)
   t68 = (v5301 + v4865)
   t69 = (v6485 ^ v6481)
   t70 = (v6487 * v6481)
   t71 = (v6498 >> 0x3c)
   t72 = (v6507 >> 0x20)
   t73 = (v6509 >> (zext<64>(extract<7:0>(v6500)) & 0x3f))
   t74 = (v6516 ^ v6494)
   t75 = (v6527 * v6481)
   t76 = (v6540 ^ v6538)
   t77 = (v6544 * v6538)
   t78 = (v6555 >> 0x3c)
   t79 = (v6564 >> 0x20)
   t80 = (v6566 >> (zext<64>(extract<7:0>(v6557)) & 0x3f))
   t81 = (v6573 ^ v6551)
   t82 = (v6580 * v6538)
   t83 = (v6587 ^ v6534)
   t84 = (v6598 ^ v6591)
   t85 = (v6609 ^ v6607)
   t86 = (v6611 * v6607)
   t87 = (v6622 >> 0x3c)
   t88 = (v6631 >> 0x20)
   t89 = (v6633 >> (zext<64>(extract<7:0>(v6624)) & 0x3f))
   t90 = (v6640 ^ v6618)
   t91 = (v6647 * v6607)
   t92 = (v6654 ^ v6534)
   t93 = (v6665 ^ v6658)
   t94 = -(v6701)
   t95 = (v6674 | v6600)
   t96 = concat(0x0, ((v6807 == 1) ? 0x1 : 0x0))
   t97 = (v6824 ^ v6822)
   t98 = (v6826 * v6822)
   t99 = (v6837 >> 0x3c)
  t100 = (v6846 >> 0x20)
  t101 = (v6848 >> (zext<64>(extract<7:0>(v6839)) & 0x3f))
  t102 = concat(0x0, (((v6807 == 1) ? 0x1 : 0x0) & 0x1))
  t103 = (v6855 ^ v6833)
  t104 = (v6869 * v6822)
  t105 = (v6876 ^ v6534)
  t106 = (v6887 ^ v6880)
  t107 = concat(0x0, ((v6894 == 1) ? 0x1 : 0x0))
  t108 = zext<?>(v6912)
  t109 = zext<?>(v6915)
  t110 = (v6938 ^ v6936)
  t111 = (v6940 * v6936)
  t112 = (v6951 >> 0x3c)
  t113 = (v6960 >> 0x20)
  t114 = (v6962 >> (zext<64>(extract<7:0>(v6953)) & 0x3f))
  t115 = (v6969 ^ v6947)
  t116 = (v6976 * v6936)
  t117 = (v6983 ^ v6534)
  t118 = (v6772 + v6798)
  t119 = (v7023 + v6987)
  t120 = (v7025 + v7007)
  t121 = (v7033 * v6923)
  t122 = (v7015 + v7041)
  t123 = (v7007 - v7041)
  t124 = (v7065 ^ v7061)
  t125 = (v7067 * v7061)
  t126 = (v7078 >> 0x3c)
  t127 = (v7087 >> 0x20)
  t128 = (v7089 >> (zext<64>(extract<7:0>(v7080)) & 0x3f))
  t129 = (v7096 ^ v7074)
  t130 = (v7112 ^ v7110)
  t131 = (v7114 * v7110)
  t132 = (v7125 >> 0x3c)
  t133 = (v7134 >> 0x20)
  t134 = (v7136 >> (zext<64>(extract<7:0>(v7127)) & 0x3f))
  t135 = (v7103 * v7061)
  t136 = (v7143 ^ v7121)
  t137 = (v7154 * v7110)
  t138 = (v7161 ^ v7150)
  t139 = (v7174 ^ v7172)
  t140 = (v7176 * v7172)
  t141 = (v7187 >> 0x3c)
  t142 = (v7196 >> 0x20)
  t143 = (v7198 >> (zext<64>(extract<7:0>(v7189)) & 0x3f))
  t144 = (v7212 ^ v7165)
  t145 = (v7205 ^ v7183)
  t146 = (v7221 * v7172)
  t147 = (v7228 ^ v7150)
  t148 = (v7239 ^ v7232)
  t149 = concat(extract<63:8>(v7232), 0x0)
  t150 = (v7261 + v7053)
  t151 = (v7241 | v7214)
  t152 = concat(extract<63:8>(v7288), ((v7293 == 1) ? 0x1 : 0x0))
  t153 = (v7299 ^ v7297)
  t154 = (v7301 * v7297)
  t155 = (v7312 >> 0x3c)
  t156 = (v7321 >> 0x20)
  t157 = (v7323 >> (zext<64>(extract<7:0>(v7314)) & 0x3f))
  t158 = (v7330 ^ v7308)
  t159 = (v7337 * v7297)
  t160 = concat(extract<63:8>(v7288), 0x0)
  t161 = (v7344 ^ v7150)
  t162 = concat(0x0, ((v7377 == 1) ? 0x1 : 0x0))
  t163 = (v7063 ^ v7387)
  t164 = (v7389 * v7387)
  t165 = (v7400 >> 0x3c)
  t166 = (v7409 >> 0x20)
  t167 = (v7411 >> (zext<64>(extract<7:0>(v7402)) & 0x3f))
  t168 = (v7418 ^ v7396)
  t169 = (v7447 * v7387)
  t170 = (v7454 ^ v7150)
  t171 = (v7053 + v7458)
  t172 = (v7486 + v7478)
  t173 = (v7892 + v7053)
  t174 = (v7931 + v7923)
  t175 = (v8079 & v8081)
  t176 = (v8083 + v8083)
  t177 = (v8071 + v8081)
  t178 = (v8098 - v8090)
  t179 = (v8110 >> 0x23)
  t180 = zext<?>(v8128)
  t181 = (v8138 & v8136)
  t182 = (v8100 & v8136)
  t183 = (v8154 >> 0x24)
  t184 = zext<?>(v8178)
  t185 = (v8102 & v8136)
  t186 = zext<?>(v8202)
  t187 = (v8203 << 0x24)
  t188 = (v8187 - v8081)
  t189 = (v8218 + v8211)
  t190 = (v8242 | v6916)
  t191 = (v8244 * v8236)
  t192 = (v8266 * v8262)
  t193 = (v8268 + v8238)
  t194 = (v8280 * v8262)
  t195 = (v8297 + v8282)
  t196 = (v8323 + v8315)
  t197 = (v8081 - v8393)
  t198 = (v8769 | v6802)
  t199 = concat(extract<63:8>(v8813), ((v8776 == 0) ? 0x1 : 0x0))
  t200 = concat(extract<63:8>(v8813), (((v8776 == 0) ? 0x1 : 0x0) & 0xdc))
  t201 = zext<?>(v8854)
  t202 = (v9010 + v6722)
  t203 = (v9022 + v6703)
  t204 = (v9012 * v9037)
  t205 = (v9029 - v9039)
  t206 = (v9051 + v9043)
  t207 = -(v9039)
  t208 = (v9039 + v6764)
  t209 = (v9099 + v9091)
  t210 = (v9141 + v9143)
  t211 = (v9153 - v9134)
  t212 = (v9165 + v9157)
  t213 = (v9157 + v7458)
  t214 = (v9195 + v9187)
  t215 = (v9246 + v6987)
  t216 = (v9248 * v6916)
  t217 = (v9155 + v9260)
  t218 = (v9262 + v9256)
  t219 = (v9289 * v9037)
  t220 = (v9297 * v9037)
  t221 = (v9309 + v9305)
  t222 = (v9347 + v9337)
  t223 = (v9291 + v9143)
  t224 = (v9385 + v7985)
  t225 = (v9260 + v9393)
  t226 = (v9401 + 0x558fa)
  t227 = zext<?>(v9455)
  t228 = zext<?>(v9516)
  t229 = zext<?>(v9637)
  t230 = zext<?>(v9668)
  t231 = zext<?>(v9759)
  t232 = zext<?>(v9850)
  t233 = zext<?>(v9881)
  t234 = zext<?>(v9912)
  t235 = zext<?>(v9973)
  t236 = zext<?>(v10004)
  t237 = zext<?>(v10125)
  t238 = zext<?>(v10216)
  t239 = (v10269 + v10267)
  t240 = (v10290 + v10267)
  t241 = (v10271 + 0x17fffb669)
  t242 = (v10319 + v10311)
  t243 = concat(0x0, (((~(v10381) & ~(v10385)) == 1) ? 0x1 : 0x0))
  t244 = (v10389 ^ v10368)
  t245 = (v10400 + v10391)
  t246 = (v10416 + v10408)
  t247 = (v10418 * v10387)
  t248 = concat(0x0, ((v10463 == 1) ? 0x1 : 0x0))
  t249 = concat(0x0, (((~(v10493) & ~(v10497)) == 1) ? 0x1 : 0x0))
  t250 = concat(extract<63:8>(v11334), (extract<7:0>(v11334) & (((~(v10381) & ~(v10385)) == 1) ? 0x1 : 0x0)))
  t251 = zext<?>(v11471)
  t252 = (v11463 | v11485)
  t253 = (v11517 * v11510)
  t254 = (v11529 ^ v11527)
  t255 = (v11533 * v11527)
  t256 = (v11544 >> 0x3c)
  t257 = (v11553 >> 0x20)
  t258 = (v11555 >> (zext<64>(extract<7:0>(v11546)) & 0x3f))
  t259 = (v11569 + v11519)
  t260 = (v11562 ^ v11540)
  t261 = (v11581 * v11527)
  t262 = (v11594 ^ v11592)
  t263 = (v11598 * v11592)
  t264 = (v11609 >> 0x3c)
  t265 = (v11618 >> 0x20)
  t266 = (v11620 >> (zext<64>(extract<7:0>(v11611)) & 0x3f))
  t267 = (v11627 ^ v11605)
  t268 = (v11634 * v11592)
  t269 = (v11588 ^ v11641)
  t270 = (v11654 ^ v11652)
  t271 = (v11656 * v11652)
  t272 = (v11667 >> 0x3c)
  t273 = (v11676 >> 0x20)
  t274 = (v11678 >> (zext<64>(extract<7:0>(v11669)) & 0x3f))
  t275 = (v11692 + v11645)
  t276 = (v11685 ^ v11663)
  t277 = (v11702 * v11652)
  t278 = (v11709 ^ v11641)
  t279 = (v11722 ^ v11720)
  t280 = (v11735 * v11720)
  t281 = (v11746 >> 0x3c)
  t282 = (v11755 >> 0x20)
  t283 = (v11757 >> (zext<64>(extract<7:0>(v11748)) & 0x3f))
  t284 = (v11771 ^ v11713)
  t285 = (v11764 ^ v11742)
  t286 = (v11780 * v11720)
  t287 = (v11579 * v8373)
  t288 = (v11787 ^ v11641)
  t289 = (v11813 ^ v11806)
  t290 = (v11815 | v11773)
  t291 = concat(0x0, ((v11834 == 1) ? 0x1 : 0x0))
  t292 = (v11840 ^ v11838)
  t293 = (v11842 * v11838)
  t294 = (v11853 >> 0x3c)
  t295 = (v11862 >> 0x20)
  t296 = (v11864 >> (zext<64>(extract<7:0>(v11855)) & 0x3f))
  t297 = (v11871 ^ v11849)
  t298 = (v11878 * v11838)
  t299 = (v11885 ^ v11641)
  t300 = concat(0x0, ((v11911 == 1) ? 0x1 : 0x0))
  t301 = zext<?>(v11915)
  t302 = (v11916 * v11694)
  t303 = zext<?>(v11929)
  t304 = zext<?>(v11932)
  t305 = (v11953 - v11923)
  t306 = (v11955 * v11933)
  t307 = concat(extract<63:8>(v12025), ((((~(v10493) & ~(v10497)) == 1) ? 0x1 : 0x0) & 0x1))
  t308 = zext<?>(v12035)
  t309 = zext<?>(v12040)
  t310 = (v11963 + v11923)
  t311 = (v12123 - v12115)
  t312 = (v12133 + v12125)
  t313 = (v12135 * v12041)
  t314 = (v12201 + v12115)
  t315 = (v12194 - v12205)
  t316 = (v12221 + v12213)
  t317 = (v12231 ^ v10368)
  t318 = (v12240 + v12233)
  t319 = (v12254 * v12262)
  t320 = (v12338 - v12205)
  t321 = (v12358 - v12348)
  t322 = (v12360 * v11472)
  t323 = (v12350 - v12368)
  t324 = (v12380 + v12372)
  t325 = (v12348 + v11976)
  t326 = (v12390 + v12368)
  t327 = (v12406 + v12398)
  t328 = -(v12428)
  t329 = (v12430 * v12262)
  t330 = (v12440 + v12428)
  t331 = (v12250 ^ v12002)
  t332 = (v12483 - v12485)
  t333 = (v12487 * v12438)
  t334 = (v12495 + v12485)
  t335 = (v12537 * v12533)
  t336 = (v12543 * v12535)
  t337 = (v12557 + v12551)
  t338 = (v12559 * v12567)
  t339 = (v12551 - v12569)
  t340 = (v12533 + v12573)
  t341 = (v12593 | v12567)
  t342 = (v12002 - v12607)
  t343 = (v12600 * v12609)
  t344 = (v12476 - v12607)
  t345 = (v12607 + v12617)
  t346 = (v12621 - v12617)
  t347 = (v12609 - v12617)
  t348 = (v12637 * v12653)
  t349 = (v12629 + v12655)
  t350 = (v12645 - v12655)
  t351 = (v12108 + v11976)
  t352 = (v12737 + v12729)
  t353 = (v12778 + v12770)
  t354 = (v12780 * v12653)
  t355 = (v12770 - v12788)
  t356 = (v12792 + v12800)
  t357 = (v12539 + v10353)
  t358 = (v12814 + v12569)
  t359 = (v12830 + v12788)
  t360 = (v12854 + v12846)
  t361 = (v12856 + v12420)
  t362 = extract<63:56>(v2059)
  t363 = extract<55:48>(v2059)
  t364 = extract<47:40>(v2059)
  t365 = extract<39:32>(v2059)
  t366 = extract<31:24>(v2059)
  t367 = extract<23:16>(v2059)
  t368 = extract<15:8>(v2059)
  t369 = extract<63:56>(v2050)
  t370 = extract<55:48>(v2050)
  t371 = extract<47:40>(v2050)
  t372 = extract<39:32>(v2050)
  t373 = extract<31:24>(v2050)
  t374 = extract<23:16>(v2050)
  t375 = extract<15:8>(v2050)
  t376 = extract<63:56>(v2056)
  t377 = extract<55:48>(v2056)
  t378 = extract<47:40>(v2056)
  t379 = extract<39:32>(v2056)
  t380 = extract<31:24>(v2056)
  t381 = extract<23:16>(v2056)
  t382 = extract<15:8>(v2056)
  t383 = extract<63:56>(v2048)
  t384 = extract<55:48>(v2048)
  t385 = extract<47:40>(v2048)
  t386 = extract<39:32>(v2048)
  t387 = extract<31:24>(v2048)
  t388 = extract<23:16>(v2048)
  t389 = extract<15:8>(v2048)
  t390 = extract<63:56>(v2049)
  t391 = extract<55:48>(v2049)
  t392 = extract<47:40>(v2049)
  t393 = extract<39:32>(v2049)
  t394 = extract<31:24>(v2049)
  t395 = extract<23:16>(v2049)
  t396 = extract<15:8>(v2049)
  t397 = extract<63:56>(v2055)
  t398 = extract<55:48>(v2055)
  t399 = extract<47:40>(v2055)
  t400 = extract<39:32>(v2055)
  t401 = extract<31:24>(v2055)
  t402 = extract<23:16>(v2055)
  t403 = extract<15:8>(v2055)
  t404 = extract<63:56>(v2054)
  t405 = extract<55:48>(v2054)
  t406 = extract<47:40>(v2054)
  t407 = extract<39:32>(v2054)
  t408 = extract<31:24>(v2054)
  t409 = extract<23:16>(v2054)
  t410 = extract<15:8>(v2054)
  t411 = extract<63:56>(v2051)
  t412 = extract<55:48>(v2051)
  t413 = extract<47:40>(v2051)
  t414 = extract<39:32>(v2051)
  t415 = extract<31:24>(v2051)
  t416 = extract<23:16>(v2051)
  t417 = extract<15:8>(v2051)
  t418 = extract<63:56>(v2247)
  t419 = extract<55:48>(v2247)
  t420 = extract<47:40>(v2247)
  t421 = extract<39:32>(v2247)
  t422 = extract<31:24>(v2247)
  t423 = extract<23:16>(v2247)
  t424 = extract<15:8>(v2247)
  t425 = extract<63:56>(v2058)
  t426 = extract<55:48>(v2058)
  t427 = extract<47:40>(v2058)
  t428 = extract<39:32>(v2058)
  t429 = extract<31:24>(v2058)
  t430 = extract<23:16>(v2058)
  t431 = extract<15:8>(v2058)
  t432 = extract<63:56>(v2053)
  t433 = extract<55:48>(v2053)
  t434 = extract<47:40>(v2053)
  t435 = extract<39:32>(v2053)
  t436 = extract<31:24>(v2053)
  t437 = extract<23:16>(v2053)
  t438 = extract<15:8>(v2053)
  t439 = extract<63:56>(v2057)
  t440 = extract<55:48>(v2057)
  t441 = extract<47:40>(v2057)
  t442 = extract<39:32>(v2057)
  t443 = extract<31:24>(v2057)
  t444 = extract<23:16>(v2057)
  t445 = extract<15:8>(v2057)
  t446 = extract<63:56>(v4046)
  t447 = extract<55:48>(v4046)
  t448 = extract<47:40>(v4046)
  t449 = extract<39:32>(v4046)
  t450 = extract<31:24>(v4046)
  t451 = extract<23:16>(v4046)
  t452 = extract<15:8>(v4046)
  t453 = (v4339 - v4346)
  t454 = (extract<31:0>(v4363) & extract<31:0>(v4286))
  t455 = extract<63:56>(v4437)
  t456 = extract<55:48>(v4437)
  t457 = extract<47:40>(v4437)
  t458 = extract<39:32>(v4437)
  t459 = extract<31:24>(v4437)
  t460 = extract<23:16>(v4437)
  t461 = extract<15:8>(v4437)
  t462 = extract<63:56>(v4865)
  t463 = extract<55:48>(v4865)
  t464 = extract<47:40>(v4865)
  t465 = extract<39:32>(v4865)
  t466 = extract<31:24>(v4865)
  t467 = extract<23:16>(v4865)
  t468 = extract<15:8>(v4865)
  t469 = extract<63:56>(v4889)
  t470 = extract<55:48>(v4889)
  t471 = extract<47:40>(v4889)
  t472 = extract<39:32>(v4889)
  t473 = extract<31:24>(v4889)
  t474 = extract<23:16>(v4889)
  t475 = extract<15:8>(v4889)
  t476 = extract<63:56>(v4944)
  t477 = extract<55:48>(v4944)
  t478 = extract<47:40>(v4944)
  t479 = extract<39:32>(v4944)
  t480 = extract<31:24>(v4944)
  t481 = extract<23:16>(v4944)
  t482 = extract<15:8>(v4944)
  t483 = extract<63:56>(v5126)
  t484 = extract<55:48>(v5126)
  t485 = extract<47:40>(v5126)
  t486 = extract<39:32>(v5126)
  t487 = extract<31:24>(v5126)
  t488 = extract<23:16>(v5126)
  t489 = extract<15:8>(v5126)
  t490 = extract<63:56>(v5327)
  t491 = extract<55:48>(v5327)
  t492 = extract<47:40>(v5327)
  t493 = extract<39:32>(v5327)
  t494 = extract<31:24>(v5327)
  t495 = extract<23:16>(v5327)
  t496 = extract<15:8>(v5327)
  t497 = extract<63:56>(v5354)
  t498 = extract<55:48>(v5354)
  t499 = extract<47:40>(v5354)
  t500 = extract<39:32>(v5354)
  t501 = extract<31:24>(v5354)
  t502 = extract<23:16>(v5354)
  t503 = extract<15:8>(v5354)
  t504 = extract<63:56>(v5369)
  t505 = extract<55:48>(v5369)
  t506 = extract<47:40>(v5369)
  t507 = extract<39:32>(v5369)
  t508 = extract<31:24>(v5369)
  t509 = extract<23:16>(v5369)
  t510 = extract<15:8>(v5369)
  t511 = extract<63:56>(v5477)
  t512 = extract<55:48>(v5477)
  t513 = extract<47:40>(v5477)
  t514 = extract<39:32>(v5477)
  t515 = extract<31:24>(v5477)
  t516 = extract<23:16>(v5477)
  t517 = extract<15:8>(v5477)
  t518 = extract<63:56>(v5510)
  t519 = extract<55:48>(v5510)
  t520 = extract<47:40>(v5510)
  t521 = extract<39:32>(v5510)
  t522 = extract<31:24>(v5510)
  t523 = extract<23:16>(v5510)
  t524 = extract<15:8>(v5510)
  t525 = extract<63:56>(v6703)
  t526 = extract<55:48>(v6703)
  t527 = extract<47:40>(v6703)
  t528 = extract<39:32>(v6703)
  t529 = extract<31:24>(v6703)
  t530 = extract<23:16>(v6703)
  t531 = extract<15:8>(v6703)
  t532 = extract<63:56>(v6722)
  t533 = extract<55:48>(v6722)
  t534 = extract<47:40>(v6722)
  t535 = extract<39:32>(v6722)
  t536 = extract<31:24>(v6722)
  t537 = extract<23:16>(v6722)
  t538 = extract<15:8>(v6722)
  t539 = extract<63:56>(v6764)
  t540 = extract<55:48>(v6764)
  t541 = extract<47:40>(v6764)
  t542 = extract<39:32>(v6764)
  t543 = extract<31:24>(v6764)
  t544 = extract<23:16>(v6764)
  t545 = extract<15:8>(v6764)
  t546 = extract<63:56>(v6802)
  t547 = extract<55:48>(v6802)
  t548 = extract<47:40>(v6802)
  t549 = extract<39:32>(v6802)
  t550 = extract<31:24>(v6802)
  t551 = extract<23:16>(v6802)
  t552 = extract<15:8>(v6802)
  t553 = extract<63:56>(v6889)
  t554 = extract<55:48>(v6889)
  t555 = extract<47:40>(v6889)
  t556 = extract<39:32>(v6889)
  t557 = extract<31:24>(v6889)
  t558 = extract<23:16>(v6889)
  t559 = extract<15:8>(v6889)
  t560 = (((v6807 == 1) ? 0x1 : 0x0) & 0x1)
  t561 = zext<?>(v6911)
  t562 = (extract<31:0>(v6909) & v6912)
  t563 = extract<63:56>(v6916)
  t564 = extract<55:48>(v6916)
  t565 = extract<47:40>(v6916)
  t566 = extract<39:32>(v6916)
  t567 = extract<31:24>(v6915)
  t568 = extract<23:16>(v6915)
  t569 = extract<15:8>(v6915)
  t570 = extract<63:56>(v6987)
  t571 = extract<55:48>(v6987)
  t572 = extract<47:40>(v6987)
  t573 = extract<39:32>(v6987)
  t574 = extract<31:24>(v6987)
  t575 = extract<23:16>(v6987)
  t576 = extract<15:8>(v6987)
  t577 = (v7355 - v7362)
  t578 = extract<63:56>(v7053)
  t579 = extract<55:48>(v7053)
  t580 = extract<47:40>(v7053)
  t581 = extract<39:32>(v7053)
  t582 = extract<31:24>(v7053)
  t583 = extract<23:16>(v7053)
  t584 = extract<15:8>(v7053)
  t585 = (extract<31:0>(v8112) & 0x19b94457)
  t586 = (v8147 - v8140)
  t587 = ((0xcdca22b + extract<31:0>(v8156)) + zext<?>(v8172))
  t588 = (v8147 - v8187)
  t589 = (v8178 - (v8128 + zext<?>(v8196)))
  t590 = extract<63:56>(v8244)
  t591 = extract<55:48>(v8244)
  t592 = extract<47:40>(v8244)
  t593 = extract<39:32>(v8244)
  t594 = extract<31:24>(v8244)
  t595 = extract<23:16>(v8244)
  t596 = extract<15:8>(v8244)
  t597 = extract<63:56>(v8458)
  t598 = extract<55:48>(v8458)
  t599 = extract<47:40>(v8458)
  t600 = extract<39:32>(v8458)
  t601 = extract<31:24>(v8458)
  t602 = extract<23:16>(v8458)
  t603 = extract<15:8>(v8458)
  t604 = extract<63:56>(v7985)
  t605 = extract<55:48>(v7985)
  t606 = extract<47:40>(v7985)
  t607 = extract<39:32>(v7985)
  t608 = extract<31:24>(v7985)
  t609 = extract<23:16>(v7985)
  t610 = extract<15:8>(v7985)
  t611 = extract<63:56>(v8385)
  t612 = extract<55:48>(v8385)
  t613 = extract<47:40>(v8385)
  t614 = extract<39:32>(v8385)
  t615 = extract<31:24>(v8385)
  t616 = extract<23:16>(v8385)
  t617 = extract<15:8>(v8385)
  t618 = extract<63:56>(v8373)
  t619 = extract<55:48>(v8373)
  t620 = extract<47:40>(v8373)
  t621 = extract<39:32>(v8373)
  t622 = extract<31:24>(v8373)
  t623 = extract<23:16>(v8373)
  t624 = extract<15:8>(v8373)
  t625 = extract<63:56>(v8813)
  t626 = extract<55:48>(v8813)
  t627 = extract<47:40>(v8813)
  t628 = extract<39:32>(v8813)
  t629 = extract<31:24>(v8813)
  t630 = extract<23:16>(v8813)
  t631 = extract<15:8>(v8813)
  t632 = (((v8776 == 0) ? 0x1 : 0x0) & 0xdc)
  t633 = zext<?>(v8853)
  t634 = extract<63:56>(v9113)
  t635 = extract<55:48>(v9113)
  t636 = extract<47:40>(v9113)
  t637 = extract<39:32>(v9113)
  t638 = extract<31:24>(v9113)
  t639 = extract<23:16>(v9113)
  t640 = extract<15:8>(v9113)
  t641 = extract<63:56>(v9270)
  t642 = extract<55:48>(v9270)
  t643 = extract<47:40>(v9270)
  t644 = extract<39:32>(v9270)
  t645 = extract<31:24>(v9270)
  t646 = extract<23:16>(v9270)
  t647 = extract<15:8>(v9270)
  t648 = concat(v9122, v9123, v9124, v9125, v9126, v9127, v9128, v9129, v2663, v2664, v2665, v2666, v2667, v2668, v2669, v2670)
  t649 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v9000, v9001, v9002, v9003, v9004, v9005, v9006, v9007)
  t650 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t651 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v8816, v8817, v8818, v8819, v8820, v8821, v8822, v8823)
  t652 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t653 = concat(v2415, v2416, v2417, v2418, v2419, v2420, v2421, v2422, v8803, v8804, v8805, v8806, v8807, v8808, v8809, v8810)
  t654 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t655 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t656 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v4953, v4954, v4955, v4956, v4957, v4958, v4959, v4960)
  t657 = concat(v8792, v8793, v8794, v8795, v8796, v8797, v8798, v8799, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t658 = concat(v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t659 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v8781, v8782, v8783, v8784, v8785, v8786, v8787, v8788)
  t660 = extract<63:56>(v10271)
  t661 = extract<55:48>(v10271)
  t662 = extract<47:40>(v10271)
  t663 = extract<39:32>(v10271)
  t664 = extract<31:24>(v10271)
  t665 = extract<23:16>(v10271)
  t666 = extract<15:8>(v10271)
  t667 = extract<63:56>(v10292)
  t668 = extract<55:48>(v10292)
  t669 = extract<47:40>(v10292)
  t670 = extract<39:32>(v10292)
  t671 = extract<31:24>(v10292)
  t672 = extract<23:16>(v10292)
  t673 = extract<15:8>(v10292)
  t674 = extract<63:56>(v9425)
  t675 = extract<55:48>(v9425)
  t676 = extract<47:40>(v9425)
  t677 = extract<39:32>(v9425)
  t678 = extract<31:24>(v9425)
  t679 = extract<23:16>(v9425)
  t680 = extract<15:8>(v9425)
  t681 = (v10368 - v10370)
  t682 = extract<63:56>(v10426)
  t683 = extract<55:48>(v10426)
  t684 = extract<47:40>(v10426)
  t685 = extract<39:32>(v10426)
  t686 = extract<31:24>(v10426)
  t687 = extract<23:16>(v10426)
  t688 = extract<15:8>(v10426)
  t689 = extract<63:56>(v10368)
  t690 = extract<55:48>(v10368)
  t691 = extract<47:40>(v10368)
  t692 = extract<39:32>(v10368)
  t693 = extract<31:24>(v10368)
  t694 = extract<23:16>(v10368)
  t695 = extract<15:8>(v10368)
  t696 = (v10368 - v10441)
  t697 = (v10368 - v10482)
  t698 = (((~(v10493) & ~(v10497)) == 1) ? 0x1 : 0x0)
  t699 = extract<31:0>(v10499)
  t700 = (extract<7:0>(v11334) & (((~(v10381) & ~(v10385)) == 1) ? 0x1 : 0x0))
  t701 = zext<?>(v11470)
  t702 = extract<63:56>(v11472)
  t703 = extract<55:48>(v11472)
  t704 = extract<47:40>(v11472)
  t705 = extract<39:32>(v11472)
  t706 = extract<31:24>(v11471)
  t707 = extract<23:16>(v11471)
  t708 = extract<15:8>(v11471)
  t709 = extract<63:56>(v11485)
  t710 = extract<55:48>(v11485)
  t711 = extract<47:40>(v11485)
  t712 = extract<39:32>(v11485)
  t713 = extract<63:56>(v11596)
  t714 = extract<55:48>(v11596)
  t715 = extract<47:40>(v11596)
  t716 = extract<39:32>(v11596)
  t717 = extract<31:24>(v11596)
  t718 = extract<23:16>(v11596)
  t719 = extract<15:8>(v11596)
  t720 = extract<63:56>(v11791)
  t721 = extract<55:48>(v11791)
  t722 = extract<47:40>(v11791)
  t723 = extract<39:32>(v11791)
  t724 = extract<31:24>(v11791)
  t725 = extract<23:16>(v11791)
  t726 = extract<15:8>(v11791)
  t727 = (v11889 - v11896)
  t728 = (extract<31:0>(v11913) & extract<31:0>(v11836))
  t729 = (extract<31:0>(v11927) & v11929)
  t730 = extract<63:56>(v11933)
  t731 = extract<55:48>(v11933)
  t732 = extract<47:40>(v11933)
  t733 = extract<39:32>(v11933)
  t734 = extract<31:24>(v11932)
  t735 = extract<23:16>(v11932)
  t736 = extract<15:8>(v11932)
  t737 = extract<63:56>(v11976)
  t738 = extract<55:48>(v11976)
  t739 = extract<47:40>(v11976)
  t740 = extract<39:32>(v11976)
  t741 = extract<31:24>(v11976)
  t742 = extract<23:16>(v11976)
  t743 = extract<15:8>(v11976)
  t744 = extract<63:56>(v11989)
  t745 = extract<55:48>(v11989)
  t746 = extract<47:40>(v11989)
  t747 = extract<39:32>(v11989)
  t748 = extract<31:24>(v11989)
  t749 = extract<23:16>(v11989)
  t750 = extract<15:8>(v11989)
  t751 = extract<63:56>(v12004)
  t752 = extract<55:48>(v12004)
  t753 = extract<47:40>(v12004)
  t754 = extract<39:32>(v12004)
  t755 = extract<31:24>(v12004)
  t756 = extract<23:16>(v12004)
  t757 = extract<15:8>(v12004)
  t758 = ((((~(v10493) & ~(v10497)) == 1) ? 0x1 : 0x0) & 0x1)
  t759 = zext<?>(v12034)
  t760 = (0x1 & v12035)
  t761 = extract<63:56>(v12041)
  t762 = extract<55:48>(v12041)
  t763 = extract<47:40>(v12041)
  t764 = extract<39:32>(v12041)
  t765 = extract<31:24>(v12040)
  t766 = extract<23:16>(v12040)
  t767 = extract<15:8>(v12040)
  t768 = extract<63:56>(v12420)
  t769 = extract<55:48>(v12420)
  t770 = extract<47:40>(v12420)
  t771 = extract<39:32>(v12420)
  t772 = extract<31:24>(v12420)
  t773 = extract<23:16>(v12420)
  t774 = extract<15:8>(v12420)
  t775 = extract<63:56>(v12444)
  t776 = extract<55:48>(v12444)
  t777 = extract<47:40>(v12444)
  t778 = extract<39:32>(v12444)
  t779 = extract<31:24>(v12444)
  t780 = extract<23:16>(v12444)
  t781 = extract<15:8>(v12444)
  t782 = extract<63:56>(v12499)
  t783 = extract<55:48>(v12499)
  t784 = extract<47:40>(v12499)
  t785 = extract<39:32>(v12499)
  t786 = extract<31:24>(v12499)
  t787 = extract<23:16>(v12499)
  t788 = extract<15:8>(v12499)
  t789 = extract<63:56>(v12518)
  t790 = extract<55:48>(v12518)
  t791 = extract<47:40>(v12518)
  t792 = extract<39:32>(v12518)
  t793 = extract<31:24>(v12518)
  t794 = extract<23:16>(v12518)
  t795 = extract<15:8>(v12518)
  t796 = extract<63:56>(v12681)
  t797 = extract<55:48>(v12681)
  t798 = extract<47:40>(v12681)
  t799 = extract<39:32>(v12681)
  t800 = extract<31:24>(v12681)
  t801 = extract<23:16>(v12681)
  t802 = extract<15:8>(v12681)
  t803 = extract<63:56>(v12268)
  t804 = extract<55:48>(v12268)
  t805 = extract<47:40>(v12268)
  t806 = extract<39:32>(v12268)
  t807 = extract<31:24>(v12268)
  t808 = extract<23:16>(v12268)
  t809 = extract<15:8>(v12268)
  t810 = extract<63:56>(v12751)
  t811 = extract<55:48>(v12751)
  t812 = extract<47:40>(v12751)
  t813 = extract<39:32>(v12751)
  t814 = extract<31:24>(v12751)
  t815 = extract<23:16>(v12751)
  t816 = extract<15:8>(v12751)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18014202e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181695809: mov rbp, rsp
    rbp = v2783;

    // 0x181695813: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18169581f: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x181695827: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x1816958ad: mov r8, r11
    r8 = v2960;

    // 0x1816958b0: xor r8, rsi
    r8 = v2962;

    // 0x1816958b7: mov rcx, r8
    rcx = v2973;

    // 0x1816958be: mov rdi, r8
    rdi = v2973;

    // 0x1816958d5: mov r9, r11
    r9 = v2960;

    // 0x1816958d8: xor r9, r8
    r9 = v3009;

    // 0x1816958df: mov rcx, r9
    rcx = v3020;

    // 0x1816958e6: mov r14, r9
    r14 = v3020;

    // 0x18169591f: mov r8, r11
    r8 = v2960;

    // 0x181695922: xor r8, rdi
    r8 = v3100;

    // 0x181695929: mov rcx, r8
    rcx = v3111;

    // 0x181695930: mov r9, r8
    r9 = v3111;

    // 0x181695966: mov r8, r11
    r8 = v2960;

    // 0x181695969: xor r8, rdi
    r8 = v3187;

    // 0x181695970: mov rcx, r8
    rcx = v3198;

    // 0x181695977: mov rbx, r8
    rbx = v3198;

    // 0x1816959b2: mov rax, r13
    rax = v2818;

    // 0x1816959b5: mov rbx, r13
    rbx = v2818;

    // 0x1816959b8: xor rbx, r8
    rbx = v3284;

    // 0x1816959bf: mov rcx, rbx
    rcx = v3297;

    // 0x1816959c6: mov rdi, rbx
    rdi = v3297;

    // 0x1816959e1: mov r15, r13
    r15 = v2818;

    // 0x1816959e4: xor r15, rbx
    r15 = v3337;

    // 0x1816959eb: mov rcx, r15
    rcx = v3348;

    // 0x1816959f2: mov r8, r15
    r8 = v3348;

    // 0x181695a10: mov r15, r13
    r15 = v2818;

    // 0x181695a13: xor r15, rbx
    r15 = v3395;

    // 0x181695a1a: mov rcx, r15
    rcx = v3406;

    // 0x181695a21: mov r13, r15
    r13 = v3406;

    // 0x181695a5f: mov r15, rax
    r15 = v3286;

    // 0x181695a62: xor r15, r8
    r15 = v3480;

    // 0x181695a69: mov rcx, r15
    rcx = v3491;

    // 0x181695a70: mov r13, r15
    r13 = v3491;

    // 0x181695ab2: mov r15, rax
    r15 = v3286;

    // 0x181695ab5: xor r15, rbx
    r15 = v3579;

    // 0x181695abc: mov rcx, r15
    rcx = v3590;

    // 0x181695ac3: mov r8, r15
    r8 = v3590;

    // 0x181695ada: mov r13, rax
    r13 = v3286;

    // 0x181695add: xor r13, r15
    r13 = v3626;

    // 0x181695ae4: mov rcx, r13
    rcx = v3637;

    // 0x181695aef: mov r12, r13
    r12 = v3637;

    // 0x181695b11: mov r15, rax
    r15 = v3286;

    // 0x181695b18: xor r15, rbx
    r15 = v3699;

    // 0x181695b1f: mov rcx, r15
    rcx = v3721;

    // 0x181695b26: mov r13, r15
    r13 = v3721;

    // 0x181695b54: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2820;

    // 0x181695b6e: xor rax, rdx
    rax = v3811;

    // 0x181695b75: mov rcx, rax
    rcx = v3820;

    // 0x181695b7c: mov r13, rax
    r13 = v3820;

    // 0x181695baf: or r9, qword ptr [rbp - 0x18]
    r9 = v2921;

    // 0x181695bb3: or rsi, r9
    rsi = v3901;

    // 0x181695bb6: or r10, rsi
    r10 = v3908;

    // 0x181695bc0: or rax, rcx
    rax = v3922;

    // 0x181695bc7: or r10, rax
    r10 = v3935;

    // 0x181695bca: or r10, qword ptr [rbp - 0x50]
    r10 = v3561;

    // 0x181695bdc: mov r13, qword ptr [rbp - 0x38]
    r13 = v2673;

    // 0x181695be0: mov rcx, qword ptr [r13 + 0x80]
    rcx = v2049;

    // 0x181695bf1: mov r8, rcx
    r8 = v3975;

    // 0x181695bf4: mov r9, rcx
    r9 = v3975;

    // 0x181695bf7: xor r8, rdx
    r8 = t1;

    // 0x181695bfa: imul r8, rdx
    r8 = t2;

    // 0x181695bfe: mov rcx, r8
    rcx = v3990;

    // 0x181695c01: shr rcx, 0x3c
    rcx = t3;

    // 0x181695c05: mov rsi, r8
    rsi = v3990;

    // 0x181695c08: shr rsi, 0x20
    rsi = t4;

    // 0x181695c0c: shr rsi, cl
    rsi = t5;

    // 0x181695c19: add rcx, rax
    rcx = v4019;

    // 0x181695c1c: mov rbx, rcx
    rbx = v4021;

    // 0x181695c1f: xor rsi, r8
    rsi = t6;

    // 0x181695c22: imul rsi, rdx
    rsi = t7;

    // 0x181695c30: mov r8, r9
    r8 = v3981;

    // 0x181695c33: mov r15, r9
    r15 = v3981;

    // 0x181695c36: xor r8, rdx
    r8 = t8;

    // 0x181695c39: imul r8, rdx
    r8 = t9;

    // 0x181695c3d: mov rcx, r8
    rcx = v4055;

    // 0x181695c40: shr rcx, 0x3c
    rcx = t10;

    // 0x181695c44: mov rax, r8
    rax = v4055;

    // 0x181695c47: shr rax, 0x20
    rax = t11;

    // 0x181695c4b: shr rax, cl
    rax = t12;

    // 0x181695c4e: xor rax, r8
    rax = t13;

    // 0x181695c51: imul rax, rdx
    rax = t14;

    // 0x181695c55: xor rsi, rax
    rsi = t15;

    // 0x181695c62: mov r10, r15
    r10 = v4046;

    // 0x181695c65: xor r10, r9
    r10 = t16;

    // 0x181695c68: imul r10, r9
    r10 = t17;

    // 0x181695c6c: mov rcx, r10
    rcx = v4113;

    // 0x181695c6f: shr rcx, 0x3c
    rcx = t18;

    // 0x181695c73: mov r8, r10
    r8 = v4113;

    // 0x181695c76: shr r8, 0x20
    r8 = t19;

    // 0x181695c7a: shr r8, cl
    r8 = t20;

    // 0x181695c87: add rdx, rsi
    rdx = t21;

    // 0x181695c8a: xor r8, r10
    r8 = t22;

    // 0x181695c8d: imul r8, r9
    r8 = t23;

    // 0x181695c91: xor r8, rax
    r8 = t24;

    // 0x181695c9e: mov r9, r15
    r9 = v4046;

    // 0x181695ca5: xor r9, rsi
    r9 = t25;

    // 0x181695ca8: imul r9, rsi
    r9 = t26;

    // 0x181695cac: mov rcx, r9
    rcx = v4192;

    // 0x181695caf: shr rcx, 0x3c
    rcx = t27;

    // 0x181695cb3: mov r10, r9
    r10 = v4192;

    // 0x181695cb6: shr r10, 0x20
    r10 = t28;

    // 0x181695cba: shr r10, cl
    r10 = t29;

    // 0x181695cc7: xor rcx, r8
    rcx = t30;

    // 0x181695cca: xor r10, r9
    r10 = t31;

    // 0x181695ccd: imul r10, rsi
    r10 = t32;

    // 0x181695cdd: xor r10, rax
    r10 = t33;

    // 0x181695cea: xor r8, r10
    r8 = t34;

    // 0x181695cef: or r8, rcx
    r8 = t35;

    // 0x181695cf2: sete sil
    rsi = t36;

    // 0x181695d00: mov r9, r15
    r9 = v4046;

    // 0x181695d03: xor r9, r8
    r9 = t37;

    // 0x181695d06: imul r9, r8
    r9 = t38;

    // 0x181695d0a: mov rcx, r9
    rcx = v4299;

    // 0x181695d0d: shr rcx, 0x3c
    rcx = t39;

    // 0x181695d11: mov r10, r9
    r10 = v4299;

    // 0x181695d14: shr r10, 0x20
    r10 = t40;

    // 0x181695d18: shr r10, cl
    r10 = t41;

    // 0x181695d1b: xor r10, r9
    r10 = t42;

    // 0x181695d1e: imul r10, r8
    r10 = t43;

    // 0x181695d22: xor r10, rax
    r10 = t44;

    // 0x181695d35: sete r8b
    r8 = t45;

    // 0x181695d39: and r8d, esi
    r8 = t46;

    // 0x181695d3c: imul r8, rdx
    r8 = t47;

    // 0x181695d40: mov r15, qword ptr [rbp - 0x30]
    r15 = v2820;

    // 0x181695d59: mov rax, rdx
    rax = v4399;

    // 0x181695d5c: sub rax, r8
    rax = t48;

    // 0x181695d5f: imul rax, r15
    rax = v4403;

    // 0x181695d63: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3167;

    // 0x181695d67: or rcx, qword ptr [rbp - 0x10]
    rcx = v3080;

    // 0x181695d6b: mov rsi, qword ptr [r13]
    rsi = v2710;

    // 0x181695d73: mov rsi, qword ptr [r13 + 0x78]
    rsi = v2048;

    // 0x181695d7b: mov rbx, qword ptr [r13 + 0x120]
    rbx = v2058;

    // 0x181695d82: mov rsi, qword ptr [r13 + 0x198]
    rsi = v2729;

    // 0x181695d94: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2878;

    // 0x181695da9: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3269;

    // 0x181695dbd: xor r11, r13
    r11 = v4504;

    // 0x181695dc4: mov rcx, r11
    rcx = v4513;

    // 0x181695dcb: mov r9, r11
    r9 = v4513;

    // 0x181695ddf: add rax, r8
    rax = t49;

    // 0x181695de2: mov rcx, r9
    rcx = v4553;

    // 0x181695de5: sub rcx, rax
    rcx = t50;

    // 0x181695df2: add r11, rcx
    r11 = t51;

    // 0x181695dff: mov r14, qword ptr [rbp - 0x40]
    r14 = v3286;

    // 0x181695e03: xor r14, r8
    r14 = v4588;

    // 0x181695e0a: mov rcx, r14
    rcx = v4599;

    // 0x181695e11: mov r13, r14
    r13 = v4599;

    // 0x181695e25: imul r11, rsi
    r11 = v4580;

    // 0x181695e29: add r11, rax
    r11 = t52;

    // 0x181695e2c: sub r13, r11
    r13 = t53;

    // 0x181695e39: add r8, r13
    r8 = t54;

    // 0x181695e57: mov r14, rdi
    r14 = v4687;

    // 0x181695e5a: mov r13, qword ptr [rbp - 0x40]
    r13 = v3286;

    // 0x181695e5e: sub rdi, r13
    rdi = v4687;

    // 0x181695e61: mov r10, qword ptr [rbp - 0x78]
    r10 = v3935;

    // 0x181695e69: add rdi, r13
    rdi = v4697;

    // 0x181695e76: xor r13, rsi
    r13 = v4721;

    // 0x181695e7d: mov rcx, r13
    rcx = v4730;

    // 0x181695e84: mov rax, r13
    rax = v4730;

    // 0x181695e98: mov r12, qword ptr [rbp - 0x50]
    r12 = v3561;

    // 0x181695ea0: mov rcx, rax
    rcx = v4770;

    // 0x181695ea3: sub rcx, r11
    rcx = t55;

    // 0x181695ea6: lea rsi, [r11 + r8]
    rsi = v4650;

    // 0x181695eaa: sub rcx, r8
    rcx = v4785;

    // 0x181695eb7: sub r8, rsi
    r8 = t56;

    // 0x181695ebf: sub rcx, r8
    rcx = v4795;

    // 0x181695ecc: add r11, rcx
    r11 = t57;

    // 0x181695ecf: add rsi, qword ptr [rbp - 0x10]
    rsi = t58;

    // 0x181695ed3: add rsi, r8
    rsi = v4835;

    // 0x181695ee0: add rcx, rsi
    rcx = t59;

    // 0x181695ee8: add rcx, r11
    rcx = v4853;

    // 0x181695eeb: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4437;

    // 0x181695eef: sub r15, rsi
    r15 = t60;

    // 0x181695ef2: mov r8, r10
    r8 = v4707;

    // 0x181695ef9: add r15, rsi
    r15 = v4873;

    // 0x181695efc: mov r11, qword ptr [rbp - 0x38]
    r11 = v2673;

    // 0x181695f07: xor r14, rbx
    r14 = t61;

    // 0x181695f0a: mov rsi, r14
    rsi = v4921;

    // 0x181695f0d: mov r10, qword ptr [rbp - 0x68]
    r10 = v4046;

    // 0x181695f11: sub rsi, r10
    rsi = t62;

    // 0x181695f18: add rsi, r10
    rsi = v4930;

    // 0x181695f22: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4241;

    // 0x181695f2d: mov rsi, r11
    rsi = v4897;

    // 0x181695f3a: mov r11, qword ptr [rbp - 0x60]
    r11 = v4381;

    // 0x181695f3e: mov r8, r11
    r8 = v4980;

    // 0x181695f41: imul r8, r10
    r8 = v4978;

    // 0x181695f4c: imul rdx, r11
    rdx = v4988;

    // 0x181695f50: mov r15, r11
    r15 = v4980;

    // 0x181695f60: mov r13, qword ptr [rbp - 0x28]
    r13 = v4486;

    // 0x181695f64: imul r11, r13
    r11 = v5004;

    // 0x181695f72: or r12, r15
    r12 = v5000;

    // 0x181695f78: mov r15, qword ptr [rbp - 0x20]
    r15 = v4452;

    // 0x181695f7c: sub rbx, r15
    rbx = t63;

    // 0x181695f7f: imul r12, rbx
    r12 = v5054;

    // 0x181695f83: sub r14, r15
    r14 = t64;

    // 0x181695f86: add r15, r12
    r15 = t65;

    // 0x181695f89: sub r14, r12
    r14 = t66;

    // 0x181695f8c: sub rbx, r12
    rbx = t67;

    // 0x181695f8f: mov r12, qword ptr [rbp - 0x18]
    r12 = v3922;

    // 0x181695f97: add r15, r14
    r15 = v5074;

    // 0x181695f9a: sub rbx, r14
    rbx = v5090;

    // 0x181695f9d: mov r14, qword ptr [rbp - 0x48]
    r14 = v3883;

    // 0x181695fa5: add rbx, r15
    rbx = v5104;

    // 0x181695fdb: add rax, rdi
    rax = v5184;

    // 0x181695fe5: sub rdx, r10
    rdx = v5018;

    // 0x181695ff9: sub rdx, rax
    rdx = v5215;

    // 0x181696017: add r8, r10
    r8 = v5267;

    // 0x18169601a: add r8, rax
    r8 = v5275;

    // 0x18169601d: add r8, rdx
    r8 = v5283;

    // 0x18169602d: add rax, rcx
    rax = t68;

    // 0x181696030: mov r12, rsi
    r12 = v4976;

    // 0x18169603a: pop rbp
    rbp = v2057;

    // 0x18168a82e: mov rbp, rsp
    rbp = v5332;

    // 0x18168a838: mov rax, qword ptr [r12]
    rax = v4865;

    // 0x18168a840: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x18168a845: mov rax, qword ptr [r12 + 0x78]
    rax = v4889;

    // 0x18168a84e: mov r8, qword ptr [r12 + 0x198]
    r8 = v5196;

    // 0x18168a88a: mov r10, rax
    r10 = v5426;

    // 0x18168a891: mov r14, qword ptr [r12 + 0xc0]
    r14 = v4963;

    // 0x18168a8a0: mov rdx, rbx
    rdx = v5443;

    // 0x18168a8a3: mov rax, rsi
    rax = v5367;

    // 0x18168a8a9: mov rsi, rdx
    rsi = v5449;

    // 0x18168a8bc: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x18168a8c8: imul rdi, r10
    rdi = v5469;

    // 0x18168a8d2: mov r11, qword ptr [r12 + 0x120]
    r11 = v5126;

    // 0x18168a8ec: mov rdi, qword ptr [r12 + 0x170]
    rdi = v4713;

    // 0x18168a946: add rsi, rdi
    rsi = v5617;

    // 0x18168a97f: mov r15, r8
    r15 = v5382;

    // 0x18168a982: mov rsi, r14
    rsi = v5441;

    // 0x18168a9b0: mov rsi, rdx
    rsi = v5730;

    // 0x18168aa00: mov r11, r14
    r11 = v5441;

    // 0x18168aa0b: mov r8, r14
    r8 = v5820;

    // 0x18168aa3f: sub r8, r9
    r8 = v5882;

    // 0x18168aa60: add rdi, r9
    rdi = v5914;

    // 0x18168aa67: add rdi, rsi
    rdi = v5922;

    // 0x18168aa9c: add rsi, r11
    rsi = v5979;

    // 0x18168aac7: add r11, rdx
    r11 = v6044;

    // 0x18168aad7: mov rdx, rax
    rdx = v5447;

    // 0x18168aaf7: mov rax, qword ptr [rbp - 0x58]
    rax = v5540;

    // 0x18168aafb: mov rdx, rax
    rdx = v6099;

    // 0x18168aafe: xor rdx, r8
    rdx = v6097;

    // 0x18168ab05: mov rcx, rdx
    rcx = v6110;

    // 0x18168ab13: mov r12, rdx
    r12 = v6110;

    // 0x18168ab2a: mov r15, rax
    r15 = v6099;

    // 0x18168ab2d: mov rbx, rax
    rbx = v6099;

    // 0x18168ab30: xor r15, r9
    r15 = v6157;

    // 0x18168ab37: mov rcx, r15
    rcx = v6170;

    // 0x18168ab3e: mov rdx, r15
    rdx = v6170;

    // 0x18168ab60: xor rax, r8
    rax = v6221;

    // 0x18168ab67: mov rcx, rax
    rcx = v6230;

    // 0x18168ab6e: mov r9, rax
    r9 = v6230;

    // 0x18168aba6: mov r9, rbx
    r9 = v6161;

    // 0x18168aba9: xor r9, r8
    r9 = v6296;

    // 0x18168abb0: mov rcx, r9
    rcx = v6307;

    // 0x18168abb7: mov r12, r9
    r12 = v6307;

    // 0x18168abf0: mov r9, rbx
    r9 = v6161;

    // 0x18168abf3: xor r9, rax
    r9 = v6383;

    // 0x18168abfa: mov rcx, r9
    rcx = v6394;

    // 0x18168ac01: mov r12, r9
    r12 = v6394;

    // 0x18168ac3f: mov r9, rax
    r9 = v6475;

    // 0x18168ac4c: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5369;

    // 0x18168ac50: mov rdx, rdi
    rdx = v6483;

    // 0x18168ac53: xor rdx, rax
    rdx = t69;

    // 0x18168ac56: imul rdx, rax
    rdx = t70;

    // 0x18168ac5a: mov rcx, rdx
    rcx = v6494;

    // 0x18168ac5d: shr rcx, 0x3c
    rcx = t71;

    // 0x18168ac61: mov rsi, rdx
    rsi = v6494;

    // 0x18168ac64: shr rsi, 0x20
    rsi = t72;

    // 0x18168ac68: shr rsi, cl
    rsi = t73;

    // 0x18168ac79: xor rsi, rdx
    rsi = t74;

    // 0x18168ac7c: imul rsi, rax
    rsi = t75;

    // 0x18168ac8a: mov rdx, rdi
    rdx = v6483;

    // 0x18168ac8d: mov r10, rdi
    r10 = v6483;

    // 0x18168ac90: xor rdx, rax
    rdx = t76;

    // 0x18168ac93: imul rdx, rax
    rdx = t77;

    // 0x18168ac97: mov rcx, rdx
    rcx = v6551;

    // 0x18168ac9a: shr rcx, 0x3c
    rcx = t78;

    // 0x18168ac9e: mov r8, rdx
    r8 = v6551;

    // 0x18168aca1: shr r8, 0x20
    r8 = t79;

    // 0x18168aca5: shr r8, cl
    r8 = t80;

    // 0x18168aca8: xor r8, rdx
    r8 = t81;

    // 0x18168acab: imul r8, rax
    r8 = t82;

    // 0x18168acaf: xor r8, rsi
    r8 = t83;

    // 0x18168acbc: xor rdi, r8
    rdi = t84;

    // 0x18168acc9: mov rdx, r10
    rdx = v6542;

    // 0x18168accc: xor rdx, rax
    rdx = t85;

    // 0x18168accf: imul rdx, rax
    rdx = t86;

    // 0x18168acd3: mov rcx, rdx
    rcx = v6618;

    // 0x18168acd6: shr rcx, 0x3c
    rcx = t87;

    // 0x18168acda: mov r8, rdx
    r8 = v6618;

    // 0x18168acdd: shr r8, 0x20
    r8 = t88;

    // 0x18168ace1: shr r8, cl
    r8 = t89;

    // 0x18168ace4: xor r8, rdx
    r8 = t90;

    // 0x18168ace7: imul r8, rax
    r8 = t91;

    // 0x18168aceb: xor r8, rsi
    r8 = t92;

    // 0x18168acf8: xor rax, r8
    rax = t93;

    // 0x18168acfb: mov r8, rax
    r8 = v6667;

    // 0x18168acfe: mov rax, r9
    rax = v6479;

    // 0x18168ad04: mov rdx, rax
    rdx = v6678;

    // 0x18168ad07: mov rbx, rax
    rbx = v6678;

    // 0x18168ad0e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5354;

    // 0x18168ad12: sub rdx, rcx
    rdx = t94;

    // 0x18168ad1c: add r11, rdx
    r11 = v6703;

    // 0x18168ad26: mov r11, qword ptr [rbp - 0x20]
    r11 = v5426;

    // 0x18168ad2d: mov r15, qword ptr [rbp - 0x38]
    r15 = v5676;

    // 0x18168ad3e: sub rdx, r9
    rdx = v6754;

    // 0x18168ad41: add r9, rcx
    r9 = v6701;

    // 0x18168ad44: mov r12, r9
    r12 = v6764;

    // 0x18168ad55: imul rdx, rax
    rdx = v6756;

    // 0x18168ad59: or r8, rdi
    r8 = t95;

    // 0x18168ad60: sete al
    rax = t96;

    // 0x18168ad6d: mov r8, r10
    r8 = v6542;

    // 0x18168ad70: xor r8, rdi
    r8 = t97;

    // 0x18168ad73: imul r8, rdi
    r8 = t98;

    // 0x18168ad77: mov rcx, r8
    rcx = v6833;

    // 0x18168ad7a: shr rcx, 0x3c
    rcx = t99;

    // 0x18168ad7e: mov r9, r8
    r9 = v6833;

    // 0x18168ad81: shr r9, 0x20
    r9 = t100;

    // 0x18168ad85: shr r9, cl
    r9 = t101;

    // 0x18168ad88: and al, r11b
    rax = t102;

    // 0x18168ad8b: xor r9, r8
    r9 = t103;

    // 0x18168ad8e: imul r9, rdi
    r9 = t104;

    // 0x18168ad92: xor r9, rsi
    r9 = t105;

    // 0x18168ad9f: xor rcx, r9
    rcx = t106;

    // 0x18168adab: sete cl
    rcx = t107;

    // 0x18168adae: movzx eax, al
    rax = t108;

    // 0x18168adb1: and ecx, eax
    rcx = t109;

    // 0x18168adb3: mov r8, rcx
    r8 = v6916;

    // 0x18168adc4: mov rdi, r10
    rdi = v6542;

    // 0x18168adc7: xor rdi, rax
    rdi = t110;

    // 0x18168adca: imul rdi, rax
    rdi = t111;

    // 0x18168adce: mov rcx, rdi
    rcx = v6947;

    // 0x18168add1: shr rcx, 0x3c
    rcx = t112;

    // 0x18168add5: mov r9, rdi
    r9 = v6947;

    // 0x18168add8: shr r9, 0x20
    r9 = t113;

    // 0x18168addc: shr r9, cl
    r9 = t114;

    // 0x18168addf: xor r9, rdi
    r9 = t115;

    // 0x18168ade2: imul r9, rax
    r9 = t116;

    // 0x18168ade6: xor r9, rsi
    r9 = t117;

    // 0x18168adf0: mov r11, rbx
    r11 = v6688;

    // 0x18168adf6: add r12, rdx
    r12 = t118;

    // 0x18168ae03: add rax, r9
    rax = t119;

    // 0x18168ae06: add rax, r11
    rax = t120;

    // 0x18168ae09: imul rax, r8
    rax = t121;

    // 0x18168ae0d: add r12, rax
    r12 = t122;

    // 0x18168ae10: sub r11, rax
    r11 = t123;

    // 0x18168ae1d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5477;

    // 0x18168ae21: mov rdx, rbx
    rdx = v7063;

    // 0x18168ae24: xor rdx, rax
    rdx = t124;

    // 0x18168ae27: imul rdx, rax
    rdx = t125;

    // 0x18168ae2b: mov rcx, rdx
    rcx = v7074;

    // 0x18168ae2e: shr rcx, 0x3c
    rcx = t126;

    // 0x18168ae32: mov rsi, rdx
    rsi = v7074;

    // 0x18168ae35: shr rsi, 0x20
    rsi = t127;

    // 0x18168ae39: shr rsi, cl
    rsi = t128;

    // 0x18168ae3c: xor rsi, rdx
    rsi = t129;

    // 0x18168ae49: mov r8, rbx
    r8 = v7063;

    // 0x18168ae4c: xor r8, rdi
    r8 = t130;

    // 0x18168ae4f: imul r8, rdi
    r8 = t131;

    // 0x18168ae53: mov rcx, r8
    rcx = v7121;

    // 0x18168ae56: shr rcx, 0x3c
    rcx = t132;

    // 0x18168ae5a: mov rdx, r8
    rdx = v7121;

    // 0x18168ae5d: shr rdx, 0x20
    rdx = t133;

    // 0x18168ae61: shr rdx, cl
    rdx = t134;

    // 0x18168ae64: imul rsi, rax
    rsi = t135;

    // 0x18168ae68: xor rdx, r8
    rdx = t136;

    // 0x18168ae6b: imul rdx, rdi
    rdx = t137;

    // 0x18168ae6f: xor rdx, rsi
    rdx = t138;

    // 0x18168ae7c: mov rdi, rbx
    rdi = v7063;

    // 0x18168ae7f: xor rdi, rax
    rdi = t139;

    // 0x18168ae82: imul rdi, rax
    rdi = t140;

    // 0x18168ae86: mov rcx, rdi
    rcx = v7183;

    // 0x18168ae89: shr rcx, 0x3c
    rcx = t141;

    // 0x18168ae8d: mov r8, rdi
    r8 = v7183;

    // 0x18168ae90: shr r8, 0x20
    r8 = t142;

    // 0x18168ae94: shr r8, cl
    r8 = t143;

    // 0x18168aea1: xor rcx, rdx
    rcx = t144;

    // 0x18168aea4: xor r8, rdi
    r8 = t145;

    // 0x18168aea7: imul r8, rax
    r8 = t146;

    // 0x18168aeab: xor r8, rsi
    r8 = t147;

    // 0x18168aeb8: xor rax, r8
    rax = t148;

    // 0x18168aebe: mov r13, r15
    r13 = v6745;

    // 0x18168aec1: mov r8b, byte ptr [rbp - 0x18]
    r8 = t149;

    // 0x18168aed2: add r9, r11
    r9 = t150;

    // 0x18168aee0: or rax, rcx
    rax = t151;

    // 0x18168aee3: sete al
    rax = t152;

    // 0x18168aef0: mov rdi, rbx
    rdi = v7063;

    // 0x18168aef3: xor rdi, rdx
    rdi = t153;

    // 0x18168aef6: imul rdi, rdx
    rdi = t154;

    // 0x18168aefa: mov rcx, rdi
    rcx = v7308;

    // 0x18168aefd: shr rcx, 0x3c
    rcx = t155;

    // 0x18168af01: mov r10, rdi
    r10 = v7308;

    // 0x18168af04: shr r10, 0x20
    r10 = t156;

    // 0x18168af08: shr r10, cl
    r10 = t157;

    // 0x18168af0b: xor r10, rdi
    r10 = t158;

    // 0x18168af0e: imul r10, rdx
    r10 = t159;

    // 0x18168af12: and al, r8b
    rax = t160;

    // 0x18168af15: xor r10, rsi
    r10 = t161;

    // 0x18168af33: sete dl
    rdx = t162;

    // 0x18168af36: mov r8, rdx
    r8 = v7383;

    // 0x18168af43: xor rbx, rdx
    rbx = t163;

    // 0x18168af46: imul rbx, rdx
    rbx = t164;

    // 0x18168af4a: mov rcx, rbx
    rcx = v7396;

    // 0x18168af4d: shr rcx, 0x3c
    rcx = t165;

    // 0x18168af51: mov r10, rbx
    r10 = v7396;

    // 0x18168af54: shr r10, 0x20
    r10 = t166;

    // 0x18168af58: shr r10, cl
    r10 = t167;

    // 0x18168af5e: mov rcx, r8
    rcx = v7385;

    // 0x18168af67: xor r10, rbx
    r10 = t168;

    // 0x18168af6a: imul r10, rdx
    r10 = t169;

    // 0x18168af6e: xor r10, rsi
    r10 = t170;

    // 0x18168af75: lea rax, [r11 + r10]
    rax = t171;

    // 0x18168af79: sub rax, r9
    rax = v7476;

    // 0x18168af86: add r8, rax
    r8 = t172;

    // 0x18168af91: add r12, rax
    r12 = v7045;

    // 0x18168af9e: mov r15, rdi
    r15 = v7381;

    // 0x18168afa8: mov rcx, r15
    rcx = v7521;

    // 0x18168afaf: mov rdx, r15
    rdx = v7521;

    // 0x18168afb9: sub r11, rax
    r11 = v7053;

    // 0x18168afcd: mov r15, rdi
    r15 = v7381;

    // 0x18168afd7: mov rcx, r15
    rcx = v7580;

    // 0x18168afde: mov rax, r15
    rax = v7580;

    // 0x18168afe5: shr rax, cl
    rax = v7595;

    // 0x18168b009: mov r14, rdi
    r14 = v7381;

    // 0x18168b013: mov rcx, r14
    rcx = v7647;

    // 0x18168b01a: mov r15, r14
    r15 = v7647;

    // 0x18168b03b: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5650;

    // 0x18168b04f: add r12, r11
    r12 = v7502;

    // 0x18168b062: mov r13, rdi
    r13 = v7381;

    // 0x18168b06c: mov rcx, r13
    rcx = v7759;

    // 0x18168b073: mov r14, r13
    r14 = v7759;

    // 0x18168b0a7: mov rbx, rdi
    rbx = v7381;

    // 0x18168b0b1: mov rcx, rbx
    rcx = v7843;

    // 0x18168b0b8: mov r13, rbx
    r13 = v7843;

    // 0x18168b0d2: add r13, qword ptr [rbp - 0x60]
    r13 = t173;

    // 0x18168b0d6: sub r13, r9
    r13 = v7899;

    // 0x18168b0d9: sub r13, r8
    r13 = v7907;

    // 0x18168b0dc: sub r13, r11
    r13 = v7915;

    // 0x18168b0e9: add rbx, r13
    rbx = t174;

    // 0x18168b0fa: mov r8, rdi
    r8 = v7381;

    // 0x18168b104: mov rcx, r8
    rcx = v7956;

    // 0x18168b10b: mov rdx, r8
    rdx = v7956;

    // 0x18168b115: add rbx, r12
    rbx = v7731;

    // 0x18168b129: mov rcx, rdi
    rcx = v8002;

    // 0x18168b130: mov r13, rdi
    r13 = v8002;

    // 0x18168b165: mov rdx, rcx
    rdx = v8071;

    // 0x18168b168: mov r11, qword ptr [rbp - 0x28]
    r11 = v5369;

    // 0x18168b16c: and rdx, r11
    rdx = t175;

    // 0x18168b16f: add rdx, rdx
    rdx = t176;

    // 0x18168b172: lea r14, [rcx + r11]
    r14 = t177;

    // 0x18168b176: mov rax, r14
    rax = v8098;

    // 0x18168b179: sub r14, rdx
    r14 = t178;

    // 0x18168b17c: mov rdx, r11
    rdx = v8081;

    // 0x18168b17f: shr rdx, 0x23
    rdx = t179;

    // 0x18168b183: mov rdi, rcx
    rdi = v8071;

    // 0x18168b18a: and edx, ecx
    rdx = t180;

    // 0x18168b196: mov rcx, r11
    rcx = v8081;

    // 0x18168b199: and rcx, rsi
    rcx = t181;

    // 0x18168b19c: and rax, rsi
    rax = t182;

    // 0x18168b19f: mov r8, r11
    r8 = v8081;

    // 0x18168b1a2: shr r8, 0x24
    r8 = t183;

    // 0x18168b1ad: adc edi, r8d
    rdi = t184;

    // 0x18168b1b0: and r14, rsi
    r14 = t185;

    // 0x18168b1b6: sbb edi, edx
    rdi = t186;

    // 0x18168b1b8: shl rdi, 0x24
    rdi = t187;

    // 0x18168b1bc: sub r14, r11
    r14 = t188;

    // 0x18168b1bf: add r14, rdi
    r14 = t189;

    // 0x18168b1cc: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5441;

    // 0x18168b1d4: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6785;

    // 0x18168b1d8: or rdx, qword ptr [rbp - 0x20]
    rdx = t190;

    // 0x18168b1e0: imul rdx, rsi
    rdx = t191;

    // 0x18168b1ee: imul rcx, rdx
    rcx = t192;

    // 0x18168b1f2: add rcx, rax
    rcx = t193;

    // 0x18168b1ff: imul rdi, rdx
    rdi = t194;

    // 0x18168b203: mov r8, qword ptr [rbp - 0x18]
    r8 = v7429;

    // 0x18168b207: or r8, qword ptr [rbp - 0x40]
    r8 = v7271;

    // 0x18168b219: add rax, rdi
    rax = t195;

    // 0x18168b21c: mov rdx, rax
    rdx = v8301;

    // 0x18168b223: sub rdi, rdx
    rdi = v8282;

    // 0x18168b230: add r9, rdi
    r9 = t196;

    // 0x18168b233: add rcx, rdx
    rcx = v8272;

    // 0x18168b236: sub rax, rdx
    rax = v8301;

    // 0x18168b23e: add rcx, r9
    rcx = v8333;

    // 0x18168b241: sub rax, r9
    rax = v8341;

    // 0x18168b248: add rax, rcx
    rax = v8353;

    // 0x18168b24f: add r14, r11
    r14 = v8081;

    // 0x18168b252: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5510;

    // 0x18168b259: sub r11, r9
    r11 = t197;

    // 0x18168b25c: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5654;

    // 0x18168b270: mov rdi, rsi
    rdi = v8405;

    // 0x18168b273: xor rdi, rdx
    rdi = v8412;

    // 0x18168b27a: mov rcx, rdi
    rcx = v8423;

    // 0x18168b281: mov r12, rdi
    r12 = v8423;

    // 0x18168b28b: mov rcx, r11
    rcx = v8395;

    // 0x18168b292: add rcx, r9
    rcx = v8393;

    // 0x18168b2aa: mov r9, rsi
    r9 = v8405;

    // 0x18168b2ad: xor r9, rdi
    r9 = v8488;

    // 0x18168b2b4: mov rcx, r9
    rcx = v8499;

    // 0x18168b2bb: mov rdx, r9
    rdx = v8499;

    // 0x18168b2d9: mov r9, rsi
    r9 = v8405;

    // 0x18168b2dc: xor r9, rdi
    r9 = v8546;

    // 0x18168b2e3: mov rcx, r9
    rcx = v8557;

    // 0x18168b2ea: mov r11, r9
    r11 = v8557;

    // 0x18168b325: mov r11, rsi
    r11 = v8405;

    // 0x18168b328: xor r11, rdi
    r11 = v8629;

    // 0x18168b32f: mov rcx, r11
    rcx = v8640;

    // 0x18168b336: mov r12, r11
    r12 = v8640;

    // 0x18168b35f: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5676;

    // 0x18168b379: or rcx, rdx
    rcx = v8740;

    // 0x18168b37e: mov rsi, rdi
    rsi = v8712;

    // 0x18168b38a: mov r9, qword ptr [rbp - 0x70]
    r9 = v6889;

    // 0x18168b38e: or r9, qword ptr [rbp - 0x78]
    r9 = t198;

    // 0x18168b392: mov r12, qword ptr [rbp - 0xb0]
    r12 = v5317;

    // 0x18168b3aa: mov rax, qword ptr [rbp - 0x28]
    rax = v8458;

    // 0x18168b3b6: setne al
    rax = t199;

    // 0x18168b3b9: or al, dil
    rax = t199;

    // 0x18168b3bc: and al, dl
    rax = t200;

    // 0x18168b3be: mov rdx, r8
    rdx = v8288;

    // 0x18168b3c1: mov r14, qword ptr [rbp - 0x10]
    r14 = v7714;

    // 0x18168b3c5: or rdx, r14
    rdx = v8844;

    // 0x18168b3c8: movzx eax, al
    rax = t201;

    // 0x18168b3cb: or rdx, rax
    rdx = v8855;

    // 0x18168b3ce: mov r11, qword ptr [rbp - 0x58]
    r11 = v5540;

    // 0x18168b3d2: sub r11, rcx
    r11 = v8864;

    // 0x18168b3f3: mov r9, qword ptr [rbp - 0x48]
    r9 = v5441;

    // 0x18168b3f7: mov rdx, r9
    rdx = v8897;

    // 0x18168b423: sub rax, rcx
    rax = v8956;

    // 0x18168b426: add rcx, r11
    rcx = v8874;

    // 0x18168b429: sub rax, r11
    rax = v8963;

    // 0x18168b430: add rax, rcx
    rax = v8971;

    // 0x18168b445: add rax, qword ptr [rbp - 0x98]
    rax = t202;

    // 0x18168b459: add rcx, qword ptr [rbp - 0xa0]
    rcx = t203;

    // 0x18168b460: mov r13, qword ptr [rbp - 0x30]
    r13 = v8244;

    // 0x18168b464: imul rax, r13
    rax = t204;

    // 0x18168b468: sub rcx, rax
    rcx = t205;

    // 0x18168b475: add rdx, rcx
    rdx = t206;

    // 0x18168b478: mov rdi, qword ptr [rbp - 0x80]
    rdi = v6678;

    // 0x18168b47c: sub rdi, rax
    rdi = t207;

    // 0x18168b47f: add rax, qword ptr [rbp - 0x88]
    rax = t208;

    // 0x18168b48a: sub rdi, rdx
    rdi = v9063;

    // 0x18168b48d: add rax, rdx
    rax = v9071;

    // 0x18168b49a: add rcx, rax
    rcx = t209;

    // 0x18168b4a1: add rcx, rdi
    rcx = v9101;

    // 0x18168b4b9: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5354;

    // 0x18168b4bd: mov r11, qword ptr [rbp - 0xc0]
    r11 = v5447;

    // 0x18168b4c4: add rdx, r11
    rdx = t210;

    // 0x18168b4c7: mov rcx, rdx
    rcx = v9145;

    // 0x18168b4ca: mov r9, rdx
    r9 = v9145;

    // 0x18168b4cd: sub rcx, rax
    rcx = t211;

    // 0x18168b4da: add rdx, rcx
    rdx = t212;

    // 0x18168b4e2: add rcx, r10
    rcx = t213;

    // 0x18168b4e5: sub rcx, rdx
    rcx = v9179;

    // 0x18168b4f2: add rdi, rcx
    rdi = t214;

    // 0x18168b4fa: add rdx, rax
    rdx = v9134;

    // 0x18168b50a: add rax, rdi
    rax = v9219;

    // 0x18168b51f: add rcx, qword ptr [rbp - 0x90]
    rcx = t215;

    // 0x18168b526: imul rcx, qword ptr [rbp - 0x20]
    rcx = t216;

    // 0x18168b535: add r9, rax
    r9 = t217;

    // 0x18168b538: add r9, rcx
    r9 = t218;

    // 0x18168b54d: imul rcx, r13
    rcx = t219;

    // 0x18168b562: imul rsi, r13
    rsi = t220;

    // 0x18168b570: add rdx, rsi
    rdx = t221;

    // 0x18168b577: sub rsi, rdx
    rsi = v9305;

    // 0x18168b57a: mov rdi, r14
    rdi = v8844;

    // 0x18168b581: sub rsi, rdi
    rsi = v9323;

    // 0x18168b584: mov r8, rdi
    r8 = v9333;

    // 0x18168b591: add rdi, rsi
    rdi = t222;

    // 0x18168b598: add rcx, r11
    rcx = t223;

    // 0x18168b59b: add rcx, rdx
    rcx = v9361;

    // 0x18168b59e: add rcx, r8
    rcx = v9369;

    // 0x18168b5a1: add rcx, rdi
    rcx = v9377;

    // 0x18168b5a4: add rcx, rbx
    rcx = t224;

    // 0x18168b5a7: add rax, rcx
    rax = t225;

    // 0x18168b5aa: add rax, 0x558fa
    rax = t226;

    // 0x18168b5b7: pop rbp
    rbp = v5327;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v9227;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v9270;

    // 0x180390c4e: mov rsp, r12
    rsp = v8778;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t227;
    zmm0 = t228;
    zmm0 = t229;
    zmm0 = t230;
    zmm0 = t231;
    zmm0 = t232;
    zmm0 = t233;
    zmm0 = t234;
    zmm0 = t235;
    zmm0 = t236;
    zmm0 = t237;
    zmm0 = t238;

    // 0x180390c85: mov r12, rsp
    r12 = v10239;

    // 0x1808d36a1: mov rax, qword ptr [r12]
    rax = v7985;

    // 0x1808d36af: add rcx, rax
    rcx = t239;

    // 0x1808d36c0: add rdx, rax
    rdx = t240;

    // 0x1808d36cb: add rcx, qword ptr [r12 + 0x50]
    rcx = t241;

    // 0x1808d36da: add rax, rcx
    rax = t242;

    // 0x181695809: mov rbp, rsp
    rbp = v10331;

    // 0x181695827: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v10292;

    // 0x18169583e: seta dl
    rdx = t243;

    // 0x18169584b: xor rax, rsi
    rax = t244;

    // 0x181695858: add rcx, rax
    rcx = t245;

    // 0x181695865: add rax, rcx
    rax = t246;

    // 0x181695868: imul rax, rdx
    rax = t247;

    // 0x181695883: setb al
    rax = t248;

    // 0x181695899: seta al
    rax = t249;

    // 0x1816958ad: mov r8, r11
    r8 = v10508;

    // 0x1816958b0: xor r8, rsi
    r8 = v10510;

    // 0x1816958b7: mov rcx, r8
    rcx = v10521;

    // 0x1816958be: mov rdi, r8
    rdi = v10521;

    // 0x1816958d5: mov r9, r11
    r9 = v10508;

    // 0x1816958d8: xor r9, r8
    r9 = v10557;

    // 0x1816958df: mov rcx, r9
    rcx = v10568;

    // 0x1816958e6: mov r14, r9
    r14 = v10568;

    // 0x18169591f: mov r8, r11
    r8 = v10508;

    // 0x181695922: xor r8, rdi
    r8 = v10648;

    // 0x181695929: mov rcx, r8
    rcx = v10659;

    // 0x181695930: mov r9, r8
    r9 = v10659;

    // 0x181695966: mov r8, r11
    r8 = v10508;

    // 0x181695969: xor r8, rdi
    r8 = v10735;

    // 0x181695970: mov rcx, r8
    rcx = v10746;

    // 0x181695977: mov rbx, r8
    rbx = v10746;

    // 0x1816959b2: mov rax, r13
    rax = v10366;

    // 0x1816959b5: mov rbx, r13
    rbx = v10366;

    // 0x1816959b8: xor rbx, r8
    rbx = v10832;

    // 0x1816959bf: mov rcx, rbx
    rcx = v10845;

    // 0x1816959c6: mov rdi, rbx
    rdi = v10845;

    // 0x1816959e1: mov r15, r13
    r15 = v10366;

    // 0x1816959e4: xor r15, rbx
    r15 = v10885;

    // 0x1816959eb: mov rcx, r15
    rcx = v10896;

    // 0x1816959f2: mov r8, r15
    r8 = v10896;

    // 0x181695a10: mov r15, r13
    r15 = v10366;

    // 0x181695a13: xor r15, rbx
    r15 = v10943;

    // 0x181695a1a: mov rcx, r15
    rcx = v10954;

    // 0x181695a21: mov r13, r15
    r13 = v10954;

    // 0x181695a5f: mov r15, rax
    r15 = v10834;

    // 0x181695a62: xor r15, r8
    r15 = v11028;

    // 0x181695a69: mov rcx, r15
    rcx = v11039;

    // 0x181695a70: mov r13, r15
    r13 = v11039;

    // 0x181695ab2: mov r15, rax
    r15 = v10834;

    // 0x181695ab5: xor r15, rbx
    r15 = v11127;

    // 0x181695abc: mov rcx, r15
    rcx = v11138;

    // 0x181695ac3: mov r8, r15
    r8 = v11138;

    // 0x181695ada: mov r13, rax
    r13 = v10834;

    // 0x181695add: xor r13, r15
    r13 = v11174;

    // 0x181695ae4: mov rcx, r13
    rcx = v11185;

    // 0x181695aef: mov r12, r13
    r12 = v11185;

    // 0x181695b11: mov r15, rax
    r15 = v10834;

    // 0x181695b18: xor r15, rbx
    r15 = v11247;

    // 0x181695b1f: mov rcx, r15
    rcx = v11269;

    // 0x181695b26: mov r13, r15
    r13 = v11269;

    // 0x181695b54: mov rbx, qword ptr [rbp - 0x30]
    rbx = v10368;

    // 0x181695b58: and bl, dl
    rbx = t250;

    // 0x181695b6e: xor rax, rdx
    rax = v11359;

    // 0x181695b75: mov rcx, rax
    rcx = v11368;

    // 0x181695b7c: mov r13, rax
    r13 = v11368;

    // 0x181695baf: or r9, qword ptr [rbp - 0x18]
    r9 = v10469;

    // 0x181695bb3: or rsi, r9
    rsi = v11449;

    // 0x181695bb6: or r10, rsi
    r10 = v11456;

    // 0x181695bb9: movzx ecx, bl
    rcx = t251;

    // 0x181695bc0: or rax, rcx
    rax = v11472;

    // 0x181695bc7: or r10, rax
    r10 = t252;

    // 0x181695bca: or r10, qword ptr [rbp - 0x50]
    r10 = v11503;

    // 0x181695bd8: imul rax, r10
    rax = t253;

    // 0x181695bdc: mov r13, qword ptr [rbp - 0x38]
    r13 = v10248;

    // 0x181695be0: mov rcx, qword ptr [r13 + 0x80]
    rcx = v4944;

    // 0x181695bf1: mov r8, rcx
    r8 = v11525;

    // 0x181695bf4: mov r9, rcx
    r9 = v11525;

    // 0x181695bf7: xor r8, rdx
    r8 = t254;

    // 0x181695bfa: imul r8, rdx
    r8 = t255;

    // 0x181695bfe: mov rcx, r8
    rcx = v11540;

    // 0x181695c01: shr rcx, 0x3c
    rcx = t256;

    // 0x181695c05: mov rsi, r8
    rsi = v11540;

    // 0x181695c08: shr rsi, 0x20
    rsi = t257;

    // 0x181695c0c: shr rsi, cl
    rsi = t258;

    // 0x181695c19: add rcx, rax
    rcx = t259;

    // 0x181695c1c: mov rbx, rcx
    rbx = v11571;

    // 0x181695c1f: xor rsi, r8
    rsi = t260;

    // 0x181695c22: imul rsi, rdx
    rsi = t261;

    // 0x181695c30: mov r8, r9
    r8 = v11531;

    // 0x181695c33: mov r15, r9
    r15 = v11531;

    // 0x181695c36: xor r8, rdx
    r8 = t262;

    // 0x181695c39: imul r8, rdx
    r8 = t263;

    // 0x181695c3d: mov rcx, r8
    rcx = v11605;

    // 0x181695c40: shr rcx, 0x3c
    rcx = t264;

    // 0x181695c44: mov rax, r8
    rax = v11605;

    // 0x181695c47: shr rax, 0x20
    rax = t265;

    // 0x181695c4b: shr rax, cl
    rax = t266;

    // 0x181695c4e: xor rax, r8
    rax = t267;

    // 0x181695c51: imul rax, rdx
    rax = t268;

    // 0x181695c55: xor rsi, rax
    rsi = t269;

    // 0x181695c62: mov r10, r15
    r10 = v11596;

    // 0x181695c65: xor r10, r9
    r10 = t270;

    // 0x181695c68: imul r10, r9
    r10 = t271;

    // 0x181695c6c: mov rcx, r10
    rcx = v11663;

    // 0x181695c6f: shr rcx, 0x3c
    rcx = t272;

    // 0x181695c73: mov r8, r10
    r8 = v11663;

    // 0x181695c76: shr r8, 0x20
    r8 = t273;

    // 0x181695c7a: shr r8, cl
    r8 = t274;

    // 0x181695c87: add rdx, rsi
    rdx = t275;

    // 0x181695c8a: xor r8, r10
    r8 = t276;

    // 0x181695c8d: imul r8, r9
    r8 = t277;

    // 0x181695c91: xor r8, rax
    r8 = t278;

    // 0x181695c9e: mov r9, r15
    r9 = v11596;

    // 0x181695ca5: xor r9, rsi
    r9 = t279;

    // 0x181695ca8: imul r9, rsi
    r9 = t280;

    // 0x181695cac: mov rcx, r9
    rcx = v11742;

    // 0x181695caf: shr rcx, 0x3c
    rcx = t281;

    // 0x181695cb3: mov r10, r9
    r10 = v11742;

    // 0x181695cb6: shr r10, 0x20
    r10 = t282;

    // 0x181695cba: shr r10, cl
    r10 = t283;

    // 0x181695cc7: xor rcx, r8
    rcx = t284;

    // 0x181695cca: xor r10, r9
    r10 = t285;

    // 0x181695ccd: imul r10, rsi
    r10 = t286;

    // 0x181695cd1: imul rbx, qword ptr [r13 + 0xc0]
    rbx = t287;

    // 0x181695cdd: xor r10, rax
    r10 = t288;

    // 0x181695cea: xor r8, r10
    r8 = t289;

    // 0x181695cef: or r8, rcx
    r8 = t290;

    // 0x181695cf2: sete sil
    rsi = t291;

    // 0x181695d00: mov r9, r15
    r9 = v11596;

    // 0x181695d03: xor r9, r8
    r9 = t292;

    // 0x181695d06: imul r9, r8
    r9 = t293;

    // 0x181695d0a: mov rcx, r9
    rcx = v11849;

    // 0x181695d0d: shr rcx, 0x3c
    rcx = t294;

    // 0x181695d11: mov r10, r9
    r10 = v11849;

    // 0x181695d14: shr r10, 0x20
    r10 = t295;

    // 0x181695d18: shr r10, cl
    r10 = t296;

    // 0x181695d1b: xor r10, r9
    r10 = t297;

    // 0x181695d1e: imul r10, r8
    r10 = t298;

    // 0x181695d22: xor r10, rax
    r10 = t299;

    // 0x181695d35: sete r8b
    r8 = t300;

    // 0x181695d39: and r8d, esi
    r8 = t301;

    // 0x181695d3c: imul r8, rdx
    r8 = t302;

    // 0x181695d40: mov r15, qword ptr [rbp - 0x30]
    r15 = v10368;

    // 0x181695d44: mov r9d, dword ptr [rbp - 4]
    r9 = t303;

    // 0x181695d48: and r15d, r9d
    r15 = t304;

    // 0x181695d59: mov rax, rdx
    rax = v11951;

    // 0x181695d5c: sub rax, r8
    rax = t305;

    // 0x181695d5f: imul rax, r15
    rax = t306;

    // 0x181695d63: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10715;

    // 0x181695d67: or rcx, qword ptr [rbp - 0x10]
    rcx = v10628;

    // 0x181695d6b: mov rsi, qword ptr [r13]
    rsi = v10271;

    // 0x181695d73: mov rsi, qword ptr [r13 + 0x78]
    rsi = v8385;

    // 0x181695d7b: mov rbx, qword ptr [r13 + 0x120]
    rbx = v8813;

    // 0x181695d82: mov rsi, qword ptr [r13 + 0x198]
    rsi = v9113;

    // 0x181695d94: mov rsi, qword ptr [rbp - 0x80]
    rsi = v10426;

    // 0x181695d98: mov r15, qword ptr [rsi + rcx]
    r15 = v7271;

    // 0x181695d9f: mov esi, r9d
    rsi = t303;

    // 0x181695da2: and sil, cl
    rsi = t307;

    // 0x181695da5: movzx ecx, sil
    rcx = t308;

    // 0x181695da9: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10817;

    // 0x181695dad: and esi, ecx
    rsi = t309;

    // 0x181695dbd: xor r11, r13
    r11 = v12059;

    // 0x181695dc4: mov rcx, r11
    rcx = v12068;

    // 0x181695dcb: mov r9, r11
    r9 = v12068;

    // 0x181695ddf: add rax, r8
    rax = t310;

    // 0x181695de2: mov rcx, r9
    rcx = v12108;

    // 0x181695de5: sub rcx, rax
    rcx = t311;

    // 0x181695df2: add r11, rcx
    r11 = t312;

    // 0x181695dff: mov r14, qword ptr [rbp - 0x40]
    r14 = v10834;

    // 0x181695e03: xor r14, r8
    r14 = v12143;

    // 0x181695e0a: mov rcx, r14
    rcx = v12154;

    // 0x181695e11: mov r13, r14
    r13 = v12154;

    // 0x181695e25: imul r11, rsi
    r11 = t313;

    // 0x181695e29: add r11, rax
    r11 = t314;

    // 0x181695e2c: sub r13, r11
    r13 = t315;

    // 0x181695e39: add r8, r13
    r8 = t316;

    // 0x181695e46: xor rax, qword ptr [rbp - 0x30]
    rax = t317;

    // 0x181695e54: add rdi, rax
    rdi = t318;

    // 0x181695e57: mov r14, rdi
    r14 = v12242;

    // 0x181695e5a: mov r13, qword ptr [rbp - 0x40]
    r13 = v10834;

    // 0x181695e5e: sub rdi, r13
    rdi = v12242;

    // 0x181695e61: mov r10, qword ptr [rbp - 0x78]
    r10 = v11485;

    // 0x181695e65: imul rdi, r10
    rdi = t319;

    // 0x181695e69: add rdi, r13
    rdi = v12264;

    // 0x181695e76: xor r13, rsi
    r13 = v12276;

    // 0x181695e7d: mov rcx, r13
    rcx = v12285;

    // 0x181695e84: mov rax, r13
    rax = v12285;

    // 0x181695e98: mov r12, qword ptr [rbp - 0x50]
    r12 = v11109;

    // 0x181695ea0: mov rcx, rax
    rcx = v12325;

    // 0x181695ea3: sub rcx, r11
    rcx = t320;

    // 0x181695ea6: lea rsi, [r11 + r8]
    rsi = v12205;

    // 0x181695eaa: sub rcx, r8
    rcx = v12340;

    // 0x181695eb7: sub r8, rsi
    r8 = t321;

    // 0x181695eba: imul r8, qword ptr [rbp - 0x18]
    r8 = t322;

    // 0x181695ebf: sub rcx, r8
    rcx = t323;

    // 0x181695ecc: add r11, rcx
    r11 = t324;

    // 0x181695ecf: add rsi, qword ptr [rbp - 0x10]
    rsi = t325;

    // 0x181695ed3: add rsi, r8
    rsi = t326;

    // 0x181695ee0: add rcx, rsi
    rcx = t327;

    // 0x181695ee8: add rcx, r11
    rcx = v12408;

    // 0x181695eeb: mov rsi, qword ptr [rbp - 0x58]
    rsi = v11989;

    // 0x181695eef: sub r15, rsi
    r15 = t328;

    // 0x181695ef2: mov r8, r10
    r8 = v12262;

    // 0x181695ef5: imul r15, r10
    r15 = t329;

    // 0x181695ef9: add r15, rsi
    r15 = t330;

    // 0x181695efc: mov r11, qword ptr [rbp - 0x38]
    r11 = v10248;

    // 0x181695f07: xor r14, rbx
    r14 = t331;

    // 0x181695f0a: mov rsi, r14
    rsi = v12476;

    // 0x181695f0d: mov r10, qword ptr [rbp - 0x68]
    r10 = v11596;

    // 0x181695f11: sub rsi, r10
    rsi = t332;

    // 0x181695f14: imul rsi, r8
    rsi = t333;

    // 0x181695f18: add rsi, r10
    rsi = t334;

    // 0x181695f22: mov rsi, qword ptr [rbp - 0x70]
    rsi = v11791;

    // 0x181695f2d: mov rsi, r11
    rsi = v12452;

    // 0x181695f3a: mov r11, qword ptr [rbp - 0x60]
    r11 = v11933;

    // 0x181695f3e: mov r8, r11
    r8 = v12535;

    // 0x181695f41: imul r8, r10
    r8 = t335;

    // 0x181695f4c: imul rdx, r11
    rdx = t336;

    // 0x181695f50: mov r15, r11
    r15 = v12535;

    // 0x181695f5d: add r11, rdx
    r11 = t337;

    // 0x181695f60: mov r13, qword ptr [rbp - 0x28]
    r13 = v12041;

    // 0x181695f64: imul r11, r13
    r11 = t338;

    // 0x181695f68: sub rdx, r11
    rdx = t339;

    // 0x181695f6b: add r10, rdx
    r10 = t340;

    // 0x181695f72: or r12, r15
    r12 = v12555;

    // 0x181695f75: or r12, r13
    r12 = t341;

    // 0x181695f78: mov r15, qword ptr [rbp - 0x20]
    r15 = v12004;

    // 0x181695f7c: sub rbx, r15
    rbx = t342;

    // 0x181695f7f: imul r12, rbx
    r12 = t343;

    // 0x181695f83: sub r14, r15
    r14 = t344;

    // 0x181695f86: add r15, r12
    r15 = t345;

    // 0x181695f89: sub r14, r12
    r14 = t346;

    // 0x181695f8c: sub rbx, r12
    rbx = t347;

    // 0x181695f8f: mov r12, qword ptr [rbp - 0x18]
    r12 = v11472;

    // 0x181695f93: imul r14, r12
    r14 = t348;

    // 0x181695f97: add r15, r14
    r15 = t349;

    // 0x181695f9a: sub rbx, r14
    rbx = t350;

    // 0x181695f9d: mov r14, qword ptr [rbp - 0x48]
    r14 = v11431;

    // 0x181695fa5: add rbx, r15
    rbx = v12659;

    // 0x181695fc6: add r9, qword ptr [rbp - 0x10]
    r9 = t351;

    // 0x181695fd4: add rax, r9
    rax = t352;

    // 0x181695fdb: add rax, rdi
    rax = v12739;

    // 0x181695fe5: sub rdx, r10
    rdx = v12573;

    // 0x181695ff2: add rax, rdx
    rax = t353;

    // 0x181695ff5: imul rax, r12
    rax = t354;

    // 0x181695ff9: sub rdx, rax
    rdx = t355;

    // 0x181696006: add rdx, rdi
    rdx = t356;

    // 0x18169600d: add r8, qword ptr [rbp - 0x88]
    r8 = t357;

    // 0x181696014: add r8, r11
    r8 = t358;

    // 0x181696017: add r8, r10
    r8 = v12822;

    // 0x18169601a: add r8, rax
    r8 = t359;

    // 0x18169601d: add r8, rdx
    r8 = v12838;

    // 0x18169602a: add rax, r8
    rax = t360;

    // 0x18169602d: add rax, rcx
    rax = t361;

    // 0x181696030: mov r12, rsi
    r12 = v12531;

    // 0x18169603a: pop rbp
    rbp = v9425;

    // 0x1803c7371: mov rsp, r12
    rsp = v12872;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12444;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12499;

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
    r9 = v2051;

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
    rsi = v12681;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v12268;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803c7381: ret
    rsp = 0x7fff001ff060;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t362;
    *(uint8_t*)0x7fff001fee4e = t363;
    *(uint8_t*)0x7fff001fee4d = t364;
    *(uint8_t*)0x7fff001fee4c = t365;
    *(uint8_t*)0x7fff001fee4b = t366;
    *(uint8_t*)0x7fff001fee4a = t367;
    *(uint8_t*)0x7fff001fee49 = t368;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t369;
    *(uint8_t*)0x7fff001fee7e = t370;
    *(uint8_t*)0x7fff001fee7d = t371;
    *(uint8_t*)0x7fff001fee7c = t372;
    *(uint8_t*)0x7fff001fee7b = t373;
    *(uint8_t*)0x7fff001fee7a = t374;
    *(uint8_t*)0x7fff001fee79 = t375;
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
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t376;
    *(uint8_t*)0x7fff001fee26 = t377;
    *(uint8_t*)0x7fff001fee25 = t378;
    *(uint8_t*)0x7fff001fee24 = t379;
    *(uint8_t*)0x7fff001fee23 = t380;
    *(uint8_t*)0x7fff001fee22 = t381;
    *(uint8_t*)0x7fff001fee21 = t382;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t383;
    *(uint8_t*)0x7fff001feebe = t384;
    *(uint8_t*)0x7fff001feebd = t385;
    *(uint8_t*)0x7fff001feebc = t386;
    *(uint8_t*)0x7fff001feebb = t387;
    *(uint8_t*)0x7fff001feeba = t388;
    *(uint8_t*)0x7fff001feeb9 = t389;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t390;
    *(uint8_t*)0x7fff001feec6 = t391;
    *(uint8_t*)0x7fff001feec5 = t392;
    *(uint8_t*)0x7fff001feec4 = t393;
    *(uint8_t*)0x7fff001feec3 = t394;
    *(uint8_t*)0x7fff001feec2 = t395;
    *(uint8_t*)0x7fff001feec1 = t396;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t397;
    *(uint8_t*)0x7fff001feee6 = t398;
    *(uint8_t*)0x7fff001feee5 = t399;
    *(uint8_t*)0x7fff001feee4 = t400;
    *(uint8_t*)0x7fff001feee3 = t401;
    *(uint8_t*)0x7fff001feee2 = t402;
    *(uint8_t*)0x7fff001feee1 = t403;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t404;
    *(uint8_t*)0x7fff001feefe = t405;
    *(uint8_t*)0x7fff001feefd = t406;
    *(uint8_t*)0x7fff001feefc = t407;
    *(uint8_t*)0x7fff001feefb = t408;
    *(uint8_t*)0x7fff001feefa = t409;
    *(uint8_t*)0x7fff001feef9 = t410;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t411;
    *(uint8_t*)0x7fff001fef0e = t412;
    *(uint8_t*)0x7fff001fef0d = t413;
    *(uint8_t*)0x7fff001fef0c = t414;
    *(uint8_t*)0x7fff001fef0b = t415;
    *(uint8_t*)0x7fff001fef0a = t416;
    *(uint8_t*)0x7fff001fef09 = t417;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t418;
    *(uint8_t*)0x7fff001fef36 = t419;
    *(uint8_t*)0x7fff001fef35 = t420;
    *(uint8_t*)0x7fff001fef34 = t421;
    *(uint8_t*)0x7fff001fef33 = t422;
    *(uint8_t*)0x7fff001fef32 = t423;
    *(uint8_t*)0x7fff001fef31 = t424;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t425;
    *(uint8_t*)0x7fff001fef66 = t426;
    *(uint8_t*)0x7fff001fef65 = t427;
    *(uint8_t*)0x7fff001fef64 = t428;
    *(uint8_t*)0x7fff001fef63 = t429;
    *(uint8_t*)0x7fff001fef62 = t430;
    *(uint8_t*)0x7fff001fef61 = t431;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t432;
    *(uint8_t*)0x7fff001fef7e = t433;
    *(uint8_t*)0x7fff001fef7d = t434;
    *(uint8_t*)0x7fff001fef7c = t435;
    *(uint8_t*)0x7fff001fef7b = t436;
    *(uint8_t*)0x7fff001fef7a = t437;
    *(uint8_t*)0x7fff001fef79 = t438;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t439;
    *(uint8_t*)0x7fff001fefbe = t440;
    *(uint8_t*)0x7fff001fefbd = t441;
    *(uint8_t*)0x7fff001fefbc = t442;
    *(uint8_t*)0x7fff001fefbb = t443;
    *(uint8_t*)0x7fff001fefba = t444;
    *(uint8_t*)0x7fff001fefb9 = t445;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803ad370: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18014203f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18014204d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180142062: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x181695808: push rbp
    *(uint8_t*)0x7fff001fee37 = t439;
    *(uint8_t*)0x7fff001fee36 = t440;
    *(uint8_t*)0x7fff001fee35 = t441;
    *(uint8_t*)0x7fff001fee34 = t442;
    *(uint8_t*)0x7fff001fee33 = t443;
    *(uint8_t*)0x7fff001fee32 = t444;
    *(uint8_t*)0x7fff001fee31 = t445;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181695818: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x18169583b: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf57dbd0b6604d1ac;

    // 0x18169586c: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v2878;

    // 0x18169587c: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2820;

    // 0x181695880: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x1b210d0cecbaab5;

    // 0x181695886: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2921;

    // 0x181695896: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x1b210d0cecbaab6;

    // 0x18169589c: mov dword ptr [rbp - 4], eax
    *(uint32_t*)0x7fff001fee2c = 0x1;

    // 0x18169590d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3080;

    // 0x181695954: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3167;

    // 0x18169599a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816959a0: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3269;

    // 0x181695a91: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5e5bcb7b55fd917b;

    // 0x181695aa4: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3561;

    // 0x181695aeb: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x181695b14: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3286;

    // 0x181695b9a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x14a6c32c99beb9f6;

    // 0x181695bab: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3883;

    // 0x181695bbc: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3922;

    // 0x181695bc3: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3935;

    // 0x181695ca1: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t446;
    *(uint8_t*)0x7fff001fedce = t447;
    *(uint8_t*)0x7fff001fedcd = t448;
    *(uint8_t*)0x7fff001fedcc = t449;
    *(uint8_t*)0x7fff001fedcb = t450;
    *(uint8_t*)0x7fff001fedca = t451;
    *(uint8_t*)0x7fff001fedc9 = t452;
    *(uint64_t*)0x7fff001fedc8 = v4046;

    // 0x181695cd9: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v4241;

    // 0x181695d32: cmp r10, rax
    *(bytes<0>*)<sym> = t453;

    // 0x181695d39: and r8d, esi
    *(bytes<0>*)<sym> = t454;

    // 0x181695d4b: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v4381;

    // 0x181695d6f: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4424;

    // 0x181695d77: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t455;
    *(uint8_t*)0x7fff001fedde = t456;
    *(uint8_t*)0x7fff001feddd = t457;
    *(uint8_t*)0x7fff001feddc = t458;
    *(uint8_t*)0x7fff001feddb = t459;
    *(uint8_t*)0x7fff001fedda = t460;
    *(uint8_t*)0x7fff001fedd9 = t461;
    *(uint64_t*)0x7fff001fedd8 = v4437;

    // 0x181695d89: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4452;

    // 0x181695daf: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4486;

    // 0x181695f00: mov qword ptr [r11], rcx
    *(uint8_t*)0x7fff001fee47 = t462;
    *(uint8_t*)0x7fff001fee46 = t463;
    *(uint8_t*)0x7fff001fee45 = t464;
    *(uint8_t*)0x7fff001fee44 = t465;
    *(uint8_t*)0x7fff001fee43 = t466;
    *(uint8_t*)0x7fff001fee42 = t467;
    *(uint8_t*)0x7fff001fee41 = t468;
    *(uint64_t*)0x7fff001fee40 = v4865;

    // 0x181695f03: mov qword ptr [r11 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t469;
    *(uint8_t*)0x7fff001feebe = t470;
    *(uint8_t*)0x7fff001feebd = t471;
    *(uint8_t*)0x7fff001feebc = t472;
    *(uint8_t*)0x7fff001feebb = t473;
    *(uint8_t*)0x7fff001feeba = t474;
    *(uint8_t*)0x7fff001feeb9 = t475;
    *(uint64_t*)0x7fff001feeb8 = v4889;

    // 0x181695f1b: mov qword ptr [r11 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t476;
    *(uint8_t*)0x7fff001feec6 = t477;
    *(uint8_t*)0x7fff001feec5 = t478;
    *(uint8_t*)0x7fff001feec4 = t479;
    *(uint8_t*)0x7fff001feec3 = t480;
    *(uint8_t*)0x7fff001feec2 = t481;
    *(uint8_t*)0x7fff001feec1 = t482;
    *(uint64_t*)0x7fff001feec0 = v4944;

    // 0x181695f26: mov qword ptr [r11 + 0xc0], rsi
    *(uint64_t*)0x7fff001fef00 = v4963;

    // 0x181695fa8: mov qword ptr [rsi + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t483;
    *(uint8_t*)0x7fff001fef66 = t484;
    *(uint8_t*)0x7fff001fef65 = t485;
    *(uint8_t*)0x7fff001fef64 = t486;
    *(uint8_t*)0x7fff001fef63 = t487;
    *(uint8_t*)0x7fff001fef62 = t488;
    *(uint8_t*)0x7fff001fef61 = t489;
    *(uint64_t*)0x7fff001fef60 = v5126;

    // 0x181695faf: mov qword ptr [rsi + 0x170], rdi
    *(uint64_t*)0x7fff001fefb0 = v4713;

    // 0x181695fde: mov qword ptr [rsi + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v5196;

    // 0x18168a82d: push rbp
    *(uint8_t*)0x7fff001fee37 = t490;
    *(uint8_t*)0x7fff001fee36 = t491;
    *(uint8_t*)0x7fff001fee35 = t492;
    *(uint8_t*)0x7fff001fee34 = t493;
    *(uint8_t*)0x7fff001fee33 = t494;
    *(uint8_t*)0x7fff001fee32 = t495;
    *(uint8_t*)0x7fff001fee31 = t496;
    *(uint64_t*)0x7fff001fee30 = v5327;

    // 0x18168a83c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t497;
    *(uint8_t*)0x7fff001fede6 = t498;
    *(uint8_t*)0x7fff001fede5 = t499;
    *(uint8_t*)0x7fff001fede4 = t500;
    *(uint8_t*)0x7fff001fede3 = t501;
    *(uint8_t*)0x7fff001fede2 = t502;
    *(uint8_t*)0x7fff001fede1 = t503;
    *(uint64_t*)0x7fff001fede0 = v5354;

    // 0x18168a84a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t504;
    *(uint8_t*)0x7fff001fee0e = t505;
    *(uint8_t*)0x7fff001fee0d = t506;
    *(uint8_t*)0x7fff001fee0c = t507;
    *(uint8_t*)0x7fff001fee0b = t508;
    *(uint8_t*)0x7fff001fee0a = t509;
    *(uint8_t*)0x7fff001fee09 = t510;
    *(uint64_t*)0x7fff001fee08 = v5369;

    // 0x18168a86d: cmp r8, rax
    *(bytes<0>*)<sym> = 0x42dcc2db68e8967d;

    // 0x18168a884: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x42dcc2db68e8967e;

    // 0x18168a88d: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5426;

    // 0x18168a8c4: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t511;
    *(uint8_t*)0x7fff001fee26 = t512;
    *(uint8_t*)0x7fff001fee25 = t513;
    *(uint8_t*)0x7fff001fee24 = t514;
    *(uint8_t*)0x7fff001fee23 = t515;
    *(uint8_t*)0x7fff001fee22 = t516;
    *(uint8_t*)0x7fff001fee21 = t517;
    *(uint64_t*)0x7fff001fee20 = v5477;

    // 0x18168a8da: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t518;
    *(uint8_t*)0x7fff001fed8e = t519;
    *(uint8_t*)0x7fff001fed8d = t520;
    *(uint8_t*)0x7fff001fed8c = t521;
    *(uint8_t*)0x7fff001fed8b = t522;
    *(uint8_t*)0x7fff001fed8a = t523;
    *(uint8_t*)0x7fff001fed89 = t524;
    *(uint64_t*)0x7fff001fed88 = v5510;

    // 0x18168a8f4: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5540;

    // 0x18168a92d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe5f412fb0aadbfd2;

    // 0x18168a956: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xc818d91330baedc0;

    // 0x18168a96b: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5654;

    // 0x18168a99c: mov qword ptr [rdx + rbx], r11
    *(uint8_t*)0x7fff001fed6f = t518;
    *(uint8_t*)0x7fff001fed6e = t519;
    *(uint8_t*)0x7fff001fed6d = t520;
    *(uint8_t*)0x7fff001fed6c = t521;
    *(uint8_t*)0x7fff001fed6b = t522;
    *(uint8_t*)0x7fff001fed6a = t523;
    *(uint8_t*)0x7fff001fed69 = t524;
    *(uint64_t*)0x7fff001fed68 = v5510;

    // 0x18168a9e1: mov qword ptr [rdi + rbx], r8
    *(uint8_t*)0x7fff001fed6f = 0xa2;
    *(uint8_t*)0x7fff001fed6e = 0x73;
    *(uint8_t*)0x7fff001fed6d = 0x79;
    *(uint8_t*)0x7fff001fed6c = 0xac;
    *(uint8_t*)0x7fff001fed6b = 0x22;
    *(uint8_t*)0x7fff001fed6a = 0x9;
    *(uint8_t*)0x7fff001fed69 = 0xce;
    *(uint64_t*)0x7fff001fed68 = v5769;

    // 0x18168aa03: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0xc9;
    *(uint8_t*)0x7fff001fedee = 0x76;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xb9;
    *(uint8_t*)0x7fff001fedeb = 0x6a;
    *(uint8_t*)0x7fff001fedea = 0x4f;
    *(uint8_t*)0x7fff001fede9 = 0xb0;
    *(uint64_t*)0x7fff001fede8 = v5441;

    // 0x18168aa2e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x7f;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0xb6;
    *(uint64_t*)0x7fff001fed70 = v5447;

    // 0x18168aa98: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5650;

    // 0x18168aaa9: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v5676;

    // 0x18168ab0c: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v5317;

    // 0x18168ac15: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint64_t*)0x7fff001ff048 = v5994;

    // 0x18168ac2d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x32be515a52313999;

    // 0x18168ad0a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6678;

    // 0x18168ad15: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t525;
    *(uint8_t*)0x7fff001fed96 = t526;
    *(uint8_t*)0x7fff001fed95 = t527;
    *(uint8_t*)0x7fff001fed94 = t528;
    *(uint8_t*)0x7fff001fed93 = t529;
    *(uint8_t*)0x7fff001fed92 = t530;
    *(uint8_t*)0x7fff001fed91 = t531;
    *(uint64_t*)0x7fff001fed90 = v6703;

    // 0x18168ad1f: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t532;
    *(uint8_t*)0x7fff001fed9e = t533;
    *(uint8_t*)0x7fff001fed9d = t534;
    *(uint8_t*)0x7fff001fed9c = t535;
    *(uint8_t*)0x7fff001fed9b = t536;
    *(uint8_t*)0x7fff001fed9a = t537;
    *(uint8_t*)0x7fff001fed99 = t538;
    *(uint64_t*)0x7fff001fed98 = v6722;

    // 0x18168ad47: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t539;
    *(uint8_t*)0x7fff001fedae = t540;
    *(uint8_t*)0x7fff001fedad = t541;
    *(uint8_t*)0x7fff001fedac = t542;
    *(uint8_t*)0x7fff001fedab = t543;
    *(uint8_t*)0x7fff001fedaa = t544;
    *(uint8_t*)0x7fff001feda9 = t545;
    *(uint64_t*)0x7fff001feda8 = v6764;

    // 0x18168ad51: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6785;

    // 0x18168ad5c: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t546;
    *(uint8_t*)0x7fff001fedbe = t547;
    *(uint8_t*)0x7fff001fedbd = t548;
    *(uint8_t*)0x7fff001fedbc = t549;
    *(uint8_t*)0x7fff001fedbb = t550;
    *(uint8_t*)0x7fff001fedba = t551;
    *(uint8_t*)0x7fff001fedb9 = t552;
    *(uint64_t*)0x7fff001fedb8 = v6802;

    // 0x18168ada2: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t553;
    *(uint8_t*)0x7fff001fedc6 = t554;
    *(uint8_t*)0x7fff001fedc5 = t555;
    *(uint8_t*)0x7fff001fedc4 = t556;
    *(uint8_t*)0x7fff001fedc3 = t557;
    *(uint8_t*)0x7fff001fedc2 = t558;
    *(uint8_t*)0x7fff001fedc1 = t559;
    *(uint64_t*)0x7fff001fedc0 = v6889;

    // 0x18168adae: movzx eax, al
    *(bytes<0>*)<sym> = t560;
    *(bytes<0>*)<sym> = t561;

    // 0x18168adb1: and ecx, eax
    *(bytes<0>*)<sym> = t562;

    // 0x18168adb6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t563;
    *(uint8_t*)0x7fff001fee16 = t564;
    *(uint8_t*)0x7fff001fee15 = t565;
    *(uint8_t*)0x7fff001fee14 = t566;
    *(uint8_t*)0x7fff001fee13 = t567;
    *(uint8_t*)0x7fff001fee12 = t568;
    *(uint8_t*)0x7fff001fee11 = t569;
    *(uint64_t*)0x7fff001fee10 = v6916;

    // 0x18168ade9: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t570;
    *(uint8_t*)0x7fff001feda6 = t571;
    *(uint8_t*)0x7fff001feda5 = t572;
    *(uint8_t*)0x7fff001feda4 = t573;
    *(uint8_t*)0x7fff001feda3 = t574;
    *(uint8_t*)0x7fff001feda2 = t575;
    *(uint8_t*)0x7fff001feda1 = t576;
    *(uint64_t*)0x7fff001feda0 = v6987;

    // 0x18168aed8: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7271;

    // 0x18168af24: cmp r10, rcx
    *(bytes<0>*)<sym> = t577;

    // 0x18168af63: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7429;

    // 0x18168af71: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t578;
    *(uint8_t*)0x7fff001fedd6 = t579;
    *(uint8_t*)0x7fff001fedd5 = t580;
    *(uint8_t*)0x7fff001fedd4 = t581;
    *(uint8_t*)0x7fff001fedd3 = t582;
    *(uint8_t*)0x7fff001fedd2 = t583;
    *(uint8_t*)0x7fff001fedd1 = t584;
    *(uint64_t*)0x7fff001fedd0 = v7053;

    // 0x18168b047: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7714;

    // 0x18168b096: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x29f8ad09d2f7b3f6;

    // 0x18168b18a: and edx, ecx
    *(bytes<0>*)<sym> = t585;

    // 0x18168b1aa: cmp rax, rcx
    *(bytes<0>*)<sym> = t586;

    // 0x18168b1ad: adc edi, r8d
    *(bytes<0>*)<sym> = t587;

    // 0x18168b1b3: cmp rax, r14
    *(bytes<0>*)<sym> = t588;

    // 0x18168b1b6: sbb edi, edx
    *(bytes<0>*)<sym> = t589;

    // 0x18168b1dc: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t590;
    *(uint8_t*)0x7fff001fee06 = t591;
    *(uint8_t*)0x7fff001fee05 = t592;
    *(uint8_t*)0x7fff001fee04 = t593;
    *(uint8_t*)0x7fff001fee03 = t594;
    *(uint8_t*)0x7fff001fee02 = t595;
    *(uint8_t*)0x7fff001fee01 = t596;
    *(uint64_t*)0x7fff001fee00 = v8244;

    // 0x18168b295: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t597;
    *(uint8_t*)0x7fff001fee0e = t598;
    *(uint8_t*)0x7fff001fee0d = t599;
    *(uint8_t*)0x7fff001fee0c = t600;
    *(uint8_t*)0x7fff001fee0b = t601;
    *(uint8_t*)0x7fff001fee0a = t602;
    *(uint8_t*)0x7fff001fee09 = t603;
    *(uint64_t*)0x7fff001fee08 = v8458;

    // 0x18168b399: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t604;
    *(uint8_t*)0x7fff001fee46 = t605;
    *(uint8_t*)0x7fff001fee45 = t606;
    *(uint8_t*)0x7fff001fee44 = t607;
    *(uint8_t*)0x7fff001fee43 = t608;
    *(uint8_t*)0x7fff001fee42 = t609;
    *(uint8_t*)0x7fff001fee41 = t610;
    *(uint64_t*)0x7fff001fee40 = v7985;

    // 0x18168b39d: mov qword ptr [r12 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t611;
    *(uint8_t*)0x7fff001feebe = t612;
    *(uint8_t*)0x7fff001feebd = t613;
    *(uint8_t*)0x7fff001feebc = t614;
    *(uint8_t*)0x7fff001feebb = t615;
    *(uint8_t*)0x7fff001feeba = t616;
    *(uint8_t*)0x7fff001feeb9 = t617;
    *(uint64_t*)0x7fff001feeb8 = v8385;

    // 0x18168b3a2: mov qword ptr [r12 + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = t618;
    *(uint8_t*)0x7fff001fef06 = t619;
    *(uint8_t*)0x7fff001fef05 = t620;
    *(uint8_t*)0x7fff001fef04 = t621;
    *(uint8_t*)0x7fff001fef03 = t622;
    *(uint8_t*)0x7fff001fef02 = t623;
    *(uint8_t*)0x7fff001fef01 = t624;
    *(uint64_t*)0x7fff001fef00 = v8373;

    // 0x18168b3ae: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t625;
    *(uint8_t*)0x7fff001fef66 = t626;
    *(uint8_t*)0x7fff001fef65 = t627;
    *(uint8_t*)0x7fff001fef64 = t628;
    *(uint8_t*)0x7fff001fef63 = t629;
    *(uint8_t*)0x7fff001fef62 = t630;
    *(uint8_t*)0x7fff001fef61 = t631;
    *(uint64_t*)0x7fff001fef60 = v8813;

    // 0x18168b3c8: movzx eax, al
    *(bytes<0>*)<sym> = t632;
    *(bytes<0>*)<sym> = t633;

    // 0x18168b416: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xfffffff8fdc371cf;

    // 0x18168b433: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v8991;

    // 0x18168b4a4: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t634;
    *(uint8_t*)0x7fff001fefde = t635;
    *(uint8_t*)0x7fff001fefdd = t636;
    *(uint8_t*)0x7fff001fefdc = t637;
    *(uint8_t*)0x7fff001fefdb = t638;
    *(uint8_t*)0x7fff001fefda = t639;
    *(uint8_t*)0x7fff001fefd9 = t640;
    *(uint64_t*)0x7fff001fefd8 = v9113;

    // 0x18168b50d: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9227;

    // 0x18168b53b: mov qword ptr [r12 + 0x1a8], r9
    *(uint8_t*)0x7fff001fefef = t641;
    *(uint8_t*)0x7fff001fefee = t642;
    *(uint8_t*)0x7fff001fefed = t643;
    *(uint8_t*)0x7fff001fefec = t644;
    *(uint8_t*)0x7fff001fefeb = t645;
    *(uint8_t*)0x7fff001fefea = t646;
    *(uint8_t*)0x7fff001fefe9 = t647;
    *(uint64_t*)0x7fff001fefe8 = v9270;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v9429;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t648;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v9122;
    *(uint8_t*)0x7fff001ff036 = v9123;
    *(uint8_t*)0x7fff001ff035 = v9124;
    *(uint8_t*)0x7fff001ff034 = v9125;
    *(uint8_t*)0x7fff001ff033 = v9126;
    *(uint8_t*)0x7fff001ff032 = v9127;
    *(uint8_t*)0x7fff001ff031 = v9128;
    *(uint8_t*)0x7fff001ff02f = v2663;
    *(uint8_t*)0x7fff001ff02e = v2664;
    *(uint8_t*)0x7fff001ff02d = v2665;
    *(uint8_t*)0x7fff001ff02c = v2666;
    *(uint8_t*)0x7fff001ff02b = v2667;
    *(uint8_t*)0x7fff001ff02a = v2668;
    *(uint8_t*)0x7fff001ff029 = v2669;
    *(uint128_t*)0x7fff001ff028 = v9455;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t649;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2633;
    *(uint8_t*)0x7fff001ff016 = v2634;
    *(uint8_t*)0x7fff001ff015 = v2635;
    *(uint8_t*)0x7fff001ff014 = v2636;
    *(uint8_t*)0x7fff001ff013 = v2637;
    *(uint8_t*)0x7fff001ff012 = v2638;
    *(uint8_t*)0x7fff001ff011 = v2639;
    *(uint8_t*)0x7fff001ff010 = v2640;
    *(uint8_t*)0x7fff001ff00f = v9000;
    *(uint8_t*)0x7fff001ff00e = v9001;
    *(uint8_t*)0x7fff001ff00d = v9002;
    *(uint8_t*)0x7fff001ff00c = v9003;
    *(uint8_t*)0x7fff001ff00b = v9004;
    *(uint8_t*)0x7fff001ff00a = v9005;
    *(uint8_t*)0x7fff001ff009 = v9006;
    *(uint128_t*)0x7fff001ff008 = v9516;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t650;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2554;
    *(uint8_t*)0x7fff001fefd6 = v2555;
    *(uint8_t*)0x7fff001fefd5 = v2556;
    *(uint8_t*)0x7fff001fefd4 = v2557;
    *(uint8_t*)0x7fff001fefd3 = v2558;
    *(uint8_t*)0x7fff001fefd2 = v2559;
    *(uint8_t*)0x7fff001fefd1 = v2560;
    *(uint8_t*)0x7fff001fefcf = v2535;
    *(uint8_t*)0x7fff001fefce = v2536;
    *(uint8_t*)0x7fff001fefcd = v2537;
    *(uint8_t*)0x7fff001fefcc = v2538;
    *(uint8_t*)0x7fff001fefcb = v2539;
    *(uint8_t*)0x7fff001fefca = v2540;
    *(uint8_t*)0x7fff001fefc9 = v2541;
    *(uint128_t*)0x7fff001fefc8 = v9637;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t651;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2543;
    *(uint8_t*)0x7fff001fefc6 = v2544;
    *(uint8_t*)0x7fff001fefc5 = v2545;
    *(uint8_t*)0x7fff001fefc4 = v2546;
    *(uint8_t*)0x7fff001fefc3 = v2547;
    *(uint8_t*)0x7fff001fefc2 = v2548;
    *(uint8_t*)0x7fff001fefc1 = v2549;
    *(uint8_t*)0x7fff001fefbf = v8816;
    *(uint8_t*)0x7fff001fefbe = v8817;
    *(uint8_t*)0x7fff001fefbd = v8818;
    *(uint8_t*)0x7fff001fefbc = v8819;
    *(uint8_t*)0x7fff001fefbb = v8820;
    *(uint8_t*)0x7fff001fefba = v8821;
    *(uint8_t*)0x7fff001fefb9 = v8822;
    *(uint128_t*)0x7fff001fefb8 = v9668;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t652;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2475;
    *(uint8_t*)0x7fff001fef96 = v2476;
    *(uint8_t*)0x7fff001fef95 = v2477;
    *(uint8_t*)0x7fff001fef94 = v2478;
    *(uint8_t*)0x7fff001fef93 = v2479;
    *(uint8_t*)0x7fff001fef92 = v2480;
    *(uint8_t*)0x7fff001fef91 = v2481;
    *(uint8_t*)0x7fff001fef8f = v2464;
    *(uint8_t*)0x7fff001fef8e = v2465;
    *(uint8_t*)0x7fff001fef8d = v2466;
    *(uint8_t*)0x7fff001fef8c = v2467;
    *(uint8_t*)0x7fff001fef8b = v2468;
    *(uint8_t*)0x7fff001fef8a = v2469;
    *(uint8_t*)0x7fff001fef89 = v2470;
    *(uint128_t*)0x7fff001fef88 = v9759;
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
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t653;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v2415;
    *(uint8_t*)0x7fff001fef66 = v2416;
    *(uint8_t*)0x7fff001fef65 = v2417;
    *(uint8_t*)0x7fff001fef64 = v2418;
    *(uint8_t*)0x7fff001fef63 = v2419;
    *(uint8_t*)0x7fff001fef62 = v2420;
    *(uint8_t*)0x7fff001fef61 = v2421;
    *(uint8_t*)0x7fff001fef5f = v8803;
    *(uint8_t*)0x7fff001fef5e = v8804;
    *(uint8_t*)0x7fff001fef5d = v8805;
    *(uint8_t*)0x7fff001fef5c = v8806;
    *(uint8_t*)0x7fff001fef5b = v8807;
    *(uint8_t*)0x7fff001fef5a = v8808;
    *(uint8_t*)0x7fff001fef59 = v8809;
    *(uint128_t*)0x7fff001fef58 = v9850;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t654;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v2376;
    *(uint8_t*)0x7fff001fef56 = v2377;
    *(uint8_t*)0x7fff001fef55 = v2378;
    *(uint8_t*)0x7fff001fef54 = v2379;
    *(uint8_t*)0x7fff001fef53 = v2380;
    *(uint8_t*)0x7fff001fef52 = v2381;
    *(uint8_t*)0x7fff001fef51 = v2382;
    *(uint8_t*)0x7fff001fef4f = v2357;
    *(uint8_t*)0x7fff001fef4e = v2358;
    *(uint8_t*)0x7fff001fef4d = v2359;
    *(uint8_t*)0x7fff001fef4c = v2360;
    *(uint8_t*)0x7fff001fef4b = v2361;
    *(uint8_t*)0x7fff001fef4a = v2362;
    *(uint8_t*)0x7fff001fef49 = v2363;
    *(uint128_t*)0x7fff001fef48 = v9881;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t655;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v2365;
    *(uint8_t*)0x7fff001fef46 = v2366;
    *(uint8_t*)0x7fff001fef45 = v2367;
    *(uint8_t*)0x7fff001fef44 = v2368;
    *(uint8_t*)0x7fff001fef43 = v2369;
    *(uint8_t*)0x7fff001fef42 = v2370;
    *(uint8_t*)0x7fff001fef41 = v2371;
    *(uint8_t*)0x7fff001fef3f = v2346;
    *(uint8_t*)0x7fff001fef3e = v2347;
    *(uint8_t*)0x7fff001fef3d = v2348;
    *(uint8_t*)0x7fff001fef3c = v2349;
    *(uint8_t*)0x7fff001fef3b = v2350;
    *(uint8_t*)0x7fff001fef3a = v2351;
    *(uint8_t*)0x7fff001fef39 = v2352;
    *(uint128_t*)0x7fff001fef38 = v9912;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t656;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v2316;
    *(uint8_t*)0x7fff001fef26 = v2317;
    *(uint8_t*)0x7fff001fef25 = v2318;
    *(uint8_t*)0x7fff001fef24 = v2319;
    *(uint8_t*)0x7fff001fef23 = v2320;
    *(uint8_t*)0x7fff001fef22 = v2321;
    *(uint8_t*)0x7fff001fef21 = v2322;
    *(uint8_t*)0x7fff001fef1f = v4953;
    *(uint8_t*)0x7fff001fef1e = v4954;
    *(uint8_t*)0x7fff001fef1d = v4955;
    *(uint8_t*)0x7fff001fef1c = v4956;
    *(uint8_t*)0x7fff001fef1b = v4957;
    *(uint8_t*)0x7fff001fef1a = v4958;
    *(uint8_t*)0x7fff001fef19 = v4959;
    *(uint128_t*)0x7fff001fef18 = v9973;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t657;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v8792;
    *(uint8_t*)0x7fff001fef16 = v8793;
    *(uint8_t*)0x7fff001fef15 = v8794;
    *(uint8_t*)0x7fff001fef14 = v8795;
    *(uint8_t*)0x7fff001fef13 = v8796;
    *(uint8_t*)0x7fff001fef12 = v8797;
    *(uint8_t*)0x7fff001fef11 = v8798;
    *(uint8_t*)0x7fff001fef0f = v2275;
    *(uint8_t*)0x7fff001fef0e = v2276;
    *(uint8_t*)0x7fff001fef0d = v2277;
    *(uint8_t*)0x7fff001fef0c = v2278;
    *(uint8_t*)0x7fff001fef0b = v2279;
    *(uint8_t*)0x7fff001fef0a = v2280;
    *(uint8_t*)0x7fff001fef09 = v2281;
    *(uint128_t*)0x7fff001fef08 = v10004;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;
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
    *(uint8_t*)0x7fff001feeec = 0x1;
    *(uint8_t*)0x7fff001feeeb = 0x7f;
    *(uint8_t*)0x7fff001feeea = 0xff;
    *(uint8_t*)0x7fff001feee9 = 0xb6;
    *(uint128_t*)0x7fff001feee8 = 0x17fffb669;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t658;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feed7 = v2165;
    *(uint8_t*)0x7fff001feed6 = v2166;
    *(uint8_t*)0x7fff001feed5 = v2167;
    *(uint8_t*)0x7fff001feed4 = v2168;
    *(uint8_t*)0x7fff001feed3 = v2169;
    *(uint8_t*)0x7fff001feed2 = v2170;
    *(uint8_t*)0x7fff001feed1 = v2171;
    *(uint8_t*)0x7fff001feecf = v2146;
    *(uint8_t*)0x7fff001feece = v2147;
    *(uint8_t*)0x7fff001feecd = v2148;
    *(uint8_t*)0x7fff001feecc = v2149;
    *(uint8_t*)0x7fff001feecb = v2150;
    *(uint8_t*)0x7fff001feeca = v2151;
    *(uint8_t*)0x7fff001feec9 = v2152;
    *(uint128_t*)0x7fff001feec8 = v10125;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;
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
    *(uint128_t*)0x7fff001feea8 = 0x2;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t659;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feea7 = v2075;
    *(uint8_t*)0x7fff001feea6 = v2076;
    *(uint8_t*)0x7fff001feea5 = v2077;
    *(uint8_t*)0x7fff001feea4 = v2078;
    *(uint8_t*)0x7fff001feea3 = v2079;
    *(uint8_t*)0x7fff001feea2 = v2080;
    *(uint8_t*)0x7fff001feea1 = v2081;
    *(uint8_t*)0x7fff001feea0 = v2082;
    *(uint8_t*)0x7fff001fee9f = v8781;
    *(uint8_t*)0x7fff001fee9e = v8782;
    *(uint8_t*)0x7fff001fee9d = v8783;
    *(uint8_t*)0x7fff001fee9c = v8784;
    *(uint8_t*)0x7fff001fee9b = v8785;
    *(uint8_t*)0x7fff001fee9a = v8786;
    *(uint8_t*)0x7fff001fee99 = v8787;
    *(uint128_t*)0x7fff001fee98 = v10216;

    // 0x1808d36b2: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee9f = t660;
    *(uint8_t*)0x7fff001fee9e = t661;
    *(uint8_t*)0x7fff001fee9d = t662;
    *(uint8_t*)0x7fff001fee9c = t663;
    *(uint8_t*)0x7fff001fee9b = t664;
    *(uint8_t*)0x7fff001fee9a = t665;
    *(uint8_t*)0x7fff001fee99 = t666;
    *(uint64_t*)0x7fff001fee98 = v10271;

    // 0x1808d36c3: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff03f = t667;
    *(uint8_t*)0x7fff001ff03e = t668;
    *(uint8_t*)0x7fff001ff03d = t669;
    *(uint8_t*)0x7fff001ff03c = t670;
    *(uint8_t*)0x7fff001ff03b = t671;
    *(uint8_t*)0x7fff001ff03a = t672;
    *(uint8_t*)0x7fff001ff039 = t673;
    *(uint64_t*)0x7fff001ff038 = v10292;

    // 0x181695808: push rbp
    *(uint8_t*)0x7fff001fee87 = t674;
    *(uint8_t*)0x7fff001fee86 = t675;
    *(uint8_t*)0x7fff001fee85 = t676;
    *(uint8_t*)0x7fff001fee84 = t677;
    *(uint8_t*)0x7fff001fee83 = t678;
    *(uint8_t*)0x7fff001fee82 = t679;
    *(uint8_t*)0x7fff001fee81 = t680;
    *(uint64_t*)0x7fff001fee80 = v9425;

    // 0x181695818: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x7f;
    *(uint8_t*)0x7fff001fedfa = 0xff;
    *(uint8_t*)0x7fff001fedf9 = 0xb6;
    *(uint64_t*)0x7fff001fedf8 = v10353;

    // 0x18169583b: cmp rsi, rax
    *(bytes<0>*)<sym> = t681;

    // 0x18169586c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fee07 = t682;
    *(uint8_t*)0x7fff001fee06 = t683;
    *(uint8_t*)0x7fff001fee05 = t684;
    *(uint8_t*)0x7fff001fee04 = t685;
    *(uint8_t*)0x7fff001fee03 = t686;
    *(uint8_t*)0x7fff001fee02 = t687;
    *(uint8_t*)0x7fff001fee01 = t688;
    *(uint64_t*)0x7fff001fee00 = v10426;

    // 0x18169587c: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee57 = t689;
    *(uint8_t*)0x7fff001fee56 = t690;
    *(uint8_t*)0x7fff001fee55 = t691;
    *(uint8_t*)0x7fff001fee54 = t692;
    *(uint8_t*)0x7fff001fee53 = t693;
    *(uint8_t*)0x7fff001fee52 = t694;
    *(uint8_t*)0x7fff001fee51 = t695;
    *(uint64_t*)0x7fff001fee50 = v10368;

    // 0x181695880: cmp rsi, rcx
    *(bytes<0>*)<sym> = t696;

    // 0x181695886: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee68 = v10469;

    // 0x181695896: cmp rsi, rcx
    *(bytes<0>*)<sym> = t697;

    // 0x18169589c: mov dword ptr [rbp - 4], eax
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = t698;
    *(uint32_t*)0x7fff001fee7c = t699;

    // 0x18169590d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee70 = v10628;

    // 0x181695954: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee60 = v10715;

    // 0x18169599a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816959a0: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee58 = v10817;

    // 0x181695a91: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5e5bcb7b55fd917b;

    // 0x181695aa4: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v11109;

    // 0x181695aeb: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xee;
    *(uint64_t*)0x7fff001fee48 = v10248;

    // 0x181695b14: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v10834;

    // 0x181695b9a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x14a6c32c99beb9f6;

    // 0x181695bab: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v11431;

    // 0x181695bb9: movzx ecx, bl
    *(bytes<0>*)<sym> = t700;
    *(bytes<0>*)<sym> = t701;

    // 0x181695bbc: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee6f = t702;
    *(uint8_t*)0x7fff001fee6e = t703;
    *(uint8_t*)0x7fff001fee6d = t704;
    *(uint8_t*)0x7fff001fee6c = t705;
    *(uint8_t*)0x7fff001fee6b = t706;
    *(uint8_t*)0x7fff001fee6a = t707;
    *(uint8_t*)0x7fff001fee69 = t708;
    *(uint64_t*)0x7fff001fee68 = v11472;

    // 0x181695bc3: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fee0f = t709;
    *(uint8_t*)0x7fff001fee0e = t710;
    *(uint8_t*)0x7fff001fee0d = t711;
    *(uint8_t*)0x7fff001fee0c = t712;
    *(uint8_t*)0x7fff001fee0b = t706;
    *(uint8_t*)0x7fff001fee0a = t707;
    *(uint8_t*)0x7fff001fee09 = t708;
    *(uint64_t*)0x7fff001fee08 = v11485;

    // 0x181695ca1: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fee1f = t713;
    *(uint8_t*)0x7fff001fee1e = t714;
    *(uint8_t*)0x7fff001fee1d = t715;
    *(uint8_t*)0x7fff001fee1c = t716;
    *(uint8_t*)0x7fff001fee1b = t717;
    *(uint8_t*)0x7fff001fee1a = t718;
    *(uint8_t*)0x7fff001fee19 = t719;
    *(uint64_t*)0x7fff001fee18 = v11596;

    // 0x181695cd9: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fee17 = t720;
    *(uint8_t*)0x7fff001fee16 = t721;
    *(uint8_t*)0x7fff001fee15 = t722;
    *(uint8_t*)0x7fff001fee14 = t723;
    *(uint8_t*)0x7fff001fee13 = t724;
    *(uint8_t*)0x7fff001fee12 = t725;
    *(uint8_t*)0x7fff001fee11 = t726;
    *(uint64_t*)0x7fff001fee10 = v11791;

    // 0x181695d32: cmp r10, rax
    *(bytes<0>*)<sym> = t727;

    // 0x181695d39: and r8d, esi
    *(bytes<0>*)<sym> = t728;

    // 0x181695d44: mov r9d, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = t699;

    // 0x181695d48: and r15d, r9d
    *(bytes<0>*)<sym> = t729;

    // 0x181695d4b: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fee27 = t730;
    *(uint8_t*)0x7fff001fee26 = t731;
    *(uint8_t*)0x7fff001fee25 = t732;
    *(uint8_t*)0x7fff001fee24 = t733;
    *(uint8_t*)0x7fff001fee23 = t734;
    *(uint8_t*)0x7fff001fee22 = t735;
    *(uint8_t*)0x7fff001fee21 = t736;
    *(uint64_t*)0x7fff001fee20 = v11933;

    // 0x181695d6f: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee77 = t737;
    *(uint8_t*)0x7fff001fee76 = t738;
    *(uint8_t*)0x7fff001fee75 = t739;
    *(uint8_t*)0x7fff001fee74 = t740;
    *(uint8_t*)0x7fff001fee73 = t741;
    *(uint8_t*)0x7fff001fee72 = t742;
    *(uint8_t*)0x7fff001fee71 = t743;
    *(uint64_t*)0x7fff001fee70 = v11976;

    // 0x181695d77: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001fee2f = t744;
    *(uint8_t*)0x7fff001fee2e = t745;
    *(uint8_t*)0x7fff001fee2d = t746;
    *(uint8_t*)0x7fff001fee2c = t747;
    *(uint8_t*)0x7fff001fee2b = t748;
    *(uint8_t*)0x7fff001fee2a = t749;
    *(uint8_t*)0x7fff001fee29 = t750;
    *(uint64_t*)0x7fff001fee28 = v11989;

    // 0x181695d89: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee67 = t751;
    *(uint8_t*)0x7fff001fee66 = t752;
    *(uint8_t*)0x7fff001fee65 = t753;
    *(uint8_t*)0x7fff001fee64 = t754;
    *(uint8_t*)0x7fff001fee63 = t755;
    *(uint8_t*)0x7fff001fee62 = t756;
    *(uint8_t*)0x7fff001fee61 = t757;
    *(uint64_t*)0x7fff001fee60 = v12004;

    // 0x181695da5: movzx ecx, sil
    *(bytes<0>*)<sym> = t758;
    *(bytes<0>*)<sym> = t759;

    // 0x181695dad: and esi, ecx
    *(bytes<0>*)<sym> = t760;

    // 0x181695daf: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee5f = t761;
    *(uint8_t*)0x7fff001fee5e = t762;
    *(uint8_t*)0x7fff001fee5d = t763;
    *(uint8_t*)0x7fff001fee5c = t764;
    *(uint8_t*)0x7fff001fee5b = t765;
    *(uint8_t*)0x7fff001fee5a = t766;
    *(uint8_t*)0x7fff001fee59 = t767;
    *(uint64_t*)0x7fff001fee58 = v12041;

    // 0x181695f00: mov qword ptr [r11], rcx
    *(uint8_t*)0x7fff001fee9f = t768;
    *(uint8_t*)0x7fff001fee9e = t769;
    *(uint8_t*)0x7fff001fee9d = t770;
    *(uint8_t*)0x7fff001fee9c = t771;
    *(uint8_t*)0x7fff001fee9b = t772;
    *(uint8_t*)0x7fff001fee9a = t773;
    *(uint8_t*)0x7fff001fee99 = t774;
    *(uint64_t*)0x7fff001fee98 = v12420;

    // 0x181695f03: mov qword ptr [r11 + 0x78], r15
    *(uint8_t*)0x7fff001fef17 = t775;
    *(uint8_t*)0x7fff001fef16 = t776;
    *(uint8_t*)0x7fff001fef15 = t777;
    *(uint8_t*)0x7fff001fef14 = t778;
    *(uint8_t*)0x7fff001fef13 = t779;
    *(uint8_t*)0x7fff001fef12 = t780;
    *(uint8_t*)0x7fff001fef11 = t781;
    *(uint64_t*)0x7fff001fef10 = v12444;

    // 0x181695f1b: mov qword ptr [r11 + 0x80], rsi
    *(uint8_t*)0x7fff001fef1f = t782;
    *(uint8_t*)0x7fff001fef1e = t783;
    *(uint8_t*)0x7fff001fef1d = t784;
    *(uint8_t*)0x7fff001fef1c = t785;
    *(uint8_t*)0x7fff001fef1b = t786;
    *(uint8_t*)0x7fff001fef1a = t787;
    *(uint8_t*)0x7fff001fef19 = t788;
    *(uint64_t*)0x7fff001fef18 = v12499;

    // 0x181695f26: mov qword ptr [r11 + 0xc0], rsi
    *(uint8_t*)0x7fff001fef5f = t789;
    *(uint8_t*)0x7fff001fef5e = t790;
    *(uint8_t*)0x7fff001fef5d = t791;
    *(uint8_t*)0x7fff001fef5c = t792;
    *(uint8_t*)0x7fff001fef5b = t793;
    *(uint8_t*)0x7fff001fef5a = t794;
    *(uint8_t*)0x7fff001fef59 = t795;
    *(uint64_t*)0x7fff001fef58 = v12518;

    // 0x181695fa8: mov qword ptr [rsi + 0x120], rbx
    *(uint8_t*)0x7fff001fefbf = t796;
    *(uint8_t*)0x7fff001fefbe = t797;
    *(uint8_t*)0x7fff001fefbd = t798;
    *(uint8_t*)0x7fff001fefbc = t799;
    *(uint8_t*)0x7fff001fefbb = t800;
    *(uint8_t*)0x7fff001fefba = t801;
    *(uint8_t*)0x7fff001fefb9 = t802;
    *(uint64_t*)0x7fff001fefb8 = v12681;

    // 0x181695faf: mov qword ptr [rsi + 0x170], rdi
    *(uint8_t*)0x7fff001ff00f = t803;
    *(uint8_t*)0x7fff001ff00e = t804;
    *(uint8_t*)0x7fff001ff00d = t805;
    *(uint8_t*)0x7fff001ff00c = t806;
    *(uint8_t*)0x7fff001ff00b = t807;
    *(uint8_t*)0x7fff001ff00a = t808;
    *(uint8_t*)0x7fff001ff009 = t809;
    *(uint64_t*)0x7fff001ff008 = v12268;

    // 0x181695fde: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001ff037 = t810;
    *(uint8_t*)0x7fff001ff036 = t811;
    *(uint8_t*)0x7fff001ff035 = t812;
    *(uint8_t*)0x7fff001ff034 = t813;
    *(uint8_t*)0x7fff001ff033 = t814;
    *(uint8_t*)0x7fff001ff032 = t815;
    *(uint8_t*)0x7fff001ff031 = t816;
    *(uint64_t*)0x7fff001ff030 = v12751;

    // 0x1803c7374: call 0x180390039
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x80;
    *(uint8_t*)0x7fff001fee92 = 0x3c;
    *(uint8_t*)0x7fff001fee91 = 0x73;
    *(uint64_t*)0x7fff001fee90 = 0x1803c7379;
```
