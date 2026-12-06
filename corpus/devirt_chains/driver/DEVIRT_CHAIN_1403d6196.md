# Devirtualized pseudocode — chain driver_1403d6196

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d6196` |
| seed | `0x3e6812222a192f61` |
| insns_emulated | `1193` |
| expected_insns | `1049` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1069 |
| raw mem_writes | 1404 |
| stmts after lifting | 2473 |
| constant-only writes before fold | 1425 |
| constant-only writes after fold  | 1425 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 818 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x21ad7d4647644a01
   r13 = 0x0
   rsp = 0x7fff001fee10
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v3086 + v3381)
    t2 = (v4878 ^ v4874)
    t3 = (v4880 * v4874)
    t4 = (v4891 >> 0x3c)
    t5 = (v4917 >> 0xc)
    t6 = zext<?>(v4928)
    t7 = (v4921 >> (zext<64>(extract<7:0>(v4893)) & 0x3f))
    t8 = (v4931 ^ v4887)
    t9 = (v4971 * v4874)
   t10 = (v4984 ^ v4982)
   t11 = (v4986 * v4982)
   t12 = (v4997 >> 0x3c)
   t13 = (v5006 >> 0xc)
   t14 = zext<?>(v5017)
   t15 = (v5010 >> (zext<64>(extract<7:0>(v4999)) & 0x3f))
   t16 = (v5020 ^ v4993)
   t17 = (v5027 * v4982)
   t18 = (v4978 ^ v5034)
   t19 = (v5045 ^ v5038)
   t20 = (v5056 ^ v5054)
   t21 = (v5058 * v5054)
   t22 = (v5069 >> 0x3c)
   t23 = (v5078 >> 0xc)
   t24 = zext<?>(v5089)
   t25 = (v5082 >> (zext<64>(extract<7:0>(v5071)) & 0x3f))
   t26 = (v5092 ^ v5065)
   t27 = (v5099 * v5054)
   t28 = (v5106 ^ v5034)
   t29 = (v5117 ^ v5110)
   t30 = (v5119 | v5047)
   t31 = concat(extract<63:8>(v5166), ((v5171 == 1) ? 0x1 : 0x0))
   t32 = (v5177 ^ v5175)
   t33 = (v5179 * v5175)
   t34 = (v5190 >> 0x3c)
   t35 = (v5199 >> 0xc)
   t36 = zext<?>(v5210)
   t37 = (v5203 >> (zext<64>(extract<7:0>(v5192)) & 0x3f))
   t38 = (v5213 ^ v5186)
   t39 = (v5220 * v5175)
   t40 = concat(0x0, (0x1 & ((v5171 == 1) ? 0x1 : 0x0)))
   t41 = (v5227 ^ v5034)
   t42 = concat(0x0, ((v5255 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v5262)
   t44 = zext<?>(v5265)
   t45 = (v5288 ^ v5286)
   t46 = (v5290 * v5286)
   t47 = (v5301 >> 0x3c)
   t48 = (v5310 >> 0xc)
   t49 = zext<?>(v5323)
   t50 = (v5316 >> (zext<64>(extract<7:0>(v5303)) & 0x3f))
   t51 = (v5326 ^ v5312)
   t52 = (v5333 * v5286)
   t53 = (v5340 ^ v5034)
   t54 = (v5370 - v5362)
   t55 = (v5380 + v5372)
   t56 = (v5382 * v5273)
   t57 = (v5390 + v5362)
   t58 = (v5408 ^ v5404)
   t59 = (v5410 * v5404)
   t60 = (v5421 >> 0x3c)
   t61 = (v5447 >> 0x20)
   t62 = zext<?>(v5458)
   t63 = (v5451 >> (zext<64>(extract<7:0>(v5423)) & 0x3f))
   t64 = (v5461 ^ v5417)
   t65 = (v5468 * v5404)
   t66 = (v5481 ^ v5479)
   t67 = (v5483 * v5479)
   t68 = (v5494 >> 0x3c)
   t69 = (v5503 >> 0x20)
   t70 = zext<?>(v5514)
   t71 = (v5507 >> (zext<64>(extract<7:0>(v5496)) & 0x3f))
   t72 = (v5517 ^ v5490)
   t73 = (v5524 * v5479)
   t74 = (v5531 ^ v5475)
   t75 = (v5542 ^ v5535)
   t76 = (v5553 ^ v5551)
   t77 = (v5555 * v5551)
   t78 = (v5566 >> 0x3c)
   t79 = (v5575 >> 0x20)
   t80 = zext<?>(v5586)
   t81 = (v5579 >> (zext<64>(extract<7:0>(v5568)) & 0x3f))
   t82 = (v5589 ^ v5562)
   t83 = (v5596 * v5551)
   t84 = (v5603 ^ v5475)
   t85 = (v5614 ^ v5607)
   t86 = (v5645 - v5402)
   t87 = (v5616 | v5544)
   t88 = concat(extract<63:8>(v5544), ((v5688 == 1) ? 0x1 : 0x0))
   t89 = (v5694 ^ v5692)
   t90 = (v5696 * v5692)
   t91 = (v5707 >> 0x3c)
   t92 = (v5716 >> 0x20)
   t93 = zext<?>(v5727)
   t94 = (v5720 >> (zext<64>(extract<7:0>(v5709)) & 0x3f))
   t95 = concat(extract<63:8>(v5544), (((v5688 == 1) ? 0x1 : 0x0) & 0x1))
   t96 = (v5730 ^ v5703)
   t97 = (v5744 * v5692)
   t98 = (v5751 ^ v5475)
   t99 = concat(0x0, ((v5770 == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v5777)
  t101 = zext<?>(v5780)
  t102 = (v5803 ^ v5801)
  t103 = (v5805 * v5801)
  t104 = (v5816 >> 0x3c)
  t105 = (v5825 >> 0x20)
  t106 = zext<?>(v5838)
  t107 = (v5831 >> (zext<64>(extract<7:0>(v5818)) & 0x3f))
  t108 = (v5841 ^ v5827)
  t109 = (v5848 * v5801)
  t110 = (v5855 ^ v5475)
  t111 = (v5877 - v5402)
  t112 = (v5879 - v5679)
  t113 = (v5895 + v5887)
  t114 = (v5909 ^ v5905)
  t115 = (v5911 * v5905)
  t116 = (v5922 >> 0x3c)
  t117 = concat(extract<63:8>(v5402), 0x86)
  t118 = zext<?>(v5935)
  t119 = (v5931 >> 0x6)
  t120 = zext<?>(v5945)
  t121 = (v5938 >> (zext<64>(extract<7:0>(v5924)) & 0x3f))
  t122 = (v5948 ^ v5918)
  t123 = (v5955 * v5905)
  t124 = (v5968 ^ v5966)
  t125 = (v5970 * v5966)
  t126 = (v5981 >> 0x3c)
  t127 = zext<?>(v5992)
  t128 = (v5990 >> 0x6)
  t129 = zext<?>(v6002)
  t130 = (v5995 >> (zext<64>(extract<7:0>(v5983)) & 0x3f))
  t131 = (v6005 ^ v5977)
  t132 = (v6012 * v5966)
  t133 = (v6019 ^ v5962)
  t134 = (v6030 ^ v6023)
  t135 = (v6041 ^ v6039)
  t136 = (v6043 * v6039)
  t137 = (v6054 >> 0x3c)
  t138 = zext<?>(v6065)
  t139 = (v6063 >> 0x6)
  t140 = zext<?>(v6075)
  t141 = (v6068 >> (zext<64>(extract<7:0>(v6056)) & 0x3f))
  t142 = (v6078 ^ v6050)
  t143 = (v6085 * v6039)
  t144 = (v6092 ^ v5962)
  t145 = (v6103 ^ v6096)
  t146 = (v6105 | v6032)
  t147 = (v6121 ^ v6119)
  t148 = (v6123 * v6119)
  t149 = (v6134 >> 0x3c)
  t150 = zext<?>(v6147)
  t151 = (v6143 >> 0x6)
  t152 = zext<?>(v6157)
  t153 = (v6150 >> (zext<64>(extract<7:0>(v6136)) & 0x3f))
  t154 = (v6160 ^ v6145)
  t155 = (v6167 * v6119)
  t156 = (v6174 ^ v5962)
  t157 = (v6185 ^ v6178)
  t158 = (v5897 * v5788)
  t159 = (v5679 + v6194)
  t160 = (v6209 + v6211)
  t161 = (v6221 - v6213)
  t162 = (v6187 | v6112)
  t163 = concat(0x0, ((v6249 == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v6279)
  t165 = zext<?>(v6298)
  t166 = (v6353 - v6211)
  t167 = (v6355 - v5679)
  t168 = (v6363 - v6194)
  t169 = (v6387 + v6379)
  t170 = (v6213 + v2792)
  t171 = (v6413 + v6405)
  t172 = (v6448 + v6446)
  t173 = (v6471 | v6478)
  t174 = (v6480 | v6487)
  t175 = (v6489 | v6460)
  t176 = (v6460 | v6487)
  t177 = (v6510 * v6450)
  t178 = (v6533 - v6516)
  t179 = (v6549 + v6541)
  t180 = (v6514 - v6516)
  t181 = (v6563 - v6559)
  t182 = (v6579 * v6478)
  t183 = (v6587 + v3036)
  t184 = (v6589 - v6559)
  t185 = (v6597 - v6516)
  t186 = (v6605 - v6581)
  t187 = (v6613 + v6446)
  t188 = (v6631 + v6516)
  t189 = (v6639 + v6559)
  t190 = (v6571 - v6581)
  t191 = (v6647 + v6581)
  t192 = (v6691 + v6683)
  t193 = (v6766 * v6745)
  t194 = (v6774 - v6768)
  t195 = (v6745 - v6768)
  t196 = (v6798 + v6802)
  t197 = (v6790 - v6802)
  t198 = (v6814 * v6844)
  t199 = (v6851 + v6806)
  t200 = (v6883 - v6629)
  t201 = (v6885 - v6876)
  t202 = (v6903 + v6901)
  t203 = (v6913 * v6905)
  t204 = (v6936 + v6922)
  t205 = (v7021 | v6800)
  t206 = (v7023 * v7013)
  t207 = (v6991 - v7032)
  t208 = (v7013 - v7032)
  t209 = (v7005 - v7032)
  t210 = (v7032 + v3551)
  t211 = (v7036 * v6585)
  t212 = (v7044 - v7068)
  t213 = (v7052 - v7068)
  t214 = (v7060 + v7068)
  t215 = (v7223 & 0xffffffffffffff00)
  t216 = (v7219 | v7225)
  t217 = (v7239 * v7232)
  t218 = (v7245 * v7232)
  t219 = (v7247 + v7221)
  t220 = (v7290 | v7297)
  t221 = (v7299 | v6824)
  t222 = (v7313 * v7251)
  t223 = (v7320 + v7241)
  t224 = (v7343 * v7345)
  t225 = (v7345 - v7263)
  t226 = (v7351 + v7359)
  t227 = (v7361 * v6512)
  t228 = (v7263 + v7363)
  t229 = -(v7367)
  t230 = (v7371 + v7359)
  t231 = (v7359 - v7381)
  t232 = (v7347 + v7385)
  t233 = (v7393 - v7263)
  t234 = (v7371 + v7385)
  t235 = (v7385 + v7351)
  t236 = (v7401 - v7363)
  t237 = (v7417 - v7363)
  t238 = (v7381 + v7367)
  t239 = (v7425 * v7449)
  t240 = (v7409 - v7451)
  t241 = (v7433 - v7451)
  t242 = (v7441 + v7451)
  t243 = (v7501 + v7493)
  t244 = (v7560 - v7552)
  t245 = (v7570 + v7562)
  t246 = (v7572 * v7297)
  t247 = (v7586 - v7552)
  t248 = (v7588 - v7582)
  t249 = (v7604 + v7596)
  t250 = (v7606 * v7449)
  t251 = (v7622 - v7582)
  t252 = (v7630 - v7614)
  t253 = (v7648 + v7646)
  t254 = (v7658 + v7582)
  t255 = (v7666 + v7614)
  t256 = (v7682 + v7674)
  t257 = (v7751 * v7580)
  t258 = (v7743 - v7759)
  t259 = (v7771 + v7763)
  t260 = (v7763 - v7781)
  t261 = (v7793 + v7785)
  t262 = (v7795 * v7618)
  t263 = (v7785 - v7803)
  t264 = (v7815 + v7807)
  t265 = (v7837 + v7829)
  t266 = (v7859 + v7759)
  t267 = (v7867 + v7781)
  t268 = (v7875 + v7803)
  t269 = (v7907 + v7899)
  t270 = (v7909 + v6427)
  t271 = (v8007 * v8222)
  t272 = (v8228 >> 0x20)
  t273 = (v8237 >> 0x3c)
  t274 = (v8230 >> (zext<64>(extract<7:0>(v8239)) & 0x3f))
  t275 = (v8246 ^ v8224)
  t276 = (v8255 * v8222)
  t277 = (v8262 ^ v8218)
  t278 = (v8273 * v8266)
  t279 = (v8279 ^ v8275)
  t280 = concat(extract<63:8>(v8281), 0x0)
  t281 = concat(extract<63:8>(v8281), 0x8)
  t282 = extract<63:56>(v2048)
  t283 = extract<55:48>(v2048)
  t284 = extract<47:40>(v2048)
  t285 = extract<39:32>(v2048)
  t286 = extract<31:24>(v2048)
  t287 = extract<23:16>(v2048)
  t288 = extract<15:8>(v2048)
  t289 = extract<63:56>(v2050)
  t290 = extract<55:48>(v2050)
  t291 = extract<47:40>(v2050)
  t292 = extract<39:32>(v2050)
  t293 = extract<31:24>(v2050)
  t294 = extract<23:16>(v2050)
  t295 = extract<15:8>(v2050)
  t296 = extract<63:56>(v2054)
  t297 = extract<55:48>(v2054)
  t298 = extract<47:40>(v2054)
  t299 = extract<39:32>(v2054)
  t300 = extract<31:24>(v2054)
  t301 = extract<23:16>(v2054)
  t302 = extract<15:8>(v2054)
  t303 = extract<63:56>(v2058)
  t304 = extract<55:48>(v2058)
  t305 = extract<47:40>(v2058)
  t306 = extract<39:32>(v2058)
  t307 = extract<31:24>(v2058)
  t308 = extract<23:16>(v2058)
  t309 = extract<15:8>(v2058)
  t310 = extract<63:56>(v2056)
  t311 = extract<55:48>(v2056)
  t312 = extract<47:40>(v2056)
  t313 = extract<39:32>(v2056)
  t314 = extract<31:24>(v2056)
  t315 = extract<23:16>(v2056)
  t316 = extract<15:8>(v2056)
  t317 = extract<63:56>(v2051)
  t318 = extract<55:48>(v2051)
  t319 = extract<47:40>(v2051)
  t320 = extract<39:32>(v2051)
  t321 = extract<31:24>(v2051)
  t322 = extract<23:16>(v2051)
  t323 = extract<15:8>(v2051)
  t324 = extract<63:56>(v2053)
  t325 = extract<55:48>(v2053)
  t326 = extract<47:40>(v2053)
  t327 = extract<39:32>(v2053)
  t328 = extract<31:24>(v2053)
  t329 = extract<23:16>(v2053)
  t330 = extract<15:8>(v2053)
  t331 = extract<63:56>(v2055)
  t332 = extract<55:48>(v2055)
  t333 = extract<47:40>(v2055)
  t334 = extract<39:32>(v2055)
  t335 = extract<31:24>(v2055)
  t336 = extract<23:16>(v2055)
  t337 = extract<15:8>(v2055)
  t338 = extract<63:56>(v2057)
  t339 = extract<55:48>(v2057)
  t340 = extract<47:40>(v2057)
  t341 = extract<39:32>(v2057)
  t342 = extract<31:24>(v2057)
  t343 = extract<23:16>(v2057)
  t344 = extract<15:8>(v2057)
  t345 = extract<63:56>(v2403)
  t346 = extract<55:48>(v2403)
  t347 = extract<47:40>(v2403)
  t348 = extract<39:32>(v2403)
  t349 = extract<31:24>(v2403)
  t350 = extract<23:16>(v2403)
  t351 = extract<15:8>(v2403)
  t352 = extract<63:56>(v2059)
  t353 = extract<55:48>(v2059)
  t354 = extract<47:40>(v2059)
  t355 = extract<39:32>(v2059)
  t356 = extract<31:24>(v2059)
  t357 = extract<23:16>(v2059)
  t358 = extract<15:8>(v2059)
  t359 = extract<63:56>(v2049)
  t360 = extract<55:48>(v2049)
  t361 = extract<47:40>(v2049)
  t362 = extract<39:32>(v2049)
  t363 = extract<31:24>(v2049)
  t364 = extract<23:16>(v2049)
  t365 = extract<15:8>(v2049)
  t366 = extract<63:56>(v2805)
  t367 = extract<55:48>(v2805)
  t368 = extract<47:40>(v2805)
  t369 = extract<39:32>(v2805)
  t370 = extract<31:24>(v2805)
  t371 = extract<23:16>(v2805)
  t372 = extract<15:8>(v2805)
  t373 = extract<63:56>(v2818)
  t374 = extract<55:48>(v2818)
  t375 = extract<47:40>(v2818)
  t376 = extract<39:32>(v2818)
  t377 = extract<31:24>(v2818)
  t378 = extract<23:16>(v2818)
  t379 = extract<15:8>(v2818)
  t380 = extract<63:56>(v2938)
  t381 = extract<55:48>(v2938)
  t382 = extract<47:40>(v2938)
  t383 = extract<39:32>(v2938)
  t384 = extract<31:24>(v2938)
  t385 = extract<23:16>(v2938)
  t386 = extract<15:8>(v2938)
  t387 = extract<63:56>(v2984)
  t388 = extract<55:48>(v2984)
  t389 = extract<47:40>(v2984)
  t390 = extract<39:32>(v2984)
  t391 = extract<31:24>(v2984)
  t392 = extract<23:16>(v2984)
  t393 = extract<15:8>(v2984)
  t394 = extract<63:56>(v3010)
  t395 = extract<55:48>(v3010)
  t396 = extract<47:40>(v3010)
  t397 = extract<39:32>(v3010)
  t398 = extract<31:24>(v3010)
  t399 = extract<23:16>(v3010)
  t400 = extract<15:8>(v3010)
  t401 = extract<63:56>(v3036)
  t402 = extract<55:48>(v3036)
  t403 = extract<47:40>(v3036)
  t404 = extract<39:32>(v3036)
  t405 = extract<31:24>(v3036)
  t406 = extract<23:16>(v3036)
  t407 = extract<15:8>(v3036)
  t408 = extract<63:56>(v3049)
  t409 = extract<55:48>(v3049)
  t410 = extract<47:40>(v3049)
  t411 = extract<39:32>(v3049)
  t412 = extract<31:24>(v3049)
  t413 = extract<23:16>(v3049)
  t414 = extract<15:8>(v3049)
  t415 = extract<63:56>(v3062)
  t416 = extract<55:48>(v3062)
  t417 = extract<47:40>(v3062)
  t418 = extract<39:32>(v3062)
  t419 = extract<31:24>(v3062)
  t420 = extract<23:16>(v3062)
  t421 = extract<15:8>(v3062)
  t422 = extract<63:56>(v3400)
  t423 = extract<55:48>(v3400)
  t424 = extract<47:40>(v3400)
  t425 = extract<39:32>(v3400)
  t426 = extract<31:24>(v3400)
  t427 = extract<23:16>(v3400)
  t428 = extract<15:8>(v3400)
  t429 = extract<31:0>(v4893)
  t430 = extract<31:0>(v4999)
  t431 = extract<31:0>(v5071)
  t432 = extract<31:0>(v5192)
  t433 = (v5240 - v5247)
  t434 = (0x1 & ((v5171 == 1) ? 0x1 : 0x0))
  t435 = zext<?>(v5261)
  t436 = (extract<31:0>(v5259) & v5262)
  t437 = extract<63:56>(v5266)
  t438 = extract<55:48>(v5266)
  t439 = extract<47:40>(v5266)
  t440 = extract<39:32>(v5266)
  t441 = extract<31:24>(v5265)
  t442 = extract<23:16>(v5265)
  t443 = extract<15:8>(v5265)
  t444 = extract<31:0>(v5303)
  t445 = extract<63:56>(v5344)
  t446 = extract<55:48>(v5344)
  t447 = extract<47:40>(v5344)
  t448 = extract<39:32>(v5344)
  t449 = extract<31:24>(v5344)
  t450 = extract<23:16>(v5344)
  t451 = extract<15:8>(v5344)
  t452 = extract<31:0>(v5423)
  t453 = extract<31:0>(v5496)
  t454 = extract<31:0>(v5568)
  t455 = extract<63:56>(v5402)
  t456 = extract<55:48>(v5402)
  t457 = extract<47:40>(v5402)
  t458 = extract<39:32>(v5402)
  t459 = extract<31:24>(v5402)
  t460 = extract<23:16>(v5402)
  t461 = extract<15:8>(v5402)
  t462 = extract<31:0>(v5709)
  t463 = (v5755 - v5762)
  t464 = (((v5688 == 1) ? 0x1 : 0x0) & 0x1)
  t465 = zext<?>(v5776)
  t466 = (extract<31:0>(v5774) & v5777)
  t467 = extract<63:56>(v5781)
  t468 = extract<55:48>(v5781)
  t469 = extract<47:40>(v5781)
  t470 = extract<39:32>(v5781)
  t471 = extract<31:24>(v5780)
  t472 = extract<23:16>(v5780)
  t473 = extract<15:8>(v5780)
  t474 = extract<31:0>(v5818)
  t475 = extract<63:56>(v5859)
  t476 = extract<55:48>(v5859)
  t477 = extract<47:40>(v5859)
  t478 = extract<39:32>(v5859)
  t479 = extract<31:24>(v5859)
  t480 = extract<23:16>(v5859)
  t481 = extract<15:8>(v5859)
  t482 = extract<31:0>(v5933)
  t483 = extract<31:0>(v5924)
  t484 = extract<31:0>(v5983)
  t485 = extract<31:0>(v6056)
  t486 = extract<31:0>(v6136)
  t487 = extract<31:0>(v6251)
  t488 = extract<63:56>(v6427)
  t489 = extract<55:48>(v6427)
  t490 = extract<47:40>(v6427)
  t491 = extract<39:32>(v6427)
  t492 = extract<31:24>(v6427)
  t493 = extract<23:16>(v6427)
  t494 = extract<15:8>(v6427)
  t495 = extract<63:56>(v6717)
  t496 = extract<55:48>(v6717)
  t497 = extract<47:40>(v6717)
  t498 = extract<39:32>(v6717)
  t499 = extract<31:24>(v6717)
  t500 = extract<23:16>(v6717)
  t501 = extract<15:8>(v6717)
  t502 = extract<63:56>(v6707)
  t503 = extract<55:48>(v6707)
  t504 = extract<47:40>(v6707)
  t505 = extract<39:32>(v6707)
  t506 = extract<31:24>(v6707)
  t507 = extract<23:16>(v6707)
  t508 = extract<15:8>(v6707)
  t509 = extract<63:56>(v6512)
  t510 = extract<55:48>(v6512)
  t511 = extract<47:40>(v6512)
  t512 = extract<39:32>(v6512)
  t513 = extract<31:24>(v6512)
  t514 = extract<23:16>(v6512)
  t515 = extract<15:8>(v6512)
  t516 = extract<63:56>(v6855)
  t517 = extract<55:48>(v6855)
  t518 = extract<47:40>(v6855)
  t519 = extract<39:32>(v6855)
  t520 = extract<31:24>(v6855)
  t521 = extract<23:16>(v6855)
  t522 = extract<15:8>(v6855)
  t523 = extract<63:56>(v6944)
  t524 = extract<55:48>(v6944)
  t525 = extract<47:40>(v6944)
  t526 = extract<39:32>(v6944)
  t527 = extract<31:24>(v6944)
  t528 = extract<23:16>(v6944)
  t529 = extract<15:8>(v6944)
  t530 = extract<63:56>(v7120)
  t531 = extract<55:48>(v7120)
  t532 = extract<47:40>(v7120)
  t533 = extract<39:32>(v7120)
  t534 = extract<31:24>(v7120)
  t535 = extract<23:16>(v7120)
  t536 = extract<15:8>(v7120)
  t537 = extract<63:56>(v7324)
  t538 = extract<55:48>(v7324)
  t539 = extract<47:40>(v7324)
  t540 = extract<39:32>(v7324)
  t541 = extract<31:24>(v7324)
  t542 = extract<23:16>(v7324)
  t543 = extract<15:8>(v7324)
  t544 = extract<63:56>(v7515)
  t545 = extract<55:48>(v7515)
  t546 = extract<47:40>(v7515)
  t547 = extract<39:32>(v7515)
  t548 = extract<31:24>(v7515)
  t549 = extract<23:16>(v7515)
  t550 = extract<15:8>(v7515)
  t551 = extract<63:56>(v7696)
  t552 = extract<55:48>(v7696)
  t553 = extract<47:40>(v7696)
  t554 = extract<39:32>(v7696)
  t555 = extract<31:24>(v7696)
  t556 = extract<23:16>(v7696)
  t557 = extract<15:8>(v7696)
  t558 = extract<63:56>(v7987)
  t559 = extract<55:48>(v7987)
  t560 = extract<47:40>(v7987)
  t561 = extract<39:32>(v7987)
  t562 = extract<31:24>(v7987)
  t563 = extract<23:16>(v7987)
  t564 = extract<15:8>(v7987)
  t565 = extract<63:56>(v7963)
  t566 = extract<55:48>(v7963)
  t567 = extract<47:40>(v7963)
  t568 = extract<39:32>(v7963)
  t569 = extract<31:24>(v7963)
  t570 = extract<23:16>(v7963)
  t571 = extract<15:8>(v7963)
  t572 = extract<63:56>(v7985)
  t573 = extract<55:48>(v7985)
  t574 = extract<47:40>(v7985)
  t575 = extract<39:32>(v7985)
  t576 = extract<31:24>(v7985)
  t577 = extract<23:16>(v7985)
  t578 = extract<15:8>(v7985)
  t579 = extract<63:56>(v7971)
  t580 = extract<55:48>(v7971)
  t581 = extract<47:40>(v7971)
  t582 = extract<39:32>(v7971)
  t583 = extract<31:24>(v7971)
  t584 = extract<23:16>(v7971)
  t585 = extract<15:8>(v7971)
  t586 = extract<63:56>(v8003)
  t587 = extract<55:48>(v8003)
  t588 = extract<47:40>(v8003)
  t589 = extract<39:32>(v8003)
  t590 = extract<31:24>(v8003)
  t591 = extract<23:16>(v8003)
  t592 = extract<15:8>(v8003)
  t593 = extract<63:56>(v8001)
  t594 = extract<55:48>(v8001)
  t595 = extract<47:40>(v8001)
  t596 = extract<39:32>(v8001)
  t597 = extract<31:24>(v8001)
  t598 = extract<23:16>(v8001)
  t599 = extract<15:8>(v8001)
  t600 = (v8281 - 0x40)
  t601 = (v8281 - 0x320)
  t602 = extract<63:56>(v8220)
  t603 = extract<55:48>(v8220)
  t604 = extract<47:40>(v8220)
  t605 = extract<39:32>(v8220)
  t606 = extract<31:24>(v8220)
  t607 = extract<23:16>(v8220)
  t608 = extract<15:8>(v8220)
  t609 = extract<63:56>(v8281)
  t610 = extract<55:48>(v8281)
  t611 = extract<47:40>(v8281)
  t612 = extract<39:32>(v8281)
  t613 = extract<31:24>(v8281)
  t614 = extract<23:16>(v8281)
  t615 = extract<15:8>(v8281)
  t616 = extract<63:56>(v8218)
  t617 = extract<55:48>(v8218)
  t618 = extract<47:40>(v8218)
  t619 = extract<39:32>(v8218)
  t620 = extract<31:24>(v8218)
  t621 = extract<23:16>(v8218)
  t622 = extract<15:8>(v8218)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142ae37d2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140932307: mov rbp, rsp
    rbp = v2770;

    // 0x140932311: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140932319: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140932325: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140932331: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x140932339: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140932348: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x140932388: mov r9, rdx
    r9 = v2904;

    // 0x140932395: mov rdx, rax
    rdx = v2910;

    // 0x1409323a8: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1409323b7: imul rsi, r9
    rsi = v2930;

    // 0x1409323c1: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1409323d0: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1409323eb: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x140932409: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x140932415: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x140932421: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140932437: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x14093245b: mov rdx, rax
    rdx = v2910;

    // 0x14093246e: imul rsi, r9
    rsi = v3124;

    // 0x140932493: mov rdx, rax
    rdx = v2910;

    // 0x1409324a6: imul rsi, r9
    rsi = v3186;

    // 0x1409324ca: mov rsi, rax
    rsi = v2910;

    // 0x1409324dd: imul r10, r9
    r10 = v3239;

    // 0x140932501: mov r10, rax
    r10 = v2910;

    // 0x140932514: imul r11, r9
    r11 = v3292;

    // 0x140932530: mov rbx, r14
    rbx = v2831;

    // 0x14093255b: add rdi, rbx
    rdi = t1;

    // 0x14093258e: mov rdx, rax
    rdx = v2910;

    // 0x1409325a1: imul rsi, r9
    rsi = v3493;

    // 0x1409325f1: mov rsi, rax
    rsi = v2910;

    // 0x140932604: imul rcx, r9
    rcx = v3604;

    // 0x14093263e: imul rsi, rbx
    rsi = v3673;

    // 0x140932687: add rcx, r10
    rcx = v3769;

    // 0x1409326b5: imul rsi, r9
    rsi = v3812;

    // 0x14093270e: mov r14, rdx
    r14 = v3791;

    // 0x140932711: mov rdi, rdx
    rdi = v3791;

    // 0x140932714: xor r14, r10
    r14 = v3907;

    // 0x14093271b: mov rdx, r14
    rdx = v3920;

    // 0x14093272d: mov rax, r14
    rax = v3920;

    // 0x14093274c: mov r14, rdi
    r14 = v3911;

    // 0x14093274f: xor r14, r10
    r14 = v3981;

    // 0x140932756: mov rdx, r14
    rdx = v3992;

    // 0x14093275d: mov r13, r14
    r13 = v3992;

    // 0x140932768: shr r13, cl
    r13 = v4009;

    // 0x140932775: mov rsi, r13
    rsi = v4032;

    // 0x14093278f: mov r14, rdi
    r14 = v3911;

    // 0x140932796: xor r14, rax
    r14 = v4054;

    // 0x14093279d: mov rdx, r14
    rdx = v4076;

    // 0x1409327a4: mov r13, r14
    r13 = v4076;

    // 0x1409327d8: imul r15, rbx
    r15 = v3862;

    // 0x1409327ee: mov r14, rdi
    r14 = v3911;

    // 0x1409327f1: xor r14, r10
    r14 = v4182;

    // 0x1409327f8: mov rdx, r14
    rdx = v4193;

    // 0x1409327ff: mov r13, r14
    r13 = v4193;

    // 0x140932832: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3824;

    // 0x14093284d: add rax, r12
    rax = v4296;

    // 0x140932857: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3702;

    // 0x14093285f: add rdx, rax
    rdx = v4324;

    // 0x140932890: imul rdx, rbx
    rdx = v4385;

    // 0x1409328d9: mov r15, qword ptr [rbp - 0x38]
    r15 = v3090;

    // 0x1409328dd: mov r10, r15
    r10 = v4464;

    // 0x1409328e0: xor r10, rdi
    r10 = v4462;

    // 0x1409328e7: mov rsi, r10
    rsi = v4475;

    // 0x1409328f1: mov r9, r8
    r9 = v2846;

    // 0x1409328fa: mov rax, r10
    rax = v4475;

    // 0x140932907: add rbx, r11
    rbx = v4450;

    // 0x140932914: mov r14, r15
    r14 = v4464;

    // 0x140932917: xor r14, r11
    r14 = v4535;

    // 0x14093291e: mov rsi, r14
    rsi = v4546;

    // 0x140932925: mov r13, r14
    r13 = v4546;

    // 0x140932939: mov rdi, rax
    rdi = v4586;

    // 0x14093294d: mov r10, r15
    r10 = v4464;

    // 0x140932950: xor r10, rax
    r10 = v4603;

    // 0x140932957: mov rsi, r10
    rsi = v4614;

    // 0x14093295e: mov r11, r10
    r11 = v4614;

    // 0x14093298c: mov r11, r15
    r11 = v4464;

    // 0x14093298f: xor r11, r10
    r11 = v4674;

    // 0x140932996: mov rsi, r11
    rsi = v4685;

    // 0x14093299d: mov r14, r11
    r14 = v4685;

    // 0x1409329ec: mov rcx, r15
    rcx = v4464;

    // 0x1409329ef: xor rcx, rax
    rcx = v4789;

    // 0x1409329f6: mov rsi, rcx
    rsi = v4800;

    // 0x1409329fd: mov r14, rcx
    r14 = v4800;

    // 0x140932a00: mov rdi, rcx
    rdi = v4800;

    // 0x140932a29: mov rdi, rcx
    rdi = v4870;

    // 0x140932a36: mov r12, qword ptr [rbp - 0x28]
    r12 = v2818;

    // 0x140932a3a: mov r14, r12
    r14 = v4876;

    // 0x140932a3d: xor r14, r8
    r14 = t2;

    // 0x140932a40: imul r14, r8
    r14 = t3;

    // 0x140932a44: mov rsi, r14
    rsi = v4887;

    // 0x140932a47: shr rsi, 0x3c
    rsi = t4;

    // 0x140932a54: mov rax, r14
    rax = v4887;

    // 0x140932a59: shr rax, cl
    rax = t5;

    // 0x140932a5c: mov ecx, esi
    rcx = t6;

    // 0x140932a5e: shr rax, cl
    rax = t7;

    // 0x140932a6b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4338;

    // 0x140932a7a: xor rax, r14
    rax = t8;

    // 0x140932a7d: imul rax, r8
    rax = t9;

    // 0x140932a8b: mov rbx, r12
    rbx = v4876;

    // 0x140932a8e: xor rbx, r10
    rbx = t10;

    // 0x140932a91: imul rbx, r10
    rbx = t11;

    // 0x140932a95: mov rsi, rbx
    rsi = v4993;

    // 0x140932a98: shr rsi, 0x3c
    rsi = t12;

    // 0x140932a9c: mov r8, rbx
    r8 = v4993;

    // 0x140932aa1: shr r8, cl
    r8 = t13;

    // 0x140932aa4: mov ecx, esi
    rcx = t14;

    // 0x140932aa6: shr r8, cl
    r8 = t15;

    // 0x140932aa9: xor r8, rbx
    r8 = t16;

    // 0x140932aac: imul r8, r10
    r8 = t17;

    // 0x140932ab0: xor rax, r8
    rax = t18;

    // 0x140932abd: xor r10, rax
    r10 = t19;

    // 0x140932aca: mov rbx, r12
    rbx = v4876;

    // 0x140932acd: xor rbx, rax
    rbx = t20;

    // 0x140932ad0: imul rbx, rax
    rbx = t21;

    // 0x140932ad4: mov rsi, rbx
    rsi = v5065;

    // 0x140932ad7: shr rsi, 0x3c
    rsi = t22;

    // 0x140932adb: mov r14, rbx
    r14 = v5065;

    // 0x140932ae0: shr r14, cl
    r14 = t23;

    // 0x140932ae3: mov ecx, esi
    rcx = t24;

    // 0x140932ae5: shr r14, cl
    r14 = t25;

    // 0x140932ae8: xor r14, rbx
    r14 = t26;

    // 0x140932aeb: imul r14, rax
    r14 = t27;

    // 0x140932aef: xor r14, r8
    r14 = t28;

    // 0x140932afc: xor rax, r14
    rax = t29;

    // 0x140932b06: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2906;

    // 0x140932b1a: sub r15, r11
    r15 = v5152;

    // 0x140932b1d: imul r15, rcx
    r15 = v5154;

    // 0x140932b21: or rax, r10
    rax = t30;

    // 0x140932b24: sete al
    rax = t31;

    // 0x140932b31: mov rbx, r12
    rbx = v4876;

    // 0x140932b34: xor rbx, r10
    rbx = t32;

    // 0x140932b37: imul rbx, r10
    rbx = t33;

    // 0x140932b3b: mov rsi, rbx
    rsi = v5186;

    // 0x140932b3e: shr rsi, 0x3c
    rsi = t34;

    // 0x140932b42: mov r14, rbx
    r14 = v5186;

    // 0x140932b47: shr r14, cl
    r14 = t35;

    // 0x140932b4a: mov ecx, esi
    rcx = t36;

    // 0x140932b4c: shr r14, cl
    r14 = t37;

    // 0x140932b4f: xor r14, rbx
    r14 = t38;

    // 0x140932b52: imul r14, r10
    r14 = t39;

    // 0x140932b56: mov rcx, rdi
    rcx = v5132;

    // 0x140932b59: and cl, al
    rcx = t40;

    // 0x140932b5b: xor r14, r8
    r14 = t41;

    // 0x140932b70: sete sil
    rsi = t42;

    // 0x140932b74: movzx eax, cl
    rax = t43;

    // 0x140932b77: and esi, eax
    rsi = t44;

    // 0x140932b79: mov r14, rsi
    r14 = v5266;

    // 0x140932b8a: mov rcx, r12
    rcx = v4876;

    // 0x140932b8d: xor rcx, rax
    rcx = t45;

    // 0x140932b90: imul rcx, rax
    rcx = t46;

    // 0x140932b94: mov rsi, rcx
    rsi = v5297;

    // 0x140932b97: shr rsi, 0x3c
    rsi = t47;

    // 0x140932b9b: mov rdi, rcx
    rdi = v5297;

    // 0x140932b9e: mov r10, rcx
    r10 = v5297;

    // 0x140932ba3: shr rdi, cl
    rdi = t48;

    // 0x140932ba6: mov ecx, esi
    rcx = t49;

    // 0x140932ba8: shr rdi, cl
    rdi = t50;

    // 0x140932bab: xor rdi, r10
    rdi = t51;

    // 0x140932bae: imul rdi, rax
    rdi = t52;

    // 0x140932bb2: xor rdi, r8
    rdi = t53;

    // 0x140932bbc: add r15, r11
    r15 = v5162;

    // 0x140932bbf: mov rax, rdi
    rax = v5344;

    // 0x140932bc2: sub rax, r15
    rax = t54;

    // 0x140932bcf: add rcx, rax
    rcx = t55;

    // 0x140932bd2: imul rcx, r14
    rcx = t56;

    // 0x140932bd6: add rcx, r15
    rcx = t57;

    // 0x140932bd9: mov rbx, rcx
    rbx = v5394;

    // 0x140932be6: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3049;

    // 0x140932bea: mov r8, rdi
    r8 = v5406;

    // 0x140932bed: xor r8, rax
    r8 = t58;

    // 0x140932bf0: imul r8, rax
    r8 = t59;

    // 0x140932bf4: mov rsi, r8
    rsi = v5417;

    // 0x140932bf7: shr rsi, 0x3c
    rsi = t60;

    // 0x140932c04: mov r15, r8
    r15 = v5417;

    // 0x140932c09: shr r15, cl
    r15 = t61;

    // 0x140932c0c: mov ecx, esi
    rcx = t62;

    // 0x140932c0e: shr r15, cl
    r15 = t63;

    // 0x140932c11: xor r15, r8
    r15 = t64;

    // 0x140932c14: imul r15, rax
    r15 = t65;

    // 0x140932c22: mov r8, rdi
    r8 = v5406;

    // 0x140932c25: xor r8, rax
    r8 = t66;

    // 0x140932c28: imul r8, rax
    r8 = t67;

    // 0x140932c2c: mov rsi, r8
    rsi = v5490;

    // 0x140932c2f: shr rsi, 0x3c
    rsi = t68;

    // 0x140932c33: mov r10, r8
    r10 = v5490;

    // 0x140932c38: shr r10, cl
    r10 = t69;

    // 0x140932c3b: mov ecx, esi
    rcx = t70;

    // 0x140932c3d: shr r10, cl
    r10 = t71;

    // 0x140932c40: xor r10, r8
    r10 = t72;

    // 0x140932c43: imul r10, rax
    r10 = t73;

    // 0x140932c47: xor r10, r15
    r10 = t74;

    // 0x140932c54: xor rax, r10
    rax = t75;

    // 0x140932c61: mov r10, rdi
    r10 = v5406;

    // 0x140932c64: xor r10, r8
    r10 = t76;

    // 0x140932c67: imul r10, r8
    r10 = t77;

    // 0x140932c6b: mov rsi, r10
    rsi = v5562;

    // 0x140932c6e: shr rsi, 0x3c
    rsi = t78;

    // 0x140932c72: mov r11, r10
    r11 = v5562;

    // 0x140932c77: shr r11, cl
    r11 = t79;

    // 0x140932c7a: mov ecx, esi
    rcx = t80;

    // 0x140932c7c: shr r11, cl
    r11 = t81;

    // 0x140932c7f: xor r11, r10
    r11 = t82;

    // 0x140932c82: imul r11, r8
    r11 = t83;

    // 0x140932c86: xor r11, r15
    r11 = t84;

    // 0x140932c93: xor rcx, r11
    rcx = t85;

    // 0x140932c9d: mov r12, qword ptr [rbp - 0x20]
    r12 = v3644;

    // 0x140932cb5: sub r11, rbx
    r11 = t86;

    // 0x140932cc0: imul r11, rsi
    r11 = v5658;

    // 0x140932cc4: or rcx, rax
    rcx = t87;

    // 0x140932cc7: sete al
    rax = t88;

    // 0x140932cd4: mov r10, rdi
    r10 = v5406;

    // 0x140932cd7: xor r10, r8
    r10 = t89;

    // 0x140932cda: imul r10, r8
    r10 = t90;

    // 0x140932cde: mov rsi, r10
    rsi = v5703;

    // 0x140932ce1: shr rsi, 0x3c
    rsi = t91;

    // 0x140932ce5: mov r14, r10
    r14 = v5703;

    // 0x140932cea: shr r14, cl
    r14 = t92;

    // 0x140932ced: mov ecx, esi
    rcx = t93;

    // 0x140932cef: shr r14, cl
    r14 = t94;

    // 0x140932cf2: and al, r12b
    rax = t95;

    // 0x140932cf5: xor r14, r10
    r14 = t96;

    // 0x140932cf8: imul r14, r8
    r14 = t97;

    // 0x140932cfc: xor r14, r15
    r14 = t98;

    // 0x140932d11: sete cl
    rcx = t99;

    // 0x140932d14: movzx eax, al
    rax = t100;

    // 0x140932d17: and ecx, eax
    rcx = t101;

    // 0x140932d19: mov r10, rcx
    r10 = v5781;

    // 0x140932d2a: mov rcx, rdi
    rcx = v5406;

    // 0x140932d2d: xor rcx, rax
    rcx = t102;

    // 0x140932d30: imul rcx, rax
    rcx = t103;

    // 0x140932d34: mov rsi, rcx
    rsi = v5812;

    // 0x140932d37: shr rsi, 0x3c
    rsi = t104;

    // 0x140932d3b: mov r8, rcx
    r8 = v5812;

    // 0x140932d3e: mov rdi, rcx
    rdi = v5812;

    // 0x140932d43: shr r8, cl
    r8 = t105;

    // 0x140932d46: mov ecx, esi
    rcx = t106;

    // 0x140932d48: shr r8, cl
    r8 = t107;

    // 0x140932d4b: xor r8, rdi
    r8 = t108;

    // 0x140932d4e: imul r8, rax
    r8 = t109;

    // 0x140932d52: xor r8, r15
    r8 = t110;

    // 0x140932d59: mov rax, r8
    rax = v5859;

    // 0x140932d5c: sub rax, rbx
    rax = t111;

    // 0x140932d5f: sub rax, r11
    rax = t112;

    // 0x140932d6c: add rdi, rax
    rdi = t113;

    // 0x140932d79: mov r8, qword ptr [rbp - 0x50]
    r8 = v2984;

    // 0x140932d7d: mov r14, r8
    r14 = v5907;

    // 0x140932d80: xor r14, rax
    r14 = t114;

    // 0x140932d83: imul r14, rax
    r14 = t115;

    // 0x140932d87: mov rdx, r14
    rdx = v5918;

    // 0x140932d8a: shr rdx, 0x3c
    rdx = t116;

    // 0x140932d8e: mov rsi, r14
    rsi = v5918;

    // 0x140932d91: mov bl, byte ptr [rbp - 1]
    rbx = t117;

    // 0x140932d94: mov ecx, ebx
    rcx = t118;

    // 0x140932d96: shr rsi, cl
    rsi = t119;

    // 0x140932d99: mov ecx, edx
    rcx = t120;

    // 0x140932d9b: shr rsi, cl
    rsi = t121;

    // 0x140932d9e: xor rsi, r14
    rsi = t122;

    // 0x140932da1: imul rsi, rax
    rsi = t123;

    // 0x140932daf: mov r14, r8
    r14 = v5907;

    // 0x140932db2: xor r14, rax
    r14 = t124;

    // 0x140932db5: imul r14, rax
    r14 = t125;

    // 0x140932db9: mov rdx, r14
    rdx = v5977;

    // 0x140932dbc: shr rdx, 0x3c
    rdx = t126;

    // 0x140932dc0: mov r15, r14
    r15 = v5977;

    // 0x140932dc3: mov ecx, ebx
    rcx = t127;

    // 0x140932dc5: shr r15, cl
    r15 = t128;

    // 0x140932dc8: mov ecx, edx
    rcx = t129;

    // 0x140932dca: shr r15, cl
    r15 = t130;

    // 0x140932dcd: xor r15, r14
    r15 = t131;

    // 0x140932dd0: imul r15, rax
    r15 = t132;

    // 0x140932dd4: xor r15, rsi
    r15 = t133;

    // 0x140932de1: xor rax, r15
    rax = t134;

    // 0x140932dee: mov rdx, r8
    rdx = v5907;

    // 0x140932df1: xor rdx, r14
    rdx = t135;

    // 0x140932df4: imul rdx, r14
    rdx = t136;

    // 0x140932df8: mov r13, rdx
    r13 = v6050;

    // 0x140932dfb: shr r13, 0x3c
    r13 = t137;

    // 0x140932dff: mov r15, rdx
    r15 = v6050;

    // 0x140932e02: mov ecx, ebx
    rcx = t138;

    // 0x140932e04: shr r15, cl
    r15 = t139;

    // 0x140932e07: mov ecx, r13d
    rcx = t140;

    // 0x140932e0a: shr r15, cl
    r15 = t141;

    // 0x140932e0d: xor r15, rdx
    r15 = t142;

    // 0x140932e10: imul r15, r14
    r15 = t143;

    // 0x140932e14: xor r15, rsi
    r15 = t144;

    // 0x140932e21: xor r13, r15
    r13 = t145;

    // 0x140932e24: or r13, rax
    r13 = t146;

    // 0x140932e31: mov rcx, r8
    rcx = v5907;

    // 0x140932e34: xor rcx, rax
    rcx = t147;

    // 0x140932e37: imul rcx, rax
    rcx = t148;

    // 0x140932e3b: mov rdx, rcx
    rdx = v6130;

    // 0x140932e3e: shr rdx, 0x3c
    rdx = t149;

    // 0x140932e42: mov r14, rcx
    r14 = v6130;

    // 0x140932e45: mov r8, rcx
    r8 = v6130;

    // 0x140932e48: mov ecx, ebx
    rcx = t150;

    // 0x140932e4a: shr r14, cl
    r14 = t151;

    // 0x140932e4d: mov ecx, edx
    rcx = t152;

    // 0x140932e4f: shr r14, cl
    r14 = t153;

    // 0x140932e52: xor r14, r8
    r14 = t154;

    // 0x140932e55: imul r14, rax
    r14 = t155;

    // 0x140932e59: xor r14, rsi
    r14 = t156;

    // 0x140932e66: xor rcx, r14
    rcx = t157;

    // 0x140932e69: imul rdi, r10
    rdi = t158;

    // 0x140932e6d: mov r8, qword ptr [rbp - 0x18]
    r8 = v3702;

    // 0x140932e77: lea r14, [r11 + rdi]
    r14 = t159;

    // 0x140932e7b: mov r15, qword ptr [rbp - 0x90]
    r15 = v5402;

    // 0x140932e82: add r14, r15
    r14 = t160;

    // 0x140932e8f: sub rax, r14
    rax = t161;

    // 0x140932e9d: or rcx, r13
    rcx = t162;

    // 0x140932ea0: sete r10b
    r10 = t163;

    // 0x140932eae: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3911;

    // 0x140932eb2: xor rdx, rsi
    rdx = v6253;

    // 0x140932eb9: mov r13, rdx
    r13 = v6264;

    // 0x140932ec0: mov r12, rdx
    r12 = v6264;

    // 0x140932ec3: mov ecx, ebx
    rcx = t164;

    // 0x140932ece: or r10d, dword ptr [rbp - 0x40]
    r10 = t165;

    // 0x140932eeb: mov rcx, r12
    rcx = v6335;

    // 0x140932eee: sub rcx, r15
    rcx = t166;

    // 0x140932ef1: sub rcx, r11
    rcx = t167;

    // 0x140932ef4: sub rcx, rdi
    rcx = t168;

    // 0x140932ef7: sub rcx, rax
    rcx = v6371;

    // 0x140932f04: add rdx, rcx
    rdx = t169;

    // 0x140932f07: add r14, qword ptr [rbp - 0x80]
    r14 = t170;

    // 0x140932f0b: add r14, rax
    r14 = v6397;

    // 0x140932f18: add rax, r14
    rax = t171;

    // 0x140932f1f: add rax, rdx
    rax = v6415;

    // 0x140932f30: mov rax, qword ptr [rbp - 0x58]
    rax = v3400;

    // 0x140932f34: add rax, rdx
    rax = t172;

    // 0x140932f37: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4953;

    // 0x140932f3b: or rcx, qword ptr [rbp - 0x38]
    rcx = v5134;

    // 0x140932f3f: mov r11, r9
    r11 = v6231;

    // 0x140932f42: mov r8, qword ptr [rbp - 0x28]
    r8 = v5666;

    // 0x140932f46: or r11, r8
    r11 = v6469;

    // 0x140932f49: mov r13, qword ptr [rbp - 0x20]
    r13 = v5781;

    // 0x140932f4d: or r11, r13
    r11 = t173;

    // 0x140932f50: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5266;

    // 0x140932f54: or r11, rsi
    r11 = t174;

    // 0x140932f57: or r11, rcx
    r11 = t175;

    // 0x140932f5a: or rcx, rsi
    rcx = t176;

    // 0x140932f5d: mov rsi, rcx
    rsi = v6503;

    // 0x140932f60: mov r12, rcx
    r12 = v6503;

    // 0x140932f63: mov rcx, rax
    rcx = v6450;

    // 0x140932f66: imul rsi, rax
    rsi = t177;

    // 0x140932f74: mov r10, qword ptr [rbp - 0x68]
    r10 = v4490;

    // 0x140932f7b: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3363;

    // 0x140932f85: sub rdi, rsi
    rdi = t178;

    // 0x140932f92: add rbx, rdi
    rbx = t179;

    // 0x140932f95: imul rbx, r8
    rbx = v6551;

    // 0x140932f99: sub rcx, rsi
    rcx = t180;

    // 0x140932f9c: sub rcx, rbx
    rcx = t181;

    // 0x140932f9f: mov rdi, rcx
    rdi = v6571;

    // 0x140932fa2: imul rdi, r13
    rdi = t182;

    // 0x140932fa6: mov r8, r13
    r8 = v6478;

    // 0x140932fa9: mov rax, qword ptr [rbp - 0xc8]
    rax = v3381;

    // 0x140932fb0: add rax, qword ptr [rbp - 0x78]
    rax = t183;

    // 0x140932fb4: sub rax, rbx
    rax = t184;

    // 0x140932fb7: sub rax, rsi
    rax = t185;

    // 0x140932fba: sub rax, rdi
    rax = t186;

    // 0x140932fbd: add rax, rdx
    rax = t187;

    // 0x140932fc0: mov r15, qword ptr [rbp - 0x70]
    r15 = v2831;

    // 0x140932fc7: add r14, rsi
    r14 = t188;

    // 0x140932fca: add r14, rbx
    r14 = t189;

    // 0x140932fcd: sub rcx, rdi
    rcx = t190;

    // 0x140932fd0: add r14, rdi
    r14 = t191;

    // 0x140932fd7: sub rcx, rax
    rcx = v6655;

    // 0x140932fda: add r14, rax
    r14 = v6663;

    // 0x140932fe7: add rdx, r14
    rdx = t192;

    // 0x140932fea: mov r14, qword ptr [rbp - 0x40]
    r14 = v6306;

    // 0x140932ff2: add rdx, rcx
    rdx = v6693;

    // 0x140932ff5: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2673;

    // 0x140932ffc: mov rax, qword ptr [rbp - 0x18]
    rax = v6427;

    // 0x140933007: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v2805;

    // 0x14093300e: mov rax, qword ptr [rbp - 0x60]
    rax = v3911;

    // 0x140933012: sub rbx, rax
    rbx = v6741;

    // 0x140933015: mov r13, r12
    r13 = v6512;

    // 0x14093301c: mov rdx, r12
    rdx = v6512;

    // 0x14093301f: imul rdx, rbx
    rdx = t193;

    // 0x140933023: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3010;

    // 0x14093302a: sub rdi, rax
    rdi = v6772;

    // 0x14093302d: sub rdi, rdx
    rdi = t194;

    // 0x140933030: sub rbx, rdx
    rbx = t195;

    // 0x140933033: lea rsi, [rdx + rax]
    rsi = v6768;

    // 0x140933037: mov r12, qword ptr [rbp - 0x28]
    r12 = v5666;

    // 0x14093303b: imul rdi, r12
    rdi = v6782;

    // 0x14093303f: add rsi, rdi
    rsi = t196;

    // 0x140933042: sub rbx, rdi
    rbx = t197;

    // 0x140933045: mov rdx, r8
    rdx = v6585;

    // 0x140933048: or rdx, r9
    rdx = v6822;

    // 0x140933052: mov rdi, rdx
    rdi = v6824;

    // 0x140933055: or rdi, r14
    rdi = v6842;

    // 0x140933058: imul rbx, rdi
    rbx = t198;

    // 0x14093305c: add rbx, rsi
    rbx = t199;

    // 0x140933070: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v2938;

    // 0x140933077: sub rdi, r15
    rdi = t200;

    // 0x14093307a: sub rdi, rsi
    rdi = t201;

    // 0x14093307d: mov rbx, rdi
    rbx = v6893;

    // 0x14093308a: add rdi, rbx
    rdi = t202;

    // 0x14093308d: or r11, r14
    r11 = v6496;

    // 0x140933090: mov r10, r14
    r10 = v6701;

    // 0x140933093: imul r11, rdi
    r11 = t203;

    // 0x1409330a7: add rdi, r11
    rdi = t204;

    // 0x1409330b1: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3342;

    // 0x1409330d6: mov r14, qword ptr [rbp - 0x100]
    r14 = v2971;

    // 0x1409330e1: add r11, rsi
    r11 = v6975;

    // 0x1409330f2: add rbx, rsi
    rbx = v6975;

    // 0x1409330f5: add rsi, r14
    rsi = v6975;

    // 0x1409330f8: mov rdi, r13
    rdi = v6753;

    // 0x1409330fb: or rdi, r12
    rdi = t205;

    // 0x1409330fe: mov r13, r12
    r13 = v6800;

    // 0x140933101: imul rdi, rsi
    rdi = t206;

    // 0x140933105: sub r11, rdi
    r11 = t207;

    // 0x140933108: sub rsi, rdi
    rsi = t208;

    // 0x14093310b: sub rbx, rdi
    rbx = t209;

    // 0x14093310e: add rdi, qword ptr [rbp - 0xe0]
    rdi = t210;

    // 0x140933115: imul r11, r8
    r11 = t211;

    // 0x140933119: sub rsi, r11
    rsi = t212;

    // 0x14093311c: sub rbx, r11
    rbx = t213;

    // 0x14093311f: add rdi, r11
    rdi = t214;

    // 0x140933126: sub rbx, rsi
    rbx = v7080;

    // 0x140933129: add rdi, rsi
    rdi = v7088;

    // 0x140933130: add rdi, rbx
    rdi = v7108;

    // 0x140933144: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2997;

    // 0x140933153: add rsi, rdi
    rsi = v7141;

    // 0x140933167: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3023;

    // 0x140933176: mov r15, r10
    r15 = v6920;

    // 0x140933179: add rsi, rdi
    rsi = v7172;

    // 0x140933183: mov r12, rcx
    r12 = v6715;

    // 0x14093318f: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3036;

    // 0x140933193: mov rdi, rbx
    rdi = v7221;

    // 0x140933196: and rdi, 0xffffffffffffff00
    rdi = t215;

    // 0x14093319d: or rsi, rdi
    rsi = t216;

    // 0x1409331aa: imul r11, rsi
    r11 = t217;

    // 0x1409331b8: imul r14, rsi
    r14 = t218;

    // 0x1409331bc: add r14, rbx
    r14 = t219;

    // 0x1409331c9: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4490;

    // 0x1409331dc: or rsi, qword ptr [rbp - 0x120]
    rsi = v2874;

    // 0x1409331e3: or rsi, r13
    rsi = v7030;

    // 0x1409331e6: mov r10, qword ptr [rbp - 0x30]
    r10 = v5266;

    // 0x1409331ea: or rsi, r10
    rsi = t220;

    // 0x1409331ed: or rsi, rdx
    rsi = t221;

    // 0x1409331f0: or rsi, r15
    rsi = v7306;

    // 0x1409331f3: imul rsi, r14
    rsi = t222;

    // 0x1409331f7: add rsi, r11
    rsi = t223;

    // 0x14093320c: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3062;

    // 0x140933213: imul r9, rsi
    r9 = t224;

    // 0x140933217: sub rsi, rbx
    rsi = t225;

    // 0x140933224: lea rdi, [rsi + rdx]
    rdi = t226;

    // 0x140933228: imul rdi, qword ptr [rbp - 0x58]
    rdi = t227;

    // 0x14093322d: lea r11, [rbx + rdi]
    r11 = t228;

    // 0x140933231: mov rax, qword ptr [rbp - 0x60]
    rax = v3911;

    // 0x140933235: sub rax, r11
    rax = t229;

    // 0x140933238: lea rcx, [rax + rdx]
    rcx = t230;

    // 0x14093323c: imul rcx, r13
    rcx = v7379;

    // 0x140933240: sub rdx, rcx
    rdx = t231;

    // 0x140933243: add r9, rdx
    r9 = t232;

    // 0x140933246: sub r9, rbx
    r9 = t233;

    // 0x140933249: add rax, rdx
    rax = t234;

    // 0x14093324c: add rdx, rsi
    rdx = t235;

    // 0x14093324f: sub r9, rdi
    r9 = t236;

    // 0x140933252: sub rdx, rdi
    rdx = t237;

    // 0x140933255: add rcx, r11
    rcx = t238;

    // 0x140933258: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5781;

    // 0x14093325c: imul r9, rdi
    r9 = t239;

    // 0x140933260: sub rax, r9
    rax = t240;

    // 0x140933263: sub rdx, r9
    rdx = t241;

    // 0x140933266: add rcx, r9
    rcx = t242;

    // 0x140933269: mov rbx, qword ptr [rbp - 0x98]
    rbx = v6231;

    // 0x140933274: sub rdx, rax
    rdx = v7463;

    // 0x140933277: add rcx, rax
    rcx = v7471;

    // 0x140933284: add rsi, rcx
    rsi = t243;

    // 0x14093328b: add rsi, rdx
    rsi = v7503;

    // 0x1409332a0: mov rax, qword ptr [rbp - 0xb8]
    rax = v4745;

    // 0x1409332aa: mov r8, qword ptr [rbp - 0x38]
    r8 = v5134;

    // 0x1409332ae: imul rcx, r8
    rcx = v7538;

    // 0x1409332b5: mov rax, qword ptr [rbp - 0xb0]
    rax = v5344;

    // 0x1409332bc: sub rax, rcx
    rax = t244;

    // 0x1409332c9: add rdx, rax
    rdx = t245;

    // 0x1409332cc: mov r9, r10
    r9 = v7297;

    // 0x1409332cf: imul rdx, r10
    rdx = t246;

    // 0x1409332d3: mov rax, qword ptr [rbp - 0x48]
    rax = v5859;

    // 0x1409332d7: sub rax, rcx
    rax = t247;

    // 0x1409332da: sub rax, rdx
    rax = t248;

    // 0x1409332e7: add rsi, rax
    rsi = t249;

    // 0x1409332ea: imul rsi, rdi
    rsi = t250;

    // 0x1409332ee: mov rax, rdi
    rax = v7449;

    // 0x1409332f1: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6335;

    // 0x1409332f8: sub rdi, rdx
    rdi = t251;

    // 0x1409332fb: sub rdi, rsi
    rdi = t252;

    // 0x1409332fe: mov r10, rdi
    r10 = v7638;

    // 0x14093330b: add rdi, r10
    rdi = t253;

    // 0x140933312: add rcx, rdx
    rcx = t254;

    // 0x140933315: add rcx, rsi
    rcx = t255;

    // 0x140933322: add rdx, rcx
    rdx = t256;

    // 0x140933329: add rdx, rdi
    rdx = v7684;

    // 0x14093333e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4953;

    // 0x140933350: add rdx, rdi
    rdx = v7723;

    // 0x140933353: imul rdx, r8
    rdx = v7725;

    // 0x14093336b: imul r8, r9
    r8 = t257;

    // 0x14093336f: sub rdi, r8
    rdi = t258;

    // 0x14093337c: add r9, rdi
    r9 = t259;

    // 0x14093337f: imul r9, r13
    r9 = v7773;

    // 0x140933383: sub rdi, r9
    rdi = t260;

    // 0x140933390: add rsi, rdi
    rsi = t261;

    // 0x140933393: imul rsi, rax
    rsi = t262;

    // 0x140933397: sub rdi, rsi
    rdi = t263;

    // 0x1409333a4: add r11, rdi
    r11 = t264;

    // 0x1409333ab: sub rdi, r11
    rdi = v7807;

    // 0x1409333b8: add rbx, rdi
    rbx = t265;

    // 0x1409333bf: add rcx, qword ptr [rbp - 0x88]
    rcx = v2833;

    // 0x1409333c9: add rcx, r8
    rcx = t266;

    // 0x1409333cc: add rcx, r9
    rcx = t267;

    // 0x1409333cf: add rcx, rsi
    rcx = t268;

    // 0x1409333d2: add rcx, r11
    rcx = v7883;

    // 0x1409333d5: add rcx, rbx
    rcx = v7891;

    // 0x1409333e2: add rdx, rcx
    rdx = t269;

    // 0x1409333e5: add rdx, qword ptr [rbp - 0x18]
    rdx = t270;

    // 0x1409333f0: pop rbp
    rbp = v2057;

    // 0x140435954: mov rsp, r12
    rsp = v7203;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6707;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6855;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6944;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7120;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7151;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7184;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7324;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7515;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v7957;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v8007;

    // 0x14001ac30: mov rdi, rcx
    rdi = v7951;

    // 0x14001ac3d: imul rdx, rax
    rdx = t271;

    // 0x14001ac41: mov r15, rdx
    r15 = v8224;

    // 0x14001ac44: shr r15, 0x20
    r15 = t272;

    // 0x14001ac48: mov rcx, rdx
    rcx = v8224;

    // 0x14001ac4b: shr rcx, 0x3c
    rcx = t273;

    // 0x14001ac4f: shr r15, cl
    r15 = t274;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac5c: xor r15, rdx
    r15 = t275;

    // 0x14001ac5f: imul r15, rax
    r15 = t276;

    // 0x14001ac63: xor r15, rbx
    r15 = t277;

    // 0x14001ac70: imul rax, r15
    rax = t278;

    // 0x14001ac7e: xor r8, rax
    r8 = t279;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v8295;

    // 0x14027c200: mov rax, rcx
    rax = v8297;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t280;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t281;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t282;
    *(uint8_t*)0x7fff001fee4e = t283;
    *(uint8_t*)0x7fff001fee4d = t284;
    *(uint8_t*)0x7fff001fee4c = t285;
    *(uint8_t*)0x7fff001fee4b = t286;
    *(uint8_t*)0x7fff001fee4a = t287;
    *(uint8_t*)0x7fff001fee49 = t288;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t289;
    *(uint8_t*)0x7fff001fee76 = t290;
    *(uint8_t*)0x7fff001fee75 = t291;
    *(uint8_t*)0x7fff001fee74 = t292;
    *(uint8_t*)0x7fff001fee73 = t293;
    *(uint8_t*)0x7fff001fee72 = t294;
    *(uint8_t*)0x7fff001fee71 = t295;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t296;
    *(uint8_t*)0x7fff001fee96 = t297;
    *(uint8_t*)0x7fff001fee95 = t298;
    *(uint8_t*)0x7fff001fee94 = t299;
    *(uint8_t*)0x7fff001fee93 = t300;
    *(uint8_t*)0x7fff001fee92 = t301;
    *(uint8_t*)0x7fff001fee91 = t302;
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
    *(uint8_t*)0x7fff001feecf = t303;
    *(uint8_t*)0x7fff001feece = t304;
    *(uint8_t*)0x7fff001feecd = t305;
    *(uint8_t*)0x7fff001feecc = t306;
    *(uint8_t*)0x7fff001feecb = t307;
    *(uint8_t*)0x7fff001feeca = t308;
    *(uint8_t*)0x7fff001feec9 = t309;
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
    *(uint8_t*)0x7fff001fee27 = t310;
    *(uint8_t*)0x7fff001fee26 = t311;
    *(uint8_t*)0x7fff001fee25 = t312;
    *(uint8_t*)0x7fff001fee24 = t313;
    *(uint8_t*)0x7fff001fee23 = t314;
    *(uint8_t*)0x7fff001fee22 = t315;
    *(uint8_t*)0x7fff001fee21 = t316;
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
    *(uint8_t*)0x7fff001fef2f = t317;
    *(uint8_t*)0x7fff001fef2e = t318;
    *(uint8_t*)0x7fff001fef2d = t319;
    *(uint8_t*)0x7fff001fef2c = t320;
    *(uint8_t*)0x7fff001fef2b = t321;
    *(uint8_t*)0x7fff001fef2a = t322;
    *(uint8_t*)0x7fff001fef29 = t323;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t324;
    *(uint8_t*)0x7fff001fef3e = t325;
    *(uint8_t*)0x7fff001fef3d = t326;
    *(uint8_t*)0x7fff001fef3c = t327;
    *(uint8_t*)0x7fff001fef3b = t328;
    *(uint8_t*)0x7fff001fef3a = t329;
    *(uint8_t*)0x7fff001fef39 = t330;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t331;
    *(uint8_t*)0x7fff001fef46 = t332;
    *(uint8_t*)0x7fff001fef45 = t333;
    *(uint8_t*)0x7fff001fef44 = t334;
    *(uint8_t*)0x7fff001fef43 = t335;
    *(uint8_t*)0x7fff001fef42 = t336;
    *(uint8_t*)0x7fff001fef41 = t337;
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
    *(uint8_t*)0x7fff001fef67 = t338;
    *(uint8_t*)0x7fff001fef66 = t339;
    *(uint8_t*)0x7fff001fef65 = t340;
    *(uint8_t*)0x7fff001fef64 = t341;
    *(uint8_t*)0x7fff001fef63 = t342;
    *(uint8_t*)0x7fff001fef62 = t343;
    *(uint8_t*)0x7fff001fef61 = t344;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t345;
    *(uint8_t*)0x7fff001fef96 = t346;
    *(uint8_t*)0x7fff001fef95 = t347;
    *(uint8_t*)0x7fff001fef94 = t348;
    *(uint8_t*)0x7fff001fef93 = t349;
    *(uint8_t*)0x7fff001fef92 = t350;
    *(uint8_t*)0x7fff001fef91 = t351;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t352;
    *(uint8_t*)0x7fff001fef9e = t353;
    *(uint8_t*)0x7fff001fef9d = t354;
    *(uint8_t*)0x7fff001fef9c = t355;
    *(uint8_t*)0x7fff001fef9b = t356;
    *(uint8_t*)0x7fff001fef9a = t357;
    *(uint8_t*)0x7fff001fef99 = t358;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t359;
    *(uint8_t*)0x7fff001fefb6 = t360;
    *(uint8_t*)0x7fff001fefb5 = t361;
    *(uint8_t*)0x7fff001fefb4 = t362;
    *(uint8_t*)0x7fff001fefb3 = t363;
    *(uint8_t*)0x7fff001fefb2 = t364;
    *(uint8_t*)0x7fff001fefb1 = t365;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403d61ad: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142ae37e3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142ae37f4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140932306: push rbp
    *(uint8_t*)0x7fff001fee37 = t338;
    *(uint8_t*)0x7fff001fee36 = t339;
    *(uint8_t*)0x7fff001fee35 = t340;
    *(uint8_t*)0x7fff001fee34 = t341;
    *(uint8_t*)0x7fff001fee33 = t342;
    *(uint8_t*)0x7fff001fee32 = t343;
    *(uint8_t*)0x7fff001fee31 = t344;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140932315: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xe5;
    *(uint8_t*)0x7fff001fedb6 = 0x15;
    *(uint8_t*)0x7fff001fedb5 = 0x44;
    *(uint8_t*)0x7fff001fedb4 = 0x79;
    *(uint8_t*)0x7fff001fedb3 = 0x8e;
    *(uint8_t*)0x7fff001fedb2 = 0x18;
    *(uint8_t*)0x7fff001fedb1 = 0x2c;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x14093231e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t366;
    *(uint8_t*)0x7fff001fed3e = t367;
    *(uint8_t*)0x7fff001fed3d = t368;
    *(uint8_t*)0x7fff001fed3c = t369;
    *(uint8_t*)0x7fff001fed3b = t370;
    *(uint8_t*)0x7fff001fed3a = t371;
    *(uint8_t*)0x7fff001fed39 = t372;
    *(uint64_t*)0x7fff001fed38 = v2805;

    // 0x14093232d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t373;
    *(uint8_t*)0x7fff001fee0e = t374;
    *(uint8_t*)0x7fff001fee0d = t375;
    *(uint8_t*)0x7fff001fee0c = t376;
    *(uint8_t*)0x7fff001fee0b = t377;
    *(uint8_t*)0x7fff001fee0a = t378;
    *(uint8_t*)0x7fff001fee09 = t379;
    *(uint64_t*)0x7fff001fee08 = v2818;

    // 0x140932341: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2833;

    // 0x140932369: cmp r8, rax
    *(bytes<0>*)<sym> = 0x3cfd8df0dfe35a1b;

    // 0x14093236f: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2874;

    // 0x140932382: cmp r8, rax
    *(bytes<0>*)<sym> = 0x3cfd8df0dfe35a1c;

    // 0x1409323b0: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t380;
    *(uint8_t*)0x7fff001fed46 = t381;
    *(uint8_t*)0x7fff001fed45 = t382;
    *(uint8_t*)0x7fff001fed44 = t383;
    *(uint8_t*)0x7fff001fed43 = t384;
    *(uint8_t*)0x7fff001fed42 = t385;
    *(uint8_t*)0x7fff001fed41 = t386;
    *(uint64_t*)0x7fff001fed40 = v2938;

    // 0x1409323c9: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2971;

    // 0x1409323d8: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t387;
    *(uint8_t*)0x7fff001fede6 = t388;
    *(uint8_t*)0x7fff001fede5 = t389;
    *(uint8_t*)0x7fff001fede4 = t390;
    *(uint8_t*)0x7fff001fede3 = t391;
    *(uint8_t*)0x7fff001fede2 = t392;
    *(uint8_t*)0x7fff001fede1 = t393;
    *(uint64_t*)0x7fff001fede0 = v2984;

    // 0x1409323e4: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2997;

    // 0x1409323f3: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t394;
    *(uint8_t*)0x7fff001fed4e = t395;
    *(uint8_t*)0x7fff001fed4d = t396;
    *(uint8_t*)0x7fff001fed4c = t397;
    *(uint8_t*)0x7fff001fed4b = t398;
    *(uint8_t*)0x7fff001fed4a = t399;
    *(uint8_t*)0x7fff001fed49 = t400;
    *(uint64_t*)0x7fff001fed48 = v3010;

    // 0x140932402: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3023;

    // 0x140932411: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t401;
    *(uint8_t*)0x7fff001fedbe = t402;
    *(uint8_t*)0x7fff001fedbd = t403;
    *(uint8_t*)0x7fff001fedbc = t404;
    *(uint8_t*)0x7fff001fedbb = t405;
    *(uint8_t*)0x7fff001fedba = t406;
    *(uint8_t*)0x7fff001fedb9 = t407;
    *(uint64_t*)0x7fff001fedb8 = v3036;

    // 0x14093241d: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t408;
    *(uint8_t*)0x7fff001fedee = t409;
    *(uint8_t*)0x7fff001feded = t410;
    *(uint8_t*)0x7fff001fedec = t411;
    *(uint8_t*)0x7fff001fedeb = t412;
    *(uint8_t*)0x7fff001fedea = t413;
    *(uint8_t*)0x7fff001fede9 = t414;
    *(uint64_t*)0x7fff001fede8 = v3049;

    // 0x140932429: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x140932430: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t415;
    *(uint8_t*)0x7fff001fed1e = t416;
    *(uint8_t*)0x7fff001fed1d = t417;
    *(uint8_t*)0x7fff001fed1c = t418;
    *(uint8_t*)0x7fff001fed1b = t419;
    *(uint8_t*)0x7fff001fed1a = t420;
    *(uint8_t*)0x7fff001fed19 = t421;
    *(uint64_t*)0x7fff001fed18 = v3062;

    // 0x14093244a: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3090;

    // 0x140932482: mov qword ptr [rdx + rcx], r10
    *(uint64_t*)0x7fff001fed00 = v3090;

    // 0x140932536: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0xff;
    *(uint8_t*)0x7fff001fed5e = 0xff;
    *(uint8_t*)0x7fff001fed5d = 0x80;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0xff;
    *(uint8_t*)0x7fff001fed5a = 0xe0;
    *(uint8_t*)0x7fff001fed59 = 0x10;
    *(uint64_t*)0x7fff001fed58 = v3342;

    // 0x14093254a: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x1a;
    *(uint8_t*)0x7fff001fed76 = 0x4c;
    *(uint8_t*)0x7fff001fed75 = 0xc;
    *(uint8_t*)0x7fff001fed74 = 0xbd;
    *(uint8_t*)0x7fff001fed73 = 0x93;
    *(uint8_t*)0x7fff001fed72 = 0xa5;
    *(uint8_t*)0x7fff001fed71 = 0xaa;
    *(uint64_t*)0x7fff001fed70 = v3363;

    // 0x140932554: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0xe5;
    *(uint8_t*)0x7fff001fed6e = 0xb3;
    *(uint8_t*)0x7fff001fed6d = 0x73;
    *(uint8_t*)0x7fff001fed6c = 0x43;
    *(uint8_t*)0x7fff001fed6b = 0x6c;
    *(uint8_t*)0x7fff001fed6a = 0x3a;
    *(uint8_t*)0x7fff001fed69 = 0x65;
    *(uint64_t*)0x7fff001fed68 = v3381;

    // 0x14093255e: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t422;
    *(uint8_t*)0x7fff001fedde = t423;
    *(uint8_t*)0x7fff001feddd = t424;
    *(uint8_t*)0x7fff001feddc = t425;
    *(uint8_t*)0x7fff001feddb = t426;
    *(uint8_t*)0x7fff001fedda = t427;
    *(uint8_t*)0x7fff001fedd9 = t428;
    *(uint64_t*)0x7fff001fedd8 = v3400;

    // 0x140932568: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14093257e: mov dword ptr [rsi + rdx], ecx
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x1409325b8: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x5a;
    *(uint8_t*)0x7fff001fed66 = 0x28;
    *(uint8_t*)0x7fff001fed65 = 0x1e;
    *(uint8_t*)0x7fff001fed64 = 0x6d;
    *(uint8_t*)0x7fff001fed63 = 0x31;
    *(uint8_t*)0x7fff001fed62 = 0x83;
    *(uint8_t*)0x7fff001fed61 = 0xe3;
    *(uint64_t*)0x7fff001fed60 = v3523;

    // 0x1409325cf: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x6f;
    *(uint8_t*)0x7fff001fed56 = 0xd;
    *(uint8_t*)0x7fff001fed55 = 0x13;
    *(uint8_t*)0x7fff001fed54 = 0xd2;
    *(uint8_t*)0x7fff001fed53 = 0xc5;
    *(uint8_t*)0x7fff001fed52 = 0x9a;
    *(uint8_t*)0x7fff001fed51 = 0x1b;
    *(uint64_t*)0x7fff001fed50 = v3551;

    // 0x1409325e0: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fed07 = 0x6f;
    *(uint8_t*)0x7fff001fed06 = 0xd;
    *(uint8_t*)0x7fff001fed05 = 0x13;
    *(uint8_t*)0x7fff001fed04 = 0xd2;
    *(uint8_t*)0x7fff001fed03 = 0xc5;
    *(uint8_t*)0x7fff001fed02 = 0x9a;
    *(uint8_t*)0x7fff001fed01 = 0x1b;
    *(uint64_t*)0x7fff001fed00 = v3551;

    // 0x140932608: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v2906;

    // 0x140932618: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x2dd6ff3977c2afcc;

    // 0x14093264e: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xe8aac5352114e468;

    // 0x140932655: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3702;

    // 0x14093267c: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v2831;

    // 0x1409326bc: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3824;

    // 0x140932792: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3911;

    // 0x1409327c0: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0xfc;
    *(uint8_t*)0x7fff001fed8e = 0x1b;
    *(uint8_t*)0x7fff001fed8d = 0x33;
    *(uint8_t*)0x7fff001fed8c = 0xe4;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x2a;
    *(uint8_t*)0x7fff001fed89 = 0x6a;
    *(uint64_t*)0x7fff001fed88 = v4043;

    // 0x1409327d4: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v3644;

    // 0x140932821: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd1b85a146d4f7ed0;

    // 0x14093282e: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4258;

    // 0x140932862: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4338;

    // 0x1409329c4: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x8b;
    *(uint8_t*)0x7fff001fed7e = 0x90;
    *(uint8_t*)0x7fff001fed7d = 0x7e;
    *(uint8_t*)0x7fff001fed7c = 0x43;
    *(uint8_t*)0x7fff001fed7b = 0x69;
    *(uint8_t*)0x7fff001fed7a = 0xba;
    *(uint8_t*)0x7fff001fed79 = 0xae;
    *(uint64_t*)0x7fff001fed78 = v4745;

    // 0x140932a23: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc881f078c3703464;

    // 0x140932a5c: mov ecx, esi
    *(bytes<0>*)<sym> = t429;

    // 0x140932a6f: mov qword ptr [rcx + rsi], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v4527;

    // 0x140932a76: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4953;

    // 0x140932aa4: mov ecx, esi
    *(bytes<0>*)<sym> = t430;

    // 0x140932ae3: mov ecx, esi
    *(bytes<0>*)<sym> = t431;

    // 0x140932b0c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5134;

    // 0x140932b4a: mov ecx, esi
    *(bytes<0>*)<sym> = t432;

    // 0x140932b68: cmp r14, rax
    *(bytes<0>*)<sym> = t433;

    // 0x140932b74: movzx eax, cl
    *(bytes<0>*)<sym> = t434;
    *(bytes<0>*)<sym> = t435;

    // 0x140932b77: and esi, eax
    *(bytes<0>*)<sym> = t436;

    // 0x140932b7c: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t437;
    *(uint8_t*)0x7fff001fee06 = t438;
    *(uint8_t*)0x7fff001fee05 = t439;
    *(uint8_t*)0x7fff001fee04 = t440;
    *(uint8_t*)0x7fff001fee03 = t441;
    *(uint8_t*)0x7fff001fee02 = t442;
    *(uint8_t*)0x7fff001fee01 = t443;
    *(uint64_t*)0x7fff001fee00 = v5266;

    // 0x140932ba6: mov ecx, esi
    *(bytes<0>*)<sym> = t444;

    // 0x140932bb5: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t445;
    *(uint8_t*)0x7fff001fed86 = t446;
    *(uint8_t*)0x7fff001fed85 = t447;
    *(uint8_t*)0x7fff001fed84 = t448;
    *(uint8_t*)0x7fff001fed83 = t449;
    *(uint8_t*)0x7fff001fed82 = t450;
    *(uint8_t*)0x7fff001fed81 = t451;
    *(uint64_t*)0x7fff001fed80 = v5344;

    // 0x140932c0c: mov ecx, esi
    *(bytes<0>*)<sym> = t452;

    // 0x140932c3b: mov ecx, esi
    *(bytes<0>*)<sym> = t453;

    // 0x140932c7a: mov ecx, esi
    *(bytes<0>*)<sym> = t454;

    // 0x140932c99: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x8b;
    *(uint8_t*)0x7fff001fedce = 0xe1;
    *(uint8_t*)0x7fff001fedcd = 0x3a;
    *(uint8_t*)0x7fff001fedcc = 0x78;
    *(uint8_t*)0x7fff001fedcb = 0xb4;
    *(uint8_t*)0x7fff001fedca = 0xa0;
    *(uint8_t*)0x7fff001fedc9 = 0xdd;
    *(uint64_t*)0x7fff001fedc8 = v4490;

    // 0x140932cae: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t455;
    *(uint8_t*)0x7fff001feda6 = t456;
    *(uint8_t*)0x7fff001feda5 = t457;
    *(uint8_t*)0x7fff001feda4 = t458;
    *(uint8_t*)0x7fff001feda3 = t459;
    *(uint8_t*)0x7fff001feda2 = t460;
    *(uint8_t*)0x7fff001feda1 = t461;
    *(uint64_t*)0x7fff001feda0 = v5402;

    // 0x140932cbc: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5666;

    // 0x140932ced: mov ecx, esi
    *(bytes<0>*)<sym> = t462;

    // 0x140932d09: cmp r14, rcx
    *(bytes<0>*)<sym> = t463;

    // 0x140932d14: movzx eax, al
    *(bytes<0>*)<sym> = t464;
    *(bytes<0>*)<sym> = t465;

    // 0x140932d17: and ecx, eax
    *(bytes<0>*)<sym> = t466;

    // 0x140932d1c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t467;
    *(uint8_t*)0x7fff001fee16 = t468;
    *(uint8_t*)0x7fff001fee15 = t469;
    *(uint8_t*)0x7fff001fee14 = t470;
    *(uint8_t*)0x7fff001fee13 = t471;
    *(uint8_t*)0x7fff001fee12 = t472;
    *(uint8_t*)0x7fff001fee11 = t473;
    *(uint64_t*)0x7fff001fee10 = v5781;

    // 0x140932d46: mov ecx, esi
    *(bytes<0>*)<sym> = t474;

    // 0x140932d55: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t475;
    *(uint8_t*)0x7fff001fedee = t476;
    *(uint8_t*)0x7fff001feded = t477;
    *(uint8_t*)0x7fff001fedec = t478;
    *(uint8_t*)0x7fff001fedeb = t479;
    *(uint8_t*)0x7fff001fedea = t480;
    *(uint8_t*)0x7fff001fede9 = t481;
    *(uint64_t*)0x7fff001fede8 = v5859;

    // 0x140932d94: mov ecx, ebx
    *(bytes<0>*)<sym> = t482;

    // 0x140932d99: mov ecx, edx
    *(bytes<0>*)<sym> = t483;

    // 0x140932dc3: mov ecx, ebx
    *(bytes<0>*)<sym> = t482;

    // 0x140932dc8: mov ecx, edx
    *(bytes<0>*)<sym> = t484;

    // 0x140932e02: mov ecx, ebx
    *(bytes<0>*)<sym> = t482;

    // 0x140932e07: mov ecx, r13d
    *(bytes<0>*)<sym> = t485;

    // 0x140932e48: mov ecx, ebx
    *(bytes<0>*)<sym> = t482;

    // 0x140932e4d: mov ecx, edx
    *(bytes<0>*)<sym> = t486;

    // 0x140932ec3: mov ecx, ebx
    *(bytes<0>*)<sym> = t482;

    // 0x140932ece: or r10d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t487;

    // 0x140932ed5: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6306;

    // 0x140932ee7: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0xa5;
    *(uint8_t*)0x7fff001fede6 = 0xe4;
    *(uint8_t*)0x7fff001fede5 = 0x1c;
    *(uint8_t*)0x7fff001fede4 = 0xf4;
    *(uint8_t*)0x7fff001fede3 = 0xf2;
    *(uint8_t*)0x7fff001fede2 = 0x76;
    *(uint8_t*)0x7fff001fede1 = 0x36;
    *(uint64_t*)0x7fff001fede0 = v6335;

    // 0x140932f22: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t488;
    *(uint8_t*)0x7fff001fee1e = t489;
    *(uint8_t*)0x7fff001fee1d = t490;
    *(uint8_t*)0x7fff001fee1c = t491;
    *(uint8_t*)0x7fff001fee1b = t492;
    *(uint8_t*)0x7fff001fee1a = t493;
    *(uint8_t*)0x7fff001fee19 = t494;
    *(uint64_t*)0x7fff001fee18 = v6427;

    // 0x140933000: mov qword ptr [rcx], rax
    *(uint8_t*)0x7fff001fee47 = t495;
    *(uint8_t*)0x7fff001fee46 = t496;
    *(uint8_t*)0x7fff001fee45 = t497;
    *(uint8_t*)0x7fff001fee44 = t498;
    *(uint8_t*)0x7fff001fee43 = t499;
    *(uint8_t*)0x7fff001fee42 = t500;
    *(uint8_t*)0x7fff001fee41 = t501;
    *(uint64_t*)0x7fff001fee40 = v6717;

    // 0x140933003: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t502;
    *(uint8_t*)0x7fff001fee4e = t503;
    *(uint8_t*)0x7fff001fee4d = t504;
    *(uint8_t*)0x7fff001fee4c = t505;
    *(uint8_t*)0x7fff001fee4b = t506;
    *(uint8_t*)0x7fff001fee4a = t507;
    *(uint8_t*)0x7fff001fee49 = t508;
    *(uint64_t*)0x7fff001fee48 = v6707;

    // 0x140933018: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = t509;
    *(uint8_t*)0x7fff001fedde = t510;
    *(uint8_t*)0x7fff001feddd = t511;
    *(uint8_t*)0x7fff001feddc = t512;
    *(uint8_t*)0x7fff001feddb = t513;
    *(uint8_t*)0x7fff001fedda = t514;
    *(uint8_t*)0x7fff001fedd9 = t515;
    *(uint64_t*)0x7fff001fedd8 = v6512;

    // 0x14093304b: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6231;

    // 0x14093305f: mov qword ptr [rcx + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t516;
    *(uint8_t*)0x7fff001fee76 = t517;
    *(uint8_t*)0x7fff001fee75 = t518;
    *(uint8_t*)0x7fff001fee74 = t519;
    *(uint8_t*)0x7fff001fee73 = t520;
    *(uint8_t*)0x7fff001fee72 = t521;
    *(uint8_t*)0x7fff001fee71 = t522;
    *(uint64_t*)0x7fff001fee70 = v6855;

    // 0x1409330aa: mov qword ptr [rcx + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t523;
    *(uint8_t*)0x7fff001fef2e = t524;
    *(uint8_t*)0x7fff001fef2d = t525;
    *(uint8_t*)0x7fff001fef2c = t526;
    *(uint8_t*)0x7fff001fef2b = t527;
    *(uint8_t*)0x7fff001fef2a = t528;
    *(uint8_t*)0x7fff001fef29 = t529;
    *(uint64_t*)0x7fff001fef28 = v6944;

    // 0x140933133: mov qword ptr [rcx + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t530;
    *(uint8_t*)0x7fff001fef36 = t531;
    *(uint8_t*)0x7fff001fef35 = t532;
    *(uint8_t*)0x7fff001fef34 = t533;
    *(uint8_t*)0x7fff001fef33 = t534;
    *(uint8_t*)0x7fff001fef32 = t535;
    *(uint8_t*)0x7fff001fef31 = t536;
    *(uint64_t*)0x7fff001fef30 = v7120;

    // 0x140933156: mov qword ptr [rcx + 0x108], rsi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7151;

    // 0x14093317c: mov qword ptr [rcx + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7184;

    // 0x140933188: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409331fa: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t537;
    *(uint8_t*)0x7fff001fef96 = t538;
    *(uint8_t*)0x7fff001fef95 = t539;
    *(uint8_t*)0x7fff001fef94 = t540;
    *(uint8_t*)0x7fff001fef93 = t541;
    *(uint8_t*)0x7fff001fef92 = t542;
    *(uint8_t*)0x7fff001fef91 = t543;
    *(uint64_t*)0x7fff001fef90 = v7324;

    // 0x14093328e: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t544;
    *(uint8_t*)0x7fff001fefb6 = t545;
    *(uint8_t*)0x7fff001fefb5 = t546;
    *(uint8_t*)0x7fff001fefb4 = t547;
    *(uint8_t*)0x7fff001fefb3 = t548;
    *(uint8_t*)0x7fff001fefb2 = t549;
    *(uint8_t*)0x7fff001fefb1 = t550;
    *(uint64_t*)0x7fff001fefb0 = v7515;

    // 0x14093332c: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t551;
    *(uint8_t*)0x7fff001fefde = t552;
    *(uint8_t*)0x7fff001fefdd = t553;
    *(uint8_t*)0x7fff001fefdc = t554;
    *(uint8_t*)0x7fff001fefdb = t555;
    *(uint8_t*)0x7fff001fefda = t556;
    *(uint8_t*)0x7fff001fefd9 = t557;
    *(uint64_t*)0x7fff001fefd8 = v7696;

    // 0x140435957: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x59;
    *(uint64_t*)0x7fff001fee38 = 0x14043595c;

    // 0x140435964: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x59;
    *(uint64_t*)0x7fff001feff8 = 0x140435968;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t558;
    *(uint8_t*)0x7fff001feff6 = t559;
    *(uint8_t*)0x7fff001feff5 = t560;
    *(uint8_t*)0x7fff001feff4 = t561;
    *(uint8_t*)0x7fff001feff3 = t562;
    *(uint8_t*)0x7fff001feff2 = t563;
    *(uint8_t*)0x7fff001feff1 = t564;
    *(uint64_t*)0x7fff001feff0 = v7987;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t565;
    *(uint8_t*)0x7fff001fefee = t566;
    *(uint8_t*)0x7fff001fefed = t567;
    *(uint8_t*)0x7fff001fefec = t568;
    *(uint8_t*)0x7fff001fefeb = t569;
    *(uint8_t*)0x7fff001fefea = t570;
    *(uint8_t*)0x7fff001fefe9 = t571;
    *(uint64_t*)0x7fff001fefe8 = v7963;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t572;
    *(uint8_t*)0x7fff001fefe6 = t573;
    *(uint8_t*)0x7fff001fefe5 = t574;
    *(uint8_t*)0x7fff001fefe4 = t575;
    *(uint8_t*)0x7fff001fefe3 = t576;
    *(uint8_t*)0x7fff001fefe2 = t577;
    *(uint8_t*)0x7fff001fefe1 = t578;
    *(uint64_t*)0x7fff001fefe0 = v7985;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7961;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t579;
    *(uint8_t*)0x7fff001fefd6 = t580;
    *(uint8_t*)0x7fff001fefd5 = t581;
    *(uint8_t*)0x7fff001fefd4 = t582;
    *(uint8_t*)0x7fff001fefd3 = t583;
    *(uint8_t*)0x7fff001fefd2 = t584;
    *(uint8_t*)0x7fff001fefd1 = t585;
    *(uint64_t*)0x7fff001fefd0 = v7971;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t586;
    *(uint8_t*)0x7fff001fefce = t587;
    *(uint8_t*)0x7fff001fefcd = t588;
    *(uint8_t*)0x7fff001fefcc = t589;
    *(uint8_t*)0x7fff001fefcb = t590;
    *(uint8_t*)0x7fff001fefca = t591;
    *(uint8_t*)0x7fff001fefc9 = t592;
    *(uint64_t*)0x7fff001fefc8 = v8003;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t593;
    *(uint8_t*)0x7fff001fefc6 = t594;
    *(uint8_t*)0x7fff001fefc5 = t595;
    *(uint8_t*)0x7fff001fefc4 = t596;
    *(uint8_t*)0x7fff001fefc3 = t597;
    *(uint8_t*)0x7fff001fefc2 = t598;
    *(uint8_t*)0x7fff001fefc1 = t599;
    *(uint64_t*)0x7fff001fefc0 = v8001;

    // 0x14001abfa: movdqa xmmword ptr [rsp + 0x110], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14001ac04: movdqa xmmword ptr [rsp + 0x100], xmm9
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

    // 0x14001ac0e: movdqa xmmword ptr [rsp + 0xf0], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14001ac18: movdqa xmmword ptr [rsp + 0xe0], xmm7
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

    // 0x14001ac21: movdqa xmmword ptr [rsp + 0xd0], xmm6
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

    // 0x14001ac8e: call 0x14027c200
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x1;
    *(uint8_t*)0x7fff001fee99 = 0xac;
    *(uint64_t*)0x7fff001fee98 = 0x14001ac93;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t600;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t601;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = t602;
    *(uint8_t*)0x7fff001fee96 = t603;
    *(uint8_t*)0x7fff001fee95 = t604;
    *(uint8_t*)0x7fff001fee94 = t605;
    *(uint8_t*)0x7fff001fee93 = t606;
    *(uint8_t*)0x7fff001fee92 = t607;
    *(uint8_t*)0x7fff001fee91 = t608;
    *(uint64_t*)0x7fff001fee90 = v8220;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x27;
    *(uint8_t*)0x7fff001fee89 = 0xc3;
    *(uint64_t*)0x7fff001fee88 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee87 = 0x1;
    *(uint8_t*)0x7fff001fee86 = 0x1;
    *(uint8_t*)0x7fff001fee85 = 0x1;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x1;
    *(uint8_t*)0x7fff001fee82 = 0x1;
    *(uint8_t*)0x7fff001fee81 = 0x1;
    *(uint64_t*)0x7fff001fee80 = v8322;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = t609;
    *(uint8_t*)0x7fff001fee7e = t610;
    *(uint8_t*)0x7fff001fee7d = t611;
    *(uint8_t*)0x7fff001fee7c = t612;
    *(uint8_t*)0x7fff001fee7b = t613;
    *(uint8_t*)0x7fff001fee7a = t614;
    *(uint8_t*)0x7fff001fee79 = t615;
    *(uint64_t*)0x7fff001fee78 = v8281;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v8324;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v8297;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v8318;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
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

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x27;
    *(uint8_t*)0x7fff001fee29 = 0xc3;
    *(uint64_t*)0x7fff001fee28 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee27 = t616;
    *(uint8_t*)0x7fff001fee26 = t617;
    *(uint8_t*)0x7fff001fee25 = t618;
    *(uint8_t*)0x7fff001fee24 = t619;
    *(uint8_t*)0x7fff001fee23 = t620;
    *(uint8_t*)0x7fff001fee22 = t621;
    *(uint8_t*)0x7fff001fee21 = t622;
    *(uint64_t*)0x7fff001fee20 = v8218;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x3;
    *(uint8_t*)0x7fff001fee11 = 0x6;
    *(uint32_t*)0x7fff001fee10 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee17 = 0x2;
    *(uint8_t*)0x7fff001fee16 = 0x10;
    *(uint8_t*)0x7fff001fee15 = 0x8;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee1b = 0x7f;
    *(uint8_t*)0x7fff001fee1a = 0xba;
    *(uint8_t*)0x7fff001fee19 = 0xe3;
    *(uint32_t*)0x7fff001fee18 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee1f = 0xbf;
    *(uint8_t*)0x7fff001fee1e = 0xeb;
    *(uint8_t*)0x7fff001fee1d = 0xfb;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint32_t*)0x7fff001fee1c = 0xbfebfbff;
```
