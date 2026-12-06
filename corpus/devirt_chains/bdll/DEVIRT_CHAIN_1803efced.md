# Devirtualized pseudocode — chain bdll_1803efced

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803efced` |
| seed | `0x850cefd6e0c6d196` |
| insns_emulated | `4000` |
| expected_insns | `1001` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x961ba2f1baf8e68c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1869 |
| raw mem_writes | 6322 |
| stmts after lifting | 4509 |
| constant-only writes before fold | 2690 |
| constant-only writes after fold  | 2690 |
| byte-stores coalesced | 240 |
| stmts killed by DCE | 1821 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.65 |

## Final register state (meta.final_regs)

```
   rax = 0x348672ef99192945
   rcx = 0x4bb0b0dd
   rdx = 0x0
   r12 = 0x7fff001ff0a0
   r13 = 0xafb838ecfaf4745f
   rsp = 0x7fff001fed88
   rip = 0x961ba2f1baf8e68e
```

## CSE common sub-expressions

```
    t1 = (v2922 + v2794)
    t2 = (v2936 ^ v2934)
    t3 = (v2938 * v2934)
    t4 = (v2949 >> 0x3c)
    t5 = (v2958 >> 0x20)
    t6 = (v2960 >> (zext<64>(extract<7:0>(v2951)) & 0x3f))
    t7 = (v2969 ^ v2945)
    t8 = (v2984 * v2934)
    t9 = (v2997 ^ v2995)
   t10 = (v2999 * v2995)
   t11 = (v3010 >> 0x3c)
   t12 = (v3019 >> 0x20)
   t13 = (v3021 >> (zext<64>(extract<7:0>(v3012)) & 0x3f))
   t14 = (v3028 ^ v3006)
   t15 = (v3035 * v2995)
   t16 = (v2991 ^ v3042)
   t17 = (v3053 ^ v3046)
   t18 = (v3064 ^ v3062)
   t19 = (v3079 * v3062)
   t20 = (v3090 >> 0x3c)
   t21 = (v3099 >> 0x20)
   t22 = (v3101 >> (zext<64>(extract<7:0>(v3092)) & 0x3f))
   t23 = (v3108 ^ v3086)
   t24 = (v3115 * v3062)
   t25 = (v3122 ^ v3042)
   t26 = (v3146 ^ v3126)
   t27 = (v3174 | v3055)
   t28 = concat(0x0, ((v3181 == 1) ? 0x1 : 0x0))
   t29 = (v3187 ^ v3185)
   t30 = (v3189 * v3185)
   t31 = (v3200 >> 0x3c)
   t32 = (v3209 >> 0x20)
   t33 = (v3211 >> (zext<64>(extract<7:0>(v3202)) & 0x3f))
   t34 = (v3218 ^ v3196)
   t35 = (v3225 * v3185)
   t36 = (v3232 ^ v3133)
   t37 = (v3243 ^ v3236)
   t38 = concat(0x0, ((v3250 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v3256)
   t40 = (v2976 * v3257)
   t41 = (v3275 + v3159)
   t42 = (v3245 | v3148)
   t43 = (v3638 | v3055)
   t44 = concat(0x0, ((v3686 == 0) ? 0x1 : 0x0))
   t45 = concat(0x0, (((v3686 == 0) ? 0x1 : 0x0) | 0x1))
   t46 = zext<?>(v4291)
   t47 = (v3630 * v4292)
   t48 = (v4236 + v4294)
   t49 = concat(extract<63:8>(v4292), (v4290 | 0x1))
   t50 = zext<?>(v4861)
   t51 = (v4862 * v4649)
   t52 = (v4864 + v4657)
   t53 = (v5366 ^ v5364)
   t54 = (v5368 * v5364)
   t55 = (v5379 >> 0x3c)
   t56 = (v5388 >> 0x20)
   t57 = (v5390 >> (zext<64>(extract<7:0>(v5381)) & 0x3f))
   t58 = (v5397 ^ v5375)
   t59 = (v5404 * v5364)
   t60 = (v5411 ^ v3042)
   t61 = (v5439 ^ v5435)
   t62 = (v5441 * v5435)
   t63 = (v5452 >> 0x3c)
   t64 = (v5461 >> 0x20)
   t65 = (v5463 >> (zext<64>(extract<7:0>(v5454)) & 0x3f))
   t66 = (v5470 ^ v5448)
   t67 = (v5486 ^ v5484)
   t68 = (v5488 * v5484)
   t69 = (v5499 >> 0x3c)
   t70 = (v5508 >> 0x20)
   t71 = (v5510 >> (zext<64>(extract<7:0>(v5501)) & 0x3f))
   t72 = (v5477 * v5435)
   t73 = (v5517 ^ v5495)
   t74 = (v5528 * v5484)
   t75 = (v5524 ^ v5535)
   t76 = (v5548 ^ v5546)
   t77 = (v5550 * v5546)
   t78 = (v5561 >> 0x3c)
   t79 = (v5570 >> 0x20)
   t80 = (v5572 >> (zext<64>(extract<7:0>(v5563)) & 0x3f))
   t81 = (v5586 ^ v5539)
   t82 = (v5579 ^ v5557)
   t83 = (v5595 * v5546)
   t84 = (v5602 ^ v5535)
   t85 = (v5613 ^ v5606)
   t86 = (v5615 | v5588)
   t87 = (v5631 ^ v5629)
   t88 = (v5633 * v5629)
   t89 = (v5644 >> 0x3c)
   t90 = (v5653 >> 0x20)
   t91 = (v5655 >> (zext<64>(extract<7:0>(v5646)) & 0x3f))
   t92 = (v5662 ^ v5640)
   t93 = (v5669 * v5629)
   t94 = (v5676 ^ v5535)
   t95 = (v5687 ^ v5680)
   t96 = (v5783 + v5775)
   t97 = (v5689 | v5622)
   t98 = concat(0x0, ((v5804 == 1) ? 0x1 : 0x0))
   t99 = (v5847 ^ v5845)
  t100 = (v5849 * v5845)
  t101 = (v5860 >> 0x3c)
  t102 = (v5869 >> 0x20)
  t103 = (v5871 >> (zext<64>(extract<7:0>(v5862)) & 0x3f))
  t104 = (v5878 ^ v5856)
  t105 = (v5885 * v5845)
  t106 = (v5892 ^ v5535)
  t107 = (v5927 + v5919)
  t108 = (v5957 + v5949)
  t109 = (v6084 * v6086)
  t110 = (v6076 + v6086)
  t111 = (v6088 + v6076)
  t112 = (v6542 ^ v6569)
  t113 = (v6561 ^ v6569)
  t114 = (v6602 * v6604)
  t115 = (v6604 - v6594)
  t116 = (v6610 + v6618)
  t117 = (v6571 + v6640)
  t118 = (v6578 + v6640)
  t119 = (v6630 + v6610)
  t120 = (v6606 + v6672)
  t121 = (v6873 * v6875)
  t122 = (v6875 - v6866)
  t123 = (v6881 + v6889)
  t124 = (v6897 + v6881)
  t125 = -(v7351)
  t126 = (v7662 - v7664)
  t127 = (v7674 + v7666)
  t128 = (v9968 ^ v9966)
  t129 = (v9970 * v9966)
  t130 = (v9981 >> 0x3c)
  t131 = (v9990 >> 0x20)
  t132 = (v9992 >> (zext<64>(extract<7:0>(v9983)) & 0x3f))
  t133 = (v9999 ^ v9977)
  t134 = (v10013 * v9966)
  t135 = (v10026 ^ v10024)
  t136 = (v10028 * v10024)
  t137 = (v10039 >> 0x3c)
  t138 = (v10048 >> 0x20)
  t139 = (v10050 >> (zext<64>(extract<7:0>(v10041)) & 0x3f))
  t140 = (v10057 ^ v10035)
  t141 = (v10064 * v10024)
  t142 = (v10071 ^ v10020)
  t143 = (v10082 ^ v10075)
  t144 = (v10093 ^ v10091)
  t145 = (v10095 * v10091)
  t146 = (v10106 >> 0x3c)
  t147 = (v10115 >> 0x20)
  t148 = (v10117 >> (zext<64>(extract<7:0>(v10108)) & 0x3f))
  t149 = (v10124 ^ v10102)
  t150 = (v10131 * v10091)
  t151 = (v10138 ^ v10020)
  t152 = (v10149 ^ v10142)
  t153 = (v10151 | v10084)
  t154 = concat(0x0, ((v10184 == 1) ? 0x1 : 0x0))
  t155 = (v10190 ^ v10188)
  t156 = (v10194 * v10188)
  t157 = (v10205 >> 0x3c)
  t158 = (v10214 >> 0x20)
  t159 = (v10216 >> (zext<64>(extract<7:0>(v10207)) & 0x3f))
  t160 = (v10223 ^ v10201)
  t161 = (v10230 * v10188)
  t162 = (v10237 ^ v10020)
  t163 = concat(0x0, ((v10256 == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v10309)
  t165 = (v10317 * v10310)
  t166 = (v10347 - v10319)
  t167 = (v10349 + v9351)
  t168 = (v10467 ^ v10465)
  t169 = (v10469 * v10465)
  t170 = (v10480 >> 0x3c)
  t171 = (v10489 >> 0x20)
  t172 = (v10491 >> (zext<64>(extract<7:0>(v10482)) & 0x3f))
  t173 = (v10498 ^ v10476)
  t174 = (v10505 * v10465)
  t175 = (v10512 ^ v10020)
  t176 = (v10749 + v10523)
  t177 = (v10751 * v10323)
  t178 = (v10789 - v10759)
  t179 = (v10799 + v10759)
  t180 = (v11022 - v11014)
  t181 = (v11032 + v11024)
  t182 = (v11056 ^ v11054)
  t183 = (v11058 * v11054)
  t184 = (v11069 >> 0x3c)
  t185 = (v11078 >> 0x20)
  t186 = (v11080 >> (zext<64>(extract<7:0>(v11071)) & 0x3f))
  t187 = (v11087 ^ v11065)
  t188 = (v11103 ^ v11101)
  t189 = (v11107 * v11101)
  t190 = (v11118 >> 0x3c)
  t191 = (v11127 >> 0x20)
  t192 = (v11129 >> (zext<64>(extract<7:0>(v11120)) & 0x3f))
  t193 = (v11094 * v11054)
  t194 = (v11136 ^ v11114)
  t195 = (v11147 * v11101)
  t196 = (v11143 ^ v11154)
  t197 = (v11167 ^ v11165)
  t198 = (v11169 * v11165)
  t199 = (v11180 >> 0x3c)
  t200 = (v11189 >> 0x20)
  t201 = (v11191 >> (zext<64>(extract<7:0>(v11182)) & 0x3f))
  t202 = (v11205 ^ v11158)
  t203 = (v11198 ^ v11176)
  t204 = (v11214 * v11165)
  t205 = (v11221 ^ v11154)
  t206 = (v11232 ^ v11225)
  t207 = (v11234 | v11207)
  t208 = (v11250 ^ v11248)
  t209 = (v11252 * v11248)
  t210 = (v11263 >> 0x3c)
  t211 = (v11272 >> 0x20)
  t212 = (v11274 >> (zext<64>(extract<7:0>(v11265)) & 0x3f))
  t213 = (v11281 ^ v11259)
  t214 = (v11288 * v11248)
  t215 = (v11295 ^ v11154)
  t216 = (v11306 ^ v11299)
  t217 = (v11326 - v11046)
  t218 = (v11308 | v11241)
  t219 = concat(0x0, ((v11365 == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v11369)
  t221 = (v11392 ^ v11390)
  t222 = (v11394 * v11390)
  t223 = (v11405 >> 0x3c)
  t224 = (v11414 >> 0x20)
  t225 = (v11416 >> (zext<64>(extract<7:0>(v11407)) & 0x3f))
  t226 = (v11423 ^ v11401)
  t227 = (v11430 * v11390)
  t228 = (v11437 ^ v11154)
  t229 = (v11459 - v11046)
  t230 = (v11461 - v11349)
  t231 = (v11477 + v11469)
  t232 = (v11479 * v11377)
  t233 = (v11530 ^ v11528)
  t234 = (v11532 * v11528)
  t235 = (v11543 >> 0x3c)
  t236 = (v11552 >> 0x20)
  t237 = (v11554 >> (zext<64>(extract<7:0>(v11545)) & 0x3f))
  t238 = (v11561 ^ v11539)
  t239 = (v11568 * v11528)
  t240 = (v11581 ^ v11579)
  t241 = (v11583 * v11579)
  t242 = (v11594 >> 0x3c)
  t243 = (v11603 >> 0x20)
  t244 = (v11605 >> (zext<64>(extract<7:0>(v11596)) & 0x3f))
  t245 = (v11612 ^ v11590)
  t246 = (v11619 * v11579)
  t247 = (v11575 ^ v11626)
  t248 = (v11637 ^ v11630)
  t249 = (v10192 ^ v11646)
  t250 = (v11648 * v11646)
  t251 = (v11659 >> 0x3c)
  t252 = (v11668 >> 0x20)
  t253 = (v11670 >> (zext<64>(extract<7:0>(v11661)) & 0x3f))
  t254 = (v11677 ^ v11655)
  t255 = (v11684 * v11646)
  t256 = (v11691 ^ v11626)
  t257 = (v11704 ^ v11702)
  t258 = (v11706 * v11702)
  t259 = (v11717 >> 0x3c)
  t260 = (v11726 >> 0x20)
  t261 = (v11728 >> (zext<64>(extract<7:0>(v11719)) & 0x3f))
  t262 = (v11742 ^ v11695)
  t263 = (v11744 | v11639)
  t264 = (v11735 ^ v11713)
  t265 = (v11758 * v11702)
  t266 = (v11765 ^ v11626)
  t267 = (v11776 ^ v11769)
  t268 = (v11349 + v11487)
  t269 = (v11807 + v11046)
  t270 = (v11817 - v11809)
  t271 = (v11778 | v11751)
  t272 = concat(0x0, ((v11856 == 1) ? 0x1 : 0x0))
  t273 = (v11862 ^ v11860)
  t274 = (v11864 * v11860)
  t275 = (v11875 >> 0x3c)
  t276 = (v11884 >> 0x20)
  t277 = (v11886 >> (zext<64>(extract<7:0>(v11877)) & 0x3f))
  t278 = zext<?>(v11900)
  t279 = (v11893 ^ v11871)
  t280 = (v11908 * v11860)
  t281 = (v11915 ^ v11626)
  t282 = (v11919 - v11046)
  t283 = (v11926 - v11349)
  t284 = (v11934 - v11487)
  t285 = (v11942 - v11840)
  t286 = (v11958 + v11950)
  t287 = (v11809 + v9643)
  t288 = (v11968 + v11840)
  t289 = (v11960 * v11901)
  t290 = (v11976 + v11990)
  t291 = (v11992 + v11986)
  t292 = (v11105 - v12030)
  t293 = (v12040 | v11336)
  t294 = (v12051 | v11984)
  t295 = (v12053 | v12042)
  t296 = concat(extract<63:8>(v12060), 0x0)
  t297 = (v12032 * v12133)
  t298 = (v12151 + v12030)
  t299 = (v12191 * v12193)
  t300 = (v12199 * v12195)
  t301 = (v12205 * v12195)
  t302 = (v12201 + v12193)
  t303 = (v12219 - v12193)
  t304 = (v12233 + v12221)
  t305 = (v12221 + v12231)
  t306 = (v12211 + v12262)
  t307 = (v12245 - v12262)
  t308 = (v12207 - v12262)
  t309 = (v12290 * v12042)
  t310 = (v12266 + v12292)
  t311 = (v12282 - v12292)
  t312 = (v12274 - v12292)
  t313 = (v12296 + v12320)
  t314 = (v12312 - v12320)
  t315 = (v12332 * v11984)
  t316 = (v12340 + v12324)
  t317 = (v12376 ^ v9762)
  t318 = (v12391 * v12189)
  t319 = (v12397 * v12393)
  t320 = (v12403 * v12393)
  t321 = (v12399 + v12384)
  t322 = (v12405 - v12384)
  t323 = (v12429 + v12417)
  t324 = (v12427 + v12417)
  t325 = (v12451 + v12417)
  t326 = (v12409 + v12466)
  t327 = (v12441 - v12466)
  t328 = (v12458 - v12466)
  t329 = (v12494 * v12042)
  t330 = (v12486 - v12496)
  t331 = (v12508 + v12500)
  t332 = (v12470 + v12496)
  t333 = (v12478 - v12496)
  t334 = (v12518 + v12534)
  t335 = (v12526 - v12534)
  t336 = (v12546 * v11984)
  t337 = (v12565 + v12538)
  t338 = (v12604 * v12189)
  t339 = (v12620 - v12628)
  t340 = (v12646 - v12628)
  t341 = (v12654 - v12640)
  t342 = (v12662 + v12670)
  t343 = (v12690 - v12628)
  t344 = (v12692 - v12640)
  t345 = (v12628 + v12682)
  t346 = (v12708 + v12640)
  t347 = (v12042 * v12672)
  t348 = (v12700 - v12724)
  t349 = (v12672 - v12724)
  t350 = (v12716 + v12724)
  t351 = (v12736 - v12752)
  t352 = (v12744 + v12752)
  t353 = (v12756 * v11984)
  t354 = (v12764 + v12772)
  t355 = (v12795 - v12797)
  t356 = (v12799 * v12807)
  t357 = (v12809 + v12797)
  t358 = (v12836 * v12189)
  t359 = (v12842 * v12189)
  t360 = (v12856 * v12189)
  t361 = (v12850 * v12862)
  t362 = (v12868 * v12864)
  t363 = (v12870 + v12862)
  t364 = (v12888 * v12864)
  t365 = (v12884 + v12890)
  t366 = (v12874 + v12902)
  t367 = (v12890 - v12902)
  t368 = (v12914 * v12922)
  t369 = (v12924 + v12906)
  t370 = (v12958 ^ v12975)
  t371 = (v12984 - v12977)
  t372 = (v13003 * v12986)
  t373 = (v13010 + v12977)
  t374 = (v13037 * v12807)
  t375 = (v13045 + v13035)
  t376 = (v13068 - v13070)
  t377 = (v12682 + v13070)
  t378 = (v13072 - v13090)
  t379 = (v13080 + v13090)
  t380 = (v13094 * v12922)
  t381 = (v13102 + v13110)
  t382 = (v13133 - v13135)
  t383 = (v13137 * v12807)
  t384 = (v13145 + v13135)
  t385 = (v13170 * v12838)
  t386 = (v13172 + v12834)
  t387 = (v13190 * v12838)
  t388 = (v13186 + v13192)
  t389 = (v13176 + v13204)
  t390 = (v13192 - v13204)
  t391 = (v13216 * v12922)
  t392 = (v13224 + v13208)
  t393 = (v13247 + v13249)
  t394 = (v13253 - v13251)
  t395 = (v13263 + v13255)
  t396 = (v13249 + v13273)
  t397 = (v13289 - v13287)
  t398 = (v13273 + v13251)
  t399 = (v13299 + v13309)
  t400 = (v13321 - v13313)
  t401 = (v13331 + v13313)
  t402 = (v13323 * v13341)
  t403 = (v13333 + v13343)
  t404 = (v13375 + v13247)
  t405 = (v13377 - v13368)
  t406 = (v13397 + v13395)
  t407 = (v13399 * v13341)
  t408 = (v13409 + v13417)
  t409 = (v13495 + v12858)
  t410 = (v12858 - v13505)
  t411 = (v13517 + v13509)
  t412 = (v13509 - v13527)
  t413 = (v13539 + v13531)
  t414 = (v13541 * v13341)
  t415 = (v13531 - v13549)
  t416 = (v13561 + v13553)
  t417 = (v13553 - v13571)
  t418 = (v13583 + v13575)
  t419 = (v13585 * v11984)
  t420 = (v12852 + v13454)
  t421 = (v13597 + v13505)
  t422 = (v13605 + v13527)
  t423 = (v13613 + v13549)
  t424 = (v13621 + v13571)
  t425 = (v13629 + v13593)
  t426 = (v13637 + v12000)
  t427 = (v13653 + v13645)
  t428 = zext<?>(v13861)
  t429 = (v13717 * v13864)
  t430 = (v13870 >> 0x20)
  t431 = (v13879 >> 0x3c)
  t432 = (v13872 >> (zext<64>(extract<7:0>(v13881)) & 0x3f))
  t433 = (v13888 ^ v13866)
  t434 = (v13897 * v13864)
  t435 = (v13904 ^ v13859)
  t436 = (v13915 * v13908)
  t437 = (v13921 ^ v13859)
  t438 = (v13923 ^ v13917)
  t439 = zext<?>(v13937)
  t440 = zext<?>(v13942)
  t441 = (v13950 * v13908)
  t442 = (v13956 - v13952)
  t443 = extract<63:56>(v2059)
  t444 = extract<55:48>(v2059)
  t445 = extract<47:40>(v2059)
  t446 = extract<39:32>(v2059)
  t447 = extract<31:24>(v2059)
  t448 = extract<23:16>(v2059)
  t449 = extract<15:8>(v2059)
  t450 = extract<63:56>(v2050)
  t451 = extract<55:48>(v2050)
  t452 = extract<47:40>(v2050)
  t453 = extract<39:32>(v2050)
  t454 = extract<31:24>(v2050)
  t455 = extract<23:16>(v2050)
  t456 = extract<15:8>(v2050)
  t457 = extract<63:56>(v2056)
  t458 = extract<55:48>(v2056)
  t459 = extract<47:40>(v2056)
  t460 = extract<39:32>(v2056)
  t461 = extract<31:24>(v2056)
  t462 = extract<23:16>(v2056)
  t463 = extract<15:8>(v2056)
  t464 = extract<63:56>(v2048)
  t465 = extract<55:48>(v2048)
  t466 = extract<47:40>(v2048)
  t467 = extract<39:32>(v2048)
  t468 = extract<31:24>(v2048)
  t469 = extract<23:16>(v2048)
  t470 = extract<15:8>(v2048)
  t471 = extract<63:56>(v2049)
  t472 = extract<55:48>(v2049)
  t473 = extract<47:40>(v2049)
  t474 = extract<39:32>(v2049)
  t475 = extract<31:24>(v2049)
  t476 = extract<23:16>(v2049)
  t477 = extract<15:8>(v2049)
  t478 = extract<63:56>(v2055)
  t479 = extract<55:48>(v2055)
  t480 = extract<47:40>(v2055)
  t481 = extract<39:32>(v2055)
  t482 = extract<31:24>(v2055)
  t483 = extract<23:16>(v2055)
  t484 = extract<15:8>(v2055)
  t485 = extract<63:56>(v2054)
  t486 = extract<55:48>(v2054)
  t487 = extract<47:40>(v2054)
  t488 = extract<39:32>(v2054)
  t489 = extract<31:24>(v2054)
  t490 = extract<23:16>(v2054)
  t491 = extract<15:8>(v2054)
  t492 = extract<63:56>(v2051)
  t493 = extract<55:48>(v2051)
  t494 = extract<47:40>(v2051)
  t495 = extract<39:32>(v2051)
  t496 = extract<31:24>(v2051)
  t497 = extract<23:16>(v2051)
  t498 = extract<15:8>(v2051)
  t499 = extract<63:56>(v2247)
  t500 = extract<55:48>(v2247)
  t501 = extract<47:40>(v2247)
  t502 = extract<39:32>(v2247)
  t503 = extract<31:24>(v2247)
  t504 = extract<23:16>(v2247)
  t505 = extract<15:8>(v2247)
  t506 = extract<63:56>(v2058)
  t507 = extract<55:48>(v2058)
  t508 = extract<47:40>(v2058)
  t509 = extract<39:32>(v2058)
  t510 = extract<31:24>(v2058)
  t511 = extract<23:16>(v2058)
  t512 = extract<15:8>(v2058)
  t513 = extract<63:56>(v2053)
  t514 = extract<55:48>(v2053)
  t515 = extract<47:40>(v2053)
  t516 = extract<39:32>(v2053)
  t517 = extract<31:24>(v2053)
  t518 = extract<23:16>(v2053)
  t519 = extract<15:8>(v2053)
  t520 = extract<63:56>(v2057)
  t521 = extract<55:48>(v2057)
  t522 = extract<47:40>(v2057)
  t523 = extract<39:32>(v2057)
  t524 = extract<31:24>(v2057)
  t525 = extract<23:16>(v2057)
  t526 = extract<15:8>(v2057)
  t527 = extract<63:56>(v2794)
  t528 = extract<55:48>(v2794)
  t529 = extract<47:40>(v2794)
  t530 = extract<39:32>(v2794)
  t531 = extract<31:24>(v2794)
  t532 = extract<23:16>(v2794)
  t533 = extract<15:8>(v2794)
  t534 = extract<63:56>(v2926)
  t535 = extract<55:48>(v2926)
  t536 = extract<47:40>(v2926)
  t537 = extract<39:32>(v2926)
  t538 = extract<31:24>(v2926)
  t539 = extract<23:16>(v2926)
  t540 = extract<15:8>(v2926)
  t541 = extract<63:56>(v3042)
  t542 = extract<55:48>(v3042)
  t543 = extract<47:40>(v3042)
  t544 = extract<39:32>(v3042)
  t545 = extract<31:24>(v3042)
  t546 = extract<23:16>(v3042)
  t547 = extract<15:8>(v3042)
  t548 = (extract<31:0>(v3254) & extract<31:0>(v3183))
  t549 = extract<63:56>(v3257)
  t550 = extract<55:48>(v3257)
  t551 = extract<47:40>(v3257)
  t552 = extract<39:32>(v3257)
  t553 = extract<31:24>(v3256)
  t554 = extract<23:16>(v3256)
  t555 = extract<15:8>(v3256)
  t556 = extract<63:56>(v3701)
  t557 = extract<55:48>(v3701)
  t558 = extract<47:40>(v3701)
  t559 = extract<39:32>(v3701)
  t560 = extract<31:24>(v3701)
  t561 = extract<23:16>(v3701)
  t562 = extract<15:8>(v3701)
  t563 = extract<63:56>(v3714)
  t564 = extract<55:48>(v3714)
  t565 = extract<47:40>(v3714)
  t566 = extract<39:32>(v3714)
  t567 = extract<31:24>(v3714)
  t568 = extract<23:16>(v3714)
  t569 = extract<15:8>(v3714)
  t570 = extract<63:56>(v3727)
  t571 = extract<55:48>(v3727)
  t572 = extract<47:40>(v3727)
  t573 = extract<39:32>(v3727)
  t574 = extract<31:24>(v3727)
  t575 = extract<23:16>(v3727)
  t576 = extract<15:8>(v3727)
  t577 = extract<63:56>(v3740)
  t578 = extract<55:48>(v3740)
  t579 = extract<47:40>(v3740)
  t580 = extract<39:32>(v3740)
  t581 = extract<31:24>(v3740)
  t582 = extract<23:16>(v3740)
  t583 = extract<15:8>(v3740)
  t584 = extract<63:56>(v3753)
  t585 = extract<55:48>(v3753)
  t586 = extract<47:40>(v3753)
  t587 = extract<39:32>(v3753)
  t588 = extract<31:24>(v3753)
  t589 = extract<23:16>(v3753)
  t590 = extract<15:8>(v3753)
  t591 = extract<63:56>(v3766)
  t592 = extract<55:48>(v3766)
  t593 = extract<47:40>(v3766)
  t594 = extract<39:32>(v3766)
  t595 = extract<31:24>(v3766)
  t596 = extract<23:16>(v3766)
  t597 = extract<15:8>(v3766)
  t598 = extract<63:56>(v3779)
  t599 = extract<55:48>(v3779)
  t600 = extract<47:40>(v3779)
  t601 = extract<39:32>(v3779)
  t602 = extract<31:24>(v3779)
  t603 = extract<23:16>(v3779)
  t604 = extract<15:8>(v3779)
  t605 = (((v3686 == 0) ? 0x1 : 0x0) | 0x1)
  t606 = zext<?>(v4290)
  t607 = (v4290 | 0x1)
  t608 = zext<?>(v4860)
  t609 = extract<63:56>(v5415)
  t610 = extract<55:48>(v5415)
  t611 = extract<47:40>(v5415)
  t612 = extract<39:32>(v5415)
  t613 = extract<31:24>(v5415)
  t614 = extract<23:16>(v5415)
  t615 = extract<15:8>(v5415)
  t616 = extract<63:56>(v7426)
  t617 = extract<55:48>(v7426)
  t618 = extract<47:40>(v7426)
  t619 = extract<39:32>(v7426)
  t620 = extract<31:24>(v7426)
  t621 = extract<23:16>(v7426)
  t622 = extract<15:8>(v7426)
  t623 = extract<63:56>(v7875)
  t624 = extract<55:48>(v7875)
  t625 = extract<47:40>(v7875)
  t626 = extract<39:32>(v7875)
  t627 = extract<31:24>(v7875)
  t628 = extract<23:16>(v7875)
  t629 = extract<15:8>(v7875)
  t630 = extract<63:56>(v7897)
  t631 = extract<55:48>(v7897)
  t632 = extract<47:40>(v7897)
  t633 = extract<39:32>(v7897)
  t634 = extract<31:24>(v7897)
  t635 = extract<23:16>(v7897)
  t636 = extract<15:8>(v7897)
  t637 = extract<63:56>(v7901)
  t638 = extract<55:48>(v7901)
  t639 = extract<47:40>(v7901)
  t640 = extract<39:32>(v7901)
  t641 = extract<31:24>(v7901)
  t642 = extract<23:16>(v7901)
  t643 = extract<15:8>(v7901)
  t644 = extract<63:56>(v7917)
  t645 = extract<55:48>(v7917)
  t646 = extract<47:40>(v7917)
  t647 = extract<39:32>(v7917)
  t648 = extract<31:24>(v7917)
  t649 = extract<23:16>(v7917)
  t650 = extract<15:8>(v7917)
  t651 = extract<63:56>(v7921)
  t652 = extract<55:48>(v7921)
  t653 = extract<47:40>(v7921)
  t654 = extract<39:32>(v7921)
  t655 = extract<31:24>(v7921)
  t656 = extract<23:16>(v7921)
  t657 = extract<15:8>(v7921)
  t658 = extract<63:56>(v7931)
  t659 = extract<55:48>(v7931)
  t660 = extract<47:40>(v7931)
  t661 = extract<39:32>(v7931)
  t662 = extract<31:24>(v7931)
  t663 = extract<23:16>(v7931)
  t664 = extract<15:8>(v7931)
  t665 = extract<63:56>(v9710)
  t666 = extract<55:48>(v9710)
  t667 = extract<47:40>(v9710)
  t668 = extract<39:32>(v9710)
  t669 = extract<31:24>(v9710)
  t670 = extract<23:16>(v9710)
  t671 = extract<15:8>(v9710)
  t672 = extract<63:56>(v9723)
  t673 = extract<55:48>(v9723)
  t674 = extract<47:40>(v9723)
  t675 = extract<39:32>(v9723)
  t676 = extract<31:24>(v9723)
  t677 = extract<23:16>(v9723)
  t678 = extract<15:8>(v9723)
  t679 = extract<63:56>(v9762)
  t680 = extract<55:48>(v9762)
  t681 = extract<47:40>(v9762)
  t682 = extract<39:32>(v9762)
  t683 = extract<31:24>(v9762)
  t684 = extract<23:16>(v9762)
  t685 = extract<15:8>(v9762)
  t686 = (v10241 - v10248)
  t687 = (extract<31:0>(v10307) & extract<31:0>(v10186))
  t688 = extract<63:56>(v10310)
  t689 = extract<55:48>(v10310)
  t690 = extract<47:40>(v10310)
  t691 = extract<39:32>(v10310)
  t692 = extract<31:24>(v10309)
  t693 = extract<23:16>(v10309)
  t694 = extract<15:8>(v10309)
  t695 = extract<63:56>(v10319)
  t696 = extract<55:48>(v10319)
  t697 = extract<47:40>(v10319)
  t698 = extract<39:32>(v10319)
  t699 = extract<31:24>(v10319)
  t700 = extract<23:16>(v10319)
  t701 = extract<15:8>(v10319)
  t702 = extract<63:56>(v10357)
  t703 = extract<55:48>(v10357)
  t704 = extract<47:40>(v10357)
  t705 = extract<39:32>(v10357)
  t706 = extract<31:24>(v10357)
  t707 = extract<23:16>(v10357)
  t708 = extract<15:8>(v10357)
  t709 = extract<63:56>(v10516)
  t710 = extract<55:48>(v10516)
  t711 = extract<47:40>(v10516)
  t712 = extract<39:32>(v10516)
  t713 = extract<31:24>(v10516)
  t714 = extract<23:16>(v10516)
  t715 = extract<15:8>(v10516)
  t716 = (0x1 & extract<31:0>(v11367))
  t717 = extract<63:56>(v11370)
  t718 = extract<55:48>(v11370)
  t719 = extract<47:40>(v11370)
  t720 = extract<39:32>(v11370)
  t721 = extract<31:24>(v11369)
  t722 = extract<23:16>(v11369)
  t723 = extract<15:8>(v11369)
  t724 = extract<63:56>(v11441)
  t725 = extract<55:48>(v11441)
  t726 = extract<47:40>(v11441)
  t727 = extract<39:32>(v11441)
  t728 = extract<31:24>(v11441)
  t729 = extract<23:16>(v11441)
  t730 = extract<15:8>(v11441)
  t731 = (0x1 & extract<31:0>(v11858))
  t732 = extract<63:56>(v12000)
  t733 = extract<55:48>(v12000)
  t734 = extract<47:40>(v12000)
  t735 = extract<39:32>(v12000)
  t736 = extract<31:24>(v12000)
  t737 = extract<23:16>(v12000)
  t738 = extract<15:8>(v12000)
  t739 = extract<63:56>(v12060)
  t740 = extract<55:48>(v12060)
  t741 = extract<47:40>(v12060)
  t742 = extract<39:32>(v12060)
  t743 = extract<31:24>(v12060)
  t744 = extract<23:16>(v12060)
  t745 = extract<15:8>(v12060)
  t746 = extract<63:56>(v12133)
  t747 = extract<55:48>(v12133)
  t748 = extract<47:40>(v12133)
  t749 = extract<39:32>(v12133)
  t750 = extract<31:24>(v12133)
  t751 = extract<23:16>(v12133)
  t752 = extract<15:8>(v12133)
  t753 = extract<63:56>(v12008)
  t754 = extract<55:48>(v12008)
  t755 = extract<47:40>(v12008)
  t756 = extract<39:32>(v12008)
  t757 = extract<31:24>(v12008)
  t758 = extract<23:16>(v12008)
  t759 = extract<15:8>(v12008)
  t760 = extract<63:56>(v12155)
  t761 = extract<55:48>(v12155)
  t762 = extract<47:40>(v12155)
  t763 = extract<39:32>(v12155)
  t764 = extract<31:24>(v12155)
  t765 = extract<23:16>(v12155)
  t766 = extract<15:8>(v12155)
  t767 = extract<63:56>(v12344)
  t768 = extract<55:48>(v12344)
  t769 = extract<47:40>(v12344)
  t770 = extract<39:32>(v12344)
  t771 = extract<31:24>(v12344)
  t772 = extract<23:16>(v12344)
  t773 = extract<15:8>(v12344)
  t774 = extract<63:56>(v11984)
  t775 = extract<55:48>(v11984)
  t776 = extract<47:40>(v11984)
  t777 = extract<39:32>(v11984)
  t778 = extract<31:24>(v11900)
  t779 = extract<23:16>(v11900)
  t780 = extract<15:8>(v11900)
  t781 = extract<63:56>(v12569)
  t782 = extract<55:48>(v12569)
  t783 = extract<47:40>(v12569)
  t784 = extract<39:32>(v12569)
  t785 = extract<31:24>(v12569)
  t786 = extract<23:16>(v12569)
  t787 = extract<15:8>(v12569)
  t788 = extract<63:56>(v12776)
  t789 = extract<55:48>(v12776)
  t790 = extract<47:40>(v12776)
  t791 = extract<39:32>(v12776)
  t792 = extract<31:24>(v12776)
  t793 = extract<23:16>(v12776)
  t794 = extract<15:8>(v12776)
  t795 = extract<63:56>(v12813)
  t796 = extract<55:48>(v12813)
  t797 = extract<47:40>(v12813)
  t798 = extract<39:32>(v12813)
  t799 = extract<31:24>(v12813)
  t800 = extract<23:16>(v12813)
  t801 = extract<15:8>(v12813)
  t802 = extract<63:56>(v12928)
  t803 = extract<55:48>(v12928)
  t804 = extract<47:40>(v12928)
  t805 = extract<39:32>(v12928)
  t806 = extract<31:24>(v12928)
  t807 = extract<23:16>(v12928)
  t808 = extract<15:8>(v12928)
  t809 = extract<63:56>(v13014)
  t810 = extract<55:48>(v13014)
  t811 = extract<47:40>(v13014)
  t812 = extract<39:32>(v13014)
  t813 = extract<31:24>(v13014)
  t814 = extract<23:16>(v13014)
  t815 = extract<15:8>(v13014)
  t816 = extract<63:56>(v13049)
  t817 = extract<55:48>(v13049)
  t818 = extract<47:40>(v13049)
  t819 = extract<39:32>(v13049)
  t820 = extract<31:24>(v13049)
  t821 = extract<23:16>(v13049)
  t822 = extract<15:8>(v13049)
  t823 = extract<63:56>(v13114)
  t824 = extract<55:48>(v13114)
  t825 = extract<47:40>(v13114)
  t826 = extract<39:32>(v13114)
  t827 = extract<31:24>(v13114)
  t828 = extract<23:16>(v13114)
  t829 = extract<15:8>(v13114)
  t830 = extract<63:56>(v13149)
  t831 = extract<55:48>(v13149)
  t832 = extract<47:40>(v13149)
  t833 = extract<39:32>(v13149)
  t834 = extract<31:24>(v13149)
  t835 = extract<23:16>(v13149)
  t836 = extract<15:8>(v13149)
  t837 = extract<63:56>(v13228)
  t838 = extract<55:48>(v13228)
  t839 = extract<47:40>(v13228)
  t840 = extract<39:32>(v13228)
  t841 = extract<31:24>(v13228)
  t842 = extract<23:16>(v13228)
  t843 = extract<15:8>(v13228)
  t844 = extract<63:56>(v13347)
  t845 = extract<55:48>(v13347)
  t846 = extract<47:40>(v13347)
  t847 = extract<39:32>(v13347)
  t848 = extract<31:24>(v13347)
  t849 = extract<23:16>(v13347)
  t850 = extract<15:8>(v13347)
  t851 = extract<63:56>(v13421)
  t852 = extract<55:48>(v13421)
  t853 = extract<47:40>(v13421)
  t854 = extract<39:32>(v13421)
  t855 = extract<31:24>(v13421)
  t856 = extract<23:16>(v13421)
  t857 = extract<15:8>(v13421)
  t858 = extract<63:56>(v13711)
  t859 = extract<55:48>(v13711)
  t860 = extract<47:40>(v13711)
  t861 = extract<39:32>(v13711)
  t862 = extract<31:24>(v13711)
  t863 = extract<23:16>(v13711)
  t864 = extract<15:8>(v13711)
  t865 = extract<63:56>(v13715)
  t866 = extract<55:48>(v13715)
  t867 = extract<47:40>(v13715)
  t868 = extract<39:32>(v13715)
  t869 = extract<31:24>(v13715)
  t870 = extract<23:16>(v13715)
  t871 = extract<15:8>(v13715)
  t872 = extract<63:56>(v13735)
  t873 = extract<55:48>(v13735)
  t874 = extract<47:40>(v13735)
  t875 = extract<39:32>(v13735)
  t876 = extract<31:24>(v13735)
  t877 = extract<23:16>(v13735)
  t878 = extract<15:8>(v13735)
  t879 = extract<63:56>(v13725)
  t880 = extract<55:48>(v13725)
  t881 = extract<47:40>(v13725)
  t882 = extract<39:32>(v13725)
  t883 = extract<31:24>(v13725)
  t884 = extract<23:16>(v13725)
  t885 = extract<15:8>(v13725)
  t886 = extract<63:56>(v13731)
  t887 = extract<55:48>(v13731)
  t888 = extract<47:40>(v13731)
  t889 = extract<39:32>(v13731)
  t890 = extract<31:24>(v13731)
  t891 = extract<23:16>(v13731)
  t892 = extract<15:8>(v13731)
  t893 = extract<63:56>(v13689)
  t894 = extract<55:48>(v13689)
  t895 = extract<47:40>(v13689)
  t896 = extract<39:32>(v13689)
  t897 = extract<31:24>(v13689)
  t898 = extract<23:16>(v13689)
  t899 = extract<15:8>(v13689)
  t900 = extract<63:56>(v13723)
  t901 = extract<55:48>(v13723)
  t902 = extract<47:40>(v13723)
  t903 = extract<39:32>(v13723)
  t904 = extract<31:24>(v13723)
  t905 = extract<23:16>(v13723)
  t906 = extract<15:8>(v13723)
  t907 = extract<31:0>(v13703)
  t908 = (extract<31:0>(v13908) * 0xe5d38c97)
  t909 = (v13937 ^ 0xd09128d4)
  t910 = extract<7:0>(v13952)
  t911 = (0x2 * extract<7:0>(v13952))
  t912 = (0x3 * extract<7:0>(v13952))
  t913 = (0x4 * extract<7:0>(v13952))
  t914 = (0x5 * extract<7:0>(v13952))
  t915 = (0x6 * extract<7:0>(v13952))
  t916 = (0x7 * extract<7:0>(v13952))
  t917 = (0x8 * extract<7:0>(v13952))
  t918 = (0x9 * extract<7:0>(v13952))
  t919 = (0xa * extract<7:0>(v13952))
  t920 = (0xb * extract<7:0>(v13952))
  t921 = (0xc * extract<7:0>(v13952))
  t922 = (0xd * extract<7:0>(v13952))
  t923 = (0xe * extract<7:0>(v13952))
  t924 = (0xf * extract<7:0>(v13952))
  t925 = (0x10 * extract<7:0>(v13952))
  t926 = (0x11 * extract<7:0>(v13952))
  t927 = (0x12 * extract<7:0>(v13952))
  t928 = (0x13 * extract<7:0>(v13952))
  t929 = (0x14 * extract<7:0>(v13952))
  t930 = (0x15 * extract<7:0>(v13952))
  t931 = (0x16 * extract<7:0>(v13952))
  t932 = (0x17 * extract<7:0>(v13952))
  t933 = (0x18 * extract<7:0>(v13952))
  t934 = (0x19 * extract<7:0>(v13952))
  t935 = (0x1a * extract<7:0>(v13952))
  t936 = (0x1b * extract<7:0>(v13952))
  t937 = (0x1c * extract<7:0>(v13952))
  t938 = (0x1d * extract<7:0>(v13952))
  t939 = (0x1e * extract<7:0>(v13952))
  t940 = (0x1f * extract<7:0>(v13952))
  t941 = (0x20 * extract<7:0>(v13952))
  t942 = (0x21 * extract<7:0>(v13952))
  t943 = (0x22 * extract<7:0>(v13952))
  t944 = (0x23 * extract<7:0>(v13952))
  t945 = (0x24 * extract<7:0>(v13952))
  t946 = (0x25 * extract<7:0>(v13952))
  t947 = (0x26 * extract<7:0>(v13952))
  t948 = (0x27 * extract<7:0>(v13952))
  t949 = (0x28 * extract<7:0>(v13952))
  t950 = (0x29 * extract<7:0>(v13952))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18148547f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1814f7d38: mov rbp, rsp
    rbp = v2770;

    // 0x1814f7d42: mov r14, r12
    r14 = v2673;

    // 0x1814f7d45: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x1814f7d54: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x1814f7d6f: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1814f7dcb: add r9, rdi
    r9 = t1;

    // 0x1814f7dd8: mov r8, r9
    r8 = v2926;

    // 0x1814f7ddb: xor r8, rsi
    r8 = t2;

    // 0x1814f7dde: imul r8, rsi
    r8 = t3;

    // 0x1814f7de2: mov rcx, r8
    rcx = v2945;

    // 0x1814f7de5: shr rcx, 0x3c
    rcx = t4;

    // 0x1814f7de9: mov rdi, r8
    rdi = v2945;

    // 0x1814f7dec: shr rdi, 0x20
    rdi = t5;

    // 0x1814f7dfa: shr rdi, cl
    rdi = t6;

    // 0x1814f7e00: xor rdi, r8
    rdi = t7;

    // 0x1814f7e03: imul rdi, rsi
    rdi = t8;

    // 0x1814f7e11: mov rsi, r9
    rsi = v2926;

    // 0x1814f7e14: xor rsi, rdx
    rsi = t9;

    // 0x1814f7e17: imul rsi, rdx
    rsi = t10;

    // 0x1814f7e1b: mov rcx, rsi
    rcx = v3006;

    // 0x1814f7e1e: shr rcx, 0x3c
    rcx = t11;

    // 0x1814f7e22: mov r8, rsi
    r8 = v3006;

    // 0x1814f7e25: shr r8, 0x20
    r8 = t12;

    // 0x1814f7e29: shr r8, cl
    r8 = t13;

    // 0x1814f7e2c: xor r8, rsi
    r8 = t14;

    // 0x1814f7e2f: imul r8, rdx
    r8 = t15;

    // 0x1814f7e33: xor rdi, r8
    rdi = t16;

    // 0x1814f7e40: xor rdx, rdi
    rdx = t17;

    // 0x1814f7e4d: mov rdi, r9
    rdi = v2926;

    // 0x1814f7e50: mov r10, r9
    r10 = v2926;

    // 0x1814f7e57: xor rdi, rsi
    rdi = t18;

    // 0x1814f7e5a: imul rdi, rsi
    rdi = t19;

    // 0x1814f7e5e: mov rcx, rdi
    rcx = v3086;

    // 0x1814f7e61: shr rcx, 0x3c
    rcx = t20;

    // 0x1814f7e65: mov r9, rdi
    r9 = v3086;

    // 0x1814f7e68: shr r9, 0x20
    r9 = t21;

    // 0x1814f7e6c: shr r9, cl
    r9 = t22;

    // 0x1814f7e6f: xor r9, rdi
    r9 = t23;

    // 0x1814f7e72: imul r9, rsi
    r9 = t24;

    // 0x1814f7e76: xor r9, r8
    r9 = t25;

    // 0x1814f7e79: mov r11, r8
    r11 = v3042;

    // 0x1814f7e8a: xor r8, r9
    r8 = t26;

    // 0x1814f7e91: mov rdi, rbx
    rdi = v2876;

    // 0x1814f7e99: mov rcx, r8
    rcx = v3148;

    // 0x1814f7e9c: or rcx, rdx
    rcx = t27;

    // 0x1814f7e9f: sete bl
    rbx = t28;

    // 0x1814f7eac: mov r9, r10
    r9 = v3066;

    // 0x1814f7eaf: xor r9, rsi
    r9 = t29;

    // 0x1814f7eb2: imul r9, rsi
    r9 = t30;

    // 0x1814f7eb6: mov rcx, r9
    rcx = v3196;

    // 0x1814f7eb9: shr rcx, 0x3c
    rcx = t31;

    // 0x1814f7ebd: mov r10, r9
    r10 = v3196;

    // 0x1814f7ec0: shr r10, 0x20
    r10 = t32;

    // 0x1814f7ec4: shr r10, cl
    r10 = t33;

    // 0x1814f7ec7: xor r10, r9
    r10 = t34;

    // 0x1814f7eca: imul r10, rsi
    r10 = t35;

    // 0x1814f7ece: xor r10, r11
    r10 = t36;

    // 0x1814f7edb: xor r11, r10
    r11 = t37;

    // 0x1814f7ee3: sete cl
    rcx = t38;

    // 0x1814f7ee6: and ecx, ebx
    rcx = t39;

    // 0x1814f7eec: imul rax, rcx
    rax = t40;

    // 0x1814f7ef0: add rax, rdi
    rax = t41;

    // 0x1814f7ef3: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1814f7f05: mov r9, rcx
    r9 = v3287;

    // 0x1814f7f08: mov rdi, rcx
    rdi = v3287;

    // 0x1814f7f0b: xor r9, rsi
    r9 = v3289;

    // 0x1814f7f12: mov rcx, r9
    rcx = v3302;

    // 0x1814f7f19: mov r12, r9
    r12 = v3302;

    // 0x1814f7f2d: mov rbx, rdi
    rbx = v3293;

    // 0x1814f7f30: xor rbx, r10
    rbx = v3331;

    // 0x1814f7f37: mov rcx, rbx
    rcx = v3342;

    // 0x1814f7f3e: mov r15, rbx
    r15 = v3342;

    // 0x1814f7f77: mov r10, rdi
    r10 = v3293;

    // 0x1814f7f7a: xor r10, r9
    r10 = v3409;

    // 0x1814f7f81: mov rcx, r10
    rcx = v3431;

    // 0x1814f7f88: mov rbx, r10
    rbx = v3431;

    // 0x1814f7fbf: mov r9, rdi
    r9 = v3293;

    // 0x1814f7fc2: xor r9, rsi
    r9 = v3507;

    // 0x1814f7fc9: mov rcx, r9
    rcx = v3518;

    // 0x1814f7fd0: mov r10, r9
    r10 = v3518;

    // 0x1814f7ffb: mov rdi, rcx
    rdi = v3579;

    // 0x1814f8017: mov r13, qword ptr [rbp - 0x70]
    r13 = v2807;

    // 0x1814f802e: or r11, r8
    r11 = t42;

    // 0x1814f8043: add rsi, qword ptr [r14 + 0x50]
    rsi = v2234;

    // 0x1814f804e: or r11, rdx
    r11 = t43;

    // 0x1814f8051: mov rdx, qword ptr [r14]
    rdx = v2710;

    // 0x1814f805b: mov rdx, qword ptr [r14 + 8]
    rdx = v2059;

    // 0x1814f8066: mov rdx, qword ptr [r14 + 0x38]
    rdx = v2050;

    // 0x1814f806e: mov rdx, qword ptr [r14 + 0x78]
    rdx = v2048;

    // 0x1814f8076: mov rdx, qword ptr [r14 + 0x80]
    rdx = v2049;

    // 0x1814f8084: mov rdx, qword ptr [r14 + 0xc8]
    rdx = v2051;

    // 0x1814f8092: mov rdx, qword ptr [r14 + 0xf0]
    rdx = v2247;

    // 0x1814f80a0: mov rdx, qword ptr [r14 + 0x120]
    rdx = v2058;

    // 0x1814f80b6: setne bl
    rbx = t44;

    // 0x1814f80c3: mov rax, r14
    rax = v3794;

    // 0x1814f80c6: xor rax, rdx
    rax = v3798;

    // 0x1814f80cd: mov rcx, rax
    rcx = v3809;

    // 0x1814f80d4: mov r11, rax
    r11 = v3809;

    // 0x1814f80db: shr r11, cl
    r11 = v3824;

    // 0x1814f80eb: mov r15, r14
    r15 = v3794;

    // 0x1814f80ee: xor r15, rsi
    r15 = v3845;

    // 0x1814f80f5: mov rcx, r15
    rcx = v3856;

    // 0x1814f80fc: mov rax, r15
    rax = v3856;

    // 0x1814f811e: mov rsi, r14
    rsi = v3794;

    // 0x1814f8121: xor rsi, rdx
    rsi = v3907;

    // 0x1814f8128: mov rcx, rsi
    rcx = v3918;

    // 0x1814f812f: mov r15, rsi
    r15 = v3918;

    // 0x1814f816a: mov r11, r14
    r11 = v3794;

    // 0x1814f816d: xor r11, rsi
    r11 = v3990;

    // 0x1814f8174: mov rcx, r11
    rcx = v4001;

    // 0x1814f817b: mov r15, r11
    r15 = v4001;

    // 0x1814f81a2: mov rax, r14
    rax = v3794;

    // 0x1814f81a9: mov rdx, rax
    rdx = v4068;

    // 0x1814f81ba: mov r15, r14
    r15 = v3794;

    // 0x1814f81c0: mov rax, r14
    rax = v3794;

    // 0x1814f81d7: sub rsi, r14
    rsi = v4134;

    // 0x1814f81ed: mov r11, r14
    r11 = v3794;

    // 0x1814f8225: or bl, r11b
    rbx = t45;

    // 0x1814f8228: movzx r13d, bl
    r13 = t46;

    // 0x1814f822c: imul r9, r13
    r9 = t47;

    // 0x1814f8230: add r10, r9
    r10 = t48;

    // 0x1814f823c: mov r11, rdx
    r11 = v4216;

    // 0x1814f8246: mov rax, r10
    rax = v4310;

    // 0x1814f8256: add r9, r10
    r9 = v4334;

    // 0x1814f8275: mov rdx, r14
    rdx = v3794;

    // 0x1814f8278: xor rdx, rbx
    rdx = v4381;

    // 0x1814f827f: mov rcx, rdx
    rcx = v4392;

    // 0x1814f8286: mov rax, rdx
    rax = v4392;

    // 0x1814f82a4: mov rbx, r14
    rbx = v3794;

    // 0x1814f82a7: xor rbx, rdx
    rbx = v4439;

    // 0x1814f82ae: mov rcx, rbx
    rcx = v4450;

    // 0x1814f82b5: mov r9, rbx
    r9 = v4450;

    // 0x1814f82e0: mov rdx, r14
    rdx = v3794;

    // 0x1814f82e3: xor rdx, rsi
    rdx = v4506;

    // 0x1814f82ea: mov rcx, rdx
    rcx = v4517;

    // 0x1814f82f1: mov rax, rdx
    rax = v4517;

    // 0x1814f830f: mov rdx, r14
    rdx = v3794;

    // 0x1814f8312: xor rdx, r8
    rdx = v4564;

    // 0x1814f8319: mov rcx, rdx
    rcx = v4575;

    // 0x1814f8320: mov rsi, rdx
    rsi = v4575;

    // 0x1814f8370: sub rax, r14
    rax = v4674;

    // 0x1814f83a4: mov rax, qword ptr [rbp - 0x40]
    rax = v4068;

    // 0x1814f83d0: or r13b, r9b
    r13 = t49;

    // 0x1814f83d3: movzx edx, r13b
    rdx = t50;

    // 0x1814f83d7: imul rdx, r8
    rdx = t51;

    // 0x1814f83e5: mov r11, qword ptr [rbp - 0x90]
    r11 = v3293;

    // 0x1814f83ec: mov rdi, r11
    rdi = v4870;

    // 0x1814f83ef: xor rdi, rsi
    rdi = v4868;

    // 0x1814f83f6: mov rcx, rdi
    rcx = v4881;

    // 0x1814f83fd: mov rax, rdi
    rax = v4881;

    // 0x1814f8407: add rdx, r10
    rdx = t52;

    // 0x1814f841e: mov r8, r11
    r8 = v4870;

    // 0x1814f8421: xor r8, rsi
    r8 = v4936;

    // 0x1814f8428: mov rcx, r8
    rcx = v4947;

    // 0x1814f842f: mov rdi, r8
    rdi = v4947;

    // 0x1814f8457: mov r8, r11
    r8 = v4870;

    // 0x1814f845a: xor r8, rsi
    r8 = v4997;

    // 0x1814f8461: mov rcx, r8
    rcx = v5008;

    // 0x1814f8468: mov rax, r8
    rax = v5008;

    // 0x1814f8479: mov r15, qword ptr [rbp - 0x10]
    r15 = v2863;

    // 0x1814f84a4: mov r8, r11
    r8 = v4870;

    // 0x1814f84a7: mov rbx, r11
    rbx = v4870;

    // 0x1814f84aa: xor r8, rdi
    r8 = v5078;

    // 0x1814f84b1: mov rcx, r8
    rcx = v5091;

    // 0x1814f84b8: mov r11, r8
    r11 = v5091;

    // 0x1814f84f0: mov r8, rbx
    r8 = v5082;

    // 0x1814f84f3: xor r8, rsi
    r8 = v5167;

    // 0x1814f84fa: mov rcx, r8
    rcx = v5178;

    // 0x1814f8501: mov r11, r8
    r11 = v5178;

    // 0x1814f8530: mov r8, rcx
    r8 = v5243;

    // 0x1814f8541: mov rdi, rbx
    rdi = v5082;

    // 0x1814f8544: xor rdi, rsi
    rdi = v5263;

    // 0x1814f854b: mov rcx, rdi
    rcx = v5274;

    // 0x1814f8552: mov r11, rdi
    r11 = v5274;

    // 0x1814f856d: mov rcx, r11
    rcx = v5314;

    // 0x1814f8570: sub rcx, r10
    rcx = v5332;

    // 0x1814f8584: add rax, r10
    rax = v5054;

    // 0x1814f8591: mov r8, qword ptr [rbp - 0x28]
    r8 = v2926;

    // 0x1814f8595: xor r8, rsi
    r8 = t53;

    // 0x1814f8598: imul r8, rsi
    r8 = t54;

    // 0x1814f859c: mov rcx, r8
    rcx = v5375;

    // 0x1814f859f: shr rcx, 0x3c
    rcx = t55;

    // 0x1814f85a3: mov rdi, r8
    rdi = v5375;

    // 0x1814f85a6: shr rdi, 0x20
    rdi = t56;

    // 0x1814f85aa: shr rdi, cl
    rdi = t57;

    // 0x1814f85ad: xor rdi, r8
    rdi = t58;

    // 0x1814f85b0: imul rdi, rsi
    rdi = t59;

    // 0x1814f85b4: xor rdi, qword ptr [rbp - 0x18]
    rdi = t60;

    // 0x1814f85b8: mov r12, rdi
    r12 = v5415;

    // 0x1814f85cc: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3701;

    // 0x1814f85d3: mov rsi, rbx
    rsi = v5437;

    // 0x1814f85d6: xor rsi, r14
    rsi = t61;

    // 0x1814f85d9: imul rsi, r14
    rsi = t62;

    // 0x1814f85dd: mov rcx, rsi
    rcx = v5448;

    // 0x1814f85e0: shr rcx, 0x3c
    rcx = t63;

    // 0x1814f85e4: mov rdi, rsi
    rdi = v5448;

    // 0x1814f85e7: shr rdi, 0x20
    rdi = t64;

    // 0x1814f85eb: shr rdi, cl
    rdi = t65;

    // 0x1814f85ee: xor rdi, rsi
    rdi = t66;

    // 0x1814f85fb: mov r11, rbx
    r11 = v5437;

    // 0x1814f85fe: xor r11, r8
    r11 = t67;

    // 0x1814f8601: imul r11, r8
    r11 = t68;

    // 0x1814f8605: mov rcx, r11
    rcx = v5495;

    // 0x1814f8608: shr rcx, 0x3c
    rcx = t69;

    // 0x1814f860c: mov rsi, r11
    rsi = v5495;

    // 0x1814f860f: shr rsi, 0x20
    rsi = t70;

    // 0x1814f8613: shr rsi, cl
    rsi = t71;

    // 0x1814f8616: imul rdi, r14
    rdi = t72;

    // 0x1814f861a: xor rsi, r11
    rsi = t73;

    // 0x1814f861d: imul rsi, r8
    rsi = t74;

    // 0x1814f8621: xor rdi, rsi
    rdi = t75;

    // 0x1814f862e: mov r11, rbx
    r11 = v5437;

    // 0x1814f8631: xor r11, r8
    r11 = t76;

    // 0x1814f8634: imul r11, r8
    r11 = t77;

    // 0x1814f8638: mov rcx, r11
    rcx = v5557;

    // 0x1814f863b: shr rcx, 0x3c
    rcx = t78;

    // 0x1814f863f: mov r14, r11
    r14 = v5557;

    // 0x1814f8642: shr r14, 0x20
    r14 = t79;

    // 0x1814f8646: shr r14, cl
    r14 = t80;

    // 0x1814f8653: xor rcx, rdi
    rcx = t81;

    // 0x1814f8656: xor r14, r11
    r14 = t82;

    // 0x1814f8659: imul r14, r8
    r14 = t83;

    // 0x1814f865d: xor r14, rsi
    r14 = t84;

    // 0x1814f866a: xor rdi, r14
    rdi = t85;

    // 0x1814f866d: or rdi, rcx
    rdi = t86;

    // 0x1814f867a: mov r11, rbx
    r11 = v5437;

    // 0x1814f867d: xor r11, r8
    r11 = t87;

    // 0x1814f8680: imul r11, r8
    r11 = t88;

    // 0x1814f8684: mov rcx, r11
    rcx = v5640;

    // 0x1814f8687: shr rcx, 0x3c
    rcx = t89;

    // 0x1814f868b: mov r14, r11
    r14 = v5640;

    // 0x1814f868e: shr r14, 0x20
    r14 = t90;

    // 0x1814f8692: shr r14, cl
    r14 = t91;

    // 0x1814f8695: xor r14, r11
    r14 = t92;

    // 0x1814f8698: imul r14, r8
    r14 = t93;

    // 0x1814f869c: xor r14, rsi
    r14 = t94;

    // 0x1814f86a9: xor rcx, r14
    rcx = t95;

    // 0x1814f86ac: mov r11, r15
    r11 = v5048;

    // 0x1814f86b2: mov r10, qword ptr [rbp - 0x38]
    r10 = v2833;

    // 0x1814f86c3: sub r15, rax
    r15 = v5709;

    // 0x1814f86d2: mov r8, qword ptr [rbp - 0x30]
    r8 = v3257;

    // 0x1814f86e4: mov r9, r12
    r9 = v5422;

    // 0x1814f86e7: sub r9, rax
    r9 = v5765;

    // 0x1814f86ea: sub r9, r15
    r9 = v5767;

    // 0x1814f86f7: add r13, r9
    r13 = t96;

    // 0x1814f86fe: mov r14, r8
    r14 = v5738;

    // 0x1814f8701: or rcx, rdi
    rcx = t97;

    // 0x1814f8718: sete cl
    rcx = t98;

    // 0x1814f871e: mov r11, rcx
    r11 = v5825;

    // 0x1814f872f: mov r8, rbx
    r8 = v5437;

    // 0x1814f8732: xor r8, rdx
    r8 = t99;

    // 0x1814f8735: imul r8, rdx
    r8 = t100;

    // 0x1814f8739: mov rcx, r8
    rcx = v5856;

    // 0x1814f873c: shr rcx, 0x3c
    rcx = t101;

    // 0x1814f8740: mov rdi, r8
    rdi = v5856;

    // 0x1814f8743: shr rdi, 0x20
    rdi = t102;

    // 0x1814f8747: shr rdi, cl
    rdi = t103;

    // 0x1814f874a: xor rdi, r8
    rdi = t104;

    // 0x1814f874d: imul rdi, rdx
    rdi = t105;

    // 0x1814f8751: xor rdi, rsi
    rdi = t106;

    // 0x1814f8754: sub rdi, rax
    rdi = v5896;

    // 0x1814f8757: sub rdi, r15
    rdi = v5903;

    // 0x1814f875a: sub rdi, r13
    rdi = v5911;

    // 0x1814f8767: add rcx, rdi
    rcx = t107;

    // 0x1814f876e: sub r9, r13
    r9 = v5775;

    // 0x1814f8771: sub r9, rcx
    r9 = v5941;

    // 0x1814f877e: add rdx, r9
    rdx = t108;

    // 0x1814f8781: add rax, qword ptr [rbp - 0xa0]
    rax = v3688;

    // 0x1814f8788: add rax, r15
    rax = v5967;

    // 0x1814f878b: add rax, r13
    rax = v5975;

    // 0x1814f878e: add rax, rcx
    rax = v5983;

    // 0x1814f87a5: mov rdi, r14
    rdi = v5797;

    // 0x1814f87b4: add rcx, rdx
    rcx = v6001;

    // 0x1814f87df: mov rax, qword ptr [rbp - 0x48]
    rax = v3714;

    // 0x1814f87e3: imul r14, rax
    r14 = t109;

    // 0x1814f87e7: lea rcx, [r15 + rax]
    rcx = t110;

    // 0x1814f87eb: mov r13, qword ptr [rbp - 0x68]
    r13 = v3579;

    // 0x1814f87f3: add r14, r15
    r14 = t111;

    // 0x1814f87f6: sub r14, r13
    r14 = v6100;

    // 0x1814f8802: sub rcx, rbx
    rcx = v6092;

    // 0x1814f8805: mov rsi, rcx
    rsi = v6122;

    // 0x1814f8815: mov r8, r9
    r8 = v6136;

    // 0x1814f8818: or r8, rax
    r8 = v6138;

    // 0x1814f881e: add r8, r9
    r8 = v6149;

    // 0x1814f8828: add r9, rax
    r9 = v6138;

    // 0x1814f884d: add r8, r15
    r8 = v6076;

    // 0x1814f8850: sub r8, r13
    r8 = v6230;

    // 0x1814f8853: add r8, r11
    r8 = v6238;

    // 0x1814f8856: sub r8, r14
    r8 = v6246;

    // 0x1814f8859: sub r8, rsi
    r8 = v6254;

    // 0x1814f8867: mov r9, r11
    r9 = v6274;

    // 0x1814f886a: or r9, rax
    r9 = v6138;

    // 0x1814f886d: add rax, r11
    rax = v6138;

    // 0x1814f8873: add r9, r11
    r9 = v6293;

    // 0x1814f8891: add r9, r15
    r9 = v6076;

    // 0x1814f8894: sub r9, r13
    r9 = v6357;

    // 0x1814f889b: add r9, r12
    r9 = v6365;

    // 0x1814f889e: sub r9, r14
    r9 = v6380;

    // 0x1814f88a1: add rdx, rbx
    rdx = v6067;

    // 0x1814f88a4: sub r9, rsi
    r9 = v6388;

    // 0x1814f88a7: sub rcx, rsi
    rcx = v6122;

    // 0x1814f88aa: add rdx, rsi
    rdx = v6396;

    // 0x1814f88ad: sub r9, r8
    r9 = v6404;

    // 0x1814f88b0: sub rcx, r8
    rcx = v6412;

    // 0x1814f88b3: add rdx, r8
    rdx = v6420;

    // 0x1814f88bb: sub rcx, r9
    rcx = v6436;

    // 0x1814f88be: add rdx, r9
    rdx = v6444;

    // 0x1814f88ce: mov r10, qword ptr [rbp - 0x28]
    r10 = v6011;

    // 0x1814f88d2: or r10, qword ptr [rbp - 0x10]
    r10 = v5825;

    // 0x1814f88da: add rax, rcx
    rax = v6474;

    // 0x1814f88dd: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2792;

    // 0x1814f88e1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6046;

    // 0x1814f88f6: mov r8, qword ptr [rbp - 0x38]
    r8 = v2833;

    // 0x1814f8924: mov rax, qword ptr [rbp - 0xe0]
    rax = v3779;

    // 0x1814f892b: xor rcx, rax
    rcx = t112;

    // 0x1814f892e: xor rdx, rax
    rdx = t113;

    // 0x1814f894c: mov r11, qword ptr [rbp - 0x50]
    r11 = v3727;

    // 0x1814f8950: imul rdi, r11
    rdi = t114;

    // 0x1814f8954: sub r11, r14
    r11 = t115;

    // 0x1814f8961: lea rsi, [r11 + rax]
    rsi = t116;

    // 0x1814f8965: mov r13, qword ptr [rbp - 0x68]
    r13 = v3579;

    // 0x1814f896d: mov r12, rax
    r12 = v6618;

    // 0x1814f8970: sub rax, rsi
    rax = v6618;

    // 0x1814f8973: mov r15, rax
    r15 = v6630;

    // 0x1814f8979: add rcx, r15
    rcx = t117;

    // 0x1814f897c: add rdx, r15
    rdx = t118;

    // 0x1814f897f: add rax, r11
    rax = t119;

    // 0x1814f8996: add rdi, r12
    rdi = t120;

    // 0x1814f8999: sub rdi, rsi
    rdi = v6701;

    // 0x1814f899c: mov r11, qword ptr [rbp - 0x58]
    r11 = v5243;

    // 0x1814f89a4: sub rcx, rdi
    rcx = v6648;

    // 0x1814f89a7: sub rdx, rdi
    rdx = v6656;

    // 0x1814f89aa: sub rax, rdi
    rax = v6664;

    // 0x1814f89ad: add rsi, r9
    rsi = v6682;

    // 0x1814f89b0: add rsi, rdi
    rsi = v6747;

    // 0x1814f89b3: mov rbx, qword ptr [rbp - 0x80]
    rbx = v5719;

    // 0x1814f89bb: sub rdx, rcx
    rdx = v6731;

    // 0x1814f89be: sub rax, rcx
    rax = v6739;

    // 0x1814f89c1: add rsi, rcx
    rsi = v6755;

    // 0x1814f89c4: mov r9, qword ptr [rbp - 0x30]
    r9 = v5797;

    // 0x1814f89cc: sub rax, rdx
    rax = v6777;

    // 0x1814f89cf: add rsi, rdx
    rsi = v6785;

    // 0x1814f89da: add rsi, rax
    rsi = v6807;

    // 0x1814f89dd: mov rax, qword ptr [rbp - 0x60]
    rax = v2792;

    // 0x1814f89e5: mov rax, qword ptr [rbp - 0x88]
    rax = v3794;

    // 0x1814f8a14: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3740;

    // 0x1814f8a1b: imul r14, r8
    r14 = t121;

    // 0x1814f8a1f: sub r8, r15
    r8 = t122;

    // 0x1814f8a2c: lea rdx, [r8 + rcx]
    rdx = t123;

    // 0x1814f8a34: sub rcx, rdx
    rcx = v6889;

    // 0x1814f8a37: mov rsi, rcx
    rsi = v6897;

    // 0x1814f8a3d: add r14, rsi
    r14 = v6877;

    // 0x1814f8a44: mov r11, qword ptr [rbp - 0xf0]
    r11 = v2794;

    // 0x1814f8a4b: add r11, rsi
    r11 = v6927;

    // 0x1814f8a4e: sub r11, r14
    r11 = v6929;

    // 0x1814f8a59: mov rax, qword ptr [rbp - 0x40]
    rax = v4068;

    // 0x1814f8a64: or rax, rdi
    rax = v6857;

    // 0x1814f8a6b: lea rdi, [rsi + rax]
    rdi = v6974;

    // 0x1814f8a6f: add rsi, qword ptr [rbp - 0xd8]
    rsi = v4746;

    // 0x1814f8a76: mov rax, qword ptr [rbp - 0xd0]
    rax = v4774;

    // 0x1814f8a81: add rsi, rax
    rsi = v6994;

    // 0x1814f8a84: add rcx, r8
    rcx = t124;

    // 0x1814f8a87: add rdx, r15
    rdx = v6866;

    // 0x1814f8a8a: sub rdi, r14
    rdi = v6992;

    // 0x1814f8a8d: sub rsi, r14
    rsi = v7011;

    // 0x1814f8a90: sub rcx, r14
    rcx = v7019;

    // 0x1814f8a93: add rdx, r14
    rdx = v7027;

    // 0x1814f8a96: sub rdi, r11
    rdi = v7035;

    // 0x1814f8a99: sub rsi, r11
    rsi = v7043;

    // 0x1814f8a9c: sub rcx, r11
    rcx = v7051;

    // 0x1814f8a9f: add rdx, r11
    rdx = v7059;

    // 0x1814f8aa6: mov r8, r9
    r8 = v6793;

    // 0x1814f8aa9: sub rsi, rdi
    rsi = v7075;

    // 0x1814f8aac: sub rcx, rdi
    rcx = v7083;

    // 0x1814f8aaf: add rdx, rdi
    rdx = v7091;

    // 0x1814f8ab7: sub rcx, rsi
    rcx = v7113;

    // 0x1814f8aba: add rdx, rsi
    rdx = v7121;

    // 0x1814f8ace: add rax, rcx
    rax = v7159;

    // 0x1814f8ad1: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2792;

    // 0x1814f8adc: mov r9, rbx
    r9 = v6763;

    // 0x1814f8adf: or r9, r13
    r9 = v6622;

    // 0x1814f8af0: mov rax, qword ptr [rbp - 0x58]
    rax = v5243;

    // 0x1814f8af4: or r9, rax
    r9 = v7199;

    // 0x1814f8b01: add r14, r15
    r14 = v7208;

    // 0x1814f8b08: sub r15, r14
    r15 = v7195;

    // 0x1814f8b15: lea r13, [r15 + rsi]
    r13 = v7230;

    // 0x1814f8b19: mov rax, rbx
    rax = v6763;

    // 0x1814f8b2d: mov rax, r8
    rax = v7103;

    // 0x1814f8b30: or rax, qword ptr [rbp - 0x10]
    rax = v5825;

    // 0x1814f8b34: or r9, rax
    r9 = v7267;

    // 0x1814f8b37: mov rcx, rax
    rcx = v7267;

    // 0x1814f8b3e: or rcx, rax
    rcx = v7283;

    // 0x1814f8b4b: imul rdi, rcx
    rdi = v7292;

    // 0x1814f8b5c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2833;

    // 0x1814f8b6a: mov r10, qword ptr [rbp - 0xb0]
    r10 = v5808;

    // 0x1814f8b74: imul r11, qword ptr [rbp - 0x70]
    r11 = v2807;

    // 0x1814f8b80: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3753;

    // 0x1814f8b87: sub r10, r11
    r10 = t125;

    // 0x1814f8b8e: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4310;

    // 0x1814f8b98: sub rdi, r11
    rdi = t125;

    // 0x1814f8b9b: sub rdi, r10
    rdi = v7374;

    // 0x1814f8b9e: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5747;

    // 0x1814f8ba6: add rdi, r10
    rdi = v7361;

    // 0x1814f8ba9: add r11, rdi
    r11 = v7351;

    // 0x1814f8baf: mov r10, qword ptr [rbp - 0x48]
    r10 = v6484;

    // 0x1814f8bb7: add rdi, r11
    rdi = v7404;

    // 0x1814f8bc1: mov r11, qword ptr [rbp - 0x90]
    r11 = v3293;

    // 0x1814f8bc8: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3766;

    // 0x1814f8bcf: sub rcx, r11
    rcx = v7447;

    // 0x1814f8bd6: add rcx, r11
    rcx = v7445;

    // 0x1814f8beb: add r12, qword ptr [rbp - 0x50]
    r12 = v6682;

    // 0x1814f8bf6: mov r12, rdx
    r12 = v7171;

    // 0x1814f8c19: mov r8, rax
    r8 = v7521;

    // 0x1814f8c20: add r8, rdx
    r8 = v7517;

    // 0x1814f8c2f: add rcx, rax
    rcx = v7541;

    // 0x1814f8c32: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6974;

    // 0x1814f8c36: add rdx, rcx
    rdx = v7559;

    // 0x1814f8c39: add rcx, qword ptr [rbp - 0x88]
    rcx = v3794;

    // 0x1814f8c40: mov r9, qword ptr [rbp - 0x30]
    r9 = v5797;

    // 0x1814f8c48: sub rcx, rdx
    rcx = v7569;

    // 0x1814f8c53: add r8, rdx
    r8 = v7579;

    // 0x1814f8c56: sub rax, rdx
    rax = v7541;

    // 0x1814f8c59: add rax, r11
    rax = v7595;

    // 0x1814f8c5c: add r8, rcx
    r8 = v7591;

    // 0x1814f8c5f: sub rax, rcx
    rax = v7615;

    // 0x1814f8c66: add rax, r8
    rax = v7623;

    // 0x1814f8c71: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5415;

    // 0x1814f8c78: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5314;

    // 0x1814f8c7f: sub rcx, rdx
    rcx = t126;

    // 0x1814f8c8c: add rax, rcx
    rax = t127;

    // 0x1814f8ca3: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6011;

    // 0x1814f8cab: add rcx, rax
    rcx = v7694;

    // 0x1814f8cb6: sub r15, r13
    r15 = v7222;

    // 0x1814f8cc3: add rax, r15
    rax = v7735;

    // 0x1814f8cca: sub r15, rax
    r15 = v7727;

    // 0x1814f8ccd: add rsi, r15
    rsi = v7230;

    // 0x1814f8cd5: sub r15, rsi
    r15 = v7749;

    // 0x1814f8ce2: add rcx, r15
    rcx = v7777;

    // 0x1814f8ce9: add r14, qword ptr [rbp - 0x108]
    r14 = v3662;

    // 0x1814f8cf0: add r14, r13
    r14 = v7791;

    // 0x1814f8cf3: add r14, rax
    r14 = v7799;

    // 0x1814f8cf6: add r14, rsi
    r14 = v7807;

    // 0x1814f8cf9: add r14, rcx
    r14 = v7815;

    // 0x1814f8d14: pop rbp
    rbp = v2057;

    // 0x1803d0153: mov rsp, r12
    rsp = v7511;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6495;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6830;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7163;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7426;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7461;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7492;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7643;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x1802925d0: mov rax, rcx
    rax = v7889;

    // 0x1802925d3: mov r9, rcx
    r9 = v7889;

    // 0x180292896: mov r9, rcx
    r9 = v7889;

    // 0x180292906: mov r11, r9
    r11 = v8237;

    // 0x180390143: pop rax
    rax = v7953;

    // 0x18039025e: pop rbx
    rbx = v7909;

    // 0x18039025f: pop rax
    rax = v8500;

    // 0x1803901b4: pop rax
    rax = v8627;

    // 0x181636e25: mov rax, qword ptr [r12]
    rax = v9054;

    // 0x181068056: mov rbp, rsp
    rbp = v9147;

    // 0x181068060: mov r8, qword ptr [r12 + 0xc0]
    r8 = v8775;

    // 0x181068068: mov r9, qword ptr [r12 + 0x198]
    r9 = v9108;

    // 0x181068090: mov rcx, r10
    rcx = v9177;

    // 0x1810680a0: mov rsi, r10
    rsi = v9177;

    // 0x1810680ac: mov r14, rsi
    r14 = v9214;

    // 0x1810680cc: mov r11, rsi
    r11 = v9272;

    // 0x181068121: mov rdi, rsi
    rdi = v9366;

    // 0x181068124: mov r11, rsi
    r11 = v9366;

    // 0x18106812d: imul rdi, rsi
    rdi = v9372;

    // 0x181068131: mov rbx, rsi
    rbx = v9380;

    // 0x181068163: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v7911;

    // 0x181068179: mov r9, r13
    r9 = v9192;

    // 0x181068182: mov rdx, r14
    rdx = v9231;

    // 0x181068197: mov rsi, r11
    rsi = v9370;

    // 0x18106819d: imul rsi, rbx
    rsi = v9527;

    // 0x1810681c0: mov rsi, r11
    rsi = v9370;

    // 0x1810681c6: imul rsi, rbx
    rsi = v9593;

    // 0x1810681e1: mov rsi, qword ptr [r12]
    rsi = v9087;

    // 0x1810681ec: mov r11, qword ptr [r12 + 8]
    r11 = v7875;

    // 0x1810681f1: mov rsi, qword ptr [r12 + 0x38]
    rsi = v8218;

    // 0x1810681fd: mov rsi, qword ptr [r12 + 0x50]
    rsi = v8611;

    // 0x181068209: mov rsi, qword ptr [r12 + 0x78]
    rsi = v8210;

    // 0x181068215: mov rsi, qword ptr [r12 + 0x80]
    rsi = v8032;

    // 0x181068224: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v7897;

    // 0x181068233: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v7901;

    // 0x181068242: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v8237;

    // 0x181068251: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v8624;

    // 0x181068260: mov rsi, qword ptr [r12 + 0x120]
    rsi = v7917;

    // 0x18106826f: mov rsi, qword ptr [r12 + 0x170]
    rsi = v8788;

    // 0x18106828d: mov rax, r9
    rax = v9813;

    // 0x181068293: mov rsi, rbx
    rsi = v9386;

    // 0x18106829a: imul rax, rbx
    rax = v9817;

    // 0x1810682d0: mov r12, r9
    r12 = v9813;

    // 0x1810682d6: imul r12, rsi
    r12 = v9920;

    // 0x1810682fc: mov rdi, r11
    rdi = v9656;

    // 0x1810682ff: xor rdi, rsi
    rdi = t128;

    // 0x181068302: imul rdi, rsi
    rdi = t129;

    // 0x181068306: mov rcx, rdi
    rcx = v9977;

    // 0x181068309: shr rcx, 0x3c
    rcx = t130;

    // 0x18106830d: mov r8, rdi
    r8 = v9977;

    // 0x181068310: shr r8, 0x20
    r8 = t131;

    // 0x181068314: shr r8, cl
    r8 = t132;

    // 0x18106831a: xor r8, rdi
    r8 = t133;

    // 0x18106831d: imul r8, rsi
    r8 = t134;

    // 0x18106832b: mov rsi, r11
    rsi = v9656;

    // 0x18106832e: xor rsi, rax
    rsi = t135;

    // 0x181068331: imul rsi, rax
    rsi = t136;

    // 0x181068335: mov rcx, rsi
    rcx = v10035;

    // 0x181068338: shr rcx, 0x3c
    rcx = t137;

    // 0x18106833c: mov rdi, rsi
    rdi = v10035;

    // 0x18106833f: shr rdi, 0x20
    rdi = t138;

    // 0x181068343: shr rdi, cl
    rdi = t139;

    // 0x181068346: xor rdi, rsi
    rdi = t140;

    // 0x181068349: imul rdi, rax
    rdi = t141;

    // 0x18106834d: xor rdi, r8
    rdi = t142;

    // 0x18106835a: xor rsi, rdi
    rsi = t143;

    // 0x181068367: mov rax, r11
    rax = v9656;

    // 0x18106836a: xor rax, r15
    rax = t144;

    // 0x18106836d: imul rax, r15
    rax = t145;

    // 0x181068371: mov rcx, rax
    rcx = v10102;

    // 0x181068374: shr rcx, 0x3c
    rcx = t146;

    // 0x181068378: mov rdi, rax
    rdi = v10102;

    // 0x18106837b: shr rdi, 0x20
    rdi = t147;

    // 0x18106837f: shr rdi, cl
    rdi = t148;

    // 0x181068382: xor rdi, rax
    rdi = t149;

    // 0x181068385: imul rdi, r15
    rdi = t150;

    // 0x181068389: xor rdi, r8
    rdi = t151;

    // 0x181068396: xor rcx, rdi
    rcx = t152;

    // 0x1810683a0: imul rdx, qword ptr [rbp - 0x10]
    rdx = v10160;

    // 0x1810683a7: or rcx, rsi
    rcx = t153;

    // 0x1810683aa: sete dil
    rdi = t154;

    // 0x1810683b8: mov rax, r11
    rax = v9656;

    // 0x1810683bb: mov r15, r11
    r15 = v9656;

    // 0x1810683be: xor rax, rsi
    rax = t155;

    // 0x1810683c1: imul rax, rsi
    rax = t156;

    // 0x1810683c5: mov rcx, rax
    rcx = v10201;

    // 0x1810683c8: shr rcx, 0x3c
    rcx = t157;

    // 0x1810683cc: mov r11, rax
    r11 = v10201;

    // 0x1810683cf: shr r11, 0x20
    r11 = t158;

    // 0x1810683d3: shr r11, cl
    r11 = t159;

    // 0x1810683d6: xor r11, rax
    r11 = t160;

    // 0x1810683d9: imul r11, rsi
    r11 = t161;

    // 0x1810683dd: xor r11, r8
    r11 = t162;

    // 0x1810683ed: mov rax, qword ptr [rbp - 0x28]
    rax = v9507;

    // 0x1810683f1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9535;

    // 0x1810683f5: mov rax, qword ptr [rcx + rax]
    rax = v9351;

    // 0x181068400: mov rax, qword ptr [rbp - 0x60]
    rax = v9601;

    // 0x181068404: mov rax, qword ptr [rax + r13]
    rax = v9351;

    // 0x18106840f: mov rax, qword ptr [rbp - 0x58]
    rax = v9838;

    // 0x181068413: mov rax, qword ptr [rax + r14]
    rax = v9351;

    // 0x181068420: sete cl
    rcx = t163;

    // 0x181068423: and ecx, edi
    rcx = t164;

    // 0x181068425: mov rax, qword ptr [rbp - 0x68]
    rax = v9450;

    // 0x181068429: imul rax, rcx
    rax = t165;

    // 0x18106842d: mov r11, rcx
    r11 = v10310;

    // 0x18106843b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v9429;

    // 0x18106843f: sub rcx, rax
    rcx = t166;

    // 0x181068442: add rcx, qword ptr [r12 + rbx]
    rcx = t167;

    // 0x18106844d: mov rdi, qword ptr [rdx + r9]
    rdi = v9351;

    // 0x181068469: mov rax, qword ptr [rbp - 0x18]
    rax = v9488;

    // 0x181068482: imul rcx, qword ptr [rbp - 0x10]
    rcx = v10442;

    // 0x181068498: mov rdx, r15
    rdx = v10192;

    // 0x18106849b: xor rdx, rax
    rdx = t168;

    // 0x18106849e: imul rdx, rax
    rdx = t169;

    // 0x1810684a2: mov rcx, rdx
    rcx = v10476;

    // 0x1810684a5: shr rcx, 0x3c
    rcx = t170;

    // 0x1810684a9: mov rsi, rdx
    rsi = v10476;

    // 0x1810684ac: shr rsi, 0x20
    rsi = t171;

    // 0x1810684b0: shr rsi, cl
    rsi = t172;

    // 0x1810684b3: xor rsi, rdx
    rsi = t173;

    // 0x1810684b6: imul rsi, rax
    rsi = t174;

    // 0x1810684ba: xor rsi, r8
    rsi = t175;

    // 0x1810684bd: mov r9, rsi
    r9 = v10516;

    // 0x1810684d1: mov r10, rdi
    r10 = v10376;

    // 0x1810684d4: mov rax, rdi
    rax = v10376;

    // 0x1810684de: mov rcx, rax
    rcx = v10549;

    // 0x1810684e5: mov rdx, rax
    rdx = v10549;

    // 0x1810684fc: mov r8, r10
    r8 = v10538;

    // 0x181068506: mov rcx, r8
    rcx = v10596;

    // 0x18106850d: mov rax, r8
    rax = v10596;

    // 0x18106852f: mov rdi, r10
    rdi = v10538;

    // 0x181068539: mov rcx, rdi
    rcx = v10658;

    // 0x181068540: mov r8, rdi
    r8 = v10658;

    // 0x181068557: mov rbx, rcx
    rbx = v10689;

    // 0x181068575: mov rdi, rcx
    rdi = v10729;

    // 0x181068589: add rdx, r9
    rdx = t176;

    // 0x18106858c: imul rdx, r11
    rdx = t177;

    // 0x181068590: mov r14, qword ptr [rbp - 0x38]
    r14 = v9171;

    // 0x1810685b2: sub rsi, rdx
    rsi = t178;

    // 0x1810685b5: imul rsi, rcx
    rsi = v10791;

    // 0x1810685b9: mov rcx, rbx
    rcx = v10696;

    // 0x1810685cc: mov r8, r10
    r8 = v10538;

    // 0x1810685dd: mov rcx, r8
    rcx = v10836;

    // 0x1810685e4: mov r9, r8
    r9 = v10836;

    // 0x181068617: mov rdi, rcx
    rdi = v10919;

    // 0x181068628: mov r9, r10
    r9 = v10538;

    // 0x181068632: mov rcx, r9
    rcx = v10936;

    // 0x181068639: mov r10, r9
    r10 = v10936;

    // 0x181068643: mov rcx, rdi
    rcx = v10921;

    // 0x18106865d: add rsi, rdx
    rsi = t179;

    // 0x181068660: mov rax, r10
    rax = v10996;

    // 0x181068663: sub rax, rsi
    rax = t180;

    // 0x181068670: add rdi, rax
    rdi = t181;

    // 0x181068677: add rdi, rsi
    rdi = v11014;

    // 0x181068684: mov rax, r15
    rax = v10192;

    // 0x181068687: xor rax, r8
    rax = t182;

    // 0x18106868a: imul rax, r8
    rax = t183;

    // 0x18106868e: mov rcx, rax
    rcx = v11065;

    // 0x181068691: shr rcx, 0x3c
    rcx = t184;

    // 0x181068695: mov rsi, rax
    rsi = v11065;

    // 0x181068698: shr rsi, 0x20
    rsi = t185;

    // 0x18106869c: shr rsi, cl
    rsi = t186;

    // 0x18106869f: xor rsi, rax
    rsi = t187;

    // 0x1810686ac: mov r10, r15
    r10 = v10192;

    // 0x1810686af: mov r13, r15
    r13 = v10192;

    // 0x1810686b2: xor r10, r9
    r10 = t188;

    // 0x1810686b5: imul r10, r9
    r10 = t189;

    // 0x1810686b9: mov rcx, r10
    rcx = v11114;

    // 0x1810686bc: shr rcx, 0x3c
    rcx = t190;

    // 0x1810686c0: mov rax, r10
    rax = v11114;

    // 0x1810686c3: shr rax, 0x20
    rax = t191;

    // 0x1810686c7: shr rax, cl
    rax = t192;

    // 0x1810686ca: imul rsi, r8
    rsi = t193;

    // 0x1810686ce: xor rax, r10
    rax = t194;

    // 0x1810686d1: imul rax, r9
    rax = t195;

    // 0x1810686d5: xor rsi, rax
    rsi = t196;

    // 0x1810686e2: mov r9, r15
    r9 = v10192;

    // 0x1810686e5: xor r9, r8
    r9 = t197;

    // 0x1810686e8: imul r9, r8
    r9 = t198;

    // 0x1810686ec: mov rcx, r9
    rcx = v11176;

    // 0x1810686ef: shr rcx, 0x3c
    rcx = t199;

    // 0x1810686f3: mov r10, r9
    r10 = v11176;

    // 0x1810686f6: shr r10, 0x20
    r10 = t200;

    // 0x1810686fa: shr r10, cl
    r10 = t201;

    // 0x181068707: xor rcx, rsi
    rcx = t202;

    // 0x18106870a: xor r10, r9
    r10 = t203;

    // 0x18106870d: imul r10, r8
    r10 = t204;

    // 0x181068711: xor r10, rax
    r10 = t205;

    // 0x18106871e: xor rsi, r10
    rsi = t206;

    // 0x181068721: or rsi, rcx
    rsi = t207;

    // 0x18106872e: mov r9, r15
    r9 = v10192;

    // 0x181068731: xor r9, r8
    r9 = t208;

    // 0x181068734: imul r9, r8
    r9 = t209;

    // 0x181068738: mov rcx, r9
    rcx = v11259;

    // 0x18106873b: shr rcx, 0x3c
    rcx = t210;

    // 0x18106873f: mov r10, r9
    r10 = v11259;

    // 0x181068742: shr r10, 0x20
    r10 = t211;

    // 0x181068746: shr r10, cl
    r10 = t212;

    // 0x181068749: xor r10, r9
    r10 = t213;

    // 0x18106874c: imul r10, r8
    r10 = t214;

    // 0x181068750: xor r10, rax
    r10 = t215;

    // 0x18106875d: xor rcx, r10
    rcx = t216;

    // 0x181068763: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9272;

    // 0x181068773: sub r10, rdi
    r10 = t217;

    // 0x18106877e: imul r10, r8
    r10 = v11328;

    // 0x181068784: or rcx, rsi
    rcx = t218;

    // 0x181068787: sete bl
    rbx = t219;

    // 0x18106878a: and edx, ebx
    rdx = t220;

    // 0x18106878c: mov r11, rdx
    r11 = v11370;

    // 0x18106879d: mov r9, r15
    r9 = v10192;

    // 0x1810687a0: xor r9, r8
    r9 = t221;

    // 0x1810687a3: imul r9, r8
    r9 = t222;

    // 0x1810687a7: mov rcx, r9
    rcx = v11401;

    // 0x1810687aa: shr rcx, 0x3c
    rcx = t223;

    // 0x1810687ae: mov rdx, r9
    rdx = v11401;

    // 0x1810687b1: shr rdx, 0x20
    rdx = t224;

    // 0x1810687b5: shr rdx, cl
    rdx = t225;

    // 0x1810687b8: xor rdx, r9
    rdx = t226;

    // 0x1810687bb: imul rdx, r8
    rdx = t227;

    // 0x1810687bf: xor rdx, rax
    rdx = t228;

    // 0x1810687c9: mov rcx, rdx
    rcx = v11441;

    // 0x1810687cc: sub rcx, rdi
    rcx = t229;

    // 0x1810687cf: sub rcx, r10
    rcx = t230;

    // 0x1810687dc: add rdx, rcx
    rdx = t231;

    // 0x1810687df: imul rdx, r11
    rdx = t232;

    // 0x181068803: mov rsi, r14
    rsi = v10763;

    // 0x181068809: mov rbx, rax
    rbx = v11524;

    // 0x181068816: mov r9, r15
    r9 = v10192;

    // 0x181068819: xor r9, r8
    r9 = t233;

    // 0x18106881c: imul r9, r8
    r9 = t234;

    // 0x181068820: mov rcx, r9
    rcx = v11539;

    // 0x181068823: shr rcx, 0x3c
    rcx = t235;

    // 0x181068827: mov r11, r9
    r11 = v11539;

    // 0x18106882a: shr r11, 0x20
    r11 = t236;

    // 0x18106882e: shr r11, cl
    r11 = t237;

    // 0x181068831: xor r11, r9
    r11 = t238;

    // 0x181068834: imul r11, r8
    r11 = t239;

    // 0x181068842: mov r14, r15
    r14 = v10192;

    // 0x181068845: xor r14, r8
    r14 = t240;

    // 0x181068848: imul r14, r8
    r14 = t241;

    // 0x18106884c: mov rcx, r14
    rcx = v11590;

    // 0x18106884f: shr rcx, 0x3c
    rcx = t242;

    // 0x181068853: mov r9, r14
    r9 = v11590;

    // 0x181068856: shr r9, 0x20
    r9 = t243;

    // 0x18106885a: shr r9, cl
    r9 = t244;

    // 0x18106885d: xor r9, r14
    r9 = t245;

    // 0x181068860: imul r9, r8
    r9 = t246;

    // 0x181068864: xor r11, r9
    r11 = t247;

    // 0x181068871: xor r8, r11
    r8 = t248;

    // 0x18106887e: xor r15, r14
    r15 = t249;

    // 0x181068881: imul r15, r14
    r15 = t250;

    // 0x181068885: mov rcx, r15
    rcx = v11655;

    // 0x181068888: shr rcx, 0x3c
    rcx = t251;

    // 0x18106888c: mov r11, r15
    r11 = v11655;

    // 0x18106888f: shr r11, 0x20
    r11 = t252;

    // 0x181068893: shr r11, cl
    r11 = t253;

    // 0x181068896: xor r11, r15
    r11 = t254;

    // 0x181068899: imul r11, r14
    r11 = t255;

    // 0x18106889d: xor r11, r9
    r11 = t256;

    // 0x1810688aa: mov r15, r13
    r15 = v11105;

    // 0x1810688ad: xor r15, r14
    r15 = t257;

    // 0x1810688b0: imul r15, r14
    r15 = t258;

    // 0x1810688b4: mov rcx, r15
    rcx = v11713;

    // 0x1810688b7: shr rcx, 0x3c
    rcx = t259;

    // 0x1810688bb: mov r12, r15
    r12 = v11713;

    // 0x1810688be: shr r12, 0x20
    r12 = t260;

    // 0x1810688c2: shr r12, cl
    r12 = t261;

    // 0x1810688cf: xor rcx, r11
    rcx = t262;

    // 0x1810688d2: or rcx, r8
    rcx = t263;

    // 0x1810688d5: xor r12, r15
    r12 = t264;

    // 0x1810688d8: imul r12, r14
    r12 = t265;

    // 0x1810688dc: xor r12, r9
    r12 = t266;

    // 0x1810688e9: xor r14, r12
    r14 = t267;

    // 0x1810688ec: mov rax, rsi
    rax = v11522;

    // 0x1810688fd: lea r8, [r10 + rdx]
    r8 = t268;

    // 0x181068901: add r8, rdi
    r8 = t269;

    // 0x18106890e: sub r11, r8
    r11 = t270;

    // 0x181068919: imul r11, rax
    r11 = v11819;

    // 0x181068920: or r14, rcx
    r14 = t271;

    // 0x181068923: sete r15b
    r15 = t272;

    // 0x181068931: mov rax, r13
    rax = v11105;

    // 0x181068934: xor rax, r14
    rax = t273;

    // 0x181068937: imul rax, r14
    rax = t274;

    // 0x18106893b: mov rcx, rax
    rcx = v11871;

    // 0x18106893e: shr rcx, 0x3c
    rcx = t275;

    // 0x181068942: mov r12, rax
    r12 = v11871;

    // 0x181068945: shr r12, 0x20
    r12 = t276;

    // 0x181068949: shr r12, cl
    r12 = t277;

    // 0x18106894c: and ebx, r15d
    rbx = t278;

    // 0x18106894f: xor r12, rax
    r12 = t279;

    // 0x181068952: imul r12, r14
    r12 = t280;

    // 0x181068956: xor r12, r9
    r12 = t281;

    // 0x181068959: sub r12, rdi
    r12 = t282;

    // 0x18106895c: sub r12, r10
    r12 = t283;

    // 0x18106895f: sub r12, rdx
    r12 = t284;

    // 0x181068962: sub r12, r11
    r12 = t285;

    // 0x18106896f: add rax, r12
    rax = t286;

    // 0x181068972: add r8, qword ptr [rbp - 0x90]
    r8 = t287;

    // 0x181068979: add r8, r11
    r8 = t288;

    // 0x18106897c: mov r11, rbx
    r11 = v11901;

    // 0x18106897f: imul rax, rbx
    rax = t289;

    // 0x18106898d: add r8, rbx
    r8 = t290;

    // 0x181068990: add r8, rax
    r8 = t291;

    // 0x181068993: mov r9, r8
    r9 = v12000;

    // 0x18106899d: mov rdi, qword ptr [rbp - 0x98]
    rdi = v10901;

    // 0x1810689a8: mov r8, qword ptr [rbp - 0xd0]
    r8 = v10277;

    // 0x1810689af: sub r13, r8
    r13 = t292;

    // 0x1810689b2: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11370;

    // 0x1810689b6: or rcx, qword ptr [rbp - 0x30]
    rcx = t293;

    // 0x1810689ba: mov r10, qword ptr [rbp - 0x20]
    r10 = v11827;

    // 0x1810689be: mov rax, r10
    rax = v12049;

    // 0x1810689c1: or rax, r11
    rax = t294;

    // 0x1810689c4: or rax, rcx
    rax = t295;

    // 0x1810689c7: mov r15, rax
    r15 = v12060;

    // 0x1810689d0: mov al, byte ptr [rbp - 0x50]
    rax = t296;

    // 0x1810689dc: mov rdi, qword ptr [rbp - 0x18]
    rdi = v10422;

    // 0x1810689e0: mov r14, qword ptr [rbp - 0xc0]
    r14 = v10450;

    // 0x1810689e7: mov rsi, qword ptr [r14 + rdi]
    rsi = v9351;

    // 0x1810689fd: or rdx, r15
    rdx = v12067;

    // 0x181068a04: imul r13, rdx
    r13 = t297;

    // 0x181068a08: add r13, r8
    r13 = t298;

    // 0x181068a0b: mov r8, qword ptr [rbp - 0xe0]
    r8 = v9050;

    // 0x181068a19: mov r13, r8
    r13 = v12163;

    // 0x181068a1c: mov r12, qword ptr [rbp - 0xa8]
    r12 = v10310;

    // 0x181068a23: mov rdi, r12
    rdi = v12189;

    // 0x181068a26: mov rax, qword ptr [rbp - 0xe8]
    rax = v9710;

    // 0x181068a2d: imul rdi, rax
    rdi = t299;

    // 0x181068a3b: imul rdx, rdi
    rdx = t300;

    // 0x181068a49: imul r14, rdi
    r14 = t301;

    // 0x181068a4d: add rdx, rax
    rdx = t302;

    // 0x181068a50: mov rdi, r14
    rdi = v12207;

    // 0x181068a53: sub rdi, rax
    rdi = t303;

    // 0x181068a60: mov rax, qword ptr [rbp - 0xf0]
    rax = v9658;

    // 0x181068a6b: add r15, rdi
    r15 = t304;

    // 0x181068a6e: add rdi, rax
    rdi = t305;

    // 0x181068a71: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v10776;

    // 0x181068a78: or rsi, qword ptr [rbp - 0x10]
    rsi = v12253;

    // 0x181068a7c: imul r15, rsi
    r15 = v12237;

    // 0x181068a80: add rdx, r15
    rdx = t306;

    // 0x181068a83: sub rdi, r15
    rdi = t307;

    // 0x181068a86: sub r14, r15
    r14 = t308;

    // 0x181068a89: mov r15, rdi
    r15 = v12274;

    // 0x181068a8c: imul r15, rcx
    r15 = t309;

    // 0x181068a90: add rdx, r15
    rdx = t310;

    // 0x181068a93: sub r14, r15
    r14 = t311;

    // 0x181068a96: sub rdi, r15
    rdi = t312;

    // 0x181068a99: imul r14, r10
    r14 = v12304;

    // 0x181068a9d: add rdx, r14
    rdx = t313;

    // 0x181068aa0: sub rdi, r14
    rdi = t314;

    // 0x181068aa3: imul rdi, r11
    rdi = t315;

    // 0x181068aa7: add rdi, rdx
    rdi = t316;

    // 0x181068ab8: mov r8, qword ptr [rbp - 0x38]
    r8 = v9171;

    // 0x181068acc: xor rdi, qword ptr [rbp - 0x88]
    rdi = t317;

    // 0x181068ad3: mov r14, rdi
    r14 = v12384;

    // 0x181068ad6: imul r14, r12
    r14 = t318;

    // 0x181068ae4: imul rdx, r14
    rdx = t319;

    // 0x181068af2: imul r15, r14
    r15 = t320;

    // 0x181068af6: add rdx, rdi
    rdx = t321;

    // 0x181068af9: sub r15, rdi
    r15 = t322;

    // 0x181068b06: mov rax, qword ptr [rbp - 0xf8]
    rax = v9684;

    // 0x181068b11: add rdi, r15
    rdi = t323;

    // 0x181068b14: add rax, r15
    rax = t324;

    // 0x181068b24: add r14, r15
    r14 = t325;

    // 0x181068b27: imul rdi, rsi
    rdi = v12433;

    // 0x181068b2b: add rdx, rdi
    rdx = t326;

    // 0x181068b2e: sub rax, rdi
    rax = t327;

    // 0x181068b31: sub r14, rdi
    r14 = t328;

    // 0x181068b34: mov rdi, rax
    rdi = v12478;

    // 0x181068b37: imul rdi, rcx
    rdi = t329;

    // 0x181068b3b: sub r14, rdi
    r14 = t330;

    // 0x181068b48: add r15, r14
    r15 = t331;

    // 0x181068b4b: add rdx, rdi
    rdx = t332;

    // 0x181068b4e: sub rax, rdi
    rax = t333;

    // 0x181068b51: imul r15, r10
    r15 = v12510;

    // 0x181068b55: add rdx, r15
    rdx = t334;

    // 0x181068b58: sub rax, r15
    rax = t335;

    // 0x181068b5f: imul rax, r11
    rax = t336;

    // 0x181068b63: add rax, rdx
    rax = t337;

    // 0x181068b97: mov rax, qword ptr [rbp - 0x108]
    rax = v9697;

    // 0x181068ba6: imul rdi, r12
    rdi = t338;

    // 0x181068baa: sub r14, rdi
    r14 = t339;

    // 0x181068bad: imul r14, rsi
    r14 = v12632;

    // 0x181068bb1: mov r9, qword ptr [rbp - 0x128]
    r9 = v9408;

    // 0x181068bbb: sub rax, rdi
    rax = t340;

    // 0x181068bbe: sub rax, r14
    rax = t341;

    // 0x181068bcb: add rax, rdx
    rax = t342;

    // 0x181068bdb: mov r15, qword ptr [rbp - 0x68]
    r15 = v9450;

    // 0x181068bdf: sub r15, rdi
    r15 = t343;

    // 0x181068be2: sub r15, r14
    r15 = t344;

    // 0x181068be5: add rdi, rdx
    rdi = t345;

    // 0x181068be8: add rdi, r14
    rdi = t346;

    // 0x181068beb: imul rcx, rax
    rcx = t347;

    // 0x181068bef: sub r15, rcx
    r15 = t348;

    // 0x181068bf2: sub rax, rcx
    rax = t349;

    // 0x181068bf5: add rdi, rcx
    rdi = t350;

    // 0x181068bf8: imul r15, r10
    r15 = v12728;

    // 0x181068bfc: sub rax, r15
    rax = t351;

    // 0x181068bff: add rdi, r15
    rdi = t352;

    // 0x181068c02: imul rax, r11
    rax = t353;

    // 0x181068c06: add rdi, rax
    rdi = t354;

    // 0x181068c10: mov rax, qword ptr [rbp - 0x120]
    rax = v9723;

    // 0x181068c17: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v10538;

    // 0x181068c1e: sub rax, rcx
    rax = t355;

    // 0x181068c21: mov r11, qword ptr [rbp - 0x50]
    r11 = v12133;

    // 0x181068c25: imul rax, r11
    rax = t356;

    // 0x181068c29: add rax, rcx
    rax = t357;

    // 0x181068c33: mov r8, r13
    r8 = v12187;

    // 0x181068c36: mov r9, qword ptr [rbp - 0x140]
    r9 = v9775;

    // 0x181068c3d: mov rax, r9
    rax = v12834;

    // 0x181068c40: imul rax, r12
    rax = t358;

    // 0x181068c4b: mov r14, r12
    r14 = v12189;

    // 0x181068c4e: imul rbx, r12
    rbx = t359;

    // 0x181068c5c: imul rdi, r12
    rdi = t360;

    // 0x181068c60: mov r13, qword ptr [rbp - 0x78]
    r13 = v9169;

    // 0x181068c64: imul r14, r13
    r14 = t361;

    // 0x181068c72: imul r15, r14
    r15 = t362;

    // 0x181068c76: add r15, r13
    r15 = t363;

    // 0x181068c91: imul r12, r14
    r12 = t364;

    // 0x181068c95: add r13, r12
    r13 = t365;

    // 0x181068c98: imul r13, rsi
    r13 = v12894;

    // 0x181068c9c: add r15, r13
    r15 = t366;

    // 0x181068c9f: sub r12, r13
    r12 = t367;

    // 0x181068ca2: mov r10, qword ptr [rbp - 0x48]
    r10 = v12060;

    // 0x181068ca6: imul r12, r10
    r12 = t368;

    // 0x181068caa: add r12, r15
    r12 = t369;

    // 0x181068cd5: mov r12, qword ptr [rbp - 0x88]
    r12 = v9762;

    // 0x181068cdc: xor r15, r12
    r15 = t370;

    // 0x181068cdf: mov r13, qword ptr [rbp - 0x148]
    r13 = v9736;

    // 0x181068ce6: sub r13, r15
    r13 = t371;

    // 0x181068cf1: or r14, qword ptr [rbp - 0x28]
    r14 = v11984;

    // 0x181068cf5: imul r14, r13
    r14 = t372;

    // 0x181068cf9: add r14, r15
    r14 = t373;

    // 0x181068d03: mov r14, qword ptr [rbp - 0x150]
    r14 = v9749;

    // 0x181068d0a: mov r15, qword ptr [rbp - 0x138]
    r15 = v10262;

    // 0x181068d14: imul r14, r11
    r14 = t374;

    // 0x181068d18: add r14, r15
    r14 = t375;

    // 0x181068d22: mov r14, qword ptr [rbp - 0x68]
    r14 = v9450;

    // 0x181068d26: mov r15, qword ptr [rbp - 0x58]
    r15 = v10319;

    // 0x181068d2a: sub r14, r15
    r14 = t376;

    // 0x181068d2d: add rdx, r15
    rdx = t377;

    // 0x181068d30: mov r15, qword ptr [rbp - 0x130]
    r15 = v10357;

    // 0x181068d37: imul r15, rsi
    r15 = v13088;

    // 0x181068d3b: sub r14, r15
    r14 = t378;

    // 0x181068d3e: add rdx, r15
    rdx = t379;

    // 0x181068d41: imul r14, r10
    r14 = t380;

    // 0x181068d45: add rdx, r14
    rdx = t381;

    // 0x181068d4f: mov rdx, r12
    rdx = v12975;

    // 0x181068d52: mov r14, qword ptr [rbp - 0x60]
    r14 = v10292;

    // 0x181068d56: sub rdx, r14
    rdx = t382;

    // 0x181068d59: imul rdx, r11
    rdx = t383;

    // 0x181068d5d: add rdx, r14
    rdx = t384;

    // 0x181068d67: mov r12, r8
    r12 = v12832;

    // 0x181068d74: imul rdx, rax
    rdx = t385;

    // 0x181068d78: add rdx, r9
    rdx = t386;

    // 0x181068d93: imul r14, rax
    r14 = t387;

    // 0x181068d97: add r11, r14
    r11 = t388;

    // 0x181068d9a: imul r11, rsi
    r11 = v13196;

    // 0x181068d9e: add rdx, r11
    rdx = t389;

    // 0x181068da1: sub r14, r11
    r14 = t390;

    // 0x181068da4: imul r14, r10
    r14 = t391;

    // 0x181068da8: add r14, rdx
    r14 = t392;

    // 0x181068db2: mov r11, qword ptr [rbp - 0x90]
    r11 = v9643;

    // 0x181068db9: mov r9, qword ptr [rbp - 0x110]
    r9 = v10516;

    // 0x181068dc0: lea rax, [r11 + r9]
    rax = t393;

    // 0x181068dc4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v12102;

    // 0x181068dc8: sub rcx, rax
    rcx = t394;

    // 0x181068dd5: add rdx, rcx
    rdx = t395;

    // 0x181068dd8: imul rdx, rsi
    rdx = v13265;

    // 0x181068ddc: mov r14, rsi
    r14 = v12255;

    // 0x181068ddf: add r9, rdx
    r9 = t396;

    // 0x181068de2: mov r10, r9
    r10 = v13279;

    // 0x181068def: sub r9, r10
    r9 = t397;

    // 0x181068df2: add rdx, rax
    rdx = t398;

    // 0x181068df5: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11336;

    // 0x181068df9: imul r9, rcx
    r9 = v13291;

    // 0x181068dfd: add rdx, r9
    rdx = t399;

    // 0x181068e0a: sub rax, rdx
    rax = t400;

    // 0x181068e17: add r9, rdx
    r9 = t401;

    // 0x181068e1a: mov r10, qword ptr [rbp - 0x40]
    r10 = v11370;

    // 0x181068e1e: imul rax, r10
    rax = t402;

    // 0x181068e22: add r9, rax
    r9 = t403;

    // 0x181068e3a: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v11441;

    // 0x181068e41: add rdx, r11
    rdx = t404;

    // 0x181068e44: mov r9, r11
    r9 = v13247;

    // 0x181068e47: sub rdx, rax
    rdx = t405;

    // 0x181068e4a: mov rsi, rdx
    rsi = v13387;

    // 0x181068e57: add rdx, rsi
    rdx = t406;

    // 0x181068e67: imul rdx, r10
    rdx = t407;

    // 0x181068e6b: add rsi, rdx
    rsi = t408;

    // 0x181068e8b: mov r11, qword ptr [rbp - 0x158]
    r11 = v9671;

    // 0x181068e92: mov rsi, r9
    rsi = v13385;

    // 0x181068ea5: add rdx, rax
    rdx = v13468;

    // 0x181068eb9: add rax, rdi
    rax = t409;

    // 0x181068ebc: imul rax, r14
    rax = v13497;

    // 0x181068ec0: sub rdi, rax
    rdi = t410;

    // 0x181068ecd: add rdx, rdi
    rdx = t411;

    // 0x181068ed0: imul rdx, rcx
    rdx = v13519;

    // 0x181068ed4: sub rdi, rdx
    rdi = t412;

    // 0x181068ee1: add rsi, rdi
    rsi = t413;

    // 0x181068ee4: imul rsi, r10
    rsi = t414;

    // 0x181068ee8: sub rdi, rsi
    rdi = t415;

    // 0x181068ef5: add r9, rdi
    r9 = t416;

    // 0x181068ef8: imul r9, qword ptr [rbp - 0x20]
    r9 = v13563;

    // 0x181068efd: sub rdi, r9
    rdi = t417;

    // 0x181068f0a: add r10, rdi
    r10 = t418;

    // 0x181068f0d: imul r10, qword ptr [rbp - 0x28]
    r10 = t419;

    // 0x181068f12: add rbx, r11
    rbx = t420;

    // 0x181068f15: add rbx, rax
    rbx = t421;

    // 0x181068f18: add rbx, rdx
    rbx = t422;

    // 0x181068f1b: add rbx, rsi
    rbx = t423;

    // 0x181068f1e: add rbx, r9
    rbx = t424;

    // 0x181068f21: add rbx, r10
    rbx = t425;

    // 0x181068f24: add rbx, qword ptr [rbp - 0xc8]
    rbx = t426;

    // 0x181068f35: add rax, rbx
    rax = t427;

    // 0x181068f3f: pop rbp
    rbp = v7931;

    // 0x1803e9374: mov rsp, r12
    rsp = v13168;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v12155;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12344;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12569;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12776;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8255;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7897;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v12813;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13014;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v13049;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v13114;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v13149;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7921;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13228;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7931;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7957;

    // 0x18019740c: mov rsi, r9
    rsi = v13717;

    // 0x18019740f: mov ebx, ecx
    rbx = t428;

    // 0x18019741b: imul r9, rax
    r9 = t429;

    // 0x18019741f: mov r13, r9
    r13 = v13866;

    // 0x180197422: shr r13, 0x20
    r13 = t430;

    // 0x180197426: mov rcx, r9
    rcx = v13866;

    // 0x180197429: shr rcx, 0x3c
    rcx = t431;

    // 0x18019742d: shr r13, cl
    r13 = t432;

    // 0x180197430: mov rdi, rdx
    rdi = v13705;

    // 0x180197433: xor r13, r9
    r13 = t433;

    // 0x180197436: imul r13, rax
    r13 = t434;

    // 0x18019743a: xor r13, rsi
    r13 = t435;

    // 0x180197447: imul rax, r13
    rax = t436;

    // 0x180197455: xor r9, rsi
    r9 = t437;

    // 0x180197458: xor r9, rax
    r9 = t438;

    // 0x18019745b: imul ecx, r13d, 0xe5d38c97
    rcx = t439;

    // 0x180197462: xor ecx, 0xd09128d4
    rcx = t440;

    // 0x180197472: imul rax, r13
    rax = t441;

    // 0x18019747d: sub r10, rax
    r10 = t442;

    // 0x180197480: lea r15, [rsp + 0x20]
    r15 = 0x7fff001fedb0;

    // 0x180197485: mov rdx, r8
    rdx = v13695;

    // 0x180197488: mov r8, r15
    r8 = v13966;

    // 0x18019748b: call r10
    rsp = 0x7fff001fed88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t443;
    *(uint8_t*)0x7fff001fee4e = t444;
    *(uint8_t*)0x7fff001fee4d = t445;
    *(uint8_t*)0x7fff001fee4c = t446;
    *(uint8_t*)0x7fff001fee4b = t447;
    *(uint8_t*)0x7fff001fee4a = t448;
    *(uint8_t*)0x7fff001fee49 = t449;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t450;
    *(uint8_t*)0x7fff001fee7e = t451;
    *(uint8_t*)0x7fff001fee7d = t452;
    *(uint8_t*)0x7fff001fee7c = t453;
    *(uint8_t*)0x7fff001fee7b = t454;
    *(uint8_t*)0x7fff001fee7a = t455;
    *(uint8_t*)0x7fff001fee79 = t456;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t457;
    *(uint8_t*)0x7fff001fee26 = t458;
    *(uint8_t*)0x7fff001fee25 = t459;
    *(uint8_t*)0x7fff001fee24 = t460;
    *(uint8_t*)0x7fff001fee23 = t461;
    *(uint8_t*)0x7fff001fee22 = t462;
    *(uint8_t*)0x7fff001fee21 = t463;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t464;
    *(uint8_t*)0x7fff001feebe = t465;
    *(uint8_t*)0x7fff001feebd = t466;
    *(uint8_t*)0x7fff001feebc = t467;
    *(uint8_t*)0x7fff001feebb = t468;
    *(uint8_t*)0x7fff001feeba = t469;
    *(uint8_t*)0x7fff001feeb9 = t470;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t471;
    *(uint8_t*)0x7fff001feec6 = t472;
    *(uint8_t*)0x7fff001feec5 = t473;
    *(uint8_t*)0x7fff001feec4 = t474;
    *(uint8_t*)0x7fff001feec3 = t475;
    *(uint8_t*)0x7fff001feec2 = t476;
    *(uint8_t*)0x7fff001feec1 = t477;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t478;
    *(uint8_t*)0x7fff001feee6 = t479;
    *(uint8_t*)0x7fff001feee5 = t480;
    *(uint8_t*)0x7fff001feee4 = t481;
    *(uint8_t*)0x7fff001feee3 = t482;
    *(uint8_t*)0x7fff001feee2 = t483;
    *(uint8_t*)0x7fff001feee1 = t484;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t485;
    *(uint8_t*)0x7fff001feefe = t486;
    *(uint8_t*)0x7fff001feefd = t487;
    *(uint8_t*)0x7fff001feefc = t488;
    *(uint8_t*)0x7fff001feefb = t489;
    *(uint8_t*)0x7fff001feefa = t490;
    *(uint8_t*)0x7fff001feef9 = t491;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t492;
    *(uint8_t*)0x7fff001fef0e = t493;
    *(uint8_t*)0x7fff001fef0d = t494;
    *(uint8_t*)0x7fff001fef0c = t495;
    *(uint8_t*)0x7fff001fef0b = t496;
    *(uint8_t*)0x7fff001fef0a = t497;
    *(uint8_t*)0x7fff001fef09 = t498;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t499;
    *(uint8_t*)0x7fff001fef36 = t500;
    *(uint8_t*)0x7fff001fef35 = t501;
    *(uint8_t*)0x7fff001fef34 = t502;
    *(uint8_t*)0x7fff001fef33 = t503;
    *(uint8_t*)0x7fff001fef32 = t504;
    *(uint8_t*)0x7fff001fef31 = t505;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t506;
    *(uint8_t*)0x7fff001fef66 = t507;
    *(uint8_t*)0x7fff001fef65 = t508;
    *(uint8_t*)0x7fff001fef64 = t509;
    *(uint8_t*)0x7fff001fef63 = t510;
    *(uint8_t*)0x7fff001fef62 = t511;
    *(uint8_t*)0x7fff001fef61 = t512;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t513;
    *(uint8_t*)0x7fff001fef7e = t514;
    *(uint8_t*)0x7fff001fef7d = t515;
    *(uint8_t*)0x7fff001fef7c = t516;
    *(uint8_t*)0x7fff001fef7b = t517;
    *(uint8_t*)0x7fff001fef7a = t518;
    *(uint8_t*)0x7fff001fef79 = t519;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t520;
    *(uint8_t*)0x7fff001fefbe = t521;
    *(uint8_t*)0x7fff001fefbd = t522;
    *(uint8_t*)0x7fff001fefbc = t523;
    *(uint8_t*)0x7fff001fefbb = t524;
    *(uint8_t*)0x7fff001fefba = t525;
    *(uint8_t*)0x7fff001fefb9 = t526;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803efd04: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181485490: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1814854a1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1814f7d37: push rbp
    *(uint8_t*)0x7fff001fee37 = t520;
    *(uint8_t*)0x7fff001fee36 = t521;
    *(uint8_t*)0x7fff001fee35 = t522;
    *(uint8_t*)0x7fff001fee34 = t523;
    *(uint8_t*)0x7fff001fee33 = t524;
    *(uint8_t*)0x7fff001fee32 = t525;
    *(uint8_t*)0x7fff001fee31 = t526;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1814f7d4d: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t527;
    *(uint8_t*)0x7fff001fed46 = t528;
    *(uint8_t*)0x7fff001fed45 = t529;
    *(uint8_t*)0x7fff001fed44 = t530;
    *(uint8_t*)0x7fff001fed43 = t531;
    *(uint8_t*)0x7fff001fed42 = t532;
    *(uint8_t*)0x7fff001fed41 = t533;
    *(uint64_t*)0x7fff001fed40 = v2794;

    // 0x1814f7d5c: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v2807;

    // 0x1814f7d68: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v2820;

    // 0x1814f7d84: cmp r8, rax
    *(bytes<0>*)<sym> = 0x951f5f33f5a4e716;

    // 0x1814f7d87: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2833;

    // 0x1814f7d8f: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2863;

    // 0x1814f7e53: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t534;
    *(uint8_t*)0x7fff001fee0e = t535;
    *(uint8_t*)0x7fff001fee0d = t536;
    *(uint8_t*)0x7fff001fee0c = t537;
    *(uint8_t*)0x7fff001fee0b = t538;
    *(uint8_t*)0x7fff001fee0a = t539;
    *(uint8_t*)0x7fff001fee09 = t540;
    *(uint64_t*)0x7fff001fee08 = v2926;

    // 0x1814f7e7c: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t541;
    *(uint8_t*)0x7fff001fee1e = t542;
    *(uint8_t*)0x7fff001fee1d = t543;
    *(uint8_t*)0x7fff001fee1c = t544;
    *(uint8_t*)0x7fff001fee1b = t545;
    *(uint8_t*)0x7fff001fee1a = t546;
    *(uint8_t*)0x7fff001fee19 = t547;
    *(uint64_t*)0x7fff001fee18 = v3042;

    // 0x1814f7ee6: and ecx, ebx
    *(bytes<0>*)<sym> = t548;

    // 0x1814f7ee8: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t549;
    *(uint8_t*)0x7fff001fee06 = t550;
    *(uint8_t*)0x7fff001fee05 = t551;
    *(uint8_t*)0x7fff001fee04 = t552;
    *(uint8_t*)0x7fff001fee03 = t553;
    *(uint8_t*)0x7fff001fee02 = t554;
    *(uint8_t*)0x7fff001fee01 = t555;
    *(uint64_t*)0x7fff001fee00 = v3257;

    // 0x1814f7f70: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v3293;

    // 0x1814f7fee: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x64c5dcc73dd04c24;

    // 0x1814f7ffe: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3579;

    // 0x1814f803f: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x1814f8047: mov qword ptr [rbp - 0x108], rsi
    *(uint64_t*)0x7fff001fed28 = v3662;

    // 0x1814f8054: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3688;

    // 0x1814f805f: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t556;
    *(uint8_t*)0x7fff001fed7e = t557;
    *(uint8_t*)0x7fff001fed7d = t558;
    *(uint8_t*)0x7fff001fed7c = t559;
    *(uint8_t*)0x7fff001fed7b = t560;
    *(uint8_t*)0x7fff001fed7a = t561;
    *(uint8_t*)0x7fff001fed79 = t562;
    *(uint64_t*)0x7fff001fed78 = v3701;

    // 0x1814f806a: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t563;
    *(uint8_t*)0x7fff001fedee = t564;
    *(uint8_t*)0x7fff001feded = t565;
    *(uint8_t*)0x7fff001fedec = t566;
    *(uint8_t*)0x7fff001fedeb = t567;
    *(uint8_t*)0x7fff001fedea = t568;
    *(uint8_t*)0x7fff001fede9 = t569;
    *(uint64_t*)0x7fff001fede8 = v3714;

    // 0x1814f8072: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t570;
    *(uint8_t*)0x7fff001fede6 = t571;
    *(uint8_t*)0x7fff001fede5 = t572;
    *(uint8_t*)0x7fff001fede4 = t573;
    *(uint8_t*)0x7fff001fede3 = t574;
    *(uint8_t*)0x7fff001fede2 = t575;
    *(uint8_t*)0x7fff001fede1 = t576;
    *(uint64_t*)0x7fff001fede0 = v3727;

    // 0x1814f807d: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t577;
    *(uint8_t*)0x7fff001fed4e = t578;
    *(uint8_t*)0x7fff001fed4d = t579;
    *(uint8_t*)0x7fff001fed4c = t580;
    *(uint8_t*)0x7fff001fed4b = t581;
    *(uint8_t*)0x7fff001fed4a = t582;
    *(uint8_t*)0x7fff001fed49 = t583;
    *(uint64_t*)0x7fff001fed48 = v3740;

    // 0x1814f808b: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t584;
    *(uint8_t*)0x7fff001fed3e = t585;
    *(uint8_t*)0x7fff001fed3d = t586;
    *(uint8_t*)0x7fff001fed3c = t587;
    *(uint8_t*)0x7fff001fed3b = t588;
    *(uint8_t*)0x7fff001fed3a = t589;
    *(uint8_t*)0x7fff001fed39 = t590;
    *(uint64_t*)0x7fff001fed38 = v3753;

    // 0x1814f8099: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t591;
    *(uint8_t*)0x7fff001fed36 = t592;
    *(uint8_t*)0x7fff001fed35 = t593;
    *(uint8_t*)0x7fff001fed34 = t594;
    *(uint8_t*)0x7fff001fed33 = t595;
    *(uint8_t*)0x7fff001fed32 = t596;
    *(uint8_t*)0x7fff001fed31 = t597;
    *(uint64_t*)0x7fff001fed30 = v3766;

    // 0x1814f80a7: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t598;
    *(uint8_t*)0x7fff001fed56 = t599;
    *(uint8_t*)0x7fff001fed55 = t600;
    *(uint8_t*)0x7fff001fed54 = t601;
    *(uint8_t*)0x7fff001fed53 = t602;
    *(uint8_t*)0x7fff001fed52 = t603;
    *(uint8_t*)0x7fff001fed51 = t604;
    *(uint64_t*)0x7fff001fed50 = v3779;

    // 0x1814f81ac: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4068;

    // 0x1814f81c9: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1814f81dd: cmp rsi, rax
    *(bytes<0>*)<sym> = v4144;

    // 0x1814f8221: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v4265;

    // 0x1814f8228: movzx r13d, bl
    *(bytes<0>*)<sym> = t605;
    *(bytes<0>*)<sym> = t606;

    // 0x1814f823f: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v4310;

    // 0x1814f8260: cmp r9, rax
    *(bytes<0>*)<sym> = v4344;

    // 0x1814f8369: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v3794;

    // 0x1814f8385: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814f839a: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v4746;

    // 0x1814f83a1: cmp rax, r15
    *(bytes<0>*)<sym> = v4746;

    // 0x1814f83ab: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4774;

    // 0x1814f83d3: movzx edx, r13b
    *(bytes<0>*)<sym> = t607;
    *(bytes<0>*)<sym> = t608;

    // 0x1814f851f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5225718a071cc63d;

    // 0x1814f8533: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5243;

    // 0x1814f8566: mov qword ptr [rbp - 0xc8], r11
    *(uint64_t*)0x7fff001fed68 = v5314;

    // 0x1814f85bb: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t609;
    *(uint8_t*)0x7fff001fed76 = t610;
    *(uint8_t*)0x7fff001fed75 = t611;
    *(uint8_t*)0x7fff001fed74 = t612;
    *(uint8_t*)0x7fff001fed73 = t613;
    *(uint8_t*)0x7fff001fed72 = t614;
    *(uint8_t*)0x7fff001fed71 = t615;
    *(uint64_t*)0x7fff001fed70 = v5415;

    // 0x1814f86ca: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v5719;

    // 0x1814f86e0: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v5747;

    // 0x1814f870c: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v5808;

    // 0x1814f8721: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5825;

    // 0x1814f87a8: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v5797;

    // 0x1814f87ac: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6011;

    // 0x1814f87b7: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6046;

    // 0x1814f882e: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814f8835: cmp r9, r8
    *(bytes<0>*)<sym> = v6173;

    // 0x1814f8880: cmp r11, rax
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x1814f8887: cmp rax, r9
    *(bytes<0>*)<sym> = v6285;

    // 0x1814f88e5: mov qword ptr [rdx], rcx
    *(uint64_t*)0x7fff001fee40 = v6505;

    // 0x1814f88e8: mov qword ptr [rdx + 0x38], rax
    *(uint64_t*)0x7fff001fee78 = v6495;

    // 0x1814f8992: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v6682;

    // 0x1814f89d6: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v6484;

    // 0x1814f89e1: mov qword ptr [rax + 0x78], rsi
    *(uint64_t*)0x7fff001feeb8 = v6830;

    // 0x1814f8a55: cmp rdi, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814f8a67: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6974;

    // 0x1814f8ad5: mov qword ptr [rdx + 0x80], rax
    *(uint64_t*)0x7fff001feec0 = v7163;

    // 0x1814f8b79: mov qword ptr [rdx + 0xc0], r11
    *(uint64_t*)0x7fff001fef00 = v7336;

    // 0x1814f8bba: mov qword ptr [rdx + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t616;
    *(uint8_t*)0x7fff001fef0e = t617;
    *(uint8_t*)0x7fff001fef0d = t618;
    *(uint8_t*)0x7fff001fef0c = t619;
    *(uint8_t*)0x7fff001fef0b = t620;
    *(uint8_t*)0x7fff001fef0a = t621;
    *(uint8_t*)0x7fff001fef09 = t622;
    *(uint64_t*)0x7fff001fef08 = v7426;

    // 0x1814f8bd9: mov qword ptr [rdx + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v7461;

    // 0x1814f8bef: mov qword ptr [rdx + 0xf8], r12
    *(uint64_t*)0x7fff001fef38 = v7492;

    // 0x1814f8c69: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v7643;

    // 0x1814f8cae: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7708;

    // 0x1802925f3: cmp r8, 0xf
    *(bytes<0>*)<sym> = 0xf5;

    // 0x180292684: cmp r8, 0x20
    *(bytes<0>*)<sym> = 0xe4;

    // 0x180292696: cmp dword ptr [rip + 0x7797b], 3
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x180292880: cmp r8, qword ptr [rip + 0x77799]
    *(bytes<0>*)<sym> = 0xfffffffffff80104;

    // 0x1802928aa: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0x74;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint8_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint128_t*)0x7fff001ff0b0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint8_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint128_t*)0x7fff001ff0c0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint8_t*)0x7fff001ff0d8 = 0x0;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint128_t*)0x7fff001ff0d0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint8_t*)0x7fff001ff0e8 = 0x0;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint128_t*)0x7fff001ff0e0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint8_t*)0x7fff001ff0f8 = 0x0;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint128_t*)0x7fff001ff0f0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint8_t*)0x7fff001ff108 = 0x0;
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint128_t*)0x7fff001ff100 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint8_t*)0x7fff001ff118 = 0x0;
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint128_t*)0x7fff001ff110 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint8_t*)0x7fff001ff128 = 0x0;
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint128_t*)0x7fff001ff120 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = 0xfffffffffffffff4;

    // 0x18029291b: movdqu xmmword ptr [rcx + r9 - 0x80], xmm0
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint8_t*)0x7fff001ff138 = 0x0;
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint128_t*)0x7fff001ff130 = 0x0;

    // 0x180292922: movdqu xmmword ptr [rcx + r9 - 0x70], xmm0
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint8_t*)0x7fff001ff148 = 0x0;
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint128_t*)0x7fff001ff140 = 0x0;

    // 0x180292929: movdqu xmmword ptr [rcx + r9 - 0x60], xmm0
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint8_t*)0x7fff001ff158 = 0x0;
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint128_t*)0x7fff001ff150 = 0x0;

    // 0x180292930: movdqu xmmword ptr [rcx + r9 - 0x50], xmm0
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint8_t*)0x7fff001ff168 = 0x0;
    *(uint8_t*)0x7fff001ff167 = 0x0;
    *(uint8_t*)0x7fff001ff166 = 0x0;
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint128_t*)0x7fff001ff160 = 0x0;

    // 0x180292937: movdqu xmmword ptr [rcx + r9 - 0x40], xmm0
    *(uint8_t*)0x7fff001ff17f = 0x0;
    *(uint8_t*)0x7fff001ff17e = 0x0;
    *(uint8_t*)0x7fff001ff17d = 0x0;
    *(uint8_t*)0x7fff001ff17c = 0x0;
    *(uint8_t*)0x7fff001ff17b = 0x0;
    *(uint8_t*)0x7fff001ff17a = 0x0;
    *(uint8_t*)0x7fff001ff179 = 0x0;
    *(uint8_t*)0x7fff001ff178 = 0x0;
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint128_t*)0x7fff001ff170 = 0x0;

    // 0x18029293e: movdqu xmmword ptr [rcx + r9 - 0x30], xmm0
    *(uint8_t*)0x7fff001ff18f = 0x0;
    *(uint8_t*)0x7fff001ff18e = 0x0;
    *(uint8_t*)0x7fff001ff18d = 0x0;
    *(uint8_t*)0x7fff001ff18c = 0x0;
    *(uint8_t*)0x7fff001ff18b = 0x0;
    *(uint8_t*)0x7fff001ff18a = 0x0;
    *(uint8_t*)0x7fff001ff189 = 0x0;
    *(uint8_t*)0x7fff001ff188 = 0x0;
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x0;
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint128_t*)0x7fff001ff180 = 0x0;

    // 0x180292945: movdqu xmmword ptr [rcx + r9 - 0x20], xmm0
    *(uint8_t*)0x7fff001ff193 = 0x0;
    *(uint8_t*)0x7fff001ff192 = 0x0;
    *(uint8_t*)0x7fff001ff191 = 0x0;
    *(uint128_t*)0x7fff001ff190 = 0x0;

    // 0x18029294c: movdqu xmmword ptr [rcx + r8 - 0x10], xmm0
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint8_t*)0x7fff001ff1a0 = 0x0;
    *(uint8_t*)0x7fff001ff19f = 0x0;
    *(uint8_t*)0x7fff001ff19e = 0x0;
    *(uint8_t*)0x7fff001ff19d = 0x0;
    *(uint8_t*)0x7fff001ff19c = 0x0;
    *(uint8_t*)0x7fff001ff19b = 0x0;
    *(uint8_t*)0x7fff001ff19a = 0x0;
    *(uint8_t*)0x7fff001ff199 = 0x0;
    *(uint8_t*)0x7fff001ff198 = 0x0;
    *(uint8_t*)0x7fff001ff197 = 0x0;
    *(uint8_t*)0x7fff001ff196 = 0x0;
    *(uint8_t*)0x7fff001ff195 = 0x0;
    *(uint128_t*)0x7fff001ff194 = 0x0;

    // 0x180292953: movdqu xmmword ptr [rax], xmm0
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint8_t*)0x7fff001ff0a8 = 0x0;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint128_t*)0x7fff001ff0a0 = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t623;
    *(uint8_t*)0x7fff001fee4e = t624;
    *(uint8_t*)0x7fff001fee4d = t625;
    *(uint8_t*)0x7fff001fee4c = t626;
    *(uint8_t*)0x7fff001fee4b = t627;
    *(uint8_t*)0x7fff001fee4a = t628;
    *(uint8_t*)0x7fff001fee49 = t629;
    *(uint64_t*)0x7fff001fee48 = v7875;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v7953;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8486;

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
    *(uint64_t*)0x7fff001fee78 = v8218;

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
    *(uint8_t*)0x7fff001fee2d = 0x7f;
    *(uint8_t*)0x7fff001fee2c = 0xff;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x1f;
    *(uint8_t*)0x7fff001fee29 = 0xf0;
    *(uint64_t*)0x7fff001fee28 = v8500;

    // 0x180390248: push rbx
    *(uint64_t*)0x7fff001fee20 = v7909;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v8611;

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
    *(uint64_t*)0x7fff001feeb8 = v8210;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v8032;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x80;
    *(uint8_t*)0x7fff001feeca = 0x29;
    *(uint8_t*)0x7fff001feec9 = 0x29;
    *(uint64_t*)0x7fff001feec8 = v8255;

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
    *(uint8_t*)0x7fff001feee7 = t630;
    *(uint8_t*)0x7fff001feee6 = t631;
    *(uint8_t*)0x7fff001feee5 = t632;
    *(uint8_t*)0x7fff001feee4 = t633;
    *(uint8_t*)0x7fff001feee3 = t634;
    *(uint8_t*)0x7fff001feee2 = t635;
    *(uint8_t*)0x7fff001feee1 = t636;
    *(uint64_t*)0x7fff001feee0 = v7897;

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
    *(uint8_t*)0x7fff001feeff = t637;
    *(uint8_t*)0x7fff001feefe = t638;
    *(uint8_t*)0x7fff001feefd = t639;
    *(uint8_t*)0x7fff001feefc = t640;
    *(uint8_t*)0x7fff001feefb = t641;
    *(uint8_t*)0x7fff001feefa = t642;
    *(uint8_t*)0x7fff001feef9 = t643;
    *(uint64_t*)0x7fff001feef8 = v7901;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v8627;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v8775;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v8237;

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
    *(uint64_t*)0x7fff001fef30 = v8624;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v7911;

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
    *(uint8_t*)0x7fff001fef67 = t644;
    *(uint8_t*)0x7fff001fef66 = t645;
    *(uint8_t*)0x7fff001fef65 = t646;
    *(uint8_t*)0x7fff001fef64 = t647;
    *(uint8_t*)0x7fff001fef63 = t648;
    *(uint8_t*)0x7fff001fef62 = t649;
    *(uint8_t*)0x7fff001fef61 = t650;
    *(uint64_t*)0x7fff001fef60 = v7917;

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
    *(uint8_t*)0x7fff001fef7f = t651;
    *(uint8_t*)0x7fff001fef7e = t652;
    *(uint8_t*)0x7fff001fef7d = t653;
    *(uint8_t*)0x7fff001fef7c = t654;
    *(uint8_t*)0x7fff001fef7b = t655;
    *(uint8_t*)0x7fff001fef7a = t656;
    *(uint8_t*)0x7fff001fef79 = t657;
    *(uint64_t*)0x7fff001fef78 = v7921;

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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v8788;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t658;
    *(uint8_t*)0x7fff001fefbe = t659;
    *(uint8_t*)0x7fff001fefbd = t660;
    *(uint8_t*)0x7fff001fefbc = t661;
    *(uint8_t*)0x7fff001fefbb = t662;
    *(uint8_t*)0x7fff001fefba = t663;
    *(uint8_t*)0x7fff001fefb9 = t664;
    *(uint64_t*)0x7fff001fefb8 = v7931;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v7957;

    // 0x1803d017f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9054;

    // 0x181636e36: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9087;

    // 0x181636e47: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9108;

    // 0x181068055: push rbp
    *(uint8_t*)0x7fff001fee37 = t658;
    *(uint8_t*)0x7fff001fee36 = t659;
    *(uint8_t*)0x7fff001fee35 = t660;
    *(uint8_t*)0x7fff001fee34 = t661;
    *(uint8_t*)0x7fff001fee33 = t662;
    *(uint8_t*)0x7fff001fee32 = t663;
    *(uint8_t*)0x7fff001fee31 = t664;
    *(uint64_t*)0x7fff001fee30 = v7931;

    // 0x181068082: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v9169;

    // 0x1810680a7: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x98;

    // 0x1810680c5: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x395cc5aa23c166cc;

    // 0x1810680cf: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v9272;

    // 0x1810680df: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x9632cae4d942c0d0;

    // 0x1810680e6: mov dword ptr [rbp - 0x30], esi
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x1810680f3: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x9632cae4d942c0cf;

    // 0x1810680f6: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0xe4;
    *(uint8_t*)0x7fff001fedfe = 0x61;
    *(uint8_t*)0x7fff001fedfd = 0xa2;
    *(uint8_t*)0x7fff001fedfc = 0xda;
    *(uint8_t*)0x7fff001fedfb = 0xc2;
    *(uint8_t*)0x7fff001fedfa = 0xca;
    *(uint8_t*)0x7fff001fedf9 = 0x3b;
    *(uint64_t*)0x7fff001fedf8 = v9171;

    // 0x181068141: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x97;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0xc7;
    *(uint8_t*)0x7fff001fed1c = 0x8b;
    *(uint8_t*)0x7fff001fed1b = 0x9f;
    *(uint8_t*)0x7fff001fed1a = 0x73;
    *(uint8_t*)0x7fff001fed19 = 0xb1;
    *(uint64_t*)0x7fff001fed18 = v9390;

    // 0x18106814b: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x97;
    *(uint8_t*)0x7fff001fed0e = 0x1;
    *(uint8_t*)0x7fff001fed0d = 0x47;
    *(uint8_t*)0x7fff001fed0c = 0x8a;
    *(uint8_t*)0x7fff001fed0b = 0x9f;
    *(uint8_t*)0x7fff001fed0a = 0x93;
    *(uint8_t*)0x7fff001fed09 = 0xa1;
    *(uint64_t*)0x7fff001fed08 = v9408;

    // 0x18106815f: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0xb6;
    *(uint8_t*)0x7fff001fedb6 = 0x25;
    *(uint8_t*)0x7fff001fedb5 = 0xc2;
    *(uint8_t*)0x7fff001fedb4 = 0x3d;
    *(uint8_t*)0x7fff001fedb3 = 0xf4;
    *(uint8_t*)0x7fff001fedb2 = 0xeb;
    *(uint8_t*)0x7fff001fedb1 = 0x71;
    *(uint64_t*)0x7fff001fedb0 = v9429;

    // 0x18106816e: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0xb6;
    *(uint8_t*)0x7fff001fedce = 0x26;
    *(uint8_t*)0x7fff001fedcd = 0x42;
    *(uint8_t*)0x7fff001fedcc = 0x3c;
    *(uint8_t*)0x7fff001fedcb = 0xf5;
    *(uint8_t*)0x7fff001fedca = 0xb;
    *(uint8_t*)0x7fff001fedc9 = 0x61;
    *(uint64_t*)0x7fff001fedc8 = v9450;

    // 0x18106817f: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x2a8;

    // 0x181068193: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v9507;

    // 0x1810681a1: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v9535;

    // 0x1810681af: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x2b0;

    // 0x1810681ca: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v9601;

    // 0x1810681da: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x1db9e6cf000;

    // 0x1810681e5: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x51;
    *(uint8_t*)0x7fff001feda6 = 0xb1;
    *(uint8_t*)0x7fff001feda5 = 0x40;
    *(uint8_t*)0x7fff001feda4 = 0xa4;
    *(uint8_t*)0x7fff001feda3 = 0x3;
    *(uint8_t*)0x7fff001feda2 = 0xf6;
    *(uint8_t*)0x7fff001feda1 = 0xe7;
    *(uint64_t*)0x7fff001feda0 = v9643;

    // 0x1810681f6: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9658;

    // 0x181068202: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x7f;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xb6;
    *(uint64_t*)0x7fff001fecd8 = v9671;

    // 0x18106820e: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xf1;
    *(uint64_t*)0x7fff001fed38 = v9684;

    // 0x18106821d: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9697;

    // 0x18106822c: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t665;
    *(uint8_t*)0x7fff001fed4e = t666;
    *(uint8_t*)0x7fff001fed4d = t667;
    *(uint8_t*)0x7fff001fed4c = t668;
    *(uint8_t*)0x7fff001fed4b = t669;
    *(uint8_t*)0x7fff001fed4a = t670;
    *(uint8_t*)0x7fff001fed49 = t671;
    *(uint64_t*)0x7fff001fed48 = v9710;

    // 0x18106823b: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t672;
    *(uint8_t*)0x7fff001fed16 = t673;
    *(uint8_t*)0x7fff001fed15 = t674;
    *(uint8_t*)0x7fff001fed14 = t675;
    *(uint8_t*)0x7fff001fed13 = t676;
    *(uint8_t*)0x7fff001fed12 = t677;
    *(uint8_t*)0x7fff001fed11 = t678;
    *(uint64_t*)0x7fff001fed10 = v9723;

    // 0x18106824a: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v9736;

    // 0x181068259: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v9749;

    // 0x181068268: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t679;
    *(uint8_t*)0x7fff001fedae = t680;
    *(uint8_t*)0x7fff001fedad = t681;
    *(uint8_t*)0x7fff001fedac = t682;
    *(uint8_t*)0x7fff001fedab = t683;
    *(uint8_t*)0x7fff001fedaa = t684;
    *(uint8_t*)0x7fff001feda9 = t685;
    *(uint64_t*)0x7fff001feda8 = v9762;

    // 0x181068277: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xf0;
    *(uint64_t*)0x7fff001fecf0 = v9775;

    // 0x18106827e: mov qword ptr [rdi + rax], r15
    *(uint8_t*)0x7fff001fedc7 = 0x5b;
    *(uint8_t*)0x7fff001fedc6 = 0x1a;
    *(uint8_t*)0x7fff001fedc5 = 0xfb;
    *(uint8_t*)0x7fff001fedc4 = 0x1b;
    *(uint8_t*)0x7fff001fedc3 = 0x5e;
    *(uint8_t*)0x7fff001fedc2 = 0x6;
    *(uint8_t*)0x7fff001fedc1 = 0x72;
    *(uint64_t*)0x7fff001fedc0 = v9351;

    // 0x181068296: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v9386;

    // 0x18106829e: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v9838;

    // 0x1810682b6: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x2c0;

    // 0x1810682b9: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v9488;

    // 0x1810682c9: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v9050;

    // 0x1810682e4: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x2c8;

    // 0x1810683ea: cmp r11, rax
    *(bytes<0>*)<sym> = t686;

    // 0x1810683f9: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x5b;
    *(uint8_t*)0x7fff001fecfe = 0x1a;
    *(uint8_t*)0x7fff001fecfd = 0xfb;
    *(uint8_t*)0x7fff001fecfc = 0x1b;
    *(uint8_t*)0x7fff001fecfb = 0x5e;
    *(uint8_t*)0x7fff001fecfa = 0x6;
    *(uint8_t*)0x7fff001fecf9 = 0x72;
    *(uint64_t*)0x7fff001fecf8 = v10262;

    // 0x181068408: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x5b;
    *(uint8_t*)0x7fff001fed66 = 0x1a;
    *(uint8_t*)0x7fff001fed65 = 0xfb;
    *(uint8_t*)0x7fff001fed64 = 0x1b;
    *(uint8_t*)0x7fff001fed63 = 0x5e;
    *(uint8_t*)0x7fff001fed62 = 0x6;
    *(uint8_t*)0x7fff001fed61 = 0x72;
    *(uint64_t*)0x7fff001fed60 = v10277;

    // 0x181068417: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x5b;
    *(uint8_t*)0x7fff001fedd6 = 0x1a;
    *(uint8_t*)0x7fff001fedd5 = 0xfb;
    *(uint8_t*)0x7fff001fedd4 = 0x1b;
    *(uint8_t*)0x7fff001fedd3 = 0x5e;
    *(uint8_t*)0x7fff001fedd2 = 0x6;
    *(uint8_t*)0x7fff001fedd1 = 0x72;
    *(uint64_t*)0x7fff001fedd0 = v10292;

    // 0x181068423: and ecx, edi
    *(bytes<0>*)<sym> = t687;

    // 0x181068430: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t688;
    *(uint8_t*)0x7fff001fed8e = t689;
    *(uint8_t*)0x7fff001fed8d = t690;
    *(uint8_t*)0x7fff001fed8c = t691;
    *(uint8_t*)0x7fff001fed8b = t692;
    *(uint8_t*)0x7fff001fed8a = t693;
    *(uint8_t*)0x7fff001fed89 = t694;
    *(uint64_t*)0x7fff001fed88 = v10310;

    // 0x181068437: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t695;
    *(uint8_t*)0x7fff001fedde = t696;
    *(uint8_t*)0x7fff001feddd = t697;
    *(uint8_t*)0x7fff001feddc = t698;
    *(uint8_t*)0x7fff001feddb = t699;
    *(uint8_t*)0x7fff001fedda = t700;
    *(uint8_t*)0x7fff001fedd9 = t701;
    *(uint64_t*)0x7fff001fedd8 = v10319;

    // 0x181068446: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t702;
    *(uint8_t*)0x7fff001fed06 = t703;
    *(uint8_t*)0x7fff001fed05 = t704;
    *(uint8_t*)0x7fff001fed04 = t705;
    *(uint8_t*)0x7fff001fed03 = t706;
    *(uint8_t*)0x7fff001fed02 = t707;
    *(uint8_t*)0x7fff001fed01 = t708;
    *(uint64_t*)0x7fff001fed00 = v10357;

    // 0x181068466: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1db9e6cf000;

    // 0x181068477: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v10422;

    // 0x181068487: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x75;
    *(uint8_t*)0x7fff001fed76 = 0xb9;
    *(uint8_t*)0x7fff001fed75 = 0x8;
    *(uint8_t*)0x7fff001fed74 = 0x23;
    *(uint8_t*)0x7fff001fed73 = 0x61;
    *(uint8_t*)0x7fff001fed72 = 0xb2;
    *(uint8_t*)0x7fff001fed71 = 0xfa;
    *(uint64_t*)0x7fff001fed70 = v10450;

    // 0x1810684c0: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t709;
    *(uint8_t*)0x7fff001fed26 = t710;
    *(uint8_t*)0x7fff001fed25 = t711;
    *(uint8_t*)0x7fff001fed24 = t712;
    *(uint8_t*)0x7fff001fed23 = t713;
    *(uint8_t*)0x7fff001fed22 = t714;
    *(uint8_t*)0x7fff001fed21 = t715;
    *(uint64_t*)0x7fff001fed20 = v10516;

    // 0x18106855a: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v10689;

    // 0x181068578: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x18;
    *(uint8_t*)0x7fff001fed96 = 0xa6;
    *(uint8_t*)0x7fff001fed95 = 0x82;
    *(uint8_t*)0x7fff001fed94 = 0x25;
    *(uint8_t*)0x7fff001fed93 = 0x3b;
    *(uint8_t*)0x7fff001fed92 = 0xf;
    *(uint8_t*)0x7fff001fed91 = 0xf1;
    *(uint64_t*)0x7fff001fed90 = v10729;

    // 0x1810685a1: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10776;

    // 0x1810685cf: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x5b;
    *(uint8_t*)0x7fff001fed5e = 0x1a;
    *(uint8_t*)0x7fff001fed5d = 0xfb;
    *(uint8_t*)0x7fff001fed5c = 0x1b;
    *(uint8_t*)0x7fff001fed5b = 0x5e;
    *(uint8_t*)0x7fff001fed5a = 0x6;
    *(uint8_t*)0x7fff001fed59 = 0x72;
    *(uint64_t*)0x7fff001fed58 = v10538;

    // 0x18106860d: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0xe1;
    *(uint8_t*)0x7fff001fed9e = 0x4c;
    *(uint8_t*)0x7fff001fed9d = 0xf3;
    *(uint8_t*)0x7fff001fed9c = 0xcb;
    *(uint8_t*)0x7fff001fed9b = 0x9;
    *(uint8_t*)0x7fff001fed9a = 0xf9;
    *(uint8_t*)0x7fff001fed99 = 0x88;
    *(uint64_t*)0x7fff001fed98 = v10901;

    // 0x181068648: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10967;

    // 0x181068656: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x1b;
    *(uint8_t*)0x7fff001fed36 = 0x94;
    *(uint8_t*)0x7fff001fed35 = 0x38;
    *(uint8_t*)0x7fff001fed34 = 0x58;
    *(uint8_t*)0x7fff001fed33 = 0xd9;
    *(uint8_t*)0x7fff001fed32 = 0xce;
    *(uint8_t*)0x7fff001fed31 = 0xad;
    *(uint64_t*)0x7fff001fed30 = v10996;

    // 0x18106877a: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11336;

    // 0x18106878a: and edx, ebx
    *(bytes<0>*)<sym> = t716;

    // 0x18106878f: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t717;
    *(uint8_t*)0x7fff001fedf6 = t718;
    *(uint8_t*)0x7fff001fedf5 = t719;
    *(uint8_t*)0x7fff001fedf4 = t720;
    *(uint8_t*)0x7fff001fedf3 = t721;
    *(uint8_t*)0x7fff001fedf2 = t722;
    *(uint8_t*)0x7fff001fedf1 = t723;
    *(uint64_t*)0x7fff001fedf0 = v11370;

    // 0x1810687c2: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t724;
    *(uint8_t*)0x7fff001fed7e = t725;
    *(uint8_t*)0x7fff001fed7d = t726;
    *(uint8_t*)0x7fff001fed7c = t727;
    *(uint8_t*)0x7fff001fed7b = t728;
    *(uint8_t*)0x7fff001fed7a = t729;
    *(uint8_t*)0x7fff001fed79 = t730;
    *(uint64_t*)0x7fff001fed78 = v11441;

    // 0x1810687ed: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4b3cb1f89b296df;

    // 0x1810687f0: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x181068800: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4b3cb1f89b296e0;

    // 0x1810688f3: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0xae;

    // 0x181068915: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11827;

    // 0x18106894c: and ebx, r15d
    *(bytes<0>*)<sym> = t731;

    // 0x181068996: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t732;
    *(uint8_t*)0x7fff001fed6e = t733;
    *(uint8_t*)0x7fff001fed6d = t734;
    *(uint8_t*)0x7fff001fed6c = t735;
    *(uint8_t*)0x7fff001fed6b = t736;
    *(uint8_t*)0x7fff001fed6a = t737;
    *(uint8_t*)0x7fff001fed69 = t738;
    *(uint64_t*)0x7fff001fed68 = v12000;

    // 0x1810689ca: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t739;
    *(uint8_t*)0x7fff001fedee = t740;
    *(uint8_t*)0x7fff001feded = t741;
    *(uint8_t*)0x7fff001fedec = t742;
    *(uint8_t*)0x7fff001fedeb = t743;
    *(uint8_t*)0x7fff001fedea = t744;
    *(uint8_t*)0x7fff001fede9 = t745;
    *(uint64_t*)0x7fff001fede8 = v12060;

    // 0x1810689eb: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x5b;
    *(uint8_t*)0x7fff001fee1e = 0x1a;
    *(uint8_t*)0x7fff001fee1d = 0xfb;
    *(uint8_t*)0x7fff001fee1c = 0x1b;
    *(uint8_t*)0x7fff001fee1b = 0x5e;
    *(uint8_t*)0x7fff001fee1a = 0x6;
    *(uint8_t*)0x7fff001fee19 = 0x72;
    *(uint64_t*)0x7fff001fee18 = v12102;

    // 0x181068a00: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t746;
    *(uint8_t*)0x7fff001fede6 = t747;
    *(uint8_t*)0x7fff001fede5 = t748;
    *(uint8_t*)0x7fff001fede4 = t749;
    *(uint8_t*)0x7fff001fede3 = t750;
    *(uint8_t*)0x7fff001fede2 = t751;
    *(uint8_t*)0x7fff001fede1 = t752;
    *(uint64_t*)0x7fff001fede0 = v12133;

    // 0x181068a12: mov qword ptr [r8], r9
    *(uint8_t*)0x7fff001fee47 = t753;
    *(uint8_t*)0x7fff001fee46 = t754;
    *(uint8_t*)0x7fff001fee45 = t755;
    *(uint8_t*)0x7fff001fee44 = t756;
    *(uint8_t*)0x7fff001fee43 = t757;
    *(uint8_t*)0x7fff001fee42 = t758;
    *(uint8_t*)0x7fff001fee41 = t759;
    *(uint64_t*)0x7fff001fee40 = v12008;

    // 0x181068a15: mov qword ptr [r8 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t760;
    *(uint8_t*)0x7fff001fee4e = t761;
    *(uint8_t*)0x7fff001fee4d = t762;
    *(uint8_t*)0x7fff001fee4c = t763;
    *(uint8_t*)0x7fff001fee4b = t764;
    *(uint8_t*)0x7fff001fee4a = t765;
    *(uint8_t*)0x7fff001fee49 = t766;
    *(uint64_t*)0x7fff001fee48 = v12155;

    // 0x181068aaa: mov qword ptr [r8 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t767;
    *(uint8_t*)0x7fff001fee7e = t768;
    *(uint8_t*)0x7fff001fee7d = t769;
    *(uint8_t*)0x7fff001fee7c = t770;
    *(uint8_t*)0x7fff001fee7b = t771;
    *(uint8_t*)0x7fff001fee7a = t772;
    *(uint8_t*)0x7fff001fee79 = t773;
    *(uint64_t*)0x7fff001fee78 = v12344;

    // 0x181068b5b: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t774;
    *(uint8_t*)0x7fff001fee0e = t775;
    *(uint8_t*)0x7fff001fee0d = t776;
    *(uint8_t*)0x7fff001fee0c = t777;
    *(uint8_t*)0x7fff001fee0b = t778;
    *(uint8_t*)0x7fff001fee0a = t779;
    *(uint8_t*)0x7fff001fee09 = t780;
    *(uint64_t*)0x7fff001fee08 = v11984;

    // 0x181068b66: mov qword ptr [r13 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t781;
    *(uint8_t*)0x7fff001feebe = t782;
    *(uint8_t*)0x7fff001feebd = t783;
    *(uint8_t*)0x7fff001feebc = t784;
    *(uint8_t*)0x7fff001feebb = t785;
    *(uint8_t*)0x7fff001feeba = t786;
    *(uint8_t*)0x7fff001feeb9 = t787;
    *(uint64_t*)0x7fff001feeb8 = v12569;

    // 0x181068c09: mov qword ptr [r13 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t788;
    *(uint8_t*)0x7fff001feec6 = t789;
    *(uint8_t*)0x7fff001feec5 = t790;
    *(uint8_t*)0x7fff001feec4 = t791;
    *(uint8_t*)0x7fff001feec3 = t792;
    *(uint8_t*)0x7fff001feec2 = t793;
    *(uint8_t*)0x7fff001feec1 = t794;
    *(uint64_t*)0x7fff001feec0 = v12776;

    // 0x181068c2c: mov qword ptr [r13 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t795;
    *(uint8_t*)0x7fff001feefe = t796;
    *(uint8_t*)0x7fff001feefd = t797;
    *(uint8_t*)0x7fff001feefc = t798;
    *(uint8_t*)0x7fff001feefb = t799;
    *(uint8_t*)0x7fff001feefa = t800;
    *(uint8_t*)0x7fff001feef9 = t801;
    *(uint64_t*)0x7fff001feef8 = v12813;

    // 0x181068cad: mov qword ptr [r8 + 0xc0], r12
    *(uint8_t*)0x7fff001fef07 = t802;
    *(uint8_t*)0x7fff001fef06 = t803;
    *(uint8_t*)0x7fff001fef05 = t804;
    *(uint8_t*)0x7fff001fef04 = t805;
    *(uint8_t*)0x7fff001fef03 = t806;
    *(uint8_t*)0x7fff001fef02 = t807;
    *(uint8_t*)0x7fff001fef01 = t808;
    *(uint64_t*)0x7fff001fef00 = v12928;

    // 0x181068cfc: mov qword ptr [r8 + 0xc8], r14
    *(uint8_t*)0x7fff001fef0f = t809;
    *(uint8_t*)0x7fff001fef0e = t810;
    *(uint8_t*)0x7fff001fef0d = t811;
    *(uint8_t*)0x7fff001fef0c = t812;
    *(uint8_t*)0x7fff001fef0b = t813;
    *(uint8_t*)0x7fff001fef0a = t814;
    *(uint8_t*)0x7fff001fef09 = t815;
    *(uint64_t*)0x7fff001fef08 = v13014;

    // 0x181068d1b: mov qword ptr [r8 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t816;
    *(uint8_t*)0x7fff001fef36 = t817;
    *(uint8_t*)0x7fff001fef35 = t818;
    *(uint8_t*)0x7fff001fef34 = t819;
    *(uint8_t*)0x7fff001fef33 = t820;
    *(uint8_t*)0x7fff001fef32 = t821;
    *(uint8_t*)0x7fff001fef31 = t822;
    *(uint64_t*)0x7fff001fef30 = v13049;

    // 0x181068d48: mov qword ptr [r8 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t823;
    *(uint8_t*)0x7fff001fef3e = t824;
    *(uint8_t*)0x7fff001fef3d = t825;
    *(uint8_t*)0x7fff001fef3c = t826;
    *(uint8_t*)0x7fff001fef3b = t827;
    *(uint8_t*)0x7fff001fef3a = t828;
    *(uint8_t*)0x7fff001fef39 = t829;
    *(uint64_t*)0x7fff001fef38 = v13114;

    // 0x181068d60: mov qword ptr [r8 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t830;
    *(uint8_t*)0x7fff001fef66 = t831;
    *(uint8_t*)0x7fff001fef65 = t832;
    *(uint8_t*)0x7fff001fef64 = t833;
    *(uint8_t*)0x7fff001fef63 = t834;
    *(uint8_t*)0x7fff001fef62 = t835;
    *(uint8_t*)0x7fff001fef61 = t836;
    *(uint64_t*)0x7fff001fef60 = v13149;

    // 0x181068dab: mov qword ptr [r8 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t837;
    *(uint8_t*)0x7fff001fefb6 = t838;
    *(uint8_t*)0x7fff001fefb5 = t839;
    *(uint8_t*)0x7fff001fefb4 = t840;
    *(uint8_t*)0x7fff001fefb3 = t841;
    *(uint8_t*)0x7fff001fefb2 = t842;
    *(uint8_t*)0x7fff001fefb1 = t843;
    *(uint64_t*)0x7fff001fefb0 = v13228;

    // 0x181068e25: mov qword ptr [r8 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t844;
    *(uint8_t*)0x7fff001fefde = t845;
    *(uint8_t*)0x7fff001fefdd = t846;
    *(uint8_t*)0x7fff001fefdc = t847;
    *(uint8_t*)0x7fff001fefdb = t848;
    *(uint8_t*)0x7fff001fefda = t849;
    *(uint8_t*)0x7fff001fefd9 = t850;
    *(uint64_t*)0x7fff001fefd8 = v13347;

    // 0x181068e6e: mov qword ptr [r8 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t851;
    *(uint8_t*)0x7fff001fefe6 = t852;
    *(uint8_t*)0x7fff001fefe5 = t853;
    *(uint8_t*)0x7fff001fefe4 = t854;
    *(uint8_t*)0x7fff001fefe3 = t855;
    *(uint8_t*)0x7fff001fefe2 = t856;
    *(uint8_t*)0x7fff001fefe1 = t857;
    *(uint64_t*)0x7fff001fefe0 = v13421;

    // 0x181068ea8: mov qword ptr [r8 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v13476;

    // 0x1803e9377: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x93;
    *(uint64_t*)0x7fff001fee38 = 0x1803e937c;

    // 0x1803e9384: call 0x1801973fa
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x93;
    *(uint64_t*)0x7fff001feff8 = 0x1803e9389;

    // 0x1801973fa: push r15
    *(uint8_t*)0x7fff001feff7 = t858;
    *(uint8_t*)0x7fff001feff6 = t859;
    *(uint8_t*)0x7fff001feff5 = t860;
    *(uint8_t*)0x7fff001feff4 = t861;
    *(uint8_t*)0x7fff001feff3 = t862;
    *(uint8_t*)0x7fff001feff2 = t863;
    *(uint8_t*)0x7fff001feff1 = t864;
    *(uint64_t*)0x7fff001feff0 = v13711;

    // 0x1801973fc: push r14
    *(uint8_t*)0x7fff001fefef = t865;
    *(uint8_t*)0x7fff001fefee = t866;
    *(uint8_t*)0x7fff001fefed = t867;
    *(uint8_t*)0x7fff001fefec = t868;
    *(uint8_t*)0x7fff001fefeb = t869;
    *(uint8_t*)0x7fff001fefea = t870;
    *(uint8_t*)0x7fff001fefe9 = t871;
    *(uint64_t*)0x7fff001fefe8 = v13715;

    // 0x1801973fe: push r13
    *(uint8_t*)0x7fff001fefe7 = t872;
    *(uint8_t*)0x7fff001fefe6 = t873;
    *(uint8_t*)0x7fff001fefe5 = t874;
    *(uint8_t*)0x7fff001fefe4 = t875;
    *(uint8_t*)0x7fff001fefe3 = t876;
    *(uint8_t*)0x7fff001fefe2 = t877;
    *(uint8_t*)0x7fff001fefe1 = t878;
    *(uint64_t*)0x7fff001fefe0 = v13735;

    // 0x180197400: push r12
    *(uint8_t*)0x7fff001fefdf = t879;
    *(uint8_t*)0x7fff001fefde = t880;
    *(uint8_t*)0x7fff001fefdd = t881;
    *(uint8_t*)0x7fff001fefdc = t882;
    *(uint8_t*)0x7fff001fefdb = t883;
    *(uint8_t*)0x7fff001fefda = t884;
    *(uint8_t*)0x7fff001fefd9 = t885;
    *(uint64_t*)0x7fff001fefd8 = v13725;

    // 0x180197402: push rsi
    *(uint8_t*)0x7fff001fefd7 = t886;
    *(uint8_t*)0x7fff001fefd6 = t887;
    *(uint8_t*)0x7fff001fefd5 = t888;
    *(uint8_t*)0x7fff001fefd4 = t889;
    *(uint8_t*)0x7fff001fefd3 = t890;
    *(uint8_t*)0x7fff001fefd2 = t891;
    *(uint8_t*)0x7fff001fefd1 = t892;
    *(uint64_t*)0x7fff001fefd0 = v13731;

    // 0x180197403: push rdi
    *(uint8_t*)0x7fff001fefcf = t893;
    *(uint8_t*)0x7fff001fefce = t894;
    *(uint8_t*)0x7fff001fefcd = t895;
    *(uint8_t*)0x7fff001fefcc = t896;
    *(uint8_t*)0x7fff001fefcb = t897;
    *(uint8_t*)0x7fff001fefca = t898;
    *(uint8_t*)0x7fff001fefc9 = t899;
    *(uint64_t*)0x7fff001fefc8 = v13689;

    // 0x180197404: push rbx
    *(uint8_t*)0x7fff001fefc7 = t900;
    *(uint8_t*)0x7fff001fefc6 = t901;
    *(uint8_t*)0x7fff001fefc5 = t902;
    *(uint8_t*)0x7fff001fefc4 = t903;
    *(uint8_t*)0x7fff001fefc3 = t904;
    *(uint8_t*)0x7fff001fefc2 = t905;
    *(uint8_t*)0x7fff001fefc1 = t906;
    *(uint64_t*)0x7fff001fefc0 = v13723;

    // 0x18019740f: mov ebx, ecx
    *(bytes<0>*)<sym> = t907;

    // 0x18019745b: imul ecx, r13d, 0xe5d38c97
    *(bytes<0>*)<sym> = t908;

    // 0x180197462: xor ecx, 0xd09128d4
    *(bytes<0>*)<sym> = t909;

    // 0x18019748b: call r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x80;
    *(uint8_t*)0x7fff001fed8a = 0x19;
    *(uint8_t*)0x7fff001fed89 = 0x74;
    *(uint64_t*)0x7fff001fed88 = 0x18019748e;

    // 0x961ba2f1baf8d7da: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t910;
    *(uint8_t*)0x348672ef99192945 = t910;

    // 0x961ba2f1baf8d7dc: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t911;
    *(uint8_t*)0x348672ef99192945 = t911;

    // 0x961ba2f1baf8d7de: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t912;
    *(uint8_t*)0x348672ef99192945 = t912;

    // 0x961ba2f1baf8d7e0: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t913;
    *(uint8_t*)0x348672ef99192945 = t913;

    // 0x961ba2f1baf8d7e2: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t914;
    *(uint8_t*)0x348672ef99192945 = t914;

    // 0x961ba2f1baf8d7e4: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t915;
    *(uint8_t*)0x348672ef99192945 = t915;

    // 0x961ba2f1baf8d7e6: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t916;
    *(uint8_t*)0x348672ef99192945 = t916;

    // 0x961ba2f1baf8d7e8: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t917;
    *(uint8_t*)0x348672ef99192945 = t917;

    // 0x961ba2f1baf8d7ea: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t918;
    *(uint8_t*)0x348672ef99192945 = t918;

    // 0x961ba2f1baf8d7ec: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t919;
    *(uint8_t*)0x348672ef99192945 = t919;

    // 0x961ba2f1baf8d7ee: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t920;
    *(uint8_t*)0x348672ef99192945 = t920;

    // 0x961ba2f1baf8d7f0: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t921;
    *(uint8_t*)0x348672ef99192945 = t921;

    // 0x961ba2f1baf8d7f2: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t922;
    *(uint8_t*)0x348672ef99192945 = t922;

    // 0x961ba2f1baf8d7f4: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t923;
    *(uint8_t*)0x348672ef99192945 = t923;

    // 0x961ba2f1baf8d7f6: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t924;
    *(uint8_t*)0x348672ef99192945 = t924;

    // 0x961ba2f1baf8d7f8: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t925;
    *(uint8_t*)0x348672ef99192945 = t925;

    // 0x961ba2f1baf8d7fa: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t926;
    *(uint8_t*)0x348672ef99192945 = t926;

    // 0x961ba2f1baf8d7fc: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t927;
    *(uint8_t*)0x348672ef99192945 = t927;

    // 0x961ba2f1baf8d7fe: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t928;
    *(uint8_t*)0x348672ef99192945 = t928;

    // 0x961ba2f1baf8d800: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t929;
    *(uint8_t*)0x348672ef99192945 = t929;

    // 0x961ba2f1baf8d802: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t930;
    *(uint8_t*)0x348672ef99192945 = t930;

    // 0x961ba2f1baf8d804: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t931;
    *(uint8_t*)0x348672ef99192945 = t931;

    // 0x961ba2f1baf8d806: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t932;
    *(uint8_t*)0x348672ef99192945 = t932;

    // 0x961ba2f1baf8d808: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t933;
    *(uint8_t*)0x348672ef99192945 = t933;

    // 0x961ba2f1baf8d80a: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t934;
    *(uint8_t*)0x348672ef99192945 = t934;

    // 0x961ba2f1baf8d80c: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t935;
    *(uint8_t*)0x348672ef99192945 = t935;

    // 0x961ba2f1baf8d80e: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t936;
    *(uint8_t*)0x348672ef99192945 = t936;

    // 0x961ba2f1baf8d810: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t937;
    *(uint8_t*)0x348672ef99192945 = t937;

    // 0x961ba2f1baf8d812: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t938;
    *(uint8_t*)0x348672ef99192945 = t938;

    // 0x961ba2f1baf8d814: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t939;
    *(uint8_t*)0x348672ef99192945 = t939;

    // 0x961ba2f1baf8d816: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t940;
    *(uint8_t*)0x348672ef99192945 = t940;

    // 0x961ba2f1baf8d818: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t941;
    *(uint8_t*)0x348672ef99192945 = t941;

    // 0x961ba2f1baf8d81a: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t942;
    *(uint8_t*)0x348672ef99192945 = t942;

    // 0x961ba2f1baf8d81c: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t943;
    *(uint8_t*)0x348672ef99192945 = t943;

    // 0x961ba2f1baf8d81e: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t944;
    *(uint8_t*)0x348672ef99192945 = t944;

    // 0x961ba2f1baf8d820: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t945;
    *(uint8_t*)0x348672ef99192945 = t945;

    // 0x961ba2f1baf8d822: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t946;
    *(uint8_t*)0x348672ef99192945 = t946;

    // 0x961ba2f1baf8d824: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t947;
    *(uint8_t*)0x348672ef99192945 = t947;

    // 0x961ba2f1baf8d826: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t948;
    *(uint8_t*)0x348672ef99192945 = t948;

    // 0x961ba2f1baf8d828: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t949;
    *(uint8_t*)0x348672ef99192945 = t949;

    // 0x961ba2f1baf8d82a: add byte ptr [rax], al
    *(uint8_t*)0x348672ef99192945 = t950;
    *(uint8_t*)0x348672ef99192945 = t950;
```
