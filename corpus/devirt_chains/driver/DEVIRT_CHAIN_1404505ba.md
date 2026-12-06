# Devirtualized pseudocode — chain driver_1404505ba

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404505ba` |
| seed | `0xa1c8ed10bb8dd66c` |
| insns_emulated | `2174` |
| expected_insns | `881` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1892 |
| raw mem_writes | 2985 |
| stmts after lifting | 4877 |
| constant-only writes before fold | 3020 |
| constant-only writes after fold  | 3020 |
| byte-stores coalesced | 292 |
| stmts killed by DCE | 2213 |
| CSE duplicate RHS avoided | 36 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef20
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v2923 + v2904)
    t2 = (v4889 ^ v4885)
    t3 = (v4891 * v4885)
    t4 = (v4902 >> 0x3c)
    t5 = (v4911 >> 0x20)
    t6 = (v4913 >> (zext<64>(extract<7:0>(v4904)) & 0x3f))
    t7 = (v4920 ^ v4898)
    t8 = (v4936 ^ v4934)
    t9 = (v4938 * v4934)
   t10 = (v4949 >> 0x3c)
   t11 = (v4958 >> 0x20)
   t12 = (v4960 >> (zext<64>(extract<7:0>(v4951)) & 0x3f))
   t13 = (v4927 * v4885)
   t14 = (v4967 ^ v4945)
   t15 = (v4978 * v4934)
   t16 = (v4991 ^ v4989)
   t17 = (v4993 * v4989)
   t18 = (v5004 >> 0x3c)
   t19 = (v5013 >> 0x20)
   t20 = (v5015 >> (zext<64>(extract<7:0>(v5006)) & 0x3f))
   t21 = (v5022 ^ v5000)
   t22 = (v5029 * v4989)
   t23 = (v5036 ^ v4974)
   t24 = (v5047 ^ v5040)
   t25 = (v5058 ^ v5056)
   t26 = (v5060 * v5056)
   t27 = (v5071 >> 0x3c)
   t28 = (v5080 >> 0x20)
   t29 = (v5082 >> (zext<64>(extract<7:0>(v5073)) & 0x3f))
   t30 = (v5089 ^ v5067)
   t31 = (v5096 * v5056)
   t32 = (v5103 ^ v4974)
   t33 = (v5114 ^ v5107)
   t34 = (v4985 ^ v4974)
   t35 = (v5156 + v5138)
   t36 = (v5116 | v5049)
   t37 = concat(0x0, ((v5178 == 1) ? 0x1 : 0x0))
   t38 = (v5184 ^ v5182)
   t39 = (v5186 * v5182)
   t40 = (v5197 >> 0x3c)
   t41 = (v5206 >> 0x20)
   t42 = (v5208 >> (zext<64>(extract<7:0>(v5199)) & 0x3f))
   t43 = (v5215 ^ v5193)
   t44 = (v5222 * v5182)
   t45 = (v5229 ^ v4974)
   t46 = concat(0x0, ((v5248 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v5254)
   t48 = (v5158 * v5262)
   t49 = (v5370 - v5333)
   t50 = (v5380 + v5333)
   t51 = (v5326 - v5384)
   t52 = (v5400 + v5392)
   t53 = (v5619 + v5384)
   t54 = (v5782 - v5789)
   t55 = (v5807 ^ v5805)
   t56 = (v5809 * v5805)
   t57 = (v5820 >> 0x3c)
   t58 = (v5829 >> 0x20)
   t59 = (v5831 >> (zext<64>(extract<7:0>(v5822)) & 0x3f))
   t60 = (v5845 + v5797)
   t61 = (v5838 ^ v5816)
   t62 = (v5855 * v5805)
   t63 = (v5868 ^ v5866)
   t64 = (v5870 * v5866)
   t65 = (v5881 >> 0x3c)
   t66 = (v5890 >> 0x20)
   t67 = (v5892 >> (zext<64>(extract<7:0>(v5883)) & 0x3f))
   t68 = (v5899 ^ v5877)
   t69 = (v5906 * v5866)
   t70 = (v5934 - v5932)
   t71 = (v5862 ^ v5913)
   t72 = concat(extract<63:8>(v5961), ((v5976 == 1) ? 0x1 : 0x0))
   t73 = (v6003 ^ v6001)
   t74 = (v6005 * v6001)
   t75 = (v6016 >> 0x3c)
   t76 = (v6025 >> 0x20)
   t77 = (v6027 >> (zext<64>(extract<7:0>(v6018)) & 0x3f))
   t78 = (v6034 ^ v6012)
   t79 = (v6056 * v6001)
   t80 = (v6063 ^ v5913)
   t81 = concat(extract<63:8>(v6012), ((v6082 == 1) ? 0x1 : 0x0))
   t82 = (v6088 ^ v6086)
   t83 = (v6090 * v6086)
   t84 = (v6101 >> 0x3c)
   t85 = (v6110 >> 0x20)
   t86 = (v6112 >> (zext<64>(extract<7:0>(v6103)) & 0x3f))
   t87 = (v6119 ^ v6097)
   t88 = (v6126 * v6086)
   t89 = (v6133 ^ v5913)
   t90 = concat(0x14027c2, ((v6152 == 1) ? 0x1 : 0x0))
   t91 = (v4887 ^ v6160)
   t92 = (v6162 * v6160)
   t93 = (v6173 >> 0x3c)
   t94 = (v6182 >> 0x20)
   t95 = (v6184 >> (zext<64>(extract<7:0>(v6175)) & 0x3f))
   t96 = (v6191 ^ v6169)
   t97 = (v6198 * v6160)
   t98 = (v6205 ^ v5913)
   t99 = (v6216 - v5789)
  t100 = (v6242 + v6234)
  t101 = (v5932 + v3811)
  t102 = (v6268 + v6260)
  t103 = zext<?>(v6278)
  t104 = concat(extract<63:8>(v6279), (((v6082 == 1) ? 0x1 : 0x0) & ((v5976 == 1) ? 0x1 : 0x0)))
  t105 = concat(extract<63:8>(v6279), ((((v6082 == 1) ? 0x1 : 0x0) & ((v5976 == 1) ? 0x1 : 0x0)) & ((v6152 == 1) ? 0x1 : 0x0)))
  t106 = zext<?>(v6296)
  t107 = (v6465 - v6403)
  t108 = (v6467 + v6475)
  t109 = (v6675 - v6667)
  t110 = (v6685 + v6677)
  t111 = (v6775 - v6777)
  t112 = concat(extract<63:8>(v6012), (((v6082 == 1) ? 0x1 : 0x0) & ((v6152 == 1) ? 0x1 : 0x0)))
  t113 = concat(extract<63:8>(v6012), ((((v6082 == 1) ? 0x1 : 0x0) & ((v6152 == 1) ? 0x1 : 0x0)) & ((v5976 == 1) ? 0x1 : 0x0)))
  t114 = zext<?>(v6897)
  t115 = zext<?>(v6900)
  t116 = (v7008 - v7004)
  t117 = (v6209 - v7091)
  t118 = (v7101 + v7093)
  t119 = (v7091 + v3811)
  t120 = (v7119 + v7111)
  t121 = (v7154 * v7156)
  t122 = (v7162 * v7156)
  t123 = (v7168 + v7164)
  t124 = (v7164 - v7178)
  t125 = (v7190 + v7182)
  t126 = (v7212 + v7204)
  t127 = (v7234 + v7226)
  t128 = (v7158 + v3889)
  t129 = (v7248 + v7178)
  t130 = (v7288 + v7280)
  t131 = (v7290 + v6312)
  t132 = (v9282 ^ v9280)
  t133 = (v9286 * v9280)
  t134 = (v9297 >> 0x3c)
  t135 = (v9306 >> 0x20)
  t136 = (v9308 >> (zext<64>(extract<7:0>(v9299)) & 0x3f))
  t137 = (v9324 ^ v9322)
  t138 = (v9326 * v9322)
  t139 = (v9337 >> 0x3c)
  t140 = (v9357 >> 0x20)
  t141 = (v9359 >> (zext<64>(extract<7:0>(v9339)) & 0x3f))
  t142 = (v9315 ^ v9293)
  t143 = (v9373 * v9280)
  t144 = (v9366 ^ v9333)
  t145 = (v9384 * v9322)
  t146 = (v9391 ^ v9380)
  t147 = (v9402 ^ v9395)
  t148 = (v9424 ^ v9411)
  t149 = (v9426 * v9411)
  t150 = (v9437 >> 0x3c)
  t151 = (v9446 >> 0x20)
  t152 = (v9448 >> (zext<64>(extract<7:0>(v9439)) & 0x3f))
  t153 = (v9455 ^ v9433)
  t154 = (v9462 * v9411)
  t155 = (v9469 ^ v9380)
  t156 = (v9491 ^ v9473)
  t157 = (v9502 ^ v9500)
  t158 = (v9504 * v9500)
  t159 = (v9515 >> 0x3c)
  t160 = (v9524 >> 0x20)
  t161 = (v9526 >> (zext<64>(extract<7:0>(v9517)) & 0x3f))
  t162 = (v9493 | v9404)
  t163 = (v9533 ^ v9511)
  t164 = (v9547 * v9500)
  t165 = (v9554 ^ v9380)
  t166 = (v9565 ^ v9558)
  t167 = (v9567 | v9540)
  t168 = concat(0x0, ((v9600 == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v9791)
  t170 = (v9978 | v9960)
  t171 = (v10003 * v9985)
  t172 = (v10009 + v10005)
  t173 = (v10023 + v7368)
  t174 = (v10011 * v7384)
  t175 = zext<?>(v10437)
  t176 = zext<?>(v10446)
  t177 = zext<?>(v10461)
  t178 = zext<?>(v10470)
  t179 = (v11098 ^ v11094)
  t180 = (v11100 * v11094)
  t181 = (v11111 >> 0x3c)
  t182 = (v11120 >> 0x20)
  t183 = (v11122 >> (zext<64>(extract<7:0>(v11113)) & 0x3f))
  t184 = (v11129 ^ v11107)
  t185 = (v11154 * v11094)
  t186 = (v11167 ^ v11165)
  t187 = (v11169 * v11165)
  t188 = (v11180 >> 0x3c)
  t189 = (v11189 >> 0x20)
  t190 = (v11191 >> (zext<64>(extract<7:0>(v11182)) & 0x3f))
  t191 = (v11198 ^ v11176)
  t192 = (v11205 * v11165)
  t193 = (v11212 ^ v11161)
  t194 = (v11223 ^ v11216)
  t195 = (v11234 ^ v11232)
  t196 = (v11236 * v11232)
  t197 = (v11247 >> 0x3c)
  t198 = (v11256 >> 0x20)
  t199 = (v11258 >> (zext<64>(extract<7:0>(v11249)) & 0x3f))
  t200 = (v11265 ^ v11243)
  t201 = (v11272 * v11232)
  t202 = (v11279 ^ v11161)
  t203 = (v11292 ^ v11290)
  t204 = (v11294 * v11290)
  t205 = (v11305 >> 0x3c)
  t206 = (v11314 >> 0x20)
  t207 = (v11316 >> (zext<64>(extract<7:0>(v11307)) & 0x3f))
  t208 = (v11330 ^ v11283)
  t209 = (v11332 | v11225)
  t210 = (v11323 ^ v11301)
  t211 = (v11346 * v11290)
  t212 = (v11353 ^ v11161)
  t213 = (v11364 ^ v11357)
  t214 = (v11366 | v11339)
  t215 = concat(0x0, ((v11443 == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v11449)
  t217 = (v11472 ^ v11470)
  t218 = (v11474 * v11470)
  t219 = (v11485 >> 0x3c)
  t220 = (v11494 >> 0x20)
  t221 = (v11496 >> (zext<64>(extract<7:0>(v11487)) & 0x3f))
  t222 = (v11503 ^ v11481)
  t223 = (v11510 * v11470)
  t224 = (v11517 ^ v11161)
  t225 = (v11547 - v11539)
  t226 = (v11557 + v11549)
  t227 = (v11559 * v11457)
  t228 = (v11573 ^ v11571)
  t229 = (v11575 * v11571)
  t230 = (v11586 >> 0x3c)
  t231 = (v11595 >> 0x20)
  t232 = (v11597 >> (zext<64>(extract<7:0>(v11588)) & 0x3f))
  t233 = (v11567 + v11539)
  t234 = (v11604 ^ v11582)
  t235 = (v11619 * v11571)
  t236 = (v11626 ^ v9380)
  t237 = (v11670 - v11611)
  t238 = (v11684 - v11611)
  t239 = (v11686 - v11680)
  t240 = (v11742 + v11694)
  t241 = (v11744 * v11781)
  t242 = (v11680 + v11783)
  t243 = (v11787 + v11611)
  t244 = (v11797 - v11611)
  t245 = (v11799 - v11680)
  t246 = (v11807 - v11783)
  t247 = (v11823 - v11789)
  t248 = (v11815 - v11833)
  t249 = (v11845 + v11837)
  t250 = (v11789 + v10063)
  t251 = (v11855 + v11833)
  t252 = (v11863 + v11875)
  t253 = zext<?>(v11908)
  t254 = zext<?>(v11911)
  t255 = zext<?>(v11921)
  t256 = zext<?>(v11924)
  t257 = zext<?>(v11932)
  t258 = zext<?>(v11941)
  t259 = zext<?>(v11950)
  t260 = zext<?>(v11958)
  t261 = zext<?>(v11967)
  t262 = zext<?>(v11970)
  t263 = zext<?>(v11979)
  t264 = (v11987 >> 0x19)
  t265 = zext<?>(v11996)
  t266 = zext<?>(v11999)
  t267 = (v12007 >> 0x18)
  t268 = zext<?>(v12016)
  t269 = concat(0x0, (((~(v12033) & ~(v12037)) == 1) ? 0x1 : 0x0))
  t270 = zext<?>(v12057)
  t271 = zext<?>(v12060)
  t272 = zext<?>(v12071)
  t273 = zext<?>(v12080)
  t274 = (v12081 << 0x19)
  t275 = (v11980 | v12091)
  t276 = zext<?>(v12105)
  t277 = zext<?>(v12113)
  t278 = (v12121 >> 0x32)
  t279 = (v12130 >> 0x31)
  t280 = zext<?>(v12139)
  t281 = zext<?>(v12154)
  t282 = concat(0x0, ((v12160 == 1) ? 0x1 : 0x0))
  t283 = zext<?>(v12164)
  t284 = concat(0x0, (((~(v12181) & ~(v12185)) == 1) ? 0x1 : 0x0))
  t285 = zext<?>(v12212)
  t286 = zext<?>(v12220)
  t287 = concat(extract<63:16>(v12123), (extract<15:0>(v12123) + zext<?>(v12230)))
  t288 = zext<?>(v12244)
  t289 = (v12253 & v12098)
  t290 = zext<?>(v12262)
  t291 = (v12263 << 0x32)
  t292 = (v12255 | v12271)
  t293 = zext<?>(v12300)
  t294 = zext<?>(v12303)
  t295 = zext<?>(v12311)
  t296 = zext<?>(v12320)
  t297 = zext<?>(v12325)
  t298 = (v12334 >> 0x19)
  t299 = zext<?>(v12343)
  t300 = (v12351 | v11421)
  t301 = (v12371 | v11781)
  t302 = (v12373 | v12353)
  t303 = (v12405 - v12285)
  t304 = (v12407 * v12387)
  t305 = zext<?>(v12432)
  t306 = zext<?>(v12435)
  t307 = zext<?>(v12443)
  t308 = zext<?>(v12451)
  t309 = (v12459 >> 0x1a)
  t310 = (v12468 >> 0x1a)
  t311 = zext<?>(v12477)
  t312 = zext<?>(v12480)
  t313 = concat(0x0, (((~(v12497) & ~(v12501)) == 1) ? 0x1 : 0x0))
  t314 = concat(0x0, (((~(v12514) & ~(v12518)) == 1) ? 0x1 : 0x0))
  t315 = zext<?>(v12522)
  t316 = zext<?>(v12533)
  t317 = zext<?>(v12541)
  t318 = zext<?>(v12550)
  t319 = zext<?>(v12559)
  t320 = (v12551 << 0x1a)
  t321 = (v12452 | v12567)
  t322 = (v12298 >> 0x33)
  t323 = (v11906 >> 0x33)
  t324 = zext<?>(v12599)
  t325 = (v12581 >> 0x34)
  t326 = (v12590 >> 0x34)
  t327 = concat(0x0, (((~(v12630) & ~(v12634)) == 1) ? 0x1 : 0x0))
  t328 = zext<?>(v12655)
  t329 = concat(0x0, ((v12676 == 1) ? 0x1 : 0x0))
  t330 = zext<?>(v12680)
  t331 = zext<?>(v12688)
  t332 = concat(0x0, (((~(v12705) & ~(v12709)) == 1) ? 0x1 : 0x0))
  t333 = zext<?>(v12713)
  t334 = zext<?>(v12722)
  t335 = concat(0x0, ((v12743 == 1) ? 0x1 : 0x0))
  t336 = zext<?>(v12747)
  t337 = zext<?>(v12755)
  t338 = zext<?>(v12763)
  t339 = zext<?>(v12772)
  t340 = zext<?>(v12781)
  t341 = zext<?>(v12790)
  t342 = (v12799 & v12574)
  t343 = (v12791 << 0x34)
  t344 = (v12801 - v12815)
  t345 = (v12817 + v12808)
  t346 = (v12815 + v12833)
  t347 = (v12825 - v12833)
  t348 = (v12853 + v12835)
  t349 = (v12963 * v12387)
  t350 = (v13024 - v13016)
  t351 = (v13034 + v13026)
  t352 = (v13036 * v13044)
  t353 = (v13052 - v13046)
  t354 = (v13085 - v13016)
  t355 = (v13087 - v13046)
  t356 = (v13095 - v13070)
  t357 = (v13111 + v13103)
  t358 = (v13145 | v13044)
  t359 = (v13171 * v13152)
  t360 = (v13154 | v12851)
  t361 = (v13190 - v12975)
  t362 = (v12851 | v13221)
  t363 = (v13121 * v13221)
  t364 = (v13161 - v13179)
  t365 = (v13253 + v13245)
  t366 = (v13245 - v13263)
  t367 = (v13275 + v13267)
  t368 = (v13277 + 0x4bf91)
  t369 = (v13285 * v13221)
  t370 = (v13308 | v13183)
  t371 = (v13346 * v13317)
  t372 = (v13338 + v13348)
  t373 = (v13401 * v13317)
  t374 = (v13409 + v13392)
  t375 = (v13446 * v13436)
  t376 = (v13434 + v13453)
  t377 = (v13467 - v13457)
  t378 = (v13436 - v13465)
  t379 = (v13457 + v13477)
  t380 = (v13481 - v13477)
  t381 = (v13497 * v13223)
  t382 = (v13505 + v13489)
  t383 = (v13528 + v10029)
  t384 = (v13530 * v9985)
  t385 = (v13550 + v13538)
  t386 = (v13590 + v12971)
  t387 = (v13606 + v13598)
  t388 = (v13608 + v13206)
  t389 = (v13639 - v13046)
  t390 = (v13647 - v13655)
  t391 = (v13657 - v13665)
  t392 = (v13677 + v13675)
  t393 = (v13687 + v13046)
  t394 = (v13695 + v13655)
  t395 = (v13703 + v13665)
  t396 = (v13719 + v13711)
  t397 = (v13267 - v13760)
  t398 = (v13770 + v13762)
  t399 = (v13762 - v13780)
  t400 = (v13792 + v13784)
  t401 = (v13814 + v13179)
  t402 = (v13822 + v13263)
  t403 = (v13830 + v13760)
  t404 = (v13838 + v13780)
  t405 = (v13862 + v13854)
  t406 = (v13864 + v11885)
  t407 = (v14058 * v14056)
  t408 = (v14064 >> 0x20)
  t409 = (v14073 >> 0x3c)
  t410 = (v14082 >> (zext<64>(extract<7:0>(v14075)) & 0x3f))
  t411 = (v14084 ^ v14060)
  t412 = (v14099 * v14056)
  t413 = (v14106 ^ v14054)
  t414 = (v14066 >> (zext<64>(extract<7:0>(v14075)) & 0x3f))
  t415 = (v14117 ^ v14060)
  t416 = (v14124 * v14056)
  t417 = (v14131 ^ v14054)
  t418 = (v14142 * v14135)
  t419 = (v14148 ^ v14144)
  t420 = (v14174 * v14110)
  t421 = -(v14176)
  t422 = (v14207 * v14135)
  t423 = (v14213 ^ v14209)
  t424 = (v14222 * v14110)
  t425 = -(v14224)
  t426 = (v14150 + v13964)
  t427 = (v14259 * v14135)
  t428 = (v14265 ^ v14261)
  t429 = concat(extract<63:8>(v14274), 0x0)
  t430 = concat(extract<63:8>(v14274), 0x8)
  t431 = extract<63:56>(v2048)
  t432 = extract<55:48>(v2048)
  t433 = extract<47:40>(v2048)
  t434 = extract<39:32>(v2048)
  t435 = extract<31:24>(v2048)
  t436 = extract<23:16>(v2048)
  t437 = extract<15:8>(v2048)
  t438 = extract<63:56>(v2050)
  t439 = extract<55:48>(v2050)
  t440 = extract<47:40>(v2050)
  t441 = extract<39:32>(v2050)
  t442 = extract<31:24>(v2050)
  t443 = extract<23:16>(v2050)
  t444 = extract<15:8>(v2050)
  t445 = extract<63:56>(v2054)
  t446 = extract<55:48>(v2054)
  t447 = extract<47:40>(v2054)
  t448 = extract<39:32>(v2054)
  t449 = extract<31:24>(v2054)
  t450 = extract<23:16>(v2054)
  t451 = extract<15:8>(v2054)
  t452 = extract<63:56>(v2058)
  t453 = extract<55:48>(v2058)
  t454 = extract<47:40>(v2058)
  t455 = extract<39:32>(v2058)
  t456 = extract<31:24>(v2058)
  t457 = extract<23:16>(v2058)
  t458 = extract<15:8>(v2058)
  t459 = extract<63:56>(v2056)
  t460 = extract<55:48>(v2056)
  t461 = extract<47:40>(v2056)
  t462 = extract<39:32>(v2056)
  t463 = extract<31:24>(v2056)
  t464 = extract<23:16>(v2056)
  t465 = extract<15:8>(v2056)
  t466 = extract<63:56>(v2051)
  t467 = extract<55:48>(v2051)
  t468 = extract<47:40>(v2051)
  t469 = extract<39:32>(v2051)
  t470 = extract<31:24>(v2051)
  t471 = extract<23:16>(v2051)
  t472 = extract<15:8>(v2051)
  t473 = extract<63:56>(v2053)
  t474 = extract<55:48>(v2053)
  t475 = extract<47:40>(v2053)
  t476 = extract<39:32>(v2053)
  t477 = extract<31:24>(v2053)
  t478 = extract<23:16>(v2053)
  t479 = extract<15:8>(v2053)
  t480 = extract<63:56>(v2055)
  t481 = extract<55:48>(v2055)
  t482 = extract<47:40>(v2055)
  t483 = extract<39:32>(v2055)
  t484 = extract<31:24>(v2055)
  t485 = extract<23:16>(v2055)
  t486 = extract<15:8>(v2055)
  t487 = extract<63:56>(v2057)
  t488 = extract<55:48>(v2057)
  t489 = extract<47:40>(v2057)
  t490 = extract<39:32>(v2057)
  t491 = extract<31:24>(v2057)
  t492 = extract<23:16>(v2057)
  t493 = extract<15:8>(v2057)
  t494 = extract<63:56>(v2403)
  t495 = extract<55:48>(v2403)
  t496 = extract<47:40>(v2403)
  t497 = extract<39:32>(v2403)
  t498 = extract<31:24>(v2403)
  t499 = extract<23:16>(v2403)
  t500 = extract<15:8>(v2403)
  t501 = extract<63:56>(v2059)
  t502 = extract<55:48>(v2059)
  t503 = extract<47:40>(v2059)
  t504 = extract<39:32>(v2059)
  t505 = extract<31:24>(v2059)
  t506 = extract<23:16>(v2059)
  t507 = extract<15:8>(v2059)
  t508 = extract<63:56>(v2049)
  t509 = extract<55:48>(v2049)
  t510 = extract<47:40>(v2049)
  t511 = extract<39:32>(v2049)
  t512 = extract<31:24>(v2049)
  t513 = extract<23:16>(v2049)
  t514 = extract<15:8>(v2049)
  t515 = extract<63:56>(v2925)
  t516 = extract<55:48>(v2925)
  t517 = extract<47:40>(v2925)
  t518 = extract<39:32>(v2925)
  t519 = extract<31:24>(v2925)
  t520 = extract<23:16>(v2925)
  t521 = extract<15:8>(v2925)
  t522 = extract<63:56>(v3824)
  t523 = extract<55:48>(v3824)
  t524 = extract<47:40>(v3824)
  t525 = extract<39:32>(v3824)
  t526 = extract<31:24>(v3824)
  t527 = extract<23:16>(v3824)
  t528 = extract<15:8>(v3824)
  t529 = extract<63:56>(v3837)
  t530 = extract<55:48>(v3837)
  t531 = extract<47:40>(v3837)
  t532 = extract<39:32>(v3837)
  t533 = extract<31:24>(v3837)
  t534 = extract<23:16>(v3837)
  t535 = extract<15:8>(v3837)
  t536 = extract<63:56>(v3863)
  t537 = extract<55:48>(v3863)
  t538 = extract<47:40>(v3863)
  t539 = extract<39:32>(v3863)
  t540 = extract<31:24>(v3863)
  t541 = extract<23:16>(v3863)
  t542 = extract<15:8>(v3863)
  t543 = extract<63:56>(v3876)
  t544 = extract<55:48>(v3876)
  t545 = extract<47:40>(v3876)
  t546 = extract<39:32>(v3876)
  t547 = extract<31:24>(v3876)
  t548 = extract<23:16>(v3876)
  t549 = extract<15:8>(v3876)
  t550 = extract<63:56>(v3891)
  t551 = extract<55:48>(v3891)
  t552 = extract<47:40>(v3891)
  t553 = extract<39:32>(v3891)
  t554 = extract<31:24>(v3891)
  t555 = extract<23:16>(v3891)
  t556 = extract<15:8>(v3891)
  t557 = extract<63:56>(v3906)
  t558 = extract<55:48>(v3906)
  t559 = extract<47:40>(v3906)
  t560 = extract<39:32>(v3906)
  t561 = extract<31:24>(v3906)
  t562 = extract<23:16>(v3906)
  t563 = extract<15:8>(v3906)
  t564 = extract<63:56>(v3904)
  t565 = extract<55:48>(v3904)
  t566 = extract<47:40>(v3904)
  t567 = extract<39:32>(v3904)
  t568 = extract<31:24>(v3904)
  t569 = extract<23:16>(v3904)
  t570 = extract<15:8>(v3904)
  t571 = extract<63:56>(v4472)
  t572 = extract<55:48>(v4472)
  t573 = extract<47:40>(v4472)
  t574 = extract<39:32>(v4472)
  t575 = extract<31:24>(v4472)
  t576 = extract<23:16>(v4472)
  t577 = extract<15:8>(v4472)
  t578 = extract<63:56>(v5138)
  t579 = extract<55:48>(v5138)
  t580 = extract<47:40>(v5138)
  t581 = extract<39:32>(v5138)
  t582 = extract<31:24>(v5138)
  t583 = extract<23:16>(v5138)
  t584 = extract<15:8>(v5138)
  t585 = (v5233 - v5240)
  t586 = (extract<31:0>(v5252) & extract<31:0>(v5180))
  t587 = extract<63:56>(v5255)
  t588 = extract<55:48>(v5255)
  t589 = extract<47:40>(v5255)
  t590 = extract<39:32>(v5255)
  t591 = extract<31:24>(v5254)
  t592 = extract<23:16>(v5254)
  t593 = extract<15:8>(v5254)
  t594 = (v5961 - v5968)
  t595 = (v6067 - v6074)
  t596 = (v6137 - v6144)
  t597 = extract<31:0>(v6084)
  t598 = ((((v6082 == 1) ? 0x1 : 0x0) & ((v5976 == 1) ? 0x1 : 0x0)) & ((v6152 == 1) ? 0x1 : 0x0))
  t599 = zext<?>(v6295)
  t600 = extract<63:56>(v6312)
  t601 = extract<55:48>(v6312)
  t602 = extract<47:40>(v6312)
  t603 = extract<39:32>(v6312)
  t604 = extract<31:24>(v6312)
  t605 = extract<23:16>(v6312)
  t606 = extract<15:8>(v6312)
  t607 = extract<63:56>(v6601)
  t608 = extract<55:48>(v6601)
  t609 = extract<47:40>(v6601)
  t610 = extract<39:32>(v6601)
  t611 = extract<31:24>(v6601)
  t612 = extract<23:16>(v6601)
  t613 = extract<15:8>(v6601)
  t614 = extract<63:56>(v6791)
  t615 = extract<55:48>(v6791)
  t616 = extract<47:40>(v6791)
  t617 = extract<39:32>(v6791)
  t618 = extract<31:24>(v6791)
  t619 = extract<23:16>(v6791)
  t620 = extract<15:8>(v6791)
  t621 = extract<63:56>(v6509)
  t622 = extract<55:48>(v6509)
  t623 = extract<47:40>(v6509)
  t624 = extract<39:32>(v6509)
  t625 = extract<31:24>(v6509)
  t626 = extract<23:16>(v6509)
  t627 = extract<15:8>(v6509)
  t628 = ((((v6082 == 1) ? 0x1 : 0x0) & ((v6152 == 1) ? 0x1 : 0x0)) & ((v5976 == 1) ? 0x1 : 0x0))
  t629 = zext<?>(v6896)
  t630 = (v6897 | 0x138b618b)
  t631 = extract<63:56>(v7135)
  t632 = extract<55:48>(v7135)
  t633 = extract<47:40>(v7135)
  t634 = extract<39:32>(v7135)
  t635 = extract<31:24>(v7135)
  t636 = extract<23:16>(v7135)
  t637 = extract<15:8>(v7135)
  t638 = extract<63:56>(v7344)
  t639 = extract<55:48>(v7344)
  t640 = extract<47:40>(v7344)
  t641 = extract<39:32>(v7344)
  t642 = extract<31:24>(v7344)
  t643 = extract<23:16>(v7344)
  t644 = extract<15:8>(v7344)
  t645 = extract<63:56>(v7352)
  t646 = extract<55:48>(v7352)
  t647 = extract<47:40>(v7352)
  t648 = extract<39:32>(v7352)
  t649 = extract<31:24>(v7352)
  t650 = extract<23:16>(v7352)
  t651 = extract<15:8>(v7352)
  t652 = extract<63:56>(v7382)
  t653 = extract<55:48>(v7382)
  t654 = extract<47:40>(v7382)
  t655 = extract<39:32>(v7382)
  t656 = extract<31:24>(v7382)
  t657 = extract<23:16>(v7382)
  t658 = extract<15:8>(v7382)
  t659 = extract<63:56>(v7366)
  t660 = extract<55:48>(v7366)
  t661 = extract<47:40>(v7366)
  t662 = extract<39:32>(v7366)
  t663 = extract<31:24>(v7366)
  t664 = extract<23:16>(v7366)
  t665 = extract<15:8>(v7366)
  t666 = extract<63:56>(v7368)
  t667 = extract<55:48>(v7368)
  t668 = extract<47:40>(v7368)
  t669 = extract<39:32>(v7368)
  t670 = extract<31:24>(v7368)
  t671 = extract<23:16>(v7368)
  t672 = extract<15:8>(v7368)
  t673 = extract<63:56>(v7374)
  t674 = extract<55:48>(v7374)
  t675 = extract<47:40>(v7374)
  t676 = extract<39:32>(v7374)
  t677 = extract<31:24>(v7374)
  t678 = extract<23:16>(v7374)
  t679 = extract<15:8>(v7374)
  t680 = extract<63:56>(v8132)
  t681 = extract<55:48>(v8132)
  t682 = extract<47:40>(v8132)
  t683 = extract<39:32>(v8132)
  t684 = extract<31:24>(v8132)
  t685 = extract<23:16>(v8132)
  t686 = extract<15:8>(v8132)
  t687 = extract<63:56>(v7384)
  t688 = extract<55:48>(v7384)
  t689 = extract<47:40>(v7384)
  t690 = extract<39:32>(v7384)
  t691 = extract<31:24>(v7384)
  t692 = extract<23:16>(v7384)
  t693 = extract<15:8>(v7384)
  t694 = extract<63:56>(v9284)
  t695 = extract<55:48>(v9284)
  t696 = extract<47:40>(v9284)
  t697 = extract<39:32>(v9284)
  t698 = extract<31:24>(v9284)
  t699 = extract<23:16>(v9284)
  t700 = extract<15:8>(v9284)
  t701 = extract<63:56>(v9380)
  t702 = extract<55:48>(v9380)
  t703 = extract<47:40>(v9380)
  t704 = extract<39:32>(v9380)
  t705 = extract<31:24>(v9380)
  t706 = extract<23:16>(v9380)
  t707 = extract<15:8>(v9380)
  t708 = (extract<31:0>(v9602) & 0x1)
  t709 = extract<63:56>(v9792)
  t710 = extract<55:48>(v9792)
  t711 = extract<47:40>(v9792)
  t712 = extract<39:32>(v9792)
  t713 = extract<31:24>(v9791)
  t714 = extract<23:16>(v9791)
  t715 = extract<15:8>(v9791)
  t716 = extract<63:56>(v9985)
  t717 = extract<55:48>(v9985)
  t718 = extract<47:40>(v9985)
  t719 = extract<39:32>(v9985)
  t720 = extract<31:24>(v9985)
  t721 = extract<23:16>(v9985)
  t722 = extract<15:8>(v9985)
  t723 = extract<63:56>(v10029)
  t724 = extract<55:48>(v10029)
  t725 = extract<47:40>(v10029)
  t726 = extract<39:32>(v10029)
  t727 = extract<31:24>(v10029)
  t728 = extract<23:16>(v10029)
  t729 = extract<15:8>(v10029)
  t730 = extract<63:56>(v10048)
  t731 = extract<55:48>(v10048)
  t732 = extract<47:40>(v10048)
  t733 = extract<39:32>(v10048)
  t734 = extract<31:24>(v10048)
  t735 = extract<23:16>(v10048)
  t736 = extract<15:8>(v10048)
  t737 = extract<63:56>(v10115)
  t738 = extract<55:48>(v10115)
  t739 = extract<47:40>(v10115)
  t740 = extract<39:32>(v10115)
  t741 = extract<31:24>(v10115)
  t742 = extract<23:16>(v10115)
  t743 = extract<15:8>(v10115)
  t744 = extract<63:56>(v10141)
  t745 = extract<55:48>(v10141)
  t746 = extract<47:40>(v10141)
  t747 = extract<39:32>(v10141)
  t748 = extract<31:24>(v10141)
  t749 = extract<23:16>(v10141)
  t750 = extract<15:8>(v10141)
  t751 = (extract<31:0>(v10435) - 0xec73602c)
  t752 = (v10437 + 0xffa10999)
  t753 = (0xec73602c + v10446)
  t754 = (v10461 + 0x5ef667)
  t755 = extract<31:24>(v10470)
  t756 = extract<23:16>(v10470)
  t757 = extract<15:8>(v10470)
  t758 = (extract<31:0>(v11447) & 0x1)
  t759 = extract<63:56>(v11450)
  t760 = extract<55:48>(v11450)
  t761 = extract<47:40>(v11450)
  t762 = extract<39:32>(v11450)
  t763 = extract<31:24>(v11449)
  t764 = extract<23:16>(v11449)
  t765 = extract<15:8>(v11449)
  t766 = extract<63:56>(v11521)
  t767 = extract<55:48>(v11521)
  t768 = extract<47:40>(v11521)
  t769 = extract<39:32>(v11521)
  t770 = extract<31:24>(v11521)
  t771 = extract<23:16>(v11521)
  t772 = extract<15:8>(v11521)
  t773 = extract<63:56>(v11630)
  t774 = extract<55:48>(v11630)
  t775 = extract<47:40>(v11630)
  t776 = extract<39:32>(v11630)
  t777 = extract<31:24>(v11630)
  t778 = extract<23:16>(v11630)
  t779 = extract<15:8>(v11630)
  t780 = extract<63:56>(v11885)
  t781 = extract<55:48>(v11885)
  t782 = extract<47:40>(v11885)
  t783 = extract<39:32>(v11885)
  t784 = extract<31:24>(v11885)
  t785 = extract<23:16>(v11885)
  t786 = extract<15:8>(v11885)
  t787 = extract<31:0>(v11906)
  t788 = (v11908 & 0x1ffffff)
  t789 = (v11921 & 0x4c9df9)
  t790 = (v11924 + v11924)
  t791 = (0x4c9df9 + extract<31:0>(v11906))
  t792 = (v11941 & 0x1ffffff)
  t793 = -(v11932)
  t794 = extract<31:0>((v11096 + v11959))
  t795 = (v11967 + 0x4c9df9)
  t796 = (v11970 & 0x1ffffff)
  t797 = extract<31:0>(v11989)
  t798 = (v11996 & 0x1ffffff)
  t799 = (extract<31:0>(v12009) & 0x5b5152)
  t800 = (v11979 - v11950)
  t801 = (v11950 - v11911)
  t802 = ((v12057 + 0x2da8a9) + zext<?>(v12043))
  t803 = (v12060 - v12016)
  t804 = (v12071 - extract<31:0>(v12039))
  t805 = (v12080 & 0x1ffffff)
  t806 = (v12060 & 0x1ffffff)
  t807 = (extract<31:0>(v12132) & 0xba4)
  t808 = (v12016 | extract<31:0>(v12039))
  t809 = (extract<31:0>(v12162) & extract<31:0>(v12039))
  t810 = (v12105 - v12113)
  t811 = (extract<31:0>(v12189) | v12164)
  t812 = (v12212 | v12139)
  t813 = (v12113 - v11999)
  t814 = (extract<31:0>(v12236) - v12220)
  t815 = (v12244 + 0x25d2)
  t816 = extract<63:56>(v12278)
  t817 = extract<55:48>(v12278)
  t818 = extract<47:40>(v12278)
  t819 = extract<39:32>(v12278)
  t820 = extract<31:24>(v12278)
  t821 = extract<23:16>(v12278)
  t822 = extract<15:8>(v12278)
  t823 = extract<31:0>(v12298)
  t824 = (v12300 & extract<31:0>(v11906))
  t825 = (v12303 + v12303)
  t826 = extract<31:0>((v12298 + v11906))
  t827 = (v12320 - v12311)
  t828 = (extract<31:0>(v12336) & extract<31:0>(v11989))
  t829 = extract<63:56>(v12353)
  t830 = extract<55:48>(v12353)
  t831 = extract<47:40>(v12353)
  t832 = extract<39:32>(v12353)
  t833 = extract<31:24>(v12353)
  t834 = extract<23:16>(v12353)
  t835 = extract<15:8>(v12353)
  t836 = extract<63:56>(v12387)
  t837 = extract<55:48>(v12387)
  t838 = extract<47:40>(v12387)
  t839 = extract<39:32>(v12387)
  t840 = extract<31:24>(v12387)
  t841 = extract<23:16>(v12387)
  t842 = extract<15:8>(v12387)
  t843 = extract<63:56>(v12415)
  t844 = extract<55:48>(v12415)
  t845 = extract<47:40>(v12415)
  t846 = extract<39:32>(v12415)
  t847 = extract<31:24>(v12415)
  t848 = extract<23:16>(v12415)
  t849 = extract<15:8>(v12415)
  t850 = (v12432 & 0x3ffffff)
  t851 = (v12320 & 0x3ffffff)
  t852 = (v12325 & 0x3ffffff)
  t853 = extract<31:0>((v12470 + v12461))
  t854 = (extract<31:0>(v12461) & 0x3ffffff)
  t855 = (v12435 - v12443)
  t856 = (v12451 - v12443)
  t857 = (v12477 + extract<31:0>(v12503))
  t858 = (v12522 & 0x3ffffff)
  t859 = (v12522 - v12343)
  t860 = (v12541 - extract<31:0>(v12520))
  t861 = (0x3ffffff & v12550)
  t862 = (extract<31:0>(v12583) & extract<31:0>(v12592))
  t863 = (v12480 - v12533)
  t864 = (extract<31:0>(v12470) + extract<31:0>(v12503))
  t865 = (v12655 & 0x3ffffff)
  t866 = (extract<31:0>(v12678) & extract<31:0>(v12503))
  t867 = (v12680 | extract<31:0>(v12636))
  t868 = (v12559 - v12533)
  t869 = (v12343 + extract<31:0>(v12520))
  t870 = -(v12713)
  t871 = (v12722 & 0x3ffffff)
  t872 = (extract<31:0>(v12745) & extract<31:0>(v12520))
  t873 = (v12747 | extract<31:0>(v12711))
  t874 = (v12755 + v12599)
  t875 = (extract<31:0>(v12614) + extract<31:0>(v12607))
  t876 = (v12772 + v12688)
  t877 = (v12781 - v12763)
  t878 = extract<63:56>(v12867)
  t879 = extract<55:48>(v12867)
  t880 = extract<47:40>(v12867)
  t881 = extract<39:32>(v12867)
  t882 = extract<31:24>(v12867)
  t883 = extract<23:16>(v12867)
  t884 = extract<15:8>(v12867)
  t885 = extract<63:56>(v12857)
  t886 = extract<55:48>(v12857)
  t887 = extract<47:40>(v12857)
  t888 = extract<39:32>(v12857)
  t889 = extract<31:24>(v12857)
  t890 = extract<23:16>(v12857)
  t891 = extract<15:8>(v12857)
  t892 = extract<63:56>(v12971)
  t893 = extract<55:48>(v12971)
  t894 = extract<47:40>(v12971)
  t895 = extract<39:32>(v12971)
  t896 = extract<31:24>(v12971)
  t897 = extract<23:16>(v12971)
  t898 = extract<15:8>(v12971)
  t899 = extract<63:56>(v13070)
  t900 = extract<55:48>(v13070)
  t901 = extract<47:40>(v13070)
  t902 = extract<39:32>(v13070)
  t903 = extract<31:24>(v13070)
  t904 = extract<23:16>(v13070)
  t905 = extract<15:8>(v13070)
  t906 = extract<63:56>(v13206)
  t907 = extract<55:48>(v13206)
  t908 = extract<47:40>(v13206)
  t909 = extract<39:32>(v13206)
  t910 = extract<31:24>(v13206)
  t911 = extract<23:16>(v13206)
  t912 = extract<15:8>(v13206)
  t913 = extract<63:56>(v13230)
  t914 = extract<55:48>(v13230)
  t915 = extract<47:40>(v13230)
  t916 = extract<39:32>(v13230)
  t917 = extract<31:24>(v13230)
  t918 = extract<23:16>(v13230)
  t919 = extract<15:8>(v13230)
  t920 = extract<63:56>(v13293)
  t921 = extract<55:48>(v13293)
  t922 = extract<47:40>(v13293)
  t923 = extract<39:32>(v13293)
  t924 = extract<31:24>(v13293)
  t925 = extract<23:16>(v13293)
  t926 = extract<15:8>(v13293)
  t927 = extract<63:56>(v13352)
  t928 = extract<55:48>(v13352)
  t929 = extract<47:40>(v13352)
  t930 = extract<39:32>(v13352)
  t931 = extract<31:24>(v13352)
  t932 = extract<23:16>(v13352)
  t933 = extract<15:8>(v13352)
  t934 = extract<63:56>(v13413)
  t935 = extract<55:48>(v13413)
  t936 = extract<47:40>(v13413)
  t937 = extract<39:32>(v13413)
  t938 = extract<31:24>(v13413)
  t939 = extract<23:16>(v13413)
  t940 = extract<15:8>(v13413)
  t941 = extract<63:56>(v13509)
  t942 = extract<55:48>(v13509)
  t943 = extract<47:40>(v13509)
  t944 = extract<39:32>(v13509)
  t945 = extract<31:24>(v13509)
  t946 = extract<23:16>(v13509)
  t947 = extract<15:8>(v13509)
  t948 = extract<63:56>(v13558)
  t949 = extract<55:48>(v13558)
  t950 = extract<47:40>(v13558)
  t951 = extract<39:32>(v13558)
  t952 = extract<31:24>(v13558)
  t953 = extract<23:16>(v13558)
  t954 = extract<15:8>(v13558)
  t955 = extract<63:56>(v13577)
  t956 = extract<55:48>(v13577)
  t957 = extract<47:40>(v13577)
  t958 = extract<39:32>(v13577)
  t959 = extract<31:24>(v13577)
  t960 = extract<23:16>(v13577)
  t961 = extract<15:8>(v13577)
  t962 = extract<63:56>(v13616)
  t963 = extract<55:48>(v13616)
  t964 = extract<47:40>(v13616)
  t965 = extract<39:32>(v13616)
  t966 = extract<31:24>(v13616)
  t967 = extract<23:16>(v13616)
  t968 = extract<15:8>(v13616)
  t969 = extract<63:56>(v13735)
  t970 = extract<55:48>(v13735)
  t971 = extract<47:40>(v13735)
  t972 = extract<39:32>(v13735)
  t973 = extract<31:24>(v13735)
  t974 = extract<23:16>(v13735)
  t975 = extract<15:8>(v13735)
  t976 = extract<63:56>(v13944)
  t977 = extract<55:48>(v13944)
  t978 = extract<47:40>(v13944)
  t979 = extract<39:32>(v13944)
  t980 = extract<31:24>(v13944)
  t981 = extract<23:16>(v13944)
  t982 = extract<15:8>(v13944)
  t983 = extract<63:56>(v13920)
  t984 = extract<55:48>(v13920)
  t985 = extract<47:40>(v13920)
  t986 = extract<39:32>(v13920)
  t987 = extract<31:24>(v13920)
  t988 = extract<23:16>(v13920)
  t989 = extract<15:8>(v13920)
  t990 = extract<63:56>(v13928)
  t991 = extract<55:48>(v13928)
  t992 = extract<47:40>(v13928)
  t993 = extract<39:32>(v13928)
  t994 = extract<31:24>(v13928)
  t995 = extract<23:16>(v13928)
  t996 = extract<15:8>(v13928)
  t997 = extract<63:56>(v13960)
  t998 = extract<55:48>(v13960)
  t999 = extract<47:40>(v13960)
  t1000 = extract<39:32>(v13960)
  t1001 = extract<31:24>(v13960)
  t1002 = extract<23:16>(v13960)
  t1003 = extract<15:8>(v13960)
  t1004 = extract<63:56>(v13958)
  t1005 = extract<55:48>(v13958)
  t1006 = extract<47:40>(v13958)
  t1007 = extract<39:32>(v13958)
  t1008 = extract<31:24>(v13958)
  t1009 = extract<23:16>(v13958)
  t1010 = extract<15:8>(v13958)
  t1011 = extract<63:56>(-(v14215))
  t1012 = extract<55:48>(-(v14215))
  t1013 = extract<47:40>(-(v14215))
  t1014 = extract<39:32>(-(v14215))
  t1015 = extract<31:24>(-(v14215))
  t1016 = extract<23:16>(-(v14215))
  t1017 = extract<15:8>(-(v14215))
  t1018 = -(v14215)
  t1019 = (v14274 - 0x40)
  t1020 = (v14274 - 0x320)
  t1021 = extract<63:56>(v14255)
  t1022 = extract<55:48>(v14255)
  t1023 = extract<47:40>(v14255)
  t1024 = extract<39:32>(v14255)
  t1025 = extract<31:24>(v14255)
  t1026 = extract<23:16>(v14255)
  t1027 = extract<15:8>(v14255)
  t1028 = extract<63:56>(v14274)
  t1029 = extract<55:48>(v14274)
  t1030 = extract<47:40>(v14274)
  t1031 = extract<39:32>(v14274)
  t1032 = extract<31:24>(v14274)
  t1033 = extract<23:16>(v14274)
  t1034 = extract<15:8>(v14274)
  t1035 = extract<63:56>(v14282)
  t1036 = extract<55:48>(v14282)
  t1037 = extract<47:40>(v14282)
  t1038 = extract<39:32>(v14282)
  t1039 = extract<31:24>(v14282)
  t1040 = extract<23:16>(v14282)
  t1041 = extract<15:8>(v14282)
  t1042 = extract<63:56>(v14303)
  t1043 = extract<55:48>(v14303)
  t1044 = extract<47:40>(v14303)
  t1045 = extract<39:32>(v14303)
  t1046 = extract<31:24>(v14303)
  t1047 = extract<23:16>(v14303)
  t1048 = extract<15:8>(v14303)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141e2c9f2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e82b9a: mov rbp, rsp
    rbp = v2770;

    // 0x141e82ba4: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141e82bac: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141e82bda: mov r11, rcx
    r11 = v2792;

    // 0x141e82bdd: mov r8, rcx
    r8 = v2792;

    // 0x141e82c27: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141e82c2f: add rax, rcx
    rax = t1;

    // 0x141e82d57: mov r13, r15
    r13 = v3223;

    // 0x141e82e00: mov rax, r13
    rax = v3449;

    // 0x141e82e0a: mov rcx, r12
    rcx = v2673;

    // 0x141e82e14: mov r12, rax
    r12 = v3453;

    // 0x141e82e1a: mov rax, qword ptr [rcx + 0xf0]
    rax = v2406;

    // 0x141e82e32: mov rax, rsi
    rax = v3508;

    // 0x141e82e35: xor rax, rdx
    rax = v3510;

    // 0x141e82e3c: mov rcx, rax
    rcx = v3521;

    // 0x141e82e43: mov r8, rax
    r8 = v3521;

    // 0x141e82e6b: mov rdx, rsi
    rdx = v3508;

    // 0x141e82e6e: xor rdx, rax
    rdx = v3571;

    // 0x141e82e75: mov rcx, rdx
    rcx = v3582;

    // 0x141e82e7c: mov r12, rdx
    r12 = v3582;

    // 0x141e82ea7: mov rax, rsi
    rax = v3508;

    // 0x141e82eae: xor rax, r10
    rax = v3638;

    // 0x141e82eb5: mov rcx, rax
    rcx = v3660;

    // 0x141e82ebc: mov r12, rax
    r12 = v3660;

    // 0x141e82ee3: or rcx, rdx
    rcx = v3631;

    // 0x141e82ef3: xor rsi, rdx
    rsi = v3743;

    // 0x141e82efa: mov rcx, rsi
    rcx = v3752;

    // 0x141e82f01: mov r12, rsi
    r12 = v3752;

    // 0x141e82f22: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2673;

    // 0x141e82f29: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x141e82f33: mov rcx, qword ptr [rdx + 8]
    rcx = v2048;

    // 0x141e82f3e: mov rcx, qword ptr [rdx + 0x30]
    rcx = v2050;

    // 0x141e82f54: mov rcx, qword ptr [rdx + 0x50]
    rcx = v2054;

    // 0x141e82f5f: mov rcx, qword ptr [rdx + 0x88]
    rcx = v2058;

    // 0x141e82f6d: mov r12, qword ptr [rdx + 0xc0]
    r12 = v2390;

    // 0x141e82f74: mov rcx, qword ptr [rdx + 0xe8]
    rcx = v2051;

    // 0x141e82f82: mov rcx, qword ptr [rdx + 0xf8]
    rcx = v2053;

    // 0x141e82f89: mov rsi, qword ptr [rdx + 0x158]
    rsi = v2059;

    // 0x141e82fb7: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2867;

    // 0x141e82fd2: mov rsi, qword ptr [rbp - 8]
    rsi = v2971;

    // 0x141e82fda: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3271;

    // 0x141e82fe2: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3286;

    // 0x141e82fea: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3301;

    // 0x141e82ff2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3316;

    // 0x141e82ffa: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3331;

    // 0x141e83002: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3346;

    // 0x141e8300d: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3361;

    // 0x141e83037: imul r14, rdx
    r14 = v3552;

    // 0x141e8303b: mov rbx, rdx
    rbx = v4149;

    // 0x141e8304e: mov rsi, r12
    rsi = v3889;

    // 0x141e83057: mov r14, qword ptr [rbp - 0x40]
    r14 = v3427;

    // 0x141e8305b: imul rax, r14
    rax = v4180;

    // 0x141e83072: mov r10, qword ptr [rbp - 0x60]
    r10 = v2813;

    // 0x141e830a2: imul r13, rbx
    r13 = v4293;

    // 0x141e830aa: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3397;

    // 0x141e830b1: or rsi, r10
    rsi = v4247;

    // 0x141e830ce: add rax, rdx
    rax = v4372;

    // 0x141e830fc: mov rsi, r10
    rsi = v4247;

    // 0x141e83128: mov rax, qword ptr [rbp - 0x80]
    rax = v3906;

    // 0x141e8312c: mov r10, rdi
    r10 = v3945;

    // 0x141e83154: mov r8, rsi
    r8 = v4424;

    // 0x141e83157: mov rax, qword ptr [rbp - 0xb0]
    rax = v3850;

    // 0x141e8316f: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3453;

    // 0x141e83193: imul rcx, rbx
    rcx = v4554;

    // 0x141e831aa: imul rdx, r14
    rdx = v4584;

    // 0x141e831c5: mov rbx, rcx
    rbx = v4642;

    // 0x141e831f2: imul rcx, r14
    rcx = v4680;

    // 0x141e83221: add r13, rsi
    r13 = v4735;

    // 0x141e8324e: imul rsi, r14
    rsi = v4783;

    // 0x141e83252: mov r15, r14
    r15 = v4215;

    // 0x141e83262: mov r14, r9
    r14 = v2794;

    // 0x141e8328f: mov r9, r8
    r9 = v4518;

    // 0x141e83292: add rcx, rdi
    rcx = v4852;

    // 0x141e832a3: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3876;

    // 0x141e832aa: mov rdi, r11
    rdi = v4887;

    // 0x141e832ad: xor rdi, rsi
    rdi = t2;

    // 0x141e832b0: imul rdi, rsi
    rdi = t3;

    // 0x141e832b4: mov rcx, rdi
    rcx = v4898;

    // 0x141e832b7: shr rcx, 0x3c
    rcx = t4;

    // 0x141e832bb: mov rax, rdi
    rax = v4898;

    // 0x141e832be: shr rax, 0x20
    rax = t5;

    // 0x141e832c2: shr rax, cl
    rax = t6;

    // 0x141e832c5: xor rax, rdi
    rax = t7;

    // 0x141e832d2: mov r8, r11
    r8 = v4887;

    // 0x141e832d5: xor r8, rdi
    r8 = t8;

    // 0x141e832d8: imul r8, rdi
    r8 = t9;

    // 0x141e832dc: mov rcx, r8
    rcx = v4945;

    // 0x141e832df: shr rcx, 0x3c
    rcx = t10;

    // 0x141e832e3: mov rdx, r8
    rdx = v4945;

    // 0x141e832e6: shr rdx, 0x20
    rdx = t11;

    // 0x141e832ea: shr rdx, cl
    rdx = t12;

    // 0x141e832ed: imul rax, rsi
    rax = t13;

    // 0x141e832f1: xor rdx, r8
    rdx = t14;

    // 0x141e832f4: imul rdx, rdi
    rdx = t15;

    // 0x141e83302: mov rdi, r11
    rdi = v4887;

    // 0x141e83305: xor rdi, rsi
    rdi = t16;

    // 0x141e83308: imul rdi, rsi
    rdi = t17;

    // 0x141e8330c: mov rcx, rdi
    rcx = v5000;

    // 0x141e8330f: shr rcx, 0x3c
    rcx = t18;

    // 0x141e83313: mov r10, rdi
    r10 = v5000;

    // 0x141e83316: shr r10, 0x20
    r10 = t19;

    // 0x141e8331a: shr r10, cl
    r10 = t20;

    // 0x141e8331d: xor r10, rdi
    r10 = t21;

    // 0x141e83320: imul r10, rsi
    r10 = t22;

    // 0x141e83324: xor r10, rax
    r10 = t23;

    // 0x141e83331: xor r8, r10
    r8 = t24;

    // 0x141e8333e: mov rdi, r11
    rdi = v4887;

    // 0x141e83341: xor rdi, rsi
    rdi = t25;

    // 0x141e83344: imul rdi, rsi
    rdi = t26;

    // 0x141e83348: mov rcx, rdi
    rcx = v5067;

    // 0x141e8334b: shr rcx, 0x3c
    rcx = t27;

    // 0x141e8334f: mov r10, rdi
    r10 = v5067;

    // 0x141e83352: shr r10, 0x20
    r10 = t28;

    // 0x141e83356: shr r10, cl
    r10 = t29;

    // 0x141e83359: xor r10, rdi
    r10 = t30;

    // 0x141e8335c: imul r10, rsi
    r10 = t31;

    // 0x141e83360: xor r10, rax
    r10 = t32;

    // 0x141e8336d: xor rcx, r10
    rcx = t33;

    // 0x141e83378: xor rdx, rax
    rdx = t34;

    // 0x141e83389: add rdi, rdx
    rdi = t35;

    // 0x141e8338e: or rcx, r8
    rcx = t36;

    // 0x141e83391: sete sil
    rsi = t37;

    // 0x141e8339f: mov r10, r11
    r10 = v4887;

    // 0x141e833a2: xor r10, r8
    r10 = t38;

    // 0x141e833a5: imul r10, r8
    r10 = t39;

    // 0x141e833a9: mov rcx, r10
    rcx = v5193;

    // 0x141e833ac: shr rcx, 0x3c
    rcx = t40;

    // 0x141e833b0: mov rbx, r10
    rbx = v5193;

    // 0x141e833b3: shr rbx, 0x20
    rbx = t41;

    // 0x141e833b7: shr rbx, cl
    rbx = t42;

    // 0x141e833ba: xor rbx, r10
    rbx = t43;

    // 0x141e833bd: imul rbx, r8
    rbx = t44;

    // 0x141e833c1: xor rbx, rax
    rbx = t45;

    // 0x141e833d6: sete al
    rax = t46;

    // 0x141e833d9: and eax, esi
    rax = t47;

    // 0x141e833db: mov rdx, rax
    rdx = v5255;

    // 0x141e833ec: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3508;

    // 0x141e833f0: xor rsi, rax
    rsi = v5275;

    // 0x141e833f7: mov rcx, rsi
    rcx = v5286;

    // 0x141e833fe: mov r10, rsi
    r10 = v5286;

    // 0x141e83413: imul rdi, rdx
    rdi = t48;

    // 0x141e83421: mov rsi, r15
    rsi = v4795;

    // 0x141e83432: sub r8, rdi
    r8 = t49;

    // 0x141e83435: imul r8, rax
    r8 = v5372;

    // 0x141e83439: add r8, rdi
    r8 = t50;

    // 0x141e8343c: sub r10, r8
    r10 = t51;

    // 0x141e83449: add r9, r10
    r9 = t52;

    // 0x141e83456: mov rax, qword ptr [rbp - 0x70]
    rax = v3495;

    // 0x141e8345a: mov rbx, rax
    rbx = v5412;

    // 0x141e8345d: xor rbx, rdi
    rbx = v5410;

    // 0x141e83464: mov rcx, rbx
    rcx = v5423;

    // 0x141e8346b: mov r10, rbx
    r10 = v5423;

    // 0x141e8347f: mov r15, rax
    r15 = v5412;

    // 0x141e83482: xor r15, r14
    r15 = v5452;

    // 0x141e83489: mov rcx, r15
    rcx = v5463;

    // 0x141e83490: mov r12, r15
    r12 = v5463;

    // 0x141e834c2: mov rdx, rax
    rdx = v5412;

    // 0x141e834c5: mov r14, rax
    r14 = v5412;

    // 0x141e834c8: xor r14, rbx
    r14 = v5530;

    // 0x141e834cf: mov rcx, r14
    rcx = v5543;

    // 0x141e834d6: mov r15, r14
    r15 = v5543;

    // 0x141e834dd: shr r15, cl
    r15 = v5558;

    // 0x141e834f7: mov rax, qword ptr [rbp - 0x28]
    rax = v4178;

    // 0x141e83501: imul r9, rax
    r9 = v5402;

    // 0x141e83515: mov r14, rdx
    r14 = v5532;

    // 0x141e83518: xor r14, rdi
    r14 = v5632;

    // 0x141e8351f: mov rcx, r14
    rcx = v5643;

    // 0x141e83526: mov r15, r14
    r15 = v5643;

    // 0x141e83567: mov r15, rdx
    r15 = v5532;

    // 0x141e8356a: xor r15, rbx
    r15 = v5731;

    // 0x141e83571: mov rcx, r15
    rcx = v5742;

    // 0x141e83578: mov r14, r15
    r14 = v5742;

    // 0x141e8358c: add r9, r8
    r9 = t53;

    // 0x141e8358f: sub r14, r9
    r14 = t54;

    // 0x141e8359c: mov r15, r11
    r15 = v4887;

    // 0x141e8359f: xor r15, r10
    r15 = t55;

    // 0x141e835a2: imul r15, r10
    r15 = t56;

    // 0x141e835a6: mov rcx, r15
    rcx = v5816;

    // 0x141e835a9: shr rcx, 0x3c
    rcx = t57;

    // 0x141e835ad: mov r8, r15
    r8 = v5816;

    // 0x141e835b0: shr r8, 0x20
    r8 = t58;

    // 0x141e835b4: shr r8, cl
    r8 = t59;

    // 0x141e835c1: add rbx, r14
    rbx = t60;

    // 0x141e835c4: xor r8, r15
    r8 = t61;

    // 0x141e835c7: imul r8, r10
    r8 = t62;

    // 0x141e835d5: mov r14, r11
    r14 = v4887;

    // 0x141e835d8: xor r14, r10
    r14 = t63;

    // 0x141e835db: imul r14, r10
    r14 = t64;

    // 0x141e835df: mov rcx, r14
    rcx = v5877;

    // 0x141e835e2: shr rcx, 0x3c
    rcx = t65;

    // 0x141e835e6: mov r12, r14
    r12 = v5877;

    // 0x141e835e9: shr r12, 0x20
    r12 = t66;

    // 0x141e835ed: shr r12, cl
    r12 = t67;

    // 0x141e835f0: xor r12, r14
    r12 = t68;

    // 0x141e835f3: imul r12, r10
    r12 = t69;

    // 0x141e835fb: mov r10, qword ptr [rbp - 0x60]
    r10 = v2813;

    // 0x141e83605: lea r14, [r9 + rbx]
    r14 = v5789;

    // 0x141e83613: sub r15, r14
    r15 = t70;

    // 0x141e83621: xor r8, r12
    r8 = t71;

    // 0x141e83631: mov rax, qword ptr [rbp - 8]
    rax = v4613;

    // 0x141e83635: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5123;

    // 0x141e83641: sete r8b
    r8 = t72;

    // 0x141e83653: mov rdx, r11
    rdx = v4887;

    // 0x141e83656: xor rdx, rsi
    rdx = t73;

    // 0x141e83659: imul rdx, rsi
    rdx = t74;

    // 0x141e8365d: mov rcx, rdx
    rcx = v6012;

    // 0x141e83660: shr rcx, 0x3c
    rcx = t75;

    // 0x141e83664: mov rax, rdx
    rax = v6012;

    // 0x141e83667: shr rax, 0x20
    rax = t76;

    // 0x141e8366b: shr rax, cl
    rax = t77;

    // 0x141e83678: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4866;

    // 0x141e83680: xor rax, rdx
    rax = t78;

    // 0x141e83683: imul rax, rsi
    rax = t79;

    // 0x141e83687: xor rax, r12
    rax = t80;

    // 0x141e83697: sete dl
    rdx = t81;

    // 0x141e836a4: mov rsi, r11
    rsi = v4887;

    // 0x141e836a7: xor rsi, rax
    rsi = t82;

    // 0x141e836aa: imul rsi, rax
    rsi = t83;

    // 0x141e836ae: mov rcx, rsi
    rcx = v6097;

    // 0x141e836b1: shr rcx, 0x3c
    rcx = t84;

    // 0x141e836b5: mov r13, rsi
    r13 = v6097;

    // 0x141e836b8: shr r13, 0x20
    r13 = t85;

    // 0x141e836bc: shr r13, cl
    r13 = t86;

    // 0x141e836bf: xor r13, rsi
    r13 = t87;

    // 0x141e836c2: imul r13, rax
    r13 = t88;

    // 0x141e836c6: xor r13, r12
    r13 = t89;

    // 0x141e836d6: sete dil
    rdi = t90;

    // 0x141e836e8: xor r11, rax
    r11 = t91;

    // 0x141e836eb: imul r11, rax
    r11 = t92;

    // 0x141e836ef: mov rcx, r11
    rcx = v6169;

    // 0x141e836f2: shr rcx, 0x3c
    rcx = t93;

    // 0x141e836f6: mov r13, r11
    r13 = v6169;

    // 0x141e836f9: shr r13, 0x20
    r13 = t94;

    // 0x141e836fd: shr r13, cl
    r13 = t95;

    // 0x141e83700: xor r13, r11
    r13 = t96;

    // 0x141e83703: imul r13, rax
    r13 = t97;

    // 0x141e83707: xor r13, r12
    r13 = t98;

    // 0x141e8370a: mov rax, r13
    rax = v6209;

    // 0x141e8370d: sub rax, r9
    rax = t99;

    // 0x141e83710: sub rax, rbx
    rax = v6218;

    // 0x141e83713: sub rax, r15
    rax = v6226;

    // 0x141e83720: add rsi, rax
    rsi = t100;

    // 0x141e83723: add r14, qword ptr [rbp - 0x98]
    r14 = t101;

    // 0x141e8372a: add r14, r15
    r14 = v6252;

    // 0x141e83737: add rax, r14
    rax = t102;

    // 0x141e8373a: mov ecx, edx
    rcx = t103;

    // 0x141e8373c: and cl, r8b
    rcx = t104;

    // 0x141e8373f: and cl, dil
    rcx = t105;

    // 0x141e83742: movzx ecx, cl
    rcx = t106;

    // 0x141e8374c: mov r10, rcx
    r10 = v6299;

    // 0x141e8374f: add rax, rsi
    rax = v6270;

    // 0x141e83760: mov r11, qword ptr [rbp - 0x68]
    r11 = v4806;

    // 0x141e83788: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5350;

    // 0x141e8378c: mov rax, qword ptr [rbp - 0x28]
    rax = v5601;

    // 0x141e83790: or rsi, rax
    rsi = v6377;

    // 0x141e83797: imul r9, rsi
    r9 = v6361;

    // 0x141e837ac: or r15, qword ptr [rbp - 0x90]
    r15 = v3397;

    // 0x141e837b3: mov r14, rcx
    r14 = v6299;

    // 0x141e837b6: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5944;

    // 0x141e837ba: or r14, rcx
    r14 = v6433;

    // 0x141e837bd: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5713;

    // 0x141e837c1: or r15, rdi
    r15 = v6442;

    // 0x141e837c4: or r15, r14
    r15 = v6435;

    // 0x141e837c7: or r15, rax
    r15 = v6379;

    // 0x141e837ca: mov rax, qword ptr [rbp - 0xd8]
    rax = v3824;

    // 0x141e837d1: sub rax, rbx
    rax = t107;

    // 0x141e837de: add rax, rsi
    rax = t108;

    // 0x141e837e1: mov r9, rax
    r9 = v6477;

    // 0x141e837e4: mov r12, rax
    r12 = v6477;

    // 0x141e837eb: mov rax, qword ptr [rbp - 0x80]
    rax = v3906;

    // 0x141e837ef: mov r8, qword ptr [rbp - 0x10]
    r8 = v5982;

    // 0x141e837f3: sub rax, r8
    rax = v6493;

    // 0x141e837f6: imul rax, r15
    rax = v6497;

    // 0x141e837fa: add rax, r8
    rax = v6505;

    // 0x141e83800: sub r8, r9
    r8 = v6517;

    // 0x141e83806: sub r12, r9
    r12 = v6487;

    // 0x141e83809: add r9, rbx
    r9 = v6403;

    // 0x141e83810: sub r12, r8
    r12 = v6541;

    // 0x141e83813: add r9, r8
    r9 = v6549;

    // 0x141e83827: add rsi, r12
    rsi = v6579;

    // 0x141e8382a: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x141e83831: mov rcx, qword ptr [rbp - 8]
    rcx = v6312;

    // 0x141e83868: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6381;

    // 0x141e8386c: imul r9, rcx
    r9 = v6653;

    // 0x141e83873: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3837;

    // 0x141e8387a: sub r8, r9
    r8 = t109;

    // 0x141e83887: add rsi, r8
    rsi = t110;

    // 0x141e8389e: sub r8, rsi
    r8 = v6708;

    // 0x141e838ae: add rsi, r9
    rsi = v6667;

    // 0x141e838c2: add r8, rbx
    r8 = v6744;

    // 0x141e838ca: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3863;

    // 0x141e838d1: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3891;

    // 0x141e838d8: sub rsi, r8
    rsi = t111;

    // 0x141e838df: add rsi, r8
    rsi = v6777;

    // 0x141e838ea: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3495;

    // 0x141e838ee: mov r8, qword ptr [rbp - 0x58]
    r8 = v4253;

    // 0x141e838f2: sub rsi, r8
    rsi = v6810;

    // 0x141e838f9: add rsi, r8
    rsi = v6812;

    // 0x141e838fc: mov r15, r8
    r15 = v6812;

    // 0x141e83907: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3004;

    // 0x141e8390e: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3932;

    // 0x141e83915: sub r8, rbx
    r8 = v6847;

    // 0x141e83918: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3023;

    // 0x141e8391f: mov r9, qword ptr [rbp - 0x100]
    r9 = v3919;

    // 0x141e83926: sbb rsi, r9
    rsi = v6859;

    // 0x141e83931: and dl, byte ptr [rbp - 0x18]
    rdx = t112;

    // 0x141e83934: and dl, byte ptr [rbp - 0x38]
    rdx = t113;

    // 0x141e83937: movzx edx, dl
    rdx = t114;

    // 0x141e8393a: or edx, r11d
    rdx = t115;

    // 0x141e83948: add r8, rbx
    r8 = v6849;

    // 0x141e8394b: mov rdx, rsi
    rdx = v6915;

    // 0x141e8396e: mov r11, qword ptr [rbp - 0x108]
    r11 = v2884;

    // 0x141e83985: mov rdx, qword ptr [rbp - 0x110]
    rdx = v2904;

    // 0x141e8398c: add rdx, r15
    rdx = v6992;

    // 0x141e8398f: mov rbx, rcx
    rbx = v6661;

    // 0x141e83992: imul rsi, rcx
    rsi = v6984;

    // 0x141e83996: mov r8, qword ptr [rbp - 0x118]
    r8 = v2925;

    // 0x141e8399d: sub r8, rsi
    r8 = t116;

    // 0x141e839a7: sub rdx, r8
    rdx = v7022;

    // 0x141e839aa: mov r9, r8
    r9 = v7018;

    // 0x141e839b1: mov r8, rdx
    r8 = v7040;

    // 0x141e839b7: add rsi, r9
    rsi = v7046;

    // 0x141e839c7: add rdx, r8
    rdx = v7044;

    // 0x141e839d2: mov rax, qword ptr [rbp - 0x50]
    rax = v5138;

    // 0x141e839d6: sub r13, rax
    r13 = t117;

    // 0x141e839e3: add rdx, r13
    rdx = t118;

    // 0x141e839e6: add rax, qword ptr [rbp - 0x98]
    rax = t119;

    // 0x141e839f7: add rsi, rax
    rsi = t120;

    // 0x141e839fa: mov rcx, r10
    rcx = v6310;

    // 0x141e83a01: add rsi, rdx
    rsi = v7121;

    // 0x141e83a16: mov rax, qword ptr [rbp - 0x48]
    rax = v5255;

    // 0x141e83a1a: imul rdx, rax
    rdx = t121;

    // 0x141e83a28: imul rsi, rax
    rsi = t122;

    // 0x141e83a36: add r8, rsi
    r8 = t123;

    // 0x141e83a39: imul r8, rbx
    r8 = v7170;

    // 0x141e83a3d: sub rsi, r8
    rsi = t124;

    // 0x141e83a4a: add r9, rsi
    r9 = t125;

    // 0x141e83a51: sub rsi, r9
    rsi = v7182;

    // 0x141e83a5e: add rdi, rsi
    rdi = t126;

    // 0x141e83a66: sub rsi, rdi
    rsi = v7204;

    // 0x141e83a73: add r10, rsi
    r10 = t127;

    // 0x141e83a7a: add rdx, qword ptr [rbp - 0xd0]
    rdx = t128;

    // 0x141e83a81: add rdx, r8
    rdx = t129;

    // 0x141e83a84: add rdx, r9
    rdx = v7256;

    // 0x141e83a87: add rdx, rdi
    rdx = v7264;

    // 0x141e83a8a: add rdx, r10
    rdx = v7272;

    // 0x141e83a97: add rcx, rdx
    rcx = t130;

    // 0x141e83a9a: add rcx, qword ptr [rbp - 8]
    rcx = t131;

    // 0x141e83aa5: pop rbp
    rbp = v2057;

    // 0x14041df74: mov rsp, r12
    rsp = v6599;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6591;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6756;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6791;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6826;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6509;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7072;

    // 0x14027c200: mov rax, rcx
    rax = v7332;

    // 0x14038d0ae: pop rax
    rax = v7410;

    // 0x14038d0c9: pop rax
    rax = v8010;

    // 0x14038d18b: pop rbx
    rbx = v7382;

    // 0x14038d18c: pop rax
    rax = v8057;

    // 0x141c34920: mov rax, qword ptr [r12]
    rax = v8406;

    // 0x141f4fb36: mov rbp, rsp
    rbp = v8499;

    // 0x141f4fb40: mov r13, qword ptr [r12 + 0x198]
    r13 = v8460;

    // 0x141f4fb8a: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v8135;

    // 0x141f4fbbd: mov rdi, rax
    rdi = v8656;

    // 0x141f4fbc0: mov rdx, rax
    rdx = v8656;

    // 0x141f4fbca: mov rcx, rdi
    rcx = v8671;

    // 0x141f4fbd1: mov rax, rdi
    rax = v8671;

    // 0x141f4fbe8: mov r9, rdx
    r9 = v8662;

    // 0x141f4fbf2: mov rcx, r9
    rcx = v8718;

    // 0x141f4fbf9: mov rdi, r9
    rdi = v8718;

    // 0x141f4fc1b: mov r8, rdx
    r8 = v8662;

    // 0x141f4fc1e: mov rbx, rdx
    rbx = v8662;

    // 0x141f4fc2c: mov rcx, r8
    rcx = v8793;

    // 0x141f4fc33: mov r9, r8
    r9 = v8793;

    // 0x141f4fc4d: mov r11, qword ptr [r12 + 0xa8]
    r11 = v8044;

    // 0x141f4fc84: mov rdi, r8
    rdi = v8882;

    // 0x141f4fcb1: mov rcx, rbx
    rcx = v8935;

    // 0x141f4fcb8: mov r15, rbx
    r15 = v8935;

    // 0x141f4fcf9: lea r10, [r14 + rdi]
    r10 = v8873;

    // 0x141f4fd13: mov r10, rcx
    r10 = v9049;

    // 0x141f4fd16: imul r10, qword ptr [rbp - 8]
    r10 = v9074;

    // 0x141f4fd35: add r14, rdi
    r14 = v9109;

    // 0x141f4fd3e: mov r10, qword ptr [rbp - 0x38]
    r10 = v8600;

    // 0x141f4fd42: imul rbx, r10
    rbx = v9090;

    // 0x141f4fd4c: imul rcx, qword ptr [rbp - 0x20]
    rcx = v9147;

    // 0x141f4fd71: mov rdi, rax
    rdi = v9194;

    // 0x141f4fd88: mov r11, r13
    r11 = v8521;

    // 0x141f4fd8b: mov rax, qword ptr [r12 + 0xc0]
    rax = v8119;

    // 0x141f4fdb7: mov rcx, qword ptr [r12 + 0x50]
    rcx = v7344;

    // 0x141f4fdc6: mov r9, rcx
    r9 = v9278;

    // 0x141f4fdc9: mov rsi, rcx
    rsi = v9278;

    // 0x141f4fdcc: xor r9, rdi
    r9 = t132;

    // 0x141f4fdcf: imul r9, rdi
    r9 = t133;

    // 0x141f4fdd3: mov rcx, r9
    rcx = v9293;

    // 0x141f4fdd6: shr rcx, 0x3c
    rcx = t134;

    // 0x141f4fdda: mov rdx, r9
    rdx = v9293;

    // 0x141f4fddd: shr rdx, 0x20
    rdx = t135;

    // 0x141f4fde1: shr rdx, cl
    rdx = t136;

    // 0x141f4fdee: mov r13, rsi
    r13 = v9284;

    // 0x141f4fdf1: xor r13, rbx
    r13 = t137;

    // 0x141f4fdf4: imul r13, rbx
    r13 = t138;

    // 0x141f4fdf8: mov rcx, r13
    rcx = v9333;

    // 0x141f4fdfb: shr rcx, 0x3c
    rcx = t139;

    // 0x141f4fe06: mov r12, r13
    r12 = v9333;

    // 0x141f4fe09: shr r12, 0x20
    r12 = t140;

    // 0x141f4fe0d: shr r12, cl
    r12 = t141;

    // 0x141f4fe10: xor rdx, r9
    rdx = t142;

    // 0x141f4fe13: imul rdx, rdi
    rdx = t143;

    // 0x141f4fe17: xor r12, r13
    r12 = t144;

    // 0x141f4fe1a: imul r12, rbx
    r12 = t145;

    // 0x141f4fe1e: xor r12, rdx
    r12 = t146;

    // 0x141f4fe2b: xor rdi, r12
    rdi = t147;

    // 0x141f4fe3c: mov rbx, rsi
    rbx = v9284;

    // 0x141f4fe3f: xor rbx, r9
    rbx = t148;

    // 0x141f4fe42: imul rbx, r9
    rbx = t149;

    // 0x141f4fe46: mov rcx, rbx
    rcx = v9433;

    // 0x141f4fe49: shr rcx, 0x3c
    rcx = t150;

    // 0x141f4fe4d: mov r12, rbx
    r12 = v9433;

    // 0x141f4fe50: shr r12, 0x20
    r12 = t151;

    // 0x141f4fe54: shr r12, cl
    r12 = t152;

    // 0x141f4fe57: xor r12, rbx
    r12 = t153;

    // 0x141f4fe5a: imul r12, r9
    r12 = t154;

    // 0x141f4fe5e: xor r12, rdx
    r12 = t155;

    // 0x141f4fe6f: xor r9, r12
    r9 = t156;

    // 0x141f4fe7c: mov r12, rsi
    r12 = v9284;

    // 0x141f4fe7f: xor r12, rbx
    r12 = t157;

    // 0x141f4fe82: imul r12, rbx
    r12 = t158;

    // 0x141f4fe86: mov rcx, r12
    rcx = v9511;

    // 0x141f4fe89: shr rcx, 0x3c
    rcx = t159;

    // 0x141f4fe8d: mov r13, r12
    r13 = v9511;

    // 0x141f4fe90: shr r13, 0x20
    r13 = t160;

    // 0x141f4fe94: shr r13, cl
    r13 = t161;

    // 0x141f4fe97: or r9, rdi
    r9 = t162;

    // 0x141f4fe9a: xor r13, r12
    r13 = t163;

    // 0x141f4fe9d: imul r13, rbx
    r13 = t164;

    // 0x141f4fea1: xor r13, rdx
    r13 = t165;

    // 0x141f4feae: xor rcx, r13
    rcx = t166;

    // 0x141f4feb1: mov rsi, r10
    rsi = v9141;

    // 0x141f4feb4: imul r15, r10
    r15 = v9270;

    // 0x141f4febd: or rcx, r9
    rcx = t167;

    // 0x141f4fec0: sete dl
    rdx = t168;

    // 0x141f4fecd: mov rax, qword ptr [rbp - 0x98]
    rax = v8613;

    // 0x141f4fed4: mov rdi, rax
    rdi = v9606;

    // 0x141f4fede: mov rcx, rdi
    rcx = v9617;

    // 0x141f4fee5: mov r9, rdi
    r9 = v9617;

    // 0x141f4fefc: mov r13, rax
    r13 = v9606;

    // 0x141f4ff06: mov rcx, r13
    rcx = v9664;

    // 0x141f4ff0d: mov r10, r13
    r10 = v9664;

    // 0x141f4ff2f: mov r12, rax
    r12 = v9606;

    // 0x141f4ff39: mov rcx, r12
    rcx = v9726;

    // 0x141f4ff40: mov r13, r12
    r13 = v9726;

    // 0x141f4ff6e: and edx, esi
    rdx = t169;

    // 0x141f4ff77: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8570;

    // 0x141f4ff98: mov rcx, rax
    rcx = v9839;

    // 0x141f4ff9f: mov r13, rax
    r13 = v9839;

    // 0x141f4ffe3: or rsi, qword ptr [rbp - 0x30]
    rsi = v8540;

    // 0x141f4fff1: or rcx, rax
    rcx = v9947;

    // 0x141f4fffb: or rsi, rdx
    rsi = v9792;

    // 0x141f4fffe: or rsi, rcx
    rsi = t170;

    // 0x141f50012: imul rax, rsi
    rax = t171;

    // 0x141f50020: add rcx, rax
    rcx = t172;

    // 0x141f5002d: mov r13, qword ptr [rbp - 0x90]
    r13 = v8838;

    // 0x141f50038: mov rax, qword ptr [rbp - 0x88]
    rax = v8402;

    // 0x141f5003f: add rdx, qword ptr [rax + 0x100]
    rdx = t173;

    // 0x141f5004d: imul rcx, qword ptr [rax + 0x158]
    rcx = t174;

    // 0x141f5005c: mov rcx, qword ptr [rax]
    rcx = v8439;

    // 0x141f50066: mov rcx, qword ptr [rax + 8]
    rcx = v7657;

    // 0x141f5006e: mov rcx, qword ptr [rax + 0x30]
    rcx = v7665;

    // 0x141f50076: mov rcx, qword ptr [rax + 0x48]
    rcx = v7342;

    // 0x141f5007e: mov rcx, qword ptr [rax + 0x88]
    rcx = v7352;

    // 0x141f5008c: mov rcx, qword ptr [rax + 0xe8]
    rcx = v7513;

    // 0x141f5009a: mov rcx, qword ptr [rax + 0xf8]
    rcx = v7366;

    // 0x141f500a8: mov rsi, qword ptr [rax + 0x170]
    rsi = v7509;

    // 0x141f500db: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8996;

    // 0x141f500e3: mov r12, qword ptr [rbp - 0x68]
    r12 = v9020;

    // 0x141f500ea: sub rcx, rdx
    rcx = v10198;

    // 0x141f500f0: add rax, rdx
    rax = v10214;

    // 0x141f500f3: mov r15, qword ptr [rbp - 8]
    r15 = v8643;

    // 0x141f500f7: imul rcx, r15
    rcx = v10206;

    // 0x141f5013b: mov r14, qword ptr [rbp - 0xb0]
    r14 = v9226;

    // 0x141f50142: mov r9, r14
    r9 = v10301;

    // 0x141f50148: sub r9, r8
    r9 = v10305;

    // 0x141f5016b: imul rbx, r15
    rbx = v10348;

    // 0x141f5016f: mov r9, r15
    r9 = v10230;

    // 0x141f50178: sub rdx, r8
    rdx = v10370;

    // 0x141f5017e: mov r15, r13
    r15 = v10021;

    // 0x141f50181: add rcx, r8
    rcx = v10386;

    // 0x141f50187: mov r13, qword ptr [rbp - 0x38]
    r13 = v8600;

    // 0x141f5018b: imul rdx, r13
    rdx = v10378;

    // 0x141f5019a: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9284;

    // 0x141f5019e: sub edx, eax
    rdx = t175;

    // 0x141f501a0: add edx, 0xffa10999
    rdx = t176;

    // 0x141f501a6: mov rbx, r9
    rbx = v10360;

    // 0x141f501a9: imul edx, ebx
    rdx = t176;

    // 0x141f501ac: add eax, edx
    rax = t177;

    // 0x141f501ae: add eax, 0x5ef667
    rax = t178;

    // 0x141f501cd: mov rdx, r15
    rdx = v10394;

    // 0x141f501d0: mov rcx, r15
    rcx = v10394;

    // 0x141f501fe: mov r9, rdx
    r9 = v10497;

    // 0x141f50208: mov rsi, rdi
    rsi = v10190;

    // 0x141f50219: sub rax, r15
    rax = v10579;

    // 0x141f5021c: imul rax, rbx
    rax = v10587;

    // 0x141f50224: mov r8, rbx
    r8 = v10455;

    // 0x141f50280: mov rbx, rsi
    rbx = v10571;

    // 0x141f50283: lea rax, [rdi + rcx]
    rax = v10670;

    // 0x141f50297: imul rdx, r8
    rdx = v10722;

    // 0x141f502cb: imul r8, r13
    r8 = v10761;

    // 0x141f502e5: add rdi, rcx
    rdi = v10816;

    // 0x141f502ee: mov r9, qword ptr [rbp - 0x20]
    r9 = v8570;

    // 0x141f502f2: imul rax, r9
    rax = v10808;

    // 0x141f5032f: mov r14, rbx
    r14 = v10708;

    // 0x141f50332: mov rax, qword ptr [rbp - 0x48]
    rax = v10102;

    // 0x141f50339: sub rax, rdx
    rax = v10919;

    // 0x141f50356: mov rbx, r11
    rbx = v9224;

    // 0x141f50359: add rsi, rdx
    rsi = v10875;

    // 0x141f5035f: imul r8, r13
    r8 = v10937;

    // 0x141f50373: imul rsi, r9
    rsi = v10986;

    // 0x141f50377: add rdx, rcx
    rdx = v10891;

    // 0x141f50387: mov r8, qword ptr [rbp - 0x10]
    r8 = v8662;

    // 0x141f50392: mov rcx, r8
    rcx = v11025;

    // 0x141f50399: mov rdi, r8
    rdi = v11025;

    // 0x141f503cb: mov r12, qword ptr [rbp - 0xd0]
    r12 = v10115;

    // 0x141f503d2: mov rdx, r12
    rdx = v11096;

    // 0x141f503d5: xor rdx, rax
    rdx = t179;

    // 0x141f503d8: imul rdx, rax
    rdx = t180;

    // 0x141f503dc: mov rcx, rdx
    rcx = v11107;

    // 0x141f503df: shr rcx, 0x3c
    rcx = t181;

    // 0x141f503e3: mov r11, rdx
    r11 = v11107;

    // 0x141f503e6: shr r11, 0x20
    r11 = t182;

    // 0x141f503ea: shr r11, cl
    r11 = t183;

    // 0x141f503f8: xor r11, rdx
    r11 = t184;

    // 0x141f503fb: imul r11, rax
    r11 = t185;

    // 0x141f50409: mov rdx, r12
    rdx = v11096;

    // 0x141f5040c: xor rdx, rax
    rdx = t186;

    // 0x141f5040f: imul rdx, rax
    rdx = t187;

    // 0x141f50413: mov rcx, rdx
    rcx = v11176;

    // 0x141f50416: shr rcx, 0x3c
    rcx = t188;

    // 0x141f5041a: mov rsi, rdx
    rsi = v11176;

    // 0x141f5041d: shr rsi, 0x20
    rsi = t189;

    // 0x141f50421: shr rsi, cl
    rsi = t190;

    // 0x141f50424: xor rsi, rdx
    rsi = t191;

    // 0x141f50427: imul rsi, rax
    rsi = t192;

    // 0x141f5042b: xor rsi, r11
    rsi = t193;

    // 0x141f50438: xor rax, rsi
    rax = t194;

    // 0x141f50445: mov r8, r12
    r8 = v11096;

    // 0x141f50448: xor r8, rsi
    r8 = t195;

    // 0x141f5044b: imul r8, rsi
    r8 = t196;

    // 0x141f5044f: mov rcx, r8
    rcx = v11243;

    // 0x141f50452: shr rcx, 0x3c
    rcx = t197;

    // 0x141f50456: mov rdx, r8
    rdx = v11243;

    // 0x141f50459: shr rdx, 0x20
    rdx = t198;

    // 0x141f5045d: shr rdx, cl
    rdx = t199;

    // 0x141f50460: xor rdx, r8
    rdx = t200;

    // 0x141f50463: imul rdx, rsi
    rdx = t201;

    // 0x141f50467: xor rdx, r11
    rdx = t202;

    // 0x141f50474: mov r8, r12
    r8 = v11096;

    // 0x141f50477: xor r8, rsi
    r8 = t203;

    // 0x141f5047a: imul r8, rsi
    r8 = t204;

    // 0x141f5047e: mov rcx, r8
    rcx = v11301;

    // 0x141f50481: shr rcx, 0x3c
    rcx = t205;

    // 0x141f50485: mov r9, r8
    r9 = v11301;

    // 0x141f50488: shr r9, 0x20
    r9 = t206;

    // 0x141f5048c: shr r9, cl
    r9 = t207;

    // 0x141f50499: xor rcx, rdx
    rcx = t208;

    // 0x141f5049c: or rcx, rax
    rcx = t209;

    // 0x141f5049f: xor r9, r8
    r9 = t210;

    // 0x141f504a2: imul r9, rsi
    r9 = t211;

    // 0x141f504a6: xor r9, r11
    r9 = t212;

    // 0x141f504b3: xor rdx, r9
    rdx = t213;

    // 0x141f504c7: mov rdi, qword ptr [rbp - 8]
    rdi = v8643;

    // 0x141f504cd: mov r8, rbx
    r8 = v10954;

    // 0x141f504e4: sub rbx, rax
    rbx = v11411;

    // 0x141f504ef: imul rbx, rsi
    rbx = v11413;

    // 0x141f504f3: or rdx, rcx
    rdx = t214;

    // 0x141f504fb: sete cl
    rcx = t215;

    // 0x141f504fe: and ecx, edi
    rcx = t216;

    // 0x141f50500: mov rdi, rcx
    rdi = v11450;

    // 0x141f50511: mov rsi, r12
    rsi = v11096;

    // 0x141f50514: xor rsi, rdx
    rsi = t217;

    // 0x141f50517: imul rsi, rdx
    rsi = t218;

    // 0x141f5051b: mov rcx, rsi
    rcx = v11481;

    // 0x141f5051e: shr rcx, 0x3c
    rcx = t219;

    // 0x141f50522: mov r9, rsi
    r9 = v11481;

    // 0x141f50525: shr r9, 0x20
    r9 = t220;

    // 0x141f50529: shr r9, cl
    r9 = t221;

    // 0x141f5052c: xor r9, rsi
    r9 = t222;

    // 0x141f5052f: imul r9, rdx
    r9 = t223;

    // 0x141f50533: xor r9, r11
    r9 = t224;

    // 0x141f5053d: add rbx, rax
    rbx = v11434;

    // 0x141f50540: mov rcx, r9
    rcx = v11521;

    // 0x141f50543: sub rcx, rbx
    rcx = t225;

    // 0x141f50550: add rax, rcx
    rax = t226;

    // 0x141f50553: imul rax, rdi
    rax = t227;

    // 0x141f50561: mov rsi, qword ptr [rbp - 0x40]
    rsi = v9284;

    // 0x141f50565: xor rsi, rdx
    rsi = t228;

    // 0x141f50568: imul rsi, rdx
    rsi = t229;

    // 0x141f5056c: mov rcx, rsi
    rcx = v11582;

    // 0x141f5056f: shr rcx, 0x3c
    rcx = t230;

    // 0x141f50573: mov rdi, rsi
    rdi = v11582;

    // 0x141f50576: shr rdi, 0x20
    rdi = t231;

    // 0x141f5057a: shr rdi, cl
    rdi = t232;

    // 0x141f5057d: add rax, rbx
    rax = t233;

    // 0x141f50580: xor rdi, rsi
    rdi = t234;

    // 0x141f50583: imul rdi, rdx
    rdi = t235;

    // 0x141f50587: xor rdi, qword ptr [rbp - 0x70]
    rdi = t236;

    // 0x141f5058f: mov rcx, r13
    rcx = v10412;

    // 0x141f505a6: sub rdx, rax
    rdx = t237;

    // 0x141f505a9: imul rdx, rcx
    rdx = v11672;

    // 0x141f505ad: mov rsi, rdi
    rsi = v11630;

    // 0x141f505b0: sub rsi, rax
    rsi = t238;

    // 0x141f505b3: sub rsi, rdx
    rsi = t239;

    // 0x141f505c0: mov r9, qword ptr [rbp - 0x98]
    r9 = v8613;

    // 0x141f505ce: mov rcx, r9
    rcx = v11713;

    // 0x141f505d5: mov r11, r9
    r11 = v11713;

    // 0x141f505e9: add rcx, rsi
    rcx = t240;

    // 0x141f505fa: mov r13, qword ptr [rbp - 0xa8]
    r13 = v9792;

    // 0x141f50601: imul rcx, r13
    rcx = t241;

    // 0x141f50605: lea rdi, [rdx + rcx]
    rdi = t242;

    // 0x141f50609: add rdi, rax
    rdi = t243;

    // 0x141f5060c: mov rsi, r11
    rsi = v11763;

    // 0x141f5060f: sub rsi, rax
    rsi = t244;

    // 0x141f50612: sub rsi, rdx
    rsi = t245;

    // 0x141f50615: sub rsi, rcx
    rsi = t246;

    // 0x141f50622: sub rax, rdi
    rax = t247;

    // 0x141f50625: imul rax, qword ptr [rbp - 0xc0]
    rax = v11825;

    // 0x141f5062d: sub rsi, rax
    rsi = t248;

    // 0x141f5063a: add rcx, rsi
    rcx = t249;

    // 0x141f5063d: add rdi, qword ptr [rbp - 0xb8]
    rdi = t250;

    // 0x141f50644: add rdi, rax
    rdi = t251;

    // 0x141f50659: add rdi, rax
    rdi = t252;

    // 0x141f5065c: add rdi, rcx
    rdi = v11877;

    // 0x141f50668: mov r14, r12
    r14 = v11096;

    // 0x141f5066b: mov esi, r14d
    rsi = t253;

    // 0x141f5066e: and esi, edx
    rsi = t254;

    // 0x141f50676: mov eax, r14d
    rax = t255;

    // 0x141f50679: and eax, r8d
    rax = t256;

    // 0x141f5067c: add eax, eax
    rax = t257;

    // 0x141f5067e: add r8d, r14d
    r8 = t258;

    // 0x141f50681: and r8d, edx
    r8 = t259;

    // 0x141f50684: neg eax
    rax = t260;

    // 0x141f50686: lea ecx, [r12 + rax]
    rcx = t261;

    // 0x141f5068a: add ecx, 0x4c9df9
    rcx = t262;

    // 0x141f50690: and ecx, edx
    rcx = t263;

    // 0x141f50692: mov rdi, r12
    rdi = v11096;

    // 0x141f50695: shr rdi, 0x19
    rdi = t264;

    // 0x141f50699: mov eax, edi
    rax = t265;

    // 0x141f5069b: and eax, edx
    rax = t266;

    // 0x141f5069d: mov r9, r12
    r9 = v11096;

    // 0x141f506a0: shr r9, 0x18
    r9 = t267;

    // 0x141f506a4: and r9d, 0x5b5152
    r9 = t268;

    // 0x141f506b0: seta bl
    rbx = t269;

    // 0x141f506bd: lea r8, [r15 + rsi]
    r8 = v12049;

    // 0x141f506ce: mov esi, edi
    rsi = t270;

    // 0x141f506d0: adc esi, 0x2da8a9
    rsi = t271;

    // 0x141f506d6: mov r15d, esi
    r15 = t271;

    // 0x141f506d9: sub r15d, r9d
    r15 = t272;

    // 0x141f506dc: sub r15d, ebx
    r15 = t273;

    // 0x141f506df: mov r10d, r15d
    r10 = t273;

    // 0x141f506e2: shl r15, 0x19
    r15 = t274;

    // 0x141f506e6: or rcx, r15
    rcx = t275;

    // 0x141f506e9: and r10d, edx
    r10 = t276;

    // 0x141f506ec: and esi, edx
    rsi = t277;

    // 0x141f506ee: mov rdx, r12
    rdx = v11096;

    // 0x141f506f1: shr rdx, 0x32
    rdx = t278;

    // 0x141f506f5: mov r15, r12
    r15 = v11096;

    // 0x141f506f8: shr r15, 0x31
    r15 = t279;

    // 0x141f506fc: and r15d, 0xba4
    r15 = t280;

    // 0x141f50706: or r9d, ebx
    r9 = t281;

    // 0x141f50709: sete r12b
    r12 = t282;

    // 0x141f5070d: and r12d, ebx
    r12 = t283;

    // 0x141f50718: seta bl
    rbx = t284;

    // 0x141f5071b: mov r9, qword ptr [rbp - 0x60]
    r9 = v10595;

    // 0x141f50724: or ebx, r12d
    rbx = t285;

    // 0x141f50727: or ebx, r15d
    rbx = t286;

    // 0x141f5072c: adc dx, 0
    rdx = t287;

    // 0x141f50730: sub edx, ebx
    rdx = t288;

    // 0x141f5073c: and rax, rcx
    rax = t289;

    // 0x141f5073f: add edx, 0x25d2
    rdx = t290;

    // 0x141f50745: shl rdx, 0x32
    rdx = t291;

    // 0x141f50749: or rax, rdx
    rax = t292;

    // 0x141f5074c: mov r8, rax
    r8 = v12278;

    // 0x141f50753: mov r11, qword ptr [rbp - 0xf8]
    r11 = v10141;

    // 0x141f5075a: mov eax, r11d
    rax = t293;

    // 0x141f5075d: and eax, r14d
    rax = t294;

    // 0x141f50760: add eax, eax
    rax = t295;

    // 0x141f50762: lea r12d, [r11 + r14]
    r12 = t296;

    // 0x141f50766: mov edx, r12d
    rdx = t296;

    // 0x141f50769: sub r12d, eax
    r12 = t297;

    // 0x141f5076c: mov rsi, r11
    rsi = v12298;

    // 0x141f5076f: shr rsi, 0x19
    rsi = t298;

    // 0x141f50773: and esi, edi
    rsi = t299;

    // 0x141f50775: mov rax, qword ptr [rbp - 0x10]
    rax = v11450;

    // 0x141f50779: or rax, qword ptr [rbp - 0x18]
    rax = t300;

    // 0x141f50781: mov rcx, qword ptr [rbp - 8]
    rcx = v11657;

    // 0x141f50785: or rcx, r13
    rcx = t301;

    // 0x141f50788: or rcx, rax
    rcx = t302;

    // 0x141f5078b: or rcx, qword ptr [rbp - 0x50]
    rcx = v12380;

    // 0x141f50793: mov rax, qword ptr [rbp - 0x28]
    rax = v10076;

    // 0x141f50797: sub rax, r8
    rax = t303;

    // 0x141f5079a: imul rax, rcx
    rax = t304;

    // 0x141f507a7: mov r8d, r14d
    r8 = t305;

    // 0x141f507aa: and r8d, edi
    r8 = t306;

    // 0x141f507ad: and edx, edi
    rdx = t307;

    // 0x141f507af: and r12d, edi
    r12 = t308;

    // 0x141f507b2: mov rax, r14
    rax = v11906;

    // 0x141f507b5: shr rax, 0x1a
    rax = t309;

    // 0x141f507b9: mov r10, r11
    r10 = v12298;

    // 0x141f507bc: shr r10, 0x1a
    r10 = t310;

    // 0x141f507c0: lea r9d, [r10 + rax]
    r9 = t311;

    // 0x141f507c4: and eax, edi
    rax = t312;

    // 0x141f507cb: seta bl
    rbx = t313;

    // 0x141f507d4: seta r13b
    r13 = t314;

    // 0x141f507d8: add r9d, ebx
    r9 = t315;

    // 0x141f507db: mov r8d, r9d
    r8 = t315;

    // 0x141f507de: and r8d, edi
    r8 = t316;

    // 0x141f507e1: sub r9d, esi
    r9 = t317;

    // 0x141f507e4: sub r9d, r13d
    r9 = t318;

    // 0x141f507e7: and edi, r9d
    rdi = t319;

    // 0x141f507ea: shl r9, 0x1a
    r9 = t320;

    // 0x141f507ee: or r12, r9
    r12 = t321;

    // 0x141f507f1: mov r9, r11
    r9 = v12298;

    // 0x141f507f4: shr r11, 0x33
    r11 = t322;

    // 0x141f507f8: mov rdx, r14
    rdx = v11906;

    // 0x141f507fb: shr r14, 0x33
    r14 = t323;

    // 0x141f507ff: and r11d, r14d
    r11 = t324;

    // 0x141f50802: shr r9, 0x34
    r9 = t325;

    // 0x141f50806: shr rdx, 0x34
    rdx = t326;

    // 0x141f5080f: seta cl
    rcx = t327;

    // 0x141f5081c: mov r14, qword ptr [rbp - 0x68]
    r14 = v10854;

    // 0x141f50820: mov r15, qword ptr [rbp - 0xe0]
    r15 = v11064;

    // 0x141f5082b: add r10d, ebx
    r10 = t328;

    // 0x141f50837: sete al
    rax = t329;

    // 0x141f5083a: and eax, ebx
    rax = t330;

    // 0x141f5083c: or eax, ecx
    rax = t331;

    // 0x141f50843: seta cl
    rcx = t332;

    // 0x141f50846: add esi, r13d
    rsi = t333;

    // 0x141f50849: neg esi
    rsi = t334;

    // 0x141f50853: sete dil
    rdi = t335;

    // 0x141f50857: and edi, r13d
    rdi = t336;

    // 0x141f5085a: or edi, ecx
    rdi = t337;

    // 0x141f5085c: add edi, r11d
    rdi = t338;

    // 0x141f5085f: add edx, r9d
    rdx = t339;

    // 0x141f50862: add edx, eax
    rdx = t340;

    // 0x141f50864: sub edx, edi
    rdx = t341;

    // 0x141f50870: and rax, r12
    rax = t342;

    // 0x141f50873: shl rdx, 0x34
    rdx = t343;

    // 0x141f50877: mov rcx, qword ptr [rbp - 0x58]
    rcx = v12278;

    // 0x141f5087b: sub rax, rcx
    rax = t344;

    // 0x141f5087e: add rax, rdx
    rax = t345;

    // 0x141f50881: mov rdx, qword ptr [rbp - 0x28]
    rdx = v12415;

    // 0x141f50885: add rcx, rdx
    rcx = t346;

    // 0x141f50888: sub rax, rdx
    rax = t347;

    // 0x141f5088b: mov r10, qword ptr [rbp - 0x100]
    r10 = v9960;

    // 0x141f50892: imul rax, r10
    rax = v12843;

    // 0x141f50896: add rax, rcx
    rax = t348;

    // 0x141f50899: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8402;

    // 0x141f508a0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v11885;

    // 0x141f508b5: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v10954;

    // 0x141f508c3: mov rax, qword ptr [rbp - 0x78]
    rax = v10089;

    // 0x141f508ef: mov rax, qword ptr [rbp - 0x80]
    rax = v10552;

    // 0x141f508f6: imul rax, qword ptr [rbp - 0x60]
    rax = t349;

    // 0x141f508fb: mov r8, rax
    r8 = v12971;

    // 0x141f50902: mov rdi, qword ptr [rbp - 0x30]
    rdi = v10531;

    // 0x141f50914: mov rax, qword ptr [rbp - 0xf0]
    rax = v11136;

    // 0x141f5091e: mov rbx, qword ptr [rbp - 0x18]
    rbx = v11421;

    // 0x141f50922: imul r15, rbx
    r15 = v13002;

    // 0x141f50929: mov rax, qword ptr [rbp - 0xe8]
    rax = v11521;

    // 0x141f50930: sub rax, r15
    rax = t350;

    // 0x141f5093d: add r9, rax
    r9 = t351;

    // 0x141f50940: mov r11, qword ptr [rbp - 0x10]
    r11 = v11450;

    // 0x141f50944: imul r9, r11
    r9 = t352;

    // 0x141f50955: sub rdx, r9
    rdx = t353;

    // 0x141f50958: mov rsi, qword ptr [rbp - 8]
    rsi = v11657;

    // 0x141f5095c: imul rdx, rsi
    rdx = v13060;

    // 0x141f50964: mov rcx, qword ptr [rbp - 0x70]
    rcx = v11630;

    // 0x141f50968: sub rcx, r15
    rcx = t354;

    // 0x141f5096b: sub rcx, r9
    rcx = t355;

    // 0x141f5096e: sub rcx, rdx
    rcx = t356;

    // 0x141f5097b: add rdx, rcx
    rdx = t357;

    // 0x141f5097e: mov r14, rdx
    r14 = v13113;

    // 0x141f5098b: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8996;

    // 0x141f5099d: add r13, rdx
    r13 = v13131;

    // 0x141f509a0: imul r13, rbx
    r13 = v13133;

    // 0x141f509a4: or rbx, rsi
    rbx = v13010;

    // 0x141f509a7: mov rax, r11
    rax = v13044;

    // 0x141f509aa: or rbx, r11
    rbx = t358;

    // 0x141f509bd: imul r11, rax
    r11 = t359;

    // 0x141f509c1: or rbx, r10
    rbx = t360;

    // 0x141f509c7: sub rdi, r8
    rdi = t361;

    // 0x141f509ca: imul rdi, r10
    rdi = v13198;

    // 0x141f509d2: mov rax, qword ptr [rbp - 0xa8]
    rax = v9792;

    // 0x141f509d9: or r10, rax
    r10 = t362;

    // 0x141f509dc: imul r14, rax
    r14 = t363;

    // 0x141f509e4: sub rdx, r11
    rdx = t364;

    // 0x141f509f1: add r14, rdx
    r14 = t365;

    // 0x141f509f4: imul r14, rsi
    r14 = v13255;

    // 0x141f509f8: sub rdx, r14
    rdx = t366;

    // 0x141f50a05: add rsi, rdx
    rsi = t367;

    // 0x141f50a08: add rsi, 0x4bf91
    rsi = t368;

    // 0x141f50a0f: imul rsi, rax
    rsi = t369;

    // 0x141f50a17: or rax, rcx
    rax = v13221;

    // 0x141f50a1a: mov rsi, rcx
    rsi = v13125;

    // 0x141f50a1d: or rax, rbx
    rax = t370;

    // 0x141f50a20: mov r8, qword ptr [rbp - 0x90]
    r8 = v8838;

    // 0x141f50a27: mov rcx, qword ptr [rbp - 0x28]
    rcx = v12895;

    // 0x141f50a3b: mov rdi, qword ptr [rbp - 0x78]
    rdi = v12933;

    // 0x141f50a3f: imul rdi, rax
    rdi = t371;

    // 0x141f50a43: add rbx, rdi
    rbx = t372;

    // 0x141f50a46: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8402;

    // 0x141f50a51: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v10954;

    // 0x141f50a5e: mov rbx, qword ptr [rbp - 0x130]
    rbx = v9194;

    // 0x141f50a68: mov rcx, qword ptr [rbp - 0x108]
    rcx = v10128;

    // 0x141f50a72: imul rcx, rax
    rcx = t373;

    // 0x141f50a76: add rcx, rbx
    rcx = t374;

    // 0x141f50a80: mov rcx, qword ptr [rbp - 0x98]
    rcx = v8613;

    // 0x141f50a87: mov rbx, qword ptr [rbp - 0x128]
    rbx = v9247;

    // 0x141f50a91: mov rax, qword ptr [rbp - 0x38]
    rax = v12353;

    // 0x141f50a95: or rax, rsi
    rax = v13444;

    // 0x141f50a98: imul rax, rcx
    rax = t375;

    // 0x141f50a9c: add rbx, rax
    rbx = t376;

    // 0x141f50a9f: mov rsi, rax
    rsi = v13453;

    // 0x141f50aac: sub rax, rbx
    rax = t377;

    // 0x141f50aaf: imul rax, qword ptr [rbp - 8]
    rax = v13469;

    // 0x141f50ab4: sub rcx, rsi
    rcx = t378;

    // 0x141f50ab7: add rbx, rax
    rbx = t379;

    // 0x141f50aba: sub rcx, rax
    rcx = t380;

    // 0x141f50abd: imul rcx, r10
    rcx = t381;

    // 0x141f50ac1: add rcx, rbx
    rcx = t382;

    // 0x141f50ad5: add rax, qword ptr [rbp - 0x110]
    rax = t383;

    // 0x141f50adc: imul rax, qword ptr [rbp - 0x120]
    rax = t384;

    // 0x141f50aff: add r10, rax
    r10 = t385;

    // 0x141f50b09: mov rax, qword ptr [rbp - 0x118]
    rax = v10048;

    // 0x141f50b1a: add r12, qword ptr [rbp - 0x80]
    r12 = t386;

    // 0x141f50b28: add rax, r12
    rax = t387;

    // 0x141f50b2b: add rax, qword ptr [rbp - 0x30]
    rax = t388;

    // 0x141f50b36: mov r10, rdi
    r10 = v13360;

    // 0x141f50b39: mov rax, qword ptr [rbp - 0x40]
    rax = v11763;

    // 0x141f50b40: sub rax, r9
    rax = t389;

    // 0x141f50b43: mov rsi, qword ptr [rbp - 0x48]
    rsi = v13070;

    // 0x141f50b47: sub rax, rsi
    rax = t390;

    // 0x141f50b4a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v13230;

    // 0x141f50b4e: sub rax, rdi
    rax = t391;

    // 0x141f50b51: mov rcx, rax
    rcx = v13667;

    // 0x141f50b5e: add rax, rcx
    rax = t392;

    // 0x141f50b68: add r15, r9
    r15 = t393;

    // 0x141f50b6b: add r15, rsi
    r15 = t394;

    // 0x141f50b6e: add r15, rdi
    r15 = t395;

    // 0x141f50b7b: add rcx, r15
    rcx = t396;

    // 0x141f50b7e: mov r8, qword ptr [rbp - 0xc8]
    r8 = v9909;

    // 0x141f50b89: add rcx, rax
    rcx = v13721;

    // 0x141f50ba2: mov rsi, qword ptr [rbp - 0x18]
    rsi = v13293;

    // 0x141f50ba6: sub rdx, rsi
    rdx = t397;

    // 0x141f50bb3: add rax, rdx
    rax = t398;

    // 0x141f50bb6: imul rax, qword ptr [rbp - 0xc0]
    rax = v13772;

    // 0x141f50bbe: sub rdx, rax
    rdx = t399;

    // 0x141f50bcb: add rdi, rdx
    rdi = t400;

    // 0x141f50bd2: add rcx, qword ptr [rbp - 0xb0]
    rcx = v9226;

    // 0x141f50bdc: add rcx, r11
    rcx = t401;

    // 0x141f50bdf: add rcx, r14
    rcx = t402;

    // 0x141f50be2: add rcx, rsi
    rcx = t403;

    // 0x141f50be5: add rcx, rax
    rcx = t404;

    // 0x141f50be8: add rcx, rdi
    rcx = v13846;

    // 0x141f50bf5: add rax, rcx
    rax = t405;

    // 0x141f50bf8: add rax, qword ptr [rbp - 0x20]
    rax = t406;

    // 0x141f50bfc: mov r12, r10
    r12 = v13635;

    // 0x141f50c06: pop rbp
    rbp = v7374;

    // 0x1403aee44: mov rsp, r12
    rsp = v13880;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12857;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13352;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7342;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7344;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7352;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13413;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13509;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7366;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13558;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7370;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7374;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7376;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8132;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13577;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13616;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0de6: mov rsi, rcx
    rsi = v13908;

    // 0x1401b0df3: mov r8, rcx
    r8 = v13908;

    // 0x1401b0df6: imul r8, rax
    r8 = t407;

    // 0x1401b0dfa: mov r14, r8
    r14 = v14060;

    // 0x1401b0dfd: shr r14, 0x20
    r14 = t408;

    // 0x1401b0e01: mov rcx, r8
    rcx = v14060;

    // 0x1401b0e04: shr rcx, 0x3c
    rcx = t409;

    // 0x1401b0e08: mov r15, r14
    r15 = v14066;

    // 0x1401b0e0b: shr r15, cl
    r15 = t410;

    // 0x1401b0e17: xor r15, r8
    r15 = t411;

    // 0x1401b0e1a: imul r15, rax
    r15 = t412;

    // 0x1401b0e1e: xor r15, rsi
    r15 = t413;

    // 0x1401b0e21: shr r14, cl
    r14 = t414;

    // 0x1401b0e24: xor r14, r8
    r14 = t415;

    // 0x1401b0e27: imul r14, rax
    r14 = t416;

    // 0x1401b0e2b: xor r14, rsi
    r14 = t417;

    // 0x1401b0e38: imul rcx, r14
    rcx = t418;

    // 0x1401b0e46: xor rax, rcx
    rax = t419;

    // 0x1401b0e51: sub r8, rcx
    r8 = v14159;

    // 0x1401b0e5e: imul rcx, r15
    rcx = t420;

    // 0x1401b0e69: neg rcx
    rcx = t421;

    // 0x1401b0e7b: imul rcx, r14
    rcx = t422;

    // 0x1401b0e89: xor r8, rcx
    r8 = t423;

    // 0x1401b0e96: imul rcx, r15
    rcx = t424;

    // 0x1401b0ea1: neg rcx
    rcx = t425;

    // 0x1401b0ea9: lea rdi, [rax + rdx]
    rdi = t426;

    // 0x1401b0eba: imul rcx, r14
    rcx = t427;

    // 0x1401b0ec8: xor r8, rcx
    r8 = t428;

    // 0x1401b0ecb: add r8, qword ptr [rax + rdx + 8]
    r8 = v14267;

    // 0x1401b0ed0: mov rcx, rdi
    rcx = v14255;

    // 0x14027c200: mov rax, rcx
    rax = v14282;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fef20;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t429;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t430;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t431;
    *(uint8_t*)0x7fff001fee4e = t432;
    *(uint8_t*)0x7fff001fee4d = t433;
    *(uint8_t*)0x7fff001fee4c = t434;
    *(uint8_t*)0x7fff001fee4b = t435;
    *(uint8_t*)0x7fff001fee4a = t436;
    *(uint8_t*)0x7fff001fee49 = t437;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t438;
    *(uint8_t*)0x7fff001fee76 = t439;
    *(uint8_t*)0x7fff001fee75 = t440;
    *(uint8_t*)0x7fff001fee74 = t441;
    *(uint8_t*)0x7fff001fee73 = t442;
    *(uint8_t*)0x7fff001fee72 = t443;
    *(uint8_t*)0x7fff001fee71 = t444;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t445;
    *(uint8_t*)0x7fff001fee96 = t446;
    *(uint8_t*)0x7fff001fee95 = t447;
    *(uint8_t*)0x7fff001fee94 = t448;
    *(uint8_t*)0x7fff001fee93 = t449;
    *(uint8_t*)0x7fff001fee92 = t450;
    *(uint8_t*)0x7fff001fee91 = t451;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t452;
    *(uint8_t*)0x7fff001feece = t453;
    *(uint8_t*)0x7fff001feecd = t454;
    *(uint8_t*)0x7fff001feecc = t455;
    *(uint8_t*)0x7fff001feecb = t456;
    *(uint8_t*)0x7fff001feeca = t457;
    *(uint8_t*)0x7fff001feec9 = t458;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t459;
    *(uint8_t*)0x7fff001fee26 = t460;
    *(uint8_t*)0x7fff001fee25 = t461;
    *(uint8_t*)0x7fff001fee24 = t462;
    *(uint8_t*)0x7fff001fee23 = t463;
    *(uint8_t*)0x7fff001fee22 = t464;
    *(uint8_t*)0x7fff001fee21 = t465;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t466;
    *(uint8_t*)0x7fff001fef2e = t467;
    *(uint8_t*)0x7fff001fef2d = t468;
    *(uint8_t*)0x7fff001fef2c = t469;
    *(uint8_t*)0x7fff001fef2b = t470;
    *(uint8_t*)0x7fff001fef2a = t471;
    *(uint8_t*)0x7fff001fef29 = t472;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t473;
    *(uint8_t*)0x7fff001fef3e = t474;
    *(uint8_t*)0x7fff001fef3d = t475;
    *(uint8_t*)0x7fff001fef3c = t476;
    *(uint8_t*)0x7fff001fef3b = t477;
    *(uint8_t*)0x7fff001fef3a = t478;
    *(uint8_t*)0x7fff001fef39 = t479;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t480;
    *(uint8_t*)0x7fff001fef46 = t481;
    *(uint8_t*)0x7fff001fef45 = t482;
    *(uint8_t*)0x7fff001fef44 = t483;
    *(uint8_t*)0x7fff001fef43 = t484;
    *(uint8_t*)0x7fff001fef42 = t485;
    *(uint8_t*)0x7fff001fef41 = t486;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t487;
    *(uint8_t*)0x7fff001fef66 = t488;
    *(uint8_t*)0x7fff001fef65 = t489;
    *(uint8_t*)0x7fff001fef64 = t490;
    *(uint8_t*)0x7fff001fef63 = t491;
    *(uint8_t*)0x7fff001fef62 = t492;
    *(uint8_t*)0x7fff001fef61 = t493;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t494;
    *(uint8_t*)0x7fff001fef96 = t495;
    *(uint8_t*)0x7fff001fef95 = t496;
    *(uint8_t*)0x7fff001fef94 = t497;
    *(uint8_t*)0x7fff001fef93 = t498;
    *(uint8_t*)0x7fff001fef92 = t499;
    *(uint8_t*)0x7fff001fef91 = t500;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t501;
    *(uint8_t*)0x7fff001fef9e = t502;
    *(uint8_t*)0x7fff001fef9d = t503;
    *(uint8_t*)0x7fff001fef9c = t504;
    *(uint8_t*)0x7fff001fef9b = t505;
    *(uint8_t*)0x7fff001fef9a = t506;
    *(uint8_t*)0x7fff001fef99 = t507;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t508;
    *(uint8_t*)0x7fff001fefb6 = t509;
    *(uint8_t*)0x7fff001fefb5 = t510;
    *(uint8_t*)0x7fff001fefb4 = t511;
    *(uint8_t*)0x7fff001fefb3 = t512;
    *(uint8_t*)0x7fff001fefb2 = t513;
    *(uint8_t*)0x7fff001fefb1 = t514;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1404505d1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141e2ca03: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141e2ca14: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141e82b99: push rbp
    *(uint8_t*)0x7fff001fee37 = t487;
    *(uint8_t*)0x7fff001fee36 = t488;
    *(uint8_t*)0x7fff001fee35 = t489;
    *(uint8_t*)0x7fff001fee34 = t490;
    *(uint8_t*)0x7fff001fee33 = t491;
    *(uint8_t*)0x7fff001fee32 = t492;
    *(uint8_t*)0x7fff001fee31 = t493;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e82bc0: cmp r9, rax
    *(bytes<0>*)<sym> = 0xde4257243c3b794c;

    // 0x141e82be0: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x141e82bfb: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2867;

    // 0x141e82c0c: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v2884;

    // 0x141e82c20: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v2904;

    // 0x141e82c32: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t515;
    *(uint8_t*)0x7fff001fed1e = t516;
    *(uint8_t*)0x7fff001fed1d = t517;
    *(uint8_t*)0x7fff001fed1c = t518;
    *(uint8_t*)0x7fff001fed1b = t519;
    *(uint8_t*)0x7fff001fed1a = t520;
    *(uint8_t*)0x7fff001fed19 = t521;
    *(uint64_t*)0x7fff001fed18 = v2925;

    // 0x141e82c5a: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2971;

    // 0x141e82c7a: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3004;

    // 0x141e82c85: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v3023;

    // 0x141e82d77: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v2813;

    // 0x141e82d7f: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3271;

    // 0x141e82d87: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3286;

    // 0x141e82d8f: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3301;

    // 0x141e82d97: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3316;

    // 0x141e82d9f: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3331;

    // 0x141e82da7: mov qword ptr [rbp - 0xc0], r14
    *(uint64_t*)0x7fff001fed70 = v3346;

    // 0x141e82db2: mov qword ptr [rbp - 0xb8], r13
    *(uint64_t*)0x7fff001fed78 = v3361;

    // 0x141e82dc9: cmp r9, rax
    *(bytes<0>*)<sym> = 0x198930ccbfb069d1;

    // 0x141e82dcf: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3397;

    // 0x141e82de2: cmp r9, rax
    *(bytes<0>*)<sym> = 0x198930ccbfb069d2;

    // 0x141e82de8: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3427;

    // 0x141e82e06: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3453;

    // 0x141e82e0d: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x141e82e21: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3495;

    // 0x141e82eaa: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3508;

    // 0x141e82ed0: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3567;

    // 0x141e82f1f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e82f2c: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3811;

    // 0x141e82f37: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t522;
    *(uint8_t*)0x7fff001fed5e = t523;
    *(uint8_t*)0x7fff001fed5d = t524;
    *(uint8_t*)0x7fff001fed5c = t525;
    *(uint8_t*)0x7fff001fed5b = t526;
    *(uint8_t*)0x7fff001fed5a = t527;
    *(uint8_t*)0x7fff001fed59 = t528;
    *(uint64_t*)0x7fff001fed58 = v3824;

    // 0x141e82f42: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t529;
    *(uint8_t*)0x7fff001fed56 = t530;
    *(uint8_t*)0x7fff001fed55 = t531;
    *(uint8_t*)0x7fff001fed54 = t532;
    *(uint8_t*)0x7fff001fed53 = t533;
    *(uint8_t*)0x7fff001fed52 = t534;
    *(uint8_t*)0x7fff001fed51 = t535;
    *(uint64_t*)0x7fff001fed50 = v3837;

    // 0x141e82f4d: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3850;

    // 0x141e82f58: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t536;
    *(uint8_t*)0x7fff001fed46 = t537;
    *(uint8_t*)0x7fff001fed45 = t538;
    *(uint8_t*)0x7fff001fed44 = t539;
    *(uint8_t*)0x7fff001fed43 = t540;
    *(uint8_t*)0x7fff001fed42 = t541;
    *(uint8_t*)0x7fff001fed41 = t542;
    *(uint64_t*)0x7fff001fed40 = v3863;

    // 0x141e82f66: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t543;
    *(uint8_t*)0x7fff001fed6e = t544;
    *(uint8_t*)0x7fff001fed6d = t545;
    *(uint8_t*)0x7fff001fed6c = t546;
    *(uint8_t*)0x7fff001fed6b = t547;
    *(uint8_t*)0x7fff001fed6a = t548;
    *(uint8_t*)0x7fff001fed69 = t549;
    *(uint64_t*)0x7fff001fed68 = v3876;

    // 0x141e82f7b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t550;
    *(uint8_t*)0x7fff001fed4e = t551;
    *(uint8_t*)0x7fff001fed4d = t552;
    *(uint8_t*)0x7fff001fed4c = t553;
    *(uint8_t*)0x7fff001fed4b = t554;
    *(uint8_t*)0x7fff001fed4a = t555;
    *(uint8_t*)0x7fff001fed49 = t556;
    *(uint64_t*)0x7fff001fed48 = v3891;

    // 0x141e82f90: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t557;
    *(uint8_t*)0x7fff001fedb6 = t558;
    *(uint8_t*)0x7fff001fedb5 = t559;
    *(uint8_t*)0x7fff001fedb4 = t560;
    *(uint8_t*)0x7fff001fedb3 = t561;
    *(uint8_t*)0x7fff001fedb2 = t562;
    *(uint8_t*)0x7fff001fedb1 = t563;
    *(uint64_t*)0x7fff001fedb0 = v3906;

    // 0x141e82f9b: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v3919;

    // 0x141e82fa9: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v3932;

    // 0x141e82fbb: mov qword ptr [rsi + rdi], rcx
    *(uint8_t*)0x7fff001fed07 = t564;
    *(uint8_t*)0x7fff001fed06 = t565;
    *(uint8_t*)0x7fff001fed05 = t566;
    *(uint8_t*)0x7fff001fed04 = t567;
    *(uint8_t*)0x7fff001fed03 = t568;
    *(uint8_t*)0x7fff001fed02 = t569;
    *(uint8_t*)0x7fff001fed01 = t570;
    *(uint64_t*)0x7fff001fed00 = v3904;

    // 0x141e82ff6: mov qword ptr [rsi + rdi], rcx
    *(uint8_t*)0x7fff001fed07 = t564;
    *(uint8_t*)0x7fff001fed06 = t565;
    *(uint8_t*)0x7fff001fed05 = t566;
    *(uint8_t*)0x7fff001fed04 = t567;
    *(uint8_t*)0x7fff001fed03 = t568;
    *(uint8_t*)0x7fff001fed02 = t569;
    *(uint8_t*)0x7fff001fed01 = t570;
    *(uint64_t*)0x7fff001fed00 = v3904;

    // 0x141e83018: movups xmmword ptr [r15 + rdi], xmm0
    *(uint128_t*)0x7fff001fed00 = 0xffffffffffffffff94a63ea15a7bdf48;

    // 0x141e8307e: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v4253;

    // 0x141e830a6: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v4178;

    // 0x141e830c4: mov qword ptr [rbp - 0xd0], r12
    *(uint64_t*)0x7fff001fed60 = v3889;

    // 0x141e830db: mov dword ptr [rdx + rax], r8d
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x141e83103: mov qword ptr [rdx + rdi], rcx
    *(uint8_t*)0x7fff001fed07 = t564;
    *(uint8_t*)0x7fff001fed06 = t565;
    *(uint8_t*)0x7fff001fed05 = t566;
    *(uint8_t*)0x7fff001fed04 = t567;
    *(uint8_t*)0x7fff001fed03 = t568;
    *(uint8_t*)0x7fff001fed02 = t569;
    *(uint8_t*)0x7fff001fed01 = t570;
    *(uint64_t*)0x7fff001fed00 = v3904;

    // 0x141e8312f: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0x7fff001fed07 = t571;
    *(uint8_t*)0x7fff001fed06 = t572;
    *(uint8_t*)0x7fff001fed05 = t573;
    *(uint8_t*)0x7fff001fed04 = t574;
    *(uint8_t*)0x7fff001fed03 = t575;
    *(uint8_t*)0x7fff001fed02 = t576;
    *(uint8_t*)0x7fff001fed01 = t577;
    *(uint64_t*)0x7fff001fed00 = v4472;

    // 0x141e8315e: mov qword ptr [rcx + rdi], rax
    *(uint64_t*)0x7fff001fed00 = v4520;

    // 0x141e831b1: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v4613;

    // 0x141e83295: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4866;

    // 0x141e83374: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v5123;

    // 0x141e8337b: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t578;
    *(uint8_t*)0x7fff001fede6 = t579;
    *(uint8_t*)0x7fff001fede5 = t580;
    *(uint8_t*)0x7fff001fede4 = t581;
    *(uint8_t*)0x7fff001fede3 = t582;
    *(uint8_t*)0x7fff001fede2 = t583;
    *(uint8_t*)0x7fff001fede1 = t584;
    *(uint64_t*)0x7fff001fede0 = v5138;

    // 0x141e833ce: cmp rbx, rax
    *(bytes<0>*)<sym> = t585;

    // 0x141e833d9: and eax, esi
    *(bytes<0>*)<sym> = t586;

    // 0x141e833de: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t587;
    *(uint8_t*)0x7fff001fedee = t588;
    *(uint8_t*)0x7fff001feded = t589;
    *(uint8_t*)0x7fff001fedec = t590;
    *(uint8_t*)0x7fff001fedeb = t591;
    *(uint8_t*)0x7fff001fedea = t592;
    *(uint8_t*)0x7fff001fede9 = t593;
    *(uint64_t*)0x7fff001fede8 = v5255;

    // 0x141e83417: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v4806;

    // 0x141e83424: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5350;

    // 0x141e834fd: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5601;

    // 0x141e83547: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xceccb81de3feefee;

    // 0x141e83559: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v5713;

    // 0x141e83619: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5944;

    // 0x141e8362e: cmp r8, rcx
    *(bytes<0>*)<sym> = t594;

    // 0x141e8363d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5982;

    // 0x141e8367c: mov qword ptr [rcx + r13], rdi
    *(uint64_t*)0x7fff001ff008 = v6043;

    // 0x141e83694: cmp rax, rcx
    *(bytes<0>*)<sym> = t595;

    // 0x141e836d3: cmp r13, rax
    *(bytes<0>*)<sym> = t596;

    // 0x141e8373a: mov ecx, edx
    *(bytes<0>*)<sym> = t597;

    // 0x141e83742: movzx ecx, cl
    *(bytes<0>*)<sym> = t598;
    *(bytes<0>*)<sym> = t599;

    // 0x141e83752: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t600;
    *(uint8_t*)0x7fff001fee2e = t601;
    *(uint8_t*)0x7fff001fee2d = t602;
    *(uint8_t*)0x7fff001fee2c = t603;
    *(uint8_t*)0x7fff001fee2b = t604;
    *(uint8_t*)0x7fff001fee2a = t605;
    *(uint8_t*)0x7fff001fee29 = t606;
    *(uint64_t*)0x7fff001fee28 = v6312;

    // 0x141e83793: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6381;

    // 0x141e83835: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t607;
    *(uint8_t*)0x7fff001fee46 = t608;
    *(uint8_t*)0x7fff001fee45 = t609;
    *(uint8_t*)0x7fff001fee44 = t610;
    *(uint8_t*)0x7fff001fee43 = t611;
    *(uint8_t*)0x7fff001fee42 = t612;
    *(uint8_t*)0x7fff001fee41 = t613;
    *(uint64_t*)0x7fff001fee40 = v6601;

    // 0x141e83839: mov qword ptr [r12 + 8], rsi
    *(uint64_t*)0x7fff001fee48 = v6591;

    // 0x141e838c5: mov qword ptr [r12 + 0x30], r8
    *(uint64_t*)0x7fff001fee70 = v6756;

    // 0x141e838e2: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t614;
    *(uint8_t*)0x7fff001fef2e = t615;
    *(uint8_t*)0x7fff001fef2d = t616;
    *(uint8_t*)0x7fff001fef2c = t617;
    *(uint8_t*)0x7fff001fef2b = t618;
    *(uint8_t*)0x7fff001fef2a = t619;
    *(uint8_t*)0x7fff001fef29 = t620;
    *(uint64_t*)0x7fff001fef28 = v6791;

    // 0x141e838ff: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v6826;

    // 0x141e83929: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t621;
    *(uint8_t*)0x7fff001fef9e = t622;
    *(uint8_t*)0x7fff001fef9d = t623;
    *(uint8_t*)0x7fff001fef9c = t624;
    *(uint8_t*)0x7fff001fef9b = t625;
    *(uint8_t*)0x7fff001fef9a = t626;
    *(uint8_t*)0x7fff001fef99 = t627;
    *(uint64_t*)0x7fff001fef98 = v6509;

    // 0x141e83937: movzx edx, dl
    *(bytes<0>*)<sym> = t628;
    *(bytes<0>*)<sym> = t629;

    // 0x141e8393a: or edx, r11d
    *(bytes<0>*)<sym> = t630;

    // 0x141e83951: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v6933;

    // 0x141e83959: mov qword ptr [r12 + 0x160], r8
    *(uint64_t*)0x7fff001fefa0 = v6923;

    // 0x141e839ca: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v7072;

    // 0x141e83a04: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t631;
    *(uint8_t*)0x7fff001fefde = t632;
    *(uint8_t*)0x7fff001fefdd = t633;
    *(uint8_t*)0x7fff001fefdc = t634;
    *(uint8_t*)0x7fff001fefdb = t635;
    *(uint8_t*)0x7fff001fefda = t636;
    *(uint8_t*)0x7fff001fefd9 = t637;
    *(uint64_t*)0x7fff001fefd8 = v7135;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = 0x82;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = 0xfffffffffffffda2;

    // 0x14027c238: movups xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffe5f = 0x0;
    *(uint8_t*)0x7fff001ffe5e = 0x0;
    *(uint8_t*)0x7fff001ffe5d = 0x0;
    *(uint8_t*)0x7fff001ffe5c = 0x0;
    *(uint8_t*)0x7fff001ffe5b = 0x0;
    *(uint8_t*)0x7fff001ffe5a = 0x0;
    *(uint8_t*)0x7fff001ffe59 = 0x0;
    *(uint8_t*)0x7fff001ffe58 = 0x0;
    *(uint8_t*)0x7fff001ffe57 = 0x0;
    *(uint8_t*)0x7fff001ffe56 = 0x0;
    *(uint8_t*)0x7fff001ffe55 = 0x0;
    *(uint8_t*)0x7fff001ffe54 = 0x0;
    *(uint8_t*)0x7fff001ffe53 = 0x0;
    *(uint8_t*)0x7fff001ffe52 = 0x0;
    *(uint8_t*)0x7fff001ffe51 = 0x0;
    *(uint128_t*)0x7fff001ffe50 = 0x0;

    // 0x14027c249: cmp r8, 0x40
    *(bytes<0>*)<sym> = 0x72;

    // 0x14027c261: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffe6f = 0x0;
    *(uint8_t*)0x7fff001ffe6e = 0x0;
    *(uint8_t*)0x7fff001ffe6d = 0x0;
    *(uint8_t*)0x7fff001ffe6c = 0x0;
    *(uint8_t*)0x7fff001ffe6b = 0x0;
    *(uint8_t*)0x7fff001ffe6a = 0x0;
    *(uint8_t*)0x7fff001ffe69 = 0x0;
    *(uint8_t*)0x7fff001ffe68 = 0x0;
    *(uint8_t*)0x7fff001ffe67 = 0x0;
    *(uint8_t*)0x7fff001ffe66 = 0x0;
    *(uint8_t*)0x7fff001ffe65 = 0x0;
    *(uint8_t*)0x7fff001ffe64 = 0x0;
    *(uint8_t*)0x7fff001ffe63 = 0x0;
    *(uint8_t*)0x7fff001ffe62 = 0x0;
    *(uint8_t*)0x7fff001ffe61 = 0x0;
    *(uint128_t*)0x7fff001ffe60 = 0x0;

    // 0x14027c264: movaps xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffe7f = 0x0;
    *(uint8_t*)0x7fff001ffe7e = 0x0;
    *(uint8_t*)0x7fff001ffe7d = 0x0;
    *(uint8_t*)0x7fff001ffe7c = 0x0;
    *(uint8_t*)0x7fff001ffe7b = 0x0;
    *(uint8_t*)0x7fff001ffe7a = 0x0;
    *(uint8_t*)0x7fff001ffe79 = 0x0;
    *(uint8_t*)0x7fff001ffe78 = 0x0;
    *(uint8_t*)0x7fff001ffe77 = 0x0;
    *(uint8_t*)0x7fff001ffe76 = 0x0;
    *(uint8_t*)0x7fff001ffe75 = 0x0;
    *(uint8_t*)0x7fff001ffe74 = 0x0;
    *(uint8_t*)0x7fff001ffe73 = 0x0;
    *(uint8_t*)0x7fff001ffe72 = 0x0;
    *(uint8_t*)0x7fff001ffe71 = 0x0;
    *(uint128_t*)0x7fff001ffe70 = 0x0;

    // 0x14027c26f: movaps xmmword ptr [rcx - 0x20], xmm0
    *(uint8_t*)0x7fff001ffe8f = 0x0;
    *(uint8_t*)0x7fff001ffe8e = 0x0;
    *(uint8_t*)0x7fff001ffe8d = 0x0;
    *(uint8_t*)0x7fff001ffe8c = 0x0;
    *(uint8_t*)0x7fff001ffe8b = 0x0;
    *(uint8_t*)0x7fff001ffe8a = 0x0;
    *(uint8_t*)0x7fff001ffe89 = 0x0;
    *(uint8_t*)0x7fff001ffe88 = 0x0;
    *(uint8_t*)0x7fff001ffe87 = 0x0;
    *(uint8_t*)0x7fff001ffe86 = 0x0;
    *(uint8_t*)0x7fff001ffe85 = 0x0;
    *(uint8_t*)0x7fff001ffe84 = 0x0;
    *(uint8_t*)0x7fff001ffe83 = 0x0;
    *(uint8_t*)0x7fff001ffe82 = 0x0;
    *(uint8_t*)0x7fff001ffe81 = 0x0;
    *(uint128_t*)0x7fff001ffe80 = 0x0;

    // 0x14027c273: movaps xmmword ptr [rcx - 0x10], xmm0
    *(uint8_t*)0x7fff001ffe9f = 0x0;
    *(uint8_t*)0x7fff001ffe9e = 0x0;
    *(uint8_t*)0x7fff001ffe9d = 0x0;
    *(uint8_t*)0x7fff001ffe9c = 0x0;
    *(uint8_t*)0x7fff001ffe9b = 0x0;
    *(uint8_t*)0x7fff001ffe9a = 0x0;
    *(uint8_t*)0x7fff001ffe99 = 0x0;
    *(uint8_t*)0x7fff001ffe98 = 0x0;
    *(uint8_t*)0x7fff001ffe97 = 0x0;
    *(uint8_t*)0x7fff001ffe96 = 0x0;
    *(uint8_t*)0x7fff001ffe95 = 0x0;
    *(uint8_t*)0x7fff001ffe94 = 0x0;
    *(uint8_t*)0x7fff001ffe93 = 0x0;
    *(uint8_t*)0x7fff001ffe92 = 0x0;
    *(uint8_t*)0x7fff001ffe91 = 0x0;
    *(uint128_t*)0x7fff001ffe90 = 0x0;

    // 0x14027c261: movaps xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffeaf = 0x0;
    *(uint8_t*)0x7fff001ffeae = 0x0;
    *(uint8_t*)0x7fff001ffead = 0x0;
    *(uint8_t*)0x7fff001ffeac = 0x0;
    *(uint8_t*)0x7fff001ffeab = 0x0;
    *(uint8_t*)0x7fff001ffeaa = 0x0;
    *(uint8_t*)0x7fff001ffea9 = 0x0;
    *(uint8_t*)0x7fff001ffea8 = 0x0;
    *(uint8_t*)0x7fff001ffea7 = 0x0;
    *(uint8_t*)0x7fff001ffea6 = 0x0;
    *(uint8_t*)0x7fff001ffea5 = 0x0;
    *(uint8_t*)0x7fff001ffea4 = 0x0;
    *(uint8_t*)0x7fff001ffea3 = 0x0;
    *(uint8_t*)0x7fff001ffea2 = 0x0;
    *(uint8_t*)0x7fff001ffea1 = 0x0;
    *(uint128_t*)0x7fff001ffea0 = 0x0;

    // 0x14027c264: movaps xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffebf = 0x0;
    *(uint8_t*)0x7fff001ffebe = 0x0;
    *(uint8_t*)0x7fff001ffebd = 0x0;
    *(uint8_t*)0x7fff001ffebc = 0x0;
    *(uint8_t*)0x7fff001ffebb = 0x0;
    *(uint8_t*)0x7fff001ffeba = 0x0;
    *(uint8_t*)0x7fff001ffeb9 = 0x0;
    *(uint8_t*)0x7fff001ffeb8 = 0x0;
    *(uint8_t*)0x7fff001ffeb7 = 0x0;
    *(uint8_t*)0x7fff001ffeb6 = 0x0;
    *(uint8_t*)0x7fff001ffeb5 = 0x0;
    *(uint8_t*)0x7fff001ffeb4 = 0x0;
    *(uint8_t*)0x7fff001ffeb3 = 0x0;
    *(uint8_t*)0x7fff001ffeb2 = 0x0;
    *(uint8_t*)0x7fff001ffeb1 = 0x0;
    *(uint128_t*)0x7fff001ffeb0 = 0x0;

    // 0x14027c26f: movaps xmmword ptr [rcx - 0x20], xmm0
    *(uint8_t*)0x7fff001ffecf = 0x0;
    *(uint8_t*)0x7fff001ffece = 0x0;
    *(uint8_t*)0x7fff001ffecd = 0x0;
    *(uint8_t*)0x7fff001ffecc = 0x0;
    *(uint8_t*)0x7fff001ffecb = 0x0;
    *(uint8_t*)0x7fff001ffeca = 0x0;
    *(uint8_t*)0x7fff001ffec9 = 0x0;
    *(uint8_t*)0x7fff001ffec8 = 0x0;
    *(uint8_t*)0x7fff001ffec7 = 0x0;
    *(uint8_t*)0x7fff001ffec6 = 0x0;
    *(uint8_t*)0x7fff001ffec5 = 0x0;
    *(uint8_t*)0x7fff001ffec4 = 0x0;
    *(uint8_t*)0x7fff001ffec3 = 0x0;
    *(uint8_t*)0x7fff001ffec2 = 0x0;
    *(uint8_t*)0x7fff001ffec1 = 0x0;
    *(uint128_t*)0x7fff001ffec0 = 0x0;

    // 0x14027c273: movaps xmmword ptr [rcx - 0x10], xmm0
    *(uint8_t*)0x7fff001ffedf = 0x0;
    *(uint8_t*)0x7fff001ffede = 0x0;
    *(uint8_t*)0x7fff001ffedd = 0x0;
    *(uint8_t*)0x7fff001ffedc = 0x0;
    *(uint8_t*)0x7fff001ffedb = 0x0;
    *(uint8_t*)0x7fff001ffeda = 0x0;
    *(uint8_t*)0x7fff001ffed9 = 0x0;
    *(uint8_t*)0x7fff001ffed8 = 0x0;
    *(uint8_t*)0x7fff001ffed7 = 0x0;
    *(uint8_t*)0x7fff001ffed6 = 0x0;
    *(uint8_t*)0x7fff001ffed5 = 0x0;
    *(uint8_t*)0x7fff001ffed4 = 0x0;
    *(uint8_t*)0x7fff001ffed3 = 0x0;
    *(uint8_t*)0x7fff001ffed2 = 0x0;
    *(uint8_t*)0x7fff001ffed1 = 0x0;
    *(uint128_t*)0x7fff001ffed0 = 0x0;

    // 0x14027c279: movaps xmmword ptr [r9], xmm0
    *(uint8_t*)0x7fff001ffeef = 0x0;
    *(uint8_t*)0x7fff001ffeee = 0x0;
    *(uint8_t*)0x7fff001ffeed = 0x0;
    *(uint8_t*)0x7fff001ffeec = 0x0;
    *(uint8_t*)0x7fff001ffeeb = 0x0;
    *(uint8_t*)0x7fff001ffeea = 0x0;
    *(uint8_t*)0x7fff001ffee9 = 0x0;
    *(uint8_t*)0x7fff001ffee8 = 0x0;
    *(uint8_t*)0x7fff001ffee7 = 0x0;
    *(uint8_t*)0x7fff001ffee6 = 0x0;
    *(uint8_t*)0x7fff001ffee5 = 0x0;
    *(uint8_t*)0x7fff001ffee4 = 0x0;
    *(uint8_t*)0x7fff001ffee3 = 0x0;
    *(uint8_t*)0x7fff001ffee2 = 0x0;
    *(uint8_t*)0x7fff001ffee1 = 0x0;
    *(uint128_t*)0x7fff001ffee0 = 0x0;

    // 0x14027c27d: movaps xmmword ptr [r9 + 0x10], xmm0
    *(uint8_t*)0x7fff001ffeff = 0x0;
    *(uint8_t*)0x7fff001ffefe = 0x0;
    *(uint8_t*)0x7fff001ffefd = 0x0;
    *(uint8_t*)0x7fff001ffefc = 0x0;
    *(uint8_t*)0x7fff001ffefb = 0x0;
    *(uint8_t*)0x7fff001ffefa = 0x0;
    *(uint8_t*)0x7fff001ffef9 = 0x0;
    *(uint8_t*)0x7fff001ffef8 = 0x0;
    *(uint8_t*)0x7fff001ffef7 = 0x0;
    *(uint8_t*)0x7fff001ffef6 = 0x0;
    *(uint8_t*)0x7fff001ffef5 = 0x0;
    *(uint8_t*)0x7fff001ffef4 = 0x0;
    *(uint8_t*)0x7fff001ffef3 = 0x0;
    *(uint8_t*)0x7fff001ffef2 = 0x0;
    *(uint8_t*)0x7fff001ffef1 = 0x0;
    *(uint128_t*)0x7fff001ffef0 = 0x0;

    // 0x14027c282: movaps xmmword ptr [r9 + 0x20], xmm0
    *(uint8_t*)0x7fff001fff01 = 0x0;
    *(uint128_t*)0x7fff001fff00 = 0x0;

    // 0x14027c287: movups xmmword ptr [rdx], xmm0
    *(uint8_t*)0x7fff001fff11 = 0x0;
    *(uint8_t*)0x7fff001fff10 = 0x0;
    *(uint8_t*)0x7fff001fff0f = 0x0;
    *(uint8_t*)0x7fff001fff0e = 0x0;
    *(uint8_t*)0x7fff001fff0d = 0x0;
    *(uint8_t*)0x7fff001fff0c = 0x0;
    *(uint8_t*)0x7fff001fff0b = 0x0;
    *(uint8_t*)0x7fff001fff0a = 0x0;
    *(uint8_t*)0x7fff001fff09 = 0x0;
    *(uint8_t*)0x7fff001fff08 = 0x0;
    *(uint8_t*)0x7fff001fff07 = 0x0;
    *(uint8_t*)0x7fff001fff06 = 0x0;
    *(uint8_t*)0x7fff001fff05 = 0x0;
    *(uint8_t*)0x7fff001fff04 = 0x0;
    *(uint8_t*)0x7fff001fff03 = 0x0;
    *(uint128_t*)0x7fff001fff02 = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fee48 = v7657;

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
    *(uint64_t*)0x7fff001fee70 = v7665;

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
    *(uint64_t*)0x7fff001fee88 = v7342;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t638;
    *(uint8_t*)0x7fff001fee96 = t639;
    *(uint8_t*)0x7fff001fee95 = t640;
    *(uint8_t*)0x7fff001fee94 = t641;
    *(uint8_t*)0x7fff001fee93 = t642;
    *(uint8_t*)0x7fff001fee92 = t643;
    *(uint8_t*)0x7fff001fee91 = t644;
    *(uint64_t*)0x7fff001fee90 = v7344;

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
    *(uint8_t*)0x7fff001feecf = t645;
    *(uint8_t*)0x7fff001feece = t646;
    *(uint8_t*)0x7fff001feecd = t647;
    *(uint8_t*)0x7fff001feecc = t648;
    *(uint8_t*)0x7fff001feecb = t649;
    *(uint8_t*)0x7fff001feeca = t650;
    *(uint8_t*)0x7fff001feec9 = t651;
    *(uint64_t*)0x7fff001feec8 = v7352;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v7410;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v7996;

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
    *(uint64_t*)0x7fff001fee30 = v8010;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8044;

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
    *(uint64_t*)0x7fff001fee28 = v8057;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t652;
    *(uint8_t*)0x7fff001fee26 = t653;
    *(uint8_t*)0x7fff001fee25 = t654;
    *(uint8_t*)0x7fff001fee24 = t655;
    *(uint8_t*)0x7fff001fee23 = t656;
    *(uint8_t*)0x7fff001fee22 = t657;
    *(uint8_t*)0x7fff001fee21 = t658;
    *(uint64_t*)0x7fff001fee20 = v7382;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v8119;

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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint64_t*)0x7fff001fef28 = v7513;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v8135;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t659;
    *(uint8_t*)0x7fff001fef3e = t660;
    *(uint8_t*)0x7fff001fef3d = t661;
    *(uint8_t*)0x7fff001fef3c = t662;
    *(uint8_t*)0x7fff001fef3b = t663;
    *(uint8_t*)0x7fff001fef3a = t664;
    *(uint8_t*)0x7fff001fef39 = t665;
    *(uint64_t*)0x7fff001fef38 = v7366;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t666;
    *(uint8_t*)0x7fff001fef46 = t667;
    *(uint8_t*)0x7fff001fef45 = t668;
    *(uint8_t*)0x7fff001fef44 = t669;
    *(uint8_t*)0x7fff001fef43 = t670;
    *(uint8_t*)0x7fff001fef42 = t671;
    *(uint8_t*)0x7fff001fef41 = t672;
    *(uint64_t*)0x7fff001fef40 = v7368;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7370;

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
    *(uint8_t*)0x7fff001fef67 = t673;
    *(uint8_t*)0x7fff001fef66 = t674;
    *(uint8_t*)0x7fff001fef65 = t675;
    *(uint8_t*)0x7fff001fef64 = t676;
    *(uint8_t*)0x7fff001fef63 = t677;
    *(uint8_t*)0x7fff001fef62 = t678;
    *(uint8_t*)0x7fff001fef61 = t679;
    *(uint64_t*)0x7fff001fef60 = v7374;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = v7376;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t680;
    *(uint8_t*)0x7fff001fef96 = t681;
    *(uint8_t*)0x7fff001fef95 = t682;
    *(uint8_t*)0x7fff001fef94 = t683;
    *(uint8_t*)0x7fff001fef93 = t684;
    *(uint8_t*)0x7fff001fef92 = t685;
    *(uint8_t*)0x7fff001fef91 = t686;
    *(uint64_t*)0x7fff001fef90 = v8132;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t687;
    *(uint8_t*)0x7fff001fef9e = t688;
    *(uint8_t*)0x7fff001fef9d = t689;
    *(uint8_t*)0x7fff001fef9c = t690;
    *(uint8_t*)0x7fff001fef9b = t691;
    *(uint8_t*)0x7fff001fef9a = t692;
    *(uint8_t*)0x7fff001fef99 = t693;
    *(uint64_t*)0x7fff001fef98 = v7384;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint64_t*)0x7fff001fefb0 = v7509;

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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14041df9f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8406;

    // 0x141c34931: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8439;

    // 0x141c34942: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8460;

    // 0x141f4fb35: push rbp
    *(uint8_t*)0x7fff001fee37 = t673;
    *(uint8_t*)0x7fff001fee36 = t674;
    *(uint8_t*)0x7fff001fee35 = t675;
    *(uint8_t*)0x7fff001fee34 = t676;
    *(uint8_t*)0x7fff001fee33 = t677;
    *(uint8_t*)0x7fff001fee32 = t678;
    *(uint8_t*)0x7fff001fee31 = t679;
    *(uint64_t*)0x7fff001fee30 = v7374;

    // 0x141f4fb54: cmp r13, rax
    *(bytes<0>*)<sym> = 0x776a493d7116a0fb;

    // 0x141f4fb5a: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v8540;

    // 0x141f4fb6a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x53969045ab8fa680;

    // 0x141f4fb70: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v8570;

    // 0x141f4fb80: cmp r13, rax
    *(bytes<0>*)<sym> = 0x776a493d7116a0fc;

    // 0x141f4fb86: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v8600;

    // 0x141f4fb92: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xfe;
    *(uint64_t*)0x7fff001fed98 = v8613;

    // 0x141f4fba5: cmp r13, rax
    *(bytes<0>*)<sym> = 0x9daf54f909821544;

    // 0x141f4fbab: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v8643;

    // 0x141f4fc21: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8662;

    // 0x141f4fc5c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8747;

    // 0x141f4fcd6: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x41b93d2cbe86194c;

    // 0x141f4fce3: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8996;

    // 0x141f4fcf5: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v9020;

    // 0x141f4fd2b: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v8838;

    // 0x141f4fd74: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x35;
    *(uint8_t*)0x7fff001fed06 = 0xfb;
    *(uint8_t*)0x7fff001fed05 = 0x80;
    *(uint8_t*)0x7fff001fed04 = 0x3;
    *(uint8_t*)0x7fff001fed03 = 0x12;
    *(uint8_t*)0x7fff001fed02 = 0x4d;
    *(uint8_t*)0x7fff001fed01 = 0x92;
    *(uint64_t*)0x7fff001fed00 = v9194;

    // 0x141f4fd93: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v9226;

    // 0x141f4fda3: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x92;
    *(uint64_t*)0x7fff001fed08 = v9247;

    // 0x141f4fdff: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v8402;

    // 0x141f4fe38: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t694;
    *(uint8_t*)0x7fff001fedf6 = t695;
    *(uint8_t*)0x7fff001fedf5 = t696;
    *(uint8_t*)0x7fff001fedf4 = t697;
    *(uint8_t*)0x7fff001fedf3 = t698;
    *(uint8_t*)0x7fff001fedf2 = t699;
    *(uint8_t*)0x7fff001fedf1 = t700;
    *(uint64_t*)0x7fff001fedf0 = v9284;

    // 0x141f4fe61: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t701;
    *(uint8_t*)0x7fff001fedc6 = t702;
    *(uint8_t*)0x7fff001fedc5 = t703;
    *(uint8_t*)0x7fff001fedc4 = t704;
    *(uint8_t*)0x7fff001fedc3 = t705;
    *(uint8_t*)0x7fff001fedc2 = t706;
    *(uint8_t*)0x7fff001fedc1 = t707;
    *(uint64_t*)0x7fff001fedc0 = v9380;

    // 0x141f4ff6e: and edx, esi
    *(bytes<0>*)<sym> = t708;

    // 0x141f4ff70: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t709;
    *(uint8_t*)0x7fff001fed8e = t710;
    *(uint8_t*)0x7fff001fed8d = t711;
    *(uint8_t*)0x7fff001fed8c = t712;
    *(uint8_t*)0x7fff001fed8b = t713;
    *(uint8_t*)0x7fff001fed8a = t714;
    *(uint8_t*)0x7fff001fed89 = t715;
    *(uint64_t*)0x7fff001fed88 = v9792;

    // 0x141f4ffc0: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb2f34d4ef3226ec;

    // 0x141f4ffd1: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9909;

    // 0x141f4ffea: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9947;

    // 0x141f4fff4: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9960;

    // 0x141f50001: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t716;
    *(uint8_t*)0x7fff001fed16 = t717;
    *(uint8_t*)0x7fff001fed15 = t718;
    *(uint8_t*)0x7fff001fed14 = t719;
    *(uint8_t*)0x7fff001fed13 = t720;
    *(uint8_t*)0x7fff001fed12 = t721;
    *(uint8_t*)0x7fff001fed11 = t722;
    *(uint64_t*)0x7fff001fed10 = v9985;

    // 0x141f50046: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t723;
    *(uint8_t*)0x7fff001fed26 = t724;
    *(uint8_t*)0x7fff001fed25 = t725;
    *(uint8_t*)0x7fff001fed24 = t726;
    *(uint8_t*)0x7fff001fed23 = t727;
    *(uint8_t*)0x7fff001fed22 = t728;
    *(uint8_t*)0x7fff001fed21 = t729;
    *(uint64_t*)0x7fff001fed20 = v10029;

    // 0x141f50055: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t730;
    *(uint8_t*)0x7fff001fed1e = t731;
    *(uint8_t*)0x7fff001fed1d = t732;
    *(uint8_t*)0x7fff001fed1c = t733;
    *(uint8_t*)0x7fff001fed1b = t734;
    *(uint8_t*)0x7fff001fed1a = t735;
    *(uint8_t*)0x7fff001fed19 = t736;
    *(uint64_t*)0x7fff001fed18 = v10048;

    // 0x141f5005f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x5d;
    *(uint8_t*)0x7fff001fed7e = 0xf;
    *(uint8_t*)0x7fff001fed7d = 0x9f;
    *(uint8_t*)0x7fff001fed7c = 0x3;
    *(uint8_t*)0x7fff001fed7b = 0xc3;
    *(uint8_t*)0x7fff001fed7a = 0x8a;
    *(uint8_t*)0x7fff001fed79 = 0xed;
    *(uint64_t*)0x7fff001fed78 = v10063;

    // 0x141f5006a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v10076;

    // 0x141f50072: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v10089;

    // 0x141f5007a: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v10102;

    // 0x141f50085: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t737;
    *(uint8_t*)0x7fff001fed66 = t738;
    *(uint8_t*)0x7fff001fed65 = t739;
    *(uint8_t*)0x7fff001fed64 = t740;
    *(uint8_t*)0x7fff001fed63 = t741;
    *(uint8_t*)0x7fff001fed62 = t742;
    *(uint8_t*)0x7fff001fed61 = t743;
    *(uint64_t*)0x7fff001fed60 = v10115;

    // 0x141f50093: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xfe;
    *(uint64_t*)0x7fff001fed28 = v10128;

    // 0x141f500a1: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t744;
    *(uint8_t*)0x7fff001fed3e = t745;
    *(uint8_t*)0x7fff001fed3d = t746;
    *(uint8_t*)0x7fff001fed3c = t747;
    *(uint8_t*)0x7fff001fed3b = t748;
    *(uint8_t*)0x7fff001fed3a = t749;
    *(uint8_t*)0x7fff001fed39 = t750;
    *(uint64_t*)0x7fff001fed38 = v10141;

    // 0x141f500b9: mov qword ptr [rax + r14], r15
    *(uint64_t*)0x7fff001fece0 = v9580;

    // 0x141f5019e: sub edx, eax
    *(bytes<0>*)<sym> = t751;

    // 0x141f501a0: add edx, 0xffa10999
    *(bytes<0>*)<sym> = t752;

    // 0x141f501ac: add eax, edx
    *(bytes<0>*)<sym> = t753;

    // 0x141f501ae: add eax, 0x5ef667
    *(bytes<0>*)<sym> = t754;

    // 0x141f501bd: mov dword ptr [rdx + rcx], eax
    *(uint8_t*)0x7fff001fece3 = t755;
    *(uint8_t*)0x7fff001fece2 = t756;
    *(uint8_t*)0x7fff001fece1 = t757;
    *(uint32_t*)0x7fff001fece0 = v10470;

    // 0x141f501fa: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v10531;

    // 0x141f50204: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v10552;

    // 0x141f50220: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v10595;

    // 0x141f50243: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v10630;

    // 0x141f5024b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xff;
    *(uint8_t*)0x7fff001fed5e = 0xff;
    *(uint8_t*)0x7fff001fed5d = 0xff;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0xff;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xff;
    *(uint64_t*)0x7fff001fed58 = v10649;

    // 0x141f502f9: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x96;
    *(uint8_t*)0x7fff001fedce = 0x2f;
    *(uint8_t*)0x7fff001fedcd = 0xf5;
    *(uint8_t*)0x7fff001fedcc = 0x8a;
    *(uint8_t*)0x7fff001fedcb = 0xe5;
    *(uint8_t*)0x7fff001fedca = 0x7c;
    *(uint8_t*)0x7fff001fedc9 = 0x24;
    *(uint64_t*)0x7fff001fedc8 = v10854;

    // 0x141f503b3: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x1b;
    *(uint8_t*)0x7fff001fed51 = 0xd;
    *(uint64_t*)0x7fff001fed50 = v11064;

    // 0x141f503f1: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x16;
    *(uint8_t*)0x7fff001fed46 = 0x37;
    *(uint8_t*)0x7fff001fed45 = 0xe;
    *(uint8_t*)0x7fff001fed44 = 0x35;
    *(uint8_t*)0x7fff001fed43 = 0x4e;
    *(uint8_t*)0x7fff001fed42 = 0x77;
    *(uint8_t*)0x7fff001fed41 = 0xaf;
    *(uint64_t*)0x7fff001fed40 = v11136;

    // 0x141f504d0: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0xef;
    *(uint8_t*)0x7fff001fed96 = 0x95;
    *(uint8_t*)0x7fff001fed95 = 0xe3;
    *(uint8_t*)0x7fff001fed94 = 0xd8;
    *(uint8_t*)0x7fff001fed93 = 0x69;
    *(uint8_t*)0x7fff001fed92 = 0x9;
    *(uint8_t*)0x7fff001fed91 = 0x39;
    *(uint64_t*)0x7fff001fed90 = v10954;

    // 0x141f504eb: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v11421;

    // 0x141f504fe: and ecx, edi
    *(bytes<0>*)<sym> = t758;

    // 0x141f50503: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t759;
    *(uint8_t*)0x7fff001fee26 = t760;
    *(uint8_t*)0x7fff001fee25 = t761;
    *(uint8_t*)0x7fff001fee24 = t762;
    *(uint8_t*)0x7fff001fee23 = t763;
    *(uint8_t*)0x7fff001fee22 = t764;
    *(uint8_t*)0x7fff001fee21 = t765;
    *(uint64_t*)0x7fff001fee20 = v11450;

    // 0x141f50536: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t766;
    *(uint8_t*)0x7fff001fed4e = t767;
    *(uint8_t*)0x7fff001fed4d = t768;
    *(uint8_t*)0x7fff001fed4c = t769;
    *(uint8_t*)0x7fff001fed4b = t770;
    *(uint8_t*)0x7fff001fed4a = t771;
    *(uint8_t*)0x7fff001fed49 = t772;
    *(uint64_t*)0x7fff001fed48 = v11521;

    // 0x141f5058b: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t773;
    *(uint8_t*)0x7fff001fedc6 = t774;
    *(uint8_t*)0x7fff001fedc5 = t775;
    *(uint8_t*)0x7fff001fedc4 = t776;
    *(uint8_t*)0x7fff001fedc3 = t777;
    *(uint8_t*)0x7fff001fedc2 = t778;
    *(uint8_t*)0x7fff001fedc1 = t779;
    *(uint64_t*)0x7fff001fedc0 = v11630;

    // 0x141f50598: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v11657;

    // 0x141f505f6: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0xe6;
    *(uint8_t*)0x7fff001fedf6 = 0xba;
    *(uint8_t*)0x7fff001fedf5 = 0x90;
    *(uint8_t*)0x7fff001fedf4 = 0xc5;
    *(uint8_t*)0x7fff001fedf3 = 0x49;
    *(uint8_t*)0x7fff001fedf2 = 0xbc;
    *(uint8_t*)0x7fff001fedf1 = 0xcb;
    *(uint64_t*)0x7fff001fedf0 = v11763;

    // 0x141f5065f: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t780;
    *(uint8_t*)0x7fff001fee16 = t781;
    *(uint8_t*)0x7fff001fee15 = t782;
    *(uint8_t*)0x7fff001fee14 = t783;
    *(uint8_t*)0x7fff001fee13 = t784;
    *(uint8_t*)0x7fff001fee12 = t785;
    *(uint8_t*)0x7fff001fee11 = t786;
    *(uint64_t*)0x7fff001fee10 = v11885;

    // 0x141f5066b: mov esi, r14d
    *(bytes<0>*)<sym> = t787;

    // 0x141f5066e: and esi, edx
    *(bytes<0>*)<sym> = t788;

    // 0x141f50676: mov eax, r14d
    *(bytes<0>*)<sym> = t787;

    // 0x141f50679: and eax, r8d
    *(bytes<0>*)<sym> = t789;

    // 0x141f5067c: add eax, eax
    *(bytes<0>*)<sym> = t790;

    // 0x141f5067e: add r8d, r14d
    *(bytes<0>*)<sym> = t791;

    // 0x141f50681: and r8d, edx
    *(bytes<0>*)<sym> = t792;

    // 0x141f50684: neg eax
    *(bytes<0>*)<sym> = t793;

    // 0x141f50686: lea ecx, [r12 + rax]
    *(bytes<0>*)<sym> = t794;

    // 0x141f5068a: add ecx, 0x4c9df9
    *(bytes<0>*)<sym> = t795;

    // 0x141f50690: and ecx, edx
    *(bytes<0>*)<sym> = t796;

    // 0x141f50699: mov eax, edi
    *(bytes<0>*)<sym> = t797;

    // 0x141f5069b: and eax, edx
    *(bytes<0>*)<sym> = t798;

    // 0x141f506a4: and r9d, 0x5b5152
    *(bytes<0>*)<sym> = t799;

    // 0x141f506ad: cmp ecx, r8d
    *(bytes<0>*)<sym> = t800;

    // 0x141f506b3: cmp r8d, esi
    *(bytes<0>*)<sym> = t801;

    // 0x141f506ce: mov esi, edi
    *(bytes<0>*)<sym> = t797;

    // 0x141f506d0: adc esi, 0x2da8a9
    *(bytes<0>*)<sym> = t802;

    // 0x141f506d9: sub r15d, r9d
    *(bytes<0>*)<sym> = t803;

    // 0x141f506dc: sub r15d, ebx
    *(bytes<0>*)<sym> = t804;

    // 0x141f506e9: and r10d, edx
    *(bytes<0>*)<sym> = t805;

    // 0x141f506ec: and esi, edx
    *(bytes<0>*)<sym> = t806;

    // 0x141f506fc: and r15d, 0xba4
    *(bytes<0>*)<sym> = t807;

    // 0x141f50706: or r9d, ebx
    *(bytes<0>*)<sym> = t808;

    // 0x141f5070d: and r12d, ebx
    *(bytes<0>*)<sym> = t809;

    // 0x141f50712: cmp r10d, esi
    *(bytes<0>*)<sym> = t810;

    // 0x141f5071f: movups xmmword ptr [r9 + r8], xmm0
    *(uint8_t*)0x7fff001fecef = 0xff;
    *(uint8_t*)0x7fff001fecee = 0xff;
    *(uint8_t*)0x7fff001feced = 0xff;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0xff;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xff;
    *(uint8_t*)0x7fff001fece8 = 0xff;
    *(uint8_t*)0x7fff001fece7 = 0x35;
    *(uint8_t*)0x7fff001fece6 = 0xf2;
    *(uint8_t*)0x7fff001fece5 = 0xff;
    *(uint8_t*)0x7fff001fece4 = 0xe4;
    *(uint8_t*)0x7fff001fece3 = 0xc;
    *(uint8_t*)0x7fff001fece2 = 0x51;
    *(uint8_t*)0x7fff001fece1 = 0x98;
    *(uint128_t*)0x7fff001fece0 = 0xffffffffffffffff35f2ffe40c51988a;

    // 0x141f50724: or ebx, r12d
    *(bytes<0>*)<sym> = t811;

    // 0x141f50727: or ebx, r15d
    *(bytes<0>*)<sym> = t812;

    // 0x141f5072a: cmp esi, eax
    *(bytes<0>*)<sym> = t813;

    // 0x141f50730: sub edx, ebx
    *(bytes<0>*)<sym> = t814;

    // 0x141f5073f: add edx, 0x25d2
    *(bytes<0>*)<sym> = t815;

    // 0x141f5074f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t816;
    *(uint8_t*)0x7fff001fedde = t817;
    *(uint8_t*)0x7fff001feddd = t818;
    *(uint8_t*)0x7fff001feddc = t819;
    *(uint8_t*)0x7fff001feddb = t820;
    *(uint8_t*)0x7fff001fedda = t821;
    *(uint8_t*)0x7fff001fedd9 = t822;
    *(uint64_t*)0x7fff001fedd8 = v12278;

    // 0x141f5075a: mov eax, r11d
    *(bytes<0>*)<sym> = t823;

    // 0x141f5075d: and eax, r14d
    *(bytes<0>*)<sym> = t824;

    // 0x141f50760: add eax, eax
    *(bytes<0>*)<sym> = t825;

    // 0x141f50762: lea r12d, [r11 + r14]
    *(bytes<0>*)<sym> = t826;

    // 0x141f50769: sub r12d, eax
    *(bytes<0>*)<sym> = t827;

    // 0x141f50773: and esi, edi
    *(bytes<0>*)<sym> = t828;

    // 0x141f5077d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t829;
    *(uint8_t*)0x7fff001fedfe = t830;
    *(uint8_t*)0x7fff001fedfd = t831;
    *(uint8_t*)0x7fff001fedfc = t832;
    *(uint8_t*)0x7fff001fedfb = t833;
    *(uint8_t*)0x7fff001fedfa = t834;
    *(uint8_t*)0x7fff001fedf9 = t835;
    *(uint64_t*)0x7fff001fedf8 = v12353;

    // 0x141f5078f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t836;
    *(uint8_t*)0x7fff001fedd6 = t837;
    *(uint8_t*)0x7fff001fedd5 = t838;
    *(uint8_t*)0x7fff001fedd4 = t839;
    *(uint8_t*)0x7fff001fedd3 = t840;
    *(uint8_t*)0x7fff001fedd2 = t841;
    *(uint8_t*)0x7fff001fedd1 = t842;
    *(uint64_t*)0x7fff001fedd0 = v12387;

    // 0x141f5079e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t843;
    *(uint8_t*)0x7fff001fee0e = t844;
    *(uint8_t*)0x7fff001fee0d = t845;
    *(uint8_t*)0x7fff001fee0c = t846;
    *(uint8_t*)0x7fff001fee0b = t847;
    *(uint8_t*)0x7fff001fee0a = t848;
    *(uint8_t*)0x7fff001fee09 = t849;
    *(uint64_t*)0x7fff001fee08 = v12415;

    // 0x141f507a7: mov r8d, r14d
    *(bytes<0>*)<sym> = t787;

    // 0x141f507aa: and r8d, edi
    *(bytes<0>*)<sym> = t850;

    // 0x141f507ad: and edx, edi
    *(bytes<0>*)<sym> = t851;

    // 0x141f507af: and r12d, edi
    *(bytes<0>*)<sym> = t852;

    // 0x141f507c0: lea r9d, [r10 + rax]
    *(bytes<0>*)<sym> = t853;

    // 0x141f507c4: and eax, edi
    *(bytes<0>*)<sym> = t854;

    // 0x141f507c8: cmp r8d, edx
    *(bytes<0>*)<sym> = t855;

    // 0x141f507d1: cmp r12d, edx
    *(bytes<0>*)<sym> = t856;

    // 0x141f507d8: add r9d, ebx
    *(bytes<0>*)<sym> = t857;

    // 0x141f507de: and r8d, edi
    *(bytes<0>*)<sym> = t858;

    // 0x141f507e1: sub r9d, esi
    *(bytes<0>*)<sym> = t859;

    // 0x141f507e4: sub r9d, r13d
    *(bytes<0>*)<sym> = t860;

    // 0x141f507e7: and edi, r9d
    *(bytes<0>*)<sym> = t861;

    // 0x141f507ff: and r11d, r14d
    *(bytes<0>*)<sym> = t862;

    // 0x141f5080c: cmp eax, r8d
    *(bytes<0>*)<sym> = t863;

    // 0x141f50827: mov qword ptr [rax + r14], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xd;
    *(uint64_t*)0x7fff001ff008 = v12642;

    // 0x141f5082b: add r10d, ebx
    *(bytes<0>*)<sym> = t864;

    // 0x141f50830: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = t865;

    // 0x141f5083a: and eax, ebx
    *(bytes<0>*)<sym> = t866;

    // 0x141f5083c: or eax, ecx
    *(bytes<0>*)<sym> = t867;

    // 0x141f50840: cmp edi, r8d
    *(bytes<0>*)<sym> = t868;

    // 0x141f50846: add esi, r13d
    *(bytes<0>*)<sym> = t869;

    // 0x141f50849: neg esi
    *(bytes<0>*)<sym> = t870;

    // 0x141f5084d: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = t871;

    // 0x141f50857: and edi, r13d
    *(bytes<0>*)<sym> = t872;

    // 0x141f5085a: or edi, ecx
    *(bytes<0>*)<sym> = t873;

    // 0x141f5085c: add edi, r11d
    *(bytes<0>*)<sym> = t874;

    // 0x141f5085f: add edx, r9d
    *(bytes<0>*)<sym> = t875;

    // 0x141f50862: add edx, eax
    *(bytes<0>*)<sym> = t876;

    // 0x141f50864: sub edx, edi
    *(bytes<0>*)<sym> = t877;

    // 0x141f508a4: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t878;
    *(uint8_t*)0x7fff001fee46 = t879;
    *(uint8_t*)0x7fff001fee45 = t880;
    *(uint8_t*)0x7fff001fee44 = t881;
    *(uint8_t*)0x7fff001fee43 = t882;
    *(uint8_t*)0x7fff001fee42 = t883;
    *(uint8_t*)0x7fff001fee41 = t884;
    *(uint64_t*)0x7fff001fee40 = v12867;

    // 0x141f508a7: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t885;
    *(uint8_t*)0x7fff001fee4e = t886;
    *(uint8_t*)0x7fff001fee4d = t887;
    *(uint8_t*)0x7fff001fee4c = t888;
    *(uint8_t*)0x7fff001fee4b = t889;
    *(uint8_t*)0x7fff001fee4a = t890;
    *(uint8_t*)0x7fff001fee49 = t891;
    *(uint64_t*)0x7fff001fee48 = v12857;

    // 0x141f508bf: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0xf6;
    *(uint8_t*)0x7fff001fee0e = 0xe1;
    *(uint8_t*)0x7fff001fee0d = 0xeb;
    *(uint8_t*)0x7fff001fee0c = 0xbf;
    *(uint8_t*)0x7fff001fee0b = 0xb1;
    *(uint8_t*)0x7fff001fee0a = 0xc8;
    *(uint8_t*)0x7fff001fee09 = 0xa4;
    *(uint64_t*)0x7fff001fee08 = v12895;

    // 0x141f508de: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x45;
    *(uint8_t*)0x7fff001fedbe = 0xfa;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xe4;
    *(uint8_t*)0x7fff001fedbb = 0xf0;
    *(uint8_t*)0x7fff001fedba = 0x32;
    *(uint8_t*)0x7fff001fedb9 = 0x35;
    *(uint64_t*)0x7fff001fedb8 = v12933;

    // 0x141f508fe: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t892;
    *(uint8_t*)0x7fff001fedb6 = t893;
    *(uint8_t*)0x7fff001fedb5 = t894;
    *(uint8_t*)0x7fff001fedb4 = t895;
    *(uint8_t*)0x7fff001fedb3 = t896;
    *(uint8_t*)0x7fff001fedb2 = t897;
    *(uint8_t*)0x7fff001fedb1 = t898;
    *(uint64_t*)0x7fff001fedb0 = v12971;

    // 0x141f50960: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t899;
    *(uint8_t*)0x7fff001fedee = t900;
    *(uint8_t*)0x7fff001feded = t901;
    *(uint8_t*)0x7fff001fedec = t902;
    *(uint8_t*)0x7fff001fedeb = t903;
    *(uint8_t*)0x7fff001fedea = t904;
    *(uint8_t*)0x7fff001fede9 = t905;
    *(uint64_t*)0x7fff001fede8 = v13070;

    // 0x141f509ce: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t906;
    *(uint8_t*)0x7fff001fee06 = t907;
    *(uint8_t*)0x7fff001fee05 = t908;
    *(uint8_t*)0x7fff001fee04 = t909;
    *(uint8_t*)0x7fff001fee03 = t910;
    *(uint8_t*)0x7fff001fee02 = t911;
    *(uint8_t*)0x7fff001fee01 = t912;
    *(uint64_t*)0x7fff001fee00 = v13206;

    // 0x141f509e0: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t913;
    *(uint8_t*)0x7fff001fee26 = t914;
    *(uint8_t*)0x7fff001fee25 = t915;
    *(uint8_t*)0x7fff001fee24 = t916;
    *(uint8_t*)0x7fff001fee23 = t917;
    *(uint8_t*)0x7fff001fee22 = t918;
    *(uint8_t*)0x7fff001fee21 = t919;
    *(uint64_t*)0x7fff001fee20 = v13230;

    // 0x141f50a13: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t920;
    *(uint8_t*)0x7fff001fee1e = t921;
    *(uint8_t*)0x7fff001fee1d = t922;
    *(uint8_t*)0x7fff001fee1c = t923;
    *(uint8_t*)0x7fff001fee1b = t924;
    *(uint8_t*)0x7fff001fee1a = t925;
    *(uint8_t*)0x7fff001fee19 = t926;
    *(uint64_t*)0x7fff001fee18 = v13293;

    // 0x141f50a4d: mov qword ptr [rdi + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t927;
    *(uint8_t*)0x7fff001fee76 = t928;
    *(uint8_t*)0x7fff001fee75 = t929;
    *(uint8_t*)0x7fff001fee74 = t930;
    *(uint8_t*)0x7fff001fee73 = t931;
    *(uint8_t*)0x7fff001fee72 = t932;
    *(uint8_t*)0x7fff001fee71 = t933;
    *(uint64_t*)0x7fff001fee70 = v13352;

    // 0x141f50a79: mov qword ptr [rdi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t934;
    *(uint8_t*)0x7fff001fef2e = t935;
    *(uint8_t*)0x7fff001fef2d = t936;
    *(uint8_t*)0x7fff001fef2c = t937;
    *(uint8_t*)0x7fff001fef2b = t938;
    *(uint8_t*)0x7fff001fef2a = t939;
    *(uint8_t*)0x7fff001fef29 = t940;
    *(uint64_t*)0x7fff001fef28 = v13413;

    // 0x141f50ac4: mov qword ptr [rdi + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t941;
    *(uint8_t*)0x7fff001fef36 = t942;
    *(uint8_t*)0x7fff001fef35 = t943;
    *(uint8_t*)0x7fff001fef34 = t944;
    *(uint8_t*)0x7fff001fef33 = t945;
    *(uint8_t*)0x7fff001fef32 = t946;
    *(uint8_t*)0x7fff001fef31 = t947;
    *(uint64_t*)0x7fff001fef30 = v13509;

    // 0x141f50b02: mov qword ptr [rdi + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t948;
    *(uint8_t*)0x7fff001fef46 = t949;
    *(uint8_t*)0x7fff001fef45 = t950;
    *(uint8_t*)0x7fff001fef44 = t951;
    *(uint8_t*)0x7fff001fef43 = t952;
    *(uint8_t*)0x7fff001fef42 = t953;
    *(uint8_t*)0x7fff001fef41 = t954;
    *(uint64_t*)0x7fff001fef40 = v13558;

    // 0x141f50b10: mov qword ptr [rdi + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t955;
    *(uint8_t*)0x7fff001fef9e = t956;
    *(uint8_t*)0x7fff001fef9d = t957;
    *(uint8_t*)0x7fff001fef9c = t958;
    *(uint8_t*)0x7fff001fef9b = t959;
    *(uint8_t*)0x7fff001fef9a = t960;
    *(uint8_t*)0x7fff001fef99 = t961;
    *(uint64_t*)0x7fff001fef98 = v13577;

    // 0x141f50b2f: mov qword ptr [rdi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t962;
    *(uint8_t*)0x7fff001fefb6 = t963;
    *(uint8_t*)0x7fff001fefb5 = t964;
    *(uint8_t*)0x7fff001fefb4 = t965;
    *(uint8_t*)0x7fff001fefb3 = t966;
    *(uint8_t*)0x7fff001fefb2 = t967;
    *(uint8_t*)0x7fff001fefb1 = t968;
    *(uint64_t*)0x7fff001fefb0 = v13616;

    // 0x141f50b8c: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t969;
    *(uint8_t*)0x7fff001fefde = t970;
    *(uint8_t*)0x7fff001fefdd = t971;
    *(uint8_t*)0x7fff001fefdc = t972;
    *(uint8_t*)0x7fff001fefdb = t973;
    *(uint8_t*)0x7fff001fefda = t974;
    *(uint8_t*)0x7fff001fefd9 = t975;
    *(uint64_t*)0x7fff001fefd8 = v13735;

    // 0x1403aee47: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xee;
    *(uint64_t*)0x7fff001fee38 = 0x1403aee4c;

    // 0x1403aee54: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xee;
    *(uint64_t*)0x7fff001feff8 = 0x1403aee58;

    // 0x1401b0ddb: push r15
    *(uint8_t*)0x7fff001feff7 = t976;
    *(uint8_t*)0x7fff001feff6 = t977;
    *(uint8_t*)0x7fff001feff5 = t978;
    *(uint8_t*)0x7fff001feff4 = t979;
    *(uint8_t*)0x7fff001feff3 = t980;
    *(uint8_t*)0x7fff001feff2 = t981;
    *(uint8_t*)0x7fff001feff1 = t982;
    *(uint64_t*)0x7fff001feff0 = v13944;

    // 0x1401b0ddd: push r14
    *(uint8_t*)0x7fff001fefef = t983;
    *(uint8_t*)0x7fff001fefee = t984;
    *(uint8_t*)0x7fff001fefed = t985;
    *(uint8_t*)0x7fff001fefec = t986;
    *(uint8_t*)0x7fff001fefeb = t987;
    *(uint8_t*)0x7fff001fefea = t988;
    *(uint8_t*)0x7fff001fefe9 = t989;
    *(uint64_t*)0x7fff001fefe8 = v13920;

    // 0x1401b0ddf: push rsi
    *(uint8_t*)0x7fff001fefe7 = t990;
    *(uint8_t*)0x7fff001fefe6 = t991;
    *(uint8_t*)0x7fff001fefe5 = t992;
    *(uint8_t*)0x7fff001fefe4 = t993;
    *(uint8_t*)0x7fff001fefe3 = t994;
    *(uint8_t*)0x7fff001fefe2 = t995;
    *(uint8_t*)0x7fff001fefe1 = t996;
    *(uint64_t*)0x7fff001fefe0 = v13928;

    // 0x1401b0de0: push rdi
    *(uint8_t*)0x7fff001fefdf = t997;
    *(uint8_t*)0x7fff001fefde = t998;
    *(uint8_t*)0x7fff001fefdd = t999;
    *(uint8_t*)0x7fff001fefdc = t1000;
    *(uint8_t*)0x7fff001fefdb = t1001;
    *(uint8_t*)0x7fff001fefda = t1002;
    *(uint8_t*)0x7fff001fefd9 = t1003;
    *(uint64_t*)0x7fff001fefd8 = v13960;

    // 0x1401b0de1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t1004;
    *(uint8_t*)0x7fff001fefd6 = t1005;
    *(uint8_t*)0x7fff001fefd5 = t1006;
    *(uint8_t*)0x7fff001fefd4 = t1007;
    *(uint8_t*)0x7fff001fefd3 = t1008;
    *(uint8_t*)0x7fff001fefd2 = t1009;
    *(uint8_t*)0x7fff001fefd1 = t1010;
    *(uint64_t*)0x7fff001fefd0 = v13958;

    // 0x1401b0e0e: test rdx, rdx
    *(bytes<0>*)<sym> = v13964;

    // 0x1401b0e6c: lock add qword ptr [r9 + rcx], r8
    *(uint8_t*)0x6ce765acb79cbefe = 0x0;
    *(uint8_t*)0x6ce765acb79cbefd = 0x0;
    *(uint8_t*)0x6ce765acb79cbefc = 0x0;
    *(uint8_t*)0x6ce765acb79cbefb = 0x0;
    *(uint8_t*)0x6ce765acb79cbefa = 0x0;
    *(uint8_t*)0x6ce765acb79cbef9 = 0x0;
    *(uint8_t*)0x6ce765acb79cbef8 = 0x0;
    *(uint64_t*)0x6ce765acb79cbef7 = v14166;

    // 0x1401b0ea4: lock sub qword ptr [r9 + rcx], r8
    *(uint8_t*)0xbd3692db420d234e = t1011;
    *(uint8_t*)0xbd3692db420d234d = t1012;
    *(uint8_t*)0xbd3692db420d234c = t1013;
    *(uint8_t*)0xbd3692db420d234b = t1014;
    *(uint8_t*)0xbd3692db420d234a = t1015;
    *(uint8_t*)0xbd3692db420d2349 = t1016;
    *(uint8_t*)0xbd3692db420d2348 = t1017;
    *(uint64_t*)0xbd3692db420d2347 = t1018;

    // 0x1401b0ed5: call 0x14027c200
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1b;
    *(uint8_t*)0x7fff001fefa9 = 0xe;
    *(uint64_t*)0x7fff001fefa8 = 0x1401b0eda;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t1019;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t1020;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fefa7 = t1021;
    *(uint8_t*)0x7fff001fefa6 = t1022;
    *(uint8_t*)0x7fff001fefa5 = t1023;
    *(uint8_t*)0x7fff001fefa4 = t1024;
    *(uint8_t*)0x7fff001fefa3 = t1025;
    *(uint8_t*)0x7fff001fefa2 = t1026;
    *(uint8_t*)0x7fff001fefa1 = t1027;
    *(uint64_t*)0x7fff001fefa0 = v14255;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x27;
    *(uint8_t*)0x7fff001fef99 = 0xc3;
    *(uint64_t*)0x7fff001fef98 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fef97 = 0x1;
    *(uint8_t*)0x7fff001fef96 = 0x1;
    *(uint8_t*)0x7fff001fef95 = 0x1;
    *(uint8_t*)0x7fff001fef94 = 0x1;
    *(uint8_t*)0x7fff001fef93 = 0x1;
    *(uint8_t*)0x7fff001fef92 = 0x1;
    *(uint8_t*)0x7fff001fef91 = 0x1;
    *(uint64_t*)0x7fff001fef90 = v14307;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fef8f = t1028;
    *(uint8_t*)0x7fff001fef8e = t1029;
    *(uint8_t*)0x7fff001fef8d = t1030;
    *(uint8_t*)0x7fff001fef8c = t1031;
    *(uint8_t*)0x7fff001fef8b = t1032;
    *(uint8_t*)0x7fff001fef8a = t1033;
    *(uint8_t*)0x7fff001fef89 = t1034;
    *(uint64_t*)0x7fff001fef88 = v14274;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v14309;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fef7f = t1035;
    *(uint8_t*)0x7fff001fef7e = t1036;
    *(uint8_t*)0x7fff001fef7d = t1037;
    *(uint8_t*)0x7fff001fef7c = t1038;
    *(uint8_t*)0x7fff001fef7b = t1039;
    *(uint8_t*)0x7fff001fef7a = t1040;
    *(uint8_t*)0x7fff001fef79 = t1041;
    *(uint64_t*)0x7fff001fef78 = v14282;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fef77 = t1042;
    *(uint8_t*)0x7fff001fef76 = t1043;
    *(uint8_t*)0x7fff001fef75 = t1044;
    *(uint8_t*)0x7fff001fef74 = t1045;
    *(uint8_t*)0x7fff001fef73 = t1046;
    *(uint8_t*)0x7fff001fef72 = t1047;
    *(uint8_t*)0x7fff001fef71 = t1048;
    *(uint64_t*)0x7fff001fef70 = v14303;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x27;
    *(uint8_t*)0x7fff001fef39 = 0xc3;
    *(uint64_t*)0x7fff001fef38 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v14257;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x3;
    *(uint8_t*)0x7fff001fef21 = 0x6;
    *(uint8_t*)0x7fff001fef20 = 0xa9;
    *(uint32_t*)0x7fff001fef20 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fef27 = 0x2;
    *(uint8_t*)0x7fff001fef26 = 0x10;
    *(uint8_t*)0x7fff001fef25 = 0x8;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint32_t*)0x7fff001fef24 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fef2b = 0x7f;
    *(uint8_t*)0x7fff001fef2a = 0xba;
    *(uint8_t*)0x7fff001fef29 = 0xe3;
    *(uint32_t*)0x7fff001fef28 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fef2f = 0xbf;
    *(uint8_t*)0x7fff001fef2e = 0xeb;
    *(uint8_t*)0x7fff001fef2d = 0xfb;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint32_t*)0x7fff001fef2c = 0xbfebfbff;
```
